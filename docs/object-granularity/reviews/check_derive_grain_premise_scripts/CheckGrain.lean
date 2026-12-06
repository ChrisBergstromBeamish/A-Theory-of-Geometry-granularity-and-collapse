import MinimumScale.LeastStep
import Mathlib.Analysis.Real.Pi.Bounds

/-!
# Scratch for CHECK-DERIVE-GRAIN-PREMISE (the independent check; not a library file)

Written 6 December 2026 by the checker of
`docs\object-granularity\derive\DERIVE-GRAIN-PREMISE.md`. Compiled with
`lake -d LEAN\patterns env lean CheckGrain.lean`. No `sorry`, no new axiom.
Docstrings are narrative only; the mathematics is load bearing.

* A. The overlap of any wave whose shares form a finite measure (any wave vectors, any
  frequencies of either sign, no energy hypothesis) is continuous in the displacement and equals 1
  at zero displacement. So for every η < 1 there is a δ > 0 below which no two of its displaced
  configurations are distinguishable at η, and every bounded region holds finitely many mutually
  distinguishable ones. No A2 (finite energy), no CB-INSIDE, no action floor: only a positive
  finite action (the shares integrate to 1), A3 (the displaced configuration) and A4's test.
* B. The class floor needs the action floor (A1): for every packet and every λ > 0 the packet with
  frequencies λω and coefficients b/√λ has the same energy, the action Q/λ, and its distinguishable
  delays divided by λ.
* C. The spatial class floor needs CB-INSIDE: for every packet and every λ > 0 the packet with wave
  vectors λk has the same action and energy, and its distinguishable displacements divided by λ.
* D. DT-10's ratios, exact, and "never equal".
* E. The core of GP-3 (ii)'s mean inequality, with no condition on Ω.
-/

namespace CheckGrain

open MeasureTheory
open MinimumScale.MS
open scoped RealInnerProductSpace

/-- Local copy of conjunct (ii) of `PastZero.Round2.grain_sites` (gemini
`Proofs\General\PastZero2.lean` 952), the same proof. Pure mathematics. -/
theorem sep_finite {X : Type*} [MetricSpace X] [ProperSpace X] (S : Set X)
    {ℓ : ℝ} (hℓ : 0 < ℓ) (hs : S.Pairwise fun x y => ℓ ≤ dist x y) :
    ∀ B : Set X, Bornology.IsBounded B → (S ∩ B).Finite := by
  intro B hb
  obtain ⟨K, hK, hfin, hcover⟩ := Metric.finite_approx_of_totallyBounded
    (hb.isCompact_closure.totallyBounded.subset
      (Set.inter_subset_right.trans subset_closure)) ℓ hℓ
  apply hfin.subset
  intro x hx
  obtain ⟨y, hy, hxy⟩ := Set.mem_iUnion₂.mp (hcover hx)
  have he : x = y := by
    by_contra hne
    exact (Metric.mem_ball.mp hxy).not_ge (hs hx.1 (hK hy).1 hne)
  exact he ▸ hy

variable {ι : Type*} [MeasurableSpace ι]

/-! ## A. Separation and finiteness from a finite action alone -/

/-- The overlap of a wave with shares `p`, wave vectors `k` and frequencies `ω` (any sign) with
its translate by `a = (x, t)`. `Packet.pairing` is the instance `p = share`. -/
noncomputable def ovl (μ : Measure ι) (p : ι → ℝ) (k : ι → Space) (ω : ι → ℝ)
    (a : Space × ℝ) : ℂ :=
  ∫ j, p j • Packet.phasor (⟪k j, a.1⟫ - ω j * a.2) ∂μ

