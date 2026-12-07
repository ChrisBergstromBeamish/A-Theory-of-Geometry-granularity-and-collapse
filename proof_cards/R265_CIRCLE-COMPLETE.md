# R265 CIRCLE-COMPLETE: the function card

Written by PRE-PROOF-GATE-W1, Sun Dec  6 16:54:34 PST 2026 (by `date`; the 2026 Laptop), from `reviews/MIN-CHAIN-BATCH-B.json` (verdict WRITE) and the gate `specs/PRE_PROOF_GATE.md`. One card per statement: a later run updates this file in place and says what changed. The prover and the Lean writer start FROM this card: its pseudo code goes, word for word, into the theorem's docstring above the statement, and the proof follows its steps; a step that cannot be followed is reported against the card (msg_1463).

**Gate verdict: GO** (LIKELY). Order: after R271's GEN-PARSEVAL.

**Split:** Part (b), the energy domain beyond the C¹ core: HOLD (a2's definition, T1; Mathlib has no H¹).

- **Name:** circle_modes_complete (proposed)
- **Root and file:** ROOT-L; the placed holder of FreezeGeoDefs (docs/object-geometry/derive/FreezeGeoDefs.lean, frozen: QuadraticForm, IsSpectral, ModesComplete, IsMember, the constructors) (proposed: Patterns/Geometry/Members.lean)
- **Inputs (hypotheses, labelled):**
  - V a finite-dimensional real inner-product space; b : OrthonormalBasis ι ℝ V (MATH)
  - coeff, speed, size > 0 and any phase θ₀ (MATH; the Form's constants, selected by P1 to P3, UNTRACED, carried by the constructor and not used by the proof)
  - the periodic circle: circleForm b false coeff speed size θ₀ hc hs hr turn (DEFINITION, frozen)
- **Output:** (circleForm b false coeff speed size θ₀ hc hs hr turn).ModesComplete
- **Anchor:** Mathematics; the periodic circle Forms K_I, K_G, K_E (A2, registry 1.5 to 1.7).

## Pseudo code (numbered steps: include / call / step / GAP)

1. include FreezeGeoDefs (docs/object-geometry/derive/FreezeGeoDefs.lean, frozen: QuadraticForm, IsSpectral, ModesComplete, IsMember, the constructors).
2. call GEN-PARSEVAL (R271's general step as rewritten; card R271_INTERVAL-COMPLETE.md) with D = deriv into L²(circleMeasure; V). It needs (a) Parseval for the modes and (b) Parseval for D e_j/√λ_j.
3. step (a): for φ admitted and each i, g_i(θ) = ⟪b_i, φ θ⟫ is C¹, 2π-periodic and of mean zero. call hasSum_sq_fourierCoeffOn (Mathlib, Analysis/Fourier/AddCircle.lean:457) on [0, 2π] for g_i as a complex function; the n = 0 term is zero (mean zero); for real g_i, |c_n|² + |c_(−n)|² equals the sum of the squared coordinates on √2 cos(n(θ − θ₀)) and √2 sin(n(θ − θ₀)) (the phase θ₀ turns the pair: cos² + sin² = 1); move the ℤ-indexed sum to ℕ as Pilot.MA.AuxP.parseval_transfer does (Pilot/MA/ProofsParseval.lean:87).
4. step (b): call fourierCoeffOn_of_hasDerivAt (Mathlib, AddCircle.lean:604) with g_i(2π) = g_i(0): the coefficients of g_i′ are i·n·c_n; call hasSum_sq_fourierCoeffOn on g_i′ (continuous; its mean is g_i(2π) − g_i(0) = 0): Σ n²·(...) = ∫|g_i′|² dθ/2π.
5. step: sum over i (finite; b orthonormal): OrthonormalBasis.sum_inner_mul_inner (Mathlib) gives ‖v‖² = Σ_i ⟪b_i, v⟫².
6. conclude ModesComplete.l2 and ModesComplete.energy through GEN-PARSEVAL.
7. GAP, part (b) of the row (not part of this card's statement): the energy domain beyond the C¹ core, 'every finite-energy datum' (a2's definition; T1). Mathlib has no Sobolev space H¹; the Mathlib-ready form is the energy-norm completion of the core, which a2 decides.

**Mathlib lemmas:** Found: hasSum_sq_fourierCoeffOn, fourierCoeffOn_of_hasDerivAt, OrthonormalBasis.sum_inner_mul_inner. On file: Pilot.MA.AuxP.parseval_transfer. Gap for the core: none.

**Test case (is it possible to do; how to tell that it worked):** Possible. A single mode φ = √2 cos(m(θ − θ₀))·b_i gives one term, equal to pair φ φ = 1, and the energy sum m². Worked when the frozen IsMember of circleForm follows with R273's IsSpectral.

**SPEC card:** object-geometry SPEC names it as c6 (iii′), (v) (a GAP for T1); no card holds pseudo code; written here and checked against the frozen ModesComplete (on the admitted C¹ core).

## The eight checks

| Check | Result | Reason |
|---|---|---|
| 1 Questions answered | PASS | For the statement on the core: pure mathematics. Part (b) (every finite-energy datum) waits on a2's energy domain (a derivation, T1): HOLD for that part only. |
| 2 General | PASS | Every V, every orthonormal basis, every constant, every phase. |
| 3 On the chain | PASS | object-geometry 3.6 G-f′ membership and G-c on K_I, K_G, K_E; space-inertia C2 (v) (audit). |
| 4 Not already proved | PASS | No statement on file gives it: searched by name in the patterns and gemini roots (find_frag.py, find_decls.py in this run's work folder) and plan/FROZEN.json; the audit's ONE-LINE / ALREADY search re-confirmed. The Pilot's sine and cosine Parseval are on [0, L], not the periodic system. |
| 5 Anchor | PASS | Mathematics; K_I, K_G, K_E (A2). |
| 6 Function card | PASS | Written here; part (b) a named GAP. |
| 7 A good chance it works | PASS | LIKELY for the core (after R271's GEN-PARSEVAL). |
| 8 Not weaker, not one objection | PASS | Carries the membership the page claims on the core; part (b) is listed, not dropped. |
