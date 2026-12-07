# Proof card R732 `widen_coding`

Written Sun Dec  6 16:43:05 PST 2026 by PRE-PROOF-GATE-W2 (the gate of `specs/PRE_PROOF_GATE.md`; the card stays with the proof: its pseudo code goes word for word into the theorem's docstring, and the proof follows its steps). Key WIDEN-CODING; source B #58.

- **Name:** `widen_coding`
- **Root and file:** patterns root; beside Patterns/Finite/Ranks.lean (five_column_sums_freedoms :443)
- **Inputs (hypotheses, labelled):**
  - N classified columns coded onto N modes
  - M : Matrix (Fin N) (Fin N) R with every column sum 1/2
  - every whole with readings r and 2Q = sum r
- **Output (Lean-like):** sum_i (M r)_i = Q; the codings with column sums 1/2 form an affine family of dimension N(N - 1); M invertible iff det M != 0; for every i, share i = (row i of M) . r
- **Anchor:** mathematics
- **Pseudo code:**
  1. define colSums : Matrix -> (Fin N -> R) (linear); surjective (put column sums in row 0)
  2. call LinearMap.finrank_range_add_finrank_ker (LinearAlgebra/FiniteDimensional/Lemmas.lean:173): kernel dimension N^2 - N
  3. the column-sum-1/2 codings = (1/(2N)) * all-ones + kernel: affine of dimension N(N - 1)
  4. sum_i (M r)_i = sum_j (colSum_j M) r_j = (1/2) sum r = Q (Finset.sum_comm)
  5. call Matrix.isUnit_iff_isUnit_det (LinearAlgebra/Matrix/NonsingularInverse.lean:125) with isUnit_iff_ne_zero
  6. share i = row i applied to r: Matrix.mulVec, definitional
- **Mathlib lemmas:** found: LinearMap.finrank_range_add_finrank_ker (FiniteDimensional/Lemmas.lean:173); Matrix.isUnit_iff_isUnit_det (NonsingularInverse.lean:125). Gap: none
- **Test case:** Possible: yes. Worked: equation (1) is the instance with determinant rho^2/8; N = 5 over Q returns five_column_sums_freedoms (20 = 5 x 4)
- **Gate verdict:** REWRITE (LIKELY). Form to write: The register statement with 'the fifth share is the fifth row applied to r' replaced by 'for every i, share i is row i of the coding applied to r'; the rest as written (GO once restated).
- **Claim carried:** quark-bottom C2 at every coding
- **Changes:** first card (no earlier card on file for this row).
