import CollapseFusion

/-!
# CHECK-DERIVE-FUSION-A1, part 2: the draft's `product_survival` re-based on R2 (scratch)

Imports the fusion draft as built by FIX-DRAFTS-3 (read only, through LEAN_PATH; the draft's
sha256 is 73a5508a…649e). C9: R2's `product_survival` has the draft's conclusion on a weaker
`sound`; C10: the draft's statement is an instance of it. Nothing here is published.
-/

namespace CheckFusionA1Draft
open Finset CollapseFromObservation Decay TotalsKept ConservationAxiom CollapseAxiom
open scoped BigOperators

variable {I O F : Type} {W : I → Type}

structure CC (g : Granularity W) (test : DomainTest) (b : Boundary W F)
    {m : ℕ} (x : Fin m → Ownership.History W F) (z : Ownership.History W F)
    (y : Family W F) : Prop where
  incoming : ∀ j, Complete g test (x j)
  occupied : 0 < y.count
  whole : ∀ k, Complete g test (y.daughter k)
  separated : ∀ i k, i ≠ k → b.apart (y.daughter i) (y.daughter k)
  step : b.successor z y

/-- C9. `product_survival` with R2's `sound` (the collision's candidate on the incoming family
x); the conclusion is the draft's, word for word. -/
theorem product_survival_r2 {m : ℕ} (collision : Event W O F) (g : Granularity W)
    (test : DomainTest) (boundary : Boundary W F) (t : ℝ) (z : Ownership.History W F)
    {m' : ℕ} (x : Fin m' → Ownership.History W F)
    (P : O → ℝ) {o : O} (pos : 0 < P o)
    (sound : ∀ i, 0 < P i → collision.support t z i ∧
      CC g test boundary x z (collision.output t z i))
    (σ : Fin m → Fin (collision.count o) → Prop) (d : Fin (collision.count o))
    (joined : ∃ j j', j ≠ j' ∧ σ j d ∧ σ j' d) {k n : ℕ → ℕ}
    (events : Ownership.History W F → (u : ℕ) → Event W (Fin (k u)) F)
    (passes : (t : ℕ) → Fin (k t) → Prop)
    (b : (t : ℕ) → Fin (k t) → ℂ) (B : (t : ℕ) → Fin (k t) → Fin (n t) → ℂ)
    (h : ℕ → ℝ → ℝ) {Occurs : (t : ℕ) → (Fin (k t) → ℂ) → (Fin (k t) → ℂ) → Prop}
    {C : (t : ℕ) → (Fin (k t) → ℝ) → Prop} (ax : ∀ t, Conservation (Occurs t) (C t))
    (occurs : ∀ t, RollsOccurAt (passes t) (Occurs t) (b t)) (merge : ∀ t, ChanceMerge (h t))
    (nn : ∀ t, ChanceNonneg (h t)) (certain : ∀ t, ChanceCertain (h t))
    (live : ∀ t, 0 < Defined.survivingAction (passes t) (B t))
    (support : ∀ t o, B t o ≠ 0 ↔ b t o ≠ 0) (S : ℕ → ℝ) (initial : S 0 = 1) :
    let parent := (collision.output t z o).daughter d
    let ev := events parent
    let p := fun t => splitChance (ev t) (Defined.odds (passes t) (B t) (h t))
    let bad := fun t => CollapseDecay.incompatible (ev t) (b t) (C t)
    let blocked := ∀ t o, passes t o → 2 ≤ (ev t).count o → bad t o
    (∀ t, S t - S (t+1) = p t * S t) →
    CollapseFusion.Fus σ ∧ Complete g test parent ∧
    (∀ n, S n = ∏ t ∈ range n, (1 - p t)) ∧ (blocked → ∀ n, S n = 1) ∧
    ((∀ t o, passes t o → ¬ bad t o → b t o ≠ 0) → ((∀ n, S n = 1) ↔ blocked)) := by
  intro parent ev p bad blocked loss
  obtain ⟨prod,stable⟩ := CollapseDecay.survival_product S p initial loss
  have suff (hb : blocked) := stable.mpr fun t =>
    CollapseDecay.stable_of_no_separating_option (ev t) (passes t) (b t) (B t) (h t) (C t)
      (ax t) (occurs t) (merge t) (nn t) (certain t) (live t) (support t) (hb t)
  exact ⟨⟨d,joined⟩, (sound o pos).2.whole d, prod, suff, fun occupy => ⟨fun hs t =>
    (CollapseDecay.stable_iff_no_separating_option (ev t) (passes t) (b t) (B t) (h t)
      (ax t) (occurs t) (merge t) (nn t) (certain t) (live t) (support t) (occupy t)).mp
      (stable.mp hs t), suff⟩⟩

/-- C10. The draft's `product_survival` hypotheses give C9's (with any family of complete
members; here the empty family, for which R2's input field is vacuous), so the draft's
statement follows from C9: re-basing weakens nothing. -/
theorem sound_r2_of_draft (collision : Event W O F) (g : Granularity W) (test : DomainTest)
    (boundary : Boundary W F) (t : ℝ) (z : Ownership.History W F) (P : O → ℝ)
    (sound : ∀ i, 0 < P i → collision.support t z i ∧
      Candidate g test boundary z (collision.output t z i)) :
    ∀ i, 0 < P i → collision.support t z i ∧
      CC g test boundary (fun j : Fin 0 => j.elim0) z (collision.output t z i) :=
  fun i hi => ⟨(sound i hi).1, ⟨fun j => j.elim0, (sound i hi).2.2, (sound i hi).2.3,
    (sound i hi).2.4, (sound i hi).2.5⟩⟩

/-- C10, closed: the draft's `product_survival`, exactly as drafted, from C9. -/
theorem draft_product_survival_from_r2 : type_of% @CollapseFusion.product_survival := by
  intro I O F W m collision g test boundary t z P o pos sound σ d joined k n events passes b B h
    Occurs C ax occurs merge nn certain live support S initial
  exact product_survival_r2 collision g test boundary t z (fun j : Fin 0 => j.elim0) P pos
    (sound_r2_of_draft collision g test boundary t z P sound) σ d joined events passes b B h
    ax occurs merge nn certain live support S initial

section
attribute [local instance] Classical.propDecidable

theorem pos_iff_rf {Ω : Type*} [Fintype Ω] (A R : Ω → Prop) [DecidablePred A] (P : Ω → ℝ)
    (nn : ∀ o, 0 ≤ P o) (sound : ∀ o, 0 < P o → R o) :
    0 < CollapseDecay.outcomeChance A P ↔ ∃ o, 0 < P o ∧ A o ∧ R o := by
  unfold CollapseDecay.outcomeChance
  rw [sum_pos_iff_of_nonneg (fun o _ => by by_cases h : A o <;> simp [h, nn o])]
  constructor
  · rintro ⟨o, -, hp⟩
    by_cases h : A o
    · simp only [h, ite_true] at hp
      exact ⟨o, hp, h, sound o hp⟩
    · simp [h] at hp
  · rintro ⟨o, hp, ha, -⟩
    exact ⟨o, mem_univ _, by simpa [ha] using hp⟩

/-- C11. `fusion_share` re-based on R2, in its full drafted form (bounds; `requireSep`), on the
draft's own `outcomeChance`, `Fus`, `Sep`. -/
theorem fusion_share_r2 [Fintype O] (ev : Event W O F) (g : Granularity W) (test : DomainTest)
    (b : Boundary W F) (t : ℝ) {m : ℕ} (x : Fin (m+1) → Ownership.History W F)
    (z : Ownership.History W F)
    (σ : (o : O) → Fin (m+1) → Fin (ev.count o) → Prop) (requireSep : Bool) (P : O → ℝ)
    (nn : ∀ o, 0 ≤ P o) (total : ∑ o, P o = 1)
    (sound : ∀ o, 0 < P o → ev.support t z o ∧ CC g test b x z (ev.output t z o)) :
    let A := fun o => CollapseFusion.Fus (σ o) ∧ (requireSep = true → CollapseFusion.Sep (σ o))
    (0 ≤ CollapseDecay.outcomeChance A P ∧ CollapseDecay.outcomeChance A P ≤ 1) ∧
    (0 < CollapseDecay.outcomeChance A P ↔ ∃ o, 0 < P o ∧ A o ∧
      (CC g test b x z (ev.output t z o) ∧ ∃ o', ev.support t z o' ∧
        ev.output t z o' = ev.output t z o)) :=
  ⟨CollapseFusion.outcome_chance_bounds _ P nn total,
    pos_iff_rf _ _ P nn fun o hp => ⟨(sound o hp).2, o, (sound o hp).1, rfl⟩⟩

/-- C12. The draft's `fusion_share`, exactly as drafted, from C11, the forced joint
completeness and the field-by-field agreement. -/
theorem draft_fusion_share_from_r2 : type_of% @CollapseFusion.fusion_share := by
  intro I O F W _ ev g test b t m x joint σ requireSep P nn total sound
  have hx : ∀ j, Complete g test (x j).1 := fun j => (x j).2
  have pos : ∃ o, 0 < P o := by
    by_contra hneg
    have h' : ∀ o, P o ≤ 0 := fun o => le_of_not_gt fun hp => hneg ⟨o, hp⟩
    have : ∑ o, P o ≤ 0 := sum_nonpos fun o _ => h' o
    linarith
  obtain ⟨o0, ho0⟩ := pos
  have hz : Complete g test (joint x) := (sound o0 ho0).2.incoming
  have r2 := fusion_share_r2 ev g test b t (fun j => (x j).1) (joint x) σ requireSep P nn total
    (fun o hp => ⟨(sound o hp).1, ⟨hx, (sound o hp).2.2, (sound o hp).2.3, (sound o hp).2.4,
      (sound o hp).2.5⟩⟩)
  refine ⟨r2.1, r2.2.trans ⟨?_, ?_⟩⟩
  · rintro ⟨o, hp, ha, hc, e⟩
    exact ⟨o, hp, ha, ⟨hz, hc.2, hc.3, hc.4, hc.5⟩, e⟩
  · rintro ⟨o, hp, ha, hc, e⟩
    exact ⟨o, hp, ha, ⟨hx, hc.2, hc.3, hc.4, hc.5⟩, e⟩
end

/-- C13. The draft's `collision_output`, exactly as drafted, from the cards that replace it:
its first conclusion from FU-1R's second clause (here its contrapositive, R1's SOUND with the
option produced), the others from FU-1 in its reading-free form and the field `whole`. -/
theorem draft_collision_output_from_cards : type_of% @CollapseFusion.collision_output := by
  intro I O F W m g test x joint ev boundary t y produced
  classical
  obtain ⟨hc, o, hs, hy⟩ := produced
  have hz : Complete g test (joint x) := by
    by_contra hz
    let P : O → ℝ := fun o' => if o' = o then 1 else 0
    have sound : ∀ o', 0 < P o' → ev.support t (joint x) o' ∧
        Candidate g test boundary (joint x) (ev.output t (joint x) o') := by
      intro o' ho'
      have e : o' = o := by
        by_contra hne
        simp [P, hne] at ho'
      subst e
      exact ⟨hs, hy ▸ hc⟩
    exact hz (sound o (by simp [P])).2.incoming
  have fu1 : y.count = 1 ∨ (2 ≤ y.count ∧ ∀ i j, i ≠ j →
      boundary.apart (y.daughter i) (y.daughter j)) := by
    rcases Nat.lt_or_ge y.count 2 with h | h
    · exact Or.inl (by have := hc.occupied; omega)
    · exact Or.inr ⟨h, hc.separated⟩
  exact ⟨hz, hc.whole, fu1, fun k f i J hJ => ((hc.whole k f).1 i).2 J hJ⟩

end CheckFusionA1Draft

#print axioms CheckFusionA1Draft.draft_collision_output_from_cards

#print axioms CheckFusionA1Draft.fusion_share_r2
#print axioms CheckFusionA1Draft.draft_fusion_share_from_r2
#print axioms CheckFusionA1Draft.product_survival_r2
#print axioms CheckFusionA1Draft.sound_r2_of_draft
#print axioms CheckFusionA1Draft.draft_product_survival_from_r2
