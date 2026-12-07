# FREEZE-PREP-5: the proposed freeze of stage 1 of the proof batch, for the project manager's decision

**State:** DONE, Sunday 6 December 2026, 17:44 PST (by `date`), the 2026 Laptop. Model opus. Template T3 of `specs\THEORY_STEP_BRIEFS.md`; model `reviews\FREEZE-PREP-2.md` (head and method). Read: the brief's inputs (`reviews\PRE-PROOF-GATE-P.md`/.json, `-W1.md`/.json, `-W2.md`/.json, `CHECK-PROVE-ROW-50.md` by its verdicts), `specs\PRE_PROOF_GATE.md`, `plan\FROZEN.json` (its `_how_to_read` and rows), `tools\freeze_hash.py`, `reviews\PROOF_BATCH_PLAN.md`, `specs\PROOF_BATCH_NOTES.md`, the cards' inputs and outputs (from the W gates' JSON, which carry the cards of `proof_cards\`), the Lean the statements call (by name, reading only). `plan\FROZEN.json`, `PROOFS.json`, the register, every page and every card are not edited. No `lake build`; nothing written in `LEAN\patterns\`, the gr root `LEAN\gemini\` or `patterns_codex`; one Lean process at a time (each run waited until no `lean.exe` or `lake.exe` ran); no sub-agents; nothing pushed; no Downloads folder opened. Physics rules 7 to 14 held: every statement here is mathematics with its physical premises carried as hypotheses (labels on each card); no law introduced; nothing here says the internal spaces are orthogonal or that they are not.

## 0. In brief

- **265 rows proposed** in `plan\FROZEN_PROPOSED_ROUND5.json` (FROZEN.json's row form; the same file as `reviews\FREEZE-PREP-5_work\rows.json`).
- **To place: 221 rows for the 222 statements** (PRE-PROOF-GATE-P's 220 PLACE with R573 and R574, which CHECK-PROVE-ROW-50 passed; R545 and R549 left out, with the author). One statement has two register rows (R639 and R269, `space_floor_needs_inside`: one row). **86 keep their FROZEN.json row** as it is (85 frozen, 1 proved; not re-hashed); **135 are new rows, state `proposed`**, the text as proved in scratch, located by name (11 of them private steps, marked), of which **3 are restricted** as the gate directs (R130 conjunct (i), R671 conjunct (iii), R547 all but (ii′)): their new text is parse-checked.
- **To write: 44 Lean statements from 40 cards** (the 42 GO and the five general forms of R271, R630, R631, R732, R735: 47 cards), each written by FREEZE-PREP-5 from its card, hashed, and elaborated with `sorry` in scratch. **7 cards are not written** in this round, each with its reason (section 5); R866 is not written (the gate); the HOLDs are out.
- **Every new statement elaborates** (section 3): 0 errors in every scratch file, after one fix of binder types in R497 (the first run's three errors, section 3).
- **Writing plan:** ROOT-L in 4 consecutive parts (52, 55, 59, 65 statements), ROOT-G in one part (30); 4 statements wait on their root (R213's three call chains: SPEC H4; R226: the author's B10). No statement is placed before a statement its proof on file (or its card) calls: the order check finds 0 violations.

## 1. The files

- `plan\FROZEN_PROPOSED_ROUND5.json`: the proposed rows under a `_how_to_read`. Each row: `name`, `kind` (PLACE or WRITE), `register_row`, `statement` (the whole statement to the proof's `:=`), `sha256` (v1, `freeze_hash.py --v1`) and `sha256_full` (`freeze_hash.py`, the default), `root`, `module` (new modules only) and `module_path`, `card` and `card_file` (`proof_cards\` for the new ones; placements have no card file: the derivation's card or the register key), `doc` and `cited_by` (the register's documents that call it), `state`, `kept_from_FROZEN_json`, `file_frozen` (where the text is), `calls`, `plan_part`, `plan_position`, and where they apply `restricted` with `statement_as_proved`, `definitions` (name, kind, sha256 of the whole block, its text), `parse_check`, `private_step`, `also_register_rows`.
- `reviews\FREEZE-PREP-5_work\`: `step1_place.py` (locates the 222 by name; `place_raw.json`), `step2_rows.py` (the rows, hashes by `freeze_hash.py`'s own functions, the calls found in the proofs on file; `rows_stage1.json`, `not_written.json`), `step3_plan.py` (the order, the parts, the JSON; `plan.json`, `rows.json`), `compose_report.py` (this file).
- Scratch, `LEAN\patterns_codex2\freeze_prep_5\`: the eleven files of section 3 with their logs, `src\` (the tails and the restricted texts), `assemble.py` (FreezeGeoDefs byte copy + a tail), `truncate.py` (a draft to the theorem + the restricted text), `run_one.sh` (waits for no lean/lake, then `lake -d <root> env lean <file>`). **The gr root has no scratch folder of FREEZE-PREP-5's:** its file was compiled from this folder with `lake -d LEAN/gemini env lean`, so nothing was written in the gr root.

## 2. The numbers

| | Rows | Kept from FROZEN.json | New (`proposed`) |
|---|---|---|---|
| ROOT-L, PLACE | 190 | 75 | 115 |
| ROOT-L, WRITE | 41 | 0 | 41 |
| ROOT-G, PLACE | 27 | 11 | 16 |
| ROOT-G, WRITE | 3 | 0 | 3 |
| pending, PLACE | 4 | 0 | 4 |
| **All** | **265** | **86** | **179** |

## 3. Elaboration (each new statement with `sorry`, scratch only)

| File | Root (`lake -d`) | What | Exit | `sorry` warnings | Errors |
|---|---|---|---|---|---|
| `FP5_Geo.lean` | patterns | FreezeGeoDefs (byte copy) + R271, R274, R265, R273, R276, R475, R473 (and three definitions) | exit 0 | 8 | 0 |
| `FP5_Math.lean` | patterns_codex2 | Mathlib only: R268, R284, R270, R428, R440, R474, R553, R773, R815, R735, R732, R565, R630, R516, R517, R525, R748, R272, R496 | exit 0 | 21 | 0 |
| `FP5_MinScale.lean` | patterns | MinimumScale.LeastStep: R262, R190, R217 | exit 0 | 3 | 0 |
| `FP5_Flavour.lean` | patterns | Patterns.Analysis.Flavour: R492, R493, R494, R495, R497, R499 | exit 0 | 6 | 0 |
| `FP5_Gemini.lean` | gemini | the gr root's modules, from the scratch folder: R263 (two), R631 | exit 0 | 3 | 0 |
| `FP5_Quarks.lean` | patterns | Quarks: R447 | exit 0 | 1 | 0 |
| `FP5_Charge.lean` | patterns | Patterns.Spaces.Charge: R469 (and chargeAction) | exit 0 | 1 | 0 |
| `FP5_Excl.lean` | patterns_codex2 | Mathlib only: R552 (and four definitions) | exit 0 | 1 | 0 |
| `FP5_R130_i.lean` | patterns_codex2 | placement R130, conjunct (i) only: the draft MomentumUnits.lean to the theorem, then the restricted text | exit 0 | 1 | 0 |
| `FP5_R671_iii.lean` | patterns_codex2 | placement R671, conjunct (iii) only: the draft OverlapEdge.lean to the theorem, then the restricted text | exit 0 | 1 | 0 |
| `FP5_R547.lean` | patterns | placement R547, all but (ii'): the draft AttrExclusion.lean to the theorem, then the restricted text | exit 0 | 1 | 0 |

**Statements that do not elaborate: none.** One fix on the way: the first run of `FP5_Flavour.lean` stopped with three errors at R497's second conjunct (line 62: in `∀ n τ, … ((n : ℝ) * ω₁) …` Lean read `n` as a real number, where `Q n` needs `ℕ+`); the binders are now typed `(n : ℕ+) (τ : ℝ)`, and the second run is the one in the table. The placements kept from FROZEN.json and those proposed as proved were not recompiled: each is proved in its scratch file (the gate's check A names the compile of each); only the three restricted texts are new, and they elaborate (the last three files).

## 4. The writing plan

One Lean writer per part, one part at a time in each root, in the order below (what a statement calls is placed first: the calls found in the proofs on file and on the cards, then the holders' layer order, then each draft's own order, general before instance). Modules are new modules only. A writer copies with each statement the definitions its draft gives it (the drafts' `def` blocks); the definition rows (R212 GEO, R233 OPT D-1 to D-10, R260 WITHIN-OWN) come first. The pseudo code of each card goes word for word into the docstring (msg_1463).

### ROOT-L part 1: 52 statements, 15 modules

| # | Module | Statement | Kind | State | Row | Card | Calls |
|---|---|---|---|---|---|---|---|
| 1 | `Patterns/Stage1/ObjectGeometry.lean` | `FreezeGeoDefs (definitions c2, c3, c5)` | PLACE | frozen | R212 | c2 InternalForm and QuadraticForm (with the constructors and the seven Forms); c3 WhereWhe |  |
| 2 | `Patterns/Stage1/ObjectGeometry.lean` | `circle_profiles_any_phase` | PLACE | proposed | R119 | CIRCLE-MODES |  |
| 3 | `Patterns/Stage1/ObjectGeometry.lean` | `modal_energy_sum` | PLACE | proposed | R220 | MODAL-ENERGY |  |
| 4 | `Patterns/Stage1/ObjectGeometry.lean` | `fixed_end_interval_spectrum` | PLACE | proposed | R215 | INTERVAL-MODES |  |
| 5 | `Patterns/Stage1/ObjectGeometry.lean` | `fixed_end_interval_fields` | PLACE | proposed | R215 | INTERVAL-MODES |  |
| 6 | `Patterns/Stage1/ObjectGeometry.lean` | `circle_modes_general_spectrum` | PLACE | proposed | R119 | CIRCLE-MODES |  |
| 7 | `Patterns/Stage1/ObjectGeometry.lean` | `circle_profile_zeros` | PLACE | proposed | R119 | CIRCLE-MODES |  |
| 8 | `Patterns/Stage1/ObjectGeometry.lean` | `circle_form_pairing` | PLACE | proposed | R119 | CIRCLE-MODES | circle_profiles_any_phase |
| 9 | `Patterns/Stage1/ObjectGeometry.lean` | `circle_scaling` | PLACE | proposed | R119 | CIRCLE-MODES |  |
| 10 | `Patterns/Geometry/Members.lean` | `modesComplete_of_parseval` | WRITE | proposed | R271 | proof_cards/R271_INTERVAL-COMPLETE.md | GEO definitions |
| 11 | `Patterns/Geometry/MembersCircle.lean` | `circle_modes_complete` | WRITE | proposed | R265 | proof_cards/R265_CIRCLE-COMPLETE.md | modesComplete_of_parseval |
| 12 | `Patterns/Geometry/MembersCircle.lean` | `circle_isMember` | WRITE | proposed | R273 | proof_cards/R273_MEMBER-CIRCLE.md | circle_modes_complete |
| 13 | `Patterns/Geometry/MembersCircle.lean` | `twisted_isMember` | WRITE | proposed | R276 | proof_cards/R276_MEMBER-TWISTED.md | modesComplete_of_parseval |
| 14 | `Patterns/Geometry/MembersInterval.lean` | `interval_modes_complete` | WRITE | proposed | R271 | proof_cards/R271_INTERVAL-COMPLETE.md | modesComplete_of_parseval |
| 15 | `Patterns/Geometry/MembersInterval.lean` | `interval_isMember` | WRITE | proposed | R274 | proof_cards/R274_MEMBER-INTERVAL.md | interval_modes_complete |
| 16 | `collapse/collapse-from-observation/CollapseFromObservation/ModalTotalsKept.lean` | `modal_totals_kept` | PLACE | proposed | R221 | MODAL-TOTALS |  |
| 17 | `Patterns/Stage1/ObjectsFramework.lean` | `rate_fixes_no_offset` | PLACE | frozen | R240 | TC-1 rate_fixes_no_offset (unchanged) |  |
| 18 | `Patterns/Stage1/ObjectsFramework.lean` | `account_kept_iff_each_moment_balances` | PLACE | frozen | R114 | TC-2 account_kept_iff_each_moment_balances (unchanged) |  |
| 19 | `Patterns/Stage1/ObjectsFramework.lean` | `onset_lags_decide` | PLACE | frozen | R232 | TC-4 onset_lags_decide (unchanged) |  |
| 20 | `Patterns/Stage1/ObjectsFramework.lean` | `swapped_pairs_not_enough` | PLACE | frozen | R256 | TC-4 swapped_pairs_not_enough (unchanged) |  |
| 21 | `Patterns/Stage1/ObjectsFramework.lean` | `compensation_apart_without_iso` | PLACE | frozen | R120 | TC-2's companion (corr. 27): without ISO the account is kept while a jump and its compensa | account_kept_iff_each_moment_balances |
| 22 | `Patterns/Stage1/ObjectsFramework.lean` | `moments_agree_where_pairing_reaches` | PLACE | frozen | R223 | TC-3's companion (corr. 27): with no CONN the times agree wherever the class of e meets th |  |
| 23 | `Patterns/Stage1/ObjectsFramework.lean` | `offsets_free_between_unreached_groups` | PLACE | frozen | R228 | TC-3's companion (corr. 27): a general counterexample to uniqueness without CONN | swapped_pairs_not_enough |
| 24 | `Patterns/Stage1/ObjectsFramework.lean` | `swapped_pairs_enough_at_most_two_sites` | PLACE | frozen | R257 | TC-4's companion swapped_pairs_enough_at_most_two_sites: ADDITION (SERIES-ALIGN-14 C14-8;  |  |
| 25 | `Patterns/Stage1/ObjectCollapse.lean` | `history_total_kept_iff` | PLACE | proposed | R214 | HISTORY-TOTAL |  |
| 26 | `Patterns/Stage1/ObjectCollapse.lean` | `history_total_kept` | PLACE | proposed | R214 | HISTORY-TOTAL | history_total_kept_iff |
| 27 | `Patterns/Stage1/ObjectCollapse.lean` | `reach_reciprocity` | PLACE | frozen | R244 | OC-1e reach_reciprocity (unchanged) |  |
| 28 | `Patterns/Stage1/ObjectCollapse.lean` | `reach_levelset_continuation` | PLACE | frozen | R241 | OC-1d (i) reach_levelset_continuation, the continuation step with no totals (correction 18 |  |
| 29 | `Patterns/Stage1/ObjectCollapse.lean` | `reach_levelset_no_interior` | PLACE | frozen | R242 | OC-1d (ii) reach_levelset_no_interior, with the totals (correction 18) | reach_levelset_continuation |
| 30 | `collapse/collapse-from-observation/CollapseFromObservation/DefinedOptionsD.lean` | `DERIVE-OPT D-1 to D-10 (the ten definitions)` | PLACE | frozen | R233 | the ten definitions D-1 admitted; D-2 Options; D-3 ofEvent; D-4 Occupied; D-5 Passes; D-6  |  |
| 31 | `Patterns/Stage1/ObjectGranularity.lean` | `pure_time_top_strict` | PLACE | proposed | R217 | LEAST-ATTAINED |  |
| 32 | `Patterns/Stage1/ObjectGranularity.lean` | `internal_readInside` | PLACE | frozen | R167 | c5-1 internal_readInside (Fix 17) |  |
| 33 | `Patterns/Stage1/ObjectGranularity.lean` | `one_direction_phase` | PLACE | frozen | R225 | c5-2 with one_direction_phase |  |
| 34 | `Patterns/Stage1/ObjectGranularity.lean` | `one_direction_least` | PLACE | frozen | R182 | c5-2 one_direction_least |  |
| 35 | `Patterns/Stage1/ObjectGranularity.lean` | `one_direction_attained` | PLACE | frozen | R181 | c5-2 with one_direction_attained |  |
| 36 | `Patterns/Stage1/ObjectGranularity.lean` | `pairing_norm_one_of_phases` | PLACE | frozen | R189 | c5-3 with pairing_norm_one_of_phases |  |
| 37 | `Patterns/Stage1/ObjectGranularity.lean` | `sphere_secant_gt` | PLACE | frozen | R202 | c5-4 sphere_secant_gt |  |
| 38 | `Patterns/Stage1/ObjectGranularity.lean` | `region_filtered_odds` | PLACE | frozen | R248 | OPT-1 region_filtered_odds |  |
| 39 | `Patterns/Stage1/ObjectGranularity.lean` | `action_of_restriction` | PLACE | frozen | R234 | OPT-3's core action_of_restriction (the new content of C6) |  |
| 40 | `Patterns/Stage1/ObjectGranularity.lean` | `region_odds_agree_iff` | PLACE | frozen | R247 | OPT-1, its second statement region_odds_agree_iff (the checker's; joins OPT-1 at T3, FIX-D |  |
| 41 | `Patterns/Stage1/ObjectGranularity.lean` | `removed_yet_agree` | PLACE | frozen | R249 | OPT-1's member class removed_yet_agree (the checker's; frozen with region_odds_agree_iff,  |  |
| 42 | `Patterns/Stage1/ObjectGranularity.lean` | `step_one_number_iff` | PLACE | frozen | R251 | SO-MERGE step_one_number_iff (carded as new, K12) |  |
| 43 | `collapse/collapse-from-observation/CollapseFromObservation/AdmissionLeaves.lean` | `granularity_two_form_period` | PLACE | proposed | R259 | TWO-FORM |  |
| 44 | `collapse/collapse-from-observation/CollapseFromObservation/AdmissionLeaves.lean` | `lineChart_injective` | PLACE | proposed | R259 | TWO-FORM |  |
| 45 | `collapse/collapse-from-observation/CollapseFromObservation/AdmissionLeaves.lean` | `granularity_two_form_on_leaf` | PLACE | proposed | R259 | TWO-FORM |  |
| 46 | `collapse/collapse-from-observation/CollapseFromObservation/AdmissionLeaves.lean` | `every_line_has_a_chart` | PLACE | proposed | R259 | TWO-FORM |  |
| 47 | `minimum-scale/MinimumScale/Killing.lean` | `killing_integration_step` | WRITE | proposed | R272 | proof_cards/R272_KILL-CS.md |  |
| 48 | `minimum-scale/MinimumScale/LeastStepClosed.lean` | `least_step_in_closed_family` | WRITE | proposed | R217 | proof_cards/R217_least_step_in_closed_family.md |  |
| 49 | `minimum-scale/MinimumScale/Return.lean` | `almost_periodic_return` | WRITE | proposed | R262 | proof_cards/R262_ALMOST-PERIODIC.md |  |
| 50 | `Patterns/Math/Packing.lean` | `separated_card_le` | WRITE | proposed | R270 | proof_cards/R270_GRAIN-NUMBER.md |  |
| 51 | `Patterns/Stage1/WfBornRule.lean` | `bin_of_action` | PLACE | proposed | R115 | BINS |  |
| 52 | `Patterns/Stage1/WfBornRule.lean` | `fin_part_satisfiable` | PLACE | proposed | R115 | BINS | bin_of_action |

### ROOT-L part 2: 55 statements, 4 modules

| # | Module | Statement | Kind | State | Row | Card | Calls |
|---|---|---|---|---|---|---|---|
| 1 | `Patterns/Stage1/GeometryWhereWhenWhat.lean` | `WITHIN-OWN (the definitions of DERIVE-APART 3.9)` | PLACE | frozen | R260 | WITHIN-OWN with `apart` an argument (3.9's freeze statement, corrections 4, 5, 22): OneSup |  |
| 2 | `Patterns/Stage1/GeometryWhereWhenWhat.lean` | `centre_smul` | PLACE | proposed | R116 | C1W |  |
| 3 | `Patterns/Stage1/GeometryWhereWhenWhat.lean` | `overlap_factorizes` | PLACE | proposed | R238 | OV-FACTORIZES |  |
| 4 | `Patterns/Stage1/GeometryWhereWhenWhat.lean` | `oneSupport_factor` | PLACE | frozen | R231 | AP-2: ONE-SUPPORT the same after a factor nonzero at every event |  |
| 5 | `Patterns/Stage1/GeometryWhereWhenWhat.lean` | `oneSupport_equiv` | PLACE | frozen | R230 | AP-2: ONE-SUPPORT the same after a bijection of the events |  |
| 6 | `Patterns/Stage1/GeometryWhereWhenWhat.lean` | `disjoint_factor` | PLACE | frozen | R134 | AP-2: disjoint supports the same after a factor nonzero at every event |  |
| 7 | `Patterns/Stage1/GeometryWhereWhenWhat.lean` | `disjoint_own_either` | PLACE | frozen | R135 | AP-1 (a), as corrected (correction 23): (i) => (iv) unless both densities are zero at ever |  |
| 8 | `Patterns/Finite/SeparateReadings.lean` | `separate_readings_match` | PLACE | proposed | R652 | SEPARATE-READINGS |  |
| 9 | `Patterns/Stage1/CollapseMinimumStep.lean` | `least_under_comparison` | PLACE | proposed | R171 | FRZ:least_step_motion |  |
| 10 | `Patterns/Stage1/CollapseMinimumStep.lean` | `space_floor_needs_inside` | PLACE | proposed | R639 | SPACE-FLOOR-INSIDE |  |
| 11 | `Patterns/Stage1/CollapseMinimumStep.lean` | `space_floor_needs_inside_class` | PLACE | proposed | R639 | SPACE-FLOOR-INSIDE | space_floor_needs_inside |
| 12 | `Patterns/Stage1/CollapseMinimumStep.lean` | `bounded_form_no_floor` | PLACE | proposed | R211 | GC4II |  |
| 13 | `Patterns/Stage1/CollapseMinimumStep.lean` | `form_floor_iff` | PLACE | proposed | R211 | GC4II | bounded_form_no_floor |
| 14 | `Patterns/Stage1/CollapseMinimumStep.lean` | `form_energy_bound` | PLACE | proposed | R211 | GC4II |  |
| 15 | `Patterns/Stage1/CollapseMinimumStep.lean` | `form_cap_iff` | PLACE | proposed | R211 | GC4II | form_energy_bound |
| 16 | `Patterns/Stage1/CollapseMinimumStep.lean` | `shares_of_actions` | PLACE | proposed | R640 | LEAST-STEP-ON-DB |  |
| 17 | `Patterns/Stage1/CollapseMinimumStep.lean` | `route_hypotheses_not_nearest` | PLACE | frozen | R197 | c4 NEAREST-IND, GC-2 route_hypotheses_not_nearest (one mode measure for the sequence, Fix  |  |
| 18 | `Patterns/Stage1/CollapseMinimumStep.lean` | `nearest_consistent` | PLACE | frozen | R177 | c4 NEAREST-IND, GC-3 nearest_consistent (with A8 at every k) |  |
| 19 | `Patterns/Stage1/CollapseMinimumStep.lean` | `not_nearest_iff` | PLACE | frozen | R180 | c4 NEAREST-IND, GC-2's class written exactly: not_nearest_iff (the iff on A8 at every k) |  |
| 20 | `Patterns/Stage1/CollapseMinimumStep.lean` | `two_lengths_of_interior` | PLACE | frozen | R206 | c4's class witness K-a two_lengths_of_interior |  |
| 21 | `Patterns/Stage1/CollapseMinimumStep.lean` | `two_lengths_of_unbounded` | PLACE | frozen | R207 | c4's class witness K-b two_lengths_of_unbounded |  |
| 22 | `Patterns/Stage1/CollapseMinimumStep.lean` | `two_lengths_of_flat` | PLACE | frozen | R205 | c4's class witness K-c two_lengths_of_flat |  |
| 23 | `Patterns/Stage1/CollapseMinimumStep.lean` | `translate_pairing` | PLACE | frozen | R203 | c4b BETWEEN: translate_pairing |  |
| 24 | `Patterns/Stage1/CollapseMinimumStep.lean` | `pass_translate` | PLACE | proposed | R143 | FRZ:between_not_nearest | translate_pairing |
| 25 | `Patterns/Stage1/CollapseMinimumStep.lean` | `between_of_cos` | PLACE | frozen | R144 | c4b BETWEEN (GC-2 (b)): between_of_cos, 0 <= eta < 1/2 |  |
| 26 | `Patterns/Stage1/CollapseMinimumStep.lean` | `between_iff_of_cos` | PLACE | frozen | R142 | c4b BETWEEN: between_iff_of_cos (Theta onto R: the iff with eta < 1/2) | between_of_cos |
| 27 | `Patterns/Stage1/CollapseMinimumStep.lean` | `between_not_nearest` | PLACE | frozen | R143 | c4b BETWEEN: between_not_nearest | between_of_cos, pass_translate |
| 28 | `Patterns/Stage1/CollapseMinimumStep.lean` | `share_one_motion_iff` | PLACE | frozen | R199 | SM-1 share_one_motion_iff |  |
| 29 | `Patterns/Stage1/CollapseMinimumStep.lean` | `reader_freq_pos` | PLACE | frozen | R193 | SM-1 reader_freq_pos |  |
| 30 | `Patterns/Stage1/CollapseMinimumStep.lean` | `every_reader_nonneg_iff_inside` | PLACE | frozen | R164 | SM-1 every_reader_nonneg_iff_inside |  |
| 31 | `Patterns/Stage1/CollapseMinimumStep.lean` | `share_every_motion_iff` | PLACE | frozen | R198 | SM-1 share_every_motion_iff | reader_freq_pos, share_one_motion_iff |
| 32 | `Patterns/Stage1/CollapseMinimumStep.lean` | `db_preserved` | PLACE | frozen | R162 | SM-1 db_preserved |  |
| 33 | `Patterns/Stage1/CollapseMinimumStep.lean` | `share_quotient_form` | PLACE | frozen | R200 | SM-1: the check's C1 share_quotient_form (the displayed formula of R3 (i); correction 1) |  |
| 34 | `Patterns/Stage1/CollapseMinimumStep.lean` | `boundary_group_db` | PLACE | frozen | R155 | SM-1: the check's C3 boundary_group_db (the boundary groups; correction 8) |  |
| 35 | `Patterns/Stage1/CollapseMinimumStep.lean` | `whole_kept_per_read_velocity` | PLACE | frozen | R209 | SM-3a whole_kept_per_read_velocity (the check's C6; finitely many modes) |  |
| 36 | `Patterns/Stage1/CollapseMinimumStep.lean` | `retime_pairing` | PLACE | frozen | R194 | SO-READ (how a step converts): retime_pairing |  |
| 37 | `Patterns/Stage1/CollapseMinimumStep.lean` | `retime_readInside` | PLACE | frozen | R195 | SO-READ (how a step converts): retime_readInside |  |
| 38 | `Patterns/Stage1/CollapseMinimumStep.lean` | `retime_time_floor` | PLACE | frozen | R196 | SO-READ (how a step converts): retime_time_floor |  |
| 39 | `Patterns/Stage1/CollapseMinimumStep.lean` | `units_change_step` | PLACE | frozen | R208 | SO-READ (how a step converts): units_change_step |  |
| 40 | `Patterns/Stage1/CollapseMinimumStep.lean` | `least_step_units` | PLACE | frozen | R172 | SO-READ (how a step converts): least_step_units | retime_pairing |
| 41 | `Patterns/Stage1/CollapseMinimumStep.lean` | `boost_inverse` | PLACE | frozen | R149 | SO-READ (how a step converts): boost_inverse |  |
| 42 | `Patterns/Stage1/CollapseMinimumStep.lean` | `db_iff_rest_momentum_zero` | PLACE | proposed | R641 | DB-REST-MOMENTUM | boost_inverse, db_preserved |
| 43 | `Patterns/Stage1/CollapseMinimumStep.lean` | `boost_d_le` | PLACE | frozen | R147 | SO-READ (how a step converts): boost_d_le |  |
| 44 | `Patterns/Stage1/CollapseMinimumStep.lean` | `boost_pure_time` | PLACE | frozen | R152 | SO-READ (how a step converts): boost_pure_time |  |
| 45 | `Patterns/Stage1/CollapseMinimumStep.lean` | `boost_light_along` | PLACE | frozen | R150 | SO-READ (how a step converts): boost_light_along |  |
| 46 | `Patterns/Stage1/CollapseMinimumStep.lean` | `doppler_factor` | PLACE | frozen | R163 | SO-READ (how a step converts): doppler_factor |  |
| 47 | `Patterns/Stage1/CollapseMinimumStep.lean` | `boost_phase` | PLACE | frozen | R151 | SO-READ (how a step converts): boost_phase |  |
| 48 | `Patterns/Stage1/CollapseMinimumStep.lean` | `d_ge_sqrt_interval` | PLACE | frozen | R161 | SO-INTERVAL (the size every reading shares, and its general counterexample): d_ge_sqrt_int |  |
| 49 | `Patterns/Stage1/CollapseMinimumStep.lean` | `boost_to_pure_time` | PLACE | frozen | R154 | SO-INTERVAL (the size every reading shares, and its general counterexample): boost_to_pure |  |
| 50 | `Patterns/Stage1/CollapseMinimumStep.lean` | `boost_to_pure_space` | PLACE | frozen | R153 | SO-INTERVAL (the size every reading shares, and its general counterexample): boost_to_pure |  |
| 51 | `Patterns/Stage1/CollapseMinimumStep.lean` | `pairing_boost` | PLACE | frozen | R188 | SO-READ (how a step converts): pairing_boost | boost_phase |
| 52 | `Patterns/Stage1/CollapseMinimumStep.lean` | `least_step_motion` | PLACE | frozen | R171 | SO-READ (how a step converts): least_step_motion | pairing_boost |
| 53 | `Patterns/Stage1/CollapseMinimumStep.lean` | `least_step_motion_on_db` | PLACE | proposed | R640 | LEAST-STEP-ON-DB | least_step_motion, reader_freq_pos, shares_of_actions |
| 54 | `Patterns/Stage1/CollapseMinimumStep.lean` | `zero_interval_passing` | PLACE | frozen | R210 | SO-INTERVAL (the size every reading shares, and its general counterexample): zero_interval |  |
| 55 | `minimum-scale/MinimumScale/PairingShift.lean` | `pairing_shift_across_occupied` | WRITE | proposed | R190 | proof_cards/R190_pairing_shift_across_occupied.md |  |

### ROOT-L part 3: 59 statements, 12 modules

| # | Module | Statement | Kind | State | Row | Card | Calls |
|---|---|---|---|---|---|---|---|
| 1 | `Patterns/Stage1/CollapseFusion.lean` | `keep_iff_unique` | PLACE | proposed | R216 | KEEP-UNIQUE |  |
| 2 | `Patterns/Stage1/CollapseFusion.lean` | `phase_sources` | PLACE | proposed | R239 | PHASE-SOURCES |  |
| 3 | `Patterns/Stage1/CollapseFusion.lean` | `survival_product` | PLACE | proposed | R255 | SURVIVAL |  |
| 4 | `Patterns/Stage1/CollapseFusion.lean` | `split_share_curved` | PLACE | proposed | R252 | SPLIT-CURVED |  |
| 5 | `Patterns/Stage1/CollapseFusion.lean` | `channel_shares` | PLACE | proposed | R255 | SURVIVAL | survival_product |
| 6 | `Patterns/Stage1/CollapseFusion.lean` | `face_support` | PLACE | proposed | R224 | NO-OUTCOME |  |
| 7 | `Patterns/Stage1/CollapseFusion.lean` | `no_outcome_without_totals` | PLACE | proposed | R224 | NO-OUTCOME | face_support |
| 8 | `Patterns/Round2/AttrAmountOfEnergyC3.lean` | `c3_b_prime` | WRITE | proposed | R630 | proof_cards/R630_c3_b_prime_g_prime.md |  |
| 9 | `Patterns/Round2/AttrAmountOfEnergyC3.lean` | `c3_g_prime` | WRITE | proposed | R630 | proof_cards/R630_c3_b_prime_g_prime.md | signed_one_sided |
| 10 | `Patterns/Stage1/AttrAmountOfEnergy.lean` | `signed_one_sided` | PLACE | proposed | R629 | AOE-C3 |  |
| 11 | `Patterns/Stage1/AttrAmountOfEnergy.lean` | `ratio_dichotomy` | PLACE | proposed | R629 | AOE-C3 |  |
| 12 | `Patterns/Stage1/AttrAmountOfEnergy.lean` | `centre_momentum_every_clock` | PLACE | proposed | R629 | AOE-C3 |  |
| 13 | `Patterns/Stage1/AttrAmountOfEnergy.lean` | `internal_legendre` | PLACE | proposed | R629 | AOE-C3 |  |
| 14 | `Patterns/Stage1/AttrAmountOfEnergy.lean` | `whole_energy` | PLACE | proposed | R629 | AOE-C3 | internal_legendre |
| 15 | `Patterns/Stage1/AttrAmountOfEnergy.lean` | `cq_hasFDerivAt` | PLACE | proposed | R629 | AOE-C3 |  |
| 16 | `Patterns/Stage1/AttrAmountOfEnergy.lean` | `positive_one_sided` | PLACE | proposed | R629 | AOE-C3 |  |
| 17 | `Patterns/Stage1/AttrAmountOfEnergy.lean` | `same_derivative_at_touch` | PLACE | proposed | R629 | AOE-C3 |  |
| 18 | `Patterns/Stage1/AttrAmountOfEnergy.lean` | `positive_first_order` | PLACE | proposed | R629 | AOE-C3 | cq_hasFDerivAt, positive_one_sided, same_derivative_at_touch |
| 19 | `Patterns/Stage1/AttrAmountOfEnergy.lean` | `rest_invariant_superadditive` | PLACE | proposed | R627 | AOE-C1 |  |
| 20 | `Patterns/Stage1/AttrAmountOfEnergy.lean` | `c3x_invariant_kept_iff` | PLACE | frozen | R156 | C3-X (f'') of DERIVE-ENERGY-C3: the exact class, the card's words 'some c keeps it exactly |  |
| 21 | `Patterns/Spaces/Spin/Turn.lean` | `spin_turn_cos_sin` | WRITE | proposed | R428 | proof_cards/R428_SPIN-TURN-ISO.md |  |
| 22 | `Patterns/Spaces/Spin/Turn.lean` | `spin_turn_isometry` | WRITE | proposed | R428 | proof_cards/R428_SPIN-TURN-ISO.md |  |
| 23 | `Patterns/Stage1/AttrStandingWaves.lean` | `AttrStandingWaves.tripPhase_not_implied_general` | PLACE | proposed | R423 | TRIPPHASE-NOT-IMPLIED |  |
| 24 | `Patterns/Stage1/AttrStandingWaves.lean` | `AttrStandingWaves.turn_action_general` | PLACE | proposed | R422 | TURN-ACTION |  |
| 25 | `Patterns/Stage1/AttrStandingWaves.lean` | `change_requires_collapse` | PLACE | proposed | R425 | TURNING-CONST |  |
| 26 | `Patterns/Finite/JointGeneral.lean` | `parity_joint_strict` | WRITE | proposed | R440 | proof_cards/R440_PARITY-JOINT.md |  |
| 27 | `Patterns/Stage1/AttrHandedness.lean` | `exp_involution` | PLACE | proposed | R563 | HAN-EXP-INVOLUTION |  |
| 28 | `Patterns/Stage1/AttrHandedness.lean` | `K2_overtake_reverses` | PLACE | proposed | R567 | K2-OVERTAKE | exp_involution |
| 29 | `Patterns/Stage1/AttrHandedness.lean` | `handed_reading` | PLACE | proposed | R564 | HANDED-READING |  |
| 30 | `Patterns/Stage1/AttrHandedness.lean` | `two_boost_actions` | PLACE | proposed | R566 | TWO-BOOST-ACTIONS | exp_involution |
| 31 | `Patterns/Stage1/AttrHandedness.lean` | `family_rigidity` | PLACE | proposed | R568 | BOOSTED-SHARES |  |
| 32 | `Patterns/Stage1/AttrHandedness.lean` | `boosted_shares` | PLACE | proposed | R568 | BOOSTED-SHARES | family_rigidity |
| 33 | `Patterns/Stage1/AttrHandedness.lean` | `boosted_norm_eigen` | PLACE | proposed | R568 | BOOSTED-SHARES |  |
| 34 | `Patterns/Stage1/AttrHandedness.lean` | `time_lifts_general` | PLACE | proposed | R569 | TIME-LIFTS |  |
| 35 | `Patterns/Stage1/AttrHandedness.lean` | `mirror_form_general` | PLACE | proposed | R570 | MIRROR-FORM-GENERAL |  |
| 36 | `Patterns/Stage1/AttrHandedness.lean` | `wu_from_polarization` | PLACE | proposed | R571 | WU-POLARIZATION |  |
| 37 | `Patterns/Stage1/AttrHandedness.lean` | `one_phase_on_any_clock` | WRITE | proposed | R565 | proof_cards/R565_one_phase_on_any_clock.md |  |
| 38 | `Patterns/Stage1/AttrMixing.lean` | `separable_motion_keeps_each_circulation` | PLACE | proposed | R599 | MIX-C1 |  |
| 39 | `Patterns/Stage1/AttrMixing.lean` | `fixed_energy_path_to_partner` | PLACE | proposed | R600 | MIX-C2 |  |
| 40 | `Patterns/Stage1/AttrMixing.lean` | `neutral_at_every_time_iff` | PLACE | proposed | R601 | MIX-C3 |  |
| 41 | `Patterns/Stage1/AttrMixing.lean` | `uniform_coupling_keeps_total` | PLACE | proposed | R602 | MIX-C4 |  |
| 42 | `Patterns/Stage1/AttrMixing.lean` | `odd_phase_difference` | PLACE | proposed | R603 | MIX-C5 |  |
| 43 | `Patterns/Stage1/AttrMixing.lean` | `partner_and_exchange_table` | PLACE | proposed | R604 | MIX-C6 |  |
| 44 | `Patterns/Stage1/AttrMixing.lean` | `reverse_difference_identity` | PLACE | proposed | R606 | MIX-C7 |  |
| 45 | `Patterns/Stage1/AttrMixing.lean` | `reverse_difference_two_modes` | PLACE | proposed | R606 | MIX-C7 | reverse_difference_identity |
| 46 | `Patterns/Stage1/AttrMixing.lean` | `reverse_difference_fourier` | PLACE | proposed | R606 | MIX-C7 |  |
| 47 | `Patterns/Spaces/ChargeAction.lean` | `charge_action_euler_lagrange` | WRITE | proposed | R469 | proof_cards/R469_SL-EULER.md |  |
| 48 | `Patterns/Stage1/SpaceCharge.lean` | `modal_spectrum_realizable` | PLACE | proposed | R463 | MODAL-REALIZABLE |  |
| 49 | `Patterns/Analysis/ReceiversGeneral.lean` | `stationary_branch_exists` | WRITE | proposed | R525 | proof_cards/R525_stationary_branch_exists.md |  |
| 50 | `Patterns/Stage1/AttrExclusion.lean` | `AttrExclusion.class_volumes_add` | PLACE | proposed | R541 | EXC-C2 |  |
| 51 | `Patterns/Stage1/AttrExclusion.lean` | `AttrExclusion.slot_symmetric_commutes` | PLACE | proposed | R540 | EXC-C1 |  |
| 52 | `Patterns/Stage1/AttrExclusion.lean` | `AttrExclusion.repeated_state_lift` | PLACE | proposed | R546 | EXC-C7 |  |
| 53 | `Patterns/Stage1/AttrExclusion.lean` | `AttrExclusion.kind_character` | PLACE | proposed | R543 | EXC-C4 |  |
| 54 | `Patterns/Stage1/AttrExclusion.lean` | `AttrExclusion.block_exchange_sign` | PLACE | proposed | R544 | EXC-C5 |  |
| 55 | `Patterns/Stage1/AttrExclusion.lean` | `AttrExclusion.invariant_pair_sign` | PLACE | proposed | R542 | EXC-C3 |  |
| 56 | `Patterns/Stage1/AttrExclusion.lean` | `AttrExclusion.filled_family` | PLACE | proposed | R548 | EXC-C9 |  |
| 57 | `Patterns/Stage1/AttrExclusion.lean` | `AttrExclusion.release_route_stops` | PLACE | proposed | R547 | EXC-C8 |  |
| 58 | `Patterns/Stage1/AttrExclusion.lean` | `one_body_det` | WRITE | proposed | R552 | proof_cards/R552_one_body_det.md |  |
| 59 | `Patterns/Stage1/AttrExclusion.lean` | `su2_characters_trivial` | WRITE | proposed | R553 | proof_cards/R553_su2_characters_trivial.md |  |

### ROOT-L part 4: 65 statements, 25 modules

| # | Module | Statement | Kind | State | Row | Card | Calls |
|---|---|---|---|---|---|---|---|
| 1 | `Patterns/Stage1/AttrMagnetism.lean` | `path_comparison_centre_force` | PLACE | proposed | R582 | P7-CENTRE-FORCE |  |
| 2 | `Patterns/Stage1/AttrMagnetism.lean` | `m1_gauge` | PLACE | proposed | R582 | P7-CENTRE-FORCE |  |
| 3 | `Patterns/Stage1/AttrMagnetism.lean` | `calibrated_momentum_rate` | PLACE | proposed | R582 | P7-CENTRE-FORCE | path_comparison_centre_force |
| 4 | `Patterns/Stage1/AttrMagnetism.lean` | `uniform_drive_impulse` | PLACE | proposed | R582 | P7-CENTRE-FORCE | path_comparison_centre_force |
| 5 | `Patterns/Stage1/AttrMagnetism.lean` | `path_angle_loop` | PLACE | proposed | R582 | P7-CENTRE-FORCE |  |
| 6 | `Patterns/Stage1/AttrMagnetism.lean` | `independently_preparable_joint_readings` | PLACE | proposed | R587 | JOINT-READINGS |  |
| 7 | `Patterns/Stage1/AttrMagnetism.lean` | `sampled_readout_general` | PLACE | proposed | R588 | SAMPLED-READOUT |  |
| 8 | `Patterns/Stage1/AttrMagnetism.lean` | `susceptibility_identity` | PLACE | proposed | R590 | SUSCEPTIBILITY |  |
| 9 | `Patterns/Stage1/AttrMagnetism.lean` | `curl_has_no_source` | PLACE | proposed | R591 | CURL-NO-SOURCE |  |
| 10 | `Patterns/Stage1/AttrMagnetism.lean` | `sampled_pair_moments` | PLACE | proposed | R588 | SAMPLED-READOUT | sampled_readout_general |
| 11 | `Patterns/Stage1/AttrMagnetism.lean` | `susceptibility_signs` | PLACE | proposed | R590 | SUSCEPTIBILITY | path_angle_loop, susceptibility_identity |
| 12 | `Patterns/Stage1/AttrAntiparticle.lean` | `Anti.continued_readings_general` | PLACE | proposed | R613 | ANTI-C1 |  |
| 13 | `Patterns/Stage1/AttrAntiparticle.lean` | `Anti.modal_room_general` | PLACE | proposed | R614 | ANTI-C3 |  |
| 14 | `Patterns/Stage1/ForceElectrostaticOverlap.lean` | `Charge.registered_angle_not_charge` | PLACE | proposed | R100 | CU2 |  |
| 15 | `Patterns/Stage1/ForceElectrostaticOverlap.lean` | `like_pair` | PLACE | frozen | R218 | LF-4 (msg_926's cancellation, in general): like_pair (one of the seven declarations named  |  |
| 16 | `Patterns/Stage1/ForceElectrostaticOverlap.lean` | `mirror_pair` | PLACE | frozen | R219 | LF-4 (msg_926's cancellation, in general): mirror_pair (one of the seven declarations name |  |
| 17 | `Patterns/Stage1/ForceElectrostaticOverlap.lean` | `circular_iff_no_mirror_cross` | PLACE | frozen | R117 | LF-4 (msg_926's cancellation, in general): circular_iff_no_mirror_cross (one of the seven  |  |
| 18 | `Patterns/Stage1/ForceElectrostaticOverlap.lean` | `e4i_iff_parity` | PLACE | frozen | R137 | RA-1 (the sign table of every route): e4i_iff_parity |  |
| 19 | `Patterns/Stage1/ForceElectrostaticOverlap.lean` | `equal_sizes_iff_parity` | PLACE | frozen | R140 | RA-1 (the sign table of every route): equal_sizes_iff_parity |  |
| 20 | `Patterns/Stage1/ForceElectrostaticOverlap.lean` | `route_a_reversal_iff` | PLACE | frozen | R250 | RA-2 route_a_reversal_iff (with offsetAlong_eq, S_sub, S_add, sum_pos_of and the check's s |  |
| 21 | `Patterns/Stage1/ForceElectrostaticOverlap.lean` | `stationary_odd` | PLACE | frozen | R254 | RA-3 (the stationary point): stationary_odd |  |
| 22 | `Patterns/Stage1/ForceElectrostaticOverlap.lean` | `stationary_interaction_even` | PLACE | frozen | R254 | RA-3 (the stationary point): stationary_interaction_even | stationary_odd |
| 23 | `Patterns/Stage1/ForceElectrostaticOverlap.lean` | `tilted_mean_mono` | PLACE | frozen | R258 | RA-4 tilted_mean_mono (statement unchanged) |  |
| 24 | `Patterns/Stage1/ForceGravityOverlap.lean` | `offset_zero_on_region_iff_factor_const` | PLACE | frozen | R229 | LF-2 offset_zero_on_region_iff_factor_const (restated; its reading: a factor that is a fun |  |
| 25 | `forces/Forces/Shared/OddsOffset.lean` | `odds_centre_offset_every_wave` | WRITE | proposed | R268 | proof_cards/R268_F2.md |  |
| 26 | `forces/Forces/Shared/OddsOffset.lean` | `tilted_mean_strict` | WRITE | proposed | R284 | proof_cards/R284_TILT-STRICT.md | odds_centre_offset_every_wave |
| 27 | `Patterns/Stage1/ForceStrongOverlap.lean` | `domain_tests_general` | PLACE | proposed | R264 | C3-DOMAIN |  |
| 28 | `Patterns/Stage1/UnitElectricCharge.lean` | `Charge.closed_height` | PLACE | proposed | R532 | C-U1 |  |
| 29 | `Patterns/Stage1/SpaceColour.lean` | `trip_readings` | PLACE | proposed | R484 | TRIP-READINGS |  |
| 30 | `Patterns/Stage1/SpaceColour.lean` | `colour_wave_cone` | PLACE | proposed | R481 | COLOUR-CONE |  |
| 31 | `Patterns/Stage1/SpaceColour.lean` | `line_count_iff` | PLACE | proposed | R482 | COLOUR-LINES |  |
| 32 | `Patterns/Stage1/SpaceColour.lean` | `colour_forward_rows` | PLACE | proposed | R483 | COLOUR-ROWS |  |
| 33 | `Patterns/Stage1/SpaceColour.lean` | `colour_wave_scale_invariance` | PLACE | proposed | R483 | COLOUR-ROWS |  |
| 34 | `Patterns/Analysis/FlavourGeneral.lean` | `phase_safe_reading` | WRITE | proposed | R492 | proof_cards/R492_PHASE-SAFE.md |  |
| 35 | `Patterns/Analysis/FlavourGeneral.lean` | `carried_action_substitution` | WRITE | proposed | R493 | proof_cards/R493_CARRIED-ACTION.md |  |
| 36 | `Patterns/Analysis/FlavourGeneral.lean` | `tag_share_general` | WRITE | proposed | R494 | proof_cards/R494_TAG-SHARE.md |  |
| 37 | `Patterns/Analysis/FlavourGeneral.lean` | `flavour_timing_invariant` | WRITE | proposed | R495 | proof_cards/R495_TIMING-INVARIANT.md |  |
| 38 | `Patterns/Analysis/FlavourGeneral.lean` | `flight_own_time_limit` | WRITE | proposed | R499 | proof_cards/R499_flight_own_time_limit.md |  |
| 39 | `Patterns/Analysis/FlavourGeneral.lean` | `profile_matrix_general` | WRITE | proposed | R496 | proof_cards/R496_PROFILE-MATRIX.md |  |
| 40 | `Patterns/Geometry/ModalEvolution.lean` | `free_quadrature_evolution` | WRITE | proposed | R497 | proof_cards/R497_FREE-QUAD.md |  |
| 41 | `Patterns/Spaces/Spin/HopfCoordinates.lean` | `roundLaplacian_eq_hopf_operator` | WRITE | proposed | R475 | proof_cards/R475_LAPLACE-BELTRAMI.md | GEO definitions |
| 42 | `Patterns/Spaces/Spin/Signs.lean` | `turn_signs_agree` | WRITE | proposed | R474 | proof_cards/R474_TURN-SIGNS.md |  |
| 43 | `Patterns/Spaces/Spin/Squashed.lean` | `squashed_character_dispersion` | WRITE | proposed | R473 | proof_cards/R473_SQUASHED.md | roundLaplacian_eq_hopf_operator |
| 44 | `Patterns/Analysis/ReceiversGeneral.lean` | `receiver_circle_modes_general_vi` | WRITE | proposed | R516 | proof_cards/R516_receiver_circle_modes_general_vi.md |  |
| 45 | `Patterns/Analysis/ReceiversGeneral.lean` | `receiver_circle_modes_general_vii` | WRITE | proposed | R517 | proof_cards/R517_receiver_circle_modes_general_vii.md |  |
| 46 | `Patterns/Analysis/ReceiversGeneral.lean` | `off_image_no_signal` | WRITE | proposed | R748 | proof_cards/R748_off_image_no_signal.md |  |
| 47 | `Patterns/Stage1/QuarkAttributes.lean` | `whole_charge_range` | PLACE | proposed | R446 | WHOLE-CHARGE-RANGE |  |
| 48 | `quarks/Quarks/Down/ElectricGeneral.lean` | `delta_inverse_general` | WRITE | proposed | R447 | proof_cards/R447_DELTA-INVERSE.md |  |
| 49 | `Patterns/Stage1/QuarkUp.lean` | `QuarkUp.capacity` | PLACE | proposed | R707 | CAPACITY |  |
| 50 | `Patterns/Stage1/QuarkUp.lean` | `countBound` | PLACE | proposed | R708 | CHARGED-PRODUCTS-BOUND |  |
| 51 | `Patterns/Stage1/QuarkUp.lean` | `QuarkUp.noPartReading` | PLACE | proposed | R714 | NO-PART-READING |  |
| 52 | `quarks/Quarks/Top/WholesGeneral.lean` | `sign_inversion_all` | WRITE | proposed | R735 | proof_cards/R735_sign_inversion_all.md |  |
| 53 | `Patterns/Finite/RanksGeneral.lean` | `widen_coding` | WRITE | proposed | R732 | proof_cards/R732_widen_coding.md |  |
| 54 | `particle-patterns/ParticlePatterns/Unrouted.lean` | `unrouted_no_reading_of_empty` | PLACE | proposed | R745 | UNROUTED |  |
| 55 | `Patterns/Stage1/PatternFlavour.lean` | `placements_agree_without_index_reading` | PLACE | proposed | R763 | FLAVOUR-C1 |  |
| 56 | `Patterns/Stage1/PatternFlavour.lean` | `matched_placement_count` | PLACE | proposed | R763 | FLAVOUR-C1 |  |
| 57 | `Patterns/Stage1/PatternFlavour.lean` | `rate_window_set` | PLACE | proposed | R764 | FLAVOUR-C2 |  |
| 58 | `Patterns/Stage1/PatternFlavour.lean` | `rate_windows_fix_no_spacing` | PLACE | proposed | R764 | FLAVOUR-C2 |  |
| 59 | `Patterns/Stage1/PatternInertia.lean` | `nuisance_rank_any` | PLACE | proposed | R772 | NUISANCE-RANK |  |
| 60 | `Patterns/Stage1/PatternInertia.lean` | `sum_fixes_no_part` | PLACE | proposed | R777 | SUM-FIXES-NO-PART |  |
| 61 | `Patterns/Stage1/PatternInertia.lean` | `se_sum_bound` | WRITE | proposed | R773 | proof_cards/R773_se_sum_bound.md |  |
| 62 | `Patterns/Stage1/ParticleElectron.lean` | `stable_iff_no_separating_option` | PLACE | proposed | R787 | D2-STABLE-IFF | no_outcome_without_totals |
| 63 | `Patterns/Stage1/ParticleElectron.lean` | `constants_procedure` | PLACE | proposed | R791 | ELECTRON-FREEZE |  |
| 64 | `Patterns/Stage1/ParticleTau.lean` | `energy_closed` | PLACE | proposed | R797 | ENERGY-CLOSED |  |
| 65 | `Patterns/Stage1/ParticleHiggs.lean` | `store_pairing_bound_and_freedom` | WRITE | proposed | R815 | proof_cards/R815_store_pairing_bound_and_freedom.md |  |

### ROOT-G part 1: 30 statements, 11 modules

| # | Module | Statement | Kind | State | Row | Card | Calls |
|---|---|---|---|---|---|---|---|
| 1 | `Proofs/General/CircumstancesInertia.lean` | `inertia_clause_every_direction` | WRITE | proposed | R631 | proof_cards/R631_inertia_clause_every_direction.md |  |
| 2 | `Proofs/General/ChangeOfFrame.lean` | `turn_angle_every_direction` | PLACE | proposed | R574 | TURN-ANGLE-EVERY-DIRECTION |  |
| 3 | `Proofs/General/ChangeOfFrame.lean` | `change_of_frame_every_direction` | PLACE | proved | R573 | C4 change_of_frame_every_direction, with (iv) as correction 10 freezes it |  |
| 4 | `Proofs/General/ScaleRods.lean` | `joinedRods_det` | WRITE | proposed | R263 | proof_cards/R263_joinedRods_det.md |  |
| 5 | `Proofs/General/ScaleRods.lean` | `joinedRods_heldMetric` | WRITE | proposed | R263 | proof_cards/R263_joinedRods_det.md | joinedRods_det |
| 6 | `Proofs/General/AtOnceGeneral.lean` | `shared_time_one_energy_factor` | PLACE | proposed | R131 | D5:shared_time_one_energy_factor |  |
| 7 | `Proofs/General/AtOnceGeneral.lean` | `free_iff_lamb` | PLACE | proposed | R123 | D5:free_iff_lamb |  |
| 8 | `Proofs/General/AtOnceGeneral.lean` | `member_leaves_compact` | PLACE | proposed | R126 | D5:member_leaves_compact |  |
| 9 | `Proofs/General/AtOnceGeneral.lean` | `no_energy_factor_at_crossing` | PLACE | proposed | R128 | D5:no_energy_factor_at_crossing |  |
| 10 | `Proofs/General/AtOnceGeneral.lean` | `reading_as_covector` | PLACE | proposed | R129 | D5:reading_as_covector |  |
| 11 | `Proofs/General/AtOnceGeneral.lean` | `regridding_keeps_balance_iff` | PLACE | proposed | R130 | D5:regridding_keeps_balance_iff |  |
| 12 | `Proofs/General/AtOnceGeneral.lean` | `energy_part_iff_affine` | PLACE | proposed | R122 | D5:energy_part_iff_affine |  |
| 13 | `Proofs/General/AtOnceGeneral.lean` | `momentum_map_from_push` | PLACE | proposed | R127 | D5:momentum_map_from_push |  |
| 14 | `Proofs/General/AtOnceGeneral.lean` | `kept_along_every_place_direction_iff` | PLACE | proposed | R125 | D5:kept_along_every_place_direction_iff |  |
| 15 | `Proofs/General/AtOnceGeneral.lean` | `kept_along_every_event_direction_iff` | PLACE | proposed | R124 | D5:kept_along_every_event_direction_iff |  |
| 16 | `Proofs/General/AtOnceN.lean` | `at_once_at_N_clock_rates` | PLACE | proposed | R121 | D5:at_once_at_N_clock_rates |  |
| 17 | `Proofs/General/BeyondStretch.lean` | `decomposition_on_stretch` | PLACE | proposed | R236 | OSG-S2 |  |
| 18 | `Proofs/General/CausalBoundaryJoin.lean` | `join_of_own_surface_and_registration_edge` | PLACE | frozen | R168 | c4.2 join_of_own_surface_and_registration_edge (JOIN-1) |  |
| 19 | `Proofs/General/CausalBoundaryJoin.lean` | `boundary_from_total_overlap` | PLACE | proposed | R671 | UG-1 |  |
| 20 | `Proofs/General/MeetingClass.lean` | `crossing_of_negative_derivative` | PLACE | proposed | R185/R186 (general form) | FRZ:own_surface_met_at_a_place |  |
| 21 | `Proofs/General/MeetingClass.lean` | `passage_time` | PLACE | frozen | R191 | Card A (MC-3, the finite own time): passage_time |  |
| 22 | `Proofs/General/MeetingClass.lean` | `meets_at_finite_own_time` | PLACE | frozen | R174 | Card A (MC-3): meets_at_finite_own_time |  |
| 23 | `Proofs/General/MeetingClass.lean` | `meets_before_zero` | PLACE | frozen | R176 | Card C (MC-6, before Z): meets_before_zero |  |
| 24 | `Proofs/General/MeetingClass.lean` | `level_where_share_rises_of_unbounded` | PLACE | frozen | R173 | Card B (MC-5, still arrangements, from no bound alone): the check's level_where_share_rise |  |
| 25 | `Proofs/General/RainbowEdge.lean` | `own_surface_along_quantum_path` | PLACE | frozen | R184 | RE-1 own_surface_along_quantum_path, with conjunct (E) in K1's form (C20) |  |
| 26 | `Proofs/General/RainbowEdge.lean` | `own_surfaces_same_iff` | PLACE | frozen | R187 | K3 own_surfaces_same_iff (the check's; cited, not part of RE-1) |  |
| 27 | `Proofs/General/RainbowEdge.lean` | `inside_sets_same_iff` | PLACE | frozen | R166 | K4 inside_sets_same_iff (the check's; cited, not part of RE-1) |  |
| 28 | `Proofs/General/RulersAllCarriers.lean` | `family_turn_ge_linear` | PLACE | frozen | R165 | G-RB2 family_turn_ge_linear: the family member's turn per revolution is at least pi g (a + |  |
| 29 | `Proofs/General/RulersAllCarriers.lean` | `orbit_turn_ge_linear_sub_RM` | PLACE | frozen | R183 | G-RB3 orbit_turn_ge_linear_sub_RM: every rulers of the bound turns at least pi g (a + p) - | family_turn_ge_linear |
| 30 | `Proofs/General/EdgeClock.lean` | `clock_map` | PLACE | proposed | R672 | UG-2 |  |

**Waiting on their root (not in a part):** `distinguishable_times` (R213): ROOT PENDING (SPEC H4: one file over both roots, or Patterns/Stage1/GranularityTheGrainChains.lean with a copy of grain_sites (ii)); `distinguishable_placements` (R213): ROOT PENDING (SPEC H4: one file over both roots, or Patterns/Stage1/GranularityTheGrainChains.lean with a copy of grain_sites (ii)); `d_le_dist` (R213): ROOT PENDING (SPEC H4: one file over both roots, or Patterns/Stage1/GranularityTheGrainChains.lean with a copy of grain_sites (ii)); `odds_join_iff_filtered` (R226): ROOT PENDING (the author's B10: ROOT-L Patterns/Stage1/WfBornRule.lean or a ROOT-G Proofs/Odds file).

## 5. The new statements: the form written for each card, and the cards not written

| Card | Statement(s) | The form (told, rule 9) |
|---|---|---|
| R271 | `modesComplete_of_parseval`, `interval_modes_complete` | GEN-PARSEVAL as the gate rewrote it; D is linear on the admitted profiles (D : Q.admitted →ₗ W, the card's 'linear on Q.admitted'); the instance on the frozen intervalForm, on the admitted C¹ core (part (b), beyond the core, is HOLD). |
| R274 | `interval_isMember` | On the frozen intervalForm, every finite-dimensional V and orthonormal basis. |
| R265 | `circle_modes_complete` | On the frozen circleForm (twisted = false), the admitted C¹ core; part (b) HOLD. |
| R273 | `circle_isMember` | IsMember of the frozen circleForm (twisted = false). |
| R276 | `twisted_isMember` | IsMember of the frozen circleForm (twisted = true). |
| R475 | `roundLaplacian_eq_hopf_operator` | (1) F of class C² on an open set holding S³ (the card: 'C² near S³'); hopf's pair written as a point of Fin 2 → ℂ for roundLaplacian; L_g a definition (hopfLaplacian, frozen with the row). (2) NARROWER THAN THE CARD'S WORDS, told: Φ = G ∘ hopf with G of class C² and of character k (the card: Φ admitted, which is C¹ only; L_g Φ needs second derivatives); Ψ admitted. |
| R473 | `squashed_character_dispersion` | Δ_λ = Δ_K + (λ⁻² − 1) X_ξ² with X_ξ² the second derivative along the right circles (definitions rightCircleSq, squashedLaplacian, frozen with the row); the equivalence on S³ for every smooth F of character k, and the shift of an eigenvalue l(l + 2) of −Δ_K by (λ⁻² − 1)k² for every l. That −Δ_K has exactly the eigenvalues l(l + 2), l = |k| + 2h, is R275 (HOLD, the Mathlib gap); the statement does not assume it. |
| R268 | `odds_centre_offset_every_wave` | Every finite ι, every real vector space E of places, p ≥ 0, w ≥ 0 with Σp > 0 and Σpw > 0; (i) written with the covariance spelled out; root: the card's (ROOT-L), SPEC F-2 says the gr root (the controller decides). |
| R284 | `tilted_mean_strict` | T(a) a let; (3) as: no affine function agrees with T on any nonempty open set. |
| R270 | `separated_card_le` | The general packing bound only. Its instance (the page's C3 data: N_a(8 E_cap,O/(ħ(1 − η))) modes on space a) is not written: N_a has no Lean definition on file; it is written beside granularity-the-grain's Lean once it has one. |
| R428 | `spin_turn_cos_sin`, `spin_turn_isometry` | (1) N a continuous linear map with N ∘ N = id, NormedSpace.exp (no completeness asked, as the card says); (2) N a linear map (wider than the card's continuous one), symmetric, N ∘ N = id. |
| R440 | `parity_joint_strict` | In the register's namespace Patterns.Finite.JointGeneral. |
| R474 | `turn_signs_agree` | Over a field (the card says 'any division ring'; the tensor products need a commutative ring; ℂ on file); D_out = D_orb ⊗ (⨂_k D_k) as TensorProduct.map with PiTensorProduct.map; the hypotheses ε ∈ {1, −1} and z central are not needed and are left out (wider). |
| R553 | `su2_characters_trivial` | Every monoid homomorphism SU(2) → ℂˣ. |
| R773 | `se_sum_bound` | Every probability space, every finite family in L², the variance of Mathlib. |
| R815 | `store_pairing_bound_and_freedom` | (iii) under 0 < E_H and every E_f > 0, as the card says; ι finite. |
| R735 | `sign_inversion_all` | The gate's general form: injective readings iff K's map injective; otherwise two rates with the same readings; the square instance as det ≠ 0 for every square K'. |
| R732 | `widen_coding` | The gate's restatement (every share i); the affine family's dimension as the finrank of the kernel of the column sums on Fin N → Fin N → ℝ; invertible iff det ≠ 0. |
| R565 | `one_phase_on_any_clock` | Every index type of components; q continuous. |
| R630 | `c3_b_prime`, `c3_g_prime` | Two theorems, each one line as the gate says: c3_b_prime (the HasFDerivAt.comp step, at y = k·w) and c3_g_prime (signed_one_sided at kv′ = 2q0 − kv). |
| R516 | `receiver_circle_modes_general_vi` | u : ℝ → ℝ → ℂ of class C² in both variables, 2π-periodic, the equation in deriv form; z_n by Mathlib's fourierCoeffOn on [0, 2π]. |
| R517 | `receiver_circle_modes_general_vii` | The general mean only; the card's instance clause (cycle_mean's reading) is at its place of use. |
| R525 | `stationary_branch_exists` | Exactly stationary_receiver's hypotheses hd, h0, hbranch, as the card says. |
| R748 | `off_image_no_signal` | As the card says. |
| R272 | `killing_integration_step` | The carrier's orthonormal derivatives as data, V a real inner-product space (a complex one is one by restriction of scalars). |
| R496 | `profile_matrix_general` | (1) every m, n ≥ 1; (2) WITH ONE HYPOTHESIS THE CARD DOES NOT LIST, told: C symmetric (C.IsSymm): without it d/dτ(E_F + H_int) has the extra term Iε ẋᵀ(C − Cᵀ)x/2 and the stated rate is false; I > 0 and ω_j > 0 are not needed and are left out (wider). |
| R262 | `almost_periodic_return` | Countable ι with measurable singletons, every measure, 0 < Q. |
| R190 | `pairing_shift_across_occupied` | As the card says (almost every occupied mode). |
| R217 | `least_step_in_closed_family` | As the card says (every closed S). |
| R492 | `phase_safe_reading` | E_n a let; (ii) with A_n written out. |
| R493 | `carried_action_substitution` | g positive and C¹ on |V| < c, V continuous inside; τ(t) = ∫ g(V); T_t written as g² T_τ inline. |
| R494 | `tag_share_general` | Ω ≠ 0 as the card says; the k-th coefficient as a sum over m, n with n − m = k. |
| R495 | `flavour_timing_invariant` | For x : FlavourFEModes as the card says; (c) as a separate implication. |
| R497 | `free_quadrature_evolution` | Two conjuncts: every ω (the general quadrature) and the family ω_n = nω₁ giving evolveF. |
| R499 | `flight_own_time_limit` | For V ≥ C the 'iff' rests on Lean's sqrt convention (the card marks it). |
| R263 | `joinedRods_det`, `joinedRods_heldMetric` | Two statements: the determinant in every dimension (the joined rods as a linear map L with L = joinedRods), and the three-coordinate matrix in an orthonormal basis equal to heldMetric (1/Γ²) (heldMetric is on Fin 3 → ℝ). |
| R631 | `inertia_clause_every_direction` | The gate's REWRITE: variable_every_direction's hypotheses with the off totals; in the gr root. |
| R447 | `delta_inverse_general` | 0 < N added, as the card says (family_inverse_goal asks 0 < shares). |
| R469 | `charge_action_euler_lagrange` | u of class C² on the closed rectangle, fixed ends on [t₀, t₁]; S a definition (chargeAction, frozen with the row); stationarity as zero derivative of s ↦ S(u + s h) for every smooth h with compact support inside the open rectangle; (ii) for every n, e ≠ 0 and A twice differentiable. |
| R552 | `one_body_det` | The tensor power as functions of N slots (the card's words); Π₋, the product state, slot_i and the pairing as four definitions frozen with the row. |

**Not written (7 cards), each with its reason:**

- **R267**: E4-STRUCT: members (ii) 'the dependence on the charges', (iii) 'the inverse square beyond the spread at laboratory separations' and (v) 'alpha fixes an unfixed coefficient' are words on the card; each needs a mathematical form (a definitions decision, T1/SPEC E-4) before the structure can be written; R268's offset (written here) is its input.
- **R279**: RATIO-CIRCLE: 18b and 19 need the pairing A_P(alpha, tau) on a circle Form and the turn T about an axis at angle theta acting on functions of S3; neither is a Lean definition on file; not written in this round's budget.
- **R501**: INERTIA-ADMITTED: (i) to (iii) need K_I's energy over modal data and TRIP-DOMAIN's D-SPACE reading of wave_exists_iff_int as Lean definitions; R273 (written here) and R463 (placed) come first; (iv) is HOLD; not written in this round's budget.
- **R523**: uniform_turning_receiver: the card's class is countable (Countable iota, summable families 'to be fixed in the freeze'); JQ and the total are Fintype sums in the draft (GeneralBatch4.lean:1426, finite form, proved and checked); the countable form needs tsum definitions decided first.
- **R555**: channel_filling: E_minus as the least distinct-slot energy over configurations of a rank-D lattice, and F_N, are words on the card; the configuration set needs a definition first; not written in this round's budget.
- **R589**: joint_turn_axial_balance: the bracket algebra ({S_a, S_b} = eps_abc S_c, the motion dF/dt = {F, H}) and IS-JM have no Lean definition on file; not written in this round's budget.
- **R644**: whole_kept_not_each_mode: the class (an action density a with integral n hbar and the bound |a V + C^2 D| <= C a, D from psi on n >= 2 coordinates) needs its definitions written first (size L); not written in this round's budget.

## 6. For the project manager (nothing changed)

- **R220 `modal_energy_sum` and R238 `overlap_factorizes`:** the gate says each is restated before its freeze (R220 on c2's class, QuadraticForm with IsMember as a hypothesis; R238 as PairingData's FACTOR instance, after_overlap Fix 32). The restated texts are not on file; the rows carry the text as proved (state `proposed`). Decide: freeze as proved, or have the writer restate (then a new text and hash, re-frozen).
- **R229 `offset_zero_on_region_iff_factor_const`:** kept as frozen; the gate notes a re-freeze once it is restated on F-2's definitions (R268, written here).
- **R241 `reach_levelset_continuation`:** FROZEN.json's text stands (the core file still shows hZc).
- **R168, R184:** each carries one conjunct that is Mathlib's `IsPreconnected.intermediate_value₂` word for word; the rows are FROZEN.json's, kept: keep the conjunct as its one-line proof or drop it (a re-freeze).
- **R567 `K2_overtake_reverses`:** proposed as its own row (the checker's text); its home as conjunct (iii) of `two_boost_actions` waits on H2 in the SPEC (the gate).
- **R672 `clock_map`:** its private steps `beyond_iff`, `sameEdge_iff`, `epsOwn_eq_iff` go with it into its module (not rows; the gate counted none).
- **R573** keeps its FROZEN.json row (state `proved`; CHECK-PROVE-ROW-50 PASS): its placement is the next step. **R574 `turn_angle_every_direction`:** the text of `prove_row50\Row50Angle.lean`, proposed with row 50.
- **The private steps** (11, marked `private_step`): `pass_translate` and `least_under_comparison` are in the round-3 core files as NOT MERGED (PROOF_BATCH_NOTES); the gate now places them as private steps of their callers; proposed here as rows so their text is fixed.
- **R268's root** is named twice (SPEC F-2: the gr root; the audit: ROOT-L); proposed in ROOT-L as the card says; R284 follows it.
- **R213 (three call chains) and R226:** rows proposed, not in a part: SPEC H4 and the author's B10 decide the root.
- **The 44 new statements were written by FREEZE-PREP-5 from the cards**: an independent check (CHECK-FREEZE) reads each against its card before the freeze, as round 2 did.
- **Seven GO cards are not written** (section 5): R267, R279, R501, R523, R555, R589, R644; each needs a definition decided first (or more budget); their Lean definitions are the next step, before a freeze.
- **A second `lake.exe`, not FREEZE-PREP-5's, ran** while the gr root file was elaborated (17:34 to 17:42); each run here waited only at its start.

## 7. No watering down (rule 9), told

No statement is written weaker than its card or its proof on file, with two exceptions told here: **R475 (2)** is stated for Φ = G ∘ hopf with G of class C² (the card says 'Φ admitted', which the frozen definition makes C¹, where L_g Φ is not defined); **R496 (2)** carries C symmetric, without which the card's rate is false (computed: the extra term Iε ẋᵀ(C − Cᵀ)x/2). Three placements are restricted, as the gate directs and for its reasons (R130: (ii) a duplicate; R671: (i) rfl, (ii) a duplicate; R547: (ii′) rests on the GAP `coupling`, R551); their proofs on file stay at full strength. Wider than the card (hypotheses left out because the proof does not need them): R474, R428 (2), R496 (2) (I > 0, ω_j > 0). The instance of R270 and the instance clause of R517 are not written (section 5), not dropped.

## 8. Premises, laws and established physics

Every new statement is mathematics; the physical premises of its use enter as hypotheses, labelled on its card (W1, W2 sections 6 and 7): H_ADD and DN_exhaust (UNTRACED, R447); MX-P05 (IMPORT) and MX-P06 (UNTRACED) behind R493 and R499's clock; the receiver's equation as the page labels it (R516); variable_every_direction's hypotheses (R631) as the gr root states them. Laws introduced: none. Rule 8: R631 and R263 sit in the gr root; neither assumes one clock rate for every observer, and nothing here narrows a statement toward general relativity's premise.

## 9. Tokens

About 340,000 tokens (estimated from the session; the harness's own figure is not visible to this agent), within the brief's budget of about 450,000.
