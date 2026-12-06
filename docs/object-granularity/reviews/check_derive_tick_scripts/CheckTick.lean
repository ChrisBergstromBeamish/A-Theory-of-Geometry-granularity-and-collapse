import MinimumScale.Pairing
import Mathlib.Analysis.Real.Pi.Bounds

/-!
# CHECK-DERIVE-TICK: the checker's own scratch Lean (not the deriver's file)

Compiled with `lake -d LEAN\patterns env lean`. Not a library file, nothing built,
nothing public. Statements over every `Packet μ` of `MinimumScale.MS` (any mode type, any mode
measure). Purpose: recompute DERIVE-TICK's results independently, in the general case, and close
three points the derivation leaves by hand or states only one way:

* `window_ae`, `band_floor_ae`: T1 with an almost-everywhere band (a weaker hypothesis, so a
  stronger theorem than the scratch `pure_time_band`).
* `family_norm_ae`, `family_attains_ae`: T2 with an almost-everywhere two-ends hypothesis, so that
  with T3 (`attains_only_band`, whose conclusion is almost everywhere) the pair is an exact
  equivalence.
* `ml_ineq`, `zero_energy_floor`, `class_floor_zero`, `duo`, `class_tick_attained`: R7's T5 (the class's
  least pure-time step at η = 0), which the derivation proves by hand only (its TK-6, TK-7 GAP).
* `one_sub_cos_le`, `pure_time_five_fourths`, `class_floor_strict`: every pure-time passing step of
  every packet is at least (5/4)(1 − η)Q/E, so the class floor (1 − η_max)ħ/E_cap of
  DERIVE-GRAIN-PREMISE is strictly below the class's least pure-time step at EVERY η_max < 1,
  not only per packet.
-/

namespace MinimumScale.MS.CheckTick

open MeasureTheory
open scoped RealInnerProductSpace

variable {ι : Type*} [MeasurableSpace ι] {μ : Measure ι}

open Packet

/-! ## Helpers -/

theorem share_zero (P : Packet μ) {j : ι} (hb : P.b j = 0) : P.share j = 0 := by
  simp [Packet.share, hb]

theorem re_phasor (θ : ℝ) : (phasor θ).re = Real.cos θ := by
  rw [phasor, mul_comm]; exact Complex.exp_ofReal_mul_I_re θ

theorem im_phasor (θ : ℝ) : (phasor θ).im = Real.sin θ := by
  rw [phasor, mul_comm]; exact Complex.exp_ofReal_mul_I_im θ

theorem turn_term (s θ m : ℝ) :
    phasor (-m) * (s • phasor θ) = (s : ℂ) * phasor (θ - m) := by
  simp only [phasor, Complex.real_smul]
  rw [mul_left_comm, ← Complex.exp_add]
  congr 2
  push_cast
  ring

theorem phase_measurable (P : Packet μ) (x : Space) (t : ℝ) : Measurable (P.phase x t) :=
  (P.measurable_projection x).sub (P.measurable_ω.mul_const _)

theorem turned_re (P : Packet μ) (x : Space) (t m : ℝ) (hQ : 0 < P.Q) :
    (phasor (-m) * P.pairing x t).re = ∫ j, P.share j * Real.cos (P.phase x t j - m) ∂μ := by
  have e : phasor (-m) * P.pairing x t =
      ∫ j, phasor (-m) * (P.share j • phasor (P.phase x t j)) ∂μ := by
    rw [pairing, integral_const_mul]
  rw [e]
  have h := integral_re ((P.integrable_phases x t hQ).const_mul (phasor (-m)))
  rw [← RCLike.re_to_complex, ← h]
  apply integral_congr_ae
  filter_upwards with j
  rw [turn_term, RCLike.re_to_complex, Complex.re_ofReal_mul, re_phasor]

theorem turned_im (P : Packet μ) (x : Space) (t m : ℝ) (hQ : 0 < P.Q) :
    (phasor (-m) * P.pairing x t).im = ∫ j, P.share j * Real.sin (P.phase x t j - m) ∂μ := by
  have e : phasor (-m) * P.pairing x t =
      ∫ j, phasor (-m) * (P.share j • phasor (P.phase x t j)) ∂μ := by
    rw [pairing, integral_const_mul]
  rw [e]
  have h := integral_im ((P.integrable_phases x t hQ).const_mul (phasor (-m)))
  rw [← RCLike.im_to_complex, ← h]
  apply integral_congr_ae
  filter_upwards with j
  rw [turn_term, RCLike.im_to_complex, Complex.im_ofReal_mul, im_phasor]

theorem int_share_cos (P : Packet μ) (x : Space) (t m : ℝ) (hQ : 0 < P.Q) :
    Integrable (fun j => P.share j * Real.cos (P.phase x t j - m)) μ := by
  apply P.share_integrable.mono'
    (P.share_integrable.aestronglyMeasurable.mul
      (Real.continuous_cos.measurable.comp ((phase_measurable P x t).sub_const m)).aestronglyMeasurable)
  filter_upwards with j
  change ‖P.share j * Real.cos (P.phase x t j - m)‖ ≤ P.share j
  rw [Real.norm_eq_abs, abs_mul, abs_of_nonneg (P.share_nonneg hQ j)]
  exact mul_le_of_le_one_right (P.share_nonneg hQ j) (Real.abs_cos_le_one _)

