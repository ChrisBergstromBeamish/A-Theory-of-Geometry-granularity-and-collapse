import Mathlib

/-!
# CHECK-MOM: two statements proposed by the check, scratch (`lake env lean` only; not a library file)

Both elaborate; both carry `sorry` (they are proposals for the freeze, not proofs). The wedge is the
derivation's: the antisymmetric array `u_i v_j − u_j v_i`.
-/

namespace CheckMom

def wedge {d : ℕ} (u v : Fin d → ℝ) : Matrix (Fin d) (Fin d) ℝ := fun i j => u i * v j - u j * v i

/-- **Proposed widening of card M-4b (any centres, any amounts).** For every `N ≥ 3`, every `d ≥ 2`,
every positive amounts `E`, every arrangement of the centres `xbar` that are not all at one place and
every removed share `ρ ∈ (0, 1)`: there are a removed option `m` (two bodies at one place) and a kept
option `y` (no two bodies at one place) whose odds `ρ`, `1 − ρ` give exactly these centres, with the
removed options' energy-scaled mean at the centre of energy (`X_R = X₀`) and `S ≠ 0`. -/
theorem second_condition_needed_any_centres {N d : ℕ} (hN : 3 ≤ N) (hd : 2 ≤ d)
    (E : Fin N → ℝ) (hE : ∀ a, 0 < E a) (xbar : Fin N → Fin d → ℝ) (hx : ∃ a b, xbar a ≠ xbar b)
    (ρ : ℝ) (hρ0 : 0 < ρ) (hρ1 : ρ < 1) :
    let X₀ := (∑ a, E a)⁻¹ • ∑ a, E a • xbar a
    ∃ m y : Fin N → Fin d → ℝ,
      ¬ Function.Injective m ∧ Function.Injective y ∧
      (∀ a, ρ • m a + (1 - ρ) • y a = xbar a) ∧
      (∑ a, E a • m a = ∑ a, E a • xbar a) ∧
      (∑ a, E a • wedge (xbar a - X₀) (m a - X₀)) ≠ 0 := by
  sorry

/-- **Proposed companion of card M-4b as it stands (a member at every N).** The derivation's class
carries "the second condition is needed" only with a member whose moment is not zero; for every
`N ≥ 3` and `d ≥ 2`: places on a convex polygon in the first two coordinates, equal amounts, any
`α ≠ 1/2` give `(β − α) • Σ_a wedge (p a) (p (a + 1)) ≠ 0`. -/
theorem cyclic_member_nonzero {N d : ℕ} [NeZero N] (hN : 3 ≤ N) (hd : 2 ≤ d) :
    ∃ p : Fin N → Fin d → ℝ, Function.Injective p ∧
      ∀ α : ℝ, 0 < α → α < 1 → α ≠ 1 / 2 →
        (α ^ N / (α ^ N + (1 - α) ^ N) - α) • ∑ a : Fin N, wedge (p a) (p (a + 1)) ≠ 0 := by
  sorry

end CheckMom
