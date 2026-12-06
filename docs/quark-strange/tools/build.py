# build.py: assemble the working page quark-strange.html ("The strange quark") from ..\parts\.
# Adapted from TR\docs\quark-attributes\tools\build.py (itself from force-gravity-overlap's and GR-Dec 3\doc3's)
# by BUILD-quark-strange, 6 December 2026; no source is changed. What it does:
#   1. reads every cited Lean declaration from its own file: the local clone of the public repository
#      particle-reconstruction-lean-proofs (release v1.2.0, its HEAD), or the patterns root
#      LEAN\patterns (local only, not public); finds its line; copies its statement (from the
#      keyword to the ":=" that opens the proof, or a definition whole) character for character; for a public
#      declaration it also checks that the patterns root holds the same statement (drift is reported);
#   2. writes Appendix C (the statements, each only HTML-escaped) and Section 5's table of the proofs with their
#      status, their class in the SPEC's gate table and this page's own audit verdict;
#   3. puts in the figures (<!--FIG name--> from parts\fig_name.html);
#   4. fills the placeholders of the hand-written parts:
#        {{L:key}}    a cited declaration: a public one links to its line in the public repository at v1.2.0;
#                     one of the patterns root is printed as code with a dashed frame (not public);
#        {{LS:key}}   the same, followed by its status word;   {{S:key}} the status word alone;
#        {{C:key}}    a link to its statement in Appendix C;
#        {{T:cN}}     a card of this document still to come (its card in Section 4);
#        {{F:path|line|text}}  a link to a line of a public file (a namespace or a declaration there);
#        {{R:path|text}}  a link to a file of the index repository, relative to this page (must exist);
#        {{D6:anchor|text}}  a link to Document 6 (public page), the anchor checked on the local copy;
#   5. joins the parts into the one HTML file.
# A name that cannot be resolved stops the build, and so does a placeholder left unfilled.
# Run: python -I -B -X utf8 build.py
import html
import os
import re
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)                      # TR\docs\quark-strange
TR = os.path.dirname(os.path.dirname(ART))       # TR
GR = os.path.dirname(TR)                         # GR-Dec 3
PARTS = os.path.join(ART, "parts")
OUT = os.path.join(ART, "quark-strange.html")
PUB = r"SITES\particle-reconstruction-lean-proofs"
PUB_URL = "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/v1.2.0/"
PAT = r"LEAN\patterns"
D6_URL = ("https://chrisbergstrombeamish.github.io/general-relativity/Relativity/Textbook-Solution-Does-Not-"
          "Conserve-Energy/Document_6_The_Conservation_Laws_Give_the_Field_Equations.html")
D6_LOCAL = os.path.join(GR, "Document_6_The_Conservation_Laws_Give_the_Field_Equations.html")

ORDER = ["p00_head.html", "p01_top.html", "p02_against.html", "p03_s1.html", "p04_s2.html", "p05_s3.html",
         "p06_s4.html", "p07_s5.html", "p08_s6.html", "p09_s7.html", "p10_appx.html", "p11_tail.html"]

PILL = {"DEFINITION": "df", "PROVED, PUBLIC": "fixed", "PROVED, NOT PUBLIC": "np", "TO COME": "tc"}

Q = "quarks/Quarks/"
SE, SCO, SK, SS, SI, SG = (Q + "Strange/Electric.lean", Q + "Strange/Colour.lean", Q + "Strange/Constants.lean",
                           Q + "Strange/Spin.lean", Q + "Strange/Inertia.lean", Q + "Strange/GravCoupling.lean")
SF, SCC, SA, SW, SX = (Q + "Strange/Flavour.lean", Q + "Strange/ChargeCoupling.lean", Q + "Strange/Anti.lean",
                       Q + "Strange/Wholes.lean", Q + "Strange/Export.lean")
T = Q + "Strange/Targets/"
TYP = Q + "Core/Types.lean"
UE, UF, UC, US, UI = (Q + "Up/Electric.lean", Q + "Up/Flavour.lean", Q + "Up/Colour.lean", Q + "Up/Spin.lean",
                      Q + "Up/Inertia.lean")
UCC, UG, UK = Q + "Up/ChargeCoupling.lean", Q + "Up/GravCoupling.lean", Q + "Up/Constants.lean"
DE, DA, DW = Q + "Down/Electric.lean", Q + "Down/Anti.lean", Q + "Down/Wholes.lean"
PAF, PAS, ROS = "Patterns/Analysis/Flavour.lean", "Patterns/Analysis/Spectra.lean", "Patterns/Finite/Roster.lean"
CFO = "collapse/collapse-from-observation/CollapseFromObservation/"
CF = "particle-patterns/ParticlePatterns/Confinement.lean"
PP, NP, DF = "PROVED, PUBLIC", "PROVED, NOT PUBLIC", "DEFINITION"

# (key, Lean name in its file, shown name, root, file, status, note, point, card in Appendix C?, SPEC class,
#  audit verdict of this page)
#   root PUB: the public repository (v1.2.0); PAT: the patterns root (local only).
#   SPEC class (the SPEC's gate table): G general held in a case file; I instance (worked example); C check on
#   observed wholes; S specific (the mode pair (1, 2)); P verdict; "goal" a frozen target; "def" a definition;
#   "call" a statement held elsewhere that this page calls.
#   audit (this page, by reading): ON CHAIN, STEP, DUPLICATE, SPECIFIC, UNUSED; "" for what this page does not hold.
D = []


def add(key, name, shown, root, rel, word, note, point, card, cls, audit=""):
    D.append((key, name, shown, root, rel, word, note, point, card, cls, audit))


# ---------- 3.1 the whole first; the transform
add("sine_coeff", "sine_coeff", "Up.Electric.Lemma.sine_coeff", "PUB", UE, PP,
    "every L > 0, every finite set of positive modes, every coefficient: the projection recovers each mode", "3.1", True, "call")
