import Mathlib
import Patterns.Spaces.Charge

/-!
# DERIVE-B12 (scratch): the Forms of the Geometry

Scratch file of `docs\object-geometry\derive\DERIVE-B12-FORMS.md` (theory repository). Compiled with
`lake env lean` from `LEAN\patterns`; never `lake build`. Nothing here is placed in a
root. Each statement is general (any set of spaces, any values, any spectrum, any constants); the
one instance (`rest_shift_meets_targets_Q`) calls the general `formTargets_of_spectrum` on file.

Labels (rule 7): every statement below is mathematics. Its physical reading, and the premises of
that reading, are in the derivation file, section by section.
-/

set_option linter.unusedVariables false

namespace DeriveB12

open scoped BigOperators

/-! ## E1. A trip's multiplier on one store: the zero wave passes at every multiplier -/

/-- **`returns_iff`** (E1). One trip multiplies a store's wave `ψ` by `z`. The wave comes back to
itself (`z • ψ = ψ`) exactly when the store is empty or the multiplier is one. So the in-step test of
the standing-wave axiom puts no condition on an empty store, whatever the multiplier. -/
theorem returns_iff {V : Type*} [AddCommGroup V] [Module ℂ V] [NoZeroSMulDivisors ℂ V]
    (z : ℂ) (ψ : V) : z • ψ = ψ ↔ (ψ = 0 ∨ z = 1) := by
  constructor
  · intro h
    have h0 : (z - 1) • ψ = 0 := by rw [sub_smul, one_smul, h, sub_self]
    rcases smul_eq_zero.mp h0 with h1 | h1
    · right; exact sub_eq_zero.mp h1
    · left; exact h1
  · rintro (rfl | rfl) <;> simp

/-- **`mean_of_trips_zero`** (E1). The sum of any number of trips of the zero wave is the zero wave,
at every multiplier: the empty store neither builds up nor cancels. -/
theorem mean_of_trips_zero {V : Type*} [AddCommGroup V] [Module ℂ V] (z : ℂ) (N : ℕ) :
    (∑ k ∈ Finset.range N, z ^ k • (0 : V)) = 0 := by
  simp

/-- **`tuple_returns_iff`** (E2). A whole's state is a tuple of stores, one per space (the "+" of
the approved line: no product). A trip multiplies each store by its own multiplier. The whole comes
back to itself exactly when every OCCUPIED store's multiplier is one. -/
theorem tuple_returns_iff {A : Type*} {V : A → Type*} [∀ a, AddCommGroup (V a)]
    [∀ a, Module ℂ (V a)] [∀ a, NoZeroSMulDivisors ℂ (V a)] (z : A → ℂ) (ψ : (a : A) → V a) :
    (∀ a, z a • ψ a = ψ a) ↔ ∀ a, ψ a ≠ 0 → z a = 1 := by
  constructor
  · intro h a hψ
    rcases (returns_iff (z a) (ψ a)).mp (h a) with h0 | h1
    · exact absurd h0 hψ
    · exact h1
  · intro h a
    by_cases hψ : ψ a = 0
    · exact (returns_iff (z a) (ψ a)).mpr (Or.inl hψ)
    · exact (returns_iff (z a) (ψ a)).mpr (Or.inr (h a hψ))

/-! ## E3. Any occupied set: what each domain asks; a wave on a single space as the instance -/

/-- **`occupied_domain`** (E3, general). Let every store outside the occupied set `O` give the
return one. Then D-SPACE asks that every occupied store return one, and D-JOINT with the product of
the returns asks that the product over the occupied stores be one. -/
theorem occupied_domain {A : Type*} [Fintype A] [DecidableEq A] (u : A → ℂ) (O : Finset A)
    (hempty : ∀ b, b ∉ O → u b = 1) :
    ((∀ b, u b = 1) ↔ ∀ b ∈ O, u b = 1) ∧ ((∏ b, u b) = ∏ b ∈ O, u b) := by
  refine ⟨⟨fun h b _ => h b, fun h b => ?_⟩, ?_⟩
  · by_cases hb : b ∈ O
    · exact h b hb
    · exact hempty b hb
  · symm
    exact Finset.prod_subset (Finset.subset_univ O) (fun b _ hb => hempty b hb)

