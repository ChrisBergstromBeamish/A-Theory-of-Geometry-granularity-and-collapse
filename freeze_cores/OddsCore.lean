import Mathlib

/-!
# The pure-mathematics cores of the cards (scratch; not a module of any library; no build)

Each statement below is mathematics with no physical word: a family of reals, a matrix, a function
on the unit interval, a Hilbert basis, an integral. It imports Mathlib only. Compiled with
`lake env lean` from `LEAN\patterns`.

M1, M1b, M1c: ratios of a finite family to its sum (card C1). M2, M2b: square roots of
determinants (card C2). M3: two families with equal ratios are proportional (card C3; on file as
`share_eq_share_iff`). M5, M5b: functions on the unit interval whose values over every finite
partition of one add to one (card C5). M6: the sum of the squared coefficients in a Hilbert basis
(card C6). M7a, M7b: two lemmas of card C7, and M7 itself (statement only). M8: a dilation keeps
the integral of `n * g (log n)` when `g` is periodic with the right period (card C8).
-/

set_option linter.unusedVariables false

open Finset Filter Topology MeasureTheory

namespace MathCore

/-! ## M1. Ratios of a finite family to its sum -/

/-- M1. For two finite families with `a i > 0` and positive sums, the ratio of the `i`-th entry
to the sum is larger for `a'` exactly when the sum grows by a smaller factor than the entry. -/
theorem div_sum_lt_div_sum_iff {ι : Type*} [Fintype ι] (a a' : ι → ℝ) (i : ι)
    (hai : 0 < a i) (hA : 0 < ∑ j, a j) (hA' : 0 < ∑ j, a' j) :
    a i / ∑ j, a j < a' i / ∑ j, a' j ↔ (∑ j, a' j) / (∑ j, a j) < a' i / a i := by
  rw [div_lt_div_iff₀ hA hA', div_lt_div_iff₀ hA hai]
  constructor <;> intro h <;> linarith [mul_comm (a i) (∑ j, a' j), mul_comm (a' i) (∑ j, a j)]

/-- M1b. The exact difference of the two ratios. -/
theorem div_sum_sub_div_sum {ι : Type*} [Fintype ι] (a a' : ι → ℝ) (i : ι)
    (hA : ∑ j, a j ≠ 0) (hA' : ∑ j, a' j ≠ 0) :
    a' i / ∑ j, a' j - a i / ∑ j, a j =
      (a' i * ∑ j, a j - a i * ∑ j, a' j) / ((∑ j, a j) * ∑ j, a' j) := by
  rw [div_sub_div _ _ hA' hA]
  ring

/-- M1c. Multiplying every `y j` by one nonzero number leaves each ratio of `x i * y i` to the
sum of `x j * y j` unchanged. -/
theorem mul_div_sum_const_mul {ι : Type*} [Fintype ι] (x y : ι → ℝ) (c : ℝ) (hc : c ≠ 0)
    (i : ι) : x i * (c * y i) / ∑ j, x j * (c * y j) = x i * y i / ∑ j, x j * y j := by
  have hs : ∑ j, x j * (c * y j) = c * ∑ j, x j * y j := by
    rw [Finset.mul_sum]
    exact Finset.sum_congr rfl fun j _ => by ring
  rw [hs, show x i * (c * y i) = c * (x i * y i) by ring, mul_div_mul_left _ _ hc]

/-! ## M2. Square roots of determinants -/

/-- M2. For every `d`, every real `d × d` matrix `γ` and every `h` with `det h > 0`:
`√det γ = √det (h⁻¹ γ) · √det h`. -/
theorem sqrt_det_eq_sqrt_det_inv_mul_mul {d : ℕ} (γ h : Matrix (Fin d) (Fin d) ℝ)
    (hh : 0 < h.det) : Real.sqrt γ.det = Real.sqrt (h⁻¹ * γ).det * Real.sqrt h.det := by
  rw [Matrix.det_mul, Matrix.det_nonsing_inv, Ring.inverse_eq_inv', ← Real.sqrt_mul' _ hh.le]
  congr 1
  field_simp

/-- M2b. For `λ > 0` and `det h > 0`: `√det (h⁻¹ (λ² h)) = λ^d`. -/
theorem sqrt_det_inv_mul_sq_smul {d : ℕ} (lam : ℝ) (hl : 0 < lam) (h : Matrix (Fin d) (Fin d) ℝ)
    (hh : 0 < h.det) : Real.sqrt (h⁻¹ * (lam ^ 2 • h)).det = lam ^ d := by
  rw [Matrix.mul_smul, Matrix.nonsing_inv_mul h (isUnit_iff_ne_zero.mpr hh.ne'), Matrix.det_smul,
    Matrix.det_one, mul_one, Fintype.card_fin, ← pow_mul, mul_comm 2 d, pow_mul,
    Real.sqrt_sq (pow_pos hl d).le]

/-! ## M3. Equal ratios are proportional -/

/-- M3. For two finite families with positive sums: every entry has the same ratio to its sum in
both exactly when one is a positive multiple of the other. -/
theorem div_sum_eq_div_sum_iff {ι : Type*} [Fintype ι] (A B : ι → ℝ) (hA : 0 < ∑ j, A j)
    (hB : 0 < ∑ j, B j) :
    (∀ i, A i / ∑ j, A j = B i / ∑ j, B j) ↔ ∃ c, 0 < c ∧ ∀ i, A i = c * B i := by
  constructor
  · intro heq
    refine ⟨(∑ j, A j) / ∑ j, B j, div_pos hA hB, fun i => ?_⟩
    have hi := heq i
    rw [div_eq_div_iff hA.ne' hB.ne'] at hi
    rw [div_mul_eq_mul_div, eq_div_iff hB.ne']
    linear_combination hi
  · rintro ⟨c, hc, hAc⟩ i
    have hS : ∑ j, A j = c * ∑ j, B j := by
      rw [Finset.mul_sum]
      exact Finset.sum_congr rfl fun j _ => hAc j
    rw [hS, hAc i, mul_div_mul_left _ _ hc.ne']

/-! ## M5. Functions on the unit interval that add to one over every partition of one -/

/-- Additivity on the unit interval. -/
def AddUnit (h : ℝ → ℝ) : Prop :=
  ∀ p q, 0 ≤ p → 0 ≤ q → p + q ≤ 1 → h (p + q) = h p + h q

/-- The values of `h` over every finite family of nonnegative reals with sum one add to one. -/
def SumOneOnPartitions (h : ℝ → ℝ) : Prop :=
  ∀ (k : ℕ) (s : Fin k → ℝ), (∀ l, 0 ≤ s l) → ∑ l, s l = 1 → ∑ l, h (s l) = 1

/-- On additivity, the values over a finite family with sum at most one add to the value at the
sum. -/
theorem addUnit_family {h : ℝ → ℝ} (hm : AddUnit h) :
    ∀ (k : ℕ) (s : Fin k → ℝ), (∀ l, 0 ≤ s l) → ∑ l, s l ≤ 1 →
      ∑ l, h (s l) = h (∑ l, s l) := by
  have h0 : h 0 = 0 := by
    have := hm 0 0 le_rfl le_rfl (by norm_num)
    simp at this
    linarith
  intro k
  induction k with
  | zero => intro s _ _; simp [h0]
  | succ k ih =>
    intro s hs hsum
    rw [Fin.sum_univ_castSucc] at hsum
    have hlast := hs (Fin.last k)
    have hrest0 : 0 ≤ ∑ i : Fin k, s (Fin.castSucc i) := Finset.sum_nonneg fun i _ => hs _
    have hrest : ∑ i : Fin k, s (Fin.castSucc i) ≤ 1 := by linarith
    have e := ih (fun i => s (Fin.castSucc i)) (fun i => hs _) hrest
    rw [Fin.sum_univ_castSucc (fun l => h (s l)), Fin.sum_univ_castSucc s, e]
    exact (hm _ _ hrest0 hlast hsum).symm

/-- M5. `h` adds to one over every finite partition of one exactly when it is additive on the
unit interval and `h 1 = 1`. The numbers of parts used (one, two, three) sit inside this
transitive argument only. -/
theorem sumOneOnPartitions_iff {h : ℝ → ℝ} :
    SumOneOnPartitions h ↔ AddUnit h ∧ h 1 = 1 := by
  constructor
  · intro hs
    have hc : h 1 = 1 := by
      have := hs 1 (fun _ => 1) (fun _ => zero_le_one) (by simp)
      simpa using this
    refine ⟨fun p q hp hq hpq => ?_, hc⟩
    have h3 := hs 3 ![p, q, 1 - p - q]
      (by intro l; fin_cases l <;> simp <;> linarith) (by simp [Fin.sum_univ_three])
    have h2 := hs 2 ![p + q, 1 - p - q]
      (by intro l; fin_cases l <;> simp <;> linarith) (by simp [Fin.sum_univ_two])
    simp [Fin.sum_univ_three, Fin.sum_univ_two] at h3 h2
    linarith
  · rintro ⟨hm, hc⟩ k s hs hsum
    rw [addUnit_family hm k s hs (le_of_eq hsum), hsum, hc]

/-- M5b. An additive function on the unit interval, nonnegative there, with `h 1 = 1`, is the
identity there. (On file as `additive_unit_interval_linear`, `Chances.lean`; copied here with the
three hypotheses written out.) -/
theorem addUnit_nonneg_eq_id {h : ℝ → ℝ} (hadd : AddUnit h)
    (hnn : ∀ p, 0 ≤ p → p ≤ 1 → 0 ≤ h p) (h1 : h 1 = 1) : ∀ p, 0 ≤ p → p ≤ 1 → h p = p := by
  have h0 : h 0 = 0 := by
    have := hadd 0 0 le_rfl le_rfl (by norm_num)
    rw [add_zero] at this
    linarith
  have hmono : ∀ p q, 0 ≤ p → p ≤ q → q ≤ 1 → h p ≤ h q := by
    intro p q hp hpq hq
    have hs := hadd p (q - p) hp (by linarith) (by linarith)
    rw [show p + (q - p) = q by ring] at hs
    have := hnn (q - p) (by linarith) (by linarith)
    linarith
  have hmul : ∀ N : ℕ, 0 < N → ∀ j : ℕ, j ≤ N → h (j / N) = j * h (1 / N) := by
    intro N hN j
    have hN' : (0 : ℝ) < N := by exact_mod_cast hN
    induction j with
    | zero => intro _; simp [h0]
    | succ j ih =>
      intro hj
      have hj' : j ≤ N := by omega
      have hle : (j : ℝ) / N + 1 / N ≤ 1 := by
        rw [← add_div, div_le_one hN']
        exact_mod_cast hj
      have hs := hadd (j / N) (1 / N) (by positivity) (by positivity) hle
      rw [show (j : ℝ) / N + 1 / N = ((j + 1 : ℕ) : ℝ) / N by push_cast; ring] at hs
      rw [hs, ih hj']
      push_cast
      ring
  have hunit : ∀ N : ℕ, 0 < N → h (1 / N) = 1 / N := by
    intro N hN
    have hs := hmul N hN N le_rfl
    have hN' : (N : ℝ) ≠ 0 := by positivity
    rw [div_self hN', h1] at hs
    field_simp
    linarith
  have hgrid : ∀ N : ℕ, 0 < N → ∀ j : ℕ, j ≤ N → h (j / N) = j / N := by
    intro N hN j hj
    rw [hmul N hN j hj, hunit N hN]
    ring
  intro p hp0 hp1
  have hbound : ∀ N : ℕ, 0 < N → |h p - p| ≤ 1 / N := by
    intro N hN
    have hN' : (0 : ℝ) < N := by exact_mod_cast hN
    have hNp : 0 ≤ (N : ℝ) * p := by positivity
    have hj1 : ((⌊(N : ℝ) * p⌋₊ : ℕ) : ℝ) ≤ N * p := Nat.floor_le hNp
    have hj2 : (N : ℝ) * p < ⌊(N : ℝ) * p⌋₊ + 1 := Nat.lt_floor_add_one _
    have hjN : ⌊(N : ℝ) * p⌋₊ ≤ N := by
      have : ((⌊(N : ℝ) * p⌋₊ : ℕ) : ℝ) ≤ N := by nlinarith
      exact_mod_cast this
    have hlow : ((⌊(N : ℝ) * p⌋₊ : ℕ) : ℝ) / N ≤ h p := by
      rw [← hgrid N hN _ hjN]
      apply hmono _ _ (by positivity) _ hp1
      rw [div_le_iff₀ hN']
      linarith
    have hup : h p ≤ (((⌊(N : ℝ) * p⌋₊ : ℕ) : ℝ) + 1) / N := by
      rcases Nat.lt_or_ge ⌊(N : ℝ) * p⌋₊ N with hlt | hge
      · have hj1N : ⌊(N : ℝ) * p⌋₊ + 1 ≤ N := hlt
        have hg := hgrid N hN _ hj1N
        push_cast at hg
        rw [← hg]
        apply hmono _ _ hp0
        · rw [le_div_iff₀ hN']
          linarith
        · rw [div_le_one hN']
          exact_mod_cast hj1N
      · have hjeq : ⌊(N : ℝ) * p⌋₊ = N := le_antisymm hjN hge
        rw [hjeq] at hj1
        have hp : p = 1 := by nlinarith
        rw [hjeq, hp, h1, le_div_iff₀ hN']
        linarith
    rw [abs_le]
    constructor
    · have : p - 1 / N < ((⌊(N : ℝ) * p⌋₊ : ℕ) : ℝ) / N := by
        rw [sub_lt_iff_lt_add, ← add_div, lt_div_iff₀ hN']
        linarith
      linarith
    · have : (((⌊(N : ℝ) * p⌋₊ : ℕ) : ℝ) + 1) / N ≤ p + 1 / N := by
        rw [div_le_iff₀ hN', add_mul, div_mul_cancel₀ _ (ne_of_gt hN')]
        linarith
      linarith
  by_contra hne
  have hpos : 0 < |h p - p| := abs_pos.mpr (sub_ne_zero.mpr hne)
  obtain ⟨N, hN⟩ := exists_nat_gt (1 / |h p - p|)
  have hN'' : (0 : ℝ) < N := lt_trans (by positivity) hN
  have hN0 : 0 < N := by exact_mod_cast hN''
  have hb := hbound N hN0
  rw [div_lt_iff₀ hpos] at hN
  rw [le_div_iff₀ hN''] at hb
  linarith

/-! ## M6. The squared coefficients in a Hilbert basis -/

/-- M6. For every Hilbert basis `b` of a Hilbert space and every vector `x`, the squared norms of
the coefficients of `x` add to the squared norm of `x`. -/
theorem tsum_sq_norm_repr {ι 𝕜 E : Type*} [RCLike 𝕜] [NormedAddCommGroup E]
    [InnerProductSpace 𝕜 E] (b : HilbertBasis ι 𝕜 E) (x : E) :
    ∑' j, ‖b.repr x j‖ ^ 2 = ‖x‖ ^ 2 := by
  have h1 : ‖b.repr x‖ = ‖x‖ := b.repr.norm_map x
  have h2 := lp.norm_rpow_eq_tsum (p := 2) (by norm_num) (b.repr x)
  simp only [ENNReal.toReal_ofNat, Real.rpow_two] at h2
  rw [← h1, h2]

/-! ## M7. Two lemmas of card C7, and the statement of C7's core -/

/-- M7a. On any measure space, for `n ≥ 0` with integral one and every value at most `ε`, if
`|G y − V y| ≤ δ y` on `[0, ε]`, the integral of `G ∘ n` is within `δ` of `V`. -/
theorem integral_comp_near_of_small {α : Type*} [MeasurableSpace α] (μ : Measure α)
    (n : α → ℝ) (G : ℝ → ℝ) (V δ ε : ℝ) (hδ : 0 ≤ δ)
    (hn : ∀ x, 0 ≤ n x) (hsmall : ∀ x, n x ≤ ε) (hint : Integrable n μ)
    (hGint : Integrable (fun x => G (n x)) μ) (htot : ∫ x, n x ∂μ = 1)
    (hG : ∀ y, 0 ≤ y → y ≤ ε → |G y - V * y| ≤ δ * y) :
    |(∫ x, G (n x) ∂μ) - V| ≤ δ := by
  have h1 : (∫ x, G (n x) ∂μ) - V = ∫ x, (G (n x) - V * n x) ∂μ := by
    rw [integral_sub hGint (hint.const_mul V), integral_const_mul, htot, mul_one]
  rw [h1]
  calc |∫ x, (G (n x) - V * n x) ∂μ| ≤ ∫ x, |G (n x) - V * n x| ∂μ := abs_integral_le_integral_abs
    _ ≤ ∫ x, δ * n x ∂μ := by
        apply integral_mono_of_nonneg (Eventually.of_forall fun x => abs_nonneg _)
          (hint.const_mul δ)
        exact Eventually.of_forall fun x => hG (n x) (hn x) (hsmall x)
    _ = δ := by rw [integral_const_mul, htot, mul_one]

/-- M7b. Two cubics in `R` that agree at every `R > 0` have the same leading coefficient. The
numbers `1, 2, 3, 4` sit inside this transitive argument only. -/
theorem cubic_leading_coeff_eq (a b c e a' b' c' e' : ℝ)
    (h : ∀ R : ℝ, 0 < R → a * R ^ 3 + b * R ^ 2 + c * R + e = a' * R ^ 3 + b' * R ^ 2 + c' * R + e') :
    a = a' := by
  have h1 := h 1 one_pos
  have h2 := h 2 two_pos
  have h3 := h 3 three_pos
  have h4 := h 4 four_pos
  norm_num at h1 h2 h3 h4
  linarith

open scoped ContDiff in
/-- Radial, infinitely differentiable (every finite order; `∞`, not analytic), compactly
supported complex functions on `ℝ^d`. -/
def RadialSmoothCompact {d : ℕ} (φ : EuclideanSpace ℝ (Fin d) → ℂ) : Prop :=
  ContDiff ℝ ∞ φ ∧ HasCompactSupport φ ∧ ∃ g : ℝ → ℂ, ∀ x, φ x = g ‖x‖

/-- M7 (card C7's core; STATEMENT ONLY in this scratch: its proof is the Lean writer's task).
For `d ≥ 1`, a measurable `G ≥ 0` with `G y / y → V` as `y → 0⁺`, and a family of maps `U t` on
complex functions that keeps the integral of `‖·‖²` and sends the sup of `‖·‖²` to zero for every
member of a set containing the normalized radial smooth compactly supported functions: if the
integral of `G (‖U t φ ·‖²)` is finite, positive and independent of `t` for every member, then
`V > 0` and `G y = V y` for every `y ≥ 0`. -/
theorem linear_of_norm_keeping_spreading {d : ℕ} (hd : 1 ≤ d) (G : ℝ → ℝ) (hGm : Measurable G)
    (hG0 : ∀ y, 0 ≤ G y) (V : ℝ) (hreg : Tendsto (fun y => G y / y) (𝓝[>] 0) (𝓝 V))
    (U : ℝ → (EuclideanSpace ℝ (Fin d) → ℂ) → (EuclideanSpace ℝ (Fin d) → ℂ))
    (Adm : Set (EuclideanSpace ℝ (Fin d) → ℂ))
    (hAdm : ∀ φ, RadialSmoothCompact φ → ∫ x, ‖φ x‖ ^ 2 = 1 → φ ∈ Adm)
    (hnorm : ∀ φ ∈ Adm, ∀ t, ∫ x, ‖U t φ x‖ ^ 2 = ∫ x, ‖φ x‖ ^ 2)
    (hdisp : ∀ φ ∈ Adm, ∀ ε > 0, ∀ᶠ t in atTop, ∀ x, ‖U t φ x‖ ^ 2 ≤ ε)
    (hint : ∀ φ ∈ Adm, ∀ t, Integrable (fun x => G (‖U t φ x‖ ^ 2)))
    (hpos : ∀ φ ∈ Adm, 0 < ∫ x, G (‖φ x‖ ^ 2))
    (hcons : ∀ φ ∈ Adm, ∀ t, ∫ x, G (‖U t φ x‖ ^ 2) = ∫ x, G (‖φ x‖ ^ 2)) :
    0 < V ∧ ∀ y, 0 ≤ y → G y = V * y := by
  sorry

/-! ## M8. A dilation keeps the integral of `n * g (log n)` for `g` of period `d · log a` -/

/-- M8. For every `d`, every `a > 1`, every `g` periodic with period `d · log a`, every `n0` and
every `k`: `n_k(x) = (a^k)⁻¹^d · n0((a^k)⁻¹ • x)` has the same integral of `n * g (log n)` as `n0`. -/
theorem integral_dilation_mul_periodic_log {d : ℕ} (a : ℝ) (ha : 1 < a) (g : ℝ → ℝ)
    (hg : Function.Periodic g (d * Real.log a)) (n0 : EuclideanSpace ℝ (Fin d) → ℝ) (k : ℕ) :
    ∫ x, ((a ^ k)⁻¹ ^ d * n0 ((a ^ k)⁻¹ • x)) *
        g (Real.log ((a ^ k)⁻¹ ^ d * n0 ((a ^ k)⁻¹ • x))) =
      ∫ x, n0 x * g (Real.log (n0 x)) := by
  have hR : 0 < a ^ k := pow_pos (by linarith) k
  have hspos : 0 < (a ^ k)⁻¹ ^ d := by positivity
  have hlogs : Real.log ((a ^ k)⁻¹ ^ d) = -((k : ℝ) * (d * Real.log a)) := by
    rw [Real.log_pow, Real.log_inv, Real.log_pow]
    ring
  have hG : ∀ y : ℝ, ((a ^ k)⁻¹ ^ d * y) * g (Real.log ((a ^ k)⁻¹ ^ d * y)) =
      (a ^ k)⁻¹ ^ d * (y * g (Real.log y)) := by
    intro y
    by_cases hy : y = 0
    · simp [hy]
    · rw [Real.log_mul hspos.ne' hy, hlogs,
        show -((k : ℝ) * (d * Real.log a)) + Real.log y = Real.log y - (k : ℕ) * (d * Real.log a) by
          ring,
        hg.sub_nat_mul_eq k]
      ring
  simp only [hG]
  rw [integral_const_mul,
    MeasureTheory.Measure.integral_comp_inv_smul (μ := volume)
      (fun y => n0 y * g (Real.log (n0 y))) (a ^ k),
    finrank_euclideanSpace_fin, abs_of_pos (pow_pos hR d), smul_eq_mul, ← mul_assoc, inv_pow,
    inv_mul_cancel₀ (pow_pos hR d).ne', one_mul]

end MathCore

/-! ## Axioms (M7 is a statement only: it prints `sorryAx`) -/

#print axioms MathCore.div_sum_lt_div_sum_iff
#print axioms MathCore.div_sum_sub_div_sum
#print axioms MathCore.mul_div_sum_const_mul
#print axioms MathCore.sqrt_det_eq_sqrt_det_inv_mul_mul
#print axioms MathCore.sqrt_det_inv_mul_sq_smul
#print axioms MathCore.div_sum_eq_div_sum_iff
#print axioms MathCore.addUnit_family
#print axioms MathCore.sumOneOnPartitions_iff
#print axioms MathCore.addUnit_nonneg_eq_id
#print axioms MathCore.tsum_sq_norm_repr
#print axioms MathCore.integral_comp_near_of_small
#print axioms MathCore.cubic_leading_coeff_eq
#print axioms MathCore.linear_of_norm_keeping_spreading
#print axioms MathCore.integral_dilation_mul_periodic_log
