**State: DONE, Sun 6 December 2026, 04:04 to 04:26 PST (by `date`), on the 2026 Laptop.** LEAN-WRITER-2, the one Lean writer of `LEAN\patterns` for this task (template T4). 40 of the 41 round-2 rows in state `proved` or `verified` are placed, in 8 NEW modules (one per holding document), built, kernel-checked, hash-confirmed and marked `placed` in `plan\FROZEN.json`. One row is NOT placed: row 51 `addVel_line`, an instance of row 50 (frozen, not proved); section 3 says exactly what blocks it. Work files: `reviews\LEAN-WRITER-2_work\`. State file: `reviews\LEAN-WRITER-2_STATE.md`.

# LEAN-WRITER-2 · hand-back

## 0. In brief

- **Placed: 40 rows** (rows 33 to 49, 52 to 73, 75 of FROZEN.json). **Not placed: row 51** (blocked), and, as the brief says, rows 50 and 74 (frozen).
- **Files:** 8 new files in a new folder, `LEAN\patterns\Patterns\Round2\`. No existing file of the root was changed. No lakefile or roots change was needed (section 1).
- **Statements:** each is the frozen text, character for character. sha256 (`--v1`) and sha256_full recompute equal on the placed files, 40 of 40.
- **Build:** `lake build` of the 8 new modules only: exit 0. Nothing else was rebuilt.
- **Kernel checker:** `lake env leanchecker` on each new module: exit 0, 8 of 8.
- **Axioms:** `#print axioms` on the 40 placed theorems: `[propext, Classical.choice, Quot.sound]`, 40 of 40.
- **FROZEN.json:** backed up as `plan\FROZEN.json.before_writer2`; 40 rows set to `placed`, each with `file_placed` (path:line) and `placed` (date, checks, "by the 2026 Laptop"). No other field touched (checked by script).

## 1. Where the modules are, and why no root file changed

| Module (new file) | Holding document | Rows | Lines | sha256 |
|---|---|---|---|---|
| `Patterns.Round2.ObjectCollapse` | object-collapse | 33, 34, 35, 36 | 232 | `f2648758fac8feb6a6667e3f959d3d6c8f9d46b84c9fbb8b06fd3dfbd8b990af` |
| `Patterns.Round2.CollapseFusion` | collapse-fusion | 37, 38, 39, 40, 41 | 217 | `bfe07a4c3ae72e74eb987d4e2a0214e946db1997ff8795a976278c2c34a90c82` |
| `Patterns.Round2.AttrAmountOfEnergy` | attr-amount-of-energy | 42 to 49, 75 | 746 | `d3ff0bac9ece20cc7a2ca897f94f720264f4ba629cfda721841fc9e11bcce19d` |
| `Patterns.Round2.AttrHandedness` | attr-handedness | 52 | 442 | `32f016933a97ba8650928e93d8b18514be33036aceb30dbb6a1b3aacc2bd0d92` |
| `Patterns.Round2.GranularityTheGrain` | granularity-the-grain | 53 to 57 | 726 | `ee2d975e899399e954c2895e09bec0e095a83e33765664a03ddf74f70297a211` |
| `Patterns.Round2.ObjectGranularity` | object-granularity | 58 to 61 | 456 | `682d2112fd50bee5b6d801cf22fab228a87a064f587654e8344a5a68726261ff` |
| `Patterns.Round2.UnitsDistanceVelocity` | units-distance-velocity | 62 to 71 | 423 | `eda483548b99db0c1b03dba5ee53a28bf416179a0936e2479fc4cdc0b57d2742` |
| `Patterns.Round2.SpaceColour` | space-colour | 72, 73 | 233 | `708d2ebc8a4f3dd9dda5589da74a32605fc3e083065495b0ff281ebd387483cc` |