theorem ovl_continuous (μ : Measure ι) (p : ι → ℝ) (k : ι → Space) (ω : ι → ℝ)
    (hp : Integrable p μ) (hk : ∀ x : Space, Measurable fun j => ⟪k j, x⟫)
    (hω : Measurable ω) : Continuous (ovl μ p k ω) := by
  apply continuous_of_dominated (bound := fun j => |p j|)
  · intro a
    have hθ : Measurable fun j => ⟪k j, a.1⟫ - ω j * a.2 := (hk a.1).sub (hω.mul_const _)
    have he : Measurable fun j => Packet.phasor (⟪k j, a.1⟫ - ω j * a.2) :=
      Complex.continuous_exp.measurable.comp
        (measurable_const.mul (Complex.continuous_ofReal.measurable.comp hθ))
    exact hp.aestronglyMeasurable.smul he.aestronglyMeasurable
  · intro a
    filter_upwards with j
    rw [norm_smul, Packet.phasor_norm, mul_one, Real.norm_eq_abs]
  · exact hp.abs
  · filter_upwards with j
    have h1 : Continuous fun a : Space × ℝ => ⟪k j, a.1⟫ - ω j * a.2 :=
      (continuous_const.inner continuous_fst).sub (continuous_const.mul continuous_snd)
    have h2 : Continuous fun a : Space × ℝ => Packet.phasor (⟪k j, a.1⟫ - ω j * a.2) :=
      Complex.continuous_exp.comp (continuous_const.mul (Complex.continuous_ofReal.comp h1))
    exact (continuous_const : Continuous fun _ : Space × ℝ => p j).smul h2

theorem ovl_zero (μ : Measure ι) (p : ι → ℝ) (k : ι → Space) (ω : ι → ℝ)
    (hp1 : ∫ j, p j ∂μ = 1) : ovl μ p k ω 0 = 1 := by
  simp only [ovl, Packet.phasor, Prod.fst_zero, Prod.snd_zero, inner_zero_right, mul_zero,
    sub_zero, Complex.ofReal_zero, Complex.exp_zero]
  rw [integral_smul_const, hp1, one_smul]

/-- **For every wave whose shares form a finite measure, with any wave vectors and any
frequencies (either sign, any energy, finite or not), and every η < 1:** there is a δ > 0 such that
every displacement of combined product size below δ leaves the overlap of modulus above η. -/
theorem ovl_exists_sep (μ : Measure ι) (p : ι → ℝ) (k : ι → Space) (ω : ι → ℝ)
    (hp : Integrable p μ) (hk : ∀ x : Space, Measurable fun j => ⟪k j, x⟫)
    (hω : Measurable ω) (hp1 : ∫ j, p j ∂μ = 1) {η : ℝ} (hη : η < 1) :
    ∃ δ > 0, ∀ a : Space × ℝ, dist a 0 < δ → η < ‖ovl μ p k ω a‖ := by
  have hc := ovl_continuous μ p k ω hp hk hω
  have hopen : IsOpen {a : Space × ℝ | η < ‖ovl μ p k ω a‖} :=
    isOpen_lt continuous_const (continuous_norm.comp hc)
  have h0 : (0 : Space × ℝ) ∈ {a : Space × ℝ | η < ‖ovl μ p k ω a‖} := by
    simp only [Set.mem_setOf_eq, ovl_zero μ p k ω hp1, norm_one]
    exact hη
  obtain ⟨δ, hδ, hball⟩ := Metric.isOpen_iff.mp hopen 0 h0
  exact ⟨δ, hδ, fun a ha => hball (Metric.mem_ball.mpr ha)⟩

