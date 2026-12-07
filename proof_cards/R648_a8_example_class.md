# Proof card R648 `a8_example_class`

Written Sun Dec  6 16:43:05 PST 2026 by PRE-PROOF-GATE-W2 (the gate of `specs/PRE_PROOF_GATE.md`; the card stays with the proof: its pseudo code goes word for word into the theorem's docstring, and the proof follows its steps). Key A8-EXAMPLE; source B #56.

- **Name:** `a8_example_class`
- **Root and file:** patterns root; the collapse-minimum-step module
- **Inputs (hypotheses, labelled):**
  - an atom of share p0 at (0, omega0)
  - a rotation-invariant measure of wave vectors whose transform takes its least value m1 < 0 on one sphere |x| = r1 only (hypothesis)
  - frequencies symmetric about omega0 on [0, 2 omega0], transform in [0, 1], equal to 1 at t = 0 only
  - p0 + (1 - p0) m1 > 0
- **Output (Lean-like):** at eta* = p0 + (1 - p0) m1 the passing set is the sphere {(x, 0) : |x| = r1}: every passing step has one combined length; and the class is not empty
- **Anchor:** mathematics
- **Pseudo code:**
  1. the pairing factors: |A(x, t)| from the two transforms (definition of the pairing, MinimumScale/Pairing.lean:54)
  2. |A| <= eta* only where the space transform is m1 and the time transform is 1: on the sphere at t = 0
  3. GAP (existence of a member): the transform of the sphere measure (sin(k r)/(k r) in three coordinates), or of another compactly supported rotation-invariant measure
- **Mathlib lemmas:** found in part: Measure.toSphere (polar coordinates); gap: the transform of a measure on a sphere; size L
- **Test case:** Possible: the class statement yes; a member after the gap. Worked: by hand (CHECK-DERIVE-GC)
- **Gate verdict:** HOLD (BLOCKED). Waits on: Mathlib gap: the transform of a measure on a sphere (for one member of the class). Ready now: the class statement, with the transform's property carried as a hypothesis on the measure
- **Claim carried:** collapse-minimum-step 3.6 GC-2: the other side of the equivalence met by a whole class
- **Changes:** first card (no earlier card on file for this row).
