import Mathlib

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
