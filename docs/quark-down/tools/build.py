# build.py: assemble the working page quark-down.html ("The down quark") from ..\parts\.
# Adapted from TR\docs\quark-attributes\tools\build.py (itself from force-gravity-overlap's and GR-Dec 3\doc3's)
# by BUILD-quark-down, 6 December 2026; the sources are not changed. What it does:
#   1. reads every cited Lean declaration from its own file: the local clone of the public repository
#      particle-reconstruction-lean-proofs (release v1.2.0, its HEAD), or the patterns root LEAN\patterns
#      (local only, not public); finds its line; copies its statement (from the keyword to the ":=" that opens the
#      proof, or a definition whole) character for character; for a public declaration it also checks that the
#      patterns root holds the same statement (drift is reported);
#   2. writes Appendix C (the statements, each only HTML-escaped; docstrings are not printed) and Section 5's table;
#   3. puts in the figures (<!--FIG name--> from parts\fig_name.html);
#   4. fills the placeholders of the hand-written parts:
#        {{L:key}}   a cited declaration: a public one links to its line at v1.2.0; one of the patterns root is
#                    printed as code with a dashed frame (not public);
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
ART = os.path.dirname(HERE)                      # TR\docs\quark-down
TR = os.path.dirname(os.path.dirname(ART))       # TR
GR = os.path.dirname(TR)                         # GR-Dec 3
PARTS = os.path.join(ART, "parts")
OUT = os.path.join(ART, "quark-down.html")
PUB = r"SITES\particle-reconstruction-lean-proofs"
PUB_URL = "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/v1.2.0/"
PAT = r"LEAN\patterns"
D6_URL = ("https://chrisbergstrombeamish.github.io/general-relativity/Relativity/Textbook-Solution-Does-Not-"
          "Conserve-Energy/Document_6_The_Conservation_Laws_Give_the_Field_Equations.html")
D6_LOCAL = os.path.join(GR, "Document_6_The_Conservation_Laws_Give_the_Field_Equations.html")

ORDER = ["p00_head.html", "p01_top.html", "p02_against.html", "p03_s1.html", "p04_s2.html", "p05_s3.html",
         "p06_s4.html", "p07_s5.html", "p08_s6.html", "p09_s7.html", "p10_appx.html", "p11_tail.html"]

PILL = {"DEFINITION": "df", "PROVED, PUBLIC": "fixed", "PROVED, NOT PUBLIC": "np", "TO COME": "tc"}

D = "quarks/Quarks/Down/"
DE, DW, DX, DA = D + "Electric.lean", D + "Wholes.lean", D + "Export.lean", D + "Anti.lean"
DC, DFL, DS, DI = D + "Colour.lean", D + "Flavour.lean", D + "Spin.lean", D + "Inertia.lean"
DG, DCC, DK = D + "GravCoupling.lean", D + "ChargeCoupling.lean", D + "Constants.lean"
DTE, DTX, DTW, DTA = D + "Targets/Electric.lean", D + "Targets/Export.lean", D + "Targets/Wholes.lean", D + "Targets/Anti.lean"
U = "quarks/Quarks/Up/"
UPE, UPS, UPC, UPF, UPI = U + "Electric.lean", U + "Spin.lean", U + "Colour.lean", U + "Flavour.lean", U + "Inertia.lean"
UPA, UPK, UPG, UPCC = U + "Anti.lean", U + "Constants.lean", U + "GravCoupling.lean", U + "ChargeCoupling.lean"
PRE, TYP = "quarks/Quarks/Core/Premises.lean", "quarks/Quarks/Core/Types.lean"
SPE = "Patterns/Analysis/Spectra.lean"
ADM = "collapse/collapse-from-observation/CollapseFromObservation/Admission.lean"
TWT = "collapse/collapse-from-observation/CollapseFromObservation/TripsWholeTurn.lean"
CON = "collapse/collapse-from-observation/CollapseFromObservation/ConservationAxiom.lean"
ALG, ROS = "Patterns/Finite/Algebra.lean", "Patterns/Finite/Roster.lean"
CP = "particle-patterns/ParticlePatterns/Composition.lean"
CF = "particle-patterns/ParticlePatterns/Confinement.lean"
PP, NP, DF = "PROVED, PUBLIC", "PROVED, NOT PUBLIC", "DEFINITION"