/-- **Theorem 4.4 and the finiteness of U-ii and U-iii, on a finite action alone.** For every wave
whose shares form a finite measure (any wave vectors, any frequencies, no energy hypothesis, no
read-inside hypothesis) and every η < 1: mutually distinguishable placements are uniformly
separated, and every bounded region of space and time holds finitely many of them. -/
theorem distinguishable_finite_action (μ : Measure ι) (p : ι → ℝ) (k : ι → Space) (ω : ι → ℝ)
    (hp : Integrable p μ) (hk : ∀ x : Space, Measurable fun j => ⟪k j, x⟫)
    (hω : Measurable ω) (hp1 : ∫ j, p j ∂μ = 1) {η : ℝ} (hη : η < 1)
    (S : Set (Space × ℝ)) (hS : S.Pairwise fun a b => ‖ovl μ p k ω (b - a)‖ ≤ η) :
    ∃ δ > 0, S.Pairwise (fun a b => δ ≤ dist a b) ∧
      ∀ B : Set (Space × ℝ), Bornology.IsBounded B → (S ∩ B).Finite := by
  obtain ⟨δ, hδ, hsep⟩ := ovl_exists_sep μ p k ω hp hk hω hp1 hη
  have hS' : S.Pairwise (fun a b => δ ≤ dist a b) := by
    intro a ha b hb hab
    by_contra hlt
    push_neg at hlt
    have hd : dist (b - a) 0 < δ := by
      rw [dist_zero_right, ← dist_eq_norm, dist_comm]
      exact hlt
    exact (not_le.mpr (hsep _ hd)) (hS ha hb hab)
  exact ⟨δ, hδ, hS', sep_finite S hδ hS'⟩

/-- `Packet.pairing` is the instance `p = share` of `ovl`. -/
theorem pairing_eq_ovl {μ : Measure ι} (P : Packet μ) (x : Space) (t : ℝ) :
    P.pairing x t = ovl μ P.share P.k P.ω (x, t) := rfl

/-- The instance for a packet: only `0 < Q` is used (not `0 < E`, not CB-INSIDE). -/
theorem packet_distinguishable_finite {μ : Measure ι} (P : Packet μ) (hQ : 0 < P.Q) {η : ℝ}
    (hη : η < 1) (S : Set (Space × ℝ))
    (hS : S.Pairwise fun a b => ‖P.pairing (b - a).1 (b - a).2‖ ≤ η) :
    ∃ δ > 0, S.Pairwise (fun a b => δ ≤ dist a b) ∧
      ∀ B : Set (Space × ℝ), Bornology.IsBounded B → (S ∩ B).Finite :=
  distinguishable_finite_action μ P.share P.k P.ω P.share_integrable P.measurable_projection
    P.measurable_ω (P.shares_one hQ) hη S hS

/-! ## B. Without the action floor there is no class floor (general family) -/

/-- Frequencies multiplied by `l`, coefficients by `d`. -/
noncomputable def scaleTime {μ : Measure ι} (P : Packet μ) (l d : ℝ) (hl : 0 ≤ l) :
    Packet μ where
  b := fun j => d • P.b j
  k := P.k
  ω := fun j => l * P.ω j
  measurable_b := P.measurable_b.const_smul d
  measurable_projection := P.measurable_projection
  measurable_ω := P.measurable_ω.const_mul l
  nonneg_ω := fun j => mul_nonneg hl (P.nonneg_ω j)
  action_finite := by
    refine (P.action_finite.const_mul (d ^ 2)).congr (Filter.Eventually.of_forall fun j => ?_)
    simp only
    rw [norm_smul, Real.norm_eq_abs, mul_pow, sq_abs]
  energy_finite := by
    refine (P.energy_finite.const_mul (l * d ^ 2)).congr (Filter.Eventually.of_forall fun j => ?_)
    simp only
    rw [norm_smul, Real.norm_eq_abs, mul_pow, sq_abs]
    ring

theorem scaleTime_Q {μ : Measure ι} (P : Packet μ) (l d : ℝ) (hl : 0 ≤ l) :
    (scaleTime P l d hl).Q = d ^ 2 * P.Q := by
  show ∫ j, ‖d • P.b j‖ ^ 2 ∂μ = d ^ 2 * ∫ j, ‖P.b j‖ ^ 2 ∂μ
  rw [← integral_const_mul]
  congr 1
  funext j
  rw [norm_smul, Real.norm_eq_abs, mul_pow, sq_abs]

