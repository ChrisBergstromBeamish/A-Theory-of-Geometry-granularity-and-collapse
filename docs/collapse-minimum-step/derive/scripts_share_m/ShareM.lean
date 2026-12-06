import MinimumScale.LeastStep
import Mathlib.Algebra.Polynomial.BigOperators
import Mathlib.Algebra.Polynomial.Roots
import Mathlib.GroupTheory.CosetCover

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

/-!
# DERIVE-SHARE-M scratch (`collapse-minimum-step` a8): whether each mode carries the same action
# for observers in relative motion at a place

Appended to the fixed scratch of DERIVE-STEP-OBS (`StepObs.lean`, sha256
`0ce3b559e9b98b09c9ebfd098dfdb09206da43f857f7c81d886d898a5f374676`), so that `bx`, `bu`,
`boost_inverse`, `beta_lt_one`, `least_step_motion` are called, never restated. Compiled with
`lake -d LEAN\patterns env lean ShareM.lean`, run in this folder. Not a library file,
not built, nothing public. The math is load bearing; every docstring is narrative only (msg_993).

The class of every statement: every mode (any wave vector in any real inner-product space of places,
any frequency), every amount reading of it, every unit direction, every relative velocity below the
comparison speed, every packet over any mode measure. No body, chosen clock, value or region is
named; there is no difference between inside and outside L.

Units: a mode's wave reading is `(k, w)` with `w = ω/C`; its amount reading is `(p, e)` with
`e = E/C`, `p` its momentum; its action is `a = E/ω`, so `e = a·w`. The moving reader reads both
through the one map `bx`, `bu` (M-4's split): the wave reading by `boost_phase` (as SO-READ), the
amount reading by SR-L16's change of energy and momentum in every direction (MOM-SPLIT: IMPORT
reduced, A3-M UNTRACED). Labels of every hypothesis are in `DERIVE-SHARE-M.md`, sections 2 and 4.

Fixed after CHECK-DERIVE-SHARE-M (FIX-DERIVE-SHARE-M, 6 December 2026): no statement and no proof
of this part changed. Three Mathlib imports are added at the head, as the check's file has them,
and the check's statements are carried in after this part, every statement, proof and name
unchanged, in the namespace `MinimumScale.MS.StepObs.ShareM.Check`: C1 `share_quotient_form` (the
displayed formula of SM-1 (i)); C3 `boundary_group_db`; C4 to C6, SM-3a (`partial_fractions_zero`,
`partial_fractions_grouped`, `ker_inner_ne_top`, `whole_kept_per_read_velocity`); the witnesses
C2 (`P41`, `p41_pass`, `boosted41`, `c2_least_step_motion_on_db_nonempty`) and C7
(`c7_db_iff_rest_hyp`, `c7_whole_hyp`), which show hypothesis sets not empty and carry no result.
-/

namespace MinimumScale.MS.StepObs.ShareM

open MeasureTheory
open scoped RealInnerProductSpace

section Split

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- **SM-1 (i), the identity.** For every mode whose amount reading carries the action `a` of its
wave reading (`e = a·w`), every unit direction and every `γ`, `β`: the moving reader's energy
reading minus `a` times its frequency reading is `−γβ⟨n, p − a·k⟩`. Mathematics (the definition of
`bu`). -/
theorem share_split_identity (n : E) (γ β a : ℝ) (k p : E) (w e : ℝ) (he : e = a * w) :
    bu n γ β p e - a * bu n γ β k w = -(γ * β * ⟪n, p - a • k⟫) := by
  subst he
  simp only [bu, inner_sub_right, real_inner_smul_right]
  ring

