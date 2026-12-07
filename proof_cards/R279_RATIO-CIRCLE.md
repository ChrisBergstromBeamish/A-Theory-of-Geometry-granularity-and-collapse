# R279 RATIO-CIRCLE: the function card

Written by PRE-PROOF-GATE-W1, Sun Dec  6 16:54:34 PST 2026 (by `date`; the 2026 Laptop), from `reviews/MIN-CHAIN-BATCH-B.json` (verdict WRITE) and the gate `specs/PRE_PROOF_GATE.md`. One card per statement: a later run updates this file in place and says what changed. The prover and the Lean writer start FROM this card: its pseudo code goes, word for word, into the theorem's docstring above the statement, and the proof follows its steps; a step that cannot be followed is reported against the card (msg_1463).

**Gate verdict: GO** (POSSIBLE). The Mathlib gap named for 19 is met by the frozen sphereMeasure.

- **Name:** ratio_unbounded_circle (18b) and highest_harmonic_coefficient (19) (proposed)
- **Root and file:** ROOT-L; 18b in minimum-scale/MinimumScale/ beside the c5 cards; 19 in Patterns/Spaces/Spin/
- **Inputs (hypotheses, labelled):**
  - 18b (i): every wave P on a circle Form and every η with min over turns |A_P(α, 0)| > η ≥ min over delays |A_P(0, τ)| (MATH)
  - 18b (ii), (iii): every odd N ≥ 3 and shares a, b, c > 0 with a > b + c at the indices −2, N, −N, on a circle with return +1 (MATH; a general counterexample class)
  - 19: every degree ℓ = p + q, the highest harmonic f = z₁^p·z̄₀^q (character k = q − p), every unit axis at angle θ to the third (MATH)
- **Output:** 18b (i): the least time step exists and no displacement passes (ratio +∞); (ii) |A_P(α, 0)| ≥ a − b − c, with equality on (0, π] only at α = π; (iii) ℓ_a/τ_a > d(N − 2)(1 − 1/(2N)). 19: ⟨f, T f⟩/⟨f, f⟩ = (cos α ± i cos θ sin α)^ℓ, the integrals taken with the frozen sphereMeasure
- **Anchor:** Mathematics; the circle Forms and K_S (A2).

## Pseudo code (numbered steps: include / call / step / GAP)

1. include MinimumScale.MS (Pairing.lean) and LeastStep.lean (Nearest, least_step, least_step_exists).
2. 18b (i) by the definitions: every turn keeps |A_P(α, 0)| > η, so no displacement passes; the time step exists on the stated hypothesis (least_step_exists).
3. 18b (ii): the triangle inequality (norm_add_le, norm_sub_norm_le) and its equality case: e^(2iNα) = 1 and the phase condition; N divides 2k (whole-number algebra, Int.emod_emod_of_dvd); N odd gives k = N on (0, π].
4. 18b (iii): the least of a continuous function on [0, π − π/(2N)] is attained (IsCompact.exists_isMinOn) and exceeds a − b − c by (ii); then the bound on the ratio.
5. 19: include FreezeGeoDefs (docs/object-geometry/derive/FreezeGeoDefs.lean, frozen: QuadraticForm, IsSpectral, ModesComplete, IsMember, the constructors) (hopf, sphereMeasure). step: T_g f = (g₁₁z₁ + g₁₂z₀)^p·conj(...)^q; expand by add_pow.
6. 19 step: the monomials z₁^a z̄₁^b z₀^c z̄₀^d are orthogonal under sphereMeasure unless a − b and c − d agree pairwise (integrate e^(i(a − b)α)·e^(i(c − d)β) over the box: integral_exp_mul_complex, Analysis/SpecialFunctions/Integrals/Basic.lean:242; Fubini, MeasureTheory.integral_prod); so the ratio is (cos α ± i cos θ sin α)^ℓ.

**Mathlib lemmas:** Found: IsCompact.exists_isMinOn, integral_exp_mul_complex, add_pow, MeasureTheory.integral_prod. The audit's gap for 19 (integrals over S³) is met by the frozen sphereMeasure (the Hopf box with density sin η cos η).

**Test case (is it possible to do; how to tell that it worked):** Possible. 18b: the checked members (N = 15, 31, 63, 127 at a = 0.56, b = 0.2, c = 0.24, unbounded_finite.py) are instances, members and not carriers; 19: CHECK-DERIVE-ISPEED S2's exact values at degrees 1 and 3 and θ = 0, 60, 90 degrees are instances.

**SPEC card:** No SPEC card; CHECK-DERIVE-ISPEED statements 18b and 19 (by hand, checked at 50 digits) are followed.

## The eight checks

| Check | Result | Reason |
|---|---|---|
| 1 Questions answered | PASS | Pure mathematics. |
| 2 General | PASS | 18b: every wave of the class, and every odd N with every a > b + c: a general counterexample class proved for the whole class; its numbered members are listed to the author as members and carry nothing. 19: every ℓ and every axis; the check's pair (1, 3) is SPECIFIC and is not part of this statement. |
| 3 On the chain | PASS | object-granularity 3.8 (iv): the ratio is not bounded on any circle; the sphere over every family (audit). |
| 4 Not already proved | PASS | No statement on file gives it: searched by name in the patterns and gemini roots (find_frag.py, find_decls.py in this run's work folder) and plan/FROZEN.json; the audit's ONE-LINE / ALREADY search re-confirmed. |
| 5 Anchor | PASS | Mathematics; A2. |
| 6 Function card | PASS | Written here. |
| 7 A good chance it works | PASS | POSSIBLE; size L to M. |
| 8 Not weaker, not one objection | PASS | Carries the check's two statements at full strength. |
