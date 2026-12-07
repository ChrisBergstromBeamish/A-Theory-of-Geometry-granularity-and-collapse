# Proof card R552 `one_body_det`

Written Sun Dec  6 16:43:05 PST 2026 by PRE-PROOF-GATE-W2 (the gate of `specs/PRE_PROOF_GATE.md`; the card stays with the proof: its pseudo code goes word for word into the theorem's docstring, and the proof follows its steps). Key ONE-BODY-DET; source B #41.

- **Name:** `one_body_det`
- **Root and file:** patterns root; proposal: the attr-exclusion module (beside the draft's filled_family)
- **Inputs (hypotheses, labelled):**
  - N : N; iota : Fintype (a basis of the one-body states)
  - v : Fin N -> (iota -> C), orthonormal (the class)
  - x y : iota -> C
- **Output (Lean-like):** N! * < Pi_minus (v_1 (x) ... (x) v_N), sum_i slot_i (y x^dagger) Pi_minus (v_1 (x) ... (x) v_N) > = sum_i <x, v_i> <v_i, y>  (the tensor power written as (Fin N -> iota) -> C)
- **Anchor:** mathematics
- **Pseudo code:**
  1. include Mathlib GroupTheory.Perm.Sign, Analysis.InnerProductSpace.Orthonormal
  2. define the product tensor (prod v)(a) := prod_k v_k (a k) on a : Fin N -> iota; Pi_minus := (1/N!) sum_sigma sign sigma * (permute slots by sigma); slot_i(A) acts on index i
  3. expand both sides as sums over sigma, tau in Perm (Fin N) and over a (Finset.sum_comm)
  4. use orthonormality <v_a, v_b> = delta_ab: every slot but i forces tau = sigma on that slot, so tau = sigma or the term is 0
  5. the remaining sum is sum_sigma sum_i <x, v_(sigma i)> <v_(sigma i), y> / N! times N!: reindex by sigma i
  6. simp the constants; N! cancels
- **Mathlib lemmas:** found (named, standard): Equiv.Perm.sign, Finset.sum_comm, Orthonormal. Gap: none (inner product on PiTensorProduct avoided by coordinates)
- **Test case:** Possible: yes. Worked: N = 1 is <v, y> <x, v> by simp; N = 2 by hand; the readings of exclusion for every N follow (C5)
- **Gate verdict:** GO (POSSIBLE)
- **Claim carried:** attr-exclusion C5 (the antisymmetric wave's one-slot reading is 1 on each of N distinct states)
- **Changes:** first card (no earlier card on file for this row).
