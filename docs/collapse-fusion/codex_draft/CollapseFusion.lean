-- Drafts.CollapseDecay: the corrected decay draft (CHECK-DRAFT-COLLAPSE-DECAY C1 to C11), with
-- D-2 for any set A placed in it (CHECK-DRAFT-COLLAPSE-FUSION D10),
-- theory_repo\docs\collapse-decay\codex_draft\CollapseDecay.lean, sha256 3a4a6704…741e.
import Drafts.CollapseDecay
import PureMath.MomCore
import Mathlib.Data.Fintype.Pigeonhole

/-!
# Fusion

HINT (RL-502): "Not quite. Let's discuss what a collision is. 1. The wave functions overlap 2. The collapse happens. 3. The particles move. I think a collision would generally refer to all three steps above, and the collapse is only one of the steps."

Requires the settled odds, conservation on the whole closed account in one observer's
units, and the registered event. Reading R2 of SPEC 3.1 is taken, as a1's first step
chose it (DERIVE-FUSION-A1 3.8, checked by CHECK-DERIVE-FUSION-A1): the event acts on
the one registered carrier z (JOINT, UNTRACED), and its candidate `CollisionCandidate`
asks each member x_j of the incoming family to pass `Complete`, which is what the
earlier collapses left (DERIVED on SOUND and SUCC-INPUT, both UNTRACED:
DERIVE-FUSION-A1 3.3). `fusion_share` and `product_survival` are re-based on R2
(CHECK-DERIVE-FUSION-A1 corrections 10 and 11, C9 to C12). `collision_output` is R1's:
z := joint x, and `Candidate` requires z to pass `Complete` as one history
(JOINT-COMPLETE, UNTRACED, R1's own premise); it retires at the freeze, and its first
conclusion is carried by FU-1R's clause for a failing carrier (correction 9, C13).
σ is supplied by the outcome's form (X-14); its index set is the incoming family's
index, and in neither reading does the Lean link σ to x beyond its index type
(CHECK-DRAFT-COLLAPSE-FUSION K4). The reading R1′ of DERIVE-FUSION-A1 3.5 is not
drafted. The author's words of 30 November 2026 ("all the energy needs to be part of
a valid particle", HINT) point to R2 and carry nothing.
All event data may depend on the preparation and surrounding bodies.
Already proved: Decay.one_or_several, ODDS-JOIN, M-2, D-1, D-2 for any set A
(`CollapseDecay.no_outcome_without_totals`), D-3, D-6 and D-8. New cards and exports:
FU-2 and FU-3. FU-1 and FU-1R wait for the freeze (DERIVE-FUSION-A1 section 9).
G8: N = 7 new general statements (FU-2's two, FU-3, `keep_iff_unique`,
`phase_sources`, `outcome_partition`, `zero_share_iff`), 8 citations or substitutions,
S = 0, W = 5 instance declarations (each waits for the author's yes by name, SPEC d2),
T = 0. D-2 for any set A (`no_outcome_without_totals`) and its face step
`face_support` are placed once, in the decay draft; `fusion_totals_test` is its instance.
Labels in the declarations register the premises of each result. DERIVED denotes a
mathematical consequence on its stated inputs. Physical identifications marked
UNTRACED go to the author. No IMPORT or HINT carries a proof.
-/

namespace CollapseFusion
open Finset CollapseFromObservation Decay TotalsKept ConservationAxiom CollapseAxiom
-- outcomeChance (χ_A, SPEC 3.2) is defined once, in the decay draft, beside D-2 for any set A.
open CollapseDecay (outcomeChance)
open scoped BigOperators
noncomputable section

/-- FU-2, §3.2. DERIVED finite-sum bounds. nn and total are the odds' nonnegativity
and normalization. The event enters through its odds. -/
theorem outcome_chance_bounds {O : Type*} [Fintype O] (A : O → Prop) [DecidablePred A]
    (P : O → ℝ) (nn : ∀ o, 0 ≤ P o) (total : ∑ o, P o = 1) :
    0 ≤ outcomeChance A P ∧ outcomeChance A P ≤ 1 := by
  unfold outcomeChance
  constructor
  · exact sum_nonneg fun i _ => by split <;> simp [nn]
  · rw [← total]
    exact sum_le_sum fun i _ => by split <;> simp [nn]

variable {I O F : Type} {W : I → Type}

/-- FU-2, §3.2. DERIVED on nn (nonnegative odds) and sound (positive labels
are supported candidates, UNTRACED registration of the event at this history). -/
theorem outcome_chance_positive_iff [Fintype O] (ev : Event W O F) (g test b t z)
    (A : O → Prop) [DecidablePred A] (P : O → ℝ) (nn : ∀ o, 0 ≤ P o)
    (sound : ∀ o, 0 < P o → ev.support t z o ∧ Candidate g test b z (ev.output t z o)) :
    0 < outcomeChance A P ↔ ∃ o, 0 < P o ∧ A o ∧
      CanProduce ev g test b t z (ev.output t z o) := by
  unfold outcomeChance
  rw [sum_pos_iff_of_nonneg (fun i _ => by split <;> simp [nn])]
  constructor
  · rintro ⟨o, _, hp⟩
    split at hp
    · exact ⟨o, hp, ‹A o›, (sound o hp).2, o, (sound o hp).1, rfl⟩
    · exact (lt_irrefl _ hp).elim
  · rintro ⟨o, hp, ha, _⟩
    exact ⟨o, mem_univ _, by simpa [ha] using hp⟩

/-- §3.1. The outcome supplies σ (X-14, UNTRACED physically). -/
def Fus {J K : Type*} (σ : J → K → Prop) := ∃ k j j', j ≠ j' ∧ σ j k ∧ σ j' k
def Sep {J K : Type*} (σ : J → K → Prop) := Fus (fun k j => σ j k)
def Keep {J K : Type*} (σ : J → K → Prop) := ¬ Fus σ ∧ ¬ Sep σ

/-- FU-3, §3.1. DERIVED. left and right are source coverage on the respective
sides. Their physical provenance is supplied by the outcome form. -/
theorem regroup_of_count {m c : ℕ} (σ : Fin m → Fin c → Prop) :
    ((∀ j, ∃ k, σ j k) ∧ c < m → Fus σ) ∧
    ((∀ k, ∃ j, σ j k) ∧ m < c → Sep σ) := by
  have pigeon {a b : ℕ} (r : Fin a → Fin b → Prop)
      (left : ∀ i, ∃ j, r i j) (lt : b < a) : Fus r := by
    choose f hf using left
    obtain ⟨i, j, ne, eq⟩ := Fintype.exists_ne_map_eq_of_card_lt f (by simpa using lt)
    exact ⟨f j, i, j, ne, eq ▸ hf i, hf j⟩
  exact ⟨fun ⟨left, lt⟩ => pigeon σ left lt, fun ⟨right, lt⟩ => pigeon _ right lt⟩

/-- Four cells indexed by the truth values of fusion and separation. -/
def cell {J K : Type*} (σ : J → K → Prop) : Bool × Bool := by
  classical exact (decide (Fus σ), decide (Sep σ))

/-- §3.1. DERIVED. Every outcome has exactly one pair of cell labels, including
the simultaneous cell. No coverage premise is required for the partition. -/
theorem outcome_partition {J K : Type*} (σ : J → K → Prop) :
    ∃! p : Bool × Bool, (p.1 = true ↔ Fus σ) ∧ (p.2 = true ↔ Sep σ) := by
  classical
  refine ⟨cell σ, by simp [cell], ?_⟩
  rintro ⟨f,s⟩ ⟨hf,hs⟩
  cases f <;> cases s <;> simp_all [cell]

/-- §3.1. DERIVED. left and right supply occupied sources and destinations
(UNTRACED for a physical form). Keep then assigns exactly one partner on each side. -/
theorem keep_iff_unique {J K : Type*} (σ : J → K → Prop)
    (left : ∀ j, ∃ k, σ j k) (right : ∀ k, ∃ j, σ j k) :
    Keep σ ↔ (∀ j, ∃! k, σ j k) ∧ (∀ k, ∃! j, σ j k) := by
  constructor
  · intro h
    exact ⟨fun j => (left j).elim fun k hk => ⟨k, hk, fun l hl =>
      by_contra fun ne => h.2 ⟨j,l,k,ne,hl,hk⟩⟩,
      fun k => (right k).elim fun j hj => ⟨j, hj, fun i hi =>
      by_contra fun ne => h.1 ⟨k,i,j,ne,hi,hj⟩⟩⟩
  · rintro ⟨rows,cols⟩
    exact ⟨fun ⟨k,i,j,ne,hi,hj⟩ => ne ((cols k).unique hi hj),
      fun ⟨j,k,l,ne,hk,hl⟩ => ne ((rows j).unique hk hl)⟩

def source {n m c : ℕ} (src : Fin n → Fin m) (owner : Fin n → Fin c)
    (b : Fin n → ℂ) (j : Fin m) (k : Fin c) :=
  ∃ i, b i ≠ 0 ∧ src i = j ∧ owner i = k

/-- §3.1. DERIVED on the phaseMap form. src, owner and modal occupation read
INCOMING-PARTITION, DAUGHTER-PARTITION, DECAY-AS-PHASE and COLLAPSE-FORM
(UNTRACED). hin and hout give a nonzero mode in each particle on the indicated side. -/
theorem phase_sources {n m c : ℕ} (src : Fin n → Fin m) (owner : Fin n → Fin c)
    (b : Fin n → ℂ) (θ : Fin n → ℝ)
    (hin : ∀ j, ∃ i, src i = j ∧ b i ≠ 0)
    (hout : ∀ k, ∃ i, owner i = k ∧ phaseMap θ b i ≠ 0) :
    source src owner (phaseMap θ b) = source src owner b ∧
    (∀ j, ∃ k, source src owner b j k) ∧ (∀ k, ∃ j, source src owner b j k) := by
  have persist i : phaseMap θ b i ≠ 0 ↔ b i ≠ 0 :=
    ⟨fun nz z => nz (by simp [phaseMap, z]), fun nz => (mode_persistence owner θ b i nz).1⟩
  refine ⟨by funext j k; simp [source, persist], ?_, ?_⟩
  · intro j
    obtain ⟨i, hi, nz⟩ := hin j
    exact ⟨owner i, i, nz, hi, rfl⟩
  · intro k
    obtain ⟨i, hi, nz⟩ := hout k
    exact ⟨src i, i, (persist i).mp nz, rfl, hi⟩

/-- §3.1, R2's candidate (DERIVE-FUSION-A1 section 2; its section 9 gives it for the
freeze). DEFINITION. The incoming account is the family x; the event acts on the one
registered carrier z (JOINT, UNTRACED). The output fields and `step` are `Candidate`'s;
the two differ only in `incoming` (DERIVE-FUSION-A1 3.1). -/
structure CollisionCandidate (g : Granularity W) (test : DomainTest) (b : Boundary W F)
    {m : ℕ} (x : Fin m → Ownership.History W F) (z : Ownership.History W F)
    (y : Family W F) : Prop where
  incoming : ∀ j, Complete g test (x j)
  occupied : 0 < y.count
  whole : ∀ k, Complete g test (y.daughter k)
  separated : ∀ i k, i ≠ k → b.apart (y.daughter i) (y.daughter k)
  step : b.successor z y

/-- §3.1, R2's `CanProduce` (DERIVE-FUSION-A1 section 9). DEFINITION: a candidate of
this kind that the event's support at z gives. -/
def CanProduceFrom (ev : Event W O F) (g : Granularity W) (test : DomainTest)
    (b : Boundary W F) (T : ℝ) {m : ℕ} (x : Fin m → Ownership.History W F)
    (z : Ownership.History W F) (y : Family W F) : Prop :=
  CollisionCandidate g test b x z y ∧ ∃ o, ev.support T z o ∧ ev.output T z o = y

/-- §3.1/3.3, R1; it retires at the freeze (DERIVE-FUSION-A1 sections 4 and 9).
x holds the complete incoming histories. joint registers them as the supplied history
(UNTRACED). produced supplies Candidate's completeness, a positive number of outgoing
particles, separation and successor on the chosen test and apart (X-21). DERIVED:
each daughter satisfies all registered cycle tests in every frame. The first
conclusion, `Complete g test (joint x)`, is R1's premise handed back
(`Candidate.incoming`); it is carried by FU-1R's clause for a failing carrier
(DERIVE-FUSION-A1 3.5 (i)), applied to the produced option with odds one
(CHECK-DERIVE-FUSION-A1 correction 9, C13); under R2's hypothesis it fails (C5).
The second to fourth conclusions are FU-1 and the field `whole`: citation of
`Decay.one_or_several` and the fields of `Candidate` and `Complete` at z := joint x. -/
theorem collision_output {m : ℕ} {g : Granularity W} {test : DomainTest}
    (x : Fin (m+1) → {z : Ownership.History W F // Complete g test z})
    (joint : (Fin (m+1) → {z : Ownership.History W F // Complete g test z}) → Ownership.History W F)
    {ev : Event W O F} {boundary t y}
    (produced : CanProduce ev g test boundary t (joint x) y) :
    Complete g test (joint x) ∧ (∀ k, Complete g test (y.daughter k)) ∧
    (y.count = 1 ∨ (2 ≤ y.count ∧ ∀ i j, i ≠ j → boundary.apart (y.daughter i) (y.daughter j))) ∧
    ∀ k f i J, J ∈ g.cycles i (y.daughter k i f) → WholeTurn (g.unitSize i) J := by
  classical
  -- FU-1R's clause for a failing carrier (DERIVE-FUSION-A1 3.5 (i)).
  have fu1r : ¬ Complete g test (joint x) → ¬ ∃ P : O → ℝ,
      (∀ o, 0 < P o → ev.support t (joint x) o ∧
        Candidate g test boundary (joint x) (ev.output t (joint x) o)) ∧ ∃ o, 0 < P o :=
    fun hz ⟨_, sound, o, ho⟩ => hz (sound o ho).2.incoming
  have hz : Complete g test (joint x) := by
    by_contra hz
    obtain ⟨hc, o, hs, hy⟩ := produced
    refine fu1r hz ⟨fun o' => if o' = o then 1 else 0, fun o' ho' => ?_, o, by simp⟩
    obtain rfl : o' = o := by
      by_contra hne
      simp [hne] at ho'
    exact ⟨hs, hy ▸ hc⟩
  exact ⟨hz, produced.1.whole, one_or_several produced,
    fun k f i J hJ => ((produced.1.whole k f).1 i).2 J hJ⟩

/-- §3.2. Citation of `OddsJoin.filtered_odds` (no new proof). merge, nn, certain and reg (REGION-ACTION)
are UNTRACED. hV, volEq and live specify volume factorization and its positive
normalization. The settled P-AA-SAMPLE identification is UNTRACED upstream. -/
theorem settled_share {k n : ℕ} (A passes : Fin k → Prop) [DecidablePred A]
    [DecidablePred passes] {B : Fin k → Fin n → ℂ} {h : ℝ → ℝ}
    (merge : ChanceMerge h) (nn : ChanceNonneg h) (certain : ChanceCertain h)
    {c V : ℝ} {p w vol : Fin k → ℝ} (reg : OddsJoin.RegionAction c B vol)
    (hV : 0 < V) (volEq : OddsJoin.PhysVolOfOption V p w vol)
    (live : 0 < ∑ j, (if passes j then p j else 0) * w j) :
    outcomeChance A (Defined.odds passes B h) =
      outcomeChance A (OddsJoin.volumeOdds (fun j => if passes j then p j else 0) w) :=
  congrArg (outcomeChance A) (funext (OddsJoin.filtered_odds merge nn certain reg hV volEq live))

/-- §3.3, M-2. DERIVED on norm, mask values on R and its complement, and
0 < removed share < 1. Identifying the mask with Granularity is FILTER-ODDS
(UNTRACED physical premises of settled_share). X can read all centres jointly.
Citation of `MomCore.mean_after_zero_one_reweight`, the core of momentum's card M-2
(verified, review pending: SPEC a6). -/
theorem centre_shift : type_of% @MomCore.mean_after_zero_one_reweight :=
  @MomCore.mean_after_zero_one_reweight

-- STOP: §3.3/a7. Applying M-1 to the fusion branch needs ONE-MODE and
-- PHASE-DENSITY (both UNTRACED). HINT (msg_28): "Sometimes it is, and that's when you can get fusion between two particles."

-- GAP: §3.3. Which fusion options pass on each physical space requires its
-- admission map and quantitative internal overlap. Neither is supplied on C, F, I, G, E.
-- Not yet proved: what the whole-turn test gives for the fusion options of each internal
-- space (SPEC 3.3's obligation of a1). Blocked by G_a on C, F, I, G, E (objects-framework
-- (iii), MISSING) and the overlap as a quantity on each internal space (objects-framework
-- (vi), D-13).

/-- §3.4. DERIVED for a positive label. ax/occurs are the per-roll readings of A3
and registry 2.1 (UNTRACED formalization). hq selects a conserved total: the amount of
energy on the whole closed account in one named observer's units (A3.1, with A3.2 for
every reading carried to that observer), momentum (A3.4), electric charge or the signed
baryon number (A3 item 5, AXIOM; their observations are its tests), or another observed
conservation (OBSERVED anchor). incoming registers its closed-account sum,
support registers the bins, and read gives DAUGHTER-READ (UNTRACED).
merge/nn/certain are the UNTRACED chance premises. live and pos select the domain.
occurs is ROLLS-OCCUR at the incoming account's own wave b (`RollsOccurAt`: registry
2.1's first clause with the dice clause; UNTRACED as a formalization). Over every input
vector it would, with A3, make every conserved reading zero (CHECK-DRAFT-COLLAPSE-DECAY,
K1); the universal form implies this one (`rollsOccurAt_of_rollsOccur`). -/
theorem collision_total {m k n : ℕ} {count : Fin k → ℕ} {passes : Fin k → Prop}
    {b : Fin k → ℂ} {B : Fin k → Fin n → ℂ} {h : ℝ → ℝ} {Occurs Conserved}
    (ax : Conservation Occurs Conserved) (occurs : RollsOccurAt passes Occurs b)
    (read : (o : Fin k) → Fin (count o) → ℝ) (hq : Conserved (CollapseDecay.familyReading read))
    (q : Fin m → ℝ) (incoming : wtotal (CollapseDecay.familyReading read) b = ∑ j, q j)
    (merge : ChanceMerge h) (nn : ChanceNonneg h) (certain : ChanceCertain h)
    (live : 0 < Defined.survivingAction passes B) (support : ∀ o, B o ≠ 0 ↔ b o ≠ 0)
    {o : Fin k} (pos : 0 < Defined.odds passes B h o) :
    (∑ d, read o d = ∑ j, q j) ∧ (count o = 1 → ∀ d, read o d = ∑ j, q j) := by
  obtain ⟨pass, nz⟩ := (Defined.positive_odds_iff merge nn certain live o).mp pos
  have balance := (CollapseDecay.supported_family_total ax occurs read hq pass ((support o).mp nz)).trans incoming
  refine ⟨balance, fun one d => ?_⟩
  rw [← balance, sum_eq_single d]
  · intro i _ ne
    exact (ne (Fin.ext (by have := i.isLt; have := d.isLt; omega))).elim
  · simp

/-- §3.4 in the phaseMap form. Citation of `TotalsKept.every_outcome_balances` and
`sum_daughterTotal` (no new proof), on COLLAPSE-FORM, DECAY-AS-PHASE,
INCOMING-PARTITION, DAUGHTER-PARTITION, DAUGHTER-READ and OUTCOMES-AS-GROUPINGS
(UNTRACED). No A3 enters; the A3 route is `collision_total`. This equality holds
separately at every outcome. -/
theorem modal_collision_total {m n : ℕ} {Ω : Type*} {count : Ω → ℕ}
    (src : Fin n → Fin m) (owner : (o : Ω) → Fin n → Fin (count o))
    (q : Fin n → ℝ) (b : Fin n → ℂ) (θ : Ω → Fin n → ℝ) (o : Ω) :
    ∑ d, daughterTotal (owner o) q (phaseMap (θ o) b) d = ∑ j, daughterTotal src q b j :=
  (every_outcome_balances owner q θ b o).trans (sum_daughterTotal src q b).symm

attribute [local instance] Classical.propDecidable

/-- §3.4(ii). DERIVED support test for any A. nn is nonnegativity. This finite
sum identity lets pointwise conservation be used without changing an event's number of
outgoing particles. -/
theorem zero_share_iff {Ω : Type*} [Fintype Ω] (A : Ω → Prop) (P : Ω → ℝ)
    (nn : ∀ o, 0 ≤ P o) : outcomeChance A P = 0 ↔ ∀ o, A o → ¬ 0 < P o := by
  unfold outcomeChance
  rw [sum_eq_zero_iff_of_nonneg (fun i _ => by split <;> simp [nn])]
  constructor
  · intro h o ha
    simp [show P o = 0 by simpa [ha] using h o (mem_univ o)]
  · intro h o _
    by_cases ha : A o
    · simp [ha, le_antisymm (le_of_not_gt (h o ha)) (nn o)]
    · simp [ha]

section Faces
variable {k n : ℕ} (ev : Event W (Fin k) F) (passes : Fin k → Prop)
    (b : Fin k → ℂ) (B : Fin k → Fin n → ℂ) (h : ℝ → ℝ)
    {Occurs : (Fin k → ℂ) → (Fin k → ℂ) → Prop} (Conserved : (Fin k → ℝ) → Prop)
    (ax : Conservation Occurs Conserved) (occurs : RollsOccurAt passes Occurs b)
    (merge : ChanceMerge h) (nn : ChanceNonneg h) (certain : ChanceCertain h)
    (live : 0 < Defined.survivingAction passes B) (support : ∀ o, B o ≠ 0 ↔ b o ≠ 0)
include ax occurs merge nn certain live support

/-- Instance of `CollapseDecay.no_outcome_without_totals` with A the fusion options,
`Fus (σ o)` (CHECK-DRAFT-COLLAPSE-FUSION K2). §3.4(ii). ax, occurs, merge, nn, certain,
live, support and the conserved family readings have the labels of collision_total.
blocked is a mismatch at each passing fusion face. Only the reverse uses
occupy (OCCUPY, UNTRACED). The two D-2 declarations of CollapseDecay keep their names;
as corrected they take ROLLS-OCCUR at the parent's wave. This theorem and both of them
are instances of D-2 for any set A (`no_outcome_without_totals`, SPEC 3.4 (ii);
CHECK-DRAFT-COLLAPSE-FUSION K1 to K3). occurs is ROLLS-OCCUR at the incoming account's
own wave b (`RollsOccurAt`: registry 2.1's first clause with the dice clause; UNTRACED
as a formalization). Over every input vector it would, with A3, make every conserved
reading zero (CHECK-DRAFT-COLLAPSE-DECAY, K1); the universal form implies this one
(`rollsOccurAt_of_rollsOccur`). -/
theorem fusion_totals_test {m : ℕ} (σ : (o : Fin k) → Fin m → Fin (ev.count o) → Prop) :
    let P := Defined.odds passes B h
    let zero := outcomeChance (fun o => Fus (σ o)) P = 0
    let blocked := ∀ o, passes o → Fus (σ o) → CollapseDecay.incompatible ev b Conserved o
    (blocked → zero) ∧
    ((∀ o, passes o → ¬ CollapseDecay.incompatible ev b Conserved o → b o ≠ 0) →
      (zero ↔ blocked)) :=
  CollapseDecay.no_outcome_without_totals ev passes b B h Conserved ax occurs merge nn certain
    live support (fun o => Fus (σ o))
end Faces

/-- §3.5. Substitution in `CollapseDecay.split_share_curved` with T := the fusion
options (SPEC 3.5: no new proof). DERIVED on ha (nonnegative flat shares), live
(positive flat total), and hw (positive factors). A is the set of fusion labels.
Its flat conditional mean is physically read when its flat share is positive. -/
theorem fusion_reweight [Fintype O] {m : ℕ} {count : O → ℕ}
    (σ : (o : O) → Fin m → Fin (count o) → Prop) (a w : O → ℝ)
    (ha : ∀ o, 0 ≤ a o) (live : 0 < ∑ o, a o) (hw : ∀ o, 0 < w o) :
    let A := univ.filter (fun o => Fus (σ o))
    let P := fun o => a o / ∑ j, a j
    let Z := ∑ o, P o * w o
    let Q := OddsJoin.volumeOdds a w
    ((∑ o ∈ A, Q o) = 0 ↔ (∑ o ∈ A, P o) = 0) ∧
    (∑ o ∈ A, Q o) - (∑ o ∈ A, P o) =
      Momentum.cov P ((A : Set O).indicator (fun _ => (1 : ℝ))) w / Z ∧
    ((∑ o ∈ A, P o) < (∑ o ∈ A, Q o) ↔ Z < (∑ o ∈ A, P o*w o) / (∑ o ∈ A, P o)) :=
  CollapseDecay.split_share_curved _ a w ha live hw

/-- §3.6, D-1/D-8 by substitution at collapse indices. DERIVED. P gives the
conditional odds on the histories still unchanged. nn/total are their bounds
and normalization. initial/loss define the initial and conditional surviving share.
Each changed option enters exactly one cell, including simultaneous events.
Substitution in `CollapseDecay.survival_product`, `channel_shares` and
`partition_channels` (SPEC 3.6: no new proof). -/
theorem collision_channels {Ω : ℕ → Type} [∀ k, Fintype (Ω k)] {m : ℕ} {c : (k : ℕ) → Ω k → ℕ}
    (σ : (k : ℕ) → (o : Ω k) → Fin m → Fin (c k o) → Prop) (P : (k : ℕ) → Ω k → ℝ)
    (nn : ∀ k o, 0 ≤ P k o) (total : ∀ k, ∑ o, P k o = 1) (S : ℕ → ℝ) (initial : S 0 = 1) :
    let A := fun k => univ.filter (fun o => Fus (σ k o) ∨ Sep (σ k o))
    let p := fun k => ∑ o ∈ A k, P k o
    let q := fun f k => ∑ o ∈ A k with cell (σ k o) = f, P k o
    (∀ k, S k - S (k+1) = p k * S k) →
    (∀ n, S n = ∏ k ∈ range n, (1 - p k)) ∧
    (∀ f, HasSum (fun k => S k * q f k) (∑' k, S k * q f k)) ∧
    (∑ f, ∑' k, S k * q f k) = ∑' k, S k * p k := by
  intro A p q loss
  have hp k : p k ≤ 1 := (sum_le_sum_of_subset_of_nonneg (subset_univ (A k))
    (fun i _ _ => nn k i)).trans_eq (total k)
  have law := CollapseDecay.channel_shares S p q initial loss hp
    (fun _ k => sum_nonneg fun i _ => nn k i)
    (fun k => CollapseDecay.partition_channels (A k) (fun o => cell (σ k o)) (P k))
  exact ⟨(CollapseDecay.survival_product S p initial loss).1, law.2.1, law.2.2.1⟩

/-- §3.7. D-1 and both existing D-2 directions for the tagged product as the next
parent. DERIVED. pos and sound register the positive event label as in FU-2, on R2:
sound takes `CollisionCandidate` at the incoming family x and the carrier z
(CHECK-DERIVE-FUSION-A1 correction 11, C9). σ's incoming index is x's index
(DERIVE-FUSION-A1 3.7). Before the re-base, sound took R1's `Candidate` at z, and pos
with sound forced JOINT-COMPLETE (C6); that drafted statement follows from this one (C10).
joined identifies distinct sources in slot d (UNTRACED physical source relation).
events registers the subsequent preparations by parent history (UNTRACED).
Its passes/b/B/h are supplied at each surviving history.
ax/occurs, support, merge/nn/certain, live as in collision_total. initial/loss
define survival. blocked is the passing separation mismatch. occupy is UNTRACED
and enters only the converse. Substitution: `CollapseDecay.stable_parent` and
`stable_iff_no_separating_option` with the parent the fused daughter (SPEC 3.7: no card;
CHECK-DRAFT-COLLAPSE-FUSION K8). occurs t is ROLLS-OCCUR at the wave b t of collapse t
(`RollsOccurAt`: registry 2.1's first clause with the dice clause; UNTRACED as a
formalization). Over every input vector it would, with A3, make every conserved reading
zero (CHECK-DRAFT-COLLAPSE-DECAY, K1); the universal form implies this one
(`rollsOccurAt_of_rollsOccur`). -/
theorem product_survival {m : ℕ} (collision : Event W O F) (g test boundary t z)
    (x : Fin m → Ownership.History W F) (P : O → ℝ) {o : O} (pos : 0 < P o)
    (sound : ∀ i, 0 < P i → collision.support t z i ∧
      CollisionCandidate g test boundary x z (collision.output t z i))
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
    Fus σ ∧ Complete g test parent ∧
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

/-! ## Instances -/

/-- Instance of `regroup_of_count`. §3.1. DERIVED. right assigns each output
a source. At one incoming particle the separation set is exactly decay's split set. -/
theorem decay_partition {c : ℕ} (σ : Fin 1 → Fin c → Prop) (right : ∀ k, ∃ j, σ j k) :
    ¬ Fus σ ∧ (Sep σ ↔ 2 ≤ c) := by
  refine ⟨fun ⟨_,i,j,ne,_,_⟩ => ne (Subsingleton.elim i j), ⟨?_,
    fun hc => (regroup_of_count σ).2 ⟨right, by omega⟩⟩⟩
  rintro ⟨_,i,j,ne,_,_⟩
  by_contra! hc
  exact ne (Fin.ext (by have := i.isLt; have := j.isLt; omega))

/-- Instance of `outcome_chance_positive_iff`. §3.2. DERIVED. nn, total and
sound as in FU-2. The same substitution in outcome_chance_bounds gives the bounds.
The library's `split_chance_bounds` and `split_chance_positive_iff` are this statement
(SPEC a2). -/
theorem decay_share [Fintype O] (ev : Event W O F) (g test b t z) (P : O → ℝ)
    (nn : ∀ o, 0 ≤ P o) (total : ∑ o, P o = 1)
    (sound : ∀ o, 0 < P o → ev.support t z o ∧ Candidate g test b z (ev.output t z o)) :
    (0 ≤ splitChance ev P ∧ splitChance ev P ≤ 1) ∧
    (0 < splitChance ev P ↔ ∃ o, 0 < P o ∧ 2 ≤ ev.count o ∧
      CanProduce ev g test b t z (ev.output t z o)) :=
  ⟨outcome_chance_bounds (fun o => 2 ≤ ev.count o) P nn total,
    outcome_chance_positive_iff ev g test b t z _ P nn sound⟩

/-- Instance of `outcome_chance_bounds` and of FU-2's positive part in its reading-free
form (DERIVE-FUSION-A1 section 9) with R := `CanProduceFrom` at the incoming family x;
that form waits for the freeze, so its proof is written out here. §3.2. DERIVED.
Re-based on R2 (CHECK-DERIVE-FUSION-A1 correction 10, C11): z is the registered
carrier (JOINT, UNTRACED), and sound takes `CollisionCandidate` at x and z. nn, total
and sound as in FU-2. requireSep selects fusion or the simultaneous fusion/separation
share. The drafted R1 form (z := joint x, `Candidate` at z) follows from this one (C12). -/
theorem fusion_share [Fintype O] (ev : Event W O F) (g : Granularity W) (test : DomainTest)
    (b : Boundary W F) (t : ℝ) {m : ℕ} (x : Fin (m+1) → Ownership.History W F)
    (z : Ownership.History W F)
    (σ : (o : O) → Fin (m+1) → Fin (ev.count o) → Prop) (requireSep : Bool) (P : O → ℝ)
    (nn : ∀ o, 0 ≤ P o) (total : ∑ o, P o = 1)
    (sound : ∀ o, 0 < P o → ev.support t z o ∧
      CollisionCandidate g test b x z (ev.output t z o)) :
    let A := fun o => Fus (σ o) ∧ (requireSep = true → Sep (σ o))
    (0 ≤ outcomeChance A P ∧ outcomeChance A P ≤ 1) ∧
    (0 < outcomeChance A P ↔ ∃ o, 0 < P o ∧ A o ∧
      CanProduceFrom ev g test b t x z (ev.output t z o)) := by
  intro A
  refine ⟨outcome_chance_bounds _ P nn total, ?_⟩
  unfold outcomeChance
  rw [sum_pos_iff_of_nonneg (fun i _ => by split <;> simp [nn])]
  constructor
  · rintro ⟨o, _, hp⟩
    split at hp
    · exact ⟨o, hp, ‹A o›, (sound o hp).2, o, (sound o hp).1, rfl⟩
    · exact (lt_irrefl _ hp).elim
  · rintro ⟨o, hp, ha, _⟩
    exact ⟨o, mem_univ _, by simpa [ha] using hp⟩

/-- Instance of `modal_collision_total`. §3.4(i). DERIVED on the same modal
readings for a sole product. Any finite incoming account. -/
theorem sole_product {n m : ℕ} (src : Fin n → Fin m) (q θ : Fin n → ℝ) (b : Fin n → ℂ) :
    daughterTotal (fun _ => (0 : Fin 1)) q (phaseMap θ b) 0 = ∑ j, daughterTotal src q b j := by
  simpa using modal_collision_total (Ω := Unit) (count := fun _ => 1)
    src (fun _ _ => 0) q b (fun _ => θ) ()

/-! a4 (CHECK-DRAFT-COLLAPSE-FUSION D5; proof gate logic 2, the author, msg_1208: "Each
item on the list can have a one sentence explanation of how this specific case has been
solved by the general case"). Each case is one sentence citing its general statement and
has no proof of its own; a declaration for any of them waits for the author's yes by name
(logic 5; SPEC d2).
* Capture with a photon (neutron and proton in; deuteron and photon out, src and dest
  registering those labels, UNTRACED modal identification): `modal_collision_total` with
  two outgoing particles.
* III-19's deuteron on its listed candidates: `CollapseDecay.survival_product` (D-1) with
  every listed split share zero at every collapse (UNTRACED for a product until its
  endpoint energies are supplied).
* Elastic scattering, the outgoing neutron and proton: `keep_iff_unique` with the source
  relation the graph of a bijection.
* BNC-T16, two baryons and a sole product of baryon number 2: `sole_product`. unitB
  registers each incoming particle's baryon reading as 1 (OBSERVED: the incoming
  particles are baryons). The keeping of the signed baryon number is A3 item 5 (AXIOM),
  carried here by the phaseMap form (DECAY-AS-PHASE, UNTRACED). -/

/-!
## Section 7 and Appendix D. Open Gaps and What Is Required to Close Each

* §3.3. collision_output gives each registered whole-turn test. To select passing
  fusion options and compute a named collision's share requires the admission maps
  on C, F, I, G, E and the quantitative internal overlap (framework iii, vi).
  APART-PASSES is UNTRACED. Identifying the removed faces of M-2 requires their
  actual support. The two-unit-wave citation points to momentum's M-1.
* §3.4(ii)/a2. D-2 for any set A is placed once, as
  `CollapseDecay.no_outcome_without_totals`; fusion_totals_test is its instance.
  Internal occupation of every compatible passing option
  remains the OCCUPY input to the converse.
  ROLLS-OCCUR is taken at the input concerned (`RollsOccurAt`); over all input
  vectors, including unnormalized ones, it is degenerate with A3 (K1 of CHECK-DRAFT-COLLAPSE-DECAY).
* §3.5–3.6. A sign and size at a named collision require the placement and factors
  of its options (X-21/I-5). Physical times require the cycle lengths and a clock
  assignment (TM-5/TM-12/COL-10/TM-3). The physical reading of w, the epochs,
  the cross-section-to-share map and the comparison prose (a3) belong to Claude.
* §3.7/a4. III-19's deuteron persists on its listed candidates by D-1 with every
  listed split share zero (a4's sentence citing `CollapseDecay.survival_product`).
  Absolute persistence needs the energies and
  admission of all complete endpoints in the same closed account.
* a5. Dewey and Kessler, J. Res. NIST 105 (2000), §4.1, Table 4, p. 20.
  OBSERVED capture-line peak rates, in table order: 1.02, 0.78, 0.21, 0.18,
  0.90, 0.29 per second. Paired backgrounds: 0.035, 0.078, 0.008, 0.079,
  0.048, 0.063 per second. Table 4 prints no rate uncertainties. The authors'
  wavelength from the crystal spacing and the Bragg angles they obtained from their
  profiles is 5.576 712 99(99) × 10⁻¹³ m (99) as printed on p. 20 (IMPORT as a
  reduced value).
  These data register the photon line. Capture and elastic cross sections require
  their primary measurement tables, beam conditions, and uncertainties. The
  workspace evidence manifest UNI-44 lists those datasets as missing.
* a6/a7. M-2 uses the normalized masked sum and subtracts the original mean.
  D-3 calls filtered_mean. Independent review of the upstream cards and CHECK-FUSION
  stays with the assigned reviewers. The two-body skew example is covered by M-2.
-/

end
end CollapseFusion

#print axioms CollapseFusion.outcome_chance_bounds
#print axioms CollapseFusion.outcome_chance_positive_iff
#print axioms CollapseFusion.regroup_of_count
#print axioms CollapseFusion.outcome_partition
#print axioms CollapseFusion.keep_iff_unique
#print axioms CollapseFusion.phase_sources
#print axioms CollapseFusion.collision_output
#print axioms CollapseFusion.settled_share
#print axioms CollapseFusion.centre_shift
#print axioms CollapseFusion.collision_total
#print axioms CollapseFusion.modal_collision_total
#print axioms CollapseFusion.zero_share_iff
#print axioms CollapseFusion.fusion_totals_test
#print axioms CollapseFusion.fusion_reweight
#print axioms CollapseFusion.collision_channels
#print axioms CollapseFusion.product_survival
#print axioms CollapseFusion.decay_partition
#print axioms CollapseFusion.decay_share
#print axioms CollapseFusion.fusion_share
#print axioms CollapseFusion.sole_product
