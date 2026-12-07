# R473 SQUASHED: the function card

Written by PRE-PROOF-GATE-W1, Sun Dec  6 16:54:34 PST 2026 (by `date`; the 2026 Laptop), from `reviews/MIN-CHAIN-BATCH-B.json` (verdict WRITE) and the gate `specs/PRE_PROOF_GATE.md`. One card per statement: a later run updates this file in place and says what changed. The prover and the Lean writer start FROM this card: its pseudo code goes, word for word, into the theorem's docstring above the statement, and the proof follows its steps; a step that cannot be followed is reported against the card (msg_1463).

**Gate verdict: GO** (POSSIBLE). Order: after R475; step 2 (the short T1) checked before the freeze.

- **Name:** squashed_character_dispersion (register; space-spin SPEC S5)
- **Root and file:** ROOT-L; Patterns/Spaces/Spin/Squashed.lean (proposed)
- **Inputs (hypotheses, labelled):**
  - k ∈ ℤ and λ > 0 (MATH)
  - F a smooth character-k function on S³: G(e^(iξ)z) = e^(−ikξ)G(z), as sphereAdmitted (MATH; DEFINITION frozen)
  - the squashed operator Δ_λ := Δ_K + (λ⁻² − 1)·X_ξ², X_ξ the generator of the right circles (DEFINITION: the Laplacian of the metric with the right circles scaled by λ, written in the orthonormal great-circle derivatives of R475: they become X₁, X₂, X₃/λ, each a Killing generator, so the operator is X₁² + X₂² + λ⁻²X₃²)
- **Output:** −Δ_λ F = μF on character k ⟺ −Δ_K F = (μ − (λ⁻² − 1)k²)F; so μ = l(l + 2) + (λ⁻² − 1)k² with l = |k| + 2h; at |k| = 1, μ = l(l + 2) − 1 + λ⁻² (the leaf smf_dispersion, Pilot/MF/Splits.lean:226); then spin_metric_family_goal (Patterns/Finite/Targets.lean:157) by algebra
- **Anchor:** Mathematics; K_S (A2, registry 1.4).

## Pseudo code (numbered steps: include / call / step / GAP)

1. include Patterns.Spaces.Spin (Laplacian.lean, Bridge.lean, Exhaustion.lean) and R475 (card R475_LAPLACE-BELTRAMI.md).
2. step (the short T1 the register owes): the squashed metric's operator in the orthonormal great-circle derivatives is X₁² + X₂² + λ⁻²X₃² = Δ_K + (λ⁻² − 1)X₃², with X₃ = X_ξ along the right circles: R475's form with one derivative rescaled.
3. step: on character k, X_ξ F = −ik·F (differentiate G(e^(iξ)z) = e^(−ikξ)G(z) at ξ = 0; HasDerivAt.comp), so X_ξ² F = −k²·F, and Δ_λ F = Δ_K F − (λ⁻² − 1)k²·F at every point.
4. call smoothExhaustion_complex (Spin/Exhaustion.lean:620) and round_character_spectrum_smooth_existence (Spin/Laplacian.lean:933): −Δ_K F = l(l + 2)F exactly on l = |k| + 2h.
5. conclude; at |k| = 1 rewrite into smf_dispersion; spin_metric_family_goal by algebra.

**Mathlib lemmas:** Found: the chain rule (HasDerivAt.comp); the rest on file. Gap: as R475 (met by the orthonormal-derivative form).

**Test case (is it possible to do; how to tell that it worked):** λ = 1 returns the round spectrum (S1 (ii)); at |k| = 1, ω₃/ω₁ = √5 (the SPEC's test).

**SPEC card:** space-spin SPEC card S5 holds it ('Freeze: after T1, its source I-sp-V was not read by the Pilot'); checked: agrees; this card adds the steps, and step 2 is the T1 the register owes, to be checked (T2) before the freeze.

## The eight checks

| Check | Result | Reason |
|---|---|---|
| 1 Questions answered | PASS | The register's 'source not read' is the source document I-sp-V of the squashed family, not an observation; the statement fixes the metric (the right circles scaled by λ). |
| 2 General | PASS | Every k and every λ > 0; |k| = 1 is the instance. |
| 3 On the chain | PASS | space-spin 3.9 (the roundness test); card S6's alternatives (audit). |
| 4 Not already proved | PASS | smf_dispersion is the Pilot's definition; the goal is open. |
| 5 Anchor | PASS | Mathematics; A2. |
| 6 Function card | PASS | SPEC S5 cited; steps added. |
| 7 A good chance it works | PASS | POSSIBLE: step 2 rests on R475's orthonormal-derivative form; size M. |
| 8 Not weaker, not one objection | PASS | No objection. |
