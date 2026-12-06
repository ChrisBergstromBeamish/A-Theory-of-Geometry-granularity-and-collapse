# build.py: assemble the working page particle-higgs.html ("The Higgs boson") from ..\parts\.
# Adapted from TR\docs\particle-electron\tools\build.py (itself from quark-up's, quark-attributes',
# force-gravity-overlap's and GR-Dec 3\doc3's) by BUILD-particle-higgs, 6 December 2026; the sources are not
# changed. Changes: the page's name, its declarations, its cards, its twelve points; two classes added
# (I: an instance by substitution of a general statement held elsewhere; STEP: used inside one proof); the
# census check reads the eight certificates of row r0007. What it does:
#   1. reads every cited Lean declaration from its own file, in one of three roots: the local clone of the public
#      repository particle-reconstruction-lean-proofs (its HEAD is v1.2.0), the patterns root
#      LEAN\patterns (local only, not public), or a working copy in the index repository (a checked
#      draft of another document, proved in scratch, not frozen); finds its line; copies its statement (from the
#      keyword to the ":=" that opens the proof, or a definition whole) character for character; a public
#      declaration is compared with its copy in the patterns root (drift is reported);
#   2. checks that the eight census certificates of edition 3 stand, statement for statement, in editions 1 and 2;
#   3. writes Appendix C (the statements, each only HTML-escaped; docstrings are not printed) and Section 5's
#      table of the proofs with their status and their class;
#   4. puts in the figures (<!--FIG name--> from parts\fig_name.html);
#   5. fills the placeholders of the hand-written parts:
#        {{L:key}}   a cited declaration: a public one links to its line in the public repository at v1.2.0;
#                    one of the patterns root is printed as code with a dashed frame; one of a working copy links
#                    to that copy in the index repository;
#        {{LS:key}}  the same, followed by its status word;   {{S:key}} the status word alone;
#        {{C:key}}   a link to its statement in Appendix C;
#        {{T:cN}}    a card of this document still to come (its card in Section 4);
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
ART = os.path.dirname(HERE)                      # TR\docs\particle-higgs
TR = os.path.dirname(os.path.dirname(ART))       # TR
GR = os.path.dirname(TR)                         # GR-Dec 3
PARTS = os.path.join(ART, "parts")
OUT = os.path.join(ART, "particle-higgs.html")
PUB = r"SITES\particle-reconstruction-lean-proofs"
PUB_URL = "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/v1.2.0/"
PAT = r"LEAN\patterns"
D6_URL = ("https://chrisbergstrombeamish.github.io/general-relativity/Relativity/Textbook-Solution-Does-Not-"
          "Conserve-Energy/Document_6_The_Conservation_Laws_Give_the_Field_Equations.html")
D6_LOCAL = os.path.join(GR, "Document_6_The_Conservation_Laws_Give_the_Field_Equations.html")

ORDER = ["p00_head.html", "p01_top.html", "p02_against.html", "p03_s1.html", "p04_s2.html", "p05_s3.html",
         "p06_s4.html", "p07_s5.html", "p08_s6.html", "p09_s7.html", "p10_appx.html", "p11_tail.html"]

PP, NP, DF = "PROVED, PUBLIC", "PROVED, NOT PUBLIC", "DEFINITION"
SC, GAP = "PROVED IN SCRATCH, CHECKED", "TO COME (DRAFTED WITH GAPS)"
PILL = {DF: "df", PP: "fixed", NP: "np", "TO COME": "tc", SC: "sc", GAP: "tc"}

