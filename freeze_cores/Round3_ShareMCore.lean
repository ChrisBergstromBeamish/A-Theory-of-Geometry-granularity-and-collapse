import MinimumScale.LeastStep
import Mathlib.Algebra.Polynomial.BigOperators
import Mathlib.Algebra.Polynomial.Roots
import Mathlib.GroupTheory.CosetCover

/-! # FREEZE-PREP-3 core `Round3_ShareMCore.lean` (statements only; every proof is `sorry`)

Proposed by FREEZE-PREP-3, Sunday 6 December 2026, for the project manager's decision (step T3).
DERIVE-SHARE-M (collapse-minimum-step a8), added by the coordinator's message after FIX-DERIVE-SHARE-M: cards SM-1 (with the check's `share_quotient_form`, C1, and `boundary_group_db`, C3), SM-2, and SM-3a (`whole_kept_per_read_velocity`, the check's C6), as corrected (section 8). SM-3b is owed (not in Lean). Source: the fixed scratch ShareM.lean (the fixed StepObs.lean, then the derivation's ShareM part, then CHECK-DERIVE-SHARE-M's).
Source file: `theory_repo/docs/collapse-minimum-step/derive/scripts_share_m/ShareM.lean`; each statement below is its text, character for character; the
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

end Boost

/-! ## 4. The least step read under a two-sided comparison (order) -/

/-! ## 5. One number for every observer: what it requires (the merge, stated exactly) -/

/-! ## 6. The interval of a step carries no floor (a general counterexample) -/

/-! ## 7. A clock rate of any nonzero complex value keeps the products -/

/-! ## 8. The carrier's factor from the integral of f · dr -/

end MinimumScale.MS.StepObs

/-! ## The axioms of every statement -/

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
  sorry

/-- **SM-1 (ii), one motion.** Where the reader's frequency reading is not zero and `γ ≠ 0`, the
reader's action of the mode (energy reading over frequency reading) is `a` exactly when the
component of `p − a·k` along the motion is zero (or the motion is none). -/
theorem share_one_motion_iff (n : E) {γ β a : ℝ} (hγ : γ ≠ 0) (k p : E) (w e : ℝ)
    (he : e = a * w) (hw' : bu n γ β k w ≠ 0) :
    bu n γ β p e / bu n γ β k w = a ↔ β * ⟪n, p - a • k⟫ = 0 := by
  sorry

/-- **Every reader at the place reads a mode inside or on the causal boundary at a positive
frequency** (`0 < w`, `‖k‖ ≤ w`: CB-INSIDE in the form `readInside_iff`). -/
theorem reader_freq_pos (n : E) (hn : ‖n‖ = 1) {γ β : ℝ} (hγ : γ ^ 2 * (1 - β ^ 2) = 1)
    (hγ0 : 0 < γ) (k : E) {w : ℝ} (hw : 0 < w) (hin : ‖k‖ ≤ w) : 0 < bu n γ β k w := by
  sorry

/-- **SM-1 (iv): CB-INSIDE is exactly what every reader at the place needs to read the mode at a
frequency that is not negative.** For `w ≥ 0`: every reader at the place (every unit direction,
every `γ`, `β` with `γ²(1 − β²) = 1`, `γ ≥ 0`) reads `bu ≥ 0` exactly when `‖k‖ ≤ w`. -/
theorem every_reader_nonneg_iff_inside (k : E) {w : ℝ} (hw : 0 ≤ w) :
    (∀ n : E, ‖n‖ = 1 → ∀ γ β : ℝ, γ ^ 2 * (1 - β ^ 2) = 1 → 0 ≤ γ → 0 ≤ bu n γ β k w) ↔
      ‖k‖ ≤ w := by
  sorry

/-- **SM-1 (iii), every motion: SHARE-M exactly on DB.** For a mode inside or on the causal
boundary with `w > 0` (so every reader's frequency reading is positive, `reader_freq_pos`): the
reader's action is `a` for every reader at the place exactly when `p = a·k` (the mode's momentum is
its action times its wave vector). -/
theorem share_every_motion_iff (k p : E) {w a e : ℝ} (hw : 0 < w) (hin : ‖k‖ ≤ w)
    (he : e = a * w) :
    (∀ n : E, ‖n‖ = 1 → ∀ γ β : ℝ, γ ^ 2 * (1 - β ^ 2) = 1 → 0 < γ →
        bu n γ β p e / bu n γ β k w = a) ↔ p = a • k := by
  sorry

/-- **DB is kept by the change at a place** (linearity of `bx`, `bu`): if the amount reading is
`a` times the wave reading, so is every moving reader's. -/
theorem db_preserved (n : E) (γ β a : ℝ) (k : E) (w : ℝ) :
    bx n γ β (a • k) (a * w) = a • bx n γ β k w ∧
      bu n γ β (a • k) (a * w) = a * bu n γ β k w := by
  sorry

end Split

/-! ## SM-2: the whole number of a complete packet is the same for every reader at the place -/

/-- **SM-2, along a segment of readers.** A reading that changes continuously along a segment of
readers and is a whole multiple of `h > 0` at every reader of it has the same value at both ends. -/
theorem whole_action_same (q : ℝ → ℝ) (hq : ContinuousOn q (Set.Icc 0 1)) {h : ℝ} (hh : 0 < h)
    (hwhole : ∀ s ∈ Set.Icc (0 : ℝ) 1, ∃ m : ℤ, q s = m * h) : q 1 = q 0 := by
  sorry

section Ball

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- **SM-2, every reader at the place.** If every reader at the place moving at a velocity `v`
below `C` relative to the platform reads the packet's action `Qr v`, continuous in `v`, and a whole
multiple of `h > 0` (A1 in every reader's units), then every reader reads the platform's value. So
every two readers at the place read the same number. -/
theorem whole_action_same_ball {C : ℝ} (Qr : E → ℝ) (hc : ContinuousOn Qr (Metric.ball 0 C))
    {h : ℝ} (hh : 0 < h) (hwhole : ∀ v ∈ Metric.ball (0 : E) C, ∃ m : ℤ, Qr v = m * h)
    (v : E) (hv : v ∈ Metric.ball (0 : E) C) : Qr v = Qr 0 := by
  sorry

end Ball

/-! ## What SHARE-M gives `least_step_motion` (a call chain; no new proof of the step) -/

variable {ι : Type*} [MeasurableSpace ι] {μ : Measure ι}

end MinimumScale.MS.StepObs.ShareM

/-! ## The axioms of every statement of DERIVE-SHARE-M -/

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
  sorry

/-- C3: a group of modes on the causal boundary sharing one read direction `U` (`k_j = w_j·U`),
each read by every reader at an energy that is not negative (`‖p_j‖ ≤ e_j`, with
`p_j = a_j·k_j + w_j·D_j`, `e_j = a_j·w_j`): if the departures add to zero, each is zero. -/
theorem boundary_group_db {ι : Type*} (s : Finset ι) (U : E) (hU : ‖U‖ = 1) (a w : ι → ℝ)
    (D : ι → E) (ha : ∀ j ∈ s, 0 ≤ a j) (hw : ∀ j ∈ s, 0 < w j)
    (hpos : ∀ j ∈ s, ‖a j • (w j • U) + w j • D j‖ ≤ a j * w j)
    (hsum : ∑ j ∈ s, D j = 0) : ∀ j ∈ s, D j = 0 := by
  sorry

end Vec

/-! ## C4 to C6: SM-3a in Lean (the derivation's by-hand step for finitely many modes) -/

section Lift

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

open Classical in
/-- C6, SM-3a (`whole_kept_per_read_velocity`, card of the derivation): for finitely many modes
(any number, any real inner-product space of places), if the whole is kept for every reader at
the place, `∑_j ⟨v, D_j⟩/(1 − ⟨v, V_j⟩/C²) = 0` for every `‖v‖ < C`, then for every read velocity
`W` the departures of the modes that share it add to zero. -/
theorem whole_kept_per_read_velocity {ι : Type*} [Fintype ι] {C : ℝ} (hC : 0 < C)
    (D V : ι → E)
    (h : ∀ v : E, ‖v‖ < C → ∑ j, ⟪v, D j⟫ / (1 - ⟪v, V j⟫ / C ^ 2) = 0) :
    ∀ W : E, ∑ j ∈ Finset.univ.filter (fun j => V j = W), D j = 0 := by
  sorry

end Lift

/-! ## C2: `least_step_motion_on_db`'s hypotheses are met at once (not empty) -/

/-! ## C7: the hypothesis sets of the derivation's statements are not empty (witnesses) -/

end MinimumScale.MS.StepObs.ShareM.Check
