import Mathlib

/-!
# CHECK-C3-8F, the checker's own scratch (no build; `lake -d LEAN\patterns env lean`
only)

The independent check of the identity (8f) of DERIVE-ENERGY-C3 (offered for the freeze as C3-X (g)),
of the scope of its rule-8 sentence on GR3, and of the lower bound added to C3-X (f). Nothing here
is frozen and nothing is a Lean writer's file. Every statement is general: every real inner-product
space of velocities, every `C > 0`, every velocity below `C`, every index `δ` in the range named,
every finite family of entries of any sign.

* `kx_hasFDerivAt`: the clock `kᵢ(X) = q(X)(1 + δ(1 − q(X)))` of C3-X has the derivative
  `(1 + δ − 2δ q(X)) • dq(X)` that (8f) and C3-X (g) use.
* `identity_8f`: (8f) exactly, at every velocity below `C`.
* `c3x_g_sharp`, `c3x_g`: the store's clock-level invariant breaks at every nonzero velocity for
  `−2 ≤ δ ≤ 1`, `δ ≠ 0` (sharp), hence for C3-X (g)'s `−1 ≤ δ ≤ 1`; `c3x_g_sign` its sign.
* `store_8f`: the same for the store's own `Hᵢ² − C²‖Pᵢ‖² = eᵢ²`, for every `eᵢ ≠ 0`;
  `zero_store_keeps`: a store of zero energy keeps it on every clock.
* `bound_needed`: for `δ > 1` or `δ < −2` there is a nonzero velocity below `C` at which a store of
  the class, off the centre's clock, keeps its clock-level invariant.
* `abs_slow_store_off_invariant`, `c3x_f_sharp`, `c3x_f`, `f_needs_lower_bound`: C3-X (f) holds for
  `−2 ≤ δ < 0` (sharp), hence with the fixer's `−1 ≤ δ`, and fails without a lower bound.
* `invariant_signed_dichotomy`, `edge_7c`: the exact scope of the rule-8 sentence.
-/

set_option linter.unusedVariables false

open scoped BigOperators InnerProductSpace RealInnerProductSpace
open Finset

namespace CheckC38f

variable {F : Type*} [NormedAddCommGroup F] [InnerProductSpace ℝ F]

/-- The centre's clock `q(W) = √(1 − ‖W‖²/C²)` (the derivation's `cq`). -/
noncomputable def cq (C : ℝ) (W : F) : ℝ := Real.sqrt (1 - ‖W‖ ^ 2 / C ^ 2)

lemma rad_pos {C : ℝ} (hC : 0 < C) {V : F} (hV : ‖V‖ < C) : 0 < 1 - ‖V‖ ^ 2 / C ^ 2 := by
  have h1 : ‖V‖ ^ 2 < C ^ 2 := by nlinarith [norm_nonneg V]
  rw [sub_pos, div_lt_one (by positivity)]; exact h1

lemma cq_pos {C : ℝ} (hC : 0 < C) {V : F} (hV : ‖V‖ < C) : 0 < cq C V :=
  Real.sqrt_pos.2 (rad_pos hC hV)

lemma cq_sq {C : ℝ} (hC : 0 < C) {V : F} (hV : ‖V‖ < C) :
    cq C V ^ 2 = 1 - ‖V‖ ^ 2 / C ^ 2 :=
  Real.sq_sqrt (rad_pos hC hV).le

lemma cq_lt_one {C : ℝ} (hC : 0 < C) {V : F} (hV0 : V ≠ 0) : cq C V < 1 := by
  unfold cq
  rw [Real.sqrt_lt' one_pos]
  have : 0 < ‖V‖ ^ 2 / C ^ 2 := by
    have := norm_pos_iff.2 hV0
    positivity
  linarith

/-- The derivative of the centre's clock (the derivation's `cq_hasFDerivAt`, re-proved here). -/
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

/-- `dq(X) = −(1/(C² q(X))) ⟪X, ·⟫`. -/
noncomputable def dcq (C : ℝ) (X : F) : F →L[ℝ] ℝ := -(1 / (C ^ 2 * cq C X)) • innerSL ℝ X

/-- The clock of C3-X with index `δ`: `k(X) = q(X)(1 + δ(1 − q(X)))`. -/
noncomputable def kx (C δ : ℝ) (X : F) : ℝ := cq C X * (1 + δ * (1 - cq C X))

/-- Its derivative as (8f) and C3-X (g) write it: `(1 + δ − 2δ q(X)) • dq(X)`. -/
noncomputable def dkx (C δ : ℝ) (X : F) : F →L[ℝ] ℝ := (1 + δ - 2 * δ * cq C X) • dcq C X

