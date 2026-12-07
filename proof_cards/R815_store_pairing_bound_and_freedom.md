# Proof card R815 `store_pairing_bound_and_freedom`

Written Sun Dec  6 16:43:05 PST 2026 by PRE-PROOF-GATE-W2 (the gate of `specs/PRE_PROOF_GATE.md`; the card stays with the proof: its pseudo code goes word for word into the theorem's docstring, and the proof follows its steps). Key STORE-PAIRING-BOUND; source B #64.

- **Name:** `store_pairing_bound_and_freedom`
- **Root and file:** patterns root; the particle-higgs module
- **Inputs (hypotheses, labelled):**
  - Z a real inner-product space; Z_H; a finite family Z_f
  - E_s := |Z_s|^2/2; B_Hf := <Z_H, Z_f>/2
  - r : iota -> R, r_f >= 0
- **Output (Lean-like):** (i) B_Hf^2 <= E_H E_f; (ii) E_f = 0 -> B_Hf = 0; (iii) E_H > 0 /\ (forall f, E_f > 0) -> exists g > 0, exists c_f in [0, 1], forall f, r_f = g E_H E_f c_f
- **Anchor:** mathematics
- **Pseudo code:**
  1. (i) call real_inner_mul_inner_self_le (Analysis/InnerProductSpace/Basic.lean:285)
  2. (ii) E_f = 0 gives Z_f = 0 (norm_eq_zero); inner_zero_right
  3. (iii) g := max 1 (max_f r_f/(E_H E_f)) (Finset.sup'); c_f := r_f/(g E_H E_f); 0 <= c_f <= 1 by div_le_one
- **Mathlib lemmas:** found: real_inner_mul_inner_self_le (InnerProductSpace/Basic.lean:285). Gap: none
- **Test case:** Possible: yes. Worked: an empty family; the common-mode B of HG-E04 as a member (SPEC c2)
- **Gate verdict:** GO (LIKELY)
- **Claim carried:** particle-higgs C8 (the bound, light's zero rate under the direct-pairing reading, 'no order is predicted')
- **Changes:** first card (no earlier card on file for this row).
