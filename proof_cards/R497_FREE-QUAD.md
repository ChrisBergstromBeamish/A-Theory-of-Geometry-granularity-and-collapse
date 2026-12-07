# R497 FREE-QUAD: the function card

Written by PRE-PROOF-GATE-W1, Sun Dec  6 16:54:34 PST 2026 (by `date`; the 2026 Laptop), from `reviews/MIN-CHAIN-BATCH-B.json` (verdict WRITE) and the gate `specs/PRE_PROOF_GATE.md`. One card per statement: a later run updates this file in place and says what changed. The prover and the Lean writer start FROM this card: its pseudo code goes, word for word, into the theorem's docstring above the statement, and the proof follows its steps; a step that cannot be followed is reported against the card (msg_1463).

**Gate verdict: GO** (LIKELY).

- **Name:** free_quadrature_evolution (proposed; space-flavour candidate 1: one statement at object-geometry for every space)
- **Root and file:** ROOT-L; object-geometry's holder file (proposed: Patterns/Geometry/ModalEvolution.lean), called by Patterns/Analysis/Flavour.lean
- **Inputs (hypotheses, labelled):**
  - ω > 0 and a scale κ > 0 (√(I/2) on K_F) (MATH)
  - q r : ℝ → ℝ differentiable with q′ = r and r′ = −ω²q (MATH: the modal equations; for K_F from Pilot.Closed.F_WAVE_modalE, Pilot/R/Rect.lean:1113, and object-geometry c4 and c1 for every space)
  - z(τ) := κ(ω q τ + i r τ) (DEFINITION, the quadrature)
- **Output:** ∀ τ, z τ = z 0 · e^(−iωτ); for every smooth fixed-end solution of K_F with modal data (q_n, r_n) at ω_n = nω₁: x.z n (τ) = evolveF ω₁ τ x n, so flavour_period_iff (Patterns/Analysis/Flavour.lean:79) applies to every solution
- **Anchor:** Mathematics; A2 (K_F, registry 1.3, and every space).

## Pseudo code (numbered steps: include / call / step / GAP)

1. include Patterns/Analysis/Flavour.lean (FlavourFEModes, evolveF, flavour_period_iff).
2. step: z′ = κ(ωr − iω²q) = −iω·z (HasDerivAt.add, HasDerivAt.const_mul; ring with I² = −1).
3. step: w(τ) := z(τ)·e^(iωτ) has w′ = 0 (HasDerivAt.mul, Complex.hasDerivAt_exp composed); call is_const_of_deriv_eq_zero (Mathlib, Analysis/Calculus/MeanValue.lean:779): w τ = w 0.
4. so z τ = z 0·e^(−iωτ).
5. call Pilot.Closed.F_WAVE_modalE (Pilot/R/Rect.lean:1113) for the modal equations of every smooth fixed-end solution; build the FlavourFEModes at each τ (summability from the constant energies, Variation.flavour_energy_const); then evolveF ω₁ τ x = x.z(τ).
6. call flavour_period_iff for every solution.

**Mathlib lemmas:** Found: is_const_of_deriv_eq_zero, Complex.hasDerivAt_exp. Gap: none.

**Test case (is it possible to do; how to tell that it worked):** Possible. One mode q = A cos ωτ, r = −Aω sin ωτ gives z = κAω·e^(−iωτ).

**SPEC card:** space-flavour SPEC c1 (iii) names it as the bridge F.PORT.expand (object-geometry's c4 and c1); written here.

## The eight checks

| Check | Result | Reason |
|---|---|---|
| 1 Questions answered | PASS | Pure mathematics. |
| 2 General | PASS | Every ω, every solution, every space (one statement at object-geometry). |
| 3 On the chain | PASS | space-flavour 2.3 and its title's 'Returns' (audit). |
| 4 Not already proved | PASS | F_WAVE_modalE gives the modal equations and energies; the evolution of the quadratures is not on file. |
| 5 Anchor | PASS | Mathematics; A2. |
| 6 Function card | PASS | Written here. |
| 7 A good chance it works | PASS | LIKELY; size S. |
| 8 Not weaker, not one objection | PASS | No objection. |
