# Proof card R524 `registered_sector`

Written Sun Dec  6 16:43:05 PST 2026 by PRE-PROOF-GATE-W2 (the gate of `specs/PRE_PROOF_GATE.md`; the card stays with the proof: its pseudo code goes word for word into the theorem's docstring, and the proof follows its steps). Key REGISTERED-SECTOR; source B #37. **Updated in place Sun Dec  6 20:41 PST 2026 (by `date`) by HOLD-DERIVE-P**, from the derivation the gate found owed for clause (iv): `docs/space-charge-coupling/derive/DERIVE-REGISTERED-SECTOR.md` (checks `docs/space-charge-coupling/derive/scripts/registered_sector.py`: ALL CHECKS PASS).

- **Name:** `registered_sector`
- **Root and file:** patterns root; proposal: beside Patterns/Analysis/Spectra.lean (profiles_orthogonal :613); clause (iv)'s general part `loop_J_power` beside `colour_J_power` in Patterns/Analysis/Variation.lean
- **Inputs (hypotheses, labelled):**
  - K_E's Form (EQP2, UNTRACED); h_r at any n >= 1 and mark a (the class); for (iv): N registered profiles h_i = sqrt2 cos n_i(theta - a_i) of any degrees and M further marks b_j (EQP3, UNTRACED)
  - F : R -> R continuous (the forcing F(t) h_r); for (iv): any continuous forcing density f, and an interaction U(z_1..z_N; a, b) of class C^1 with f = -sum_i (dU/dz_i) h_i
  - w a solution of kappa_E (w_tt - nu^2 w_thth) = f (canonical evolution, IMPORT), periodic, in the library's class `Field` (continuous second partials); finite-energy data through the modal form
  - the marks held (a_i, b_j constant in time): the hypothesis of (iv)
  - the efforts tau_m := -dU/dm at fixed full wave (DEFINITION, I-ec EQ-G8; their reading as what holds the marks: EQP5, UNTRACED)
- **Output (Lean-like):** (i) w = h_r z + w_perp with kappa_E (z'' + omega_n^2 z) = F and w_perp free; (ii) H_E[w] = H_E[h_r z] + H_E[w_perp]; (iii) z, C, U, F_z do not depend on w_perp; (iv) as T1 states it:
  - (iv-1) `loop_J_power` (both returns sigma = +1, -1): HasDerivAt (colourJ M w) (-(1/(2 pi)) ∫ f w_theta) tau; K_E's instance at sigma = +1, M = kappa_E; `colour_J_power` is the sigma = -1 instance
  - (iv-2) `registered_effort_identity`: <h_a, w_theta> = <d_a h_a, w> (= n z_2, z_2 the amount on sqrt2 sin n(theta - a)); <sum_i F_i h_i, w_theta> = sum_i F_i z_{i,a}
  - (iv-3) `efforts_balance_general`: Jdot + sum_i tau_{a_i} + sum_j tau_{b_j} = -(sum_i d_{a_i}U + sum_j d_{b_j}U) (explicit derivatives) = -(d/dc) U under a common turn of the wave and every mark
  - (iv-4) `eqp4_efforts_balance`: for U = G cos n(a - b) sin(eta z): Jdot + tau_a + tau_b = 0; `eqp4_tau_a_is_derivative`: tau_a is -dU/da at fixed full wave
  - (iv-5) `one_profile_reading_zero`: ∫_0^{2 pi} h h' = 0 for every C^1 profile with h(2 pi) = h(0); so J_{E,theta} = 0 and z_a = 0 on w = h_r z
  - (iv-6) the modal form: `forced_pair_turn_rate` (kappa n (x y' - y x') changes at -F n(-x sin na + y cos na)), `free_pair_turn_rate`; the cone nu |J_k| <= E_k
- **Anchor:** mathematics on EQP2 to EQP4 (UNTRACED) with canonical evolution (IMPORT), each carried as a hypothesis; the forcing, the interaction and the held marks are hypotheses
- **Pseudo code:**
  1. include Patterns/Analysis/Spectra.lean, Patterns/Analysis/Variation.lean
  2. define z as the overlap of w with h_r and w_perp := w - h_r z
  3. call profile_overlap (Spectra.lean:556) and profiles_orthogonal (Spectra.lean:613): w_perp has zero overlap with h_r at every t
  4. call euler_periodic (Variation.lean:598): z obeys kappa_E (z'' + omega_n^2 z) = F; w_perp obeys the free equation
  5. (ii) expand H_E[h_r z + w_perp]: the cross term is the overlap, zero by the step above
  6. (iii) z depends on w only through the overlap: C, U and F_z are functions of z
  7. (iv-1) call colour_J_power's proof (Variation.lean:1050) with dx_periodic, dt_periodic (Variation.lean:625, 683) in place of dx_twisted, dt_twisted: hasDerivAt_integral_of_continuous (:138) for the derivative under the integral; substitute M w_tt = M nu^2 w_thth + f; integral_mul_self_deriv (:698) twice, each boundary term zero by periodicity
  8. (iv-2) intervalIntegral.integral_mul_deriv_eq_deriv_mul on [0, 2 pi] with the periodic boundary term; d_a h_a = -d_theta h_a; intervalIntegral.integral_finset_sum for the sum of profiles
  9. (iv-3) Finset.sum algebra: Jdot = sum_i dU/dz_i z_{i,a} (from 7 and 8), tau's as defined; ring
  10. (iv-4) instance of 9: the explicit mark dependence is through a - b, so d_a U + d_b U = 0; the derivative at fixed full wave by HasDerivAt.mul, .sin, .cos, .congr_deriv (compiled in scratch)
  11. (iv-5) intervalIntegral.integral_eq_sub_of_hasDerivAt for h^2/2 with h(2 pi) = h(0) (compiled in scratch)
  12. (iv-6) HasDerivAt.mul, .sub, .const_mul; linear_combination with the two modal equations (compiled in scratch); the cone: nlinarith with the two squares (modal_bound's algebra, quarks/Quarks/Down/Electric.lean)
- **Mathlib lemmas:** found (via the library's proofs and the scratch build): integration by parts on a period inside euler_periodic; `intervalIntegral.integral_eq_sub_of_hasDerivAt`, `intervalIntegral.integral_mul_deriv_eq_deriv_mul`, `intervalIntegral.integral_finset_sum`, `intervalIntegral.hasDerivAt_integral_of_dominated_loc_of_deriv_le` (inside the library's `hasDerivAt_integral_of_continuous`), `HasDerivAt.mul`, `.sin`, `.cos`, `.congr_deriv`, `linear_combination`, `nlinarith`. Gap: none for (i) to (iv) on the library's class `Field`; finite-energy data through (iv-6). Compiled in scratch with `lake env lean`: (iv-1) at return +1 (`LEAN\patterns_codex2\hold_derive_p\LoopJPower.lean`, `periodic_J_power`), (iv-3) one-mark form, (iv-4), (iv-5), (iv-6) (`LEAN\patterns_codex2\hold_derive_p\RegisteredSector.lean`); axioms `propext`, `Classical.choice`, `Quot.sound`.
- **Test case:** Possible: yes for (i) to (iv). Worked: w_perp = h_k eps cos(omega_k t + phi), k != n, adds kappa_E omega_k^2 eps^2/2 and leaves z (SPEC e2's test); I-ec EQ-G8's printed tau_a = -G(C_a S + C S' z_a), tau_b = -G C_b S and Jdot = G C S' z_a come out of (iv-3) at EQP4; an interaction with an explicit dependence on a alone, U = sin(a) z, gives Jdot + tau_a = -cos(a) z, not zero
- **Chance: LIKELY.**
- **Gate verdict:** W2 HOLD (POSSIBLE), waiting on "the derivation T1 that states (iv) (torques at the held marks)". That derivation is now on file; the card is ready to be gated again ((i) to (iii) unchanged and freezable; (iv) stated and carded).
- **Claim carried:** space-charge-coupling 2.6, 2.10; pattern-charge-coupling claim item 8, 3.9
- **Changes:** (20:41 PST, HOLD-DERIVE-P) clause (iv) stated (it was "after T1") as (iv-1) to (iv-6), widened from EQP4's two marks to every interaction of every number of registered profiles and marks, with the exact defect; inputs for (iv) added; pseudo code steps 7 to 12 replace the GAP; `loop_J_power` proposed as the general form of `colour_J_power` (G2: one statement for both returns); chance raised from POSSIBLE to LIKELY by the scratch build and the on-file proof of `colour_J_power`.
