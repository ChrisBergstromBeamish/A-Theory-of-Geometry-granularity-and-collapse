import MinimumScale.Pairing

/-!
# FREEZE-PREP-2: cards g1 and g2 of `granularity-the-grain` (scratch; statements only)

Added at the project manager's C10-7 decision (6 December 2026, after 02:55 PST). Source: the
cards g1 and g2 of `docs\granularity-the-grain\SPEC.md` (list (c)); L1 to L3 in
CHECK-DERIVE-GRAIN-PREMISE's Lean (`reviews\check_derive_grain_premise_scripts\CheckGrain.lean`);
SERIES-ALIGN-10's C10-7 result (L1 to L3 pass G2 and G7; L2, L3 and `rescaled_comparison` are
three cases of one scaling statement). On the patterns root's `MinimumScale.MS.Packet`; compiled
with `lake -d LEAN\patterns env lean` (no build). Every proof is `sorry`.

* g1 `distinguishable_finite_action`: L1 in its general form, the check's text, with the check's
  definition `ovl` copied byte for byte.
* g2 `packet_scaling`: the one scaling statement. NOT WRITTEN ANYWHERE BEFORE: statement written by
  FREEZE-PREP-2 from the card's words and its three instances, at their common generality (the
  card's inputs λ_x, λ_t, d > 0); the definition `scale` and the name `packet_scaling` are
  FREEZE-PREP-2's. To be checked before the freeze. Its instances: L2
  (`no_class_floor_without_action_floor`: d = 1/√λ, λ_x = 1, λ_t = λ), L3
  (`no_space_floor_without_inside`: d = 1, λ_x = λ, λ_t = 1), `rescaled_comparison`
  (λ_x = λ_t = 1).
-/

set_option linter.unusedVariables false

namespace MinimumScale.MS.Round2Grain

open MeasureTheory
open scoped RealInnerProductSpace

variable {ι : Type*} [MeasurableSpace ι]

/-- The overlap of a wave with shares `p`, wave vectors `k` and frequencies `ω` (any sign) with
its translate by `a = (x, t)`. Copied byte for byte from `CheckGrain.ovl` (`CheckGrain.lean`). -/
noncomputable def ovl (μ : Measure ι) (p : ι → ℝ) (k : ι → Space) (ω : ι → ℝ)
    (a : Space × ℝ) : ℂ :=
  ∫ j, p j • Packet.phasor (⟪k j, a.1⟫ - ω j * a.2) ∂μ

/-- g1 (L1 in its general form): for every finite measure of shares, any wave vectors and any
frequencies of either sign, and every η < 1, a set of placements pairwise distinguishable at η is
uniformly separated and finite in every bounded set. No finite energy, no read-inside premise.
(Proved: `CheckGrain.distinguishable_finite_action`.) -/
theorem distinguishable_finite_action (μ : Measure ι) (p : ι → ℝ) (k : ι → Space) (ω : ι → ℝ)
    (hp : Integrable p μ) (hk : ∀ x : Space, Measurable fun j => ⟪k j, x⟫)
    (hω : Measurable ω) (hp1 : ∫ j, p j ∂μ = 1) {η : ℝ} (hη : η < 1)
    (S : Set (Space × ℝ)) (hS : S.Pairwise fun a b => ‖ovl μ p k ω (b - a)‖ ≤ η) :
    ∃ δ > 0, S.Pairwise (fun a b => δ ≤ dist a b) ∧
      ∀ B : Set (Space × ℝ), Bornology.IsBounded B → (S ∩ B).Finite := by
  sorry

/-- Coefficients times `d`, wave vectors times `lx`, frequencies times `lt` (FREEZE-PREP-2's
definition, from `CheckGrain.scaleTime` and `CheckGrain.scaleSpace`, which it joins). -/
noncomputable def scale {μ : Measure ι} (P : Packet μ) (lx lt d : ℝ) (hlt : 0 ≤ lt) :
    Packet μ where
  b := fun j => d • P.b j
  k := fun j => lx • P.k j
  ω := fun j => lt * P.ω j
  measurable_b := P.measurable_b.const_smul d
  measurable_projection := fun x => by
    have : (fun j => ⟪lx • P.k j, x⟫) = fun j => lx * ⟪P.k j, x⟫ := by
      funext j; rw [real_inner_smul_left]
    rw [this]
    exact (P.measurable_projection x).const_mul lx
  measurable_ω := P.measurable_ω.const_mul lt
  nonneg_ω := fun j => mul_nonneg hlt (P.nonneg_ω j)
  action_finite := by
    refine (P.action_finite.const_mul (d ^ 2)).congr (Filter.Eventually.of_forall fun j => ?_)
    simp only
    rw [norm_smul, Real.norm_eq_abs, mul_pow, sq_abs]
  energy_finite := by
    refine (P.energy_finite.const_mul (lt * d ^ 2)).congr (Filter.Eventually.of_forall fun j => ?_)
    simp only
    rw [norm_smul, Real.norm_eq_abs, mul_pow, sq_abs]
    ring

/-- g2, the one scaling statement (statement written by FREEZE-PREP-2; to be checked before the
freeze). For every packet and every λ_x, λ_t, d > 0: the packet with coefficients d·b_j, wave
vectors λ_x k_j and frequencies λ_t ω_j has action d²Q, energy d²λ_t E and the same shares, and
its pairing at (x, t) equals P's at (λ_x x, λ_t t). -/
theorem packet_scaling {μ : Measure ι} (P : Packet μ) {lx lt d : ℝ} (hlx : 0 < lx) (hlt : 0 < lt)
    (hd : 0 < d) :
    (scale P lx lt d hlt.le).Q = d ^ 2 * P.Q ∧
      (scale P lx lt d hlt.le).E = d ^ 2 * lt * P.E ∧
      (∀ j, (scale P lx lt d hlt.le).share j = P.share j) ∧
      ∀ x t, (scale P lx lt d hlt.le).pairing x t = P.pairing (lx • x) (lt * t) := by
  sorry

end MinimumScale.MS.Round2Grain
