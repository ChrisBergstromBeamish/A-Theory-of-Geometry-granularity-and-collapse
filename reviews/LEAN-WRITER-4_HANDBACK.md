**State: DONE, Sun 6 December 2026, 05:02 to 05:28 PST (by `date`), on the 2026 Laptop.** LEAN-WRITER-4 was the one Lean writer of `LEAN\patterns` for this task (template T4).

- **Task 1.** The 39 witnesses of WITNESS-ROUND2 are now `example` blocks in 8 NEW modules, `Patterns.Round2.Witnesses.<Doc>`. These are the 37 witnessed rows and the inner-antecedent witnesses of rows 39 and 72. All 8 modules are built, kernel-checked, and use the standard axioms only. They export no public name.
- **Task 2.** The Pilot's report `reports/pilot/MF/REPORT.md` now records goal 11 and its three leaves as proved. Every other record is listed with what blocks it.
- **Files.** Work files: `reviews\LEAN-WRITER-4_work\`. State file: `reviews\LEAN-WRITER-4_STATE.md`.

# LEAN-WRITER-4 · hand-back

Read: `PROOF_GATE.md`; T4 of `specs\THEORY_STEP_BRIEFS.md` and T2 of `specs\SERIES_STAGE_BRIEFS_2026-12-04.md`; `LEAN-WRITER-2_HANDBACK.md`; `LEAN-WRITER-3_HANDBACK.md` with its `rows.json`; `WITNESS-ROUND2.md` with the 8 `W_*.lean` files, `rows.json` and `compose_all.py`; the head of `CHECK-SPIN-GAP1.md` and its verdict table. Nothing here uses conservation, a clock rate or a causal boundary.

## 0. In brief

- **Placed:** 39 examples in 8 new files, in the new folder `LEAN\patterns\Patterns\Round2\Witnesses\`, one file per holding document, each importing its Round2 module. Row 73 has no hypotheses, so it gets no example; its module says so in a comment. **No Round2 module was edited**: the sha256 of all 8 still equals LEAN-WRITER-2's table.
- **Code:** each example's statement and proof is WITNESS-ROUND2's text, unchanged. With comments removed, the code equals the `W_*.lean` code after the substitutions listed in section 1 (`check_witness_modules.py`: SAME, 8 of 8).
- **Build:** `lake build` of the 8 new modules only, with `--log-level=error`: exit 0, in 20 s.
- **`leanchecker`:** exit 0 on each of the 8 modules.
- **Axioms:** standard on all 39 placed theorems the examples apply, on the 13 private steps, and on the 39 "twins" (each example compiled as a named theorem in scratch).
- **No `sorry`:** confirmed in six ways (section 2).
- **Nothing exported:** a census of the built modules finds 13 stored constants, all `private`, and 0 public. An `example` is not stored.
- **Pilot record:** `REPORT.md` was changed in 5 places, and a section 12 was added. A copy was made first, as `REPORT.md.before_lw4`, because the root has no history folder.
- **Not changed, and why:**
  - `Targets.lean` is frozen by the Pilot's guard.
  - `register.json` is generated, and the guard would fail on it.
  - A docstring edit to `Splits.lean` would make about 20 built modules stale.
- **Pick-up:** `REPORT.md`'s sha256 is pinned by the `wf` electric bindings (section 5.6).

## 1. Task 1: the modules and the examples

| Module (new file) | Holding document | Rows | Examples | Private steps | Lines | sha256 |
|---|---|---|---|---|---|---|
| `Patterns.Round2.Witnesses.ObjectCollapse` | object-collapse | 33 to 36 | 4 | 0 | 117 | `a1917b61a767367cfaf4fe5531e959a94797edbdd82d9d722f06e5c3391eddc3` |
| `Patterns.Round2.Witnesses.CollapseFusion` | collapse-fusion | 37 to 41 (39: inner) | 5 | 0 | 140 | `c72bd63d6c94095bdcb348afb51c345349c8a7a8ed20fd7e745e7a334b09945e` |
| `Patterns.Round2.Witnesses.AttrAmountOfEnergy` | attr-amount-of-energy | 42 to 49, 75 | 9 | 2 | 200 | `576fb357815e4f8cf370b02abd5ed5588bca4e6f91dd235ba9925f9e8371ee00` |
| `Patterns.Round2.Witnesses.AttrHandedness` | attr-handedness | 52 | 1 | 0 | 45 | `0f586fcce8a757d81d45b3307eda1e8dc53e81985ac9fb1bc106aaa9fb826fb2` |
| `Patterns.Round2.Witnesses.GranularityTheGrain` | granularity-the-grain | 53 to 57 | 5 | 2 | 162 | `e7c5aafa93c6786a2d28e4a7ac6ec6e8dafeda6f12a857b8360c818eeaee1e74` |
| `Patterns.Round2.Witnesses.ObjectGranularity` | object-granularity | 58 to 61 | 4 | 9 | 133 | `3f06e8014a1f2bb9d50c85d1f8ea65a3b199f4f31bda652df079153ce04bf28b` |
| `Patterns.Round2.Witnesses.UnitsDistanceVelocity` | units-distance-velocity | 62 to 71 | 10 | 0 | 217 | `e9e5e713b39c45ebd4174bc6118d6dc004425f35ab694de17b3dfd5b65f7d5f0` |
| `Patterns.Round2.Witnesses.SpaceColour` | space-colour | 72 (inner); 73 none | 1 | 0 | 44 | `03271a662eec08b4db0f888ad62708cd04f8613ac164de506f5086eb196baec3` |
| **Total** | | | **39** | **13** | | |

**How each module is made** (`LEAN-WRITER-4_work\compose_witnesses.py`, from the `W_*.lean` files, which are read only):
- **Module note.** It carries WITNESS-ROUND2's note, with "witness" changed to "example". It adds the holding document and a placement paragraph: the project manager's decision; why the blocks are examples (PROOF_GATE G3, G8); that the blocks are kernel-checked at every build and add no declaration; and the source file.
- **Examples.** `theorem <name>_witness` becomes `example`; row 34 keeps its parameter, as `example (m : ℕ) :`. The witness docstring becomes a plain comment that opens with "Row NN. The placed theorem it applies: `Round2.<Doc>.<name>` (`Patterns/Round2/<Doc>.lean:<line>`). WITNESS-ROUND2's name: `<name>_witness`." The member's description follows, unchanged. Each line number was checked against `plan\FROZEN.json`'s `file_placed` and against the root file.
- **Private steps.** `natCast_disc` (a public theorem in the scratch file) and the abbreviation `P` were made `private`; the other 11 steps were private already. They are steps inside the examples (PROOF_GATE point 7). Each module that has them prints their axioms at its end.
- **Namespace.** `WitnessRound2.<Doc>` became `Round2.Witnesses.<Doc>`, after the module path. No declaration has a public name, so nothing can clash.
- **Dropped:** the scratch `#print axioms` lines of the witness theorems (an example has no name), and the `#uses` check and `compose_all.py`, as WITNESS-ROUND2 section 4 point 3 says.
- **Imports.** Each module imports Mathlib and its Round2 module. `ObjectGranularity` also imports `MinimumScale.LeastStep`, for `ms41`, the one new import WITNESS-ROUND2 named. All imports were up to date before the build (`--no-build`: "All targets up-to-date (18515 jobs)").
- **Placement.** The modules were compiled first as scratch files with `lake -d LEAN/patterns env lean`: 8 of 8 exit 0, with no warning and no error (`scratch_compile\`). They were then copied into the root by `place.sh` (refuses to overwrite; `cmp` byte-identical).
- **Lakefile and `Patterns.lean`:** unchanged, as in the precedents of `Patterns.Round2.*` and `Patterns.Spaces.Spin.*`.

**The examples** (`rows.json` in the work folder has every field):

| Row | Example at | Placed theorem it applies (`Round2.<Doc>.`) | Kind |
|---|---|---|---|
| 33 | ObjectCollapse.lean:35 | `collapse_changes_overlapped_odds` (ObjectCollapse.lean:80) | witnessed |
| 34 | ObjectCollapse.lean:52 | `joint_data_kept_by_pairing_map` (:105) | witnessed |
| 35 | ObjectCollapse.lean:67 | `density_identity_of_ratio_on_open` (:150) | witnessed |
| 36 | ObjectCollapse.lean:99 | `ratio_on_open_forces_one` (:198) | witnessed |
| 37 | CollapseFusion.lean:39 | `outcome_chance_bounds` (CollapseFusion.lean:86) | witnessed |
| 38 | CollapseFusion.lean:53 | `outcome_chance_positive_iff` (:141) | witnessed |
| 39 | CollapseFusion.lean:71 | `regroup_of_count` (:107) | no hypotheses; inner antecedents met |
| 40 | CollapseFusion.lean:90 | `one_or_several_of_fields` (:178) | witnessed |
| 41 | CollapseFusion.lean:106 | `collision_readings` (:198) | witnessed |
| 42 | AttrAmountOfEnergy.lean:44 | `pair_iff` (AttrAmountOfEnergy.lean:521) | witnessed |
| 43 | AttrAmountOfEnergy.lean:58 | `invariant_signed_dichotomy` (:280) | witnessed |
| 44 | AttrAmountOfEnergy.lean:82 | `identity_8f` (:115) | witnessed |
| 45 | AttrAmountOfEnergy.lean:94 | `both_sides_class` (:578) | witnessed |
| 46 | AttrAmountOfEnergy.lean:124 | `nonempty_any_two_nonzero` (:693) | witnessed |
| 47 | AttrAmountOfEnergy.lean:138 | `c3x_f_sharp` (:251) | witnessed |
| 48 | AttrAmountOfEnergy.lean:154 | `carriage_unseen_by_the_whole_g` (:483) | witnessed |
| 49 | AttrAmountOfEnergy.lean:170 | `bound_needed` (:142) | witnessed |
| 75 | AttrAmountOfEnergy.lean:181 | `c3x_f_fails_below` (:638) | witnessed |
| 52 | AttrHandedness.lean:33 | `c4_hypotheses_met_every_kappa` (AttrHandedness.lean:400) | witnessed |
| 53 | GranularityTheGrain.lean:48 | `modes_unbounded_near_one_mode` (GranularityTheGrain.lean:203) | witnessed |
| 54 | GranularityTheGrain.lean:63 | `finite_modes_under_band_trips` (:109) | witnessed |
| 55 | GranularityTheGrain.lean:84 | `distinguishable_waves_finite` (:560) | witnessed |
| 56 | GranularityTheGrain.lean:127 | `distinguishable_finite_action` (:700) | witnessed |
| 57 | GranularityTheGrain.lean:147 | `packet_scaling` (:615) | witnessed |
| 58 | ObjectGranularity.lean:68 | `pure_time_band` (ObjectGranularity.lean:150) | witnessed |
| 59 | ObjectGranularity.lean:80 | `family_attains_band` (:269) | witnessed |
| 60 | ObjectGranularity.lean:93 | `attains_only_band` (:291); also row 59's theorem, for A4 | witnessed |
| 61 | ObjectGranularity.lean:111 | `time_part_band` (:441) | witnessed |
| 62 | UnitsDistanceVelocity.lean:31 | `action_same_in_A_units` (UnitsDistanceVelocity.lean:75) | witnessed |
| 63 | UnitsDistanceVelocity.lean:38 | `energy_factor_from_action` (:88) | witnessed |
| 64 | UnitsDistanceVelocity.lean:49 | `log_entry_ratio_hasDerivAt` (:106) | witnessed |
| 65 | UnitsDistanceVelocity.lean:71 | `log_entry_ratio_eq` (:127) | witnessed |
| 66 | UnitsDistanceVelocity.lean:80 | `make_ratio_along_path` (:221) | witnessed |
| 67 | UnitsDistanceVelocity.lean:115 | `one_rate_iff_work_difference_integral_zero` (:183) | witnessed |
| 68 | UnitsDistanceVelocity.lean:144 | `balance_for_every_ratio_anySpace` (:393) | witnessed |
| 69 | UnitsDistanceVelocity.lean:163 | `same_holding_iff_ratio_stationary` (:317) | witnessed |
| 70 | UnitsDistanceVelocity.lean:180 | `same_holding_on_connected_iff` (:344) | witnessed |
| 71 | UnitsDistanceVelocity.lean:204 | `mode_ratio_same_iff` (:272) | witnessed |
| 72 | SpaceColour.lean:34 | `select_form_colour` (SpaceColour.lean:160) | no hypotheses; inner antecedents met |
| 73 | (none) | `closed_cycle_lattice_loop` (:188) | no hypotheses, an `iff`: comment only |

## 2. Build, checker, axioms, and how "no `sorry`" is confirmed for examples

- **Build** (05:21:54 to 05:22:14; `build_run.txt`). The command was `lake build` naming the 8 modules `Patterns.Round2.Witnesses.{ObjectCollapse, CollapseFusion, AttrAmountOfEnergy, AttrHandedness, GranularityTheGrain, ObjectGranularity, UnitsDistanceVelocity, SpaceColour}`, with `--log-level=error`. Its last lines:
  - "✔ [18530/18531] Built Patterns.Round2.Witnesses.UnitsDistanceVelocity (13s)"
  - "Build completed successfully (18531 jobs)."
  - exit 0.

  Only the 8 new modules were built. No other `lake build` was running in the root (process list); the other agents' processes were `lake env lean`, which only reads. Afterwards, outside `.lake` the only files of the root newer than this task's start are the 8 new modules and `REPORT.md`. Inside `.lake\build`, only the 8 modules' outputs are new.
- **Messages of the build.** A second `lake build` of the same 8 modules at the default log level rebuilt nothing; it replays the stored logs (`build_replay_all_messages.txt`). For the 8 modules it gives:
  - 28 style warnings "This line exceeds the 100 character limit", all on code lines of WITNESS-ROUND2's text, kept unchanged;
  - the 13 `#print axioms` lines of the private steps;
  - nothing else: no "declaration uses `sorry`", no error.
- **`leanchecker`** (`lake env leanchecker -v Patterns.Round2.Witnesses.<Doc>`; `leanchecker_run.txt`): exit 0 on all 8, 16 to 21 s each, and each printed "replaying" for its own module. It replays what a module stores: the 13 private steps, in 3 modules. An `example` is not stored in the `.olean`, so the checker does not see it. Its kernel check happens when the build elaborates it (below).
- **The examples have no axioms line of their own. Absence of `sorry` is confirmed in six ways:**
  1. **Lean's own check during the build.** In this toolchain, `example` runs the same elaboration as a theorem, inside `withoutModifyingEnv` (`Lean/Elab/MutualDef.lean` lines 1195 to 1205, `leanprover--lean4---v4.37.0-rc1\src`). That path reaches `addDecl`, which calls `warnIfUsesSorry` and then the kernel (`Lean/AddDecl.lean` lines 85 to 101 and 200 to 207). So an example that used `sorry` would log "declaration uses `sorry`", and an ill-typed one would fail the build. The build passed, and the replayed messages hold no such warning.
  2. **Twins** (`patterns_codex2\lean_writer_4\twins\Twin_<Doc>.lean`). Each module was copied with `example` replaced by `theorem lw4_row<NN>`, and nothing else changed. Compiled in scratch: exit 0 for 8 of 8. `#print axioms` gives `[propext, Classical.choice, Quot.sound]` on 39 of 39. A `#uses` check (WITNESS-ROUND2's) shows that each twin's proof term names its placed theorem, 39 of 39. Summary: `twin_axioms_summary.txt`; logs: `scratch_compile\twins_*.txt`.
  3. **The placed theorems the examples call** (`patterns_codex2\lean_writer_4\Axioms.lean`, which imports the 8 built modules; `axioms_output.txt`). `#print axioms` gives the three standard axioms on all 39 (rows 33 to 49, 52 to 72, 75).
  4. **The 13 private steps.** In-module `#print axioms` (build log) and `collectAxioms` (census): standard, with 0 on `sorryAx`.
  5. **Text.** None of `sorry`, `admit`, an `axiom` declaration, `native_decide`, `unsafe` or `implemented_by` occurs in the 8 files. The only `set_option` is `linter.unusedVariables false`, which the hypotheses named inside each `∃` need (`check_witness_modules.py`).
  6. **Census of the built modules** (`Axioms.lean`, `moduleData.constNames` and `collectAxioms`). The 8 modules store 13 constants, all `private`: 2 in AttrAmountOfEnergy, 2 in GranularityTheGrain and 9 in ObjectGranularity. That gives **0 public names**, 0 with `sorryAx` and 0 with a non-standard axiom. So the modules export no result.

## 3. Task 2: the Pilot's own record of the frozen goal

**Where the root records `round_character_spectrum_goal` or its leaves as open or frozen**, and what was done with each:

| Place | What it says | Done |
|---|---|---|
| `reports/pilot/MF/REPORT.md` line 25 (goal 11), lines 59 to 61 (leaves), line 5 (summary), line 204 (open M leaves) | **split**; leaves "open" | **Updated** (below) |
| `reports/pilot/MF/register.json`, leaves[5] to [7] | `"status": "open"` | **Not changed:** generated; guard; pinned (section 4) |
| `reports/pilot/MF/tables/leaves.json` (register.json's source) | `"status": "open"` | **Not changed:** generator source; useless without deps.json (section 4) |
| `Pilot/MF/Splits.lean` lines 146, 152, 160 (and 276) | docstrings "**M (open).**" | **Not changed:** rebuild of about 20 modules (section 4) |
| `Patterns/Finite/Targets.lean` lines 41 to 44 | "**Missing step:** ..." | **Not changed:** frozen (section 4) |
| `reports/unified/axioms_premises/DEFINITIONS_ATTRIBUTES_v0.1.md` line 230 | the round sphere's spectrum "BLOCKED (`round_character_spectrum_goal`, ...)" | Not the Pilot's record; listed only |
| `reports/LEAN-2A_report.md`, `reports/LEAN-3_audit.md`, `LEAN-3_claims.json` | the goal, as of 29 November | Historical reports, not records of status. `LEAN-2A_report.md` is frozen in `FREEZE_finite.json`. Not changed |

**The history copy.**
- The root has no history folder (searched outside `.lake`). Its convention is a `.before_<tag>` copy beside the file, as in `Patterns/Finite/Numerics.lean.before_lw1`, `reports/pilot/lakefile.toml.before_pilot` and `minimum-scale/README.before_CO-3_2026-12-02.md`.
- So the copy is `reports/pilot/MF/REPORT.md.before_lw4` (`cp -p`), sha256 `18e3bc412689b2dde33e9517fdf88be63456935abbe5a94970ff6ed4aae65512`.
- Second copies are in `LEAN-WRITER-4_work\history\` (`REPORT.md.before_lw4`, `REPORT.md.after_lw4`).

**Every change to `REPORT.md`** (the full diff is in `LEAN-WRITER-4_work\REPORT.md.diff`). Every existing line keeps its number, so LEAN-WRITER-3's references to "line 25" and "lines 59 to 61" stay valid. New sha256: `294c19cbc2779e6bdc64e9027a2fa7d86c74e60fa27c9260a47c0e51dea76b64`.

1. **Line 5, the summary.** This sentence was appended: "**Update, 6 December 2026:** goal 11, `round_character_spectrum_goal`, is proved as frozen on the Pilot's carrier, by `SpaceSpin.Gap1.round_character_spectrum_goal_pilot` (`Patterns/Spaces/Spin/Instances.lean:235`), and its three leaves are proved; so 10 of the 15 goals are closed and 5 are split. Section 12 gives the proofs and the checks." The text of 29 November before it is unchanged.
2. **Line 25, the row of goal 11.**
   - Status: "**split**" became "**proved** (6 December 2026; **split** on 29 November), as frozen, on the Pilot's carrier (section 12)".
   - Theorem: the goal's proof, `SpaceSpin.Gap1.round_character_spectrum_goal_pilot` (`…/Instances.lean:235`), was added before the split.
   - Leaves: "…, all open" became "…: open on 29 November, all three **proved** on 6 December (section 12)".
3. **Lines 59, 60 and 61, the leaf table.** Each "open" became "**proved** (6 December 2026; open on 29 November)" with its proof:
   - `SpaceSpin.B5d_round_carrier_closed` (`Patterns/Spaces/Spin/Bridge.lean:728`);
   - `SpaceSpin.B6a_existence` (`Bridge.lean:796`), "on the Pilot's carrier";
   - `SpaceSpin.Gap1.rcs_exhaustion_pilot` (`Instances.lean:242`), "on the Pilot's carrier".
4. **Line 204, the 14 open M leaves.** This parenthesis was appended: "(Update, 6 December 2026: three of them, `round_carrier_closed`, `rcs_existence` and `rcs_exhaustion`, are now proved; section 12.)"
5. **New section 12**, "Update, 6 December 2026: goal 11 proved (LEAN-WRITER-4)", lines 230 to 251. It gives:
   - the goal's proof and its type;
   - the frozen definition, unchanged (`FREEZE_finite.json`'s `ca550a07…`), and what `PCar` and `PL` are;
   - the three leaves' proofs, and the Pilot's own split applied to them (`#check`);
   - the checks: CHECK-SPIN-GAP1 claim 3 AGREE, with `leanchecker` exit 0; LEAN-WRITER-3's build and checker; my `#print axioms`;
   - what this update did not change, including the leaf `rcm_polynomial_dimension` (goal 12, line 63). That leaf has a proof in the root too, `SpaceSpin.polynomial_dimension` (`Laplacian.lean:1272`, axioms standard), but this update left its row as it was, because it is outside this task's goal.

**What I checked before writing "proved"** (`axioms_output.txt`). These `#check` lines typecheck:
- `round_character_spectrum_goal_pilot : Patterns.Finite.Targets.round_character_spectrum_goal SpaceSpin.PCar SpaceSpin.PL`;
- `B5d_round_carrier_closed : Pilot.Leaf.round_carrier_closed`;
- `B6a_existence : Pilot.Leaf.rcs_existence PCar PL`;
- `Gap1.rcs_exhaustion_pilot : Pilot.Leaf.rcs_exhaustion PCar PL`;
- `Pilot.Split.round_character_spectrum_goal_split PCar PL B6a_existence rcs_exhaustion_pilot`, which has the goal's type;
- `polynomial_dimension : Pilot.Leaf.rcm_polynomial_dimension`.

`#print axioms` gives the three standard axioms on all five theorems. The line numbers 235, 242, 728, 796 and 1272 were checked in the files.

## 4. Changes not made (they would touch more than a record), each listed

1. **`Patterns/Finite/Targets.lean`, the docstring of the goal (lines 41 to 44, "**Missing step:** ...").**
   - The file is in the Pilot's freeze manifest `reports/pilot/FREEZE_finite.json` (sha256 `ca550a07…`), so any byte change fails the guard's G1 ("nothing frozen changes").
   - If the project manager wants it changed, it is a re-freeze: the manifest is rewritten with `guard.py freeze`.
   - I did not check whether `tools\freeze_hash.py` would see a docstring change; PROOFS.json's statement hash cuts the statement.
2. **`Pilot/MF/Splits.lean`, docstrings only.** Proposed text, one line each, so that no line number moves:
   - line 146, `/-- **M (open).** See ...`, becomes `/-- **M (proved, 6 December 2026: `SpaceSpin.B5d_round_carrier_closed`, `Patterns/Spaces/Spin/Bridge.lean:728`).** See ...`;
   - line 152 becomes `/-- **M (proved on the Pilot's carrier `PCar`, `PL`, 6 December 2026: `SpaceSpin.B6a_existence`, `Patterns/Spaces/Spin/Bridge.lean:796`).** Existence: ...`;
   - line 160 becomes `/-- **M (proved on the Pilot's carrier `PCar`, `PL`, 6 December 2026: `SpaceSpin.Gap1.rcs_exhaustion_pilot`, `Patterns/Spaces/Spin/Instances.lean:242`).** Exhaustion: ...`;
   - line 276 (the split's docstring) gets an added sentence: "The goal itself is proved on the Pilot's carrier by `SpaceSpin.Gap1.round_character_spectrum_goal_pilot` (`Patterns/Spaces/Spin/Instances.lean:235`)."

   **Why not made.** These are docstrings only, which the brief allows. But a source change makes the build of `Pilot.MF.Splits` stale, and of everything that imports it:
   - the 7 `Patterns.Spaces.Spin.*` modules that LEAN-WRITER-3 just built and checked;
   - `Pilot`, `Pilot.MF.Read` and `Pilot.MF.Unknowns`;
   - `Quarks.Up.Spin`, and through it `Quarks`, `Quarks.Up.Wholes` and `ParticlePatterns.Composition`, and on.

   The brief allows a build of the new modules only. So the edit would either leave the root with stale outputs, or need a build of existing modules, and the next writer's `--no-build` check would fail. It is for the project manager, with one builder.
3. **`reports/pilot/MF/register.json` and its source `tables/leaves.json`.**
   - `register.json` is generated: `scripts/gen_closures.py` merges `tables/leaves.json` with `tables/instances.json`.
   - It is pinned by sha256 (`d09d1c05…`) in `particle-patterns/reports/CONFINE-1/register.json`.
   - **Trial, in scratch** (`LEAN-WRITER-4_work\register_trial_proved.json`). The Pilot's `guard.py audit MF/deps.json MF/register.json` gives 0 problems as the register stands. With the three leaves marked "proved" it gives **3 G5 problems**: "M leaf … marked proved but no theorem without hypotheses concludes it". The reason is that `deps.json` (written by `Pilot/MF/Read.lean` over 5 `Pilot.MF` modules) holds no `Patterns.Spaces.Spin` declaration.
   - So the record cannot be changed there without the generator chain in section 5.5.

## 5. What the generators must pick up (none of these files was edited)

1. **`plan\PROOFS.json`** (through the source of `tools\make_proofs.py`; never by hand). For the row `ROOT-L:Patterns/Finite/Targets.lean:Patterns.Finite.Targets.round_character_spectrum_goal`:
   - `state`: frozen → proved, or reviewed (CHECK-SPIN-GAP1 is a T5 review of the same statement and proof text; the project manager decides);
   - `review`: CHECK-SPIN-GAP1, claim 3 AGREE;
   - `state_basis`: `Patterns/Spaces/Spin/Instances.lean:235`, with LEAN-WRITER-3's build, `leanchecker` and axioms.

   The full texts are in `LEAN-WRITER-3_work\rows.json`, `proofs_json`. Rows for the 8 Spin theorems named there wait until the catalog reads local ROOT-L modules.
2. **`plan\LISTS.md`** (regenerated from PROOFS.json):
   - line 1185: 5 → 4 statements, without `round_character_spectrum_goal`;
   - line 1456: 2 → 1 statement, `round_character_multiplicity_goal` only.
3. **The catalog.**
   - `GAP:lean_to_come:9a85155a` (the frozen goal) and `GAP:lean_sorry:363d8cb4` should become CLOSED ON FILE, with the candidates and checks in LEAN-WRITER-3's `rows.json`; a hunt or the project manager writes the verdicts.
   - At its next rebuild, the 8 modules `Patterns.Round2.Witnesses.*` are new ROOT-L modules. They declare no public constant (13 private steps), so they should give no row; if the catalog lists modules without rows, they appear there by design.
4. **`plan\FROZEN.json`: nothing required.** The examples are not rows. If the project manager wants the guard recorded on each row, an optional field `witness` could hold `Patterns/Round2/Witnesses/<Doc>.lean:<line>`, taken from section 1 or `LEAN-WRITER-4_work\rows.json`. Row 73 needs none, and row 52's example is the guard of row 52 itself.
5. **The Pilot's register chain**, in this order:
   1. `Pilot/MF/Read.lean` must also read `Patterns.Spaces.Spin.Bridge` and `Patterns.Spaces.Spin.Instances` when it writes `deps.json`. This is code of an existing module, not changed here.
   2. In `tables/leaves.json`, the three leaves get `"status": "proved"` and the theorem names.
   3. `register.json` is re-merged. `gen_closures.py` would also rewrite `Pilot/MF/DataClosures.lean`, so a merge-only run is needed.
   4. `guard.py audit` should then give 0 problems.
   5. CONFINE-1's pin of `register.json` must be updated.
   6. The same chain could take `rcm_polynomial_dimension` (proved by `SpaceSpin.polynomial_dimension`), if the project manager wants goal 12's leaf recorded.
6. **The `wf` bindings of `REPORT.md`** (they follow from this task's change). `wf/bindings.json`, entry `electric.pilot_report_MF` (made by `wf/tools/make_policy.py`), and `wf/extracts/electric/INDEX.json` (made by `wf/tools/extract_electric.py`) pin REPORT.md at `18e3bc41…`. It is now `294c19cb…`.
   - The bindings' own note: "a binding whose file changes is a new edition; the page build (P02) and the assembler check these hashes". `wf/tools/assemble_wf.py` stops on a changed input for any unit that binds it.
   - So either the binding is renewed as a new edition, or, if the electric page must keep its edition, `REPORT.md.before_lw4` is copied back; it is byte-identical to the old file. The project manager decides.
7. **The Pilot's freeze check, found as it stood, not from this task.** `guard.py check FREEZE_finite.json FREEZE_analysis.json` reports `Patterns/Finite/Numerics.lean` and `reports/scripts/gen_numerics.py` CHANGED. Both have `.before_lw1` copies from LEAN-WRITER-1. `Targets.lean` is unchanged.

## 6. Rules

- **No theorem and no proof edited.** No Round2 module was touched (sha256 8 of 8 unchanged). Each example's statement and proof is WITNESS-ROUND2's text (code equality, 8 of 8). No statement of any theorem was changed in Task 2.
- **PROOF_GATE.** No theorem was added to the library: the census finds 0 public constants. Each example still fixes one member (WITNESS-ROUND2 §4 point 1); as `example` blocks, by the project manager's decision, they carry no claim, export nothing, and G8 counts no new proof.
- **Rule 9:** nothing is weakened. The record now says "proved" exactly where the Lean proves it, and "on the Pilot's carrier" where the leaf is stated on a carrier.
- **Rule 7:** no law and no premise added.
- **Rule 8:** no premise of general relativity is touched.
- **Rule 10:** no rule offered.
- **Rule 11:** the members' numbers are exact, as in WITNESS-ROUND2.
- **Unreviewed laws and imports these results rest on:** none.
- **Never list.**
  - There was no `lake build` of the whole root: one build of the 8 new modules, and one replay of their logs.
  - No theorem or proof was edited.
  - Writes went only to: the 8 new modules; `REPORT.md` and its `.before_lw4` copy; `patterns_codex2\lean_writer_4\`; and this folder and `LEAN-WRITER-4_work\`.
  - Nothing was written in `patterns_codex` or `gemini`, nor in `patterns_codex2` outside `lean_writer_4\`.
  - Nothing was pushed. No sub-agent was spawned. No Downloads folder was opened. No recursive listing was run from `HOME` or a drive root; one `find` and one `grep -r` were run inside the patterns root, with `.lake` excluded.
  - Python was run as `python -I -B -X utf8`.

## 7. Files

`reviews\LEAN-WRITER-4_work\`:
- the scripts: `compose_witnesses.py`, `check_witness_modules.py`, `scratch_compile.sh`, `place.sh`, `make_axioms.py`;
- `rows.json`, with row, module, line, placed theorem, `placed_at` and the twin's name;
- `compose_log.txt`, `check_root.txt`, `scratch_compile\` (the 16 logs and `exits.txt`) and `place_run.txt`;
- `build_run.txt`, `build_replay_all_messages.txt`, `leanchecker_run.txt`, `axioms_output.txt` and `twin_axioms_summary.txt`;
- `register_trial_proved.json`, the guard trial, scratch only;
- `REPORT.md.diff` and `history\`.

Scratch Lean: `LEAN\patterns_codex2\lean_writer_4\` (`Witnesses\`, `twins\`, `Axioms.lean`).