PP_DIR = "particle-patterns/ParticlePatterns/"
ED3 = PP_DIR + "CensusEd3/Batch01.lean"
EDS_OTHER = [PP_DIR + "Census/Batch01.lean", PP_DIR + "CensusEd2/Batch01.lean"]
IMG = PP_DIR + "Images.lean"
REC = PP_DIR + "Reconciliation.lean"
REV = PP_DIR + "Reversal.lean"
RE = "internal-wave-speed/InternalWaveSpeed/RestEnergy.lean"
SPIN = "Patterns/Analysis/Spin.lean"
SS = "Pilot/R/SpinScalar.lean"
ALG = "Patterns/Finite/Algebra.lean"
INA = "Patterns/Analysis/Inertia.lean"
UPI = "quarks/Quarks/Up/Inertia.lean"
RCV = "Patterns/Analysis/Receivers.lean"
IH = "Pilot/P/InertiaHiggs.lean"
LEM = "Pilot/P/Lemmas.lean"
ML = "Pilot/P/ManualLeaves.lean"
BPO = "../build-particle-overview/codex_draft/BuildParticleOverview.lean"
DEC = "../collapse-decay/codex_draft/CollapseDecay.lean"
GB1 = "../general-batch-1/codex_draft/GeneralBatch1.lean"
ASW = "../attr-standing-waves/codex_draft/AttrStandingWaves.lean"


def X(key, name, root, rel, word, note, point, cls, goal=None):
    return (key, name, root, rel, word, note, point, cls, goal)


def CERT(row, space):
    name = "%s_%s" % (row, space)
    return X("ed3:" + name, name, "PAT", ED3, NP,
             "edition 3; the same statement at the same line in editions 1 and 2 (checked by this build)", "3.1", "K")


