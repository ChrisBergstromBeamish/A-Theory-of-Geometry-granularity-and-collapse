# lean_rows.py: the Lean statements the page pattern-flavour cites, one row each, with the file and
# line where each name is declared. Public: particle-reconstruction-lean-proofs at tag v1.2.0 ("PRL").
# Not public: the patterns root LEAN\patterns ("ROOT"). A row with no Lean ("None") is a
# card to come, a BLOCKED claims-page row, or a non-formal claim.
# Used by build.py (Section 5's table, Appendix D) and by check.py (every name at its line).
# Written 6 December 2026 (build wave 6) in the form of space-flavour's lean_rows.py, which is unchanged.
# Statuses are the carriers' own: the flavour claims page at v1.2.0 (internal-spaces/Flavor/README.md:
# "VERIFIED UNDER STATED PREMISES", "VERIFIED (faithful statement, repair round; not yet re-audited)",
# "BLOCKED", "NON-FORMAL CLAIM"); the patterns root's census files (proved by kernel decision, not public).

PRL = "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/v1.2.0/"
ROOT = r"LEAN\patterns"
FF = "Patterns/Finite/Flavour.lean"
FA = "Patterns/Analysis/Flavour.lean"
UP = "quarks/Quarks/Up/Flavour.lean"
MF = "Pilot/P/ManualFlavour.lean"
REC = "particle-patterns/ParticlePatterns/Reconciliation.lean"
IMG = "particle-patterns/ParticlePatterns/Images.lean"

P_VER = '<span class="pill fixed">VERIFIED</span> under stated premises (claims page, audit LEAN-3)'
P_REP = '<span class="pill dr">REPAIR ROUND</span> faithful statement; re-audit pending (a10)'
P_PRO = '<span class="pill fixed">PROVED</span> public; review pending (a10)'
P_ROOT = '<span class="pill fixed">PROVED</span> patterns root; <span class="pill ow">NOT PUBLIC</span>'
P_DEFR = '<span class="pill df">DEFINITION</span> patterns root; <span class="pill ow">NOT PUBLIC</span>'
P_DEF = '<span class="pill df">DEFINITION</span> public'
P_SPC = '<span class="pill ow">SPECIFIC</span> an instance of a card; cited by no general claim'
P_TOC = '<span class="pill ow">TO COME</span> card; not written'
P_TOS = '<span class="pill ow">TO STATE</span> T1 first; not written'
P_BLK = '<span class="pill ow">BLOCKED</span> on the claims page'
P_NF = '<span class="pill ow">NON-FORMAL</span> claims page'
P_DUP = '<span class="pill ow">DUPLICATE</span> cite the one statement (G2)'
P_CIT = '<span class="pill fixed">VERIFIED</span> held by another document; cited'
P_OWD = '<span class="pill ow">OWED</span> derivation; not written'

