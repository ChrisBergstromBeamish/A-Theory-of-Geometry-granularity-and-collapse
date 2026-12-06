import CollapseFromObservation.Decay

/-!
# CHECK-DERIVE-FUSION-A1: the checker's own statements (scratch; nothing here is published)

Independent of the deriver's file: every definition is retyped here and every proof is the
checker's own. Statements C1 to C12; each is a check of a step of DERIVE-FUSION-A1, not a
proposal for the library.
-/

namespace CheckFusionA1
open CollapseFromObservation CollapseFromObservation.Decay
open scoped BigOperators

variable {I O F : Type} {W : I → Type}

local notation "Hist" => Ownership.History W F

/-- R2's candidate, retyped. -/
structure CC (g : Granularity W) (test : DomainTest) (b : Boundary W F)
    {m : ℕ} (x : Fin m → Ownership.History W F) (z : Ownership.History W F)
    (y : Family W F) : Prop where
  incoming : ∀ j, Complete g test (x j)
  occupied : 0 < y.count
  whole : ∀ k, Complete g test (y.daughter k)
  separated : ∀ i k, i ≠ k → b.apart (y.daughter i) (y.daughter k)
  step : b.successor z y

def CPF (ev : Event W O F) (g : Granularity W) (test : DomainTest) (b : Boundary W F) (T : ℝ)
    {m : ℕ} (x : Fin m → Ownership.History W F) (z : Ownership.History W F) (y : Family W F) :
    Prop :=
  CC g test b x z y ∧ ∃ o, ev.support T z o ∧ ev.output T z o = y

def one (p : Ownership.History W F) : Family W F := ⟨1, fun _ => p⟩

theorem one_separated (b : Boundary W F) (p : Ownership.History W F) :
    ∀ i k : Fin (one p).count, i ≠ k → b.apart ((one p).daughter i) ((one p).daughter k) := by
  intro i k hik
  exfalso
  apply hik
  apply Fin.ext
  have h1 := i.isLt
  have h2 := k.isLt
  change i.val < 1 at h1
  change k.val < 1 at h2
  omega

/-! ## C1. FU-1 reading-free: the conclusion follows from the output fields alone -/

theorem one_or_several_of_fields (b : Boundary W F) (y : Family W F) (occ : 0 < y.count)
    (sep : ∀ i k, i ≠ k → b.apart (y.daughter i) (y.daughter k)) :
    y.count = 1 ∨ (2 ≤ y.count ∧ ∀ i k, i ≠ k → b.apart (y.daughter i) (y.daughter k)) := by
  rcases Nat.lt_or_ge y.count 2 with h | h
  · exact Or.inl (by omega)
  · exact Or.inr ⟨h, sep⟩

/-- The library's `one_or_several` is an instance of C1. -/
theorem c1_library {ev : Event W O F} {g : Granularity W} {test : DomainTest} {b : Boundary W F}
    {T : ℝ} {z : Ownership.History W F} {y : Family W F} (h : CanProduce ev g test b T z y) :
    y.count = 1 ∨ (2 ≤ y.count ∧ ∀ i k, i ≠ k → b.apart (y.daughter i) (y.daughter k)) :=
  one_or_several_of_fields b y h.1.occupied h.1.separated

/-- FU-1 in R2's form is an instance of C1. -/
theorem c1_r2 {ev : Event W O F} {g : Granularity W} {test : DomainTest} {b : Boundary W F}
    {T : ℝ} {m : ℕ} {x : Fin m → Ownership.History W F} {z : Ownership.History W F}
    {y : Family W F} (h : CPF ev g test b T x z y) :
    y.count = 1 ∨ (2 ≤ y.count ∧ ∀ i k, i ≠ k → b.apart (y.daughter i) (y.daughter k)) :=
  one_or_several_of_fields b y h.1.occupied h.1.separated

/-! ## C2. FU-1R's `earlier` is equivalent to "every member passes `Complete`" -/

