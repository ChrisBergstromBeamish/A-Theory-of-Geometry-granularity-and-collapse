**State: DONE, Sun 6 December 2026, 18:19 to 19:10 PST (by `date`), on the 2026 Laptop.** LEAN-WRITER-5L-1, the one Lean writer of `LEAN\patterns` for ROOT-L part 1 of `plan\STAGE1_WRITING_PLAN.md` (template T4; series T2; PRE_PROOF_GATE's last section; PROOF_GATE read). **51 of 51 statements done: 41 PLACE placed, 10 WRITE proved from their cards. None blocked.** 16 new files (the 15 planned modules and one sibling, section 1), built, kernel-checked, hash-confirmed. FROZEN.json not edited (section 6 has the rows for the project manager). Work: `reviews\LEAN-WRITER-5L-1_work\`; state file `reviews\LEAN-WRITER-5L-1_STATE.md`; scratch `LEAN\patterns_codex2\lean_writer_5l_1\`.

# LEAN-WRITER-5L-1 · hand-back

## 0. In brief

- **Statements:** 51 of 51, each the frozen text character for character: `tools\freeze_hash.py`'s own functions recompute `sha256_full` and `sha256` (v1) equal to the row's on the placed root files, 51 of 51 (`check_hashes.py --root`, `check_hashes_root.json`). The two definition rows by their own methods: R212 the whole file (text and bytes), R233 the 13 blocks joined (each block's hash equal too).
- **Build:** one `lake build` naming the 16 new modules only, `--log-level=error`: exit 0, 42 s (`build_run.txt`). Before it, `--no-build` on every import: "All targets up-to-date"; no other `lake.exe` ran. Three of the 16 (FreezeGeoDefs, DefinedOptionsD, Members) were built alone earlier, each by one `lake build <Module>`, so that the scratch files importing them could be elaborated.
- **Kernel checker:** `lake env leanchecker <Module>` on each of the 16: exit 0, no message (`leanchecker_run.txt`).
- **Axioms:** the 47 public theorems (`Axioms.lean` in the scratch folder, importing the built modules; `axioms_output.txt`): `[propext, Classical.choice, Quot.sound]`, 47 of 47, no `sorryAx`. The 2 private rows print inside their modules: the same three (`axioms_private_rows.txt`).
- **Forbidden tokens:** no `sorry`, `admit`, axiom declaration, `native_decide`, `unsafe`, `implemented_by` in any new file. `set_option` other than a linter: only in the R212 byte copy (`synthInstance.checkSynthOrder false in`, twice), which is the frozen text.
- **Pseudo code (msg_1463):** each of the 10 WRITE theorems carries its card's pseudo code word for word in its docstring (cut from the card file by `compose_lib.card_pseudo`), above the statement; where a step was not needed or was done another way, the module's header says so and section 4 lists it against the card. The 41 PLACE rows have no card file (the plan: "Placements have no card file"); their docstrings keep the source's text under a header line with the row, its card key, its hash, its class and premises.
- **Tokens:** about 480,000 (estimated from the session; the harness's own count is not visible to me), within the 700,000 budget.

## 1. The files (all new; no existing file of the root changed)

| Module (root path) | Rows | Lines | sha256 (first 16) | Namespace |
|---|---|---|---|---|
| `Patterns/Stage1/FreezeGeoDefs.lean` | R212 | 1220 | `5b0a0a059cfdeabd` | `FreezeGeoDefs` (frozen file) |
| `Patterns/Stage1/ObjectGeometry.lean` | R119 ×6, R215 ×2 (and R212 through its import) | 627 | `c73a6fc10fe92755` | `Stage1.ObjectGeometry` |
| `Patterns/Geometry/Members.lean` | R271 (general) | 72 | `b83e15262ae805cd` | `FreezeGeoDefs.QuadraticForm` |
| `Patterns/Geometry/MembersCircle.lean` | R265, R273, R276 | 928 | `45e0869d55b6cc16` | `FreezeGeoDefs` |
| `Patterns/Geometry/MembersInterval.lean` | R271 (instance), R274 | 493 | `f24e78fdd7d0a908` | `FreezeGeoDefs` |
| `collapse/.../CollapseFromObservation/ModalTotalsKept.lean` | R221 | 60 | `f2b88bf140d9079c` | `CollapseFromObservation.ModalTotalsKept` |
| `Patterns/Stage1/ObjectsFramework.lean` | R240, R114, R232, R256, R120, R223, R228, R257 | 390 | `c8ca851ba7a57f9c` | `Stage1.ObjectsFramework` |
| `Patterns/Stage1/ObjectCollapse.lean` | R214 ×2, R244, R241, R242 | 220 | `b55739f234568026` | `Stage1.ObjectCollapse` |
| `collapse/.../CollapseFromObservation/DefinedOptionsD.lean` | R233 | 114 | `ec0d293f70039b2b` | `CollapseFromObservation.DefinedOptionsD` |
| `Patterns/Stage1/ObjectGranularity.lean` | R217, R167, R225, R182, R181, R189, R202, R248, R234, R247, R249, R251 | 460 | `dc6aa4aee33f8c79` | `Stage1.ObjectGranularity` |
| `collapse/.../CollapseFromObservation/AdmissionLeaves.lean` | R259 ×4 | 411 | `4ae03932eaa0fb91` | `CollapseFromObservation.AdmissionLeaves` |
| `minimum-scale/MinimumScale/Killing.lean` | R272 | 64 | `ab2b18d5298aa658` | `MinimumScale.Killing` |
| `minimum-scale/MinimumScale/LeastStepClosed.lean` | R217 (WRITE) | 103 | `71238bc120c07754` | `MinimumScale.MS.LeastStep` |
| `minimum-scale/MinimumScale/Return.lean` | R262 | 152 | `be90a05e770b7f13` | `MinimumScale.MS.Return` |
| `Patterns/Math/Packing.lean` | R270 | 74 | `ae3f1c331af8486f` | `Patterns.Math.Packing` |
| `Patterns/Stage1/WfBornRule.lean` | R115 ×2 | 67 | `095133a69f9a8de5` | `Stage1.WfBornRule` |

- **Lakefile and roots: no change.** Each module lies under a library's `srcDir` with that library's root as its prefix (`Patterns`, `CollapseFromObservation`, `MinimumScale`), so `lake build <Module>` finds it; no root import file was edited (the precedent of LEAN-WRITER-2's `Patterns.Round2.*`). No history copy was needed.
- **Composed by script, scratch first:** `compose_modules.py` (with `compose_lib.py`, `leandecls.py` from LEAN-WRITER-2) writes every module into the scratch folder; each was elaborated there with `lake -d LEAN/patterns env lean` (exit 0, 0 errors, no `sorry`; logs in `lean_writer_5l_1\logs\`), then copied to the root and checked equal byte for byte (`cmp`). The WRITE proofs were developed in `lean_writer_5l_1\test\` and cut into `proof_src\` (`cut_proofs.py`); the composer joins the frozen statement (from FROZEN.json itself) to that proof.

## 2. Per statement (all done; hash equal: yes for all 51)

`file_placed` (path:line) for each is in `rows.json`; section 6 repeats the rows.

| # | Row | Kind | Name | Module | Proof |
|---|---|---|---|---|---|
| 1 | R212 | PLACE | FreezeGeoDefs (c2, c3, c5) | Stage1/FreezeGeoDefs (byte copy) | definitions |
| 2 | R271 | WRITE | `modesComplete_of_parseval` | Geometry/Members | card steps 2, 3 |
| 3 | R265 | WRITE | `circle_modes_complete` | Geometry/MembersCircle | GEN-PARSEVAL, Parseval on the circle |
| 4 | R273 | WRITE | `circle_isMember` | Geometry/MembersCircle | ⟨IsSpectral, R265⟩ |
| 5 | R276 | WRITE | `twisted_isMember` | Geometry/MembersCircle | ⟨IsSpectral, GEN-PARSEVAL at σ = −1⟩ |
| 6 | R271 | WRITE | `interval_modes_complete` | Geometry/MembersInterval | GEN-PARSEVAL, Pilot sine/cosine Parseval |
| 7 | R274 | WRITE | `interval_isMember` | Geometry/MembersInterval | ⟨IsSpectral, R271 instance⟩ |
| 8 | R119 | PLACE | `circle_profiles_any_phase` | Stage1/ObjectGeometry | GeneralBatch3 |
| 9, 10 | R215 | PLACE | `fixed_end_interval_spectrum`, `_fields` | Stage1/ObjectGeometry | GeneralBatch4 |
| 11 to 14 | R119 | PLACE | `circle_modes_general_spectrum`, `circle_profile_zeros`, `circle_form_pairing`, `circle_scaling` | Stage1/ObjectGeometry | GeneralBatch4 |
| 15 | R221 | PLACE | `modal_totals_kept` | ModalTotalsKept | GeneralBatch4 |
| 16 to 23 | R240, R114, R232, R256, R120, R223, R228, R257 | PLACE | TC-1, TC-2, TC-4 and the checker's four | Stage1/ObjectsFramework | DeriveT |
| 24, 25 | R214 | PLACE | `history_total_kept_iff`, `history_total_kept` | Stage1/ObjectCollapse | GeneralBatch2 |
| 26 | R244 | PLACE | `reach_reciprocity` | Stage1/ObjectCollapse | DeriveC2Fdr |
| 27 | R241 | PLACE | `reach_levelset_continuation` | Stage1/ObjectCollapse | TestC2FdrA's `_full` |
| 28 | R242 | PLACE | `reach_levelset_no_interior` | Stage1/ObjectCollapse | DeriveC2Fdr (one call changed) |
| 29 | R233 | PLACE | D-1 to D-10 (13 definitions) | DefinedOptionsD | DeriveOpt |
| 30 | R217 | PLACE | `pure_time_top_strict` | Stage1/ObjectGranularity | DeriveTick |
| 31 to 36 | R167, R225, R182, R181, R189, R202 | PLACE | `internal_readInside`, `one_direction_phase` (private), `one_direction_least`, `one_direction_attained`, `pairing_norm_one_of_phases`, `sphere_secant_gt` | Stage1/ObjectGranularity | DeriveIspeedFixCopy |
| 37 to 40 | R248, R234, R247, R249 | PLACE | `region_filtered_odds`, `action_of_restriction`, `region_odds_agree_iff`, `removed_yet_agree` | Stage1/ObjectGranularity | DeriveOpt |
| 41 | R251 | PLACE | `step_one_number_iff` | Stage1/ObjectGranularity | StepObs |
| 42 to 45 | R259 | PLACE | `granularity_two_form_period`, `lineChart_injective`, `granularity_two_form_on_leaf`, `every_line_has_a_chart` | AdmissionLeaves | GeneralBatch4 |
| 46 | R272 | WRITE | `killing_integration_step` | MinimumScale/Killing | card steps 2, 3 |
| 47 | R217 | WRITE | `least_step_in_closed_family` | MinimumScale/LeastStepClosed | card steps 1 to 7 |
| 48 | R262 | WRITE | `almost_periodic_return` | MinimumScale/Return | card steps 1 to 6 |
| 49 | R270 | WRITE | `separated_card_le` | Patterns/Math/Packing | card steps 1 to 5 |
| 50, 51 | R115 | PLACE | `bin_of_action` (private), `fin_part_satisfiable` | Stage1/WfBornRule | DeriveOpt |

**Instances (T2):** `interval_modes_complete` and `circle_modes_complete` begin "Instance of `FreezeGeoDefs.QuadraticForm.modesComplete_of_parseval` (`Patterns/Geometry/Members.lean`)."; their modules import the general module, Mathlib, and the root's general mathematics only (`Pilot.MA.ProofsParseval`, `Pilot.MA.Shared`, `Patterns.Analysis.Spectra`); the proof applies the general theorem and discharges its hypotheses. The general theorem's class has a member that meets its hypotheses: the interval and both circle Forms (proved here).

## 3. Names, modules and proofs that differ from the plan or a card

- **R212's module.** Its row hashes the whole file, so it is placed as the byte copy `Patterns/Stage1/FreezeGeoDefs.lean` (sha256 equal to `sha256` and `sha256_file_bytes`), and the planned `Patterns/Stage1/ObjectGeometry.lean` holds it by importing it. Placing it inside ObjectGeometry would change the file's bytes and so its hash. The byte copy carries what the frozen file carries: the `DraftCopy.WhereWhenWhat` theorems (a copy of GeneralBatch1's WWW section, among them a copy of `overlap_factorizes`, which CHECK-FREEZE-5 did not freeze as R238), `decay_complete_iff`, `decayEquiv`, its `example`s and `#print axioms` lines, two message numbers in docstrings, and two `set_option synthInstance.checkSynthOrder false in`. The row's note says those theorems "are not part of this row". **For the PM:** whether the DraftCopy theorems should stay public in the root (a later freeze edit of R212 could drop them).
- **R241 `reach_levelset_continuation`:** the frozen text is CHECK-FREEZE-ROUND3-A's stronger form; its proof is that check's `reach_levelset_continuation_full` (`TestC2FdrA.lean`), unchanged, under the row's name.
- **R242 `reach_levelset_no_interior`:** one change of the proof on file: its call of `reach_levelset_continuation` leaves out the argument `hZc`, which the frozen R241 does not take. Said in its docstring.
- **R119 `circle_form_pairing`:** GeneralBatch3 and GeneralBatch4 each have a `circle_profiles_any_phase`, with different statements. The row R119 is GeneralBatch3's. GeneralBatch4's (the vector form at any phase, which `circle_form_pairing`'s proof calls) is the private step `circle_profiles_any_phase_vector`, and that call is renamed: the one change of that proof, said in its docstring.
- **R225 `one_direction_phase`, R115 `bin_of_action`:** placed `private`, as the plan says ("private step of its caller"). The keyword is on its own line (`private` then `theorem ...`) so that `freeze_hash.py`, which reads `theorem` at a line start, finds the statement; Lean names them `_private.…`.
- **Namespaces:** the drafts' namespaces (`DeriveT`, `CheckDeriveT`, `GeneralBatch3`, `ObjectGeometry`, `History`, `DeriveC2Fdr`, `MinimumScale.MS.TickScratch`, `…IspeedScratch`, `DeriveOpt.*`, `CheckDeriveOpt`, `…StepObs`, `ObjectGranularity`) are one namespace per module (section 1). The Geometry WRITE rows stay in `FreezeGeoDefs` (and `.QuadraticForm`), as in the scratch where they were frozen. R262 is in `MinimumScale.MS.Return` (frozen in a scratch `MinimumScale.MS.LeastStep`); R217 (WRITE) in `MinimumScale.MS.LeastStep`, beside `least_step_exists`, as its card says.
- **Plan modules against cards:** R217 (WRITE)'s card names `LeastStep.lean`; the plan's new sibling `LeastStepClosed.lean` is used (LeastStep.lean exists and is not edited). R265, R273, R276's cards propose `Members.lean` or "the same file as R265"; the plan's `MembersCircle.lean` is used. Not written (as FREEZE-PREP-5 section 5 says): R270's instance `grain_number_bound` (N_a has no Lean definition).
- **Duplicates resolved (one holder per definition):** R233's definitions rest on `GranularityOver` and `Whole`, which the root now holds once, in R212's file; the draft's own copy (section `Frozen`, same definitions text, a shorter docstring of `Whole`) is not copied again: DefinedOptionsD imports `Patterns.Stage1.FreezeGeoDefs` and opens `FreezeGeoDefs.WhereWhenWhat (GranularityOver Whole)`. R217's `pure_time_top_strict` calls the root's `Round2.ObjectGranularity.pure_time_band` and `attains_only_band` (LEAN-WRITER-2's), imported, not copied.
- **Copies kept, with reasons:** private copies of steps that the root holds only as private elsewhere: `share_eq_zero_of_b` (private in `Round2.ObjectGranularity`); `hasSum_prod_fintype` and the measure-and-integral helpers, once in `MembersInterval`, once in `MembersCircle` (private lemmas cannot be shared across files, and adding them as public theorems would add statements to the library). New public definitions that statements name: `circleCos`, `circleSin`, `circlePair`, `modeEnergy`, `circleEnergy` (ObjectGeometry), `account` (ObjectsFramework), `Step` (ObjectCollapse), `lineChart`, `lineChartθ`, `lineChartφ`, `lineDensity`, `leafLift` (AdmissionLeaves). Other modules of the root have unrelated definitions named `modeEnergy` and `OnDice` in other namespaces (`Patterns.Analysis.Electric`, `Quarks.Core.Types`, `CollapseAxiom`); no clash.
- **Two frozen rows outside this plan used as private steps, unchanged:** `one_direction_pairing` (FROZEN.json, frozen, row index 157) inside `one_direction_least`/`_attained`'s chain, and `tsum_sq_norm_repr` (FROZEN.json, verified, row index 27) inside `action_of_restriction`. Neither is in any part of the plan; if the PM wants either public, it is a placement of its own.
- **Private steps (not rows), per module:** ObjectGeometry: `circleSin_shift`, `circleCS`, `circle_core`, `circle_nodes_interval`, `circle_node_injective`, `integral_shift_two_pi`, `periodic_cos_nat`, `periodic_sin_nat`, `circle_profiles_any_phase_vector`. ObjectsFramework: `account_split`, `account_below`, `account_before`. ObjectGranularity: `share_eq_zero_of_b`, `pure_time_top`, `attains_only_family`, `one_direction_pairing`, `one_direction_space_time`, `tsum_sq_norm_repr`, `norm_sq_toLp_eq`. AdmissionLeaves: `canonical_form_exterior_derivative`, `two_form_descends`, `lift_derivative`. LeastStepClosed: `pairing_continuous`. Return: `phasor_add_int`. MembersInterval and MembersCircle: the helpers named in their headers (`interval_isSpectral`, `intervalD`, `circle_isSpectral`, `circle_modesComplete`, `core`, `T_pair`, and others).

## 4. Against the cards (msg_1463: a step not followed is reported against its card)

Every card's pseudo code stands word for word in its theorem's docstring. Steps not used as written:

- **R272 KILL-CS:** steps 2 and 3 are the proof. Step 1 (include the class's definitions) is not needed: the frozen statement takes the carrier's orthonormal derivatives as data (Mathlib only). Steps 4 and 5 are the S³ instance and the use by `internal_readInside` (`hkill`), not steps of this proof.
- **R217 least_step_in_closed_family:** steps 1 to 6 followed; step 7's first instance (S = univ returns `least_step_exists`) is checked as an `example` in the module; its second instance names `least_step_attained`, which is a scratch statement, not in this root: not written.
- **R262 ALMOST-PERIODIC:** followed. Step 5's chord bound is the root's `Packet.chord_bound` (which wraps `Real.norm_exp_I_mul_ofReal_sub_one_le`); step 6's estimate is taken on `‖∫ share·(1 − phasor)‖ ≤ ∫ share·‖1 − phasor‖`, written as a sum over the countable spectrum by step 2. Mathlib is imported in full for step 4.
- **R270 GRAIN-NUMBER:** steps 1 to 5 followed; step 4 uses `Measure.addHaar_ball_of_pos` (radii positive), which holds in every dimension, so step 5's case d = 0 needs no separate argument. Step 6 (the instance) not written (above).
- **R271 GEN-PARSEVAL and the interval instance:** steps 2 to 6 followed. Step 5's integration by parts (∫ g′ cos = kπ ∫ g sin) is not needed in (b): GEN-PARSEVAL's hypothesis (b) is in the derivative's own coefficients, so the Pilot's `cosine_parseval` applies to g′ directly; the same integration by parts is R274 step 6 (`IsSpectral.eigen`), which GEN-PARSEVAL's step 3 uses. GEN-PARSEVAL needs `IsSpectral`, so R274's steps 2 to 6 are proved first, as a private step of `interval_modes_complete`'s module.
- **R274 MEMBER-INTERVAL:** step 5 uses `Spectra.sine_orthogonality` alone (`flavour_modes_orthonormal` not needed); step 6's `dirichlet_spectrum_interval_goal_closed` is not needed, because the frozen `IsSpectral.eigen` is the weak (integrated) form, proved by the integration by parts alone.
- **R265 CIRCLE-COMPLETE:** step 3 uses Mathlib's Parseval through `Pilot.MA.Shared.parseval_cont` (`hasSum_sq_fourierCoeffOn` on [0, 2π]), the indices n and −n paired by `HasSum.nat_add_neg` (in place of `parseval_transfer`), the phase θ₀ turning each pair (`cC_cS`). Step 4's `fourierCoeffOn_of_hasDerivAt` is not needed: hypothesis (b) is the same Parseval applied to each g_i′ (continuous, of mean zero since g_i(2π) = g_i(0)).
- **R273 MEMBER-CIRCLE:** steps 5 and 6 name `profile_normalization`, `profiles_orthogonal` and `periodic_spectrum`; the pairings are proved here for both returns at once (`T_pair`), and `eigen` by the integration by parts alone (`circle_ibp`; the end terms cancel because both factors return with the same sign).
- **R276 MEMBER-TWISTED:** step 3 multiplies by `e^{−iθ/2}` where the card writes `e^{iθ/2}` (the conjugate pairs the indices n and −(n + 1) symmetrically, `HasSum.nat_add_neg_add_one`; the coefficients are those against e^{∓i(n+½)θ} either way); step 4 not needed (as R265's); `twisted_spectrum` and `twisted_reconstruction` not used. One private proof serves both returns σ = ±1.

None of these is a weakening: each statement is the frozen text, proved at its frozen strength.

## 5. Members of each new general theorem's class (T4)

- `modesComplete_of_parseval`: the interval Form and both circle Forms meet every hypothesis (proved here, sections 2 and 4).
- `least_step_in_closed_family`: every packet with a passing step and S = univ (the `example` in the module).
- `killing_integration_step`, `almost_periodic_return`, `separated_card_le`: not written as Lean witnesses (no new theorem, PROOF_GATE). In words: c = 0, M = 0 and D = 0 meet KILL-CS's hypotheses on every measure space; every packet with 0 < Q, ε > 0, T₀ > 0 meets R262's (the statement is unconditional in them); S = {x} meets R270's for every r > 0, R ≥ 0.

## 6. Rows for the project manager (FROZEN.json: state `frozen` → `proved`)

FROZEN.json was not edited. All 51 rows are `frozen` now; each can be set to `proved` with its `file_placed` and a `placed` note. The machine-readable list is `reviews\LEAN-WRITER-5L-1_work\rows.json` (fields `frozen_index`, `register_row`, `name`, `state_now`, `state_proposed`, `file_placed`, `declaration`, `hash_sha256_full_equal`, `hash_sha256_v1_equal`, `placed`). FROZEN.json row indices (0-based, `rows`): 73, 335, 338, 339, 340, 336, 337, 300, 309, 310, 299, 301, 302, 303, 312, 92, 93, 95, 96, 97, 98, 99, 100, 307, 308, 75, 76, 77, 108, 311, 155, 156, 158, 159, 160, 163, 101, 104, 105, 106, 128, 314, 317, 315, 316, 362, 366, 364, 345, 297, 296 (plan order). `file_placed` for the two private rows points at the `theorem` line under `private`.

## 7. Rules

- **No statement changed:** every statement is the frozen text, by hash. Two proofs on file changed in one call each (R242, R119 `circle_form_pairing`), said where they stand.
- **Rule 9:** nothing weakened; no hypothesis added or dropped; R241 placed at the stronger frozen form.
- **Rule 7:** no law and no premise added. The placed theorems keep their source docstrings (premises labelled there) under a header line giving the row's class and premises as FROZEN.json states them.
- **Rule 8:** the work touches no premise of general relativity; no statement assumes one clock rate for every observer.
- **Rule 10:** no rule offered. **Rule 11:** no number computed; the constants are the frozen ones.
- **Rule 12 (PROOF_GATE):** the only public theorems added are the 49 rows' (2 of them private by the plan); every other declaration is a private step, except the definitions a statement names (section 3) and the R212 file's own content.
- **Never list:** no whole-root `lake build`; no existing module or theorem edited; nothing written in `patterns_codex`, `gemini`, a card, a page, the register or FROZEN.json; nothing written in `patterns_codex2` outside `lean_writer_5l_1\`; nothing pushed; no sub-agent; no Downloads folder; no recursive search from the home folder or a drive root.
