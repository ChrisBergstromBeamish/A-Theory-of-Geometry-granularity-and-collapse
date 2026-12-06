
/-! ## CHECK-PAST-ZERO-1: the checker's own statements (not part of the draft) -/
namespace PastZero
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- CHECK 1. The conclusion of `flux_cancel` gives its hypothesis `ht` back: with the share
not zero, the two are one statement (an algebraic rearrangement). -/
theorem flux_cancel_converse {C : ℝ} (hc : C ≠ 0) (s : Ruler E) (v : E)
    (p k : Cov E) (hn : share C s v ≠ 0)
    (h : (share C s v)⁻¹ • raiseH C s v p = s.symm (p - (C^2)⁻¹ • k)) :
    ∀ z, share C s v * k z = p v * s v z - p z * s v v := by
  intro z
  have h2 := congrArg (fun q => s q z) h
  simp only [raiseH, map_smul, map_sub, ContinuousLinearEquiv.apply_symm_apply,
    ContinuousLinearMap.smul_apply, ContinuousLinearMap.sub_apply, smul_eq_mul] at h2
  have hnum : s v v = (1 - share C s v) * C^2 := by simp [share, hc]
  rw [hnum]
  have hC2 : C^2 ≠ 0 := pow_ne_zero 2 hc
  field_simp at h2
  linear_combination h2

/-- CHECK 2. A member of `inverse_ruler` and of `flux_cancel` through the theorems themselves,
with a velocity that is not zero (any `v` with `⟪v,v⟫ ≠ C²`). -/
example [FiniteDimensional ℝ E] {C : ℝ} (hc : C ≠ 0) (v : E) (hn : share C Euclidean v ≠ 0)
    (p : Cov E) :
    Euclidean (raiseH C Euclidean v p) +
      (Euclidean v (raiseH C Euclidean v p) / (C^2 * share C Euclidean v)) • Euclidean v = p :=
  inverse_ruler hc Euclidean v (fun u z => by simp [Euclidean, real_inner_comm]) hn p

example [FiniteDimensional ℝ E] {C : ℝ} (hc : C ≠ 0) (v : E) (hn : share C Euclidean v ≠ 0)
    (p : Cov E) :
    (share C Euclidean v)⁻¹ • raiseH C Euclidean v p =
      Euclidean.symm (p - (C^2)⁻¹ • ((share C Euclidean v)⁻¹ •
        (p v • Euclidean v - (Euclidean v v) • p))) :=
  flux_cancel hc Euclidean v p _ hn (fun z => by
    simp only [ContinuousLinearMap.smul_apply, ContinuousLinearMap.sub_apply, smul_eq_mul]
    field_simp)

/-- CHECK 3. Two conjuncts of the draft hold with no hypothesis at all: `two_readings`'s third
conjunct and `reading_limits`'s second conjunct, and `regional_amounts` holds for every nonzero
divisor, whatever it is. -/
example (N : ℝ) : ∀ m : ℝ, ((1:ℝ) * m = N ↔ m = N) := by simp
example (N : ℝ) : Tendsto (fun _ : ℝ => N) (𝓝[>] 0) (𝓝 N) := tendsto_const_nhds
example (K G N x : ℝ) (hx : x ≠ 0) : (K = G * N ↔ K / x = G * (N / x)) := by
  constructor
  · intro h; rw [h]; ring
  · intro h; field_simp at h; linarith

section Regional2
variable [FiniteDimensional ℝ E] [MeasurableSpace E] [BorelSpace E]

/-- CHECK 4. The STOP follows from `stationary_source`: `Through` forces every regional total
inside its neighbourhood to be the same at every moment. -/
theorem through_forces_stationary {C G : ℝ} (hg : G ≠ 0) {U : Set E} {z : E}
    {s₀ : ℝ → E → Ruler E} {v₀ : ℝ → E → E} {N : ℝ → Set E → ℝ}
    (h : Through C G U z s₀ v₀ N) :
    ∃ D : Set E, IsOpen D ∧ z ∈ D ∧ ∀ t u : ℝ, Regions D (fun B => N t B = N u B) := by
  obtain ⟨D, s, v, hD, -, hz, -, -, -, -, -, -, -, -, hfam⟩ := h
  exact ⟨D, hD, hz, fun t u => stationary_source hg D s v N hfam t u⟩

