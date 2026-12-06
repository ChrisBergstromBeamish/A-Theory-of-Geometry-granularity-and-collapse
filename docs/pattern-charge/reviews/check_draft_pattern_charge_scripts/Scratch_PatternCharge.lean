import Mathlib

/-!
CHECK-DRAFT-PATTERN-CHARGE scratch file (Mathlib only; not part of either root).
The pure-mathematics cores of the draft's general theorems, restated without the
project's modules, so that they can be checked here; plus one witness for each
hypothesis set (no statement is empty) and one strengthening the data carry.
-/

namespace CheckPatternCharge
open MeasureTheory

/-- `windows`, clause 5 (the closed bound), copied in substance. -/
theorem closed_bound (u : ℚ) (z : ℤ) (h0 : 0 ≤ u) (h1 : u < 1) :
    |(z : ℚ)| ≤ u ↔ z = 0 := by
  constructor
  · intro h
    have h' : |(z : ℚ)| < 1 := h.trans_lt h1
    have := abs_lt.mp h'
    have ha : (-1 : ℤ) < z := by exact_mod_cast this.1
    have hb : z < 1 := by exact_mod_cast this.2
    omega
  · rintro rfl; simpa using h0

/-- `pairBound`, as stated in the draft. -/
theorem pairBound (a b : ℤ) (u : ℚ) (hu : u ≤ 1) (hLimit : |(a : ℚ) + b| < u) :
    a + b = 0 := by
  have h : |((a + b : ℤ) : ℚ)| < 1 := by push_cast; exact hLimit.trans_le hu
  have := abs_lt.mp h
  have ha : (-1 : ℤ) < a + b := by exact_mod_cast this.1
  have hb : a + b < 1 := by exact_mod_cast this.2
  omega

/-- A strengthening the listing carries (S004MEC, a ratio plus one): a bound on
x/y + 1 below one step per |y| also fixes x + y = 0, for every nonzero integer y. -/
theorem ratioBound (x y : ℤ) (hy : y ≠ 0) (u : ℚ) (hu : u * |(y : ℚ)| ≤ 1)
    (hLimit : |(x : ℚ) / y + 1| < u) : x + y = 0 := by
  have hy' : (y : ℚ) ≠ 0 := by exact_mod_cast hy
  have hpos : 0 < |(y : ℚ)| := abs_pos.mpr hy'
  have e : (x : ℚ) / y + 1 = ((x + y : ℤ) : ℚ) / y := by push_cast; field_simp
  rw [e, abs_div] at hLimit
  have h2 : |((x + y : ℤ) : ℚ)| < u * |(y : ℚ)| := (div_lt_iff₀ hpos).mp hLimit
  exact pairBound x y 1 le_rfl (by push_cast at h2 ⊢; linarith)

/-- `daughterCharge`, as stated in the draft. -/
theorem daughterCharge {ι : Type*} (D : Finset ι) (d : ι → ℤ) (p before after : ℚ)
    (hA3 : p + before = (∑ i ∈ D, (d i : ℚ)) + after) :
    p = (∑ i ∈ D, (d i : ℚ)) + (after - before) := by linarith

/-- `ratios`, its cancellation clause. -/
theorem ratio_cancel {ι : Type*} (m : ι → ℤ) (p : ℤ) (Δ : ℝ) (hΔ : Δ ≠ 0) :
    ∀ i, ((m i : ℝ) * Δ) / ((p : ℝ) * Δ) = (m i : ℝ) / p :=
  fun _ => mul_div_mul_right _ _ hΔ

/-- `chargeOnly`, as stated in the draft. -/
theorem chargeOnly {Q B : Type*} (passes : Q → Prop) (q : Q) (h : passes q) :
    {b : B | (fun p : Q × B => passes p.1) (q, b)} = Set.univ :=
  Set.eq_univ_of_forall fun _ => h

/-- `emptySignal`, the finite sum over preparations, Mathlib only. -/
theorem emptySignal {ι Y : Type*} [MeasurableSpace Y] (ks : Finset ι)
    (μ : ι → Measure Y) (X : ι → ℝ) (rate acc eff : ι → Y → ℝ)
    (hZero : ∀ k ∈ ks, ∀ y, rate k y = 0) :
    ∑ k ∈ ks, X k * ∫ y, rate k y * acc k y * eff k y ∂μ k = 0 := by
  apply Finset.sum_eq_zero
  intro k hk
  simp [hZero k hk]

/-- The core of `fractionalSignal`, with the return condition abstracted to its
consequence (`whole_turn_charge`, first clause): every wave of Ω has J ∈ sℤ (D-SPACE),
q = κ J (P5). Then the event of an off-lattice charge is empty, so every production
measure gives it zero and every exposure-weighted response gives zero signal. -/
theorem fractional_core {ι Y Ω : Type*} [MeasurableSpace Y] [MeasurableSpace Ω]
    (ks : Finset ι) (κ s Δ q : ℝ) (hStep : Δ = κ * s) (hFrac : ¬ ∃ m : ℤ, q = (m : ℝ) * Δ)
    (J Q : Ω → ℝ) (hP5 : ∀ w, Q w = κ * J w) (hOwn : ∀ w, ∃ m : ℤ, J w = (m : ℝ) * s)
    (production : ι → Y → Measure Ω) (μ : ι → Measure Y) (X : ι → ℝ) (acc eff : ι → Y → ℝ) :
    (∀ k y, production k y {w | Q w = q} = 0) ∧
    ∑ k ∈ ks, X k * ∫ y, (production k y {w | Q w = q}).toReal * acc k y * eff k y ∂μ k = 0 := by
  have he : {w | Q w = q} = (∅ : Set Ω) := by
    apply Set.eq_empty_iff_forall_notMem.mpr
    intro w hw
    obtain ⟨m, hm⟩ := hOwn w
    exact hFrac ⟨m, by rw [← show Q w = q from hw, hP5 w, hm, hStep]; ring⟩
  rw [he]
  refine ⟨fun _ _ => measure_empty, ?_⟩
  apply Finset.sum_eq_zero
  intro k _
  simp