theorem earlier_iff_members (g : Granularity W) (test : DomainTest) {m : ℕ}
    (x : Fin m → Ownership.History W F) :
    (∀ j, ∃ (b' : Boundary W F) (z' : Ownership.History W F) (y' : Family W F)
        (k : Fin y'.count), Candidate g test b' z' y' ∧ x j = y'.daughter k) ↔
      ∀ j, Complete g test (x j) := by
  constructor
  · intro h j
    obtain ⟨b', z', y', k, hc, hx⟩ := h j
    rw [hx]
    exact hc.whole k
  · intro h j
    let bt : Boundary W F := ⟨fun _ _ => True, fun _ _ => True⟩
    exact ⟨bt, x j, one (x j), ⟨0, Nat.one_pos⟩,
      ⟨h j, Nat.one_pos, fun _ => h j, one_separated bt (x j), trivial⟩, rfl⟩

/-- The closure on the field `whole` alone (covers an earlier collision under R2 too). -/
theorem closure_of_whole (g : Granularity W) (test : DomainTest) {m : ℕ}
    (x : Fin m → Ownership.History W F)
    (earlier : ∀ j, ∃ (y : Family W F) (k : Fin y.count),
        (∀ k', Complete g test (y.daughter k')) ∧ x j = y.daughter k) :
    ∀ j, Complete g test (x j) := by
  intro j
  obtain ⟨y, k, hw, hx⟩ := earlier j
  rw [hx]
  exact hw k

theorem whole_of_collision_candidate (g : Granularity W) (test : DomainTest)
    {m' : ℕ} (x' : Fin m' → Ownership.History W F) (b' : Boundary W F)
    (z' : Ownership.History W F) (y' : Family W F) (h : CC g test b' x' z' y') :
    ∀ k', Complete g test (y'.daughter k') := h.whole

/-! ## C3. The dichotomy, the checker's own proof -/

theorem r1_needs_joint (ev : Event W O F) (g : Granularity W) (test : DomainTest)
    (b : Boundary W F) (T : ℝ) (z : Ownership.History W F) (P : O → ℝ)
    (sound : ∀ o, 0 < P o → ev.support T z o ∧ Candidate g test b z (ev.output T z o))
    (o : O) (ho : 0 < P o) : Complete g test z :=
  (sound o ho).2.1

theorem same_candidates (g : Granularity W) (test : DomainTest) (b : Boundary W F) {m : ℕ}
    (x : Fin m → Ownership.History W F) (z : Ownership.History W F)
    (hx : ∀ j, Complete g test (x j)) (hz : Complete g test z) (y : Family W F) :
    Candidate g test b z y ↔ CC g test b x z y :=
  ⟨fun h => ⟨hx, h.2, h.3, h.4, h.5⟩, fun h => ⟨hz, h.2, h.3, h.4, h.5⟩⟩

/-! ## C4. R2 has a consistent collapse at an input where R1 has none (general class) -/

noncomputable def passOn (S : Set (State W)) : Granularity W := by
  classical exact
  { values := fun _ => Set.univ
    unitSize := fun _ => 2
    positive := fun _ => two_pos
    cycles := fun _ _ => ∅
    readings := fun _ _ => []
    localReturn := fun s _ => if s ∈ S then 1 else 3
    jointReturn := fun s => if s ∈ S then 1 else 3 }

theorem complete_passOn (S : Set (State W)) (test : DomainTest) (z : Ownership.History W F) :
    Complete (passOn S) test z ↔ ∀ f, slice z f ∈ S := by
  classical
  constructor
  · intro h f
    by_contra hn
    have ht := (h f).2.2
    cases test with
    | perSpace =>
      have h0 := ht 0
      simp [passOn, hn] at h0
    | joint =>
      simp [Turns, Domain.DJoint, passOn, hn] at ht
  · intro h f
    refine ⟨fun i => ⟨Set.mem_univ _, fun J hJ => by simp [passOn] at hJ⟩,
      fun s r hr => by simp [passOn] at hr, ?_⟩
    cases test with
    | perSpace => intro a; simp [passOn, h f]
    | joint => simp [Turns, Domain.DJoint, passOn, h f]

/-- For every family x, carrier z and product p such that z's state at some frame is no state
of any member and no state of p at any frame: some granularity passes every member and p, fails
z; R2 has the one-particle candidate p; R1 has no candidate at z at all. -/
theorem r2_candidate_where_r1_none {m : ℕ} (test : DomainTest) (b : Boundary W F)
    (x : Fin m → Ownership.History W F) (z p : Ownership.History W F)
    (newz : ∃ f, (∀ j f', slice z f ≠ slice (x j) f') ∧ ∀ f', slice z f ≠ slice p f')
    (step : b.successor z (one p)) :
    ∃ g : Granularity W, (∀ j, Complete g test (x j)) ∧ Complete g test p ∧
      ¬ Complete g test z ∧ CC g test b x z (one p) ∧ ∀ y, ¬ Candidate g test b z y := by
  let S : Set (State W) := {s | (∃ j f', slice (x j) f' = s) ∨ ∃ f', slice p f' = s}
  have hx : ∀ j, Complete (passOn S) test (x j) := fun j =>
    (complete_passOn S test (x j)).mpr fun f => Or.inl ⟨j, f, rfl⟩
  have hp : Complete (passOn S) test p :=
    (complete_passOn S test p).mpr fun f => Or.inr ⟨f, rfl⟩
  have hz : ¬ Complete (passOn S) test z := by
    rw [complete_passOn]
    obtain ⟨f, h1, h2⟩ := newz
    intro h
    rcases h f with ⟨j, f', e⟩ | ⟨f', e⟩
    · exact h1 j f' e.symm
    · exact h2 f' e.symm
  exact ⟨passOn S, hx, hp, hz, ⟨hx, Nat.one_pos, fun _ => hp, one_separated b p, step⟩,
    fun y hy => hz hy.1⟩

/-- The same class with an event and odds: R2 with SOUND and odds that add to one holds at
an input whose joint fails, where no odds meet R1's SOUND with an option of positive odds. -/
theorem r2_occurs_where_r1_cannot {m : ℕ} (test : DomainTest) (b : Boundary W F) (T : ℝ)
    (x : Fin m → Ownership.History W F) (z p : Ownership.History W F)
    (newz : ∃ f, (∀ j f', slice z f ≠ slice (x j) f') ∧ ∀ f', slice z f ≠ slice p f')
    (step : b.successor z (one p)) :
    ∃ (g : Granularity W) (ev : Event W Unit F) (P : Unit → ℝ),
      (∀ j, Complete g test (x j)) ∧ ¬ Complete g test z ∧
      (∀ o, 0 < P o → ev.support T z o ∧ CC g test b x z (ev.output T z o)) ∧
      (∑ o, P o = 1) ∧ CPF ev g test b T x z (one p) ∧
      ¬ ∃ P' : Unit → ℝ,
        (∀ o, 0 < P' o → ev.support T z o ∧ Candidate g test b z (ev.output T z o)) ∧
        ∃ o, 0 < P' o := by
  obtain ⟨g, hx, _, hz, hc, _⟩ := r2_candidate_where_r1_none test b x z p newz step
  refine ⟨g, emit (fun _ => one p) (fun _ _ _ => True), fun _ => 1, hx, hz,
    fun o _ => ⟨trivial, hc⟩, by simp, ⟨hc, (), trivial, rfl⟩, ?_⟩
  rintro ⟨P', sound, o, ho⟩
  exact hz (sound o ho).2.1

/-- Fusion: with two or more incoming particles, an outcome of one particle that holds content
of every incoming particle is a fusion. -/
def Fus {J K : Type*} (σ : J → K → Prop) : Prop := ∃ k j j', j ≠ j' ∧ σ j k ∧ σ j' k
def Sep {J K : Type*} (σ : J → K → Prop) : Prop := Fus (fun k j => σ j k)

theorem one_product_is_fusion {m : ℕ} (hm : 2 ≤ m) (σ : Fin m → Fin 1 → Prop)
    (left : ∀ j, ∃ k, σ j k) : Fus σ := by
  have e : ∀ k : Fin 1, k = 0 := fun k => Fin.ext (by have := k.isLt; omega)
  obtain ⟨k0, h0⟩ := left ⟨0, by omega⟩
  obtain ⟨k1, h1⟩ := left ⟨1, by omega⟩
  refine ⟨0, ⟨0, by omega⟩, ⟨1, by omega⟩, by simp [Fin.ext_iff], ?_, ?_⟩
  · rw [← e k0]; exact h0
  · rw [← e k1]; exact h1

/-! ## C5. `collision_output`'s first conclusion is not carried by FU-1 and `whole` -/

/-- Under R2's hypothesis the first conclusion of `collision_output` fails on the class of C4. -/
theorem r2_hyp_without_joint {m : ℕ} (test : DomainTest) (b : Boundary W F) (T : ℝ)
    (x : Fin m → Ownership.History W F) (z p : Ownership.History W F)
    (newz : ∃ f, (∀ j f', slice z f ≠ slice (x j) f') ∧ ∀ f', slice z f ≠ slice p f')
    (step : b.successor z (one p)) :
    ∃ (g : Granularity W) (ev : Event W Unit F),
      CPF ev g test b T x z (one p) ∧ ¬ Complete g test z := by
  obtain ⟨g, ev, _, _, hz, _, _, hcpf, _⟩ := r2_occurs_where_r1_cannot test b T x z p newz step
  exact ⟨g, ev, hcpf, hz⟩

/-- It is carried by FU-1R's second clause (the contrapositive of C3's `r1_needs_joint`). -/
theorem first_conclusion_from_fu1r_ii (ev : Event W O F) (g : Granularity W)
    (test : DomainTest) (b : Boundary W F) (T : ℝ) (z : Ownership.History W F) (y : Family W F)
    (fu1r_ii : ¬ Complete g test z → ¬ ∃ P : O → ℝ,
        (∀ o, 0 < P o → ev.support T z o ∧ Candidate g test b z (ev.output T z o)) ∧
        ∃ o, 0 < P o)
    (h : CanProduce ev g test b T z y) : Complete g test z := by
  classical
  by_contra hz
  obtain ⟨hc, o, hs, hy⟩ := h
  apply fu1r_ii hz
  refine ⟨fun o' => if o' = o then 1 else 0, fun o' ho' => ?_, o, by simp⟩
  have : o' = o := by
    by_contra hne
    simp [hne] at ho'
  subst this
  exact ⟨hs, hy ▸ hc⟩

/-! ## C6. The draft's `product_survival` carries JOINT-COMPLETE unnamed, like `fusion_share` -/

theorem product_survival_forces_joint (collision : Event W O F) (g : Granularity W)
    (test : DomainTest) (boundary : Boundary W F) (t : ℝ) (z : Ownership.History W F)
    (P : O → ℝ) {o : O} (pos : 0 < P o)
    (sound : ∀ i, 0 < P i → collision.support t z i ∧
      Candidate g test boundary z (collision.output t z i)) :
    Complete g test z :=
  (sound o pos).2.incoming

/-- Its conclusion `Complete g test parent` holds on R2's `sound` (weaker), so a re-based
`product_survival` loses nothing. -/
theorem product_complete_r2 (collision : Event W O F) (g : Granularity W)
    (test : DomainTest) (boundary : Boundary W F) (t : ℝ) {m : ℕ}
    (x : Fin m → Ownership.History W F) (z : Ownership.History W F)
    (P : O → ℝ) {o : O} (pos : 0 < P o)
    (sound : ∀ i, 0 < P i → collision.support t z i ∧
      CC g test boundary x z (collision.output t z i))
    (d : Fin (collision.count o)) :
    Complete g test ((collision.output t z o).daughter d) :=
  (sound o pos).2.whole d

theorem sound_r2_of_sound_r1 (collision : Event W O F) (g : Granularity W)
    (test : DomainTest) (boundary : Boundary W F) (t : ℝ) {m : ℕ}
    (x : Fin m → Ownership.History W F) (z : Ownership.History W F) (P : O → ℝ)
    (hx : ∀ j, Complete g test (x j))
    (sound : ∀ i, 0 < P i → collision.support t z i ∧
      Candidate g test boundary z (collision.output t z i)) :
    ∀ i, 0 < P i → collision.support t z i ∧
      CC g test boundary x z (collision.output t z i) := fun i hi =>
  ⟨(sound i hi).1, ⟨hx, (sound i hi).2.2, (sound i hi).2.3, (sound i hi).2.4, (sound i hi).2.5⟩⟩

/-! ## C7. `fusion_share` re-based on R2 with its full drafted form (bounds and `requireSep`),
and the draft's R1 form recovered from it (not weaker) -/

def oc {Ω : Type*} [Fintype Ω] (A : Ω → Prop) [DecidablePred A] (P : Ω → ℝ) : ℝ :=
  ∑ o, if A o then P o else 0

theorem oc_bounds {Ω : Type*} [Fintype Ω] (A : Ω → Prop) [DecidablePred A] (P : Ω → ℝ)
    (nn : ∀ o, 0 ≤ P o) (total : ∑ o, P o = 1) : 0 ≤ oc A P ∧ oc A P ≤ 1 := by
  unfold oc
  refine ⟨Finset.sum_nonneg fun o _ => ?_, ?_⟩
  · by_cases h : A o <;> simp [h, nn o]
  · rw [← total]
    exact Finset.sum_le_sum fun o _ => by by_cases h : A o <;> simp [h, nn o]

theorem oc_pos_iff {Ω : Type*} [Fintype Ω] (A R : Ω → Prop) [DecidablePred A] (P : Ω → ℝ)
    (nn : ∀ o, 0 ≤ P o) (sound : ∀ o, 0 < P o → R o) :
    0 < oc A P ↔ ∃ o, 0 < P o ∧ A o ∧ R o := by
  unfold oc
  rw [Finset.sum_pos_iff_of_nonneg (fun o _ => by by_cases h : A o <;> simp [h, nn o])]
  constructor
  · rintro ⟨o, -, hp⟩
    by_cases h : A o
    · simp only [h, ite_true] at hp
      exact ⟨o, hp, h, sound o hp⟩
    · simp [h] at hp
  · rintro ⟨o, hp, ha, -⟩
    exact ⟨o, Finset.mem_univ _, by simpa [ha] using hp⟩

section
attribute [local instance] Classical.propDecidable

theorem fusion_share_r2 [Fintype O] (ev : Event W O F) (g : Granularity W) (test : DomainTest)
    (b : Boundary W F) (t : ℝ) {m : ℕ} (x : Fin m → Ownership.History W F)
    (z : Ownership.History W F)
    (σ : (o : O) → Fin m → Fin (ev.count o) → Prop) (requireSep : Bool) (P : O → ℝ)
    (nn : ∀ o, 0 ≤ P o) (total : ∑ o, P o = 1)
    (sound : ∀ o, 0 < P o → ev.support t z o ∧ CC g test b x z (ev.output t z o)) :
    (0 ≤ oc (fun o => Fus (σ o) ∧ (requireSep = true → Sep (σ o))) P ∧
      oc (fun o => Fus (σ o) ∧ (requireSep = true → Sep (σ o))) P ≤ 1) ∧
    (0 < oc (fun o => Fus (σ o) ∧ (requireSep = true → Sep (σ o))) P ↔
      ∃ o, 0 < P o ∧ (Fus (σ o) ∧ (requireSep = true → Sep (σ o))) ∧
        CPF ev g test b t x z (ev.output t z o)) :=
  ⟨oc_bounds _ P nn total, oc_pos_iff _ _ P nn fun o hp =>
    ⟨(sound o hp).2, o, (sound o hp).1, rfl⟩⟩

/-- The draft's R1 `fusion_share` conclusion, from `fusion_share_r2`, the forced joint
completeness and C3. -/
theorem draft_fusion_share_from_r2 [Fintype O] (ev : Event W O F) (g : Granularity W)
    (test : DomainTest) (b : Boundary W F) (t : ℝ) {m : ℕ}
    (x : Fin (m+1) → {z : Ownership.History W F // Complete g test z})
    (joint : (Fin (m+1) → {z : Ownership.History W F // Complete g test z}) →
      Ownership.History W F)
    (σ : (o : O) → Fin (m+1) → Fin (ev.count o) → Prop) (requireSep : Bool) (P : O → ℝ)
    (nn : ∀ o, 0 ≤ P o) (total : ∑ o, P o = 1)
    (sound : ∀ o, 0 < P o → ev.support t (joint x) o ∧
      Candidate g test b (joint x) (ev.output t (joint x) o)) :
    (0 ≤ oc (fun o => Fus (σ o) ∧ (requireSep = true → Sep (σ o))) P ∧
      oc (fun o => Fus (σ o) ∧ (requireSep = true → Sep (σ o))) P ≤ 1) ∧
    (0 < oc (fun o => Fus (σ o) ∧ (requireSep = true → Sep (σ o))) P ↔
      ∃ o, 0 < P o ∧ (Fus (σ o) ∧ (requireSep = true → Sep (σ o))) ∧
        CanProduce ev g test b t (joint x) (ev.output t (joint x) o)) := by
  have hx : ∀ j, Complete g test (x j).1 := fun j => (x j).2
  have pos : ∃ o, 0 < P o := by
    by_contra h
    have h' : ∀ o, P o ≤ 0 := fun o => le_of_not_gt fun hp => h ⟨o, hp⟩
    have : ∑ o, P o ≤ 0 := Finset.sum_nonpos fun o _ => h' o
    linarith
  obtain ⟨o0, ho0⟩ := pos
  have hz : Complete g test (joint x) := r1_needs_joint ev g test b t (joint x) P sound o0 ho0
  have r2 := fusion_share_r2 ev g test b t (fun j => (x j).1) (joint x) σ requireSep P nn total
    (sound_r2_of_sound_r1 ev g test b t (fun j => (x j).1) (joint x) P hx sound)
  refine ⟨r2.1, r2.2.trans ?_⟩
  constructor
  · rintro ⟨o, hp, ha, hc, e⟩
    exact ⟨o, hp, ha, (same_candidates g test b (fun j => (x j).1) (joint x) hx hz _).mpr hc, e⟩
  · rintro ⟨o, hp, ha, hc, e⟩
    exact ⟨o, hp, ha, (same_candidates g test b (fun j => (x j).1) (joint x) hx hz _).mp hc, e⟩
end

/-! ## C8. The counterexample's class hypothesis is met (a satisfiability check of `new`;
a check step only, not a toy calculation for the document) -/

example (m : ℕ) :
    ∃ f, ∀ (j : Fin m) f',
      slice (fun (_ : Unit) (_ : Unit) => true) f ≠
        slice ((fun (_ : Fin m) (_ : Unit) (_ : Unit) => false) j) f' := by
  refine ⟨(), fun j f' h => ?_⟩
  have := congrFun h ()
  simp [slice] at this

end CheckFusionA1

#print axioms CheckFusionA1.one_or_several_of_fields
#print axioms CheckFusionA1.c1_library
#print axioms CheckFusionA1.c1_r2
#print axioms CheckFusionA1.earlier_iff_members
#print axioms CheckFusionA1.closure_of_whole
#print axioms CheckFusionA1.r1_needs_joint
#print axioms CheckFusionA1.same_candidates
#print axioms CheckFusionA1.complete_passOn
#print axioms CheckFusionA1.r2_candidate_where_r1_none
#print axioms CheckFusionA1.r2_occurs_where_r1_cannot
#print axioms CheckFusionA1.one_product_is_fusion
#print axioms CheckFusionA1.r2_hyp_without_joint
#print axioms CheckFusionA1.first_conclusion_from_fu1r_ii
#print axioms CheckFusionA1.product_survival_forces_joint
#print axioms CheckFusionA1.product_complete_r2
#print axioms CheckFusionA1.sound_r2_of_sound_r1
#print axioms CheckFusionA1.oc_pos_iff
#print axioms CheckFusionA1.fusion_share_r2
#print axioms CheckFusionA1.draft_fusion_share_from_r2