# key -> (Lean name, root, file, status, note, point, statement in Appendix C?, class in the SPEC's gate table)
#   root PUB: the public repository (v1.2.0); PAT: the patterns root (local only).
#   class: G general, held here; G' the up's proposition (or another holder's) proved again here: becomes a call (c1);
#   S specific; I instance (worked example); P a verdict (worked example); C constraint check; call: held elsewhere,
#   called; def: a definition; dfn: a definitional identity.
DECLS = [
    # 3.1 the observed whole and its prepared spectra
    ("neutronModes", "neutronModes", "PAT", DX, DF, "the neutron's thirds preparation (DN-P18)", "3.1", True, "def"),
    ("halfModes", "halfModes", "PAT", DX, DF, "the halves preparation, the same whole charge", "3.1", True, "def"),
    ("lineModes", "lineModes", "PAT", DX, DF, "the one-line preparation, the same whole charge", "3.1", True, "def"),
    ("synthesize", "synthesize", "PAT", DX, DF, "the whole wave as a finite sine series", "3.1", True, "def"),
    ("projectAt", "projectAt", "PAT", DX, DF, "the four sine integrals at mode k", "3.1", True, "def"),
    ("preparedWave", "preparedWave", "PAT", DX, DF, "", "3.1", True, "def"),
    # 3.2 the reading at mode two
    ("sine_coeff", "sine_coeff", "PUB", UPE, PP, "the up's; every finite set of positive modes", "3.2", True, "call"),
    ("signed_cosine_readout", "signed_cosine_readout", "PUB", SPE, PP, "the up's 3.2, every finite superposition", "3.2", True, "call"),
    ("modal_persistence_closed", "modal_persistence_closed", "PUB", UPE, PP, "the up's frozen proposition", "3.2", True, "call"),
    ("persistence", "persistence", "PAT", DE, NP, "the up's frozen proposition proved again (c1: a call)", "3.2", True, "G'"),
    ("project_component", "project_component", "PAT", DX, NP, "sine_coeff at the occupied modes {1, 2, 3}, every mode data", "3.2", True, "I"),
    ("circle", "circle", "PAT", DE, NP, "every n > 0, J, φ, t", "3.2", True, "G"),
    ("circle_reading", "circle_reading", "PAT", DX, NP, "circle in the four-entry encoding", "3.2", True, "G"),
    ("decoder_reading", "decoder_reading", "PAT", DX, NP, "every mode: the registered decoder is the reading", "3.2", True, "G"),
    ("neutron_discriminator", "neutron_discriminator", "PAT", DX, NP, "three chosen spectra at mode two", "3.2", True, "I"),
    ("same_whole_charge", "same_whole_charge", "PAT", DX, NP, "three chosen spectra, the same whole charge", "3.2", True, "I"),
    ("share_projection", "share_projection", "PAT", DX, NP, "at the neutron's prepared wave", "3.2", True, "I"),
    ("share_reading", "share_reading", "PAT", DX, NP, "at the neutron's prepared wave", "3.2", True, "I"),
    ("down", "down", "PAT", DX, NP, "DN-V1, the verdict (a worked example)", "3.2", True, "P"),
    ("down_share_goal", "down_share_goal", "PAT", DTX, DF, "DN-V1's frozen statement", "3.2", True, "def"),
    ("modeJ", "modeJ", "PUB", TYP, DF, "the registered electric decoder J = μ(X₁V₂ − X₂V₁)", "3.2", True, "def"),
    ("modeE", "modeE", "PUB", TYP, DF, "the modal energy", "3.2", True, "def"),
    ("circX", "circX", "PUB", TYP, DF, "a circular component of mode n carrying J", "3.2", True, "def"),
    # 3.3 the value of the share: two routes; least energy
    ("H_ADD", "H_ADD", "PUB", PRE, DF, "UNTRACED (DN-P17)", "3.3", True, "def"),
    ("DN_exhaust", "DN_exhaust", "PUB", PRE, DF, "UNTRACED (the same premise as DELTA-EXHAUST)", "3.3", True, "def"),
    ("two_and_one", "two_and_one", "PAT", DW, NP, "route A, every p, n, u, d", "3.3", True, "G"),
    ("dn.nucleon_inverse", "nucleon_inverse", "PAT", DW, NP, "two_and_one at the nucleons' charges", "3.3", True, "I"),
    ("family_law", "family_law", "PAT", DE, NP, "route B at every position: every N, k, u, d with u = d + 1", "3.3", True, "G"),
    ("charge_at_position", "charge_at_position", "PAT", CP, NP, "route B's holder for the series (quark-attributes)", "3.3", True, "call"),
    ("delta_share_identity", "delta_share_identity", "PUB", ALG, PP, "", "3.3", True, "call"),
    ("family_inverse_goal", "family_inverse_goal", "PAT", DTE, DF, "DN-4's frozen statement; c2's output", "3.3", True, "def"),
    ("delta_inverse", "delta_inverse", "PAT", DE, NP, "DN-4: fixed to four members; general form owed (c2)", "3.3", True, "S"),
    ("real_delta_inverse", "real_delta_inverse", "PAT", CP, NP, "the same instance, on file beside DN-4", "3.3", True, "S"),
    ("four_positions", "four_positions", "PAT", DE, NP, "the four Δ rows against (2/3, −1/3)", "3.3", True, "I"),
    ("family_realized", "family_realized", "PAT", DE, NP, "both premises hold jointly on the four Δ rows", "3.3", True, "I"),
    ("third_is_family_share", "third_is_family_share", "PAT", DX, NP, "DN-V1's magnitude is the Δ inverse's lower share", "3.3", True, "I"),
    ("incomplete_family", "incomplete_family", "PAT", DE, NP, "four consecutive readings inside longer families", "3.3", True, "S"),
    ("five_member_upper", "five_member_upper", "PAT", DE, NP, "a witness of DN-COVER (c2's counterexample owed)", "3.3", True, "S"),
    ("five_member_lower", "five_member_lower", "PAT", DE, NP, "a witness of DN-COVER (c2's counterexample owed)", "3.3", True, "S"),
    ("five_member_keeps_rows", "five_member_keeps_rows", "PAT", DE, NP, "both witnesses keep the four Δ readings", "3.3", True, "S"),
    ("extensions_against_nucleon", "extensions_against_nucleon", "PAT", DW, NP, "the proton's reading excludes both witnesses", "3.3", True, "S"),
    ("least_energy_whole_closed", "least_energy_whole_closed", "PUB", UPE, PP, "the up's least-energy statement", "3.3", True, "call"),
    ("modal_bound", "modal_bound", "PAT", DE, NP, "the up's bound proved again (c1)", "3.3", True, "G'"),
    ("sector_bound", "sector_bound", "PAT", DE, NP, "the up's bound proved again (c1)", "3.3", True, "G'"),
    ("finite_energy_bound", "finite_energy_bound", "PAT", DE, NP, "the up's bound proved again (c1)", "3.3", True, "G'"),
    ("all_down_energy", "all_down_energy", "PAT", DE, NP, "the all-down whole: three thirds against one circle", "3.3", True, "I"),
    # 3.4 the whole turn
    ("WholeTurn", "WholeTurn", "PUB", ADM, DF, "the whole-turn test of the standing-wave axiom", "3.4", True, "def"),
    ("wholeTurn_iff", "wholeTurn_iff", "PUB", ADM, PP, "every s ≠ 0", "3.4", True, "call"),
    ("wave_exists_iff_wholeTurn", "wave_exists_iff_wholeTurn", "PUB", TWT, PP, "the up's 3.4", "3.4", True, "call"),
    ("returnMultiplier", "returnMultiplier", "PUB", TYP, DF, "e^{2πiJ/s}", "3.4", True, "def"),
    ("turn_form", "turn_form", "PAT", DE, NP, "every j", "3.4", True, "G"),
    ("integral_turn", "integral_turn", "PAT", DE, NP, "wholeTurn_iff's content at s = 1, on returnMultiplier", "3.4", True, "G'"),
    ("net_turn", "net_turn", "PAT", DE, NP, "every U, D ∈ ℤ; to call net_count_integrality", "3.4", True, "G"),
    ("net_count_integrality", "net_count_integrality", "PAT", CP, NP, "the series' one holder (quark-attributes c2)", "3.4", True, "call"),
    ("unit_ratio_turns", "unit_ratio_turns", "PAT", CF, NP, "CONFINE-1; every m", "3.4", True, "call"),
    ("signed_turns", "signed_turns", "PAT", DE, NP, "integral_turn at 2/3, −1/3 and 1/3", "3.4", True, "I"),
    ("conjugate_multiplier", "conjugate_multiplier", "PAT", DE, NP, "j = 1/3 of a statement true for every j (c1 widens)", "3.4", True, "I"),
    # 3.5 colour, flavour, spin
    ("col.reflection_closed", "reflection_closed", "PUB", UPC, PP, "the up's colour reflection", "3.5", True, "call"),
    ("reflection", "reflection", "PAT", DC, NP, "the up's colour proposition proved again (c1)", "3.5", True, "G'"),
    ("reflected_index", "reflected_index", "PAT", DC, NP, "every band", "3.5", True, "G"),
    ("reflected_band", "reflected_band", "PAT", DC, NP, "every band", "3.5", True, "G"),
    ("marked_line", "marked_line", "PAT", DC, NP, "the down's marked line, m = 3/2", "3.5", True, "I"),
    ("pure_mode_closed", "pure_mode_closed", "PUB", UPF, PP, "the up's flavour proposition", "3.5", True, "call"),
    ("pure_energy", "pure_energy", "PAT", DFL, NP, "the up's flavour proposition proved again (c1)", "3.5", True, "G'"),
    ("neutron_fractions", "neutron_fractions", "PAT", DFL, NP, "every d, u, unit > 0", "3.5", True, "G"),
    ("turn_closed", "turn_closed", "PUB", UPS, PP, "the up's spin proposition", "3.5", True, "call"),
    ("whole_turn", "whole_turn", "PAT", DS, NP, "the up's spin proposition proved again (c1)", "3.5", True, "G'"),
    ("coherent_thirds", "coherent_thirds", "PUB", UPS, PP, "the up's (QS-06)", "3.5", True, "call"),
    ("dn.coherent_thirds", "coherent_thirds", "PAT", DS, NP, "the up's lemma proved again", "3.5", True, "G'"),
    ("whole_wave_no_separate_up_spin", "whole_wave_no_separate_up_spin", "PUB", UPS, PP, "the up's (QS-06)", "3.5", True, "call"),
    ("degree_three", "degree_three", "PAT", DS, NP, "degree three of the spin sector", "3.5", True, "I"),
    # 3.6 inertia and gravitational coupling
    ("standing_wave_closed", "standing_wave_closed", "PUB", UPI, PP, "the up's inertia proposition", "3.6", True, "call"),
    ("energy_range", "energy_range", "PAT", DI, NP, "the up's inertia proposition proved again (c1)", "3.6", True, "G'"),
    ("allocation", "allocation", "PAT", DI, NP, "every left, right, shift", "3.6", True, "G"),
    ("tidal_reading_closed", "tidal_reading_closed", "PAT", UPG, NP, "the up's tidal proposition", "3.6", True, "call"),
    ("tide", "tide", "PAT", DG, NP, "the up's tidal proposition proved again (c1)", "3.6", True, "G'"),
    # 3.7 charge coupling
    ("signs", "signs", "PAT", UPCC, NP, "the up's receiver proposition", "3.7", True, "call"),
    ("receiver_signs", "receiver_signs", "PAT", DCC, NP, "the up's receiver proposition proved again (c1)", "3.7", True, "G'"),
    ("unit_step", "unit_step", "PAT", DCC, NP, "every K, η, J, e (DN-7)", "3.7", True, "G"),
    ("three_wholes", "three_wholes", "PAT", DCC, NP, "K = √3/8 at the whole charges 1, 0, −1", "3.7", True, "I"),
    # 3.8 the tests on the observed wholes
    ("family_controls_goal", "family_controls_goal", "PAT", DTW, DF, "DN-T3's frozen statement", "3.8", True, "def"),
    ("whole_charges", "whole_charges", "PAT", DW, NP, "DN-T3 on the Δ-inverse shares", "3.8", True, "C"),
    ("whole_charges_nucleon", "whole_charges_nucleon", "PAT", DW, NP, "DN-T3 on the nucleon route", "3.8", True, "C"),
    ("controls_from_spacing", "controls_from_spacing", "PAT", DW, NP, "every u, d with u = d + 1", "3.8", True, "G"),
    ("classified", "classified", "PAT", DW, NP, "the residual on the 41 classified rows (the up's check again)", "3.8", True, "C"),
    ("classified_residual", "classified_residual", "PUB", ROS, PP, "the library's; the one holder of the residual's check", "3.8", True, "call"),
    ("all_down_channel", "all_down_channel", "PAT", DW, NP, "the Δ⁻ → nπ⁻ endpoint rows", "3.8", True, "C"),
    ("exclusive_slot", "exclusive_slot", "PAT", DW, NP, "every finite set of branches", "3.8", True, "G"),
    ("carried_balance", "carried_balance", "PAT", DW, NP, "every finite set of branches and pieces", "3.8", True, "G"),
    ("one_slot", "one_slot", "PAT", UPA, NP, "the up's (NOLOSS)", "3.8", True, "call"),
    ("collapse_keeps_of_conservation", "collapse_keeps_of_conservation", "PAT", CON, NP, "the conservation axiom's form for a collapse", "3.8", True, "call"),
    ("common_history", "common_history", "PAT", DW, NP, "a definitional identity", "3.8", True, "dfn"),
    ("regroup", "regroup", "PAT", DW, NP, "a definitional identity", "3.8", True, "dfn"),
    # 3.9 the constants
    ("edition_one", "edition_one", "PAT", DK, NP, "a call of the up's baseline", "3.9", True, "G'"),
    ("identified", "identified", "PAT", DK, NP, "a call of the up's baseline", "3.9", True, "G'"),
    ("freedom", "freedom", "PAT", DK, NP, "a call of the up's baseline", "3.9", True, "G'"),
    ("necessary_row", "necessary_row", "PAT", DK, NP, "a call of the up's omission", "3.9", True, "G'"),
    ("baseline", "baseline", "PAT", UPK, NP, "the up's (its one holder: lib-anchors c1)", "3.9", True, "call"),
    ("full_rank", "full_rank", "PAT", UPK, NP, "the up's (its one holder: lib-anchors c1)", "3.9", True, "call"),
    # 3.10 the antidown
    ("reflect", "reflect", "PUB", TYP, DF, "the documents' reversal S4 on one quadrature", "3.10", True, "def"),
    ("mirror", "mirror", "PAT", DA, DF, "the reversal at angle θ", "3.10", True, "def"),
    ("reverse", "reverse", "PAT", DA, DF, "the reversal on all seven columns", "3.10", True, "def"),
    ("el.reflection_closed", "reflection_closed", "PUB", UPE, PP, "the up's electric reversal (θ = 0)", "3.10", True, "call"),
    ("signed_pair", "signed_pair", "PAT", DA, NP, "every θ, μ, ω, x, v", "3.10", True, "G"),
    ("reflected_decoder", "reflected_decoder", "PAT", DX, NP, "signed_pair's first part at θ = 0", "3.10", True, "G'"),
    ("mirror_twice", "mirror_twice", "PAT", DA, NP, "every θ", "3.10", True, "G"),
    ("column_twice", "column_twice", "PAT", DA, NP, "every θ, colour flag, column", "3.10", True, "G"),
    ("both_columns", "both_columns", "PAT", DA, NP, "DN-REV, every θ and colour flag", "3.10", True, "G"),
    ("commutes", "commutes", "PAT", DA, NP, "every θ, a, b", "3.10", True, "G"),
    ("paired_circles", "paired_circles", "PAT", DA, NP, "DN-8, every ω and equal radii", "3.10", True, "G"),
    ("real_clock", "real_clock", "PAT", DA, NP, "reading (2), complex data", "3.10", True, "G"),
    ("joint_clock", "joint_clock", "PAT", DA, NP, "reading (3), complex data", "3.10", True, "G"),
    ("hermitian_clock", "hermitian_clock", "PAT", DA, NP, "reading (4), complex data", "3.10", True, "G"),
    ("continuations", "continuations", "PAT", DA, NP, "the content of real_clock and joint_clock on the bilinear forms", "3.10", True, "G'"),
    ("hermitian", "hermitian", "PAT", DA, NP, "hermitian_clock's energy part", "3.10", True, "G'"),
    ("extra_direction", "extra_direction", "PAT", DA, NP, "reading (5), every Q, y", "3.10", True, "G"),
    ("imaginary_twice", "imaginary_twice", "PAT", DA, NP, "x ↦ ix twice", "3.10", True, "G"),
    ("inverse_return", "inverse_return", "PAT", DA, NP, "DN-REV-INV", "3.10", True, "G"),
    ("electric_pair_reading_goal", "electric_pair_reading_goal", "PAT", DTA, DF, "the per-reading slot (κ, η)", "3.10", True, "def"),
    ("reading_S4", "reading_S4", "PAT", DA, NP, "(κ, η) = (−1, 1), every θ", "3.10", True, "G"),
    ("reading_real_clock", "reading_real_clock", "PAT", DA, NP, "(κ, η) = (−1, −1)", "3.10", True, "G"),
    ("reading_joint_clock", "reading_joint_clock", "PAT", DA, NP, "(κ, η) = (i, 1)", "3.10", True, "G"),
    ("reading_hermitian", "reading_hermitian", "PAT", DA, NP, "(κ, η) = (−1, 1)", "3.10", True, "G"),
    ("conjugate_projection", "conjugate_projection", "PAT", DX, NP, "at the conjugate of the neutron's prepared wave", "3.10", True, "I"),
    ("conjugate_share", "conjugate_share", "PAT", DX, NP, "at the share's data", "3.10", True, "I"),
    ("antidown_share_goal", "antidown_share_goal", "PAT", DTX, DF, "DN-V2's frozen statement", "3.10", True, "def"),
    ("antidown_share_reading_goal", "antidown_share_reading_goal", "PAT", DTX, DF, "DN-V2's per-reading statement", "3.10", True, "def"),
    ("antidown_reading_S4", "antidown_reading_S4", "PAT", DX, NP, "reading_S4 at the share's data", "3.10", True, "I"),
    ("antidown_reading_real_clock", "antidown_reading_real_clock", "PAT", DX, NP, "the real clock at the share's data", "3.10", True, "I"),
    ("antidown_reading_joint", "antidown_reading_joint", "PAT", DX, NP, "the joint clock at the share's data", "3.10", True, "I"),
    ("antidown", "antidown", "PAT", DX, NP, "DN-V2, the verdict under S4 (a worked example)", "3.10", True, "P"),
]
DECL_ROWS = {d[0]: d for d in DECLS}