add("S.whole", "whole", "Strange.Electric.whole", "PAT", SE, DF, "the two-mode whole on the electric interval", "3.1", True, "def")
add("S.modes", "modes", "Strange.Electric.modes", "PAT", SE, DF, "charged: σ/3 and 2σ/3; neutral: σ/3 and −σ/3", "3.1", True, "def")
add("S.projection", "projection", "Strange.Electric.projection", "PAT", SE, DF, "the k-th sine coefficient", "3.1", True, "def")
add("recover", "recover", "Wholes.Lemma.recover", "PAT", SW, NP, "instance of sine_coeff", "3.1", True, "I",
    "SPECIFIC (instance of sine_coeff)")
# ---------- 3.2 the electric share
add("signed_cosine_readout", "signed_cosine_readout", "Patterns.Analysis.Spectra.signed_cosine_readout", "PUB", PAS, PP,
    "the up's 3.2: the readout reads every mode's circulation exactly", "3.2", True, "call")
add("modal_additivity_closed", "modal_additivity_closed", "Up.Electric.modal_additivity_closed", "PUB", UE, PP,
    "the up's 3.2: modes add without cross terms", "3.2", True, "call")
add("modal_persistence_closed", "modal_persistence_closed", "Up.Electric.modal_persistence_closed", "PUB", UE, PP,
    "the up's 3.2: each mode's circulation and energy persist", "3.2", True, "call")
add("T.modal_persistence_goal", "modal_persistence_goal", "Targets.Electric.modal_persistence_goal", "PAT",
    T + "Electric.lean", DF, "frozen target of STR-Q; the up's goal word for word", "3.2", True, "goal")
add("persistence", "persistence", "Electric.Closed.persistence", "PAT", SE, NP, "STR-Q: the up's goal proved again",
    "3.2", True, "G", "DUPLICATE (Up.Electric.modal_persistence_closed)")
add("circle", "circle", "Down.Electric.Lemma.circle", "PAT", DE, NP, "a circular mode n reads J and energy n|J|",
    "3.2", True, "call")
add("circle_readings", "circle_readings", "Wholes.Lemma.circle_readings", "PAT", SW, NP,
    "the down's circle at zero phase", "3.2", True, "G", "DUPLICATE (Down.Electric.Lemma.circle)")
add("S.charge", "charge", "Strange.Electric.charge", "PAT", SE, DF, "modeJ 1 on a mode's Cauchy data", "3.2", True, "def")
add("S.energy", "energy", "Strange.Electric.energy", "PAT", SE, DF, "modeE 1 n on a mode's Cauchy data", "3.2", True, "def")
add("first_mode", "first_mode", "Wholes.Lemma.first_mode", "PAT", SW, NP, "every σ, t, both wholes", "3.2", True, "I",
    "SPECIFIC (instance of sine_coeff with circle)")
add("whole_accounts", "whole_accounts", "Wholes.Lemma.whole_accounts", "PAT", SW, NP, "", "3.2", True, "I",
    "SPECIFIC (instance of the up's additivity with circle)")
add("share", "share", "Export.Lemma.share", "PAT", SX, NP, "σ = −1", "3.2", True, "I", "SPECIFIC")
add("conjugate_columns", "conjugate_columns", "Export.Lemma.conjugate_columns", "PAT", SX, NP, "", "3.2", True, "I", "SPECIFIC")
add("T.strange_share_goal", "strange_share_goal", "Targets.Export.strange_share_goal", "PAT", T + "Export.lean", DF,
    "frozen target of STR-V1", "3.2", True, "goal")
add("strange", "strange", "Export.Closed.strange", "PAT", SX, NP, "STR-V1, the verdict (a worked example)", "3.2", True,
    "P", "SPECIFIC (the verdict; instance of build_particle, to come)")
# ---------- 3.3 the thirds
add("least_energy_whole_closed", "least_energy_whole_closed", "Up.Electric.least_energy_whole_closed", "PUB", UE, PP,
    "the up's 3.3: the least energy at every share list", "3.3", True, "call")
add("modal_bound", "modal_bound", "Down.Electric.Lemma.modal_bound", "PAT", DE, NP, "E_n ≥ ω_n |J_n| on every mode",
    "3.3", True, "call")
add("S.tuple", "tuple", "Wholes.tuple", "PAT", SW, DF, "AS-P11's tuple (2I₃, B, S, C, B′)", "3.3", True, "def")
add("S.asCharge", "asCharge", "Wholes.asCharge", "PAT", SW, DF, "", "3.3", True, "def")
add("S.asMinimum", "asMinimum", "Wholes.asMinimum", "PAT", SW, DF, "", "3.3", True, "def")
add("as_minimum", "as_minimum", "Wholes.Lemma.as_minimum", "PAT", SW, NP, "five modes at μ = 1", "3.3", True, "I",
    "SPECIFIC (five modes at μ = 1; general form: the up's least_energy_whole_closed with modal_bound)")
add("eccentric_family", "eccentric_family", "Constants.Lemma.eccentric_family", "PAT", SK, NP, "", "3.3", True, "I",
    "SPECIFIC (one mode; general form: the floor on K_Q, central insight 12)")
# ---------- 3.4 a lone share
add("wave_exists_iff_wholeTurn", "wave_exists_iff_wholeTurn", "wave_exists_iff_wholeTurn", "PUB",
    CFO + "TripsWholeTurn.lean", PP, "the standing-wave axiom's whole-turn test (its whole-turn clause AXIOM)", "3.4", True, "call")
add("wholeTurn_iff", "wholeTurn_iff", "wholeTurn_iff", "PUB", CFO + "Admission.lean", PP,
    "e^(2πiQ/s) = 1 exactly when Q is a whole multiple of s", "3.4", True, "call")
add("signed_turns", "signed_turns", "Down.Electric.Lemma.signed_turns", "PAT", DE, NP, "the down's signed returns",
    "3.4", True, "call")
add("separated_electric", "separated_electric", "separated_electric", "PAT", CF, NP, "CONFINE-1; the up's 3.4", "3.4", True, "call")
add("unit_ratio_turns", "unit_ratio_turns", "unit_ratio_turns", "PAT", CF, NP, "CONFINE-1; the closing in threes ⟺ 3 ∤ m",
    "3.4", True, "call")
