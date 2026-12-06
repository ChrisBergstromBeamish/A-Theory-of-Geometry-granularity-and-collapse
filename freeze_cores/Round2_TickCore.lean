import MinimumScale.Pairing

/-!
# FREEZE-PREP-2: the TK cards of DERIVE-TICK proposed for the freeze (scratch; statements only)

Proposed by FREEZE-PREP-2, Sunday 6 December 2026, for the project manager's decision (step T3).
On the patterns root's `MinimumScale.MS.Packet`; compiled with
`lake -d LEAN\patterns env lean` (no build). Every proof is `sorry`.

Which strength each card is written at (the brief: TK-8 and the almost-everywhere restatements are
not this round, since no one but the fixer has checked them; a card stated more strongly than its
check carries is frozen at the check's strength):
* TK-1 `pure_time_band`: the corrected card's almost-everywhere form. Its text is, name apart,
  the checker's own `band_floor_ae` (`CheckTick.lean`), proved by the checker: checked.
* TK-2 `family_attains_band`: the corrected card's almost-everywhere form (CHECK-DERIVE-TICK
  correction 2). Its text is, name apart, the checker's own `family_attains_ae`: checked.
* TK-3 `attains_only_band`: at the check's strength, the form the check verified
  (`hband` at every occupied mode; `DeriveTick.lean.before_fix`, compiled by the checker as
  `DeriveTick_copy.lean`). The corrected card's almost-everywhere `hband` is the fixer's alone.
* TK-4 `time_part_band`: at the check's strength, the form the check verified (`hk` and `hband` at
  every occupied mode). A corollary of TK-1 with `pairing_of_k_zero` (correction 10).
-/

set_option linter.unusedVariables false

namespace MinimumScale.MS.Round2Tick

open MeasureTheory
open scoped RealInnerProductSpace

variable {ι : Type*} [MeasurableSpace ι] {μ : Measure ι}

open Packet

/-- TK-1 (the band floor, every η; the band almost everywhere). (Proved: `CheckTick.band_floor_ae`
and the fixer's `TickScratch.pure_time_band`.) -/
theorem pure_time_band (P : Packet μ) {t η ωlo ωhi : ℝ} (hQ : 0 < P.Q)
    (hband : ∀ᵐ j ∂μ, P.b j ≠ 0 → ωlo ≤ P.ω j ∧ P.ω j ≤ ωhi) (hW : 0 < ωhi - ωlo)
    (hA4 : ‖P.pairing 0 t‖ ≤ η) :
    2 * Real.arccos η / (ωhi - ωlo) ≤ |t| := by
  sorry

/-- TK-2 (the band's family attains it; the two ends almost everywhere). (Proved:
`CheckTick.family_attains_ae` and the fixer's `TickScratch.family_attains_band`.) -/
theorem family_attains_band (P : Packet μ) {ωlo ωhi η : ℝ} (hQ : 0 < P.Q) (hW : 0 < ωhi - ωlo)
    (htwo : ∀ᵐ j ∂μ, P.b j ≠ 0 → P.ω j = ωlo ∨ P.ω j = ωhi)
    (hhalf : P.E / P.Q = (ωlo + ωhi) / 2) (hη0 : 0 ≤ η) (hη1 : η ≤ 1) :
    ‖P.pairing 0 (2 * Real.arccos η / (ωhi - ωlo))‖ = η := by
  sorry

/-- TK-3 (only the band's family attains it), at the check's strength: the band at every occupied
mode. (Proved: `TickScratch.attains_only_band` in `DeriveTick.lean.before_fix`, compiled by the
checker.) -/
theorem attains_only_band (P : Packet μ) {t η ωlo ωhi : ℝ} (hQ : 0 < P.Q)
    (hband : ∀ j, P.b j ≠ 0 → ωlo ≤ P.ω j ∧ P.ω j ≤ ωhi) (hW : 0 < ωhi - ωlo) (hη1 : η < 1)
    (ht : |t| = 2 * Real.arccos η / (ωhi - ωlo)) (hA4 : ‖P.pairing 0 t‖ ≤ η) :
    (∀ᵐ j ∂μ, P.b j ≠ 0 → P.ω j = ωlo ∨ P.ω j = ωhi) ∧ P.E / P.Q = (ωlo + ωhi) / 2 := by
  sorry

/-- TK-4 (the time part of every step of a packet whose occupied modes carry no wavenumber), at
the check's strength. (Proved: `TickScratch.time_part_band` in `DeriveTick.lean.before_fix`,
compiled by the checker.) -/
theorem time_part_band (P : Packet μ) {x : Space} {t η ωlo ωhi : ℝ} (hQ : 0 < P.Q)
    (hk : ∀ j, P.b j ≠ 0 → P.k j = 0)
    (hband : ∀ j, P.b j ≠ 0 → ωlo ≤ P.ω j ∧ P.ω j ≤ ωhi) (hW : 0 < ωhi - ωlo)
    (hA4 : ‖P.pairing x t‖ ≤ η) :
    2 * Real.arccos η / (ωhi - ωlo) ≤ |t| := by
  sorry

end MinimumScale.MS.Round2Tick
