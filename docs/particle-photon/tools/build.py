# build.py: assemble the working page particle-photon.html ("The photon") from ..\parts\.
# Adapted from TR\docs\particle-electron\tools\build.py (itself from quark-up's and the relativity series') by
# BUILD-particle-photon, 6 December 2026; the source is not changed. What it does:
#   1. reads every cited Lean declaration from its own file, in one of four roots: the local clone of the public
#      repository lean-proofs (general-relativity; HEAD at tag gr-site-v2.26.0), the local clone of the public
#      repository particle-reconstruction-lean-proofs (HEAD at v1.2.0), the patterns root LEAN\patterns
#      (local only, not public), or a working copy in the index repository (a checked draft or a derivation's scratch
#      of another document); finds its line; copies its statement (from the keyword to the ":=" that opens the
#      proof, or a definition whole) character for character; a public declaration is compared with its copy in
#      its local build root (the gemini root for lean-proofs, the patterns root for the other), drift reported;
#   2. checks that the eight census certificates of edition 3 stand, statement for statement, in editions 1 and 2;
#   3. writes Appendix C (the statements, each only HTML-escaped; docstrings are not printed) and Section 5's
#      table of the proofs with their status and their class;
#   4. puts in the figures (<!--FIG name--> from parts\fig_name.html);
#   5. fills the placeholders of the hand-written parts:
#        {{L:key}}   a cited declaration: a public one links to its line at its release tag; one of the patterns
#                    root is printed as code with a dashed frame; one of a working copy links to that copy;
#        {{LS:key}}  the same, followed by its status word;   {{S:key}} the status word alone;
#        {{T:cN}}    a card still to come (its card in Section 4);
#        {{R:path|text}}  a link to a file of the index repository, relative to this page (must exist);
#        {{D6:anchor|text}}, {{D10:anchor|text}}, {{D9:anchor|text}}  links to Documents 6, 10 and 9 (public
#                    pages), each anchor checked on the local copy in GR-Dec 3;
#   6. joins the parts into the one HTML file.
# A name that cannot be resolved stops the build, and so does a placeholder left unfilled.
# Run: python -I -B -X utf8 build.py
import html
import os
import re
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)                      # TR\docs\particle-photon
TR = os.path.dirname(os.path.dirname(ART))       # TR
GR = os.path.dirname(TR)                         # GR-Dec 3
PARTS = os.path.join(ART, "parts")
OUT = os.path.join(ART, "particle-photon.html")
LP = r"SITES\lean-proofs\general-relativity"
LP_URL = "https://github.com/ChrisBergstromBeamish/lean-proofs/blob/gr-site-v2.26.0/general-relativity/"
LP_LOCAL = r"LEAN\gemini"
PRL = r"SITES\particle-reconstruction-lean-proofs"
PRL_URL = "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/v1.2.0/"
PAT = r"LEAN\patterns"
SITE = "https://chrisbergstrombeamish.github.io/general-relativity/Relativity/Textbook-Solution-Does-Not-Conserve-Energy/"
DOCS = {
    "D6": "Document_6_The_Conservation_Laws_Give_the_Field_Equations.html",
    "D10": ("Document_10_One_Causal_Boundary_for_Every_Observer_Holds_Exactly_Where_the_Integral_of_f_dr_Between_"
            "Them_Is_Zero.html"),
    "D9": ("Document_9_The_Conservation_Laws_Give_the_Clock_Rate_the_Rulers_and_the_Light_Paths_of_a_Round_Star_"
           "That_Does_Not_Turn.html"),
}

ORDER = ["p00_head.html", "p01_top.html", "p02_against.html", "p03_s1.html", "p04_s2.html", "p05_s3.html",
         "p06_s4.html", "p07_s5.html", "p08_s6.html", "p09_s7.html", "p10_appx.html", "p11_tail.html"]

PP, NP, DF = "PROVED, PUBLIC", "PROVED, NOT PUBLIC", "DEFINITION"
SC, FZ, GAP = "PROVED IN SCRATCH, CHECKED", "FROZEN, PROVED IN SCRATCH", "TO COME (DRAFTED WITH GAPS)"
PILL = {DF: "df", PP: "fixed", NP: "np", "TO COME": "tc", SC: "sc", FZ: "sc", GAP: "tc"}

