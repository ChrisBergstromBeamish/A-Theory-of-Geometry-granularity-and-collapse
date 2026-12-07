# R488 COLOUR-OC-COMPUTE: the function card

Written by PRE-PROOF-GATE-W1, Sun Dec  6 16:54:34 PST 2026 (by `date`; the 2026 Laptop), from `reviews/MIN-CHAIN-BATCH-B.json` (verdict WRITE) and the gate `specs/PRE_PROOF_GATE.md`. One card per statement: a later run updates this file in place and says what changed. The prover and the Lean writer start FROM this card: its pseudo code goes, word for word, into the theorem's docstring above the statement, and the proof follows its steps; a step that cannot be followed is reported against the card (msg_1463).

**Gate verdict: HOLD** (BLOCKED).

**HOLD, waits on:** derivation owed (the computation DERIVE-COLOUR-C6 w9 on OC-10, OC-11)

- **Name:** none until the computation (a card only for what it shows)
- **Root and file:** ROOT-L; beside Patterns/Analysis/Colour.lean
- **Inputs (hypotheses, labelled):**
  - every colour Form whose colour factor takes one value only (MATH)
  - D-JOINT (TRIP-DOMAIN's reading, carried as a hypothesis: which domain is physical is not yet understood, R053)
  - OC-10 the measured whole spins, OC-11 the census J parities (OBSERVED, on file)
- **Output:** whether OC-10 or OC-11 excludes such a Form: yes with the excluding observation, or no with the Form that passes both
- **Anchor:** OC-10, OC-11 (OBSERVED); K_C (A2, registry 1.2).

## Pseudo code (numbered steps: include / call / step / GAP)

1. include the colour Forms (FreezeGeoDefs formC; Patterns/Analysis/Colour.lean).
2. GAP: the computation (DERIVE-COLOUR-C6 w9: not made).
3. a card only for what it shows.

**Mathlib lemmas:** Not assessed until the computation.

**Test case (is it possible to do; how to tell that it worked):** Possible as a computation; worked when each Form of the class is either excluded by a named observation or shown to pass both.

**SPEC card:** space-colour SPEC names it (C5); DERIVE-COLOUR-C6 w9.

## The eight checks

| Check | Result | Reason |
|---|---|---|
| 1 Questions answered | HOLD | The computation is owed (DERIVE-COLOUR-C6 w9). |
| 2 General | PASS | Every colour Form of the class. |
| 3 On the chain | PASS | space-colour C5; unify-strong 2.3 (audit). |
| 4 Not already proved | PASS | No statement on file gives it: searched by name in the patterns and gemini roots (find_frag.py, find_decls.py in this run's work folder) and plan/FROZEN.json; the audit's ONE-LINE / ALREADY search re-confirmed. |
| 5 Anchor | PASS | OC-10, OC-11; A2. |
| 6 Function card | HOLD | No card before the computation. |
| 7 A good chance it works | HOLD | BLOCKED until the computation. |
| 8 Not weaker, not one objection | PASS | No objection. |
