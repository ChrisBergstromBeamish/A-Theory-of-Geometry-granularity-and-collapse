import Mathlib

/-!
# DERIVE-LOCAL-FACTOR scratch (force-electrostatic-overlap, list (a) item a5)

Scratch only: compiled with `lake -d LEAN\patterns env lean`, never built into a root.
Two general statements, each over its whole class:

* LF-2 `offset_zero_on_region_iff_factor_const`: for every factor that is a function of place,
  every share on every finite set of places in a region has its centre of odds at its own centre
  exactly when the factor is the same at every place of the region (every real vector space of places).
* LF-4, the declarations `phase_keeps`, `mirror_reverses`, `like_pair`, `mirror_pair`,
  `circular_iff_no_mirror_cross`, `circular_floor`, `circular_mirror_no_interference` (no declaration
  is named `charge_pair_cross_terms`; the card's name stands for these together): on one mode of the
  electric space K_Q, the joint of a state with a phase-shifted copy (like charge) and with the mirror
  of a phase-shifted copy (opposite charge), their charge and energy, exactly, for every state,
  amplitudes and phase; the mirror cross terms vanish at every phase exactly on the circular states.

Fix round (FIX-DERIVE-LOCAL-FACTOR, 6 December 2026): docstrings corrected (the card's name; `Kc` is
ω·K(m)); carried from the check's `CheckLocalFactor.lean` (CHECK-DERIVE-LOCAL-FACTOR), each general in
its class and a step inside a result, not a card: `reversal_ratio_common_iff` (LF-3 (i)) and
`mixed_part_sign` (objection 20); and the check's two members of LF-2, as LF-2's tests. No statement
of the first version changed.

Variables of LF-4: `u = ω·A` (the amplitude scaled by the mode's angular frequency) and `B` (the
velocity), so that the free motion over a phase φ is the rotation u' = u cos φ + B sin φ,
B' = B cos φ − u sin φ in each component; `Jn u B = u₁B₂ − u₂B₁` is ω J/μ and
`En u B = |B|² + |u|²` is 2E/μ, for the mode's constants μ, ω > 0.
-/

open Finset Real

namespace DeriveLocalFactor

/-! ## LF-2 -/

section Offset

variable {E : Type*} [AddCommGroup E] [Module ℝ E]

/-- F-2's centre of the odds: the centre of the places weighted by share times factor. -/
noncomputable def oddsCentre {ι : Type*} [Fintype ι] (p v : ι → ℝ) (x : ι → E) : E :=
  (∑ i, p i * v i)⁻¹ • ∑ i, (p i * v i) • x i

/-- F-2's own centre of the wave: the centre of the places weighted by the share alone. -/
noncomputable def ownCentre {ι : Type*} [Fintype ι] (p : ι → ℝ) (x : ι → E) : E :=
  (∑ i, p i)⁻¹ • ∑ i, p i • x i

/-- A factor the same at every place of the share's places leaves the centre of the odds at the
wave's own centre (F-2 (ii), restated for this file's definitions). -/
theorem oddsCentre_eq_ownCentre_of_const {ι : Type*} [Fintype ι] (p : ι → ℝ) (x : ι → E)
    (k : ℝ) (hk : k ≠ 0) :
    oddsCentre p (fun _ => k) x = ownCentre p x := by
  unfold oddsCentre ownCentre
  have h1 : (∑ i, p i * k) = (∑ i, p i) * k := by rw [Finset.sum_mul]
  have h2 : (∑ i, (p i * k) • x i) = k • ∑ i, p i • x i := by
    rw [Finset.smul_sum]
    refine Finset.sum_congr rfl (fun i _ => ?_)
    rw [smul_smul, mul_comm]
  rw [h1, h2, smul_smul]
  by_cases hp : (∑ i, p i) = 0
  · simp [hp]
  · congr 1
    field_simp