add("separated_turns", "separated_turns", "Wholes.Lemma.separated_turns", "PAT", SW, NP, "", "3.4", True, "I",
    "DUPLICATE (two conjuncts of Down.Electric.Lemma.signed_turns)")
# ---------- 3.5 the flavour sign; colour and spin
add("phase_witness_constant", "phase_witness_constant", "phase_witness_constant", "PUB", PAF, PP,
    "modes 1 and 2 (SPECIFIC: the general form is c6, space-flavour's f2)", "3.5", True, "call")
add("reflection_sign", "reflection_sign", "reflection_sign", "PUB", PAF, PP, "every L > 0, every n, every ξ", "3.5", True, "call")
add("reflection_reverses_witness", "reflection_reverses_witness", "reflection_reverses_witness", "PUB", PAF, PP,
    "every z₁, z₂", "3.5", True, "call")
add("S.phase", "phase", "Flavour.phase", "PAT", SF, DF, "", "3.5", True, "def")
add("S.second", "second", "Flavour.second", "PAT", SF, DF, "", "3.5", True, "def")
add("S.relative", "relative", "Flavour.relative", "PAT", SF, DF, "the reading Ξ_F of equation (1)", "3.5", True, "def")
add("S.phaseReading", "phaseReading", "Flavour.phaseReading", "PAT", SF, DF, "", "3.5", True, "def")
add("T.reflected_quadratures_goal", "reflected_quadratures_goal", "Targets.Flavour.reflected_quadratures_goal", "PAT",
    T + "Flavour.lean", DF, "frozen target of STR-XI", "3.5", True, "goal")
add("phase_reading", "phase_reading", "Flavour.Lemma.phase_reading", "PAT", SF, NP, "", "3.5", True, "S",
    "SPECIFIC (mode pair (1, 2); general form c6)")
add("xi_reflection", "reflection", "Flavour.Lemma.reflection", "PAT", SF, NP, "STR-XI", "3.5", True, "S",
    "SPECIFIC (mode pair (1, 2); general form c6)")
add("endpoint", "endpoint", "Flavour.Lemma.endpoint", "PAT", SF, NP, "", "3.5", True, "I", "SPECIFIC")
add("phase_norm", "phase_norm", "Flavour.Lemma.phase_norm", "PAT", SF, NP, "", "3.5", True, "G",
    "STEP (inside phase_reading, endpoint, continued_trial)")
add("registered_quadratures", "registered_quadratures", "Flavour.Lemma.registered_quadratures", "PAT", SF, NP, "",
    "3.5", True, "G", "UNUSED")
add("harmonic", "harmonic", "Flavour.Lemma.harmonic", "PAT", SF, NP, "", "3.5", True, "G", "UNUSED")
add("single_mode", "single_mode", "Flavour.Lemma.single_mode", "PAT", SF, NP, "every S, t, shift", "3.5", True, "G", "ON CHAIN")
add("S.Preparation", "Preparation", "Wholes.Preparation", "PAT", SW, DF, "", "3.5", True, "def")
add("S.q", "q", "Wholes.q", "PAT", SW, DF, "", "3.5", True, "def")
add("S.flavourReading", "flavourReading", "Wholes.flavourReading", "PAT", SW, DF, "", "3.5", True, "def")
add("S.electricMirror", "electricMirror", "Wholes.electricMirror", "PAT", SW, DF, "", "3.5", True, "def")
add("S.flavourMirror", "flavourMirror", "Wholes.flavourMirror", "PAT", SW, DF, "", "3.5", True, "def")
add("T.separate_sign_controls_goal", "separate_sign_controls_goal", "Targets.Wholes.separate_sign_controls_goal", "PAT",
    T + "Wholes.lean", DF, "frozen target of STR-CONTROLS", "3.5", True, "goal")
add("separate_controls", "separate_controls", "Wholes.Lemma.separate_controls", "PAT", SW, NP, "STR-CONTROLS; every preparation",
    "3.5", True, "G", "ON CHAIN")
add("S.trial", "trial", "Wholes.trial", "PAT", SW, DF, "", "3.5", True, "def")
add("four_preparations", "four_preparations", "Wholes.Lemma.four_preparations", "PAT", SW, NP, "", "3.5", True, "I", "SPECIFIC")
add("port_transfer", "port_transfer", "Up.Flavour.Lemma.port_transfer", "PUB", UF, PP, "the up's port transfer", "3.5", True, "call")
add("laboratory_ports", "laboratory_ports", "Wholes.Lemma.laboratory_ports", "PAT", SW, NP, "", "3.5", True, "I",
    "SPECIFIC (instance of port_transfer)")
add("pure_mode_closed", "pure_mode_closed", "Up.Flavour.pure_mode_closed", "PUB", UF, PP, "", "3.5", True, "call")
add("T.pure_mode_goal", "pure_mode_goal", "Targets.Flavour.pure_mode_goal", "PAT", T + "Flavour.lean", DF,
    "frozen target of STR-FL", "3.5", True, "goal")
add("pure_energy", "pure_energy", "Flavour.Closed.pure_energy", "PAT", SF, NP, "STR-FL", "3.5", True, "G",
    "DUPLICATE (Up.Flavour.pure_mode_closed)")
add("up_colour_reflection_closed", "reflection_closed", "Up.Colour.reflection_closed", "PUB", UC, PP, "", "3.5", True, "call")
add("T.reflection_goal", "reflection_goal", "Targets.Colour.reflection_goal", "PAT", T + "Colour.lean", DF,
    "frozen target of STR-CO", "3.5", True, "goal")
add("colour_reflection", "reflection", "Colour.Closed.reflection", "PAT", SCO, NP, "STR-CO", "3.5", True, "G",
    "DUPLICATE (Up.Colour.reflection_closed)")
add("reflected_index", "reflected_index", "Colour.Lemma.reflected_index", "PAT", SCO, NP, "", "3.5", True, "G",
    "STEP (inside Colour.Closed.reflection)")
add("reflected_band", "reflected_band", "Colour.Lemma.reflected_band", "PAT", SCO, NP, "", "3.5", True, "G",
    "STEP (inside Colour.Closed.reflection)")
