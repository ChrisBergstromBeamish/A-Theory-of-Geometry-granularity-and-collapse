
/-! ## CHECK-PAST-ZERO-5, checker B: appendix (appended to a copy of the draft).
Mathematics about the draft's own definitions and theorems. It carries no physics: every
physical reading is the draft's (HC, HP, HV, the clock calibration), labelled there. -/
namespace PastZero
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- CHECK B1. Reversed Example II (a = 1, v = C√(L/r), the family moving outward): from any
0 < p < L the comoving path is constructed through L and on to 2L; it is at L at the family
time 2(L√L − p√p)/(3C√L); its own clock runs at the rate 1 (u = 0), so Δτ = ΔT. One statement
for what the reply obtains by substitution into `positive_speed_crossing`, `reversed_comoving`
and `distinguished_rates`. -/
theorem checkB_reversed_comoving_crossing {C L p : ℝ} (hC : 0 < C) (hL : 0 < L)
    (hp : 0 < p) (hpL : p < L) :
    ∃ r : ℝ → ℝ, ∃ Ts T₁ : ℝ, 0 < Ts ∧ Ts < T₁ ∧ r 0 = p ∧ r Ts = L ∧ r T₁ = 2 * L ∧
      (∀ t ∈ Icc 0 T₁, HasDerivAt r (C * Real.sqrt (L / r t)) t) ∧
      Ts = 2 * (L * Real.sqrt L - p * Real.sqrt p) / (3 * C * Real.sqrt L) ∧
      OutwardRadial.rate (fun _ => 0) L = 1 := by
  have hc : ContinuousOn (fun x : ℝ => C * Real.sqrt (L / x)) (Ioi 0) :=
    continuousOn_const.mul (Real.continuous_sqrt.comp_continuousOn
      (continuousOn_const.div continuousOn_id (fun x hx => ne_of_gt hx)))
  have hs : ∀ x ∈ Ioi (0:ℝ), 0 < C * Real.sqrt (L / x) :=
    fun x hx => mul_pos hC (Real.sqrt_pos.2 (div_pos hL hx))
  have h2L : (2 * L) ∈ Ioi (0:ℝ) := by simp only [mem_Ioi]; linarith
  obtain ⟨r, h0, hpos, hlt, hr0, hrR, hr1, hd, -⟩ :=
    OutwardRadial.positive_speed_crossing isOpen_Ioi (convex_Ioi 0) hc hs
      (show p ∈ Ioi (0:ℝ) from hp) h2L hpL (by linarith)
  refine ⟨r, _, _, hpos, hlt, hr0, hrR, hr1, hd, ?_, ?_⟩
  · have hI := OutwardRadial.reversed_comoving hC hL hp hL
    show (∫ x in p..L, 1 / (C * Real.sqrt (L / x))) = _
    rw [hI]
    ring
  · simp [OutwardRadial.rate]

