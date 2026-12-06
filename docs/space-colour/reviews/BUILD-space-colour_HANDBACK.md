# BUILD-space-colour: hand-back

**State:** DONE, Sunday 6 December 2026, 12:02 PST (by `date`; started 11:27). THEORY_COMMON read; GR_PROMPT.md read (the page uses A3 items 1, 2 and 5, a clock rate and the account of gravity); PROOF_GATE.md read. First-pass page built: `TR\docs\space-colour\space-colour.html`, with `parts\`, `tools\`, `OPEN_PROOFS.json` (20 rows), `OBJECT_PROPERTIES.json` (20 rows), renders in light and dark (`renders\`, 15 blocks each). Nothing derived, nothing proved: every result is cited from its carrier (the SPEC's Part T, DERIVE-COLOUR-C6 as checked and fixed, the two placed round-2 statements, the checked General Batch 2 drafts, the patterns root). Next: the review of the page (T8); the freeze of c1, c3, c4 and of `trip_readings`; c6 (iii)'s statement after `object-geometry` a2. No file outside `docs\space-colour\` changed; no sub-agents; no `lake`; no push.

## 1. The title, and why it is that strong

Heading: *The Colour Space (K_C)* (the index entry). Working title:

*On Its Selected Form, a Marked Circle Whose One Real Value Reverses Sign Once Round, the Signed Colour Reading Is Kept Between Collapses and Bounded by the Wave's Energy, ν_C|J_C| ≤ E_C; at Every Reading With Positive Energy the Number of the Wave's Lines Takes Every Value From the Fewest Up; No Observation on File Selects That Form, Which Is Sufficient and Not Unique, or Fixes a Constant of the Space; and on the Standing-Wave Axiom the Reading of Whichever Closed Cycle Is Colour's Turn Lies on a Lattice of Step ħ: Read as a Flow of the Form's Own Geometry, That Turn Is the Circuit, and 2J_C Is a Whole Multiple of ħ Under Every Reading of One Trip*

- It is the SPEC's F title, brought to what is on file today. Two strengthenings, each carried: "No Observation on File Selects That Form, Which Is Sufficient and Not Unique" (`select_form_colour`, placed, with DERIVE-COLOUR-C6 Step 1: on D-SPACE for every two Forms; on D-JOINT for every two Forms whose colour factor takes every phase, C0 and C+ among them, so no observation singles C0 out on either domain); and "Read as a Flow of the Form's Own Geometry, That Turn Is the Circuit, and 2J_C Is a Whole Multiple of ħ Under Every Reading of One Trip" (DERIVE-COLOUR-C6 Steps 2, 3 on READ-TURN, UNTRACED, named in the title; `trip_readings`).
- One correction of the SPEC title: "at Every Reading of That Cone the Number of the Wave's Lines Takes Every Value From the Fewest Up" is now "at Every Reading With Positive Energy …": at the tip (0, 0) only the zero wave lies (`line_count_iff`; the SPEC's own 3.6 row was corrected by SERIES-ALIGN-4, its title was not). This narrows the title to what is true; it weakens no result.
- "Whichever Closed Cycle": every closed cycle of the lattice Λ closes as αJ + βI + γE/ν ∈ ħℤ (Step 3 (vi)), so the lattice of step ħ holds whichever cycle is the turn; the SPEC's "whichever cycle reads colour" listed five, and `closed_cycle_lattice_loop` shows the closed cycles are a rank-three lattice.
- "Kept Between Collapses" rests, as in the SPEC title, on ROLLS-OCCUR (no drive between collapses, UNTRACED); the page says so (3.4).

## 2. Each claim with its carriers

| Claim | Statement (at the carrier's strength) | Carriers | Status |
|---|---|---|---|
| C1 (3.1, 3.2) | The Form C0 and its stationary equation; harmonics twisted ⟺ m ∈ ℤ + ½; λ = (n + ½)²; ω = ν\|m\| ≥ ν/2; free evolution a phase per line | `colour_variation`, `colour_euler`, `harmonic_twisted_iff`, `twisted_spectrum`, `harmonic_frequency`, `colour_lowest`, `twisted_reconstruction`, `free_evolution_isometry`, the up's `wave_twisted`, `free_equation` | PROVED, NOT PUBLIC (patterns root); the Form UNTRACED |
| C2 (3.3, 3.6) | The cone on every twisted C¹ datum; the fibre; the number of lines free from k₀ at e > 0, only the zero wave at the tip; fixed action | c1 `colour_wave_cone`, c3 `line_count_iff` (scratch, checked); `directional_sums`, `colour_cone`, `colour_directional_unique`, `colour_fibre`, `colour_fixed_action`; the up's `cone_realized`, `occupied_zero_band`, `loop_readings` | c1, c3 PROVED IN SCRATCH; the rest PROVED, NOT PUBLIC |
| C3 (3.4, 3.7) | The power laws; kept with no drive; totals kept in every collapse (A3 item 5); the reflection | `colour_energy_power`, `colour_J_power`, the up's `persistence`, `opposite_drives_power`, `collapse_keeps_of_conservation` (cited), the up's `reflection`, `wave_reflect` | PROVED, NOT PUBLIC; ROLLS-OCCUR, AS-P11 UNTRACED |
| C4 (3.8) | The four cycles' actions and closings; the lattice of closed cycles for every half-shift; on READ-TURN the circuit and 2J_C ∈ ħℤ under T1, T2, T3 | `colour_circuit_returns_neg`, `colour_double_circuit_returns`, `colour_cycle_actions`, `colour_closings`, `circuit_closing_excludes_zero`, `circuit_closing_imp_double`, `same_lattice_up_to_unit`, `leaf_reading_range`, `chart_return_iff`, `no_least_action`; c6 (ii) `closed_cycle_lattice_loop`; DERIVE-COLOUR-C6 Steps 2, 3 with `rotation_point_form`, `continuous_unit_sign_const`, `trip_readings` | c6 (ii) PLACED; steps PROVED IN SCRATCH; c6 (iii) TO COME; READ-TURN, TRIP-SIGN, TRIP-CLOSED UNTRACED |
| C5 (3.1) | The selector over every real loop; no observation on file selects the Form; sufficient, not unique | c6 (i) `select_form_colour` (placed); DERIVE-COLOUR-C6 Step 1 (inventory, checked) | PLACED; Step 1 DERIVED |
| C6 (3.10, 3.11) | The constants not fixed, each fixed by its named measurement, none removable; the rows; the invariances; the clock registration | `fits_shift`, Pilot `Unfixed`/`Fixes`/`Needed` (nine), c4 `colour_forward_rows`, `colour_wave_scale_invariance`; `object-geometry` c1 (ii) with its instance `clock_registration_finite` | Pilot PROVED, NOT PUBLIC; c4, c5's instance PROVED IN SCRATCH; physical reading on DT-5 |
| C7 (3.9, 3.13) | Triality and the lone third from the electric space on D-SPACE; not eight exchanges on C0 and on 𝔔_iso with the approved row; on the slot, eight only under X-level without the common phase | `net_count_integrality`, `electric_thirds`, `separated_electric` (cited); DERIVE-COLOUR-C6 Steps 6, 7; `eight_only_su3`, `level_eight_iff` (scratch) | cited PROVED, NOT PUBLIC; Step 7 DERIVED and checked |

Points 2.12 (gravity) and 2.13 (the decision) add no statement of their own; each item cites its carrier (3.12, 3.13). 98 declarations are cited and printed in Appendix C, copied by the build from their files.

**Where the page says less than its carrier:** none in substance. Two conditions were missing in my first draft of Section 3 and were restored before the checks (the free evolution "on any Form with a mode of positive frequency"; the bound X-level ≤ 4 "on a connected one-dimensional carrier with a measure of positive density"). Not carried, with the reason: the SPEC's PORT row 2 asks for the construction page's §9, §10 and §14 word for word. §10 (two sources) and §13 are worked examples set aside by the author (d2); §9 and §14 carry the SPEC's L8 words (record, flux, field, and a gradient of a pair energy, F_r = −∂_r U, IMPORT) and a finite exchange test (a worked example). Their results are carried at today's carriers' strength in 3.1 to 3.4 and 3.12, and 7.6 lists where that page said more or less. If the author wants those sections word for word on the page, they can go in as marked secondary text.

## 3. Owed items, each with its holder (all in `OPEN_PROOFS.json`, rows SCO01 to SCO20)

1. Freeze c1 `colour_wave_cone`, c3 `line_count_iff`, c4 `colour_forward_rows` with `colour_wave_scale_invariance` (SCO01 to SCO03): the controller's freeze round, then the Lean writer.
2. `object-geometry` c1 (ii) `modal_totals_kept` freeze (SCO04, register R221): `object-geometry`.
3. c6 (iii) `turns_of_geometry` (SCO05, R055): its statement by Claude after `object-geometry` a2; proof by the Lean writer.
4. `trip_readings` (SCO06): on no freeze list today; the checker's scratch carries 2J_C ∈ ħℤ under every reading. Freeze it with c6 (iii).
5. `ColourTurn_goal` restated on READ-TURN or widened to Λ (SCO07): the project manager.
6. c2 `holonomy_circle_bridge` (SCO08): only if n5 (SCO11, DT-3) leaves infinite sums.
7. The forward maps that would let an observation select the Form (SCO09) and the functions tying the reading to CL1 to CL5 (SCO19): `pattern-colour` (n7, the production equation), the Collapse and Granularity constructions.
8. τ_C's identification and DT-5 (SCO10); the admission G_C (SCO12, R045); the trip domain (SCO13); the D-JOINT computation w9 (SCO14); which reading the Collapse keeps and ROLLS-OCCUR (SCO15): the audit of the Collapse and the Granularity documents.
9. DERIVE-KC-GRAVITY, DT-7's colour instance (SCO16, a5): Claude.
10. The audit of the pilot closure and the three repair-round statements (SCO17, a3); the up's 58 general statements moved here with "Instance of" docstrings (SCO18, quark-up c1, a1): the Lean writer.
11. The definition of an independent exchange (SCO20): waits on CB2.
12. Physics derivations, one per Lean proof held here (a7), and the independent review of the placed round-2 file: not rows of the list (not Lean statements); holders T6 and REV-LEAN.

## 4. The checks

- `tools\check.py`: **PROBLEMS 0** (`CHECKS_check.txt`): 0 public links (none of the cited Lean is public), 115 working-copy links to 23 files, each Lean name declared there; 202 ids unique, 101 in-page links resolve, every required id present; E1 to E4 with five parts each, part 1 IMPORT; a hypotheses table in each of 3.1 to 3.14; no message number; no forbidden word in our own sentences; the two JSON files have every field. Reported, not failed: hedges 2 (one "might" in a table: "colour might be a tilt…", one in a quotation), "agrees" 9 (each "agrees with every row on file", the constants' and predictions' agreement, not agreement with a theory).
- `check_quotes.py`: the author's quotations, 24, all found in his archives; the approved summary carried in Section 1: 68 pieces, all found in the published `Summary.html`; 3 replaced sentences (L1).
- `check_words.py`: 10 hits, read each: 3 in the approved prose ("counted from the mark", "the count of three", "it counts no colour") and 7 in 7.6's list of the construction page's words named as words. None in our own sentences. `check_numbers.py`: APPROX 1 (the negated "No statement uses an approximation"), CHOICE 31, VALUE 12, read each: "one real value" and "one dimension" are the approved row's Form, "three values" and "four charges" the comparison theory and the Δ quartet named as such, "one place"/"one frame" in a picture and a negation, VALUE hits are k = 0 at the tip, d = 3 as an arithmetic result, the card c1 test values (M = 1, ν = 2) and Lean text in Appendix C. None picks a case for a result. `check_local_links.py`: 216 local links, 0 problems.
- Rendered with headless Edge, light and dark (`renders\`). Looked at: the top and claim box, Section 1 with Picture 1, Pictures 2 and 3 (dark), 4, 5, 6, and 3.8 (dark). Picture 4's labels overflowed the first time; it was redrawn and looked at again. The carried pictures 1 to 3 are drawn by the summary's script, carried with guards; Picture 3 is animated, and a still screenshot shows it part-way.
- One finding of this build: the summary's caption of Picture 1 says the loop is "at right angles" to space and to the other internal dimensions: a third place of the orthogonality claim the SPEC's L1 did not list. It is replaced like the other two and listed (L1).

## 5. The Lean audit (BUILD_COMMON_v2, addition 1)

By reading the statements (Appendix C), no build. Of 98 cited: ON CHAIN 43 (and `ColourTurn_goal` on the chain as a goal), STEP 16, DUPLICATE 6, SPECIFIC 23, CITED 9 (held by other documents). The DUPLICATES: `directional_bound_fe` (by `directional_sums` with `colour_cone`), `colour_fixed_action_floor` and `colour_two_band_realization` (by `colour_fixed_action`), `lines_free_at_reading` (one direction of `line_count_iff`), `no_least_action_lines` (by `no_least_action` with `amplitude_scaling`), `clock_change_canonical` (an instance of `object-geometry` c1 (ii)); `cone_realized` becomes one once c1 is frozen. The SPECIFIC ones are the instances 7.2 lists, each one sentence with its general form. The full table, generated by `tools\build.py`:

| Point | Lean | Where | Status | Verdict |
|---|---|---|---|---|
| 3.1 | `twisted_product_periodic` | Patterns/Analysis/Variation.lean:643 | PROVED, NOT PUBLIC | STEP (inside colour_variation) |
| 3.1 | `colour_variation` | Patterns/Analysis/Variation.lean:876 | PROVED, NOT PUBLIC | ON CHAIN (2.1) |
| 3.1 | `colour_euler` | Patterns/Analysis/Variation.lean:934 | PROVED, NOT PUBLIC | ON CHAIN (2.1) |
| 3.1 | `harm` | Patterns/Round2/SpaceColour.lean:34 | DEFINITION | STEP (definition of select_form_colour) |
| 3.1 | `readJ` | Patterns/Round2/SpaceColour.lean:37 | DEFINITION | STEP (definition of select_form_colour) |
| 3.1 | `readE` | Patterns/Round2/SpaceColour.lean:40 | DEFINITION | STEP (definition of select_form_colour) |
| 3.1 | `Wave` | Patterns/Round2/SpaceColour.lean:43 | DEFINITION | STEP (definition of select_form_colour) |
| 3.1 | `ColourTargets` | Patterns/Round2/SpaceColour.lean:46 | DEFINITION | STEP (definition of select_form_colour) |
| 3.1 | `select_form_colour` | Patterns/Round2/SpaceColour.lean:160 | PLACED, NOT PUBLIC | ON CHAIN (2.1) |
| 3.1 | `twisted_targets` | docs/space-colour/derive/scripts/fix/DeriveColourC6.lean:247 | PROVED IN SCRATCH | SPECIFIC (select_form_colour (i) at the half-shift 1/2) |
| 3.1 | `periodic_targets` | docs/space-colour/derive/scripts/fix/DeriveColourC6.lean:250 | PROVED IN SCRATCH | SPECIFIC (select_form_colour (i) at the half-shift 0) |
| 3.1 | `twisted_zero_fails` | docs/space-colour/derive/scripts/fix/DeriveColourC6.lean:254 | PROVED IN SCRATCH | SPECIFIC (select_form_colour (ii) at the half-shift 1/2; the content of circuit_closing_excludes_zero) |
| 3.1 | `twisted_ne_periodic` | docs/space-colour/derive/scripts/fix/DeriveColourC6.lean:262 | PROVED IN SCRATCH | SPECIFIC (select_form_colour (iii) at the half-shifts 0 and 1/2) |
| 3.2 | `harmonic_twisted_iff` | Patterns/Analysis/Colour.lean:82 | PROVED, NOT PUBLIC | ON CHAIN (2.2) |
| 3.2 | `twisted_to_periodic` | Patterns/Analysis/Colour.lean:65 | PROVED, NOT PUBLIC | STEP |
| 3.2 | `twisted_spectrum` | Patterns/Analysis/Spectra.lean:323 | PROVED, NOT PUBLIC | ON CHAIN (2.2) |
| 3.2 | `harmonic_frequency` | Patterns/Analysis/Colour.lean:113 | PROVED, NOT PUBLIC | ON CHAIN (2.2) |
| 3.2 | `colour_lowest` | internal-wave-speed/InternalWaveSpeed/WholeEnergy.lean:107 | PROVED, NOT PUBLIC | ON CHAIN (2.2) |
| 3.2 | `twisted_reconstruction` | Patterns/Analysis/Colour.lean:164 | PROVED, NOT PUBLIC | ON CHAIN (2.2) |
| 3.2 | `free_evolution_isometry` | Patterns/Analysis/Colour.lean:264 | PROVED, NOT PUBLIC | ON CHAIN (2.2) |
| 3.2 | `wave_twisted` | quarks/Quarks/Up/Colour.lean:633 | PROVED, NOT PUBLIC | ON CHAIN (2.2, on finite band sets) |
| 3.2 | `free_equation` | quarks/Quarks/Up/Colour.lean:642 | PROVED, NOT PUBLIC | ON CHAIN (2.2, on finite band sets) |
| 3.3 | `colour_wave_cone` | docs/general-batch-2/codex_draft/GeneralBatch2.lean:317 | PROVED IN SCRATCH | ON CHAIN (2.3) |
| 3.3 | `colour_cone` | Patterns/Finite/Algebra.lean:324 | PROVED, NOT PUBLIC | ON CHAIN (2.3) |
| 3.3 | `colour_directional_unique` | Patterns/Finite/Algebra.lean:338 | PROVED, NOT PUBLIC | ON CHAIN (2.3) |
| 3.3 | `directional_sums` | Patterns/Analysis/Colour.lean:245 | PROVED, NOT PUBLIC | ON CHAIN (2.3) |
| 3.3 | `directional_bound_fe` | quarks/Quarks/Up/Colour.lean:1092 | PROVED, NOT PUBLIC | DUPLICATE (directional_sums with colour_cone give it on every finite-energy family) |
| 3.3 | `cone_realized` | quarks/Quarks/Up/Colour.lean:341 | PROVED, NOT PUBLIC | ON CHAIN (2.3); DUPLICATE of colour_wave_cone's realization once c1 is frozen |
| 3.3 | `occupied_zero_band` | quarks/Quarks/Up/Colour.lean:1114 | PROVED, NOT PUBLIC | ON CHAIN (2.3, the occupied zero, every band) |
| 3.3 | `loop_readings` | quarks/Quarks/Up/Colour.lean:919 | PROVED, NOT PUBLIC | ON CHAIN (2.3, on finite band sets) |
| 3.3 | `colour_examples` | Patterns/Finite/Algebra.lean:409 | PROVED, NOT PUBLIC | SPECIFIC (numbers at nu = 2; colour_cone is the general form) |
| 3.4 | `colour_energy_power` | Patterns/Analysis/Variation.lean:982 | PROVED, NOT PUBLIC | ON CHAIN (2.4) |
| 3.4 | `colour_J_power` | Patterns/Analysis/Variation.lean:1050 | PROVED, NOT PUBLIC | ON CHAIN (2.4) |
| 3.4 | `persistence` | quarks/Quarks/Up/Colour.lean:296 | PROVED, NOT PUBLIC | ON CHAIN (2.4, every line, finite band sets) |
| 3.4 | `opposite_drives_power` | Patterns/Analysis/Colour.lean:692 | PROVED, NOT PUBLIC | ON CHAIN (2.4) |
| 3.4 | `collapse_keeps_of_conservation` | collapse/collapse-from-observation/CollapseFromObservation/ConservationAxiom.lean:90 | PROVED, NOT PUBLIC | CITED |
| 3.5 | `alternating_three_count` | Patterns/Finite/Algebra.lean:514 | PROVED, NOT PUBLIC | CITED (DEF C-1, comparison side) |
| 3.5 | `empty_signal` | Patterns/Analysis/Receivers.lean:459 | PROVED, NOT PUBLIC | CITED (DEF C-1) |
| 3.6 | `colour_fibre` | Patterns/Analysis/Colour.lean:338 | PROVED, NOT PUBLIC | ON CHAIN (2.6) |
| 3.6 | `direction_vector` | Patterns/Analysis/Colour.lean:285 | PROVED, NOT PUBLIC | STEP (inside colour_fibre) |
| 3.6 | `colour_fixed_action` | Patterns/Analysis/Colour.lean:422 | PROVED, NOT PUBLIC | ON CHAIN (2.6) |
| 3.6 | `colour_fixed_action_floor` | Patterns/Finite/Algebra.lean:345 | PROVED, NOT PUBLIC | DUPLICATE (colour_fixed_action, every finite-energy family) |
| 3.6 | `colour_two_band_realization` | Patterns/Finite/Algebra.lean:359 | PROVED, NOT PUBLIC | DUPLICATE (colour_fixed_action, its reverse direction) |
| 3.6 | `band_signed_action` | Patterns/Finite/Algebra.lean:446 | PROVED, NOT PUBLIC | STEP |
| 3.6 | `line_count_iff` | docs/general-batch-2/codex_draft/GeneralBatch2.lean:513 | PROVED IN SCRATCH | ON CHAIN (2.6) |
| 3.6 | `lines_free_at_reading` | docs/general-batch-2/codex_draft/GeneralBatch2.lean:458 | PROVED IN SCRATCH | DUPLICATE (one direction of line_count_iff) |
| 3.6 | `three_harmonics` | Patterns/Finite/Algebra.lean:421 | PROVED, NOT PUBLIC | SPECIFIC (line_count_iff at k = 3) |
| 3.6 | `k_harmonics` | Patterns/Finite/Algebra.lean:438 | PROVED, NOT PUBLIC | SPECIFIC (line_count_iff at one boundary reading) |
| 3.6 | `k_line_wave` | quarks/Quarks/Up/Colour.lean:1168 | PROVED, NOT PUBLIC | SPECIFIC (line_count_iff at one boundary reading) |
| 3.7 | `reflection` | quarks/Quarks/Up/Colour.lean:957 | PROVED, NOT PUBLIC | ON CHAIN (2.7) |
| 3.7 | `wave_reflect` | quarks/Quarks/Up/Colour.lean:1293 | PROVED, NOT PUBLIC | ON CHAIN (2.7) |
| 3.7 | `self_conjugate_pair` | quarks/Quarks/Up/Colour.lean:417 | PROVED, NOT PUBLIC | SPECIFIC (the band pair 0, -1; reflection is the general form) |
| 3.7 | `neutral_pair_symmetric` | quarks/Quarks/Up/Colour.lean:1319 | PROVED, NOT PUBLIC | SPECIFIC (one neutral pair; reflection and occupied_zero_band are the general forms) |
| 3.8 | `colour_circuit_returns_neg` | collapse/collapse-from-observation/CollapseFromObservation/TripsColour.lean:132 | PROVED, NOT PUBLIC | ON CHAIN (2.8) |
| 3.8 | `colour_double_circuit_returns` | collapse/collapse-from-observation/CollapseFromObservation/TripsColour.lean:138 | PROVED, NOT PUBLIC | ON CHAIN (2.8) |
| 3.8 | `colour_cycle_actions` | collapse/collapse-from-observation/CollapseFromObservation/TripsColour.lean:163 | PROVED, NOT PUBLIC | ON CHAIN (2.8) |
| 3.8 | `colour_closings` | collapse/collapse-from-observation/CollapseFromObservation/TripsColour.lean:218 | PROVED, NOT PUBLIC | ON CHAIN (2.8) |
| 3.8 | `circuit_closing_excludes_zero` | collapse/collapse-from-observation/CollapseFromObservation/TripsColour.lean:258 | PROVED, NOT PUBLIC | ON CHAIN (2.8) |
| 3.8 | `circuit_closing_imp_double` | collapse/collapse-from-observation/CollapseFromObservation/TripsColour.lean:252 | PROVED, NOT PUBLIC | ON CHAIN (2.8) |
| 3.8 | `same_lattice_up_to_unit` | collapse/collapse-from-observation/CollapseFromObservation/TripsColour.lean:245 | PROVED, NOT PUBLIC | ON CHAIN (2.8) |
| 3.8 | `lowest_band_readings` | collapse/collapse-from-observation/CollapseFromObservation/TripsColour.lean:271 | PROVED, NOT PUBLIC | SPECIFIC (the lowest band only; colour_cycle_actions is the general form) |
| 3.8 | `leaf_reading` | Patterns/Analysis/Colour.lean:606 | PROVED, NOT PUBLIC | STEP (inside leaf_reading_range) |
| 3.8 | `leaf_reading_range` | Patterns/Analysis/Colour.lean:627 | PROVED, NOT PUBLIC | ON CHAIN (2.8) |
| 3.8 | `chart_return_iff` | Patterns/Analysis/Colour.lean:640 | PROVED, NOT PUBLIC | ON CHAIN (2.8) |
| 3.8 | `no_least_action` | Patterns/Analysis/Colour.lean:654 | PROVED, NOT PUBLIC | ON CHAIN (2.8) |
| 3.8 | `amplitude_scaling` | quarks/Quarks/Up/Colour.lean:1229 | PROVED, NOT PUBLIC | STEP (inside no_least_action_lines) |
| 3.8 | `no_least_action_lines` | quarks/Quarks/Up/Colour.lean:1254 | PROVED, NOT PUBLIC | DUPLICATE (no_least_action, with amplitude_scaling) |
| 3.8 | `closed_cycle_lattice_loop` | Patterns/Round2/SpaceColour.lean:188 | PLACED, NOT PUBLIC | ON CHAIN (2.8) |
| 3.8 | `ColourTurn_goal` | collapse/collapse-from-observation/CollapseFromObservation/TripsTargets.lean:61 | GOAL | ON CHAIN as a goal (2.8); to restate on READ-TURN or widen to the lattice |
| 3.8 | `rotation_point_form` | docs/space-colour/derive/scripts/fix/DeriveColourC6.lean:89 | PROVED IN SCRATCH | STEP (of c6 (iii) turns_of_geometry) |
| 3.8 | `continuous_unit_sign_const` | docs/space-colour/derive/scripts/fix/DeriveColourC6.lean:65 | PROVED IN SCRATCH | STEP (of c6 (iii) turns_of_geometry) |
| 3.8 | `trip_readings` | docs/space-colour/reviews/check_colour_c6_scripts/CheckColourC6.lean:70 | PROVED IN SCRATCH | ON CHAIN (2.8); not frozen: owed (OPEN_PROOFS TRIP-READINGS) |
| 3.9 | `colour_line_sign` | collapse/collapse-from-observation/CollapseFromObservation/DomainWaves.lean:176 | PROVED, NOT PUBLIC | ON CHAIN (2.9) |
| 3.9 | `electric_colour_joint_only` | collapse/collapse-from-observation/CollapseFromObservation/DomainWaves.lean:190 | PROVED, NOT PUBLIC | SPECIFIC (attr-standing-waves C3 at the unit 1; queue L-b) |
| 3.9 | `net_count_integrality` | particle-patterns/ParticlePatterns/Composition.lean:82 | PROVED, NOT PUBLIC | CITED |
| 3.9 | `electric_thirds` | particle-patterns/ParticlePatterns/Confinement.lean:59 | PROVED, NOT PUBLIC | CITED |
| 3.9 | `separated_electric` | particle-patterns/ParticlePatterns/Confinement.lean:94 | PROVED, NOT PUBLIC | CITED |
| 3.10 | `fits_shift` | Pilot/P/Constants.lean:151 | PROVED, NOT PUBLIC | CITED (space-charge 3.11) |
| 3.10 | `Pilot.Unfixed.Constants.aC` | Pilot/P/Constants.lean:700 | PROVED, NOT PUBLIC | SPECIFIC (fits_shift for one constant) |
| 3.10 | `Pilot.Unfixed.Constants.νC` | Pilot/P/Constants.lean:705 | PROVED, NOT PUBLIC | SPECIFIC (fits_shift for one constant) |
| 3.10 | `Pilot.Unfixed.Constants.MC` | Pilot/P/Constants.lean:710 | PROVED, NOT PUBLIC | SPECIFIC (fits_shift for one constant) |
| 3.10 | `Pilot.Fixes.Constants.aC_by_candidates` | Pilot/P/Constants.lean:968 | PROVED, NOT PUBLIC | SPECIFIC (space-charge c5 for one constant) |
| 3.10 | `Pilot.Fixes.Constants.νC_by_candidates` | Pilot/P/Constants.lean:1000 | PROVED, NOT PUBLIC | SPECIFIC (space-charge c5 for one constant) |
| 3.10 | `Pilot.Fixes.Constants.MC_by_candidates` | Pilot/P/Constants.lean:1032 | PROVED, NOT PUBLIC | SPECIFIC (space-charge c5 for one constant) |
| 3.10 | `Pilot.Needed.Constants.cC_len` | Pilot/P/Constants.lean:1688 | PROVED, NOT PUBLIC | SPECIFIC (space-charge c5 for one observation) |
| 3.10 | `Pilot.Needed.Constants.cC_mode` | Pilot/P/Constants.lean:1692 | PROVED, NOT PUBLIC | SPECIFIC (space-charge c5 for one observation) |
| 3.10 | `Pilot.Needed.Constants.cC_energy` | Pilot/P/Constants.lean:1696 | PROVED, NOT PUBLIC | SPECIFIC (space-charge c5 for one observation) |
| 3.10 | `c_ranks` | Patterns/Finite/Ranks.lean:134 | PROVED, NOT PUBLIC | STEP (cProspective is derived by colour_forward_rows) |
| 3.10 | `rank_no_rows` | Patterns/Finite/Ranks.lean:39 | PROVED, NOT PUBLIC | CITED (lib-anchors) |
| 3.10 | `colour_forward_rows` | docs/general-batch-2/codex_draft/GeneralBatch2.lean:583 | PROVED IN SCRATCH | ON CHAIN (2.10) |
| 3.10 | `colour_wave_scale_invariance` | docs/general-batch-2/codex_draft/GeneralBatch2.lean:612 | PROVED IN SCRATCH | ON CHAIN (2.10) |
| 3.11 | `clock_change_canonical` | docs/general-batch-2/codex_draft/GeneralBatch2.lean:646 | PROVED IN SCRATCH | DUPLICATE (an instance of object-geometry c1 (ii) modal_totals_kept, held there) |
| 3.11 | `clock_registration_finite` | docs/general-batch-2/codex_draft/GeneralBatch2.lean:675 | PROVED IN SCRATCH | SPECIFIC (the K_C instance of object-geometry c1 (ii)) |
| 3.11 | `clock_registration` | quarks/Quarks/Up/Colour.lean:405 | PROVED, NOT PUBLIC | SPECIFIC (one line; register CLOCK-REG) |
| 3.12 | `complete_cancellation` | quarks/Quarks/Up/Colour.lean:1139 | PROVED, NOT PUBLIC | ON CHAIN (2.12) |
| 3.13 | `eight_only_su3` | docs/space-colour/derive/scripts/fix/DeriveColourC6.lean:104 | PROVED IN SCRATCH | STEP (arithmetic of Step 7; not written in the root, G7) |
| 3.13 | `level_eight_iff` | docs/space-colour/reviews/check_colour_c6_scripts/CheckColourC6.lean:171 | PROVED IN SCRATCH | STEP (arithmetic of the slot's route) |
| 3.13 | `re_det_kept_iff` | docs/space-colour/reviews/check_colour_c6_scripts/CheckColourC6.lean:157 | PROVED IN SCRATCH | CITED (comparison side) |

Verdicts: CITED 9, DUPLICATE 6, ON CHAIN 43, ON CHAIN as a goal 1, SPECIFIC 23, STEP 16

## 6. Premises, labelled as the coordinator asked, and whether Granularity or the Collapse could carry each

| Premise | Label | Granularity / Collapse |
|---|---|---|
| A2: K_C is colour's space | JUST IS (registry 1.2) | neither |
| CC-P01, CC-P02: the Form C0 | DERIVABLE (the selector; today sufficient, not unique) | Granularity could: its admission G_C ("the small amount of admissable possibilities") could separate C0 from C+ (the occupied zero standing alone on TRIP-SIGN separates them); the Collapse, through a colour decay rate (CL3) |
| The standing-wave axiom | JUST IS (an axiom; the author: "which we can prove with geometry") | Granularity is it |
| One unit s = ħ | OBSERVATION (the anchor, registry 3.1) | Granularity (its unit) |
| READ-TURN | DERIVABLE candidate (from a proof of the axiom from the Geometry) | Granularity (what a turn is) |
| TRIP-SIGN, TRIP-CLOSED | OBSERVATION (CB1) or DERIVABLE | Granularity |
| D-SPACE / D-JOINT; PRODUCT-RETURN | OBSERVATION or DERIVABLE | Granularity (the trip domain); the Collapse could bear on it, since it acts on each internal space on its own in a decay |
| The mark is a chart | DEFINITION (FREEZE-GEO-DEFS 2.1) | neither |
| The variation of the action as physics | IMPORT | neither on file; the readings' names would need it derived from the Geometry |
| DEF C-1 | DEFINITION | neither |
| Each CL_i's model | IMPORT | the Collapse (rates, CL1 to CL3) and Granularity (the comparison G_C, CL5) would replace the models |
| A3 items 1, 2, 5 | JUST IS candidates (the conservation laws) | the Collapse obeys conservation (registry 2.1): item 5 |
| ROLLS-OCCUR | JUST IS candidate | the Collapse (when it acts and when nothing does) |
| DT-5 (dτ_C = f dt) | DERIVABLE (A3.2) | Granularity could: E = n s* ω would make one factor f convert every energy (the route `wf-curvature` names) |
| AS-P11 (𝒫 is the physical reversal) | DERIVABLE | neither on file |
| SA-8 (share charges) | OBSERVATION (with IMPORT contents) | neither |
| The forward equations of the constants | DERIVABLE (from the Form) | neither |
| The approved row | HINT; values DERIVABLE from the selections | Granularity (which Form) |
| The C-loop premise for separated wholes | DERIVABLE | the Collapse (what separation does) |
| SHARES for colour | DERIVABLE | Granularity and the Collapse (how a whole's wave is shared) |
| The comparison theory | IMPORT, comparison only | — |

## 7. Candidate insights

1. **What "a closed turn of its Geometry" is (READ-TURN) is missing on every internal space**, not only colour: on READ-TURN K_F has no turn and the periodic circles have the translation (DERIVE-COLOUR-C6 Step 4 (ii)). Status: candidate (UNTRACED; one test on file, the electric turn, which it passes with two other readings). Would settle: SCO05, SCO07, SCO12 here; register R055 (TURN-5) for K_C, K_F, K_I, K_G, K_E.
2. **What one trip is on a turn that returns the wave reversed** (T1, T2, T3) is the same question on every twisted space. Status: candidate; observation decides (CB1). Settles SCO06 (as a freeze), SCO12.
3. **ROLLS-OCCUR is a property of the Collapse used by more than one space** (`space-charge` 3.3 and here 3.4): that no drive acts between collapses. Status: candidate (JUST IS candidate for the audit of the Collapse; the author, 6 December: "It's a property of collapse"). Settles SCO15 and the "kept between collapses" of the title.
4. **Where no observation reads an attribute through a forward map, the selector returns "sufficient, not unique"** (electric SEL-01 by observation; colour by its absence): a general statement over the class would replace one inventory per space. Status: candidate. Settles SCO09's form for the other spaces.
5. **Granularity's admission may make c2 unnecessary**: if every admitted whole has finitely many lines (the author, 16 November 2026: "The stability comes from the small amount of admissable possibilities that are passed from granularity to collapse.", HINT), DT-3 holds and c2 leaves (G7). Status: HINT. Settles SCO08, SCO11.
6. **The clock registration of every internal space is one statement**, `object-geometry` c1 (ii) (DERIVED in scratch, register R221). Settles SCO04 once frozen.

## 8. Object properties (`OBJECT_PROPERTIES.json`)

20 rows: Collapse 6 (keeps the totals, DERIVED; no drive between collapses, a JUST IS candidate; which reading it keeps, NOT YET UNDERSTOOD; zero odds for a lone third on D-SPACE, DERIVED; a colour decay rate, NOT YET UNDERSTOOD; acts at all times, JUST IS 2.3), Granularity 7, Geometry 7.

## 9. Rebuilds: the earlier pages against today's carriers (nothing published changes here)

The summary ("Colour Charge at a Glance"): carried word for word in Section 1; L1 (three places, the third found here) replaced; L2 (no whole steps: Form alone; stronger on the axiom), L3 (now a definition), L4 (the selector now written: sufficient, not unique), L5 (the admission is the cycle's lattice; J = hI cos ϑ on the common phase only), L6 (s = ħ fixed: stronger), L7 (stays), L8 (words) listed in 7.6 and marked in place. The construction page: §9 carried at the Lean's strength; §10, §13 worked examples (d2); §§11 to 13 belong to other documents; §14's separation question is answered on file (`unify-strong` A.5), more than the page said; its F_r = −∂_r U is IMPORT; its "uncalibrated" identification is now one unit s = ħ.

## 10. How the page was built, and two departures

- The tools were copied from `docs\force-gravity-overlap\tools\` (itself an adaptation of `GR\doc3\tools\`), not from doc3 directly, and adapted: no public Lean, 14 points, the approved-prose exemptions and check, the script-drawn pictures in the renders.
- Some small text replacements in `parts\*.html` were made with a short Python program run from the shell (string replacements, no backslash text). The brief asks for HTML and markdown to be written with the file tools; the parts themselves were written with them, and every replacement was checked by the rebuild and the checks.

## 11. For the author

This page builds the colour space from what is already proved. On the loop you approved, a colour wave's reading is bounded by its energy, kept while the wave is left alone, and carried by any number of lines, so "three" does not belong to a reading. The selector for colour is now written: no observation on file reads a colour value through any equation of ours, so the twisted loop is enough and is not the only choice (the periodic loop passes too). On your standing-wave axiom, if "a closed turn of its Geometry" means a motion of the loop itself, colour's only turn is going round the loop, and twice the colour reading is a whole multiple of ħ however one trip is counted. The summary you approved is carried word for word, except the three places that called the spaces orthogonal (one was in a picture caption). Nothing to answer unless you disagree.

## 12. Tokens

About 260 000 tokens in all, by my estimate: reading the briefs, rules, SPEC, DERIVE-COLOUR-C6 whole (115 KB), the summary page, parts of the check files, about 60 Lean statements and the model page's tools (roughly 330 KB read); writing about 120 KB of parts, tools and JSON; the checks, two render passes and seven looks at the renders added about 30 000. No sub-agents.
