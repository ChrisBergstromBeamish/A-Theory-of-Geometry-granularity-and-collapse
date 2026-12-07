# Proof card R589 `joint_turn_axial_balance`

Written Sun Dec  6 16:43:05 PST 2026 by PRE-PROOF-GATE-W2 (the gate of `specs/PRE_PROOF_GATE.md`; the card stays with the proof: its pseudo code goes word for word into the theorem's docstring, and the proof follows its steps). Key M6-JOINT-TURN; source B #51.

- **Name:** `joint_turn_axial_balance`
- **Root and file:** patterns root; the attr-magnetism module
- **Inputs (hypotheses, labelled):**
  - N; spins S_i with {S_a, S_b} = eps_abc S_c (hypotheses on a bilinear bracket)
  - a body's L; G = L + sum S_i
  - H with {H, theta.G} = 0 for every theta
  - the motion: dF/dt = {F, H} (hypothesis)
  - gamma_i; IS-JM (named hypothesis)
- **Output (Lean-like):** G constant; a setting along n gives no torque about n on moments gamma_i S_i; on IS-JM, dmu/dJ_rod = -gamma_s for every N and every degree of reversal, and -gamma_s/(1 - b) with a share b to another recipient
- **Anchor:** mathematics; DT-17 is the premise of the use
- **Pseudo code:**
  1. dG_a/dt = {G_a, H} = -{H, G_a} = 0 (the hypothesis at theta = e_a; antisymmetry)
  2. call is_const_of_deriv_eq_zero (Analysis/Calculus/MeanValue.lean:779): G constant
  3. torque about n: n.(gamma_i S_i x B) with B along n is 0 (dot_self_cross, LinearAlgebra/CrossProduct.lean:84, after rearranging the triple product)
  4. dmu/dJ_rod on IS-JM: field_simp, ring
- **Mathlib lemmas:** found: is_const_of_deriv_eq_zero (MeanValue.lean:779); dot_self_cross (CrossProduct.lean:84). Gap: none
- **Test case:** Possible: yes. Worked: N = 6 numerically (the November check's run; not load bearing)
- **Gate verdict:** GO (POSSIBLE)
- **Claim carried:** attr-magnetism C7 (spins and a body)
- **Changes:** first card (no earlier card on file for this row).
