# build.py: assemble the working page space-colour.html ("The Colour Space (K_C)") from ..\parts\.
# Adapted from GR-Dec 3\doc3\tools\build.py through its adaptation for force-gravity-overlap
# (BUILD-space-colour, 6 December 2026); neither is changed. What it does:
#   1. reads every cited Lean declaration from its own file: the patterns root (local only, not public)
#      or a working copy in the index repository (theory_repo); finds its line; copies its statement
#      (from the keyword to the ":=" that opens the proof, or a definition whole) character for character;
#   2. writes Appendix C (the statements, each only HTML-escaped; docstrings are not printed: they are
#      the library's narrative and carry nothing) and Section 5's table of proofs with their status;
#   3. puts in the figures (<!--FIG name--> from parts\fig_name.html);
#   4. fills the placeholders of the hand-written parts:
#        {{L:name}}    a cited declaration: an index working copy links to its file in the index
#                      repository; a declaration of the patterns root is printed as code ("not public");
#        {{LS:name}}   the same, followed by its status word;
#        {{S:name}}    the status word alone;
#        {{C:name}}    a link to its statement in Appendix C;
#        {{T:name}}    a Lean statement of this document still to come (its card in Section 4);
#        {{R:path|text}}  a link to a file of the index repository, relative to this page; the file
#                      must exist;
#   5. joins the parts into the one HTML file;
#   6. writes the audit of this document's own Lean (BUILD_COMMON_v2, addition 1) as a markdown table,
#      ..\reviews\BUILD-space-colour_work\lean_audit.md.
# A name that cannot be resolved stops the build, and so does a placeholder left unfilled.
# Run: python -I -B -X utf8 build.py
import html
import os
import re
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)                      # TR\docs\space-colour
TR = os.path.dirname(os.path.dirname(ART))       # TR
PARTS = os.path.join(ART, "parts")
OUT = os.path.join(ART, "space-colour.html")
AUDIT = os.path.join(ART, "reviews", "BUILD-space-colour_work", "lean_audit.md")
PAT = r"LEAN\patterns"

ORDER = ["p00_head.html", "p01_top.html", "p02_against.html", "p03_s1.html", "p04_s2.html", "p05_s3.html",
         "p06_s4.html", "p07_s5.html", "p08_s6.html", "p09_s7.html", "p10_appx.html", "p11_tail.html"]

PILL = {"DEFINITION": "df", "PROVED, NOT PUBLIC": "np", "PLACED, NOT PUBLIC": "pl",
        "PROVED IN SCRATCH": "sc", "TO COME": "tc", "GOAL": "df"}

# Short paths
A = "Patterns/Analysis/Colour.lean"
V = "Patterns/Analysis/Variation.lean"
SP = "Patterns/Analysis/Spectra.lean"
AL = "Patterns/Finite/Algebra.lean"
RK = "Patterns/Finite/Ranks.lean"
RC = "Patterns/Analysis/Receivers.lean"
CFO = "collapse/collapse-from-observation/CollapseFromObservation/"
TC = CFO + "TripsColour.lean"
TT = CFO + "TripsTargets.lean"
DW = CFO + "DomainWaves.lean"
CA = CFO + "ConservationAxiom.lean"
UP = "quarks/Quarks/Up/Colour.lean"
PC = "Pilot/P/Constants.lean"
IWS = "internal-wave-speed/InternalWaveSpeed/WholeEnergy.lean"
R2 = "Patterns/Round2/SpaceColour.lean"
CONF = "particle-patterns/ParticlePatterns/Confinement.lean"
COMP = "particle-patterns/ParticlePatterns/Composition.lean"
GB2 = "docs/general-batch-2/codex_draft/GeneralBatch2.lean"
DC6 = "docs/space-colour/derive/scripts/fix/DeriveColourC6.lean"
CK6 = "docs/space-colour/reviews/check_colour_c6_scripts/CheckColourC6.lean"