# key, name, root, file, status, note, point, class, goal or None
#   class: G general; S specific; K an instance by observation (a census certificate: a constraint at its labels);
#   I an instance by substitution of a general statement held elsewhere; A arithmetic on a source number;
#   D a definition; STEP used inside one proof; call: held elsewhere, called here; GAP drafted with named gaps.
DECLS = [
    # 3.1 the observed whole and its census row
    X("Certifies", "Certifies", "PAT", REC, DF,
      "a passing cell needs a reading; an empty list has its own certificate", "3.1", "D"),
    X("admitted_every_value", "admitted_every_value", "PAT", REC, NP,
      "every row, every space; held for the series at pattern-overview 3.2", "3.1", "call"),
    X("admitted_every_observed", "admitted_every_observed", "PAT", REC, NP,
      "every row, every space; held at pattern-overview 3.2", "3.1", "call"),
    X("alarm_iff", "alarm_iff", "PAT", REC, NP, "every row, every space; held at pattern-overview 3.2", "3.1",
      "call"),
] + [CERT("r0007", s) for s in ("electric", "spin", "colour", "flavour", "inertia", "gravity", "receiver",
                                 "sector")] + [
    X("build_particle", "build_particle", "WC", BPO, GAP,
      "the one general construction (build-particle-overview c1); its joint, inventory and bindings gaps", "3.1",
      "GAP"),
    # 3.2 what a channel measures
    X("empty_signal", "empty_signal", "PUB", RCV, PP,
      "every production rate zero on the domain: zero expected signal at every exposure; held at pattern-charge 3.8",
      "3.2", "call"),
    # 3.3 no spin
    X("S_CHART_def", "Pilot.Faithful.S_CHART_scalar", "PUB", SS, DF,
      "the statement: every group, every chart, every wave of the scalar branch", "3.3", "D"),
    X("S_CHART", "Pilot.Closed.S_CHART_scalar", "PUB", SS, PP,
      "every group, chart and bounded wave unchanged by every left turn; held by space-spin (queue HG2)", "3.3",
      "call"),
    X("ss:scalar_branch", "scalar_branch", "PUB", SS, PP,
      "the conclusions of the scalar branch (Pilot.R.SS); used inside S_CHART_scalar", "3.3", "STEP"),
    X("invariant_is_constant", "invariant_is_constant", "PUB", SPIN, PP,
      "every group, every map unchanged by every left turn; held by space-spin 3.4 (iii)", "3.3", "call"),
    X("bounded_scalar_velocity", "bounded_scalar_velocity", "PUB", SPIN, PP,
      "every complex function of time with zero second derivative, bounded; held by space-spin", "3.3", "call"),
    X("bounded_scalar", "bounded_scalar", "PUB", SPIN, PP,
      "every such function and every I, Omega: velocity, energy and action zero; held by space-spin 3.4 (iii)",
      "3.3", "call"),
    X("spin_projection", "spin_projection", "PAT", IMG, NP,
      "every rational j: admitted exactly when 2j is a natural number on a winding", "3.3", "call"),
    X("img:scalar_branch", "scalar_branch", "PAT", IMG, NP,
      "every winding k: degree 0 lies on k exactly when k = 0 (pattern-spin 3.2)", "3.3", "call"),
    # 3.4 the turn signs
    X("spin_character_parity", "spin_character_parity", "PUB", ALG, PP,
      "every p, q: p + q has the parity of q - p (space-spin 3.6 (ii))", "3.4", "call"),
    # 3.5 rest energy
    X("energy_band", "energy_band", "PAT", IMG, NP, "every band: every value of an admitted band is positive",
      "3.5", "call"),
    X("inertia_positive_range", "inertia_positive_range", "PUB", INA, PP,
      "every kappa, nu > 0, n >= 1, e > 0: a standing wave of energy e (space-inertia 3.4)", "3.5", "call"),
    X("standing_energy", "standing_energy", "PUB", INA, PP, "every standing wave of the inertia circle: its energy",
      "3.5", "call"),
    X("higgs_preparation_combination", "higgs_preparation_combination", "PUB", ALG, PP,
      "every kappa, nu, A, n, D: general in content, no particle in it; held by space-inertia 3.4 (queue HG1; "
      "its rename is the Lean task L6)", "3.5", "call"),
    # 3.6 which stores hold it
    X("signed_binding", "signed_binding", "PUB", RE, PP, "every D and every store energies: one binding b", "3.6",
      "call"),
    X("allocation_freedom", "allocation_freedom", "PUB", UPI, PP,
      "every N >= 2 and every allocation (pattern-inertia 3.5); general in content, held in the up quark's case file",
      "3.6", "call"),
    X("off_clock_store_readings", "off_clock_store_readings", "PUB", UPI, PP,
      "every E1, E2 (the totals on and off the centre's clock), every |V| < C", "3.6", "G"),
    X("mixed_response", "mixed_response", "PUB", UPI, PP,
      "every E1, E2 (the totals on and off the centre's clock), every |V| < C; the two-total case of C3-T", "3.6",
      "G"),
    X("mixed_response_separates", "mixed_response_separates", "PUB", UPI, PP,
      "every positive E1, E2 and every V other than zero below C", "3.6", "G"),
    X("I_OWNER_def", "Pilot.Faithful.I_OWNER_higgs_occupancy", "PUB", SS, DF,
      "the statement, on the two-store inventory H_HG_inventory (UNTRACED)", "3.6", "D"),
    X("I_OWNER", "Pilot.Closed.I_OWNER_higgs_occupancy", "PUB", SS, PP,
      "exactly two stores: SPECIFIC; replaced by the substitution of 3.6 (queue HG3)", "3.6", "S"),
    X("EImode_eq", "EImode_eq", "PUB", SS, PP, "used inside I_OWNER_higgs_occupancy; an instance of standing_energy",
      "3.6", "STEP"),
    # 3.7 no other pattern's rest energy
    X("zero_mixed_derivative", "zero_mixed_derivative", "PUB", RCV, PP,
      "every index, every reading of its own coordinate, every other coordinate (object-geometry 3.8 (ii))", "3.7",
      "G"),
    X("rest_invariant_superadditive", "rest_invariant_superadditive", "WC", GB1, SC,
      "every real inner-product space, every C > 0, every finite family; attr-amount-of-energy 3.8", "3.7", "call"),
    # 3.8 channels
    X("photon_empty", "photon_empty", "PUB", RE, PP,
      "every light total with stores of nonnegative own energy; its hypothesis from rest_invariant_superadditive",
      "3.8", "call"),
    X("channel_shares", "channel_shares", "WC", DEC, SC,
      "collapse-decay D-8: every survival sequence, every finite set of channels", "3.8", "call"),
    # 3.9 width and survival
    X("survival_product", "survival_product", "WC", DEC, SC,
      "collapse-decay D-1: every sequence of shares with S0 = 1 and the conditional loss", "3.9", "call"),
    X("constant_share", "constant_share", "WC", DEC, SC, "an instance of survival_product: one share at every collapse",
      "3.9", "call"),
    X("poisson_epochs", "poisson_epochs", "WC", DEC, SC,
      "an instance of survival_product with a Poisson number of collapses (UNTRACED)", "3.9", "call"),
    X("rate_anchor", "rate_anchor", "WC", DEC, SC,
      "the Poisson instance (SPECIFIC in form); a lifetime fixes r p only (central insight 36)", "3.9", "S"),
    # 3.11 charge, four spaces, the reversal, the fall
    X("lattice_iff", "lattice_iff", "PAT", IMG, NP, "every rational q", "3.11", "call"),
    X("electric_return", "electric_return", "PAT", IMG, NP,
      "every rational q: admitted exactly when the electric return multiplier is 1", "3.11", "call"),
    X("single_mode_realizable", "single_mode_realizable", "PUB", ALG, PP,
      "every mu, omega > 0 and every J, I: a wave in one mode exactly when |J| <= I (space-charge 3.6)", "3.11",
      "call"),
    X("electric_energy_bound", "electric_energy_bound", "PUB", "Patterns/Analysis/Electric.lean", PP,
      "every finite-energy modal state: omega1 |J_Q| <= E_Q (space-charge 3.6)", "3.11", "call"),
    X("charge_odd", "charge_odd", "PAT", REV, NP, "every whole: the reversal reverses the charge (attr-antiparticle 3.1)",
      "3.11", "call"),
    X("stores_even", "stores_even", "PAT", REV, NP, "every whole: every store's energy kept", "3.11", "call"),
    X("rest_even", "rest_even", "PAT", REV, NP,
      "every whole with each store entered once and a remainder the reversal keeps: the rest total kept", "3.11",
      "call"),
    # 3.12 the constants, and no new space
    X("constants_procedure", "constants_procedure", "WC", BPO, SC,
      "every allowed set with an agreeing point, every constant, every finite eligible set", "3.12", "call"),
    X("nuisance_amplitude_rank", "nuisance_amplitude_rank", "PUB", "Patterns/Finite/Ranks.lean", PP,
      "every m and every M: rank m; held at pattern-inertia 3.11", "3.12", "call"),
    X("existing_readings_carry_iff", "existing_readings_carry_iff", "WC", ASW, SC,
      "attr-standing-waves C5 (3.8): every H, R, Y", "3.12", "call"),
    X("ih:row", "row", "PUB", IH, DF, "the register's rows for the inertia space, the higgs row among them", "3.12",
      "D"),
    X("ih:fits_shift", "fits_shift", "PUB", IH, PP,
      "the register's statement (lib-anchors R-1) on this register", "3.12", "I"),
    X("k_nAH", "k_nAH", "PUB", IH, DF, "a shift with a nonzero nAH that leaves every row on file unchanged", "3.12",
      "D"),
    X("k_nAH_orth", "k_nAH_orth", "PUB", IH, PP, "the shift leaves every row on file unchanged (decided)", "3.12",
      "I"),
    X("wc_nAH", "wc_nAH", "PUB", IH, DF, "the combination of rows that gives the coordinate nAH", "3.12", "D"),
    X("wc_nAH_ok", "wc_nAH_ok", "PUB", IH, PP, "the combination gives nAH (decided)", "3.12", "I"),
    X("ih:nAH", "nAH", "PUB", IH, PP,
      "Pilot.Unfixed.InertiaHiggs.nAH: nAH not fixed by the data on file; an instance of fits_shift", "3.12", "I"),
    X("nAH_by_candidates", "nAH_by_candidates", "PUB", IH, PP,
      "Pilot.Fixes.InertiaHiggs: fixed by the higgs row with cI_energy; an instance of coord_fixed_of_combination",
      "3.12", "I"),
    X("coord_fixed_of_combination", "coord_fixed_of_combination", "PUB", LEM, PP,
      "every finite set of rows and every combination (lib-anchors R-3's form)", "3.12", "G"),
    X("row_needed", "row_needed", "PUB", LEM, PP, "every set of rows and every row with a partner", "3.12", "G"),
    X("H_higgs", "H_higgs", "PUB", ML, DF, "a leaf: the higgs row read at the evaluated value (IMPORT, rounded)",
      "3.12", "D"),
    X("H_higgs_branch", "H_higgs_branch", "PUB", ML, DF, "a leaf: e_H = D_H (UNTRACED); replaced by 3.6",
      "3.12", "D"),
    X("higgs_coefficient", "higgs_coefficient", "PUB", "Patterns/Finite/Numerics.lean", PP,
      "arithmetic on the rounded 125.13 +- 0.11 GeV; a worked example (7.2)", "3.12", "A"),
]

