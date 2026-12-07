# R270 GRAIN-NUMBER: the function card

Written by PRE-PROOF-GATE-W1, Sun Dec  6 16:54:34 PST 2026 (by `date`; the 2026 Laptop), from `reviews/MIN-CHAIN-BATCH-B.json` (verdict WRITE) and the gate `specs/PRE_PROOF_GATE.md`. One card per statement: a later run updates this file in place and says what changed. The prover and the Lean writer start FROM this card: its pseudo code goes, word for word, into the theorem's docstring above the statement, and the proof follows its steps; a step that cannot be followed is reported against the card (msg_1463).

**Gate verdict: GO** (LIKELY).

- **Name:** separated_card_le (general) and grain_number_bound (instance) (proposed)
- **Root and file:** ROOT-L; Patterns/Math/Packing.lean (proposed); the instance beside granularity-the-grain's Lean
- **Inputs (hypotheses, labelled):**
  - E a finite-dimensional real normed space with its Borel σ-algebra; μ any additive Haar measure (MATH)
  - 0 < r, 0 ≤ R, x : E; S : Finset E with S ⊆ closedBall x R and dist s s′ ≥ r for s ≠ s′ in S (MATH)
  - instance: the page's C3 data, O's class on space a at η, with the action floor ħ (A6, registry 3.1) and the cap E_cap,O carried as hypotheses
- **Output:** (S.card : ℝ) ≤ (1 + 2R/r)^(finrank ℝ E); instance: at most (1 + 2√2/√(1 − η))^(2·N_a(8·E_cap,O/(ħ(1 − η)))) mutually distinguishable waves at η
- **Anchor:** Mathematics; at the instance A6 (ħ, registry 3.1) and the page's C3 hypotheses.

## Pseudo code (numbered steps: include / call / step / GAP)

1. include Mathlib's Haar measure (MeasureTheory.Measure.IsAddHaarMeasure).
2. step: the balls ball(s, r/2), s ∈ S, are pairwise disjoint (triangle inequality) and lie in ball(x, R + r/2).
3. call measure_biUnion_finset (Mathlib, MeasureTheory/Measure/Basic.lean:150) and measure_mono: Σ_s μ(ball(s, r/2)) ≤ μ(ball(x, R + r/2)).
4. call Measure.addHaar_ball (Mathlib, MeasureTheory/Measure/Lebesgue/EqHaar.lean:456): μ(ball(y, ρ)) = ofReal(ρ^d)·μ(ball(0, 1)); divide by μ(ball(0, 1)), which is positive and finite (Metric.measure_ball_pos, measure_ball_lt_top).
5. step: card·(r/2)^d ≤ (R + r/2)^d, so card ≤ ((2R + r)/r)^d = (1 + 2R/r)^d. When d = 0 the space is one point and card ≤ 1 directly.
6. step (instance): substitute the page's space, r and R (3.4); grain_checks.py item 7 checks the same expression.

**Mathlib lemmas:** Found: Measure.addHaar_ball, measure_biUnion_finset, Metric.measure_ball_pos, measure_ball_lt_top. Mathlib has packingNumber (Topology/MetricSpace/CoveringNumbers.lean) but no volume bound for it. Gap: none.

**Test case (is it possible to do; how to tell that it worked):** Possible. In one dimension the points r apart in [x − R, x + R] number at most 1 + 2R/r; the instance reproduces grain_checks.py item 7.

**SPEC card:** No SPEC card; granularity-the-grain C3 (3.4) and the hand derivation hold the statement.

## The eight checks

| Check | Result | Reason |
|---|---|---|
| 1 Questions answered | PASS | Packing is mathematics; the instance's premises are the page's C3 hypotheses, carried. |
| 2 General | PASS | Every finite-dimensional normed space, every r, R; 2, √2 and 8 are produced by the derivation. |
| 3 On the chain | PASS | granularity-the-grain C3 (3.4): the audit answered the row's G7 question (the explicit bound is a stated claim). |
| 4 Not already proved | PASS | No statement on file gives it: searched by name in the patterns and gemini roots (find_frag.py, find_decls.py in this run's work folder) and plan/FROZEN.json; the audit's ONE-LINE / ALREADY search re-confirmed. |
| 5 Anchor | PASS | Mathematics; A6 (registry 3.1) at the instance. |
| 6 Function card | PASS | Written here. |
| 7 A good chance it works | PASS | LIKELY; size M to S. |
| 8 Not weaker, not one objection | PASS | Carries the hand derivation's bound at every class, space and η. |
