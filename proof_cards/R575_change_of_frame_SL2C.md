# Proof card R575 `change_of_frame_SL2C`

Written Sun Dec  6 16:43:05 PST 2026 by PRE-PROOF-GATE-W2 (the gate of `specs/PRE_PROOF_GATE.md`; the card stays with the proof: its pseudo code goes word for word into the theorem's docstring, and the proof follows its steps). Key SL2C-CHANGE; source B #46.

- **Name:** `change_of_frame_SL2C`
- **Root and file:** patterns root; draft docs/attr-handedness/derive/scripts_c4/DeriveHandC4Statement.lean:134
- **Inputs (hypotheses, labelled):**
  - C > 0, kappa = 1/C^2
  - X = C t 1 + x.sigma (three distance coordinates, the allowed case)
  - A : SL(2, C)
- **Output (Lean-like):** the changes of determinant one act as X -> A X A^dagger, each by exactly +-A, composing as the matrices multiply; every A in SL(2,C) acts so as a change
- **Anchor:** mathematics
- **Pseudo code:**
  1. include docs/attr-handedness/derive/scripts_c4/DeriveHandC4Statement.lean
  2. every A acts as a change: det(A X A^dagger) = det A det X conj(det A) = det X (Matrix.det_mul, Matrix.det_conjTranspose), and det X = C^2 t^2 - |x|^2: the change keeps the interval
  3. composition: (AB) X (AB)^dagger = A (B X B^dagger) A^dagger
  4. GAP: every change of determinant one (orthochronous) is of this form, and A is fixed up to sign (the cover)
- **Mathlib lemmas:** found: Matrix.det_mul (LinearAlgebra/Matrix/Determinant/Basic.lean:140), Matrix.det_conjTranspose (:355). Gap: the cover of the changes by SL(2,C) (and of SO(3) by SU(2)); size L
- **Test case:** Possible: half now, half after the gap. Worked: checked exactly and at 80 digits (register); row 50 gives the every-direction form
- **Gate verdict:** HOLD (BLOCKED). Waits on: Mathlib gap: the cover of the changes of determinant one by SL(2,C) (SO(3) by SU(2)). Ready now: the direction 'every A in SL(2,C) acts as a change' may be written now (one line from Matrix.det_mul)
- **Claim carried:** attr-handedness C4 (b); the reading of C3's brackets and of P -> A P A^dagger
- **Changes:** first card (no earlier card on file for this row).
