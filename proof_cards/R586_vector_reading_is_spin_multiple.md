# Proof card R586 `vector_reading_is_spin_multiple`

Written Sun Dec  6 16:43:05 PST 2026 by PRE-PROOF-GATE-W2 (the gate of `specs/PRE_PROOF_GATE.md`; the card stays with the proof: its pseudo code goes word for word into the theorem's docstring, and the proof follows its steps). Key M4-SPIN-MULTIPLE; source B #50.

- **Name:** `vector_reading_is_spin_multiple`
- **Root and file:** patterns root; draft docs/attr-magnetism/codex_draft/AttrMagnetism.lean:438 (one sorry at the ladder data)
- **Inputs (hypotheses, labelled):**
  - n; U a continuous unitary representation of SU(2) on C^(n+1), irreducible over C
  - M : Fin 3 -> Hermitian, covariant under every element
- **Output (Lean-like):** exists gamma : R, forall i, M_i = gamma J_i, with J_i = i d/dt U(g_i(t)) at t = 0
- **Anchor:** mathematics
- **Pseudo code:**
  1. include docs/attr-magnetism/codex_draft/AttrMagnetism.lean
  2. GAP: t -> U(g_i(t)) is differentiable (a continuous one-parameter unitary group is exp(tA))
  3. the generators J_i obey the su(2) brackets; covariance gives [J_i, M_j] = i eps_ijk M_k
  4. Schur's lemma on the irreducible representation: J.M and J^2 are scalars; M_i = gamma J_i (or the ladder data)
- **Mathlib lemmas:** gap: continuous one-parameter unitary groups as exponentials; size L
- **Test case:** Possible: not before the gap. Worked: n = 1, the page's twelve real coefficients reduce to one (SPEC M4)
- **Gate verdict:** HOLD (BLOCKED). Waits on: Mathlib gap: a continuous one-parameter unitary group is t -> exp(tA)
- **Claim carried:** attr-magnetism C5 and its working title; 2.9
- **Changes:** first card (no earlier card on file for this row).
