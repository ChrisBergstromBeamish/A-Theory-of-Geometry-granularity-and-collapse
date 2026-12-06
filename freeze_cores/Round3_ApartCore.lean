import CollapseFromObservation.Decay

/-! # FREEZE-PREP-3 core `Round3_ApartCore.lean` (statements only; every proof is `sorry`)

Proposed by FREEZE-PREP-3, Sunday 6 December 2026, for the project manager's decision (step T3).
DERIVE-APART (geometry-where-when-what), WITHIN-OWN with `apart` an argument (the definitions of 3.9), cards AP-1 and AP-2 as corrected by FIX-DERIVE-APART. Source: the fixed scratch DeriveApart.lean (the deriver's declarations and CHECK-DERIVE-APART's).
Source file: `LEAN/patterns_codex2/fix_derive_apart/DeriveApart.lean`; each statement below is its text, character for character; the
definitions, `open` and `variable` lines the statements rest on are the source's. Compile with
`lake -d LEAN/patterns env lean` (no build). -/

set_option linter.unusedVariables false

/-!
# DERIVE-APART, scratch checks (not a library file; nothing here is published)

Corrected by FIX-DERIVE-APART (6 December 2026) after CHECK-DERIVE-APART: only docstrings of
the deriver's 24 declarations change (`u` is named a factor throughout; correction 10's scope,
"each of the four candidates SPEC a2 lists"; correction 11's reading of section 6 as
instances; correction 5's form on wholes named in section 7); no statement and no proof of
theirs changes. The checker's 17 declarations (namespace `CheckApart`, from
`reviews\CHECK-DERIVE-APART_work\CheckDeriveApart.lean`) are carried in unchanged after them.

The separation comparison `Decay.Boundary.apart`, in the general case: every event, every
granularity, every domain test, every comparison, every family of any number of daughters;
for the densities, every real normed space of events, every measure, every factor, every map
of places, every set of wholes.

Checked here:
1. `candidate_mono`: a wider comparison keeps every candidate (monotone in `apart`).
2. `split_zero_of_no_apart_pair`: with SOUND, if every output of two or more daughters has a
   pair that is not apart, the split share is zero (a call chain: `split_chance_positive_iff`
   and `Candidate.separated`; not proposed for the library, G2).
3. `split_zero_of_apart_empty`, `one_only_of_apart_empty`: a comparison that holds of no pair
   leaves every produced family one whole and every split share zero.
4. The order of the candidates on densities: (i) disjoint supports ⇒ (iv) own histories, for a
   whole whose density is not zero; (ii) distinct centres ⇒ (iv), for every factor and every map
   of places (c1 by substitution); (iii) centres at least `ℓ > 0` apart ⇒ (ii).
5. (iv) and (i) are the same relation after any conversion of readings by a real factor that is
   nonzero at every event and common to every whole there, and after any bijection of events.
6. Instances of the general counterexample classes of DERIVE-APART 3.3 (the general classes
   are written there and checked exactly by script; correction 11).