PP_DIR = "particle-patterns/ParticlePatterns/"
ED3 = PP_DIR + "CensusEd3/Batch01.lean"
EDS_OTHER = [PP_DIR + "Census/Batch01.lean", PP_DIR + "CensusEd2/Batch01.lean"]
CAX = "collapse/collapse-from-observation/CollapseFromObservation/ConservationAxiom.lean"
TWT = "collapse/collapse-from-observation/CollapseFromObservation/TripsWholeTurn.lean"
RE = "internal-wave-speed/InternalWaveSpeed/RestEnergy.lean"
PILOT_E1 = "Pilot/Pages/InternalSpaces/Electric/E1/Targets.lean"
LI = "Proofs/SR/LightInertia.lean"
SRF = "Proofs/SR/FromConservation.lean"
FE = "Proofs/General/FieldEquations.lean"
CB = "Proofs/General/CausalBoundary.lean"
MG = "Proofs/General/Merge.lean"
RS = "Proofs/Instances/RoundStar.lean"
BPO = "../build-particle-overview/codex_draft/BuildParticleOverview.lean"
DEC = "../collapse-decay/codex_draft/CollapseDecay.lean"
GB1 = "../general-batch-1/codex_draft/GeneralBatch1.lean"
ASW = "../attr-standing-waves/codex_draft/AttrStandingWaves.lean"
JOIN = "../gr-doc10-causal-boundary/derive/scripts_join/Join.lean"

R10 = "reviewed (REV-10), its corrections applied"
R13 = "reviewed (REV-13, read again by REV-15)"
R14 = "reviewed (REV-14: GENERAL, AGREE AFTER CORRECTION); the published Document 10 still reads 'not yet public'"
NOREV_LP = "public; no independent review on file"
NOREV_PRL = "public; no independent review on file"
LOC = "patterns root, local only, not public"


def X(key, name, root, rel, word, note, point, cls):
    return (key, name, root, rel, word, note, point, cls)


def CERT(row, space):
    name = "%s_%s" % (row, space)
    return X("ed3:" + name, name, "PAT", ED3, NP,
             "edition 3; the same statement at the same line in editions 1 and 2 (checked by this build)", "3.1", "K")


