# Card B12_REST_SHIFT · `rest_shift_member` (DERIVE-B12-FORMS, E5; result R1)

Written Monday 7 December 2026, 05:30 PST (by `date`), by DERIVE-B12. Its mode step `rest_shift` and its K_Q instance `rest_shift_meets_targets_Q` are proved in scratch (`DeriveB12.lean`); the statement on 𝔔 is not written yet. Waits on the independent check (T2), the pre-proof gate and the freeze (T3), and on c2 being placed in a root.

- **Name:** `rest_shift_member`.
- **Root and file:** ROOT-L, beside the placed `FreezeGeoDefs.QuadraticForm`. Pure mathematics.
- **Inputs (hypotheses, labelled):** any scalars `𝕜` (`RCLike`), carrier `K`, values `V`; `Q : QuadraticForm 𝕜 K V` with `Q.IsMember`; `c : ℝ`, `0 < c`.
- **Output:** a `QuadraticForm` `Q.shift c` with `grad := Q.grad + c • pair`, the same carrier, measure, admitted profiles, modes, coefficient, speed and size, `eig j := Q.eig j + c`, `lagrangian_eq`, `energy_eq` for the new grad; `(Q.shift c).IsMember`; and for every `j k` with `0 < Q.eig j`: `(Q.eig k + c) / (Q.eig j + c) = Q.eig k / Q.eig j ↔ Q.eig k = Q.eig j`; every turn reading of `Q` (the slot `turn`) is the same function.
- **Anchor:** mathematics; its reading as "the targets select no Form, on every space" rests on the targets on file reading a Form only through its modes, its turn and the order of its frequencies (`formTargets_of_spectrum`, `select_form_colour`).
- **Pseudo code:** (1) Hermitian and nonnegative: add `c ⟨φ, φ⟩ ≥ 0`; (2) `IsSpectral.eigen`: `𝔮(e_j, ψ) + c⟨e_j, ψ⟩ = (λ_j + c)⟨e_j, ψ⟩`; (3) `ModesComplete.energy`: add `c` times `ModesComplete.l2`; (4) the ratio: call scratch `rest_shift`.
- **Mathlib lemmas named:** `div_eq_div_iff`, `inner_self_nonneg`, `integral_add`.
- **Test case:** the K_Q instance compiles (`rest_shift_meets_targets_Q`, calling `formTargets_of_spectrum`); exact checks on the four spectra on file (`scripts\b12_checks.py`, PASS).
- **Gate:** G1 R1; G2 `electric_form_not_unique` is its instance on K_Q (not re-proved); G3 GENERAL (every member of 𝔔, every c > 0: the general counterexample of PROOF_GATE 5a); G4 no place; G6 shows at least what `electric_form_not_unique` shows; G7 needed for "not unique on every space". **Verdict: WRITE (small to medium).**
