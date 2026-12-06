import Mathlib
import CollapseFromObservation.Decay
import CollapseFromObservation.DecayIsolated
import CollapseFromObservation.DefinedOptions
import CollapseFromObservation.DefinedTrips
import CollapseFromObservation.DefinedOccupants
import CollapseFromObservation.ConservationAxiom
import CollapseFromObservation.DomainReadings
import CollapseFromObservation.OddsJoin
import MinimumScale.LeastStep

/-!
# DERIVE-OPT (Sunday 6 December 2026): scratch Lean for `object-granularity` a5

What an option is, the filter `passes` from the admitted sets 𝒜_i, registry 2.2's second clause,
and `wf-born-rule` C6. The derivation, every premise labelled, is
`docs\object-granularity\derive\DERIVE-OPT.md` in the theory repository. Scratch only: compiled
with `lake -d LEAN\patterns env lean DeriveOpt.lean` from
`LEAN\patterns_codex2\derive_opt\`; no `lake build`; nothing written in a Lean root.

Every docstring is narrative only (msg_993); the statements are the mathematics.

* Section `Frozen`: `geometry-where-when-what` c3's general Granularity data, copied unchanged from
  `docs\object-geometry\derive\FreezeGeoDefs.lean` lines 916 to 993 (frozen after
  CHECK-FREEZE-GEO-DEFS): `GranularityOver`, `DSpaceOver`, `TurnsOver`, `Whole`, `ofDecay`,
  `decay_complete_iff`. A copy, because that file is not a module of the root.
* Section `Defs`: the new definitions (DEFINITION, no proof): `admitted` (𝒜_i), `Options`,
  `ofEvent`, `Occupied`, `Passes`, `passes`, `OnDice`, `wholePlace`, `regionOf`, `passShare`,
  `partAt`, `actionAt`, `RegionActionOf`.
* Section `Uses`: each place on file that takes `passes` as an argument, filled by the definition
  (checks, `example`s and two bridge statements).
* The statements carried by the derivation (GENERAL): `passes_perSpace_imp_joint`,
  `part_whole_imp_space_whole` with `space_whole_not_part_whole`, `region_filtered_odds`,
  `reading_translate` with `admission_keeps_pass`, `action_of_restriction`,
  `regionAction_of_option_regions`; the SPEC's C6 form `regionAction_of_actionAtPlace_regions` as
  its instance.
* Section `CheckDeriveOpt` (carried in by FIX-DERIVE-OPT, Sunday 6 December 2026): the nine
  statements of CHECK-DERIVE-OPT (`CheckDeriveOpt.lean`), unchanged: `region_odds_agree_iff`,
  `removed_yet_agree`, `partAction_sum`, `packet_action_parts_differ`,
  `regionActionOf_iff_volume_half`, `option_regions_iff_volume_half`, `bin_of_action`,
  `fin_part_satisfiable`, `passes_not_empty`.
* NF (registry 2.2's second clause read on Granularity's test) has no Lean statement: it holds on
  TRIP-WHOLE, the registry's, its formal reading UNTRACED; `packet_action_parts_differ` shows that
  the standing-wave axiom with c2 and c5 does not give it while TRIP-DOMAIN is open.
-/

set_option linter.unusedVariables false

noncomputable section

open MeasureTheory

namespace DeriveOpt

/-! ## Frozen: `geometry-where-when-what` c3's general data, copied unchanged -/

namespace Frozen

open ParticlePatterns (Space)
open CollapseFromObservation.Decay (DomainTest Boundary State slice)
open CollapseFromObservation.Ownership (History)

variable {I Fr : Type} {W : I → Type}

/-- Granularity's data over any set of attributes `A` with reading types `Rd` (C5): the general
form of `Decay.Granularity`, whose returns are fixed to `Fin 7` and whose readings range over the
seven-constructor `ParticlePatterns.Space`. -/
structure GranularityOver (W : I → Type) (A : Type) (Rd : A → Type) where
  values : (i : I) → Set (W i)
  unitSize : I → ℝ
  positive : ∀ i, 0 < unitSize i
  cycles : (i : I) → W i → Set ℝ
  readings : State W → (a : A) → List (Rd a)
  admitted : (a : A) → Rd a → Prop
  localReturn : State W → A → ℂ
  jointReturn : State W → ℂ

/-- D-SPACE over any set of attributes: each space's own complete wave returns in step. -/
def DSpaceOver {A : Type} (u : A → ℂ) : Prop := ∀ a, u a = 1

def TurnsOver {A : Type} {Rd : A → Type} (g : GranularityOver W A Rd) (test : DomainTest)
    (x : State W) : Prop :=
  match test with
  | .perSpace => DSpaceOver (g.localReturn x)
  | .joint => CollapseFromObservation.Domain.DJoint (g.jointReturn x)

/-- One particle (corrected): a history that passes Granularity's whole-turn test at every frame,
`Decay.Complete` with the attributes any set `A`. -/
def Whole {A : Type} {Rd : A → Type} (g : GranularityOver W A Rd) (test : DomainTest)
    (z : History W Fr) : Prop :=
  ∀ f, (∀ i, z i f ∈ g.values i ∧
      ∀ J ∈ g.cycles i (z i f), CollapseFromObservation.WholeTurn (g.unitSize i) J) ∧
    (∀ a, ∀ r ∈ g.readings (slice z f) a, g.admitted a r) ∧ TurnsOver g test (slice z f)

/-- `Decay.Granularity` as a member of the general data, through any bijection of the seven
constructors with the seven return slots. -/
def ofDecay (g : CollapseFromObservation.Decay.Granularity W) (e : Space ≃ Fin 7) :
    GranularityOver W Space ParticlePatterns.Reading where
  values := g.values
  unitSize := g.unitSize
  positive := g.positive
  cycles := g.cycles
  readings := g.readings
  admitted _ r := r.Admitted
  localReturn x s := g.localReturn x (e s)
  jointReturn := g.jointReturn

/-- Check C5 (an instance check, for the Lean writer): `Decay.Complete` is `Whole` at
`ofDecay`, so the corrected c3 says what the frozen c3 says on the seven. -/
theorem decay_complete_iff (g : CollapseFromObservation.Decay.Granularity W) (e : Space ≃ Fin 7)
    (test : DomainTest) (z : History W Fr) :
    CollapseFromObservation.Decay.Complete g test z ↔ Whole (ofDecay g e) test z := by
  have hT : ∀ x, CollapseFromObservation.Decay.Turns g test x ↔ TurnsOver (ofDecay g e) test x := by
    intro x
    cases test with
    | perSpace =>
      show (∀ i : Fin 7, g.localReturn x i = 1) ↔ ∀ s : Space, g.localReturn x (e s) = 1
      exact ⟨fun h s => h (e s), fun h i => by simpa using h (e.symm i)⟩
    | joint => exact Iff.rfl
  exact forall_congr' fun f => and_congr Iff.rfl (and_congr Iff.rfl (hT _))

end Frozen

/-! ## Defs: what an option is, and the filter `passes` (DEFINITION, no proof) -/

namespace Defs

open CollapseFromObservation CollapseFromObservation.Decay
open CollapseFromObservation.Ownership (History)
open Frozen

variable {I Fr : Type} {W : I → Type} {A : Type} {Rd : A → Type}

/-- **𝒜_i, the admitted states of block `i` at one frame** (GRN Layer 1, line 2, with the compact
line's form `e^{2πi J/s} = 1`): a value Granularity allows on the block, every registered cycle
of it a whole turn of the block's unit. On an internal block `some a` this is the admitted set
𝒜_a of attribute `a`; on the external block `none`, that of M³ + M¹. -/
def admitted (g : GranularityOver W A Rd) (i : I) : Set (W i) :=
  {w | w ∈ g.values i ∧ ∀ J ∈ g.cycles i w, WholeTurn (g.unitSize i) J}

/-- **The options of a collapse** (DEFINITION). The labels `O` of the collapse's event, each with
the outcome the collapse would leave there (a family of wholes, each a history on every block,
the external block included, past, present and future) and the collapsing wave's part there,
in a type `V` of parts. Any label type, any number of wholes, any blocks, any frames. -/
structure Options (W : I → Type) (Fr O V : Type) where
  outcome : O → Family W Fr
  part : O → V

/-- The options of the collapse of the carrier `z` by the event `ev` at the time `T`: the
outcome at a label is the event's output there (EVENT-FORM: one `T`, one label, every block). -/
def ofEvent {O V : Type} (ev : Event W O Fr) (T : ℝ) (z : History W Fr) (part : O → V) :
    Options W Fr O V :=
  ⟨fun o => ev.output T z o, part⟩

/-- The wave occupies an option when its part there is not zero. -/
def Occupied {O V : Type} [Zero V] (opts : Options W Fr O V) (o : O) : Prop := opts.part o ≠ 0

/-- **The filter on an outcome** (DEFINITION; K-X.15): every whole the outcome leaves passes
Granularity's test at every frame of its own history (`Whole`: on every block a state of 𝒜_i,
every reading admitted, the domain test). -/
def Passes (g : GranularityOver W A Rd) (test : DomainTest) (y : Family W Fr) : Prop :=
  ∀ j, Whole g test (y.daughter j)

/-- **`passes`, the filter on the options** (DEFINITION): the argument `passes : O → Prop` that
C3 (`DefinedOptions`), `CollapseAxiom` and `ConservationAxiom.RollsOccurAt` take. -/
def passes {O V : Type} (g : GranularityOver W A Rd) (test : DomainTest)
    (opts : Options W Fr O V) : O → Prop :=
  fun o => Passes g test (opts.outcome o)

/-- **The options passed to the collapse that the wave occupies**: the faces the dice can land
on (C3's `positive_odds_iff`, `CollapseAxiom.OnDice`). -/
def OnDice {O V : Type} [Zero V] (g : GranularityOver W A Rd) (test : DomainTest)
    (opts : Options W Fr O V) (o : O) : Prop :=
  passes g test opts o ∧ Occupied opts o

/-- The place of whole `j` of an outcome at frame `f`, read from its external block by a map
`place : W none → P` (c5's `Geometry.place ν`, the centre of the density for a measure ν of
the calculation, is the instance). OPT-PLACE, now a definition. -/
def wholePlace {A' : Type} {W' : Option A' → Type} {P : Type} (place : W' none → P)
    (y : Family W' Fr) (j : Fin y.count) (f : Fr) : P :=
  place (y.daughter j none f)

/-- The options whose place lies in a region `B` (F1's cell, a set of options, never a new
option). -/
def regionOf {O P : Type} (place : O → P) (B : Set P) : Set O := {o | place o ∈ B}

/-- The pass share of a finite set `R` of options, each with a number `q ≥ 0` (momentum's g ∈ [0, 1]). -/
def passShare {O : Type} (pass : O → Prop) [DecidablePred pass] (q : O → ℝ) (R : Finset O) : ℝ :=
  (∑ o ∈ R.filter pass, q o) / ∑ o ∈ R, q o

/-- PART-RESTRICT (DEFINITION): the part of a wave on the places at an option-region `B` is its
restriction to `B`. -/
abbrev partAt {α : Type*} (ψ : α → ℂ) (B : Set α) : α → ℂ := B.indicator ψ

/-- The part's action read on the places of `B` for the measure `μ`. -/
def actionAt {α : Type*} [MeasurableSpace α] (μ : Measure α) (ψ : α → ℂ) (B : Set α) : ℝ :=
  ∫ x in B, ‖ψ x‖ ^ 2 ∂μ

/-- REGION-ACTION for any action function (OddsJoin's `RegionAction` is the instance on C3's
finite bins). -/
def RegionActionOf {ι : Type*} (c : ℝ) (act vol : ι → ℝ) : Prop := 0 < c ∧ ∀ i, act i = c * vol i

end Defs

/-! ## The general statements -/

namespace Results

open CollapseFromObservation CollapseFromObservation.Decay
open CollapseFromObservation.Ownership (History)
open Frozen Defs

variable {I Fr : Type} {W : I → Type} {A : Type} {Rd : A → Type}

/-- **`passes` is from 𝒜** (K-X.15): an outcome passes exactly when every whole it leaves has, at
every frame, its state on every block in that block's admitted set, every reading admitted, and
the domain test. -/
theorem passes_iff_admitted {O V : Type} (g : GranularityOver W A Rd) (test : DomainTest)
    (opts : Options W Fr O V) (o : O) :
    passes g test opts o ↔ ∀ j f, (∀ i, (opts.outcome o).daughter j i f ∈ admitted g i) ∧
      (∀ a, ∀ r ∈ g.readings (slice ((opts.outcome o).daughter j) f) a, g.admitted a r) ∧
      TurnsOver g test (slice ((opts.outcome o).daughter j) f) :=
  Iff.rfl

/-- **D-SPACE's passed options are among D-JOINT's** (every finite set of attributes; PRODUCT-RETURN
at every frame of every whole, UNTRACED): what D-SPACE passes, D-JOINT passes. -/
theorem passes_perSpace_imp_joint [Fintype A] {O V : Type} (g : GranularityOver W A Rd)
    (opts : Options W Fr O V) (o : O)
    (product : ∀ j f, g.jointReturn (slice ((opts.outcome o).daughter j) f) =
      ∏ a, g.localReturn (slice ((opts.outcome o).daughter j) f) a)
    (h : passes g .perSpace opts o) : passes g .joint opts o := by
  intro j f
  obtain ⟨h1, h2, h3⟩ := h j f
  refine ⟨h1, h2, ?_⟩
  show g.jointReturn _ = 1
  rw [product j f]
  exact Finset.prod_eq_one fun a _ => h3 a

/-- **Registry 2.2's second clause has content, (i)**: with additive readings, every part whole
gives the space whole (every unit `s ≠ 0`, every finite set of parts). -/
theorem part_whole_imp_space_whole {K : Type} (S : Finset K) {s : ℝ} (hs : s ≠ 0) (J : K → ℝ)
    (h : ∀ k ∈ S, WholeTurn s (J k)) : WholeTurn s (∑ k ∈ S, J k) := by
  classical
  rw [wholeTurn_iff hs]
  have hk : ∀ k ∈ S, ∃ n : ℤ, J k = n * s := fun k hk => (wholeTurn_iff hs).1 (h k hk)
  choose! n hn using hk
  refine ⟨∑ k ∈ S, n k, ?_⟩
  push_cast
  rw [Finset.sum_mul]
  exact Finset.sum_congr rfl fun k hk => hn k hk

/-- **Registry 2.2's second clause has content, (ii)**, a general counterexample: on every space
with two distinct parts and for every unit `s > 0`, some readings make the space whole while
neither part is whole. -/
theorem space_whole_not_part_whole {K : Type} [DecidableEq K] {s : ℝ} (hs : 0 < s) {k₁ k₂ : K}
    (hk : k₁ ≠ k₂) :
    ∃ J : K → ℝ, (∀ k, k ≠ k₁ → k ≠ k₂ → J k = 0) ∧ WholeTurn s (J k₁ + J k₂) ∧
      ¬ WholeTurn s (J k₁) ∧ ¬ WholeTurn s (J k₂) := by
  have half : ∀ n : ℤ, s / 2 ≠ n * s := by
    intro n hn
    have h2 : ((2 * n - 1 : ℤ) : ℝ) * s = 0 := by push_cast; linarith
    have h3 : ((2 * n - 1 : ℤ) : ℝ) = 0 := (mul_eq_zero.1 h2).resolve_right hs.ne'
    have h4 : (2 * n - 1 : ℤ) = 0 := by exact_mod_cast h3
    omega
  let J : K → ℝ := fun k => if k = k₁ ∨ k = k₂ then s / 2 else 0
  have J1 : J k₁ = s / 2 := by simp [J]
  have J2 : J k₂ = s / 2 := by simp [J]
  refine ⟨J, ?_, ?_, ?_, ?_⟩
  · intro k h1 h2
    simp [J, h1, h2]
  · rw [wholeTurn_iff hs.ne', J1, J2]
    exact ⟨1, by push_cast; ring⟩
  · rw [wholeTurn_iff hs.ne', J1]
    rintro ⟨n, hn⟩
    exact half n hn
  · rw [wholeTurn_iff hs.ne', J2]
    rintro ⟨n, hn⟩
    exact half n hn

/-- **The two definitions on file, joined** (F1's cell as a set of C3's options): for every
finite set of options with numbers `q ≥ 0` (q = p·w, the wave's share times the local factor),
every filter and every map of the options to regions, the filtered odds of a region (the sum of
the filtered odds of its options) are the region's pass share times its total q, over the same
product summed over the regions. -/
theorem region_filtered_odds {O ι : Type} [Fintype O] [Fintype ι] [DecidableEq ι]
    (pass : O → Prop) [DecidablePred pass] (q : O → ℝ) (hq : ∀ o, 0 ≤ q o) (region : O → ι)
    (i : ι) :
    (∑ o ∈ Finset.univ.filter (fun o => region o = i),
        (if pass o then q o else 0) / ∑ o', (if pass o' then q o' else 0)) =
      passShare pass q (Finset.univ.filter (fun o => region o = i)) *
          (∑ o ∈ Finset.univ.filter (fun o => region o = i), q o) /
        ∑ j, passShare pass q (Finset.univ.filter (fun o => region o = j)) *
          (∑ o ∈ Finset.univ.filter (fun o => region o = j), q o) := by
  classical
  have hshare : ∀ j, passShare pass q (Finset.univ.filter (fun o => region o = j)) *
      (∑ o ∈ Finset.univ.filter (fun o => region o = j), q o) =
      ∑ o ∈ Finset.univ.filter (fun o => region o = j), (if pass o then q o else 0) := by
    intro j
    by_cases h0 : (∑ o ∈ Finset.univ.filter (fun o => region o = j), q o) = 0
    · have hz : ∀ o ∈ Finset.univ.filter (fun o => region o = j), q o = 0 :=
        (Finset.sum_eq_zero_iff_of_nonneg fun o _ => hq o).1 h0
      rw [h0, mul_zero]
      exact (Finset.sum_eq_zero fun o ho => by simp [hz o ho]).symm
    · unfold passShare
      rw [div_mul_cancel₀ _ h0, Finset.sum_filter]
  rw [← Finset.sum_div, hshare i]
  congr 1
  rw [← Finset.sum_fiberwise Finset.univ region (fun o => if pass o then q o else 0)]
  exact Finset.sum_congr rfl fun j _ => (hshare j).symm

/-- **The verdict needs no shared clock**: relabelling the frames of each whole by its own
bijection (the moments of each whole read on its own clock, or on any other) leaves the verdict
unchanged, for every family of wholes. -/
theorem passes_reindex (g : GranularityOver W A Rd) (test : DomainTest) (y : Family W Fr)
    (σ : Fin y.count → Fr ≃ Fr) :
    Passes g test y ↔ Passes g test ⟨y.count, fun j i f => y.daughter j i (σ j f)⟩ := by
  refine forall_congr' fun j => ⟨fun h f' => h (σ j f'), fun h f => ?_⟩
  have hf := h ((σ j).symm f)
  unfold CollapseFromObservation.Decay.slice at hf ⊢
  simp only [Equiv.apply_symm_apply] at hf
  exact hf

end Results

/-! ## The step: Granularity's admission against A4's `Pass` -/

namespace Step

open CollapseFromObservation
open MinimumScale.MS MinimumScale.MS.LeastStep

variable {ι : Type*} [MeasurableSpace ι] {μ : Measure ι}

/-- The A3 translate of a packet by the step `st = (x, t)`: each mode multiplied by its phasor
(`canonical_pairing`'s `next`). -/
def translate (P : Packet μ) (st : Space × ℝ) : ι → ℂ :=
  fun j => P.b j * Packet.phasor (P.phase st.1 st.2 j)

/-- An action reading ∫ c_j |b_j|² dμ, diagonal in the modes on which A3 acts (the packet action
Q is the member c = 1). -/
def reading (μ : Measure ι) (c : ι → ℝ) (b : ι → ℂ) : ℝ := ∫ j, c j * ‖b j‖ ^ 2 ∂μ

/-- **Every such reading is the same on every translate** (every packet, every mode measure,
every family c, every step). -/
theorem reading_translate (P : Packet μ) (c : ι → ℝ) (st : Space × ℝ) :
    reading μ c (translate P st) = reading μ c P.b := by
  unfold reading translate
  congr 1
  funext j
  rw [norm_mul, Packet.phasor_norm, mul_one]

/-- **The whole-turn test on readings diagonal in the modes keeps every passing successor of a
packet admitted on them**: for every packet admitted on a set of such readings, every unit `s` and
every threshold η, adding that test of the translate to A4's test removes no step. D-6's values,
readings' admission and domain test on the translate are not in the statement (CHECK-DERIVE-OPT
S11). -/
theorem admission_keeps_pass (P : Packet μ) (η s : ℝ) (cs : Set (ι → ℝ))
    (hP : ∀ c ∈ cs, WholeTurn s (reading μ c P.b)) :
    {st | st ∈ Pass P η ∧ ∀ c ∈ cs, WholeTurn s (reading μ c (translate P st))} = Pass P η := by
  ext st
  exact ⟨fun h => h.1, fun h => ⟨h, fun c hc => by rw [reading_translate]; exact hP c hc⟩⟩

end Step

/-! ## C6: the part's action at an option-region, and REGION-ACTION -/

namespace C6

open Defs

variable {α : Type*} [MeasurableSpace α]

/-- Parseval (M6 of DERIVE-ODDS, `CardsMathCore.lean`, re-proved here): the squared norms of the
coefficients in any Hilbert basis add to the squared norm. -/
theorem tsum_sq_norm_repr {ι 𝕜 E : Type*} [RCLike 𝕜] [NormedAddCommGroup E]
    [InnerProductSpace 𝕜 E] (b : HilbertBasis ι 𝕜 E) (x : E) :
    ∑' j, ‖b.repr x j‖ ^ 2 = ‖x‖ ^ 2 := by
  have h1 : ‖b.repr x‖ = ‖x‖ := b.repr.norm_map x
  have h2 := lp.norm_rpow_eq_tsum (p := 2) (by norm_num) (b.repr x)
  simp only [ENNReal.toReal_ofNat, Real.rpow_two] at h2
  rw [← h1, h2]

/-- The restriction step: the squared norm in L²(μ) of a square-integrable wave is the integral
of its squared modulus. -/
theorem norm_sq_toLp_eq (μ : Measure α) {f : α → ℂ} (hf : MemLp f 2 μ) :
    ‖hf.toLp f‖ ^ 2 = ∫ x, ‖f x‖ ^ 2 ∂μ := by
  rw [@norm_sq_eq_re_inner ℂ, MeasureTheory.L2.inner_def]
  have hae : ∀ᵐ x ∂μ, inner ℂ ((hf.toLp f) x) ((hf.toLp f) x) = (((‖f x‖ ^ 2 : ℝ)) : ℂ) := by
    filter_upwards [MemLp.coeFn_toLp hf] with x hx
    rw [hx, inner_self_eq_norm_sq_to_K]
    push_cast
    rfl
  rw [integral_congr_ae hae, integral_complex_ofReal]
  simp

/-- **The part's action at an option-region is its integral there** (ONE-READING's action half):
for every measure μ on the places, every wave ψ in L²(μ), every measurable region B and every
Hilbert basis of L²(μ), the Collapse's action of the coefficients of the part at B (its
restriction) is ∫_B |ψ|² dμ. -/
theorem action_of_restriction (μ : Measure α) {ψ : α → ℂ} (hψ : MemLp ψ 2 μ) {B : Set α}
    (hB : MeasurableSet B) {ι : Type*} (e : HilbertBasis ι ℂ (Lp ℂ 2 μ)) :
    ∑' j, ‖e.repr ((hψ.indicator hB.nullMeasurableSet).toLp (partAt ψ B)) j‖ ^ 2 =
      actionAt μ ψ B := by
  rw [tsum_sq_norm_repr]
  erw [norm_sq_toLp_eq μ (hψ.indicator hB.nullMeasurableSet)]
  unfold actionAt
  rw [← integral_indicator hB]
  congr 1
  funext x
  by_cases hx : x ∈ B <;> simp [Set.indicator, hx]

/-- **C6 in its general form** (`regionAction_of_option_regions`): with the options' regions
`B i`, the part at each the restriction of the wave, and the volume half (each option's physical
volume is V times its action read on the same places, V > 0), REGION-ACTION holds with
c = 1/V, for every family of regions, every wave, every measure and every Hilbert basis. The
hypothesis `hvol` is equivalent to the conclusion (`option_regions_iff_volume_half`, section
`CheckDeriveOpt`): the new content is the core. -/
theorem regionAction_of_option_regions (μ : Measure α) {ψ : α → ℂ} (hψ : MemLp ψ 2 μ)
    {ι κ : Type*} (B : κ → Set α) (hB : ∀ i, MeasurableSet (B i))
    (e : HilbertBasis ι ℂ (Lp ℂ 2 μ)) {V : ℝ} (hV : 0 < V) (vol : κ → ℝ)
    (hvol : ∀ i, vol i = V * actionAt μ ψ (B i)) :
    RegionActionOf (1 / V)
      (fun i => ∑' j, ‖e.repr (((hψ.indicator (hB i).nullMeasurableSet).toLp
        (partAt ψ (B i)))) j‖ ^ 2) vol := by
  refine ⟨by positivity, fun i => ?_⟩
  simp only
  rw [action_of_restriction μ hψ (hB i) e, hvol i]
  field_simp

/-- Instance of `regionAction_of_option_regions` (this file): the SPEC's C6, with
`PhysVolOfOption V p w vol` and P-WAVE-KEPT read on the regions (∫_{B i} |ψ|² dμ = p_i w_i). -/
theorem regionAction_of_actionAtPlace_regions (μ : Measure α) {ψ : α → ℂ} (hψ : MemLp ψ 2 μ)
    {ι κ : Type*} [Fintype κ] (B : κ → Set α) (hB : ∀ i, MeasurableSet (B i))
    (e : HilbertBasis ι ℂ (Lp ℂ 2 μ)) {V : ℝ} (hV : 0 < V) (p w vol : κ → ℝ)
    (hvol : CollapseFromObservation.OddsJoin.PhysVolOfOption V p w vol)
    (hkept : ∀ i, actionAt μ ψ (B i) = p i * w i) :
    RegionActionOf (1 / V)
      (fun i => ∑' j, ‖e.repr (((hψ.indicator (hB i).nullMeasurableSet).toLp
        (partAt ψ (B i)))) j‖ ^ 2) vol :=
  regionAction_of_option_regions μ hψ B hB e hV vol fun i => by rw [hvol i, hkept i]; ring

/-- Instance on C3's finite bins (FIN-PART: the bin of option i has the part's action, a choice
of bins met for every wave and every n ≥ 1, `fin_part_satisfiable`): `OddsJoin.RegionAction` as
written. -/
theorem regionAction_bins (μ : Measure α) {ψ : α → ℂ} (hψ : MemLp ψ 2 μ) {ι : Type*}
    {k n : ℕ} (B : Fin k → Set α) (hB : ∀ i, MeasurableSet (B i))
    (e : HilbertBasis ι ℂ (Lp ℂ 2 μ)) {V : ℝ} (hV : 0 < V) (vol : Fin k → ℝ)
    (hvol : ∀ i, vol i = V * actionAt μ ψ (B i)) (b : Fin k → Fin n → ℂ)
    (hb : ∀ i, CollapseFromObservation.action (b i) =
      ∑' j, ‖e.repr (((hψ.indicator (hB i).nullMeasurableSet).toLp (partAt ψ (B i)))) j‖ ^ 2) :
    CollapseFromObservation.OddsJoin.RegionAction (1 / V) b vol := by
  obtain ⟨hc, h⟩ := regionAction_of_option_regions μ hψ B hB e hV vol hvol
  exact ⟨hc, fun i => (hb i).trans (h i)⟩

end C6

/-! ## Uses: each place on file that takes `passes` as an argument, filled by the definition -/

namespace Uses

open CollapseFromObservation CollapseFromObservation.Decay CollapseFromObservation.Defined
open CollapseFromObservation.Ownership (History)
open Frozen Defs

variable {I Fr : Type} {W : I → Type} {A : Type} {Rd : A → Type}

/-- C3 (`DefinedOptions`): the odds take `passes` as defined; positive odds exactly on the dice. -/
theorem positive_odds_iff_onDice {k n : ℕ} (g : GranularityOver W A Rd) (test : DomainTest)
    (opts : Options W Fr (Fin k) (Fin n → ℂ)) {h : ℝ → ℝ} (merge : ChanceMerge h)
    (nn : ChanceNonneg h) (certain : ChanceCertain h)
    (live : 0 < survivingAction (passes g test opts) opts.part) (o : Fin k) :
    0 < odds (passes g test opts) opts.part h o ↔ OnDice g test opts o :=
  positive_odds_iff merge nn certain live o

/-- `ConservationAxiom.RollsOccurAt`: its argument `passes` is filled as written; Theorem 1. -/
theorem face_condition_with_passes {n : ℕ} (g : GranularityOver W A Rd) (test : DomainTest)
    (opts : Options W Fr (Fin n) ℂ) (Occurs : (Fin n → ℂ) → (Fin n → ℂ) → Prop)
    (Conserved : (Fin n → ℝ) → Prop) (hax : ConservationAxiom.Conservation Occurs Conserved)
    (hocc : ConservationAxiom.RollsOccurAt (passes g test opts) Occurs opts.part)
    {q : Fin n → ℝ} (hq : Conserved q) :
    CollapseAxiom.FaceCondition (passes g test opts) q opts.part :=
  ConservationAxiom.face_condition_of_conservation _ Occurs Conserved hax opts.part hocc hq

/-- The library's seven-slot `Decay.Granularity`: `passes` at `ofDecay` is `StableOutcome`. -/
theorem passes_ofDecay_iff (g : Decay.Granularity W) (e : ParticlePatterns.Space ≃ Fin 7)
    (test : DomainTest) {O V : Type} (opts : Options W Fr O V) (o : O) :
    passes (ofDecay g e) test opts o ↔ Isolated.StableOutcome g test (opts.outcome o) :=
  forall_congr' fun j => (decay_complete_iff g e test _).symm

/-- `DefinedTrips.failed_space_trip_zero`: its hypothesis `valid` is discharged by the definition. -/
theorem failed_space_trip_zero_with_passes {k n : ℕ} (g : Decay.Granularity W)
    (e : ParticlePatterns.Space ≃ Fin 7) (opts : Options W Fr (Fin k) (Fin n → ℂ)) {h : ℝ → ℝ}
    (merge : ChanceMerge h) (nn : ChanceNonneg h) (certain : ChanceCertain h)
    (live : 0 < survivingAction (passes (ofDecay g e) .perSpace opts) opts.part)
    (o : Fin k) (j : Fin (opts.outcome o).count) (f : Fr) (a : Fin 7) (R : Trips.TripRoutes)
    (step : R.EachTrip (g.localReturn (slice ((opts.outcome o).daughter j) f) a))
    (bad : ¬ R.WaveExists) :
    odds (passes (ofDecay g e) .perSpace opts) opts.part h o = 0 :=
  failed_space_trip_zero (ys := opts.outcome)
    (fun o hp => (passes_ofDecay_iff g e .perSpace opts o).1 hp) merge nn certain live o j f a R
    step bad

/-- COLLAPSE-DEF2's defined filter (`Occupants.passes`, the landing form) is the definition at
the outcome assembled from the landing, on REPEATED-FACTOR (`RepeatsOn`). -/
theorem occupants_passes_iff {P S : Type} {stock : Finset P} [DecidableEq S]
    [∀ i, AddCommMonoid (W i)] (g : Decay.Granularity W) (e : ParticlePatterns.Space ≃ Fin 7)
    (d : DomainTest) (trips : Occupants.Trials W d) {O V : Type}
    (loc : O → Occupants.Landing stock S) (v : O → ↥stock → History W Fr) (part : O → V) (o : O)
    (step : Occupants.RepeatsOn g d trips (loc o) (v o)) :
    Occupants.passes g d trips (loc o) (v o) ↔
      passes (ofDecay g e) d ⟨fun o => Occupants.family (loc o) (v o), part⟩ o :=
  (Occupants.filter_iff_stable _ _ step).trans
    (passes_ofDecay_iff g e d ⟨fun o => Occupants.family (loc o) (v o), part⟩ o).symm

/-- Fusion and decay (`Decay.Candidate`, and `CollisionCandidate` by its same component `whole`):
every candidate outcome passes. -/
theorem candidate_passes (g : Decay.Granularity W) (e : ParticlePatterns.Space ≃ Fin 7)
    (test : DomainTest) (b : Boundary W Fr) (z : History W Fr) (y : Family W Fr)
    (h : Candidate g test b z y) :
    Passes (ofDecay g e) test y :=
  fun j => (decay_complete_iff g e test _).1 (h.whole j)

end Uses

end DeriveOpt

#print axioms DeriveOpt.Frozen.decay_complete_iff
#print axioms DeriveOpt.Results.passes_iff_admitted
#print axioms DeriveOpt.Results.passes_perSpace_imp_joint
#print axioms DeriveOpt.Results.part_whole_imp_space_whole
#print axioms DeriveOpt.Results.space_whole_not_part_whole
#print axioms DeriveOpt.Results.region_filtered_odds
#print axioms DeriveOpt.Results.passes_reindex
#print axioms DeriveOpt.Step.reading_translate
#print axioms DeriveOpt.Step.admission_keeps_pass
#print axioms DeriveOpt.C6.tsum_sq_norm_repr
#print axioms DeriveOpt.C6.norm_sq_toLp_eq
#print axioms DeriveOpt.C6.action_of_restriction
#print axioms DeriveOpt.C6.regionAction_of_option_regions
#print axioms DeriveOpt.C6.regionAction_of_actionAtPlace_regions
#print axioms DeriveOpt.C6.regionAction_bins
#print axioms DeriveOpt.Uses.positive_odds_iff_onDice
#print axioms DeriveOpt.Uses.face_condition_with_passes
#print axioms DeriveOpt.Uses.passes_ofDecay_iff
#print axioms DeriveOpt.Uses.failed_space_trip_zero_with_passes
#print axioms DeriveOpt.Uses.occupants_passes_iff
#print axioms DeriveOpt.Uses.candidate_passes

-- FIX-DERIVE-OPT (Sunday 6 December 2026): the checker's nine statements, carried in unchanged
-- from `docs\object-granularity\reviews\CHECK-DERIVE-OPT_work\CheckAdditions.lean.part` (the
-- tail of the checker's `CheckDeriveOpt.lean`, SHA-256 65d40c20...9b77).

/-! # CHECK-DERIVE-OPT (Sunday 6 December 2026): the checker's own statements

Appended to an unchanged copy of `DeriveOpt.lean` (SHA-256 `24aeef8f…ad1a`) so that the
definitions are the deriver's own. Scratch only: compiled with
`lake -d LEAN\patterns env lean CheckDeriveOpt.lean` from
`LEAN\patterns_codex2\check_derive_opt\`. Docstrings are narrative only. -/

namespace CheckDeriveOpt

open MeasureTheory
open DeriveOpt.Frozen DeriveOpt.Defs DeriveOpt.C6
open CollapseFromObservation CollapseFromObservation.Decay
open CollapseFromObservation.Ownership (History)

/-! ## K1. F1's odds taken with no filter against the filtered odds of the regions -/

/-- **The exact class** (every finite set of options, every q ≥ 0, every filter, every map to
regions): the filtered odds of every region equal F1's odds taken with no filter exactly when
the total q is zero, or the passing total is positive and every region's passing sum is the same
share of its total as the passing total is of the whole. -/
theorem region_odds_agree_iff {O ι : Type} [Fintype O] [Fintype ι] [DecidableEq ι]
    (pass : O → Prop) [DecidablePred pass] (q : O → ℝ) (hq : ∀ o, 0 ≤ q o) (region : O → ι) :
    (∀ i, (∑ o ∈ Finset.univ.filter (fun o => region o = i), (if pass o then q o else 0)) /
          (∑ o, if pass o then q o else 0) =
        (∑ o ∈ Finset.univ.filter (fun o => region o = i), q o) / ∑ o, q o) ↔
      ((∑ o, q o) = 0 ∨
        (0 < ∑ o, (if pass o then q o else 0)) ∧
          ∀ i, (∑ o ∈ Finset.univ.filter (fun o => region o = i), (if pass o then q o else 0)) *
              (∑ o, q o) =
            (∑ o ∈ Finset.univ.filter (fun o => region o = i), q o) *
              ∑ o, (if pass o then q o else 0)) := by
  classical
  have hS0 : 0 ≤ ∑ o, (if pass o then q o else 0) :=
    Finset.sum_nonneg fun o _ => by split_ifs <;> simp [hq o]
  have hT0 : 0 ≤ ∑ o, q o := Finset.sum_nonneg fun o _ => hq o
  have hST : (∑ o, (if pass o then q o else 0)) ≤ ∑ o, q o :=
    Finset.sum_le_sum fun o _ => by split_ifs <;> simp [hq o]
  have hTfib : ∑ i, (∑ o ∈ Finset.univ.filter (fun o => region o = i), q o) = ∑ o, q o :=
    Finset.sum_fiberwise Finset.univ region q
  constructor
  · intro h
    by_cases hT' : (∑ o, q o) = 0
    · exact Or.inl hT'
    · right
      by_cases hS' : (∑ o, (if pass o then q o else 0)) = 0
      · exfalso
        have hQ : ∀ i, (∑ o ∈ Finset.univ.filter (fun o => region o = i), q o) = 0 := by
          intro i
          have h1 := (h i).symm
          rw [hS', div_zero] at h1
          rcases div_eq_zero_iff.1 h1 with h2 | h2
          · exact h2
          · exact absurd h2 hT'
        apply hT'
        rw [← hTfib]
        exact Finset.sum_eq_zero fun i _ => hQ i
      · refine ⟨lt_of_le_of_ne hS0 (Ne.symm hS'), fun i => ?_⟩
        have h1 := h i
        rw [div_eq_div_iff hS' hT'] at h1
        exact h1
  · rintro (h | ⟨hSpos, h⟩) i
    · have hz : ∀ o, q o = 0 := fun o =>
        (Finset.sum_eq_zero_iff_of_nonneg fun o _ => hq o).1 h o (Finset.mem_univ o)
      simp [hz]
    · have hTpos : 0 < ∑ o, q o := lt_of_lt_of_le hSpos hST
      rw [div_eq_div_iff hSpos.ne' hTpos.ne']
      exact h i

/-- **A general counterexample to "they differ exactly when some region holds an occupied option
with q > 0 that the filter removes"**: on every finite set of options whose regions all have one
pass share g strictly between 0 and 1 (and a positive total), the filter removes an option with
q > 0, and still every region's filtered odds equal F1's odds taken with no filter. -/
theorem removed_yet_agree {O ι : Type} [Fintype O] [Fintype ι] [DecidableEq ι]
    (pass : O → Prop) [DecidablePred pass] (q : O → ℝ) (hq : ∀ o, 0 ≤ q o) (region : O → ι)
    {g : ℝ} (hg0 : 0 < g) (hg1 : g < 1) (hT : 0 < ∑ o, q o)
    (hshare : ∀ i,
      (∑ o ∈ Finset.univ.filter (fun o => region o = i), (if pass o then q o else 0)) =
        g * ∑ o ∈ Finset.univ.filter (fun o => region o = i), q o) :
    (∃ o, ¬ pass o ∧ 0 < q o) ∧
      ∀ i, (∑ o ∈ Finset.univ.filter (fun o => region o = i), (if pass o then q o else 0)) /
            (∑ o, if pass o then q o else 0) =
          (∑ o ∈ Finset.univ.filter (fun o => region o = i), q o) / ∑ o, q o := by
  classical
  have hS : (∑ o, (if pass o then q o else 0)) = g * ∑ o, q o := by
    rw [← Finset.sum_fiberwise Finset.univ region (fun o => if pass o then q o else 0),
      ← Finset.sum_fiberwise Finset.univ region q, Finset.mul_sum]
    exact Finset.sum_congr rfl fun i _ => hshare i
  refine ⟨?_, fun i => ?_⟩
  · by_contra hno
    push_neg at hno
    have hall : (∑ o, (if pass o then q o else 0)) = ∑ o, q o := by
      refine Finset.sum_congr rfl fun o _ => ?_
      by_cases hp : pass o
      · simp [hp]
      · have := hno o hp
        have h0 : q o = 0 := le_antisymm this (hq o)
        simp [hp, h0]
    rw [hS] at hall
    have : g = 1 := by
      have h2 : (g - 1) * ∑ o, q o = 0 := by linarith
      rcases mul_eq_zero.1 h2 with h3 | h3
      · linarith
      · exact absurd h3 hT.ne'
    linarith
  · rw [hshare i, hS, mul_div_mul_left _ _ hg0.ne']

/-! ## K2. NF and the choice of which waves make trips (TRIP-DOMAIN) -/

/-- The packet action of a finite mode set (Q = Σ_j |b_j|², c = 1 in `reading`), read on the part
of the modes whose label is `k` (a band of modes, or the modes of some dimensions). -/
def partAction {ι K : Type} [Fintype ι] [DecidableEq K] (part : ι → K) (k : K) (b : ι → ℂ) : ℝ :=
  ∑ j, if part j = k then ‖b j‖ ^ 2 else 0

/-- ADD-READ for the packet action: the parts' readings add to the whole state's reading, for
every finite mode set and every map of the modes to parts. -/
theorem partAction_sum {ι K : Type} [Fintype ι] [Fintype K] [DecidableEq K] (part : ι → K)
    (b : ι → ℂ) : ∑ k, partAction part k b = ∑ j, ‖b j‖ ^ 2 := by
  unfold partAction
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [Finset.sum_ite_eq]
  simp

/-- **Two choices of TRIP-DOMAIN, one turn reading, two verdicts** (every finite mode set, every
map of its modes to parts with two parts occupied, every unit s > 0): there is a state of the
space whose whole packet action is a whole turn while the part holding mode `j₁` is not. So a
TRIP-DOMAIN that lets each part's waves make their own trips reads its verdict on a part of one
space, with the same turn reading the whole-state test uses. -/
theorem packet_action_parts_differ {ι K : Type} [Fintype ι] [DecidableEq ι] [DecidableEq K]
    (part : ι → K) {j₁ j₂ : ι} (h12 : part j₁ ≠ part j₂) {s : ℝ} (hs : 0 < s) :
    ∃ b : ι → ℂ, WholeTurn s (∑ j, ‖b j‖ ^ 2) ∧ ¬ WholeTurn s (partAction part (part j₁) b) := by
  classical
  have hj : j₁ ≠ j₂ := fun h => h12 (congrArg part h)
  have half : ∀ n : ℤ, s / 2 ≠ n * s := by
    intro n hn
    have h2 : ((2 * n - 1 : ℤ) : ℝ) * s = 0 := by push_cast; linarith
    have h3 : ((2 * n - 1 : ℤ) : ℝ) = 0 := (mul_eq_zero.1 h2).resolve_right hs.ne'
    have h4 : (2 * n - 1 : ℤ) = 0 := by exact_mod_cast h3
    omega
  have hsq : ‖((Real.sqrt (s / 2) : ℝ) : ℂ)‖ ^ 2 = s / 2 := by
    rw [Complex.norm_real, Real.norm_eq_abs, sq_abs, Real.sq_sqrt (by positivity)]
  let b : ι → ℂ := fun j => if j = j₁ ∨ j = j₂ then ((Real.sqrt (s / 2) : ℝ) : ℂ) else 0
  have hb : ∀ j, ‖b j‖ ^ 2 = if j = j₁ ∨ j = j₂ then s / 2 else 0 := by
    intro j
    by_cases h : j = j₁ ∨ j = j₂
    · simp only [b, h, if_true]; exact hsq
    · simp [b, h]
  refine ⟨b, ?_, ?_⟩
  · have htot : (∑ j, ‖b j‖ ^ 2) = s := by
      simp_rw [hb]
      rw [Finset.sum_ite, Finset.sum_const_zero, add_zero, Finset.sum_const]
      have hcard : (Finset.univ.filter (fun j => j = j₁ ∨ j = j₂)).card = 2 := by
        rw [show Finset.univ.filter (fun j => j = j₁ ∨ j = j₂) = {j₁, j₂} by
          ext j; simp]
        exact Finset.card_pair hj
      rw [hcard]
      simp
      ring
    rw [htot, wholeTurn_iff hs.ne']
    exact ⟨1, by simp⟩
  · have hpart : partAction part (part j₁) b = s / 2 := by
      unfold partAction
      rw [Finset.sum_eq_single j₁]
      · simp only [if_true]
        rw [hb j₁]
        simp
      · intro j _ hj1
        by_cases hpj : part j = part j₁
        · have hj2 : j ≠ j₂ := fun h => h12 (by rw [← h, hpj])
          rw [if_pos hpj, hb j]
          simp [hj1, hj2]
        · simp [hpj]
      · intro h; exact absurd (Finset.mem_univ j₁) h
    rw [hpart, wholeTurn_iff hs.ne']
    rintro ⟨n, hn⟩
    exact half n hn

/-! ## K3. C6: the volume half is REGION-ACTION restated -/

/-- For every V > 0 and every action and volume, REGION-ACTION with c = 1/V holds exactly when
the volume half holds: the hypothesis `hvol` of `regionAction_of_option_regions` is equivalent
to its conclusion. -/
theorem regionActionOf_iff_volume_half {κ : Type*} {V : ℝ} (hV : 0 < V) (act vol : κ → ℝ) :
    RegionActionOf (1 / V) act vol ↔ ∀ i, vol i = V * act i := by
  constructor
  · rintro ⟨-, h⟩ i
    rw [h i]
    field_simp
  · intro h
    refine ⟨by positivity, fun i => ?_⟩
    rw [h i]
    field_simp

variable {α : Type*} [MeasurableSpace α]

/-- **OPT-3 as an equivalence** (every measure, every ψ in L², every family of measurable regions,
every Hilbert basis, every V > 0): REGION-ACTION (1/V) on the parts' actions ⟺ the volume half. -/
theorem option_regions_iff_volume_half (μ : Measure α) {ψ : α → ℂ} (hψ : MemLp ψ 2 μ)
    {ι κ : Type*} (B : κ → Set α) (hB : ∀ i, MeasurableSet (B i))
    (e : HilbertBasis ι ℂ (Lp ℂ 2 μ)) {V : ℝ} (hV : 0 < V) (vol : κ → ℝ) :
    RegionActionOf (1 / V)
        (fun i => ∑' j, ‖e.repr (((hψ.indicator (hB i).nullMeasurableSet).toLp
          (partAt ψ (B i)))) j‖ ^ 2) vol ↔
      ∀ i, vol i = V * actionAt μ ψ (B i) := by
  have hf : (fun i => ∑' j, ‖e.repr (((hψ.indicator (hB i).nullMeasurableSet).toLp
      (partAt ψ (B i)))) j‖ ^ 2) = fun i => actionAt μ ψ (B i) :=
    funext fun i => action_of_restriction μ hψ (hB i) e
  rw [hf]
  exact regionActionOf_iff_volume_half hV _ vol

/-! ## K4. C3's bins read only actions: one coefficient carries every part's action -/

/-- For every n ≥ 1 and every x ≥ 0 there is a bin `Fin n → ℂ` of action x: a bin with one
coefficient √x. -/
theorem bin_of_action {n : ℕ} (hn : 0 < n) {x : ℝ} (hx : 0 ≤ x) :
    ∃ b : Fin n → ℂ, CollapseFromObservation.action b = x := by
  classical
  refine ⟨fun j => if j = ⟨0, hn⟩ then ((Real.sqrt x : ℝ) : ℂ) else 0, ?_⟩
  unfold CollapseFromObservation.action
  rw [Finset.sum_eq_single ⟨0, hn⟩]
  · simp [Complex.normSq_ofReal, Real.mul_self_sqrt hx]
  · intro j _ hj
    simp [hj]
  · intro h
    exact absurd (Finset.mem_univ _) h

/-- So `regionAction_bins`' hypothesis FIN-PART can be met for every wave, every region and every
n ≥ 1: each bin holds one coefficient, the square root of the part's action. -/
theorem fin_part_satisfiable (μ : Measure α) {ψ : α → ℂ} (hψ : MemLp ψ 2 μ) {ι : Type*}
    {k n : ℕ} (hn : 0 < n) (B : Fin k → Set α) (hB : ∀ i, MeasurableSet (B i))
    (e : HilbertBasis ι ℂ (Lp ℂ 2 μ)) :
    ∃ b : Fin k → Fin n → ℂ, ∀ i, CollapseFromObservation.action (b i) =
      ∑' j, ‖e.repr (((hψ.indicator (hB i).nullMeasurableSet).toLp (partAt ψ (B i)))) j‖ ^ 2 := by
  have hx : ∀ i, 0 ≤ ∑' j, ‖e.repr (((hψ.indicator (hB i).nullMeasurableSet).toLp
      (partAt ψ (B i)))) j‖ ^ 2 := fun i => tsum_nonneg fun j => by positivity
  choose b hb using fun i => bin_of_action hn (hx i)
  exact ⟨b, hb⟩

/-! ## K5. The filter is not empty: it passes some outcomes and fails others -/

/-- Granularity data with no allowed value on its one block. -/
def noValues : GranularityOver (fun _ : Unit => Unit) Unit (fun _ => Unit) where
  values _ := ∅
  unitSize _ := 1
  positive _ := one_pos
  cycles _ _ := ∅
  readings _ _ := []
  admitted _ _ := True
  localReturn _ _ := 1
  jointReturn _ := 1

/-- The family with no whole passes (vacuously); a family with one whole whose state is not an
allowed value does not. -/
theorem passes_not_empty :
    Passes (Fr := Unit) noValues .perSpace ⟨0, Fin.elim0⟩ ∧
      ¬ Passes (Fr := Unit) noValues .perSpace ⟨1, fun _ _ _ => ()⟩ := by
  refine ⟨fun j => Fin.elim0 j, fun h => ?_⟩
  have := ((h 0 ()).1 ()).1
  simp [noValues] at this

end CheckDeriveOpt

#print axioms CheckDeriveOpt.region_odds_agree_iff
#print axioms CheckDeriveOpt.removed_yet_agree
#print axioms CheckDeriveOpt.partAction_sum
#print axioms CheckDeriveOpt.packet_action_parts_differ
#print axioms CheckDeriveOpt.regionActionOf_iff_volume_half
#print axioms CheckDeriveOpt.option_regions_iff_volume_half
#print axioms CheckDeriveOpt.bin_of_action
#print axioms CheckDeriveOpt.fin_part_satisfiable
#print axioms CheckDeriveOpt.passes_not_empty
