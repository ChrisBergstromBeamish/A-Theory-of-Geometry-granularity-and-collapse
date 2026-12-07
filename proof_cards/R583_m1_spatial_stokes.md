# Proof card R583 `m1_spatial_stokes`

Written Sun Dec  6 16:43:05 PST 2026 by PRE-PROOF-GATE-W2 (the gate of `specs/PRE_PROOF_GATE.md`; the card stays with the proof: its pseudo code goes word for word into the theorem's docstring, and the proof follows its steps). Key M1-STOKES; source B #48.

- **Name:** `m1_spatial_stokes`
- **Root and file:** patterns root; draft docs/attr-magnetism/codex_draft/AttrMagnetism.lean:329 (one sorry)
- **Inputs (hypotheses, labelled):**
  - U open in R^3; a : R^3 -> R^3, C^1 on U
  - an integer chain of C^2 square patches into U
  - two C^1 paths whose difference is the chain's boundary (up to reversal, subdivision, increasing reparametrization)
- **Output (Lean-like):** difference of the line integrals of a = sum with multiplicities of the surface integrals of curl a
- **Anchor:** mathematics
- **Pseudo code:**
  1. include docs/attr-magnetism/codex_draft/AttrMagnetism.lean
  2. pull back a along each patch: a 1-form on the unit square
  3. GAP: Green's theorem with the surface term on the square for the pulled-back form (Mathlib: the rectangle form exists for functions; the pull-back of curl a as the surface integrand is not)
  4. sum over the chain with multiplicities; interior edges cancel
  5. reparametrization and subdivision invariance of the line integral
- **Mathlib lemmas:** found in part: integral2_divergence_prod_of_hasFDerivAt (Green on a rectangle). Gap: Stokes with the surface term on chains of patches; size L
- **Test case:** Possible: not before the gap. Worked: true by the independent check's argument (register); a = 0 gives 0 = 0
- **Gate verdict:** HOLD (BLOCKED). Waits on: Mathlib gap: Stokes with the surface term on integer chains of C^2 patches
- **Claim carried:** attr-magnetism C3, the surface form of the loop clause
- **Changes:** first card (no earlier card on file for this row).
