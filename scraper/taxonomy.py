"""
The taxonomy: neuroscience first, then insects, cells, ageing and evolution, molecules, data. 7 fields, 34 sub-fields.

A sub-field id is "<field>.<name>" (neuro.olfaction). Patterns are case-insensitive regular expressions.
  "!..."  strong: one mention in the description is enough to tag the sub-field
  "~..."  generic: never tags on its own, even in a title; it only counts towards the two-pattern rule
  "@..."  read in the title only, and strong there
Otherwise a sub-field is tagged when the title matches, or when two different patterns match the text.

A posting belongs on the site only if it has a topic outside CONTEXT_ONLY: machine learning, statistics and
software need biology beside them. The field filter and every ranking profile use these ids; tests/test_config.py
fails on an unknown one.
"""

import re

FIELDS = {
    "neuro": "Neuroscience & behaviour",
    "insects": "Insects & animal behaviour",
    "cell": "Cells & mechanobiology",
    "evo": "Ageing, evolution & ecology",
    "mol": "Molecular & biomedical",
    "data": "Data, AI & imaging",
    "life": "Life sciences (general)",
}

SUBFIELDS = {
    # ── his own field ──────────────────────────────────────────────────────
    "neuro.olfaction": ("Olfaction & chemical senses", [
        r"!\bolfact\w*", r"!\bodou?r\w*", r"!\bchemosens\w*|\bchemorecept\w*", r"!\b(sense of )?smell\b", r"!\bpiriform\b", r"!\bmitral (cells?|and tufted)\b",
        r"!\bglomerul(i|us|ar)\b(?!.{0,30}(kidney|renal|filtration|nephr))", r"!\bchemical senses\b", r"!\bgustat\w*|\btaste (cells?|receptors?|perception)\b", r"!\bsniff\w*", r"!\bpheromon\w*|\bvomeronasal\b"]),
    "neuro.touch": ("Touch, airflow & mechanosensation", [
        r"!\bmechano-?sens\w*", r"!\bmechano-?transduc\w*", r"!\bpiezo-?[12]\b", r"!\bpiezo (ion )?channels?\b", r"!\bsomatosens\w*", r"!\bbarrel cortex\b", r"!\bwhisk\w+", r"!\btactile\b", r"!\bvibrissa\w*",
        r"!\bproprioce\w*", r"@\btouch\b", r"\b(sense of|neurobiology of|pain and) touch\b", r"\bitch\b", r"\bair ?(puffs?|flow|pressure)\b"]),
    "neuro.multisensory": ("Multisensory integration", [r"!\bmulti-?sensory\b", r"!\bmulti-?modal (sensory|stimul\w+|perception|integration)\b", r"!\bcross-?modal\b", r"!\bsensory integration\b"]),
    "neuro.breathing": ("Breathing, rhythms & the body's senses", [
        r"!\binterocept\w*", r"!\brespirat(ory|ion) (rhythm|cent(re|er)|neurons?|control|circuit\w*)\b", r"!\bbreathing\b", r"!\bpre-?b[oö]tzinger\b", r"!\bbrainstem\b", r"!\bbrain[- –]body\b", r"\b(theta|gamma|neural|brain) (rhythms?|oscillations?)\b",
        r"\bvagus\b|\bvagal\b", r"\bcircadian\b"]),
    "neuro.circuits": ("Systems neuroscience & neural circuits", [
        r"!\bsystems neuroscience\b", r"!\bneur(al|onal) circuits?\b", r"!\bbrain circuits?\b", r"!\bcircuit neuroscience\b", r"!\boptogenet\w*", r"!\bchemogenet\w*", r"!\bneuropixels?\b", r"!\btwo-?photon\b|\b2-?photon\b|\bminiscopes?\b",
        r"!\bin vivo (electrophysiolog\w*|recordings?|imaging|calcium)\b", r"!\bcalcium imaging\b", r"\bcortical\b|\bcortex\b", r"\bthalam\w*|\bcollicul\w*", r"\bneuromodulat\w*", r"\bpopulation (dynamics|coding|activity)\b", r"!\bconnectom\w*"]),
    "neuro.behaviour": ("Behaviour, learning & decisions", [
        r"!\b(mouse|rodent|animal|rat) behaviou?rs?\b", r"!\bbehaviou?ral neuroscience\b", r"!\bhead-?fixed\b", r"!\blearning and memory\b", r"!\bdecision[- ]making\b", r"!\bgo/?no-?go\b", r"!\breinforcement learning in (mice|animals|the brain)\b",
        r"\bhippocamp\w*", r"\bmemory\b", r"\bnavigation\b", r"\breward\b", r"\bdopamin\w*", r"~\bbehaviou?r\w*", r"~\blearning\b", r"\bforaging\b", r"\bsocial behaviou?r\b"]),
    "neuro.sensory": ("Vision, hearing & sensory systems", [
        r"!\bsensory (neuroscience|systems?|processing|perception|coding|circuits?|physiology|biology|ecology)\b", r"!\bvisual (cortex|neuroscience|system|perception)\b", r"!\bretina\w*", r"!\bauditory\b", r"!\bhearing\b", r"\bperception\b", r"\bvision\b"]),
    "neuro.cellular": ("Synapses, ion channels & electrophysiology", [
        r"!\bsynap\w+", r"!\bion channels?\b", r"!\belectrophysiolog\w*", r"!\bpatch-?clamp\w*", r"!\bneurophysiolog\w*", r"!\bcellular neuroscience\b", r"!\bdendrit(es?|ic (spines?|integration|computation))\b", r"\bastrocyt\w*|\bglia\w*|\bmicroglia\w*",
        r"\bneurotransmi\w*", r"\bplasticity\b", r"\binterneurons?\b"]),
    "neuro.comp": ("Computational neuroscience & NeuroAI", [
        r"!\bcomputational neuroscience\b", r"!\btheoretical neuroscience\b", r"!\bneuro-?AI\b", r"!\bneuro-?informatics\b", r"!\bneural (coding|data|dynamics)\b", r"!\bspik(e|ing) (sorting|trains?|neural networks?|neurons?)\b", r"\bneural network models?\b"]),
    "neuro.dev": ("Brain development", [r"!\bneurodevelopment\w*", r"!\bdevelopmental neuro\w*", r"!\bneurogenesis\b", r"!\baxon guidance\b", r"!\bneural (stem cells?|crest|development)\b", r"!\bbrain development\b"]),
    "neuro.cognitive": ("Human & cognitive neuroscience", [r"!\bcognitive (neuro)?science\b", r"!\bfMRI\b", r"!\bneuro-?imaging\b", r"!\bhuman (neuroscience|electrophysiology)\b", r"\bEEG\b|\bMEG\b", r"\bcognition\b", r"\bpsycholog\w*"]),
    "neuro.disease": ("Brain disorders", [r"!\bneuro-?degenerat\w*", r"!\balzheimer\w*", r"!\bparkinson\w*", r"!\bepilep\w*", r"!\bneurolog(y|ical)\b", r"!\bneuro-?psychiatr\w*|\bpsychiatr\w*", r"\bautism\b", r"\bpain\b", r"!\bneuro-?immun\w*", r"\bstroke\b|\bdementia\b"]),
    "neuro.general": ("Neuroscience (general)", [r"!\bneurosci\w*", r"!\bneurobiolog\w*", r"!\bneuro-?endocrin\w*", r"!\bneuronal\b", r"\bneurons?\b", r"~\bbrain\b", r"!\bnervous system\b"]),
    # ── the butterflies ────────────────────────────────────────────────────
    "insects.pollinators": ("Butterflies, bees & pollination", [r"!\bbutterfl\w*", r"!\blepidoptera\w*", r"!\bpollinat\w*", r"!\bmoths?\b|\bhawkmoths?\b", r"!\b(honey)?bees?\b", r"!\bplant[- –]insect\b", r"\bproboscis\b", r"\bflowers?\b"]),
    "insects.ethology": ("Neuroethology & animal behaviour", [r"!\bneuro-?etholog\w*", r"!\betholog\w*", r"!\banimal behaviou?r\b", r"!\bbehaviou?ral ecology\b", r"!\bsensory ecology\b", r"!\bcollective behaviou?r\b", r"!\bsongbirds?\b|\bbirdsong\b", r"!\bbiomechanics\b"]),
    "insects.flies": ("Insect biology & Drosophila", [r"!\bdrosophil\w*", r"!\binsects?\b", r"!\bentomolog\w*", r"!\bfruit fl(y|ies)\b", r"\bmosquito\w*", r"!\bchemical ecology\b"]),
    # ── cells ──────────────────────────────────────────────────────────────
    "cell.migration": ("Cell migration & cytoskeleton", [r"!\bcell (migration|motility)\b", r"!\bcytoskelet\w*", r"!\bcell (shape|polarity|adhesion)\b", r"!\bmolecular motors?\b", r"!\bmicrotubul\w*|\bactin\b", r"!\bmigrating cells?\b"]),
    "cell.mechano": ("Mechanobiology & biophysics", [r"!\bmechano-?biolog\w*", r"!\bbiophysic\w*", r"!\bphysics of (life|living)\b|\bliving matter\b", r"!\bbiological physics\b", r"!\btissue mechanics\b", r"\bmicropattern\w*", r"\bextracellular matrix\b"]),
    "cell.biology": ("Cell & developmental biology", [r"!\bcell biolog\w*", r"!\bdevelopmental biolog\w*", r"!\bmorphogenesis\b", r"!\bzebrafish\b", r"!\bstem cells?\b", r"!\borganoids?\b", r"\bembryo\w*", r"\bregenerat\w*"]),
    # ── ageing, evolution, ecology ─────────────────────────────────────────
    "evo.ageing": ("Ageing & healthspan", [r"!\bhealth-?span\b", r"!\blife-?span\b", r"!\blongevity\b", r"!\bageing\b|\baging\b(?! brain imaging)", r"!\bsenescen\w*", r"!\bgeroscien\w*"]),
    "evo.evolution": ("Evolutionary biology", [r"!\bevolutionary (biology|genetics|ecology|genomics|neuroscience)\b", r"!\bexperimental evolution\b", r"!\bpopulation (biology|genetics|genomics)\b", r"!\blife[- ]history\b", r"~\bevolution(ary)?\b"]),
    "evo.ecology": ("Ecology & biodiversity", [r"!\becolog\w*", r"!\bbiodiversity\b", r"!\bconservation biology\b", r"!\bwildlife\b", r"\bclimate\b"]),
    # ── molecules and medicine ─────────────────────────────────────────────
    "mol.epigenetics": ("Epigenetics, chromatin & genomics", [r"!\bepigen\w*", r"!\bchromatin\b", r"!\bhistones?\b", r"!\bgenomic?s?\b", r"!\bsingle[- ]cell (rna|sequencing|genomics|transcriptom\w*)\b", r"!\btranscriptom\w*", r"\bgene (expression|regulation|editing)\b", r"\bgenetics?\b"]),
    "mol.molecular": ("Molecular biology & biochemistry", [r"!\bmolecular biolog\w*", r"!\bbiochemis\w*", r"!\bstructural biolog\w*", r"!\bcryo-?EM\b", r"!\bsynthetic biolog\w*", r"\bproteins?\b", r"\bCRISPR\w*"]),
    "mol.immuno": ("Immunology & infection", [r"!\bimmunolog\w*", r"!\bmicrobiolog\w*", r"!\bvirolog\w*", r"!\bmicrobiome\b", r"\bimmune\b", r"\binfecti\w+", r"\bpathogens?\b"]),
    "mol.disease": ("Cancer, metabolism & physiology", [r"!\bcancer\b|\boncolog\w*", r"!\bmetabolis\w*|\bmetabolic\b", r"!\bphysiolog\w*", r"!\bpharmacolog\w*", r"\btumou?rs?\b", r"\bcardio\w*", r"\bdiabet\w*|\bobesity\b"]),
    # ── data ───────────────────────────────────────────────────────────────
    "data.bioinfo": ("Bioinformatics & computational biology", [r"!\bbioinformatic\w*", r"!\bcomputational (biolog\w*|genomics|life sciences?)\b", r"!\bsystems biolog\w*", r"!\bquantitative biolog\w*", r"!\bmathematical biolog\w*", r"!\bbiological data\b"]),
    "data.aibio": ("AI for biology & behaviour", [
        r"!\b(AI|machine learning|deep learning|artificial intelligence) (for|in|and) (the )?(biolog\w*|neurosci\w*|life sciences?|medicine|ecology|drug|behaviou?r|science)\b", r"!\bdeeplabcut\b|\bpose estimation\b", r"!\bcomputational etholog\w*",
        r"!\banimal tracking\b", r"!\b(biology|neuroscience|life sciences?) (and|with|&) (AI|machine learning|artificial intelligence|deep learning)\b", r"!\bAI[- ]for[- ]science\b"]),
    "data.imaging": ("Microscopy & image analysis", [r"!\bbio-?image (analysis|informatics)\b", r"!\bbio-?imaging\b", r"!\bmicroscop\w+", r"!\bimage analysis\b", r"\bcomputer vision\b"]),
    "data.ml": ("AI & machine learning", [r"!\bmachine learning\b", r"!\bdeep learning\b", r"!\bartificial intelligence\b", r"!\bneural networks?\b", r"\bAI\b", r"\bfoundation models?\b", r"\breinforcement learning\b", r"\b(NeurIPS|ICML|ICLR|MLSS)\b"]),
    "data.stats": ("Statistics & data science", [r"!\bdata science\b", r"!\bbiostatistic\w*", r"!\bstatistical (methods|inference|learning)\b", r"\bBayesian\b", r"~\bPython\b", r"~\bdata analysis\b"]),
    # ── general ────────────────────────────────────────────────────────────
    "life.general": ("Life sciences (general)", [r"!\blife[- ]sciences?\b", r"!\bbiolog(y|ical|ist)\b", r"!\bbiomedic\w*", r"\bbioscien\w*", r"\bbiotechnolog\w*", r"\blaborator(y|ies) animals?\b"]),
}