# This document's cards, still to come (SPEC list (c)): id -> (short name, Lean name or "")
TO_COME = {
    "c1": ("GENERAL-MOVE", ""), "c2": ("COMPLETE-FAMILY INVERSE", ""), "c3": ("KERNEL", ""),
    "c4": ("ANCHORS", ""), "c5": ("RELABEL", ""), "c6": ("THE INSTANCE", ""),
    "c7": ("THE DOWN'S ROW", "Quarks.All.Table"), "c8": ("THIRDS", ""),
}

POINT_TITLES = {
    "3.1": "The observed wholes and the neutron's three prepared spectra",
    "3.2": "The reading at mode two",
    "3.3": "The value of the share: two routes, and the least energy",
    "3.4": "The whole turn",
    "3.5": "Colour, flavour and spin",
    "3.6": "Inertia and gravitational coupling",
    "3.7": "Charge coupling: one whole unit",
    "3.8": "The tests on every observed whole that holds a down",
    "3.9": "The constants",
    "3.10": "The antidown, reading by reading",
}
GATE_WORD = {"G": "GENERAL, held here", "G'": "GENERAL, proved again here (becomes a call)", "S": "SPECIFIC",
             "I": "INSTANCE (worked example)", "P": "VERDICT (worked example)", "C": "CONSTRAINT CHECK",
             "call": "called (held elsewhere)", "def": "definition", "dfn": "definitional identity"}