add("occupied_neutral", "occupied_neutral", "Colour.Lemma.occupied_neutral", "PAT", SCO, NP, "", "3.5", True, "I", "SPECIFIC")
add("turn_closed", "turn_closed", "Up.Spin.turn_closed", "PUB", US, PP, "", "3.5", True, "call")
add("whole_wave_no_separate_up_spin", "whole_wave_no_separate_up_spin", "Up.Spin.whole_wave_no_separate_up_spin", "PUB",
    US, PP, "QS-06", "3.5", True, "call")
add("coherent_thirds", "coherent_thirds", "Up.Spin.coherent_thirds", "PUB", US, PP, "QS-06", "3.5", True, "call")
add("T.turn_goal", "turn_goal", "Targets.Spin.turn_goal", "PAT", T + "Spin.lean", DF, "frozen target of STR-SP", "3.5", True, "goal")
add("spin_turn", "turn", "Spin.Closed.turn", "PAT", SS, NP, "STR-SP", "3.5", True, "G", "DUPLICATE (Up.Spin.turn_closed)")
add("prepared", "prepared", "Spin.Lemma.prepared", "PAT", SS, NP, "", "3.5", True, "I", "SPECIFIC")
add("prepared_rotation", "prepared_rotation", "Spin.Lemma.prepared_rotation", "PAT", SS, NP,
    "a preparation, not the share's spin", "3.5", True, "I", "SPECIFIC")
# ---------- 3.6 inertia and gravitational coupling
add("standing_wave_closed", "standing_wave_closed", "Up.Inertia.standing_wave_closed", "PUB", UI, PP, "", "3.6", True, "call")
add("one_sum_closed", "one_sum_closed", "Up.Inertia.one_sum_closed", "PUB", UI, PP,
    "every number of stores: a redistribution that keeps the total keeps the reading", "3.6", True, "call")
add("T.standing_wave_goal", "standing_wave_goal", "Targets.Inertia.standing_wave_goal", "PAT", T + "Inertia.lean", DF,
    "frozen target of STR-IN", "3.6", True, "goal")
add("energy_range", "energy_range", "Inertia.Closed.energy_range", "PAT", SI, NP, "STR-IN", "3.6", True, "G",
    "DUPLICATE (Up.Inertia.standing_wave_closed)")
add("redistribution", "redistribution", "Inertia.Lemma.redistribution", "PAT", SI, NP, "", "3.6", True, "G",
    "DUPLICATE (Up.Inertia.one_sum_closed at two stores)")
add("prepared_energy", "prepared_energy", "Inertia.Lemma.prepared_energy", "PAT", SI, NP, "", "3.6", True, "I", "SPECIFIC")
add("tidal_reading_closed", "tidal_reading_closed", "Up.GravCoupling.tidal_reading_closed", "PAT", UG, NP, "", "3.6", True, "call")
add("T.tidal_reading_goal", "tidal_reading_goal", "Targets.GravCoupling.tidal_reading_goal", "PAT", T + "GravCoupling.lean",
    DF, "frozen target of STR-GC", "3.6", True, "goal")
add("tide", "tide", "GravCoupling.Closed.tide", "PAT", SG, NP, "STR-GC", "3.6", True, "G",
    "DUPLICATE (Up.GravCoupling.tidal_reading_closed)")
add("susceptibility", "susceptibility", "GravCoupling.Lemma.susceptibility", "PAT", SG, NP, "", "3.6", True, "I", "SPECIFIC")
# ---------- 3.7 charge coupling; the neutral tags
add("canonical_mode_rate", "canonical_mode_rate", "Up.ChargeCoupling.Lemma.canonical_mode_rate", "PAT", UCC, NP,
    "the rate form; constant_mode integrates it", "3.7", True, "call")
add("zero_reversal_rate", "zero_reversal_rate", "zero_reversal_rate", "PUB", PAF, PP, "the free case", "3.7", True, "call")
add("up_signs", "signs", "Up.ChargeCoupling.Closed.signs", "PAT", UCC, NP, "", "3.7", True, "call")
add("T.signs_goal", "signs_goal", "Targets.ChargeCoupling.signs_goal", "PAT", T + "ChargeCoupling.lean", DF,
    "frozen target of STR-EC", "3.7", True, "goal")
add("receiver_signs", "receiver_signs", "ChargeCoupling.Closed.receiver_signs", "PAT", SCC, NP, "STR-EC", "3.7", True, "G",
    "DUPLICATE (Up.ChargeCoupling.Closed.signs)")
add("circulation", "circulation", "Core.Types.Electric.Port.circulation", "PUB", TYP, DF, "", "3.7", True, "def")
add("constant_mode", "constant_mode", "ChargeCoupling.Lemma.constant_mode", "PAT", SCC, NP,
    "every a, b, Ω : ℝ → ℝ (Ω = 0: free motion)", "3.7", True, "G", "ON CHAIN")
add("no_conversion", "no_conversion", "ChargeCoupling.Lemma.no_conversion", "PAT", SCC, NP, "", "3.7", True, "G", "ON CHAIN")
add("opposite_tag_unreachable", "opposite_tag_unreachable", "ChargeCoupling.Lemma.opposite_tag_unreachable", "PAT", SCC, NP,
    "a positive tag only", "3.7", True, "G", "DUPLICATE (narrower: constant_mode with no_conversion carries every nonzero tag)")
add("neutral_path", "neutral_path", "Wholes.Lemma.neutral_path", "PAT", SW, NP, "every θ, r, n, ε with ε² = 1", "3.7", True,
    "G", "ON CHAIN")
add("prepared_response", "prepared_response", "ChargeCoupling.Lemma.prepared_response", "PAT", SCC, NP, "", "3.7", True, "I",
    "SPECIFIC")
# ---------- 3.8 the tests and the carried totals
add("classified_residual", "classified_residual", "classified_residual", "PUB", ROS, PP,
    "the library's one holder of the residual's check", "3.8", True, "call")
add("roster_balance", "roster_balance", "Wholes.Lemma.roster_balance", "PAT", SW, NP, "every whole of the roster (41)",
    "3.8", True, "C", "SPECIFIC (a constraint check)")