NP = "PROVED, NOT PUBLIC"
PL = "PLACED, NOT PUBLIC"
SC = "PROVED IN SCRATCH"
DF = "DEFINITION"
PATN = "patterns root, certified module; no independent review"
UPN = "the up quark's colour Lemma (a case file; quark-up c1 moves it to this document's general file); no independent review"
GB2N = "Codex draft of General Batch 2, checked (CHECK-DRAFT-GENERAL-BATCH-2), its corrections applied (FIX-DRAFTS-5); not frozen"
DC6N = "the derivation's scratch Lean (DERIVE-COLOUR-C6, fixed), compiled, three standard axioms; checked (CHECK-COLOUR-C6)"
CK6N = "the checker's scratch Lean (CHECK-COLOUR-C6), compiled, three standard axioms"
R2N = "frozen (plan/FROZEN.json), placed by LEAN-WRITER-2, verified; witnessed (WITNESS-ROUND2); no independent review of the placed file yet"

# Every cited declaration:
# (display name, name in its file, root, file, status word, note, point, in Appendix C?, audit verdict, which hit)
#   root PAT: the patterns root (local only); WC: the index repository (TR).
#   audit verdict (BUILD_COMMON_v2, addition 1) for what this document HOLDS: ON CHAIN, STEP, DUPLICATE (of ...),
#   SPECIFIC (general form ...), UNUSED; CITED for a statement another document holds.
DECLS = [
    # 3.1 the space and its Form; the selector
    ("twisted_product_periodic", None, "PAT", V, NP, PATN, "3.1", True, "STEP (inside colour_variation)", 0),
    ("colour_variation", None, "PAT", V, NP, PATN, "3.1", True, "ON CHAIN (2.1)", 0),
    ("colour_euler", None, "PAT", V, NP, PATN, "3.1", True, "ON CHAIN (2.1)", 0),
    ("harm", None, "PAT", R2, DF, "copied byte for byte from the frozen core", "3.1", True, "STEP (definition of select_form_colour)", 0),
    ("readJ", None, "PAT", R2, DF, "", "3.1", True, "STEP (definition of select_form_colour)", 0),
    ("readE", None, "PAT", R2, DF, "", "3.1", True, "STEP (definition of select_form_colour)", 0),
    ("Wave", None, "PAT", R2, DF, "", "3.1", True, "STEP (definition of select_form_colour)", 0),
    ("ColourTargets", None, "PAT", R2, DF, "", "3.1", True, "STEP (definition of select_form_colour)", 0),
    ("select_form_colour", None, "PAT", R2, PL, R2N + "; plan/FROZEN.json row of c6 (i)", "3.1", True, "ON CHAIN (2.1)", 0),
    ("twisted_targets", None, "WC", DC6, SC, DC6N, "3.1", True, "SPECIFIC (select_form_colour (i) at the half-shift 1/2)", 0),
    ("periodic_targets", None, "WC", DC6, SC, DC6N, "3.1", True, "SPECIFIC (select_form_colour (i) at the half-shift 0)", 0),
    ("twisted_zero_fails", None, "WC", DC6, SC, DC6N, "3.1", True, "SPECIFIC (select_form_colour (ii) at the half-shift 1/2; the content of circuit_closing_excludes_zero)", 0),
    ("twisted_ne_periodic", None, "WC", DC6, SC, DC6N, "3.1", True, "SPECIFIC (select_form_colour (iii) at the half-shifts 0 and 1/2)", 0),
    # 3.2 the spectrum
    ("harmonic_twisted_iff", None, "PAT", A, NP, PATN, "3.2", True, "ON CHAIN (2.2)", 0),
    ("twisted_to_periodic", None, "PAT", A, NP, PATN, "3.2", True, "STEP", 0),
    ("twisted_spectrum", None, "PAT", SP, NP, PATN, "3.2", True, "ON CHAIN (2.2)", 0),
    ("harmonic_frequency", None, "PAT", A, NP, PATN, "3.2", True, "ON CHAIN (2.2)", 0),
    ("colour_lowest", None, "PAT", IWS, NP, PATN + "; listed here by SERIES-ALIGN-6", "3.2", True, "ON CHAIN (2.2)", 0),
    ("twisted_reconstruction", None, "PAT", A, NP, PATN, "3.2", True, "ON CHAIN (2.2)", 0),
    ("free_evolution_isometry", None, "PAT", A, NP, PATN, "3.2", True, "ON CHAIN (2.2)", 0),
    ("wave_twisted", None, "PAT", UP, NP, UPN, "3.2", True, "ON CHAIN (2.2, on finite band sets)", 0),
    ("free_equation", None, "PAT", UP, NP, UPN, "3.2", True, "ON CHAIN (2.2, on finite band sets)", 0),
    # 3.3 the readings and the cone
    ("colour_wave_cone", None, "WC", GB2, SC, GB2N, "3.3", True, "ON CHAIN (2.3)", 0),
    ("colour_cone", None, "PAT", AL, NP, PATN, "3.3", True, "ON CHAIN (2.3)", 0),
    ("colour_directional_unique", None, "PAT", AL, NP, PATN, "3.3", True, "ON CHAIN (2.3)", 0),
    ("directional_sums", None, "PAT", A, NP, PATN, "3.3", True, "ON CHAIN (2.3)", 0),
    ("directional_bound_fe", None, "PAT", UP, NP, UPN, "3.3", True, "DUPLICATE (directional_sums with colour_cone give it on every finite-energy family)", 0),
    ("cone_realized", None, "PAT", UP, NP, UPN, "3.3", True, "ON CHAIN (2.3); DUPLICATE of colour_wave_cone's realization once c1 is frozen", 0),
    ("occupied_zero_band", None, "PAT", UP, NP, UPN, "3.3", True, "ON CHAIN (2.3, the occupied zero, every band)", 0),
    ("loop_readings", None, "PAT", UP, NP, UPN + "; rests on the provisional pilot closure colour_fibre_function_space_goal_closed (re-audit owed)", "3.3", True, "ON CHAIN (2.3, on finite band sets)", 0),
    ("colour_examples", None, "PAT", AL, NP, PATN, "3.3", True, "SPECIFIC (numbers at nu = 2; colour_cone is the general form)", 0),
    # 3.4 what is kept
    ("colour_energy_power", None, "PAT", V, NP, PATN, "3.4", True, "ON CHAIN (2.4)", 0),
    ("colour_J_power", None, "PAT", V, NP, PATN, "3.4", True, "ON CHAIN (2.4)", 0),
    ("persistence", None, "PAT", UP, NP, UPN, "3.4", True, "ON CHAIN (2.4, every line, finite band sets)", 0),
    ("opposite_drives_power", None, "PAT", A, NP, PATN, "3.4", True, "ON CHAIN (2.4)", 0),
    ("collapse_keeps_of_conservation", None, "PAT", CA, NP, PATN + "; held by object-collapse", "3.4", True, "CITED", 0),
    # 3.5 colour by definition
    ("alternating_three_count", None, "PAT", AL, NP, PATN + "; CL4's arithmetic, on the comparison premises (IMPORT)", "3.5", True, "CITED (DEF C-1, comparison side)", 0),
    ("empty_signal", None, "PAT", RC, NP, PATN + "; CL5: the free loop emits nothing (the fixture's definition)", "3.5", True, "CITED (DEF C-1)", 0),
    # 3.6 one reading, any number of lines
    ("colour_fibre", None, "PAT", A, NP, PATN, "3.6", True, "ON CHAIN (2.6)", 0),
    ("direction_vector", None, "PAT", A, NP, PATN, "3.6", True, "STEP (inside colour_fibre)", 0),
    ("colour_fixed_action", None, "PAT", A, NP, PATN, "3.6", True, "ON CHAIN (2.6)", 0),
    ("colour_fixed_action_floor", None, "PAT", AL, NP, PATN, "3.6", True, "DUPLICATE (colour_fixed_action, every finite-energy family)", 0),
    ("colour_two_band_realization", None, "PAT", AL, NP, PATN, "3.6", True, "DUPLICATE (colour_fixed_action, its reverse direction)", 0),
    ("band_signed_action", None, "PAT", AL, NP, PATN, "3.6", True, "STEP", 0),
    ("line_count_iff", None, "WC", GB2, SC, GB2N, "3.6", True, "ON CHAIN (2.6)", 0),
    ("lines_free_at_reading", None, "WC", GB2, SC, GB2N, "3.6", True, "DUPLICATE (one direction of line_count_iff)", 0),
    ("three_harmonics", None, "PAT", AL, NP, PATN, "3.6", True, "SPECIFIC (line_count_iff at k = 3)", 0),
    ("k_harmonics", None, "PAT", AL, NP, PATN, "3.6", True, "SPECIFIC (line_count_iff at one boundary reading)", 0),
    ("k_line_wave", None, "PAT", UP, NP, UPN, "3.6", True, "SPECIFIC (line_count_iff at one boundary reading)", 0),
    # 3.7 the reversal
    ("reflection", None, "PAT", UP, NP, UPN, "3.7", True, "ON CHAIN (2.7)", 0),
    ("wave_reflect", None, "PAT", UP, NP, UPN, "3.7", True, "ON CHAIN (2.7)", 0),
    ("self_conjugate_pair", None, "PAT", UP, NP, UPN, "3.7", True, "SPECIFIC (the band pair 0, -1; reflection is the general form)", 0),
    ("neutral_pair_symmetric", None, "PAT", UP, NP, UPN, "3.7", True, "SPECIFIC (one neutral pair; reflection and occupied_zero_band are the general forms)", 0),
    # 3.8 the cycles, the lattices and the turn
    ("colour_circuit_returns_neg", None, "PAT", TC, NP, PATN, "3.8", True, "ON CHAIN (2.8)", 0),
    ("colour_double_circuit_returns", None, "PAT", TC, NP, PATN, "3.8", True, "ON CHAIN (2.8)", 0),
    ("colour_cycle_actions", None, "PAT", TC, NP, PATN, "3.8", True, "ON CHAIN (2.8)", 0),
    ("colour_closings", None, "PAT", TC, NP, PATN, "3.8", True, "ON CHAIN (2.8)", 0),
    ("circuit_closing_excludes_zero", None, "PAT", TC, NP, PATN, "3.8", True, "ON CHAIN (2.8)", 0),
    ("circuit_closing_imp_double", None, "PAT", TC, NP, PATN, "3.8", True, "ON CHAIN (2.8)", 0),
    ("same_lattice_up_to_unit", None, "PAT", TC, NP, PATN, "3.8", True, "ON CHAIN (2.8)", 0),
    ("lowest_band_readings", None, "PAT", TC, NP, PATN, "3.8", True, "SPECIFIC (the lowest band only; colour_cycle_actions is the general form)", 0),
    ("leaf_reading", None, "PAT", A, NP, PATN, "3.8", True, "STEP (inside leaf_reading_range)", 0),
    ("leaf_reading_range", None, "PAT", A, NP, PATN, "3.8", True, "ON CHAIN (2.8)", 0),
    ("chart_return_iff", None, "PAT", A, NP, PATN, "3.8", True, "ON CHAIN (2.8)", 0),
    ("no_least_action", None, "PAT", A, NP, PATN, "3.8", True, "ON CHAIN (2.8)", 0),
    ("amplitude_scaling", None, "PAT", UP, NP, UPN, "3.8", True, "STEP (inside no_least_action_lines)", 0),
    ("no_least_action_lines", None, "PAT", UP, NP, UPN, "3.8", True, "DUPLICATE (no_least_action, with amplitude_scaling)", 0),
    ("closed_cycle_lattice_loop", None, "PAT", R2, PL, R2N + "; plan/FROZEN.json row of c6 (ii), general over every half-shift", "3.8", True, "ON CHAIN (2.8)", 0),
    ("ColourTurn_goal", None, "PAT", TT, "GOAL", "a statement of what is open, not a theorem", "3.8", True, "ON CHAIN as a goal (2.8); to restate on READ-TURN or widen to the lattice", 0),
    ("rotation_point_form", None, "WC", DC6, SC, DC6N, "3.8", True, "STEP (of c6 (iii) turns_of_geometry)", 0),
    ("continuous_unit_sign_const", None, "WC", DC6, SC, DC6N, "3.8", True, "STEP (of c6 (iii) turns_of_geometry)", 0),
    ("trip_readings", None, "WC", CK6, SC, CK6N + "; on no freeze list yet", "3.8", True, "ON CHAIN (2.8); not frozen: owed (OPEN_PROOFS TRIP-READINGS)", 0),
    # 3.9 the two domains
    ("colour_line_sign", None, "PAT", DW, NP, PATN, "3.9", True, "ON CHAIN (2.9)", 0),
    ("electric_colour_joint_only", None, "PAT", DW, NP, PATN, "3.9", True, "SPECIFIC (attr-standing-waves C3 at the unit 1; queue L-b)", 0),
    ("net_count_integrality", None, "PAT", COMP, NP, PATN, "3.9", True, "CITED", 0),
    ("electric_thirds", None, "PAT", CONF, NP, PATN, "3.9", True, "CITED", 0),
    ("separated_electric", None, "PAT", CONF, NP, PATN, "3.9", True, "CITED", 0),
    # 3.10 the constants
    ("fits_shift", None, "PAT", PC, NP, PATN + "; the colour Pilot's copy of space-charge 3.11's statement", "3.10", True, "CITED (space-charge 3.11)", 0),
    ("Pilot.Unfixed.Constants.aC", "aC", "PAT", PC, NP, PATN, "3.10", True, "SPECIFIC (fits_shift for one constant)", 0),
    ("Pilot.Unfixed.Constants.νC", "νC", "PAT", PC, NP, PATN, "3.10", True, "SPECIFIC (fits_shift for one constant)", 0),
    ("Pilot.Unfixed.Constants.MC", "MC", "PAT", PC, NP, PATN, "3.10", True, "SPECIFIC (fits_shift for one constant)", 0),
    ("Pilot.Fixes.Constants.aC_by_candidates", "aC_by_candidates", "PAT", PC, NP, PATN, "3.10", True, "SPECIFIC (space-charge c5 for one constant)", 0),
    ("Pilot.Fixes.Constants.νC_by_candidates", "νC_by_candidates", "PAT", PC, NP, PATN, "3.10", True, "SPECIFIC (space-charge c5 for one constant)", 0),
    ("Pilot.Fixes.Constants.MC_by_candidates", "MC_by_candidates", "PAT", PC, NP, PATN, "3.10", True, "SPECIFIC (space-charge c5 for one constant)", 0),
    ("Pilot.Needed.Constants.cC_len", "cC_len", "PAT", PC, NP, PATN, "3.10", True, "SPECIFIC (space-charge c5 for one observation)", 0),
    ("Pilot.Needed.Constants.cC_mode", "cC_mode", "PAT", PC, NP, PATN, "3.10", True, "SPECIFIC (space-charge c5 for one observation)", 0),
    ("Pilot.Needed.Constants.cC_energy", "cC_energy", "PAT", PC, NP, PATN, "3.10", True, "SPECIFIC (space-charge c5 for one observation)", 0),
    ("c_ranks", None, "PAT", RK, NP, PATN + "; arithmetic on a printed matrix (cProspective)", "3.10", True, "STEP (cProspective is derived by colour_forward_rows)", 0),
    ("rank_no_rows", None, "PAT", RK, NP, PATN + "; its one holder is lib-anchors", "3.10", True, "CITED (lib-anchors)", 0),
    ("colour_forward_rows", None, "WC", GB2, SC, GB2N, "3.10", True, "ON CHAIN (2.10)", 0),
    ("colour_wave_scale_invariance", None, "WC", GB2, SC, GB2N, "3.10", True, "ON CHAIN (2.10)", 0),
    # 3.11 the clock rate
    ("clock_change_canonical", None, "WC", GB2, SC, GB2N, "3.11", True, "DUPLICATE (an instance of object-geometry c1 (ii) modal_totals_kept, held there)", 0),
    ("clock_registration_finite", None, "WC", GB2, SC, GB2N, "3.11", True, "SPECIFIC (the K_C instance of object-geometry c1 (ii))", 0),
    ("clock_registration", None, "PAT", UP, NP, UPN, "3.11", True, "SPECIFIC (one line; register CLOCK-REG)", 0),
    # 3.12 gravity
    ("complete_cancellation", None, "PAT", UP, NP, UPN, "3.12", True, "ON CHAIN (2.12)", 0),
    # 3.13 the decision
    ("eight_only_su3", None, "WC", DC6, SC, DC6N + "; not to be written as a root proof (G7)", "3.13", True, "STEP (arithmetic of Step 7; not written in the root, G7)", 0),
    ("level_eight_iff", None, "WC", CK6, SC, CK6N, "3.13", True, "STEP (arithmetic of the slot's route)", 0),
    ("re_det_kept_iff", None, "WC", CK6, SC, CK6N + "; the comparison side (values with three complex entries)", "3.13", True, "CITED (comparison side)", 0),
]

