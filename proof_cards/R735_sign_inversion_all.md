# Proof card R735 `sign_inversion_all`

Written Sun Dec  6 16:43:05 PST 2026 by PRE-PROOF-GATE-W2 (the gate of `specs/PRE_PROOF_GATE.md`; the card stays with the proof: its pseudo code goes word for word into the theorem's docstring, and the proof follows its steps). Key SIGN-INVERSION-ALL; source B #59.

- **Name:** `sign_inversion_all`
- **Root and file:** patterns root; quarks/Quarks/Top/Wholes.lean (signed_inverse :216)
- **Inputs (hypotheses, labelled):**
  - finite index sets Rates and Bins; K : Matrix Bins Rates R (every response)
  - background b, exposure L != 0
- **Output (Lean-like):** sigma -> b + L . K.mulVec sigma is injective iff K.mulVec is injective (ker K = 0); otherwise two different rates give the same readings; when Bins = Rates: iff det K != 0
- **Anchor:** mathematics
- **Pseudo code:**
  1. injectivity of the affine map = injectivity of K.mulVec (add_right_injective, smul by L != 0)
  2. not injective: a nonzero v with K v = 0; sigma and sigma + v give the same readings
  3. square case: call Matrix.mulVec_injective_iff_isUnit (NonsingularInverse.lean:358) and Matrix.isUnit_iff_isUnit_det (:125); Matrix.exists_mulVec_eq_zero_iff (ToLinearEquiv.lean:123) for det K = 0
  4. instances: signed_inverse, unresolved_signs, unsigned_total at 2 x 2
- **Mathlib lemmas:** found: Matrix.mulVec_injective_iff_isUnit (NonsingularInverse.lean:358); Matrix.isUnit_iff_isUnit_det (:125); Matrix.exists_mulVec_eq_zero_iff (ToLinearEquiv.lean:123). Gap: none
- **Test case:** Possible: yes. Worked: the 2 x 2 response with det 1 - rp - rm returns signed_inverse
- **Gate verdict:** REWRITE (LIKELY). Form to write: For every finite sets of rates and bins and every response K (any background, exposure L != 0): the readings determine the rates exactly when K's map is injective, and otherwise two different rates give the same readings; det K != 0 is the square instance.
- **Claim carried:** quark-top C5 (the signs recovered exactly when the response is invertible, in every bin structure)
- **Changes:** first card (no earlier card on file for this row).
