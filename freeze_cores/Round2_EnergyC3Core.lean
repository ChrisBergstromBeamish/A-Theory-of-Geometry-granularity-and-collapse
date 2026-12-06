import Mathlib

/-!
# FREEZE-PREP-2: the statements DERIVE-ENERGY-C3 proposes for the freeze (scratch; statements only)

Proposed by FREEZE-PREP-2, Sunday 6 December 2026, for the project manager's decision (step T3).
Each statement is written exactly as the corrected derivation
`docs\attr-amount-of-energy\derive\DERIVE-ENERGY-C3.md` (section 7, after FIX-DERIVE-ENERGY-C3 and
FIX-C3-8F) and its checks (`CHECK-DERIVE-ENERGY-C3.md`, `CHECK-C3-8F.md`) give it, in the scratch
Lean text that proves it; every proof is `sorry`. Mathlib only. Compiled with `lake env lean`
(no build).

The brief's list for this derivation: the K-form iff (C3 (d), `pair_iff`), `invariant_store_C3`,
`identity_8f`, `invariant_signed_dichotomy`, C3-X. Here:
* C3 (d) `pair_iff`;
* C3 (h) `invariant_signed_dichotomy` (the corrected card: the printed (h), `invariant_store_C3`,
  is its instance with every entry positive, `c3h_instance`; FIX-C3-8F: the general statement
  replaces the instance in the freeze);
* step (8f) `identity_8f`;
* C3-X (a) to (d) `both_sides_class`; (e) `nonempty_any_two_nonzero`; (f′) `c3x_f_sharp` (the
  printed (f), `c3x_f`, is its instance); (g) `carriage_unseen_by_the_whole_g` (the corrected
  card's form: −2 ≤ δᵢ ≤ 1 with `HasFDerivAt` part of the statement; carried by `kx_hasFDerivAt`
  with `c3x_g_sharp`); (g′) `bound_needed`.

The words: χᵢ is "the index χᵢ" or "coefficient" (CC-16).
-/

set_option linter.unusedVariables false

open scoped BigOperators InnerProductSpace RealInnerProductSpace
open Finset

namespace Round2EnergyC3

variable {F : Type*} [NormedAddCommGroup F] [InnerProductSpace ℝ F]

/-- The rate of the clock that moves with the centre at velocity `W`, against the laboratory
clock: `q(W) = √(1 − ‖W‖²/C²)`. Copied byte for byte from `DeriveEnergyC3Scratch.lean` line 26
(the same text in `CheckC38f.lean` and `CheckEnergyC3.lean`). -/
noncomputable def cq (C : ℝ) (W : F) : ℝ := Real.sqrt (1 - ‖W‖ ^ 2 / C ^ 2)

/-- `dq(X) = −(1/(C² q(X))) ⟪X, ·⟫`. Copied from `CheckC38f.lean` line 80. -/
noncomputable def dcq (C : ℝ) (X : F) : F →L[ℝ] ℝ := -(1 / (C ^ 2 * cq C X)) • innerSL ℝ X

/-- The clock of C3-X with index `δ`: `k(X) = q(X)(1 + δ(1 − q(X)))`. Copied from
`CheckC38f.lean` line 83. -/
noncomputable def kx (C δ : ℝ) (X : F) : ℝ := cq C X * (1 + δ * (1 - cq C X))

/-- Its derivative as (8f) and C3-X (g) write it: `(1 + δ − 2δ q(X)) • dq(X)`. Copied from
`CheckC38f.lean` line 86. -/
noncomputable def dkx (C δ : ℝ) (X : F) : F →L[ℝ] ℝ := (1 + δ - 2 * δ * cq C X) • dcq C X

/-- C3 (d), the K-form iff (step 3): SA-5's pair for the whole is the pair of the one clock
function `E₀ q`. (Proved: `DeriveEnergyC3.pair_iff`, `DeriveEnergyC3Scratch.lean`.) -/
theorem pair_iff {C : ℝ} (hC : 0 < C) {V : F} (hV : ‖V‖ < C) (K : F → ℝ) (dK : F →L[ℝ] ℝ)
    (E₀ : ℝ) :
    (K V - dK V = E₀ / cq C V ∧ -dK = (E₀ / (C ^ 2 * cq C V)) • innerSL ℝ V) ↔
      (K V = E₀ * cq C V ∧ dK = E₀ • (-(1 / (C ^ 2 * cq C V)) • innerSL ℝ V)) := by
  sorry

/-- C3 (h), in its signed form (section 6, the exact scope; entries of any sign): if every store
of nonzero energy keeps its own invariant on a forward clock and the whole has special
relativity's energy, either every store of nonzero energy rides the centre's clock (its rate and
its derivative), or a positive entry and a negative entry both ride faster than it. (Proved:
`CheckC38f.invariant_signed_dichotomy`, `CheckC38f.lean`.) -/
theorem invariant_signed_dichotomy {ι : Type*} [Fintype ι] {C : ℝ} (hC : 0 < C) {V : F}
    (hV : ‖V‖ < C) (e k : ι → ℝ) (c : ι → F) (hk : ∀ i, e i ≠ 0 → 0 < k i)
    (hinv : ∀ i, e i ≠ 0 → (k i - ⟪c i, V⟫) ^ 2 - C ^ 2 * ‖c i‖ ^ 2 = 1)
    (hval : ∑ i, e i * k i = (∑ i, e i) * cq C V) :
    (∀ i, e i ≠ 0 → k i = cq C V ∧ c i = -(1 / (C ^ 2 * cq C V)) • V) ∨
      ((∃ i, 0 < e i ∧ cq C V < k i) ∧ (∃ j, e j < 0 ∧ cq C V < k j)) := by
  sorry