add("neutral_alternatives", "neutral_alternatives", "Wholes.Lemma.neutral_alternatives", "PAT", SW, NP, "", "3.8", True, "C",
    "SPECIFIC (a constraint check)")
add("T.lambda_daughter_goal", "lambda_daughter_goal", "Targets.Wholes.lambda_daughter_goal", "PAT", T + "Wholes.lean", DF,
    "frozen target of STR-LAMBDA", "3.8", True, "goal")
add("daughter_charges", "daughter_charges", "Wholes.Closed.daughter_charges", "PAT", SW, NP, "STR-LAMBDA", "3.8", True, "C",
    "SPECIFIC (a constraint check)")
add("daughter_counts", "daughter_counts", "Wholes.Lemma.daughter_counts", "PAT", SW, NP, "", "3.8", True, "C",
    "SPECIFIC (a constraint check)")
add("classified_attachment_test", "classified_attachment_test", "Wholes.Lemma.classified_attachment_test", "PAT", SW, NP, "",
    "3.8", True, "C", "SPECIFIC (a constraint check)")
add("production_tags", "production_tags", "Wholes.Lemma.production_tags", "PAT", SW, NP, "", "3.8", True, "C",
    "SPECIFIC (a constraint check)")
add("neutral_tag_ambiguity", "neutral_tag_ambiguity", "Wholes.Lemma.neutral_tag_ambiguity", "PAT", SW, NP,
    "every readout of the total charge", "3.8", True, "C", "SPECIFIC (a constraint check)")
add("carried_balance", "carried_balance", "Down.Wholes.Lemma.carried_balance", "PAT", DW, NP, "C9", "3.8", True, "call")
add("attached_branch", "attached_branch", "Wholes.Lemma.attached_branch", "PAT", SW, NP, "C9 for the strange", "3.8", True,
    "G", "DUPLICATE (Down.Wholes.Lemma.carried_balance)")
add("common_history", "common_history", "Down.Wholes.Lemma.common_history", "PAT", DW, NP, "registry 2.3", "3.8", True, "call")
add("supported_history", "supported_history", "Wholes.Lemma.supported_history", "PAT", SW, NP, "", "3.8", True, "G",
    "DUPLICATE (Down.Wholes.Lemma.common_history)")
add("joint_control", "joint_control", "Down.Wholes.Lemma.joint_control", "PAT", DW, NP, "", "3.8", True, "call")
add("signed_option_control", "signed_option_control", "Down.Wholes.Lemma.signed_option_control", "PAT", DW, NP, "",
    "3.8", True, "call")
add("granular_controls", "granular_controls", "Wholes.Lemma.granular_controls", "PAT", SW, NP, "its set clause is general",
    "3.8", True, "I", "SPECIFIC (its set clause is general: split; the rest repeat joint_control, signed_option_control)")
add("collapse_keeps_of_conservation", "collapse_keeps_of_conservation", "collapse_keeps_of_conservation", "PAT",
    CFO + "ConservationAxiom.lean", NP, "registry 2.1 with A3", "3.8", True, "call")
# ---------- 3.9 the constants
add("baseline", "baseline", "Up.Constants.Closed.baseline", "PAT", UK, NP, "", "3.9", True, "call")
add("omission", "omission", "Up.Constants.Lemma.omission", "PAT", UK, NP, "", "3.9", True, "call")
add("up_edition_one", "edition_one", "Up.Constants.Nonempty.edition_one", "PAT", UK, NP, "", "3.9", True, "call")
add("T.nonempty_goal", "nonempty_goal", "Targets.Constants.nonempty_goal", "PAT", T + "Constants.lean", DF,
    "frozen target of STR-NONEMPTY", "3.9", True, "goal")
add("T.fixed_by_goal", "fixed_by_goal", "Targets.Constants.fixed_by_goal", "PAT", T + "Constants.lean", DF,
    "frozen target of STR-FIXED", "3.9", True, "goal")
add("T.unfixed_goal", "unfixed_goal", "Targets.Constants.unfixed_goal", "PAT", T + "Constants.lean", DF,
    "frozen target of STR-FREE", "3.9", True, "goal")
add("T.needed_goal", "needed_goal", "Targets.Constants.needed_goal", "PAT", T + "Constants.lean", DF,
    "frozen target of STR-NEEDED", "3.9", True, "goal")
add("edition_one", "edition_one", "Constants.Nonempty.edition_one", "PAT", SK, NP, "STR-NONEMPTY", "3.9", True, "G",
    "DUPLICATE (Up.Constants.Nonempty.edition_one)")
add("identified", "identified", "Constants.Lemma.identified", "PAT", SK, NP, "STR-FIXED", "3.9", True, "G",
    "DUPLICATE (Up.Constants.Closed.baseline)")
add("freedom", "freedom", "Constants.Lemma.freedom", "PAT", SK, NP, "STR-FREE", "3.9", True, "G",
    "DUPLICATE (Up.Constants.Closed.baseline)")
add("necessary_row", "necessary_row", "Constants.Lemma.necessary_row", "PAT", SK, NP, "STR-NEEDED", "3.9", True, "G",
    "DUPLICATE (Up.Constants.Lemma.omission)")
# ---------- 3.10 the antistrange
add("S.Column", "Column", "Anti.Column", "PAT", SA, DF, "one quadrature on each of the seven spaces", "3.10", True, "def")
add("S.modeSign", "modeSign", "Anti.modeSign", "PAT", SA, DF, "", "3.10", True, "def")
add("S.reverse", "reverse", "Anti.reverse", "PAT", SA, DF, "flavour reflected (true) or kept (false)", "3.10", True, "def")
add("T.quadrature_return_goal", "quadrature_return_goal", "Targets.Anti.quadrature_return_goal", "PAT", T + "Anti.lean", DF,
    "frozen target of STR-REV", "3.10", True, "goal")
add("column_twice", "column_twice", "Anti.Lemma.column_twice", "PAT", SA, NP, "", "3.10", True, "G",
    "STEP (inside both_columns)")
add("both_columns", "both_columns", "Anti.Lemma.both_columns", "PAT", SA, NP, "STR-REV; both choices, every column", "3.10",
    True, "G", "ON CHAIN")
