# build.py: assemble the working page particle-gluon.html ("The gluon") from ..\parts\.
# Adapted from TR\docs\particle-electron\tools\build.py (itself from quark-up's, quark-attributes', force-gravity-
# overlap's and GR-Dec 3\doc3's) by BUILD-particle-gluon, 6 December 2026; the sources are not changed. Changes:
# the page's name; its declarations; a second public root (the lean-proofs repository at its release tag
# gr-site-v2.26.0, for Document 5's theorems); a namespaced declaration name ("Pilot.Closed.x") is matched whole.
# What it does:
#   1. reads every cited Lean declaration from its own file, in one of four roots: the local clone of the public
#      repository particle-reconstruction-lean-proofs (its HEAD is v1.2.0), the local clone of the public
#      repository lean-proofs (its HEAD is the tag gr-site-v2.26.0), the patterns root LEAN\patterns
#      (local only, not public), or a working copy in the index repository (a checked draft of another document,
#      proved in scratch, not frozen); finds its line; copies its statement (from the keyword to the ":=" that
#      opens the proof, or a definition whole) character for character; a public declaration of the particle
#      repository is compared with its copy in the patterns root (drift is reported);
#   2. checks that the eight census certificates of the gluon's row in edition 3 stand, statement for statement,
#      at the same lines in editions 1 and 2;
#   3. writes Appendix C (the statements, each only HTML-escaped; docstrings are not printed) and Section 5's
#      table of the proofs with their status and their class;
#   4. puts in the figures (<!--FIG name--> from parts\fig_name.html);
#   5. fills the placeholders of the hand-written parts:
#        {{L:key}}   a cited declaration: a public one links to its line in its public repository at its tag;
#                    one of the patterns root is printed as code with a dashed frame; one of a working copy links
#                    to that copy in the index repository;
#        {{LS:key}}  the same, followed by its status word;   {{S:key}} the status word alone;
#        {{C:key}}   a link to its statement in Appendix C;
#        {{T:cN}}    a card of this document, or held elsewhere and still to come (its card in Section 4);
#        {{R:path|text}}  a link to a file of the index repository, relative to this page (must exist);
#        {{D6:anchor|text}}  a link to Document 6 (public page), the anchor checked on the local copy;
#   6. joins the parts into the one HTML file.
# A name that cannot be resolved stops the build, and so does a placeholder left unfilled.
# Run: python -I -B -X utf8 build.py
import html
import os
import re
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)                      # TR\docs\particle-gluon
TR = os.path.dirname(os.path.dirname(ART))       # TR
GR = os.path.dirname(TR)                         # GR-Dec 3
PARTS = os.path.join(ART, "parts")
OUT = os.path.join(ART, "particle-gluon.html")
PUB = r"SITES\particle-reconstruction-lean-proofs"
PUB_URL = "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/v1.2.0/"
LPR = r"SITES\lean-proofs\general-relativity"
LP_URL = "https://github.com/ChrisBergstromBeamish/lean-proofs/blob/gr-site-v2.26.0/general-relativity/"
PAT = r"LEAN\patterns"
D6_URL = ("https://chrisbergstrombeamish.github.io/general-relativity/Relativity/Textbook-Solution-Does-Not-"
          "Conserve-Energy/Document_6_The_Conservation_Laws_Give_the_Field_Equations.html")
D6_LOCAL = os.path.join(GR, "Document_6_The_Conservation_Laws_Give_the_Field_Equations.html")

ORDER = ["p00_head.html", "p01_top.html", "p02_against.html", "p03_s1.html", "p04_s2.html", "p05_s3.html",
         "p06_s4.html", "p07_s5.html", "p08_s6.html", "p09_s7.html", "p10_appx.html", "p11_tail.html"]

PP, NP, DF = "PROVED, PUBLIC", "PROVED, NOT PUBLIC", "DEFINITION"
PL = "PLACED, NOT PUBLIC"
SC, GAP = "PROVED IN SCRATCH, CHECKED", "TO COME (DRAFTED WITH GAPS)"
PILL = {DF: "df", PP: "fixed", NP: "np", PL: "np", "TO COME": "tc", SC: "sc", GAP: "tc"}

