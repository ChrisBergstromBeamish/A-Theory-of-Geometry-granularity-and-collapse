# R428 SPIN-TURN-ISO: the function card

Written by PRE-PROOF-GATE-W1, Sun Dec  6 16:54:34 PST 2026 (by `date`; the 2026 Laptop), from `reviews/MIN-CHAIN-BATCH-B.json` (verdict WRITE) and the gate `specs/PRE_PROOF_GATE.md`. One card per statement: a later run updates this file in place and says what changed. The prover and the Lean writer start FROM this card: its pseudo code goes, word for word, into the theorem's docstring above the statement, and the proof follows its steps; a step that cannot be followed is reported against the card (msg_1463).

**Gate verdict: GO** (LIKELY).

- **Name:** spin_turn_cos_sin and spin_turn_isometry (proposed)
- **Root and file:** ROOT-L; Patterns/Spaces/Spin/Turn.lean (proposed)
- **Inputs (hypotheses, labelled):**
  - V a complex normed space; N : V →L[ℂ] V with N ∘ N = id (MATH)
  - t a real number (MATH)
  - for the isometry: V a complex inner-product space and N symmetric, ⟪N x, y⟫ = ⟪x, N y⟫ (MATH; LinearMap.IsSymmetric, no completeness asked)
- **Output:** (1) ∀ x, cos(t/2) • x + sin(t/2) • (−I • N x) = NormedSpace.exp ℂ (t • ((−I/2) • N)) x; (2) ∀ x, ‖cos(t/2) • x + sin(t/2) • (−I • N x)‖ = ‖x‖
- **Anchor:** Mathematics; K_S (A2, registry 1.4; GEO-S-5, the spin turn).

## Pseudo code (numbered steps: include / call / step / GAP)

1. include Mathlib's NormedSpace.exp.
2. step: N^(2k) = 1 and N^(2k+1) = N (induction, pow_succ).
3. call NormedSpace.exp_eq_tsum (Mathlib, Analysis/Normed/Algebra/Exponential.lean:164): the series Σ (n!)⁻¹ (−it/2)^n N^n.
4. step: split by parity: the even terms give (Σ_k (−1)^k (t/2)^(2k)/(2k)!) • 1, the odd terms −i·(Σ_k (−1)^k (t/2)^(2k+1)/(2k+1)!) • N; call Complex.hasSum_cos and Complex.hasSum_sin (Mathlib, Analysis/SpecialFunctions/Trigonometric/Series.lean:71, 77), move each sub-series onto ℕ (Function.Injective.hasSum_iff with the terms off the image zero), add (HasSum.add, HasSum.smul_const) and close with HasSum.tsum_eq. Both scalar series converge, so no completeness of V is used.
5. (2): with U x := cos(t/2)x − i sin(t/2)Nx: ‖Ux‖² = cos²‖x‖² + sin²‖Nx‖² + sin cos(−i⟪x, Nx⟫ + i⟪Nx, x⟫) (inner_add_left, inner_smul_left, inner_smul_right); the cross term is zero because ⟪x, Nx⟫ = ⟪Nx, x⟫ (symmetric), and ‖Nx‖² = ⟪x, N N x⟫ = ‖x‖²; so ‖Ux‖ = ‖x‖ (Real.sin_sq_add_cos_sq).

**Mathlib lemmas:** Found: NormedSpace.exp_eq_tsum, Complex.hasSum_cos, Complex.hasSum_sin, Real.sin_sq_add_cos_sq, LinearMap.IsSymmetric. Gap: none. The audit's route through selfAdjoint.expUnitary (Analysis/CStarAlgebra/Exponential.lean:37) needs a complete space; the direct algebra keeps every inner-product space.

**Test case (is it possible to do; how to tell that it worked):** Possible. At t = 2π, U = −1 (cross-check with full_turn_sign, Patterns/Spaces/Spin/Laplacian.lean:652); at t = 0, U = 1.

**SPEC card:** No SPEC card.

## The eight checks

| Check | Result | Reason |
|---|---|---|
| 1 Questions answered | PASS | Pure mathematics; 'which turn reads spin' (the selector) is the use, not the statement. |
| 2 General | PASS | Every complex normed space, every involution, every t. |
| 3 On the chain | PASS | attr-standing-waves C3 on the spin space (audit). |
| 4 Not already proved | PASS | No statement on file gives it: searched by name in the patterns and gemini roots (find_frag.py, find_decls.py in this run's work folder) and plan/FROZEN.json; the audit's ONE-LINE / ALREADY search re-confirmed. |
| 5 Anchor | PASS | Mathematics; A2. |
| 6 Function card | PASS | Written here. |
| 7 A good chance it works | PASS | LIKELY; size S. |
| 8 Not weaker, not one objection | PASS | Stronger than the audit's route: no completeness asked. |