/-- `dkx` is the derivative of `kx`, at every velocity below `C`. -/
theorem kx_hasFDerivAt {C : ℝ} (hC : 0 < C) (δ : ℝ) {X : F} (hX : ‖X‖ < C) :
    HasFDerivAt (kx C δ) (dkx C δ X) X := by
  have hq := cq_hasFDerivAt hC hX
  have hg : HasDerivAt (fun s : ℝ => s * (1 + δ * (1 - s))) (1 + δ - 2 * δ * cq C X) (cq C X) := by
    have h1 := hasDerivAt_id' (cq C X)
    have h2 : HasDerivAt (fun s : ℝ => 1 + δ * (1 - s)) (δ * (-1)) (cq C X) := by
      have := (((hasDerivAt_id' (cq C X)).const_sub 1).const_mul δ).const_add 1
      convert this using 1
    have := h1.mul h2
    convert this using 1
    ring
  have hc := hg.comp_hasFDerivAt X hq
  exact hc

lemma dcq_apply_self {C : ℝ} (hC : 0 < C) {X : F} (hX : ‖X‖ < C) :
    dcq C X X = -(1 - cq C X ^ 2) / cq C X := by
  have hq := cq_pos hC hX
  unfold dcq
  rw [ContinuousLinearMap.smul_apply, innerSL_apply_apply, real_inner_self_eq_norm_sq, smul_eq_mul,
    cq_sq hC hX]
  field_simp
  ring

lemma dcq_norm_sq {C : ℝ} (hC : 0 < C) {X : F} (hX : ‖X‖ < C) :
    C ^ 2 * ‖dcq C X‖ ^ 2 = (1 - cq C X ^ 2) / cq C X ^ 2 := by
  have hq := cq_pos hC hX
  have hβ : 0 < 1 / (C ^ 2 * cq C X) := by positivity
  unfold dcq
  rw [norm_smul, innerSL_apply_norm, Real.norm_eq_abs, abs_neg, abs_of_pos hβ, cq_sq hC hX]
  have hq2 : cq C X ^ 2 = 1 - ‖X‖ ^ 2 / C ^ 2 := cq_sq hC hX
  rw [← hq2]
  have h3 : ‖X‖ ^ 2 = C ^ 2 * (1 - cq C X ^ 2) := by rw [hq2]; field_simp; ring
  rw [mul_pow, h3]
  field_simp

/-- **(8f), exactly.** At every velocity `X` below `C`, with `q = q(X)`:
`(k(X) − dk(X)(X))² − C²‖dk(X)‖² − 1 = δ(1 − q)[2 + δ(1 − q − q² − q³)]`. -/
theorem identity_8f {C : ℝ} (hC : 0 < C) (δ : ℝ) {X : F} (hX : ‖X‖ < C) :
    (kx C δ X - dkx C δ X X) ^ 2 - C ^ 2 * ‖dkx C δ X‖ ^ 2 - 1 =
      δ * (1 - cq C X) * (2 + δ * (1 - cq C X - cq C X ^ 2 - cq C X ^ 3)) := by
  have hq := cq_pos hC hX
  have ha : dkx C δ X X = (1 + δ - 2 * δ * cq C X) * (-(1 - cq C X ^ 2) / cq C X) := by
    unfold dkx
    rw [ContinuousLinearMap.smul_apply, smul_eq_mul, dcq_apply_self hC hX]
  have hb : C ^ 2 * ‖dkx C δ X‖ ^ 2 =
      (1 + δ - 2 * δ * cq C X) ^ 2 * ((1 - cq C X ^ 2) / cq C X ^ 2) := by
    unfold dkx
    rw [norm_smul, Real.norm_eq_abs, mul_pow, sq_abs, ← dcq_norm_sq hC hX]
    ring
  rw [ha, hb]
  unfold kx
  field_simp
  ring

/-- The bracket of (8f) is positive for `0 < q < 1` and `−2 ≤ δ ≤ 1`. -/
lemma bracket_pos (q δ : ℝ) (hq0 : 0 < q) (hq1 : q < 1) (h1 : -2 ≤ δ) (h2 : δ ≤ 1) :
    0 < 2 + δ * (1 - q - q ^ 2 - q ^ 3) := by
  set p := 1 - q - q ^ 2 - q ^ 3 with hp
  have hp1 : p < 1 := by have : 0 < q + q ^ 2 + q ^ 3 := by positivity
                         linarith
  have hp2 : -2 < p := by
    have h3 : q ^ 2 < 1 := by nlinarith
    have h4 : q ^ 3 < 1 := by nlinarith
    linarith
  have key : 3 * (2 + δ * p) = (δ + 2) * (p + 2) + 2 * ((1 - δ) * (1 - p)) := by ring
  have hA : 0 ≤ (δ + 2) * (p + 2) := mul_nonneg (by linarith) (by linarith)
  rcases lt_or_eq_of_le h2 with hlt | heq
  · have hB : 0 < 2 * ((1 - δ) * (1 - p)) := by
      have : 0 < (1 - δ) * (1 - p) := mul_pos (by linarith) (by linarith)
      linarith
    linarith
  · have hA' : 0 < (δ + 2) * (p + 2) := mul_pos (by linarith) (by linarith)
    have hB : 0 ≤ 2 * ((1 - δ) * (1 - p)) := by rw [heq]; norm_num
    linarith

/-- **(8f), the sharp form.** For `−2 ≤ δ ≤ 1`, `δ ≠ 0`, at every nonzero velocity below `C`, the
clock of C3-X with its own derivative breaks the per-store invariant. -/
theorem c3x_g_sharp {C : ℝ} (hC : 0 < C) {δ : ℝ} (h1 : -2 ≤ δ) (h2 : δ ≤ 1) (hδ : δ ≠ 0)
    {X : F} (hX : ‖X‖ < C) (hX0 : X ≠ 0) :
    (kx C δ X - dkx C δ X X) ^ 2 - C ^ 2 * ‖dkx C δ X‖ ^ 2 ≠ 1 := by
  intro heq
  have hid := identity_8f hC δ hX
  have hq0 := cq_pos hC hX
  have hq1 := cq_lt_one hC hX0
  have hB := bracket_pos (cq C X) δ hq0 hq1 h1 h2
  have hz : δ * (1 - cq C X) * (2 + δ * (1 - cq C X - cq C X ^ 2 - cq C X ^ 3)) = 0 := by
    linarith
  rcases mul_eq_zero.1 hz with h | h
  · rcases mul_eq_zero.1 h with h' | h'
    · exact hδ h'
    · linarith
  · linarith

/-- **The sign.** A faster store of the class (`δ > 0`) reads more than `1`, a slower one less. -/
theorem c3x_g_sign {C : ℝ} (hC : 0 < C) {δ : ℝ} (h1 : -2 ≤ δ) (h2 : δ ≤ 1)
    {X : F} (hX : ‖X‖ < C) (hX0 : X ≠ 0) :
    (0 < δ → 1 < (kx C δ X - dkx C δ X X) ^ 2 - C ^ 2 * ‖dkx C δ X‖ ^ 2) ∧
    (δ < 0 → (kx C δ X - dkx C δ X X) ^ 2 - C ^ 2 * ‖dkx C δ X‖ ^ 2 < 1) := by
  have hid := identity_8f hC δ hX
  have hq0 := cq_pos hC hX
  have hq1 := cq_lt_one hC hX0
  have hB := bracket_pos (cq C X) δ hq0 hq1 h1 h2
  have h1q : 0 < 1 - cq C X := by linarith
  refine ⟨fun hd => ?_, fun hd => ?_⟩
  · have : 0 < δ * (1 - cq C X) * (2 + δ * (1 - cq C X - cq C X ^ 2 - cq C X ^ 3)) :=
      mul_pos (mul_pos hd h1q) hB
    linarith
  · have : δ * (1 - cq C X) * (2 + δ * (1 - cq C X - cq C X ^ 2 - cq C X ^ 3)) < 0 :=
      mul_neg_of_neg_of_pos (mul_neg_of_neg_of_pos hd h1q) hB
    linarith

/-- **C3-X (g) as offered for the freeze**, with the derivative of each clock made part of the
statement: for every index family `δ`, every `i` with `−1 ≤ δᵢ ≤ 1`, `δᵢ ≠ 0`, and every nonzero
velocity below `C`, `dkx` is the derivative of `kᵢ` there and the clock-level invariant breaks. -/
theorem c3x_g {ι : Type*} (δ : ι → ℝ) {C : ℝ} (hC : 0 < C) :
    ∀ i, -1 ≤ δ i → δ i ≤ 1 → δ i ≠ 0 → ∀ X : F, ‖X‖ < C → X ≠ 0 →
      HasFDerivAt (kx C (δ i)) (dkx C (δ i) X) X ∧
      (kx C (δ i) X - dkx C (δ i) X X) ^ 2 - C ^ 2 * ‖dkx C (δ i) X‖ ^ 2 ≠ 1 :=
  fun i h1 h2 h0 X hX hX0 =>
    ⟨kx_hasFDerivAt hC (δ i) hX, c3x_g_sharp hC (by linarith) h2 h0 hX hX0⟩

/-- **The store's own invariant**, `Hᵢ = eᵢ(k − dk(X)(X))`, `Pᵢ = −eᵢ dk`: for every `eᵢ ≠ 0` and
`−2 ≤ δ ≤ 1`, `δ ≠ 0`, it breaks at every nonzero velocity below `C`. -/
theorem store_8f {C : ℝ} (hC : 0 < C) {δ e : ℝ} (he : e ≠ 0) (h1 : -2 ≤ δ) (h2 : δ ≤ 1)
    (hδ : δ ≠ 0) {X : F} (hX : ‖X‖ < C) (hX0 : X ≠ 0) :
    (e * (kx C δ X - dkx C δ X X)) ^ 2 - C ^ 2 * ‖(-e) • dkx C δ X‖ ^ 2 ≠ e ^ 2 := by
  intro heq
  apply c3x_g_sharp hC h1 h2 hδ hX hX0
  have he2 : 0 < e ^ 2 := by positivity
  rw [norm_smul, Real.norm_eq_abs, abs_neg, mul_pow, mul_pow, sq_abs] at heq
  have h' : e ^ 2 * ((kx C δ X - dkx C δ X X) ^ 2 - C ^ 2 * ‖dkx C δ X‖ ^ 2) = e ^ 2 * 1 := by
    linear_combination heq
  exact mul_left_cancel₀ he2.ne' h'

/-- **A store of zero energy keeps its own invariant on every clock** (`Hᵢ = Pᵢ = 0`): the wording
"every store off the centre's clock breaks its own invariant" needs `eᵢ ≠ 0`. -/
theorem zero_store_keeps (C k : ℝ) (t : ℝ) (L : F →L[ℝ] ℝ) :
    ((0 : ℝ) * (k - t)) ^ 2 - C ^ 2 * ‖(-(0 : ℝ)) • L‖ ^ 2 = (0 : ℝ) ^ 2 := by
  simp

/-- **The bound on `δ` is needed.** For every `δ > 1` and every `δ < −2`, in every space with a unit
vector and for every `C > 0`, there is a nonzero velocity below `C` at which the clock of C3-X is
off the centre's clock and keeps the clock-level invariant with its own derivative. -/
theorem bound_needed {C : ℝ} (hC : 0 < C) {δ : ℝ} (hδ : 1 < δ ∨ δ < -2) {u : F} (hu : ‖u‖ = 1) :
    ∃ X : F, ‖X‖ < C ∧ X ≠ 0 ∧ kx C δ X ≠ cq C X ∧
      (kx C δ X - dkx C δ X X) ^ 2 - C ^ 2 * ‖dkx C δ X‖ ^ 2 = 1 := by
  have hδ0 : δ ≠ 0 := by rcases hδ with h | h <;> intro h0 <;> linarith
  set y := -2 / δ with hy
  -- p(0) = 1, p(1) = −2; y lies strictly between them
  have hy1 : -2 < y ∧ y < 1 := by
    rcases hδ with h | h
    · have hpos : 0 < δ := by linarith
      constructor
      · rw [hy, lt_div_iff₀ hpos]; linarith
      · have : y < 0 := by rw [hy]; exact div_neg_of_neg_of_pos (by norm_num) hpos
        linarith
    · have hneg : δ < 0 := by linarith
      constructor
      · have : 0 < y := by rw [hy]; exact div_pos_of_neg_of_neg (by norm_num) hneg
        linarith
      · rw [hy, div_lt_iff_of_neg hneg]; linarith
  have hcont : ContinuousOn (fun s : ℝ => 1 - s - s ^ 2 - s ^ 3) (Set.Icc 0 1) := by
    fun_prop
  have hmem : y ∈ Set.Icc ((fun s : ℝ => 1 - s - s ^ 2 - s ^ 3) 1)
      ((fun s : ℝ => 1 - s - s ^ 2 - s ^ 3) 0) := by
    simp only
    constructor <;> linarith [hy1.1, hy1.2]
  obtain ⟨s, ⟨hs0, hs1⟩, hps⟩ := intermediate_value_Icc' (zero_le_one) hcont hmem
  simp only at hps
  have hs0' : 0 < s := by
    rcases lt_or_eq_of_le hs0 with h | h
    · exact h
    · rw [← h] at hps; norm_num at hps; linarith [hy1.2]
  have hs1' : s < 1 := by
    rcases lt_or_eq_of_le hs1 with h | h
    · exact h
    · rw [h] at hps; norm_num at hps; linarith [hy1.1]
  -- the velocity with q = s
  have hr : 0 < 1 - s ^ 2 := by nlinarith
  set X : F := (C * Real.sqrt (1 - s ^ 2)) • u with hXdef
  have hsq : Real.sqrt (1 - s ^ 2) ^ 2 = 1 - s ^ 2 := Real.sq_sqrt hr.le
  have hsqpos : 0 < Real.sqrt (1 - s ^ 2) := Real.sqrt_pos.2 hr
  have hnX : ‖X‖ = C * Real.sqrt (1 - s ^ 2) := by
    rw [hXdef, norm_smul, hu, mul_one, Real.norm_of_nonneg (by positivity)]
  have hXC : ‖X‖ < C := by
    rw [hnX]
    have : Real.sqrt (1 - s ^ 2) < 1 := by
      rw [Real.sqrt_lt' one_pos]; nlinarith
    nlinarith
  have hX0 : X ≠ 0 := by
    intro h
    have : ‖X‖ = 0 := by rw [h, norm_zero]
    rw [hnX] at this
    have : 0 < C * Real.sqrt (1 - s ^ 2) := by positivity
    linarith
  have hq : cq C X = s := by
    unfold cq
    rw [hnX, mul_pow, hsq]
    have : 1 - C ^ 2 * (1 - s ^ 2) / C ^ 2 = s ^ 2 := by field_simp; ring
    rw [this, Real.sqrt_sq hs0]
  refine ⟨X, hXC, hX0, ?_, ?_⟩
  · unfold kx
    rw [hq]
    intro h
    have : s * (δ * (1 - s)) = 0 := by linarith
    rcases mul_eq_zero.1 this with h' | h'
    · linarith
    · rcases mul_eq_zero.1 h' with h'' | h''
      · exact hδ0 h''
      · linarith
  · have hid := identity_8f hC δ hXC
    rw [hq] at hid
    have hb : 2 + δ * (1 - s - s ^ 2 - s ^ 3) = 0 := by
      rw [hps, hy]; field_simp; ring
    rw [hb, mul_zero] at hid
    linarith

/-- **A clock with `|k| < q` breaks the per-store invariant for every derivative `c`.** (The check's
`slow_store_off_invariant` is the case `0 < k`.) -/
theorem abs_slow_store_off_invariant {C : ℝ} (hC : 0 < C) {V : F} (hV : ‖V‖ < C) (k : ℝ) (c : F)
    (hk : |k| < cq C V) : (k - ⟪c, V⟫) ^ 2 - C ^ 2 * ‖c‖ ^ 2 < 1 := by
  have hq := cq_pos hC hV
  have hq2 := cq_sq hC hV
  have hC2 : 0 < C ^ 2 := by positivity
  have hCS : |⟪c, V⟫| ≤ ‖c‖ * ‖V‖ := abs_real_inner_le_norm c V
  have h1 : |k - ⟪c, V⟫| < cq C V + ‖c‖ * ‖V‖ := by
    calc |k - ⟪c, V⟫| ≤ |k| + |⟪c, V⟫| := abs_sub _ _
      _ < cq C V + ‖c‖ * ‖V‖ := by linarith
  have h2 : (k - ⟪c, V⟫) ^ 2 < (cq C V + ‖c‖ * ‖V‖) ^ 2 := by
    rw [← sq_abs]
    exact pow_lt_pow_left₀ h1 (abs_nonneg _) (by norm_num)
  have hqC : cq C V ^ 2 * C ^ 2 = C ^ 2 - ‖V‖ ^ 2 := by rw [hq2]; field_simp
  have h3 : C ^ 2 * ((cq C V + ‖c‖ * ‖V‖) ^ 2 - C ^ 2 * ‖c‖ ^ 2 - 1) =
      -(‖V‖ - cq C V * ‖c‖ * C ^ 2) ^ 2 := by
    linear_combination (1 + ‖c‖ ^ 2 * C ^ 2) * hqC
  have h4 : (cq C V + ‖c‖ * ‖V‖) ^ 2 - C ^ 2 * ‖c‖ ^ 2 - 1 ≤ 0 := by
    by_contra hpos
    push_neg at hpos
    have := mul_pos hC2 hpos
    nlinarith [sq_nonneg (‖V‖ - cq C V * ‖c‖ * C ^ 2)]
  linarith

/-- **C3-X (f), the sharp form.** For `−2 ≤ δ < 0`, at every nonzero velocity below `C`, the clock
of C3-X breaks the per-store invariant whatever its derivative. -/
theorem c3x_f_sharp {C : ℝ} (hC : 0 < C) {δ : ℝ} (h1 : -2 ≤ δ) (h2 : δ < 0) {X : F}
    (hX : ‖X‖ < C) (hX0 : X ≠ 0) (c : F) :
    (kx C δ X - ⟪c, X⟫) ^ 2 - C ^ 2 * ‖c‖ ^ 2 ≠ 1 := by
  have hq0 := cq_pos hC hX
  have hq1 := cq_lt_one hC hX0
  have hm1 : 1 + δ * (1 - cq C X) < 1 := by
    have : δ * (1 - cq C X) < 0 := mul_neg_of_neg_of_pos h2 (by linarith)
    linarith
  have hm2 : -1 < 1 + δ * (1 - cq C X) := by nlinarith
  have hk : |kx C δ X| < cq C X := by
    unfold kx
    rw [abs_mul, abs_of_pos hq0]
    have : |1 + δ * (1 - cq C X)| < 1 := abs_lt.2 ⟨hm2, hm1⟩
    nlinarith [abs_nonneg (1 + δ * (1 - cq C X))]
  exact (abs_slow_store_off_invariant hC hX (kx C δ X) c hk).ne

/-- **C3-X (f) as the fix prints it** (`−1 ≤ δᵢ`, `δᵢ < 0`): an instance of `c3x_f_sharp`. -/
theorem c3x_f {ι : Type*} (δ : ι → ℝ) {C : ℝ} (hC : 0 < C) :
    ∀ i, -1 ≤ δ i → δ i < 0 → ∀ X : F, ‖X‖ < C → X ≠ 0 → ∀ c : F,
      (kx C (δ i) X - ⟪c, X⟫) ^ 2 - C ^ 2 * ‖c‖ ^ 2 ≠ 1 :=
  fun i h1 h2 X hX hX0 c => c3x_f_sharp hC (by linarith) h2 hX hX0 c

/-- **C3-X (f) needs a lower bound on `δ`.** With `δ = −5`, the velocity `X = (4C/5) u` and
`c = (4/(3C)) u` keep the invariant, while the clock is off the centre's (`k = −3/5`, `q = 3/5`). -/
theorem f_needs_lower_bound {C : ℝ} (hC : 0 < C) {u : F} (hu : ‖u‖ = 1) :
    ‖((4 * C / 5) • u : F)‖ < C ∧ ((4 * C / 5) • u : F) ≠ 0 ∧
      cq C ((4 * C / 5) • u : F) = 3 / 5 ∧ kx C (-5) ((4 * C / 5) • u : F) = -3 / 5 ∧
      (kx C (-5) ((4 * C / 5) • u : F) - ⟪(4 / (3 * C)) • u, (4 * C / 5) • u⟫) ^ 2 -
        C ^ 2 * ‖((4 / (3 * C)) • u : F)‖ ^ 2 = 1 := by
  have hn : ‖((4 * C / 5) • u : F)‖ = 4 * C / 5 := by
    rw [norm_smul, hu, mul_one, Real.norm_of_nonneg (by positivity)]
  have hq : cq C ((4 * C / 5) • u : F) = 3 / 5 := by
    unfold cq
    rw [hn]
    have : 1 - (4 * C / 5) ^ 2 / C ^ 2 = (3 / 5) ^ 2 := by field_simp; ring
    rw [this, Real.sqrt_sq (by norm_num)]
  have hk : kx C (-5) ((4 * C / 5) • u : F) = -3 / 5 := by
    unfold kx; rw [hq]; norm_num
  refine ⟨?_, ?_, hq, hk, ?_⟩
  · rw [hn]; linarith
  · intro h
    have : ‖((4 * C / 5) • u : F)‖ = 0 := by rw [h, norm_zero]
    rw [hn] at this; linarith
  · rw [hk, real_inner_smul_left, real_inner_smul_right, real_inner_self_eq_norm_sq, hu, norm_smul,
      hu, Real.norm_of_nonneg (by positivity)]
    field_simp
    ring

/-- **The exact scope of the rule-8 sentence.** Entries of any sign; every entry of nonzero energy
runs forward and keeps its own invariant at `V`; the value half of SA-5 for the whole. Then EITHER
every entry of nonzero energy rides the centre's clock at `V`, its derivative included, OR a positive
entry and a negative entry both run off it, each faster than the centre's clock. -/
theorem invariant_signed_dichotomy {ι : Type*} [Fintype ι] {C : ℝ} (hC : 0 < C) {V : F}
    (hV : ‖V‖ < C) (e k : ι → ℝ) (c : ι → F) (hk : ∀ i, e i ≠ 0 → 0 < k i)
    (hinv : ∀ i, e i ≠ 0 → (k i - ⟪c i, V⟫) ^ 2 - C ^ 2 * ‖c i‖ ^ 2 = 1)
    (hval : ∑ i, e i * k i = (∑ i, e i) * cq C V) :
    (∀ i, e i ≠ 0 → k i = cq C V ∧ c i = -(1 / (C ^ 2 * cq C V)) • V) ∨
      ((∃ i, 0 < e i ∧ cq C V < k i) ∧ (∃ j, e j < 0 ∧ cq C V < k j)) := by
  set q := cq C V with hqdef
  have hq := cq_pos hC hV
  have hq2 := cq_sq hC hV
  have hC2 : 0 < C ^ 2 := by positivity
  -- the side and the equality case, from `invariant_one_side` of the check (re-proved inline)
  have hside : ∀ i, e i ≠ 0 → q ≤ k i := by
    intro i hi
    by_contra hlt
    push_neg at hlt
    have hk' : |k i| < q := by rw [abs_of_pos (hk i hi)]; exact hlt
    have := abs_slow_store_off_invariant hC hV (k i) (c i) hk'
    linarith [hinv i hi]
  have hsum : ∑ i, e i * (k i - q) = 0 := by
    rw [show ∑ i, e i * (k i - q) = ∑ i, e i * k i - (∑ i, e i) * q by
      rw [Finset.sum_mul, ← Finset.sum_sub_distrib]; exact Finset.sum_congr rfl fun i _ => by ring,
      hval, sub_self]
  -- the value: every entry of nonzero energy on the centre's clock, unless both signs are off
  have hval_on : (¬ ((∃ i, 0 < e i ∧ q < k i) ∧ (∃ j, e j < 0 ∧ q < k j))) →
      ∀ i, e i ≠ 0 → k i = q := by
    intro hnot
    by_cases hP : ∃ i, 0 < e i ∧ q < k i
    · have hN : ∀ j, e j < 0 → k j = q := by
        intro j hj
        by_contra hne
        exact hnot ⟨hP, ⟨j, hj, lt_of_le_of_ne (hside j hj.ne) (Ne.symm hne)⟩⟩
      have hnn : ∀ i ∈ (univ : Finset ι), 0 ≤ e i * (k i - q) := by
        intro i _
        rcases lt_trichotomy (e i) 0 with h | h | h
        · rw [hN i h, sub_self, mul_zero]
        · rw [h, zero_mul]
        · exact mul_nonneg h.le (sub_nonneg.2 (hside i h.ne'))
      have hz := (Finset.sum_eq_zero_iff_of_nonneg hnn).1 hsum
      intro i hi
      rcases mul_eq_zero.1 (hz i (mem_univ i)) with h | h
      · exact absurd h hi
      · linarith
    · push_neg at hP
      have hnp : ∀ i ∈ (univ : Finset ι), e i * (k i - q) ≤ 0 := by
        intro i _
        rcases lt_trichotomy (e i) 0 with h | h | h
        · exact mul_nonpos_of_nonpos_of_nonneg h.le (sub_nonneg.2 (hside i h.ne))
        · rw [h, zero_mul]
        · have : k i = q := le_antisymm (hP i h) (hside i h.ne')
          rw [this, sub_self, mul_zero]
      have hz := (Finset.sum_eq_zero_iff_of_nonpos hnp).1 hsum
      intro i hi
      rcases mul_eq_zero.1 (hz i (mem_univ i)) with h | h
      · exact absurd h hi
      · linarith
  by_cases hboth : (∃ i, 0 < e i ∧ q < k i) ∧ (∃ j, e j < 0 ∧ q < k j)
  · exact Or.inr hboth
  · left
    intro i hi
    have hki : k i = q := hval_on hboth i hi
    refine ⟨hki, ?_⟩
    -- the derivative: equality in the per-store invariant forces `c = −(1/(C² q)) V`
    have hinvi := hinv i hi
    rw [hki] at hinvi
    -- (q − t)² − C² s² = 1 with |t| ≤ s n: the square identity of the check's `alg_one_side`
    set t := ⟪c i, V⟫
    set s := ‖c i‖
    set n := ‖V‖
    have hCS : |t| ≤ s * n := abs_real_inner_le_norm (c i) V
    have hqC : q ^ 2 * C ^ 2 = C ^ 2 - n ^ 2 := by rw [hq2]; field_simp
    have hkey : 0 = (n - q * C ^ 2 * s) ^ 2 + 2 * C ^ 2 * q * (s * n + t) +
        C ^ 2 * ((s * n - t) * (s * n + t)) := by
      linear_combination C ^ 2 * hinvi - (1 + C ^ 2 * s ^ 2) * hqC
    have hsn : 0 ≤ s * n + t := by linarith [neg_abs_le t]
    have hsn' : 0 ≤ s * n - t := by linarith [le_abs_self t]
    have hT1 : 0 ≤ (n - q * C ^ 2 * s) ^ 2 := sq_nonneg _
    have hT2 : 0 ≤ 2 * C ^ 2 * q * (s * n + t) := by positivity
    have hT3 : 0 ≤ C ^ 2 * ((s * n - t) * (s * n + t)) := by positivity
    have e1 : (n - q * C ^ 2 * s) ^ 2 = 0 := by linarith
    have e2 : 2 * C ^ 2 * q * (s * n + t) = 0 := by linarith
    have hn : n = q * C ^ 2 * s := by
      have := pow_eq_zero_iff (n := 2) (by norm_num) |>.1 e1
      linarith
    have ht : t = -(s * n) := by
      rcases mul_eq_zero.1 e2 with h | h
      · exfalso
        have : 0 < 2 * C ^ 2 * q := by positivity
        linarith
      · linarith
    have hqpos : 0 < q := hq
    have hq0 : q ≠ 0 := hqpos.ne'
    have hβ : 0 < 1 / (C ^ 2 * q) := by positivity
    have hs : s = 1 / (C ^ 2 * q) * n := by rw [hn]; field_simp
    have hnorm : ‖c i + (1 / (C ^ 2 * q)) • V‖ ^ 2 = 0 := by
      rw [norm_add_sq_real, real_inner_smul_right, norm_smul, Real.norm_of_nonneg hβ.le]
      change s ^ 2 + 2 * (1 / (C ^ 2 * q) * t) + (1 / (C ^ 2 * q) * n) ^ 2 = 0
      rw [ht, hs]
      ring
    have h0 : c i + (1 / (C ^ 2 * q)) • V = 0 := by
      have := pow_eq_zero_iff (n := 2) (by norm_num) |>.1 hnorm
      exact norm_eq_zero.1 this
    rw [neg_smul]
    exact eq_neg_of_add_eq_zero_left h0

/-- **The edge (7c), the second branch with the full SA-5 pair at every velocity.** A positive
store `a` and a binding `−a` on the laboratory's clock (`k = 1`, `dk = 0`), the rest `E` on the
centre's clock: each keeps its own invariant, the whole's `K = E q` at every velocity (so its pair is
SA-5's with `E₀ = E`), and both are off the centre's clock at every nonzero velocity. -/
theorem edge_7c {C : ℝ} (hC : 0 < C) (E a : ℝ) :
    (∀ V : F, ((1 : ℝ) - ⟪(0 : F), V⟫) ^ 2 - C ^ 2 * ‖(0 : F)‖ ^ 2 = 1) ∧
    (∀ X : F, E * cq C X + a * 1 + (-a) * 1 = (E + a + -a) * cq C X) ∧
    (∀ V : F, ‖V‖ < C → V ≠ 0 → cq C V < 1) := by
  refine ⟨fun V => by simp, fun X => by ring, fun V hV hV0 => cq_lt_one hC hV0⟩

end CheckC38f

#print axioms CheckC38f.kx_hasFDerivAt
#print axioms CheckC38f.identity_8f
#print axioms CheckC38f.bracket_pos
#print axioms CheckC38f.c3x_g_sharp
#print axioms CheckC38f.c3x_g_sign
#print axioms CheckC38f.c3x_g
#print axioms CheckC38f.store_8f
#print axioms CheckC38f.zero_store_keeps
#print axioms CheckC38f.bound_needed
#print axioms CheckC38f.abs_slow_store_off_invariant
#print axioms CheckC38f.c3x_f_sharp
#print axioms CheckC38f.c3x_f
#print axioms CheckC38f.f_needs_lower_bound
#print axioms CheckC38f.invariant_signed_dichotomy
#print axioms CheckC38f.edge_7c