TO_COME = {
    "c1": ("THE INSTANCE", "higgs_instance"),
    "c2": ("GENERAL, pure mathematics: the bound and the freedom of a pairing of stores",
           "store_pairing_bound_and_freedom"),
    "c3": ("GENERAL, pure mathematics, held by space-spin (its card S7)", "turn_signs_agree"),
}

POINT_TITLES = {
    "3.1": "The observed whole and its census row",
    "3.2": "What a channel measures",
    "3.3": "No spin",
    "3.4": "The turn signs",
    "3.5": "Rest energy",
    "3.6": "Which stores hold it",
    "3.7": "It gives no other pattern its rest energy",
    "3.8": "Channels",
    "3.9": "Width and survival",
    "3.10": "One peak",
    "3.11": "Charge, four spaces, the reversal, the fall",
    "3.12": "The constants, and no new space",
}
GATE_WORD = {"G": "GENERAL", "S": "SPECIFIC", "K": "INSTANCE (a census certificate: a constraint at its labels)",
             "I": "INSTANCE (a substitution into a general statement on file)",
             "A": "ARITHMETIC on a rounded source number (a worked example)", "D": "DEFINITION",
             "STEP": "STEP (used inside one proof)",
             "call": "GENERAL, called (held elsewhere)", "GAP": "GENERAL, drafted with named gaps (held elsewhere)"}

