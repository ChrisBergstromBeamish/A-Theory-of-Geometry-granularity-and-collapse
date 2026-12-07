# R282 STEP-TIME: the function card

Written by PRE-PROOF-GATE-W1, Sun Dec  6 16:54:34 PST 2026 (by `date`; the 2026 Laptop), from `reviews/MIN-CHAIN-BATCH-B.json` (verdict WRITE) and the gate `specs/PRE_PROOF_GATE.md`. One card per statement: a later run updates this file in place and says what changed. The prover and the Lean writer start FROM this card: its pseudo code goes, word for word, into the theorem's docstring above the statement, and the proof follows its steps; a step that cannot be followed is reported against the card (msg_1463).

**Gate verdict: HOLD** (BLOCKED).

**HOLD, waits on:** derivation owed (the time part of a step with a displacement)

- **Name:** step_time_floor (proposed)
- **Root and file:** ROOT-L; minimum-scale/MinimumScale/
- **Inputs (hypotheses, labelled):**
  - every collapse step s_k = (x_k, t_k) of a pattern under NEAREST (A5's math, LeastStep.lean Nearest; MS A3, A4 UNTRACED as A5's footnote labels them)
  - the floor (Granularity) and observer O's tick τ_O
- **Output:** t_k ≥ τ_O for every step, with or without a displacement
- **Anchor:** A5 (registry 2.1); Granularity's floor through A6 (registry 3.1).

## Pseudo code (numbered steps: include / call / step / GAP)

1. include Pairing.lean and LeastStep.lean (Nearest, least_step, ms25_strict).
2. call pure_time (minimum-scale/MinimumScale/Pairing.lean:265) for the steps with x_k = 0.
3. GAP: the bound on the time part of a step with a displacement (not derived: ms25_strict bounds the combined length ‖x‖ + c|t|, not |t| alone).

**Mathlib lemmas:** Not assessed until the derivation.

**Test case (is it possible to do; how to tell that it worked):** Not possible until step 3 is derived. Either outcome is a result: the bound, or a general class of passing steps with a displacement whose time part is below τ_O.

**SPEC card:** No SPEC card.

## The eight checks

| Check | Result | Reason |
|---|---|---|
| 1 Questions answered | HOLD | A derivation is owed (the register: 'not derived; pure_time covers the steps at no displacement'). |
| 2 General | PASS | Every step of every pattern. |
| 3 On the chain | PASS | granularity-the-grain 3.6 (iii), Appendix B item 6 (audit). |
| 4 Not already proved | PASS | pure_time covers x = 0 only. |
| 5 Anchor | PASS | A5; A6. |
| 6 Function card | HOLD | Mostly GAP. |
| 7 A good chance it works | HOLD | BLOCKED until the derivation. |
| 8 Not weaker, not one objection | PASS | No objection. |
