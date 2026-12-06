import Mathlib
import Patterns.Analysis.Spectra
import Patterns.Analysis.Electric
import Patterns.Finite.Algebra
import ParticlePatterns.Handedness

/-! General pure-mathematics cards of HAND, MIX and INERTIA, in the order of the
batch brief. The named physical inputs are conditional identifications. All
norms, integrals, phases and constants below are exact. -/
noncomputable section
open scoped BigOperators ComplexConjugate
open Real Matrix Finset
open scoped Matrix
namespace GeneralBatch3

/-! ## attr-handedness -/

/-- HAND C5a, §§3.4–3.5. DERIVED from the involution hN by parity of the series. -/
theorem exp_involution {A : Type*} [NormedRing A] [NormedAlgebra ℂ A] [CompleteSpace A]
    (N : A) (hN : N ^ 2 = 1) (z : ℂ) :
    NormedSpace.exp (z • N) = Complex.cosh z • (1 : A) + Complex.sinh z • N := by
  have he (k : ℕ) : N ^ (2 * k) = 1 := by rw [pow_mul, hN, one_pow]
  have ho (k : ℕ) : N ^ (2 * k + 1) = N := by rw [pow_succ, he, one_mul]
  apply (NormedSpace.exp_series_hasSum_exp' (𝕂 := ℂ) (z • N)).unique
  apply HasSum.even_add_odd
  · simpa only [smul_pow, he, smul_smul, div_eq_inv_mul] using
      (Complex.hasSum_cosh z).smul_const (1 : A)
  · simpa only [smul_pow, ho, smul_smul, div_eq_inv_mul] using
      (Complex.hasSum_sinh z).smul_const N

abbrev M := Matrix (Fin 2) (Fin 2) ℂ
def spin (n : Fin 3 → ℝ) : M :=
  !![(n 2 : ℂ), (n 0 : ℂ) - (n 1 : ℂ) * Complex.I;
     (n 0 : ℂ) + (n 1 : ℂ) * Complex.I, -(n 2 : ℂ)]
def bloch (u : Fin 2 → ℂ) : Fin 3 → ℝ :=
  ![2 * ((star (u 0)) * u 1).re, 2 * ((star (u 0)) * u 1).im,
    Complex.normSq (u 0) - Complex.normSq (u 1)]

/-- HAND C1, §§3.1–3.2. UNTRACED hP4 is the rotation charge on the unit
doublet hu. hP7 gives the centre momentum in polar form with positive radius.
hP13 is the lifted action, hO is orthogonality. DERIVED for either orientation. -/
theorem handed_reading (u : Fin 2 → ℂ) (hu : Complex.normSq (u 0) + Complex.normSq (u 1) = 1)
    (Q ρ : ℝ) (hQ : 0 < Q) (hρ : 0 < ρ) (p n S S' : Fin 3 → ℝ)
    (hn : n 0 ^ 2 + n 1 ^ 2 + n 2 ^ 2 = 1) (hP7 : p = ρ • n)
    (hP4 : S = (Q/2) • bloch u) (R : Matrix (Fin 3) (Fin 3) ℝ)
    (hO : Rᵀ * R = 1) (hP13 : S' = R.det • (R *ᵥ S)) :
    p ≠ 0 ∧ (spin n).IsHermitian ∧ (spin n).trace = 0 ∧ spin n * spin n = 1 ∧
    star u ⬝ᵥ ((spin n) *ᵥ u) = (((2/Q)*(S ⬝ᵥ n) : ℝ) : ℂ) ∧
    (2/Q)*(S ⬝ᵥ n) ∈ Set.Icc (-1) 1 ∧
    (∀ e : ℂ, e^2 = 1 → ∃ v ≠ 0, spin n *ᵥ v = e • v) ∧
    (2/Q)*(S' ⬝ᵥ (R *ᵥ n)) = R.det*((2/Q)*(S ⬝ᵥ n)) := by
  have hc : (n 0 : ℂ)^2 + (n 1 : ℂ)^2 + (n 2 : ℂ)^2 = 1 := by exact_mod_cast hn
  have hS : 2/Q*(S ⬝ᵥ n) = bloch u ⬝ᵥ n := by
    rw [hP4, smul_dotProduct, smul_eq_mul]; field_simp
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · rw [hP7, ne_eq, smul_eq_zero]
    rintro (h|h)
    · exact hρ.ne' h
    · simp [h] at hn
  · ext a b; fin_cases a <;> fin_cases b <;> simp [Matrix.conjTranspose_apply, spin]
    ring
  · simp [Matrix.trace, Fin.sum_univ_two, spin]
  · ext a b
    fin_cases a <;> fin_cases b <;> simp [Matrix.mul_apply, Fin.sum_univ_two, spin]
      <;> grind +ring [Complex.I_mul_I]
  · rw [hS]; apply Complex.ext <;>
      simp [Matrix.mulVec, dotProduct, Fin.sum_univ_succ, bloch, spin,
        Complex.mul_re, Complex.mul_im, Complex.normSq_apply] <;> ring
  · have hb : (bloch u 0)^2 + (bloch u 1)^2 + (bloch u 2)^2 = 1 := by
      calc
        _ = (Complex.normSq (u 0) + Complex.normSq (u 1))^2 := by
          simp [bloch, Complex.mul_re, Complex.mul_im, Complex.normSq_apply]; ring
        _ = 1 := by rw [hu]; norm_num
    rw [hS]; simp only [Set.mem_Icc, dotProduct, Fin.sum_univ_three]
    constructor
    · nlinarith [sq_nonneg (bloch u 0+n 0), sq_nonneg (bloch u 1+n 1), sq_nonneg (bloch u 2+n 2)]
    · nlinarith [sq_nonneg (bloch u 0-n 0), sq_nonneg (bloch u 1-n 1), sq_nonneg (bloch u 2-n 2)]
  · intro e he
    have hd : (spin n - e • (1 : M)).det = 0 := by
      simp [Matrix.det_fin_two, spin]; grind +ring [Complex.I_mul_I]
    obtain ⟨v,hv,hh⟩ := Matrix.exists_mulVec_eq_zero_iff.mpr hd
    exact ⟨v,hv,sub_eq_zero.mp (by simpa only [Matrix.sub_mulVec, Matrix.smul_mulVec,
      Matrix.one_mulVec] using hh)⟩
  · rw [hP13, smul_dotProduct, smul_eq_mul, ← Matrix.vecMul_transpose R S,
      ← Matrix.dotProduct_mulVec, Matrix.mulVec_mulVec, hO, Matrix.one_mulVec]; ring

/-- HAND C2, §3.3. UNTRACED G2 is the named evolution hG2 on a continuous
clock hq. hInitial fixes its initial datum. DERIVED by an integrating factor. -/
theorem one_phase_on_any_clock {q : ℝ → ℝ} (hq : Continuous q) (ω : ℝ)
    (u : ℝ → Fin 2 → ℂ) (u₀ : Fin 2 → ℂ) (hInitial : u 0 = u₀)
    (hG2 : ∀ t j, HasDerivAt (fun x => u x j) (-Complex.I * ω * q t * u t j) t)
    (t : ℝ) : u t = Complex.exp (-Complex.I * ω * (∫ x in 0..t, q x)) • u₀ := by
  let a : ℝ → ℂ := fun x => Complex.I * ω * (∫ y in 0..x, q y)
  funext j
  have d (x : ℝ) : HasDerivAt (fun y => Complex.exp (a y) * u y j) 0 x := by
    have da := ((hq.integral_hasStrictDerivAt 0 x).hasDerivAt.ofReal_comp.const_mul
      (Complex.I * ω)).cexp
    convert da.mul (hG2 x j) using 1
    ring
  have h := is_const_of_deriv_eq_zero (fun x => (d x).differentiableAt)
    (fun x => (d x).deriv) t 0
  have h0 : a 0 = 0 := by simp [a]
  rw [h0, Complex.exp_zero, one_mul, hInitial] at h
  change u t j = Complex.exp _ * u₀ j
  rw [← h, ← mul_assoc, ← Complex.exp_add]
  simp [a, neg_mul]

namespace HandBoost

/-- Pauli matrix on a coordinate axis. -/
def sigma (i : Fin 3) : M := spin (Pi.single i 1)
/-- Half the Pauli matrix on the specified axis. -/
def J (i : Fin 3) : M := (1/2 : ℂ) • sigma i
/-- Matrix commutator. -/
def bracket (A B : M) := A * B - B * A
/-- The contraction of εᵢⱼₖ with Vₖ in the order 0,1,2. -/
def epsilonAction (V : Fin 3 → M) (i j : Fin 3) : M :=
  ![![0, V 2, -V 1], ![-V 2, 0, V 0], ![V 1, -V 0, 0]] i j

/-- DERIVED classification of all triples of complex two-by-two matrices satisfying the two bracket systems. -/
theorem generator_pairs (K : Fin 3 → M)
    (hJ : ∀ i j, bracket (J i) (K j) = Complex.I • epsilonAction K i j)
    (hK : ∀ i j, bracket (K i) (K j) = -Complex.I • epsilonAction J i j) :
    (∀ i, K i = Complex.I • J i) ∨ (∀ i, K i = -Complex.I • J i) := by
  have hz := hJ 2 2
  have h01 := congrFun (congrFun hz 0) 1
  have h10 := congrFun (congrFun hz 1) 0
  norm_num [epsilonAction, J, sigma, spin, Pi.single_apply, bracket, Matrix.mul_apply,
    Fin.sum_univ_two] at h01 h10
  simp [Matrix.vecMul, dotProduct, Fin.sum_univ_two] at h01 h10
  have ht := congrArg Matrix.trace (hJ 0 1)
  simp only [bracket, Matrix.trace_sub, Matrix.trace_mul_comm (J 0) (K 1), sub_self,
    Matrix.trace_smul] at ht
  simp [epsilonAction, Matrix.trace, Fin.sum_univ_two] at ht
  let c := K 2 0 0
  have hZ : K 2 = c • sigma 2 := by
    ext a b
    fin_cases a <;> fin_cases b <;> simp [sigma, spin, c] <;> grind +ring
  have hX := hJ 1 2
  have hY := hJ 0 2
  rw [hZ] at hX hY
  have hxy : ∀ i : Fin 3, K i = c • sigma i := by
    intro i
    fin_cases i
    · ext a b
      have h := congrFun (congrFun hX a) b
      fin_cases a <;> fin_cases b <;>
        norm_num [epsilonAction, bracket, J, sigma, spin, Pi.single_apply,
          Matrix.mul_apply, Fin.sum_univ_two] at h ⊢ <;> grind +ring [Complex.I_mul_I]
    · ext a b
      have h := congrFun (congrFun hY a) b
      fin_cases a <;> fin_cases b <;>
        norm_num [epsilonAction, bracket, J, sigma, spin, Pi.single_apply,
          Matrix.mul_apply, Fin.sum_univ_two] at h ⊢ <;> grind +ring [Complex.I_mul_I]
    · exact hZ
  have hh := congrFun (congrFun (hK 0 1) 0) 0
  rw [hxy 0, hxy 1] at hh
  norm_num [epsilonAction, bracket, J, sigma, spin, Pi.single_apply, Matrix.mul_apply,
    Fin.sum_univ_two] at hh
  have hsign : (c - Complex.I/2) * (c + Complex.I/2) = 0 := by
    grind +ring [Complex.I_mul_I]
  rcases mul_eq_zero.mp hsign with hs | hs
  · left
    intro i
    rw [hxy, J, smul_smul, sub_eq_zero.mp hs]
    congr 1
    ring
  · right
    intro i
    rw [hxy, J, smul_smul]
    congr 1
    grind +ring
/-- DERIVED direct substitution of either common sign into both bracket systems. -/
theorem generator_examples (s : ℂ) (hs : s^2 = -1) (i j : Fin 3) :
    bracket (J i) (s • J j) = Complex.I • epsilonAction (fun k ↦ s • J k) i j ∧
    bracket (s • J i) (s • J j) = -Complex.I • epsilonAction J i j := by
  constructor <;> ext a b <;> fin_cases i <;> fin_cases j <;> fin_cases a <;> fin_cases b <;>
    norm_num [epsilonAction, bracket, J, sigma, spin, Pi.single_apply, Matrix.mul_apply, Fin.sum_univ_two] <;>
    grind +ring [Complex.I_mul_I]
open scoped MatrixOrder ComplexOrder
/-- Congruence action of a frame matrix on a Hermitian matrix. -/
def push (A P : M) := A * P * Aᴴ
/-- Finite doublet map constructed from the positive square roots at the two frames. -/
def W (A P : M) := (CFC.sqrt (push A P))⁻¹ * A * CFC.sqrt P
/-- DERIVED preservation of the unit determinant under a determinant-one congruence. -/
theorem push_det (A P : M) (hA : A.det = 1) (hP : P.det = 1) :
    (push A P).det = 1 := by simp [push, Matrix.det_mul, Matrix.det_conjTranspose, hA, hP]
/-- DERIVED determinant of the positive square root. -/
theorem root_det (P : M) (hp : P.PosSemidef) (hd : P.det = 1) : (CFC.sqrt P).det = 1 := by
  rw [hp.det_sqrt, hd, RCLike.sqrt_one]
/-- DERIVED special unitarity of the doublet map for a positive determinant-one matrix. -/
theorem W_special (A P : M) (hp : P.PosSemidef) (hA : A.det = 1) (hP : P.det = 1) :
    W A P ∈ Matrix.specialUnitaryGroup (Fin 2) ℂ := by
  let Q := push A P
  have hq : Q.PosSemidef := hp.mul_mul_conjTranspose_same A
  have hdq := root_det Q hq (push_det A P hA hP)
  have hunit : IsUnit (CFC.sqrt Q).det := hdq ▸ isUnit_one
  have hL : (CFC.sqrt P)ᴴ = CFC.sqrt P := (CFC.sqrt_nonneg P).posSemidef.isHermitian.eq
  have hL' : (CFC.sqrt Q)ᴴ = CFC.sqrt Q := (CFC.sqrt_nonneg Q).posSemidef.isHermitian.eq
  apply Matrix.mem_specialUnitaryGroup_iff.mpr
  constructor
  · apply Matrix.mem_unitaryGroup_iff.mpr
    change (((CFC.sqrt Q)⁻¹ * A) * CFC.sqrt P) * (((CFC.sqrt Q)⁻¹ * A) * CFC.sqrt P)ᴴ = 1
    simp only [Matrix.conjTranspose_mul, Matrix.conjTranspose_nonsing_inv, hL, hL']
    calc
      _ = (CFC.sqrt Q)⁻¹ * (A * ((CFC.sqrt P)^2) * Aᴴ) * (CFC.sqrt Q)⁻¹ := by
        simp only [sq, Matrix.mul_assoc]
      _ = (CFC.sqrt Q)⁻¹ * (CFC.sqrt Q * CFC.sqrt Q) * (CFC.sqrt Q)⁻¹ := by
        rw [CFC.sq_sqrt P hp.nonneg, ← sq, CFC.sq_sqrt Q hq.nonneg]
        rfl
      _ = 1 := by simp only [← Matrix.mul_assoc, Matrix.nonsing_inv_mul _ hunit,
          Matrix.one_mul, Matrix.mul_nonsing_inv _ hunit]
  · change (((CFC.sqrt Q)⁻¹ * A) * CFC.sqrt P).det = 1
    simp [Matrix.det_mul, Matrix.det_nonsing_inv, hdq, hA, root_det P hp hP]
/-- DERIVED ordered composition of the doublet maps. -/
theorem W_comp (B A P : M) (hp : P.PosSemidef) (hA : A.det = 1) (hP : P.det = 1) :
    W (B * A) P = W B (push A P) * W A P := by
  have he : push (B * A) P = push B (push A P) := by
    simp [push, Matrix.mul_assoc]
  have hd := root_det _ (hp.mul_mul_conjTranspose_same A) (push_det A P hA hP)
  have hu : IsUnit (CFC.sqrt (push A P)).det := hd ▸ isUnit_one
  simp only [W, he]
  symm
  calc
    _ = (CFC.sqrt (push B (push A P)))⁻¹ * B *
        (CFC.sqrt (push A P) * (CFC.sqrt (push A P))⁻¹) * A * CFC.sqrt P := by
          simp only [Matrix.mul_assoc]
    _ = _ := by simp only [Matrix.mul_nonsing_inv _ hu, Matrix.mul_one, Matrix.mul_assoc]
open scoped MatrixOrder ComplexOrder Matrix.Norms.L2Operator
/-- Exponential along a fixed matrix axis, with real rapidity parameter. -/
def axisExp (N : M) (t : ℝ) : M := NormedSpace.exp (t • N)
/-- DERIVED composition along one matrix axis. -/
theorem axisExp_add (N : M) (t r : ℝ) : axisExp N (t + r) = axisExp N t * axisExp N r := by
  unfold axisExp
  rw [add_smul, Matrix.exp_add_of_commute _ _ (((Commute.refl N).smul_left t).smul_right r)]
/-- DERIVED positivity of an exponential of a Hermitian matrix. -/
theorem axisExp_pos (N : M) (hN : N.IsHermitian) (t : ℝ) : 0 ≤ axisExp N t := by
  exact ((hN.smul (IsSelfAdjoint.all t)).isSelfAdjoint).exp_nonneg
/-- DERIVED positive square root at half rapidity. -/
theorem axisExp_root (N : M) (hN : N.IsHermitian) (t : ℝ) :
    CFC.sqrt (axisExp N t) = axisExp N (t/2) := by
  apply (CFC.sqrt_eq_iff _ _ (axisExp_pos N hN _) (axisExp_pos N hN _)).mpr
  rw [← axisExp_add, show t/2 + t/2 = t by ring]
/-- DERIVED identity action on the doublet for successive positive collinear boosts. -/
theorem axisExp_collinear (N : M) (hN : N.IsHermitian) (t r : ℝ) :
    W (axisExp N (r/2)) (axisExp N t) = 1 := by
  have hh : (axisExp N (r/2))ᴴ = axisExp N (r/2) :=
    (axisExp_pos N hN _).posSemidef.isHermitian.eq
  have hp : push (axisExp N (r/2)) (axisExp N t) = axisExp N (r+t) := by
    rw [push, hh, ← axisExp_add, ← axisExp_add]
    congr 1
    ring
  rw [W, hp, axisExp_root _ hN, axisExp_root _ hN, Matrix.mul_assoc, ← axisExp_add,
    show r / 2 + t / 2 = (r+t)/2 by ring]
  exact Matrix.nonsing_inv_mul _ ((Matrix.isUnit_iff_isUnit_det _).mp (Matrix.isUnit_exp _))
/-- The energy and momentum coefficients of the Hermitian matrix P in rapidity coordinates.
Here k is C times the magnitude of the momentum along the unit axis N. -/
def momentumMatrix (H E k : ℝ) (N : M) : M :=
  ((H/E : ℝ) : ℂ) • (1 : M) + ((k/E : ℝ) : ℂ) • N

/-- HAND C3, §§3.2–3.4. DERIVED infinitesimal classification and finite positive-root action.
The brackets hJ and hK are IMPORT P6 when identified as the Lorentz generators.
The IMPORT P6 frame action is hP6. M1 (UNTRACED) identifies the doublet on which the
action is read. The rapidity data hH and hk identify H/E and C|p|/E with cosh η and sinh η. -/
theorem two_boost_actions (K : Fin 3 → M)
    (hJ : ∀ i j, bracket (J i) (K j) = Complex.I • epsilonAction K i j)
    (hK : ∀ i j, bracket (K i) (K j) = -Complex.I • epsilonAction J i j)
    (n : Fin 3 → ℝ) (hn : n 0^2 + n 1^2 + n 2^2 = 1)
    (H E k η : ℝ) (_hE : 0 < E) (hH : H/E = Real.cosh η) (hk : k/E = Real.sinh η)
    (P' A : M) (hA : A.det = 1) (hP6 : P' = push A (momentumMatrix H E k (spin n))) :
    let P := momentumMatrix H E k (spin n)
    ((∀ i, K i = Complex.I • J i) ∨ (∀ i, K i = -Complex.I • J i)) ∧
    P.PosDef ∧ P.det = 1 ∧ CFC.sqrt P = axisExp (spin n) (η/2) ∧
    (CFC.sqrt P')⁻¹ * A * CFC.sqrt P ∈ Matrix.specialUnitaryGroup (Fin 2) ℂ ∧
    ∀ B : M, W (B * A) P = W B P' * W A P := by
  dsimp only
  let N := spin n
  have hN : N.IsHermitian := by
    ext a b
    fin_cases a <;> fin_cases b <;> simp [N, Matrix.conjTranspose_apply, spin]
    ring
  have hc : (n 0 : ℂ)^2 + (n 1 : ℂ)^2 + (n 2 : ℂ)^2 = 1 := by exact_mod_cast hn
  have hsq : N ^ 2 = 1 := by
    ext a b
    fin_cases a <;> fin_cases b <;> simp [N, sq, Matrix.mul_apply, Fin.sum_univ_two, spin]
      <;> grind +ring [Complex.I_mul_I]
  have he : momentumMatrix H E k N = axisExp N η := by
    rw [momentumMatrix, hH, hk, axisExp, RCLike.real_smul_eq_coe_smul (K := ℂ),
      exp_involution _ hsq, Complex.ofReal_cosh, Complex.ofReal_sinh]
    rfl
  have hd : (momentumMatrix H E k N).det = 1 := by
    have hcs : (Real.cosh η : ℂ)^2 - (Real.sinh η : ℂ)^2 = 1 := by
      exact_mod_cast Real.cosh_sq_sub_sinh_sq η
    simp [momentumMatrix, N, spin, Matrix.det_fin_two, hH, hk]
    rw [Complex.ofReal_cosh, Complex.ofReal_sinh] at hcs
    grind +ring [Complex.I_mul_I]
  have hpos : (momentumMatrix H E k N).PosSemidef := he ▸ (axisExp_pos N hN η).posSemidef
  refine ⟨generator_pairs K hJ hK, hpos.posDef_iff_det_ne_zero.mpr (hd ▸ one_ne_zero),
    hd, he ▸ axisExp_root N hN η, ?_, ?_⟩
  · rw [hP6]
    exact W_special _ _ hpos hA hd
  · intro B
    rw [hP6]
    exact W_comp _ _ _ hpos hA hd

/-- Instance of `two_boost_actions`: the two common choices ±i both satisfy the brackets. -/
theorem opposite_generator_test (i j : Fin 3) :
    ∀ s ∈ ({Complex.I, -Complex.I} : Set ℂ),
    bracket (J i) (s • J j) = Complex.I • epsilonAction (fun k ↦ s • J k) i j ∧
    bracket (s • J i) (s • J j) = -Complex.I • epsilonAction J i j := by
  intro s hs
  apply generator_examples
  rcases hs with rfl | hs
  · exact Complex.I_sq
  · rcases Set.mem_singleton_iff.mp hs with rfl
    rw [neg_sq, Complex.I_sq]

/-- Instance of `two_boost_actions`: the positive collinear lift gives the identity on every
Hermitian axis, including both signs of the rapidity and the rest value zero. -/
theorem collinear_test (N : M) (hN : N.IsHermitian) (t r : ℝ) :
    W (axisExp N (r/2)) (axisExp N t) = 1 := axisExp_collinear N hN t r

end HandBoost

/-- HAND C5(i,iii,iv), §§3.5,3.8. DERIVED eigenline norm at every scale,
unpolarized share, equal-strength amplitudes and rationalized opposite share.
hEig is the eigenline, hs and hl the signs, hN the involution. hEqual compares
the two strengths. hε is the occupied energy-ratio domain. The event reading
uses UNTRACED P15(b), and its neutrino identification uses UNTRACED P15(c). -/
theorem boosted_shares {E : Type*} [NormedAddCommGroup E] [NormedSpace ℂ E] [CompleteSpace E]
    (N : E →L[ℂ] E) (hN : N^2 = 1) (u : E) (s l η : ℝ)
    (hs : s = 1 ∨ s = -1) (hl : l = 1 ∨ l = -1) (hEig : N u = (l:ℂ) • u)
    (F plus minus : ℂ) (hEqual : ‖plus‖ = ‖minus‖) (ε : ℝ) (hε : ε ∈ Set.Ioc 0 1) :
    ‖(NormedSpace.exp (((s*η/2 : ℝ):ℂ) • N)) u‖^2 = exp (s*l*η)*‖u‖^2 ∧
    exp (s*l*η)/(exp (s*l*η)+exp (-(s*l*η))) = (1+s*l*tanh η)/2 ∧
    ‖F*plus‖^2 = ‖F*minus‖^2 ∧
    (1-√(1-ε^2))/2 = ε^2/(2*(1+√(1-ε^2))) ∧ 0 < (1-√(1-ε^2))/2 := by
  have boost (t : ℝ) : ‖NormedSpace.exp ((t:ℂ) • N) u‖^2 = exp (2*l*t)*‖u‖^2 := by
    rw [exp_involution N hN, add_apply]
    simp only [smul_apply, one_apply_eq_self, hEig, smul_smul]
    rw [← add_smul]
    have h : Complex.cosh t + Complex.sinh t * (l:ℂ) = Complex.exp ((l*t:ℝ):ℂ) := by
      rcases hl with rfl|rfl
      · simp [Complex.cosh_add_sinh]
      · simp [← sub_eq_add_neg, Complex.cosh_sub_sinh]
    rw [h, ← Complex.ofReal_exp, norm_smul, Complex.norm_real, Real.norm_eq_abs,
      abs_of_pos (exp_pos _), mul_pow, sq (exp _), ← exp_add]
    congr 2; ring
  refine ⟨?_, ?_, by simp [hEqual], ?_, ?_⟩
  · rw [boost]; congr 2; ring
  · rcases hs with rfl|rfl <;> rcases hl with rfl|rfl <;>
      simp only [one_mul, neg_one_mul, neg_neg, tanh_eq] <;>
      field_simp [show 0 < exp η+exp (-η) by positivity,
        show 0 < exp (-η)+exp η by positivity] <;> ring
  all_goals
    have hsqrt := Real.sq_sqrt (show 0 ≤ 1-ε^2 by nlinarith [hε.1,hε.2])
    have hpos := Real.sqrt_nonneg (1-ε^2)
  · field_simp; nlinarith
  · nlinarith [sq_pos_of_pos hε.1]

/-- DERIVED correction to C5(i) if a unit eigenvector is omitted. Zero is a
solution of the eigenvector equation and its squared norm after a boost is zero. -/
theorem boost_zero_input {E : Type*} [NormedAddCommGroup E] [NormedSpace ℂ E]
    (B : E →L[ℂ] E) (t : ℝ) : ‖B 0‖^2 ≠ exp t := by simpa only [map_zero, norm_zero, zero_pow (by decide : 2 ≠ 0)] using (exp_pos t).ne

namespace HandResponse

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
open scoped ComplexInnerProductSpace
/-- Sum of the two squared source norms. -/
def strength (u v : E) := ‖u‖^2 + ‖v‖^2
/-- Signed difference of source strengths divided by their sum. -/
def gain (u v : E) := (‖v‖^2 - ‖u‖^2) / strength u v
/-- Real part of the source correlation, normalized by total source strength. -/
def overlap (u v : E) := 2 * (inner ℂ u v).re / strength u v
/-- HAND C5, §§3.4–3.5. M1 (UNTRACED) identifies this squared norm as the reading under the two boost weights. -/
def intensity (u v : E) (t : ℝ) := ‖(Real.exp (-t/2) : ℂ) • u + (Real.exp (t/2) : ℂ) • v‖^2
/-- The response curve in the speed variable β. -/
def response (G b β : ℝ) := G * β / (1 + b * Real.sqrt (1 - β^2))
/-- DERIVED expansion of the squared norm on an arbitrary complex inner product space. -/
theorem intensity_formula (u v : E) (t : ℝ) :
    intensity u v t = Real.exp (-t) * ‖u‖^2 + 2 * (inner ℂ u v).re + Real.exp t * ‖v‖^2 := by
  have he (x : ℝ) : Real.exp (x/2)^2 = Real.exp x := by
    rw [sq, ← Real.exp_add, show x / 2 + x / 2 = x by ring]
  have hcross : Real.exp (-t/2) * Real.exp (t/2) = 1 := by
    rw [← Real.exp_add, show -t / 2 + t / 2 = 0 by ring, Real.exp_zero]
  rw [intensity, norm_add_sq (𝕜 := ℂ)]
  simp only [inner_smul_left, inner_smul_right, norm_smul, Complex.norm_real, Real.norm_eq_abs,
    abs_of_pos (Real.exp_pos _), mul_pow, he, RCLike.re_to_complex, Complex.conj_ofReal,
    Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im, zero_mul,
    sub_zero]
  grind +ring
/-- DERIVED parameter disk from the complex Cauchy–Schwarz inequality. -/
theorem gain_disk (u v : E) (hs : 0 < strength u v) :
    gain u v ^ 2 + overlap u v ^ 2 ≤ 1 := by
  have ha : |(inner ℂ u v).re| ≤ ‖u‖ * ‖v‖ :=
    (Complex.abs_re_le_norm _).trans (norm_inner_le_norm _ _)
  have hh := sq_le_sq' (neg_le_of_abs_le ha) (le_of_abs_le ha)
  rw [gain, overlap, div_pow, div_pow, ← add_div, div_le_one (by positivity : 0 < strength u v ^ 2)]
  unfold strength
  nlinarith

/-- DERIVED exact zero-total cases. The normalized share is undefined at these inputs. -/
theorem total_zero (u v : E) (t : ℝ) :
    intensity u v t + intensity u v (-t) = 0 ↔
    ((u = 0 ∧ v = 0) ∨ (t = 0 ∧ u + v = 0)) := by
  by_cases h : t = 0
  · subst t
    simp [intensity]
    rintro rfl rfl
    simp
  have hex : Real.exp (-t/2) ≠ Real.exp (t/2) := fun he ↦ h (by
    have := Real.exp_injective he
    linarith)
  have hsum : (Real.exp (-t/2) : ℂ) + (Real.exp (t/2) : ℂ) ≠ 0 := by
    exact_mod_cast (by positivity : Real.exp (-t/2) + Real.exp (t/2) ≠ 0)
  constructor
  · intro hh
    have hp : intensity u v t = 0 := by
      have : 0 ≤ intensity u v (-t) := sq_nonneg _
      have : 0 ≤ intensity u v t := sq_nonneg _
      linarith
    have hm : intensity u v (-t) = 0 := by linarith
    simp only [intensity, sq_eq_zero_iff, norm_eq_zero, neg_neg] at hp hm
    have hf : ((Real.exp (-t/2) : ℂ) + (Real.exp (t/2) : ℂ)) • (u + v) = 0 := by
      simp only [smul_add, add_smul]
      linear_combination (norm := abel) hp + hm
    have hh' : u + v = 0 := (smul_eq_zero.mp hf).resolve_left hsum
    have huv : v = -u := eq_neg_of_add_eq_zero_right hh'
    have hf' : ((Real.exp (-t/2) : ℂ) - (Real.exp (t/2) : ℂ)) • u = 0 := by
      rw [sub_smul, sub_eq_add_neg]
      rw [huv, smul_neg] at hp
      exact hp
    have hu : u = 0 := (smul_eq_zero.mp hf').resolve_left (sub_ne_zero.mpr (by exact_mod_cast hex))
    exact Or.inl ⟨hu, by simp [huv, hu]⟩
  · rintro (⟨rfl,rfl⟩ | ⟨hh, _⟩)
    · simp [intensity]
    · contradiction
/-- DERIVED positive square-root conversion from rapidity to speed. -/
theorem beta_complement (t : ℝ) :
    Real.sqrt (1 - Real.tanh t ^ 2) = 1 / Real.cosh t := by
  have hc := Real.cosh_pos t
  have he : 1 - Real.tanh t ^ 2 = (1 / Real.cosh t)^2 := by
    rw [Real.tanh_eq_sinh_div_cosh]
    field_simp
    nlinarith [Real.cosh_sq_sub_sinh_sq t]
  rw [he, Real.sqrt_sq (by positivity)]
/-- HAND C5, §§3.4–3.5. DERIVED normalized signed reading for the M1 (UNTRACED) intensity. P15(b) (UNTRACED) is the source identification when the reading is used as a physical share. hI states the exact nonzero normalization domain. -/
theorem response_formula (u v : E) (t : ℝ) (hs : 0 < strength u v)
    (hI : intensity u v t + intensity u v (-t) ≠ 0) :
    (intensity u v t - intensity u v (-t)) / (intensity u v t + intensity u v (-t)) =
    response (gain u v) (overlap u v) (Real.tanh t) := by
  have hdiff : intensity u v t - intensity u v (-t) =
      2 * Real.sinh t * (‖v‖^2 - ‖u‖^2) := by
    rw [intensity_formula, intensity_formula, neg_neg, Real.sinh_eq]
    ring
  have hsum : intensity u v t + intensity u v (-t) =
      2 * (strength u v * Real.cosh t + 2 * (inner ℂ u v).re) := by
    rw [intensity_formula, intensity_formula, Real.cosh_eq, strength, neg_neg]
    ring
  have hz : strength u v * Real.cosh t + 2 * (inner ℂ u v).re ≠ 0 :=
    fun he ↦ hI (by rw [hsum, he, mul_zero])
  have hc := Real.cosh_pos t
  have hd : 1 + (2 * (inner ℂ u v).re / strength u v) * (1 / Real.cosh t) ≠ 0 := by
    intro he
    apply hz
    field_simp at he
    linarith
  rw [hdiff, hsum, response, beta_complement, Real.tanh_eq_sinh_div_cosh, gain, overlap]
  field_simp
/-- HAND C5, §3.5. DERIVED characterization on any nondegenerate physical speed interval. -/
theorem response_rigidity (G b l r : ℝ) (hl : 0 ≤ l) (hr : r ≤ 1) (hlr : l < r) :
    (∀ β ∈ Set.Ioo l r, response G b β = -β) ↔ G = -1 ∧ b = 0 := by
  constructor
  · intro h
    let x := (2*l + r)/3
    let y := (l + 2*r)/3
    have hx : x ∈ Set.Ioo l r := ⟨by dsimp [x]; linarith, by dsimp [x]; linarith⟩
    have hy : y ∈ Set.Ioo l r := ⟨by dsimp [y]; linarith, by dsimp [y]; linarith⟩
    have hxy : x < y := by dsimp [x,y]; linarith
    have hx' := hl.trans_lt hx.1
    have hy' := hl.trans_lt hy.1
    have hcalc (z : ℝ) (hz : z ∈ Set.Ioo l r) :
        G = -(1 + b * Real.sqrt (1 - z^2)) := by
      have eq := h z hz
      have hp := hl.trans_lt hz.1
      unfold response at eq
      have hd : 1 + b * Real.sqrt (1-z^2) ≠ 0 := by
        intro hd
        rw [hd, div_zero] at eq
        linarith
      have hh := (div_eq_iff hd).mp eq
      exact (mul_left_cancel₀ hp.ne' (show z * G = z * -(1 + b * Real.sqrt (1-z^2)) by linarith))
    have hne : Real.sqrt (1-y^2) < Real.sqrt (1-x^2) := by
      apply Real.sqrt_lt_sqrt
      · nlinarith [mul_nonneg (sub_nonneg.mpr (hy.2.le.trans hr)) (show 0 ≤ 1+y by linarith)]
      · nlinarith [mul_pos (sub_pos.mpr hxy) (show 0 < x+y by linarith)]
    have hb : b * (Real.sqrt (1-x^2) - Real.sqrt (1-y^2)) = 0 := by
      linarith [hcalc x hx, hcalc y hy]
    have hb' := (mul_eq_zero.mp hb).resolve_right (sub_ne_zero.mpr hne.ne')
    exact ⟨by simpa [hb'] using hcalc x hx, hb'⟩
  · rintro ⟨rfl,rfl⟩ β hβ
    simp [response]

end HandResponse

open ParticlePatterns.Handedness
open ParticlePatterns.AntiParityDecide (phaseFactor)

/-- HAND C6, §3.7. UNTRACED JOINT-CLOCK identifies the product in phaseFactor.
DERIVED for every nonzero k, including the distinction of the two lifts. -/
theorem time_lifts_general (w k : ℂ) (hk : k ≠ 0) (t : ℝ) :
    phaseFactor ((-w)/k) k t = phaseFactor w 1 (-t) ∧
    phaseFactor (w/k) (-k) t = phaseFactor w 1 (-t) ∧ -k ≠ k := by
  have negTime : phaseFactor (-w) 1 t = phaseFactor w 1 (-t) := by
    unfold phaseFactor
    push_cast
    congr 1
    ring
  refine ⟨(clock_rephase _ _ hk t).trans negTime, ?_, ?_⟩
  · unfold phaseFactor
    rw [mul_neg, div_mul_cancel₀ _ hk, mul_one]
    push_cast
    congr 1
    ring
  · intro h
    exact hk (by linear_combination (norm := ring_nf) -h / 2)

/-- HAND C8, §3.6. DERIVED on every involution hInv. false denotes +1.
The leading mirror symmetry (UNTRACED LEADING-CP when applied) is the left side. -/
theorem mirror_form_general {Λ : Type*} (rev : Λ → Λ) (hInv : Function.Involutive rev)
    (W : Bool → Λ → ℝ) :
    (∀ s l, W (!s) (rev l) = W s l) ↔ ∃ m b : Λ → ℝ,
      (∀ l, m (rev l) = m l) ∧ (∀ l, b (rev l) = -b l) ∧
      ∀ s l, W s l = m l + (if s then -1 else 1) * b l := by
  constructor
  · intro h
    refine ⟨fun l => (W false l + W false (rev l))/2,
      fun l => (W false l - W false (rev l))/2, ?_, ?_, ?_⟩
    · intro l; dsimp; rw [hInv]; ring
    · intro l; dsimp; rw [hInv]; ring
    · intro s l; cases s <;> simp only [Bool.false_eq_true, ↓reduceIte]
      · ring
      · rw [← h true l]; simp; ring
  · rintro ⟨m,b,hm,hb,h⟩ s l
    rw [h, h, hm, hb]; cases s <;> simp

/-- HAND C9. The maximal multiplet is realized on the symmetric power of
2J doublets. For an arbitrary spin measurement axis, w gives its diagonal
weights in that product basis. The electron and its triplet partner occupy
distinct slots e and l. UNTRACED hP14b places the channel in this multiplet.
DERIVED exchange equality, triplet and electron projections, and coefficient
of the normalized parent polarization. No division by its expectation. -/
theorem wu_from_polarization {n : ℕ} (e l : Fin n) (_hel : e ≠ l)
    (w : (Fin n → Bool) → ℝ)
    (hP14b : ∀ (p : Equiv.Perm (Fin n)) x, w (x ∘ p) = w x)
    (P : ℝ) :
    let pol := fun i : Fin n => ∑ x : Fin n → Bool, w x * (if x i then 1 else -1)
    let J : ℝ := n/2
    let parent := (∑ i, pol i)/2
    let triplet := (pol e + pol l)/2
    triplet = parent/J ∧ pol e = parent/J ∧
    (J*(J+1)+2-(J-1)*J)/2 = J+1 ∧
    (P * ((J*(J+1)+2-(J-1)*J)/2) / (J*(J+1))) * J = P := by
  let pol := fun i : Fin n => ∑ x : Fin n → Bool, w x * (if x i then 1 else -1)
  have same (i : Fin n) : pol i = pol e := by
    let p := Equiv.swap e i
    let T := Equiv.arrowCongr p (Equiv.refl Bool)
    have h := T.sum_comp (fun x : Fin n → Bool => w x * (if x e then 1 else -1))
    simpa [T, p, Equiv.arrowCongr, Function.comp_def, pol,
      show ∀ x, w (fun k => x ((Equiv.swap e i) k)) = w x from hP14b (Equiv.swap e i)] using h
  have hs : ∑ i, pol i = n * pol e := by simp [same]
  have hn : (0:ℝ) < n := by exact_mod_cast Nat.zero_lt_of_lt e.isLt
  change (pol e + pol l)/2 = ((∑ i, pol i)/2)/(n/2:ℝ) ∧ _
  dsimp only
  change _ ∧ pol e = ((∑ i, pol i)/2)/(n/2:ℝ) ∧ _
  rw [hs, same l]
  constructor
  · field_simp; ring
  constructor
  · field_simp
  constructor
  · ring
  · field_simp [show (n:ℝ)/2+1 ≠ 0 by positivity]; ring

/-- Instance of `exp_involution`. DERIVED boost and phase substitutions of C5a. -/
theorem exponential_tests {A : Type*} [NormedRing A] [NormedAlgebra ℂ A] [CompleteSpace A]
    (N : A) (hN : N^2=1) (s η t : ℝ) :
    let F := fun z : ℂ => NormedSpace.exp (z • N) =
      Complex.cosh z • (1:A) + Complex.sinh z • N
    F (s*η/2) ∧ F (-Complex.I*t/2) := ⟨exp_involution N hN _,exp_involution N hN _⟩

/-- Instance of `handed_reading`. DERIVED signs for a mirror and a rotation
on the same UNTRACED P4/P7/P13 data. The determinant fixes the orientation. -/
theorem handed_orientations (u : Fin 2 → ℂ) (hu : Complex.normSq (u 0)+Complex.normSq (u 1)=1)
    (Q ρ : ℝ) (hQ : 0<Q) (hρ : 0<ρ) (p n S S' : Fin 3 → ℝ)
    (hn : n 0^2+n 1^2+n 2^2=1) (hP7 : p=ρ • n) (hP4 : S=(Q/2) • bloch u)
    (R : Matrix (Fin 3) (Fin 3) ℝ) (hO : Rᵀ*R=1) (hP13 : S'=R.det • (R *ᵥ S)) :
    (R.det = -1 → (2/Q)*(S' ⬝ᵥ (R *ᵥ n)) = -((2/Q)*(S ⬝ᵥ n))) ∧
    (R.det = 1 → (2/Q)*(S' ⬝ᵥ (R *ᵥ n)) = (2/Q)*(S ⬝ᵥ n)) := by
  have h := (handed_reading u hu Q ρ hQ hρ p n S S' hn hP7 hP4 R hO hP13).2.2.2.2.2.2.2
  constructor <;> intro hd <;> simpa [hd] using h

/-- Instance of `one_phase_on_any_clock`. DERIVED for any constant rate and
the same UNTRACED G2 evolution. -/
theorem constant_clock (q ω : ℝ) (u : ℝ → Fin 2 → ℂ)
    (hG2 : ∀ t j, HasDerivAt (fun x => u x j) (-Complex.I * ω * q * u t j) t) (t : ℝ) :
    u t = Complex.exp (-Complex.I * ω * (t*q : ℝ)) • u 0 := by
  simpa using one_phase_on_any_clock (q := fun _ => q) continuous_const ω u (u 0) rfl hG2 t

/-- Instance of `boosted_shares`. DERIVED negative branch on a unit input.
UNTRACED P15(b) identifies the output bins. -/
theorem negative_branch {E : Type*} [NormedAddCommGroup E] [NormedSpace ℂ E] [CompleteSpace E]
    (N : E →L[ℂ] E) (hN : N^2=1) (u : E) (hu : ‖u‖=1) (l η : ℝ)
    (hl : l=1 ∨ l= -1) (hEig : N u = (l:ℂ) • u) :
    ‖(NormedSpace.exp (((-η/2 : ℝ):ℂ) • N)) u‖^2 = exp (-l*η) ∧
    exp (-l*η)/(exp (-l*η)+exp (l*η)) = (1-l*tanh η)/2 := by
  have h := boosted_shares N hN u (-1) l η (Or.inr rfl) hl hEig 1 1 1 rfl 1 (by constructor <;> norm_num)
  exact ⟨by simpa [hu] using h.1, by simpa [sub_eq_add_neg] using h.2.1⟩

/-- Instance of `time_lifts_general`. DERIVED quarter-clock test, UNTRACED JOINT-CLOCK. -/
theorem quarter_lifts (s : Bool) (w : ℂ) (t : ℝ) :
    phaseFactor ((-w)/quarter s) (quarter s) t = phaseFactor w 1 (-t) ∧
    phaseFactor (w/quarter s) (quarter (!s)) t = phaseFactor w 1 (-t) ∧
    quarter (!s) ≠ quarter s := by
  rw [(quarter_conjugation s).1]
  exact time_lifts_general w _ (quarter_ne_zero s) t

/-- Instance of `mirror_form_general`. DERIVED two-bin form of HAND-1,
with UNTRACED LEADING-CP as the left side. -/
theorem two_bin_form (W : Bool → Bool → ℝ) :
    (∀ s l, W (!s) (!l) = W s l) ↔ ∃ m b : ℝ,
      ∀ s l, W s l = m + (if s = l then b else -b) := by
  have h := mirror_form_general Bool.not (by intro b; cases b <;> rfl) W
  constructor
  · intro hs
    obtain ⟨m,b,hm,hb,hw⟩ := h.mp hs
    refine ⟨m false,b false,?_⟩
    have hm' := hm false
    have hb' := hb false
    simp only [Bool.not_false] at hm' hb'
    intro s l; rw [hw]; cases s <;> cases l <;> simp [hm',hb']
  · rintro ⟨m,b,h⟩ s l; rw [h,h]; cases s <;> cases l <;> rfl

/-- Instance of `wu_from_polarization`. The J=5, J_f=4 channel gives
the exact factor 1/5 on UNTRACED hP14b. Nuclear spin assignment IMPORT in HAND. -/
theorem wu_five (w : (Fin 10 → Bool) → ℝ)
    (hP14b : ∀ (p : Equiv.Perm (Fin 10)) x, w (x ∘ p) = w x) :
    let pol := fun i : Fin 10 => ∑ x : Fin 10 → Bool, w x * (if x i then 1 else -1)
    pol 0 = ((∑ i, pol i)/2)/5 := by
  convert (wu_from_polarization (0:Fin 10) 1 (by decide) w hP14b 0).2.1 using 2
  norm_num

/-! ## attr-mixing -/

namespace Modes
open Filter

abbrev V := ℝ × ℝ
abbrev State := V × V

def det (x p : V) : ℝ := x.1*p.2-x.2*p.1
def J (z : State) : ℝ := det z.1 z.2
def rate (z w : State) : ℝ := det w.1 z.2 + det z.1 w.2

theorem hasDerivAt_J {z : ℝ → State} {w : State} {t : ℝ} (h : HasDerivAt z w t) :
    HasDerivAt (fun u => J (z u)) (rate (z t) w) t := by
  unfold J rate det
  have xp : HasDerivAt (fun u => (z u).1.1) w.1.1 t := by simpa using h.hasFDerivAt.fst.fst.hasDerivAt
  have xq : HasDerivAt (fun u => (z u).1.2) w.1.2 t := by simpa using h.hasFDerivAt.fst.snd.hasDerivAt
  have pp : HasDerivAt (fun u => (z u).2.1) w.2.1 t := by simpa using h.hasFDerivAt.snd.fst.hasDerivAt
  have pq : HasDerivAt (fun u => (z u).2.2) w.2.2 t := by simpa using h.hasFDerivAt.snd.snd.hasDerivAt
  convert (xp.mul pq).sub (xq.mul pp) using 1
  ring

def canonical (H : State → ℝ) (z : State) : State :=
  let L := fderiv ℝ H z
  ((L ((0,0),(1,0)), L ((0,0),(0,1))),
   (-L ((1,0),(0,0)), -L ((0,1),(0,0))))

/-- Independent initial data isolate one modal derivative. This algebraic
step applies to every separated vector field. -/
theorem isolate_modal_rates {ι : Type*} [Fintype ι] (F : ι → State → State)
    (h : ∀ z : ι → State, ∑ i, rate (z i) (F i (z i)) = 0) :
    ∀ i z, rate z (F i z) = 0 := by
  classical
  intro i z
  let q k := if k = i then z else (0 : State)
  have hsum := h q
  rw [sum_eq_single i] at hsum
  · simpa [q] using hsum
  · intro k _ hk
    simp [q,hk,rate,det]
  · simp

/-- The finite-dimensional local Peano existence theorem, specialized to one
planar position-momentum pair and a continuous time-dependent vector field. -/
private theorem local_peano (F : ℝ → State → State) (hF : Continuous F.uncurry)
    (t : ℝ) (q : State) : ∃ z : ℝ → State, z t = q ∧
      ∀ᶠ u in nhds t, HasDerivAt z (F u (z u)) u := by
  -- GAP: construct a local integral curve for a continuous field on ℝ⁴, e.g.
  -- by a compactness limit of bounded Euler polygons. Picard's local
  -- Lipschitz hypothesis does not follow from the stated C¹ Hamiltonian.
  sorry

/-- MIX c1, §3.4. UNTRACED P07 identifies the finite sum of planar determinants
with the conserved reading. Joint C¹ regularity makes the canonical vector
field continuous. Peano supplies local solutions through independently chosen
initial states. Setting all other modes to zero kills both terms in their
determinant derivatives. The isolation proof is conditional on `local_peano`. -/
theorem separable_motion_keeps_each_circulation {ι : Type*} [Fintype ι]
    (H : ι → ℝ → State → ℝ) (smooth : ∀ i, ContDiff ℝ 1 (H i).uncurry)
    (total : ∀ t (z : ι → ℝ → State), (∀ᶠ u in nhds t, ∀ i,
      HasDerivAt (z i) (canonical (H i u) (z i u)) u) →
      HasDerivAt (fun u => ∑ i, J (z i u)) 0 t) :
    (∀ i t q, rate q (canonical (H i t) q) = 0) ∧
    ∀ i (w : ℝ → State), (∀ t, HasDerivAt w (canonical (H i t) (w t)) t) →
      ∀ t u, J (w t) = J (w u) := by
  classical
  have through (t : ℝ) (q : ι → State) : ∃ z : ι → ℝ → State, (∀ i, z i t = q i) ∧
      (∀ᶠ u in nhds t, ∀ i, HasDerivAt (z i) (canonical (H i u) (z i u)) u) := by
    have field (i : ι) : Continuous (fun u : ℝ × State => canonical (H i u.1) u.2) := by
      have d : Continuous (fun u : ℝ × State => fderiv ℝ (H i u.1) u.2) := by
        have h : ContDiffOn ℝ (0+1) (H i).uncurry (Set.univ ×ˢ Set.univ) := (smooth i).contDiffOn
        simpa using (ContDiffOn.fderiv_right isOpen_univ h).continuousOn
      exact ((d.clm_apply continuous_const).prodMk (d.clm_apply continuous_const)).prodMk
        ((d.clm_apply continuous_const).neg.prodMk (d.clm_apply continuous_const).neg)
    choose z hq hz using fun i => local_peano (fun u => canonical (H i u)) (field i) t (q i)
    exact ⟨z,hq,Filter.eventually_all.mpr hz⟩
  have vanish (i : ι) (t : ℝ) (s : State) : rate s (canonical (H i t) s) = 0 := by
    apply isolate_modal_rates (fun k => canonical (H k t)) _ i s
    intro q
    obtain ⟨z,hq,hd⟩ := through t q
    simpa only [hq] using (HasDerivAt.fun_sum (u := Finset.univ)
      (fun k _ => hasDerivAt_J (hd.self_of_nhds k))).unique (total t z hd)
  refine ⟨vanish,?_⟩
  intro i w hw t u
  have hd (a : ℝ) : HasDerivAt (fun b => J (w b)) 0 a := by
    simpa [vanish] using hasDerivAt_J (hw a)
  exact is_const_of_deriv_eq_zero (fun a => (hd a).differentiableAt) (fun a => (hd a).deriv) t u

def reflected (z : State) : State := ((z.1.1,-z.1.2),(z.2.1,-z.2.2))
def circular (A μ Ω s : ℝ) : State := ((A,0),(0,μ*A*Ω*s))
def mixed (z : State) (θ : ℝ) : State := cos θ • z + sin θ • reflected z
def energy (μ Ω : ℝ) (z : State) : ℝ :=
  (z.2.1^2+z.2.2^2)/(2*μ) + μ*Ω^2*(z.1.1^2+z.1.2^2)/2

/-- MIX c2, §3.4. UNTRACED P07 identifies the determinant with circulation and
P08 identifies its reflected state as the partner. DERIVED for a simultaneous
mixing angle on finitely many two-dimensional oscillator states. -/
theorem fixed_energy_path_to_partner {ι : Type*} [Fintype ι] (A μ Ω s : ι → ℝ)
    (hμ : ∀ i, μ i ≠ 0) (hs : ∀ i, s i^2 = 1) :
    let h := fun i => circular (A i) (μ i) (Ω i) (s i)
    (∀ i θ, energy (μ i) (Ω i) (mixed (h i) θ) = μ i * A i^2 * Ω i^2) ∧
    (∀ i θ, J (mixed (h i) θ) = J (h i) * cos (2*θ)) ∧
    (∀ i, mixed (h i) 0 = h i ∧ mixed (h i) (π/2) = reflected (h i)) ∧
    ∀ θ, ∑ i, J (mixed (h i) θ) = (∑ i, J (h i)) * cos (2*θ) := by
  dsimp only
  have hJ (i : ι) (θ : ℝ) : J (mixed (circular (A i) (μ i) (Ω i) (s i)) θ) =
      J (circular (A i) (μ i) (Ω i) (s i)) * cos (2*θ) := by
    simp [J,det,mixed,circular,reflected,smul_eq_mul,cos_two_mul]
    linear_combination - (μ i * (A i)^2 * Ω i * s i) * (sin_sq_add_cos_sq θ)
  refine ⟨?_,hJ,fun i => by simp [mixed],?_⟩
  · intro i θ
    simp [energy,mixed,circular,reflected,smul_eq_mul]
    field_simp [hμ i]
    linear_combination (norm := ring_nf) (A i)^2 * (Ω i)^2 *
      (cos θ^2 - 2*cos θ*sin θ + sin θ^2) * (hs i) +
      2 * (A i)^2 * (Ω i)^2 * (sin_sq_add_cos_sq θ)
  · intro θ
    simp only [hJ, ← sum_mul]

private theorem square_relation (S : Finset ℝ) (c : ℝ → ℝ)
    (h : ∀ t : ℝ, ∑ a ∈ S, c a * cos (a*t) = 0) (t : ℝ) :
    ∑ a ∈ S, c a * a^2 * cos (a*t) = 0 := by
  have h₁ (u : ℝ) : ∑ a ∈ S, (-c a * a) * sin (a*u) = 0 := by
    have d : HasDerivAt (fun t : ℝ => ∑ a ∈ S, c a * cos (a*t))
        (∑ a ∈ S, (-c a * a) * sin (a*u)) u := by
      apply HasDerivAt.fun_sum
      intro a _
      convert (((hasDerivAt_id u).const_mul a).cos.const_mul (c a)) using 1 <;> simp
      ring
    rw [show (fun t : ℝ => ∑ a ∈ S, c a * cos (a*t)) = fun _ => 0 from funext h] at d
    exact d.unique (hasDerivAt_const _ _)
  have d : HasDerivAt (fun u : ℝ => ∑ a ∈ S, (-c a * a) * sin (a*u))
      (∑ a ∈ S, -(c a * a^2 * cos (a*t))) t := by
    apply HasDerivAt.fun_sum
    intro a _
    convert (((hasDerivAt_id t).const_mul a).sin.const_mul (-c a*a)) using 1 <;> simp
    ring
  rw [show (fun u : ℝ => ∑ a ∈ S, (-c a * a) * sin (a*u)) = fun _ => 0 from funext h₁] at d
  simpa using d.unique (hasDerivAt_const _ _)

private theorem cos_independent (S : Finset ℝ) (hn : ∀ a ∈ S, 0 ≤ a) (c : ℝ → ℝ)
    (h : ∀ t : ℝ, ∑ a ∈ S, c a * cos (a*t) = 0) : ∀ a ∈ S, c a = 0 := by
  classical
  induction S using Finset.induction_on generalizing c with
  | empty => simp
  | @insert b S hb ih =>
    have adjusted (t : ℝ) : ∑ a ∈ S, (c a * (a^2-b^2)) * cos (a*t) = 0 := by
      have hs := square_relation (insert b S) c h t
      have ht := congrArg (fun z : ℝ => z*b^2) (h t)
      simp only [sum_insert hb, add_mul, sum_mul, zero_mul] at hs ht
      calc
        _ = (∑ a ∈ S, c a*a^2*cos (a*t)) - ∑ a ∈ S, c a*cos (a*t)*b^2 := by
          rw [← sum_sub_distrib]
          exact sum_congr rfl (fun _ _ => by ring)
        _ = 0 := by linarith
    have hs := ih (fun a ha => hn a (mem_insert_of_mem ha)) (fun a => c a*(a^2-b^2)) adjusted
    have hz : ∀ a ∈ S, c a = 0 := by
      intro a ha
      apply (mul_eq_zero.mp (hs a ha)).resolve_right
      intro hab
      have ha' := hn a (mem_insert_of_mem ha)
      have hb' := hn b (mem_insert_self _ _)
      have hne : a ≠ b := fun e => hb (e ▸ ha)
      have he : a^2 = b^2 := by linarith
      rw [sq_eq_sq_iff_abs_eq_abs, abs_of_nonneg ha', abs_of_nonneg hb'] at he
      exact hne he
    intro a ha
    rcases mem_insert.mp ha with rfl | ha
    · have ht := h 0
      simpa [hb, sum_eq_zero hz] using ht
    · exact hz _ ha

/-- MIX c3, §3.4. UNTRACED P07 identifies the signed finite cosine sum
with the total reading. DERIVED for arbitrary real rates, including zero and
opposite rates, by eliminating the distinct squared frequencies. -/
theorem neutral_at_every_time_iff {ι : Type*} [Fintype ι] (r f : ι → ℝ) :
    (∀ t : ℝ, ∑ i, r i * cos (f i*t) = 0) ↔
      ∀ a : ℝ, ∑ i with |f i| = a, r i = 0 := by
  classical
  let S := univ.image (fun i => |f i|)
  let c := fun a : ℝ => ∑ i with |f i| = a, r i
  have grouped (t : ℝ) : ∑ a ∈ S, c a*cos (a*t) = ∑ i, r i*cos (f i*t) := by
    rw [← sum_fiberwise_of_maps_to (t := S) (g := fun i => |f i|)
      (fun i _ => mem_image_of_mem _ (mem_univ i)) (fun i => r i*cos (f i*t))]
    apply sum_congr rfl
    intro a _
    unfold c
    rw [sum_mul]
    apply sum_congr rfl
    intro i hi
    rw [← (mem_filter.mp hi).2]
    rcases le_or_gt 0 (f i) with hp | hn
    · rw [abs_of_nonneg hp]
    · rw [abs_of_neg hn, neg_mul, cos_neg]
  constructor
  · intro h a
    by_cases ha : a ∈ S
    · exact cos_independent S (by
        intro b hb
        obtain ⟨i, _, rfl⟩ := mem_image.mp hb
        exact abs_nonneg _) c (fun t => (grouped t).trans (h t)) _ ha
    · apply sum_eq_zero
      intro i hi
      exact (ha ((mem_filter.mp hi).2 ▸ mem_image_of_mem _ (mem_univ i))).elim
  · intro h t
    rw [← grouped]
    exact sum_eq_zero (fun a _ => by simp [c, h])

variable {ι : Type*} [Fintype ι]
abbrev Axis (ι : Type*) := (ι → ℝ) × (ι → ℝ)
def force (K : ι → ι → ℝ) (q : ι → ℝ) (i : ι) : ℝ := -∑ j, K i j*q j

def generator (K : ι → ι → ℝ) : Axis ι →L[ℝ] Axis ι :=
  let L : (ι → ℝ) →L[ℝ] (ι → ℝ) :=
    ContinuousLinearMap.pi (fun i => -(∑ j, K i j • ContinuousLinearMap.proj j))
  (ContinuousLinearMap.snd ℝ _ _).prod (L.comp (ContinuousLinearMap.fst ℝ _ _))
private theorem generator_apply (K : ι → ι → ℝ) (z : Axis ι) :
    generator K z = (z.2,force K z.1) := by
  ext i <;> simp [generator,force]

def Motion (K : ι → ι → ℝ) (z : ℝ → Axis ι) : Prop :=
  ∀ t, HasDerivAt z (generator K (z t)) t
private theorem exists_motion (K : ι → ι → ℝ) (z : Axis ι) :
    ∃ w : ℝ → Axis ι, Motion K w ∧ w 0 = z := by
  let L := generator K
  refine ⟨fun t => NormedSpace.exp (t • L) z, ?_, by simp⟩
  intro t
  simpa [L, mul_apply_eq_comp] using
    (hasDerivAt_exp_smul_const' L t).clm_apply (hasDerivAt_const t z)

def modeJ (x y : Axis ι) (i : ι) := x.1 i*y.2 i-y.1 i*x.2 i
def torque (K : ι → ι → ℝ) (x y : ι → ℝ) (i : ι) :=
  x i*force K y i - y i*force K x i

private theorem component_derivs {K : ι → ι → ℝ} {w : ℝ → Axis ι} (hw : Motion K w) (t : ℝ) (i : ι) :
    HasDerivAt (fun u => (w u).1 i) ((w t).2 i) t ∧
    HasDerivAt (fun u => (w u).2 i) (force K (w t).1 i) t := by
  have h := hw t
  rw [generator_apply] at h
  have h₁ : HasDerivAt (fun u => (w u).1) (w t).2 t := by simpa using h.hasFDerivAt.fst.hasDerivAt
  have h₂ : HasDerivAt (fun u => (w u).2) (force K (w t).1) t := by simpa using h.hasFDerivAt.snd.hasDerivAt
  exact ⟨hasDerivAt_pi.mp h₁ i,hasDerivAt_pi.mp h₂ i⟩

private theorem modeJ_deriv {K : ι → ι → ℝ} {x y : ℝ → Axis ι}
    (hx : Motion K x) (hy : Motion K y) (t : ℝ) (i : ι) :
    HasDerivAt (fun u => modeJ (x u) (y u) i) (torque K (x t).1 (y t).1 i) t := by
  obtain ⟨x₁,x₂⟩ := component_derivs hx t i
  obtain ⟨y₁,y₂⟩ := component_derivs hy t i
  unfold modeJ torque
  convert (x₁.mul y₂).sub (y₁.mul x₂) using 1
  ring

private theorem symmetric_total_torque (K : ι → ι → ℝ) (hK : ∀ i j, K i j = K j i) (x y : ι → ℝ) :
    ∑ i, torque K x y i = 0 := by
  simp only [torque,force,mul_neg,mul_sum,sum_sub_distrib,sum_neg_distrib,sub_eq_zero]
  congr 1
  rw [sum_comm]
  apply sum_congr rfl
  intro i _
  apply sum_congr rfl
  intro j _
  rw [hK j i]
  ring

private theorem total_constant {K : ι → ι → ℝ} (hK : ∀ i j, K i j = K j i)
    {x y : ℝ → Axis ι} (hx : Motion K x) (hy : Motion K y) (t u : ℝ) :
    ∑ i, modeJ (x t) (y t) i = ∑ i, modeJ (x u) (y u) i := by
  have h (v : ℝ) : HasDerivAt (fun w => ∑ i, modeJ (x w) (y w) i) 0 v := by
    simpa [symmetric_total_torque K hK] using HasDerivAt.fun_sum (u := univ)
      (fun i _ => modeJ_deriv hx hy v i)
  exact is_const_of_deriv_eq_zero (fun v => (h v).differentiableAt) (fun v => (h v).deriv) t u

private theorem mode_constant_iff (K : ι → ι → ℝ) (i : ι) :
    (∀ x y, Motion K x → Motion K y → ∀ t u, modeJ (x t) (y t) i = modeJ (x u) (y u) i) ↔
    ∀ j, j ≠ i → K i j = 0 := by
  classical
  constructor
  · intro h j hji
    let p : ι → ℝ := fun k => if k = i then 1 else 0
    let q : ι → ℝ := fun k => if k = j then 1 else 0
    obtain ⟨x,hx,hxi⟩ := exists_motion K (p,0)
    obtain ⟨y,hy,hyi⟩ := exists_motion K (q,0)
    have hd := modeJ_deriv hx hy 0 i
    have hc := funext (fun t => h x y hx hy t 0)
    rw [hc] at hd
    have hh := hd.unique (hasDerivAt_const _ _)
    simpa [hxi,hyi,torque,force,p,q,Ne.symm hji] using hh
  · intro h x y hx hy t u
    have hf (v : ι → ℝ) : force K v i = -K i i * v i := by
      unfold force
      rw [sum_eq_single i]
      · ring
      · intro j _ hj
        simp [h j hj]
      · simp
    have hd (w : ℝ) : HasDerivAt (fun a => modeJ (x a) (y a) i) 0 w := by
      convert modeJ_deriv hx hy w i using 1
      simp only [torque,hf]
      ring
    exact is_const_of_deriv_eq_zero (fun w => (hd w).differentiableAt) (fun w => (hd w).deriv) t u
/-- MIX c4, §3.5. UNTRACED P07 identifies the sum with the total circulation.
DERIVED for a finite symmetric real coupling in both planar coordinates.
Arbitrary positions and velocities are realized by the exponential of the
first-order system, so the converse ranges over actual global motions. -/
theorem uniform_coupling_keeps_total (K : ι → ι → ℝ) (hs : ∀ i j, K i j = K j i) :
    (∀ x y, Motion K x → Motion K y → ∀ t u,
      ∑ i, modeJ (x t) (y t) i = ∑ i, modeJ (x u) (y u) i) ∧
    ((∀ i x y, Motion K x → Motion K y → ∀ t u,
      modeJ (x t) (y t) i = modeJ (x u) (y u) i) ↔ ∀ i j, i ≠ j → K i j = 0) := by
  refine ⟨fun _ _ hx hy => total_constant hs hx hy,?_⟩
  constructor
  · intro h i j hij
    exact (mode_constant_iff K i).mp (h i) j hij.symm
  · intro h i
    exact (mode_constant_iff K i).mpr (fun j hji => h i j hji.symm)

/-- Canonical derivative calculation for the free oscillator. -/
theorem free_oscillator_test (μ Ω : ℝ) (z : State) :
    rate z (canonical (energy μ Ω) z) = 0 := by
  let I := hasFDerivAt_id (𝕜 := ℝ) z
  have hd := ((((I.snd.fst.pow 2).add (I.snd.snd.pow 2)).mul_const ((2*μ)⁻¹)).add
    ((((I.fst.fst.pow 2).add (I.fst.snd.pow 2)).const_mul (μ*Ω^2)).mul_const ((2:ℝ)⁻¹)))
  unfold canonical
  rw [show fderiv ℝ (energy μ Ω) z = _ from (by
    convert hd.fderiv using 2
    funext w
    simp [energy,div_eq_mul_inv])]
  simp [rate,det,smul_eq_mul]
  ring

/-- Canonical derivative calculation for λ(t)J at a fixed time. -/
theorem lambdaJ_test (l : ℝ → ℝ) (t : ℝ) (z : State) :
    rate z (canonical (fun q => l t * J q) z) = 0 := by
  let I := hasFDerivAt_id (𝕜 := ℝ) z
  have hd := ((I.fst.fst.mul I.snd.snd).sub (I.fst.snd.mul I.snd.fst)).const_mul (l t)
  unfold canonical
  rw [show fderiv ℝ (fun q => l t * J q) z = _ from hd.fderiv]
  simp [rate,det,smul_eq_mul]
  ring

/-- Instance of `separable_motion_keeps_each_circulation`. A free oscillator
and a second mode generated by λ(t)J each conserve their own circulation. -/
theorem oscillator_and_lambdaJ_instance (μ Ω : ℝ) (l : ℝ → ℝ) (hl : ContDiff ℝ 1 l) :
    let H : Bool → ℝ → State → ℝ := fun i t z => if i then l t * J z else energy μ Ω z
    ∀ i (w : ℝ → State), (∀ t, HasDerivAt w (canonical (H i t) (w t)) t) →
      ∀ t u, J (w t) = J (w u) := by
  dsimp only
  let H : Bool → ℝ → State → ℝ := fun i t z => if i then l t * J z else energy μ Ω z
  have smooth (i : Bool) : ContDiff ℝ 1 (H i).uncurry := by
    cases i <;> simp [H,J,det,energy] <;> fun_prop
  apply (separable_motion_keeps_each_circulation H smooth ?_).2
  intro t z hd
  have vanish (i : Bool) : rate (z i t) (canonical (H i t) (z i t)) = 0 := by
    cases i
    · exact free_oscillator_test μ Ω _
    · exact lambdaJ_test l t _
  simpa [vanish] using HasDerivAt.fun_sum (u := Finset.univ)
    (fun i _ => hasDerivAt_J (hd.self_of_nhds i))

def mesonReadings (j : ℝ) : Fin 3 → Fin 5 → ℝ :=
  ![![-j,0,j,0,0], ![-j,0,0,0,j], ![0,0,-j,0,j]]
def mesonSlots : Fin 3 → Fin 5 × Fin 5 := ![(0,2),(0,4),(2,4)]

/-- Instance of `fixed_energy_path_to_partner`. The K⁰, B_d and B_s initial
vectors are respectively (-j,0,j,0,0), (-j,0,0,0,j) and (0,0,-j,0,j).
Every common angle preserves neutrality along each actual oscillator path. -/
theorem neutral_meson_paths (k : Fin 3) (j : ℝ) (A μ Ω s : Fin 5 → ℝ)
    (hμ : ∀ i, μ i ≠ 0) (hs : ∀ i, s i^2 = 1)
    (hr : ∀ i, J (circular (A i) (μ i) (Ω i) (s i)) = mesonReadings j k i) (θ : ℝ) :
    ∑ i, J (mixed (circular (A i) (μ i) (Ω i) (s i)) θ) = 0 := by
  rw [(fixed_energy_path_to_partner A μ Ω s hμ hs).2.2.2 θ]
  simp only [hr]
  fin_cases k <;> simp [mesonReadings,Fin.sum_univ_succ]

/-- Instance of `neutral_at_every_time_iff`. Each of the three named mesons
has two opposite occupied readings, so nonzero magnitude requires equal absolute
rates on those two slots. -/
theorem opposite_pair_frequency_test {a p q : ℝ} (ha : a ≠ 0) :
    (∀ t : ℝ, a*cos (p*t) + (-a)*cos (q*t) = 0) ↔ |p| = |q| := by
  let f : Fin 2 → ℝ := ![p,q]
  let r : Fin 2 → ℝ := ![a,-a]
  have hpair := neutral_at_every_time_iff r f
  constructor
  · intro h
    have h' : ∀ t, ∑ i, r i*cos (f i*t) = 0 := by simpa [r,f,Fin.sum_univ_two] using h
    have h'' := hpair.mp h' |p|
    by_contra ne
    simp [r,f,sum_filter,Fin.sum_univ_two,Ne.symm ne,ha] at h''
  · intro h t
    have h' : cos (p*t) = cos (q*t) := by
      rw [← cos_abs (p*t), ← cos_abs (q*t), abs_mul, abs_mul,h]
    rw [h']
    ring
/-- Instance of `neutral_at_every_time_iff`. For each of the three exact
five-slot vectors, the two occupied slots require the same absolute rate. -/
theorem neutral_meson_rates (k : Fin 3) (j : ℝ) (hj : j ≠ 0) (f : Fin 5 → ℝ) :
    (∀ t : ℝ, ∑ i, mesonReadings j k i * cos (f i*t) = 0) ↔
      |f (mesonSlots k).1| = |f (mesonSlots k).2| := by
  have h (a b : Fin 5) := opposite_pair_frequency_test (a := -j) (p := f a) (q := f b) (neg_ne_zero.mpr hj)
  fin_cases k
  · simpa [mesonReadings,mesonSlots,Fin.sum_univ_succ] using h 0 2
  · simpa [mesonReadings,mesonSlots,Fin.sum_univ_succ] using h 0 4
  · simpa [mesonReadings,mesonSlots,Fin.sum_univ_succ] using h 2 4

def benchmarkK (i j : Fin 2) : ℝ := if i = j then 5/2 else 3/2

/-- Instance of `uniform_coupling_keeps_total`. Equal diagonal entries 5/2 and
off-diagonal entries 3/2 conserve the total on every motion. -/
theorem benchmark_total {x y : ℝ → Axis (Fin 2)} (hx : Motion benchmarkK x)
    (hy : Motion benchmarkK y) (t u : ℝ) :
    ∑ i, modeJ (x t) (y t) i = ∑ i, modeJ (x u) (y u) i :=
  (uniform_coupling_keeps_total benchmarkK (fun i j => by simp [benchmarkK,eq_comm])).1 x y hx hy t u

/-- Instance of `uniform_coupling_keeps_total`. Each row of the benchmark has
a nonzero off-diagonal entry, so each mode changes on some motion. -/
theorem benchmark_nonconstant (i : Fin 2) :
    ¬ (∀ x y, Motion benchmarkK x → Motion benchmarkK y →
      ∀ t u, modeJ (x t) (y t) i = modeJ (x u) (y u) i) := by
  rw [mode_constant_iff]
  push Not
  fin_cases i
  · exact ⟨1,by decide,by norm_num [benchmarkK]⟩
  · exact ⟨0,by decide,by norm_num [benchmarkK]⟩

end Modes

def cis (x : ℝ) : ℂ := Complex.exp ((x : ℂ) * Complex.I)

/-- DERIVED finite interference identity. Equal diagonal intensities cancel. -/
private theorem pairDifference {ι : Type*} [Fintype ι] [LinearOrder ι]
    (x y : ι → ℂ) (diag : ∀ i, Complex.normSq (x i) = Complex.normSq (y i)) :
    Complex.normSq (∑ i, x i) - Complex.normSq (∑ i, y i) =
    2 * ∑ i, ∑ j, if i < j then (x i * conj (x j) - y i * conj (y j)).re else 0 := by
  let D (i j : ι) := (x i * conj (x j) - y i * conj (y j)).re
  have expand (v : ι → ℂ) : Complex.normSq (∑ i, v i) =
      ∑ i, ∑ j, (v i * conj (v j)).re := by
    calc
      _ = ((∑ i, v i) * conj (∑ i, v i)).re := by rw [Complex.mul_conj, Complex.ofReal_re]
      _ = _ := by simp [Finset.sum_mul_sum, map_sum, Complex.re_sum]
  have sym i j : D i j = D j i := by simp [D, Complex.mul_re]; ring
  have split i j : D i j =
      (if i < j then D i j else 0) + (if j < i then D j i else 0) := by
    rcases lt_trichotomy i j with h|rfl|h
    · simp [h, h.not_gt]
    · simp only [D, lt_irrefl, ↓reduceIte, add_zero, Complex.mul_conj, diag, sub_self, Complex.zero_re]
    · simp [h, h.not_gt, sym i j]
  rw [expand, expand, ← Finset.sum_sub_distrib]
  simp_rw [← Finset.sum_sub_distrib, ← Complex.sub_re]
  change (∑ i, ∑ j, D i j) = _
  calc
    _ = _ := Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => split i j
    _ = _ := by
      simp_rw [Finset.sum_add_distrib]
      rw [Finset.sum_comm (f := fun i j => if j < i then D j i else 0)]
      ring

/-- DERIVED multiplication of two unit phases with the second conjugated. -/
private theorem cis_pair (a b : ℝ) : cis a * conj (cis b) = cis (a-b) := by
  unfold cis
  rw [← Complex.exp_conj, ← Complex.exp_add]
  congr 1
  push_cast
  simp
  ring

/-- MIX c5, §3.6. DERIVED for finite routes of any strengths, hence for
nonnegative strengths. UNTRACED P11/P12 identify the two phase sums as readings. -/
theorem odd_phase_difference {ι : Type*} [Fintype ι] [LinearOrder ι]
    (A δ φ : ι → ℝ) :
    Complex.normSq (∑ j, (A j : ℂ) * cis (δ j + φ j)) -
      Complex.normSq (∑ j, (A j : ℂ) * cis (δ j - φ j)) =
    -4 * ∑ j, ∑ k, if j < k then
      A j * A k * sin (δ j - δ k) * sin (φ j - φ k) else 0 := by
  have prod (u v : ℝ) (a b : ℝ) :
      (((u:ℂ)*cis a) * conj ((v:ℂ)*cis b)).re = u*v*cos (a-b) := by
    rw [map_mul, Complex.conj_ofReal, show (↑u*cis a)*(↑v*conj (cis b)) =
      ↑(u*v)* (cis a * conj (cis b)) by push_cast; ring, cis_pair]
    simp only [Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im, zero_mul, sub_zero, cis, Complex.exp_ofReal_mul_I_re]
  rw [pairDifference]
  · rw [show (-4:ℝ) = 2 * (-2) by norm_num, mul_assoc]
    congr 1
    simp_rw [Finset.mul_sum]
    apply Finset.sum_congr rfl; intro i _
    apply Finset.sum_congr rfl; intro j _
    split_ifs <;> simp only [Complex.sub_re, prod, mul_zero]
    rw [show δ i + φ i - (δ j + φ j) = (δ i-δ j)+(φ i-φ j) by ring,
      show δ i - φ i - (δ j - φ j) = (δ i-δ j)-(φ i-φ j) by ring,
      cos_add (δ i-δ j) (φ i-φ j), cos_sub (δ i-δ j) (φ i-φ j)]
    ring
  · intro i; simp only [Complex.normSq_eq_norm_sq, norm_mul, cis, Complex.norm_exp_ofReal_mul_I]

def overlap {ι : Type*} [Fintype ι] (x y : ι → ℂ) := ∑ i, conj (x i) * y i
def closedProduct {ι : Type*} [Fintype ι] (x y z : ι → ℂ) :=
  overlap x y * overlap y z * overlap z x

/-- DERIVED conjugate symmetry of a finite complex overlap. -/
private theorem overlap_swap {ι : Type*} [Fintype ι] (x y : ι → ℂ) :
    overlap y x = conj (overlap x y) := by simp [overlap, mul_comm]

/-- MIX c6(i,ii), §3.6. hP07, hP09, hP10, hP02 and hAS are UNTRACED.
P07 reads the triangular product. P09 names the colour pairing and the two
real quadratures of its contrast. P10 reads a doublet overlap and P02 compares
two complex timing readings. hAS gives their actions on these carriers.
The real and imaginary contrast data are left as named inputs from P09.
DERIVED table on these data and exact image of the principal argument. -/
theorem partner_and_exchange_table {X C Q F : Type*} [Fintype C] [Fintype Q]
    (D : X → X) (charge : X → Q → ℂ) (colour : X → C → ℂ) (S : Equiv.Perm C)
    (spinor : X → Fin 2 → ℂ) (timing : X → F → ℂ) (ref : F)
    (B : X → X → X → ℂ) (DC spinPair TF Z : X → X → ℂ)
    (even odd : X → X → ℝ)
    (hP07 : ∀ x y z, B x y z = closedProduct (charge x) (charge y) (charge z))
    (hP09 : (∀ x y, DC x y = overlap (colour x) (colour y)) ∧
      (∀ x y, Z x y = (even x y : ℂ) + (odd x y : ℂ)*Complex.I) ∧
      (∀ x y, even x y = even y x) ∧ (∀ x y, odd x y = odd y x))
    (hP10 : ∀ x y, spinPair x y = overlap (spinor x) (spinor y))
    (hP02 : ∀ x y, TF x y = conj (timing x ref) * timing y ref)
    (hAS : (∀ x i, charge (D x) i = conj (charge x i)) ∧
      (∀ x i, colour (D x) i = colour x (S i)) ∧
      (∀ x, spinor (D x) = spinor x) ∧ (∀ x, timing (D x) = timing x) ∧
      (∀ x y, even (D x) (D y) = even x y) ∧ (∀ x y, odd (D x) (D y) = -odd x y)) :
    (∀ x y z, B (D x) (D y) (D z) = conj (B x y z) ∧ B z y x = conj (B x y z) ∧
      DC (D x) (D y) = DC x y ∧ DC y x = conj (DC x y) ∧
      spinPair (D x) (D y) = spinPair x y ∧ spinPair y x = conj (spinPair x y) ∧
      TF (D x) (D y) = TF x y ∧ TF y x = conj (TF x y) ∧
      Z (D x) (D y) = conj (Z x y) ∧ Z y x = Z x y) ∧
    (∀ ψ : ℝ, (∃ x y z : Fin 2 → ℂ, closedProduct x y z ≠ 0 ∧
      (closedProduct x y z).arg = ψ) ↔ ψ ∈ Set.Ioc (-π) π) := by
  obtain ⟨hq,hc,hs,ht,he,ho⟩ := hAS
  obtain ⟨hd,hz,hse,hso⟩ := hP09
  have cp x y : overlap (charge (D x)) (charge (D y)) = conj (overlap (charge x) (charge y)) := by
    simp [overlap,hq]
  constructor
  · intro x y z
    simp only [hP07, closedProduct, cp, hd, hP10, hP02, hz, hs, ht, he, ho,
      map_mul, map_add, Complex.conj_ofReal, Complex.conj_I, Complex.ofReal_neg,
      RingHomCompTriple.comp_apply, RingHom.id_apply]
    refine ⟨trivial, ?_, ?_, overlap_swap _ _, trivial, overlap_swap _ _, trivial, by ring, by ring, ?_⟩
    · rw [overlap_swap (charge y) (charge z), overlap_swap (charge x) (charge y), overlap_swap (charge z) (charge x)]; ring
    · simpa [overlap,hc] using Equiv.sum_comp S (fun i => conj (colour x i)*colour y i)
    · rw [hse y x,hso y x]
  · intro ψ
    constructor
    · rintro ⟨x,y,z,_,rfl⟩; exact ⟨Complex.neg_pi_lt_arg _,Complex.arg_le_pi _⟩
    · intro h
      let x : Fin 2 → ℂ := ![1,0]
      let y : Fin 2 → ℂ := ![1,1]
      let z : Fin 2 → ℂ := ![1,cis ψ - 1]
      have hv : closedProduct x y z = cis ψ := by simp [closedProduct,overlap,x,y,z,Fin.sum_univ_two]
      refine ⟨x,y,z,hv ▸ Complex.exp_ne_zero _, ?_⟩
      rw [hv, cis, Complex.arg_exp_mul_I, toIocMod_eq_self]
      simpa only [show -π + 2*π = π by ring] using h

/-- MIX c7, §3.6. DERIVED for arbitrary finite coefficients and rates. For
reciprocal rows b_m = U_βm conjugate(U_αm), hRows is the off-diagonal
orthogonality consequence of unitarity in the two-mode clause.
UNTRACED P02–P04 identify these amplitudes and their squared moduli as readings. -/
theorem reverse_difference_identity {ι : Type*} [Fintype ι] [LinearOrder ι]
    (b : ι → ℂ) (ω : ι → ℝ) (t : ℝ) :
    Complex.normSq (∑ i, b i * cis (-ω i*t)) -
      Complex.normSq (∑ i, conj (b i) * cis (-ω i*t)) =
      4 * ∑ i, ∑ j, if i < j then (b i * conj (b j)).im * sin ((ω i-ω j)*t) else 0 := by
  rw [pairDifference]
  · rw [show (4:ℝ)=2*2 by norm_num,mul_assoc]
    congr 1; simp_rw [Finset.mul_sum]
    apply Finset.sum_congr rfl; intro i _
    apply Finset.sum_congr rfl; intro j _
    split_ifs <;> try exact (mul_zero _).symm
    let z := b i * conj (b j)
    let x := (ω i-ω j)*t
    have phase : cis (-ω i*t)*conj (cis (-ω j*t)) = cis (-x) := by
      rw [cis_pair]; congr 1; dsimp [x]; ring
    have h (a c : ℂ) : (a*cis (-ω i*t))*conj (c*cis (-ω j*t)) =
        (a*conj c)*cis (-x) := by rw [map_mul,← phase]; ring
    rw [h,h,show conj (b i)*conj (conj (b j))=conj z by rw [map_mul]]
    change (z * cis (-x) - conj z * cis (-x)).re = 2*(z.im*sin x)
    simp only [Complex.sub_re, Complex.mul_re, Complex.conj_re, Complex.conj_im,
      cis, Complex.exp_ofReal_mul_I_im, Real.sin_neg]; ring
  · intro i; simp only [Complex.normSq_eq_norm_sq,norm_mul,Complex.norm_conj]

/-- Instance of `reverse_difference_identity`. MIX c7, DERIVED from hU,
the row orthogonality of every unitary mixing table, for distinct rows. -/
theorem two_mode_reversal (U : Matrix (Fin 2) (Fin 2) ℂ) (hU : U * Uᴴ = 1)
    (α β : Fin 2) (hab : β ≠ α) (ω : Fin 2 → ℝ) (t : ℝ) :
    let b := fun i => U β i * conj (U α i)
    (∑ i, b i) = 0 ∧ Complex.normSq (∑ i, b i * cis (-ω i*t)) =
      Complex.normSq (∑ i, conj (b i)*cis (-ω i*t)) := by
  let b := fun i => U β i * conj (U α i)
  have hs : ∑ i, b i = 0 := by
    simpa [b, Matrix.mul_apply,Matrix.conjTranspose_apply,Matrix.one_apply,hab] using
      congrFun (congrFun hU β) α
  refine ⟨hs, sub_eq_zero.mp ?_⟩
  rw [reverse_difference_identity]
  have hb : b 1 = -b 0 := by rw [Fin.sum_univ_two] at hs; linear_combination hs
  change 4*(∑ i, ∑ j, if i < j then (b i * conj (b j)).im * sin ((ω i-ω j)*t) else 0) = 0
  simp [Fin.sum_univ_two, hb, Complex.mul_im]
  left; ring

/-! ### Reversal for the normalized Fourier table -/

section FourierTable
open Complex (I normSq isPrimitiveRoot_exp)
/-- The primitive root with positive Fourier sign. -/
def fourierRoot (N : ℕ) : ℂ := Complex.exp (2 * (Real.pi : ℂ) * I / N)
/-- Coefficient of the reciprocal row pair with cyclic offset `d`. -/
def fourierCoeff (N d m : ℕ) : ℂ := (fourierRoot N ^ d) ^ m / N
/-- Finite amplitude at frequencies `(m + 1)Ω`. -/
def fourierAmp (N : ℕ) (b : ℕ → ℂ) (Ω t : ℝ) : ℂ :=
  ∑ m ∈ range N, b m * Complex.exp (↑(-((m + 1 : ℕ) : ℝ) * Ω * t) * I)

/-- DERIVED by taking the `d`th power of the primitive root. -/
private lemma fourier_direction (N d : ℕ) :
    fourierRoot N ^ d = Complex.exp (↑(2 * Real.pi * d / N : ℝ) * I) := by
  unfold fourierRoot
  rw [← Complex.exp_mul_natCast]
  congr 1
  push_cast
  ring

/-- DERIVED by conjugating the imaginary Fourier exponent. -/
private lemma fourier_conj (N d : ℕ) : conj (fourierRoot N ^ d) = (fourierRoot N ^ d)⁻¹ := by
  rw [fourier_direction, ← Complex.exp_conj, ← Complex.exp_neg]
  simp [map_ofNat]

/-- The positive-sign Fourier table on `Fin N`, with entries of modulus `1/√N`. -/
def fourierMatrix (N : ℕ) : Matrix (Fin N) (Fin N) ℂ :=
  fun i m => (fourierRoot N ^ i.val) ^ m.val / (Real.sqrt N : ℝ)

/-- MIX c7. DERIVED by summing each pairwise row overlap as a geometric series. -/
theorem fourier_unitary {N : ℕ} (hN : 0 < N) :
    fourierMatrix N ∈ Matrix.unitaryGroup (Fin N) ℂ := by
  have hpr : IsPrimitiveRoot (fourierRoot N) N := isPrimitiveRoot_exp N hN.ne'
  have hn : (N : ℂ) ≠ 0 := by exact_mod_cast hN.ne'
  have hsq : (↑(Real.sqrt N) : ℂ) * ↑(Real.sqrt N) = N := by
    exact_mod_cast Real.mul_self_sqrt (Nat.cast_nonneg N : (0 : ℝ) ≤ N)
  apply Matrix.mem_unitaryGroup_iff.mpr
  ext i j
  let p := fourierRoot N ^ i.val
  let q := fourierRoot N ^ j.val
  have hp : p ^ N = 1 := by
    rw [show p ^ N = (fourierRoot N ^ N) ^ i.val by rw [← pow_mul, ← pow_mul, Nat.mul_comm],
      hpr.pow_eq_one, one_pow]
  have hq : q ^ N = 1 := by
    rw [show q ^ N = (fourierRoot N ^ N) ^ j.val by rw [← pow_mul, ← pow_mul, Nat.mul_comm],
      hpr.pow_eq_one, one_pow]
  have hq0 : q ≠ 0 := pow_ne_zero _ (hpr.ne_zero hN.ne')
  have row (m : Fin N) : fourierMatrix N i m * (star (fourierMatrix N)) m j =
      (p * q⁻¹) ^ m.val / N := by
    change (p ^ m.val / _) * conj (q ^ m.val / _) = _
    rw [map_div₀, map_pow, show conj q = q⁻¹ from fourier_conj _ _, Complex.conj_ofReal,
      div_mul_div_comm, hsq, mul_pow]
  rw [Matrix.mul_apply, Finset.sum_congr rfl (fun m _ => row m),
    ← Finset.sum_div, Fin.sum_univ_eq_sum_range]
  by_cases h : i = j
  · subst j
    have he : p = q := rfl
    rw [he, mul_inv_cancel₀ hq0, Matrix.one_apply_eq]
    simp [hn]
  · have hx : p * q⁻¹ ≠ 1 := fun he => h (Fin.ext (hpr.pow_inj i.isLt j.isLt ((mul_inv_eq_one₀ hq0).mp he)))
    have ha : (p * q⁻¹)^N = 1 := by simp [mul_pow, inv_pow, hp, hq]
    rw [geom_sum_eq hx, ha, sub_self, zero_div, zero_div, Matrix.one_apply_ne h]

/-- DERIVED row-product formula connecting the Fourier coefficients to the table entries. -/
theorem fourier_coeff_row {N : ℕ} [NeZero N] (d m : Fin N) :
    fourierCoeff N d.val m.val =
      fourierMatrix N d m * conj (fourierMatrix N 0 m) := by
  have hsq : (↑(Real.sqrt N) : ℂ) * ↑(Real.sqrt N) = N := by
    exact_mod_cast Real.mul_self_sqrt (Nat.cast_nonneg N : (0 : ℝ) ≤ N)
  simp only [fourierCoeff, fourierMatrix, Fin.val_zero, pow_zero, one_pow, map_div₀,
    map_one, Complex.conj_ofReal, div_mul_div_comm, mul_one, hsq]

/-- DERIVED explicit exponential form of each reciprocal coefficient. -/
theorem fourier_coeff_exp (N d m : ℕ) : fourierCoeff N d m =
    Complex.exp (↑(2 * Real.pi * d * m / N : ℝ) * I) / N := by
  unfold fourierCoeff
  rw [fourier_direction, ← Complex.exp_mul_natCast]
  congr 2
  push_cast
  ring

/-- Instance of `reverse_difference_identity`. MIX c7, DERIVED for every offset `d`
with `N ∤ 2d` at `t = −2πd/(NΩ)`. UNTRACED P02–P04 identify the squared moduli as readings. -/
theorem fourier_disparity {N d : ℕ} (hN : 0 < N) (hd : ¬ N ∣ 2 * d)
    {Ω : ℝ} (hΩ : Ω ≠ 0) :
    ∃ t : ℝ, normSq (fourierAmp N (fourierCoeff N d) Ω t) -
      normSq (fourierAmp N (fun m => conj (fourierCoeff N d m)) Ω t) = -1 := by
  let θ : ℝ := 2 * Real.pi * d / N
  let q := fourierRoot N ^ d
  have hq : q = Complex.exp (↑θ * I) := fourier_direction N d
  have hqn : ‖q‖ = 1 := hq ▸ Complex.norm_exp_ofReal_mul_I θ
  have hq0 : q ≠ 0 := hq ▸ Complex.exp_ne_zero _
  have hN0 : (N : ℂ) ≠ 0 := by exact_mod_cast hN.ne'
  have hphase (m : ℕ) : Complex.exp (↑(-((m + 1 : ℕ) : ℝ) * Ω * (-θ / Ω)) * I) = q ^ (m + 1) := by
    rw [hq, ← Complex.exp_natCast_mul]
    congr 1
    push_cast
    have hΩc : (Ω : ℂ) ≠ 0 := by exact_mod_cast hΩ
    field_simp
  have hs (p : ℂ) : fourierAmp N (fun m => p ^ m / N) Ω (-θ / Ω) =
      (∑ m ∈ range N, (p * q) ^ m) * (q / N) := by
    unfold fourierAmp
    rw [Finset.sum_mul]
    apply Finset.sum_congr rfl
    intro m _
    rw [hphase, pow_succ, mul_pow]
    ring
  have hpr : IsPrimitiveRoot (fourierRoot N) N := isPrimitiveRoot_exp N hN.ne'
  have hmul : q * q = fourierRoot N ^ (2 * d) := by simp [q, two_mul, pow_add]
  have hne : q * q ≠ 1 := by rw [hmul]; exact fun h => hd (hpr.dvd_of_pow_eq_one _ h)
  have hpow : (q * q) ^ N = 1 := by
    rw [hmul, ← pow_mul, Nat.mul_comm, pow_mul, hpr.pow_eq_one, one_pow]
  have hzero : ∑ m ∈ range N, (q * q) ^ m = 0 := by rw [geom_sum_eq hne, hpow, sub_self, zero_div]
  have hf : fourierAmp N (fourierCoeff N d) Ω (-θ / Ω) = 0 := by
    change fourierAmp N (fun m => q ^ m / N) _ _ = _
    rw [hs, hzero, zero_mul]
  have hh : (fun m => conj (fourierCoeff N d m)) = fun m => q⁻¹ ^ m / N := by
    funext m
    simp [fourierCoeff, q, fourier_conj]
  have hr : fourierAmp N (fun m => conj (fourierCoeff N d m)) Ω (-θ / Ω) = q := by
    rw [hh, hs, inv_mul_cancel₀ hq0]
    simp
    field_simp
  refine ⟨-θ / Ω, ?_⟩
  rw [hf, hr, Complex.normSq_eq_norm_sq q, hqn]
  norm_num

/-- MIX c7. DERIVED for every self-inverse offset. Each row coefficient equals its conjugate. -/
theorem fourier_self_inverse {N d : ℕ} (hN : 0 < N) (hd : N ∣ 2 * d) (Ω t : ℝ) :
    fourierAmp N (fourierCoeff N d) Ω t =
      fourierAmp N (fun m => conj (fourierCoeff N d m)) Ω t := by
  let q := fourierRoot N ^ d
  have hpr : IsPrimitiveRoot (fourierRoot N) N := isPrimitiveRoot_exp N hN.ne'
  have hq0 : q ≠ 0 := pow_ne_zero _ (hpr.ne_zero hN.ne')
  have hmul : q * q = 1 := by
    rw [show q * q = fourierRoot N ^ (2 * d) by simp [q, two_mul, pow_add]]
    exact (hpr.pow_eq_one_iff_dvd _).mpr hd
  have hi : q⁻¹ = q := by apply mul_right_cancel₀ hq0; rw [inv_mul_cancel₀ hq0, hmul]
  congr 1
  funext m
  change q ^ m / N = conj (q ^ m / N)
  rw [map_div₀, map_pow, map_natCast, show conj q = q⁻¹ from fourier_conj N d, hi]

/-- Instance of `fourier_disparity`. MIX c7, DERIVED for adjacent rows in every normalized
Fourier table of size at least three. Their squared-amplitude difference attains −1. -/
theorem fourier_adjacent_test {N : ℕ} (hN : 3 ≤ N) {Ω : ℝ} (hΩ : Ω ≠ 0) :
    fourierMatrix N ∈ Matrix.unitaryGroup (Fin N) ℂ ∧
    ∃ t : ℝ, normSq (fourierAmp N (fourierCoeff N 1) Ω t) -
      normSq (fourierAmp N (fun m => conj (fourierCoeff N 1 m)) Ω t) = -1 := by
  refine ⟨fourier_unitary (by omega), fourier_disparity (by omega) ?_ hΩ⟩
  exact Nat.not_dvd_of_pos_of_lt (by decide) (by omega)

/-- Instance of `fourier_self_inverse`. MIX c7, DERIVED zero difference at the midpoint of an even table. -/
theorem fourier_even_offset {N : ℕ} (hN : 0 < N) (he : Even N) (Ω t : ℝ) :
    fourierAmp N (fourierCoeff N (N / 2)) Ω t =
      fourierAmp N (fun m => conj (fourierCoeff N (N / 2) m)) Ω t := by
  apply fourier_self_inverse hN _ Ω t
  obtain ⟨k, rfl⟩ := he
  exact ⟨1, by omega⟩

/-- Instance of `fourier_coeff_exp`. MIX c7, DERIVED signed imaginary part for the three-point table. -/
theorem fourier_n3_pair : ((fourierCoeff 3 1 0) * conj (fourierCoeff 3 1 1)).im =
    -Real.sqrt 3 / 18 := by
  rw [fourier_coeff_exp, fourier_coeff_exp]
  norm_num [Complex.mul_im, Complex.div_ofNat_im, Complex.div_ofNat_re, Complex.exp_im]
  norm_num [map_ofNat, Complex.div_ofNat_im, Complex.exp_im, Complex.div_ofNat_re, Complex.mul_I_re, Complex.mul_I_im]
  rw [show 2 * Real.pi / 3 = Real.pi - Real.pi / 3 by ring, Real.sin_pi_sub, Real.sin_pi_div_three]
  ring

end FourierTable

/-- Instance of `odd_phase_difference`. MIX c5, DERIVED for two routes at arbitrary
strengths and phases. There is exactly one interference pair. -/
theorem odd_phase_two_route_test (A δ φ : Fin 2 → ℝ) :
    Complex.normSq ((A 0 : ℂ) * cis (δ 0 + φ 0) + (A 1 : ℂ) * cis (δ 1 + φ 1)) -
      Complex.normSq ((A 0 : ℂ) * cis (δ 0 - φ 0) + (A 1 : ℂ) * cis (δ 1 - φ 1)) =
    -4 * (A 0 * A 1 * sin (δ 0 - δ 1) * sin (φ 0 - φ 1)) := by
  simpa [Fin.sum_univ_two] using odd_phase_difference A δ φ

/-- Instance of `partner_and_exchange_table`. MIX c6, DERIVED for the three specified
unit charge profiles. Reversing the triangle conjugates its value. -/
theorem closed_product_unit_test :
    let r : ℂ := ↑(Real.sqrt 2 / 2)
    let x : Fin 2 → ℂ := ![1, 0]
    let y : Fin 2 → ℂ := ![r, r]
    let z : Fin 2 → ℂ := ![r, Complex.I * r]
    overlap x x = 1 ∧ overlap y y = 1 ∧ overlap z z = 1 ∧
      closedProduct x y z = (1 + Complex.I) / 4 ∧
      closedProduct z y x = conj ((1 + Complex.I) / 4) := by
  let r : ℂ := ↑(Real.sqrt 2 / 2)
  let x : Fin 2 → ℂ := ![1, 0]
  let y : Fin 2 → ℂ := ![r, r]
  let z : Fin 2 → ℂ := ![r, Complex.I * r]
  change overlap x x = 1 ∧ overlap y y = 1 ∧ overlap z z = 1 ∧
      closedProduct x y z = _ ∧ closedProduct z y x = _
  have hr : r ^ 2 = 1 / 2 := by
    have hs := Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 2)
    have hh : (Real.sqrt 2 / 2)^2 = 1 / 2 := by nlinarith
    simpa [r] using congrArg Complex.ofReal hh
  have hc : conj r = r := Complex.conj_ofReal _
  have hval : closedProduct x y z = (1 + Complex.I) / 4 := by
    simp [closedProduct, overlap, x, y, z, Fin.sum_univ_two, hc]
    linear_combination (1 + Complex.I) * (r^2 + 1/2) * hr
  refine ⟨by simp [overlap,x,Fin.sum_univ_two], ?_, ?_, hval, ?_⟩
  · simp [overlap, y, Fin.sum_univ_two, hc]
    linear_combination 2 * hr
  · simp [overlap, z, Fin.sum_univ_two, hc]
    grind +ring [Complex.I_mul_I]
  · rw [← hval]
    unfold closedProduct
    rw [overlap_swap y z, overlap_swap x y, overlap_swap z x, map_mul, map_mul]
    ring

/-- Instance of `partner_and_exchange_table`. MIX c6, DERIVED image of the principal
argument with unit charge profiles on the original two-component carrier throughout. -/
theorem unit_closed_product_arguments (ψ : ℝ) :
    (∃ x y z : Fin 2 → ℂ, overlap x x = 1 ∧ overlap y y = 1 ∧ overlap z z = 1 ∧
      closedProduct x y z ≠ 0 ∧ (closedProduct x y z).arg = ψ) ↔ ψ ∈ Set.Ioc (-π) π := by
  constructor
  · rintro ⟨x, y, z, _, _, _, _, rfl⟩
    exact ⟨Complex.neg_pi_lt_arg _, Complex.arg_le_pi _⟩
  · intro hψ
    let r (u : ℂ) := (Real.sqrt (1 + Complex.normSq u))⁻¹
    let f (u : ℂ) : Fin 2 → ℂ := ![↑(r u), ↑(r u) * u]
    have hpos (u : ℂ) : 0 < 1 + Complex.normSq u := by linarith [Complex.normSq_nonneg u]
    have hr (u : ℂ) : 0 < r u := inv_pos.mpr (Real.sqrt_pos.mpr (hpos u))
    have hpair (u v : ℂ) : overlap (f u) (f v) =
        ↑(r u * r v) * (1 + conj u * v) := by
      simp [overlap, f, Fin.sum_univ_two]; ring
    have hu (u : ℂ) : overlap (f u) (f u) = 1 := by
      rw [hpair, ← Complex.normSq_eq_conj_mul_self]
      norm_cast
      unfold r
      have h := hpos u
      have hs := Real.mul_self_sqrt h.le
      field_simp
      nlinarith
    let w := cis ψ - 1
    let c := (r 0 * r 1 * (r 1 * r w) * (r w * r 0))
    have hc : 0 < c := mul_pos (mul_pos (mul_pos (hr 0) (hr 1)) (mul_pos (hr 1) (hr w))) (mul_pos (hr w) (hr 0))
    have hval : closedProduct (f 0) (f 1) (f w) = ↑c * cis ψ := by
      simp only [closedProduct, hpair, map_zero, map_one, mul_zero, one_mul, add_zero,
        mul_one, w, c, Complex.ofReal_mul]
      ring
    refine ⟨f 0, f 1, f w, hu _, hu _, hu _, ?_, ?_⟩
    · rw [hval]; exact mul_ne_zero (by exact_mod_cast hc.ne') (Complex.exp_ne_zero _)
    · rw [hval, Complex.arg_ofReal_mul hc _, cis, Complex.arg_exp_mul_I, toIocMod_eq_self]
      simpa only [show -π + 2 * π = π by ring] using hψ

/-! ## space-inertia -/

/-! ### Normalized circle profiles and their nodes -/

open Patterns.Analysis.Spectra (profile_overlap)

/-- The degree-`n` normalized cosine profile with origin `a`. -/
def circleCos (n : ℕ) (a t : ℝ) : ℝ := √2 * cos (n * (t - a))
/-- The corresponding normalized sine profile. -/
def circleSin (n : ℕ) (a t : ℝ) : ℝ := √2 * sin (n * (t - a))
/-- Full-circle overlap with normalized measure `dt/(2π)`. -/
def circlePair (f g : ℝ → ℝ) : ℝ := 1 / (2 * π) * ∫ t in (0 : ℝ)..(2 * π), f t * g t

/-- DERIVED by translating the degree-`k` cosine by a quarter wavelength. -/
private lemma circleSin_shift {k : ℕ} (hk : 0 < k) (a : ℝ) :
    circleSin k a = circleCos k (a + π / (2 * k)) := by
  funext t
  have hk' : (k : ℝ) ≠ 0 := by exact_mod_cast hk.ne'
  rw [circleSin, circleCos, show (k : ℝ) * (t - (a + π / (2 * k))) = k * (t - a) - π / 2 by
    field_simp; ring, cos_sub_pi_div_two]

/-- DERIVED from the shifted cosine overlap, including unequal positive degrees. -/
private lemma circleCS {n m : ℕ} (hn : 0 < n) (hm : 0 < m) (a : ℝ) :
    circlePair (circleCos n a) (circleSin m a) = 0 := by
  rw [circleSin_shift hm]
  unfold circlePair circleCos
  rw [profile_overlap hn hm]
  split_ifs with h
  · subst m
    have hn' : (n : ℝ) ≠ 0 := by exact_mod_cast hn.ne'
    rw [show (n : ℝ) * (a - (a + π / (2 * n))) = -(π / 2) by field_simp; ring,
      cos_neg, cos_pi_div_two]
  · rfl

/-- INERTIA. DERIVED for every common phase and positive degrees from `profile_overlap`,
the cosine derivative and the real zero set of cosine. -/
theorem circle_profiles_any_phase {n m : ℕ} (hn : 0 < n) (hm : 0 < m) (a : ℝ) :
    circlePair (circleCos n a) (circleCos m a) = (if n = m then 1 else 0) ∧
    circlePair (circleSin n a) (circleSin m a) = (if n = m then 1 else 0) ∧
    circlePair (circleCos n a) (circleSin m a) = 0 ∧
    (∫ t in (0 : ℝ)..(2 * π), circleCos n a t * deriv (circleCos n a) t) = 0 ∧
    (∀ t, circleCos n a t = 0 ↔ ∃ j : ℤ, t = a + (2 * j + 1) * π / (2 * n)) := by
  have hn' : (n : ℝ) ≠ 0 := by exact_mod_cast hn.ne'
  refine ⟨?_, ?_, circleCS hn hm a, ?_, ?_⟩
  · simpa [circlePair, circleCos] using profile_overlap hn hm a a
  · rw [circleSin_shift hn, circleSin_shift hm]
    unfold circlePair circleCos
    rw [profile_overlap hn hm]
    split_ifs with h
    · subst m; simp
    · rfl
  · have hd (t : ℝ) : deriv (circleCos n a) t = -(n : ℝ) * circleSin n a t := by
      have h := (((hasDerivAt_id t).sub_const a).const_mul (n : ℝ)).cos.const_mul (√2)
      unfold circleCos circleSin
      simp only [id_eq] at h
      rw [h.deriv]
      ring
    simp_rw [hd, show ∀ t : ℝ, circleCos n a t * (-(n : ℝ) * circleSin n a t) =
        -(n : ℝ) * (circleCos n a t * circleSin n a t) from fun t => by ring]
    rw [intervalIntegral.integral_const_mul]
    have h := circleCS hn hn a
    unfold circlePair at h
    have h0 := (mul_eq_zero.mp h).resolve_left (by positivity)
    rw [h0, mul_zero]
  · intro t
    rw [circleCos, mul_eq_zero, or_iff_right (by positivity : √(2 : ℝ) ≠ 0), cos_eq_zero_iff]
    apply exists_congr
    intro j
    constructor <;> intro h <;> field_simp at h ⊢ <;> linarith

/-- DERIVED by restricting the integer node lattice to the half-open period starting at `a`. -/
theorem circle_nodes_interval {n : ℕ} (hn : 0 < n) (a t : ℝ) :
    (t ∈ Set.Ico a (a + 2 * π) ∧ circleCos n a t = 0) ↔
      ∃ j : Fin (2 * n), t = a + (2 * (j : ℝ) + 1) * π / (2 * n) := by
  have hden : 0 < (2 * n : ℝ) := by positivity
  have hz := (circle_profiles_any_phase hn hn a).2.2.2.2 t
  constructor
  · rintro ⟨⟨hl, hu⟩, h⟩
    obtain ⟨j, rfl⟩ := hz.mp h
    have l : 0 ≤ ((2 * (j : ℝ) + 1) * π / (2 * n)) := by linarith
    have u : (2 * (j : ℝ) + 1) * π / (2 * n) < 2 * π := by linarith
    have lp : 0 ≤ (2 * (j : ℝ) + 1) * π := by
      simpa only [zero_mul] using (le_div_iff₀ hden).mp l
    have up := (div_lt_iff₀ hden).mp u
    have lr : 0 ≤ 2 * (j : ℝ) + 1 := nonneg_of_mul_nonneg_left lp pi_pos
    have ur : 2 * (j : ℝ) + 1 < 4 * n := by
      apply lt_of_mul_lt_mul_right (α := ℝ) (a := π) _ pi_pos.le
      nlinarith only [up]
    have li : 0 ≤ 2 * j + 1 := by exact_mod_cast lr
    have ui : 2 * j + 1 < 4 * (n : ℤ) := by exact_mod_cast ur
    have hj : 0 ≤ j := by omega
    refine ⟨⟨j.toNat, by omega⟩, ?_⟩
    have hc : (j.toNat : ℝ) = (j : ℝ) := by exact_mod_cast Int.toNat_of_nonneg hj
    simp only [hc]
  · rintro ⟨j, rfl⟩
    constructor
    · constructor
      · exact le_add_of_nonneg_right (by positivity)
      · apply add_lt_add_right
        apply (div_lt_iff₀ hden).mpr
        have hj : (j : ℝ) + 1 ≤ 2 * n := by exact_mod_cast j.isLt
        nlinarith [mul_nonneg (sub_nonneg.mpr hj) pi_pos.le, pi_pos]
    · exact hz.mpr ⟨(j.val : ℤ), by simp⟩

/-- DERIVED by cancellation. Distinct indices in the period give distinct nodes. -/
theorem circle_node_injective {n : ℕ} (hn : 0 < n) (a : ℝ) :
    Function.Injective (fun j : Fin (2 * n) => a + (2 * (j : ℝ) + 1) * π / (2 * n)) := by
  intro i j h
  have hden : (2 * n : ℝ) ≠ 0 := by positivity
  have hh := add_left_cancel h
  have hnum := (div_left_inj₀ hden).mp hh
  have hij := mul_right_cancel₀ pi_ne_zero hnum
  apply Fin.ext
  exact_mod_cast (show (i.val : ℝ) = (j.val : ℝ) by linarith)

/-- Instance of `circle_profiles_any_phase`. At phase zero the normalized cosine and sine
families are orthonormal and their mixed overlaps vanish for all positive degrees. -/
theorem circle_zero_phase_test {n m : ℕ} (hn : 0 < n) (hm : 0 < m) :
    circlePair (circleCos n 0) (circleCos m 0) = (if n = m then 1 else 0) ∧
    circlePair (circleSin n 0) (circleSin m 0) = (if n = m then 1 else 0) ∧
    circlePair (circleCos n 0) (circleSin m 0) = 0 := by
  have h := circle_profiles_any_phase hn hm 0
  exact ⟨h.1, h.2.1, h.2.2.1⟩

end GeneralBatch3
