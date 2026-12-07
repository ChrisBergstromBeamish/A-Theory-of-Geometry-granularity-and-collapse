# R469 SL-EULER: the function card

Written by PRE-PROOF-GATE-W1, Sun Dec  6 16:54:34 PST 2026 (by `date`; the 2026 Laptop), from `reviews/MIN-CHAIN-BATCH-B.json` (verdict WRITE) and the gate `specs/PRE_PROOF_GATE.md`. One card per statement: a later run updates this file in place and says what changed. The prover and the Lean writer start FROM this card: its pseudo code goes, word for word, into the theorem's docstring above the statement, and the proof follows its steps; a step that cannot be followed is reported against the card (msg_1463).

**Gate verdict: GO** (POSSIBLE).

- **Name:** charge_action_euler_lagrange (proposed)
- **Root and file:** ROOT-L; Patterns/Spaces/ChargeAction.lean (proposed), beside Patterns/Spaces/Charge.lean
- **Inputs (hypotheses, labelled):**
  - α, v, Ω₀, L > 0 (MATH; the constants of a K_Q Form, selected by P1 to P3, UNTRACED, carried by the Form, not used by the proof)
  - V a finite-dimensional real inner-product space (K_Q: ℝ²) (MATH)
  - u : ℝ × ℝ → V of class C² on [t₀, t₁] × [0, L] with u(t, 0) = u(t, L) = 0 (MATH)
  - variations h of class C^∞ with compact support in (t₀, t₁) × (0, L) (MATH)
- **Output:** (i) u is stationary for S(u) = (α/2)∫∫(|u̇|² − v²|u′|² − Ω₀²|u|²) under every such h ⟺ ü = v²u″ − Ω₀²u on the open rectangle; (ii) u(t, ξ) = A(t)·sin(nπξ/L)·e solves it ⟺ Ä = −(v²(nπ/L)² + Ω₀²)A, so ω̃_n² = v²(nπ/L)² + Ω₀² = restSpectrum v L Ω₀ n ^ 2
- **Anchor:** Mathematics; K_Q (A2, registry 1.1).

## Pseudo code (numbered steps: include / call / step / GAP)

1. include Patterns.Spaces.Charge (om; restSpectrum, Patterns/Spaces/Charge.lean:559).
2. step: S(u + εh) is a polynomial of degree two in ε, so d/dε at 0 is α∫∫(⟨u̇, ḣ⟩ − v²⟨u′, h′⟩ − Ω₀²⟨u, h⟩) (algebra; no limit theorem).
3. call intervalIntegral.integral_mul_deriv_eq_deriv_mul (Mathlib, IntegrationByParts.lean:141) in t and in ξ under Fubini (MeasureTheory.integral_prod); the end terms vanish (h has compact support): = α∫∫⟨−ü + v²u″ − Ω₀²u, h⟩.
4. call IsOpen.ae_eq_zero_of_integral_contDiff_smul_eq_zero (Mathlib, Analysis/Distribution/AEEqOfIntegralContDiff.lean:205) on the open rectangle: the bracket is 0 almost everywhere, and everywhere by continuity (Continuous.ae_eq_iff_eq). The converse by the same identity.
5. (ii): substitute, differentiate (sin″ = −(nπ/L)² sin), divide by sin(nπξ/L) ≠ 0 at an interior ξ.
6. rewrite restSpectrum's docstring: derived from (ii).

**Mathlib lemmas:** Found: intervalIntegral.integral_mul_deriv_eq_deriv_mul, IsOpen.ae_eq_zero_of_integral_contDiff_smul_eq_zero, MeasureTheory.integral_prod. Gap: none.

**Test case (is it possible to do; how to tell that it worked):** Possible; it elaborates, and (ii) at every n returns restSpectrum's formula.

**SPEC card:** No SPEC card (space-charge c2 carries the spectrum as a definition).

## The eight checks

| Check | Result | Reason |
|---|---|---|
| 1 Questions answered | PASS | Pure mathematics. |
| 2 General | PASS | Every Ω₀ > 0, L, α, v > 0, every V. |
| 3 On the chain | PASS | space-charge 3.1 (ii): candidate 5 as an action, not only as a spectrum (audit). |
| 4 Not already proved | PASS | restSpectrum is a definition on file. |
| 5 Anchor | PASS | Mathematics; A2. |
| 6 Function card | PASS | Written here. |
| 7 A good chance it works | PASS | POSSIBLE: two-variable Fubini and the fundamental lemma on an open rectangle, all in Mathlib; size M. |
| 8 Not weaker, not one objection | PASS | No objection. |
