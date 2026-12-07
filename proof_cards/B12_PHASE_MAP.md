# Card B12_PHASE_MAP · `quad_free_flow_phase_map` (DERIVE-B12-FORMS, E6; result R5; register R660)

Written Monday 7 December 2026, 05:30 PST (by `date`), by DERIVE-B12. Its mode step (`mode_phase_map`, `phase_factor_eq_exp`) is proved in scratch (`DeriveB12.lean`); the statement on 𝔔 is not written yet. Waits on T2, the pre-proof gate, T3, and on c2 being placed.

- **Name:** `quad_free_flow_phase_map`.
- **Root and file:** ROOT-L, beside the placed `FreezeGeoDefs.QuadraticForm`. Pure mathematics; its reading as the free motion rests on EVOL-Q.
- **Inputs (hypotheses, labelled):** `Q : QuadraticForm 𝕜 K V` with `Q.IsMember` and `∀ j, 0 < Q.eig j`; data `(x, ẋ)` in the energy domain (`Σ_j (ω_j² |x_j|² + |ẋ_j|²) < ∞`); a clock reading `τ : ℝ`. EVOL-Q (the free motion is the Euler–Lagrange flow of the Form's action, on the whole's clock): IMPORT, option (c) of the author's A4; it is the reading of the output, not a hypothesis of the mathematics.
- **Output:** the mode-wise flow `Φ_τ` (each `x_j(τ) = x_j cos ω_jτ + (ẋ_j/ω_j) sin ω_jτ`) maps the energy domain to itself; each coefficient `c_j := x_j + i ẋ_j/ω_j` obeys `c_j(τ) = c_j(0) · exp(−i ω_j τ)` (over ℂ also `x_j − i ẋ_j/ω_j` turns by `exp(+i ω_j τ)`); every `‖c_j‖` and the energy are kept; `Φ_τ` solves `ẍ_j = −ω_j² x_j` mode by mode.
- **Pseudo code:** call scratch `mode_phase_map` on each mode; `phase_factor_eq_exp` for the modulus; summability by `‖c_j(τ)‖ = ‖c_j(0)‖`; the energy identity from `ModesComplete.energy`.
- **Mathlib lemmas named:** `Complex.exp_mul_I`, `Complex.norm_exp_ofReal_mul_I`, `Summable.of_norm_bounded`.
- **Test case:** the mode step compiles; exact checks in `scripts\b12_checks.py` (real and complex values; a zero mode drifts).
- **Gate:** G1 R5 (R660, GEO-X-20 on every Form); G2 `free_evolution_conserves` and `evolveMode` hold it on K_Q only; G3 GENERAL (every member with positive eigenvalues, the whole energy domain); G4 no place; G7 needed for R660 on the six spaces. **Verdict: WRITE (medium).**
