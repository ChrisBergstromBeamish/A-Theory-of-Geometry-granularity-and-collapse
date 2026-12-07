# MIN-CHAIN-BATCH-C · list C: the minimum-chain audit of 87 rows proved in scratch, in a call chain, or frozen (ROOT-L, holders attr-* to collapse-*)

**State:** DONE. Sunday 6 December 2026, the 2026 Laptop (times by `date`): started 15:53 PST, this file and its JSON written 16:13 PST. Report only, by reading: no Lean was written or compiled (no `lake`), no proof written, and no page, SPEC, register, ledger, FROZEN file or Lean root edited. No sub-agents. The JSON (`MIN-CHAIN-BATCH-C.json`, one object per row) and this file are written by `MIN-CHAIN-BATCH-C_work\compose_report.py` from one table of verdicts, so the two agree.

The list: key `C_ROOT-L_W_first_half` of `reviews\PROOF_BATCH_SPLIT.json`, 87 rows, by holder: attr-amount-of-energy 3, attr-antiparticle 2, attr-exclusion 10, attr-handedness 10, attr-magnetism 5, attr-standing-waves 3, collapse-fusion 7, collapse-minimum-step 47.

## 1. The decision

**Mostly on chain, with a small and definite surplus.** Of the 87 rows, **76 are ON CHAIN** (a stated claim of a built page needs each, and nothing on file carries it: place them), **9 are DUPLICATE** (a statement on file carries each at the same or greater strength by one substitution or one closing step: no proof of its own, the claim cites the carrier), **2 are SPECIFIC** (each a use case of a general form that costs one small statement, size S, to write), and **0 are NOT NEEDED**. So 11 of the 87 rows need no placement work of their own, and two general statements (S and S) replace two specific ones. Inside the ON CHAIN rows, 18 more named statements and 7 conjuncts are one-line consequences or instances of what the same rows place (section 7). No row needs new mathematics; the GAP inside R547, R546's determinant reading and R548's hypothesis wait on list B rows (section 8), and R542 takes its SU(2) data as hypotheses because Mathlib holds no SU(2) irreducibles.

## 2. The numbers

| Verdict | Rows | In the words of msg_1441 |
|---|---|---|
| ON CHAIN | 76 | ALREADY (proved, in scratch, in a call chain, or frozen): PLACE |
| DUPLICATE | 9 | ONE-LINE: no proof of its own |
| SPECIFIC | 2 | WRITE the general form (S each), then the specific statement is ONE-LINE |
| NOT NEEDED | 0 | |
| WAITS | 0 | (premises named on the Collapse list are flags in section 9; no verdict waits) |

By holder:

| Holder | ON CHAIN | DUPLICATE | SPECIFIC |
|---|---|---|---|
| attr-amount-of-energy | 3 | 0 | 0 |
| attr-antiparticle | 2 | 0 | 0 |
| attr-exclusion | 10 | 0 | 0 |
| attr-handedness | 9 | 0 | 1 |
| attr-magnetism | 5 | 0 | 0 |
| attr-standing-waves | 3 | 0 | 0 |
| collapse-fusion | 5 | 2 | 0 |
| collapse-minimum-step | 39 | 7 | 1 |

Statements to place in the ON CHAIN rows: 92 public, 9 private steps (section 4). Roots: every row ROOT-L except R574 (ROOT-G, with row 50).

## 3. The WRITE list (general forms only; both replace a specific statement)

| Row | The general statement, in one line | Root | Calls | Size |
|---|---|---|---|---|
| R190 | for every packet, every x, t and every displacement y whose inner product with almost every occupied wave vector is zero: pairing (x + y) t = pairing x t | ROOT-L (MinimumScale, beside the frozen cores) | nothing new: its proof is the step `hshift` inside `two_lengths_of_flat` (the definition of the pairing, `integral_congr_ae`, `share_eq_zero_of_b`) | S (an extraction) |
| R565 | for every index type ι, every continuous clock rate q, every real ω, every u₀ : ι → ℂ and every history u : ℝ → ι → ℂ: (u 0 = u₀ and every component obeys u′ = −iω q u) exactly when u t = exp(−iω ∫₀ᵗ q)·u₀ at every t | ROOT-L (the handedness card, general-batch-3) | Mathlib as now: `Continuous.integral_hasStrictDerivAt`, `HasDerivAt.cexp`, `is_const_of_deriv_eq_zero` | S (`Fin 2` widened to every index type; the proof is componentwise and unchanged) |

No Mathlib gap blocks either. Each specific statement then becomes a one-line application: `parallel_pairing_shift` (and the first conjunct of `two_lengths_of_flat`) of the first, the doublet's `one_phase_on_any_clock` of the second.

## 4. The PLACE list (the ON CHAIN rows)

