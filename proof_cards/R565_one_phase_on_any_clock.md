# Proof card R565 `one_phase_on_any_clock`

Written Sun Dec  6 16:43:05 PST 2026 by PRE-PROOF-GATE-W2 (the gate of `specs/PRE_PROOF_GATE.md`; the card stays with the proof: its pseudo code goes word for word into the theorem's docstring, and the proof follows its steps). Key ONE-PHASE-ANY-CLOCK; source C (general form).

- **Name:** `one_phase_on_any_clock`
- **Root and file:** patterns root, the attr-handedness module; draft docs/general-batch-3/codex_draft/GeneralBatch3.lean:450 (Fin 2)
- **Inputs (hypotheses, labelled):**
  - iota : Type (every number of components)
  - q : R -> R, Continuous q
  - omega : R; u0 : iota -> C; u : R -> iota -> C
- **Output (Lean-like):** (u 0 = u0 /\ forall t j, HasDerivAt (fun x => u x j) (-I * omega * q t * u t j) t) <-> forall t, u t = exp(-I * omega * integral_0^t q) . u0
- **Anchor:** mathematics
- **Pseudo code:**
  1. include docs/general-batch-3/codex_draft/GeneralBatch3.lean (one_phase_on_any_clock :450)
  2. replace Fin 2 by iota in the statement; the proof unchanged
  3. (->) a(x) := I omega integral_0^x q; HasDerivAt (exp(a) * u_j) 0 (Continuous.integral_hasStrictDerivAt, cexp, mul); constant by is_const_of_deriv_eq_zero (MeanValue.lean:779); evaluate at 0; funext j
  4. (<-) differentiate exp(-a) u0_j
- **Mathlib lemmas:** found: is_const_of_deriv_eq_zero (MeanValue.lean:779); the draft's lemmas compile. Gap: none
- **Test case:** Possible: yes. Worked: iota = Fin 2 returns the doublet's statement in one line; q = f/gamma (E4) and f = 1 the page
- **Gate verdict:** GO (LIKELY)
- **Claim carried:** attr-handedness C3 (one phase on every continuous clock, both directions)
- **Changes:** first card (no earlier card on file for this row).
