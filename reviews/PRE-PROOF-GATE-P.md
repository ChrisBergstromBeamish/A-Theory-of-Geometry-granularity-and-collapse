# PRE-PROOF-GATE-P · the four checks for every statement the minimum-chain audit marked to PLACE

**State:** DONE. Sunday 6 December 2026, 16:37 PST (by `date`), the 2026 Laptop. Report only, by reading and by script: no proof written, no Lean compiled or edited, and no page, SPEC, register, ledger or FROZEN file edited. No sub-agents. This file and `PRE-PROOF-GATE-P.json` (one object per statement) are written by one script from one table of readings, so the two agree. Brief: `specs\PRE_PROOF_GATE.md` (read whole), `PROOF_GATE.md`, `PHYSICS_RULES.md` rules 7 to 14.

**The statements.** Every statement the minimum-chain audit marked to PLACE: list A (25 rows and the general form `crossing_of_negative_derivative`, the gr root), list B (the 11 ALREADY rows, 15 named statements), list C (76 rows: 92 public statements and 9 private steps), list D (82 entries). 224 statements in all, 11 of them private steps (list C's 9 and list D's two marked `(step)`).

## 1. The decision

**220 PLACE, 2 HOLD, 2 REWRITE.** Every PLACE statement has an independent check of its proof on file (named per statement in section 6), is general in its class under G3 and G4, carries a claim the audit found on the chain, and carries every premise that touches an open question of the author's as a hypothesis of its own. The two HOLDs are row 50 and its angle (one check owed, named). The two REWRITEs are two statements of `attr-exclusion` whose text fixes a case the number test does not pass (one conjunct, and one apparatus value); their proofs stay on file.

## 2. The numbers

