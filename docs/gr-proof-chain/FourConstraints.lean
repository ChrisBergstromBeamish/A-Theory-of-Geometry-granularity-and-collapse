import Mathlib

/-!
# The four constraints, each from the conservation of the amount of energy

Written 9 December 2026 (msg_1806) for the four constraints of the page "Requirements of a Theory of
General Relativity". New and self-contained: Mathlib only, nothing from the older library.
No `sorry`, no `admit`, no axiom declaration.
-/

namespace FourConstraints

open scoped InnerProductSpace

/-- **Constraint 1, the falling shell.** The amount inside, in A's units: the rest amounts `m`, the kinetic
energy's amount `K T / C²` and the curvature's amount `Mc T`. It is the same at every moment exactly when, at
every moment, the curvature's amount has changed by minus the change of the kinetic energy's amount:
`ΔM_curvature = −ΔK_G / C²`. Any number of bodies: `m` and `K` are their totals. -/
theorem constraint1 (C m : ℝ) (K Mc : ℝ → ℝ) :
    (∀ T, m + K T / C ^ 2 + Mc T = m + K 0 / C ^ 2 + Mc 0) ↔
      ∀ T, Mc T - Mc 0 = -(K T - K 0) / C ^ 2 := by
  constructor
  · intro h T
    have h1 := h T
    have h2 : -(K T - K 0) / C ^ 2 = K 0 / C ^ 2 - K T / C ^ 2 := by ring
    rw [h2]
    linarith
  · intro h T
    have h1 := h T
    have h2 : -(K T - K 0) / C ^ 2 = K 0 / C ^ 2 - K T / C ^ 2 := by ring
    rw [h2] at h1
    linarith

/-- **Constraint 2, the electrons flying apart.** Kinds of energy `ι` (rest energy, kinetic energy, every
potential energy, light: any number of kinds), each entering the source with a weight `c i`. The source
`∑ c i * E i` is the same for every way `E` of dividing one total among the kinds exactly when every kind has
the same weight. -/
theorem constraint2 {ι : Type*} [Fintype ι] [DecidableEq ι] (c : ι → ℝ) :
    (∀ E E' : ι → ℝ, ∑ i, E i = ∑ i, E' i → ∑ i, c i * E i = ∑ i, c i * E' i) ↔
      ∀ i j, c i = c j := by
  constructor
  · intro h i j
    have h1 := h (fun k => if k = i then 1 else 0) (fun k => if k = j then 1 else 0) (by simp)
    simpa using h1
  · intro h E E' hE
    rcases isEmpty_or_nonempty ι with hι | ⟨⟨i₀⟩⟩
    · simp
    · have hc : ∀ k, c k = c i₀ := fun k => h k i₀
      simp only [hc]
      rw [← Finset.mul_sum, ← Finset.mul_sum, hE]

/-- **Constraint 2, its consequence.** With the kinetic energy's weight 1 (its amount is K/C²), every kind of
energy has weight 1: every potential energy enters the source as U/C². -/
theorem constraint2_weight_one {ι : Type*} [Fintype ι] [DecidableEq ι] (c : ι → ℝ) (kin : ι)
    (hkin : c kin = 1)
    (h : ∀ E E' : ι → ℝ, ∑ i, E i = ∑ i, E' i → ∑ i, c i * E i = ∑ i, c i * E' i) :
    ∀ i, c i = 1 :=
  fun i => ((constraint2 c).1 h i kin).trans hkin

/-- **Constraint 3, the two carrier pigeons.** `K` is the kinetic energy of a fall from rest: zero up to the
moment `T₀`, not zero on an interval after it. The kinetic energy's contribution arrives after the delay `τ₁`,
the curvature's after `τ₂`. They balance at every moment exactly when the delays are equal. One fall is enough,
so this holds for every admissible course of energy conversion that contains a fall from rest. -/
theorem constraint3 (K : ℝ → ℝ) (T₀ δ : ℝ) (hδ : 0 < δ)
    (hrest : ∀ t, t ≤ T₀ → K t = 0) (hfall : ∀ t, T₀ < t → t < T₀ + δ → K t ≠ 0) (τ₁ τ₂ : ℝ) :
    (∀ T, K (T - τ₁) - K (T - τ₂) = 0) ↔ τ₁ = τ₂ := by
  constructor
  · intro h
    by_contra hne
    rcases lt_or_gt_of_ne hne with hlt | hlt
    · have hs0 : 0 < min δ (τ₂ - τ₁) := lt_min hδ (by linarith)
      have hsδ : min δ (τ₂ - τ₁) ≤ δ := min_le_left _ _
      have hsτ : min δ (τ₂ - τ₁) ≤ τ₂ - τ₁ := min_le_right _ _
      have h1 := h (T₀ + τ₁ + min δ (τ₂ - τ₁) / 2)
      have hA : K (T₀ + τ₁ + min δ (τ₂ - τ₁) / 2 - τ₁) ≠ 0 :=
        hfall _ (by linarith) (by linarith)
      have hB : K (T₀ + τ₁ + min δ (τ₂ - τ₁) / 2 - τ₂) = 0 := hrest _ (by linarith)
      rw [hB, sub_zero] at h1
      exact hA h1
    · have hs0 : 0 < min δ (τ₁ - τ₂) := lt_min hδ (by linarith)
      have hsδ : min δ (τ₁ - τ₂) ≤ δ := min_le_left _ _
      have hsτ : min δ (τ₁ - τ₂) ≤ τ₁ - τ₂ := min_le_right _ _
      have h1 := h (T₀ + τ₂ + min δ (τ₁ - τ₂) / 2)
      have hA : K (T₀ + τ₂ + min δ (τ₁ - τ₂) / 2 - τ₂) ≠ 0 :=
        hfall _ (by linarith) (by linarith)
      have hB : K (T₀ + τ₂ + min δ (τ₁ - τ₂) / 2 - τ₁) = 0 := hrest _ (by linarith)
      rw [hB, zero_sub, neg_eq_zero] at h1
      exact hA h1
  · rintro rfl T
    simp

/-- **Constraint 4, the two-particle experiment.** `p` is the arrangement of all the particles at the moment T,
a point of the space of arrangements `V` (any number of particles). `U` is the complete potential energy, a
function of the arrangement alone, with gradient `g` at `p`. `F` is what acts at T: whatever the law makes it
depend on (earlier places included), but not on the present velocities. The amount of energy is conserved at T,
`dK/dT + dU/dT = ⟪F, v⟫ + dU(p)(v) = 0`, for every velocity `v` the particles can have at T, exactly when
`F = −g`: the force set by the arrangement at that moment. So any `F` set by earlier places with `F ≠ −g` breaks
the conservation of the amount of energy for some velocity. -/
theorem constraint4 {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    (U : V → ℝ) (p g F : V) (hg : ∀ v, fderiv ℝ U p v = ⟪g, v⟫_ℝ) :
    (∀ v : V, ⟪F, v⟫_ℝ + fderiv ℝ U p v = 0) ↔ F = -g := by
  constructor
  · intro h
    have h1 := h (F + g)
    rw [hg, ← inner_add_left, inner_self_eq_zero] at h1
    exact eq_neg_of_add_eq_zero_left h1
  · rintro rfl v
    rw [hg, inner_neg_left, neg_add_cancel]

end FourConstraints

#print axioms FourConstraints.constraint1
#print axioms FourConstraints.constraint2
#print axioms FourConstraints.constraint2_weight_one
#print axioms FourConstraints.constraint3
#print axioms FourConstraints.constraint4