theorem int_share_sin (P : Packet μ) (x : Space) (t m : ℝ) (hQ : 0 < P.Q) :
    Integrable (fun j => P.share j * Real.sin (P.phase x t j - m)) μ := by
  apply P.share_integrable.mono'
    (P.share_integrable.aestronglyMeasurable.mul
      (Real.continuous_sin.measurable.comp ((phase_measurable P x t).sub_const m)).aestronglyMeasurable)
  filter_upwards with j
  change ‖P.share j * Real.sin (P.phase x t j - m)‖ ≤ P.share j
  rw [Real.norm_eq_abs, abs_mul, abs_of_nonneg (P.share_nonneg hQ j)]
  exact mul_le_of_le_one_right (P.share_nonneg hQ j) (Real.abs_sin_le_one _)

theorem pure_phase (P : Packet μ) (t : ℝ) (j : ι) : P.phase 0 t j = -(P.ω j * t) := by
  simp only [phase, inner_zero_right, zero_sub]

/-! ## T1 with an almost-everywhere band -/

/-- Lemma W, almost-everywhere form. GENERAL. -/
theorem window_ae (P : Packet μ) (x : Space) (t m δ : ℝ) (hQ : 0 < P.Q) (hδ : δ ≤ Real.pi)
    (hwin : ∀ᵐ j ∂μ, P.b j ≠ 0 → |P.phase x t j - m| ≤ δ) :
    Real.cos δ ≤ ‖P.pairing x t‖ := by
  have h1 : Real.cos δ ≤ ∫ j, P.share j * Real.cos (P.phase x t j - m) ∂μ := by
    calc Real.cos δ = ∫ j, P.share j * Real.cos δ ∂μ := by
          rw [integral_mul_const, P.shares_one hQ, one_mul]
      _ ≤ _ := by
          apply integral_mono_ae (P.share_integrable.mul_const _) (int_share_cos P x t m hQ)
          filter_upwards [hwin] with j hj
          by_cases hb : P.b j = 0
          · simp [share_zero P hb]
          · apply mul_le_mul_of_nonneg_left _ (P.share_nonneg hQ j)
            rw [← Real.cos_abs (P.phase x t j - m)]
            exact Real.cos_le_cos_of_nonneg_of_le_pi (abs_nonneg _) hδ (hj hb)
  calc Real.cos δ ≤ _ := h1
    _ = (phasor (-m) * P.pairing x t).re := (turned_re P x t m hQ).symm
    _ ≤ ‖phasor (-m) * P.pairing x t‖ := Complex.re_le_norm _
    _ = ‖P.pairing x t‖ := by rw [norm_mul, phasor_norm, one_mul]

/-- **T1, almost-everywhere band.** Every pure-time passing successor of every packet whose
occupied frequencies lie (almost everywhere) in `[ωlo, ωhi]` has `2·arccos η/(ωhi − ωlo) ≤ |t|`.
GENERAL. -/
theorem band_floor_ae (P : Packet μ) {t η ωlo ωhi : ℝ} (hQ : 0 < P.Q)
    (hband : ∀ᵐ j ∂μ, P.b j ≠ 0 → ωlo ≤ P.ω j ∧ P.ω j ≤ ωhi) (hW : 0 < ωhi - ωlo)
    (hA4 : ‖P.pairing 0 t‖ ≤ η) :
    2 * Real.arccos η / (ωhi - ωlo) ≤ |t| := by
  have hη0 : 0 ≤ η := (norm_nonneg _).trans hA4
  rw [div_le_iff₀ hW]
  rcases le_or_gt ((ωhi - ωlo) * |t| / 2) Real.pi with hsmall | hbig
  · have hwin : ∀ᵐ j ∂μ, P.b j ≠ 0 →
        |P.phase 0 t j - (-((ωlo + ωhi) / 2 * t))| ≤ (ωhi - ωlo) * |t| / 2 := by
      filter_upwards [hband] with j hj hb
      have h1 := hj hb
      have e : P.phase 0 t j - (-((ωlo + ωhi) / 2 * t)) = -((P.ω j - (ωlo + ωhi) / 2) * t) := by
        rw [pure_phase]; ring
      rw [e, abs_neg, abs_mul]
      have hm : |P.ω j - (ωlo + ωhi) / 2| ≤ (ωhi - ωlo) / 2 := by
        rw [abs_le]; constructor <;> linarith [h1.1, h1.2]
      calc |P.ω j - (ωlo + ωhi) / 2| * |t| ≤ (ωhi - ωlo) / 2 * |t| :=
            mul_le_mul_of_nonneg_right hm (abs_nonneg t)
        _ = (ωhi - ωlo) * |t| / 2 := by ring
    have hcos := (window_ae P 0 t _ _ hQ hsmall hwin).trans hA4
    have hpos : 0 ≤ (ωhi - ωlo) * |t| / 2 := by positivity
    have harc := Real.arccos_le_arccos hcos
    rw [Real.arccos_cos hpos hsmall] at harc
    linarith
  · have harc : Real.arccos η ≤ Real.pi / 2 := Real.arccos_le_pi_div_two.mpr hη0
    nlinarith [Real.pi_pos]

/-! ## T2 with an almost-everywhere two-ends hypothesis (the converse of T3 as T3 states it) -/

