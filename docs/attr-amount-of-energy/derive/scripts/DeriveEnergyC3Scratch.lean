import Mathlib
import Quarks.Up.Inertia

/-!
# DERIVE-ENERGY-C3, scratch (no build; `lake -d LEAN\patterns_codex2 env lean` only)

Tests of the steps of
`...\GR-Dec 3\theory_repo\docs\attr-amount-of-energy\derive\DERIVE-ENERGY-C3.md`. Nothing here is
frozen and nothing is a Lean writer's file. Every statement is general: every real inner-product
space of velocities (every direction, any number of distance coordinates), every `C > 0`, every
velocity below `C`, every finite family of stores, each store's coordinates in its own real normed
space, every family of clock rates, every real energy of any sign.
-/

set_option linter.unusedVariables false

open scoped BigOperators InnerProductSpace RealInnerProductSpace
open Finset

namespace DeriveEnergyC3

variable {F : Type*} [NormedAddCommGroup F] [InnerProductSpace ℝ F]

/-- The rate of the clock that moves with the centre at velocity `W`, against the laboratory clock:
`q(W) = √(1 − ‖W‖²/C²)` (SA-5, SR-L8). A definition. -/
noncomputable def cq (C : ℝ) (W : F) : ℝ := Real.sqrt (1 - ‖W‖ ^ 2 / C ^ 2)

lemma rad_pos {C : ℝ} (hC : 0 < C) {V : F} (hV : ‖V‖ < C) : 0 < 1 - ‖V‖ ^ 2 / C ^ 2 := by
  have h1 : ‖V‖ ^ 2 < C ^ 2 := by nlinarith [norm_nonneg V]
  rw [sub_pos, div_lt_one (by positivity)]; exact h1

lemma cq_pos {C : ℝ} (hC : 0 < C) {V : F} (hV : ‖V‖ < C) : 0 < cq C V :=
  Real.sqrt_pos.2 (rad_pos hC hV)

lemma cq_sq {C : ℝ} (hC : 0 < C) {V : F} (hV : ‖V‖ < C) :
    cq C V ^ 2 = 1 - ‖V‖ ^ 2 / C ^ 2 :=
  Real.sq_sqrt (rad_pos hC hV).le

lemma cq_le_one (C : ℝ) (W : F) : cq C W ≤ 1 := by
  unfold cq
  rw [Real.sqrt_le_one]
  have : 0 ≤ ‖W‖ ^ 2 / C ^ 2 := by positivity
  linarith

lemma cq_zero (C : ℝ) : cq C (0 : F) = 1 := by simp [cq]

