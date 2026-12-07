# R274 MEMBER-INTERVAL: the function card

Written by PRE-PROOF-GATE-W1, Sun Dec  6 16:54:34 PST 2026 (by `date`; the 2026 Laptop), from `reviews/MIN-CHAIN-BATCH-B.json` (verdict WRITE) and the gate `specs/PRE_PROOF_GATE.md`. One card per statement: a later run updates this file in place and says what changed. The prover and the Lean writer start FROM this card: its pseudo code goes, word for word, into the theorem's docstring above the statement, and the proof follows its steps; a step that cannot be followed is reported against the card (msg_1463).

**Gate verdict: GO** (LIKELY). Order: after R271's rewrite.

- **Name:** interval_isMember (proposed)
- **Root and file:** ROOT-L; the same file as R271
- **Inputs (hypotheses, labelled):**
  - intervalForm b m coeff speed size with m, coeff, speed, size > 0; every finite-dimensional V (K_Q: V = ℝ², K_F: V = ℝ, both instances) (MATH; DEFINITION frozen)
- **Output:** (intervalForm b m coeff speed size hm hc hs hr turn).IsMember
- **Anchor:** Mathematics; K_Q, K_F (A2, registry 1.1, 1.3).

## Pseudo code (numbered steps: include / call / step / GAP)

1. include FreezeGeoDefs (docs/object-geometry/derive/FreezeGeoDefs.lean, frozen: QuadraticForm, IsSpectral, ModesComplete, IsMember, the constructors).
2. memL2: C¹ on ℝ, so bounded on [0, 1]; MemLp 2 on the finite intervalMeasure.
3. grad_add, grad_smul: as R273.
4. mode_mem: √(2/m)·sin((n+1)πy)·b_i is smooth and zero at 0 and 1.
5. normed, orthogonal: call sine_orthogonality (Patterns/Analysis/Spectra.lean:508) and flavour_modes_orthonormal (Spectra.lean:540) at L = 1, rescaled by m.
6. eigen: integration by parts on [0, 1] with ψ 0 = ψ 1 = 0 (intervalIntegral.integral_mul_deriv_eq_deriv_mul), mode″ = −((n+1)π)²·mode; call dirichlet_spectrum_interval_goal_closed (Pilot/MA/Closures.lean:27) for the spectrum.
7. ModesComplete: call R271's instance (card R271_INTERVAL-COMPLETE.md).
8. IsMember := ⟨IsSpectral, ModesComplete⟩.

**Mathlib lemmas:** Found: intervalIntegral.integral_mul_deriv_eq_deriv_mul. Gap: none.

**Test case (is it possible to do; how to tell that it worked):** Possible; the K_Q instance agrees with space-charge A.5, A.6.

**SPEC card:** No SPEC card; register: the restatement of dirichlet_spectrum_interval_goal_closed, sine_orthogonality, flavour_modes_orthonormal, space-charge A.5, A.6 in the class's encoding (a2, DERIVE-FORM), which these steps carry.

## The eight checks

| Check | Result | Reason |
|---|---|---|
| 1 Questions answered | PASS | No question waits. |
| 2 General | PASS | Every V, b, constant. |
| 3 On the chain | PASS | object-geometry 2.5, 3.5 (audit). |
| 4 Not already proved | PASS | Not on file in the class's encoding. |
| 5 Anchor | PASS | Mathematics; A2. |
| 6 Function card | PASS | Written here. |
| 7 A good chance it works | PASS | LIKELY; size S. |
| 8 Not weaker, not one objection | PASS | Carries the membership claimed. |
