# build.py: assemble the working page units-distance-velocity.html ("The fundamental units of distance
# and velocity") from ..\parts\. Adapted (BUILD-units-distance-velocity, 6 December 2026) from
# collapse-velocity's copy of GR-Dec 3\doc3\tools\build.py; neither is changed. Changed here: the
# declarations, the points (3.1 to 3.8), the statements to come, the status word for the statements
# placed in the patterns root (PLACED, NOT PUBLIC), {{R:...}} may carry an anchor (#id) after the file,
# and --dump writes the statements alone to a scratch file for reading. What it does:
#   1. reads every cited Lean declaration from its own file: the local clone of the public repository
#      (lean-proofs, general-relativity; or particle-reconstruction-lean-proofs, compared line for line
#      with the patterns root's copy), or the patterns root (local only, not public); finds its line;
#      copies its statement (from the keyword to the ":=" that opens the proof, or a definition whole)
#      character for character;
#   2. writes Appendix C (the statements, each only HTML-escaped; docstrings are not printed: they are
#      the library's narrative and carry nothing) and Section 5's table of proofs with their status;
#   3. puts in the figures (<!--FIG name--> from parts\fig_name.html);
#   4. fills the placeholders of the hand-written parts:
#        {{L:name}}    a cited declaration: a public one links to its line in the public repository
#                      (the address general_links.json gives where it has the name, and the line must
#                      agree); a declaration of the patterns root is printed as code with "not public";
#        {{LS:name}}   the same, followed by its status word;
#        {{S:name}}    the status word alone;
#        {{C:name}}    a link to its statement in Appendix C;
#        {{T:name}}    a Lean statement of this document still to come (its card in Section 4);
#        {{D6:anchor|text}}, {{D10:anchor|text}}, {{D11:anchor|text}}  links to Documents 6, 10 and 11
#                      (public pages), the anchor checked on the local copy in GR-Dec 3;
#        {{D5:text}}   a link to Document 5 (public page);
#        {{R:path|text}}  a link to a file of the index repository, relative to this page (an anchor
#                      after "#" allowed); the file must exist;
#   5. joins the parts into the one HTML file.
# A name that cannot be resolved stops the build, and so does a placeholder left unfilled.
# Run: python -I -B -X utf8 build.py          (the page)
#      python -I -B -X utf8 build.py --dump   (the statements alone, to ..\renders\statements_dump.txt)
import html
import json
import os
import re
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)                      # TR\docs\units-distance-velocity
TR = os.path.dirname(os.path.dirname(ART))       # TR
GR = os.path.dirname(TR)                         # GR-Dec 3
PARTS = os.path.join(ART, "parts")
OUT = os.path.join(ART, "units-distance-velocity.html")
PUB = r"SITES\lean-proofs\general-relativity"
PUB_URL = "https://github.com/ChrisBergstromBeamish/lean-proofs/blob/main/general-relativity/"
PRL = r"SITES\particle-reconstruction-lean-proofs"
PRL_URL = "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/main/"
PAT = r"LEAN\patterns"
SITE = ("https://chrisbergstrombeamish.github.io/general-relativity/Relativity/Textbook-Solution-Does-Not-"
        "Conserve-Energy/")
D10_NAME = ("Document_10_One_Causal_Boundary_for_Every_Observer_Holds_Exactly_Where_the_Integral_of_f_dr_"
            "Between_Them_Is_Zero.html")
D11_NAME = ("Document_11_As_Time_Along_a_Body_Has_No_Bound_Where_the_Clock_Rate_Is_Zero_and_Runs_the_Other_"
            "Way_Past_It_in_Every_Continued_Account_of_an_Observer_in_Free_Motion.html")
OTHER_DOCS = {"D10": (SITE + D10_NAME, os.path.join(GR, D10_NAME)),
              "D11": (SITE + D11_NAME, os.path.join(GR, D11_NAME))}
D6_URL = SITE + "Document_6_The_Conservation_Laws_Give_the_Field_Equations.html"
D6_LOCAL = os.path.join(GR, "Document_6_The_Conservation_Laws_Give_the_Field_Equations.html")
D5_URL = SITE + "Document_5_Conservation_Requires_That_Changes_Are_Instantaneous.html"