/-- **LF-2.** For every real vector space of places, every factor `w` that is positive on a region
`V`: every share on every finite set of places in `V` (shares ≥ 0, total > 0) has its centre of odds
at its own centre, exactly when `w` takes one value at every place of `V`. -/
theorem offset_zero_on_region_iff_factor_const (w : E → ℝ) (V : Set E)
    (hpos : ∀ y ∈ V, 0 < w y) :
    (∀ (ι : Type) [Fintype ι] (p : ι → ℝ) (x : ι → E),
        (∀ i, 0 ≤ p i) → (∀ i, x i ∈ V) → 0 < ∑ i, p i →
        oddsCentre p (fun i => w (x i)) x = ownCentre p x) ↔
      ∀ y ∈ V, ∀ z ∈ V, w y = w z := by
  constructor
  · intro h y hy z hz
    -- the share one-and-one on the two places y and z
    have e := h (Fin 2) (fun _ => 1) ![y, z] (fun _ => zero_le_one)
      (fun i => by fin_cases i <;> simp [hy, hz]) (by simp)
    simp only [oddsCentre, ownCentre, Fin.sum_univ_two, Matrix.cons_val_zero,
      Matrix.cons_val_one, one_mul, one_smul] at e
    have hwy := hpos y hy
    have hwz := hpos z hz
    have hs : w y + w z ≠ 0 := by positivity
    -- clear the inverses: 2 (w y • y + w z • z) = (w y + w z) • (y + z)
    have e2 : (2 : ℝ) • (w y • y + w z • z) = (w y + w z) • (y + z) := by
      have := congrArg (fun v => ((2 : ℝ) * (w y + w z)) • v) e
      simp only [smul_smul] at this
      have l : (2 : ℝ) * (w y + w z) * (w y + w z)⁻¹ = 2 := by field_simp
      have r : (2 : ℝ) * (w y + w z) * ((1 : ℝ) + 1)⁻¹ = w y + w z := by ring
      rw [l, r] at this
      exact this
    -- so (w y − w z) • (y − z) = 0
    have e3 : (w y - w z) • (y - z) = 0 := by
      have : (w y - w z) • (y - z) = (2 : ℝ) • (w y • y + w z • z) - (w y + w z) • (y + z) := by
        simp only [sub_smul, smul_sub, add_smul, smul_add, two_smul]
        abel
      rw [this, e2, sub_self]
    rcases smul_eq_zero.mp e3 with h0 | h0
    · linarith
    · rw [sub_eq_zero.mp h0]
  · intro hc ι _ p x _ hx hP
    -- every place carries the factor of one chosen place
    obtain ⟨i0, -, -⟩ := Finset.exists_ne_zero_of_sum_ne_zero (ne_of_gt hP)
    have hfun : (fun i => w (x i)) = fun _ => w (x i0) := by
      funext i
      exact hc (x i) (hx i) (x i0) (hx i0)
    rw [hfun]
    exact oddsCentre_eq_ownCentre_of_const p x (w (x i0)) (ne_of_gt (hpos _ (hx i0)))

end Offset

/-! ## LF-4: the charge and energy of two charges on one mode of K_Q -/

section Cancel

/-- ω·J/μ of one mode, in the variables u = ω·A and B. -/
def Jn (u1 u2 B1 B2 : ℝ) : ℝ := u1 * B2 - u2 * B1

/-- 2E/μ of one mode, in the variables u = ω·A and B. -/
def En (u1 u2 B1 B2 : ℝ) : ℝ := B1 ^ 2 + B2 ^ 2 + u1 ^ 2 + u2 ^ 2

/-- The mirror cross coefficient for the charge, (u₁u₂ + B₁B₂) = ω·K(m) in the derivation's
notation: K(m) = ω A₁A₂ + B₁B₂/ω = (u₁u₂ + B₁B₂)/ω. -/
def Kc (u1 u2 B1 B2 : ℝ) : ℝ := u1 * u2 + B1 * B2

/-- The mirror cross coefficient for the energy, Q(m) = B₁² − B₂² + ω²(A₁² − A₂²). -/
def Qc (u1 u2 B1 B2 : ℝ) : ℝ := B1 ^ 2 - B2 ^ 2 + u1 ^ 2 - u2 ^ 2

/-- The free motion over a phase keeps the charge and the energy of the mode. -/
theorem phase_keeps (u1 u2 B1 B2 φ : ℝ) :
    Jn (u1 * cos φ + B1 * sin φ) (u2 * cos φ + B2 * sin φ)
        (B1 * cos φ - u1 * sin φ) (B2 * cos φ - u2 * sin φ) = Jn u1 u2 B1 B2 ∧
    En (u1 * cos φ + B1 * sin φ) (u2 * cos φ + B2 * sin φ)
        (B1 * cos φ - u1 * sin φ) (B2 * cos φ - u2 * sin φ) = En u1 u2 B1 B2 := by
  have h := sin_sq_add_cos_sq φ
  constructor
  · unfold Jn; linear_combination (-B1 * u2 + B2 * u1) * h
  · unfold En; linear_combination (B1 ^ 2 + B2 ^ 2 + u1 ^ 2 + u2 ^ 2) * h

