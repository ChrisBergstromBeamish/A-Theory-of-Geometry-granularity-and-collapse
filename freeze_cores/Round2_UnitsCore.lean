import Mathlib

/-!
# FREEZE-PREP-2: card U-1R of DERIVE-UNITS-A2 proposed for the freeze (scratch; statements only)

Proposed by FREEZE-PREP-2, Sunday 6 December 2026, for the project manager's decision (step T3).
Card U-1R `one_rate_iff_equal_work` (DERIVE-UNITS-A2 section 7, "Freeze: yes, in the form of
CU-14"), one theorem per conjunct, each written exactly as the scratch Lean that proves it
(`docs\units-distance-velocity\derive\scripts\DeriveUnitsA2Scratch.lean`, after
FIX-DERIVE-UNITS-A2; its section (F) is CHECK-DERIVE-UNITS-A2's statements and proofs). Every proof
here is `sorry`. Mathlib only (the scratch's one import of the gemini root is used by proofs only,
never by a statement). Compiled with `lake env lean` (no build).

* (a) `log_entry_ratio_hasDerivAt`, `log_entry_ratio_eq`;
* (b) `make_ratio_along_path` (the place form the card writes);
* (c) `one_rate_iff_work_difference_integral_zero`;
* (d) `balance_for_every_ratio_anySpace` (CU-14: in every real normed space of places);
* (a′) `same_holding_iff_ratio_stationary`; (c′) `same_holding_on_connected_iff`;
* (e) `mode_ratio_same_iff`;
* (f) `action_same_in_A_units` and its converse `energy_factor_from_action` (CU-1).

The card's G2 note leaves (b) and (c) to the controller: they are two instances of the step of
CS-H (ii) subtracted and may be carried by calls instead (and (a) with them).
-/

set_option linter.unusedVariables false

open Real

namespace Round2Units

/-- U-1R (f): the action unit is one number in every observer's units. -/
theorem action_same_in_A_units (f E Δτ : ℝ) (hf : f ≠ 0) : (f * E) * (Δτ / f) = E * Δτ := by
  sorry

/-- U-1R (f), its converse, for one nonzero action (CU-1). -/
theorem energy_factor_from_action (f κ E Δτ : ℝ) (hf : f ≠ 0) (hE : E ≠ 0) (hτ : Δτ ≠ 0)
    (h : (κ * E) * (Δτ / f) = E * Δτ) : κ = f := by
  sorry

/-- U-1R (a), the derivative along the path parameter. -/
theorem log_entry_ratio_hasDerivAt (f μ₁ μ₂ w₁ w₂ : ℝ → ℝ) (c s : ℝ)
    (h₁ : HasDerivAt (fun s => f s * μ₁ s) (f s * μ₁ s * (w₁ s / c ^ 2)) s)
    (h₂ : HasDerivAt (fun s => f s * μ₂ s) (f s * μ₂ s * (w₂ s / c ^ 2)) s)
    (hf : 0 < f s) (hμ₁ : 0 < μ₁ s) (hμ₂ : 0 < μ₂ s) :
    HasDerivAt (fun s => Real.log (f s * μ₁ s) - Real.log (f s * μ₂ s))
      ((w₁ s - w₂ s) / c ^ 2) s := by
  sorry

/-- U-1R (a), the identity of the logarithms. -/
theorem log_entry_ratio_eq (f μ₁ μ₂ : ℝ) (hf : 0 < f) (hμ₁ : 0 < μ₁) (hμ₂ : 0 < μ₂) :
    Real.log (f * μ₁) - Real.log (f * μ₂) = Real.log (μ₁ / μ₂) := by
  sorry

/-- U-1R (c), on the path parameter: the ratio of two makes is the same at the two ends exactly
when the integral of the difference of their work readings is zero. -/
theorem one_rate_iff_work_difference_integral_zero (f μ₁ μ₂ w₁ w₂ : ℝ → ℝ) (c a b : ℝ)
    (h₁ : ∀ s ∈ Set.uIcc a b,
      HasDerivAt (fun s => f s * μ₁ s) (f s * μ₁ s * (w₁ s / c ^ 2)) s)
    (h₂ : ∀ s ∈ Set.uIcc a b,
      HasDerivAt (fun s => f s * μ₂ s) (f s * μ₂ s * (w₂ s / c ^ 2)) s)
    (hf : ∀ s ∈ Set.uIcc a b, 0 < f s)
    (hμ₁ : ∀ s ∈ Set.uIcc a b, 0 < μ₁ s) (hμ₂ : ∀ s ∈ Set.uIcc a b, 0 < μ₂ s)
    (hw₁ : ContinuousOn (fun s => w₁ s / c ^ 2) (Set.uIcc a b))
    (hw₂ : ContinuousOn (fun s => w₂ s / c ^ 2) (Set.uIcc a b)) :
    μ₁ b / μ₂ b = μ₁ a / μ₂ a ↔ ∫ s in a..b, (w₁ s - w₂ s) / c ^ 2 = 0 := by
  sorry

/-- U-1R (b), on a path in a real normed space of places. -/
theorem make_ratio_along_path {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    (f μ₁ μ₂ : E → ℝ) (W₁ W₂ : E → E →L[ℝ] ℝ) (x x' : ℝ → E) (c a b : ℝ)
    (hx : ∀ s ∈ Set.uIcc a b, HasDerivAt x (x' s) s)
    (h₁ : ∀ s ∈ Set.uIcc a b, HasFDerivAt (fun y => f y * μ₁ y)
      ((f (x s) * μ₁ (x s) / c ^ 2) • W₁ (x s)) (x s))
    (h₂ : ∀ s ∈ Set.uIcc a b, HasFDerivAt (fun y => f y * μ₂ y)
      ((f (x s) * μ₂ (x s) / c ^ 2) • W₂ (x s)) (x s))
    (hf : ∀ s ∈ Set.uIcc a b, 0 < f (x s))
    (hμ₁ : ∀ s ∈ Set.uIcc a b, 0 < μ₁ (x s)) (hμ₂ : ∀ s ∈ Set.uIcc a b, 0 < μ₂ (x s))
    (hk₁ : ContinuousOn (fun s => W₁ (x s) (x' s) / c ^ 2) (Set.uIcc a b))
    (hk₂ : ContinuousOn (fun s => W₂ (x s) (x' s) / c ^ 2) (Set.uIcc a b)) :
    Real.log ((μ₁ (x b) / μ₂ (x b)) / (μ₁ (x a) / μ₂ (x a))) =
      ∫ s in a..b, (W₁ (x s) (x' s) - W₂ (x s) (x' s)) / c ^ 2 := by
  sorry

/-- U-1R (e): for pure modes with the same whole numbers at two places, the ratio of the
frequencies is the same exactly when the ratio of the energies is. -/
theorem mode_ratio_same_iff (n₁ n₂ sP sQ E₁P E₂P ω₁P ω₂P E₁Q E₂Q ω₁Q ω₂Q : ℝ)
    (hsP : sP ≠ 0) (hsQ : sQ ≠ 0) (hn₁ : n₁ ≠ 0) (hn₂ : n₂ ≠ 0)
    (hωP : ω₂P ≠ 0) (hωQ : ω₂Q ≠ 0)
    (h₁P : E₁P = n₁ * sP * ω₁P) (h₂P : E₂P = n₂ * sP * ω₂P)
    (h₁Q : E₁Q = n₁ * sQ * ω₁Q) (h₂Q : E₂Q = n₂ * sQ * ω₂Q) :
    ω₁P / ω₂P = ω₁Q / ω₂Q ↔ E₁P / E₂P = E₁Q / E₂Q := by
  sorry

/-- U-1R (a′), at one place: equal holding forces per unit rest amount exactly when the
derivative of the difference of the logarithms of the two entries is zero there. -/
theorem same_holding_iff_ratio_stationary {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    (f μ₁ μ₂ : E → ℝ) (W₁ W₂ : E →L[ℝ] ℝ) (c : ℝ) (x : E) (hc : c ≠ 0)
    (h₁ : HasFDerivAt (fun y => f y * μ₁ y) ((f x * μ₁ x / c ^ 2) • W₁) x)
    (h₂ : HasFDerivAt (fun y => f y * μ₂ y) ((f x * μ₂ x / c ^ 2) • W₂) x)
    (e₁ : f x * μ₁ x ≠ 0) (e₂ : f x * μ₂ x ≠ 0) :
    W₁ = W₂ ↔ fderiv ℝ (fun y => Real.log (f y * μ₁ y) - Real.log (f y * μ₂ y)) x = 0 := by
  sorry

/-- U-1R (c′), on an open preconnected set. -/
theorem same_holding_on_connected_iff {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    (f μ₁ μ₂ : E → ℝ) (W₁ W₂ : E → E →L[ℝ] ℝ) (c : ℝ) (s : Set E) (hc : c ≠ 0)
    (hs : IsOpen s) (hconn : IsPreconnected s)
    (h₁ : ∀ x ∈ s, HasFDerivAt (fun y => f y * μ₁ y) ((f x * μ₁ x / c ^ 2) • W₁ x) x)
    (h₂ : ∀ x ∈ s, HasFDerivAt (fun y => f y * μ₂ y) ((f x * μ₂ x / c ^ 2) • W₂ x) x)
    (e₁ : ∀ x ∈ s, f x * μ₁ x ≠ 0) (e₂ : ∀ x ∈ s, f x * μ₂ x ≠ 0) :
    (∀ x ∈ s, W₁ x = W₂ x) ↔
      ∀ x ∈ s, ∀ y ∈ s, Real.log (f x * μ₁ x) - Real.log (f x * μ₂ x) =
        Real.log (f y * μ₁ y) - Real.log (f y * μ₂ y) := by
  sorry

/-- U-1R (d), the general counterexample in every real normed space of places (CU-14): a probe of
rest amount `ρ · μ` meets the balance with the holding force `W + (c²/ρ) ρ′`. -/
theorem balance_for_every_ratio_anySpace {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    (f μ ρ : E → ℝ) (W ρ' : E →L[ℝ] ℝ) (c : ℝ) (x : E) (hc : c ≠ 0)
    (h : HasFDerivAt (fun y => f y * μ y) ((f x * μ x / c ^ 2) • W) x)
    (hρ : HasFDerivAt ρ ρ' x) (hρx : ρ x ≠ 0) :
    HasFDerivAt (fun y => f y * (ρ y * μ y))
      ((f x * (ρ x * μ x) / c ^ 2) • (W + (c ^ 2 / ρ x) • ρ')) x := by
  sorry

end Round2Units
