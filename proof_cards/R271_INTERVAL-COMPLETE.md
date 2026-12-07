# R271 INTERVAL-COMPLETE: the function card

Written by PRE-PROOF-GATE-W1, Sun Dec  6 16:54:34 PST 2026 (by `date`; the 2026 Laptop), from `reviews/MIN-CHAIN-BATCH-B.json` (verdict WRITE) and the gate `specs/PRE_PROOF_GATE.md`. One card per statement: a later run updates this file in place and says what changed. The prover and the Lean writer start FROM this card: its pseudo code goes, word for word, into the theorem's docstring above the statement, and the proof follows its steps; a step that cannot be followed is reported against the card (msg_1463).

**Gate verdict: REWRITE** (LIKELY).

**Split:** Part (b), every finite-energy datum beyond the C¹ core: HOLD (a2's energy domain, T1; Mathlib has no H¹).

**REWRITE, the form to write:** Write the general step as GEN-PARSEVAL: for every Q with IsSpectral and a linear D into an inner-product space with grad = ⟪D·, D·⟫ on the admitted profiles, Parseval for the modes (a) and for the normalised images D e_j/√λ_j, λ_j > 0, (b) give ModesComplete. Then the interval instance by sine_parseval and cosine_parseval (on file); the circle (R265), the twisted circle (R276) and R697 are substitutions.

- **Name:** modesComplete_of_parseval (GEN-PARSEVAL, general step) and interval_modes_complete (instance) (proposed)
- **Root and file:** ROOT-L; the placed holder of FreezeGeoDefs (docs/object-geometry/derive/FreezeGeoDefs.lean, frozen: QuadraticForm, IsSpectral, ModesComplete, IsMember, the constructors) (proposed: Patterns/Geometry/Members.lean); the target full_energy_transform_goal (Patterns/Finite/Targets.lean:31)
- **Inputs (hypotheses, labelled):**
  - GEN-PARSEVAL: Q : QuadraticForm 𝕜 K V with hS : Q.IsSpectral (MATH)
  - W an inner-product space over 𝕜 and D : (K → V) → W linear on Q.admitted with Q.grad φ ψ = ⟪D φ, D ψ⟫ for φ, ψ admitted (MATH: the factorisation every Form on file has: D the derivative; on S³ the orthonormal derivatives)
  - (a) ∀ φ admitted, HasSum (fun j => ‖Q.coord j φ‖²) (re (Q.pair φ φ)) (MATH)
  - (b) ∀ φ admitted, HasSum (fun j => if 0 < Q.eig j then ‖⟪D (Q.mode j), D φ⟫‖² / Q.eig j else 0) ‖D φ‖² (MATH)
  - instance: intervalForm b m coeff speed size with m, coeff, speed, size > 0, every finite-dimensional V, every orthonormal basis b (DEFINITION, frozen)
- **Output:** Q.ModesComplete; instance: (intervalForm b m coeff speed size hm hc hs hr turn).ModesComplete
- **Anchor:** Mathematics; K_Q and K_F (A2, registry 1.1 and 1.3).

## Pseudo code (numbered steps: include / call / step / GAP)

1. include FreezeGeoDefs (docs/object-geometry/derive/FreezeGeoDefs.lean, frozen: QuadraticForm, IsSpectral, ModesComplete, IsMember, the constructors).
2. GEN-PARSEVAL, l2: ModesComplete.l2 is hypothesis (a).
3. GEN-PARSEVAL, energy: for eig j > 0, ⟪D e_j, D φ⟫ = grad(e_j, φ) = eig_j·pair(e_j, φ) (the factorisation, then IsSpectral.eigen), so ‖⟪D e_j, D φ⟫‖²/eig_j = eig_j·‖coord_j φ‖²; for eig j = 0 both sides of the term are 0; so (b) is HasSum (eig_j·‖coord_j φ‖²) ‖Dφ‖² = re (grad φ φ): ModesComplete.energy.
4. instance (a): for φ admitted, each g_i = ⟪b_i, φ⟫ is continuous; call Pilot.MA.AuxP.sine_parseval (Pilot/MA/ProofsParseval.lean:127; statement Pilot.Leaf.MA.sine_parseval, Pilot/MA/Leaves.lean:33) at L = 1; rescale by m (intervalMeasure m = m·dy on [0, 1], coord = √(2m)·∫ g_i sin); sum over i (OrthonormalBasis.sum_inner_mul_inner, finite).
5. instance (b): D = deriv; each g_i′ is continuous with ∫₀¹ g_i′ = g_i 1 − g_i 0 = 0; call Pilot.MA.AuxP.cosine_parseval (ProofsParseval.lean:219; Leaves.lean:45) at L = 1; the coefficients match by intervalIntegral.integral_mul_deriv_eq_deriv_mul (Mathlib, MeasureTheory/Integral/IntervalIntegral/IntegrationByParts.lean:141): ∫₀¹ g′·cos((n+1)πy) = (n+1)π·∫₀¹ g·sin((n+1)πy), the end terms vanish since g 0 = g 1 = 0.
6. call GEN-PARSEVAL; IsMember then with R274's IsSpectral (card R274_MEMBER-INTERVAL.md).
7. GAP, part (b) of the row (not part of this card's statement): 'every finite-energy datum' beyond the C¹ core (a2's energy domain, T1); Mathlib has no H¹; the Mathlib-ready form is the energy-norm completion of the core, which a2 decides.

**Mathlib lemmas:** Found: intervalIntegral.integral_mul_deriv_eq_deriv_mul, OrthonormalBasis.sum_inner_mul_inner. On file and PROVED: Pilot.MA.AuxP.sine_parseval and cosine_parseval (the scalar Parseval work the audit planned to do from fourierBasis). Gap for the core: none.

**Test case (is it possible to do; how to tell that it worked):** Possible. A single mode gives one term (pair 1, energy ((n+1)π)²). Hypothesis (b) is needed: on the class below the conclusion fails with (b) dropped, and the general step must not be stated without it.

**SPEC card:** object-geometry SPEC c4 (ii′), (iii) names it (a GAP for T1); no card held pseudo code; written here against the frozen ModesComplete.

## The eight checks

| Check | Result | Reason |
|---|---|---|
| 1 Questions answered | PASS | For the core: pure mathematics. Part (b) waits on a2's energy domain (T1): HOLD for that part only. |
| 2 General | FAIL | As the audit words the general step ('for every member of the quadratic class whose eigenmodes form a Hilbert basis of L², every finite-energy datum is the energy-norm limit of its modal truncations') it is not true: IsSpectral.eigen fixes grad(e_j, ψ) only, so on an admitted set span{e_j} + ℝφ₀ the value grad(φ₀, φ₀) may be any number above Σ_j λ_j‖coord_j φ₀‖² with every hypothesis met, and the energy Parseval fails on that whole class. The general form to write is GEN-PARSEVAL above (the factorisation through D and hypothesis (b)); with it: PASS (every Q with the factorisation, every V, b and constant). |
| 3 On the chain | PASS | object-geometry 3.6 G-f, G-c on K_Q, K_F; space-flavour 2.2, n8; space-charge 2.2, 2.3, 3.2, 3.3; unit-electric-charge 3.1 (i) (audit). |
| 4 Not already proved | PASS | The scalar Parseval steps are on file and are called (sine_parseval, cosine_parseval); the statement in the class's encoding is not on file. No statement on file gives it: searched by name in the patterns and gemini roots (find_frag.py, find_decls.py in this run's work folder) and plan/FROZEN.json; the audit's ONE-LINE / ALREADY search re-confirmed. |
| 5 Anchor | PASS | Mathematics; A2. |
| 6 Function card | PASS | Written here; part (b) a named GAP. |
| 7 A good chance it works | PASS | LIKELY after the rewrite; size M to S (the Parseval work is on file). |
| 8 Not weaker, not one objection | PASS | It carries every constructor's membership on the core through one general step; part (b) is listed, not dropped. |