# key, name, root, file, status, note, point, class
#   class: G general; S specific; I an instance (its general form named); K a census certificate (an instance by
#   observation: a constraint at its labels); D a definition; call: held elsewhere, called here;
#   GAP a general statement drafted with named gaps.
DECLS = [
    # 3.1 the observed whole and its census row
    X("Certifies", "Certifies", "PAT", PP_DIR + "Reconciliation.lean", DF,
      "a passing cell needs a reading; an empty list has its own certificate; " + LOC, "3.1", "D"),
    X("admitted_every_value", "admitted_every_value", "PAT", PP_DIR + "Reconciliation.lean", NP,
      "every row, every space; held for the series at pattern-overview 3.2; " + LOC, "3.1", "call"),
    X("alarm_iff", "alarm_iff", "PAT", PP_DIR + "Reconciliation.lean", NP,
      "every row, every space; held at pattern-overview 3.2; " + LOC, "3.1", "call"),
    X("energyUpper_admitted", "energyUpper_admitted", "PAT", PP_DIR + "Images.lean", NP,
      "every u > 0: an upper limit on a rest energy is admitted, with nothing to test; " + LOC, "3.1", "G"),
    X("neutral_window", "neutral_window", "PAT", PP_DIR + "Images.lean", NP,
      "every u: a charge limit is admitted exactly when some whole m has |m| < u; " + LOC, "3.1", "G"),
] + [CERT("r0001", s) for s in ("electric", "spin", "colour", "flavour", "inertia", "gravity", "receiver",
                                 "sector")] + [
    X("build_particle", "build_particle", "WC", BPO, GAP,
      "the one general construction (build-particle-overview c1); its bindings, joint and inventory gaps; its "
      "export on M3 + M1 on the card, not yet in the draft (R702)", "3.1", "GAP"),
    X("constants_procedure", "constants_procedure", "WC", BPO, SC,
      "every allowed set with an agreeing point, every constant, every finite eligible set", "3.1", "call"),
    # 3.2 the empty stores
    X("rest_invariant_superadditive", "rest_invariant_superadditive", "WC", GB1, SC,
      "C1 of attr-amount-of-energy: every real inner-product space, every finite family; checked AGREE, not frozen",
      "3.2", "call"),
    X("photon_empty", "photon_empty", "PRL", RE, PP,
      "every H, C, p, e: its hypothesis hWM is C1 (ii); general in content, its name the photon's; " + NOREV_PRL,
      "3.2", "G"),
    X("photon_excludes_internal_spin", "photon_excludes_internal_spin", "PRL", RE, PP,
      "an instance of C2 at a store of energy Q·ω; " + NOREV_PRL, "3.2", "I"),
    X("inertia_zero_iff", "inertia_zero_iff", "PRL", "Patterns/Analysis/Inertia.lean", PP,
      "G-c's zero kernel for a sum of oscillators (K_I's instance); " + NOREV_PRL, "3.2", "call"),
    X("zero_of_energy_zero", "zero_of_energy_zero", "PRL", "Patterns/Analysis/Variation.lean", PP,
      "G-c's zero kernel on the inertia circle, C1 data (to space-inertia, queue P2); " + NOREV_PRL, "3.2", "call"),
    X("photonZeroWave", "photonZeroWave", "PAT", PILOT_E1, NP,
      "the target's statement (closed by photonZeroWave_proof, Proofs.lean): G-c's zero kernel on the electric line "
      "for every alpha, v, L > 0; the photon is not in its statement; to space-charge without 'photon' in its name; "
      + LOC, "3.2", "call"),
    X("signed_binding", "signed_binding", "PRL", RE, PP,
      "every D and every store energies: one binding b; without NONNEG-BIND a negative entry balances a store; "
      + NOREV_PRL, "3.2", "G"),
    X("wave_exists_iff_int", "wave_exists_iff_int", "PRL", TWT, PP,
      "for s /= 0: a wave on the trips exactly when J/s is an integer (J = 0 for the empty wave), on TRIP-PHASE; "
      "public; no independent review found on file by this build", "3.2", "call"),
    # 3.3 energy and momentum
    X("photon_momentum", "photon_momentum", "LP", LI, PP,
      "LI-1: every C > 0, H >= 0, P; every direction by substitution; " + NOREV_LP, "3.3", "G"),
    X("light_box_momentum", "light_box_momentum", "LP", LI, PP,
      "LI-2: two equal inputs on one line, an instance of C1 with SR-L12, SR-L14; " + NOREV_LP, "3.3", "I"),
    X("light_box_inertia", "light_box_inertia", "LP", LI, PP,
      "LI-3: an instance as LI-2; " + NOREV_LP, "3.3", "I"),
    X("energy_function", "energy_function", "LP", SRF, PP, "SR-L12; " + NOREV_LP, "3.3", "call"),
    X("work_identity", "work_identity", "LP", SRF, PP, "SR-L14; " + NOREV_LP, "3.3", "call"),
    # 3.4 two directions
    X("existing_readings_carry_iff", "existing_readings_carry_iff", "WC", ASW, SC,
      "attr-standing-waves C5: how the decision is made (checked AGREE; not frozen)", "3.4", "call"),
    # 3.5 the ray
    X("light_path", "light_path", "LP", FE, PP, "Document 6, 3.5 (ii), (iii); " + R10, "3.5", "call"),
    X("free_path", "free_path", "LP", FE, PP, "Document 6, 3.5 (ii); " + R10, "3.5", "call"),
    X("light_signal_time", "light_signal_time", "LP", FE, PP, "Document 6, 3.5 (iii); " + R13, "3.5", "call"),
    X("ray_frequency_from_crests", "ray_frequency_from_crests", "LP", FE, PP,
      "Document 6, 3.5 (iii): from the crests, with no relation between energy and frequency; " + R13, "3.5",
      "call"),
    X("roundStar_light_path", "roundStar_light_path", "LP", RS, PP,
      "Document 9's round star: an instance of Document 6, 3.5 (iii); L there is the star's length, with L <= R; "
      "there is no difference between inside and outside L (Section 6)",
      "3.5", "I"),
    # 3.6 the causal boundary
    X("own_length_surface_of_every_observer", "own_length_surface_of_every_observer", "LP", CB, PP,
      "Document 10, 3.1; " + R10, "3.6", "call"),
    X("registration_edge_of_every_observer", "registration_edge_of_every_observer", "LP", CB, PP,
      "Document 10, 3.5 (i); " + R10, "3.6", "call"),
    X("merge_of_own_surfaces", "merge_of_own_surfaces", "LP", MG, PP, "Document 10, 3.2, MERGE; " + R14, "3.6",
      "call"),
    X("own_surfaces_one_iff_fdr_zero", "own_surfaces_one_iff_fdr_zero", "LP", MG, PP,
      "Document 10, (M6); " + R14, "3.6", "call"),
    X("join_of_own_surface_and_registration_edge", "join_of_own_surface_and_registration_edge", "WC", JOIN, FZ,
      "JOIN-1, gr-doc10-causal-boundary card c4.2: frozen 6 December 2026, 06:38 PST (plan/FROZEN.json); proved in "
      "the derivation's scratch, its check AGREE ((iv) after correction)", "3.6", "call"),
    # 3.7 E = h nu
    X("planck_fixes_scale", "planck_fixes_scale", "LP", SRF, PP, "SR-L26: algebra only; " + NOREV_LP, "3.7",
      "G"),
    X("scale_closed_by_unmarked", "scale_closed_by_unmarked", "LP", SRF, PP,
      "SR-L25: on S-I (registry 1.0 as read, unconfirmed); " + NOREV_LP, "3.7", "G"),
    # 3.8 its own antiparticle
    X("reverse", "reverse", "PAT", PP_DIR + "Reversal.lean", DF,
      "the reversal on the seven spaces (attr-antiparticle C1); " + LOC, "3.8", "D"),
    X("charge_odd", "charge_odd", "PAT", PP_DIR + "Reversal.lean", NP,
      "S4: reviewed under the Iron Man protocol (particle-patterns README); " + LOC, "3.8", "call"),
    X("stores_even", "stores_even", "PAT", PP_DIR + "Reversal.lean", NP,
      "S4: reviewed under the Iron Man protocol (particle-patterns README); " + LOC, "3.8", "call"),
    X("light_label_every_frame", "light_label_every_frame", "PAT", PP_DIR + "AntiParityDecide.lean", NP,
      "ANTI-P2: reviewed, its findings applied (attr-antiparticle C7); " + LOC, "3.8", "call"),
    X("ratio_and_no_preference_give_odd", "ratio_and_no_preference_give_odd", "PAT",
      PP_DIR + "TwoPhotonParity.lean", NP,
      "TPP-1 (attr-antiparticle C8; its counter's response P2 IMPORT); no independent review on file; " + LOC,
      "3.8", "call"),
    # 3.9 emission and capture
    X("collapse_keeps_of_conservation", "collapse_keeps_of_conservation", "PAT", CAX, NP,
      "A3 item 5 with ROLLS-OCCUR at the input that collapses (reviewed, CHECK-LIB-ROLLS-OCCUR-AT); " + LOC, "3.9",
      "call"),
    # 3.10 two alike beams
    X("rotation_invariant_arrays", "rotation_invariant_arrays", "PAT", PP_DIR + "TwoPhotonParity.lean", NP,
      "PQ-1: called by card c3's step 1; no independent review on file; " + LOC, "3.10", "G"),
    # 3.11 stability
    X("stable_iff_no_separating_option", "stable_iff_no_separating_option", "WC", DEC, SC,
      "collapse-decay D-2 (ii): every event, on OCCUPY (UNTRACED) and ROLLS-OCCUR at the parent's own wave", "3.11",
      "call"),
]