/-- On the band's family, given almost everywhere: `‖A(0, t)‖ = |cos((ωhi − ωlo) t / 2)|`.
GENERAL over the family (any number of modes, any measure). -/
theorem family_norm_ae (P : Packet μ) {ωlo ωhi : ℝ} (hQ : 0 < P.Q) (hW : 0 < ωhi - ωlo)
    (htwo : ∀ᵐ j ∂μ, P.b j ≠ 0 → P.ω j = ωlo ∨ P.ω j = ωhi)
    (hhalf : P.E / P.Q = (ωlo + ωhi) / 2) (t : ℝ) :
    ‖P.pairing 0 t‖ = |Real.cos ((ωhi - ωlo) * t / 2)| := by
  have hWne : ωhi - ωlo ≠ 0 := hW.ne'
  have plo : ∀ j, P.ω j = ωlo →
      P.phase 0 t j - (-((ωlo + ωhi) / 2 * t)) = (ωhi - ωlo) * t / 2 := by
    intro j h; rw [pure_phase, h]; ring
  have phi : ∀ j, P.ω j = ωhi →
      P.phase 0 t j - (-((ωlo + ωhi) / 2 * t)) = -((ωhi - ωlo) * t / 2) := by
    intro j h; rw [pure_phase, h]; ring
  have hre : (phasor (-(-((ωlo + ωhi) / 2 * t))) * P.pairing 0 t).re =
      Real.cos ((ωhi - ωlo) * t / 2) := by
    rw [turned_re P 0 t _ hQ]
    have hc : ∀ᵐ j ∂μ, P.share j * Real.cos (P.phase 0 t j - (-((ωlo + ωhi) / 2 * t))) =
        P.share j * Real.cos ((ωhi - ωlo) * t / 2) := by
      filter_upwards [htwo] with j hj
      by_cases hb : P.b j = 0
      · simp [share_zero P hb]
      · rcases hj hb with h | h
        · rw [plo j h]
        · rw [phi j h, Real.cos_neg]
    rw [integral_congr_ae hc, integral_mul_const, P.shares_one hQ, one_mul]
  have him : (phasor (-(-((ωlo + ωhi) / 2 * t))) * P.pairing 0 t).im = 0 := by
    rw [turned_im P 0 t _ hQ]
    have hs : ∀ᵐ j ∂μ, P.share j * Real.sin (P.phase 0 t j - (-((ωlo + ωhi) / 2 * t))) =
        (2 / (ωhi - ωlo) * Real.sin ((ωhi - ωlo) * t / 2)) *
          ((ωlo + ωhi) / 2 * P.share j - P.share j * P.ω j) := by
      filter_upwards [htwo] with j hj
      by_cases hb : P.b j = 0
      · simp [share_zero P hb]
      · rcases hj hb with h | h
        · rw [plo j h, h]; field_simp; ring
        · rw [phi j h, Real.sin_neg, h]; field_simp; ring
    rw [integral_congr_ae hs, integral_const_mul,
      integral_sub (P.share_integrable.const_mul _) P.weighted_frequency.1,
      integral_const_mul, P.shares_one hQ, P.weighted_frequency.2, hhalf]
    ring
  have hz : phasor (-(-((ωlo + ωhi) / 2 * t))) * P.pairing 0 t =
      ((Real.cos ((ωhi - ωlo) * t / 2) : ℝ) : ℂ) := by
    apply Complex.ext
    · rw [hre, Complex.ofReal_re]
    · rw [him, Complex.ofReal_im]
  calc ‖P.pairing 0 t‖ = ‖phasor (-(-((ωlo + ωhi) / 2 * t))) * P.pairing 0 t‖ := by
        rw [norm_mul, phasor_norm, one_mul]
    _ = |Real.cos ((ωhi - ωlo) * t / 2)| := by rw [hz, Complex.norm_real, Real.norm_eq_abs]

/-- **T2, almost-everywhere form.** Every packet with almost every occupied mode at `ωlo` or `ωhi`
and `E/Q = (ωlo + ωhi)/2` has `‖A(0, 2·arccos η/(ωhi − ωlo))‖ = η` for every `η ∈ [0, 1]`.
GENERAL. With T3 (`attains_only_band`, conclusion almost everywhere) this is an exact equivalence. -/
theorem family_attains_ae (P : Packet μ) {ωlo ωhi η : ℝ} (hQ : 0 < P.Q) (hW : 0 < ωhi - ωlo)
    (htwo : ∀ᵐ j ∂μ, P.b j ≠ 0 → P.ω j = ωlo ∨ P.ω j = ωhi)
    (hhalf : P.E / P.Q = (ωlo + ωhi) / 2) (hη0 : 0 ≤ η) (hη1 : η ≤ 1) :
    ‖P.pairing 0 (2 * Real.arccos η / (ωhi - ωlo))‖ = η := by
  have hWne : ωhi - ωlo ≠ 0 := hW.ne'
  rw [family_norm_ae P hQ hW htwo hhalf]
  have e : (ωhi - ωlo) * (2 * Real.arccos η / (ωhi - ωlo)) / 2 = Real.arccos η := by
    field_simp
  rw [e, Real.cos_arccos (by linarith) hη1, abs_of_nonneg hη0]

/-! ## The π/2 lemma (Margolus–Levitin's inequality), and the class's least step at η = 0 -/

