import Mathlib.Analysis.SpecialFunctions.Exponential
import Mathlib.Topology.Instances.ZMultiples
import Mathlib.Topology.Homotopy.Lifting
import Mathlib.Analysis.Convex.Contractible
import Mathlib.Analysis.Normed.Module.Convex
import Mathlib.Topology.Algebra.Module.LocallyConvex
import Mathlib.Topology.Instances.RealVectorSpace
import Mathlib.Analysis.SpecialFunctions.Complex.Circle
import Mathlib.Analysis.Complex.CoveringMap
import Mathlib.Analysis.InnerProductSpace.LinearMap
import Mathlib.MeasureTheory.Integral.IntervalIntegral.Basic
import Mathlib.Topology.Connected.TotallyDisconnected
import Mathlib.Analysis.SpecialFunctions.Complex.Log
import Mathlib.Data.Sign.Basic
-- The draft reaches this module through its project imports; the scratch names it directly.
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv

/-!
Scratch file of CHECK-DRAFT-ATTR-STANDING-WAVES (4 December 2026). Mathlib only; no module of the
project. It copies, word for word, the draft's declarations that need nothing of the project, and
the few project definitions (copied from `TripsMath.lean`, `Admission.lean`, `DomainReadings.lean`)
that `domain_tests_general` and `opposite_phase` need. Then the checker's own probes (section P).
Not a project file; not for any build.
-/

namespace ScratchAttrSW
open Real Set MeasureTheory
open scoped BigOperators InnerProductSpace

/-! ## Copied project definitions (from the library, word for word) -/

noncomputable def turnFactor (x : ℝ) : ℂ := Complex.exp (((2 * π * x : ℝ) : ℂ) * Complex.I)

def WholeTurn (s Q : ℝ) : Prop := Complex.exp (((Q / s) * (2 * π) : ℝ) * Complex.I) = 1

theorem wholeTurn_iff {s Q : ℝ} (hs : s ≠ 0) : WholeTurn s Q ↔ ∃ n : ℤ, Q = n * s := by
  unfold WholeTurn
  rw [Complex.exp_eq_one_iff]
  constructor
  · rintro ⟨n, hn⟩
    refine ⟨n, ?_⟩
    have hpi : (2 * (π : ℂ) * Complex.I) ≠ 0 := by
      simp [Real.pi_ne_zero, Complex.I_ne_zero]
    have h1 : ((Q / s : ℝ) : ℂ) = (n : ℂ) := by
      apply mul_right_cancel₀ hpi
      rw [← hn]
      push_cast
      ring
    have h2 : Q / s = (n : ℝ) := by exact_mod_cast h1
    field_simp at h2
    linarith
  · rintro ⟨n, rfl⟩
    refine ⟨n, ?_⟩
    have : ((n : ℝ) * s / s) = n := by field_simp
    rw [this]
    push_cast
    ring

theorem turnFactor_div_eq_one_iff (s Q : ℝ) : turnFactor (Q / s) = 1 ↔ WholeTurn s Q := by
  unfold turnFactor WholeTurn
  rw [show 2 * π * (Q / s) = Q / s * (2 * π) by ring]

theorem turnFactor_add (x y : ℝ) : turnFactor (x + y) = turnFactor x * turnFactor y := by
  unfold turnFactor
  rw [← Complex.exp_add]
  congr 1
  push_cast
  ring

theorem product_turnFactors {ι : Type*} (S : Finset ι) (x : ι → ℝ) :
    (∏ i ∈ S, turnFactor (x i)) = turnFactor (∑ i ∈ S, x i) := by
  classical
  induction S using Finset.induction_on with
  | empty => simp [turnFactor]
  | insert i S hi ih => simp [hi, ih, turnFactor_add]

def DJoint (whole : ℂ) : Prop := whole = 1

/-! ## The draft's declarations, word for word -/

abbrev InLattice (s J : ℝ) := ∃ n : ℤ, J = n * s

