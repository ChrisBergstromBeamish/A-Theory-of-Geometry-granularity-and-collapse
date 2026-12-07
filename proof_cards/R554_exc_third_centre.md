# Proof card R554 `exc_third_centre`

Written Sun Dec  6 16:43:05 PST 2026 by PRE-PROOF-GATE-W2 (the gate of `specs/PRE_PROOF_GATE.md`; the card stays with the proof: its pseudo code goes word for word into the theorem's docstring, and the proof follows its steps). Key EXC-THIRD-CENTRE; source B #43.

- **Name:** `exc_third_centre`
- **Root and file:** patterns root; the attr-exclusion module
- **Inputs (hypotheses, labelled):**
  - j (every spin)
  - GAP: the second orbital family about a third centre, as the derivation defines it
- **Output (Lean-like):** rotation-invariant pair waves occur with both full-exchange signs (for every j)
- **Anchor:** mathematics
- **Pseudo code:**
  1. GAP: the statement (the class of the two orbital families and the rotation action)
  2. construct, for each sign, one rotation-invariant pair wave from the two families (the general class, not one member)
  3. compute the full exchange on each: one +1, one -1
- **Mathlib lemmas:** none named until stated
- **Test case:** Possible: to be decided once stated. Worked: both signs exhibited for every j
- **Gate verdict:** HOLD (POSSIBLE). Waits on: the statement (derivation T1): the class of a second orbital family about a third centre
- **Claim carried:** attr-exclusion C3, its boundary (the isolated-pair hypothesis)
- **Changes:** first card (no earlier card on file for this row).
