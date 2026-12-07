# PRE-PROOF-GATE-W2: the eight checks on 39 statements to WRITE

**State:** Sun Dec  6 16:43:05 PST 2026 (by `date`; the 2026 Laptop). Brief: `specs\PRE_PROOF_GATE.md` (read whole, with `PROOF_GATE.md`, `THEORY_STEP_BRIEFS.md` T0 and its standing additions, rules 7 to 14). Report only: no proof written; no Lean, page, SPEC, register or FROZEN file edited; nothing compiled (no scratch file was needed: every Mathlib name was settled by reading Mathlib's source); no sub-agents. Lean read in `LEAN\patterns\` and the gr root `LEAN\gemini\`, and the drafts under `docs\`. One card per statement written to `proof_cards\<row>_<name>.md` (msg_1463, the brief's last section). Tokens used: about 255,000.

**Scope.** (1) The WRITE rows of `reviews\MIN-CHAIN-BATCH-B.json` sorted by row number, the 34th to the 65th (R516 to R866, 32 rows). (2) R263 and R849 (batch A, gr root); the general forms of R190 and R565 (batch C); R217 and R748 (batch D). (3) R499, ONE-LINE by the limit V -> C.

## 1. Numbers

| Verdict | Statements |
|---|---|
| GO | 17 (R516, R517, R523, R525, R552, R553, R555, R589, R644, R773, R815, R263, R190, R565, R217, R748, R499) |
| HOLD | 17 (R524, R526, R551, R554, R572, R575, R581, R583, R585, R586, R592, R648, R723, R754, R771, R807, R849) |
| REWRITE | 5 (R630, R631, R732, R735, R866) |
| total | 39 |

| Check 7 | Statements |
|---|---|
| LIKELY | 17 (R516, R517, R525, R526, R581, R585, R630, R631, R732, R735, R815, R263, R190, R565, R217, R748, R499) |
| POSSIBLE | 15 (R523, R524, R552, R553, R554, R555, R589, R592, R644, R723, R754, R771, R773, R807, R866) |
| BLOCKED | 7 (R551, R572, R575, R583, R586, R648, R849) |

## 2. Every statement (checks 1 to 8: P = PASS, F = FAIL, H = HOLD)

| Row | Statement | Source | Size | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R516 | `receiver_circle_modes_general_vi` | B #34 | M | P | P | P | P | P | P | L | P | GO |
| R517 | `receiver_circle_modes_general_vii` | B #35 | S | P | P | P | P | P | P | L | P | GO |
| R523 | `uniform_turning_receiver` | B #36 | M | P | P | P | P | P | P | Po | P | GO |
| R524 | `registered_sector` | B #37 | S | P/H | P | P | P | P | P/H | Po | P | HOLD |
| R525 | `stationary_branch_exists` | B #38 | M | P | P | P | P | P | P | L | P | GO |
| R526 | `receiver_rows_from_forward` | B #39 | S | P/H | P | P | P | P | P/H | L | P | HOLD |
| R551 | `release_route_stops` | B #40 | L | P | P | P | P | P | P | B | P | HOLD |
| R552 | `one_body_det` | B #41 | M | P | P | P | P | P | P | Po | P | GO |
| R553 | `su2_characters_trivial` | B #42 | L | P | P | P | P | P | P | Po | P | GO |
| R554 | `exc_third_centre` | B #43 | M | P | P | P | P | P | H | Po | P | HOLD |
| R555 | `channel_filling` | B #44 | S | P | P | P | P | P | P | Po | P | GO |
| R572 | `wu_abstract_multiplet` | B #45 | L | P | P | P | P | P | P | B | P | HOLD |
| R575 | `change_of_frame_SL2C` | B #46 | L | P | P | P | P | P | P | B | P | HOLD |
| R581 | `mirror_lift` | B #47 | S | P | P | P | P | P | H | L | P | HOLD |
| R583 | `m1_spatial_stokes` | B #48 | L | P | P | P | P | P | P | B | P | HOLD |
| R585 | `rest_axes_transport` | B #49 | M | P/H | P | P | P | P | P/H | L | P | HOLD |
| R586 | `vector_reading_is_spin_multiple` | B #50 | L | P | P | P | P | P | P | B | P | HOLD |
| R589 | `joint_turn_axial_balance` | B #51 | S | P | P | P | P | P | P | Po | P | GO |
| R592 | `orbital_slope` | B #52 | M | P | P | P | P | P | H | Po | P | HOLD |
| R630 | `c3_b_prime_g_prime` | B #53 | S | P | P | P | F | P | P | L | P | REWRITE |
| R631 | `inertia_clause_every_direction` | B #54 | S | P | P | P | F | P | P | L | P | REWRITE |
| R644 | `whole_kept_not_each_mode` | B #55 | L | P | P | P | P | P | P | Po | P | GO |
| R648 | `a8_example_class` | B #56 | L | P | P | P | P | P | P | B | P | HOLD |
| R723 | `route_b_counter` | B #57 | M | P | P | P | P | P | H | Po | P | HOLD |
| R732 | `widen_coding` | B #58 | M | P | F | P | P | P | P | L | P | REWRITE |
| R735 | `sign_inversion_all` | B #59 | S | P | F | P | P | P | P | L | P | REWRITE |
| R754 | `pair_share_even` | B #60 | L | H | P | P | P | P | P | Po | P | HOLD |
| R771 | `census_on_admitted_image` | B #61 | S | P | P | P | P | P | H | Po | P | HOLD |
| R773 | `se_sum_bound` | B #62 | S | P | P | P | P | P | P | Po | P | GO |
| R807 | `spin_gap5` | B #63 | M | P | P | P | P | P | H | Po | P | HOLD |
| R815 | `store_pairing_bound_and_freedom` | B #64 | S | P | P | P | P | P | P | L | P | GO |
| R866 | `modes_decidable` | B #65 | S | P | P | P | P | P | P | Po | F | REWRITE |
| R263 | `joinedRods_det` | A (gr root) | S | P | P | P | P | P | P | L | P | GO |
| R849 | `still_amount_over_every_closed_surface` | A (gr root) | L | P | P | P | P | P | P | B | P | HOLD |
| R190 | `pairing_shift_across_occupied` | C (general form) | S | P | P | P | P | P | P | L | P | GO |
| R565 | `one_phase_on_any_clock` | C (general form) | S | P | P | P | P | P | P | L | P | GO |
| R217 | `least_step_in_closed_family` | D (general form) | S | P | P | P | P | P | P | L | P | GO |
| R748 | `off_image_no_signal` | D (general form) | S | P | P | P | P | P | P | L | P | GO |
| R499 | `flight_own_time_limit` | R499 (ONE-LINE by the limit) | S | P | P | P | P | P | P | L | P | GO |

