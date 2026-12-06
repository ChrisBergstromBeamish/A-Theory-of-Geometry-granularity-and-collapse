# build.py: assemble the working page quark-bottom.html ("The bottom quark") from ..\parts\.
# Adapted from TR\docs\quark-attributes\tools\build.py (itself from force-gravity-overlap and GR-Dec 3\doc3) by
# BUILD-quark-bottom, 6 December 2026; the source is not changed. What it does:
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
# Keys differ from Lean names because the bottom's, the up's and the down's files use the same short names.
# A name that cannot be resolved stops the build, and so does a placeholder left unfilled.
# Run: python -I -B -X utf8 build.py
import html
import os
import re
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)                      # TR\docs\quark-bottom
TR = os.path.dirname(os.path.dirname(ART))       # TR
GR = os.path.dirname(TR)                         # GR-Dec 3
PARTS = os.path.join(ART, "parts")
OUT = os.path.join(ART, "quark-bottom.html")
PUB = r"SITES\particle-reconstruction-lean-proofs"
PUB_URL = "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/v1.2.0/"
PAT = r"LEAN\patterns"
D6_URL = ("https://chrisbergstrombeamish.github.io/general-relativity/Relativity/Textbook-Solution-Does-Not-"
          "Conserve-Energy/Document_6_The_Conservation_Laws_Give_the_Field_Equations.html")
D6_LOCAL = os.path.join(GR, "Document_6_The_Conservation_Laws_Give_the_Field_Equations.html")

ORDER = ["p00_head.html", "p01_top.html", "p02_against.html", "p03_s1.html", "p04_s2.html", "p05_s3.html",
         "p06_s4.html", "p07_s5.html", "p08_s6.html", "p09_s7.html", "p10_appx.html", "p11_tail.html"]

PILL = {"DEFINITION": "df", "PROVED, PUBLIC": "fixed", "PROVED, NOT PUBLIC": "np", "TO COME": "tc"}

