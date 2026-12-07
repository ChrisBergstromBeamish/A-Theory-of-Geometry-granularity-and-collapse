# Proof card R524 `registered_sector`

Written Sun Dec  6 16:43:05 PST 2026 by PRE-PROOF-GATE-W2 (the gate of `specs/PRE_PROOF_GATE.md`; the card stays with the proof: its pseudo code goes word for word into the theorem's docstring, and the proof follows its steps). Key REGISTERED-SECTOR; source B #37.

- **Name:** `registered_sector`
- **Root and file:** patterns root; proposal: beside Patterns/Analysis/Spectra.lean (profiles_orthogonal :613)
- **Inputs (hypotheses, labelled):**
  - K_E's Form; h_r at any n >= 1 and mark a (the class)
  - F : R -> R continuous (the forcing F(t) h_r)
  - w a finite-energy mean-zero solution (the class)
- **Output (Lean-like):** (i) w = h_r z + w_perp with kappa_E (z'' + omega_n^2 z) = F and w_perp free; (ii) H_E[w] = H_E[h_r z] + H_E[w_perp]; (iii) z, C, U, F_z do not depend on w_perp; (iv) with the marks held, dJ_E,theta/dt + tau_a + tau_b = 0 and J_E,theta = 0 on w = h_r z (after T1)
- **Anchor:** mathematics; the forcing and the marks are carried as hypotheses
- **Pseudo code:**
  1. include Patterns/Analysis/Spectra.lean, Patterns/Analysis/Variation.lean
  2. define z as the overlap of w with h_r and w_perp := w - h_r z
  3. call profile_overlap (Spectra.lean:556) and profiles_orthogonal (Spectra.lean:613): w_perp has zero overlap with h_r at every t
  4. call euler_periodic (Variation.lean:598): z obeys kappa_E (z'' + omega_n^2 z) = F; w_perp obeys the free equation
  5. (ii) expand H_E[h_r z + w_perp]: the cross term is the overlap, zero by the step above
  6. (iii) z depends on w only through the overlap: C, U and F_z are functions of z
  7. GAP (iv): the torques tau_a, tau_b at the held marks and J_E,theta as T1 defines them (I-ec EQ-G8); then differentiate, substitute the wave equation, integrate round the circle
- **Mathlib lemmas:** found (via the library's proofs): integration by parts on a period inside euler_periodic. Gap: none for (i) to (iii)
- **Test case:** Possible: yes for (i) to (iii). Worked: w_perp = h_k eps cos(omega_k t + phi), k != n, adds kappa_E omega_k^2 eps^2/2 and leaves z (SPEC e2's test)
- **Gate verdict:** HOLD (POSSIBLE). Waits on: the derivation T1 that states (iv) (torques at the held marks). Ready now: (i) to (iii) may be written now (SPEC: 'Freeze: (i) to (iii) yes')
- **Claim carried:** space-charge-coupling 2.6, 2.10; pattern-charge-coupling claim item 8, 3.9
- **Changes:** first card (no earlier card on file for this row).
