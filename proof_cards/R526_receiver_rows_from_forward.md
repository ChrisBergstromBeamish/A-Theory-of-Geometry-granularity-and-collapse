# Proof card R526 `receiver_rows_from_forward`

Written Sun Dec  6 16:43:05 PST 2026 by PRE-PROOF-GATE-W2 (the gate of `specs/PRE_PROOF_GATE.md`; the card stays with the proof: its pseudo code goes word for word into the theorem's docstring, and the proof follows its steps). Key RECEIVER-ROWS; source B #39. **Updated in place Sun Dec  6 20:38 PST 2026 (by `date`) by HOLD-DERIVE-P**, from the derivation the gate found owed for clause (iii): `docs/space-charge-coupling/derive/DERIVE-RECEIVER-ROWS.md` (checks `docs/space-charge-coupling/derive/scripts/receiver_rows.py`: ALL CHECKS PASS).

- **Name:** `receiver_rows_from_forward`
- **Root and file:** patterns root; proposal: beside Patterns/Finite/Ranks.lean (ecDesign :208)
- **Inputs (hypotheses, labelled):**
  - the five forward equations: C = 2 pi R_E; omega_n = n c_E/R_E; H_E = kappa_E omega_n^2 A^2/2; Delta z = 2 pi/eta; F_z(0) = -g q q_s lam C eta (hypotheses; EQP2 to EQP4 UNTRACED)
  - every constant nonzero (the class); for (iii): every positive tuple (R_E, c_E, kappa_E, g, eta), every member of the interaction's family written in the display, Omega(z, lam) = Omega~(eta z, lam) with Omega~ any C^1 function (EQP4's: g kappa_Q q_s lam C sin x)
  - for (iii-c): the receiver equation kappa_E (z'' + omega_n^2 z) = -J_Q d_z Omega (canonical evolution, IMPORT), as a hypothesis at each time
- **Output (Lean-like):** (i) the matrix of dlog reading/dlog constant equals ecDesign, det 1, rank 5; (ii) R_E = C/(2 pi), c_E = R_E omega_n/n, kappa_E = 2H_E/(omega_n^2 A^2), eta = 2 pi/Delta z, g = -F_z(0)/(q q_s lam C eta); (iii) as T1 states it:
  - (iii-a, iii-b) `display_fibre_iff`: on positive constants, c/R = c'/R' ∧ kappa/eta^2 = kappa'/eta'^2 ∧ g = g' ↔ ∃ d1 d2 > 0, R' = d1 R ∧ c' = d1 c ∧ kappa' = d2^2 kappa ∧ eta' = d2 eta ∧ g' = g (the readings unchanged by the two changes of standards are exactly the functions of (c_E/R_E, kappa_E/eta^2, g))
  - (iii-c) `display_equation_iff`: kappa (z'' + omega^2 z) = -(J (eta dOmega~)) ↔ kappa/eta^2 (eta z'' + omega^2 (eta z)) = -(J dOmega~), with `display_second_derivative` (HasDerivAt of eta z' is eta z''); `display_energy`: kappa (z'^2 + omega^2 z^2)/2 = kappa/eta^2 ((eta z')^2 + omega^2 (eta z)^2)/2
  - (iii-d) `display_rows_rank`: the 3 x 5 matrix of log-gradients of (c/R, kappa/eta^2, g) has rank 3; `display_rows_kernel`: (1,1,0,0,0) and (0,0,2,0,1) in its kernel; `omega_row_in_span`: ecDesign's row 2 is its row 1; the rows of D, H_E(A), Delta z, F_0 each with the three at rank 4
  - (iii-e) `source_envelope_change`: (g/d_s)(d_s q_s) = g q_s; (g/d_l)(d_l lam) = g lam
- **Anchor:** mathematics on EQP2 to EQP4 (UNTRACED, carried as hypotheses); canonical evolution (IMPORT) carried as the hypothesis of (iii-c)
- **Pseudo code:**
  1. include Patterns/Finite/Ranks.lean (ecDesign :208, rank_of_minor :31)
  2. (i) each reading is a monomial in the constants: its log is a linear form; the exponents give the matrix; compare with ecDesign entry by entry (decide / norm_num over Q); det and rank: call ec_design_det, ec_design_rank (Ranks.lean)
  3. (ii) field_simp on each forward equation with the nonzero hypotheses
  4. (iii-b) (→) take d1 = R'/R, d2 = eta'/eta; field_simp at the two equalities; linarith. (←) substitute; field_simp
  5. (iii-c) pointwise: field_simp, linear_combination of the hypothesis; the derivative: HasDerivAt.const_mul; the energy: field_simp
  6. (iii-d) call rank_of_minor with the columns (c_E, kappa_E, g) and Matrix.det_fin_three; the kernel: ext, fin_cases, simp [Matrix.mulVec, dotProduct]; the four rows outside: rank_of_minor on a 4 x 4 minor
  7. (iii-e) field_simp
- **Mathlib lemmas:** found: `field_simp`, `linear_combination`, `linarith`, `HasDerivAt.const_mul`, `Matrix.det_fin_three`, `Matrix.mulVec`, `dotProduct`, `Fin.sum_univ_succ`; the library's `rank_of_minor`, `ec_design_det`, `ec_design_rank`. Gap: none. Clause (iii) items (iii-b) to (iii-d) compiled in scratch with `lake env lean` (`LEAN\patterns_codex2\hold_derive_p\ReceiverRows.lean`; axioms `propext`, `Classical.choice`, `Quot.sound`).
- **Test case:** Possible: yes for (i), (ii) and (iii). Worked: the computed matrix equals the printed ecDesign; the withheld tests (E.N5: 2 omega_1, 4 H_E, eta z = pi/3 at Delta z/6, F_z/F_z(0) = 1/2) as instances; (iii-b) at (d1, d2) = (2, 3) sends (1, 1, 1, g, 1) to (2, 2, 9, g, 3) with (c/R, kappa/eta^2, g) = (1, 1, g) both
- **Chance: LIKELY.**
- **Gate verdict:** W2 HOLD (LIKELY), waiting on "the derivation T1 that states (iii)". That derivation is now on file; the card is ready to be gated again (checks 1 and 6 now have (iii) stated and carded).
- **Claim carried:** space-charge-coupling claim item 9; 2.13 (and the claims E.EXTRA.464, E.EXTRA.504-512)
- **Changes:** (20:38 PST, HOLD-DERIVE-P) clause (iii) stated (it was "after T1") as (iii-a) to (iii-e); its inputs and its pseudo code steps 4 to 7 added (the GAP removed); (i)'s det and rank now call the library's theorems; Mathlib named for (iii); the test extended; chance unchanged (LIKELY), now for all three clauses.