# (point, [(name, line)], where: "PRL" | "ROOT" | None, path, status, gap)
ROWS = [
    ("5.1", [("CensusRow.readings", 214), ("Reading.Admitted", 142)], "ROOT", REC, P_DEFR,
     "routes no column to K<sub>F</sub> (<code>.flavour =&gt; []</code>); goes public with the census (queue B10)"),
    ("5.1", [("alarm_iff", 228), ("Certifies", 236), ("admitted_every_value", 247)], "ROOT", REC, P_ROOT,
     "<code>pattern-overview</code> 3.2's (GENERAL over every row and every space); cited, not restated"),
    ("5.1", [("C1 unrouted_no_reading", None)], None, None, P_TOC,
     "<code>pattern-colour</code>'s card C1, at σ = flavour; Codex after its T1 (<code>pattern-colour</code> a1)"),
    ("5.1", [("counts_flavour", 72)], "ROOT", "particle-patterns/ParticlePatterns/Census/Coverage.lean", P_ROOT,
     "the same at line 72 of <code>CensusEd2/Coverage.lean</code> and <code>CensusEd3/Coverage.lean</code>: (0, 0, 1196) in editions 1 to 3; instances of C1 (a1)"),
    ("5.2", [("flavour_image", 219), ("flavour_gap_wave", 225)], "ROOT", IMG, P_ROOT,
     "each a one-line call: of <code>every_index_every_reading</code>, and of <code>two_line_fringe</code> (lines 1 and 1 + d; <code>space-flavour</code>'s f1)"),
    ("5.2", [("every_index_every_reading", 579)], "PRL", UP, P_PRO,
     "<code>space-flavour</code>'s (3.6); moves to the general flavour file (<code>quark-up</code> c1)"),
    ("5.3", [("row_counts", 1413), ("isospin_histograms", 1568), ("frozen_join", 1662)], "PRL",
     "Patterns/Finite/Census.lean", P_VER, "read-backs of listed data: observations, not proofs to replace"),
    ("5.3", [("timing_measurement_lines", 87), ("window_endpoints", 66), ("window_ac_endpoints", 73),
             ("kaon_no_cpt_endpoints", 80)], "PRL", FF, P_VER,
     "read-backs: the windows are the generated listing values (rad ns<sup>−1</sup>, the exact factor 10<sup>−9</sup>)"),
    ("5.3", [("windows_disjoint", 111)], "PRL", FF, P_VER, "none"),
    ("5.3", [("V.F.types", None), ("V.F.isolabels", None)], None, None, P_BLK,
     "a4: generated read-backs on census edition 5 (Codex; checks of observations, not proofs)"),
    ("5.4", [("mul_mem_Icc_iff", 155)], "PRL", FF, P_VER, "none"),
    ("5.4", [("small_spacing", 130)], "PRL", FF, P_VER, "none (every m windows: <code>Fin m</code>)"),
    ("5.4", [("exists_mult_in_window", 116)], "PRL", FF, P_VER, "a step inside <code>passes_iff_general</code>"),
    ("5.4", [("dilation_preserves_rates", 525), ("translation_preserves_gap", 533)], "PRL", FF, P_VER, "none"),
    ("5.4", [("win", 47), ("passesW", 52)], "PRL", FF, P_DEF,
     "stated on four windows (<code>Fin 4</code>); the form for every finite family of windows is c2's"),
    ("5.4", [("c2 rate_windows_fix_no_spacing", None)], None, None, P_TOC,
     "T1, T2, then Codex's draft from the card (a1 of the list (c)); the minimum-chain audit first"),
    ("5.5", [("four_window_set", 244)], "PRL", FF, P_VER, "none"),
    ("5.5", [("passes_iff_general", 166)], "PRL", FF, P_VER,
     "a lemma of the four-window computation: its 95, 96, 97 are the data's"),
    ("5.5", [("exact_maximum", 348), ("flavour_scale_bound", 394)], "PRL", FF, P_VER, "none"),
    ("5.5", [("speed_bound_digits", 410)], "PRL", FF, P_VER, "the digits of the display (full precision)"),
    ("5.5", [("flavour_index_floor", 424), ("no_common_bottom_gap", 537)], "PRL", FF, P_VER, "none"),
    ("5.5", [("kaon_one_bound", 327), ("kaon_one_branch", 452), ("kaon_one_branch_attained", 501)], "PRL", FF,
     P_VER, "none"),
    ("5.5", [("no_cpt_window_set", 565), ("no_cpt_windows_are_data", 588)], "PRL", FF, P_VER, "none"),
    ("5.5", [("ac_window_set", 596), ("ac_windows_are_data", 618)], "PRL", FF, P_VER, "none"),
    ("5.5", [("gap_ratio_windows", 558), ("bottom_ratios", 548)], "PRL", FF, P_VER + "; SPECIFIC",
     "checks of the earlier page's printed ratio windows (7.11); no claim here needs them"),
    ("5.5", [("F.GAPS.index", None), ("F.GAPS.ratio-obey", None), ("F.EXTRA.395-533.noCPT", None)], None, None,
     P_BLK, "F.GAPS.index: one line (m = n + d, n ≥ 1); the other two: a4"),
    ("5.5", [("exact_timing_set", 1078), ("timing_set_maximum", 1087)], "PRL", UP, P_DUP,
     "restate <code>four_window_set</code> and <code>exact_maximum</code>; re-point (<code>quark-up</code> c1)"),
    ("5.6", [("f_successive_ranks", 99), ("f_frequency_row_same", 108)], "PRL", "Patterns/Finite/Ranks.lean", P_CIT,
     "<code>space-flavour</code>'s (3.12 (iv))"),
    ("5.6", [("LF", 715), ("vF", 720), ("IF", 725)], "PRL", "Pilot/P/Constants.lean", P_CIT,
     "<code>Pilot.Unfixed.Constants</code>: <code>space-flavour</code>'s (3.12 (i)), instances of <code>fits_shift</code>"),
    ("5.6", [("exact_flavour_set", 162)], "PRL", "Pilot/P/ManualLeaves.lean", P_CIT,
     "<code>Pilot.Proof.P5</code>: the joint register's (<code>lib-anchors</code>; <code>pattern-overview</code> S3)"),
    ("5.6", [("flavour_window_size", 121)], "PRL", "internal-wave-speed/InternalWaveSpeed/Dispersion.lean", P_CIT,
     "<code>space-flavour</code> 3.12 (v); on SPEED-C (HINT)"),
    ("5.6", [("spacing", 214), ("gap", 220), ("mode_m", 230), ("mode_n", 236)], "PRL", MF, P_SPC,
     "<code>Pilot.Unfixed.FlavourAlias</code> (four windows): re-point as \"Instance of\" c2 (its test)"),
    ("5.6", [("gaps", 249), ("spacing", 259)], "PRL", MF, P_SPC,
     "<code>Pilot.Fixes.FlavourAlias</code>: re-point to c2 (its test)"),
    ("5.6", [("fits_dilate2", 173), ("fits_translate1", 181), ("alias_nonempty", 191)], "PRL", MF, P_SPC,
     "<code>Pilot.P.ManualFlavour</code>, with <code>Pilot.Proof.P2.alias_nonempty</code> (ManualLeaves.lean line 229): re-point to c2"),
    ("5.6", [("alias_moves", 1100)], "PRL", UP, P_SPC, "re-point to c2 (its test)"),
    ("5.7", [("c1 placements_agree_without_index_reading", None)], None, None, P_TOC,
     "T1, T2, then Codex's draft (pure combinatorics); the minimum-chain audit first"),
    ("5.7", [("f_prep_counts", 491)], "PRL", "Patterns/Finite/Algebra.lean", P_SPC, "6! = 720 and 3!·3! = 36: re-point to c1"),
    ("5.7", [("bijections_six", 1029), ("bijections_within_signs", 1037), ("bijection_count_closed", 1306)], "PRL", UP,
     P_SPC, "re-point to c1 (its test)"),
    ("5.7", [("Pilot.Closed.F_PREP_bij", 147)], "PRL", "Pilot/R/Algebra.lean", P_REP + "; SPECIFIC",
     "six names on six indices; the infinite family of six-index sets: re-point to c1"),
    ("5.8", [("zero_reversal_rate", 677), ("two_mode_circulation_conserved", 780)], "PRL", FA, P_CIT,
     "<code>attr-mixing</code>'s (c1, c4; queue F2)"),
    ("5.8", [("phase_witness_constant", 338), ("reflection_reverses_witness", 364)], "PRL", FA, P_CIT + "; SPECIFIC",
     "<code>space-flavour</code>'s, instances of its f2 (register R495)"),
    ("5.8", [("K-MAP", None)], None, None, P_OWD,
     "<code>quark-strange</code> c7; register R608 NEUTRAL-TURN; the Collapse's row C41"),
    ("5.9", [("single_line_constant", 278)], "PRL", FA, P_CIT,
     "<code>space-flavour</code>'s (GENERAL); the two-line statement is its f1 (register R494)"),
    ("5.9", [("f_neutrino_witness", 497)], "PRL", "Patterns/Finite/Algebra.lean", P_VER + "; SPECIFIC",
     "its windows were copied from the claimed result (a3)"),
    ("5.9", [("Pilot.Closed.F_PREP_neutrino", 51)], "PRL", "Pilot/R/Sampler.lean", P_REP,
     "the windows computed from the listed values (<code>Pilot.R.Data</code>); re-audit (a10)"),
    ("5.10", [("D.RATE.F", None)], None, None, P_NF, "none: a search's yield needs a production rate that no index carries"),
    ("5.11", [("c3 charged_family", None)], None, None, P_TOS,
     "held here for the series; T1 by Claude (it reads a rest energy through a clock rate)"),
]