- **Namespaces:** `Round2.<Doc>` (for example `Round2.ObjectCollapse.ratio_on_open_forces_one`). No `Round2` namespace existed in the root (searched).
- **Lakefile and roots: no change.** The `Patterns` library (`lakefile.toml`, `[[lean_lib]] name = "Patterns"`, default roots) already covers every module under `Patterns\`. The precedent is the placement of rows 1 to 4: `Patterns.Math.SpaceChargeMath` (LEAN-P1, 4 December) is a module of that library that `Patterns.lean` does not import. The new modules follow it: `Patterns.lean` is unchanged, so no history copy was needed.
- **Checked after the work:** outside `.lake`, the only files of the root newer than this task's first file are the 8 new ones. Inside `.lake\build`, the only changed files are the 8 modules' build outputs.

## 2. How each module is made (the adaptation, in full)

The modules are composed by `LEAN-WRITER-2_work\compose_modules.py` (with `leandecls.py`), then checked by `check_hashes.py`.

- **Statements.** Each theorem is the row's whole statement, cut from its `file_frozen` by `tools\freeze_hash.py` (the default cut), and pasted unchanged.
- **Proofs.** Each proof is the text of the proving declaration (`file_proved`, `theorem_proved`) from its `:=` on, unchanged except for the renames listed in section 4.
- **Steps the proofs use.** A proof that calls other declarations of its proving file gets them copied from that file, in that file's order and scoping (its `open`, `variable`, `section` lines), each made `private`. They are steps inside the proof (PROOF_GATE point 7) and add no public statement. Count per module: ObjectCollapse 2, CollapseFusion 0, AttrAmountOfEnergy 13, AttrHandedness 25, GranularityTheGrain 22, ObjectGranularity 18, UnitsDistanceVelocity 4, SpaceColour 5. Where two proving files of one module hold the same step (`cq_pos`, `rad_pos`, `sep_finite` and others), one copy is kept, after a check that the two texts are equal.
- **Definitions the statements use.**
  - Where the root's library already holds a definition, it is imported, not copied. This applies to `volumeOdds`, `pair`, `joint`, `occ` (`CollapseFromObservation`; the frozen file's copies equal them byte for byte, by the audit's `check_defs.py`) and to `Packet`, `Space` (`MinimumScale.MS`).
  - Every other definition is copied byte for byte from the row's `file_frozen`: `outcomeChance`, `Fus`, `Sep`, `CollisionCandidate`, `CanProduceFrom`; `cq`, `dcq`, `kx`, `dkx`; `gam`, `formK`, `alongLine`, `turnOf`, `addVel`; `partOn`, `ovl`, `scale`; `harm`, `readJ`, `readE`, `Wave`, `ColourTargets`.
- **Imports.** Each module imports only Mathlib and the root's modules its statements and proofs need:
  - `CollapseFromObservation.Joint` and `.OddsJoin` (object-collapse);
  - `CollapseFromObservation.Decay` (collapse-fusion);
  - `MinimumScale.LeastStep` (granularity-the-grain);
  - `MinimumScale.Pairing` (object-granularity);
  - Mathlib only (the other four).

  Imports that cannot be made from this root were removed, and what they supplied is copied:
  - the gemini root: `Proofs.SR.FromConservation` for `gam`, `gam_pos`, `gam_sq`, and `Proofs.General.Base` for `log_ratio_eq_integral` (OB-2), each copied as a private step, statement and proof unchanged;
  - the drafts: `Drafts.CollapseDecay`, `CollapseFusion`, `Old.CollapseFusion`, `PureMath.MomCore`. Their definitions come from `file_frozen`, and their other declarations are not used.
  - The proving file `DeriveEnergyC3Scratch.lean` imports `Quarks.Up.Inertia`; the two proofs taken from it do not use it, so it is not imported.
- **Opens.** Lines that opened namespaces which exist only in the drafts or the gemini root were dropped. The files' `open ... Decay TotalsKept ConservationAxiom CollapseAxiom` became `open Finset CollapseFromObservation CollapseFromObservation.Decay`. In the MinimumScale modules, `open MinimumScale MinimumScale.MS` was added, and `open Packet` became `open MinimumScale.MS.Packet`.
- **Docstrings.** Each placed theorem has a new docstring giving:
  - its card, its row and its holder;
  - its class (`general_or_specific`) and its premises (the row's `premises`, with their labels);
  - its first 16 hex digits of sha256_full, its `file_frozen`, and its proving declaration.

  None holds the word `sorry` or a message number. **Row 33** keeps its frozen name (the name is inside the hashed statement). Its docstring opens with correction 16's sentence, "The odds' core; the collapse enters only through `w` and `w'`.", which is the second option of its `merge_note`.