TO_COME = {
    "c1": ("THE INSTANCE (this document)", "photon_instance"),
    "c2": ("GENERAL, pure mathematics (this document)", "transverse_plane"),
    "c3": ("GENERAL, pure mathematics (this document)", "direction_free_pair_even"),
    "c4": ("C2, held by attr-amount-of-energy", "co_moving_stores_empty"),
    "c5": ("X-2, held by force-carrying-excitation", "holders_inventory_across_collapses"),
}

POINT_TITLES = {
    "3.1": "The observed whole and its census row",
    "3.2": "Every store that moves with light is empty",
    "3.3": "Energy and momentum",
    "3.4": "Two directions across the ray",
    "3.5": "Gravity through the clocks and the rulers",
    "3.6": "Each observer's causal boundary",
    "3.7": "E = hν",
    "3.8": "Its own antiparticle",
    "3.9": "Emission and capture",
    "3.10": "Two alike beams",
    "3.11": "Stability",
}
GATE_WORD = {"G": "GENERAL", "S": "SPECIFIC", "I": "INSTANCE (its general form named in the note)",
             "K": "INSTANCE (a census certificate: a constraint at its labels)", "D": "DEFINITION",
             "call": "called (held elsewhere)", "GAP": "GENERAL, drafted with named gaps (held elsewhere)"}

