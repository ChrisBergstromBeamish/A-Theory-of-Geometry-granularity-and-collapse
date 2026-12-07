STATE (Sun 6 Dec 2026, 20:01 PST by `date`): DONE. THEORY_COMMON read, with its read-first list (PREMISE_RULE, PROOF_GATE, the Iron Man protocol, WORDS and the Words of COMMON_RULES, the article template). GR_PROMPT.md read. PHYSICS_RULES.md (rules 7 to 14) and PROOF_GATE.md read. All 54 statements reviewed. I compiled the four modules, the members and every correction in scratch. Next: the project manager's decisions (section 9) and the next writer's corrections (section 6).

*Saved by the project manager, 6 December 2026, from the reviewer's hand-back message, word for word: the harness did not let the reviewer write this file (it wrote `REV-LEAN-5L-2.json`).*

# REV-LEAN-5L-2: the independent review of LEAN-WRITER-5L-2's four new modules (ROOT-L part 2, 54 frozen statements)

*One independent Claude reviewer, on the 2026 Laptop, Sunday 6 December 2026, from 19:35 PST (by `date`). Template T5 of `specs\THEORY_STEP_BRIEFS.md`, which is T3 of `GR\specs\SERIES_STAGE_BRIEFS_2026-12-04.md`. Model `GR\specs\REV-14_MESSAGE.md`; form of `reviews\REV-LEAN-5G.md`. I did not write the Lean. No sub-agents, no Codex, no `lake build`. I edited no file of the root, no FROZEN.json, no card and no page, and pushed nothing. TR = `TR\`. Every script, copy, log and witness is in `LEAN\patterns_codex2\rev_5l_2\`. About 300 kB read in all. The long proofs were read only where a question needed them.*

## 0. Verdict

**All 54 statements stand exactly as frozen.**
- The frozen hash matches on all 54, both sha256_full and v1.
- Each is true as written and compiles on Lean's three standard axioms: 82 of 82 theorems, private steps included.
- Each has a compiled member that meets every hypothesis, and each is general in its class.
- Each placed proof is its source's proof, character for character: 52 of 52.
- None is weaker than its derivation or card, and no correction changes a statement.

Every correction is to a docstring except R5L2-10, the proof change of item (c), which changes two proofs and no statement.

**The finding across the whole batch** (as in REV-LEAN-5G): no docstring of the four modules names the premise of general relativity, or of established physics, that its derivation's item 8 names (rule 8). The fix is one paragraph per module header: R5L2-01, 03, 05 and 09.

**Two more findings:**
- R171's private `least_under_comparison` has no caller, neither in the module nor in its source. This fails G7 (section 9, item 2).
- The collapse-minimum-step page links nine names that are private in the placed module (section 8).

**Totals:**
- REVIEWED 0; REVIEWED AFTER CORRECTION 54; NOT REVIEWED 0.
- Weakening corrections: none.
- Every statement is GENERAL in its class (G3, G4). R210 uses three distance coordinates, the case the author allows. None is SPECIFIC.
- Proposed state: `proved` → `reviewed` once each statement's corrections are applied.

## 1. Method

1. **Hash** (`recompute.py`).
   - I found the plan's 54 rows in FROZEN.json by `sha256_full`. Each row was found once, at the hand-back's index.
   - I ran `tools\freeze_hash.py` on the placed files: 54 of 54 equal, full and v1.
   - R260, by its row's method (the nine blocks joined by one blank line): equal, and each block's own hash equal.
   - The 39 definition blocks the theorem rows name: equal.
2. **Proof against the source** (`compare_bodies.py`).
   - Each placed theorem's whole declaration, compared with the proof on file the plan names: 52 of 52 identical.
   - The five frozen rows used as private steps: identical to their source, and their hashes equal their rows.
3. **Compile** (`make_copies.py`, `check_axioms.py`).
   - Byte copies of the four modules, with `#print axioms` appended for every theorem, compiled with `lake env lean` from the root: 4 of 4 exit 0, no errors.
   - 82 of 82 theorems (52 public, 30 private) print `[propext, Classical.choice, Quot.sound]`. No `sorryAx`.
   - The only warnings are `if_pos` and `if_neg` deprecations.
   - The writer's oleans are newer than the sources.