Check 7: L = LIKELY, Po = POSSIBLE, B = BLOCKED. P/H: PASS for the clauses ready now, HOLD for the clause that waits. Each check's reason is in the JSON and in each card.

## 3. The HOLD list, grouped by what each waits on

**A Mathlib gap (BLOCKED)** (7)

- R551 `release_route_stops`: Mathlib gap: the representation theory of su(2) (relations, top vectors, decomposition of the tensor product).
- R572 `wu_abstract_multiplet`: Mathlib gap: Casimir operator and the projection theorem (or the decomposition of spin multiplets).
- R575 `change_of_frame_SL2C`: Mathlib gap: the cover of the changes of determinant one by SL(2,C) (SO(3) by SU(2)). Ready now: the direction 'every A in SL(2,C) acts as a change' may be written now (one line from Matrix.det_mul).
- R583 `m1_spatial_stokes`: Mathlib gap: Stokes with the surface term on integer chains of C^2 patches.
- R586 `vector_reading_is_spin_multiple`: Mathlib gap: a continuous one-parameter unitary group is t -> exp(tA).
- R648 `a8_example_class`: Mathlib gap: the transform of a measure on a sphere (for one member of the class). Ready now: the class statement, with the transform's property carried as a hypothesis on the measure.
- R849 `still_amount_over_every_closed_surface`: Mathlib gap: the divergence theorem on a region bounded by a closed surface (held by gr-compared-einsteins-definition c1). Ready now: the conditional form of SPEC gr-definition c1, with the divergence theorem on the region as a named hypothesis; it carries 3.5 (iv) with that hypothesis named until gr-compared-einsteins-definition c1 is proved.

**Its own derivation (T1): the statement or a clause of it is not yet written** (7)