B = "quarks/Quarks/Bottom/"
BT = "quarks/Quarks/Bottom/Targets/"
UP = "quarks/Quarks/Up/"
DA = "quarks/Quarks/Down/Anti.lean"
CT = "quarks/Quarks/Core/Types.lean"
ADM = "collapse/collapse-from-observation/CollapseFromObservation/Admission.lean"
TWT = "collapse/collapse-from-observation/CollapseFromObservation/TripsWholeTurn.lean"
UNK = "Pilot/MF/Unknowns.lean"
DCL = "Pilot/MF/DataClosures.lean"
PP, NP, DF = "PROVED, PUBLIC", "PROVED, NOT PUBLIC", "DEFINITION"
# key -> (display name, Lean name as declared, root, file, status, note, point, card in Appendix C?, class)
#   root PUB: the public repository (v1.2.0); PAT: the patterns root (local only).
#   class (the SPEC's gate table): G general (a second proof or a call of the up's or the down's statement, or a
#   general statement held in the bottom's files); I instance; C constraint check; S specific; P verdict (an instance
#   of the general construction, a worked example); call: a theorem this page calls (held elsewhere).
DECLS = [
    # 3.1 the electric Form's readings (definitions)
    ("modeJ", "Core.Types.Electric.modeJ", "modeJ", "PUB", CT, DF, "the signed reading J = mu eps(X, V)", "3.1", True, "call"),
    ("reflect", "Core.Types.Electric.reflect", "reflect", "PUB", CT, DF, "the value-plane reflection D_0 = (x, -y)", "3.1", True, "call"),
    ("circX", "Core.Types.Electric.circX", "circX", "PUB", CT, DF, "a circular component in mode n", "3.1", True, "call"),
    # 3.2 one whole wave: readings, additivity, persistence; the share
    ("U.modal_persistence_closed", "Up.Electric.Closed.modal_persistence_closed", "modal_persistence_closed", "PUB", UP + "Electric.lean", PP, "the up's 3.2; the holder", "3.2", True, "call"),
    ("U.modal_additivity_closed", "Up.Electric.Closed.modal_additivity_closed", "modal_additivity_closed", "PUB", UP + "Electric.lean", PP, "the up's 3.2", "3.2", False, "call"),
    ("signed_cosine_readout", "Patterns.Analysis.Spectra.signed_cosine_readout", "signed_cosine_readout", "PUB", "Patterns/Analysis/Spectra.lean", PP, "the up's 3.2", "3.2", False, "call"),
    ("U.circle_readings", "Up.Electric.Lemma.circle_readings", "circle_readings", "PUB", UP + "Electric.lean", PP, "every mode n >= 1, every J; the share is its instance at n = 5, J = -rho", "3.2", True, "call"),
    ("B.persistence", "Bottom.Electric.Closed.persistence", "persistence", "PAT", B + "Electric.lean", NP, "a second proof of the up's modal_persistence_closed (c1 makes it a call)", "3.2", True, "G"),
    ("B.shareX", "Bottom.Export.shareX", "shareX", "PAT", B + "Export.lean", DF, "the station's share: mode 5, circulation of the Lambda_b0 row's fifth mode, phase pi/4", "3.2", True, "I"),
    ("B.signed_circulation", "Bottom.Export.Lemma.signed_circulation", "signed_circulation", "PAT", B + "Export.lean", NP, "circle_readings at n = 5, J = -rho", "3.2", True, "I"),
    ("B.energy", "Bottom.Export.Lemma.energy", "energy", "PAT", B + "Export.lean", NP, "circle_readings at n = 5, J = -rho", "3.2", True, "I"),
    ("T.bottom_share_goal", "Bottom.Targets.Export.bottom_share_goal", "bottom_share_goal", "PAT", BT + "Export.lean", DF, "B-V1's statement", "3.2", True, "P"),
    ("B.bottom", "Bottom.Export.Lemma.bottom", "bottom", "PAT", B + "Export.lean", NP, "B-V1, the verdict; an instance of the general construction (worked example)", "3.2", True, "P"),
    # 3.3 the share the whole charges leave free
    ("B.encode", "Bottom.Electric.encode", "encode", "PAT", B + "Electric.lean", DF, "equation (1) of III-09", "3.3", True, "S"),
    ("B.decode", "Bottom.Electric.decode", "decode", "PAT", B + "Electric.lean", DF, "the inverse of (1)", "3.3", True, "S"),
    ("B.spectrum", "Bottom.Wholes.spectrum", "spectrum", "PAT", B + "Wholes.lean", DF, "(1) on a roster whole's five classified columns", "3.3", True, "S"),
    ("T.fifth_mode_family_goal", "Bottom.Targets.Electric.fifth_mode_family_goal", "fifth_mode_family_goal", "PAT", BT + "Electric.lean", DF, "B-RHO", "3.3", True, "S"),
    ("B.family", "Bottom.Electric.Lemma.family", "family", "PAT", B + "Electric.lean", NP, "closed by definition (rfl); one family of AS-E03's codings (card c6)", "3.3", True, "S"),
    ("B.sum_encode", "Bottom.Electric.Lemma.sum_encode", "sum_encode", "PAT", B + "Electric.lean", NP, "every real rho, every r", "3.3", True, "G"),
    ("B.inverse", "Bottom.Electric.Lemma.inverse", "inverse", "PAT", B + "Electric.lean", NP, "every rho != 0, every r", "3.3", True, "G"),
    ("B.reverse_spectrum", "Bottom.Electric.Lemma.reverse_spectrum", "reverse_spectrum", "PAT", B + "Electric.lean", NP, "every rho, every r", "3.3", True, "G"),
    ("T.roster_family_goal", "Bottom.Targets.Wholes.roster_family_goal", "roster_family_goal", "PAT", BT + "Wholes.lean", DF, "B-ROSTER's statement", "3.3", True, "C"),
    ("B.roster", "Bottom.Wholes.Closed.roster", "roster", "PAT", B + "Wholes.lean", NP, "B-ROSTER: every 0 < rho < 1, the 41 wholes decided one by one", "3.3", True, "C"),
    ("bottom_share_family_goal", "Patterns.Finite.Targets.bottom_share_family_goal", "bottom_share_family_goal", "PUB", "Patterns/Finite/Targets.lean", DF, "the second holder's statement", "3.3", True, "call"),
    ("P.family_closed", "Pilot.Closed.bottom_share_family_goal_closed", "Pilot.Closed.bottom_share_family_goal_closed", "PUB", DCL, PP, "second holder: any two shares, same 41 totals, different fifth shares", "3.3", True, "call"),
    ("P.totals_every_share", "Pilot.ForAll.bottom_totals_every_share", "Pilot.ForAll.bottom_totals_every_share", "PUB", UNK, PP, "second holder: every real rho", "3.3", True, "call"),
    ("P.unfixed", "Pilot.Unfixed.BottomShare.rho", "Pilot.Unfixed.BottomShare.rho", "PUB", UNK, PP, "every share that meets the 41 charges has a different one that meets them", "3.3", True, "call"),
    ("P.fifth_depends", "Pilot.ForAll.bottom_fifth_depends_on_share", "Pilot.ForAll.bottom_fifth_depends_on_share", "PUB", UNK, PP, "at the two members 1/3 and 1/2: an instance of the family closure", "3.3", True, "I"),
    ("five_column_sums_freedoms", "Patterns.Finite.Ranks.five_column_sums_freedoms", "five_column_sums_freedoms", "PUB", "Patterns/Finite/Ranks.lean", PP, "5 x 5 over Q, 20 freedoms; SPECIFIC by the number test (card c6 owes the general form)", "3.3", True, "S"),
    ("B.signed_tags", "Bottom.Wholes.Lemma.signed_tags", "signed_tags", "PAT", B + "Wholes.lean", NP, "(1) at B+, B0, Lambda_b0", "3.3", True, "I"),
    # 3.4 the lone share
    ("WholeTurn", "CollapseFromObservation.WholeTurn", "WholeTurn", "PUB", ADM, DF, "the whole-turn test", "3.4", True, "call"),
    ("wholeTurn_iff", "CollapseFromObservation.wholeTurn_iff", "wholeTurn_iff", "PUB", ADM, PP, "every unit s != 0, every Q", "3.4", True, "call"),
    ("wave_exists_iff_wholeTurn", "CollapseFromObservation.wave_exists_iff_wholeTurn", "wave_exists_iff_wholeTurn", "PUB", TWT, PP, "the standing-wave axiom's test, on TRIP-PHASE", "3.4", True, "call"),
    ("U.fractional_product_excluded_closed", "Up.Electric.Closed.fractional_product_excluded_closed", "fractional_product_excluded_closed", "PUB", UP + "Electric.lean", PP, "the up's 3.4, on CU-P11", "3.4", True, "call"),
    ("unit_ratio_turns", "ParticlePatterns.Confinement.unit_ratio_turns", "unit_ratio_turns", "PAT", "particle-patterns/ParticlePatterns/Confinement.lean", NP, "every m: the closing in threes holds exactly when 3 does not divide m", "3.4", True, "call"),
    ("B.separated", "Bottom.Wholes.Lemma.separated", "separated", "PAT", B + "Wholes.lean", NP, "every 0 < rho < 1: neither rho nor -rho an integer", "3.4", True, "G"),
    # 3.5 colour, flavour, spin
    ("U.reflection_closed", "Up.Colour.Closed.reflection_closed", "reflection_closed", "PUB", UP + "Colour.lean", PP, "the up's colour reflection; the holder", "3.5", True, "call"),
    ("B.reflection", "Bottom.Colour.Closed.reflection", "reflection", "PAT", B + "Colour.lean", NP, "a second proof of the up's reflection_closed", "3.5", True, "G"),
    ("B.reflected_index", "Bottom.Colour.Lemma.reflected_index", "reflected_index", "PAT", B + "Colour.lean", NP, "the down's statement, proved again (c1)", "3.5", False, "G"),
    ("B.reflected_band", "Bottom.Colour.Lemma.reflected_band", "reflected_band", "PAT", B + "Colour.lean", NP, "the down's statement, proved again (c1)", "3.5", False, "G"),
    ("U.pure_mode_closed", "Up.Flavour.Closed.pure_mode_closed", "pure_mode_closed", "PUB", UP + "Flavour.lean", PP, "the up's; the holder", "3.5", True, "call"),
    ("pure_wave_energy", "Patterns.Analysis.Flavour.pure_wave_energy", "pure_wave_energy", "PUB", "Patterns/Analysis/Flavour.lean", PP, "the general flavour statement on file", "3.5", True, "call"),
    ("B.pure_mode", "Bottom.Flavour.Closed.pure_mode", "pure_mode", "PAT", B + "Flavour.lean", NP, "a second proof of the up's pure_mode_closed", "3.5", True, "G"),
    ("U.turn_closed", "Up.Spin.Closed.turn_closed", "turn_closed", "PUB", UP + "Spin.lean", PP, "the up's; an instance in the up's table", "3.5", True, "call"),
    ("U.whole_wave_no_separate_up_spin", "Up.Spin.Lemma.whole_wave_no_separate_up_spin", "whole_wave_no_separate_up_spin", "PUB", UP + "Spin.lean", PP, "the up's 3.5: spin belongs to the whole", "3.5", False, "call"),
    ("B.turn", "Bottom.Spin.Closed.turn", "turn", "PAT", B + "Spin.lean", NP, "the doublet's turn; an instance (worked example)", "3.5", True, "I"),
    # 3.6 inertia and gravitational coupling
    ("U.standing_wave_closed", "Up.Inertia.Closed.standing_wave_closed", "standing_wave_closed", "PUB", UP + "Inertia.lean", PP, "the up's; the holder", "3.6", True, "call"),
    ("B.standing_wave", "Bottom.Inertia.Closed.standing_wave", "standing_wave", "PAT", B + "Inertia.lean", NP, "a second proof of the up's standing_wave_closed", "3.6", True, "G"),
    ("U.tidal_reading_closed", "Up.GravCoupling.Closed.tidal_reading_closed", "tidal_reading_closed", "PAT", UP + "GravCoupling.lean", NP, "the up's; the holder", "3.6", True, "call"),
    ("B.tidal", "Bottom.GravCoupling.Closed.tidal", "tidal", "PAT", B + "GravCoupling.lean", NP, "a second proof of the up's tidal_reading_closed", "3.6", True, "G"),
    # 3.7 charge coupling
    ("U.signs", "Up.ChargeCoupling.Closed.signs", "signs", "PAT", UP + "ChargeCoupling.lean", NP, "the up's; the holder", "3.7", True, "call"),
    ("B.signs", "Bottom.ChargeCoupling.Closed.signs", "signs", "PAT", B + "ChargeCoupling.lean", NP, "a second proof of the up's signs", "3.7", True, "G"),
    # 3.8 the tests
    ("B.roster_identity", "Bottom.Wholes.Lemma.roster_identity", "roster_identity", "PAT", B + "Wholes.lean", NP, "2Q = 2I3 + B + S + C + B' on the 41 wholes, decided one by one", "3.8", True, "C"),
    ("B.independent_labels", "Bottom.Wholes.Lemma.independent_labels", "independent_labels", "PAT", B + "Wholes.lean", NP, "the five classified columns give the whole charge", "3.8", True, "C"),
    ("B.decode_roster", "Bottom.Wholes.Lemma.decode_roster", "decode_roster", "PAT", B + "Wholes.lean", NP, "every 0 < rho: the labels come back", "3.8", True, "C"),
    ("T.baryon_modes_goal", "Bottom.Targets.Wholes.baryon_modes_goal", "baryon_modes_goal", "PAT", BT + "Wholes.lean", DF, "B-BARYON's statement", "3.8", True, "I"),
    ("B.neutral_modes", "Bottom.Wholes.Lemma.neutral_modes", "neutral_modes", "PAT", B + "Wholes.lean", NP, "the Lambda_b0 row, every rho", "3.8", True, "I"),
    ("B.filter_difference", "Bottom.Wholes.Lemma.filter_difference", "filter_difference", "PAT", B + "Wholes.lean", NP, "algebra, every a, b, delta, phi; its use on MX-P11, MX-P12 UNTRACED", "3.8", True, "G"),
    # 3.9 the constants
    ("B.edition_one", "Bottom.Constants.Nonempty.edition_one", "edition_one", "PAT", B + "Constants.lean", NP, "called by term from the up's", "3.9", True, "G"),
    ("B.identified", "Bottom.Constants.Lemma.identified", "identified", "PAT", B + "Constants.lean", NP, "called by term from the up's baseline", "3.9", True, "G"),
    ("B.freedom", "Bottom.Constants.Lemma.freedom", "freedom", "PAT", B + "Constants.lean", NP, "called by term from the up's baseline", "3.9", True, "G"),
    ("B.necessary_row", "Bottom.Constants.Lemma.necessary_row", "necessary_row", "PAT", B + "Constants.lean", NP, "called by term from the up's omission", "3.9", True, "G"),
    ("U.probe_inverse_closed", "Up.Electric.Closed.probe_inverse_closed", "probe_inverse_closed", "PUB", UP + "Electric.lean", PP, "the up's two-axis, two-epoch probe inverse; holds the same content as the three below", "3.9", True, "call"),
    ("U.probe_work_rate", "Up.Electric.Lemma.probe_work_rate", "probe_work_rate", "PUB", UP + "Electric.lean", PP, "the up's; called by work_axis", "3.9", False, "call"),
    ("B.quarter_velocity", "Bottom.Electric.Lemma.quarter_velocity", "quarter_velocity", "PAT", B + "Electric.lean", NP, "to call the up's probe_inverse_closed (c1)", "3.9", True, "G"),
    ("B.work_inverse", "Bottom.Electric.Lemma.work_inverse", "work_inverse", "PAT", B + "Electric.lean", NP, "to call the up's probe_inverse_closed (c1)", "3.9", True, "G"),
    ("B.work_axis", "Bottom.Wholes.Lemma.work_axis", "work_axis", "PAT", B + "Wholes.lean", NP, "to call the up's probe_inverse_closed (c1)", "3.9", True, "G"),
    ("B.tagged_energies", "Bottom.Wholes.Lemma.tagged_energies", "tagged_energies", "PAT", B + "Wholes.lean", NP, "the circular preparation's electric energies at B+, B0, Lambda_b0", "3.9", True, "I"),
    ("P.fixed_by_J5", "Pilot.ForAll.bottom_share_fixed_by_J5", "Pilot.ForAll.bottom_share_fixed_by_J5", "PUB", UNK, PP, "every value x; the reading is not an anchor (correction 11)", "3.9", True, "call"),
    ("P.rho_by_J5", "Pilot.Fixes.BottomShare.rho_by_J5", "Pilot.Fixes.BottomShare.rho_by_J5", "PUB", UNK, PP, "two shares that meet the 41 charges, with equal readings, are equal", "3.9", True, "call"),
    ("P.needed", "Pilot.Needed.BottomShare.J5_neutral_B", "Pilot.Needed.BottomShare.J5_neutral_B", "PUB", UNK, PP, "at the two members 1/3 and 1/2", "3.9", True, "I"),
    # 3.10 the antibottom
    ("D.mirror", "Down.Anti.mirror", "mirror", "PAT", DA, DF, "the reflection D_theta of the value plane, every theta", "3.10", True, "call"),
    ("D.both_columns", "Down.Anti.Lemma.both_columns", "both_columns", "PAT", DA, NP, "every theta; the holder", "3.10", True, "call"),
    ("D.signed_pair", "Down.Anti.Lemma.signed_pair", "signed_pair", "PAT", DA, NP, "every theta; the holder", "3.10", True, "call"),
    ("D.reading_S4", "Down.Anti.Lemma.reading_S4", "reading_S4", "PAT", DA, NP, "every theta; the holder", "3.10", True, "call"),
    ("D.inverse_return", "Down.Anti.Lemma.inverse_return", "inverse_return", "PAT", DA, NP, "the holder", "3.10", False, "call"),
    ("B.reverse", "Bottom.Anti.reverse", "reverse", "PAT", B + "Anti.lean", DF, "the reversal at theta = 0, colour marked or identity", "3.10", True, "I"),
    ("B.column_twice", "Bottom.Anti.Lemma.column_twice", "column_twice", "PAT", B + "Anti.lean", NP, "theta = 0 of the down's column_twice", "3.10", True, "I"),
    ("B.both_columns", "Bottom.Anti.Lemma.both_columns", "both_columns", "PAT", B + "Anti.lean", NP, "theta = 0 of the down's both_columns", "3.10", True, "I"),
    ("B.signed_pair", "Bottom.Anti.Lemma.signed_pair", "signed_pair", "PAT", B + "Anti.lean", NP, "theta = 0 of the down's signed_pair", "3.10", True, "I"),
    ("B.reading_S4", "Bottom.Anti.Lemma.reading_S4", "reading_S4", "PAT", B + "Anti.lean", NP, "theta = 0 of the down's reading_S4", "3.10", True, "I"),
    ("B.extra_projection", "Bottom.Anti.Lemma.extra_projection", "extra_projection", "PAT", B + "Anti.lean", NP, "reading (5): the old projection, theta = 0", "3.10", True, "I"),
    ("B.real_clock", "Bottom.Anti.Closed.real_clock", "real_clock", "PAT", B + "Anti.lean", NP, "a call of the down's real_clock", "3.10", True, "G"),
    ("B.joint_clock", "Bottom.Anti.Closed.joint_clock", "joint_clock", "PAT", B + "Anti.lean", NP, "a call of the down's joint_clock", "3.10", True, "G"),
    ("B.hermitian_clock", "Bottom.Anti.Closed.hermitian_clock", "hermitian_clock", "PAT", B + "Anti.lean", NP, "a call of the down's hermitian_clock", "3.10", True, "G"),
    ("B.inverse_return", "Bottom.Anti.Lemma.inverse_return", "inverse_return", "PAT", B + "Anti.lean", NP, "a call of the down's inverse_return", "3.10", False, "G"),
    ("B.reading_real_clock", "Bottom.Anti.Lemma.reading_real_clock", "reading_real_clock", "PAT", B + "Anti.lean", NP, "a call of the down's", "3.10", False, "G"),
    ("B.reading_joint_clock", "Bottom.Anti.Lemma.reading_joint_clock", "reading_joint_clock", "PAT", B + "Anti.lean", NP, "a call of the down's", "3.10", False, "G"),
    ("B.reading_hermitian", "Bottom.Anti.Lemma.reading_hermitian", "reading_hermitian", "PAT", B + "Anti.lean", NP, "a call of the down's", "3.10", False, "G"),
    ("T.antibottom_share_goal", "Bottom.Targets.Export.antibottom_share_goal", "antibottom_share_goal", "PAT", BT + "Export.lean", DF, "B-V2's statement", "3.10", True, "P"),
    ("B.antibottom", "Bottom.Export.Lemma.antibottom", "antibottom", "PAT", B + "Export.lean", NP, "B-V2, the verdict; an instance (worked example)", "3.10", True, "P"),
    ("T.antibottom_share_reading_goal", "Bottom.Targets.Export.antibottom_share_reading_goal", "antibottom_share_reading_goal", "PAT", BT + "Export.lean", DF, "B-V2-READ's statement", "3.10", True, "G"),
    ("B.share_S4", "Bottom.Export.Lemma.share_S4", "share_S4", "PAT", B + "Export.lean", NP, "every Cauchy datum, kappa = -1", "3.10", True, "G"),
    ("B.share_real", "Bottom.Export.Lemma.share_real", "share_real", "PAT", B + "Export.lean", NP, "every Cauchy datum, kappa = -1", "3.10", True, "G"),
    ("B.share_joint", "Bottom.Export.Lemma.share_joint", "share_joint", "PAT", B + "Export.lean", NP, "every Cauchy datum, kappa = i", "3.10", True, "G"),
]
DECL_ROWS = {d[0]: d for d in DECLS}

