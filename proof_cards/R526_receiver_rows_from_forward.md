# Proof card R526 `receiver_rows_from_forward`

Written Sun Dec  6 16:43:05 PST 2026 by PRE-PROOF-GATE-W2 (the gate of `specs/PRE_PROOF_GATE.md`; the card stays with the proof: its pseudo code goes word for word into the theorem's docstring, and the proof follows its steps). Key RECEIVER-ROWS; source B #39.

- **Name:** `receiver_rows_from_forward`
- **Root and file:** patterns root; proposal: beside Patterns/Finite/Ranks.lean (ecDesign :208)
- **Inputs (hypotheses, labelled):**
  - the five forward equations: C = 2 pi R_E; omega_n = n c_E/R_E; H_E = kappa_E omega_n^2 A^2/2; Delta z = 2 pi/eta; F_z(0) = -g q q_s lam C eta (hypotheses)
  - every constant nonzero (the class)
- **Output (Lean-like):** (i) the matrix of dlog reading/dlog constant equals ecDesign, det 1, rank 5; (ii) R_E = C/(2 pi), c_E = R_E omega_n/n, kappa_E = 2H_E/(omega_n^2 A^2), eta = 2 pi/Delta z, g = -F_z(0)/(q q_s lam C eta); (iii) after T1
- **Anchor:** mathematics
- **Pseudo code:**
  1. include Patterns/Finite/Ranks.lean (ecDesign :208)
  2. (i) each reading is a monomial in the constants: its log is a linear form; the exponents give the matrix; compare with ecDesign entry by entry (decide / norm_num over Q); det and rank by norm_num [Matrix.det_fin_five] or decide
  3. (ii) field_simp on each forward equation with the nonzero hypotheses
  4. GAP (iii): the list of combinations, as T1 states them
- **Mathlib lemmas:** found: Matrix.det_mul (Determinant/Basic.lean:140) not needed; norm_num and decide on a 5 x 5 rational matrix. Gap: none for (i), (ii)
- **Test case:** Possible: yes for (i), (ii). Worked: the computed matrix equals the printed ecDesign; the withheld tests (E.N5: 2 omega_1, 4 H_E, eta z = pi/3 at Delta z/6, F_z/F_z(0) = 1/2) as instances
- **Gate verdict:** HOLD (LIKELY). Waits on: the derivation T1 that states (iii). Ready now: (i), (ii) may be written now (SPEC e4: 'Freeze: (i), (ii) yes')
- **Claim carried:** space-charge-coupling claim item 9; 2.13
- **Changes:** first card (no earlier card on file for this row).