PP_DIR = "particle-patterns/ParticlePatterns/"
ED3 = PP_DIR + "CensusEd3/Batch01.lean"
EDS_OTHER = [PP_DIR + "Census/Batch01.lean", PP_DIR + "CensusEd2/Batch01.lean"]
CFO = "collapse/collapse-from-observation/CollapseFromObservation/"
TWT = CFO + "TripsWholeTurn.lean"
TC = CFO + "TripsColour.lean"
CAX = CFO + "ConservationAxiom.lean"
RE = "internal-wave-speed/InternalWaveSpeed/RestEnergy.lean"
UPC = "quarks/Quarks/Up/Colour.lean"
COL = "Patterns/Analysis/Colour.lean"
ALG = "Patterns/Finite/Algebra.lean"
BPO = "../build-particle-overview/codex_draft/BuildParticleOverview.lean"
GB1 = "../general-batch-1/codex_draft/GeneralBatch1.lean"
GB2 = "../general-batch-2/codex_draft/GeneralBatch2.lean"
ASW = "../attr-standing-waves/codex_draft/AttrStandingWaves.lean"
PCM = "../pattern-colour/codex_draft/PatternMath.lean"
SSP = "../space-spin/codex_draft/SpinS1.lean"
DC6 = "../space-colour/derive/scripts/fix/DeriveColourC6.lean"
CK6 = "../space-colour/reviews/check_colour_c6_scripts/CheckColourC6.lean"


def X(key, name, root, rel, word, note, point, cls):
    return (key, name, root, rel, word, note, point, cls)


def CERT(space):
    name = "r0002_%s" % space
    return X("ed3:" + name, name, "PAT", ED3, NP,
             "edition 3; the same statement at the same line in editions 1 and 2 (checked by this build)", "3.1", "K")


