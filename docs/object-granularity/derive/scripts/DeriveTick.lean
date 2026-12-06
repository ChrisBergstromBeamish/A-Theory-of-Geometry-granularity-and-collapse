import MinimumScale.Pairing

/-!
# DERIVE-TICK scratch (`object-granularity` a12; FIX_LOG_2 T-2): the least pure-time step and π/ω_max

Scratch for the derivation `docs\object-granularity\derive\DERIVE-TICK.md`; compiled with
`lake -d LEAN\patterns env lean`. Not a library file, not built, nothing public.
The math is load bearing; every docstring is narrative only (msg_993).

Class of every statement: every `Packet μ` of `MinimumScale.MS` (any mode type, any mode measure:
counting measure for a finite or countable family, any other measure for a continuous one), every
time `t`, every threshold `η`, every bound on the occupied frequencies. Hypotheses carry the labels
of the derivation: A2 (the packet's finite action and first moment, the structure); A3 (the pairing
is the translate's, `canonical_pairing`) and A4 (`‖pairing‖ ≤ η`) UNTRACED; the top frequency
(every occupied mode has `ω_j ≤ ω_max`) the class's hypothesis, its physical statement a4's.

Fixed after CHECK-DERIVE-TICK (FIX-DERIVE-TICK, 6 December 2026; the file before is
`DeriveTick.lean.before_fix`, beside this one). Correction 2: every hypothesis on the occupied modes
(the window, the band, the two ends, the top, positivity, zero wavenumbers) is now almost
everywhere, so TK-2 (`family_attains_band`) and TK-3 (`attains_only_band`) are one exact
equivalence for every mode measure; each old statement is an instance (`ae_of_all`). Correction 6:
`continuous_pure_pairing`, `least_step_attained` and `least_step_strict` carry the step from every
passing delay to the least one. The checker's own statements (`class_floor_zero`,
`class_tick_attained`, `family_attains_ae`, `band_floor_ae`, `ml_ineq`, `zero_energy_floor`,
`pure_time_five_fourths`, `class_floor_strict`) are in its file
`LEAN\patterns_codex2\check_derive_tick\CheckTick.lean`, cited, not copied.
-/

namespace MinimumScale.MS.TickScratch

open MeasureTheory
open scoped RealInnerProductSpace

variable {ι : Type*} [MeasurableSpace ι] {μ : Measure ι}

open Packet

/-- The share of a mode the packet does not occupy is zero. -/
theorem share_eq_zero_of_b (P : Packet μ) {j : ι} (hb : P.b j = 0) : P.share j = 0 := by
  simp [Packet.share, hb]

/-- The share of an occupied mode is positive. -/
theorem share_pos_of_b (P : Packet μ) (hQ : 0 < P.Q) {j : ι} (hb : P.b j ≠ 0) :
    0 < P.share j := by
  unfold Packet.share
  exact div_pos (by positivity) hQ

/-- A common phase turns one term: `e^{-im} · (s e^{iθ}) = s e^{i(θ - m)}`. -/
theorem rotate_term (s θ m : ℝ) :
    phasor (-m) * (s • phasor θ) = (s : ℂ) * phasor (θ - m) := by
  simp only [phasor, Complex.real_smul]
  rw [mul_left_comm, ← Complex.exp_add]
  congr 2
  push_cast
  ring

theorem phasor_re (θ : ℝ) : (phasor θ).re = Real.cos θ := by
  rw [phasor, mul_comm]
  exact Complex.exp_ofReal_mul_I_re θ

theorem phasor_im (θ : ℝ) : (phasor θ).im = Real.sin θ := by
  rw [phasor, mul_comm]
  exact Complex.exp_ofReal_mul_I_im θ

theorem measurable_phase (P : Packet μ) (x : Space) (t : ℝ) : Measurable (P.phase x t) :=
  (P.measurable_projection x).sub (P.measurable_ω.mul_const _)

/-- The pairing turned by `e^{-im}` is the integral of the turned terms. -/
theorem rotated_pairing (P : Packet μ) (x : Space) (t m : ℝ) :
    phasor (-m) * P.pairing x t =
      ∫ j, phasor (-m) * (P.share j • phasor (P.phase x t j)) ∂μ := by
  rw [pairing, integral_const_mul]

/-- Its real part: `Re(e^{-im} A) = ∫ p_j cos(θ_j - m)`. -/
theorem rotated_re (P : Packet μ) (x : Space) (t m : ℝ) (hQ : 0 < P.Q) :
    (phasor (-m) * P.pairing x t).re = ∫ j, P.share j * Real.cos (P.phase x t j - m) ∂μ := by
  rw [rotated_pairing]
  have h := integral_re ((P.integrable_phases x t hQ).const_mul (phasor (-m)))
  rw [← RCLike.re_to_complex, ← h]
  apply integral_congr_ae
  filter_upwards with j
  rw [rotate_term, RCLike.re_to_complex, Complex.re_ofReal_mul, phasor_re]

/-- Its imaginary part: `Im(e^{-im} A) = ∫ p_j sin(θ_j - m)`. -/
theorem rotated_im (P : Packet μ) (x : Space) (t m : ℝ) (hQ : 0 < P.Q) :
    (phasor (-m) * P.pairing x t).im = ∫ j, P.share j * Real.sin (P.phase x t j - m) ∂μ := by
  rw [rotated_pairing]
  have h := integral_im ((P.integrable_phases x t hQ).const_mul (phasor (-m)))
  rw [← RCLike.im_to_complex, ← h]
  apply integral_congr_ae
  filter_upwards with j
  rw [rotate_term, RCLike.im_to_complex, Complex.im_ofReal_mul, phasor_im]

theorem integrable_share_cos (P : Packet μ) (x : Space) (t m : ℝ) (hQ : 0 < P.Q) :
    Integrable (fun j => P.share j * Real.cos (P.phase x t j - m)) μ := by
  apply P.share_integrable.mono'
    (P.share_integrable.aestronglyMeasurable.mul
      (Real.continuous_cos.measurable.comp ((measurable_phase P x t).sub_const m)).aestronglyMeasurable)
  filter_upwards with j
  change ‖P.share j * Real.cos (P.phase x t j - m)‖ ≤ P.share j
  rw [Real.norm_eq_abs, abs_mul, abs_of_nonneg (P.share_nonneg hQ j)]
  exact mul_le_of_le_one_right (P.share_nonneg hQ j) (Real.abs_cos_le_one _)

