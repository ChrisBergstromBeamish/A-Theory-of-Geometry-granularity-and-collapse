# R267 E4-STRUCT: the function card

Written by PRE-PROOF-GATE-W1, Sun Dec  6 16:54:34 PST 2026 (by `date`; the 2026 Laptop), from `reviews/MIN-CHAIN-BATCH-B.json` (verdict WRITE) and the gate `specs/PRE_PROOF_GATE.md`. One card per statement: a later run updates this file in place and says what changed. The prover and the Lean writer start FROM this card: its pseudo code goes, word for word, into the theorem's docstring above the statement, and the proof follows its steps; a step that cannot be followed is reported against the card (msg_1463).

**Gate verdict: GO** (LIKELY).

- **Name:** ElectricForceTargets (structure) and electricForceTargets_iff (SPEC card E-4)
- **Root and file:** ROOT-L; forces/Forces/Electric/Targets.lean (proposed), beside force-electrostatic-overlap's E-1 and E-5
- **Inputs (hypotheses, labelled):**
  - N waves with centres c_a and charges q_a; every pair a ≠ b separated beyond both spreads, n = (c_b − c_a)/|c_b − c_a| (MATH: the data of the page's 3.4 list)
  - a candidate local factor w and its offsets offset_a (DEFINITION: R268's offset of the odds' centre)
  - (i) sign(n·offset_a) = −sign(q_a q_b): like charges repel (OBSERVED; DEF Q6a)
  - (ii) the dependence on the charges: the product q_a q_b (OBSERVED: DO-11, read at source, SOURCE-DO11: Feldker et al. 2013, Millikan 1911; on M-3, UNTRACED, and F-3, IMPORT, as OV-6 labels it)
  - (iii) the inverse square beyond the spread at laboratory separations (OBSERVED, OC-34)
  - (iv) bounded at every separation (the page's 3.6 (ii))
  - (v) the strength: α fixes an unfixed coefficient of a candidate (OBSERVED; unify-electrostatics Q3.3)
- **Output:** structure ElectricForceTargets (w) : Prop with one member for each of (i) to (v); theorem electricForceTargets_iff : ElectricForceTargets w ↔ (i) ∧ (ii) ∧ (iii) ∧ (iv) ∧ (v)
- **Anchor:** Observations read at source (like charges repel; OC-34; α; DO-11 through SOURCE-DO11) and A5 (the odds whose centre's offset is the force; registry 2.1).

## Pseudo code (numbered steps: include / call / step / GAP)

1. include force-electrostatic-overlap's E-1 and E-5 definitions, and R268's offset (card R268_F2.md).
2. step: write the structure target by target, after FormTargets (Patterns/Spaces/Charge.lean:293) as the model: one member per target, each a Prop on the candidate's offsets, every label in the docstring.
3. step: target (ii) as the product of the charges, DO-11 named in the docstring (the register's column after_overlap for R267), in place of the SPEC's GAP line.
4. step: the iff by Iff.rfl, or by the anonymous constructor both ways (the content is the structure).

**Mathlib lemmas:** None needed.

**Test case (is it possible to do; how to tell that it worked):** Possible: it elaborates; a factor the same at every option does not meet (i): by R268 (ii) its offset is zero, so sign(n·offset) = 0 ≠ −sign(q_a q_b) whenever q_a q_b ≠ 0 (the SPEC's test, 3.2 (ii)).

**SPEC card:** force-electrostatic-overlap SPEC card E-4 holds it. Checked against today's statement: the SPEC's '(ii) a GAP line until DO-11 is on file, both readings kept' is out of date, since DO-11 is on file (OV-6, SOURCE-DO11); the register's after_overlap says write (ii) as the product. The card follows the register; the SPEC is not edited here.

## The eight checks

| Check | Result | Reason |
|---|---|---|
| 1 Questions answered | PASS | DO-11 is read at source (OV-6, SOURCE-DO11); every target carries its label. |
| 2 General | PASS | N waves, every pair, every separation beyond both spreads; no number but those the observations give. |
| 3 On the chain | PASS | force-electrostatic-overlap claim items 3 and 4 (audit). |
| 4 Not already proved | PASS | No statement on file gives it: searched by name in the patterns and gemini roots (find_frag.py, find_decls.py in this run's work folder) and plan/FROZEN.json; the audit's ONE-LINE / ALREADY search re-confirmed. |
| 5 Anchor | PASS | Observations read at source; A5. |
| 6 Function card | PASS | SPEC card E-4 cited and updated against today's statement (above). |
| 7 A good chance it works | PASS | LIKELY; size S. |
| 8 Not weaker, not one objection | PASS | One structure for every target; it replaces nothing weaker. |
