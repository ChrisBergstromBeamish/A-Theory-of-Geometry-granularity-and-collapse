# R266 CLOCK-EXIST: the function card

Written by PRE-PROOF-GATE-W1, Sun Dec  6 16:54:34 PST 2026 (by `date`; the 2026 Laptop), from `reviews/MIN-CHAIN-BATCH-B.json` (verdict WRITE) and the gate `specs/PRE_PROOF_GATE.md`. One card per statement: a later run updates this file in place and says what changed. The prover and the Lean writer start FROM this card: its pseudo code goes, word for word, into the theorem's docstring above the statement, and the proof follows its steps; a step that cannot be followed is reported against the card (msg_1463).

**Gate verdict: HOLD** (BLOCKED).

**HOLD, waits on:** derivation owed (Document 6: not yet understood) and Mathlib gap (elliptic existence, L); ROOT-G

- **Name:** clock_rate_exists (proposed)
- **Root and file:** ROOT-G by its content (Document 6's class lives in the gemini root; the split read ROOT-L by its holder)
- **Inputs (hypotheses, labelled):**
  - every distribution of bounded density: N bodies of arbitrary form (MATH)
  - Document 6's clock step from the conservation laws (DERIVED there; A3)
  - Newton's law at infinite distance (A4, OBSERVED, anchor AN-5)
- **Output:** ∃ f, 0 < f ∧ f of class C² ∧ f solves Document 6's clock step for the distribution
- **Anchor:** A1 (M3,1), A3 (the conservation laws), A4's law at infinite distance (OBSERVED, AN-5).

## Pseudo code (numbered steps: include / call / step / GAP)

1. include Document 6's clock step (gemini root, Proofs/General).
2. GAP: the derivation (the row: 'not yet understood in Document 6'): which equation the clock step is for an arbitrary distribution, and its condition at infinity (the clocks agree only at infinity).
3. GAP: an existence theorem for that equation: Mathlib has no elliptic existence theory (no Sobolev spaces, no Schauder estimates, no Perron method); size L.
4. call Document 6 3.1 (vii) for uniqueness for given rulers.

**Mathlib lemmas:** Gap: elliptic existence (L). It cannot be carried as a hypothesis without carrying the claim itself.

**Test case (is it possible to do; how to tell that it worked):** Not possible now. Worked when an existence proof gives f > 0 of class C² for every bounded density and 3.1 (vii) makes it unique.

**SPEC card:** No SPEC card.

## The eight checks

| Check | Result | Reason |
|---|---|---|
| 1 Questions answered | HOLD | The row's own word: 'not yet understood in Document 6'; a derivation is owed before any card. |
| 2 General | PASS | N bodies of arbitrary form, every bounded density. |
| 3 On the chain | PASS | force-gravity-overlap C5; gr-compared-our-definition 3.3 (vi), A.3 (audit). |
| 4 Not already proved | PASS | No statement on file gives it: searched by name in the patterns and gemini roots (find_frag.py, find_decls.py in this run's work folder) and plan/FROZEN.json; the audit's ONE-LINE / ALREADY search re-confirmed. |
| 5 Anchor | PASS | A1, A3, A4 (AN-5). |
| 6 Function card | HOLD | The card is mostly GAP until the derivation. |
| 7 A good chance it works | HOLD | BLOCKED: the derivation, then elliptic existence (Mathlib gap, L). |
| 8 Not weaker, not one objection | PASS | General; no objection. |
