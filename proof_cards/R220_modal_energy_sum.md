# Draft proof card R220 `modal_energy_sum` (restated on c2's class)

Written Sunday 6 December 2026 (PST) by FREEZE-PREP-6, in its work folder, not in `proof_cards\` (the brief: no card is edited; this is a new card for the restated statement, to move into `proof_cards\R220_modal_energy_sum.md` on the project manager's word). The earlier statement (a Hilbert basis of H, a closed nonnegative symmetric form B on D) is proved in `patterns_codex2\fix_drafts_7\GeneralBatch4.lean`:252; PRE-PROOF-GATE-P (check C) and CHECK-FREEZE-5 section 7 ask the restatement on c2's class before its freeze.

- **Name:** `modal_energy_sum`
- **Root and file:** ROOT-L; `Patterns/Stage1/ObjectGeometry.lean` (the holder's module, as round 5 planned; its text uses `Q.coord`, `Q.omega`, `Q.energy` by dot notation, so the namespace does not change it).
- **Inputs (hypotheses, labelled):**
  - `Q : QuadraticForm 𝕜 K V`, 𝕜 = ℝ or ℂ, every carrier K, every finite-dimensional V (DEFINITION, c2 frozen R212; QUAD UNTRACED as the class's premise);
  - `hQ : Q.IsMember` (IsSpectral and ModesComplete; a hypothesis: completeness is shown per Form, R271, R265, R273, R274, R276);
  - `φ ∈ Q.admitted` (the position datum; MATH);
  - `φdot` in the L² closure of `Q.admitted` (`MemLp φdot 2 Q.μ` and every ε > 0 has an admitted ψ with ‖φdot − ψ‖₂ < ε; MATH): the velocity datum ∂_τφ of a wave that stays admitted lies there; an admitted φdot is the instance ψ = φdot.
- **Output:** (i) `HasSum (fun j => 𝖪/2 (‖x_j(φdot)‖² + ω_j² ‖x_j(φ)‖²)) (Q.energy φ φdot)`: E = Σ_j E_j; (ii) where every ω_j > 0, with b_j = √(𝖪/(2ω_j)) · (ω_j x_j(φ), x_j(φdot)) in `EuclideanSpace 𝕜 (Fin 2)`: ‖b_j‖² = E_j/ω_j, E = Σ_j ω_j ‖b_j‖², and Σ_j ‖b_j‖² is summable when the ω_j have a positive lower bound.
- **Anchor:** mathematics on c2's class (the Geometry's Forms, A2; registry 1.1 to 1.7 through the frozen c2); no physical premise beyond the class's.
- **Pseudo code:**
  1. include Patterns/Stage1/FreezeGeoDefs.lean (QuadraticForm :215, coord :251, omega :254, IsSpectral :259, ModesComplete :273, IsMember :279, energy_eq :240)
  2. call ModesComplete.energy (hQ.2) at φ: HasSum (λ_j ‖x_j φ‖²) (re grad(φ, φ))
  3. L² closure step for φdot: the modes are orthonormal in L²(μ) (IsSpectral.normed, .orthogonal); Bessel: Σ_j ‖x_j f‖² ≤ ‖f‖₂² for every f in L² (Mathlib: Orthonormal.tsum_inner_products_le, on the Lp elements `MemLp.toLp`); f ↦ ‖f‖₂² − Σ_j ‖x_j f‖² is continuous in the L² norm (both terms are, the sum as the squared norm of the projection) and zero on Q.admitted (ModesComplete.l2, hQ.2); so it is zero at φdot (hclose): HasSum (‖x_j φdot‖²) (re pair(φdot, φdot))
  4. ω_j² = (speed/size)² λ_j (Real.sq_sqrt with eig_nonneg); HasSum.add, HasSum.mul_left (𝖪/2); rewrite with energy_eq: (i)
  5. (ii) per mode: ‖(√t : 𝕜) • !₂[a, b]‖² = t (‖a‖² + ‖b‖²) for t ≥ 0 (EuclideanSpace.norm_eq, Fin.sum_univ_two, RCLike.norm_ofReal, Real.sq_sqrt); with t = 𝖪/(2ω_j), coeff_pos and ω_j > 0: ‖b_j‖² = E_j/ω_j (field_simp)
  6. (ii) HasSum (ω_j ‖b_j‖²) E: (i) with ω_j · (E_j/ω_j) = E_j (mul_div_cancel₀)
  7. (ii) summability: 0 ≤ ‖b_j‖² = E_j/ω_j ≤ E_j/w (div_le_div_of_nonneg_left), Summable.of_nonneg_of_le with (i)'s summable E_j / w
- **Mathlib lemmas:** found by name: `Orthonormal.tsum_inner_products_le` (Bessel), `MemLp.toLp`, `HasSum.add`, `HasSum.mul_left`, `Real.sq_sqrt`, `EuclideanSpace.norm_eq`, `Summable.of_nonneg_of_le`. Gap: none named; step 3 is the only step longer than one line (size S to M).
- **Test case:** possible: yes. Worked: an admitted φdot (ψ = φdot, the `example` in the scratch file); over ℝ, b_j is the earlier statement's complex b_j under ℂ ≅ ℝ² (ω x + i y ↦ (ω x, y)), with the same squared norm.
- **G2 (re-checked here, as CHECK-FREEZE-5 asked):** on c2's class, (i) at an admitted φdot is ModesComplete.l2 (at φdot) with ModesComplete.energy (at φ) and energy_eq: a few lines, no statement on file gives it whole; (i) on the L² closure adds step 3; (ii) is per-mode algebra on (i). Four documents cite the name (object-geometry, space-spin, space-flavour, space-inertia), so it is kept as one named statement; the project manager may decide instead that the pages cite the composition (then no row).
- **Gate verdict (FREEZE-PREP-6, the eight checks re-read for the restated text):** 1 PASS (mathematics; IsMember a hypothesis); 2 PASS (every 𝕜, K, V, every member, every datum); 3 PASS (object-geometry 2.6, 3.6 G-c and its title; space-spin 3.3 (ii), 3.4, 3.7 (v), 3.8 (ii); space-flavour 2.2; space-inertia C2 (v)); 4 PASS (above); 5 PASS (the frozen c2); 6 PASS (this card); 7 LIKELY (size S to M); 8 PASS (as strong as the proved text on its class: φdot reaches the L² closure, the proved text's H; wider in 𝕜 and in the class; b_j changes type, told). **GO.**
