import Mathlib
import CollapseFromObservation.Momentum

/-!
# DERIVE-MOM: the card statements, scratch (compiled with `lake env lean` only; not a library file)

Each statement is a card of `MOMENTUM_GENERAL.md`, section 4. Where a proof is written here it was
written to show that the statement is frozen-ready; the Lean writer decides what is kept. Docstrings
are narrative only; the statement of each theorem is the mathematics.
-/

open Finset

namespace DeriveMom

open CollapseFromObservation.Momentum

section Filter

variable {V : Type*} [AddCommGroup V] [Module ℝ V]
variable {Ω : Type*} [Fintype Ω] [DecidableEq Ω]

/-- The removed share `ρ = Σ_{o ∈ R} P o`. -/
def removedShare (P : Ω → ℝ) (R : Finset Ω) : ℝ := ∑ o ∈ R, P o

/-- The mean of `X` over the removed options, `ρ⁻¹ Σ_{o ∈ R} P o • X o`. -/
noncomputable def removedMean (P : Ω → ℝ) (R : Finset Ω) (X : Ω → V) : V :=
  (removedShare P R)⁻¹ • ∑ o ∈ R, P o • X o

/-- **Card M-2, `filtered_centre_every_body`.** For ANY joint odds `P₀` on any finite set of options
(no product), any quantity `X` of the option with values in any real vector space (a body's place,
the energy-scaled place, a momentum, a moment), and a filter that removes the options of `R` and
keeps every other: the mean after minus the mean before is `−(ρ/(1 − ρ)) (m − x̄)`. -/
theorem filtered_centre_every_body {P₀ P₁ g : Ω → ℝ} (R : Finset Ω) (X : Ω → V)
    (norm : ∑ o, P₀ o = 1)
    (removed : ∀ o ∈ R, g o = 0) (kept : ∀ o ∉ R, g o = 1)
    (filt : ∀ o, P₁ o = P₀ o * g o / ∑ b, P₀ b * g b)
    (hρ1 : removedShare P₀ R < 1) (hρ0 : 0 < removedShare P₀ R) :
    mean P₁ X - mean P₀ X =
      -(removedShare P₀ R / (1 - removedShare P₀ R)) • (removedMean P₀ R X - mean P₀ X) := by
  have hg : ∀ o, P₀ o * g o = P₀ o - if o ∈ R then P₀ o else 0 := by
    intro o
    by_cases h : o ∈ R
    · simp [h, removed o h]
    · simp [h, kept o h]
  have hgX : ∀ o, P₀ o • (g o • X o) = P₀ o • X o - if o ∈ R then P₀ o • X o else 0 := by
    intro o
    by_cases h : o ∈ R
    · simp [h, removed o h]
    · simp [h, kept o h]
  have hS : ∑ o, P₀ o * g o = 1 - removedShare P₀ R := by
    rw [Finset.sum_congr rfl fun o _ => hg o, Finset.sum_sub_distrib, norm,
      Finset.sum_ite_mem, Finset.univ_inter]
    rfl
  have hSX : mean P₀ (fun o => g o • X o) = mean P₀ X - ∑ o ∈ R, P₀ o • X o := by
    simp only [mean]
    rw [Finset.sum_congr rfl fun o _ => hgX o, Finset.sum_sub_distrib, Finset.sum_ite_mem,
      Finset.univ_inter]
  have h1ρ : (0 : ℝ) < 1 - removedShare P₀ R := sub_pos.mpr hρ1
  have hlive : 0 < ∑ o, P₀ o * g o := by rw [hS]; exact h1ρ
  have hfm := filtered_mean X hlive filt
  unfold cov at hfm
  rw [hfm, hS, hSX]
  have hR : ∑ o ∈ R, P₀ o • X o = removedShare P₀ R • removedMean P₀ R X := by
    unfold removedMean
    rw [smul_smul, mul_inv_cancel₀ hρ0.ne', one_smul]
  rw [hR]
  have hne : (1 - removedShare P₀ R) ≠ 0 := h1ρ.ne'
  rw [div_eq_mul_inv]
  set ρ := removedShare P₀ R
  set m := removedMean P₀ R X
  set x := mean P₀ X
  have e : (1 - ρ)⁻¹ • (x - ρ • m - (1 - ρ) • x) = (1 - ρ)⁻¹ • (ρ • (x - m)) := by
    congr 1
    module
  rw [e, smul_smul]
  rw [show -(ρ * (1 - ρ)⁻¹) • (m - x) = (ρ * (1 - ρ)⁻¹) • (x - m) by module]
  rw [mul_comm]

/-- The centre of energy of the options under the odds `P`, with amounts that may depend on the
option: `(Σ_o P o D o)⁻¹ • Σ_o P o • N o`, with `D o = Σ_a 𝓔 a o` and `N o = Σ_a 𝓔 a o • x a o`. -/
noncomputable def centreOfEnergyOdds {ι : Type*} [Fintype ι] (P : Ω → ℝ) (𝓔 : ι → Ω → ℝ)
    (x : ι → Ω → V) : V :=
  (∑ o, P o * ∑ a, 𝓔 a o)⁻¹ • ∑ o, P o • ∑ a, 𝓔 a o • x a o

/-- **Card M-3, `centre_of_energy_every_arrangement`.** N bodies of any arrangement, ANY joint odds,
amounts `𝓔 a o > 0` that may depend on the option (each in one named observer's units): the centre
of energy after the filter minus the centre before is `−(ρ̃/(1 − ρ̃)) (X̃_R − X₀)`, where `ρ̃` is the
energy-weighted removed share and `X̃_R` the centre of energy of the removed options. With amounts the
same in every option, `ρ̃ = ρ` and `X̃_R = X_R` (the instance). -/
theorem centre_of_energy_every_arrangement {ι : Type*} [Fintype ι] {P₀ P₁ g : Ω → ℝ}
    (R : Finset Ω) (𝓔 : ι → Ω → ℝ) (x : ι → Ω → V)
    (nonneg : ∀ o, 0 ≤ P₀ o) (norm : ∑ o, P₀ o = 1) (hE : ∀ a o, 0 < 𝓔 a o) [Nonempty ι]
    (removed : ∀ o ∈ R, g o = 0) (kept : ∀ o ∉ R, g o = 1)
    (filt : ∀ o, P₁ o = P₀ o * g o / ∑ b, P₀ b * g b)
    (hρ0 : 0 < removedShare P₀ R) (hρ1 : removedShare P₀ R < 1) :
    let D : Ω → ℝ := fun o => ∑ a, 𝓔 a o
    let N : Ω → V := fun o => ∑ a, 𝓔 a o • x a o
    let ρt : ℝ := (∑ o ∈ R, P₀ o * D o) / ∑ o, P₀ o * D o
    let XtR : V := (∑ o ∈ R, P₀ o * D o)⁻¹ • ∑ o ∈ R, P₀ o • N o
    centreOfEnergyOdds P₁ 𝓔 x - centreOfEnergyOdds P₀ 𝓔 x =
      -(ρt / (1 - ρt)) • (XtR - centreOfEnergyOdds P₀ 𝓔 x) := by
  sorry

end Filter

section Moment

variable {d : ℕ}

/-- The wedge `u ∧ v` in any number `d` of distance coordinates, as the antisymmetric array
`u_i v_j − u_j v_i` (for `d = 3` its three independent entries are the cross product). -/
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

/-- **Card M-4, `moment_of_filter_every_point`, the identity.** For N bodies with amounts `E a`
(one number each), centres `x̄ a`, removed means `m a`, and shifts `Δ a = −k (m a − x̄ a)` (card M-2):
the moment about any point `O` is `−k [S + (Σ E) (X₀ − O) ∧ (X_R − X₀)]`. -/
theorem moment_of_filter_every_point {ι : Type*} [Fintype ι] (E : ι → ℝ) (xbar m Δ : ι → Fin d → ℝ)
    (k : ℝ) (hΔ : ∀ a, Δ a = -k • (m a - xbar a)) (hE : (∑ a, E a) ≠ 0) (O : Fin d → ℝ) :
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

/-- **Card M-4, the lemma both conditions use** (and 3.5 (b)'s moment). In at least two
coordinates: `A + (P − O) ∧ w = 0` for every point `O` exactly when `A = 0` and `w = 0`. -/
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

/-- **Card M-4, the two conditions.** With `k ≠ 0`, `Σ E ≠ 0` and at least two distance
coordinates: the moment is zero about every point exactly when `X_R = X₀` and `S = 0`. -/
theorem moment_zero_every_point_iff {ι : Type*} [Fintype ι] (E : ι → ℝ) (xbar m Δ : ι → Fin d → ℝ)
    (k : ℝ) (hk : k ≠ 0) (hΔ : ∀ a, Δ a = -k • (m a - xbar a)) (hE : (∑ a, E a) ≠ 0)
    (hd : 2 ≤ d) :
    let X₀ := (∑ a, E a)⁻¹ • ∑ a, E a • xbar a
    let XR := (∑ a, E a)⁻¹ • ∑ a, E a • m a
    let S := ∑ a, E a • wedge (xbar a - X₀) (m a - X₀)
    (∀ O : Fin d → ℝ, ∑ a, E a • wedge (xbar a - O) (Δ a) = 0) ↔ (XR = X₀ ∧ S = 0) := by
  intro X₀ XR S
  have key : ∀ O, ∑ a, E a • wedge (xbar a - O) (Δ a) =
      -k • (S + wedge (X₀ - O) ((∑ a, E a) • (XR - X₀))) := by
    intro O
    rw [wedge_smul_right]
    exact moment_of_filter_every_point E xbar m Δ k hΔ hE O
  simp only [key, smul_eq_zero, neg_eq_zero, hk, false_or]
  rw [wedge_every_point_iff S X₀ _ hd, smul_eq_zero, sub_eq_zero]
  simp [hE, and_comm]

/-- **Card M-4b, `second_condition_needed` (the general counterexample).** Every N ≥ 3, any `d ≥ 2`,
any places `p : Fin N → (Fin d → ℝ)` (indices mod N), any `α ∈ (0, 1)`, any amounts `E a > 0` with
`Σ E a • (p (a + 1) − p a) = 0`: body `a` at `p a` with share `α` and at `p (a + 1)` with share
`1 − α`, product odds, every option with two bodies at one place removed. Then the centre of energy
is kept, and for every point `O` the moment is `−(β − α) Σ_a E a • p a ∧ p (a + 1)`, with
`β = α^N / (α^N + (1 − α)^N)`. -/
theorem second_condition_needed {N : ℕ} [NeZero N] (hN : 3 ≤ N) (p : Fin N → Fin d → ℝ)
    (hp : Function.Injective p) (α : ℝ) (hα0 : 0 < α) (hα1 : α < 1) (E : Fin N → ℝ)
    (hE : ∀ a, 0 < E a) (hbal : ∑ a, E a • (p (a + 1) - p a) = 0) :
    let place : (Fin N → Bool) → Fin N → Fin d → ℝ := fun o a => p (a + if o a then 1 else 0)
    let P₀ : (Fin N → Bool) → ℝ := fun o => ∏ a, (if o a then 1 - α else α)
    let g : (Fin N → Bool) → ℝ := fun o => if Function.Injective (place o) then 1 else 0
    let P₁ : (Fin N → Bool) → ℝ := fun o => P₀ o * g o / ∑ b, P₀ b * g b
    let xbar : Fin N → Fin d → ℝ := fun a => mean P₀ (fun o => place o a)
    let x1 : Fin N → Fin d → ℝ := fun a => mean P₁ (fun o => place o a)
    let β : ℝ := α ^ N / (α ^ N + (1 - α) ^ N)
    (∑ a, E a • x1 a = ∑ a, E a • xbar a) ∧
      ∀ O : Fin d → ℝ, ∑ a, E a • wedge (xbar a - O) (x1 a - xbar a) =
        -(β - α) • ∑ a, E a • wedge (p a) (p (a + 1)) := by
  sorry

end Moment

section History

variable {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]
variable {Ω : Type*} [Fintype Ω] [DecidableEq Ω]

/-- **Card M-5, `momentum_of_filter_every_moment`, conjunct (b).** Options are whole histories:
`x a o t` is body `a`'s place at moment `t` in history `o`. With amounts `E a` (one number each) and
the definition `P(t) = Σ_a E a v_a(t) / C²` of the centres' momentum, the momentum after the filter
minus the momentum before is `−k (Σ E / C²) d/dt (X_R − X₀)` at every moment where the histories are
differentiable. Conjunct (a), the shift at every moment with one `k`, is card M-2 at each `t`. -/
theorem momentum_of_filter_every_moment {ι : Type*} [Fintype ι] {P₀ P₁ g : Ω → ℝ}
    (R : Finset Ω) (x : ι → Ω → ℝ → V) (E : ι → ℝ) (C t : ℝ)
    (norm : ∑ o, P₀ o = 1)
    (removed : ∀ o ∈ R, g o = 0) (kept : ∀ o ∉ R, g o = 1)
    (filt : ∀ o, P₁ o = P₀ o * g o / ∑ b, P₀ b * g b)
    (hρ0 : 0 < removedShare P₀ R) (hρ1 : removedShare P₀ R < 1)
    (hdiff : ∀ a o, DifferentiableAt ℝ (x a o) t) :
    let k := removedShare P₀ R / (1 - removedShare P₀ R)
    let mom : (Ω → ℝ) → V := fun P => (C ^ 2)⁻¹ • ∑ a, E a • deriv (fun s => mean P (fun o => x a o s)) t
    let gap : ℝ → V := fun s => ∑ a, E a • (removedMean P₀ R (fun o => x a o s) - mean P₀ (fun o => x a o s))
    mom P₁ - mom P₀ = -k • (C ^ 2)⁻¹ • deriv gap t := by
  sorry

end History

section Phases

/-- **Card M-1, `overlapped_options_null`.** `n = m + 2 ≥ 2` waves on one mode at one place with
amplitudes `a k ≠ 0` and unit `s ≠ 0`: the relative phases (the first wave's phase set to zero) at
which the turning `|Σ a_k e^{iφ_k}|² s` passes the whole-turn test form a set of measure zero. -/
theorem overlapped_options_null {m : ℕ} (a : Fin (m + 2) → ℂ) (ha : ∀ k, a k ≠ 0) {s : ℝ}
    (hs : s ≠ 0) :
    MeasureTheory.volume {φ : Fin (m + 1) → ℝ |
      CollapseFromObservation.WholeTurn s
        (‖a 0 + ∑ k : Fin (m + 1), a k.succ * Complex.exp (φ k * Complex.I)‖ ^ 2 * s)} = 0 := by
  sorry

end Phases

end DeriveMom

#print axioms DeriveMom.filtered_centre_every_body
#print axioms DeriveMom.moment_of_filter_every_point
#print axioms DeriveMom.wedge_every_point_iff
#print axioms DeriveMom.moment_zero_every_point_iff
