# Proof card R644 `whole_kept_not_each_mode`

Written Sun Dec  6 16:43:05 PST 2026 by PRE-PROOF-GATE-W2 (the gate of `specs/PRE_PROOF_GATE.md`; the card stays with the proof: its pseudo code goes word for word into the theorem's docstring, and the proof follows its steps). Key WHOLE-NOT-EACH-MODE; source B #55.

- **Name:** `whole_kept_not_each_mode`
- **Root and file:** patterns root; the collapse-minimum-step module (card SM-3b of DERIVE-SHARE-M)
- **Inputs (hypotheses, labelled):**
  - n >= 2 distance coordinates; C > 0
  - psi smooth, compact support inside the open ball |V| < C, not constant in its first two coordinates
  - D = (d2 psi, -d1 psi, 0, ...)
  - an action density a with integral n hbar and |a(V) V + C^2 D(V)| <= C a(V) (the class)
- **Output (Lean-like):** for every |v| < C: integral of <v, D(V)>/(1 - <v, V>/C^2) dV = 0 (every whole kept for every reader), and D != 0 (the modes' actions differ between readers)
- **Anchor:** mathematics
- **Pseudo code:**
  1. define Phi_v(V) := 1/(1 - <v, V>/C^2), smooth on the ball (|<v, V>| < C^2)
  2. the integrand <v, D> Phi_v is C^2 times div(Phi_v D) - its other terms vanish: div D = d1 d2 psi - d2 d1 psi = 0 and <grad Phi_v, D> = Phi_v^2 <v, D>/C^2 (algebra)
  3. extend Phi_v D by zero off supp psi: smooth on R^n
  4. call MeasureTheory.integral_divergence_of_hasFDerivAt_off_countable (MeasureTheory/Integral/DivergenceTheorem.lean:267) on a box holding the closed ball (coordinates Fin n -> R via EuclideanSpace.equiv): the face terms are zero
  5. or call integral_bilinear_fderiv_right_eq_neg_left_of_integrable (Analysis/Calculus/LineDeriv/IntegrationByParts.lean:195) on the whole space
  6. D != 0: psi not constant in its first two coordinates
- **Mathlib lemmas:** found: integral_divergence_of_hasFDerivAt_off_countable (DivergenceTheorem.lean:267); integral_bilinear_fderiv_right_eq_neg_left_of_integrable (LineDeriv/IntegrationByParts.lean:195). Gap: none (size, from the coordinates)
- **Test case:** Possible: yes. Worked: psi = (r^2 - V1^2)^3 (r^2 - V2^2)^3 times a bump (DERIVE-SHARE-M) is a member
- **Gate verdict:** GO (POSSIBLE)
- **Claim carried:** collapse-minimum-step 3.3 (vi): the whole's sameness does not give each mode's (a general counterexample)
- **Changes:** first card (no earlier card on file for this row).
