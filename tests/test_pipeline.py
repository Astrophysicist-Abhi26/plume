import json

import common as C
import events as EV
import offline
import scrape as S


def run(tmp_path, monkeypatch, name="jobs.json"):
    monkeypatch.setattr(C, "HTTP", C.HTTP)
    monkeypatch.setattr(C, "HOST_GAP", 0)
    out = tmp_path / name
    assert S.main(["--offline", "--out", str(out), "--notify", str(tmp_path / "notify"), "--workers", "4"]) == 0
    return out, json.loads(out.read_text())


def test_offline_run_builds_the_site_data(tmp_path, monkeypatch):
    _, d = run(tmp_path, monkeypatch)
    titles = [j["title"] for j in d["jobs"]]
    assert d["sample"] is True and d["profiles"]["default"] == "sumit" and d["programmes"]
    assert not any(j["kind"] in ("postdoc", "faculty") for j in d["jobs"])
    assert {j["kind"] for j in d["jobs"][:4]} == {"phd"}
    for gone in ("Postdoctoral Researcher in memory", "Sales Manager, reagents", "Software Engineer, Infrastructure"):
        assert gone not in titles, gone
    leeds = [j for j in d["jobs"] if "tuning of olfactory circuits" in j["title"]]
    assert len(leeds) == 1 and leeds[0]["pinned"] and "World Wide neuroscience jobs" in leeds[0]["sources"]           # found twice, shown once
    assert titles[-1] == "PhD studentship in cancer immunology"                                                        # off his field and for UK students only
    assert len(d["health"]) == len(S.build_sources())
    assert (tmp_path / "notify" / "digest.md").read_text().startswith("### ")
    a = [e for e in d["events"] if "AChemS" in e["title"]]
    assert len(a) == 1 and a[0]["pinned"] and a[0]["deadline"] == "2027-01-12" and len(a[0]["sources"]) == 2
    assert all(e.get("topics") for e in d["events"])
    assert [e["start"] for e in d["events"]] == sorted(e["start"] for e in d["events"])


def test_a_broken_source_keeps_its_entries(tmp_path, monkeypatch):
    out, d = run(tmp_path, monkeypatch)
    d["sample"] = False
    e0 = next(e for e in d["events"] if e["title"].startswith("Hands-on image analysis"))
    e0["first_seen"] = "2026-12-01"
    out.write_text(json.dumps(d))
    monkeypatch.setattr(offline, "ROUTES", [("GET", r"indiabioscience\.org/events|fens\.org/careers", "missing.html")] + offline.ROUTES)
    _, d2 = run(tmp_path, monkeypatch)
    h = {x["name"]: x for x in d2["health"]}
    assert h["IndiaBioscience events"]["status"] == "error" and h["IndiaBioscience events"]["carried"] >= 1
    assert h["FENS job market"]["carried"] == 2
    e = next(e for e in d2["events"] if e["title"].startswith("Hands-on image analysis"))
    assert e["carried"] and e["first_seen"] == "2026-12-01"
    assert any(j.get("carried") for j in d2["jobs"])


def test_same_meeting_from_two_calendars():
    a = {"title": "XRISM 2027: 2nd International Conference", "url": "https://a.org/x", "start_date": "2027-06-01", "end_date": "2027-06-04", "source": "A"}
    b = {**a, "title": "The 2nd XRISM International Conference 2027", "url": "https://b.org/y", "source": "B"}
    c = {**a, "title": "Stellar winds 2027", "url": "https://c.org/z", "source": "C"}
    assert EV.same(a, b) and not EV.same(a, c)
    assert len(EV.dedupe([dict(a), dict(b), dict(c)])) == 2


def test_a_stuck_source_does_not_hold_up_the_run():
    import time
    slow = S.Source("Slow", lambda c: time.sleep(5), {}, "x", "rss")
    fast = S.Source("Fast", lambda c: [{"title": "a"}], {}, "x", "rss")
    t0 = time.monotonic()
    raw, evs, health = S.run_sources([slow, fast], [], workers=2, deadline_s=0.6)
    assert time.monotonic() - t0 < 3 and len(raw) == 1 and [h["status"] for h in health] == ["error", "ok"]
