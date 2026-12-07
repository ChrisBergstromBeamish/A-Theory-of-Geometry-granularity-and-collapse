# Proof card R754 `pair_share_even`

Written Sun Dec  6 16:43:05 PST 2026 by PRE-PROOF-GATE-W2 (the gate of `specs/PRE_PROOF_GATE.md`; the card stays with the proof: its pseudo code goes word for word into the theorem's docstring, and the proof follows its steps). Key SPIN-PAIR-BLOCK; source B #60.

- **Name:** `pair_share_even`
- **Root and file:** patterns root; the pattern-spin module (delta-spin/DeltaSpin/Harmonics.lean holds the named degrees)
- **Inputs (hypotheses, labelled):**
  - l; a projection pair {mu, -mu}; theta; alpha (every incident)
  - the degree-l harmonics (from R475, R275)
- **Output (Lean-like):** |B_{l,mu}(theta) alpha|^2 = P_{l,mu}(cos theta) |alpha|^2 with P_{l,mu} even; constant at l = 1
- **Anchor:** mathematics; the claim carries the readout premises (UNTRACED)
- **Pseudo code:**
  1. GAP: the degree-l harmonics and their completeness (R475, R275)
  2. the pair block under (z, w) -> (u z + v w, -v z + u w) (the method of Harmonics, Quintic)
  3. theta -> pi - theta exchanges mu and -mu: the share is even in cos theta
  4. instances: block_norm (l = 1), cubic_weights (3), quintic_weights (5)
- **Mathlib lemmas:** gap through R475: harmonics on S^3
- **Test case:** Possible: after R475, R275. Worked: degrees 1, 3, 5 return the statements on file
- **Gate verdict:** HOLD (POSSIBLE). Waits on: the author's word (held until all waves are built); then R475 and R275 (list B rows 1 to 33) and T1
- **Claim carried:** pattern-spin 3.8 (iii): the Delta++ yield is not one pure sector
- **Changes:** first card (no earlier card on file for this row).
