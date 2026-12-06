# build.py: assemble the working page quark-charm.html ("The charm quark") from ..\parts\.
# Adapted from TR\docs\quark-attributes\tools\build.py (itself from force-gravity-overlap and GR-Dec 3\doc3)
# by BUILD-quark-charm, 6 December 2026; the source is not changed. Changes from the source: a cited
# declaration has a KEY (unique on this page) and a Lean NAME (the key's last dotted segment), because the
# charm's files prove again several statements whose names the up's files also use; a definition's statement
# stops at the next declaration; the class words of the charm's gate table. What it does:
#   1. reads every cited Lean declaration from its own file: the local clone of the public repository
#      particle-reconstruction-lean-proofs (release v1.2.0, its HEAD), or the patterns root
#      LEAN\patterns (local only, not public); finds its line; copies its statement (from the
#      keyword to the ":=" that opens the proof, or a definition whole) character for character; for a public
#      declaration it also checks that the patterns root holds the same statement (drift is reported);
#   2. writes Appendix C (the statements, each only HTML-escaped; docstrings are not printed) and Section 5's
#      table of the cited theorems with their status and class;
#   3. puts in the figures (<!--FIG name--> from parts\fig_name.html);
#   4. fills the placeholders of the hand-written parts:
#        {{L:key}}   a cited declaration: a public one links to its line in the public repository at v1.2.0;
#                    one of the patterns root is printed as code with a dashed frame (not public);
#        {{LS:key}}  the same, followed by its status word;   {{S:key}} the status word alone;
#        {{C:key}}   a link to its statement in Appendix C;
#        {{T:cN}}    a card of this document still to come (its card in Section 4);
#        {{R:path|text}}  a link to a file of the index repository, relative to this page (must exist);
#        {{D6:anchor|text}}  a link to Document 6 (public page), the anchor checked on the local copy;
#   5. joins the parts into the one HTML file.
# A key that cannot be resolved stops the build, and so does a placeholder left unfilled.
# Run: python -I -B -X utf8 build.py
import html
import os
import re
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)                      # TR\docs\quark-charm
TR = os.path.dirname(os.path.dirname(ART))       # TR
GR = os.path.dirname(TR)                         # GR-Dec 3
PARTS = os.path.join(ART, "parts")
OUT = os.path.join(ART, "quark-charm.html")
PUB = r"SITES\particle-reconstruction-lean-proofs"
PUB_URL = "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/v1.2.0/"
PAT = r"LEAN\patterns"
D6_URL = ("https://chrisbergstrombeamish.github.io/general-relativity/Relativity/Textbook-Solution-Does-Not-"
          "Conserve-Energy/Document_6_The_Conservation_Laws_Give_the_Field_Equations.html")
D6_LOCAL = os.path.join(GR, "Document_6_The_Conservation_Laws_Give_the_Field_Equations.html")

ORDER = ["p00_head.html", "p01_top.html", "p02_against.html", "p03_s1.html", "p04_s2.html", "p05_s3.html",
         "p06_s4.html", "p07_s5.html", "p08_s6.html", "p09_s7.html", "p10_appx.html", "p11_tail.html"]

PILL = {"DEFINITION": "df", "PROVED, PUBLIC": "fixed", "PROVED, NOT PUBLIC": "np", "TO COME": "tc"}

UPE = "quarks/Quarks/Up/Electric.lean"
UPC = "quarks/Quarks/Up/Colour.lean"
UPF = "quarks/Quarks/Up/Flavour.lean"
UPS = "quarks/Quarks/Up/Spin.lean"
UPI = "quarks/Quarks/Up/Inertia.lean"
UPTA = "quarks/Quarks/Up/Targets/Anti.lean"
UPGC = "quarks/Quarks/Up/GravCoupling.lean"
UPCC = "quarks/Quarks/Up/ChargeCoupling.lean"
UPK = "quarks/Quarks/Up/Constants.lean"
PAF = "Patterns/Analysis/Flavour.lean"
SPE = "Patterns/Analysis/Spectra.lean"
TWT = "collapse/collapse-from-observation/CollapseFromObservation/TripsWholeTurn.lean"
ADM = "collapse/collapse-from-observation/CollapseFromObservation/Admission.lean"
TK = "collapse/collapse-from-observation/CollapseFromObservation/TotalsKept.lean"
DNA = "quarks/Quarks/Down/Anti.lean"
STW = "quarks/Quarks/Strange/Wholes.lean"


