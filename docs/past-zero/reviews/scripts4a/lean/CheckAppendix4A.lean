
/-! CHECK-PAST-ZERO-4A, checker A's appendix. Appended to a copy of the draft
(PastZero4Check.lean = PastZero4.lean + this file). Mathematics about the
draft's definitions only; it carries no physics. -/
namespace PastZero
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

section CheckA
variable [FiniteDimensional ℝ E] [MeasurableSpace E] [BorelSpace E]

/-- CHECK A1. The witnesses on the right of `profile_completion_iff` are forced:
F is the share, b is σ(V,·) and j is J, at every place of D. So that theorem
restates `SliceSystem` with its derived fields named. -/
theorem check_profile_witnesses_forced {C : ℝ} (hC : 0 < C) {D : Set E}
    (s : E → Ruler E) (v : E → E) (F : E → ℝ) (b : E → Cov E) (j : E → ℝ)
    (h : ∀ x ∈ D, b x (v x) = C^2*(1-F x) ∧ s x (v x) = b x ∧ J (s x) = j x) :
    ∀ x ∈ D, F x = share C (s x) (v x) ∧ b x = beta s v x ∧ j x = J (s x) := by
  intro x hx
  obtain ⟨h1, h2, h3⟩ := h x hx
  refine ⟨?_, h2.symm, h3.symm⟩
  have hsv : s x (v x) (v x) = C^2*(1-F x) := by rw [h2]; exact h1
  have hC0 : C^2 ≠ 0 := pow_ne_zero 2 hC.ne'
  unfold share
  rw [hsv, mul_div_cancel_left₀ _ hC0]
  ring

end CheckA

/-- CHECK A2. Every member p > 0 of the one-coordinate family is not analytic on
the line: it agrees with the analytic p = 0 member on x ≤ z and differs past z,
so the uniqueness of `analytic_longitudinal_unique` excludes it. -/
theorem check_smooth_members_not_analytic {C p : ℝ} (hp : 0 < p) (z : ℝ) :
    ¬ AnalyticOnNhd ℝ (fun y => ((lineMetric p z hp.le y).toContinuousLinearMap,
      lineVelocity C p z y)) univ := by
  intro han
  have ec : (fun x => (lineMetric 0 z le_rfl x).toContinuousLinearMap) =
      fun x => (Real.exp (x-z) * Real.exp (x-z))^2 • (Euclidean (E := ℝ)).toContinuousLinearMap := by
    funext x
    apply ContinuousLinearMap.ext
    intro u
    apply ContinuousLinearMap.ext
    intro w
    change lineRuler _ (line_pos (p := 0) le_rfl z x) u w = _
    rw [line_eval]
    change lineLength 0 z x ^ 2 * u * w = (Real.exp (x-z)*Real.exp (x-z))^2 * (w*u)
    simp [lineLength,lineParam]; ring
  have ha : AnalyticOnNhd ℝ (fun y => ((lineMetric 0 z le_rfl y).toContinuousLinearMap,
      lineVelocity C 0 z y)) univ := by
    intro y _
    apply AnalyticAt.prod
    · rw [ec]
      let _ : IsBoundedSMul ℝ (ℝ →L[ℝ] Cov ℝ) := @NormedSpace.toIsBoundedSMul ℝ (ℝ →L[ℝ] Cov ℝ) _ _ _
      fun_prop
    · change AnalyticAt ℝ (fun x => C * Real.exp (lineParam 0 z x / 2) / lineLength 0 z x) y
      simp only [lineParam,lineLength,zero_mul,add_zero,mul_one]
      fun_prop (disch := positivity)
  have hsep := longitudinal_separation (C := C) le_rfl hp z
  have he : ∀ᶠ y in 𝓝 (z-1), lineMetric p z hp.le y = lineMetric 0 z le_rfl y ∧
      lineVelocity C p z y = lineVelocity C 0 z y := by
    filter_upwards [Iio_mem_nhds (show z - 1 < z by linarith)] with y hy
    obtain ⟨h1, h2, _⟩ := hsep.1 y (le_of_lt hy)
    exact ⟨h1.symm, h2.symm⟩
  have eq := analytic_extension_unique (s := lineMetric p z hp.le) (r := lineMetric 0 z le_rfl)
    (v := lineVelocity C p z) (w := lineVelocity C 0 z) isPreconnected_univ (Set.mem_univ (z-1)) han ha he
  obtain ⟨_, _, hlt⟩ := hsep.2 (z+1) (by linarith)
  have h1 := (eq (z+1) trivial).1
  rw [h1] at hlt
  exact lt_irrefl _ hlt