E = html.escape
DECL_RE = (r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial)\s+)*"
           r"(theorem|lemma|def|abbrev|structure)\s+%s(?=[\s:({\[])")


def root_path(root, rel):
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
                elif ln.startswith(":=", j) and depth == 0 and not re.match(r"\s*let\s", ln):
                    cut = j        # a ":=" of a "let" binding inside the statement is not the proof's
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
    for key, name, root, rel, word, note, point, card, cls in DECLS:
        if key in cards:
            raise SystemExit("listed twice: " + key)
        path = root_path(root, rel)
        if not os.path.isfile(path):
            raise SystemExit("no file for %s: %s" % (key, path))
        line, kind, st = find_decl(path, name)
        if "msg_" in st:
            raise SystemExit("a message number in the statement of " + key)
        d = {"key": key, "name": name, "root": root, "file": rel, "word": word, "note": note, "point": point,
             "card": card, "cls": cls, "line": line, "kind": kind, "statement": st}
        if root == "PUB":
            d["url"] = PUB_URL + rel + "#L%d" % line
            local = os.path.join(PAT, rel.replace("/", os.sep))
            if os.path.isfile(local):
                _l2, _k2, st2 = find_decl(local, name)
                if st2 != st:
                    drift.append(key)
        cards[key] = d
    return cards, drift


