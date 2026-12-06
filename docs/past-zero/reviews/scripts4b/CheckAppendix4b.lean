
/-! # CHECK-PAST-ZERO-4, checker B: the checker's Lean (appended to a copy of the draft)

Mathematics about the draft's definitions only; it carries no physics.
CHECK B1, B2: in one distance coordinate a flat witness of one source is fixed, on a
connected open interval, by the value and slope of ψ at one place and the sign of φ'.
CHECK B3: for one source, one zero and one orientation, two different slopes (member).
CHECK B4: `unit_normal_derivative`'s second conjunct is `unit_coordinate_normal_lines`'s first.
CHECK B5: `focal_normal` (ii) uses only hf.
CHECK B6: a member of `flatSystem_unit_coordinate`'s class (the affine witness).
-/

namespace PastZero
open Set Filter
open scoped Topology

section CheckB1
/-- CHECK B1. One distance coordinate: two flat witnesses of the same source on a
connected open set with the same value and slope of ψ at one place have the same ψ
(and the same slope) everywhere on it. -/
theorem checkB_one_coordinate_psi_unique {D : Set ℝ} (hD : IsOpen D) (hc : IsPreconnected D)
    {z : ℝ} (hz : z ∈ D) (G : ℝ) (ρ ψ₁ ψ₂ φ₁ φ₂ : ℝ → ℝ)
    (h₁ : FlatSystem G D ρ ψ₁ φ₁) (h₂ : FlatSystem G D ρ ψ₂ φ₂)
    (hv : ψ₁ z = ψ₂ z) (hd : deriv ψ₁ z = deriv ψ₂ z) :
    ∀ x ∈ D, ψ₁ x = ψ₂ x ∧ deriv ψ₁ x = deriv ψ₂ x := by
  obtain ⟨dif1, -, c1⟩ := (contDiffOn_succ_iff_deriv_of_isOpen (n := 1) hD).1 h₁.1
  obtain ⟨dif2, -, c2⟩ := (contDiffOn_succ_iff_deriv_of_isOpen (n := 1) hD).1 h₂.1
  have dd1 : DifferentiableOn ℝ (deriv ψ₁) D := c1.differentiableOn (by norm_num)
  have dd2 : DifferentiableOn ℝ (deriv ψ₂) D := c2.differentiableOn (by norm_num)
  have hdd (x : ℝ) (hx : x ∈ D) : deriv (deriv ψ₁) x = deriv (deriv ψ₂) x := by
    have e1 := (h₁.2.2 x hx).1
    have e2 := (h₂.2.2 x hx).1
    rw [InnerProductSpace.laplacian_eq_iteratedDeriv_real, iteratedDeriv_succ,
      iteratedDeriv_one] at e1 e2
    rw [e1, e2]
  let g := fun x => deriv ψ₁ x - deriv ψ₂ x
  have gdiff : DifferentiableOn ℝ g D := dd1.sub dd2
  have g0 : EqOn (deriv g) 0 D := by
    intro x hx
    have a1 := (dd1 x hx).differentiableAt (hD.mem_nhds hx)
    have a2 := (dd2 x hx).differentiableAt (hD.mem_nhds hx)
    change deriv (fun x => deriv ψ₁ x - deriv ψ₂ x) x = 0
    rw [deriv_fun_sub a1 a2, hdd x hx, sub_self]
  have slope (x : ℝ) (hx : x ∈ D) : deriv ψ₁ x = deriv ψ₂ x := by
    have := hD.is_const_of_deriv_eq_zero hc gdiff g0 hx hz
    change deriv ψ₁ x - deriv ψ₂ x = deriv ψ₁ z - deriv ψ₂ z at this
    linarith
  let h := fun x => ψ₁ x - ψ₂ x
  have hdiff : DifferentiableOn ℝ h D := dif1.sub dif2
  have h0 : EqOn (deriv h) 0 D := by
    intro x hx
    have a1 := (dif1 x hx).differentiableAt (hD.mem_nhds hx)
    have a2 := (dif2 x hx).differentiableAt (hD.mem_nhds hx)
    change deriv (fun x => ψ₁ x - ψ₂ x) x = 0
    rw [deriv_fun_sub a1 a2, slope x hx, sub_self]
  intro x hx
  refine ⟨?_, slope x hx⟩
  have := hD.is_const_of_deriv_eq_zero hc hdiff h0 hx hz
  change ψ₁ x - ψ₂ x = ψ₁ z - ψ₂ z at this
  linarith

