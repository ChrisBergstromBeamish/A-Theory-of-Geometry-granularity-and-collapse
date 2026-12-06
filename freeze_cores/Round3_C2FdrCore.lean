import Mathlib

/-! # FREEZE-PREP-3 core `Round3_C2FdrCore.lean` (statements only; every proof is `sorry`)

Proposed by FREEZE-PREP-3, Sunday 6 December 2026, for the project manager's decision (step T3).
DERIVE-C2-FDR (object-collapse 3.8), cards OC-1e and OC-1d (i), (ii), as corrected by FIX-DERIVE-C2-FDR (correction 18). Source: the fixed scratch DeriveC2Fdr.lean.
Source file: `LEAN/patterns_codex2/fix_c2_fdr/DeriveC2Fdr.lean`; each statement below is its text, character for character; the
definitions, `open` and `variable` lines the statements rest on are the source's. Compile with
`lake -d LEAN/patterns_codex2 env lean` (no build). -/

set_option linter.unusedVariables false

/-!
# DERIVE-C2-FDR, scratch, as corrected after CHECK-DERIVE-C2-FDR (no build; `lake env lean` only)

Written by DERIVE-C2-FDR, 6 December 2026; corrected by FIX-DERIVE-C2-FDR, 6 December 2026 (the
file before the fix: `DeriveC2Fdr.lean.before_fix`). Nothing here is frozen; no Lean root is
changed.

* `CheckC2Fdr.levelset_interior_forces_same_density`, `CheckC2Fdr.no_interior_of_change`,
  `CheckC2Fdr.member_with_change`: CHECK-DERIVE-C2-FDR's three statements, carried in word for word
  from `theory_repo\docs\object-collapse\reviews\CHECK-DERIVE-C2-FDR_work\CheckC2Fdr.lean`
  (statements and proofs unchanged).
