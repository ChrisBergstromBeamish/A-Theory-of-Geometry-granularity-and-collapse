import Mathlib

/-!
# CHECK-DERIVE-ENERGY-C3, the checker's own scratch (no build;
`lake -d LEAN\patterns_codex2 env lean` only)

Statements the check adds to DERIVE-ENERGY-C3. Nothing is frozen; nothing here is a Lean writer's
file. Every statement is general: every real inner-product space of velocities, every `C > 0`,
every velocity below `C`, every finite family of entries.

* `invariant_one_side`: a clock whose store, read alone on the store model, keeps the invariant
  `H_i² − C²‖P_i‖² = e_i²` (with `H_i = e_i (k − dk V)`, `P_i = −e_i dk`, `dk = ⟪c, ·⟫`) and runs
  forward (`k > 0`) is never slower than the centre's clock, and equals it exactly when its
  derivative is the centre's.
* `invariant_store_C3`: with every entry positive, every store keeping its own invariant, and the
  value half of SA-5 for the whole at `V`, every store rides the centre's clock at `V`, its
  derivative included; no neighbourhood and no side hypothesis.
* `signed_one_sided`: the signed form on N clocks, in the one-sided class.
* `inertia_clause_two_speeds`: A3-M for the two-clock whole with any constant `χ ≠ 0` at two
  speeds of different energy factor forces `S_off = 0`.
* `ratio_dichotomy`: the dichotomy without GR3 at rest (coefficients `eᵢ kᵢ(0) > 0`).
-/

set_option linter.unusedVariables false

open scoped BigOperators InnerProductSpace RealInnerProductSpace
open Finset

namespace CheckEnergyC3

variable {F : Type*} [NormedAddCommGroup F] [InnerProductSpace ℝ F]

/-- The centre's clock `q(W) = √(1 − ‖W‖²/C²)` (the same definition as the derivation's `cq`). -/
noncomputable def cq (C : ℝ) (W : F) : ℝ := Real.sqrt (1 - ‖W‖ ^ 2 / C ^ 2)

lemma rad_pos {C : ℝ} (hC : 0 < C) {V : F} (hV : ‖V‖ < C) : 0 < 1 - ‖V‖ ^ 2 / C ^ 2 := by
  have h1 : ‖V‖ ^ 2 < C ^ 2 := by nlinarith [norm_nonneg V]
  rw [sub_pos, div_lt_one (by positivity)]; exact h1

lemma cq_pos {C : ℝ} (hC : 0 < C) {V : F} (hV : ‖V‖ < C) : 0 < cq C V :=
  Real.sqrt_pos.2 (rad_pos hC hV)

lemma cq_sq {C : ℝ} (hC : 0 < C) {V : F} (hV : ‖V‖ < C) :
    cq C V ^ 2 = 1 - ‖V‖ ^ 2 / C ^ 2 :=
  Real.sq_sqrt (rad_pos hC hV).le

/-- The store read alone: with `dk = ⟪c, ·⟫`, `H_i = e (k − ⟪c, V⟫)`, `P_i = −e c`, the invariant
`H_i² − C²‖P_i‖² = e²` is `(k − ⟪c, V⟫)² − C²‖c‖² = 1` for every `e ≠ 0`. -/
theorem store_invariant_iff (C e k : ℝ) (he : e ≠ 0) (c V : F) :
    (e * (k - ⟪c, V⟫)) ^ 2 - C ^ 2 * ‖(-e) • c‖ ^ 2 = e ^ 2 ↔
      (k - ⟪c, V⟫) ^ 2 - C ^ 2 * ‖c‖ ^ 2 = 1 := by
  simp only [norm_smul, Real.norm_eq_abs, abs_neg, mul_pow, sq_abs]
  have he2 : 0 < e ^ 2 := by positivity
  constructor
  · intro h
    have h' : e ^ 2 * ((k - ⟪c, V⟫) ^ 2 - C ^ 2 * ‖c‖ ^ 2) = e ^ 2 * 1 := by
      linear_combination h
    exact mul_left_cancel₀ he2.ne' h'
  · intro h
    linear_combination e ^ 2 * h

