**State: DONE, Sun 6 December 2026, 04:38 to 04:58 PST (by `date`), on the 2026 Laptop.** WITNESS-ROUND2. The task: show that the hypotheses of every placed round-2 statement can be met, so that no placed theorem is true only because nothing meets its hypotheses (PROOF_GATE: "a hypothesis set no member meets proves nothing"). Scratch folder: `LEAN\patterns_codex2\witness_round2\`. Nothing was written in `patterns`, `patterns_codex` or `gemini`. No `lake build` was run. No Downloads folder was opened. No sub-agent was spawned.

# WITNESS-ROUND2: a member for each placed round-2 row

## 0. In brief

- **40 placed rows** (FROZEN.json rows 33 to 49, 52 to 73 and 75, in the 8 modules `Patterns.Round2.*`).
- **Witnessed: 37.** For each one, a member meets every hypothesis at once. The placed theorem is then applied to that member, so its conclusion is reached on a real case.
- **No hypotheses: 3** (rows 39, 72, 73). For rows 39 and 72, whose conclusions hold implications, a witness also shows that those implications' antecedents can be met. Row 73 is an `iff` and needs nothing.
- **EMPTY (alarm): 0.** No row's hypotheses are contradictory.
- **Compiled:** each of the 8 witness files, and the combined file, with `lake -d LEAN\patterns env lean <file>`: exit 0. There is no error, no warning and no `sorry`.
- **Axioms:** `#print axioms` on all 40 declarations (39 witnesses and 1 helper) gives `[propext, Classical.choice, Quot.sound]` only.
- **Each witness applies its own placed theorem.** A Lean check (`#uses`, in the combined file) confirms that each witness's proof term names the placed constant `Round2.<Module>.<theorem>`: 39 of 39.
- **The placed files are unchanged.** Their sha256 values, recomputed after the work, equal LEAN-WRITER-2's table (8 of 8).

## 1. How each witness is made

- **Form.** Each witness is one `∃`. Its binders are the placed theorem's hypotheses, copied from the placed statement with the types fixed (for example `F := ℝ`, `ι := Bool`). Its body ends with the theorem's conclusion. The proof names the member and passes the same hypothesis proofs to the placed theorem.
  - So two things are checked by the kernel: the member meets the hypotheses as the witness writes them, and it meets them as the placed theorem takes them.
  - Where a conclusion holds implications of its own, the witness also meets their antecedents. These are rows 41, 45, 46, 48, 54, 55, and rows 39 and 72.
- **Calls.** Every call to a placed theorem uses its full name, `Round2.<Module>.<name>`, so no other declaration with the same name can be picked up by an `open`.
- **Members from the library.** Some witnesses use members that the library already holds; nothing was copied.
  - Rows 40 and 41 use `CollapseFromObservation.Decay.Witness` (`granules`, `wave`, `split`, `boundary`, `exampleEvent`, `both_candidates`, `passing`; `Decay.lean` lines 421 to 705). Its docstring calls these a mathematical model of DECAY-C's interface, not registered values.
  - Rows 56 to 61 use `MinimumScale.MS.LeastStep.ms41` with `ms41_facts` (`LeastStep.lean` lines 222 to 252), at ħ = Ω = 1. This is a two-mode packet: counting measure on `Fin 2`, equal shares, wavenumber 0, frequencies 1 and 3, `Q = 1`, `E = 2`. Its docstring says: "A mathematical packet: it says nothing about whether such a packet occurs."
- **Reused from the audit.** For row 75, CHECK-FREEZE-ROUND2's `CheckFreezeRound2.c3x_f_fails_every_below` (`patterns_codex2\check_freeze_round2\TestEnergyColour.lean` line 79) already shows that the class is non-empty. It covers every `C > 0`, every `δ < −2` and every unit vector `u`, with `X = C√(1 − a²)·u` and `a = 1 + 2/δ`. My row-75 witness is one member of that class.
  - Row 52 is itself the audit's non-emptiness guard of row 50's hypotheses; its witness only shows that row 52's own two hypotheses can be met.
  - The audit wrote no other witness for these rows.