7. The freeze forms; WITHIN-OWN over all histories (the deriver's), read on wholes in `CheckApart`.
8. `CheckApart` (the checker's 17): ONE-SUPPORT symmetric and reflexive; (iv) empty under a
   density map constant on the wholes; (i) ⇒ (iv) unless both densities are zero; WITHIN-OWN on
   wholes and AP-1 (d) on wholes; the exclusion of (i) with the comparison empty on wholes only;
   (iv) read at every event against almost everywhere; members showing two classes not empty.
-/

namespace DeriveApart
open CollapseFromObservation CollapseFromObservation.Decay MeasureTheory
open CollapseFromObservation.Ownership (History)
open scoped BigOperators

section Boundary
variable {I O F : Type} {W : I → Type}

end Boundary

section Pointwise
variable {E Y : Type*} (dens : Y → E → ℝ)

/-- ONE-SUPPORT: the second density is a positive multiple of the first at every event. -/
def OneSupport (y y' : Y) : Prop := ∃ c : ℝ, 0 < c ∧ dens y' = fun e => c * dens y e

/-- (iv) each whole with its own history: the complement of ONE-SUPPORT. -/
def OwnHistories (y y' : Y) : Prop := ¬ OneSupport dens y y'

/-- (i) disjoint supports, pointwise. -/
def DisjointSupports (y y' : Y) : Prop := ∀ e, dens y e * dens y' e = 0

end Pointwise

section Centres
variable {E E' Y : Type*} [MeasurableSpace E] [NormedAddCommGroup E'] [NormedSpace ℝ E']
variable (ν : Measure E) (dens : Y → E → ℝ)

/-- The centre of a density with a factor `u` (an observer's units) and a map `ψ` of places
(an observer's coordinates). -/
noncomputable def centre (u : E → ℝ) (ψ : E → E') (ρ : E → ℝ) : E' :=
  (∫ e, u e * ρ e ∂ν)⁻¹ • ∫ e, (u e * ρ e) • ψ e ∂ν

/-- (ii) distinct centres, for one factor and one map of places. -/
def DistinctCentres (u : E → ℝ) (ψ : E → E') (y y' : Y) : Prop :=
  centre ν u ψ (dens y) ≠ centre ν u ψ (dens y')

/-- (iii) centres at least `ℓ` apart, for one factor and one map of places. -/
def FarCentres (u : E → ℝ) (ψ : E → E') (ℓ : ℝ) (y y' : Y) : Prop :=
  ℓ ≤ ‖centre ν u ψ (dens y) - centre ν u ψ (dens y')‖

/-- 4. (ii) ⇒ (iv), for every factor and every map of places. -/
theorem distinct_own (u : E → ℝ) (ψ : E → E') {y y' : Y}
    (h : DistinctCentres ν dens u ψ y y') : OwnHistories dens y y' := by
  sorry

/-- 4. (iii) ⇒ (ii), for every `ℓ > 0`. -/
theorem far_distinct (u : E → ℝ) (ψ : E → E') {ℓ : ℝ} (hℓ : 0 < ℓ) {y y' : Y}
    (h : FarCentres ν dens u ψ ℓ y y') : DistinctCentres ν dens u ψ y y' := by
  sorry

end Centres

section Pointwise2
variable {E Y : Type*} (dens : Y → E → ℝ)

/-- 5. ONE-SUPPORT is the same after a conversion by a factor nonzero at every event. -/
theorem oneSupport_factor (k : E → ℝ) (hk : ∀ e, k e ≠ 0) (y y' : Y) :
    OneSupport (fun y e => k e * dens y e) y y' ↔ OneSupport dens y y' := by
  sorry

/-- 5. ONE-SUPPORT is the same after a bijection of the events. -/
theorem oneSupport_equiv (φ : E ≃ E) (y y' : Y) :
    OneSupport (fun y e => dens y (φ e)) y y' ↔ OneSupport dens y y' := by
  sorry

/-- 5. Disjoint supports are the same after a conversion by a factor nonzero at every event. -/
theorem disjoint_factor (k : E → ℝ) (hk : ∀ e, k e ≠ 0) (y y' : Y) :
    DisjointSupports (fun y e => k e * dens y e) y y' ↔ DisjointSupports dens y y' := by
  sorry

/-- 5. Disjoint supports are the same after a bijection of the events. -/
theorem disjoint_equiv (φ : E ≃ E) (y y' : Y) :
    DisjointSupports (fun y e => dens y (φ e)) y y' ↔ DisjointSupports dens y y' := by
  sorry

end Pointwise2

/-! 6. Instances of the general counterexample classes (correction 11): every density on a real
normed space of places with a measure invariant under `e ↦ -e` (for 6a, 6b) or under
translations (for 6c); the identity map of places and the factor 1; 6b on symmetric densities
only. The general classes (every measure, factor and map of places) are DERIVE-APART 3.3's,
checked exactly by script; these declarations are instances of them and carry nothing alone. -/
section Counterexamples
variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] [MeasurableSpace E]

end Counterexamples

/-! 7. The freeze forms: the comparison (iv) as a `Boundary` (the widest comparison WITHIN-OWN),
and WITHIN-OWN, the property each of the four candidates SPEC a2 lists has. `dens` is the
whole's reading on M3,1, an argument here; c5 holds it as the slot `density` of the external
block (FREEZE-GEO-DEFS 3.1 item 8; which density NOT FIXED). The frozen property is WITHIN-OWN
read on wholes, `CheckApart.WithinOwnW` (correction 5); the form over all histories below is
narrower than needed. -/
section Freeze
variable {I O F : Type} {W : I → Type} {X : Type*}

/-- (iv) as the comparison of `Decay.Boundary`. -/
def ownBoundary (dens : History W F → X → ℝ) (successor : History W F → Family W F → Prop) :
    Boundary W F :=
  ⟨fun y y' => OwnHistories dens y y', successor⟩

/-- WITHIN-OWN: the comparison holds only of wholes with their own histories. -/
def WithinOwn (b : Boundary W F) (dens : History W F → X → ℝ) : Prop :=
  ∀ y y', b.apart y y' → OwnHistories dens y y'

/-- Each of the four candidates SPEC a2 lists is WITHIN-OWN: (ii) and (iii) for every factor and
map of places, (i) for histories whose densities are not zero (on wholes only:
`CheckApart.disjoint_withinW`). -/
theorem distinct_within {E' : Type*} [MeasurableSpace X] [NormedAddCommGroup E']
    [NormedSpace ℝ E'] (ν : Measure X) (dens : History W F → X → ℝ) (u : X → ℝ) (ψ : X → E')
    (succ : History W F → Family W F → Prop) :
    WithinOwn (⟨fun y y' => DistinctCentres ν dens u ψ y y', succ⟩ : Boundary W F) dens := by
  sorry

theorem far_within {E' : Type*} [MeasurableSpace X] [NormedAddCommGroup E']
    [NormedSpace ℝ E'] (ν : Measure X) (dens : History W F → X → ℝ) (u : X → ℝ) (ψ : X → E')
    {ℓ : ℝ} (hℓ : 0 < ℓ) (succ : History W F → Family W F → Prop) :
    WithinOwn (⟨fun y y' => FarCentres ν dens u ψ ℓ y y', succ⟩ : Boundary W F) dens := by
  sorry

end Freeze

end DeriveApart

/-! ## CHECK-DERIVE-APART: the checker's own statements (appended to an unchanged copy of the
deriver's scratch file, so that its names can be called). Nothing here is proposed for a library.
Carried in by FIX-DERIVE-APART unchanged, statements, proofs and docstrings, from
`reviews\CHECK-DERIVE-APART_work\CheckDeriveApart.lean` (lines 392 to 604 there). -/

namespace CheckApart
open CollapseFromObservation CollapseFromObservation.Decay MeasureTheory DeriveApart
open CollapseFromObservation.Ownership (History)

section Pointwise
variable {E Y : Type*} (dens : Y → E → ℝ)

/-- (i) ⇒ (iv) holds unless BOTH densities are zero at every event (a widening of
`disjoint_own`, whose hypothesis names one of the two). -/
theorem disjoint_own_either {y y' : Y}
    (hy : (∃ e, dens y e ≠ 0) ∨ (∃ e, dens y' e ≠ 0)) (h : DisjointSupports dens y y') :
    OwnHistories dens y y' := by
  sorry

end Pointwise

section Wholes
variable {I O F : Type} {W : I → Type} {X : Type*}

/-- WITHIN-OWN read on complete wholes only (all that `Candidate` reads). -/
def WithinOwnW (g : Granularity W) (test : DomainTest) (b : Boundary W F)
    (dens : History W F → X → ℝ) : Prop :=
  ∀ y y', Complete g test y → Complete g test y' → b.apart y y' → OwnHistories dens y y'

/-- AP-1 (d) on wholes: every candidate under a comparison WITHIN-OWN on wholes is a candidate
under (iv). -/
theorem candidate_own_of_withinW {g : Granularity W} {test : DomainTest} {b : Boundary W F}
    {dens : History W F → X → ℝ} (hb : WithinOwnW g test b dens) {z : History W F}
    {y : Family W F} (h : Candidate g test b z y) :
    Candidate g test (ownBoundary dens b.successor) z y := by
  sorry

/-- AP-1 (d) on wholes: two daughters on one support: never a candidate. -/
theorem not_candidate_of_one_supportW {g : Granularity W} {test : DomainTest}
    {b : Boundary W F} {dens : History W F → X → ℝ} (hb : WithinOwnW g test b dens)
    {z : History W F} {y : Family W F} {i j : Fin y.count} (hij : i ≠ j)
    (hone : OneSupport dens (y.daughter i) (y.daughter j)) : ¬ Candidate g test b z y := by
  sorry

/-- (i) is WITHIN-OWN on wholes with the hypothesis on wholes only. -/
theorem disjoint_withinW (g : Granularity W) (test : DomainTest) (dens : History W F → X → ℝ)
    (hnz : ∀ y, Complete g test y → ∃ e, dens y e ≠ 0)
    (succ : History W F → Family W F → Prop) :
    WithinOwnW g test (⟨fun y y' => DisjointSupports dens y y', succ⟩ : Boundary W F) dens := by
  sorry

/-- (iv) itself is WITHIN-OWN: the hypotheses of AP-1 (d) are met (non-vacuity). -/
theorem ownBoundary_withinOwn (dens : History W F → X → ℝ)
    (succ : History W F → Family W F → Prop) : WithinOwn (ownBoundary dens succ) dens := by
  sorry

end Wholes

section NullSets
end NullSets

section Members
end Members

end CheckApart
