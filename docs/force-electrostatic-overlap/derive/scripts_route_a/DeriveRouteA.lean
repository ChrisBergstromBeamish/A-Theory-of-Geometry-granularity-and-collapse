import Mathlib

/-!
# DERIVE-ROUTE-A scratch (force-electrostatic-overlap, E-3, route (a) under P-WAVE-KEPT)

Scratch only: compiled with `lake -d LEAN\patterns env lean DeriveRouteA.lean`,
never built into a root. Four general statements, each over its whole class:

* RA-1 `parity_decomposition`, `e4i_iff_parity`, `e4i_parity_necessary`, `e4i_parity_sufficient`,
  `equal_sizes_iff_parity`: for every function of the receiver's and the source's charge signs (four
  reals: the offset along n at (+,+), (−,−), (+,−), (−,+)), its four parity parts; E-4 (i) (like apart,
  opposite together) exactly when minus the part odd in both exceeds every combination of the other
  three; one size in the pattern O(+,+) = O(−,−) = −O(+,−) = −O(−,+) exactly when the other three
  parts are zero, and, besides, the observed signs exactly when also the part odd in both is
  negative (FIX-DERIVE-ROUTE-A, correction C1 of CHECK-DERIVE-ROUTE-A: `equal_sizes_iff_parity`
  carries the one size only; X1h is one size with like together).
* RA-2 `offsetAlong_eq`, `route_a_reversal_iff`: for every finite share and every factor f = g ± e
  positive at every option, the offset along n of the odds under 1/(g + e) and under 1/(g − e) have
  opposite signs exactly when |S(e/(g² − e²))| > |S(g/(g² − e²))|, S the share's covariance sum with
  the place along n.
* RA-3 `stationary_odd`, `stationary_interaction_even`: for every member Ω of the charge-coupling family
  with Ω(−z) = 2Ω(0) − Ω(z) and derivative dΩ, every k and every symmetric set I in which the
  stationary point of k z²/2 + J Ω(z) is unique for every J: the stationary point is odd in J, and
  the interaction J Ω at it changes by −2 J Ω(0) when J reverses (even in J exactly when Ω(0) = 0).
* RA-4 `tilted_mean_mono`: for every finite share and every function u of the options, the mean of u
  under the share tilted by e^{t u} does not decrease as t grows. Its reading (in the derivation, not
  here): where the clock-rate gradient a_f := −C²∇ln f is one vector across the receiver's places,
  the offset (the force) is a strictly increasing bounded function of |a_f|; a_f is not a force.

