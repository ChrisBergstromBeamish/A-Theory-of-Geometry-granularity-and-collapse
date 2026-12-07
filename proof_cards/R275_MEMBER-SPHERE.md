# R275 MEMBER-SPHERE: the function card

Written by PRE-PROOF-GATE-W1, Sun Dec  6 16:54:34 PST 2026 (by `date`; the 2026 Laptop), from `reviews/MIN-CHAIN-BATCH-B.json` (verdict WRITE) and the gate `specs/PRE_PROOF_GATE.md`. One card per statement: a later run updates this file in place and says what changed. The prover and the Lean writer start FROM this card: its pseudo code goes, word for word, into the theorem's docstring above the statement, and the proof follows its steps; a step that cannot be followed is reported against the card (msg_1463).

**Gate verdict: HOLD** (BLOCKED).

**HOLD, waits on:** Mathlib gap: harmonic decomposition on S³ (GAP 2 multiplicity, GAP 3 completeness), size L; after R475

- **Name:** sphere_isMember (proposed)
- **Root and file:** ROOT-L; Patterns/Spaces/Spin/ (beside Laplacian.lean)
- **Inputs (hypotheses, labelled):**
  - k ∈ ℤ; V a finite-dimensional complex inner-product space; coeff, speed, size > 0 (MATH)
  - the mode family (J, deg, Y) of the frozen sphereForm (DEFINITION, frozen: it is an argument of the constructor)
- **Output:** ∃ (J, deg, Y), (sphereForm k coeff speed size hc hs hr J deg Y turn).IsMember, with eig = l(l + 2), l = |k| + 2h, and each degree of multiplicity l + 1 on each winding (space-spin 3.2)
- **Anchor:** Mathematics; K_S (A2, registry 1.4).

## Pseudo code (numbered steps: include / call / step / GAP)

1. include FreezeGeoDefs (docs/object-geometry/derive/FreezeGeoDefs.lean, frozen: QuadraticForm, IsSpectral, ModesComplete, IsMember, the constructors) (sphereForm, sphereDensity, sphereMeasure) and Patterns.Spaces.Spin (Laplacian.lean, Bridge.lean, Exhaustion.lean).
2. call R475 (card R475_LAPLACE-BELTRAMI.md): Δ_K is the coordinate operator of the frozen sphereDensity, so IsSpectral.eigen follows by integration by parts in Hopf coordinates.
3. call round_character_spectrum_smooth_existence (Spin/Laplacian.lean:933) for existence on every k and h, and smoothExhaustion_complex (Spin/Exhaustion.lean:620) for the spectrum l(l + 2).
4. GAP (GAP 2): the multiplicity: the smooth character-k eigenfunctions of degree l are the restrictions of harmonic polynomials; then call round_character_multiplicity_of_identification (Laplacian.lean:1317) and polynomial_dimension (Laplacian.lean:1272).
5. GAP (GAP 3): completeness: polynomials restricted to S³ are dense in L²(sphereMeasure) (Mathlib: ContinuousMap.starSubalgebra_topologicalClosure_eq_top_of_separatesPoints, MeasureTheory.Lp.boundedContinuousFunction_dense), and every polynomial restricted to S³ is a finite sum of restricted harmonic homogeneous polynomials (the Fischer decomposition: not in Mathlib).
6. call GEN-PARSEVAL (card R271) with D the orthonormal derivatives of R272's S³ instance.

**Mathlib lemmas:** Found: Stone–Weierstrass (ContinuousMap.starSubalgebra_topologicalClosure_eq_top_of_separatesPoints), Lp.boundedContinuousFunction_dense. Gap: the harmonic decomposition on S³ (spherical harmonics, the Fischer decomposition), size L. Carried as a hypothesis it is the identification hypothesis V of round_character_multiplicity_of_identification, already on file: a new conditional statement would give the claims nothing (G6).

**Test case (is it possible to do; how to tell that it worked):** Not yet possible (steps 4 and 5 are GAPs). Worked when, for every k, the degree-l eigenspace has dimension l + 1 and Parseval holds on sphereAdmitted.

**SPEC card:** No SPEC card holds pseudo code; space-spin S1's goals name GAP 2 and GAP 3.

## The eight checks

| Check | Result | Reason |
|---|---|---|
| 1 Questions answered | PASS | No open question of the author's. |
| 2 General | PASS | Every winding k, every V. |
| 3 On the chain | PASS | object-geometry 2.5, 3.5, 3.6 G-c on K_S; space-spin 3.2, 3.6 (iii), 3.3 (ii); attr-exclusion C6; pattern-spin 2.5, 3.6 (audit). |
| 4 Not already proved | PASS | The spectrum is ALREADY (smoothExhaustion_complex, not public); multiplicity and completeness are not on file. |
| 5 Anchor | PASS | Mathematics; A2. |
| 6 Function card | PASS | Written here; GAPs named. |
| 7 A good chance it works | HOLD | BLOCKED: GAP 2 and GAP 3 need the harmonic decomposition on S³, a Mathlib gap of size L; after R475. |
| 8 Not weaker, not one objection | PASS | No objection; nothing weakened. |