# key, name, root, file, status, note, point, class
#   class: G general; S specific (a read-back of listed data); K an instance by observation (a census certificate:
#   a constraint at its labels); A arithmetic on the comparison side (IMPORT); D a definition; call: held
#   elsewhere, called here; GAP a general statement drafted with named gaps (held elsewhere).
DECLS = [
    # 3.1 the census row; what is observed
    X("Certifies", "Certifies", "PAT", PP_DIR + "Reconciliation.lean", DF,
      "a passing cell needs a reading; an empty list has its own certificate", "3.1", "D"),
    X("admitted_every_value", "admitted_every_value", "PAT", PP_DIR + "Reconciliation.lean", NP,
      "every row, every space; held for the series at pattern-overview 3.2", "3.1", "call"),
    X("alarm_iff", "alarm_iff", "PAT", PP_DIR + "Reconciliation.lean", NP,
      "every row, every space; held at pattern-overview 3.2", "3.1", "call"),
] + [CERT(s) for s in ("electric", "spin", "colour", "flavour", "inertia", "gravity", "receiver", "sector")] + [
    X("unrouted_no_reading", "unrouted_no_reading", "WC", PCM, SC,
      "pattern-colour C1, held there (checked, AGREE); the four spaces the census routes nothing to", "3.1",
      "call"),
    X("sc:r0002", "r0002", "PAT", PP_DIR + "SpinCompositionEd3/Rows01.lean", NP,
      "a read-back of the row's spin label and cells (edition 3)", "3.1", "S"),
    X("row0002", "row0002", "PAT", PP_DIR + "CompositionEd3/Rows01.lean", NP,
      "a read-back of the row's composition operand and its tests (edition 3)", "3.1", "S"),
    X("w0002", "w0002", "PAT", PP_DIR + "CompositionEd3/Values.lean", DF, "the row's operand, as listed", "3.1",
      "D"),
    X("pair_0002_0002", "pair_0002_0002", "PAT", PP_DIR + "PairsEd3.lean", NP,
      "a read-back of the row compared with itself (edition 3)", "3.1", "S"),
    X("build_particle", "build_particle", "WC", BPO, GAP,
      "the one general construction (build-particle-overview c1); its joint, inventory and bindings gaps", "3.1",
      "GAP"),
    # 3.2 electric
    X("lattice_iff", "lattice_iff", "PAT", PP_DIR + "Images.lean", NP, "every rational q", "3.2", "G"),
    X("electric_return", "electric_return", "PAT", PP_DIR + "Images.lean", NP,
      "every rational q: admitted exactly when the electric return multiplier is 1", "3.2", "G"),
    X("wave_exists_iff_wholeTurn", "wave_exists_iff_wholeTurn", "PUB", TWT, PP,
      "a wave on the trips exists exactly when the whole-turn test passes", "3.2", "call"),
    X("net_count_integrality", "net_count_integrality", "PAT", PP_DIR + "Composition.lean", NP,
      "every u, d: the series' one holder of the thirds statement (quark-attributes c2)", "3.2", "call"),
    # 3.3 spin
    X("spin_projection", "spin_projection", "PAT", PP_DIR + "Images.lean", NP,
      "every rational j: admitted exactly when 2j is a natural number on a winding", "3.3", "G"),
    X("spin_energy_zero_winding", "spin_energy_zero_winding", "WC", SSP, SC,
      "space-spin 3.4 (ii): the kernel on every winding; the merged draft, checked", "3.3", "call"),
    # 3.4 rest energy and stores
    X("rest_invariant_superadditive", "rest_invariant_superadditive", "WC", GB1, SC,
      "attr-amount-of-energy C1 (the draft of general-batch-1, checked AGREE; not frozen)", "3.4", "call"),
    X("photon_empty", "photon_empty", "PUB", RE, PP,
      "C2's key step: H = C p, e >= 0 and e^2 <= H^2 - (C p)^2 give e = 0; held by attr-amount-of-energy", "3.4",
      "call"),
    X("signed_binding", "signed_binding", "PUB", RE, PP,
      "every D and every store energies: one binding b (the conclusion fails without NONNEG-BIND)", "3.4", "call"),
    X("inertia_zero_iff", "inertia_zero_iff", "PUB", "Patterns/Analysis/Inertia.lean", PP,
      "every store with every frequency positive: zero energy exactly when empty", "3.4", "call"),
    X("colour_wave_cone", "colour_wave_cone", "WC", GB2, SC,
      "space-colour c1: the slice laws (the cone; zero energy exactly for the zero datum) and the realization",
      "3.4", "call"),
    X("harmonic_frequency", "harmonic_frequency", "PUB", COL, PP, "space-colour 3.2: the frequency of a harmonic",
      "3.4", "call"),
    # 3.5 colour
    X("colour_cone", "colour_cone", "PUB", ALG, PP, "space-colour 3.3: the directional energies and the cone",
      "3.5", "call"),
    X("twisted_reconstruction", "twisted_reconstruction", "PUB", COL, PP,
      "space-colour 3.2: the twisted datum from its coefficients (III-61's 2N amplitudes)", "3.5", "call"),
    X("line_count_iff", "line_count_iff", "WC", GB2, SC, "space-colour 3.6: every number of lines from the fewest up",
      "3.5", "call"),
    X("select_form_colour", "select_form_colour", "PAT", "Patterns/Round2/SpaceColour.lean", PL,
      "space-colour c6 (i): sufficient, not unique; frozen, placed, verified", "3.5", "call"),
    X("continuous_unit_sign_const", "continuous_unit_sign_const", "WC", DC6, SC,
      "space-colour 3.13: X-value = 0 on one real value (DERIVE-COLOUR-C6, checked)", "3.5", "call"),
    X("eight_only_su3", "eight_only_su3", "WC", DC6, SC,
      "space-colour 3.13: among the natural values only d^2 - 1 reaches eight, at d = 3", "3.5", "call"),
    X("level_eight_iff", "level_eight_iff", "WC", CK6, SC, "space-colour 3.13: g^2 - 1 = 8 exactly when g = 3",
      "3.5", "call"),
    X("traceless_hermitian_dimension_goal_closed", "Pilot.Closed.traceless_hermitian_dimension_goal_closed", "PUB",
      "Pilot/MF/Traceless.lean", PP,
      "the comparison side: the real dimension of the traceless Hermitian 3 x 3 arrays; carries nothing here",
      "3.5", "A"),
    X("alternating_three_count", "alternating_three_count", "PUB", ALG, PP,
      "the comparison side (DEF C-1, CL4's arithmetic); carries nothing here", "3.5", "A"),
    # 3.6 standing alone
    X("domain_tests_general", "domain_tests_general", "WC", ASW, SC,
      "attr-standing-waves C3, held there (checked AGREE; register R264)", "3.6", "call"),
    X("positive_odds_iff", "positive_odds_iff", "PAT", CFO + "DefinedOptions.lean", NP,
      "every finite option set: positive odds exactly when the option passes and its factor is nonzero", "3.6",
      "call"),
    X("free_separation_work", "free_separation_work", "PUB", UPC, PP,
      "on the C-loop premise (UNTRACED); unify-strong 3.1, held by force-strong-overlap", "3.6", "call"),
    X("electric_thirds", "electric_thirds", "PAT", PP_DIR + "Confinement.lean", NP, "CONFINE-1; cited", "3.6",
      "call"),
    X("separated_electric", "separated_electric", "PAT", PP_DIR + "Confinement.lean", NP,
      "CONFINE-1; SPECIFIC by the number test, its general form attr-standing-waves C3", "3.6", "call"),
    X("circuit_closing_excludes_zero", "circuit_closing_excludes_zero", "PUB", TC, PP,
      "space-colour 3.8: the circuit with its sign closes only at a nonzero reading", "3.6", "call"),
    X("empty_signal", "empty_signal", "PUB", "Patterns/Analysis/Receivers.lean", PP,
      "pattern-colour 3.5: no outgoing product, no yield (CL5's fixture)", "3.6", "call"),
    # 3.7 the reversal
    X("reflection", "reflection", "PUB", UPC, PP,
      "space-colour 3.7: the marked reflection (held today in the up quark's colour file; moved by quark-up c1)",
      "3.7", "call"),
    X("reverse", "reverse", "PAT", PP_DIR + "Reversal.lean", DF, "attr-antiparticle 3.1: the reversal on the seven spaces",
      "3.7", "D"),
    X("twice", "twice", "PAT", PP_DIR + "Reversal.lean", NP, "attr-antiparticle 3.1 (i); reviewed", "3.7", "call"),
    X("stores_even", "stores_even", "PAT", PP_DIR + "Reversal.lean", NP, "attr-antiparticle 3.1 (iii); reviewed",
      "3.7", "call"),
    # 3.8 emitted and taken up; what acts
    X("at_once_from_energy", "at_once_from_energy", "LP", "Proofs/General/AtOnce.lean", PP,
      "Document 5, Theorem A, on H1 to H4 (REV-11, its corrections applied)", "3.8", "call"),
    X("delayed_law_breaks_energy", "delayed_law_breaks_energy", "LP", "Proofs/General/AtOnce.lean", PP,
      "Document 5, Theorem B, on H1 (a HYPOTHESIS), H2, H5 and U", "3.8", "call"),
    X("collapse_keeps_of_conservation", "collapse_keeps_of_conservation", "PAT", CAX, NP,
      "A3 with ROLLS-OCCUR at the input that collapses (reviewed, CHECK-LIB-ROLLS-OCCUR-AT)", "3.8", "call"),
    X("history_total_kept", "history_total_kept", "WC", GB2, SC,
      "geometry-baryon-constraints C1: the totals of the readings kept along every history", "3.8", "call"),
    X("no_overlap_no_force", "no_overlap_no_force", "PAT", "forces/Forces/Shared/CollapseOffset.lean", NP,
      "F-9's carrier: a symmetric wave and a uniform factor give no offset (unify-strong 3.7)", "3.8",
      "call"),
    # 3.10 constants and the decision
    X("constants_procedure", "constants_procedure", "WC", BPO, SC,
      "every allowed set with an agreeing point, every constant, every finite eligible set", "3.10", "call"),
    X("existing_readings_carry_iff", "existing_readings_carry_iff", "WC", ASW, SC,
      "attr-standing-waves C5, held there (checked AGREE)", "3.10", "call"),
]

