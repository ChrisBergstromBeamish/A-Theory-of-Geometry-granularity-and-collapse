# Proof card R585 `rest_axes_transport`

Written Sun Dec  6 16:43:05 PST 2026 by PRE-PROOF-GATE-W2 (the gate of `specs/PRE_PROOF_GATE.md`; the card stays with the proof: its pseudo code goes word for word into the theorem's docstring, and the proof follows its steps). Key M3-REST-AXES; source B #49.

- **Name:** `rest_axes_transport`
- **Root and file:** patterns root; the attr-magnetism module
- **Inputs (hypotheses, labelled):**
  - C > 0; U a C^1 four-velocity path (U.U fixed)
  - e_i an orthonormal triad with U.e_i = 0
  - Omega_ij (every matrix)
  - GAP: the clock rates that differ over the laboratory (a2)
- **Output (Lean-like):** (i) de_i/dtau = (a.e_i/C^2) U + Omega_ij e_j keeps the triad's relations iff Omega is skew; (ii) the projected-generator transport keeps s.U = 0 and s.s = 1; the planar bend's rates are instances
- **Anchor:** mathematics
- **Pseudo code:**
  1. differentiate e_i.e_j and U.e_i along tau (HasDerivAt.inner); substitute the transport
  2. the relations are kept iff Omega_ij + Omega_ji = 0 (algebra)
  3. (ii) differentiate s.U and s.s; substitute the projected transport
  4. call row 50's conjunct (iv) (change_of_frame_every_direction, DeriveHandC4Statement.lean:61) for the composition of changes along different lines
  5. GAP: the a2 clause (clock rates that differ over the laboratory)
- **Mathlib lemmas:** found (standard): HasDerivAt.inner. Gap: none for (i), (ii)
- **Test case:** Possible: yes for (i), (ii). Worked: on a planar transverse bend the rates 1 + gamma(k - 1) and 1 - gamma + k gamma beta^2 come out by substitution (SPEC's toy: k = 0, beta = 0.6 gives -0.25, not load bearing)
- **Gate verdict:** HOLD (LIKELY). Waits on: the a2 clause (clock rates that differ over the laboratory): its statement and derivation. Ready now: (i), (ii) on every path may be written now (SPEC M3: 'Freeze: yes')
- **Claim carried:** attr-magnetism C4 (the axes that move with a packet; every k meets the frame relations)
- **Changes:** first card (no earlier card on file for this row).
