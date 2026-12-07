# Proof card R771 `census_on_admitted_image`

Written Sun Dec  6 16:43:05 PST 2026 by PRE-PROOF-GATE-W2 (the gate of `specs/PRE_PROOF_GATE.md`; the card stays with the proof: its pseudo code goes word for word into the theorem's docstring, and the proof follows its steps). Key INERTIA-C2; source B #61.

- **Name:** `census_on_admitted_image`
- **Root and file:** patterns root; the pattern-inertia module
- **Inputs (hypotheses, labelled):**
  - c1's images (R501)
  - the census readings (edition 5, full precision)
  - I-store (UNTRACED)
  - nu_I > 0 free
- **Output (Lean-like):** the set N of nu_I at which every reading meets the image, written exactly (on the common phase (0, min_r hi_r/s]); N nonempty
- **Anchor:** the census (OBSERVED); mathematics
- **Pseudo code:**
  1. call c1 (R501) for the images
  2. each reading gives an interval of nu_I; N is their finite intersection (Set.iInter over a Finset)
  3. N nonempty: exhibit min_r hi_r/s
  4. GAP: N's exact form on the time return (T1)
- **Mathlib lemmas:** none beyond intervals and finite intersections
- **Test case:** Possible: after c1. Worked: 'the exact data will be provided with the output of lean proof census_on_admitted_image.'
- **Gate verdict:** HOLD (POSSIBLE). Waits on: c1 (R501, INERTIA-ADMITTED) and T1 for N's exact form on the time return
- **Claim carried:** pattern-inertia C6; particle-higgs C10
- **Changes:** first card (no earlier card on file for this row).