theorem integrable_share_sin (P : Packet μ) (x : Space) (t m : ℝ) (hQ : 0 < P.Q) :
    Integrable (fun j => P.share j * Real.sin (P.phase x t j - m)) μ := by
  apply P.share_integrable.mono'
    (P.share_integrable.aestronglyMeasurable.mul
      (Real.continuous_sin.measurable.comp ((measurable_phase P x t).sub_const m)).aestronglyMeasurable)
  filter_upwards with j
  change ‖P.share j * Real.sin (P.phase x t j - m)‖ ≤ P.share j
  rw [Real.norm_eq_abs, abs_mul, abs_of_nonneg (P.share_nonneg hQ j)]
  exact mul_le_of_le_one_right (P.share_nonneg hQ j) (Real.abs_sin_le_one _)

/-- **Lemma W (the phase window).** For every packet, every step `(x, t)`, every centre `m` and
every half-width `0 ≤ δ ≤ π`: if almost every occupied mode's phase lies within `δ` of `m`, then
`cos δ ≤ ‖A(x, t)‖`. GENERAL (every packet, every mode measure, every step). Fixed after
CHECK-DERIVE-TICK, correction 2 (optional part): the window is assumed almost everywhere (the
checker's `window_ae`), a weaker hypothesis than at every occupied mode. -/
theorem window_integral_ge (P : Packet μ) (x : Space) (t m δ : ℝ) (hQ : 0 < P.Q)
    (hδ : δ ≤ Real.pi) (hwin : ∀ᵐ j ∂μ, P.b j ≠ 0 → |P.phase x t j - m| ≤ δ) :
    Real.cos δ ≤ ∫ j, P.share j * Real.cos (P.phase x t j - m) ∂μ := by
  calc Real.cos δ = ∫ j, P.share j * Real.cos δ ∂μ := by
        rw [integral_mul_const, P.shares_one hQ, one_mul]
    _ ≤ _ := by
      apply integral_mono_ae (P.share_integrable.mul_const _) (integrable_share_cos P x t m hQ)
      filter_upwards [hwin] with j hj
      by_cases hb : P.b j = 0
      · simp [share_eq_zero_of_b P hb]
      · apply mul_le_mul_of_nonneg_left _ (P.share_nonneg hQ j)
        rw [← Real.cos_abs (P.phase x t j - m)]
        exact Real.cos_le_cos_of_nonneg_of_le_pi (abs_nonneg _) hδ (hj hb)

theorem window (P : Packet μ) (x : Space) (t m δ : ℝ) (hQ : 0 < P.Q) (hδ : δ ≤ Real.pi)
    (hwin : ∀ᵐ j ∂μ, P.b j ≠ 0 → |P.phase x t j - m| ≤ δ) :
    Real.cos δ ≤ ‖P.pairing x t‖ := by
  calc Real.cos δ ≤ _ := window_integral_ge P x t m δ hQ hδ hwin
    _ = (phasor (-m) * P.pairing x t).re := (rotated_re P x t m hQ).symm
    _ ≤ ‖phasor (-m) * P.pairing x t‖ := Complex.re_le_norm _
    _ = ‖P.pairing x t‖ := by rw [norm_mul, phasor_norm, one_mul]

/-- The pure-time phase about the band's middle: `|θ_j - m| = |ω_j - mid|·|t|`. -/
theorem pure_phase_offset (P : Packet μ) (t mid : ℝ) (j : ι) :
    |P.phase 0 t j - (-(mid * t))| = |P.ω j - mid| * |t| := by
  simp only [phase, inner_zero_right, zero_sub]
  rw [show -(P.ω j * t) - -(mid * t) = -((P.ω j - mid) * t) by ring, abs_neg, abs_mul]

/-- **Theorem T1 (the band).** For every packet whose occupied frequencies lie (almost everywhere)
in `[ωlo, ωhi]` with `W = ωhi - ωlo > 0`, every pure-time passing successor (`‖A(0, t)‖ ≤ η`) has
`2·arccos η / W ≤ |t|`. GENERAL. It uses A2 (the structure), A3 (the pairing), A4 and the band;
no action floor (A1), no energy cap (A6), no condition on the wavenumbers (CB-INSIDE). Fixed after
CHECK-DERIVE-TICK, correction 2 (optional part, the checker's `band_floor_ae`): the band is
assumed almost everywhere. -/
theorem pure_time_band (P : Packet μ) {t η ωlo ωhi : ℝ} (hQ : 0 < P.Q)
    (hband : ∀ᵐ j ∂μ, P.b j ≠ 0 → ωlo ≤ P.ω j ∧ P.ω j ≤ ωhi) (hW : 0 < ωhi - ωlo)
    (hA4 : ‖P.pairing 0 t‖ ≤ η) :
    2 * Real.arccos η / (ωhi - ωlo) ≤ |t| := by
  have hη0 : 0 ≤ η := (norm_nonneg _).trans hA4
  rw [div_le_iff₀ hW]
  by_cases hsmall : (ωhi - ωlo) * |t| / 2 ≤ Real.pi
  · have hwin : ∀ᵐ j ∂μ, P.b j ≠ 0 →
        |P.phase 0 t j - (-((ωlo + ωhi) / 2 * t))| ≤ (ωhi - ωlo) * |t| / 2 := by
      filter_upwards [hband] with j hj hb
      rw [pure_phase_offset]
      have h1 := hj hb
      have hm : |P.ω j - (ωlo + ωhi) / 2| ≤ (ωhi - ωlo) / 2 := by
        rw [abs_le]; constructor <;> linarith [h1.1, h1.2]
      calc |P.ω j - (ωlo + ωhi) / 2| * |t| ≤ (ωhi - ωlo) / 2 * |t| :=
            mul_le_mul_of_nonneg_right hm (abs_nonneg t)
        _ = (ωhi - ωlo) * |t| / 2 := by ring
    have hcos : Real.cos ((ωhi - ωlo) * |t| / 2) ≤ η :=
      (window P 0 t _ _ hQ hsmall hwin).trans hA4
    have hpos : 0 ≤ (ωhi - ωlo) * |t| / 2 := by positivity
    have harc := Real.arccos_le_arccos hcos
    rw [Real.arccos_cos hpos hsmall] at harc
    linarith
  · push Not at hsmall
    have harc : Real.arccos η ≤ Real.pi / 2 := Real.arccos_le_pi_div_two.mpr hη0
    have hpi := Real.pi_pos
    nlinarith

/-- **Theorem T1, top-frequency form.** For every packet whose occupied frequencies are at most
`ωmax > 0`: every pure-time passing successor has `2·arccos η / ωmax ≤ |t|`. The lower end of the
band is the structure's `0 ≤ ω_j` (A2). GENERAL. -/
theorem pure_time_top (P : Packet μ) {t η ωmax : ℝ} (hQ : 0 < P.Q)
    (htop : ∀ᵐ j ∂μ, P.b j ≠ 0 → P.ω j ≤ ωmax) (hωmax : 0 < ωmax)
    (hA4 : ‖P.pairing 0 t‖ ≤ η) :
    2 * Real.arccos η / ωmax ≤ |t| := by
  have hband : ∀ᵐ j ∂μ, P.b j ≠ 0 → (0 : ℝ) ≤ P.ω j ∧ P.ω j ≤ ωmax := by
    filter_upwards [htop] with j hj hb
    exact ⟨P.nonneg_ω j, hj hb⟩
  have h := pure_time_band P (ωlo := 0) (ωhi := ωmax) hQ hband (by simpa using hωmax) hA4
  simpa using h

/-- **At η = 0: π/ω_max is a lower bound of every pure-time zero of the pairing.** GENERAL. -/
theorem pure_time_top_zero (P : Packet μ) {t ωmax : ℝ} (hQ : 0 < P.Q)
    (htop : ∀ᵐ j ∂μ, P.b j ≠ 0 → P.ω j ≤ ωmax) (hωmax : 0 < ωmax)
    (hA4 : ‖P.pairing 0 t‖ ≤ 0) :
    Real.pi / ωmax ≤ |t| := by
  have h := pure_time_top P hQ htop hωmax hA4
  rw [Real.arccos_zero] at h
  calc Real.pi / ωmax = 2 * (Real.pi / 2) / ωmax := by ring
    _ ≤ |t| := h

/-- `(1 + e^{-iθ})/2 = e^{-iθ/2} cos(θ/2)`. -/
theorem half_sum_phasor (θ : ℝ) :
    (1 + phasor (-θ)) / 2 = phasor (-(θ / 2)) * (Real.cos (θ / 2) : ℂ) := by
  have h2 : (Real.cos (θ / 2) : ℂ) =
      (Complex.exp (((θ / 2 : ℝ) : ℂ) * Complex.I) + Complex.exp (-((θ / 2 : ℝ) : ℂ) * Complex.I)) / 2 := by
    rw [Complex.ofReal_cos, ← Complex.two_cos]
    ring
  rw [h2]
  simp only [phasor]
  rw [mul_div_assoc', mul_add, ← Complex.exp_add, ← Complex.exp_add]
  have e1 : Complex.I * ((-(θ / 2) : ℝ) : ℂ) + ((θ / 2 : ℝ) : ℂ) * Complex.I = 0 := by
    push_cast; ring
  have e2 : Complex.I * ((-(θ / 2) : ℝ) : ℂ) + -((θ / 2 : ℝ) : ℂ) * Complex.I =
      Complex.I * ((-θ : ℝ) : ℂ) := by
    push_cast; ring
  rw [e1, e2, Complex.exp_zero]

theorem norm_half_sum_phasor (θ : ℝ) :
    ‖(1 + phasor (-θ)) / 2‖ = |Real.cos (θ / 2)| := by
  rw [half_sum_phasor, norm_mul, phasor_norm, one_mul, Complex.norm_real, Real.norm_eq_abs]

/-- **The band's family: almost every occupied mode at the two ends `ωlo`, `ωhi`, half the shares
at each (`E/Q = (ωlo + ωhi)/2`).** For every packet of the family, any number of modes and any mode
measure: `A(0, t) = e^{-iωlo t}·(1 + e^{-iWt})/2`, `W = ωhi - ωlo`. GENERAL over the family. Fixed
after CHECK-DERIVE-TICK, correction 2: the two-ends hypothesis is almost everywhere (the checker's
`family_attains_ae`), the form `attains_only_band` concludes, so that TK-2 and TK-3 are one exact
equivalence for every mode measure. -/
theorem family_pairing_band (P : Packet μ) {ωlo ωhi : ℝ} (hQ : 0 < P.Q) (hW : 0 < ωhi - ωlo)
    (htwo : ∀ᵐ j ∂μ, P.b j ≠ 0 → P.ω j = ωlo ∨ P.ω j = ωhi)
    (hhalf : P.E / P.Q = (ωlo + ωhi) / 2) (t : ℝ) :
    P.pairing 0 t = phasor (-(ωlo * t)) * ((1 + phasor (-((ωhi - ωlo) * t))) / 2) := by
  set e : ℂ := phasor (-((ωhi - ωlo) * t)) with he
  set g : ℂ := phasor (-(ωlo * t)) with hg
  have hWc : ((ωhi - ωlo : ℝ) : ℂ) ≠ 0 := by exact_mod_cast hW.ne'
  have hpt : ∀ᵐ j ∂μ, P.share j • phasor (P.phase 0 t j) =
      g * ((P.share j : ℂ) + ((P.share j * P.ω j - P.share j * ωlo : ℝ) : ℂ) *
        ((e - 1) / ((ωhi - ωlo : ℝ) : ℂ))) := by
    filter_upwards [htwo] with j hj
    by_cases hb : P.b j = 0
    · simp [share_eq_zero_of_b P hb]
    · rcases hj hb with h0 | h1
      · simp only [phase, inner_zero_right, zero_sub, h0, Complex.real_smul, hg, sub_self,
          Complex.ofReal_zero, zero_mul, add_zero]
        ring
      · simp only [phase, inner_zero_right, zero_sub, h1, Complex.real_smul, hg, he]
        have hsplit : phasor (-(ωhi * t)) = phasor (-(ωlo * t)) * phasor (-((ωhi - ωlo) * t)) := by
          simp only [phasor]
          rw [← Complex.exp_add]
          congr 1
          push_cast
          ring
        rw [hsplit]
        field_simp
        push_cast
        ring
  have hint1 : Integrable (fun j => (P.share j : ℂ)) μ := P.share_integrable.ofReal
  have hint2 : Integrable (fun j => ((P.share j * P.ω j - P.share j * ωlo : ℝ) : ℂ) *
      ((e - 1) / ((ωhi - ωlo : ℝ) : ℂ))) μ :=
    ((P.weighted_frequency.1.sub (P.share_integrable.mul_const ωlo)).ofReal).mul_const _
  rw [pairing, integral_congr_ae hpt]
  rw [integral_const_mul, integral_add hint1 hint2, integral_mul_const, integral_complex_ofReal,
    integral_complex_ofReal, integral_sub P.weighted_frequency.1 (P.share_integrable.mul_const ωlo),
    integral_mul_const, P.shares_one hQ, P.weighted_frequency.2, hhalf]
  congr 1
  rw [show ((ωlo + ωhi) / 2 - 1 * ωlo : ℝ) = (ωhi - ωlo) / 2 by ring, Complex.ofReal_div,
    Complex.ofReal_one]
  field_simp
  push_cast
  ring

/-- `‖A(0, t)‖ = |cos(Wt/2)|` on the band's family. -/
theorem family_norm_band (P : Packet μ) {ωlo ωhi : ℝ} (hQ : 0 < P.Q) (hW : 0 < ωhi - ωlo)
    (htwo : ∀ᵐ j ∂μ, P.b j ≠ 0 → P.ω j = ωlo ∨ P.ω j = ωhi)
    (hhalf : P.E / P.Q = (ωlo + ωhi) / 2) (t : ℝ) :
    ‖P.pairing 0 t‖ = |Real.cos ((ωhi - ωlo) * t / 2)| := by
  rw [family_pairing_band P hQ hW htwo hhalf, norm_mul, phasor_norm, one_mul,
    norm_half_sum_phasor]

/-- **The band's family attains the bound T1, for every `η ∈ [0, 1]`:**
`‖A(0, 2·arccos η/W)‖ = η`. With `pure_time_band`, the least pure-time step of every packet of
the family is exactly `2·arccos η/W`. GENERAL over the family. With `attains_only_band` (whose
conclusion is the same almost-everywhere two-ends hypothesis and `E/Q = (ωlo + ωhi)/2`), an exact
equivalence for every mode measure (CHECK-DERIVE-TICK, correction 2). -/
theorem family_attains_band (P : Packet μ) {ωlo ωhi η : ℝ} (hQ : 0 < P.Q) (hW : 0 < ωhi - ωlo)
    (htwo : ∀ᵐ j ∂μ, P.b j ≠ 0 → P.ω j = ωlo ∨ P.ω j = ωhi)
    (hhalf : P.E / P.Q = (ωlo + ωhi) / 2) (hη0 : 0 ≤ η) (hη1 : η ≤ 1) :
    ‖P.pairing 0 (2 * Real.arccos η / (ωhi - ωlo))‖ = η := by
  rw [family_norm_band P hQ hW htwo hhalf]
  have : (ωhi - ωlo) * (2 * Real.arccos η / (ωhi - ωlo)) / 2 = Real.arccos η := by
    field_simp
  rw [this, Real.cos_arccos (by linarith) hη1, abs_of_nonneg hη0]

/-- Instance of `family_attains_band` at `ωlo = 0`: the family with half the shares at frequency
`0` and half at `ωmax` attains `2·arccos η/ωmax`, and at `η = 0` exactly `π/ωmax`. -/
theorem family_attains (P : Packet μ) {ωmax η : ℝ} (hQ : 0 < P.Q) (hωmax : 0 < ωmax)
    (htwo : ∀ᵐ j ∂μ, P.b j ≠ 0 → P.ω j = 0 ∨ P.ω j = ωmax) (hhalf : P.E / P.Q = ωmax / 2)
    (hη0 : 0 ≤ η) (hη1 : η ≤ 1) :
    ‖P.pairing 0 (2 * Real.arccos η / ωmax)‖ = η := by
  have h := family_attains_band P (ωlo := 0) (ωhi := ωmax) hQ (by simpa using hωmax) htwo
    (by simpa using hhalf) hη0 hη1
  simpa using h

/-- **Only the band's family attains T1.** For every packet whose occupied frequencies lie in
`[ωlo, ωhi]`, `W = ωhi - ωlo > 0`, every `η < 1`: if a pure-time passing successor sits exactly at
`|t| = 2·arccos η/W`, then almost every occupied mode has frequency `ωlo` or `ωhi`, and
`E/Q = (ωlo + ωhi)/2` (half the shares at each end). GENERAL. Fixed after CHECK-DERIVE-TICK,
correction 2 (optional part): the band is assumed almost everywhere. -/
theorem attains_only_band (P : Packet μ) {t η ωlo ωhi : ℝ} (hQ : 0 < P.Q)
    (hband : ∀ᵐ j ∂μ, P.b j ≠ 0 → ωlo ≤ P.ω j ∧ P.ω j ≤ ωhi) (hW : 0 < ωhi - ωlo) (hη1 : η < 1)
    (ht : |t| = 2 * Real.arccos η / (ωhi - ωlo)) (hA4 : ‖P.pairing 0 t‖ ≤ η) :
    (∀ᵐ j ∂μ, P.b j ≠ 0 → P.ω j = ωlo ∨ P.ω j = ωhi) ∧ P.E / P.Q = (ωlo + ωhi) / 2 := by
  have hη0 : 0 ≤ η := (norm_nonneg _).trans hA4
  have harc_pos : 0 < Real.arccos η := Real.arccos_pos.mpr hη1
  have harc_le : Real.arccos η ≤ Real.pi / 2 := Real.arccos_le_pi_div_two.mpr hη0
  have hpi := Real.pi_pos
  set W := ωhi - ωlo with hWdef
  set mid := (ωlo + ωhi) / 2 with hmid
  -- the half-width δ = W |t| / 2 = arccos η
  have hδ : W * |t| / 2 = Real.arccos η := by rw [ht]; field_simp
  have ht0 : 0 < |t| := by rw [ht]; positivity
  set m : ℝ := -(mid * t) with hm
  have hwin : ∀ᵐ j ∂μ, P.b j ≠ 0 → |P.phase 0 t j - m| ≤ Real.arccos η := by
    filter_upwards [hband] with j hj hb
    rw [hm, pure_phase_offset]
    have h1 := hj hb
    have : |P.ω j - mid| ≤ W / 2 := by
      rw [abs_le, hmid, hWdef]; constructor <;> linarith [h1.1, h1.2]
    calc |P.ω j - mid| * |t| ≤ W / 2 * |t| := mul_le_mul_of_nonneg_right this (abs_nonneg t)
      _ = Real.arccos η := by rw [← hδ]; ring
  -- the real part is squeezed: cos δ = η ≤ ∫ p cos(θ - m) = Re(..) ≤ ‖A‖ ≤ η
  have hcosδ : Real.cos (Real.arccos η) = η := Real.cos_arccos (by linarith) hη1.le
  have hint := integrable_share_cos P 0 t m hQ
  have hre := rotated_re P 0 t m hQ
  have hle : (phasor (-m) * P.pairing 0 t).re ≤ η :=
    (Complex.re_le_norm _).trans (by rw [norm_mul, phasor_norm, one_mul]; exact hA4)
  have hge : η ≤ (phasor (-m) * P.pairing 0 t).re := by
    rw [hre, ← hcosδ]
    exact window_integral_ge P 0 t m (Real.arccos η) hQ (by linarith) hwin
  have hfun_nonneg :
      0 ≤ᵐ[μ] fun j => P.share j * Real.cos (P.phase 0 t j - m) - P.share j * η := by
    filter_upwards [hwin] with j hwj
    by_cases hb : P.b j = 0
    · simp [share_eq_zero_of_b P hb]
    · have hc : η ≤ Real.cos (P.phase 0 t j - m) := by
        rw [← hcosδ, ← Real.cos_abs (P.phase 0 t j - m)]
        exact Real.cos_le_cos_of_nonneg_of_le_pi (abs_nonneg _) (by linarith) (hwj hb)
      simp only [Pi.zero_apply, sub_nonneg]
      exact mul_le_mul_of_nonneg_left hc (P.share_nonneg hQ j)
  have hint' : Integrable (fun j => P.share j * Real.cos (P.phase 0 t j - m) - P.share j * η) μ :=
    hint.sub (P.share_integrable.mul_const _)
  have hzero : ∫ j, (P.share j * Real.cos (P.phase 0 t j - m) - P.share j * η) ∂μ = 0 := by
    rw [integral_sub hint (P.share_integrable.mul_const _), integral_mul_const,
      P.shares_one hQ, one_mul, ← hre]
    linarith
  have hae := (integral_eq_zero_iff_of_nonneg_ae hfun_nonneg hint').mp hzero
  -- almost every occupied mode sits at an end of the band
  have hends : ∀ᵐ j ∂μ, P.b j ≠ 0 → P.ω j = ωlo ∨ P.ω j = ωhi := by
    filter_upwards [hae, hwin] with j hj hwj hb
    have hsh := share_pos_of_b P hQ hb
    simp only [Pi.zero_apply] at hj
    have hc : Real.cos (P.phase 0 t j - m) = η := by
      have : P.share j * (Real.cos (P.phase 0 t j - m) - η) = 0 := by rw [mul_sub]; exact hj
      rcases mul_eq_zero.mp this with h | h
      · exact absurd h hsh.ne'
      · linarith
    have habs : |P.phase 0 t j - m| = Real.arccos η := by
      have hcab : Real.cos |P.phase 0 t j - m| = Real.cos (Real.arccos η) := by
        rw [Real.cos_abs, hc, hcosδ]
      exact Real.injOn_cos ⟨abs_nonneg _, (hwj hb).trans (by linarith)⟩
        ⟨harc_pos.le, by linarith⟩ hcab
    rw [hm, pure_phase_offset, ← hδ] at habs
    have hmid' : |P.ω j - mid| = W / 2 := by
      have : |P.ω j - mid| * |t| = W / 2 * |t| := by rw [habs]; ring
      exact mul_right_cancel₀ ht0.ne' this
    rcases abs_eq (by linarith : (0 : ℝ) ≤ W / 2) |>.mp hmid' with h | h
    · right; rw [hmid, hWdef] at h; linarith
    · left; rw [hmid, hWdef] at h; linarith
  refine ⟨hends, ?_⟩
  -- the imaginary part vanishes; on the ends it is sin(Wt/2)·(1 - 2 (E/Q - ωlo)/W)
  have him0 : (phasor (-m) * P.pairing 0 t).im = 0 := by
    have hreq : (phasor (-m) * P.pairing 0 t).re = ‖phasor (-m) * P.pairing 0 t‖ := by
      apply le_antisymm (Complex.re_le_norm _)
      rw [norm_mul, phasor_norm, one_mul]
      linarith
    exact Complex.abs_re_eq_norm.mp
      (by rw [abs_of_nonneg (by rw [hreq]; exact norm_nonneg _), hreq])
  rw [rotated_im P 0 t m hQ] at him0
  have hsin : ∀ᵐ j ∂μ, P.share j * Real.sin (P.phase 0 t j - m) =
      (1 + 2 / W * ωlo) * Real.sin (W / 2 * t) * P.share j -
        (2 / W * Real.sin (W / 2 * t)) * (P.share j * P.ω j) := by
    filter_upwards [hends] with j hj
    by_cases hb : P.b j = 0
    · simp [share_eq_zero_of_b P hb]
    · have hWne : W ≠ 0 := hW.ne'
      rcases hj hb with h0 | h1
      · simp only [phase, inner_zero_right, zero_sub, h0, hm, hmid]
        have : -(ωlo * t) - -((ωlo + ωhi) / 2 * t) = W / 2 * t := by rw [hWdef]; ring
        rw [this]
        field_simp
        ring
      · simp only [phase, inner_zero_right, zero_sub, h1, hm, hmid]
        have : -(ωhi * t) - -((ωlo + ωhi) / 2 * t) = -(W / 2 * t) := by rw [hWdef]; ring
        rw [this, Real.sin_neg]
        have hhi : ωhi = ωlo + W := by rw [hWdef]; ring
        rw [hhi]
        field_simp
        ring
  rw [integral_congr_ae hsin, integral_sub (P.share_integrable.const_mul _)
    ((P.weighted_frequency.1).const_mul _), integral_const_mul, integral_const_mul,
    P.shares_one hQ, P.weighted_frequency.2] at him0
  have hs : Real.sin (W / 2 * t) ≠ 0 := by
    have habs : |W / 2 * t| = Real.arccos η := by
      rw [abs_mul, abs_of_pos (by positivity : (0 : ℝ) < W / 2), ← hδ]; ring
    intro hz
    have h1 : Real.sin |W / 2 * t| = 0 := by
      rcases abs_choice (W / 2 * t) with h | h <;> rw [h]
      · exact hz
      · rw [Real.sin_neg, hz, neg_zero]
    rw [habs] at h1
    have := Real.sin_pos_of_pos_of_lt_pi harc_pos (by linarith)
    linarith
  have hkey : (1 + 2 / W * ωlo) - 2 / W * (P.E / P.Q) = 0 := by
    have h2 : Real.sin (W / 2 * t) * ((1 + 2 / W * ωlo) - 2 / W * (P.E / P.Q)) = 0 := by
      rw [← him0]; ring
    rcases mul_eq_zero.mp h2 with h | h
    · exact absurd h hs
    · exact h
  have hWne : W ≠ 0 := hW.ne'
  field_simp at hkey
  rw [hWdef] at hkey
  rw [div_eq_div_iff hQ.ne' two_ne_zero]
  linear_combination (-1 : ℝ) * hkey

/-- Instance of `attains_only_band` at `ωlo = 0` (the structure's `0 ≤ ω_j`): a pure-time passing
successor exactly at `2·arccos η/ωmax` forces half the shares at frequency `0` and half at
`ωmax`. So no packet whose occupied modes all have positive frequency attains `π/ωmax`. -/
theorem attains_only_family (P : Packet μ) {t η ωmax : ℝ} (hQ : 0 < P.Q)
    (htop : ∀ᵐ j ∂μ, P.b j ≠ 0 → P.ω j ≤ ωmax) (hωmax : 0 < ωmax) (hη1 : η < 1)
    (ht : |t| = 2 * Real.arccos η / ωmax) (hA4 : ‖P.pairing 0 t‖ ≤ η) :
    (∀ᵐ j ∂μ, P.b j ≠ 0 → P.ω j = 0 ∨ P.ω j = ωmax) ∧ P.E / P.Q = ωmax / 2 := by
  have hband : ∀ᵐ j ∂μ, P.b j ≠ 0 → (0 : ℝ) ≤ P.ω j ∧ P.ω j ≤ ωmax := by
    filter_upwards [htop] with j hj hb
    exact ⟨P.nonneg_ω j, hj hb⟩
  have h := attains_only_band P (ωlo := 0) (ωhi := ωmax) hQ hband (by simpa using hωmax) hη1
    (by simpa using ht) hA4
  simpa using h

/-- **Strict for every packet whose occupied modes all have positive frequency** (every internal
space's declared domain on file has `ω_{a,min} > 0`, GRN-1; G1's canonical coefficients
`b_j = √(I ω_j) a_j` vanish where `ω_j = 0`, MS (7)): every pure-time passing successor has
`2·arccos η/ωmax < |t|`; at `η = 0`, `π/ωmax < |t|`. GENERAL. -/
theorem pure_time_top_strict (P : Packet μ) {t η ωmax : ℝ} (hQ : 0 < P.Q)
    (htop : ∀ᵐ j ∂μ, P.b j ≠ 0 → P.ω j ≤ ωmax) (hpos : ∀ᵐ j ∂μ, P.b j ≠ 0 → 0 < P.ω j)
    (hωmax : 0 < ωmax) (hη1 : η < 1) (hA4 : ‖P.pairing 0 t‖ ≤ η) :
    2 * Real.arccos η / ωmax < |t| := by
  rcases (pure_time_top P hQ htop hωmax hA4).lt_or_eq with h | h
  · exact h
  · exfalso
    obtain ⟨hends, hhalf⟩ := attains_only_family P hQ htop hωmax hη1 h.symm hA4
    have htopae : ∀ᵐ j ∂μ, P.share j * P.ω j = P.share j * ωmax := by
      filter_upwards [hends, hpos] with j hj hp
      by_cases hb : P.b j = 0
      · simp [share_eq_zero_of_b P hb]
      · rcases hj hb with h0 | h1
        · exact absurd h0 (hp hb).ne'
        · rw [h1]
    have hEQ : P.E / P.Q = ωmax := by
      rw [← P.weighted_frequency.2, integral_congr_ae htopae, integral_mul_const,
        P.shares_one hQ, one_mul]
    rw [hEQ] at hhalf
    linarith

/-- **The pure-time pairing is continuous in the delay** (dominated convergence: each term is
continuous in `t` and bounded by its share). GENERAL: every packet, every mode measure. Added after
CHECK-DERIVE-TICK, correction 6 (its second option: the continuity of `t ↦ A(0, t)` into the
freeze, by hand in the derivation's section 2 before). -/
theorem continuous_pure_pairing (P : Packet μ) (hQ : 0 < P.Q) :
    Continuous (fun t : ℝ => P.pairing 0 t) := by
  unfold pairing
  apply continuous_of_dominated (bound := P.share)
  · intro t
    exact (P.integrable_phases 0 t hQ).aestronglyMeasurable
  · intro t
    filter_upwards with j
    rw [norm_smul, phasor_norm, mul_one, Real.norm_eq_abs, abs_of_nonneg (P.share_nonneg hQ j)]
  · exact P.share_integrable
  · filter_upwards with j
    have h1 : Continuous fun t : ℝ => P.phase 0 t j := by
      simp only [phase]
      exact continuous_const.sub (continuous_const.mul continuous_id)
    have h2 : Continuous fun t : ℝ => phasor (P.phase 0 t j) := by
      simp only [phasor]
      exact Complex.continuous_exp.comp (continuous_const.mul (Complex.continuous_ofReal.comp h1))
    exact h2.const_smul (P.share j)

/-- **The least pure-time step is attained.** For every packet and every `η`: if some delay passes
(`‖A(0, t₀)‖ ≤ η`), a passing delay `s` of least `|s|` exists. The set of passing delays is closed
(`continuous_pure_pairing`), so its part in `[-|t₀|, |t₀|]` is compact. GENERAL. Added after
CHECK-DERIVE-TICK, correction 6. -/
theorem least_step_attained (P : Packet μ) (hQ : 0 < P.Q) {η t₀ : ℝ}
    (h₀ : ‖P.pairing 0 t₀‖ ≤ η) :
    ∃ s, ‖P.pairing 0 s‖ ≤ η ∧ ∀ t, ‖P.pairing 0 t‖ ≤ η → |s| ≤ |t| := by
  set S : Set ℝ := {t | ‖P.pairing 0 t‖ ≤ η} with hS
  have hclosed : IsClosed S :=
    isClosed_le (continuous_pure_pairing P hQ).norm continuous_const
  have hK : IsCompact (S ∩ Metric.closedBall 0 |t₀|) :=
    (isCompact_closedBall 0 |t₀|).inter_left hclosed
  have hball : ∀ t : ℝ, t ∈ Metric.closedBall (0 : ℝ) |t₀| ↔ |t| ≤ |t₀| := by
    intro t
    rw [Metric.mem_closedBall, Real.dist_eq, sub_zero]
  have hne : (S ∩ Metric.closedBall 0 |t₀|).Nonempty := ⟨t₀, h₀, (hball t₀).mpr le_rfl⟩
  obtain ⟨s, ⟨hsS, hsB⟩, hmin⟩ := hK.exists_isMinOn hne continuous_abs.continuousOn
  refine ⟨s, hsS, fun t ht => ?_⟩
  by_cases htB : |t| ≤ |t₀|
  · exact isMinOn_iff.mp hmin t ⟨ht, (hball t).mpr htB⟩
  · have h1 : |s| ≤ |t₀| := (hball s).mp hsB
    linarith [not_le.mp htB]

/-- **R3 at the least step.** For every packet whose occupied frequencies are (almost everywhere)
positive and at most `ωmax > 0`, and every `η < 1`: if a pure-time passing successor exists, the
least one exists and `2·arccos η/ωmax` is strictly below it; at `η = 0`, `π/ωmax` is strictly below
it. GENERAL. Added after CHECK-DERIVE-TICK, correction 6 (the step from "every passing delay" to
"the least passing delay"). -/
theorem least_step_strict (P : Packet μ) {t₀ η ωmax : ℝ} (hQ : 0 < P.Q)
    (htop : ∀ᵐ j ∂μ, P.b j ≠ 0 → P.ω j ≤ ωmax) (hpos : ∀ᵐ j ∂μ, P.b j ≠ 0 → 0 < P.ω j)
    (hωmax : 0 < ωmax) (hη1 : η < 1) (h₀ : ‖P.pairing 0 t₀‖ ≤ η) :
    ∃ s, ‖P.pairing 0 s‖ ≤ η ∧ (∀ t, ‖P.pairing 0 t‖ ≤ η → |s| ≤ |t|) ∧
      2 * Real.arccos η / ωmax < |s| := by
  obtain ⟨s, hs, hmin⟩ := least_step_attained P hQ h₀
  exact ⟨s, hs, hmin, pure_time_top_strict P hQ htop hpos hωmax hη1 hs⟩

/-- **A packet whose occupied modes have zero wavenumber on the observer's rulers:** its pairing
does not depend on the displacement, `A(x, t) = A(0, t)`. GENERAL. -/
theorem pairing_of_k_zero (P : Packet μ) (hk : ∀ᵐ j ∂μ, P.b j ≠ 0 → P.k j = 0) (x : Space)
    (t : ℝ) : P.pairing x t = P.pairing 0 t := by
  unfold pairing
  apply integral_congr_ae
  filter_upwards [hk] with j hj
  by_cases hb : P.b j = 0
  · simp [share_eq_zero_of_b P hb]
  · simp [phase, hj hb]

/-- **Theorem T2 (the time part of every step).** For every packet whose occupied modes have zero
wavenumber on the observer's rulers and whose occupied frequencies lie in `[ωlo, ωhi]`, every
passing step `(x, t)`, whatever its displacement, has `2·arccos η/W ≤ |t|`. GENERAL. Fixed after
CHECK-DERIVE-TICK, correction 2 (optional part): wavenumbers and band almost everywhere. -/
theorem time_part_band (P : Packet μ) {x : Space} {t η ωlo ωhi : ℝ} (hQ : 0 < P.Q)
    (hk : ∀ᵐ j ∂μ, P.b j ≠ 0 → P.k j = 0)
    (hband : ∀ᵐ j ∂μ, P.b j ≠ 0 → ωlo ≤ P.ω j ∧ P.ω j ≤ ωhi) (hW : 0 < ωhi - ωlo)
    (hA4 : ‖P.pairing x t‖ ≤ η) :
    2 * Real.arccos η / (ωhi - ωlo) ≤ |t| := by
  rw [pairing_of_k_zero P hk] at hA4
  exact pure_time_band P hQ hband hW hA4

/-- **Theorem T4 (a step with a displacement), simple form.** For every packet read inside the
causal boundary (CB-INSIDE, `ReadInside c`, UNTRACED for a physical packet) whose occupied
frequencies are at most `ωmax > 0`, every passing step `(x, t)` has
`2·arccos η ≤ ωmax·(2‖x‖/c + |t|)`. Sharp on both axes: in pure time by the family, in pure
space by equal shares at `±k` with `c‖k‖ = ωmax` (by hand). GENERAL. -/
theorem step_top (P : Packet μ) {x : Space} {t η ωmax c : ℝ} (hQ : 0 < P.Q) (hc : 0 < c)
    (hIn : P.ReadInside c) (htop : ∀ j, P.b j ≠ 0 → P.ω j ≤ ωmax) (hωmax : 0 < ωmax)
    (hA4 : ‖P.pairing x t‖ ≤ η) :
    2 * Real.arccos η ≤ ωmax * (2 * ‖x‖ / c + |t|) := by
  have hη0 : 0 ≤ η := (norm_nonneg _).trans hA4
  have hk := (P.readInside_iff hc).mp hIn
  set δ := ωmax * (‖x‖ / c + |t| / 2) with hδdef
  have hwin : ∀ j, P.b j ≠ 0 → |P.phase x t j - (-(ωmax / 2 * t))| ≤ δ := by
    intro j hb
    have h1 := htop j hb
    have h0 := P.nonneg_ω j
    have hm : |P.ω j - ωmax / 2| ≤ ωmax / 2 := by rw [abs_le]; constructor <;> linarith
    have hin : |⟪P.k j, x⟫| ≤ P.ω j / c * ‖x‖ :=
      (abs_real_inner_le_norm _ _).trans (mul_le_mul_of_nonneg_right (hk j) (norm_nonneg x))
    have hin2 : P.ω j / c * ‖x‖ ≤ ωmax / c * ‖x‖ :=
      mul_le_mul_of_nonneg_right (div_le_div_of_nonneg_right h1 hc.le) (norm_nonneg x)
    simp only [phase]
    calc |⟪P.k j, x⟫ - P.ω j * t - -(ωmax / 2 * t)|
        = |⟪P.k j, x⟫ - (P.ω j - ωmax / 2) * t| := by ring_nf
      _ ≤ |⟪P.k j, x⟫| + |(P.ω j - ωmax / 2) * t| := abs_sub _ _
      _ ≤ ωmax / c * ‖x‖ + ωmax / 2 * |t| := by
        rw [abs_mul]
        exact add_le_add (hin.trans hin2) (mul_le_mul_of_nonneg_right hm (abs_nonneg t))
      _ = δ := by rw [hδdef]; field_simp
  have hδ0 : 0 ≤ δ := by rw [hδdef]; positivity
  by_cases hsmall : δ ≤ Real.pi
  · have hcos : Real.cos δ ≤ η := (window P x t _ _ hQ hsmall (ae_of_all μ hwin)).trans hA4
    have harc := Real.arccos_le_arccos hcos
    rw [Real.arccos_cos hδ0 hsmall] at harc
    have : 2 * δ = ωmax * (2 * ‖x‖ / c + |t|) := by rw [hδdef]; ring
    linarith
  · push Not at hsmall
    have harc : Real.arccos η ≤ Real.pi / 2 := Real.arccos_le_pi_div_two.mpr hη0
    have : 2 * δ = ωmax * (2 * ‖x‖ / c + |t|) := by rw [hδdef]; ring
    linarith [Real.pi_pos]

/-- **A member of the band's family, for every action `Q > 0` and every `0 ≤ ωlo < ωhi`:** two
modes (counting measure on `Fin 2`), coefficients `√(Q/2)` each, wavenumber zero, frequencies
`ωlo` and `ωhi`. A mathematical packet: it says nothing about whether such a packet occurs. At
`ωlo = 0` it is a member of the top-frequency family (a zero-frequency share is admitted by the
structure's `0 ≤ ω_j`; whether a physical packet carries one is not on file). -/
noncomputable def pairPacket (Q ωlo ωhi : ℝ) (hlo : 0 ≤ ωlo) (hhi : 0 ≤ ωhi) :
    Packet (Measure.count : Measure (Fin 2)) where
  b := fun _ => (Real.sqrt (Q / 2) : ℂ)
  k := fun _ => 0
  ω := ![ωlo, ωhi]
  measurable_b := measurable_const
  measurable_projection := fun _ => Measurable.of_discrete
  measurable_ω := Measurable.of_discrete
  nonneg_ω := fun j => by fin_cases j <;> simp [hlo, hhi]
  action_finite := Integrable.of_finite
  energy_finite := Integrable.of_finite

theorem pairPacket_in_family {Q ωlo ωhi : ℝ} (hQ : 0 < Q) (hlo : 0 ≤ ωlo) (hhi : 0 ≤ ωhi) :
    (pairPacket Q ωlo ωhi hlo hhi).Q = Q ∧ (pairPacket Q ωlo ωhi hlo hhi).E = (ωlo + ωhi) * Q / 2 ∧
    (∀ j, (pairPacket Q ωlo ωhi hlo hhi).b j ≠ 0 →
      (pairPacket Q ωlo ωhi hlo hhi).ω j = ωlo ∨ (pairPacket Q ωlo ωhi hlo hhi).ω j = ωhi) ∧
    (pairPacket Q ωlo ωhi hlo hhi).E / (pairPacket Q ωlo ωhi hlo hhi).Q = (ωlo + ωhi) / 2 := by
  have hb : ∀ j, ‖(pairPacket Q ωlo ωhi hlo hhi).b j‖ ^ 2 = Q / 2 := by
    intro j
    simp only [pairPacket, Complex.norm_real, Real.norm_eq_abs, sq_abs]
    exact Real.sq_sqrt (by linarith)
  have hQ' : (pairPacket Q ωlo ωhi hlo hhi).Q = Q := by
    rw [Packet.Q, integral_count, Fin.sum_univ_two, hb, hb]; ring
  have hE' : (pairPacket Q ωlo ωhi hlo hhi).E = (ωlo + ωhi) * Q / 2 := by
    rw [Packet.E, integral_count, Fin.sum_univ_two, hb, hb]
    simp only [pairPacket, Matrix.cons_val_zero, Matrix.cons_val_one]
    ring
  refine ⟨hQ', hE', ?_, ?_⟩
  · intro j _
    fin_cases j <;> simp [pairPacket]
  · rw [hQ', hE']; field_simp

end MinimumScale.MS.TickScratch

#print axioms MinimumScale.MS.TickScratch.window
#print axioms MinimumScale.MS.TickScratch.pure_time_band
#print axioms MinimumScale.MS.TickScratch.pure_time_top
#print axioms MinimumScale.MS.TickScratch.pure_time_top_zero
#print axioms MinimumScale.MS.TickScratch.family_pairing_band
#print axioms MinimumScale.MS.TickScratch.family_attains_band
#print axioms MinimumScale.MS.TickScratch.attains_only_band
#print axioms MinimumScale.MS.TickScratch.family_attains
#print axioms MinimumScale.MS.TickScratch.attains_only_family
#print axioms MinimumScale.MS.TickScratch.pure_time_top_strict
#print axioms MinimumScale.MS.TickScratch.continuous_pure_pairing
#print axioms MinimumScale.MS.TickScratch.least_step_attained
#print axioms MinimumScale.MS.TickScratch.least_step_strict
#print axioms MinimumScale.MS.TickScratch.time_part_band
#print axioms MinimumScale.MS.TickScratch.step_top
#print axioms MinimumScale.MS.TickScratch.pairPacket_in_family
