import MinimumScale.LeastStep

/-!
# DERIVE-STEP-OBS scratch (`object-granularity` a6): each observer's own step, and its reading by
# every other observer

Scratch for the derivation `docs\object-granularity\derive\DERIVE-STEP-OBS.md` (theory repository).
Compiled with `lake -d LEAN\patterns env lean StepObs.lean`, run in this folder. Not a
library file, not built, nothing public. The math is load bearing; every docstring is narrative only
(msg_993).

The class of every statement: every observer (any index type of observers, so N observers at N
places with N clocks), every packet of `MinimumScale.MS` (any mode type, any mode measure), every
step, every threshold, every factor of the bridge `Γ > 0`, every relative velocity below the
comparison speed in every direction of every real inner-product space of places. No body, centre,
chosen clock, power, value or region is named; there is no difference between inside and outside L.

Labels of the hypotheses, as the derivation gives them: A3 (the pairing is the translate's) and A4
(a successor passes when `‖pairing‖ ≤ η`) UNTRACED; CB-INSIDE UNTRACED; the change of units between
observers on platforms: A3.2 with the clock step (DERIVED), lengths with no factor (BRIDGE B6,
DEFINITION); the change between observers in relative motion at a place: `moving_observer_reads`'
split (special relativity at a place, IMPORT CS-P11 reduced by SR-L18 and SR-L19, with BRIDGE and
LOCAL), written here as the explicit map `bx`, `bu`.

Fixed after CHECK-DERIVE-STEP-OBS (FIX-DERIVE-STEP-OBS, 6 December 2026): docstrings only; no
statement and no proof changed. `retime` is A3.2's change of units, lengths read on the other
observer's rods (K2); `durations_one_number_iff` is the account through the clock rates in A's
units (K6); `boost_to_pure_time` and `boost_to_pure_space` need the interval nonzero (K7). The
check's witnesses `w1_boost_hyp` to `w5_durations_blind` are in
`LEAN\patterns_codex2\check_derive_step_obs\CheckStepObs.lean` (namespace
`MinimumScale.MS.StepObs.Check`); they are the check's, not statements of this file.
-/

namespace MinimumScale.MS.StepObs

open MeasureTheory
open scoped RealInnerProductSpace

variable {ι : Type*} [MeasurableSpace ι] {μ : Measure ι}

/-! ## 1. Each observer's own step, for every family of observers (an instance; no new proof) -/

/-- **SO-1 (instance of `ms25_strict`).** For every index type `κ` of observers, each with its own
reading of its own packet (`Pk i`), its own step, its own comparison speed and threshold: each
observer's combined step is strictly above its own floor. One statement per observer, got by
substitution. -/
theorem own_step_every_observer {κ : Type*} (Pk : κ → Packet μ) (s : κ → Space × ℝ)
    (c η : κ → ℝ) (hc : ∀ i, 0 < c i) (hQ : ∀ i, 0 < (Pk i).Q) (hE : ∀ i, 0 < (Pk i).E)
    (hη : ∀ i, η i < 1) (hA4 : ∀ i, ‖(Pk i).pairing (s i).1 (s i).2‖ ≤ η i)
    (hIn : ∀ i, (Pk i).ReadInside (c i)) :
    ∀ i, (1 - η i) * (Pk i).Q * c i / (Pk i).E < LeastStep.d (c i) (s i) := fun i =>
  LeastStep.ms25_strict (Pk i) (s i).1 (s i).2 (hc i) (hQ i) (hE i) (hη i) (hA4 i) (hIn i)

/-- **SO-1′ (instance of `pure_time`).** The same for the time part of every pure-time step, on each
observer's own clock, with no read-inside premise. -/
theorem own_time_every_observer {κ : Type*} (Pk : κ → Packet μ) (t η : κ → ℝ)
    (hQ : ∀ i, 0 < (Pk i).Q) (hE : ∀ i, 0 < (Pk i).E)
    (hA4 : ∀ i, ‖(Pk i).pairing 0 (t i)‖ ≤ η i) :
    ∀ i, (1 - η i) * (Pk i).Q / (Pk i).E ≤ |t i| := fun i =>
  (Pk i).pure_time (t i) (hQ i) (hE i) (hA4 i)

/-! ## 2. The change of units between observers on platforms (the bridge factor `Γ`) -/

/-- The packet as an observer on a platform at another place reads it in A3.2's change of units
(lengths read on the other observer's rods; that observer's own rods there are the carrier's,
CHECK-DERIVE-STEP-OBS K2): every frequency divided by
the bridge factor `Γ = f_P/f_Q = exp(−W/C²) > 0` (BRIDGE B4, B5: an energy or a frequency read at
`Q` is divided by `Γ` in `P`'s units); coefficients and wave vectors unchanged (an action has no
factor; a length has none, B6, so a wave vector has none). A definition. -/
noncomputable def retime (P : Packet μ) (Γ : ℝ) (hΓ : 0 < Γ) : Packet μ where
  b := P.b
  k := P.k
  ω := fun j => P.ω j / Γ
  measurable_b := P.measurable_b
  measurable_projection := P.measurable_projection
  measurable_ω := P.measurable_ω.div_const Γ
  nonneg_ω := fun j => div_nonneg (P.nonneg_ω j) hΓ.le
  action_finite := P.action_finite
  energy_finite := by
    have h := P.energy_finite.div_const Γ
    refine h.congr (Filter.Eventually.of_forall fun j => ?_)
    simp only
    ring

theorem retime_Q (P : Packet μ) {Γ : ℝ} (hΓ : 0 < Γ) : (retime P Γ hΓ).Q = P.Q := rfl

theorem retime_E (P : Packet μ) {Γ : ℝ} (hΓ : 0 < Γ) : (retime P Γ hΓ).E = P.E / Γ := by
  change ∫ j, P.ω j / Γ * ‖P.b j‖ ^ 2 ∂μ = (∫ j, P.ω j * ‖P.b j‖ ^ 2 ∂μ) / Γ
  rw [← integral_div]
  congr 1
  funext j
  ring

/-- **The pairing of the same two configurations is the same number for both observers on
platforms**: `P`'s delay is `Γ` times `Q`'s (BRIDGE B2), and the shares and phases are unchanged. -/
theorem retime_pairing (P : Packet μ) {Γ : ℝ} (hΓ : 0 < Γ) (x : Space) (t : ℝ) :
    (retime P Γ hΓ).pairing x (Γ * t) = P.pairing x t := by
  have hph : ∀ j, (retime P Γ hΓ).phase x (Γ * t) j = P.phase x t j := by
    intro j
    change ⟪P.k j, x⟫ - P.ω j / Γ * (Γ * t) = ⟪P.k j, x⟫ - P.ω j * t
    have hΓ0 : Γ ≠ 0 := hΓ.ne'
    field_simp
  have hsh : ∀ j, (retime P Γ hΓ).share j = P.share j := fun j => rfl
  change ∫ j, (retime P Γ hΓ).share j • Packet.phasor ((retime P Γ hΓ).phase x (Γ * t) j) ∂μ =
    ∫ j, P.share j • Packet.phasor (P.phase x t j) ∂μ
  simp only [hph, hsh]

/-- CB-INSIDE read with the comparison speed converted as a speed (`c/Γ`) is the same condition. -/
theorem retime_readInside (P : Packet μ) {Γ c : ℝ} (hΓ : 0 < Γ) :
    (retime P Γ hΓ).ReadInside (c / Γ) ↔ P.ReadInside c := by
  refine forall_congr' fun j => ?_
  change 0 ≤ (P.ω j / Γ) ^ 2 - (c / Γ) ^ 2 * ‖P.k j‖ ^ 2 ↔ 0 ≤ P.ω j ^ 2 - c ^ 2 * ‖P.k j‖ ^ 2
  have hΓ0 : Γ ≠ 0 := hΓ.ne'
  have e : (P.ω j / Γ) ^ 2 - (c / Γ) ^ 2 * ‖P.k j‖ ^ 2 =
      (P.ω j ^ 2 - c ^ 2 * ‖P.k j‖ ^ 2) / Γ ^ 2 := by
    field_simp
  rw [e, le_div_iff₀ (by positivity), zero_mul]

/-- **The floor is the same number**: `(1 − η)Q·(c/Γ)/(E/Γ) = (1 − η)Qc/E`. -/
theorem retime_floor (P : Packet μ) {Γ c η : ℝ} (hΓ : 0 < Γ) (hE : P.E ≠ 0) :
    (1 - η) * (retime P Γ hΓ).Q * (c / Γ) / (retime P Γ hΓ).E = (1 - η) * P.Q * c / P.E := by
  rw [retime_Q, retime_E]
  have hΓ0 : Γ ≠ 0 := hΓ.ne'
  field_simp

/-- **The pure-time floor is `Γ` times**: `(1 − η)Q/(E/Γ) = Γ·(1 − η)Q/E`. -/
theorem retime_time_floor (P : Packet μ) {Γ η : ℝ} (hΓ : 0 < Γ) (hE : P.E ≠ 0) :
    (1 - η) * (retime P Γ hΓ).Q / (retime P Γ hΓ).E = Γ * ((1 - η) * P.Q / P.E) := by
  rw [retime_Q, retime_E]
  have hΓ0 : Γ ≠ 0 := hΓ.ne'
  field_simp

/-- The combined length, the interval and the time part under the change of units: with the
comparison speed converted as a speed (`c/Γ`, the speed of light at the step's place in `P`'s
units), the combined length and the interval are the same numbers and the time part is `Γ` times;
with one comparison speed `c` for both, the combined length is the same exactly when `Γ = 1` or the
step has no time part. -/
theorem units_change_step {E : Type*} [NormedAddCommGroup E] (x : E) (t : ℝ) {c Γ : ℝ}
    (hc : 0 < c) (hΓ : 0 < Γ) :
    ‖x‖ + c / Γ * |Γ * t| = ‖x‖ + c * |t| ∧
      -((c / Γ) ^ 2 * (Γ * t) ^ 2) + ‖x‖ ^ 2 = -(c ^ 2 * t ^ 2) + ‖x‖ ^ 2 ∧
      |Γ * t| = Γ * |t| ∧
      (‖x‖ + c * |Γ * t| = ‖x‖ + c * |t| ↔ Γ = 1 ∨ t = 0) ∧
      min 1 Γ * (‖x‖ + c * |t|) ≤ ‖x‖ + c * |Γ * t| ∧
      ‖x‖ + c * |Γ * t| ≤ max 1 Γ * (‖x‖ + c * |t|) := by
  have hΓ0 : Γ ≠ 0 := hΓ.ne'
  have habs : |Γ * t| = Γ * |t| := by rw [abs_mul, abs_of_pos hΓ]
  have hx := norm_nonneg x
  have ht := abs_nonneg t
  refine ⟨?_, ?_, habs, ?_, ?_, ?_⟩
  · rw [habs]; field_simp
  · field_simp
  · rw [habs]
    constructor
    · intro h
      have h1 : c * ((Γ - 1) * |t|) = 0 := by linarith
      rcases mul_eq_zero.mp h1 with h2 | h2
      · exact absurd h2 hc.ne'
      · rcases mul_eq_zero.mp h2 with h3 | h3
        · left; linarith
        · right; exact abs_eq_zero.mp h3
    · rintro (h | h)
      · rw [h, one_mul]
      · rw [h, abs_zero, mul_zero]
  · rw [habs]
    rcases le_total 1 Γ with h | h
    · rw [min_eq_left h]; nlinarith [mul_nonneg hc.le ht]
    · rw [min_eq_right h]; nlinarith [mul_nonneg hc.le ht]
  · rw [habs]
    rcases le_total 1 Γ with h | h
    · rw [max_eq_right h]; nlinarith [mul_nonneg hc.le ht]
    · rw [max_eq_left h]; nlinarith [mul_nonneg hc.le ht]

/-- **The least step under the change of units** (the combined length with the converted comparison
speed): a least passing step of the packet as `Q` reads it, retimed, is a least passing step of the
packet as `P` reads it, with the same combined length. -/
theorem least_step_units (P : Packet μ) {Γ c η : ℝ} (hΓ : 0 < Γ) (s : Space × ℝ)
    (hs : s ∈ LeastStep.Pass P η)
    (hmin : ∀ s' ∈ LeastStep.Pass P η, LeastStep.d c s ≤ LeastStep.d c s') :
    ((s.1, Γ * s.2) ∈ LeastStep.Pass (retime P Γ hΓ) η ∧
      ∀ s' ∈ LeastStep.Pass (retime P Γ hΓ) η,
        LeastStep.d (c / Γ) (s.1, Γ * s.2) ≤ LeastStep.d (c / Γ) s') ∧
      LeastStep.d (c / Γ) (s.1, Γ * s.2) = LeastStep.d c s := by
  have hΓ0 : Γ ≠ 0 := hΓ.ne'
  have hd : ∀ x : Space, ∀ t : ℝ, LeastStep.d (c / Γ) (x, Γ * t) = LeastStep.d c (x, t) := by
    intro x t
    simp only [LeastStep.d]
    rw [abs_mul, abs_of_pos hΓ]
    field_simp
  refine ⟨⟨?_, ?_⟩, hd s.1 s.2⟩
  · change ‖(retime P Γ hΓ).pairing s.1 (Γ * s.2)‖ ≤ η
    rw [retime_pairing]
    exact hs
  · rintro ⟨x', t'⟩ hs'
    change ‖(retime P Γ hΓ).pairing x' t'‖ ≤ η at hs'
    have ht' : t' = Γ * (t' / Γ) := by field_simp
    rw [ht', retime_pairing] at hs'
    rw [ht', hd x' (t' / Γ), hd s.1 s.2]
    exact hmin (x', t' / Γ) hs'

/-! ## 3. The change between observers in relative motion at a place -/

section Boost

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- The distance part of a step `(x, u)` (`u = c·t`, the fourth length) as an observer moving at
`β c` along the unit direction `n` reads it: `moving_observer_reads`' split (the own length of the
comoving label on the moving observer's rods). A definition. -/
noncomputable def bx (n : E) (γ β : ℝ) (x : E) (u : ℝ) : E :=
  x + ((γ - 1) * ⟪n, x⟫ - γ * β * u) • n

/-- The fourth length `c·t′` of the same step on the moving observer's clock (M-4's split). -/
noncomputable def bu (n : E) (γ β : ℝ) (x : E) (u : ℝ) : ℝ := γ * (u - β * ⟪n, x⟫)

theorem inner_n_bx (n : E) (hn : ‖n‖ = 1) (γ β : ℝ) (x : E) (u : ℝ) :
    ⟪n, bx n γ β x u⟫ = γ * (⟪n, x⟫ - β * u) := by
  have hnn : ⟪n, n⟫ = 1 := by rw [real_inner_self_eq_norm_sq, hn]; norm_num
  simp only [bx, inner_add_right, real_inner_smul_right, hnn]
  ring

theorem norm_bx_sq (n : E) (hn : ‖n‖ = 1) (γ β : ℝ) (x : E) (u : ℝ) :
    ‖bx n γ β x u‖ ^ 2 =
      ‖x‖ ^ 2 + 2 * ((γ - 1) * ⟪n, x⟫ - γ * β * u) * ⟪n, x⟫ + ((γ - 1) * ⟪n, x⟫ - γ * β * u) ^ 2 := by
  simp only [bx]
  rw [norm_add_sq_real, real_inner_smul_right, norm_smul, Real.norm_eq_abs, hn, mul_one, sq_abs,
    real_inner_comm]
  ring

/-- **The interval is the same number** (M-4's split): `−u′² + ‖x′‖² = −u² + ‖x‖²`. -/
theorem boost_interval (n : E) (hn : ‖n‖ = 1) {γ β : ℝ} (hγ : γ ^ 2 * (1 - β ^ 2) = 1)
    (x : E) (u : ℝ) :
    -(bu n γ β x u) ^ 2 + ‖bx n γ β x u‖ ^ 2 = -u ^ 2 + ‖x‖ ^ 2 := by
  rw [norm_bx_sq n hn]
  simp only [bu]
  linear_combination (⟪n, x⟫ ^ 2 - u ^ 2) * hγ

/-- **The inverse**: the observer moving at `−β` relative to the moving observer reads the step as
the first observer did. -/
theorem boost_inverse (n : E) (hn : ‖n‖ = 1) {γ β : ℝ} (hγ : γ ^ 2 * (1 - β ^ 2) = 1)
    (x : E) (u : ℝ) :
    bx n γ (-β) (bx n γ β x u) (bu n γ β x u) = x ∧
      bu n γ (-β) (bx n γ β x u) (bu n γ β x u) = u := by
  have hin := inner_n_bx n hn γ β x u
  constructor
  · have e1 : bx n γ (-β) (bx n γ β x u) (bu n γ β x u) =
        x + (((γ - 1) * ⟪n, x⟫ - γ * β * u) +
          ((γ - 1) * (γ * (⟪n, x⟫ - β * u)) - γ * (-β) * (γ * (u - β * ⟪n, x⟫)))) • n := by
      simp only [bx, bu] at hin ⊢
      rw [hin, add_assoc, ← add_smul]
    have e2 : ((γ - 1) * ⟪n, x⟫ - γ * β * u) +
        ((γ - 1) * (γ * (⟪n, x⟫ - β * u)) - γ * (-β) * (γ * (u - β * ⟪n, x⟫))) = 0 := by
      linear_combination ⟪n, x⟫ * hγ
    rw [e1, e2, zero_smul, add_zero]
  · simp only [bu]
    rw [hin]
    linear_combination u * hγ

theorem beta_lt_one {γ β : ℝ} (hγ : γ ^ 2 * (1 - β ^ 2) = 1) : |β| < 1 := by
  have h1 : 0 < 1 - β ^ 2 := by
    rcases le_or_gt (1 - β ^ 2) 0 with h | h
    · have : γ ^ 2 * (1 - β ^ 2) ≤ 0 := mul_nonpos_of_nonneg_of_nonpos (sq_nonneg γ) h
      linarith
    · exact h
  have h2 : β ^ 2 < 1 := by linarith
  rw [← sq_lt_one_iff_abs_lt_one]
  exact h2

theorem one_le_gamma {γ β : ℝ} (hγ : γ ^ 2 * (1 - β ^ 2) = 1) (hγ0 : 0 ≤ γ) : 1 ≤ γ := by
  have hb := sq_nonneg β
  have h1 : 1 ≤ γ ^ 2 := by nlinarith [sq_nonneg γ]
  nlinarith

/-- **The combined length, from above**: `‖x′‖ + |u′| ≤ γ(1 + |β|)(‖x‖ + |u|)`. -/
theorem boost_d_le (n : E) (hn : ‖n‖ = 1) {γ β : ℝ} (hγ : γ ^ 2 * (1 - β ^ 2) = 1)
    (hγ0 : 0 ≤ γ) (x : E) (u : ℝ) :
    ‖bx n γ β x u‖ + |bu n γ β x u| ≤ γ * (1 + |β|) * (‖x‖ + |u|) := by
  have hg1 := one_le_gamma hγ hγ0
  set a := ⟪n, x⟫ with ha
  have hax : |a| ≤ ‖x‖ := by
    have := abs_real_inner_le_norm n x
    rw [hn, one_mul] at this
    exact this
  have ha2 : a ^ 2 ≤ ‖x‖ ^ 2 := by
    rw [← sq_abs]
    exact pow_le_pow_left₀ (abs_nonneg a) hax 2
  -- the part along the motion without the time part
  have hy : ‖x + ((γ - 1) * a) • n‖ ≤ γ * ‖x‖ := by
    have hsq : ‖x + ((γ - 1) * a) • n‖ ^ 2 = ‖x‖ ^ 2 + (γ ^ 2 - 1) * a ^ 2 := by
      rw [norm_add_sq_real, real_inner_smul_right, norm_smul, Real.norm_eq_abs, hn, mul_one,
        sq_abs, real_inner_comm, ← ha]
      ring
    have hg2 : 0 ≤ γ ^ 2 - 1 := by nlinarith
    have hm := mul_le_mul_of_nonneg_left ha2 hg2
    have hle : ‖x + ((γ - 1) * a) • n‖ ^ 2 ≤ (γ * ‖x‖) ^ 2 := by
      rw [hsq, mul_pow]
      nlinarith [hm]
    exact (pow_le_pow_iff_left₀ (norm_nonneg _) (by positivity) two_ne_zero).mp hle
  have hsplit : bx n γ β x u = (x + ((γ - 1) * a) • n) - (γ * β * u) • n := by
    simp only [bx, ← ha, sub_smul]
    abel
  have hb1 : ‖bx n γ β x u‖ ≤ γ * ‖x‖ + γ * |β| * |u| := by
    rw [hsplit]
    calc ‖(x + ((γ - 1) * a) • n) - (γ * β * u) • n‖
        ≤ ‖x + ((γ - 1) * a) • n‖ + ‖(γ * β * u) • n‖ := norm_sub_le _ _
      _ ≤ γ * ‖x‖ + γ * |β| * |u| := by
        rw [norm_smul, Real.norm_eq_abs, hn, mul_one, abs_mul, abs_mul, abs_of_nonneg hγ0]
        linarith
  have hb2 : |bu n γ β x u| ≤ γ * |u| + γ * |β| * ‖x‖ := by
    simp only [bu, ← ha]
    rw [abs_mul, abs_of_nonneg hγ0]
    have : |u - β * a| ≤ |u| + |β| * ‖x‖ := by
      calc |u - β * a| ≤ |u| + |β * a| := abs_sub _ _
        _ = |u| + |β| * |a| := by rw [abs_mul]
        _ ≤ |u| + |β| * ‖x‖ := by
          have := mul_le_mul_of_nonneg_left hax (abs_nonneg β)
          linarith
    nlinarith
  nlinarith [hb1, hb2]

/-- **The combined length, from below**: `‖x‖ + |u| ≤ γ(1 + |β|)(‖x′‖ + |u′|)`. -/
theorem boost_d_ge (n : E) (hn : ‖n‖ = 1) {γ β : ℝ} (hγ : γ ^ 2 * (1 - β ^ 2) = 1)
    (hγ0 : 0 ≤ γ) (x : E) (u : ℝ) :
    ‖x‖ + |u| ≤ γ * (1 + |β|) * (‖bx n γ β x u‖ + |bu n γ β x u|) := by
  have hγ' : γ ^ 2 * (1 - (-β) ^ 2) = 1 := by rw [neg_sq]; exact hγ
  have h := boost_d_le n hn hγ' hγ0 (bx n γ β x u) (bu n γ β x u)
  obtain ⟨e1, e2⟩ := boost_inverse n hn hγ x u
  rw [e1, e2, abs_neg] at h
  exact h

/-- **Sharp from above at every pure-time step**: `x = 0` gives `‖x′‖ + |u′| = γ(1 + |β|)|u|`,
and the time part `|u′| = γ|u|` (the moving clock, M-4). -/
theorem boost_pure_time (n : E) (hn : ‖n‖ = 1) {γ β : ℝ} (hγ0 : 0 ≤ γ) (u : ℝ) :
    ‖bx n γ β 0 u‖ + |bu n γ β 0 u| = γ * (1 + |β|) * (‖(0 : E)‖ + |u|) ∧
      |bu n γ β 0 u| = γ * |u| := by
  have h1 : bx n γ β 0 u = (-(γ * β * u)) • n := by
    simp only [bx, inner_zero_right, mul_zero, zero_sub, zero_add]
  have h2 : bu n γ β 0 u = γ * u := by
    simp only [bu, inner_zero_right, mul_zero, sub_zero]
  rw [h1, h2, norm_smul, Real.norm_eq_abs, hn, mul_one, abs_neg, abs_mul, abs_mul, abs_mul,
    abs_of_nonneg hγ0, norm_zero, zero_add]
  constructor
  · ring
  · rfl

/-- **Sharp from below at every step of light along the motion** (`0 ≤ β`, `x = u·n`):
`‖x′‖ + |u′| = γ(1 − β)(‖x‖ + |u|)`, and `γ(1 − β)·γ(1 + β) = 1`. -/
theorem boost_light_along (n : E) (hn : ‖n‖ = 1) {γ β : ℝ} (hγ : γ ^ 2 * (1 - β ^ 2) = 1)
    (hγ0 : 0 ≤ γ) (hβ : 0 ≤ β) (u : ℝ) :
    ‖bx n γ β (u • n) u‖ + |bu n γ β (u • n) u| = γ * (1 - β) * (‖u • n‖ + |u|) ∧
      γ * (1 - β) * (γ * (1 + β)) = 1 := by
  have hnn : ⟪n, n⟫ = 1 := by rw [real_inner_self_eq_norm_sq, hn]; norm_num
  have hb1 : β < 1 := by have := beta_lt_one hγ; rw [abs_of_nonneg hβ] at this; exact this
  have hpos : 0 ≤ γ * (1 - β) := mul_nonneg hγ0 (by linarith)
  have hin : ⟪n, u • n⟫ = u := by rw [real_inner_smul_right, hnn, mul_one]
  have h1 : bx n γ β (u • n) u = (γ * (1 - β) * u) • n := by
    simp only [bx, hin]
    rw [← add_smul]
    congr 1
    ring
  have h2 : bu n γ β (u • n) u = γ * (1 - β) * u := by
    simp only [bu, hin]
    ring
  rw [h1, h2, norm_smul, norm_smul, Real.norm_eq_abs, Real.norm_eq_abs, hn, mul_one, mul_one,
    abs_mul (γ * (1 - β)), abs_of_nonneg hpos]
  constructor
  · ring
  · linear_combination hγ

/-- The Doppler factor: `γ(1 + |β|) = γ + √(γ² − 1)`, and `γ(1 + |β|)·γ(1 − |β|) = 1`. -/
theorem doppler_factor {γ β : ℝ} (hγ : γ ^ 2 * (1 - β ^ 2) = 1) (hγ0 : 0 ≤ γ) :
    γ * (1 + |β|) = γ + Real.sqrt (γ ^ 2 - 1) ∧ γ * (1 + |β|) * (γ * (1 - |β|)) = 1 := by
  have hs : Real.sqrt (γ ^ 2 - 1) = γ * |β| := by
    have e : γ ^ 2 - 1 = (γ * |β|) ^ 2 := by
      rw [mul_pow, sq_abs]
      linear_combination hγ
    rw [e, Real.sqrt_sq (mul_nonneg hγ0 (abs_nonneg β))]
  refine ⟨by rw [hs]; ring, ?_⟩
  have : |β| ^ 2 = β ^ 2 := sq_abs β
  linear_combination hγ - γ ^ 2 * this

/-- **The phase of every mode is the same number for both observers**: with the mode's wave vector
and frequency over the comparison speed, `(k, w)`, read by the moving observer through the same map,
`⟪k′, x′⟫ − w′u′ = ⟪k, x⟫ − w·u`. So the moving observer reads each mode at the boosted wave vector
and frequency, and every phase of every step is unchanged. -/
theorem boost_phase (n : E) (hn : ‖n‖ = 1) {γ β : ℝ} (hγ : γ ^ 2 * (1 - β ^ 2) = 1)
    (k : E) (w : ℝ) (x : E) (u : ℝ) :
    ⟪bx n γ β k w, bx n γ β x u⟫ - bu n γ β k w * bu n γ β x u = ⟪k, x⟫ - w * u := by
  have hnn : ⟪n, n⟫ = 1 := by rw [real_inner_self_eq_norm_sq, hn]; norm_num
  simp only [bx, bu, inner_add_left, inner_add_right, real_inner_smul_left, real_inner_smul_right,
    hnn]
  have hkn : ⟪k, n⟫ = ⟪n, k⟫ := real_inner_comm n k
  rw [hkn]
  linear_combination (⟪n, k⟫ * ⟪n, x⟫ - w * u) * hγ

omit [InnerProductSpace ℝ E] in
/-- **Every reading of a step is at least the size of its interval**:
`|‖x‖² − u²| ≤ (‖x‖ + |u|)²`, for every observer's reading `(x, u)`. -/
theorem d_ge_sqrt_interval (x : E) (u : ℝ) : |‖x‖ ^ 2 - u ^ 2| ≤ (‖x‖ + |u|) ^ 2 := by
  have hx := norm_nonneg x
  have hu := abs_nonneg u
  have e : ‖x‖ ^ 2 - u ^ 2 = (‖x‖ - |u|) * (‖x‖ + |u|) := by rw [← sq_abs u]; ring
  rw [e, abs_mul, abs_of_nonneg (by linarith : 0 ≤ ‖x‖ + |u|), sq]
  apply mul_le_mul_of_nonneg_right _ (by linarith)
  rw [abs_le]
  constructor <;> linarith

/-- The map along the step's own direction: with `n = x/‖x‖` and `⟪n, x⟫ = ‖x‖`, the distance part
is a multiple of `x`. -/
theorem bx_along (x : E) {γ β u : ℝ} (hin : ⟪‖x‖⁻¹ • x, x⟫ = ‖x‖) :
    bx (‖x‖⁻¹ • x) γ β x u = (1 + ((γ - 1) * ‖x‖ - γ * β * u) * ‖x‖⁻¹) • x := by
  simp only [bx, hin, smul_smul]
  rw [add_smul, one_smul]

/-- **Attained at every step whose time part is the larger** (`‖x‖ < u`): the observer moving
along `x` at `β = ‖x‖/u` reads it as pure time, of fourth length `√(u² − ‖x‖²)`. The hypotheses
make the interval nonzero; on a step of zero interval no observer reads `√|s²| = 0`
(CHECK-DERIVE-STEP-OBS K7). -/
theorem boost_to_pure_time (x : E) (hx : x ≠ 0) {u : ℝ} (hxu : ‖x‖ < u) :
    (u / Real.sqrt (u ^ 2 - ‖x‖ ^ 2)) ^ 2 * (1 - (‖x‖ / u) ^ 2) = 1 ∧
      bx (‖x‖⁻¹ • x) (u / Real.sqrt (u ^ 2 - ‖x‖ ^ 2)) (‖x‖ / u) x u = 0 ∧
      bu (‖x‖⁻¹ • x) (u / Real.sqrt (u ^ 2 - ‖x‖ ^ 2)) (‖x‖ / u) x u =
        Real.sqrt (u ^ 2 - ‖x‖ ^ 2) := by
  have hnx : 0 < ‖x‖ := norm_pos_iff.mpr hx
  have hu : 0 < u := hnx.trans hxu
  have hD : 0 < u ^ 2 - ‖x‖ ^ 2 := by nlinarith
  have hs : 0 < Real.sqrt (u ^ 2 - ‖x‖ ^ 2) := Real.sqrt_pos.mpr hD
  have hss : Real.sqrt (u ^ 2 - ‖x‖ ^ 2) ^ 2 = u ^ 2 - ‖x‖ ^ 2 := Real.sq_sqrt hD.le
  have hin : ⟪‖x‖⁻¹ • x, x⟫ = ‖x‖ := by
    rw [real_inner_smul_left, real_inner_self_eq_norm_sq]
    field_simp
  refine ⟨?_, ?_, ?_⟩
  · rw [div_pow, div_pow, hss]
    field_simp
  · rw [bx_along x hin]
    have : 1 + ((u / Real.sqrt (u ^ 2 - ‖x‖ ^ 2) - 1) * ‖x‖ -
        u / Real.sqrt (u ^ 2 - ‖x‖ ^ 2) * (‖x‖ / u) * u) * ‖x‖⁻¹ = 0 := by
      field_simp
      ring
    rw [this, zero_smul]
  · simp only [bu, hin]
    have e : u - ‖x‖ / u * ‖x‖ = (u ^ 2 - ‖x‖ ^ 2) / u := by field_simp
    rw [e]
    have e2 : u / Real.sqrt (u ^ 2 - ‖x‖ ^ 2) * ((u ^ 2 - ‖x‖ ^ 2) / u) =
        (u ^ 2 - ‖x‖ ^ 2) / Real.sqrt (u ^ 2 - ‖x‖ ^ 2) := by
      field_simp
    rw [e2, Real.div_sqrt]

/-- **Attained at every step whose distance part is the larger** (`|u| < ‖x‖`): the observer
moving along `x` at `β = u/‖x‖` reads it as pure space, of length `√(‖x‖² − u²)`. The hypothesis
makes the interval nonzero (CHECK-DERIVE-STEP-OBS K7). -/
theorem boost_to_pure_space (x : E) {u : ℝ} (hxu : |u| < ‖x‖) :
    (‖x‖ / Real.sqrt (‖x‖ ^ 2 - u ^ 2)) ^ 2 * (1 - (u / ‖x‖) ^ 2) = 1 ∧
      bu (‖x‖⁻¹ • x) (‖x‖ / Real.sqrt (‖x‖ ^ 2 - u ^ 2)) (u / ‖x‖) x u = 0 ∧
      ‖bx (‖x‖⁻¹ • x) (‖x‖ / Real.sqrt (‖x‖ ^ 2 - u ^ 2)) (u / ‖x‖) x u‖ =
        Real.sqrt (‖x‖ ^ 2 - u ^ 2) := by
  have hnx : 0 < ‖x‖ := lt_of_le_of_lt (abs_nonneg u) hxu
  have hx : x ≠ 0 := norm_pos_iff.mp hnx
  have hD : 0 < ‖x‖ ^ 2 - u ^ 2 := by
    have := sq_lt_sq' (by linarith [abs_lt.mp hxu]) (abs_lt.mp hxu).2
    nlinarith [sq_abs u, abs_lt.mp hxu]
  have hs : 0 < Real.sqrt (‖x‖ ^ 2 - u ^ 2) := Real.sqrt_pos.mpr hD
  have hss : Real.sqrt (‖x‖ ^ 2 - u ^ 2) ^ 2 = ‖x‖ ^ 2 - u ^ 2 := Real.sq_sqrt hD.le
  have hin : ⟪‖x‖⁻¹ • x, x⟫ = ‖x‖ := by
    rw [real_inner_smul_left, real_inner_self_eq_norm_sq]
    field_simp
  refine ⟨?_, ?_, ?_⟩
  · rw [div_pow, div_pow, hss]
    field_simp
  · simp only [bu, hin]
    have e : u - u / ‖x‖ * ‖x‖ = 0 := by field_simp; ring
    rw [e, mul_zero]
  · rw [bx_along x hin, norm_smul]
    have : 1 + ((‖x‖ / Real.sqrt (‖x‖ ^ 2 - u ^ 2) - 1) * ‖x‖ -
        ‖x‖ / Real.sqrt (‖x‖ ^ 2 - u ^ 2) * (u / ‖x‖) * u) * ‖x‖⁻¹ =
        (‖x‖ ^ 2 - u ^ 2) / Real.sqrt (‖x‖ ^ 2 - u ^ 2) / ‖x‖ := by
      field_simp
      ring
    rw [this, Real.div_sqrt, Real.norm_eq_abs, abs_of_pos (div_pos hs hnx)]
    field_simp

end Boost

/-! ## 4. The least step read under a two-sided comparison (order) -/

/-- If two measures of the steps of one set are within the factor `K` of each other, their least
values are within `K` of each other. Mathematics (order). -/
theorem least_under_comparison {α : Type*} (S : Set α) (d d' : α → ℝ) {K : ℝ}
    (hle : ∀ s ∈ S, d' s ≤ K * d s) (hge : ∀ s ∈ S, d s ≤ K * d' s)
    {s₀ s₁ : α} (h₀ : s₀ ∈ S ∧ ∀ s ∈ S, d s₀ ≤ d s) (h₁ : s₁ ∈ S ∧ ∀ s ∈ S, d' s₁ ≤ d' s) :
    d' s₁ ≤ K * d s₀ ∧ d s₀ ≤ K * d' s₁ :=
  ⟨(h₁.2 s₀ h₀.1).trans (hle s₀ h₀.1), (h₀.2 s₁ h₁.1).trans (hge s₁ h₁.1)⟩

/-- The step `s = (x, t)` as the observer moving at `β c` along `n` reads it, in its own distance and
time: `(x′, u′/c)` with `(x′, u′)` the map of `(x, c t)` (M-4's split). A definition. -/
noncomputable def boostStep (n : Space) (γ β c : ℝ) (s : Space × ℝ) : Space × ℝ :=
  (bx n γ β s.1 (c * s.2), bu n γ β s.1 (c * s.2) / c)

theorem d_boostStep (n : Space) {γ β c : ℝ} (hc : 0 < c) (s : Space × ℝ) :
    LeastStep.d c (boostStep n γ β c s) = ‖bx n γ β s.1 (c * s.2)‖ + |bu n γ β s.1 (c * s.2)| ∧
      LeastStep.d c s = ‖s.1‖ + |c * s.2| := by
  constructor
  · simp only [LeastStep.d, boostStep]
    rw [abs_div, abs_of_pos hc]
    field_simp
  · simp only [LeastStep.d]
    rw [abs_mul, abs_of_pos hc]

/-- **A step of one observer as an observer in relative motion reads it** (no hypothesis on any
packet): its combined length lies within the Doppler factor `γ(1 + |β|)` of the first observer's,
from above and from below. -/
theorem read_step_motion (n : Space) (hn : ‖n‖ = 1) {γ β c : ℝ} (hc : 0 < c)
    (hγ : γ ^ 2 * (1 - β ^ 2) = 1) (hγ0 : 0 ≤ γ) (s : Space × ℝ) :
    LeastStep.d c (boostStep n γ β c s) ≤ γ * (1 + |β|) * LeastStep.d c s ∧
      LeastStep.d c s ≤ γ * (1 + |β|) * LeastStep.d c (boostStep n γ β c s) := by
  obtain ⟨h1, h2⟩ := d_boostStep n hc s
  rw [h1, h2]
  exact ⟨boost_d_le n hn hγ hγ0 s.1 (c * s.2), boost_d_ge n hn hγ hγ0 s.1 (c * s.2)⟩

/-- **SHARE-M, and the pairing in relative motion.** Two readings of one packet over one mode
measure, with the same shares (SHARE-M, a hypothesis) and the second reading each mode at the
boosted wave vector and frequency (`boost_phase`), give the same pairing at a step and at its
boosted step. -/
theorem pairing_boost (P P' : Packet μ) {c γ β : ℝ} (hc : 0 < c) (n : Space) (hn : ‖n‖ = 1)
    (hγ : γ ^ 2 * (1 - β ^ 2) = 1)
    (hshare : ∀ j, P'.share j = P.share j)
    (hk : ∀ j, P'.k j = bx n γ β (P.k j) (P.ω j / c))
    (hω : ∀ j, P'.ω j = c * bu n γ β (P.k j) (P.ω j / c)) (s : Space × ℝ) :
    P'.pairing (boostStep n γ β c s).1 (boostStep n γ β c s).2 = P.pairing s.1 s.2 := by
  have hc0 : c ≠ 0 := hc.ne'
  have hph : ∀ j, P'.phase (boostStep n γ β c s).1 (boostStep n γ β c s).2 j = P.phase s.1 s.2 j := by
    intro j
    have h := boost_phase n hn hγ (P.k j) (P.ω j / c) s.1 (c * s.2)
    simp only [Packet.phase, boostStep, hk j, hω j]
    have e1 : c * bu n γ β (P.k j) (P.ω j / c) * (bu n γ β s.1 (c * s.2) / c) =
        bu n γ β (P.k j) (P.ω j / c) * bu n γ β s.1 (c * s.2) := by
      field_simp
    have e2 : P.ω j / c * (c * s.2) = P.ω j * s.2 := by field_simp
    rw [e1, h, e2]
  change ∫ j, P'.share j • Packet.phasor
      (P'.phase (boostStep n γ β c s).1 (boostStep n γ β c s).2 j) ∂μ =
    ∫ j, P.share j • Packet.phasor (P.phase s.1 s.2 j) ∂μ
  simp only [hph, hshare]

/-- The boosted step of the step boosted back (`−β`) is the step itself. -/
theorem boostStep_back (n : Space) (hn : ‖n‖ = 1) {γ β c : ℝ} (hc : 0 < c)
    (hγ : γ ^ 2 * (1 - β ^ 2) = 1) (s : Space × ℝ) :
    boostStep n γ β c (boostStep n γ (-β) c s) = s := by
  have hc0 : c ≠ 0 := hc.ne'
  have hγ' : γ ^ 2 * (1 - (-β) ^ 2) = 1 := by rw [neg_sq]; exact hγ
  obtain ⟨e1, e2⟩ := boost_inverse n hn hγ' s.1 (c * s.2)
  rw [neg_neg] at e1 e2
  have hcu : c * (bu n γ (-β) s.1 (c * s.2) / c) = bu n γ (-β) s.1 (c * s.2) := by field_simp
  simp only [boostStep]
  rw [hcu, e1, e2]
  ext
  · rfl
  · simp only
    field_simp

/-- **STEP-READ in relative motion, for the least step (on SHARE-M).** The least passing step of the
packet as the moving observer reads it and the least passing step as the first observer reads it
lie within the Doppler factor `γ(1 + |β|)` of each other, from above and from below. -/
theorem least_step_motion (P P' : Packet μ) {c γ β η : ℝ} (hc : 0 < c) (n : Space)
    (hn : ‖n‖ = 1) (hγ : γ ^ 2 * (1 - β ^ 2) = 1) (hγ0 : 0 ≤ γ)
    (hshare : ∀ j, P'.share j = P.share j)
    (hk : ∀ j, P'.k j = bx n γ β (P.k j) (P.ω j / c))
    (hω : ∀ j, P'.ω j = c * bu n γ β (P.k j) (P.ω j / c))
    {s₀ s₁ : Space × ℝ}
    (h₀ : s₀ ∈ LeastStep.Pass P η ∧ ∀ s ∈ LeastStep.Pass P η, LeastStep.d c s₀ ≤ LeastStep.d c s)
    (h₁ : s₁ ∈ LeastStep.Pass P' η ∧
      ∀ s ∈ LeastStep.Pass P' η, LeastStep.d c s₁ ≤ LeastStep.d c s) :
    LeastStep.d c s₁ ≤ γ * (1 + |β|) * LeastStep.d c s₀ ∧
      LeastStep.d c s₀ ≤ γ * (1 + |β|) * LeastStep.d c s₁ := by
  have hmem : ∀ s, boostStep n γ β c s ∈ LeastStep.Pass P' η ↔ s ∈ LeastStep.Pass P η := by
    intro s
    change ‖P'.pairing (boostStep n γ β c s).1 (boostStep n γ β c s).2‖ ≤ η ↔
      ‖P.pairing s.1 s.2‖ ≤ η
    rw [pairing_boost P P' hc n hn hγ hshare hk hω s]
  constructor
  · have hin := (hmem s₀).mpr h₀.1
    exact (h₁.2 _ hin).trans (read_step_motion n hn hc hγ hγ0 s₀).1
  · obtain ⟨s, hs⟩ : ∃ s, s = boostStep n γ (-β) c s₁ := ⟨_, rfl⟩
    have hback : boostStep n γ β c s = s₁ := by
      rw [hs]
      exact boostStep_back n hn hc hγ s₁
    have hin : s ∈ LeastStep.Pass P η := by
      rw [← hmem s, hback]
      exact h₁.1
    have := (read_step_motion n hn hc hγ hγ0 s).2
    rw [hback] at this
    exact (h₀.2 s hin).trans this

/-! ## 5. One number for every observer: what it requires (the merge, stated exactly) -/

/-- **STEP-MERGE (combined length).** For every index type of observers, each reading a step's
length with a factor `φ i` and its time part with a factor `α i`, with one comparison speed `C`:
every observer of `D` reads every step as one number exactly when the factors agree on `D`. -/
theorem step_one_number_iff {κ : Type*} {E : Type*} [NormedAddCommGroup E]
    (α φ : κ → ℝ) {C : ℝ} (hC : 0 < C) (D : Set κ) (e : E) (he : ‖e‖ = 1) :
    (∀ i ∈ D, ∀ j ∈ D, ∀ (x : E) (t : ℝ),
        φ i * ‖x‖ + C * α i * |t| = φ j * ‖x‖ + C * α j * |t|) ↔
      ∀ i ∈ D, ∀ j ∈ D, φ i = φ j ∧ α i = α j := by
  constructor
  · intro h i hi j hj
    have h1 := h i hi j hj e 0
    have h2 := h i hi j hj 0 1
    simp only [he, mul_one, abs_zero, mul_zero, add_zero, norm_zero, zero_add, abs_one] at h1 h2
    exact ⟨h1, mul_left_cancel₀ hC.ne' h2⟩
  · intro h i hi j hj x t
    obtain ⟨h1, h2⟩ := h i hi j hj
    rw [h1, h2]

/-- **STEP-MERGE (durations).** A duration `τ ≠ 0` on the clock of observer `O`, read on the clock
of each observer `i` through the clock rates in A's units (`τ·c_i/c_O`; for an observer in motion
`c = f/γ`, `moving_observer_reads`), is one number for every observer of `D` exactly when the
logarithms of the clock rates agree on `D`: with `c = f/γ`, exactly when
`(ln f_j − ln f_i) − (ln γ_j − ln γ_i) = 0` between every two, the first difference being the
integral of f · dr between their places over `C²` (`clock_ratio_eq_fdr_integral`, SameClock).
This is the account through the clock rates in A's units; in the members' direct readings at a
common place a duration is one number exactly when none moves relative to another, and in every
account on file one reading of every step needs the integral zero and no relative motion
(CHECK-DERIVE-STEP-OBS K6). -/
theorem durations_one_number_iff {κ : Type*} (f γ : κ → ℝ) (hf : ∀ i, 0 < f i)
    (hγ : ∀ i, 0 < γ i) (D : Set κ) (O : κ) {τ : ℝ} (hτ : τ ≠ 0) :
    (∀ i ∈ D, ∀ j ∈ D, τ * (f i / γ i) / (f O / γ O) = τ * (f j / γ j) / (f O / γ O)) ↔
      ∀ i ∈ D, ∀ j ∈ D,
        (Real.log (f j) - Real.log (f i)) - (Real.log (γ j) - Real.log (γ i)) = 0 := by
  have hc : ∀ i, 0 < f i / γ i := fun i => div_pos (hf i) (hγ i)
  have hlog : ∀ i j, (Real.log (f j) - Real.log (f i)) - (Real.log (γ j) - Real.log (γ i)) =
      Real.log (f j / γ j) - Real.log (f i / γ i) := by
    intro i j
    rw [Real.log_div (hf j).ne' (hγ j).ne', Real.log_div (hf i).ne' (hγ i).ne']
    ring
  constructor
  · intro h i hi j hj
    have e := h i hi j hj
    have hO := (hc O).ne'
    have e1 : τ * (f i / γ i) = τ * (f j / γ j) := (div_left_inj₀ hO).mp e
    have e2 : f i / γ i = f j / γ j := mul_left_cancel₀ hτ e1
    rw [hlog, e2, sub_self]
  · intro h i hi j hj
    have e := h i hi j hj
    rw [hlog, sub_eq_zero] at e
    have e2 : f j / γ j = f i / γ i :=
      Real.log_injOn_pos (Set.mem_Ioi.mpr (hc j)) (Set.mem_Ioi.mpr (hc i)) e
    rw [e2]

/-! ## 6. The interval of a step carries no floor (a general counterexample) -/

/-- For every packet whose wave vectors all lie along one direction `n`, a displacement across `n`
leaves every phase, and so the pairing, unchanged. -/
theorem parallel_pairing_shift (P : Packet μ) (n : Space) (hk : ∀ j, ∃ κ : ℝ, P.k j = κ • n)
    (x y : Space) (hy : ⟪n, y⟫ = 0) (t : ℝ) : P.pairing (x + y) t = P.pairing x t := by
  have hph : ∀ j, P.phase (x + y) t j = P.phase x t j := by
    intro j
    obtain ⟨κ, hκ⟩ := hk j
    simp only [Packet.phase, hκ, inner_add_right, real_inner_smul_left, hy, mul_zero, add_zero]
  change ∫ j, P.share j • Packet.phasor (P.phase (x + y) t j) ∂μ =
    ∫ j, P.share j • Packet.phasor (P.phase x t j) ∂μ
  simp only [hph]

/-- Every direction of the three distance coordinates has a unit vector across it. -/
theorem exists_unit_across (n : Space) : ∃ e : Space, ⟪n, e⟫ = 0 ∧ ‖e‖ = 1 := by
  set K : Submodule ℝ Space := ℝ ∙ n with hK
  have hKle : Module.finrank ℝ K ≤ 1 := by
    have := finrank_span_le_card (R := ℝ) ({n} : Set Space)
    simpa using this
  have hsum := Submodule.finrank_add_finrank_orthogonal K
  have hdim : Module.finrank ℝ Space = 3 := by simp
  have hpos : 0 < Module.finrank ℝ Kᗮ := by omega
  have hne : Kᗮ ≠ ⊥ := by
    intro hbot
    rw [hbot, finrank_bot] at hpos
    exact lt_irrefl 0 hpos
  obtain ⟨y, hy, hy0⟩ := Submodule.exists_mem_ne_zero_of_ne_bot hne
  have hyn : ⟪n, y⟫ = 0 := Submodule.mem_orthogonal_singleton_iff_inner_right.mp hy
  refine ⟨‖y‖⁻¹ • y, ?_, ?_⟩
  · rw [real_inner_smul_right, hyn, mul_zero]
  · rw [norm_smul, norm_inv, norm_norm, inv_mul_cancel₀ (norm_ne_zero_iff.mpr hy0)]

/-- **STEP-INTERVAL (the general counterexample).** For every packet whose wave vectors all lie
along one direction (zero included) and which has a pure-time passing successor at the delay `t₀`,
and every comparison speed `c ≥ 0`: there is a passing step whose interval is zero. So no positive
floor on the interval (or on its size) holds on this class, and the interval does not decide
whether a step passes. -/
theorem zero_interval_passing (P : Packet μ) (n : Space) (hk : ∀ j, ∃ κ : ℝ, P.k j = κ • n)
    {c η t₀ : ℝ} (hc : 0 ≤ c) (h₀ : ‖P.pairing 0 t₀‖ ≤ η) :
    ∃ x : Space, (x, t₀) ∈ LeastStep.Pass P η ∧ ‖x‖ ^ 2 - c ^ 2 * t₀ ^ 2 = 0 ∧
      LeastStep.d c (x, t₀) = 2 * c * |t₀| := by
  obtain ⟨e, he, he1⟩ := exists_unit_across n
  refine ⟨(c * |t₀|) • e, ?_, ?_, ?_⟩
  · change ‖P.pairing ((c * |t₀|) • e) t₀‖ ≤ η
    have hy : ⟪n, (c * |t₀|) • e⟫ = 0 := by rw [real_inner_smul_right, he, mul_zero]
    have := parallel_pairing_shift P n hk 0 ((c * |t₀|) • e) hy t₀
    rw [zero_add] at this
    rw [this]
    exact h₀
  · rw [norm_smul, Real.norm_eq_abs, he1, mul_one, abs_mul, abs_of_nonneg hc, abs_abs, mul_pow,
      sq_abs]
    ring
  · simp only [LeastStep.d]
    rw [norm_smul, Real.norm_eq_abs, he1, mul_one, abs_mul, abs_of_nonneg hc, abs_abs]
    ring

/-! ## 7. A clock rate of any nonzero complex value keeps the products -/

/-- For every nonzero complex clock rate `f` (a place where `F = f² < 0` included, FREEZE-GEO-DEFS
C6): an energy carried by `f` times a duration carried by `1/f` is the same number (the action); the
comparison speed carried as a speed (`C·f`) times the duration carried by `1/f` is the same length
(the fourth length); and so the interval term. -/
theorem complex_clock_products (f : ℂ) (hf : f ≠ 0) (En τ C t : ℂ) :
    (f * En) * (τ / f) = En * τ ∧ (C * f) * (t / f) = C * t ∧
      (C * f) ^ 2 * (t / f) ^ 2 = C ^ 2 * t ^ 2 := by
  refine ⟨?_, ?_, ?_⟩ <;> field_simp

/-! ## 8. The carrier's factor from the integral of f · dr -/

/-- The observer of `P`'s make passing the place of the lower clock rate has the energy factor
`Γ = exp(−W/C²) ≥ 1` (BRIDGE C1, D3); its speed is `β = √(1 − Γ⁻²)` and its Doppler factor is
`Γ(1 + β) = Γ + √(Γ² − 1)`. -/
theorem carrier_doppler {Γ : ℝ} (hΓ : 1 ≤ Γ) :
    Γ ^ 2 * (1 - Real.sqrt (1 - (Γ ^ 2)⁻¹) ^ 2) = 1 ∧
      Γ * (1 + Real.sqrt (1 - (Γ ^ 2)⁻¹)) = Γ + Real.sqrt (Γ ^ 2 - 1) := by
  have hΓ0 : 0 < Γ := by linarith
  have h1 : 0 ≤ 1 - (Γ ^ 2)⁻¹ := by
    rw [sub_nonneg]
    exact inv_le_one_of_one_le₀ (by nlinarith)
  have hΓ2 : Γ ^ 2 ≠ 0 := by positivity
  constructor
  · rw [Real.sq_sqrt h1]
    field_simp
    ring
  · have e2 : Γ ^ 2 - 1 = Γ ^ 2 * (1 - (Γ ^ 2)⁻¹) := by
      field_simp
    have e : Γ * Real.sqrt (1 - (Γ ^ 2)⁻¹) = Real.sqrt (Γ ^ 2 - 1) := by
      rw [e2, Real.sqrt_mul (sq_nonneg Γ), Real.sqrt_sq hΓ0.le]
    rw [mul_add, mul_one, e]

end MinimumScale.MS.StepObs

/-! ## The axioms of every statement -/

#print axioms MinimumScale.MS.StepObs.own_step_every_observer
#print axioms MinimumScale.MS.StepObs.own_time_every_observer
#print axioms MinimumScale.MS.StepObs.retime_Q
#print axioms MinimumScale.MS.StepObs.retime_E
#print axioms MinimumScale.MS.StepObs.retime_pairing
#print axioms MinimumScale.MS.StepObs.retime_readInside
#print axioms MinimumScale.MS.StepObs.retime_floor
#print axioms MinimumScale.MS.StepObs.retime_time_floor
#print axioms MinimumScale.MS.StepObs.units_change_step
#print axioms MinimumScale.MS.StepObs.least_step_units
#print axioms MinimumScale.MS.StepObs.boost_interval
#print axioms MinimumScale.MS.StepObs.boost_inverse
#print axioms MinimumScale.MS.StepObs.boost_d_le
#print axioms MinimumScale.MS.StepObs.boost_d_ge
#print axioms MinimumScale.MS.StepObs.boost_pure_time
#print axioms MinimumScale.MS.StepObs.boost_light_along
#print axioms MinimumScale.MS.StepObs.doppler_factor
#print axioms MinimumScale.MS.StepObs.boost_phase
#print axioms MinimumScale.MS.StepObs.least_under_comparison
#print axioms MinimumScale.MS.StepObs.step_one_number_iff
#print axioms MinimumScale.MS.StepObs.durations_one_number_iff
#print axioms MinimumScale.MS.StepObs.parallel_pairing_shift
#print axioms MinimumScale.MS.StepObs.exists_unit_across
#print axioms MinimumScale.MS.StepObs.zero_interval_passing
#print axioms MinimumScale.MS.StepObs.complex_clock_products
#print axioms MinimumScale.MS.StepObs.carrier_doppler
#print axioms MinimumScale.MS.StepObs.d_boostStep
#print axioms MinimumScale.MS.StepObs.read_step_motion
#print axioms MinimumScale.MS.StepObs.pairing_boost
#print axioms MinimumScale.MS.StepObs.boostStep_back
#print axioms MinimumScale.MS.StepObs.least_step_motion
#print axioms MinimumScale.MS.StepObs.d_ge_sqrt_interval
#print axioms MinimumScale.MS.StepObs.boost_to_pure_time
#print axioms MinimumScale.MS.StepObs.boost_to_pure_space
#print axioms MinimumScale.MS.StepObs.bx_along
#print axioms MinimumScale.MS.StepObs.inner_n_bx
#print axioms MinimumScale.MS.StepObs.norm_bx_sq
#print axioms MinimumScale.MS.StepObs.beta_lt_one
#print axioms MinimumScale.MS.StepObs.one_le_gamma
