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
