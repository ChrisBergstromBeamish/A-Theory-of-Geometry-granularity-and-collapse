# lean_rows.py: the Lean statements the page space-flavour cites, one row each, with the file and
# line where each is declared (public: particle-reconstruction-lean-proofs at tag v1.2.0, or
# lean-proofs at gr-site-v2.26.0; else the index repository's working copy or the patterns root,
# not public). Used by build.py (Section 5's table, Appendix D) and by check.py (the lines).
# Statuses are read from the carriers' own records: the flavour claims page at v1.2.0
# (internal-spaces/Flavor/README.md: "VERIFIED UNDER STATED PREMISES", "VERIFIED (faithful
# statement, repair round; not yet re-audited)", "BLOCKED"), CHECK-DRAFT-GENERAL-BATCH-4 (drafted,
# checked), REV-12 (moving_observer_reads), the SPEC's a5 (the review owed of the general Lean).

PRL = "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/v1.2.0/"
GRL = "https://github.com/ChrisBergstromBeamish/lean-proofs/blob/gr-site-v2.26.0/"
GB4 = "../general-batch-4/codex_draft/GeneralBatch4.lean"
UP = "quarks/Quarks/Up/Flavour.lean"
FL = "Patterns/Analysis/Flavour.lean"
VAR = "Patterns/Analysis/Variation.lean"
SPE = "Patterns/Analysis/Spectra.lean"
RECT = "Pilot/R/Rect.lean"
CON = "Pilot/P/Constants.lean"

P_VER = '<span class="pill fixed">VERIFIED</span> under stated premises (claims page, audit LEAN-3)'
P_REP = '<span class="pill dr">REPAIR ROUND</span> faithful statement; re-audit pending (a5)'
P_PRO = '<span class="pill fixed">PROVED</span> public; review pending (a5)'
P_GB4 = '<span class="pill dr">DRAFTED, CHECKED</span> Codex draft, CHECK-DRAFT-GENERAL-BATCH-4; not yet in a Lean root'
P_SPC = '<span class="pill ow">SPECIFIC</span> an instance of a card to come; cited by no claim'
P_TOC = '<span class="pill ow">TO COME</span> card; not written'
P_DEF = '<span class="pill df">DEFINITION</span>'
P_GOAL = '<span class="pill ow">GOAL</span> stated, not proved'
P_REV = '<span class="pill fixed">PROVED</span> reviewed (REV-12: GENERAL, agree after R12-40)'
P_NP = '<span class="pill ow">NOT PUBLIC</span> patterns root only'
P_TOY = '<span class="pill ow">TOY</span> set aside (d2); carries nothing'

