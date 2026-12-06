import Mathlib
import Proofs.SR.FromConservation

/-!
# DERIVE-ENERGY-C3, scratch for the inertia clause A3-M (no build;
`lake -d LEAN\gemini env lean` only)

A3-M (`P = χHV`, gap D-2) is not given by A3-E, A3-P, the frame change of (L), A-2, O-MERGE and
O-MOTION: every body whose energy is `S₁ γ + S₀` and whose momentum is `κ S₁ γ w` keeps both
balances of every meeting in every frame (its on part by SR-L13 and SR-L16, its off part a constant
of every frame), and its momentum is `κ H w` at a speed `w ≠ 0` exactly when `S₀ = 0`.
Nothing is frozen.
-/

set_option linter.unusedVariables false

open Proofs.SR.FromConservation

namespace DeriveEnergyC3.InertiaClause

/-- **O-MERGE in every frame** (two identical bodies at `±u` that stay together; the lump at `v`):
energy and momentum balance with the off part `S₀` carried as a constant of every frame, and the
momentum of each body is `κ S₁ γ w`, not `κ H w`. -/
theorem merge_balances_without_A3M (κ : ℝ) (hκ : 0 < κ) (S₁ S₀ u v : ℝ)
    (hu : κ * u ^ 2 < 1) (hv : κ * v ^ 2 < 1) :
    (S₁ * gam κ ((u + v) / (1 + κ * u * v)) + S₀) + (S₁ * gam κ ((v - u) / (1 - κ * u * v)) + S₀) =
        (2 * S₁ * gam κ u) * gam κ v + 2 * S₀ ∧
    κ * (S₁ * gam κ ((u + v) / (1 + κ * u * v))) * ((u + v) / (1 + κ * u * v)) +
        κ * (S₁ * gam κ ((v - u) / (1 - κ * u * v))) * ((v - u) / (1 - κ * u * v)) =
      κ * ((2 * S₁ * gam κ u) * gam κ v) * v := by
  obtain ⟨h1, h2⟩ := lorentz_energy_meets_balances κ κ S₁ hκ u v hu hv
  constructor
  · linear_combination h1
  · linear_combination h2

/-- **A3-M fails exactly by the off part:** `κ S₁ γ w = κ (S₁ γ + S₀) w` at `w ≠ 0` exactly when
`S₀ = 0`. -/
theorem inertia_clause_iff (κ : ℝ) (hκ : 0 < κ) (S₁ S₀ w : ℝ) (hw0 : w ≠ 0) :
    κ * (S₁ * gam κ w) * w = κ * (S₁ * gam κ w + S₀) * w ↔ S₀ = 0 := by
  constructor
  · intro h
    have : κ * S₀ * w = 0 := by linear_combination -h
    rcases mul_eq_zero.1 this with h1 | h1
    · rcases mul_eq_zero.1 h1 with h2 | h2
      · exact absurd h2 hκ.ne'
      · exact h2
    · exact absurd h1 hw0
  · rintro rfl; ring

/-- **Every meeting, every frame** (on a line; the every-direction form by `variable_every_direction`
as SR-L16 says): a meeting whose on parts keep their energy and momentum, and whose off parts keep
their total, keeps both balances of the bodies `H = S₁γ + S₀`, `p = κS₁γw` in every frame moving at
`V`. -/
theorem off_part_every_frame {ι ι' : Type*} [Fintype ι] [Fintype ι'] (κ V : ℝ) (hκ : 0 < κ)
    (hV : κ * V ^ 2 < 1) (S₁ S₀ w : ι → ℝ) (S₁' S₀' w' : ι' → ℝ)
    (hw : ∀ i, κ * w i ^ 2 < 1) (hw' : ∀ j, κ * w' j ^ 2 < 1)
    (hE : ∑ i, S₁ i * gam κ (w i) = ∑ j, S₁' j * gam κ (w' j))
    (hP : ∑ i, κ * (S₁ i * gam κ (w i)) * w i = ∑ j, κ * (S₁' j * gam κ (w' j)) * w' j)
    (hoff : ∑ i, S₀ i = ∑ j, S₀' j) :
    ∑ i, (S₁ i * gam κ ((w i - V) / (1 - κ * w i * V)) + S₀ i) =
        ∑ j, (S₁' j * gam κ ((w' j - V) / (1 - κ * w' j * V)) + S₀' j) ∧
    ∑ i, κ * (S₁ i * gam κ ((w i - V) / (1 - κ * w i * V))) * ((w i - V) / (1 - κ * w i * V)) =
        ∑ j, κ * (S₁' j * gam κ ((w' j - V) / (1 - κ * w' j * V))) *
          ((w' j - V) / (1 - κ * w' j * V)) := by
  obtain ⟨h1, h2⟩ := balance_kept_in_every_frame κ κ V hκ hκ.ne' hV S₁ w S₁' w' hw hw' hE hP
  refine ⟨?_, h2⟩
  rw [Finset.sum_add_distrib, Finset.sum_add_distrib, h1, hoff]

end DeriveEnergyC3.InertiaClause

#print axioms DeriveEnergyC3.InertiaClause.merge_balances_without_A3M
#print axioms DeriveEnergyC3.InertiaClause.inertia_clause_iff
#print axioms DeriveEnergyC3.InertiaClause.off_part_every_frame
