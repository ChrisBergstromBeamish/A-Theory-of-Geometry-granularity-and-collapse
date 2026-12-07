# Proof card R517 `receiver_circle_modes_general_vii`

Written Sun Dec  6 16:43:05 PST 2026 by PRE-PROOF-GATE-W2 (the gate of `specs/PRE_PROOF_GATE.md`; the card stays with the proof: its pseudo code goes word for word into the theorem's docstring, and the proof follows its steps). Key GC-CYCLE-MEAN; source B #35.

- **Name:** `receiver_circle_modes_general_vii`
- **Root and file:** patterns root; proposal: beside Patterns/Analysis/Receivers.lean (cycle_mean, :173)
- **Inputs (hypotheses, labelled):**
  - modes : Finset N, every n in modes positive (the class)
  - omega1 : R, 0 < omega1; omega_n := n * omega1 (the receiver's spectrum at constant F: omega1 = nu * sqrt F)
  - c : N -> N -> R (the reading's coefficients of the superposition; the class: every matrix)
  - delta : N -> R (phases)
- **Output (Lean-like):** (omega1/(2*pi)) * integral over [0, 2*pi/omega1] of sum_{n,m in modes} c n m * cos(omega_n s + delta n) * cos(omega_m s + delta m) = (1/2) * sum_{n in modes} c n n; instance: with c from the reading of the superposition and omega1 = nu sqrt F, the mean is sum_n lam E_n/(2F)
- **Anchor:** mathematics
- **Pseudo code:**
  1. include Mathlib Analysis.SpecialFunctions.Integrals.Basic
  2. rewrite each product: 2 cos a cos b = cos(a - b) + cos(a + b) (Real.cos_add, Real.cos_sub, ring)
  3. call intervalIntegral.integral_finsetSum (IntervalIntegral/Basic.lean:785) to take the sum outside the integral
  4. for an integer k != 0: the integral of cos(k omega1 s + phi) over [0, 2 pi/omega1] is 0 (intervalIntegral.integral_comp_mul_add, integral_cos, sin periodic over 2 pi k)
  5. n != m: both cos(a - b) and cos(a + b) have k = n - m and n + m nonzero, so the cross term's mean is 0; n = m: cos(0) = 1 gives 1/2 and cos(2a) gives 0
  6. instance: call cycle_mean (Receivers.lean:173) and tide_cycle_mean (Numerics.lean:241) as the one-mode members (modes = {n})
- **Mathlib lemmas:** found: integral_cos (Analysis/SpecialFunctions/Integrals/Basic.lean:323); intervalIntegral.integral_comp_mul_add (IntervalIntegral/Basic.lean:973); intervalIntegral.integral_finsetSum (IntervalIntegral/Basic.lean:785). Gap: none
- **Test case:** Possible: yes. Worked: one mode returns cycle_mean's lam E_n/(2F); two modes n != m return the sum of the two modal means with no cross term
- **Gate verdict:** GO (LIKELY)
- **Claim carried:** space-gravitational-coupling C3 (the tidal reading of every wave, beyond one mode)
- **Changes:** first card (no earlier card on file for this row).
