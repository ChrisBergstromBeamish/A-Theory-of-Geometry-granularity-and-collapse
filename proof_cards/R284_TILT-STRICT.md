# R284 TILT-STRICT: the function card

Written by PRE-PROOF-GATE-W1, Sun Dec  6 16:54:34 PST 2026 (by `date`; the 2026 Laptop), from `reviews/MIN-CHAIN-BATCH-B.json` (verdict WRITE) and the gate `specs/PRE_PROOF_GATE.md`. One card per statement: a later run updates this file in place and says what changed. The prover and the Lean writer start FROM this card: its pseudo code goes, word for word, into the theorem's docstring above the statement, and the proof follows its steps; a step that cannot be followed is reported against the card (msg_1463).

**Gate verdict: GO** (LIKELY). Order: after R268.

- **Name:** tilted_mean_strict (proposed)
- **Root and file:** ROOT-L; the file of R268 (or beside the frozen tilted_mean_mono, freeze_cores/Round3_RouteACore.lean)
- **Inputs (hypotheses, labelled):**
  - ι a finite type; p ≥ 0 with 0 < Σ p (MATH)
  - u : ι → ℝ taking two different values at options with positive p (MATH)
  - T(a) := Σ p·e^(a u)·u / Σ p·e^(a u) (DEFINITION)
- **Output:** (1) a < b → T a < T b; (2) HasDerivAt T (Var_a u) a, Var_a the tilted variance; (3) T agrees with no affine function on any nonempty open interval
- **Anchor:** A5's odds; mathematics.

## Pseudo code (numbered steps: include / call / step / GAP)

1. include R268 (card R268_F2.md).
2. (1): call R268 (iii)'s strict clause with p := p·e^(a u), x := u (E = ℝ), w := e^((b − a) u), n := id; the ordering holds since e^((b − a)u) increases with u (Real.exp_lt_exp); the strict pair is the two different values; T b − T a = n(centre − c) > 0.
3. (2): HasDerivAt of a quotient of finite exponential sums (HasDerivAt.div, HasDerivAt.sum, Real.hasDerivAt_exp) and the algebra T′ = E_a[u²] − E_a[u]² = Var_a(u).
4. (3): T is analytic on ℝ (finite sums of exponentials over a positive denominator: AnalyticAt.div); if T = ℓ on an open interval, call AnalyticOnNhd.eqOn_of_preconnected_of_eventuallyEq (Mathlib, Analysis/Analytic/Uniqueness.lean:224) on ℝ: T = ℓ everywhere; T lies between min u and max u (a convex combination), so ℓ is constant; then T′ = 0, so Var_a(u) = 0, so u is one value on the options with positive p: contradiction.

**Mathlib lemmas:** Found: AnalyticOnNhd.eqOn_of_preconnected_of_eventuallyEq, HasDerivAt.div, Real.hasDerivAt_exp, AnalyticAt.div. Gap: none.

**Test case (is it possible to do; how to tell that it worked):** Possible. tilted_mean_mono (frozen) is the non-strict instance; with u taking one value T is constant and (1) fails, as the hypothesis requires.

**SPEC card:** No SPEC card; the register: 'derived in prose and script, checked'; followed.

## The eight checks

| Check | Result | Reason |
|---|---|---|
| 1 Questions answered | PASS | Pure mathematics. |
| 2 General | PASS | Every finite ι, every p, u, every a < b. |
| 3 On the chain | PASS | force-electrostatic-overlap claim item 6: 'rises strictly' and 'linear on no interval' (audit). |
| 4 Not already proved | PASS | tilted_mean_mono (frozen) is the non-strict form; (1) is ONE-LINE from R268 and is written as that call; (2) and (3) are not on file. |
| 5 Anchor | PASS | A5; mathematics. |
| 6 Function card | PASS | Written here. |
| 7 A good chance it works | PASS | LIKELY; size S. |
| 8 Not weaker, not one objection | PASS | tilted_mean_mono becomes an instance. |
