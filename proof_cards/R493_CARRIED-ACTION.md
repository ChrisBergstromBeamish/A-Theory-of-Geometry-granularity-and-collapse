# R493 CARRIED-ACTION: the function card

Written by PRE-PROOF-GATE-W1, Sun Dec  6 16:54:34 PST 2026 (by `date`; the 2026 Laptop), from `reviews/MIN-CHAIN-BATCH-B.json` (verdict WRITE) and the gate `specs/PRE_PROOF_GATE.md`. One card per statement: a later run updates this file in place and says what changed. The prover and the Lean writer start FROM this card: its pseudo code goes, word for word, into the theorem's docstring above the statement, and the proof follows its steps; a step that cannot be followed is reported against the card (msg_1463).

**Gate verdict: GO** (LIKELY).

- **Name:** carried_action_substitution (space-flavour SPEC c4)
- **Root and file:** ROOT-L; Patterns/Analysis/Flavour.lean, beside CarriedAction (Patterns/Analysis/Flavour.lean:381)
- **Inputs (hypotheses, labelled):**
  - g : ℝ → ℝ with 0 < g V and g of class C¹ on |V| < c (MATH; the clock ratio dτ_F/dt, the structure's g)
  - a motion V : ℝ → ℝ, continuous, with |V t| < c (MATH)
  - τ(t) := ∫ from t₀ to t of g(V s) ds (DEFINITION: dτ_F = g dt)
  - the wave's data on the flavour clock, T_τ(τ) = ∫ u_τ² dμ and G(τ) = ∫ u_ξ² dμ, continuous; on the laboratory clock u_t(t) = g(V t)·u_τ(τ t) (DEFINITION: u_τ = u_t/g)
- **Output:** (I/2)∫ from τ t₀ to τ t₁ of (T_τ − v²G) dτ = ∫ from t₀ to t₁ of (I/2)(T_t(t)/g(V t) − g(V t)·v²·G(τ t)) dt, with T_t(t) = g(V t)²·T_τ(τ t); at g = 1 it is S_F
- **Anchor:** Mathematics; K_F (A2, registry 1.3); the laboratory clock (A1).

## Pseudo code (numbered steps: include / call / step / GAP)

1. include Patterns/Analysis/Flavour.lean (CarriedAction; lagrangian, Patterns/Analysis/Flavour.lean:396).
2. step: τ′ = g ∘ V (intervalIntegral.integral_hasDerivAt_right, continuity of g ∘ V).
3. call intervalIntegral.integral_comp_mul_deriv (Mathlib, IntegrationByParts.lean:511): ∫ from t₀ to t₁ of (f ∘ τ)·τ′ = ∫ from τ t₀ to τ t₁ of f.
4. step: pointwise, (T_τ(τ t) − v²G(τ t))·g = T_t/g − g·v²·G (field_simp, g ≠ 0).
5. at g = 1: τ t = t − t₀, the identity is S_F.
6. rewrite CarriedAction.lagrangian's docstring: it rests on carried_action_substitution.

**Mathlib lemmas:** Found: intervalIntegral.integral_comp_mul_deriv, intervalIntegral.integral_hasDerivAt_right. Gap: none.

**Test case (is it possible to do; how to tell that it worked):** g = 1 returns S_F (the SPEC's test).

**SPEC card:** space-flavour SPEC card c4 cited; agrees; steps added.

## The eight checks

| Check | Result | Reason |
|---|---|---|
| 1 Questions answered | PASS | MX-P05 (IMPORT) and MX-P06 (UNTRACED) are premises of the carried branch's use, not of this change of variables. |
| 2 General | PASS | Every g > 0 of class C¹, every motion. |
| 3 On the chain | PASS | space-flavour 2.11, 3.11 (iii) (audit). |
| 4 Not already proved | PASS | CarriedAction.lagrangian is a definition on file. |
| 5 Anchor | PASS | Mathematics; A2, A1. |
| 6 Function card | PASS | SPEC c4 cited. |
| 7 A good chance it works | PASS | LIKELY; size S. |
| 8 Not weaker, not one objection | PASS | No objection. |
