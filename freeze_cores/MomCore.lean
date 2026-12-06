import Mathlib

/-! EDIT-MOM: the pure-mathematics cores of the momentum cards, copied by make_core_only.py from cards_split_scratch.lean (scratch; `lake env lean` only). -/

-- BEGIN CORE
namespace MomCore

open Finset

section Reweight

variable {V : Type*} [AddCommGroup V] [Module ℝ V]
variable {Ω : Type*} [Fintype Ω] [DecidableEq Ω]

/-- Core of card M-2. Weights `P` summing to one, a factor `g` that is `0` on `R` and `1` off `R`,
`ρ = Σ_{o ∈ R} P o` strictly between `0` and `1`: the mean of `X` under the reweighted weights
`P g / Σ P g` minus the mean under `P` is `−(ρ/(1 − ρ)) (ρ⁻¹ Σ_R P X − Σ P X)`. -/
theorem mean_after_zero_one_reweight (P g : Ω → ℝ) (R : Finset Ω) (X : Ω → V)
    (norm : ∑ o, P o = 1) (hR : ∀ o ∈ R, g o = 0) (hK : ∀ o ∉ R, g o = 1)
    (hρ0 : 0 < ∑ o ∈ R, P o) (hρ1 : ∑ o ∈ R, P o < 1) :
    ∑ o, (P o * g o / ∑ b, P b * g b) • X o - ∑ o, P o • X o =
      -((∑ o ∈ R, P o) / (1 - ∑ o ∈ R, P o)) •
        ((∑ o ∈ R, P o)⁻¹ • ∑ o ∈ R, P o • X o - ∑ o, P o • X o) := by
  have hg : ∀ o, P o * g o = P o - if o ∈ R then P o else 0 := by
    intro o
    by_cases h : o ∈ R
    · simp [h, hR o h]
    · simp [h, hK o h]
  have hgX : ∀ o, (P o * g o) • X o = P o • X o - if o ∈ R then P o • X o else 0 := by
    intro o
    by_cases h : o ∈ R
    · simp [h, hR o h]
    · simp [h, hK o h]
  have hS : ∑ o, P o * g o = 1 - ∑ o ∈ R, P o := by
    rw [Finset.sum_congr rfl fun o _ => hg o, Finset.sum_sub_distrib, norm,
      Finset.sum_ite_mem, Finset.univ_inter]
  have hSX : ∑ o, (P o * g o) • X o = ∑ o, P o • X o - ∑ o ∈ R, P o • X o := by
    rw [Finset.sum_congr rfl fun o _ => hgX o, Finset.sum_sub_distrib, Finset.sum_ite_mem,
      Finset.univ_inter]
  have h1 : ∑ o, (P o * g o / ∑ b, P b * g b) • X o =
      (∑ b, P b * g b)⁻¹ • ∑ o, (P o * g o) • X o := by
    rw [Finset.smul_sum]
    refine Finset.sum_congr rfl fun o _ => ?_
    rw [smul_smul]
    congr 1
    ring
  rw [h1, hS, hSX]
  generalize hρ : ∑ o ∈ R, P o = ρ at hρ0 hρ1 ⊢
  generalize hA : ∑ o ∈ R, P o • X o = A
  generalize hx : ∑ o, P o • X o = x
  have hne : (1 - ρ) ≠ 0 := (sub_pos.mpr hρ1).ne'
  have hc : (1 - ρ)⁻¹ * (1 - ρ) = 1 := inv_mul_cancel₀ hne
  have hAm : A = ρ • (ρ⁻¹ • A) := by rw [smul_smul, mul_inv_cancel₀ hρ0.ne', one_smul]
  generalize hm : ρ⁻¹ • A = m at hAm
  rw [hAm]
  have key : (1 - ρ)⁻¹ - 1 = ρ * (1 - ρ)⁻¹ := by linear_combination hc
  rw [div_eq_mul_inv]
  calc (1 - ρ)⁻¹ • (x - ρ • m) - x = ((1 - ρ)⁻¹ - 1) • x - ((1 - ρ)⁻¹ * ρ) • m := by module
    _ = (ρ * (1 - ρ)⁻¹) • x - ((1 - ρ)⁻¹ * ρ) • m := by rw [key]
    _ = -(ρ * (1 - ρ)⁻¹) • (m - x) := by module

/-- Core of card M-3. The same weights with `P ≥ 0`, any `D > 0` and any `Y`: the ratio
`Σ Q Y / Σ Q D` under the reweighted weights `Q = P g / Σ P g` minus the ratio under `P` is
`−(ρ̃/(1 − ρ̃)) (Ỹ_R − Y₀)`, with `ρ̃ = Σ_R P D / Σ P D` and `Ỹ_R = Σ_R P Y / Σ_R P D`. -/
theorem ratio_mean_after_zero_one_reweight (P g D : Ω → ℝ) (Y : Ω → V) (R : Finset Ω)
    (nonneg : ∀ o, 0 ≤ P o) (norm : ∑ o, P o = 1) (hD : ∀ o, 0 < D o)
    (hR : ∀ o ∈ R, g o = 0) (hK : ∀ o ∉ R, g o = 1)
    (hρ0 : 0 < ∑ o ∈ R, P o) (hρ1 : ∑ o ∈ R, P o < 1) :
    let Q : Ω → ℝ := fun o => P o * g o / ∑ b, P b * g b
    let ρt : ℝ := (∑ o ∈ R, P o * D o) / ∑ o, P o * D o
    (∑ o, Q o * D o)⁻¹ • ∑ o, Q o • Y o - (∑ o, P o * D o)⁻¹ • ∑ o, P o • Y o =
      -(ρt / (1 - ρt)) • ((∑ o ∈ R, P o * D o)⁻¹ • ∑ o ∈ R, P o • Y o -
        (∑ o, P o * D o)⁻¹ • ∑ o, P o • Y o) := by
  sorry

end Reweight

section Wedge

variable {d : ℕ}

/-- The wedge `u ∧ v` in `d` coordinates, the antisymmetric array `u_i v_j − u_j v_i`. -/
def wedge (u v : Fin d → ℝ) : Matrix (Fin d) (Fin d) ℝ := fun i j => u i * v j - u j * v i

theorem wedge_smul_right (c : ℝ) (u w : Fin d → ℝ) : wedge u (c • w) = c • wedge u w := by
  ext i j
  simp only [wedge, Pi.smul_apply, Matrix.smul_apply, smul_eq_mul]
  ring

theorem wedge_zero_left (w : Fin d → ℝ) : wedge 0 w = 0 := by
  ext i j
  simp [wedge]

theorem wedge_sum_left {ι : Type*} (s : Finset ι) (f : ι → Fin d → ℝ) (w : Fin d → ℝ) :
    wedge (∑ a ∈ s, f a) w = ∑ a ∈ s, wedge (f a) w := by
  ext i j
  simp only [wedge, Finset.sum_apply, Matrix.sum_apply, Finset.sum_mul, Finset.sum_sub_distrib]

theorem wedge_sum_right {ι : Type*} (s : Finset ι) (u : Fin d → ℝ) (f : ι → Fin d → ℝ) :
    wedge u (∑ a ∈ s, f a) = ∑ a ∈ s, wedge u (f a) := by
  ext i j
  simp only [wedge, Finset.sum_apply, Matrix.sum_apply, Finset.mul_sum, Finset.sum_sub_distrib]

/-- Core of card M-4, the identity. Weights `E` with `Σ E ≠ 0`, points `xbar`, `m`, and
`Δ a = −k (m a − xbar a)`: the weighted wedge sum about any `O` is
`−k [S + (Σ E) (X₀ − O) ∧ (X_R − X₀)]`. -/
theorem weighted_wedge_sum_identity {ι : Type*} [Fintype ι] (E : ι → ℝ)
    (xbar m Δ : ι → Fin d → ℝ) (k : ℝ) (hΔ : ∀ a, Δ a = -k • (m a - xbar a))
    (hE : (∑ a, E a) ≠ 0) (O : Fin d → ℝ) :
    let X₀ := (∑ a, E a)⁻¹ • ∑ a, E a • xbar a
    let XR := (∑ a, E a)⁻¹ • ∑ a, E a • m a
    let S := ∑ a, E a • wedge (xbar a - X₀) (m a - X₀)
    ∑ a, E a • wedge (xbar a - O) (Δ a) = -k • (S + (∑ a, E a) • wedge (X₀ - O) (XR - X₀)) := by
  intro X₀ XR S
  have hX : (∑ a, E a) • X₀ = ∑ a, E a • xbar a := by
    simp only [X₀, smul_smul, mul_inv_cancel₀ hE, one_smul]
  have hR : (∑ a, E a) • XR = ∑ a, E a • m a := by
    simp only [XR, smul_smul, mul_inv_cancel₀ hE, one_smul]
  have hc : ∑ a, E a • (xbar a - X₀) = 0 := by
    simp only [smul_sub, Finset.sum_sub_distrib, ← Finset.sum_smul, hX, sub_self]
  have hm : ∑ a, E a • (m a - X₀) = (∑ a, E a) • (XR - X₀) := by
    simp only [smul_sub, Finset.sum_sub_distrib, ← Finset.sum_smul, hR]
  have hterm : ∀ a, E a • wedge (xbar a - O) (Δ a) =
      -k • (E a • wedge (xbar a - X₀) (m a - X₀) + wedge (E a • (xbar a - X₀)) (X₀ - O) +
        wedge (X₀ - O) (E a • (m a - X₀))) := by
    intro a
    rw [hΔ a]
    ext i j
    simp only [wedge, Matrix.smul_apply, Matrix.add_apply, Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
    ring
  have hB : ∑ a, wedge (E a • (xbar a - X₀)) (X₀ - O) = 0 := by
    have h := wedge_sum_left Finset.univ (fun a => E a • (xbar a - X₀)) (X₀ - O)
    rw [hc, wedge_zero_left] at h
    exact h.symm
  have hC : ∑ a, wedge (X₀ - O) (E a • (m a - X₀)) = (∑ a, E a) • wedge (X₀ - O) (XR - X₀) := by
    have h := wedge_sum_right Finset.univ (X₀ - O) (fun a => E a • (m a - X₀))
    rw [hm, wedge_smul_right] at h
    exact h.symm
  rw [Finset.sum_congr rfl fun a _ => hterm a, ← Finset.smul_sum, Finset.sum_add_distrib,
    Finset.sum_add_distrib, hB, hC, add_zero]

/-- Core of card M-4, the lemma. In at least two coordinates, `A + (P − O) ∧ w = 0` for every `O`
exactly when `A = 0` and `w = 0`. -/
theorem wedge_every_point_iff (A : Matrix (Fin d) (Fin d) ℝ) (P w : Fin d → ℝ) (hd : 2 ≤ d) :
    (∀ O : Fin d → ℝ, A + wedge (P - O) w = 0) ↔ (A = 0 ∧ w = 0) := by
  constructor
  · intro h
    have h0 : wedge (P - P) w = 0 := by
      ext i j
      simp [wedge]
    have hA : A = 0 := by
      have h1 := h P
      rwa [h0, add_zero] at h1
    refine ⟨hA, ?_⟩
    have hz : ∀ i j : Fin d, j ≠ i → w j = 0 := by
      intro i j hji
      have h1 := h (P - Pi.single i 1)
      rw [hA, zero_add] at h1
      have h2 := congrFun (congrFun h1 i) j
      simpa [wedge, Pi.single_apply, hji] using h2
    funext j
    let i0 : Fin d := ⟨0, by omega⟩
    let i1 : Fin d := ⟨1, by omega⟩
    by_cases hj : j = i0
    · have hne : j ≠ i1 := by
        rw [hj]
        intro h'
        have := congrArg Fin.val h'
        simp [i0, i1] at this
      exact hz i1 j hne
    · exact hz i0 j hj
  · rintro ⟨rfl, rfl⟩ O
    ext i j
    simp [wedge]

/-- Core of card M-4, the two conditions. With `k ≠ 0`, `Σ E ≠ 0` and `2 ≤ d`: the weighted wedge
sum is zero about every `O` exactly when `X_R = X₀` and `S = 0`. -/
theorem weighted_wedge_sum_zero_every_point_iff {ι : Type*} [Fintype ι] (E : ι → ℝ)
    (xbar m Δ : ι → Fin d → ℝ) (k : ℝ) (hk : k ≠ 0) (hΔ : ∀ a, Δ a = -k • (m a - xbar a))
    (hE : (∑ a, E a) ≠ 0) (hd : 2 ≤ d) :
    let X₀ := (∑ a, E a)⁻¹ • ∑ a, E a • xbar a
    let XR := (∑ a, E a)⁻¹ • ∑ a, E a • m a
    let S := ∑ a, E a • wedge (xbar a - X₀) (m a - X₀)
    (∀ O : Fin d → ℝ, ∑ a, E a • wedge (xbar a - O) (Δ a) = 0) ↔ (XR = X₀ ∧ S = 0) := by
  intro X₀ XR S
  have key : ∀ O, ∑ a, E a • wedge (xbar a - O) (Δ a) =
      -k • (S + wedge (X₀ - O) ((∑ a, E a) • (XR - X₀))) := by
    intro O
    rw [wedge_smul_right]
    exact weighted_wedge_sum_identity E xbar m Δ k hΔ hE O
  simp only [key, smul_eq_zero, neg_eq_zero, hk, false_or]
  rw [wedge_every_point_iff S X₀ _ hd, smul_eq_zero, sub_eq_zero]
  simp [hE, and_comm]

/-- Core of card M-4b. On `Fin N → Bool` with the product weights of `α` and `1 − α`, reweighted by
the indicator that `a ↦ p (a + [o a])` is injective, and positive `w` with
`Σ w a (p (a + 1) − p a) = 0`: the `w`-weighted means agree before and after, and the `w`-weighted
wedge sum about every `O` is `−(β − α) Σ w a p a ∧ p (a + 1)`, `β = α^N / (α^N + (1 − α)^N)`. -/
theorem cyclic_shift_injective_reweight {N : ℕ} [NeZero N] (hN : 3 ≤ N) (p : Fin N → Fin d → ℝ)
    (hp : Function.Injective p) (α : ℝ) (hα0 : 0 < α) (hα1 : α < 1) (w : Fin N → ℝ)
    (hw : ∀ a, 0 < w a) (hbal : ∑ a, w a • (p (a + 1) - p a) = 0) :
    let q : (Fin N → Bool) → Fin N → Fin d → ℝ := fun o a => p (a + if o a then 1 else 0)
    let P : (Fin N → Bool) → ℝ := fun o => ∏ a, (if o a then 1 - α else α)
    let h : (Fin N → Bool) → ℝ := fun o => if Function.Injective (q o) then 1 else 0
    let Q : (Fin N → Bool) → ℝ := fun o => P o * h o / ∑ b, P b * h b
    let u : Fin N → Fin d → ℝ := fun a => ∑ o, P o • q o a
    let v : Fin N → Fin d → ℝ := fun a => ∑ o, Q o • q o a
    let β : ℝ := α ^ N / (α ^ N + (1 - α) ^ N)
    (∑ a, w a • v a = ∑ a, w a • u a) ∧
      ∀ O : Fin d → ℝ, ∑ a, w a • wedge (u a - O) (v a - u a) =
        -(β - α) • ∑ a, w a • wedge (p a) (p (a + 1)) := by
  sorry

/-- Core of card M-4b′ (the companion the check names). For every `N ≥ 3` and `d ≥ 2` there is an
injective `p` with `(β − α) Σ_a p a ∧ p (a + 1) ≠ 0` for every `α ∈ (0, 1)`, `α ≠ 1/2`. -/
theorem cyclic_member_nonzero {N : ℕ} [NeZero N] (hN : 3 ≤ N) (hd : 2 ≤ d) :
    ∃ p : Fin N → Fin d → ℝ, Function.Injective p ∧
      ∀ α : ℝ, 0 < α → α < 1 → α ≠ 1 / 2 →
        (α ^ N / (α ^ N + (1 - α) ^ N) - α) • ∑ a : Fin N, wedge (p a) (p (a + 1)) ≠ 0 := by
  sorry

/-- Core of card M-4c (the check's statement). For every `N ≥ 3`, `d ≥ 2`, positive `E`, points
`xbar` not all equal and `ρ ∈ (0, 1)`: a non-injective `m` and an injective `y` with
`ρ m a + (1 − ρ) y a = xbar a`, `Σ E m = Σ E xbar` and a nonzero weighted wedge sum `S`. -/
theorem two_point_split_nonzero_wedge {N : ℕ} (hN : 3 ≤ N) (hd : 2 ≤ d)
    (E : Fin N → ℝ) (hE : ∀ a, 0 < E a) (xbar : Fin N → Fin d → ℝ) (hx : ∃ a b, xbar a ≠ xbar b)
    (ρ : ℝ) (hρ0 : 0 < ρ) (hρ1 : ρ < 1) :
    let X₀ := (∑ a, E a)⁻¹ • ∑ a, E a • xbar a
    ∃ m y : Fin N → Fin d → ℝ,
      ¬ Function.Injective m ∧ Function.Injective y ∧
      (∀ a, ρ • m a + (1 - ρ) • y a = xbar a) ∧
      (∑ a, E a • m a = ∑ a, E a • xbar a) ∧
      (∑ a, E a • wedge (xbar a - X₀) (m a - X₀)) ≠ 0 := by
  sorry

end Wedge

section Deriv

variable {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]
variable {Ω : Type*} [Fintype Ω] [DecidableEq Ω]

/-- Core of card M-5. With `x a o` differentiable at `t`: the `E`-weighted derivative of the means
under the reweighted weights minus under `P` is `−(ρ/(1 − ρ))` times the derivative of
`Σ_a E a (ρ⁻¹ Σ_R P x − Σ P x)`. -/
theorem deriv_mean_after_zero_one_reweight {ι : Type*} [Fintype ι] (P g : Ω → ℝ) (R : Finset Ω)
    (x : ι → Ω → ℝ → V) (E : ι → ℝ) (t : ℝ)
    (norm : ∑ o, P o = 1) (hR : ∀ o ∈ R, g o = 0) (hK : ∀ o ∉ R, g o = 1)
    (hρ0 : 0 < ∑ o ∈ R, P o) (hρ1 : ∑ o ∈ R, P o < 1)
    (hdiff : ∀ a o, DifferentiableAt ℝ (x a o) t) :
    ∑ a, E a • deriv (fun s => ∑ o, (P o * g o / ∑ b, P b * g b) • x a o s) t
      - ∑ a, E a • deriv (fun s => ∑ o, P o • x a o s) t =
      -((∑ o ∈ R, P o) / (1 - ∑ o ∈ R, P o)) •
        deriv (fun s => ∑ a, E a • ((∑ o ∈ R, P o)⁻¹ • ∑ o ∈ R, P o • x a o s -
          ∑ o, P o • x a o s)) t := by
  sorry

end Deriv

section Trig

/-- Core of card M-1. For `a : Fin (m + 2) → ℂ` with every `a k ≠ 0`, the set of
`φ : Fin (m + 1) → ℝ` at which `‖a 0 + Σ_k a (k + 1) e^{i φ_k}‖²` is an integer has volume zero. -/
theorem sq_norm_trig_sum_int_null {m : ℕ} (a : Fin (m + 2) → ℂ) (ha : ∀ k, a k ≠ 0) :
    MeasureTheory.volume {φ : Fin (m + 1) → ℝ |
      ∃ n : ℤ, ‖a 0 + ∑ k : Fin (m + 1), a k.succ * Complex.exp (φ k * Complex.I)‖ ^ 2 = n} = 0 := by
  sorry

end Trig

end MomCore
-- END CORE

#print axioms MomCore.mean_after_zero_one_reweight
#print axioms MomCore.weighted_wedge_sum_identity
#print axioms MomCore.wedge_every_point_iff
#print axioms MomCore.weighted_wedge_sum_zero_every_point_iff