ORDER = ["p00_head.html", "p01_top.html", "p02_against.html", "p03_s1.html", "p04_s2.html", "p05_s3.html",
         "p06_s4.html", "p07_s5.html", "p08_s6.html", "p09_s7.html", "p10_appx.html", "p11_tail.html"]

# The status words, each with its pill class.
PILL = {"DEFINITION": "df", "PROVED": "fixed", "PROVED, REVIEW PENDING": "rp",
        "PROVED, NOT PUBLIC": "np", "PLACED, NOT PUBLIC": "np", "FROZEN": "fz",
        "TO COME": "tc", "MATHLIB": "ml"}

# Every cited declaration: (name, root, file, status word, review or note, point, card?)
#   root PUB: lean-proofs, general-relativity (public); PRL: particle-reconstruction-lean-proofs
#   (public; the same file as the patterns root's, compared at every build); PAT: the patterns root
#   (local only).
# Statuses as on file on 6 December 2026: the README of Proofs/General (REV-9, REV-10, REV-11B, REV-15);
# GR_PROMPT.md (moving_observer_reads: proved, review pending); SR-1 (Proofs/SR/FromConservation.lean):
# public, no independent review on file; the READMEs of minimum-scale and internal-wave-speed (MIN-1,
# FUND-1, SPEED-1, SPEED-2, SPEED-3: one independent review each on 30 November 2026, before the proof
# gate; SPEED-3's kernel replay not run in the project); plan/FROZEN.json rows 62 to 71 (U-1R: placed
# 6 December 2026, 04:25 PST, by LEAN-WRITER-2, in Patterns/Round2/; verified against the freeze;
# no independent review yet); OWN-1 (patterns root, local only).
MS = "minimum-scale/MinimumScale/"
IWS = "internal-wave-speed/InternalWaveSpeed/"
FUND = MS + "Fundamental.lean"
UNITS = MS + "Units.lean"
SU = IWS + "SpeedUnit.lean"
SF = IWS + "SpeedFix.lean"
R2 = "Patterns/Round2/UnitsDistanceVelocity.lean"
SR = "Proofs/SR/FromConservation.lean"
GATE = "%s; one independent review, 30 November 2026, before the proof gate; the gate review owed (a7)"
GATE3 = ("SPEED-3; one independent review, 30 November 2026, before the proof gate; the gate review and the "
         "kernel replay in the project owed (a7)")
FUNDN = GATE % "FUND-1"
MIN1 = GATE % "MIN-1"
SP1 = GATE % "SPEED-1"
SP2 = GATE % "SPEED-2"
# A public file that differs from the patterns root's copy, read on 6 December 2026 (diff): the patterns
# root states MIN-1's A5 as CB-INSIDE (ReadInside, with readInside_iff), 2 December 2026, every
# conclusion unchanged; the public copy states A5. The page links the public copy and says so.
KNOWN_DIFF = {MS + "Pairing.lean": "MIN-1's A5 restated as CB-INSIDE in the patterns root (2 December 2026); "
                                   "the same condition by readInside_iff; every conclusion unchanged"}
CBI = ("; the public copy states A5, the patterns root's copy CB-INSIDE (2 December 2026), the same condition, "
       "every conclusion unchanged")
ISP = "freeze_cores/Round3_IspeedCore.lean"
ISPN = ("object-granularity's card %s; frozen 6 December 2026 (plan/FROZEN.json), proved in scratch "
        "(DERIVE-ISPEED, checked and fixed); not placed, not public")
