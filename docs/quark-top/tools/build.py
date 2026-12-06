# build.py: assemble the working page quark-top.html ("The top quark") from ..\parts\.
# Adapted from TR\docs\quark-bottom\tools\build.py (itself from quark-attributes, force-gravity-overlap and
# GR-Dec 3\doc3) by BUILD-quark-top, 6 December 2026; the source is not changed. What it does:
#   1. reads every cited Lean declaration from its own file: the local clone of the public repository
#      particle-reconstruction-lean-proofs (release v1.2.0, which is its HEAD), or the patterns root
#      LEAN\patterns (local only, not public); finds its line; copies its statement (from the
#      keyword to the ":=" that opens the proof, or a definition whole) character for character; for a public
#      declaration it also checks that the patterns root holds the same statement (drift is reported);
#   2. writes Appendix C (the statements, each only HTML-escaped; docstrings are not printed) and Section 5's
#      table of the proofs with their status and their class in the gate table of the SPEC;
#   3. puts in the figures (<!--FIG name--> from parts\fig_name.html);
#   4. fills the placeholders of the hand-written parts:
#        {{L:key}}    a cited declaration (key of DECLS): a public one links to its line at v1.2.0;
#                     one of the patterns root is printed as code with a dashed frame (not public);
#        {{LS:key}}   the same, followed by its status word;   {{S:key}} the status word alone;
#        {{C:key}}    a link to its statement in Appendix C;
#        {{T:cN}}     a card of this document still to come (its card in Section 4);
#        {{R:path|text}}  a link to a file of the index repository, relative to this page (must exist);
#        {{D6:anchor|text}}  a link to Document 6 (public page), the anchor checked on the local copy;
#   5. joins the parts into the one HTML file.
# Keys differ from Lean names because the top's, the up's and the down's files use the same short names.
# A name that cannot be resolved stops the build, and so does a placeholder left unfilled.
# Run: python -I -B -X utf8 build.py
import html
import os
import re
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)                      # TR\docs\quark-top
TR = os.path.dirname(os.path.dirname(ART))       # TR
GR = os.path.dirname(TR)                         # GR-Dec 3
PARTS = os.path.join(ART, "parts")
OUT = os.path.join(ART, "quark-top.html")
PUB = r"SITES\particle-reconstruction-lean-proofs"
PUB_URL = "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/v1.2.0/"
PAT = r"LEAN\patterns"
D6_URL = ("https://chrisbergstrombeamish.github.io/general-relativity/Relativity/Textbook-Solution-Does-Not-"
          "Conserve-Energy/Document_6_The_Conservation_Laws_Give_the_Field_Equations.html")
D6_LOCAL = os.path.join(GR, "Document_6_The_Conservation_Laws_Give_the_Field_Equations.html")

ORDER = ["p00_head.html", "p01_top.html", "p02_against.html", "p03_s1.html", "p04_s2.html", "p05_s3.html",
         "p06_s4.html", "p07_s5.html", "p08_s6.html", "p09_s7.html", "p10_appx.html", "p11_tail.html"]

PILL = {"DEFINITION": "df", "PROVED, PUBLIC": "fixed", "PROVED, NOT PUBLIC": "np", "TO COME": "tc"}

