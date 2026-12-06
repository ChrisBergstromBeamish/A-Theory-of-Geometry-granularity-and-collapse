import Mathlib

/-!
# CHECK-COLOUR-C6: the checker's own Lean (scratch; not a root file)

Compiled with `lake -d LEAN\patterns env lean CheckColourC6.lean`.
Written by the independent check of DERIVE-COLOUR-C6; proofs are the checker's own.

* `cycle_lattice_check`: the closed cycles of the three commuting flows of the twisted loop
  (the deriver's `closed_cycle_lattice`, same statement, proved again).
* `trip_readings`: the three readings of "one trip" on a turn that returns the wave times −1
  (once round with the sign outside the multiplier; once round with the sign inside; the least
  run that returns the wave unchanged) give three different lattices in one unit s.
* `unit_sign_flow_trivial`: a continuous family of the two value maps ±1 of one real value,
  starting at the identity, is the identity (a clopen-set proof, not the deriver's).
* `rotation_is_point_map_iff`: Lemma P on one mode (proved again).
* `re_scale_kept_iff`, `re_det_kept_iff`: Re(c·z) = Re z for every z exactly when c = 1; so an
  action term Re det(φ, ∂φ, ∂_τφ) on values ℂ³ is kept by a unitary U exactly when det U = 1.
* `level_eight_iff`: g² − 1 = 8 exactly at g = 3 (one level of three oscillators).
-/

namespace CheckColourC6

open Real

/-! ## 1. The closed cycles -/

theorem cycle_lattice_check (α β γ : ℝ) :
    (∀ b : ℤ, ∃ k : ℤ, α * ((b : ℝ) + 1/2) + β + γ * |(b : ℝ) + 1/2| = k) ↔
    ∃ a c k : ℤ, α = a ∧ γ = c ∧ β = k + ((a : ℝ) + c) / 2 := by
  constructor
  · intro h
    obtain ⟨p, hp⟩ := h 0
    obtain ⟨q, hq⟩ := h (-1)
    obtain ⟨r, hr⟩ := h 1
    have e0 : |((0 : ℤ) : ℝ) + 1/2| = 1/2 := by norm_num [abs_of_pos]
    have e1 : |((-1 : ℤ) : ℝ) + 1/2| = 1/2 := by norm_num [abs_of_neg]
    have e2 : |((1 : ℤ) : ℝ) + 1/2| = 3/2 := by norm_num [abs_of_pos]
    rw [e0] at hp
    rw [e1] at hq
    rw [e2] at hr
    push_cast at hp hq hr
    -- α = p − q; α + γ = r − p
    refine ⟨p - q, r - 2 * p + q, 2 * p - r, ?_, ?_, ?_⟩
    · push_cast; linarith
    · push_cast; linarith
    · push_cast; linarith
  · rintro ⟨a, c, k, rfl, rfl, rfl⟩ b
    rcases le_or_gt 0 b with hb | hb
    · have : (0 : ℝ) ≤ (b : ℝ) + 1/2 := by
        have : (0 : ℝ) ≤ (b : ℝ) := by exact_mod_cast hb
        linarith
      refine ⟨(a + c) * b + a + c + k, ?_⟩
      rw [abs_of_nonneg this]; push_cast; ring
    · have : (b : ℝ) + 1/2 < 0 := by
        have : (b : ℝ) ≤ -1 := by exact_mod_cast (show b ≤ -1 by omega)
        linarith
      refine ⟨(a - c) * b + a + k, ?_⟩
      rw [abs_of_neg this]; push_cast; ring

/-! ## 2. Three readings of one trip on a turn that returns −1 -/

/-- Once round, the sign outside the multiplier (the approved math read on the circuit). -/
def T1 (s J : ℝ) : Prop := ∃ n : ℤ, J = n * s
/-- Once round, the sign inside the multiplier (TRIP-SIGN). -/
def T2 (s J : ℝ) : Prop := ∃ n : ℤ, J = ((n : ℝ) + 1/2) * s
/-- The least run that returns the wave unchanged (twice round). -/
def T3 (s J : ℝ) : Prop := ∃ n : ℤ, 2 * J = n * s

theorem trip_readings (s : ℝ) (hs : s ≠ 0) :
    (∀ J, T1 s J → T3 s J) ∧ (∀ J, T2 s J → T3 s J) ∧ (∀ J, ¬ (T1 s J ∧ T2 s J)) ∧
    (∀ J, T3 s J → T1 s J ∨ T2 s J) ∧ (T3 s (s/2) ∧ T2 s (s/2) ∧ ¬ T1 s (s/2)) ∧
    (T1 s 0 ∧ ¬ T2 s 0) := by
  refine ⟨?_, ?_, ?_, ?_, ⟨?_, ?_, ?_⟩, ?_, ?_⟩
  · rintro J ⟨n, rfl⟩; exact ⟨2 * n, by push_cast; ring⟩
  · rintro J ⟨n, rfl⟩; exact ⟨2 * n + 1, by push_cast; ring⟩
  · rintro J ⟨⟨n, hn⟩, ⟨m, hm⟩⟩
    have h : ((n : ℝ) - m - 1/2) * s = 0 := by rw [hn] at hm; linarith
    rcases mul_eq_zero.mp h with h | h
    · have h2 : ((2 * (n - m) : ℤ) : ℝ) = 1 := by push_cast; linarith
      have h3 : (2 * (n - m) : ℤ) = 1 := by exact_mod_cast h2
      omega
    · exact hs h
  · rintro J ⟨n, hn⟩
    rcases Int.even_or_odd n with ⟨k, hk⟩ | ⟨k, hk⟩
    · left; refine ⟨k, ?_⟩
      have : (n : ℝ) = 2 * k := by rw [hk]; push_cast; ring
      rw [this] at hn; linarith
    · right; refine ⟨k, ?_⟩
      have : (n : ℝ) = 2 * k + 1 := by rw [hk]; push_cast; ring
      rw [this] at hn; linarith
  · exact ⟨1, by push_cast; ring⟩
  · exact ⟨0, by push_cast; ring⟩
  · rintro ⟨n, hn⟩
    have h : ((n : ℝ) - 1/2) * s = 0 := by linarith
    rcases mul_eq_zero.mp h with h | h
    · have h2 : ((2 * n : ℤ) : ℝ) = 1 := by push_cast; linarith
      have h3 : (2 * n : ℤ) = 1 := by exact_mod_cast h2
      omega
    · exact hs h
  · exact ⟨0, by simp⟩
  · rintro ⟨n, hn⟩
    have h : ((n : ℝ) + 1/2) * s = 0 := by linarith
    rcases mul_eq_zero.mp h with h | h
    · have h2 : ((2 * n + 1 : ℤ) : ℝ) = 0 := by push_cast; linarith
      have h3 : (2 * n + 1 : ℤ) = 0 := by exact_mod_cast h2
      omega
    · exact hs h

/-! ## 3. One real value has no continuous value flow (a clopen proof) -/

theorem unit_sign_flow_trivial (R : ℝ → ℝ) (hR : Continuous R) (hsq : ∀ t, R t * R t = 1)
    (h0 : R 0 = 1) : ∀ t, R t = 1 := by
  have pm : ∀ t, R t = 1 ∨ R t = -1 := by
    intro t
    have : (R t - 1) * (R t + 1) = 0 := by have := hsq t; ring_nf; linarith
    rcases mul_eq_zero.mp this with h | h
    · left; linarith
    · right; linarith
  have hset : {t | R t = 1} = {t | 0 < R t} := by
    ext t
    show R t = 1 ↔ 0 < R t
    rcases pm t with h | h
    · rw [h]; norm_num
    · rw [h]; norm_num
  have hclopen : IsClopen {t : ℝ | R t = 1} := by
    refine ⟨isClosed_eq hR continuous_const, ?_⟩
    rw [hset]; exact isOpen_lt continuous_const hR
  have huniv := hclopen.eq_univ ⟨0, h0⟩
  intro t
  have : t ∈ {t : ℝ | R t = 1} := by rw [huniv]; trivial
  exact this

/-! ## 4. Lemma P on one mode -/

theorem rotation_is_point_map_iff (θ l : ℝ) :
    (∀ x y : ℝ, Real.cos θ * x - Real.sin θ * y = l * x ∧ Real.sin θ * x + Real.cos θ * y = l * y)
      ↔ Real.sin θ = 0 ∧ Real.cos θ = l := by
  constructor
  · intro h
    obtain ⟨h1, h2⟩ := h 1 0
    exact ⟨by linarith, by linarith⟩
  · rintro ⟨hs, hc⟩ x y
    rw [hs, hc]; constructor <;> ring

/-! ## 5. An action term that keeps exactly the maps with det U = 1 -/

theorem re_scale_kept_iff (c : ℂ) : (∀ z : ℂ, (c * z).re = z.re) ↔ c = 1 := by
  constructor
  · intro h
    have h1 := h 1
    have hI := h Complex.I
    simp [Complex.mul_re] at h1 hI
    apply Complex.ext <;> simp <;> linarith
  · rintro rfl z; simp

theorem re_det_kept_iff (U : Matrix (Fin 3) (Fin 3) ℂ) :
    (∀ M : Matrix (Fin 3) (Fin 3) ℂ, (Matrix.det (U * M)).re = (Matrix.det M).re) ↔
      Matrix.det U = 1 := by
  rw [← re_scale_kept_iff]
  constructor
  · intro h z
    have hM := h (Matrix.diagonal ![z, 1, 1])
    rw [Matrix.det_mul, Matrix.det_diagonal] at hM
    simpa [Fin.prod_univ_three] using hM
  · intro h M
    rw [Matrix.det_mul]; exact h _

/-! ## 6. Eight on one level -/

theorem level_eight_iff (g : ℕ) : g * g = 9 ↔ g = 3 := by
  constructor
  · intro h
    have : g ≤ 3 := by nlinarith
    interval_cases g <;> omega
  · rintro rfl; rfl

end CheckColourC6

#print axioms CheckColourC6.cycle_lattice_check
#print axioms CheckColourC6.trip_readings
#print axioms CheckColourC6.unit_sign_flow_trivial
#print axioms CheckColourC6.rotation_is_point_map_iff
#print axioms CheckColourC6.re_scale_kept_iff
#print axioms CheckColourC6.re_det_kept_iff
#print axioms CheckColourC6.level_eight_iff