PLC = "U-1R; placed 6 December 2026 (plan/FROZEN.json, verified against the freeze); no independent review yet"
SRN = "SR-1, %s; public, no independent review on file"
DECLS = [
    # 3.1 no comparison says what small is
    ("World.atUnits", "PRL", FUND, "DEFINITION", "FUND-1: the change of units", "3.1", True),
    ("Ratio.number", "PRL", FUND, "DEFINITION", "FUND-1: a pure number as a row", "3.1", True),
    ("ratio_invariant", "PRL", FUND, "PROVED", FUNDN, "3.1", True),
    ("ratios_at_any_units", "PRL", FUND, "PROVED", FUNDN, "3.1", True),
    ("ratio_partner", "PRL", FUND, "PROVED", FUNDN, "3.1", True),
    ("ratios_force_iff_constant", "PRL", FUND, "PROVED", FUNDN, "3.1", True),
    ("no_ratio_forces_unit", "PRL", FUND, "PROVED", FUNDN, "3.1", True),
    ("forms_at_units", "PRL", FUND, "PROVED", FUNDN, "3.1", True),
    # 3.2 anchors are anchors
    ("reaches_underived", "PRL", FUND, "PROVED", FUNDN, "3.2", True),
    ("derivation_terminates", "PRL", FUND, "PROVED", FUNDN, "3.2", True),
    ("no_underived_infinite_chain", "PRL", FUND, "PROVED", FUNDN, "3.2", True),
    ("no_reachable_underived_infinite_chain", "PRL", FUND, "PROVED", FUNDN, "3.2", True),
    ("units_underived", "PRL", FUND, "PROVED", FUNDN, "3.2", True),
    ("unit_derivation_ends_at_anchor", "PRL", FUND, "PROVED", FUNDN, "3.2", True),
    ("dimensional_derivation_has_anchor", "PRL", FUND, "PROVED", FUNDN, "3.2", True),
    ("distinguishing_input_is_observation", "PRL", FUND, "PROVED", FUNDN, "3.2", True),
    # 3.3 three anchors
    ("unique_units", "PRL", FUND, "PROVED", FUNDN, "3.3", True),
    ("three_anchors", "PRL", UNITS, "PROVED", MIN1, "3.3", True),
    ("classify", "PRL", UNITS, "PROVED", MIN1, "3.3", True),
    ("scale_orbit", "PRL", UNITS, "PROVED", MIN1, "3.3", True),
    ("fixed_action_speed_orbit", "PRL", FUND, "PROVED", FUNDN, "3.3", True),
    ("fundamental_of_rescaling", "PRL", FUND, "PROVED", FUNDN, "3.3", True),
    ("three_fundamental", "PRL", FUND, "PROVED", FUNDN, "3.3", True),
    ("registered_three_fundamental", "PRL", FUND, "PROVED", FUNDN, "3.3", True),
    ("without_action", "PRL", FUND, "PROVED", FUNDN, "3.3", True),
    ("without_speed", "PRL", FUND, "PROVED", FUNDN, "3.3", True),
    ("without_vibration", "PRL", FUND, "PROVED", FUNDN, "3.3", True),
    ("replace_anchor", "PRL", FUND, "PROVED", FUNDN, "3.3", True),
    ("calibrated_units", "PRL", FUND, "PROVED", FUNDN, "3.3", True),
    ("units_from_vibration", "PRL", SU, "PROVED", SP2, "3.3", True),
    ("indexed_vibration", "PRL", UNITS, "PROVED", MIN1, "3.3", True),
    ("indexed_registration", "PRL", FUND, "PROVED", FUNDN, "3.3", True),
    ("millikan_training", "PRL", UNITS, "PROVED", MIN1 + "; data of AN-1's test, held by lib-anchors (a8)",
     "3.3", False),
    ("millikan_action", "PRL", UNITS, "PROVED", MIN1 + "; data of AN-1's test, held by lib-anchors (a8)",
     "3.3", False),
    # 3.4 time is just distance
    ("light_path", "PUB", "Proofs/General/FieldEquations.lean", "PROVED", "REV-10, its corrections applied",
     "3.4", True),
    ("ms26", "PRL", MS + "Pairing.lean", "PROVED", MIN1 + "; collapse-minimum-step's" + CBI, "3.4", True),
    ("euclidean_step", "PRL", MS + "Pairing.lean", "PROVED", MIN1 + "; collapse-minimum-step's", "3.4", True),
    ("pure_time", "PRL", MS + "Pairing.lean", "PROVED", MIN1 + "; collapse-minimum-step's", "3.4", True),
    ("axis_separation", "PRL", MS + "Geometric.lean", "PROVED", MIN1 + "; collapse-minimum-step's", "3.4", True),
    ("overlap_neg", "PRL", MS + "Geometric.lean", "PROVED", MIN1 + "; collapse-minimum-step's", "3.4", False),
    # 3.5 speed in the unit C
    ("speed_coordinate", "PRL", SU, "PROVED", SP2, "3.5", True),
    ("zero_in_frame", "PRL", SU, "PROVED", SP2, "3.5", True),
    ("rescale_reading", "PRL", SU, "PROVED", SP2, "3.5", True),
    ("unit_orbit", "PRL", SU, "PROVED", SP2, "3.5", True),
    ("ClockEnergy", "PRL", SU, "DEFINITION", "SPEED-2; its clock clause is the imported clock IP3, retired by V-2",
     "3.5", True),
    ("finite_energy_domain", "PRL", SU, "PROVED", SP2, "3.5", True),
    ("finite_speed_supremum", "PRL", SU, "PROVED", SP2, "3.5", True),
    ("energy_tendsto_at_edge", "PRL", SU, "PROVED", SP2, "3.5", True),
    ("invariant_speed_only", "PUB", SR, "PROVED, REVIEW PENDING", SRN % "SR-L17", "3.5", True),
    ("photon_group_speed", "PRL", SU, "PROVED", SP2 + "; RP premise 2 relabelled to SA-6 (a1)", "3.5", False),
    ("photon_endpoint", "PRL", SU, "PROVED", SP2 + "; RP premise 2 relabelled to SA-6 (a1)", "3.5", False),
    ("whole_speed_in_units", "PRL", SU, "PROVED", SP2 + "; its optical branch on RP premise 2, relabelled (a1)",
     "3.5", False),
    # 3.6 whose units
    ("action_same_in_A_units", "PAT", R2, "PLACED, NOT PUBLIC", PLC + " (row 62)", "3.6", True),
    ("energy_factor_from_action", "PAT", R2, "PLACED, NOT PUBLIC", PLC + " (row 63)", "3.6", True),
    ("log_entry_ratio_hasDerivAt", "PAT", R2, "PLACED, NOT PUBLIC", PLC + " (row 64)", "3.6", True),
    ("log_entry_ratio_eq", "PAT", R2, "PLACED, NOT PUBLIC", PLC + " (row 65)", "3.6", True),
    ("make_ratio_along_path", "PAT", R2, "PLACED, NOT PUBLIC", PLC + " (row 66)", "3.6", True),
    ("one_rate_iff_work_difference_integral_zero", "PAT", R2, "PLACED, NOT PUBLIC", PLC + " (row 67)", "3.6", True),
    ("balance_for_every_ratio_anySpace", "PAT", R2, "PLACED, NOT PUBLIC", PLC + " (row 68)", "3.6", True),
    ("same_holding_iff_ratio_stationary", "PAT", R2, "PLACED, NOT PUBLIC", PLC + " (row 69)", "3.6", True),
    ("same_holding_on_connected_iff", "PAT", R2, "PLACED, NOT PUBLIC", PLC + " (row 70)", "3.6", True),
    ("mode_ratio_same_iff", "PAT", R2, "PLACED, NOT PUBLIC", PLC + " (row 71)", "3.6", True),
    ("moving_observer_reads", "PUB", "Proofs/General/Motion.lean", "PROVED, REVIEW PENDING",
     "GR_PROMPT.md: proved, review pending", "3.6", True),
    ("planck_fixes_scale", "PUB", SR, "PROVED, REVIEW PENDING", SRN % "SR-L26", "3.6", True),
    ("scale_closed_by_unmarked", "PUB", SR, "PROVED, REVIEW PENDING", SRN % "SR-L25, third", "3.6", True),
    ("bridge_between_two_places", "PUB", "Proofs/General/Scale.lean", "PROVED",
     "REV-9, REV-10, its corrections applied", "3.6", True),
    ("carrier_at_place", "PUB", "Proofs/General/Motion.lean", "PROVED", "REV-10, its corrections applied",
     "3.6", True),
    ("clockStep_from_conservation", "PUB", "Proofs/General/Clock.lean", "PROVED",
     "REV-10, its corrections applied", "3.6", True),
    ("log_ratio_eq_integral", "PUB", "Proofs/General/Base.lean", "PROVED", "REV-15", "3.6", True),
    ("fixed_amount_conserved_iff_fdr_zero", "PUB", "Proofs/General/Circumstances.lean", "PROVED",
     "REV-11B, its corrections applied", "3.6", True),
    ("warped_countermodel", "PAT", "collapse/collapse-from-observation/CollapseFromObservation/Ownership.lean",
     "PROVED, NOT PUBLIC", "OWN-1; patterns root, local only; a countermodel, cited", "3.6", True),
    # 3.7 what cannot be forced, and what would fix it
    ("dispersion_dilate", "PRL", SF, "PROVED", GATE3, "3.7", True),
    ("separate_forms_any_speed", "PRL", SF, "PROVED", GATE3, "3.7", True),
    ("move_logs_agrees", "PRL", FUND, "PROVED", FUNDN, "3.7", True),
    ("dilate_onFile", "PRL", SF, "PROVED", GATE3, "3.7", True),
    ("dilate_readings", "PRL", SF, "PROVED", GATE3, "3.7", True),
    ("onFile_any_tagged_size", "PRL", SF, "PROVED", GATE3, "3.7", True),
    ("speed_not_forced", "PRL", IWS + "Identification.lean", "PROVED", SP1, "3.7", True),
    ("ledger_cannot_force_speed", "PRL", FUND, "PROVED", FUNDN, "3.7", True),
    ("onFile_no_tagged_pair", "PRL", SF, "PROVED", GATE3, "3.7", True),
    ("moving_family", "PRL", SF, "PROVED", GATE3, "3.7", True),
    ("update_keeps_step", "PRL", SF, "PROVED", GATE3, "3.7", True),
    ("tagged_pair_iff", "PRL", SF, "PROVED", GATE3, "3.7", True),
    ("line_and_circle_inverses", "PRL", SF, "PROVED", GATE3, "3.7", True),
    ("pair_bounds", "PRL", SF, "PROVED", GATE3, "3.7", True),
    ("one_speed_product_iff", "PRL", SF, "PROVED", GATE3, "3.7", True),
    ("whole_equation_forces", "PRL", SF, "PROVED", GATE3, "3.7", True),
    ("pde_conjunct_idle", "PRL", SF, "PROVED", GATE3 + "; an instance of U-3, to come", "3.7", True),
    ("ceiling_excludes_two_not_forces", "PRL", SF, "PROVED", GATE3 + "; an instance (at C/2 and 2C)",
     "3.7", False),
    # a3, held by object-granularity 3.8 (DERIVE-ISPEED, checked and fixed); its cards c5-1 and c5-2, frozen
    ("internal_readInside", "WC", ISP, "FROZEN", ISPN % "c5-1", "3.7", True),
    ("one_direction_least", "WC", ISP, "FROZEN", ISPN % "c5-2", "3.7", True),
    ("one_direction_attained", "WC", ISP, "FROZEN", ISPN % "c5-2", "3.7", True),
    # instances, cited only as instances of the general statement named on the page (7.4)
    ("double_speed_partner", "PRL", FUND, "PROVED", FUNDN + "; INSTANCE of move_logs_agrees", "3.7", False),
    ("speed_allowed_not_forced", "PRL", FUND, "PROVED", FUNDN + "; INSTANCE of ledger_cannot_force_speed",
     "3.7", False),
    ("separate_forms_not_forced", "PRL", SF, "PROVED", GATE3 + "; INSTANCE of separate_forms_any_speed",
     "3.7", False),
    ("moving_two_speeds", "PRL", SF, "PROVED", GATE3 + "; INSTANCE of moving_family", "3.7", False),
    ("pair_tests", "PRL", SF, "PROVED", GATE3 + "; INSTANCE of tagged_pair_iff", "3.7", False),
    ("all_times_countermodels", "PRL", SF, "PROVED",
     GATE3 + "; INSTANCE of update_keeps_step with dispersion_dilate", "3.7", False),
]