/-- The mirror reverses the charge and keeps the energy. -/
theorem mirror_reverses (u1 u2 B1 B2 : ℝ) :
    Jn u1 (-u2) B1 (-B2) = -Jn u1 u2 B1 B2 ∧ En u1 (-u2) B1 (-B2) = En u1 u2 B1 B2 := by
  constructor
  · unfold Jn; ring
  · unfold En; ring

/-- **LF-4 (i), like charges.** A state and `b` times its copy a phase φ later, with `a` times the
state: charge and energy are (a² + b² + 2ab cos φ) times the state's, for every state, a, b, φ. -/
theorem like_pair (u1 u2 B1 B2 a b φ : ℝ) :
    Jn (a * u1 + b * (u1 * cos φ + B1 * sin φ)) (a * u2 + b * (u2 * cos φ + B2 * sin φ))
        (a * B1 + b * (B1 * cos φ - u1 * sin φ)) (a * B2 + b * (B2 * cos φ - u2 * sin φ))
      = (a ^ 2 + b ^ 2 + 2 * a * b * cos φ) * Jn u1 u2 B1 B2 ∧
    En (a * u1 + b * (u1 * cos φ + B1 * sin φ)) (a * u2 + b * (u2 * cos φ + B2 * sin φ))
        (a * B1 + b * (B1 * cos φ - u1 * sin φ)) (a * B2 + b * (B2 * cos φ - u2 * sin φ))
      = (a ^ 2 + b ^ 2 + 2 * a * b * cos φ) * En u1 u2 B1 B2 := by
  have h := sin_sq_add_cos_sq φ
  constructor
  · unfold Jn; linear_combination b ^ 2 * (-B1 * u2 + B2 * u1) * h
  · unfold En; linear_combination b ^ 2 * (B1 ^ 2 + B2 ^ 2 + u1 ^ 2 + u2 ^ 2) * h

/-- **LF-4 (ii), opposite charges.** A state and `b` times the mirror of its copy a phase φ later,
with `a` times the state: the charge is (a² − b²) times the state's plus 2ab·Kc·sin φ, the energy
(a² + b²) times the state's plus 2ab·Qc·cos φ, for every state, a, b, φ. -/
theorem mirror_pair (u1 u2 B1 B2 a b φ : ℝ) :
    Jn (a * u1 + b * (u1 * cos φ + B1 * sin φ)) (a * u2 + b * (-(u2 * cos φ + B2 * sin φ)))
        (a * B1 + b * (B1 * cos φ - u1 * sin φ)) (a * B2 + b * (-(B2 * cos φ - u2 * sin φ)))
      = (a ^ 2 - b ^ 2) * Jn u1 u2 B1 B2 + 2 * a * b * Kc u1 u2 B1 B2 * sin φ ∧
    En (a * u1 + b * (u1 * cos φ + B1 * sin φ)) (a * u2 + b * (-(u2 * cos φ + B2 * sin φ)))
        (a * B1 + b * (B1 * cos φ - u1 * sin φ)) (a * B2 + b * (-(B2 * cos φ - u2 * sin φ)))
      = (a ^ 2 + b ^ 2) * En u1 u2 B1 B2 + 2 * a * b * Qc u1 u2 B1 B2 * cos φ := by
  have h := sin_sq_add_cos_sq φ
  constructor
  · unfold Jn Kc; linear_combination -b ^ 2 * (-B1 * u2 + B2 * u1) * h
  · unfold En Qc; linear_combination b ^ 2 * (B1 ^ 2 + B2 ^ 2 + u1 ^ 2 + u2 ^ 2) * h