# (point, names shown, where: ("PRL"|"GRL"|"GB4"|"ROOT"|None, path, line), decl to verify, status, gap)
ROWS = [
    ("5.1", ["Pilot.Closed.F_WAVE_var"], ("PRL", RECT, 1028), "Pilot.Closed.F_WAVE_var", P_REP, "re-audit of the repair round (a5)"),
    ("5.1", ["flavourAction", "flavour_variation", "flavour_euler"], ("PRL", VAR, 1110), "flavour_variation", P_PRO,
     "states twice differentiable on all of ℝ²; the closed rectangle is <code>F_WAVE_var</code>'s"),
    ("5.1", ["c3 select_form_flavour"], None, None, P_TOC, "to state after <code>build-particle-overview</code> c2's derivation (n2)"),
    ("5.2", ["dirichlet_spectrum_interval_goal_closed"], ("PRL", "Pilot/MA/Closures.lean", 27),
     "dirichlet_spectrum_interval_goal_closed", P_PRO, "the claims page: whether the closure closes F.WAVE.spectrum is not yet checked (a5)"),
    ("5.2", ["flavour_modes_orthonormal"], ("PRL", SPE, 540), "flavour_modes_orthonormal", P_VER, "none"),
    ("5.2", ["free_equation", "wave_ends", "wave_energy_modal", "transform"], ("PRL", UP, 410), "wave_energy_modal", P_PRO,
     "re-point as \"Instance of\" <code>object-geometry</code> c4 (queue L2); lines 362, 381, 410, 454"),
    ("5.2", ["fixed_end_spectrum"], ("PRL", UP, 1010), "fixed_end_spectrum", P_PRO, "an instance of the closure above"),
    ("5.2", ["fixed_end_interval_spectrum", "fixed_end_interval_fields"], ("GB4", GB4, 338), "fixed_end_interval_spectrum", P_GB4,
     "c1 here is its K<sub>F</sub> instance; freeze, prover, placement, review (<code>object-geometry</code> a7)"),
    ("5.2", ["full_energy_transform_goal"], ("PRL", "Patterns/Finite/Targets.lean", 31), "full_energy_transform_goal", P_GOAL,
     "c1 (iv) = c4 (iii): part (a) pure mathematics (Codex), part (b) after T1"),
    ("5.3", ["Pilot.Closed.F_WAVE_modalE"], ("PRL", RECT, 1113), "Pilot.Closed.F_WAVE_modalE", P_REP, "re-audit (a5)"),
    ("5.3", ["flavour_energy_const"], ("PRL", VAR, 1313), "flavour_energy_const", P_PRO, "none"),
    ("5.3", ["flavour_period_iff", "shortest_return"], ("PRL", FL, 79), "flavour_period_iff", P_PRO,
     "on the quadrature carrier; the claims page's F.WAVE.return is BLOCKED at the state level: the bridge is c1 (iii)"),
    ("5.3", ["modal_totals_kept", "phase_evolution_keeps_summable_totals"], ("GB4", GB4, 67), "modal_totals_kept", P_GB4,
     "<code>object-geometry</code> c1; freeze and placement there"),
    ("5.4", ["F-1 (FL1 to FL4)"], None, None, P_DEF, "none"),
    ("5.5", ["c2 phase_safe_reading"], None, None, P_TOC, "T1 then Codex's draft (a1); F.WAVE.reading BLOCKED until then"),
    ("5.5", ["port_readout_inverse"], ("PRL", UP, 991), "port_readout_inverse", P_PRO, "none"),
    ("5.6", ["pure_wave_energy"], ("PRL", FL, 196), "pure_wave_energy", P_VER, "none"),
    ("5.6", ["every_index_every_reading", "least_energy"], ("PRL", UP, 579), "every_index_every_reading", P_PRO,
     "lines 579, 538; move to the general flavour file (H8)"),
    ("5.6", ["amplitude_scaling", "no_least_action"], ("PRL", UP, 1126), "amplitude_scaling", P_PRO, "lines 1126, 1132; move (H8)"),
    ("5.6", ["degree_one_least_energy", "interval_least_energy"], ("GB4", GB4, 478), "interval_least_energy", P_GB4,
     "<code>object-geometry</code> c4 (ii)"),
    ("5.7", ["single_line_constant"], ("PRL", FL, 278), "single_line_constant", P_VER, "none"),
    ("5.7", ["f1 tag_share_general"], None, None, P_TOC, "T1, then Codex's draft (a1); the claims page's F.PORT.cross, F.PORT.pair"),
    ("5.7", ["two_line_fringe", "two_line_witness", "balanced_products"], ("PRL", FL, 252), "two_line_fringe", P_SPC,
     "re-point as \"Instance of\" f1 (a6); lines 252, 202, 238"),
    ("5.8", ["reflection_sign"], ("PRL", FL, 358), "reflection_sign", P_PRO, "none"),
    ("5.8", ["Pilot.Closed.F_PORT_reflect"], ("PRL", RECT, 1143), "Pilot.Closed.F_PORT_reflect", P_REP,
     "re-audit (a5); its witness part (modes 1, 2) to f2"),
    ("5.8", ["f2 flavour_timing_invariant"], None, None, P_TOC, "T1, then Codex's draft (a1)"),
    ("5.8", ["phase_witness_constant", "reflection_reverses_witness"], ("PRL", FL, 338), "phase_witness_constant", P_SPC,
     "re-point to f2 (a6); lines 338, 364"),
    ("5.8", ["Reversal.flavour_phase", "flavour_signs_phase", "AntiParityDecide.flavour_pair_alternatives"],
     ("ROOT", "particle-patterns/ParticlePatterns/Reversal.lean", 194), "flavour_phase", P_NP + "; SPECIFIC",
     "re-point to f2 (a6); Reversal.lean lines 194, 216; AntiParityDecide.lean line 548"),
    ("5.9", ["closing_form", "candidate_cycles"], ("PRL", UP, 1153), "closing_form", P_PRO, "lines 1153, 1174; move (H8)"),
    ("5.9", ["Leaf.flavour_closing"], ("PRL", UP, 1359), "flavour_closing", P_DEF + " a leaf",
     "waits on K-F.1 and G<sub>F</sub> (n1; <code>object-granularity</code> c6)"),
    ("5.9", ["f_matched_ceiling"], ("PRL", "Patterns/Finite/Algebra.lean", 507), "f_matched_ceiling", P_VER, "none"),
    ("5.9", ["half_action_mode"], ("PRL", UP, 1141), "half_action_mode", P_TOY, "none"),
    ("5.10", ["port_transfer", "port_work", "port_energy_account", "unaddressed_mode"], ("PRL", UP, 903), "port_transfer", P_PRO,
     "lines 903, 884, 925, 968; move (H8)"),
    ("5.10", ["f3 profile_matrix_general"], None, None, P_TOC, "T1, then Codex's draft (a1)"),
    ("5.10", ["flavour_multiplication_matrix"], ("PRL", SPE, 672), "flavour_multiplication_matrix", P_SPC, "re-point to f3 (a6)"),
    ("5.10", ["neighbour_overlap", "constant_source", "drive_projection", "interaction_energy_integral", "drive_force"],
     ("PRL", UP, 633), "neighbour_overlap", P_SPC, "re-point to f3 (a6); lines 633, 801, 687, 713, 741"),
    ("5.11", ["clock_change_canonical"], ("GB4", GB4, 105), "clock_change_canonical", P_GB4, "<code>object-geometry</code> c1's instance"),
    ("5.11", ["clock_registration"], ("PRL", UP, 1186), "clock_registration", P_SPC.replace("an instance of a card to come", "one mode, an instance of c1 (ii)"),
     "queue L2 (register row CLOCK-REG)"),
    ("5.11", ["momentum_hamiltonian"], ("PRL", FL, 409), "momentum_hamiltonian", P_VER, "none"),
    ("5.11", ["carried_flavour_clock"], ("PRL", FL, 430), "carried_flavour_clock", P_VER,
     "its converse direction is owed (7.6); the clock half of MX-P05 is a2's"),
    ("5.11", ["Pilot.Closed.F_CLOCK_phase"], ("PRL", "Pilot/R/Algebra.lean", 409), "Pilot.Closed.F_CLOCK_phase", P_REP, "re-audit (a5)"),
    ("5.11", ["flight_phase", "flight_inverse", "flight_high_speed"], ("PRL", FL, 611), "flight_phase", P_VER,
     "lines 611, 626, 642; the own time is defined on the branch; F.CLOCK.timelike owed (7.6)"),
    ("5.11", ["moving_observer_reads"], ("GRL", "general-relativity/Proofs/General/Motion.lean", 592), "moving_observer_reads", P_REV, "none"),
    ("5.11", ["c4 carried_action_substitution", "c5 flavour_phase_read_by_observer"], None, None, P_TOC,
     "c4: T1, Codex (a1); c5: Claude, after DERIVE-NU-CLOCK (G2)"),
    ("5.12", ["Pilot.Unfixed.Constants.LF", "vF", "IF"], ("PRL", CON, 715), "LF", P_PRO, "lines 715, 720, 725; instances of <code>fits_shift</code> (line 151)"),
    ("5.12", ["Pilot.Fixes.Constants.LF_by_candidates", "vF_by_candidates", "IF_by_candidates"], ("PRL", CON, 1064), "LF_by_candidates",
     P_PRO, "lines 1064, 1096, 1128; re-point as \"Instance of\" <code>coord_fixed_of_combination</code> (a6)"),
    ("5.12", ["Pilot.Needed.Constants.cF_len", "cF_mode", "cF_energy"], ("PRL", CON, 1700), "cF_len", P_PRO,
     "lines 1700, 1704, 1708; re-point as \"Instance of\" <code>row_needed</code> (a6)"),
    ("5.12", ["coord_fixed_of_combination", "row_needed"], ("PRL", "Pilot/P/Lemmas.lean", 79), "coord_fixed_of_combination", P_PRO,
     "lines 79, 90; <code>lib-anchors</code>' (H4)"),
    ("5.12", ["f_successive_ranks", "f_frequency_row_same"], ("PRL", "Patterns/Finite/Ranks.lean", 99), "f_successive_ranks", P_VER,
     "lines 99, 108"),
    ("5.12", ["flavour_window_size"], ("PRL", "internal-wave-speed/InternalWaveSpeed/Dispersion.lean", 121), "flavour_window_size", P_PRO,
     "on the evaluated windows (IMPORT) and SPEED-C (HINT)"),
    ("5.14", ["registered_neutral_copy"], ("PRL", FL, 294), "registered_neutral_copy", P_PRO, "none"),
    ("5.14", ["Pilot.Closed.F_PORT_copy"], ("PRL", RECT, 1194), "Pilot.Closed.F_PORT_copy", P_REP, "re-audit (a5)"),
]