/-- Step 8 (8f), exactly, at every velocity below `C`. (Proved: `CheckC38f.identity_8f`.) -/
theorem identity_8f {C : ℝ} (hC : 0 < C) (δ : ℝ) {X : F} (hX : ‖X‖ < C) :
    (kx C δ X - dkx C δ X X) ^ 2 - C ^ 2 * ‖dkx C δ X‖ ^ 2 - 1 =
      δ * (1 - cq C X) * (2 + δ * (1 - cq C X - cq C X ^ 2 - cq C X ^ 3)) := by
  sorry

/-- C3-X (a) to (d): the class `kᵢ X = q X (1 + δᵢ (1 − q X))` with `Σ eᵢ δᵢ = 0`. (Proved:
`DeriveEnergyC3.both_sides_class`, `DeriveEnergyC3Scratch.lean`.) -/
theorem both_sides_class {ι : Type*} [Fintype ι] (e δ : ι → ℝ) (hδ : ∑ i, e i * δ i = 0)
    {C : ℝ} (hC : 0 < C) :
    (∀ W : F, ∑ i, e i * (cq C W * (1 + δ i * (1 - cq C W))) = (∑ i, e i) * cq C W) ∧
    (∀ i, cq C (0 : F) * (1 + δ i * (1 - cq C (0 : F))) = 1) ∧
    (∀ i, -1 ≤ δ i → δ i ≤ 1 → ∀ W : F, ‖W‖ < C →
      0 < cq C W * (1 + δ i * (1 - cq C W)) ∧ cq C W * (1 + δ i * (1 - cq C W)) ≤ 1) ∧
    (∀ i, δ i ≠ 0 → ∀ W : F, ‖W‖ < C → W ≠ 0 → cq C W * (1 + δ i * (1 - cq C W)) ≠ cq C W) := by
  sorry

/-- C3-X (e): any two nonzero entries, of any signs (CC-11). The printed (e), with both entries
positive, is its instance `both_sides_nonempty`. (Proved:
`CheckEnergyC3.nonempty_any_two_nonzero`, `CheckEnergyC3.lean`.) -/
theorem nonempty_any_two_nonzero {ι : Type*} [Fintype ι] [DecidableEq ι] (e : ι → ℝ) {a b : ι}
    (hab : a ≠ b) (ha : e a ≠ 0) (hb : e b ≠ 0) :
    ∃ δ : ι → ℝ, ∑ i, e i * δ i = 0 ∧ (∀ i, -1 ≤ δ i ∧ δ i ≤ 1) ∧ δ a ≠ 0 ∧ δ b ≠ 0 := by
  sorry

/-- C3-X (f′), the exact bound −2 ≤ δᵢ (C8F-11): a slow store of the class keeps no invariant at
any nonzero velocity, whatever `c`. The printed (f), on −1 ≤ δᵢ, is its instance `c3x_f`.
(Proved: `CheckC38f.c3x_f_sharp`.) -/
theorem c3x_f_sharp {C : ℝ} (hC : 0 < C) {δ : ℝ} (h1 : -2 ≤ δ) (h2 : δ < 0) {X : F}
    (hX : ‖X‖ < C) (hX0 : X ≠ 0) (c : F) :
    (kx C δ X - ⟪c, X⟫) ^ 2 - C ^ 2 * ‖c‖ ^ 2 ≠ 1 := by
  sorry

/-- C3-X (g), the corrected card (C8F-10): on −2 ≤ δᵢ ≤ 1, δᵢ ≠ 0, every store of the class has
the derivative `dkx` and breaks its own clock-level invariant at every nonzero velocity below `C`.
Written by FREEZE-PREP-2 from the card's words: the text of `CheckC38f.c3x_g` with the card's
range −2 in place of −1. Not proved verbatim; carried by `CheckC38f.kx_hasFDerivAt` and
`CheckC38f.c3x_g_sharp` (two lines). -/
theorem carriage_unseen_by_the_whole_g {ι : Type*} (δ : ι → ℝ) {C : ℝ} (hC : 0 < C) :
    ∀ i, -2 ≤ δ i → δ i ≤ 1 → δ i ≠ 0 → ∀ X : F, ‖X‖ < C → X ≠ 0 →
      HasFDerivAt (kx C (δ i)) (dkx C (δ i) X) X ∧
      (kx C (δ i) X - dkx C (δ i) X X) ^ 2 - C ^ 2 * ‖dkx C (δ i) X‖ ^ 2 ≠ 1 := by
  sorry

/-- C3-X (g′): where the range stops. For δ > 1 or δ < −2 there is a nonzero velocity below `C`
at which a store of the class, off the centre's clock, keeps its clock-level invariant. (Proved:
`CheckC38f.bound_needed`.) -/
theorem bound_needed {C : ℝ} (hC : 0 < C) {δ : ℝ} (hδ : 1 < δ ∨ δ < -2) {u : F} (hu : ‖u‖ = 1) :
    ∃ X : F, ‖X‖ < C ∧ X ≠ 0 ∧ kx C δ X ≠ cq C X ∧
      (kx C δ X - dkx C δ X X) ^ 2 - C ^ 2 * ‖dkx C δ X‖ ^ 2 = 1 := by
  sorry

end Round2EnergyC3