/-- `1 − cos x ≤ (2/π)(x + sin x)` for every `x ≥ 0`. Mathematics. -/
theorem ml_ineq {x : ℝ} (hx : 0 ≤ x) : 1 - Real.cos x ≤ 2 / Real.pi * (x + Real.sin x) := by
  have hpi3 := Real.pi_gt_three
  have hpi315 := Real.pi_lt_d2
  have hpipos := Real.pi_pos
  rcases le_or_gt x (Real.pi / 2) with h1 | h1
  · -- [0, π/2]: 1 − (2/π) x ≤ cos x and sin x ≥ 0
    have hc := Real.one_sub_mul_le_cos hx h1
    have hs := Real.sin_nonneg_of_nonneg_of_le_pi hx (by linarith)
    have : 0 ≤ 2 / Real.pi * Real.sin x := by positivity
    have e : 2 / Real.pi * (x + Real.sin x) = 2 / Real.pi * x + 2 / Real.pi * Real.sin x := by ring
    linarith
  rcases le_or_gt x Real.pi with h2 | h2
  · -- [π/2, π]: write x = π − u, u ∈ [0, π/2]
    obtain ⟨u, rfl⟩ : ∃ u, x = Real.pi - u := ⟨Real.pi - x, by ring⟩
    have hu0 : 0 ≤ u := by linarith
    have hu1 : u ≤ Real.pi / 2 := by linarith
    have hu2 : u ≤ 1.575 := by linarith
    rw [Real.cos_pi_sub, Real.sin_pi_sub]
    -- u − sin u ≤ u³/6, and ≥ 0
    have hsub : u - Real.sin u ≤ u ^ 3 / 6 := by
      have h := Real.abs_sub_sin_le u
      rw [abs_of_nonneg hu0] at h
      exact (le_abs_self _).trans h
    have hsub0 : 0 ≤ u - Real.sin u := by linarith [Real.sin_le hu0]
    -- 1 − cos u = 2 sin²(u/2) ≥ 2 (u/2 − (u/2)³/6)²
    have hhalf : 1 - Real.cos u = 2 * Real.sin (u / 2) ^ 2 := by
      have e2 : 2 * (u / 2) = u := by ring
      rw [Real.sin_sq_eq_half_sub, e2]; ring
    have hsl : u / 2 - (u / 2) ^ 3 / 6 ≤ Real.sin (u / 2) := Real.sin_ge_sub_cube (by linarith)
    have hc0 : 0.44 ≤ 1 / 2 - u ^ 2 / 48 := by nlinarith
    have ha0 : 0 ≤ u / 2 - (u / 2) ^ 3 / 6 := by
      have e3 : u / 2 - (u / 2) ^ 3 / 6 = u * (1 / 2 - u ^ 2 / 48) := by ring
      rw [e3]; positivity
    have hsq : (u / 2 - (u / 2) ^ 3 / 6) ^ 2 ≤ Real.sin (u / 2) ^ 2 :=
      pow_le_pow_left₀ ha0 hsl 2
    have key : 0 ≤ 2 * (1 / 2 - u ^ 2 / 48) ^ 2 - u / 9 := by nlinarith
    have hpoly : u ^ 3 / 9 ≤ 2 * (u / 2 - (u / 2) ^ 3 / 6) ^ 2 := by
      have e3 : u / 2 - (u / 2) ^ 3 / 6 = u * (1 / 2 - u ^ 2 / 48) := by ring
      rw [e3]
      nlinarith [mul_nonneg (sq_nonneg u) key]
    have h23 : 2 / Real.pi ≤ 2 / 3 := div_le_div_of_nonneg_left (by norm_num) (by norm_num) hpi3.le
    have hlhs : 2 / Real.pi * (u - Real.sin u) ≤ u ^ 3 / 9 := by
      calc 2 / Real.pi * (u - Real.sin u) ≤ 2 / 3 * (u - Real.sin u) :=
            mul_le_mul_of_nonneg_right h23 hsub0
        _ ≤ 2 / 3 * (u ^ 3 / 6) := mul_le_mul_of_nonneg_left hsub (by norm_num)
        _ = u ^ 3 / 9 := by ring
    have e4 : 2 / Real.pi * (Real.pi - u + Real.sin u) = 2 - 2 / Real.pi * (u - Real.sin u) := by
      field_simp; ring
    rw [e4]
    linarith
  · -- x > π: x + sin x ≥ π
    have hs : -(x - Real.pi) ≤ Real.sin x := by
      have h := Real.abs_sin_sub_sin_le x Real.pi
      rw [Real.sin_pi, sub_zero, abs_of_pos (by linarith : (0 : ℝ) < x - Real.pi)] at h
      linarith [neg_abs_le (Real.sin x)]
    have hge : Real.pi ≤ x + Real.sin x := by linarith
    have h2pi : 2 / Real.pi * Real.pi = 2 := by field_simp
    have : 2 ≤ 2 / Real.pi * (x + Real.sin x) := by
      calc (2 : ℝ) = 2 / Real.pi * Real.pi := h2pi.symm
        _ ≤ 2 / Real.pi * (x + Real.sin x) := mul_le_mul_of_nonneg_left hge (by positivity)
    linarith [Real.neg_one_le_cos x]