T = "quarks/Quarks/Top/"
TT = "quarks/Quarks/Top/Targets/"
UP = "quarks/Quarks/Up/"
DA = "quarks/Quarks/Down/Anti.lean"
CT = "quarks/Quarks/Core/Types.lean"
ADM = "collapse/collapse-from-observation/CollapseFromObservation/Admission.lean"
TWT = "collapse/collapse-from-observation/CollapseFromObservation/TripsWholeTurn.lean"
CHN = "collapse/collapse-from-observation/CollapseFromObservation/Chances.lean"
ROS = "Patterns/Finite/Roster.lean"
PP, NP, DF = "PROVED, PUBLIC", "PROVED, NOT PUBLIC", "DEFINITION"
# key -> (display name, Lean name as declared, root, file, status, note, point, card in Appendix C?, class)
#   root PUB: the public repository (v1.2.0); PAT: the patterns root (local only).
#   class (the SPEC's gate table): G general (a second proof or a call of the up's or the down's statement, or a
#   general statement held in the top's files); I instance; C constraint check; S specific; P verdict (an instance
#   of the general construction, a worked example); call: a theorem this page calls (held elsewhere).
DECLS = [
    # 3.1 the electric Form's readings (definitions)
    ("modeJ", "Core.Types.Electric.modeJ", "modeJ", "PUB", CT, DF, "the signed reading J = mu eps(X, V)", "3.1", True, "call"),
    ("modeE", "Core.Types.Electric.modeE", "modeE", "PUB", CT, DF, "the mode's energy mu/2 (|V|^2 + omega^2 |X|^2)", "3.1", True, "call"),
    ("circX", "Core.Types.Electric.circX", "circX", "PUB", CT, DF, "a circular component in mode n", "3.1", True, "call"),
    ("reflect", "Core.Types.Electric.reflect", "reflect", "PUB", CT, DF, "the value-plane reflection D_0 = (x, -y)", "3.1", True, "call"),
    # 3.2 one whole wave: readings, additivity, persistence, the transform; the share
    ("U.modal_persistence_closed", "Up.Electric.Closed.modal_persistence_closed", "modal_persistence_closed", "PUB", UP + "Electric.lean", PP, "the up's 3.2; the holder", "3.2", True, "call"),
    ("U.modal_additivity_closed", "Up.Electric.Closed.modal_additivity_closed", "modal_additivity_closed", "PUB", UP + "Electric.lean", PP, "the up's 3.2", "3.2", False, "call"),
    ("signed_cosine_readout", "Patterns.Analysis.Spectra.signed_cosine_readout", "signed_cosine_readout", "PUB", "Patterns/Analysis/Spectra.lean", PP, "the up's 3.2", "3.2", False, "call"),
    ("U.sine_coeff", "Up.Electric.Lemma.sine_coeff", "sine_coeff", "PUB", UP + "Electric.lean", PP, "every finite set of positive modes: the sine transform returns each mode's coefficient", "3.2", True, "call"),
    ("U.circle_readings", "Up.Electric.Lemma.circle_readings", "circle_readings", "PUB", UP + "Electric.lean", PP, "every mode n >= 1, every J; the share is its instance at n = 1, J = 2/3", "3.2", True, "call"),
    ("T.persistence", "Top.Electric.Closed.persistence", "persistence", "PAT", T + "Electric.lean", NP, "a second proof of the up's modal_persistence_closed (c1 makes it a call)", "3.2", True, "G"),
    ("T.circle", "Top.Electric.Lemma.circle", "circle", "PAT", T + "Electric.lean", NP, "a second proof of the up's circle_readings (c1 makes it a call)", "3.2", True, "G"),
    ("T.projected", "Top.Wholes.Lemma.projected", "projected", "PAT", T + "Wholes.lean", NP, "the up's sine_coeff on the two bands {1, 2}", "3.2", True, "I"),
    ("T.signedFirst", "Top.Electric.signedFirst", "signedFirst", "PAT", T + "Electric.lean", DF, "the band-1 reading: +2/3 or -2/3 by the sign, entered as a number", "3.2", True, "I"),
    ("T.shareX", "Top.Export.shareX", "shareX", "PAT", T + "Export.lean", DF, "the share: circX 1 (signedFirst true) 0 t", "3.2", True, "I"),
    ("TT.top_share_goal", "Top.Targets.Export.top_share_goal", "top_share_goal", "PAT", TT + "Export.lean", DF, "T-V1's statement", "3.2", True, "P"),
    ("T.top", "Top.Export.Lemma.top", "top", "PAT", T + "Export.lean", NP, "T-V1, the verdict: circle_readings at n = 1, J = 2/3; an instance of the general construction (worked example)", "3.2", True, "P"),
    # 3.3 the share inside every whole of integer charge
    ("T.second", "Top.Electric.second", "second", "PAT", T + "Electric.lean", DF, "band 2: m minus the band-1 reading", "3.3", True, "I"),
    ("T.bands", "Top.Electric.bands", "bands", "PAT", T + "Electric.lean", DF, "the two bands {1, 2}", "3.3", True, "I"),
    ("T.column", "Top.Electric.column", "column", "PAT", T + "Electric.lean", DF, "the two-band whole's components", "3.3", True, "I"),
    ("T.embedded", "Top.Electric.Lemma.embedded", "embedded", "PAT", T + "Electric.lean", NP, "every sign, every integer m: total m, energy |+-2/3| + 2|m -+ 2/3|", "3.3", True, "I"),
    # 3.4 the lone share
    ("WholeTurn", "CollapseFromObservation.WholeTurn", "WholeTurn", "PUB", ADM, DF, "the whole-turn test", "3.4", True, "call"),
    ("wholeTurn_iff", "CollapseFromObservation.wholeTurn_iff", "wholeTurn_iff", "PUB", ADM, PP, "every unit s != 0, every Q", "3.4", True, "call"),
    ("wave_exists_iff_wholeTurn", "CollapseFromObservation.Trips.wave_exists_iff_wholeTurn", "wave_exists_iff_wholeTurn", "PUB", TWT, PP, "the standing-wave axiom's test, on TRIP-PHASE", "3.4", True, "call"),
    ("U.separated_return_closed", "Up.Electric.Closed.separated_return_closed", "separated_return_closed", "PUB", UP + "Electric.lean", PP, "the up's: one trip of a separated +-2/3 multiplies the wave by exp(+-4 pi i/3), not 1", "3.4", True, "call"),
    ("U.fractional_product_excluded_closed", "Up.Electric.Closed.fractional_product_excluded_closed", "fractional_product_excluded_closed", "PUB", UP + "Electric.lean", PP, "the up's 3.4, on CU-P11", "3.4", True, "call"),
    ("unit_ratio_turns", "ParticlePatterns.Confinement.unit_ratio_turns", "unit_ratio_turns", "PAT", "particle-patterns/ParticlePatterns/Confinement.lean", NP, "every m: the closing in threes holds exactly when 3 does not divide m", "3.4", True, "call"),
    ("T.bare", "Top.Electric.Lemma.bare", "bare", "PAT", T + "Electric.lean", NP, "both signs: no integer is +-2/3", "3.4", True, "I"),
    # 3.5 colour, flavour, spin
    ("U.reflection_closed", "Up.Colour.Closed.reflection_closed", "reflection_closed", "PUB", UP + "Colour.lean", PP, "the up's colour reflection; the holder", "3.5", True, "call"),
    ("T.reflection", "Top.Colour.Closed.reflection", "reflection", "PAT", T + "Colour.lean", NP, "a second proof of the up's reflection_closed", "3.5", True, "G"),
    ("T.reflected_index", "Top.Colour.Lemma.reflected_index", "reflected_index", "PAT", T + "Colour.lean", NP, "a step inside reflection (the down's statement, proved again)", "3.5", False, "G"),
    ("T.reflected_band", "Top.Colour.Lemma.reflected_band", "reflected_band", "PAT", T + "Colour.lean", NP, "a step inside reflection (the down's statement, proved again)", "3.5", False, "G"),
    ("T.mark", "Top.Colour.mark", "mark", "PAT", T + "Colour.lean", DF, "the coordinates of the marked profile sqrt2 cos((theta -+ delta)/2)", "3.5", True, "GH"),
    ("T.marks", "Top.Colour.Lemma.marks", "marks", "PAT", T + "Colour.lean", NP, "every delta: overlap cos delta, norm 1", "3.5", True, "GH"),
    ("TT.marked_overlap_goal", "Top.Targets.Colour.marked_overlap_goal", "marked_overlap_goal", "PAT", TT + "Colour.lean", DF, "T-MARK's statement", "3.5", True, "I"),
    ("T.marked", "Top.Colour.Closed.marked", "marked", "PAT", T + "Colour.lean", NP, "T-MARK: marks at delta = pi/3 (worked example)", "3.5", True, "I"),
    ("T.continued_overlap", "Top.Colour.Lemma.continued_overlap", "continued_overlap", "PAT", T + "Colour.lean", NP, "every delta: the conjugate profile times i gives i cos delta", "3.5", True, "GH"),
    ("U.pure_mode_closed", "Up.Flavour.Closed.pure_mode_closed", "pure_mode_closed", "PUB", UP + "Flavour.lean", PP, "the up's; the holder", "3.5", True, "call"),
    ("pure_wave_energy", "Patterns.Analysis.Flavour.pure_wave_energy", "pure_wave_energy", "PUB", "Patterns/Analysis/Flavour.lean", PP, "the general flavour statement on file", "3.5", True, "call"),
    ("T.pure_mode", "Top.Flavour.Closed.pure_mode", "pure_mode", "PAT", T + "Flavour.lean", NP, "a second proof of the up's pure_mode_closed", "3.5", True, "G"),
    ("U.turn_closed", "Up.Spin.Closed.turn_closed", "turn_closed", "PUB", UP + "Spin.lean", PP, "the up's; an instance in the up's table", "3.5", True, "call"),
    ("U.whole_wave_no_separate_up_spin", "Up.Spin.Lemma.whole_wave_no_separate_up_spin", "whole_wave_no_separate_up_spin", "PUB", UP + "Spin.lean", PP, "the up's 3.5: spin belongs to the whole", "3.5", False, "call"),
    ("T.turn", "Top.Spin.Closed.turn", "turn", "PAT", T + "Spin.lean", NP, "T-SP, the doublet's turn; an instance (worked example)", "3.5", True, "I"),
    # 3.6 inertia and gravitational coupling
    ("U.standing_wave_closed", "Up.Inertia.Closed.standing_wave_closed", "standing_wave_closed", "PUB", UP + "Inertia.lean", PP, "the up's; the holder", "3.6", True, "call"),
    ("T.standing_wave", "Top.Inertia.Closed.standing_wave", "standing_wave", "PAT", T + "Inertia.lean", NP, "a second proof of the up's standing_wave_closed", "3.6", True, "G"),
    ("U.tidal_reading_closed", "Up.GravCoupling.Closed.tidal_reading_closed", "tidal_reading_closed", "PAT", UP + "GravCoupling.lean", NP, "the up's; the holder", "3.6", True, "call"),
    ("T.tidal", "Top.GravCoupling.Closed.tidal", "tidal", "PAT", T + "GravCoupling.lean", NP, "a second proof of the up's tidal_reading_closed", "3.6", True, "G"),
    # 3.7 charge coupling
    ("U.signs", "Up.ChargeCoupling.Closed.signs", "signs", "PAT", UP + "ChargeCoupling.lean", NP, "the up's; the holder", "3.7", True, "call"),
    ("T.signs", "Top.ChargeCoupling.Closed.signs", "signs", "PAT", T + "ChargeCoupling.lean", NP, "a second proof of the up's signs", "3.7", True, "G"),
    # 3.8 the tests: the classified wholes, and the collider event
    ("classified_residual", "Patterns.Finite.Roster.classified_residual", "classified_residual", "PUB", ROS, PP, "the library's one holder of the residual's check on the 41 names", "3.8", True, "call"),
    ("T.residual", "Top.Wholes.residual", "residual", "PAT", T + "Wholes.lean", DF, "D_h = 2Q - 2I3 - B - S - C - B'", "3.8", True, "C"),
    ("T.topness", "Top.Wholes.topness", "topness", "PAT", T + "Wholes.lean", DF, "BN-E01's assignment T = 0 (IMPORT), entered as a definition", "3.8", True, "C"),
    ("TT.zero_column_goal", "Top.Targets.Wholes.zero_column_goal", "zero_column_goal", "PAT", TT + "Wholes.lean", DF, "T-ZERO's statement", "3.8", True, "C"),
    ("T.zero_column", "Top.Wholes.Closed.zero_column", "zero_column", "PAT", T + "Wholes.lean", NP, "T-ZERO: decided on each of the 41 wholes", "3.8", True, "C"),
    ("T.real_coefficient", "Top.Wholes.Lemma.real_coefficient", "real_coefficient", "PAT", T + "Wholes.lean", NP, "zero_column's third part over the reals", "3.8", True, "C"),
    ("T.recoil_minimum", "Top.Wholes.Lemma.recoil_minimum", "recoil_minimum", "PAT", T + "Wholes.lean", NP, "every a, b > 0, every p, z", "3.8", True, "GH"),
    ("T.two_recoils", "Top.Wholes.Lemma.two_recoils", "two_recoils", "PAT", T + "Wholes.lean", NP, "every total and every split of it between two invisible objects", "3.8", True, "GH"),
    ("T.restFrameEnergy", "Top.Wholes.restFrameEnergy", "restFrameEnergy", "PAT", T + "Wholes.lean", DF, "(d^2 + a^2 - b^2)/(2d): the balance and RP premise 2 inside the definition (card c6)", "3.8", True, "GH"),
    ("T.leptonEnergy", "Top.Wholes.leptonEnergy", "leptonEnergy", "PAT", T + "Wholes.lean", DF, "the lepton energy at x = cos theta*: RP premise 2 inside the definition (card c6)", "3.8", True, "GH"),
    ("TT.signed_intervals_goal", "Top.Targets.Wholes.signed_intervals_goal", "signed_intervals_goal", "PAT", TT + "Wholes.lean", DF, "T-ENDS's statement", "3.8", True, "GH"),
    ("T.signed_intervals", "Top.Wholes.Lemma.signed_intervals", "signed_intervals", "PAT", T + "Wholes.lean", NP, "T-ENDS: every pair of chains with positive intermediate rest energies", "3.8", True, "GH"),
    ("T.affine_image", "Top.Wholes.Lemma.affine_image", "affine_image", "PAT", T + "Wholes.lean", NP, "a step inside interval_filled: every a, b >= 0, y", "3.8", False, "GH"),
    ("T.interval_filled", "Top.Wholes.Lemma.interval_filled", "interval_filled", "PAT", T + "Wholes.lean", NP, "every chain: every value between the endpoints occurs", "3.8", True, "GH"),
    ("T.signRows", "Top.Wholes.signRows", "signRows", "PAT", T + "Wholes.lean", DF, "one bin, the sign rows (1 - r+, r+), (r-, 1 - r-)", "3.8", True, "GH"),
    ("T.signed_inverse", "Top.Wholes.Lemma.signed_inverse", "signed_inverse", "PAT", T + "Wholes.lean", NP, "every r+, r- with 1 - r+ - r- != 0; general form for every response matrix: card c5 (ii)", "3.8", True, "GH"),
    ("T.unresolved_signs", "Top.Wholes.Lemma.unresolved_signs", "unresolved_signs", "PAT", T + "Wholes.lean", NP, "at r- = 1 - r+: every shift d of the true signs reads the same", "3.8", True, "GH"),
    ("T.unsigned_total", "Top.Wholes.Lemma.unsigned_total", "unsigned_total", "PAT", T + "Wholes.lean", NP, "every r+, r-: the two readings add to the true total", "3.8", True, "GH"),
    ("T.acceptedBin", "Top.Wholes.acceptedBin", "acceptedBin", "PAT", T + "Wholes.lean", DF, "one apparatus, one bin, the two jet assignments with shares w and 1 - w", "3.8", True, "GH"),
    ("T.pairing_inclusive", "Top.Wholes.Lemma.pairing_inclusive", "pairing_inclusive", "PAT", T + "Wholes.lean", NP, "every n, every exposure, background, production, acceptance and pairing share", "3.8", True, "GH"),
    ("chance_eq_share", "CollapseFromObservation.chance_eq_share", "chance_eq_share", "PUB", CHN, PP, "the shares of the separated options, on ChanceMerge, ChanceNonneg, ChanceCertain (UNTRACED); cited, not used for a number", "3.8", True, "call"),
    # 3.9 the constants
    ("U.edition_one", "Up.Constants.Nonempty.edition_one", "edition_one", "PAT", UP + "Constants.lean", NP, "the up's; the holder", "3.9", True, "call"),
    ("U.baseline", "Up.Constants.Closed.baseline", "baseline", "PAT", UP + "Constants.lean", NP, "the up's; the holder (its one holder of the joint register is lib-anchors c1)", "3.9", True, "call"),
    ("U.omission", "Up.Constants.Lemma.omission", "omission", "PAT", UP + "Constants.lean", NP, "the up's; the holder", "3.9", True, "call"),
    ("T.edition_one", "Top.Constants.Nonempty.edition_one", "edition_one", "PAT", T + "Constants.lean", NP, "called by term from the up's", "3.9", True, "G"),
    ("T.identified", "Top.Constants.Lemma.identified", "identified", "PAT", T + "Constants.lean", NP, "called by term from the up's baseline", "3.9", True, "G"),
    ("T.freedom", "Top.Constants.Lemma.freedom", "freedom", "PAT", T + "Constants.lean", NP, "called by term from the up's baseline", "3.9", True, "G"),
    ("T.necessary_row", "Top.Constants.Lemma.necessary_row", "necessary_row", "PAT", T + "Constants.lean", NP, "called by term from the up's omission", "3.9", True, "G"),
    ("T.fixture_energy", "Top.Export.Lemma.fixture_energy", "fixture_energy", "PAT", T + "Export.lean", NP, "III-09's illustrative numbers: 127/24, a fixture energy with no conversion to a top rest energy", "3.9", True, "I"),
    # 3.10 the anti-top
    ("D.mirror", "Down.Anti.mirror", "mirror", "PAT", DA, DF, "the reflection D_theta of the value plane, every theta", "3.10", True, "call"),
    ("D.reverse", "Down.Anti.reverse", "reverse", "PAT", DA, DF, "the reversal at every theta: electric plane reflected, colour reflected or left, receiver negated", "3.10", True, "call"),
    ("D.column_twice", "Down.Anti.Lemma.column_twice", "column_twice", "PAT", DA, NP, "every theta, both colour flags; the holder", "3.10", True, "call"),
    ("D.both_columns", "Down.Anti.Lemma.both_columns", "both_columns", "PAT", DA, NP, "every theta; the holder", "3.10", True, "call"),
    ("D.signed_pair", "Down.Anti.Lemma.signed_pair", "signed_pair", "PAT", DA, NP, "every theta; the holder", "3.10", True, "call"),
    ("D.reading_S4", "Down.Anti.Lemma.reading_S4", "reading_S4", "PAT", DA, NP, "every theta; the holder", "3.10", True, "call"),
    ("D.inverse_return", "Down.Anti.Lemma.inverse_return", "inverse_return", "PAT", DA, NP, "the holder", "3.10", False, "call"),
    ("T.reverse", "Top.Anti.reverse", "reverse", "PAT", T + "Anti.lean", DF, "the top's reversal at theta = 0, colour marked or identity, receiver negated", "3.10", True, "I"),
    ("T.column_twice", "Top.Anti.Lemma.column_twice", "column_twice", "PAT", T + "Anti.lean", NP, "theta = 0 of the down's column_twice", "3.10", True, "I"),
    ("T.both_columns", "Top.Anti.Lemma.both_columns", "both_columns", "PAT", T + "Anti.lean", NP, "T-REV; theta = 0 of the down's both_columns", "3.10", True, "I"),
    ("T.signed_pair", "Top.Anti.Lemma.signed_pair", "signed_pair", "PAT", T + "Anti.lean", NP, "T-PAIR; theta = 0 of the down's signed_pair", "3.10", True, "I"),
    ("T.reading_S4", "Top.Anti.Lemma.reading_S4", "reading_S4", "PAT", T + "Anti.lean", NP, "T-READ; theta = 0 of the down's reading_S4", "3.10", True, "I"),
    ("T.extra_projection", "Top.Anti.Lemma.extra_projection", "extra_projection", "PAT", T + "Anti.lean", NP, "reading (5): the old projection, theta = 0", "3.10", True, "I"),
    ("T.real_clock", "Top.Anti.Closed.real_clock", "real_clock", "PAT", T + "Anti.lean", NP, "T-RC; a call of the down's real_clock", "3.10", True, "G"),
    ("T.joint_clock", "Top.Anti.Closed.joint_clock", "joint_clock", "PAT", T + "Anti.lean", NP, "T-JC; a call of the down's joint_clock", "3.10", True, "G"),
    ("T.hermitian_clock", "Top.Anti.Closed.hermitian_clock", "hermitian_clock", "PAT", T + "Anti.lean", NP, "T-HR; a call of the down's hermitian_clock", "3.10", True, "G"),
    ("T.inverse_return", "Top.Anti.Lemma.inverse_return", "inverse_return", "PAT", T + "Anti.lean", NP, "T-INV; a call of the down's inverse_return", "3.10", False, "G"),
    ("T.reading_real_clock", "Top.Anti.Lemma.reading_real_clock", "reading_real_clock", "PAT", T + "Anti.lean", NP, "a call of the down's", "3.10", False, "G"),
    ("T.reading_joint_clock", "Top.Anti.Lemma.reading_joint_clock", "reading_joint_clock", "PAT", T + "Anti.lean", NP, "a call of the down's", "3.10", False, "G"),
    ("T.reading_hermitian", "Top.Anti.Lemma.reading_hermitian", "reading_hermitian", "PAT", T + "Anti.lean", NP, "a call of the down's", "3.10", False, "G"),
    ("TT.antitop_share_goal", "Top.Targets.Export.antitop_share_goal", "antitop_share_goal", "PAT", TT + "Export.lean", DF, "T-V2's statement", "3.10", True, "P"),
    ("T.antitop", "Top.Export.Lemma.antitop", "antitop", "PAT", T + "Export.lean", NP, "T-V2, the verdict; an instance (worked example)", "3.10", True, "P"),
    ("TT.antitop_share_reading_goal", "Top.Targets.Export.antitop_share_reading_goal", "antitop_share_reading_goal", "PAT", TT + "Export.lean", DF, "T-V2-READ's statement", "3.10", True, "GH"),
    ("T.share_S4", "Top.Export.Lemma.share_S4", "share_S4", "PAT", T + "Export.lean", NP, "T-V2-READ: every Cauchy datum, kappa = -1", "3.10", True, "GH"),
    ("T.share_real", "Top.Export.Lemma.share_real", "share_real", "PAT", T + "Export.lean", NP, "every Cauchy datum, kappa = -1", "3.10", True, "GH"),
    ("T.share_joint", "Top.Export.Lemma.share_joint", "share_joint", "PAT", T + "Export.lean", NP, "every Cauchy datum, kappa = i", "3.10", True, "GH"),
]
DECL_ROWS = {d[0]: d for d in DECLS}

