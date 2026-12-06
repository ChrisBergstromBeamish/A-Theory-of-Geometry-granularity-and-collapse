import MinimumScale.LeastStep
import MinimumScale.InsideSource

/-!
# DERIVE-GC scratch (`collapse-minimum-step` a2): the general counterexamples GC-1 to GC-4

Scratch for `docs\collapse-minimum-step\derive\DERIVE-GC.md` (theory_repo). Compiled with
`lake -d LEAN\patterns env lean DeriveGC.lean`, run in this folder. Not a library
file, not built, nothing public. The mathematics is load bearing; every docstring is narrative
only (msg_993).

Class of every statement: every `Packet μ` of `MinimumScale.MS` (any mode type, any mode measure:
the sum measure `Measure.count` for a finite or countable family, any other measure for a
continuous one; a sequence of packets is on one mode measure for the whole sequence, as
`least_step_bound` takes it), every sequence of packets, every sequence of steps, every threshold
`η`, and every observer's class: each statement holds for every value of the observer's own
comparison speed `c`, unit `s`, cap `cap` and threshold bound `ηmax`.

Section A holds local copies, word for word except that six of them (`scaleTime`, `scaleTime_Q`,
`scaleTime_E`, `scaleTime_pairing`, `scaleSpace`, `no_space_floor_without_inside`) leave out the
binder `{μ : Measure ι}`, which the file's `variable` line supplies (the statements are the same),
of statements proved in two other scratch files; each names its source. They are copies so that
this file compiles on its own; they are not new proofs, and they are cited, not carded, in the
derivation. (FIX-DERIVE-GC, correction 7 of CHECK-DERIVE-GC.)

Section I (FIX-DERIVE-GC, 6 December 2026) carries in, byte for byte as the checker wrote them, the
checker's own Lean of CHECK-DERIVE-GC (`CHECK-DERIVE-GC_work\CheckGC_extra.lean`, namespace
`MinimumScale.MS.GCScratch.Check`): 28 theorems that show no hypothesis set is empty, that A8 at
every `k` cannot be dropped from GC-2's equivalence, the two-point modulus with any wave vectors,
and the link of c7's realization to the packet's pairing (`finite_link`); and its `#same_type`
command, which compares each instance's type with the SPECIFIC statement on file. They carry no
result; `#print axioms` follows for each.
-/

namespace MinimumScale.MS.GCScratch

open MeasureTheory
open scoped RealInnerProductSpace
open Packet

variable {ι : Type*} [MeasurableSpace ι] {μ : Measure ι}

/-! ## A. Local copies (DERIVE-TICK's scratch `DeriveTick.lean` as fixed; CHECK-DERIVE-GRAIN-PREMISE's
`CheckGrain.lean`). Each is a copy; the holder is the file named. -/

/-- Copy of `TickScratch.share_eq_zero_of_b` (`DeriveTick.lean` 39). -/
theorem share_eq_zero_of_b (P : Packet μ) {j : ι} (hb : P.b j = 0) : P.share j = 0 := by
  simp [Packet.share, hb]

/-- Copy of `TickScratch.rotate_term` (`DeriveTick.lean` 49). -/
theorem rotate_term (s θ m : ℝ) :
    phasor (-m) * (s • phasor θ) = (s : ℂ) * phasor (θ - m) := by
  simp only [phasor, Complex.real_smul]
  rw [mul_left_comm, ← Complex.exp_add]
  congr 2
  push_cast
  ring

/-- Copy of `TickScratch.phasor_re` (`DeriveTick.lean` 57). -/
theorem phasor_re (θ : ℝ) : (phasor θ).re = Real.cos θ := by
  rw [phasor, mul_comm]
  exact Complex.exp_ofReal_mul_I_re θ

/-- Copy of `TickScratch.measurable_phase` (`DeriveTick.lean` 65). -/
theorem measurable_phase (P : Packet μ) (x : Space) (t : ℝ) : Measurable (P.phase x t) :=
  (P.measurable_projection x).sub (P.measurable_ω.mul_const _)

/-- Copy of `TickScratch.rotated_pairing` (`DeriveTick.lean` 69). -/
theorem rotated_pairing (P : Packet μ) (x : Space) (t m : ℝ) :
    phasor (-m) * P.pairing x t =
      ∫ j, phasor (-m) * (P.share j • phasor (P.phase x t j)) ∂μ := by
  rw [pairing, integral_const_mul]

/-- Copy of `TickScratch.rotated_re` (`DeriveTick.lean` 75). -/
theorem rotated_re (P : Packet μ) (x : Space) (t m : ℝ) (hQ : 0 < P.Q) :
    (phasor (-m) * P.pairing x t).re = ∫ j, P.share j * Real.cos (P.phase x t j - m) ∂μ := by
  rw [rotated_pairing]
  have h := integral_re ((P.integrable_phases x t hQ).const_mul (phasor (-m)))
  rw [← RCLike.re_to_complex, ← h]
  apply integral_congr_ae
  filter_upwards with j
  rw [rotate_term, RCLike.re_to_complex, Complex.re_ofReal_mul, phasor_re]

/-- Copy of `TickScratch.integrable_share_cos` (`DeriveTick.lean` 94). -/
theorem integrable_share_cos (P : Packet μ) (x : Space) (t m : ℝ) (hQ : 0 < P.Q) :
    Integrable (fun j => P.share j * Real.cos (P.phase x t j - m)) μ := by
  apply P.share_integrable.mono'
    (P.share_integrable.aestronglyMeasurable.mul
      (Real.continuous_cos.measurable.comp ((measurable_phase P x t).sub_const m)).aestronglyMeasurable)
  filter_upwards with j
  change ‖P.share j * Real.cos (P.phase x t j - m)‖ ≤ P.share j
  rw [Real.norm_eq_abs, abs_mul, abs_of_nonneg (P.share_nonneg hQ j)]
  exact mul_le_of_le_one_right (P.share_nonneg hQ j) (Real.abs_cos_le_one _)

/-- Copy of `TickScratch.window_integral_ge` (`DeriveTick.lean` 119). -/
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

/-- Copy of `TickScratch.window` (`DeriveTick.lean` 133), Lemma W. -/
theorem window (P : Packet μ) (x : Space) (t m δ : ℝ) (hQ : 0 < P.Q) (hδ : δ ≤ Real.pi)
    (hwin : ∀ᵐ j ∂μ, P.b j ≠ 0 → |P.phase x t j - m| ≤ δ) :
    Real.cos δ ≤ ‖P.pairing x t‖ := by
  calc Real.cos δ ≤ _ := window_integral_ge P x t m δ hQ hδ hwin
    _ = (phasor (-m) * P.pairing x t).re := (rotated_re P x t m hQ).symm
    _ ≤ ‖phasor (-m) * P.pairing x t‖ := Complex.re_le_norm _
    _ = ‖P.pairing x t‖ := by rw [norm_mul, phasor_norm, one_mul]

/-- Copy of `TickScratch.pure_phase_offset` (`DeriveTick.lean` 142). -/
theorem pure_phase_offset (P : Packet μ) (t mid : ℝ) (j : ι) :
    |P.phase 0 t j - (-(mid * t))| = |P.ω j - mid| * |t| := by
  simp only [phase, inner_zero_right, zero_sub]
  rw [show -(P.ω j * t) - -(mid * t) = -((P.ω j - mid) * t) by ring, abs_neg, abs_mul]

/-- Copy of `TickScratch.pure_time_band` (`DeriveTick.lean` 153), DERIVE-TICK's TK-1. -/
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

/-- Copy of `TickScratch.pure_time_top` (`DeriveTick.lean` 184), TK-1's top-frequency form. -/
theorem pure_time_top (P : Packet μ) {t η ωmax : ℝ} (hQ : 0 < P.Q)
    (htop : ∀ᵐ j ∂μ, P.b j ≠ 0 → P.ω j ≤ ωmax) (hωmax : 0 < ωmax)
    (hA4 : ‖P.pairing 0 t‖ ≤ η) :
    2 * Real.arccos η / ωmax ≤ |t| := by
  have hband : ∀ᵐ j ∂μ, P.b j ≠ 0 → (0 : ℝ) ≤ P.ω j ∧ P.ω j ≤ ωmax := by
    filter_upwards [htop] with j hj hb
    exact ⟨P.nonneg_ω j, hj hb⟩
  have h := pure_time_band P (ωlo := 0) (ωhi := ωmax) hQ hband (by simpa using hωmax) hA4
  simpa using h

/-- Copy of `TickScratch.half_sum_phasor` (`DeriveTick.lean` 205). -/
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

/-- Copy of `TickScratch.norm_half_sum_phasor` (`DeriveTick.lean` 221). -/
theorem norm_half_sum_phasor (θ : ℝ) :
    ‖(1 + phasor (-θ)) / 2‖ = |Real.cos (θ / 2)| := by
  rw [half_sum_phasor, norm_mul, phasor_norm, one_mul, Complex.norm_real, Real.norm_eq_abs]

/-- Copy of `TickScratch.family_pairing_band` (`DeriveTick.lean` 231), the band's family. -/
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

/-- Copy of `TickScratch.family_norm_band` (`DeriveTick.lean` 275). -/
theorem family_norm_band (P : Packet μ) {ωlo ωhi : ℝ} (hQ : 0 < P.Q) (hW : 0 < ωhi - ωlo)
    (htwo : ∀ᵐ j ∂μ, P.b j ≠ 0 → P.ω j = ωlo ∨ P.ω j = ωhi)
    (hhalf : P.E / P.Q = (ωlo + ωhi) / 2) (t : ℝ) :
    ‖P.pairing 0 t‖ = |Real.cos ((ωhi - ωlo) * t / 2)| := by
  rw [family_pairing_band P hQ hW htwo hhalf, norm_mul, phasor_norm, one_mul,
    norm_half_sum_phasor]

/-- Copy of `TickScratch.family_attains_band` (`DeriveTick.lean` 287), DERIVE-TICK's TK-2. -/
theorem family_attains_band (P : Packet μ) {ωlo ωhi η : ℝ} (hQ : 0 < P.Q) (hW : 0 < ωhi - ωlo)
    (htwo : ∀ᵐ j ∂μ, P.b j ≠ 0 → P.ω j = ωlo ∨ P.ω j = ωhi)
    (hhalf : P.E / P.Q = (ωlo + ωhi) / 2) (hη0 : 0 ≤ η) (hη1 : η ≤ 1) :
    ‖P.pairing 0 (2 * Real.arccos η / (ωhi - ωlo))‖ = η := by
  rw [family_norm_band P hQ hW htwo hhalf]
  have : (ωhi - ωlo) * (2 * Real.arccos η / (ωhi - ωlo)) / 2 = Real.arccos η := by
    field_simp
  rw [this, Real.cos_arccos (by linarith) hη1, abs_of_nonneg hη0]

/-- Copy of `TickScratch.pairing_of_k_zero` (`DeriveTick.lean` 537). -/
theorem pairing_of_k_zero (P : Packet μ) (hk : ∀ᵐ j ∂μ, P.b j ≠ 0 → P.k j = 0) (x : Space)
    (t : ℝ) : P.pairing x t = P.pairing 0 t := by
  unfold pairing
  apply integral_congr_ae
  filter_upwards [hk] with j hj
  by_cases hb : P.b j = 0
  · simp [share_eq_zero_of_b P hb]
  · simp [phase, hj hb]

/-- Copy of `TickScratch.time_part_band` (`DeriveTick.lean` 550), DERIVE-TICK's TK-4. -/
theorem time_part_band (P : Packet μ) {x : Space} {t η ωlo ωhi : ℝ} (hQ : 0 < P.Q)
    (hk : ∀ᵐ j ∂μ, P.b j ≠ 0 → P.k j = 0)
    (hband : ∀ᵐ j ∂μ, P.b j ≠ 0 → ωlo ≤ P.ω j ∧ P.ω j ≤ ωhi) (hW : 0 < ωhi - ωlo)
    (hA4 : ‖P.pairing x t‖ ≤ η) :
    2 * Real.arccos η / (ωhi - ωlo) ≤ |t| := by
  rw [pairing_of_k_zero P hk] at hA4
  exact pure_time_band P hQ hband hW hA4

/-- Copy of `TickScratch.pairPacket` (`DeriveTick.lean` 604), the member of the band's family. -/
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

/-- `TickScratch.pairPacket_in_family` (`DeriveTick.lean` 616), its first two conjuncts and its
two-ends conjunct, with `0 ≤ Q` in place of `0 < Q` (the proof uses only `0 ≤ Q / 2`). -/
theorem pairPacket_facts {Q ωlo ωhi : ℝ} (hQ : 0 ≤ Q) (hlo : 0 ≤ ωlo) (hhi : 0 ≤ ωhi) :
    (pairPacket Q ωlo ωhi hlo hhi).Q = Q ∧ (pairPacket Q ωlo ωhi hlo hhi).E = (ωlo + ωhi) * Q / 2 ∧
    (∀ j, (pairPacket Q ωlo ωhi hlo hhi).b j ≠ 0 →
      (pairPacket Q ωlo ωhi hlo hhi).ω j = ωlo ∨ (pairPacket Q ωlo ωhi hlo hhi).ω j = ωhi) := by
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
  refine ⟨hQ', hE', ?_⟩
  intro j _
  fin_cases j <;> simp [pairPacket]

/-- Copy of `CheckGrain.scaleTime` (`CheckGrain.lean` 140): frequencies times `l`, coefficients
times `d`. -/
noncomputable def scaleTime (P : Packet μ) (l d : ℝ) (hl : 0 ≤ l) :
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

/-- Copy of `CheckGrain.scaleTime_Q` (`CheckGrain.lean` 159). -/
theorem scaleTime_Q (P : Packet μ) (l d : ℝ) (hl : 0 ≤ l) :
    (scaleTime P l d hl).Q = d ^ 2 * P.Q := by
  show ∫ j, ‖d • P.b j‖ ^ 2 ∂μ = d ^ 2 * ∫ j, ‖P.b j‖ ^ 2 ∂μ
  rw [← integral_const_mul]
  congr 1
  funext j
  rw [norm_smul, Real.norm_eq_abs, mul_pow, sq_abs]

/-- Copy of `CheckGrain.scaleTime_E` (`CheckGrain.lean` 167). -/
theorem scaleTime_E (P : Packet μ) (l d : ℝ) (hl : 0 ≤ l) :
    (scaleTime P l d hl).E = l * d ^ 2 * P.E := by
  show ∫ j, (l * P.ω j) * ‖d • P.b j‖ ^ 2 ∂μ = l * d ^ 2 * ∫ j, P.ω j * ‖P.b j‖ ^ 2 ∂μ
  rw [← integral_const_mul]
  congr 1
  funext j
  rw [norm_smul, Real.norm_eq_abs, mul_pow, sq_abs]
  ring

/-- Copy of `CheckGrain.scaleTime_pairing` (`CheckGrain.lean` 176). -/
theorem scaleTime_pairing (P : Packet μ) (l d : ℝ) (hl : 0 ≤ l) (hd : d ≠ 0)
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

/-- Copy of `CheckGrain.scaleSpace` (`CheckGrain.lean` 210): wave vectors times `l`. -/
noncomputable def scaleSpace (P : Packet μ) (l : ℝ) : Packet μ where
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

/-- Copy of `CheckGrain.no_space_floor_without_inside` (`CheckGrain.lean` 229), L3. -/
theorem no_space_floor_without_inside (P : Packet μ) {η : ℝ} {x₀ : Space}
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

/-! ## B. GC-2 and GC-3: NEAREST against the route's hypotheses (card c4) -/

/-- The configurations that start at `c0` and step by `σ k` at each `k`. -/
def cfgOf (c0 : Space × ℝ) (σ : ℕ → Space × ℝ) (k : ℕ) : Space × ℝ :=
  c0 + ∑ i ∈ Finset.range k, σ i

theorem cfgOf_zero (c0 : Space × ℝ) (σ : ℕ → Space × ℝ) : cfgOf c0 σ 0 = c0 := by
  simp [cfgOf]

theorem cfgOf_step (c0 : Space × ℝ) (σ : ℕ → Space × ℝ) (k : ℕ) :
    cfgOf c0 σ (k + 1) - cfgOf c0 σ k = σ k := by
  simp only [cfgOf, Finset.sum_range_succ]
  abel

