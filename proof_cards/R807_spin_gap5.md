# Proof card R807 `spin_gap5`

Written Sun Dec  6 16:43:05 PST 2026 by PRE-PROOF-GATE-W2 (the gate of `specs/PRE_PROOF_GATE.md`; the card stays with the proof: its pseudo code goes word for word into the theorem's docstring, and the proof follows its steps). Key SPIN-GAP5; source B #63.

- **Name:** `spin_gap5`
- **Root and file:** patterns root; the space-spin module
- **Inputs (hypotheses, labelled):**
  - a spin wave with modal data (every degree)
  - R275's completeness of the harmonics
- **Output (Lean-like):** the modal sum is the spin wave's action: zero spin energy gives zero action; nonzero action gives E_S > 0
- **Anchor:** mathematics
- **Pseudo code:**
  1. call R275 (completeness)
  2. GAP: S_a on modal data equals Saxis (the derivation)
  3. call Pilot.Closed.S_CHART_scalar (SpinScalar.lean:124) for the constant wave
  4. E_S >= 0 with equality iff every modal coefficient is zero (sum of squares)
- **Mathlib lemmas:** none named until stated
- **Test case:** Possible: after R275. Worked: the doublet returns the case on file
- **Gate verdict:** HOLD (POSSIBLE). Waits on: R275 (list B rows 1 to 33) and the derivation of the identification S_a = Saxis
- **Claim carried:** particle-gluon C3, C4 (the spin clause)
- **Changes:** first card (no earlier card on file for this row).
