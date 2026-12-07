# R488 COLOUR-OC-COMPUTE: the function card

Written by PRE-PROOF-GATE-W1, Sun Dec  6 16:54:34 PST 2026 (by `date`; the 2026 Laptop), from `reviews/MIN-CHAIN-BATCH-B.json` (verdict WRITE) and the gate `specs/PRE_PROOF_GATE.md`. One card per statement: a later run updates this file in place and says what changed. The prover and the Lean writer start FROM this card: its pseudo code goes, word for word, into the theorem's docstring above the statement, and the proof follows its steps; a step that cannot be followed is reported against the card (msg_1463).

**Completed in place Sun Dec  6 20:44 PST 2026 (by `date`) by HOLD-DERIVE-P**, from the computation the gate found owed: `docs/space-colour/derive/DERIVE-COLOUR-OC-COMPUTE.md` (checks `docs/space-colour/derive/scripts/colour_oc_compute.py`: ALL CHECKS PASS). A card only for what the computation shows: the general admission statement on D-JOINT and its two instances, each with its hypotheses carried.

**Gate verdict (W1): HOLD** (BLOCKED), waiting on "the computation DERIVE-COLOUR-C6 w9 on OC-10, OC-11". The computation is now on file; the card is ready to be gated again. **re-gate: GO (CHECK-HOLD-P)**, with C488-6 in the card (`reviews/CHECK-HOLD-P.md` 1.11 and 8; applied by FIX-HOLD-P).