/-- **E0 at the band's lower end.** For every packet whose occupied frequencies are at least
`ωlo`, every zero of the pure-time pairing has `π/2 ≤ (E/Q − ωlo)·|t|`. GENERAL. -/
theorem zero_energy_floor (P : Packet μ) {t ωlo : ℝ} (hQ : 0 < P.Q)
    (hlo : ∀ j, P.b j ≠ 0 → ωlo ≤ P.ω j) (hA : P.pairing 0 t = 0) :
    Real.pi / 2 ≤ (P.E / P.Q - ωlo) * |t| := by
  have hpipos := Real.pi_pos
  -- turn by m = −ωlo·t: θ_j − m = −(ω_j − ωlo) t
  have hph : ∀ j, P.phase 0 t j - (-(ωlo * t)) = -((P.ω j - ωlo) * t) := by
    intro j; rw [pure_phase]; ring
  have hre0 : ∫ j, P.share j * Real.cos (P.phase 0 t j - (-(ωlo * t))) ∂μ = 0 := by
    rw [← turned_re P 0 t _ hQ, hA, mul_zero, Complex.zero_re]
  have him0 : ∫ j, P.share j * Real.sin (P.phase 0 t j - (-(ωlo * t))) ∂μ = 0 := by
    rw [← turned_im P 0 t _ hQ, hA, mul_zero, Complex.zero_im]
  -- σ = −1 for t ≥ 0, +1 for t < 0: sin((ω − ωlo)|t|) = σ·sin(θ − m), cos((ω − ωlo)|t|) = cos(θ − m)
  obtain ⟨σ, hσc, hσs⟩ : ∃ σ : ℝ, (∀ j, Real.cos ((P.ω j - ωlo) * |t|) =
      Real.cos (P.phase 0 t j - (-(ωlo * t)))) ∧ (∀ j, Real.sin ((P.ω j - ωlo) * |t|) =
      σ * Real.sin (P.phase 0 t j - (-(ωlo * t)))) := by
    rcases le_or_gt 0 t with ht | ht
    · refine ⟨-1, fun j => ?_, fun j => ?_⟩
      · rw [hph, abs_of_nonneg ht, Real.cos_neg]
      · rw [hph, abs_of_nonneg ht, Real.sin_neg]; ring
    · refine ⟨1, fun j => ?_, fun j => ?_⟩
      · rw [hph, abs_of_neg ht, show (P.ω j - ωlo) * -t = -((P.ω j - ωlo) * t) by ring]
      · rw [hph, abs_of_neg ht, one_mul, show (P.ω j - ωlo) * -t = -((P.ω j - ωlo) * t) by ring]
  -- pointwise: p cos(θ − m) ≥ p − (2/π)(p (ω − ωlo)|t|) − (2/π) σ p sin(θ − m)
  have hpt : ∀ j, P.share j - 2 / Real.pi * |t| * (P.share j * P.ω j - P.share j * ωlo)
      - 2 / Real.pi * σ * (P.share j * Real.sin (P.phase 0 t j - (-(ωlo * t)))) ≤
      P.share j * Real.cos (P.phase 0 t j - (-(ωlo * t))) := by
    intro j
    by_cases hb : P.b j = 0
    · simp [share_zero P hb]
    · have hx : 0 ≤ (P.ω j - ωlo) * |t| := mul_nonneg (by linarith [hlo j hb]) (abs_nonneg t)
      have hml := ml_ineq hx
      rw [hσc j, hσs j] at hml
      have hp := P.share_nonneg hQ j
      have := mul_le_mul_of_nonneg_left hml hp
      nlinarith
  have hI4 : Integrable (fun j => P.share j * P.ω j - P.share j * ωlo) μ :=
    P.weighted_frequency.1.sub (P.share_integrable.mul_const ωlo)
  have hI3 : Integrable (fun j => 2 / Real.pi * |t| * (P.share j * P.ω j - P.share j * ωlo)) μ :=
    hI4.const_mul _
  have hI2 : Integrable (fun j => 2 / Real.pi * σ *
      (P.share j * Real.sin (P.phase 0 t j - (-(ωlo * t))))) μ :=
    (int_share_sin P 0 t _ hQ).const_mul _
  have hI1 : Integrable (fun j => P.share j - 2 / Real.pi * |t| *
      (P.share j * P.ω j - P.share j * ωlo)) μ :=
    P.share_integrable.sub hI3
  have hint_l : Integrable (fun j => P.share j - 2 / Real.pi * |t| * (P.share j * P.ω j - P.share j * ωlo)
      - 2 / Real.pi * σ * (P.share j * Real.sin (P.phase 0 t j - (-(ωlo * t))))) μ :=
    hI1.sub hI2
  have hmono := integral_mono hint_l (int_share_cos P 0 t _ hQ) hpt
  have hcalc : ∫ j, (P.share j - 2 / Real.pi * |t| * (P.share j * P.ω j - P.share j * ωlo)
      - 2 / Real.pi * σ * (P.share j * Real.sin (P.phase 0 t j - (-(ωlo * t))))) ∂μ =
      1 - 2 / Real.pi * |t| * (P.E / P.Q - ωlo) := by
    rw [integral_sub hI1 hI2, integral_sub P.share_integrable hI3, integral_const_mul,
      integral_const_mul, him0, integral_sub P.weighted_frequency.1 (P.share_integrable.mul_const ωlo),
      integral_mul_const, P.shares_one hQ, P.weighted_frequency.2]
    ring
  rw [hcalc, hre0] at hmono
  -- hmono : 1 − (2/π)|t|(E/Q − ωlo) ≤ 0
  have e : 2 / Real.pi * |t| * (P.E / P.Q - ωlo) * (Real.pi / 2) =
      (P.E / P.Q - ωlo) * |t| := by field_simp
  have h3 : 1 * (Real.pi / 2) ≤ 2 / Real.pi * |t| * (P.E / P.Q - ωlo) * (Real.pi / 2) :=
    mul_le_mul_of_nonneg_right (by linarith) (by positivity)
  linarith

