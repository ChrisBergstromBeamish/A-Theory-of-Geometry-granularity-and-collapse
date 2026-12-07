# classify.py: classify every candidate of candidates.json by content rules (read only).
# Writes classified.json beside it. Run: python -I -B -X utf8 classify.py
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, "candidates.json"), encoding="utf-8"))

# ------------------------------------------------------------------ attributes on file
A_E0 = "rest energy E₀ (the sum of the stores on the internal spaces)"
A_IN = "the resistance to a push, E₀/C² (attr-amount-of-energy)"
A_CA = "the complete amount of energy (axiom A3; law (T) of Document 6 under H-P, HINT)"
A_LG = "the gravitational coupling λ_G (registry 1.6)"
A_KI = "the inertia space K_I (space-inertia)"
A_WHAT = "the \"what\": the stores on the internal spaces (index Part III)"
A_ANTI = "the antiparticle attribute (attr-antiparticle; principle G4): \"matter\" = a particle as against its antiparticle"
NONE_ON_FILE = "none on file; the document \"What is matter?\" (msg_1503) is where it would be defined"

# ------------------------------------------------------------------ the questions the words hide
AMB = {
    "CURV": dict(
        title="\"The matter's waves set the curvature\" / \"how the matter makes the curvature\" (H-P, law (T), card UG-5)",
        q="Does the curvature follow only the total amount of energy in a region (law (T) read through its totals), or also which internal spaces hold that energy and how their waves overlap on M3,1?",
        gr="Einstein's equations: the source of the curvature is T_μν alone, one source seen only through its totals (and, far from the source, through the one number M).",
        attr="AMBIGUOUS: " + A_CA + "; or " + A_WHAT + ", with their overlaps on M3,1 (force-gravity-overlap)",
        repl="(a) if only the totals act: \"the complete amount of energy inside the region (A3; law (T))\"; (b) if the attributes act: \"the waves on M3,1 of the stores on each internal space, with their overlaps\"; for the card name: (a) `complete_amount_sets_curvature`, (b) `space_waves_set_curvature`"),
    "MODEL": dict(
        title="\"A source given by a model of matter\" (Document 1 gap 1; gr-definition N-2)",
        q="What does a source \"given by matter\" supply beyond the complete amount at each place: must conservation (∇_μT^μν = 0 alone, f·m = \U0001d4dc) be checked against a given composition, i.e. which internal spaces hold the energy and with what stresses, rather than against totals read off the metric?",
        gr="T_μν is given by the matter (a matter model with its equation of state), independent of the metric, and ∇_μT^μν = 0 then governs how the matter moves (objection A.5 of Document 1).",
        attr="AMBIGUOUS: " + A_CA + " at each place; or a composition: " + A_WHAT + ", each store with its stresses",
        repl="\"a source given by a model of the amounts of energy at each place (each store on each internal space, with its stresses), not read off the metric\""),
    "VEL": dict(
        title="\"The conversion of an energy density by the matter's own velocity\" (geometry-where-when-what, DERIVE-APART)",
        q="Whose velocity converts an energy density where two wholes move differently through one event: one velocity of \"the matter\" at the event, or each whole's own?",
        gr="One T^μν at each event, converted between observers by one velocity u^μ of the source (the source as a single flow).",
        attr="AMBIGUOUS: the velocity of the whole that carries the energy (each whole's own) or one velocity of everything at the event",
        repl="\"general relativity's premise that an energy density converts by one velocity of its source at each event\" (comparison side); for the theory's own reading: \"by the velocity of the whole that carries it\""),
    "VAC": dict(
        title="\"Where there is no matter the source is zero\" (Document 6, the premise of general relativity, p02d_against)",
        q="Is the source zero only where every entry of the complete amount of energy is zero (light's and the overlaps' included), or wherever no whole with rest energy is present?",
        gr="Empty space: T_μν = 0, so R_μν = 0 there (Einstein's vacuum equations).",
        attr="AMBIGUOUS inside general relativity's own statement: \"no matter\" as no amount of energy of any form, or as no whole with rest energy E₀",
        repl="\"and where there is no energy of any form the source is zero\" (it is general relativity's premise; only its wording changes)"),
    "DARK": dict(
        title="\"Cool matter\", \"dark matter\", \"matter not registered\", \"the matter not seen\" (cosmology-list, cosmo-unregistered-amounts)",
        q="Is the missing acceleration carried by amounts of energy in known patterns that a given observer does not register (each observer's own class), or by a new pattern, and does either enter the observer's law only through its complete amount?",
        gr="The source enters only through its total T_μν; one fixed amount \U0001d4dc in every observer's law; the unseen matter is one class for every observer (E2).",
        attr="AMBIGUOUS: amounts of energy whose quanta an observer does not register (cosmo-unregistered-amounts); or a pattern outside the known particles (the textbook's reading)",
        repl="for the author's idea: \"unregistered amounts (the author's “cool matter”)\"; for the papers' idea: keep it inside \"what the papers call dark matter\""),
    "FALL": dict(
        title="\"Every kind of matter\" in the equal-fall quantifier (GR1)",
        q="Does a body's fall at a place depend only on its complete amount of energy, or also on which internal spaces hold its stores (a λ_G for each space, registry 1.6)?",
        gr="GR1, the equivalence principle's universality: the metric couples to every kind of matter alike (λ_G = 0).",
        attr="AMBIGUOUS: " + A_WHAT + " (composition) against " + A_CA + "; with " + A_LG + " and " + A_IN,
        repl="\"every pattern, whatever stores it holds on whichever internal spaces\""),
    "PATH": dict(
        title="\"What matter along the path does to the tag\" (neutrino pages, R802 MATTER-DRIVE)",
        q="Does the drive on the tag depend on the electrons and nucleons along the path and their stores on K_F and the charge space (Y22), on the complete amount of energy along it, or on the clock rates along it?",
        gr="One proper time along the path for every pattern at a place (GR-UNIVERSAL; the textbook's oscillation phase).",
        attr="AMBIGUOUS: the stores on K_F and on the charge space of what lies along the path; or " + A_CA + " along it",
        repl="\"what lies along the path (its electrons and nucleons, with their stores on K_F)\"; card id: `PATH-DRIVE`"),
    "ENC": dict(
        title="\"Light's encounters with matter\" (attr-amount-of-energy 3.8 (e), R635)",
        q="Which internal-space stores of the target does light's wave overlap with in these encounters: the charge space alone, or the colour space too, since hadrons are made?",
        gr="None of general relativity's; the standard premise touched is that light couples to electric charge alone.",
        attr="AMBIGUOUS: the targets' stores on the charge space, on the colour space, or both (" + A_WHAT + ")",
        repl="\"light's encounters with nuclei and atoms\""),
    "M1473": dict(
        title="The author's \"relativity also effects ε the same way it effects clock, mass and scale\" (msg_1473), inside quotations",
        q="Does his \"mass\" here mean the amount each observer's law holds (A3.3, f·m = \U0001d4dc), or a rest amount of one make; the documents say \"the mathematics does not choose\".",
        gr="One rest mass for each body, the same in every frame (a body's mass as an invariant).",
        attr="AMBIGUOUS (the author's word, allowed): the amount of energy each observer reads (A3.3) or " + A_E0 + " of one make",
        repl="none: his words stay as he wrote them; the question goes to him"),
    "COM": dict(
        title="The author's \"center of mass\" (msg_46, msg_59, msg_871, msg_925 and others), inside quotations; the documents write \"centre of energy\"",
        q="Is the centre in his hint scaled by each option's rest energy E₀ (its stores), by the amount of energy an observer reads (A3.3), or by the odds alone; the documents' \"centre of energy\" is the energy-scaled mean place, and which energy scales it decides whether the centre is the same for every observer.",
        gr="A body's centre of mass, one place for every observer (the Newtonian centre carried into relativity).",
        attr="AMBIGUOUS (the author's word, allowed): the centre of energy scaled by " + A_E0 + ", by the amount an observer reads, or the centre of the odds",
        repl="none: his words stay as he wrote them; the documents' own word is \"centre of energy\""),
    "MEQ": dict(
        title="The author's \"mass equivalent\" of an energy (kinetic, potential, light's), inside quotations",
        q="Does an energy's \"mass equivalent\" enter as resistance to a push E/C², as an entry of the complete amount that sets the curvature, or through the gravitational coupling λ_G, and are these one number; the documents read it as the entry of the complete amount (law (T)) and attr-amount-of-energy takes the readings apart.",
        gr="One mass per body, at once inertial, gravitational and rest energy over c² (E = mc² for every role; equal fall).",
        attr="AMBIGUOUS (the author's word, allowed): " + A_IN + "; " + A_CA + "; " + A_LG,
        repl="none: his words stay as he wrote them"),
    "EDGE": dict(
        title="The author's \"the size of mass is so small that the uncertainty in the position is the size of the observable universe\", inside quotations",
        q="Does his \"mass\" mean the amount of energy an observer reads (overlap-edge's reading) or the rest energy E₀ that sets how fast a wave's position spreads (cosmo-closure's var_vx_massive(E0)); the two differ by the observer's factor.",
        gr="One rest mass for each body, the same in every frame.",
        attr="AMBIGUOUS (the author's word, allowed): the amount of energy an observer reads, or " + A_E0 + " (with " + A_IN + ")",
        repl="none: his words stay as he wrote them; the question goes to him"),
}

