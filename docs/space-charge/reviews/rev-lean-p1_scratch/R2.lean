import Mathlib

-- REV-LEAN-P1 scratch (assembled by assemble.py; not a file of the root).
-- The root's lakefile options that bear on elaboration:
set_option relaxedAutoImplicit false
set_option maxSynthPendingDepth 3

section
-- BEGIN C:/physics/user/lean/patterns/Patterns/Analysis/Electric.lean

/-!
# Patterns.Analysis.Electric (agent B, LEAN-2B)

Modal results for the fixed-end electric interval (Q).

Contract claims (LEAN-1, B5): `Q.SPECT` oscillator invariance and modal bound (Q262-273),
`Q.SPECT` equality case at nonzero total (Q308), `Q.TURN` simultaneous-rotation integral and
signed return (Q284-296), D2 signatures `electric_energy_bound`, `electric_equality_case`,
`signed_turn_integral`, `signed_return_iff`.

Carrier.  Modal data at one internal-clock reading: for each mode number `n ≥ 1` a displacement
`X n` and a velocity `V n` in the oriented value plane `ℝ × ℝ`, with summable modal energy
`E_n = (μ/2)(|V_n|² + ω_n²|X_n|²)`, `ω_n = nπv/L`, `μ = αL/2`.  The circulation of mode `n` is
`J_n = ε(X_n, P_n)` with `P_n = μ V_n` and `ε(x, y) = x₁y₂ − x₂y₁` (Q262-265).  That these modal
sums equal the function-space integrals of Q243-249 is the readiness-C bridge `W.TRACE.QCFIGE`;
here the statements are made, and proved, on the modal data.

Physical premises: `Q0` (the electric Form, L2 UNTRACED) selects the carrier; `Qturn` (CU-P11,
L2 UNTRACED) is the application of the whole-turn comparison to a complete wave; electric P5
(`q = κ J_Q`, L2 UNTRACED) identifies the charge.  `Qturn` and P5 appear only as the named
hypotheses of `whole_turn_charge`; every other theorem is mathematics on the carrier.
-/

namespace Patterns.Analysis.Electric

open Real Set Filter Topology

/-! ## The value plane -/

/-- `ε(x, y) = x₁y₂ − x₂y₁`. -/
def eps (x y : ℝ × ℝ) : ℝ := x.1 * y.2 - x.2 * y.1

/-- `|x|²`. -/
def nsq (x : ℝ × ℝ) : ℝ := x.1 ^ 2 + x.2 ^ 2

/-- `D x = (−x₂, x₁)`, so that `(D x)·y = ε(x, y)` (Q239). -/
def D (x : ℝ × ℝ) : ℝ × ℝ := (-x.2, x.1)

/-- The rotation `R_ψ = exp(ψ D)` of the value plane. -/
noncomputable def R (ψ : ℝ) (x : ℝ × ℝ) : ℝ × ℝ :=
  (cos ψ * x.1 - sin ψ * x.2, sin ψ * x.1 + cos ψ * x.2)

/-- The Euclidean dot product. -/
def dot (x y : ℝ × ℝ) : ℝ := x.1 * y.1 + x.2 * y.2

lemma dot_D (x y : ℝ × ℝ) : dot (D x) y = eps x y := by
  simp only [dot, D, eps]; ring

/-- `ε` is invariant under a simultaneous rotation of both arguments. -/
lemma eps_R (ψ : ℝ) (x y : ℝ × ℝ) : eps (R ψ x) (R ψ y) = eps x y := by
  simp only [eps, R]
  have := sin_sq_add_cos_sq ψ
  linear_combination (x.1 * y.2 - x.2 * y.1) * this

/-! ## One mode: oscillator invariants and the modal bound (Q262-271) -/

/-- `E = (μ/2)(|V|² + ω²|X|²)`. -/
noncomputable def modeEnergy (μ ω : ℝ) (X V : ℝ × ℝ) : ℝ := μ / 2 * (nsq V + ω ^ 2 * nsq X)

/-- `J = ε(X, μV)`. -/
noncomputable def modeJ (μ : ℝ) (X V : ℝ × ℝ) : ℝ := μ * eps X V

/-- Q267: "The oscillator equation `Ẍ_n = −ω_n² X_n` gives `J̇_n = Ė_n = 0`." -/
theorem oscillator_invariants (μ ω : ℝ) {X₁ X₂ V₁ V₂ : ℝ → ℝ}
    (h1 : ∀ t, HasDerivAt X₁ (V₁ t) t) (h2 : ∀ t, HasDerivAt X₂ (V₂ t) t)
    (h3 : ∀ t, HasDerivAt V₁ (-ω ^ 2 * X₁ t) t) (h4 : ∀ t, HasDerivAt V₂ (-ω ^ 2 * X₂ t) t)
    (t : ℝ) :
    HasDerivAt (fun t => modeJ μ (X₁ t, X₂ t) (V₁ t, V₂ t)) 0 t ∧
      HasDerivAt (fun t => modeEnergy μ ω (X₁ t, X₂ t) (V₁ t, V₂ t)) 0 t := by
  constructor
  · have := (((h1 t).mul (h4 t)).sub ((h2 t).mul (h3 t))).const_mul μ
    simp only [modeJ, eps]
    convert this using 1; ring
  · have := (((((h3 t).pow 2).add ((h4 t).pow 2))).add
      ((((h1 t).pow 2).add ((h2 t).pow 2)).const_mul (ω ^ 2))).const_mul (μ / 2)
    simp only [modeEnergy, nsq]
    convert this using 1
    push_cast; ring

/-- `a² + b² + w (c² + d²) = 0` with `w > 0` forces `a = b = c = d = 0`. -/
lemma four_sq_zero {a b c d w : ℝ} (hw : 0 < w) (h : a ^ 2 + b ^ 2 + w * (c ^ 2 + d ^ 2) = 0) :
    a = 0 ∧ b = 0 ∧ c = 0 ∧ d = 0 := by
  have hc : 0 ≤ w * (c ^ 2 + d ^ 2) := by positivity
  have ha : a ^ 2 = 0 := by nlinarith [sq_nonneg a, sq_nonneg b]
  have hb : b ^ 2 = 0 := by nlinarith [sq_nonneg a, sq_nonneg b]
  have hcd : c ^ 2 + d ^ 2 = 0 := by
    have : w * (c ^ 2 + d ^ 2) = 0 := by nlinarith [sq_nonneg a, sq_nonneg b]
    rcases mul_eq_zero.1 this with h' | h'
    · linarith
    · exact h'
  have hc2 : c ^ 2 = 0 := by nlinarith [sq_nonneg c, sq_nonneg d]
  have hd2 : d ^ 2 = 0 := by nlinarith [sq_nonneg c, sq_nonneg d]
  exact ⟨pow_eq_zero_iff two_ne_zero |>.1 ha, pow_eq_zero_iff two_ne_zero |>.1 hb,
    pow_eq_zero_iff two_ne_zero |>.1 hc2, pow_eq_zero_iff two_ne_zero |>.1 hd2⟩

/-- Q268-270: `ω |J| ≤ E` on one mode, from `|ε(X, Ẋ)| ≤ |X||Ẋ|` and `2ab ≤ a² + b²`. -/
theorem mode_bound {μ : ℝ} (hμ : 0 ≤ μ) (ω : ℝ) (X V : ℝ × ℝ) :
    ω * |modeJ μ X V| ≤ modeEnergy μ ω X V := by
  simp only [modeJ, modeEnergy, nsq, eps]
  rw [abs_mul, abs_of_nonneg hμ]
  rcases le_total 0 (X.1 * V.2 - X.2 * V.1) with h | h
  · rw [abs_of_nonneg h]
    nlinarith [mul_nonneg hμ (add_nonneg (sq_nonneg (V.1 + ω * X.2)) (sq_nonneg (V.2 - ω * X.1)))]
  · rw [abs_of_nonpos h]
    nlinarith [mul_nonneg hμ (add_nonneg (sq_nonneg (V.1 - ω * X.2)) (sq_nonneg (V.2 + ω * X.1)))]

