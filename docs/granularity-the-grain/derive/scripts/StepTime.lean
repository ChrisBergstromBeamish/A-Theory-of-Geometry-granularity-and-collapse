import MinimumScale.LeastStep

/-!
# HOLD-DERIVE-G, scratch: R282 STEP-TIME, the general counterexample (DERIVE-STEP-TIME, section 4)

Scratch only (`lake env lean`), never built into the library. The statement that a collapse step of
a pattern always takes at least the floor τ_O of the observer's time fails on a whole class: every
packet whose modes share one frequency. For such a packet the modulus of the pairing does not depend
on the time part of the step, so with every passing step `(x, t)` the step `(x, 0)` passes too, and
on NEAREST (registry 2.2) every step has time part exactly zero.

Labels (rule 7): `Pass` is A4 (UNTRACED; at threshold 0 the literal reading of registry 2.7, the
author's); SUCC-OPT (UNTRACED) is `hSucc`; NEAREST is registry 2.2, the author's axiom; the packet's
translate (each mode multiplied by `e^{i(⟨k,x⟩ − ωt)}`) is MS D2, read in the packet's own frame
(registry 2.2 v0.10) on FLAT-STEP (UNTRACED). Mathematics otherwise.
-/

namespace HoldDeriveG.StepTime

open MeasureTheory
open MinimumScale.MS MinimumScale.MS.LeastStep

variable {ι : Type*} [MeasurableSpace ι] {μ : Measure ι}

/-- With one common frequency `Ω`, the pairing at `(x, t)` is the pairing at `(x, 0)` times the unit
phasor `e^{−iΩt}`. DERIVED (mathematics). -/
theorem pairing_common_frequency (P : Packet μ) (Ω : ℝ) (hΩ : ∀ j, P.ω j = Ω) (x : Space)
    (t : ℝ) : P.pairing x t = Packet.phasor (-(Ω * t)) * P.pairing x 0 := by
  unfold Packet.pairing
  rw [← integral_const_mul]
  congr 1
  funext j
  simp only [Packet.phase, hΩ, mul_zero, sub_zero, Packet.phasor, Complex.real_smul]
  rw [mul_left_comm, ← Complex.exp_add]
  congr 2
  push_cast
  ring

/-- With one common frequency, the modulus of the pairing does not depend on the time part. -/
theorem pairing_norm_common_frequency (P : Packet μ) (Ω : ℝ) (hΩ : ∀ j, P.ω j = Ω) (x : Space)
    (t : ℝ) : ‖P.pairing x t‖ = ‖P.pairing x 0‖ := by
  rw [pairing_common_frequency P Ω hΩ x t, norm_mul, Packet.phasor_norm, one_mul]

/-- With one common frequency, `(x, t)` passes exactly when `(x, 0)` passes. -/
theorem pass_common_frequency (P : Packet μ) (Ω : ℝ) (hΩ : ∀ j, P.ω j = Ω) (η : ℝ)
    (s : Space × ℝ) : s ∈ Pass P η ↔ (s.1, (0 : ℝ)) ∈ Pass P η := by
  change ‖P.pairing s.1 s.2‖ ≤ η ↔ ‖P.pairing s.1 0‖ ≤ η
  rw [pairing_norm_common_frequency P Ω hΩ]

/-- **The general counterexample (card R282, part (a)).** For every history whose packets each have
one common frequency (any mode measure, any wave vectors, any frequency, which may differ from step to
step), every comparison speed `c > 0` and every threshold `η`: on SUCC-OPT and NEAREST, every step
has time part exactly zero. -/
theorem nearest_common_frequency_no_time_part (cfg : ℕ → Space × ℝ) (Pk : ℕ → Packet μ)
    {c η : ℝ} (hc : 0 < c) (Ω : ℕ → ℝ) (hΩ : ∀ k j, (Pk k).ω j = Ω k)
    (hSucc : ∀ k, cfg (k + 1) - cfg k ∈ Pass (Pk k) η) (hNear : Nearest c η cfg Pk) :
    ∀ k, (cfg (k + 1) - cfg k).2 = 0 := by
  intro k
  set s := cfg (k + 1) - cfg k with hs
  have h0 : ((s.1, (0 : ℝ)) : Space × ℝ) ∈ Pass (Pk k) η :=
    (pass_common_frequency (Pk k) (Ω k) (hΩ k) η s).mp (hSucc k)
  have hle := hNear k _ h0
  simp only [d, abs_zero, mul_zero, add_zero] at hle
  have hpos : 0 ≤ c * |s.2| := mul_nonneg hc.le (abs_nonneg _)
  have hz : c * |s.2| = 0 := by linarith
  rcases mul_eq_zero.mp hz with h | h
  · exact absurd h hc.ne'
  · exact abs_eq_zero.mp h

/-- **The same class leaves NEAREST's least passing length on the space part alone** (card R282,
part (a), its second conjunct): with one common frequency, a least passing step `s` has `d c s = ‖s.1‖`. -/
theorem nearest_common_frequency_length (cfg : ℕ → Space × ℝ) (Pk : ℕ → Packet μ)
    {c η : ℝ} (hc : 0 < c) (Ω : ℕ → ℝ) (hΩ : ∀ k j, (Pk k).ω j = Ω k)
    (hSucc : ∀ k, cfg (k + 1) - cfg k ∈ Pass (Pk k) η) (hNear : Nearest c η cfg Pk) :
    ∀ k, d c (cfg (k + 1) - cfg k) = ‖(cfg (k + 1) - cfg k).1‖ := by
  intro k
  have h := nearest_common_frequency_no_time_part cfg Pk hc Ω hΩ hSucc hNear k
  simp only [d, h, abs_zero, mul_zero, add_zero]