/-- CHECK 5. With the source as supplied data, `familyTotals` constrains no family with constant
rulers and a velocity with two continuous derivatives: the source it defines meets it. -/
theorem familyTotals_own_source {C G : ℝ} (hg : G ≠ 0) (σ : Ruler E) (v : E → E)
    (hv : ContDiff ℝ 2 v) :
    familyTotals C G univ (fun _ => σ) v
      (fun B => C^2 * (∫ x in B, div (fun y => (J σ / 2) • Q C (fun _ => σ) v y) x) /
        (4 * Real.pi * G)) := by
  set Y : E → E := fun y => (J σ / 2) • Q C (fun _ => σ) v y with hY
  have hQ : ∀ x, ContDiffAt ℝ 1 (Q C (fun _ => σ) v) x := fun x =>
    regular_flux C (fun _ => σ) v x contDiffAt_const hv.contDiffAt
  have hY1 : ContDiff ℝ 1 Y := contDiff_iff_contDiffAt.mpr fun x => (hQ x).const_smul _
  have hcont : Continuous (div Y) := by
    have hfd : Continuous (fderiv ℝ Y) := hY1.continuous_fderiv one_ne_zero
    let T : (E →L[ℝ] E) →ₗ[ℝ] ℝ := (LinearMap.trace ℝ E).comp (ContinuousLinearMap.coeLM ℝ)
    have hT : Continuous T := LinearMap.continuous_of_finiteDimensional T
    exact hT.comp hfd
  refine ⟨fun x _ => (hY1.differentiable one_ne_zero) x, ?_⟩
  intro B _ hbd hm
  refine ⟨?_, ?_⟩
  · have hK : IsCompact (closure B) := hbd.isCompact_closure
    exact (hcont.continuousOn.integrableOn_compact hK).mono_set subset_closure
  · have hpi : Real.pi ≠ 0 := Real.pi_ne_zero
    field_simp
    rfl

/-- CHECK 6. `Through` is not empty: a member, written out, with flat rulers and the velocity
`C (1 + ⟪y,e⟫) e`, share `1 − (1 + ⟪y,e⟫)²`, zero at `z = 0`, positive on `U`, negative just past
`z`, with the source the regional law defines (the same at every moment). Data chosen to meet the
statement; it is not offered as physics. -/
theorem through_member {C G : ℝ} (hc : C ≠ 0) (hg : G ≠ 0) (e : E) (he : ‖e‖ = 1) :
    Through C G {y | -1 < inner ℝ y e ∧ inner ℝ y e < 0} 0
      (fun _ _ => (Euclidean : Ruler E)) (fun _ y => (C * (1 + inner ℝ y e)) • e)
      (fun _ B => C^2 * (∫ x in B, div (fun y => (J (Euclidean : Ruler E) / 2) •
        Q C (fun _ => Euclidean) (fun y => (C * (1 + inner ℝ y e)) • e) y) x) /
        (4 * Real.pi * G)) := by
  set v : E → E := fun y => (C * (1 + inner ℝ y e)) • e with hvdef
  have hee : inner ℝ e e = (1:ℝ) := by rw [real_inner_self_eq_norm_sq, he]; norm_num
  have hsh : ∀ y, share C (Euclidean : Ruler E) (v y) = 1 - (1 + inner ℝ y e)^2 := by
    intro y
    simp only [share, Euclidean, hvdef, LinearIsometryEquiv.coe_toContinuousLinearEquiv,
      InnerProductSpace.toDual_apply_apply, real_inner_smul_left, real_inner_smul_right, hee]
    field_simp
  have hv : ContDiff ℝ 2 v := by
    simp only [hvdef]
    exact (contDiff_const.mul (contDiff_const.add (contDiff_id.inner ℝ contDiff_const))).smul
      contDiff_const
  have hsm : ∀ m : ℝ, inner ℝ (m • e) e = m := by
    intro m; rw [real_inner_smul_left, hee, mul_one]
  refine ⟨univ, fun _ => Euclidean, v, isOpen_univ, (convex_univ).isConnected univ_nonempty,
    mem_univ _, ?_, ?_, ?_, ?_, fun _ => ⟨fun _ _ => rfl, fun _ _ => rfl⟩, ?_, contDiffOn_const,
    hv.contDiffOn, fun _ => familyTotals_own_source hg Euclidean v hv⟩
  · rw [Metric.mem_closure_iff]
    intro ε hε
    have hm : 0 < min (ε/2) (1/2:ℝ) := lt_min (by linarith) (by norm_num)
    refine ⟨(-(min (ε/2) (1/2))) • e, ⟨⟨?_, ?_⟩, mem_univ _⟩, ?_⟩
    · rw [hsm]; have := min_le_right (ε/2) (1/2:ℝ); linarith
    · rw [hsm]; linarith
    · rw [dist_zero_left, norm_smul, he, mul_one, Real.norm_eq_abs, abs_neg, abs_of_pos hm]
      have := min_le_left (ε/2) (1/2:ℝ); linarith
  · show share C Euclidean (v 0) = 0
    rw [hsh]; simp
  · rw [Metric.mem_closure_iff]
    intro ε hε
    have hm : 0 < min (ε/2) (1/2:ℝ) := lt_min (by linarith) (by norm_num)
    refine ⟨(min (ε/2) (1/2)) • e, ⟨mem_univ _, ?_⟩, ?_⟩
    · show share C Euclidean (v _) < 0
      rw [hsh, hsm]; nlinarith
    · rw [dist_zero_left, norm_smul, he, mul_one, Real.norm_eq_abs, abs_of_pos hm]
      have := min_le_left (ε/2) (1/2:ℝ); linarith
  · rintro x ⟨⟨h1, h2⟩, -⟩
    show 0 < share C Euclidean (v x)
    rw [hsh]; nlinarith
  · intro x _
    refine ⟨fun a b => ?_, fun a ha => ?_⟩
    · simp only [Euclidean, LinearIsometryEquiv.coe_toContinuousLinearEquiv,
        InnerProductSpace.toDual_apply_apply]
      exact real_inner_comm _ _
    · simp only [Euclidean, LinearIsometryEquiv.coe_toContinuousLinearEquiv,
        InnerProductSpace.toDual_apply_apply]
      exact real_inner_self_pos.mpr ha