def ch(m):
    return "quarks/Quarks/Charm/%s.lean" % m


def cht(m):
    return "quarks/Quarks/Charm/Targets/%s.lean" % m


PP, NP, DF = "PROVED, PUBLIC", "PROVED, NOT PUBLIC", "DEFINITION"
# key -> (root, file, status, note, point, card in Appendix C?, class)
#   root PUB: the public repository (v1.2.0); PAT: the patterns root (local only).
#   class: call  a general statement held elsewhere, called here (its holder named);
#          G     general, held in the charm's files (a statement over a whole class);
#          G2    GENERAL, the charm's own form (the gate table's G''): held here;
#          RP    a second proof of the up's frozen proposition (the gate table's class G): the instance
#                requirement forbids it; the page cites the up's theorem instead and writes nothing;
#          CF    a statement called from another flavour's case file (the gate table's class G'): the instance
#                requirement forbids the call; the page cites the general statement instead;
#          dup   a second copy of a statement held elsewhere (a Lemma, not a frozen target);
#          I     an instance (numbers substituted): a worked example;
#          S     SPECIFIC: a statement fixed to chosen data whose general form is owed (card named);
#          C     a constraint check on listed rows;
#          def   a definition (a frozen statement or a construction).
DECLS = [
    # 3.2 the electric readout (the up's, cited)
    ("signed_cosine_readout", "PUB", SPE, PP, "the up's 3.2: the transform reads every mode's circulation, every finite superposition", "3.2", True, "call"),
    ("modal_additivity_closed", "PUB", UPE, PP, "the up's 3.2", "3.2", True, "call"),
    ("modal_persistence_closed", "PUB", UPE, PP, "the up's 3.2; CH-Q proves it again", "3.2", True, "call"),
    ("circle_readings_closed", "PUB", UPE, PP, "the up's 3.2", "3.2", True, "call"),
    ("Charm.Electric.persistence", "PAT", ch("Electric"), NP, "CH-Q: the up's modal_persistence_goal proved again", "3.2", True, "RP"),
    ("whole", "PAT", ch("Wholes"), DF, "the electric wave on modes 1 and 2 (neutral: H_s; or charged)", "3.2", True, "def"),
    ("first_share", "PAT", ch("Wholes"), NP, "mode one of the whole reads 2s/3; an instance of signed_cosine_readout", "3.2", True, "I"),
    ("whole_accounts", "PAT", ch("Wholes"), NP, "the whole's Q and E_Q, both preparations", "3.2", True, "I"),
    ("charm_share_goal", "PAT", cht("Export"), DF, "the frozen statement of CH-V1", "3.2", True, "def"),
    ("charm", "PAT", ch("Export"), NP, "CH-V1, the verdict: first_share at s = 1 (a worked example)", "3.2", True, "I"),
    # 3.3 the value 2/3 and the floor
    ("mode_energy_bound_closed", "PUB", UPE, PP, "the up's 3.3: E_n ≥ ω_n|J_n|", "3.3", True, "call"),
    ("least_energy_whole_closed", "PUB", UPE, PP, "the up's 3.3", "3.3", True, "call"),
    ("circular_witness", "PAT", ch("Electric"), NP, "a circle attains the floor, every μ, ω > 0; a step of sharp_floor", "3.3", True, "G"),
    ("sharp_floor", "PAT", ch("Electric"), NP, "five modes; its general form is card c6 (i)", "3.3", True, "S"),
    ("continuum", "PAT", ch("Wholes"), NP, "one family (Q = 0, E_Q = 2E₀); the general counterexample is card c6 (ii)", "3.3", True, "S"),
    ("distinct_neutral_spectra", "PAT", ch("Wholes"), NP, "H_s and AS's D⁰ code at the same neutral charge", "3.3", True, "I"),
    # 3.4 a lone share
    ("wave_exists_iff_wholeTurn", "PUB", TWT, PP, "the standing-wave axiom's test", "3.4", True, "call"),
    ("wholeTurn_iff", "PUB", ADM, PP, "", "3.4", True, "call"),
    ("separated_return_closed", "PUB", UPE, PP, "the up's 3.4: the ±2/3 multipliers", "3.4", True, "call"),
    ("separated", "PAT", ch("Wholes"), NP, "the ±2/3 conjuncts of separated_return_closed, proved again", "3.4", True, "dup"),
    # 3.5 flavour (the charm's own point), colour, spin
    ("phase_witness_constant", "PUB", PAF, PP, "F560; the modes (1, 2) case of space-flavour's card f2", "3.5", True, "call"),
    ("reflection_sign", "PUB", PAF, PP, "F560; every n", "3.5", True, "call"),
    ("reflection_reverses_witness", "PUB", PAF, PP, "F560", "3.5", True, "call"),
    ("phase_reading_goal", "PAT", cht("Flavour"), DF, "the frozen statement of CH-KF", "3.5", True, "def"),
    ("phase_reading", "PAT", ch("Flavour"), NP, "CH-KF: W_F = s/2 on P_s", "3.5", True, "I"),
    ("detuned", "PAT", ch("Flavour"), NP, "(s/2) cos δ", "3.5", True, "I"),
    ("phase_under_reflection", "PAT", ch("Flavour"), NP, "reflection_reverses_witness proved again", "3.5", True, "dup"),
    ("read_ports", "PAT", ch("Flavour"), NP, "the port inverse, every F ≠ 0, ω ≠ 0", "3.5", True, "G"),
    ("same_charge_independent_flavour", "PAT", ch("Wholes"), NP, "identical charge, opposite W_F", "3.5", True, "I"),
    ("Strange.laboratory_ports", "PAT", STW, NP, "quark-strange's, cited (the port works at the source's preparation)", "3.5", True, "call"),
    ("Charm.laboratory_ports", "PAT", ch("Wholes"), NP, "a call of quark-strange's statement (a case file)", "3.5", True, "dup"),
    ("driven_reading", "PAT", ch("Wholes"), NP, "W_F at the driven endpoint", "3.5", True, "I"),
    ("Charm.Flavour.pure_energy", "PAT", ch("Flavour"), NP, "CH-FL: the up's pure_mode_goal proved again", "3.5", True, "RP"),
    ("pure_mode_closed", "PUB", UPF, PP, "the up's 3.5", "3.5", True, "call"),
    ("Up.Colour.reflection_closed", "PUB", UPC, PP, "the up's 3.5", "3.5", True, "call"),
    ("Charm.Colour.reflection", "PAT", ch("Colour"), NP, "CH-CO: the up's colour reflection_goal proved again", "3.5", True, "RP"),
    ("marked_overlap", "PAT", ch("Colour"), NP, "the marked colour profiles at β = π/6", "3.5", True, "I"),
    ("turn_closed", "PUB", UPS, PP, "the up's 3.5", "3.5", True, "call"),
    ("Charm.Spin.turn", "PAT", ch("Spin"), NP, "CH-SP: the up's turn_goal proved again", "3.5", True, "RP"),
    ("prepared", "PAT", ch("Spin"), NP, "the station's doublet (√3/2, 1/2)", "3.5", True, "I"),
    # 3.6 inertia and gravitational coupling
    ("standing_wave_closed", "PUB", UPI, PP, "the up's 3.6", "3.6", True, "call"),
    ("Charm.Inertia.energy_range", "PAT", ch("Inertia"), NP, "CH-IN: the up's standing_wave_goal proved again", "3.6", True, "RP"),
    ("tidal_reading_closed", "PAT", UPGC, NP, "the up's 3.6", "3.6", True, "call"),
    ("Charm.GravCoupling.tide", "PAT", ch("GravCoupling"), NP, "CH-GC: the up's tidal_reading_goal proved again", "3.6", True, "RP"),
    ("susceptibility", "PAT", ch("GravCoupling"), NP, "at κ = ν = D = 1", "3.6", True, "I"),
    ("zero_tide_test", "PAT", ch("GravCoupling"), NP, "two receivers at zero tide", "3.6", True, "I"),
    # 3.7 charge coupling
    ("Up.ChargeCoupling.signs", "PAT", UPCC, NP, "the up's 3.7", "3.7", True, "call"),
    ("Charm.ChargeCoupling.receiver_signs", "PAT", ch("ChargeCoupling"), NP, "CH-EC: the up's signs_goal proved again", "3.7", True, "RP"),
    ("constant_mode", "PAT", ch("ChargeCoupling"), NP, "every rotating drive, every time (EQP4)", "3.7", True, "G"),
    ("prepared_response", "PAT", ch("ChargeCoupling"), NP, "∓√3/12 at ±2/3", "3.7", True, "I"),
    # 3.8 the tests
    ("neutral_daughter_goal", "PAT", cht("Wholes"), DF, "the frozen statement of CH-KPI", "3.8", True, "def"),
    ("daughters", "PAT", ch("Wholes"), NP, "CH-KPI on the BN classifications (IMPORT)", "3.8", True, "C"),
    ("classified_vectors", "PAT", ch("Wholes"), NP, "on the BN classifications (IMPORT)", "3.8", True, "C"),
    ("conjugate_channels", "PAT", ch("Wholes"), NP, "on the BN classifications (IMPORT)", "3.8", True, "C"),
    ("classified_attachment_test", "PAT", ch("Wholes"), NP, "on the BN classifications (IMPORT)", "3.8", True, "C"),
    ("baryon_holdout", "PAT", ch("Wholes"), NP, "the Λ_c row held out", "3.8", True, "C"),
    ("decay_totals_kept", "PAT", TK, NP, "cited, not imported (the Quarks scope guard)", "3.8", True, "call"),
    ("charge_modal_total", "PAT", ch("Wholes"), NP, "ATTR-READ's form on the electric space, every μ, ω ≠ 0", "3.8", True, "G"),
    ("endpoint_floors_goal", "PAT", cht("Electric"), DF, "the frozen statement of CH-FLOOR", "3.8", True, "def"),
    ("channel_floors", "PAT", ch("Electric"), NP, "on AS-P11 at the BN tuples", "3.8", True, "S"),
    ("required_work", "PAT", ch("Electric"), NP, "on AS-P11 at the BN tuples", "3.8", True, "S"),
    ("floors", "PAT", ch("Electric"), NP, "CH-FLOOR at J_* = 1/2, ω₁ = 1", "3.8", True, "I"),
    ("midpoint_even_projection", "PAT", ch("ChargeCoupling"), NP, "every symmetric profile, every even mode", "3.8", True, "G"),
    ("tag_rank", "PAT", ch("Wholes"), NP, "every w₊, w₋", "3.8", True, "G"),
    ("calibrated_inverse", "PAT", ch("Wholes"), NP, "every w₊, w₋ with 1 − w₊ − w₋ ≠ 0", "3.8", True, "G"),
    # 3.9 the constants (the up's, cited)
    ("baseline", "PAT", UPK, NP, "the up's 3.9; one holder: lib-anchors c1", "3.9", True, "call"),
    ("full_rank", "PAT", UPK, NP, "the up's 3.9; one holder: lib-anchors c1", "3.9", True, "call"),
    ("edition_one", "PAT", ch("Constants"), NP, "CH-NONEMPTY: a call of Quarks.Up.Constants", "3.9", True, "CF"),
    ("identified", "PAT", ch("Constants"), NP, "CH-FIXED: a call of Quarks.Up.Constants", "3.9", True, "CF"),
    ("freedom", "PAT", ch("Constants"), NP, "CH-FREE: a call of Quarks.Up.Constants", "3.9", True, "CF"),
    ("necessary_row", "PAT", ch("Constants"), NP, "CH-NEEDED: a call of Quarks.Up.Constants", "3.9", True, "CF"),
    # 3.10 the anticharm
    ("involution_goal", "PUB", UPTA, DF, "the up's: the reversal twice is the identity, no flavour factor", "3.10", True, "call"),
    ("Up.Electric.reflection_closed", "PUB", UPE, PP, "the up's: CH-PAIR is it times μ", "3.10", True, "call"),
    ("reverse", "PAT", ch("Anti"), DF, "the reversal on the seven columns, the flavour factor a choice", "3.10", True, "def"),
    ("both_columns", "PAT", ch("Anti"), NP, "CH-REV: the up's involution widened by the flavour factor", "3.10", True, "G2"),
    ("column_twice", "PAT", ch("Anti"), NP, "", "3.10", True, "G2"),
    ("competing_actions", "PAT", ch("Anti"), NP, "every column", "3.10", True, "G"),
    ("signed_pair", "PAT", ch("Anti"), NP, "CH-PAIR: the up's reflection_goal times μ, proved again", "3.10", True, "RP"),
    ("electric_pair_reading_goal", "PAT", cht("Anti"), DF, "the frozen statement of CH-READ", "3.10", True, "def"),
    ("reading_S4", "PAT", ch("Anti"), NP, "CH-READ, reading by reading", "3.10", True, "G2"),
    ("Down.Anti.inverse_return", "PAT", DNA, NP, "the down's 3.10, cited", "3.10", True, "call"),
    ("Down.Anti.real_clock", "PAT", DNA, NP, "the down's 3.10, cited", "3.10", True, "call"),
    ("Down.Anti.joint_clock", "PAT", DNA, NP, "the down's 3.10, cited", "3.10", True, "call"),
    ("Down.Anti.hermitian_clock", "PAT", DNA, NP, "the down's 3.10, cited", "3.10", True, "call"),
    ("Charm.Anti.inverse_return", "PAT", ch("Anti"), NP, "CH-INV: a call of Quarks.Down.Anti", "3.10", True, "CF"),
    ("Charm.Anti.real_clock", "PAT", ch("Anti"), NP, "CH-RC: a call of Quarks.Down.Anti", "3.10", True, "CF"),
    ("Charm.Anti.joint_clock", "PAT", ch("Anti"), NP, "CH-JC: a call of Quarks.Down.Anti", "3.10", True, "CF"),
    ("Charm.Anti.hermitian_clock", "PAT", ch("Anti"), NP, "CH-HR: a call of Quarks.Down.Anti", "3.10", True, "CF"),
    ("bilinearKF_real", "PAT", ch("Flavour"), NP, "every real quadrature", "3.10", True, "G"),
    ("continued_bilinear", "PAT", ch("Flavour"), NP, "every complex quadrature", "3.10", True, "G"),
    ("continued_trial", "PAT", ch("Flavour"), NP, "the prepared blend", "3.10", True, "I"),
    ("coupled_energy_per_reading", "PAT", ch("ChargeCoupling"), NP, "quark-strange's identity proved again", "3.10", True, "dup"),
    ("anticharm_share_goal", "PAT", cht("Export"), DF, "the frozen statement of CH-V2", "3.10", True, "def"),
    ("anticharm", "PAT", ch("Export"), NP, "CH-V2, the verdict (a worked example)", "3.10", True, "I"),
    ("anticharm_share_reading_goal", "PAT", cht("Export"), DF, "the frozen statement of CH-V2-READ", "3.10", True, "def"),
    ("share_S4", "PAT", ch("Export"), NP, "CH-V2-READ at S4", "3.10", True, "I"),
    ("share_real", "PAT", ch("Export"), NP, "κ = −1 (x ↦ ix, real clock)", "3.10", True, "I"),
    ("share_joint", "PAT", ch("Export"), NP, "κ = i (jointly continued clock)", "3.10", True, "I"),
    ("conjugate_columns", "PAT", ch("Export"), NP, "the whole's conjugate columns", "3.10", True, "I"),
]
DECL_ROWS = {d[0]: d for d in DECLS}

