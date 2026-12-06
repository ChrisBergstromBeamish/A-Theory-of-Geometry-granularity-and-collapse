import CollapseFromObservation.Decay
import CollapseFromObservation.ConservationAxiom
import CollapseFromObservation.TotalsKept
import CollapseFromObservation.OddsJoin
import CollapseFromObservation.Momentum
import Mathlib.MeasureTheory.Integral.Lebesgue.Map

/-!
# Decay
HINT (msg_908): "I want to make sure decay is using collapse over all dimensions, and only allowing the options allowed by granularity"

One tagged incoming whole, its surviving history, any surrounding bodies, any
collapse epoch on its own clock. All accounts include every participant in the
same units. The supplied event uses either whole-turn test and any separation
predicate. The law register is in the declaration comments. DERIVED designates
the mathematics on the named inputs. An input marked UNTRACED is conditional.
Registry 2.1 and A3 are axioms of the theory. Their Lean readings are identified
separately. The comparison exponential (LT-P14, IMPORT) supplies no premise.
G8: N = 16 new general statements (the cards D-1, D-2 for any set A
(`no_outcome_without_totals`, shared with collapse-fusion), its face step
`face_support`, D-3, D-6, D-8, and ten for a1, 3.3, 3.4 and 3.8), 9 citations
of library or Mathlib results, S = 0, W = 12 (11 instance declarations, among
them D-2 (i) and D-2 (ii) for the separating options, and `rate_anchor`), T = 0.
Each worked example waits for the author's yes by name (SPEC d3).
-/

namespace CollapseDecay
open Finset CollapseFromObservation Decay CollapseAxiom ConservationAxiom TotalsKept
open scoped BigOperators ENNReal
noncomputable section

/-- D-1. DERIVED. initial and loss define survival and the conditional split share (§3.3). -/
theorem survival_product (S p : ℕ → ℝ) (initial : S 0 = 1)
    (loss : ∀ k, S k - S (k+1) = p k * S k) :
    (∀ n, S n = ∏ k ∈ range n, (1 - p k)) ∧ ((∀ n, S n = 1) ↔ ∀ k, p k = 0) := by
  have prod (n) : S n = ∏ k ∈ range n, (1 - p k) := by
    induction n with
    | zero => simpa using initial
    | succ n ih => rw [prod_range_succ, ← ih]; linarith [loss n]
  refine ⟨prod, fun h k => ?_, fun h n => by simp [prod n, h]⟩
  simpa [h] using (loss k).symm