# ------------------------------------------------------------------ helpers
def has(s, *pats):
    return any(re.search(p, s) for p in pats)


GRNAME = r"[Gg]eneral relativity|general relativity's|\(GR\)|GR1|GR-UNIVERSAL|Einstein|textbook|ΛCDM|papers call|Newton's law|[Tt]he premise of (established physics|general relativity)|[Pp]remise of general relativity|[Bb]ridge|comparison side"


def in_pattern(lt, pos, need_pipe=True):
    """True if pos lies inside a backtick span or a double-quoted span of lt (with a '|' in it if need_pipe)."""
    if pos is None or pos < 0:
        return False
    if need_pipe:
        left = lt[max(0, pos - 40):pos]
        right = lt[pos:pos + 45]
        if re.search(r"\|[^|\s][^|]*$", left) and re.search(r"^[^|]*[^|\s]\|", right) and " | " not in left and " | " not in right:
            return True
    for opn, cls_ in (("`", "`"), ('"', '"'), ("“", "”")):
        a = lt.rfind(opn, 0, pos)
        if a < 0:
            continue
        if opn == cls_ and lt.count(opn, 0, a) % 2 == 1:
            continue
        b = lt.find(cls_, pos)
        if b < 0:
            continue
        seg = lt[a:b + 1]
        if (not need_pipe) or ("|" in seg and " | " not in seg):
            return True
    return False