- R524 `registered_sector`: the derivation T1 that states (iv) (torques at the held marks). Ready now: (i) to (iii) may be written now (SPEC: 'Freeze: (i) to (iii) yes').
- R526 `receiver_rows_from_forward`: the derivation T1 that states (iii). Ready now: (i), (ii) may be written now (SPEC e4: 'Freeze: (i), (ii) yes').
- R554 `exc_third_centre`: the statement (derivation T1): the class of a second orbital family about a third centre.
- R581 `mirror_lift`: the derivation T1 (the statement's definitions; the earlier page is a HINT until rebuilt).
- R585 `rest_axes_transport`: the a2 clause (clock rates that differ over the laboratory): its statement and derivation. Ready now: (i), (ii) on every path may be written now (SPEC M3: 'Freeze: yes').
- R592 `orbital_slope`: the derivation T1 at every speed (no statement on file).
- R723 `route_b_counter`: the derivation T1 of the whole class and of which members NUCLEON-ADD keeps.

**Another WRITE row first (list B rows 1 to 33), then T1** (2)

- R771 `census_on_admitted_image`: c1 (R501, INERTIA-ADMITTED) and T1 for N's exact form on the time return.
- R807 `spin_gap5`: R275 (list B rows 1 to 33) and the derivation of the identification S_a = Saxis.

**The author's word (held until all waves are built), then R475, R275 and T1** (1)

- R754 `pair_share_even`: the author's word (held until all waves are built); then R475 and R275 (list B rows 1 to 33) and T1.

## 4. The REWRITE list, with the form to write

- R630 `c3_b_prime_g_prime` (fails check 4): No new proof: (g') := (g) applied to kv' = 2 q0 - kv (one line, once (g) is placed); (b') := one HasFDerivAt.comp step at its place of use (or one line in C3's freeze).
- R631 `inertia_clause_every_direction` (fails check 4): No new proof: in the gr root, variable_every_direction plus the off totals (Finset.sum_add_distrib, hoff), one line; the line forms in scratch become its instances. A copy in the patterns root would be a duplicate (G2).
- R732 `widen_coding` (fails check 2): The register statement with 'the fifth share is the fifth row applied to r' replaced by 'for every i, share i is row i of the coding applied to r'; the rest as written (GO once restated).
- R735 `sign_inversion_all` (fails check 2): For every finite sets of rates and bins and every response K (any background, exposure L != 0): the readings determine the rates exactly when K's map is injective, and otherwise two different rates give the same readings; det K != 0 is the square instance.
- R866 `modes_decidable` (fails check 8): One decidable statement over the listed modes carrying each mode's exact verdict tuple and transfers (assess and transfer equal the listed values) and, as a second conjunct, that no entry is an alarm; then the 290 declarations are its members.

## 5. Findings that differ from the audit (each with its reason; nothing weakened)

- **R630:** the audit's proposed substitution for (g') (e -> -e) does not give (g'); the reflection kv -> 2 q0 - kv does, so (g') is ONE-LINE from C3 (g) (`signed_one_sided`, proved in scratch). (b') is one HasFDerivAt.comp step. REWRITE.
- **R644:** the audit names a Mathlib gap (the ball form of the divergence theorem). None is needed: Phi_v D extended by zero is smooth on the whole space, so Mathlib's box theorem on any box holding the ball applies with zero face terms (DERIVE-SHARE-M SM-3b already uses a box); whole-space integration by parts is a second route. GO, size L.
- **R631:** the every-direction form is `variable_every_direction` (gr root) plus the off totals: one line in the gr root. The patterns root does not require the gr root, so writing it there would duplicate a proof. REWRITE (place it in the gr root).
- **R866:** as registered it is weaker than the 290 declarations it would replace (each states the exact verdict tuple and transfers). REWRITE to carry the exact values.
- **R735:** 'det K != 0' assumes as many readings as rates; the general condition is an injective response. REWRITE.
- **R732:** one clause fixes an index ('the fifth share'); general: every share i. REWRITE (otherwise GO).
- **R589:** the a3 check against momentum's M-1 to M-5 is done here: none gives it; not ONE-LINE. GO.
- **R553:** an explicit 2 x 2 route (Euler form; each factor a commutator) fills the Mathlib gap inside the proof. GO, POSSIBLE.
- **R849:** HOLD on the gap; SPEC gr-definition c1 already allows the conditional form with the divergence theorem as a named hypothesis; whether to write that form now is the project manager's decision (it carries 3.5 (iv) only with the hypothesis named).
- **R499:** GO as the audit settled it, with one point told: the clause 'positive exactly when V^2 < C^2' rests, for V >= C, on Lean's convention sqrt x = 0 for x <= 0 (the own time is derived on |V| < C only); the card marks it; the pages' 'has' rests on the limit.
- **R263:** `heldMetric` carries the docstring 'in the grid'; the lemma is free of coordinates; the instance step should be stated in readings (the secondary axioms' note on the grid).

## 6. Premises carried as hypotheses (rule 7), and laws

Every GO statement is mathematics with its physical premises carried in its hypotheses. The labels that the claims they serve inherit, named so that no page reads them as derived: MX-P05 (IMPORT) and MX-P06 (UNTRACED) for R499; EX-P14 (UNTRACED) for R555; P13 (UNTRACED) for R581; A8 (UNTRACED) at the use of R217; I-store (UNTRACED) for R771; the readout premises A1, A2, M1, SINGLE (UNTRACED) for R754; the equation of motion of R565's left side (UNTRACED); AS-P11 (UNTRACED) at R732's instance; IS-JM (named) and DT-17 (at its use) for R589; his equation for empty space (IMPORT, comparison side) and (N) (OBSERVED) for R849; the census (OBSERVED, edition 5) for R771 and R866. Laws: none introduced by this run. Rule 8: R849 bears on general relativity's premise of one fixed number for every observer (the box form's docstring); nothing here weakens it.

## 7. Words

WORDS.md held. Nothing here states a relation between the internal spaces (msg_1446); the zero overlap of R524 is between mode harmonics of one space. Register keys (e.g. R499's) and Lean names are quoted as labels.
