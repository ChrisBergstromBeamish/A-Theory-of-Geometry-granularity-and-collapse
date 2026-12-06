import Mathlib
import CollapseFromObservation.Decay

/-!
# FREEZE-GEO-DEFS (Sunday 6 December 2026), frozen after CHECK-FREEZE-GEO-DEFS's C1 to C10

`object-geometry` c2 `InternalForm` (with its quadratic class `QuadraticForm`) and c5 `Geometry`;
`geometry-where-when-what` c3 `Whole`, `Parts`, `Inside`, `Between`, over any finite set of
attributes. The frozen text, every structure field explained and every premise labelled, is
`docs\object-geometry\derive\FREEZE-GEO-DEFS.md`, beside this file. The corrections are those of
`docs\object-geometry\reviews\CHECK-FREEZE-GEO-DEFS.md`, written from its corrected Lean
(`check_freeze_geo_defs\CheckFreezeGeoDefs.lean`, SHA-256
`c2693f7ce0b866ef215f20eda0d33a97a72e321dafa88417516071d199fc222b`), each marked where it stands.
The text before the corrections is `FreezeGeoDefs.lean.before_fix` beside this file (SHA-256
`d5bb3787812bed504a62f5044b4c7275f4f60e1f41994480b9fe8bb615bfaf34`). Each correction makes a
definition wider or exact; none makes one narrower.

* C1: c2's action is a slot (`lagrangian`, `energy`); the quadratic class is `QuadraticForm`, the
  class every Form on file belongs to (QUAD, UNTRACED, a named predicate `Geometry.Quadratic`).