add("competing_actions", "competing_actions", "Anti.Lemma.competing_actions", "PAT", SA, NP, "", "3.10", True, "G",
    "SPECIFIC (modes 1 and 2; general form: modeSign n = (−1)^(n+1), from reflection_sign)")
add("interval_modes", "interval_modes", "Anti.Lemma.interval_modes", "PAT", SA, NP, "", "3.10", True, "G",
    "DUPLICATE (reflection_sign at n = 1, 2 and L = π)")
add("D.signed_pair", "signed_pair", "Down.Anti.Lemma.signed_pair", "PAT", DA, NP, "every mirror angle θ", "3.10", True, "call")
add("D.reading_S4", "reading_S4", "Down.Anti.Lemma.reading_S4", "PAT", DA, NP, "every mirror angle θ", "3.10", True, "call")
add("T.electric_pair_goal", "electric_pair_goal", "Targets.Anti.electric_pair_goal", "PAT", T + "Anti.lean", DF,
    "frozen target of STR-PAIR", "3.10", True, "goal")
add("T.electric_pair_reading_goal", "electric_pair_reading_goal", "Targets.Anti.electric_pair_reading_goal", "PAT",
    T + "Anti.lean", DF, "frozen target of STR-READ", "3.10", True, "goal")
add("signed_pair", "signed_pair", "Anti.Lemma.signed_pair", "PAT", SA, NP, "STR-PAIR", "3.10", True, "G",
    "DUPLICATE (Down.Anti.Lemma.signed_pair at mirror angle 0)")
add("reading_S4", "reading_S4", "Anti.Lemma.reading_S4", "PAT", SA, NP, "STR-READ", "3.10", True, "G",
    "DUPLICATE (Down.Anti.Lemma.reading_S4 at mirror angle 0)")
add("extra_projection", "extra_projection", "Anti.Lemma.extra_projection", "PAT", SA, NP, "", "3.10", True, "G",
    "DUPLICATE (reading_S4 on the old projection)")
add("D.real_clock", "real_clock", "Down.Anti.Closed.real_clock", "PAT", DA, NP, "", "3.10", True, "call")
add("D.joint_clock", "joint_clock", "Down.Anti.Closed.joint_clock", "PAT", DA, NP, "", "3.10", True, "call")
add("D.hermitian_clock", "hermitian_clock", "Down.Anti.Closed.hermitian_clock", "PAT", DA, NP, "", "3.10", True, "call")
add("D.inverse_return", "inverse_return", "Down.Anti.Lemma.inverse_return", "PAT", DA, NP, "", "3.10", True, "call")
add("D.reading_real_clock", "reading_real_clock", "Down.Anti.Lemma.reading_real_clock", "PAT", DA, NP, "", "3.10", True, "call")
add("D.reading_joint_clock", "reading_joint_clock", "Down.Anti.Lemma.reading_joint_clock", "PAT", DA, NP, "", "3.10", True, "call")
add("D.reading_hermitian", "reading_hermitian", "Down.Anti.Lemma.reading_hermitian", "PAT", DA, NP, "", "3.10", True, "call")
add("T.electric_pair_real_clock_goal", "electric_pair_real_clock_goal", "Targets.Anti.electric_pair_real_clock_goal", "PAT",
    T + "Anti.lean", DF, "frozen target of STR-RC", "3.10", True, "goal")
add("T.electric_pair_joint_clock_goal", "electric_pair_joint_clock_goal", "Targets.Anti.electric_pair_joint_clock_goal",
    "PAT", T + "Anti.lean", DF, "frozen target of STR-JC", "3.10", True, "goal")
add("T.electric_pair_hermitian_goal", "electric_pair_hermitian_goal", "Targets.Anti.electric_pair_hermitian_goal", "PAT",
    T + "Anti.lean", DF, "frozen target of STR-HR", "3.10", True, "goal")
add("T.quadrature_inverse_return_goal", "quadrature_inverse_return_goal", "Targets.Anti.quadrature_inverse_return_goal",
    "PAT", T + "Anti.lean", DF, "frozen target of STR-INV", "3.10", True, "goal")
add("real_clock", "real_clock", "Anti.Closed.real_clock", "PAT", SA, NP, "STR-RC", "3.10", True, "G",
    "DUPLICATE (Down.Anti.Closed.real_clock)")
add("joint_clock", "joint_clock", "Anti.Closed.joint_clock", "PAT", SA, NP, "STR-JC", "3.10", True, "G",
    "DUPLICATE (Down.Anti.Closed.joint_clock)")
add("hermitian_clock", "hermitian_clock", "Anti.Closed.hermitian_clock", "PAT", SA, NP, "STR-HR", "3.10", True, "G",
    "DUPLICATE (Down.Anti.Closed.hermitian_clock)")
add("inverse_return", "inverse_return", "Anti.Lemma.inverse_return", "PAT", SA, NP, "STR-INV", "3.10", True, "G",
    "DUPLICATE (Down.Anti.Lemma.inverse_return)")
add("reading_real_clock", "reading_real_clock", "Anti.Lemma.reading_real_clock", "PAT", SA, NP, "", "3.10", True, "G",
    "DUPLICATE (Down.Anti.Lemma.reading_real_clock)")
add("reading_joint_clock", "reading_joint_clock", "Anti.Lemma.reading_joint_clock", "PAT", SA, NP, "", "3.10", True, "G",
    "DUPLICATE (Down.Anti.Lemma.reading_joint_clock)")
add("reading_hermitian", "reading_hermitian", "Anti.Lemma.reading_hermitian", "PAT", SA, NP, "", "3.10", True, "G",
    "DUPLICATE (Down.Anti.Lemma.reading_hermitian)")
add("continued_encoding_real", "continued_encoding_real", "Flavour.Lemma.continued_encoding_real", "PAT", SF, NP,
    "every x, v, ω", "3.10", True, "G", "ON CHAIN")
add("continued_encoding_joint", "continued_encoding_joint", "Flavour.Lemma.continued_encoding_joint", "PAT", SF, NP,
    "every x, v and ω ≠ 0", "3.10", True, "G", "ON CHAIN")