lemma cq_lt_one {C : ℝ} (hC : 0 < C) {V : F} (hV0 : V ≠ 0) : cq C V < 1 := by
  unfold cq
  rw [Real.sqrt_lt' one_pos]
  have : 0 < ‖V‖ ^ 2 / C ^ 2 := by
    have := norm_pos_iff.2 hV0
    positivity
  linarith

/-! ## Step 1. The momentum of a whole whose stores keep any clocks, from the full action -/

/-- **Step 1** (`carried_stores_deriv` with every store on its own clock `k i`, a function of the
centre's velocity in any real inner-product space). The action `Σᵢ kᵢ(X) L₀ᵢ((1/kᵢ(X)) ẏᵢ)` at fixed
laboratory velocities `ẏᵢ` has derivative `−Σᵢ eᵢ dkᵢ` at `V`, with `eᵢ = Dᵢwᵢ − L₀ᵢ(wᵢ)` the store's
own energy at `wᵢ = (1/kᵢ(V)) ẏᵢ`. -/
theorem centre_momentum_every_clock {ι : Type*} [Fintype ι] {W : ι → Type*}
    [∀ i, NormedAddCommGroup (W i)] [∀ i, NormedSpace ℝ (W i)]
    (L₀ : ∀ i, W i → ℝ) (D : ∀ i, W i →L[ℝ] ℝ) (ydot : ∀ i, W i)
    (k : ι → F → ℝ) (dk : ι → F →L[ℝ] ℝ) (V : F)
    (hk : ∀ i, HasFDerivAt (k i) (dk i) V) (hk0 : ∀ i, k i V ≠ 0)
    (hL : ∀ i, HasFDerivAt (L₀ i) (D i) ((1 / k i V) • ydot i)) :
    HasFDerivAt (fun X => ∑ i, k i X * L₀ i ((1 / k i X) • ydot i))
      (-∑ i, (D i ((1 / k i V) • ydot i) - L₀ i ((1 / k i V) • ydot i)) • dk i) V := by
  have h : ∀ i ∈ (univ : Finset ι), HasFDerivAt (fun X => k i X * L₀ i ((1 / k i X) • ydot i))
      ((L₀ i ((1 / k i V) • ydot i) - D i ((1 / k i V) • ydot i)) • dk i) V := by
    intro i _
    have h1 := Quarks.Up.Inertia.Lemma.own_clock_deriv (L₀ i) (D i) (ydot i) (hk0 i) (hL i)
    exact h1.comp_hasFDerivAt V (hk i)
  have hs := HasFDerivAt.fun_sum h
  convert hs using 1
  rw [← Finset.sum_neg_distrib]
  refine Finset.sum_congr rfl fun i _ => ?_
  ext x
  simp only [ContinuousLinearMap.neg_apply, ContinuousLinearMap.smul_apply, smul_eq_mul]
  ring

/-- **Step 2, one store.** The Legendre terms of a store's own coordinates, with `D` the derivative
of `L₀` at `w = (1/k) ẏ`: `D(ẏ) − k L₀(w) = k (D(w) − L₀(w))`. -/
theorem internal_legendre {W : Type*} [NormedAddCommGroup W] [NormedSpace ℝ W]
    (L₀ : W → ℝ) (D : W →L[ℝ] ℝ) (ydot : W) {k : ℝ} (hk : k ≠ 0) :
    D ydot - k * L₀ ((1 / k) • ydot) = k * (D ((1 / k) • ydot) - L₀ ((1 / k) • ydot)) := by
  have h2 : D ((1 / k) • ydot) = (1 / k) * D ydot := by rw [map_smul, smul_eq_mul]
  rw [h2]
  field_simp

/-- **Step 2.** The energy of the whole, the Legendre transform in every velocity (the centre's and
each store's own coordinates), is `Σᵢ eᵢ (kᵢ(V) − dkᵢ(V))`, `eᵢ = Dᵢ(wᵢ) − L₀ᵢ(wᵢ)`. -/
theorem whole_energy {ι : Type*} [Fintype ι] {W : ι → Type*}
    [∀ i, NormedAddCommGroup (W i)] [∀ i, NormedSpace ℝ (W i)]
    (L₀ : ∀ i, W i → ℝ) (D : ∀ i, W i →L[ℝ] ℝ) (ydot : ∀ i, W i)
    (k : ι → F → ℝ) (dk : ι → F →L[ℝ] ℝ) (V : F) (hk0 : ∀ i, k i V ≠ 0) :
    (∑ i, D i (ydot i)) +
        (-∑ i, (D i ((1 / k i V) • ydot i) - L₀ i ((1 / k i V) • ydot i)) • dk i) V -
        ∑ i, k i V * L₀ i ((1 / k i V) • ydot i) =
      ∑ i, (D i ((1 / k i V) • ydot i) - L₀ i ((1 / k i V) • ydot i)) * (k i V - dk i V) := by
  have h : ∀ i, D i (ydot i) - k i V * L₀ i ((1 / k i V) • ydot i) =
      k i V * (D i ((1 / k i V) • ydot i) - L₀ i ((1 / k i V) • ydot i)) :=
    fun i => internal_legendre (L₀ i) (D i) (ydot i) (hk0 i)
  have hs : (∑ i, D i (ydot i)) - ∑ i, k i V * L₀ i ((1 / k i V) • ydot i) =
      ∑ i, k i V * (D i ((1 / k i V) • ydot i) - L₀ i ((1 / k i V) • ydot i)) := by
    rw [← Finset.sum_sub_distrib]; exact Finset.sum_congr rfl fun i _ => h i
  have hP : (-∑ i, (D i ((1 / k i V) • ydot i) - L₀ i ((1 / k i V) • ydot i)) • dk i) V =
      -∑ i, (D i ((1 / k i V) • ydot i) - L₀ i ((1 / k i V) • ydot i)) * dk i V := by
    rw [ContinuousLinearMap.neg_apply, ContinuousLinearMap.sum_apply]
    simp only [ContinuousLinearMap.smul_apply, smul_eq_mul]
  rw [hP, show ∀ a b c : ℝ, a + -b - c = (a - c) - b from fun a b c => by ring, hs,
    ← Finset.sum_sub_distrib]
  exact Finset.sum_congr rfl fun i _ => by ring

/-! ## Step 3. SA-5's pair is the pair of the one clock function `E₀ q` -/

/-- The derivative of the centre's clock: `dq(V) = −(1/(C² q(V))) ⟪V, ·⟫`. -/
theorem cq_hasFDerivAt {C : ℝ} (hC : 0 < C) {V : F} (hV : ‖V‖ < C) :
    HasFDerivAt (cq C) (-(1 / (C ^ 2 * cq C V)) • innerSL ℝ V) V := by
  have hrad := rad_pos hC hV
  have hg : HasDerivAt (fun r : ℝ => 1 - r / C ^ 2) (-(1 / C ^ 2)) (‖V‖ ^ 2) := by
    have := ((hasDerivAt_id (‖V‖ ^ 2)).div_const (C ^ 2)).const_sub 1
    convert this using 1; simp
  have hs := hg.sqrt hrad.ne'
  have hn : HasFDerivAt (fun W : F => ‖W‖ ^ 2) (2 • innerSL ℝ V) V :=
    (hasStrictFDerivAt_norm_sq V).hasFDerivAt
  have hc := hs.comp_hasFDerivAt V hn
  have hq0 : cq C V ≠ 0 := (cq_pos hC hV).ne'
  have hcoef : -(1 / C ^ 2) / (2 * √(1 - ‖V‖ ^ 2 / C ^ 2)) * 2 = -(1 / (C ^ 2 * cq C V)) := by
    unfold cq at hq0 ⊢
    field_simp
  have hder : (-(1 / C ^ 2) / (2 * √(1 - ‖V‖ ^ 2 / C ^ 2))) • (2 • innerSL ℝ V) =
      -(1 / (C ^ 2 * cq C V)) • innerSL ℝ V := by
    rw [two_nsmul, ← two_smul ℝ (innerSL ℝ V), smul_smul, hcoef]
  rw [hder] at hc
  exact hc

/-- **Step 3.** For every function `K` differentiable at `V` with derivative `dK`, the readings
`H = K(V) − dK(V)`, `P = −dK` are SA-5's for rest energy `E₀` exactly when `K(V) = E₀ q(V)` and
`dK = E₀ dq(V)`. -/
theorem pair_iff {C : ℝ} (hC : 0 < C) {V : F} (hV : ‖V‖ < C) (K : F → ℝ) (dK : F →L[ℝ] ℝ)
    (E₀ : ℝ) :
    (K V - dK V = E₀ / cq C V ∧ -dK = (E₀ / (C ^ 2 * cq C V)) • innerSL ℝ V) ↔
      (K V = E₀ * cq C V ∧ dK = E₀ • (-(1 / (C ^ 2 * cq C V)) • innerSL ℝ V)) := by
  have hq := cq_pos hC hV
  have hq2 := cq_sq hC hV
  have hq0 : cq C V ≠ 0 := hq.ne'
  have hC0 : C ≠ 0 := hC.ne'
  have key : ∀ dK : F →L[ℝ] ℝ, (-dK = (E₀ / (C ^ 2 * cq C V)) • innerSL ℝ V ↔
      dK = E₀ • (-(1 / (C ^ 2 * cq C V)) • innerSL ℝ V)) := by
    intro dK
    constructor
    · intro h
      rw [← neg_neg dK, h, smul_smul]
      ext x
      simp only [ContinuousLinearMap.neg_apply, ContinuousLinearMap.smul_apply, smul_eq_mul]
      ring
    · intro h
      rw [h, smul_smul]
      ext x
      simp only [ContinuousLinearMap.neg_apply, ContinuousLinearMap.smul_apply, smul_eq_mul]
      ring
  have hval : ∀ dK : F →L[ℝ] ℝ, dK = E₀ • (-(1 / (C ^ 2 * cq C V)) • innerSL ℝ V) →
      dK V = -(E₀ / (C ^ 2 * cq C V)) * ‖V‖ ^ 2 := by
    intro dK h
    rw [h]
    simp only [ContinuousLinearMap.smul_apply, innerSL_apply_apply, smul_eq_mul,
      real_inner_self_eq_norm_sq]
    ring
  have hV2 : ‖V‖ ^ 2 = C ^ 2 * (1 - cq C V ^ 2) := by
    rw [hq2]; field_simp; ring
  constructor
  · rintro ⟨hH, hP⟩
    have hd := (key dK).1 hP
    refine ⟨?_, hd⟩
    rw [hval dK hd] at hH
    have e1 : K V = E₀ / cq C V - E₀ * ‖V‖ ^ 2 / (C ^ 2 * cq C V) := by
      rw [← hH]; ring
    rw [e1, hV2]
    field_simp
    ring
  · rintro ⟨hK, hd⟩
    refine ⟨?_, (key dK).2 hd⟩
    rw [hval dK hd, hK, hV2]
    field_simp
    ring

/-! ## Step 4. The two-clock family (any real weights), in every direction -/

/-- **Step 4.** Stores on the centre's clock with weight `χᵢ` and on the laboratory clock with
weight `1 − χᵢ` (any real `χᵢ`): `K = S_on q + S_off`, so `H = S_on/q + S_off`, `P = (S_on/(C²q)) V`.
At every `V ≠ 0` below `C`, with `E₀ = S_on + S_off`: the energy, the momentum and A3-M for the
whole each hold exactly when `S_off = 0`; the invariant holds exactly when `S_on S_off = 0`. -/
theorem two_clock_readings {C : ℝ} (hC : 0 < C) {V : F} (hV : ‖V‖ < C) (hV0 : V ≠ 0)
    (Son Soff : ℝ) :
    (Son / cq C V + Soff = (Son + Soff) / cq C V ↔ Soff = 0) ∧
    ((Son / (C ^ 2 * cq C V)) • V = ((Son + Soff) / (C ^ 2 * cq C V)) • V ↔ Soff = 0) ∧
    ((Son / (C ^ 2 * cq C V)) • V = ((Son / cq C V + Soff) / C ^ 2) • V ↔ Soff = 0) ∧
    ((Son / cq C V + Soff) ^ 2 - C ^ 2 * ‖(Son / (C ^ 2 * cq C V)) • V‖ ^ 2 = (Son + Soff) ^ 2 ↔
      Son * Soff = 0) := by
  have hq := cq_pos hC hV
  have hq2 := cq_sq hC hV
  have hq1 := cq_lt_one hC hV0
  have hq0 : cq C V ≠ 0 := hq.ne'
  have hC0 : C ≠ 0 := hC.ne'
  have hpos : 0 < C ^ 2 * cq C V := by positivity
  refine ⟨?_, ?_, ?_, ?_⟩
  · have e : Son / cq C V + Soff - (Son + Soff) / cq C V = Soff * (1 - 1 / cq C V) := by
      field_simp; ring
    have hne : 1 - 1 / cq C V ≠ 0 := by
      have : 1 < 1 / cq C V := by rw [lt_div_iff₀ hq]; linarith
      linarith
    constructor
    · intro h
      have h0 : Soff * (1 - 1 / cq C V) = 0 := by rw [← e, h, sub_self]
      rcases mul_eq_zero.1 h0 with h1 | h1
      · exact h1
      · exact absurd h1 hne
    · rintro rfl; ring
  · constructor
    · intro h
      have h' : ((Soff / (C ^ 2 * cq C V))) • V = 0 := by
        have := congrArg (fun x => x - (Son / (C ^ 2 * cq C V)) • V) h
        simp only [sub_self] at this
        rw [← sub_smul] at this
        rw [show (Son + Soff) / (C ^ 2 * cq C V) - Son / (C ^ 2 * cq C V) =
          Soff / (C ^ 2 * cq C V) by ring] at this
        exact this.symm
      rcases smul_eq_zero.1 h' with h1 | h1
      · rcases div_eq_zero_iff.1 h1 with h2 | h2
        · exact h2
        · exact absurd h2 hpos.ne'
      · exact absurd h1 hV0
    · rintro rfl; simp
  · constructor
    · intro h
      have h' : (Soff / C ^ 2) • V = 0 := by
        have := congrArg (fun x => x - (Son / (C ^ 2 * cq C V)) • V) h
        simp only [sub_self] at this
        rw [← sub_smul] at this
        rw [show (Son / cq C V + Soff) / C ^ 2 - Son / (C ^ 2 * cq C V) = Soff / C ^ 2 by
          field_simp; ring] at this
        exact this.symm
      rcases smul_eq_zero.1 h' with h1 | h1
      · rcases div_eq_zero_iff.1 h1 with h2 | h2
        · exact h2
        · exact absurd h2 (by positivity)
      · exact absurd h1 hV0
    · rintro rfl
      congr 1
      rw [add_zero, div_div, mul_comm]
  · have hn : ‖(Son / (C ^ 2 * cq C V)) • V‖ ^ 2 = Son ^ 2 / (C ^ 4 * cq C V ^ 2) * ‖V‖ ^ 2 := by
      rw [norm_smul, mul_pow, Real.norm_eq_abs, sq_abs]
      field_simp
    rw [hn]
    have hV2 : ‖V‖ ^ 2 = C ^ 2 * (1 - cq C V ^ 2) := by
      rw [hq2]; field_simp; ring
    have hdiff : (Son / cq C V + Soff) ^ 2 - C ^ 2 * (Son ^ 2 / (C ^ 4 * cq C V ^ 2) * ‖V‖ ^ 2) -
        (Son + Soff) ^ 2 = 2 * Son * Soff * (1 / cq C V - 1) := by
      rw [hV2]
      field_simp
      ring
    constructor
    · intro h
      have h0 : 2 * Son * Soff * (1 / cq C V - 1) = 0 := by rw [← hdiff, h]; ring
      have hne : 1 / cq C V - 1 ≠ 0 := by
        have : 1 < 1 / cq C V := by rw [lt_div_iff₀ hq]; linarith
        linarith
      rcases mul_eq_zero.1 h0 with h1 | h1
      · linarith
      · exact absurd h1 hne
    · intro h
      have : 2 * Son * Soff * (1 / cq C V - 1) = 0 := by
        rw [show 2 * Son * Soff * (1 / cq C V - 1) = 2 * (Son * Soff) * (1 / cq C V - 1) by ring,
          h]; ring
      linarith [hdiff]

/-! ## Step 5. The inertia reading at every velocity below `C`, rest included -/

/-- **Step 5.** At every `V` below `C` (rest included), in a space with a nonzero vector, the
derivative of the momentum map of the on-clock total `S_on` equals the derivative of SA-5's
momentum map for `S_on + S_off` exactly when `S_off = 0`. The derivatives are those of
`finite_speed_tensor`. -/
theorem inertia_reading_iff {C : ℝ} (hC : 0 < C) {V : F} (hV : ‖V‖ < C) (hF : ∃ h : F, h ≠ 0)
    (Son Soff : ℝ) :
    ((Son / (C ^ 2 * √(1 - ‖V‖ ^ 2 / C ^ 2))) • ContinuousLinearMap.id ℝ F +
        (innerSL ℝ V).smulRight ((Son / (C ^ 4 * √(1 - ‖V‖ ^ 2 / C ^ 2) ^ 3)) • V) =
      ((Son + Soff) / (C ^ 2 * √(1 - ‖V‖ ^ 2 / C ^ 2))) • ContinuousLinearMap.id ℝ F +
        (innerSL ℝ V).smulRight (((Son + Soff) / (C ^ 4 * √(1 - ‖V‖ ^ 2 / C ^ 2) ^ 3)) • V)) ↔
      Soff = 0 := by
  have hs := Real.sqrt_pos.2 (rad_pos hC hV)
  set s := √(1 - ‖V‖ ^ 2 / C ^ 2) with hsdef
  constructor
  · intro h
    by_cases hV0 : V = 0
    · obtain ⟨x, hx⟩ := hF
      have := congrArg (fun T : F →L[ℝ] F => T x) h
      simp only [hV0, ContinuousLinearMap.add_apply, ContinuousLinearMap.smul_apply,
        ContinuousLinearMap.id_apply, ContinuousLinearMap.smulRight_apply, map_zero,
        ContinuousLinearMap.zero_apply, smul_zero, add_zero] at this
      have h2 : ((Son + Soff) / (C ^ 2 * s) - Son / (C ^ 2 * s)) • x = 0 := by
        rw [sub_smul, ← this, sub_self]
      rcases smul_eq_zero.1 h2 with h3 | h3
      · have : Soff / (C ^ 2 * s) = 0 := by rw [← h3]; ring
        rcases div_eq_zero_iff.1 this with h4 | h4
        · exact h4
        · exfalso; have : 0 < C ^ 2 * s := by positivity
          linarith
      · exact absurd h3 hx
    · have := congrArg (fun T : F →L[ℝ] F => T V) h
      simp only [ContinuousLinearMap.add_apply, ContinuousLinearMap.smul_apply,
        ContinuousLinearMap.id_apply, ContinuousLinearMap.smulRight_apply, innerSL_apply_apply,
        real_inner_self_eq_norm_sq, smul_smul, ← add_smul] at this
      have h2 : (Soff * (1 / (C ^ 2 * s) + ‖V‖ ^ 2 / (C ^ 4 * s ^ 3))) • V = 0 := by
        have e : Soff * (1 / (C ^ 2 * s) + ‖V‖ ^ 2 / (C ^ 4 * s ^ 3)) =
            ((Son + Soff) / (C ^ 2 * s) + ‖V‖ ^ 2 * ((Son + Soff) / (C ^ 4 * s ^ 3))) -
              (Son / (C ^ 2 * s) + ‖V‖ ^ 2 * (Son / (C ^ 4 * s ^ 3))) := by ring
        rw [e, sub_smul, ← this, sub_self]
      rcases smul_eq_zero.1 h2 with h3 | h3
      · rcases mul_eq_zero.1 h3 with h4 | h4
        · exact h4
        · exfalso
          have : 0 < 1 / (C ^ 2 * s) + ‖V‖ ^ 2 / (C ^ 4 * s ^ 3) := by positivity
          linarith
      · exact absurd h3 hV0
  · rintro rfl; simp

/-! ## Step 6. Every entry positive: the one-sided class, and the dichotomy -/

/-- **Step 6 (value).** Every entry positive, every store's clock at `V` no slower than the
centre's (`q ≤ kᵢ`), and `Σ eᵢ kᵢ = (Σ eᵢ) q`: every store's clock is the centre's. -/
theorem positive_one_sided {ι : Type*} [Fintype ι] (e k : ι → ℝ) (q : ℝ) (he : ∀ i, 0 < e i)
    (hside : ∀ i, q ≤ k i) (hval : ∑ i, e i * k i = (∑ i, e i) * q) : ∀ i, k i = q := by
  have hsum : ∑ i, e i * (k i - q) = 0 := by
    rw [show ∑ i, e i * (k i - q) = ∑ i, e i * k i - (∑ i, e i) * q by
      rw [Finset.sum_mul, ← Finset.sum_sub_distrib]; exact Finset.sum_congr rfl fun i _ => by ring,
      hval, sub_self]
  have hz := (Finset.sum_eq_zero_iff_of_nonneg
    (fun i _ => mul_nonneg (he i).le (sub_nonneg.2 (hside i)))).1 hsum
  intro i
  rcases mul_eq_zero.1 (hz i (mem_univ i)) with h | h
  · exact absurd h (he i).ne'
  · linarith

/-- The same with every store's clock no faster than the centre's. -/
theorem positive_one_sided' {ι : Type*} [Fintype ι] (e k : ι → ℝ) (q : ℝ) (he : ∀ i, 0 < e i)
    (hside : ∀ i, k i ≤ q) (hval : ∑ i, e i * k i = (∑ i, e i) * q) : ∀ i, k i = q := by
  have h := positive_one_sided e (fun i => -k i) (-q) he (fun i => neg_le_neg (hside i))
    (by simp only [mul_neg, Finset.sum_neg_distrib, hval])
  intro i; have := h i; linarith

/-- **Step 6 (dichotomy).** Every entry positive and `Σ eᵢ kᵢ = (Σ eᵢ) q`: either every store's clock
is the centre's, or one store's clock runs faster and another's slower than the centre's. -/
theorem positive_dichotomy {ι : Type*} [Fintype ι] (e k : ι → ℝ) (q : ℝ) (he : ∀ i, 0 < e i)
    (hval : ∑ i, e i * k i = (∑ i, e i) * q) :
    (∀ i, k i = q) ∨ ((∃ i, q < k i) ∧ (∃ j, k j < q)) := by
  by_cases h1 : ∃ i, q < k i
  · by_cases h2 : ∃ j, k j < q
    · exact Or.inr ⟨h1, h2⟩
    · push_neg at h2
      exact Or.inl (positive_one_sided e k q he h2 hval)
  · push_neg at h1
    exact Or.inl (positive_one_sided' e k q he h1 hval)

/-- **Step 6 (first order).** Where a store's clock is no slower than the centre's on a neighbourhood
of `V` and equal at `V`, its derivative at `V` is the centre's (Fermat). -/
theorem same_derivative_at_touch {k q : F → ℝ} {dk dq : F →L[ℝ] ℝ} {V : F}
    (hk : HasFDerivAt k dk V) (hq : HasFDerivAt q dq V)
    (hside : ∀ᶠ X in nhds V, q X ≤ k X) (heq : k V = q V) : dk = dq := by
  have hmin : IsLocalMin (fun X => k X - q X) V := by
    filter_upwards [hside] with X hX
    simp only [heq, sub_self]; linarith
  have := hmin.hasFDerivAt_eq_zero (hk.sub hq)
  exact sub_eq_zero.1 this

/-- The same on the other side: a clock no faster than the centre's near `V`, equal at `V`. -/
theorem same_derivative_at_touch' {k q : F → ℝ} {dk dq : F →L[ℝ] ℝ} {V : F}
    (hk : HasFDerivAt k dk V) (hq : HasFDerivAt q dq V)
    (hside : ∀ᶠ X in nhds V, k X ≤ q X) (heq : k V = q V) : dk = dq := by
  have hmax : IsLocalMax (fun X => k X - q X) V := by
    filter_upwards [hside] with X hX
    simp only [heq, sub_self]; linarith
  have := hmax.hasFDerivAt_eq_zero (hk.sub hq)
  exact sub_eq_zero.1 this

/-- **C3 (f), assembled.** Every entry positive, every store's clock no slower than the centre's on
a neighbourhood of `V`, and the value condition: every store rides the centre's clock at `V`, its
derivative included. -/
theorem positive_first_order {ι : Type*} [Fintype ι] {C : ℝ} (hC : 0 < C) {V : F} (hV : ‖V‖ < C)
    (e : ι → ℝ) (k : ι → F → ℝ) (dk : ι → F →L[ℝ] ℝ) (hk : ∀ i, HasFDerivAt (k i) (dk i) V)
    (he : ∀ i, 0 < e i) (hside : ∀ i, ∀ᶠ X in nhds V, cq C X ≤ k i X)
    (hval : ∑ i, e i * k i V = (∑ i, e i) * cq C V) :
    ∀ i, k i V = cq C V ∧ dk i = -(1 / (C ^ 2 * cq C V)) • innerSL ℝ V := by
  have hv := positive_one_sided e (fun i => k i V) (cq C V) he
    (fun i => (hside i).self_of_nhds) hval
  intro i
  exact ⟨hv i, same_derivative_at_touch (hk i) (cq_hasFDerivAt hC hV) (hside i) (hv i)⟩

/-- **Step 6, the two-clock instance.** Weights `χᵢ ∈ {0, 1}`, every entry positive: the off-clock
total is zero exactly when every store is on the centre's clock. -/
theorem two_clock_positive {ι : Type*} [Fintype ι] (e χ : ι → ℝ) (he : ∀ i, 0 < e i)
    (hχ : ∀ i, χ i = 0 ∨ χ i = 1) : ∑ i, (1 - χ i) * e i = 0 ↔ ∀ i, χ i = 1 := by
  constructor
  · intro h i
    have hnn : ∀ j ∈ (univ : Finset ι), 0 ≤ (1 - χ j) * e j := by
      intro j _
      rcases hχ j with h0 | h0 <;> rw [h0] <;> nlinarith [he j]
    have hz := (Finset.sum_eq_zero_iff_of_nonneg hnn).1 h i (mem_univ i)
    rcases mul_eq_zero.1 hz with h1 | h1
    · linarith
    · exact absurd h1 (he i).ne'
  · intro h
    exact Finset.sum_eq_zero fun i _ => by rw [h i]; ring

/-! ## Step 7. The signed case (no hypothesis on the signs) -/

/-- **Step 7.** Weights `χᵢ ∈ {0, 1}`, entries of any sign: if every negative entry is on the centre's
clock and the off-clock total is zero, every positive entry is on the centre's clock. -/
theorem signed_negatives_on {ι : Type*} [Fintype ι] (e χ : ι → ℝ)
    (hχ : ∀ i, χ i = 0 ∨ χ i = 1) (hneg : ∀ i, e i < 0 → χ i = 1)
    (hoff : ∑ i, (1 - χ i) * e i = 0) : ∀ i, 0 < e i → χ i = 1 := by
  have hnn : ∀ j ∈ (univ : Finset ι), 0 ≤ (1 - χ j) * e j := by
    intro j _
    by_cases hj : e j < 0
    · rw [hneg j hj]; ring_nf; exact le_refl 0
    · push_neg at hj
      rcases hχ j with h0 | h0 <;> rw [h0] <;> nlinarith
  intro i hi
  have hz := (Finset.sum_eq_zero_iff_of_nonneg hnn).1 hoff i (mem_univ i)
  rcases mul_eq_zero.1 hz with h1 | h1
  · linarith
  · exact absurd h1 hi.ne'

/-- **Step 7 (the split).** The off-clock total is zero exactly when the positive entries off the
clock total the size of the negative entries off the clock. -/
theorem signed_split {ι : Type*} [Fintype ι] (e χ : ι → ℝ) :
    ∑ i, (1 - χ i) * e i =
      ∑ i, (1 - χ i) * max (e i) 0 - ∑ i, (1 - χ i) * max (-e i) 0 := by
  rw [← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun i _ => ?_
  rcases le_total (e i) 0 with h | h
  · rw [max_eq_right h, max_eq_left (by linarith)]; ring
  · rw [max_eq_left h, max_eq_right (by linarith)]; ring

/-! ## Step 8. The general counterexample class: N clocks on both sides of the centre's -/

/-- **Step 8.** For every finite family of entries `e` (any signs) and every `δ` with `Σ eᵢ δᵢ = 0`,
the clocks `kᵢ(W) = q(W)(1 + δᵢ(1 − q(W)))` give `Σ eᵢ kᵢ = (Σ eᵢ) q` at every velocity; with
`−1 ≤ δᵢ ≤ 1` each rate lies in `(0, 1]` below `C` and is `1` at rest; store `i` is off the centre's
clock at every nonzero velocity exactly when `δᵢ ≠ 0`. -/
theorem both_sides_class {ι : Type*} [Fintype ι] (e δ : ι → ℝ) (hδ : ∑ i, e i * δ i = 0)
    {C : ℝ} (hC : 0 < C) :
    (∀ W : F, ∑ i, e i * (cq C W * (1 + δ i * (1 - cq C W))) = (∑ i, e i) * cq C W) ∧
    (∀ i, cq C (0 : F) * (1 + δ i * (1 - cq C (0 : F))) = 1) ∧
    (∀ i, -1 ≤ δ i → δ i ≤ 1 → ∀ W : F, ‖W‖ < C →
      0 < cq C W * (1 + δ i * (1 - cq C W)) ∧ cq C W * (1 + δ i * (1 - cq C W)) ≤ 1) ∧
    (∀ i, δ i ≠ 0 → ∀ W : F, ‖W‖ < C → W ≠ 0 → cq C W * (1 + δ i * (1 - cq C W)) ≠ cq C W) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro W
    have : ∑ i, e i * (cq C W * (1 + δ i * (1 - cq C W))) =
        (∑ i, e i) * cq C W + cq C W * (1 - cq C W) * ∑ i, e i * δ i := by
      rw [Finset.sum_mul, Finset.mul_sum, ← Finset.sum_add_distrib]
      exact Finset.sum_congr rfl fun i _ => by ring
    rw [this, hδ]; ring
  · intro i; rw [cq_zero]; ring
  · intro i h1 h2 W hW
    have hq := cq_pos hC hW
    have hq1 := cq_le_one C W
    have hm : 0 ≤ cq C W * (1 - cq C W) := mul_nonneg hq.le (by linarith)
    have h3 : cq C W * (1 - cq C W) * δ i ≤ cq C W * (1 - cq C W) * 1 :=
      mul_le_mul_of_nonneg_left h2 hm
    constructor
    · have : 0 < 1 + δ i * (1 - cq C W) := by nlinarith
      positivity
    · nlinarith [sq_nonneg (1 - cq C W)]
  · intro i hδi W hW hW0 h
    have hq := cq_pos hC hW
    have hq1 := cq_lt_one hC hW0
    have : cq C W * (δ i * (1 - cq C W)) = 0 := by linarith
    rcases mul_eq_zero.1 this with h1 | h1
    · linarith
    · rcases mul_eq_zero.1 h1 with h2 | h2
      · exact hδi h2
      · linarith

/-- Two positive entries give a nonzero `δ` in `[−1, 1]` with `Σ eᵢ δᵢ = 0` (the class is not
empty for every family with two positive entries). -/
theorem both_sides_nonempty {ι : Type*} [Fintype ι] [DecidableEq ι] (e : ι → ℝ) {a b : ι}
    (hab : a ≠ b) (ha : 0 < e a) (hb : 0 < e b) :
    ∃ δ : ι → ℝ, ∑ i, e i * δ i = 0 ∧ (∀ i, -1 ≤ δ i ∧ δ i ≤ 1) ∧ δ a ≠ 0 ∧ δ b ≠ 0 := by
  let δ : ι → ℝ := fun i => if i = a then e b / (e a + e b) else if i = b then -(e a / (e a + e b))
    else 0
  have hs : 0 < e a + e b := by linarith
  have hda : δ a = e b / (e a + e b) := by simp [δ]
  have hdb : δ b = -(e a / (e a + e b)) := by simp [δ, hab.symm]
  refine ⟨δ, ?_, ?_, ?_, ?_⟩
  · rw [Fintype.sum_eq_add a b hab]
    · rw [hda, hdb]
      field_simp; ring
    · intro i ⟨hia, hib⟩; simp [δ, hia, hib]
  · intro i
    by_cases hia : i = a
    · rw [hia, hda]
      constructor
      · have : 0 ≤ e b / (e a + e b) := by positivity
        linarith
      · rw [div_le_one hs]; linarith
    · by_cases hib : i = b
      · rw [hib, hdb]
        constructor
        · rw [neg_le_neg_iff, div_le_one hs]; linarith
        · have : 0 ≤ e a / (e a + e b) := by positivity
          linarith
      · have : δ i = 0 := by simp [δ, hia, hib]
        rw [this]; norm_num
  · rw [hda]; positivity
  · rw [hdb]
    have : 0 < e a / (e a + e b) := by positivity
    linarith

end DeriveEnergyC3

#print axioms DeriveEnergyC3.centre_momentum_every_clock
#print axioms DeriveEnergyC3.whole_energy
#print axioms DeriveEnergyC3.cq_hasFDerivAt
#print axioms DeriveEnergyC3.pair_iff
#print axioms DeriveEnergyC3.two_clock_readings
#print axioms DeriveEnergyC3.inertia_reading_iff
#print axioms DeriveEnergyC3.positive_dichotomy
#print axioms DeriveEnergyC3.same_derivative_at_touch
#print axioms DeriveEnergyC3.same_derivative_at_touch'
#print axioms DeriveEnergyC3.positive_first_order
#print axioms DeriveEnergyC3.positive_one_sided
#print axioms DeriveEnergyC3.positive_one_sided'
#print axioms DeriveEnergyC3.internal_legendre
#print axioms DeriveEnergyC3.two_clock_positive
#print axioms DeriveEnergyC3.signed_negatives_on
#print axioms DeriveEnergyC3.signed_split
#print axioms DeriveEnergyC3.both_sides_class
#print axioms DeriveEnergyC3.both_sides_nonempty
