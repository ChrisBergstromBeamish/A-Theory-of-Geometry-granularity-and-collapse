# Proof card R263 `joinedRods_det`

Written Sun Dec  6 16:43:05 PST 2026 by PRE-PROOF-GATE-W2 (the gate of `specs/PRE_PROOF_GATE.md`; the card stays with the proof: its pseudo code goes word for word into the theorem's docstring, and the proof follows its steps). Key C2; source A (gr root).

- **Name:** `joinedRods_det`
- **Root and file:** gr root, Proofs/General/Scale.lean (beside joinedRods :660)
- **Inputs (hypotheses, labelled):**
  - E : finite-dimensional real inner-product space (every dimension)
  - n : E, |n| = 1
  - Gamma : R
- **Output (Lean-like):** LinearMap.det (joinedRods Gamma n as a linear map) = Gamma^2, so sqrt det = |Gamma|; with three coordinates its matrix is heldMetric (1/Gamma^2) n (Gamma != 0)
- **Anchor:** mathematics
- **Pseudo code:**
  1. include Proofs/General/Scale.lean (joinedRods :660, joined_rods_from_bridge :716), Proofs/FieldEquations/CurvatureForm.lean (heldMetric :416), Proofs/Odds/CurvedOdds.lean (held_volume_factor :139)
  2. write joinedRods Gamma n as id + (Gamma^2 - 1) . (innerSL n).smulRight n (a linear map)
  3. call LinearMap.det_toMatrix (LinearAlgebra/Determinant.lean:203) with stdOrthonormalBasis (Analysis/InnerProductSpace/PiL2.lean:1058): the matrix is 1 + (Gamma^2 - 1) col(n) row(n)
  4. call Matrix.det_one_add_replicateCol_mul_replicateRow (LinearAlgebra/Matrix/SchurComplement.lean:416): det = 1 + (Gamma^2 - 1) |n|^2 = Gamma^2
  5. call Real.sqrt_sq_eq_abs (Analysis/Real/Sqrt.lean:188): sqrt det = |Gamma|
  6. three coordinates: unfold heldMetric; 1/(1/Gamma^2) - 1 = Gamma^2 - 1 (field_simp): held_volume_factor is the instance
  7. local_factor_is_inverse_clock: call joined_rods_from_bridge's last conjunct (fallerH = joinedRods (f_P/f) n), then this lemma at Gamma = f_P/f > 0: the local factor is f_P/f (1/f in A's units)
- **Mathlib lemmas:** found: LinearMap.det_toMatrix (Determinant.lean:203); Matrix.det_one_add_replicateCol_mul_replicateRow (SchurComplement.lean:416); Real.sqrt_sq_eq_abs (Sqrt.lean:188); stdOrthonormalBasis (PiL2.lean:1058). Gap: none
- **Test case:** Possible: yes. Worked: Gamma = 1 gives det 1; n along an axis gives diag(Gamma^2, 1, ..., 1); three coordinates return held_volume_factor
- **Gate verdict:** GO (LIKELY)
- **Claim carried:** force-gravity-overlap C2, 2.3; force-electrostatic-overlap route (a); force-strong-overlap 3.6 R1 (through local_factor_is_inverse_clock)
- **Changes:** first card (no earlier card on file for this row).