4. **Forbidden tokens and words.**
   - None of `sorry`, `admit`, `native_decide`, `axiom`, `set_option`, `unsafe`, `implemented_by` appears.
   - `check_words.py`: 0 hits in our own sentences. The four hits are Mathlib's `Measure.count`.
   - L appears as a place nowhere: the only hits are "ROOT-L" and a docstring's `L_k` (fixed by R5L2-08).
5. **Members** (`witness_CMS.lean`, `WitnessOther.lean`), both exit 0. I wrote them without reading the writer's. The members with content:
   - P13: two modes at frequencies 1 and 3, no wave vector, action 1, energy 2. Its passing steps come from `family_attains_band`.
   - Psp: modes (0, 1) and (e, 3). The pairing is zero at (π·e, 0).
   - P02: frequencies 0 and 2. ‖pairing(x, t)‖ = |cos t|, proved.
   - The motion γ = 5/4, β = 3/5, and the rest reader k = (3/5)·e.
   - For `pairing_boost`, `least_step_motion` and `least_step_motion_on_db` I used P′ = P at β = 0. The checks' members at β = 3/5 are on file: `w3_least_step_motion_nonempty` and `c2_least_step_motion_on_db_nonempty`.
6. **R190's card** (`check_pseudo.py`): section 4.
7. **Every correction tested** (`make_corrections.py`, `apply_check_c.py`).
   - Each old text was found exactly once.
   - No statement or definition hash changed.
   - The four corrected copies compile: exit 0, standard axioms, no `sorry` (20:00 PST).

## 2. Each statement

Hashes are the recomputed sha256_full (first 16 characters), equal to the frozen ones. Each frozen text is its card's statement. CHECK-FREEZE-5 found each one EXACT, and I re-read each against the card the plan names. Every statement has REVIEWED AFTER CORRECTION.

Module names: GWW = Stage1.GeometryWhereWhenWhat; SR = Patterns.Finite.SeparateReadings; CMS = Stage1.CollapseMinimumStep; PS = MinimumScale.MS.PairingShift. P13, Psp and P02 are the member packets of section 1.