FIX-DERIVE-ROUTE-A (6 December 2026): this file is the checker's `CheckRouteA.lean` (the deriver's
scratch byte for byte, SHA-256 5cb50b82…6d299892, with the checker's additions appended), with two
docstrings corrected (this header's RA-1 line and RA-1 (iv)); no statement changed. Carried from the
check: `CheckRouteA.source_as_receiver_iff` (a step inside RA-2 (ii)), `CheckRouteA.lfc1_signs_one_size_iff`
(LF-C1 widened, an instance of RA-1 by substitution), and three members (`example`s). The X4 and X10
computations are in the check's `check_route_a.py`, not in Lean.
-/

open Finset Real

namespace DeriveRouteA

/-! ## RA-1: the parity parts of the offset along n, and E-4 (i) -/

section Parity

/-- The part even in both signs. Arguments: L₁ = O(+,+), L₂ = O(−,−), P₁ = O(+,−), P₂ = O(−,+). -/
noncomputable def Oee (L₁ L₂ P₁ P₂ : ℝ) : ℝ := (L₁ + L₂ + P₁ + P₂) / 4
/-- The part odd in the receiver's sign, even in the source's. -/
noncomputable def Ooe (L₁ L₂ P₁ P₂ : ℝ) : ℝ := (L₁ - L₂ + P₁ - P₂) / 4
/-- The part even in the receiver's sign, odd in the source's. -/
noncomputable def Oeo (L₁ L₂ P₁ P₂ : ℝ) : ℝ := (L₁ - L₂ - P₁ + P₂) / 4
/-- The part odd in both signs (it depends on the signs through their product). -/
noncomputable def Ooo (L₁ L₂ P₁ P₂ : ℝ) : ℝ := (L₁ + L₂ - P₁ - P₂) / 4

/-- **RA-1 (i).** Every function of the two signs is the sum of its four parity parts. -/
theorem parity_decomposition (L₁ L₂ P₁ P₂ : ℝ) :
    L₁ = Oee L₁ L₂ P₁ P₂ + Ooe L₁ L₂ P₁ P₂ + Oeo L₁ L₂ P₁ P₂ + Ooo L₁ L₂ P₁ P₂ ∧
    L₂ = Oee L₁ L₂ P₁ P₂ - Ooe L₁ L₂ P₁ P₂ - Oeo L₁ L₂ P₁ P₂ + Ooo L₁ L₂ P₁ P₂ ∧
    P₁ = Oee L₁ L₂ P₁ P₂ + Ooe L₁ L₂ P₁ P₂ - Oeo L₁ L₂ P₁ P₂ - Ooo L₁ L₂ P₁ P₂ ∧
    P₂ = Oee L₁ L₂ P₁ P₂ - Ooe L₁ L₂ P₁ P₂ + Oeo L₁ L₂ P₁ P₂ - Ooo L₁ L₂ P₁ P₂ := by
  unfold Oee Ooe Oeo Ooo
  refine ⟨?_, ?_, ?_, ?_⟩ <;> ring

/-- **RA-1 (ii).** E-4 (i), with n toward the source (like pairs apart: L < 0; opposite pairs
together: P > 0), holds exactly when minus the part odd in both signs exceeds each of the four
combinations of the other three parts. -/
theorem e4i_iff_parity (L₁ L₂ P₁ P₂ : ℝ) :
    (L₁ < 0 ∧ L₂ < 0 ∧ 0 < P₁ ∧ 0 < P₂) ↔
      (Oee L₁ L₂ P₁ P₂ + Ooe L₁ L₂ P₁ P₂ + Oeo L₁ L₂ P₁ P₂ < -Ooo L₁ L₂ P₁ P₂ ∧
       Oee L₁ L₂ P₁ P₂ - Ooe L₁ L₂ P₁ P₂ - Oeo L₁ L₂ P₁ P₂ < -Ooo L₁ L₂ P₁ P₂ ∧
       -Oee L₁ L₂ P₁ P₂ - Ooe L₁ L₂ P₁ P₂ + Oeo L₁ L₂ P₁ P₂ < -Ooo L₁ L₂ P₁ P₂ ∧
       -Oee L₁ L₂ P₁ P₂ + Ooe L₁ L₂ P₁ P₂ - Oeo L₁ L₂ P₁ P₂ < -Ooo L₁ L₂ P₁ P₂) := by
  unfold Oee Ooe Oeo Ooo
  constructor
  · rintro ⟨h1, h2, h3, h4⟩
    refine ⟨?_, ?_, ?_, ?_⟩ <;> linarith
  · rintro ⟨h1, h2, h3, h4⟩
    refine ⟨?_, ?_, ?_, ?_⟩ <;> linarith

/-- **RA-1 (iii), necessary.** Under E-4 (i), minus the part odd in both signs exceeds the size of
each other part. -/
theorem e4i_parity_necessary (L₁ L₂ P₁ P₂ : ℝ) (h : L₁ < 0 ∧ L₂ < 0 ∧ 0 < P₁ ∧ 0 < P₂) :
    |Oee L₁ L₂ P₁ P₂| < -Ooo L₁ L₂ P₁ P₂ ∧ |Ooe L₁ L₂ P₁ P₂| < -Ooo L₁ L₂ P₁ P₂ ∧
      |Oeo L₁ L₂ P₁ P₂| < -Ooo L₁ L₂ P₁ P₂ := by
  obtain ⟨h1, h2, h3, h4⟩ := h
  unfold Oee Ooe Oeo Ooo
  refine ⟨abs_lt.mpr ⟨?_, ?_⟩, abs_lt.mpr ⟨?_, ?_⟩, abs_lt.mpr ⟨?_, ?_⟩⟩ <;> linarith

/-- **RA-1 (iii), sufficient.** If minus the part odd in both signs exceeds the sum of the sizes of
the other three parts, E-4 (i) holds. -/
theorem e4i_parity_sufficient (L₁ L₂ P₁ P₂ : ℝ)
    (h : |Oee L₁ L₂ P₁ P₂| + |Ooe L₁ L₂ P₁ P₂| + |Oeo L₁ L₂ P₁ P₂| < -Ooo L₁ L₂ P₁ P₂) :
    L₁ < 0 ∧ L₂ < 0 ∧ 0 < P₁ ∧ 0 < P₂ := by
  have a1 := le_abs_self (Oee L₁ L₂ P₁ P₂)
  have a2 := neg_abs_le (Oee L₁ L₂ P₁ P₂)
  have b1 := le_abs_self (Ooe L₁ L₂ P₁ P₂)
  have b2 := neg_abs_le (Ooe L₁ L₂ P₁ P₂)
  have c1 := le_abs_self (Oeo L₁ L₂ P₁ P₂)
  have c2 := neg_abs_le (Oeo L₁ L₂ P₁ P₂)
  obtain ⟨d1, d2, d3, d4⟩ := parity_decomposition L₁ L₂ P₁ P₂
  refine ⟨?_, ?_, ?_, ?_⟩ <;> linarith

/-- **RA-1 (iv).** The four values have one size in the pattern L₁ = L₂ = −P₁ = −P₂ exactly when
the parts even in both, odd in the receiver's alone and odd in the source's alone are all zero. They
have, besides, the observed signs exactly when also the part odd in both is negative (CHECK-DERIVE-
ROUTE-A, correction C1 and X1h; this statement carries the one size only). -/
theorem equal_sizes_iff_parity (L₁ L₂ P₁ P₂ : ℝ) :
    (L₁ = L₂ ∧ L₂ = -P₁ ∧ P₁ = P₂) ↔
      (Oee L₁ L₂ P₁ P₂ = 0 ∧ Ooe L₁ L₂ P₁ P₂ = 0 ∧ Oeo L₁ L₂ P₁ P₂ = 0) := by
  unfold Oee Ooe Oeo
  constructor
  · rintro ⟨h1, h2, h3⟩
    refine ⟨?_, ?_, ?_⟩ <;> linarith
  · rintro ⟨h1, h2, h3⟩
    refine ⟨?_, ?_, ?_⟩ <;> linarith

/-- The class of RA-1 (ii) is not empty, and neither is its complement (members). -/
example : (-1 : ℝ) < 0 ∧ (-1 : ℝ) < 0 ∧ (0 : ℝ) < 1 ∧ (0 : ℝ) < 1 := by norm_num
example : ¬ ((1 : ℝ) < 0 ∧ (-1 : ℝ) < 0 ∧ (0 : ℝ) < 1 ∧ (0 : ℝ) < 1) := by norm_num

end Parity

/-! ## RA-2: route (a), the receiver's reversal f = g + e ↦ g − e -/

section RouteA

variable {ι : Type*} [Fintype ι]

/-- The share's covariance sum of the place along n (`u`) with a quantity `v`:
S = Σ p (u − ū) v, ū the share's own centre along n. -/
noncomputable def S (p u v : ι → ℝ) : ℝ :=
  ∑ i, p i * (u i - (∑ j, p j * u j) / (∑ j, p j)) * v i

/-- The offset along n of the centre of the odds under the factor `w`, from the share's own centre. -/
noncomputable def offsetAlong (p w u : ι → ℝ) : ℝ :=
  (∑ i, p i * w i * u i) / (∑ i, p i * w i) - (∑ i, p i * u i) / (∑ i, p i)

/-- F-2 (i) along n: the offset is S(w) over Σ p w. -/
theorem offsetAlong_eq (p w u : ι → ℝ) (hZ : 0 < ∑ i, p i * w i) (hP : 0 < ∑ i, p i) :
    offsetAlong p w u = S p u w / (∑ i, p i * w i) := by
  unfold offsetAlong S
  have hZ' : (∑ i, p i * w i) ≠ 0 := ne_of_gt hZ
  have hP' : (∑ i, p i) ≠ 0 := ne_of_gt hP
  rw [eq_div_iff hZ', sub_mul, div_mul_cancel₀ _ hZ']
  have : (∑ i, p i * (u i - (∑ j, p j * u j) / (∑ j, p j)) * w i)
      = (∑ i, p i * w i * u i) - (∑ j, p j * u j) / (∑ j, p j) * (∑ i, p i * w i) := by
    rw [Finset.mul_sum, ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl (fun i _ => ?_)
    ring
  rw [this]

/-- S is linear in its last argument. -/
theorem S_sub (p u v₁ v₂ : ι → ℝ) : S p u (fun i => v₁ i - v₂ i) = S p u v₁ - S p u v₂ := by
  unfold S
  rw [← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl (fun i _ => ?_)
  ring

theorem S_add (p u v₁ v₂ : ι → ℝ) : S p u (fun i => v₁ i + v₂ i) = S p u v₁ + S p u v₂ := by
  unfold S
  rw [← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl (fun i _ => ?_)
  ring

/-- Shares ≥ 0 with a positive total, and a positive factor, give a positive total of share times
factor. -/
theorem sum_pos_of (p w : ι → ℝ) (hp : ∀ i, 0 ≤ p i) (hP : 0 < ∑ i, p i) (hw : ∀ i, 0 < w i) :
    0 < ∑ i, p i * w i := by
  apply Finset.sum_pos' (fun i _ => mul_nonneg (hp i) (le_of_lt (hw i)))
  by_contra h
  simp only [not_exists, not_and, not_lt] at h
  have hz : ∀ i ∈ (Finset.univ : Finset ι), p i = 0 := by
    intro i hi
    have h1 := h i hi
    have h2 : p i ≤ 0 := by
      by_contra hc
      have := mul_pos (not_le.mp hc) (hw i)
      linarith
    exact le_antisymm h2 (hp i)
  have : (∑ i, p i) = 0 := Finset.sum_eq_zero hz
  linarith

/-- **RA-2.** Route (a) (w = 1/f, card C2), the receiver's reversal turning f = g + e into g − e at
every option (g the part of f even in the receiver's charge, e the part odd in it; both values of f
positive). For every finite set of options, every share ≥ 0 with a positive total and every place
along n: the offsets along n of the centre of the odds for the two signs have opposite signs exactly
when |S(e/(g² − e²))| > |S(g/(g² − e²))|. -/
theorem route_a_reversal_iff (p u g e : ι → ℝ) (hp : ∀ i, 0 ≤ p i) (hP : 0 < ∑ i, p i)
    (hplus : ∀ i, 0 < g i + e i) (hminus : ∀ i, 0 < g i - e i) :
    offsetAlong p (fun i => 1 / (g i + e i)) u * offsetAlong p (fun i => 1 / (g i - e i)) u < 0 ↔
      |S p u (fun i => g i / (g i ^ 2 - e i ^ 2))| <
        |S p u (fun i => e i / (g i ^ 2 - e i ^ 2))| := by
  have hZ1 := sum_pos_of p (fun i => 1 / (g i + e i)) hp hP (fun i => one_div_pos.mpr (hplus i))
  have hZ2 := sum_pos_of p (fun i => 1 / (g i - e i)) hp hP (fun i => one_div_pos.mpr (hminus i))
  rw [offsetAlong_eq p _ u hZ1 hP, offsetAlong_eq p _ u hZ2 hP]
  have hS1 : S p u (fun i => 1 / (g i + e i)) =
      S p u (fun i => g i / (g i ^ 2 - e i ^ 2)) - S p u (fun i => e i / (g i ^ 2 - e i ^ 2)) := by
    unfold S
    rw [← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl (fun i _ => ?_)
    have h1 := hplus i
    have h2 := hminus i
    have hD : g i ^ 2 - e i ^ 2 ≠ 0 := ne_of_gt (by nlinarith [mul_pos h1 h2])
    have h1' : g i + e i ≠ 0 := ne_of_gt h1
    field_simp
    ring
  have hS2 : S p u (fun i => 1 / (g i - e i)) =
      S p u (fun i => g i / (g i ^ 2 - e i ^ 2)) + S p u (fun i => e i / (g i ^ 2 - e i ^ 2)) := by
    unfold S
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl (fun i _ => ?_)
    have h1 := hplus i
    have h2 := hminus i
    have hD : g i ^ 2 - e i ^ 2 ≠ 0 := ne_of_gt (by nlinarith [mul_pos h1 h2])
    have h2' : g i - e i ≠ 0 := ne_of_gt h2
    field_simp
    ring
  rw [hS1, hS2]
  set A := S p u (fun i => g i / (g i ^ 2 - e i ^ 2))
  set B := S p u (fun i => e i / (g i ^ 2 - e i ^ 2))
  set Z1 := ∑ i, p i * (1 / (g i + e i))
  set Z2 := ∑ i, p i * (1 / (g i - e i))
  have hZ : 0 < Z1 * Z2 := mul_pos hZ1 hZ2
  rw [div_mul_div_comm, div_neg_iff]
  constructor
  · rintro (⟨-, h⟩ | ⟨h1, -⟩)
    · exact absurd h (not_lt.mpr (le_of_lt hZ))
    · have : A ^ 2 < B ^ 2 := by nlinarith
      exact sq_lt_sq.mp this
  · intro h
    right
    refine ⟨?_, hZ⟩
    have := sq_lt_sq.mpr h
    nlinarith

/-- The class of RA-2 holds members on both sides: g one value and e increasing along n reverses;
a larger even part does not (the script's members P2c, P2d, two places of a three-place share). -/
example : offsetAlong (fun i : Fin 3 => ![1, 2, 1] i) (fun i => 1 / (![5, 5, 5] i + ![-1, 0, 1] i))
    (fun i => ![0, 1, 2] i) < 0 := by
  unfold offsetAlong
  simp [Fin.sum_univ_three]
  norm_num

end RouteA

/-! ## RA-3: the charge-coupling interaction at its stationary point -/

section Stationary

/-- **RA-3 (i).** For every member Ω of the family with derivative dΩ and Ω(−z) = 2Ω(0) − Ω(z), every
k, every set I closed under z ↦ −z in which, for every J, the stationary point of k z²/2 + J Ω(z)
(k z + J dΩ(z) = 0) is unique and is zs J: the stationary point is odd in J. -/
theorem stationary_odd (k : ℝ) (Ω dΩ : ℝ → ℝ) (hder : ∀ z, HasDerivAt Ω (dΩ z) z)
    (hodd : ∀ z, Ω (-z) = 2 * Ω 0 - Ω z) (I : Set ℝ) (hI : ∀ z ∈ I, -z ∈ I) (zs : ℝ → ℝ)
    (hzs : ∀ J, zs J ∈ I ∧ k * zs J + J * dΩ (zs J) = 0)
    (huniq : ∀ J z, z ∈ I → k * z + J * dΩ z = 0 → z = zs J) (J : ℝ) :
    zs (-J) = -zs J := by
  have hdeven : ∀ z, dΩ (-z) = dΩ z := by
    intro z
    have h1 : HasDerivAt (fun y => Ω (-y)) (dΩ (-z) * (-1)) z :=
      (hder (-z)).comp z (hasDerivAt_neg' z)
    have h2 : HasDerivAt (fun y => 2 * Ω 0 - Ω y) (-(dΩ z)) z := (hder z).const_sub (2 * Ω 0)
    have hfun : (fun y => Ω (-y)) = (fun y => 2 * Ω 0 - Ω y) := funext hodd
    rw [hfun] at h1
    have := h1.unique h2
    linarith
  obtain ⟨hmem, hst⟩ := hzs J
  have hst' : k * -zs J + -J * dΩ (-zs J) = 0 := by
    rw [hdeven]
    have : k * -zs J + -J * dΩ (zs J) = -(k * zs J + J * dΩ (zs J)) := by ring
    rw [this, hst, neg_zero]
  exact (huniq (-J) (-zs J) (hI _ hmem) hst').symm

/-- **RA-3 (ii).** On the same class, the interaction at the stationary point, U*(J) = J Ω(zs J),
changes by −2 J Ω(0) when J reverses; it is even in J exactly when J Ω(0) = 0 (EQP4: Ω(0) = 0). -/
theorem stationary_interaction_even (k : ℝ) (Ω dΩ : ℝ → ℝ) (hder : ∀ z, HasDerivAt Ω (dΩ z) z)
    (hodd : ∀ z, Ω (-z) = 2 * Ω 0 - Ω z) (I : Set ℝ) (hI : ∀ z ∈ I, -z ∈ I) (zs : ℝ → ℝ)
    (hzs : ∀ J, zs J ∈ I ∧ k * zs J + J * dΩ (zs J) = 0)
    (huniq : ∀ J z, z ∈ I → k * z + J * dΩ z = 0 → z = zs J) (J : ℝ) :
    (-J) * Ω (zs (-J)) = J * Ω (zs J) - 2 * J * Ω 0 := by
  rw [stationary_odd k Ω dΩ hder hodd I hI zs hzs huniq J, hodd]
  ring

/-- **RA-3 (iii).** The source's reversal Ω ↦ −Ω gives the stationary equation of the receiver's
reversal J ↦ −J: k z + J (−dΩ z) = k z + (−J) dΩ z, so at the stationary point it changes U* as
RA-3 (ii) says. -/
theorem source_reversal_same_equation (k J z d : ℝ) : k * z + J * (-d) = k * z + (-J) * d := by ring

/-- The class of RA-3 is not empty: Ω(z) = z, k = 1, I every real number, zs J = −J. -/
example (J : ℝ) : (-J) * (fun z : ℝ => z) ((fun J : ℝ => -J) (-J)) =
    J * (fun z : ℝ => z) ((fun J : ℝ => -J) J) - 2 * J * (fun z : ℝ => z) 0 :=
  stationary_interaction_even 1 (fun z => z) (fun _ => 1) (fun z => hasDerivAt_id z)
    (fun z => by ring) Set.univ (fun _ _ => Set.mem_univ _) (fun J => -J)
    (fun J => ⟨Set.mem_univ _, by ring⟩)
    (fun J z _ h => by linarith) J

end Stationary

/-! ## RA-4: the tilted mean -/

section Tilt

variable {ι : Type*} [Fintype ι]

/-- The mean of u under the share p tilted by e^{t u}. -/
noncomputable def tiltedMean (p u : ι → ℝ) (t : ℝ) : ℝ :=
  (∑ i, p i * u i * exp (t * u i)) / (∑ i, p i * exp (t * u i))

/-- **RA-4.** For every finite set of options, every share ≥ 0 with a positive total and every
function u of the options, the tilted mean of u does not decrease as the tilt grows. -/
theorem tilted_mean_mono (p u : ι → ℝ) (hp : ∀ i, 0 ≤ p i) (hP : 0 < ∑ i, p i) {a b : ℝ}
    (hab : a ≤ b) : tiltedMean p u a ≤ tiltedMean p u b := by
  unfold tiltedMean
  have hZa := sum_pos_of p (fun i => exp (a * u i)) hp hP (fun i => exp_pos _)
  have hZb := sum_pos_of p (fun i => exp (b * u i)) hp hP (fun i => exp_pos _)
  rw [div_le_div_iff₀ hZa hZb]
  set F : ι → ι → ℝ := fun i j =>
    p i * p j * u i * (exp (b * u i) * exp (a * u j) - exp (a * u i) * exp (b * u j)) with hF
  have key : (∑ i, p i * u i * exp (b * u i)) * (∑ j, p j * exp (a * u j)) -
      (∑ i, p i * u i * exp (a * u i)) * (∑ j, p j * exp (b * u j)) = ∑ i, ∑ j, F i j := by
    rw [Finset.sum_mul_sum, Finset.sum_mul_sum, ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl (fun i _ => ?_)
    rw [← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl (fun j _ => ?_)
    simp only [hF]
    ring
  have hpair : ∀ i j, 0 ≤ F i j + F j i := by
    intro i j
    have hpp : 0 ≤ p i * p j := mul_nonneg (hp i) (hp j)
    have e : F i j + F j i = p i * p j * ((u i - u j) *
        (exp (b * u i + a * u j) - exp (a * u i + b * u j))) := by
      simp only [hF, exp_add]
      ring
    rw [e]
    apply mul_nonneg hpp
    rcases le_total (u j) (u i) with h | h
    · have h1 : a * u i + b * u j ≤ b * u i + a * u j := by nlinarith
      have := exp_le_exp.mpr h1
      exact mul_nonneg (by linarith) (by linarith)
    · have h1 : b * u i + a * u j ≤ a * u i + b * u j := by nlinarith
      have := exp_le_exp.mpr h1
      exact mul_nonneg_of_nonpos_of_nonpos (by linarith) (by linarith)
  have h2 : 2 * (∑ i, ∑ j, F i j) = ∑ i, ∑ j, (F i j + F j i) := by
    rw [two_mul]
    conv_lhs => rhs; rw [Finset.sum_comm]
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl (fun i _ => ?_)
    rw [← Finset.sum_add_distrib]
  have hnn : 0 ≤ ∑ i, ∑ j, F i j := by
    have : 0 ≤ ∑ i, ∑ j, (F i j + F j i) :=
      Finset.sum_nonneg (fun i _ => Finset.sum_nonneg (fun j _ => hpair i j))
    linarith
  have hk := key
  nlinarith [hk, hnn]

/-- The class of RA-4 is not empty: two options with shares one and one, u = 0 and u = 1. -/
example : tiltedMean (fun _ : Fin 2 => (1 : ℝ)) (fun i => (i : ℝ)) 0 ≤
    tiltedMean (fun _ : Fin 2 => (1 : ℝ)) (fun i => (i : ℝ)) 1 :=
  tilted_mean_mono _ _ (fun _ => zero_le_one) (by simp) zero_le_one

end Tilt

end DeriveRouteA

#print axioms DeriveRouteA.parity_decomposition
#print axioms DeriveRouteA.e4i_iff_parity
#print axioms DeriveRouteA.e4i_parity_necessary
#print axioms DeriveRouteA.e4i_parity_sufficient
#print axioms DeriveRouteA.equal_sizes_iff_parity
#print axioms DeriveRouteA.offsetAlong_eq
#print axioms DeriveRouteA.S_sub
#print axioms DeriveRouteA.S_add
#print axioms DeriveRouteA.sum_pos_of
#print axioms DeriveRouteA.route_a_reversal_iff
#print axioms DeriveRouteA.stationary_odd
#print axioms DeriveRouteA.stationary_interaction_even
#print axioms DeriveRouteA.source_reversal_same_equation
#print axioms DeriveRouteA.tilted_mean_mono


/-! # CHECK-DERIVE-ROUTE-A additions (the checker's; appended to an unchanged copy of the scratch)

Each `example` applies a statement of the scratch to a member of its class, so that no hypothesis
set is empty; the two theorems are the checker's own, each general in its class.
Carried by FIX-DERIVE-ROUTE-A unchanged, from `reviews\CHECK-DERIVE-ROUTE-A_work\CheckRouteA.lean`. -/

namespace CheckRouteA
open DeriveRouteA

/-- RA-2's hypothesis set is not empty: the theorem applied to the deriver's member (three options,
shares 1, 2, 1, places 0, 1, 2 along n, g = 5, e = −1, 0, 1). -/
example :
    offsetAlong (fun i : Fin 3 => ![1, 2, 1] i) (fun i => 1 / (![5, 5, 5] i + ![-1, 0, 1] i))
        (fun i => ![0, 1, 2] i) *
      offsetAlong (fun i : Fin 3 => ![1, 2, 1] i) (fun i => 1 / (![5, 5, 5] i - ![-1, 0, 1] i))
        (fun i => ![0, 1, 2] i) < 0 ↔
    |S (fun i : Fin 3 => ![1, 2, 1] i) (fun i => ![0, 1, 2] i)
        (fun i => ![5, 5, 5] i / (![5, 5, 5] i ^ 2 - ![-1, 0, 1] i ^ 2))| <
      |S (fun i : Fin 3 => ![1, 2, 1] i) (fun i => ![0, 1, 2] i)
        (fun i => ![-1, 0, 1] i / (![5, 5, 5] i ^ 2 - ![-1, 0, 1] i ^ 2))| :=
  route_a_reversal_iff _ _ _ _
    (fun i => by fin_cases i <;> norm_num)
    (by simp [Fin.sum_univ_three]; norm_num)
    (fun i => by fin_cases i <;> norm_num)
    (fun i => by fin_cases i <;> norm_num)

/-- RA-1 (iii)'s necessary condition is not sufficient (correction to R1 "larger than every other
part"): at O = (7/10, −9/10, 9/10, 9/10) each of |Oee|, |Ooe|, |Oeo| is below −Ooo = 1/2, and
E-4 (i) fails (O(+,+) > 0). A member of the complement, not a result. -/
example :
    |Oee (7/10) (-9/10) (9/10) (9/10)| < -Ooo (7/10) (-9/10) (9/10) (9/10) ∧
    |Ooe (7/10) (-9/10) (9/10) (9/10)| < -Ooo (7/10) (-9/10) (9/10) (9/10) ∧
    |Oeo (7/10) (-9/10) (9/10) (9/10)| < -Ooo (7/10) (-9/10) (9/10) (9/10) ∧
    ¬ ((7/10 : ℝ) < 0 ∧ (-9/10 : ℝ) < 0 ∧ (0 : ℝ) < 9/10 ∧ (0 : ℝ) < 9/10) := by
  unfold Oee Ooe Oeo Ooo
  refine ⟨?_, ?_, ?_, ?_⟩
  · rw [abs_lt]; constructor <;> norm_num
  · rw [abs_lt]; constructor <;> norm_num
  · rw [abs_lt]; constructor <;> norm_num
  · norm_num

/-- The checker's statement (RA-2 (ii), the source's reversal; GENERAL for every four reals). With
f = G + s_a X_a + s_b X_b + s_a s_b Y, the source's reversal gives f the values of the receiver's
reversal at every setting (f(s_a, −s_b) = f(−s_a, s_b) at (+,+) and at (+,−)) exactly when
X_a = 0 and X_b = 0: f depends on the two signs only through their product. -/
theorem source_as_receiver_iff (G Xa Xb Y : ℝ) :
    ((G + Xa - Xb - Y = G - Xa + Xb - Y) ∧ (G + Xa + Xb + Y = G - Xa - Xb + Y)) ↔
      (Xa = 0 ∧ Xb = 0) := by
  constructor
  · rintro ⟨h1, h2⟩
    constructor <;> linarith
  · rintro ⟨h1, h2⟩
    constructor <;> linarith

/-- Its hypothesis set and its complement are not empty (members). -/
example : ((1 : ℝ) + 0 - 0 - 1 = 1 - 0 + 0 - 1) ∧ ((1 : ℝ) + 0 + 0 + 1 = 1 - 0 - 0 + 1) :=
  (source_as_receiver_iff 1 0 0 1).mpr ⟨rfl, rfl⟩
example : ¬ ((1 : ℝ) + 1 - 0 - 0 = 1 - 1 + 0 - 0) := by norm_num

/-- The checker's statement (LF-C1 widened; GENERAL for every three reals). With the like pair's
total −R + Φ_L and the opposite pair's Φ_O along n: E-4 (i)'s signs with one size hold exactly
when 0 < Φ_O, Φ_L < R and Φ_L + Φ_O = R. Members with R held and Φ_O growing exist (the script's
X8d), so at fixed R the growth of the size can come through Φ_L and Φ_O. -/
theorem lfc1_signs_one_size_iff (R PhL PhO : ℝ) :
    ((-R + PhL < 0 ∧ 0 < PhO) ∧ -(-R + PhL) = PhO) ↔ (0 < PhO ∧ PhL < R ∧ PhL + PhO = R) := by
  constructor
  · rintro ⟨⟨h1, h2⟩, h3⟩
    exact ⟨h2, by linarith, by linarith⟩
  · rintro ⟨h1, h2, h3⟩
    exact ⟨⟨by linarith, h1⟩, by linarith⟩

example : ((-1 + (3/4 : ℝ) < 0 ∧ (0 : ℝ) < 1/4) ∧ -(-1 + (3/4 : ℝ)) = 1/4) :=
  (lfc1_signs_one_size_iff 1 (3/4) (1/4)).mpr ⟨by norm_num, by norm_num, by norm_num⟩

end CheckRouteA

#print axioms CheckRouteA.source_as_receiver_iff
#print axioms CheckRouteA.lfc1_signs_one_size_iff