/-- **SM-1 (ii), one motion.** Where the reader's frequency reading is not zero and `γ ≠ 0`, the
reader's action of the mode (energy reading over frequency reading) is `a` exactly when the
component of `p − a·k` along the motion is zero (or the motion is none). -/
theorem share_one_motion_iff (n : E) {γ β a : ℝ} (hγ : γ ≠ 0) (k p : E) (w e : ℝ)
    (he : e = a * w) (hw' : bu n γ β k w ≠ 0) :
    bu n γ β p e / bu n γ β k w = a ↔ β * ⟪n, p - a • k⟫ = 0 := by
  rw [div_eq_iff hw']
  have h := share_split_identity n γ β a k p w e he
  constructor
  · intro h1
    have h2 : γ * (β * ⟪n, p - a • k⟫) = 0 := by
      rw [h1, sub_self] at h
      linarith
    rcases mul_eq_zero.1 h2 with h3 | h3
    · exact absurd h3 hγ
    · exact h3
  · intro h1
    have h2 : bu n γ β p e - a * bu n γ β k w = 0 := by
      rw [h, show γ * β * ⟪n, p - a • k⟫ = γ * (β * ⟪n, p - a • k⟫) by ring, h1]
      ring
    linarith

/-- **Every reader at the place reads a mode inside or on the causal boundary at a positive
frequency** (`0 < w`, `‖k‖ ≤ w`: CB-INSIDE in the form `readInside_iff`). -/
theorem reader_freq_pos (n : E) (hn : ‖n‖ = 1) {γ β : ℝ} (hγ : γ ^ 2 * (1 - β ^ 2) = 1)
    (hγ0 : 0 < γ) (k : E) {w : ℝ} (hw : 0 < w) (hin : ‖k‖ ≤ w) : 0 < bu n γ β k w := by
  have hβ := beta_lt_one hγ
  have hnk : |⟪n, k⟫| ≤ ‖k‖ := by
    have := abs_real_inner_le_norm n k
    rwa [hn, one_mul] at this
  have hlt : |β| * ‖k‖ < w := by
    rcases (norm_nonneg k).lt_or_eq with hk | hk
    · calc |β| * ‖k‖ < ‖k‖ := mul_lt_of_lt_one_left hk hβ
        _ ≤ w := hin
    · rw [← hk, mul_zero]
      exact hw
  have hb : β * ⟪n, k⟫ < w := by
    calc β * ⟪n, k⟫ ≤ |β * ⟪n, k⟫| := le_abs_self _
      _ = |β| * |⟪n, k⟫| := abs_mul _ _
      _ ≤ |β| * ‖k‖ := mul_le_mul_of_nonneg_left hnk (abs_nonneg _)
      _ < w := hlt
  simp only [bu]
  exact mul_pos hγ0 (by linarith)

/-- **SM-1 (iv): CB-INSIDE is exactly what every reader at the place needs to read the mode at a
frequency that is not negative.** For `w ≥ 0`: every reader at the place (every unit direction,
every `γ`, `β` with `γ²(1 − β²) = 1`, `γ ≥ 0`) reads `bu ≥ 0` exactly when `‖k‖ ≤ w`. -/
theorem every_reader_nonneg_iff_inside (k : E) {w : ℝ} (hw : 0 ≤ w) :
    (∀ n : E, ‖n‖ = 1 → ∀ γ β : ℝ, γ ^ 2 * (1 - β ^ 2) = 1 → 0 ≤ γ → 0 ≤ bu n γ β k w) ↔
      ‖k‖ ≤ w := by
  constructor
  · intro h
    by_contra hlt0
    have hlt : w < ‖k‖ := not_le.mp hlt0
    have hk : 0 < ‖k‖ := lt_of_le_of_lt hw hlt
    have hn : ‖‖k‖⁻¹ • k‖ = 1 := by
      rw [norm_smul, Real.norm_eq_abs, abs_of_pos (inv_pos.mpr hk), inv_mul_cancel₀ hk.ne']
    have hnk : ⟪‖k‖⁻¹ • k, k⟫ = ‖k‖ := by
      rw [real_inner_smul_left, real_inner_self_eq_norm_sq]
      field_simp
    set β : ℝ := (w / ‖k‖ + 1) / 2 with hβdef
    have hq : w / ‖k‖ < 1 := (div_lt_one hk).mpr hlt
    have hq0 : 0 ≤ w / ‖k‖ := div_nonneg hw hk.le
    have hβ1 : β < 1 := by rw [hβdef]; linarith
    have hβ0 : 0 ≤ β := by rw [hβdef]; linarith
    have hβw : w < β * ‖k‖ := by
      have e : w = (w / ‖k‖) * ‖k‖ := by field_simp
      have : w / ‖k‖ < β := by rw [hβdef]; linarith
      calc w = (w / ‖k‖) * ‖k‖ := e
        _ < β * ‖k‖ := mul_lt_mul_of_pos_right this hk
    have hD : 0 < 1 - β ^ 2 := by nlinarith
    have hs : 0 < Real.sqrt (1 - β ^ 2) := Real.sqrt_pos.mpr hD
    have hγ : (1 / Real.sqrt (1 - β ^ 2)) ^ 2 * (1 - β ^ 2) = 1 := by
      rw [div_pow, one_pow, Real.sq_sqrt hD.le]
      field_simp
    have hγ0 : 0 ≤ 1 / Real.sqrt (1 - β ^ 2) := by positivity
    have h1 := h (‖k‖⁻¹ • k) hn (1 / Real.sqrt (1 - β ^ 2)) β hγ hγ0
    simp only [bu, hnk] at h1
    have h2 : 0 < 1 / Real.sqrt (1 - β ^ 2) := by positivity
    have h3 : 0 ≤ w - β * ‖k‖ := by
      by_contra h40
      have h4 : w - β * ‖k‖ < 0 := not_le.mp h40
      have := mul_neg_of_pos_of_neg h2 h4
      linarith
    linarith
  · intro hin n hn γ β hγ hγ0
    have hβ := beta_lt_one hγ
    have hnk : |⟪n, k⟫| ≤ ‖k‖ := by
      have := abs_real_inner_le_norm n k
      rwa [hn, one_mul] at this
    have hb : β * ⟪n, k⟫ ≤ w := by
      calc β * ⟪n, k⟫ ≤ |β * ⟪n, k⟫| := le_abs_self _
        _ = |β| * |⟪n, k⟫| := abs_mul _ _
        _ ≤ 1 * ‖k‖ := mul_le_mul hβ.le hnk (abs_nonneg _) zero_le_one
        _ = ‖k‖ := one_mul _
        _ ≤ w := hin
    simp only [bu]
    exact mul_nonneg hγ0 (by linarith)

/-- **SM-1 (iii), every motion: SHARE-M exactly on DB.** For a mode inside or on the causal
boundary with `w > 0` (so every reader's frequency reading is positive, `reader_freq_pos`): the
reader's action is `a` for every reader at the place exactly when `p = a·k` (the mode's momentum is
its action times its wave vector). -/
theorem share_every_motion_iff (k p : E) {w a e : ℝ} (hw : 0 < w) (hin : ‖k‖ ≤ w)
    (he : e = a * w) :
    (∀ n : E, ‖n‖ = 1 → ∀ γ β : ℝ, γ ^ 2 * (1 - β ^ 2) = 1 → 0 < γ →
        bu n γ β p e / bu n γ β k w = a) ↔ p = a • k := by
  constructor
  · intro h
    by_contra hne
    have hd : p - a • k ≠ 0 := sub_ne_zero.mpr hne
    have hdn : 0 < ‖p - a • k‖ := norm_pos_iff.mpr hd
    have hn : ‖‖p - a • k‖⁻¹ • (p - a • k)‖ = 1 := by
      rw [norm_smul, Real.norm_eq_abs, abs_of_pos (inv_pos.mpr hdn), inv_mul_cancel₀ hdn.ne']
    have hnd : ⟪‖p - a • k‖⁻¹ • (p - a • k), p - a • k⟫ = ‖p - a • k‖ := by
      rw [real_inner_smul_left, real_inner_self_eq_norm_sq]
      field_simp
    have h3 : (0 : ℝ) < 3 := by norm_num
    have hs3 : 0 < Real.sqrt 3 := Real.sqrt_pos.mpr h3
    have hγ : (2 / Real.sqrt 3) ^ 2 * (1 - (1 / 2 : ℝ) ^ 2) = 1 := by
      rw [div_pow, Real.sq_sqrt h3.le]
      norm_num
    have hγ0 : (0 : ℝ) < 2 / Real.sqrt 3 := by positivity
    set n := ‖p - a • k‖⁻¹ • (p - a • k) with hndef
    have h1 := h n hn (2 / Real.sqrt 3) (1 / 2) hγ hγ0
    have hw' := reader_freq_pos n hn hγ hγ0 k hw hin
    have h2 := (share_one_motion_iff n hγ0.ne' k p w e he hw'.ne').1 h1
    rw [hnd] at h2
    have : (1 / 2 : ℝ) * ‖p - a • k‖ > 0 := by positivity
    linarith
  · intro hp n hn γ β hγ hγ0
    have hw' := reader_freq_pos n hn hγ hγ0 k hw hin
    rw [share_one_motion_iff n hγ0.ne' k p w e he hw'.ne', hp, sub_self, inner_zero_right,
      mul_zero]

/-- **DB is kept by the change at a place** (linearity of `bx`, `bu`): if the amount reading is
`a` times the wave reading, so is every moving reader's. -/
theorem db_preserved (n : E) (γ β a : ℝ) (k : E) (w : ℝ) :
    bx n γ β (a • k) (a * w) = a • bx n γ β k w ∧
      bu n γ β (a • k) (a * w) = a * bu n γ β k w := by
  constructor
  · simp only [bx, real_inner_smul_right, smul_add, smul_smul]
    congr 2
    ring
  · simp only [bu, real_inner_smul_right]
    ring

/-- **The rest reader (an instance of SM-1 at the reader who reads the wave vector as zero).**
If the reader moving along `n` reads the mode's wave vector as zero (for a mode strictly inside,
`boost_to_pure_time` with `x := k`, `u := w` gives that reader), then the mode's momentum is
`(e/w)·k` exactly when that reader reads the mode's momentum as zero (MODE-REST). -/
theorem db_iff_rest_momentum_zero (n : E) (hn : ‖n‖ = 1) {γ β : ℝ}
    (hγ : γ ^ 2 * (1 - β ^ 2) = 1) (k p : E) {w e : ℝ} (hw : 0 < w) (hR : bx n γ β k w = 0) :
    p = (e / w) • k ↔ bx n γ β p e = 0 := by
  have hwne : w ≠ 0 := hw.ne'
  constructor
  · intro hp
    have hdb := (db_preserved n γ β (e / w) k w).1
    rw [div_mul_cancel₀ e hwne] at hdb
    rw [hp, hdb, hR, smul_zero]
  · intro hpR
    obtain ⟨hp1, he1⟩ := boost_inverse n hn hγ p e
    obtain ⟨hk1, hw1⟩ := boost_inverse n hn hγ k w
    rw [hpR] at hp1 he1
    rw [hR] at hk1 hw1
    generalize hER : bu n γ β p e = eR at hp1 he1
    generalize hWR : bu n γ β k w = wR at hk1 hw1
    simp only [bx, bu, inner_zero_right, mul_zero, zero_sub, zero_add, sub_zero] at hp1 he1 hk1 hw1
    have hwR : wR ≠ 0 := by
      intro h0
      rw [h0, mul_zero] at hw1
      exact hwne hw1.symm
    have hγne : γ ≠ 0 := by
      intro h0
      rw [h0, zero_mul] at hw1
      exact hwne hw1.symm
    rw [← hp1, ← hk1, ← he1, ← hw1, smul_smul]
    congr 1
    field_simp

end Split

/-! ## SM-2: the whole number of a complete packet is the same for every reader at the place -/

/-- **SM-2, along a segment of readers.** A reading that changes continuously along a segment of
readers and is a whole multiple of `h > 0` at every reader of it has the same value at both ends. -/
theorem whole_action_same (q : ℝ → ℝ) (hq : ContinuousOn q (Set.Icc 0 1)) {h : ℝ} (hh : 0 < h)
    (hwhole : ∀ s ∈ Set.Icc (0 : ℝ) 1, ∃ m : ℤ, q s = m * h) : q 1 = q 0 := by
  obtain ⟨m0, hm0⟩ := hwhole 0 ⟨le_refl _, zero_le_one⟩
  obtain ⟨m1, hm1⟩ := hwhole 1 ⟨zero_le_one, le_refl _⟩
  by_contra hne
  have hm : m0 ≠ m1 := by
    intro h'
    apply hne
    rw [hm0, hm1, h']
  have key : ∀ s ∈ Set.Icc (0 : ℝ) 1, ∀ m' : ℤ, q s ≠ ((m' : ℝ) + 1 / 2) * h := by
    intro s hs m' hqs
    obtain ⟨m, hmq⟩ := hwhole s hs
    have e1 : (m : ℝ) * h = ((m' : ℝ) + 1 / 2) * h := hmq.symm.trans hqs
    have e2 : (m : ℝ) = (m' : ℝ) + 1 / 2 := mul_right_cancel₀ hh.ne' e1
    have e3 : ((2 * m : ℤ) : ℝ) = ((2 * m' + 1 : ℤ) : ℝ) := by
      push_cast
      linarith
    have e4 : (2 * m : ℤ) = 2 * m' + 1 := by exact_mod_cast e3
    omega
  rcases lt_or_gt_of_ne hm with hlt | hgt
  · have hle : (m0 : ℝ) + 1 ≤ m1 := by exact_mod_cast hlt
    have hy : ((m0 : ℝ) + 1 / 2) * h ∈ Set.Icc (q 0) (q 1) := by
      rw [hm0, hm1]
      constructor <;> nlinarith
    obtain ⟨s, hs, hqs⟩ := intermediate_value_Icc zero_le_one hq hy
    exact key s hs m0 hqs
  · have hle : (m1 : ℝ) + 1 ≤ m0 := by exact_mod_cast hgt
    have hy : ((m1 : ℝ) + 1 / 2) * h ∈ Set.Icc (q 1) (q 0) := by
      rw [hm0, hm1]
      constructor <;> nlinarith
    obtain ⟨s, hs, hqs⟩ := intermediate_value_Icc' zero_le_one hq hy
    exact key s hs m1 hqs

section Ball

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- **SM-2, every reader at the place.** If every reader at the place moving at a velocity `v`
below `C` relative to the platform reads the packet's action `Qr v`, continuous in `v`, and a whole
multiple of `h > 0` (A1 in every reader's units), then every reader reads the platform's value. So
every two readers at the place read the same number. -/
theorem whole_action_same_ball {C : ℝ} (Qr : E → ℝ) (hc : ContinuousOn Qr (Metric.ball 0 C))
    {h : ℝ} (hh : 0 < h) (hwhole : ∀ v ∈ Metric.ball (0 : E) C, ∃ m : ℤ, Qr v = m * h)
    (v : E) (hv : v ∈ Metric.ball (0 : E) C) : Qr v = Qr 0 := by
  have hseg : ∀ s ∈ Set.Icc (0 : ℝ) 1, s • v ∈ Metric.ball (0 : E) C := by
    intro s hs
    rw [Metric.mem_ball, dist_zero_right] at hv ⊢
    rw [norm_smul, Real.norm_eq_abs, abs_of_nonneg hs.1]
    calc s * ‖v‖ ≤ 1 * ‖v‖ := mul_le_mul_of_nonneg_right hs.2 (norm_nonneg _)
      _ = ‖v‖ := one_mul _
      _ < C := hv
  have hcont : ContinuousOn (fun s : ℝ => Qr (s • v)) (Set.Icc 0 1) :=
    hc.comp (continuous_id.smul continuous_const).continuousOn (fun s hs => hseg s hs)
  have := whole_action_same (fun s => Qr (s • v)) hcont hh (fun s hs => hwhole _ (hseg s hs))
  simpa using this

/-- **SM-2, any two readers at the place.** -/
theorem whole_action_two_readers {C : ℝ} (Qr : E → ℝ) (hc : ContinuousOn Qr (Metric.ball 0 C))
    {h : ℝ} (hh : 0 < h) (hwhole : ∀ v ∈ Metric.ball (0 : E) C, ∃ m : ℤ, Qr v = m * h)
    (v₁ v₂ : E) (h₁ : v₁ ∈ Metric.ball (0 : E) C) (h₂ : v₂ ∈ Metric.ball (0 : E) C) :
    Qr v₁ = Qr v₂ := by
  rw [whole_action_same_ball Qr hc hh hwhole v₁ h₁, whole_action_same_ball Qr hc hh hwhole v₂ h₂]

end Ball

/-! ## What SHARE-M gives `least_step_motion` (a call chain; no new proof of the step) -/

variable {ι : Type*} [MeasurableSpace ι] {μ : Measure ι}

/-- Equal actions of every mode give equal shares (`Packet.Q` is the integral of the actions). -/
theorem shares_of_actions (P P' : Packet μ) (hact : ∀ j, ‖P'.b j‖ ^ 2 = ‖P.b j‖ ^ 2) :
    ∀ j, P'.share j = P.share j := by
  have hQ : P'.Q = P.Q := by
    simp only [Packet.Q, hact]
  intro j
  simp only [Packet.share, hact, hQ]

/-- **`least_step_motion` on DB, with no SHARE-M hypothesis.** For every packet whose modes meet
CB-INSIDE with positive frequency and carry DB (each mode's momentum `p j` is its action times its
wave vector), read by an observer moving at the place who reads each mode's wave through M-4's split
(`hk`, `hω`) and each mode's energy through the same split of its amount reading (`hE`, MOM-SPLIT),
every mode has the same action for both (SM-1), the shares are the same, and the least combined
steps of the two readings lie within `γ(1 + |β|)` of each other both ways. -/
theorem least_step_motion_on_db (P P' : Packet μ) {c γ β η : ℝ} (hc : 0 < c) (n : Space)
    (hn : ‖n‖ = 1) (hγ : γ ^ 2 * (1 - β ^ 2) = 1) (hγ0 : 0 < γ)
    (p : ι → Space) (hdb : ∀ j, p j = ‖P.b j‖ ^ 2 • P.k j)
    (hin : ∀ j, ‖P.k j‖ ≤ P.ω j / c) (hpos : ∀ j, 0 < P.ω j)
    (hk : ∀ j, P'.k j = bx n γ β (P.k j) (P.ω j / c))
    (hω : ∀ j, P'.ω j = c * bu n γ β (P.k j) (P.ω j / c))
    (hE : ∀ j, P'.ω j * ‖P'.b j‖ ^ 2 = c * bu n γ β (p j) (P.ω j * ‖P.b j‖ ^ 2 / c))
    {s₀ s₁ : Space × ℝ}
    (h₀ : s₀ ∈ LeastStep.Pass P η ∧ ∀ s ∈ LeastStep.Pass P η, LeastStep.d c s₀ ≤ LeastStep.d c s)
    (h₁ : s₁ ∈ LeastStep.Pass P' η ∧
      ∀ s ∈ LeastStep.Pass P' η, LeastStep.d c s₁ ≤ LeastStep.d c s) :
    LeastStep.d c s₁ ≤ γ * (1 + |β|) * LeastStep.d c s₀ ∧
      LeastStep.d c s₀ ≤ γ * (1 + |β|) * LeastStep.d c s₁ := by
  have hact : ∀ j, ‖P'.b j‖ ^ 2 = ‖P.b j‖ ^ 2 := by
    intro j
    have hwj : 0 < P.ω j / c := div_pos (hpos j) hc
    have hfp : 0 < bu n γ β (P.k j) (P.ω j / c) :=
      reader_freq_pos n hn hγ hγ0 (P.k j) hwj (hin j)
    have he : P.ω j * ‖P.b j‖ ^ 2 / c = ‖P.b j‖ ^ 2 * (P.ω j / c) := by ring
    have hid := share_split_identity n γ β (‖P.b j‖ ^ 2) (P.k j) (p j) (P.ω j / c)
      (P.ω j * ‖P.b j‖ ^ 2 / c) he
    have hzero : p j - ‖P.b j‖ ^ 2 • P.k j = 0 := by rw [hdb j, sub_self]
    rw [hzero, inner_zero_right, mul_zero, neg_zero] at hid
    have h1 : P'.ω j * ‖P'.b j‖ ^ 2 = P'.ω j * ‖P.b j‖ ^ 2 := by
      rw [hE j, hω j]
      have : bu n γ β (p j) (P.ω j * ‖P.b j‖ ^ 2 / c) =
          ‖P.b j‖ ^ 2 * bu n γ β (P.k j) (P.ω j / c) := by linarith
      rw [this]
      ring
    have hω' : P'.ω j ≠ 0 := by
      rw [hω j]
      exact (mul_pos hc hfp).ne'
    exact mul_left_cancel₀ hω' h1
  exact least_step_motion P P' hc n hn hγ hγ0.le (shares_of_actions P P' hact) hk hω h₀ h₁

end MinimumScale.MS.StepObs.ShareM

/-! ## The axioms of every statement of DERIVE-SHARE-M -/

#print axioms MinimumScale.MS.StepObs.ShareM.share_split_identity
#print axioms MinimumScale.MS.StepObs.ShareM.share_one_motion_iff
#print axioms MinimumScale.MS.StepObs.ShareM.reader_freq_pos
#print axioms MinimumScale.MS.StepObs.ShareM.every_reader_nonneg_iff_inside
#print axioms MinimumScale.MS.StepObs.ShareM.share_every_motion_iff
#print axioms MinimumScale.MS.StepObs.ShareM.db_preserved
#print axioms MinimumScale.MS.StepObs.ShareM.db_iff_rest_momentum_zero
#print axioms MinimumScale.MS.StepObs.ShareM.whole_action_same
#print axioms MinimumScale.MS.StepObs.ShareM.whole_action_same_ball
#print axioms MinimumScale.MS.StepObs.ShareM.whole_action_two_readers
#print axioms MinimumScale.MS.StepObs.ShareM.shares_of_actions
#print axioms MinimumScale.MS.StepObs.ShareM.least_step_motion_on_db

/-! # CHECK-DERIVE-SHARE-M: the checker's statements, carried in

Written by the independent check (6 December 2026) and carried into the derivation's
`ShareM.lean` by FIX-DERIVE-SHARE-M (6 December 2026), every statement, every proof and every
name unchanged. Source: `LEAN\patterns_codex2\check_share_m\CheckShareM.lean`
(sha256 `75b53608d7280a759eb046bba0bf1b39df117f9c408ae71c85ee5e0448f25ccb`), its part
`CheckAppend.lean.part` (sha256
`347272c46951e58e8bf99bdaf001f527ceb8ffe9d6ab74ef01f641798381a6c7`). Not a library file;
nothing public. Pure mathematics; the docstrings are narrative only. The witnesses C2 and C7
show hypothesis sets not empty and carry no result. -/

namespace MinimumScale.MS.StepObs.ShareM.Check

open MeasureTheory
open scoped RealInnerProductSpace

section Vec

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- C1: the derivation's displayed formula of SM-1 (i) in Lean: with `v = βC·n` and `ω = C·w`,
the reader's action minus the first reader's is `−⟨v, p − a·k⟩/(ω − ⟨v, k⟩)`, exactly. -/
theorem share_quotient_form (n : E) {γ β a C : ℝ} (hγ : γ ≠ 0) (hC : C ≠ 0) (k p : E)
    (w e : ℝ) (he : e = a * w) (hw' : w - β * ⟪n, k⟫ ≠ 0) :
    bu n γ β p e / bu n γ β k w - a =
      -⟪(β * C) • n, p - a • k⟫ / (C * w - ⟪(β * C) • n, k⟫) := by
  have h := share_split_identity n γ β a k p w e he
  have key : bu n γ β p e = a * bu n γ β k w - γ * β * ⟪n, p - a • k⟫ := by linarith
  have hb : bu n γ β k w = γ * (w - β * ⟪n, k⟫) := rfl
  have hden : C * w - β * C * ⟪n, k⟫ = C * (w - β * ⟪n, k⟫) := by ring
  rw [key, hb, real_inner_smul_left, real_inner_smul_left, hden]
  field_simp
  ring

/-- C3: a group of modes on the causal boundary sharing one read direction `U` (`k_j = w_j·U`),
each read by every reader at an energy that is not negative (`‖p_j‖ ≤ e_j`, with
`p_j = a_j·k_j + w_j·D_j`, `e_j = a_j·w_j`): if the departures add to zero, each is zero. -/
theorem boundary_group_db {ι : Type*} (s : Finset ι) (U : E) (hU : ‖U‖ = 1) (a w : ι → ℝ)
    (D : ι → E) (ha : ∀ j ∈ s, 0 ≤ a j) (hw : ∀ j ∈ s, 0 < w j)
    (hpos : ∀ j ∈ s, ‖a j • (w j • U) + w j • D j‖ ≤ a j * w j)
    (hsum : ∑ j ∈ s, D j = 0) : ∀ j ∈ s, D j = 0 := by
  have key : ∀ j ∈ s, 2 * a j * ⟪U, D j⟫ + ‖D j‖ ^ 2 ≤ 0 := by
    intro j hj
    have hwj := hw j hj
    have h1 : a j • (w j • U) + w j • D j = w j • (a j • U + D j) := by
      rw [smul_add, smul_comm (a j) (w j) U]
    have h2 : ‖a j • U + D j‖ ≤ a j := by
      have := hpos j hj
      rw [h1, norm_smul, Real.norm_eq_abs, abs_of_pos hwj] at this
      nlinarith [norm_nonneg (a j • U + D j)]
    have h3 : ‖a j • U + D j‖ ^ 2 ≤ a j ^ 2 := by
      have hn0 := norm_nonneg (a j • U + D j)
      nlinarith
    have h4 : ‖a j • U + D j‖ ^ 2 = a j ^ 2 + 2 * a j * ⟪U, D j⟫ + ‖D j‖ ^ 2 := by
      rw [norm_add_sq_real, norm_smul, Real.norm_eq_abs, hU, mul_one, sq_abs,
        real_inner_smul_left]
      ring
    linarith
  have hle : ∀ j ∈ s, ⟪U, D j⟫ ≤ 0 := by
    intro j hj
    have hk := key j hj
    have hD := sq_nonneg ‖D j‖
    rcases (ha j hj).lt_or_eq with hpos' | hzero
    · nlinarith
    · rw [← hzero] at hk
      have hD0 : ‖D j‖ = 0 := by nlinarith [norm_nonneg (D j)]
      rw [norm_eq_zero.mp hD0, inner_zero_right]
  have hsum0 : ∑ j ∈ s, ⟪U, D j⟫ = 0 := by
    rw [← inner_sum, hsum, inner_zero_right]
  have hall := (Finset.sum_eq_zero_iff_of_nonpos hle).mp hsum0
  intro j hj
  have hk := key j hj
  rw [hall j hj, mul_zero, zero_add] at hk
  have hD0 : ‖D j‖ = 0 := by nlinarith [norm_nonneg (D j)]
  exact norm_eq_zero.mp hD0

end Vec

/-! ## C4 to C6: SM-3a in Lean (the derivation's by-hand step for finitely many modes) -/

open Polynomial in
/-- C4 (distinct values): if `∑_{τ ∈ S} c τ / (1 − x·τ) = 0` for every `x` in `(0, ε)`, every
`c τ` is zero. -/
theorem partial_fractions_zero (S : Finset ℝ) (c : ℝ → ℝ) {ε : ℝ} (hε : 0 < ε)
    (h : ∀ x ∈ Set.Ioo 0 ε, ∑ τ ∈ S, c τ / (1 - x * τ) = 0) : ∀ τ ∈ S, c τ = 0 := by
  classical
  set P : ℝ[X] := ∑ τ ∈ S, Polynomial.C (c τ) * ∏ σ ∈ S.erase τ, (1 - Polynomial.C σ * X)
    with hP
  have heval : ∀ x, P.eval x = ∑ τ ∈ S, c τ * ∏ σ ∈ S.erase τ, (1 - σ * x) := by
    intro x
    simp [hP, Polynomial.eval_finsetSum, Polynomial.eval_prod]
  have hbad : (↑(S.image (fun σ => σ⁻¹)) : Set ℝ).Finite := Finset.finite_toSet _
  have hroots : Set.Infinite {x : ℝ | P.IsRoot x} := by
    refine Set.Infinite.mono ?_ ((Set.Ioo_infinite hε).sdiff hbad)
    rintro x ⟨hx, hxbad⟩
    have hne : ∀ σ ∈ S, 1 - x * σ ≠ 0 := by
      intro σ hσ h0
      apply hxbad
      have hσ0 : σ ≠ 0 := by
        intro h'
        rw [h', mul_zero, sub_zero] at h0
        exact one_ne_zero h0
      have hxs : x = σ⁻¹ := eq_inv_of_mul_eq_one_left (by linarith)
      exact Finset.mem_coe.mpr (Finset.mem_image.mpr ⟨σ, hσ, hxs.symm⟩)
    show Polynomial.eval x P = 0
    rw [heval]
    have hsum := h x hx
    have hrw : ∑ τ ∈ S, c τ * ∏ σ ∈ S.erase τ, (1 - σ * x) =
        (∏ σ ∈ S, (1 - x * σ)) * ∑ τ ∈ S, c τ / (1 - x * τ) := by
      rw [Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro τ hτ
      have hsplit := Finset.mul_prod_erase S (fun σ => 1 - x * σ) hτ
      rw [← hsplit]
      have hτne := hne τ hτ
      have hprod : ∏ σ ∈ S.erase τ, (1 - σ * x) = ∏ σ ∈ S.erase τ, (1 - x * σ) := by
        apply Finset.prod_congr rfl
        intro σ _
        ring
      rw [hprod]
      field_simp
    rw [hrw, hsum, mul_zero]
  have hP0 : P = 0 := Polynomial.eq_zero_of_infinite_isRoot P hroots
  have hnz : ∀ τ ∈ S, τ ≠ 0 → c τ = 0 := by
    intro τ hτ hτ0
    have h1 := congrArg (Polynomial.eval τ⁻¹) hP0
    rw [heval, eval_zero] at h1
    rw [Finset.sum_eq_single τ] at h1
    · rcases mul_eq_zero.mp h1 with h2 | h2
      · exact h2
      · exfalso
        obtain ⟨σ, hσ, hσ0⟩ := Finset.prod_eq_zero_iff.mp h2
        have hne : σ ≠ τ := Finset.ne_of_mem_erase hσ
        apply hne
        have : σ * τ⁻¹ = 1 := by linarith
        field_simp at this
        linarith
    · intro σ hσ hne
      apply mul_eq_zero_of_right
      apply Finset.prod_eq_zero (Finset.mem_erase.mpr ⟨fun h' => hne h'.symm, hτ⟩)
      rw [mul_inv_cancel₀ hτ0, sub_self]
    · intro h'
      exact absurd hτ h'
  intro τ hτ
  by_cases hτ0 : τ = 0
  · have h1 := congrArg (Polynomial.eval 0) hP0
    rw [heval, eval_zero] at h1
    simp only [mul_zero, sub_zero, Finset.prod_const_one, mul_one] at h1
    rw [Finset.sum_eq_single τ] at h1
    · exact h1
    · intro σ hσ hne
      apply hnz σ hσ
      rw [← hτ0]
      exact hne
    · intro h'
      exact absurd hτ h'
  · exact hnz τ hτ hτ0

/-- C5 (any family, values grouped): if `∑_j c_j / (1 − x·t_j) = 0` for every `x` in `(0, ε)`,
then for every value `τ` the `c_j` with `t_j = τ` add to zero. -/
theorem partial_fractions_grouped {ι : Type*} (s : Finset ι) (c t : ι → ℝ) {ε : ℝ}
    (hε : 0 < ε) (h : ∀ x ∈ Set.Ioo 0 ε, ∑ j ∈ s, c j / (1 - x * t j) = 0) :
    ∀ τ, ∑ j ∈ s.filter (fun j => t j = τ), c j = 0 := by
  classical
  intro τ
  have key := partial_fractions_zero (s.image t)
    (fun τ => ∑ j ∈ s.filter (fun j => t j = τ), c j) hε (by
      intro x hx
      rw [← h x hx]
      rw [← Finset.sum_fiberwise_of_maps_to (g := t) (t := s.image t)
        (fun j hj => Finset.mem_image_of_mem t hj)]
      apply Finset.sum_congr rfl
      intro τ' _
      rw [Finset.sum_div]
      apply Finset.sum_congr rfl
      intro j hj
      rw [(Finset.mem_filter.mp hj).2])
  by_cases hτ : τ ∈ s.image t
  · exact key τ hτ
  · have hempty : s.filter (fun j => t j = τ) = ∅ := by
      rw [Finset.filter_eq_empty_iff]
      intro j hj htj
      exact hτ (Finset.mem_image.mpr ⟨j, hj, htj⟩)
    rw [hempty, Finset.sum_empty]

section Lift

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

theorem ker_inner_ne_top {x : E} (hx : x ≠ 0) : LinearMap.ker (innerₛₗ ℝ x) ≠ ⊤ := by
  intro htop
  have hmem : x ∈ LinearMap.ker (innerₛₗ ℝ x) := by rw [htop]; exact Submodule.mem_top
  rw [LinearMap.mem_ker, innerₛₗ_apply_apply, real_inner_self_eq_norm_sq] at hmem
  exact hx (norm_eq_zero.mp (pow_eq_zero_iff two_ne_zero |>.mp hmem))

open Classical in
/-- C6, SM-3a (`whole_kept_per_read_velocity`, card of the derivation): for finitely many modes
(any number, any real inner-product space of places), if the whole is kept for every reader at
the place, `∑_j ⟨v, D_j⟩/(1 − ⟨v, V_j⟩/C²) = 0` for every `‖v‖ < C`, then for every read velocity
`W` the departures of the modes that share it add to zero. -/
theorem whole_kept_per_read_velocity {ι : Type*} [Fintype ι] {C : ℝ} (hC : 0 < C)
    (D V : ι → E)
    (h : ∀ v : E, ‖v‖ < C → ∑ j, ⟪v, D j⟫ / (1 - ⟪v, V j⟫ / C ^ 2) = 0) :
    ∀ W : E, ∑ j ∈ Finset.univ.filter (fun j => V j = W), D j = 0 := by
  classical
  intro W
  by_contra hG
  set G := ∑ j ∈ Finset.univ.filter (fun j => V j = W), D j with hGdef
  let p : Option ι → Submodule ℝ E := fun o =>
    match o with
    | none => LinearMap.ker (innerₛₗ ℝ G)
    | some i => if V i = W then LinearMap.ker (innerₛₗ ℝ G)
        else LinearMap.ker (innerₛₗ ℝ (V i - W))
  have hp : ∀ o, p o ≠ ⊤ := by
    intro o
    cases o with
    | none => exact ker_inner_ne_top hG
    | some i =>
      by_cases hi : V i = W
      · simp only [p, if_pos hi]
        exact ker_inner_ne_top hG
      · simp only [p, if_neg hi]
        exact ker_inner_ne_top (sub_ne_zero.mpr hi)
  have hcov : (⋃ o, ((p o : Submodule ℝ E) : Set E)) ≠ Set.univ := by
    intro hc
    obtain ⟨o, ho⟩ := Subspace.exists_eq_top_of_iUnion_eq_univ hc
    exact hp o ho
  obtain ⟨u, hu⟩ := (Set.ne_univ_iff_exists_notMem _).mp hcov
  simp only [Set.mem_iUnion, not_exists, SetLike.mem_coe] at hu
  have huG : ⟪G, u⟫ ≠ 0 := by
    intro h0
    apply hu none
    simp only [p, LinearMap.mem_ker, innerₛₗ_apply_apply]
    exact h0
  have huV : ∀ i, V i ≠ W → ⟪V i - W, u⟫ ≠ 0 := by
    intro i hi h0
    apply hu (some i)
    simp only [p, if_neg hi, LinearMap.mem_ker, innerₛₗ_apply_apply]
    exact h0
  set ε := C / (‖u‖ + 1) with hεdef
  have hu1 : 0 < ‖u‖ + 1 := by positivity
  have hε : 0 < ε := div_pos hC hu1
  have hline : ∀ x ∈ Set.Ioo 0 ε,
      ∑ j ∈ Finset.univ, (fun j => ⟪u, D j⟫) j / (1 - x * (fun j => ⟪u, V j⟫ / C ^ 2) j) = 0 := by
    intro x hx
    have hxv : ‖x • u‖ < C := by
      rw [norm_smul, Real.norm_eq_abs, abs_of_pos hx.1]
      have h1 : x * ‖u‖ ≤ ε * ‖u‖ := mul_le_mul_of_nonneg_right hx.2.le (norm_nonneg u)
      have h2 : ε * (‖u‖ + 1) = C := by rw [hεdef]; field_simp
      nlinarith
    have h0 := h (x • u) hxv
    simp only [real_inner_smul_left] at h0
    have hrw : ∑ j, x * ⟪u, D j⟫ / (1 - x * ⟪u, V j⟫ / C ^ 2) =
        x * ∑ j, ⟪u, D j⟫ / (1 - x * (⟪u, V j⟫ / C ^ 2)) := by
      rw [Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro j _
      rw [mul_div_assoc, mul_div_assoc]
    rw [hrw] at h0
    rcases mul_eq_zero.mp h0 with h1 | h1
    · exact absurd h1 hx.1.ne'
    · exact h1
  have hgr := partial_fractions_grouped Finset.univ (fun j => ⟪u, D j⟫)
    (fun j => ⟪u, V j⟫ / C ^ 2) hε hline (⟪u, W⟫ / C ^ 2)
  have hC2 : C ^ 2 ≠ 0 := by positivity
  have hfilt : Finset.univ.filter (fun j => ⟪u, V j⟫ / C ^ 2 = ⟪u, W⟫ / C ^ 2) =
      Finset.univ.filter (fun j => V j = W) := by
    ext j
    simp only [Finset.mem_filter, Finset.mem_univ, true_and]
    constructor
    · intro hj
      by_contra hne
      have heq : ⟪u, V j⟫ = ⟪u, W⟫ := (div_left_inj₀ hC2).mp hj
      apply huV j hne
      rw [inner_sub_left, real_inner_comm u (V j), real_inner_comm u W, heq, sub_self]
    · intro hj
      rw [hj]
  rw [hfilt] at hgr
  apply huG
  rw [real_inner_comm, hGdef, inner_sum]
  exact hgr

end Lift

/-! ## C2: `least_step_motion_on_db`'s hypotheses are met at once (not empty) -/

/-- MS (41)'s packet with ħ = Ω = 1 (wave vectors zero), as the check of DERIVE-STEP-OBS used. -/
noncomputable abbrev P41 : Packet (Measure.count : Measure (Fin 2)) :=
  LeastStep.ms41 1 1 zero_le_one

theorem p41_pass : ‖P41.pairing 0 (Real.pi / 2)‖ ≤ 0 := by
  have hr := LeastStep.route_not_least (ħ := 1) (Ω := 1) (c := 1) one_pos one_pos one_pos
  have h := hr.2.1
  have e : Real.pi / (2 * 1) = Real.pi / 2 := by ring
  rw [e] at h
  exact h

/-- The packet of `P41` as an observer moving at `βc` along `n` reads it (c = 1). -/
noncomputable def boosted41 (n : Space) (γ β : ℝ) (hγ0 : 0 ≤ γ) :
    Packet (Measure.count : Measure (Fin 2)) where
  b := P41.b
  k := fun j => bx n γ β (P41.k j) (P41.ω j / 1)
  ω := fun j => 1 * bu n γ β (P41.k j) (P41.ω j / 1)
  measurable_b := P41.measurable_b
  measurable_projection := fun _ => Measurable.of_discrete
  measurable_ω := Measurable.of_discrete
  nonneg_ω := fun j => by
    have hk : P41.k j = 0 := rfl
    simp only [bu, hk, inner_zero_right, mul_zero, sub_zero, div_one, one_mul]
    exact mul_nonneg hγ0 (P41.nonneg_ω j)
  action_finite := Integrable.of_finite
  energy_finite := Integrable.of_finite

/-- C2: every hypothesis of `least_step_motion_on_db` is met at once: P41 with momentum zero on
every mode (DB, since every wave vector is zero), read by the observer moving at 3/5 of c along
any unit direction (γ = 5/4). -/
theorem c2_least_step_motion_on_db_nonempty (n : Space) (hn : ‖n‖ = 1) :
    ∃ s₀ s₁ : Space × ℝ,
      (s₀ ∈ LeastStep.Pass P41 0 ∧ ∀ s ∈ LeastStep.Pass P41 0, LeastStep.d 1 s₀ ≤ LeastStep.d 1 s) ∧
      (s₁ ∈ LeastStep.Pass (boosted41 n (5/4) (3/5) (by norm_num)) 0 ∧
        ∀ s ∈ LeastStep.Pass (boosted41 n (5/4) (3/5) (by norm_num)) 0,
          LeastStep.d 1 s₁ ≤ LeastStep.d 1 s) ∧
      LeastStep.d 1 s₁ ≤ (5/4) * (1 + |(3/5 : ℝ)|) * LeastStep.d 1 s₀ ∧
      LeastStep.d 1 s₀ ≤ (5/4) * (1 + |(3/5 : ℝ)|) * LeastStep.d 1 s₁ := by
  have hγ : (5/4 : ℝ) ^ 2 * (1 - (3/5) ^ 2) = 1 := by norm_num
  have hk0 : ∀ j, P41.k j = 0 := fun j => rfl
  have hdb : ∀ j, (fun _ : Fin 2 => (0 : Space)) j = ‖P41.b j‖ ^ 2 • P41.k j := by
    intro j
    rw [hk0 j, smul_zero]
  have hin : ∀ j, ‖P41.k j‖ ≤ P41.ω j / 1 := by
    intro j
    rw [hk0 j, norm_zero, div_one]
    exact P41.nonneg_ω j
  have hpos : ∀ j, 0 < P41.ω j := by
    intro j
    fin_cases j <;> simp [P41, LeastStep.ms41]
  have hk : ∀ j, (boosted41 n (5/4) (3/5) (by norm_num)).k j =
      bx n (5/4) (3/5) (P41.k j) (P41.ω j / 1) := fun j => rfl
  have hω : ∀ j, (boosted41 n (5/4) (3/5) (by norm_num)).ω j =
      1 * bu n (5/4) (3/5) (P41.k j) (P41.ω j / 1) := fun j => rfl
  have hE : ∀ j, (boosted41 n (5/4) (3/5) (by norm_num)).ω j *
      ‖(boosted41 n (5/4) (3/5) (by norm_num)).b j‖ ^ 2 =
      1 * bu n (5/4) (3/5) ((fun _ : Fin 2 => (0 : Space)) j) (P41.ω j * ‖P41.b j‖ ^ 2 / 1) := by
    intro j
    rw [hω j]
    have hb : (boosted41 n (5/4) (3/5) (by norm_num)).b j = P41.b j := rfl
    rw [hb, hk0 j]
    simp only [bu, inner_zero_right, mul_zero, sub_zero, div_one]
    ring
  have hshare : ∀ j, (boosted41 n (5/4) (3/5) (by norm_num)).share j = P41.share j :=
    fun j => rfl
  have hP : (LeastStep.Pass P41 0).Nonempty := ⟨(0, Real.pi / 2), p41_pass⟩
  have hP' : (LeastStep.Pass (boosted41 n (5/4) (3/5) (by norm_num)) 0).Nonempty := by
    refine ⟨boostStep n (5/4) (3/5) 1 (0, Real.pi / 2), ?_⟩
    change ‖(boosted41 n (5/4) (3/5) (by norm_num)).pairing
      (boostStep n (5/4) (3/5) 1 (0, Real.pi / 2)).1
      (boostStep n (5/4) (3/5) 1 (0, Real.pi / 2)).2‖ ≤ 0
    rw [pairing_boost P41 (boosted41 n (5/4) (3/5) (by norm_num)) one_pos n hn hγ hshare hk hω]
    exact p41_pass
  obtain ⟨s₀, h₀, hm₀⟩ := LeastStep.least_step_exists P41 one_pos hP
  obtain ⟨s₁, h₁, hm₁⟩ := LeastStep.least_step_exists (boosted41 n (5/4) (3/5) (by norm_num))
    one_pos hP'
  exact ⟨s₀, s₁, ⟨h₀, hm₀⟩, ⟨h₁, hm₁⟩,
    least_step_motion_on_db P41 (boosted41 n (5/4) (3/5) (by norm_num)) one_pos n hn hγ
      (by norm_num) (fun _ => 0) hdb hin hpos hk hω hE ⟨h₀, hm₀⟩ ⟨h₁, hm₁⟩⟩

/-! ## C7: the hypothesis sets of the derivation's statements are not empty (witnesses) -/

theorem c7_db_iff_rest_hyp :
    (1 : ℝ) ^ 2 * (1 - (0 : ℝ) ^ 2) = 1 ∧ bx (EuclideanSpace.single (0 : Fin 3) (1 : ℝ)) 1 0 (0 : Space) 1 = 0 := by
  refine ⟨by norm_num, ?_⟩
  simp [bx]

theorem c7_whole_hyp : ContinuousOn (fun _ : Space => (2 : ℝ)) (Metric.ball 0 1) ∧
    ∀ v ∈ Metric.ball (0 : Space) 1, ∃ m : ℤ, (fun _ : Space => (2 : ℝ)) v = m * 1 :=
  ⟨continuousOn_const, fun _ _ => ⟨2, by norm_num⟩⟩

end MinimumScale.MS.StepObs.ShareM.Check

#print axioms MinimumScale.MS.StepObs.ShareM.Check.share_quotient_form
#print axioms MinimumScale.MS.StepObs.ShareM.Check.boundary_group_db
#print axioms MinimumScale.MS.StepObs.ShareM.Check.partial_fractions_zero
#print axioms MinimumScale.MS.StepObs.ShareM.Check.partial_fractions_grouped
#print axioms MinimumScale.MS.StepObs.ShareM.Check.ker_inner_ne_top
#print axioms MinimumScale.MS.StepObs.ShareM.Check.whole_kept_per_read_velocity
#print axioms MinimumScale.MS.StepObs.ShareM.Check.c2_least_step_motion_on_db_nonempty
#print axioms MinimumScale.MS.StepObs.ShareM.Check.c7_db_iff_rest_hyp
#print axioms MinimumScale.MS.StepObs.ShareM.Check.c7_whole_hyp