# This document's cards, still to come (SPEC list (c)): id -> (short name, Lean name or "")
TO_COME = {
    "c1": ("GENERAL-MOVE", ""), "c2": ("RELABEL", ""), "c3": ("KERNEL", ""), "c4": ("PART-I CLOCKS", ""),
    "c5": ("ANCHORS", ""), "c6": ("WIDEN", ""), "c7": ("THE INSTANCE", ""), "c8": ("THE JOIN (QS-18)", ""),
    "c9": ("THIRDS", ""),
}

POINT_TITLES = {
    "3.2": "The electric space: the up share's statement, and the charm's whole",
    "3.3": "The value 2/3 and the floor; the split is not selected",
    "3.4": "A lone share fails its own whole-turn test",
    "3.5": "Flavour: the charm's own point; colour and spin",
    "3.6": "Inertia and gravitational coupling",
    "3.7": "Charge coupling",
    "3.8": "The tests: D⁰ → K⁻π⁺, the floors, the tag",
    "3.9": "The constants",
    "3.10": "The anticharm, reading by reading",
}
GATE_WORD = {"call": "called (held elsewhere)", "G": "GENERAL, held here", "G2": "GENERAL, the charm's own form",
             "RP": "a second proof of the up's (forbidden; cite the up's)",
             "CF": "called from another flavour's case file (forbidden; cite the general)",
             "dup": "a second copy (cite its holder)", "I": "INSTANCE (worked example)", "S": "SPECIFIC",
             "C": "CONSTRAINT CHECK", "def": "definition"}