# This document's own Lean statements, still to come (SPEC list (c); DERIVE-COLOUR-C6 section 8).
TO_COME = {
    "holonomy_circle_bridge": "c2",
    "turns_of_geometry": "c6iii",
}

POINT_TITLES = {
    "3.1": "The space and its Form; the selector",
    "3.2": "The spectrum",
    "3.3": "The readings and the cone",
    "3.4": "What is kept",
    "3.5": "Colour, by its definition",
    "3.6": "One reading, any number of lines",
    "3.7": "The reversal",
    "3.8": "The cycles, their lattices, and the turn",
    "3.9": "The two domains",
    "3.10": "The constants",
    "3.11": "On a clock of any rate",
    "3.12": "What this space gives the account of gravity",
    "3.13": "How the decision would be made",
}

E = html.escape
DECL_RE = r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial)\s+)*(theorem|lemma|def|abbrev|structure)\s+%s(?=[\s:({\[]|$)"


def root_path(root, rel):
    if root == "PAT":
        return os.path.join(PAT, rel.replace("/", os.sep))
    if root == "WC":
        return os.path.join(TR, rel.replace("/", os.sep))
    return None


def statement_of(lines, i, kind):
    """From line i (0-based): a theorem to the ':=' that opens its proof at bracket depth 0 (a ':=' of a
    'let' inside the statement is skipped); a definition or structure to the first blank line or
    docstring after it."""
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
                    if not re.match(r"\s*let\s", ln[:j]):
                        cut = j
                        break
                j += 1
            if cut is not None:
                out.append(ln[:cut].rstrip())
                break
            out.append(ln.rstrip())
        return "\n".join(out).rstrip()
    for k, ln in enumerate(lines[i:]):
        if k > 0 and (not ln.strip() or ln.lstrip().startswith("/--") or ln.lstrip().startswith("/-!")):
            break
        out.append(ln.rstrip())
    return "\n".join(out).rstrip()


def load_decls():
    cards = {}
    for disp, look, root, rel, word, note, point, card, audit, which in DECLS:
        if disp in cards:
            raise SystemExit("listed twice: " + disp)
        name = look or disp
        d = {"name": disp, "look": name, "root": root, "file": rel, "word": word, "note": note,
             "point": point, "card": card, "audit": audit}
        path = root_path(root, rel)
        if not os.path.isfile(path):
            raise SystemExit("no file for %s: %s" % (disp, path))
        with open(path, encoding="utf-8") as fh:
            lines = fh.read().replace("\r", "").split("\n")
        pat = re.compile(DECL_RE % re.escape(name))
        hits = [k for k, ln in enumerate(lines) if pat.match(ln)]
        if not hits or which >= len(hits) or (len(hits) > 1 and which is None):
            raise SystemExit("declarations of %s in %s: %d (which = %s)" % (name, rel, len(hits), which))
        if len(hits) > 1:
            print("NOTE %s: %d declarations in %s, hit %d taken (line %d)" % (name, len(hits), rel, which,
                                                                             hits[which] + 1))
        k = hits[which]
        kind = pat.match(lines[k]).group(1)
        d["line"] = k + 1
        d["kind"] = kind
        d["statement"] = statement_of(lines, k, kind)
        if "msg_" in d["statement"]:
            raise SystemExit("a message number in the statement of " + disp)
        if root == "WC":
            d["url"] = "../../" + rel
        cards[disp] = d
    return cards


def pill(word):
    return '<span class="pill %s">%s</span>' % (PILL[word], word)


def link(d):
    n = E(d["name"])
    if d["root"] == "WC":
        return '<a class="wc" href="%s"><code>%s</code></a>' % (E(d["url"]), n)
    return '<code class="np">%s</code>' % n


def where(d):
    if d["root"] == "WC":
        return '<a class="wc" href="%s"><code>%s</code></a>, line %d (index repository, working copy)' % (
            E(d["url"]), E(d["file"]), d["line"])
    return '<code>%s</code>, line %d (patterns root, local only, not public)' % (E(d["file"]), d["line"])


def read_part(name):
    path = os.path.join(PARTS, name)
    if not os.path.isfile(path):
        raise SystemExit("no part %s" % path)
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def main():
    cards = load_decls()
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
        return '<a href="#c-%s">its statement</a>' % E(cid(n))

    def rep_t(m):
        n = m.group(1).strip()
        if n not in TO_COME:
            raise SystemExit("{{T:%s}}: not a card of this document" % n)
        tc_used[n] += 1
        return '<a class="tcl" href="#card-%s"><code>%s</code></a> %s' % (TO_COME[n], E(n), pill("TO COME"))

    def rep_r(m):
        rel, label = m.group(1).strip(), m.group(2).strip()
        path = os.path.normpath(os.path.join(ART, rel.replace("/", os.sep)))
        if not os.path.isfile(path):
            raise SystemExit("{{R:%s|...}}: no such file in the index repository" % rel)
        return '<a class="wc" href="%s">%s</a>' % (E(rel), label)

    text = re.sub(r"\{\{(LS|L):([^}|]+)\}\}", rep_l, text)
    text = re.sub(r"\{\{S:([^}|]+)\}\}", rep_s, text)
    text = re.sub(r"\{\{C:([^}|]+)\}\}", rep_c, text)
    text = re.sub(r"\{\{T:([^}|]+)\}\}", rep_t, text)
    text = re.sub(r"\{\{R:([^}|]+)\|([^}]+)\}\}", rep_r, text)
    left = re.findall(r"\{\{[^}]*\}\}|\{\{|<!--FIG[^>]*-->", text)
    if left:
        raise SystemExit("unfilled: " + ", ".join(sorted(set(left))))

    # Appendix C: the statements, by point
    blocks = []
    for point in sorted(POINT_TITLES, key=lambda p: int(p.split(".")[1])):
        ds = [d for d in cards.values() if d["point"] == point and d["card"]]
        if not ds:
            continue
        blocks.append('<h3 id="cg-%s">%s</h3>' % (point.replace(".", ""), E("Point %s · %s" % (point, POINT_TITLES[point]))))
        for d in ds:
            kindw = "definition" if d["kind"] in ("def", "abbrev", "structure") else "theorem"
            note = (" · " + E(d["note"])) if d["note"] else ""
            blocks.append('<div class="card" id="c-%s"><h4><code>%s</code></h4>'
                          '<p class="gl">%s · %s%s · %s</p><pre class="src">%s</pre></div>'
                          % (E(cid(d["name"])), E(d["name"]), kindw, pill(d["word"]), note,
                             where(d), E(d["statement"])))
    appx = "\n".join(blocks)

    # Section 5's table: every cited theorem, then this document's statements to come
    rows = []
    for d in cards.values():
        if d.get("kind") in ("def", "abbrev", "structure") and d["word"] != "GOAL":
            continue
        rows.append('<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>'
                    % (E(d["point"]), link(d), pill(d["word"]), E(d["audit"])))
    tc_rows = []
    for n, cardid in TO_COME.items():
        tc_rows.append('<tr><td>%s</td><td><a class="tcl" href="#card-%s"><code>%s</code></a></td><td>%s</td></tr>'
                       % (E(cardid), E(cardid), E(n), pill("TO COME")))
    text = text.replace("<!--APPXC-->", appx).replace("<!--S5TABLE-->", "\n".join(rows))
    text = text.replace("<!--S5TOCOME-->", "\n".join(tc_rows))
    words = Counter(d["word"] for d in cards.values())
    text = text.replace("<!--NDECLS-->", str(len(cards)))
    left = re.findall(r"<!--(?:APPXC|S5TABLE|S5TOCOME|N[A-Z]+)-->", text)
    if left:
        raise SystemExit("unfilled: " + ", ".join(sorted(set(left))))
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)

    # The audit table (markdown) for the hand-back
    os.makedirs(os.path.dirname(AUDIT), exist_ok=True)
    lines = ["| Point | Lean | Where | Status | Verdict |", "|---|---|---|---|---|"]
    verdicts = Counter()
    for d in cards.values():
        v = re.split(r" \(|;", d["audit"])[0].strip()
        verdicts[v] += 1
        lines.append("| %s | `%s` | %s:%d | %s | %s |" % (d["point"], d["name"], d["file"], d["line"], d["word"], d["audit"]))
    lines.append("")
    lines.append("Verdicts: " + ", ".join("%s %d" % kv for kv in sorted(verdicts.items())))
    with open(AUDIT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines) + "\n")

    never = [n for n in cards if not used[n]]
    print("wrote", OUT)
    print("bytes", len(text.encode("utf-8")), "declarations", len(cards), dict(words))
    print("audit verdicts:", dict(verdicts))
    print("to come cited:", dict(tc_used))
    if never:
        print("NOTE declared but never cited in the text:", ", ".join(never))


def cid(n):
    return re.sub(r"[^A-Za-z0-9_-]", "-", n)


if __name__ == "__main__":
    main()