add("continued_relative", "continued_relative", "Flavour.Lemma.continued_relative", "PAT", SF, NP, "every z, w", "3.10",
    True, "G", "ON CHAIN")
add("continued_trial", "continued_trial", "Flavour.Lemma.continued_trial", "PAT", SF, NP, "", "3.10", True, "I", "SPECIFIC")
add("coupled_energy_per_reading", "coupled_energy_per_reading", "ChargeCoupling.Lemma.coupled_energy_per_reading", "PAT",
    SCC, NP, "every K, J, η, z", "3.10", True, "G", "ON CHAIN")
add("T.antistrange_share_goal", "antistrange_share_goal", "Targets.Export.antistrange_share_goal", "PAT", T + "Export.lean",
    DF, "frozen target of STR-V2", "3.10", True, "goal")
add("T.antistrange_share_reading_goal", "antistrange_share_reading_goal", "Targets.Export.antistrange_share_reading_goal",
    "PAT", T + "Export.lean", DF, "frozen target of STR-V2-READ", "3.10", True, "goal")
add("antistrange", "antistrange", "Export.Closed.antistrange", "PAT", SX, NP, "STR-V2, the verdict (a worked example)",
    "3.10", True, "P", "SPECIFIC (the verdict; instance of build_particle, to come)")
add("share_S4", "share_S4", "Export.Lemma.share_S4", "PAT", SX, NP, "STR-V2-READ", "3.10", True, "I", "SPECIFIC")
add("share_real", "share_real", "Export.Lemma.share_real", "PAT", SX, NP, "", "3.10", True, "I", "SPECIFIC")
add("share_joint", "share_joint", "Export.Lemma.share_joint", "PAT", SX, NP, "", "3.10", True, "I", "SPECIFIC")
# ---------- Section 6: core definitions (public)
add("modeJ", "modeJ", "Core.Types.Electric.modeJ", "PUB", TYP, DF, "J = μ(X₁V₂ − X₂V₁)", "6", True, "def")
add("modeE", "modeE", "Core.Types.Electric.modeE", "PUB", TYP, DF, "E = μ/2 (|V|² + ω²|X|²)", "6", True, "def")
add("reflect", "reflect", "Core.Types.Electric.reflect", "PUB", TYP, DF, "(x, y) ↦ (x, −y)", "6", True, "def")
add("returnMultiplier", "returnMultiplier", "Core.Types.Electric.returnMultiplier", "PUB", TYP, DF, "e^(2πiJ/s)", "6", True, "def")

DECL_ROWS = {d[0]: d for d in D}
HELD = [d for d in D if d[10]]

# This document's cards, still to come (SPEC list (c)): id -> (short name, Lean name or "")
TO_COME = {
    "c1": ("GENERAL-MOVE", ""), "c2": ("RELABEL", ""), "c3": ("KERNEL", ""), "c4": ("PART-I CLOCKS", ""),
    "c5": ("ANCHORS", ""), "c6": ("WIDEN-XI", ""), "c7": ("NEUTRAL TAG (K-MAP)", ""), "c8": ("THE INSTANCE", ""),
    "c9": ("QS-18", ""), "c10": ("THIRDS", ""), "c11": ("FLAVOUR READING", ""),
}

POINT_TITLES = {
    "3.1": "The whole first; the transform recovers each mode",
    "3.2": "The electric share: the first mode of a charged or a neutral whole",
    "3.3": "The thirds: the strange's value and two spectra",
    "3.4": "A lone share and its whole-turn test",
    "3.5": "The flavour sign; colour and spin",
    "3.6": "Inertia and the gravitational coupling",
    "3.7": "Charge coupling; the neutral tags",
    "3.8": "The tests on observed wholes; the totals carried",
    "3.9": "The constants",
    "3.10": "The antistrange, reading by reading",
    "6": "Definitions used throughout",
}
POINT_ORDER = ["3.1", "3.2", "3.3", "3.4", "3.5", "3.6", "3.7", "3.8", "3.9", "3.10", "6"]
GATE_WORD = {"G": "G (general, held in a case file)", "I": "I (instance)", "C": "C (check on observed wholes)",
             "S": "S (specific: the mode pair (1, 2))", "P": "P (verdict; worked example)", "goal": "frozen target",
             "def": "definition", "call": "called (held elsewhere)"}

E = html.escape
DECL_RE = (r"^\s*(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial)\s+)*"
           r"(theorem|lemma|def|abbrev|structure)\s+%s(?=[\s:({\[]|$)")


def root_path(root, rel):
    base = PUB if root == "PUB" else PAT
    return os.path.join(base, rel.replace("/", os.sep))


def statement_of(lines, i, kind):
    """From line i (0-based): a theorem to the ':=' that opens its proof at bracket depth 0; a definition or a
    structure to the first blank line or docstring after it."""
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
        if k > 0 and (not ln.strip() or ln.lstrip().startswith("/--") or ln.lstrip().startswith("/-!")
                      or re.match(r"\s*(?:theorem|lemma|def|abbrev|structure|namespace|end|noncomputable def)\b", ln)):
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
    for key, name, shown, root, rel, word, note, point, card, cls, audit in D:
        if key in cards:
            raise SystemExit("listed twice: " + key)
        path = root_path(root, rel)
        if not os.path.isfile(path):
            raise SystemExit("no file for %s: %s" % (key, path))
        line, kind, st = find_decl(path, name)
        if "msg_" in st:
            raise SystemExit("a message number in the statement of " + key)
        d = {"key": key, "name": name, "shown": shown, "root": root, "file": rel, "word": word, "note": note,
             "point": point, "card": card, "cls": cls, "audit": audit, "line": line, "kind": kind, "statement": st}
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


def link(d):
    n = E(d["shown"])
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


def code_lines(statement):
    """The statement, HTML-escaped, each line in its own code element (so that a word check reads every line of
    it as Lean's own text); the lines stay as the file has them."""
    return "\n".join("<code>%s</code>" % E(ln) if ln.strip() else "" for ln in statement.split("\n"))