/-- **What holds for every step (an exact bound, on file's `ms25_strict`).** On A4 and CB-INSIDE,
the time part of every passing step is bounded below only through its space part:
`(1 − η)Q/E − ‖x‖/c < |t|`. It is positive only when `‖x‖ < (1 − η)Qc/E`. ONE-LINE from
`ms25_strict`. -/
theorem time_part_bound (P : Packet μ) (x : Space) (t : ℝ) {c η : ℝ}
    (hc : 0 < c) (hQ : 0 < P.Q) (hE : 0 < P.E) (hη : η < 1)
    (hA4 : ‖P.pairing x t‖ ≤ η) (hIn : P.ReadInside c) :
    (1 - η) * P.Q / P.E - ‖x‖ / c < |t| := by
  have h := ms25_strict P x t hc hQ hE hη hA4 hIn
  have h1 : (1 - η) * P.Q * c / P.E = ((1 - η) * P.Q / P.E) * c := by ring
  rw [h1] at h
  have h2 : ((1 - η) * P.Q / P.E) * c - ‖x‖ < c * |t| := by linarith
  have h3 : ((1 - η) * P.Q / P.E - ‖x‖ / c) * c = ((1 - η) * P.Q / P.E) * c - ‖x‖ := by
    field_simp
  have h4 : ((1 - η) * P.Q / P.E - ‖x‖ / c) * c < |t| * c := by
    rw [h3]; linarith [mul_comm c |t|]
  exact lt_of_mul_lt_mul_right h4 hc.le

/-- A member of the class, for the nonemptiness check (card R282, part (b)): two modes with wave
vectors `±κ e₀`, one frequency `Ω`, equal coefficients `√(q/2)` (a standing wave along `e₀` in the
packet's own frame: its mean wave vector is zero). Every `q`, `Ω ≥ 0`, `κ`. A mathematical packet:
it says nothing about whether such a packet occurs. -/
noncomputable def standing (q Ω κ : ℝ) (hΩ : 0 ≤ Ω) : Packet (Measure.count : Measure (Fin 2)) where
  b := fun _ => (Real.sqrt (q / 2) : ℂ)
  k := ![κ • EuclideanSpace.single 0 1, -(κ • EuclideanSpace.single 0 1)]
  ω := fun _ => Ω
  measurable_b := measurable_const
  measurable_projection := fun _ => Measurable.of_discrete
  measurable_ω := measurable_const
  nonneg_ω := fun _ => hΩ
  action_finite := Integrable.of_finite
  energy_finite := Integrable.of_finite

/-- The member meets the hypotheses of `least_step_bound` that concern the packet: `Q = q`,
`E = qΩ`, and CB-INSIDE for every `c` with `c|κ| ≤ Ω`; and the pure-space step `(π/(2κ))e₀` passes at
threshold `0` (so a next step exists, registry 2.6). DERIVED (algebra). -/
theorem standing_facts {q Ω κ c : ℝ} (hq : 0 ≤ q) (hΩ : 0 ≤ Ω) (hκ : κ ≠ 0) (hc : 0 ≤ c)
    (hin : c * |κ| ≤ Ω) :
    (standing q Ω κ hΩ).Q = q ∧ (standing q Ω κ hΩ).E = q * Ω ∧
    (standing q Ω κ hΩ).ReadInside c ∧
    (((Real.pi / (2 * κ)) • (EuclideanSpace.single 0 1 : Space), (0 : ℝ)) ∈
      Pass (standing q Ω κ hΩ) 0) := by
  have hb : ∀ j, ‖(standing q Ω κ hΩ).b j‖ ^ 2 = q / 2 := by
    intro j
    simp only [standing, Complex.norm_real, Real.norm_eq_abs, sq_abs]
    exact Real.sq_sqrt (by linarith)
  have hQ : (standing q Ω κ hΩ).Q = q := by
    rw [Packet.Q, integral_count, Fin.sum_univ_two, hb, hb]
    ring
  have hknorm : ∀ j, ‖(standing q Ω κ hΩ).k j‖ = |κ| := by
    intro j
    fin_cases j <;> simp [standing, norm_smul, EuclideanSpace.single, PiLp.norm_single]
  refine ⟨hQ, ?_, ?_, ?_⟩
  · rw [Packet.E, integral_count, Fin.sum_univ_two, hb, hb]
    simp only [standing]
    ring
  · intro j
    rw [hknorm j]
    have h1 : c * |κ| ≤ (standing q Ω κ hΩ).ω j := hin
    have h2 : 0 ≤ c * |κ| := mul_nonneg hc (abs_nonneg _)
    nlinarith [sq_abs κ]
  · change ‖(standing q Ω κ hΩ).pairing _ _‖ ≤ 0
    rcases eq_or_lt_of_le hq with hq0 | hqpos
    · -- `q = 0`: every share is `0/0 = 0`, so the pairing is zero
      have hs : ∀ j, (standing q Ω κ hΩ).share j = 0 := by
        intro j; rw [Packet.share, hQ, ← hq0, div_zero]
      simp [Packet.pairing, hs]
    · have hshare : ∀ j, (standing q Ω κ hΩ).share j = 1 / 2 := by
        intro j
        rw [Packet.share, hQ, hb]
        field_simp
      have hin0 : inner ℝ (κ • (EuclideanSpace.single 0 1 : Space))
          ((Real.pi / (2 * κ)) • (EuclideanSpace.single 0 1 : Space)) = Real.pi / 2 := by
        rw [inner_smul_left, inner_smul_right]
        simp
        field_simp
      rw [Packet.pairing, integral_count, Fin.sum_univ_two, hshare, hshare]
      simp only [Packet.phase, standing, Matrix.cons_val_zero, Matrix.cons_val_one,
        mul_zero, sub_zero, inner_neg_left, hin0, Packet.phasor, Complex.real_smul]
      have e1 : Complex.exp (Complex.I * ((Real.pi / 2 : ℝ) : ℂ)) = Complex.I := by
        rw [mul_comm]; push_cast; rw [Complex.exp_mul_I]
        rw [← Complex.ofReal_ofNat, ← Complex.ofReal_div, ← Complex.ofReal_cos,
          ← Complex.ofReal_sin, Real.cos_pi_div_two, Real.sin_pi_div_two]
        simp
      have e2 : Complex.exp (Complex.I * ((-(Real.pi / 2) : ℝ) : ℂ)) = -Complex.I := by
        rw [mul_comm]; push_cast; rw [Complex.exp_mul_I]
        rw [← Complex.ofReal_ofNat, ← Complex.ofReal_div, ← Complex.ofReal_neg,
          ← Complex.ofReal_cos, ← Complex.ofReal_sin, Real.cos_neg, Real.sin_neg,
          Real.cos_pi_div_two, Real.sin_pi_div_two]
        simp
      rw [e1, e2]
      simp

end HoldDeriveG.StepTime

#print axioms HoldDeriveG.StepTime.standing_facts
#print axioms HoldDeriveG.StepTime.nearest_common_frequency_no_time_part
#print axioms HoldDeriveG.StepTime.nearest_common_frequency_length
#print axioms HoldDeriveG.StepTime.time_part_bound
