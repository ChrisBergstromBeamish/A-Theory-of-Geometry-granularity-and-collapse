import Proofs.Instances.RealSystems

/-! # FREEZE-PREP-3 core `Round3_RbSlopeCore.lean` (statements only; every proof is `sorry`)

Proposed by FREEZE-PREP-3, Sunday 6 December 2026, for the project manager's decision (step T3).
DERIVE-RB-SLOPE (gr-doc12-real-systems), card c7, parts 1 and 2 (Part I instances: Mercury and Cassini, the worked example already on the author's list). Source: the fixed scratch RbSlope.lean (compiled copy RbSlopeFix.lean).
Source file: `LEAN/patterns_codex2/fix_rb_slope/RbSlopeFix.lean`; each statement below is its text, character for character; the
definitions, `open` and `variable` lines the statements rest on are the source's. Compile with
`lake -d LEAN/gemini env lean` (no build). -/

set_option linter.unusedVariables false

/-!
# DERIVE-RB-SLOPE: scratch Lean for card c7 (Document 12, 3.5 (iv′): R-b for every slope)

SCRATCH, not a library file (`TR\docs\gr-doc12-real-systems\derive\DERIVE-RB-SLOPE.md`, section 7).
Compiled with `lake -d LEAN/gemini env lean` (the Part I root, which holds the
published `Proofs/General/RulersAll.lean` and `Proofs/Instances/RealSystems.lean` of tag
`gr-site-v2.24.0`, built); the file lives in `LEAN\patterns_codex2\derive_rb_slope\`.
No `lake build`; nothing written in the library roots.

Part G (general, mathematics of functions on an interval, every slope, every bound, every orbit):
* `slope_lt_of_rulers_pos`, `slope_lt_of_rulers_gt`: a rulers positive at `u` (above `u` at `u`) with
  `|k(u)| ≤ K` has `g·u < 1 + K·u²` (`g·u < 1 − u + K·u²`).
* `family_turn_ge_linear`: for every `g ≥ 0` and `0 < a < p` with `1 − g·p > 0` and `Π₀,lo > 0`,
  the family member's turn per revolution is at least `π·g·(a + p)`.
* `orbit_turn_ge_linear_sub_RM`: for every rulers `1 − g·u + u²·k(u)` with `g ≥ 0` and `|k| ≤ K`
  across the orbit, under the four conditions of `orbit_turn_remainder_bound`, the turn per
  revolution is at least `π·g·(a + p) − R_M`.

Part I (instance: Mercury and Cassini, the sources' printed digits as exact rationals; `C` through
`hm`, as in `mercury_cassini_every_bounded_rulers`):
* `mercury_alone_steep_slopes`: for every slope `g ∈ [753780, 753782]` and every `k` with
  `|k| ≤ K ≤ 2.25 × 10⁵` across Mercury's orbit, Mercury's miss is at least `7 × 10⁹` standard
  uncertainties.
* `mercury_cassini_rb_outside_class` (card c7, part 1): the reading R-b, for every slope OUTSIDE the
  class of the published statement (`1 ≤ |g|·u* + K·u*² + u*`) and every `k` with `|k| ≤ K` on
  `(0, u*]` and `Y(u*) > 0`: the larger of the two misses is at least 65000 (no NUMERICAL hypothesis).
* `mercury_cassini_every_bounded_rulers_every_slope` (card c7, part 2): the R-b conjunct of the
  published statement with its class condition replaced by `Y(u*) > 0`, every slope; it calls the
  published statement and inherits its four NUMERICAL hypotheses (card c1 discharges them).
-/

open Real MeasureTheory Set Filter Topology
open Proofs.General.RulersAll Proofs.Instances.RealSystems

namespace DeriveRbSlope

/-! ## Part G -/

/-! ## Part I -/

/-- **Card c7, part 1: the reading R-b for every slope outside the published class.** Instance of
`light_turn_bound_slope_le_minus_one` (`Proofs/General/RulersAll.lean`; slopes `g ≤ −1`), of
`slope_lt_of_rulers_pos` and `orbit_turn_ge_linear_sub_RM` (this file; slopes `g > −1`). For every
`0 ≤ K ≤ 2.25 × 10⁵`, every slope `g` with `1 ≤ |g|·u* + K·u*² + u*` (the class condition of
`mercury_cassini_every_bounded_rulers` fails), every measurable `k` with `|k| ≤ K` on `(0, u*]`
whose rulers is positive at `u*`, and every `γ_P` read at the rays (R-b, `RallReadingB`): the larger
of Mercury's miss and Cassini's miss is at least 65000 standard uncertainties. For `g ≤ −1` it is
Cassini's (as in the published proof); for `g > −1` the slope lies in `[753780, 753782]` and it is
Mercury's alone, at least `7 × 10⁹`. No NUMERICAL hypothesis. A SPECIFIC case (one round still
arrangement); there is no difference between inside and outside L. -/
theorem mercury_cassini_rb_outside_class (C : ℝ) (hC : 0 < C)
    (hm : 1476625 / 1000 ≤ rallM C ∧ rallM C ≤ 14766251 / 10000) :
    ∀ K g γP : ℝ, ∀ k : ℝ → ℝ, 0 ≤ K → K ≤ 225000 → Measurable k →
      (∀ u ∈ Ioc 0 (rallUs C), |k u| ≤ K) → 0 < rulersY g k (rallUs C) →
      1 ≤ |g| * rallUs C + K * rallUs C ^ 2 + rallUs C → RallReadingB g k (rallUs C) γP →
      65000 ≤ max (rallMercuryMiss (rallMercury C g k)) (rallCassiniMiss γP) := by
  sorry

/-- **Card c7, part 2: R-b for every slope.** Instance of the statements named in
`mercury_cassini_every_bounded_rulers` and in `mercury_cassini_rb_outside_class`. The R-b conjunct of
`mercury_cassini_every_bounded_rulers` with its class condition `|g|·u* + K·u*² + u* < 1` replaced by
`Y(u*) > 0` (the rulers positive at the rays' bound, which every rulers of the class is): for every
slope `g`. It calls the published statement for the slopes inside its class and so inherits its four
NUMERICAL hypotheses (card c1 discharges them); outside the class it uses part 1, which has none.
Two of the four, `hΘa1` and `hΘa2`, serve only the R-a conjunct, which this statement does not state;
it carries them because it calls the published statement whole (CHECK-DERIVE-RB-SLOPE, section 9). -/
theorem mercury_cassini_every_bounded_rulers_every_slope (C : ℝ) (hC : 0 < C)
    (hm : 1476625 / 1000 ≤ rallM C ∧ rallM C ≤ 14766251 / 10000)
    (hΘb1 : ∀ g ∈ Ioc (-1) (108264528669595650491 / 10 ^ 20),
      rallFamily C g ≤ 375933319003860761908436051301 / 10 ^ 28)
    (hΘb2 : ∀ g ∈ Ioc (-1) (1298704007814641556544 / 10 ^ 21),
      rallFamily C g ≤ 422365105268348649335303518259 / 10 ^ 28)
    (hΘa1 : ∀ g ∈ Ioc (-1) (1082614029213489069415 / 10 ^ 21),
      rallFamily C g ≤ 375926601659963507082174664307 / 10 ^ 28)
    (hΘa2 : ∀ g ∈ Ioc (-1) (1000141642311355994727 / 10 ^ 21),
      rallFamily C g ≤ 358202993129357043507522682328 / 10 ^ 28) :
    ∀ K g γP : ℝ, ∀ k : ℝ → ℝ, 0 ≤ K → Measurable k → (∀ u ∈ Ioc 0 (rallUs C), |k u| ≤ K) →
      0 < rulersY g k (rallUs C) → RallReadingB g k (rallUs C) γP →
      (K ≤ 204 / 10 → 3591 ≤ max (rallMercuryMiss (rallMercury C g k)) (rallCassiniMiss γP)) ∧
      (K ≤ 225000 → 5 ≤ max (rallMercuryMiss (rallMercury C g k)) (rallCassiniMiss γP)) := by
  sorry

end DeriveRbSlope

/-! ## Carried from CHECK-DERIVE-RB-SLOPE (FIX-DERIVE-RB-SLOPE, 6 December 2026)

The checker's statements, carried under their own names from
`LEAN\patterns_codex2\check_rb_slope\RbSlopeCheck2.lean` (namespace `CheckRbSlope`;
`TR\docs\gr-doc12-real-systems\reviews\CHECK-DERIVE-RB-SLOPE.md`, section 5). They show that rulers of
the class exist below `γ_e` and that none exists from `γ_e` on. Statements unchanged; two changes in the
proofs only, for the linter: the unused hypothesis `ht0` is written `_ht0`, and `push_neg` is written
`push Not`, as elsewhere in this file. The checker's `#check` lines are not carried: they print the
statements and prove nothing. -/

namespace CheckRbSlope
open Proofs.General.RulersAll Proofs.Instances.RealSystems DeriveRbSlope

end CheckRbSlope