/-- The real algebra of `invariant_one_side`: `q > 0`, `q²C² = C² − n²`, `|t| ≤ s n`, `n < C`,
`k > 0` and `(k − t)² − C²s² = 1` give `q ≤ k`; and `k = q` forces `n = q C² s` and `t = −s n`. -/
lemma alg_one_side (C q n s t k : ℝ) (hC : 0 < C) (hq : 0 < q) (hn0 : 0 ≤ n) (hs0 : 0 ≤ s)
    (hnC : n < C) (hqC : q ^ 2 * C ^ 2 = C ^ 2 - n ^ 2) (ht1 : t ≤ s * n) (ht2 : -(s * n) ≤ t)
    (hk : 0 < k) (hinv : (k - t) ^ 2 - C ^ 2 * s ^ 2 = 1) :
    q ≤ k ∧ (k = q → n = q * C ^ 2 * s ∧ t = -(s * n)) := by
  have hC2 : 0 < C ^ 2 := by positivity
  have ha2 : (k - t) ^ 2 = 1 + C ^ 2 * s ^ 2 := by linarith
  have ha : 0 < k - t := by
    by_contra hneg
    push_neg at hneg
    have h1 : C * s < -(k - t) := by
      by_contra h'
      push_neg at h'
      have := mul_self_le_mul_self (neg_nonneg.2 hneg) h'
      nlinarith
    have h2 : s * n ≤ s * C := mul_le_mul_of_nonneg_left hnC.le hs0
    nlinarith
  have hkey : C ^ 2 * ((k - t) ^ 2 - (q - t) ^ 2) =
      (n - q * C ^ 2 * s) ^ 2 + 2 * C ^ 2 * q * (s * n + t) +
        C ^ 2 * ((s * n - t) * (s * n + t)) := by
    linear_combination C ^ 2 * ha2 - (1 + C ^ 2 * s ^ 2) * hqC
  have hT1 : 0 ≤ (n - q * C ^ 2 * s) ^ 2 := sq_nonneg _
  have hsn : 0 ≤ s * n + t := by linarith
  have hsn' : 0 ≤ s * n - t := by linarith
  have hT2 : 0 ≤ 2 * C ^ 2 * q * (s * n + t) := by positivity
  have hT3 : 0 ≤ C ^ 2 * ((s * n - t) * (s * n + t)) := by positivity
  have hdiff : 0 ≤ (k - t) ^ 2 - (q - t) ^ 2 := by
    by_contra hc
    push_neg at hc
    have := mul_neg_of_pos_of_neg hC2 hc
    linarith
  refine ⟨?_, ?_⟩
  · by_cases hqt : q ≤ t
    · linarith
    · push_neg at hqt
      have h1 : q - t ≤ k - t := by
        by_contra h'
        push_neg at h'
        have := mul_self_lt_mul_self ha.le h'
        nlinarith
      linarith
  · intro hkq
    have hzero : C ^ 2 * ((k - t) ^ 2 - (q - t) ^ 2) = 0 := by rw [hkq]; ring
    rw [hkey] at hzero
    have e1 : (n - q * C ^ 2 * s) ^ 2 = 0 := by linarith
    have e2 : 2 * C ^ 2 * q * (s * n + t) = 0 := by linarith
    refine ⟨?_, ?_⟩
    · have := pow_eq_zero_iff (n := 2) (by norm_num) |>.1 e1
      linarith
    · rcases mul_eq_zero.1 e2 with h | h
      · exfalso
        have : 0 < 2 * C ^ 2 * q := by positivity
        linarith
      · linarith

