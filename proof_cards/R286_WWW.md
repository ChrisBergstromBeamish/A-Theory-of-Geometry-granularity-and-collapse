# R286 WWW: the function card

Written by PRE-PROOF-GATE-W1, Sun Dec  6 16:54:34 PST 2026 (by `date`; the 2026 Laptop), from `reviews/MIN-CHAIN-BATCH-B.json` (verdict WRITE) and the gate `specs/PRE_PROOF_GATE.md`. One card per statement: a later run updates this file in place and says what changed. The prover and the Lean writer start FROM this card: its pseudo code goes, word for word, into the theorem's docstring above the statement, and the proof follows its steps; a step that cannot be followed is reported against the card (msg_1463).

**Gate verdict: HOLD** (BLOCKED).

**HOLD, waits on:** derivation owed (DERIVE-WWW not on file; the reading the files carry)

- **Name:** none until DERIVE-WWW (cards only after it)
- **Root and file:** ROOT-L; the WhereWhenWhat section of FreezeGeoDefs (docs/object-geometry/derive/FreezeGeoDefs.lean, frozen: QuadraticForm, IsSpectral, ModesComplete, IsMember, the constructors)
- **Inputs (hypotheses, labelled):**
  - the definitions of geometry-where-when-what 3.4 to 3.6 on Decay's types (GranularityOver, Whole, Parts, Inside, Between: FreezeGeoDefs.lean, frozen draft section WhereWhenWhat)
  - Candidate and one_or_several (the Collapse's, CollapseFromObservation.Decay)
- **Output:** whether Inside and Between exclude each other for every whole; the finding 'the parts of a whole share its history' under each reading
- **Anchor:** A1, A2, A5 (registry 2.1).

## Pseudo code (numbered steps: include / call / step / GAP)

1. include FreezeGeoDefs' WhereWhenWhat section and CollapseFromObservation.Decay.
2. GAP: DERIVE-WWW (not on file: docs/geometry-where-when-what/derive holds DERIVE-APART and DERIVE-OVERLAP only), with which reading of the finding the files carry (with A2).
3. cards only after it.

**Mathlib lemmas:** Not assessed until the derivation.

**Test case (is it possible to do; how to tell that it worked):** Not yet possible.

**SPEC card:** geometry-where-when-what SPEC names DERIVE-WWW as a1.

## The eight checks

| Check | Result | Reason |
|---|---|---|
| 1 Questions answered | HOLD | The derivation DERIVE-WWW is owed, and with it which reading the files carry. |
| 2 General | PASS | Every whole. |
| 3 On the chain | PASS | geometry-where-when-what 3.5 (5), 3.7 (ii) (audit). |
| 4 Not already proved | PASS | No statement on file gives it: searched by name in the patterns and gemini roots (find_frag.py, find_decls.py in this run's work folder) and plan/FROZEN.json; the audit's ONE-LINE / ALREADY search re-confirmed. |
| 5 Anchor | PASS | A1, A2, A5. |
| 6 Function card | HOLD | No card before the derivation (the row's own word). |
| 7 A good chance it works | HOLD | BLOCKED until the derivation. |
| 8 Not weaker, not one objection | PASS | No objection. |
