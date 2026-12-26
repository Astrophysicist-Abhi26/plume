# Plume

PhD positions, research posts, internships and events for Sumit, a BS-MS biology student who works on smell, airflow and mouse behaviour.

A plume of scent breaks into threads and gaps, and the animal that keeps following it finds the source. This site follows faint traces of
opportunities: every morning a GitHub Action reads about 30 public sources, keeps the biology, ranks it for him and publishes the page.

| Tab | What it shows |
|---|---|
| **PhD positions** | Live adverts, then graduate programmes with one yearly deadline, then labs worth writing to |
| **Internships & posts** | Internships, JRF and project posts, pre-doctoral posts and scholarships, with a note where NET or GATE is asked |
| **Events** | Conferences, workshops, schools and seminars in India and abroad on a timeline, with abstract deadlines |
| **AI & brain** | Computational neuroscience, behaviour tracking, AI-for-biology programmes |
| **Programmes** | Graduate schools, labs, training stays and grants, with the day each page was checked |
| **My tracker** | His applications, notes and documents, with calendar export. Stays on his device |
| **Search elsewhere** | Ready-made searches on sites that do not allow automatic reading |
| **Sources** | The health of every source |

Smell, touch and multisensory work lead the ranking, then circuits and behaviour, insects, cell migration, ageing and AI for biology. The
*Rank for* menu switches to "PhD positions only", "Before the PhD", "Strictly smell, touch and the senses", "Computation and AI for the brain"
or "Explore all of biology". Every card says why it scored what it did. Postdoc and faculty posts are dropped (`scraper/site.yaml`).

## Change it

| To change | Edit |
|---|---|
| name, avatar on or off, dropped position types | `scraper/site.yaml` |
| how things are ranked | `scraper/profiles.yaml`, or live in the site's **Tune** panel |
| his research description | `scraper/cv/sumit.txt` (public: no contact details or marks) |
| graduate programmes, labs, internships, grants | `scraper/programmes.yaml` |
| job boards, institutes, companies | `scraper/sources.yaml`, `institutes.yaml`, `companies.yaml` |
| event calendars, meetings added by hand | `scraper/events.yaml` |
| topics and their keywords | `scraper/taxonomy.py` |
| the cartoon avatar, the icon | `tools/make_avatar.py`, `tools/make_art.py` |
| the one-liners in his speech bubble | `QUIPS` in `docs/scene.js` |

## Run it locally

```bash
pip install -r requirements.txt pytest
python scraper/scrape.py                       # live run, about 10 minutes
python -m http.server 8000 -d docs             # then open http://localhost:8000
python -m pytest -q tests                      # offline tests
python scraper/doctor.py --only FENS           # test one source against the live site
python scraper/doctor.py --links               # do the programme and event pages still answer?
```

First-time setup: [RUNBOOK.md](RUNBOOK.md). All sources: [SOURCES.md](SOURCES.md). Plain Python and plain JavaScript, no database, no build step.
Web pages are read only where robots.txt allows it, a refusal is taken as a no, and sites that forbid copying are only linked.
The engine comes from Filament and the PhD rules from Chrysalis.

The animations are drawings and toy models with made-up numbers, not data.
