# Proof card R723 `route_b_counter`

Written Sun Dec  6 16:43:05 PST 2026 by PRE-PROOF-GATE-W2 (the gate of `specs/PRE_PROOF_GATE.md`; the card stays with the proof: its pseudo code goes word for word into the theorem's docstring, and the proof follows its steps). Key ROUTE-B-COUNTER; source B #57.

- **Name:** `route_b_counter`
- **Root and file:** patterns root; quarks/Quarks/Down module
- **Inputs (hypotheses, labelled):**
  - N >= 3; an H-ADD family with readings 2, 1, 0, -1 at four consecutive positions
  - NUCLEON-ADD: 2u + d = 1
- **Output (Lean-like):** its q_d, and which members NUCLEON-ADD keeps (to be stated by T1)
- **Anchor:** mathematics
- **Pseudo code:**
  1. GAP: the class's q_d and the kept members, from the derivation
  2. then: solve family_inverse_goal's equations for every N (algebra) and test 2u + d = 1
  3. instances: five_member_upper, five_member_lower, five_member_keeps_rows, extensions_against_nucleon
- **Mathlib lemmas:** none named until stated
- **Test case:** Possible: yes once stated. Worked: the four witnesses on file come out as instances
- **Gate verdict:** HOLD (POSSIBLE). Waits on: the derivation T1 of the whole class and of which members NUCLEON-ADD keeps
- **Claim carried:** quark-down C2 / 3.3 DN-COVER over the whole class
- **Changes:** first card (no earlier card on file for this row).