# This document's own Lean statements, still to come (SPEC Part T, function cards; list (c)).
TO_COME = {
    "equation_part_forces_no_speed": "U-3",
}

POINT_TITLES = {
    "3.1": "Nothing in the comparisons says what small is",
    "3.2": "Anchors are anchors, not proofs",
    "3.3": "Three anchors",
    "3.4": "Time is just distance",
    "3.5": "Speed in the unit C",
    "3.6": "Whose units",
    "3.7": "What cannot be forced, and what would fix it",
}

E = html.escape
DECL_RE = (r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial)\s+)*"
           r"(theorem|lemma|def|abbrev|structure|inductive)\s+%s(?=[\s:({\[]|$)")


def root_path(root, rel):
    base = {"PUB": PUB, "PRL": PRL, "PAT": PAT, "WC": TR}.get(root)
    return os.path.join(base, rel.replace("/", os.sep)) if base else None


def statement_of(lines, i, kind):
    """From line i (0-based): a theorem to the ':=' that opens its proof at bracket depth 0; a definition
    or structure to the first blank line or docstring after it."""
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


def load_decls(general):
    cards = {}
    same_checked = set()
    for name, root, rel, word, note, point, card in DECLS:
        if name in cards:
            raise SystemExit("listed twice: " + name)
        d = {"name": name, "root": root, "file": rel, "word": word, "note": note, "point": point, "card": card}
        path = root_path(root, rel)
        if not os.path.isfile(path):
            raise SystemExit("no file for %s: %s" % (name, path))
        with open(path, encoding="utf-8") as fh:
            lines = fh.read().replace("\r", "").split("\n")
        pat = re.compile(DECL_RE % re.escape(name))
        hits = [k for k, ln in enumerate(lines) if pat.match(ln)]
        if len(hits) != 1:
            raise SystemExit("not one declaration of %s in %s: %d" % (name, rel, len(hits)))
        k = hits[0]
        kind = pat.match(lines[k]).group(1)
        d["line"] = k + 1
        d["kind"] = kind
        d["statement"] = statement_of(lines, k, kind)
        if "msg_" in d["statement"]:
            raise SystemExit("a message number in the statement of " + name)
        if root == "PUB":
            d["url"] = PUB_URL + rel + "#L%d" % (k + 1)
            if name in general:
                g = general[name]
                if g["file"] != rel or g["line"] != k + 1:
                    raise SystemExit("general_links.json and the public clone differ for %s: %s:%s, %s:%s"
                                     % (name, g["file"], g["line"], rel, k + 1))
        elif root == "PRL":
            d["url"] = PRL_URL + rel + "#L%d" % (k + 1)
            if rel not in same_checked:
                with open(os.path.join(PAT, rel.replace("/", os.sep)), encoding="utf-8") as fh:
                    if fh.read().replace("\r", "").split("\n") != lines:
                        if rel not in KNOWN_DIFF:
                            raise SystemExit("the public copy and the patterns root differ for " + rel)
                        print("NOTE the public copy and the patterns root differ for %s: %s"
                              % (rel, KNOWN_DIFF[rel]))
                same_checked.add(rel)
        elif root == "WC":
            d["url"] = "../../" + rel
        cards[name] = d
    return cards


