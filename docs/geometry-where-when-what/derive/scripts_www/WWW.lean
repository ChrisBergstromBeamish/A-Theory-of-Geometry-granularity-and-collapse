import CollapseFromObservation.Decay

/-!
# HOLD-DERIVE-G, scratch: R286 WWW (DERIVE-WWW, sections 4 and 5)

Scratch only (`lake env lean`), never built into the library. The definitions `GranularityOver`,
`DSpaceOver`, `TurnsOver`, `Whole`, `Parts`, `Inside`, `Between` are copied unchanged from the frozen
c3 of `TR\docs\object-geometry\derive\FreezeGeoDefs.lean` (section "c3 `WhereWhenWhat.Defs`,
corrected"), since that file is not a module of the root. `OneSupport` and `OwnHistories` are
DERIVE-APART's (`patterns_codex2\fix_derive_apart\DeriveApart.lean`, lines 99 and 102), here on
histories; `WithinOwnWhole` is its WITHIN-OWN read on wholes (`CheckApart.WithinOwnW`, line 475),
here on `Whole` in place of `Decay.Complete` (the two agree on the seven by `decay_complete_iff`).

Labels (rule 7): the definitions are the theory's own (DEFINITION, frozen). WITHIN-OWN is a
hypothesis carried in the statements (DERIVED in DERIVE-APART for each of the four candidates of
the separation comparison; the freeze statement there). ONE-SUPPORT is a hypothesis carried in the
statements (UNTRACED; GEO-X-11, Collapse ledger C59). Mathematics otherwise.
-/

namespace HoldDeriveG.WWW

open CollapseFromObservation.Decay (DomainTest Boundary State slice)
open CollapseFromObservation.Ownership (History)

variable {I Fr : Type} {W : I → Type}

/-- Copied unchanged from FreezeGeoDefs c3. -/
structure GranularityOver (W : I → Type) (A : Type) (Rd : A → Type) where
  values : (i : I) → Set (W i)
  unitSize : I → ℝ
  positive : ∀ i, 0 < unitSize i
  cycles : (i : I) → W i → Set ℝ
  readings : State W → (a : A) → List (Rd a)
  admitted : (a : A) → Rd a → Prop
  localReturn : State W → A → ℂ
  jointReturn : State W → ℂ

def DSpaceOver {A : Type} (u : A → ℂ) : Prop := ∀ a, u a = 1

def TurnsOver {A : Type} {Rd : A → Type} (g : GranularityOver W A Rd) (test : DomainTest)
    (x : State W) : Prop :=
  match test with
  | .perSpace => DSpaceOver (g.localReturn x)
  | .joint => CollapseFromObservation.Domain.DJoint (g.jointReturn x)

def Whole {A : Type} {Rd : A → Type} (g : GranularityOver W A Rd) (test : DomainTest)
    (z : History W Fr) : Prop :=
  ∀ f, (∀ i, z i f ∈ g.values i ∧
      ∀ J ∈ g.cycles i (z i f), CollapseFromObservation.WholeTurn (g.unitSize i) J) ∧
    (∀ a, ∀ r ∈ g.readings (slice z f) a, g.admitted a r) ∧ TurnsOver g test (slice z f)

def Parts [∀ i, AddCommMonoid (W i)] {K : Type} [Fintype K] (z : History W Fr)
    (zs : K → History W Fr) : Prop :=
  ∀ i f, z i f = ∑ k, zs k i f

def Inside [∀ i, AddCommMonoid (W i)] {K : Type} [Fintype K] {A : Type} {Rd : A → Type}
    (g : GranularityOver W A Rd) (test : DomainTest) (z : History W Fr) (zs : K → History W Fr)
    (k l : K) : Prop :=
  k ≠ l ∧ Parts z zs ∧ Whole g test z

def Between {A : Type} {Rd : A → Type} (g : GranularityOver W A Rd) (test : DomainTest)
    (b : Boundary W Fr) (y y' : History W Fr) : Prop :=
  Whole g test y ∧ Whole g test y' ∧ b.apart y y'

/-! DERIVE-APART's relations on a density map (its `dens`, c5's slot `density`, NOT FIXED). -/

variable {X : Type}

def OneSupport (dens : History W Fr → X → ℝ) (y y' : History W Fr) : Prop :=
  ∃ c : ℝ, 0 < c ∧ dens y' = fun e => c * dens y e

def OwnHistories (dens : History W Fr → X → ℝ) (y y' : History W Fr) : Prop :=
  ¬ OneSupport dens y y'

/-- WITHIN-OWN read on wholes (DERIVE-APART's freeze statement, on `Whole`). -/
def WithinOwnWhole {A : Type} {Rd : A → Type} (g : GranularityOver W A Rd) (test : DomainTest)
    (b : Boundary W Fr) (dens : History W Fr → X → ℝ) : Prop :=
  ∀ y y', Whole g test y → Whole g test y' → b.apart y y' → OwnHistories dens y y'

/-- **W1, the two relations together, exactly** (DERIVE-WWW 4.1). A decomposition's parts `k`, `l`
are both inside one particle and between particles exactly when the sum is a whole, both parts are
wholes, and they are apart. DERIVED (unfolding the definitions). -/
theorem inside_and_between_iff [∀ i, AddCommMonoid (W i)] {K : Type} [Fintype K] {A : Type}
    {Rd : A → Type} (g : GranularityOver W A Rd) (test : DomainTest) (b : Boundary W Fr)
    (z : History W Fr) (zs : K → History W Fr) (k l : K) :
    (Inside g test z zs k l ∧ Between g test b (zs k) (zs l)) ↔
      (k ≠ l ∧ Parts z zs ∧ Whole g test z ∧ Whole g test (zs k) ∧ Whole g test (zs l) ∧
        b.apart (zs k) (zs l)) := by
  unfold Inside Between
  tauto

/-- **W2, the definitions alone do not exclude each other** (DERIVE-WWW 4.2): for every frame type,
every set of attributes with any reading types, and every decomposition of every history into two
parts, there are Granularity data and a comparison under which the parts are inside one particle
and between particles at once. A mathematical member of the data type; it says nothing about the
theory's Granularity, which is NOT FIXED. DERIVED (mathematics). -/
theorem definitions_alone_do_not_exclude [∀ i, AddCommMonoid (W i)] {A : Type} {Rd : A → Type}
    (z : History W Fr) (zs : Fin 2 → History W Fr) (hz : Parts z zs) :
    ∃ (g : GranularityOver W A Rd) (b : Boundary W Fr),
      Inside g .perSpace z zs 0 1 ∧ Between g .perSpace b (zs 0) (zs 1) := by
  refine ⟨⟨fun _ => Set.univ, fun _ => 1, fun _ => one_pos, fun _ _ => ∅, fun _ _ => [],
    fun _ _ => True, fun _ _ => 1, fun _ => 1⟩, ⟨fun _ _ => True, fun _ _ => True⟩, ?_, ?_⟩
  · refine ⟨by decide, hz, fun f => ⟨fun i => ⟨Set.mem_univ _, fun J hJ => absurd hJ (by simp)⟩,
      fun a r hr => by simp at hr, fun a => rfl⟩⟩
  · refine ⟨fun f => ⟨fun i => ⟨Set.mem_univ _, fun J hJ => absurd hJ (by simp)⟩,
      fun a r hr => by simp at hr, fun a => rfl⟩,
      fun f => ⟨fun i => ⟨Set.mem_univ _, fun J hJ => absurd hJ (by simp)⟩,
      fun a r hr => by simp at hr, fun a => rfl⟩, trivial⟩

/-- **W3 (card R286), part 1: two wholes on one support are never between particles under
WITHIN-OWN.** ONE-LINE from the definitions. -/
theorem not_between_of_oneSupport {A : Type} {Rd : A → Type} (g : GranularityOver W A Rd)
    (test : DomainTest) (b : Boundary W Fr) (dens : History W Fr → X → ℝ)
    (hW : WithinOwnWhole g test b dens) {y y' : History W Fr} (h1 : OneSupport dens y y') :
    ¬ Between g test b y y' :=
  fun ⟨hy, hy', ha⟩ => hW y y' hy hy' ha h1

/-- ONE-SUPPORT in c1's form (each share's density is `c_k` times the whole's) gives `OneSupport`
between any two shares of positive weight. DERIVED (algebra). -/
theorem oneSupport_of_shares {K : Type} (dens : History W Fr → X → ℝ) (z : History W Fr)
    (zs : K → History W Fr) (c : K → ℝ) (hc : ∀ k, dens (zs k) = fun e => c k * dens z e)
    {k l : K} (hk : 0 < c k) (hl : 0 < c l) : OneSupport dens (zs k) (zs l) := by
  refine ⟨c l / c k, div_pos hl hk, ?_⟩
  funext e
  rw [hc l, hc k]
  field_simp

/-- **W3 (card R286): under WITHIN-OWN and ONE-SUPPORT on the two parts, Inside excludes Between.**
For every Granularity data over any set of attributes, either domain test, every comparison meeting
WITHIN-OWN on wholes, every density map, every whole and every decomposition whose parts `k`, `l`
have densities `c_k`, `c_l > 0` times the whole's: if the parts are inside one particle they are not
between particles. DERIVED on the two named hypotheses. -/
theorem inside_not_between_of_one_support [∀ i, AddCommMonoid (W i)] {K : Type} [Fintype K]
    {A : Type} {Rd : A → Type} (g : GranularityOver W A Rd) (test : DomainTest)
    (b : Boundary W Fr) (dens : History W Fr → X → ℝ) (hW : WithinOwnWhole g test b dens)
    (z : History W Fr) (zs : K → History W Fr) (c : K → ℝ)
    (hc : ∀ k, dens (zs k) = fun e => c k * dens z e) {k l : K} (hk : 0 < c k) (hl : 0 < c l)
    (_hin : Inside g test z zs k l) : ¬ Between g test b (zs k) (zs l) :=
  not_between_of_oneSupport g test b dens hW (oneSupport_of_shares dens z zs c hc hk hl)

end HoldDeriveG.WWW

#print axioms HoldDeriveG.WWW.inside_and_between_iff
#print axioms HoldDeriveG.WWW.definitions_alone_do_not_exclude
#print axioms HoldDeriveG.WWW.inside_not_between_of_one_support