/-- **LF-4 (iii).** Both mirror cross coefficients vanish exactly on the circular states,
B = (−u₂, u₁) or B = (u₂, −u₁) (B = ±ω·R₉₀·A), the states on which ω|J| = E. -/
theorem circular_iff_no_mirror_cross (u1 u2 B1 B2 : ℝ) :
    (Kc u1 u2 B1 B2 = 0 ∧ Qc u1 u2 B1 B2 = 0) ↔
      ((B1 = -u2 ∧ B2 = u1) ∨ (B1 = u2 ∧ B2 = -u1)) := by
  unfold Kc Qc
  constructor
  · rintro ⟨hK, hQ⟩
    have hprod : ((B1 + u2) ^ 2 + (B2 - u1) ^ 2) * ((B1 - u2) ^ 2 + (B2 + u1) ^ 2) =
        (B1 ^ 2 - B2 ^ 2 + u1 ^ 2 - u2 ^ 2) ^ 2 + 4 * (u1 * u2 + B1 * B2) ^ 2 := by ring
    rw [hK, hQ] at hprod
    norm_num at hprod
    rcases hprod with h1 | h1
    · left
      have ha : (B1 + u2) ^ 2 = 0 := by nlinarith [sq_nonneg (B1 + u2), sq_nonneg (B2 - u1)]
      have hb : (B2 - u1) ^ 2 = 0 := by nlinarith [sq_nonneg (B1 + u2), sq_nonneg (B2 - u1)]
      constructor
      · have := pow_eq_zero_iff (n := 2) (by norm_num) |>.mp ha; linarith
      · have := pow_eq_zero_iff (n := 2) (by norm_num) |>.mp hb; linarith
    · right
      have ha : (B1 - u2) ^ 2 = 0 := by nlinarith [sq_nonneg (B1 - u2), sq_nonneg (B2 + u1)]
      have hb : (B2 + u1) ^ 2 = 0 := by nlinarith [sq_nonneg (B1 - u2), sq_nonneg (B2 + u1)]
      constructor
      · have := pow_eq_zero_iff (n := 2) (by norm_num) |>.mp ha; linarith
      · have := pow_eq_zero_iff (n := 2) (by norm_num) |>.mp hb; linarith
  · rintro (⟨h1, h2⟩ | ⟨h1, h2⟩) <;> (subst h1; subst h2; constructor <;> ring)

/-- On the circular states, ω|J| = E: in these variables |Jn| · 2 = En. -/
theorem circular_floor (u1 u2 : ℝ) :
    2 * Jn u1 u2 (-u2) u1 = En u1 u2 (-u2) u1 ∧ 2 * Jn u1 u2 u2 (-u1) = -En u1 u2 u2 (-u1) := by
  constructor <;> (unfold Jn En; ring)

/-- **LF-4 (iv), the cancellation (msg_926) at every phase.** For every circular state, every a, b
and every phase φ, a times the state joined with b times the mirror of its copy a phase φ later has
charge (a² − b²) times the state's and energy (a² + b²) times the state's: no cross term at all. -/
theorem circular_mirror_no_interference (u1 u2 B1 B2 a b φ : ℝ)
    (hc : (B1 = -u2 ∧ B2 = u1) ∨ (B1 = u2 ∧ B2 = -u1)) :
    Jn (a * u1 + b * (u1 * cos φ + B1 * sin φ)) (a * u2 + b * (-(u2 * cos φ + B2 * sin φ)))
        (a * B1 + b * (B1 * cos φ - u1 * sin φ)) (a * B2 + b * (-(B2 * cos φ - u2 * sin φ)))
      = (a ^ 2 - b ^ 2) * Jn u1 u2 B1 B2 ∧
    En (a * u1 + b * (u1 * cos φ + B1 * sin φ)) (a * u2 + b * (-(u2 * cos φ + B2 * sin φ)))
        (a * B1 + b * (B1 * cos φ - u1 * sin φ)) (a * B2 + b * (-(B2 * cos φ - u2 * sin φ)))
      = (a ^ 2 + b ^ 2) * En u1 u2 B1 B2 := by
  obtain ⟨hK, hQ⟩ := (circular_iff_no_mirror_cross u1 u2 B1 B2).mpr hc
  obtain ⟨hJ, hE⟩ := mirror_pair u1 u2 B1 B2 a b φ
  rw [hK] at hJ
  rw [hQ] at hE
  constructor
  · rw [hJ]; ring
  · rw [hE]; ring

/-- A member of the class (non-emptiness): the unit circular state, a = b = 1, every φ, gives
charge zero and twice the energy. -/
example (φ : ℝ) :
    Jn (1 * 1 + 1 * (1 * cos φ + 0 * sin φ)) (1 * 0 + 1 * (-(0 * cos φ + 1 * sin φ)))
        (1 * 0 + 1 * (0 * cos φ - 1 * sin φ)) (1 * 1 + 1 * (-(1 * cos φ - 0 * sin φ))) = 0 := by
  have := (circular_mirror_no_interference 1 0 0 1 1 1 φ (Or.inl ⟨by norm_num, rfl⟩)).1
  rw [this]; unfold Jn; ring

end Cancel

