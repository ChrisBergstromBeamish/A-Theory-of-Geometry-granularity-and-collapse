# R496 PROFILE-MATRIX: the function card

Written by PRE-PROOF-GATE-W1, Sun Dec  6 16:54:34 PST 2026 (by `date`; the 2026 Laptop), from `reviews/MIN-CHAIN-BATCH-B.json` (verdict WRITE) and the gate `specs/PRE_PROOF_GATE.md`. One card per statement: a later run updates this file in place and says what changed. The prover and the Lean writer start FROM this card: its pseudo code goes, word for word, into the theorem's docstring above the statement, and the proof follows its steps; a step that cannot be followed is reported against the card (msg_1463).

**Gate verdict: GO** (LIKELY).

- **Name:** profile_matrix_general (space-flavour SPEC f3)
- **Root and file:** ROOT-L; Patterns/Analysis/Flavour.lean (or Patterns/Analysis/Spectra.lean)
- **Inputs (hypotheses, labelled):**
  - L > 0; p integrable on [0, L] (MATH)
  - m, n ≥ 1; φ_n(ξ) = √2·sin(nπξ/L); ⟨f, g⟩ := (1/L)∫₀ᴸ f g (DEFINITION: K_F's pairing dξ/L)
  - for the rate: a finite mode set S; x : ℝ → (S → ℝ) twice differentiable; ε : ℝ → ℝ differentiable; I > 0; ω_j > 0; the driven modal equations ẍ_j = −ω_j² x_j − ε Σ_k C_jk x_k (MATH; the equations the up file's drive_force gives, quarks/Quarks/Up/Flavour.lean:741)
- **Output:** (1) ⟨φ_m, p φ_n⟩ = p̂_|m−n| − p̂_(m+n), p̂_k := (1/L)∫₀ᴸ p cos(kπξ/L); (2) with E_F := (I/2)Σ_j(ẋ_j² + ω_j² x_j²) and H_int := I ε xᵀCx/2: d/dτ(E_F + H_int) = I ε̇ xᵀCx/2
- **Anchor:** Mathematics; K_F (A2, registry 1.3). The drive P6 (UNTRACED) is a premise of the use; here the driven equations are a hypothesis carried.

## Pseudo code (numbered steps: include / call / step / GAP)

1. include Patterns/Analysis/Spectra.lean (flavour_multiplication_matrix:672) and the up file quarks/Quarks/Up/Flavour.lean (neighbour_overlap:633, drive_projection:687, interaction_energy_integral:713, drive_force:741, constant_source:801).
2. (1): 2 sin a sin b = cos(a − b) − cos(a + b) (Real.cos_sub_cos, or Real.cos_add and Real.cos_sub), integral linearity (intervalIntegral.integral_sub, integral_const_mul), and cos even for |m − n| (Real.cos_neg).
3. (2): C is symmetric (from (1)); HasDerivAt.sum, HasDerivAt.mul; substitute the driven equations: the ω² terms cancel, and the ε·ẋᵀCx terms cancel by symmetry, leaving I ε̇ xᵀCx/2 (ring after Finset.sum_comm).
4. instances: flavour_multiplication_matrix, neighbour_overlap, constant_source (p = cos(πξ/L) and p = 1), drive_projection, interaction_energy_integral, drive_force, each rewritten 'Instance of'.

**Mathlib lemmas:** Found: Real.cos_sub_cos, intervalIntegral.integral_sub, HasDerivAt.sum, Finset.sum_comm. Gap: none.

**Test case (is it possible to do; how to tell that it worked):** p = 1 gives δ_mn (p̂_0 = 1, p̂_(m+n) = 0: constant_source); p = cos(πξ/L) gives ½ at |m − n| = 1 (neighbour_overlap).

**SPEC card:** space-flavour SPEC f3 cited; agrees (candidate 6, values in any V, follows by components).

## The eight checks

| Check | Result | Reason |
|---|---|---|
| 1 Questions answered | PASS | Pure mathematics; the drive's premise P6 sits at the use. |
| 2 General | PASS | Every integrable profile, every m, n. |
| 3 On the chain | PASS | space-flavour 2.10; attr-mixing 2.8 (audit). |
| 4 Not already proved | PASS | Only the profiles cos(πξ/L) and 1 are on file (SPECIFIC). |
| 5 Anchor | PASS | Mathematics; A2. |
| 6 Function card | PASS | SPEC f3 cited. |
| 7 A good chance it works | PASS | LIKELY; size S. |
| 8 Not weaker, not one objection | PASS | Covers the six SPECIFIC profile statements. |