E = html.escape
DECL_RE = (r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial)\s+)*"
           r"(theorem|lemma|def|abbrev|structure)\s+%s(?=[\s:({\[])")
NEXT_DECL = re.compile(r"^(?:theorem|lemma|def|abbrev|structure|namespace|end|section|open|noncomputable|/--|/-!)\b")


def root_path(root, rel):
    base = PUB if root == "PUB" else PAT
    return os.path.join(base, rel.replace("/", os.sep))


def lean_name(key):
    return key.split(".")[-1]


def statement_of(lines, i, kind):
    """From line i (0-based): a theorem to the ':=' that opens its proof at bracket depth 0; a definition
    to the first blank line, docstring or next declaration after it."""
    out = []
    if kind in ("theorem", "lemma"):
        depth = 0
        for ln in lines[i:]:
            cut = None
            j = 0
            while j < len(ln):
                ch_ = ln[j]
                if ch_ in "([{⟨":
                    depth += 1
                elif ch_ in ")]}⟩":
                    depth -= 1
                elif ln.startswith(":=", j) and depth == 0:
                    cut = j
                    break
                j += 1
            if cut is not None:
                out.append(ln[:cut].rstrip())
                break
            out.append(ln.rstrip())
        return "\n".join(out).rstrip()
    for k, ln in enumerate(lines[i:]):
        if k > 0 and (not ln.strip() or NEXT_DECL.match(ln.lstrip()) and not ln.startswith(" ")):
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
    for key, root, rel, word, note, point, card, cls in DECLS:
        if key in cards:
            raise SystemExit("listed twice: " + key)
        path = root_path(root, rel)
        if not os.path.isfile(path):
            raise SystemExit("no file for %s: %s" % (key, path))
        line, kind, st = find_decl(path, lean_name(key))
        if "msg_" in st:
            raise SystemExit("a message number in the statement of " + key)
        d = {"key": key, "name": lean_name(key), "root": root, "file": rel, "word": word, "note": note,
             "point": point, "card": card, "cls": cls, "line": line, "kind": kind, "statement": st}
        if root == "PUB":
            d["url"] = PUB_URL + rel + "#L%d" % line
            local = os.path.join(PAT, rel.replace("/", os.sep))
            if os.path.isfile(local):
                _l2, _k2, st2 = find_decl(local, lean_name(key))
                if st2 != st:
                    drift.append(key)
        cards[key] = d
    return cards, drift