# This document's cards, still to come (SPEC list (c)): id -> (short name, Lean name or "")
TO_COME = {
    "c1": ("GENERAL-MOVE", ""), "c2": ("RELABEL", ""), "c3": ("KERNEL", ""),
    "c4": ("ANCHORS (the up's c5)", ""), "c5": ("WIDEN", ""), "c6": ("T-ENDS RESTATED", ""),
    "c7": ("THE INSTANCE", ""), "c8": ("QS-18, the top's row", "Quarks.All.Table"),
    "c9": ("THIRDS (the up's c9)", ""),
}

POINT_TITLES = {
    "3.1": "The electric Form and its readings (definitions)",
    "3.2": "One whole wave; the share and its readings",
    "3.3": "The share inside every whole of integer charge",
    "3.4": "A lone share fails its own whole-turn test, for both signs",
    "3.5": "Colour, flavour, spin",
    "3.6": "Inertia and the gravitational coupling",
    "3.7": "The charge coupling",
    "3.8": "The tests: the classified wholes and the complete production event",
    "3.9": "The constants",
    "3.10": "The anti-top, reading by reading",
}
GATE_WORD = {"G": "GENERAL (second proof or call of the up's or the down's; c1)", "GH": "GENERAL, held in the top's files (c1 moves it)", "I": "INSTANCE (worked example)", "S": "SPECIFIC",
             "C": "CONSTRAINT CHECK", "P": "VERDICT (instance, worked example)", "call": "called (held elsewhere)"}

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
                      or re.match(r"(?:theorem|lemma|def|abbrev|namespace|end|open)\b", ln.lstrip())):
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
    for key, disp, name, root, rel, word, note, point, card, cls in DECLS:
        if key in cards:
            raise SystemExit("listed twice: " + key)
        path = root_path(root, rel)
        if not os.path.isfile(path):
            raise SystemExit("no file for %s: %s" % (key, path))
        line, kind, st = find_decl(path, name)
        if "msg_" in st:
            raise SystemExit("a message number in the statement of " + key)
        d = {"key": key, "disp": disp, "name": name, "root": root, "file": rel, "word": word, "note": note,
             "point": point, "card": card, "cls": cls, "line": line, "kind": kind, "statement": st}
        if root == "PUB":
            d["url"] = PUB_URL + rel + "#L%d" % line
            local = os.path.join(PAT, rel.replace("/", os.sep))
            if os.path.isfile(local):
                try:
                    _l2, _k2, st2 = find_decl(local, name)
                    if st2 != st:
                        drift.append(key)
                except SystemExit:
                    drift.append(key + " (not found in the patterns root copy)")
        cards[key] = d
    return cards, drift


