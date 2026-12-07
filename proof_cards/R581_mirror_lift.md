# Proof card R581 `mirror_lift`

Written Sun Dec  6 16:43:05 PST 2026 by PRE-PROOF-GATE-W2 (the gate of `specs/PRE_PROOF_GATE.md`; the card stays with the proof: its pseudo code goes word for word into the theorem's docstring, and the proof follows its steps). Key MIRROR-LIFT; source B #47.

- **Name:** `mirror_lift`
- **Root and file:** patterns root; the attr-handedness module
- **Inputs (hypotheses, labelled):**
  - a group G (the spin space's turns) acting on itself by left rotations
  - phi : G -> G with phi(g U) = g phi(U) for every g, U (the lift commutes with left rotations)
  - P13: the physical mirror is this lift (UNTRACED, named hypothesis)
- **Output (Lean-like):** phi U = U * phi 1 for every U (so the lift is U -> U w and keeps the winding); the physical mirror's lift gives S' = (det R) R S
- **Anchor:** mathematics; the claim carries P13 (UNTRACED)
- **Pseudo code:**
  1. GAP: the definitions from the derivation (turn, lift, winding, the readings S)
  2. phi U = phi (U * 1) = U * phi 1 (the hypothesis at g = U, U = 1; mul_one)
  3. U -> U w is homotopic to the identity within the lifts: the winding is kept (as the derivation defines the winding)
  4. S' = (det R) R S: algebra on the spin space's definitions
- **Mathlib lemmas:** none needed beyond group algebra
- **Test case:** Possible: yes once stated. Worked: recomputed by the earlier page's check (register); the identity lift gives S' = S
- **Gate verdict:** HOLD (LIKELY). Waits on: the derivation T1 (the statement's definitions; the earlier page is a HINT until rebuilt)
- **Claim carried:** attr-handedness C2 (both projections in the kept winding; P13's content)
- **Changes:** first card (no earlier card on file for this row).