/-- D-1, ensemble. DERIVED. hp and hm are probability bounds, total is normalization. -/
theorem survival_mixture {H : Type*} [Fintype H] (μ : H → ℝ) (p : H → ℕ → ℝ)
    (hm : ∀ h, 0 ≤ μ h) (total : ∑ h, μ h = 1) (hp : ∀ h k, p h k ∈ Set.Icc 0 1) :
    (∀ n, ∑ h, μ h * (∏ k ∈ range n, (1 - p h k)) = 1) ↔
      ∀ h, 0 < μ h → ∀ k, p h k = 0 := by
  let s h n := ∏ k ∈ range n, (1 - p h k)
  have bound h n : s h n ≤ 1 :=
    prod_le_one₀ (fun k _ => sub_nonneg.mpr (hp h k).2) (fun k _ => by linarith [(hp h k).1])
  constructor
  · intro mix h pos
    have whole n : s h n = 1 := by
      have hz : ∑ j, μ j * (1 - s j n) = 0 := by
        simp only [mul_sub, mul_one, sum_sub_distrib, s, mix, total, sub_self]
      have each := (sum_eq_zero_iff_of_nonneg
        (fun j (_ : j ∈ univ) => mul_nonneg (hm j) (sub_nonneg.mpr (bound j n)))).mp hz h (mem_univ h)
      rcases mul_eq_zero.mp each with z | z
      · exact (pos.ne' z).elim
      · linarith
    exact (survival_product (s h) (p h) (by simp [s])
      (fun k => by simp only [s, prod_range_succ]; ring)).2.mp whole
  · intro h n
    apply Eq.trans _ total
    apply sum_congr rfl
    intro j _
    by_cases z : μ j = 0
    · simp [z]
    · simp [h j (lt_of_le_of_ne (hm j) (Ne.symm z))]

/-- The index starts at zero. With no split the infimum is infinity.
    Epochs and the realized split indicators belong to the history (§3.3). -/
def lifetime (epoch : ℕ → ℝ≥0∞) (hit : ℕ → Prop) : ℝ≥0∞ :=
  ⨅ k : {k // hit k}, epoch k

open MeasureTheory in
def ownSurvival {H : Type*} [MeasurableSpace H] (μ : Measure H)
    (p : H → ℕ → ℝ) (epoch : H → ℕ → ℝ≥0∞) (u : ℝ≥0∞) :=
  ∫ h, ⨅ n : ℕ, ∏ k ∈ range n, (if epoch h k ≤ u then 1 - p h k else 1) ∂μ

/-- §3.7. DERIVED. balance is equality of the closed modal totals. owner and
daughterTotal are DAUGHTER-PARTITION and DAUGHTER-READ (UNTRACED physically). -/
theorem daughter_balance {n : ℕ} {D : Type*} [Fintype D] [DecidableEq D]
    (owner : Fin n → D) (q : Fin n → ℝ) (b c : Fin n → ℂ)
    (balance : wtotal q c = wtotal q b) : ∑ d, daughterTotal owner q c d = wtotal q b :=
  (sum_daughterTotal owner q c).trans balance

/-- D-6, §3.7. ax and occurs are A3 and registry 2.1 (per-roll readings
UNTRACED). occurs is ROLLS-OCCUR at the parent's own wave b (`RollsOccurAt`:
registry 2.1's first clause with the dice clause; UNTRACED as a formalization).
hq selects a conserved reading: the amount of energy on the whole closed
account in one named observer's units (A3.1, with A3.2 for every reading
carried to that observer), momentum (A3.4), or another observed conservation
(OBSERVED anchor). roll is an allowed outcome.
owner and daughterTotal encode DAUGHTER-PARTITION and DAUGHTER-READ, UNTRACED.
ROLLS-OCCUR over every input vector would, with A3, make every conserved reading
zero at every option (CHECK-DRAFT-COLLAPSE-DECAY, K1); it is taken here at the
parent's wave only, which the universal form implies. -/
theorem decay_totals_of_conservation {m : ℕ} {D : Type*} [Fintype D] [DecidableEq D]
    (owner : Fin m → D) {passes : Fin m → Prop} {Occurs Conserved}
    (ax : Conservation Occurs Conserved) {b : Fin m → ℂ} (occurs : RollsOccurAt passes Occurs b)
    {q : Fin m → ℝ} (hq : Conserved q) {c} (roll : Roll passes b c) :
    ∑ d, daughterTotal owner q c d = wtotal q b :=
  daughter_balance owner q b c
    (collapse_keeps_of_conservation passes Occurs Conserved ax b occurs hq c roll)

/-- First join of a1. Each face is a whole outcome with its own finite daughter
family. A reading assigns a value to each daughter. Its face reading is their
sum (DAUGHTER-READ, UNTRACED as an identification with measured totals). -/
def familyReading {k : ℕ} {count : Fin k → ℕ} (read : (o : Fin k) → Fin (count o) → ℝ)
    (o : Fin k) := ∑ d, read o d

/-- §3.4/3.7. DERIVED. hq is a conserved reading of the actual daughter
family (DAUGHTER-READ, UNTRACED physically). pass and occupied select a
possible face. ax and occurs have the labels of D-6: occurs is ROLLS-OCCUR at
the parent's own wave b (`RollsOccurAt`). ROLLS-OCCUR over every input vector
would, with A3, make every conserved reading zero at every option
(CHECK-DRAFT-COLLAPSE-DECAY, K1); it is taken here at the parent's wave only,
which the universal form implies. -/
theorem supported_family_total {k : ℕ} {count : Fin k → ℕ} {passes : Fin k → Prop}
    {Occurs Conserved} (ax : Conservation Occurs Conserved) {b : Fin k → ℂ}
    (occurs : RollsOccurAt passes Occurs b)
    (read : (o : Fin k) → Fin (count o) → ℝ) (hq : Conserved (familyReading read))
    {o} (pass : passes o) (occupied : b o ≠ 0) :
    (∑ d, read o d) = wtotal (familyReading read) b :=
  face_condition_of_conservation passes Occurs Conserved ax b occurs hq o pass occupied

/-- Conditional share of a set of labels at the supplied history (collapse-fusion
SPEC 3.2's χ_A). The library's `splitChance` is this sum for the separating options.
Defined once, here, with D-2 for any set A (CHECK-DRAFT-COLLAPSE-FUSION D10). -/
def outcomeChance {O : Type*} [Fintype O] (A : O → Prop) [DecidablePred A]
    (P : O → ℝ) := ∑ o, if A o then P o else 0

section Options
variable {I F : Type} {W : I → Type} {k m : ℕ} (ev : Event W (Fin k) F)
variable (passes : Fin k → Prop) (b : Fin k → ℂ) (B : Fin k → Fin m → ℂ) (h : ℝ → ℝ)
variable {Occurs : (Fin k → ℂ) → (Fin k → ℂ) → Prop} (Conserved : (Fin k → ℝ) → Prop)

def incompatible (o : Fin k) : Prop :=
  ∃ read : (i : Fin k) → Fin (ev.count i) → ℝ,
    Conserved (familyReading read) ∧ familyReading read o ≠ wtotal (familyReading read) b

/-- §3.4(ii) of collapse-fusion, the face step of D-2 for any set A. DERIVED at each
face. ax/occurs are the UNTRACED per-roll readings of A3 and registry 2.1.
merge/nn/certain and support are UNTRACED, live is positive normalization, and the
readings in incompatible are those of supported_family_total. Only the converse takes
occupy (OCCUPY, UNTRACED). occurs is ROLLS-OCCUR at the incoming account's own wave b
(in decay, the parent's) (`RollsOccurAt`: registry 2.1's first clause with the dice
clause; UNTRACED as a formalization). Over every input vector it would, with A3, make
every conserved reading zero (CHECK-DRAFT-COLLAPSE-DECAY, K1); the universal form
implies this one (`rollsOccurAt_of_rollsOccur`). Moved here from the fusion draft
(CHECK-DRAFT-COLLAPSE-FUSION D10). -/
theorem face_support (ax : Conservation Occurs Conserved)
    (occurs : RollsOccurAt passes Occurs b) (merge : ChanceMerge h) (nn : ChanceNonneg h)
    (certain : ChanceCertain h) (live : 0 < Defined.survivingAction passes B)
    (support : ∀ o, B o ≠ 0 ↔ b o ≠ 0) (o : Fin k) :
    let compatible := passes o ∧ ¬ incompatible ev b Conserved o
    (0 < Defined.odds passes B h o → compatible) ∧
    ((compatible → b o ≠ 0) → (compatible → 0 < Defined.odds passes B h o)) := by
  have pos := Defined.positive_odds_iff merge nn certain live o
  refine ⟨fun hp => ⟨(pos.mp hp).1, ?_⟩, fun occupy ok =>
    pos.mpr ⟨ok.1, (support o).mpr (occupy ok)⟩⟩
  rintro ⟨read,hq,bad⟩
  exact bad (supported_family_total ax occurs read hq (pos.mp hp).1
    ((support o).mp (pos.mp hp).2))

/-- D-2 for any set A of options (collapse-fusion SPEC 3.4 (ii) and a2: decay's D-2
card with T := A, one card, placed once and called by both documents). DERIVED from
face_support and a finite-sum step (CHECK-DRAFT-COLLAPSE-FUSION K1). If every passing
option in A is incompatible with the conserved totals of the wave b, the share of A
is zero; with occupy (OCCUPY, UNTRACED), which enters only the converse, the share of
A is zero exactly then. ax, occurs, merge, nn, certain, live and support have the
labels of face_support: occurs is ROLLS-OCCUR at the wave b that collapses
(`RollsOccurAt`). -/
theorem no_outcome_without_totals (ax : Conservation Occurs Conserved)
    (occurs : RollsOccurAt passes Occurs b)
    (merge : ChanceMerge h) (nn : ChanceNonneg h) (certain : ChanceCertain h)
    (live : 0 < Defined.survivingAction passes B) (support : ∀ o, B o ≠ 0 ↔ b o ≠ 0)
    (A : Fin k → Prop) [DecidablePred A] :
    ((∀ o, passes o → A o → incompatible ev b Conserved o) →
      outcomeChance A (Defined.odds passes B h) = 0) ∧
    ((∀ o, passes o → ¬ incompatible ev b Conserved o → b o ≠ 0) →
      (outcomeChance A (Defined.odds passes B h) = 0 ↔
        ∀ o, passes o → A o → incompatible ev b Conserved o)) := by
  have nonneg o : 0 ≤ Defined.odds passes B h o := by
    rw [Defined.odds_eq_share merge nn certain live]
    exact div_nonneg (action_nonneg _) live.le
  have zero : outcomeChance A (Defined.odds passes B h) = 0 ↔
      ∀ o, A o → ¬ 0 < Defined.odds passes B h o := by
    unfold outcomeChance
    rw [sum_eq_zero_iff_of_nonneg (fun i _ => by split <;> simp [nonneg])]
    constructor
    · intro hz o ha hp
      have e := hz o (mem_univ o)
      simp only [ha, ↓reduceIte] at e
      linarith
    · intro hz o _
      by_cases ha : A o
      · simp [ha, le_antisymm (le_of_not_gt (hz o ha)) (nonneg o)]
      · simp [ha]
  have face := face_support ev passes b B h Conserved ax occurs merge nn certain live support
  have forward (bl : ∀ o, passes o → A o → incompatible ev b Conserved o) :
      outcomeChance A (Defined.odds passes B h) = 0 :=
    zero.mpr fun o ha pos => ((face o).1 pos).2 (bl o ((face o).1 pos).1 ha)
  refine ⟨forward, fun occupy => ⟨fun z o pass ha => ?_, forward⟩⟩
  by_contra compat
  exact zero.mp z o ha ((face o).2 (fun hc => occupy o hc.1 hc.2) ⟨pass, compat⟩)

/-- Instance of `no_outcome_without_totals` with A the separating options,
`2 ≤ ev.count o` (`splitChance` is `outcomeChance` of that set by definition;
CHECK-DRAFT-COLLAPSE-FUSION K3). D-2(i), §3.4. ax/occurs as in D-6. merge, nn,
certain are the three UNTRACED chance premises. live is positive surviving action.
support identifies the occupied bins of this wave with its occupied faces (UNTRACED
registration). blocked is the stated total mismatch on each passing split.
occurs is ROLLS-OCCUR at the parent's own wave b (`RollsOccurAt`). ROLLS-OCCUR over
every input vector would, with A3, make every conserved reading zero at every
option (CHECK-DRAFT-COLLAPSE-DECAY, K1); it is taken here at the parent's wave
only, which the universal form implies. -/
theorem stable_of_no_separating_option (ax : Conservation Occurs Conserved)
    (occurs : RollsOccurAt passes Occurs b) (merge : ChanceMerge h) (nn : ChanceNonneg h)
    (certain : ChanceCertain h) (live : 0 < Defined.survivingAction passes B)
    (support : ∀ o, B o ≠ 0 ↔ b o ≠ 0)
    (blocked : ∀ o, passes o → 2 ≤ ev.count o → incompatible ev b Conserved o) :
    splitChance ev (Defined.odds passes B h) = 0 :=
  (no_outcome_without_totals ev passes b B h Conserved ax occurs merge nn certain live support
    (fun o => 2 ≤ ev.count o)).1 blocked
end Options

/-- Instance of `no_outcome_without_totals` with A the separating options, as D-2(i)
(CHECK-DRAFT-COLLAPSE-FUSION K3). D-2(ii). Same premises and labels as
stable_of_no_separating_option. occupy is OCCUPY (UNTRACED), at every passing,
total-compatible face.
occurs is ROLLS-OCCUR at the parent's own wave b (`RollsOccurAt`). ROLLS-OCCUR over
every input vector would, with A3, make every conserved reading zero at every
option (CHECK-DRAFT-COLLAPSE-DECAY, K1); it is taken here at the parent's wave
only, which the universal form implies. -/
theorem stable_iff_no_separating_option {I F : Type} {W : I → Type} {k m : ℕ}
    (ev : Event W (Fin k) F) (passes : Fin k → Prop) (b : Fin k → ℂ) (B : Fin k → Fin m → ℂ)
    (h : ℝ → ℝ) {Occurs Conserved} (ax : Conservation Occurs Conserved)
    (occurs : RollsOccurAt passes Occurs b) (merge : ChanceMerge h) (nn : ChanceNonneg h)
    (certain : ChanceCertain h) (live : 0 < Defined.survivingAction passes B)
    (support : ∀ o, B o ≠ 0 ↔ b o ≠ 0)
    (occupy : ∀ o, passes o → ¬ incompatible ev b Conserved o → b o ≠ 0) :
    splitChance ev (Defined.odds passes B h) = 0 ↔
      ∀ o, passes o → 2 ≤ ev.count o → incompatible ev b Conserved o :=
  (no_outcome_without_totals ev passes b B h Conserved ax occurs merge nn certain live support
    (fun o => 2 ≤ ev.count o)).2 occupy

/-- D-3, §3.5. DERIVED for a finite passing set, raw wave shares a,
nonnegative ha, positive total live, and strictly positive local factors hw.
The positive-factor domain is CurvedOdds' domain. Geometry supplies w.
The conditional mean has a positive denominator when T has a positive flat share.
At zero flat share both shares vanish; Lean evaluates the displayed 0/0 as zero. -/
theorem split_share_curved {O : Type*} [Fintype O] (T : Finset O) (a w : O → ℝ)
    (ha : ∀ o, 0 ≤ a o) (live : 0 < ∑ o, a o) (hw : ∀ o, 0 < w o) :
    let P := fun o => a o / ∑ j, a j
    let Z := ∑ o, P o * w o
    let Q := OddsJoin.volumeOdds a w
    let X := fun o => (T : Set O).indicator (fun _ => (1 : ℝ)) o
    ((∑ o ∈ T, Q o) = 0 ↔ (∑ o ∈ T, P o) = 0) ∧
    (∑ o ∈ T, Q o) - (∑ o ∈ T, P o) = Momentum.cov P X w / Z ∧
    ((∑ o ∈ T, P o) < (∑ o ∈ T, Q o) ↔
      Z < (∑ o ∈ T, P o * w o) / (∑ o ∈ T, P o)) := by
  classical
  dsimp only
  let P o := a o / ∑ j, a j
  let Z := ∑ o, P o * w o
  have wp : 0 < ∑ o, a o * w o := by
    obtain ⟨i, _, hi⟩ := (sum_pos_iff_of_nonneg (fun i _ => ha i)).mp live
    exact (sum_pos_iff_of_nonneg (fun i _ => mul_nonneg (ha i) (hw i).le)).mpr
      ⟨i, mem_univ _, mul_pos hi (hw i)⟩
  have scale (U : Finset O) : (∑ i ∈ U, P i * w i) = (∑ i ∈ U, a i * w i) / ∑ j, a j := by
    simp only [P, ← sum_div, div_mul_eq_mul_div]
  have zp : 0 < Z := by rw [show Z = _ from scale univ]; exact div_pos wp live
  have tilt i : OddsJoin.volumeOdds a w i = P i * w i / Z := by
    rw [show Z = _ from scale univ]
    unfold OddsJoin.volumeOdds P
    field_simp
  have qsum (U : Finset O) : (∑ i ∈ U, OddsJoin.volumeOdds a w i) = (∑ i ∈ U, P i * w i) / Z := by
    simp only [tilt, sum_div]
  have pn i : 0 ≤ P i := div_nonneg (ha i) live.le
  have sn := sum_nonneg (s := T) (fun i _ => pn i)
  have zero : (∑ i ∈ T, P i * w i) = 0 ↔ (∑ i ∈ T, P i) = 0 := by
    simp only [sum_eq_zero_iff_of_nonneg (fun i (_ : i ∈ T) => mul_nonneg (pn i) (hw i).le),
      sum_eq_zero_iff_of_nonneg (fun i (_ : i ∈ T) => pn i), mul_eq_zero, (hw _).ne', or_false]
  refine ⟨by rw [qsum, div_eq_zero_iff, or_iff_left zp.ne', zero], ?_, ?_⟩
  · have hm := Momentum.filtered_mean (fun i => (T : Set O).indicator (fun _ => (1 : ℝ)) i) zp tilt
    simpa [Momentum.mean, Finset.sum_ite_mem, Set.indicator, div_eq_inv_mul,
      mul_ite, Z, P] using hm
  · change (∑ i ∈ T, P i) < _ ↔ Z < (∑ i ∈ T, P i * w i) / (∑ i ∈ T, P i)
    rw [qsum]
    by_cases hs : (∑ i ∈ T, P i) = 0
    · simp [hs, zero.mpr hs, zp.le]
    · rw [lt_div_iff₀ zp, lt_div_iff₀ (lt_of_le_of_ne sn (Ne.symm hs)), mul_comm]

/-- D-8, §3.8. DERIVED. initial/loss define conditional loss. rangeP and nn
are probability bounds, partition groups the disjoint separating labels.
The summand is the probability of first decay in channel f at collapse n+1.
HasSum supplies the eventual share including when some parents survive forever. -/
theorem channel_shares {F : Type*} [Fintype F] (S p : ℕ → ℝ) (q : F → ℕ → ℝ)
    (initial : S 0 = 1) (loss : ∀ n, S n - S (n+1) = p n * S n)
    (rangeP : ∀ n, p n ≤ 1) (nn : ∀ f n, 0 ≤ q f n) (partition : ∀ n, ∑ f, q f n = p n) :
    let joint := fun f n => S n * q f n
    (∀ n, ∑ f, joint f n = S n - S (n+1)) ∧
    (∀ f, HasSum (joint f) (∑' n, joint f n)) ∧
    (∑ f, ∑' n, joint f n) = ∑' n, S n * p n ∧
    ((∃ θ : F → ℝ, ∀ f n, q f n = θ f * p n) ↔
      ∀ f n m, 0 < p n → 0 < p m → q f n / p n = q f m / p m) := by
  dsimp only
  have ps n : 0 ≤ p n := partition n ▸ sum_nonneg (fun f _ => nn f n)
  have ss n : 0 ≤ S n := by
    rw [(survival_product S p initial loss).1 n]
    exact prod_nonneg fun k _ => sub_nonneg.mpr (rangeP k)
  have leP f n : q f n ≤ p n := by
    rw [← partition]
    exact single_le_sum (fun i _ => nn i n) (mem_univ f)
  have tel n : ∑ i ∈ range n, S i * p i = 1 - S n := by
    induction n with
    | zero => simp [initial]
    | succ n ih => rw [sum_range_succ, ih]; linarith [loss n]
  have summ := summable_of_sum_range_le (fun n => mul_nonneg (ss n) (ps n))
    (fun n => (tel n).le.trans (sub_le_self 1 (ss n)))
  have each f := Summable.of_nonneg_of_le (fun n => mul_nonneg (ss n) (nn f n))
    (fun n => mul_le_mul_of_nonneg_left (leP f n) (ss n)) summ
  refine ⟨fun n => by rw [← mul_sum, partition, loss, mul_comm], fun f => (each f).hasSum, ?_, ?_⟩
  · rw [← Summable.tsum_finsetSum (fun i (_ : i ∈ univ) => each i)]
    simp only [← mul_sum, partition]
  · constructor
    · rintro ⟨θ, hθ⟩ f n m hn hm
      simp [hθ, hn.ne', hm.ne']
    · intro ratios
      by_cases ex : ∃ k, 0 < p k
      · obtain ⟨k, hk⟩ := ex
        refine ⟨fun f => q f k / p k, fun f n => ?_⟩
        by_cases hn : 0 < p n
        · exact (div_eq_iff hn.ne').mp (ratios f n k hn hk)
        · have z := le_antisymm (le_of_not_gt hn) (ps n)
          simp [z, le_antisymm ((leP f n).trans_eq z) (nn f n)]
      · push Not at ex
        exact ⟨fun _ => 0, fun f n => by simpa using le_antisymm ((leP f n).trans (ex n)) (nn f n)⟩

-- STOP: a2 is general relativity (the division)

/-- §3.1. DERIVED from CanProduce, with Complete, the chosen domain test and
apart supplied by the preparation (physical identification UNTRACED, K-X.15/X-21). -/
theorem produced_family {I O F : Type} {W : I → Type} {ev : Event W O F} {g test b t z y}
    (produced : CanProduce ev g test b t z y) :
    Complete g test z ∧ (∀ j, Complete g test (y.daughter j)) ∧
    (y.count = 1 ∨ (2 ≤ y.count ∧ ∀ i j, i ≠ j → b.apart (y.daughter i) (y.daughter j))) :=
  ⟨produced.1.incoming, produced.1.whole, one_or_several produced⟩

/-- §3.1. DERIVED. For the same candidate, possible output families coincide.
The supplied admission, successor and separation tests have the labels of produced_family. -/
theorem space_dimension {K : Block → Type} {V : Sigma K → Type} {F : Type}
    (g : Granularity V) (test) (b : Boundary V F) (t z y) :
    (∃ e : Event (fun s => (i : K s) → V ⟨s,i⟩) Unit F, CanProduceBySpace e g test b t z y) ↔
    ∃ e : Event V Unit F, CanProduce e g test b t z y :=
  (some_block_map_iff_candidate g test b t z y).trans (some_map_iff_candidate g test b t z y).symm

/-- §3.2. Citation of `OddsJoin.filtered_odds` (no new proof). merge/nn/certain and REGION-ACTION are
UNTRACED. hV, hvol, hposf specify the positive volume and its factorization.
P-AA-SAMPLE is UNTRACED at ODDS-1 and follows here on REGION-ACTION. -/
theorem passing_odds : type_of% @OddsJoin.filtered_odds := @OddsJoin.filtered_odds

/-- §3.2. DERIVED for the settled odds. merge/nn/certain are UNTRACED and
live is positive normalization. sound registers each positive output as
supported and complete (UNTRACED physical identification). -/
theorem split_at_collapse {I F : Type} {W : I → Type} {k m : ℕ}
    (ev : Event W (Fin k) F) (g test boundary t z) (passes : Fin k → Prop)
    (B : Fin k → Fin m → ℂ) (h : ℝ → ℝ) (merge : ChanceMerge h) (nn : ChanceNonneg h)
    (certain : ChanceCertain h) (live : 0 < Defined.survivingAction passes B)
    (sound : ∀ o, 0 < Defined.odds passes B h o →
      ev.support t z o ∧ Candidate g test boundary z (ev.output t z o)) :
    let P := Defined.odds passes B h
    splitChance ev P ∈ Set.Icc 0 1 ∧
      (0 < splitChance ev P ↔ ∃ o, 0 < P o ∧ 2 ≤ ev.count o ∧
        CanProduce ev g test boundary t z (ev.output t z o)) := by
  have pos o : 0 ≤ Defined.odds passes B h o := by
    rw [Defined.odds_eq_share merge nn certain live]
    exact div_nonneg (action_nonneg _) live.le
  exact ⟨split_chance_bounds ev _ pos (Defined.normalization_of_merge merge certain live),
    split_chance_positive_iff ev g test boundary t z _ pos sound⟩

/-- §3.2/3.4. DERIVED. When the bin is the coordinate projection of the
supplied face wave, D-2's support identification follows for every dimension. -/
theorem face_bins {k : ℕ} (b : Fin k → ℂ) (o : Fin k) :
    (Pi.single o (b o) : Fin k → ℂ) ≠ 0 ↔ b o ≠ 0 := by simp

/-- a1, §3.3. DERIVED for arbitrary successive option totals A,B. Positive
totals hA,hB define both shares. T,U may change with the surviving history.
Citation of Mathlib's `div_eq_div_iff`. -/
theorem successive_shares {O O' : Type*} [Fintype O] [Fintype O'] (T : Finset O)
    (U : Finset O') (A : O → ℝ) (B : O' → ℝ) (hA : 0 < ∑ i, A i) (hB : 0 < ∑ i, B i) :
    (∑ i ∈ U, B i) / (∑ i, B i) = (∑ i ∈ T, A i) / (∑ i, A i) ↔
      (∑ i ∈ U, B i) * (∑ i, A i) = (∑ i ∈ T, A i) * (∑ i, B i) :=
  div_eq_div_iff hB.ne' hA.ne'

/-- a1, §3.3. DERIVED. GEO-X-20/phaseMap turns phases (physical coefficient
form UNTRACED). The same passing factors and split labels give the same share. -/
theorem phase_share {k : ℕ} (T : Finset (Fin k)) (w θ : Fin k → ℝ) (b : Fin k → ℂ) :
    (∑ i ∈ T, OddsJoin.volumeOdds (fun j => Complex.normSq (phaseMap θ b j)) w i) =
      ∑ i ∈ T, OddsJoin.volumeOdds (fun j => Complex.normSq (b j)) w i := by
  simp only [normSq_phaseMap]

/-- a1, §3.3. DERIVED, conditional on the Roll form (X-14, NOT FIXED: ALARM 2,
with the author; msg_992) and on SAME-LABELS (UNTRACED: the next collapse's
options, split set and local factors are this collapse's, and its input is the
outcome c turned in phase only, GEO-X-20). On these, a parent that survives one
collapse has zero split share at the next. Through these two premises only, this
reads against the author's "Correct." of 27 November 2026 (the same chance at
every collapse); under phaseMap the share is the same at every collapse
(`phase_share`). -/
theorem roll_share {k : ℕ} (T : Finset (Fin k)) (passes : Fin k → Prop) {b c}
    (roll : Roll passes b c) (survived : ∀ j, Complex.normSq (c j) = 1 → j ∉ T)
    (w θ : Fin k → ℝ) :
    (∑ i ∈ T, OddsJoin.volumeOdds (fun j => Complex.normSq (phaseMap θ c j)) w i) = 0 := by
  rw [phase_share]
  obtain ⟨j, one, rest⟩ := whole_on_one_face roll.1 roll.2.1
  apply sum_eq_zero
  intro i hi
  have ne : i ≠ j := fun eq => survived j one (eq ▸ hi)
  simp [OddsJoin.volumeOdds, rest i ne]

/-- a1, §3.4. C2 is HINT (principles C2, prose only). On the external
reading hExt, some internal component is occupied at each place. hExt and
c2 are UNTRACED mathematical readings of the prose. For an
option read solely at place x, reading identifies its amplitude (UNTRACED).
Both conclusions are the hypotheses restated (`hExt` by extensionality, `c2`
through `reading`): an empty derivation. It does not discharge D-2 (ii)'s
`occupy`, which ranges over options that differ in internal values too. -/
theorem external_occupation {X J O : Type*} (wave : X → J → ℂ)
    (hExt : ∀ x, wave x ≠ 0) (external : X → ℂ) (c2 : ∀ x, external x ≠ 0)
    (place : O → X) (amplitude : O → ℂ) (reading : ∀ o, amplitude o = external (place o)) :
    (∀ x, ∃ j, wave x j ≠ 0) ∧ ∀ o, amplitude o ≠ 0 := by
  classical
  exact ⟨fun x => by by_contra! empty; exact hExt x (funext empty),
    fun o => (reading o).symm ▸ c2 (place o)⟩

open MeasureTheory in
/-- §3.3. DERIVED. hp bounds the conditional shares. cutoff enumerates
exactly those epochs at or before u, separately for each history. -/
theorem own_survival_counts {H : Type*} [MeasurableSpace H] (μ : Measure H)
    (p : H → ℕ → ℝ) (epoch : H → ℕ → ℝ≥0∞) (u : ℝ≥0∞) (count : H → ℕ)
    (hp : ∀ h k, p h k ∈ Set.Icc 0 1) (cutoff : ∀ h k, epoch h k ≤ u ↔ k < count h) :
    ownSurvival μ p epoch u = ∫ h, ∏ k ∈ range (count h), (1-p h k) ∂μ := by
  unfold ownSurvival
  apply integral_congr_ae
  filter_upwards with h
  let S n := ∏ k ∈ range n, (1 - p h k)
  have pos n : 0 ≤ S n := prod_nonneg fun k _ => sub_nonneg.mpr (hp h k).2
  have anti : Antitone S := antitone_nat_of_succ_le fun n => by
    change (∏ k ∈ range (n+1), (1-p h k)) ≤ S n
    rw [prod_range_succ]
    exact mul_le_of_le_one_right (pos n) (by linarith [(hp h n).1])
  have atN n : (∏ k ∈ range n, if epoch h k ≤ u then 1 - p h k else 1) = S (min n (count h)) := by
    simp only [cutoff, ← prod_filter]
    have eq : (range n).filter (fun k => k < count h) = range (min n (count h)) := by ext; simp
    rw [eq]
  simp only [atN]
  refine le_antisymm ?_ (le_ciInf fun n => anti (min_le_right n _))
  simpa using ciInf_le (f := fun n => S (min n (count h))) ⟨0, by rintro _ ⟨n,rfl⟩; exact pos _⟩ (count h)

/-- §3.8. DERIVED. An event A in the existing histories (e.g. a lifetime
cut or first channel) has the same probability after a label is forgotten.
projection and hA are precisely the measurability hypotheses.
Citation of Mathlib's `Measure.map_apply`. -/
theorem forget_label {H E : Type*} [MeasurableSpace H] [MeasurableSpace E]
    (μ : MeasureTheory.Measure E) (history : E → H) (projection : Measurable history)
    (A : Set H) (hA : MeasurableSet A) :
    μ (history ⁻¹' A) = μ.map history A := (MeasureTheory.Measure.map_apply projection hA).symm

/-- §3.8. DERIVED. A channel label on each split option partitions its share.
Citation of Mathlib's `Finset.sum_fiberwise`. -/
theorem partition_channels {O F : Type*} [Fintype F] [DecidableEq F]
    (T : Finset O) (channel : O → F) (share : O → ℝ) :
    (∑ f, ∑ o ∈ T with channel o = f, share o) = ∑ o ∈ T, share o :=
  sum_fiberwise T channel share

def atRisk {H F : Type*} (hit : H → ℕ → Option F) (n : ℕ) : Set H :=
  {h | ∀ k < n, hit h k = none}

def firstAt {H F : Type*} (hit : H → ℕ → Option F) (f : F) (n : ℕ) : Set H :=
  atRisk hit n ∩ {h | hit h n = some f}

def firstChannel {H F : Type*} (hit : H → ℕ → Option F) (h : H) : Option F := by
  classical
  exact if ex : ∃ n, hit h n ≠ none then hit h (Nat.find ex) else none

open MeasureTheory in
/-- §3.8. DERIVED. μ is the history probability, measurable is event
measurability, conditional defines the channel share on surviving histories.
The union is the event that the first split ever belongs to f. -/
theorem first_channel_law {H F : Type*} [MeasurableSpace H] (μ : Measure H)
    [IsProbabilityMeasure μ] (hit : H → ℕ → Option F) (f : F) (q : ℕ → ℝ≥0∞)
    (measurable : ∀ n, MeasurableSet (firstAt hit f n))
    (conditional : ∀ n, μ (atRisk hit n) ≠ 0 →
      q n = μ (firstAt hit f n) / μ (atRisk hit n)) :
    (∀ n, μ (firstAt hit f n) = μ (atRisk hit n) * q n) ∧
    μ {h | firstChannel hit h = some f} = ∑' n, μ (atRisk hit n) * q n := by
  classical
  have event : {h | firstChannel hit h = some f} = ⋃ n, firstAt hit f n := by
    ext h
    simp only [Set.mem_ofPred_eq, Set.mem_iUnion, firstChannel]
    split
    · rename_i ex
      constructor
      · intro channel
        exact ⟨Nat.find ex, fun k hk => not_not.mp (Nat.find_min ex hk), channel⟩
      · rintro ⟨n, earlier, found⟩
        have hn : hit h n ≠ none := by rw [found]; simp
        have eq := le_antisymm (Nat.find_min' ex hn)
          (le_of_not_gt fun lt => Nat.find_spec ex (earlier _ lt))
        simpa [eq] using found
    · rename_i empty
      constructor
      · simp
      · rintro ⟨n, _, found⟩
        exact (empty ⟨n, by rw [found]; simp⟩).elim
  have joint n : μ (firstAt hit f n) = μ (atRisk hit n) * q n := by
    by_cases z : μ (atRisk hit n) = 0
    · rw [z, zero_mul]
      exact measure_mono_null Set.inter_subset_left z
    · rw [conditional n z, mul_comm, ENNReal.div_mul_cancel z (measure_ne_top μ _)]
  refine ⟨joint, ?_⟩
  rw [event, measure_iUnion _ measurable]
  · simp only [joint]
  · intro n m ne
    apply Set.disjoint_left.mpr
    intro h hn hm
    rcases lt_or_gt_of_ne ne with lt | gt
    · exact (Option.some_ne_none f) (hn.2.symm.trans (hm.1 _ lt))
    · exact (Option.some_ne_none f) (hm.2.symm.trans (hn.1 _ gt))

/-- §3.3. DERIVED. ordered is chronological indexing. The minimum index marks a
realized split. Empty histories give the empty infimum by the same definition. -/
theorem first_epoch (epoch : ℕ → ℝ≥0∞) (hit : ℕ → Prop) [DecidablePred hit] :
    ((∀ k, ¬hit k) → lifetime epoch hit = ⊤) ∧
    (∀ ex : ∃ n, hit n, Monotone epoch → lifetime epoch hit = epoch (Nat.find ex)) := by
  refine ⟨fun empty => top_unique (le_iInf fun k => (empty k k.property).elim), fun ex ordered => ?_⟩
  exact le_antisymm (iInf_le (fun k : {k // hit k} => epoch k) ⟨_, Nat.find_spec ex⟩)
    (le_iInf fun k => ordered (Nat.find_min' ex k.property))

/-- §3.4. DERIVED. A separating zero-amplitude option contributes zero.
merge/nn/certain are UNTRACED. live is positive normalization. -/
theorem zero_split_iff_unoccupied {I F : Type} {W : I → Type} {k m : ℕ}
    (ev : Event W (Fin k) F) (passes : Fin k → Prop) (B : Fin k → Fin m → ℂ)
    (h : ℝ → ℝ) (merge : ChanceMerge h) (nn : ChanceNonneg h)
    (certain : ChanceCertain h) (live : 0 < Defined.survivingAction passes B) :
    splitChance ev (Defined.odds passes B h) = 0 ↔ ∀ o, passes o → 2 ≤ ev.count o → B o = 0 := by
  have nn' o : 0 ≤ Defined.odds passes B h o := by
    rw [Defined.odds_eq_share merge nn certain live]
    exact div_nonneg (action_nonneg _) live.le
  unfold splitChance
  rw [sum_eq_zero_iff_of_nonneg (fun i _ => by split <;> simp [nn'])]
  constructor
  · intro z o po so
    by_contra nz
    exact ((Defined.positive_odds_iff merge nn certain live o).mpr ⟨po, nz⟩).ne'
      (by simpa [so] using z o (mem_univ _))
  · intro z o _
    split
    · rename_i so
      apply le_antisymm _ (nn' o)
      by_contra! pos
      obtain ⟨po,nz⟩ := (Defined.positive_odds_iff merge nn certain live o).mp pos
      exact nz (z o po so)
    · rfl

/-- §3.4, D-1 with D-2 (i) at every collapse. GENERAL: for every parent whose
passing separating options are each incompatible with its conserved totals at every
collapse (options, bins and wave may change from collapse to collapse), survival is
1 at every n. The electron and the proton are entries of a4's list (one sentence
each, citing this theorem); neither complete geometry is on file.
ax/occurs/merge/nn/certain/live/support/blocked carry the D-2(i) labels.
initial/loss have their D-1 meanings. occurs n is ROLLS-OCCUR at the parent's
wave b n of collapse n (`RollsOccurAt`). ROLLS-OCCUR over every input vector would,
with A3, make every conserved reading zero at every option
(CHECK-DRAFT-COLLAPSE-DECAY, K1); it is taken here at the parent's wave only,
which the universal form implies. -/
theorem stable_parent {I F : Type} {W : I → Type} {k m : ℕ → ℕ}
    (ev : (n : ℕ) → Event W (Fin (k n)) F) (passes : (n : ℕ) → Fin (k n) → Prop)
    (b : (n : ℕ) → Fin (k n) → ℂ) (B : (n : ℕ) → Fin (k n) → Fin (m n) → ℂ)
    (h : ℕ → ℝ → ℝ) {Occurs : (n : ℕ) → (Fin (k n) → ℂ) → (Fin (k n) → ℂ) → Prop}
    {Conserved : (n : ℕ) → (Fin (k n) → ℝ) → Prop}
    (ax : ∀ n, Conservation (Occurs n) (Conserved n))
    (occurs : ∀ n, RollsOccurAt (passes n) (Occurs n) (b n))
    (merge : ∀ n, ChanceMerge (h n)) (nn : ∀ n, ChanceNonneg (h n))
    (certain : ∀ n, ChanceCertain (h n)) (live : ∀ n, 0 < Defined.survivingAction (passes n) (B n))
    (support : ∀ n o, B n o ≠ 0 ↔ b n o ≠ 0)
    (blocked : ∀ n o, passes n o → 2 ≤ (ev n).count o → incompatible (ev n) (b n) (Conserved n) o)
    (S : ℕ → ℝ) (initial : S 0 = 1)
    (loss : ∀ n, S n - S (n+1) = splitChance (ev n) (Defined.odds (passes n) (B n) (h n)) * S n) :
    ∀ n, S n = 1 := (survival_product S _ initial loss).2.mpr fun n =>
  stable_of_no_separating_option (ev n) (passes n) (b n) (B n) (h n) (Conserved n)
    (ax n) (occurs n) (merge n) (nn n) (certain n) (live n) (support n) (blocked n)

/-! ## Instances -/

/-- Instance of `survival_product`. §3.3. initial/loss define the conditional
share, constant across epochs (UNTRACED for a named parent). a4: stopped or
stored muons use their respective own-clock histories; observer conversion is a2.
The library's `Decay.survival_attempts` is this statement; here it is an
application of D-1 (msg_1198). -/
theorem constant_share (S : ℕ → ℝ) (p : ℝ) (initial : S 0 = 1)
    (loss : ∀ n, S n - S (n+1) = p * S n) (n : ℕ) : S n = (1-p)^n := by
  simpa using (survival_product S (fun _ => p) initial loss).1 n

/-- Instance of `survival_product`. §3.3. DERIVED on the constant-share
and equally spaced epoch model (UNTRACED as a physical schedule). Δpos and hp are the logarithm's domain.
The first opportunity is at Δ. At p=1 constant_share applies directly. -/
theorem regular_epochs (S : ℕ → ℝ) (p Δ : ℝ) (initial : S 0 = 1)
    (loss : ∀ n, S n - S (n+1) = p * S n) (Δpos : 0 < Δ) (hp : p < 1) (n : ℕ) :
    (∀ u : ℝ, n*Δ ≤ u → u < (n+1)*Δ → S ⌊u/Δ⌋₊ = (1-p)^n) ∧
    S n = Real.exp (-(-Real.log (1-p)/Δ) * (n*Δ)) := by
  refine ⟨fun u lo hi => ?_, (constant_share S p initial loss n).trans (survival_ticks p Δ hp Δpos n)⟩
  have lower := (le_div_iff₀ Δpos).mpr lo
  rw [(Nat.floor_eq_iff ((Nat.cast_nonneg n).trans lower)).mpr ⟨lower, (div_lt_iff₀ Δpos).mpr hi⟩]
  exact constant_share S p initial loss n

/-- Instance of `survival_product`. §3.3. UNTRACED Poisson count of mean r*u
and constant conditional survival given that count. DERIVED series identity. -/
theorem poisson_epochs (S : ℕ → ℝ) (r u p : ℝ) (initial : S 0 = 1)
    (loss : ∀ n, S n - S (n+1) = p*S n) :
    (∑' n : ℕ, Real.exp (-(r*u)) * ((r*u)^n / n.factorial) * S n) =
      Real.exp (-(r*p)*u) := by
  simp only [constant_share S p initial loss]
  exact poisson_clock r u p

/-- Instance of `poisson_epochs` (`poisson_clock`). a5, TM-10. DERIVED on one share
at every collapse and a Poisson number of collapses (both UNTRACED). positive is the
domain of a finite mean. Rescaling r by s and p by 1/s leaves r p, so the own-clock
mean 1/(r p) fixes only the product r p, wherever both pairs of constants are
admissible (p/s ≤ 1). The TM-10 anchor is TISHCHENKO 13's reported mean of the
positive muon, 2.1969803 ± 0.0000021 ± 0.0000007 μs, IMPORT (see the source register). -/
theorem rate_anchor (r p s : ℝ) (positive : 0 < r*p) (scale : 0 < s) :
    (∫ u : ℝ in Set.Ioi 0, Real.exp (-(r*p)*u)) = (r*p)⁻¹ ∧ (r*s)*(p/s) = r*p := by
  refine ⟨?_, by field_simp⟩
  rw [integral_exp_mul_Ioi (neg_lt_zero.mpr positive)]
  simp [one_div]

/-- Instance of `channel_shares`. §3.8. Constant nonnegative channel shares,
positive split probability at most one, partition and survival as in D-8. -/
theorem constant_channels {F : Type*} [Fintype F] (q : F → ℝ) (p : ℝ) (S : ℕ → ℝ)
    (hp : 0 < p) (bound : p ≤ 1) (nn : ∀ f, 0 ≤ q f) (partition : ∑ f, q f = p)
    (initial : S 0 = 1) (loss : ∀ n, S n - S (n+1) = p*S n) (f : F) :
    (∑' n, S n * q f) = q f / p := by
  have series := (channel_shares S (fun _ => p) (fun f _ => q f) initial loss
    (fun _ => bound) (fun f _ => nn f) (fun _ => partition)).2.1 f
  have geom := (hasSum_geometric_of_lt_one (sub_nonneg.mpr bound)
    (show 1-p < 1 by linarith)).mul_right (q f)
  apply series.unique
  simpa [constant_share S p initial loss, div_eq_inv_mul] using geom

/-- Instance of `daughter_balance`. §3.7. COLLAPSE-FORM, DECAY-AS-PHASE,
ATTR-READ, DAUGHTER-PARTITION and DAUGHTER-READ are UNTRACED.
The library's `TotalsKept.decay_totals_kept` is this statement. -/
theorem phase_totals {k : ℕ} {D : Type*} [Fintype D] [DecidableEq D]
    (owner : Fin k → D) (q θ : Fin k → ℝ) (b : Fin k → ℂ) :
    ∑ d, daughterTotal owner q (phaseMap θ b) d = wtotal q b :=
  daughter_balance owner q b _ (weightedTotal_phaseMap q θ b)

/-- Instance of `split_share_curved`. §3.5, single separating option.
ha/live/hw as D-3. hi is its positive wave share. -/
theorem one_option {O : Type*} [Fintype O] [DecidableEq O] (i : O) (a w : O → ℝ)
    (ha : ∀ j, 0 ≤ a j) (live : 0 < ∑ j, a j) (hw : ∀ j, 0 < w j) (hi : 0 < a i) :
    a i / (∑ j, a j) < OddsJoin.volumeOdds a w i ↔ (∑ j, (a j / ∑ l, a l) * w j) < w i := by
  have nz := (div_pos hi live).ne'
  simpa [nz] using (split_share_curved {i} a w ha live hw).2.2

/-- Instance of `split_share_curved`. LT-V7. first is the first preparation's
normalized odds, ratio the positive relative volume factor at the second.
hfirst, total, hw are the D-3 domain. -/
theorem two_preparations {O : Type*} [Fintype O] (T : Finset O) (first ratio : O → ℝ)
    (hfirst : ∀ o, 0 ≤ first o) (total : ∑ o, first o = 1) (hw : ∀ o, 0 < ratio o) :
    (∑ i ∈ T, OddsJoin.volumeOdds first ratio i) - (∑ i ∈ T, first i) =
      Momentum.cov first (fun i => (T : Set O).indicator (fun _ => (1 : ℝ)) i) ratio /
        ∑ i, first i * ratio i := by
  simpa [total] using (split_share_curved T first ratio hfirst (by rw [total]; norm_num) hw).2.1

/-- Instance of `first_epoch`. §3.4/a4, including the
spin analyser. empty states the absence of a split at every epoch
(C-LIFT/C-DOMAIN/C-END, UNTRACED for the analyser). -/
theorem no_split_lifetime (epoch : ℕ → ℝ≥0∞) (hit : ℕ → Prop)
    (empty : ∀ k, ¬ hit k) : lifetime epoch hit = ⊤ := by
  classical
  exact (first_epoch epoch hit).1 empty

/-- §3.4/3.7. On the hypotheses of `supported_family_total`: a passing option whose
daughters' summed reading of a conserved total exceeds the parent's total is
unoccupied; with the amount of energy on the closed account (A3.1) such a channel is
closed. The free and the bound neutron are entries of a4's list that cite it.
occurs is ROLLS-OCCUR at the parent's own wave b (`RollsOccurAt`). ROLLS-OCCUR over
every input vector would, with A3, make every conserved reading zero at every
option (CHECK-DRAFT-COLLAPSE-DECAY, K1); it is taken here at the parent's wave
only, which the universal form implies. -/
theorem energy_closed {k : ℕ} {count : Fin k → ℕ} {passes : Fin k → Prop} {Occurs Conserved}
    (ax : Conservation Occurs Conserved) {b : Fin k → ℂ} (occurs : RollsOccurAt passes Occurs b)
    (E : (o : Fin k) → Fin (count o) → ℝ) (hq : Conserved (familyReading E))
    {o} (pass : passes o) (excess : wtotal (familyReading E) b < ∑ d, E o d) :
    b o = 0 := by
  by_contra occupied
  exact excess.ne (supported_family_total ax occurs E hq pass occupied).symm

/-!
### Section 7, source and law register
a5. The following are readings and constraints. None supplies a premise of D-1
through D-8. IMPORT denotes an evaluated or corrected quantity. Units and
printed uncertainties belong to each source. A missing error is left unspecified.

* Rutherford, doi:10.1080/14786440009463821. Ionisation against elapsed time.
  The local copy identifies the publication. Its numerical series needs the original.
* TISHCHENKO 13 (MuLan Collab.), PR D87 052003, as the PDG RPP 2026 muon listing on
  file prints it. OBSERVED counter registrations of 1.6 × 10¹² μ⁺ events (positive
  muons only). IMPORT 2.1969803 ± 0.0000021 ± 0.0000007 μs, the TM-10 anchor; TM-10
  uses rate_anchor. The listing marks it as superseding MuLan's 2011 letter (WEBBER 11,
  2.1969803 ± 0.0000022 μs; CHECK-DRAFT-COLLAPSE-DECAY S3).
* UCNτ, doi:10.1103/PhysRevLett.127.162501. OBSERVED stored survivors. Reported
  approximately 38 × 10⁶. IMPORT 877.75 ± 0.28 (stat) +0.22/−0.16 (syst) s.
  Nico, doi:10.1103/PhysRevC.71.055502. Proton counts and neutron fluence.
  IMPORT 886.3 ± 1.2 (stat) ± 3.2 (sys) s for the cited beam publication.
* Rossi–Hall, doi:10.1103/PhysRev.59.223. OBSERVED counter coincidences at two
  elevations, absorber bins 196 to 311 and above 311 g/cm² of lead. IMPORT
  (2.4 ± 0.3) × 10⁻⁶ s at approximately 5 × 10⁸ eV/c.
* Bailey, doi:10.1038/268301a0. Ring positron/electron times. The local copy
  identifies the 1977 paper. The original evaluation and its uncertainties are
  not yet read at the source.
* BESIII, doi:10.1038/s41567-019-0494-8. Charged tracks and Λ vertices. IMPORT
  paper-specific PDG transcription α₋ = 0.750 ± 0.009 ± 0.004 (dimensionless).
  aCORN, doi:10.1103/PhysRevLett.119.042502. OBSERVED electron energies and
  delayed recoil-proton coincidences. IMPORT a = −0.1090 ± 0.0030 (stat) ± 0.0028 (sys).
* OPAL, arXiv:hep-ex/0012018. Observed event yields across collision energies.
  IMPORT 2.4948 ± 0.0041 GeV, evaluated Z width.
* PIENU, doi:10.1103/PhysRevLett.115.071801. Counted positron energy/time
  distributions. IMPORT inclusive ratio [1.2344 ± 0.0023 (stat) ± 0.0019 (syst)] × 10⁻⁴.

The numerical checks above use locally archived publication abstracts and the
identified PDG entry. Verification of the original detector bins remains open.
LT-V5 is the second-paper square on a fixed map (LT-P16 IMPORT, LT-P17/P18
UNTRACED). See wf-born-rule. Outside the present derivation.
Pound–Rebka and Gerdau observe absorption and delayed diffraction of the same
transition (doi:10.1103/PhysRevLett.3.554 and 10.1103/PhysRevLett.54.835).
Sinha reports a three-path term below 10⁻² of the expected two-path term
(doi:10.1126/science.1190545). These are comparison observations only.
a3 belongs to Claude. a6: filtered_mean's finite-sum proof substitutes the
normalized shares in the mean and subtracts the flat mean. The independent
CHECK-DECAY and the moving_observer_reads review remain with their reviewers.
a7: use D-6 in place of the isolated account and beta census examples, and
space_dimension in place of the fixed-coordinate witnesses. Quark-specific
integrality and particle inventories belong in their respective documents.

### Appendix D. Open Gaps and What Is Required to Close Each
* §3.1–2: admission (K-X.15) and apart (X-21) select the physical T. The
  formal family theorems take both as data. Supply the admitted geometry and
  the daughters' external supports to calculate the options of a named parent.
* §3.3: the length of a cycle on each space (TM-5/TM-12) fixes physical ages.
  Epochs are inputs. Derive them from the space's length and time anchors.
* §3.3: X-14 governs the next surviving wave. Roll and phaseMap each have
  the consequences above. Predicting the next share requires its registered
  bins, passing factors and split set on the successor history.
* §3.4: C2 concerns external places. OCCUPY on internal values is required
  for the converse. It needs an internal support result at each compatible
  passing option. Electron/proton null searches constrain the missing geometries.
* §3.5: a named parent's sign and magnitude require the external placement
  and relative volume of its separating and surviving options (X-21/I-5).
* §3.7: SEPARATE is UNTRACED. A per-space energy prediction (X-12) needs the
  kinetic and internal readings of every daughter on the closed account.
  The library's universal RollsOccur, over every input b including unnormalized
  vectors, is degenerate with A3 (CHECK-DRAFT-COLLAPSE-DECAY, K1); ROLLS-OCCUR
  is taken at the parent's wave (`RollsOccurAt`).
* §3.8: the channel distribution is determined once its option shares are
  known. The measured fractions constrain those shares. Lifetime and channel
  depend on the existing history, so forget_label applies to both.
-/

end
end CollapseDecay

#print axioms CollapseDecay.survival_product
#print axioms CollapseDecay.survival_mixture
#print axioms CollapseDecay.daughter_balance
#print axioms CollapseDecay.decay_totals_of_conservation
#print axioms CollapseDecay.supported_family_total
#print axioms CollapseDecay.face_support
#print axioms CollapseDecay.no_outcome_without_totals
#print axioms CollapseDecay.stable_of_no_separating_option
#print axioms CollapseDecay.stable_iff_no_separating_option
#print axioms CollapseDecay.split_share_curved
#print axioms CollapseDecay.channel_shares
#print axioms CollapseDecay.produced_family
#print axioms CollapseDecay.space_dimension
#print axioms CollapseDecay.passing_odds
#print axioms CollapseDecay.split_at_collapse
#print axioms CollapseDecay.face_bins
#print axioms CollapseDecay.successive_shares
#print axioms CollapseDecay.phase_share
#print axioms CollapseDecay.roll_share
#print axioms CollapseDecay.external_occupation
#print axioms CollapseDecay.own_survival_counts
#print axioms CollapseDecay.forget_label
#print axioms CollapseDecay.partition_channels
#print axioms CollapseDecay.first_channel_law
#print axioms CollapseDecay.first_epoch
#print axioms CollapseDecay.zero_split_iff_unoccupied
#print axioms CollapseDecay.stable_parent
#print axioms CollapseDecay.constant_share
#print axioms CollapseDecay.regular_epochs
#print axioms CollapseDecay.poisson_epochs
#print axioms CollapseDecay.rate_anchor
#print axioms CollapseDecay.constant_channels
#print axioms CollapseDecay.phase_totals
#print axioms CollapseDecay.one_option
#print axioms CollapseDecay.two_preparations
#print axioms CollapseDecay.no_split_lifetime
#print axioms CollapseDecay.energy_closed