/-! ## Carried from the check (CHECK-DERIVE-LOCAL-FACTOR, `CheckLocalFactor.lean` and
`DeriveLocalFactor_members.lean` in `LEAN\patterns_codex2\check_local_factor\`) -/

section Carried

/-- LF-2's two sides are each met by some factor (the check's members; LF-2's tests): the factor
one value everywhere meets the left side. -/
example : ∀ (ι : Type) [Fintype ι] (p : ι → ℝ) (x : ι → ℝ), (∀ i, 0 ≤ p i) →
    (∀ i, x i ∈ (Set.univ : Set ℝ)) → 0 < ∑ i, p i →
    oddsCentre p (fun i => (fun _ : ℝ => (1:ℝ)) (x i)) x = ownCentre p x :=
  (offset_zero_on_region_iff_factor_const (fun _ => (1:ℝ)) Set.univ
    (fun _ _ => one_pos)).mpr (fun _ _ _ _ => rfl)

/-- ... and the factor 1 + y² on ℝ does not. -/
example : ¬ (∀ (ι : Type) [Fintype ι] (p : ι → ℝ) (x : ι → ℝ), (∀ i, 0 ≤ p i) →
    (∀ i, x i ∈ (Set.univ : Set ℝ)) → 0 < ∑ i, p i →
    oddsCentre p (fun i => (fun y : ℝ => 1 + y ^ 2) (x i)) x = ownCentre p x) := by
  intro h
  have := (offset_zero_on_region_iff_factor_const (fun y : ℝ => 1 + y ^ 2)
    Set.univ (fun y _ => by positivity)).mp h 0 (Set.mem_univ _) 1 (Set.mem_univ _)
  norm_num at this

/-- (The check's statement, carried; a step inside LF-3 (i).) Under ONE-RATE, for given rods, if the
receiver's reversal turns f = g + e into g − e, the ratio of the factors 1/f at two options is the
same for both signs exactly when e₁ g₂ = e₂ g₁. For every finite set of options it holds pair by pair. -/
theorem reversal_ratio_common_iff (g1 g2 e1 e2 : ℝ) (h1 : g1 + e1 ≠ 0) (h2 : g2 + e2 ≠ 0) :
    (g1 - e1) / (g1 + e1) = (g2 - e2) / (g2 + e2) ↔ e1 * g2 = e2 * g1 := by
  rw [div_eq_div_iff h1 h2]
  constructor <;> intro h <;> linarith

/-- (The check's statement, carried; the answer to objection 20.) The part of 1/f odd in both x and
y, with f = G − x − y, has the sign of x·y wherever all four values of f are positive:
1/(G−x−y) − 1/(G+x−y) − 1/(G−x+y) + 1/(G+x+y) ≥ 0 when x·y ≥ 0 (no estimate). -/
theorem mixed_part_sign (G x y : ℝ) (hxy : 0 ≤ x * y)
    (h1 : 0 < G - x - y) (h2 : 0 < G + x - y) (h3 : 0 < G - x + y) (h4 : 0 < G + x + y) :
    0 ≤ 1 / (G - x - y) - 1 / (G + x - y) - 1 / (G - x + y) + 1 / (G + x + y) := by
  have hG : 0 < G := by linarith
  have e : 1 / (G - x - y) - 1 / (G + x - y) - 1 / (G - x + y) + 1 / (G + x + y)
      = 2 * G * (4 * (x * y)) /
        (((G - x - y) * (G + x + y)) * ((G + x - y) * (G - x + y))) := by
    field_simp
    ring
  rw [e]
  apply div_nonneg
  · have : 0 ≤ 4 * (x * y) := by linarith
    positivity
  · exact le_of_lt (mul_pos (mul_pos h1 h4) (mul_pos h2 h3))

/-- The class of `mixed_part_sign` is not empty (the check's member). -/
example : 0 ≤ 1 / ((3:ℝ) - 1 - 1) - 1 / (3 + 1 - 1) - 1 / (3 - 1 + 1) + 1 / (3 + 1 + 1) :=
  mixed_part_sign 3 1 1 (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num)

end Carried

end DeriveLocalFactor

#print axioms DeriveLocalFactor.offset_zero_on_region_iff_factor_const
#print axioms DeriveLocalFactor.oddsCentre_eq_ownCentre_of_const
#print axioms DeriveLocalFactor.phase_keeps
#print axioms DeriveLocalFactor.mirror_reverses
#print axioms DeriveLocalFactor.like_pair
#print axioms DeriveLocalFactor.mirror_pair
#print axioms DeriveLocalFactor.circular_iff_no_mirror_cross
#print axioms DeriveLocalFactor.circular_floor
#print axioms DeriveLocalFactor.circular_mirror_no_interference
#print axioms DeriveLocalFactor.reversal_ratio_common_iff
#print axioms DeriveLocalFactor.mixed_part_sign