| # | Row | Statement | Hash | Corrections | Member |
|---|---|---|---|---|---|
| 52 | R260 | WITHIN-OWN (9 definitions) | 73a6cb8b2e1a4b83 | 01 | definitions; OwnHistories is met in R135's member |
| 53 | R116 | GWW.centre_smul | e5a1d67728e2fb66 | 01, 02 | Lebesgue measure; u = 1; ψ = id; c = 2 |
| 54 | R231 | GWW.oneSupport_factor | a57772c87482dfa1 | 01 | densities 1 and 2; factor 3 |
| 55 | R230 | GWW.oneSupport_equiv | f1f434e3020e643f | 01 | the shift e ↦ e + 1 |
| 56 | R134 | GWW.disjoint_factor | a8aae24130450b74 | 01 | factor 3 |
| 57 | R135 | GWW.disjoint_own_either | 4c5f5beff93cd65d | 01 | disjoint indicator densities |
| 58 | R652 | SR.separate_readings_match | 8c5d00843cff6d18 | 03, 04 | x = i = 1; the parity clause at m = 2 |
| 59 | R171 | CMS.least_under_comparison (private) | 5fe819bf207a911e | 05, 06 | S = {1}; K = 1 |
| 60 | R639 | CMS.space_floor_needs_inside | a7262aaddaa4f1b8 | 05, 06 | Psp; η = 1/2 |
| 61 | R639 | CMS.space_floor_needs_inside_class | 0e8cd1f655a747dc | 05, 06 | Psp; s = c = 1; cap = 2 |
| 62 | R211 | CMS.bounded_form_no_floor | e277c62276e8cc13 | 05, 06 | S = {(0, ω) : ω ≥ 0} |
| 63 | R211 | CMS.form_floor_iff | 0a67416f8a9f54e7 | 05, 06 | the same S |
| 64 | R211 | CMS.form_energy_bound (private) | 3b9de6d28569ff97 | 05, 06 | S = {ω ≤ 3}; P13 |
| 65 | R211 | CMS.form_cap_iff | 67c5eaa7367a72a8 | 05, 06 | the S of row 62 |
| 66 | R640 | CMS.shares_of_actions (private) | 104d0438192771ce | 05, 06 | P′ = P = P13 |
| 67 | R197 | CMS.route_hypotheses_not_nearest | 9d728accf6d84cd6 | 05 | P13; steps (0, t) and (e, t) |
| 68 | R177 | CMS.nearest_consistent | 4fbc3ba385948064 | 05 | P13 |
| 69 | R180 | CMS.not_nearest_iff | 5497e23536744919 | 05 | P13 |
| 70 | R206 | CMS.two_lengths_of_interior | 4d78780e06b070fd | 05 | P13; η = 1 |
| 71 | R207 | CMS.two_lengths_of_unbounded | b532bcfd930acf3a | 05 | P13; the passing set is unbounded |
| 72 | R205 | CMS.two_lengths_of_flat | 0ef9108c095142e4 | 05, 10 | P13; u = e |
| 73 | R203 | CMS.translate_pairing | bebb77a786305b3c | 05 | P13 |
| 74 | R143 | CMS.pass_translate (private) | 1905591e7e10ec62 | 05, 06 | P13 |
| 75 | R144 | CMS.between_of_cos | ef60de6cf4f4764f | 05 | P02; Θ = t; η = 1/4 |
| 76 | R142 | CMS.between_iff_of_cos | ae89fcc65a50d7cb | 05 | P02; Θ is onto |
| 77 | R143 | CMS.between_not_nearest | 23c71073a1995299 | 05, 08 | P02; steps (0, π/2) and (e, π/2) |
| 78 | R199 | CMS.share_one_motion_iff | 0f00b360b01f4711 | 05 | γ = 5/4; β = 3/5 |
| 79 | R193 | CMS.reader_freq_pos | 33d86e94431ed696 | 05 | the same motion |
| 80 | R164 | CMS.every_reader_nonneg_iff_inside | ad07d94c479b298c | 05 | k = 0; w = 1 |
| 81 | R198 | CMS.share_every_motion_iff | 8ee891e154194300 | 05 | k = 0; p = e |
| 82 | R162 | CMS.db_preserved | 9e23a32466f62052 | 05 | no hypothesis |
| 83 | R200 | CMS.share_quotient_form | 70db5aaf3ba671c1 | 05 | C = 1 |
| 84 | R155 | CMS.boundary_group_db | c4b1a9dff6ee9d42 | 05 | two modes, no departure |
| 85 | R209 | CMS.whole_kept_per_read_velocity | ccd35b402e06a604 | 05 | D = 0 |
| 86 | R194 | CMS.retime_pairing | 1c3aa11b89c7b803 | 05 | P13; Γ = 2 |
| 87 | R195 | CMS.retime_readInside | e19d95e1417a5116 | 05 | P13; Γ = 2 |
| 88 | R196 | CMS.retime_time_floor | 6aa82152c13aa599 | 05 | P13; Γ = 2 |
| 89 | R208 | CMS.units_change_step | b1410d86a347d52a | 05 | Γ = 2 |
| 90 | R172 | CMS.least_step_units | 38d11fdc4c47e90d | 05 | P13 with its least step |
| 91 | R149 | CMS.boost_inverse | e0b41337b1ff1404 | 05 | γ = 5/4; β = 3/5 |
| 92 | R641 | CMS.db_iff_rest_momentum_zero | d650e44e1f62eb6b | 05, 06, 07 | the rest reader of k = (3/5)e |
| 93 | R147 | CMS.boost_d_le | 4dcd3fb5440626ac | 05 | the same motion |
| 94 | R152 | CMS.boost_pure_time | 6b1be249af834d4c | 05 | the same motion |
| 95 | R150 | CMS.boost_light_along | f1f7093115475a40 | 05 | the same motion |
| 96 | R163 | CMS.doppler_factor | 195e1e7bb34772ee | 05 | the same motion |
| 97 | R151 | CMS.boost_phase | fe032c1760c2f178 | 05 | the same motion |
| 98 | R161 | CMS.d_ge_sqrt_interval | 1d02df54cac6b6aa | 05 | no hypothesis |
| 99 | R154 | CMS.boost_to_pure_time | c7170b76171e266b | 05 | x = e; u = 2 |
| 100 | R153 | CMS.boost_to_pure_space | fb6c3dc0e39c172c | 05 | x = e; u = 1/2 |
| 101 | R188 | CMS.pairing_boost | 43ef8243ac7aa105 | 05 | P′ = P at β = 0 (the check's member at β = 3/5 is on file) |
| 102 | R171 | CMS.least_step_motion | 5180c9996dabfdf4 | 05 | the same |
| 103 | R640 | CMS.least_step_motion_on_db | 405e13cf40f92bef | 05, 06 | the same; the check's c2 is on file |
| 104 | R210 | CMS.zero_interval_passing | 01799f25de796b1a | 05, 10 | P13; n = e |
| 105 | R190 | PS.pairing_shift_across_occupied | cfecfda7d348de2b | 09 | y = 0; a packet with no wave vector; the two examples |

**Points against the derivations:**
- R135 is AP-1 (a) as corrected by correction 23.
- R231, R230 and R134 are three of AP-2's four statements. The fourth, `disjoint_equiv` (FROZEN row 83), is placed by no part of the plan (note N4).
- R116 is the card "c1 widened": it takes `c ≠ 0`, which is wider than c > 0.
- R652 is card C2 exactly. Its unused `[Fintype K]` is note N2.
- R210 takes c ≥ 0, wider than the card. Its class is P∥ in three distance coordinates (note N1).
- R641 is called an "instance" in its derivation, but it is general in its own class and is proved by a call chain (R5L2-07).

## 3. The build record

The writer ran one `lake build` of the four modules: exit 0, from 19:30:42 to 19:30:58. I did not check the rest of the root for changes. No root import file imports the four modules.

## 4. R190's card (msg_1463)

- **The pseudo code is in the docstring word for word:** all six steps, in order, as one block. PASS.
- **The proof follows steps 2 to 4:** PASS. The writer's `hj hb` in step 4 is needed because `hy` is an implication.
- **"Instance of" opens every instance:** FAIL for both `example`s. Fixed by R5L2-09.
- **Hypothesis `hy`:** needed.

## 5. The four items

**(a) The five frozen rows used as private steps.** No part of the plan places any of them publicly. I searched every part's statements and calls, and root pending, by name. So none has two holders. Each stands once, private, in CMS: its hash equals its frozen row (rows 118, 123, 125, 132, 134) and it is identical to its source. Making one public where it stands keeps one holder. Making it public in another module while the private copy stays would give two holders.

My recommendation for each:
- **`boost_d_ge` (R146): stays private.** MIN-CHAIN-C marks it DUPLICATE: it follows from `boost_d_le` and `boost_inverse`. The pages should link those two public theorems instead.
- **`read_step_motion` (R192): stays private,** the same reason. But the claim box names it as the carrier of "d/k ≤ d′ ≤ k·d for every step". If that name stays on the page, make it public where it stands: one holder, no new proof.
- **`boostStep_back` (R145): stays private.** It follows from `boost_inverse`; the pages should link that.
- **`parallel_pairing_shift` (the old key of R190; SPECIFIC): never public.** Item (c) removes it, and FROZEN row 132 records that R190 replaced it.
- **`share_split_identity` (R376, ALREADY): make it public where it stands.**
  - It has three public callers: R199, R200 and R640.
  - It is SM-1 (i)'s identity, which the page names at 3.3 (iii).
  - It is general, and needs no γ²(1 − β²) = 1.
  - No part of the plan places it, so it needs a placement row of its own.

**(b) R190's namespace.** It was frozen in `MinimumScale.MS.LeastStep` (FP5_MinScale.lean, line 9) and placed in `MinimumScale.MS.PairingShift`. **Nothing that cites it breaks:**
- No Lean, plan row, page or file under GR-Dec 3 names `MinimumScale.MS.LeastStep.pairing_shift_across_occupied`.
- The frozen hash contains no namespace.
- The frozen text, elaborated in the frozen namespace with FP5's opens, has the placed theorem's type (rfl, in scratch).
- The frozen namespace holds no declaration of that name.

FROZEN row 365 already gives `PairingShift.lean:42` as where it is placed. A page that links it should use the full name `MinimumScale.MS.PairingShift.pairing_shift_across_occupied`.

**(c) R205 and R210 calling the general theorem: safe for each.** I applied the change to a scratch copy:
- The module's 46 statement hashes are unchanged, full and v1, and so are the four remaining extra rows.
- The copy compiles: exit 0, standard axioms on all 46.

The exact change, R5L2-10 (its full text is in the JSON under `corrections_c`):
1. Add `import MinimumScale.PairingShift` after `import MinimumScale.LeastStep`. There is no import cycle.
2. In R205, the step `hshift` becomes:
   `have hshift : ∀ (r : ℝ) (x : Space) (t : ℝ), P.pairing (x + r • u) t = P.pairing x t := fun r x t => MinimumScale.MS.PairingShift.pairing_shift_across_occupied P x (r • u) t (hflat.mono fun j hj hb => by rw [real_inner_smul_right, hj hb, mul_zero])`
3. In R210, the call becomes:
   `have := MinimumScale.MS.PairingShift.pairing_shift_across_occupied P 0 ((c * |t₀|) • e) t₀ (Filter.Eventually.of_forall fun j _ => by obtain ⟨κ, hκ⟩ := hk j; rw [hκ, real_inner_smul_left, hy, mul_zero])`
4. Remove the private `parallel_pairing_shift` and the private `share_eq_zero_of_b`. The latter's only use was `hshift`.
5. Add one sentence to the module header saying so.

The next writer then builds CMS.

**(d) The two band theorems and the dropped import.**
- `pure_time_band` (row 57, hash 3c13eae0…) and `family_attains_band` (row 58, hash 9310fa15…) each recompute equal, full and v1, on the root's Round2/ObjectGranularity.lean (lines 150 and 269) and on DeriveGC_fix_copy.lean (lines 126 and 240).
- The two texts are identical, under the same `variable` line.
- Elaborated in DERIVE-GC's own namespace, each has the root theorem's type (rfl).
- Dropping `MinimumScale.InsideSource` is safe: the byte copy of the placed module compiles without it.
- The writer's note that InsideSource is out of date in the root's build is the writer's own. I did not check it.

## 6. Corrections (for the next writer)

All are in the JSON with exact old and new text: 21 replacements plus the 6 of item (c), each old text found once and tested. All are COMMENT ONLY except R5L2-10.
- **01 (GeometryWhereWhenWhat header):** add rule 8 from DERIVE-APART 3.6 and section 6, items 1 and 4. One metric for every observer: no stop of it is placed here. The conversion of an energy density by the matter's own velocity stops holding on MOVING wherever two wholes move differently through an event. The burden is on that premise.
- **02 (R116's docstring):** replace "Premises: as the card lists." with its premises. A placement has no card file.
- **03 (SeparateReadings header):** add rule 8 from the baryon SPEC, items 2 to 4.
- **04 (R652's docstring):** give card C2's premises.
- **05 (CollapseMinimumStep header):** add rule 8 and fix one false sentence.
  - DERIVE-GC 13: P-CONT; GR2′ is not used.
  - DERIVE-STEP-OBS 7: GR-MERGE's P-CONT and P-INT. The boosts are an IMPORT, reduced. Agreement is never a result.
  - DERIVE-SHARE-M 7: the per-quantum clause, where its burden lies, and what would decide it.
  - "Four rows are private steps of their callers" is made true: three are, and `least_under_comparison` has no caller.
- **06 (eleven docstrings in CMS):** replace "as the card lists" with the labelled premises from DERIVE-GC 11, DERIVE-SHARE-M 2 and DERIVE-STEP-OBS 8.
- **07 (R641's docstring):** replace "an instance of SM-1" with: general in its class, proved by a call chain.
- **08 (R143 `between_not_nearest`):** rename `L_k` to `Θ k`, the Lean's name.
- **09 (PairingShift):** both `example`s open "Instance of `pairing_shift_across_occupied` (`MinimumScale/PairingShift.lean`)."; add a rule-8 sentence to the header.
- **10 (PROOF ONLY):** item (c).

Corrections that would weaken a statement: **none.**

## 7. Notes for the freeze controller (no change to a statement now)

- **N1.** With R190 placed, R210's conclusion holds on K-c's wider class (almost every occupied wave vector across some u ≠ 0), with no use of the three coordinates. `zero_interval_passing_flat` compiles in Notes5L2.lean, and R210 is its instance there. This is a stronger general counterexample.
- **N2.** R652's fourth clause holds for every type K without `[Fintype K]` (compiled).
- **N3.** `least_under_comparison` has no caller in CMS, nor in CheckStepObs_fix.lean.
- **N4.** `disjoint_equiv` (row 83) is placed by no part, but the geometry-where-when-what page cites it.
- **N5.** An imported `_root_.residual` makes `residual` ambiguous under `open Patterns.Finite.SeparateReadings`. It is harmless inside the module.

## 8. The pages' names against the Lean's (for the controller)

- **collapse-minimum-step links nine names that are private in CMS:** `boostStep_back`, `boost_d_ge`, `read_step_motion`, `parallel_pairing_shift`, `share_split_identity`, `shares_of_actions`, `form_energy_bound`, `form_top_floor`, `no_space_floor_without_inside`.
- **object-granularity** links the private `boost_d_ge`.
- **No page links `pairing_shift_across_occupied`.** Section 3.4 (iv) still names `parallel_pairing_shift`.
- **p09_s7's "STEP (12)" list is wrong in places:** it says each name is used only inside one proof, but `boost_inverse`, `boost_d_le`, `doppler_factor`, `pairing_boost`, `reader_freq_pos` and `between_of_cos` are public placed rows, and `share_split_identity` has three callers.
- **The pages' status lines predate the placement.**
- **The page links names that no placed module holds:**
  - not in this part: `boost_interval`, `carrier_doppler`, `retime_floor`, `nearest_forced_iff` and `space_part_needs_inside`, among others;
  - the baryon page: `reach_residual` and `roster_parity`.
- **geometry-where-when-what:** every name it uses from this part is public and matches.

## 9. For the project manager

1. **Item (a):** make `share_split_identity` public; keep the other three private (or make `read_step_motion` public if the claim box keeps its name); record each in FROZEN.json rows 118, 123, 125, 132 and 134.
2. **`least_under_comparison`:** either `least_step_motion`'s proof calls it (a proof change only), or its placement is withdrawn. It carries no public claim, so neither choice weakens anything.
3. **R5L2-10:** ready; it needs a writer's build of CMS.
4. **The writer's InsideSource note:** still open.

## 10. Premises, laws, rule 8

- **Premises:** I added no premise and relabelled nothing. Corrections 02, 04 and 06 write in the labels the derivations already give. This review rests on no unreviewed law and no import.
- **Rule 8:** the premise each module touches is stated by corrections 01, 03, 05 and 09, in each derivation's own words.
- **What no statement does:** none places a causal boundary where a clock rate reaches zero, none carries one number for the amount of energy between observers, and none uses an approximation.
- **Known false (PHYSICS_KNOWN_FALSE.md):** not opened. Judging by the derivations' item-8 sections, no conclusion here is of that kind.
- **Process note:** I made two edits to my own scratch files through Python reading from a quoted shell heredoc, and compiled each result afterwards. Nothing in the root or in TR was written that way.

## 11. Files

- The review JSON: `TR\reviews\REV-LEAN-5L-2.json`.
- Everything else, in `LEAN\patterns_codex2\rev_5l_2\`:
  - checks: `recompute.py`, `compare_bodies.py`, `make_copies.py` with the `copy_*.lean` and `log_*.txt` files, `check_axioms.py`, `check_pseudo.py`, `page_names.py`, `page_links.py`;
  - members and notes: `witness_CMS.lean`, `WitnessOther.lean`, `Notes5L2.lean`;
  - corrections: `correction_c.json`, `apply_check_c.py`, `make_corrections.py`, `corrections.json`, the `corrected_*.lean` files and their logs;
  - the JSON and table: `compose_json.py`, `table.md`.