**Files** (all in `LEAN\patterns_codex2\witness_round2\`):

| File | Imports | Witnesses | sha256 |
|---|---|---|---|
| `W_ObjectCollapse.lean` | `Patterns.Round2.ObjectCollapse` | 4 | `d3b992ac36231a44ba4329e6cd2fcab5294fef93d86778b07c95009daf550ace` |
| `W_CollapseFusion.lean` | `Patterns.Round2.CollapseFusion` | 5 | `92937f3f31c97a31cdb2ea0fb5446a7ce88f4ea896748e5d3c99cf80c66de5da` |
| `W_AttrAmountOfEnergy.lean` | `Patterns.Round2.AttrAmountOfEnergy` | 9 | `98f6767dcf5aa0a47b0a8f95d026419b293609dbe182b385e629206adfe8fe47` |
| `W_AttrHandedness.lean` | `Patterns.Round2.AttrHandedness` | 1 | `ac0fc9e01712c11635b42accaac10813c830ccd4363eae46dea7b1deda05acd6` |
| `W_GranularityTheGrain.lean` | `Patterns.Round2.GranularityTheGrain` | 5 (+ helper `natCast_disc`) | `05f9e8f59bed904f1233c425f90beb569df7fb3a6bc56cb71645ce3d43b36dd4` |
| `W_ObjectGranularity.lean` | `Patterns.Round2.ObjectGranularity`, `MinimumScale.LeastStep` | 4 | `8afece409dcab4843ac2a1824321526da61849b41c257920b10361434aa707d4` |
| `W_UnitsDistanceVelocity.lean` | `Patterns.Round2.UnitsDistanceVelocity` | 10 | `96ea8e0c453804045dd29f759121bb8e29f2d8fcb67fc57352f363037fa251d8` |
| `W_SpaceColour.lean` | `Patterns.Round2.SpaceColour` | 1 | `d8f3c2716b7e8922744237091a70338269612ed858c50918fa0cb9c2861dd1c3` |
| `WitnessRound2_All.lean` | all of the above | all 39, plus the `#uses` check | `71c1185edbca0c2588a7c6cd8f8ffbd7abe4764289fb8f218089e1da8dc1d881` |

- **The combined file** is made by `compose_all.py`, which joins the 8 files and adds the check. The same script writes `rows.json`, the map from row to witness. The combined file is the "one file that imports the placed modules".
- **Logs:** `logs\W_*.log`, `logs\WitnessRound2_All.log`, `logs\exits.txt`.

## 2. One line per row

"Witness" names a declaration in the namespace `WitnessRound2.<Module>`. Numbers in the member column are the member's own values: they carry no result (section 4).

| Row | Placed theorem (`Round2.<Module>.`) | Verdict | Witness | Member |
|---|---|---|---|---|
| 33 | ObjectCollapse.collapse_changes_overlapped_odds | witnessed | `collapse_changes_overlapped_odds_witness` | options `Bool`; p = 1, w = 1, w′ = 2; the theorem then gives equal odds |
| 34 | ObjectCollapse.joint_data_kept_by_pairing_map | witnessed | `joint_data_kept_by_pairing_map_witness` | for every m: U x = −x (keeps the pairing); every n, k, b, φ |
| 35 | ObjectCollapse.density_identity_of_ratio_on_open | witnessed | `density_identity_of_ratio_on_open_witness` | places ℝ; Lop = id (local, homogeneous); κ = 1; fm = 2, fp = 1, ρm = 4, ρp = 1 (analytic); c = 2 on V = univ, y0 = 0 |
| 36 | ObjectCollapse.ratio_on_open_forces_one | witnessed | `ratio_on_open_forces_one_witness` | places ℝ; fm = fp = 1; c = 1; V = univ, y0 = 0; both rates tend to 1 at infinity (with these hypotheses only c = 1 is possible, which is the theorem's content) |
| 37 | CollapseFusion.outcome_chance_bounds | witnessed | `outcome_chance_bounds_witness` | outcomes `Bool`; odds ½ each; A = {true} |
| 38 | CollapseFusion.outcome_chance_positive_iff | witnessed | `outcome_chance_positive_iff_witness` | as row 37; R true everywhere; the theorem then gives a positive chance of A |
| 39 | CollapseFusion.regroup_of_count | **no hypotheses** | (inner antecedents) `regroup_of_count_inner_witness` | σ ≡ True on `Fin 2 × Fin 1` (Fus) and `Fin 1 × Fin 2` (Sep) |
| 40 | CollapseFusion.one_or_several_of_fields | witnessed | `one_or_several_of_fields_witness` | `Decay.Witness.boundary`, `Witness.split` (two daughters, occupied, apart); several-daughters branch |
| 41 | CollapseFusion.collision_readings | witnessed | `collision_readings_witness` | `Witness.exampleEvent`, `granules`, the joint test, `boundary`, T = 0, incoming histories (`wave 0`, `wave 0`), z = `wave 0` (complete); `split` is a collision candidate. Also z = `wave 5` (not complete), which uses the first conjunct |
| 42 | AttrAmountOfEnergy.pair_iff | witnessed | `pair_iff_witness` | F = ℝ; C = 1; V = ½; E₀ = 1; K = cq 1; dK = −(1/(C²q(V)))⟪V, ·⟫; the right side holds, so the theorem gives the left side |
| 43 | AttrAmountOfEnergy.invariant_signed_dichotomy | witnessed | `invariant_signed_dichotomy_witness` | F = ℝ; C = 1; V = 0; entries of both signs e = (1, −1); k = 1; c = 0 |
| 44 | AttrAmountOfEnergy.identity_8f | witnessed | `identity_8f_witness` | F = ℝ; C = 1; δ = 1; X = ½ |
| 45 | AttrAmountOfEnergy.both_sides_class | witnessed | `both_sides_class_witness` | `Bool`; e = 1; δ = (1, −1), so Σeδ = 0; C = 1. Inner antecedents met at i = true, W = ½: the store is in (0, 1] and off the centre clock |
| 46 | AttrAmountOfEnergy.nonempty_any_two_nonzero | witnessed | `nonempty_any_two_nonzero_witness` | `Bool`; e = (1, −1); a = true, b = false; inner antecedent e_a·e_b < 0 met |
| 47 | AttrAmountOfEnergy.c3x_f_sharp | witnessed | `c3x_f_sharp_witness` | F = ℝ; C = 1; δ = −1 ∈ [−2, 0); X = ½; c = 0 |
| 48 | AttrAmountOfEnergy.carriage_unseen_by_the_whole_g | witnessed | `carriage_unseen_by_the_whole_g_witness` | the theorem's one hypothesis is C > 0. Its inner antecedents are met by one index (`Unit`), δ = −1 ∈ [−2, 1] \ {0}, C = 1 and X = ½ ≠ 0 |
| 49 | AttrAmountOfEnergy.bound_needed | witnessed | `bound_needed_witness` | F = ℝ; C = 1; δ = 2 (> 1); u = 1 |
| 52 | AttrHandedness.c4_hypotheses_met_every_kappa | witnessed | `c4_hypotheses_met_every_kappa_witness` | E = ℝ (finite-dimensional); κ = 1; e = 1 |
| 53 | GranularityTheGrain.modes_unbounded_near_one_mode | witnessed | `modes_unbounded_near_one_mode_witness` | ℕ; ω n = n; c = 1; T = 1; n₀ = 0; ε = 1 |
| 54 | GranularityTheGrain.finite_modes_under_band_trips | witnessed | `finite_modes_under_band_trips_witness` | one mode (`Unit`); ω = q = 1; σ = 1; the antecedent of the second conjunct is met |
| 55 | GranularityTheGrain.distinguishable_waves_finite | witnessed | `distinguishable_waves_finite_witness` | ℕ; ω n = n (SPEC-DISC by `natCast_disc`); K = 0; η = 0; (iii)'s antecedent (infinitely many positive frequencies) is met |
| 56 | GranularityTheGrain.distinguishable_finite_action | witnessed | `distinguishable_finite_action_witness` | counting measure on `Fin 2`; p, k, ω = the shares, wavenumbers and frequencies of `ms41 1 1` (the shares integrate to 1); η = 0 |
| 57 | GranularityTheGrain.packet_scaling | witnessed | `packet_scaling_witness` | P = `ms41 1 1`; λ_x = λ_t = d = 2 |
| 58 | ObjectGranularity.pure_time_band | witnessed | `pure_time_band_witness` | `ms41 1 1`; band [1, 3]; t = 1; η = ‖A(0, 1)‖ |
| 59 | ObjectGranularity.family_attains_band | witnessed | `family_attains_band_witness` | `ms41 1 1` (frequencies 1 and 3, the band's ends; E/Q = 2, their mean); η = 0 |
| 60 | ObjectGranularity.attains_only_band | witnessed | `attains_only_band_witness` | `ms41 1 1`; band [1, 3]; η = 0; t = 2 arccos 0/(3 − 1); A4 holds there, by row 59 on the same packet |
| 61 | ObjectGranularity.time_part_band | witnessed | `time_part_band_witness` | `ms41 1 1` (occupied wavenumbers 0); x = 0; band [1, 3]; t = 1; η = ‖A(0, 1)‖ |
| 62 | UnitsDistanceVelocity.action_same_in_A_units | witnessed | `action_same_in_A_units_witness` | f = E = Δτ = 1 |
| 63 | UnitsDistanceVelocity.energy_factor_from_action | witnessed | `energy_factor_from_action_witness` | f = κ = E = Δτ = 1 |
| 64 | UnitsDistanceVelocity.log_entry_ratio_hasDerivAt | witnessed | `log_entry_ratio_hasDerivAt_witness` | f = 1; μ₁ = exp with w₁ = 1; μ₂ = 1 with w₂ = 0; c = 1; s = 0 |
| 65 | UnitsDistanceVelocity.log_entry_ratio_eq | witnessed | `log_entry_ratio_eq_witness` | f = μ₁ = μ₂ = 1 |
| 66 | UnitsDistanceVelocity.make_ratio_along_path | witnessed | `make_ratio_along_path_witness` | places ℝ; f = μ₁ = μ₂ = 1; W₁ = W₂ = 0; path x(s) = s, x′ = 1; c = 1; [0, 1] |
| 67 | UnitsDistanceVelocity.one_rate_iff_work_difference_integral_zero | witnessed | `one_rate_iff_work_difference_integral_zero_witness` | f = μ₁ = μ₂ = 1; w₁ = w₂ = 0; c = 1; [0, 1] |
| 68 | UnitsDistanceVelocity.balance_for_every_ratio_anySpace | witnessed | `balance_for_every_ratio_anySpace_witness` | places ℝ; f = μ = ρ = 1; W = ρ′ = 0; c = 1; x = 0 |
| 69 | UnitsDistanceVelocity.same_holding_iff_ratio_stationary | witnessed | `same_holding_iff_ratio_stationary_witness` | places ℝ; f = μ₁ = μ₂ = 1; W₁ = W₂ = 0; c = 1; x = 0 |
| 70 | UnitsDistanceVelocity.same_holding_on_connected_iff | witnessed | `same_holding_on_connected_iff_witness` | places ℝ; as row 69; s = univ (open, preconnected) |
| 71 | UnitsDistanceVelocity.mode_ratio_same_iff | witnessed | `mode_ratio_same_iff_witness` | all twelve numbers 1 (E = n s ω = 1) |
| 72 | SpaceColour.select_form_colour | **no hypotheses** | (inner antecedents) `select_form_colour_inner_witness` | ε = ½ (2ε = 1 ∈ ℤ) gives `ColourTargets (1/2)`; s = 1 ≠ 0 gives the closing condition's `iff` |
| 73 | SpaceColour.closed_cycle_lattice_loop | **no hypotheses** | none (an `iff` over every ε, α, β, γ) | none |
| 75 | AttrAmountOfEnergy.c3x_f_fails_below | witnessed | `c3x_f_fails_below_witness` | F = ℝ; C = 1; δ = −4 (so 1 + 2/δ = ½); X = 9/10 (q(X) = √(19/100) ≤ ½). The audit's general form is `c3x_f_fails_every_below` (section 1) |

**Totals:** witnessed 37; no hypotheses 3 (39, 72, 73); EMPTY 0. Row 51 is not placed (LEAN-WRITER-2 section 3), and rows 50 and 74 are frozen, so they are not in this count.

**On the members.** Several members are the simplest a hypothesis set allows: constants, V = 0 (row 43), the forced c = 1 (row 36). Such a member settles non-emptiness, which is all a witness has to do. Where a richer member cost nothing, I used one: entries of both signs (rows 43, 45, 46), the ratio c = 2 (row 35), exp (row 64), the two-mode packet (rows 56 to 61), and a z that is not complete (row 41).

## 3. Axioms

`#print axioms` on each witness file and on the combined file (`logs\`): every one of the 40 declarations gives `[propext, Classical.choice, Quot.sound]`.
- The 40 are 37 row witnesses, the 2 inner-antecedent witnesses (rows 39 and 72) and the helper `natCast_disc`.
- The private helpers (`norm_half`, `cq_zero_one`, `ms41_Q`, `P_Q`, `P_E`, `P_hQ`, `P_ω`, `P_band`, `P_two`, `P_half`, `P_W`, and the abbreviation `P`) are counted through the witnesses that use them.

No file contains `sorry`, `admit`, an `axiom` declaration, `native_decide`, `unsafe` or `implemented_by`. The only `set_option` is `linter.unusedVariables false`, needed because the hypotheses are named but unused inside the `∃`.

## 4. Placement plan (for a later writer; nothing is placed here)

**The module each witness would join** is the module of the theorem it witnesses.

| Module to join | Witnesses | What placing them needs |
|---|---|---|
| `Patterns.Round2.ObjectCollapse` | rows 33, 34, 35, 36 | nothing more |
| `Patterns.Round2.CollapseFusion` | rows 37, 38, 39 (inner), 40, 41 | nothing more: `Decay.Witness` comes in through the module's import `CollapseFromObservation.Decay` |
| `Patterns.Round2.AttrAmountOfEnergy` | rows 42 to 49 and 75 | `norm_half` and `cq_zero_one` as private steps |
| `Patterns.Round2.AttrHandedness` | row 52 | nothing more |
| `Patterns.Round2.GranularityTheGrain` | rows 53 to 57 | `natCast_disc` and `ms41_Q` as private steps; `MinimumScale.LeastStep` is already imported |
| `Patterns.Round2.ObjectGranularity` | rows 58 to 61 | **one new import**, `MinimumScale.LeastStep`, for `ms41` (the module imports only `MinimumScale.Pairing`); `P`, `P_Q`, `P_E`, `P_hQ`, `P_ω`, `P_band`, `P_two`, `P_half` and `P_W` as private steps |
| `Patterns.Round2.UnitsDistanceVelocity` | rows 62 to 71 | nothing more |
| `Patterns.Round2.SpaceColour` | row 72 (inner) | nothing more; row 73 has none |

**Four points the project manager decides before anything is placed:**

1. **PROOF_GATE (G3, the number test; points 5 and 6; G8).**
   - Each witness fixes one member (C = 1, δ = −4, `Bool`, `ms41 1 1` and so on). As a public `theorem` in the library, each would be a SPECIFIC statement: it would need the author's yes by name and would be counted under G8.
   - A witness is a non-emptiness guard, not a claim of a document (G1: it carries no "Proves here" line). LEAN-WRITER-2 section 9 made the same point: a public witness per row would add about 40 proofs to the library.
   - **My recommendation:** place each one as an `example` block at the end of its module, or in a sibling module. It is then kernel-checked at every build and adds no statement to the library, so G8 counts nothing.
   - The exception is row 75: if a public guard is wanted there, the audit's general `c3x_f_fails_every_below` (every C > 0, every δ < −2, every unit vector) passes the number test better than my instance does.
2. **Hashes of the placed files.** Appending to the 8 placed files changes their file sha256 (LEAN-WRITER-2 section 1). It leaves the per-theorem `sha256` and `sha256_full` unchanged, and FROZEN.json's `file_placed` line numbers stay correct as long as the witnesses go after the last theorem.
   - To keep the 8 files byte-identical, use 8 sibling modules (`Patterns.Round2.<Doc>Witness`), or one module `Patterns.Round2.Witnesses` that imports the 8. `WitnessRound2_All.lean` without its `#uses` block is that module's text.
3. **Do not place** the `#uses` elaborator or `compose_all.py`: they are checks for this scratch only.
4. **Placement needs one builder.** Placement is a `lake build` of the touched modules only, by the root's one writer. LEAN-WRITER-3 is working in the root now.

## 5. Findings worth the project manager's eye

- **No EMPTY row:** no placed round-2 theorem is vacuously true.
- **Row 36:** its hypotheses can be met only at c = 1. That is the theorem's content (a ratio on an open set, with both rates tending to 1, forces c = 1), not emptiness. The member is at c = 1. Row 35, which has no limit at infinity, has a member at c = 2.
- **Row 41:** both antecedents inside its conclusion can be met. `wave 0` is complete and `wave 5` is not, because its value 5 lies outside the granules' values [−1, 2]. So neither conjunct is vacuous.
- **Row 52** is the guard of row 50, which is frozen and not placed. Its own hypotheses (κ ≥ 0, a unit e, a finite dimension) are met at κ = 1. Once row 50 is proved and placed, row 52 is its witness, as CHECK-FREEZE-ROUND2 intends.

## 6. Rules

- **Items 7 and 8 (premises, laws, general relativity):** the witnesses are mathematics only. They add no premise and no law, and they touch no premise of general relativity.
  - The library members they use (`Decay.Witness.*`, `LeastStep.ms41`) are mathematical models, labelled so in their own docstrings. Here they are EXPLANATION, not load bearing: they show that a hypothesis set is non-empty and claim nothing about what occurs.
  - **Unreviewed laws and imports that these results rest on: none.**
- **Item 9:** nothing was weakened. No placed statement was read as weaker than it is, and none was changed: the 8 placed files are byte-identical to LEAN-WRITER-2's (sha256 recomputed).
- **Item 10:** no rule is offered.
- **Item 11:** the members' numbers are exact (whole numbers, fractions, exp, arccos); nothing is rounded.
- **PROOF_GATE:** no proof was added to the library. The witnesses are scratch, and the specific-case flag is in section 4, point 1.
- **The brief's limits:**
  - Writes went only to `patterns_codex2\witness_round2\` and this file.
  - The Lean runs were `lake ... env lean` only, never `lake build`.
  - No Downloads folder was opened, and no recursive listing was run from the home folder or a drive root.
  - Python was run as `python -I -B -X utf8`.
  - No sub-agent was spawned.