# This document's cards, still to come (SPEC list (c)): id -> (short name, Lean name or "")
TO_COME = {
    "c1": ("GENERAL-MOVE", ""), "c2": ("RELABEL", ""), "c3": ("KERNEL", ""),
    "c4": ("PART-I CLOCKS (the up's c4)", ""), "c5": ("ANCHORS (the up's c5)", ""),
    "c6": ("WIDEN-CODING", ""), "c7": ("QS-18, the joint tables", "Quarks.All.Table"),
    "c8": ("THE INSTANCE", ""),
}

POINT_TITLES = {
    "3.1": "The electric Form and its readings (definitions)",
    "3.2": "One whole wave; the share and its readings",
    "3.3": "A share the whole charges leave free",
    "3.4": "A lone share fails its own whole-turn test, at every share",
    "3.5": "Colour, flavour, spin",
    "3.6": "Inertia and the gravitational coupling",
    "3.7": "The charge coupling",
    "3.8": "The tests on the observed wholes",
    "3.9": "The constants, and the form that would fix the share",
    "3.10": "The antibottom, reading by reading",
}
GATE_WORD = {"G": "GENERAL (second proof or call; c1)", "I": "INSTANCE (worked example)", "S": "SPECIFIC",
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
    bottom_thms = [d for d in cards.values() if d["file"].startswith(B) and not d["file"].startswith(BT)
                   and d["kind"] not in ("def", "abbrev", "structure")]
    print("wrote", OUT)
    print("bytes", len(text.encode("utf-8")), "declarations", len(cards), dict(words))
    print("classes", dict(classes))
    print("theorems in the bottom's own step files cited:", len(bottom_thms))
    print("cards to come cited:", dict(tc_used))
    print("public statements that differ in the patterns root:", drift or "none")
    if never:
        print("NOTE declared but never cited in the text:", ", ".join(never))


if __name__ == "__main__":
    main()