- **Name:** `colour_joint_admission` (five statements: `joint_admits_iff`, `constant_admits_all_iff`, `constant_excluded` GENERAL; `parity_excludes_constant`, `unit_rest_admits_one` their instances)
- **Root and file:** ROOT-L; beside `collapse/collapse-from-observation/CollapseFromObservation/DomainReadings.lean` (where `DJoint` lives), as `CollapseFromObservation/DomainColour.lean`; or beside Patterns/Analysis/Colour.lean importing `CollapseFromObservation.DomainReadings` (CollapseFromObservation already imports Patterns elsewhere, so no cycle arises either way)
- **Inputs (hypotheses, labelled):**
  - any finite type ι of spaces with a named colour space C (the Geometry's seven are an instance); any type W of wholes; returns u : W → ι → ℂ (MATH)
  - D-JOINT as `DJoint` (DEFINITION; which domain is physical: not yet understood, EP-12) and PRODUCT-RETURN as the product ∏ a, u a (UNTRACED, N17), carried in the statement
  - a colour Form's multiplier set M ⊆ ℂ, or one value c (the class: every colour Form)
  - for `parity_excludes_constant`: a spin space S ≠ C with returns −1 and +1 on the two wholes (T1 reading of the spin's 2π turn, with M1 = OPL-0177 UNTRACED) and every other non-colour return equal on both (OTHERS-EQUAL, a hypothesis: not on file)
  - for `unit_rest_admits_one`: every non-colour product 1 (T2 or T3 for the spin, TRIP-SIGN or TRIP-CLOSED UNTRACED; OTHERS-ONE, a hypothesis: not on file)
  - the instance's observations: OC-10 (2j = 1 proton, 0 pions), OC-11 (deuteron J = 1, helium-3 J = 1/2, helium-4 J = 0; the roster's 73 rows), OC-1 (whole charges) (OBSERVED)
- **Output (Lean-like):** with restReturn C u := ∏ a ∈ univ.erase C, u a:
  1. `joint_admits_iff`: restReturn C u ≠ 0 → ((∃ m ∈ M, DJoint (∏ a, update u C m a)) ↔ (restReturn C u)⁻¹ ∈ M)
  2. `constant_admits_all_iff`: c ≠ 0 → ((∀ w, DJoint (∏ a, update (u w) C c a)) ↔ ∀ w, restReturn C (u w) = c⁻¹)
  3. `constant_excluded`: restReturn C (u w₁) ≠ restReturn C (u w₂) → ∀ c, ¬ (DJoint (∏ a, update (u w₁) C c a) ∧ DJoint (∏ a, update (u w₂) C c a))
  3a. [Fix C488-6] `one_space_differs_excluded` (GENERAL; no nonzero hypothesis needed), as compiled (`LEAN\patterns_codex2\check_hold_p\CheckR488.lean`, compiled again in `LEAN\patterns_codex2\fix_hold_p\FixR488.lean`): `theorem one_space_differs_excluded (C S : ι) (hSC : S ≠ C) (u₁ u₂ : ι → ℂ) (hS : u₁ S ≠ u₂ S) (hrest : ∀ a, a ≠ S → a ≠ C → u₁ a = u₂ a) (c : ℂ) : ¬ (DJoint (∏ a, Function.update u₁ C c a) ∧ DJoint (∏ a, Function.update u₂ C c a))`
  4. [Fix C488-6] `parity_excludes_constant`, the instance of `one_space_differs_excluded` (u₁ S = −1, u₂ S = 1; docstring "Instance of `one_space_differs_excluded`"), as compiled: `theorem parity_excludes_constant (C S : ι) (hSC : S ≠ C) (u₁ u₂ : ι → ℂ) (h1 : u₁ S = -1) (h2 : u₂ S = 1) (hrest : ∀ a, a ≠ S → a ≠ C → u₁ a = u₂ a) (c : ℂ) : ¬ (DJoint (∏ a, Function.update u₁ C c a) ∧ DJoint (∏ a, Function.update u₂ C c a))`
  5. [Fix C488-6] `unit_rest_admits_one`, the instance of `constant_admits_all_iff` at c = 1 for its first half, and of `joint_admits_iff` with M = {c} on each whole for its second half (c = 0 fails at once), with docstrings "Instance of", as compiled: `theorem unit_rest_admits_one {W : Type*} (C : ι) (u : W → ι → ℂ) (h : ∀ w, restReturn C (u w) = 1) : (∀ w, DJoint (∏ a, Function.update (u w) C 1 a)) ∧ ∀ c, c ≠ 1 → ∀ w, ¬ DJoint (∏ a, Function.update (u w) C c a)`
- **What it shows, in words:** a whole passes exactly when the inverse of its other returns' product is a value of the colour multiplier; two observed wholes with different products exclude every one-valued colour Form; on the spin's T1 reading with the other returns equal, OC-10 alone (proton against pions) and OC-11 alone (deuteron against helium-3) give different products, so every one-valued Form is excluded; on T2 or T3 with the other returns 1, the Form with multiplier 1 passes both and every other one-valued Form fails. What it does not show: an exclusion without T1 and OTHERS-EQUAL.
- **Anchor:** OC-10, OC-11, OC-1 (OBSERVED); K_C (A2, registry 1.2); D-JOINT and PRODUCT-RETURN carried as hypotheses.

## Pseudo code (numbered steps: include / call / step / GAP)

1. include CollapseFromObservation.DomainReadings (`DJoint`, `ProductReturn`).
2. define restReturn C u := ∏ a ∈ univ.erase C, u a; step `prod_split`: ∏ a, u a = u C * restReturn C u (call Finset.mul_prod_erase); step `restReturn_update`: restReturn C (update u C m) = restReturn C u (Finset.prod_congr, Function.update_of_ne).
3. (1) unfold DJoint; rewrite by prod_split, update_self, restReturn_update; (→) m = (restReturn C u)⁻¹ by eq_inv_of_mul_eq_one_left; (←) take m := (restReturn C u)⁻¹, close by inv_mul_cancel₀.
4. (2) the same rewriting under ∀ w; eq_inv_of_mul_eq_one_right; mul_inv_cancel₀.
5. (3) from both passes, restReturn at w₁ and w₂ both equal c⁻¹ (eq_inv_of_mul_eq_one_right), contradicting the hypothesis.
6. [Fix C488-6] (3a) `one_space_differs_excluded`, GENERAL (no nonzero hypothesis needed): split restReturn at S (Finset.mul_prod_erase on univ.erase C); the remaining products agree (Finset.prod_congr with the hypothesis); from c·(u₁ S·r) = 1 and c·(u₂ S·r) = 1 get (u₁ S − u₂ S)·(c·r) = 0 (linear_combination); c·r ≠ 0, since c·r = 0 gives 0 = 1; mul_eq_zero, contradiction with u₁ S ≠ u₂ S (the checker's proof, `CheckR488.lean`). (4) prove `parity_excludes_constant` as its instance (u₁ S = −1, u₂ S = 1; docstring "Instance of `one_space_differs_excluded`").
7. [Fix C488-6] (5) state `unit_rest_admits_one` as the instance of `constant_admits_all_iff` at c = 1 for its first half, and of `joint_admits_iff` with M = {c} on each whole for its second half (c = 0 fails at once), with docstrings "Instance of". (The checker's scratch proves (5) by two lines of rewriting, one_mul, mul_one; the writer may keep that proof once the docstring names the general statements.)
8. instances (docstrings "Instance of"): `electric_colour_joint_only` and `two_negative_returns` (DomainWaves.lean) are (1) with ρ = −1; OC-10's proton and pions, OC-11's deuteron and helium-3 are (4) on T1 with OTHERS-EQUAL; every observed whole is (5) on T2/T3 with OTHERS-ONE.

**Mathlib lemmas (found):** `Finset.mul_prod_erase`, `Finset.prod_congr`, `Finset.mem_erase`, `Finset.ne_of_mem_erase`, `Function.update_self`, `Function.update_of_ne`, `eq_inv_of_mul_eq_one_left`, `eq_inv_of_mul_eq_one_right`, `inv_mul_cancel₀`, `mul_inv_cancel₀`, `linear_combination`. Gap: none. All five compiled in scratch with `lake env lean` (`LEAN\patterns_codex2\hold_derive_p\ColourOcCompute.lean`; axioms `propext`, `Classical.choice`, `Quot.sound`).

**Test case (is it possible to do; how to tell that it worked):** Possible: yes (compiled in scratch). Worked when: each Form of the class is either excluded by a named observation or shown to pass both, under each hypothesis named: on T1 with OTHERS-EQUAL every one-valued Form is excluded by OC-10 (proton, pions) and by OC-11 (deuteron, helium-3), and the Forms whose multiplier takes ±1 (C0, C+, a two-valued Form) pass; on T2/T3 with OTHERS-ONE the one-valued Form c = 1 passes both and c ≠ 1 fails; `electric_colour_joint_only` comes out of (1).

**Chance: LIKELY.**

**SPEC card:** space-colour SPEC names it (C5); DERIVE-COLOUR-C6 w9, now computed in DERIVE-COLOUR-OC-COMPUTE.

## The eight checks (W1's, kept; the computation's effect noted)

| Check | Result (W1) | Reason (W1) | Now |
|---|---|---|---|
| 1 Questions answered | HOLD | The computation is owed (DERIVE-COLOUR-C6 w9). | computed; the statement carries its open premises (T1/T2/T3, OTHERS-*) as hypotheses |
| 2 General | PASS | Every colour Form of the class. | every finite set of spaces, every set of wholes, every multiplier set |
| 3 On the chain | PASS | space-colour C5; unify-strong 2.3 (audit). | unchanged |
| 4 Not already proved | PASS | No statement on file gives it: searched by name in the patterns and gemini roots (find_frag.py, find_decls.py in this run's work folder) and plan/FROZEN.json; the audit's ONE-LINE / ALREADY search re-confirmed. | re-confirmed by catalog search (DERIVE-COLOUR-OC-COMPUTE section 1) |
| 5 Anchor | PASS | OC-10, OC-11; A2. | unchanged |
| 6 Function card | HOLD | No card before the computation. | card written above |
| 7 A good chance it works | HOLD | BLOCKED until the computation. | LIKELY (compiled in scratch) |
| 8 Not weaker, not one objection | PASS | No objection. | unchanged |

**Changes:** (20:44 PST, HOLD-DERIVE-P) the name, inputs, output, pseudo code, Mathlib, test and chance written from the computation (the card had "none until the computation"); root proposed beside DomainReadings.lean; the W1 checks kept, with a column for what changed. (21:40 PST, by `date`, FIX-HOLD-P) CHECK-HOLD-P's C488-6 applied in its words: Output 3a `one_space_differs_excluded` (GENERAL) added; 4 `parity_excludes_constant` and 5 `unit_rest_admits_one` stated as its instances; each in the checker's compiled text (`check_hold_p\CheckR488.lean`, compiled again in `fix_hold_p\FixR488.lean`, standard axioms only); pseudo code steps 6 and 7 rewritten; the gate line marked "re-gate: GO (CHECK-HOLD-P)". Copy before the fix: `R488_COLOUR-OC-COMPUTE.before_fix.md`. Not changed (not named by the check; listed in the derivation's section 12): the Name line's number of statements, the Mathlib line, the test case, pseudo code step 8, the inputs' attribution of the 73 rows to OC-11.