E = html.escape
DECL_RE = (r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial)\s+)*"
           r"(theorem|lemma|def|abbrev|structure)\s+%s(?=[\s:({\[])")


def root_path(root, rel):
    if root == "WC":
        return os.path.normpath(os.path.join(ART, rel.replace("/", os.sep)))
    base = PUB if root == "PUB" else PAT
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
    for key, name, root, rel, word, note, point, cls, goal in DECLS:
        if key in cards:
            raise SystemExit("listed twice: " + key)
        path = root_path(root, rel)
        if not os.path.isfile(path):
            raise SystemExit("no file for %s: %s" % (key, path))
        line, kind, st = find_decl(path, name)
        if "msg_" in st:
            raise SystemExit("a message number in the statement of " + key)
        d = {"key": key, "name": name, "root": root, "file": rel, "word": word, "note": note, "point": point,
             "cls": cls, "line": line, "kind": kind, "statement": st, "goal": None}
        if root == "PUB":
            d["url"] = PUB_URL + rel + "#L%d" % line
            local = os.path.join(PAT, rel.replace("/", os.sep))
            if os.path.isfile(local):
                try:
                    if find_decl(local, name)[2] != st:
                        drift.append(key)
                except SystemExit:
                    drift.append(key + " (not found in the patterns root's copy)")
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


def link(d):
    n = E(d["name"])
    if d["root"] == "PUB":
        return '<a class="ll" href="%s"><code>%s</code></a>' % (E(d["url"]), n)
    if d["root"] == "WC":
        return '<a class="wc" href="%s"><code>%s</code></a>' % (E(d["file"]), n)
    return '<code class="np">%s</code>' % n


def where(d):
    if d["root"] == "PUB":
        return '<a class="ll" href="%s"><code>%s</code>, line %d</a>' % (E(d["url"]), E(d["file"]), d["line"])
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
        short, lean = TO_COME[n]
        lab = ("<code>%s</code>" % E(lean)) if lean else E(short)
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
    for n, (short, lean) in TO_COME.items():
        lab = ("<code>%s</code>" % E(lean)) if lean else E(short)
        tc_rows.append('<tr><td>%s</td><td><a class="tcl" href="#card-%s">%s</a></td><td>%s</td><td>%s</td></tr>'
                       % (E(n), E(n), lab, E(short), pill("TO COME")))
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
    print("cards to come cited:", dict(tc_used))
    print("statements that differ between the public clone and the patterns root:", drift or "none")
    if never:
        print("NOTE declared but never cited in the text:", ", ".join(never))


if __name__ == "__main__":
    main()