/-- Non-emptiness of `fractional_core`'s hypotheses: Ω = ℤ, J m = m s, Q = κ J,
κ = s = 1, q = 1/2 (off the lattice), one preparation. -/
example : ∃ (J Q : ℤ → ℝ), (∀ w, Q w = 1 * J w) ∧ (∀ w, ∃ m : ℤ, J w = (m : ℝ) * 1) ∧
    ¬ ∃ m : ℤ, (1/2 : ℝ) = (m : ℝ) * (1 * 1) := by
  refine ⟨fun m => m, fun m => m, fun w => by simp, fun w => ⟨w, by simp⟩, ?_⟩
  rintro ⟨m, hm⟩
  have h2 : (2 * m : ℝ) = 1 := by linarith
  have : (2 * m : ℤ) = 1 := by exact_mod_cast h2
  omega

/-- The core of `image`: with the returning set equal to {J ∈ sℤ} and q = κ J, the image
is the lattice, and removing ΔP leaves exactly Δ(ℤ ∖ P), for every P. -/
theorem image_core (κ s : ℝ) (hκ : 0 < κ) (hs : 0 < s) (P : Set ℤ) :
    let step := fun m : ℤ => (m : ℝ) * (κ * s)
    let Img := {q : ℝ | ∃ J : ℝ, (∃ m : ℤ, J = (m : ℝ) * s) ∧ q = κ * J}
    Img = Set.range step ∧ Img \ (step '' P) = step '' Pᶜ := by
  intro step Img
  have eq : Img = Set.range step := by
    ext q; constructor
    · rintro ⟨J, ⟨m, rfl⟩, rfl⟩; exact ⟨m, by simp only [step]; ring⟩
    · rintro ⟨m, rfl⟩; exact ⟨m * s, ⟨m, rfl⟩, by simp only [step]; ring⟩
  refine ⟨eq, ?_⟩
  rw [eq]; ext q; constructor
  · rintro ⟨⟨m, rfl⟩, absent⟩
    exact ⟨m, fun hm => absent ⟨m, hm, rfl⟩, rfl⟩
  · rintro ⟨m, hm, rfl⟩
    refine ⟨⟨m, rfl⟩, ?_⟩
    rintro ⟨k, hk, he⟩
    have e : k = m := by exact_mod_cast mul_right_cancel₀ (mul_pos hκ hs).ne' he
    exact hm (e ▸ hk)

/-- The completion step of `shares`: any finite list of real shares is completed by
one more share to any integer total. -/
theorem shares_completion {ι : Type*} [Fintype ι] (j : ι → ℝ) (m : ℤ) :
    ∃ x : Option ι → ℝ, (∀ i, x (some i) = j i) ∧ (∑ i, x i) = m := by
  refine ⟨Option.elim' ((m : ℝ) - ∑ i, j i) j, fun _ => rfl, ?_⟩
  rw [Fintype.sum_option]; simp

/-- The neutral instances: the three limits select step zero. -/
example (m : ℤ) : (|(m : ℚ)| ≤ 15/10^22 ↔ m = 0) := closed_bound _ m (by norm_num) (by norm_num)

/-- The top window: 2/3 lies in [0.64 − 0.08, 0.64 + 0.08]. -/
example : (2/3 : ℝ) ∈ Set.Icc ((64-8)/100) ((64+8)/100) := by norm_num [Set.mem_Icc]

/-- extra227: √(0.02² + 0.08²) = √17/50 and the residual (2/3 − 0.64)/(√17/50) = 4/(3√17). -/
example : Real.sqrt ((2/100)^2 + (8/100)^2) = Real.sqrt 17 / 50 := by
  rw [show ((2:ℝ)/100)^2 + (8/100)^2 = 17 / 50^2 by norm_num,
    Real.sqrt_div' _ (by norm_num), Real.sqrt_sq (by norm_num)]

example : ((2:ℝ)/3 - 64/100) / (Real.sqrt 17 / 50) = 4 / (3 * Real.sqrt 17) := by
  have h : 0 < Real.sqrt 17 := Real.sqrt_pos.mpr (by norm_num)
  field_simp
  ring

end CheckPatternCharge

#print axioms CheckPatternCharge.closed_bound
#print axioms CheckPatternCharge.pairBound
#print axioms CheckPatternCharge.ratioBound
#print axioms CheckPatternCharge.daughterCharge
#print axioms CheckPatternCharge.ratio_cancel
#print axioms CheckPatternCharge.chargeOnly
#print axioms CheckPatternCharge.emptySignal
#print axioms CheckPatternCharge.fractional_core
#print axioms CheckPatternCharge.image_core
#print axioms CheckPatternCharge.shares_completion
