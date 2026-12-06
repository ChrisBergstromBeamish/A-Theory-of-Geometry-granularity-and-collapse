import Mathlib

/-! # FREEZE-PREP-3 core `Round3_EnergyC11Core.lean` (statements only; every proof is `sorry`)

Proposed by FREEZE-PREP-3, Sunday 6 December 2026, for the project manager's decision (step T3).
C11-6 (SERIES-ALIGN-11), card C3-X (f'') of DERIVE-ENERGY-C3: the general statement of (8f)'s failure below -2. Its first half, `c3x_f_fails_below`, is already a row of plan/FROZEN.json (placed); this core holds its second half, the card's words "such X exist for every delta_i < -2", as CHECK-FREEZE-ROUND2 wrote and proved it (TestEnergyColour.lean).
Source file: `LEAN/patterns_codex2/check_freeze_round2/TestEnergyColour.lean`; each statement below is its text, character for character; the
definitions, `open` and `variable` lines the statements rest on are the source's. Compile with
`lake -d LEAN/patterns_codex2 env lean` (no build). -/

set_option linter.unusedVariables false

/-!
# CHECK-FREEZE-ROUND2: three statements the sources carry that the proposed rows do not (scratch)

Compiled with `lake -d LEAN\patterns_codex2 env lean` (no build). No `sorry`.

* C3-X (f″) (DERIVE-ENERGY-C3 line 319, "to state at the freeze (T3)", SERIES-ALIGN-11 queue C11-6):
  for every δ < −2 and every nonzero velocity below C with q(X) ≤ 1 + 2/δ, some c keeps the invariant.
* C3-X (e) with the witness's support, which gives (8e′)'s one sign: `nonempty_any_two_nonzero_support`;
  the row's text `nonempty_any_two_nonzero` as its instance.
* c6 (ii) over every real loop (CHECK-COLOUR-C6's O1): `closed_cycle_lattice_loop`; the row's text
  `closed_cycle_lattice` (the twisted loop, ε = ½) as its instance.
-/

set_option linter.unusedVariables false

open scoped BigOperators InnerProductSpace RealInnerProductSpace
open Finset

namespace CheckFreezeRound2

variable {F : Type*} [NormedAddCommGroup F] [InnerProductSpace ℝ F]

/-- Byte copy of the core's `cq` (`Round2_EnergyC3Core.lean`). -/
noncomputable def cq (C : ℝ) (W : F) : ℝ := Real.sqrt (1 - ‖W‖ ^ 2 / C ^ 2)

/-- Byte copy of the core's `kx`. -/
noncomputable def kx (C δ : ℝ) (X : F) : ℝ := cq C X * (1 + δ * (1 - cq C X))

/-- (f″)'s words "such X exist for every δᵢ < −2" (with a unit vector in F): so (f)'s conclusion fails for
every δ < −2. From `c3x_f_fails_below` at X = s u with q(X) = 1 + 2/δ. -/
theorem c3x_f_fails_every_below {C : ℝ} (hC : 0 < C) {δ : ℝ} (hδ : δ < -2) {u : F}
    (hu : ‖u‖ = 1) :
    ∃ X : F, ‖X‖ < C ∧ X ≠ 0 ∧ ∃ c : F, (kx C δ X - ⟪c, X⟫) ^ 2 - C ^ 2 * ‖c‖ ^ 2 = 1 := by
  sorry

end CheckFreezeRound2