def anchor(key):
    return "c-" + re.sub(r"[^A-Za-z0-9_-]", "-", key)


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
            raise SystemExit("{{%s:%s}}: not a cited declaration (D)" % (kind, n))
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

    def rep_f(m):
        rel, line, label = m.group(1).strip(), int(m.group(2)), m.group(3).strip()
        path = os.path.join(PUB, rel.replace("/", os.sep))
        if not os.path.isfile(path):
            raise SystemExit("{{F:%s}}: not in the public clone" % rel)
        with open(path, encoding="utf-8") as fh:
            lines = fh.read().replace("\r", "").split("\n")
        if not re.match(r"(?:namespace|theorem|lemma|def|abbrev|structure|noncomputable def)\s", lines[line - 1]):
            raise SystemExit("{{F:%s|%d}}: no namespace or declaration on that line" % (rel, line))
        return '<a class="ll" href="%s">%s</a>' % (E(PUB_URL + rel + "#L%d" % line), label)

    def rep_r(m):
        rel, label = m.group(1).strip(), m.group(2).strip()
        path = os.path.normpath(os.path.join(ART, rel.replace("/", os.sep)))
        if not os.path.isfile(path):
            raise SystemExit("{{R:%s|...}}: no such file in the index repository" % rel)
        return '<a class="wc" href="%s">%s</a>' % (E(rel), label)

    def rep_d6(m):
        anchor_, label = m.group(1).strip(), m.group(2).strip()
        if anchor_ and anchor_ not in d6_ids:
            raise SystemExit("{{D6:%s|...}}: Document 6 has no id %s" % (anchor_, anchor_))
        return '<a class="d6" href="%s">%s</a>' % (E(D6_URL + ("#" + anchor_ if anchor_ else "")), label)

    text = re.sub(r"\{\{(LS|L):([^}|]+)\}\}", rep_l, text)
    text = re.sub(r"\{\{S:([^}|]+)\}\}", rep_s, text)
    text = re.sub(r"\{\{C:([^}|]+)\}\}", rep_c, text)
    text = re.sub(r"\{\{T:([^}|]+)\}\}", rep_t, text)
    text = re.sub(r"\{\{F:([^}|]+)\|(\d+)\|([^}]+)\}\}", rep_f, text)
    text = re.sub(r"\{\{R:([^}|]+)\|([^}]+)\}\}", rep_r, text)
    text = re.sub(r"\{\{D6:([^}|]*)\|([^}]+)\}\}", rep_d6, text)
    left = re.findall(r"\{\{[^}]*\}\}|\{\{|<!--FIG[^>]*-->", text)
    if left:
        raise SystemExit("unfilled: " + ", ".join(sorted(set(left))))

    # Appendix C: the statements, by point
    blocks = []
    for point in POINT_ORDER:
        ds = [d for d in cards.values() if d["point"] == point and d["card"]]
        if not ds:
            continue
        title = ("Point %s · %s" % (point, POINT_TITLES[point])) if point != "6" else POINT_TITLES[point]
        blocks.append('<h3 id="cg-%s">%s</h3>' % (point.replace(".", ""), E(title)))
        for d in ds:
            kindw = "definition" if d["kind"] in ("def", "abbrev", "structure") else "theorem"
            note = (" · " + E(d["note"])) if d["note"] else ""
            aud = (" · this page's audit: " + E(d["audit"])) if d["audit"] else ""
            blocks.append('<div class="card" id="%s"><h4><code>%s</code></h4>'
                          '<p class="gl">%s · %s · class: %s%s%s · %s</p><pre class="src">%s</pre></div>'
                          % (anchor(d["key"]), E(d["shown"]), kindw, pill(d["word"]), E(GATE_WORD[d["cls"]]), note,
                             aud, where(d), code_lines(d["statement"])))
    appx = "\n".join(blocks)

    rows = []
    for point in POINT_ORDER:
        for d in cards.values():
            if d["point"] != point or d["kind"] in ("def", "abbrev", "structure"):
                continue
            rows.append('<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>'
                        % (E(d["point"]), link(d), where(d), pill(d["word"]), E(GATE_WORD[d["cls"]]),
                           E(d["audit"]) if d["audit"] else "", E(d["note"]) if d["note"] else ""))
    tc_rows = []
    for n, (short, lean) in TO_COME.items():
        lab = ("<code>%s</code>" % E(lean)) if lean else E(short)
        tc_rows.append('<tr><td>%s</td><td><a class="tcl" href="#card-%s">%s</a></td><td>%s</td></tr>'
                       % (E(n), E(n), lab, pill("TO COME")))
    audit_count = Counter(d[10].split(" (")[0] for d in HELD)
    audit_rows = "".join('<tr><td>%s</td><td>%d</td></tr>' % (E(k), audit_count[k])
                         for k in ["ON CHAIN", "STEP", "DUPLICATE", "SPECIFIC", "UNUSED"])
    text = text.replace("<!--APPXC-->", appx).replace("<!--S5TABLE-->", "\n".join(rows))
    text = text.replace("<!--S5TOCOME-->", "\n".join(tc_rows)).replace("<!--AUDITCOUNT-->", audit_rows)
    text = text.replace("<!--NDECLS-->", str(len(cards))).replace("<!--NHELD-->", str(len(HELD)))
    left = re.findall(r"<!--(?:APPXC|S5TABLE|S5TOCOME|AUDITCOUNT|N[A-Z]+)-->", text)
    if left:
        raise SystemExit("unfilled: " + ", ".join(sorted(set(left))))
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    never = [n for n in cards if not used[n]]
    words = Counter(d["word"] for d in cards.values())
    classes = Counter(d["cls"] for d in cards.values())
    print("wrote", OUT)
    print("bytes", len(text.encode("utf-8")), "declarations", len(cards), dict(words))
    print("classes", dict(classes))
    print("held here (audited):", len(HELD), dict(audit_count))
    print("cards to come cited:", dict(tc_used))
    print("public statements that differ in the patterns root:", drift or "none")
    if never:
        print("NOTE declared but never cited in the text:", ", ".join(never))


if __name__ == "__main__":
    main()
