# Proof card R572 `wu_abstract_multiplet`

Written Sun Dec  6 16:43:05 PST 2026 by PRE-PROOF-GATE-W2 (the gate of `specs/PRE_PROOF_GATE.md`; the card stays with the proof: its pseudo code goes word for word into the theorem's docstring, and the proof follows its steps). Key WU-ABSTRACT; source B #45.

- **Name:** `wu_abstract_multiplet`
- **Root and file:** patterns root; draft docs/general-batch-3/codex_draft/GeneralBatch3.lean:1342 (named sorry)
- **Inputs (hypotheses, labelled):**
  - J >= 1; F (J_f = J - 1) and T (spin 1) finite-dimensional complex triples with the brackets and Casimirs (the class)
  - rho supported on the J^2 eigenspace J(J+1)
- **Output (Lean-like):** <T_a> = <J_a>/J
- **Anchor:** mathematics
- **Pseudo code:**
  1. include docs/general-batch-3/codex_draft/GeneralBatch3.lean
  2. GAP: the projection theorem J(J+1) <T_a> = <J_a (J.T)> on the J multiplet, or the identification of the J multiplet of J_f (x) 1 with the slot-symmetric states
  3. then: J.T on the multiplet from the Casimirs (algebra); divide by J(J+1)
  4. or: call wu_from_polarization (GeneralBatch3.lean:1270) on the slot-symmetric states
- **Mathlib lemmas:** gap: Casimir operators, the projection theorem, the decomposition of spin multiplets; size L
- **Test case:** Possible: not before the gap is filled. Worked: tested numerically in FIX-DRAFTS-6 (register)
- **Gate verdict:** HOLD (BLOCKED). Waits on: Mathlib gap: Casimir operator and the projection theorem (or the decomposition of spin multiplets)
- **Claim carried:** attr-handedness C5 (v) on the abstract multiplet
- **Changes:** first card (no earlier card on file for this row).