/-- **GC-2, the route's hypotheses do not give NEAREST.** For every sequence of packets meeting
A1, A6, A7 and CB-INSIDE as `least_step_bound` takes them, every sequence of passing steps `σ`,
and every `k₀` at which `σ k₀` is longer than some passing step `s₁` of the packet before it: the
configurations that start anywhere and step by `σ` meet every hypothesis of `least_step_bound`
(so its strict floor), and fail NEAREST. GENERAL: every packet, every mode measure (one for the
whole sequence, as `least_step_bound` takes it; packets on different mode measures are carried to
one by the disjoint union of their mode types, by hand: FIX-DERIVE-GC, correction 8), every
sequence, every observer's constants. -/
theorem route_hypotheses_not_nearest (Pk : ℕ → Packet μ) (σ : ℕ → Space × ℝ) (c0 : Space × ℝ)
    {s c cap η ηmax : ℝ} {k₀ : ℕ} {s₁ : Space × ℝ}
    (hσ : ∀ k, σ k ∈ LeastStep.Pass (Pk k) η)
    (hs₁ : s₁ ∈ LeastStep.Pass (Pk k₀) η) (hlt : LeastStep.d c s₁ < LeastStep.d c (σ k₀))
    (hIn : ∀ k, (Pk k).ReadInside c)
    (hA1 : ∀ k, ∃ n : ℕ+, (Pk k).Q = (n : ℝ) * s) (hA6 : ∀ k, 0 < (Pk k).E ∧ (Pk k).E ≤ cap)
    (hA7 : η ≤ ηmax ∧ ηmax < 1) (hs : 0 < s) (hc : 0 < c) :
    cfgOf c0 σ 0 = c0 ∧
      (∀ k, cfgOf c0 σ (k + 1) - cfgOf c0 σ k ∈ LeastStep.Pass (Pk k) η) ∧
      (∀ k, (1 - ηmax) * s * c / cap < LeastStep.d c (cfgOf c0 σ (k + 1) - cfgOf c0 σ k)) ∧
      ¬ LeastStep.Nearest c η (cfgOf c0 σ) Pk := by
  have hSucc : ∀ k, cfgOf c0 σ (k + 1) - cfgOf c0 σ k ∈ LeastStep.Pass (Pk k) η := by
    intro k
    rw [cfgOf_step]
    exact hσ k
  refine ⟨cfgOf_zero c0 σ, hSucc,
    LeastStep.least_step_bound (cfgOf c0 σ) Pk hSucc hIn hA1 hA6 hA7 hs hc, ?_⟩
  intro hN
  have h := hN k₀ s₁ hs₁
  rw [cfgOf_step] at h
  linarith

/-- **GC-3, NEAREST is consistent with the route's hypotheses.** For every sequence of packets
meeting A1, A6, A7, CB-INSIDE and A8 at every `k`, and every start: the configurations whose every
step is a least passing step of the packet before it meet every hypothesis of `least_step_bound`,
its strict floor, NEAREST, and `least_step`'s equality. GENERAL. -/
theorem nearest_consistent (Pk : ℕ → Packet μ) (c0 : Space × ℝ) {s c cap η ηmax : ℝ}
    (hA8 : ∀ k, (LeastStep.Pass (Pk k) η).Nonempty)
    (hIn : ∀ k, (Pk k).ReadInside c)
    (hA1 : ∀ k, ∃ n : ℕ+, (Pk k).Q = (n : ℝ) * s) (hA6 : ∀ k, 0 < (Pk k).E ∧ (Pk k).E ≤ cap)
    (hA7 : η ≤ ηmax ∧ ηmax < 1) (hs : 0 < s) (hc : 0 < c) :
    ∃ cfg : ℕ → Space × ℝ, cfg 0 = c0 ∧
      (∀ k, cfg (k + 1) - cfg k ∈ LeastStep.Pass (Pk k) η) ∧
      (∀ k, (1 - ηmax) * s * c / cap < LeastStep.d c (cfg (k + 1) - cfg k)) ∧
      LeastStep.Nearest c η cfg Pk ∧
      (∀ k, LeastStep.d c (cfg (k + 1) - cfg k) =
        sInf (LeastStep.d c '' LeastStep.Pass (Pk k) η)) := by
  choose σ hσ hmin using fun k => LeastStep.least_step_exists (Pk k) hc (hA8 k)
  have hSucc : ∀ k, cfgOf c0 σ (k + 1) - cfgOf c0 σ k ∈ LeastStep.Pass (Pk k) η := by
    intro k
    rw [cfgOf_step]
    exact hσ k
  have hN : LeastStep.Nearest c η (cfgOf c0 σ) Pk := by
    intro k s' hs'
    rw [cfgOf_step]
    exact hmin k s' hs'
  exact ⟨cfgOf c0 σ, cfgOf_zero c0 σ, hSucc,
    LeastStep.least_step_bound (cfgOf c0 σ) Pk hSucc hIn hA1 hA6 hA7 hs hc, hN,
    LeastStep.least_step (cfgOf c0 σ) Pk hSucc hN⟩

/-- **GC-2's class, exactly.** For every sequence of packets with A8 at every `k`: some
configurations step by passing steps and fail NEAREST exactly when some packet of the sequence has
two passing steps of different combined length. No hypothesis on the packets' action, energy or
wave vectors enters: A1, A6, A7 and CB-INSIDE constrain the packets, never the choice among their
passing steps. GENERAL. -/
theorem not_nearest_iff (Pk : ℕ → Packet μ) {c η : ℝ}
    (hA8 : ∀ k, (LeastStep.Pass (Pk k) η).Nonempty) :
    (∃ cfg : ℕ → Space × ℝ, (∀ k, cfg (k + 1) - cfg k ∈ LeastStep.Pass (Pk k) η) ∧
        ¬ LeastStep.Nearest c η cfg Pk) ↔
      ∃ k, ∃ s₁ ∈ LeastStep.Pass (Pk k) η, ∃ s₂ ∈ LeastStep.Pass (Pk k) η,
        LeastStep.d c s₁ < LeastStep.d c s₂ := by
  constructor
  · rintro ⟨cfg, hSucc, hN⟩
    simp only [LeastStep.Nearest, not_forall, not_le] at hN
    obtain ⟨k, s₁, hs₁, hlt⟩ := hN
    exact ⟨k, s₁, hs₁, cfg (k + 1) - cfg k, hSucc k, hlt⟩
  · rintro ⟨k₀, s₁, hs₁, s₂, hs₂, hlt⟩
    choose σ hσ using hA8
    let τ : ℕ → Space × ℝ := fun k => if k = k₀ then s₂ else σ k
    have hτ : ∀ k, τ k ∈ LeastStep.Pass (Pk k) η := by
      intro k
      by_cases h : k = k₀
      · show (if k = k₀ then s₂ else σ k) ∈ _
        subst h
        simpa using hs₂
      · show (if k = k₀ then s₂ else σ k) ∈ _
        simpa [h] using hσ k
    refine ⟨cfgOf 0 τ, fun k => by rw [cfgOf_step]; exact hτ k, ?_⟩
    intro hN
    have h := hN k₀ s₁ hs₁
    rw [cfgOf_step] at h
    have hτ0 : τ k₀ = s₂ := by simp [τ]
    rw [hτ0] at h
    linarith

/-- **When the route's hypotheses do force NEAREST, exactly.** For every sequence of packets with
A8 at every `k`: every configurations that step by passing steps meet NEAREST exactly when, at every
`k`, every passing step of the packet before has one and the same combined length. GENERAL. -/
theorem nearest_forced_iff (Pk : ℕ → Packet μ) {c η : ℝ}
    (hA8 : ∀ k, (LeastStep.Pass (Pk k) η).Nonempty) :
    (∀ cfg : ℕ → Space × ℝ, (∀ k, cfg (k + 1) - cfg k ∈ LeastStep.Pass (Pk k) η) →
        LeastStep.Nearest c η cfg Pk) ↔
      ∀ k, ∀ s₁ ∈ LeastStep.Pass (Pk k) η, ∀ s₂ ∈ LeastStep.Pass (Pk k) η,
        LeastStep.d c s₁ = LeastStep.d c s₂ := by
  constructor
  · intro hall k s₁ hs₁ s₂ hs₂
    by_contra hne
    rcases lt_or_gt_of_ne hne with hlt | hlt
    · obtain ⟨cfg, hS, hN⟩ := (not_nearest_iff Pk (c := c) hA8).mpr ⟨k, s₁, hs₁, s₂, hs₂, hlt⟩
      exact hN (hall cfg hS)
    · obtain ⟨cfg, hS, hN⟩ := (not_nearest_iff Pk (c := c) hA8).mpr ⟨k, s₂, hs₂, s₁, hs₁, hlt⟩
      exact hN (hall cfg hS)
  · intro hconst cfg hS k s hs
    exact (hconst k _ (hS k) s hs).le

/-! ### Whole classes inside GC-2's class: a packet with two passing steps of different length -/