/-- CHECK A3. A member of `regular_zero_of_R` (and so of `hz_forms`' second
conjunct, `zero_velocity` and `family_path_crosses`): the p = 0 line member at its
zero. In one distance coordinate R = 0 holds for every field (`line_HZ`). -/
theorem check_regular_zero_member {C : ℝ} (hC : 0 < C) (z : ℝ) :
    fderiv ℝ (fun y => share C (lineMetric 0 z le_rfl y) (lineVelocity C 0 z y)) z
      (lineVelocity C 0 z z) ≠ 0 := by
  have hF : (fun y => share C (lineMetric 0 z le_rfl y) (lineVelocity C 0 z y)) = lineShare 0 z :=
    funext (line_share hC.ne' le_rfl z)
  have hR := line_HZ (fun y => share C (lineMetric 0 z le_rfl y) (lineVelocity C 0 z y))
    (beta (lineMetric 0 z le_rfl) (lineVelocity C 0 z)) z (lineVelocity C 0 z z)
  have h0 : share C (lineMetric 0 z le_rfl z) (lineVelocity C 0 z z) = 0 := by
    rw [line_share hC.ne' le_rfl z]; simp [lineShare, lineParam]
  have hd := (longitudinal_members hC one_pos le_rfl z).2.2.2.2.2.2.2.2.2
  have hreg : fderiv ℝ (fun y => share C (lineMetric 0 z le_rfl y) (lineVelocity C 0 z y)) z ≠ 0 := by
    rw [hF]
    intro h
    have h1 := DFunLike.congr_fun h 1
    rw [fderiv_apply_one_eq_deriv, hd.deriv] at h1
    norm_num at h1
  exact (regular_zero_of_R hC.ne' _ _ z hR h0 hreg).1

/-- CHECK A4. `inward_path` with the sharp drift bound: for positive C the
hypothesis drift < k(σ(V,V) − C²)/2 can be weakened to
drift < k·√σ(V,V)·(√σ(V,V) − C) (Cauchy–Schwarz for the semidefinite s). -/
theorem check_inward_path_sharp {a b C : ℝ} (hC : 0 < C) (hab : a < b) (g : ℝ → ℝ)
    (hcont : ContinuousOn g (Icc a b)) (hstart : g a < 0)
    (hpath : ∀ t ∈ Ioo a b, ∃ (s : Ruler E) (v w : E) (k drift : ℝ),
      (∀ i j, s i j = s j i) ∧ (∀ i, 0 ≤ s i i) ∧ 0 < k ∧
      C^2 < s v v ∧ s w w ≤ C^2 ∧
      drift < k*(Real.sqrt (s v v)*(Real.sqrt (s v v) - C)) ∧
      HasDerivAt g (drift-k*s v (v+w)) t) : g b < g a ∧ g b < 0 := by
  have dec : StrictAntiOn g (Icc a b) := strictAntiOn_of_deriv_neg (convex_Icc a b) hcont (by
    rw [interior_Icc]
    intro t ht
    obtain ⟨s,v,w,k,d,hs,hp,hk,hv,hw,hd,hg⟩ := hpath t ht
    rw [hg.deriv]
    set A := s v v with hA
    have hA0 : 0 < A := lt_trans (by positivity) hv
    set r := Real.sqrt A with hr
    have hr0 : 0 < r := Real.sqrt_pos.mpr hA0
    have hrr : r * r = A := Real.mul_self_sqrt hA0.le
    set q := r / C with hq
    have hq0 : 0 < q := div_pos hr0 hC
    have hqC : q * C = r := by rw [hq]; field_simp
    have hp' := hp (v + q • w)
    simp only [map_add, map_smul, add_apply, smul_apply, smul_eq_mul, hs w v] at hp'
    have hww : q*q*s w w ≤ q*q*C^2 := mul_le_mul_of_nonneg_left hw (by positivity)
    have hB : -(C*r) ≤ s v w := by
      have h2 : 0 ≤ A + 2*q*s v w + q*q*C^2 := by nlinarith
      have h4 : q * (2*(s v w) + 2*C*r) = A + 2*q*s v w + q*q*C^2 := by
        linear_combination (-(q*C - r)) * hqC + hrr
      have h5 := (mul_nonneg_iff_of_pos_left hq0).mp (h4 ▸ h2)
      linarith
    rw [map_add]
    have h6 : r*(r - C) ≤ A + s v w := by nlinarith [hB, hrr]
    have h7 := mul_le_mul_of_nonneg_left h6 hk.le
    linarith)
  have h := dec (left_mem_Icc.mpr hab.le) (right_mem_Icc.mpr hab.le) hab
  exact ⟨h,h.trans hstart⟩

end PastZero

#print axioms PastZero.check_profile_witnesses_forced
#print axioms PastZero.check_smooth_members_not_analytic
#print axioms PastZero.check_regular_zero_member
#print axioms PastZero.check_inward_path_sharp