def pill(word):
    return '<span class="pill %s">%s</span>' % (PILL[word], word)


def link(d):
    n = E(d["name"])
    if d["root"] in ("PUB", "PRL"):
        return '<a class="ll" href="%s"><code>%s</code></a>' % (E(d["url"]), n)
    if d["root"] == "WC":
        return '<a class="wc" href="%s"><code>%s</code></a>' % (E(d["url"]), n)
    return '<code class="np">%s</code>' % n


def where(d):
    if d["root"] in ("PUB", "PRL"):
        repo = "lean-proofs" if d["root"] == "PUB" else "particle-reconstruction-lean-proofs"
        return '<a class="ll" href="%s"><code>%s</code>, line %d</a> (%s)' % (E(d["url"]), E(d["file"]),
                                                                            d["line"], repo)
    if d["root"] == "WC":
        return '<a class="wc" href="%s"><code>%s</code></a>, line %d (index repository, frozen statement)' % (
            E(d["url"]), E(d["file"]), d["line"])
    return '<code>%s</code>, line %d (patterns root, local only, not public)' % (E(d["file"]), d["line"])


def read_part(name):
    path = os.path.join(PARTS, name)
    if not os.path.isfile(path):
        raise SystemExit("no part %s" % path)
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def ids_of(path):
    with open(path, encoding="utf-8") as fh:
        return set(re.findall(r'\sid="([^"]+)"', fh.read()))


