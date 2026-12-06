import MinimumScale.LeastStep

/-! # FREEZE-PREP-3 core `Round3_StepObsCore.lean` (statements only; every proof is `sorry`)

Proposed by FREEZE-PREP-3, Sunday 6 December 2026, for the project manager's decision (step T3).
DERIVE-STEP-OBS (object-granularity 3.5, a6), cards SO-READ, SO-MERGE, SO-INTERVAL as corrected by FIX-DERIVE-STEP-OBS (section 8). Source: the fixed scratch StepObs.lean.
Source file: `LEAN/patterns_codex2/derive_step_obs/StepObs.lean`; each statement below is its text, character for character; the
definitions, `open` and `variable` lines the statements rest on are the source's. Compile with
`lake -d LEAN/patterns env lean` (no build). -/

set_option linter.unusedVariables false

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

/-- **The pairing of the same two configurations is the same number for both observers on
platforms**: `P`'s delay is `Γ` times `Q`'s (BRIDGE B2), and the shares and phases are unchanged. -/
theorem retime_pairing (P : Packet μ) {Γ : ℝ} (hΓ : 0 < Γ) (x : Space) (t : ℝ) :
    (retime P Γ hΓ).pairing x (Γ * t) = P.pairing x t := by
  sorry

/-- CB-INSIDE read with the comparison speed converted as a speed (`c/Γ`) is the same condition. -/
theorem retime_readInside (P : Packet μ) {Γ c : ℝ} (hΓ : 0 < Γ) :
    (retime P Γ hΓ).ReadInside (c / Γ) ↔ P.ReadInside c := by
  sorry

/-- **The floor is the same number**: `(1 − η)Q·(c/Γ)/(E/Γ) = (1 − η)Qc/E`. -/
theorem retime_floor (P : Packet μ) {Γ c η : ℝ} (hΓ : 0 < Γ) (hE : P.E ≠ 0) :
    (1 - η) * (retime P Γ hΓ).Q * (c / Γ) / (retime P Γ hΓ).E = (1 - η) * P.Q * c / P.E := by
  sorry

/-- **The pure-time floor is `Γ` times**: `(1 − η)Q/(E/Γ) = Γ·(1 − η)Q/E`. -/
theorem retime_time_floor (P : Packet μ) {Γ η : ℝ} (hΓ : 0 < Γ) (hE : P.E ≠ 0) :
    (1 - η) * (retime P Γ hΓ).Q / (retime P Γ hΓ).E = Γ * ((1 - η) * P.Q / P.E) := by
  sorry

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
  sorry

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
  sorry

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