def pill(word):
    return '<span class="pill %s">%s</span>' % (PILL[word], word)


def anchor(key):
    return "c-" + re.sub(r"[^A-Za-z0-9_-]", "-", key)


def link(d):
    n = E(d["key"])
    if d["root"] == "PUB":
        return '<a class="ll" href="%s"><code>%s</code></a>' % (E(d["url"]), n)
    return '<code class="np">%s</code>' % n


def where(d):
    if d["root"] == "PUB":
        return '<a class="ll" href="%s"><code>%s</code>, line %d</a>' % (E(d["url"]), E(d["file"]), d["line"])
    return '<code>%s</code>, line %d (patterns root, local only, not public)' % (E(d["file"]), d["line"])


def read_part(name):
    path = os.path.join(PARTS, name)
    if not os.path.isfile(path):
        raise SystemExit("no part %s" % path)
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def main():
    cards, drift = load_decls()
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
        if n not in cards or not cards[n]["card"]:
            raise SystemExit("{{C:%s}}: no statement in Appendix C" % n)
        used[n] += 1
        return '<a href="#%s">its statement</a>' % anchor(n)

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
        anc, label = m.group(1).strip(), m.group(2).strip()
        if anc and anc not in d6_ids:
            raise SystemExit("{{D6:%s|...}}: Document 6 has no id %s" % (anc, anc))
        return '<a class="d6" href="%s">%s</a>' % (E(D6_URL + ("#" + anc if anc else "")), label)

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
    for point in ["3.2", "3.3", "3.4", "3.5", "3.6", "3.7", "3.8", "3.9", "3.10"]:
        ds = [d for d in cards.values() if d["point"] == point and d["card"]]
        if not ds:
            continue
        blocks.append('<h3 id="cg-%s">%s</h3>' % (point.replace(".", "-"),
                                                 E("Point %s · %s" % (point, POINT_TITLES[point]))))
        for d in ds:
            kindw = "definition" if d["kind"] in ("def", "abbrev", "structure") else "theorem"
            note = (" · " + E(d["note"])) if d["note"] else ""
            blocks.append('<div class="card" id="%s"><h4><code>%s</code></h4>'
                          '<p class="gl">%s · %s · class: %s%s · %s</p><pre class="src">%s</pre></div>'
                          % (anchor(d["key"]), E(d["key"]), kindw, pill(d["word"]), E(GATE_WORD[d["cls"]]),
                             note, where(d), E(d["statement"])))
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
        tc_rows.append('<tr><td>%s</td><td><a class="tcl" href="#card-%s">%s</a></td><td>%s</td></tr>'
                       % (E(n), E(n), lab, pill("TO COME")))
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
    print("cards to come cited:", dict(tc_used))
    print("public statements that differ in the patterns root:", drift or "none")
    if never:
        print("NOTE declared but never cited in the text:", ", ".join(never))


if __name__ == "__main__":
    main()