/-- Equality in the one-mode bound at nonzero circulation is circular polarisation of the sense of
`J`: `V = s ω D X` with `s = ±1`. -/
theorem mode_bound_eq_iff {μ ω : ℝ} (hμ : 0 < μ) (hω : 0 < ω) (X V : ℝ × ℝ) :
    modeEnergy μ ω X V = ω * |modeJ μ X V| ↔
      ∃ s : ℝ, (s = 1 ∨ s = -1) ∧ V = (s * ω * (D X).1, s * ω * (D X).2) := by
  simp only [modeJ, modeEnergy, nsq, eps, D]
  constructor
  · intro h
    rw [abs_mul, abs_of_pos hμ] at h
    rcases le_total 0 (X.1 * V.2 - X.2 * V.1) with hs | hs
    · rw [abs_of_nonneg hs] at h
      refine ⟨1, Or.inl rfl, ?_⟩
      have hsq : (V.1 + ω * X.2) ^ 2 + (V.2 - ω * X.1) ^ 2 = 0 := by
        have : μ / 2 * ((V.1 + ω * X.2) ^ 2 + (V.2 - ω * X.1) ^ 2) = 0 := by nlinarith
        rcases mul_eq_zero.1 this with h' | h'
        · linarith
        · exact h'
      have e1 : V.1 + ω * X.2 = 0 := by nlinarith [sq_nonneg (V.1 + ω * X.2), sq_nonneg (V.2 - ω * X.1)]
      have e2 : V.2 - ω * X.1 = 0 := by nlinarith [sq_nonneg (V.1 + ω * X.2), sq_nonneg (V.2 - ω * X.1)]
      ext <;> simp <;> linarith
    · rw [abs_of_nonpos hs] at h
      refine ⟨-1, Or.inr rfl, ?_⟩
      have hsq : (V.1 - ω * X.2) ^ 2 + (V.2 + ω * X.1) ^ 2 = 0 := by
        have : μ / 2 * ((V.1 - ω * X.2) ^ 2 + (V.2 + ω * X.1) ^ 2) = 0 := by nlinarith
        rcases mul_eq_zero.1 this with h' | h'
        · linarith
        · exact h'
      have e1 : V.1 - ω * X.2 = 0 := by nlinarith [sq_nonneg (V.1 - ω * X.2), sq_nonneg (V.2 + ω * X.1)]
      have e2 : V.2 + ω * X.1 = 0 := by nlinarith [sq_nonneg (V.1 - ω * X.2), sq_nonneg (V.2 + ω * X.1)]
      ext <;> simp <;> linarith
  · rintro ⟨s, hs, hV⟩
    have hV1 : V.1 = s * ω * (-X.2) := by rw [hV]
    have hV2 : V.2 = s * ω * X.1 := by rw [hV]
    have hs2 : s ^ 2 = 1 := by rcases hs with h | h <;> rw [h] <;> norm_num
    rw [hV1, hV2]
    have hJ' : μ * (X.1 * (s * ω * X.1) - X.2 * (s * ω * -X.2)) =
        s * (μ * ω * (X.1 ^ 2 + X.2 ^ 2)) := by ring
    rw [hJ', abs_mul]
    have habs : |s| = 1 := by rcases hs with h | h <;> rw [h] <;> norm_num
    rw [habs, abs_of_nonneg (by positivity)]
    have e : (s * ω * -X.2) ^ 2 + (s * ω * X.1) ^ 2 = s ^ 2 * (ω ^ 2 * (X.1 ^ 2 + X.2 ^ 2)) := by
      ring
    rw [e, hs2]
    ring

/-! ## Summable modal data (Q262-273) -/

/-- `ω_n = nπv/L`. -/
noncomputable def om (v L : ℝ) (n : ℕ+) : ℝ := (n:ℝ) * π * v / L

/-- Modal Cauchy data of the electric wave at one clock reading, with summable modal energy. -/
structure ModalState (μ v L : ℝ) where
  X : ℕ+ → ℝ × ℝ
  V : ℕ+ → ℝ × ℝ
  summable : Summable fun n => modeEnergy μ (om v L n) (X n) (V n)

variable {μ v L : ℝ}

/-- `E_Q = Σ_n E_n`. -/
noncomputable def electricEnergy (x : ModalState μ v L) : ℝ :=
  ∑' n, modeEnergy μ (om v L n) (x.X n) (x.V n)

/-- `J_Q = Σ_n J_n` (absolutely convergent by `electric_energy_bound`). -/
noncomputable def electricJ (x : ModalState μ v L) : ℝ := ∑' n, modeJ μ (x.X n) (x.V n)

lemma om_pos (hv : 0 < v) (hL : 0 < L) (n : ℕ+) : 0 < om v L n := by
  unfold om; have : (0:ℝ) < n := by exact_mod_cast n.pos
  positivity

lemma om_ge (hv : 0 < v) (hL : 0 < L) (n : ℕ+) : om v L 1 ≤ om v L n := by
  unfold om
  have h1 : (1:ℕ) ≤ (n:ℕ) := n.pos
  have : (1:ℝ) ≤ n := by exact_mod_cast h1
  have h : 0 ≤ π * v / L := by positivity
  rw [show (n:ℝ) * π * v / L = n * (π * v / L) by ring, show ((1:ℕ+):ℝ) * π * v / L =
    1 * (π * v / L) by push_cast; ring]
  exact mul_le_mul_of_nonneg_right this h

lemma energy_nonneg (hμ : 0 ≤ μ) (ω : ℝ) (X V : ℝ × ℝ) : 0 ≤ modeEnergy μ ω X V := by
  unfold modeEnergy nsq; positivity

/-- `Q.SPECT`, Q270-273; D2 `electric_energy_bound`: on summable modal data the circulation sum
converges absolutely, `Σ|J_n| ≤ E_Q/ω₁`, and `E_Q ≥ ω₁|J_Q|`. -/
theorem electric_energy_bound (hμ : 0 < μ) (hv : 0 < v) (hL : 0 < L) (x : ModalState μ v L) :
    Summable (fun n => |modeJ μ (x.X n) (x.V n)|) ∧
      (∑' n, |modeJ μ (x.X n) (x.V n)|) ≤ electricEnergy x / om v L 1 ∧
      om v L 1 * |electricJ x| ≤ electricEnergy x := by
  have hω1 := om_pos hv hL 1
  have hle : ∀ n, |modeJ μ (x.X n) (x.V n)| ≤ modeEnergy μ (om v L n) (x.X n) (x.V n) / om v L 1 := by
    intro n
    rw [le_div_iff₀ hω1]
    calc |modeJ μ (x.X n) (x.V n)| * om v L 1 ≤ om v L n * |modeJ μ (x.X n) (x.V n)| := by
          rw [mul_comm]; exact mul_le_mul_of_nonneg_right (om_ge hv hL n) (abs_nonneg _)
      _ ≤ _ := mode_bound hμ.le (om v L n) _ _
  have hsum : Summable (fun n => |modeJ μ (x.X n) (x.V n)|) :=
    Summable.of_nonneg_of_le (fun n => abs_nonneg _) hle (x.summable.div_const _)
  refine ⟨hsum, ?_, ?_⟩
  · calc (∑' n, |modeJ μ (x.X n) (x.V n)|) ≤ ∑' n, modeEnergy μ (om v L n) (x.X n) (x.V n) / om v L 1 :=
          Summable.tsum_le_tsum hle hsum (x.summable.div_const _)
      _ = electricEnergy x / om v L 1 := by rw [tsum_div_const]; rfl
  · have h1 : |electricJ x| ≤ ∑' n, |modeJ μ (x.X n) (x.V n)| := by
      unfold electricJ
      have := norm_tsum_le_tsum_norm (f := fun n => modeJ μ (x.X n) (x.V n)) (by simpa using hsum)
      simpa using this
    have h2 : (∑' n, |modeJ μ (x.X n) (x.V n)|) ≤ electricEnergy x / om v L 1 :=
      calc (∑' n, |modeJ μ (x.X n) (x.V n)|) ≤ ∑' n, modeEnergy μ (om v L n) (x.X n) (x.V n) / om v L 1 :=
            Summable.tsum_le_tsum hle hsum (x.summable.div_const _)
        _ = electricEnergy x / om v L 1 := by rw [tsum_div_const]; rfl
    rw [← le_div_iff₀' hω1]
    exact h1.trans h2

/-- "First mode, circular polarisation of the sense of `J`": every mode `n ≠ 1` is empty and
`V₁ = s ω₁ D X₁` with `s = ±1`. -/
def FirstCircular (x : ModalState μ v L) : Prop :=
  (∀ n : ℕ+, n ≠ 1 → x.X n = 0 ∧ x.V n = 0) ∧
    ∃ s : ℝ, (s = 1 ∨ s = -1) ∧
      x.V 1 = (s * om v L 1 * (D (x.X 1)).1, s * om v L 1 * (D (x.X 1)).2)

/-- `Q.SPECT`, Q308; D2 `electric_equality_case`: at nonzero total circulation,
`E_Q = ω₁|J_Q|` exactly when the wave is the first mode, circularly polarised in the sense of
`J_Q`. -/
theorem electric_equality_case (hμ : 0 < μ) (hv : 0 < v) (hL : 0 < L) (x : ModalState μ v L)
    (hj : electricJ x ≠ 0) :
    electricEnergy x = om v L 1 * |electricJ x| ↔ FirstCircular x := by
  have hω1 := om_pos hv hL 1
  obtain ⟨hsum, -, hbound⟩ := electric_energy_bound hμ hv hL x
  -- pointwise `ω₁|J_n| ≤ E_n`
  have hpt : ∀ n, om v L 1 * |modeJ μ (x.X n) (x.V n)| ≤ modeEnergy μ (om v L n) (x.X n) (x.V n) :=
    fun n => (mul_le_mul_of_nonneg_right (om_ge hv hL n) (abs_nonneg _)).trans
      (mode_bound hμ.le (om v L n) _ _)
  have hJsum : HasSum (fun n => modeJ μ (x.X n) (x.V n)) (electricJ x) :=
    (hsum.of_abs).hasSum
  constructor
  · intro heq
    -- equality throughout forces `ω₁|J_n| = E_n` for every `n`
    have hall : ∀ n, om v L 1 * |modeJ μ (x.X n) (x.V n)| = modeEnergy μ (om v L n) (x.X n) (x.V n) := by
      by_contra hne
      push Not at hne
      obtain ⟨i, hi⟩ := hne
      have hlt : om v L 1 * |modeJ μ (x.X i) (x.V i)| < modeEnergy μ (om v L i) (x.X i) (x.V i) :=
        lt_of_le_of_ne (hpt i) hi
      have h1 : (∑' n, om v L 1 * |modeJ μ (x.X n) (x.V n)|) <
          ∑' n, modeEnergy μ (om v L n) (x.X n) (x.V n) :=
        Summable.tsum_lt_tsum (fun n => hpt n) hlt (hsum.mul_left _) x.summable
      have h2 : om v L 1 * |electricJ x| ≤ ∑' n, om v L 1 * |modeJ μ (x.X n) (x.V n)| := by
        rw [tsum_mul_left]
        apply mul_le_mul_of_nonneg_left _ hω1.le
        have := norm_tsum_le_tsum_norm (f := fun n => modeJ μ (x.X n) (x.V n)) (by simpa using hsum)
        simpa [electricJ] using this
      unfold electricEnergy at heq
      linarith
    -- modes above the first are empty
    have hhigh : ∀ n : ℕ+, n ≠ 1 → x.X n = 0 ∧ x.V n = 0 := by
      intro n hn
      have hgt : om v L 1 < om v L n := by
        unfold om
        have : (1:ℝ) < n := by
          have : 1 < (n:ℕ) := by
            rcases Nat.lt_or_ge 1 n with h | h
            · exact h
            · exfalso; apply hn; exact PNat.coe_eq_one_iff.1 (by have := n.pos; omega)
          exact_mod_cast this
        have h : 0 < π * v / L := by positivity
        rw [show (n:ℝ) * π * v / L = n * (π * v / L) by ring, show ((1:ℕ+):ℝ) * π * v / L =
          1 * (π * v / L) by push_cast; ring]
        exact mul_lt_mul_of_pos_right this h
      have hJn : modeJ μ (x.X n) (x.V n) = 0 := by
        have e1 := hall n
        have e2 := mode_bound hμ.le (om v L n) (x.X n) (x.V n)
        have : (om v L n - om v L 1) * |modeJ μ (x.X n) (x.V n)| ≤ 0 := by nlinarith
        have h0 : |modeJ μ (x.X n) (x.V n)| ≤ 0 := by
          by_contra hc; push Not at hc
          have := mul_pos (sub_pos.2 hgt) hc
          linarith
        exact abs_nonpos_iff.1 h0
      have hEn : modeEnergy μ (om v L n) (x.X n) (x.V n) = 0 := by rw [← hall n, hJn]; simp
      simp only [modeEnergy, nsq] at hEn
      have hωn := om_pos hv hL n
      have hs : (x.V n).1 ^ 2 + (x.V n).2 ^ 2 + om v L n ^ 2 * ((x.X n).1 ^ 2 + (x.X n).2 ^ 2) = 0 := by
        rcases mul_eq_zero.1 hEn with h | h
        · linarith
        · exact h
      have hω2 : 0 < om v L n ^ 2 := by positivity
      obtain ⟨a1, a2, a3, a4⟩ := four_sq_zero hω2 hs
      exact ⟨Prod.ext a3 a4, Prod.ext a1 a2⟩
    refine ⟨hhigh, ?_⟩
    -- the total circulation is that of the first mode
    have hJ1 : electricJ x = modeJ μ (x.X 1) (x.V 1) := by
      unfold electricJ
      rw [tsum_eq_single 1]
      intro n hn
      obtain ⟨h1, h2⟩ := hhigh n hn
      simp [modeJ, eps, h1, h2]
    have hne1 : modeJ μ (x.X 1) (x.V 1) ≠ 0 := hJ1 ▸ hj
    have he1 := hall 1
    exact (mode_bound_eq_iff hμ hω1 (x.X 1) (x.V 1)).1 he1.symm
  · rintro ⟨hhigh, s, hs, hV⟩
    have hJ1 : electricJ x = modeJ μ (x.X 1) (x.V 1) := by
      unfold electricJ
      rw [tsum_eq_single 1]
      intro n hn
      obtain ⟨h1, h2⟩ := hhigh n hn
      simp [modeJ, eps, h1, h2]
    have hE1 : electricEnergy x = modeEnergy μ (om v L 1) (x.X 1) (x.V 1) := by
      unfold electricEnergy
      rw [tsum_eq_single 1]
      intro n hn
      obtain ⟨h1, h2⟩ := hhigh n hn
      simp [modeEnergy, nsq, h1, h2]
    have hne1 : modeJ μ (x.X 1) (x.V 1) ≠ 0 := hJ1 ▸ hj
    rw [hJ1, hE1]
    exact (mode_bound_eq_iff hμ hω1 (x.X 1) (x.V 1)).2 ⟨s, hs, hV⟩

/-! ## The simultaneous rotation and the signed return (Q284-296) -/

lemma hasDerivAt_R (ψ : ℝ) (x : ℝ × ℝ) :
    HasDerivAt (fun ψ => R ψ x) (D (R ψ x)) ψ := by
  have h1 := (((hasDerivAt_cos ψ).mul_const x.1).sub ((hasDerivAt_sin ψ).mul_const x.2))
  have h2 := (((hasDerivAt_sin ψ).mul_const x.1).add ((hasDerivAt_cos ψ).mul_const x.2))
  have := h1.prodMk h2
  unfold R D
  convert this using 1
  ext <;> simp <;> ring

/-- `Q.TURN`, Q284-288: the canonical one-form `Θ = Σ_n P_n · dX_n` integrated along the
simultaneous rotation `ψ ↦ (R_ψ X_n, R_ψ P_n)`, `ψ ∈ [0, 2π]`. -/
noncomputable def canonicalTurnIntegral (x : ModalState μ v L) : ℝ :=
  ∫ ψ in (0:ℝ)..(2 * π), ∑' n, dot (R ψ (μ • x.V n)) (deriv (fun ψ => R ψ (x.X n)) ψ)

/-- `Q.TURN`, Q286-288; D2 `signed_turn_integral`: `∮Θ = 2π J_Q`. -/
theorem signed_turn_integral (x : ModalState μ v L) :
    canonicalTurnIntegral x = 2 * π * electricJ x := by
  have hpt : ∀ ψ, (∑' n, dot (R ψ (μ • x.V n)) (deriv (fun ψ => R ψ (x.X n)) ψ)) = electricJ x := by
    intro ψ
    unfold electricJ
    congr 1; funext n
    rw [(hasDerivAt_R ψ (x.X n)).deriv]
    have : dot (R ψ (μ • x.V n)) (D (R ψ (x.X n))) = eps (R ψ (x.X n)) (R ψ (μ • x.V n)) := by
      simp only [dot, D, eps]; ring
    rw [this, eps_R]
    simp only [modeJ, eps, Prod.smul_fst, Prod.smul_snd, smul_eq_mul]; ring
  unfold canonicalTurnIntegral
  simp_rw [hpt]
  rw [intervalIntegral.integral_const, smul_eq_mul]
  ring

/-- `exp(iθ) = 1 ⟺ θ ∈ 2πℤ` for real `θ`. -/
lemma exp_ofReal_mul_I_eq_one (θ : ℝ) :
    Complex.exp ((θ : ℂ) * Complex.I) = 1 ↔ ∃ m : ℤ, (m:ℝ) * (2 * π) = θ := by
  rw [Complex.exp_mul_I, ← Complex.ofReal_cos, ← Complex.ofReal_sin, Complex.ext_iff]
  simp only [Complex.add_re, Complex.ofReal_re, Complex.mul_re, Complex.I_re, Complex.ofReal_im,
    Complex.I_im, Complex.add_im, Complex.mul_im, Complex.one_re, Complex.one_im]
  simp only [mul_zero, sub_zero, mul_one, add_zero, zero_add]
  constructor
  · rintro ⟨hc, -⟩; exact (Real.cos_eq_one_iff θ).1 hc
  · rintro ⟨m, hm⟩
    subst hm
    refine ⟨Real.cos_int_mul_two_pi m, ?_⟩
    rw [show (m:ℝ) * (2 * π) = ((2 * m : ℤ) : ℝ) * π by push_cast; ring]
    exact Real.sin_int_mul_pi _

/-- `Q.TURN`, Q292; D2 `signed_return_iff`: `exp(i 2π J/s) = 1 ⟺ J/s ∈ ℤ`. -/
theorem signed_return_iff (J s : ℝ) (hs : 0 < s) :
    Complex.exp (((2 * π * J / s : ℝ) : ℂ) * Complex.I) = 1 ↔ ∃ m : ℤ, J = (m:ℝ) * s := by
  rw [exp_ofReal_mul_I_eq_one]
  have hpi : 0 < 2 * π := by positivity
  constructor
  · rintro ⟨m, hm⟩
    refine ⟨m, ?_⟩
    field_simp at hm
    linarith
  · rintro ⟨m, hm⟩
    refine ⟨m, ?_⟩
    rw [hm]; field_simp

/-- `Q.TURN`, Q292-296: with the whole-turn comparison applied to the complete wave (`Qturn`,
CU-P11, UNTRACED) the phase `exp(i∮Θ/s_*)` returns exactly at `J_Q ∈ s_*ℤ`, and with electric P5
(`q = κ J_Q`, `κ > 0`, UNTRACED) exactly at `q ∈ Δℤ`, `Δ = κ s_*`. -/
theorem whole_turn_charge (x : ModalState μ v L) (s κ q : ℝ) (hs : 0 < s) (hκ : 0 < κ)
    (P5 : q = κ * electricJ x) :
    (Complex.exp (((canonicalTurnIntegral x / s : ℝ) : ℂ) * Complex.I) = 1 ↔
      ∃ m : ℤ, electricJ x = (m:ℝ) * s) ∧
    ((∃ m : ℤ, electricJ x = (m:ℝ) * s) ↔ ∃ m : ℤ, q = (m:ℝ) * (κ * s)) := by
  refine ⟨?_, ?_⟩
  · rw [signed_turn_integral, show 2 * π * electricJ x / s = 2 * π * electricJ x / s from rfl]
    exact signed_return_iff _ s hs
  · constructor
    · rintro ⟨m, hm⟩; exact ⟨m, by rw [P5, hm]; ring⟩
    · rintro ⟨m, hm⟩
      refine ⟨m, ?_⟩
      rw [P5] at hm
      have : κ * electricJ x = κ * ((m:ℝ) * s) := by rw [hm]; ring
      exact mul_left_cancel₀ hκ.ne' this

/-- Q333: a lone `+1/3` has phase multiplier `−1/2 + i√3/2`, a lone `+2/3` has `−1/2 − i√3/2`;
neither equals `1`. -/
theorem third_phase_multipliers :
    Complex.exp (((2 * π * (1 / 3) : ℝ) : ℂ) * Complex.I) = -1 / 2 + (√3 / 2 : ℝ) * Complex.I ∧
      Complex.exp (((2 * π * (2 / 3) : ℝ) : ℂ) * Complex.I) = -1 / 2 - (√3 / 2 : ℝ) * Complex.I ∧
      Complex.exp (((2 * π * (1 / 3) : ℝ) : ℂ) * Complex.I) ≠ 1 ∧
      Complex.exp (((2 * π * (2 / 3) : ℝ) : ℂ) * Complex.I) ≠ 1 := by
  have c1 : cos (2 * π * (1 / 3)) = -1 / 2 := by
    rw [show 2 * π * (1 / 3) = π - π / 3 by ring, Real.cos_pi_sub, Real.cos_pi_div_three]; ring
  have s1 : sin (2 * π * (1 / 3)) = √3 / 2 := by
    rw [show 2 * π * (1 / 3) = π - π / 3 by ring, Real.sin_pi_sub, Real.sin_pi_div_three]
  have c2 : cos (2 * π * (2 / 3)) = -1 / 2 := by
    rw [show 2 * π * (2 / 3) = π / 3 + π by ring, Real.cos_add_pi, Real.cos_pi_div_three]; ring
  have s2 : sin (2 * π * (2 / 3)) = -(√3 / 2) := by
    rw [show 2 * π * (2 / 3) = π / 3 + π by ring, Real.sin_add_pi, Real.sin_pi_div_three]
  have e1 : Complex.exp (((2 * π * (1 / 3) : ℝ) : ℂ) * Complex.I) =
      -1 / 2 + (√3 / 2 : ℝ) * Complex.I := by
    rw [Complex.exp_mul_I, ← Complex.ofReal_cos, ← Complex.ofReal_sin, c1, s1]; push_cast; ring
  have e2 : Complex.exp (((2 * π * (2 / 3) : ℝ) : ℂ) * Complex.I) =
      -1 / 2 - (√3 / 2 : ℝ) * Complex.I := by
    rw [Complex.exp_mul_I, ← Complex.ofReal_cos, ← Complex.ofReal_sin, c2, s2]; push_cast; ring
  refine ⟨e1, e2, ?_, ?_⟩
  · rw [e1]; intro h
    have := congrArg Complex.re h
    simp at this; norm_num at this
  · rw [e2]; intro h
    have := congrArg Complex.re h
    simp at this; norm_num at this

/-! ## Free evolution of the modal data (Q250-252, "the convergent modal argument") -/

/-- Free evolution of one mode for clock time `τ`. -/
noncomputable def evolveMode (ω τ : ℝ) (X V : ℝ × ℝ) : (ℝ × ℝ) × (ℝ × ℝ) :=
  ((cos (ω * τ) * X.1 + sin (ω * τ) / ω * V.1, cos (ω * τ) * X.2 + sin (ω * τ) / ω * V.2),
   (-(ω * sin (ω * τ)) * X.1 + cos (ω * τ) * V.1, -(ω * sin (ω * τ)) * X.2 + cos (ω * τ) * V.2))

/-- Free evolution preserves each modal energy and circulation. -/
theorem evolveMode_invariants {μ ω : ℝ} (hω : ω ≠ 0) (τ : ℝ) (X V : ℝ × ℝ) :
    modeEnergy μ ω (evolveMode ω τ X V).1 (evolveMode ω τ X V).2 = modeEnergy μ ω X V ∧
      modeJ μ (evolveMode ω τ X V).1 (evolveMode ω τ X V).2 = modeJ μ X V := by
  have hp := sin_sq_add_cos_sq (ω * τ)
  have h : ω * ω⁻¹ = 1 := mul_inv_cancel₀ hω
  constructor
  · simp only [modeEnergy, nsq, evolveMode, div_eq_mul_inv]
    linear_combination (μ / 2 * (V.1 ^ 2 + V.2 ^ 2 + ω ^ 2 * (X.1 ^ 2 + X.2 ^ 2))) * hp +
      (μ / 2 * (sin (ω * τ) ^ 2 * (V.1 ^ 2 + V.2 ^ 2) * (ω * ω⁻¹ + 1) +
        2 * ω * cos (ω * τ) * sin (ω * τ) * (X.1 * V.1 + X.2 * V.2))) * h
  · simp only [modeJ, eps, evolveMode, div_eq_mul_inv]
    linear_combination (μ * (X.1 * V.2 - X.2 * V.1)) * hp +
      (μ * sin (ω * τ) ^ 2 * (X.1 * V.2 - X.2 * V.1)) * h

/-- Q250-252: under free evolution every summable modal state stays summable, and `E_Q`, `J_Q`
are unchanged (finite-energy form of `J̇_Q = 0`). -/
theorem free_evolution_conserves (hv : 0 < v) (hL : 0 < L) (x : ModalState μ v L) (τ : ℝ) :
    ∃ y : ModalState μ v L,
      (∀ n, y.X n = (evolveMode (om v L n) τ (x.X n) (x.V n)).1 ∧
        y.V n = (evolveMode (om v L n) τ (x.X n) (x.V n)).2) ∧
      electricEnergy y = electricEnergy x ∧ electricJ y = electricJ x := by
  have hE : ∀ n, modeEnergy μ (om v L n) (evolveMode (om v L n) τ (x.X n) (x.V n)).1
      (evolveMode (om v L n) τ (x.X n) (x.V n)).2 = modeEnergy μ (om v L n) (x.X n) (x.V n) :=
    fun n => (evolveMode_invariants (om_pos hv hL n).ne' τ _ _).1
  have hJ : ∀ n, modeJ μ (evolveMode (om v L n) τ (x.X n) (x.V n)).1
      (evolveMode (om v L n) τ (x.X n) (x.V n)).2 = modeJ μ (x.X n) (x.V n) :=
    fun n => (evolveMode_invariants (om_pos hv hL n).ne' τ _ _).2
  refine ⟨⟨fun n => (evolveMode (om v L n) τ (x.X n) (x.V n)).1,
    fun n => (evolveMode (om v L n) τ (x.X n) (x.V n)).2, ?_⟩, fun n => ⟨rfl, rfl⟩, ?_, ?_⟩
  · simp_rw [hE]; exact x.summable
  · unfold electricEnergy; simp_rw [hE]
  · unfold electricJ; simp_rw [hJ]

end Patterns.Analysis.Electric

/-! ## Axiom audit -/

#print axioms Patterns.Analysis.Electric.eps_R
#print axioms Patterns.Analysis.Electric.oscillator_invariants
#print axioms Patterns.Analysis.Electric.mode_bound
#print axioms Patterns.Analysis.Electric.mode_bound_eq_iff
#print axioms Patterns.Analysis.Electric.electric_energy_bound
#print axioms Patterns.Analysis.Electric.electric_equality_case
#print axioms Patterns.Analysis.Electric.signed_turn_integral
#print axioms Patterns.Analysis.Electric.signed_return_iff
#print axioms Patterns.Analysis.Electric.whole_turn_charge
#print axioms Patterns.Analysis.Electric.third_phase_multipliers
#print axioms Patterns.Analysis.Electric.evolveMode_invariants
#print axioms Patterns.Analysis.Electric.free_evolution_conserves
-- END C:/physics/user/lean/patterns/Patterns/Analysis/Electric.lean
end

section
-- BEGIN C:/physics/user/lean/patterns/Patterns/Analysis/Spectra.lean

/-!
# Patterns.Analysis.Spectra (agent B, LEAN-2B)

Spectra of the spatial operators of the interval and loop spaces, and the mode integrals that the
source documents use.

Contract claims (LEAN-1, B5): `Q.SPECT` (Q254-260), `F.WAVE` (F423-428), `I.WAVE` (I311-312),
`G` receiver profiles (G369), `E.VAR` profiles and overlap (E281, E316-317), `C.SPECT` (C331),
`Q.MOM` cosine moment (Q337-341), `T.CONNECT` adjacent flavour multiplication (T290-292).

These are statements of mathematics on the carriers of contract B3.  The physical premises that
select each carrier (Q0, F0, I0, G0, E0, C0; L2 UNTRACED) are not used inside the proofs: a
spectral statement holds for the carrier whatever selects it.  The eigenfunctions are taken as
twice-differentiable functions on all of `ℝ` (recorded as a difference in the report).
-/

namespace Patterns.Analysis.Spectra

open Real Set Filter Topology

/-! ## Solutions of `y'' = -k² y` -/

lemma hasDerivAt_mul_left (k x : ℝ) : HasDerivAt (fun x => k * x) k x := by
  simpa using (hasDerivAt_id x).const_mul k

/-- A twice-differentiable solution of `y'' = -k² y` with `k > 0` is
`y(0) cos kx + (y'(0)/k) sin kx`. -/
theorem harmonic_classification {y y' : ℝ → ℝ} {k : ℝ} (hk : 0 < k)
    (hy : ∀ x, HasDerivAt y (y' x) x) (hy' : ∀ x, HasDerivAt y' (-k ^ 2 * y x) x) (x : ℝ) :
    y x = y 0 * cos (k * x) + y' 0 / k * sin (k * x) := by
  have hk0 : k ≠ 0 := hk.ne'
  obtain ⟨Y, hYdef⟩ : ∃ Y : ℝ → ℝ, Y = fun x => y 0 * cos (k * x) + y' 0 / k * sin (k * x) :=
    ⟨_, rfl⟩
  obtain ⟨Y', hY'def⟩ : ∃ Y' : ℝ → ℝ, Y' = fun x => -(y 0 * k) * sin (k * x) + y' 0 * cos (k * x) :=
    ⟨_, rfl⟩
  have hY : ∀ x, HasDerivAt Y (Y' x) x := by
    intro x
    have h1 := ((hasDerivAt_mul_left k x).cos).const_mul (y 0)
    have h2 := ((hasDerivAt_mul_left k x).sin).const_mul (y' 0 / k)
    rw [hYdef, hY'def]
    convert h1.add h2 using 1
    field_simp
  have hY' : ∀ x, HasDerivAt Y' (-k ^ 2 * Y x) x := by
    intro x
    have h1 := ((hasDerivAt_mul_left k x).sin).const_mul (-(y 0 * k))
    have h2 := ((hasDerivAt_mul_left k x).cos).const_mul (y' 0)
    rw [hYdef, hY'def]
    convert h1.add h2 using 1
    field_simp
    ring
  obtain ⟨E, hE⟩ : ∃ E : ℝ → ℝ, E = fun x => (y' x - Y' x) ^ 2 + k ^ 2 * (y x - Y x) ^ 2 :=
    ⟨_, rfl⟩
  have hEd : ∀ x, HasDerivAt E 0 x := by
    intro x
    have h1 := ((hy' x).sub (hY' x)).pow 2
    have h2 := (((hy x).sub (hY x)).pow 2).const_mul (k ^ 2)
    rw [hE]
    convert h1.add h2 using 1
    simp only [Pi.sub_apply]; push_cast; ring
  have hE0 : E 0 = 0 := by
    rw [hE, hYdef, hY'def]; simp
  have hEx : E x = 0 := by
    have := is_const_of_deriv_eq_zero (fun x => (hEd x).differentiableAt)
      (fun x => (hEd x).deriv) x 0
    rw [this, hE0]
  rw [hE] at hEx
  have h1 : 0 ≤ (y' x - Y' x) ^ 2 := sq_nonneg _
  have h3 : 0 ≤ k ^ 2 * (y x - Y x) ^ 2 := by positivity
  have h4 : k ^ 2 * (y x - Y x) ^ 2 = 0 := by simp only at hEx; linarith
  have hsq : (y x - Y x) ^ 2 = 0 := by
    rcases mul_eq_zero.1 h4 with h | h
    · exact absurd (pow_eq_zero_iff two_ne_zero |>.1 h) hk0
    · exact h
  have : y x - Y x = 0 := pow_eq_zero_iff two_ne_zero |>.1 hsq
  have hYx : Y x = y 0 * cos (k * x) + y' 0 / k * sin (k * x) := by rw [hYdef]
  linarith

/-- The derivative of the classified solution. -/
lemma harmonic_deriv {y y' : ℝ → ℝ} {k : ℝ} (hk : 0 < k)
    (hy : ∀ x, HasDerivAt y (y' x) x) (hy' : ∀ x, HasDerivAt y' (-k ^ 2 * y x) x) (x : ℝ) :
    y' x = -(y 0 * k) * sin (k * x) + y' 0 * cos (k * x) := by
  have hform : y = fun x => y 0 * cos (k * x) + y' 0 / k * sin (k * x) :=
    funext (harmonic_classification hk hy hy')
  have h1 := ((hasDerivAt_mul_left k x).cos).const_mul (y 0)
  have h2 := ((hasDerivAt_mul_left k x).sin).const_mul (y' 0 / k)
  have h3 := h1.add h2
  have h4 := hy x
  rw [hform] at h4
  rw [h4.unique h3]
  field_simp

/-! ## Elementary integral facts -/

/-- A continuous function, nonnegative on `[a, b]`, with zero integral over `[a, b]`, vanishes on
`[a, b]`. -/
lemma eq_zero_of_integral_eq_zero {G : ℝ → ℝ} (hG : Continuous G) {a b : ℝ} (hab : a < b)
    (hnn : ∀ x ∈ Icc a b, 0 ≤ G x) (hI : ∫ x in a..b, G x = 0) : ∀ x ∈ Icc a b, G x = 0 := by
  intro x hx
  by_contra hne
  have hpos : 0 < G x := lt_of_le_of_ne (hnn x hx) (Ne.symm hne)
  have hev : ∀ᶠ y in 𝓝 x, 0 < G y := (hG.tendsto x).eventually (lt_mem_nhds hpos)
  obtain ⟨r, hr, hball⟩ := Metric.eventually_nhds_iff.1 hev
  have hpq : max a (x - r / 2) < min b (x + r / 2) := by
    simp only [max_lt_iff, lt_min_iff]
    refine ⟨⟨hab, by linarith [hx.2]⟩, ⟨by linarith [hx.1], by linarith⟩⟩
  have hap : a ≤ max a (x - r / 2) := le_max_left _ _
  have hqb : min b (x + r / 2) ≤ b := min_le_left _ _
  have h1 : (∫ y in a..max a (x - r / 2), G y) + (∫ y in max a (x - r / 2)..min b (x + r / 2), G y)
      + (∫ y in min b (x + r / 2)..b, G y) = ∫ y in a..b, G y := by
    rw [intervalIntegral.integral_add_adjacent_intervals (hG.intervalIntegrable _ _)
        (hG.intervalIntegrable _ _),
      intervalIntegral.integral_add_adjacent_intervals (hG.intervalIntegrable _ _)
        (hG.intervalIntegrable _ _)]
  have h2 : 0 ≤ ∫ y in a..max a (x - r / 2), G y := intervalIntegral.integral_nonneg hap
    (fun y hy => hnn y ⟨hy.1, by linarith [hy.2]⟩)
  have h3 : 0 < ∫ y in max a (x - r / 2)..min b (x + r / 2), G y := by
    apply intervalIntegral.intervalIntegral_pos_of_pos_on (hG.intervalIntegrable _ _) _ hpq
    intro y hy
    apply hball
    rw [Real.dist_eq, abs_lt]
    have e1 : x - r / 2 ≤ max a (x - r / 2) := le_max_right _ _
    have e2 : min b (x + r / 2) ≤ x + r / 2 := min_le_right _ _
    constructor <;> linarith [hy.1, hy.2]
  have h4 : 0 ≤ ∫ y in min b (x + r / 2)..b, G y := intervalIntegral.integral_nonneg hqb
    (fun y hy => hnn y ⟨by linarith [hy.1], hy.2⟩)
  linarith

/-- A function with zero derivative on `[a, b]` is constant there. -/
lemma const_of_deriv_zero_on {f f' : ℝ → ℝ} {a b : ℝ} (hf : ∀ x, HasDerivAt f (f' x) x)
    (h0 : ∀ x ∈ Icc a b, f' x = 0) : ∀ x ∈ Icc a b, f x = f a := by
  intro x hx
  rcases eq_or_lt_of_le hx.1 with h | h
  · rw [h]
  obtain ⟨c, hc, hslope⟩ := exists_hasDerivAt_eq_slope f f' h
    (fun y _ => (hf y).continuousAt.continuousWithinAt) (fun y _ => hf y)
  rw [h0 c ⟨hc.1.le, by linarith [hc.2, hx.2]⟩] at hslope
  have hne : x - a ≠ 0 := by linarith
  have : f x - f a = 0 := by
    rw [eq_div_iff hne] at hslope; linarith
  linarith

/-- `λ ∫ₐᵇ X² = ∫ₐᵇ X′²` for a solution of `X'' = -λ X` whose boundary product `X X′` takes equal
values at the two ends ("multiplication by X and integration", F423, G369). -/
lemma eigen_integral_identity {X X' : ℝ → ℝ} {lam a b : ℝ} (hX : ∀ x, HasDerivAt X (X' x) x)
    (hX' : ∀ x, HasDerivAt X' (-lam * X x) x) (hbd : X b * X' b = X a * X' a) :
    lam * ∫ x in a..b, X x ^ 2 = ∫ x in a..b, X' x ^ 2 := by
  have cX : Continuous X := continuous_iff_continuousAt.2 fun x => (hX x).continuousAt
  have cX' : Continuous X' := continuous_iff_continuousAt.2 fun x => (hX' x).continuousAt
  have ibp := intervalIntegral.integral_mul_deriv_eq_deriv_mul (a := a) (b := b) (u := X)
    (v := X') (u' := X') (v' := fun x => -lam * X x) (fun x _ => hX x) (fun x _ => hX' x)
    (cX'.intervalIntegrable _ _) ((continuous_const.mul cX).intervalIntegrable _ _)
  rw [hbd, sub_self, zero_sub] at ibp
  have e1 : ∫ x in a..b, X x * (-lam * X x) = -(lam * ∫ x in a..b, X x ^ 2) := by
    rw [← intervalIntegral.integral_const_mul, ← intervalIntegral.integral_neg]
    congr 1; funext x; ring
  have e2 : ∫ x in a..b, X' x * X' x = ∫ x in a..b, X' x ^ 2 := by
    congr 1; funext x; ring
  rw [e1, e2] at ibp
  linarith

/-- On `[a, b]` with `a < b`, a solution of `X'' = -λ X` with `λ ≤ 0` and equal boundary products
has `X′ = 0` on `[a, b]`. -/
lemma deriv_zero_of_nonpos {X X' : ℝ → ℝ} {lam a b : ℝ} (hab : a < b)
    (hX : ∀ x, HasDerivAt X (X' x) x) (hX' : ∀ x, HasDerivAt X' (-lam * X x) x)
    (hbd : X b * X' b = X a * X' a) (hlam : lam ≤ 0) : ∀ x ∈ Icc a b, X' x = 0 := by
  have cX' : Continuous X' := continuous_iff_continuousAt.2 fun x => (hX' x).continuousAt
  have hid := eigen_integral_identity hX hX' hbd
  have hX2 : 0 ≤ ∫ x in a..b, X x ^ 2 :=
    intervalIntegral.integral_nonneg hab.le (fun x _ => sq_nonneg _)
  have hX'2 : 0 ≤ ∫ x in a..b, X' x ^ 2 :=
    intervalIntegral.integral_nonneg hab.le (fun x _ => sq_nonneg _)
  have hzero : ∫ x in a..b, X' x ^ 2 = 0 := by nlinarith
  have := eq_zero_of_integral_eq_zero (cX'.pow 2) hab (fun x _ => sq_nonneg _) hzero
  intro x hx
  exact pow_eq_zero_iff two_ne_zero |>.1 (this x hx)

/-! ## The fixed-end interval: `Q.SPECT` (Q254) and `F.WAVE` (F423) -/

/-- `Q.SPECT`, Q254, and `F.WAVE`, F423: a nonzero twice-differentiable solution of `-X'' = λ X`
vanishing at `0` and `L > 0` has `λ = (nπ/L)²` for a positive integer `n` and is a multiple of
`sin(nπξ/L)`. -/
theorem dirichlet_spectrum {X X' : ℝ → ℝ} {lam L : ℝ} (hL : 0 < L)
    (hX : ∀ x, HasDerivAt X (X' x) x) (hX' : ∀ x, HasDerivAt X' (-lam * X x) x)
    (h0 : X 0 = 0) (hL0 : X L = 0) (hne : ∃ x ∈ Icc 0 L, X x ≠ 0) :
    ∃ n : ℕ, 0 < n ∧ lam = (n * π / L) ^ 2 ∧
      ∀ x, X x = X' 0 / (n * π / L) * sin (n * π / L * x) := by
  by_cases hlam : 0 < lam
  · have hk : 0 < Real.sqrt lam := Real.sqrt_pos.2 hlam
    have hk2 : Real.sqrt lam ^ 2 = lam := Real.sq_sqrt hlam.le
    have hX'k : ∀ x, HasDerivAt X' (-(Real.sqrt lam) ^ 2 * X x) x := fun x => by
      rw [hk2]; exact hX' x
    have hform := harmonic_classification hk hX hX'k
    simp only [h0, zero_mul, zero_add] at hform
    have hX'0 : X' 0 ≠ 0 := by
      intro h
      obtain ⟨x, _, hx⟩ := hne
      apply hx; rw [hform x, h]; simp
    have hs : sin (Real.sqrt lam * L) = 0 := by
      have := hform L
      rw [hL0] at this
      rcases mul_eq_zero.1 this.symm with h | h
      · exact absurd ((div_eq_zero_iff).1 h |>.resolve_right hk.ne') hX'0
      · exact h
    obtain ⟨m, hm⟩ := Real.sin_eq_zero_iff.1 hs
    have hmpos : (0:ℝ) < m := by
      have h1 : 0 < Real.sqrt lam * L := mul_pos hk hL
      by_contra hle
      have : (m:ℝ) * π ≤ 0 := mul_nonpos_of_nonpos_of_nonneg (not_lt.1 hle) Real.pi_pos.le
      linarith
    have hm1 : (0:ℤ) < m := by exact_mod_cast hmpos
    have hmn : ((m.toNat : ℕ) : ℝ) = m := by exact_mod_cast Int.toNat_of_nonneg hm1.le
    have hkv : Real.sqrt lam = m * π / L := by
      rw [eq_div_iff hL.ne']; linarith
    refine ⟨m.toNat, by omega, ?_, ?_⟩
    · rw [hmn, ← hkv, hk2]
    · intro x; rw [hform x, hmn, ← hkv]
  · exfalso
    have hd := deriv_zero_of_nonpos hL hX hX' (by rw [h0, hL0]; ring) (not_lt.1 hlam)
    have hc := const_of_deriv_zero_on hX hd
    obtain ⟨x, hx, hxne⟩ := hne
    exact hxne (by rw [hc x hx, h0])

/-! ## The periodic mean-zero loop: `I.WAVE` (I311), G369, E281 -/

lemma deriv_periodic {φ φ' : ℝ → ℝ} {P : ℝ} (hφ : ∀ x, HasDerivAt φ (φ' x) x)
    (hper : ∀ x, φ (x + P) = φ x) (x : ℝ) : φ' (x + P) = φ' x := by
  have h1 : HasDerivAt (fun y => φ (y + P)) (φ' (x + P)) x := (hφ (x + P)).comp_add_const x P
  have h2 : (fun y => φ (y + P)) = φ := funext hper
  rw [h2] at h1
  exact h1.unique (hφ x)

lemma deriv_antiperiodic {φ φ' : ℝ → ℝ} {P : ℝ} (hφ : ∀ x, HasDerivAt φ (φ' x) x)
    (hper : ∀ x, φ (x + P) = -φ x) (x : ℝ) : φ' (x + P) = -φ' x := by
  have h1 : HasDerivAt (fun y => φ (y + P)) (φ' (x + P)) x := (hφ (x + P)).comp_add_const x P
  have h2 : (fun y => φ (y + P)) = fun y => -φ y := funext hper
  rw [h2] at h1
  exact h1.unique (hφ x).neg

/-- `I.WAVE`, I311; G369; E281: a nonzero twice-differentiable `2π`-periodic solution of
`-φ'' = λ φ` with zero mean over the loop has `λ = n²` for a positive integer `n`, and is
`φ(0) cos nθ + (φ′(0)/n) sin nθ`. -/
theorem periodic_spectrum {φ φ' : ℝ → ℝ} {lam : ℝ}
    (hφ : ∀ x, HasDerivAt φ (φ' x) x) (hφ' : ∀ x, HasDerivAt φ' (-lam * φ x) x)
    (hper : ∀ x, φ (x + 2 * π) = φ x) (hmean : ∫ x in (0:ℝ)..(2 * π), φ x = 0)
    (hne : ∃ x, φ x ≠ 0) :
    ∃ n : ℕ, 0 < n ∧ lam = (n:ℝ) ^ 2 ∧
      ∀ x, φ x = φ 0 * cos (n * x) + φ' 0 / n * sin (n * x) := by
  have h2pi : 0 < 2 * π := by positivity
  by_cases hlam : 0 < lam
  · have hk : 0 < Real.sqrt lam := Real.sqrt_pos.2 hlam
    have hk2 : Real.sqrt lam ^ 2 = lam := Real.sq_sqrt hlam.le
    have hφ'k : ∀ x, HasDerivAt φ' (-(Real.sqrt lam) ^ 2 * φ x) x := fun x => by
      rw [hk2]; exact hφ' x
    have hform := harmonic_classification hk hφ hφ'k
    have hder := harmonic_deriv hk hφ hφ'k
    have p1 := hper 0
    have p2 := deriv_periodic hφ hper 0
    simp only [zero_add] at p1 p2
    rw [hform (2 * π)] at p1
    rw [hder (2 * π)] at p2
    have hBk : φ' 0 = φ' 0 / Real.sqrt lam * Real.sqrt lam := by field_simp
    have e1 : φ 0 * (cos (Real.sqrt lam * (2 * π)) - 1) +
        φ' 0 / Real.sqrt lam * sin (Real.sqrt lam * (2 * π)) = 0 := by linarith
    have e2 : -(φ 0 * sin (Real.sqrt lam * (2 * π))) +
        φ' 0 / Real.sqrt lam * (cos (Real.sqrt lam * (2 * π)) - 1) = 0 := by
      have h' : Real.sqrt lam * (-(φ 0 * sin (Real.sqrt lam * (2 * π))) +
          φ' 0 / Real.sqrt lam * (cos (Real.sqrt lam * (2 * π)) - 1)) = 0 := by
        have : φ' 0 / Real.sqrt lam * Real.sqrt lam = φ' 0 := by field_simp
        linear_combination p2 + (cos (Real.sqrt lam * (2 * π)) - 1) * this
      rcases mul_eq_zero.1 h' with h | h
      · exact absurd h hk.ne'
      · exact h
    have hpyth := sin_sq_add_cos_sq (Real.sqrt lam * (2 * π))
    have hc1 : cos (Real.sqrt lam * (2 * π)) = 1 := by
      by_contra hc
      have hne2 : (2 - 2 * cos (Real.sqrt lam * (2 * π))) ≠ 0 := by
        intro h; apply hc; linarith
      have hA : φ 0 * (2 - 2 * cos (Real.sqrt lam * (2 * π))) = 0 := by
        linear_combination (cos (Real.sqrt lam * (2 * π)) - 1) * e1 -
          sin (Real.sqrt lam * (2 * π)) * e2 - φ 0 * hpyth
      have hB : φ' 0 / Real.sqrt lam * (2 - 2 * cos (Real.sqrt lam * (2 * π))) = 0 := by
        linear_combination sin (Real.sqrt lam * (2 * π)) * e1 +
          (cos (Real.sqrt lam * (2 * π)) - 1) * e2 - φ' 0 / Real.sqrt lam * hpyth
      have hA0 := (mul_eq_zero.1 hA).resolve_right hne2
      have hB0 := (mul_eq_zero.1 hB).resolve_right hne2
      obtain ⟨x, hx⟩ := hne
      apply hx; rw [hform x, hA0, hB0]; ring
    obtain ⟨m, hm⟩ := (Real.cos_eq_one_iff _).1 hc1
    have hkm : Real.sqrt lam = m := (mul_right_cancel₀ h2pi.ne' hm).symm
    have hmpos : (0:ℤ) < m := by
      have : (0:ℝ) < m := hkm ▸ hk
      exact_mod_cast this
    have hmn : ((m.toNat : ℕ) : ℝ) = m := by exact_mod_cast Int.toNat_of_nonneg hmpos.le
    refine ⟨m.toNat, by omega, ?_, ?_⟩
    · rw [hmn, ← hkm, hk2]
    · intro x; rw [hform x, hmn, ← hkm]
  · exfalso
    have hbd : φ (2 * π) * φ' (2 * π) = φ 0 * φ' 0 := by
      have p1 := hper 0; have p2 := deriv_periodic hφ hper 0
      simp only [zero_add] at p1 p2; rw [p1, p2]
    have hd := deriv_zero_of_nonpos h2pi hφ hφ' hbd (not_lt.1 hlam)
    have hc := const_of_deriv_zero_on hφ hd
    have hφ0 : φ 0 = 0 := by
      have e : ∫ x in (0:ℝ)..(2 * π), φ x = ∫ x in (0:ℝ)..(2 * π), φ 0 := by
        apply intervalIntegral.integral_congr
        intro x hx; rw [uIcc_of_le h2pi.le] at hx; exact hc x hx
      rw [e, intervalIntegral.integral_const, smul_eq_mul] at hmean
      rcases mul_eq_zero.1 hmean with h | h
      · linarith
      · exact h
    obtain ⟨x, hx⟩ := hne
    have hP : Function.Periodic φ (2 * π) := hper
    obtain ⟨y, hy, hxy⟩ := hP.exists_mem_Ico₀ h2pi x
    apply hx; rw [hxy, hc y ⟨hy.1, hy.2.le⟩, hφ0]

/-! ## The twisted loop: `C.SPECT` (C331) -/

/-- `C.SPECT`, C331: a nonzero twice-differentiable solution of `-φ'' = λ φ` with the twisted
return `φ(θ + 2π) = −φ(θ)` has `λ = (n + ½)²` for a natural number `n`: half-integral
frequencies and no zero mode. -/
theorem twisted_spectrum {φ φ' : ℝ → ℝ} {lam : ℝ}
    (hφ : ∀ x, HasDerivAt φ (φ' x) x) (hφ' : ∀ x, HasDerivAt φ' (-lam * φ x) x)
    (htw : ∀ x, φ (x + 2 * π) = -φ x) (hne : ∃ x, φ x ≠ 0) :
    ∃ n : ℕ, lam = ((n:ℝ) + 1 / 2) ^ 2 ∧
      ∀ x, φ x = φ 0 * cos (((n:ℝ) + 1 / 2) * x) + φ' 0 / ((n:ℝ) + 1 / 2) *
        sin (((n:ℝ) + 1 / 2) * x) := by
  have h2pi : 0 < 2 * π := by positivity
  by_cases hlam : 0 < lam
  · have hk : 0 < Real.sqrt lam := Real.sqrt_pos.2 hlam
    have hk2 : Real.sqrt lam ^ 2 = lam := Real.sq_sqrt hlam.le
    have hφ'k : ∀ x, HasDerivAt φ' (-(Real.sqrt lam) ^ 2 * φ x) x := fun x => by
      rw [hk2]; exact hφ' x
    have hform := harmonic_classification hk hφ hφ'k
    have hder := harmonic_deriv hk hφ hφ'k
    have p1 := htw 0
    have p2 := deriv_antiperiodic hφ htw 0
    simp only [zero_add] at p1 p2
    rw [hform (2 * π)] at p1
    rw [hder (2 * π)] at p2
    have e1 : φ 0 * (cos (Real.sqrt lam * (2 * π)) + 1) +
        φ' 0 / Real.sqrt lam * sin (Real.sqrt lam * (2 * π)) = 0 := by linarith
    have e2 : -(φ 0 * sin (Real.sqrt lam * (2 * π))) +
        φ' 0 / Real.sqrt lam * (cos (Real.sqrt lam * (2 * π)) + 1) = 0 := by
      have h' : Real.sqrt lam * (-(φ 0 * sin (Real.sqrt lam * (2 * π))) +
          φ' 0 / Real.sqrt lam * (cos (Real.sqrt lam * (2 * π)) + 1)) = 0 := by
        have : φ' 0 / Real.sqrt lam * Real.sqrt lam = φ' 0 := by field_simp
        linear_combination p2 + (cos (Real.sqrt lam * (2 * π)) + 1) * this
      rcases mul_eq_zero.1 h' with h | h
      · exact absurd h hk.ne'
      · exact h
    have hpyth := sin_sq_add_cos_sq (Real.sqrt lam * (2 * π))
    have hc1 : cos (Real.sqrt lam * (2 * π)) = -1 := by
      by_contra hc
      have hne2 : (2 + 2 * cos (Real.sqrt lam * (2 * π))) ≠ 0 := by
        intro h; apply hc; linarith
      have hA : φ 0 * (2 + 2 * cos (Real.sqrt lam * (2 * π))) = 0 := by
        linear_combination (cos (Real.sqrt lam * (2 * π)) + 1) * e1 -
          sin (Real.sqrt lam * (2 * π)) * e2 - φ 0 * hpyth
      have hB : φ' 0 / Real.sqrt lam * (2 + 2 * cos (Real.sqrt lam * (2 * π))) = 0 := by
        linear_combination sin (Real.sqrt lam * (2 * π)) * e1 +
          (cos (Real.sqrt lam * (2 * π)) + 1) * e2 - φ' 0 / Real.sqrt lam * hpyth
      have hA0 := (mul_eq_zero.1 hA).resolve_right hne2
      have hB0 := (mul_eq_zero.1 hB).resolve_right hne2
      obtain ⟨x, hx⟩ := hne
      apply hx; rw [hform x, hA0, hB0]; ring
    obtain ⟨m, hm⟩ := Real.cos_eq_neg_one_iff.1 hc1
    have hkm : Real.sqrt lam = m + 1 / 2 := by
      have h' : (Real.sqrt lam - (m + 1 / 2)) * (2 * π) = 0 := by linarith
      have := (mul_eq_zero.1 h').resolve_right h2pi.ne'
      linarith
    have hm0 : (0:ℤ) ≤ m := by
      have h1 : (0:ℝ) < m + 1 / 2 := hkm ▸ hk
      have h2 : (-1:ℝ) < m := by linarith
      have h3 : (-1:ℤ) < m := by exact_mod_cast h2
      omega
    have hmn : ((m.toNat : ℕ) : ℝ) = m := by exact_mod_cast Int.toNat_of_nonneg hm0
    refine ⟨m.toNat, ?_, ?_⟩
    · rw [hmn, ← hkm, hk2]
    · intro x; rw [hform x, hmn, ← hkm]
  · exfalso
    have hbd : φ (2 * π) * φ' (2 * π) = φ 0 * φ' 0 := by
      have p1 := htw 0; have p2 := deriv_antiperiodic hφ htw 0
      simp only [zero_add] at p1 p2; rw [p1, p2]; ring
    have hd := deriv_zero_of_nonpos h2pi hφ hφ' hbd (not_lt.1 hlam)
    have hc := const_of_deriv_zero_on hφ hd
    have hφ0 : φ 0 = 0 := by
      have h1 := hc (2 * π) ⟨h2pi.le, le_rfl⟩
      have h2 := htw 0
      simp only [zero_add] at h2
      linarith
    have hzero : ∀ y ∈ Icc 0 (2 * π), φ y = 0 := fun y hy => by rw [hc y hy, hφ0]
    obtain ⟨x, hx⟩ := hne
    have hP : Function.Periodic φ (4 * π) := by
      intro y
      rw [show y + 4 * π = (y + 2 * π) + 2 * π by ring, htw, htw, neg_neg]
    obtain ⟨y, hy, hxy⟩ := hP.exists_mem_Ico₀ (by positivity) x
    apply hx; rw [hxy]
    rcases le_or_gt y (2 * π) with hle | hgt
    · exact hzero y ⟨hy.1, hle⟩
    · have := htw (y - 2 * π)
      rw [show y - 2 * π + 2 * π = y by ring] at this
      rw [this, hzero (y - 2 * π) ⟨by linarith, by linarith [hy.2]⟩, neg_zero]

/-! ## Mode integrals -/

/-- `∫₀^π cos(p x) dx` for an integer `p`. -/
lemma integral_cos_int_pi (p : ℤ) :
    ∫ x in (0:ℝ)..π, cos ((p:ℝ) * x) = if p = 0 then π else 0 := by
  split_ifs with hp
  · subst hp; simp
  · have hp' : (p:ℝ) ≠ 0 := by exact_mod_cast hp
    rw [intervalIntegral.integral_comp_mul_left (fun x => cos x) hp', integral_cos]
    simp [Real.sin_int_mul_pi]

/-- `∫₀^{2π} cos(p x) dx` for an integer `p`. -/
lemma integral_cos_int_two_pi (p : ℤ) :
    ∫ x in (0:ℝ)..(2 * π), cos ((p:ℝ) * x) = if p = 0 then 2 * π else 0 := by
  split_ifs with hp
  · subst hp; simp
  · have hp' : (p:ℝ) ≠ 0 := by exact_mod_cast hp
    rw [intervalIntegral.integral_comp_mul_left (fun x => cos x) hp', integral_cos]
    have : sin ((p:ℝ) * (2 * π)) = 0 := by
      rw [show (p:ℝ) * (2 * π) = ((2 * p : ℤ) : ℝ) * π by push_cast; ring]
      exact Real.sin_int_mul_pi _
    simp [this]

/-- `∫₀^{2π} sin(p x) dx = 0` for an integer `p`. -/
lemma integral_sin_int_two_pi (p : ℤ) : ∫ x in (0:ℝ)..(2 * π), sin ((p:ℝ) * x) = 0 := by
  by_cases hp : p = 0
  · subst hp; simp
  · have hp' : (p:ℝ) ≠ 0 := by exact_mod_cast hp
    rw [intervalIntegral.integral_comp_mul_left (fun x => sin x) hp', integral_sin]
    simp [Real.cos_int_mul_two_pi]

/-- `∫₀^{2π} cos(p x − c) dx = 2π cos c · [p = 0]` for an integer `p`. -/
lemma integral_cos_shift_two_pi (p : ℤ) (c : ℝ) :
    ∫ x in (0:ℝ)..(2 * π), cos ((p:ℝ) * x - c) = if p = 0 then 2 * π * cos c else 0 := by
  have e : (fun x => cos ((p:ℝ) * x - c)) =
      fun x => cos c * cos ((p:ℝ) * x) + sin c * sin ((p:ℝ) * x) := by
    funext x; rw [Real.cos_sub]; ring
  rw [e, intervalIntegral.integral_add, intervalIntegral.integral_const_mul,
    intervalIntegral.integral_const_mul, integral_cos_int_two_pi, integral_sin_int_two_pi]
  · split_ifs <;> ring
  · exact (continuous_const.mul (continuous_cos.comp (continuous_const.mul continuous_id))
      ).intervalIntegrable _ _
  · exact (continuous_const.mul (continuous_sin.comp (continuous_const.mul continuous_id))
      ).intervalIntegrable _ _

lemma sin_mul_sin' (a b : ℝ) : sin a * sin b = (cos (a - b) - cos (a + b)) / 2 := by
  rw [Real.cos_sub, Real.cos_add]; ring

lemma cos_mul_cos' (a b : ℝ) : cos a * cos b = (cos (a - b) + cos (a + b)) / 2 := by
  rw [Real.cos_sub, Real.cos_add]; ring

/-- `∫₀^π sin(n x) sin(j x) dx = (π/2) δ_nj` for positive integers. -/
lemma integral_sin_sin_pi {n j : ℕ} (hn : 0 < n) (hj : 0 < j) :
    ∫ x in (0:ℝ)..π, sin ((n:ℝ) * x) * sin ((j:ℝ) * x) = if n = j then π / 2 else 0 := by
  have e : (fun x : ℝ => sin ((n:ℝ) * x) * sin ((j:ℝ) * x)) = fun x =>
      (cos (((n - j : ℤ) : ℝ) * x) - cos (((n + j : ℤ) : ℝ) * x)) / 2 := by
    funext x; rw [sin_mul_sin']; push_cast; ring_nf
  rw [e, intervalIntegral.integral_div, intervalIntegral.integral_sub, integral_cos_int_pi,
    integral_cos_int_pi]
  · have hq : ((n:ℤ) + j) ≠ 0 := by omega
    by_cases hnj : n = j
    · subst hnj; simp [hq]
    · have hp : ((n:ℤ) - j) ≠ 0 := by omega
      simp [hp, hq, hnj]
  · exact (continuous_cos.comp (continuous_const.mul continuous_id)).intervalIntegrable _ _
  · exact (continuous_cos.comp (continuous_const.mul continuous_id)).intervalIntegrable _ _

/-- `∫₀^π cos(n x) cos(j x) dx = (π/2) δ_nj` for positive integers. -/
lemma integral_cos_cos_pi {n j : ℕ} (hn : 0 < n) (hj : 0 < j) :
    ∫ x in (0:ℝ)..π, cos ((n:ℝ) * x) * cos ((j:ℝ) * x) = if n = j then π / 2 else 0 := by
  have e : (fun x : ℝ => cos ((n:ℝ) * x) * cos ((j:ℝ) * x)) = fun x =>
      (cos (((n - j : ℤ) : ℝ) * x) + cos (((n + j : ℤ) : ℝ) * x)) / 2 := by
    funext x; rw [cos_mul_cos']; push_cast; ring_nf
  rw [e, intervalIntegral.integral_div, intervalIntegral.integral_add, integral_cos_int_pi,
    integral_cos_int_pi]
  · have hq : ((n:ℤ) + j) ≠ 0 := by omega
    by_cases hnj : n = j
    · subst hnj; simp [hq]
    · have hp : ((n:ℤ) - j) ≠ 0 := by omega
      simp [hp, hq, hnj]
  · exact (continuous_cos.comp (continuous_const.mul continuous_id)).intervalIntegrable _ _
  · exact (continuous_cos.comp (continuous_const.mul continuous_id)).intervalIntegrable _ _

/-- Change of variable `x = (π/L) ξ` on `[0, L]`. -/
lemma integral_rescale {L : ℝ} (hL : 0 < L) (F : ℝ → ℝ) :
    ∫ ξ in (0:ℝ)..L, F (π / L * ξ) = L / π * ∫ x in (0:ℝ)..π, F x := by
  have hc : π / L ≠ 0 := div_ne_zero Real.pi_pos.ne' hL.ne'
  rw [intervalIntegral.integral_comp_mul_left F hc, smul_eq_mul]
  have : π / L * L = π := by field_simp
  rw [mul_zero, this, inv_div]

/-- `Q.SPECT`, Q254: `f_n = sin(nπξ/L)` vanishes at both ends and has derivative
`k_n cos(k_n ξ)`, `k_n = nπ/L`. -/
theorem sine_mode_props {L : ℝ} (hL : 0 < L) (n : ℕ) (ξ : ℝ) :
    sin (n * π / L * 0) = 0 ∧ sin (n * π / L * L) = 0 ∧
      HasDerivAt (fun x => sin (n * π / L * x)) (n * π / L * cos (n * π / L * ξ)) ξ := by
  refine ⟨by simp, ?_, ?_⟩
  · rw [show (n:ℝ) * π / L * L = n * π by field_simp]; exact Real.sin_nat_mul_pi n
  · have := (hasDerivAt_mul_left (n * π / L) ξ).sin
    convert this using 1; ring

/-- `Q.SPECT`, Q260: `∫₀ᴸ f_n f_j dξ = (L/2) δ_nj`. -/
theorem sine_orthogonality {L : ℝ} (hL : 0 < L) {n j : ℕ} (hn : 0 < n) (hj : 0 < j) :
    ∫ ξ in (0:ℝ)..L, sin (n * π / L * ξ) * sin (j * π / L * ξ) = if n = j then L / 2 else 0 := by
  have h := integral_rescale hL (fun x => sin ((n:ℝ) * x) * sin ((j:ℝ) * x))
  beta_reduce at h
  have e : ∀ ξ : ℝ, sin (n * π / L * ξ) * sin (j * π / L * ξ) =
      sin (n * (π / L * ξ)) * sin (j * (π / L * ξ)) := fun ξ => by
    rw [show (n:ℝ) * π / L * ξ = n * (π / L * ξ) by ring,
      show (j:ℝ) * π / L * ξ = j * (π / L * ξ) by ring]
  simp_rw [e]
  rw [h, integral_sin_sin_pi hn hj]
  split_ifs
  · field_simp
  · ring

/-- `Q.SPECT`, Q260: `∫₀ᴸ f_n′ f_j′ dξ = (L/2) k_n² δ_nj`. -/
theorem sine_derivative_orthogonality {L : ℝ} (hL : 0 < L) {n j : ℕ} (hn : 0 < n) (hj : 0 < j) :
    ∫ ξ in (0:ℝ)..L, (n * π / L * cos (n * π / L * ξ)) * (j * π / L * cos (j * π / L * ξ)) =
      if n = j then L / 2 * (n * π / L) ^ 2 else 0 := by
  have h := integral_rescale hL (fun x => cos ((n:ℝ) * x) * cos ((j:ℝ) * x))
  beta_reduce at h
  have e : ∀ ξ : ℝ, (n * π / L * cos (n * π / L * ξ)) * (j * π / L * cos (j * π / L * ξ)) =
      (n * π / L) * (j * π / L) * (cos (n * (π / L * ξ)) * cos (j * (π / L * ξ))) := fun ξ => by
    rw [show (n:ℝ) * π / L * ξ = n * (π / L * ξ) by ring,
      show (j:ℝ) * π / L * ξ = j * (π / L * ξ) by ring]
    ring
  simp_rw [e]
  rw [intervalIntegral.integral_const_mul, h, integral_cos_cos_pi hn hj]
  split_ifs with hnj
  · subst hnj; field_simp
  · ring

/-- `F.WAVE`, F425: `φ_n = √2 sin(nπξ/L)` is orthonormal in `dμ = dξ/L`. -/
theorem flavour_modes_orthonormal {L : ℝ} (hL : 0 < L) {n j : ℕ} (hn : 0 < n) (hj : 0 < j) :
    1 / L * ∫ ξ in (0:ℝ)..L, (√2 * sin (n * π / L * ξ)) * (√2 * sin (j * π / L * ξ)) =
      if n = j then 1 else 0 := by
  have e : (fun ξ => (√2 * sin (n * π / L * ξ)) * (√2 * sin (j * π / L * ξ))) =
      fun ξ => 2 * (sin (n * π / L * ξ) * sin (j * π / L * ξ)) := by
    funext ξ; rw [show √2 * sin (n * π / L * ξ) * (√2 * sin (j * π / L * ξ)) =
      (√2 * √2) * (sin (n * π / L * ξ) * sin (j * π / L * ξ)) by ring,
      Real.mul_self_sqrt (by norm_num : (0:ℝ) ≤ 2)]
  rw [e, intervalIntegral.integral_const_mul, sine_orthogonality hL hn hj]
  split_ifs
  · field_simp
  · ring

/-- `E.VAR`, E316-317: for profiles `h_r = √2 cos n(θ − a)` and `h_s = √2 cos m(θ − b)` the
normalised overlap `⟨h_r, h_s⟩ = (1/2π)∫ h_r h_s dθ` is `cos n(a − b)` for matched degree and zero
otherwise. -/
theorem profile_overlap {n m : ℕ} (hn : 0 < n) (hm : 0 < m) (a b : ℝ) :
    1 / (2 * π) * ∫ θ in (0:ℝ)..(2 * π), (√2 * cos (n * (θ - a))) * (√2 * cos (m * (θ - b))) =
      if n = m then cos (n * (a - b)) else 0 := by
  have e : (fun θ => (√2 * cos (n * (θ - a))) * (√2 * cos (m * (θ - b)))) = fun θ =>
      cos (((n - m : ℤ) : ℝ) * θ - (n * a - m * b)) +
        cos (((n + m : ℤ) : ℝ) * θ - (n * a + m * b)) := by
    funext θ
    rw [show √2 * cos (n * (θ - a)) * (√2 * cos (m * (θ - b))) =
      (√2 * √2) * (cos (n * (θ - a)) * cos (m * (θ - b))) by ring,
      Real.mul_self_sqrt (by norm_num : (0:ℝ) ≤ 2), cos_mul_cos']
    push_cast; ring_nf
  have hc1 : Continuous fun θ : ℝ => cos (((n - m : ℤ) : ℝ) * θ - (n * a - m * b)) := by fun_prop
  have hc2 : Continuous fun θ : ℝ => cos (((n + m : ℤ) : ℝ) * θ - (n * a + m * b)) := by fun_prop
  rw [e, intervalIntegral.integral_add (hc1.intervalIntegrable _ _) (hc2.intervalIntegrable _ _),
    integral_cos_shift_two_pi, integral_cos_shift_two_pi]
  have hq : ((n:ℤ) + m) ≠ 0 := by omega
  by_cases hnm : n = m
  · subst hnm
    rw [ite_eq_left (sub_self _), ite_eq_right hq, ite_eq_left rfl,
      show (n:ℝ) * a - n * b = n * (a - b) by ring, add_zero]
    field_simp
  · have hp : ((n:ℤ) - m) ≠ 0 := by omega
    simp [hp, hq, hnm]

/-- I311-312, G369, E281: the profile `√2 cos n(θ − θ₀)` has `∫φ² dμ = 1` and
`∫φ′² dμ = n²`. -/
theorem profile_normalization {n : ℕ} (hn : 0 < n) (θ₀ : ℝ) :
    1 / (2 * π) * ∫ θ in (0:ℝ)..(2 * π), (√2 * cos (n * (θ - θ₀))) ^ 2 = 1 ∧
      1 / (2 * π) * ∫ θ in (0:ℝ)..(2 * π), (-(√2 * n) * sin (n * (θ - θ₀))) ^ 2 = (n:ℝ) ^ 2 := by
  constructor
  · have := profile_overlap hn hn θ₀ θ₀
    rw [ite_eq_left rfl, sub_self, mul_zero, cos_zero] at this
    have e : (fun θ => (√2 * cos (n * (θ - θ₀))) ^ 2) =
        fun θ => (√2 * cos (n * (θ - θ₀))) * (√2 * cos (n * (θ - θ₀))) := funext fun θ => by ring
    rw [e]; exact this
  · have e : (fun θ => (-(√2 * n) * sin (n * (θ - θ₀))) ^ 2) = fun θ =>
        (n:ℝ) ^ 2 - (n:ℝ) ^ 2 * cos (((2 * n : ℕ) : ℤ) * θ - 2 * n * θ₀) := by
      funext θ
      rw [show (-(√2 * (n:ℝ)) * sin (n * (θ - θ₀))) ^ 2 =
        (√2 * √2) * (n:ℝ) ^ 2 * sin (n * (θ - θ₀)) ^ 2 by ring,
        Real.mul_self_sqrt (by norm_num : (0:ℝ) ≤ 2), Real.sin_sq]
      rw [show (((2 * n : ℕ) : ℤ) : ℝ) * θ - 2 * n * θ₀ = 2 * (n * (θ - θ₀)) by push_cast; ring,
        Real.cos_two_mul]
      ring
    have h2n : ((2 * n : ℕ) : ℤ) ≠ 0 := by omega
    have hc : Continuous fun θ : ℝ =>
        (n:ℝ) ^ 2 * cos (((2 * n : ℕ) : ℤ) * θ - 2 * n * θ₀) := by fun_prop
    rw [e, intervalIntegral.integral_sub (f := fun _ => (n:ℝ) ^ 2)
      (g := fun θ => (n:ℝ) ^ 2 * cos (((2 * n : ℕ) : ℤ) * θ - 2 * n * θ₀))
      intervalIntegrable_const (hc.intervalIntegrable _ _), intervalIntegral.integral_const_mul,
      integral_cos_shift_two_pi, ite_eq_right h2n, intervalIntegral.integral_const]
    have : (2 * π) ≠ 0 := by positivity
    simp only [smul_eq_mul, sub_zero, mul_zero]
    field_simp

/-- I311, G369, E281: the two real profiles `√2 cos nθ` and `√2 sin nθ` at one degree are
orthogonal. -/
theorem profiles_orthogonal (n : ℕ) :
    1 / (2 * π) * ∫ θ in (0:ℝ)..(2 * π), (√2 * cos (n * θ)) * (√2 * sin (n * θ)) = 0 := by
  have e : (fun θ => (√2 * cos (n * θ)) * (√2 * sin (n * θ))) =
      fun θ => sin (((2 * n : ℕ) : ℤ) * θ) := by
    funext θ
    rw [show √2 * cos (n * θ) * (√2 * sin (n * θ)) = (√2 * √2) * (cos (n * θ) * sin (n * θ)) by
      ring, Real.mul_self_sqrt (by norm_num : (0:ℝ) ≤ 2)]
    rw [show (((2 * n : ℕ) : ℤ) : ℝ) * θ = 2 * (n * θ) by push_cast; ring, Real.sin_two_mul]
    ring
  rw [e, integral_sin_int_two_pi]; ring

/-- `Q.MOM`, Q339: `∫₀ᴸ cos(2kπξ/L) sin²(nπξ/L) dξ = −(L/4) δ_kn` for positive integers. -/
theorem cosine_moment_integral {L : ℝ} (hL : 0 < L) {k n : ℕ} (hk : 0 < k) (hn : 0 < n) :
    ∫ ξ in (0:ℝ)..L, cos (2 * k * π * ξ / L) * sin (n * π / L * ξ) ^ 2 =
      if k = n then -(L / 4) else 0 := by
  have e : ∀ ξ : ℝ, cos (2 * k * π * ξ / L) * sin (n * π / L * ξ) ^ 2 =
      cos (((2 * k : ℕ) : ℝ) * (π / L * ξ)) / 2 -
        cos (((2 * k : ℕ) : ℝ) * (π / L * ξ)) * cos (((2 * n : ℕ) : ℝ) * (π / L * ξ)) / 2 := by
    intro ξ
    have h1 : 2 * k * π * ξ / L = ((2 * k : ℕ) : ℝ) * (π / L * ξ) := by push_cast; ring
    have h2 : (n:ℝ) * π / L * ξ = n * (π / L * ξ) := by ring
    have h3 : ((2 * n : ℕ) : ℝ) * (π / L * ξ) = 2 * (n * (π / L * ξ)) := by push_cast; ring
    rw [h1, h2, h3, Real.sin_sq, Real.cos_sq (n * (π / L * ξ))]
    ring
  have h2k : 0 < 2 * k := by omega
  have h2n : 0 < 2 * n := by omega
  have h := integral_rescale hL (fun x => cos (((2 * k : ℕ) : ℝ) * x) / 2 -
    cos (((2 * k : ℕ) : ℝ) * x) * cos (((2 * n : ℕ) : ℝ) * x) / 2)
  beta_reduce at h
  simp_rw [e]
  rw [h, intervalIntegral.integral_sub, intervalIntegral.integral_div,
    intervalIntegral.integral_div, integral_cos_cos_pi h2k h2n]
  · have h0 : ∫ x in (0:ℝ)..π, cos (((2 * k : ℕ) : ℝ) * x) = 0 := by
      have := integral_cos_int_pi ((2 * k : ℕ) : ℤ)
      rw [ite_eq_right (by omega)] at this
      exact_mod_cast this
    rw [h0]
    by_cases hkn : k = n
    · subst hkn; simp; field_simp; ring
    · have : 2 * k ≠ 2 * n := by omega
      simp [hkn, this]
  · exact ((continuous_cos.comp (continuous_const.mul continuous_id)).div_const _
      ).intervalIntegrable _ _
  · exact (((continuous_cos.comp (continuous_const.mul continuous_id)).mul
      (continuous_cos.comp (continuous_const.mul continuous_id))).div_const _
      ).intervalIntegrable _ _

/-- `T.CONNECT`, T290: `cos(πξ/L) φ_i = (φ_{i+1} + φ_{i−1})/2` with `φ_i = √2 sin(iπξ/L)`; for
`i = 1` the second term is `φ₀ = 0`. -/
theorem flavour_multiplication (L ξ : ℝ) (i : ℕ) :
    cos (π / L * ξ) * (√2 * sin (i * π / L * ξ)) =
      ((√2 * sin ((i + 1 : ℕ) * π / L * ξ)) + (√2 * sin (((i:ℝ) - 1) * π / L * ξ))) / 2 := by
  have h1 : ((i + 1 : ℕ) : ℝ) * π / L * ξ = i * π / L * ξ + π / L * ξ := by push_cast; ring
  have h2 : ((i:ℝ) - 1) * π / L * ξ = i * π / L * ξ - π / L * ξ := by ring
  rw [h1, h2, Real.sin_add, Real.sin_sub]
  ring

/-- `T.CONNECT`, T291: the adjacent flavour multiplication matrix
`F_fi = ⟨φ_f, cos(πξ/L) φ_i⟩ = (δ_{f,i+1} + δ_{f,i−1})/2` for positive indices, with `φ₀ = 0`. -/
theorem flavour_multiplication_matrix {L : ℝ} (hL : 0 < L) {f i : ℕ} (hf : 0 < f) (hi : 0 < i) :
    1 / L * ∫ ξ in (0:ℝ)..L, (√2 * sin (f * π / L * ξ)) *
      (cos (π / L * ξ) * (√2 * sin (i * π / L * ξ))) =
      ((if f = i + 1 then 1 else 0) + (if f + 1 = i then 1 else 0)) / 2 := by
  have e : (fun ξ => (√2 * sin (f * π / L * ξ)) * (cos (π / L * ξ) * (√2 * sin (i * π / L * ξ)))) =
      fun ξ => ((√2 * sin (f * π / L * ξ)) * (√2 * sin ((i + 1 : ℕ) * π / L * ξ)) +
        (√2 * sin (f * π / L * ξ)) * (√2 * sin (((i:ℝ) - 1) * π / L * ξ))) / 2 := by
    funext ξ; rw [flavour_multiplication]; ring
  have hc : ∀ r : ℝ, Continuous fun ξ : ℝ => (√2 * sin (f * π / L * ξ)) * (√2 * sin (r * ξ)) :=
    fun r => by fun_prop
  rw [e, intervalIntegral.integral_div, intervalIntegral.integral_add]
  rotate_left
  · have := hc (((i + 1 : ℕ) : ℝ) * π / L)
    refine (this.congr fun ξ => ?_).intervalIntegrable _ _
    ring_nf
  · have := hc ((((i:ℝ) - 1)) * π / L)
    refine (this.congr fun ξ => ?_).intervalIntegrable _ _
    ring_nf
  have I1 := flavour_modes_orthonormal hL hf (show 0 < i + 1 by omega)
  have I2 : 1 / L * ∫ ξ in (0:ℝ)..L, (√2 * sin (f * π / L * ξ)) *
      (√2 * sin (((i:ℝ) - 1) * π / L * ξ)) = if f + 1 = i then 1 else 0 := by
    rcases Nat.lt_or_ge 1 i with h | h
    · have hi1 : ((i:ℝ) - 1) = ((i - 1 : ℕ) : ℝ) := by
        rw [Nat.cast_sub (by omega)]; simp
      rw [hi1, flavour_modes_orthonormal hL hf (show 0 < i - 1 by omega)]
      congr 1
      exact propext ⟨fun h' => by omega, fun h' => by omega⟩
    · have hi1 : i = 1 := by omega
      subst hi1
      simp only [Nat.cast_one, sub_self, zero_mul, zero_div, Real.sin_zero, mul_zero,
        intervalIntegral.integral_zero]
      simp
      omega
  linear_combination (I1 + I2) / 2

/-! ## The signed cosine moment on a finite electric superposition: `Q.MOM` (Q337-341) -/

lemma cos_mul_sin' (a b : ℝ) : cos a * sin b = (sin (a + b) - sin (a - b)) / 2 := by
  rw [Real.sin_add, Real.sin_sub]; ring

/-- `∫₀^{2π} cos(n s) cos(m s) ds = π δ_nm` for positive integers. -/
lemma integral_cc {n m : ℕ} (hn : 0 < n) (hm : 0 < m) :
    ∫ s in (0:ℝ)..(2 * π), cos ((n:ℝ) * s) * cos ((m:ℝ) * s) = if n = m then π else 0 := by
  have e : (fun s : ℝ => cos ((n:ℝ) * s) * cos ((m:ℝ) * s)) = fun s =>
      (cos (((n - m : ℤ) : ℝ) * s) + cos (((n + m : ℤ) : ℝ) * s)) / 2 := by
    funext s; rw [cos_mul_cos']; push_cast; ring_nf
  rw [e, intervalIntegral.integral_div, intervalIntegral.integral_add, integral_cos_int_two_pi,
    integral_cos_int_two_pi]
  · have hq : ((n:ℤ) + m) ≠ 0 := by omega
    by_cases hnm : n = m
    · subst hnm; simp [hq]
    · have hp : ((n:ℤ) - m) ≠ 0 := by omega
      simp [hp, hq, hnm]
  · exact (continuous_cos.comp (continuous_const.mul continuous_id)).intervalIntegrable _ _
  · exact (continuous_cos.comp (continuous_const.mul continuous_id)).intervalIntegrable _ _

/-- `∫₀^{2π} sin(n s) sin(m s) ds = π δ_nm` for positive integers. -/
lemma integral_ss {n m : ℕ} (hn : 0 < n) (hm : 0 < m) :
    ∫ s in (0:ℝ)..(2 * π), sin ((n:ℝ) * s) * sin ((m:ℝ) * s) = if n = m then π else 0 := by
  have e : (fun s : ℝ => sin ((n:ℝ) * s) * sin ((m:ℝ) * s)) = fun s =>
      (cos (((n - m : ℤ) : ℝ) * s) - cos (((n + m : ℤ) : ℝ) * s)) / 2 := by
    funext s; rw [sin_mul_sin']; push_cast; ring_nf
  rw [e, intervalIntegral.integral_div, intervalIntegral.integral_sub, integral_cos_int_two_pi,
    integral_cos_int_two_pi]
  · have hq : ((n:ℤ) + m) ≠ 0 := by omega
    by_cases hnm : n = m
    · subst hnm; simp [hq]
    · have hp : ((n:ℤ) - m) ≠ 0 := by omega
      simp [hp, hq, hnm]
  · exact (continuous_cos.comp (continuous_const.mul continuous_id)).intervalIntegrable _ _
  · exact (continuous_cos.comp (continuous_const.mul continuous_id)).intervalIntegrable _ _

/-- `∫₀^{2π} cos(n s) sin(m s) ds = 0`. -/
lemma integral_cs (n m : ℕ) :
    ∫ s in (0:ℝ)..(2 * π), cos ((n:ℝ) * s) * sin ((m:ℝ) * s) = 0 := by
  have e : (fun s : ℝ => cos ((n:ℝ) * s) * sin ((m:ℝ) * s)) = fun s =>
      (sin (((n + m : ℤ) : ℝ) * s) - sin (((n - m : ℤ) : ℝ) * s)) / 2 := by
    funext s; rw [cos_mul_sin']; push_cast; ring_nf
  rw [e, intervalIntegral.integral_div, intervalIntegral.integral_sub, integral_sin_int_two_pi,
    integral_sin_int_two_pi]
  · ring
  · exact (continuous_sin.comp (continuous_const.mul continuous_id)).intervalIntegrable _ _
  · exact (continuous_sin.comp (continuous_const.mul continuous_id)).intervalIntegrable _ _

/-- The cycle integral of a bilinear combination of the four products. -/
lemma integral_four {n m : ℕ} (hn : 0 < n) (hm : 0 < m) (A B C D : ℝ) :
    ∫ s in (0:ℝ)..(2 * π), (A * (cos ((n:ℝ) * s) * cos ((m:ℝ) * s)) +
      B * (cos ((n:ℝ) * s) * sin ((m:ℝ) * s)) + C * (sin ((n:ℝ) * s) * cos ((m:ℝ) * s)) +
      D * (sin ((n:ℝ) * s) * sin ((m:ℝ) * s))) = if n = m then π * (A + D) else 0 := by
  have c1 : Continuous fun s : ℝ => A * (cos ((n:ℝ) * s) * cos ((m:ℝ) * s)) := by fun_prop
  have c2 : Continuous fun s : ℝ => B * (cos ((n:ℝ) * s) * sin ((m:ℝ) * s)) := by fun_prop
  have c3 : Continuous fun s : ℝ => C * (sin ((n:ℝ) * s) * cos ((m:ℝ) * s)) := by fun_prop
  have c4 : Continuous fun s : ℝ => D * (sin ((n:ℝ) * s) * sin ((m:ℝ) * s)) := by fun_prop
  have hsc : ∫ s in (0:ℝ)..(2 * π), sin ((n:ℝ) * s) * cos ((m:ℝ) * s) = 0 := by
    have := integral_cs m n
    rw [← this]; congr 1; funext s; ring
  rw [intervalIntegral.integral_add
      (f := fun s : ℝ => A * (cos ((n:ℝ) * s) * cos ((m:ℝ) * s)) +
        B * (cos ((n:ℝ) * s) * sin ((m:ℝ) * s)) + C * (sin ((n:ℝ) * s) * cos ((m:ℝ) * s)))
      (g := fun s : ℝ => D * (sin ((n:ℝ) * s) * sin ((m:ℝ) * s)))
      (((c1.add c2).add c3).intervalIntegrable _ _) (c4.intervalIntegrable _ _),
    intervalIntegral.integral_add
      (f := fun s : ℝ => A * (cos ((n:ℝ) * s) * cos ((m:ℝ) * s)) +
        B * (cos ((n:ℝ) * s) * sin ((m:ℝ) * s)))
      (g := fun s : ℝ => C * (sin ((n:ℝ) * s) * cos ((m:ℝ) * s)))
      ((c1.add c2).intervalIntegrable _ _) (c3.intervalIntegrable _ _),
    intervalIntegral.integral_add
      (f := fun s : ℝ => A * (cos ((n:ℝ) * s) * cos ((m:ℝ) * s)))
      (g := fun s : ℝ => B * (cos ((n:ℝ) * s) * sin ((m:ℝ) * s)))
      (c1.intervalIntegrable _ _) (c2.intervalIntegrable _ _),
    intervalIntegral.integral_const_mul, intervalIntegral.integral_const_mul,
    intervalIntegral.integral_const_mul, intervalIntegral.integral_const_mul,
    integral_cc hn hm, integral_cs, hsc, integral_ss hn hm]
  split_ifs <;> ring

/-- `ω_n = n π v / L`, the angular frequency of the `n`-th fixed-end mode (Q254). -/
noncomputable def om (v L : ℝ) (n : ℕ) : ℝ := n * π * v / L

/-- One component of the modal coordinate `X_n(τ) = a_n cos ω_nτ + d_n sin ω_nτ` (Q257). -/
noncomputable def Xc (a d : ℕ → ℝ) (v L : ℝ) (n : ℕ) (τ : ℝ) : ℝ :=
  a n * cos (om v L n * τ) + d n * sin (om v L n * τ)

/-- Its time derivative. -/
noncomputable def Vc (a d : ℕ → ℝ) (v L : ℝ) (n : ℕ) (τ : ℝ) : ℝ :=
  om v L n * (-(a n) * sin (om v L n * τ) + d n * cos (om v L n * τ))

lemma hasDerivAt_Xc (a d : ℕ → ℝ) (v L : ℝ) (n : ℕ) (τ : ℝ) :
    HasDerivAt (Xc a d v L n) (Vc a d v L n τ) τ := by
  have h1 := ((hasDerivAt_mul_left (om v L n) τ).cos).const_mul (a n)
  have h2 := ((hasDerivAt_mul_left (om v L n) τ).sin).const_mul (d n)
  unfold Xc Vc
  convert h1.add h2 using 1
  ring

/-- One component of the wave `u(τ, ξ) = Σ_{n∈S} f_n(ξ) X_n(τ)`, `f_n = sin(nπξ/L)` (Q257). -/
noncomputable def wave (S : Finset ℕ) (a d : ℕ → ℝ) (v L : ℝ) (τ ξ : ℝ) : ℝ :=
  ∑ n ∈ S, sin (n * π / L * ξ) * Xc a d v L n τ

/-- The same component of `u̇`. -/
noncomputable def waveDot (S : Finset ℕ) (a d : ℕ → ℝ) (v L : ℝ) (τ ξ : ℝ) : ℝ :=
  ∑ n ∈ S, sin (n * π / L * ξ) * Vc a d v L n τ

/-- `waveDot` is the time derivative of `wave`. -/
theorem hasDerivAt_wave (S : Finset ℕ) (a d : ℕ → ℝ) (v L τ ξ : ℝ) :
    HasDerivAt (fun t => wave S a d v L t ξ) (waveDot S a d v L τ ξ) τ := by
  unfold wave waveDot
  exact HasDerivAt.fun_sum fun n _ => (hasDerivAt_Xc a d v L n τ).const_mul _

/-- `Q.MOM`, Q337: `J[g_k](τ) = α ∫₀ᴸ g_k ε(u, u̇) dξ`, `g_k = cos(2kπξ/L)`,
`ε(x, y) = x₁y₂ − x₂y₁`. -/
noncomputable def weightedCirculation (S : Finset ℕ) (a₁ a₂ d₁ d₂ : ℕ → ℝ) (α v L : ℝ) (k : ℕ)
    (τ : ℝ) : ℝ :=
  α * ∫ ξ in (0:ℝ)..L, cos (2 * k * π * ξ / L) *
    (wave S a₁ d₁ v L τ ξ * waveDot S a₂ d₂ v L τ ξ - wave S a₂ d₂ v L τ ξ * waveDot S a₁ d₁ v L τ ξ)

/-- The average over one full fundamental period `2π/ω₁` of the free interval. -/
noncomputable def periodAverage (v L : ℝ) (F : ℝ → ℝ) : ℝ :=
  om v L 1 / (2 * π) * ∫ τ in (0:ℝ)..(2 * π / om v L 1), F τ

/-- `J_n = ε(X_n, P_n)` with `P_n = μ Ẋ_n`, `μ = αL/2` (Q262-263), at the clock reading `0`. -/
noncomputable def modalJ (a₁ a₂ d₁ d₂ : ℕ → ℝ) (α v L : ℝ) (n : ℕ) : ℝ :=
  α * L / 2 * (Xc a₁ d₁ v L n 0 * Vc a₂ d₂ v L n 0 - Xc a₂ d₂ v L n 0 * Vc a₁ d₁ v L n 0)

/-- The cross circulation `ε(X_n(τ), Ẋ_m(τ))` of two modes. -/
noncomputable def cross (a₁ a₂ d₁ d₂ : ℕ → ℝ) (v L : ℝ) (n m : ℕ) (τ : ℝ) : ℝ :=
  Xc a₁ d₁ v L n τ * Vc a₂ d₂ v L m τ - Xc a₂ d₂ v L n τ * Vc a₁ d₁ v L m τ

lemma cont_Xc (a d : ℕ → ℝ) (v L : ℝ) (n : ℕ) : Continuous (Xc a d v L n) := by
  unfold Xc; fun_prop

lemma cont_Vc (a d : ℕ → ℝ) (v L : ℝ) (n : ℕ) : Continuous (Vc a d v L n) := by
  unfold Vc; fun_prop

lemma cont_cross (a₁ a₂ d₁ d₂ : ℕ → ℝ) (v L : ℝ) (n m : ℕ) :
    Continuous (cross a₁ a₂ d₁ d₂ v L n m) := by
  unfold cross
  exact ((cont_Xc _ _ _ _ _).mul (cont_Vc _ _ _ _ _)).sub ((cont_Xc _ _ _ _ _).mul
    (cont_Vc _ _ _ _ _))

/-- Q337 "Distinct temporal frequencies are orthogonal. Within mode n, ε(X_n, Ẋ_n) = J_n/μ":
the period average of the cross circulation is `δ_nm ω_n (a₁d₂ − a₂d₁)_n`. -/
theorem periodAverage_cross {v L : ℝ} (hL : 0 < L) (hv : 0 < v) (a₁ a₂ d₁ d₂ : ℕ → ℝ)
    {n m : ℕ} (hn : 0 < n) (hm : 0 < m) :
    periodAverage v L (cross a₁ a₂ d₁ d₂ v L n m) =
      if n = m then om v L n * (a₁ n * d₂ n - a₂ n * d₁ n) else 0 := by
  have hω1 : 0 < om v L 1 := by unfold om; positivity
  have hω : ∀ j : ℕ, om v L j = j * om v L 1 := fun j => by unfold om; ring
  set A := a₁ n * d₂ m - a₂ n * d₁ m
  set B := a₂ n * a₁ m - a₁ n * a₂ m
  set C := d₁ n * d₂ m - d₂ n * d₁ m
  set D := d₂ n * a₁ m - d₁ n * a₂ m
  have hpt : ∀ τ, cross a₁ a₂ d₁ d₂ v L n m τ = om v L m *
      (fun s => A * (cos ((n:ℝ) * s) * cos ((m:ℝ) * s)) +
        B * (cos ((n:ℝ) * s) * sin ((m:ℝ) * s)) + C * (sin ((n:ℝ) * s) * cos ((m:ℝ) * s)) +
        D * (sin ((n:ℝ) * s) * sin ((m:ℝ) * s))) (om v L 1 * τ) := by
    intro τ
    unfold cross Xc Vc
    rw [hω n, hω m]
    simp only [A, B, C, D]
    rw [show (n:ℝ) * om v L 1 * τ = n * (om v L 1 * τ) by ring,
      show (m:ℝ) * om v L 1 * τ = m * (om v L 1 * τ) by ring]
    ring
  unfold periodAverage
  simp_rw [hpt]
  have hsub := intervalIntegral.integral_comp_mul_left (a := 0) (b := 2 * π / om v L 1)
    (fun s => A * (cos ((n:ℝ) * s) * cos ((m:ℝ) * s)) +
      B * (cos ((n:ℝ) * s) * sin ((m:ℝ) * s)) + C * (sin ((n:ℝ) * s) * cos ((m:ℝ) * s)) +
      D * (sin ((n:ℝ) * s) * sin ((m:ℝ) * s))) hω1.ne'
  beta_reduce at hsub
  rw [intervalIntegral.integral_const_mul, hsub, smul_eq_mul, mul_zero,
    show om v L 1 * (2 * π / om v L 1) = 2 * π by field_simp, integral_four hn hm]
  by_cases hnm : n = m
  · subst hnm
    rw [ite_eq_left rfl, ite_eq_left rfl]
    simp only [A, D]
    field_simp
    ring
  · rw [ite_eq_right hnm, ite_eq_right hnm]; ring

/-- Q337: the antisymmetric product of the two components of a finite superposition is the double
sum of mode-pair cross circulations. -/
lemma circulation_expand (S : Finset ℕ) (a₁ a₂ d₁ d₂ : ℕ → ℝ) (v L τ ξ : ℝ) :
    wave S a₁ d₁ v L τ ξ * waveDot S a₂ d₂ v L τ ξ - wave S a₂ d₂ v L τ ξ * waveDot S a₁ d₁ v L τ ξ =
      ∑ n ∈ S, ∑ m ∈ S, (sin (n * π / L * ξ) * sin (m * π / L * ξ)) *
        cross a₁ a₂ d₁ d₂ v L n m τ := by
  unfold wave waveDot cross
  rw [Finset.sum_mul_sum, Finset.sum_mul_sum, ← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl; intro n _
  rw [← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl; intro m _
  ring

/-- `Q.MOM`, Q337-341 (finite superposition): for every `k ≥ 1` the full-period average of the
signed cosine moment is `⟨J[g_k]⟩ = −J_k/2`, where `J_k` is the modal circulation of the `k`-th
mode (zero if that mode is absent). -/
theorem signed_cosine_readout {α v L : ℝ} (hL : 0 < L) (hv : 0 < v) (S : Finset ℕ)
    (hS : ∀ n ∈ S, 0 < n) (a₁ a₂ d₁ d₂ : ℕ → ℝ) {k : ℕ} (hk : 0 < k) :
    periodAverage v L (weightedCirculation S a₁ a₂ d₁ d₂ α v L k) =
      -(if k ∈ S then modalJ a₁ a₂ d₁ d₂ α v L k else 0) / 2 := by
  obtain ⟨c, hc⟩ : ∃ c : ℕ → ℕ → ℝ, c = fun n m : ℕ => ∫ ξ in (0:ℝ)..L,
      cos (2 * k * π * ξ / L) * (sin ((n:ℝ) * π / L * ξ) * sin ((m:ℝ) * π / L * ξ)) := ⟨_, rfl⟩
  -- Step A: the spatial integral for each clock reading
  have hsp : ∀ τ, weightedCirculation S a₁ a₂ d₁ d₂ α v L k τ =
      α * ∑ n ∈ S, ∑ m ∈ S, cross a₁ a₂ d₁ d₂ v L n m τ * c n m := by
    intro τ
    unfold weightedCirculation
    congr 1
    have hct : ∀ n m : ℕ, Continuous fun ξ : ℝ => cross a₁ a₂ d₁ d₂ v L n m τ *
        (cos (2 * k * π * ξ / L) * (sin (n * π / L * ξ) * sin (m * π / L * ξ))) :=
      fun n m => by fun_prop
    calc ∫ ξ in (0:ℝ)..L, cos (2 * k * π * ξ / L) * (wave S a₁ d₁ v L τ ξ *
          waveDot S a₂ d₂ v L τ ξ - wave S a₂ d₂ v L τ ξ * waveDot S a₁ d₁ v L τ ξ)
        = ∫ ξ in (0:ℝ)..L, ∑ n ∈ S, ∑ m ∈ S, cross a₁ a₂ d₁ d₂ v L n m τ *
            (cos (2 * k * π * ξ / L) * (sin (n * π / L * ξ) * sin (m * π / L * ξ))) := by
          apply intervalIntegral.integral_congr
          intro ξ _
          simp only
          rw [circulation_expand, Finset.mul_sum]
          apply Finset.sum_congr rfl; intro n _
          rw [Finset.mul_sum]
          apply Finset.sum_congr rfl; intro m _
          ring
      _ = ∑ n ∈ S, ∑ m ∈ S, ∫ ξ in (0:ℝ)..L, cross a₁ a₂ d₁ d₂ v L n m τ *
            (cos (2 * k * π * ξ / L) * (sin (n * π / L * ξ) * sin (m * π / L * ξ))) := by
          rw [intervalIntegral.integral_finsetSum (fun n _ =>
            (continuous_finsetSum S fun m _ => hct n m).intervalIntegrable _ _)]
          apply Finset.sum_congr rfl; intro n _
          exact intervalIntegral.integral_finsetSum (fun m _ => (hct n m).intervalIntegrable _ _)
      _ = ∑ n ∈ S, ∑ m ∈ S, cross a₁ a₂ d₁ d₂ v L n m τ * c n m := by
          apply Finset.sum_congr rfl; intro n _
          apply Finset.sum_congr rfl; intro m _
          rw [intervalIntegral.integral_const_mul, hc]
  -- Step B: the period average of the double sum
  have hcc : ∀ n m, Continuous fun τ => cross a₁ a₂ d₁ d₂ v L n m τ * c n m :=
    fun n m => (cont_cross _ _ _ _ _ _ n m).mul continuous_const
  have hin : ∀ n, ∫ τ in (0:ℝ)..(2 * π / om v L 1), ∑ m ∈ S, cross a₁ a₂ d₁ d₂ v L n m τ * c n m
      = ∑ m ∈ S, ∫ τ in (0:ℝ)..(2 * π / om v L 1), cross a₁ a₂ d₁ d₂ v L n m τ * c n m :=
    fun n => intervalIntegral.integral_finsetSum (fun m _ => (hcc n m).intervalIntegrable _ _)
  have hB : periodAverage v L (weightedCirculation S a₁ a₂ d₁ d₂ α v L k) =
      α * ∑ n ∈ S, ∑ m ∈ S, periodAverage v L (cross a₁ a₂ d₁ d₂ v L n m) * c n m := by
    unfold periodAverage
    simp_rw [hsp]
    rw [intervalIntegral.integral_const_mul, intervalIntegral.integral_finsetSum (fun n _ =>
      (continuous_finsetSum S fun m _ => hcc n m).intervalIntegrable _ _)]
    simp_rw [hin, intervalIntegral.integral_mul_const]
    simp_rw [Finset.mul_sum]
    apply Finset.sum_congr rfl; intro n _
    apply Finset.sum_congr rfl; intro m _
    ring
  -- Step C: only the diagonal survives
  have hC : ∀ n ∈ S, ∑ m ∈ S, periodAverage v L (cross a₁ a₂ d₁ d₂ v L n m) * c n m =
      om v L n * (a₁ n * d₂ n - a₂ n * d₁ n) * c n n := by
    intro n hn
    rw [Finset.sum_eq_single n]
    · rw [periodAverage_cross hL hv _ _ _ _ (hS n hn) (hS n hn), ite_eq_left rfl]
    · intro m hm hmn
      rw [periodAverage_cross hL hv _ _ _ _ (hS n hn) (hS m hm), ite_eq_right (Ne.symm hmn)]
      ring
    · intro h; exact absurd hn h
  have hcnn : ∀ n ∈ S, om v L n * (a₁ n * d₂ n - a₂ n * d₁ n) * c n n =
      om v L n * (a₁ n * d₂ n - a₂ n * d₁ n) * (if k = n then -(L / 4) else 0) := by
    intro n hn
    congr 1
    rw [hc]
    beta_reduce
    have hm2 : ∀ ξ : ℝ, sin (n * π / L * ξ) * sin (n * π / L * ξ) = sin (n * π / L * ξ) ^ 2 :=
      fun ξ => by ring
    simp_rw [hm2]
    exact cosine_moment_integral hL hk (hS n hn)
  rw [hB, Finset.sum_congr rfl hC, Finset.sum_congr rfl hcnn]
  -- Step D: the sum collapses at `k`
  simp_rw [mul_ite, mul_zero]
  rw [Finset.sum_ite_eq]
  unfold modalJ Xc Vc
  simp only [mul_zero, cos_zero, sin_zero]
  split_ifs <;> ring

end Patterns.Analysis.Spectra

/-! ## Axiom audit -/

#print axioms Patterns.Analysis.Spectra.harmonic_classification
#print axioms Patterns.Analysis.Spectra.harmonic_deriv
#print axioms Patterns.Analysis.Spectra.eigen_integral_identity
#print axioms Patterns.Analysis.Spectra.dirichlet_spectrum
#print axioms Patterns.Analysis.Spectra.periodic_spectrum
#print axioms Patterns.Analysis.Spectra.twisted_spectrum
#print axioms Patterns.Analysis.Spectra.sine_mode_props
#print axioms Patterns.Analysis.Spectra.sine_orthogonality
#print axioms Patterns.Analysis.Spectra.sine_derivative_orthogonality
#print axioms Patterns.Analysis.Spectra.flavour_modes_orthonormal
#print axioms Patterns.Analysis.Spectra.profile_overlap
#print axioms Patterns.Analysis.Spectra.profile_normalization
#print axioms Patterns.Analysis.Spectra.profiles_orthogonal
#print axioms Patterns.Analysis.Spectra.cosine_moment_integral
#print axioms Patterns.Analysis.Spectra.flavour_multiplication
#print axioms Patterns.Analysis.Spectra.flavour_multiplication_matrix
#print axioms Patterns.Analysis.Spectra.hasDerivAt_wave
#print axioms Patterns.Analysis.Spectra.periodAverage_cross
#print axioms Patterns.Analysis.Spectra.circulation_expand
#print axioms Patterns.Analysis.Spectra.signed_cosine_readout
-- END C:/physics/user/lean/patterns/Patterns/Analysis/Spectra.lean
end

section
-- BEGIN C:/physics/user/lean/patterns/Pilot/P/Lemmas.lean

/-!
# Pilot.P.Lemmas: three general lemmas for constants that are fixed or not yet fixed

Plain mathematics (kind M), proved once, so that a program can generate the theorem for each
constant. The unknowns are a point `θ : ι → ℝ` (for the physical constants, the logarithms of the
27 constants, the columns of `Patterns.Finite.Ranks.PhysicalScale`); an observable of the
log-linear kind is a rational row `r : ι → ℚ`, with value `dot r θ = ∑ y, r y * θ y` (the
logarithmic derivatives of `Patterns.Finite.Ranks.historical` are such rows).

* `dot_add_of_qdot_zero`: moving `θ` by a rational vector `k` orthogonal to a row leaves that
  observable unchanged (used for "not yet fixed": a partner that fits the same observations).
* `coord_fixed_of_combination`: if the unit vector of `x` is a rational combination of rows, two
  points that agree on those rows agree on `x` (used for "this observation fixes it").
* `row_needed`: if `k` is orthogonal to every row but one and not to that one, two points that
  agree on all the other rows can still differ on the remaining one (used for "no observation in
  the list can be dropped").
-/

namespace Pilot.Lin

open Finset

variable {ι : Type*} [Fintype ι]

/-- The value at `θ` of the log-linear observable with row `r`. -/
noncomputable def dot (r : ι → ℚ) (θ : ι → ℝ) : ℝ := ∑ y, (r y : ℝ) * θ y

/-- The same sum over the rationals, for rational vectors (decidable by computation). -/
def qdot (r k : ι → ℚ) : ℚ := ∑ y, r y * k y

/-- A rational vector seen as a real point. -/
def toReal (k : ι → ℚ) : ι → ℝ := fun y => (k y : ℝ)

theorem dot_toReal (r k : ι → ℚ) : dot r (toReal k) = (qdot r k : ℝ) := by
  simp [dot, qdot, toReal]

theorem dot_add (r : ι → ℚ) (θ k : ι → ℝ) : dot r (θ + k) = dot r θ + dot r k := by
  simp [dot, mul_add, sum_add_distrib]

/-- Lemma 1. A rational vector orthogonal to a row moves no value of that observable. -/
theorem dot_add_of_qdot_zero (r k : ι → ℚ) (h : qdot r k = 0) (θ : ι → ℝ) :
    dot r (θ + toReal k) = dot r θ := by
  rw [dot_add, dot_toReal, h, Rat.cast_zero, add_zero]

omit [Fintype ι] in
/-- The coordinate `x` of the shifted point. -/
theorem add_toReal_apply (θ : ι → ℝ) (k : ι → ℚ) (x : ι) : (θ + toReal k) x = θ x + (k x : ℝ) := rfl

omit [Fintype ι] in
/-- A shift with a nonzero coordinate changes that coordinate. -/
theorem add_toReal_ne (θ : ι → ℝ) (k : ι → ℚ) (x : ι) (hx : k x ≠ 0) : (θ + toReal k) x ≠ θ x := by
  rw [add_toReal_apply]
  intro h
  have : ((k x : ℚ) : ℝ) = 0 := by linarith
  exact hx (by exact_mod_cast this)

/-- The coordinate `x` as a combination of rows, when its unit vector is that combination. -/
theorem coord_eq_combination [DecidableEq ι] {κ : Type*} [Fintype κ] (rows : κ → ι → ℚ) (w : κ → ℚ)
    (x : ι) (hw : ∀ y, ∑ a, w a * rows a y = if y = x then 1 else 0) (θ : ι → ℝ) :
    θ x = ∑ a, (w a : ℝ) * dot (rows a) θ := by
  have hR : ∀ y, (∑ a, (w a : ℝ) * (rows a y : ℝ)) = if y = x then (1 : ℝ) else 0 := by
    intro y
    have h := congrArg (fun q : ℚ => (q : ℝ)) (hw y)
    simp only [Rat.cast_sum, Rat.cast_mul] at h
    rw [h]
    split_ifs <;> simp
  calc θ x = ∑ y, (if y = x then (1 : ℝ) else 0) * θ y := by simp
    _ = ∑ y, (∑ a, (w a : ℝ) * (rows a y : ℝ)) * θ y := by simp_rw [hR]
    _ = ∑ a, (w a : ℝ) * dot (rows a) θ := by
        simp only [dot, sum_mul, mul_sum]
        rw [sum_comm]
        refine sum_congr rfl (fun a _ => sum_congr rfl (fun y _ => ?_))
        ring

/-- Lemma 2. If the unit vector of `x` is a combination of rows, two points that agree on every
row with a nonzero weight agree on `x`. -/
theorem coord_fixed_of_combination [DecidableEq ι] {κ : Type*} [Fintype κ] (rows : κ → ι → ℚ)
    (w : κ → ℚ) (x : ι) (hw : ∀ y, ∑ a, w a * rows a y = if y = x then 1 else 0) (θ θ' : ι → ℝ)
    (hag : ∀ a, w a ≠ 0 → dot (rows a) θ = dot (rows a) θ') : θ x = θ' x := by
  rw [coord_eq_combination rows w x hw θ, coord_eq_combination rows w x hw θ']
  refine sum_congr rfl (fun a _ => ?_)
  by_cases h : w a = 0
  · simp [h]
  · rw [hag a h]

/-- Lemma 3. If `k` is orthogonal to every row except `j` and not to row `j`, the shifted point
agrees with `θ` on every other row and differs on row `j`. -/
theorem row_needed {κ : Type*} (rows : κ → ι → ℚ) (j : κ) (k : ι → ℚ)
    (horth : ∀ a, a ≠ j → qdot (rows a) k = 0) (hj : qdot (rows j) k ≠ 0) (θ : ι → ℝ) :
    (∀ a, a ≠ j → dot (rows a) (θ + toReal k) = dot (rows a) θ) ∧
      dot (rows j) (θ + toReal k) ≠ dot (rows j) θ := by
  refine ⟨fun a ha => dot_add_of_qdot_zero _ _ (horth a ha) θ, ?_⟩
  rw [dot_add, dot_toReal]
  intro h
  have : ((qdot (rows j) k : ℚ) : ℝ) = 0 := by linarith
  exact hj (by exact_mod_cast this)

/-- The value of a row at a rational combination of rational vectors. -/
theorem dot_lincomb {κ : Type*} [Fintype κ] (r : ι → ℚ) (c : κ → ℝ) (u : κ → ι → ℚ) :
    dot r (fun y => ∑ j, c j * (u j y : ℝ)) = ∑ j, c j * (qdot r (u j) : ℝ) := by
  simp only [dot, qdot, Rat.cast_sum, Rat.cast_mul, mul_sum]
  rw [sum_comm]
  refine sum_congr rfl (fun j _ => sum_congr rfl (fun y _ => ?_))
  ring

/-- Lemma 4 (non-vacuity). If dual vectors exist for the anchors on file and the constraints
(each dual vector meets its own row with 1 and every other row with 0), then for EVERY observed
value `v` and every bound `b` some point fits: the predicate "fits all observed data" is never
empty, so a statement about every fitting point is not empty either. -/
theorem exists_fit {κ μ : Type*} [Fintype κ] [Fintype μ] [DecidableEq κ] [DecidableEq μ]
    (row : κ → ι → ℚ) (onFile : κ → Bool) (conRow : μ → ι → ℚ) (U : κ → ι → ℚ) (W : μ → ι → ℚ)
    (h1 : ∀ o, onFile o = true → ∀ o', qdot (row o) (U o') = if o' = o then 1 else 0)
    (h2 : ∀ o, onFile o = true → ∀ c, qdot (row o) (W c) = 0)
    (h3 : ∀ c o', qdot (conRow c) (U o') = 0)
    (h4 : ∀ c c', qdot (conRow c) (W c') = if c' = c then 1 else 0)
    (v : κ → ℝ) (b : μ → ℝ) :
    ∃ θ : ι → ℝ, (∀ o, onFile o = true → dot (row o) θ = v o) ∧ (∀ c, dot (conRow c) θ ≤ b c) := by
  refine ⟨(fun y => ∑ o', v o' * (U o' y : ℝ)) + (fun y => ∑ c', b c' * (W c' y : ℝ)), ?_, ?_⟩
  · intro o ho
    rw [dot_add, dot_lincomb, dot_lincomb]
    simp only [h1 o ho, h2 o ho]
    simp [apply_ite (fun q : ℚ => (q : ℝ))]
  · intro c
    rw [dot_add, dot_lincomb, dot_lincomb]
    simp only [h3 c, h4 c]
    simp [apply_ite (fun q : ℚ => (q : ℝ))]

end Pilot.Lin

/-! Every theorem rests on the standard foundations only. -/
#print axioms Pilot.Lin.exists_fit
#print axioms Pilot.Lin.dot_add_of_qdot_zero
#print axioms Pilot.Lin.add_toReal_ne
#print axioms Pilot.Lin.coord_fixed_of_combination
#print axioms Pilot.Lin.row_needed
-- END C:/physics/user/lean/patterns/Pilot/P/Lemmas.lean
end

section
-- BEGIN corrected_SpaceChargeMath.lean

/-!
# Pure mathematics for the cards c4 and c5 of `space-charge`

Frozen statements of pure mathematics for the cards c4 and c5 of `docs\space-charge\SPEC.md`
(the controlling session, 4 December 2026). The four statements below are unchanged from the
frozen file `docs\space-charge\freeze\SpaceChargeMath.lean`; their sha256 hashes are the rows of
`plan\FROZEN.json`. No physical word is in them: the physics statements that apply them are in
`Patterns.Spaces.Common` (cards c4 and c5), each docstring naming the theorem it applies.

Certified: `tools\verify_codex_lean.py` passes on this file against the frozen file (no proof left
open, no axiom declaration, no decision by compiled code); `#print axioms` below shows
`propext`, `Classical.choice`, `Quot.sound` only.
-/

open Matrix

namespace PureMath

/-- c4's mathematics: a function continuous on a preconnected set, whose every value there is a
whole multiple of one nonzero number, takes one value on the whole set. -/
theorem eq_of_isPreconnected_of_mem_zmultiples {X : Type*} [TopologicalSpace X] {S : Set X}
    (hS : IsPreconnected S) {s : ℝ} (hs : s ≠ 0) {J : X → ℝ} (hJ : ContinuousOn J S)
    (hwhole : ∀ x ∈ S, ∃ n : ℤ, J x = (n : ℝ) * s) :
    ∀ x ∈ S, ∀ y ∈ S, J x = J y := by
  have hm : Set.MapsTo (fun x => J x / s) S (Set.range ((↑) : ℤ → ℝ)) := by
    intro x hx
    obtain ⟨n, hn⟩ := hwhole x hx
    exact ⟨n, by simp only [hn, mul_div_cancel_right₀ _ hs]⟩
  intro x hx y hy
  apply (div_left_inj₀ hs).mp
  exact hS.constant_of_mapsTo Int.isClosedEmbedding_coe_real.isInducing.isDiscrete_range
    (hJ.div_const s) hm hx hy

/-- c5's mathematics, first half: if the i-th unit vector is a combination of some rows, two
vectors that agree on those rows agree in their i-th coordinate. Any commutative ring. -/
theorem coord_eq_of_sum_rows {R : Type*} [CommRing R] {ι n : Type*} [Fintype n] [DecidableEq n]
    (A : Finset ι) (r : ι → n → R) (w : ι → R) (i : n)
    (hw : ∑ a ∈ A, w a • r a = Pi.single i 1) (θ θ' : n → R)
    (hagree : ∀ a ∈ A, dotProduct (r a) θ = dotProduct (r a) θ') :
    θ i = θ' i := by
  have hsum (u : n → R) : u i = ∑ a ∈ A, w a • dotProduct (r a) u := by
    calc
      u i = dotProduct (Pi.single i 1) u := (single_one_dotProduct i u).symm
      _ = _ := by simp only [← hw, sum_dotProduct, smul_dotProduct]
  rw [hsum θ, hsum θ']
  exact Finset.sum_congr rfl fun a ha => congrArg (w a • ·) (hagree a ha)

/-- c5's mathematics, second half: if a vector is orthogonal to every row of a set and has a
nonzero i-th coordinate, then for every vector there is another that agrees with it on all those
rows and differs from it in the i-th coordinate. Any commutative ring. -/
theorem exists_agree_ne_of_dual {R : Type*} [CommRing R] {ι n : Type*} [Fintype n]
    (A : Set ι) (r : ι → n → R) (v : n → R) (hv : ∀ a ∈ A, dotProduct (r a) v = 0)
    (i : n) (hvi : v i ≠ 0) (θ : n → R) :
    ∃ θ' : n → R, (∀ a ∈ A, dotProduct (r a) θ' = dotProduct (r a) θ) ∧ θ' i ≠ θ i := by
  refine ⟨θ + v, ?_, ?_⟩
  · intro a ha
    rw [dotProduct_add, hv a ha, add_zero]
  · exact add_ne_left.mpr hvi

/-- c5's mathematics, both halves at once over a field: agreement on a set of rows fixes the i-th
coordinate exactly when the i-th unit vector lies in the span of those rows. -/
theorem coord_fixed_iff_mem_span {K : Type*} [Field K] {ι n : Type*} [Fintype n] [DecidableEq n]
    (A : Set ι) (r : ι → n → K) (i : n) :
    (∀ θ θ' : n → K, (∀ a ∈ A, dotProduct (r a) θ = dotProduct (r a) θ') → θ i = θ' i) ↔
      Pi.single i (1 : K) ∈ Submodule.span K (r '' A) := by
  constructor
  · intro hfix
    apply (Subspace.forall_mem_dualAnnihilator_apply_eq_zero_iff _ _).mp
    intro f hf
    obtain ⟨v, rfl⟩ := (dotProductEquiv K n).surjective f
    have hv (a : ι) (ha : a ∈ A) : dotProduct (r a) v = 0 := by
      rw [dotProduct_comm]
      exact (Submodule.mem_dualAnnihilator _).mp hf _ (Submodule.subset_span ⟨a, ha, rfl⟩)
    rw [dotProductEquiv_apply_apply, dotProduct_single_one]
    exact hfix v 0 fun a ha => (hv a ha).trans (dotProduct_zero _).symm
  · intro hmem θ θ' hagree
    have hrows : Set.EqOn (dotProductEquiv K n θ) (dotProductEquiv K n θ') (r '' A) := by
      rintro _ ⟨a, ha, rfl⟩
      simpa only [dotProductEquiv_apply_apply, dotProduct_comm (r a)] using hagree a ha
    simpa only [dotProductEquiv_apply_apply, dotProduct_single_one] using
      LinearMap.eqOn_span hrows hmem

end PureMath

#print axioms PureMath.eq_of_isPreconnected_of_mem_zmultiples
#print axioms PureMath.coord_eq_of_sum_rows
#print axioms PureMath.exists_agree_ne_of_dual
#print axioms PureMath.coord_fixed_iff_mem_span
-- END corrected_SpaceChargeMath.lean
end

section
-- BEGIN corrected_Common.lean

/-!
# Statements for every internal space: a whole turning does not change continuously (card c4);
# which constants a set of observations fixes (card c5)

Cards c4 and c5 of `docs\space-charge\SPEC.md` (list (c)). Each theorem below is a physics reading
of one theorem of pure mathematics in `Patterns.Math.SpaceChargeMath` (frozen statements, proved
and checked); its docstring names the theorem it applies. Card c4 is the same proof as card C4 of
`docs\attr-standing-waves\SPEC.md`: one proof for every internal space.

Every statement is GENERAL: no number, no chosen space, no chosen observation, no place singled
out. The physical premises are not inside the statements: each enters as a named hypothesis whose
label is given in the docstring (DERIVED, OBSERVED, EXPLANATION, HINT, IMPORT, UNTRACED, AXIOM,
DEFINITION). None of the statements tests any of Einstein's objects (his test, his one fixed
number, a solution of his equations).
-/

namespace Patterns.Spaces

open Matrix

/-- **Card c4, `turning_const_of_whole`** (`docs\space-charge\SPEC.md`, points 2.8 and 3.8, the
characteristic Q1d; the same statement is card C4 of `docs\attr-standing-waves\SPEC.md`).

In words: on any internal space, a turning `J` that is a whole number of steps `s` at every reading
of a preconnected set `S` of readings (for example an interval of clock readings between two
collapses), and that changes continuously over `S`, has one value on all of `S`. A whole turning
cannot change continuously: if it changes at all, it does not change continuously.

Applies `PureMath.eq_of_isPreconnected_of_mem_zmultiples` (`Patterns.Math.SpaceChargeMath`), with
its `s ≠ 0` from `0 < s`.

Hypotheses and their labels:
* `hS`: the readings form a preconnected set: mathematics (an interval of the clock readings of a
  space is one).
* `hs : 0 < s`: the step of the turning is positive. On the standing-wave axiom the step is the unit
  s fixed by Planck's action, one unit for every space (AXIOM, `AXIOM_STANDING_WAVES_v0.5.md`; the
  anchor AN-1). Here every positive `s`.
* `hJ`: the turning changes continuously over `S`: the hypothesis under test (the statement says
  what follows if it holds). Its label: on K_Q, DERIVED on the Form (P1 to P4 and P6, UNTRACED,
  selected): between collapses the turning is the same at every reading (the SPEC, 3.3; cards A.15,
  A.17); on the six other spaces, whose Forms are prose only (GEO-X-15), not yet written.
* `hwhole`: at every reading of `S` the turning is a whole number of steps: on the standing-wave
  axiom, for a wave that makes its own trips round the turn of its space (AXIOM; the domain of the
  axiom, D-SPACE or D-JOINT, is TRIP-DOMAIN, not yet understood: EP-12).

The premise of established physics it touches: that a charge keeps its value by a law of
conservation of its own (a continuity equation). Here, with whole steps from the standing-wave axiom
(AXIOM), a whole turning that changes continuously keeps its value by mathematics alone; no law of
conservation is added.

Class: GENERAL (every internal space, every topological space of readings, every preconnected set
of readings, every positive step, every turning). Gate: G3 passes the number test (no number);
G4 no place singled out. Einstein's objects: none tested. -/
theorem turning_const_of_whole {X : Type*} [TopologicalSpace X] {S : Set X}
    (hS : IsPreconnected S) {s : ℝ} (hs : 0 < s) {J : X → ℝ} (hJ : ContinuousOn J S)
    (hwhole : ∀ x ∈ S, ∃ n : ℤ, J x = (n : ℝ) * s) :
    ∀ x ∈ S, ∀ y ∈ S, J x = J y :=
  PureMath.eq_of_isPreconnected_of_mem_zmultiples hS hs.ne' hJ hwhole

/-- **Card c5, first half, `fixed_of_rowspan`** (`docs\space-charge\SPEC.md`, points 2.11 and
3.11).

In words: let the constants of the spaces be the coordinates of `θ` (their logarithms, indexed by
`n`), and let each observation `a` read the value `r a ⬝ᵥ θ` (its logarithm is a combination of the
constants' logarithms with the exponents `r a`). If the unit vector of the constant `i` is a
combination `∑ a ∈ A, w a • r a` of the rows of a finite set `A` of observations, then any two
values of the constants that give every observation of `A` the same reading give the constant `i`
the same value: the observations of `A` fix the constant `i`.

Applies `PureMath.coord_eq_of_sum_rows` (`Patterns.Math.SpaceChargeMath`) over the real numbers.
The exact criterion over a field (the constant `i` is fixed by the rows of `A` exactly when its unit
vector lies in their span) is `PureMath.coord_fixed_iff_mem_span`, in the same file.

Hypotheses and their labels:
* the rows `r`: the exponents with which each observation depends on the constants. For the
  observations on file they are the rows of the table `Pilot.P.Constants.row`, whose physics is
  labelled at 3.11 of the SPEC (the instrument readings CU-P01/P12 OBSERVED; L5, L6, L8 IMPORT;
  the step relation UNTRACED). Here every family of rows.
* `hw`: the weights `w` combine the rows of `A` into the unit vector of `i`: mathematics, checked
  on the rows (for the rows on file, by computation).
* `hagree`: the two values of the constants agree on every observation of `A`: the hypothesis that
  both meet the observations.

Class: GENERAL (every set of constants, every finite set of observations, every family of rows,
every constant). Gate: G3 passes the number test; G4 no place singled out. G2, the search: the
library's earlier form is `Pilot.Lin.coord_fixed_of_combination` (`Pilot.P.Lemmas`, Lemma 2:
rational rows and weights, every observation of a finite type, agreement on the rows with a nonzero
weight), an instance of this statement with `A` the observations of nonzero weight; the cards A.116
to A.120 of the electric article call it (A.116: the voltage row fixes `κ_Q`), so each is an
instance of this statement through it. The cards A.121 to A.123 are of another form (see
`needed_of_dual`). Einstein's objects: none tested. -/
theorem fixed_of_rowspan {ι n : Type*} [Fintype n] [DecidableEq n]
    (A : Finset ι) (r : ι → n → ℝ) (w : ι → ℝ) (i : n)
    (hw : ∑ a ∈ A, w a • r a = Pi.single i 1) (θ θ' : n → ℝ)
    (hagree : ∀ a ∈ A, r a ⬝ᵥ θ = r a ⬝ᵥ θ') :
    θ i = θ' i :=
  PureMath.coord_eq_of_sum_rows A r w i hw θ θ' hagree

/-- **Card c5, second half, `needed_of_dual`** (`docs\space-charge\SPEC.md`, points 2.11 and
3.11).

In words: with the constants and the rows as in `fixed_of_rowspan`, if a vector `v` gives zero on
every row of a set `A` of observations and is not zero at the constant `i`, then for every value
`θ` of the constants there is another, `θ'`, that gives every observation of `A` the same reading
and gives the constant `i` a different value: the observations of `A` do not fix the constant `i`.
So when `A` is every observation but one, and all of them together fix `i`, that one observation
cannot be dropped.

Applies `PureMath.exists_agree_ne_of_dual` (`Patterns.Math.SpaceChargeMath`) over the real numbers.

Hypotheses and their labels:
* the rows `r`: as in `fixed_of_rowspan`.
* `hv`: `v` gives zero on every row of `A`: mathematics, checked on the rows.
* `hvi`: `v` is not zero at the constant `i`: mathematics, checked on the rows.

Class: GENERAL (every set of constants, every set of observations, finite or not, every family of
rows, every constant, every value of the constants). Gate: G3 passes the number test; G4 no place
singled out. Its common case is the step that the cards A.113 to A.115 of the electric article do
(`L_Q`, `v_Q`, `α_Q` not fixed by the observations on file) through `Pilot.P.Constants.fits_shift`
(on `Pilot.Lin.dot_add_of_qdot_zero`) and `Pilot.Lin.add_toReal_ne`, the library's earlier form of
this statement with a rational vector `v` (G2, the search), with the rows of the
constraints on file among the rows of `A` (a value of the constants that keeps every such row's
reading keeps every bound on it). The cards A.121 to A.123 state a different form (a partner that
agrees on every other observation and differs on the dropped observation's own reading): that is
the lemma `Pilot.Lin.row_needed`, not this statement. Einstein's objects: none tested. -/
theorem needed_of_dual {ι n : Type*} [Fintype n]
    (A : Set ι) (r : ι → n → ℝ) (v : n → ℝ) (hv : ∀ a ∈ A, r a ⬝ᵥ v = 0)
    (i : n) (hvi : v i ≠ 0) (θ : n → ℝ) :
    ∃ θ' : n → ℝ, (∀ a ∈ A, r a ⬝ᵥ θ' = r a ⬝ᵥ θ) ∧ θ' i ≠ θ i :=
  PureMath.exists_agree_ne_of_dual A r v hv i hvi θ

end Patterns.Spaces

#print axioms Patterns.Spaces.turning_const_of_whole
#print axioms Patterns.Spaces.fixed_of_rowspan
#print axioms Patterns.Spaces.needed_of_dual
-- END corrected_Common.lean
end

section
-- BEGIN corrected_Charge.lean

/-!
# The electric charge space K_Q: the mirror (card c3), the clock change (card c1), and the
# selection of the Form (card c2), each over every wave of the space

Cards c3, c1 and c2 of `docs\space-charge\SPEC.md` (list (c)), in the general case: every modal
wave of the electric Form (`Patterns.Analysis.Electric.ModalState`, at every value of its
constants), every map of the value plane that meets the stated conditions, every clock rate, every
spectrum. The physical premises are not inside the statements: each enters as a named hypothesis
or is named in the docstring with its label (DERIVED, OBSERVED, EXPLANATION, HINT, IMPORT,
UNTRACED, AXIOM, DEFINITION).

The carrier is the modal data of the electric wave at one reading of its clock `τ_Q`: for each mode
`n ≥ 1` a displacement `X n` and a velocity `V n` in the value plane, with summable modal energy
(`ModalState`). That these modal sums equal the integrals over the line `[0, L_Q]` is card A.12 of
the electric article for `C¹` data; for every wave of finite energy it is the gap
`W.TRACE.QCFIGE` (SEL-01, section 2, pseudo code line 13; the SPEC's question b3 concerns the same
modal sums).

Names: `L` is the length `L_Q` of the electric line, `v` its wave speed `v_Q`, `α` its constant
`α_Q` (the names the electric Lean already uses); `L` here is not the length `2G𝓜/C²` of Part I.

No statement here uses a number other than one the mathematics produces, and none singles out a
place. None tests any of Einstein's objects (his test, his one fixed number, a solution of his
equations).
-/

namespace Patterns.Spaces.Charge

open Real Patterns.Analysis.Electric

/-! ## Card c3: the mirror of the value plane -/

/-- **Card c3, `mirror_modal`** (`docs\space-charge\SPEC.md`, points 2.5 and 3.5).

In words: let `M` be any map of the electric value plane that reverses the area form
(`ε(M x, M y) = −ε(x, y)`) and keeps the squared length (`|M x|² = |x|²`). For every modal wave `x`
of the electric Form, applying `M` to the displacement and the velocity of every mode gives again a
modal wave of the Form (its energy is finite), whose turning is the negative of `x`'s and whose
energy is `x`'s: `J_Q(M x) = −J_Q(x)`, `E_Q(M x) = E_Q(x)`. With the definition `q = κ_Q J_Q`
(P5), the mirror reverses the charge and keeps the energy.

The mirror of the two values, `(a, b) ↦ (a, −b)`, meets both conditions: card A.31,
`Patterns.Finite.Algebra.reflection_reverses` (its `eps` and `sq2` are this file's `eps` and `nsq`,
the same formulas).

Pseudo code (the card's): the conditions on `M` on each mode (A.31 for the mirror of the two
values); the energies equal term by term, so the energy is finite; the turnings negated term by
term, `tsum_neg`.

Hypotheses and their labels:
* `hε`, `hn`: the two conditions on `M`: mathematics (met by the mirror of the two values, A.31).
* `x`: a modal wave of the electric Form at any constants (the Form: P1 to P4 and P6, UNTRACED,
  selected; SEL-01).
The reading of `M` as the antiparticle is AS-P11 (UNTRACED) and is NOT a hypothesis here; it waits
on the SPEC's question b6.

The premise of established physics it touches: that a particle and its antiparticle carry opposite
charges at the same amount of energy as a property of the laws, with no wave of an internal space
behind it. Here the opposite turning at the same energy is mathematics on the Form, for every map
with the two conditions; whether a map of the class is the antiparticle is AS-P11 (UNTRACED,
question b6).

Class: GENERAL (every map with the two conditions, every modal wave, every value of `μ`, `v`, `L`).
Gate: G3 passes the number test; G4 no place singled out. Einstein's objects: none tested. -/
theorem mirror_modal {μ v L : ℝ} (M : ℝ × ℝ → ℝ × ℝ)
    (hε : ∀ x y, eps (M x) (M y) = -eps x y) (hn : ∀ x, nsq (M x) = nsq x)
    (x : ModalState μ v L) :
    ∃ y : ModalState μ v L, (∀ n, y.X n = M (x.X n) ∧ y.V n = M (x.V n)) ∧
      electricJ y = -electricJ x ∧ electricEnergy y = electricEnergy x := by
  have hE : ∀ n, modeEnergy μ (om v L n) (M (x.X n)) (M (x.V n)) =
      modeEnergy μ (om v L n) (x.X n) (x.V n) := by
    intro n
    simp only [modeEnergy, hn]
  have hJ : ∀ n, modeJ μ (M (x.X n)) (M (x.V n)) = -modeJ μ (x.X n) (x.V n) := by
    intro n
    simp only [modeJ, hε]
    ring
  have hs : Summable fun n => modeEnergy μ (om v L n) (M (x.X n)) (M (x.V n)) := by
    simp_rw [hE]
    exact x.summable
  refine ⟨⟨fun n => M (x.X n), fun n => M (x.V n), hs⟩, fun n => ⟨rfl, rfl⟩, ?_, ?_⟩
  · show (∑' n, modeJ μ (M (x.X n)) (M (x.V n))) = -∑' n, modeJ μ (x.X n) (x.V n)
    simp_rw [hJ]
    exact tsum_neg
  · show (∑' n, modeEnergy μ (om v L n) (M (x.X n)) (M (x.V n))) =
      ∑' n, modeEnergy μ (om v L n) (x.X n) (x.V n)
    simp_rw [hE]

/-! ## Card c1: a change of clock -/

/-- One mode, any frequency: the free evolution of the mode of frequency `f ω` and velocity `f V`
over `t` is the evolution of the mode of frequency `ω` and velocity `V` over `f t`, with the
velocity multiplied by `f`. A lemma inside `clockChange_modal`. -/
lemma evolveMode_clock {f : ℝ} (hf : f ≠ 0) (ω t : ℝ) (X V : ℝ × ℝ) :
    evolveMode (f * ω) t X (f • V) =
      ((evolveMode ω (f * t) X V).1, f • (evolveMode ω (f * t) X V).2) := by
  have h1 : f * ω * t = ω * (f * t) := by ring
  have h2 : ∀ a : ℝ, sin (ω * (f * t)) / (f * ω) * (f * a) = sin (ω * (f * t)) / ω * a := by
    intro a
    rcases eq_or_ne ω 0 with h | h
    · simp [h]
    · field_simp
  simp only [evolveMode, Prod.smul_mk, Prod.smul_fst, Prod.smul_snd, smul_eq_mul, h1, h2]
  refine Prod.ext (Prod.ext ?_ ?_) (Prod.ext ?_ ?_) <;> simp only <;> ring

/-- **Card c1, `clockChange_modal`** (`docs\space-charge\SPEC.md`, points 2.12 and 3.12; it
replaces the one-mode card A.131, `Q.S4.clock`, which it contains mode by mode).

In words: let the electric wave keep time by its clock `τ_Q`, and let another clock `t` be related
to it by `dτ_Q = f dt` with a clock rate `f > 0` (CU-E1). A modal wave `x` of the electric Form with
inertia `μ`, speed `v` and length `L` on the clock `τ_Q` is, read on the clock `t`, the modal wave
`y` of the Form with inertia `μ/f`, speed `f v` and the same length `L`, with the same
displacements and every velocity multiplied by `f`. The inertia `μ/f` and the speed `f v` are those
of the action of P3 written on `t`: with `dτ_Q = f dt` and every velocity on `t` equal to `f` times
its velocity on `τ_Q`, `S_Q = ∫ ℒ dτ_Q = ∫ (f ℒ) dt`, and `f ℒ` is the Lagrangian of the Form with
inertia `μ/f` and frequencies `f ω_n` (the third conjunct below; a change of variable, mathematics).
Then, at every mode `n`:
* the frequency is multiplied by `f`: `ω′_n = f ω_n`;
* the Lagrangian per unit of `t` is `f` times the Lagrangian per unit of `τ_Q`;
* the free evolution over `t` is the evolution over `τ_Q = f t` (displacements equal, velocities
  multiplied by `f`), for a rate `f` that is the same over the interval of evolution (a rate that
  changes along the interval, `τ_Q = ∫ f dt`, is not stated here; the other conjuncts are readings
  at one moment and hold with the rate of that moment);
* the momentum `P_n = μ V_n` is kept: `(μ/f)(f V_n) = μ V_n`;
* the energy is multiplied by `f`, and the turning is kept;
and for the whole wave: its energy is finite on `t` too, `E′_Q = f · E_Q`, `J′_Q = J_Q`, and
`q′ = κ J′_Q = κ J_Q = q` for every `κ`.

Pseudo code (the card's): A.131 on each mode (here proved for every frequency, `evolveMode_clock`
and the identities of the mode, not by calling A.131, which is SPECIFIC); summability of
`f · E_n`; the sums.

The physical reading WAITS on the SPEC's question b5 (which clock `τ_Q` the electric wave keeps
time by: that of the observer on a platform at its place, the particle's own clock when it moves,
or another). No file identifies `τ_Q` with a clock of M3,1 (the SPEC, 3.12: "τ_Q's identification
MISSING"). The statement above is the mathematics, for every `f > 0` and every pair of clocks so
related: it holds whichever clock b5's answer names, provided that clock runs at a positive rate
against `t` (for the particle's own clock when it moves, the rate `f/γ` of `moving_observer_reads`,
Part I's `General/Motion.lean`). If `τ_Q` is the clock of the observer on a platform at the wave's place and `t` that of
the observer at infinite distance, with `f` the clock rate there, the energy conversion is that of
axiom A3.2 (an energy read at a place comes to `f · E` in the units of the observer at infinite
distance), and the statement adds that the turning and the charge are read unchanged; that reading
is conditional on b5's answer.

The premise of established physics it touches (the SPEC's block "Exactly where this goes against
established physics"; Einstein–Maxwell, IMPORT): charge enters the source of gravity only through an
energy set by `q`. On the Form, with P5 a definition, the turning and the charge are read the same on
every clock while the energy of the electric wave, which `q` does not set (cards A.43, A.48), is read
`f` times; the burden is on the premise. The observation that could decide is the SPEC's DO-8; none
is on file. Agreement with the textbook statement that charge is the same for every observer is not
a result.

Hypotheses and their labels:
* `hf : 0 < f`: the clock rate: CU-E1, `dτ_Q = f dt` (UNTRACED in the SPEC, 3.12).
* `x`: a modal wave of the electric Form at any constants (P1 to P4 and P6, UNTRACED, selected).
* `κ`: any number; with P5 (`q = κ_Q J_Q`, DEFINITION) the last conjunct is the charge.
The card's hypotheses `0 < μ, v, L` are not needed and are not taken: the statement holds for every
value of them.

Class: GENERAL (every clock rate, every modal wave, every value of the constants, every mode).
Gate: G3 passes the number test (the card's test values `f = 1` and one mode are instances, not
hypotheses); G4 no place singled out. Einstein's objects: none tested. -/
theorem clockChange_modal {μ v L f : ℝ} (hf : 0 < f) (κ : ℝ) (x : ModalState μ v L) :
    ∃ y : ModalState (μ / f) (f * v) L,
      (∀ n, y.X n = x.X n ∧ y.V n = f • x.V n) ∧
      (∀ n, om (f * v) L n = f * om v L n) ∧
      (∀ n, μ / f / 2 * (nsq (y.V n) - om (f * v) L n ^ 2 * nsq (y.X n)) =
        f * (μ / 2 * (nsq (x.V n) - om v L n ^ 2 * nsq (x.X n)))) ∧
      (∀ n t, evolveMode (om (f * v) L n) t (y.X n) (y.V n) =
        ((evolveMode (om v L n) (f * t) (x.X n) (x.V n)).1,
          f • (evolveMode (om v L n) (f * t) (x.X n) (x.V n)).2)) ∧
      (∀ n, (μ / f) • y.V n = μ • x.V n) ∧
      (∀ n, modeEnergy (μ / f) (om (f * v) L n) (y.X n) (y.V n) =
        f * modeEnergy μ (om v L n) (x.X n) (x.V n)) ∧
      (∀ n, modeJ (μ / f) (y.X n) (y.V n) = modeJ μ (x.X n) (x.V n)) ∧
      electricEnergy y = f * electricEnergy x ∧
      electricJ y = electricJ x ∧
      κ * electricJ y = κ * electricJ x := by
  have hf' : f ≠ 0 := hf.ne'
  have hom : ∀ n, om (f * v) L n = f * om v L n := by
    intro n
    unfold om
    ring
  have hEm : ∀ n, modeEnergy (μ / f) (om (f * v) L n) (x.X n) (f • x.V n) =
      f * modeEnergy μ (om v L n) (x.X n) (x.V n) := by
    intro n
    rw [hom]
    simp only [modeEnergy, nsq, Prod.smul_fst, Prod.smul_snd, smul_eq_mul]
    field_simp
  have hJm : ∀ n, modeJ (μ / f) (x.X n) (f • x.V n) = modeJ μ (x.X n) (x.V n) := by
    intro n
    simp only [modeJ, eps, Prod.smul_fst, Prod.smul_snd, smul_eq_mul]
    field_simp
  have hs : Summable fun n => modeEnergy (μ / f) (om (f * v) L n) (x.X n) (f • x.V n) := by
    simp_rw [hEm]
    exact x.summable.mul_left f
  refine ⟨⟨x.X, fun n => f • x.V n, hs⟩, fun n => ⟨rfl, rfl⟩, hom, ?_, ?_, ?_, hEm, hJm, ?_, ?_, ?_⟩
  · intro n
    show μ / f / 2 * (nsq (f • x.V n) - om (f * v) L n ^ 2 * nsq (x.X n)) = _
    rw [hom]
    simp only [nsq, Prod.smul_fst, Prod.smul_snd, smul_eq_mul]
    field_simp
  · intro n t
    show evolveMode (om (f * v) L n) t (x.X n) (f • x.V n) = _
    rw [hom]
    exact evolveMode_clock hf' _ t _ _
  · intro n
    show (μ / f) • (f • x.V n) = μ • x.V n
    rw [smul_smul, div_mul_cancel₀ μ hf']
  · show (∑' n, modeEnergy (μ / f) (om (f * v) L n) (x.X n) (f • x.V n)) =
      f * ∑' n, modeEnergy μ (om v L n) (x.X n) (x.V n)
    simp_rw [hEm]
    exact tsum_mul_left
  · show (∑' n, modeJ (μ / f) (x.X n) (f • x.V n)) = ∑' n, modeJ μ (x.X n) (x.V n)
    simp_rw [hJm]
  · show κ * (∑' n, modeJ (μ / f) (x.X n) (f • x.V n)) = κ * ∑' n, modeJ μ (x.X n) (x.V n)
    simp_rw [hJm]

/-! ## Card c2: the electric Form meets every target, and it is not the only one that does

The Form's selector (SEL-01, `SELECTORS_v0.1.md`, sections 1 and 2) checks a candidate against
construction targets. On the modal carrier those targets read the candidate's wave through its
inertia `μ` and its spectrum `ω` (the frequency of each mode `n ≥ 1`). The targets are stated
below for EVERY spectrum, and proved once for every spectrum whose lowest frequency is positive and
least (`formTargets_of_spectrum`). The electric Form (`select_form_electric`) and the selector's
candidate 5, the action with a common rest frequency (`electric_form_not_unique`), are both such
spectra; their frequency ratios differ at every value of their constants. -/

/-- Modal data with finite energy on the spectrum `ω`. -/
def FiniteEnergy (μ : ℝ) (ω : ℕ+ → ℝ) (X V : ℕ+ → ℝ × ℝ) : Prop :=
  Summable fun n => modeEnergy μ (ω n) (X n) (V n)

/-- The energy of modal data on the spectrum `ω`, `E = Σ_n E_n`. -/
noncomputable def spectralEnergy (μ : ℝ) (ω : ℕ+ → ℝ) (X V : ℕ+ → ℝ × ℝ) : ℝ :=
  ∑' n, modeEnergy μ (ω n) (X n) (V n)

/-- The turning of modal data, `J = Σ_n J_n` (it does not depend on the spectrum). -/
noncomputable def spectralJ (μ : ℝ) (X V : ℕ+ → ℝ × ℝ) : ℝ :=
  ∑' n, modeJ μ (X n) (V n)

/-- The integral of the canonical one-form along the simultaneous rotation of the value plane,
`ψ ∈ [0, 2π]` (the same integral as `canonicalTurnIntegral`, on modal data of any spectrum). -/
noncomputable def turnIntegral (μ : ℝ) (X V : ℕ+ → ℝ × ℝ) : ℝ :=
  ∫ ψ in (0:ℝ)..(2 * π), ∑' n, dot (R ψ (μ • V n)) (deriv (fun ψ => R ψ (X n)) ψ)

/-- Modal data with only its lowest mode: `p` at `n = 1`, zero elsewhere. -/
def firstMode (p : ℝ × ℝ) : ℕ+ → ℝ × ℝ := fun n => if n = 1 then p else 0

/-- The free evolution of modal data over a clock time `τ`, mode by mode, on the spectrum `ω`. -/
noncomputable def evolveX (ω : ℕ+ → ℝ) (τ : ℝ) (X V : ℕ+ → ℝ × ℝ) : ℕ+ → ℝ × ℝ :=
  fun n => (evolveMode (ω n) τ (X n) (V n)).1

/-- The velocities of the free evolution, as `evolveX`. -/
noncomputable def evolveV (ω : ℕ+ → ℝ) (τ : ℝ) (X V : ℕ+ → ℝ × ℝ) : ℕ+ → ℝ × ℝ :=
  fun n => (evolveMode (ω n) τ (X n) (V n)).2

/-- **The construction targets of the Form's selector, on the modal carrier** (SEL-01, section 2,
`Meets`; each target is a requirement of method or an observed characteristic used as a
constraint, labelled there: EXPLANATION as a target; the observations Anderson, STAR, AMS
OBSERVED, their calibrations IMPORT). For inertia `μ` and spectrum `ω`:

* (T1) the lowest frequency is positive and no frequency is lower;
* (T2) standing: every mode returns after its own period `2π/ω_n`;
* (T3) both senses and an occupied zero at one energy: for every positive energy `E` there are
  three waves in the lowest mode alone, each of finite energy `E`, with turnings `+J_*`, `−J_*`
  (`J_* > 0`) and `0`;
* (T4) every relative reading: for every real `j` there is a wave in the lowest mode alone, of
  finite energy, with turning `j`;
* (T5) isolated persistence: the free evolution of every wave of finite energy has finite energy,
  the same energy and the same turning, at every clock time;
* (T6) the bound: on every wave of finite energy the turnings of the modes are absolutely
  summable and `ω_1 |J| ≤ E`;
* (T7) the energy is not negative, and it is zero only for the zero wave (definiteness; that its
  square root is a norm of the modal data, and that it bounds each displacement,
  `μ ω_1² |X_n|² ≤ 2E`, are not stated in `FormTargets`);
* (T8) the turn: the integral of the canonical one-form round the simultaneous rotation is `2πJ`
  (card A.53's statement on every spectrum);
* (T9) the whole turn: for every `s > 0`, `exp(i ∮Θ/s) = 1` exactly when `J` is a whole multiple
  of `s` (card A.56's first part; the standing-wave axiom applies it to a wave that makes its own
  trips, AXIOM).

The selector's target "the free reading uses only electric data" is met by construction: every
target reads the electric modal data alone. Against SEL-01's `Meets`: T3 and T4 ask more (every
positive energy, where `Meets` asks one; every real turning, where `Meets` asks a finite list of
relative readings); T5, T6 and T7 are its persistence, its bound and the definiteness of its norm;
T1 and T2 are the setting (the lowest frequency of the bound; a mode alone stands); T8 and T9 are
not in `Meets`: they are the card's targets A.53 and A.56 (the SPEC, card c2), mathematics on the
turn with no axiom applied. -/
def FormTargets (μ : ℝ) (ω : ℕ+ → ℝ) : Prop :=
  (0 < ω 1 ∧ ∀ n, ω 1 ≤ ω n) ∧
  (∀ n X V τ, evolveMode (ω n) (τ + 2 * π / ω n) X V = evolveMode (ω n) τ X V) ∧
  (∀ E : ℝ, 0 < E → ∃ Xp Vp Xm Vm Xz Vz : ℕ+ → ℝ × ℝ,
      (∀ n, n ≠ 1 → Xp n = 0 ∧ Vp n = 0 ∧ Xm n = 0 ∧ Vm n = 0 ∧ Xz n = 0 ∧ Vz n = 0) ∧
      FiniteEnergy μ ω Xp Vp ∧ FiniteEnergy μ ω Xm Vm ∧ FiniteEnergy μ ω Xz Vz ∧
      spectralEnergy μ ω Xp Vp = E ∧ spectralEnergy μ ω Xm Vm = E ∧
      spectralEnergy μ ω Xz Vz = E ∧
      0 < spectralJ μ Xp Vp ∧ spectralJ μ Xm Vm = -spectralJ μ Xp Vp ∧ spectralJ μ Xz Vz = 0) ∧
  (∀ j : ℝ, ∃ X V : ℕ+ → ℝ × ℝ,
      (∀ n, n ≠ 1 → X n = 0 ∧ V n = 0) ∧ FiniteEnergy μ ω X V ∧ spectralJ μ X V = j) ∧
  (∀ X V, FiniteEnergy μ ω X V → ∀ τ,
      FiniteEnergy μ ω (evolveX ω τ X V) (evolveV ω τ X V) ∧
      spectralEnergy μ ω (evolveX ω τ X V) (evolveV ω τ X V) = spectralEnergy μ ω X V ∧
      spectralJ μ (evolveX ω τ X V) (evolveV ω τ X V) = spectralJ μ X V) ∧
  (∀ X V, FiniteEnergy μ ω X V →
      Summable (fun n => |modeJ μ (X n) (V n)|) ∧
        ω 1 * |spectralJ μ X V| ≤ spectralEnergy μ ω X V) ∧
  (∀ X V, FiniteEnergy μ ω X V →
      0 ≤ spectralEnergy μ ω X V ∧ (spectralEnergy μ ω X V = 0 → ∀ n, X n = 0 ∧ V n = 0)) ∧
  (∀ X V, turnIntegral μ X V = 2 * π * spectralJ μ X V) ∧
  (∀ X V (s : ℝ), 0 < s →
      (Complex.exp (((turnIntegral μ X V / s : ℝ) : ℂ) * Complex.I) = 1 ↔
        ∃ m : ℤ, spectralJ μ X V = (m : ℝ) * s))

/-- The readings of modal data with only its lowest mode. A lemma inside
`formTargets_of_spectrum`. -/
lemma firstMode_readings (μ : ℝ) (ω : ℕ+ → ℝ) (X V : ℝ × ℝ) :
    (∀ n, n ≠ 1 → firstMode X n = 0 ∧ firstMode V n = 0) ∧
    FiniteEnergy μ ω (firstMode X) (firstMode V) ∧
    spectralEnergy μ ω (firstMode X) (firstMode V) = modeEnergy μ (ω 1) X V ∧
    spectralJ μ (firstMode X) (firstMode V) = modeJ μ X V := by
  have hz : ∀ n, n ≠ 1 → modeEnergy μ (ω n) (firstMode X n) (firstMode V n) = 0 := by
    intro n hn
    simp [firstMode, hn, modeEnergy, nsq]
  have hzJ : ∀ n, n ≠ 1 → modeJ μ (firstMode X n) (firstMode V n) = 0 := by
    intro n hn
    simp [firstMode, hn, modeJ, eps]
  refine ⟨fun n hn => by simp [firstMode, hn], ?_, ?_, ?_⟩
  · exact summable_of_ne_finset_zero (s := {1}) (fun n hn => hz n (by simpa using hn))
  · unfold spectralEnergy
    rw [tsum_eq_single 1 hz]
    simp [firstMode]
  · unfold spectralJ
    rw [tsum_eq_single 1 hzJ]
    simp [firstMode]

/-- **The general statement behind card c2.** For every positive inertia `μ` and every spectrum
`ω` whose lowest frequency is positive and least, the modal waves on that spectrum meet every
construction target of the Form's selector (`FormTargets`, T1 to T9).

Pseudo code: (T1) the hypotheses; (T2) the period of each mode; (T3), (T4) waves in the lowest
mode alone (`firstMode_readings`: a circle of each sense and a line, at one energy; a wave with any
turning); (T5) card A.16's invariants on each mode, `evolveMode_invariants`, summed (card A.17's
proof, on every spectrum); (T6) card A.44, `mode_bound`, on each mode with `ω_1 ≤ ω_n`, summed
(card A.43's proof, on every spectrum); (T7) a sum of terms that are not negative is zero only when
every term is, and one mode's energy is zero only for the zero mode (`four_sq_zero`); (T8) card
A.53's proof, on every spectrum; (T9) (T8) with card A.55, `signed_return_iff`.

Hypotheses: `hμ : 0 < μ` (the inertia of a mode, `μ = α L/2` on the Form: P6, UNTRACED);
`h1`, `hle`: the spectrum's lowest frequency is positive and least (mathematics on the spectrum).

Class: GENERAL (every positive inertia, every spectrum with a positive least lowest frequency).
Gate: G3 passes the number test (the "1" is the label of the lowest mode, and `2π` is produced by
the mathematics); G4 no place singled out. G2, the search: no result of the library states these
targets on a spectrum other than `nπv/L` (cards A.17, A.43 and A.53 are stated on `ModalState`,
whose spectrum is `om v L`); at that spectrum, with `0 < μ`, `0 < v` and `0 < L`, T5, T6 and T8
give those cards' statements, read on `spectralEnergy` and `spectralJ` (A.43's middle bound is
inside T6's proof). Einstein's objects: none tested. -/
theorem formTargets_of_spectrum {μ : ℝ} (hμ : 0 < μ) {ω : ℕ+ → ℝ} (h1 : 0 < ω 1)
    (hle : ∀ n, ω 1 ≤ ω n) : FormTargets μ ω := by
  have hωpos : ∀ n, 0 < ω n := fun n => lt_of_lt_of_le h1 (hle n)
  have hωne : ∀ n, ω n ≠ 0 := fun n => (hωpos n).ne'
  -- (T8) first: (T9) uses it
  have hT8 : ∀ X V : ℕ+ → ℝ × ℝ, turnIntegral μ X V = 2 * π * spectralJ μ X V := by
    intro X V
    have hpt : ∀ ψ, (∑' n, dot (R ψ (μ • V n)) (deriv (fun ψ => R ψ (X n)) ψ)) =
        spectralJ μ X V := by
      intro ψ
      unfold spectralJ
      congr 1
      funext n
      rw [(hasDerivAt_R ψ (X n)).deriv]
      have : dot (R ψ (μ • V n)) (D (R ψ (X n))) = eps (R ψ (X n)) (R ψ (μ • V n)) := by
        simp only [dot, D, eps]; ring
      rw [this, eps_R]
      simp only [modeJ, eps, Prod.smul_fst, Prod.smul_snd, smul_eq_mul]; ring
    unfold turnIntegral
    simp_rw [hpt]
    rw [intervalIntegral.integral_const, smul_eq_mul]
    ring
  refine ⟨⟨h1, hle⟩, ?_, ?_, ?_, ?_, ?_, ?_, hT8, ?_⟩
  · -- (T2) standing: the period of each mode
    intro n X V τ
    have h : ω n * (τ + 2 * π / ω n) = ω n * τ + 2 * π := by
      field_simp [hωne n]
    simp only [evolveMode, h, Real.cos_add_two_pi, Real.sin_add_two_pi]
  · -- (T3) a circle of each sense and a line, at one energy
    intro E hE
    have hw := h1
    set w := ω 1 with hwdef
    have hden : 0 < μ * w ^ 2 := by positivity
    set a := Real.sqrt (E / (μ * w ^ 2)) with hadef
    have ha2 : a ^ 2 = E / (μ * w ^ 2) := Real.sq_sqrt (div_pos hE hden).le
    have ha : 0 < a := Real.sqrt_pos.2 (div_pos hE hden)
    obtain ⟨zp, fp, ep, jp⟩ := firstMode_readings μ ω (a, 0) (0, w * a)
    obtain ⟨zm, fm, em, jm⟩ := firstMode_readings μ ω (a, 0) (0, -(w * a))
    obtain ⟨zz, fz, ez, jz⟩ := firstMode_readings μ ω (a, 0) (w * a, 0)
    have hEa : μ * w ^ 2 * a ^ 2 = E := by
      rw [ha2]; field_simp
    refine ⟨firstMode (a, 0), firstMode (0, w * a), firstMode (a, 0), firstMode (0, -(w * a)),
      firstMode (a, 0), firstMode (w * a, 0), ?_, fp, fm, fz, ?_, ?_, ?_, ?_, ?_, ?_⟩
    · intro n hn
      exact ⟨(zp n hn).1, (zp n hn).2, (zm n hn).1, (zm n hn).2, (zz n hn).1, (zz n hn).2⟩
    · rw [ep, ← hEa]; simp only [modeEnergy, nsq]; ring
    · rw [em, ← hEa]; simp only [modeEnergy, nsq]; ring
    · rw [ez, ← hEa]; simp only [modeEnergy, nsq]; ring
    · rw [jp]; simp only [modeJ, eps]; nlinarith [mul_pos (mul_pos hμ hw) (mul_pos ha ha)]
    · rw [jm, jp]; simp only [modeJ, eps]; ring
    · rw [jz]; simp only [modeJ, eps]; ring
  · -- (T4) every reading
    intro j
    obtain ⟨z, fe, -, jj⟩ := firstMode_readings μ ω (1, 0) (0, j / μ)
    refine ⟨firstMode (1, 0), firstMode (0, j / μ), z, fe, ?_⟩
    rw [jj]; simp only [modeJ, eps]; field_simp; ring
  · -- (T5) isolated persistence
    intro X V hX τ
    have hE : ∀ n, modeEnergy μ (ω n) (evolveX ω τ X V n) (evolveV ω τ X V n) =
        modeEnergy μ (ω n) (X n) (V n) :=
      fun n => (evolveMode_invariants (hωne n) τ (X n) (V n)).1
    have hJ : ∀ n, modeJ μ (evolveX ω τ X V n) (evolveV ω τ X V n) = modeJ μ (X n) (V n) :=
      fun n => (evolveMode_invariants (μ := μ) (hωne n) τ (X n) (V n)).2
    refine ⟨?_, ?_, ?_⟩
    · unfold FiniteEnergy at hX ⊢
      simp_rw [hE]
      exact hX
    · unfold spectralEnergy
      simp_rw [hE]
    · unfold spectralJ
      simp_rw [hJ]
  · -- (T6) the bound
    intro X V hX
    have hX' : Summable fun n => modeEnergy μ (ω n) (X n) (V n) := hX
    have hle' : ∀ n, |modeJ μ (X n) (V n)| ≤ modeEnergy μ (ω n) (X n) (V n) / ω 1 := by
      intro n
      rw [le_div_iff₀ h1]
      calc |modeJ μ (X n) (V n)| * ω 1 ≤ ω n * |modeJ μ (X n) (V n)| := by
            rw [mul_comm]; exact mul_le_mul_of_nonneg_right (hle n) (abs_nonneg _)
        _ ≤ _ := mode_bound hμ.le (ω n) _ _
    have hsum : Summable (fun n => |modeJ μ (X n) (V n)|) :=
      Summable.of_nonneg_of_le (fun n => abs_nonneg _) hle' (hX'.div_const _)
    refine ⟨hsum, ?_⟩
    have i1 : |spectralJ μ X V| ≤ ∑' n, |modeJ μ (X n) (V n)| := by
      unfold spectralJ
      have := norm_tsum_le_tsum_norm (f := fun n => modeJ μ (X n) (V n)) (by simpa using hsum)
      simpa using this
    have i2 : (∑' n, |modeJ μ (X n) (V n)|) ≤ spectralEnergy μ ω X V / ω 1 :=
      calc (∑' n, |modeJ μ (X n) (V n)|) ≤ ∑' n, modeEnergy μ (ω n) (X n) (V n) / ω 1 :=
            Summable.tsum_le_tsum hle' hsum (hX'.div_const _)
        _ = spectralEnergy μ ω X V / ω 1 := by rw [tsum_div_const]; rfl
    rw [← le_div_iff₀' h1]
    exact i1.trans i2
  · -- (T7) the energy is a norm
    intro X V hX
    have hX' : Summable fun n => modeEnergy μ (ω n) (X n) (V n) := hX
    have hnn : ∀ n, 0 ≤ modeEnergy μ (ω n) (X n) (V n) := fun n => energy_nonneg hμ.le _ _ _
    refine ⟨tsum_nonneg hnn, ?_⟩
    intro h0 n
    have hs : HasSum (fun n => modeEnergy μ (ω n) (X n) (V n)) 0 := by
      have := hX'.hasSum
      unfold spectralEnergy at h0
      rwa [h0] at this
    have hz := congrFun ((hasSum_zero_iff_of_nonneg hnn).1 hs) n
    simp only [modeEnergy, nsq, Pi.zero_apply] at hz
    have hsq : (V n).1 ^ 2 + (V n).2 ^ 2 + ω n ^ 2 * ((X n).1 ^ 2 + (X n).2 ^ 2) = 0 := by
      rcases mul_eq_zero.1 hz with h | h
      · linarith
      · exact h
    obtain ⟨a1, a2, a3, a4⟩ := four_sq_zero (pow_pos (hωpos n) 2) hsq
    exact ⟨Prod.ext a3 a4, Prod.ext a1 a2⟩
  · -- (T9) the whole turn
    intro X V s hs
    rw [hT8 X V]
    exact signed_return_iff _ s hs

/-- **Card c2, first statement, `select_form_electric`** (`docs\space-charge\SPEC.md`, points
2.1 and 3.1; SEL-01, section 2: "DERIVED in this file; Lean to write").

In words: at every value of its constants `L, α, v > 0`, the electric Form (the line `[0, L]` with
both ends held, two values at each point, the action with constants `v` and `α`; on the modal
carrier: inertia `μ = α L/2` and spectrum `ω_n = nπv/L`) meets every construction target of its
selector (T1 to T9 of `FormTargets`). Its spectrum is that of its standing profiles: every
twice-differentiable profile that solves `−X'' = λ X` on the whole line (as card A.6 takes it; a
solution on `[0, L]` extends to one), vanishes at both ends and is not zero somewhere on `[0, L]` has
`v² λ = ω_n²` for some mode `n` (card A.6, `dirichlet_spectrum`). And the targets are read on the
electric article's own carrier: for every modal wave `x` of the Form, its energy, its turning and
its turn integral are those of `FormTargets`, and its energy is finite.

Pseudo code (the card's, "one call per target (A.6, A.17, A.43, A.53, A.56)"): A.6 is called; the
statements of A.17, A.43 and A.53, and the first part of A.56, are the targets T5, T6, T8 and T9,
which `formTargets_of_spectrum` proves once for every spectrum (by A.17's, A.43's and A.53's own
proofs) and which are called here at the Form's spectrum (`om_pos`, `om_ge`).

Hypotheses and their labels: `0 < L, α, v` (the Form's constants; the Form itself, P1 to P4 and
P6, is UNTRACED and selected, SEL-01; their values are not fixed: the SPEC, 3.11).

What the statement does NOT carry: the selector's `SameForm` and its full candidate family are not
formalized; the identification of modal data with the line's data of finite energy is the gap
`W.TRACE.QCFIGE` (card A.12 for `C¹` data).

Class: GENERAL (every value of the Form's constants; every target over every wave). Gate: G3
passes the number test; G4 no place singled out. Einstein's objects: none tested. -/
theorem select_form_electric {L α v : ℝ} (hL : 0 < L) (hα : 0 < α) (hv : 0 < v) :
    FormTargets (α * L / 2) (om v L) ∧
    (∀ (X X' : ℝ → ℝ) (lam : ℝ), (∀ ξ, HasDerivAt X (X' ξ) ξ) →
        (∀ ξ, HasDerivAt X' (-lam * X ξ) ξ) → X 0 = 0 → X L = 0 →
        (∃ ξ ∈ Set.Icc 0 L, X ξ ≠ 0) → ∃ n : ℕ+, v ^ 2 * lam = om v L n ^ 2) ∧
    (∀ x : ModalState (α * L / 2) v L,
        FiniteEnergy (α * L / 2) (om v L) x.X x.V ∧
        electricEnergy x = spectralEnergy (α * L / 2) (om v L) x.X x.V ∧
        electricJ x = spectralJ (α * L / 2) x.X x.V ∧
        canonicalTurnIntegral x = turnIntegral (α * L / 2) x.X x.V) := by
  refine ⟨formTargets_of_spectrum (by positivity) (om_pos hv hL 1) (om_ge hv hL), ?_,
    fun x => ⟨x.summable, rfl, rfl, rfl⟩⟩
  intro X X' lam hX hX' h0 hL0 hne
  obtain ⟨n, hn, hlam, -⟩ := Patterns.Analysis.Spectra.dirichlet_spectrum hL hX hX' h0 hL0 hne
  refine ⟨⟨n, hn⟩, ?_⟩
  rw [hlam]
  simp only [om, PNat.mk_coe]
  field_simp

/-- The spectrum of the selector's candidate 5, the action with a common rest frequency `Ω₀`
(SEL-01, section 1, candidate 5): `ω̃_n = √((nπv/L)² + Ω₀²)`. -/
noncomputable def restSpectrum (v L Ω₀ : ℝ) (n : ℕ+) : ℝ := Real.sqrt (om v L n ^ 2 + Ω₀ ^ 2)

/-- **Card c2, second statement, `electric_form_not_unique`** (`docs\space-charge\SPEC.md`,
points 2.1 and 3.1; SEL-01, section 1, candidate 5, and section 2).

In words: the targets do not select the Form. For every `Ω₀ > 0` and every `L, α, v > 0`, the
selector's candidate 5 (the same line, ends and values, with a common rest frequency `Ω₀` added to
the action; inertia `μ = α L/2`, spectrum `ω̃_n² = (nπv/L)² + Ω₀²`) meets every construction target
(T1 to T9). Its spectrum is that of the same standing profiles: every nonzero profile of card A.6
has `v² λ + Ω₀² = ω̃_n²` for some mode `n`. Its frequencies are not those of the Form at any value
of the Form's constants: for every mode `n`, `ω̃_n² − n² ω̃_1² = (1 − n²) Ω₀²`, which is not zero
for every `n ≠ 1`, while the Form has `ω_n² = n² ω_1²` at every value of its constants; so for every
`v', L' > 0` and every `n ≠ 1`, the ratio `ω̃_n²/ω̃_1²` differs from the Form's `ω_n²/ω_1²`. The
selector's `SameForm` preserves the dimensionless frequency ratios (SEL-01, section 2), so candidate
5 is not the Form at any value of the constants. The observation that would decide between them
(SEL-01, section 1, candidate 5, quoting the premise audit's Appendix D): "the ratios ω_n/ω_1 = n
of an identified electric mode spectrum". (The card's test value `ω̃_2²/ω̃_1² = 5/2` against
`4` is the instance `n = 2`, `L = π`, `v = 1`, `Ω₀ = 1` of the identity above.)

This is a general counterexample (the proof gate, point 5a): it holds on the whole class
`Ω₀, L, α, v > 0`.

Hypotheses and their labels: `0 < L, α, v` as in `select_form_electric`; `0 < Ω₀`: the rest
frequency of candidate 5 (EXPLANATION: an alternative choice of action, SEL-01, section 1; its
consequences there are DERIVED on its displayed equation).

What the statement does NOT carry: candidate 5's spectrum enters as the definition
`restSpectrum`, the spectrum of its equation `ü = v² u'' − Ω₀² u` on the profiles of card A.6
(SEL-01, section 1, candidate 5, RECONSTRUCTED there); the derivation of that equation from its
action is not in Lean. The selector's `SameForm` is not formalized; the difference shown is the
frequency ratio, which `SameForm` preserves.

Class: GENERAL (every `Ω₀ > 0`, every value of the constants of candidate 5 and of the Form, every
mode). Gate: G3 passes the number test (the numbers `1`, `n²`, `π` are produced by the
mathematics; the card's `5/2` is an instance, not a hypothesis); G4 no place singled out.
Einstein's objects: none tested. -/
theorem electric_form_not_unique {L α v Ω₀ : ℝ} (hL : 0 < L) (hα : 0 < α) (hv : 0 < v)
    (hΩ : 0 < Ω₀) :
    FormTargets (α * L / 2) (restSpectrum v L Ω₀) ∧
    (∀ (X X' : ℝ → ℝ) (lam : ℝ), (∀ ξ, HasDerivAt X (X' ξ) ξ) →
        (∀ ξ, HasDerivAt X' (-lam * X ξ) ξ) → X 0 = 0 → X L = 0 →
        (∃ ξ ∈ Set.Icc 0 L, X ξ ≠ 0) → ∃ n : ℕ+, v ^ 2 * lam + Ω₀ ^ 2 = restSpectrum v L Ω₀ n ^ 2) ∧
    (∀ n : ℕ+, restSpectrum v L Ω₀ n ^ 2 - (n : ℝ) ^ 2 * restSpectrum v L Ω₀ 1 ^ 2 =
        (1 - (n : ℝ) ^ 2) * Ω₀ ^ 2) ∧
    (∀ n : ℕ+, n ≠ 1 →
        restSpectrum v L Ω₀ n ^ 2 - (n : ℝ) ^ 2 * restSpectrum v L Ω₀ 1 ^ 2 ≠ 0) ∧
    (∀ (v' L' : ℝ) (n : ℕ+), om v' L' n ^ 2 = (n : ℝ) ^ 2 * om v' L' 1 ^ 2) ∧
    (∀ (v' L' : ℝ), 0 < v' → 0 < L' → ∀ n : ℕ+, n ≠ 1 →
        restSpectrum v L Ω₀ n ^ 2 * om v' L' 1 ^ 2 ≠
          om v' L' n ^ 2 * restSpectrum v L Ω₀ 1 ^ 2) := by
  have hsq : ∀ n, restSpectrum v L Ω₀ n ^ 2 = om v L n ^ 2 + Ω₀ ^ 2 := fun n =>
    Real.sq_sqrt (by positivity)
  have hform : ∀ (v' L' : ℝ) (n : ℕ+), om v' L' n ^ 2 = (n : ℝ) ^ 2 * om v' L' 1 ^ 2 := by
    intro v' L' n
    simp only [om, PNat.one_coe, Nat.cast_one]
    ring
  have hid : ∀ n : ℕ+, restSpectrum v L Ω₀ n ^ 2 - (n : ℝ) ^ 2 * restSpectrum v L Ω₀ 1 ^ 2 =
      (1 - (n : ℝ) ^ 2) * Ω₀ ^ 2 := by
    intro n
    rw [hsq, hsq, hform v L n]
    ring
  have hne : ∀ n : ℕ+, n ≠ 1 →
      restSpectrum v L Ω₀ n ^ 2 - (n : ℝ) ^ 2 * restSpectrum v L Ω₀ 1 ^ 2 ≠ 0 := by
    intro n hn
    rw [hid]
    have h2 : (1 : ℝ) < (n : ℝ) := by
      have : 1 < (n : ℕ) := by
        rcases Nat.lt_or_ge 1 n with h | h
        · exact h
        · exfalso; apply hn; exact PNat.coe_eq_one_iff.1 (by have := n.pos; omega)
      exact_mod_cast this
    have : (1 - (n : ℝ) ^ 2) * Ω₀ ^ 2 < 0 :=
      mul_neg_of_neg_of_pos (by nlinarith) (by positivity)
    exact this.ne
  have hpos1 : 0 < restSpectrum v L Ω₀ 1 := Real.sqrt_pos.2 (by positivity)
  have hmono : ∀ n, restSpectrum v L Ω₀ 1 ≤ restSpectrum v L Ω₀ n := by
    intro n
    apply Real.sqrt_le_sqrt
    have h0 := (om_pos hv hL 1).le
    have := om_ge hv hL n
    nlinarith
  refine ⟨formTargets_of_spectrum (by positivity) hpos1 hmono, ?_, hid, hne, hform, ?_⟩
  · intro X X' lam hX hX' h0 hL0 hnz
    obtain ⟨n, hn, hlam, -⟩ := Patterns.Analysis.Spectra.dirichlet_spectrum hL hX hX' h0 hL0 hnz
    refine ⟨⟨n, hn⟩, ?_⟩
    have e := hsq ⟨n, hn⟩
    rw [e, hlam]
    simp only [om, PNat.mk_coe]
    field_simp
  · intro v' L' hv' hL' n hn heq
    have h1' : 0 < om v' L' 1 ^ 2 := pow_pos (om_pos hv' hL' 1) 2
    apply hne n hn
    have e : (restSpectrum v L Ω₀ n ^ 2 - (n : ℝ) ^ 2 * restSpectrum v L Ω₀ 1 ^ 2) *
        om v' L' 1 ^ 2 = 0 := by
      rw [sub_mul, heq, hform v' L' n]
      ring
    rcases mul_eq_zero.1 e with h | h
    · exact h
    · exact absurd h h1'.ne'

end Patterns.Spaces.Charge

#print axioms Patterns.Spaces.Charge.mirror_modal
#print axioms Patterns.Spaces.Charge.evolveMode_clock
#print axioms Patterns.Spaces.Charge.clockChange_modal
#print axioms Patterns.Spaces.Charge.firstMode_readings
#print axioms Patterns.Spaces.Charge.formTargets_of_spectrum
#print axioms Patterns.Spaces.Charge.select_form_electric
#print axioms Patterns.Spaces.Charge.electric_form_not_unique
-- END corrected_Charge.lean
end

/-! # REV-LEAN-P1, scratch part 1: members of each class, the cards' tests again, the axioms

Nothing here is a claim of the theory. Each `example` or `theorem` shows that a statement's
hypotheses can all hold, on a member written by the reviewer, where possible one on which the
conclusion has content. -/

open Matrix Patterns.Analysis.Electric Patterns.Spaces Patterns.Spaces.Charge

namespace RevLeanP1

/-! ## c4 `turning_const_of_whole` -/

/-- A member on readings that are not real numbers (a plane of readings), value three steps. The
turning is constant by construction: the conclusion has no content on it. -/
example (s : ℝ) (hs : 0 < s) : ∀ x ∈ (Set.univ : Set (ℝ × ℝ)), ∀ y ∈ (Set.univ : Set (ℝ × ℝ)),
    (fun _ : ℝ × ℝ => (3 : ℝ) * s) x = (fun _ : ℝ × ℝ => (3 : ℝ) * s) y :=
  turning_const_of_whole isPreconnected_univ hs continuousOn_const
    (fun _ _ => ⟨3, by norm_num⟩)

/-- Content (the card's test, "a jump is excluded"): a whole turning that steps from `0` to `s`
inside an interval of readings does not change continuously there, for every step `s > 0`. -/
theorem jump_excluded (s : ℝ) (hs : 0 < s) :
    ¬ ContinuousOn (fun t : ℝ => if t < 1 then (0 : ℝ) else s) (Set.Icc 0 2) := by
  intro hc
  have hw : ∀ x ∈ Set.Icc (0 : ℝ) 2,
      ∃ n : ℤ, (fun t : ℝ => if t < 1 then (0 : ℝ) else s) x = (n : ℝ) * s := by
    intro x _
    by_cases h : x < 1
    · exact ⟨0, by simp [h]⟩
    · exact ⟨1, by simp [h]⟩
  have h := turning_const_of_whole isPreconnected_Icc hs hc hw 0 ⟨le_rfl, by norm_num⟩ 2
    ⟨by norm_num, le_rfl⟩
  norm_num at h
  linarith

/-! ## c5 `fixed_of_rowspan`, `needed_of_dual` -/

/-- A member with content: two constants, two observations with rows `(1, 1)` and `(1, −1)`;
the weights `1/2, 1/2` give the unit vector of the first constant, so two values of the constants
that agree on both observations agree on the first constant (they need not agree anywhere else
a priori). -/
example (θ θ' : Fin 2 → ℝ) (h0 : ![(1 : ℝ), 1] ⬝ᵥ θ = ![(1 : ℝ), 1] ⬝ᵥ θ')
    (h1 : ![(1 : ℝ), -1] ⬝ᵥ θ = ![(1 : ℝ), -1] ⬝ᵥ θ') : θ 0 = θ' 0 := by
  refine fixed_of_rowspan (Finset.univ : Finset (Fin 2))
    (fun a => if a = 0 then ![(1 : ℝ), 1] else ![(1 : ℝ), -1]) (fun _ => (1 / 2 : ℝ)) 0 ?_ θ θ' ?_
  · funext y
    fin_cases y <;> simp [Fin.sum_univ_two] <;> norm_num
  · intro a _
    fin_cases a
    · simpa using h0
    · simpa using h1

/-- A member with an infinite set of observations: every observation `a : ℕ` reads only the
first constant (row `(a, 0)`); the second constant is not fixed by all of them together. -/
example (θ : Fin 2 → ℝ) : ∃ θ' : Fin 2 → ℝ,
    (∀ a ∈ (Set.univ : Set ℕ), ![(a : ℝ), 0] ⬝ᵥ θ' = ![(a : ℝ), 0] ⬝ᵥ θ) ∧ θ' 1 ≠ θ 1 :=
  needed_of_dual Set.univ (fun a : ℕ => ![(a : ℝ), 0]) ![0, 1]
    (fun a _ => by simp [dotProduct, Fin.sum_univ_two]) 1 (by simp) θ

/-- G2 and G6: the library's earlier form, `Pilot.Lin.coord_fixed_of_combination` (Lemma 2 of
`Pilot.P.Lemmas`: rational rows and weights, every observation of a finite type, agreement on the
rows with a nonzero weight), is an instance of `fixed_of_rowspan`. -/
theorem lemma2_is_instance {ι κ : Type*} [Fintype ι] [DecidableEq ι] [Fintype κ]
    (rows : κ → ι → ℚ) (w : κ → ℚ) (x : ι)
    (hw : ∀ y, ∑ a, w a * rows a y = if y = x then 1 else 0) (θ θ' : ι → ℝ)
    (hag : ∀ a, w a ≠ 0 → Pilot.Lin.dot (rows a) θ = Pilot.Lin.dot (rows a) θ') :
    θ x = θ' x := by
  classical
  refine fixed_of_rowspan (Finset.univ.filter fun a => w a ≠ 0)
    (fun a y => (rows a y : ℝ)) (fun a => (w a : ℝ)) x ?_ θ θ' ?_
  · funext y
    have h := congrArg (fun q : ℚ => (q : ℝ)) (hw y)
    simp only [Rat.cast_sum, Rat.cast_mul] at h
    rw [Finset.sum_apply]
    simp only [Pi.smul_apply, smul_eq_mul]
    rw [Finset.sum_filter_of_ne (p := fun a => w a ≠ 0) (by
      intro a _ ha hw0
      apply ha
      simp [hw0])]
    rw [h, Pi.single_apply]
    split_ifs <;> simp
  · intro a ha
    simp only [Finset.mem_filter, Finset.mem_univ, true_and] at ha
    exact hag a ha

/-! ## c3 `mirror_modal` -/

/-- A second map of the class besides the mirror of the two values: the exchange of the two
values. -/
def swap2 (x : ℝ × ℝ) : ℝ × ℝ := (x.2, x.1)

lemma swap2_eps (x y : ℝ × ℝ) : eps (swap2 x) (swap2 y) = -eps x y := by
  simp only [swap2, eps]; ring

lemma swap2_nsq (x : ℝ × ℝ) : nsq (swap2 x) = nsq x := by
  simp only [swap2, nsq]; ring

lemma om_one : om 1 Real.pi 1 = 1 := by
  simp only [om, PNat.one_coe, Nat.cast_one]
  field_simp

/-- The lowest circular wave of the Form at `L = π`, `v = 1`, inertia `1`: energy `1`, turning `1`. -/
noncomputable def circ : ModalState 1 1 Real.pi :=
  ⟨firstMode (1, 0), firstMode (0, 1), (firstMode_readings 1 (om 1 Real.pi) (1, 0) (0, 1)).2.1⟩

lemma circ_E : electricEnergy circ = 1 := by
  have h := (firstMode_readings 1 (om 1 Real.pi) (1, 0) (0, 1)).2.2.1
  show spectralEnergy 1 (om 1 Real.pi) (firstMode (1, 0)) (firstMode (0, 1)) = 1
  rw [h, om_one]
  simp [modeEnergy, nsq]
  norm_num

lemma circ_J : electricJ circ = 1 := by
  have h := (firstMode_readings 1 (om 1 Real.pi) (1, 0) (0, 1)).2.2.2
  show spectralJ 1 (firstMode (1, 0)) (firstMode (0, 1)) = 1
  rw [h]
  simp [modeJ, eps]

/-- Content: the exchange of the two values sends the circle of turning `1` and energy `1` to a
wave of turning `−1` and energy `1`. -/
example : ∃ y : ModalState 1 1 Real.pi, electricJ y = -1 ∧ electricEnergy y = 1 := by
  obtain ⟨y, -, hJ, hE⟩ := mirror_modal swap2 swap2_eps swap2_nsq circ
  exact ⟨y, by rw [hJ, circ_J], by rw [hE, circ_E]⟩

/-! ## c1 `clockChange_modal` -/

/-- Content: on every clock rate `f > 0`, the circle above is read with energy `f` and turning `1`
(for `f ≠ 1` the energy changes and the turning does not). -/
example (f : ℝ) (hf : 0 < f) :
    ∃ y : ModalState (1 / f) (f * 1) Real.pi, electricEnergy y = f ∧ electricJ y = 1 := by
  obtain ⟨y, -, -, -, -, -, -, -, hE, hJ, -⟩ := clockChange_modal hf 0 circ
  exact ⟨y, by rw [hE, circ_E, mul_one], by rw [hJ, circ_J]⟩

/-- Whichever clock the answer to b5 names, if it runs at a positive rate `g` against `t`, the
statement applies with that rate; for instance the rate `f/γ` of a clock in motion. -/
example (f γ : ℝ) (hf : 0 < f) (hγ : 0 < γ) :
    ∃ y : ModalState (1 / (f / γ)) (f / γ * 1) Real.pi,
      electricEnergy y = f / γ ∧ electricJ y = 1 := by
  obtain ⟨y, -, -, -, -, -, -, -, hE, hJ, -⟩ := clockChange_modal (div_pos hf hγ) 0 circ
  exact ⟨y, by rw [hE, circ_E, mul_one], by rw [hJ, circ_J]⟩

/-! ## c2 -/

/-- `formTargets_of_spectrum` on a spectrum that is not the Form's: every frequency equal. The
targets T1 to T9 hold; they do not ask the frequencies to differ. -/
example : FormTargets 1 (fun _ : ℕ+ => (1 : ℝ)) :=
  formTargets_of_spectrum one_pos one_pos (fun _ => le_rfl)

/-- And on the spectrum `ω_n = n²` (a dispersion `k²`, as in SEL-01's first-order comparison). -/
example : FormTargets 1 (fun n : ℕ+ => ((n : ℕ) : ℝ) ^ 2) := by
  refine formTargets_of_spectrum one_pos (by simp) (fun n => ?_)
  have h : (1 : ℝ) ≤ ((n : ℕ) : ℝ) := by exact_mod_cast n.pos
  simp only [PNat.one_coe, Nat.cast_one, one_pow]
  nlinarith

/-- `select_form_electric` at other constants. -/
example : FormTargets (3 * 2 / 2) (om 5 2) :=
  (select_form_electric (by norm_num) (by norm_num) (by norm_num)).1

/-- `electric_form_not_unique`: the card's test again, `ω̃₂²/ω̃₁² = 5/2` at `L = π`, `v = 1`,
`Ω₀ = 1`, from the statement's own identity, and a second instance `n = 3`, `L = 1`, `v = 1`,
`Ω₀ = π`: `ω̃₃² − 9ω̃₁² = −8π² ≠ 0`. -/
example : restSpectrum 1 Real.pi 1 2 ^ 2 = (5 / 2) * restSpectrum 1 Real.pi 1 1 ^ 2 := by
  have h := (electric_form_not_unique Real.pi_pos one_pos one_pos one_pos).2.2.1 2
  have h1 : restSpectrum 1 Real.pi 1 1 ^ 2 = 2 := by
    unfold restSpectrum
    rw [Real.sq_sqrt (by positivity), om_one]
    norm_num
  rw [h1] at h ⊢
  norm_num at h ⊢
  linarith

example : restSpectrum 1 1 Real.pi 3 ^ 2 - ((3 : ℕ+) : ℝ) ^ 2 * restSpectrum 1 1 Real.pi 1 ^ 2 =
    -8 * Real.pi ^ 2 := by
  rw [(electric_form_not_unique one_pos one_pos one_pos Real.pi_pos).2.2.1 3]
  norm_num

end RevLeanP1

/-! ## The axioms of every declaration LEAN-P1 added -/

#print axioms PureMath.eq_of_isPreconnected_of_mem_zmultiples
#print axioms PureMath.coord_eq_of_sum_rows
#print axioms PureMath.exists_agree_ne_of_dual
#print axioms PureMath.coord_fixed_iff_mem_span
#print axioms Patterns.Spaces.turning_const_of_whole
#print axioms Patterns.Spaces.fixed_of_rowspan
#print axioms Patterns.Spaces.needed_of_dual
#print axioms Patterns.Spaces.Charge.mirror_modal
#print axioms Patterns.Spaces.Charge.evolveMode_clock
#print axioms Patterns.Spaces.Charge.clockChange_modal
#print axioms Patterns.Spaces.Charge.firstMode_readings
#print axioms Patterns.Spaces.Charge.formTargets_of_spectrum
#print axioms Patterns.Spaces.Charge.select_form_electric
#print axioms Patterns.Spaces.Charge.electric_form_not_unique
#print axioms RevLeanP1.jump_excluded
#print axioms RevLeanP1.lemma2_is_instance
/-! # REV-LEAN-P1, scratch part 2: the corrected copies elaborate; the optional statement RLP1-S1

This part follows the three modules with every COMMENT ONLY correction applied (copies made by
`corrections.py check`, never written into the root). Then the optional statement RLP1-S1, as it
would be added to `Patterns.Spaces.Charge` after `formTargets_of_spectrum`, with a member. -/

namespace Patterns.Spaces.Charge

open Patterns.Analysis.Electric

/-- **The energy controls every mode** (the control SEL-01 asks of the energy as a norm of the
state: section 1, Inputs, "the energy is a conserved norm of the state that controls the
displacement"; added beside target T7 of `FormTargets`).

In words: for every positive inertia `μ` and every spectrum `ω` whose lowest frequency is positive
and least, modal data of finite energy `E` have, at every mode `n`, `μ ω_1² |X_n|² ≤ 2E` and
`μ |V_n|² ≤ 2E`: the energy bounds every displacement and every velocity.

Pseudo code: each mode's energy is not negative, so it is at most the sum (`Summable.le_tsum`);
`ω_1² ≤ ω_n²`; the two terms of the mode's energy are not negative.

Hypotheses: `hμ`, `h1`, `hle` as in `formTargets_of_spectrum` (the inertia: P6, UNTRACED, on the
Form; the spectrum: mathematics); `hX`: the data have finite energy (the carrier).

Class: GENERAL (every positive inertia, every such spectrum, every wave of finite energy, every
mode). Gate: G3 passes the number test (the `2` and the square are produced by the mathematics); G4
no place singled out. Established physics: none touched. Einstein's objects: none tested. -/
theorem energy_controls_modes {μ : ℝ} (hμ : 0 < μ) {ω : ℕ+ → ℝ} (h1 : 0 < ω 1)
    (hle : ∀ n, ω 1 ≤ ω n) (X V : ℕ+ → ℝ × ℝ) (hX : FiniteEnergy μ ω X V) (n : ℕ+) :
    μ * ω 1 ^ 2 * nsq (X n) ≤ 2 * spectralEnergy μ ω X V ∧
      μ * nsq (V n) ≤ 2 * spectralEnergy μ ω X V := by
  have hs : Summable fun m => modeEnergy μ (ω m) (X m) (V m) := hX
  have hnn : ∀ m, 0 ≤ modeEnergy μ (ω m) (X m) (V m) := fun m => energy_nonneg hμ.le _ _ _
  have hle_n : modeEnergy μ (ω n) (X n) (V n) ≤ spectralEnergy μ ω X V :=
    hs.le_tsum n (fun m _ => hnn m)
  have hX2 : 0 ≤ nsq (X n) := by unfold nsq; positivity
  have hV2 : 0 ≤ nsq (V n) := by unfold nsq; positivity
  have hω : ω 1 ^ 2 ≤ ω n ^ 2 := by nlinarith [hle n]
  unfold modeEnergy at hle_n
  constructor
  · nlinarith [mul_le_mul_of_nonneg_left hω (mul_nonneg hμ.le hX2)]
  · nlinarith [mul_nonneg hμ.le (mul_nonneg (sq_nonneg (ω n)) hX2)]

end Patterns.Spaces.Charge

namespace RevLeanP1

open Patterns.Analysis.Electric Patterns.Spaces.Charge

/-- A member of RLP1-S1 with content: the Form at `L = π`, `v = 1`, inertia `1`, the lowest
circular wave of energy `1`: its first displacement `(1, 0)` has `μ ω_1² |X_1|² = 1 ≤ 2`. -/
example : (1 : ℝ) * om 1 Real.pi 1 ^ 2 * nsq (firstMode (1, 0) 1) ≤
    2 * spectralEnergy 1 (om 1 Real.pi) (firstMode (1, 0)) (firstMode (0, 1)) :=
  (energy_controls_modes one_pos (om_pos one_pos Real.pi_pos 1) (om_ge one_pos Real.pi_pos)
    (firstMode (1, 0)) (firstMode (0, 1))
    (firstMode_readings 1 (om 1 Real.pi) (1, 0) (0, 1)).2.1 1).1

end RevLeanP1

#print axioms Patterns.Spaces.Charge.energy_controls_modes
#print axioms Patterns.Spaces.Charge.clockChange_modal
#print axioms Patterns.Spaces.Charge.formTargets_of_spectrum
#print axioms Patterns.Spaces.turning_const_of_whole
#print axioms PureMath.coord_fixed_iff_mem_span
