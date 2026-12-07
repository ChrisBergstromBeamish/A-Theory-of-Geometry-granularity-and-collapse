**State: DONE, Sun 6 December 2026, 18:19 to 18:42 PST (by `date`), on the 2026 Laptop.** LEAN-WRITER-5G, the one Lean writer of the gr root `LEAN\gemini` for this task. It used template T4 of `specs\THEORY_STEP_BRIEFS.md`, with T2 of the series file and the last section of `specs\PRE_PROOF_GATE.md`. This is stage 1 of the proof batch, on the author's go (msg_1464: "Yes."). Work files: `reviews\LEAN-WRITER-5G_work\`. State file: `reviews\LEAN-WRITER-5G_STATE.md`.

# LEAN-WRITER-5G · hand-back

Read: `PROOF_GATE.md`; T3 and T4 of `specs\THEORY_STEP_BRIEFS.md`; T2 of `GR-Dec 3\specs\SERIES_STAGE_BRIEFS_2026-12-04.md`; `specs\PRE_PROOF_GATE.md`; `plan\STAGE1_WRITING_PLAN.md` (section "ROOT-G part 1") and its `.json`; the 30 rows of `plan\FROZEN.json`; `reviews\CHECK-PROVE-ROW-50.md`; the two cards R631 and R263; every source file the plan names; and the root's lakefile, `Proofs.lean`, and the `Proofs\General\` files the new modules call.

## 0. In brief

- **Done: 30 of 30.** Each statement is proved in the gr root exactly as frozen: 27 PLACE and 3 WRITE. `tools\freeze_hash.py`, run on the placed files, gives a `sha256_full` equal to the row's for all 30. **Blocked: none.**
- **Modules: 11 new files in `LEAN\gemini\Proofs\General\`.** No existing file of the root was changed:
  - no existing module;
  - not the lakefile (no line was needed: the `Proofs` library builds every `Proofs.*` module by name);
  - not `Proofs.lean` (see pick-up P1).
- **Build:** `lake build` of the 11 new modules only, with `--log-level=error`: exit 0, 18:36:35 to 18:37:29. The imports were first checked up to date with `lake build --no-build` (exit 0). No other `lake.exe` was building in the root. The build log (`build_run.txt`) lists "Built" for the 11 new modules only.
- **`leanchecker`:** `lake env leanchecker -v Proofs.General.<M>` gave exit 0 on each of the 11 modules (15 to 19 s each). Each printed "replaying" for its module.
- **Axioms:** `#print axioms` on all 98 theorems of the 11 modules (`Axioms5G.lean`, compiled with `lake env lean`) gives `[propext, Classical.choice, Quot.sound]` for 98 of 98. No `sorryAx`, and no error in the log (`axioms_check.json`). The code of the modules contains no `sorry`, `admit`, `native_decide`, `axiom`, `set_option`, `unsafe` or `implemented_by` (comments stripped before the check).
- **Pseudo code (msg_1463).** Each WRITE statement carries its card's pseudo code word for word in its docstring, above the statement, and the proof follows the card's steps. Where it departs from a step, the docstring and section 3 say so.

## 1. The statements (plan order)

The full names are `Proofs.General.<Module>.<name>`. The line is where the statement stands in the placed file. "Hash" means `sha256_full` on the placed file equals FROZEN.json's. All 30 hashes are equal. The same data is in `LEAN-WRITER-5G_work\rows.json`.

