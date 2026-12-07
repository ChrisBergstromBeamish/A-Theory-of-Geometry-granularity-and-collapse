# R281 SPAN: the function card

Written by PRE-PROOF-GATE-W1, Sun Dec  6 16:54:34 PST 2026 (by `date`; the 2026 Laptop), from `reviews/MIN-CHAIN-BATCH-B.json` (verdict WRITE) and the gate `specs/PRE_PROOF_GATE.md`. One card per statement: a later run updates this file in place and says what changed. The prover and the Lean writer start FROM this card: its pseudo code goes, word for word, into the theorem's docstring above the statement, and the proof follows its steps; a step that cannot be followed is reported against the card (msg_1463).

**Gate verdict: HOLD** (BLOCKED).

**HOLD, waits on:** derivation owed (DERIVE first, Claude; Part I's root)

- **Name:** span_every_direction (proposed)
- **Root and file:** ROOT-G by its content (Document 5's Corollary A1: gemini Proofs/General/AtOnce.lean)
- **Inputs (hypotheses, labelled):**
  - every body whose momentum in the named time is not zero (MATH)
  - special relativity at a place (A4, IMPORT, labelled)
- **Output:** the outcomes of a change the earlier state does not fix span every direction of the body's parts' velocities
- **Anchor:** A1, A3.4, A4 (IMPORT, labelled).

## Pseudo code (numbered steps: include / call / step / GAP)

1. include gemini Proofs/General/AtOnce.lean (Corollary A1).
2. GAP: the derivation for every body (owed; shown on exact instances only, CHECK-ATONCE k2).
3. call clm_zero_on_span (gemini Proofs/General/AtOnce.lean:1206) for the last step once the span is shown.

**Mathlib lemmas:** Not assessed until the derivation.

**Test case (is it possible to do; how to tell that it worked):** Not yet possible. Worked when every body with nonzero momentum gives a spanning set of outcomes.

**SPEC card:** force-carrying-excitation SPEC names Corollary A1's full span; no card.

## The eight checks

| Check | Result | Reason |
|---|---|---|
| 1 Questions answered | HOLD | A derivation is owed (the register: 'the general proof for every body in motion is not written'). |
| 2 General | PASS | Every body in motion. |
| 3 On the chain | PASS | force-carrying-excitation 3.3 (i) (audit). |
| 4 Not already proved | PASS | No statement on file gives it: searched by name in the patterns and gemini roots (find_frag.py, find_decls.py in this run's work folder) and plan/FROZEN.json; the audit's ONE-LINE / ALREADY search re-confirmed. |
| 5 Anchor | PASS | A1, A3.4, A4 labelled. |
| 6 Function card | HOLD | Mostly GAP until derived. |
| 7 A good chance it works | HOLD | BLOCKED until the derivation. |
| 8 Not weaker, not one objection | PASS | No objection. |
