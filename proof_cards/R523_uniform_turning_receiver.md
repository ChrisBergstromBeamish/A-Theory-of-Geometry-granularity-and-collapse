# Proof card R523 `uniform_turning_receiver`

Written Sun Dec  6 16:43:05 PST 2026 by PRE-PROOF-GATE-W2 (the gate of `specs/PRE_PROOF_GATE.md`; the card stays with the proof: its pseudo code goes word for word into the theorem's docstring, and the proof follows its steps). Key E1; source B #36.

- **Name:** `uniform_turning_receiver`
- **Root and file:** patterns root; the draft: docs/general-batch-4/codex_draft/GeneralBatch4.lean:1426 (finite form, proved in scratch, checked)
- **Inputs (hypotheses, labelled):**
  - iota : Type, Countable iota (modes); mu_m, omega_Qm > 0
  - I : Set R, IsOpen I, IsPreconnected I (the interval)
  - a solution of Hamilton's equations on I for H = sum' H_m + H_E + J_Q Omega(z, lam(t)) (hypothesis; labels as on the page)
  - hsum : Summable (fun m => J_m t0), Summable (fun m => H_m t0); the receiver harmonics' family summable (to be fixed in the freeze)
  - Omega : R x R -> R, C^1; lam : R -> R, C^1
- **Output (Lean-like):** (i) each J_m, J_Q, H_m constant on I, each mode the free solution turned by Phi(t) = integral of Omega; (ii) F_z = -J_Q d_z Omega and dH_E/dt = F_z dz/dt; (iii) the work over [a, b] in I equals the change of the total; (iv) J_Q = 0 gives U = 0, F_z = 0 and no response to any setting
- **Anchor:** mathematics; the equations of motion are carried as hypotheses
- **Pseudo code:**
  1. include docs/general-batch-4/codex_draft/GeneralBatch4.lean (uniform_turning_receiver :1426, finite form, CHECK-DRAFT-GENERAL-BATCH-4 D11 applied)
  2. per mode: call canonical_mode_rate (quarks/Quarks/Up/ChargeCoupling.lean:66): dJ_m/dt = 0 and dH_m/dt = 0 on I
  3. call IsOpen.is_const_of_deriv_eq_zero (Analysis/Calculus/MeanValue.lean:795) on I: J_m(t) = J_m(t0), H_m(t) = H_m(t0)
  4. J_Q(t) = sum' J_m(t) = sum' J_m(t0) (tsum_congr; hsum): J_Q constant; likewise sum' H_m
  5. (ii) call receiver_power's computation (Patterns/Analysis/Receivers.lean:305) with Omega in place of EQP4's
  6. (iii) call intervalIntegral.integral_eq_sub_of_hasDerivAt on [a, b] inside I
  7. (iv) simp at J_Q = 0; HasDerivAt.comp for every differentiable lam(eps)
  8. instances: iota finite and I = univ returns the scratch's uniform_turning_receiver; (iv) at Omega_E returns neutral_setting_response_zero
- **Mathlib lemmas:** found: IsOpen.is_const_of_deriv_eq_zero (MeanValue.lean:795); intervalIntegral.integral_eq_sub_of_hasDerivAt (FundThmCalculus.lean:1148); hasDerivAt_tsum (Analysis/Calculus/SmoothSeries.lean:133) if a derivative of a sum is needed. Gap: none
- **Test case:** Possible: yes. Worked: Omega = Omega_E returns receiver_power, neutral_controller_zero, ec_force_derivative (SPEC e1's test); Omega = (1/2) g kappa_Q q_s lam C sin(2 eta z) gives F_z(pi/(3 eta))/F_z(0) = -1/2
- **Gate verdict:** GO (POSSIBLE). Pipeline: T1 checks the draft against the frozen text, then T2 and the freeze (register's MISSING column).
- **Claim carried:** space-charge-coupling claim items 2 to 5 (3.5 to 3.9), 3.14 (i), (iii), 3.15 (a); pattern-charge-coupling claim items 4, 6, 7, 9
- **Changes:** first card (no earlier card on file for this row).
