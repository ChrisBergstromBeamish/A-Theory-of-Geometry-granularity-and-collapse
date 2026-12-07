# Proof card R516 `receiver_circle_modes_general_vi`

Written Sun Dec  6 16:43:05 PST 2026 by PRE-PROOF-GATE-W2 (the gate of `specs/PRE_PROOF_GATE.md`; the card stays with the proof: its pseudo code goes word for word into the theorem's docstring, and the proof follows its steps). Key GC-MODES-VI; source B #34.

- **Name:** `receiver_circle_modes_general_vi`
- **Root and file:** patterns root; proposal: beside Patterns/Analysis/Receivers.lean (cycle_mean, :173)
- **Inputs (hypotheses, labelled):**
  - nu : R (the class)
  - F : R -> R, Continuous F (the class: the tide is the same at every point of the circle)
  - u : R -> R -> C, ContDiff R 2 (uncurry u) (the class: every smooth solution)
  - hper : forall tau theta, u tau (theta + 2*pi) = u tau theta (the circle)
  - hwave : forall tau theta, d2/dtau2 u = nu^2 * F tau * d2/dtheta2 u (the receiver's equation; label as on space-gravitational-coupling 2.3)
- **Output (Lean-like):** forall n : Z, let z_n tau := fourierCoeffOn (0 < 2*pi) (u tau) n; forall tau, HasDerivAt z_n (z_n' tau) tau /\ HasDerivAt z_n' (-(n^2 * nu^2 * F tau) * z_n tau) tau  (that is, z_n'' + n^2 nu^2 F z_n = 0)
- **Anchor:** mathematics; the equation is carried as a hypothesis (the page's label)
- **Pseudo code:**
  1. include Mathlib Analysis.Fourier.AddCircle, Analysis.Calculus.ParametricIntervalIntegral
  2. define z_n tau := fourierCoeffOn (u tau) n, the integral (1/(2 pi)) of exp(-i n theta) u(tau, theta) over [0, 2 pi]
  3. call intervalIntegral.hasDerivAt_integral_of_dominated_loc_of_deriv_le twice (bound: the continuous d/dtau u and d2/dtau2 u on the compact [tau-1, tau+1] x [0, 2 pi]): z_n'' is the coefficient of d2/dtau2 u
  4. rewrite with hwave and the linearity of the integral: coefficient of d2/dtau2 u = nu^2 F(tau) times the coefficient of d2/dtheta2 u
  5. call fourierCoeffOn_of_hasDerivAt twice in theta (n != 0); hper makes the boundary term f(2 pi) - f(0) zero, so the coefficient of d2/dtheta2 u is (i n)^2 z_n = -n^2 z_n; at n = 0 call intervalIntegral.integral_eq_sub_of_hasDerivAt and hper: the coefficient is 0
  6. combine: z_n'' = -n^2 nu^2 F z_n
- **Mathlib lemmas:** found: fourierCoeffOn_of_hasDerivAt (Analysis/Fourier/AddCircle.lean:604); intervalIntegral.hasDerivAt_integral_of_dominated_loc_of_deriv_le (Analysis/Calculus/ParametricIntervalIntegral.lean:99); intervalIntegral.integral_eq_sub_of_hasDerivAt (MeasureTheory/Integral/IntervalIntegral/FundThmCalculus.lean:1148). Gap: none
- **Test case:** Possible: yes (separation of variables on the circle, every step a Mathlib lemma). Worked: the file elaborates with no sorry and #print axioms gives the three standard axioms; at constant F the one-mode solution A cos(n theta) cos(omega_n tau + delta) gives omega_n^2 = n^2 nu^2 F, the frequency of cycle_mean
- **Gate verdict:** GO (LIKELY)
- **Claim carried:** space-gravitational-coupling 2.3 (the coefficients under a changing tide), the input of c4
- **Changes:** first card (no earlier card on file for this row).