/-- The real algebra of the converse: with `t = −β n²`, `s = β n`, `β = 1/(C² q)`, `k > 0` and the
invariant, `k = q`. -/
lemma alg_converse (C q n k : ℝ) (hC : 0 < C) (hq : 0 < q)
    (hqC : q ^ 2 * C ^ 2 = C ^ 2 - n ^ 2) (hk : 0 < k)
    (hinv : (k - -(1 / (C ^ 2 * q)) * n ^ 2) ^ 2 - C ^ 2 * ((1 / (C ^ 2 * q)) * n) ^ 2 = 1) :
    k = q := by
  have hC2 : 0 < C ^ 2 := by positivity
  have hCq : 0 < C ^ 2 * q := by positivity
  set a := k + n ^ 2 / (C ^ 2 * q) with hadef
  have ha2 : a ^ 2 = (1 / q) ^ 2 := by
    have e : (k - -(1 / (C ^ 2 * q)) * n ^ 2) = a := by rw [hadef]; ring
    rw [e] at hinv
    have e2 : C ^ 2 * ((1 / (C ^ 2 * q)) * n) ^ 2 = n ^ 2 / (C ^ 2 * q ^ 2) := by
      field_simp
    rw [e2] at hinv
    have e3 : (1 / q) ^ 2 = 1 + n ^ 2 / (C ^ 2 * q ^ 2) := by
      field_simp
      linarith
    linarith
  have ha : 0 < a := by
    have : 0 ≤ n ^ 2 / (C ^ 2 * q) := by positivity
    linarith
  have ha' : a = 1 / q := by
    have h1 : 0 < 1 / q := by positivity
    have := (sq_eq_sq₀ ha.le h1.le).1 ha2
    exact this
  have : k = 1 / q - n ^ 2 / (C ^ 2 * q) := by linarith
  rw [this]
  field_simp
  linarith

/-- **One side.** A forward clock (`k > 0`) whose store keeps its own invariant at `V` is never
slower than the centre's clock there, and equals it exactly when `c = −(1/(C² q)) V`, that is,
exactly when its derivative is the centre's (`cq_hasFDerivAt` of the derivation). -/
theorem invariant_one_side {C : ℝ} (hC : 0 < C) {V : F} (hV : ‖V‖ < C) (k : ℝ) (c : F)
    (hk : 0 < k) (hinv : (k - ⟪c, V⟫) ^ 2 - C ^ 2 * ‖c‖ ^ 2 = 1) :
    cq C V ≤ k ∧ (k = cq C V ↔ c = -(1 / (C ^ 2 * cq C V)) • V) := by
  have hq := cq_pos hC hV
  have hq2 := cq_sq hC hV
  have hC2 : 0 < C ^ 2 := by positivity
  have hqC : cq C V ^ 2 * C ^ 2 = C ^ 2 - ‖V‖ ^ 2 := by
    rw [hq2]; field_simp
  have hCS : |⟪c, V⟫| ≤ ‖c‖ * ‖V‖ := abs_real_inner_le_norm c V
  have hA := alg_one_side C (cq C V) ‖V‖ ‖c‖ ⟪c, V⟫ k hC hq (norm_nonneg V) (norm_nonneg c) hV hqC
    (le_of_abs_le hCS) (neg_le_of_abs_le hCS) hk hinv
  refine ⟨hA.1, ?_⟩
  constructor
  · intro hkq
    obtain ⟨hn, ht⟩ := hA.2 hkq
    have hβ : 0 < 1 / (C ^ 2 * cq C V) := by positivity
    have hs : ‖c‖ = 1 / (C ^ 2 * cq C V) * ‖V‖ := by
      rw [hn]; field_simp
    have hnorm : ‖c + (1 / (C ^ 2 * cq C V)) • V‖ ^ 2 = 0 := by
      rw [norm_add_sq_real, real_inner_smul_right, norm_smul, Real.norm_of_nonneg hβ.le, ht, hs]
      ring
    have h0 : c + (1 / (C ^ 2 * cq C V)) • V = 0 := by
      have := pow_eq_zero_iff (n := 2) (by norm_num) |>.1 hnorm
      exact norm_eq_zero.1 this
    rw [neg_smul]
    exact eq_neg_of_add_eq_zero_left h0
  · intro hc
    have hβ : 0 < 1 / (C ^ 2 * cq C V) := by positivity
    have htc : ⟪c, V⟫ = -(1 / (C ^ 2 * cq C V)) * ‖V‖ ^ 2 := by
      rw [hc, real_inner_smul_left, real_inner_self_eq_norm_sq]
    have hsc : ‖c‖ = (1 / (C ^ 2 * cq C V)) * ‖V‖ := by
      rw [hc, norm_smul, Real.norm_eq_abs, abs_neg, abs_of_pos hβ]
    rw [htc, hsc] at hinv
    exact alg_converse C (cq C V) ‖V‖ k hC hq hqC hk hinv