def field_of(node):
    return node.split(".", 1)[0]


CONTEXT_ONLY = {"data.ml", "data.stats"}
AI_TOPICS = {"data.aibio", "data.ml", "data.stats", "neuro.comp"}


def _compile(pattern):
    title_only = pattern.startswith("@")
    return (pattern.startswith("!") or title_only, pattern.startswith("~"), title_only,
            re.compile(pattern.lstrip("!~@"), re.I))


# Patterns made only of acronyms are matched case-sensitively, so "ai" or "eeg" inside ordinary words do not count.
def _cased(p):
    words = re.findall(r"[A-Za-z]+", re.sub(r"\\[a-zA-Z]", " ", p))
    return bool(words) and all(w.isupper() for w in words)


def _build(p):
    strong, generic, title_only, rx = _compile(p)
    return strong, generic, title_only, re.compile(rx.pattern) if _cased(p) else rx


COMPILED = {sid: [_build(p) for p in pats] for sid, (_, pats) in SUBFIELDS.items()}
NODES = set(FIELDS) | set(SUBFIELDS)


def label(node):
    return SUBFIELDS[node][0] if node in SUBFIELDS else FIELDS.get(node, node)


def tag(title, text):
    """Sub-fields found in a posting, strongest first, as [(id, strength)]."""
    title, text = title or "", text or ""
    out = []
    for sid, pats in COMPILED.items():
        t_hits = d_hits = specific = 0
        strong_hit = False
        for strong, generic, title_only, rx in pats:
            if rx.search(title):
                if generic:
                    d_hits += 1
                else:
                    t_hits += 1
            elif not title_only and rx.search(text):
                d_hits += 1
                specific += not generic
                strong_hit = strong_hit or strong
        if t_hits or strong_hit or (d_hits >= 2 and specific):
            out.append((sid, 3 * t_hits + d_hits))
    out.sort(key=lambda x: -x[1])
    return out