def dump(cards):
    path = os.path.join(ART, "renders", "statements_dump.txt")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        for d in cards.values():
            fh.write("== %s  [%s %s:%d] %s\n%s\n\n" % (d["name"], d["root"], d["file"], d["line"], d["word"],
                                                        d["statement"]))
    print("wrote", path, len(cards))


def main():
    with open(os.path.join(GR, "project", "general_links.json"), encoding="utf-8") as fh:
        general = json.load(fh)
    cards = load_decls(general)
    if "--dump" in sys.argv:
        dump(cards)
        return
    d6_ids = ids_of(D6_LOCAL)
    other_ids = {k: ids_of(v[1]) for k, v in OTHER_DOCS.items()}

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
        return '<a href="#c-%s">its statement</a>' % E(n.replace(".", "-"))

    def rep_t(m):
        n = m.group(1).strip()
        if n not in TO_COME:
            raise SystemExit("{{T:%s}}: not a card of this document" % n)
        tc_used[n] += 1
        return '<a class="tcl" href="#card-%s"><code>%s</code></a> %s' % (TO_COME[n], E(n), pill("TO COME"))

    def rep_d6(m):
        anchor, label = m.group(1).strip(), m.group(2).strip()
        if anchor and anchor not in d6_ids:
            raise SystemExit("{{D6:%s|...}}: Document 6 has no id %s" % (anchor, anchor))
        href = D6_URL + ("#" + anchor if anchor else "")
        return '<a class="d6" href="%s">%s</a>' % (E(href), label)

    def rep_other(m):
        key, anchor, label = m.group(1), m.group(2).strip(), m.group(3).strip()
        if anchor and anchor not in other_ids[key]:
            raise SystemExit("{{%s:%s|...}}: the page has no id %s" % (key, anchor, anchor))
        href = OTHER_DOCS[key][0] + ("#" + anchor if anchor else "")
        return '<a class="d6" href="%s">%s</a>' % (E(href), label)

    def rep_d5(m):
        return '<a class="d6" href="%s">%s</a>' % (E(D5_URL), m.group(1).strip())

    def rep_r(m):
        rel, label = m.group(1).strip(), m.group(2).strip()
        file_part, _, anchor = rel.partition("#")
        path = os.path.normpath(os.path.join(ART, file_part.replace("/", os.sep)))
        if not os.path.isfile(path):
            raise SystemExit("{{R:%s|...}}: no such file in the index repository" % rel)
        if anchor and path.endswith(".html") and anchor not in ids_of(path):
            raise SystemExit("{{R:%s|...}}: the page has no id %s" % (rel, anchor))
        return '<a class="wc" href="%s">%s</a>' % (E(rel), label)

    text = re.sub(r"\{\{(LS|L):([^}|]+)\}\}", rep_l, text)
    text = re.sub(r"\{\{S:([^}|]+)\}\}", rep_s, text)
    text = re.sub(r"\{\{C:([^}|]+)\}\}", rep_c, text)
    text = re.sub(r"\{\{T:([^}|]+)\}\}", rep_t, text)
    text = re.sub(r"\{\{D6:([^}|]*)\|([^}]+)\}\}", rep_d6, text)
    text = re.sub(r"\{\{(D10|D11):([^}|]*)\|([^}]+)\}\}", rep_other, text)
    text = re.sub(r"\{\{D5:([^}|]+)\}\}", rep_d5, text)
    text = re.sub(r"\{\{R:([^}|]+)\|([^}]+)\}\}", rep_r, text)
    left = re.findall(r"\{\{[^}]*\}\}|\{\{|<!--FIG[^>]*-->", text)
    if left:
        raise SystemExit("unfilled: " + ", ".join(sorted(set(left))))

    # Appendix C: the statements, by point
    blocks = []
    for point in sorted(POINT_TITLES):
        ds = [d for d in cards.values() if d["point"] == point and d["card"]]
        if not ds:
            continue
        blocks.append('<h3 id="cg-%s">%s</h3>' % (point.replace(".", ""),
                                                   E("Point %s · %s" % (point, POINT_TITLES[point]))))
        for d in ds:
            kindw = "definition" if d["kind"] in ("def", "abbrev", "structure", "inductive") else "theorem"
            note = (" · " + E(d["note"])) if d["note"] else ""
            blocks.append('<div class="card" id="c-%s"><h4><code>%s</code></h4>'
                          '<p class="gl">%s · %s%s · %s</p><pre class="src">%s</pre></div>'
                          % (E(d["name"].replace(".", "-")), E(d["name"]), kindw, pill(d["word"]), note,
                             where(d), E(d["statement"])))
    appx = "\n".join(blocks)

    # Section 5's table: every cited declaration, then this document's statements to come
    rows = []
    for d in cards.values():
        note = E(d["note"]) if d["note"] else ""
        rows.append('<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>'
                    % (E(d["point"]), link(d), where(d), pill(d["word"]), note))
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
    never = [n for n in cards if not used[n]]
    print("wrote", OUT)
    print("bytes", len(text.encode("utf-8")), "declarations", len(cards), dict(words))
    print("to come cited:", dict(tc_used))
    if never:
        print("NOTE declared but never cited in the text:", ", ".join(never))


if __name__ == "__main__":
    main()
