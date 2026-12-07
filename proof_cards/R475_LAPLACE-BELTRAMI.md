# R475 LAPLACE-BELTRAMI: the function card

Written by PRE-PROOF-GATE-W1, Sun Dec  6 16:54:34 PST 2026 (by `date`; the 2026 Laptop), from `reviews/MIN-CHAIN-BATCH-B.json` (verdict WRITE) and the gate `specs/PRE_PROOF_GATE.md`. One card per statement: a later run updates this file in place and says what changed. The prover and the Lean writer start FROM this card: its pseudo code goes, word for word, into the theorem's docstring above the statement, and the proof follows its steps; a step that cannot be followed is reported against the card (msg_1463).

**Gate verdict: GO** (POSSIBLE). The first step of the S³ chain (R275, R470, R473).

- **Name:** roundLaplacian_eq_hopf_operator (proposed)
- **Root and file:** ROOT-L; Patterns/Spaces/Spin/HopfCoordinates.lean (proposed), beside Bridge.lean
- **Inputs (hypotheses, labelled):**
  - F : (Fin 2 → ℂ) → ℂ of class C² near S³ (MATH)
  - p = (η, α, β) with 0 < η < π/2; f := F ∘ hopf (MATH; hopf as frozen)
  - the operator L_g f := (sin η cos η)⁻¹ ∂η(sin η cos η ∂η f) + (cos η)⁻² ∂α² f + (sin η)⁻² ∂β² f (DEFINITION: the Laplace–Beltrami operator of g = dη² + cos²η dα² + sin²η dβ² in its coordinates; the operator on manifolds is not needed)
- **Output:** (1) roundLaplacian F (hopf p) = L_g f (p); (2) for Φ, Ψ admitted (sphereAdmitted), sphereGrad Φ Ψ = −∫ ⟨L_g Φ, Ψ⟩ dμ_S
- **Anchor:** Mathematics; K_S (A2, registry 1.4).

## Pseudo code (numbered steps: include / call / step / GAP)

1. include Patterns.Spaces.Spin (roundLaplacian, Laplacian.lean:113; roundLaplacian_eq_ambient, Bridge.lean) and FreezeGeoDefs (docs/object-geometry/derive/FreezeGeoDefs.lean, frozen: QuadraticForm, IsSpectral, ModesComplete, IsMember, the constructors) (hopf, sphereDensity, sphereMeasure).
2. call roundLaplacian_eq_ambient (Bridge.lean): Δ_K F = Δ_ℝ⁴ F − D²F(z)(z, z) − 3·DF(z)z on S³; or work from roundLaplacian's definition, the trace of the Hessian along the three great-circle derivatives.
3. step: the chain rule for f = F ∘ hopf: the first and second derivatives in η, α, β through DF and D²F at hopf p (HasFDerivAt.comp; the derivatives of cos, sin, exp).
4. step: at hopf p the coordinate derivatives ∂η, ∂α, ∂β are pairwise orthogonal in ℝ⁴ with lengths 1, cos η, sin η; the trace of the Hessian along ∂η, (cos η)⁻¹∂α, (sin η)⁻¹∂β plus the first-order terms from the bending of the coordinate lines is L_g f (algebra: ring, field_simp, Real.sin_sq_add_cos_sq).
5. (2): integrate by parts in η (the density sin η cos η vanishes at η = 0 and π/2), in α and in β (periodic) on the frozen box (intervalIntegral.integral_mul_deriv_eq_deriv_mul; MeasureTheory.integral_prod).
6. then R275's eigen relation and R473's step 2 use it.

**Mathlib lemmas:** Found: the Euclidean laplacian (Mathlib, Analysis/InnerProductSpace/Laplacian.lean, used by the on-file bridge), HasFDerivAt.comp, intervalIntegral.integral_mul_deriv_eq_deriv_mul, MeasureTheory.integral_prod. The audit's gap (no Laplace–Beltrami operator in Mathlib) is met by the coordinate form: the frozen sphereForm is already written in these coordinates.

**Test case (is it possible to do; how to tell that it worked):** Possible. On f = cos η·e^(iα) (z₁ restricted: degree 1, harmonic) both sides give −3f = −l(l + 2)f at l = 1; on f = 1 both give 0.

**SPEC card:** No SPEC card; the register: 'a bridge statement like roundLaplacian_eq_negRoundLap'.

## The eight checks

| Check | Result | Reason |
|---|---|---|
| 1 Questions answered | PASS | Pure mathematics. |
| 2 General | PASS | Every C² function, every interior point of the chart; the chart covers S³ up to a set of μ_S-measure zero. |
| 3 On the chain | PASS | space-spin 3.1, 3.2; pattern-spin 3.4 (audit). |
| 4 Not already proved | PASS | roundLaplacian_eq_negRoundLap is the ambient bridge, not the coordinate one. |
| 5 Anchor | PASS | Mathematics; A2. |
| 6 Function card | PASS | Written here. |
| 7 A good chance it works | PASS | POSSIBLE: the chain-rule algebra is long; size L. |
| 8 Not weaker, not one objection | PASS | No objection. |