def pill(word):
    return '<span class="pill %s">%s</span>' % (PILL[word], word)


def cid(d):
    return "c-" + d["key"].replace(".", "-")


def link(d):
    n = E(d["name"])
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
        return '<a href="#%s">its statement</a>' % cid(cards[n])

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
    for point in ["3.1", "3.2", "3.3", "3.4", "3.5", "3.6", "3.7", "3.8", "3.9", "3.10"]:
        ds = [d for d in cards.values() if d["point"] == point and d["card"]]
        if not ds:
            continue
        blocks.append('<h3 id="cg-%s">%s</h3>' % (point.replace(".", "-"), E("Point %s · %s" % (point, POINT_TITLES[point]))))
        for d in ds:
            kindw = "definition" if d["kind"] in ("def", "abbrev", "structure") else "theorem"
            note = (" · " + E(d["note"])) if d["note"] else ""
            blocks.append('<div class="card" id="%s"><h4><code>%s</code></h4>'
                          '<p class="gl">%s · %s · class: %s%s · %s</p><pre class="src"><code>%s</code></pre></div>'
                          % (cid(d), E(d["name"]), kindw, pill(d["word"]), E(GATE_WORD[d["cls"]]), note,
                             where(d), E(d["statement"])))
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
    nthm = sum(1 for d in cards.values() if d["kind"] not in ("def", "abbrev", "structure"))
    text = text.replace("<!--NDECLS-->", str(len(cards))).replace("<!--NTHMS-->", str(nthm))
    left = re.findall(r"<!--(?:APPXC|S5TABLE|S5TOCOME|N[A-Z]+)-->", text)
    if left:
        raise SystemExit("unfilled: " + ", ".join(sorted(set(left))))
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    never = [n for n in cards if not used[n]]
    print("wrote", OUT)
    print("bytes", len(text.encode("utf-8")), "declarations", len(cards), "theorems", nthm, dict(words))
    print("classes", dict(classes))
    print("cards to come cited:", dict(tc_used))
    print("public statements that differ in the patterns root:", drift or "none")
    if never:
        print("NOTE declared but never cited in the text:", ", ".join(never))


if __name__ == "__main__":
    main()
