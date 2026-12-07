# Proof card R849 `still_amount_over_every_closed_surface`

Written Sun Dec  6 16:43:05 PST 2026 by PRE-PROOF-GATE-W2 (the gate of `specs/PRE_PROOF_GATE.md`; the card stays with the proof: its pseudo code goes word for word into the theorem's docstring, and the proof follows its steps). Key GO-3; source A (gr root).

- **Name:** `still_amount_over_every_closed_surface`
- **Root and file:** gr root, Proofs/General/StillSolutions.lean (beside still_solution_amount_over_clock :373)
- **Inputs (hypotheses, labelled):**
  - D : StillArrangement C f h U (the class)
  - K, the source, of bounded extent; hE: his equation for empty space outside K (IMPORT, comparison side)
  - hN: (N), the totals at infinite distance (OBSERVED)
  - a bounded region V with a piecewise smooth boundary holding K
  - hDiv: the divergence theorem on V and on the region between the boundary of V and a box (named hypothesis until gr-compared-einsteins-definition c1)
- **Output (Lean-like):** the readings over the boundary of V equal those over any box around K, and every observer on a platform holds M/f: fp * amountRead V fp = M
- **Anchor:** (N) OBSERVED; mathematics; the comparison side's equation (IMPORT) is the object tested
- **Pseudo code:**
  1. include Proofs/General/StillSolutions.lean
  2. call laplacian_divergence_form (as in still_solution_amount_over_clock): the Laplacian of the clock rate on the rulers vanishes outside K
  3. GAP (or hDiv): the divergence theorem on the region between the boundary of V and a box B around V: the two surface totals agree
  4. call still_solution_amount_over_clock (:373) on B: fp * amountReadBox = M
  5. combine
- **Mathlib lemmas:** found: integral_divergence_of_hasFDerivAt_off_countable (boxes). Gap: the divergence theorem on a region with a piecewise smooth boundary, with its surface measure; size L
- **Test case:** Possible: in the conditional form now; unconditionally after the gap. Worked: the box form and Schwarzschild's exterior (Instances/Schwarzschild.lean) as instances
- **Gate verdict:** HOLD (BLOCKED). Waits on: Mathlib gap: the divergence theorem on a region bounded by a closed surface (held by gr-compared-einsteins-definition c1). Ready now: the conditional form of SPEC gr-definition c1, with the divergence theorem on the region as a named hypothesis; it carries 3.5 (iv) with that hypothesis named until gr-compared-einsteins-definition c1 is proved
- **Claim carried:** gr-compared-our-definition C4 (3.4), and through it C5 and C6 (a); Document 3, 3.5 (iv)
- **Changes:** first card (no earlier card on file for this row).
