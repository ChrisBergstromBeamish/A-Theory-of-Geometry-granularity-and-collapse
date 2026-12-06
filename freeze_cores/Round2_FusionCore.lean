import Mathlib
import CollapseFromObservation.Decay

/-!
# FREEZE-PREP-2: the statements DERIVE-FUSION-A1 proposes for the freeze (scratch; statements only)

Proposed by FREEZE-PREP-2, Sunday 6 December 2026, for the project manager's decision (step T3).
Each statement is written exactly as the corrected derivation
`docs\collapse-fusion\derive\DERIVE-FUSION-A1.md` (section 9, after FIX-FUSION-A1 and
FIX-FUSION-DEFS) and its check `docs\collapse-fusion\reviews\CHECK-DERIVE-FUSION-A1.md` give it;
every proof is `sorry`. FU-1 and FU-1R use the library's types (`Decay.Granularity`, `Complete`,
`Candidate`, `Boundary`, `Family`, `Event`, `Ownership.History`), so this file imports
`CollapseFromObservation.Decay` from the patterns root: compiled with
`lake -d LEAN\patterns env lean` (no build).

* FU-2 (pure mathematics): `outcome_chance_bounds` (as drafted) and `outcome_chance_positive_iff`
  (reading-free), on the decay draft's `outcomeChance` (copied byte for byte; held by
  `collapse-decay`).
* FU-3 (pure mathematics): `regroup_of_count`, as drafted, with the draft's `Fus` and `Sep`.
* FU-1 `one_or_several_of_fields`, with the definitions `CollisionCandidate` and `CanProduceFrom`
  frozen with it (section 9's text).
* FU-1R `collision_readings`, with `hx` (CHECK-DERIVE-FUSION-A1 correction 3).
-/

set_option linter.unusedVariables false

open Finset
open scoped BigOperators

namespace Round2Fusion

/-! ## FU-2 and FU-3: pure mathematics -/

/-- Copied byte for byte from the decay draft (`docs\collapse-decay\codex_draft\CollapseDecay.lean`
line 131), where it is defined once beside D-2 for any set A; held by `collapse-decay`. -/
def outcomeChance {O : Type*} [Fintype O] (A : O → Prop) [DecidablePred A]
    (P : O → ℝ) := ∑ o, if A o then P o else 0

/-- FU-2, the bounds, as drafted (`CollapseFusion.lean` line 52). -/
theorem outcome_chance_bounds {O : Type*} [Fintype O] (A : O → Prop) [DecidablePred A]
    (P : O → ℝ) (nn : ∀ o, 0 ≤ P o) (total : ∑ o, P o = 1) :
    0 ≤ outcomeChance A P ∧ outcomeChance A P ≤ 1 := by
  sorry

/-- FU-2, the positive part, reading-free (DERIVE-FUSION-A1 section 9): for any predicate `R` of
the options with `sound`, the share of `A` is positive exactly when some option of `A` with
positive odds meets `R`. The draft's form, decay's `split_chance_positive_iff` and R2's fusion
share are one-line instances. (Scratch: `DeriveFusionA1.outcome_chance_positive_iff_of`.) -/
theorem outcome_chance_positive_iff {Ω : Type*} [Fintype Ω] (A R : Ω → Prop)
    [DecidablePred A] (P : Ω → ℝ) (nn : ∀ o, 0 ≤ P o) (sound : ∀ o, 0 < P o → R o) :
    0 < outcomeChance A P ↔ ∃ o, 0 < P o ∧ A o ∧ R o := by
  sorry

/-- Copied byte for byte from the fusion draft (`CollapseFusion.lean` lines 81 to 82). -/
def Fus {J K : Type*} (σ : J → K → Prop) := ∃ k j j', j ≠ j' ∧ σ j k ∧ σ j' k
def Sep {J K : Type*} (σ : J → K → Prop) := Fus (fun k j => σ j k)

/-- FU-3, as drafted (`CollapseFusion.lean` line 87): pure mathematics (pigeonhole). -/
theorem regroup_of_count {m c : ℕ} (σ : Fin m → Fin c → Prop) :
    ((∀ j, ∃ k, σ j k) ∧ c < m → Fus σ) ∧
    ((∀ k, ∃ j, σ j k) ∧ m < c → Sep σ) := by
  sorry

/-! ## FU-1 and FU-1R: on the library's types -/

open CollapseFromObservation CollapseFromObservation.Decay

variable {I O F : Type} {W : I → Type}

/-- R2's candidate (DERIVE-FUSION-A1 section 9's freeze block, word for word). DEFINITION. -/
structure CollisionCandidate (g : Granularity W) (test : DomainTest) (b : Boundary W F)
    {m : ℕ} (x : Fin m → Ownership.History W F) (z : Ownership.History W F)
    (y : Family W F) : Prop where
  incoming : ∀ j, Complete g test (x j)
  occupied : 0 < y.count
  whole : ∀ k, Complete g test (y.daughter k)
  separated : ∀ i k, i ≠ k → b.apart (y.daughter i) (y.daughter k)
  step : b.successor z y

/-- R2's `CanProduce` (DERIVE-FUSION-A1 section 9's freeze block, word for word). DEFINITION. -/
def CanProduceFrom (ev : Event W O F) (g : Granularity W) (test : DomainTest)
    (b : Boundary W F) (T : ℝ) {m : ℕ} (x : Fin m → Ownership.History W F)
    (z : Ownership.History W F) (y : Family W F) : Prop :=
  CollisionCandidate g test b x z y ∧ ∃ o, ev.support T z o ∧ ev.output T z o = y

/-- FU-1 on the output fields alone (CHECK-DERIVE-FUSION-A1 correction 1). (Proved:
`FixFusionA1.one_or_several_of_fields`, `reviews\FIX-FUSION-A1_work\OldFromNewA1.lean`.) -/
theorem one_or_several_of_fields (b : Boundary W F) (y : Family W F) (occupied : 0 < y.count)
    (separated : ∀ i k, i ≠ k → b.apart (y.daughter i) (y.daughter k)) :
    y.count = 1 ∨ (2 ≤ y.count ∧ ∀ i k, i ≠ k → b.apart (y.daughter i) (y.daughter k)) := by
  sorry

/-- FU-1R with `hx` (CHECK-DERIVE-FUSION-A1 correction 3): where the carrier fails `Complete`, no
odds meet R1's SOUND with an option of positive odds; where it passes, R1's and R2's candidates
are the same. (Proved: `FixFusionA1.collision_readings`, `OldFromNewA1.lean`.) -/
theorem collision_readings (ev : Event W O F) (g : Granularity W) (test : DomainTest)
    (b : Boundary W F) (T : ℝ) {m : ℕ} (x : Fin m → Ownership.History W F)
    (z : Ownership.History W F)
    (hx : ∀ j, Complete g test (x j)) :
    (¬ Complete g test z → ¬ ∃ P : O → ℝ,
        (∀ o, 0 < P o → ev.support T z o ∧ Candidate g test b z (ev.output T z o)) ∧
        ∃ o, 0 < P o) ∧
    (Complete g test z → ∀ y, Candidate g test b z y ↔ CollisionCandidate g test b x z y) := by
  sorry

end Round2Fusion
