import Mathlib
import Proofs.General.Motion
import Proofs.General.Merge

/-! # FREEZE-PREP-3 core `Round3_MeetingClassCore.lean` (statements only; every proof is `sorry`)

Proposed by FREEZE-PREP-3, Sunday 6 December 2026, for the project manager's decision (step T3).
DERIVE-MEETING-CLASS (gr-doc11-beyond), cards A to D as corrected by FIX-DERIVE-MEETING-CLASS: the scratch statements each card's pseudo code names (no Lean statement under a card's own name is on file; the conjunction under that name is the Lean writer's). MC-5 is for still arrangements, from no bound alone (`level_where_share_rises_of_unbounded`). Source: the fixed scratch DeriveMeetingClass.lean.
Source file: `LEAN/patterns_codex2/fix_meeting_class/DeriveMeetingClass_fix_copy.lean`; each statement below is its text, character for character; the
definitions, `open` and `variable` lines the statements rest on are the source's. Compile with
`lake -d LEAN/gemini env lean` (no build). -/

set_option linter.unusedVariables false

/-!
# DERIVE-MEETING-CLASS, scratch Lean (no build)

Compiled with `lake -d LEAN\gemini env lean DeriveMeetingClass.lean`, run from the
folder `LEAN\patterns_codex2\derive_meeting_class\`. Written 6 December 2026 for
`theory_repo\docs\gr-doc11-beyond\derive\DERIVE-MEETING-CLASS.md` (item a3 of `gr-doc11-beyond`).
Not a file of the library: the names, the module and the proofs are the Lean writer's (T4).

It calls two general theorems of the Part I root:
* `Proofs.General.Motion.moving_observer_reads` (M-4): an observer moving at `u` relative to the
  platform at its place has the clock rate `f/γ` and reads every amount at `γ` times;
* `Proofs.General.Merge.own_surface_at_own_place` (F10.3): such an observer lies on or inside its
  own surface at its own place exactly when `1/γ ≤ 2ā·R/C²` (law (T) there; the area radius taken
  with no factor in its account: Document 10's P12, UNTRACED).

Everything else is mathematics on the class: every real function along an own time, every level
function of the clock surfaces, every arrangement. No body, centre, number of bodies, shape, chosen
clock or region named by `L` enters a general statement; there is no difference between inside and
outside `L`. The one instance (`shell_meeting_instance`) is marked as such.

Fixed 6 December 2026 by FIX-DERIVE-MEETING-CLASS, after CHECK-DERIVE-MEETING-CLASS: two docstrings
corrected (`own_surface_met_at_a_place`, `class_W`), and the checker's two statements carried word for
word, with their proofs, from
`LEAN\patterns_codex2\check_meeting_class\CheckMeetingClass.lean`, in the namespace
`CheckMeetingClass` at the end: `level_where_share_rises_of_unbounded` (MC-5 from "no bound" alone)
and `own_surface_met_at_a_place_neg` (MC-4's second sign case). The state before the fix is
`DeriveMeetingClass.lean.before_fix` beside this file.
-/

open Filter Topology

namespace DeriveMeetingClass

open Proofs.KnownFalse.HiddenStaticConstant
open Proofs.General.CausalBoundary
open Proofs.General.Motion

/-! ## MC-1. The condition at the object's own place (calls F10.3 and M-4) -/

/-- **MC-2, the level form.** With `u = 2G·𝓜_in/C² > 0` and `R > 0`, put `ε = f²·R/u` (a value of
the clock surface alone). Then `f²·R ≤ e·u ↔ ε ≤ e`, `f²·R = e·u ↔ ε = e`, and
`f²·R − e·u = u·(ε − e)`; with `e ≥ f` (that is `γ ≥ 1`) and `f·R ≤ u` (the observer on the
platform there on or inside its own surface), `ε ≤ e`. -/
theorem level_form (f R u e : ℝ) (hu : 0 < u) :
    (f ^ 2 * R ≤ e * u ↔ f ^ 2 * R / u ≤ e) ∧ (f ^ 2 * R = e * u ↔ f ^ 2 * R / u = e) ∧
      f ^ 2 * R - e * u = u * (f ^ 2 * R / u - e) ∧
      (0 ≤ f → f ≤ e → f * R ≤ u → f ^ 2 * R / u ≤ e) := by
  sorry

/-! ## MC-3. The meeting at a finite own time: the earliest own time, and equality -/

/-- **MC-3 (i), every function along the own time, no continuity.** If `D τ₀ > 0` and
`D τ₁ ≤ 0` with `τ₀ ≤ τ₁`, there is a passage time `τs ∈ [τ₀, τ₁]` (finite) before which `D > 0`
at every own time, and with own times in `[τs, τ₁]` arbitrarily close to it where `D ≤ 0`. -/
theorem passage_time {D : ℝ → ℝ} {τ₀ τ₁ : ℝ} (h01 : τ₀ ≤ τ₁) (h1 : D τ₁ ≤ 0) :
    ∃ τs ∈ Set.Icc τ₀ τ₁, (∀ τ ∈ Set.Ico τ₀ τs, 0 < D τ) ∧
      ∀ δ > 0, ∃ τ ∈ Set.Icc τs τ₁, τ < τs + δ ∧ D τ ≤ 0 := by
  sorry

/-- **MC-3 (ii), with continuity: the meeting.** If `D` is continuous on `[τ₀, τ₁]`, `D τ₀ > 0`
and `D τ₁ ≤ 0`, there is an own time `τs ∈ (τ₀, τ₁]` with `D τs = 0`, and `D > 0` at every own
time of `[τ₀, τs)`: the object meets its own surface at a finite own time, and is outside it
before. -/
theorem meets_at_finite_own_time {D : ℝ → ℝ} {τ₀ τ₁ : ℝ} (h01 : τ₀ ≤ τ₁)
    (hD : ContinuousOn D (Set.Icc τ₀ τ₁)) (h0 : 0 < D τ₀) (h1 : D τ₁ ≤ 0) :
    ∃ τs ∈ Set.Ioc τ₀ τ₁, D τs = 0 ∧ ∀ τ ∈ Set.Ico τ₀ τs, 0 < D τ := by
  sorry

/-! ## MC-4. A crossing at a place, from the sign of a derivative -/

/-- **MC-4 (b), the speed.** At a clock surface of clock rate `c > 0` whose level value of the share
`ε` exceeds `c`, the object with energy factor `e = ε` moves at `γ = ε/c > 1` relative to the
platform there, with the speed squared `C²(1 − 1/γ²)`, positive and below `C²`; and it is on its
own surface there (`ε = e`). -/
theorem critical_motion (c ε C : ℝ) (hc : 0 < c) (hεc : c < ε) (hC : 0 < C) :
    1 < ε / c ∧ (ε / c) * c = ε ∧ 0 < C ^ 2 * (1 - 1 / (ε / c) ^ 2) ∧
      C ^ 2 * (1 - 1 / (ε / c) ^ 2) < C ^ 2 := by
  sorry

/-- **MC-4 (c), the crossing at a place, composed.** For every level share `ε` with the derivative
`ε' > 0` at the level `c`, and every path whose clock rate `F(τ) = f(x(τ))` equals `c` at the own
time `0` and has the derivative `F' < 0` there (moving toward lower clock rates): with `e = ε c`,
`ε(F τ) > e` (outside its own surface) at every own time close enough before `0`, and `ε(F τ) < e`
(inside) at every own time close enough after it. With `ε' < 0` and `F' > 0` the same holds:
`CheckMeetingClass.own_surface_met_at_a_place_neg` below (the checker's, carried word for word). -/
theorem own_surface_met_at_a_place {ε F : ℝ → ℝ} {c ε' F' : ℝ}
    (hε : HasDerivAt ε ε' c) (hF : HasDerivAt F F' 0) (hF0 : F 0 = c)
    (hε' : 0 < ε') (hF' : F' < 0) :
    (∀ᶠ τ in 𝓝[<] (0 : ℝ), ε c < ε (F τ)) ∧ (∀ᶠ τ in 𝓝[>] (0 : ℝ), ε (F τ) < ε c) := by
  sorry

/-! ## MC-5. A level where the share rises, in every arrangement every part of which is still whose
clock surfaces toward infinite distance have an area radius without bound (H-INF). The checker's
`CheckMeetingClass.level_where_share_rises_of_unbounded` below asks less than this statement: no
upper bound and one level with `ε > 1`, in place of a limit and `ε > 1` on the whole band. -/

/-! ## MC-6. Every object that reaches a place where the platform observer is on or inside its own
surface meets its own surface first; in particular before `Z` -/

/-- **MC-6.** Along an own time, with `F = f²` the square of the clock rate at the object's place,
`K = u/R` (the share of the amount inside over the area radius of the clock surface through it),
and `E = γ·f` (in any motion; on a free path of a still arrangement the constant `e`): if it starts
outside its own surface (`E τ₀·K τ₀ < F τ₀`), `F − E·K` is continuous on `[τ₀, τ₁]`, and at `τ₁`
the platform observer at its place is on or inside its own surface (`f ≤ K`) with `f ≤ E`
(`γ ≥ 1`), then it meets its own surface at a finite own time `τs ∈ (τ₀, τ₁]`, where `F = E·K`,
outside it before. -/
theorem meets_before_platforms_inside {f K E : ℝ → ℝ} {τ₀ τ₁ : ℝ} (h01 : τ₀ ≤ τ₁)
    (hcont : ContinuousOn (fun τ => f τ ^ 2 - E τ * K τ) (Set.Icc τ₀ τ₁))
    (hstart : E τ₀ * K τ₀ < f τ₀ ^ 2)
    (hf1 : 0 ≤ f τ₁) (hfK : f τ₁ ≤ K τ₁) (hfE : f τ₁ ≤ E τ₁) :
    ∃ τs ∈ Set.Ioc τ₀ τ₁, f τs ^ 2 = E τs * K τs ∧
      ∀ τ ∈ Set.Ico τ₀ τs, E τ * K τ < f τ ^ 2 := by
  sorry

/-- **MC-6, the form at `Z`, in any motion.** If, as the own time tends to `τZ` from below, the
clock rate at the object's place tends to `0` (the object reaches `Z`) while `K` stays at least
`k₀ > 0` (a positive amount inside the clock surfaces there), `f > 0` before `τZ` (the platforms'
side), `f ≤ E` (`γ ≥ 1`), and the object starts outside its own surface at `τ₀ < τZ` with
`F − E·K` continuous on `[τ₀, τZ)`: it meets its own surface at a finite own time `τs ∈ (τ₀, τZ)`,
at a place where `f > 0`: before `Z`, with no hypothesis past `Z`. -/
theorem meets_before_zero {f K E : ℝ → ℝ} {k₀ τ₀ τZ : ℝ} (hk₀ : 0 < k₀) (h0Z : τ₀ < τZ)
    (hcont : ContinuousOn (fun τ => f τ ^ 2 - E τ * K τ) (Set.Ico τ₀ τZ))
    (hK : ∀ τ ∈ Set.Ico τ₀ τZ, k₀ ≤ K τ)
    (hfZ : Tendsto f (𝓝[<] τZ) (𝓝 0)) (hfpos : ∀ τ ∈ Set.Ico τ₀ τZ, 0 < f τ)
    (hfE : ∀ τ ∈ Set.Ico τ₀ τZ, f τ ≤ E τ)
    (hstart : E τ₀ * K τ₀ < f τ₀ ^ 2) :
    ∃ τs ∈ Set.Ioo τ₀ τZ, f τs ^ 2 = E τs * K τs ∧ 0 < f τs ∧
      ∀ τ ∈ Set.Ico τ₀ τs, E τ * K τ < f τ ^ 2 := by
  sorry

/-! ## MC-7. Where an object never meets its own surface -/

/-- **MC-7 (i), the confinement.** A free object with energy factor `e` moves at `γ = e/f ≥ 1`
relative to the platforms, so `f ≤ e` at every place of its path (`f > 0`). -/
theorem confined (e f : ℝ) (hf : 0 < f) (hγ : 1 ≤ e / f) : f ≤ e := by
  sorry

/-- **MC-7 (ii), the class where it never meets.** For every type `P` of places, every clock rate
`f`, every level share `ε` (a value of each clock surface), every `e`, and every path `x`: if
`ε > e` at every place with `f ≤ e`, and the path keeps `f ≤ e`, then `ε > e` at every own time: the
object is outside its own surface at every own time and never meets it. -/
theorem never_meets {P : Type*} (f ε : P → ℝ) (e : ℝ) (hW : ∀ y, f y ≤ e → e < ε y)
    (x : ℝ → P) (hconf : ∀ τ, f (x τ) ≤ e) : ∀ τ, e < ε (x τ) := by
  sorry

/-- **MC-7 (iii), the class W.** If on a clock surface `k = u/R` is below `f²` (equivalently, with
law (T), `2ā·R/C² < f`), every object with energy factor `e ≤ 1` there is outside its own
surface: `e·k < f²`. So in an arrangement in which this holds on every clock surface, no object
with `e ≤ 1` ever meets its own surface; among them every object let go with no speed relative to
the platform at a place where `f ≤ 1` (`e = f` there). (Fix 8: the words "no bound object" are
removed; bound free paths with `e > 1` exist in arrangements outside this class.) -/
theorem class_W (e f k : ℝ) (he : e ≤ 1) (hk : 0 ≤ k) (hW : k < f ^ 2) :
    e * k < f ^ 2 := by
  sorry

/-! ## The instance (WORKED EXAMPLE I, item I.7) -/

end DeriveMeetingClass

/-! ## The checker's two statements (CHECK-DERIVE-MEETING-CLASS), carried word for word, with their
proofs, from `LEAN\patterns_codex2\check_meeting_class\CheckMeetingClass.lean` -/

namespace CheckMeetingClass

open DeriveMeetingClass

/-! ### Check (a): MC-5 needs only that the share has no bound (H-INF as worded), not a limit -/

/-- If `ε` is differentiable on `[c₀, 1)`, `ε c₀ > 1`, and `ε` has no upper bound on `[c₀, 1)`,
there is a level `c ∈ (c₀, 1)` with `ε' c > 0` and `c < ε c`. (The scratch Lean asks
`Tendsto ε (𝓝[<] 1) atTop` and `1 < ε` on the whole band; this asks less.) -/
theorem level_where_share_rises_of_unbounded {ε : ℝ → ℝ} {c₀ : ℝ} (hc₀ : c₀ < 1)
    (hd : ∀ c ∈ Set.Ico c₀ 1, DifferentiableAt ℝ ε c) (h1 : 1 < ε c₀)
    (hub : ∀ B : ℝ, ∃ c ∈ Set.Ico c₀ 1, B < ε c) :
    ∃ c ∈ Set.Ioo c₀ 1, 0 < deriv ε c ∧ c < ε c := by
  sorry

/-! ### Check (b): MC-4's second sign case (ε' < 0, F' > 0), which the scratch docstring states -/

theorem own_surface_met_at_a_place_neg {ε F : ℝ → ℝ} {c ε' F' : ℝ}
    (hε : HasDerivAt ε ε' c) (hF : HasDerivAt F F' 0) (hF0 : F 0 = c)
    (hε' : ε' < 0) (hF' : 0 < F') :
    (∀ᶠ τ in 𝓝[<] (0 : ℝ), ε c < ε (F τ)) ∧ (∀ᶠ τ in 𝓝[>] (0 : ℝ), ε (F τ) < ε c) := by
  sorry

end CheckMeetingClass

/-! ## The axioms of every statement -/
