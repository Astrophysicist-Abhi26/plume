from classify import classify, classify_event


def c(title, description="", org="", location="", **hints):
    return classify({"title": title, "description": description, "org": org, "location": location, "hints": hints})


def test_his_own_field_comes_out_on_top():
    j = c("PhD position: odour coding in the olfactory bulb", "Mice learn odours while we record mitral cells. A Master's degree is required.", "University of Bonn", "Bonn, Germany")
    assert (j["kind"], j["region"], j["work"], j["needs_phd"]) == ("phd", "europe", "wet", False)
    assert j["topics"][0] == "neuro.olfaction" and j["relevant"]


def test_the_other_sides_of_his_cv_are_recognised():
    for title, topic in (("PhD in mechanosensation and Piezo2 channels", "neuro.touch"), ("Doctoral student: multisensory integration", "neuro.multisensory"), ("PhD position in butterfly foraging behaviour", "insects.pollinators"),
                         ("PhD: cell migration under confinement", "cell.migration"), ("PhD on healthspan in Drosophila", "evo.ageing"), ("PhD in computational neuroscience", "neuro.comp"), ("PhD on respiratory rhythm", "neuro.breathing")):
        j = c(title)
        assert topic in j["topics"] and j["kind"] == "phd" and j["relevant"], title


def test_kidneys_are_not_smell():
    assert "neuro.olfaction" not in c("PhD in nephrology", "glomerular filtration in the kidney and renal physiology")["topics"]


def test_postdocs_and_faculty_are_dropped_but_mixed_calls_stay():
    for t in ("Postdoctoral position in visual neuroscience", "Professor & Director of the Centre for Developmental Neurobiology", "Group leader in systems neuroscience", "Senior Postdoc in olfaction"):
        assert not c(t)["relevant"], t
    j = c("PhD Students and Postdoctoral Researchers in AI and Neuroscience")
    assert j["kind"] == "phd" and j["relevant"]


def test_posts_before_the_phd():
    j = c("Pre-doctoral Research Assistant, visual neuroscience", "A Master's degree is enough. 12 months contract.", "LMU Munich", "Munich, Germany")
    assert j["kind"] == "project" and j["now"] and j["months"] == [12, 12] and j["relevant"]
    j = c("Junior Research Fellow", "Neuroscience project. MSc with NET or GATE.", "IISER Pune", "Pune, India")
    assert j["kind"] == "project" and j["exam"] and j["relevant"]
    assert not c("Project Associate in neurobiology", "MSc in biology", "IISc", "Bengaluru, India")["exam"]
    j = c("Neuroscience internship", "You must be enrolled at a university as a Master student.", "Institute", "Vienna, Austria")
    assert j["kind"] == "internship" and j["enrolled"] and not j["now"]
    assert not c("Intern, Parkinson's Disease Research (PhD Only)")["relevant"]
    assert not c("Research Associate in neurotechnology", "", "Imperial College London", "London, UK")["relevant"]       # a postdoc in all but name


def test_who_may_apply():
    assert c("PhD in neuroscience", "This studentship is only open to UK students.")["visa"] == "restricted"
    assert c("PhD in neuroscience", "UK students only.")["visa"] == "restricted"
    assert c("PhD in neuroscience", "Applicants of any nationality are welcome.")["visa"] == "sponsors"
    assert c("PhD in neuroscience", "Open to International and UK (home) students.")["visa"] != "restricted"
    assert c("Research assistant in neuroscience", "We are unable to sponsor visas for this role.")["visa"] == "restricted"
    assert not c("PhD in neuroscience", "Self-funded or eligible for CSC funding from the China Scholarship Council.")["relevant"]


def test_off_topic_is_dropped():
    for t, d in (("PhD in Roman history", ""), ("Software Engineer, Infrastructure", "Kubernetes, AI"), ("Sales Manager, reagents", "biology"), ("PhD in deep learning for finance", "machine learning"), ("JGEEBILS exam syllabus", "neuroscience")):
        assert not c(t, d)["relevant"], t


def test_company_boards_keep_only_junior_research():
    assert c("Anthropic Fellows Program, AI for Science", "Four months of machine learning research.", "Anthropic", "London, UK", sector="ai")["relevant"]
    assert not c("Research Scientist, Biology", "machine learning", "Anthropic", "San Francisco, CA", sector="ai")["relevant"]
    assert not c("Account Executive", "AI", "Anthropic", "Bengaluru", sector="ai")["relevant"]


def ev(title, start="2027-03-01", end=None, **kw):
    return classify_event({"title": title, "start_date": start, "end_date": end or start, **kw})


def test_event_kinds_and_topics():
    assert ev("Transylvanian Experimental Neuroscience Summer School", raw_type="workshop")["kind"] == "school"
    assert ev("Seminar: odour coding")["kind"] == "talk"
    assert ev("Sensory Systems: Interoception", declared=["neuroscience"], raw_type="conference")["kind"] == "conference"
    assert ev("Annual meeting", declared=["neuroscience"])["topics"] == ["neuro.general"]
    assert not ev("Annual meeting on dentistry")["relevant"]
    assert not ev("International Conference on Engineering, Management and Science", declared=["life"])["relevant"]          # pay-to-publish style
    assert ev("Neuroscience talk", location="Online")["region"] == "remote"
