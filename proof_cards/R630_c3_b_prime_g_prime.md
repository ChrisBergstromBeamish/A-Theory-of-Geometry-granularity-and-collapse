# Proof card R630 `c3_b_prime_g_prime`

Written Sun Dec  6 16:43:05 PST 2026 by PRE-PROOF-GATE-W2 (the gate of `specs/PRE_PROOF_GATE.md`; the card stays with the proof: its pseudo code goes word for word into the theorem's docstring, and the proof follows its steps). Key AOE-C3-BG; source B #53.

- **Name:** `c3_b_prime_g_prime`
- **Root and file:** patterns root; Patterns/Round2/AttrAmountOfEnergy.lean (C3's module)
- **Inputs (hypotheses, labelled):**
  - (b'): L0_i, D_i, w_i, k_i V != 0
  - (g'): e, kv : iota -> R; q0 : R
- **Output (Lean-like):** (b') HasFDerivAt L0_i D_i w_i -> HasFDerivAt (fun y => k_i V * L0_i ((1/k_i V) . y)) D_i ydot_i; (g') (forall i, e i < 0 -> kv i = q0) -> (forall i, 0 <= e i -> kv i <= q0) -> sum e kv = (sum e) q0 -> forall i, 0 < e i -> kv i = q0
- **Anchor:** mathematics
- **Pseudo code:**
  1. (b') call HasFDerivAt.comp (Analysis/Calculus/FDeriv/Comp.lean:103) with the linear map y -> (1/k_i V) . y; then k_i V * D_i((1/k_i V) . h) = D_i h by ContinuousLinearMap.map_smul
  2. (g') call (g) (signed_one_sided, scratch of DERIVE-ENERGY-C3) at fun i => 2*q0 - kv i; rewrite each hypothesis and the conclusion (linarith, Finset.sum_sub_distrib, Finset.mul_sum)
- **Mathlib lemmas:** found: HasFDerivAt.comp (FDeriv/Comp.lean:103). Gap: none
- **Test case:** Possible: yes. Worked: two lines each; (g') returns (g)'s side reversed
- **Gate verdict:** REWRITE (LIKELY). Form to write: No new proof: (g') := (g) applied to kv' = 2 q0 - kv (one line, once (g) is placed); (b') := one HasFDerivAt.comp step at its place of use (or one line in C3's freeze).
- **Claim carried:** attr-amount-of-energy C3 (the energy step; (g) on its other side)
- **Changes:** first card (no earlier card on file for this row).