| Row | Key | Place | Private steps | The claims checked |
|---|---|---|---|---|
| R142 | FRZ:between_iff_of_cos | `between_iff_of_cos` |  | collapse-minimum-step 3.6 GC-2 (b): 'exactly, when Θ takes every real value, it holds at η exactly when η < 1/2' |
| R143 | FRZ:between_not_nearest | `between_not_nearest` | `pass_translate` | collapse-minimum-step 3.6 GC-2 (b): configurations with a step that is not least meet 'nothing between' and fail NEAREST |
| R144 | FRZ:between_of_cos | `between_of_cos` |  | collapse-minimum-step 3.6 GC-2 (b): 'it holds at every passing step for every 0 ≤ η < 1/2'; step of R142 and R143 |
| R147 | FRZ:boost_d_le | `boost_d_le` |  | collapse-minimum-step 3.2 (ii): d′ ≤ k·d for every step, in every real inner-product space; with boost_inverse the lower half; object-granularity OGR22 |
| R149 | FRZ:boost_inverse | `boost_inverse` |  | collapse-minimum-step 3.2 (ii) (the motion statements) and 3.3 (vii); the step that carries boost_d_ge, boostStep_back and the converse of db_iff_rest_momentum_zero |
| R150 | FRZ:boost_light_along | `boost_light_along` |  | collapse-minimum-step 3.2 (ii): every step of light along the motion is read d/k; 3.4 (iv): read below every positive length |
| R151 | FRZ:boost_phase | `boost_phase` |  | collapse-minimum-step 3.2 (ii): every phase the same number; carries boost_interval; step of pairing_boost |
| R152 | FRZ:boost_pure_time | `boost_pure_time` |  | collapse-minimum-step 3.2 (ii): every pure-time step is read k·d, its time part γ\|t\| (the upper end reached) |
| R153 | FRZ:boost_to_pure_space | `boost_to_pure_space` |  | collapse-minimum-step 3.4 (iv): exactly √\|s²\| for the observer moving along a step with s² > 0; object-granularity OGR24 |
| R154 | FRZ:boost_to_pure_time | `boost_to_pure_time` |  | collapse-minimum-step 3.4 (iv): exactly √\|s²\| for the observer moving along a step with s² < 0; object-granularity OGR24 |
| R155 | FRZ:boundary_group_db | `boundary_group_db` |  | collapse-minimum-step 3.3 (vi): every mode on the causal boundary of a complete packet of finitely many modes, on POS, carries DB |
| R156 | FRZ:c3x_invariant_kept_iff | `c3x_invariant_kept_iff` |  | attr-amount-of-energy C3-X (f″): the exact class, 'some c keeps it exactly when \|k_i X\| ≥ q X', for every δ |
| R161 | FRZ:d_ge_sqrt_interval | `d_ge_sqrt_interval` |  | collapse-minimum-step 3.4 (iv): every reading of a step is at least √\|s²\| (every normed group); object-granularity OGR24 |
| R162 | FRZ:db_preserved | `db_preserved` |  | collapse-minimum-step 3.3 (iii): DB in one reading is DB in every reading at the place; step of db_iff_rest_momentum_zero |
| R163 | FRZ:doppler_factor | `doppler_factor` |  | collapse-minimum-step 3.2: k = γ(1 + \|β\|) = γ + √(γ² − 1) and k·γ(1 − \|β\|) = 1; carries carrier_doppler by substitution |
| R164 | FRZ:every_reader_nonneg_iff_inside | `every_reader_nonneg_iff_inside` |  | collapse-minimum-step 3.3 (iii): every reader at the place reads a frequency that is not negative exactly when CB-INSIDE holds (the hand-back's candidate insight 1, R057) |
| R171 | FRZ:least_step_motion | `least_step_motion` | `least_under_comparison` | collapse-minimum-step 3.2 (ii): the least combined steps of two readings within k either way, on equal shares; called by least_step_motion_on_db (R640) |
| R172 | FRZ:least_step_units | `least_step_units` |  | collapse-minimum-step 3.2 (i): the least combined step the same number between platforms; object-granularity OGR22 |
| R177 | FRZ:nearest_consistent | `nearest_consistent` |  | collapse-minimum-step 3.6 GC-3: the route's hypotheses allow NEAREST |
| R180 | FRZ:not_nearest_iff | `not_nearest_iff` |  | collapse-minimum-step 3.6 GC-2's class, exactly (the iff on A8 at every k) |
| R188 | FRZ:pairing_boost | `pairing_boost` |  | collapse-minimum-step 3.2 (ii) ('on equal shares (least_step_motion, with pairing_boost)'); step of least_step_motion; object-granularity OGR22 |
| R193 | FRZ:reader_freq_pos | `reader_freq_pos` |  | collapse-minimum-step 3.3 (iii): under CB-INSIDE with ω_j > 0 every reader's frequency is positive; step of share_every_motion_iff and least_step_motion_on_db |
| R194 | FRZ:retime_pairing | `retime_pairing` |  | collapse-minimum-step 3.2 (i): the pairing the same number for observers on platforms; step of least_step_units; object-granularity OGR22 |
| R195 | FRZ:retime_readInside | `retime_readInside` |  | collapse-minimum-step 3.2 (i): CB-INSIDE the same condition with the comparison speed C/Γ |
| R196 | FRZ:retime_time_floor | `retime_time_floor` |  | collapse-minimum-step 3.2 (i): the pure-time floors Γ times between platforms; object-granularity OGR22 |
| R197 | FRZ:route_hypotheses_not_nearest | `route_hypotheses_not_nearest` |  | collapse-minimum-step 3.6 GC-2: the route's hypotheses do not give NEAREST |
| R198 | FRZ:share_every_motion_iff | `share_every_motion_iff` |  | collapse-minimum-step 3.3 (iii): each mode keeps its action for every reader at the place exactly on DB |
| R199 | FRZ:share_one_motion_iff | `share_one_motion_iff` |  | collapse-minimum-step 3.3 (iii): for one motion, a′ = a exactly when β⟨n, p − a k⟩ = 0; step of share_every_motion_iff |
| R200 | FRZ:share_quotient_form | `share_quotient_form` |  | collapse-minimum-step 3.3 (iii): the displayed formula a′ − a = −⟨v, p − a k⟩/(ω − ⟨v, k⟩), exactly |
| R203 | FRZ:translate_pairing | `translate_pairing` |  | collapse-minimum-step 3.6 GC-2 (b): A3's translate of a packet has the same pairing |
| R205 | FRZ:two_lengths_of_flat | `two_lengths_of_flat` |  | collapse-minimum-step 3.6 GC-2: class K-c (wave vectors all with zero inner product with one direction u ≠ 0, P∥ included) |
| R206 | FRZ:two_lengths_of_interior | `two_lengths_of_interior` |  | collapse-minimum-step 3.6 GC-2: class K-a (a step where \|A\| < η strictly) |
| R207 | FRZ:two_lengths_of_unbounded | `two_lengths_of_unbounded` |  | collapse-minimum-step 3.6 GC-2: class K-b (a passing set that is not bounded) |
| R208 | FRZ:units_change_step | `units_change_step` |  | collapse-minimum-step 3.2 (i): combined length and interval the same with C/Γ; with C held, d_P between min(1, Γ)d and max(1, Γ)d, the same exactly when Γ = 1 (W = 0); object-granularity OGR22 |
| R209 | FRZ:whole_kept_per_read_velocity | `whole_kept_per_read_velocity` |  | collapse-minimum-step 3.3 (vi): SM-3a, DB for every mode whose read velocity no other mode shares |
| R210 | FRZ:zero_interval_passing | `zero_interval_passing` |  | collapse-minimum-step 3.4 (iv): no least step common to every observer (the general counterexample on P∥); object-granularity OGR24 |
| R211 | GC4II | `bounded_form_no_floor`, `form_floor_iff`, `form_cap_iff` | `form_energy_bound` | collapse-minimum-step 3.6 GC-4 (ii) and 3.7 (ii): a floor in time exactly with a top frequency or a cap; card c6 |
| R216 | KEEP-UNIQUE | `keep_iff_unique` |  | collapse-fusion 3.1 (d): Keep is the particles coming out as they went in (keep_iff_unique cited 3 times) |
| R224 | NO-OUTCOME | `no_outcome_without_totals` | `face_support` | collapse-fusion 2.4 / 3.4 (ii); geometry-baryon-constraints 3.8; bsm-new-particles (no support for charge- or baryon-changing outcomes; stability) |
| R239 | PHASE-SOURCES | `phase_sources` |  | collapse-fusion 3.1 (d): σ read on the modes; the coverage premises of FU-3 (phase_sources cited 3 times) |
| R252 | SPLIT-CURVED | `split_share_curved` |  | collapse-fusion 2.5 / 3.5 and its block on general relativity; unify-weak 3.2 (b), 3.4 (iv) |
| R255 | SURVIVAL | `survival_product`, `channel_shares` |  | collapse-fusion 2.6 / 3.6; force-weak-overlap 2.5 / 3.5 (a); unify-weak 3.2 (c), 3.4 (ii); particle-muon C8; particle-tau C8; particle-w C4, C5; particle-z C6; particle-higgs C8, C9 |
| R422 | TURN-ACTION | `AttrStandingWaves.turn_action_general` |  | attr-standing-waves C3: one trip's action is 2π times the reading on every isometric turn |
| R423 | TRIPPHASE-NOT-IMPLIED | `AttrStandingWaves.tripPhase_not_implied_general` |  | attr-standing-waves C2: the trip's phase is load bearing on every turn; space-charge 3.7 (SCH14, stated in words there) |
| R425 | TURNING-CONST | `change_requires_collapse` |  | attr-standing-waves C6: between collapses the reading does not change; a change needs a collapse and is whole; space-spin 3.7 (SSP24, stated in words there) |
| R540 | EXC-C1 | `AttrExclusion.slot_symmetric_commutes` |  | attr-exclusion C2 (i) to (iii) |
| R541 | EXC-C2 | `AttrExclusion.class_volumes_add` |  | attr-exclusion C2 (iv) |
| R542 | EXC-C3 | `AttrExclusion.invariant_pair_sign` |  | attr-exclusion C3, and C4's vector |
| R543 | EXC-C4 | `AttrExclusion.kind_character` |  | attr-exclusion C4, and C1's verdict through E5 |
| R544 | EXC-C5 | `AttrExclusion.block_exchange_sign` |  | attr-exclusion C4 (bound wholes) |
| R545 | EXC-C6 | `AttrExclusion.antisymmetric_repeated_zero` |  | attr-exclusion C5: exclusion for every N in every basis; the pair norm |
| R546 | EXC-C7 | `AttrExclusion.repeated_state_lift` |  | attr-exclusion C5: repeated occupation |
| R547 | EXC-C8 | `AttrExclusion.release_route_stops (all but (ii′))` |  | attr-exclusion C8 and the stop named in 7.2 |
| R548 | EXC-C9 | `AttrExclusion.filled_family` |  | attr-exclusion C7: the filled family |
| R549 | EXC-C11 | `AttrExclusion.two_port_share` |  | attr-exclusion C9 (on EX-P11, UNTRACED) |
| R563 | HAN-EXP-INVOLUTION | `exp_involution` |  | attr-handedness C4 (c): the boost actions written out; C5a; the standing-waves document's spin turn (C-K_S) |
| R564 | HANDED-READING | `handed_reading` |  | attr-handedness C1, C2 |
| R566 | TWO-BOOST-ACTIONS | `two_boost_actions` |  | attr-handedness C4 (c), (d) |
| R567 | K2-OVERTAKE | `K2_overtake_reverses, as conjunct (iii) of two_boost_actions (H2)` |  | attr-handedness C4 (e), C8; the characteristic H4 of the definition |
| R568 | BOOSTED-SHARES | `boosted_norm_eigen (C5 (i))`, `family_rigidity (C5 (ii))`, `boosted_shares (iii), (iv)` |  | attr-handedness C5, C8 |
| R569 | TIME-LIFTS | `time_lifts_general` |  | attr-handedness C7; replaces HAND-1's time_lifts and continued_step (SPECIFIC, k = ±i) |
| R570 | MIRROR-FORM-GENERAL | `mirror_form_general` |  | attr-handedness C6 (every spin, every set of bins) |
| R571 | WU-POLARIZATION | `wu_from_polarization` |  | attr-handedness C5: Wu's coefficient equals the electron's polarization, for every n ≥ 2 doublets (every J = n/2 ≥ 1) |
| R574 | TURN-ANGLE-EVERY-DIRECTION | `turn_angle_every_direction (in row 50's file, with row 50)` |  | attr-handedness C4 (a): the angle of the turn, with its sense (2.4) |
| R582 | P7-CENTRE-FORCE | `path_comparison_centre_force`, `calibrated_momentum_rate`, `m1_gauge`, `uniform_drive_impulse`, `path_angle_loop` |  | attr-magnetism C3: the force on a moving charge on the P7 class, at every speed; gauge, impulse, loop |
| R587 | JOINT-READINGS | `independently_preparable_joint_readings` |  | attr-magnetism C5: the bound pq (four joint states for a second two-valued label); the exports' zero slopes |
| R588 | SAMPLED-READOUT | `sampled_readout_general`, `sampled_pair_moments` |  | attr-magnetism C6: one whole charge wave read unevenly; the two hadron equations on P9 |
| R590 | SUSCEPTIBILITY | `susceptibility_identity`, `susceptibility_signs` |  | attr-magnetism C8: a specimen's response, both signs |
| R591 | CURL-NO-SOURCE | `curl_has_no_source` |  | attr-magnetism C9: no magnetic source on P7 with a regular global a |
| R613 | ANTI-C1 | `Anti.continued_readings_general` |  | attr-antiparticle C3 (3.3) and, through it, the readings of C4 (3.4) |
| R614 | ANTI-C3 | `Anti.modal_room_general` |  | attr-antiparticle C10 (3.10), C11 (3.11); geometry-baryon-constraints 3.5, 3.10: room decides nothing |
| R627 | AOE-C1 | `rest_invariant_superadditive` |  | attr-amount-of-energy C8 (b); particle-photon C2, C3, C11; particle-gluon C4; particle-higgs C7, C8 (through photon_empty's key inequality); bsm-new-particles |
| R629 | AOE-C3 | `centre_momentum_every_clock (a)`, `whole_energy (b)`, `ratio_dichotomy (e)`, `positive_first_order with positive_one_sided′, same_derivative_at_touch′ (f)`, `signed_one_sided (g)` | `internal_legendre`, `cq_hasFDerivAt (c)`, `positive_one_sided`, `same_derivative_at_touch` | attr-amount-of-energy 3.3 (b), (d), (e), (f); card C3 (N entries, N clocks, every direction, every velocity below C, entries of any sign) |
| R639 | SPACE-FLOOR-INSIDE | `space_floor_needs_inside`, `space_floor_needs_inside_class` |  | collapse-minimum-step 3.6 GC-1 (a): the space part of the floor needs CB-INSIDE, per packet and per class |
| R640 | LEAST-STEP-ON-DB | `least_step_motion_on_db` | `shares_of_actions` | collapse-minimum-step 3.2 (ii) and 3.3 (viii): the moving observer's own least step within k on DB, with no equal-shares hypothesis |
| R641 | DB-REST-MOMENTUM | `db_iff_rest_momentum_zero` |  | collapse-minimum-step 3.3 (vii): DB exactly when the reader that reads the wave vector as zero reads the momentum as zero |

## 5. The DUPLICATE list (no proof of their own)

| Row | Key | Carried by (at the same or greater strength) | The claims checked |
|---|---|---|---|
| R132 | DECAY-TOTALS | collapse_keeps_of_conservation (ROOT-L, CollapseFromObservation/ConservationAxiom.lean:90) composed with sum_daughterTotal (TotalsKept.lean:201): decay_totals_of_conservation is that one term already (daughter_balance is sum_daughterTotal.trans); collision_total's totals conjunct is face_condition_of_conservation (ConservationAxiom.lean:80) through supported_family_total, a substitution; QuarkUp.branchTotals is the same step written on every state type (its proof is the hypotheses applied) | collapse-fusion 2.4 / 3.4 and the title's 'Keeps Every Conserved Total of the Incoming Wave'; geometry-baryon-constraints 3.7; unify-strong 2.5 / 3.5; unify-weak 3.4 (iii); quark-up 3.8; pattern-charge 2.3, 3.5; particle-muon C8, E4; particle-tau C10; particle-w, particle-z C5; particle-higgs C5. Each page cites decay_totals_of_conservation or collapse_keeps_of_conservation (read on the built pages) |
| R145 | FRZ:boostStep_back | boost_inverse (R149) at β := −β (γ²(1 − (−β)²) = γ²(1 − β²)), (x, u) := (s.1, c·s.2), through boostStep's definition and c·(u/c) = u | collapse-minimum-step 3.2 (ii) (a step inside least_step_motion only); object-granularity OGR22 |
| R146 | FRZ:boost_d_ge | boost_d_le (R147) at −β on the read step (bx, bu), rewritten by boost_inverse (R149); its scratch proof is that call | collapse-minimum-step 3.2 (ii): d/k ≤ d′ (the lower half of 'd/k ≤ d′ ≤ k·d'); object-granularity OGR22 |
| R148 | FRZ:boost_interval | boost_phase (R151) at (k, w) := (x, u) with real_inner_self_eq_norm_sq: the kept bilinear form gives its quadratic form | collapse-minimum-step 3.2 (ii): 'The interval ... the same number'; object-granularity OGR22 |
| R157 | FRZ:carrier_doppler | doppler_factor (R163) at γ := Γ, β := √(1 − Γ⁻²) (so \|β\| = β), its hypothesis γ²(1 − β²) = 1 by Real.sq_sqrt and field_simp | collapse-minimum-step 3.2 (iii): k_W = exp(\|W\|/C²) + √(exp(2\|W\|/C²) − 1); object-granularity OGR22 |
| R178 | FRZ:nearest_forced_iff | not_nearest_iff (R180) with both sides negated (lt_or_gt_of_ne): the same proposition; its scratch proof is that call | collapse-minimum-step 3.6 GC-2's class: where the route's hypotheses force NEAREST |
| R192 | FRZ:read_step_motion | boost_d_le (R147) with boost_d_ge (R146, itself boost_d_le with boost_inverse) at E := Space, u := c·t, through d_boostStep; least_step_motion may keep the name as that application | collapse-minimum-step 3.2 (ii): d/k ≤ d′ ≤ k·d for every step; object-granularity OGR22 |
| R253 | STABLE-PARENT | D-1 survival_product (R255) with D-2 for any set no_outcome_without_totals (R224) at A the separating options and the parent the fused daughter: stable_parent is survival_product's second conjunct applied to stable_of_no_separating_option (one term already); stable_iff_no_separating_option is D-2's second conjunct (one term already); product_survival is the SPEC's 'Substitution ... (SPEC 3.7: no card)', a call chain of those with Fus σ and Complete read off its hypotheses joined and sound | collapse-fusion 2.7 / 3.7 and the title's 'Lasts as the Decay Document's Survival Law Gives' (stable_parent, product_survival cited) |
| R643 | COMPLEX-CLOCK | Mathlib's arithmetic of fractions in ℂ: each of its three conjuncts is one field_simp (its scratch proof is exactly that); the page states 3.5 (iii) in words with that carrier | collapse-minimum-step 3.5 (iii): where F < 0 the action, C·t and the interval stay real and the same while the time part and the energy are imaginary |

Each claim these rows served keeps its carrier at full strength; a page may keep the name as a one-line application. Six of them are frozen statements of SO-READ and c4 (R145, R146, R148, R157, R178, R192): the page's own hand-back marked `boostStep_back` and `boost_d_ge` STEP; this audit finds those two, and four more, carried outright by a statement on file.

## 6. The SPECIFIC list

| Row | Key | The specific statement | General form | Status of the general form |
|---|---|---|---|---|
| R190 | FRZ:parallel_pairing_shift | every wave vector along one direction n, a displacement across n | for every packet, every x, t and every displacement y whose inner product with almost every occupied wave vector is zero: pairing (x + y) t = pairing x t | WRITE (S): proved inline, as the step hshift inside two_lengths_of_flat (R205), not stated alone; extract it once as a private step, and parallel_pairing_shift (wave vectors along n, y across n) and two_lengths_of_flat's first conjunct become its instances |
| R565 | ONE-PHASE-ANY-CLOCK | the history of one doublet, `u : ℝ → Fin 2 → ℂ` | for every index type ι, every continuous clock rate q, every real ω, every u₀ : ι → ℂ and every history u : ℝ → ι → ℂ: (u 0 = u₀ and every component obeys u′ = −iω q u) exactly when u t = exp(−iω ∫₀ᵗ q)·u₀ at every t | WRITE (S): the statement fixes Fin 2 (the doublet) where its proof is componentwise and holds for every number of components (PROOF_GATE G3, the number test); replace Fin 2 by ι, the proof unchanged; the doublet's statement is its instance |

Both go to the author as the gate asks (point 6): each is specific only in a type or a class that its own proof does not use; neither is a worked example or a toy calculation.

## 7. Inside the ON CHAIN rows: names and conjuncts with no proof of their own

| Row | Finding |
|---|---|
| R142 | its ← half calls between_of_cos; the 1/2 is produced by the mathematics (G3 passes) |
| R143 | a call chain of between_of_cos, pass_translate and the NEAREST step; pass_translate is not frozen (NOT MERGED in Round3_GCCore) and is one line from translate_pairing: a private step |
| R149 | three users: stays a public step |
| R156 | once placed, the placed c3x_f_sharp and c3x_f_fails_below are its corollaries, and f_needs_lower_bound (δ = −5, SPECIFIC) its instance (the hand-back's audit) |
| R162 | the homogeneity of the change at a place; no statement on file gives it (bx, bu are not defined as a linear map) |
| R171 | least_under_comparison (order) is not frozen (NOT MERGED in Round3_StepObsCore): a private step; read_step_motion and boostStep_back enter as one-line applications (R192, R145) |
| R199 | a short corollary of the frozen share_split_identity (R376, ALREADY): div_eq_iff, the identity, mul_eq_zero with γ ≠ 0 |
| R200 | a short corollary of share_split_identity (R376) divided by the reader's frequency |
| R205 | its first conjunct (every translate along u passes) is its content; its second conjunct is two_lengths_of_unbounded (R207) applied to the unbounded passing set that the first gives |
| R205 | its inline step hshift is the general form of R190's parallel_pairing_shift |
| R210 | exists_unit_across (three distance coordinates, the allowed case; NOT MERGED) is its private step; with R190's general form it calls the extracted step |
| R211 | form_top_floor: DUPLICATE: the placed pure_time_band (FROZEN row 57, TK-1) at ωlo := 0, ωhi := ωmax through OfForm (its scratch proof is that call via the copy pure_time_top); form_floor_iff's ← half then calls pure_time_band |
| R211 | bounded_form_no_floor is stronger than the contrapositive of form_floor_iff's → half (an explicit packet, any c, positive energy); both are stated on the page |
| R216 | general: every relation σ between any two types; its coverage hypotheses hin, hout stay UNTRACED as the page says |
| R224 | fusion_totals_test: the instance A := Fus ∘ σ, one term already; no proof of its own |
| R224 | stable_of_no_separating_option and stable_iff_no_separating_option (decay draft): the instances A := the separating options, one term each (they serve R253 and R787) |
| R239 | its first conjunct rests on the library's mode_persistence / no_mode_emptied (TotalsKept.lean:268, :258); the rest is the hypotheses read off |
| R252 | fusion_reweight: split_share_curved with T := the fusion options, one term already; no proof of its own |
| R252 | the public odds_gt_flat_iff (ROOT-G, Proofs/Odds/CurvedOdds.lean:198) is the one-option case T = {i} of split_share_curved's third conjunct: the set form is the general one |
| R255 | collision_channels: substitution of survival_product, channel_shares and partition_channels (its own docstring: 'no new proof'); no proof of its own |
| R255 | constant_channels, constant_share: instances of channel_shares and survival_product; the library's Decay.survival_attempts is constant_share (Decay.lean:850) |
| R422 | wave_on_isometric_turn: turn_action_general's third conjunct put into standing_wave_test, a two-line term (hand-back STEP); no proof of its own |
| R422 | turn_action_general's first conjunct is Mathlib's hasDerivAt_exp_smul_const′ applied; its content is the two integral conjuncts |
| R423 | replaces the SPECIFIC tripPhase_not_implied (J = 1/2, s = 1), which leaves the documents (gate point 9) |
| R425 | the draft's turning_const_of_whole: DUPLICATE of the placed C4, Patterns.Spaces.turning_const_of_whole on PureMath.eq_of_isPreconnected_of_mem_zmultiples (Patterns/Math/SpaceChargeMath.lean:23); its 'one integer' form is one line from it on a nonempty K (and from Mathlib's IsPreconnected.eqOn_const_of_mapsTo, as the draft does): one home, the placed one (correction K5) |
| R425 | change_requires_collapse: its first conjunct is ⟨n − m, ring⟩; its second calls C4 on uIcc a b (at s = 0 both ends are zero, a one-line case): a short corollary |
| R540 | its last conjunct is a call of E1 pair_exchange (patterns root, reviewed): cite it, no second proof (DUPLICATE in part, by design) |
| R542 | the SU(2) representation data are hypotheses: Mathlib holds no SU(2) irreducibles (a Mathlib gap, not a step of this row) |
| R544 | its third conjunct (a nonzero map that carries the central turns forces (−1)^P = Π(−1)^{p_i}) is an instance of R474 TURN-SIGNS (list B): one home; its proof is the scalar step smul_left_injective with map_smul |
| R545 | conjunct (iii), the pair norm ‖Π−(a⊗b)‖² = (1 − \|⟨a, b⟩\|²)/2, is the case η = 1 of the norm identity two_port_share (R549) proves (its step 'formula'), and the case N = 2 of det[⟨a_i, a_k⟩]/N!, which no claim needs (flag S4): DUPLICATE in part; one home, two_port_share's identity |
| R546 | its determinant clause is read as the antisymmetric wave's occupation only through R552 ONE-BODY-DET (list B) |
| R547 | (ii′) is a GAP: it waits on the lemma coupling, R551 EXC-COUPLING (list B, MATH); the rest is proved |
| R547 | its last conjunct (no map from a space where the central turn is −1 that carries the central turn) is an instance of R474 TURN-SIGNS (list B): one home |
| R548 | the SU(2) character fact is a hypothesis: R553 EXC-U1-CHAR (list B) |
| R549 | its norm identity carries R545's pair-norm conjunct |
| R563 | every complex Banach algebra; used by two_boost_actions, boosted_shares, wu_from_polarization and K2_overtake_reverses |
| R564 | handed_orientations: its (ii) at det R = ±1 (hand-back DUPLICATE); no proof of its own |
| R567 | only in the check's local scratch (check_general_batch_3/k_block.lean); a call chain of two_boost_actions (ii) (W = 1), axisExp_add, exp_involution and the sign of u†((−n)·σ)u: no new mathematics |
| R568 | boosted_shares (i), (ii): DUPLICATE of boosted_norm_eigen and family_rigidity (the check's D1: clause (i) stated alone at its whole class); boost_norm: DUPLICATE of boosted_norm_eigen (a narrower class) |
| R568 | boosted_norm_false_at_zero, boosted_norm_first_form_iff_unit: UNUSED by any claim (hand-back) |
| R570 | HAND-1's mirror_form becomes its instance at Λ = {±1} (DUPLICATE once placed) |
| R571 | the abstract-multiplet form is R572 WU-ABSTRACT (list B, a GAP); this realization already carries C5 for every J ≥ 1, so list B may find R572 NOT NEEDED unless a claim names the abstract multiplet |
| R571 | wu_five (J = 5) is SPECIFIC, a worked example waiting for the author's yes (hand-back) |
| R574 | every real inner-product space, every κ > 0, every linearly independent pair; frozen in words, its Lean text proposed and proved in scratch (PROVE-ROW-50 section 5, prove_row50/Row50Angle.lean); placed with row 50 (R573, list A) in the gemini root |
| R582 | gauge_kinetic_impulse: DUPLICATE: one line from m1_gauge (integral_congr), as the hand-back says |
| R582 | scalar_comparison_force: SPECIFIC (a = 0) of path_comparison_centre_force: becomes that call |
| R582 | m1_spatial_stokes (the surface form, a GAP) is R583 M1-STOKES, list B |
| R587 | uncoupled_spin_slope: DUPLICATE: Mathlib's deriv_const after the split; no proof of its own |
| R591 | its cyclic identity holds in n distance coordinates; div curl in three (the allowed case) |
| R613 | plane_test, diagonal_test: its SPECIFIC instances; two_squares: DUPLICATE (C1 at one real coordinate); partial_rotation: DUPLICATE pending (hand-back) |
| R614 | every type W (wider than the card's finite W); roster_room (the 41 listed rows) is its SPECIFIC instance, a constraint check |
| R627 | every real inner-product space, every finite index; (ii) is the reverse triangle inequality of the rest invariant, not on Mathlib |
| R627 | aligned_counterclass: C1 (iii) by substitution (hand-back DUPLICATE); balanced_test, aligned_test: the card's tests, carry nothing |
| R629 | positive_dichotomy is ratio_dichotomy's instance (hand-back DUPLICATE); no proof of its own |
| R629 | C3-T (two_clock_readings, inertia_reading_iff, two_clock_positive) is a separate card, an instance of C3 by substitution with its algebra (its OPEN_PROOFS row); not this row |
| R629 | (b′) and (g′) are in no scratch: R630 AOE-C3-BG, list B |
| R639 | each a call chain of packet_scaling (placed, FROZEN row 56; the copied L3 no_space_floor_without_inside is its instance at λ_t = 1, d = 1, t = 0) and ms25_strict (MinimumScale/LeastStep.lean:71) |
| R639 | space_part_needs_inside: DUPLICATE: packet_scaling's instance at λ_t = 1, d = 1 (the page says so); no proof of its own |
| R640 | a call chain of share_split_identity, reader_freq_pos, shares_of_actions (one simp: equal actions give equal shares) and least_step_motion |
| R641 | short: db_preserved one way, boost_inverse the other |

Named statements here that need no proof of their own (18): `fusion_totals_test`, `fusion_reweight`, `collision_channels`, `constant_channels`, `constant_share`, `form_top_floor`, `space_part_needs_inside`, `wave_on_isometric_turn`, the draft's `turning_const_of_whole`, `handed_orientations`, `boost_norm`, `gauge_kinetic_impulse`, `scalar_comparison_force`, `uncoupled_spin_slope`, `positive_dichotomy`, `aligned_counterclass`, `two_squares`, HAND-1's `mirror_form`. Conjuncts (7): R540's last, R544's third, R545's third, R547's last, `boosted_shares` (i) and (ii), R205's second.

## 8. For the other lists and the project manager

- **One home for the central-turn sign.** R544's third conjunct and R547's last are instances of R474 TURN-SIGNS (list B): when list B writes R474 in general, both become its one-line instances; until then they stand as proved.
- **List B rows my rows wait on, for a part only:** R551 EXC-COUPLING (R547 (ii′), the GAP); R552 ONE-BODY-DET (R546's determinant reading); R553 EXC-U1-CHAR (R548's hypothesis); R583 M1-STOKES (only the surface form of R582's loop clause); R630 AOE-C3-BG (R629's (b′), (g′)); R572 WU-ABSTRACT: R571 already carries C5 for every J ≥ 1 on n = 2J doublets, so list B may find R572 NOT NEEDED unless a claim names the abstract multiplet.
- **R574's root is ROOT-G**: its Lean text lives in row 50's file (R573, list A), placed in the gemini root; the split read ROOT-L from its holder.
- **Stale register notes:** 19 frozen rows of collapse-minimum-step still carry "no page of the fifteen waits on it (its holder's page is not built yet)"; the page is built (wave 4) and cites each. For the next register pass.
- **Not merged, used as private steps:** `pass_translate` (one line from `translate_pairing`), `least_under_comparison`, `exists_unit_across`: the frozen statements that call them place them as private steps (PROOF_BATCH_NOTES' first item marks them NOT MERGED in their cores).
- **The public `odds_gt_flat_iff`** (ROOT-G, `Proofs/Odds/CurvedOdds.lean:198`) is the one-option case of R252's `split_share_curved`; the set form is the general one.
- **R588:** its draft imports `Quarks.Up.Electric` for definitions; the general electric module comes before its placement (a placement task, not a proof).

## 9. Premises named on the Collapse list (flags; no verdict waits)

- R132 is named under the Collapse list's question 4 (ROLLS-OCCUR at the wave that collapses). Its Lean takes `RollsOccurAt` as a hypothesis, and its carrier on file takes the same hypothesis, so the verdict (DUPLICATE) does not wait; the physical reading does, as the page says.
- R224 and R253 take ChanceMerge, ChanceNonneg, ChanceCertain (question 1) and `RollsOccurAt` (question 4) as hypotheses, and OCCUPY for their converses; ledger C32 lists R224 and R255. The verdicts do not wait.
- Nothing in list C waits on an observation for its Lean.

## 10. How each verdict was reached

1. The row's register entry (`plan\OPEN_PROOFS_REGISTER.json`: statement, state, Lean names, serves, note) and, for the 43 frozen rows, its statement in `freeze_cores\Round3_StepObsCore.lean`, `Round3_ShareMCore.lean`, `Round3_GCCore.lean` and FROZEN.json row 201.
2. The waiting pages: each Lean name searched in the built page's text (every name of every row is cited on its holder's page; the names of R423, R425 and R629 are stated in words on space-charge, space-spin and particle-higgs), and the claim it carries read in the page's Section 3 (collapse-minimum-step 3.1 to 3.8 read whole) or in the hand-back's claim table.
3. The hand-backs' Lean audits (collapse-minimum-step, attr-standing-waves, attr-exclusion, attr-handedness, attr-magnetism, attr-antiparticle, attr-amount-of-energy; collapse-fusion's claim table, which has no audit) were taken as input and checked against the Lean.
4. The Lean, by reading: the scratch files (`fix_derive_step_obs\StepObs.lean`, `scripts_share_m\ShareM.lean`, `derive_gc\DeriveGC.lean`, `fix_drafts_3\Drafts\CollapseDecay.lean`, `fix_fusion_a1\CollapseFusion.lean`, `Drafts\AttrStandingWaves.lean`, `Drafts\AttrExclusion.lean`, `fix_drafts_6\GeneralBatch3.lean`, `check_general_batch_3\k_block.lean`, `fix_c3_8f\DeriveEnergyC3Scratch.lean`, `PROVE-ROW-50.md` section 5), with a light call graph of each file; and the library statements a carrier was sought in (ROOT-L: `ConservationAxiom.lean`, `TotalsKept.lean`, `Decay.lean`, `Momentum.lean`, `OddsJoin.lean`, `MinimumScale\LeastStep.lean`, `Round2\GranularityTheGrain.lean`, `Math\SpaceChargeMath.lean`, `Spaces\Common.lean`; ROOT-G: `Proofs\SR\FromConservation.lean`, `General\Motion.lean`, `Odds\CurvedOdds.lean`). No general boost map with its invariants is on file in either root, so the boost identities of SO-READ that are not one line from each other are ON CHAIN.
5. The vocabulary: ON CHAIN = a stated claim needs it and nothing on file carries it (carrier or step); DUPLICATE = a statement on file (frozen, placed, scratch, public, or Mathlib) carries it at the same or greater strength alone, by one substitution, a negation of both sides, or one closing step; SPECIFIC = it fixes a type, a value or a class that its claim's mathematics does not need, and a general form exists or costs a small statement. A short corollary of several steps over a statement on file stays ON CHAIN (noted "short").

## 11. Nothing weakened; laws and imports

Every claim of every page keeps a carrier at least as strong as its sentence: each DUPLICATE names a carrier at the same or greater strength, and each SPECIFIC row's general form contains it. Laws and imports: none added; this audit derives no physics, and every premise keeps the label its page gives it. Nothing here says whether any two internal spaces pair to zero.

## 12. Token use

About 215 000 tokens of the 350 000 budget (an estimate from the context in use at the end of the run).