theorem scaleTime_E {μ : Measure ι} (P : Packet μ) (l d : ℝ) (hl : 0 ≤ l) :
    (scaleTime P l d hl).E = l * d ^ 2 * P.E := by
  show ∫ j, (l * P.ω j) * ‖d • P.b j‖ ^ 2 ∂μ = l * d ^ 2 * ∫ j, P.ω j * ‖P.b j‖ ^ 2 ∂μ
  rw [← integral_const_mul]
  congr 1
  funext j
  rw [norm_smul, Real.norm_eq_abs, mul_pow, sq_abs]
  ring

theorem scaleTime_pairing {μ : Measure ι} (P : Packet μ) (l d : ℝ) (hl : 0 ≤ l) (hd : d ≠ 0)
    (x : Space) (t : ℝ) : (scaleTime P l d hl).pairing x t = P.pairing x (l * t) := by
  unfold Packet.pairing
  refine integral_congr_ae (Filter.Eventually.of_forall fun j => ?_)
  have hs : (scaleTime P l d hl).share j = P.share j := by
    show ‖d • P.b j‖ ^ 2 / (scaleTime P l d hl).Q = ‖P.b j‖ ^ 2 / P.Q
    rw [scaleTime_Q, norm_smul, Real.norm_eq_abs, mul_pow, sq_abs,
      mul_div_mul_left _ _ (pow_ne_zero 2 hd)]
  show (scaleTime P l d hl).share j • Packet.phasor (⟪P.k j, x⟫ - l * P.ω j * t) =
    P.share j • Packet.phasor (⟪P.k j, x⟫ - P.ω j * (l * t))
  rw [hs, show l * P.ω j * t = P.ω j * (l * t) by ring]

