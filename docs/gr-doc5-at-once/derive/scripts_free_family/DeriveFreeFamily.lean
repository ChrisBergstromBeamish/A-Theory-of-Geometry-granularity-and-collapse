import Mathlib

/-!
# DERIVE-FREE-FAMILY · scratch Lean for item a7 of `gr-doc5-at-once` (not a library file)

Mathematics only (Mathlib). Compiled with `lake env lean derive_free_family/DeriveFreeFamily.lean`
run from `LEAN\patterns_codex2`. No `sorry`, no new axiom. Each statement is general:
every space of places (any number of distance coordinates), every clock rate, every rulers, every
energy factor `e > 0`, every `C ≠ 0`; no body, centre, number of bodies or special place.

The derivation that reads these statements is
`theory_repo\docs\gr-doc5-at-once\derive\DERIVE-FREE-FAMILY.md` (cards FF-0 to FF-4).
-/

open Filter Topology

namespace DeriveFreeFamily

/-! ## FF-0. A family that shares a time in a still arrangement has one energy factor -/

/-- **FF-0.** For every normed space of places `E`, every open preconnected set `U` of places, every
function `T` on `ℝ × E` (A's time and the place) whose derivative at every `(t, x)` with `x ∈ U` is
`e(x)·dt − β(x)` (the form `ω = e dT_A − β` of DT-2 (ii), with `e` and `β` functions of the place
alone: a still arrangement), the factor `e` is one constant on `U`. -/
theorem shared_time_one_energy_factor {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    (U : Set E) (hU : IsOpen U) (hc : IsPreconnected U)
    (T : ℝ × E → ℝ) (e : E → ℝ) (β : E → (E →L[ℝ] ℝ))
    (hT : ∀ t : ℝ, ∀ x ∈ U, HasFDerivAt T
      (e x • ContinuousLinearMap.fst ℝ ℝ E - (β x).comp (ContinuousLinearMap.snd ℝ ℝ E)) (t, x)) :
    ∃ e₀ : ℝ, ∀ x ∈ U, e x = e₀ := by
  have hpath : ∀ (x : E) (t : ℝ), HasDerivAt (fun s : ℝ => ((s, x) : ℝ × E)) ((1 : ℝ), (0 : E)) t :=
    fun x t => (hasDerivAt_id t).prodMk (hasDerivAt_const t x)
  have h1 : ∀ x ∈ U, e x = T (1, x) - T (0, x) := by
    intro x hx
    have hd : ∀ t : ℝ, HasDerivAt (fun s => T (s, x) - e x * s) 0 t := by
      intro t
      have h2 := ((hT t x hx).comp_hasDerivAt t (hpath x t)).sub ((hasDerivAt_id t).const_mul (e x))
      have hv : (e x • ContinuousLinearMap.fst ℝ ℝ E - (β x).comp (ContinuousLinearMap.snd ℝ ℝ E))
          ((1 : ℝ), (0 : E)) - e x * 1 = 0 := by simp
      rw [hv] at h2
      exact h2
    have hdiff : Differentiable ℝ (fun s => T (s, x) - e x * s) := fun t => (hd t).differentiableAt
    have hconst := is_const_of_deriv_eq_zero hdiff (fun t => (hd t).deriv) 1 0
    simp only [mul_one, mul_zero, sub_zero] at hconst
    linarith
  have hg : ∀ x ∈ U, HasFDerivAt (fun y => T (1, y) - T (0, y)) (0 : E →L[ℝ] ℝ) x := by
    intro x hx
    have hp : ∀ s : ℝ, HasFDerivAt (fun y : E => ((s, y) : ℝ × E))
        ((0 : E →L[ℝ] ℝ).prod (ContinuousLinearMap.id ℝ E)) x :=
      fun s => (hasFDerivAt_const s x).prodMk (hasFDerivAt_id x)
    have h1' := (hT 1 x hx).comp x (hp 1)
    have h0' := (hT 0 x hx).comp x (hp 0)
    have h10 := h1'.sub h0'
    rw [sub_self] at h10
    exact h10
  obtain ⟨a, ha⟩ := hU.exists_is_const_of_fderiv_eq_zero hc
    (fun x hx => (hg x hx).differentiableAt.differentiableWithinAt)
    (fun x hx => (hg x hx).fderiv)
  exact ⟨a, fun x hx => by rw [h1 x hx]; exact ha x hx⟩

/-! ## FF-1. Law (F) along every member of a family with one energy factor, and the Lamb term -/

/-- The rate along `y` of the covector `β(z) = (e/(C²f²))·h(v, z)` at one place, from the derivative
data there: the derivative `Df` of the clock rate, `Dh y` of the rulers along `y`, `Dv y` of the
velocity field along `y` (the product rule; a definition). -/
noncomputable def betaRate {V : Type*} [AddCommGroup V] [Module ℝ V] (C f e : ℝ)
    (h : V →ₗ[ℝ] V →ₗ[ℝ] ℝ) (Dh : V → V →ₗ[ℝ] V →ₗ[ℝ] ℝ) (v : V) (Dv : V → V) (Df : V → ℝ)
    (y z : V) : ℝ :=
  (-2 * e * Df y / (C ^ 2 * f ^ 3)) * h v z + e / (C ^ 2 * f ^ 2) * (Dh y v z + h (Dv y) z)

/-- Law (F) of `free_path` (`lawForce`) in the direction `z`, per unit `E/e` of the carrier:
`−(e/f)·Df(z) + (e/(2C²f²))·(Dh z)(v, v)` (a definition). -/
noncomputable def lawFper {V : Type*} [AddCommGroup V] [Module ℝ V] (C f e : ℝ)
    (Dh : V → V →ₗ[ℝ] V →ₗ[ℝ] ℝ) (v : V) (Df : V → ℝ) (z : V) : ℝ :=
  -(e / f) * Df z + e / (2 * C ^ 2 * f ^ 2) * Dh z v v

/-- **FF-1.** For every real vector space `V` of directions at a place (any number of distance
coordinates), every `C ≠ 0`, clock rate `f ≠ 0`, energy factor `e ≠ 0`, every symmetric rulers `h`,
every derivative data `Dh`, `Dv`, `Df` there, and every velocity `v` with the family's ONE energy
factor at the place and along every direction (`hq`: `h(v,v) = C²f²(1 − f²/e²)`, that is `γf = e`;
`hdq`: its derivative along every `y`):

* (i) `β`'s rate along `z`, applied to `v`, is law (F) in the direction `z`: `Dβ(z)(v) = lawF(z)`;
* (ii) so the rate of `β` along the member, minus law (F), is the Lamb term:
  `Dβ(v)(z) − lawF(z) = Dβ(v)(z) − Dβ(z)(v) = (v ⌟ dβ)(z)`;
* (iii) law (F) holds along the member in every direction exactly when `v ⌟ dβ = 0`.

Read with `p = (E/e)·β` along a member (`free_path`'s `carrierMomentum`), (iii) says: a member of a
family with one `e` is free exactly where `v ⌟ dβ = 0`. Mathematics. -/
theorem free_iff_lamb {V : Type*} [AddCommGroup V] [Module ℝ V]
    (C f e : ℝ) (hC : C ≠ 0) (hf : f ≠ 0) (he : e ≠ 0)
    (h : V →ₗ[ℝ] V →ₗ[ℝ] ℝ) (hsym : ∀ x y, h x y = h y x)
    (Dh : V → V →ₗ[ℝ] V →ₗ[ℝ] ℝ) (v : V) (Dv : V → V) (Df : V → ℝ)
    (hq : h v v = C ^ 2 * f ^ 2 * (1 - f ^ 2 / e ^ 2))
    (hdq : ∀ y, Dh y v v + h (Dv y) v + h v (Dv y) =
      C ^ 2 * (2 * f * Df y - 4 * f ^ 3 * Df y / e ^ 2)) :
    (∀ z, betaRate C f e h Dh v Dv Df z v = lawFper C f e Dh v Df z) ∧
    (∀ z, betaRate C f e h Dh v Dv Df v z - lawFper C f e Dh v Df z =
      betaRate C f e h Dh v Dv Df v z - betaRate C f e h Dh v Dv Df z v) ∧
    ((∀ z, betaRate C f e h Dh v Dv Df v z = lawFper C f e Dh v Df z) ↔
      ∀ z, betaRate C f e h Dh v Dv Df v z - betaRate C f e h Dh v Dv Df z v = 0) := by
  have key : ∀ z, betaRate C f e h Dh v Dv Df z v = lawFper C f e Dh v Df z := by
    intro z
    unfold betaRate lawFper
    have h2 := hdq z
    rw [hsym v (Dv z)] at h2
    rw [hq]
    linear_combination (norm := (field_simp; ring)) (e / (2 * C ^ 2 * f ^ 2)) * h2
  refine ⟨key, fun z => by rw [key z], ?_⟩
  constructor
  · intro H z
    rw [H z, key z, sub_self]
  · intro H z
    have := H z
    rw [key z] at this
    linarith

/-! ## FF-2. One energy factor, the eikonal, and the unit lapse -/

/-- **FF-2.** For every `C ≠ 0`, clock rate `f > 0`, energy factor `e > 0` and every value
`q = h(v, v) ≥ 0` of the rulers on the velocity:

* (i) `q < C²f²` and `f²/√(f² − q/C²) = e` (the member's `γf = e`) exactly when
  `q = C²f²(1 − f²/e²)`;
* (ii) that holds exactly when `−e²/(C²f²) + e²q/(C⁴f⁴) = −1/C²`: with `p = (e/(C²f²))·h(v, ·) = dw`,
  `|p|²_{h⁻¹} = e²q/(C⁴f⁴)`, this is `g⁻¹(dT_fam, dT_fam) = −1/C²` for `T_fam = e·T_A − w` and the
  metric `−C²f²dT_A² + h`: the unit lapse; equivalently the eikonal `|dw|²_h = (e² − f²)/(C²f²)`;
* (iii) and then `f ≤ e`. Mathematics. -/
theorem energy_factor_iff_eikonal (C f e q : ℝ) (hC : C ≠ 0) (hf : 0 < f) (he : 0 < e)
    (hq : 0 ≤ q) :
    ((q < C ^ 2 * f ^ 2 ∧ f ^ 2 / Real.sqrt (f ^ 2 - q / C ^ 2) = e) ↔
        q = C ^ 2 * f ^ 2 * (1 - f ^ 2 / e ^ 2)) ∧
    (q = C ^ 2 * f ^ 2 * (1 - f ^ 2 / e ^ 2) ↔
        -(e ^ 2 / (C ^ 2 * f ^ 2)) + e ^ 2 * q / (C ^ 4 * f ^ 4) = -(1 / C ^ 2)) ∧
    (q = C ^ 2 * f ^ 2 * (1 - f ^ 2 / e ^ 2) → f ≤ e) := by
  have hC2 : 0 < C ^ 2 := by positivity
  have hfe : 0 < f ^ 2 / e := by positivity
  have hf' : f ≠ 0 := hf.ne'
  have he' : e ≠ 0 := he.ne'
  refine ⟨⟨?_, ?_⟩, ⟨?_, ?_⟩, ?_⟩
  · rintro ⟨hlt, heq⟩
    have hpos : 0 < f ^ 2 - q / C ^ 2 := by
      rw [sub_pos, div_lt_iff₀ hC2]; linarith
    have hs0 : 0 < Real.sqrt (f ^ 2 - q / C ^ 2) := Real.sqrt_pos.mpr hpos
    have hm : f ^ 2 = e * Real.sqrt (f ^ 2 - q / C ^ 2) := (div_eq_iff hs0.ne').mp heq
    have hs : Real.sqrt (f ^ 2 - q / C ^ 2) = f ^ 2 / e := by
      rw [eq_div_iff he']; linarith [hm]
    have h3 : f ^ 2 - q / C ^ 2 = (f ^ 2 / e) ^ 2 := by
      rw [← hs]; exact (Real.sq_sqrt hpos.le).symm
    linear_combination (norm := (field_simp; ring)) (-C ^ 2) * h3
  · intro hqe
    have h3 : f ^ 2 - q / C ^ 2 = (f ^ 2 / e) ^ 2 := by
      rw [hqe]; field_simp; ring
    have hs : Real.sqrt (f ^ 2 - q / C ^ 2) = f ^ 2 / e := by
      rw [h3]; exact Real.sqrt_sq hfe.le
    refine ⟨?_, ?_⟩
    · have : 0 < f ^ 2 - q / C ^ 2 := by rw [h3]; positivity
      rw [sub_pos, div_lt_iff₀ hC2] at this; linarith
    · rw [hs]; field_simp
  · intro hqe
    rw [hqe]; field_simp; ring
  · intro hh
    linear_combination (norm := (field_simp; ring)) (C ^ 4 * f ^ 4 / e ^ 2) * hh
  · intro hqe
    have hmul : 0 ≤ C ^ 2 * f ^ 2 * (1 - f ^ 2 / e ^ 2) := hqe ▸ hq
    have hcf : 0 < C ^ 2 * f ^ 2 := by positivity
    have h1 : 0 ≤ 1 - f ^ 2 / e ^ 2 := (mul_nonneg_iff_of_pos_left hcf).mp hmul
    have h2 : f ^ 2 ≤ e ^ 2 := by
      have : f ^ 2 / e ^ 2 ≤ 1 := by linarith
      rwa [div_le_one (by positivity)] at this
    nlinarith

/-! ## FF-3. No family with a shared time has every member entering a compact region where f < e -/

/-- **FF-3.** For every normed space of places `E`, every nonempty compact set `K` of places, every
function `w` (the family's offset, `T_fam = e·T_A − w`) differentiable at every place of `K`, and every
velocity field `v` with `dw(v) > 0` on `K` (for a family with one `e`, `dw(v) = e·h(v,v)/(C²f²)`, which
is positive exactly where the member moves, that is where `f < e`): there is a place `q` of `K` such
that every path through `q` with velocity `v(q)` (the member there) is outside `K` at every moment
just after. So no such family has all its members entering `K` across its boundary. Mathematics. -/
theorem member_leaves_compact {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    (K : Set E) (hK : IsCompact K) (hne : K.Nonempty)
    (w : E → ℝ) (dw : E → (E →L[ℝ] ℝ)) (hw : ∀ x ∈ K, HasFDerivAt w (dw x) x)
    (v : E → E) (hpos : ∀ x ∈ K, 0 < dw x (v x)) :
    ∃ q ∈ K, ∀ x : ℝ → E, x 0 = q → HasDerivAt x (v q) 0 →
      ∀ᶠ s in 𝓝[>] (0 : ℝ), x s ∉ K := by
  have hcont : ContinuousOn w K := fun x hx => (hw x hx).continuousAt.continuousWithinAt
  obtain ⟨q, hqK, hmax⟩ := hK.exists_isMaxOn hne hcont
  refine ⟨q, hqK, fun x hx0 hxd => ?_⟩
  have hcomp : HasDerivAt (w ∘ x) (dw q (v q)) 0 :=
    (hw q hqK).comp_hasDerivAt_of_eq 0 hxd hx0.symm
  have hslope := hcomp.tendsto_slope_zero_right
  have hev : ∀ᶠ s in 𝓝[>] (0 : ℝ), 0 < s⁻¹ • ((w ∘ x) (0 + s) - (w ∘ x) 0) :=
    hslope.eventually (lt_mem_nhds (hpos q hqK))
  have hpos_s : ∀ᶠ s in 𝓝[>] (0 : ℝ), 0 < s := self_mem_nhdsWithin
  filter_upwards [hev, hpos_s] with s hs hs0
  intro hxs
  have hle : w (x s) ≤ w q := hmax hxs
  simp only [smul_eq_mul, zero_add, Function.comp_apply, hx0] at hs
  have h3 : w (x s) - w q = s * (s⁻¹ * (w (x s) - w q)) :=
    (mul_inv_cancel_left₀ hs0.ne' _).symm
  have h4 : 0 < s * (s⁻¹ * (w (x s) - w q)) := mul_pos hs0 hs
  linarith

/-! ## FF-4. A family whose share crosses zero at a place where A's clock rate is positive has no e -/

/-- **FF-4.** For every topological space of places, every clock rate `f_A` of A's platforms
continuous at `z` with `f_A(z) > 0`, and every share `F` continuous at `z` with `F(z) = 0` and
positive somewhere in every neighbourhood of `z` (claim C's crossing gives both signs in every
neighbourhood): (i) no constant `e` gives `f_A = e·√F` at every place near `z` where `F > 0` (the
fixed-grid observers are not A's platforms with one energy factor of the family); (ii) for every
`e`, `W`, `C`: `exp(−W/C²) ≠ e·√(F z)`: no finite value `W` of the integral of f · dr gives the place
of the zero a clock rate `e·√F`. Mathematics. -/
theorem no_energy_factor_at_crossing {E : Type*} [TopologicalSpace E]
    (fA F : E → ℝ) (z : E) (hfA : ContinuousAt fA z) (hpos : 0 < fA z)
    (hF : ContinuousAt F z) (hz : F z = 0)
    (hboth : ∀ U ∈ 𝓝 z, ∃ x ∈ U, 0 < F x) :
    (¬ ∃ e : ℝ, ∀ᶠ x in 𝓝[{x | 0 < F x}] z, fA x = e * Real.sqrt (F x)) ∧
    (∀ e W C : ℝ, Real.exp (-(W / C ^ 2)) ≠ e * Real.sqrt (F z)) := by
  constructor
  · rintro ⟨e, he⟩
    have hcl : z ∈ closure {x | 0 < F x} := by
      rw [mem_closure_iff_nhds]
      intro U hU
      obtain ⟨x, hxU, hx⟩ := hboth U hU
      exact ⟨x, hxU, hx⟩
    have : (𝓝[{x | 0 < F x}] z).NeBot := mem_closure_iff_nhdsWithin_neBot.mp hcl
    have h1 : Tendsto fA (𝓝[{x | 0 < F x}] z) (𝓝 (fA z)) :=
      hfA.tendsto.mono_left nhdsWithin_le_nhds
    have h2 : Tendsto (fun x => e * Real.sqrt (F x)) (𝓝[{x | 0 < F x}] z)
        (𝓝 (e * Real.sqrt (F z))) :=
      (((Real.continuous_sqrt.tendsto (F z)).comp hF.tendsto).const_mul e).mono_left
        nhdsWithin_le_nhds
    have h3 : Tendsto fA (𝓝[{x | 0 < F x}] z) (𝓝 (e * Real.sqrt (F z))) :=
      h2.congr' (he.mono fun x hx => hx.symm)
    have := tendsto_nhds_unique h1 h3
    rw [hz, Real.sqrt_zero, mul_zero] at this
    linarith
  · intro e W C
    rw [hz, Real.sqrt_zero, mul_zero]
    exact (Real.exp_pos _).ne'

end DeriveFreeFamily

#print axioms DeriveFreeFamily.shared_time_one_energy_factor
#print axioms DeriveFreeFamily.free_iff_lamb
#print axioms DeriveFreeFamily.energy_factor_iff_eikonal
#print axioms DeriveFreeFamily.member_leaves_compact
#print axioms DeriveFreeFamily.no_energy_factor_at_crossing