* C2: the scalars of each Form's values are an argument `𝕜` (ℝ or ℂ, `RCLike`).
* C3: no clock slot in a Form over an event; a whole's internal clock is the whole's
  (`particle-standing-waves` c1's τ_a); `Geometry.ClockOnPlatform` names a3's target.
* C4: c5 holds the external block (`Ext`) with the whole's profile and density on M³;
  `Geometry.place` is the centre of the density.
* C5: c3 states over any finite set of attributes (`GranularityOver`); `Decay.Granularity` is
  its instance (`ofDecay`, `decay_complete_iff`, and both directions of the data, `decayEquiv`).
* C6: f is valued in ℂ (GEO line 0.9: F < 0 gives f = ±i√(−F) for an observer on a platform).
* C7: no measure on M³ is defined by c5; w² = det h is kept exactly (`volumeSq`).
* C8: the approved line takes every Form as an argument; the selections on file are one member.

Definitions and typing checks only. No theorem is added to the minimum set (gate G8: N = 0,
S = 0, W = 0, T = 0); every check is an `example`, except the instance check
`WhereWhenWhat.decay_complete_iff` and the equivalence `WhereWhenWhat.decayEquiv`, offered to the
Lean writer with C5 (a change in ROOT-L, not made here). A *structure field* is a slot of a Lean
structure; the word never names a physical thing here.

Labels (rule 7). The three definitions are the theory's own claims, frozen by Claude
(DEFINITION). Each Form written as an instance is a selection on file (UNTRACED). No structure
field joins two internal Forms, or an internal Form and M³ + M¹: the approved "+" claims no
product of spaces, no shared metric and no coupling.

Compiled with `lake -d LEAN\patterns env lean FreezeGeoDefs.lean` from
`LEAN\patterns_codex2\fix_freeze_geo_defs\`. No `lake build`.
-/

set_option linter.unusedVariables false

noncomputable section

open MeasureTheory
open scoped NNReal ENNReal Matrix ComplexConjugate

namespace FreezeGeoDefs

/-! ## The WWW section of `GeneralBatch1.lean`, lines 492 to 591, copied unchanged

Lines 492 to 591 of `docs\general-batch-1\codex_draft\GeneralBatch1.lean` (22:57 PST,
5 December 2026), copied unchanged between the two markers below and compiled here; the copy is
compared line for line with the source by `copy_check.py`. It stands first because
`Geometry.place` (C4) uses its `centre`. -/

namespace DraftCopy

-- BEGIN VERBATIM COPY
/-! ## geometry-where-when-what · WWW 3.6(i), 3.5 -/
namespace WhereWhenWhat
open MeasureTheory
open scoped NNReal InnerProductSpace ComplexConjugate

noncomputable def centre {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    [MeasurableSpace E] (ν : Measure E) (ρ : E → ℝ) : E :=
  (∫ x, ρ x ∂ν)⁻¹ • ∫ x, ρ x • x ∂ν

/-- c1. DERIVED for nonnegative measurable ρ of positive finite total and finite
first moment. ONE-SUPPORT (UNTRACED, GEO-X-11) is the named proportionality
`hShare`. The same arbitrary measure and units enter every centre. -/
theorem share_centre_eq_whole_centre {E K : Type*} [NormedAddCommGroup E]
    [NormedSpace ℝ E] [CompleteSpace E] [MeasurableSpace E] [Fintype K]
    (ν : Measure E) (ρ : E → ℝ) (_hMeas : Measurable ρ) (hPos : ∀ x, 0 ≤ ρ x)
    (_hFinite : Integrable ρ ν) (hMass : 0 < ∫ x, ρ x ∂ν)
    (hMoment : Integrable (fun x => ‖x‖ * ρ x) ν)
    (c : K → ℝ≥0) (share : K → E → ℝ) (hShare : ∀ k x, share k x = (c k : ℝ) * ρ x) :
    (∀ k, 0 < c k → centre ν (share k) = centre ν ρ) ∧
    (∀ k l, 0 < c k → 0 < c l → centre ν (share k) - centre ν (share l) = 0) ∧
    (Integrable (fun x => ρ x • x) ν ↔ AEStronglyMeasurable (fun x => ρ x • x) ν) := by
  have scale (k) (hk : 0 < c k) : centre ν (share k) = centre ν ρ := by
    have point (x : E) : share k x • x = (c k : ℝ) • (ρ x • x) := by
      rw [hShare, mul_smul]
    simp_rw [centre, point]
    rw [integral_smul]
    simp only [hShare, integral_const_mul, smul_smul]
    congr 1
    have hc : (c k : ℝ) ≠ 0 := ne_of_gt (show (0 : ℝ) < c k from hk)
    field_simp [hc, hMass.ne']
  refine ⟨scale, fun k l hk hl => by rw [scale k hk, scale l hl, sub_self],
    fun h => h.aestronglyMeasurable, fun hm => hMoment.mono' hm ?_⟩
  exact Filter.Eventually.of_forall fun x => by rw [norm_smul, Real.norm_eq_abs, abs_of_nonneg (hPos x), mul_comm]

/-- Instance of `share_centre_eq_whole_centre`. DERIVED for a density written as
the sum of two arbitrary profiles meeting the card's total and moment conditions. -/
theorem two_bump_centre {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] [CompleteSpace E]
    [MeasurableSpace E] (ν : Measure E) (p q : E → ℝ) (c : ℝ≥0) (hc : 0 < c)
    (hm : Measurable (p+q)) (hn : ∀ x, 0 ≤ (p+q) x) (hf : Integrable (p+q) ν)
    (hp : 0 < ∫ x, (p+q) x ∂ν) (hw : Integrable (fun x => ‖x‖ * (p+q) x) ν) :
    centre ν (fun x => (c : ℝ) * (p+q) x) = centre ν (p+q) :=
  (share_centre_eq_whole_centre ν (p+q) hm hn hf hp hw (fun _ : Unit => c)
    (fun _ x => (c : ℝ) * (p+q) x) (fun _ _ => rfl)).1 () hc

/-- WWW c1 negative control. DERIVED for all distinct a,b on one common
measure. The two indicator densities have different centres and cannot be
multiples of one another. -/
theorem independent_centres (a b : ℝ) (hab : a ≠ b) :
    let ν := Measure.dirac a + Measure.dirac b
    let spike := fun t x : ℝ => if x = t then (1 : ℝ) else 0
    centre ν (spike a) = a ∧ centre ν (spike b) = b ∧
      ¬ ∃ c : ℝ, ∀ x, spike b x = c * spike a x := by
  classical
  dsimp only
  have int (f : ℝ → ℝ) : (∫ x, f x ∂(Measure.dirac a + Measure.dirac b)) = f a + f b := by
    rw [integral_add_measure (integrable_dirac (by finiteness)) (integrable_dirac (by finiteness)),
      integral_dirac, integral_dirac]
  refine ⟨by simp [centre, int, hab.symm], by simp [centre, int, hab], ?_⟩
  rintro ⟨c, hc⟩
  simpa [hab.symm] using hc b

variable {X Y 𝕜 V : Type*} [MeasurableSpace X] [MeasurableSpace Y] [RCLike 𝕜]
    [NormedAddCommGroup V] [InnerProductSpace 𝕜 V]
    {ν : Measure X} {μ : Measure Y} [SigmaFinite ν] [SigmaFinite μ]

/-- c2. FACTOR (UNTRACED, GEO-X-11) gives the named wave equalities `hA`, `hB`
and the product measure with fixed μ. DERIVED for the supplied L² profiles and
internal waves by sesquilinearity, L² integrability and product integration.
Applying the real-part map gives the real overlap. -/
theorem overlap_factorizes
    (a b : Lp 𝕜 2 ν) (u v : Lp V 2 μ) (A B : X × Y → V)
    (hA : ∀ z, A z = a z.1 • u z.2) (hB : ∀ z, B z = b z.1 • v z.2) :
    Integrable (fun z => inner 𝕜 (A z) (B z)) (ν.prod μ) ∧
    (∫ z, inner 𝕜 (A z) (B z) ∂ν.prod μ) =
      (∫ x, conj (a x) * b x ∂ν) * ∫ y, inner 𝕜 (u y) (v y) ∂μ := by
  have expand (z : X × Y) : inner 𝕜 (A z) (B z) =
      (conj (a z.1) * b z.1) * inner 𝕜 (u z.2) (v z.2) := by
    rw [hA, hB, inner_smul_left, inner_smul_right, mul_assoc]
  simp_rw [expand]
  have outerInt : Integrable (fun x => conj (a x) * b x) ν := by
    simpa only [RCLike.inner_apply'] using L2.integrable_inner (𝕜 := 𝕜) a b
  exact ⟨outerInt.mul_prod (L2.integrable_inner (𝕜 := 𝕜) u v), integral_prod_mul (fun x => conj (a x) * b x) (fun y => inner 𝕜 (u y) (v y))⟩

/-- Instance of `overlap_factorizes`. DERIVED for coincident profiles with
the unit squared norm `hUnit` of WWW 3.5. -/
theorem overlap_one_profile (a : Lp 𝕜 2 ν) (u v : Lp V 2 μ)
    (hUnit : (∫ x, conj (a x) * a x ∂ν) = 1) :
    (∫ z : X × Y, inner 𝕜 (a z.1 • u z.2) (a z.1 • v z.2) ∂ν.prod μ) =
      ∫ y, inner 𝕜 (u y) (v y) ∂μ := by
  simpa [hUnit] using (overlap_factorizes a a u v _ _ (fun _ => rfl) (fun _ => rfl)).2

/-- c2, its real part, for all L² data: a corollary of `overlap_factorizes`.
DERIVED real overlap of the same L² factors. -/
theorem real_overlap (a b : Lp 𝕜 2 ν) (u v : Lp V 2 μ) :
    (∫ z : X × Y, RCLike.re (inner 𝕜 (a z.1 • u z.2) (b z.1 • v z.2)) ∂ν.prod μ) =
      RCLike.re ((∫ x, conj (a x) * b x ∂ν) * ∫ y, inner 𝕜 (u y) (v y) ∂μ) := by
  obtain ⟨hi,he⟩ := overlap_factorizes a b u v _ _ (fun _ => rfl) (fun _ => rfl)
  exact (integral_re hi).trans (congrArg RCLike.re he)

end WhereWhenWhat
-- END VERBATIM COPY

end DraftCopy

/-! ## c2 `InternalForm`, corrected (C1, C2, C3) -/

/-- `object-geometry` c2 (DEFINITION), corrected. One internal Form: a carrier `K` at unit size
with its measure, values `V` over the scalars `𝕜` (ℝ or ℂ: C2), the admitted profiles (the end
or return conditions 𝓑), and the action S = ∫ dτ_a ℒ(φ, ∂_τ φ) with its form a slot (C1):
`lagrangian` is ℒ on one datum (φ, ∂_τ φ), `energy` the energy of the datum as the space states
it. No clock slot (C3): the clock τ_a of a wave is the clock of the whole that carries it. The
quadratic class is `QuadraticForm` below. No structure field joins two Forms.

What was narrower in the frozen text, and why it no longer is: the action was quadratic by
definition (C1), which closed SEL-01's open selection (its quartic candidate and the one linear in u̇,
NOT EXCLUDED there); the values were real (C2), though the approved table gives K_S "1 complex";
and a clock rate `clockRate : ℝ` sat in each Form over each event (C3), so one event could not
hold two wholes whose clock rates are f and 4f/5 (a whole on a platform and one moving at 3C/5).
One clock rate per event is general relativity's premise and is never built into a definition
(rule 8). -/
structure InternalForm (𝕜 K V : Type) [RCLike 𝕜] [MeasurableSpace K] [NormedAddCommGroup V]
    [InnerProductSpace 𝕜 V] [FiniteDimensional 𝕜 V] where
  /-- dμ, the measure on the carrier (GEO-X-4). -/
  μ : Measure K
  sigmaFinite : SigmaFinite μ
  /-- 𝒜: the admitted profiles, meeting the end or return conditions 𝓑 (GEO-X-4). -/
  admitted : Submodule 𝕜 (K → V)
  /-- ℒ(φ, ∂_τ φ): the action's form, a slot (C1). S = ∫ dτ_a ℒ. -/
  lagrangian : (K → V) → (K → V) → ℝ
  /-- E(φ, ∂_τ φ): the energy of a datum, as the space states it (C1). -/
  energy : (K → V) → (K → V) → ℝ
  /-- The turn, by its reading J(φ, ∂_τ φ), where the space has one (GEO-X-15). -/
  turn : Option ((K → V) → (K → V) → ℝ)

attribute [instance] InternalForm.sigmaFinite

namespace InternalForm

variable {𝕜 K V : Type} [RCLike 𝕜] [MeasurableSpace K] [NormedAddCommGroup V]
  [InnerProductSpace 𝕜 V] [FiniteDimensional 𝕜 V] (F : InternalForm 𝕜 K V)

/-- The L²(K, μ; V) pairing of two profiles, in the scalars 𝕜. -/
def pair (φ ψ : K → V) : 𝕜 := ∫ y, inner 𝕜 (φ y) (ψ y) ∂F.μ

end InternalForm

/-- The quadratic class (QUAD, UNTRACED: GEO line 0.5, GEO-X-5; SEL-01's P3, "sufficient, not
unique"): S = (𝖪/2) ∫ dτ_a [ ‖∂_τ φ‖² − (d/r)² 𝔮(φ, φ) ], 𝔮 Hermitian and nonnegative on 𝒜, with
modes e_j and λ_j ≥ 0. Every Form on file is an instance; SEL-01's quartic action and its action
linear in u̇ are members of `InternalForm` and not of this class. -/
structure QuadraticForm (𝕜 K V : Type) [RCLike 𝕜] [MeasurableSpace K] [NormedAddCommGroup V]
    [InnerProductSpace 𝕜 V] [FiniteDimensional 𝕜 V] extends InternalForm 𝕜 K V where
  /-- 𝔮: the gradient form at unit size, Hermitian. -/
  grad : (K → V) → (K → V) → 𝕜
  grad_conj : ∀ φ ψ, grad ψ φ = conj (grad φ ψ)
  grad_nonneg : ∀ φ ∈ admitted, 0 ≤ RCLike.re (grad φ φ)
  /-- The index of the modes. -/
  Mode : Type
  countable : Countable Mode
  /-- e_j, the modes: a choice of basis inside each eigenspace (row X-c, NOT FIXED). -/
  mode : Mode → K → V
  /-- λ_j, the dimensionless eigenvalue of e_j. -/
  eig : Mode → ℝ
  eig_nonneg : ∀ j, 0 ≤ eig j
  /-- 𝖪, d, r: the action coefficient, the internal speed and the size. -/
  coeff : ℝ
  speed : ℝ
  size : ℝ
  coeff_pos : 0 < coeff
  speed_pos : 0 < speed
  size_pos : 0 < size
  /-- The action's form in this class. -/
  lagrangian_eq : ∀ φ φdot, lagrangian φ φdot = coeff / 2 *
    (RCLike.re (∫ y, inner 𝕜 (φdot y) (φdot y) ∂μ) - (speed / size) ^ 2 * RCLike.re (grad φ φ))
  /-- The energy in this class. -/
  energy_eq : ∀ φ φdot, energy φ φdot = coeff / 2 *
    (RCLike.re (∫ y, inner 𝕜 (φdot y) (φdot y) ∂μ) + (speed / size) ^ 2 * RCLike.re (grad φ φ))

attribute [instance] QuadraticForm.countable

namespace QuadraticForm

variable {𝕜 K V : Type} [RCLike 𝕜] [MeasurableSpace K] [NormedAddCommGroup V]
  [InnerProductSpace 𝕜 V] [FiniteDimensional 𝕜 V] (Q : QuadraticForm 𝕜 K V)

/-- x_j(φ) = ⟨e_j, φ⟩, the modal coordinate, in 𝕜. -/
def coord (j : Q.Mode) (φ : K → V) : 𝕜 := Q.pair (Q.mode j) φ

/-- ω_j = d √λ_j / r. -/
def omega (j : Q.Mode) : ℝ := Q.speed * Real.sqrt (Q.eig j) / Q.size

/-- Obligation 1 of membership (as frozen, in the scalars 𝕜; over ℝ identical to the frozen
text): the gradient form is sesquilinear on 𝒜, the admitted profiles are square integrable, and
the e_j are admitted, orthonormal and weak eigenvectors of 𝔮. -/
structure IsSpectral : Prop where
  memL2 : ∀ φ ∈ Q.admitted, MemLp φ 2 Q.μ
  grad_add : ∀ φ₁ ∈ Q.admitted, ∀ φ₂ ∈ Q.admitted, ∀ ψ ∈ Q.admitted,
    Q.grad (φ₁ + φ₂) ψ = Q.grad φ₁ ψ + Q.grad φ₂ ψ
  grad_smul : ∀ c : 𝕜, ∀ φ ∈ Q.admitted, ∀ ψ ∈ Q.admitted, Q.grad (c • φ) ψ = conj c * Q.grad φ ψ
  mode_mem : ∀ j, Q.mode j ∈ Q.admitted
  normed : ∀ j, Q.pair (Q.mode j) (Q.mode j) = 1
  orthogonal : ∀ i j, i ≠ j → Q.pair (Q.mode i) (Q.mode j) = 0
  eigen : ∀ j, ∀ ψ ∈ Q.admitted, Q.grad (Q.mode j) ψ = (Q.eig j : 𝕜) * Q.pair (Q.mode j) ψ

/-- Obligation 2 of membership (as frozen, in the scalars 𝕜; over ℝ identical to the frozen
text): the modes are complete, in L² on the closure of 𝒜 and in the energy norm on 𝒜 (Parseval
on the core for both). On file this is a GAP on every space (`object-geometry` c4 (iii), c6 (v);
S.EXTRA.274; `space-colour` c2). -/
structure ModesComplete : Prop where
  l2 : ∀ φ ∈ Q.admitted, HasSum (fun j => ‖Q.coord j φ‖ ^ 2) (RCLike.re (Q.pair φ φ))
  energy : ∀ φ ∈ Q.admitted,
    HasSum (fun j => Q.eig j * ‖Q.coord j φ‖ ^ 2) (RCLike.re (Q.grad φ φ))

/-- A member of the quadratic class: the data with both obligations met. -/
def IsMember : Prop := Q.IsSpectral ∧ Q.ModesComplete

end QuadraticForm

/-! ### The three constructors on file (unchanged mathematics; no clock argument) -/

/-- The unit interval, measure of total `m`: `m · dy` on [0, 1]. -/
def intervalMeasure (m : ℝ) : Measure ℝ :=
  (Real.toNNReal m) • volume.restrict (Set.Icc (0 : ℝ) 1)

instance (m : ℝ) : IsFiniteMeasure (intervalMeasure m) := by
  unfold intervalMeasure; infer_instance

/-- Fixed ends: C¹ profiles with φ(0) = φ(1) = 0. -/
def intervalAdmitted (V : Type) [NormedAddCommGroup V] [InnerProductSpace ℝ V] :
    Submodule ℝ (ℝ → V) where
  carrier := {φ | ContDiff ℝ 1 φ ∧ φ 0 = 0 ∧ φ 1 = 0}
  zero_mem' := ⟨contDiff_const, rfl, rfl⟩
  add_mem' := by
    rintro φ ψ ⟨hφ, hφ0, hφ1⟩ ⟨hψ, hψ0, hψ1⟩
    exact ⟨hφ.add hψ, by simp [hφ0, hψ0], by simp [hφ1, hψ1]⟩
  smul_mem' := by
    rintro c φ ⟨hφ, hφ0, hφ1⟩
    exact ⟨hφ.const_smul c, by simp [hφ0], by simp [hφ1]⟩

/-- 𝔮(φ, ψ) = ∫ ⟨φ′, ψ′⟩ dμ on the unit interval. -/
def intervalGrad (V : Type) [NormedAddCommGroup V] [InnerProductSpace ℝ V] (m : ℝ)
    (φ ψ : ℝ → V) : ℝ :=
  ∫ y, inner ℝ (deriv φ y) (deriv ψ y) ∂(intervalMeasure m)

/-- The interval Form with fixed ends, real values in any finite-dimensional `V` (the class of
`object-geometry` c4): modes √(2/m) sin(nπy) b_i, n ≥ 1, λ = (nπ)². A member of the quadratic
class by its data; no clock argument (C3). -/
def intervalForm {V : Type} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    [FiniteDimensional ℝ V] {ι : Type} [Fintype ι] (b : OrthonormalBasis ι ℝ V)
    (m coeff speed size : ℝ) (hm : 0 < m) (hc : 0 < coeff) (hs : 0 < speed)
    (hr : 0 < size) (turn : Option ((ℝ → V) → (ℝ → V) → ℝ)) : QuadraticForm ℝ ℝ V where
  μ := intervalMeasure m
  sigmaFinite := inferInstance
  admitted := intervalAdmitted V
  lagrangian φ φdot := coeff / 2 *
    (RCLike.re (∫ y, inner ℝ (φdot y) (φdot y) ∂(intervalMeasure m)) -
      (speed / size) ^ 2 * RCLike.re (intervalGrad V m φ φ))
  energy φ φdot := coeff / 2 *
    (RCLike.re (∫ y, inner ℝ (φdot y) (φdot y) ∂(intervalMeasure m)) +
      (speed / size) ^ 2 * RCLike.re (intervalGrad V m φ φ))
  turn := turn
  grad := intervalGrad V m
  grad_conj φ ψ := by
    rw [RCLike.conj_to_real]
    unfold intervalGrad
    congr 1
    funext y
    rw [real_inner_comm]
  grad_nonneg φ _ := by
    rw [RCLike.re_to_real]
    exact integral_nonneg fun _ => real_inner_self_nonneg
  Mode := ℕ × ι
  countable := inferInstance
  mode j y := (Real.sqrt (2 / m) * Real.sin (((j.1 : ℝ) + 1) * Real.pi * y)) • b j.2
  eig j := (((j.1 : ℝ) + 1) * Real.pi) ^ 2
  eig_nonneg _ := sq_nonneg _
  coeff := coeff
  speed := speed
  size := size
  coeff_pos := hc
  speed_pos := hs
  size_pos := hr
  lagrangian_eq _ _ := rfl
  energy_eq _ _ := rfl

/-- The angle circle: dθ/2π on (0, 2π]. -/
def circleMeasure : Measure ℝ :=
  (Real.toNNReal (2 * Real.pi)⁻¹) • volume.restrict (Set.Ioc (0 : ℝ) (2 * Real.pi))

instance : IsFiniteMeasure circleMeasure := by
  unfold circleMeasure; infer_instance

/-- The return after one turn: +1 (periodic) or −1 (sign-reversing, the marked circle). -/
def circleReturn (twisted : Bool) : ℝ := if twisted then -1 else 1

/-- The frequency index: n + 1 (periodic, zero mean) or n + 1/2 (sign-reversing), n ∈ ℕ. -/
def circleFreq (twisted : Bool) (n : ℕ) : ℝ := if twisted then (n : ℝ) + 1 / 2 else (n : ℝ) + 1

/-- C¹ profiles with φ(θ + 2π) = σ φ(θ); on the periodic circle also zero mean. -/
def circleAdmitted (V : Type) [NormedAddCommGroup V] [InnerProductSpace ℝ V] (twisted : Bool) :
    Submodule ℝ (ℝ → V) where
  carrier := {φ | ContDiff ℝ 1 φ ∧ (∀ θ, φ (θ + 2 * Real.pi) = circleReturn twisted • φ θ) ∧
    (twisted = false → ∫ θ in (0 : ℝ)..(2 * Real.pi), φ θ = 0)}
  zero_mem' := ⟨contDiff_const, fun _ => by simp, fun _ => by simp⟩
  add_mem' := by
    rintro φ ψ ⟨hφ, hφr, hφm⟩ ⟨hψ, hψr, hψm⟩
    refine ⟨hφ.add hψ, fun θ => by simp [hφr θ, hψr θ, smul_add], fun h => ?_⟩
    simp only [Pi.add_apply]
    rw [intervalIntegral.integral_add (hφ.continuous.intervalIntegrable _ _)
      (hψ.continuous.intervalIntegrable _ _), hφm h, hψm h, add_zero]
  smul_mem' := by
    rintro c φ ⟨hφ, hφr, hφm⟩
    refine ⟨hφ.const_smul c, fun θ => by simp [hφr θ, smul_comm c], fun h => ?_⟩
    simp only [Pi.smul_apply]
    rw [intervalIntegral.integral_smul, hφm h, smul_zero]

/-- 𝔮(φ, ψ) = ∫ ⟨φ′, ψ′⟩ dθ/2π. -/
def circleGrad (V : Type) [NormedAddCommGroup V] [InnerProductSpace ℝ V] (φ ψ : ℝ → V) : ℝ :=
  ∫ θ, inner ℝ (deriv φ θ) (deriv ψ θ) ∂circleMeasure

/-- The circle Form, real values in any finite-dimensional `V`, return σ, any phase θ₀ (the class
of `object-geometry` c6 for σ = +1; the marked circle for σ = −1): modes √2 cos(m(θ − θ₀)) b_i and
√2 sin(m(θ − θ₀)) b_i, m = `circleFreq`, λ = m². No clock argument (C3). -/
def circleForm {V : Type} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    [FiniteDimensional ℝ V] {ι : Type} [Fintype ι] (b : OrthonormalBasis ι ℝ V)
    (twisted : Bool) (coeff speed size θ₀ : ℝ) (hc : 0 < coeff) (hs : 0 < speed)
    (hr : 0 < size) (turn : Option ((ℝ → V) → (ℝ → V) → ℝ)) : QuadraticForm ℝ ℝ V where
  μ := circleMeasure
  sigmaFinite := inferInstance
  admitted := circleAdmitted V twisted
  lagrangian φ φdot := coeff / 2 *
    (RCLike.re (∫ y, inner ℝ (φdot y) (φdot y) ∂circleMeasure) -
      (speed / size) ^ 2 * RCLike.re (circleGrad V φ φ))
  energy φ φdot := coeff / 2 *
    (RCLike.re (∫ y, inner ℝ (φdot y) (φdot y) ∂circleMeasure) +
      (speed / size) ^ 2 * RCLike.re (circleGrad V φ φ))
  turn := turn
  grad := circleGrad V
  grad_conj φ ψ := by
    rw [RCLike.conj_to_real]
    unfold circleGrad
    congr 1
    funext y
    rw [real_inner_comm]
  grad_nonneg φ _ := by
    rw [RCLike.re_to_real]
    exact integral_nonneg fun _ => real_inner_self_nonneg
  Mode := ℕ × Bool × ι
  countable := inferInstance
  mode j θ :=
    (Real.sqrt 2 * (if j.2.1 then Real.sin (circleFreq twisted j.1 * (θ - θ₀))
      else Real.cos (circleFreq twisted j.1 * (θ - θ₀)))) • b j.2.2
  eig j := circleFreq twisted j.1 ^ 2
  eig_nonneg _ := sq_nonneg _
  coeff := coeff
  speed := speed
  size := size
  coeff_pos := hc
  speed_pos := hs
  size_pos := hr
  lagrangian_eq _ _ := rfl
  energy_eq _ _ := rfl

/-- Hopf coordinates (η, α, β) ↦ z = (cos η e^{iα}, sin η e^{iβ}) (GEO-S-1). -/
def hopf (p : ℝ × ℝ × ℝ) : ℂ × ℂ :=
  ((Real.cos p.1 : ℂ) * Complex.exp (p.2.1 * Complex.I),
    (Real.sin p.1 : ℂ) * Complex.exp (p.2.2 * Complex.I))

/-- The coordinate box 0 ≤ η ≤ π/2, 0 < α, β ≤ 2π. -/
def sphereBox : Set (ℝ × ℝ × ℝ) :=
  Set.Icc 0 (Real.pi / 2) ×ˢ (Set.Ioc 0 (2 * Real.pi) ×ˢ Set.Ioc 0 (2 * Real.pi))

/-- dμ_S = (sin η cos η / 2π²) dη dα dβ (GEO-S-1). -/
def sphereMeasure : Measure (ℝ × ℝ × ℝ) :=
  (volume.restrict sphereBox).withDensity fun p =>
    ENNReal.ofReal (Real.sin p.1 * Real.cos p.1 / (2 * Real.pi ^ 2))

/-- Character k, values in any complex `V` (C2, the S³ constructor widened from ℂ):
Φ = G ∘ hopf with G of class C¹ on ℂ² and G(e^{iξ} z) = e^{−ikξ} G(z). -/
def sphereAdmitted (V : Type) [NormedAddCommGroup V] [InnerProductSpace ℂ V] (k : ℤ) :
    Submodule ℂ (ℝ × ℝ × ℝ → V) where
  carrier := {Φ | ∃ G : ℂ × ℂ → V, ContDiff ℝ 1 G ∧
    (∀ (ξ : ℝ) (z : ℂ × ℂ),
      G (Complex.exp (ξ * Complex.I) • z) = Complex.exp (-((k : ℝ) * ξ) * Complex.I) • G z) ∧
    Φ = G ∘ hopf}
  zero_mem' := ⟨0, contDiff_const, fun _ _ => by simp, rfl⟩
  add_mem' := by
    rintro Φ Ψ ⟨G, hG, hGe, rfl⟩ ⟨H, hH, hHe, rfl⟩
    exact ⟨G + H, hG.add hH, fun ξ z => by simp [hGe, hHe, smul_add], rfl⟩
  smul_mem' := by
    rintro c Φ ⟨G, hG, hGe, rfl⟩
    refine ⟨c • G, hG.const_smul c, fun ξ z => ?_, rfl⟩
    simp only [Pi.smul_apply, hGe]
    exact smul_comm c _ _

/-- ∂_η, ∂_α, ∂_β of a profile in Hopf coordinates. -/
def dEta {V : Type} [NormedAddCommGroup V] [InnerProductSpace ℂ V] (Φ : ℝ × ℝ × ℝ → V)
    (p : ℝ × ℝ × ℝ) : V := deriv (fun e => Φ (e, p.2.1, p.2.2)) p.1
def dAlpha {V : Type} [NormedAddCommGroup V] [InnerProductSpace ℂ V] (Φ : ℝ × ℝ × ℝ → V)
    (p : ℝ × ℝ × ℝ) : V := deriv (fun a => Φ (p.1, a, p.2.2)) p.2.1
def dBeta {V : Type} [NormedAddCommGroup V] [InnerProductSpace ℂ V] (Φ : ℝ × ℝ × ℝ → V)
    (p : ℝ × ℝ × ℝ) : V := deriv (fun b => Φ (p.1, p.2.1, b)) p.2.2

/-- The integrand of 𝔮 in the round metric g = dη² + cos²η dα² + sin²η dβ², Hermitian. -/
def sphereDensity {V : Type} [NormedAddCommGroup V] [InnerProductSpace ℂ V]
    (Φ Ψ : ℝ × ℝ × ℝ → V) (p : ℝ × ℝ × ℝ) : ℂ :=
  inner ℂ (dEta Φ p) (dEta Ψ p) +
    (((Real.cos p.1 ^ 2)⁻¹ : ℝ) : ℂ) * inner ℂ (dAlpha Φ p) (dAlpha Ψ p) +
    (((Real.sin p.1 ^ 2)⁻¹ : ℝ) : ℂ) * inner ℂ (dBeta Φ p) (dBeta Ψ p)

/-- 𝔮(Φ, Ψ) = ∫ ⟨∇Φ, ∇Ψ⟩ dμ_S. -/
def sphereGrad {V : Type} [NormedAddCommGroup V] [InnerProductSpace ℂ V]
    (Φ Ψ : ℝ × ℝ × ℝ → V) : ℂ :=
  ∫ p, sphereDensity Φ Ψ p ∂sphereMeasure

/-- The unit round three-sphere Form of character k, values in any finite-dimensional complex
`V`. Eigenvalue ℓ(ℓ + 2) with ℓ = |k| + 2h at degree h; the mode family an argument. -/
def sphereForm {V : Type} [NormedAddCommGroup V] [InnerProductSpace ℂ V] [FiniteDimensional ℂ V]
    (k : ℤ) (coeff speed size : ℝ) (hc : 0 < coeff) (hs : 0 < speed)
    (hr : 0 < size) (J : Type) [Countable J] (deg : J → ℕ) (Y : J → ℝ × ℝ × ℝ → V)
    (turn : Option ((ℝ × ℝ × ℝ → V) → (ℝ × ℝ × ℝ → V) → ℝ)) :
    QuadraticForm ℂ (ℝ × ℝ × ℝ) V where
  μ := sphereMeasure
  sigmaFinite := by unfold sphereMeasure; infer_instance
  admitted := sphereAdmitted V k
  lagrangian Φ Φdot := coeff / 2 *
    (RCLike.re (∫ p, inner ℂ (Φdot p) (Φdot p) ∂sphereMeasure) -
      (speed / size) ^ 2 * RCLike.re (sphereGrad Φ Φ))
  energy Φ Φdot := coeff / 2 *
    (RCLike.re (∫ p, inner ℂ (Φdot p) (Φdot p) ∂sphereMeasure) +
      (speed / size) ^ 2 * RCLike.re (sphereGrad Φ Φ))
  turn := turn
  grad := sphereGrad
  grad_conj Φ Ψ := by
    unfold sphereGrad
    rw [← integral_conj]
    congr 1
    funext p
    simp only [sphereDensity, map_add, map_mul, Complex.conj_ofReal, inner_conj_symm]
  grad_nonneg Φ _ := by
    unfold sphereGrad
    by_cases hi : Integrable (fun p => sphereDensity Φ Φ p) sphereMeasure
    · rw [← integral_re hi]
      refine integral_nonneg fun p => ?_
      have h1 : (0 : ℝ) ≤ RCLike.re (inner ℂ (dEta Φ p) (dEta Φ p)) := inner_self_nonneg
      have h2 : (0 : ℝ) ≤ RCLike.re (inner ℂ (dAlpha Φ p) (dAlpha Φ p)) := inner_self_nonneg
      have h3 : (0 : ℝ) ≤ RCLike.re (inner ℂ (dBeta Φ p) (dBeta Φ p)) := inner_self_nonneg
      have c2 : (0 : ℝ) ≤ (Real.cos p.1 ^ 2)⁻¹ := inv_nonneg.2 (sq_nonneg _)
      have s2 : (0 : ℝ) ≤ (Real.sin p.1 ^ 2)⁻¹ := inv_nonneg.2 (sq_nonneg _)
      simp only [sphereDensity, map_add, RCLike.re_to_complex, Complex.re_ofReal_mul] at h1 h2 h3 ⊢
      exact add_nonneg (add_nonneg h1 (mul_nonneg c2 h2)) (mul_nonneg s2 h3)
    · rw [integral_undef hi]
      simp
  Mode := J
  countable := inferInstance
  mode := Y
  eig j := ((k.natAbs + 2 * deg j : ℕ) : ℝ) * (((k.natAbs + 2 * deg j : ℕ) : ℝ) + 2)
  eig_nonneg _ := by positivity
  coeff := coeff
  speed := speed
  size := size
  coeff_pos := hc
  speed_pos := hs
  size_pos := hr
  lagrangian_eq _ _ := rfl
  energy_eq _ _ := rfl

/-! ### The seven Forms on file, each an instance by substitution (UNTRACED selections) -/

/-- ε(x, y) = x₁y₂ − x₂y₁ on the value plane of K_Q (GEO-Q-2). -/
def epsQ (x y : EuclideanSpace ℝ (Fin 2)) : ℝ := x 0 * y 1 - x 1 * y 0

/-- K_Q's turn reading: J_Q = α_Q ∫ ε(u, u̇) dξ (GEO-Q-6, Q-8). -/
def turnQ (L α : ℝ) (u udot : ℝ → EuclideanSpace ℝ (Fin 2)) : ℝ :=
  α * ∫ y, epsQ (u y) (udot y) ∂(intervalMeasure L)

/-- K_S's turn reading: Q = −I_S Im⟨Φ, Φ_τ⟩ (GEO-S-4, S-5). -/
def turnS (I : ℝ) (Φ Φdot : ℝ × ℝ × ℝ → ℂ) : ℝ :=
  -I * ∫ p, ((starRingEnd ℂ) (Φ p) * Φdot p).im ∂sphereMeasure

/-- K_Q (GEO-Q-1 to Q-8; `space-charge` 3.1): [0, L_Q] with dξ = L_Q dy, u ∈ ℝ², fixed ends,
S_Q = (α_Q/2)∫dτ_Q dξ (|u̇|² − v_Q²|u_ξ|²). P1 to P4, P6 UNTRACED (SEL-01: "sufficient, not
unique"). -/
def formQ (LQ vQ αQ : ℝ) (hL : 0 < LQ) (hv : 0 < vQ) (hα : 0 < αQ) :
    QuadraticForm ℝ ℝ (EuclideanSpace ℝ (Fin 2)) :=
  intervalForm (EuclideanSpace.basisFun (Fin 2) ℝ) LQ αQ vQ LQ hL hα hv hL
    (some (turnQ LQ αQ))

/-- K_S (GEO-S-1 to S-5; `space-spin` 3.1, 3.2): unit round S³, values ℂ (a ℂ-Form, C2),
character k, S_S = (I_S/2)∫dτ dμ_S (|Φ_τ|² − Ω²|∇Φ|²), Ω = v_S/a_S (SIZE-S). A1 to A3
UNTRACED; k = 1 OPL-0379 UNTRACED. -/
def formS (k : ℤ) (IS vS aS : ℝ) (hI : 0 < IS) (hv : 0 < vS) (ha : 0 < aS)
    (J : Type) [Countable J] (deg : J → ℕ) (Y : J → ℝ × ℝ × ℝ → ℂ) :
    QuadraticForm ℂ (ℝ × ℝ × ℝ) ℂ :=
  sphereForm k IS vS aS hI hv ha J deg Y (some (turnS IS))

/-- K_C (GEO-C-1 to C-3; `space-colour` 3.1): the marked circle, w real, w(θ + 2π) = −w(θ),
S_C = (M_C/2)∫dτ_C dμ (ẇ² − ν_C² w_θ²), ν_C = v_C/a_C. CC-P01, CC-P02 UNTRACED; the selection
`space-colour` c6 not yet derived; the turn NOT FIXED (C-e), an argument. -/
def formC (aC vC MC θ₀ : ℝ) (ha : 0 < aC) (hv : 0 < vC) (hM : 0 < MC)
    (turnC : Option ((ℝ → ℝ) → (ℝ → ℝ) → ℝ)) : QuadraticForm ℝ ℝ ℝ :=
  circleForm (OrthonormalBasis.singleton Unit ℝ) true MC vC aC θ₀ hM hv ha turnC

/-- K_F (GEO-F-1 to F-3; `space-flavour` 3.1): [0, L_F] with dξ_F/L_F = dy, w real, fixed ends,
S_F = (𝓘_F/2)∫dτ_F (dξ_F/L_F)(ẇ² − v_F² w_ξ²). F P1 to P3 UNTRACED; the turn PROSE ONLY. -/
def formF (LF vF iF : ℝ) (hL : 0 < LF) (hv : 0 < vF) (hI : 0 < iF)
    (turnF : Option ((ℝ → ℝ) → (ℝ → ℝ) → ℝ)) : QuadraticForm ℝ ℝ ℝ :=
  intervalForm (OrthonormalBasis.singleton Unit ℝ) 1 iF vF LF one_pos hI hv hL turnF

/-- K_I (GEO-I-1, I-2; `space-inertia` 3.1): the oriented circle, u real, periodic, zero mean,
S_I = (κ_I/2)∫dτ_I dμ (u̇² − (v_I/a_I)² u_θ²). IP1, IP2, IP4 UNTRACED; the turn PROSE ONLY. -/
def formI (aI vI κI θ₀ : ℝ) (ha : 0 < aI) (hv : 0 < vI) (hκ : 0 < κI)
    (turnI : Option ((ℝ → ℝ) → (ℝ → ℝ) → ℝ)) : QuadraticForm ℝ ℝ ℝ :=
  circleForm (OrthonormalBasis.singleton Unit ℝ) false κI vI aI θ₀ hκ hv ha turnI

/-- K_G (GEO-G-1, G-2; `space-gravitational-coupling` 3.1): the receiver circle,
dℓ_G = (a_G/√F_G) dθ, so the size is a_G/√F_G and λ = n² (the same ω_n = n v_G √F_G / a_G as
`InternalWaveSpeed.Mode.gravity`), F_G = 1 + λ_G eᵀ𝒯e > 0. GP2 to GP4 UNTRACED. -/
def formG (aG vG κG FG θ₀ : ℝ) (ha : 0 < aG) (hv : 0 < vG) (hκ : 0 < κG) (hF : 0 < FG)
    (turnG : Option ((ℝ → ℝ) → (ℝ → ℝ) → ℝ)) : QuadraticForm ℝ ℝ ℝ :=
  circleForm (OrthonormalBasis.singleton Unit ℝ) false κG vG (aG / Real.sqrt FG) θ₀ hκ hv
    (div_pos ha (Real.sqrt_pos.2 hF)) turnG

/-- K_E (GEO-E-1, E-2; `space-charge-coupling` 3.1): the receiver circle, ds² = R_E² dθ²,
w real, periodic, zero mean, S_E = (κ_E/2)∫dt dμ (w_t² − (c_E/R_E)² w_θ²); which clock its dt is
belongs to the whole that carries the wave (C3; a3). EQP2 UNTRACED. -/
def formE (RE cE κE θ₀ : ℝ) (hR : 0 < RE) (hc : 0 < cE) (hκ : 0 < κE)
    (turnE : Option ((ℝ → ℝ) → (ℝ → ℝ) → ℝ)) : QuadraticForm ℝ ℝ ℝ :=
  circleForm (OrthonormalBasis.singleton Unit ℝ) false κE cE RE θ₀ hκ hc hR turnE

/-! ## c5 `Geometry`, corrected (C2, C3, C4, C6, C7) -/

/-- A place: n distance coordinates in the units of the observer at infinite distance (A).
n = 3 is the allowed case (the author, msg_1198). The coordinate type's own norm is used for no
reading: the rulers are `Geometry.rulers`. -/
abbrev Place (n : ℕ) := Fin n → ℝ

/-- An event x = (t, x): a time and a place (A1; GEO-M3-1, GEO-T-1), past, present and future. -/
abbrev Event (n : ℕ) := ℝ × Place n

/-- `object-geometry` c5 (DEFINITION), corrected: the Geometry as one object (GEO-0),
M³ + M¹ + one internal space per attribute, each its own space, with the external block of every
history over it (C4). -/
structure Geometry (n : ℕ) where
  /-- The attributes: any finite index (A2's seven an instance; GEO-X-1). -/
  A : Type
  [instFintype : Fintype A]
  [instDecEq : DecidableEq A]
  /-- The model carrier K_a of each attribute's fibres (GEO-X-3 with GEO-P01, UNTRACED). -/
  carrier : A → Type
  [instMeas : ∀ a, MeasurableSpace (carrier a)]
  /-- The scalars of each attribute's values, ℝ or ℂ (C2). -/
  scalar : A → Type
  [instRC : ∀ a, RCLike (scalar a)]
  /-- The values V_a of each attribute's waves. -/
  values : A → Type
  [instNorm : ∀ a, NormedAddCommGroup (values a)]
  [instInner : ∀ a, InnerProductSpace (scalar a) (values a)]
  [instFinDim : ∀ a, FiniteDimensional (scalar a) (values a)]
  /-- The Form on the fibre K_{a,x} over every event x, any action (C1), no clock slot (C3): an
  argument for every space. Whether it changes with x is row X-m, NOT FIXED (on file it does on
  K_G, through F_G). -/
  form : (a : A) → Event n → InternalForm (scalar a) (carrier a) (values a)
  /-- The external block of every history over this Geometry: a whole's state on M³ + M¹ at
  one moment (C4; GEO-X-11's one history; `particle-standing-waves` 3.1 (iv); queue P1). -/
  Ext : Type
  [instExt : AddCommMonoid Ext]
  /-- The scalars of a whole's profile on M³ (real or complex: the overlap's data, gww a3). -/
  extScalar : Type
  [instExtRC : RCLike extScalar]
  /-- ψ: a whole's profile on the places, read from its external block (gww 3.5's ψ_A). -/
  profile : Ext → Place n → extScalar
  /-- ρ: a whole's density on the places, read from its external block (gww 3.6). Which
  density (‖ψ‖², or the energy density of `momentum`'s centre of energy) is NOT FIXED. -/
  density : Ext → Place n → ℝ
  /-- C, with κ = 1/C² at every event (GEO-T-3; AN-2). -/
  C : ℝ
  C_pos : 0 < C
  /-- f: the clock rate of the observer on a platform at the event's place, read against A
  (SA-4: dτ = f dt), valued in ℂ (C6: GEO line 0.9, F < 0 gives f = ±i√(−F)). No sign, no
  reality and no value imposed. Narrower before: f was real, so that value could not be
  written, and the type carried in general relativity's premise that an observer on a platform
  has a real clock rate. -/
  clockRate : Event n → ℂ
  /-- h: the rulers of that observer (SA-4: dℓ² = h(dx, dx)), a symmetric bilinear form. -/
  rulers : Event n → LinearMap.BilinForm ℝ (Place n)
  rulers_symm : ∀ x u w, rulers x u w = rulers x w u

-- `RCLike` takes its type as a semi-out-parameter; these instances are found from a known
-- `G.scalar a` and `G.extScalar`, so the synthesis-order lint is switched off for them only.
set_option synthInstance.checkSynthOrder false in
attribute [instance] Geometry.instFintype Geometry.instDecEq Geometry.instMeas Geometry.instRC
  Geometry.instNorm Geometry.instInner Geometry.instFinDim Geometry.instExt Geometry.instExtRC

namespace Geometry

variable {n : ℕ} (G : Geometry n)

/-- w² = det h (GEO-X-19), exact, with no branch and no sign chosen (C7). Narrower before:
`volumeFactor = Real.sqrt (det h)` is 0 wherever det h < 0, so the frozen `physVolume` gave
those places measure zero. c5 now defines no measure on M³: the overlap's dV is
`geometry-where-when-what` 3.5's DEFINITION to write (a3); every statement here holds for every
measure ν. -/
def volumeSq (x : Event n) : ℝ :=
  (LinearMap.BilinForm.toMatrix' (G.rulers x)).det

/-- SA-7, a choice of unit: f → 1 at infinite distance. A named predicate. -/
def UnitAtInfinity : Prop :=
  ∀ t, Filter.Tendsto (fun p => G.clockRate (t, p)) (Bornology.cobounded (Place n)) (nhds 1)

/-- QUAD (UNTRACED; GEO line 0.5, GEO-X-5; SEL-01's P3) for space a: its Form over every event
is of the quadratic class. A named predicate, never a structure field (C1). -/
def Quadratic (a : G.A) : Prop :=
  ∀ x, ∃ Q : QuadraticForm (G.scalar a) (G.carrier a) (G.values a), Q.toInternalForm = G.form a x

/-- `object-geometry` a3's target for a whole on a platform (G-g; DT-5): its internal clock
τ runs at the platform's rate f at its place P(T), read against A's clock T. Named, not imposed
(C3); a whole in motion is a3's (f/γ, `moving_observer_reads`). It replaces the frozen
`PlatformClocks` (∀ a x, k_τ(𝔉_{a,x}) = f(x)), which DID NOT AGREE as typed: one rate per Form
per event cannot hold, at one event, a whole on a platform (rate f) and a whole moving at 3C/5
(rate 4f/5). The clock belongs to each whole; one clock rate per event is general relativity's
premise and is never built into a definition (rule 8). -/
def ClockOnPlatform (P : ℝ → Event n) (τ : ℝ → ℂ) : Prop :=
  ∀ T, HasDerivAt τ (G.clockRate (P T)) T

/-- Row X-m for space a: its Form is the same over every event. -/
def FormSameEverywhere (a : G.A) : Prop := ∀ x y, G.form a x = G.form a y

/-- The measure clause of `geometry-where-when-what` 3.5's class FACTOR. -/
def MeasureSameEverywhere (a : G.A) : Prop := ∀ x y, (G.form a x).μ = (G.form a y).μ

/-- The blocks of a history over this Geometry, on `Decay`'s `Option` indexing: the external
block `Ext` (C4), and on each internal space the state s_a = (φ_a, ∂_τ φ_a) (GEO-X-4). -/
def Block : Option G.A → Type
  | none => G.Ext
  | some a => (G.carrier a → G.values a) × (G.carrier a → G.values a)

instance blockAddCommMonoid (i : Option G.A) : AddCommMonoid (G.Block i) :=
  match i with
  | none => G.instExt
  | some a => (inferInstance : AddCommMonoid ((G.carrier a → G.values a) ×
      (G.carrier a → G.values a)))

open DraftCopy.WhereWhenWhat (centre) in
/-- The place of a whole at one moment: the centre of its density on M³ for a measure ν of the
calculation (gww 3.1, 3.6; C4). The measure is an argument (C7). -/
def place (ν : MeasureTheory.Measure (Place n)) (e : G.Ext) : Place n := centre ν (G.density e)

end Geometry

/-! ### The approved line as one instance of c5 (C8: every Form an argument) -/

open ParticlePatterns (Space)

deriving instance Fintype for ParticlePatterns.Space

/-- The carriers of the seven (the approved table): interval, three-sphere, circles. -/
def carrier7 : Space → Type
  | .electric => ℝ
  | .spin => ℝ × ℝ × ℝ
  | .colour => ℝ
  | .flavour => ℝ
  | .inertia => ℝ
  | .gravity => ℝ
  | .receiver => ℝ

/-- The scalars of the seven (C2; the approved table, msg_1070): ℂ on K_S, whose values are
"1 complex"; ℝ on the six others. -/
def scalar7 : Space → Type
  | .electric => ℝ
  | .spin => ℂ
  | .colour => ℝ
  | .flavour => ℝ
  | .inertia => ℝ
  | .gravity => ℝ
  | .receiver => ℝ

/-- The values of the seven: 2 real, 1 complex, 1 real (five times) (the approved table). -/
def values7 : Space → Type
  | .electric => EuclideanSpace ℝ (Fin 2)
  | .spin => ℂ
  | .colour => ℝ
  | .flavour => ℝ
  | .inertia => ℝ
  | .gravity => ℝ
  | .receiver => ℝ

instance carrier7Meas : ∀ s, MeasurableSpace (carrier7 s)
  | .electric => (inferInstance : MeasurableSpace ℝ)
  | .spin => (inferInstance : MeasurableSpace (ℝ × ℝ × ℝ))
  | .colour => (inferInstance : MeasurableSpace ℝ)
  | .flavour => (inferInstance : MeasurableSpace ℝ)
  | .inertia => (inferInstance : MeasurableSpace ℝ)
  | .gravity => (inferInstance : MeasurableSpace ℝ)
  | .receiver => (inferInstance : MeasurableSpace ℝ)

set_option synthInstance.checkSynthOrder false in
instance scalar7RC : ∀ s, RCLike (scalar7 s)
  | .electric => (inferInstance : RCLike ℝ)
  | .spin => (inferInstance : RCLike ℂ)
  | .colour => (inferInstance : RCLike ℝ)
  | .flavour => (inferInstance : RCLike ℝ)
  | .inertia => (inferInstance : RCLike ℝ)
  | .gravity => (inferInstance : RCLike ℝ)
  | .receiver => (inferInstance : RCLike ℝ)

instance values7Norm : ∀ s, NormedAddCommGroup (values7 s)
  | .electric => (inferInstance : NormedAddCommGroup (EuclideanSpace ℝ (Fin 2)))
  | .spin => (inferInstance : NormedAddCommGroup ℂ)
  | .colour => (inferInstance : NormedAddCommGroup ℝ)
  | .flavour => (inferInstance : NormedAddCommGroup ℝ)
  | .inertia => (inferInstance : NormedAddCommGroup ℝ)
  | .gravity => (inferInstance : NormedAddCommGroup ℝ)
  | .receiver => (inferInstance : NormedAddCommGroup ℝ)

instance values7Inner : ∀ s, InnerProductSpace (scalar7 s) (values7 s)
  | .electric => (inferInstance : InnerProductSpace ℝ (EuclideanSpace ℝ (Fin 2)))
  | .spin => (inferInstance : InnerProductSpace ℂ ℂ)
  | .colour => (inferInstance : InnerProductSpace ℝ ℝ)
  | .flavour => (inferInstance : InnerProductSpace ℝ ℝ)
  | .inertia => (inferInstance : InnerProductSpace ℝ ℝ)
  | .gravity => (inferInstance : InnerProductSpace ℝ ℝ)
  | .receiver => (inferInstance : InnerProductSpace ℝ ℝ)

instance values7FinDim : ∀ s, FiniteDimensional (scalar7 s) (values7 s)
  | .electric => (inferInstance : FiniteDimensional ℝ (EuclideanSpace ℝ (Fin 2)))
  | .spin => (inferInstance : FiniteDimensional ℂ ℂ)
  | .colour => (inferInstance : FiniteDimensional ℝ ℝ)
  | .flavour => (inferInstance : FiniteDimensional ℝ ℝ)
  | .inertia => (inferInstance : FiniteDimensional ℝ ℝ)
  | .gravity => (inferInstance : FiniteDimensional ℝ ℝ)
  | .receiver => (inferInstance : FiniteDimensional ℝ ℝ)

/-- Geometry = M³ + M¹ + K_Q + K_S + K_C + K_F + K_I + K_G + K_E (approved 2 December 2026),
with n = 3, the carriers, scalars and values of the approved table, and every Form an argument
(C8). Narrower before: the frozen `approvedLine` fixed the seven selections through `form7`,
colour's among them (`space-colour` c6 still "to state"); now the selections on file are one
member, `selectionsOnFile`. The external block, C, f and h stay arguments. -/
def approvedLine (form : (s : Space) → Event 3 → InternalForm (scalar7 s) (carrier7 s) (values7 s))
    (Ext : Type) [AddCommMonoid Ext] (extScalar : Type) [RCLike extScalar]
    (profile : Ext → Place 3 → extScalar) (density : Ext → Place 3 → ℝ)
    (C : ℝ) (hC : 0 < C) (f : Event 3 → ℂ)
    (h : Event 3 → LinearMap.BilinForm ℝ (Place 3)) (hh : ∀ x u w, h x u w = h x w u) :
    Geometry 3 where
  A := Space
  carrier := carrier7
  scalar := scalar7
  values := values7
  form := form
  Ext := Ext
  extScalar := extScalar
  profile := profile
  density := density
  C := C
  C_pos := hC
  clockRate := f
  rulers := h
  rulers_symm := hh

/-- The constants and open choices on file for the seven selected Forms (GEO Layer 3), as
arguments: nothing here is fixed. No clock argument (C3). -/
structure OnFile where
  LQ : ℝ
  vQ : ℝ
  αQ : ℝ
  hLQ : 0 < LQ
  hvQ : 0 < vQ
  hαQ : 0 < αQ
  kS : ℤ
  IS : ℝ
  vS : ℝ
  aS : ℝ
  hIS : 0 < IS
  hvS : 0 < vS
  haS : 0 < aS
  SMode : Type
  [sCountable : Countable SMode]
  sDeg : SMode → ℕ
  sY : SMode → ℝ × ℝ × ℝ → ℂ
  aC : ℝ
  vC : ℝ
  MC : ℝ
  θC : ℝ
  haC : 0 < aC
  hvC : 0 < vC
  hMC : 0 < MC
  turnC : Option ((ℝ → ℝ) → (ℝ → ℝ) → ℝ)
  LF : ℝ
  vF : ℝ
  iF : ℝ
  hLF : 0 < LF
  hvF : 0 < vF
  hiF : 0 < iF
  turnF : Option ((ℝ → ℝ) → (ℝ → ℝ) → ℝ)
  aI : ℝ
  vI : ℝ
  κI : ℝ
  θI : ℝ
  haI : 0 < aI
  hvI : 0 < vI
  hκI : 0 < κI
  turnI : Option ((ℝ → ℝ) → (ℝ → ℝ) → ℝ)
  aG : ℝ
  vG : ℝ
  κG : ℝ
  lamG : ℝ
  θG : ℝ
  e : Place 3
  tide : Event 3 → Matrix (Fin 3) (Fin 3) ℝ
  haG : 0 < aG
  hvG : 0 < vG
  hκG : 0 < κG
  hFG : ∀ x, 0 < 1 + lamG * (e ⬝ᵥ (tide x *ᵥ e))
  turnG : Option ((ℝ → ℝ) → (ℝ → ℝ) → ℝ)
  RE : ℝ
  cE : ℝ
  κE : ℝ
  θE : ℝ
  hRE : 0 < RE
  hcE : 0 < cE
  hκE : 0 < κE
  turnE : Option ((ℝ → ℝ) → (ℝ → ℝ) → ℝ)

attribute [instance] OnFile.sCountable

/-- The seven selections on file over every event (UNTRACED); only K_G's depends on the event. -/
def form7 (P : OnFile) : (s : Space) → Event 3 → QuadraticForm (scalar7 s) (carrier7 s) (values7 s)
  | .electric, _ => formQ P.LQ P.vQ P.αQ P.hLQ P.hvQ P.hαQ
  | .spin, _ => formS P.kS P.IS P.vS P.aS P.hIS P.hvS P.haS P.SMode P.sDeg P.sY
  | .colour, _ => formC P.aC P.vC P.MC P.θC P.haC P.hvC P.hMC P.turnC
  | .flavour, _ => formF P.LF P.vF P.iF P.hLF P.hvF P.hiF P.turnF
  | .inertia, _ => formI P.aI P.vI P.κI P.θI P.haI P.hvI P.hκI P.turnI
  | .gravity, x => formG P.aG P.vG P.κG (1 + P.lamG * (P.e ⬝ᵥ (P.tide x *ᵥ P.e))) P.θG
      P.haG P.hvG P.hκG (P.hFG x) P.turnG
  | .receiver, _ => formE P.RE P.cE P.κE P.θE P.hRE P.hcE P.hκE P.turnE

/-- The approved line with the selections on file: one member of c5 (C8). -/
def selectionsOnFile (P : OnFile) (Ext : Type) [AddCommMonoid Ext] (extScalar : Type)
    [RCLike extScalar] (profile : Ext → Place 3 → extScalar) (density : Ext → Place 3 → ℝ)
    (C : ℝ) (hC : 0 < C) (f : Event 3 → ℂ)
    (h : Event 3 → LinearMap.BilinForm ℝ (Place 3)) (hh : ∀ x u w, h x u w = h x w u) :
    Geometry 3 :=
  approvedLine (fun s x => (form7 P s x).toInternalForm) Ext extScalar profile density C hC f h hh

/-! ## c3 `WhereWhenWhat.Defs`, corrected (C5: any finite set of attributes) -/

namespace WhereWhenWhat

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
`Decay.Complete` with the attributes any set `A`. Narrower before: the frozen `Whole` was
`Decay.Complete` itself, whose returns are the seven slots `Fin 7` and whose readings range over
`ParticlePatterns.Space`, so c3 stated over c5 only for A2's seven; it now states over every
finite set of attributes, and on the seven it says exactly what the frozen one says
(`decay_complete_iff`). -/
def Whole {A : Type} {Rd : A → Type} (g : GranularityOver W A Rd) (test : DomainTest)
    (z : History W Fr) : Prop :=
  ∀ f, (∀ i, z i f ∈ g.values i ∧
      ∀ J ∈ g.cycles i (z i f), CollapseFromObservation.WholeTurn (g.unitSize i) J) ∧
    (∀ a, ∀ r ∈ g.readings (slice z f) a, g.admitted a r) ∧ TurnsOver g test (slice z f)

/-- PARTS-ADD (DEFINITION): z = Σ_k z_k blockwise over a finite index (unchanged). -/
def Parts [∀ i, AddCommMonoid (W i)] {K : Type} [Fintype K] (z : History W Fr)
    (zs : K → History W Fr) : Prop :=
  ∀ i f, z i f = ∑ k, zs k i f

/-- Inside one particle (unchanged but for `g`'s type). -/
def Inside [∀ i, AddCommMonoid (W i)] {K : Type} [Fintype K] {A : Type} {Rd : A → Type}
    (g : GranularityOver W A Rd) (test : DomainTest) (z : History W Fr) (zs : K → History W Fr)
    (k l : K) : Prop :=
  k ≠ l ∧ Parts z zs ∧ Whole g test z

/-- Between particles (unchanged but for `g`'s type; `b.apart` an argument, gww a2). -/
def Between {A : Type} {Rd : A → Type} (g : GranularityOver W A Rd) (test : DomainTest)
    (b : Boundary W Fr) (y y' : History W Fr) : Prop :=
  Whole g test y ∧ Whole g test y' ∧ b.apart y y'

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

/-- The seven-slot data from the general data at A = `Space` and `Reading`, through the same
bijection (the other direction of `ofDecay`; used only in `decayEquiv`). -/
def toDecay (g : GranularityOver W Space ParticlePatterns.Reading) (e : Space ≃ Fin 7) :
    CollapseFromObservation.Decay.Granularity W where
  values := g.values
  unitSize := g.unitSize
  positive := g.positive
  cycles := g.cycles
  readings := g.readings
  localReturn x i := g.localReturn x (e.symm i)
  jointReturn := g.jointReturn

/-- C5, the data in both directions (for the Lean writer): through any bijection `e` of the seven
constructors with the seven return slots, `Decay.Granularity` is exactly the general data at
A = `Space` whose admission is `Reading`'s own. With `decay_complete_iff`, the seven-slot
structure and the general one at the seven are equivalent; over any other finite A only the
general one states. -/
def decayEquiv (e : Space ≃ Fin 7) :
    CollapseFromObservation.Decay.Granularity W ≃
      {g : GranularityOver W Space ParticlePatterns.Reading //
        g.admitted = fun _ r => r.Admitted} where
  toFun g := ⟨ofDecay g e, rfl⟩
  invFun g := toDecay g.1 e
  left_inv g := by
    cases g
    simp [ofDecay, toDecay]
  right_inv g := by
    obtain ⟨⟨v, u, p, c, r, a, l, j⟩, h⟩ := g
    cases h
    simp [ofDecay, toDecay]

end WhereWhenWhat

/-! ## Checks: the WWW theorems over the corrected definitions, and the corrections at work

The checks K1 to K13 are CHECK-FREEZE-GEO-DEFS's. The freeze's checks: 1 is K6; 2 and 3 are K8
(with K7); 4 is K5; 5 is K4; 6 is kept below; 7 and 8 are K9 and K10 (the place P taken from the
history, C4); 9 is K11; 10 is moot after C7 (c5 defines no measure). -/

section Checks

open DraftCopy.WhereWhenWhat (centre share_centre_eq_whole_centre overlap_factorizes)
open CollapseFromObservation.Decay (DomainTest Boundary CanProduce Family one_or_several)
open CollapseFromObservation.Ownership (History)

variable {n : ℕ}

/-- K1 (C1). SEL-01's quartic action (its candidate 6) on K_Q's carrier and values is a member of
the corrected c2. Typing: the Lagrangian with the term −(g/4)∫‖u‖⁴ (`space-charge`'s P1, P2, P4
unchanged; P3 replaced). -/
example (L α v g : ℝ) : InternalForm ℝ ℝ (EuclideanSpace ℝ (Fin 2)) where
  μ := intervalMeasure L
  sigmaFinite := inferInstance
  admitted := intervalAdmitted (EuclideanSpace ℝ (Fin 2))
  lagrangian u udot := α / 2 * ∫ y, (‖udot y‖ ^ 2 - (v / L) ^ 2 * ‖deriv u y‖ ^ 2) ∂(intervalMeasure L)
    - g / 4 * ∫ y, ‖u y‖ ^ 4 ∂(intervalMeasure L)
  energy u udot := α / 2 * ∫ y, (‖udot y‖ ^ 2 + (v / L) ^ 2 * ‖deriv u y‖ ^ 2) ∂(intervalMeasure L)
    + g / 4 * ∫ y, ‖u y‖ ^ 4 ∂(intervalMeasure L)
  turn := some (turnQ L α)

/-- K2 (C1). SEL-01's comparison linear in ż (candidate 7, two polarizations z₊ = (z₀, z₁),
z₋ = (z₂, z₃) on the same base: values ℝ⁴) is a member of the corrected c2. Typing only. -/
example (L γ b : ℝ) : InternalForm ℝ ℝ (EuclideanSpace ℝ (Fin 4)) where
  μ := intervalMeasure L
  sigmaFinite := inferInstance
  admitted := intervalAdmitted _
  lagrangian z zdot := ∫ y, (γ / 2 * ((z y 0 * zdot y 1 - z y 1 * zdot y 0) -
      (z y 2 * zdot y 3 - z y 3 * zdot y 2)) - b / 2 * ‖deriv z y‖ ^ 2) ∂(intervalMeasure L)
  energy z _ := b / 2 * ∫ y, ‖deriv z y‖ ^ 2 ∂(intervalMeasure L)
  turn := some fun z _ => γ / 2 * ∫ y, ((z y 0 ^ 2 + z y 1 ^ 2) - (z y 2 ^ 2 + z y 3 ^ 2))
    ∂(intervalMeasure L)

/-- K3 (C1, C8). The selections on file are quadratic on every space: QUAD holds for them as
written, as a property of the member, not of the class. -/
example (P : OnFile) (Ext : Type) [AddCommMonoid Ext] (extScalar : Type) [RCLike extScalar]
    (profile : Ext → Place 3 → extScalar) (density : Ext → Place 3 → ℝ)
    (C : ℝ) (hC : 0 < C) (f : Event 3 → ℂ)
    (h : Event 3 → LinearMap.BilinForm ℝ (Place 3)) (hh : ∀ x u w, h x u w = h x w u) :
    ∀ s : Space, (selectionsOnFile P Ext extScalar profile density C hC f h hh).Quadratic s :=
  fun s x => ⟨form7 P s x, rfl⟩

/-- K4 (C5). c3 states over c5's blocks for every finite set of attributes, the attributes
themselves indexing the returns and the readings (typing). -/
example (G : Geometry n) (Rd : G.A → Type) (Fr : Type)
    (g : WhereWhenWhat.GranularityOver G.Block G.A Rd) (test : DomainTest)
    (z : History G.Block Fr) {K : Type} [Fintype K] (zs : K → History G.Block Fr) (k l : K) :
    Prop :=
  WhereWhenWhat.Inside g test z zs k l

/-- K5 (C5). `Between` is the relation `Decay.Candidate` asks of two daughters. -/
example {I O Fr : Type} {W : I → Type} {ev : CollapseFromObservation.Decay.Event W O Fr}
    {g : CollapseFromObservation.Decay.Granularity W} {test : DomainTest} {b : Boundary W Fr}
    {T : ℝ} {z : History W Fr} {y : Family W Fr} (e : Space ≃ Fin 7)
    (h : CanProduce ev g test b T z y) :
    y.count = 1 ∨ (2 ≤ y.count ∧ ∀ i j, i ≠ j →
      WhereWhenWhat.Between (WhereWhenWhat.ofDecay g e) test b (y.daughter i) (y.daughter j)) :=
  (one_or_several h).imp id fun h₂ =>
    ⟨h₂.1, fun i j hij =>
      ⟨(WhereWhenWhat.decay_complete_iff g e test _).1 (h.1.whole i),
        (WhereWhenWhat.decay_complete_iff g e test _).1 (h.1.whole j), h₂.2 i j hij⟩⟩

/-- K6 (C4). WWW c1 states over the corrected c5 and c3 with no outside datum: the density is
the Geometry's reading of each history's own external block, and the share's place is the
whole's place. ONE-SUPPORT is `hOne`. Any measure ν of the calculation. -/
example (G : Geometry n) {K Fr : Type} [Fintype K] (ν : Measure (Place n))
    (z : History G.Block Fr) (zs : K → History G.Block Fr) (f : Fr) (c : K → ℝ≥0)
    (hOne : ∀ k p, G.density (zs k none f) p = (c k : ℝ) * G.density (z none f) p)
    (hMeas : Measurable (G.density (z none f))) (hPos : ∀ p, 0 ≤ G.density (z none f) p)
    (hFin : Integrable (G.density (z none f)) ν)
    (hTotal : 0 < ∫ p, G.density (z none f) p ∂ν)
    (hMom : Integrable (fun p => ‖p‖ * G.density (z none f) p) ν) :
    ∀ k, 0 < c k → G.place ν (zs k none f) = G.place ν (z none f) :=
  (share_centre_eq_whole_centre ν (G.density (z none f)) hMeas hPos hFin hTotal hMom c
    (fun k => G.density (zs k none f)) hOne).1

/-- K7 (C2, C4). WWW c2 states over the corrected c5 for every space a whose values are an
inner-product space over the profile's scalars (`hV`): the profiles are the Geometry's readings of
the two wholes' external blocks, and the overlap's M³ factor is their own pairing. FACTOR's measure
clause is `hFactor`. `hV` is the one remaining mismatch (K12, K13): whether a whole's profile on
M³ is real or complex is the overlap's data (gww a3), left open as `extScalar`, not a
definition's. -/
example (G : Geometry n) (a : G.A) [hV : InnerProductSpace G.extScalar (G.values a)]
    (t : ℝ) (x₀ : Event n) (hFactor : ∀ p, (G.form a (t, p)).μ = (G.form a x₀).μ)
    (ν : Measure (Place n)) [SigmaFinite ν] (eA eB : G.Ext)
    (hA2 : MemLp (G.profile eA) 2 ν) (hB2 : MemLp (G.profile eB) 2 ν)
    (uA uB : Lp (G.values a) 2 (G.form a x₀).μ) (A B : Place n × G.carrier a → G.values a)
    (hA : ∀ z, A z = hA2.toLp (G.profile eA) z.1 • uA z.2)
    (hB : ∀ z, B z = hB2.toLp (G.profile eB) z.1 • uB z.2) :
    (∫ z, inner G.extScalar (A z) (B z) ∂ν.prod (G.form a x₀).μ) =
      (∫ p, conj (G.profile eA p) * G.profile eB p ∂ν) *
        ∫ y, inner G.extScalar (uA y) (uB y) ∂(G.form a x₀).μ := by
  rw [(overlap_factorizes _ _ uA uB A B hA hB).2]
  congr 1
  refine integral_congr_ae ?_
  filter_upwards [hA2.coeFn_toLp, hB2.coeFn_toLp] with p h1 h2
  rw [h1, h2]

/-- K8 (C2). On every space, WWW c2 states at the space's own scalars: K_S at ℂ with V = ℂ, the
six others at ℝ (the approved line with the profile's scalars those of space s). -/
example (G : Geometry n) (a : G.A) (ν : Measure (Place n)) [SigmaFinite ν] (x₀ : Event n)
    (ψA ψB : Lp (G.scalar a) 2 ν) (uA uB : Lp (G.values a) 2 (G.form a x₀).μ)
    (A B : Place n × G.carrier a → G.values a)
    (hA : ∀ z, A z = ψA z.1 • uA z.2) (hB : ∀ z, B z = ψB z.1 • uB z.2) :
    (∫ z, inner (G.scalar a) (A z) (B z) ∂ν.prod (G.form a x₀).μ) =
      (∫ p, conj (ψA p) * ψB p ∂ν) * ∫ y, inner (G.scalar a) (uA y) (uB y) ∂(G.form a x₀).μ :=
  (overlap_factorizes ψA ψB uA uB A B hA hB).2

/-- K9 (C4). GEO-X-11's restriction states over the corrected c5 with the whole's place taken
from the history's own external block (P(T) = (T, place)); frames are moments on A's clock.
Typing only. -/
example (G : Geometry n) (a : G.A) (ν : ℝ → Measure (Place n)) (z : History G.Block ℝ)
    (ρ : Event n → G.carrier a → G.values a) (τ : ℝ → ℝ)
    (s : ℝ → (G.carrier a → G.values a) × (G.carrier a → G.values a)) : Prop :=
  ∀ T, ρ (T, G.place (ν T) (z none T)) =
      (show (G.carrier a → G.values a) × (G.carrier a → G.values a) from z (some a) T).1 ∧
    (show (G.carrier a → G.values a) × (G.carrier a → G.values a) from z (some a) T) = s (τ T)

/-- K10 (C4, queue P1). The reading map R_W(T): the whole's readings on M³ + M¹ (the clock rate
and rulers at its place, its place, its profile) beside each internal reading. Typing only. -/
example (G : Geometry n) (ν : ℝ → Measure (Place n)) (z : History G.Block ℝ)
    (R : (a : G.A) → (G.carrier a → G.values a) → ℝ) (D : Set ℝ) :
    Set ((ℂ × LinearMap.BilinForm ℝ (Place n) × Place n × (Place n → G.extScalar)) × (G.A → ℝ)) :=
  (fun T => ((G.clockRate (T, G.place (ν T) (z none T)), G.rulers (T, G.place (ν T) (z none T)),
      G.place (ν T) (z none T), G.profile (z none T)),
    fun a => R a (show (G.carrier a → G.values a) × (G.carrier a → G.values a)
      from z (some a) T).1)) '' D

/-- K12 (C2). With real profiles on M³ (`extScalar := ℝ`), K7's hypothesis `hV` is met on every
space of the approved line: each V_s is a real inner-product space. -/
example (form : (s : Space) → Event 3 → InternalForm (scalar7 s) (carrier7 s) (values7 s))
    (Ext : Type) [AddCommMonoid Ext] (profile : Ext → Place 3 → ℝ) (density : Ext → Place 3 → ℝ)
    (C : ℝ) (hC : 0 < C) (f : Event 3 → ℂ) (h : Event 3 → LinearMap.BilinForm ℝ (Place 3))
    (hh : ∀ x u w, h x u w = h x w u) (s : Space) :
    @InnerProductSpace (approvedLine form Ext ℝ profile density C hC f h hh).extScalar
      ((approvedLine form Ext ℝ profile density C hC f h hh).values s)
      (approvedLine form Ext ℝ profile density C hC f h hh).instExtRC
      ((approvedLine form Ext ℝ profile density C hC f h hh).instNorm s).toSeminormedAddCommGroup :=
  InnerProductSpace.rclikeToReal (scalar7 s) (values7 s)

/-- K13 (C2). With complex profiles on M³ (`extScalar := ℂ`), `hV` is met on K_S (V_S = ℂ).
On the six other spaces V_s is real and a complex profile times a real wave lies in V_s ⊗ ℂ:
the remaining mismatch, which is the overlap's data (gww a3), not a definition's. -/
example (form : (s : Space) → Event 3 → InternalForm (scalar7 s) (carrier7 s) (values7 s))
    (Ext : Type) [AddCommMonoid Ext] (profile : Ext → Place 3 → ℂ) (density : Ext → Place 3 → ℝ)
    (C : ℝ) (hC : 0 < C) (f : Event 3 → ℂ) (h : Event 3 → LinearMap.BilinForm ℝ (Place 3))
    (hh : ∀ x u w, h x u w = h x w u) :
    @InnerProductSpace (approvedLine form Ext ℂ profile density C hC f h hh).extScalar
      ((approvedLine form Ext ℂ profile density C hC f h hh).values .spin)
      (approvedLine form Ext ℂ profile density C hC f h hh).instExtRC
      ((approvedLine form Ext ℂ profile density C hC f h hh).instNorm .spin).toSeminormedAddCommGroup :=
  (inferInstance : InnerProductSpace ℂ ℂ)

/-- K11. The empty cell is admitted by every Form over every event (the photon's seven cells). -/
example (G : Geometry n) (a : G.A) (x : Event n) :
    (0 : G.carrier a → G.values a) ∈ (G.form a x).admitted :=
  Submodule.zero_mem _

/-- Check 6 of the freeze, kept. For the seven, c5's blocks are indexed by `Decay.Block` itself
(`Option Space`). -/
example (form : (s : Space) → Event 3 → InternalForm (scalar7 s) (carrier7 s) (values7 s))
    (Ext : Type) [AddCommMonoid Ext] (extScalar : Type) [RCLike extScalar]
    (profile : Ext → Place 3 → extScalar) (density : Ext → Place 3 → ℝ)
    (C : ℝ) (hC : 0 < C) (f : Event 3 → ℂ)
    (h : Event 3 → LinearMap.BilinForm ℝ (Place 3)) (hh : ∀ x u w, h x u w = h x w u) :
    Option (approvedLine form Ext extScalar profile density C hC f h hh).A =
      CollapseFromObservation.Decay.Block := rfl

end Checks

end FreezeGeoDefs

#print axioms FreezeGeoDefs.InternalForm
#print axioms FreezeGeoDefs.QuadraticForm
#print axioms FreezeGeoDefs.intervalForm
#print axioms FreezeGeoDefs.circleForm
#print axioms FreezeGeoDefs.sphereForm
#print axioms FreezeGeoDefs.Geometry
#print axioms FreezeGeoDefs.Geometry.Quadratic
#print axioms FreezeGeoDefs.Geometry.ClockOnPlatform
#print axioms FreezeGeoDefs.Geometry.place
#print axioms FreezeGeoDefs.approvedLine
#print axioms FreezeGeoDefs.selectionsOnFile
#print axioms FreezeGeoDefs.WhereWhenWhat.Whole
#print axioms FreezeGeoDefs.WhereWhenWhat.Between
#print axioms FreezeGeoDefs.WhereWhenWhat.decay_complete_iff
#print axioms FreezeGeoDefs.WhereWhenWhat.decayEquiv