/-- CHECK B5 (vocabulary). The draft's radial clock rate is its own line element: `properStep`
(the family's line element −C²dT² + σ(dx − V dT, dx − V dT), line 2431) evaluated on a radial
step with relative fraction u (dx = (v + Cu/a) dT, σ = a² on the line) is dT · `rate` u. So the
light paths (u = ±1) are the steps on which it is zero. -/
theorem checkB_rate_from_properStep {C a v u dT : ℝ} (hC : C ≠ 0) (ha : a ≠ 0) (hT : 0 ≤ dT)
    (r : ℝ) :
    properStep C (fun x y : ℝ => a^2 * x * y) v ((v + C*u/a) * dT) dT =
      dT * OutwardRadial.rate (fun _ => u) r := by
  simp only [properStep, OutwardRadial.rate, smul_eq_mul]
  have h : (C^2 * dT^2 - a^2 * ((v + C*u/a) * dT - dT * v) * ((v + C*u/a) * dT - dT * v)) / C^2
      = dT^2 * (1 - u^2) := by
    field_simp
    ring
  rw [h, Real.sqrt_mul (sq_nonneg dT), Real.sqrt_sq hT]

/-- CHECK B4a. The moving round member of `moving_round_crossing` at its event (T = 0, radius R):
along every differentiable radial path ρ through the event, Φ(T) = k(T)ρ(T)² − k(T)r(T)² −
(((C−T)/C)² − 1), which is the share there (CHECK B4b), has the derivative
2k(0)R(ρ′(0) + C) + 2/C at the event. Whenever ρ′(0) > −C − 1/(k(0)RC) it passes from negative
to positive there. The comoving path (ρ′(0) = −C) and the outward-relative light path (grid
velocity V + C = 0 at the event) are two such paths. -/
theorem checkB_moving_event_paths {C R k₁ ρ₁ : ℝ} (hC : 0 < C) (hR : 0 < R)
    (k : ℝ → ℝ) (hk0 : 0 < k 0) (hkd : HasDerivAt k k₁ 0)
    (ρ : ℝ → ℝ) (hρ0 : ρ 0 = R) (hρd : HasDerivAt ρ ρ₁ 0)
    (hfast : -C - 1 / (k 0 * R * C) < ρ₁) :
    let r := fun T : ℝ => R - C*T + T^2/2
    let Φ := fun T : ℝ => k T * (ρ T)^2 - k T * (r T)^2 - (((C-T)/C)^2 - 1)
    Φ 0 = 0 ∧ HasDerivAt Φ (2 * k 0 * R * (ρ₁ + C) + 2 / C) 0 ∧
      0 < 2 * k 0 * R * (ρ₁ + C) + 2 / C ∧
      ∀ᶠ T in 𝓝 0, (Φ T < 0 ↔ T < 0) ∧ (0 < Φ T ↔ 0 < T) := by
  intro r Φ
  have hr : HasDerivAt r (-C) 0 := by
    have h := (((hasDerivAt_id' (x := (0:ℝ))).const_mul C).const_sub R).add
      (((hasDerivAt_id' (x := (0:ℝ))).pow 2).div_const 2)
    exact h.congr_deriv (by simp)
  have hN : HasDerivAt (fun T : ℝ => ((C-T)/C)^2 - 1) (-2/C) 0 := by
    have h := ((((hasDerivAt_id' (x := (0:ℝ))).const_sub C).div_const C).pow 2).sub_const 1
    refine h.congr_deriv ?_
    rw [sub_zero, div_self hC.ne']
    ring
  have hr0 : r 0 = R := by simp [r]
  have hΦ0 : Φ 0 = 0 := by
    simp only [Φ, hρ0, hr0]
    rw [sub_zero, div_self hC.ne']
    ring
  have hd : HasDerivAt Φ (2 * k 0 * R * (ρ₁ + C) + 2 / C) 0 := by
    have h := ((hkd.mul (hρd.pow 2)).sub (hkd.mul (hr.pow 2))).sub hN
    refine h.congr_deriv ?_
    simp only [Pi.pow_apply, hρ0, hr0]
    field_simp
    ring
  have hA : 0 < k 0 * R * C := by positivity
  have hlt : (-1) / (k 0 * R * C) < ρ₁ + C := by rw [neg_div]; linarith
  have key : 0 < k 0 * R * C * (ρ₁ + C) + 1 := by
    have := (div_lt_iff₀ hA).mp hlt
    linarith
  have hval : 2 * k 0 * R * (ρ₁ + C) + 2 / C = (2 / C) * (k 0 * R * C * (ρ₁ + C) + 1) := by
    field_simp
  have hpos : 0 < 2 * k 0 * R * (ρ₁ + C) + 2 / C := by
    rw [hval]; exact mul_pos (div_pos two_pos hC) key
  refine ⟨hΦ0, hd, hpos, ?_⟩
  have pos : 0 < deriv Φ 0 := by rw [hd.deriv]; exact hpos
  have sig := eventually_nhdsWithin_sign_eq_of_deriv_pos pos hΦ0
  filter_upwards [sig] with u hu
  constructor
  · rw [← sign_eq_neg_one_iff, hu, sign_eq_neg_one_iff, sub_zero]
  · rw [← sign_eq_one_iff, hu, sign_eq_one_iff, sub_zero]

section Sections
variable [FiniteDimensional ℝ E]

/-- CHECK B2. The time reverse of `stationary_no_first_return` applied to (σ, −V): at a stationary
regular zero where the family moves outward (dF(V) > 0), no path with velocity V + w,
σ(w,w) ≤ C², goes from that zero into F < 0. With `stationary_no_first_return`, a path crosses a
stationary regular zero only in the direction of the family's motion at that place. -/
theorem checkB_no_inward_passage {C : ℝ} (hC : 0 < C) {D : Set E} (hD : IsOpen D)
    (s : E → Ruler E) (v : E → E)
    (hs : ContDiffOn ℝ 2 (fun y => (s y).toContinuousLinearMap) D)
    (hv : ContDiffOn ℝ 2 v D) (hsym : ∀ y ∈ D, ∀ i j, s y i j = s y j i)
    (hpos : ∀ y ∈ D, ∀ i ≠ 0, 0 < s y i i) {a b : ℝ} (hab : a < b)
    (γ : ℝ → E) (hγ : ContinuousOn γ (Icc a b)) (hx : γ a ∈ D) :
    let F := fun y => share C (s y) (v y)
    (∀ y ∈ D, F y = 0 → defect F (beta s v) y (v y) = 0) →
    (∀ t ∈ Ioo a b, F (γ t) < 0) → 0 < fderiv ℝ F (γ a) (v (γ a)) →
    (∀ t ∈ Ioo a b, ∃ w, s (γ t) w w ≤ C^2 ∧ HasDerivAt γ (v (γ t) + w) t) →
    F (γ a) ≠ 0 := by
  intro F hZ hneg hout hpath
  have hf (x : E) : share C (s x) (-v x) = share C (s x) (v x) := by simp [share]
  have hF : (fun y => share C (s y) ((-v) y)) = fun y => share C (s y) (v y) := funext hf
  have hb : beta s (-v) = -beta s v := by ext x; simp [beta]
  have flip (x u : E) : defect (fun y => share C (s y) ((-v) y)) (beta s (-v)) x u =
      -defect (fun y => share C (s y) (v y)) (beta s v) x u := by
    rw [hF, hb]
    ext z
    simp [defect, curlV, ContinuousLinearMap.flip_apply, fderiv_neg, smul_eq_mul]
    ring
  have hZ' : ∀ y ∈ D, (fun y => share C (s y) ((-v) y)) y = 0 →
      defect (fun y => share C (s y) ((-v) y)) (beta s (-v)) y ((-v) y) = 0 := by
    intro y hy h0
    have h0' : F y = 0 := by simpa [F, share] using h0
    rw [flip]
    have eq := hZ y hy h0'
    ext z
    have hz := DFunLike.congr_fun eq z
    simp [F, defect, curlV, ContinuousLinearMap.flip_apply, smul_eq_mul] at hz ⊢
    linarith
  let γ' : ℝ → E := fun t => γ (-t)
  have hγ' : ContinuousOn γ' (Icc (-b) (-a)) :=
    hγ.comp continuousOn_neg (fun t ht => ⟨by linarith [ht.2], by linarith [ht.1]⟩)
  have hx' : γ' (-a) ∈ D := by simpa [γ'] using hx
  have hneg' : ∀ t ∈ Ioo (-b) (-a), (fun y => share C (s y) ((-v) y)) (γ' t) < 0 := by
    intro t ht
    have h := hneg (-t) ⟨by linarith [ht.2], by linarith [ht.1]⟩
    simpa [γ', F, share] using h
  have hin' : fderiv ℝ (fun y => share C (s y) ((-v) y)) (γ' (-a)) ((-v) (γ' (-a))) < 0 := by
    rw [hF]
    simp only [γ', neg_neg, Pi.neg_apply, map_neg]
    exact neg_neg_of_pos hout
  have hpath' : ∀ t ∈ Ioo (-b) (-a), ∃ w, s (γ' t) w w ≤ C^2 ∧
      HasDerivAt γ' ((-v) (γ' t) + w) t := by
    intro t ht
    obtain ⟨w, hw, hd⟩ := hpath (-t) ⟨by linarith [ht.2], by linarith [ht.1]⟩
    refine ⟨-w, by simpa [γ'] using hw, ?_⟩
    have hd' := hd.scomp t (hasDerivAt_neg t)
    convert hd' using 1 <;> simp [γ', Function.comp_def]
  have h := stationary_no_first_return hC hD s (-v) hs hv.neg hsym hpos (by linarith : -b < -a)
    γ' hγ' hx' hZ' hneg' hin' hpath'
  intro hz
  apply h
  simpa [γ', F, share] using hz

variable [MeasurableSpace E] [BorelSpace E]

/-- CHECK B3. A member of S's class in every finite dimension: the shell seed of
`positive_round_seed` (σ the identity, V toward the centre, positive constant density). At every
place of its zero sphere ‖x − c‖² = z the hypotheses of `stationary_no_first_return` other than the
path's hold, so no path with the speed bound first-arrives at that sphere from F < 0. -/
theorem checkB_shell_member {C G k z : ℝ} (hC : 0 < C) (hG : 0 < G) (hk : 0 < k) (hz : 0 < z)
    (c : E) {a b : ℝ} (hab : a < b) (γ : ℝ → E) (hγ : ContinuousOn γ (Icc a b))
    (hneg : ∀ t ∈ Ioo a b, share C Euclidean (shellVelocity c C k z (γ t)) < 0)
    (hpath : ∀ t ∈ Ioo a b, ∃ w, (Euclidean (E := E)) w w ≤ C^2 ∧
      HasDerivAt γ (shellVelocity c C k z (γ t) + w) t) :
    ‖γ b - c‖^2 ≠ z := by
  intro hb
  obtain ⟨sys, -, -, parts⟩ := positive_round_seed (z := z) hC hG hk c
  have hxD : γ b ∈ shellDomain c k z := ⟨by rw [hb]; exact hz, by rw [hb]; simp⟩
  obtain ⟨hFx, hdF, -, -⟩ := parts (γ b) hxD
  have hq : 0 < (1 - k * (‖γ b - c‖^2 - z)) / ‖γ b - c‖^2 := by
    rw [hb, sub_self, mul_zero, sub_zero]; exact div_pos one_pos hz
  have hin : fderiv ℝ (fun x => share C ((fun _ => Euclidean (E := E)) x)
      (shellVelocity c C k z x)) (γ b) (shellVelocity c C k z (γ b)) < 0 := by
    have hs := Real.sqrt_pos.2 hq
    have hval : fderiv ℝ (fun x => share C ((fun _ => Euclidean (E := E)) x)
        (shellVelocity c C k z x)) (γ b) (shellVelocity c C k z (γ b)) =
        2 * k * (-C * Real.sqrt ((1 - k * (‖γ b - c‖^2 - z)) / ‖γ b - c‖^2)) * ‖γ b - c‖^2 := by
      rw [hdF]
      change (2*k) * ⟪γ b - c, shellVelocity c C k z (γ b)⟫_ℝ = _
      rw [shellVelocity, real_inner_smul_right, real_inner_self_eq_norm_sq]
      ring
    rw [hval, hb]
    rw [hb] at hs
    nlinarith [mul_pos (mul_pos hk hC) (mul_pos hs hz)]
  have h := stationary_no_first_return hC sys.domain (fun _ => Euclidean) (shellVelocity c C k z)
    sys.hs sys.hv sys.symm sys.pos hab γ hγ hxD
    (fun y hy _ => sys.spatial y hy (shellVelocity c C k z y) (Or.inl rfl)) hneg hin hpath
  apply h
  change share C Euclidean (shellVelocity c C k z (γ b)) = 0
  rw [show share C Euclidean (shellVelocity c C k z (γ b)) = k * (‖γ b - c‖^2 - z) from hFx, hb]
  ring

/-- CHECK B4b. Along a ray from the centre, the Φ of CHECK B4a is the share of the moving member
of `moving_round_crossing` (positive_round_seed at each T). -/
theorem checkB_moving_share_on_ray {C R : ℝ} (hC : 0 < C) (c e : E) (he : ‖e‖ = 1)
    (k ρ : ℝ → ℝ) (T : ℝ) (hk : 0 < k T) (hρ : 0 < ρ T) :
    let r := fun T : ℝ => R - C*T + T^2/2
    let z := fun T : ℝ => (r T)^2 + (((C-T)/C)^2-1)/k T
    c + ρ T • e ∈ shellDomain c (k T) (z T) →
    share C Euclidean (shellVelocity c C (k T) (z T) (c + ρ T • e)) =
      k T * (ρ T)^2 - k T * (r T)^2 - (((C-T)/C)^2 - 1) := by
  intro r z hx
  have h := ((positive_round_seed (z := z T) hC one_pos hk c).2.2.2 _ hx).1
  refine h.trans ?_
  have hn : ‖c + ρ T • e - c‖ = ρ T := by
    rw [add_sub_cancel_left, norm_smul, he, mul_one, Real.norm_eq_abs, abs_of_pos hρ]
  rw [hn]
  simp only [z]
  field_simp
  ring

end Sections

/-- CHECK B6. Members of two classes that have no example in the file. -/
example : ∃ p : ℝ → ℝ, p 0 = 0 ∧ (∀ᶠ u in 𝓝 (0:ℝ), HasDerivAt p ((fun _ : ℝ => (1:ℝ)) (p u)) u) ∧
    ∀ᶠ u in 𝓝 (0:ℝ), ((fun x : ℝ => x) (p u) < 0 ↔ u < 0) ∧ (0 < (fun x : ℝ => x) (p u) ↔ 0 < u) :=
  outward_family_crossing (E := ℝ) (fun x => x) (fun _ => 1) 0 0 contDiffAt_const
    differentiableAt_id rfl (by simp)

example : let P : ℝ × ℝ → ℝ := fun q => q.2 - q.1
    let pr := fderiv ℝ P ((0:ℝ), (fun t : ℝ => t) 0) (0,1)
    fderiv ℝ P (0, (fun t : ℝ => t) 0) (1,0) + pr * 1 = 0 ∧
      HasDerivAt (fun t => P (t, (fun t : ℝ => 2*t) t)) (pr * (2 - 1)) 0 :=
  relative_zero_motion (fun q : ℝ × ℝ => q.2 - q.1) (fun t => t) (fun t => 2*t) 0 _ 2 1
    (by fun_prop) (Filter.Eventually.of_forall (fun t => by simp)) (hasDerivAt_id 0)
    (by simpa using (hasDerivAt_id (0:ℝ)).const_mul 2) (by simp) rfl

end PastZero

#print axioms PastZero.checkB_reversed_comoving_crossing
#print axioms PastZero.checkB_rate_from_properStep
#print axioms PastZero.checkB_moving_event_paths
#print axioms PastZero.checkB_no_inward_passage
#print axioms PastZero.checkB_shell_member
#print axioms PastZero.checkB_moving_share_on_ray
