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

/-! # FREEZE-PREP-3 core `Round3_OptCore.lean` (statements only; every proof is `sorry`)

Proposed by FREEZE-PREP-3, Sunday 6 December 2026, for the project manager's decision (step T3).
DERIVE-OPT (object-granularity a5): the ten definitions D-1 to D-10 (one row of definitions, section `Defs`), cards OPT-1, OPT-2, OPT-3 as corrected by FIX-DERIVE-OPT. Source: the fixed scratch DeriveOpt.lean (the deriver's and CHECK-DERIVE-OPT's).
Source file: `LEAN/patterns_codex2/fix_derive_opt/DeriveOpt.lean`; each statement below is its text, character for character; the
definitions, `open` and `variable` lines the statements rest on are the source's. Compile with
`lake -d LEAN/patterns env lean` (no build). -/

set_option linter.unusedVariables false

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
  sorry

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
  sorry

/-- **The whole-turn test on readings diagonal in the modes keeps every passing successor of a
packet admitted on them**: for every packet admitted on a set of such readings, every unit `s` and
every threshold η, adding that test of the translate to A4's test removes no step. D-6's values,
readings' admission and domain test on the translate are not in the statement (CHECK-DERIVE-OPT
S11). -/
theorem admission_keeps_pass (P : Packet μ) (η s : ℝ) (cs : Set (ι → ℝ))
    (hP : ∀ c ∈ cs, WholeTurn s (reading μ c P.b)) :
    {st | st ∈ Pass P η ∧ ∀ c ∈ cs, WholeTurn s (reading μ c (translate P st))} = Pass P η := by
  sorry

end Step

/-! ## C6: the part's action at an option-region, and REGION-ACTION -/

namespace C6

open Defs

variable {α : Type*} [MeasurableSpace α]

/-- **The part's action at an option-region is its integral there** (ONE-READING's action half):
for every measure μ on the places, every wave ψ in L²(μ), every measurable region B and every
Hilbert basis of L²(μ), the Collapse's action of the coefficients of the part at B (its
restriction) is ∫_B |ψ|² dμ. -/
theorem action_of_restriction (μ : Measure α) {ψ : α → ℂ} (hψ : MemLp ψ 2 μ) {B : Set α}
    (hB : MeasurableSet B) {ι : Type*} (e : HilbertBasis ι ℂ (Lp ℂ 2 μ)) :
    ∑' j, ‖e.repr ((hψ.indicator hB.nullMeasurableSet).toLp (partAt ψ B)) j‖ ^ 2 =
      actionAt μ ψ B := by
  sorry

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
  sorry

end C6

/-! ## Uses: each place on file that takes `passes` as an argument, filled by the definition -/

namespace Uses

open CollapseFromObservation CollapseFromObservation.Decay CollapseFromObservation.Defined
open CollapseFromObservation.Ownership (History)
open Frozen Defs

variable {I Fr : Type} {W : I → Type} {A : Type} {Rd : A → Type}

end Uses

end DeriveOpt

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
  sorry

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
  sorry

/-! ## K2. NF and the choice of which waves make trips (TRIP-DOMAIN) -/

/-! ## K3. C6: the volume half is REGION-ACTION restated -/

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
  sorry

/-! ## K4. C3's bins read only actions: one coefficient carries every part's action -/

/-! ## K5. The filter is not empty: it passes some outcomes and fails others -/

end CheckDeriveOpt
