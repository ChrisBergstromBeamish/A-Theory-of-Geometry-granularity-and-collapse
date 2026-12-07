# R470 SPIN-MULTIPLET: the function card

Written by PRE-PROOF-GATE-W1, Sun Dec  6 16:54:34 PST 2026 (by `date`; the 2026 Laptop), from `reviews/MIN-CHAIN-BATCH-B.json` (verdict WRITE) and the gate `specs/PRE_PROOF_GATE.md`. One card per statement: a later run updates this file in place and says what changed. The prover and the Lean writer start FROM this card: its pseudo code goes, word for word, into the theorem's docstring above the statement, and the proof follows its steps; a step that cannot be followed is reported against the card (msg_1463).

**Gate verdict: HOLD** (BLOCKED).

**HOLD, waits on:** waits on R275 (Mathlib gap: harmonic decomposition on S³) and R475

- **Name:** spin_multiplet_irreducible (proposed)
- **Root and file:** ROOT-L; Patterns/Spaces/Spin/
- **Inputs (hypotheses, labelled):**
  - every degree l, every winding k, every unit axis n (MATH)
  - T_g the left turns of SU(2) on the degree-l eigenspace (DEFINITION, Spin files)
- **Output:** the degree-l eigenspace is an irreducible unitary SU(2) multiplet under T_g, with projections m = −j, ..., j, each exactly once, about every unit axis
- **Anchor:** Mathematics; K_S (A2, registry 1.4); M1 for its reading as a body's turn (a hypothesis of the use).

## Pseudo code (numbered steps: include / call / step / GAP)

1. include Patterns.Spaces.Spin (Laplacian.lean, Bridge.lean).
2. call R275 (the eigenspace identified, dimension l + 1): HOLD there.
3. step: unitarity from the invariance of μ_S under the left turns (a change of variables on S³; in Hopf coordinates the axial turns are translations of α, β; the general turns through R475's orthonormal derivatives).
4. step: irreducibility from multiplicity one and the raising operator (each axial index once; the raising operator maps index m to m + 1 and is nonzero below the top).
5. call roundLaplacian_leftTurn (Spin/Laplacian.lean:585) for every axis n = g e₃.
6. axial_projection (Spin/Flagged.lean:44, SPECIFIC) and its range companion become instances.

**Mathlib lemmas:** Gap: waits on R275's (the harmonic decomposition on S³, size L).

**Test case (is it possible to do; how to tell that it worked):** Not possible until R275. Worked when, for every l, k and axis, each m appears exactly once.

**SPEC card:** space-spin SPEC candidate 2; no card with pseudo code.

## The eight checks

| Check | Result | Reason |
|---|---|---|
| 1 Questions answered | PASS | No open question of the author's. |
| 2 General | PASS | Every degree, winding, axis. |
| 3 On the chain | PASS | space-spin 3.6 (iii), 3.5, 3.4; pattern-spin 3.6, 2.5 (audit). |
| 4 Not already proved | PASS | No statement on file gives it: searched by name in the patterns and gemini roots (find_frag.py, find_decls.py in this run's work folder) and plan/FROZEN.json; the audit's ONE-LINE / ALREADY search re-confirmed. |
| 5 Anchor | PASS | Mathematics; A2. |
| 6 Function card | PASS | Written here; the wait named. |
| 7 A good chance it works | HOLD | BLOCKED: waits on R275 (Mathlib gap) and R475. |
| 8 Not weaker, not one objection | PASS | Replaces the two SPECIFIC one-axis statements. |