E = html.escape
DECL_RE = (r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial)\s+)*"
           r"(theorem|lemma|def|abbrev|structure)\s+%s(?=[\s:({\[])")


def root_path(root, rel):
    if root == "WC":
        return os.path.normpath(os.path.join(ART, rel.replace("/", os.sep)))
    base = {"LP": LP, "PRL": PRL, "PAT": PAT}[root]
    return os.path.join(base, rel.replace("/", os.sep))


def url_of(root, rel, line):
    return (LP_URL if root == "LP" else PRL_URL) + rel + "#L%d" % line


def statement_of(lines, i, kind):
    """From line i (0-based): a theorem to the ':=' that opens its proof at bracket depth 0; a definition
    to the first blank line or docstring after it."""
    out = []
    if kind in ("theorem", "lemma"):
        depth = 0
        for ln in lines[i:]:
            cut = None
            j = 0
            while j < len(ln):
                ch = ln[j]
                if ch in "([{⟨":
                    depth += 1
                elif ch in ")]}⟩":
                    depth -= 1
                elif ln.startswith(":=", j) and depth == 0:
                    if re.match(r"\s*let\s", ln) and ":=" not in ln[:j]:
                        j += 2
                        continue
                    cut = j
                    break
                j += 1
            if cut is not None:
                out.append(ln[:cut].rstrip())
                break
            out.append(ln.rstrip())
        return "\n".join(out).rstrip()
    for k, ln in enumerate(lines[i:]):
        if k > 0 and (not ln.strip() or ln.lstrip().startswith("/--") or ln.lstrip().startswith("/-!")
                      or ln.startswith("instance") or ln.startswith("theorem")):
            break
        out.append(ln.rstrip())
    return "\n".join(out).rstrip()


def find_decl(path, name):
    with open(path, encoding="utf-8") as fh:
        lines = fh.read().replace("\r", "").split("\n")
    pat = re.compile(DECL_RE % re.escape(name))
    hits = [k for k, ln in enumerate(lines) if pat.match(ln)]
    if len(hits) != 1:
        raise SystemExit("not one declaration of %s in %s: %d" % (name, path, len(hits)))
    k = hits[0]
    kind = pat.match(lines[k]).group(1)
    return k + 1, kind, statement_of(lines, k, kind)


def load_decls():
    cards, drift = {}, []
    for key, name, root, rel, word, note, point, cls in DECLS:
        if key in cards:
            raise SystemExit("listed twice: " + key)
        path = root_path(root, rel)
        if not os.path.isfile(path):
            raise SystemExit("no file for %s: %s" % (key, path))
        line, kind, st = find_decl(path, name)
        if "msg_" in st:
            raise SystemExit("a message number in the statement of " + key)
        d = {"key": key, "name": name, "root": root, "file": rel, "word": word, "note": note, "point": point,
             "cls": cls, "line": line, "kind": kind, "statement": st}
        if root in ("LP", "PRL"):
            d["url"] = url_of(root, rel, line)
            local = os.path.join(LP_LOCAL if root == "LP" else PAT, rel.replace("/", os.sep))
            if os.path.isfile(local):
                try:
                    if find_decl(local, name)[2] != st:
                        drift.append(key)
                except SystemExit as exc:
                    drift.append("%s (%s)" % (key, exc))
        cards[key] = d
    return cards, drift


