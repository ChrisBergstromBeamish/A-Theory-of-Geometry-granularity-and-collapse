# R273 MEMBER-CIRCLE: the function card

Written by PRE-PROOF-GATE-W1, Sun Dec  6 16:54:34 PST 2026 (by `date`; the 2026 Laptop), from `reviews/MIN-CHAIN-BATCH-B.json` (verdict WRITE) and the gate `specs/PRE_PROOF_GATE.md`. One card per statement: a later run updates this file in place and says what changed. The prover and the Lean writer start FROM this card: its pseudo code goes, word for word, into the theorem's docstring above the statement, and the proof follows its steps; a step that cannot be followed is reported against the card (msg_1463).

**Gate verdict: GO** (LIKELY). Order: after R265.

- **Name:** circle_isMember (proposed); the Pilot's closed goal inertia_modal_identification_goal_closed (Pilot/MA/Closures.lean:186) becomes its K_I instance
- **Root and file:** ROOT-L; the same file as R265
- **Inputs (hypotheses, labelled):**
  - as R265: V, b, coeff, speed, size > 0, any θ₀ (MATH; constants UNTRACED as selected, not used by the proof)
  - circleForm b false ... (DEFINITION, frozen)
- **Output:** (circleForm b false coeff speed size θ₀ hc hs hr turn).IsMember
- **Anchor:** Mathematics; K_I, K_G, K_E (A2, registry 1.5 to 1.7).

## Pseudo code (numbered steps: include / call / step / GAP)

1. include FreezeGeoDefs (docs/object-geometry/derive/FreezeGeoDefs.lean, frozen: QuadraticForm, IsSpectral, ModesComplete, IsMember, the constructors).
2. memL2: an admitted φ is C¹ and 2π-periodic, so bounded on (0, 2π]; MemLp 2 on the finite circleMeasure (Mathlib: MeasureTheory.MemLp of a bounded measurable function on a finite measure; IsFiniteMeasure circleMeasure is on file).
3. grad_add, grad_smul: linearity of deriv and of the integral (deriv_add, integral_add; C¹ gives integrability on the finite measure).
4. mode_mem: √2·cos(m(θ − θ₀))·b_i and √2·sin(m(θ − θ₀))·b_i are smooth, 2π-periodic (m = n + 1 whole) and of mean zero.
5. normed, orthogonal: call profile_normalization (Patterns/Analysis/Spectra.lean:582) and profiles_orthogonal (Spectra.lean:613) at the phase θ₀ ('c6 at any phase'), with b orthonormal for the V factor.
6. eigen: for ψ admitted, ∫⟨mode′, ψ′⟩ dθ/2π = −∫⟨mode″, ψ⟩ dθ/2π (intervalIntegral.integral_mul_deriv_eq_deriv_mul on [0, 2π]; the end terms cancel by periodicity), and mode″ = −m²·mode: call periodic_spectrum (Spectra.lean:244).
7. ModesComplete: call R265 (card R265_CIRCLE-COMPLETE.md).
8. IsMember := ⟨IsSpectral, ModesComplete⟩.

**Mathlib lemmas:** Found: intervalIntegral.integral_mul_deriv_eq_deriv_mul, deriv_add, integral_add; the MemLp lemma for bounded functions on a finite measure (name to confirm at writing: Mathlib renamed Memℒp to MemLp). Gap: none.

**Test case (is it possible to do; how to tell that it worked):** Possible; it elaborates; the inertia instance gives the content of inertia_modal_identification_goal_closed.

**SPEC card:** No SPEC card; the register: 'Restating periodic_spectrum, profile_normalization, profiles_orthogonal and c6 at any phase in the class's encoding'. a2's derivation is that restatement, which these steps carry.

## The eight checks

| Check | Result | Reason |
|---|---|---|
| 1 Questions answered | PASS | No question waits; a2 is the restatement this card writes out. |
| 2 General | PASS | Every V, b, constant and phase. |
| 3 On the chain | PASS | object-geometry 2.5, 3.5; space-charge-coupling 2.2 (audit). |
| 4 Not already proved | PASS | The scalar facts on file are called; the statement in the class's encoding is not on file. |
| 5 Anchor | PASS | Mathematics; A2. |
| 6 Function card | PASS | Written here. |
| 7 A good chance it works | PASS | LIKELY; size S. |
| 8 Not weaker, not one objection | PASS | Carries the membership claimed; no objection. |
