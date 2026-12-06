# lean_rows.py: the Lean statements the page attr-mixing cites, one row each, with the file and line
# where each is declared (public: particle-reconstruction-lean-proofs at tag v1.2.0, or lean-proofs at
# gr-site-v2.26.0). Used by build.py (Section 5's table, Appendix D) and by check.py (the lines).
# Adapted from space-flavour's lean_rows.py (6 December 2026); that file is not changed.
# Statuses are read from the carriers' own records: the claims pages at v1.2.0
# (internal-spaces/Flavor/README.md and internal-spaces/Electric-Charge/README.md: "VERIFIED UNDER
# STATED PREMISES"; Pilot rows "VERIFIED (faithful statement, repair round; not yet re-audited)"), the
# writer's report reports/LEAN-2B_report.md at v1.2.0 ("certified"), and REV-12 for moving_observer_reads.

PRL = "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/v1.2.0/"
GRL = "https://github.com/ChrisBergstromBeamish/lean-proofs/blob/gr-site-v2.26.0/"
FL = "Patterns/Analysis/Flavour.lean"
ELE = "Patterns/Analysis/Electric.lean"
SPE = "Patterns/Analysis/Spectra.lean"
RECT = "Pilot/R/Rect.lean"
MOT = "general-relativity/Proofs/General/Motion.lean"

P_VER = '<span class="pill fixed">VERIFIED</span> under stated premises (claims page at v1.2.0, audit LEAN-3; certified in LEAN-2B)'
P_REP = '<span class="pill dr">REPAIR ROUND</span> faithful statement; re-audit pending (<code>space-flavour</code> a5)'
P_PRO = '<span class="pill fixed">PROVED</span> public; certified in the writer\'s report LEAN-2B; no independent review on file'
P_REV = '<span class="pill fixed">PROVED</span> reviewed (REV-12: GENERAL, agree after R12-40)'
P_SPC = '<span class="pill ow">SPECIFIC</span> an instance of a card to come; cited by no claim'
P_TOC = '<span class="pill ow">TO COME</span> card of this page; not written'
P_TSF = '<span class="pill ow">TO COME</span> card held by <code>space-flavour</code>; not written'