/-- **T5, the lower bound (R7).** Every packet of O's class (occupied frequencies in `[ωf, ωm]`,
action at least `ħ`, energy at most `cap`, `ωf·ħ < cap`) and every zero of its pure-time pairing:
`π / min(ωm − ωf, 2(cap/ħ − ωf)) ≤ |t|`. GENERAL. -/
theorem class_floor_zero (P : Packet μ) {t ωf ωm ħ cap : ℝ} (hħ : 0 < ħ) (hQ : ħ ≤ P.Q)
    (hE : P.E ≤ cap) (hband : ∀ j, P.b j ≠ 0 → ωf ≤ P.ω j ∧ P.ω j ≤ ωm) (hW : ωf < ωm)
    (hcap : ωf < cap / ħ) (hA : P.pairing 0 t = 0) :
    Real.pi / min (ωm - ωf) (2 * (cap / ħ - ωf)) ≤ |t| := by
  have hQ0 : 0 < P.Q := hħ.trans_le hQ
  have hpipos := Real.pi_pos
  -- the band part (T1 at η = 0)
  have h1 : 2 * Real.arccos 0 / (ωm - ωf) ≤ |t| :=
    band_floor_ae P hQ0 (ae_of_all _ hband) (by linarith) (by rw [hA, norm_zero])
  rw [Real.arccos_zero] at h1
  have h1' : Real.pi / (ωm - ωf) ≤ |t| := by
    have e : 2 * (Real.pi / 2) / (ωm - ωf) = Real.pi / (ωm - ωf) := by ring
    linarith
  -- the energy part (E0 at ωf)
  have h2 := zero_energy_floor P hQ0 (fun j hb => (hband j hb).1) hA
  have hE0 : 0 ≤ P.E := integral_nonneg (fun j => mul_nonneg (P.nonneg_ω j) (sq_nonneg _))
  have hEQ : P.E / P.Q ≤ cap / ħ := by
    have hcap0 : 0 ≤ cap := hE0.trans hE
    calc P.E / P.Q ≤ cap / P.Q := div_le_div_of_nonneg_right hE hQ0.le
      _ ≤ cap / ħ := div_le_div_of_nonneg_left hcap0 hħ hQ
  have hc : 0 < cap / ħ - ωf := by linarith
  have h2' : Real.pi / (2 * (cap / ħ - ωf)) ≤ |t| := by
    rw [div_le_iff₀ (by positivity)]
    have : (P.E / P.Q - ωf) * |t| ≤ (cap / ħ - ωf) * |t| :=
      mul_le_mul_of_nonneg_right (by linarith) (abs_nonneg t)
    nlinarith
  rcases le_total (ωm - ωf) (2 * (cap / ħ - ωf)) with h | h
  · rw [min_eq_left h]; exact h1'
  · rw [min_eq_right h]; exact h2'

