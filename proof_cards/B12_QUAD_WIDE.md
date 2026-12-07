# Card B12_QUAD_WIDE · `linear_euler_lagrange_quadratic` (DERIVE-B12-FORMS, section 5; result R3; Geometry row Y08)

Written Monday 7 December 2026, 05:30 PST (by `date`), by DERIVE-B12. Not written in Lean. Pure mathematics (the inverse problem of the calculus of variations in finite dimensions): For Codex once frozen. Waits on T2, the pre-proof gate and T3.

- **Name:** `linear_euler_lagrange_quadratic`.
- **Root and file:** ROOT-L, a pure-mathematics file. The statement names no physical object.
- **Inputs (hypotheses, labelled):** `n : ℕ`; a Lagrangian `L : (Fin n → ℝ) → (Fin n → ℝ) → ℝ` of class C² (on modal coordinates, every truncation); its Euler–Lagrange expression `ℰ(x)(τ) = d/dτ ∂_ẋ L(x, ẋ) − ∂_x L(x, ẋ)` along C² trajectories is linear: `ℰ(x + y) = ℰ(x) + ℰ(y)` and `ℰ(a x) = a ℰ(x)` for all trajectories (LIN-EVOL's mathematical form; the physical premise LIN-EVOL is UNTRACED, ACTION UNTRACED).
- **Output:** there are a symmetric `M`, a matrix `B`, a symmetric `K`, a C¹ function `F` and a constant `k` with `L(x, v) = ½ vᵀM v + vᵀB x − ½ xᵀK x + ⟨∇F(x), v⟩ + k`, where the part of `B` symmetric in its two indices enters only through a total derivative; so `L` is a quadratic form in `(x, v)` plus a total time derivative and a constant.
- **Pseudo code:** (1) linearity on trajectories through every point with every velocity and acceleration gives `∂²_v L` constant (`M`), `∂_v∂_x L` affine, `∂_x L` affine; (2) integrate; (3) the terms linear in `v` with a closed coefficient are `d/dτ F(x)`; the terms linear in `x` alone vanish by homogeneity (`ℰ(0) = 0`). Homotopy form (Vainberg, Tonti): `L₀ = ½⟨x, −ℰ(x)⟩` has the same expression (checked exactly on a mode, `scripts\b12_checks.py`).
- **Mathlib lemmas named:** `HasFDerivAt`, `ContDiff`, `fderiv` symmetry (`second_derivative_symmetric`); GAP (medium) for the integration step.
- **Test case:** possible; worked when it compiles on the three standard axioms.
- **Gate:** G1 R3 (QUAD-wide); G2 nothing on file states it; G3 GENERAL (every n, every such L); G4 no place; G7 needed for "QUAD is derived on ACTION and LIN-EVOL". **Verdict: WRITE (medium), For Codex.**