/-- **`alone_domain_free`** (E3). Let `u b` be the return of space `b`'s store, and let every
store but `a`'s give the return one (an empty store, by E1 and EMPTY-ONE). Then D-SPACE (every
return one), D-JOINT with the product of the returns (PRODUCT-RETURN), and space `a`'s own test
are one and the same condition. -/
theorem alone_domain_free {A : Type*} [Fintype A] [DecidableEq A] (u : A → ℂ) (a : A)
    (hempty : ∀ b, b ≠ a → u b = 1) :
    ((∀ b, u b = 1) ↔ u a = 1) ∧ ((∏ b, u b) = 1 ↔ u a = 1) := by
  have hprod : (∏ b, u b) = u a :=
    Finset.prod_eq_single a (fun b _ hb => hempty b hb) (fun h => absurd (Finset.mem_univ a) h)
  refine ⟨⟨fun h => h a, fun h b => ?_⟩, by rw [hprod]⟩
  by_cases hb : b = a
  · subst hb; exact h
  · exact hempty b hb

/-! ## E4. Reading P of inertia: a whole whose inertia store is empty has every store empty -/

/-- **`inertia_store_needed`** (E4). Hypotheses: every store's energy `E a` is never negative and
is zero only on the empty store (definiteness on the Forms on file); the inertia reading `RI` is a
function of the inertia store alone (A2's math, reading P) and is zero on the empty store (HOM);
the rest energy of a whole of one part is the sum of its stores' energies (A3.1 with no term
between parts); IN1: the inertia reading is that rest energy over `C²`. Then a whole whose inertia
store is empty has every store empty. -/
theorem inertia_store_needed {A : Type*} [Fintype A] {S : A → Type*} [∀ a, Zero (S a)]
    (I : A) (E : (a : A) → S a → ℝ) (hE0 : ∀ a x, 0 ≤ E a x)
    (hEdef : ∀ a x, E a x = 0 → x = 0) (RI : S I → ℝ) (hRI0 : RI 0 = 0) (C : ℝ) (hC : C ≠ 0)
    (z : (a : A) → S a) (hIN1 : RI (z I) = (∑ b, E b (z b)) / C ^ 2) (hzI : z I = 0) :
    ∀ a, z a = 0 := by
  have hc2 : C ^ 2 ≠ 0 := pow_ne_zero 2 hC
  have hsum : (∑ b, E b (z b)) = 0 := by
    rw [hzI, hRI0] at hIN1
    have := hIN1.symm
    rwa [div_eq_zero_iff, or_iff_left hc2] at this
  intro a
  apply hEdef
  exact (Finset.sum_eq_zero_iff_of_nonneg (fun b _ => hE0 b (z b))).mp hsum a (Finset.mem_univ a)

/-- **`no_whole_alone_but_inertia`** (E4, corollary). On the same hypotheses, for every space
`a` other than the inertia space, no state that is nonzero on `a` and empty on every other space
meets IN1. -/
theorem no_whole_alone_but_inertia {A : Type*} [Fintype A] {S : A → Type*} [∀ a, Zero (S a)]
    (I : A) (E : (a : A) → S a → ℝ) (hE0 : ∀ a x, 0 ≤ E a x)
    (hEdef : ∀ a x, E a x = 0 → x = 0) (RI : S I → ℝ) (hRI0 : RI 0 = 0) (C : ℝ) (hC : C ≠ 0)
    (a : A) (ha : a ≠ I) (z : (b : A) → S b) (hz : ∀ b, b ≠ a → z b = 0) (hza : z a ≠ 0) :
    RI (z I) ≠ (∑ b, E b (z b)) / C ^ 2 := by
  intro hIN1
  exact hza (inertia_store_needed I E hE0 hEdef RI hRI0 C hC z hIN1 (hz I (Ne.symm ha)) a)

/-- **`inertia_energy_needed`** (E4, the form with no definiteness). Hypotheses: every store's
energy is never negative; the inertia reading is zero on every inertia state of zero energy (HOM′);
the rest energy of a whole of one part is the sum of its stores' energies; IN1. Then a whole whose
inertia store has zero energy has zero energy in every store. -/
theorem inertia_energy_needed {A : Type*} [Fintype A] {S : A → Type*}
    (I : A) (E : (a : A) → S a → ℝ) (hE0 : ∀ a x, 0 ≤ E a x) (RI : S I → ℝ)
    (hRI : ∀ x, E I x = 0 → RI x = 0) (C : ℝ) (hC : C ≠ 0)
    (z : (a : A) → S a) (hIN1 : RI (z I) = (∑ b, E b (z b)) / C ^ 2) (hzI : E I (z I) = 0) :
    ∀ a, E a (z a) = 0 := by
  have hc2 : C ^ 2 ≠ 0 := pow_ne_zero 2 hC
  have hsum : (∑ b, E b (z b)) = 0 := by
    rw [hRI (z I) hzI] at hIN1
    have := hIN1.symm
    rwa [div_eq_zero_iff, or_iff_left hc2] at this
  intro a
  exact (Finset.sum_eq_zero_iff_of_nonneg (fun b _ => hE0 b (z b))).mp hsum a (Finset.mem_univ a)