TO_COME = {
    "c1": ("THE INSTANCE", "gluon_instance"),
    "c3": ("B-6, the colour exchanges (held by unify-strong, a stub)", "colour_exchanges"),
    "c4": ("C2, held by attr-amount-of-energy", "co_moving_stores_empty"),
}

POINT_TITLES = {
    "3.1": "The census row, and what is observed",
    "3.2": "Electric",
    "3.3": "Spin",
    "3.4": "Rest energy and stores",
    "3.5": "Colour",
    "3.6": "Standing alone",
    "3.7": "The reversal",
    "3.8": "Emitted and taken up, and what acts",
    "3.10": "Constants and the decision",
}
GATE_WORD = {"G": "GENERAL", "S": "SPECIFIC (a read-back of listed data)",
             "K": "INSTANCE (a census certificate: a constraint at its labels)",
             "A": "ARITHMETIC on the comparison side (IMPORT); carries nothing here", "D": "DEFINITION",
             "call": "called (held elsewhere)", "GAP": "GENERAL, drafted with named gaps (held elsewhere)"}

E = html.escape
DECL_RE = (r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial)\s+)*"
           r"(theorem|lemma|def|abbrev|structure)\s+%s(?=[\s:({\[]|$)")


def root_path(root, rel):
    if root == "WC":
        return os.path.normpath(os.path.join(ART, rel.replace("/", os.sep)))
    base = {"PUB": PUB, "LP": LPR, "PAT": PAT}[root]
    return os.path.join(base, rel.replace("/", os.sep))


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
                      or ln.startswith("instance") or ln.startswith("theorem") or ln.startswith("def ")):
            break
        out.append(ln.rstrip())
        if k > 60:
            out.append("  ...")
            break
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
        if root == "PUB":
            d["url"] = PUB_URL + rel + "#L%d" % line
            local = os.path.join(PAT, rel.replace("/", os.sep))
            if os.path.isfile(local):
                try:
                    if find_decl(local, name)[2] != st:
                        drift.append(key)
                except SystemExit:
                    drift.append(key + " (not found in the patterns root's copy)")
        if root == "LP":
            d["url"] = LP_URL + rel + "#L%d" % line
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
    """Each line of a Lean statement in its own code element, so that every line reads as code."""
    return "\n".join("<code>%s</code>" % E(ln) for ln in st.split("\n"))