/-- The pairing is continuous in the step (the step inside `least_step_exists`'s proof, stated). -/
theorem continuous_pairing (P : Packet μ) :
    Continuous fun s : Space × ℝ => P.pairing s.1 s.2 := by
  have hθ : ∀ j, Continuous fun s : Space × ℝ => P.phase s.1 s.2 j := by
    intro j
    unfold Packet.phase
    exact (continuous_const.inner continuous_fst).sub (continuous_const.mul continuous_snd)
  change Continuous fun s : Space × ℝ =>
    ∫ j, P.share j • Packet.phasor (P.phase s.1 s.2 j) ∂μ
  refine continuous_of_dominated (bound := fun j => ‖P.share j‖) (fun s => ?_)
    (fun s => ?_) P.share_integrable.norm ?_
  · have hθm : Measurable (P.phase s.1 s.2) :=
      (P.measurable_projection s.1).sub (P.measurable_ω.mul_const _)
    have he : Measurable (fun j => Packet.phasor (P.phase s.1 s.2 j)) :=
      Complex.continuous_exp.measurable.comp
        (measurable_const.mul (Complex.continuous_ofReal.measurable.comp hθm))
    exact P.share_integrable.aestronglyMeasurable.smul he.aestronglyMeasurable
  · filter_upwards with j
    rw [norm_smul, Packet.phasor_norm, mul_one]
  · filter_upwards with j
    exact (Complex.continuous_exp.comp
      (continuous_const.mul (Complex.continuous_ofReal.comp (hθ j)))).const_smul (P.share j)

/-- **Class K-a.** Every packet with a step at which its pairing is strictly below the threshold
has two passing steps of different combined length (the step, and a nearby one with a longer
time part). GENERAL: every packet, every mode measure, every `η`, every `c > 0`. -/
theorem two_lengths_of_interior (P : Packet μ) {c η : ℝ} (hc : 0 < c) {s₀ : Space × ℝ}
    (hlt : ‖P.pairing s₀.1 s₀.2‖ < η) :
    s₀ ∈ LeastStep.Pass P η ∧
      ∃ s₂ ∈ LeastStep.Pass P η, LeastStep.d c s₀ < LeastStep.d c s₂ := by
  refine ⟨hlt.le, ?_⟩
  have hopen : IsOpen {s : Space × ℝ | ‖P.pairing s.1 s.2‖ < η} :=
    isOpen_lt (continuous_norm.comp (continuous_pairing P)) continuous_const
  obtain ⟨δ, hδ, hball⟩ := Metric.isOpen_iff.mp hopen s₀ hlt
  have hε0 : 0 < δ / 2 := by positivity
  obtain ⟨t', habs, hclose⟩ : ∃ t' : ℝ, |t'| = |s₀.2| + δ / 2 ∧ |t' - s₀.2| = δ / 2 := by
    rcases le_or_gt 0 s₀.2 with h | h
    · refine ⟨s₀.2 + δ / 2, ?_, ?_⟩
      · rw [abs_of_nonneg h, abs_of_nonneg (by linarith)]
      · rw [add_sub_cancel_left, abs_of_pos hε0]
    · refine ⟨s₀.2 - δ / 2, ?_, ?_⟩
      · rw [abs_of_neg h, abs_of_neg (by linarith)]
        ring
      · rw [sub_sub_cancel_left, abs_neg, abs_of_pos hε0]
  have hdist : dist (s₀.1, t') s₀ < δ := by
    rw [Prod.dist_eq, dist_self, Real.dist_eq]
    simp only
    rw [hclose, max_eq_right hε0.le]
    linarith
  have hin := hball (Metric.mem_ball.mpr hdist)
  refine ⟨(s₀.1, t'), (show ‖P.pairing (s₀.1, t').1 (s₀.1, t').2‖ < η from hin).le, ?_⟩
  simp only [LeastStep.d]
  rw [habs]
  nlinarith

/-- **Class K-b.** Every packet whose passing steps are not bounded has, beside any passing step, a
longer one. GENERAL. -/
theorem two_lengths_of_unbounded (P : Packet μ) {c η : ℝ} (hc : 0 < c) {s₀ : Space × ℝ}
    (hunb : ¬ Bornology.IsBounded (LeastStep.Pass P η)) :
    ∃ s₂ ∈ LeastStep.Pass P η, LeastStep.d c s₀ < LeastStep.d c s₂ := by
  by_contra hno
  push Not at hno
  apply hunb
  rw [Metric.isBounded_iff_subset_closedBall 0]
  refine ⟨max (LeastStep.d c s₀) (LeastStep.d c s₀ / c), fun s hs => ?_⟩
  have h : ‖s.1‖ + c * |s.2| ≤ LeastStep.d c s₀ := hno s hs
  have hct : 0 ≤ c * |s.2| := mul_nonneg hc.le (abs_nonneg _)
  have hx := norm_nonneg s.1
  rw [mem_closedBall_zero_iff, norm_prod_le_iff]
  constructor
  · exact le_max_of_le_left (by linarith)
  · rw [Real.norm_eq_abs]
    apply le_max_of_le_right
    rw [le_div_iff₀ hc]
    have hcomm := mul_comm c |s.2|
    linarith

/-- **Class K-c.** Every packet whose occupied wave vectors are all orthogonal to one direction
`u ≠ 0` (wave vectors in a plane, along one line, or zero) carries every passing step along `u`,
and so has, beside any passing step, a longer one. GENERAL. -/
theorem two_lengths_of_flat (P : Packet μ) {c η : ℝ} {u : Space} (hu : u ≠ 0)
    (hflat : ∀ᵐ j ∂μ, P.b j ≠ 0 → ⟪P.k j, u⟫ = 0) {s₀ : Space × ℝ}
    (hs₀ : s₀ ∈ LeastStep.Pass P η) :
    (∀ r : ℝ, (s₀.1 + r • u, s₀.2) ∈ LeastStep.Pass P η) ∧
      ∃ s₂ ∈ LeastStep.Pass P η, LeastStep.d c s₀ < LeastStep.d c s₂ := by
  have hshift : ∀ (r : ℝ) (x : Space) (t : ℝ), P.pairing (x + r • u) t = P.pairing x t := by
    intro r x t
    unfold Packet.pairing
    apply integral_congr_ae
    filter_upwards [hflat] with j hj
    by_cases hb : P.b j = 0
    · simp [share_eq_zero_of_b P hb]
    · simp only [Packet.phase, inner_add_right, real_inner_smul_right, hj hb, mul_zero, add_zero]
  have hpass : ∀ r : ℝ, (s₀.1 + r • u, s₀.2) ∈ LeastStep.Pass P η := by
    intro r
    show ‖P.pairing (s₀.1 + r • u) s₀.2‖ ≤ η
    rw [hshift]
    exact hs₀
  have hu0 : 0 < ‖u‖ := norm_pos_iff.mpr hu
  refine ⟨hpass, (s₀.1 + ((2 * ‖s₀.1‖ + 1) / ‖u‖) • u, s₀.2), hpass _, ?_⟩
  have hnorm : ‖((2 * ‖s₀.1‖ + 1) / ‖u‖) • u‖ = 2 * ‖s₀.1‖ + 1 := by
    rw [norm_smul, Real.norm_eq_abs, abs_of_pos (div_pos (by positivity) hu0),
      div_mul_cancel₀ _ hu0.ne']
  have htri : ‖((2 * ‖s₀.1‖ + 1) / ‖u‖) • u‖ ≤
      ‖s₀.1 + ((2 * ‖s₀.1‖ + 1) / ‖u‖) • u‖ + ‖s₀.1‖ := by
    have := norm_sub_le (s₀.1 + ((2 * ‖s₀.1‖ + 1) / ‖u‖) • u) s₀.1
    simpa using this
  simp only [LeastStep.d]
  linarith

/-! ## C. GC-2 (b): "nothing admissible lies between" does not give NEAREST -/

/-- A3's translate of a packet by the step `a`: each coefficient times its phase factor. -/
noncomputable def translate (P : Packet μ) (a : Space × ℝ) : Packet μ where
  b := fun j => P.b j * phasor (P.phase a.1 a.2 j)
  k := P.k
  ω := P.ω
  measurable_b := P.measurable_b.mul (Complex.continuous_exp.measurable.comp
    (measurable_const.mul (Complex.continuous_ofReal.measurable.comp (measurable_phase P a.1 a.2))))
  measurable_projection := P.measurable_projection
  measurable_ω := P.measurable_ω
  nonneg_ω := P.nonneg_ω
  action_finite := by
    refine P.action_finite.congr (Filter.Eventually.of_forall fun j => ?_)
    simp only [norm_mul, phasor_norm, mul_one]
  energy_finite := by
    refine P.energy_finite.congr (Filter.Eventually.of_forall fun j => ?_)
    simp only [norm_mul, phasor_norm, mul_one]

/-- **The translated configuration has the same pairing.** A3 keeps every |b_j|, so the packet of
the configuration reached by a step passes exactly the same steps. GENERAL. -/
theorem translate_pairing (P : Packet μ) (a : Space × ℝ) (x : Space) (t : ℝ) :
    (translate P a).pairing x t = P.pairing x t := by
  have hQ : (translate P a).Q = P.Q := by
    unfold Packet.Q
    congr 1
    funext j
    simp only [translate, norm_mul, phasor_norm, mul_one]
  unfold Packet.pairing
  congr 1
  funext j
  have hs : (translate P a).share j = P.share j := by
    unfold Packet.share
    rw [hQ]
    simp only [translate, norm_mul, phasor_norm, mul_one]
  rw [hs]
  rfl

theorem pass_translate (P : Packet μ) (a : Space × ℝ) (η : ℝ) :
    LeastStep.Pass (translate P a) η = LeastStep.Pass P η := by
  ext s
  show ‖(translate P a).pairing s.1 s.2‖ ≤ η ↔ ‖P.pairing s.1 s.2‖ ≤ η
  rw [translate_pairing]

/-- **Nothing admissible between, on every packet whose pairing has modulus |cos Θ| for an additive
Θ.** For every such packet and every `0 ≤ η < 1/2`: no passing step minus a passing step passes.
GENERAL over the class (every packet with half its action at each of two points of wave vector and
frequency; DERIVE-TICK's band family with zero wavenumber is the case `Θ(x, t) = (ωhi − ωlo)t/2`).
An additive Θ with |cos Θ| = |A| is linear (by hand; FIX-DERIVE-GC, correction 11), so this
additive class is the linear class. -/
theorem between_of_cos (P : Packet μ) (Θ : Space × ℝ → ℝ) (hΘ : ∀ a b, Θ (a - b) = Θ a - Θ b)
    (hP : ∀ s : Space × ℝ, ‖P.pairing s.1 s.2‖ = |Real.cos (Θ s)|) {η : ℝ} (hη0 : 0 ≤ η)
    (hη : η < 1 / 2) :
    ∀ s₂ ∈ LeastStep.Pass P η, ∀ s ∈ LeastStep.Pass P η, s₂ - s ∉ LeastStep.Pass P η := by
  intro s₂ hs₂ s hs hd
  have h2 : |Real.cos (Θ s₂)| ≤ η := by rw [← hP]; exact hs₂
  have h1 : |Real.cos (Θ s)| ≤ η := by rw [← hP]; exact hs
  have h3 : |Real.cos (Θ (s₂ - s))| ≤ η := by rw [← hP]; exact hd
  rw [hΘ, Real.cos_sub] at h3
  have hab : |Real.cos (Θ s₂) * Real.cos (Θ s)| ≤ η * η := by
    rw [abs_mul]
    exact mul_le_mul h2 h1 (abs_nonneg _) hη0
  have ha2 : Real.cos (Θ s₂) ^ 2 ≤ η ^ 2 := by
    rw [← sq_abs]
    exact pow_le_pow_left₀ (abs_nonneg _) h2 2
  have hb2 : Real.cos (Θ s) ^ 2 ≤ η ^ 2 := by
    rw [← sq_abs]
    exact pow_le_pow_left₀ (abs_nonneg _) h1 2
  have hη2 : η ^ 2 ≤ 1 := by nlinarith
  have hsq : (1 - η ^ 2) ^ 2 ≤ (Real.sin (Θ s₂) * Real.sin (Θ s)) ^ 2 := by
    have e : (Real.sin (Θ s₂) * Real.sin (Θ s)) ^ 2 =
        (1 - Real.cos (Θ s₂) ^ 2) * (1 - Real.cos (Θ s) ^ 2) := by
      rw [mul_pow, Real.sin_sq, Real.sin_sq]
    rw [e, sq]
    exact mul_le_mul (by linarith) (by linarith) (by linarith) (by linarith)
  have hpq : 1 - η ^ 2 ≤ |Real.sin (Θ s₂) * Real.sin (Θ s)| :=
    (pow_le_pow_iff_left₀ (by linarith) (abs_nonneg _) two_ne_zero).mp (by rw [sq_abs]; exact hsq)
  have htri : |Real.sin (Θ s₂) * Real.sin (Θ s)| - |-(Real.cos (Θ s₂) * Real.cos (Θ s))| ≤
      |Real.sin (Θ s₂) * Real.sin (Θ s) - -(Real.cos (Θ s₂) * Real.cos (Θ s))| :=
    abs_sub_abs_le_abs_sub _ _
  rw [abs_neg, sub_neg_eq_add, add_comm] at htri
  nlinarith [mul_pos (by linarith : (0 : ℝ) < 1 - 2 * η) (by linarith : (0 : ℝ) < 1 + η)]

/-- **The threshold 1/2 is exact.** On every packet of the class whose `Θ` takes every real value
(for the band family with zero wavenumber, every packet with ωhi > ωlo), "no passing step minus a
passing step passes" holds exactly when `η < 1/2`. GENERAL over the class. -/
theorem between_iff_of_cos (P : Packet μ) (Θ : Space × ℝ → ℝ) (hΘ : ∀ a b, Θ (a - b) = Θ a - Θ b)
    (hΘs : Function.Surjective Θ)
    (hP : ∀ s : Space × ℝ, ‖P.pairing s.1 s.2‖ = |Real.cos (Θ s)|) {η : ℝ} (hη0 : 0 ≤ η) :
    (∀ s₂ ∈ LeastStep.Pass P η, ∀ s ∈ LeastStep.Pass P η, s₂ - s ∉ LeastStep.Pass P η) ↔
      η < 1 / 2 := by
  constructor
  · intro hNB
    by_contra hge
    push Not at hge
    obtain ⟨s, hs⟩ := hΘs (Real.pi / 3)
    obtain ⟨s₂, hs₂⟩ := hΘs (2 * Real.pi / 3)
    have hc1 : |Real.cos (Real.pi / 3)| = 1 / 2 := by
      rw [Real.cos_pi_div_three]; norm_num
    have hc2 : |Real.cos (2 * Real.pi / 3)| = 1 / 2 := by
      rw [show 2 * Real.pi / 3 = Real.pi - Real.pi / 3 by ring, Real.cos_pi_sub,
        Real.cos_pi_div_three]
      norm_num
    have m1 : s ∈ LeastStep.Pass P η := by
      show ‖P.pairing s.1 s.2‖ ≤ η
      rw [hP, hs, hc1]; exact hge
    have m2 : s₂ ∈ LeastStep.Pass P η := by
      show ‖P.pairing s₂.1 s₂.2‖ ≤ η
      rw [hP, hs₂, hc2]; exact hge
    have m3 : s₂ - s ∈ LeastStep.Pass P η := by
      show ‖P.pairing (s₂ - s).1 (s₂ - s).2‖ ≤ η
      rw [hP, hΘ, hs, hs₂, show 2 * Real.pi / 3 - Real.pi / 3 = Real.pi / 3 by ring, hc1]
      exact hge
    exact hNB s₂ m2 s m1 m3
  · intro hη
    exact between_of_cos P Θ hΘ hP hη0 hη

/-- **GC-2 (b).** On every sequence of packets whose pairings have modulus |cos L_k| for additive
`L_k`, at every `0 ≤ η < 1/2`: every configurations that step by passing steps have nothing
admissible strictly between successive configurations (no step `s` from configuration k passes
for `P_k` with the rest passing for the translated packet), and those with a non-least step fail
NEAREST. So "nothing admissible lies between" does not give NEAREST. GENERAL over the class. -/
theorem between_not_nearest (Pk : ℕ → Packet μ) (Θ : ℕ → Space × ℝ → ℝ)
    (hΘ : ∀ k a b, Θ k (a - b) = Θ k a - Θ k b)
    (hP : ∀ k (s : Space × ℝ), ‖(Pk k).pairing s.1 s.2‖ = |Real.cos (Θ k s)|)
    {c η : ℝ} (hη0 : 0 ≤ η) (hη : η < 1 / 2) (σ : ℕ → Space × ℝ) (c0 : Space × ℝ)
    (hσ : ∀ k, σ k ∈ LeastStep.Pass (Pk k) η) {k₀ : ℕ} {s₁ : Space × ℝ}
    (hs₁ : s₁ ∈ LeastStep.Pass (Pk k₀) η) (hlt : LeastStep.d c s₁ < LeastStep.d c (σ k₀)) :
    (∀ k, cfgOf c0 σ (k + 1) - cfgOf c0 σ k ∈ LeastStep.Pass (Pk k) η) ∧
      (∀ k, ∀ s ∈ LeastStep.Pass (Pk k) η,
        (cfgOf c0 σ (k + 1) - cfgOf c0 σ k) - s ∉ LeastStep.Pass (translate (Pk k) s) η) ∧
      ¬ LeastStep.Nearest c η (cfgOf c0 σ) Pk := by
  refine ⟨fun k => by rw [cfgOf_step]; exact hσ k, fun k s hs => ?_, ?_⟩
  · rw [pass_translate, cfgOf_step]
    exact between_of_cos (Pk k) (Θ k) (hΘ k) (hP k) hη0 hη (σ k) (hσ k) s hs
  · intro hN
    have h := hN k₀ s₁ hs₁
    rw [cfgOf_step] at h
    linarith

/-! ## D. GC-1 (the space part of the floor needs CB-INSIDE) and GC-4 (i) (no cap, no floor):
compositions of the copied scaling statements with `ms25_strict` -/

/-- At the zero step the pairing is one, for every packet with a positive action. -/
theorem pairing_zero (P : Packet μ) (hQ : 0 < P.Q) : P.pairing 0 0 = 1 := by
  simp only [Packet.pairing, Packet.phase, inner_zero_right, mul_zero, sub_zero, Packet.phasor,
    Complex.ofReal_zero, Complex.exp_zero]
  rw [integral_smul_const, P.shares_one hQ, one_smul]

/-- L3's pairing identity at every time, not only `t = 0` (the general scaling statement g2 at
`λ_t = 1`, `d = 1`; the same proof as L3's). -/
theorem scaleSpace_pairing (P : Packet μ) {l : ℝ} (hl : l ≠ 0) (x : Space) (t : ℝ) :
    (scaleSpace P l).pairing (l⁻¹ • x) t = P.pairing x t := by
  unfold Packet.pairing
  refine integral_congr_ae (Filter.Eventually.of_forall fun j => ?_)
  show P.share j • Packet.phasor (⟪l • P.k j, l⁻¹ • x⟫ - P.ω j * t) =
    P.share j • Packet.phasor (⟪P.k j, x⟫ - P.ω j * t)
  rw [real_inner_smul_left, real_inner_smul_right, ← mul_assoc, mul_inv_cancel₀ hl, one_mul]

/-- **GC-1 (a), the space part of the floor needs CB-INSIDE, per packet.** For every packet with
positive action and energy and every passing step at one moment `(x₀, 0)` at `η < 1`: `x₀ ≠ 0`;
for every `l > 0` the packet with wave vectors `l·k` has the same action, energy and shares and
passes `(x₀/l, 0)`, of combined length `‖x₀‖/l`; for every `l` with `‖x₀‖/l ≤ (1 − η)Qc/E` it fails
CB-INSIDE; and for every `ℓ > 0` some such packet passes a step shorter than `ℓ` and fails
CB-INSIDE. A call chain: L3 (`no_space_floor_without_inside`, the copy above) with `ms25_strict`'s
contrapositive. GENERAL. -/
theorem space_floor_needs_inside (P : Packet μ) {c η : ℝ} (hc : 0 < c) (hQ : 0 < P.Q)
    (hE : 0 < P.E) (hη : η < 1) {x₀ : Space} (hx : (x₀, (0 : ℝ)) ∈ LeastStep.Pass P η) :
    x₀ ≠ 0 ∧
      (∀ l : ℝ, 0 < l → (scaleSpace P l).Q = P.Q ∧ (scaleSpace P l).E = P.E ∧
        (∀ j, (scaleSpace P l).share j = P.share j) ∧
        (l⁻¹ • x₀, (0 : ℝ)) ∈ LeastStep.Pass (scaleSpace P l) η ∧
        LeastStep.d c (l⁻¹ • x₀, (0 : ℝ)) = ‖x₀‖ / l) ∧
      (∀ l : ℝ, 0 < l → ‖x₀‖ / l ≤ (1 - η) * P.Q * c / P.E → ¬ (scaleSpace P l).ReadInside c) ∧
      (∀ ℓ : ℝ, 0 < ℓ → ∃ l : ℝ, 0 < l ∧ LeastStep.d c (l⁻¹ • x₀, (0 : ℝ)) < ℓ ∧
        (l⁻¹ • x₀, (0 : ℝ)) ∈ LeastStep.Pass (scaleSpace P l) η ∧
        ¬ (scaleSpace P l).ReadInside c) := by
  have hx' : ‖P.pairing x₀ 0‖ ≤ η := hx
  have hx0 : x₀ ≠ 0 := by
    intro h0
    rw [h0, pairing_zero P hQ, norm_one] at hx'
    linarith
  have hd : ∀ l : ℝ, 0 < l → LeastStep.d c (l⁻¹ • x₀, (0 : ℝ)) = ‖x₀‖ / l := by
    intro l hl
    simp only [LeastStep.d, abs_zero, mul_zero, add_zero]
    exact (no_space_floor_without_inside P hx' hl).2.2.2
  have hpass : ∀ l : ℝ, 0 < l → (l⁻¹ • x₀, (0 : ℝ)) ∈ LeastStep.Pass (scaleSpace P l) η :=
    fun l hl => (no_space_floor_without_inside P hx' hl).2.2.1
  have hnot : ∀ l : ℝ, 0 < l → ‖x₀‖ / l ≤ (1 - η) * P.Q * c / P.E →
      ¬ (scaleSpace P l).ReadInside c := by
    intro l hl hle hIn
    have h := LeastStep.ms25_strict (scaleSpace P l) (l⁻¹ • x₀) 0 hc hQ hE hη (hpass l hl) hIn
    have hd' := hd l hl
    simp only [LeastStep.d] at hd'
    change (1 - η) * P.Q * c / P.E < ‖l⁻¹ • x₀‖ + c * |(0 : ℝ)| at h
    rw [hd'] at h
    linarith
  refine ⟨hx0, fun l hl => ⟨rfl, rfl, fun j => rfl, hpass l hl, hd l hl⟩, hnot, ?_⟩
  intro ℓ hℓ
  have hF : 0 < (1 - η) * P.Q * c / P.E := by
    have : 0 < 1 - η := by linarith
    positivity
  have hm : 0 < min ℓ ((1 - η) * P.Q * c / P.E) := lt_min hℓ hF
  have hxn : 0 < ‖x₀‖ := norm_pos_iff.mpr hx0
  set m := min ℓ ((1 - η) * P.Q * c / P.E) with hmdef
  have hl : 0 < 2 * ‖x₀‖ / m := by positivity
  have hq : ‖x₀‖ / (2 * ‖x₀‖ / m) = m / 2 := by field_simp
  refine ⟨2 * ‖x₀‖ / m, hl, ?_, hpass _ hl, hnot _ hl ?_⟩
  · rw [hd _ hl, hq]
    have := min_le_left ℓ ((1 - η) * P.Q * c / P.E)
    linarith
  · rw [hq]
    have := min_le_right ℓ ((1 - η) * P.Q * c / P.E)
    linarith

/-- **GC-1 (a), the class form.** For every observer's class (`s`, `c`, `cap`, `η ≤ ηmax < 1`) and
every packet of it (A1, A6) with a passing step at one moment: for every `ℓ > 0` the class holds a
packet that meets A1 and A6, passes a step at one moment shorter than `ℓ`, and fails CB-INSIDE.
With `ℓ` the floor `(1 − ηmax)sc/cap`, every hypothesis of `ms26` and `least_step_bound` but
CB-INSIDE holds and the step lies below the floor. GENERAL. -/
theorem space_floor_needs_inside_class (P : Packet μ) {s c cap η ηmax : ℝ} (hs : 0 < s)
    (hc : 0 < c) (hA1 : ∃ n : ℕ+, P.Q = (n : ℝ) * s) (hA6 : 0 < P.E ∧ P.E ≤ cap)
    (hA7 : η ≤ ηmax ∧ ηmax < 1) {x₀ : Space} (hx : (x₀, (0 : ℝ)) ∈ LeastStep.Pass P η) :
    ∀ ℓ : ℝ, 0 < ℓ → ∃ (P' : Packet μ) (x : Space), (∃ n : ℕ+, P'.Q = (n : ℝ) * s) ∧
      (0 < P'.E ∧ P'.E ≤ cap) ∧ (x, (0 : ℝ)) ∈ LeastStep.Pass P' η ∧
      LeastStep.d c (x, (0 : ℝ)) < ℓ ∧ ¬ P'.ReadInside c := by
  intro ℓ hℓ
  have hQ : 0 < P.Q := hs.trans_le (P.action_floor hs hA1)
  obtain ⟨-, -, -, h4⟩ := space_floor_needs_inside P hc hQ hA6.1 (hA7.1.trans_lt hA7.2) hx
  obtain ⟨l, -, hdl, hpl, hnl⟩ := h4 ℓ hℓ
  exact ⟨scaleSpace P l, l⁻¹ • x₀, hA1, hA6, hpl, hdl, hnl⟩

/-- **GC-1 (b), the space part of every passing step.** For every packet, every passing step
`(x₀, t₀)` and every `l > 0`: the packet with wave vectors `l·k` has the same action and energy and
passes `(x₀/l, t₀)`: the time part is kept and the space part is `‖x₀‖/l`. GENERAL. -/
theorem space_part_needs_inside (P : Packet μ) {η : ℝ} {x₀ : Space} {t₀ : ℝ}
    (hx : (x₀, t₀) ∈ LeastStep.Pass P η) {l : ℝ} (hl : 0 < l) :
    (scaleSpace P l).Q = P.Q ∧ (scaleSpace P l).E = P.E ∧
      (l⁻¹ • x₀, t₀) ∈ LeastStep.Pass (scaleSpace P l) η ∧ ‖l⁻¹ • x₀‖ = ‖x₀‖ / l := by
  refine ⟨rfl, rfl, ?_, ?_⟩
  · show ‖(scaleSpace P l).pairing (l⁻¹ • x₀) t₀‖ ≤ η
    rw [scaleSpace_pairing P hl.ne']
    exact hx
  · rw [norm_smul, Real.norm_eq_abs, abs_inv, abs_of_pos hl, inv_mul_eq_div]

/-- Wave vectors and frequencies both times `l`, coefficients unchanged: the copied `scaleTime`
(at `d = 1`) after the copied `scaleSpace`; g2 at `d = 1`, `λ_x = λ_t = l`. -/
noncomputable def scaleBoth (P : Packet μ) (l : ℝ) (hl : 0 ≤ l) : Packet μ :=
  scaleTime (scaleSpace P l) l 1 hl

/-- **GC-4 (i), per packet.** For every packet, every passing step `s₀` and every `l > 0`: the
packet with wave vectors and frequencies `l` times P's and the same coefficients has the same action
and shares, energy `l·E`, meets CB-INSIDE exactly when P does, and passes `s₀/l`, of combined length
`d(s₀)/l`. GENERAL. -/
theorem no_floor_without_cap (P : Packet μ) {c η : ℝ} {s₀ : Space × ℝ}
    (hs₀ : s₀ ∈ LeastStep.Pass P η) {l : ℝ} (hl : 0 < l) :
    (scaleBoth P l hl.le).Q = P.Q ∧ (scaleBoth P l hl.le).E = l * P.E ∧
      (∀ j, (scaleBoth P l hl.le).share j = P.share j) ∧
      ((scaleBoth P l hl.le).ReadInside c ↔ P.ReadInside c) ∧
      l⁻¹ • s₀ ∈ LeastStep.Pass (scaleBoth P l hl.le) η ∧
      LeastStep.d c (l⁻¹ • s₀) = LeastStep.d c s₀ / l := by
  have hQ : (scaleBoth P l hl.le).Q = P.Q := by
    rw [scaleBoth, scaleTime_Q, one_pow, one_mul]
    rfl
  refine ⟨hQ, ?_, ?_, ?_, ?_, ?_⟩
  · rw [scaleBoth, scaleTime_E, one_pow, mul_one]
    rfl
  · intro j
    show ‖(1 : ℝ) • P.b j‖ ^ 2 / (scaleBoth P l hl.le).Q = ‖P.b j‖ ^ 2 / P.Q
    rw [hQ, one_smul]
  · refine forall_congr' fun j => ?_
    show 0 ≤ (l * P.ω j) ^ 2 - c ^ 2 * ‖l • P.k j‖ ^ 2 ↔ 0 ≤ P.ω j ^ 2 - c ^ 2 * ‖P.k j‖ ^ 2
    rw [norm_smul, Real.norm_eq_abs, abs_of_pos hl]
    have e : (l * P.ω j) ^ 2 - c ^ 2 * (l * ‖P.k j‖) ^ 2 =
        l ^ 2 * (P.ω j ^ 2 - c ^ 2 * ‖P.k j‖ ^ 2) := by ring
    rw [e]
    exact mul_nonneg_iff_of_pos_left (by positivity)
  · show ‖(scaleBoth P l hl.le).pairing (l⁻¹ • s₀).1 (l⁻¹ • s₀).2‖ ≤ η
    rw [scaleBoth, scaleTime_pairing _ l 1 hl.le one_ne_zero, Prod.smul_fst, Prod.smul_snd,
      smul_eq_mul, ← mul_assoc, mul_inv_cancel₀ hl.ne', one_mul, scaleSpace_pairing P hl.ne']
    exact hs₀
  · simp only [LeastStep.d, Prod.smul_fst, Prod.smul_snd, smul_eq_mul, norm_smul,
      Real.norm_eq_abs, abs_mul, abs_inv, abs_of_pos hl]
    field_simp

/-- **GC-4 (i), the class form: with A1, A3, A4 and CB-INSIDE and no cap, no floor.** For every
packet meeting A1 and CB-INSIDE with a passing step, and every `ℓ > 0`, a packet meeting A1 and
CB-INSIDE passes a step shorter than `ℓ`. GENERAL. -/
theorem no_floor_without_cap_class (P : Packet μ) {s c η : ℝ} (hc : 0 < c)
    (hA1 : ∃ n : ℕ+, P.Q = (n : ℝ) * s) (hIn : P.ReadInside c) {s₀ : Space × ℝ}
    (hs₀ : s₀ ∈ LeastStep.Pass P η) :
    ∀ ℓ : ℝ, 0 < ℓ → ∃ (P' : Packet μ) (s' : Space × ℝ), (∃ n : ℕ+, P'.Q = (n : ℝ) * s) ∧
      P'.ReadInside c ∧ s' ∈ LeastStep.Pass P' η ∧ LeastStep.d c s' < ℓ := by
  intro ℓ hℓ
  have hd0 : 0 ≤ LeastStep.d c s₀ := by
    simp only [LeastStep.d]
    positivity
  have hl : 0 < (LeastStep.d c s₀ + 1) / ℓ := by positivity
  obtain ⟨hQ, -, -, hRI, hpass, hd⟩ := no_floor_without_cap P (c := c) hs₀ hl
  refine ⟨scaleBoth P _ hl.le, _, ?_, hRI.mpr hIn, hpass, ?_⟩
  · rw [hQ]; exact hA1
  · rw [hd, div_div_eq_mul_div, div_lt_iff₀ (by positivity)]
    nlinarith

/-! ## E. GC-4 (ii): a Form on a bounded domain (card c6) -/

/-- A packet is of the Form `S` when (almost) every occupied mode's wave vector and frequency is a
mode of `S`. -/
def OfForm (S : Set (Space × ℝ)) (P : Packet μ) : Prop :=
  ∀ᵐ j ∂μ, P.b j ≠ 0 → (P.k j, P.ω j) ∈ S

/-- Two modes of a Form, `(ka, ωa)` and `(kb, ωb)`, half the action at each. -/
noncomputable def duoPacket (Q : ℝ) (ka kb : Space) (ωa ωb : ℝ) (ha : 0 ≤ ωa) (hb : 0 ≤ ωb) :
    Packet (Measure.count : Measure (Fin 2)) where
  b := fun _ => (Real.sqrt (Q / 2) : ℂ)
  k := ![ka, kb]
  ω := ![ωa, ωb]
  measurable_b := measurable_const
  measurable_projection := fun _ => Measurable.of_discrete
  measurable_ω := Measurable.of_discrete
  nonneg_ω := fun j => by fin_cases j <;> simp [ha, hb]
  action_finite := Integrable.of_finite
  energy_finite := Integrable.of_finite

theorem duoPacket_facts {Q : ℝ} (hQ : 0 ≤ Q) (ka kb : Space) {ωa ωb : ℝ} (ha : 0 ≤ ωa)
    (hb : 0 ≤ ωb) :
    (duoPacket Q ka kb ωa ωb ha hb).Q = Q ∧
      (duoPacket Q ka kb ωa ωb ha hb).E = (ωa + ωb) * Q / 2 ∧
      (∀ j, (duoPacket Q ka kb ωa ωb ha hb).b j ≠ 0 →
        (duoPacket Q ka kb ωa ωb ha hb).ω j = ωa ∨ (duoPacket Q ka kb ωa ωb ha hb).ω j = ωb) ∧
      (∀ j, ((duoPacket Q ka kb ωa ωb ha hb).k j, (duoPacket Q ka kb ωa ωb ha hb).ω j) = (ka, ωa) ∨
        ((duoPacket Q ka kb ωa ωb ha hb).k j, (duoPacket Q ka kb ωa ωb ha hb).ω j) = (kb, ωb)) := by
  have hb2 : ∀ j, ‖(duoPacket Q ka kb ωa ωb ha hb).b j‖ ^ 2 = Q / 2 := by
    intro j
    simp only [duoPacket, Complex.norm_real, Real.norm_eq_abs, sq_abs]
    exact Real.sq_sqrt (by linarith)
  have hQ' : (duoPacket Q ka kb ωa ωb ha hb).Q = Q := by
    rw [Packet.Q, integral_count, Fin.sum_univ_two, hb2, hb2]; ring
  have hE' : (duoPacket Q ka kb ωa ωb ha hb).E = (ωa + ωb) * Q / 2 := by
    rw [Packet.E, integral_count, Fin.sum_univ_two, hb2, hb2]
    simp only [duoPacket, Matrix.cons_val_zero, Matrix.cons_val_one]
    ring
  refine ⟨hQ', hE', ?_, ?_⟩
  · intro j _
    fin_cases j <;> simp [duoPacket]
  · intro j
    fin_cases j <;> simp [duoPacket]

/-- **GC-4 (ii), a Form with no top frequency.** For every Form `S` (any set of modes, each a wave
vector and a frequency `≥ 0`) whose frequencies are unbounded above, every action `Q > 0`, every
`c > 0`, every `0 ≤ η < 1` and every `ℓ > 0`: a packet of the Form (two of its modes, half the
action at each) with action `Q` and positive energy passes a step in time alone of combined length
below `ℓ`. CB-INSIDE is not used. GENERAL. -/
theorem bounded_form_no_floor (S : Set (Space × ℝ)) (hS0 : ∀ p ∈ S, 0 ≤ p.2)
    (hunb : ∀ M : ℝ, ∃ p ∈ S, M < p.2) {Q c η ℓ : ℝ} (hQ : 0 < Q) (hc : 0 < c)
    (hη0 : 0 ≤ η) (hη1 : η < 1) (hℓ : 0 < ℓ) :
    ∃ (P : Packet (Measure.count : Measure (Fin 2))) (t : ℝ),
      (∀ j, (P.k j, P.ω j) ∈ S) ∧ P.Q = Q ∧ 0 < P.E ∧
      ((0 : Space), t) ∈ LeastStep.Pass P η ∧ LeastStep.d c ((0 : Space), t) < ℓ := by
  obtain ⟨pa, hpa, -⟩ := hunb 0
  obtain ⟨pb, hpb, hlt⟩ := hunb (pa.2 + 2 * c * Real.arccos η / ℓ)
  have harc : 0 ≤ Real.arccos η := Real.arccos_nonneg η
  have hfrac : 0 ≤ 2 * c * Real.arccos η / ℓ := by positivity
  have hW : 0 < pb.2 - pa.2 := by linarith
  have ha0 := hS0 pa hpa
  obtain ⟨hPQ, hPE, htwo, hmodes⟩ := duoPacket_facts hQ.le pa.1 pb.1 ha0 (hS0 pb hpb)
  have hhalf : (duoPacket Q pa.1 pb.1 pa.2 pb.2 ha0 (hS0 pb hpb)).E /
      (duoPacket Q pa.1 pb.1 pa.2 pb.2 ha0 (hS0 pb hpb)).Q = (pa.2 + pb.2) / 2 := by
    rw [hPE, hPQ]
    field_simp
  refine ⟨duoPacket Q pa.1 pb.1 pa.2 pb.2 ha0 (hS0 pb hpb),
    2 * Real.arccos η / (pb.2 - pa.2), ?_, hPQ, ?_, ?_, ?_⟩
  · intro j
    rcases hmodes j with h | h
    · rw [h]; exact hpa
    · rw [h]; exact hpb
  · rw [hPE]
    apply div_pos (mul_pos (by linarith) hQ) two_pos
  · show ‖(duoPacket Q pa.1 pb.1 pa.2 pb.2 ha0 (hS0 pb hpb)).pairing 0
      (2 * Real.arccos η / (pb.2 - pa.2))‖ ≤ η
    rw [family_attains_band _ (by rw [hPQ]; exact hQ) hW (ae_of_all _ htwo) hhalf hη0 hη1.le]
  · simp only [LeastStep.d, norm_zero, zero_add]
    rw [abs_of_nonneg (by positivity), mul_div_assoc', div_lt_iff₀ hW]
    have h := (div_lt_iff₀ hℓ).mp (show 2 * c * Real.arccos η / ℓ < pb.2 - pa.2 by linarith)
    linarith

/-- **GC-4 (ii)'s converse: a Form with a top frequency has a floor.** For every Form whose
frequencies are at most `ωmax > 0`: every packet of the Form (any mode measure, any number of
modes, any action, any energy) has every passing step in time alone at least `2·arccos(η)/ωmax`.
A call of DERIVE-TICK's TK-1 (top form; the copy above). GENERAL. -/
theorem form_top_floor (S : Set (Space × ℝ)) {ωmax : ℝ} (hωmax : 0 < ωmax)
    (htop : ∀ p ∈ S, p.2 ≤ ωmax) (P : Packet μ) (hP : OfForm S P) (hQ : 0 < P.Q) {η t : ℝ}
    (hA4 : ((0 : Space), t) ∈ LeastStep.Pass P η) :
    2 * Real.arccos η / ωmax ≤ |t| := by
  apply pure_time_top P hQ _ hωmax hA4
  filter_upwards [hP] with j hj hb
  exact htop _ (hj hb)

/-- **GC-4 (ii), exactly.** For every Form, every action `Q > 0` and every `0 ≤ η < 1`: the packets
of the Form with action `Q` (every mode type in Lean's `Type`, every mode measure; the bounds
themselves, `form_top_floor` and `form_energy_bound`, hold for every mode type) have a positive
least bound on their passing steps in time alone exactly when the Form's frequencies are bounded
above. GENERAL. (FIX-DERIVE-GC, correction 12.) -/
theorem form_floor_iff (S : Set (Space × ℝ)) (hS0 : ∀ p ∈ S, 0 ≤ p.2) {Q η : ℝ} (hQ : 0 < Q)
    (hη0 : 0 ≤ η) (hη1 : η < 1) :
    (∃ τ : ℝ, 0 < τ ∧ ∀ (ι' : Type) [MeasurableSpace ι'] (ν : Measure ι') (P : Packet ν),
        OfForm S P → P.Q = Q → ∀ t : ℝ, ((0 : Space), t) ∈ LeastStep.Pass P η → τ ≤ |t|) ↔
      ∃ M : ℝ, ∀ p ∈ S, p.2 ≤ M := by
  constructor
  · rintro ⟨τ, hτ, hall⟩
    by_contra hno
    push Not at hno
    obtain ⟨P, t, hmodes, hPQ, -, hpass, hd⟩ :=
      bounded_form_no_floor S hS0 hno hQ one_pos hη0 hη1 hτ
    have h := hall (Fin 2) Measure.count P (ae_of_all _ fun j _ => hmodes j) hPQ t hpass
    simp only [LeastStep.d, norm_zero, zero_add, one_mul] at hd
    linarith
  · rintro ⟨M, hM⟩
    have hM1 : 0 < max M 1 := lt_of_lt_of_le one_pos (le_max_right M 1)
    refine ⟨2 * Real.arccos η / max M 1, div_pos (by linarith [Real.arccos_pos.mpr hη1]) hM1, ?_⟩
    intro ι' _ ν P hP hPQ t hpass
    exact form_top_floor S hM1 (fun p hp => (hM p hp).trans (le_max_left M 1)) P hP
      (by rw [hPQ]; exact hQ) hpass

/-- **The energy of a short step.** For every packet with positive action and energy, every
`η < 1`: a passing step in time alone of combined length below `ℓ` forces `E > (1 − η)Qc/ℓ`
(`pure_time`). So the energy of GC-4 (ii)'s packets has no bound as `ℓ` falls, and with a cap the
floor returns. GENERAL. -/
theorem short_step_energy (P : Packet μ) {c η ℓ t : ℝ} (hc : 0 < c) (hQ : 0 < P.Q)
    (hE : 0 < P.E) (hA4 : ((0 : Space), t) ∈ LeastStep.Pass P η)
    (hshort : LeastStep.d c ((0 : Space), t) < ℓ) :
    (1 - η) * P.Q * c / ℓ < P.E := by
  have hpt := P.pure_time t hQ hE hA4
  simp only [LeastStep.d, norm_zero, zero_add] at hshort
  have hℓ : 0 < ℓ := lt_of_le_of_lt (mul_nonneg hc.le (abs_nonneg t)) hshort
  rw [div_lt_iff₀ hℓ]
  rw [div_le_iff₀ hE] at hpt
  nlinarith [mul_le_mul_of_nonneg_left hpt hc.le, mul_lt_mul_of_pos_right hshort hE]


/-- **Every packet of a Form with a top frequency has its energy capped by its action:**
`E ≤ ωmax·Q`. GENERAL: every mode measure, every number of modes. -/
theorem form_energy_bound (S : Set (Space × ℝ)) {ωmax : ℝ} (htop : ∀ p ∈ S, p.2 ≤ ωmax)
    (P : Packet μ) (hP : OfForm S P) : P.E ≤ ωmax * P.Q := by
  unfold Packet.E Packet.Q
  rw [← integral_const_mul]
  apply integral_mono_ae P.energy_finite (P.action_finite.const_mul ωmax)
  filter_upwards [hP] with j hj
  by_cases hb : P.b j = 0
  · simp [hb]
  · exact mul_le_mul_of_nonneg_right (htop _ (hj hb)) (sq_nonneg _)

/-- **The published 6.3 row 3, exactly.** For every Form and every action `Q > 0`: the packets of
the Form with action `Q` (every mode type in Lean's `Type`, every mode measure) have one common
energy cap exactly when the Form's frequencies are bounded above. GENERAL. (FIX-DERIVE-GC,
correction 12.) -/
theorem form_cap_iff (S : Set (Space × ℝ)) (hS0 : ∀ p ∈ S, 0 ≤ p.2) {Q : ℝ} (hQ : 0 < Q) :
    (∃ cap : ℝ, ∀ (ι' : Type) [MeasurableSpace ι'] (ν : Measure ι') (P : Packet ν),
        OfForm S P → P.Q = Q → P.E ≤ cap) ↔
      ∃ M : ℝ, ∀ p ∈ S, p.2 ≤ M := by
  constructor
  · rintro ⟨cap, hcap⟩
    by_contra hno
    push Not at hno
    obtain ⟨pb, hpb, hlt⟩ := hno (cap / Q)
    obtain ⟨hPQ, hPE, -, hmodes⟩ := duoPacket_facts hQ.le pb.1 pb.1 (hS0 pb hpb) (hS0 pb hpb)
    have h := hcap (Fin 2) Measure.count (duoPacket Q pb.1 pb.1 pb.2 pb.2 (hS0 pb hpb) (hS0 pb hpb))
      (ae_of_all _ fun j _ => by rcases hmodes j with e | e <;> rw [e] <;> exact hpb) hPQ
    rw [hPE] at h
    rw [div_lt_iff₀ hQ] at hlt
    nlinarith
  · rintro ⟨M, hM⟩
    refine ⟨M * Q, fun ι' _ ν P hP hPQ => ?_⟩
    rw [← hPQ]
    exact form_energy_bound S hM P hP

/-! ## F. The SPECIFIC Lean on file, each derived from the general statements by substitution -/

/-- The packet from which `ms26_needs_inside`'s packet is scaled: two modes (the sum measure
`Measure.count` on `Bool`), `b = 1`, `ω = 1`, `k_true = e₀`, `k_false = 0`. It meets CB-INSIDE at `c = 1` (its mode
`true` lies on the boundary). A mathematical packet, used only to show the instance. -/
noncomputable def P₁ : Packet (Measure.count : Measure Bool) where
  b := fun _ => 1
  k := fun j => if j then EuclideanSpace.single 0 1 else 0
  ω := fun _ => 1
  measurable_b := measurable_const
  measurable_projection := fun _ => Measurable.of_discrete
  measurable_ω := measurable_const
  nonneg_ω := fun _ => zero_le_one
  action_finite := Integrable.of_finite
  energy_finite := Integrable.of_finite

theorem P₁_facts : P₁.Q = 2 ∧ P₁.E = 2 ∧ P₁.ReadInside 1 ∧
    P₁.pairing (EuclideanSpace.single 0 Real.pi) 0 = 0 := by
  have hQ : P₁.Q = 2 := by
    rw [Packet.Q, integral_count, Fintype.sum_bool]
    simp [P₁]
    norm_num
  have hE : P₁.E = 2 := by
    rw [Packet.E, integral_count, Fintype.sum_bool]
    simp [P₁]
    norm_num
  refine ⟨hQ, hE, ?_, ?_⟩
  · intro j
    cases j <;> simp [P₁]
  · have hshare : ∀ j, P₁.share j = 1 / 2 := by
      intro j
      rw [Packet.share, hQ]
      simp [P₁]
    have hphase_t : P₁.phase (EuclideanSpace.single 0 Real.pi) 0 true = Real.pi := by
      simp [Packet.phase, P₁, EuclideanSpace.inner_single_left]
    have hphase_f : P₁.phase (EuclideanSpace.single 0 Real.pi) 0 false = 0 := by
      simp [Packet.phase, P₁]
    rw [Packet.pairing, integral_count, Fintype.sum_bool, hphase_t, hphase_f, hshare, hshare]
    simp only [Packet.phasor]
    rw [mul_comm Complex.I, Complex.exp_pi_mul_I]
    simp

/-- **`ms26_needs_inside`, as an instance of GC-1 (a)'s class form.** The same statement as
`InsideSource.lean`'s `ms26_needs_inside`, proved by substitution into
`space_floor_needs_inside_class`: P := P₁, x₀ := π e₀, s := 2, c := 1, cap := 2, η := ηmax := 0,
ℓ := the floor (1 − 0)·2·1/2 = 1. -/
theorem ms26_needs_inside_instance :
    ∃ (P : Packet (Measure.count : Measure Bool)) (x : Space) (t s c cap η ηmax : ℝ),
      0 < s ∧ 0 < c ∧ (∃ n : ℕ+, P.Q = (n : ℝ) * s) ∧ ‖P.pairing x t‖ ≤ η ∧
      (0 < P.E ∧ P.E ≤ cap) ∧ (η ≤ ηmax ∧ ηmax < 1) ∧
      ¬ P.ReadInside c ∧ ‖x‖ + c * |t| < (1 - ηmax) * s * c / cap := by
  obtain ⟨hQ, hE, -, hpair⟩ := P₁_facts
  have hx : (EuclideanSpace.single 0 Real.pi, (0 : ℝ)) ∈ LeastStep.Pass P₁ 0 := by
    show ‖P₁.pairing (EuclideanSpace.single 0 Real.pi) 0‖ ≤ 0
    rw [hpair, norm_zero]
  obtain ⟨P', x, hA1, hA6, hpass, hd, hnot⟩ :=
    space_floor_needs_inside_class P₁ (s := 2) (c := 1) (cap := 2) (η := 0) (ηmax := 0)
      (by norm_num) (by norm_num) ⟨1, by rw [hQ]; norm_num⟩
      ⟨by rw [hE]; norm_num, by rw [hE]⟩ ⟨le_rfl, by norm_num⟩ hx ((1 - 0) * 2 * 1 / 2)
      (by norm_num)
  refine ⟨P', x, 0, 2, 1, 2, 0, 0, by norm_num, by norm_num, hA1, hpass, hA6,
    ⟨le_rfl, by norm_num⟩, hnot, ?_⟩
  simpa [LeastStep.d] using hd

/-- Every packet whose wave vectors are zero is read inside the boundary, for every `c`. -/
theorem readInside_of_k_zero (P : Packet μ) (hk : ∀ j, P.k j = 0) (c : ℝ) : P.ReadInside c := by
  intro j
  rw [hk j, norm_zero]
  ring_nf
  positivity

/-- MS (41)'s packet is the band family's member `pairPacket ħ Ω (3Ω)` (DERIVE-TICK). -/
theorem ms41_eq_pair {ħ Ω : ℝ} (hΩ : 0 ≤ Ω) :
    LeastStep.ms41 ħ Ω hΩ = pairPacket ħ Ω (3 * Ω) hΩ (by linarith) := rfl

/-- **`ms41_facts`, as an instance.** The same statement as `LeastStep.lean`'s `ms41_facts`, from
the band family's member facts (`pairPacket_facts`) and `readInside_of_k_zero`. -/
theorem ms41_facts_instance {ħ Ω : ℝ} (hħ : 0 ≤ ħ) (hΩ : 0 ≤ Ω) (c : ℝ) :
    (LeastStep.ms41 ħ Ω hΩ).Q = ħ ∧ (LeastStep.ms41 ħ Ω hΩ).E = 2 * ħ * Ω ∧
      (LeastStep.ms41 ħ Ω hΩ).ReadInside c := by
  rw [ms41_eq_pair hΩ]
  obtain ⟨hQ, hE, -⟩ := pairPacket_facts hħ hΩ (by linarith : (0 : ℝ) ≤ 3 * Ω)
  exact ⟨hQ, by rw [hE]; ring, readInside_of_k_zero _ (fun _ => rfl) c⟩

/-- **`route_not_least`, as an instance.** The same statement as `LeastStep.lean`'s
`route_not_least`, each conjunct by substitution: (1) and (2) from the band family's pairing
(TK-2: `family_norm_band`, `family_attains_band`, with `pairing_of_k_zero`) at ωlo = Ω,
ωhi = 3Ω, η = 0; (3) from TK-4 (`time_part_band`); (4) arithmetic; (5) from GC-2 (b)'s
`between_of_cos` with Θ(x, t) = Ωt. -/
theorem route_not_least_instance {ħ Ω c : ℝ} (hħ : 0 < ħ) (hΩ : 0 < Ω) (hc : 0 < c) :
    ((0 : Space), 3 * Real.pi / (2 * Ω)) ∈ LeastStep.Pass (LeastStep.ms41 ħ Ω hΩ.le) 0 ∧
    ((0 : Space), Real.pi / (2 * Ω)) ∈ LeastStep.Pass (LeastStep.ms41 ħ Ω hΩ.le) 0 ∧
    (∀ s ∈ LeastStep.Pass (LeastStep.ms41 ħ Ω hΩ.le) 0,
      LeastStep.d c ((0 : Space), Real.pi / (2 * Ω)) ≤ LeastStep.d c s) ∧
    LeastStep.d c ((0 : Space), 3 * Real.pi / (2 * Ω)) =
      3 * LeastStep.d c ((0 : Space), Real.pi / (2 * Ω)) ∧
    ∀ s ∈ LeastStep.Pass (LeastStep.ms41 ħ Ω hΩ.le) 0,
      ((0 : Space), 3 * Real.pi / (2 * Ω)) - s ∉ LeastStep.Pass (LeastStep.ms41 ħ Ω hΩ.le) 0 := by
  rw [ms41_eq_pair hΩ.le]
  obtain ⟨hQ, hE, htwo⟩ := pairPacket_facts hħ.le hΩ.le (by linarith : (0 : ℝ) ≤ 3 * Ω)
  set P := pairPacket ħ Ω (3 * Ω) hΩ.le (by linarith) with hPdef
  have hQpos : 0 < P.Q := by rw [hQ]; exact hħ
  have hW : 0 < 3 * Ω - Ω := by linarith
  have hhalf : P.E / P.Q = (Ω + 3 * Ω) / 2 := by
    rw [hE, hQ]
    field_simp
  have hk : ∀ᵐ j ∂(Measure.count : Measure (Fin 2)), P.b j ≠ 0 → P.k j = 0 :=
    ae_of_all _ (fun _ _ => rfl)
  have hnorm : ∀ (x : Space) (t : ℝ), ‖P.pairing x t‖ = |Real.cos (Ω * t)| := by
    intro x t
    rw [pairing_of_k_zero P hk, family_norm_band P hQpos hW (ae_of_all _ htwo) hhalf]
    congr 2
    ring
  have hmem : ∀ s : Space × ℝ, s ∈ LeastStep.Pass P 0 ↔ Real.cos (Ω * s.2) = 0 := by
    intro s
    show ‖P.pairing s.1 s.2‖ ≤ 0 ↔ _
    rw [hnorm, abs_nonpos_iff]
  have hfloor : 2 * Real.arccos 0 / (3 * Ω - Ω) = Real.pi / (2 * Ω) := by
    rw [Real.arccos_zero, show 3 * Ω - Ω = 2 * Ω by ring]
    field_simp
  have h3pi2 : Ω * (3 * Real.pi / (2 * Ω)) = Real.pi / 2 + Real.pi := by
    field_simp
    ring
  have hpos1 : 0 < Real.pi / (2 * Ω) := div_pos Real.pi_pos (by linarith)
  have hpos3 : 0 < 3 * Real.pi / (2 * Ω) := div_pos (by linarith [Real.pi_pos]) (by linarith)
  have h2 : ((0 : Space), Real.pi / (2 * Ω)) ∈ LeastStep.Pass P 0 := by
    have hatt := family_attains_band P hQpos hW (ae_of_all _ htwo) hhalf le_rfl zero_le_one
    rw [hfloor] at hatt
    show ‖P.pairing 0 (Real.pi / (2 * Ω))‖ ≤ 0
    exact hatt.le
  have h1 : ((0 : Space), 3 * Real.pi / (2 * Ω)) ∈ LeastStep.Pass P 0 := by
    rw [hmem]
    show Real.cos (Ω * (3 * Real.pi / (2 * Ω))) = 0
    rw [h3pi2, Real.cos_add_pi, Real.cos_pi_div_two, neg_zero]
  refine ⟨h1, h2, ?_, ?_, ?_⟩
  · intro s hs
    have hband : ∀ᵐ j ∂(Measure.count : Measure (Fin 2)), P.b j ≠ 0 →
        Ω ≤ P.ω j ∧ P.ω j ≤ 3 * Ω := by
      refine ae_of_all _ (fun j hb => ?_)
      rcases htwo j hb with h | h <;> rw [h] <;> constructor <;> linarith
    have ht := time_part_band P (x := s.1) (t := s.2) (η := 0) hQpos hk hband hW hs
    rw [hfloor] at ht
    simp only [LeastStep.d, norm_zero, zero_add]
    rw [abs_of_pos hpos1]
    have := mul_le_mul_of_nonneg_left ht hc.le
    linarith [norm_nonneg s.1]
  · simp only [LeastStep.d, norm_zero, zero_add]
    rw [abs_of_pos hpos1, abs_of_pos hpos3]
    ring
  · intro s hs
    exact between_of_cos P (fun s => Ω * s.2) (fun a b => by simp [mul_sub])
      (fun s => hnorm s.1 s.2) le_rfl (by norm_num) _ h1 s hs

/-- **NEAREST's two independence models of LS section 5, as instances of GC-2 and GC-3.** The
configurations whose every step is (0, 3π/(2Ω)) on MS (41)'s packet meet every hypothesis of
`least_step_bound` (A1 with n = 1 and s = ħ; A6 with any cap ≥ 2ħΩ; A7 with η = ηmax = 0;
CB-INSIDE) and fail NEAREST (GC-2 with σ constant, k₀ = 0, s₁ = (0, π/(2Ω))); and some
configurations meet every hypothesis and NEAREST (GC-3 with A8 from (2)). -/
theorem independence_models_instance {ħ Ω c cap : ℝ} (hħ : 0 < ħ) (hΩ : 0 < Ω) (hc : 0 < c)
    (hcap : 2 * ħ * Ω ≤ cap) :
    (∀ k, cfgOf 0 (fun _ => ((0 : Space), 3 * Real.pi / (2 * Ω))) (k + 1) -
        cfgOf 0 (fun _ => ((0 : Space), 3 * Real.pi / (2 * Ω))) k ∈
        LeastStep.Pass (LeastStep.ms41 ħ Ω hΩ.le) 0) ∧
    (∀ k, (1 - 0) * ħ * c / cap < LeastStep.d c
        (cfgOf 0 (fun _ => ((0 : Space), 3 * Real.pi / (2 * Ω))) (k + 1) -
          cfgOf 0 (fun _ => ((0 : Space), 3 * Real.pi / (2 * Ω))) k)) ∧
    ¬ LeastStep.Nearest c 0 (cfgOf 0 (fun _ => ((0 : Space), 3 * Real.pi / (2 * Ω))))
        (fun _ => LeastStep.ms41 ħ Ω hΩ.le) ∧
    ∃ cfg : ℕ → Space × ℝ, cfg 0 = 0 ∧
      (∀ k, cfg (k + 1) - cfg k ∈ LeastStep.Pass (LeastStep.ms41 ħ Ω hΩ.le) 0) ∧
      (∀ k, (1 - 0) * ħ * c / cap < LeastStep.d c (cfg (k + 1) - cfg k)) ∧
      LeastStep.Nearest c 0 cfg (fun _ => LeastStep.ms41 ħ Ω hΩ.le) := by
  obtain ⟨h1, h2, -, h4, -⟩ := route_not_least_instance hħ hΩ hc
  obtain ⟨hQ, hE, hIn⟩ := ms41_facts_instance hħ.le hΩ.le c
  have hA1 : ∀ _ : ℕ, ∃ n : ℕ+, (LeastStep.ms41 ħ Ω hΩ.le).Q = (n : ℝ) * ħ :=
    fun _ => ⟨1, by rw [hQ]; norm_num⟩
  have hA6 : ∀ _ : ℕ, 0 < (LeastStep.ms41 ħ Ω hΩ.le).E ∧ (LeastStep.ms41 ħ Ω hΩ.le).E ≤ cap :=
    fun _ => ⟨by rw [hE]; positivity, by rw [hE]; exact hcap⟩
  have hA7 : (0 : ℝ) ≤ 0 ∧ (0 : ℝ) < 1 := ⟨le_rfl, one_pos⟩
  have hlt : LeastStep.d c ((0 : Space), Real.pi / (2 * Ω)) <
      LeastStep.d c ((0 : Space), 3 * Real.pi / (2 * Ω)) := by
    rw [h4]
    have hpos : 0 < LeastStep.d c ((0 : Space), Real.pi / (2 * Ω)) := by
      simp only [LeastStep.d, norm_zero, zero_add]
      have : 0 < Real.pi / (2 * Ω) := div_pos Real.pi_pos (by linarith)
      rw [abs_of_pos this]
      positivity
    linarith
  obtain ⟨-, hS, hB, hN⟩ := route_hypotheses_not_nearest (fun _ => LeastStep.ms41 ħ Ω hΩ.le)
    (fun _ => ((0 : Space), 3 * Real.pi / (2 * Ω))) 0 (k₀ := 0)
    (fun _ => h1) h2 hlt (fun _ => hIn) hA1 hA6 hA7 hħ hc
  obtain ⟨cfg, hc0, hS', hB', hN', -⟩ := nearest_consistent (fun _ => LeastStep.ms41 ħ Ω hΩ.le) 0
    (fun _ => ⟨_, h2⟩) (fun _ => hIn) hA1 hA6 hA7 hħ hc
  exact ⟨hS, hB, hN, cfg, hc0, hS', hB', hN'⟩

/-! ## G. The converse of MS (16): the general counterexample -/

/-- Mode functions with pairwise disjoint supports: changing each coefficient's phase changes no
modulus, at every point. GENERAL: every number of modes, every measure space. -/
theorem disjoint_modes_same_modulus {α N : Type*} [Fintype N] (χ : N → α → ℂ)
    (hdisj : ∀ i j, i ≠ j → ∀ X, χ i X = 0 ∨ χ j X = 0) (c u : N → ℂ) (hu : ∀ j, ‖u j‖ = 1)
    (X : α) : ‖∑ j, c j * u j * χ j X‖ = ‖∑ j, c j * χ j X‖ := by
  by_cases h : ∃ j₀, χ j₀ X ≠ 0
  · obtain ⟨j₀, hj₀⟩ := h
    have hz : ∀ j, j ≠ j₀ → χ j X = 0 :=
      fun j hj => (hdisj j₀ j (Ne.symm hj) X).resolve_left hj₀
    rw [Finset.sum_eq_single j₀ (fun j _ hj => by rw [hz j hj, mul_zero])
        (fun h => absurd (Finset.mem_univ j₀) h),
      Finset.sum_eq_single j₀ (fun j _ hj => by rw [hz j hj, mul_zero])
        (fun h => absurd (Finset.mem_univ j₀) h),
      norm_mul, norm_mul, norm_mul, hu, mul_one]
  · push Not at h
    simp [h]

/-- **The literal overlap B of (16) is one at every step, for every realization on mode functions
with disjoint supports.** With ψ = Σ c_j χ_j normalized (∫|ψ|² = 1, as (15) takes it) and
ψ_a = Σ c_j u_j χ_j, |u_j| = 1 (A3's phases at the step a): B(a) = ∫|ψ||ψ_a| = 1. GENERAL. -/
theorem disjoint_modes_overlap_one {α N : Type*} [MeasurableSpace α] (ν : Measure α) [Fintype N]
    (χ : N → α → ℂ) (hdisj : ∀ i j, i ≠ j → ∀ X, χ i X = 0 ∨ χ j X = 0) (c u : N → ℂ)
    (hu : ∀ j, ‖u j‖ = 1) (hnorm : ∫ X, ‖∑ j, c j * χ j X‖ ^ 2 ∂ν = 1) :
    ∫ X, ‖∑ j, c j * χ j X‖ * ‖∑ j, c j * u j * χ j X‖ ∂ν = 1 := by
  rw [← hnorm]
  congr 1
  funext X
  rw [disjoint_modes_same_modulus χ hdisj c u hu X, sq]

/-- **The phase pairing A of (15) on the same realization is the packet's pairing.** With every
mode function of unit norm: ∫ conj(ψ) ψ_a = Σ |c_j|² u_j, that is Σ p_j e^{iθ_j(a)} for
c_j = b_j/√Q and u_j = e^{iθ_j(a)}; that identification with the packet's pairing is the Lean
statement `Check.finite_link` of section I for every packet on a finite mode type (FIX-DERIVE-GC,
correction 9). GENERAL. -/
theorem disjoint_modes_pairing {α N : Type*} [MeasurableSpace α] (ν : Measure α) [Fintype N]
    (χ : N → α → ℂ) (hdisj : ∀ i j, i ≠ j → ∀ X, χ i X = 0 ∨ χ j X = 0) (c u : N → ℂ)
    (hχ : ∀ j, Integrable (fun X => ‖χ j X‖ ^ 2) ν) (hone : ∀ j, ∫ X, ‖χ j X‖ ^ 2 ∂ν = 1) :
    ∫ X, (starRingEnd ℂ) (∑ j, c j * χ j X) * (∑ j, c j * u j * χ j X) ∂ν =
      ∑ j, ((‖c j‖ ^ 2 : ℝ) : ℂ) * u j := by
  have hpt : ∀ X, (starRingEnd ℂ) (∑ j, c j * χ j X) * (∑ j, c j * u j * χ j X) =
      ∑ j, ((‖c j‖ ^ 2 : ℝ) : ℂ) * u j * ((‖χ j X‖ ^ 2 : ℝ) : ℂ) := by
    intro X
    by_cases h : ∃ j₀, χ j₀ X ≠ 0
    · obtain ⟨j₀, hj₀⟩ := h
      have hz : ∀ j, j ≠ j₀ → χ j X = 0 :=
        fun j hj => (hdisj j₀ j (Ne.symm hj) X).resolve_left hj₀
      rw [Finset.sum_eq_single j₀ (fun j _ hj => by rw [hz j hj, mul_zero])
          (fun h => absurd (Finset.mem_univ j₀) h),
        Finset.sum_eq_single j₀ (fun j _ hj => by rw [hz j hj, mul_zero])
          (fun h => absurd (Finset.mem_univ j₀) h),
        Finset.sum_eq_single j₀ (fun j _ hj => by rw [hz j hj]; simp)
          (fun h => absurd (Finset.mem_univ j₀) h)]
      calc (starRingEnd ℂ) (c j₀ * χ j₀ X) * (c j₀ * u j₀ * χ j₀ X)
          = ((starRingEnd ℂ) (c j₀) * c j₀) * u j₀ * ((starRingEnd ℂ) (χ j₀ X) * χ j₀ X) := by
            rw [map_mul]; ring
        _ = _ := by
            rw [Complex.conj_mul', Complex.conj_mul']
            push_cast
            ring
    · push Not at h
      simp [h]
  have hint : ∀ j ∈ (Finset.univ : Finset N), Integrable
      (fun X => ((‖c j‖ ^ 2 : ℝ) : ℂ) * u j * ((‖χ j X‖ ^ 2 : ℝ) : ℂ)) ν :=
    fun j _ => ((hχ j).ofReal).const_mul _
  rw [integral_congr_ae (Filter.Eventually.of_forall hpt), integral_finsetSum Finset.univ hint]
  refine Finset.sum_congr rfl (fun j _ => ?_)
  rw [integral_const_mul, integral_complex_ofReal, hone j, Complex.ofReal_one, mul_one]

/-- **The converse of (16) fails at every passing step of every packet so realized.** For every
threshold η < 1: B(a) = 1 > η, whatever A(a) is; so every step with |A(a)| ≤ η has B(a) > η.
GENERAL. -/
theorem converse_16_fails {α N : Type*} [MeasurableSpace α] (ν : Measure α) [Fintype N]
    (χ : N → α → ℂ) (hdisj : ∀ i j, i ≠ j → ∀ X, χ i X = 0 ∨ χ j X = 0) (c u : N → ℂ)
    (hu : ∀ j, ‖u j‖ = 1) (hnorm : ∫ X, ‖∑ j, c j * χ j X‖ ^ 2 ∂ν = 1) {η : ℝ} (hη : η < 1) :
    η < ∫ X, ‖∑ j, c j * χ j X‖ * ‖∑ j, c j * u j * χ j X‖ ∂ν := by
  rw [disjoint_modes_overlap_one ν χ hdisj c u hu hnorm]
  exact hη

/-! ## H. Each instance proves exactly the SPECIFIC statement on file (its type, by `type_of%`) -/

example : type_of% @MinimumScale.MS.Packet.ms26_needs_inside := ms26_needs_inside_instance

example {ħ Ω : ℝ} (hħ : 0 ≤ ħ) (hΩ : 0 ≤ Ω) (c : ℝ) :
    type_of% (LeastStep.ms41_facts hħ hΩ c) := ms41_facts_instance hħ hΩ c

example {ħ Ω c : ℝ} (hħ : 0 < ħ) (hΩ : 0 < Ω) (hc : 0 < c) :
    type_of% (LeastStep.route_not_least hħ hΩ hc) := route_not_least_instance hħ hΩ hc

end MinimumScale.MS.GCScratch

#print axioms MinimumScale.MS.GCScratch.route_hypotheses_not_nearest
#print axioms MinimumScale.MS.GCScratch.nearest_consistent
#print axioms MinimumScale.MS.GCScratch.not_nearest_iff
#print axioms MinimumScale.MS.GCScratch.nearest_forced_iff
#print axioms MinimumScale.MS.GCScratch.two_lengths_of_interior
#print axioms MinimumScale.MS.GCScratch.two_lengths_of_unbounded
#print axioms MinimumScale.MS.GCScratch.two_lengths_of_flat
#print axioms MinimumScale.MS.GCScratch.translate_pairing
#print axioms MinimumScale.MS.GCScratch.between_of_cos
#print axioms MinimumScale.MS.GCScratch.between_iff_of_cos
#print axioms MinimumScale.MS.GCScratch.between_not_nearest
#print axioms MinimumScale.MS.GCScratch.space_floor_needs_inside
#print axioms MinimumScale.MS.GCScratch.space_floor_needs_inside_class
#print axioms MinimumScale.MS.GCScratch.space_part_needs_inside
#print axioms MinimumScale.MS.GCScratch.no_floor_without_cap
#print axioms MinimumScale.MS.GCScratch.no_floor_without_cap_class
#print axioms MinimumScale.MS.GCScratch.bounded_form_no_floor
#print axioms MinimumScale.MS.GCScratch.form_top_floor
#print axioms MinimumScale.MS.GCScratch.form_floor_iff
#print axioms MinimumScale.MS.GCScratch.short_step_energy
#print axioms MinimumScale.MS.GCScratch.form_energy_bound
#print axioms MinimumScale.MS.GCScratch.form_cap_iff
#print axioms MinimumScale.MS.GCScratch.ms26_needs_inside_instance
#print axioms MinimumScale.MS.GCScratch.ms41_facts_instance
#print axioms MinimumScale.MS.GCScratch.route_not_least_instance
#print axioms MinimumScale.MS.GCScratch.independence_models_instance
#print axioms MinimumScale.MS.GCScratch.disjoint_modes_same_modulus
#print axioms MinimumScale.MS.GCScratch.disjoint_modes_overlap_one
#print axioms MinimumScale.MS.GCScratch.disjoint_modes_pairing
#print axioms MinimumScale.MS.GCScratch.converse_16_fails

/-! ## I. The checker's Lean, carried in by FIX-DERIVE-GC (6 December 2026), byte for byte from CHECK-DERIVE-GC_work\CheckGC_extra.lean and CheckGC_axioms.lean: the checker's 28 witnesses, its `#same_type` command, and `#print axioms` for every theorem of the file. -/


/-! # CHECK-DERIVE-GC: the independent check's own Lean (appended to a copy of `DeriveGC.lean`)

Written by the checker (6 December 2026). Witnesses that no hypothesis set is empty, the role of A8
in GC-2's equivalence, the two-point family's modulus with nonzero wave vectors (the derivation's
open item of 4.3 item 2, for two modes), the link of c7's realization to the packet's pairing, and
the type identity of each instance with the SPECIFIC statement on file. Nothing here is a card. -/

namespace MinimumScale.MS.GCScratch.Check

open MeasureTheory
open scoped RealInnerProductSpace
open Packet
open MinimumScale.MS.GCScratch

/-- The unit vector e₀. -/
noncomputable def e0 : Space := EuclideanSpace.single 0 1

theorem norm_e0 : ‖e0‖ = 1 := by
  simp [e0, PiLp.norm_single]

/-! ## 1. The band family's member: its passing step at every η ∈ [0, 1], at every displacement -/

theorem pp_pass {Q ωlo ωhi η : ℝ} (hQ : 0 < Q) (hlo : 0 ≤ ωlo) (hW : ωlo < ωhi) (hη0 : 0 ≤ η)
    (hη1 : η ≤ 1) (x : Space) :
    (x, 2 * Real.arccos η / (ωhi - ωlo)) ∈
      LeastStep.Pass (pairPacket Q ωlo ωhi hlo (hlo.trans hW.le)) η := by
  obtain ⟨hPQ, hPE, htwo⟩ := pairPacket_facts hQ.le hlo (hlo.trans hW.le)
  have hQp : 0 < (pairPacket Q ωlo ωhi hlo (hlo.trans hW.le)).Q := by rw [hPQ]; exact hQ
  have hhalf : (pairPacket Q ωlo ωhi hlo (hlo.trans hW.le)).E /
      (pairPacket Q ωlo ωhi hlo (hlo.trans hW.le)).Q = (ωlo + ωhi) / 2 := by
    rw [hPE, hPQ]; field_simp
  show ‖(pairPacket Q ωlo ωhi hlo (hlo.trans hW.le)).pairing x (2 * Real.arccos η / (ωhi - ωlo))‖ ≤ η
  rw [pairing_of_k_zero _ (ae_of_all _ (fun _ _ => rfl)) x,
    family_attains_band _ hQp (by linarith) (ae_of_all _ htwo) hhalf hη0 hη1]

/-! ## 2. GC-2 and GC-3: a whole family meets every hypothesis (not only MS (41)) -/

/-- **W-GC2.** For every n ≥ 1, ħ > 0, band 0 ≤ ωlo < ωhi, cap at least the energy, 0 ≤ η ≤ ηmax < 1
and c > 0: the constant sequence of the band member with action nħ meets every hypothesis of
`route_hypotheses_not_nearest` with the steps (e₀, τ) and the shorter passing step (0, τ). -/
theorem w_route {n : ℕ+} {ħ ωlo ωhi cap η ηmax c : ℝ} (hħ : 0 < ħ) (hlo : 0 ≤ ωlo)
    (hW : ωlo < ωhi) (hcap : (ωlo + ωhi) * ((n : ℝ) * ħ) / 2 ≤ cap) (hη0 : 0 ≤ η)
    (hA7 : η ≤ ηmax ∧ ηmax < 1) (hc : 0 < c) :
    (∀ k, (1 - ηmax) * ħ * c / cap < LeastStep.d c
        (cfgOf 0 (fun _ => (e0, 2 * Real.arccos η / (ωhi - ωlo))) (k + 1) -
          cfgOf 0 (fun _ => (e0, 2 * Real.arccos η / (ωhi - ωlo))) k)) ∧
      ¬ LeastStep.Nearest c η (cfgOf 0 (fun _ => (e0, 2 * Real.arccos η / (ωhi - ωlo))))
        (fun _ => pairPacket ((n : ℝ) * ħ) ωlo ωhi hlo (hlo.trans hW.le)) ∧
      ∃ cfg : ℕ → Space × ℝ, cfg 0 = 0 ∧ LeastStep.Nearest c η cfg
        (fun _ => pairPacket ((n : ℝ) * ħ) ωlo ωhi hlo (hlo.trans hW.le)) ∧
        (∀ k, (1 - ηmax) * ħ * c / cap < LeastStep.d c (cfg (k + 1) - cfg k)) := by
  have hn : (1 : ℝ) ≤ (n : ℝ) := by exact_mod_cast n.property
  have hQ : 0 < (n : ℝ) * ħ := by positivity
  obtain ⟨hPQ, hPE, -⟩ := pairPacket_facts hQ.le hlo (hlo.trans hW.le)
  have hη1 : η ≤ 1 := by linarith [hA7.1, hA7.2]
  have hA1 : ∀ _ : ℕ, ∃ m : ℕ+,
      (pairPacket ((n : ℝ) * ħ) ωlo ωhi hlo (hlo.trans hW.le)).Q = (m : ℝ) * ħ :=
    fun _ => ⟨n, hPQ⟩
  have hEpos : 0 < (ωlo + ωhi) * ((n : ℝ) * ħ) / 2 := by
    have : 0 < ωlo + ωhi := by linarith
    positivity
  have hA6 : ∀ _ : ℕ, 0 < (pairPacket ((n : ℝ) * ħ) ωlo ωhi hlo (hlo.trans hW.le)).E ∧
      (pairPacket ((n : ℝ) * ħ) ωlo ωhi hlo (hlo.trans hW.le)).E ≤ cap :=
    fun _ => ⟨by rw [hPE]; exact hEpos, by rw [hPE]; exact hcap⟩
  have hIn : ∀ _ : ℕ, (pairPacket ((n : ℝ) * ħ) ωlo ωhi hlo (hlo.trans hW.le)).ReadInside c :=
    fun _ => readInside_of_k_zero _ (fun _ => rfl) c
  have hlt : LeastStep.d c ((0 : Space), 2 * Real.arccos η / (ωhi - ωlo)) <
      LeastStep.d c (e0, 2 * Real.arccos η / (ωhi - ωlo)) := by
    simp only [LeastStep.d, norm_zero, norm_e0]
    linarith
  obtain ⟨-, -, hB, hN⟩ := route_hypotheses_not_nearest
    (fun _ => pairPacket ((n : ℝ) * ħ) ωlo ωhi hlo (hlo.trans hW.le))
    (fun _ => (e0, 2 * Real.arccos η / (ωhi - ωlo))) 0 (k₀ := 0)
    (fun _ => pp_pass hQ hlo hW hη0 hη1 e0) (pp_pass hQ hlo hW hη0 hη1 0) hlt hIn hA1 hA6 hA7 hħ hc
  obtain ⟨cfg, hc0, -, hB', hN', -⟩ := nearest_consistent
    (fun _ => pairPacket ((n : ℝ) * ħ) ωlo ωhi hlo (hlo.trans hW.le)) 0
    (fun _ => ⟨_, pp_pass hQ hlo hW hη0 hη1 0⟩) hIn hA1 hA6 hA7 hħ hc
  exact ⟨hB, hN, cfg, hc0, hN', hB'⟩

/-! ## 3. GC-2's equivalence: A8 at every k cannot be dropped -/

/-- A sequence whose first packet is the band member on [0, 1] and every later packet carries one
frequency (both modes at 1): its later packets have no passing step at η = 0. -/
noncomputable def pkA8 (ħ : ℝ) : ℕ → Packet (Measure.count : Measure (Fin 2))
  | 0 => pairPacket ħ 0 1 le_rfl zero_le_one
  | _ + 1 => pairPacket ħ 1 1 zero_le_one zero_le_one

theorem one_freq_no_pass {ħ : ℝ} (hħ : 0 < ħ) (s : Space × ℝ) :
    s ∉ LeastStep.Pass (pairPacket ħ 1 1 zero_le_one zero_le_one) 0 := by
  intro hs
  obtain ⟨hPQ, -, -⟩ := pairPacket_facts hħ.le zero_le_one zero_le_one
  have hQ : 0 < (pairPacket ħ 1 1 zero_le_one zero_le_one).Q := by rw [hPQ]; exact hħ
  have h1 := (pairPacket ħ 1 1 zero_le_one zero_le_one).common_frequency s.2 1 hQ
    (fun j => by fin_cases j <;> simp [pairPacket])
  have hs' : ‖(pairPacket ħ 1 1 zero_le_one zero_le_one).pairing s.1 s.2‖ ≤ 0 := hs
  rw [pairing_of_k_zero _ (ae_of_all _ (fun _ _ => rfl)) s.1, h1] at hs'
  norm_num at hs'

/-- **W-A8.** On `pkA8`: the right side of `not_nearest_iff` holds (the first packet has two passing
steps of different length) and its left side fails (no configurations pass at step 1). So the
equivalence needs A8 at every k, not only at the k where the two lengths are. -/
theorem w_A8_needed {ħ c : ℝ} (hħ : 0 < ħ) :
    (∃ k, ∃ s₁ ∈ LeastStep.Pass (pkA8 ħ k) 0, ∃ s₂ ∈ LeastStep.Pass (pkA8 ħ k) 0,
      LeastStep.d c s₁ < LeastStep.d c s₂) ∧
    ¬ ∃ cfg : ℕ → Space × ℝ, (∀ k, cfg (k + 1) - cfg k ∈ LeastStep.Pass (pkA8 ħ k) 0) ∧
      ¬ LeastStep.Nearest c 0 cfg (pkA8 ħ) := by
  refine ⟨⟨0, _, pp_pass hħ le_rfl zero_lt_one le_rfl zero_le_one 0, _,
    pp_pass hħ le_rfl zero_lt_one le_rfl zero_le_one e0, ?_⟩, ?_⟩
  · simp only [LeastStep.d, norm_zero, norm_e0]
    linarith
  · rintro ⟨cfg, hS, -⟩
    exact one_freq_no_pass hħ _ (hS 1)

/-! ## 4. The classes K-a, K-b, K-c are not empty -/

theorem w_Ka {ħ c : ℝ} (hħ : 0 < ħ) (hc : 0 < c) :
    ∃ s₂ ∈ LeastStep.Pass (pairPacket ħ 0 1 le_rfl zero_le_one) (1 / 2),
      LeastStep.d c ((0 : Space), 2 * Real.arccos 0 / (1 - 0)) < LeastStep.d c s₂ := by
  have h0 := pp_pass hħ le_rfl zero_lt_one le_rfl zero_le_one (0 : Space)
  have hlt : ‖(pairPacket ħ 0 1 le_rfl zero_le_one).pairing
      ((0 : Space), 2 * Real.arccos 0 / (1 - 0)).1 ((0 : Space), 2 * Real.arccos 0 / (1 - 0)).2‖
        < 1 / 2 := by
    have h0' : ‖(pairPacket ħ 0 1 le_rfl zero_le_one).pairing 0 (2 * Real.arccos 0 / (1 - 0))‖ ≤ 0
      := h0
    show ‖(pairPacket ħ 0 1 le_rfl zero_le_one).pairing 0 (2 * Real.arccos 0 / (1 - 0))‖ < 1 / 2
    linarith
  exact (two_lengths_of_interior _ hc hlt).2

theorem w_Kb {ħ : ℝ} (hħ : 0 < ħ) :
    ¬ Bornology.IsBounded (LeastStep.Pass (pairPacket ħ 0 1 le_rfl zero_le_one) 0) := by
  intro hb
  obtain ⟨R, hR⟩ := (Metric.isBounded_iff_subset_closedBall 0).mp hb
  have hmem := hR (pp_pass hħ le_rfl zero_lt_one le_rfl zero_le_one ((|R| + 1) • e0))
  rw [mem_closedBall_zero_iff, norm_prod_le_iff] at hmem
  have h1 := hmem.1
  rw [norm_smul, norm_e0, mul_one, Real.norm_eq_abs, abs_of_pos (by positivity)] at h1
  linarith [le_abs_self R]

theorem w_Kc {ħ c : ℝ} (hħ : 0 < ħ) :
    ∃ s₂ ∈ LeastStep.Pass (pairPacket ħ 0 1 le_rfl zero_le_one) 0,
      LeastStep.d c ((0 : Space), 2 * Real.arccos 0 / (1 - 0)) < LeastStep.d c s₂ := by
  have he : e0 ≠ 0 := by
    intro h
    have := norm_e0
    rw [h, norm_zero] at this
    norm_num at this
  exact (two_lengths_of_flat _ he (ae_of_all _ (fun j _ => by simp [pairPacket]))
    (pp_pass hħ le_rfl zero_lt_one le_rfl zero_le_one 0)).2

/-! ## 5. The two-point family with any wave vectors: its modulus |cos Θ| (the derivation's open
item 4.3 item 2, here for two modes on `Fin 2`), and GC-2 (b) on it -/

theorem duo_share {Q : ℝ} (hQ : 0 < Q) (ka kb : Space) {ωa ωb : ℝ} (ha : 0 ≤ ωa) (hb : 0 ≤ ωb)
    (j : Fin 2) : (duoPacket Q ka kb ωa ωb ha hb).share j = 1 / 2 := by
  obtain ⟨hPQ, -, -, -⟩ := duoPacket_facts hQ.le ka kb ha hb
  rw [Packet.share, hPQ]
  simp only [duoPacket, Complex.norm_real, Real.norm_eq_abs, sq_abs]
  rw [Real.sq_sqrt (by linarith)]
  field_simp

theorem duo_pairing {Q : ℝ} (hQ : 0 < Q) (ka kb : Space) {ωa ωb : ℝ} (ha : 0 ≤ ωa)
    (hb : 0 ≤ ωb) (x : Space) (t : ℝ) :
    (duoPacket Q ka kb ωa ωb ha hb).pairing x t =
      phasor (⟪ka, x⟫ - ωa * t) *
        ((1 + phasor (-((⟪ka, x⟫ - ωa * t) - (⟪kb, x⟫ - ωb * t)))) / 2) := by
  rw [Packet.pairing, integral_count, Fin.sum_univ_two, duo_share hQ, duo_share hQ]
  simp only [Packet.phase, duoPacket, Matrix.cons_val_zero, Matrix.cons_val_one]
  have e : phasor (⟪ka, x⟫ - ωa * t) * phasor (-((⟪ka, x⟫ - ωa * t) - (⟪kb, x⟫ - ωb * t))) =
      phasor (⟪kb, x⟫ - ωb * t) := by
    simp only [phasor]
    rw [← Complex.exp_add]
    congr 1
    push_cast
    ring
  rw [mul_div_assoc', mul_add, mul_one, e, Complex.real_smul, Complex.real_smul]
  push_cast
  ring

/-- **The two-point family's modulus, with any wave vectors.** -/
theorem duo_norm {Q : ℝ} (hQ : 0 < Q) (ka kb : Space) {ωa ωb : ℝ} (ha : 0 ≤ ωa) (hb : 0 ≤ ωb)
    (x : Space) (t : ℝ) :
    ‖(duoPacket Q ka kb ωa ωb ha hb).pairing x t‖ =
      |Real.cos ((⟪kb - ka, x⟫ - (ωb - ωa) * t) / 2)| := by
  rw [duo_pairing hQ, norm_mul, phasor_norm, one_mul, norm_half_sum_phasor, inner_sub_left]
  have h : ((⟪ka, x⟫ - ωa * t) - (⟪kb, x⟫ - ωb * t)) / 2 =
      -((⟪kb, x⟫ - ⟪ka, x⟫ - (ωb - ωa) * t) / 2) := by ring
  rw [h, Real.cos_neg]

/-- **W-between.** GC-2 (b)'s exact threshold on every two-point packet with two different
frequencies and any wave vectors. -/
theorem w_between {Q ωa ωb η : ℝ} (hQ : 0 < Q) (ka kb : Space) (ha : 0 ≤ ωa) (hb : 0 ≤ ωb)
    (hne : ωa ≠ ωb) (hη0 : 0 ≤ η) :
    (∀ s₂ ∈ LeastStep.Pass (duoPacket Q ka kb ωa ωb ha hb) η,
      ∀ s ∈ LeastStep.Pass (duoPacket Q ka kb ωa ωb ha hb) η,
        s₂ - s ∉ LeastStep.Pass (duoPacket Q ka kb ωa ωb ha hb) η) ↔ η < 1 / 2 := by
  have hd : ωb - ωa ≠ 0 := sub_ne_zero.mpr (Ne.symm hne)
  have hΘ : ∀ a b : Space × ℝ,
      (⟪kb - ka, (a - b).1⟫ - (ωb - ωa) * (a - b).2) / 2 =
        (⟪kb - ka, a.1⟫ - (ωb - ωa) * a.2) / 2 - (⟪kb - ka, b.1⟫ - (ωb - ωa) * b.2) / 2 := by
    intro a b
    simp only [Prod.fst_sub, Prod.snd_sub, inner_sub_right]
    ring
  have hs : Function.Surjective fun s : Space × ℝ => (⟪kb - ka, s.1⟫ - (ωb - ωa) * s.2) / 2 := by
    intro y
    refine ⟨((0 : Space), -(2 * y) / (ωb - ωa)), ?_⟩
    simp only [inner_zero_right]
    field_simp
    ring
  exact between_iff_of_cos _ (fun s => (⟪kb - ka, s.1⟫ - (ωb - ωa) * s.2) / 2) hΘ hs
    (fun s => duo_norm hQ ka kb ha hb s.1 s.2) hη0

/-! ## 6. GC-1: a whole family meets its hypotheses (two wave vectors at one frequency) -/

theorem duo_space_pass {Q ω η : ℝ} (hQ : 0 < Q) (ka kb : Space) (hω : 0 ≤ ω) (hk : ka ≠ kb)
    (hη0 : 0 ≤ η) (hη1 : η ≤ 1) :
    ((2 * Real.arccos η / ‖kb - ka‖ ^ 2) • (kb - ka), (0 : ℝ)) ∈
      LeastStep.Pass (duoPacket Q ka kb ω ω hω hω) η := by
  show ‖(duoPacket Q ka kb ω ω hω hω).pairing ((2 * Real.arccos η / ‖kb - ka‖ ^ 2) • (kb - ka)) 0‖
    ≤ η
  rw [duo_norm hQ, real_inner_smul_right, real_inner_self_eq_norm_sq]
  have hn : ‖kb - ka‖ ≠ 0 := norm_ne_zero_iff.mpr (sub_ne_zero.mpr (Ne.symm hk))
  have h : (2 * Real.arccos η / ‖kb - ka‖ ^ 2 * ‖kb - ka‖ ^ 2 - (ω - ω) * 0) / 2 =
      Real.arccos η := by
    field_simp
    ring
  rw [h, Real.cos_arccos (by linarith) hη1, abs_of_nonneg hη0]

/-- **W-GC1.** For every Q > 0, ω > 0, ka ≠ kb, 0 ≤ η < 1, c > 0, s := Q, cap := ωQ, ηmax := η:
the two-point packet at one frequency meets every hypothesis of `space_floor_needs_inside_class`
(MS (44)'s pair is the case kb = −ka). -/
theorem w_gc1 {Q ω η c : ℝ} (hQ : 0 < Q) (ka kb : Space) (hω : 0 < ω) (hk : ka ≠ kb)
    (hη0 : 0 ≤ η) (hη1 : η < 1) (hc : 0 < c) :
    ∀ ℓ : ℝ, 0 < ℓ → ∃ (P' : Packet (Measure.count : Measure (Fin 2))) (x : Space),
      (∃ n : ℕ+, P'.Q = (n : ℝ) * Q) ∧ (0 < P'.E ∧ P'.E ≤ ω * Q) ∧
      (x, (0 : ℝ)) ∈ LeastStep.Pass P' η ∧ LeastStep.d c (x, (0 : ℝ)) < ℓ ∧
      ¬ P'.ReadInside c := by
  obtain ⟨hPQ, hPE, -, -⟩ := duoPacket_facts hQ.le ka kb hω.le hω.le
  have hE : (duoPacket Q ka kb ω ω hω.le hω.le).E = ω * Q := by rw [hPE]; ring
  exact space_floor_needs_inside_class (duoPacket Q ka kb ω ω hω.le hω.le) hQ hc
    ⟨1, by rw [hPQ]; simp⟩ ⟨by rw [hE]; positivity, le_of_eq hE⟩ ⟨le_rfl, hη1⟩
    (duo_space_pass hQ ka kb hω.le hk hη0 hη1.le)

/-! ## 7. GC-4 (i) and (ii): witnesses -/

theorem w_gc4i {n : ℕ+} {s c η : ℝ} (hs : 0 < s) (hc : 0 < c) (hη0 : 0 ≤ η) (hη1 : η ≤ 1) :
    ∀ ℓ : ℝ, 0 < ℓ → ∃ (P' : Packet (Measure.count : Measure (Fin 2))) (s' : Space × ℝ),
      (∃ m : ℕ+, P'.Q = (m : ℝ) * s) ∧ P'.ReadInside c ∧ s' ∈ LeastStep.Pass P' η ∧
      LeastStep.d c s' < ℓ := by
  have hQ : 0 < (n : ℝ) * s := by positivity
  obtain ⟨hPQ, -, -⟩ := pairPacket_facts hQ.le le_rfl zero_le_one
  exact no_floor_without_cap_class (pairPacket ((n : ℝ) * s) 0 1 le_rfl zero_le_one) hc ⟨n, hPQ⟩
    (readInside_of_k_zero _ (fun _ => rfl) c) (pp_pass hQ le_rfl zero_lt_one hη0 hη1 0)

/-- A Form with no top frequency: zero wave vector, every whole frequency. -/
def S_unb : Set (Space × ℝ) := {p | p.1 = 0 ∧ ∃ m : ℕ, p.2 = m}

theorem S_unb_nonneg : ∀ p ∈ S_unb, 0 ≤ p.2 := by
  rintro p ⟨-, m, hm⟩
  rw [hm]
  positivity

theorem S_unb_unb : ∀ M : ℝ, ∃ p ∈ S_unb, M < p.2 := by
  intro M
  obtain ⟨m, hm⟩ := exists_nat_gt M
  exact ⟨((0 : Space), (m : ℝ)), ⟨rfl, m, rfl⟩, hm⟩

/-- A Form with a top frequency 1. -/
def S_bdd : Set (Space × ℝ) := {p | 0 ≤ p.2 ∧ p.2 ≤ 1}

theorem S_bdd_nonneg : ∀ p ∈ S_bdd, 0 ≤ p.2 := fun _ hp => hp.1

theorem w_gc4ii_unb {Q c η ℓ : ℝ} (hQ : 0 < Q) (hc : 0 < c) (hη0 : 0 ≤ η) (hη1 : η < 1)
    (hℓ : 0 < ℓ) :
    (∃ (P : Packet (Measure.count : Measure (Fin 2))) (t : ℝ), (∀ j, (P.k j, P.ω j) ∈ S_unb) ∧
      P.Q = Q ∧ 0 < P.E ∧ ((0 : Space), t) ∈ LeastStep.Pass P η ∧
      LeastStep.d c ((0 : Space), t) < ℓ) ∧
    ¬ (∃ τ : ℝ, 0 < τ ∧ ∀ (ι' : Type) [MeasurableSpace ι'] (ν : Measure ι') (P : Packet ν),
        OfForm S_unb P → P.Q = Q → ∀ t : ℝ, ((0 : Space), t) ∈ LeastStep.Pass P η → τ ≤ |t|) ∧
    ¬ (∃ cap : ℝ, ∀ (ι' : Type) [MeasurableSpace ι'] (ν : Measure ι') (P : Packet ν),
        OfForm S_unb P → P.Q = Q → P.E ≤ cap) := by
  refine ⟨bounded_form_no_floor S_unb S_unb_nonneg S_unb_unb hQ hc hη0 hη1 hℓ, ?_, ?_⟩
  · intro h
    obtain ⟨M, hM⟩ := (form_floor_iff S_unb S_unb_nonneg hQ hη0 hη1).mp h
    obtain ⟨p, hp, hlt⟩ := S_unb_unb M
    exact absurd (hM p hp) (not_le.mpr hlt)
  · intro h
    obtain ⟨M, hM⟩ := (form_cap_iff S_unb S_unb_nonneg hQ).mp h
    obtain ⟨p, hp, hlt⟩ := S_unb_unb M
    exact absurd (hM p hp) (not_le.mpr hlt)

theorem w_gc4ii_bdd {Q η : ℝ} (hQ : 0 < Q) (hη0 : 0 ≤ η) (hη1 : η < 1) :
    (∃ τ : ℝ, 0 < τ ∧ ∀ (ι' : Type) [MeasurableSpace ι'] (ν : Measure ι') (P : Packet ν),
        OfForm S_bdd P → P.Q = Q → ∀ t : ℝ, ((0 : Space), t) ∈ LeastStep.Pass P η → τ ≤ |t|) ∧
    (∃ cap : ℝ, ∀ (ι' : Type) [MeasurableSpace ι'] (ν : Measure ι') (P : Packet ν),
        OfForm S_bdd P → P.Q = Q → P.E ≤ cap) ∧
    2 * Real.arccos η / 1 ≤ |2 * Real.arccos η / (1 - 0)| := by
  refine ⟨(form_floor_iff S_bdd S_bdd_nonneg hQ hη0 hη1).mpr ⟨1, fun p hp => hp.2⟩,
    (form_cap_iff S_bdd S_bdd_nonneg hQ).mpr ⟨1, fun p hp => hp.2⟩, ?_⟩
  obtain ⟨hPQ, -, htwo⟩ := pairPacket_facts hQ.le le_rfl zero_le_one
  have hof : OfForm S_bdd (pairPacket Q 0 1 le_rfl zero_le_one) := by
    refine ae_of_all _ (fun j hj => ?_)
    rcases htwo j hj with h | h <;> rw [h] <;> norm_num [S_bdd]
  exact form_top_floor S_bdd one_pos (fun p hp => hp.2) _ hof (by rw [hPQ]; exact hQ)
    (pp_pass hQ le_rfl zero_lt_one hη0 hη1.le 0)

theorem w_short_energy {Q c η : ℝ} (hQ : 0 < Q) (hc : 0 < c) (hη0 : 0 ≤ η) (hη1 : η ≤ 1) :
    (1 - η) * (pairPacket Q 0 1 le_rfl zero_le_one).Q * c /
        (c * |2 * Real.arccos η / (1 - 0)| + 1) < (pairPacket Q 0 1 le_rfl zero_le_one).E := by
  obtain ⟨hPQ, hPE, -⟩ := pairPacket_facts hQ.le le_rfl zero_le_one
  refine short_step_energy _ hc (by rw [hPQ]; exact hQ) (by rw [hPE]; positivity)
    (pp_pass hQ le_rfl zero_lt_one hη0 hη1 0) ?_
  simp only [LeastStep.d, norm_zero, zero_add]
  linarith

/-! ## 8. c7: the realization is the packet's pairing (the by-hand link of 6.2 item 3), and a
member of the class -/

/-- **The link.** For every packet with finitely many modes (counting measure on any finite type)
and Q > 0: with c_j = b_j/√Q and u_j = e^{iθ_j(a)}, Σ_j |c_j|² u_j is the packet's pairing at a. -/
theorem finite_link {N : Type*} [Fintype N] [MeasurableSpace N] [MeasurableSingletonClass N]
    (P : Packet (Measure.count : Measure N)) (hQ : 0 < P.Q) (x : Space) (t : ℝ) :
    ∑ j, ((‖P.b j / (Real.sqrt P.Q : ℂ)‖ ^ 2 : ℝ) : ℂ) * phasor (P.phase x t j) =
      P.pairing x t := by
  rw [Packet.pairing, integral_count]
  refine Finset.sum_congr rfl (fun j _ => ?_)
  rw [norm_div, Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg (Real.sqrt_nonneg _), div_pow,
    Real.sq_sqrt hQ.le, Complex.real_smul]
  rfl

/-- Two disjointly supported unit mode functions on the counting measure of `Fin 2`. -/
noncomputable def chi2 (j X : Fin 2) : ℂ := if X = j then 1 else 0

theorem chi2_disj : ∀ i j : Fin 2, i ≠ j → ∀ X, chi2 i X = 0 ∨ chi2 j X = 0 := by
  intro i j hij X
  by_cases h : X = i
  · right
    have : X ≠ j := by rw [h]; exact hij
    simp [chi2, this]
  · left
    simp [chi2, h]

theorem chi2_one (j : Fin 2) : ∫ X, ‖chi2 j X‖ ^ 2 ∂(Measure.count : Measure (Fin 2)) = 1 := by
  rw [integral_count, Fin.sum_univ_two]
  fin_cases j <;> simp [chi2]

/-- **W-c7.** On the two disjoint unit mode functions, with equal coefficients 1/√2 and the phases
1 and −1 (a passing step of the equal-share two-mode packet at η = 0): A = 0 and B = 1. -/
theorem w_c7 :
    (∫ X, (starRingEnd ℂ) (∑ j, ((Real.sqrt (1 / 2) : ℝ) : ℂ) * chi2 j X) *
        (∑ j, ((Real.sqrt (1 / 2) : ℝ) : ℂ) * (![1, -1] : Fin 2 → ℂ) j * chi2 j X)
        ∂(Measure.count : Measure (Fin 2))) = 0 ∧
    (∫ X, ‖∑ j, ((Real.sqrt (1 / 2) : ℝ) : ℂ) * chi2 j X‖ *
        ‖∑ j, ((Real.sqrt (1 / 2) : ℝ) : ℂ) * (![1, -1] : Fin 2 → ℂ) j * chi2 j X‖
        ∂(Measure.count : Measure (Fin 2))) = 1 := by
  have hu : ∀ j, ‖(![1, -1] : Fin 2 → ℂ) j‖ = 1 := by
    intro j; fin_cases j <;> simp
  have hs : ‖((Real.sqrt (1 / 2) : ℝ) : ℂ)‖ ^ 2 = 1 / 2 := by
    rw [Complex.norm_real, Real.norm_eq_abs, sq_abs, Real.sq_sqrt (by norm_num)]
  have hnorm : ∫ X, ‖∑ j, ((Real.sqrt (1 / 2) : ℝ) : ℂ) * chi2 j X‖ ^ 2
      ∂(Measure.count : Measure (Fin 2)) = 1 := by
    rw [integral_count, Fin.sum_univ_two, Fin.sum_univ_two, Fin.sum_univ_two]
    simp only [chi2]
    simp only [Fin.isValue, ite_true, Fin.zero_eq_one_iff, Fin.one_eq_zero_iff, OfNat.ofNat_ne_one,
      ite_false, mul_one, mul_zero, add_zero, zero_add]
    norm_num [hs]
  refine ⟨?_, disjoint_modes_overlap_one _ chi2 chi2_disj _ _ hu hnorm⟩
  rw [disjoint_modes_pairing _ chi2 chi2_disj _ _ (fun _ => Integrable.of_finite) chi2_one,
    Fin.sum_univ_two, hs]
  simp


/-! ## 8b. The remaining hypothesis sets: `between_not_nearest`, `space_part_needs_inside`,
`converse_16_fails` -/

theorem w_between_not_nearest {ħ ωlo ωhi η c : ℝ} (hħ : 0 < ħ) (hlo : 0 ≤ ωlo) (hW : ωlo < ωhi)
    (hη0 : 0 ≤ η) (hη : η < 1 / 2) :
    ¬ LeastStep.Nearest c η (cfgOf 0 (fun _ => (e0, 2 * Real.arccos η / (ωhi - ωlo))))
      (fun _ => pairPacket ħ ωlo ωhi hlo (hlo.trans hW.le)) := by
  obtain ⟨hPQ, hPE, htwo⟩ := pairPacket_facts hħ.le hlo (hlo.trans hW.le)
  have hQp : 0 < (pairPacket ħ ωlo ωhi hlo (hlo.trans hW.le)).Q := by rw [hPQ]; exact hħ
  have hhalf : (pairPacket ħ ωlo ωhi hlo (hlo.trans hW.le)).E /
      (pairPacket ħ ωlo ωhi hlo (hlo.trans hW.le)).Q = (ωlo + ωhi) / 2 := by
    rw [hPE, hPQ]; field_simp
  have hP : ∀ (_ : ℕ) (s : Space × ℝ), ‖(pairPacket ħ ωlo ωhi hlo (hlo.trans hW.le)).pairing s.1 s.2‖ =
      |Real.cos ((fun s : Space × ℝ => (ωhi - ωlo) * s.2 / 2) s)| := by
    intro _ s
    rw [pairing_of_k_zero _ (ae_of_all _ (fun _ _ => rfl)) s.1,
      family_norm_band _ hQp (by linarith) (ae_of_all _ htwo) hhalf]
  have hη1 : η ≤ 1 := by linarith
  have hlt : LeastStep.d c ((0 : Space), 2 * Real.arccos η / (ωhi - ωlo)) <
      LeastStep.d c (e0, 2 * Real.arccos η / (ωhi - ωlo)) := by
    simp only [LeastStep.d, norm_zero, norm_e0]
    linarith
  exact (between_not_nearest (fun _ => pairPacket ħ ωlo ωhi hlo (hlo.trans hW.le))
    (fun _ s => (ωhi - ωlo) * s.2 / 2)
    (fun _ a b => by simp only [Prod.snd_sub]; ring) hP hη0 hη
    (fun _ => (e0, 2 * Real.arccos η / (ωhi - ωlo))) 0
    (fun _ => pp_pass hħ hlo hW hη0 hη1 e0) (k₀ := 0) (pp_pass hħ hlo hW hη0 hη1 0) hlt).2.2

theorem w_space_part {ħ ωlo ωhi η l : ℝ} (hħ : 0 < ħ) (hlo : 0 ≤ ωlo) (hW : ωlo < ωhi)
    (hη0 : 0 ≤ η) (hη1 : η ≤ 1) (hl : 0 < l) :
    (l⁻¹ • e0, 2 * Real.arccos η / (ωhi - ωlo)) ∈
      LeastStep.Pass (scaleSpace (pairPacket ħ ωlo ωhi hlo (hlo.trans hW.le)) l) η :=
  (space_part_needs_inside _ (pp_pass hħ hlo hW hη0 hη1 e0) hl).2.2.1

theorem w_converse_16 {η : ℝ} (hη : η < 1) :
    η < ∫ X, ‖∑ j, ((Real.sqrt (1 / 2) : ℝ) : ℂ) * chi2 j X‖ *
        ‖∑ j, ((Real.sqrt (1 / 2) : ℝ) : ℂ) * (![1, -1] : Fin 2 → ℂ) j * chi2 j X‖
        ∂(Measure.count : Measure (Fin 2)) := by
  rw [w_c7.2]
  exact hη

end MinimumScale.MS.GCScratch.Check

/-! ## 9. The type of each instance against the SPECIFIC statement on file -/

open Lean Elab Command in
elab "#same_type " a:ident b:ident : command => do
  let na ← liftCoreM <| resolveGlobalConstNoOverload a
  let nb ← liftCoreM <| resolveGlobalConstNoOverload b
  let env ← getEnv
  let some ia := env.find? na | throwError "not found: {na}"
  let some ib := env.find? nb | throwError "not found: {nb}"
  logInfo m!"SAME_TYPE {na} ~ {nb}: Expr.equal = {ia.type.equal ib.type}, Expr.eqv = {ia.type.eqv ib.type}, universe parameters {ia.levelParams} / {ib.levelParams}"
  logInfo m!"TYPE_A {na} :: {ia.type}"
  logInfo m!"TYPE_B {nb} :: {ib.type}"

#same_type MinimumScale.MS.Packet.ms26_needs_inside MinimumScale.MS.GCScratch.ms26_needs_inside_instance
#same_type MinimumScale.MS.LeastStep.ms41_facts MinimumScale.MS.GCScratch.ms41_facts_instance
#same_type MinimumScale.MS.LeastStep.route_not_least MinimumScale.MS.GCScratch.route_not_least_instance

/-! ## 10. Axioms of every theorem of the file, and of the three SPECIFIC statements on file -/
#print axioms MinimumScale.MS.GCScratch.share_eq_zero_of_b
#print axioms MinimumScale.MS.GCScratch.rotate_term
#print axioms MinimumScale.MS.GCScratch.phasor_re
#print axioms MinimumScale.MS.GCScratch.measurable_phase
#print axioms MinimumScale.MS.GCScratch.rotated_pairing
#print axioms MinimumScale.MS.GCScratch.rotated_re
#print axioms MinimumScale.MS.GCScratch.integrable_share_cos
#print axioms MinimumScale.MS.GCScratch.window_integral_ge
#print axioms MinimumScale.MS.GCScratch.window
#print axioms MinimumScale.MS.GCScratch.pure_phase_offset
#print axioms MinimumScale.MS.GCScratch.pure_time_band
#print axioms MinimumScale.MS.GCScratch.pure_time_top
#print axioms MinimumScale.MS.GCScratch.half_sum_phasor
#print axioms MinimumScale.MS.GCScratch.norm_half_sum_phasor
#print axioms MinimumScale.MS.GCScratch.family_pairing_band
#print axioms MinimumScale.MS.GCScratch.family_norm_band
#print axioms MinimumScale.MS.GCScratch.family_attains_band
#print axioms MinimumScale.MS.GCScratch.pairing_of_k_zero
#print axioms MinimumScale.MS.GCScratch.time_part_band
#print axioms MinimumScale.MS.GCScratch.pairPacket_facts
#print axioms MinimumScale.MS.GCScratch.scaleTime_Q
#print axioms MinimumScale.MS.GCScratch.scaleTime_E
#print axioms MinimumScale.MS.GCScratch.scaleTime_pairing
#print axioms MinimumScale.MS.GCScratch.no_space_floor_without_inside
#print axioms MinimumScale.MS.GCScratch.cfgOf_zero
#print axioms MinimumScale.MS.GCScratch.cfgOf_step
#print axioms MinimumScale.MS.GCScratch.route_hypotheses_not_nearest
#print axioms MinimumScale.MS.GCScratch.nearest_consistent
#print axioms MinimumScale.MS.GCScratch.not_nearest_iff
#print axioms MinimumScale.MS.GCScratch.nearest_forced_iff
#print axioms MinimumScale.MS.GCScratch.continuous_pairing
#print axioms MinimumScale.MS.GCScratch.two_lengths_of_interior
#print axioms MinimumScale.MS.GCScratch.two_lengths_of_unbounded
#print axioms MinimumScale.MS.GCScratch.two_lengths_of_flat
#print axioms MinimumScale.MS.GCScratch.translate_pairing
#print axioms MinimumScale.MS.GCScratch.pass_translate
#print axioms MinimumScale.MS.GCScratch.between_of_cos
#print axioms MinimumScale.MS.GCScratch.between_iff_of_cos
#print axioms MinimumScale.MS.GCScratch.between_not_nearest
#print axioms MinimumScale.MS.GCScratch.pairing_zero
#print axioms MinimumScale.MS.GCScratch.scaleSpace_pairing
#print axioms MinimumScale.MS.GCScratch.space_floor_needs_inside
#print axioms MinimumScale.MS.GCScratch.space_floor_needs_inside_class
#print axioms MinimumScale.MS.GCScratch.space_part_needs_inside
#print axioms MinimumScale.MS.GCScratch.no_floor_without_cap
#print axioms MinimumScale.MS.GCScratch.no_floor_without_cap_class
#print axioms MinimumScale.MS.GCScratch.duoPacket_facts
#print axioms MinimumScale.MS.GCScratch.bounded_form_no_floor
#print axioms MinimumScale.MS.GCScratch.form_top_floor
#print axioms MinimumScale.MS.GCScratch.form_floor_iff
#print axioms MinimumScale.MS.GCScratch.short_step_energy
#print axioms MinimumScale.MS.GCScratch.form_energy_bound
#print axioms MinimumScale.MS.GCScratch.form_cap_iff
#print axioms MinimumScale.MS.GCScratch.P₁_facts
#print axioms MinimumScale.MS.GCScratch.ms26_needs_inside_instance
#print axioms MinimumScale.MS.GCScratch.readInside_of_k_zero
#print axioms MinimumScale.MS.GCScratch.ms41_eq_pair
#print axioms MinimumScale.MS.GCScratch.ms41_facts_instance
#print axioms MinimumScale.MS.GCScratch.route_not_least_instance
#print axioms MinimumScale.MS.GCScratch.independence_models_instance
#print axioms MinimumScale.MS.GCScratch.disjoint_modes_same_modulus
#print axioms MinimumScale.MS.GCScratch.disjoint_modes_overlap_one
#print axioms MinimumScale.MS.GCScratch.disjoint_modes_pairing
#print axioms MinimumScale.MS.GCScratch.converse_16_fails
#print axioms MinimumScale.MS.GCScratch.Check.norm_e0
#print axioms MinimumScale.MS.GCScratch.Check.pp_pass
#print axioms MinimumScale.MS.GCScratch.Check.w_route
#print axioms MinimumScale.MS.GCScratch.Check.one_freq_no_pass
#print axioms MinimumScale.MS.GCScratch.Check.w_A8_needed
#print axioms MinimumScale.MS.GCScratch.Check.w_Ka
#print axioms MinimumScale.MS.GCScratch.Check.w_Kb
#print axioms MinimumScale.MS.GCScratch.Check.w_Kc
#print axioms MinimumScale.MS.GCScratch.Check.duo_share
#print axioms MinimumScale.MS.GCScratch.Check.duo_pairing
#print axioms MinimumScale.MS.GCScratch.Check.duo_norm
#print axioms MinimumScale.MS.GCScratch.Check.w_between
#print axioms MinimumScale.MS.GCScratch.Check.duo_space_pass
#print axioms MinimumScale.MS.GCScratch.Check.w_gc1
#print axioms MinimumScale.MS.GCScratch.Check.w_gc4i
#print axioms MinimumScale.MS.GCScratch.Check.S_unb_nonneg
#print axioms MinimumScale.MS.GCScratch.Check.S_unb_unb
#print axioms MinimumScale.MS.GCScratch.Check.S_bdd_nonneg
#print axioms MinimumScale.MS.GCScratch.Check.w_gc4ii_unb
#print axioms MinimumScale.MS.GCScratch.Check.w_gc4ii_bdd
#print axioms MinimumScale.MS.GCScratch.Check.w_short_energy
#print axioms MinimumScale.MS.GCScratch.Check.finite_link
#print axioms MinimumScale.MS.GCScratch.Check.chi2_disj
#print axioms MinimumScale.MS.GCScratch.Check.chi2_one
#print axioms MinimumScale.MS.GCScratch.Check.w_c7
#print axioms MinimumScale.MS.GCScratch.Check.w_between_not_nearest
#print axioms MinimumScale.MS.GCScratch.Check.w_space_part
#print axioms MinimumScale.MS.GCScratch.Check.w_converse_16
#print axioms MinimumScale.MS.Packet.ms26_needs_inside
#print axioms MinimumScale.MS.LeastStep.ms41_facts
#print axioms MinimumScale.MS.LeastStep.route_not_least