| # | Row | Name | Module | Line | Kind | Placed from |
|---|---|---|---|---|---|---|
| 1 | R631 | `inertia_clause_every_direction` | CircumstancesInertia | 55 | WRITE | card R631 |
| 2 | R574 | `turn_angle_every_direction` | ChangeOfFrame | 838 | PLACE | `prove_row50\Row50Angle.lean`:1139 |
| 3 | R573 | `change_of_frame_every_direction` | ChangeOfFrame | 1126 | PLACE | `prove_row50\Row50Angle.lean`:795 (see 2.1) |
| 4 | R263 | `joinedRods_det` | ScaleRods | 75 | WRITE | card R263 |
| 5 | R263 | `joinedRods_heldMetric` | ScaleRods | 132 | WRITE | card R263 (step 6) |
| 6 | R131 | `shared_time_one_energy_factor` | AtOnceGeneral | 46 | PLACE | `derive_free_family\DeriveFreeFamily.lean`:25 |
| 7 | R123 | `free_iff_lamb` | AtOnceGeneral | 113 | PLACE | same file :90 |
| 8 | R126 | `member_leaves_compact` | AtOnceGeneral | 152 | PLACE | same file :181 |
| 9 | R128 | `no_energy_factor_at_crossing` | AtOnceGeneral | 187 | PLACE | same file :214 |
| 10 | R129 | `reading_as_covector` | AtOnceGeneral | 234 | PLACE | `derive_momentum_units\MomentumUnits.lean`:45 |
| 11 | R130 | `regridding_keeps_balance_iff` | AtOnceGeneral | 277 | PLACE, restricted | same file :82; conjunct (i) only, proof cut |
| 12 | R122 | `energy_part_iff_affine` | AtOnceGeneral | 356 | PLACE | same file :175 |
| 13 | R127 | `momentum_map_from_push` | AtOnceGeneral | 391 | PLACE | same file :272 (the checker's) |
| 14 | R125 | `kept_along_every_place_direction_iff` | AtOnceGeneral | 621 | PLACE | `derive_theorem_t_families\TheoremTFamilies.lean`:243 |
| 15 | R124 | `kept_along_every_event_direction_iff` | AtOnceGeneral | 670 | PLACE | same file :290 |
| 16 | R121 | `at_once_at_N_clock_rates` | AtOnceN | 93 | PLACE | `derive_theorem_a_n\DeriveTheoremAN.lean`:114 |
| 17 | R236 | `decomposition_on_stretch` | BeyondStretch | 32 | PLACE | `derive_own_surface_general\OwnSurfaceGeneral.lean`:47 |
| 18 | R168 | `join_of_own_surface_and_registration_edge` | CausalBoundaryJoin | 65 | PLACE | `fix_join\Join.lean`:134 |
| 19 | R185/R186 (general form) | `crossing_of_negative_derivative` | MeetingClass | 39 | PLACE | `fix_meeting_class\DeriveMeetingClass_fix_copy.lean`:177 (the same bytes as the plan's `check_freeze_round3_b\fix_…copy.lean`) |
| 20 | R191 | `passage_time` | MeetingClass | 72 | PLACE | same file :116 |
| 21 | R174 | `meets_at_finite_own_time` | MeetingClass | 96 | PLACE | same file :138 |
| 22 | R176 | `meets_before_zero` | MeetingClass | 165 | PLACE | same file :302 |
| 23 | R173 | `level_where_share_rises_of_unbounded` | MeetingClass | 191 | PLACE | same file :385 |
| 24 | R184 | `own_surface_along_quantum_path` | RainbowEdge | 412 | PLACE | `fix_rainbow_edge\RainbowEdge.lean`:422 |
| 25 | R187 | `own_surfaces_same_iff` | RainbowEdge | 468 | PLACE | same file :512 |
| 26 | R166 | `inside_sets_same_iff` | RainbowEdge | 495 | PLACE | same file :537 |
| 27 | R165 | `family_turn_ge_linear` | RulersAllCarriers | 55 | PLACE | `fix_rb_slope\RbSlopeFix.lean`:77 |
| 28 | R183 | `orbit_turn_ge_linear_sub_RM` | RulersAllCarriers | 141 | PLACE | same file :161 |
| 29 | R671 | `boundary_from_total_overlap` | CausalBoundaryJoin | 224 | PLACE, restricted | `overlap_edge\OverlapEdge.lean`:241; conjunct (iii) only, proof cut |
| 30 | R672 | `clock_map` | EdgeClock | 126 | PLACE | `edge_clock\EdgeClock.lean`:160 |

The source paths are under `LEAN\patterns_codex2\`. Each placed statement's docstring keeps its source's words and ends with a placement paragraph. That paragraph gives the row, the plan number, the source and line, the first 16 characters of the frozen hash, and the class from FROZEN.json.

**Modules and files** (sha256 of the placed file, and its line count):

| Module | Rows | sha256 | Lines |
|---|---|---|---|
| `Proofs.General.CircumstancesInertia` | R631 | `2633ca4e23dff54b3246f12286ce8b6bdd154216646e36fe361f42cff1719746` | 76 |
| `Proofs.General.ChangeOfFrame` | R574, R573 | `fcfb4a212f1781096fe648616c16a0eeb3296420706082722b4cf7d736b290f7` | 1351 |
| `Proofs.General.ScaleRods` | R263 (2) | `4af353129a332c0326f1398100de1e35c76283d9a17c32f7174ad95ff45f5817` | 173 |
| `Proofs.General.AtOnceGeneral` | R131, R123, R126, R128, R129, R130, R122, R127, R125, R124 | `e05086a407847658d8d33aa2812f098da4ea3d38accd8db9c20f8f7eea667039` | 756 |
| `Proofs.General.AtOnceN` | R121 | `f852e1b6ac1f97564c67d923ff9a2f0f1046dba2746d24576409215a15c41ac8` | 223 |
| `Proofs.General.BeyondStretch` | R236 | `a4a17f700274cdd71daa5ea78cbe59e89dd3189fd4d8220d3c6c7fdc8871f3fd` | 86 |
| `Proofs.General.CausalBoundaryJoin` | R168, R671 | `9564bb37cc2a121c460d7178335b3a91e4b1f700e95d21c17387c41d831044fb` | 246 |
| `Proofs.General.MeetingClass` | R185/R186, R191, R174, R176, R173 | `13f160eae172d98e9c391716a8c65a6853f3985ff8bd8b122bbafc3671e0d74c` | 244 |
| `Proofs.General.RainbowEdge` | R184, R187, R166 | `f96ac8589943e8a202e9126ed384ed7e700305ffecb919a78c1fccc52947f3d1` | 562 |
| `Proofs.General.RulersAllCarriers` | R165, R183 | `216156855e01609784043112afbfad2030166926b98fe5e8494a015eaeb20318` | 188 |
| `Proofs.General.EdgeClock` | R672 | `40ad05c249a29f59cceea0796591df8fc2c8ae38ec410e71caffc2ec8b6f5ede` | 189 |

## 2. Where the work differs from the plan, the sources or the cards

1. **R573, the proof on file.** The plan's column names `docs\attr-handedness\reviews\check_derive_hand_c4_scripts\C4Proofs.lean`. That file's statement does not hold the frozen text: it lacks correction 10's three conjuncts. FROZEN.json says so too (`proved_already`: "DIFFERS"). The placed proof is the one CHECK-PROVE-ROW-50 passed: `LEAN\patterns_codex2\prove_row50\Row50Angle.lean`, which is ProveRow50.lean with the angle added. Its statement is byte-equal to the frozen text.
2. **Order inside ChangeOfFrame.** The plan puts R574 (# 2) before R573 (# 3). The angle section calls none of row 50's statements, so it stands first, after the shared steps. Only the witnesses used row 50 itself, and they are not placed.
3. **Wording changed in placed docstrings.** Three outdated phrases were changed in ChangeOfFrame; no statement was touched:
   - the angle heading "a PROPOSAL for the next freeze round (no state in FROZEN.json)" now reads "register row R574, frozen with row 50";
   - "(proposal; …)" now reads "(register row R574; …)";
   - "The guard of the proposal" now reads "The guard of R574".
4. **The restricted rows.** R130 (conjunct (i)) and R671 (OE-3 (iii)) carry their frozen, cut-down text. Each proof is the proof on file cut to that conjunct, unchanged otherwise. The docstring says what the gate removed and why, with FROZEN.json's `restricted` words. This narrowing is the gate's, on file before me. I weakened nothing.
5. **Card R631, step 1** reads "with E0 = S1, chi = kappa". The frozen statement holds for every `χ ≠ 0` (CHECK-FREEZE-5: GENERAL in every χ ≠ 0), so the proof calls `variable_every_direction` with the statement's `χ`, which includes `χ = κ`. Steps 2 and 3 are followed as written.
6. **Card R263:**
   - **Step 3.** The matrix is computed in a private step, `joinedRods_toMatrix`, for every orthonormal basis; it is used with `stdOrthonormalBasis` as the card says.
   - **Mathlib lemmas the card does not list:** step 4 also needs Parseval (`OrthonormalBasis.sum_inner_mul_inner`) and `orthonormal_iff_ite`, `Fin.sum_univ_one`.
   - **Step 4's lemma:** `Matrix.det_one_add_replicateCol_mul_replicateRow` must be given `(ι := Fin 1)` and applied with `refine (…).trans`. `rw` cannot find it: its `ι` lives in its own universe.
   - **Step 7** (`local_factor_is_inverse_clock`) is not a row of this part, and no FROZEN.json row bears that name, so it is not written.
   - **`joinedRods_heldMetric`.** The plan lists `joinedRods_det` as called. The matrix does not follow from the determinant, so the proof follows step 6 on the shared private step instead. An `example` in the module then joins the two with `held_volume_factor`, at `Fv = 1/Γ²`: `√det = |Γ| = 1/√(1/Γ²)`, the card's test case.
   - **Class of `joinedRods_heldMetric`.** The plan calls it "the three-coordinate instance". It is not a substitution instance of `joinedRods_det`, so its docstring does not begin "Instance of". It names the allowed specific case (one time coordinate and three distance coordinates), and CHECK-FREEZE-5's class, "GENERAL in its allowed case".
7. **Namespaces.**
   - Every new module uses the root's convention, `namespace Proofs.General.<Module>`. The short names of the 30 statements are those of the plan; none differs.
   - The scratch namespaces are gone: `DeriveFreeFamily`, `DeriveMomentumUnits`, `CheckMomentumUnits`, `DeriveTheoremTFamilies`, `DeriveTheoremAN`, `DeriveOwnSurfaceGeneral`, `DeriveJoin`, `OverlapEdge`, `DeriveMeetingClass`, `CheckMeetingClass`, `RainbowEdge`, `DeriveRbSlope`, `EdgeClock`, `Round2HandC4`.
   - R631 and R263 were frozen in `freeze_prep_5\FP5_Gemini.lean`, inside the namespaces `Proofs.General.CircumstancesCounterexamples` and `Proofs.General.Scale`. They now stand in `Proofs.General.CircumstancesInertia` and `Proofs.General.ScaleRods`, with the frozen file's `open` lines and that namespace opened.
   - The only short names shared with older root declarations are `lengthOf` (CausalBoundary and PastZero) and `share` (PastZero to PastZero4). Each is in a different namespace with a different signature. Neither is opened beside the new one.
8. **Deprecation warnings.** The copied proofs carry their sources' warnings (`if_pos` and `if_neg` deprecated; `push_neg` deprecated; unused variables). They are left word for word.

## 3. Definitions: one holder each, and the copies kept

**Used from the root, not copied:**
- `gam` and its five helpers `gam_pos`, `gam_sq`, `coeff_eq_gam`, `compose_inside`, `gam_compose`, from `Proofs.SR.FromConservation`. Row50Angle.lean had copied them byte for byte from there. I checked that the five statements' hashes are equal before removing the copies.
- `mismatchPower`, `mismatchPower_add`, `mismatchPower_supported`, from `Proofs.General.AtOnce`. The scratch file had copied them word for word.
- Every RulersAll definition and step that R165 and R183 use, from `Proofs.General.RulersAll`. This is FROZEN.json's `definitions_note`.
- `joinedRods` (`Proofs.General.Scale`), `heldMetric` (`Proofs.FieldEquations`), `held_volume_factor` (`Proofs.Odds`).
- `variable_every_direction`, `boostVel` and `gam`, from `Proofs.General.CircumstancesCounterexamples` and the namespaces it opens.

**Copies kept, and why:**
- **`formK`, `alongLine`, `turnOf`, `addVel`** (ChangeOfFrame). The gr root has no holder of them. Their other holder is the patterns root (LEAN-WRITER-2's `Patterns/Round2/` placement of row 50's core), which the gr root cannot import: its lakefile requires Mathlib only. This is a duplicate across the two roots.
- **`lengthOf`, `ratioA`** (RainbowEdge). The root's `Proofs.General.CausalBoundary.lengthOf` is written on a `Setting`, and the frozen statement is written on the reals `G`, `C`. Both definition lines hash to FROZEN.json R184's `definitions`: `8583c25d…` and `a0fbb9f7…`.
- **`Beyond`, `share`, `epsOwn`, `SameEdge`** (EdgeClock). The frozen statement is written on them. The root's `onOrBeyond` is another form, and no root module holds these four.
- **`betaRate`, `lawFper`, `tiltDeriv`** (AtOnceGeneral) and **`mismatchOnL`** (AtOnceN). No other holder.

## 4. Duplicates, and other frozen rows placed as steps

The modules also hold three statements of other FROZEN.json rows. For each, `sha256_full` on the placed file equals its row's.
- **`addVel_line`** (attr-handedness, FROZEN.json row 51, state `proved`): `Proofs.General.ChangeOfFrame.addVel_line`, line 401. It is a step that `dep_comp` calls, and so that row 50 needs.
- **`c4_hypotheses_met_every_kappa`** (attr-handedness, state `placed` in the patterns root by LEAN-WRITER-2): `Proofs.General.ChangeOfFrame.c4_hypotheses_met_every_kappa`, line 1262. It is the guard of R573, so that the gr root's statement is shown not empty on its own constants. This is a **duplicate across the roots**.
- **`meets_before_platforms_inside`** (gr-doc11-beyond, state `frozen`, in no part of the plan): `Proofs.General.MeetingClass.meets_before_platforms_inside`, line 140. It is a step that `meets_before_zero` calls.

Within the gr root, no name appears in two new modules. Against the older root modules I checked names only, not statements: no new name repeats an older root declaration except `lengthOf` and `share` (2.7).

## 5. Not placed (left in their scratch files)

None of these is a row of this part:
- `c4_hypotheses_jointly_met`, a guard for κ > 0 only, which is covered by the every-κ guard.
- The three-coordinate witnesses `turn_angle_witness`, `row50_witness`, `row50_witness_conclusion`. Each is an instance of a placed guard.
- `energy_factor_iff_eikonal`, `momentum_factor_one`, `energy_part_iff_same`, the checker's `momentum_map_eq` and `energy_part_iff_same_from_affine`, and the checker's `example`s; `CheckTFamilies`.
- `clock_term_absorbed`.
- The other statements of OwnSurfaceGeneral, Join, OverlapEdge, DeriveMeetingClass and RbSlopeFix, including their instances.
- RainbowEdge's K2 and K2′.
- `depth_on_own_clock`, `free_family_edges`, `own_depth_reading`.

## 6. Members of the classes (T2, T4: no statement true by empty hypotheses)

**Guards and members inside the modules:**
- `turn_angle_hypotheses_met` (R574: every finite-dimensional space with two independent vectors, every κ > 0);
- `c4_hypotheses_met_every_kappa` (R573: every unit vector, every κ ≥ 0);
- `member_place` and `member_event` (R125, R124);
- RainbowEdge's three member `example`s (R184's conjuncts);
- ScaleRods' `example` (R263).

**Scratch file `LEAN\patterns_codex2\lean_writer_5g\Members5G.lean`** (copy in `LEAN-WRITER-5G_work\scratch_copies\`). It is compiled with `lake env lean` against the built modules: exit 0, no error, no `sorry`. Each `example` meets every hypothesis and applies the theorem:
- R631: one on part and one off part per side, the same values, κ = 0, χ = 1.
- R573: the guard, on three coordinates.
- R263: three coordinates, the first unit vector, Γ = 2.
- R131: T(t, x) = t, e = 1, β = 0.
- R123: v = 0, f = e = C = 1, all rates zero.
- R126: K = {0}, w = id, v = 1.
- R128: f_A = 1, F = id, z = 0.
- R127: M = B = id, p T = T, f = 1.
- R121: every list zero.
- R236: m = R = 1 on [0, 1].
- R166: φ' = 0 < φ = 1.
- R185/R186: φ τ = −τ.
- R191: D = −1.
- R174: D τ = 1 − 2τ.
- R176: f τ = 1 − τ, K = 1/2, E = 1.
- R173: ε c = 1/(1 − c) from c₀ = 1/2.
- R184: G = C = 1.
- R672: one observer, all values 1.

R129, R130, R122, R168, R671 and R187 have no hypotheses beyond their class.

**R165 and R183** were not compiled here. Their member is cited, not applied: `Proofs.General.RulersAll.orbit_turn_remainder_bound_member` (g = 0, K = 0, k = 0, a = 1/100, p = 1/50, per its docstring). It is stated with `∃ g`, so it cannot be applied to them as it stands.

## 7. Rows for the project manager (FROZEN.json not edited)

`LEAN-WRITER-5G_work\rows.json` holds, for each of the 30 statements: the full name, the file, the line, both hashes (equal), the source, and a `proposed_placed` text in the form LEAN-WRITER-2 used.

- **29 rows `frozen` → `proved`:** R631, R574, R263 (two statements), R131, R123, R126, R128, R129, R130, R122, R127, R125, R124, R121, R236, R168, the general form of R185/R186, R191, R174, R176, R173, R184, R187, R166, R165, R183, R671, R672. Each now stands in the gr root, proved as frozen.
- **R573 (FROZEN.json row 50):** already `proved`. Its `placed` can now be recorded: `Proofs.General.ChangeOfFrame.change_of_frame_every_direction`, line 1126.
- **For your decision (section 4):**
  - `meets_before_platforms_inside` (frozen → proved; placed as a step);
  - `addVel_line` (row 51, proved; placed in the gr root);
  - `c4_hypotheses_met_every_kappa` (already placed in the patterns root; a second copy in the gr root).

## 8. Pick-ups

- **P1.** Add the 11 modules to the root import file `Proofs.lean`, as T2 asks: one `import Proofs.General.<Module>` line each. I did not do this, because the brief forbids editing an existing module. Until then, `lake build Proofs` does not reach them; `lake build Proofs.General.<Module>` does.
- **P2.** The plan's "proof on file" column for R573 should name `prove_row50\Row50Angle.lean` (or ProveRow50.lean), not `C4Proofs.lean` (2.1).
- **P3.** Card R263 could name the lemmas of 2.6, and step 7's statement, `local_factor_is_inverse_clock`, has no row. Card R631's input "chi = kappa" is narrower than the frozen statement. Cards are not mine to edit, so these are reported here.
- **P4.** Members of R165 and R183 in Lean: a member with `g` explicit (g = 0, from `orbit_turn_remainder_bound_member`'s proof) would let them be applied.

## 9. Premises, laws and rule 8

- **Nothing new in physics.** The placed statements keep their sources' labels in their docstrings. The three WRITE proofs are mathematics on the cards; I added no premise, law, number or approximation.
- **Imports and laws.** The proofs import only the root's own definitions and theorems and Mathlib. The unreviewed laws and imports these statements rest on are those named in their docstrings and rows. For example, R631's `hE` and `hP` carry `variable_every_direction`'s labels (SA-5 with A3-M, IMPORT reduced). For R573, `hrest` and `hvel` are UNTRACED and carry the converse (CHECK-PROVE-ROW-50 section 5). I relabelled nothing.
- **Rule 8.** The general-relativity premises these touch are named in their derivations and checks. This writer's step adds no reading of them.

## 10. Files

- **Work folder** (`reviews\LEAN-WRITER-5G_work\`):
  - scripts: `extract_rows.py` (`rows_input.json`), `locate_statements.py` (`locate_statements.json`), `compose_modules.py` (`compose_report.json`), `place.py` (`place_out.json`), `make_axioms.py` (`axioms_check.json`), `rows_out.py` (`rows.json`);
  - run logs: `build_run.txt`, `leanchecker_run.txt`, `axioms_output.txt`, `members_output.txt`, `scratch_compile_summary.txt`;
  - `scratch_copies\` holds `Members5G.lean`, `Axioms5G.lean` and `scratch_compile.sh`.
- **Scratch:** `LEAN\patterns_codex2\lean_writer_5g\`, holding the composed modules, the logs and the tests.
- **No sub-agents.** Nothing was pushed or tagged, and no card, page, register or FROZEN.json was edited.

Tokens used: about 260,000 (my estimate of what was read and written; the harness has the exact figure), within the budget of 500,000.