def pill(word):
    return '<span class="pill %s">%s</span>' % (PILL[word], word)


def link(d):
    n = E(d["disp"])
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
        return '<a href="#c-%s">its statement</a>' % E(n.replace(".", "-"))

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
        ds = [d for d in cards.values() if d["point"] == point and d["card"]]
        if not ds:
            continue
        blocks.append('<h3 id="cg-%s">%s</h3>' % (point.replace(".", ""), E("Point %s · %s" % (point, POINT_TITLES[point]))))
        for d in ds:
            kindw = "definition" if d["kind"] in ("def", "abbrev", "structure") else "theorem"
            note = (" · " + E(d["note"])) if d["note"] else ""
            blocks.append('<div class="card" id="c-%s"><h4><code>%s</code></h4>'
                          '<p class="gl">%s · %s · class: %s%s · %s</p><pre class="src">%s</pre></div>'
                          % (E(d["key"].replace(".", "-")), E(d["disp"]), kindw, pill(d["word"]),
                             E(GATE_WORD[d["cls"]]), note, where(d), E(d["statement"])))
    appx = "\n".join(blocks)

    rows = []
    for d in sorted(cards.values(), key=lambda d: int(d["point"].split(".")[1])):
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
    text = text.replace("<!--NTHEOREMS-->", str(sum(1 for d in cards.values() if d["kind"] not in ("def", "abbrev", "structure"))))
    left = re.findall(r"<!--(?:APPXC|S5TABLE|S5TOCOME|N[A-Z]+)-->", text)
    if left:
        raise SystemExit("unfilled: " + ", ".join(sorted(set(left))))
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    never = [n for n in cards if not used[n]]
    top_thms = [d for d in cards.values() if d["file"].startswith(T) and not d["file"].startswith(TT)
                   and d["kind"] not in ("def", "abbrev", "structure")]
    print("wrote", OUT)
    print("bytes", len(text.encode("utf-8")), "declarations", len(cards), dict(words))
    print("classes", dict(classes))
    print("theorems in the top's own step files cited:", len(top_thms))
    print("cards to come cited:", dict(tc_used))
    print("public statements that differ in the patterns root:", drift or "none")
    if never:
        print("NOTE declared but never cited in the text:", ", ".join(never))


if __name__ == "__main__":
    main()