def pill(word):
    return '<span class="pill %s">%s</span>' % (PILL[word], word)


def short(name):
    return name.split(".")[-1]


def link(d):
    n = E(short(d["name"]))
    if d["root"] in ("PUB", "LP"):
        return '<a class="ll" href="%s"><code>%s</code></a>' % (E(d["url"]), n)
    if d["root"] == "WC":
        return '<a class="wc" href="%s"><code>%s</code></a>' % (E(d["file"]), n)
    return '<code class="np">%s</code>' % n


def where(d):
    if d["root"] in ("PUB", "LP"):
        repo = ("particle-reconstruction-lean-proofs, v1.2.0" if d["root"] == "PUB"
                else "lean-proofs, gr-site-v2.26.0")
        return '<a class="ll" href="%s"><code>%s</code>, line %d</a> (%s)' % (E(d["url"]), E(d["file"]), d["line"],
                                                                         repo)
    if d["root"] == "WC":
        return ('<a class="wc" href="%s"><code>%s</code></a>, line %d (a checked draft in the index repository, '
                'proved in scratch, not frozen)' % (E(d["file"]), E(d["file"][3:]), d["line"]))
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
    with open(D6_LOCAL, encoding="utf-8") as fh:
        d6_ids = set(re.findall(r'\sid="([^"]+)"', fh.read()))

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
        return pill(cards[n]["word"])

    def rep_c(m):
        n = m.group(1).strip()
        if n not in cards:
            raise SystemExit("{{C:%s}}: no statement in Appendix C" % n)
        used[n] += 1
        return '<a href="#c-%s">its statement</a>' % E(n.replace(":", "-"))

    def rep_t(m):
        n = m.group(1).strip()
        if n not in TO_COME:
            raise SystemExit("{{T:%s}}: not a card of this document" % n)
        tc_used[n] += 1
        short_, lean = TO_COME[n]
        lab = ("<code>%s</code>" % E(lean)) if lean else E(short_)
        return '<a class="tcl" href="#card-%s">%s (%s)</a> %s' % (n, lab, n, pill("TO COME"))

    def rep_r(m):
        rel, label = m.group(1).strip(), m.group(2).strip()
        path = os.path.normpath(os.path.join(ART, rel.replace("/", os.sep)))
        if not os.path.isfile(path):
            raise SystemExit("{{R:%s|...}}: no such file in the index repository" % rel)
        return '<a class="wc" href="%s">%s</a>' % (E(rel), label)

    def rep_d6(m):
        anchor, label = m.group(1).strip(), m.group(2).strip()
        if anchor and anchor not in d6_ids:
            raise SystemExit("{{D6:%s|...}}: Document 6 has no id %s" % (anchor, anchor))
        return '<a class="d6" href="%s">%s</a>' % (E(D6_URL + ("#" + anchor if anchor else "")), label)

    text = re.sub(r"\{\{(LS|L):([^}|]+)\}\}", rep_l, text)
    text = re.sub(r"\{\{S:([^}|]+)\}\}", rep_s, text)
    text = re.sub(r"\{\{C:([^}|]+)\}\}", rep_c, text)
    text = re.sub(r"\{\{T:([^}|]+)\}\}", rep_t, text)
    text = re.sub(r"\{\{R:([^}|]+)\|([^}]+)\}\}", rep_r, text)
    text = re.sub(r"\{\{D6:([^}|]*)\|([^}]+)\}\}", rep_d6, text)
    left = re.findall(r"\{\{[^}]*\}\}|\{\{|<!--FIG[^>]*-->", text)
    if left:
        raise SystemExit("unfilled: " + ", ".join(sorted(set(left))))

    # Appendix C: the statements, by point
    blocks = []
    for point in sorted(POINT_TITLES, key=lambda p: int(p.split(".")[1])):
        ds = [d for d in cards.values() if d["point"] == point]
        if not ds:
            continue
        blocks.append('<h3 id="cg-%s">%s</h3>' % (point.replace(".", ""), E("Point %s · %s" % (point, POINT_TITLES[point]))))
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
    for n, (short_, lean) in TO_COME.items():
        lab = ("<code>%s</code>" % E(lean)) if lean else E(short_)
        tc_rows.append('<tr><td>%s</td><td><a class="tcl" href="#card-%s">%s</a></td><td>%s</td><td>%s</td></tr>'
                       % (E(n), E(n), lab, E(short_), pill("TO COME")))
    text = text.replace("<!--APPXC-->", appx).replace("<!--S5TABLE-->", "\n".join(rows))
    text = text.replace("<!--S5TOCOME-->", "\n".join(tc_rows))
    words = Counter(d["word"] for d in cards.values())
    classes = Counter(d["cls"] for d in cards.values())
    text = text.replace("<!--NDECLS-->", str(len(cards)))
    left = re.findall(r"<!--(?:APPXC|S5TABLE|S5TOCOME|N[A-Z]+)-->", text)
    if left:
        raise SystemExit("unfilled: " + ", ".join(sorted(set(left))))
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    never = [n for n in cards if not used[n]]
    print("wrote", OUT)
    print("bytes", len(text.encode("utf-8")), "declarations", len(cards), dict(words))
    print("classes", dict(classes))
    print("census certificates: edition 3's eight stand unchanged in editions 1 and 2")
    print("cards cited:", dict(tc_used))
    print("statements that differ between the public clone and the patterns root:", drift or "none")
    if never:
        print("NOTE declared but never cited in the text:", ", ".join(never))


if __name__ == "__main__":
    main()
