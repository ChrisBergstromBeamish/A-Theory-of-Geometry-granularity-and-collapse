# Proof card R631 `inertia_clause_every_direction`

Written Sun Dec  6 16:43:05 PST 2026 by PRE-PROOF-GATE-W2 (the gate of `specs/PRE_PROOF_GATE.md`; the card stays with the proof: its pseudo code goes word for word into the theorem's docstring, and the proof follows its steps). Key A3M-X; source B #54.

- **Name:** `inertia_clause_every_direction`
- **Root and file:** gr root (where its carrier lives); the patterns root does not require the gr root (its lakefile requires Mathlib only)
- **Inputs (hypotheses, labelled):**
  - kappa >= 0, chi = kappa; on parts S1, S1' with velocities w, w' (every direction); off parts S0, S0'
  - hE, hP: the on parts' balances; hoff: sum S0 = sum S0'
  - V with kappa |V|^2 < 1
- **Output (Lean-like):** in every frame moving at V: sum (S1 gamma(boost w) + S0) = sum (S1' gamma(boost w') + S0') and the momentum balance of the on parts
- **Anchor:** mathematics
- **Pseudo code:**
  1. call variable_every_direction (CircumstancesCounterexamples.lean:1420) with E0 = S1, chi = kappa
  2. energy: rewrite with Finset.sum_add_distrib, its first conjunct and hoff
  3. momentum: its second conjunct
- **Mathlib lemmas:** none beyond Finset.sum_add_distrib. Gap: none
- **Test case:** Possible: yes. Worked: on a line it returns off_part_every_frame
- **Gate verdict:** REWRITE (LIKELY). Form to write: No new proof: in the gr root, variable_every_direction plus the off totals (Finset.sum_add_distrib, hoff), one line; the line forms in scratch become its instances. A copy in the patterns root would be a duplicate (G2).
- **Claim carried:** attr-amount-of-energy law list L1 (the label of A3-M); Appendix A item 6
- **Changes:** first card (no earlier card on file for this row).