- **Scratch first.** All 8 were compiled first as scratch copies in `LEAN\patterns_codex2\lean_writer_2\Round2\`, with `lake -d LEAN\patterns env lean`: exit 0, no error, no `sorry`. The outputs are in `LEAN-WRITER-2_work\scratch_compile\`. The root's copies are byte-identical to the scratch copies (checked with `cmp`).

## 3. Per row

`file_placed` is in `LEAN\patterns\Patterns\Round2\`. "v1" and "full": the hash recomputed on the placed file equals the row's `sha256` and `sha256_full`.

| Row | Name | Placed at | Proving declaration | v1 / full |
|---|---|---|---|---|
| 33 | collapse_changes_overlapped_odds | ObjectCollapse.lean:80 | DeriveC2.collapse_changes_overlapped_odds | yes / yes |
| 34 | joint_data_kept_by_pairing_map | ObjectCollapse.lean:105 | DeriveC2.occ_joint_map | yes / yes |
| 35 | density_identity_of_ratio_on_open | ObjectCollapse.lean:150 | DeriveC2.density_identity_of_ratio_on_open | yes / yes |
| 36 | ratio_on_open_forces_one | ObjectCollapse.lean:198 | CheckC2.ratio_on_open_forces_one | yes / yes |
| 37 | outcome_chance_bounds | CollapseFusion.lean:86 | CollapseFusion.outcome_chance_bounds | yes / yes |
| 38 | outcome_chance_positive_iff | CollapseFusion.lean:141 | DeriveFusionA1.outcome_chance_positive_iff_of | yes / yes |
| 39 | regroup_of_count | CollapseFusion.lean:107 | CollapseFusion.regroup_of_count | yes / yes |
| 40 | one_or_several_of_fields | CollapseFusion.lean:178 | FixFusionA1.one_or_several_of_fields | yes / yes |
| 41 | collision_readings | CollapseFusion.lean:198 | FixFusionA1.collision_readings | yes / yes |
| 42 | pair_iff | AttrAmountOfEnergy.lean:521 | DeriveEnergyC3.pair_iff | yes / yes |
| 43 | invariant_signed_dichotomy | AttrAmountOfEnergy.lean:280 | CheckC38f.invariant_signed_dichotomy | yes / yes |
| 44 | identity_8f | AttrAmountOfEnergy.lean:115 | CheckC38f.identity_8f | yes / yes |
| 45 | both_sides_class | AttrAmountOfEnergy.lean:578 | DeriveEnergyC3.both_sides_class | yes / yes |
| 46 | nonempty_any_two_nonzero | AttrAmountOfEnergy.lean:693 | CheckFreezeRound2.nonempty_any_two_nonzero_support | yes / yes |
| 47 | c3x_f_sharp | AttrAmountOfEnergy.lean:251 | CheckC38f.c3x_f_sharp | yes / yes |
| 48 | carriage_unseen_by_the_whole_g | AttrAmountOfEnergy.lean:483 | CheckC38f.carriage_unseen_by_the_whole_g (TestCardG.lean) | yes / yes |
| 49 | bound_needed | AttrAmountOfEnergy.lean:142 | CheckC38f.bound_needed | yes / yes |
| 51 | addVel_line | **NOT PLACED** | (CheckC4.addVel_line) | blocked, see below |
| 52 | c4_hypotheses_met_every_kappa | AttrHandedness.lean:400 | CheckC4.c4_hypotheses_met_every_kappa | yes / yes |
| 53 | modes_unbounded_near_one_mode | GranularityTheGrain.lean:203 | DeriveGrain.modes_unbounded_near_one_mode | yes / yes |
| 54 | finite_modes_under_band_trips | GranularityTheGrain.lean:109 | DeriveGrain.finite_modes_under_floor | yes / yes |
| 55 | distinguishable_waves_finite | GranularityTheGrain.lean:560 | CheckFreezeRound2GP3.distinguishable_waves_finite_infinite | yes / yes |
| 56 | distinguishable_finite_action | GranularityTheGrain.lean:700 | MinimumScale.MS.CheckFreezeRound2.distinguishable_finite_action_uniform | yes / yes |
| 57 | packet_scaling | GranularityTheGrain.lean:615 | MinimumScale.MS.CheckFreezeRound2.packet_scaling_full | yes / yes |
| 58 | pure_time_band | ObjectGranularity.lean:150 | MinimumScale.MS.TickScratch.pure_time_band | yes / yes |
| 59 | family_attains_band | ObjectGranularity.lean:269 | MinimumScale.MS.TickScratch.family_attains_band | yes / yes |
| 60 | attains_only_band | ObjectGranularity.lean:291 | MinimumScale.MS.TickScratch.attains_only_band | yes / yes |
| 61 | time_part_band | ObjectGranularity.lean:441 | MinimumScale.MS.TickScratch.time_part_band | yes / yes |
| 62 | action_same_in_A_units | UnitsDistanceVelocity.lean:75 | DeriveUnitsA2.action_same_in_A_units | yes / yes |
| 63 | energy_factor_from_action | UnitsDistanceVelocity.lean:88 | DeriveUnitsA2.energy_factor_from_action | yes / yes |
| 64 | log_entry_ratio_hasDerivAt | UnitsDistanceVelocity.lean:106 | DeriveUnitsA2.log_entry_ratio_hasDerivAt | yes / yes |
| 65 | log_entry_ratio_eq | UnitsDistanceVelocity.lean:127 | DeriveUnitsA2.log_entry_ratio_eq | yes / yes |
| 66 | make_ratio_along_path | UnitsDistanceVelocity.lean:221 | DeriveUnitsA2.make_ratio_along_path | yes / yes |
| 67 | one_rate_iff_work_difference_integral_zero | UnitsDistanceVelocity.lean:183 | DeriveUnitsA2.one_rate_iff_work_difference_integral_zero | yes / yes |
| 68 | balance_for_every_ratio_anySpace | UnitsDistanceVelocity.lean:393 | DeriveUnitsA2.balance_for_every_ratio_anySpace | yes / yes |
| 69 | same_holding_iff_ratio_stationary | UnitsDistanceVelocity.lean:317 | DeriveUnitsA2.same_holding_iff_ratio_stationary | yes / yes |
| 70 | same_holding_on_connected_iff | UnitsDistanceVelocity.lean:344 | DeriveUnitsA2.same_holding_on_connected_iff | yes / yes |
| 71 | mode_ratio_same_iff | UnitsDistanceVelocity.lean:272 | DeriveUnitsA2.mode_ratio_same_iff | yes / yes |
| 72 | select_form_colour | SpaceColour.lean:160 | DeriveColourC6.select_form_colour | yes / yes |
| 73 | closed_cycle_lattice_loop | SpaceColour.lean:188 | CheckFreezeRound2.closed_cycle_lattice_loop | yes / yes |
| 75 | c3x_f_fails_below | AttrAmountOfEnergy.lean:638 | CheckFreezeRound2.c3x_f_fails_below | yes / yes |

**Row 51 `addVel_line`: what blocks it, exactly.**
- It is an instance of row 50 `change_of_frame_every_direction` (iv) on one line. Its `general_or_specific` says so, and its `merge_note` reads: "it enters as an instance file whose docstring begins "Instance of `change_of_frame_every_direction`"".
- Template T2 (the series file) and this brief say that an instance's module imports the general one, and that the instance's proof applies the general theorem. The author, quoted in `LEAN-W3_MESSAGE.md`: "The case specific lean proof can ONLY use a generic lean proof and show that this is a valid example of the proof".
- Row 50 is `frozen`, not proved as written. The determinant conjunct needs `det(alongLine) = 1` and `det(turnOf Q) = det Q`, which are on file nowhere (CHECK-FREEZE-ROUND2 3.2). So there is no general theorem to import or apply.
- Placing row 51 with its own direct proof (`CheckC4.addVel_line`, `C4Proofs.lean` line 378) would break that rule, so it was not placed.
- **It needs** row 50 proved as frozen (with correction 10's three conjuncts) and placed first. Then `addVel_line` goes into an instance module that imports it. Its proof applies (iv), and for κ = 0, where (iv) as frozen says nothing on the turn, the turn's identity is a calculation on the case's own functions (on `(0, x)` both sides give `(0, x)`).
- Its state stays `proved` in FROZEN.json.

## 4. Every name that differs from a card or from its proving file

**Placed names that differ from the name a card prints.** The placed name is always the row's frozen name, which is inside the hashed statement.
- Rows 35, 36: the card names `clock_ratio_levelsets_no_interior` (OC-1c); placed as `density_identity_of_ratio_on_open` (output (a)) and `ratio_on_open_forces_one` (output (b)).
- Rows 42, 43: the card names `every_store_on_the_centre_clock` (C3); placed as `pair_iff` (output (d)) and `invariant_signed_dichotomy` (output (h)).
- Row 45: the card names `carriage_unseen_by_the_whole` (C3-X); placed as `both_sides_class` (outputs (a) to (d)).
- Row 53: the card names `whole_value_leaves_modes_unbounded` (c3); placed as `modes_unbounded_near_one_mode` (output (ii)). The name `whole_value_leaves_modes_unbounded` stays a private step inside it, because the proving file's proof of (ii) calls (i) as its first step (FREEZE-MERGE-2 section 4).
- Row 73: the card names `closed_cycle_lattice` (c6 (ii)); placed as `closed_cycle_lattice_loop` (O1, its general form). The specific `closed_cycle_lattice` (ε = ½) is not placed.
- Rows 62 to 71: card U-1R (`one_rate_iff_equal_work` in the frozen file's header) is placed as its ten conjunct theorems, under their row names.

**Proving declarations under another name**, renamed to the row's name in the placed file:
- `occ_joint_map` → `joint_data_kept_by_pairing_map` (34)
- `outcome_chance_positive_iff_of` → `outcome_chance_positive_iff` (38)
- `nonempty_any_two_nonzero_support` → `nonempty_any_two_nonzero` (46)
- `finite_modes_under_floor` → `finite_modes_under_band_trips` (54)
- `distinguishable_waves_finite_infinite` → `distinguishable_waves_finite` (55)
- `distinguishable_finite_action_uniform` → `distinguishable_finite_action` (56)
- `packet_scaling_full` → `packet_scaling` (57)

**One private step renamed.** The proof of row 55 calls TestGP3's own `distinguishable_waves_finite`, the proposed text without (iii)'s closing clause, as its first step. That name is now row 55's, so the step is the private `distinguishable_waves_finite_proposed`. It is the only helper renamed.

**Copies of the gemini root.** In `UnitsDistanceVelocity`, `Proofs.FieldEquations.log_ratio_eq_integral` is called as the private copy `log_ratio_eq_integral`. In `AttrHandedness`, `gam_pos` and `gam_sq` are private copies of `Proofs.SR.FromConservation`'s. Their statements and proofs are unchanged.

**For the controlling session.**
- These are now second copies of definitions held elsewhere: `outcomeChance` (the decay draft's, held by `collapse-decay`), `Fus` and `Sep` (the fusion draft's), and `gam` (gemini). When the decay or fusion draft is placed in this root, it should import `Patterns.Round2.CollapseFusion` or the reverse, so that each definition exists once.
- Row 38's `merge_note` condition (rename the draft's same-named declaration when it is re-based) is the draft's, still open.

## 5. Build, kernel checker, axioms

- **Before building:** `lake build CollapseFromObservation.Joint CollapseFromObservation.OddsJoin CollapseFromObservation.Decay MinimumScale.LeastStep MinimumScale.Pairing --no-build` gave "All targets up-to-date (18499 jobs)", exit 0, so the build could rebuild nothing but the new modules. No other `lake build` was running in the root (process list checked; the other agents' `lake env lean` and `leanchecker` were read-only).
- **Build** (04:20, `LEAN-WRITER-2_work\build_run.txt`): `lake build Patterns.Round2.ObjectCollapse Patterns.Round2.CollapseFusion Patterns.Round2.AttrAmountOfEnergy Patterns.Round2.AttrHandedness Patterns.Round2.GranularityTheGrain Patterns.Round2.ObjectGranularity Patterns.Round2.UnitsDistanceVelocity Patterns.Round2.SpaceColour --log-level=error`. Its last lines:
  ```
  ✔ [18500/18515] Built Patterns.Round2.ObjectGranularity (9.0s)
  ✔ [18502/18515] Built Patterns.Round2.CollapseFusion (11s)
  ✔ [18504/18515] Built Patterns.Round2.ObjectCollapse (11s)
  ✔ [18506/18515] Built Patterns.Round2.SpaceColour (12s)
  ✔ [18508/18515] Built Patterns.Round2.UnitsDistanceVelocity (13s)
  ✔ [18510/18515] Built Patterns.Round2.AttrHandedness (14s)
  ✔ [18512/18515] Built Patterns.Round2.AttrAmountOfEnergy (17s)
  ✔ [18514/18515] Built Patterns.Round2.GranularityTheGrain (17s)
  Build completed successfully (18515 jobs).
  build exit=0 25s
  ```
  Only the 8 new modules were built: one `lake build` invocation naming the 8, never the root as a whole.
- **Kernel checker** (`lake env leanchecker Patterns.Round2.<Module>`, `LEAN-WRITER-2_work\leanchecker_run.txt`): exit 0 for all 8 (16 to 19 s each), no message.
- **Axioms** (`patterns_codex2\lean_writer_2\Axioms.lean`, which imports the 8 built modules; `lake env lean` exit 0; output in `axioms_output.txt`): all 40 placed theorems depend on `[propext, Classical.choice, Quot.sound]` only. Each module also prints its own axioms at its end, as `Patterns.Math.SpaceChargeMath` does.
- **Forbidden tokens:** none of `sorry`, `admit`, an axiom declaration, `native_decide`, `unsafe`, `implemented_by` or a non-linter `set_option` in any placed file (`verify_codex_lean.py`'s pattern).

## 6. Hashes

`LEAN-WRITER-2_work\check_hashes.py` on the root's folder (output `check_hashes_root.txt`, rows in `rows.json`) recomputes with `tools\freeze_hash.py` itself (`statements`, `statements_v1`):
- sha256 (`--v1`): 40 of 40 equal to the rows';
- sha256_full: 40 of 40 equal to the rows';
- RESULT: PASS (0 hash failures).

**`verify_codex_lean.py`, read row by row** (as FREEZE-MERGE-2 read it: the row's theorem line, each def of `file_frozen` its statement uses, the forbidden-token line):
- 38 rows pass.
- Rows 33 and 34 show their defs as "ABSENT (imported)": `volumeOdds`, `pair`, `joint`, `occ` are the library's, imported, as in their proving file.

**The whole-file RESULT** of the tool is FAIL on every pairing, because each frozen file mixes rows of several documents and rows not frozen. For example, `Round2_GrainCore.lean` holds the proposed GP-3 text and the unfrozen `whole_value_leaves_modes_unbounded`, and `Replacements_Mathlib.lean` holds rows of three documents. It does not decide, as FREEZE-MERGE-2 section 3 says.

## 7. The three rows that failed the tool only on the word in a docstring

Run on the placed files (`LEAN-WRITER-2_work\verify_item7.txt`):
- **Row 53 `modes_unbounded_near_one_mode`** (`Round2_GrainCore.lean` against `GranularityTheGrain.lean`): `SAME theorem modes_unbounded_near_one_mode`, `forbidden tokens: none`. Against its proving file `GrainPremise.lean` the same run gives `forbidden tokens: ['sorry']`.
- **Row 73 `closed_cycle_lattice_loop`** (`Replacements_Mathlib.lean` against `SpaceColour.lean`): `SAME theorem closed_cycle_lattice_loop`, `forbidden tokens: none`.
- **Row 75 `c3x_f_fails_below`** (`Replacements_Mathlib.lean` against `AttrAmountOfEnergy.lean`): `SAME theorem c3x_f_fails_below`, `SAME def cq`, `SAME def kx`, `forbidden tokens: none`. Against `TestEnergyColour.lean` the same run gives `forbidden tokens: ['sorry']`.

So **the placed copies pass**, on each row's own lines, now that no docstring holds the word. The whole-file RESULT stays FAIL for the reason in section 6 (other rows' lines), not for these rows.

## 8. FROZEN.json changes

- **Backup:** `plan\FROZEN.json.before_writer2` = FROZEN.json before this change, sha256 `428211f6a78a3586f574f3ce26e1033219e39853fdfbd5cb4e98cba6fe8d8a5e` (the same as when this task first read it). After: `6e14d9e14cce90f742ea4dda8dcae9695eed486a6f78d86dd466022ce1514ce8`. The file's format is kept (indent 1, non-ASCII characters written as they are, LF, final newline).
- **For each of the 40 placed rows:**
  - `state`: `proved` or `verified` → `placed`;
  - new field `file_placed`, for example `LEAN/patterns/Patterns/Round2/ObjectCollapse.lean:80` (path and line of the `theorem` keyword);
  - new field `placed`: "2026-12-06 04:25 PST by the 2026 Laptop (LEAN-WRITER-2): placed in a new module of LEAN/patterns (Patterns/Round2/); the statement as frozen, sha256 (tools/freeze_hash.py --v1) and sha256_full recomputed equal on the placed file; lake build of the new modules only, exit 0; leanchecker exit 0; #print axioms: propext, Classical.choice, Quot.sound only".
- **Checked by `update_frozen.py`:** only those 40 rows changed; in them every other field is unchanged; `_how_to_read` is unchanged; the row count is unchanged (75).
- **States now:** placed 44 (rows 1 to 4 and the 40), verified 28, frozen 2 (rows 50, 74), proved 1 (row 51).

## 9. Not done, and why

- **Row 51:** section 3.
- **A member of each class that meets its hypotheses** (T4's line for each new general theorem): not built here.
  - These are placements of statements frozen after their derivation and check, not new theorems, and a witness per row would add 40 proofs to the library (PROOF_GATE, "the default is no new proof").
  - Row 52 is itself the non-emptiness guard of row 50's five hypotheses.
  - If the controlling session wants a witness per row, it is a task of its own.
- **Owed from FREEZE-MERGE-2 section 8, not this task's:** promoting rows 53, 73, 75 to verified (moot now that they are placed); the two Replacements files under `freeze_cores\`; `statement_full`; G7 for GP-3's number.
- **The SPECs** still name `object-granularity` as holder of rows 53 to 55 (FREEZE-MERGE-2 section 5). The modules follow the rows' `doc` field (`granularity-the-grain`).

## 10. Rules

- **No statement changed:** every placed statement is the frozen text, by hash.
- **Rule 9:** nothing was weakened. Every row is placed at its frozen strength, and the full-strength texts the audit chose (rows 46, 55, 56, 57, 60, 61, 73) are the ones placed. No hypothesis was added or dropped.
- **Rule 7:** no law and no premise was added. The premises in the docstrings are the rows' own, with their labels as frozen.
- **Rule 8:** the placement touches no premise of general relativity.
- **Rule 10:** no rule is offered.
- **PROOF_GATE:** no new statement was added to the library. The only public theorems are the 40 frozen rows; every other declaration is a private step inside them (point 7). No specific case was placed: row 73 is the general O1, and the specific ε = ½ text is not placed.
- **Never list:** nothing was written in `patterns_codex`, `gemini` or `patterns_codex2`, except the scratch folder `patterns_codex2\lean_writer_2\`, which holds the 8 scratch copies and `Axioms.lean`. No existing module of the root was edited. Nothing was pushed. No Downloads folder was opened. No sub-agent was spawned.