/-- **The interval is the same number** (M-4's split): `−u′² + ‖x′‖² = −u² + ‖x‖²`. -/
theorem boost_interval (n : E) (hn : ‖n‖ = 1) {γ β : ℝ} (hγ : γ ^ 2 * (1 - β ^ 2) = 1)
    (x : E) (u : ℝ) :
    -(bu n γ β x u) ^ 2 + ‖bx n γ β x u‖ ^ 2 = -u ^ 2 + ‖x‖ ^ 2 := by
  sorry

/-- **The inverse**: the observer moving at `−β` relative to the moving observer reads the step as
the first observer did. -/
theorem boost_inverse (n : E) (hn : ‖n‖ = 1) {γ β : ℝ} (hγ : γ ^ 2 * (1 - β ^ 2) = 1)
    (x : E) (u : ℝ) :
    bx n γ (-β) (bx n γ β x u) (bu n γ β x u) = x ∧
      bu n γ (-β) (bx n γ β x u) (bu n γ β x u) = u := by
  sorry

/-- **The combined length, from above**: `‖x′‖ + |u′| ≤ γ(1 + |β|)(‖x‖ + |u|)`. -/
theorem boost_d_le (n : E) (hn : ‖n‖ = 1) {γ β : ℝ} (hγ : γ ^ 2 * (1 - β ^ 2) = 1)
    (hγ0 : 0 ≤ γ) (x : E) (u : ℝ) :
    ‖bx n γ β x u‖ + |bu n γ β x u| ≤ γ * (1 + |β|) * (‖x‖ + |u|) := by
  sorry

/-- **The combined length, from below**: `‖x‖ + |u| ≤ γ(1 + |β|)(‖x′‖ + |u′|)`. -/
theorem boost_d_ge (n : E) (hn : ‖n‖ = 1) {γ β : ℝ} (hγ : γ ^ 2 * (1 - β ^ 2) = 1)
    (hγ0 : 0 ≤ γ) (x : E) (u : ℝ) :
    ‖x‖ + |u| ≤ γ * (1 + |β|) * (‖bx n γ β x u‖ + |bu n γ β x u|) := by
  sorry

/-- **Sharp from above at every pure-time step**: `x = 0` gives `‖x′‖ + |u′| = γ(1 + |β|)|u|`,
and the time part `|u′| = γ|u|` (the moving clock, M-4). -/
theorem boost_pure_time (n : E) (hn : ‖n‖ = 1) {γ β : ℝ} (hγ0 : 0 ≤ γ) (u : ℝ) :
    ‖bx n γ β 0 u‖ + |bu n γ β 0 u| = γ * (1 + |β|) * (‖(0 : E)‖ + |u|) ∧
      |bu n γ β 0 u| = γ * |u| := by
  sorry

/-- **Sharp from below at every step of light along the motion** (`0 ≤ β`, `x = u·n`):
`‖x′‖ + |u′| = γ(1 − β)(‖x‖ + |u|)`, and `γ(1 − β)·γ(1 + β) = 1`. -/
theorem boost_light_along (n : E) (hn : ‖n‖ = 1) {γ β : ℝ} (hγ : γ ^ 2 * (1 - β ^ 2) = 1)
    (hγ0 : 0 ≤ γ) (hβ : 0 ≤ β) (u : ℝ) :
    ‖bx n γ β (u • n) u‖ + |bu n γ β (u • n) u| = γ * (1 - β) * (‖u • n‖ + |u|) ∧
      γ * (1 - β) * (γ * (1 + β)) = 1 := by
  sorry

/-- The Doppler factor: `γ(1 + |β|) = γ + √(γ² − 1)`, and `γ(1 + |β|)·γ(1 − |β|) = 1`. -/
theorem doppler_factor {γ β : ℝ} (hγ : γ ^ 2 * (1 - β ^ 2) = 1) (hγ0 : 0 ≤ γ) :
    γ * (1 + |β|) = γ + Real.sqrt (γ ^ 2 - 1) ∧ γ * (1 + |β|) * (γ * (1 - |β|)) = 1 := by
  sorry

/-- **The phase of every mode is the same number for both observers**: with the mode's wave vector
and frequency over the comparison speed, `(k, w)`, read by the moving observer through the same map,
`⟪k′, x′⟫ − w′u′ = ⟪k, x⟫ − w·u`. So the moving observer reads each mode at the boosted wave vector
and frequency, and every phase of every step is unchanged. -/
theorem boost_phase (n : E) (hn : ‖n‖ = 1) {γ β : ℝ} (hγ : γ ^ 2 * (1 - β ^ 2) = 1)
    (k : E) (w : ℝ) (x : E) (u : ℝ) :
    ⟪bx n γ β k w, bx n γ β x u⟫ - bu n γ β k w * bu n γ β x u = ⟪k, x⟫ - w * u := by
  sorry

omit [InnerProductSpace ℝ E] in
/-- **Every reading of a step is at least the size of its interval**:
`|‖x‖² − u²| ≤ (‖x‖ + |u|)²`, for every observer's reading `(x, u)`. -/
theorem d_ge_sqrt_interval (x : E) (u : ℝ) : |‖x‖ ^ 2 - u ^ 2| ≤ (‖x‖ + |u|) ^ 2 := by
  sorry

/-- **Attained at every step whose time part is the larger** (`‖x‖ < u`): the observer moving
along `x` at `β = ‖x‖/u` reads it as pure time, of fourth length `√(u² − ‖x‖²)`. The hypotheses
make the interval nonzero; on a step of zero interval no observer reads `√|s²| = 0`
(CHECK-DERIVE-STEP-OBS K7). -/
theorem boost_to_pure_time (x : E) (hx : x ≠ 0) {u : ℝ} (hxu : ‖x‖ < u) :
    (u / Real.sqrt (u ^ 2 - ‖x‖ ^ 2)) ^ 2 * (1 - (‖x‖ / u) ^ 2) = 1 ∧
      bx (‖x‖⁻¹ • x) (u / Real.sqrt (u ^ 2 - ‖x‖ ^ 2)) (‖x‖ / u) x u = 0 ∧
      bu (‖x‖⁻¹ • x) (u / Real.sqrt (u ^ 2 - ‖x‖ ^ 2)) (‖x‖ / u) x u =
        Real.sqrt (u ^ 2 - ‖x‖ ^ 2) := by
  sorry

/-- **Attained at every step whose distance part is the larger** (`|u| < ‖x‖`): the observer
moving along `x` at `β = u/‖x‖` reads it as pure space, of length `√(‖x‖² − u²)`. The hypothesis
makes the interval nonzero (CHECK-DERIVE-STEP-OBS K7). -/
theorem boost_to_pure_space (x : E) {u : ℝ} (hxu : |u| < ‖x‖) :
    (‖x‖ / Real.sqrt (‖x‖ ^ 2 - u ^ 2)) ^ 2 * (1 - (u / ‖x‖) ^ 2) = 1 ∧
      bu (‖x‖⁻¹ • x) (‖x‖ / Real.sqrt (‖x‖ ^ 2 - u ^ 2)) (u / ‖x‖) x u = 0 ∧
      ‖bx (‖x‖⁻¹ • x) (‖x‖ / Real.sqrt (‖x‖ ^ 2 - u ^ 2)) (u / ‖x‖) x u‖ =
        Real.sqrt (‖x‖ ^ 2 - u ^ 2) := by
  sorry

end Boost

/-! ## 4. The least step read under a two-sided comparison (order) -/

/-- If two measures of the steps of one set are within the factor `K` of each other, their least
values are within `K` of each other. Mathematics (order). -/
theorem least_under_comparison {α : Type*} (S : Set α) (d d' : α → ℝ) {K : ℝ}
    (hle : ∀ s ∈ S, d' s ≤ K * d s) (hge : ∀ s ∈ S, d s ≤ K * d' s)
    {s₀ s₁ : α} (h₀ : s₀ ∈ S ∧ ∀ s ∈ S, d s₀ ≤ d s) (h₁ : s₁ ∈ S ∧ ∀ s ∈ S, d' s₁ ≤ d' s) :
    d' s₁ ≤ K * d s₀ ∧ d s₀ ≤ K * d' s₁ := by
  sorry

/-- The step `s = (x, t)` as the observer moving at `β c` along `n` reads it, in its own distance and
time: `(x′, u′/c)` with `(x′, u′)` the map of `(x, c t)` (M-4's split). A definition. -/
noncomputable def boostStep (n : Space) (γ β c : ℝ) (s : Space × ℝ) : Space × ℝ :=
  (bx n γ β s.1 (c * s.2), bu n γ β s.1 (c * s.2) / c)

/-- **A step of one observer as an observer in relative motion reads it** (no hypothesis on any
packet): its combined length lies within the Doppler factor `γ(1 + |β|)` of the first observer's,
from above and from below. -/
theorem read_step_motion (n : Space) (hn : ‖n‖ = 1) {γ β c : ℝ} (hc : 0 < c)
    (hγ : γ ^ 2 * (1 - β ^ 2) = 1) (hγ0 : 0 ≤ γ) (s : Space × ℝ) :
    LeastStep.d c (boostStep n γ β c s) ≤ γ * (1 + |β|) * LeastStep.d c s ∧
      LeastStep.d c s ≤ γ * (1 + |β|) * LeastStep.d c (boostStep n γ β c s) := by
  sorry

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
  sorry

/-- The boosted step of the step boosted back (`−β`) is the step itself. -/
theorem boostStep_back (n : Space) (hn : ‖n‖ = 1) {γ β c : ℝ} (hc : 0 < c)
    (hγ : γ ^ 2 * (1 - β ^ 2) = 1) (s : Space × ℝ) :
    boostStep n γ β c (boostStep n γ (-β) c s) = s := by
  sorry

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
  sorry

/-! ## 5. One number for every observer: what it requires (the merge, stated exactly) -/

/-- **STEP-MERGE (combined length).** For every index type of observers, each reading a step's
length with a factor `φ i` and its time part with a factor `α i`, with one comparison speed `C`:
every observer of `D` reads every step as one number exactly when the factors agree on `D`. -/
theorem step_one_number_iff {κ : Type*} {E : Type*} [NormedAddCommGroup E]
    (α φ : κ → ℝ) {C : ℝ} (hC : 0 < C) (D : Set κ) (e : E) (he : ‖e‖ = 1) :
    (∀ i ∈ D, ∀ j ∈ D, ∀ (x : E) (t : ℝ),
        φ i * ‖x‖ + C * α i * |t| = φ j * ‖x‖ + C * α j * |t|) ↔
      ∀ i ∈ D, ∀ j ∈ D, φ i = φ j ∧ α i = α j := by
  sorry

/-! ## 6. The interval of a step carries no floor (a general counterexample) -/

/-- For every packet whose wave vectors all lie along one direction `n`, a displacement across `n`
leaves every phase, and so the pairing, unchanged. -/
theorem parallel_pairing_shift (P : Packet μ) (n : Space) (hk : ∀ j, ∃ κ : ℝ, P.k j = κ • n)
    (x y : Space) (hy : ⟪n, y⟫ = 0) (t : ℝ) : P.pairing (x + y) t = P.pairing x t := by
  sorry

/-- Every direction of the three distance coordinates has a unit vector across it. -/
theorem exists_unit_across (n : Space) : ∃ e : Space, ⟪n, e⟫ = 0 ∧ ‖e‖ = 1 := by
  sorry

/-- **STEP-INTERVAL (the general counterexample).** For every packet whose wave vectors all lie
along one direction (zero included) and which has a pure-time passing successor at the delay `t₀`,
and every comparison speed `c ≥ 0`: there is a passing step whose interval is zero. So no positive
floor on the interval (or on its size) holds on this class, and the interval does not decide
whether a step passes. -/
theorem zero_interval_passing (P : Packet μ) (n : Space) (hk : ∀ j, ∃ κ : ℝ, P.k j = κ • n)
    {c η t₀ : ℝ} (hc : 0 ≤ c) (h₀ : ‖P.pairing 0 t₀‖ ≤ η) :
    ∃ x : Space, (x, t₀) ∈ LeastStep.Pass P η ∧ ‖x‖ ^ 2 - c ^ 2 * t₀ ^ 2 = 0 ∧
      LeastStep.d c (x, t₀) = 2 * c * |t₀| := by
  sorry

/-! ## 7. A clock rate of any nonzero complex value keeps the products -/

/-! ## 8. The carrier's factor from the integral of f · dr -/

/-- The observer of `P`'s make passing the place of the lower clock rate has the energy factor
`Γ = exp(−W/C²) ≥ 1` (BRIDGE C1, D3); its speed is `β = √(1 − Γ⁻²)` and its Doppler factor is
`Γ(1 + β) = Γ + √(Γ² − 1)`. -/
theorem carrier_doppler {Γ : ℝ} (hΓ : 1 ≤ Γ) :
    Γ ^ 2 * (1 - Real.sqrt (1 - (Γ ^ 2)⁻¹) ^ 2) = 1 ∧
      Γ * (1 + Real.sqrt (1 - (Γ ^ 2)⁻¹)) = Γ + Real.sqrt (Γ ^ 2 - 1) := by
  sorry

end MinimumScale.MS.StepObs

/-! ## The axioms of every statement -/
