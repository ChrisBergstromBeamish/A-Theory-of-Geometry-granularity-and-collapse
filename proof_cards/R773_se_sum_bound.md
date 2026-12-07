# Proof card R773 `se_sum_bound`

Written Sun Dec  6 16:43:05 PST 2026 by PRE-PROOF-GATE-W2 (the gate of `specs/PRE_PROOF_GATE.md`; the card stays with the proof: its pseudo code goes word for word into the theorem's docstring, and the proof follows its steps). Key SE-SUM; source B #62.

- **Name:** `se_sum_bound`
- **Root and file:** patterns root; the pattern-inertia module
- **Inputs (hypotheses, labelled):**
  - (Omega, mu) a probability space
  - X : iota -> Omega -> R, each MemLp 2 (finite family)
  - g : iota -> R
- **Output (Lean-like):** sqrt(Var[sum g_j X_j]) <= sum |g_j| sqrt(Var[X_j])
- **Anchor:** mathematics
- **Pseudo code:**
  1. centre: Y_j := X_j - E X_j; sum g_j X_j - E[sum g_j X_j] = sum g_j Y_j (integral_finsetSum, Bochner/Basic.lean:247; integral_mul_left)
  2. Var Z = |Z - E Z|_2^2 (from evariance's definition and eLpNorm at p = 2; GAP if no named lemma: a short step from the definitions)
  3. call eLpNorm_sum_le (LpSeminorm/TriangleInequality.lean:168) and eLpNorm_const_smul (LpSeminorm/SMul.lean:134): |sum g_j Y_j|_2 <= sum |g_j| |Y_j|_2
  4. take toReal and sqrt (monotone)
- **Mathlib lemmas:** found: eLpNorm_sum_le (TriangleInequality.lean:168); eLpNorm_const_smul (SMul.lean:134); integral_finsetSum (Bochner/Basic.lean:247); variance_fun_sum (Variance.lean:304). Gap: |Cov| <= sigma sigma is not in Mathlib (not needed on this route)
- **Test case:** Possible: yes. Worked: X_2 = -X_1 with g = (1, -1) gives equality 2 sigma_1
- **Gate verdict:** GO (POSSIBLE)
- **Claim carried:** pattern-inertia C8 (2.8: a direct difference against its endpoints)
- **Changes:** first card (no earlier card on file for this row).
