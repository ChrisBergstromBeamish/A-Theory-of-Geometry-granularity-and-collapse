
/-! ## CHECK-PAST-ZERO-3: the checker's statements (appended to a copy of the draft).
Each is mathematics about the draft's own definitions; none is physics. -/

namespace PastZero
open Filter Set
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- CHECK 1. The forms Q_k agree for every k exactly where R, the defect at u = V, is zero.
So hz_forms' first conjunct uses its hypothesis only at u = V. -/
theorem forms_agree_iff_R {C : ℝ} (hC : C ≠ 0) (s : E → Ruler E) (v : E → E) (x : E) :
    (∀ k, Qk k C s v x = Q C s v x) ↔
      defect (fun y => share C (s y) (v y)) (beta s v) x (v x) = 0 := by
  constructor
  · intro h
    have h1 := h 1
    simpa [Qk, hC] using h1
  · intro h k
    simp [Qk, h]

/-- CHECK 2. At a regular zero, R = 0 alone (not HZ in every direction) gives
dF(V) ≠ 0 (the family's velocity is not tangent to the zero) and b along dF. -/
theorem regular_zero_of_R {C : ℝ} (hC : C ≠ 0) (s : E → Ruler E) (v : E → E) (x : E)
    (hR : defect (fun y => share C (s y) (v y)) (beta s v) x (v x) = 0)
    (h0 : share C (s x) (v x) = 0)
    (hreg : fderiv ℝ (fun y => share C (s y) (v y)) x ≠ 0) :
    fderiv ℝ (fun y => share C (s y) (v y)) x (v x) ≠ 0 ∧
      beta s v x = (C^2 / fderiv ℝ (fun y => share C (s y) (v y)) x (v x)) •
        fderiv ℝ (fun y => share C (s y) (v y)) x := by
  set dF := fderiv ℝ (fun y => share C (s y) (v y)) x with hdF
  have hC2 : C^2 ≠ 0 := pow_ne_zero 2 hC
  have hbv : beta s v x (v x) = C^2 := by
    have h0' : 1 - s x (v x) (v x) / C^2 = 0 := h0
    have : s x (v x) (v x) / C^2 = 1 := by linarith
    exact (div_eq_one_iff_eq hC2).mp this
  have key : dF (v x) • beta s v x = C^2 • dF := by
    have h := hR
    simp only [defect] at h
    rw [show share C (s x) (v x) = 0 from h0, zero_smul, zero_sub, hbv, ← hdF] at h
    exact neg_add_eq_zero.mp h
  have hne : dF (v x) ≠ 0 := by
    intro hz
    rw [hz, zero_smul] at key
    exact hreg ((smul_eq_zero.mp key.symm).resolve_left hC2)
  refine ⟨hne, ?_⟩
  have := congrArg (fun q => (dF (v x))⁻¹ • q) key
  simp only [smul_smul, inv_mul_cancel₀ hne, one_smul] at this
  rw [this, div_eq_inv_mul]

/-- CHECK 3. In one distance coordinate the condition on the tangents to a level is empty:
every positive regular ψ solving the Poisson equation on an open interval has a flat witness. -/
theorem flat_witness_one_coordinate {U : Set ℝ} (hU : IsOpen U) (hconv : Convex ℝ U)
    (G : ℝ) (ρ ψ : ℝ → ℝ) (hψ : ContDiffOn ℝ 2 ψ U) (hp : ∀ x ∈ U, 0 < ψ x)
    (hr : ∀ x ∈ U, gradient ψ x ≠ 0)
    (hΔ : ∀ x ∈ U, Laplacian.laplacian ψ x = -(4 * Real.pi * G * ρ x)) :
    ∃ φ, FlatSystem G U ρ ψ φ := by
  refine (flatSystem_regular_iff hU hconv G ρ ψ hψ hp hr).mpr ⟨hΔ, fun x hx t ht => ?_⟩
  have hf : fderiv ℝ ψ x ≠ 0 := by
    intro h
    apply hr x hx
    simp [gradient, h]
  have ht0 : t = 0 := by
    by_contra hne
    apply hf
    apply ContinuousLinearMap.ext_ring
    have h1 : fderiv ℝ ψ x t = t * fderiv ℝ ψ x 1 := by
      rw [← smul_eq_mul, ← map_smul, smul_eq_mul, mul_one]
    rw [h1] at ht
    simpa using (mul_eq_zero.mp ht).resolve_left hne
  simp [ht0]

/-- CHECK 3, member: ψ(x) = x on (0, ∞) with zero source. -/
example (G : ℝ) : ∃ φ, FlatSystem G (Ioi (0:ℝ)) (fun _ => 0) id φ := by
  have hgrad (x : ℝ) : gradient (id : ℝ → ℝ) x = 1 := by simp [gradient_eq_deriv']
  apply flat_witness_one_coordinate isOpen_Ioi (convex_Ioi 0) G _ id (by fun_prop)
    (fun x hx => hx) (fun x _ => by rw [hgrad]; exact one_ne_zero)
  intro x _
  rw [InnerProductSpace.laplacian_eq_iteratedDeriv_real]
  simp [iteratedDeriv_succ]

section Exp
variable {ι : Type*} [Fintype ι]
/-- CHECK 4. The conclusion of the admitted lemma is false for every member of its class:
so the admitted step carries the whole exclusion. -/
theorem constant_segment_impossible (a : ι → E) (c : ι → ℝ) (hc : ∀ i, 0 < c i)
    (ha : Submodule.span ℝ (Set.range a) = ⊤) :
    ¬ ∃ x v : E, v ≠ 0 ∧ expSource a c (x + v) = expSource a c x ∧
      expSource a c (x - v) = expSource a c x := by
  rintro ⟨x, v, hv, h1, h2⟩
  have := expSource_strict_midpoint a c hc ha x v hv
  linarith
end Exp

/-- CHECK 5. The whole-plane exclusion uses no alignment: the Poisson equation and the
energy equation alone exclude the pair. -/
theorem no_plane_pair_without_alignment (G : ℝ) (ρ q : ℂ → ℝ)
    (hq : ContDiff ℝ 2 q) (hρ : ∀ z, Laplacian.laplacian q z = 4 * Real.pi * G * ρ z)
    (hunb : ∀ M : ℝ, ∃ R : ℝ, M < Real.circleAverage q 0 R) :
    ¬ ∃ ψ φ : ℂ → ℝ, ContDiff ℝ 2 ψ ∧ ∀ z,
      Laplacian.laplacian ψ z = -(4 * Real.pi * G * ρ z) ∧ ‖gradient φ z‖ ^ 2 = 2 * ψ z := by
  rintro ⟨ψ, φ, hψ, hfield⟩
  have hψq : ContDiff ℝ 2 (ψ + q) := hψ.add hq
  have hΔ (z : ℂ) : Laplacian.laplacian (ψ + q) z = 0 := by
    rw [hψ.contDiffAt.laplacian_add hq.contDiffAt, (hfield z).1, hρ]
    ring
  obtain ⟨R, hR⟩ := hunb ((ψ + q) 0)
  have hharm : InnerProductSpace.HarmonicOnNhd (ψ + q) (Metric.closedBall 0 |R|) := by
    intro z _
    exact ⟨hψq.contDiffAt, Filter.Eventually.of_forall hΔ⟩
  have hle : Real.circleAverage q 0 R ≤ Real.circleAverage (ψ + q) 0 R := by
    apply Real.circleAverage_mono hq.continuous.continuousOn.circleIntegrable'
      hψq.continuous.continuousOn.circleIntegrable'
    intro z _
    have he := (hfield z).2
    simp only [Pi.add_apply]
    linarith [sq_nonneg ‖gradient φ z‖]
  rw [hharm.circleAverage_eq] at hle
  exact (not_lt_of_ge hle) hR

/-- CHECK 6. J's sign test holds for every two sites, linked or not, with no separation and
no grain: the link hypothesis of grain_far_side is not used. -/
theorem sign_test_any_pair {ι : Type*} {C : ℝ} (hc : C ≠ 0) (v : ι → E) (i j : ι) :
    (0 < 1-‖v i‖^2/C^2 ∧ 1-‖v j‖^2/C^2 < 0 ↔
      ‖v i‖^2/2 < C^2/2 ∧ C^2/2 < ‖v j‖^2/2) := by
  have hC := sq_pos_of_ne_zero hc
  rw [sub_pos, div_lt_one hC, sub_neg, one_lt_div hC]
  constructor <;> rintro ⟨a,b⟩ <;> constructor <;> linarith

/-- CHECK 7, member of hz_trace (constant fields). -/
example (x : E) : HZAt (fun _ : E => (1:ℝ)) (fun _ => (0 : Cov E)) x := by
  apply hz_trace (U := univ) (fun y _ u => ?_) (by simp) (fun u => ?_)
  · ext z; simp [defect, curlV]
  · have : (fun y : E => defect (fun _ : E => (1:ℝ)) (fun _ => (0 : Cov E)) y u) = fun _ => 0 := by
      funext y; ext z; simp [defect, curlV]
    rw [this]
    exact continuousWithinAt_const

/-- CHECK 8. hz_forms' second conjunct also follows from R = 0 alone (CHECK 2), so both
conjuncts of hz_forms hold under the defect at u = V. -/
example {C : ℝ} (hC : C ≠ 0) (s : E → Ruler E) (v : E → E) (D : Set E)
    (hR : ∀ x ∈ D, defect (fun y => share C (s y) (v y)) (beta s v) x (v x) = 0) :
    (∀ k, EqOn (Qk k C s v) (Q C s v) D) ∧
      ∀ x ∈ D, share C (s x) (v x) = 0 → fderiv ℝ (fun y => share C (s y) (v y)) x ≠ 0 →
        ∃ r : ℝ, beta s v x = r • fderiv ℝ (fun y => share C (s y) (v y)) x :=
  ⟨fun k x hx => (forms_agree_iff_R hC s v x).mpr (hR x hx) k,
   fun x hx h0 hreg => ⟨_, (regular_zero_of_R hC s v x (hR x hx) h0 hreg).2⟩⟩

end PastZero

#print axioms PastZero.forms_agree_iff_R
#print axioms PastZero.regular_zero_of_R
#print axioms PastZero.flat_witness_one_coordinate
#print axioms PastZero.constant_segment_impossible
#print axioms PastZero.no_plane_pair_without_alignment
#print axioms PastZero.sign_test_any_pair
