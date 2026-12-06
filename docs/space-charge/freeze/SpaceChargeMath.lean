import Mathlib

/-!
Frozen statements of pure mathematics for the cards c4 and c5 of `docs\space-charge\SPEC.md`
(the controlling session, 4 December 2026). Scratch file: `sorry` here only checks that each
statement elaborates. The prover proves each statement exactly as written.
-/

open Matrix

namespace PureMath

/-- c4's mathematics: a function continuous on a preconnected set, whose every value there is a
whole multiple of one nonzero number, takes one value on the whole set. -/
theorem eq_of_isPreconnected_of_mem_zmultiples {X : Type*} [TopologicalSpace X] {S : Set X}
    (hS : IsPreconnected S) {s : ℝ} (hs : s ≠ 0) {J : X → ℝ} (hJ : ContinuousOn J S)
    (hwhole : ∀ x ∈ S, ∃ n : ℤ, J x = (n : ℝ) * s) :
    ∀ x ∈ S, ∀ y ∈ S, J x = J y := by
  sorry

/-- c5's mathematics, first half: if the i-th unit vector is a combination of some rows, two
vectors that agree on those rows agree in their i-th coordinate. Any commutative ring. -/
theorem coord_eq_of_sum_rows {R : Type*} [CommRing R] {ι n : Type*} [Fintype n] [DecidableEq n]
    (A : Finset ι) (r : ι → n → R) (w : ι → R) (i : n)
    (hw : ∑ a ∈ A, w a • r a = Pi.single i 1) (θ θ' : n → R)
    (hagree : ∀ a ∈ A, dotProduct (r a) θ = dotProduct (r a) θ') :
    θ i = θ' i := by
  sorry

/-- c5's mathematics, second half: if a vector is orthogonal to every row of a set and has a
nonzero i-th coordinate, then for every vector there is another that agrees with it on all those
rows and differs from it in the i-th coordinate. Any commutative ring. -/
theorem exists_agree_ne_of_dual {R : Type*} [CommRing R] {ι n : Type*} [Fintype n]
    (A : Set ι) (r : ι → n → R) (v : n → R) (hv : ∀ a ∈ A, dotProduct (r a) v = 0)
    (i : n) (hvi : v i ≠ 0) (θ : n → R) :
    ∃ θ' : n → R, (∀ a ∈ A, dotProduct (r a) θ' = dotProduct (r a) θ) ∧ θ' i ≠ θ i := by
  sorry

/-- c5's mathematics, both halves at once over a field: agreement on a set of rows fixes the i-th
coordinate exactly when the i-th unit vector lies in the span of those rows. -/
theorem coord_fixed_iff_mem_span {K : Type*} [Field K] {ι n : Type*} [Fintype n] [DecidableEq n]
    (A : Set ι) (r : ι → n → K) (i : n) :
    (∀ θ θ' : n → K, (∀ a ∈ A, dotProduct (r a) θ = dotProduct (r a) θ') → θ i = θ' i) ↔
      Pi.single i (1 : K) ∈ Submodule.span K (r '' A) := by
  sorry

end PureMath