# Appendix D: the statements carried, character for character. (where, path, line, label)
APPX_D = [
    ("ROOT", REC, 214, "CensusRow.readings (patterns root, not public)"),
    ("ROOT", REC, 142, "Reading.Admitted (patterns root, not public)"),
    ("ROOT", "particle-patterns/ParticlePatterns/CensusEd3/Coverage.lean", 72, "counts_flavour, census edition 3 (patterns root, not public)"),
    ("ROOT", IMG, 219, "flavour_image (patterns root, not public)"),
    ("ROOT", IMG, 225, "flavour_gap_wave (patterns root, not public)"),
    ("PRL", FF, 47, "win"),
    ("PRL", FF, 52, "passesW"),
    ("PRL", FF, 111, "windows_disjoint"),
    ("PRL", FF, 155, "mul_mem_Icc_iff"),
    ("PRL", FF, 130, "small_spacing"),
    ("PRL", FF, 525, "dilation_preserves_rates"),
    ("PRL", FF, 533, "translation_preserves_gap"),
    ("PRL", FF, 244, "four_window_set"),
    ("PRL", FF, 348, "exact_maximum"),
    ("PRL", FF, 394, "flavour_scale_bound"),
    ("PRL", FF, 410, "speed_bound_digits"),
    ("PRL", FF, 424, "flavour_index_floor"),
    ("PRL", FF, 537, "no_common_bottom_gap"),
    ("PRL", FF, 452, "kaon_one_branch"),
    ("PRL", FF, 501, "kaon_one_branch_attained"),
    ("PRL", FF, 565, "no_cpt_window_set"),
    ("PRL", FF, 596, "ac_window_set"),
    ("PRL", "Patterns/Finite/Algebra.lean", 491, "f_prep_counts"),
    ("PRL", UP, 1029, "bijections_six"),
    ("PRL", UP, 1037, "bijections_within_signs"),
    ("PRL", "Patterns/Finite/Algebra.lean", 497, "f_neutrino_witness"),
    ("PRL", "Pilot/R/Sampler.lean", 38, "Pilot.Faithful.F_PREP_neutrino (the statement that Pilot.Closed.F_PREP_neutrino, line 51, proves)"),
    ("PRL", FA, 278, "single_line_constant (space-flavour's; cited)"),
    ("PRL", FA, 677, "zero_reversal_rate (attr-mixing's; cited)"),
    ("PRL", FA, 338, "phase_witness_constant (space-flavour's; cited)"),
]