open NormedSpace in
theorem turn_action_general {V ι : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    [CompleteSpace V] [Fintype ι] (D : V →L[ℝ] V)
    (hIso : ∀ t : ℝ, Isometry (exp (t • D) : V →L[ℝ] V)) (X P : ι → V) (T : ℝ) :
    (∀ (t : ℝ) (x : V), HasDerivAt (fun u : ℝ => exp (u • D) x) (D (exp (t • D) x)) t) ∧
    (∫ t in (0 : ℝ)..T, ∑ n, ⟪exp (t • D) (P n), D (exp (t • D) (X n))⟫_ℝ) =
      T * (∑ n, ⟪P n, D (X n)⟫_ℝ) ∧
    (∫ t in (0 : ℝ)..T, ∑ n, ⟪exp (t • D) (P n), deriv (fun u : ℝ => exp (u • D) (X n)) t⟫_ℝ) =
      T * (∑ n, ⟪P n, D (X n)⟫_ℝ) := by
  have hd (t : ℝ) (x : V) : HasDerivAt (fun u : ℝ => exp (u • D) x) (D (exp (t • D) x)) t := by
    simpa using (hasDerivAt_exp_smul_const' D t).clm_apply (hasDerivAt_const t x)
  have density (t : ℝ) (p x : V) : ⟪exp (t • D) p, D (exp (t • D) x)⟫_ℝ = ⟪p, D x⟫_ℝ := by
    have commute : D (exp (t • D) x) = exp (t • D) (D x) :=
      DFunLike.congr_fun (((Commute.refl D).smul_right t).exp_right.eq) x
    rw [commute]
    apply (LinearMap.norm_map_iff_inner_map_map (𝕜 := ℝ) (exp (t • D))).mp _ p (D x)
    intro y
    simpa using (hIso t).dist_eq y 0
  refine ⟨hd, ?_, ?_⟩
  · simp_rw [density]
    simp [intervalIntegral.integral_const, smul_eq_mul]
  · simp_rw [fun t x => (hd t x).deriv, density]
    simp [intervalIntegral.integral_const, smul_eq_mul]

theorem orbit_generator {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V] (k : ℝ) (x y : V) :
    HasDerivAt (fun t : ℝ => Real.cos (t / k) • x + Real.sin (t / k) • y) ((1 / k) • y) 0 := by
  have h := (hasDerivAt_id (0 : ℝ)).div_const k
  simpa [Pi.add_def] using (h.cos.smul_const x).add (h.sin.smul_const y)

theorem spin_generator {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V] [Module ℂ V]
    (N : V →ₗ[ℂ] V) (x : V) :
    HasDerivAt (fun t : ℝ => Real.cos (t / 2) • x + Real.sin (t / 2) • (-Complex.I • N x))
      ((1 / 2 : ℝ) • (-Complex.I • N x)) 0 :=
  orbit_generator 2 x (-Complex.I • N x)

structure AttributeCard (H V Y : Type*) where
  Characteristic : Type
  shows : Characteristic → (H → V) → Prop
  measured : H → Y

theorem attribute_by_characteristics {H V Y : Type*} (card : AttributeCard H V Y)
    (carries : (H → V) → Prop) (hName : ∀ r, carries r ↔ ∀ c, card.shows c r)
    (r : H → V) : (∀ c, card.shows c r) ↔ carries r := (hName r).symm

theorem turning_const_of_whole {T : Type*} [TopologicalSpace T] {K : Set T} {s : ℝ}
    {J : T → ℝ} (hInterval : IsPreconnected K) (hForm : ContinuousOn J K)
    (hWhole : ∀ t ∈ K, InLattice s (J t)) :
    ∃ n : ℤ, ∀ t ∈ K, J t = n * s := by
  let Zs : Set ℝ := AddSubgroup.zmultiples s
  have hd : IsDiscrete Zs := SetLike.isDiscrete_iff_discreteTopology.mpr inferInstance
  have hm : MapsTo J K Zs := by
    intro t ht
    obtain ⟨n, hn⟩ := hWhole t ht
    exact AddSubgroup.mem_zmultiples_iff.mpr ⟨n, by simpa only [zsmul_eq_mul, Function.const_apply] using hn.symm⟩
  obtain ⟨v, hv, eqv⟩ := hInterval.eqOn_const_of_mapsTo hd hForm hm
    (show Zs.Nonempty from ⟨0, (AddSubgroup.zmultiples s).zero_mem⟩)
  obtain ⟨n, hn⟩ := AddSubgroup.mem_zmultiples_iff.mp hv
  exact ⟨n, fun t ht => (eqv ht).trans (by simpa only [zsmul_eq_mul, Function.const_apply] using hn.symm)⟩

theorem change_requires_collapse {s : ℝ} (J : ℝ → ℝ) (collapse : Set ℝ) (a b : ℝ)
    (hEnds : InLattice s (J a) ∧ InLattice s (J b))
    (hFree : Disjoint (uIcc a b) collapse →
      ContinuousOn J (uIcc a b) ∧ ∀ t ∈ uIcc a b, InLattice s (J t)) :
    InLattice s (J b - J a) ∧ (J b ≠ J a → ∃ t ∈ uIcc a b, t ∈ collapse) := by
  obtain ⟨⟨m, hm⟩, ⟨n, hn⟩⟩ := hEnds
  refine ⟨⟨n-m, by rw [hm, hn, Int.cast_sub, sub_mul]⟩, ?_⟩
  intro changed
  by_contra absent
  have free := hFree (Set.disjoint_left.mpr fun t ht hc => absent ⟨t, ht, hc⟩)
  obtain ⟨k, hk⟩ := turning_const_of_whole isPreconnected_uIcc free.1 free.2
  exact changed ((hk b right_mem_uIcc).trans (hk a left_mem_uIcc).symm)

theorem domain_tests_general {ι : Type*} [Fintype ι] {s : ℝ} (hs : 0 < s)
    (J : ι → ℝ) (whole : ℂ) (hProduct : whole = ∏ a, turnFactor (J a / s)) :
    let per := ∀ a, turnFactor (J a / s) = 1
    (per ↔ ∀ a, InLattice s (J a)) ∧ (DJoint whole ↔ InLattice s (∑ a, J a)) ∧
    (per → DJoint whole) ∧
    ((DJoint whole ∧ ¬ per) ↔ InLattice s (∑ a, J a) ∧ ∃ a, ¬ InLattice s (J a)) := by
  dsimp only
  have per := forall_congr' fun a => (turnFactor_div_eq_one_iff s (J a)).trans (wholeTurn_iff hs.ne')
  have joint : DJoint whole ↔ InLattice s (∑ a, J a) := by
    rw [DJoint, hProduct, product_turnFactors, ← Finset.sum_div]
    exact (turnFactor_div_eq_one_iff _ _).trans (wholeTurn_iff hs.ne')
  refine ⟨per, joint, fun h => ?_, ?_⟩
  · exact hProduct.trans (Finset.prod_eq_one fun a _ => h a)
  · rw [joint, per, not_forall]

theorem opposite_phase {u rest whole : ℂ} (hu : u ≠ 0) (hProduct : whole = u * rest) :
    DJoint whole ↔ rest = u⁻¹ := by
  change whole = 1 ↔ _
  rw [hProduct]
  constructor
  · intro h
    calc
      rest = u⁻¹ * (u * rest) := by rw [← mul_assoc, inv_mul_cancel₀ hu, one_mul]
      _ = u⁻¹ := by rw [h, mul_one]
  · rintro rfl
    exact mul_inv_cancel₀ hu

theorem existing_readings_carry_iff {H B V : Type*} (R : H → B) (Y : H → V) :
    ((∃ b : range R → V, Y = b ∘ rangeFactorization R) ↔ Function.FactorsThrough Y R) ∧
    ((∃ b : B → V, Y = b ∘ R) ↔ Function.FactorsThrough Y R ∧ Nonempty (B → V)) ∧
    (∀ _hTarget : Nonempty V, (∃ b : B → V, Y = b ∘ R) ↔ Function.FactorsThrough Y R) := by
  constructor
  · constructor
    · rintro ⟨b, rfl⟩ x y h
      exact congrArg b (Subtype.ext h)
    · intro h
      exact ⟨Y ∘ rangeSplitting R, funext fun x =>
        h (apply_rangeSplitting R (rangeFactorization R x)).symm⟩
  · refine ⟨⟨?_, ?_⟩, fun hTarget => (Function.factorsThrough_iff Y).symm⟩
    · rintro ⟨b, rfl⟩
      exact ⟨fun _ _ h => congrArg b h, ⟨b⟩⟩
    · rintro ⟨fibres, ⟨fallback⟩⟩
      exact ⟨Function.extend R Y fallback, funext fun x => (fibres.extend_apply fallback x).symm⟩

theorem separating_pair_iff {H B V : Type*} (R : H → B) (Y : H → V) :
    (¬ ∃ b : range R → V, Y = b ∘ rangeFactorization R) ↔
      ∃ h h', R h = R h' ∧ Y h ≠ Y h' := by
  rw [(existing_readings_carry_iff R Y).1, Function.FactorsThrough]
  push Not
  rfl

noncomputable def overlap {H X E : Type*} [MeasurableSpace X] [NormedAddCommGroup E]
    [NormedSpace ℝ E] [CompleteSpace E] {A B : X → Type*}
    (D : Set X) (ν : Measure X) (ca : H → ∀ x, A x) (cb : H → ∀ x, B x)
    (pair : ∀ x, A x → B x → E) (h : H) : E :=
  ∫ x in D, pair x (ca h x) (cb h x) ∂ν

theorem attribute_by_overlap {H X V E : Type*} [MeasurableSpace X] [NormedAddCommGroup E]
    [NormedSpace ℝ E] [CompleteSpace E] {A B : X → Type*}
    (D : Set X) (ν : Measure X) (ca : H → ∀ x, A x) (cb : H → ∀ x, B x)
    (pair : ∀ x, A x → B x → E) (Y : H → V)
    (_hIntegral : ∀ h, IntegrableOn (fun x => pair x (ca h x) (cb h x)) D ν) :
    let O := overlap D ν ca cb pair
    (∃ b : range O → V, Y = b ∘ rangeFactorization O) ↔
      ∀ h k, O h = O k → Y h = Y k :=
  (existing_readings_carry_iff _ _).1

theorem phase_character (m : ℝ → ℂ) (hUnit : ∀ x, ‖m x‖ = 1) (hContinuous : Continuous m)
    (hCompose : ∀ x y, m (x+y) = m x * m y) :
    ∃! k : ℝ, ∀ x : ℝ, m x = Complex.exp ((↑(k*x) : ℂ) * Complex.I) := by
  let f : C(ℝ, Circle) := ⟨fun x => ⟨m x, mem_sphere_zero_iff_norm.mpr (hUnit x)⟩,
    hContinuous.subtype_mk _⟩
  have hadd (x y : ℝ) : f (x+y) = f x * f y := Subtype.ext (hCompose x y)
  have hzero : f 0 = 1 := by
    exact mul_left_cancel (show f 0 * f 0 = f 0 * 1 by simpa using (hadd 0 0).symm)
  obtain ⟨F, ⟨F0, hF⟩, _⟩ := Circle.isCoveringMap_exp.existsUnique_continuousMap_lifts f 0 0
    (by simpa using hzero.symm)
  have proj (x : ℝ) : Circle.exp (F x) = f x := congrFun hF x
  have addF (x y : ℝ) : F (x+y) = F x + F y := by
    have e := Circle.isCoveringMap_exp.eq_of_comp_eq
      (g₁ := fun y : ℝ => F (x+y)) (g₂ := fun y : ℝ => F x + F y)
      (by fun_prop) (by fun_prop) (by
        funext y
        change Circle.exp (F (x+y)) = Circle.exp (F x + F y)
        rw [Circle.exp_add, proj, proj, proj, hadd]) 0 (by simp [F0])
    exact congrFun e y
  let additive : ℝ →+ ℝ := ⟨⟨F, F0⟩, addF⟩
  have linear (x : ℝ) : F x = F 1 * x := by
    simpa [additive, smul_eq_mul, mul_comm] using map_real_smul additive F.continuous x (1 : ℝ)
  refine ⟨F 1, fun x => ?_, fun k hk => ?_⟩
  · have he := congrArg (fun z : Circle => (z : ℂ)) (proj x).symm
    change (f x : ℂ) = _
    simpa only [Circle.coe_exp, linear x] using he
  · have eqLift := Circle.isCoveringMap_exp.eq_of_comp_eq
      (g₁ := fun x : ℝ => k*x) (g₂ := fun x : ℝ => F x)
      (by fun_prop) F.continuous (by
        funext x
        change Circle.exp (k*x) = Circle.exp (F x)
        rw [proj]
        exact Subtype.ext (hk x).symm) 0 (by simp [F0])
    simpa using congrFun eqLift 1

noncomputable def hbarSI : ℝ := 6.62607015 / 10 ^ 34 / (2 * π)

/-- A local copy of `ParticlePatterns.Space` (Reconciliation.lean line 20), for the ledger. -/
inductive Space where
  | electric | spin | colour | flavour | inertia | gravity | receiver
  deriving DecidableEq, Repr

structure Entry where
  space : Space
  id : String
  characteristics : Nat
  proved : List String
  derivedRows : List String
  outstanding : List String
  decisions : List String
  observations : Nat

def ledger : List Entry := [
  ⟨.electric, "Q-1", 6, ["Q1a","Q1c","Q2","Q3a","Q3b","Q4a","Q4b","Q4c"],
    ["Q1b","Q1d","Q5b"], ["Q5c","Q6a","Q6b"], ["QD1","QD2","Q5a"], 3⟩,
  ⟨.colour, "C-1", 5, [], [], ["CL1","CL2","CL3","CL4","CL5"], [], 2⟩,
  ⟨.flavour, "F-1", 4, ["FL1a","FL2a","FL2b"], [], ["FL1b","FL3","FL4"], [], 1⟩,
  ⟨.spin, "S-1", 5, ["SP2","SP3"], ["SP1a","SP1b","SP5"], ["SP4"], [], 2⟩,
  ⟨.inertia, "I-1", 3, ["IN1a","IN2"], ["IN3"], ["IN1b"], [], 1⟩,
  ⟨.gravity, "G-1", 2, ["GF1","GF2"], [], [], [], 0⟩,
  ⟨.gravity, "G-2", 0, [], [], [], [], 2⟩,
  ⟨.receiver, "E-1", 4, ["CC1a"], [], ["CC1b","CC2","CC3","CC4"], [], 1⟩]

def indexSort : List (List Nat) :=
  [[6,7,8,13,17], [10,11,14,15,16,27,31], [9,12,29], [22], [30], [21], [19,20,23,24,28]]

def verdicts : List (List Nat) :=
  [[1,3,10,12,24,25,26,27,29], [2,4,5,6,7,8,9,13,14,17,18,19,21,22,23],
   [11,15,16,20,28,31], [30], []]

theorem edition_inventory :
    (ledger.map Entry.space).eraseDups.length = 7 ∧ ledger.length = 8 ∧
    (ledger.map Entry.characteristics).sum = 29 ∧
    (ledger.map (·.proved.length)).sum = 18 ∧ (ledger.map (·.derivedRows.length)).sum = 7 ∧
    (ledger.map (·.outstanding.length)).sum = 17 ∧ (ledger.map (·.decisions.length)).sum = 3 ∧
    (ledger.flatMap (fun e => e.proved ++ e.derivedRows ++ e.outstanding ++ e.decisions)).length = 45 ∧
    (ledger.flatMap (fun e => e.proved ++ e.derivedRows ++ e.outstanding ++ e.decisions)).Nodup ∧
    (ledger.map Entry.observations).sum = 12 ∧ indexSort.flatten.length = 23 ∧
    (indexSort.flatten ++ [1,2,3,4,5,18,25,26]).Nodup ∧
    (List.range' 1 31).all (fun n => (indexSort.flatten ++ [1,2,3,4,5,18,25,26]).contains n) = true ∧
    verdicts[4]! = [] ∧ verdicts.flatten.Nodup ∧ verdicts.flatten.length = 31 ∧
    (List.range' 1 31).all verdicts.flatten.contains = true := by decide

inductive Component (ι : Type*) [Fintype ι] where
  | shell (degree : ℕ)
  | projection (spin direction : ι → ℝ) (unitDirection : ∑ i, direction i ^ 2 = 1)
  | transfer (leptonChargeChange : ℝ)
  | neutral (aMinus aPlus pMinus pPlus : ℝ)
  | magnetic (volume : {v : ℝ // 0 < v}) (p dp moment energySecond : ι → ℝ)

noncomputable def componentValue {ι : Type*} [Fintype ι] : Component ι → ℝ
  | .shell l => 2 * (2 * (l : ℝ) + 1)
  | .projection S n _ => ∑ i, S i * n i
  | .transfer q => SignType.sign q
  | .neutral am ap pm pp => am * pm + ap * pp
  | .magnetic vol p dp μ e₂ => (∑ i, (dp i * μ i - p i * e₂ i)) / vol

theorem charge_between_events {T : Type*} [TopologicalSpace T] {K : Set T} {s κ : ℝ}
    {J : T → ℝ} (hInterval : IsPreconnected K) (hForm : ContinuousOn J K)
    (hWhole : ∀ t ∈ K, InLattice s (J t)) : ∃ n : ℤ, ∀ t ∈ K, κ * J t = n * (κ * s) := by
  obtain ⟨n, hn⟩ := turning_const_of_whole hInterval hForm hWhole
  exact ⟨n, fun t ht => by rw [hn t ht]; ring⟩

theorem named_attribute {H V Y : Type*} (e : Entry) (_hEntry : e ∈ ledger)
    (cards : String → AttributeCard H V Y) (named : String → (H → V) → Prop)
    (decision : ∀ r, named e.id r ↔ ∀ c, (cards e.id).shows c r) (r : H → V) :
    (∀ c, (cards e.id).shows c r) ↔ named e.id r :=
  attribute_by_characteristics (cards e.id) (named e.id) decision r

theorem combined_components {ι H : Type*} [Fintype ι] (read : H → Component ι) :
    ∃ b : range read → ℝ, componentValue ∘ read = b ∘ rangeFactorization read :=
  (existing_readings_carry_iff read _).1.mpr fun _ _ h => congrArg componentValue h

/-! ## P. The checker's probes -/

/-- P1 (the STOP's corner). The SPEC's C5 clause read with a total map `b : B → V` and no
hypothesis is false when the preparation and output types are empty and the reading type is
inhabited: there `Y` factors through `R` (vacuously) and no map `Unit → Empty` exists. -/
theorem P1_unrestricted_clause_false :
    ¬ ∀ (H B V : Type) (R : H → B) (Y : H → V),
        (∃ b : B → V, Y = b ∘ R) ↔ Function.FactorsThrough Y R := by
  intro h
  have hf : Function.FactorsThrough (fun e : Empty => e.elim : Empty → Empty)
      (fun e : Empty => e.elim : Empty → Unit) := fun a _ _ => a.elim
  obtain ⟨b, _⟩ := (h Empty Unit Empty (fun e => e.elim) (fun e => e.elim)).mpr hf
  exact (b ()).elim

/-- P2 (the catalog's part 3). One preparation is enough for the SPEC's total-map wording:
with any `h₀ : H`, the clause holds as the SPEC writes it. -/
theorem P2_one_preparation {H B V : Type*} (R : H → B) (Y : H → V) (h₀ : H) :
    (∃ b : B → V, Y = b ∘ R) ↔ Function.FactorsThrough Y R :=
  (existing_readings_carry_iff R Y).2.2 ⟨Y h₀⟩

/-- P3. `attribute_by_overlap` holds without its hypothesis `_hIntegral` (it is unused). -/
theorem P3_overlap_without_integrability {H X V E : Type*} [MeasurableSpace X]
    [NormedAddCommGroup E] [NormedSpace ℝ E] [CompleteSpace E] {A B : X → Type*}
    (D : Set X) (ν : Measure X) (ca : H → ∀ x, A x) (cb : H → ∀ x, B x)
    (pair : ∀ x, A x → B x → E) (Y : H → V) :
    let O := overlap D ν ca cb pair
    (∃ b : range O → V, Y = b ∘ rangeFactorization O) ↔ ∀ h k, O h = O k → Y h = Y k :=
  (existing_readings_carry_iff _ _).1

/-- P4. `combined_components` holds for EVERY function of the readings, not only for the five
formulas: it carries no fact about the formulas or about the measured rows. -/
theorem P4_any_function {H R W : Type*} (read : H → R) (g : R → W) :
    ∃ b : range read → W, g ∘ read = b ∘ rangeFactorization read :=
  (existing_readings_carry_iff read _).1.mpr fun _ _ h => congrArg g h

/-- P5. The draft's `turning_const_of_whole` needs no `0 < s`, which the library's
`Patterns.Spaces.turning_const_of_whole` (Common.lean line 57) assumes: at `s = 0` it still holds. -/
example {T : Type*} [TopologicalSpace T] {K : Set T} {J : T → ℝ} (hK : IsPreconnected K)
    (hJ : ContinuousOn J K) (hw : ∀ t ∈ K, InLattice 0 (J t)) : ∃ n : ℤ, ∀ t ∈ K, J t = n * 0 :=
  turning_const_of_whole hK hJ hw

/-- P6. `hbarSI` is positive (used by `shared_action_unit`). -/
example : 0 < hbarSI := by unfold hbarSI; positivity

/-- P7. Uniqueness in `phase_character` is uniqueness of the slope: two slopes that give the same
character on every action are equal (a consequence, by the draft's own statement). -/
example (k₁ k₂ : ℝ) (h : ∀ x : ℝ, Complex.exp ((↑(k₁*x) : ℂ) * Complex.I) =
    Complex.exp ((↑(k₂*x) : ℂ) * Complex.I)) : k₁ = k₂ := by
  obtain ⟨k, _, hk⟩ := phase_character (fun x => Complex.exp ((↑(k₁*x) : ℂ) * Complex.I))
    (fun x => Complex.norm_exp_ofReal_mul_I _) (by fun_prop)
    (fun x y => by rw [← Complex.exp_add]; congr 1; push_cast; ring)
  exact (hk k₁ (fun _ => rfl)).trans (hk k₂ (fun x => h x)).symm

end ScratchAttrSW

#print axioms ScratchAttrSW.turn_action_general
#print axioms ScratchAttrSW.orbit_generator
#print axioms ScratchAttrSW.spin_generator
#print axioms ScratchAttrSW.attribute_by_characteristics
#print axioms ScratchAttrSW.turning_const_of_whole
#print axioms ScratchAttrSW.change_requires_collapse
#print axioms ScratchAttrSW.domain_tests_general
#print axioms ScratchAttrSW.opposite_phase
#print axioms ScratchAttrSW.existing_readings_carry_iff
#print axioms ScratchAttrSW.separating_pair_iff
#print axioms ScratchAttrSW.attribute_by_overlap
#print axioms ScratchAttrSW.phase_character
#print axioms ScratchAttrSW.edition_inventory
#print axioms ScratchAttrSW.charge_between_events
#print axioms ScratchAttrSW.named_attribute
#print axioms ScratchAttrSW.combined_components
#print axioms ScratchAttrSW.P1_unrestricted_clause_false
#print axioms ScratchAttrSW.P2_one_preparation
#print axioms ScratchAttrSW.P3_overlap_without_integrability
#print axioms ScratchAttrSW.P4_any_function