/-- **`no_energy_alone_but_inertia`** (E4, corollary, no definiteness). For every space `a` other
than the inertia space, no state whose energy is positive on `a` and zero on every other space
meets IN1. -/
theorem no_energy_alone_but_inertia {A : Type*} [Fintype A] {S : A → Type*}
    (I : A) (E : (a : A) → S a → ℝ) (hE0 : ∀ a x, 0 ≤ E a x) (RI : S I → ℝ)
    (hRI : ∀ x, E I x = 0 → RI x = 0) (C : ℝ) (hC : C ≠ 0)
    (a : A) (ha : a ≠ I) (z : (b : A) → S b) (hz : ∀ b, b ≠ a → E b (z b) = 0)
    (hza : 0 < E a (z a)) :
    RI (z I) ≠ (∑ b, E b (z b)) / C ^ 2 := by
  intro hIN1
  have := inertia_energy_needed I E hE0 RI hRI C hC z hIN1 (hz I (Ne.symm ha)) a
  linarith

/-! ## E5. REST-SHIFT: a common rest term keeps the class and changes every ratio -/

/-- **`rest_shift`** (E5, on the modes). Adding `c > 0` to every eigenvalue keeps every eigenvalue
not negative (C-NN) and changes the ratio of two eigenvalues exactly when they differ. -/
theorem rest_shift {J : Type*} (lam : J → ℝ) (hlam : ∀ j, 0 ≤ lam j) (c : ℝ) (hc : 0 < c) :
    (∀ j, 0 ≤ lam j + c) ∧
    (∀ j k, 0 < lam j → ((lam k + c) / (lam j + c) = lam k / lam j ↔ lam k = lam j)) := by
  refine ⟨fun j => by linarith [hlam j], ?_⟩
  intro j k hj
  have hjc : 0 < lam j + c := by linarith
  rw [div_eq_div_iff hjc.ne' hj.ne']
  constructor
  · intro h
    have h2 : c * (lam j - lam k) = 0 := by linarith
    rcases mul_eq_zero.mp h2 with h3 | h3
    · exact absurd h3 hc.ne'
    · linarith
  · intro h; rw [h]; ring

/-- **`rest_shift_meets_targets_Q`** (E5, the instance on K_Q). Instance of
`Patterns.Spaces.Charge.formTargets_of_spectrum` (`Patterns/Spaces/Charge.lean`): every spectrum
with a positive least lowest frequency, shifted by any common rest term `c ≥ 0`, still meets every
construction target T1 to T9 of the electric Form's selector. -/
theorem rest_shift_meets_targets_Q {μ : ℝ} (hμ : 0 < μ) {ω : ℕ+ → ℝ} (h1 : 0 < ω 1)
    (hle : ∀ n, ω 1 ≤ ω n) (c : ℝ) (hc : 0 ≤ c) :
    Patterns.Spaces.Charge.FormTargets μ (fun n => Real.sqrt (ω n ^ 2 + c)) := by
  refine Patterns.Spaces.Charge.formTargets_of_spectrum hμ (Real.sqrt_pos.2 (by positivity)) ?_
  intro n
  apply Real.sqrt_le_sqrt
  nlinarith [hle n, h1]

/-! ## E6. FREE-PHASE-MAP on one mode -/