/-- **The class form of Theorem 4.4 needs A1 (general counterexample).** For every packet with a
delay `t₀` at which it is distinguishable from itself at η, and every λ > 0: the packet with
frequencies λω and coefficients b/√λ has the same energy, the action Q/λ, and is distinguishable
at η at the delay t₀/λ. So under a cap on the energy alone, with no floor on the action, the
distinguishable delays of the class have no positive lower bound. -/
theorem no_class_floor_without_action_floor {μ : Measure ι} (P : Packet μ) {η t₀ : ℝ}
    (ht : ‖P.pairing 0 t₀‖ ≤ η) {l : ℝ} (hl : 0 < l) :
    (scaleTime P l (Real.sqrt l)⁻¹ hl.le).E = P.E ∧
      (scaleTime P l (Real.sqrt l)⁻¹ hl.le).Q = P.Q / l ∧
      ‖(scaleTime P l (Real.sqrt l)⁻¹ hl.le).pairing 0 (t₀ / l)‖ ≤ η := by
  have hsq : ((Real.sqrt l)⁻¹) ^ 2 = l⁻¹ := by
    rw [inv_pow, Real.sq_sqrt hl.le]
  have hd : (Real.sqrt l)⁻¹ ≠ 0 := inv_ne_zero (Real.sqrt_pos.mpr hl).ne'
  refine ⟨?_, ?_, ?_⟩
  · rw [scaleTime_E, hsq, mul_inv_cancel₀ hl.ne', one_mul]
  · rw [scaleTime_Q, hsq, div_eq_inv_mul]
  · rw [scaleTime_pairing P l _ hl.le hd, mul_div_cancel₀ t₀ hl.ne']
    exact ht

/-! ## C. Without CB-INSIDE there is no spatial class floor (general family) -/

/-- Wave vectors multiplied by `l`; coefficients and frequencies unchanged. -/
noncomputable def scaleSpace {μ : Measure ι} (P : Packet μ) (l : ℝ) : Packet μ where
  b := P.b
  k := fun j => l • P.k j
  ω := P.ω
  measurable_b := P.measurable_b
  measurable_projection := fun x => by
    have : (fun j => ⟪l • P.k j, x⟫) = fun j => l * ⟪P.k j, x⟫ := by
      funext j; rw [real_inner_smul_left]
    rw [this]
    exact (P.measurable_projection x).const_mul l
  measurable_ω := P.measurable_ω
  nonneg_ω := P.nonneg_ω
  action_finite := P.action_finite
  energy_finite := P.energy_finite

/-- **The spatial class floor needs CB-INSIDE (general counterexample).** For every packet with a
displacement `x₀` at one moment at which it is distinguishable from itself at η, and every l > 0:
the packet with wave vectors l·k has the same action and energy and is distinguishable at η at the
displacement x₀/l. -/
theorem no_space_floor_without_inside {μ : Measure ι} (P : Packet μ) {η : ℝ} {x₀ : Space}
    (hx : ‖P.pairing x₀ 0‖ ≤ η) {l : ℝ} (hl : 0 < l) :
    (scaleSpace P l).Q = P.Q ∧ (scaleSpace P l).E = P.E ∧
      ‖(scaleSpace P l).pairing (l⁻¹ • x₀) 0‖ ≤ η ∧ ‖l⁻¹ • x₀‖ = ‖x₀‖ / l := by
  refine ⟨rfl, rfl, ?_, ?_⟩
  · have : (scaleSpace P l).pairing (l⁻¹ • x₀) 0 = P.pairing x₀ 0 := by
      unfold Packet.pairing
      refine integral_congr_ae (Filter.Eventually.of_forall fun j => ?_)
      show P.share j • Packet.phasor (⟪l • P.k j, l⁻¹ • x₀⟫ - P.ω j * 0) =
        P.share j • Packet.phasor (⟪P.k j, x₀⟫ - P.ω j * 0)
      rw [real_inner_smul_left, real_inner_smul_right, ← mul_assoc, mul_inv_cancel₀ hl.ne',
        one_mul]
    rw [this]
    exact hx
  · rw [norm_smul, Real.norm_eq_abs, abs_inv, abs_of_pos hl, inv_mul_eq_div]

/-! ## D. DT-10, exact -/

theorem dt10 {η h Ecap : ℝ} (hη0 : 0 ≤ η) (hη1 : η < 1) (hh : 0 < h) (hE : 0 < Ecap) :
    Real.pi / (Ecap / (h * (1 - η ^ 2))) = Real.pi * (1 + η) * ((1 - η) * h / Ecap) ∧
      ((1 - η) * h / Ecap) * (Ecap / (h * (1 - η ^ 2))) = 1 / (1 + η) ∧
      Real.pi / (Ecap / h) = Real.pi / (1 - η) * ((1 - η) * h / Ecap) ∧
      1 < Real.pi * (1 + η) ∧ 1 < Real.pi / (1 - η) := by
  have h1 : 0 < 1 - η := sub_pos.mpr hη1
  have h2 : 0 < 1 + η := by linarith
  have h3 : 1 - η ^ 2 = (1 - η) * (1 + η) := by ring
  have h4 : 0 < 1 - η ^ 2 := by rw [h3]; positivity
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · rw [h3]; field_simp
  · rw [h3]; field_simp
  · field_simp
  · nlinarith [Real.pi_gt_three]
  · rw [lt_div_iff₀ h1]; nlinarith [Real.pi_gt_three]

/-! ## E. GP-3 (ii): truncation from above never raises the mean frequency, for every Ω -/

/-- With `a, A` the share and the energy share of the modes at or below Ω, and `b, B` those above
(so `A ≤ Ω a` and `Ω b ≤ B`): `A/a ≤ (A + B)/(a + b)`, cross-multiplied. No condition on Ω. -/
theorem truncated_mean_core {A B a b Ω : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) (hA : A ≤ Ω * a)
    (hB : Ω * b ≤ B) : A * (a + b) ≤ (A + B) * a := by
  nlinarith [mul_le_mul_of_nonneg_right hA hb, mul_le_mul_of_nonneg_right hB ha]

end CheckGrain

#print axioms CheckGrain.distinguishable_finite_action
#print axioms CheckGrain.packet_distinguishable_finite
#print axioms CheckGrain.no_class_floor_without_action_floor
#print axioms CheckGrain.no_space_floor_without_inside
#print axioms CheckGrain.dt10
#print axioms CheckGrain.truncated_mean_core