def census_same(cards):
    """The eight certificates of edition 3 against editions 1 and 2: same statement, same line."""
    bad = []
    for d in cards.values():
        if d["cls"] != "K":
            continue
        for rel in EDS_OTHER:
            line, _k, st = find_decl(os.path.join(PAT, rel.replace("/", os.sep)), d["name"])
            if st != d["statement"] or line != d["line"]:
                bad.append("%s in %s" % (d["name"], rel))
    return bad


def lines_code(st):
    return "\n".join("<code>%s</code>" % E(ln) for ln in st.split("\n"))


def pill(word):
    return '<span class="pill %s">%s</span>' % (PILL[word], word)


def repo_name(root):
    return "lean-proofs, gr-site-v2.26.0" if root == "LP" else "particle-reconstruction-lean-proofs, v1.2.0"


def link(d):
    n = E(d["name"])
    if d["root"] in ("LP", "PRL"):
        return '<a class="ll" href="%s"><code>%s</code></a>' % (E(d["url"]), n)
    if d["root"] == "WC":
        return '<a class="wc" href="%s"><code>%s</code></a>' % (E(d["file"]), n)
    return '<code class="np">%s</code>' % n


def where(d):
    if d["root"] in ("LP", "PRL"):
        return '<a class="ll" href="%s"><code>%s</code>, line %d</a> (%s)' % (E(d["url"]), E(d["file"]), d["line"],
                                                                             E(repo_name(d["root"])))
    if d["root"] == "WC":
        return ('<a class="wc" href="%s"><code>%s</code></a>, line %d (a working copy in the index repository)'
                % (E(d["file"]), E(d["file"][3:]), d["line"]))
    return '<code>%s</code>, line %d (patterns root, local only, not public)' % (E(d["file"]), d["line"])