| Root | PLACE | HOLD | REWRITE | All |
|---|---|---|---|---|
| ROOT-G (the gr root, gemini) | 25 | 2 | 0 | 27 |
| ROOT-L (the patterns root) | 191 | 0 | 2 | 193 |
| root pending (R213: SPEC H4; R226: the author's B10) | 4 | 0 | 0 | 4 |
| **All** | **220** | **2** | **2** | **224** |

| List | PLACE | HOLD | REWRITE |
|---|---|---|---|
| A_ROOT-G | 25 | 1 | 0 |
| B_ROOT-L_MATH (the 11 ALREADY rows) | 15 | 0 | 0 |
| C_ROOT-L_W_first_half | 98 | 1 | 2 |
| D_ROOT-L_W_second_half_and_particles | 82 | 0 | 0 |

By check: A (checked) PASS 222, HOLD 2; B (general) PASS 222, FAIL 2; C (on the chain) PASS 224; D (questions answered) PASS 224.

## 3. The HOLD list (what each waits on)

| # | Row | Statement | Waits on |
|---|---|---|---|
| 23 | R573 | `change_of_frame_every_direction` | Owed: an independent check of PROVE-ROW-50's proof (TR\reviews\PROVE-ROW-50.md; prove_row50, the theorem 133 lines, its file 1111 lines). FROZEN.json: state 'proved'; its check field (CHECK-DERIVE-HAND-C4) read the earlier text, which DIFFERS from the frozen one. Name the check: CHECK-PROVE-ROW-50. |
| 114 | R574 | `turn_angle_every_direction (in row 50's file, with row 50)` | Owed: the same independent check (CHECK-PROVE-ROW-50) of prove_row50\Row50Angle.lean (PROVE-ROW-50 section 5); no check file names it. Its Lean text is proposed, frozen in words only: it is frozen with row 50. |

**The check owed, by name: CHECK-PROVE-ROW-50**, an independent check of `TR\reviews\PROVE-ROW-50.md`'s proof of `change_of_frame_every_direction` (row 50, as frozen) and of `turn_angle_every_direction` (`prove_row50\Row50Angle.lean`, whose Lean text is then frozen with row 50). No other statement of the 224 owes a check.

## 4. The REWRITE list (the form to write)

| # | Row | Statement | Why (check B) | The form |
|---|---|---|---|---|
| 99 | R545 | `AttrExclusion.antisymmetric_repeated_zero` | Conjunct (iii) is the pair norm ‖Π−(a⊗b)‖² = (1 − |⟨a,b⟩|²)/2: the case N = 2 (two slots) of ‖Π−(a₁⊗…⊗a_N)‖² = det[⟨a_i, a_k⟩]/N!, which the check recomputed at N = 2, 3, 4 (CHECK-DRAFT-ATTR-EXCLUSION row 1, gate note S4: the number test). Conjuncts (i) and (ii) are general (every N, every space). | Place conjuncts (i) and (ii) only (every N slots, every space). Conjunct (iii), the pair norm, leaves: its content is two_port_share's norm identity at η = 1 (R549's step 'formula'), and its general form is ‖Π−(a₁⊗…⊗a_N)‖² = det[⟨a_i, a_k⟩]/N! for every N (not on file; the checker's S4; no claim names it today). The specific pair case goes to the author (gate point 6). |
| 103 | R549 | `AttrExclusion.two_port_share` | The mixer hypothesis fixes the balanced port amplitude c = 1/√2 (EX-P11: 'the balanced mixer', UNTRACED) and two inputs on two ports: a chosen value of the apparatus, which the number test does not pass. The check read it G 'on EX-P11'; this gate reads the hypothesis itself as the specific case. | The general form: the same two readings for every lossless two-port mixer (every transmission share; the balanced EX-P11 mixer its instance), and for N inputs on N ports if a claim needs more than the pair. Until the author decides, the specific mixer case goes to him (gate point 6); its proof on file stays, and once the general form is placed this statement becomes its instance. |

Both are specific cases, so both go to the author before anything is written (PROOF_GATE point 6); neither is a worked example or a toy calculation. **Nothing is weakened (rule 9):** both proofs stay on file at full strength; what changes is only that neither goes into the root as a general statement while it fixes a case. The page claims they serve (`attr-exclusion` C5's pair norm, C9's two readings) keep their proofs on file; they wait for the author's word on the case, or for the general forms named.

## 5. Flags that change no verdict (for the project manager)

- **The checker's own statements** (the proof's only reader is the checker who wrote it, compiled there; the placement verification, hash, compile and axioms, is their second reading): `crossing_of_negative_derivative` (CHECK-DERIVE-MEETING-CLASS; also the deriver's), `K2_overtake_reverses` (CHECK-DRAFT-GENERAL-BATCH-3, k_block.lean), `trip_readings` (CHECK-COLOUR-C6), `c3x_invariant_kept_iff` and `reach_levelset_continuation` (CHECK-FREEZE-ROUND3-A's own tests), `boosted_norm_eigen` and `lineChart_injective` (the checkers' K1 and K4, carried word for word by FIX-DRAFTS-6 and FIX-DRAFTS-7). `ratio_dichotomy` and `signed_one_sided` (CHECK-DERIVE-ENERGY-C3's own) were recompiled by CHECK-FREEZE-ROUND2.
- **`circle_form_pairing`** (R119): its second conjunct (the cosine profiles) is the check's D6, written by FIX-DRAFTS-7 (N3) as one call of the checked `circle_profiles_any_phase`; no checker has read its compiled text. Counted as checked (the check asked for it and its proof is one call of a checked statement).
- **`reverse_difference_fourier`** (R606 (iii)): general in N (every N ≥ 3, every Ω ≠ 0), a witness for an existential claim; the table is one chosen table per N. The class form PROOF_GATE 5a prefers (every table with a nonzero imaginary product at two distinct rates) would follow from `reverse_difference_identity`; listed, not a REWRITE.
- **R165, R183** (`family_turn_ge_linear`, `orbit_turn_ge_linear_sub_RM`): general as mathematics; their reading as turns is specific in the arrangement, flagged B-1 and told to the author (FROZEN.json).
- **Conjunct or part placements** (restrictions of statements on file, no new proof): R130 (i) only; R671 OE-3 (iii) only; R672 `clock_map` only; R547 all but (ii′) (a `sorry` on the inner lemma `coupling`, R551, list B); R567 as conjunct (iii) of `two_boost_actions` once H2 is in the SPEC; R168 and R184 each carry one conjunct that is Mathlib's `IsPreconnected.intermediate_value₂` (keep as its one-line proof or drop).
- **One placement, two rows:** list D's R269 `space_floor_needs_inside (call chain)` is list C's R639 `space_floor_needs_inside`: counted in both lists, placed once.
- **Roots pending:** R213 (three call chains: SPEC H4 decides one file over both roots, or ROOT-L with a copy of `grain_sites` (ii)); R226 `odds_join_iff_filtered` (the author's B10). No proof waits.
- **Not frozen yet** (freeze, then place): the eleven Document 5 statements (freeze round 4), `crossing_of_negative_derivative` (in place of R185 and R186), R236, R671, R672, and the drafts of lists B to D that FROZEN.json does not hold.
- **Placement order and text:** R588 imports `Quarks.Up.Electric` for definitions (the general electric module first); R241's core still shows `hZc` (the Lean writer proves the FROZEN.json text); R220 and R238 are restated on c2's class and PairingData's FACTOR instance before their freeze; R229 re-freezes after its restatement on F-2's definitions; R604's D7 replacement of the Z_C clauses is left for the next edition (FIX-DRAFTS-6 N11; the named-input form on file is the more general).
- **Premises on the Collapse list carried as hypotheses (check D, allowed):** R224 (ChanceMerge, ChanceNonneg, ChanceCertain: question 1; RollsOccurAt: question 4; OCCUPY for the converse), R787 (A3, ROLLS-OCCUR, OCCUPY, the chance premises), R797 (A3, ROLLS-OCCUR), R226 (the three chance premises), R573 (hSR1 to hvel; FRAME-CONVERSE, question 18, is a separate row). UNTRACED premises carried as named hypotheses: EX-P11 (R549), P14(b) (R571), P7 (R582), P1 to P6 and P9 (R588), P07, P09, P10, P02, AS-P11 (R604), FACTOR (R238), KILL-CS as `hkill` (R167), the coverage premises (R216, R239), the SU(2) data (R542, R548). None waits on an answer.

## 6. Per statement

A: the check file(s) of its proof (`TR` = theory_repo). B: G3, G4. C: the audit's verdict (re-confirmed where a note stands). D: the hypotheses that carry open premises. The JSON holds the full reasons, the claim each serves and the placement file.

| # | List | Row | Statement | Root, file | A checked | B general | C on chain | D questions | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| 1 | A | R121 | `at_once_at_N_clock_rates` | ROOT-G, Proofs/General/AtOnce.lean (beside at_once_from_energy) | PASS: CHECK-DERIVE-THEOREM-A-N.md, FIX-DERIVE-THEOREM-A-N_HANDBACK.md | PASS | PASS (note) | PASS | **PLACE** |
| 2 | A | R122 | `energy_part_iff_affine` | ROOT-G, Document 5's general file | PASS: CHECK-DERIVE-MOMENTUM-UNITS.md, FIX-DERIVE-MOMENTUM-UNITS_HANDBACK.md | PASS | PASS | PASS | **PLACE** |
| 3 | A | R123 | `free_iff_lamb` | ROOT-G, Document 5's general file | PASS: CHECK-DERIVE-FREE-FAMILY.md | PASS | PASS | PASS | **PLACE** |
| 4 | A | R124 | `kept_along_every_event_direction_iff` | ROOT-G, Document 5's general file | PASS: CHECK-DERIVE-THEOREM-T-FAMILIES.md, FIX-DERIVE-THEOREM-T-FAMILIES_HANDBACK.md | PASS | PASS | PASS | **PLACE** |
| 5 | A | R125 | `kept_along_every_place_direction_iff` | ROOT-G, Document 5's general file | PASS: CHECK-DERIVE-THEOREM-T-FAMILIES.md, FIX-DERIVE-THEOREM-T-FAMILIES_HANDBACK.md | PASS | PASS | PASS | **PLACE** |
| 6 | A | R126 | `member_leaves_compact` | ROOT-G, Document 5's general file | PASS: CHECK-DERIVE-FREE-FAMILY.md | PASS | PASS | PASS | **PLACE** |
| 7 | A | R127 | `momentum_map_from_push` | ROOT-G, Document 5's general file | PASS: CHECK-DERIVE-MOMENTUM-UNITS.md, FIX-DERIVE-MOMENTUM-UNITS_HANDBACK.md | PASS | PASS | PASS | **PLACE** |
| 8 | A | R128 | `no_energy_factor_at_crossing` | ROOT-G, Document 5's general file | PASS: CHECK-DERIVE-FREE-FAMILY.md | PASS | PASS | PASS | **PLACE** |
| 9 | A | R129 | `reading_as_covector` | ROOT-G, Document 5's general file | PASS: CHECK-DERIVE-MOMENTUM-UNITS.md, FIX-DERIVE-MOMENTUM-UNITS_HANDBACK.md | PASS | PASS | PASS | **PLACE** |
| 10 | A | R130 | `regridding_keeps_balance_iff` | ROOT-G, Document 5's general file | PASS: CHECK-DERIVE-MOMENTUM-UNITS.md, FIX-DERIVE-MOMENTUM-UNITS_HANDBACK.md | PASS | PASS (note) | PASS | **PLACE** |
| 11 | A | R131 | `shared_time_one_energy_factor` | ROOT-G, Document 5's general file | PASS: CHECK-DERIVE-FREE-FAMILY.md | PASS | PASS | PASS | **PLACE** |
| 12 | A | R165 | `family_turn_ge_linear` | ROOT-G, beside Proofs/General/RulersAll.lean | PASS: CHECK-FREEZE-ROUND3-B.md, CHECK-DERIVE-RB-SLOPE.md | PASS | PASS (note) | PASS | **PLACE** |
| 13 | A | R166 | `inside_sets_same_iff` | ROOT-G, the general file of RE-1 (proposed Proofs/General/RainbowEdge.lean) | PASS: CHECK-DERIVE-RAINBOW-EDGE.md, CHECK-FREEZE-ROUND3-B.md | PASS | PASS | PASS | **PLACE** |
| 14 | A | R168 | `join_of_own_surface_and_registration_edge` | ROOT-G, beside Proofs/General/CausalBoundary.lean | PASS: CHECK-DERIVE-JOIN.md, CHECK-FREEZE-ROUND3-B.md | PASS | PASS (note) | PASS | **PLACE** |
| 15 | A | R173 | `level_where_share_rises_of_unbounded` | ROOT-G, proposed Proofs/General/MeetingClass.lean | PASS: CHECK-DERIVE-MEETING-CLASS.md, CHECK-FREEZE-ROUND3-B.md | PASS | PASS | PASS | **PLACE** |
| 16 | A | R174 | `meets_at_finite_own_time` | ROOT-G, proposed Proofs/General/MeetingClass.lean | PASS: CHECK-DERIVE-MEETING-CLASS.md, CHECK-FREEZE-ROUND3-B.md | PASS | PASS | PASS | **PLACE** |
| 17 | A | R176 | `meets_before_zero` | ROOT-G, proposed Proofs/General/MeetingClass.lean | PASS: CHECK-DERIVE-MEETING-CLASS.md, CHECK-FREEZE-ROUND3-B.md | PASS | PASS | PASS | **PLACE** |
| 18 | A | R183 | `orbit_turn_ge_linear_sub_RM` | ROOT-G, beside Proofs/General/RulersAll.lean | PASS: CHECK-FREEZE-ROUND3-B.md, CHECK-DERIVE-RB-SLOPE.md | PASS | PASS | PASS | **PLACE** |
| 19 | A | R184 | `own_surface_along_quantum_path` | ROOT-G, proposed Proofs/General/RainbowEdge.lean | PASS: CHECK-DERIVE-RAINBOW-EDGE.md, CHECK-FREEZE-ROUND3-B.md | PASS | PASS (note) | PASS | **PLACE** |
| 20 | A | R187 | `own_surfaces_same_iff` | ROOT-G, proposed Proofs/General/RainbowEdge.lean | PASS: CHECK-DERIVE-RAINBOW-EDGE.md, CHECK-FREEZE-ROUND3-B.md | PASS | PASS | PASS | **PLACE** |
| 21 | A | R191 | `passage_time` | ROOT-G, proposed Proofs/General/MeetingClass.lean | PASS: CHECK-DERIVE-MEETING-CLASS.md, CHECK-FREEZE-ROUND3-B.md | PASS | PASS | PASS | **PLACE** |
| 22 | A | R236 | `decomposition_on_stretch` | ROOT-G, beside Proofs/General/Beyond.lean | PASS: CHECK-DERIVE-OWN-SURFACE-GENERAL.md, FIX-DERIVE-OWN-SURFACE-GENERAL_HANDBACK.md | PASS | PASS | PASS | **PLACE** |
| 23 | A | R573 | `change_of_frame_every_direction` | ROOT-G (the gemini root, as the register names it) | HOLD: none | PASS | PASS | PASS (hyp.) | **HOLD** |
| 24 | A | R671 | `boundary_from_total_overlap` | ROOT-G, beside Proofs/General/CausalBoundary.lean | PASS: CHECK-OVERLAP-EDGE.md | PASS | PASS (note) | PASS | **PLACE** |
| 25 | A | R672 | `clock_map` | ROOT-G, a general file beside Proofs/General/CausalBoundary.lean | PASS: CHECK-EDGE-CLOCK.md | PASS | PASS (note) | PASS | **PLACE** |
| 26 | A | R185/R186 (general form) | `crossing_of_negative_derivative` | ROOT-G, proposed Proofs/General/MeetingClass.lean | PASS: CHECK-DERIVE-MEETING-CLASS.md, CHECK-FREEZE-ROUND3-B.md | PASS | PASS | PASS | **PLACE** |
| 27 | B | R463 | `modal_spectrum_realizable` | ROOT-L, space-charge (general-batch-2)'s module (Lean on file: GeneralBatch2.lean) | PASS: CHECK-DRAFT-GENERAL-BATCH-2.md | PASS | PASS | PASS | **PLACE** |
| 28 | B | R599 | `separable_motion_keeps_each_circulation` | ROOT-L, attr-mixing (general-batch-3)'s module (Lean on file: GeneralBatch3.lean) | PASS: CHECK-DRAFT-GENERAL-BATCH-3.md, FIX-DRAFTS-6_HANDBACK.md | PASS | PASS | PASS | **PLACE** |
| 29 | B | R600 | `fixed_energy_path_to_partner` | ROOT-L, attr-mixing (general-batch-3)'s module (Lean on file: GeneralBatch3.lean) | PASS: CHECK-DRAFT-GENERAL-BATCH-3.md | PASS | PASS | PASS | **PLACE** |
| 30 | B | R601 | `neutral_at_every_time_iff` | ROOT-L, attr-mixing (general-batch-3)'s module (Lean on file: GeneralBatch3.lean) | PASS: CHECK-DRAFT-GENERAL-BATCH-3.md | PASS | PASS | PASS (hyp.) | **PLACE** |
| 31 | B | R602 | `uniform_coupling_keeps_total` | ROOT-L, attr-mixing (general-batch-3)'s module (Lean on file: GeneralBatch3.lean) | PASS: CHECK-DRAFT-GENERAL-BATCH-3.md | PASS | PASS | PASS | **PLACE** |
| 32 | B | R603 | `odd_phase_difference` | ROOT-L, attr-mixing (general-batch-3)'s module (Lean on file: GeneralBatch3.lean) | PASS: CHECK-DRAFT-GENERAL-BATCH-3.md | PASS | PASS | PASS | **PLACE** |
| 33 | B | R604 | `partner_and_exchange_table` | ROOT-L, attr-mixing (general-batch-3)'s module (Lean on file: GeneralBatch3.lean) | PASS: CHECK-DRAFT-GENERAL-BATCH-3.md, FIX-DRAFTS-6_HANDBACK.md | PASS | PASS (note) | PASS (hyp.) | **PLACE** |
| 34 | B | R606 | `reverse_difference_identity` | ROOT-L, attr-mixing (general-batch-3)'s module (Lean on file: GeneralBatch3.lean) | PASS: CHECK-DRAFT-GENERAL-BATCH-3.md | PASS | PASS (note) | PASS | **PLACE** |
| 35 | B | R606 | `reverse_difference_two_modes` | ROOT-L, attr-mixing (general-batch-3)'s module (Lean on file: GeneralBatch3.lean) | PASS: CHECK-DRAFT-GENERAL-BATCH-3.md | PASS | PASS (note) | PASS | **PLACE** |
| 36 | B | R606 | `reverse_difference_fourier` | ROOT-L, attr-mixing (general-batch-3)'s module (Lean on file: GeneralBatch3.lean) | PASS: CHECK-DRAFT-GENERAL-BATCH-3.md | PASS | PASS (note) | PASS | **PLACE** |
| 37 | B | R763 | `placements_agree_without_index_reading` | ROOT-L, pattern-flavour (pattern-colour's PatternMath)'s module (Lean on file: PatternMath.lean) | PASS: CHECK-DRAFT-PATTERN-MATH.md, FIX-DRAFTS-2_HANDBACK.md | PASS | PASS | PASS | **PLACE** |
| 38 | B | R763 | `the c1 (iii) statement (PatternMath.lean:122)` | ROOT-L, pattern-flavour (pattern-colour's PatternMath)'s module (Lean on file: ) | PASS: CHECK-DRAFT-PATTERN-MATH.md | PASS | PASS | PASS | **PLACE** |
| 39 | B | R764 | `rate_windows_fix_no_spacing` | ROOT-L, pattern-flavour (pattern-colour's PatternMath)'s module (Lean on file: PatternMath.lean) | PASS: CHECK-DRAFT-PATTERN-MATH.md | PASS | PASS | PASS (hyp.) | **PLACE** |
| 40 | B | R764 | `rate_window_set` | ROOT-L, pattern-flavour (pattern-colour's PatternMath)'s module (Lean on file: PatternMath.lean) | PASS: CHECK-DRAFT-PATTERN-MATH.md, FIX-DRAFTS-2_HANDBACK.md | PASS | PASS | PASS (hyp.) | **PLACE** |
| 41 | B | R772 | `nuisance_rank_any` | ROOT-L, pattern-inertia (pattern-colour's PatternMath)'s module (Lean on file: PatternMath.lean) | PASS: CHECK-DRAFT-PATTERN-MATH.md | PASS | PASS | PASS | **PLACE** |
| 42 | C | R142 | `between_iff_of_cos` | ROOT-L, collapse-minimum-step's module (Lean on file: Round3_GCCore.lean) | PASS: CHECK-DERIVE-GC.md, CHECK-FREEZE-ROUND3-A.md | PASS | PASS | PASS | **PLACE** |
| 43 | C | R143 | `between_not_nearest` | ROOT-L, collapse-minimum-step's module (Lean on file: Round3_GCCore.lean) | PASS: CHECK-DERIVE-GC.md, CHECK-FREEZE-ROUND3-A.md | PASS | PASS (note) | PASS | **PLACE** |
| 44 | C | R143 | `pass_translate` | ROOT-L, collapse-minimum-step's module (Lean on file: DeriveGC_fix_copy.lean) | PASS: CHECK-FREEZE-ROUND3-A.md | PASS | PASS (note) (private step) | PASS | **PLACE** |
| 45 | C | R144 | `between_of_cos` | ROOT-L, collapse-minimum-step's module (Lean on file: Round3_GCCore.lean) | PASS: CHECK-DERIVE-GC.md, CHECK-FREEZE-ROUND3-A.md | PASS | PASS | PASS | **PLACE** |
| 46 | C | R147 | `boost_d_le` | ROOT-L, collapse-minimum-step's module (Lean on file: Round3_StepObsCore.lean) | PASS: CHECK-DERIVE-STEP-OBS.md, CHECK-FREEZE-ROUND3-A.md | PASS | PASS | PASS | **PLACE** |
| 47 | C | R149 | `boost_inverse` | ROOT-L, collapse-minimum-step's module (Lean on file: Round3_StepObsCore.lean) | PASS: CHECK-DERIVE-STEP-OBS.md, CHECK-FREEZE-ROUND3-A.md | PASS | PASS | PASS | **PLACE** |
| 48 | C | R150 | `boost_light_along` | ROOT-L, collapse-minimum-step's module (Lean on file: Round3_StepObsCore.lean) | PASS: CHECK-DERIVE-STEP-OBS.md, CHECK-FREEZE-ROUND3-A.md | PASS | PASS | PASS | **PLACE** |
| 49 | C | R151 | `boost_phase` | ROOT-L, collapse-minimum-step's module (Lean on file: Round3_StepObsCore.lean) | PASS: CHECK-DERIVE-STEP-OBS.md, CHECK-FREEZE-ROUND3-A.md | PASS | PASS | PASS | **PLACE** |
| 50 | C | R152 | `boost_pure_time` | ROOT-L, collapse-minimum-step's module (Lean on file: Round3_StepObsCore.lean) | PASS: CHECK-DERIVE-STEP-OBS.md, CHECK-FREEZE-ROUND3-A.md | PASS | PASS | PASS | **PLACE** |
| 51 | C | R153 | `boost_to_pure_space` | ROOT-L, collapse-minimum-step's module (Lean on file: Round3_StepObsCore.lean) | PASS: CHECK-DERIVE-STEP-OBS.md, CHECK-FREEZE-ROUND3-A.md | PASS | PASS | PASS | **PLACE** |
| 52 | C | R154 | `boost_to_pure_time` | ROOT-L, collapse-minimum-step's module (Lean on file: Round3_StepObsCore.lean) | PASS: CHECK-DERIVE-STEP-OBS.md, CHECK-FREEZE-ROUND3-A.md | PASS | PASS | PASS | **PLACE** |
| 53 | C | R155 | `boundary_group_db` | ROOT-L, collapse-minimum-step's module (Lean on file: Round3_ShareMCore.lean) | PASS: CHECK-DERIVE-SHARE-M.md, CHECK-FREEZE-ROUND3-A.md | PASS | PASS | PASS | **PLACE** |
| 54 | C | R156 | `c3x_invariant_kept_iff` | ROOT-L, attr-amount-of-energy's module (Lean on file: Replacements_A_Energy.lean) | PASS: CHECK-FREEZE-ROUND3-A.md | PASS | PASS | PASS | **PLACE** |
| 55 | C | R161 | `d_ge_sqrt_interval` | ROOT-L, collapse-minimum-step's module (Lean on file: Round3_StepObsCore.lean) | PASS: CHECK-DERIVE-STEP-OBS.md, CHECK-FREEZE-ROUND3-A.md | PASS | PASS | PASS | **PLACE** |
| 56 | C | R162 | `db_preserved` | ROOT-L, collapse-minimum-step's module (Lean on file: Round3_ShareMCore.lean) | PASS: CHECK-DERIVE-SHARE-M.md, CHECK-FREEZE-ROUND3-A.md | PASS | PASS | PASS | **PLACE** |
| 57 | C | R163 | `doppler_factor` | ROOT-L, collapse-minimum-step's module (Lean on file: Round3_StepObsCore.lean) | PASS: CHECK-DERIVE-STEP-OBS.md, CHECK-FREEZE-ROUND3-A.md | PASS | PASS | PASS | **PLACE** |
| 58 | C | R164 | `every_reader_nonneg_iff_inside` | ROOT-L, collapse-minimum-step's module (Lean on file: Round3_ShareMCore.lean) | PASS: CHECK-DERIVE-SHARE-M.md, CHECK-FREEZE-ROUND3-A.md | PASS | PASS | PASS | **PLACE** |
| 59 | C | R171 | `least_step_motion` | ROOT-L, collapse-minimum-step's module (Lean on file: Round3_StepObsCore.lean) | PASS: CHECK-DERIVE-STEP-OBS.md, CHECK-FREEZE-ROUND3-A.md | PASS | PASS (note) | PASS | **PLACE** |
| 60 | C | R171 | `least_under_comparison` | ROOT-L, collapse-minimum-step's module (Lean on file: CheckStepObs_fix.lean) | PASS: CHECK-FREEZE-ROUND3-A.md | PASS | PASS (note) (private step) | PASS | **PLACE** |
| 61 | C | R172 | `least_step_units` | ROOT-L, collapse-minimum-step's module (Lean on file: Round3_StepObsCore.lean) | PASS: CHECK-DERIVE-STEP-OBS.md, CHECK-FREEZE-ROUND3-A.md | PASS | PASS | PASS | **PLACE** |
| 62 | C | R177 | `nearest_consistent` | ROOT-L, collapse-minimum-step's module (Lean on file: Round3_GCCore.lean) | PASS: CHECK-DERIVE-GC.md, CHECK-FREEZE-ROUND3-A.md | PASS | PASS | PASS | **PLACE** |
| 63 | C | R180 | `not_nearest_iff` | ROOT-L, collapse-minimum-step's module (Lean on file: Round3_GCCore.lean) | PASS: CHECK-DERIVE-GC.md, CHECK-FREEZE-ROUND3-A.md | PASS | PASS | PASS | **PLACE** |
| 64 | C | R188 | `pairing_boost` | ROOT-L, collapse-minimum-step's module (Lean on file: Round3_StepObsCore.lean) | PASS: CHECK-DERIVE-STEP-OBS.md, CHECK-FREEZE-ROUND3-A.md | PASS | PASS | PASS | **PLACE** |
| 65 | C | R193 | `reader_freq_pos` | ROOT-L, collapse-minimum-step's module (Lean on file: Round3_ShareMCore.lean) | PASS: CHECK-DERIVE-SHARE-M.md, CHECK-FREEZE-ROUND3-A.md | PASS | PASS | PASS | **PLACE** |
| 66 | C | R194 | `retime_pairing` | ROOT-L, collapse-minimum-step's module (Lean on file: Round3_StepObsCore.lean) | PASS: CHECK-DERIVE-STEP-OBS.md, CHECK-FREEZE-ROUND3-A.md | PASS | PASS | PASS | **PLACE** |
| 67 | C | R195 | `retime_readInside` | ROOT-L, collapse-minimum-step's module (Lean on file: Round3_StepObsCore.lean) | PASS: CHECK-DERIVE-STEP-OBS.md, CHECK-FREEZE-ROUND3-A.md | PASS | PASS | PASS | **PLACE** |
| 68 | C | R196 | `retime_time_floor` | ROOT-L, collapse-minimum-step's module (Lean on file: Round3_StepObsCore.lean) | PASS: CHECK-DERIVE-STEP-OBS.md, CHECK-FREEZE-ROUND3-A.md | PASS | PASS | PASS | **PLACE** |
| 69 | C | R197 | `route_hypotheses_not_nearest` | ROOT-L, collapse-minimum-step's module (Lean on file: Round3_GCCore.lean) | PASS: CHECK-DERIVE-GC.md, CHECK-FREEZE-ROUND3-A.md | PASS | PASS | PASS | **PLACE** |
| 70 | C | R198 | `share_every_motion_iff` | ROOT-L, collapse-minimum-step's module (Lean on file: Round3_ShareMCore.lean) | PASS: CHECK-DERIVE-SHARE-M.md, CHECK-FREEZE-ROUND3-A.md | PASS | PASS | PASS | **PLACE** |
| 71 | C | R199 | `share_one_motion_iff` | ROOT-L, collapse-minimum-step's module (Lean on file: Round3_ShareMCore.lean) | PASS: CHECK-DERIVE-SHARE-M.md, CHECK-FREEZE-ROUND3-A.md | PASS | PASS | PASS | **PLACE** |
| 72 | C | R200 | `share_quotient_form` | ROOT-L, collapse-minimum-step's module (Lean on file: Round3_ShareMCore.lean) | PASS: CHECK-DERIVE-SHARE-M.md, CHECK-FREEZE-ROUND3-A.md | PASS | PASS | PASS | **PLACE** |
| 73 | C | R203 | `translate_pairing` | ROOT-L, collapse-minimum-step's module (Lean on file: Round3_GCCore.lean) | PASS: CHECK-DERIVE-GC.md, CHECK-FREEZE-ROUND3-A.md | PASS | PASS | PASS | **PLACE** |
| 74 | C | R205 | `two_lengths_of_flat` | ROOT-L, collapse-minimum-step's module (Lean on file: Round3_GCCore.lean) | PASS: CHECK-DERIVE-GC.md, CHECK-FREEZE-ROUND3-A.md | PASS | PASS | PASS | **PLACE** |
| 75 | C | R206 | `two_lengths_of_interior` | ROOT-L, collapse-minimum-step's module (Lean on file: Round3_GCCore.lean) | PASS: CHECK-DERIVE-GC.md, CHECK-FREEZE-ROUND3-A.md | PASS | PASS | PASS | **PLACE** |
| 76 | C | R207 | `two_lengths_of_unbounded` | ROOT-L, collapse-minimum-step's module (Lean on file: Round3_GCCore.lean) | PASS: CHECK-DERIVE-GC.md, CHECK-FREEZE-ROUND3-A.md | PASS | PASS | PASS | **PLACE** |
| 77 | C | R208 | `units_change_step` | ROOT-L, collapse-minimum-step's module (Lean on file: Round3_StepObsCore.lean) | PASS: CHECK-DERIVE-STEP-OBS.md, CHECK-FREEZE-ROUND3-A.md | PASS | PASS | PASS | **PLACE** |
| 78 | C | R209 | `whole_kept_per_read_velocity` | ROOT-L, collapse-minimum-step's module (Lean on file: Round3_ShareMCore.lean) | PASS: CHECK-DERIVE-SHARE-M.md, CHECK-FREEZE-ROUND3-A.md | PASS | PASS | PASS | **PLACE** |
| 79 | C | R210 | `zero_interval_passing` | ROOT-L, collapse-minimum-step's module (Lean on file: Round3_StepObsCore.lean) | PASS: CHECK-DERIVE-STEP-OBS.md, CHECK-FREEZE-ROUND3-A.md | PASS | PASS | PASS | **PLACE** |
| 80 | C | R211 | `bounded_form_no_floor` | ROOT-L, collapse-minimum-step's module (Lean on file: DeriveGC_fix_copy.lean) | PASS: CHECK-DERIVE-GC.md, FIX-DERIVE-GC_HANDBACK.md | PASS | PASS | PASS | **PLACE** |
| 81 | C | R211 | `form_floor_iff` | ROOT-L, collapse-minimum-step's module (Lean on file: DeriveGC_fix_copy.lean) | PASS: CHECK-DERIVE-GC.md, FIX-DERIVE-GC_HANDBACK.md | PASS | PASS | PASS | **PLACE** |
| 82 | C | R211 | `form_cap_iff` | ROOT-L, collapse-minimum-step's module (Lean on file: DeriveGC_fix_copy.lean) | PASS: CHECK-DERIVE-GC.md, FIX-DERIVE-GC_HANDBACK.md | PASS | PASS | PASS | **PLACE** |
| 83 | C | R211 | `form_energy_bound` | ROOT-L, collapse-minimum-step's module (Lean on file: DeriveGC_fix_copy.lean) | PASS: CHECK-DERIVE-GC.md, FIX-DERIVE-GC_HANDBACK.md | PASS | PASS (private step) | PASS | **PLACE** |
| 84 | C | R216 | `keep_iff_unique` | ROOT-L, collapse-fusion's module (Lean on file: CollapseFusion.lean) | PASS: CHECK-DRAFT-COLLAPSE-FUSION.md, FIX-DRAFTS-3_HANDBACK.md | PASS | PASS | PASS (hyp.) | **PLACE** |
| 85 | C | R224 | `no_outcome_without_totals` | ROOT-L, collapse-fusion's module (Lean on file: CollapseDecay.lean) | PASS: CHECK-DERIVE-FUSION-A1.md | PASS | PASS | PASS (hyp.) | **PLACE** |
| 86 | C | R224 | `face_support` | ROOT-L, collapse-fusion's module (Lean on file: CollapseFusion.lean) | PASS: CHECK-DRAFT-COLLAPSE-FUSION.md, FIX-DRAFTS-3_HANDBACK.md | PASS | PASS (private step) | PASS (hyp.) | **PLACE** |
| 87 | C | R239 | `phase_sources` | ROOT-L, collapse-fusion's module (Lean on file: CollapseFusion.lean) | PASS: CHECK-DRAFT-COLLAPSE-FUSION.md, FIX-DRAFTS-3_HANDBACK.md | PASS | PASS | PASS (hyp.) | **PLACE** |
| 88 | C | R252 | `split_share_curved` | ROOT-L, collapse-fusion's module (Lean on file: CollapseDecay.lean) | PASS: CHECK-DRAFT-COLLAPSE-DECAY.md | PASS | PASS | PASS | **PLACE** |
| 89 | C | R255 | `survival_product` | ROOT-L, collapse-fusion's module (Lean on file: CollapseDecay.lean) | PASS: CHECK-DRAFT-COLLAPSE-DECAY.md, FIX-DRAFTS-3_HANDBACK.md | PASS | PASS | PASS (hyp.) | **PLACE** |
| 90 | C | R255 | `channel_shares` | ROOT-L, collapse-fusion's module (Lean on file: CollapseDecay.lean) | PASS: CHECK-DRAFT-COLLAPSE-DECAY.md, FIX-DRAFTS-3_HANDBACK.md | PASS | PASS | PASS (hyp.) | **PLACE** |
| 91 | C | R422 | `AttrStandingWaves.turn_action_general` | ROOT-L, attr-standing-waves's module (Lean on file: AttrStandingWaves.lean) | PASS: CHECK-DRAFT-ATTR-STANDING-WAVES.md | PASS | PASS | PASS | **PLACE** |
| 92 | C | R423 | `AttrStandingWaves.tripPhase_not_implied_general` | ROOT-L, attr-standing-waves's module (Lean on file: AttrStandingWaves.lean) | PASS: CHECK-DRAFT-ATTR-STANDING-WAVES.md | PASS | PASS | PASS | **PLACE** |
| 93 | C | R425 | `change_requires_collapse` | ROOT-L, attr-standing-waves's module (Lean on file: AttrStandingWaves.lean) | PASS: CHECK-DRAFT-ATTR-STANDING-WAVES.md | PASS | PASS | PASS (hyp.) | **PLACE** |
| 94 | C | R540 | `AttrExclusion.slot_symmetric_commutes` | ROOT-L, attr-exclusion's module (Lean on file: AttrExclusion.lean) | PASS: CHECK-DRAFT-ATTR-EXCLUSION.md, FIX-DRAFTS-2_HANDBACK.md | PASS | PASS (note) | PASS | **PLACE** |
| 95 | C | R541 | `AttrExclusion.class_volumes_add` | ROOT-L, attr-exclusion's module (Lean on file: AttrExclusion.lean) | PASS: CHECK-DRAFT-ATTR-EXCLUSION.md, FIX-DRAFTS-2_HANDBACK.md | PASS | PASS | PASS | **PLACE** |
| 96 | C | R542 | `AttrExclusion.invariant_pair_sign` | ROOT-L, attr-exclusion's module (Lean on file: AttrExclusion.lean) | PASS: CHECK-DRAFT-ATTR-EXCLUSION.md, FIX-DRAFTS-2_HANDBACK.md | PASS | PASS | PASS (hyp.) | **PLACE** |
| 97 | C | R543 | `AttrExclusion.kind_character` | ROOT-L, attr-exclusion's module (Lean on file: AttrExclusion.lean) | PASS: CHECK-DRAFT-ATTR-EXCLUSION.md, FIX-DRAFTS-2_HANDBACK.md | PASS | PASS | PASS | **PLACE** |
| 98 | C | R544 | `AttrExclusion.block_exchange_sign` | ROOT-L, attr-exclusion's module (Lean on file: AttrExclusion.lean) | PASS: CHECK-DRAFT-ATTR-EXCLUSION.md, FIX-DRAFTS-2_HANDBACK.md | PASS | PASS (note) | PASS | **PLACE** |
| 99 | C | R545 | `AttrExclusion.antisymmetric_repeated_zero` | ROOT-L, attr-exclusion's module (Lean on file: AttrExclusion.lean) | PASS: CHECK-DRAFT-ATTR-EXCLUSION.md, FIX-DRAFTS-2_HANDBACK.md | FAIL (section 4) | PASS | PASS | **REWRITE** |
| 100 | C | R546 | `AttrExclusion.repeated_state_lift` | ROOT-L, attr-exclusion's module (Lean on file: AttrExclusion.lean) | PASS: CHECK-DRAFT-ATTR-EXCLUSION.md, FIX-DRAFTS-2_HANDBACK.md | PASS | PASS | PASS (hyp.) | **PLACE** |
| 101 | C | R547 | `AttrExclusion.release_route_stops (all but (ii′))` | ROOT-L, attr-exclusion's module (Lean on file: AttrExclusion.lean) | PASS: CHECK-DRAFT-ATTR-EXCLUSION.md, FIX-DRAFTS-2_HANDBACK.md | PASS | PASS (note) | PASS (hyp.) | **PLACE** |
| 102 | C | R548 | `AttrExclusion.filled_family` | ROOT-L, attr-exclusion's module (Lean on file: AttrExclusion.lean) | PASS: CHECK-DRAFT-ATTR-EXCLUSION.md, FIX-DRAFTS-2_HANDBACK.md | PASS | PASS | PASS (hyp.) | **PLACE** |
| 103 | C | R549 | `AttrExclusion.two_port_share` | ROOT-L, attr-exclusion's module (Lean on file: AttrExclusion.lean) | PASS: CHECK-DRAFT-ATTR-EXCLUSION.md, FIX-DRAFTS-2_HANDBACK.md | FAIL (section 4) | PASS | PASS (hyp.) | **REWRITE** |
| 104 | C | R563 | `exp_involution` | ROOT-L, attr-handedness's module (Lean on file: GeneralBatch3.lean) | PASS: CHECK-DRAFT-GENERAL-BATCH-3.md | PASS | PASS | PASS | **PLACE** |
| 105 | C | R564 | `handed_reading` | ROOT-L, attr-handedness's module (Lean on file: GeneralBatch3.lean) | PASS: CHECK-DRAFT-GENERAL-BATCH-3.md | PASS | PASS | PASS | **PLACE** |
| 106 | C | R566 | `two_boost_actions` | ROOT-L, attr-handedness's module (Lean on file: GeneralBatch3.lean) | PASS: CHECK-DRAFT-GENERAL-BATCH-3.md, FIX-DRAFTS-6_HANDBACK.md | PASS | PASS | PASS | **PLACE** |
| 107 | C | R567 | `K2_overtake_reverses, as conjunct (iii) of two_boost_actions (H2)` | ROOT-L, attr-handedness's module (Lean on file: GeneralBatch3Check.lean) | PASS: CHECK-DRAFT-GENERAL-BATCH-3.md, FIX-DRAFTS-6_HANDBACK.md | PASS | PASS (note) | PASS | **PLACE** |
| 108 | C | R568 | `boosted_norm_eigen (C5 (i))` | ROOT-L, attr-handedness's module (Lean on file: GeneralBatch3.lean) | PASS: CHECK-DRAFT-GENERAL-BATCH-3.md, FIX-DRAFTS-6_HANDBACK.md | PASS | PASS | PASS | **PLACE** |
| 109 | C | R568 | `family_rigidity (C5 (ii))` | ROOT-L, attr-handedness's module (Lean on file: GeneralBatch3.lean) | PASS: CHECK-DRAFT-GENERAL-BATCH-3.md | PASS | PASS | PASS | **PLACE** |
| 110 | C | R568 | `boosted_shares (iii), (iv)` | ROOT-L, attr-handedness's module (Lean on file: GeneralBatch3.lean) | PASS: CHECK-DRAFT-GENERAL-BATCH-3.md, FIX-DRAFTS-6_HANDBACK.md | PASS | PASS | PASS | **PLACE** |
| 111 | C | R569 | `time_lifts_general` | ROOT-L, attr-handedness's module (Lean on file: GeneralBatch3.lean) | PASS: CHECK-DRAFT-GENERAL-BATCH-3.md | PASS | PASS | PASS | **PLACE** |
| 112 | C | R570 | `mirror_form_general` | ROOT-L, attr-handedness's module (Lean on file: GeneralBatch3.lean) | PASS: CHECK-DRAFT-GENERAL-BATCH-3.md, FIX-DRAFTS-6_HANDBACK.md | PASS | PASS | PASS | **PLACE** |
| 113 | C | R571 | `wu_from_polarization` | ROOT-L, attr-handedness's module (Lean on file: GeneralBatch3.lean) | PASS: CHECK-DRAFT-GENERAL-BATCH-3.md, FIX-DRAFTS-6_HANDBACK.md | PASS | PASS | PASS (hyp.) | **PLACE** |
| 114 | C | R574 | `turn_angle_every_direction (in row 50's file, with row 50)` | ROOT-G (gemini root), row 50's file, with change_of_frame_every_direction | HOLD: none | PASS | PASS (note) | PASS (hyp.) | **HOLD** |
| 115 | C | R582 | `path_comparison_centre_force` | ROOT-L, attr-magnetism's module (Lean on file: AttrMagnetism.lean) | PASS: CHECK-DRAFT-ATTR-MAGNETISM.md, FIX-DRAFTS-4_HANDBACK.md | PASS | PASS | PASS (hyp.) | **PLACE** |
| 116 | C | R582 | `calibrated_momentum_rate` | ROOT-L, attr-magnetism's module (Lean on file: AttrMagnetism.lean) | PASS: CHECK-DRAFT-ATTR-MAGNETISM.md, FIX-DRAFTS-4_HANDBACK.md | PASS | PASS | PASS (hyp.) | **PLACE** |
| 117 | C | R582 | `m1_gauge` | ROOT-L, attr-magnetism's module (Lean on file: AttrMagnetism.lean) | PASS: CHECK-DRAFT-ATTR-MAGNETISM.md | PASS | PASS | PASS (hyp.) | **PLACE** |
| 118 | C | R582 | `uniform_drive_impulse` | ROOT-L, attr-magnetism's module (Lean on file: AttrMagnetism.lean) | PASS: CHECK-DRAFT-ATTR-MAGNETISM.md | PASS | PASS | PASS (hyp.) | **PLACE** |
| 119 | C | R582 | `path_angle_loop` | ROOT-L, attr-magnetism's module (Lean on file: AttrMagnetism.lean) | PASS: CHECK-DRAFT-ATTR-MAGNETISM.md, FIX-DRAFTS-4_HANDBACK.md | PASS | PASS | PASS (hyp.) | **PLACE** |
| 120 | C | R587 | `independently_preparable_joint_readings` | ROOT-L, attr-magnetism's module (Lean on file: AttrMagnetism.lean) | PASS: CHECK-DRAFT-ATTR-MAGNETISM.md | PASS | PASS | PASS | **PLACE** |
| 121 | C | R588 | `sampled_readout_general` | ROOT-L, attr-magnetism's module (Lean on file: AttrMagnetism.lean) | PASS: CHECK-DRAFT-ATTR-MAGNETISM.md, FIX-DRAFTS-4_HANDBACK.md | PASS | PASS (note) | PASS (hyp.) | **PLACE** |
| 122 | C | R588 | `sampled_pair_moments` | ROOT-L, attr-magnetism's module (Lean on file: AttrMagnetism.lean) | PASS: CHECK-DRAFT-ATTR-MAGNETISM.md, FIX-DRAFTS-4_HANDBACK.md | PASS | PASS (note) | PASS (hyp.) | **PLACE** |
| 123 | C | R590 | `susceptibility_identity` | ROOT-L, attr-magnetism's module (Lean on file: AttrMagnetism.lean) | PASS: CHECK-DRAFT-ATTR-MAGNETISM.md, FIX-DRAFTS-4_HANDBACK.md | PASS | PASS | PASS | **PLACE** |
| 124 | C | R590 | `susceptibility_signs` | ROOT-L, attr-magnetism's module (Lean on file: AttrMagnetism.lean) | PASS: CHECK-DRAFT-ATTR-MAGNETISM.md, FIX-DRAFTS-4_HANDBACK.md | PASS | PASS | PASS | **PLACE** |
| 125 | C | R591 | `curl_has_no_source` | ROOT-L, attr-magnetism's module (Lean on file: AttrMagnetism.lean) | PASS: CHECK-DRAFT-ATTR-MAGNETISM.md | PASS | PASS | PASS | **PLACE** |
| 126 | C | R613 | `Anti.continued_readings_general` | ROOT-L, attr-antiparticle's module (Lean on file: GeneralBatch1.lean) | PASS: CHECK-DRAFT-GENERAL-BATCH-1.md, FIX-DRAFTS-4_HANDBACK.md | PASS | PASS | PASS | **PLACE** |
| 127 | C | R614 | `Anti.modal_room_general` | ROOT-L, attr-antiparticle's module (Lean on file: GeneralBatch1.lean) | PASS: CHECK-DRAFT-GENERAL-BATCH-1.md, FIX-DRAFTS-4_HANDBACK.md | PASS | PASS | PASS | **PLACE** |
| 128 | C | R627 | `rest_invariant_superadditive` | ROOT-L, attr-amount-of-energy's module (Lean on file: GeneralBatch1.lean) | PASS: CHECK-DRAFT-GENERAL-BATCH-1.md | PASS | PASS | PASS | **PLACE** |
| 129 | C | R629 | `centre_momentum_every_clock (a)` | ROOT-L, attr-amount-of-energy's module (Lean on file: DeriveEnergyC3Scratch.lean) | PASS: CHECK-DERIVE-ENERGY-C3.md | PASS | PASS | PASS (hyp.) | **PLACE** |
| 130 | C | R629 | `whole_energy (b)` | ROOT-L, attr-amount-of-energy's module (Lean on file: DeriveEnergyC3Scratch.lean) | PASS: CHECK-DERIVE-ENERGY-C3.md | PASS | PASS | PASS (hyp.) | **PLACE** |
| 131 | C | R629 | `ratio_dichotomy (e)` | ROOT-L, attr-amount-of-energy's module (Lean on file: CheckEnergyC3.lean) | PASS: CHECK-DERIVE-ENERGY-C3.md, CHECK-FREEZE-ROUND2.md | PASS | PASS | PASS (hyp.) | **PLACE** |
| 132 | C | R629 | `positive_first_order with positive_one_sided′, same_derivative_at_touch′ (f)` | ROOT-L, attr-amount-of-energy's module (Lean on file: DeriveEnergyC3Scratch.lean) | PASS: CHECK-DERIVE-ENERGY-C3.md | PASS | PASS | PASS (hyp.) | **PLACE** |
| 133 | C | R629 | `signed_one_sided (g)` | ROOT-L, attr-amount-of-energy's module (Lean on file: CheckEnergyC3.lean) | PASS: CHECK-DERIVE-ENERGY-C3.md, CHECK-FREEZE-ROUND2.md | PASS | PASS | PASS (hyp.) | **PLACE** |
| 134 | C | R629 | `internal_legendre` | ROOT-L, attr-amount-of-energy's module (Lean on file: DeriveEnergyC3Scratch.lean) | PASS: CHECK-DERIVE-ENERGY-C3.md | PASS | PASS (private step) | PASS (hyp.) | **PLACE** |
| 135 | C | R629 | `cq_hasFDerivAt (c)` | ROOT-L, attr-amount-of-energy's module (Lean on file: DeriveEnergyC3Scratch.lean) | PASS: CHECK-DERIVE-ENERGY-C3.md | PASS | PASS (private step) | PASS (hyp.) | **PLACE** |
| 136 | C | R629 | `positive_one_sided` | ROOT-L, attr-amount-of-energy's module (Lean on file: DeriveEnergyC3Scratch.lean) | PASS: CHECK-DERIVE-ENERGY-C3.md | PASS | PASS (private step) | PASS (hyp.) | **PLACE** |
| 137 | C | R629 | `same_derivative_at_touch` | ROOT-L, attr-amount-of-energy's module (Lean on file: DeriveEnergyC3Scratch.lean) | PASS: CHECK-DERIVE-ENERGY-C3.md | PASS | PASS (private step) | PASS (hyp.) | **PLACE** |
| 138 | C | R639 | `space_floor_needs_inside` | ROOT-L, collapse-minimum-step's module (Lean on file: DeriveGC_fix_copy.lean) | PASS: CHECK-DERIVE-GC.md, FIX-DERIVE-GC_HANDBACK.md | PASS | PASS | PASS | **PLACE** |
| 139 | C | R639 | `space_floor_needs_inside_class` | ROOT-L, collapse-minimum-step's module (Lean on file: DeriveGC_fix_copy.lean) | PASS: CHECK-DERIVE-GC.md, FIX-DERIVE-GC_HANDBACK.md | PASS | PASS | PASS | **PLACE** |
| 140 | C | R640 | `least_step_motion_on_db` | ROOT-L, collapse-minimum-step's module (Lean on file: ShareM_fix.lean) | PASS: CHECK-DERIVE-SHARE-M.md, FIX-DERIVE-SHARE-M_HANDBACK.md | PASS | PASS | PASS | **PLACE** |
| 141 | C | R640 | `shares_of_actions` | ROOT-L, collapse-minimum-step's module (Lean on file: ShareM_fix.lean) | PASS: CHECK-DERIVE-SHARE-M.md | PASS | PASS (private step) | PASS | **PLACE** |
| 142 | C | R641 | `db_iff_rest_momentum_zero` | ROOT-L, collapse-minimum-step's module (Lean on file: ShareM_fix.lean) | PASS: CHECK-DERIVE-SHARE-M.md | PASS | PASS | PASS | **PLACE** |
| 143 | D | R100 | `Charge.registered_angle_not_charge` | ROOT-L, force-electrostatic-overlap's module (Lean on file: GeneralBatch1.lean) | PASS: CHECK-DRAFT-GENERAL-BATCH-1.md, FIX-DRAFTS-4_HANDBACK.md | PASS | PASS | PASS | **PLACE** |
| 144 | D | R114 | `account_kept_iff_each_moment_balances` | ROOT-L, objects-framework's module (Lean on file: Round3_TimeCore.lean) | PASS: CHECK-DERIVE-T.md, CHECK-FREEZE-ROUND3-B.md | PASS | PASS | PASS | **PLACE** |
| 145 | D | R115 | `fin_part_satisfiable` | ROOT-L, wf-born-rule's module (Lean on file: DeriveOpt.lean) | PASS: CHECK-DERIVE-OPT.md, FIX-DERIVE-OPT_HANDBACK.md | PASS | PASS | PASS | **PLACE** |
| 146 | D | R115 | `bin_of_action (step)` | ROOT-L, wf-born-rule's module (Lean on file: DeriveOpt.lean) | PASS: CHECK-DERIVE-OPT.md, FIX-DERIVE-OPT_HANDBACK.md | PASS | PASS (private step) | PASS | **PLACE** |
| 147 | D | R116 | `centre_smul (as c1)` | ROOT-L, geometry-where-when-what's module (Lean on file: fix_DeriveApart.lean) | PASS: CHECK-DERIVE-APART.md, FIX-DERIVE-APART_HANDBACK.md | PASS | PASS | PASS | **PLACE** |
| 148 | D | R117 | `circular_iff_no_mirror_cross` | ROOT-L, force-electrostatic-overlap's module (Lean on file: Round3_LocalFactorCore.lean) | PASS: CHECK-DERIVE-LOCAL-FACTOR.md, CHECK-FREEZE-ROUND3-B.md | PASS | PASS | PASS | **PLACE** |
| 149 | D | R119 | `circle_modes_general_spectrum` | ROOT-L, object-geometry's module (Lean on file: GeneralBatch4.lean) | PASS: CHECK-DRAFT-GENERAL-BATCH-4.md | PASS | PASS | PASS | **PLACE** |
| 150 | D | R119 | `circle_profiles_any_phase` | ROOT-L, object-geometry's module (Lean on file: GeneralBatch3.lean) | PASS: CHECK-DRAFT-GENERAL-BATCH-3.md, FIX-DRAFTS-6_HANDBACK.md | PASS | PASS | PASS | **PLACE** |
| 151 | D | R119 | `circle_profile_zeros` | ROOT-L, object-geometry's module (Lean on file: GeneralBatch4.lean) | PASS: CHECK-DRAFT-GENERAL-BATCH-4.md | PASS | PASS | PASS | **PLACE** |
| 152 | D | R119 | `circle_form_pairing` | ROOT-L, object-geometry's module (Lean on file: GeneralBatch4.lean) | PASS: CHECK-DRAFT-GENERAL-BATCH-4.md, FIX-DRAFTS-7_HANDBACK.md | PASS | PASS | PASS | **PLACE** |
| 153 | D | R119 | `circle_scaling` | ROOT-L, object-geometry's module (Lean on file: GeneralBatch4.lean) | PASS: CHECK-DRAFT-GENERAL-BATCH-4.md | PASS | PASS | PASS | **PLACE** |
| 154 | D | R120 | `compensation_apart_without_iso` | ROOT-L, objects-framework's module (Lean on file: Round3_TimeCore.lean) | PASS: CHECK-DERIVE-T.md, CHECK-FREEZE-ROUND3-B.md | PASS | PASS | PASS | **PLACE** |
| 155 | D | R134 | `disjoint_factor` | ROOT-L, geometry-where-when-what's module (Lean on file: Round3_ApartCore.lean) | PASS: CHECK-DERIVE-APART.md, CHECK-FREEZE-ROUND3-B.md | PASS | PASS | PASS | **PLACE** |
| 156 | D | R135 | `disjoint_own_either` | ROOT-L, geometry-where-when-what's module (Lean on file: Round3_ApartCore.lean) | PASS: CHECK-DERIVE-APART.md, CHECK-FREEZE-ROUND3-B.md | PASS | PASS | PASS | **PLACE** |
| 157 | D | R137 | `e4i_iff_parity` | ROOT-L, force-electrostatic-overlap's module (Lean on file: Round3_RouteACore.lean) | PASS: CHECK-DERIVE-ROUTE-A.md, CHECK-FREEZE-ROUND3-B.md | PASS | PASS | PASS | **PLACE** |
| 158 | D | R140 | `equal_sizes_iff_parity` | ROOT-L, force-electrostatic-overlap's module (Lean on file: Round3_RouteACore.lean) | PASS: CHECK-DERIVE-ROUTE-A.md, CHECK-FREEZE-ROUND3-B.md | PASS | PASS | PASS | **PLACE** |
| 159 | D | R167 | `internal_readInside` | ROOT-L, object-granularity's module (Lean on file: Round3_IspeedCore.lean) | PASS: CHECK-DERIVE-ISPEED.md, CHECK-FREEZE-ROUND3-B.md | PASS | PASS | PASS (hyp.) | **PLACE** |
| 160 | D | R181 | `one_direction_attained` | ROOT-L, object-granularity's module (Lean on file: Round3_IspeedCore.lean) | PASS: CHECK-DERIVE-ISPEED.md, CHECK-FREEZE-ROUND3-B.md | PASS | PASS | PASS | **PLACE** |
| 161 | D | R182 | `one_direction_least` | ROOT-L, object-granularity's module (Lean on file: Round3_IspeedCore.lean) | PASS: CHECK-DERIVE-ISPEED.md, CHECK-FREEZE-ROUND3-B.md | PASS | PASS | PASS | **PLACE** |
| 162 | D | R189 | `pairing_norm_one_of_phases` | ROOT-L, object-granularity's module (Lean on file: Round3_IspeedCore.lean) | PASS: CHECK-DERIVE-ISPEED.md, CHECK-FREEZE-ROUND3-B.md | PASS | PASS | PASS | **PLACE** |
| 163 | D | R202 | `sphere_secant_gt` | ROOT-L, object-granularity's module (Lean on file: Round3_IspeedCore.lean) | PASS: CHECK-DERIVE-ISPEED.md, CHECK-FREEZE-ROUND3-B.md | PASS | PASS | PASS | **PLACE** |
| 164 | D | R212 | `GEO definitions (c2, c3, c5)` | ROOT-L, object-geometry's module (Lean on file: ) | PASS: CHECK-FREEZE-GEO-DEFS.md | PASS | PASS | PASS | **PLACE** |
| 165 | D | R213 | `distinguishable_times` | one file over both roots, or ROOT-L with a copy of grain_sites (ii): SPEC H4 decides | PASS: CHECK-DERIVE-GRAIN-PREMISE.md | PASS | PASS (note) | PASS | **PLACE** |
| 166 | D | R213 | `distinguishable_placements` | one file over both roots, or ROOT-L with a copy of grain_sites (ii): SPEC H4 decides | PASS: CHECK-DERIVE-GRAIN-PREMISE.md | PASS | PASS (note) | PASS | **PLACE** |
| 167 | D | R213 | `d_le_dist` | one file over both roots, or ROOT-L with a copy of grain_sites (ii): SPEC H4 decides | PASS: CHECK-DERIVE-GRAIN-PREMISE.md | PASS | PASS (note) | PASS | **PLACE** |
| 168 | D | R214 | `history_total_kept_iff` | ROOT-L, object-collapse's module (Lean on file: GeneralBatch2.lean) | PASS: CHECK-DRAFT-GENERAL-BATCH-2.md | PASS | PASS | PASS (hyp.) | **PLACE** |
| 169 | D | R214 | `history_total_kept (as the application)` | ROOT-L, object-collapse's module (Lean on file: GeneralBatch2.lean) | PASS: CHECK-DRAFT-GENERAL-BATCH-2.md, FIX-DRAFTS-5_HANDBACK.md | PASS | PASS | PASS (hyp.) | **PLACE** |
| 170 | D | R215 | `fixed_end_interval_spectrum` | ROOT-L, object-geometry's module (Lean on file: GeneralBatch4.lean) | PASS: CHECK-DRAFT-GENERAL-BATCH-4.md | PASS | PASS | PASS | **PLACE** |
| 171 | D | R215 | `fixed_end_interval_fields` | ROOT-L, object-geometry's module (Lean on file: GeneralBatch4.lean) | PASS: CHECK-DRAFT-GENERAL-BATCH-4.md, FIX-DRAFTS-7_HANDBACK.md | PASS | PASS | PASS | **PLACE** |
| 172 | D | R217 | `pure_time_top_strict` | ROOT-L, object-granularity's module (Lean on file: DeriveTick.lean) | PASS: CHECK-DERIVE-TICK.md, FIX-DERIVE-TICK_HANDBACK.md | PASS | PASS | PASS | **PLACE** |
| 173 | D | R218 | `like_pair` | ROOT-L, force-electrostatic-overlap's module (Lean on file: Round3_LocalFactorCore.lean) | PASS: CHECK-DERIVE-LOCAL-FACTOR.md, CHECK-FREEZE-ROUND3-B.md | PASS | PASS | PASS | **PLACE** |
| 174 | D | R219 | `mirror_pair` | ROOT-L, force-electrostatic-overlap's module (Lean on file: Round3_LocalFactorCore.lean) | PASS: CHECK-DERIVE-LOCAL-FACTOR.md, CHECK-FREEZE-ROUND3-B.md | PASS | PASS | PASS | **PLACE** |
| 175 | D | R220 | `modal_energy_sum` | ROOT-L, object-geometry's module (Lean on file: GeneralBatch4.lean) | PASS: CHECK-DRAFT-GENERAL-BATCH-4.md, FIX-DRAFTS-7_HANDBACK.md | PASS | PASS (note) | PASS | **PLACE** |
| 176 | D | R221 | `modal_totals_kept` | ROOT-L, beside TotalsKept.lean | PASS: CHECK-DRAFT-GENERAL-BATCH-4.md | PASS | PASS | PASS | **PLACE** |
| 177 | D | R223 | `moments_agree_where_pairing_reaches` | ROOT-L, objects-framework's module (Lean on file: Round3_TimeCore.lean) | PASS: CHECK-DERIVE-T.md, CHECK-FREEZE-ROUND3-B.md | PASS | PASS | PASS | **PLACE** |
| 178 | D | R225 | `one_direction_phase (step)` | ROOT-L, object-granularity's module (Lean on file: Round3_IspeedCore.lean) | PASS: CHECK-DERIVE-ISPEED.md, CHECK-FREEZE-ROUND3-B.md | PASS | PASS (private step) | PASS | **PLACE** |
| 179 | D | R226 | `odds_join_iff_filtered` | ROOT-L or ROOT-G: the author's B10 decides | PASS: CHECK-ODDS.md | PASS | PASS (note) | PASS (hyp.) | **PLACE** |
| 180 | D | R228 | `offsets_free_between_unreached_groups` | ROOT-L, objects-framework's module (Lean on file: Round3_TimeCore.lean) | PASS: CHECK-DERIVE-T.md, CHECK-FREEZE-ROUND3-B.md | PASS | PASS | PASS | **PLACE** |
| 181 | D | R229 | `offset_zero_on_region_iff_factor_const` | ROOT-L, force-gravity-overlap's module (Lean on file: Round3_LocalFactorCore.lean) | PASS: CHECK-DERIVE-LOCAL-FACTOR.md, CHECK-FREEZE-ROUND3-B.md | PASS | PASS (note) | PASS | **PLACE** |
| 182 | D | R230 | `oneSupport_equiv` | ROOT-L, geometry-where-when-what's module (Lean on file: Round3_ApartCore.lean) | PASS: CHECK-DERIVE-APART.md, CHECK-FREEZE-ROUND3-B.md | PASS | PASS | PASS | **PLACE** |
| 183 | D | R231 | `oneSupport_factor` | ROOT-L, geometry-where-when-what's module (Lean on file: Round3_ApartCore.lean) | PASS: CHECK-DERIVE-APART.md, CHECK-FREEZE-ROUND3-B.md | PASS | PASS | PASS | **PLACE** |
| 184 | D | R232 | `onset_lags_decide` | ROOT-L, objects-framework's module (Lean on file: Round3_TimeCore.lean) | PASS: CHECK-DERIVE-T.md, CHECK-FREEZE-ROUND3-B.md | PASS | PASS | PASS | **PLACE** |
| 185 | D | R233 | `OPT definitions D-1 to D-10` | ROOT-L, beside DefinedOptions.lean (after GranularityOver) | PASS: CHECK-DERIVE-OPT.md | PASS | PASS | PASS | **PLACE** |
| 186 | D | R234 | `action_of_restriction` | ROOT-L, object-granularity's module (Lean on file: Round3_OptCore.lean) | PASS: CHECK-DERIVE-OPT.md, CHECK-FREEZE-ROUND3-A.md | PASS | PASS | PASS | **PLACE** |
| 187 | D | R238 | `overlap_factorizes` | ROOT-L, geometry-where-when-what's module (Lean on file: GeneralBatch1.lean) | PASS: CHECK-DRAFT-GENERAL-BATCH-1.md | PASS | PASS (note) | PASS (hyp.) | **PLACE** |
| 188 | D | R240 | `rate_fixes_no_offset` | ROOT-L, objects-framework's module (Lean on file: Round3_TimeCore.lean) | PASS: CHECK-DERIVE-T.md, CHECK-FREEZE-ROUND3-B.md | PASS | PASS (note) | PASS | **PLACE** |
| 189 | D | R241 | `reach_levelset_continuation` | ROOT-L, object-collapse's module (Lean on file: Replacements_A_C2Fdr.lean) | PASS: CHECK-DERIVE-C2-FDR.md, CHECK-FREEZE-ROUND3-A.md | PASS | PASS (note) | PASS (hyp.) | **PLACE** |
| 190 | D | R242 | `reach_levelset_no_interior` | ROOT-L, object-collapse's module (Lean on file: Round3_C2FdrCore.lean) | PASS: CHECK-DERIVE-C2-FDR.md, CHECK-FREEZE-ROUND3-A.md | PASS | PASS | PASS (hyp.) | **PLACE** |
| 191 | D | R244 | `reach_reciprocity` | ROOT-L, object-collapse's module (Lean on file: Round3_C2FdrCore.lean) | PASS: CHECK-DERIVE-C2-FDR.md, CHECK-FREEZE-ROUND3-A.md | PASS | PASS | PASS (hyp.) | **PLACE** |
| 192 | D | R247 | `region_odds_agree_iff` | ROOT-L, object-granularity's module (Lean on file: Round3_OptCore.lean) | PASS: CHECK-DERIVE-OPT.md, CHECK-FREEZE-ROUND3-A.md | PASS | PASS | PASS (hyp.) | **PLACE** |
| 193 | D | R248 | `region_filtered_odds` | ROOT-L, object-granularity's module (Lean on file: Round3_OptCore.lean) | PASS: CHECK-DERIVE-OPT.md, CHECK-FREEZE-ROUND3-A.md | PASS | PASS | PASS (hyp.) | **PLACE** |
| 194 | D | R249 | `removed_yet_agree` | ROOT-L, object-granularity's module (Lean on file: Round3_OptCore.lean) | PASS: CHECK-DERIVE-OPT.md, CHECK-FREEZE-ROUND3-A.md | PASS | PASS | PASS (hyp.) | **PLACE** |
| 195 | D | R250 | `route_a_reversal_iff` | ROOT-L, force-electrostatic-overlap's module (Lean on file: Round3_RouteACore.lean) | PASS: CHECK-DERIVE-ROUTE-A.md, CHECK-FREEZE-ROUND3-B.md | PASS | PASS | PASS | **PLACE** |
| 196 | D | R251 | `step_one_number_iff` | ROOT-L, object-granularity's module (Lean on file: Round3_StepObsCore.lean) | PASS: CHECK-DERIVE-STEP-OBS.md, CHECK-FREEZE-ROUND3-A.md | PASS | PASS | PASS | **PLACE** |
| 197 | D | R254 | `stationary_odd` | ROOT-L, force-electrostatic-overlap's module (Lean on file: Round3_RouteACore.lean) | PASS: CHECK-DERIVE-ROUTE-A.md, CHECK-FREEZE-ROUND3-B.md | PASS | PASS | PASS | **PLACE** |
| 198 | D | R254 | `stationary_interaction_even` | ROOT-L, force-electrostatic-overlap's module (Lean on file: Round3_RouteACore.lean) | PASS: CHECK-DERIVE-ROUTE-A.md, CHECK-FREEZE-ROUND3-B.md | PASS | PASS | PASS | **PLACE** |
| 199 | D | R256 | `swapped_pairs_not_enough` | ROOT-L, objects-framework's module (Lean on file: Round3_TimeCore.lean) | PASS: CHECK-DERIVE-T.md, CHECK-FREEZE-ROUND3-B.md | PASS | PASS | PASS | **PLACE** |
| 200 | D | R257 | `swapped_pairs_enough_at_most_two_sites` | ROOT-L, objects-framework's module (Lean on file: Round3_TimeCore.lean) | PASS: CHECK-DERIVE-T.md, CHECK-FREEZE-ROUND3-B.md | PASS | PASS | PASS | **PLACE** |
| 201 | D | R258 | `tilted_mean_mono` | ROOT-L, force-electrostatic-overlap's module (Lean on file: Round3_RouteACore.lean) | PASS: CHECK-DERIVE-ROUTE-A.md, CHECK-FREEZE-ROUND3-B.md | PASS | PASS | PASS | **PLACE** |
| 202 | D | R259 | `granularity_two_form_period` | ROOT-L, beside Admission.lean in the patterns root | PASS: CHECK-DRAFT-GENERAL-BATCH-4.md, FIX-DRAFTS-7_HANDBACK.md | PASS | PASS | PASS | **PLACE** |
| 203 | D | R259 | `granularity_two_form_on_leaf` | ROOT-L, beside Admission.lean in the patterns root | PASS: CHECK-DRAFT-GENERAL-BATCH-4.md, FIX-DRAFTS-7_HANDBACK.md | PASS | PASS | PASS | **PLACE** |
| 204 | D | R259 | `every_line_has_a_chart` | ROOT-L, beside Admission.lean in the patterns root | PASS: CHECK-DRAFT-GENERAL-BATCH-4.md | PASS | PASS | PASS | **PLACE** |
| 205 | D | R259 | `lineChart_injective` | ROOT-L, beside Admission.lean in the patterns root | PASS: CHECK-DRAFT-GENERAL-BATCH-4.md, FIX-DRAFTS-7_HANDBACK.md | PASS | PASS | PASS | **PLACE** |
| 206 | D | R260 | `WITHIN-OWN definitions` | ROOT-L, geometry-where-when-what's module (Lean on file: ) | PASS: CHECK-DERIVE-APART.md | PASS | PASS | PASS | **PLACE** |
| 207 | D | R264 | `domain_tests_general` | ROOT-L, force-strong-overlap's module (Lean on file: AttrStandingWaves.lean) | PASS: CHECK-DRAFT-ATTR-STANDING-WAVES.md | PASS | PASS | PASS | **PLACE** |
| 208 | D | R269 | `space_floor_needs_inside (call chain)` | ROOT-L, object-granularity's module (Lean on file: DeriveGC_fix_copy.lean) | PASS: CHECK-DERIVE-GC.md, FIX-DERIVE-GC_HANDBACK.md | PASS | PASS (note) | PASS | **PLACE** |
| 209 | D | R446 | `whole_charge_range` | ROOT-L, quark-attributes's module (Lean on file: GeneralBatch1.lean) | PASS: CHECK-DRAFT-GENERAL-BATCH-1.md | PASS | PASS | PASS | **PLACE** |
| 210 | D | R481 | `colour_wave_cone` | ROOT-L, space-colour's module (Lean on file: GeneralBatch2.lean) | PASS: CHECK-DRAFT-GENERAL-BATCH-2.md, FIX-DRAFTS-5_HANDBACK.md | PASS | PASS | PASS | **PLACE** |
| 211 | D | R482 | `the line-number iff (GeneralBatch2 L513)` | ROOT-L, space-colour's module (Lean on file: ) | PASS: CHECK-DRAFT-GENERAL-BATCH-2.md | PASS | PASS | PASS | **PLACE** |
| 212 | D | R483 | `colour_forward_rows` | ROOT-L, space-colour's module (Lean on file: GeneralBatch2.lean) | PASS: CHECK-DRAFT-GENERAL-BATCH-2.md, FIX-DRAFTS-5_HANDBACK.md | PASS | PASS | PASS | **PLACE** |
| 213 | D | R483 | `colour_wave_scale_invariance` | ROOT-L, space-colour's module (Lean on file: GeneralBatch2.lean) | PASS: CHECK-DRAFT-GENERAL-BATCH-2.md, FIX-DRAFTS-5_HANDBACK.md | PASS | PASS | PASS | **PLACE** |
| 214 | D | R484 | `trip_readings (with c6 (iii))` | ROOT-L, space-colour's module (Lean on file: CheckColourC6.lean) | PASS: CHECK-COLOUR-C6.md, FIX-DERIVE-COLOUR-C6_HANDBACK.md | PASS | PASS | PASS (hyp.) | **PLACE** |
| 215 | D | R532 | `Charge.closed_height` | ROOT-L, unit-electric-charge's module (Lean on file: GeneralBatch1.lean) | PASS: CHECK-DRAFT-GENERAL-BATCH-1.md, FIX-DRAFTS-4_HANDBACK.md | PASS | PASS | PASS | **PLACE** |
| 216 | D | R652 | `separate_readings_match` | ROOT-L, beside Patterns.Finite.Algebra | PASS: CHECK-DRAFT-GENERAL-BATCH-1.md | PASS | PASS | PASS | **PLACE** |
| 217 | D | R707 | `QuarkUp.capacity` | ROOT-L, quark-up's module (Lean on file: QuarkUp.lean) | PASS: CHECK-DRAFT-QUARK-UP.md | PASS | PASS (note) | PASS | **PLACE** |
| 218 | D | R708 | `the charged-products bound (QuarkUp.lean L289)` | ROOT-L, quark-up's module (Lean on file: ) | PASS: CHECK-DRAFT-QUARK-UP.md | PASS | PASS (note) | PASS (hyp.) | **PLACE** |
| 219 | D | R714 | `QuarkUp.noPartReading` | ROOT-L, quark-up's module (Lean on file: QuarkUp.lean) | PASS: CHECK-DRAFT-QUARK-UP.md | PASS | PASS | PASS | **PLACE** |
| 220 | D | R745 | `unrouted_no_reading_of_empty (new file ParticlePatterns/Unrouted.lean)` | ROOT-L, new file ParticlePatterns/Unrouted.lean | PASS: CHECK-DRAFT-PATTERN-MATH.md, FIX-DRAFTS-2_HANDBACK.md | PASS | PASS | PASS | **PLACE** |
| 221 | D | R777 | `sum_fixes_no_part` | ROOT-L, pattern-inertia's module (Lean on file: GeneralBatch1.lean) | PASS: CHECK-DRAFT-GENERAL-BATCH-1.md, FIX-DRAFTS-4_HANDBACK.md | PASS | PASS | PASS | **PLACE** |
| 222 | D | R787 | `stable_iff_no_separating_option` | ROOT-L, particle-electron's module (Lean on file: CollapseDecay.lean) | PASS: CHECK-DRAFT-COLLAPSE-DECAY.md, FIX-DRAFTS-3_HANDBACK.md | PASS | PASS | PASS (hyp.) | **PLACE** |
| 223 | D | R791 | `constants_procedure` | ROOT-L, particle-electron's module (Lean on file: BuildParticleOverview.lean) | PASS: CHECK-DRAFT-BUILD-OVERVIEW.md | PASS | PASS | PASS | **PLACE** |
| 224 | D | R797 | `energy_closed` | ROOT-L, particle-tau's module (Lean on file: CollapseDecay.lean) | PASS: CHECK-DRAFT-COLLAPSE-DECAY.md, FIX-DRAFTS-3_HANDBACK.md | PASS | PASS | PASS (hyp.) | **PLACE** |

## 7. How each check was run

1. **The list.** The four MIN-CHAIN-BATCH JSONs read by script: list A's rows whose verdict is ON CHAIN: PLACE (25) and its one general form; list B's ALREADY rows (11; each named statement one entry); list C's ON CHAIN rows' `place` and `private_steps`; list D's `place` entries (every row that has one).
2. **A, checked.** For a frozen statement, FROZEN.json's `check` field and its `proved_already` (a scratch proof of the SAME TEXT, its compile log clean), with the freeze check's row (CHECK-FREEZE-ROUND3-A or -B: SAME TEXT, compiled by the freeze checker, exit 0, standard axioms). For the others, the check report's table row for the name (AGREE or AGREE AFTER CORRECTION), with the fix hand-back that applied the corrections. The name was searched by script in `TR\reviews`, `TR\docs\<id>\reviews` and `GR-Dec 3\reviews` only (top level of each). Where a name was in no report, the Lean files of the check folders that declare it were read (by name, in `LEAN\patterns_codex2\<folder>`) and the fix hand-back that copied it.
3. **B, general.** Each statement's text was extracted from FROZEN.json or from its Lean file (the fixed copy first) and scanned for numbers, fixed types (`Fin 2`, `Fin 3`), approximations and special places (L); every hit was read with the check's generality row. Numbers the mathematics produces (exponents, factors, thresholds such as 1/2, the least count of a counterexample), the allowed three distance coordinates, the doublet where it is the claim's class, and witnesses inside an existential pass; a chosen value or a fixed small case where the claim is about every one fails.
4. **C, on the chain.** The audit's verdict, with its claim; re-read where the audit itself left a note (conjunct placements, duplicates in part, the duplicate placement R269/R639).
5. **D, questions answered.** The register's `objects`, `kind` and `note`, FROZEN.json's `premises`, and the audits' flags were scanned for the Collapse list's questions, UNTRACED and IMPORT premises; each one found is named with the hypothesis that carries it.

## 8. Laws, imports, and what this gate does not do

No law is added and no premise is relabelled: every premise keeps the label its page or FROZEN.json gives it, and the unreviewed laws and imports the placed statements' readings rest on are the ones section 5 names (EX-P11, P14(b), P7, P1 to P6, P9, P07, P09, P10, P02, AS-P11, FACTOR, KILL-CS, the coverage premises, the SU(2) data, the chance premises, ROLLS-OCCUR, OCCUPY, the IMPORT evaluations of R601, R708 and R764, and the reading premises of the frozen rows, e.g. special relativity at a place (L2, IMPORT reduced) and H-AREA (P10, UNTRACED) for the meeting class). This gate checks statements already proved; it derives no physics, writes no proof, and adds no premise of general relativity.

## 9. Token use

About 190 000 tokens of the 350 000 budget (an estimate from the context in use at the end of the run).