/-- **`mode_phase_map`** (E6). On a mode of frequency `ω ≠ 0`, the free solution with value `A` and
rate `B` at the start, `x = A cos ωτ + (B/ω) sin ωτ`, with rate `ẋ = −Aω sin ωτ + B cos ωτ`, has the
complex coefficient `x + i ẋ/ω` equal to its starting value turned by the phase `e^{−iωτ}`. -/
theorem mode_phase_map (ω A B τ : ℝ) (hω : ω ≠ 0) :
    ((A * Real.cos (ω * τ) + B / ω * Real.sin (ω * τ) : ℝ) : ℂ) +
        Complex.I * (((-(A * ω) * Real.sin (ω * τ) + B * Real.cos (ω * τ)) / ω : ℝ) : ℂ) =
      ((A : ℂ) + Complex.I * ((B / ω : ℝ) : ℂ)) *
        ((Real.cos (ω * τ) : ℂ) - Complex.I * (Real.sin (ω * τ) : ℂ)) := by
  have hω' : (ω : ℂ) ≠ 0 := by exact_mod_cast hω
  push_cast
  field_simp
  ring_nf
  rw [Complex.I_sq]
  ring

/-- **`phase_factor_eq_exp`** (E6). The factor of `mode_phase_map` is `e^{−iωτ}`, of modulus one. -/
theorem phase_factor_eq_exp (θ : ℝ) :
    ((Real.cos θ : ℂ) - Complex.I * (Real.sin θ : ℂ)) = Complex.exp (-(θ : ℂ) * Complex.I) ∧
    ‖Complex.exp (-(θ : ℂ) * Complex.I)‖ = 1 := by
  constructor
  · rw [Complex.exp_mul_I, Complex.cos_neg, Complex.sin_neg, ← Complex.ofReal_cos,
      ← Complex.ofReal_sin]
    ring
  · rw [show -(θ : ℂ) * Complex.I = ((-θ : ℝ) : ℂ) * Complex.I by push_cast; ring]
    exact Complex.norm_exp_ofReal_mul_I (-θ)

/-! ## E7. FORMS-CONVEX: the free waves of a linear motion are convex -/

/-- **`free_set_convex`** (E7). If the free waves of a space form a real linear subspace (LIN-EVOL),
they form a convex set. -/
theorem free_set_convex {X : Type*} [AddCommGroup X] [Module ℝ X] (F : Submodule ℝ X) :
    Convex ℝ (F : Set X) :=
  F.convex

/-! ## E8. The pairing's cross block under C-NN: every angle, no more -/

/-- **`cross_block_nonneg_iff`** (E8). With a positive diagonal entry `a`, the two-by-two block
`[[a, b], [b, d]]` gives a quadratic form that is never negative exactly when `b² ≤ a d`: a cross
block is any angle between the two spaces' parts (|cos| ≤ 1), and nothing larger. -/
theorem cross_block_nonneg_iff (a b d : ℝ) (ha : 0 < a) :
    (∀ x y : ℝ, 0 ≤ a * x ^ 2 + 2 * b * x * y + d * y ^ 2) ↔ b ^ 2 ≤ a * d := by
  constructor
  · intro h
    have := h (-b) a
    nlinarith [this]
  · intro h x y
    have key : a * (a * x ^ 2 + 2 * b * x * y + d * y ^ 2) =
        (a * x + b * y) ^ 2 + (a * d - b ^ 2) * y ^ 2 := by ring
    have hr : 0 ≤ (a * x + b * y) ^ 2 + (a * d - b ^ 2) * y ^ 2 := by
      have : 0 ≤ (a * d - b ^ 2) * y ^ 2 := mul_nonneg (by linarith) (sq_nonneg y)
      nlinarith [sq_nonneg (a * x + b * y)]
    by_contra hneg
    have hneg' := not_le.mp hneg
    have : a * (a * x ^ 2 + 2 * b * x * y + d * y ^ 2) < 0 := mul_neg_of_pos_of_neg ha hneg'
    linarith

end DeriveB12

#print axioms DeriveB12.returns_iff
#print axioms DeriveB12.mean_of_trips_zero
#print axioms DeriveB12.tuple_returns_iff
#print axioms DeriveB12.occupied_domain
#print axioms DeriveB12.alone_domain_free
#print axioms DeriveB12.inertia_store_needed
#print axioms DeriveB12.no_whole_alone_but_inertia
#print axioms DeriveB12.inertia_energy_needed
#print axioms DeriveB12.no_energy_alone_but_inertia
#print axioms DeriveB12.rest_shift
#print axioms DeriveB12.rest_shift_meets_targets_Q
#print axioms DeriveB12.mode_phase_map
#print axioms DeriveB12.phase_factor_eq_exp
#print axioms DeriveB12.free_set_convex
#print axioms DeriveB12.cross_block_nonneg_iff
