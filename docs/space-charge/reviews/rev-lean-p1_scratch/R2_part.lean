/-! # REV-LEAN-P1, scratch part 2: the corrected copies elaborate; the optional statement RLP1-S1

This part follows the three modules with every COMMENT ONLY correction applied (copies made by
`corrections.py check`, never written into the root). Then the optional statement RLP1-S1, as it
would be added to `Patterns.Spaces.Charge` after `formTargets_of_spectrum`, with a member. -/

namespace Patterns.Spaces.Charge

open Patterns.Analysis.Electric

/-- **The energy controls every mode** (the control SEL-01 asks of the energy as a norm of the
state: section 1, Inputs, "the energy is a conserved norm of the state that controls the
displacement"; added beside target T7 of `FormTargets`).

In words: for every positive inertia `μ` and every spectrum `ω` whose lowest frequency is positive
and least, modal data of finite energy `E` have, at every mode `n`, `μ ω_1² |X_n|² ≤ 2E` and
`μ |V_n|² ≤ 2E`: the energy bounds every displacement and every velocity.

Pseudo code: each mode's energy is not negative, so it is at most the sum (`Summable.le_tsum`);
`ω_1² ≤ ω_n²`; the two terms of the mode's energy are not negative.

Hypotheses: `hμ`, `h1`, `hle` as in `formTargets_of_spectrum` (the inertia: P6, UNTRACED, on the
Form; the spectrum: mathematics); `hX`: the data have finite energy (the carrier).

Class: GENERAL (every positive inertia, every such spectrum, every wave of finite energy, every
mode). Gate: G3 passes the number test (the `2` and the square are produced by the mathematics); G4
no place singled out. Established physics: none touched. Einstein's objects: none tested. -/
theorem energy_controls_modes {μ : ℝ} (hμ : 0 < μ) {ω : ℕ+ → ℝ} (h1 : 0 < ω 1)
    (hle : ∀ n, ω 1 ≤ ω n) (X V : ℕ+ → ℝ × ℝ) (hX : FiniteEnergy μ ω X V) (n : ℕ+) :
    μ * ω 1 ^ 2 * nsq (X n) ≤ 2 * spectralEnergy μ ω X V ∧
      μ * nsq (V n) ≤ 2 * spectralEnergy μ ω X V := by
  have hs : Summable fun m => modeEnergy μ (ω m) (X m) (V m) := hX
  have hnn : ∀ m, 0 ≤ modeEnergy μ (ω m) (X m) (V m) := fun m => energy_nonneg hμ.le _ _ _
  have hle_n : modeEnergy μ (ω n) (X n) (V n) ≤ spectralEnergy μ ω X V :=
    hs.le_tsum n (fun m _ => hnn m)
  have hX2 : 0 ≤ nsq (X n) := by unfold nsq; positivity
  have hV2 : 0 ≤ nsq (V n) := by unfold nsq; positivity
  have hω : ω 1 ^ 2 ≤ ω n ^ 2 := by nlinarith [hle n]
  unfold modeEnergy at hle_n
  constructor
  · nlinarith [mul_le_mul_of_nonneg_left hω (mul_nonneg hμ.le hX2)]
  · nlinarith [mul_nonneg hμ.le (mul_nonneg (sq_nonneg (ω n)) hX2)]

end Patterns.Spaces.Charge

namespace RevLeanP1

open Patterns.Analysis.Electric Patterns.Spaces.Charge

/-- A member of RLP1-S1 with content: the Form at `L = π`, `v = 1`, inertia `1`, the lowest
circular wave of energy `1`: its first displacement `(1, 0)` has `μ ω_1² |X_1|² = 1 ≤ 2`. -/
example : (1 : ℝ) * om 1 Real.pi 1 ^ 2 * nsq (firstMode (1, 0) 1) ≤
    2 * spectralEnergy 1 (om 1 Real.pi) (firstMode (1, 0)) (firstMode (0, 1)) :=
  (energy_controls_modes one_pos (om_pos one_pos Real.pi_pos 1) (om_ge one_pos Real.pi_pos)
    (firstMode (1, 0)) (firstMode (0, 1))
    (firstMode_readings 1 (om 1 Real.pi) (1, 0) (0, 1)).2.1 1).1

end RevLeanP1

#print axioms Patterns.Spaces.Charge.energy_controls_modes
#print axioms Patterns.Spaces.Charge.clockChange_modal
#print axioms Patterns.Spaces.Charge.formTargets_of_spectrum
#print axioms Patterns.Spaces.turning_const_of_whole
#print axioms PureMath.coord_fixed_iff_mem_span
