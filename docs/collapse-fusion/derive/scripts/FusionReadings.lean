import CollapseFromObservation.Decay

/-!
# DERIVE-FUSION-A1, scratch checks (not a library file; nothing here is published)

The two readings of a fusion event's input (collapse-fusion SPEC 3.1):
* R1: the event acts on one registered history `z`, and `Candidate` asks `Complete g test z`.
* R2: the incoming account is a family `x : Fin m → History`, each member `Complete`; the event
  still acts on one registered history `z` (the Collapse object's one carrier, one label).

Checked here, in the general case (every `m`, every family, every event, every granularity,
every boundary, every test):
1. FU-1 in its R2 form, and its test (a family of one gives decay's `CanProduce`).
2. Closure: every member of a family some candidate produced is `Complete` (R2's input condition
   is the output condition `whole` of the collapses that left the members).
3. R1 with SOUND and OCCURS forces `Complete z`.
4. The dichotomy: at an input whose members are complete, R1 is either impossible (joint not
   complete) or has exactly R2's candidates (joint complete).
5. Under R1, the unchanged all-in-one family passes `occupied`, `whole` and `separated`.
6. JOINT-COMPLETE is not carried by the definitions: for every family and registered history
   whose state at some frame is no member's state at any frame, some granularity passes every
   member and fails the joint; and conversely.
7. FU-2 in a reading-free form (any predicate `R` of the options), with the draft's form and R2's
   form as instances.
-/

namespace DeriveFusionA1
open CollapseFromObservation CollapseFromObservation.Decay
open scoped BigOperators

variable {I O F : Type} {W : I → Type}

/-! ## 1. FU-1, R2 -/

/-- R2's candidate. The incoming account is the family `x`; the event acts on the one
registered history `z`; `step` compares `z` with the outgoing family, as in `Candidate`. -/
structure CollisionCandidate (g : Granularity W) (test : DomainTest) (b : Boundary W F)
    {m : ℕ} (x : Fin m → Ownership.History W F) (z : Ownership.History W F)
    (y : Family W F) : Prop where
  incoming : ∀ j, Complete g test (x j)
  occupied : 0 < y.count
  whole : ∀ k, Complete g test (y.daughter k)
  separated : ∀ i k, i ≠ k → b.apart (y.daughter i) (y.daughter k)
  step : b.successor z y

def CanProduceFrom (ev : Event W O F) (g : Granularity W) (test : DomainTest)
    (b : Boundary W F) (T : ℝ) {m : ℕ} (x : Fin m → Ownership.History W F)
    (z : Ownership.History W F) (y : Family W F) : Prop :=
  CollisionCandidate g test b x z y ∧ ∃ o, ev.support T z o ∧ ev.output T z o = y

/-- FU-1 `one_or_several_of_collision` (R2). -/
theorem one_or_several_of_collision {ev : Event W O F} {g : Granularity W} {test : DomainTest}
    {b : Boundary W F} {T : ℝ} {m : ℕ} {x : Fin m → Ownership.History W F}
    {z : Ownership.History W F} {y : Family W F}
    (h : CanProduceFrom ev g test b T x z y) :
    y.count = 1 ∨ (2 ≤ y.count ∧ ∀ i k, i ≠ k → b.apart (y.daughter i) (y.daughter k)) := by
  have hp := h.1.occupied
  exact (show y.count = 1 ∨ 2 ≤ y.count by omega).imp id (fun h₂ => ⟨h₂, h.1.separated⟩)

/-- FU-1's test: with one member, R2's `CanProduceFrom` is decay's `CanProduce`. -/
theorem canProduceFrom_one_iff (ev : Event W O F) (g : Granularity W) (test : DomainTest)
    (b : Boundary W F) (T : ℝ) (z : Ownership.History W F) (y : Family W F) :
    CanProduceFrom ev g test b T (fun _ : Fin 1 => z) z y ↔ CanProduce ev g test b T z y := by
  constructor
  · rintro ⟨⟨hin, ho, hw, hs, hst⟩, e⟩
    exact ⟨⟨hin 0, ho, hw, hs, hst⟩, e⟩
  · rintro ⟨⟨hin, ho, hw, hs, hst⟩, e⟩
    exact ⟨⟨fun _ => hin, ho, hw, hs, hst⟩, e⟩

/-- `one_or_several` is the instance m = 1 of FU-1. -/
example {ev : Event W O F} {g : Granularity W} {test : DomainTest} {b : Boundary W F} {T : ℝ}
    {z : Ownership.History W F} {y : Family W F} (h : CanProduce ev g test b T z y) :
    y.count = 1 ∨ (2 ≤ y.count ∧ ∀ i k, i ≠ k → b.apart (y.daughter i) (y.daughter k)) :=
  one_or_several_of_collision ((canProduceFrom_one_iff ev g test b T z y).mpr h)

/-! ## 2. Closure: R2's input condition is the earlier collapses' `whole` -/

theorem incoming_complete_of_produced (g : Granularity W) (test : DomainTest) {m : ℕ}
    {x : Fin m → Ownership.History W F}
    (earlier : ∀ j, ∃ (b : Boundary W F) (z : Ownership.History W F) (y : Family W F)
        (k : Fin y.count), Candidate g test b z y ∧ x j = y.daughter k) :
    ∀ j, Complete g test (x j) := by
  intro j
  obtain ⟨b, z, y, k, hc, hx⟩ := earlier j
  exact hx ▸ hc.whole k

/-! ## 3, 4. R1 needs the joint complete; otherwise it has R2's candidates -/

theorem r1_forces_joint_complete (ev : Event W O F) (g : Granularity W) (test : DomainTest)
    (b : Boundary W F) (T : ℝ) (z : Ownership.History W F) (P : O → ℝ)
    (sound : ∀ o, 0 < P o → ev.support T z o ∧ Candidate g test b z (ev.output T z o))
    (occurs : ∃ o, 0 < P o) : Complete g test z := by
  obtain ⟨o, ho⟩ := occurs
  exact (sound o ho).2.incoming

theorem readings_agree (g : Granularity W) (test : DomainTest) (b : Boundary W F) {m : ℕ}
    (x : Fin m → Ownership.History W F) (z : Ownership.History W F)
    (hx : ∀ j, Complete g test (x j)) (hz : Complete g test z) (y : Family W F) :
    Candidate g test b z y ↔ CollisionCandidate g test b x z y := by
  constructor
  · rintro ⟨_, ho, hw, hs, hst⟩
    exact ⟨hx, ho, hw, hs, hst⟩
  · rintro ⟨_, ho, hw, hs, hst⟩
    exact ⟨hz, ho, hw, hs, hst⟩

/-- The dichotomy at every input whose members are complete (every input the earlier
collapses left, by `incoming_complete_of_produced`). -/
theorem r1_fails_or_agrees (ev : Event W O F) (g : Granularity W) (test : DomainTest)
    (b : Boundary W F) (T : ℝ) {m : ℕ} (x : Fin m → Ownership.History W F)
    (z : Ownership.History W F) (hx : ∀ j, Complete g test (x j)) :
    (¬ Complete g test z → ¬ ∃ P : O → ℝ,
        (∀ o, 0 < P o → ev.support T z o ∧ Candidate g test b z (ev.output T z o)) ∧
        ∃ o, 0 < P o) ∧
    (Complete g test z → ∀ y, Candidate g test b z y ↔ CollisionCandidate g test b x z y) :=
  ⟨fun hz ⟨P, sound, occurs⟩ => hz (r1_forces_joint_complete ev g test b T z P sound occurs),
    fun hz y => readings_agree g test b x z hx hz y⟩

/-! ## 5. Under R1 the unchanged all-in-one family passes Granularity's tests -/

def single (z : Ownership.History W F) : Family W F := ⟨1, fun _ => z⟩

theorem single_passes (g : Granularity W) (test : DomainTest) (b : Boundary W F)
    (z : Ownership.History W F) (hz : Complete g test z) :
    0 < (single z).count ∧ (∀ k, Complete g test ((single z).daughter k)) ∧
      ∀ i k, i ≠ k → b.apart ((single z).daughter i) ((single z).daughter k) := by
  refine ⟨Nat.one_pos, fun _ => hz, fun i k hik => ?_⟩
  exact (hik (Fin.ext (by have := i.isLt; have := k.isLt; simp [single] at *; omega))).elim

/-- So under R1 (SOUND, OCCURS), `single z` meets every field of `Candidate g test b z` but `step`. -/
theorem r1_single_candidate_iff_step (ev : Event W O F) (g : Granularity W) (test : DomainTest)
    (b : Boundary W F) (T : ℝ) (z : Ownership.History W F) (P : O → ℝ)
    (sound : ∀ o, 0 < P o → ev.support T z o ∧ Candidate g test b z (ev.output T z o))
    (occurs : ∃ o, 0 < P o) :
    Candidate g test b z (single z) ↔ b.successor z (single z) := by
  have hz := r1_forces_joint_complete ev g test b T z P sound occurs
  obtain ⟨h1, h2, h3⟩ := single_passes g test b z hz
  exact ⟨fun h => h.step, fun h => ⟨hz, h1, h2, h3, h⟩⟩

/-! ## 6. JOINT-COMPLETE is not carried by the definitions (general counterexample) -/

/-- A granularity that admits every value, has no registered cycles and no readings, and whose
returns are 1 exactly on the states in `S`. A member of the interface's class (like the
library's `emit`): it supplies witnesses for non-implications and prescribes no physical event. -/
noncomputable def onlyOn (S : Set (State W)) : Granularity W := by
  classical exact
  { values := fun _ => Set.univ
    unitSize := fun _ => 1
    positive := fun _ => one_pos
    cycles := fun _ _ => ∅
    readings := fun _ _ => []
    localReturn := fun s _ => if s ∈ S then 1 else 0
    jointReturn := fun s => if s ∈ S then 1 else 0 }

theorem complete_onlyOn_iff (S : Set (State W)) (test : DomainTest)
    (z : Ownership.History W F) :
    Complete (onlyOn S) test z ↔ ∀ f, slice z f ∈ S := by
  classical
  constructor
  · intro h f
    have ht := (h f).2.2
    by_contra hn
    cases test with
    | perSpace =>
      have := ht 0
      simp [onlyOn, hn] at this
    | joint =>
      simp [Turns, Domain.DJoint, onlyOn, hn] at ht
  · intro h f
    refine ⟨fun i => ⟨Set.mem_univ _, fun J hJ => by simp [onlyOn] at hJ⟩,
      fun s r hr => by simp [onlyOn] at hr, ?_⟩
    cases test with
    | perSpace => intro a; simp [onlyOn, h f]
    | joint => simp [Turns, Domain.DJoint, onlyOn, h f]

/-- Every member complete does not give the joint complete: for every family `x` and registered
history `z` whose state at some frame is no member's state at any frame. -/
theorem members_not_joint {m : ℕ} (test : DomainTest) (x : Fin m → Ownership.History W F)
    (z : Ownership.History W F) (new : ∃ f, ∀ j f', slice z f ≠ slice (x j) f') :
    ∃ g : Granularity W, (∀ j, Complete g test (x j)) ∧ ¬ Complete g test z := by
  refine ⟨onlyOn {s | ∃ j f', slice (x j) f' = s}, fun j => ?_, ?_⟩
  · exact (complete_onlyOn_iff _ test _).mpr fun f => ⟨j, f, rfl⟩
  · rw [complete_onlyOn_iff]
    obtain ⟨f, hf⟩ := new
    intro h
    obtain ⟨j, f', e⟩ := h f
    exact hf j f' e.symm

/-- The joint complete does not give every member complete: for every family with a member whose
state at some frame is no state of `z` at any frame. -/
theorem joint_not_members {m : ℕ} (test : DomainTest) (x : Fin m → Ownership.History W F)
    (z : Ownership.History W F) (new : ∃ j f, ∀ f', slice (x j) f ≠ slice z f') :
    ∃ g : Granularity W, Complete g test z ∧ ¬ ∀ j, Complete g test (x j) := by
  refine ⟨onlyOn {s | ∃ f', slice z f' = s}, (complete_onlyOn_iff _ test _).mpr
    fun f => ⟨f, rfl⟩, ?_⟩
  obtain ⟨j, f, hf⟩ := new
  intro h
  obtain ⟨f', e⟩ := (complete_onlyOn_iff _ test _).mp (h j) f
  exact hf f' e.symm

/-! ## 7. FU-2 in a reading-free form -/

def outcomeChance {Ω : Type*} [Fintype Ω] (A : Ω → Prop) [DecidablePred A] (P : Ω → ℝ) : ℝ :=
  ∑ o, if A o then P o else 0

theorem outcome_chance_positive_iff_of {Ω : Type*} [Fintype Ω] (A R : Ω → Prop)
    [DecidablePred A] (P : Ω → ℝ) (nn : ∀ o, 0 ≤ P o) (sound : ∀ o, 0 < P o → R o) :
    0 < outcomeChance A P ↔ ∃ o, 0 < P o ∧ A o ∧ R o := by
  unfold outcomeChance
  rw [Finset.sum_pos_iff_of_nonneg (fun i _ => by split <;> simp [nn])]
  constructor
  · rintro ⟨o, _, hp⟩
    split at hp
    · exact ⟨o, hp, ‹A o›, sound o hp⟩
    · exact (lt_irrefl _ hp).elim
  · rintro ⟨o, hp, ha, _⟩
    exact ⟨o, Finset.mem_univ _, by simpa [ha] using hp⟩

/-- The draft's FU-2 (decay and R1 at a history z) as an instance. -/
example [Fintype O] (ev : Event W O F) (g : Granularity W) (test : DomainTest)
    (b : Boundary W F) (t : ℝ) (z : Ownership.History W F)
    (A : O → Prop) [DecidablePred A] (P : O → ℝ) (nn : ∀ o, 0 ≤ P o)
    (sound : ∀ o, 0 < P o → ev.support t z o ∧ Candidate g test b z (ev.output t z o)) :
    0 < outcomeChance A P ↔ ∃ o, 0 < P o ∧ A o ∧
      CanProduce ev g test b t z (ev.output t z o) :=
  outcome_chance_positive_iff_of A _ P nn fun o hp =>
    ⟨(sound o hp).2, o, (sound o hp).1, rfl⟩

/-- R2's FU-2 as an instance. -/
example [Fintype O] (ev : Event W O F) (g : Granularity W) (test : DomainTest)
    (b : Boundary W F) (t : ℝ) {m : ℕ} (x : Fin m → Ownership.History W F)
    (z : Ownership.History W F)
    (A : O → Prop) [DecidablePred A] (P : O → ℝ) (nn : ∀ o, 0 ≤ P o)
    (sound : ∀ o, 0 < P o → ev.support t z o ∧
      CollisionCandidate g test b x z (ev.output t z o)) :
    0 < outcomeChance A P ↔ ∃ o, 0 < P o ∧ A o ∧
      CanProduceFrom ev g test b t x z (ev.output t z o) :=
  outcome_chance_positive_iff_of A _ P nn fun o hp =>
    ⟨(sound o hp).2, o, (sound o hp).1, rfl⟩

/-! ## 8. The draft's R1 instance `fusion_share` needs the joint complete

Its hypotheses `nn`, `total` (the odds add to one) and `sound` at `joint x` give
`Complete g test (joint x)`: wherever the joint fails the test, they cannot all hold. -/

theorem positive_of_total {Ω : Type*} [Fintype Ω] (P : Ω → ℝ) (total : ∑ o, P o = 1) :
    ∃ o, 0 < P o := by
  by_contra h
  have h' : ∀ o, P o ≤ 0 := fun o => le_of_not_gt fun hp => h ⟨o, hp⟩
  have : ∑ o, P o ≤ 0 := Finset.sum_nonpos fun o _ => h' o
  linarith

theorem fusion_share_hypotheses_force_joint [Fintype O] (ev : Event W O F) (g : Granularity W)
    (test : DomainTest) (b : Boundary W F) (t : ℝ) {m : ℕ}
    (x : Fin (m + 1) → {z : Ownership.History W F // Complete g test z})
    (joint : (Fin (m + 1) → {z : Ownership.History W F // Complete g test z}) →
      Ownership.History W F)
    (P : O → ℝ) (total : ∑ o, P o = 1)
    (sound : ∀ o, 0 < P o → ev.support t (joint x) o ∧
      Candidate g test b (joint x) (ev.output t (joint x) o)) :
    Complete g test (joint x) :=
  r1_forces_joint_complete ev g test b t (joint x) P sound (positive_of_total P total)

/-! ## 9. Card FU-1R as proposed for the freeze: closure and dichotomy in one statement -/

theorem collision_readings (ev : Event W O F) (g : Granularity W) (test : DomainTest)
    (b : Boundary W F) (T : ℝ) {m : ℕ} (x : Fin m → Ownership.History W F)
    (z : Ownership.History W F)
    (earlier : ∀ j, ∃ (b' : Boundary W F) (z' : Ownership.History W F) (y' : Family W F)
        (k : Fin y'.count), Candidate g test b' z' y' ∧ x j = y'.daughter k) :
    (∀ j, Complete g test (x j)) ∧
    (¬ Complete g test z → ¬ ∃ P : O → ℝ,
        (∀ o, 0 < P o → ev.support T z o ∧ Candidate g test b z (ev.output T z o)) ∧
        ∃ o, 0 < P o) ∧
    (Complete g test z → ∀ y, Candidate g test b z y ↔ CollisionCandidate g test b x z y) :=
  have hx := incoming_complete_of_produced g test earlier
  ⟨hx, (r1_fails_or_agrees ev g test b T x z hx).1, (r1_fails_or_agrees ev g test b T x z hx).2⟩

section
attribute [local instance] Classical.propDecidable

/-- The fusion options of SPEC 3.1: some outgoing particle holds content of two incoming ones. -/
def Fus {J K : Type*} (σ : J → K → Prop) : Prop := ∃ k j j', j ≠ j' ∧ σ j k ∧ σ j' k

/-- `fusion_share` re-based on R2: an instance of the reading-free FU-2. -/
example [Fintype O] (ev : Event W O F) (g : Granularity W) (test : DomainTest)
    (b : Boundary W F) (t : ℝ) {m : ℕ} (x : Fin m → Ownership.History W F)
    (z : Ownership.History W F) (σ : (o : O) → Fin m → Fin (ev.count o) → Prop)
    (P : O → ℝ) (nn : ∀ o, 0 ≤ P o)
    (sound : ∀ o, 0 < P o → ev.support t z o ∧
      CollisionCandidate g test b x z (ev.output t z o)) :
    (0 : ℝ) < outcomeChance (fun o => Fus (σ o)) P ↔ ∃ o, 0 < P o ∧ Fus (σ o) ∧
      CanProduceFrom ev g test b t x z (ev.output t z o) :=
  outcome_chance_positive_iff_of _ _ P nn fun o hp =>
    ⟨(sound o hp).2, o, (sound o hp).1, rfl⟩
end

end DeriveFusionA1

#print axioms DeriveFusionA1.one_or_several_of_collision
#print axioms DeriveFusionA1.canProduceFrom_one_iff
#print axioms DeriveFusionA1.incoming_complete_of_produced
#print axioms DeriveFusionA1.r1_forces_joint_complete
#print axioms DeriveFusionA1.readings_agree
#print axioms DeriveFusionA1.r1_fails_or_agrees
#print axioms DeriveFusionA1.single_passes
#print axioms DeriveFusionA1.r1_single_candidate_iff_step
#print axioms DeriveFusionA1.complete_onlyOn_iff
#print axioms DeriveFusionA1.members_not_joint
#print axioms DeriveFusionA1.joint_not_members
#print axioms DeriveFusionA1.outcome_chance_positive_iff_of
#print axioms DeriveFusionA1.positive_of_total
#print axioms DeriveFusionA1.fusion_share_hypotheses_force_joint
#print axioms DeriveFusionA1.collision_readings