/-- A two-mode packet: action `q`, half at frequency `a`, half at `b`, wavenumbers zero.
A member of the class, used for attainment only. -/
noncomputable def duo (q a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    Packet (Measure.count : Measure (Fin 2)) where
  b := fun _ => (Real.sqrt (q / 2) : ℂ)
  k := fun _ => 0
  ω := ![a, b]
  measurable_b := measurable_const
  measurable_projection := fun _ => Measurable.of_discrete
  measurable_ω := Measurable.of_discrete
  nonneg_ω := fun j => by fin_cases j <;> simp [ha, hb]
  action_finite := Integrable.of_finite
  energy_finite := Integrable.of_finite

theorem duo_facts {q a b : ℝ} (hq : 0 < q) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    (duo q a b ha hb).Q = q ∧ (duo q a b ha hb).E = (a + b) * q / 2 ∧
    (∀ j, (duo q a b ha hb).ω j = a ∨ (duo q a b ha hb).ω j = b) ∧
    ∀ t, (duo q a b ha hb).pairing 0 t = (phasor (-(a * t)) + phasor (-(b * t))) / 2 := by
  have hn : ∀ j, ‖(duo q a b ha hb).b j‖ ^ 2 = q / 2 := by
    intro j
    simp only [duo, Complex.norm_real, Real.norm_eq_abs, sq_abs]
    exact Real.sq_sqrt (by linarith)
  have hQ : (duo q a b ha hb).Q = q := by
    rw [Packet.Q, integral_count, Fin.sum_univ_two, hn, hn]; ring
  refine ⟨hQ, ?_, ?_, ?_⟩
  · rw [Packet.E, integral_count, Fin.sum_univ_two, hn, hn]
    simp only [duo, Matrix.cons_val_zero, Matrix.cons_val_one]
    ring
  · intro j; fin_cases j <;> simp [duo]
  · intro t
    rw [pairing, integral_count, Fin.sum_univ_two]
    simp only [Packet.share, hn, hQ, pure_phase]
    simp only [duo, Matrix.cons_val_zero, Matrix.cons_val_one, Complex.real_smul]
    have hq2 : q / 2 / q = 1 / 2 := by field_simp
    rw [hq2]
    push_cast
    ring

/-- **T5, attainment.** For every class (`0 ≤ ωf < ωm`, `ħ > 0`, `ωf < cap/ħ`) and
`Δ = min(ωm − ωf, 2(cap/ħ − ωf))`, the packet with action `ħ`, half at `ωf` and half at `ωf + Δ`,
is in the class and its pure-time pairing vanishes at `π/Δ`. With `class_floor_zero`: the class's
least pure-time step at η = 0 is exactly `π/Δ`, for a class that admits modes at `ωf` and `ωf + Δ`.
GENERAL over the classes. -/
theorem class_tick_attained {ωf ωm ħ cap : ℝ} (hf : 0 ≤ ωf) (hW : ωf < ωm) (hħ : 0 < ħ)
    (hcap : ωf < cap / ħ) :
    let Δ := min (ωm - ωf) (2 * (cap / ħ - ωf))
    ∃ hΔ : 0 ≤ ωf + Δ,
      (duo ħ ωf (ωf + Δ) hf hΔ).Q = ħ ∧ (duo ħ ωf (ωf + Δ) hf hΔ).E ≤ cap ∧
      (∀ j, ωf ≤ (duo ħ ωf (ωf + Δ) hf hΔ).ω j ∧ (duo ħ ωf (ωf + Δ) hf hΔ).ω j ≤ ωm) ∧
      (duo ħ ωf (ωf + Δ) hf hΔ).pairing 0 (Real.pi / Δ) = 0 := by
  intro Δ
  have hΔpos : 0 < Δ := lt_min (by linarith) (by linarith)
  have hΔ1 : Δ ≤ ωm - ωf := min_le_left _ _
  have hΔ2 : Δ ≤ 2 * (cap / ħ - ωf) := min_le_right _ _
  have hΔ0 : 0 ≤ ωf + Δ := by linarith
  refine ⟨hΔ0, ?_⟩
  obtain ⟨hQ, hE, hω, hA⟩ := duo_facts hħ hf hΔ0
  refine ⟨hQ, ?_, ?_, ?_⟩
  · rw [hE]
    have : (ωf + (ωf + Δ)) * ħ / 2 = ħ * (ωf + Δ / 2) := by ring
    rw [this]
    have h3 : ωf + Δ / 2 ≤ cap / ħ := by linarith
    calc ħ * (ωf + Δ / 2) ≤ ħ * (cap / ħ) := mul_le_mul_of_nonneg_left h3 hħ.le
      _ = cap := by field_simp
  · intro j
    rcases hω j with h | h <;> rw [h] <;> constructor <;> linarith
  · rw [hA]
    have hΔne : Δ ≠ 0 := hΔpos.ne'
    have phasor_add : ∀ a b : ℝ, phasor (a + b) = phasor a * phasor b := by
      intro a b
      simp only [phasor]
      rw [← Complex.exp_add]
      congr 1
      push_cast
      ring
    have hr : -((ωf + Δ) * (Real.pi / Δ)) = -(ωf * (Real.pi / Δ)) + -Real.pi := by
      field_simp
      ring
    have hsplit : phasor (-((ωf + Δ) * (Real.pi / Δ))) =
        phasor (-(ωf * (Real.pi / Δ))) * phasor (-Real.pi) := by
      rw [hr, phasor_add]
    have hpi : phasor (-Real.pi) = -1 := by
      simp only [phasor]
      rw [show Complex.I * ((-Real.pi : ℝ) : ℂ) = -(Real.pi * Complex.I) by push_cast; ring,
        Complex.exp_neg, Complex.exp_pi_mul_I]
      norm_num
    rw [hsplit, hpi]
    ring

/-! ## The class floor of DERIVE-GRAIN-PREMISE is strictly below the class's least step, every η -/

/-- `1 − cos x ≤ (4/5)·x` for every `x ≥ 0`. Mathematics. -/
theorem one_sub_cos_le {x : ℝ} (hx : 0 ≤ x) : 1 - Real.cos x ≤ 4 / 5 * x := by
  have hpi3 := Real.pi_gt_three
  have hpipos := Real.pi_pos
  rcases le_or_gt x (Real.pi / 2) with h1 | h1
  · have hc := Real.one_sub_mul_le_cos hx h1
    have h25 : 2 / Real.pi ≤ 4 / 5 := by
      rw [div_le_div_iff₀ hpipos (by norm_num)]; linarith
    have := mul_le_mul_of_nonneg_right h25 hx
    linarith
  rcases le_or_gt x (5 / 2) with h2 | h2
  · have h := Real.abs_cos_sub_cos_le x (Real.pi / 2)
    rw [Real.cos_pi_div_two, sub_zero, abs_of_pos (by linarith : (0 : ℝ) < x - Real.pi / 2)] at h
    have : -(x - Real.pi / 2) ≤ Real.cos x := by linarith [neg_abs_le (Real.cos x)]
    linarith
  · linarith [Real.neg_one_le_cos x]

/-- **Every pure-time passing step is at least (5/4)(1 − η)Q/E.** GENERAL: every packet, every
measure, every `η`. (DERIVE-TICK 8.3 shows MS (32)'s `(1 − η)Q/E` is never reached; this shows it is
never approached either: the ratio stays at least 5/4.) -/
theorem pure_time_five_fourths (P : Packet μ) {t η : ℝ} (hQ : 0 < P.Q) (hE : 0 < P.E)
    (hA4 : ‖P.pairing 0 t‖ ≤ η) : 5 / 4 * ((1 - η) * P.Q / P.E) ≤ |t| := by
  -- Re A(0,t) = ∫ p cos(ω|t|)
  have hcj : ∀ j, P.share j * Real.cos (P.phase 0 t j - 0) =
      P.share j * Real.cos (P.ω j * |t|) := by
    intro j
    rw [sub_zero, pure_phase, Real.cos_neg, ← Real.cos_abs (P.ω j * t), abs_mul,
      abs_of_nonneg (P.nonneg_ω j)]
  have hp0 : phasor (-(0 : ℝ)) = 1 := by
    simp only [phasor, neg_zero, Complex.ofReal_zero, mul_zero, Complex.exp_zero]
  have hre : (P.pairing 0 t).re = ∫ j, P.share j * Real.cos (P.ω j * |t|) ∂μ := by
    have h0 := turned_re P 0 t 0 hQ
    rw [hp0, one_mul] at h0
    rw [h0]
    exact integral_congr_ae (ae_of_all _ hcj)
  have hle : (P.pairing 0 t).re ≤ η := (Complex.re_le_norm _).trans hA4
  have hint1 : Integrable (fun j => P.share j * Real.cos (P.ω j * |t|)) μ :=
    (int_share_cos P 0 t 0 hQ).congr (ae_of_all _ hcj)
  have hpt : ∀ j, P.share j - 4 / 5 * |t| * (P.share j * P.ω j) ≤
      P.share j * Real.cos (P.ω j * |t|) := by
    intro j
    have hx : 0 ≤ P.ω j * |t| := mul_nonneg (P.nonneg_ω j) (abs_nonneg t)
    have h := one_sub_cos_le hx
    have hp := P.share_nonneg hQ j
    have := mul_le_mul_of_nonneg_left h hp
    nlinarith
  have hI2 : Integrable (fun j => 4 / 5 * |t| * (P.share j * P.ω j)) μ :=
    P.weighted_frequency.1.const_mul _
  have hI1 : Integrable (fun j => P.share j - 4 / 5 * |t| * (P.share j * P.ω j)) μ :=
    P.share_integrable.sub hI2
  have hmono := integral_mono hI1 hint1 hpt
  have hcalc : ∫ j, (P.share j - 4 / 5 * |t| * (P.share j * P.ω j)) ∂μ =
      1 - 4 / 5 * |t| * (P.E / P.Q) := by
    rw [integral_sub P.share_integrable hI2, integral_const_mul, P.shares_one hQ,
      P.weighted_frequency.2]
  rw [hcalc, ← hre] at hmono
  -- 1 − (4/5)|t| E/Q ≤ Re A ≤ η
  have hEQ : 0 < P.E / P.Q := div_pos hE hQ
  have key : 1 - η ≤ 4 / 5 * |t| * (P.E / P.Q) := by linarith
  have e : 5 / 4 * ((1 - η) * P.Q / P.E) = 5 / 4 * (1 - η) / (P.E / P.Q) := by
    field_simp
  rw [e, div_le_iff₀ hEQ]
  nlinarith

/-- **The class floor is strictly below the class's least step, at every threshold.** For O's
class (action at least `ħ`, energy in `(0, cap]`, threshold `η ≤ ηmax < 1`), every pure-time passing
step has `(1 − ηmax)·ħ/cap < (5/4)(1 − ηmax)·ħ/cap ≤ |t|`. So `(1 − ηmax)ħ/cap` is not the least
pure-time step of the class, nor its infimum. GENERAL. -/
theorem class_floor_strict (P : Packet μ) {t η ηmax ħ cap : ℝ} (hħ : 0 < ħ) (hQ : ħ ≤ P.Q)
    (hE : 0 < P.E) (hcap : P.E ≤ cap) (hη : η ≤ ηmax) (hηmax : ηmax < 1)
    (hA4 : ‖P.pairing 0 t‖ ≤ η) :
    (1 - ηmax) * ħ / cap < 5 / 4 * ((1 - ηmax) * ħ / cap) ∧
      5 / 4 * ((1 - ηmax) * ħ / cap) ≤ |t| := by
  have hQ0 : 0 < P.Q := hħ.trans_le hQ
  have hcap0 : 0 < cap := hE.trans_le hcap
  have hpos : 0 < (1 - ηmax) * ħ / cap := by
    apply div_pos (mul_pos (by linarith) hħ) hcap0
  refine ⟨by linarith, ?_⟩
  have h := pure_time_five_fourths P hQ0 hE hA4
  have hmono : (1 - ηmax) * ħ / cap ≤ (1 - η) * P.Q / P.E := by
    rw [div_le_div_iff₀ hcap0 hE]
    have h1 : (1 - ηmax) * ħ ≤ (1 - η) * P.Q :=
      mul_le_mul (by linarith) hQ hħ.le (by linarith)
    have h2 : 0 ≤ 1 - ηmax := by linarith
    calc (1 - ηmax) * ħ * P.E ≤ (1 - ηmax) * ħ * cap :=
          mul_le_mul_of_nonneg_left hcap (mul_nonneg h2 hħ.le)
      _ ≤ (1 - η) * P.Q * cap := mul_le_mul_of_nonneg_right h1 hcap0.le
  linarith

end MinimumScale.MS.CheckTick

#print axioms MinimumScale.MS.CheckTick.window_ae
#print axioms MinimumScale.MS.CheckTick.band_floor_ae
#print axioms MinimumScale.MS.CheckTick.family_norm_ae
#print axioms MinimumScale.MS.CheckTick.family_attains_ae
#print axioms MinimumScale.MS.CheckTick.ml_ineq
#print axioms MinimumScale.MS.CheckTick.zero_energy_floor
#print axioms MinimumScale.MS.CheckTick.class_floor_zero
#print axioms MinimumScale.MS.CheckTick.duo_facts
#print axioms MinimumScale.MS.CheckTick.class_tick_attained
#print axioms MinimumScale.MS.CheckTick.one_sub_cos_le
#print axioms MinimumScale.MS.CheckTick.pure_time_five_fourths
#print axioms MinimumScale.MS.CheckTick.class_floor_strict