/-- CHECK 7. A member of `exterior_iff` with a velocity that is not zero, a share that is not
constant and a shared time that is not constant: on `U = {-1 < ⟪e,y⟫ < 0}`, the velocity
`C (1 + ⟪e,y⟫) e`, share `1 − (1 + ⟪e,y⟫)²`, and `w = −log(−⟪e,y⟫(2 + ⟪e,y⟫))/(2C)`. -/
theorem exterior_member {C : ℝ} (hc : C ≠ 0) (e : E) (he : ‖e‖ = 1) :
    IsOpen {y : E | -1 < inner ℝ e y ∧ inner ℝ e y < 0} ∧
    (∀ x ∈ {y : E | -1 < inner ℝ e y ∧ inner ℝ e y < 0},
      0 < share C (Euclidean : Ruler E) ((C * (1 + inner ℝ e x)) • e)) ∧
    (∀ x ∈ {y : E | -1 < inner ℝ e y ∧ inner ℝ e y < 0},
      DifferentiableAt ℝ (fun y => share C (Euclidean : Ruler E) ((C * (1 + inner ℝ e y)) • e)) x) ∧
    (∀ x ∈ {y : E | -1 < inner ℝ e y ∧ inner ℝ e y < 0},
      ContDiffAt ℝ 2 (fun y : E => -(Real.log (-(inner ℝ e y) * (2 + inner ℝ e y))) / (2 * C)) x) ∧
    (∀ x ∈ {y : E | -1 < inner ℝ e y ∧ inner ℝ e y < 0},
      beta (fun _ => (Euclidean : Ruler E)) (fun y => (C * (1 + inner ℝ e y)) • e) x =
        (C^2 * share C (Euclidean : Ruler E) ((C * (1 + inner ℝ e x)) • e)) •
          fderiv ℝ (fun y : E => -(Real.log (-(inner ℝ e y) * (2 + inner ℝ e y))) / (2 * C)) x) := by
  have hee : inner ℝ e e = (1:ℝ) := by rw [real_inner_self_eq_norm_sq, he]; norm_num
  have hsh : ∀ y : E, share C (Euclidean : Ruler E) ((C * (1 + inner ℝ e y)) • e) =
      1 - (1 + inner ℝ e y)^2 := by
    intro y
    simp only [share, Euclidean, LinearIsometryEquiv.coe_toContinuousLinearEquiv,
      InnerProductSpace.toDual_apply_apply, real_inner_smul_left, real_inner_smul_right, hee]
    field_simp
  have hL : Continuous (fun y : E => inner ℝ e y) := (innerSL ℝ e).continuous
  have hopen : IsOpen {y : E | -1 < inner ℝ e y ∧ inner ℝ e y < 0} := by
    rw [Set.setOf_and]
    exact (isOpen_lt (continuous_const : Continuous fun _ : E => (-1:ℝ)) hL).inter
      (isOpen_lt hL (continuous_const : Continuous fun _ : E => (0:ℝ)))
  have hI : ∀ x : E, HasFDerivAt (fun y : E => inner ℝ e y) (innerSL ℝ e) x :=
    fun x => (innerSL ℝ e).hasFDerivAt
  refine ⟨hopen, ?_, ?_, ?_, ?_⟩
  · rintro x ⟨h1, h2⟩
    rw [hsh]; nlinarith
  · intro x _
    have : (fun y => share C (Euclidean : Ruler E) ((C * (1 + inner ℝ e y)) • e)) =
        fun y => 1 - (1 + inner ℝ e y)^2 := funext hsh
    rw [this]
    exact (differentiableAt_const _).sub (((differentiableAt_const _).add
      (hI x).differentiableAt).pow 2)
  · rintro x ⟨h1, h2⟩
    have hpos : 0 < -(inner ℝ e x) * (2 + inner ℝ e x) := by nlinarith
    have hg : ContDiffAt ℝ 2 (fun y : E => -(inner ℝ e y) * (2 + inner ℝ e y)) x :=
      ((innerSL ℝ e).contDiff.contDiffAt.neg).mul
        (contDiffAt_const.add (innerSL ℝ e).contDiff.contDiffAt)
    exact ((hg.log hpos.ne').neg).div_const _
  · rintro x ⟨h1, h2⟩
    have hpos : 0 < -(inner ℝ e x) * (2 + inner ℝ e x) := by nlinarith
    have hg : HasFDerivAt (fun y : E => -(inner ℝ e y) * (2 + inner ℝ e y))
        ((-(inner ℝ e x)) • innerSL ℝ e + (2 + inner ℝ e x) • (-(innerSL ℝ e))) x :=
      ((hI x).neg).mul ((hI x).const_add 2)
    have h0 := HasFDerivAt.mul_const (HasFDerivAt.neg (hg.log hpos.ne')) (2 * C)⁻¹
    have hw : HasFDerivAt (fun y : E => -(Real.log (-(inner ℝ e y) * (2 + inner ℝ e y))) / (2 * C))
        ((2 * C)⁻¹ • -((-(inner ℝ e x) * (2 + inner ℝ e x))⁻¹ •
          ((-(inner ℝ e x)) • innerSL ℝ e + (2 + inner ℝ e x) • (-(innerSL ℝ e))))) x := by
      convert h0 using 1
      funext y
      simp [div_eq_mul_inv]
    rw [hw.fderiv, hsh]
    ext z
    simp only [beta, Euclidean, LinearIsometryEquiv.coe_toContinuousLinearEquiv,
      InnerProductSpace.toDual_apply_apply, real_inner_smul_left,
      ContinuousLinearMap.smul_apply, ContinuousLinearMap.add_apply, ContinuousLinearMap.neg_apply,
      innerSL_apply_apply, smul_eq_mul]
    have ha : -(inner ℝ e x) ≠ 0 := by linarith
    have ha' : inner ℝ e x ≠ 0 := h2.ne
    have hb : 2 + inner ℝ e x ≠ 0 := by linarith
    field_simp
    ring

example {C G : ℝ} (hc : C ≠ 0) (e : E) (he : ‖e‖ = 1) (a : E → E) (N : Set E → ℝ) :
    platformLaw C G {y : E | -1 < inner ℝ e y ∧ inner ℝ e y < 0}
      (fun x => Real.sqrt (share C ((fun _ => (Euclidean : Ruler E)) x)
        ((fun y => (C * (1 + inner ℝ e y)) • e) x)))
      (fun _ => Euclidean) (fun y => (C * (1 + inner ℝ e y)) • e) a N ↔
    (∀ x ∈ {y : E | -1 < inner ℝ e y ∧ inner ℝ e y < 0},
      a x = (C^2 / 2) • Q C (fun _ => Euclidean) (fun y => (C * (1 + inner ℝ e y)) • e) x) ∧
      familyTotals C G {y : E | -1 < inner ℝ e y ∧ inner ℝ e y < 0} (fun _ => Euclidean)
        (fun y => (C * (1 + inner ℝ e y)) • e) N := by
  obtain ⟨ho, hp, hd, hw, ht⟩ := exterior_member hc e he
  exact exterior_iff hc _ ho _ _ a N _ hp hd hw ht

end Regional2
end PastZero

#print axioms PastZero.flux_cancel_converse
#print axioms PastZero.through_forces_stationary
#print axioms PastZero.familyTotals_own_source
#print axioms PastZero.through_member
#print axioms PastZero.exterior_member
