
/-! ## CHECK-PAST-ZERO-5A: checker A's appendix (appended to a copy of PastZero5.lean) -/
namespace PastZero
open Filter Set MeasureTheory
open scoped Topology InnerProductSpace ContDiff

section CheckA5
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
variable [FiniteDimensional ℝ E] [MeasurableSpace E] [BorelSpace E]

/-- CHECK A1. One and the same family of Q4 members meets the system with the
central datum `centralAmount c M` for EVERY real M at once (no sign, no relation
to L). The hypothesis 0 < M of `inward_central_matched` carries nothing. -/
theorem check_central_every_M {C L G : ℝ} (hC : 0<C) (hL : 0<L)
    (h3 : Module.finrank ℝ E = 3) (c : E) :
    ∃ z : E, ‖z-c‖ = L/2 ∧ ∃ (S : ℝ → E → Ruler E) (V : ℝ → E → E),
      ∀ M : ℝ, ∀ lam, Continues true C G ({c}ᶜ) {x | L<‖x-c‖} (centralAmount c M)
          (fun _ => Euclidean) (inwardV C L c) (S lam) (V lam) ∧
        RoundOn c ({c}ᶜ) (S lam) (V lam) (centralAmount c M) := by
  obtain ⟨z,hz,S,V,h,_,_⟩ := inward_matched (G := G) hC hL h3 c
  exact ⟨z,hz,S,V,fun M lam => central_source_transfer (M := M) (h lam).1 (h lam).2.1⟩

/-- CHECK A3. In the full spatial class, a closed velocity covector is aligned
with dF at that place: the hypothesis `hw` of `isotropic_profile_deformation`
and `round_profile_continuation` follows from `hc` when full = true. -/
theorem check_aligned_of_closed {C G : ℝ} {D : Set E} {N : Set E → ℝ}
    {s : E → Ruler E} {v : E → E} (sys : SliceSystem true C G D N s v)
    (x : E) (hx : x ∈ D) (hc : ∀ u, curlV (beta s v) x u = 0) (u w : E) :
    fderiv ℝ (fun y => share C (s y) (v y)) x u * beta s v x w =
      fderiv ℝ (fun y => share C (s y) (v y)) x w * beta s v x u := by
  have h := DFunLike.congr_fun (sys.spatial x hx u (Or.inl rfl)) w
  rw [defect, hc u] at h
  simp only [smul_zero, zero_sub, add_apply, neg_apply, smul_apply, smul_eq_mul, zero_apply] at h
  linear_combination -h

end CheckA5

/-- CHECK A2. In `regional_amounts_with_remainder` the factor √F or F enters only
as a common nonzero divisor: the same equivalence holds for every x ≠ 0. -/
theorem check_remainder_any_divisor {I : Type*} [MeasurableSpace I]
    (μ : Measure I) (f γ r : I → ℝ) {e x : ℝ} (he : 0 < e) (hx : x ≠ 0)
    (hscale : ∀ᵐ i ∂μ, γ i * f i = e) (Aother nativeOther : ℝ) :
    let A := (∫ i, f i*(γ i*r i) ∂μ) + Aother
    let N := (∫ i, r i ∂μ) + nativeOther
    (A/(e*x) = N/x ↔ Aother = e*nativeOther) := by
  have hrest : (∫ i, f i*(γ i*r i) ∂μ) = e*∫ i, r i ∂μ := by
    rw [← integral_const_mul]
    apply integral_congr_ae
    filter_upwards [hscale] with i h
    rw [← h]; ring
  dsimp only
  rw [hrest]
  field_simp [he.ne', hx]
  constructor <;> intro h <;> linarith

/-- CHECK A4. The strict drift bound of `inward_path_sharp` cannot be relaxed to
equality: on ℝ with C = 1, k = 1, v = 2, w = −1 (s(w,w) = C²) and drift equal to
k·√s(v,v)·(√s(v,v) − C) = 2, the derivative drift − k·s(v, v+w) is 0, so the
constant level −1 meets every other hypothesis and does not decrease. -/
theorem check_sharp_at_equality :
    Real.sqrt (Euclidean (E := ℝ) (2:ℝ) (2:ℝ)) = 2 ∧
    (2:ℝ) = 1 * (Real.sqrt (Euclidean (E := ℝ) (2:ℝ) (2:ℝ)) *
      (Real.sqrt (Euclidean (E := ℝ) (2:ℝ) (2:ℝ)) - 1)) ∧
    Euclidean (E := ℝ) (-1:ℝ) (-1:ℝ) ≤ (1:ℝ)^2 ∧
    (1:ℝ)^2 < Euclidean (E := ℝ) (2:ℝ) (2:ℝ) ∧
    (∀ t : ℝ, HasDerivAt (fun _ : ℝ => (-1:ℝ))
      ((2:ℝ) - 1 * Euclidean (E := ℝ) (2:ℝ) ((2:ℝ) + (-1:ℝ))) t) ∧
    ¬ ((fun _ : ℝ => (-1:ℝ)) 1 < (fun _ : ℝ => (-1:ℝ)) 0) := by
  have e22 : Euclidean (E := ℝ) (2:ℝ) (2:ℝ) = 4 := by
    change inner ℝ (2:ℝ) (2:ℝ) = 4; simp; norm_num
  have s4 : Real.sqrt 4 = 2 := by
    rw [show (4:ℝ) = 2^2 by norm_num, Real.sqrt_sq (by norm_num)]
  refine ⟨by rw [e22, s4], by rw [e22, s4]; norm_num, ?_, ?_, ?_, by simp⟩
  · change inner ℝ (-1:ℝ) (-1:ℝ) ≤ (1:ℝ)^2; simp
  · rw [e22]; norm_num
  · intro t
    have e21 : Euclidean (E := ℝ) (2:ℝ) ((2:ℝ) + (-1:ℝ)) = 2 := by
      change inner ℝ (2:ℝ) ((2:ℝ) + (-1:ℝ)) = 2; simp; norm_num
    rw [e21]; norm_num
    exact hasDerivAt_const t (-1:ℝ)

end PastZero

#print axioms PastZero.check_central_every_M
#print axioms PastZero.check_aligned_of_closed
#print axioms PastZero.check_remainder_any_divisor
#print axioms PastZero.check_sharp_at_equality