# Appendix D: the statements carried, character for character, from the public file at its tag.
# (where, path, line, label)
APPX_D = [
    ("PRL", RECT, 1017, "Pilot.Faithful.F_WAVE_var (the statement that Pilot.Closed.F_WAVE_var, line 1028, proves)"),
    ("PRL", "Patterns/Analysis/Targets.lean", 107, "dirichlet_spectrum_interval_goal (the goal that dirichlet_spectrum_interval_goal_closed proves)"),
    ("PRL", SPE, 540, "flavour_modes_orthonormal"),
    ("PRL", UP, 362, "free_equation"),
    ("PRL", UP, 381, "wave_ends"),
    ("PRL", UP, 410, "wave_energy_modal"),
    ("PRL", UP, 454, "transform"),
    ("PRL", RECT, 1095, "Pilot.Faithful.F_WAVE_modalE (proved by Pilot.Closed.F_WAVE_modalE, line 1113)"),
    ("PRL", VAR, 1313, "flavour_energy_const"),
    ("PRL", FL, 79, "flavour_period_iff"),
    ("PRL", FL, 161, "shortest_return"),
    ("PRL", FL, 196, "pure_wave_energy"),
    ("PRL", UP, 579, "every_index_every_reading"),
    ("PRL", UP, 538, "least_energy"),
    ("PRL", UP, 1126, "amplitude_scaling"),
    ("PRL", UP, 1132, "no_least_action"),
    ("PRL", FL, 278, "single_line_constant"),
    ("PRL", FL, 358, "reflection_sign"),
    ("PRL", UP, 1153, "closing_form"),
    ("PRL", UP, 1174, "candidate_cycles"),
    ("PRL", "Patterns/Finite/Algebra.lean", 507, "f_matched_ceiling"),
    ("PRL", UP, 903, "port_transfer"),
    ("PRL", UP, 925, "port_energy_account"),
    ("PRL", UP, 991, "port_readout_inverse"),
    ("PRL", UP, 1186, "clock_registration (one mode)"),
    ("PRL", FL, 409, "momentum_hamiltonian"),
    ("PRL", FL, 430, "carried_flavour_clock"),
    ("PRL", FL, 611, "flight_phase"),
    ("PRL", FL, 642, "flight_high_speed"),
    ("PRL", CON, 715, "Pilot.Unfixed.Constants.LF"),
    ("PRL", CON, 1064, "Pilot.Fixes.Constants.LF_by_candidates"),
    ("PRL", CON, 1700, "Pilot.Needed.Constants.cF_len"),
    ("PRL", "Patterns/Finite/Ranks.lean", 99, "f_successive_ranks"),
    ("PRL", FL, 294, "registered_neutral_copy"),
    ("GRL", "general-relativity/Proofs/General/Motion.lean", 592, "moving_observer_reads"),
]