/-- **C3 on N clocks, pointwise, under the per-store invariant.** Every entry positive, every
store running forward and keeping its own invariant at `V`, and the value half of SA-5 for the
whole (`Σ eᵢ kᵢ = (Σ eᵢ) q`): every store rides the centre's clock at `V`, its derivative included.
No neighbourhood and no side hypothesis is needed: the invariant gives the side. -/
theorem invariant_store_C3 {ι : Type*} [Fintype ι] {C : ℝ} (hC : 0 < C) {V : F} (hV : ‖V‖ < C)
    (e k : ι → ℝ) (c : ι → F) (he : ∀ i, 0 < e i) (hk : ∀ i, 0 < k i)
    (hinv : ∀ i, (k i - ⟪c i, V⟫) ^ 2 - C ^ 2 * ‖c i‖ ^ 2 = 1)
    (hval : ∑ i, e i * k i = (∑ i, e i) * cq C V) :
    ∀ i, k i = cq C V ∧ c i = -(1 / (C ^ 2 * cq C V)) • V := by
  have hside : ∀ i, cq C V ≤ k i := fun i => (invariant_one_side hC hV (k i) (c i) (hk i) (hinv i)).1
  have hsum : ∑ i, e i * (k i - cq C V) = 0 := by
    rw [show ∑ i, e i * (k i - cq C V) = ∑ i, e i * k i - (∑ i, e i) * cq C V by
      rw [Finset.sum_mul, ← Finset.sum_sub_distrib]; exact Finset.sum_congr rfl fun i _ => by ring,
      hval, sub_self]
  have hz := (Finset.sum_eq_zero_iff_of_nonneg
    (fun i _ => mul_nonneg (he i).le (sub_nonneg.2 (hside i)))).1 hsum
  intro i
  have hki : k i = cq C V := by
    rcases mul_eq_zero.1 (hz i (mem_univ i)) with h | h
    · exact absurd h (he i).ne'
    · linarith
  exact ⟨hki, (invariant_one_side hC hV (k i) (c i) (hk i) (hinv i)).2.1 hki⟩

/-- **The signed form on N clocks, one-sided class.** Entries of any sign; every negative entry on
the centre's clock at `V`; every other entry's clock no slower than the centre's; the value half of
SA-5 for the whole: every positive entry rides the centre's clock at `V`. -/
theorem signed_one_sided {ι : Type*} [Fintype ι] (e k : ι → ℝ) (q : ℝ)
    (hneg : ∀ i, e i < 0 → k i = q) (hside : ∀ i, 0 ≤ e i → q ≤ k i)
    (hval : ∑ i, e i * k i = (∑ i, e i) * q) : ∀ i, 0 < e i → k i = q := by
  have hsum : ∑ i, e i * (k i - q) = 0 := by
    rw [show ∑ i, e i * (k i - q) = ∑ i, e i * k i - (∑ i, e i) * q by
      rw [Finset.sum_mul, ← Finset.sum_sub_distrib]; exact Finset.sum_congr rfl fun i _ => by ring,
      hval, sub_self]
  have hnn : ∀ i ∈ (univ : Finset ι), 0 ≤ e i * (k i - q) := by
    intro i _
    by_cases h : e i < 0
    · rw [hneg i h, sub_self, mul_zero]
    · push_neg at h
      exact mul_nonneg h (sub_nonneg.2 (hside i h))
  have hz := (Finset.sum_eq_zero_iff_of_nonneg hnn).1 hsum
  intro i hi
  rcases mul_eq_zero.1 (hz i (mem_univ i)) with h | h
  · exact absurd h hi.ne'
  · linarith