def mk(cls, attr="", repl="", amb=None, flag=False, frame="", note="", sub=""):
    return dict(cls=cls, attr=attr, repl=repl, amb=amb, flag=flag, frame=frame, note=note, sub=sub)


def classify(r):
    s = r.get("full") or r["sentence"]
    lt = r.get("linetext") or s
    raw_line = r.get("linetext") or ""
    if r["file"].endswith(".md") and raw_line.count(" | ") >= 2 and "pos" in r:
        p0 = raw_line.rfind(" | ", 0, r["pos"])
        p1 = raw_line.find(" | ", r["pos"])
        s = raw_line[(p0 + 3 if p0 >= 0 else 0):(p1 if p1 >= 0 else len(raw_line))]
    authorish = (r["pre"] == "Q?") or r["word"].lower().startswith("mass")
    w = r["word"].lower()
    doc = r["doc"]
    base = os.path.basename(r["file"])
    line = r["line"]
    pre = r["pre"]
    win = s

    if pre == "I":
        return mk("I")
    if has(lt, r"Objection\.") and has(s, r"given by the matter|T off the metric"):
        return mk("G", sub="objection voiced for general relativity")
    if has(s, r"^A\.5 \"The source is given by the matter"):
        return mk("G", sub="objection voiced for general relativity")
    if pre == "Q?" and re.search(r"A\d+ “", lt) and base == "p10_appx.html":
        return mk("Q", sub="objection in its objector's words")
    if "Document 3" in doc and base == "gen_exhibit.html":
        return mk("Q", sub="Einstein's text or Bose's translation (the exhibit)")

    # ---------- quotations of the author whose word the documents read two ways
    if authorish and has(s, r"clock, mass and scale", r"his word ['\"“‘]mass", r"['\"‘]mass['\"’] read as", r"with \"mass\" as", r"\"mass\" as a rest amount", r"\"mass\" read as", r"Which sense he means", r"'clock', 'mass' and 'scale'", r"clock, mass and scale of one make"):
        return mk("Q", amb="M1473", sub="author's word, read two ways by the documents")
    if authorish and has(s, r"size of mass is so small", r"his \"mass\" is the amount of energy an observer reads"):
        return mk("Q", amb="EDGE", sub="author's word; the documents read it")
    if pre == "Q?" and has(s, r"wave function of the matter in m,3,1"):
        return mk("Q", amb="CURV", sub="author's quotation (the hint behind H-P)")

    # ---------- titles, file names, URLs, library names, search strings
    if has(s, r"What is matter\?"):
        return mk("Q", sub="the author's msg_1503 or its mention")
    if has(s, r"What-Mass-Is-Made-Of", r"What \"mass\" is made of", r"What “mass” is made of"):
        return mk("Q", sub="title or path of the older published page")
    if has(s, r"III-antimatter"):
        return mk("Q", sub="file name of a source of hints")
    if has(s, r"photon_and_mass\.txt", r"mass_equivalent\.txt", r"clock_mass_scale\.txt", r"Conservation-of-Mass-Energy"):
        return mk("Q", sub="file name or URL")
    if has(s, r"mass energy equivalent in MeV"):
        return mk("Q", sub="CODATA's quantity name")
    if has(s, r"centerMass"):
        return mk("Q", sub="Mathlib lemma name (a library's name)")
    if has(s, r"bulk-matter search"):
        return mk("Q", sub="name of an experimental search")
    if has(s, r"dark-matter messages"):
        return mk("Q", sub="topic name of a set of the author's messages")
    if has(s, r"dark-matter, floor and big-bang sections"):
        return mk("Q", sub="section names of the first paper's work packages")
    if "mass" in w and has(s, r"P\[\"mass\"\]"):
        return mk("Q", sub="X-PSI's data key (an example's own definition)", frame="FRAME? (the example's 1.4 in units of the Sun's is general relativity's one number M; FRAME-AUDIT to join)")
    if in_pattern(lt, r.get("pos"), need_pipe=True):
        return mk("Q", sub="search string (the word mentioned)")
    if has(s, r"[Ss]earched ", r"Catalog: searched") and in_pattern(lt, r.get("pos"), need_pipe=False):
        return mk("Q", sub="search string (the word mentioned)")
    if authorish and has(s, r"This allows collapse to know where to use as a center of mass", r"Forces are just the center of mass", r"it's center of mass changes", r"center of mass everything in the particle", r"center of mass of the 2nd particle"):
        return mk("Q", amb="COM", sub="author's quotation")
    if pre == "Q?" and has(s, r"mass equivalent", r"mass equivent", r"has a mass", r"have a mass", r"cancel the mass", r"divide it by the mass"):
        return mk("Q", amb="MEQ", sub="author's quotation")
    if has(s, r"[\"“‘'`]mass[\"”’'`]", r"[\"“]Mass[\"”]", r"[\"“]matter[\"”]", r"[\"“]massive[\"”]", r"older words \(\"mass\""):
        return mk("Q", sub="the word mentioned (word list, tally or entry name)")
    if has(s, r"^#+ mass$", r"### mass"):
        return mk("Q", sub="entry headed \"mass\" that takes the word apart")
    if has(s, r"[Mm]ass is (another )?a? ?\"?red.flag"):
        return mk("Q", sub="the author's msg_1008")
    if has(s, r"hypothesis name hMass"):
        return mk("Q", sub="the Lean label mentioned")
    if has(s, r"point masses\* are point amounts"):
        return mk("Q", sub="translation note on his words")

    # ---------- measure theory, code, Lean labels
    if has(s, r"total mass Q_M"):
        return mk("L", attr="none of the physics attributes: the total of a positive measure (mathematics; here O(0))", repl="\"one positive law ν of total Q_M\"", sub="measure-theory word")
    if has(s, r"atomless part \(mass c"):
        return mk("L", attr="none of the physics attributes: the total of the atomless part of a share measure (mathematics)", repl="\"its atomless part (total share c = 1 − S_a)\"", sub="measure-theory word")
    if has(s, r"hMass :"):
        return mk("L", attr="a positive total of the density ρ over ν (a hypothesis of a Lean draft)", repl="a label such as `hTotalPos` (a Lean label: changes in the draft first)", sub="Lean label shown on the page")
    if has(s, r"massive form", r"massive_form", r"var_vx_massive"):
        return mk("L", attr=A_E0 + " > 0, with " + A_IN, repl="\"the form for a nonzero rest energy, with E/C² for the resistance to a push\"; `var_vx_rest(E0)`, `rest_form_with_E_s`", sub="derivation code")

    # ---------- antiparticles
    if has(s, r"[Aa]nti-?matter") or has(s, r"\(matter\)", r"matter bins", r"matter reference", r"matter results carry over"):
        if pre == "Q?" and not has(s, r"matter reference"):
            return mk("Q", sub="quotation")
        if has(s, r"σ = \+1 matter", r"σ = [+−-]1 \((anti)?matter\)", r"\((anti)?matter\)$", r"^σ = "):
            return mk("L", attr=A_ANTI, repl="\"σ = +1 (particle)\", \"σ = −1 (antiparticle)\"", sub="symbol definition")
        if has(s, r"matter bins"):
            return mk("L", attr=A_ANTI, repl="\"on the particle bins\"", sub="definition of the bins")
        if has(s, r"matter with one distance", r"matter but with"):
            return mk("L", attr=A_ANTI + "; the pattern = " + A_WHAT, repl="\"an antiparticle is its particle's pattern with one distance imaginary (G4)\"", sub="principle G4 (HINT)")
        if has(s, r"matter results carry over"):
            return mk("L", attr=A_ANTI, repl="\"and the particle's results carry over\"", sub="step")
        if has(s, r"matter reference"):
            return mk("D", attr=A_ANTI, repl="\"beside a particle (not antiparticle) reference\"")
        if has(s, r"GR-UNIVERSAL", r"[Gg]eneral relativity", r"\(GR\)"):
            return mk("G")
        if has(s, r"E5 · One proper-clock rate", r"One proper-clock rate for matter and antimatter; equal readings", r"same proper clock for matter and antimatter IMPORT", r"proper clock shared by matter and antimatter :", r"E7 · Antimatter falls as matter does"):
            return mk("G", flag=True, attr="general relativity's one proper clock (or equal fall) for particles and antiparticles", repl="name it: \"General relativity: ...\" and write \"particles and antiparticles\"")
        if has(s, r"index|item|E4's decay and antimatter|E4: decay, antimatter|GEO-X-18|E4's antimatter"):
            return mk("D", attr=A_ANTI, repl="\"antiparticles\" for \"antimatter\"", sub="where the topic sits")
        return mk("D", attr=A_ANTI, repl="\"particles\" for \"matter\", \"antiparticles\" for \"antimatter\"")

    # ---------- the curvature from "the matter"
    if has(s, r"matter's waves", r"matter_waves_set_curvature", r"matter makes the curvature", r"How the matter makes"):
        if pre == "Q?":
            return mk("Q", amb="CURV", sub="author's quotation")
        if "matter_waves_set_curvature" in s and has(s, r"UG-5 `matter_waves", r"\{\{T:matter_waves_set_curvature\}\} \(UG-5", r"4\.11 UG-5"):
            return mk("L", amb="CURV", sub="card name (a Lean statement to come)")
        return mk("D", amb="CURV")

    # ---------- the source given by a model of matter
    if has(s, r"model of matter", r"source given by matter", r"given by the matter", r"source given by a model"):
        if has(s, r"^Objection|You read T off|A\.5 "):
            return mk("G", sub="objection voiced for general relativity")
        if has(s, r"A critic will take"):
            return mk("G", amb="MODEL")
        return mk("D", amb="MODEL")

    # ---------- the velocity of the matter
    if has(s, r"matter's own velocity", r"velocity of the matter"):
        flag = (not has(s, r"[Gg]eneral relativity|Einstein's is quoted")) or (has(s, r"[Tt]he premise (this|its) mathematics (does )?bears? on") and not has(s, r"premise of general relativity this mathematics"))
        return mk("G", amb="VEL", flag=flag, repl=AMB["VEL"]["repl"])

    # ---------- Document 6 vacuum
    if has(s, r"where there is no matter the source is zero"):
        return mk("G", amb="VAC")

    # ---------- cool / dark matter
    if has(s, r"[Dd]ark matter", r"[Cc]ool matter", r"[Cc]old matter", r"[Mm]atter not (seen|registered)", r"unseen matter", r"seen matter", r"kind of matter outside", r"new kind of matter", r"matter density", r"ordinary matter"):
        if has(s, r"textbook", r"ΛCDM", r"papers call", r"Newton's law", r"Einstein", r"premise of established"):
            return mk("G")
        if has(s, r"flat model's matter density"):
            return mk("G", flag=True, attr="the matter density Ω_m of the flat (ΛCDM) model", repl="\"the flat ΛCDM model's matter density (the papers')\"")
        if has(s, r"^E7 The amount of a galaxy", r"\*Premise:\* the matter not seen"):
            return mk("G", amb="DARK", flag=True, repl="name it: \"The premise of established physics: ...\"")
        if r["pre"] == "Q?":
            return mk("Q")
        return mk("D", amb="DARK")

    # ---------- equal fall: every kind of matter
    if has(s, r"kind of matter", r"all matter in the same way", r"all matter at one place"):
        if has(s, r"cannot carry"):
            return mk("D", amb="FALL")
        if has(s, r"^E1 · Equal fall"):
            return mk("G", amb=None, flag=True, attr="general relativity's GR1", repl="\"E1 · General relativity: equal fall for every pattern, written into one metric\"")
        return mk("G")

    # ---------- along the path (neutrinos)
    if has(s, r"matter along the path", r"Earth's matter", r"through matter", r"matter effects", r"MATTER-DRIVE"):
        if has(s, r"textbook"):
            return mk("G", amb="PATH")
        if has(s, r"matter effects \(IMPORT\)"):
            return mk("G", amb="PATH", flag=True, repl="\"the textbook's matter effects (IMPORT)\" or \"the effects of what lies along the path (IMPORT)\"")
        if has(lt, r"\| R802 \| MATTER-DRIVE"):
            return mk("L", amb="PATH", sub="card id")
        return mk("D", amb="PATH")

    # ---------- light's encounters
    if has(s, r"matter it met"):
        return mk("D", attr="the electron the quantum met (its store on the charge space)", repl="\"the electron it met takes the rest\"")
    if has(s, r"[Ee]ncounters with matter", r"light to matter", r"light with matter", r"Light and matter", r"hadrons on matter"):
        return mk("D", amb="ENC")
    if has(s, r"interaction with matter", r"meet matter", r"downstream in matter"):
        return mk("D", attr="the targets: nuclei and electrons of the material (" + A_WHAT + ")", repl="\"with nuclei\" / \"in the detector's material\"")

    # ---------- matter waves (de Broglie)
    if has(s, r"matter.wave", r"matter wave"):
        if has(s, r"IMPORT"):
            return mk("G", flag=True, attr="the phase rate E₀/ħ of a particle's wave (" + A_E0 + ")", repl="\"the textbook's matter-wave phase (IMPORT)\" or \"the phase E₀∫dτ/ħ of the particle's own wave (IMPORT)\"")
        return mk("D", attr="the clock of the particle's own wave, rate E₀/ħ (" + A_E0 + ")", repl="\"the particle's own wave clock (rate E₀/ħ)\"")

    # ---------- the matter between (Document 9's Arrival)
    if has(s, r"matter between"):
        return mk("L", attr="what lies between the star and the telescope: anything whose charges could absorb the light (" + A_WHAT + ")", repl="\"about what lies between (anything that could absorb the light), not about the clocks and the rulers\"", sub="premise \"Arrival\" (IMPORT)")

    # ---------- continuum premise, action premise
    if has(s, r"matter's law"):
        if has(s, r"\*Premise:\*"):
            return mk("G", flag=True, attr="the continuum premise (established physics)", repl="\"*Premise (established physics):* the equation is the law of every pattern at every separation\"")
        if has(s, r"IMPORT"):
            return mk("G", flag=True, attr="the continuum premise (an IMPORT): the equation holds at every separation", repl="\"the equation is the law of every pattern at every separation (the continuum premise, IMPORT)\"")
        return mk("D", attr="the continuum premise for every pattern (" + A_WHAT + ")", repl="\"the law of every pattern at every separation\"")
    if has(s, r"positive amount of action"):
        if has(s, r"[Gg]eneral relativ"):
            return mk("G")
        return mk("G", flag=True, attr="the premise of established physics that action comes in any positive amount", repl="\"The premise of general relativity: every pattern may hold any positive amount of action at any scale\"")

    # ---------- general relativity's source
    if has(s, r"source of (the )?curvature", r"stress.energy", r"[Ee]nergietensor", r"premises about matter", r"source of matter", r"slowly moving matter", r"matter producing", r"matter that is the source", r"energy density of matter", r"source of the curvature"):
        return mk("G")

    # ---------- other ordinary uses with one reading each
    if has(s, r"other known matter"):
        return mk("D", attr="the known particles (" + A_WHAT + ")", repl="\"light or other known particles\"")
    if has(s, r"round matter"):
        return mk("D", attr="a round body: a round arrangement of amounts of energy (" + A_CA + ")", repl="\"inside a round body\"")
    if has(s, r"hadronic matter"):
        return mk("D", attr="hadrons (" + A_WHAT + ")", repl="\"on hadrons\"")
    if has(s, r"inside matter"):
        return mk("D", attr="the electrons of a sample (stores on the charge space)", repl="\"transport inside a sample\"")
    if has(s, r"residual electric charge in matter"):
        return mk("D", attr="bulk samples of atoms and nuclei (" + A_WHAT + ")", repl="\"residual electric charge in bulk samples\"")
    if has(s, r"light or matter registered"):
        return mk("D", attr="any particle (" + A_WHAT + ")", repl="\"light or other particles registered outside\"")
    if has(s, r"fluid is matter, a set of patterns", r"velocity of matter is read"):
        return mk("D", attr=A_WHAT + " (\"a set of patterns\")", repl="\"the fluid is a set of patterns\" / \"a velocity of the patterns is read\"")
    if has(s, r"The rotation of galaxies needs a new kind of matter"):
        return mk("G", sub="objection voiced for established physics")
    if has(s, r"bodies-and-light balance", r"A point mass has infinite curvature"):
        return mk("G", sub="objection voiced for general relativity")
    if has(s, r"NYC-10"):
        return mk("Q", sub="v15 hint (hints only)")
    if has(s, r"Mass m = 0", r"mass as large as a few MeV"):
        return mk("Q", sub="the listing's (PDG) words")
    if has(s, r"massless-lepton definition"):
        return mk("G", flag=True, attr="the listing's definition with the lepton's rest energy taken as zero", repl="\"the listing's zero-rest-energy-lepton definition (IMPORT)\"")
    if has(s, r"matter coupling"):
        return mk("G")
    if has(s, r"mass outside the author's quotations becomes"):
        return mk("Q", sub="the word mentioned (word list)")
    if has(s, r"Are there any other attributes of larger particles or matter"):
        return mk("Q", sub="the author's question of 27 November 2026")
    if has(s, r"Massenpunkt", r"masses distributed", r"matter producing", r"density ρ of matter", r"matter is exclusively defined", r"felderzeugende"):
        return mk("Q", sub="Einstein's or Schwarzschild's text, or its translation")

    if pre == "Q?":
        return mk("Q")
    return mk("?")


out = []
for r in D["rows"]:
    c = classify(r)
    r2 = dict(r)
    r2.update(c)
    if c["amb"]:
        a = AMB[c["amb"]]
        if not c["attr"]:
            r2["attr"] = a["attr"]
        if not c["repl"] and c["cls"] in ("L", "D", "G"):
            r2["repl"] = a["repl"]
    r2["read_only"] = r["group"].startswith("RO-")
    out.append(r2)

json.dump({"rows": out, "amb": AMB, "files": D["files"]}, open(os.path.join(HERE, "classified.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

from collections import Counter
print(Counter(x["cls"] for x in out))
print("amb:", Counter(x["amb"] for x in out if x["amb"]))
print("flagged G:", sum(1 for x in out if x["cls"] == "G" and x["flag"]))
for x in out:
    if x["cls"] == "?":
        s = x["sentence"]; k = s.find(x["word"])
        print("?", x["id"], x["pre"], x["doc"][:24], os.path.basename(x["file"])[:20], x["line"], "|", s[max(0, k - 90):k + 70])