def read_part(name):
    path = os.path.join(PARTS, name)
    if not os.path.isfile(path):
        raise SystemExit("no part %s" % path)
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def main():
    cards, drift = load_decls()
    csame = census_same(cards)
    if csame:
        raise SystemExit("census certificates differ between editions: " + ", ".join(csame))
    doc_ids = {}
    for k, fn in DOCS.items():
        with open(os.path.join(GR, fn), encoding="utf-8") as fh:
            doc_ids[k] = set(re.findall(r'\sid="([^"]+)"', fh.read()))

    text = ""
    for name in ORDER:
        t = read_part(name)
        text += t if t.endswith("\n") else t + "\n"
    for fig in sorted(set(re.findall(r"<!--FIG ([A-Za-z0-9_-]+)-->", text))):
        text = text.replace("<!--FIG %s-->" % fig, read_part("fig_%s.html" % fig))

    used = Counter()
    tc_used = Counter()

    def rep_l(m):
        kind, n = m.group(1), m.group(2).strip()
        if n not in cards:
            raise SystemExit("{{%s:%s}}: not a cited declaration (DECLS)" % (kind, n))
        used[n] += 1
        s = link(cards[n])
        if kind == "LS":
            s += " " + pill(cards[n]["word"])
        return s

    def rep_s(m):
        n = m.group(1).strip()
        if n not in cards:
            raise SystemExit("{{S:%s}}: not a cited declaration" % n)
        used[n] += 1
        return pill(cards[n]["word"])

    def rep_t(m):
        n = m.group(1).strip()
        if n not in TO_COME:
            raise SystemExit("{{T:%s}}: not a card of this page" % n)
        tc_used[n] += 1
        short, lean = TO_COME[n]
        return '<a class="tcl" href="#card-%s"><code>%s</code> (%s)</a> %s' % (n, E(lean), n, pill("TO COME"))

    def rep_r(m):
        rel, label = m.group(1).strip(), m.group(2).strip()
        path = os.path.normpath(os.path.join(ART, rel.replace("/", os.sep)))
        if not os.path.isfile(path):
            raise SystemExit("{{R:%s|...}}: no such file in the index repository" % rel)
        return '<a class="wc" href="%s">%s</a>' % (E(rel), label)

    def rep_doc(m):
        k, anchor, label = m.group(1), m.group(2).strip(), m.group(3).strip()
        if anchor and anchor not in doc_ids[k]:
            raise SystemExit("{{%s:%s|...}}: no id %s on the local copy" % (k, anchor, anchor))
        return '<a class="d6" href="%s">%s</a>' % (E(SITE + DOCS[k] + ("#" + anchor if anchor else "")), label)

    text = re.sub(r"\{\{(LS|L):([^}|]+)\}\}", rep_l, text)
    text = re.sub(r"\{\{S:([^}|]+)\}\}", rep_s, text)
    text = re.sub(r"\{\{T:([^}|]+)\}\}", rep_t, text)
    text = re.sub(r"\{\{R:([^}|]+)\|([^}]+)\}\}", rep_r, text)
    text = re.sub(r"\{\{(D6|D10|D9):([^}|]*)\|([^}]+)\}\}", rep_doc, text)
    left = re.findall(r"\{\{[^}]*\}\}|\{\{|<!--FIG[^>]*-->", text)
    if left:
        raise SystemExit("unfilled: " + ", ".join(sorted(set(left))))

    blocks = []
    for point in sorted(POINT_TITLES, key=lambda p: int(p.split(".")[1])):
        ds = [d for d in cards.values() if d["point"] == point]
        if not ds:
            continue
        blocks.append('<h3 id="cg-%s">%s</h3>' % (point.replace(".", ""),
                                                  E("Point %s · %s" % (point, POINT_TITLES[point]))))
        for d in ds:
            kindw = "definition" if d["kind"] in ("def", "abbrev", "structure") else "theorem"
            note = (" · " + E(d["note"])) if d["note"] else ""
            body = '<pre class="src">%s</pre>' % lines_code(d["statement"])
            blocks.append('<div class="card" id="c-%s"><h4><code>%s</code></h4>'
                          '<p class="gl">%s · %s · class: %s%s · %s</p>%s</div>'
                          % (E(d["key"].replace(":", "-")), E(d["name"]), kindw, pill(d["word"]),
                             E(GATE_WORD[d["cls"]]), note, where(d), body))
    appx = "\n".join(blocks)

    rows = []
    for d in cards.values():
        if d["kind"] in ("def", "abbrev", "structure"):
            continue
        rows.append('<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>'
                    % (E(d["point"]), link(d), where(d), pill(d["word"]), E(GATE_WORD[d["cls"]]),
                       E(d["note"]) if d["note"] else ""))
    tc_rows = []
    for n, (short, lean) in TO_COME.items():
        tc_rows.append('<tr><td>%s</td><td><a class="tcl" href="#card-%s"><code>%s</code></a></td><td>%s</td>'
                       '<td>%s</td></tr>' % (E(n), E(n), E(lean), E(short), pill("TO COME")))
    text = text.replace("<!--APPXC-->", appx).replace("<!--S5TABLE-->", "\n".join(rows))
    text = text.replace("<!--S5TOCOME-->", "\n".join(tc_rows))
    text = text.replace("<!--NDECLS-->", str(len(cards)))
    left = re.findall(r"<!--(?:APPXC|S5TABLE|S5TOCOME|N[A-Z]+)-->", text)
    if left:
        raise SystemExit("unfilled: " + ", ".join(sorted(set(left))))
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    words = Counter(d["word"] for d in cards.values())
    classes = Counter(d["cls"] for d in cards.values())
    never = [n for n in cards if not used[n]]
    print("wrote", OUT)
    print("bytes", len(text.encode("utf-8")), "declarations", len(cards), dict(words))
    print("classes", dict(classes))
    print("census certificates: edition 3's eight stand unchanged in editions 1 and 2")
    print("cards to come cited:", dict(tc_used))
    print("statements that differ between a public clone and its local build root:", drift or "none")
    if never:
        print("NOTE declared but never cited in the text:", ", ".join(never))


if __name__ == "__main__":
    main()