/-- **A3-M for the two-clock whole with a free constant.** `P = χ H V` along `V ≠ 0` at two speeds
with energy factors `γ₁ ≠ γ₂` and any `χ ≠ 0`: `S_off = 0`. (At one speed a `χ` always exists when
`H ≠ 0`.) Here `P = γ S_on V/C²`, `H = γ S_on + S_off`, read along `V`. -/
theorem inertia_clause_two_speeds (C χ γ₁ γ₂ Son Soff : ℝ) (hC : 0 < C) (hχ : χ ≠ 0)
    (hγ : γ₁ ≠ γ₂) (h1 : γ₁ * Son / C ^ 2 = χ * (γ₁ * Son + Soff))
    (h2 : γ₂ * Son / C ^ 2 = χ * (γ₂ * Son + Soff)) : Soff = 0 := by
  have hC2 : C ^ 2 ≠ 0 := by positivity
  have hprod : Son * Soff * (γ₁ - γ₂) = 0 := by
    have e : Son * Soff * (γ₁ - γ₂) / C ^ 2 =
        (γ₁ * Son / C ^ 2 - χ * (γ₁ * Son + Soff)) * (γ₂ * Son + Soff) -
          (γ₂ * Son / C ^ 2 - χ * (γ₂ * Son + Soff)) * (γ₁ * Son + Soff) := by
      field_simp; ring
    rw [h1, h2, sub_self, sub_self, zero_mul, zero_mul, sub_self] at e
    have := div_eq_zero_iff.1 e
    rcases this with h | h
    · exact h
    · exact absurd h hC2
  rcases mul_eq_zero.1 hprod with h | h
  · rcases mul_eq_zero.1 h with h' | h'
    · rw [h'] at h1
      simp only [mul_zero, zero_div, zero_add] at h1
      have : χ * Soff = 0 := by linarith
      rcases mul_eq_zero.1 this with h'' | h''
      · exact absurd h'' hχ
      · exact h''
    · exact h'
  · exact absurd (sub_eq_zero.1 h) hγ

/-- **The dichotomy without GR3 at rest.** Coefficients `eᵢ k₀ᵢ > 0` (`k₀ᵢ` each clock's rate at rest),
and SA-5's value half with the whole's rest amount `E₀ = Σ eᵢ k₀ᵢ`: either every clock is its rest
rate times the centre's (`kᵢ = k₀ᵢ q`), or the ratios `kᵢ/k₀ᵢ` lie on both sides of `q`. The
derivation's `positive_dichotomy` is the instance `k₀ᵢ = 1`. -/
theorem ratio_dichotomy {ι : Type*} [Fintype ι] (e k k0 : ι → ℝ) (q : ℝ)
    (ha : ∀ i, 0 < e i * k0 i) (hval : ∑ i, e i * k i = (∑ i, e i * k0 i) * q) :
    (∀ i, k i = k0 i * q) ∨ ((∃ i, q < k i / k0 i) ∧ (∃ j, k j / k0 j < q)) := by
  have hk0 : ∀ i, k0 i ≠ 0 := fun i h => by have := ha i; rw [h, mul_zero] at this; exact lt_irrefl 0 this
  set a : ι → ℝ := fun i => e i * k0 i
  set r : ι → ℝ := fun i => k i / k0 i
  have hvr : ∑ i, a i * r i = (∑ i, a i) * q := by
    rw [← hval]
    refine Finset.sum_congr rfl fun i _ => ?_
    simp only [a, r]
    field_simp [hk0 i]
  by_cases h1 : ∃ i, q < r i
  · by_cases h2 : ∃ j, r j < q
    · exact Or.inr ⟨h1, h2⟩
    · push_neg at h2
      left
      have hsum : ∑ i, a i * (r i - q) = 0 := by
        rw [show ∑ i, a i * (r i - q) = ∑ i, a i * r i - (∑ i, a i) * q by
          rw [Finset.sum_mul, ← Finset.sum_sub_distrib]; exact Finset.sum_congr rfl fun i _ => by ring,
          hvr, sub_self]
      have hz := (Finset.sum_eq_zero_iff_of_nonneg
        (fun i _ => mul_nonneg (ha i).le (sub_nonneg.2 (h2 i)))).1 hsum
      intro i
      rcases mul_eq_zero.1 (hz i (mem_univ i)) with h | h
      · exact absurd h (ha i).ne'
      · have : r i = q := by linarith
        simp only [r] at this
        field_simp [hk0 i] at this
        linarith
  · push_neg at h1
    left
    have hsum : ∑ i, a i * (q - r i) = 0 := by
      rw [show ∑ i, a i * (q - r i) = (∑ i, a i) * q - ∑ i, a i * r i by
        rw [Finset.sum_mul, ← Finset.sum_sub_distrib]; exact Finset.sum_congr rfl fun i _ => by ring,
        hvr, sub_self]
    have hz := (Finset.sum_eq_zero_iff_of_nonneg
      (fun i _ => mul_nonneg (ha i).le (sub_nonneg.2 (h1 i)))).1 hsum
    intro i
    rcases mul_eq_zero.1 (hz i (mem_univ i)) with h | h
    · exact absurd h (ha i).ne'
    · have : r i = q := by linarith
      simp only [r] at this
      field_simp [hk0 i] at this
      linarith

/-- **A clock slower than the centre's breaks its store's own invariant**, whatever its derivative:
the stores of the counterexample class with `δᵢ < 0` (`k_i < q` at every `X ≠ 0`) never keep
`H_i² − C²‖P_i‖² = e_i²`. -/
theorem slow_store_off_invariant {C : ℝ} (hC : 0 < C) {V : F} (hV : ‖V‖ < C) (k : ℝ) (c : F)
    (hk : 0 < k) (hslow : k < cq C V) : (k - ⟪c, V⟫) ^ 2 - C ^ 2 * ‖c‖ ^ 2 ≠ 1 := by
  intro h
  have := (invariant_one_side hC hV k c hk h).1
  linarith

/-- **The counterexample class is not empty for any two nonzero entries, of any signs** (the
derivation's `both_sides_nonempty` is the case of two positive entries). With `e a > 0 > e b` (a
store and a binding) the two `δ` have the same sign: both entries run on one side of the centre's
clock. -/
theorem nonempty_any_two_nonzero {ι : Type*} [Fintype ι] [DecidableEq ι] (e : ι → ℝ) {a b : ι}
    (hab : a ≠ b) (ha : e a ≠ 0) (hb : e b ≠ 0) :
    ∃ δ : ι → ℝ, ∑ i, e i * δ i = 0 ∧ (∀ i, -1 ≤ δ i ∧ δ i ≤ 1) ∧ δ a ≠ 0 ∧ δ b ≠ 0 := by
  have hs : 0 < |e a| + |e b| := by
    have := abs_pos.2 ha; have := abs_nonneg (e b); linarith
  let δ : ι → ℝ := fun i => if i = a then -(e b / (|e a| + |e b|)) else
    if i = b then e a / (|e a| + |e b|) else 0
  have hda : δ a = -(e b / (|e a| + |e b|)) := by simp [δ]
  have hdb : δ b = e a / (|e a| + |e b|) := by simp [δ, hab.symm]
  refine ⟨δ, ?_, ?_, ?_, ?_⟩
  · rw [Fintype.sum_eq_add a b hab]
    · rw [hda, hdb]; field_simp; ring
    · intro i ⟨hia, hib⟩; simp [δ, hia, hib]
  · intro i
    have hb1 : |e b| / (|e a| + |e b|) ≤ 1 := by
      rw [div_le_one hs]; have := abs_nonneg (e a); linarith
    have ha1 : |e a| / (|e a| + |e b|) ≤ 1 := by
      rw [div_le_one hs]; have := abs_nonneg (e b); linarith
    by_cases hia : i = a
    · rw [hia, hda]
      have h1 : |e b / (|e a| + |e b|)| ≤ 1 := by rw [abs_div, abs_of_pos hs]; exact hb1
      obtain ⟨h2, h3⟩ := abs_le.1 h1
      constructor <;> linarith
    · by_cases hib : i = b
      · rw [hib, hdb]
        have h1 : |e a / (|e a| + |e b|)| ≤ 1 := by rw [abs_div, abs_of_pos hs]; exact ha1
        obtain ⟨h2, h3⟩ := abs_le.1 h1
        constructor <;> linarith
      · have : δ i = 0 := by simp [δ, hia, hib]
        rw [this]; norm_num
  · rw [hda]; exact neg_ne_zero.2 (div_ne_zero hb hs.ne')
  · rw [hdb]; exact div_ne_zero ha hs.ne'

end CheckEnergyC3

#print axioms CheckEnergyC3.slow_store_off_invariant
#print axioms CheckEnergyC3.nonempty_any_two_nonzero
#print axioms CheckEnergyC3.store_invariant_iff
#print axioms CheckEnergyC3.invariant_one_side
#print axioms CheckEnergyC3.invariant_store_C3
#print axioms CheckEnergyC3.signed_one_sided
#print axioms CheckEnergyC3.inertia_clause_two_speeds
#print axioms CheckEnergyC3.ratio_dichotomy