# (point, names shown, where: ("PRL"|"GRL"|None, path, line), decl to verify, status, gap)
ROWS = [
    ("5.1", ["flavour_period_iff", "shortest_return"], ("PRL", FL, 79), "flavour_period_iff", P_PRO,
     "on the quadratures under free evolution (line 161 for <code>shortest_return</code>); the bridge from every "
     "solution with both ends held is <code>space-flavour</code>'s c1 (iii), owed"),
    ("5.1", ["Pilot.Closed.F_WAVE_modalE"], ("PRL", RECT, 1113), "Pilot.Closed.F_WAVE_modalE", P_REP,
     "the re-audit of the repair round (<code>space-flavour</code> a5)"),
    ("5.1", ["single_line_constant"], ("PRL", FL, 278), "single_line_constant", P_VER, "none"),
    ("5.1", ["pure_wave_energy"], ("PRL", FL, 196), "pure_wave_energy", P_VER, "none (a step here: a pure mode at every energy)"),
    ("5.1", ["f1 tag_share_general"], None, None, P_TSF, "T1, T2, then Codex's draft from the card (<code>space-flavour</code> a1)"),
    ("5.1", ["two_line_fringe", "two_line_witness", "balanced_products"], ("PRL", FL, 252), "two_line_fringe", P_SPC,
     "re-point as \"Instance of\" f1 (a8); lines 252, 202, 238"),
    ("5.2", ["momentum_hamiltonian"], ("PRL", FL, 409), "momentum_hamiltonian", P_VER, "none"),
    ("5.2", ["carried_flavour_clock"], ("PRL", FL, 430), "carried_flavour_clock", P_VER,
     "the direction from MX-P06 to the own clock; the converse is owed at <code>space-flavour</code>; MX-P05's clock half is a2's"),
    ("5.2", ["flight_phase", "flight_high_speed"], ("PRL", FL, 611), "flight_phase", P_VER,
     "lines 611, 642; the own time is defined on the branch; <code>F.CLOCK.timelike</code> is owed at <code>space-flavour</code>"),
    ("5.2", ["moving_observer_reads"], ("GRL", MOT, 592), "moving_observer_reads", P_REV,
     "whether MX-P05's clock half is its instance: a2"),
    ("5.2", ["c4 carried_action_substitution", "c5 flavour_phase_read_by_observer"], None, None, P_TSF,
     "c4: T1, then Codex; c5: Claude, after DERIVE-NU-CLOCK (G2)"),
    ("5.3", ["flight_inverse"], ("PRL", FL, 626), "flight_inverse", P_VER,
     "with <code>flight_phase</code>'s second conjunct (C²p = VH) it gives dE<sub>*</sub>ω<sub>F</sub> = 2πC²p/Δℓ; no new proof (G2)"),
    ("5.4", ["oscillator_invariants"], ("PRL", ELE, 66), "oscillator_invariants", P_VER, "none"),
    ("5.4", ["evolveMode_invariants", "free_evolution_conserves"], ("PRL", ELE, 440), "evolveMode_invariants", P_VER,
     "lines 440, 456"),
    ("5.4", ["zero_reversal_rate"], ("PRL", FL, 677), "zero_reversal_rate", P_VER,
     "its first conjunct is <code>oscillator_invariants</code>' (G2: cite one); its second is a step of c1's EQP4 instance; held here with c1 (queue F2)"),
    ("5.4", ["c1 separable_motion_keeps_each_circulation"], None, None, P_TOC, "T1, T2, freeze, Codex's draft (a1, a6)"),
    ("5.4", ["c2 fixed_energy_path_to_partner"], None, None, P_TOC, "T1, T2, freeze, Codex's draft (a1, a6)"),
    ("5.4", ["c3 neutral_at_every_time_iff"], None, None, P_TOC,
     "T1, T2, freeze, Codex's draft (a1, a6); needed only while 2.5 carries its clause on one rate per mode (G7)"),
    ("5.5", ["c4 uniform_coupling_keeps_total"], None, None, P_TOC, "T1, T2, freeze, Codex's draft (a1, a6)"),
    ("5.5", ["two_mode_exchange", "two_mode_circulation_conserved"], ("PRL", FL, 758), "two_mode_exchange", P_SPC,
     "re-point as \"Instance of\" c4 (a8); lines 758, 780; the exchange at t = π is a toy (d2); "
     "<code>harmonic_classification</code> (line 699) is a step inside it (<code>Spectra.lean</code> line 30 states its first conjunct only)"),
    ("5.6", ["c5 odd_phase_difference"], None, None, P_TOC, "T1, T2, freeze, Codex's draft (a1, a6)"),
    ("5.6", ["c6 partner_and_exchange_table"], None, None, P_TOC,
     "(i), (ii): T1, T2, freeze, Codex's draft; (iii), G4's continued coordinate: Claude's derivation, not frozen"),
    ("5.6", ["c7 reverse_difference_identity"], None, None, P_TOC, "T1, T2, freeze, Codex's draft (a1, a6)"),
    ("5.6", ["f2 flavour_timing_invariant"], None, None, P_TSF, "T1, T2, then Codex's draft (<code>space-flavour</code> a1)"),
    ("5.6", ["reflection_sign"], ("PRL", FL, 358), "reflection_sign", P_PRO, "none"),
    ("5.6", ["phase_witness_constant", "reflection_reverses_witness"], ("PRL", FL, 338), "phase_witness_constant", P_SPC,
     "re-point to f2 (a8); lines 338, 364"),
    ("5.7", ["f3 profile_matrix_general"], None, None, P_TSF, "T1, T2, then Codex's draft (<code>space-flavour</code> a1)"),
]

# Appendix D: the statements carried, character for character, from the public file at its tag.
# (where, path, line, label)
APPX_D = [
    ("PRL", FL, 79, "flavour_period_iff"),
    ("PRL", FL, 161, "shortest_return"),
    ("PRL", RECT, 1095, "Pilot.Faithful.F_WAVE_modalE (the statement that Pilot.Closed.F_WAVE_modalE, line 1113, proves)"),
    ("PRL", FL, 278, "single_line_constant"),
    ("PRL", FL, 196, "pure_wave_energy"),
    ("PRL", FL, 409, "momentum_hamiltonian (inside the namespace CarriedAction, with a : CarriedAction r)"),
    ("PRL", FL, 430, "carried_flavour_clock"),
    ("PRL", FL, 611, "flight_phase"),
    ("PRL", FL, 626, "flight_inverse"),
    ("PRL", FL, 642, "flight_high_speed"),
    ("GRL", MOT, 592, "moving_observer_reads"),
    ("PRL", ELE, 66, "oscillator_invariants"),
    ("PRL", ELE, 440, "evolveMode_invariants"),
    ("PRL", ELE, 456, "free_evolution_conserves"),
    ("PRL", FL, 677, "zero_reversal_rate"),
    ("PRL", FL, 758, "two_mode_exchange (SPECIFIC)"),
    ("PRL", FL, 780, "two_mode_circulation_conserved (SPECIFIC)"),
    ("PRL", FL, 358, "reflection_sign"),
    ("PRL", FL, 338, "phase_witness_constant (SPECIFIC)"),
    ("PRL", FL, 364, "reflection_reverses_witness (SPECIFIC)"),
    ("PRL", FL, 252, "two_line_fringe (SPECIFIC)"),
]
