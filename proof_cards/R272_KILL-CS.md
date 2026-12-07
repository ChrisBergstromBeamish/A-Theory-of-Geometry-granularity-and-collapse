# R272 KILL-CS: the function card

Written by PRE-PROOF-GATE-W1, Sun Dec  6 16:54:34 PST 2026 (by `date`; the 2026 Laptop), from `reviews/MIN-CHAIN-BATCH-B.json` (verdict WRITE) and the gate `specs/PRE_PROOF_GATE.md`. One card per statement: a later run updates this file in place and says what changed. The prover and the Lean writer start FROM this card: its pseudo code goes, word for word, into the theorem's docstring above the statement, and the proof follows its steps; a step that cannot be followed is reported against the card (msg_1463).

**Gate verdict: GO** (LIKELY). Stated with the carrier's orthonormal derivatives as data, the Mathlib gap the audit named does not arise.

- **Name:** killing_integration_step (proposed)
- **Root and file:** ROOT-L; minimum-scale/MinimumScale/Killing.lean (proposed), beside DERIVE-ISPEED's c5-1 internal_readInside, which takes KILL-CS as its hypothesis hkill
- **Inputs (hypotheses, labelled):**
  - (K, μ) every measure space carrier; V a real or complex inner-product space of values (MATH)
  - A a finite index and D_a : (K → V) → (K → V), a ∈ A, the carrier's orthonormal derivatives, so that 𝔮(φ, φ) = ∫ Σ_a ‖D_a φ‖² dμ (DEFINITION: the isotropic class 𝔔_iso, FREEZE-GEO-DEFS 1.1 item 4; on the wider class 𝔔 the bound fails, CHECK-DERIVE-ISPEED K3)
  - the displacement's generator X̂ = Σ_a c_a D_a with Σ_a c_a(y)² ≤ M² at every y (MATH)
  - φ with each ‖D_a φ‖² integrable (MATH)
- **Output:** ∫ ‖Σ_a c_a • D_a φ‖² dμ ≤ M² · ∫ Σ_a ‖D_a φ‖² dμ
- **Anchor:** Mathematics; the Forms on file (A2).

## Pseudo code (numbered steps: include / call / step / GAP)

1. include the class's definitions (FreezeGeoDefs (docs/object-geometry/derive/FreezeGeoDefs.lean, frozen: QuadraticForm, IsSpectral, ModesComplete, IsMember, the constructors); for S³: hopf, sphereDensity, sphereMeasure).
2. step, at each point: ‖Σ_a c_a D_a φ‖ ≤ Σ_a |c_a|·‖D_a φ‖ ≤ (Σ_a c_a²)^(1/2)·(Σ_a ‖D_a φ‖²)^(1/2) (norm_sum_le; Finset.sum_mul_sq_le_sq_mul_sq, Mathlib, Algebra/Order/BigOperators/Ring/Finset.lean:171); squared: ≤ M²·Σ_a ‖D_a φ‖².
3. call integral_mono (with integrability of the right side) and integral_mul_left: the integrated bound.
4. step, the S³ instance: in Hopf coordinates the orthonormal derivatives are ∂η, (cos η)⁻¹∂α, (sin η)⁻¹∂β, and sphereDensity Φ Φ = Σ_a ‖D_a Φ‖² (unfold the frozen definition); a generator a∂η + b∂α + c∂β is Σ c_a D_a with c = (a, b·cos η, c·sin η), so Σ c_a² = |X̂|²; the frozen sphereMeasure is the volume. The interval and the circles: one derivative, c the displacement's speed.
5. then c5-1 (internal_readInside, scratch, DERIVE-ISPEED section 12) takes this as hkill: with ‖𝒳e_j‖² = n_j²‖e_j‖² and 𝔮(e_j, e_j) = λ_j‖e_j‖², killing_bound (scratch) gives n_j² ≤ M²λ_j.

**Mathlib lemmas:** Found: Finset.sum_mul_sq_le_sq_mul_sq, norm_sum_le, integral_mono, integral_mul_left. Gap: none in this form. The audit's gap (no gradient or Riemannian volume on S³ in Mathlib) is met by the frozen Hopf-coordinate definitions (sphereDensity, sphereMeasure): no manifold theory is needed.

**Test case (is it possible to do; how to tell that it worked):** Possible. On the circle with D = d/dθ and c = 1 it is an equality (DERIVE-ISPEED 5.1); on S³ along the axial turn |∂α| = cos η ≤ 1 gives M = 1.

**SPEC card:** No SPEC card; DERIVE-ISPEED 5.1 holds the hand step; followed here.

## The eight checks

| Check | Result | Reason |
|---|---|---|
| 1 Questions answered | PASS | Pure mathematics. |
| 2 General | PASS | Every measure-space carrier with orthonormal derivatives, every generator, every φ: every compact Riemannian carrier once its orthonormal derivatives are written, which every Form on file supplies. The circle alone is an instance and is not written alone. |
| 3 On the chain | PASS | object-granularity 3.8 (iii): c5-1's hypothesis carried in Lean (audit). |
| 4 Not already proved | PASS | No statement on file gives it: searched by name in the patterns and gemini roots (find_frag.py, find_decls.py in this run's work folder) and plan/FROZEN.json; the audit's ONE-LINE / ALREADY search re-confirmed. |
| 5 Anchor | PASS | Mathematics; A2. |
| 6 Function card | PASS | Written here. |
| 7 A good chance it works | PASS | LIKELY; size L to S in this form. |
| 8 Not weaker, not one objection | PASS | It covers the circle's equality and the sphere; no objection. |