* `fdr_change`: the change of the integral of f · dr between two places is `C²` times the
  difference of `δ = ln f⁺ − ln f⁻` at them (the bridge's form `C² ln(f_Q/f_P)`).
* `oc1_core`: OC-1 (the odds `p w / Σ p w` are the same at every option exactly when
  `w' i w j = w' j w i` for every two occupied options), proved from the formula of the odds.
* `odds_unchanged_iff_reach_const`: instance of `oc1_core` with `w = 1/f`: the odds are unchanged
  exactly when `δ` takes one value at every occupied option.
* `reach_reciprocity` (OC-1e): for every complete amount `M` with two continuous derivatives on any
  real normed space of arrangements, the change of the clock `f = DM` in the direction `e` between
  the arrangements `a` and `a + v` is the integral, along the segment of arrangements, of the
  response, in the direction `e`, of `DM(·)[v]` (the change's own content); the symmetry of the
  second derivative (RC-1, `clock_response_symmetric`, on file) carries it.
* `reach_levelset_continuation` (OC-1d (i), the continuation step, no totals): law (T) off a
  closed set `Z` with empty interior; SCALE as ONE constant `K` on the interior of a level set off
  `Z`; real-analytic read densities: an interior point of the level set gives `ρ̃⁻ = K ρ̃⁺` at every
  place.
* `reach_levelset_no_interior` (OC-1d (ii), with the totals): the statement of CHECK-DERIVE-C2-FDR's
  `levelset_interior_forces_same_density`, proved by applying (i): the read density is the same at
  every place.
* `reach_no_interior_of_change`: its corollary (the statement of the check's
  `no_interior_of_change`).
* `reach_levelset_no_interior_placewise`: the place-by-place form (`ρ̃ = f e`), with `Z` and one
  constant `K`: `c e⁻ = K e⁺` at every place (with `K = c`, exponent 1, `e⁻ = e⁺`).
-/

set_option linter.unusedVariables false

/-! ## CHECK-DERIVE-C2-FDR's statements, carried in word for word (`CheckC2Fdr.lean`) -/

namespace CheckC2Fdr

open Set Filter Topology MeasureTheory

end CheckC2Fdr

/-! ## DERIVE-C2-FDR, as corrected -/

namespace DeriveC2Fdr

open Finset Set Filter Topology MeasureTheory

/-! ### FDR-1: the reach in f · dr -/

/-! ### FDR-2: the reciprocity of the reach (OC-1e, unchanged) -/

/-- **FDR-2, the core (OC-1e).** For every complete amount `M` with two continuous derivatives on
a real normed space of arrangements (the card's class: the whole space; the text needs them on a
neighbourhood of the segment only), every arrangement `a`, every change `v` and every direction `e`
(a probe): the change of the clock `DM(·)[e]` from `a` to `a + v` is the integral along the
segment of arrangements (a label `t`, not a time) of the response, in the direction `e`, of the
change's own content `DM(·)[v]`. No rods enter. -/
theorem reach_reciprocity {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]
    (M : V → ℝ) (hM : ContDiff ℝ 2 M) (a v e : V) :
    fderiv ℝ M (a + v) e - fderiv ℝ M a e =
      ∫ t in (0:ℝ)..1, fderiv ℝ (fun b => fderiv ℝ M b v) (a + t • v) e := by
  sorry

/-! ### FDR-3: no level set of the change with an interior point (OC-1d, as corrected) -/

/-- **OC-1d (i), the continuation step** (no totals). `Z`: a closed set with empty interior, where
law (T) has no value; law (T) before and after off `Z` (`Lm`, `Lp` its left sides); SCALE at the
level set's factor `c`: on the interior of `{f⁻ = c f⁺}` off `Z`, law (T)'s left side before is
ONE constant `K` times the one after; the read densities are real-analytic. Then an interior point
of the level set gives `ρ̃⁻ = K ρ̃⁺` at every place. Readings (section 6 of DERIVE-C2-FDR):
`K = c²` on D0-R (OC-1c's step (a) is this instance, Lop the grid's Laplacian of `f²`); `K = c` on
the rods joined from a reference carried with the region and on the curvature readings, and on
R4's line for a collapse round on both sides; `K = c²/c_P` on the rods joined from one reference
not carried (CHECK-DERIVE-C2-FDR (D3)). -/
theorem reach_levelset_continuation {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    {fm fp ρm ρp Lm Lp : E → ℝ} {κ : ℝ} (hκ : κ ≠ 0) {Z : Set E} (hZc : IsClosed Z)
    (hZi : interior Z = ∅)
    (hTm : ∀ y, y ∉ Z → Lm y = κ * ρm y) (hTp : ∀ y, y ∉ Z → Lp y = κ * ρp y)
    (ham : AnalyticOnNhd ℝ ρm univ) (hap : AnalyticOnNhd ℝ ρp univ)
    {c K : ℝ} (hScale : EqOn Lm (fun y => K * Lp y) (interior {y | fm y = c * fp y} ∩ Zᶜ))
    (hint : (interior {y | fm y = c * fp y}).Nonempty) :
    ∀ y, ρm y = K * ρp y := by
  sorry

/-- **OC-1d (ii), with the totals** (A3.1 with the totals of law (T)). SCALE in the form of
CHECK-DERIVE-C2-FDR: on every open set off `Z` where `f⁻ = c f⁺`, law (T)'s left side before is one
constant times the one after (any constant; a power of `c` is the instance for the readings of
section 6). An interior point of a level set of `f⁻/f⁺` forces the same read density at every
place: the constant of (i) is 1. The statement is CHECK-DERIVE-C2-FDR's
`levelset_interior_forces_same_density` (`CheckC2Fdr.lean`, carried in above; checked equal below),
proved here by applying (i). -/
theorem reach_levelset_no_interior {E : Type*} [NormedAddCommGroup E]
    [NormedSpace ℝ E] [MeasurableSpace E] (μ : Measure E)
    {fm fp ρm ρp Lm Lp : E → ℝ} {κ : ℝ} (hκ : κ ≠ 0) {Z : Set E} (hZc : IsClosed Z)
    (hZi : interior Z = ∅)
    (hTm : ∀ y, y ∉ Z → Lm y = κ * ρm y) (hTp : ∀ y, y ∉ Z → Lp y = κ * ρp y)
    (hScale : ∀ (V : Set E) (c : ℝ), IsOpen V → V ⊆ Zᶜ → 0 < c →
      EqOn fm (fun y => c * fp y) V → ∃ K : ℝ, EqOn Lm (fun y => K * Lp y) V)
    (ham : AnalyticOnNhd ℝ ρm univ) (hap : AnalyticOnNhd ℝ ρp univ)
    (hTot : ∫ y, ρm y ∂μ = ∫ y, ρp y ∂μ) (hne : ∫ y, ρp y ∂μ ≠ 0)
    {c : ℝ} (hc : 0 < c) (hint : (interior {y | fm y = c * fp y}).Nonempty) :
    ∀ y, ρm y = ρp y := by
  sorry

end DeriveC2Fdr