/-- CHECK B2. With ψ positive on the connected open set and the same sign of φ' at the
one place, the two witnesses have the same velocity φ' everywhere on it. -/
theorem checkB_one_coordinate_velocity_unique {D : Set ℝ} (hD : IsOpen D) (hc : IsPreconnected D)
    {z : ℝ} (hz : z ∈ D) (G : ℝ) (ρ ψ₁ ψ₂ φ₁ φ₂ : ℝ → ℝ)
    (h₁ : FlatSystem G D ρ ψ₁ φ₁) (h₂ : FlatSystem G D ρ ψ₂ φ₂)
    (hv : ψ₁ z = ψ₂ z) (hd : deriv ψ₁ z = deriv ψ₂ z) (hpos : ∀ x ∈ D, 0 < ψ₁ x)
    (hsign : 0 < deriv φ₁ z * deriv φ₂ z) :
    ∀ x ∈ D, deriv φ₁ x = deriv φ₂ x := by
  have same := checkB_one_coordinate_psi_unique hD hc hz G ρ ψ₁ ψ₂ φ₁ φ₂ h₁ h₂ hv hd
  have en (φ ψ : ℝ → ℝ) (h : FlatSystem G D ρ ψ φ) (x : ℝ) (hx : x ∈ D) :
      deriv φ x ^ 2 = 2 * ψ x := by
    have e := (h.2.2 x hx).2.1
    rwa [gradient_eq_deriv', Real.norm_eq_abs, sq_abs] at e
  obtain ⟨-, -, k1⟩ := (contDiffOn_succ_iff_deriv_of_isOpen (n := 1) hD).1 h₁.2.1
  obtain ⟨-, -, k2⟩ := (contDiffOn_succ_iff_deriv_of_isOpen (n := 1) hD).1 h₂.2.1
  let k := fun x => deriv φ₁ x * deriv φ₂ x
  have kc : ContinuousOn k D := k1.continuousOn.mul k2.continuousOn
  have sq (x : ℝ) (hx : x ∈ D) : deriv φ₁ x ^ 2 = deriv φ₂ x ^ 2 := by
    rw [en φ₁ ψ₁ h₁ x hx, en φ₂ ψ₂ h₂ x hx, (same x hx).1]
  have kne (x : ℝ) (hx : x ∈ D) : k x ≠ 0 := by
    intro h0
    have e1 := en φ₁ ψ₁ h₁ x hx
    have e2 := sq x hx
    have p := hpos x hx
    change deriv φ₁ x * deriv φ₂ x = 0 at h0
    rcases mul_eq_zero.mp h0 with h | h
    · rw [h] at e1; nlinarith
    · rw [h] at e2; rw [e2] at e1; nlinarith
  have kpos (x : ℝ) (hx : x ∈ D) : 0 < k x := by
    by_contra hneg
    push Not at hneg
    have hlt : k x < 0 := lt_of_le_of_ne hneg (kne x hx)
    have hiv := hc.intermediate_value hx hz kc
    obtain ⟨y, hy, hy0⟩ := hiv ⟨hlt.le, hsign.le⟩
    exact kne y hy hy0
  intro x hx
  have hk := kpos x hx
  have e := sq x hx
  change 0 < deriv φ₁ x * deriv φ₂ x at hk
  rcases sq_eq_sq_iff_eq_or_eq_neg.mp e with h | h
  · exact h
  · rw [h] at hk; nlinarith [sq_nonneg (deriv φ₂ x)]
end CheckB1

/-- CHECK B3 (member). One source (exp), one zero z, one orientation (φ' > 0), and two
different slopes of ψ at z: two different flat witnesses. -/
example (z C G : ℝ) (hC : C ≠ 0) :
    ∃ (D₁ D₂ : Set ℝ) (ψ₁ φ₁ ψ₂ φ₂ : ℝ → ℝ), z ∈ D₁ ∧ z ∈ D₂ ∧
      FlatSystem G D₁ Real.exp ψ₁ φ₁ ∧ FlatSystem G D₂ Real.exp ψ₂ φ₂ ∧
      ψ₁ z = C^2/2 ∧ ψ₂ z = C^2/2 ∧ (∀ x ∈ D₁, 0 < deriv φ₁ x) ∧
      (∀ x ∈ D₂, 0 < deriv φ₂ x) ∧ deriv ψ₁ z ≠ deriv ψ₂ z := by
  obtain ⟨D₁, ψ₁, φ₁, -, h1, -, s1, v1, d1, r1, -⟩ := local_flat_prescribed_zero isOpen_univ
    (mem_univ z) Real.exp Real.continuous_exp.continuousOn C G 1 hC one_ne_zero
  obtain ⟨D₂, ψ₂, φ₂, -, h2, -, s2, v2, d2, r2, -⟩ := local_flat_prescribed_zero isOpen_univ
    (mem_univ z) Real.exp Real.continuous_exp.continuousOn C G 2 hC two_ne_zero
  refine ⟨D₁, D₂, ψ₁, φ₁, ψ₂, φ₂, h1, h2, s1, s2, v1, v2, fun x hx => (r1 x hx).2.2,
    fun x hx => (r2 x hx).2.2, ?_⟩
  rw [d1, d2]; norm_num

section CheckB4
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] [FiniteDimensional ℝ E]
local instance : CompleteSpace E := FiniteDimensional.completeSpace ℝ E

/-- CHECK B4. Same hypotheses, same conclusion: `unit_normal_derivative`'s second
conjunct is the first conjunct of `unit_coordinate_normal_lines` (proof gate G2). -/
example {U : Set E} (hU : IsOpen U) {s : E → ℝ} (hs : ContDiffOn ℝ 2 s U)
    (hu : ∀ x ∈ U, ‖gradient s x‖ = 1) {x : E} (hx : x ∈ U) :
    fderiv ℝ (gradient s) x (gradient s x) = 0 :=
  (unit_coordinate_normal_lines hU hs hu hx).1

/-- CHECK B6 (member). The affine flat witness meets the hypotheses of
`flatSystem_unit_coordinate` on its convex half-space. -/
example (u : E) (hu : ‖u‖ = 1) (A G : ℝ) :
    ∃ s' : E → ℝ, ContDiffOn ℝ 2 s' {x | (InnerProductSpace.toDual ℝ E u) x < A} ∧
      ∀ x ∈ {x | (InnerProductSpace.toDual ℝ E u) x < A}, ‖gradient s' x‖ = 1 := by
  let s := ((InnerProductSpace.toDual ℝ E) u : E →L[ℝ] ℝ)
  have gn (x : E) : gradient s x = u := by simp [gradient, s]
  have hf : fderiv ℝ (fun x => s x) = fun _ => s := funext fun x => s.fderiv
  have hlap : ∀ x ∈ {x | s x < A},
      Laplacian.laplacian (fun x => s x) x = 4*Real.pi*G*(fun _ => (0:ℝ)) x := by
    intro x _
    simp [InnerProductSpace.laplacian_eq_iteratedFDeriv_stdOrthonormalBasis, hf,
      iteratedFDeriv_two_apply]
  have ho : IsOpen {x | s x < A} := isOpen_lt s.continuous continuous_const
  obtain ⟨sys, -⟩ := flat_tube_from_distance ho s (fun _ => 0) G A s.contDiff.contDiffOn
    (fun x _ => (gn x).symm ▸ hu) hlap (fun _ hx => hx)
  have hconv : Convex ℝ {x | s x < A} := convex_halfSpace_lt (s : E →ₗ[ℝ] ℝ).isLinear A
  obtain ⟨s', hs', hunit⟩ := flatSystem_unit_coordinate ho hconv
    (fun x hx => sub_pos.mpr hx) sys
  exact ⟨s', hs', fun x hx => (hunit x hx).1⟩

/-- CHECK B7 (member). The spanning hypothesis of `no_flatSystem_expSource` is needed:
the positive exponential of one linear form (one direction, which does not span when the
dimension is at least two) has a flat witness on an open set around every level z. -/
example (u : E) (hu : ‖u‖ = 1) (z C G : ℝ) (hC : C ≠ 0) :
    let s := ((InnerProductSpace.toDual ℝ E) u : E →L[ℝ] ℝ)
    ∃ (V : Set E) (ψ φ : E → ℝ), IsOpen V ∧ z • u ∈ V ∧
      FlatSystem G V (fun x => Real.exp (s x)) ψ φ := by
  intro s
  have gn (x : E) : gradient (⇑s) x = u := by simp [gradient, s]
  have hsz : s (z • u) = z := by
    simp [s, InnerProductSpace.toDual_apply_apply, hu]
  obtain ⟨D, f, g, hDo, hzD, -, sys, -, -, -, -⟩ := local_flat_prescribed_zero isOpen_univ
    (mem_univ z) Real.exp Real.continuous_exp.continuousOn C G 1 hC one_ne_zero
  have hV : IsOpen (s ⁻¹' D) := hDo.preimage s.continuous
  have hfc (x : E) (hx : x ∈ s ⁻¹' D) : ContDiffAt ℝ 2 f (s x) :=
    sys.1.contDiffAt (hDo.mem_nhds hx)
  have hgc (x : E) (hx : x ∈ s ⁻¹' D) : ContDiffAt ℝ 2 g (s x) :=
    sys.2.1.contDiffAt (hDo.mem_nhds hx)
  have hlin (x : E) : Laplacian.laplacian (⇑s) x = 0 := by
    have hf : fderiv ℝ (⇑s) = fun _ => s := funext fun x => s.fderiv
    simp [InnerProductSpace.laplacian_eq_iteratedFDeriv_stdOrthonormalBasis, hf,
      iteratedFDeriv_two_apply]
  have dcomp (h : ℝ → ℝ) (x : E) (hh : DifferentiableAt ℝ h (s x)) :
      fderiv ℝ (h ∘ ⇑s) x = deriv h (s x) • (s : E →L[ℝ] ℝ) :=
    (hh.hasDerivAt.comp_hasFDerivAt x s.hasFDerivAt).fderiv
  refine ⟨s ⁻¹' D, f ∘ ⇑s, g ∘ ⇑s, hV, by show s (z • u) ∈ D; rw [hsz]; exact hzD,
    ⟨sys.1.comp s.contDiff.contDiffOn (fun x hx => hx),
     sys.2.1.comp s.contDiff.contDiffOn (fun x hx => hx), fun x hx => ⟨?_, ?_, ?_⟩⟩⟩
  · have hc := laplacian_scalar_composition (s := ⇑s) (f := f) (x := x)
      s.contDiff.contDiffAt (hfc x hx)
    have e1 := (sys.2.2 (s x) hx).1
    rw [InnerProductSpace.laplacian_eq_iteratedDeriv_real, iteratedDeriv_succ,
      iteratedDeriv_one] at e1
    rw [gn, hu, hlin, e1] at hc
    rw [hc]
    ring
  · have d := dcomp g x ((hgc x hx).differentiableAt (by norm_num))
    have e := (sys.2.2 (s x) hx).2.1
    rw [gradient_eq_deriv', Real.norm_eq_abs, sq_abs] at e
    have gr : gradient (g ∘ ⇑s) x = deriv g (s x) • u := by
      rw [gradient, d, map_smul]
      congr 1
      simp [s]
    rw [gr, norm_smul, hu, mul_one, Real.norm_eq_abs, sq_abs, e]
    rfl
  · intro v w
    rw [dcomp f x ((hfc x hx).differentiableAt (by norm_num)),
      dcomp g x ((hgc x hx).differentiableAt (by norm_num))]
    simp only [smul_apply, smul_eq_mul]
    ring
end CheckB4

/-- CHECK B5. `focal_normal` (ii) needs only hf: 1 + t₀κ = 0 forces κ ≠ 0, so the
undivided equation 0·k = κ has no real solution. -/
example (κ t₀ : ℝ) (hf : 1 + t₀*κ = 0) : ¬∃ k : ℝ, (1+t₀*κ)*k = κ := by
  rintro ⟨k, h⟩
  rw [hf, zero_mul] at h
  rw [← h, mul_zero] at hf
  norm_num at hf

end PastZero

#print axioms PastZero.checkB_one_coordinate_psi_unique
#print axioms PastZero.checkB_one_coordinate_velocity_unique
