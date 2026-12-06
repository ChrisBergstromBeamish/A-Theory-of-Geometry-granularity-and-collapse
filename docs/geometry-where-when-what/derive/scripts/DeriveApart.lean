import CollapseFromObservation.Decay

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

/-- 1. A wider comparison keeps every candidate. -/
theorem candidate_mono {g : Granularity W} {test : DomainTest} {b b' : Boundary W F}
    (hap : ∀ x y, b.apart x y → b'.apart x y)
    (hsucc : ∀ z y, b.successor z y → b'.successor z y)
    {z : History W F} {y : Family W F} (h : Candidate g test b z y) :
    Candidate g test b' z y :=
  ⟨h.incoming, h.occupied, h.whole, fun i j hij => hap _ _ (h.separated i j hij),
    hsucc _ _ h.step⟩

/-- 2. SOUND, and a pair not apart in every output of two or more daughters: no split share. -/
theorem split_zero_of_no_apart_pair [Fintype O] (ev : Event W O F) (g : Granularity W)
    (test : DomainTest) (b : Boundary W F) (T : ℝ) (z : History W F) (w : O → ℝ)
    (pos : ∀ o, 0 ≤ w o)
    (sound : ∀ o, 0 < w o → ev.support T z o ∧ Candidate g test b z (ev.output T z o))
    (noPair : ∀ o, 2 ≤ ev.count o → ∃ i j : Fin (ev.output T z o).count, i ≠ j ∧
        ¬ b.apart ((ev.output T z o).daughter i) ((ev.output T z o).daughter j)) :
    splitChance ev w = 0 := by
  have hnn : 0 ≤ splitChance ev w := by
    unfold splitChance
    exact Finset.sum_nonneg fun o _ => by split <;> simp [pos]
  by_contra hne
  have hp : 0 < splitChance ev w := lt_of_le_of_ne hnn (Ne.symm hne)
  obtain ⟨o, _, h2, hcan⟩ := (split_chance_positive_iff ev g test b T z w pos sound).mp hp
  obtain ⟨i, j, hij, hn⟩ := noPair o h2
  exact hn (hcan.1.separated i j hij)

/-- 3a. A comparison that holds of no pair: no split share. -/
theorem split_zero_of_apart_empty [Fintype O] (ev : Event W O F) (g : Granularity W)
    (test : DomainTest) (b : Boundary W F) (T : ℝ) (z : History W F) (w : O → ℝ)
    (pos : ∀ o, 0 ≤ w o)
    (sound : ∀ o, 0 < w o → ev.support T z o ∧ Candidate g test b z (ev.output T z o))
    (empty : ∀ x y, ¬ b.apart x y) :
    splitChance ev w = 0 := by
  refine split_zero_of_no_apart_pair ev g test b T z w pos sound fun o h2 => ?_
  have h0 : 0 < (ev.output T z o).count := lt_of_lt_of_le (by norm_num) h2
  have h1 : 1 < (ev.output T z o).count := lt_of_lt_of_le (by norm_num) h2
  exact ⟨⟨0, h0⟩, ⟨1, h1⟩, by simp [Fin.ext_iff], empty _ _⟩

/-- 3b. A comparison that holds of no pair: every produced family is one whole. -/
theorem one_only_of_apart_empty {ev : Event W O F} {g : Granularity W} {test : DomainTest}
    {b : Boundary W F} {T : ℝ} {z : History W F} {y : Family W F}
    (h : CanProduce ev g test b T z y) (empty : ∀ x y, ¬ b.apart x y) : y.count = 1 := by
  rcases one_or_several h with h1 | ⟨h2, hsep⟩
  · exact h1
  · exact absurd (hsep ⟨0, by omega⟩ ⟨1, by omega⟩ (by simp [Fin.ext_iff])) (empty _ _)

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

/-- c1 in the form used here: a nonzero multiple has the same centre, for every factor and
every map of places. -/
theorem centre_smul (u : E → ℝ) (ψ : E → E') (ρ : E → ℝ) {c : ℝ} (hc : c ≠ 0) :
    centre ν u ψ (fun e => c * ρ e) = centre ν u ψ ρ := by
  unfold centre
  have h1 : (fun e => u e * (c * ρ e)) = fun e => c • (u e * ρ e) := by
    funext e; rw [smul_eq_mul]; ring
  have h2 : (fun e => (u e * (c * ρ e)) • ψ e) = fun e => c • ((u e * ρ e) • ψ e) := by
    funext e; rw [smul_smul]; ring_nf
  rw [h1, h2, integral_smul, integral_smul, smul_smul, smul_eq_mul]
  congr 1
  rcases eq_or_ne (∫ e, u e * ρ e ∂ν) 0 with ha | ha
  · simp [ha]
  · field_simp

/-- 4. (ii) ⇒ (iv), for every factor and every map of places. -/
theorem distinct_own (u : E → ℝ) (ψ : E → E') {y y' : Y}
    (h : DistinctCentres ν dens u ψ y y') : OwnHistories dens y y' := by
  rintro ⟨c, hc, he⟩
  apply h
  rw [he]
  exact (centre_smul ν u ψ (dens y) hc.ne').symm

/-- 4. (iii) ⇒ (ii), for every `ℓ > 0`. -/
theorem far_distinct (u : E → ℝ) (ψ : E → E') {ℓ : ℝ} (hℓ : 0 < ℓ) {y y' : Y}
    (h : FarCentres ν dens u ψ ℓ y y') : DistinctCentres ν dens u ψ y y' := by
  intro he
  unfold FarCentres at h
  rw [he, sub_self, norm_zero] at h
  linarith

/-- 4. (iii) ⇒ (iv): the chain. -/
theorem far_own (u : E → ℝ) (ψ : E → E') {ℓ : ℝ} (hℓ : 0 < ℓ) {y y' : Y}
    (h : FarCentres ν dens u ψ ℓ y y') : OwnHistories dens y y' :=
  distinct_own ν dens u ψ (far_distinct ν dens u ψ hℓ h)

end Centres

section Pointwise2
variable {E Y : Type*} (dens : Y → E → ℝ)

/-- 4. (i) ⇒ (iv), for a whole whose density is not zero at some event. -/
theorem disjoint_own {y y' : Y} (hy : ∃ e, dens y e ≠ 0) (h : DisjointSupports dens y y') :
    OwnHistories dens y y' := by
  rintro ⟨c, hc, he⟩
  obtain ⟨e, he0⟩ := hy
  have h0 := h e
  rw [he] at h0
  have : c * (dens y e * dens y e) = 0 := by linarith [h0]
  rcases mul_eq_zero.mp this with h1 | h1
  · exact hc.ne' h1
  · exact he0 (mul_self_eq_zero.mp h1)

/-- 5. ONE-SUPPORT is the same after a conversion by a factor nonzero at every event. -/
theorem oneSupport_factor (k : E → ℝ) (hk : ∀ e, k e ≠ 0) (y y' : Y) :
    OneSupport (fun y e => k e * dens y e) y y' ↔ OneSupport dens y y' := by
  constructor
  · rintro ⟨c, hc, h⟩
    refine ⟨c, hc, funext fun e => ?_⟩
    have := congrFun h e
    simp only at this
    have hk' := hk e
    apply mul_left_cancel₀ hk'
    linarith [this]
  · rintro ⟨c, hc, h⟩
    refine ⟨c, hc, funext fun e => ?_⟩
    simp only [h]
    ring

/-- 5. ONE-SUPPORT is the same after a bijection of the events. -/
theorem oneSupport_equiv (φ : E ≃ E) (y y' : Y) :
    OneSupport (fun y e => dens y (φ e)) y y' ↔ OneSupport dens y y' := by
  constructor
  · rintro ⟨c, hc, h⟩
    refine ⟨c, hc, funext fun x => ?_⟩
    have := congrFun h (φ.symm x)
    simpa using this
  · rintro ⟨c, hc, h⟩
    exact ⟨c, hc, funext fun e => by simp [h]⟩

/-- 5. Disjoint supports are the same after a conversion by a factor nonzero at every event. -/
theorem disjoint_factor (k : E → ℝ) (hk : ∀ e, k e ≠ 0) (y y' : Y) :
    DisjointSupports (fun y e => k e * dens y e) y y' ↔ DisjointSupports dens y y' := by
  constructor
  · intro h e
    have := h e
    have hk2 : k e * k e ≠ 0 := mul_ne_zero (hk e) (hk e)
    have : (k e * k e) * (dens y e * dens y' e) = 0 := by linarith [this]
    rcases mul_eq_zero.mp this with h1 | h1
    · exact absurd h1 hk2
    · exact h1
  · intro h e
    have := h e
    calc k e * dens y e * (k e * dens y' e) = (k e * k e) * (dens y e * dens y' e) := by ring
      _ = 0 := by rw [this, mul_zero]

/-- 5. Disjoint supports are the same after a bijection of the events. -/
theorem disjoint_equiv (φ : E ≃ E) (y y' : Y) :
    DisjointSupports (fun y e => dens y (φ e)) y y' ↔ DisjointSupports dens y y' := by
  constructor
  · intro h x
    simpa using h (φ.symm x)
  · intro h e
    exact h (φ e)

end Pointwise2

/-! 6. Instances of the general counterexample classes (correction 11): every density on a real
normed space of places with a measure invariant under `e ↦ -e` (for 6a, 6b) or under
translations (for 6c); the identity map of places and the factor 1; 6b on symmetric densities
only. The general classes (every measure, factor and map of places) are DERIVE-APART 3.3's,
checked exactly by script; these declarations are instances of them and carry nothing alone. -/
section Counterexamples
variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] [MeasurableSpace E]

/-- The plain centre: factor 1, map of places the identity. -/
noncomputable abbrev plainCentre (ν : Measure E) (ρ : E → ℝ) : E := centre ν (fun _ => 1) id ρ

/-- 6a. The reflection of a density about the origin has the reflected centre. -/
theorem centre_reflect [MeasurableNeg E] (ν : Measure E) [ν.IsNegInvariant] (ρ : E → ℝ) :
    plainCentre ν (fun e => ρ (-e)) = - plainCentre ν ρ := by
  unfold plainCentre centre
  simp only [one_mul, id]
  have h1 : ∫ e, ρ (-e) ∂ν = ∫ e, ρ e ∂ν := integral_neg_eq_self ρ ν
  have h2 : ∫ e, ρ (-e) • e ∂ν = - ∫ e, ρ e • e ∂ν := by
    have := integral_neg_eq_self (fun e => ρ e • (-e)) ν
    simp only [neg_neg] at this
    rw [this, ← integral_neg]
    congr 1
    funext e
    rw [smul_neg]
  rw [h1, h2, smul_neg]

/-- 6a. (iv) without (ii): every density whose amount is not zero, whose centre is the origin
and which is not symmetric, against its reflection: own histories and equal centres. -/
theorem own_without_distinct [MeasurableNeg E] (ν : Measure E) [ν.IsNegInvariant]
    (ρ : E → ℝ) (hmass : ∫ e, ρ e ∂ν ≠ 0) (hc : plainCentre ν ρ = 0)
    (hasym : ∃ e, ρ (-e) ≠ ρ e) :
    (¬ ∃ c : ℝ, 0 < c ∧ (fun e => ρ (-e)) = fun e => c * ρ e) ∧
      plainCentre ν (fun e => ρ (-e)) = plainCentre ν ρ := by
  refine ⟨?_, by rw [centre_reflect, hc, neg_zero]⟩
  rintro ⟨c, _, h⟩
  have hint : ∫ e, ρ (-e) ∂ν = c * ∫ e, ρ e ∂ν := by
    rw [h, integral_const_mul]
  rw [integral_neg_eq_self ρ ν] at hint
  have hc1 : c = 1 := by
    have : (c - 1) * ∫ e, ρ e ∂ν = 0 := by linarith [hint]
    rcases mul_eq_zero.mp this with h0 | h0
    · linarith
    · exact absurd h0 hmass
  obtain ⟨e, he⟩ := hasym
  exact he (by simpa [hc1] using congrFun h e)

/-- 6b. A symmetric density has its centre at the origin. -/
theorem centre_symmetric [MeasurableNeg E] (ν : Measure E) [ν.IsNegInvariant] (ρ : E → ℝ)
    (hsym : ∀ e, ρ (-e) = ρ e) : plainCentre ν ρ = 0 := by
  have h := centre_reflect ν ρ
  have hfun : (fun e => ρ (-e)) = ρ := funext hsym
  rw [hfun] at h
  have h2 : (2 : ℝ) • plainCentre ν ρ = 0 := by
    rw [two_smul]; nth_rewrite 1 [h]; exact neg_add_cancel _
  exact (smul_eq_zero.mp h2).resolve_left (by norm_num)

/-- 6b. (i) without (ii): every two symmetric densities with disjoint supports have one centre. -/
theorem disjoint_without_distinct [MeasurableNeg E] (ν : Measure E) [ν.IsNegInvariant]
    (ρ ρ' : E → ℝ) (hs : ∀ e, ρ (-e) = ρ e) (hs' : ∀ e, ρ' (-e) = ρ' e)
    (_hdisj : ∀ e, ρ e * ρ' e = 0) : plainCentre ν ρ = plainCentre ν ρ' := by
  rw [centre_symmetric ν ρ hs, centre_symmetric ν ρ' hs']

/-- 6c. A translated density has the translated centre. -/
theorem centre_translate [MeasurableAdd E] [CompleteSpace E] (ν : Measure E)
    [ν.IsAddRightInvariant] (ρ : E → ℝ) (v : E)
    (hmass : ∫ e, ρ e ∂ν ≠ 0) (hi : Integrable ρ ν) (hi' : Integrable (fun e => ρ e • e) ν) :
    plainCentre ν (fun e => ρ (e - v)) = plainCentre ν ρ + v := by
  unfold plainCentre centre
  simp only [one_mul, id]
  have h1 : ∫ e, ρ (e - v) ∂ν = ∫ e, ρ e ∂ν := integral_sub_right_eq_self ρ v
  have h2 : ∫ e, ρ (e - v) • e ∂ν = ∫ e, ρ e • e ∂ν + (∫ e, ρ e ∂ν) • v := by
    have := integral_sub_right_eq_self (μ := ν) (fun e => ρ e • (e + v)) v
    simp only [sub_add_cancel] at this
    rw [this, ← integral_smul_const]
    simp only [smul_add]
    exact integral_add hi' (hi.smul_const v)
  rw [h1, h2, smul_add, smul_smul, inv_mul_cancel₀ hmass, one_smul]

/-- 6c. (ii) without (iii) and (ii) without (i): every density nonzero at every place,
translated by any `v ≠ 0` with `‖v‖ < ℓ`: distinct centres, centres closer than `ℓ`,
supports not disjoint. -/
theorem distinct_without_far [MeasurableAdd E] [CompleteSpace E] (ν : Measure E)
    [ν.IsAddRightInvariant] (ρ : E → ℝ) (v : E)
    (hmass : ∫ e, ρ e ∂ν ≠ 0) (hi : Integrable ρ ν) (hi' : Integrable (fun e => ρ e • e) ν)
    (hv : v ≠ 0) {ℓ : ℝ} (hvℓ : ‖v‖ < ℓ) (hnz : ∀ e, ρ e ≠ 0) :
    plainCentre ν (fun e => ρ (e - v)) ≠ plainCentre ν ρ ∧
      ‖plainCentre ν (fun e => ρ (e - v)) - plainCentre ν ρ‖ < ℓ ∧
      ¬ ∀ e, ρ (e - v) * ρ e = 0 := by
  rw [centre_translate ν ρ v hmass hi hi']
  refine ⟨fun h => hv ?_, by rw [add_sub_cancel_left]; exact hvℓ, fun h => ?_⟩
  · simpa using h
  · obtain h0 := h 0
    rcases mul_eq_zero.mp h0 with h1 | h1
    · exact hnz _ h1
    · exact hnz _ h1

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

/-- Under every comparison WITHIN-OWN, every candidate is a candidate under (iv). -/
theorem candidate_own_of_within {g : Granularity W} {test : DomainTest} {b : Boundary W F}
    {dens : History W F → X → ℝ} (hb : WithinOwn b dens) {z : History W F} {y : Family W F}
    (h : Candidate g test b z y) : Candidate g test (ownBoundary dens b.successor) z y :=
  candidate_mono (b' := ownBoundary dens b.successor) (fun x y hxy => hb x y hxy)
    (fun _ _ h => h) h

/-- Under every comparison WITHIN-OWN, a family with two daughters on one support is never a
candidate. -/
theorem not_candidate_of_one_support {g : Granularity W} {test : DomainTest}
    {b : Boundary W F} {dens : History W F → X → ℝ} (hb : WithinOwn b dens)
    {z : History W F} {y : Family W F} {i j : Fin y.count} (hij : i ≠ j)
    (hone : OneSupport dens (y.daughter i) (y.daughter j)) : ¬ Candidate g test b z y :=
  fun h => hb _ _ (h.separated i j hij) hone

/-- Each of the four candidates SPEC a2 lists is WITHIN-OWN: (ii) and (iii) for every factor and
map of places, (i) for histories whose densities are not zero (on wholes only:
`CheckApart.disjoint_withinW`). -/
theorem distinct_within {E' : Type*} [MeasurableSpace X] [NormedAddCommGroup E']
    [NormedSpace ℝ E'] (ν : Measure X) (dens : History W F → X → ℝ) (u : X → ℝ) (ψ : X → E')
    (succ : History W F → Family W F → Prop) :
    WithinOwn (⟨fun y y' => DistinctCentres ν dens u ψ y y', succ⟩ : Boundary W F) dens :=
  fun _ _ h => distinct_own ν dens u ψ h

theorem far_within {E' : Type*} [MeasurableSpace X] [NormedAddCommGroup E']
    [NormedSpace ℝ E'] (ν : Measure X) (dens : History W F → X → ℝ) (u : X → ℝ) (ψ : X → E')
    {ℓ : ℝ} (hℓ : 0 < ℓ) (succ : History W F → Family W F → Prop) :
    WithinOwn (⟨fun y y' => FarCentres ν dens u ψ ℓ y y', succ⟩ : Boundary W F) dens :=
  fun _ _ h => far_own ν dens u ψ hℓ h

theorem disjoint_within (dens : History W F → X → ℝ) (hnz : ∀ y, ∃ e, dens y e ≠ 0)
    (succ : History W F → Family W F → Prop) :
    WithinOwn (⟨fun y y' => DisjointSupports dens y y', succ⟩ : Boundary W F) dens :=
  fun y _ h => disjoint_own dens (hnz y) h

end Freeze

end DeriveApart

#print axioms DeriveApart.candidate_mono
#print axioms DeriveApart.split_zero_of_no_apart_pair
#print axioms DeriveApart.split_zero_of_apart_empty
#print axioms DeriveApart.one_only_of_apart_empty
#print axioms DeriveApart.centre_smul
#print axioms DeriveApart.distinct_own
#print axioms DeriveApart.far_distinct
#print axioms DeriveApart.disjoint_own
#print axioms DeriveApart.far_own
#print axioms DeriveApart.oneSupport_factor
#print axioms DeriveApart.oneSupport_equiv
#print axioms DeriveApart.disjoint_factor
#print axioms DeriveApart.disjoint_equiv
#print axioms DeriveApart.centre_reflect
#print axioms DeriveApart.own_without_distinct
#print axioms DeriveApart.centre_symmetric
#print axioms DeriveApart.disjoint_without_distinct
#print axioms DeriveApart.centre_translate
#print axioms DeriveApart.distinct_without_far
#print axioms DeriveApart.candidate_own_of_within
#print axioms DeriveApart.not_candidate_of_one_support
#print axioms DeriveApart.distinct_within
#print axioms DeriveApart.far_within
#print axioms DeriveApart.disjoint_within

/-! ## CHECK-DERIVE-APART: the checker's own statements (appended to an unchanged copy of the
deriver's scratch file, so that its names can be called). Nothing here is proposed for a library.
Carried in by FIX-DERIVE-APART unchanged, statements, proofs and docstrings, from
`reviews\CHECK-DERIVE-APART_work\CheckDeriveApart.lean` (lines 392 to 604 there). -/

namespace CheckApart
open CollapseFromObservation CollapseFromObservation.Decay MeasureTheory DeriveApart
open CollapseFromObservation.Ownership (History)

section Pointwise
variable {E Y : Type*} (dens : Y → E → ℝ)

/-- ONE-SUPPORT is symmetric (c > 0 gives c⁻¹ > 0). -/
theorem oneSupport_symm {y y' : Y} (h : OneSupport dens y y') : OneSupport dens y' y := by
  obtain ⟨c, hc, he⟩ := h
  refine ⟨c⁻¹, inv_pos.mpr hc, funext fun e => ?_⟩
  show dens y e = c⁻¹ * dens y' e
  rw [he]
  dsimp only
  field_simp

/-- ONE-SUPPORT is reflexive: no whole is apart from itself under (iv). -/
theorem oneSupport_refl (y : Y) : OneSupport dens y y :=
  ⟨1, one_pos, funext fun _ => (one_mul _).symm⟩

/-- EMPTINESS: if every whole has the same density (any function, zero included), (iv) holds of
no pair. So (iv) is empty for a density map that does not tell the wholes apart. -/
theorem ownHistories_empty_of_const (d0 : E → ℝ) (hconst : ∀ y, dens y = d0) (y y' : Y) :
    ¬ OwnHistories dens y y' := by
  intro h
  apply h
  refine ⟨1, one_pos, ?_⟩
  rw [hconst y, hconst y']
  funext e
  ring

/-- (i) ⇒ (iv) holds unless BOTH densities are zero at every event (a widening of
`disjoint_own`, whose hypothesis names one of the two). -/
theorem disjoint_own_either {y y' : Y}
    (hy : (∃ e, dens y e ≠ 0) ∨ (∃ e, dens y' e ≠ 0)) (h : DisjointSupports dens y y') :
    OwnHistories dens y y' := by
  rcases hy with hy | hy
  · exact disjoint_own dens hy h
  · intro hone
    have h' : DisjointSupports dens y' y := fun e => by rw [mul_comm]; exact h e
    exact disjoint_own dens hy h' (oneSupport_symm dens hone)

/-- And the exception is real: two densities both zero at every event are disjoint and on one
support. -/
theorem disjoint_not_own_of_both_zero {y y' : Y} (h0 : dens y = 0) (h0' : dens y' = 0) :
    DisjointSupports dens y y' ∧ ¬ OwnHistories dens y y' := by
  refine ⟨fun e => by simp [h0], fun h => h ⟨1, one_pos, ?_⟩⟩
  rw [h0, h0']
  funext e
  simp

end Pointwise

section Wholes
variable {I O F : Type} {W : I → Type} {X : Type*}

/-- WITHIN-OWN read on complete wholes only (all that `Candidate` reads). -/
def WithinOwnW (g : Granularity W) (test : DomainTest) (b : Boundary W F)
    (dens : History W F → X → ℝ) : Prop :=
  ∀ y y', Complete g test y → Complete g test y' → b.apart y y' → OwnHistories dens y y'

/-- WITHIN-OWN over all histories implies WITHIN-OWN on wholes (the wholes' form is wider). -/
theorem withinOwnW_of_withinOwn {g : Granularity W} {test : DomainTest} {b : Boundary W F}
    {dens : History W F → X → ℝ} (h : WithinOwn b dens) : WithinOwnW g test b dens :=
  fun y y' _ _ hab => h y y' hab

/-- AP-1 (d) on wholes: every candidate under a comparison WITHIN-OWN on wholes is a candidate
under (iv). -/
theorem candidate_own_of_withinW {g : Granularity W} {test : DomainTest} {b : Boundary W F}
    {dens : History W F → X → ℝ} (hb : WithinOwnW g test b dens) {z : History W F}
    {y : Family W F} (h : Candidate g test b z y) :
    Candidate g test (ownBoundary dens b.successor) z y :=
  ⟨h.incoming, h.occupied, h.whole,
    fun i j hij => hb _ _ (h.whole i) (h.whole j) (h.separated i j hij), h.step⟩

/-- AP-1 (d) on wholes: two daughters on one support: never a candidate. -/
theorem not_candidate_of_one_supportW {g : Granularity W} {test : DomainTest}
    {b : Boundary W F} {dens : History W F → X → ℝ} (hb : WithinOwnW g test b dens)
    {z : History W F} {y : Family W F} {i j : Fin y.count} (hij : i ≠ j)
    (hone : OneSupport dens (y.daughter i) (y.daughter j)) : ¬ Candidate g test b z y :=
  fun h => hb _ _ (h.whole i) (h.whole j) (h.separated i j hij) hone

/-- (i) is WITHIN-OWN on wholes with the hypothesis on wholes only. -/
theorem disjoint_withinW (g : Granularity W) (test : DomainTest) (dens : History W F → X → ℝ)
    (hnz : ∀ y, Complete g test y → ∃ e, dens y e ≠ 0)
    (succ : History W F → Family W F → Prop) :
    WithinOwnW g test (⟨fun y y' => DisjointSupports dens y y', succ⟩ : Boundary W F) dens :=
  fun y _ hy _ h => disjoint_own dens (hnz y hy) h

/-- The all-histories WITHIN-OWN of (i) fails as soon as ONE history (whole or not) has density
zero at every event: `disjoint_within`'s hypothesis is on every history, not only on wholes. -/
theorem not_withinOwn_disjoint_of_zero (dens : History W F → X → ℝ) (z0 : History W F)
    (h0 : dens z0 = 0) (succ : History W F → Family W F → Prop) :
    ¬ WithinOwn (⟨fun y y' => DisjointSupports dens y y', succ⟩ : Boundary W F) dens := by
  intro h
  exact (disjoint_not_own_of_both_zero dens h0 h0).2 (h z0 z0 (disjoint_not_own_of_both_zero dens h0 h0).1)

/-- (iv) itself is WITHIN-OWN: the hypotheses of AP-1 (d) are met (non-vacuity). -/
theorem ownBoundary_withinOwn (dens : History W F → X → ℝ)
    (succ : History W F → Family W F → Prop) : WithinOwn (ownBoundary dens succ) dens :=
  fun _ _ h => h

/-- The exclusion of (i) needs the comparison empty only on pairs of WHOLES (what route 1 or 2
gives); `one_only_of_apart_empty` asks it on every pair of histories. -/
theorem one_only_of_apart_empty_on_wholes {ev : Event W O F} {g : Granularity W}
    {test : DomainTest} {b : Boundary W F} {T : ℝ} {z : History W F} {y : Family W F}
    (h : CanProduce ev g test b T z y)
    (empty : ∀ x x', Complete g test x → Complete g test x' → ¬ b.apart x x') :
    y.count = 1 := by
  rcases one_or_several h with h1 | ⟨h2, hsep⟩
  · exact h1
  · exact absurd (hsep ⟨0, by omega⟩ ⟨1, by omega⟩ (by simp [Fin.ext_iff]))
      (empty _ _ (h.1.whole _) (h.1.whole _))

theorem split_zero_of_apart_empty_on_wholes [Fintype O] (ev : Event W O F) (g : Granularity W)
    (test : DomainTest) (b : Boundary W F) (T : ℝ) (z : History W F) (w : O → ℝ)
    (pos : ∀ o, 0 ≤ w o)
    (sound : ∀ o, 0 < w o → ev.support T z o ∧ Candidate g test b z (ev.output T z o))
    (empty : ∀ x x', Complete g test x → Complete g test x' → ¬ b.apart x x') :
    splitChance ev w = 0 := by
  have hnn : 0 ≤ splitChance ev w := by
    unfold splitChance
    exact Finset.sum_nonneg fun o _ => by split <;> simp [pos]
  by_contra hne
  have hp : 0 < splitChance ev w := lt_of_le_of_ne hnn (Ne.symm hne)
  obtain ⟨o, _, h2, hcan⟩ := (split_chance_positive_iff ev g test b T z w pos sound).mp hp
  have hc1 := one_only_of_apart_empty_on_wholes hcan empty
  have hcount : (ev.output T z o).count = ev.count o := rfl
  omega

/-- Under a density map that gives every history one density, (iv) leaves every produced family
one whole: the failure mode the derivation finds for (i) on C2 is (iv)'s too, for such a map. -/
theorem own_one_only_of_const {ev : Event W O F} {g : Granularity W} {test : DomainTest}
    {succ : History W F → Family W F → Prop} {T : ℝ} {z : History W F} {y : Family W F}
    (dens : History W F → X → ℝ) (d0 : X → ℝ) (hconst : ∀ x, dens x = d0)
    (h : CanProduce ev g test (ownBoundary dens succ) T z y) : y.count = 1 :=
  one_only_of_apart_empty h (fun x x' => ownHistories_empty_of_const dens d0 hconst x x')

end Wholes

section NullSets
/-- POINTWISE, NOT ALMOST EVERYWHERE: two densities equal almost everywhere for the measure of
the calculation (here `dirac true` on `Bool`) but different at one event of measure zero have
their own histories under (iv) as frozen. -/
theorem own_but_ae_equal :
    let d : Bool → Bool → ℝ := fun y e => if y then (if e then 1 else 2) else 1
    OwnHistories d true false ∧ (∀ᵐ e ∂(Measure.dirac true), d true e = d false e) := by
  intro d
  refine ⟨?_, ?_⟩
  · rintro ⟨c, hc, h⟩
    have h1 := congrFun h true
    have h2 := congrFun h false
    simp [d] at h1 h2
    linarith
  · rw [ae_dirac_iff (MeasurableSet.of_discrete)]
    simp [d]
end NullSets

section Members
/-- `dirac 0` on ℝ is invariant under e ↦ −e. -/
instance diracZeroNegInv : (Measure.dirac (0 : ℝ)).IsNegInvariant :=
  ⟨by simp [Measure.neg, Measure.map_dirac' measurable_neg]⟩

/-- NON-VACUITY of `own_without_distinct`: a member of its class (the measure `dirac 0`; ρ = 1
except ρ 1 = 2). It also shows the class admits densities that differ only off the measure's
support. -/
theorem own_without_distinct_member :
    let ρ : ℝ → ℝ := fun x => if x = 1 then 2 else 1
    (¬ ∃ c : ℝ, 0 < c ∧ (fun e => ρ (-e)) = fun e => c * ρ e) ∧
      plainCentre (Measure.dirac 0) (fun e => ρ (-e)) = plainCentre (Measure.dirac 0) ρ := by
  intro ρ
  apply own_without_distinct (Measure.dirac 0) ρ
  · rw [integral_dirac]; simp [ρ]
  · unfold plainCentre centre
    simp [integral_dirac, ρ]
  · exact ⟨1, by norm_num [ρ]⟩

/-- NON-VACUITY of `distinct_without_far`'s integrability and amount hypotheses: the density
exp(−x²) on ℝ with Lebesgue measure (nonzero at every place, integrable, with a first moment,
amount √π ≠ 0). -/
theorem gaussian_meets_hypotheses :
    (∫ x : ℝ, Real.exp (-1 * x ^ 2)) ≠ 0 ∧ Integrable (fun x : ℝ => Real.exp (-1 * x ^ 2)) ∧
      Integrable (fun x : ℝ => Real.exp (-1 * x ^ 2) • x) ∧ (∀ x : ℝ, Real.exp (-1 * x ^ 2) ≠ 0) := by
  refine ⟨?_, integrable_exp_neg_mul_sq one_pos, ?_, fun x => (Real.exp_pos _).ne'⟩
  · rw [integral_gaussian]
    simpa using Real.sqrt_ne_zero'.mpr Real.pi_pos
  · have := integrable_mul_exp_neg_mul_sq (b := 1) one_pos
    refine this.congr (Filter.Eventually.of_forall fun x => ?_)
    simp [smul_eq_mul, mul_comm]
end Members

end CheckApart

#print axioms CheckApart.oneSupport_symm
#print axioms CheckApart.oneSupport_refl
#print axioms CheckApart.ownHistories_empty_of_const
#print axioms CheckApart.disjoint_own_either
#print axioms CheckApart.disjoint_not_own_of_both_zero
#print axioms CheckApart.withinOwnW_of_withinOwn
#print axioms CheckApart.candidate_own_of_withinW
#print axioms CheckApart.not_candidate_of_one_supportW
#print axioms CheckApart.disjoint_withinW
#print axioms CheckApart.not_withinOwn_disjoint_of_zero
#print axioms CheckApart.ownBoundary_withinOwn
#print axioms CheckApart.one_only_of_apart_empty_on_wholes
#print axioms CheckApart.split_zero_of_apart_empty_on_wholes
#print axioms CheckApart.own_one_only_of_const
#print axioms CheckApart.own_but_ae_equal
#print axioms CheckApart.own_without_distinct_member
#print axioms CheckApart.gaussian_meets_hypotheses
