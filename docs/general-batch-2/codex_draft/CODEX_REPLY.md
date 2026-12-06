**All seven frozen cards are proved.** **This edition carries the corrections of CHECK-DRAFT-GENERAL-BATCH-2 (D1 to D10).** Lean checked all 37 theorem and lemma declarations. There are zero `sorry`, GAP, or STOP entries. The corrected file compiles in the `patterns` root (under "Last `lake env lean` output"): exit 0, no other diagnostic, and every declaration uses only `propext`, `Classical.choice`, and `Quot.sound`. No statement is weaker. Two statements are stronger: `clock_change_canonical` now states each series clause on its own sum (D4), and `partner_floor_substitutions` adds a third clause that cites `Roster.partner_floors` (D10, with the import of `Patterns.Finite.Roster`). Every other change is in a docstring, in the name of one local variable (`coef`, D5), or in the proof of `clockChange_modal`, which now calls D4's separate clauses. G8: N = 8 card statements (7 cards, c4 in two) and 10 general corollaries; I = 2; W = 6; 11 private steps; S = 0, T = 0. The SPECs said W = 0; each W waits for the author's yes by name (d2). The first draft is [Drafts/GeneralBatch2.lean](LEAN/patterns_codex/Drafts/GeneralBatch2.lean); it was the sole project file added in that run.

I used the built modules in `LEAN\patterns` because the working copy lacked the repaired conservation module. Both checks used that root’s `lake env lean` environment on the draft. No whole-project build was run. The corrected file was compiled the same way, with `lake -d LEAN\patterns env lean`; that root also has `Patterns.Finite.Roster` built.

## Theorems, premises, and notes for conversion

Every theorem named below has status **proved**. DERIVED describes the mathematical conclusion under its stated hypotheses. The physical premises retain their specification labels, or the library's where the specification does not name them (note 7). c1 (iii)'s free solution, read as physics, rests on the variation (IMPORT, SPEC 3.1); no other card uses an IMPORT. "Instance of" marks a substitution; a general consequence of a card is marked "Corollary of … (general; no number)".

1. **COLOUR c1, §§2.3 and 3.3.** `colour_wave_cone` proves that the wave readings fill the closed cone. `deriv_twist`, `direction_nonneg`, `direction_empty`, `split_readings`, and `slice_laws` establish the integral identities, boundary equality, and zero-wave criterion. Their inputs are positive \(M,\nu\), \(C^1\) displacement, continuous velocity, and the two twisted returns, with the selected Form **UNTRACED** under CC-P01/P02. `wave_smooth`, `line_square_mean`, `pair_direction_readings`, and `realize` construct a smooth free wave for every cone point. The `free` clause is the stationary equation of the selected action; reading it as how a colour wave evolves rests on the Form (CC-P01, CC-P02, **UNTRACED**) and the variation as physics (**IMPORT**, SPEC 3.1). E and J carry their names by DEF C-1. The quadrature is direct: squaring a half-integer harmonic produces the nonzero integer frequency \(2b+1\), whose integral over one turn vanishes. `colour_wave_two_occupied_iff`, a corollary of `colour_wave_cone` (general; no number), resolves the meaning of “two-line”: the prescribed pair supports every cone point, and both coefficients are occupied exactly when \(\nu|j|<e\). `colour_wave_inside` and `colour_wave_outside` prove the two specified exact tests.

2. **COLOUR c3, §§2.6 and 3.6.** `directional_unit` constructs a unit vector on any compatible finite support. `lines_from_directional_counts` applies the reverse direction of `colour_fibre`, and `lines_free_at_reading` realizes every requested count above the minimum. The inputs are positive \(M,\nu\), nonnegative directional energies, and counts that vanish exactly in empty directions. The physical Form is **UNTRACED** under CC-P01/P02. `zero_energy_no_lines`, `zero_wave_no_lines`, and `line_count_iff` give the exact correction at the origin: only \((e,j,k)=(0,0,0)\) occurs there. At positive energy the attainable counts are all \(k\ge1\) on the boundary and all \(k\ge2\) in the interior. In `three_harmonics_at_reading` and `k_harmonics_at_reading` the first clause is the instance of `lines_free_at_reading` at \(M=1\), \(\nu=2\), \(e=1/2\), \(j=1/4\) (a boundary point), \(k=3\) (resp. every \(k>0\)). The other clauses are the library's `three_harmonics` (`k_harmonics`, `k_line_wave`), cited: an existence statement gives no particular coefficients, so they are witnesses of the fibre, not substitutions.

3. **COLOUR c4, §§2.10 and 3.10.** `colour_forward_rows` takes positive \(a,\nu,M,A\), any registered half-integer \(h\), and a coefficient of modulus \(A\). It evaluates \(2\pi a\), \(\nu|h|\), and \(M\nu^2 h^2 A^2\). Taking logarithms gives the exact rows \((1,0,0),(0,1,0),(0,2,1)\) in column order \((a,\nu,M)\). Lean checks both registers and every off-block zero. `colour_wave_scale_invariance` proves the common positive rescaling of \(a,v\) and the compensation \(w\mapsto\sigma w,\ M\mapsto M/\sigma^2\) for every real \(\sigma\ne0\). Both results are **DERIVED** on the selected Form, **UNTRACED** under CC-P01/P02.

4. **COLOUR c5, §3.11, and its charge-space instance.** `clock_change_canonical` takes nonnegative frequencies, fixed canonical amplitudes, and \(f>0\). Multiplying every frequency by \(f\) multiplies total energy by \(f\) and preserves both action sums, for every finite sum and, for a series, each clause on its own convergent sum (the energy clause needs only the energy sum). It is an instance of `object-geometry` c1 (ii) `modal_totals_kept` at \(b'=b\), \(c=f>0\), for \(q=\omega\) (\(c=f\)) and \(q=m,1\) (\(c=1\)); that card is not yet drafted, so the proof is here until it is. `clock_registration_finite` (colour) and `clockChange_modal` (electric, `space-charge` c1) are instances of `object-geometry` c1 (ii), through `clock_change_canonical` until that card is drafted. `clock_registration_finite` proves this on the colour coefficients and also preserves the CC-P05 trial normalization (a preparation's normalization, not a unit: SPEC a2). `clockChange_modal` constructs the registered electric `ModalState` and proves the modewise momentum, energy, and circulation formulas and the total charge formula. The algebra is **DERIVED**. The selected Forms, CC-P05’s physical interpretation, and the physical clock identifications DT-5/CU-E1 are **UNTRACED**. The electric charge reading uses DEF Q-1.

5. **BSMNEW c1, §3.5.** `Patterns.Finite.Modal.modal_spectrum_realizable` proves that, for a finite nonempty set of modes with \(\mu>0\) and positive frequencies, a prescribed signed circulation list is realized at exactly the energies \(E\ge\sum_n\omega_n|J_n|\). Any surplus can be assigned to a member of the set. It also proves that every finite list of integer signatures omits an even-total signature. `modal_floor_circular`, a corollary of `modal_spectrum_realizable` (general; no number), realizes equality with circular modes, including zero data. `signature_energy_ray`, also a corollary of it (general; no number), factors the floor after the specified substitution, and `partner_floor_substitutions` checks \(11E_*\) and \(3E_*\) exactly. Its third clause cites `Roster.partner_floors`' first and fifth clauses (`cost` = 11, 3) as its instances, the floor being \(E_*\cdot\)`cost r`, \(E_*=\omega_1 J_*\). The electric Form is **UNTRACED**. AS-P11 is **UNTRACED** for the physical identification of the integer signatures. The energy and parity results are **DERIVED**.

6. **BARYON C1, §3.3.** `history_total_kept_iff` proves that keeping a total on every finite history is equivalent to keeping it on each kind of single step. `history_total_kept` applies phase invariance on a free step and A3 item 5, an **AXIOM** in the specification, on an occurring step with `Conserved q`. `history_one_roll` and `history_mixed_control` are corollaries of `history_total_kept_iff` (general; no number). `history_one_roll` uses `RollsOccurAt` at the input that collapses and obtains both the endpoint equality and the face condition. `history_mixed_control` proves why conserved membership matters: under its mixed-input and whole-output hypotheses, the indicated face share changes and cannot belong to `Conserved`. The conclusions are **DERIVED**. The per-roll formal reading, the physical free-phase Form, the per-input roll premise, and ATTR-READ where a physical attribute is identified with the sum \(\sum_i q_i|b_i|^2\) retain their **UNTRACED** labels. The free step is every phase map: it contains GEO-X-20's free evolution and the library's centre-shift reading of the same map (AlwaysCollapse, **UNTRACED** as a general law). `history_one_roll` and `history_mixed_control` also use HAPPENS, WHOLE-OPTIONS and SUPPORT (**UNTRACED** as formalizations). Each conserved reading is read by one named observer (A3.2); with q the amount of energy the history form is A3.1's, with q a momentum component A3.4's; nothing about how the Collapse works is used.

7. **FCE X-1, §3.1.** `emission_outcome_admitted` proves that an option has positive filtered odds exactly when it has positive input odds and every participating space passes. A rejected option has zero odds, and a positive action on a positive-odds option is at least \(s\). `emission_filtered_odds`, a corollary of `OddsJoin.filtered_odds` (general; no number), obtains the normalization from the library’s `filtered_odds` theorem with its named chance and region-action hypotheses. `emission_two_options` checks the exact probabilities \(1,0\) for actions \(s,s/2\), for every positive \(s\) and every pair of positive input odds. The conclusions are **DERIVED**. FILTER-ODDS, REGION-ACTION, the volume identification, and the three chance premises retain their **UNTRACED** labels. The trip-route clause uses the standing-wave **AXIOM** and its **OBSERVED** ANCHOR-EXT input as the library labels them: TripsWholeTurn labels TRIP-PHASE, ROUTE-TURN and EXIST-READING AXIOM (the standing-wave axiom, msg_1047) and ANCHOR-EXT OBSERVED, provisional. An option whose emitted whole has no internal wave passes by the definition of g; what makes its amount whole is not stated here (SPEC n5).

## Complete file

```lean
import Patterns.Analysis.Electric
import Patterns.Finite.Algebra
import Patterns.Finite.Roster
import Patterns.Analysis.Variation
import Pilot.R.Algebra
import Pilot.P.Constants
import Quarks.Up.Colour
import CollapseFromObservation.ConservationAxiom
import CollapseFromObservation.TotalsKept
import CollapseFromObservation.OddsJoin
import CollapseFromObservation.Admission
import CollapseFromObservation.TripsWholeTurn

/-!
# Seven frozen cards, General Batch 2

Inputs are the modal data and relations in COLOUR c1/c3/c4/c5, BSMNEW c1,
BARYON C1 and FCE X-1. DERIVED denotes the mathematical implication on
the named inputs. CC-P01/P02 and the electric modal Form are selected
(UNTRACED). A3 item 5 and the standing-wave axiom keep their SPEC labels.
All constants and test values are exact. Cases below the general statements
are executable tests.
-/

noncomputable section
open scoped BigOperators

/-! ## space-colour -/

/-! The colour inputs are C¹/continuous twisted Cauchy data, or their specified
modal families. The wave card outputs integral readings and all-time realizations.
The fibre card counts occupied directed indices. The register and clock cards use
the logarithms of the three forward observations and the canonical amplitudes. -/

section
open Real
open scoped ContDiff
open Quarks.Up.Colour

namespace WaveCone

/-- Normalized angle integral on one turn of the marked loop. -/
def mean (f : ℝ → ℝ) : ℝ := (1 / (2 * π)) * ∫ x in (0:ℝ)..(2 * π), f x

def energy (M ν : ℝ) (w p : ℝ → ℝ) : ℝ :=
  M / 2 * mean (fun x => p x ^ 2 + ν ^ 2 * deriv w x ^ 2)

def reading (M : ℝ) (w p : ℝ → ℝ) : ℝ :=
  -M * mean (fun x => p x * deriv w x)

def direction (M : ℝ) (f : ℝ → ℝ) : ℝ := M / 4 * mean (fun x => f x ^ 2)

abbrev plus (M ν : ℝ) (w p : ℝ → ℝ) : ℝ :=
  direction M (fun x => p x - ν * deriv w x)

abbrev minus (M ν : ℝ) (w p : ℝ → ℝ) : ℝ :=
  direction M (fun x => p x + ν * deriv w x)

/-- DERIVED by differentiation of the given antiperiodic return `h`. -/
private lemma deriv_twist {w : ℝ → ℝ} {P : ℝ} (h : Function.Antiperiodic w P) :
    Function.Antiperiodic (deriv w) P := by
  intro x
  rw [← deriv_comp_add_const w P x, h.funext, deriv.neg]

/-- DERIVED from `hM` and nonnegativity of the squared integrand. -/
private lemma direction_nonneg (M : ℝ) (hM : 0 < M) (f : ℝ → ℝ) : 0 ≤ direction M f := by
  unfold direction mean
  have hI := intervalIntegral.integral_nonneg (μ := MeasureTheory.volume)
    (show (0:ℝ) ≤ 2 * π by positivity) (f := fun x => f x ^ 2) (fun x _ => sq_nonneg _)
  positivity

/-- DERIVED for positive `hM`, continuous `hc` and twisted return `ht` (CC-P01). -/
private lemma direction_empty {M : ℝ} (hM : 0 < M) {f : ℝ → ℝ}
    (hc : Continuous f) (ht : Function.Antiperiodic f (2 * π)) :
    direction M f = 0 ↔ ∀ x, f x = 0 := by
  constructor
  · intro h
    have hP : 0 < 2 * π := by positivity
    have hI : ∫ x in (0:ℝ)..(2 * π), f x ^ 2 = 0 := by
      unfold direction mean at h
      exact (mul_eq_zero.mp ((mul_eq_zero.mp h).resolve_left (by positivity))).resolve_left
        (by positivity)
    have hz := Patterns.Analysis.Variation.eq_zero_of_integral_eq_zero (hc.pow 2) hP
      (fun x _ => sq_nonneg _) hI
    intro x
    obtain ⟨hy, n, hxn⟩ := (toIcoMod_eq_iff hP).mp (rfl : toIcoMod hP 0 x = _)
    rw [hxn, ht.add_zsmul_eq n, show f (toIcoMod hP 0 x) = 0 by
      apply pow_eq_zero_iff two_ne_zero |>.mp
      exact hz _ ⟨hy.1, by simpa using hy.2.le⟩, smul_zero]
  · intro h
    simp [direction, mean, h]

/-- DERIVED by integral linearity on the continuous data `hs`, `hp`. -/
private lemma split_readings (M ν : ℝ) {w p : ℝ → ℝ} (hs : Continuous (deriv w)) (hp : Continuous p) :
    energy M ν w p = plus M ν w p + minus M ν w p ∧
    ν * reading M w p = plus M ν w p - minus M ν w p := by
  have ip := ((hp.sub ((continuous_const (y := ν)).mul hs)).pow 2).intervalIntegrable
    (μ := MeasureTheory.volume) 0 (2 * π)
  have im := ((hp.add ((continuous_const (y := ν)).mul hs)).pow 2).intervalIntegrable
    (μ := MeasureTheory.volume) 0 (2 * π)
  change IntervalIntegrable (fun x => (p x - ν * deriv w x) ^ 2) MeasureTheory.volume 0 (2 * π) at ip
  change IntervalIntegrable (fun x => (p x + ν * deriv w x) ^ 2) MeasureTheory.volume 0 (2 * π) at im
  have hs₁ : (∫ x in (0:ℝ)..(2 * π), (p x - ν * deriv w x)^2) +
      (∫ x in (0:ℝ)..(2 * π), (p x + ν * deriv w x)^2) =
      2 * ∫ x in (0:ℝ)..(2 * π), (p x ^ 2 + ν ^ 2 * deriv w x ^ 2) := by
    rw [← intervalIntegral.integral_add ip im, ← intervalIntegral.integral_const_mul]
    congr 1; funext x; ring
  have hs₂ : (∫ x in (0:ℝ)..(2 * π), (p x - ν * deriv w x)^2) -
      (∫ x in (0:ℝ)..(2 * π), (p x + ν * deriv w x)^2) =
      (-4 * ν) * ∫ x in (0:ℝ)..(2 * π), p x * deriv w x := by
    rw [← intervalIntegral.integral_sub ip im, ← intervalIntegral.integral_const_mul]
    congr 1; funext x; ring
  unfold plus minus direction energy reading mean
  exact ⟨by linear_combination (-(M / 4) * (1 / (2 * π))) * hs₁,
    by linear_combination (-(M / 4) * (1 / (2 * π))) * hs₂⟩

/-- The integral conclusions for a single Cauchy slice. -/
structure SliceLaws (M ν : ℝ) (w p : ℝ → ℝ) : Prop where
  total : energy M ν w p = plus M ν w p + minus M ν w p
  signed : ν * reading M w p = plus M ν w p - minus M ν w p
  plus_nonneg : 0 ≤ plus M ν w p
  minus_nonneg : 0 ≤ minus M ν w p
  bound : ν * |reading M w p| ≤ energy M ν w p
  boundary : ν * |reading M w p| = energy M ν w p ↔ plus M ν w p = 0 ∨ minus M ν w p = 0
  plus_empty : plus M ν w p = 0 ↔ ∀ x, p x = ν * deriv w x
  minus_empty : minus M ν w p = 0 ↔ ∀ x, p x = -ν * deriv w x
  origin : energy M ν w p = 0 ↔ w = 0 ∧ p = 0

/-- DERIVED on CC-P01/P02 (UNTRACED): `hM,hν` positive, `hw,hp` regular, `hwT,hpT` twisted. -/
private theorem slice_laws (M ν : ℝ) (hM : 0 < M) (hν : 0 < ν) (w p : ℝ → ℝ)
    (hw : ContDiff ℝ 1 w) (hp : Continuous p)
    (hwT : Function.Antiperiodic w (2 * π)) (hpT : Function.Antiperiodic p (2 * π)) :
    SliceLaws M ν w p := by
  obtain ⟨hE, hJ⟩ := split_readings M ν hw.continuous_deriv_one hp
  have hP := direction_nonneg M hM (fun x => p x - ν * deriv w x)
  have hN := direction_nonneg M hM (fun x => p x + ν * deriv w x)
  change 0 ≤ plus M ν w p at hP
  change 0 ≤ minus M ν w p at hN
  have hS := Patterns.Finite.Algebra.colour_cone ν (energy M ν w p) (reading M w p) hν
  have hb := hS.mp ⟨_, _, hP, hN, hE.symm, hJ.symm⟩
  have hbound : ν * |reading M w p| = energy M ν w p ↔ plus M ν w p = 0 ∨ minus M ν w p = 0 := by
    have habs : ν * |reading M w p| = |ν * reading M w p| := by rw [abs_mul, abs_of_pos hν]
    rw [habs, hJ, hE]
    rcases le_total (minus M ν w p) (plus M ν w p) with h | h
    · rw [abs_of_nonneg (sub_nonneg.mpr h)]
      constructor
      · intro he; exact Or.inr (by linarith)
      · rintro (he | he) <;> linarith
    · rw [abs_of_nonpos (sub_nonpos.mpr h)]
      constructor
      · intro he; exact Or.inl (by linarith)
      · rintro (he | he) <;> linarith
  have hd := deriv_twist hwT
  have hct := hw.continuous_deriv_one
  have hpos : plus M ν w p = 0 ↔ ∀ x, p x = ν * deriv w x := by
    rw [plus, direction_empty (f := fun x => p x - ν * deriv w x) hM (hp.sub (continuous_const.mul hct)) (fun x => by
      dsimp; rw [hpT x, hd x]; ring)]
    simp_rw [sub_eq_zero]
  have hneg : minus M ν w p = 0 ↔ ∀ x, p x = -ν * deriv w x := by
    rw [minus, direction_empty (f := fun x => p x + ν * deriv w x) hM (hp.add (continuous_const.mul hct)) (fun x => by
      dsimp; rw [hpT x, hd x]; ring)]
    constructor <;> intro h x <;> specialize h x <;> linarith
  refine ⟨hE, hJ, hP, hN, hb, hbound, hpos, hneg, ?_⟩
  constructor
  · intro hz
    have h₁ := hpos.mp (by linarith)
    have h₂ := hneg.mp (by linarith)
    have hd0 : ∀ x, deriv w x = 0 := by
      intro x
      have hprod : ν * deriv w x = 0 := by linarith [h₁ x, h₂ x]
      exact (mul_eq_zero.mp hprod).resolve_left hν.ne'
    have hconst := is_const_of_deriv_eq_zero (hw.differentiable one_ne_zero) hd0
    have hw0 : w 0 = 0 := by linarith [hconst (2 * π) 0, hwT.eq]
    exact ⟨funext (fun x => (hconst x 0).trans hw0),
      funext (fun x => by change p x = 0; simpa only [hd0 x, mul_zero] using h₁ x)⟩
  · rintro ⟨rfl, rfl⟩
    simp [energy, mean]

abbrev pairBands : Finset ℤ := {0, -1}

abbrev pairWave (ν : ℝ) (a : ℤ → ℂ) := wave ν pairBands a

abbrev pairVelocity (ν : ℝ) (a : ℤ → ℂ) := vel ν pairBands a

/-- A smooth free wave on the two lowest directed bands, with prescribed quadratures
on every time slice. A coefficient can vanish at either band. -/
structure Realization (M ν E J : ℝ) (a : ℤ → ℂ) : Prop where
  support : ∀ b, b ∉ pairBands → a b = 0
  smooth : ContDiff ℝ ∞ (Function.uncurry (pairWave ν a))
  twist : ∀ t, Function.Antiperiodic (pairWave ν a t) (2 * π) ∧
    Function.Antiperiodic (pairVelocity ν a t) (2 * π)
  velocity : ∀ t x, HasDerivAt (fun s => pairWave ν a s x) (pairVelocity ν a t x) t
  free : ∀ t x, deriv (fun s => pairVelocity ν a s x) t =
    ν ^ 2 * deriv (deriv (pairWave ν a t)) x
  readings : ∀ t, energy M ν (pairWave ν a t) (pairVelocity ν a t) = E ∧
    reading M (pairWave ν a t) (pairVelocity ν a t) = J ∧
    plus M ν (pairWave ν a t) (pairVelocity ν a t) = (E + ν * J) / 2 ∧
    minus M ν (pairWave ν a t) (pairVelocity ν a t) = (E - ν * J) / 2

/-- DERIVED for every finite modal sum on the selected Form (UNTRACED). -/
private lemma wave_smooth (ν : ℝ) (S : Finset ℤ) (a : ℤ → ℂ) :
    ContDiff ℝ ∞ (Function.uncurry (wave ν S a)) := by
  have hr : ContDiff ℝ ∞ Complex.re := Complex.reCLM.contDiff
  have hi : ContDiff ℝ ∞ Complex.ofReal := Complex.ofRealCLM.contDiff
  unfold Function.uncurry wave loopFn dsum evolve
  fun_prop

open Quarks.Core.Types.Colour

private def phase (b : ℤ) (x : ℝ) : ℂ :=
  Complex.exp (((band b * x : ℝ) : ℂ) * Complex.I)

/-- DERIVED one-line angle quadrature. Squaring the half-integer harmonic leaves a
constant and the integer harmonic `2b+1`, whose integral is zero. -/
private lemma line_square_mean (b : ℤ) (z : ℂ) :
    mean (fun x => (√2 * (z * phase b x).re) ^ 2) = ‖z‖ ^ 2 := by
  let v (x : ℝ) := Complex.exp (((((2*b+1 : ℤ) : ℝ) * x : ℝ) : ℂ) * Complex.I)
  have hdouble (x : ℝ) : phase b x ^ 2 = v x := by
    unfold phase v
    rw [pow_two, ← Complex.exp_add]
    congr 1; unfold band; push_cast; ring
  have hn (x : ℝ) : ‖phase b x‖ = 1 := Complex.norm_exp_ofReal_mul_I _
  have hsq (x : ℝ) : (√2 * (z * phase b x).re) ^ 2 = ‖z‖ ^ 2 + (z ^ 2 * v x).re := by
    rw [← hdouble, ← mul_pow, mul_pow, Real.sq_sqrt (by norm_num),
      pow_two (z * phase b x), Complex.mul_re (z * phase b x) (z * phase b x)]
    have hem := Complex.sq_norm_sub_sq_re (z * phase b x)
    rw [norm_mul, hn, mul_one] at hem
    nlinarith
  have hc : Continuous (fun x => z ^ 2 * v x) := by unfold v; fun_prop
  have hi := hc.intervalIntegrable (μ := MeasureTheory.volume) 0 (2 * π)
  have hz : (∫ x in (0:ℝ)..(2 * π), (z ^ 2 * v x).re) = 0 := by
    change (∫ x in (0:ℝ)..(2 * π), Complex.reCLM (z ^ 2 * v x)) = 0
    rw [Complex.reCLM.intervalIntegral_comp_comm hi, intervalIntegral.integral_const_mul]
    change Complex.reCLM (z ^ 2 * ∫ x in (0:ℝ)..(2 * π), Complex.exp _) = 0
    rw [Lemma.integral_exp_int (2*b+1), ite_eq_right (by omega), mul_zero, map_zero]
  have hre : Continuous (fun x => (z ^ 2 * v x).re) := Complex.continuous_re.comp hc
  unfold mean
  simp_rw [hsq]
  rw [intervalIntegral.integral_add (f := fun _ => ‖z‖ ^ 2) (continuous_const.intervalIntegrable _ _)
    (hre.intervalIntegrable _ _), hz, add_zero,
    intervalIntegral.integral_const]
  simp only [sub_zero, smul_eq_mul]
  field_simp

/-- DERIVED on CC-P01/P02 (UNTRACED). For the two lowest bands, each characteristic isolates one line. Each square is
integrated directly by `line_square_mean`. -/
private lemma pair_direction_readings (M ν : ℝ) (a : ℤ → ℂ) (t : ℝ) :
    plus M ν (pairWave ν a t) (pairVelocity ν a t) = lineE M ν 0 (a 0) ∧
    minus M ν (pairWave ν a t) (pairVelocity ν a t) = lineE M ν (-1) (a (-1)) := by
  have hx : deriv (pairWave ν a t) = slope ν pairBands a t :=
    funext (fun x => (Lemma.wave_hasDerivAt_angle ν pairBands a t x).deriv)
  have hpos (x : ℝ) : loopFn pairBands (plusC ν t a) x =
      √2 * (plusC ν t a 0 * phase 0 x).re := by
    simp [loopFn, dsum, pairBands, plusC, phase]
  have hneg (x : ℝ) : loopFn pairBands (minusC ν t a) x =
      √2 * (minusC ν t a (-1) * phase (-1) x).re := by
    simp [loopFn, dsum, pairBands, minusC, phase]
  constructor
  · unfold plus direction pairVelocity
    simp_rw [hx, Lemma.vel_sub_slope ν pairBands a t, hpos]
    rw [line_square_mean]
    simp only [plusC, le_refl, ite_true, Lemma.norm_dirC]
    unfold lineE lineFreq; rw [mul_pow, sq_abs]; ring
  · unfold minus direction pairVelocity
    simp_rw [hx, Lemma.vel_add_slope ν pairBands a t, hneg]
    rw [line_square_mean]
    simp only [minusC, show ¬ (0 : ℤ) ≤ -1 by decide, ite_false, Lemma.norm_dirC]
    unfold lineE lineFreq; rw [mul_pow, sq_abs]; ring

/-- DERIVED on CC-P01/P02 (UNTRACED) for positive `hM,hν` and cone membership `h`. -/
private theorem realize (M ν : ℝ) (hM : 0 < M) (hν : 0 < ν) (E J : ℝ) (h : ν * |J| ≤ E) :
    ∃ a, Realization M ν E J a := by
  classical
  obtain ⟨c, ec, jc⟩ := Lemma.cone_realized M ν hM hν E J h
  let a (b : ℤ) : ℂ := if b ∈ pairBands then c b else 0
  have ha : ∀ b ∈ pairBands, a b = c b := fun b hb => ite_eq_left hb
  have he : Quarks.Core.Types.Colour.waveE M ν pairBands a = E := by
    rw [← ec]
    apply Finset.sum_congr rfl
    intro b hb; rw [ha b hb]
  have hj : Quarks.Core.Types.Colour.waveJ M ν pairBands a = J := by
    rw [← jc]
    apply Finset.sum_congr rfl
    intro b hb; rw [ha b hb]
  have hx (t : ℝ) : deriv (pairWave ν a t) = slope ν pairBands a t :=
    funext (fun x => (Lemma.wave_hasDerivAt_angle ν pairBands a t x).deriv)
  refine ⟨a, fun b hb => ite_eq_right hb, wave_smooth ν pairBands a,
    (fun t => ⟨fun x => (Lemma.wave_twisted ν pairBands a t x).1,
      fun x => (Lemma.wave_twisted ν pairBands a t x).2.1⟩), Lemma.wave_hasDerivAt_time ν pairBands a, ?_, ?_⟩
  · intro t x
    obtain ⟨ht, hθ⟩ := Lemma.free_equation ν pairBands a t x
    rw [hx t, ht.deriv, hθ.deriv]
  · intro t
    obtain ⟨hp, hm⟩ := pair_direction_readings M ν a t
    have sp : pairBands.filter (fun b => 0 ≤ b) = {0} := by decide
    have sm : pairBands.filter (fun b => ¬ 0 ≤ b) = {-1} := by decide
    obtain ⟨hs, hd⟩ := Lemma.directional_split M ν pairBands a
    rw [he, sp, sm, Finset.sum_singleton, Finset.sum_singleton, ← hp, ← hm] at hs
    rw [hj, sp, sm, Finset.sum_singleton, Finset.sum_singleton, ← hp, ← hm] at hd
    have hcw : Continuous (deriv (pairWave ν a t)) := by
      rw [hx t]
      exact Lemma.loopFn_continuous _ _
    have hcp : Continuous (pairVelocity ν a t) := Lemma.loopFn_continuous _ _
    obtain ⟨sum, diff⟩ := split_readings M ν hcw hcp
    exact ⟨sum.trans hs.symm, mul_left_cancel₀ hν.ne' (diff.trans hd.symm),
      by linarith, by linarith⟩

end WaveCone
open WaveCone

/-- DERIVED on the selected colour Form (CC-P01/P02, UNTRACED). Positive M and ν,
C¹ displacement, continuous velocity and both twisted returns are mathematical
hypotheses. The integral readings give precisely the closed cone, including its tip.
The `free` clause is the stationary equation of the selected action; reading it as how a
colour wave evolves rests on the Form (CC-P01, CC-P02, UNTRACED) and the variation as
physics (IMPORT, SPEC 3.1). E and J carry their names by DEF C-1. -/
theorem colour_wave_cone (M ν : ℝ) (hM : 0 < M) (hν : 0 < ν) :
    (∀ (w p : ℝ → ℝ) (_hw : ContDiff ℝ 1 w) (_hp : Continuous p)
      (_hwT : Function.Antiperiodic w (2 * π)) (_hpT : Function.Antiperiodic p (2 * π)),
      SliceLaws M ν w p) ∧
    (∀ (E J : ℝ) (_cone : ν * |J| ≤ E), ∃ a, Realization M ν E J a) :=
  ⟨WaveCone.slice_laws M ν hM hν, WaveCone.realize M ν hM hν⟩

/-- Corollary of `colour_wave_cone` (general; no number). The realizing pair occupies both directed
indices exactly in the strict interior (DERIVED for positive `hM,hν` on the selected Form). -/
theorem colour_wave_two_occupied_iff (M ν e j : ℝ) (hM : 0 < M) (hν : 0 < ν) :
    (∃ a, Realization M ν e j a ∧ a 0 ≠ 0 ∧ a (-1) ≠ 0) ↔ ν * |j| < e := by
  have occupied (a : ℤ → ℂ) (ha : Realization M ν e j a) :
      (a 0 ≠ 0 ∧ a (-1) ≠ 0) ↔ ν * |j| < e := by
    obtain ⟨_, _, hp, hm⟩ := ha.readings 0
    obtain ⟨ep, em⟩ := WaveCone.pair_direction_readings M ν a 0
    rw [ep] at hp
    rw [em] at hm
    have hline (b : ℤ) (hb : Quarks.Core.Types.Colour.band b ≠ 0) :
        a b ≠ 0 ↔ 0 < Quarks.Core.Types.Colour.lineE M ν b (a b) := by
      unfold Quarks.Core.Types.Colour.lineE
      rw [mul_pos_iff_of_pos_left (mul_pos hM (sq_pos_of_ne_zero (mul_ne_zero hν.ne' hb))),
        sq_pos_iff, norm_ne_zero_iff]
    rw [hline 0 (by norm_num [Quarks.Core.Types.Colour.band]),
      hline (-1) (by norm_num [Quarks.Core.Types.Colour.band]), hp, hm]
    have habs : ν * |j| = |ν*j| := by rw [abs_mul, abs_of_pos hν]
    rw [habs, abs_lt]
    constructor <;> rintro ⟨hl, hr⟩ <;> constructor <;> linarith
  constructor
  · rintro ⟨a, ha, hb⟩
    exact (occupied a ha).mp hb
  · intro h
    obtain ⟨a, ha⟩ := (colour_wave_cone M ν hM hν).2 e j h.le
    exact ⟨a, ha, (occupied a ha).mpr h⟩

/-- Instance of `colour_wave_cone`. DERIVED. Exact mathematical test values M=1, ν=2,
E=1 and J=1/4 give E₊=3/4 and E₋=1/4 at every time. -/
theorem colour_wave_inside :
    ∃ a : ℤ → ℂ, Realization 1 2 1 (1/4) a ∧
      ∀ t, plus 1 2 (pairWave 2 a t) (pairVelocity 2 a t) = 3/4 ∧
        minus 1 2 (pairWave 2 a t) (pairVelocity 2 a t) = 1/4 := by
  obtain ⟨a, ha⟩ := (colour_wave_cone 1 2 (by norm_num) (by norm_num)).2 1 (1/4) (by norm_num)
  refine ⟨a, ha, fun t => ?_⟩
  convert (ha.readings t).2.2 using 1 <;> norm_num

/-- Instance of `colour_wave_cone`. DERIVED. Exact mathematical test values M=1, ν=2,
E=1 and J=3/4 violate the bound for every admissible Cauchy slice. -/
theorem colour_wave_outside (w p : ℝ → ℝ) (hw : ContDiff ℝ 1 w) (hp : Continuous p)
    (hwT : Function.Antiperiodic w (2 * π)) (hpT : Function.Antiperiodic p (2 * π)) :
    ¬ (energy 1 2 w p = 1 ∧ reading 1 w p = 3/4) := by
  rintro ⟨he, hj⟩
  have h := ((colour_wave_cone 1 2 (by norm_num) (by norm_num)).1 w p hw hp hwT hpT).bound
  rw [he, hj] at h
  norm_num at h

end

namespace Patterns.Analysis.Colour

/-- Exactly `k` directed half-integer harmonics carry a nonzero coefficient. -/
def HasOccupiedLines {ν M : ℝ} (x : FEModes ν M) (k : ℕ) : Prop :=
  ∃ S : Finset ℤ, S.card = k ∧ ∀ b, x.a b ≠ 0 ↔ b ∈ S

/-- DERIVED from nonnegative energy `hu`, its empty-support test `hu0`, and direction membership `hd,hS`.
Uniform unit vector for one direction. At zero energy a singleton supplies the unit
vector required by the fibre and its energy multiplier vanishes. -/
private theorem directional_unit {u : ℝ} (hu : 0 ≤ u) (S : Finset ℤ)
    (hu0 : u = 0 ↔ S = ∅) (D : ℤ → Prop) (d : ℤ) (hd : D d) (hS : ∀ i ∈ S, D i) :
    ∃ z : ℤ → ℂ, (∀ i, ¬ D i → z i = 0) ∧ HasSum (fun i => ‖z i‖ ^ 2) 1 ∧
      ∀ i, (Real.sqrt u : ℂ) * z i ≠ 0 ↔ i ∈ S := by
  classical
  let T : Finset ℤ := if u = 0 then {d} else S
  have hc : 0 < (T.card : ℝ) := by
    exact_mod_cast Finset.card_pos.mpr (show T.Nonempty by
      by_cases h : u = 0
      · simp [T, h]
      · simpa [T, h] using Finset.ne_empty_iff_nonempty.mp (mt hu0.mpr h))
  let z (i : ℤ) : ℂ := if i ∈ T then (Real.sqrt (T.card : ℝ)⁻¹ : ℂ) else 0
  have mag (i) : ‖z i‖ ^ 2 = if i ∈ T then (T.card : ℝ)⁻¹ else 0 := by
    by_cases h : i ∈ T <;> simp [z, h, Complex.norm_real, Real.norm_eq_abs, sq_abs]
  refine ⟨z, fun i hi => ?_, ?_, fun i => ?_⟩
  · have ht : i ∉ T := by
      by_cases h : u = 0
      · simpa [T, h] using (show i ≠ d from fun he => hi (he ▸ hd))
      · simpa [T, h] using (show i ∉ S from fun hs => hi (hS i hs))
    simp [z, ht]
  · simp_rw [mag]
    have hs := hasSum_sum_of_ne_finset_zero (L := SummationFilter.unconditional ℤ) (s := T) (f := fun i : ℤ =>
      if i ∈ T then (T.card : ℝ)⁻¹ else 0) (fun i hi => by simp [hi])
    simpa [Finset.sum_ite_mem, nsmul_eq_mul, hc.ne'] using hs
  · by_cases h : u = 0
    · simp [h, hu0.mp h]
    · have hs := Finset.ne_empty_iff_nonempty.mp (mt hu0.mpr h)
      by_cases hi : i ∈ S <;> simp [z, T, h, hi, Real.sqrt_ne_zero hu, hs]

/-- DERIVED on the selected Form (UNTRACED) with positive scales, nonnegative energies,
and compatible counts (`hp0,hm0`). Reverse direction of the complete fibre on two finite intervals of integer indices.
Their lengths are the requested positive and negative directed counts. -/
private theorem lines_from_directional_counts {ν M ep em : ℝ} (hν : 0 < ν) (hM : 0 < M)
    (hp : 0 ≤ ep) (hm : 0 ≤ em) (p q : ℕ)
    (hp0 : ep = 0 ↔ p = 0) (hm0 : em = 0 ↔ q = 0) :
    ∃ x : FEModes ν M, energy x = ep + em ∧ ν * reading x = ep - em ∧
      HasOccupiedLines x (p + q) := by
  classical
  let P := Finset.Ico (0 : ℤ) (p : ℤ)
  let N := Finset.Ico (-(q : ℤ)) 0
  have hP : P.card = p := by simp [P, Int.card_Ico]
  have hN : N.card = q := by simp [N, Int.card_Ico]
  have pos (i : ℤ) (h : i ∈ P) : 0 ≤ i := (Finset.mem_Ico.mp h).1
  have neg (i : ℤ) (h : i ∈ N) : i < 0 := (Finset.mem_Ico.mp h).2
  obtain ⟨zp, hzp, hsp, occP⟩ := directional_unit hp P (by rwa [← Finset.card_eq_zero, hP])
    (fun i => 0 ≤ i) 0 le_rfl pos
  obtain ⟨zm, hzm, hsm, occN⟩ := directional_unit hm N (by rwa [← Finset.card_eq_zero, hN])
    (fun i => i < 0) (-1) (by decide) neg
  let a (i : ℤ) : ℂ := (if 0 ≤ i then (Real.sqrt ep : ℂ) * zp i else (Real.sqrt em : ℂ) * zm i)
    / ((Real.sqrt M * om ν i : ℝ) : ℂ)
  have occupied (i) : a i ≠ 0 ↔ i ∈ P ∪ N := by
    have hd : ((Real.sqrt M * om ν i : ℝ) : ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr
      (mul_pos (Real.sqrt_pos.mpr hM) (om_pos hν i)).ne'
    dsimp only [a]
    rw [div_ne_zero_iff, and_iff_left hd, Finset.mem_union]
    by_cases h : 0 ≤ i
    · rw [ite_eq_left h, occP]; simp [show i ∉ N from fun hN => (neg i hN).not_ge h]
    · rw [ite_eq_right h, occN]; simp [show i ∉ P from fun hP => h (pos i hP)]
  let x : FEModes ν M := ⟨a, summable_of_ne_finset_zero (s := P ∪ N) (fun i hi => by
    simp [not_ne_iff.mp (mt (occupied i).mp hi)])⟩
  have mem : x ∈ directionalAllocations ν M ep em :=
    ⟨hp, hm, zp, zm, fun i h => hzp i (by omega), fun i h => hzm i (by omega), hsp, hsm, fun _ => rfl⟩
  have hscale : ν * ((ep - em) / ν) = ep - em := mul_div_cancel₀ _ hν.ne'
  have fibre := colour_fibre hν hM (ep + em) ((ep - em) / ν)
  rw [hscale, show (ep + em + (ep - em)) / 2 = ep by ring,
    show (ep + em - (ep - em)) / 2 = em by ring] at fibre
  rw [← fibre] at mem
  obtain ⟨hE, hJ⟩ := mem
  refine ⟨x, hE, hJ ▸ hscale, P ∪ N, ?_, occupied⟩
  rw [Finset.card_union_of_disjoint (Finset.disjoint_left.mpr fun i h1 h2 =>
    (neg i h2).not_ge (pos i h1)), hP, hN]

/-- DERIVED on the selected colour Form (CC-P01/P02, UNTRACED physically), for positive inertia coefficient M,
frequency scale and energy, every admissible signed reading has a family of each requested
finite support size: at least one on the boundary and at least two in the interior.
Occupancy counts directed indices `b : ℤ` for the harmonics `b + 1/2`. -/
theorem lines_free_at_reading {ν M e j : ℝ} (hν : 0 < ν) (hM : 0 < M) (he : 0 < e)
    (hadm : ν * |j| ≤ e) (k : ℕ) (hk : (if e = ν * |j| then 1 else 2) ≤ k) :
    ∃ x : FEModes ν M, energy x = e ∧ reading x = j ∧ HasOccupiedLines x k := by
  classical
  let ep := (e + ν * j) / 2
  let em := (e - ν * j) / 2
  have hb : |ν * j| ≤ e := by simpa [abs_mul, abs_of_pos hν] using hadm
  have ep_nonneg : 0 ≤ ep := by dsimp [ep]; linarith [(abs_le.mp hb).1]
  have em_nonneg : 0 ≤ em := by dsimp [em]; linarith [(abs_le.mp hb).2]
  have counts : ∃ p q : ℕ, p + q = k ∧ (ep = 0 ↔ p = 0) ∧ (em = 0 ↔ q = 0) := by
    have hk1 : 1 ≤ k := by split_ifs at hk <;> omega
    by_cases hp : ep = 0
    · have hm : em ≠ 0 := by dsimp [ep] at hp; dsimp [em]; linarith
      exact ⟨0, k, by simp, by simp [hp], by simp [hm, Nat.ne_of_gt hk1]⟩
    by_cases hm : em = 0
    · exact ⟨k, 0, by simp, by simp [hp, Nat.ne_of_gt hk1], by simp [hm]⟩
    have interior : e ≠ ν * |j| := by
      intro hh
      rw [← abs_of_pos hν, ← abs_mul] at hh
      rcases le_or_gt 0 (ν * j) with hj | hj
      · apply hm; dsimp [em]; rw [abs_of_nonneg hj] at hh; linarith
      · apply hp; dsimp [ep]; rw [abs_of_neg hj] at hh; linarith
    simp [interior] at hk
    exact ⟨k - 1, 1, by omega, by simp [hp]; omega, by simp [hm]⟩
  obtain ⟨p, q, hcount, hp, hm⟩ := counts
  obtain ⟨x, hE, hJ, hx⟩ := lines_from_directional_counts hν hM ep_nonneg em_nonneg p q hp hm
  dsimp [ep, em] at hE hJ
  refine ⟨x, by linarith, ?_, hcount ▸ hx⟩
  exact mul_left_cancel₀ hν.ne' (by linarith : ν * reading x = ν * j)

/-- DERIVED on CC-P01/P02 (UNTRACED). For the selected Form and positive inertia coefficient M and frequency scale, zero energy forces every
coefficient to vanish, hence gives zero signed reading and zero occupied directed lines. -/
theorem zero_energy_no_lines {ν M : ℝ} (hν : 0 < ν) (hM : 0 < M)
    (x : FEModes ν M) (hE : energy x = 0) :
    (∀ b, x.a b = 0) ∧ reading x = 0 ∧ HasOccupiedLines x 0 := by
  have hs := x.summable.hasSum
  change HasSum _ (energy x) at hs
  rw [hE] at hs
  have hall := (hasSum_zero_iff_of_nonneg (fun b => term_nonneg hM.le b (x.a b))).mp hs
  have ha (b : ℤ) : x.a b = 0 := by
    have hz := congrFun hall b
    change M * om ν b ^ 2 * ‖x.a b‖ ^ 2 = 0 at hz
    have hscale : 0 < M * om ν b ^ 2 := mul_pos hM (sq_pos_of_pos (om_pos hν b))
    simpa [hscale.ne', norm_eq_zero] using hz
  exact ⟨ha, by simp [reading, ha], ∅, rfl, by simp [ha]⟩

/-- DERIVED without a positivity hypothesis. The zero family realizes zero energy, zero reading and zero occupied directed lines
on the selected Form, for every M and frequency scale. -/
theorem zero_wave_no_lines (ν M : ℝ) :
    ∃ x : FEModes ν M, energy x = 0 ∧ reading x = 0 ∧ HasOccupiedLines x 0 := by
  let x : FEModes ν M := ⟨0, by simp⟩
  exact ⟨x, by simp [energy, x], by simp [reading, x], ∅, rfl, by simp [x]⟩

/-- COLOUR c3, including the origin and the lower bound. DERIVED on CC-P01/P02
(UNTRACED), with positive scales `hν` and `hM`. -/
theorem line_count_iff {ν M : ℝ} (hν : 0 < ν) (hM : 0 < M) (e j : ℝ) (k : ℕ) :
    (∃ x : FEModes ν M, energy x = e ∧ reading x = j ∧ HasOccupiedLines x k) ↔
    (e = 0 ∧ j = 0 ∧ k = 0) ∨
    (0 < e ∧ ν * |j| ≤ e ∧ (if e = ν * |j| then 1 else 2) ≤ k) := by
  classical
  constructor
  · rintro ⟨x, rfl, rfl, S, rfl, hs⟩
    have hc := Quarks.Up.Colour.Lemma.directional_bound_fe M ν hM.le hν.le x
    by_cases he : energy x = 0
    · obtain ⟨ha,hj,_⟩ := zero_energy_no_lines hν hM x he
      have hem : S = ∅ := Finset.eq_empty_iff_forall_notMem.mpr fun b hb => (hs b).2 hb (ha b)
      exact Or.inl ⟨he,hj,by simp [hem]⟩
    have hepos := lt_of_le_of_ne (le_trans (mul_nonneg hν.le (abs_nonneg _)) hc) (Ne.symm he)
    have hn : S.Nonempty := by
      by_contra! ht
      have hz (b) : x.a b = 0 := by simpa [ht] using (hs b)
      exact he (by simp [energy, hz])
    refine Or.inr ⟨hepos, hc, ?_⟩
    split_ifs with hedge
    · exact Finset.card_pos.mpr hn
    · by_contra! hk
      have hcard : S.card = 1 := by have := Finset.card_pos.mpr hn; omega
      obtain ⟨i, rfl⟩ := Finset.card_eq_one.mp hcard
      have hz b (hb : b ≠ i) : x.a b = 0 := by simpa [hb] using hs b
      apply hedge
      unfold energy reading
      rw [tsum_eq_single i (fun b hb => by simp [hz b hb]),
          tsum_eq_single i (fun b hb => by simp [hz b hb])]
      simp [om, mh, abs_mul, abs_of_pos hM, abs_of_pos hν, mul_pow]
      ring_nf
      rw [sq_abs]
      ring
  · rintro (⟨rfl,rfl,rfl⟩ | ⟨he,hc,hk⟩)
    · exact zero_wave_no_lines ν M
    · exact lines_free_at_reading hν hM he hc k hk

/-- Its first clause is the instance of `lines_free_at_reading` at M = 1, ν = 2, e = 1/2,
j = 1/4 (a boundary point), k = 3. The other clauses are the library's `three_harmonics`,
cited: an existence statement gives no particular coefficients, so they are witnesses of
the fibre, not substitutions. In `three_harmonics` each of the three lines has energy 1/6,
reading 1/12 and share 1/3 of J_* = Mν/8 (CC-P05's trial normalization). -/
theorem three_harmonics_at_reading :
    (∃ x : FEModes 2 1, energy x = 1/2 ∧ reading x = 1/4 ∧ HasOccupiedLines x 3) ∧
    (type_of% Patterns.Finite.Algebra.three_harmonics) := by
  refine ⟨?_, Patterns.Finite.Algebra.three_harmonics⟩
  apply lines_free_at_reading <;> norm_num

/-- Its first clause is the instance of `lines_free_at_reading` at M = 1, ν = 2, e = 1/2,
j = 1/4 (a boundary point), every k > 0. The other clauses are the library's `k_harmonics`
and `k_line_wave`, cited: an existence statement gives no particular coefficients, so they
are witnesses of the fibre, not substitutions. For the coefficients `kLine k` on `kLines k`,
`k_line_wave` gives each line energy 1/(2k), reading 1/(4k) and share 1/k of J_*;
`k_harmonics` gives the rational sums. -/
theorem k_harmonics_at_reading (k : ℕ) (hk : 0 < k) :
    (∃ x : FEModes 2 1, energy x = 1/2 ∧ reading x = 1/4 ∧ HasOccupiedLines x k) ∧
    (type_of% (Patterns.Finite.Algebra.k_harmonics k hk)) ∧
    (type_of% (Quarks.Up.Colour.Lemma.k_line_wave k hk)) := by
  refine ⟨?_, Patterns.Finite.Algebra.k_harmonics k hk, Quarks.Up.Colour.Lemma.k_line_wave k hk⟩
  apply lines_free_at_reading <;> norm_num
  exact hk

end Patterns.Analysis.Colour

namespace ColourForward
open Real Patterns.Analysis.Colour Patterns.Finite.Ranks Pilot.P.Constants Pilot.R.Alg
open Quarks.Core.Types.Colour

/-- COLOUR c4. In the C0 form (CC-P01/P02, UNTRACED), the positive constants
`a, ν, M`, registered half-integer `mh k` and calibrated modulus `‖z‖ = A > 0`
give the three readings and their logarithmic exponent rows (DERIVED). -/
theorem colour_forward_rows {a ν M A : ℝ} (k : ℤ) (z : ℂ)
    (ha : 0 < a) (hν : 0 < ν) (hM : 0 < M) (hA : 0 < A) (hz : ‖z‖ = A) :
    let F := ![∫ _θ in (0 : ℝ)..(2 * π), a, om ν k, lineE M ν k z]
    F = ![2 * π * a, ν * |mh k|, M * ν ^ 2 * mh k ^ 2 * A ^ 2] ∧
    (∀ i, log (F i) = ![log (2 * π), log |mh k|, log (mh k ^ 2 * A ^ 2)] i +
       Pilot.Lin.dot (cProspective i) ![log a, log ν, log M]) ∧
    cProspective = !![1, 0, 0; 0, 1, 0; 0, 2, 1] ∧
    (∀ i j : Fin 3, cProspective i j =
       row (![Obs.cC_len, .cC_mode, .cC_energy] i) (![PhysicalScale.aC, .νC, .MC] j)) ∧
    (∀ (i : Fin 3) (c : PhysicalScale), c ≠ .aC → c ≠ .νC → c ≠ .MC →
       row (![Obs.cC_len, .cC_mode, .cC_energy] i) c = 0) := by
  intro F
  have hf : om ν k = ν * |mh k| := (harmonic_frequency _ _ _ (om_pos hν k).le hν.le).mp
    (by simp [om, mh, mul_pow, sq_abs])
  have hF : F = ![2 * π * a, ν * |mh k|, M * ν ^ 2 * mh k ^ 2 * A ^ 2] := by
    simp [F, hf, lineE, band, mh, hz, mul_pow, mul_assoc]
  refine ⟨hF, ?_, rfl, ?_, by decide⟩
  · have hk : mh k ≠ 0 := half_ne k
    have hπ : 2 * π ≠ 0 := by positivity
    intro i
    rw [hF]
    fin_cases i <;> simp [Pilot.Lin.dot, cProspective, Fin.sum_univ_succ, log_mul, log_pow,
      hk, hπ, ha.ne', hν.ne', hM.ne', hA.ne'] <;> ring
  · intro i j
    fin_cases i <;> fin_cases j <;> rfl

/-- COLOUR c4. With `ν = v/a`, the common length and speed rescaling preserves each
frequency. Rescaling both wave derivatives by `σ ≠ 0` and the coefficient M by
`1/σ²` preserves both integral readings (DERIVED on the C0 form, UNTRACED). -/
theorem colour_wave_scale_invariance (a v M lam σ : ℝ) (_ha : 0 < a) (_hv : 0 < v)
    (_hM : 0 < M) (hlam : 0 < lam) (hσ : σ ≠ 0) (wθ p : ℝ → ℝ) :
    (∀ k : ℤ, om (lam * v / (lam * a)) k = om (v / a) k) ∧
    colE (M / σ ^ 2) (lam * v / (lam * a)) (fun θ => σ * wθ θ) (fun θ => σ * p θ) =
      colE M (v / a) wθ p ∧
    colJ (M / σ ^ 2) (fun θ => σ * wθ θ) (fun θ => σ * p θ) = colJ M wθ p := by
  rw [mul_div_mul_left _ _ hlam.ne']
  refine ⟨fun _ => rfl, ?_, ?_⟩
  · unfold colE
    have e (θ) : (σ * p θ)^2 + (v / a)^2 * (σ * wθ θ)^2 =
        σ^2 * (p θ ^ 2 + (v / a)^2 * wθ θ ^ 2) := by ring
    simp_rw [e]
    rw [intervalIntegral.integral_const_mul]
    generalize (∫ θ in (0 : ℝ)..(2 * π), (p θ ^ 2 + (v / a) ^ 2 * wθ θ ^ 2)) = q
    field_simp [hσ]
  · unfold colJ
    have e (θ) : σ * p θ * (σ * wθ θ) = σ^2 * (p θ * wθ θ) := by ring
    simp_rw [e]
    rw [intervalIntegral.integral_const_mul]
    field_simp [hσ]

end ColourForward

namespace InternalModes

/-- The three canonical readings with either a finite sum or a convergent series. -/
def readings {ι : Type*} (sum : (ι → ℝ) → ℝ) (ω m : ι → ℝ) (b : ι → ℂ) :=
  (sum (fun k => ω k * ‖b k‖ ^ 2), sum (fun k => m k * ‖b k‖ ^ 2), sum (fun k => ‖b k‖ ^ 2))

/-- COLOUR c5. DERIVED for finite sums and for series, each series clause on its own sum.
The registration keeps the canonical amplitudes (`hb`) and multiplies each nonnegative
frequency (`hω`) by a positive factor (`hf`). Identifying this factor with a physical
clock rate is DT-5 (UNTRACED). An instance of `object-geometry` c1 (ii) `modal_totals_kept`
at b′ = b, c = f > 0, for q = ω (c = f) and q = m, 1 (c = 1). -/
theorem clock_change_canonical {ι : Type*} (ω m : ι → ℝ) (b b' : ι → ℂ) (f : ℝ)
    (hω : ∀ k, 0 ≤ ω k) (hf : 0 < f) (hb : b' = b) :
    (∀ S : Finset ι, let sum := fun u : ι → ℝ => ∑ k ∈ S, u k
      let v := readings sum ω m b
      readings sum (fun k => f * ω k) m b' = (f * v.1, v.2)) ∧
    (∀ {E : ℝ}, HasSum (fun k => ω k * ‖b k‖ ^ 2) E →
      HasSum (fun k => (f * ω k) * ‖b' k‖ ^ 2) (f * E)) ∧
    (∀ {J : ℝ}, HasSum (fun k => m k * ‖b k‖ ^ 2) J →
      HasSum (fun k => m k * ‖b' k‖ ^ 2) J) ∧
    (∀ {I : ℝ}, HasSum (fun k => ‖b k‖ ^ 2) I → HasSum (fun k => ‖b' k‖ ^ 2) I) ∧
    (∀ k, 0 ≤ f * ω k) := by
  subst b'
  refine ⟨fun S => ?_, fun he => ?_, fun hj => hj, fun hi => hi,
    fun k => mul_nonneg hf.le (hω k)⟩
  · simp [readings, Finset.mul_sum, mul_assoc]
  · simpa only [mul_assoc] using he.mul_left f

end InternalModes

namespace Quarks.Up.Colour

open Quarks.Core.Types.Colour

/-- Instance of `object-geometry` c1 (ii), through `clock_change_canonical` until that card is
drafted, on the finite colour wave.
The registration sends `(M, ν)` to `(M/f, fν)` at fixed coefficients. The half-integer
band, the trial normalization (CC-P05; a preparation's normalization, not a unit: SPEC a2)
and the positive action are those of the selected Form (CC-P01/P02,
CC-P05 for the trial normalization, UNTRACED). A physical rate identification uses DT-5 (UNTRACED). -/
theorem clock_registration_finite {M ν f : ℝ} (hM : 0 < M) (hν : 0 < ν) (hf : 0 < f)
    (S : Finset ℤ) (a : ℤ → ℂ) :
    waveE (M / f) (f * ν) S a = f * waveE M ν S a ∧
    waveJ (M / f) (f * ν) S a = waveJ M ν S a ∧
    waveAction (M / f) (f * ν) S a = waveAction M ν S a ∧
    trialUnit (M / f) (f * ν) = trialUnit M ν := by
  let b (coef rate : ℝ) (n : ℤ) : ℂ := (Real.sqrt (coef * lineFreq rate n) : ℂ) * a n
  have hb : b (M / f) (f * ν) = b M ν := by
    funext n
    have h : (M / f) * lineFreq (f * ν) n = M * lineFreq ν n := by
      unfold lineFreq; field_simp
    simp only [b, h]
  have hnorm (coef rate : ℝ) (hm : 0 ≤ coef) (hr : 0 ≤ rate) (n : ℤ) :
      ‖b coef rate n‖ ^ 2 = coef * lineFreq rate n * ‖a n‖ ^ 2 := by
    simp only [b, norm_mul, Complex.norm_real, Real.norm_eq_abs, mul_pow, sq_abs]
    rw [Real.sq_sqrt (show 0 ≤ coef * lineFreq rate n from
      mul_nonneg hm (mul_nonneg hr (abs_nonneg _)))]
  have gen := (InternalModes.clock_change_canonical (lineFreq ν) band (b M ν)
    (b (M / f) (f * ν)) f (fun n => mul_nonneg hν.le (abs_nonneg _)) hf hb).1 S
  have act := congrArg (fun t : ℝ × ℝ × ℝ => t.2.2) gen
  change (∑ n ∈ S, ‖b (M / f) (f * ν) n‖ ^ 2) = ∑ n ∈ S, ‖b M ν n‖ ^ 2 at act
  have reg (n : ℤ) := Lemma.clock_registration M ν f hf.ne' n (a n)
  refine ⟨?_, ?_, ?_, by unfold trialUnit; field_simp⟩
  · unfold waveE
    rw [Finset.mul_sum]
    exact Finset.sum_congr rfl fun n _ => (reg n).2.1
  · exact Finset.sum_congr rfl fun n _ => (reg n).1
  · simpa only [waveAction, hnorm _ _ (div_nonneg hM.le hf.le) (mul_nonneg hf.le hν.le),
      hnorm _ _ hM.le hν.le] using act

end Quarks.Up.Colour

namespace Patterns.Analysis.Electric

/-- Instance of `object-geometry` c1 (ii), through `clock_change_canonical` until that card is
drafted, on the positive-frequency electric
modal state (`space-charge` c1, §3.12). The registered inertia μ/f, wave speed, interval, positions
and velocities are `μ/f, fv, L, X, fV`. Derivation on the selected electric Form (Q0,
UNTRACED). The time-rate identification CU-E1 is UNTRACED. Charge is read as κJ (DEF Q-1). Each individual mode gives A.131, and at `f = 1` the data equal the input. -/
theorem clockChange_modal {μ v L f : ℝ} (hμ : 0 < μ) (hv : 0 < v) (hL : 0 < L)
    (hf : 0 < f) (x : ModalState μ v L) (κ : ℝ) :
    ∃ y : ModalState (μ/f) (f*v) L, y.X = x.X ∧ y.V = (fun n => f • x.V n) ∧
      (∀ n, (μ/f) • y.V n = μ • x.V n ∧
        modeEnergy (μ/f) (om (f*v) L n) (y.X n) (y.V n) =
          f * modeEnergy μ (om v L n) (x.X n) (x.V n) ∧
        modeJ (μ/f) (y.X n) (y.V n) = modeJ μ (x.X n) (x.V n)) ∧
      electricEnergy y = f * electricEnergy x ∧ electricJ y = electricJ x ∧
      κ * electricJ y = κ * electricJ x := by
  let E n := modeEnergy μ (om v L n) (x.X n) (x.V n)
  let J n := modeJ μ (x.X n) (x.V n)
  have hω (n) := om_pos hv hL n
  have hE (n) : 0 ≤ E n := energy_nonneg hμ.le _ _ _
  let b (n) : ℂ := (Real.sqrt (E n / om v L n) : ℝ)
  have hnorm (n) : ‖b n‖ ^ 2 = E n / om v L n := by
    simp only [b, Complex.norm_real, Real.norm_eq_abs, sq_abs,
      Real.sq_sqrt (div_nonneg (hE n) (hω n).le)]
  have canonE (n) : om v L n * ‖b n‖ ^ 2 = E n := by
    rw [hnorm, mul_div_cancel₀ _ (hω n).ne']
  -- At a zero-energy mode the signed numerator also vanishes by the modal bound.
  let m (n) := J n / ‖b n‖ ^ 2
  have canonJ (n) : m n * ‖b n‖ ^ 2 = J n := by
    by_cases h : ‖b n‖ ^ 2 = 0
    · have bound := mode_bound hμ.le (om v L n) (x.X n) (x.V n)
      change om v L n * |J n| ≤ E n at bound
      rw [← canonE n, h, mul_zero] at bound
      have hj : |J n| ≤ 0 := nonpos_of_mul_nonpos_right bound (hω n)
      simp [h, abs_nonpos_iff.mp hj]
    · exact div_mul_cancel₀ _ h
  have sumE : HasSum (fun n => om v L n * ‖b n‖ ^ 2) (electricEnergy x) := by
    simp only [canonE, E, electricEnergy]
    exact x.summable.hasSum
  have sumJ : HasSum (fun n => m n * ‖b n‖ ^ 2) (electricJ x) := by
    simpa only [canonJ] using
      (show HasSum J (electricJ x) from (electric_energy_bound hμ hv hL x).1.of_abs.hasSum)
  have gen := InternalModes.clock_change_canonical (om v L) m b b f
    (fun n => (hω n).le) hf rfl
  have freq (n) : om (f*v) L n = f * om v L n := by unfold om; ring
  have registeredE (n) : modeEnergy (μ/f) (om (f*v) L n) (x.X n) (f • x.V n) = f * E n := by
    simp only [E, freq, modeEnergy, nsq, Prod.smul_fst, Prod.smul_snd, smul_eq_mul]
    field_simp
  have registeredJ (n) : modeJ (μ/f) (x.X n) (f • x.V n) = J n := by
    simp only [J, modeJ, eps, Prod.smul_fst, Prod.smul_snd, smul_eq_mul]
    field_simp
  have scaled : HasSum (fun n => modeEnergy (μ/f) (om (f*v) L n) (x.X n) (f • x.V n))
      (f * electricEnergy x) := by simpa only [registeredE, mul_assoc, canonE] using gen.2.1 sumE
  let y : ModalState (μ/f) (f*v) L := ⟨x.X, fun n => f • x.V n, scaled.summable⟩
  have jEq : electricJ y = electricJ x := by
    simpa only [electricJ, y, registeredJ, canonJ] using (gen.2.2.1 sumJ).tsum_eq
  refine ⟨y, rfl, rfl, fun n => ⟨?_, registeredE n, registeredJ n⟩, scaled.tsum_eq, jEq,
    congrArg (κ * ·) jEq⟩
  change (μ/f) • (f • x.V n) = μ • x.V n
  rw [smul_smul, div_mul_cancel₀ _ hf.ne']

end Patterns.Analysis.Electric

/-! ## bsm-new-particles -/

namespace Patterns.Finite.Modal
open Patterns.Analysis.Electric

/-- BSMNEW c1, §3.5. The selected electric modal Form is UNTRACED. The positivity
of inertia (`hμ`), of the frequencies (`hω`), and a nonempty finite band set (`hS`)
are its mathematical domain here. DERIVED from `mode_bound` and `single_mode_realizable`.
The parity conclusion concerns integer lists on a finite nonempty index type. -/
theorem modal_spectrum_realizable {ι : Type*} [DecidableEq ι] (S : Finset ι)
    (hS : S.Nonempty) (μ : ℝ) (hμ : 0 < μ) (ω J : ι → ℝ) (hω : ∀ n, 0 < ω n) (E : ℝ) :
    ((∃ X V : ι → ℝ × ℝ, (∀ n ∈ S, modeJ μ (X n) (V n) = J n) ∧
      ∑ n ∈ S, modeEnergy μ (ω n) (X n) (V n) = E) ↔
      ∑ n ∈ S, ω n * |J n| ≤ E) ∧
    (∀ [Fintype ι], ∀ F : Finset (ι → ℤ), ∃ r ∉ F, Even (∑ n, r n)) := by
  classical
  obtain ⟨a, ha⟩ := hS
  constructor
  · constructor
    · rintro ⟨X, V, hJ, rfl⟩
      exact Finset.sum_le_sum fun n hn => hJ n hn ▸ mode_bound hμ.le (ω n) (X n) (V n)
    · intro hE
      let δ := E - ∑ n ∈ S, ω n * |J n|
      let U := fun n => ω n * |J n| + if n = a then δ else 0
      have hU (n) : ω n * |J n| ≤ U n := by
        dsimp [U, δ]
        split <;> linarith
      have hmode (n) := (Algebra.single_mode_realizable μ (ω n) (J n) (U n / ω n)
        hμ (hω n)).2 ((le_div_iff₀ (hω n)).2 (by simpa [mul_comm] using hU n))
      choose A B hJ hI using hmode
      refine ⟨fun n => (A n, 0), fun n => (0, ω n * B n), ?_, ?_⟩
      · intro n _
        simpa [modeJ, eps, Algebra.modeJ, mul_comm, mul_left_comm, mul_assoc] using hJ n
      · calc
          _ = ∑ n ∈ S, U n := Finset.sum_congr rfl fun n _ => by
            rw [← (div_left_inj₀ (hω n).ne').mp (hI n)]
            simp only [modeEnergy, nsq, Algebra.modeE]
            ring
          _ = E := by simp [U, Finset.sum_add_distrib, ha, δ]
  · intro _ F
    let k := 1 + ∑ r ∈ F, (r a).natAbs
    let r (i : ι) : ℤ := if i = a then 2 * (k : ℤ) else 0
    refine ⟨r, ?_, ?_⟩
    · intro hr
      have h := Finset.single_le_sum (f := fun u : ι → ℤ => (u a).natAbs)
        (fun _ _ => Nat.zero_le _) hr
      simp [r] at h
      dsimp [k] at *
      omega
    · exact ⟨k, by simp [r, two_mul]⟩

/-- Corollary of `modal_spectrum_realizable` (general; no number). DERIVED at the floor from the same
`hS`, `hμ`, `hω`. Every mode reaches equality in its bound and is circular
(including the zero data). -/
theorem modal_floor_circular {ι : Type*} [DecidableEq ι] (S : Finset ι) (hS : S.Nonempty)
    (μ : ℝ) (hμ : 0 < μ) (ω J : ι → ℝ) (hω : ∀ n, 0 < ω n) :
    ∃ X V : ι → ℝ × ℝ, (∀ n ∈ S, modeJ μ (X n) (V n) = J n) ∧
      ∀ n ∈ S, ∃ s : ℝ, (s = 1 ∨ s = -1) ∧
        V n = (s * ω n * (D (X n)).1, s * ω n * (D (X n)).2) := by
  obtain ⟨X,V,hJ,hE⟩ := (modal_spectrum_realizable S hS μ hμ ω J hω _).1.2 le_rfl
  refine ⟨X,V,hJ,fun n hn => (mode_bound_eq_iff hμ (hω n) _ _).1 ?_⟩
  have hb i (hi : i ∈ S) : ω i * |J i| ≤ modeEnergy μ (ω i) (X i) (V i) :=
    hJ i hi ▸ mode_bound hμ.le _ _ _
  rw [hJ n hn]
  exact ((Finset.sum_eq_sum_iff_of_le hb).1 hE.symm n hn).symm

/-- Corollary of `modal_spectrum_realizable` (general; no number). The positive scales and finite nonempty
domain are as in c1. The signature substitution is AS-P11 (UNTRACED as a physical
identification). Its floor factorization is DERIVED. -/
theorem signature_energy_ray {ι : Type*} [DecidableEq ι] (S : Finset ι) (hS : S.Nonempty)
    (μ ω₁ Jstar E : ℝ) (hμ : 0 < μ) (hω : 0 < ω₁) (hJ : 0 < Jstar)
    (n : ι → ℕ+) (r : ι → ℤ) :
    (∃ X V : ι → ℝ × ℝ,
      (∀ i ∈ S, modeJ μ (X i) (V i) = Jstar * r i) ∧
      ∑ i ∈ S, modeEnergy μ (n i * ω₁) (X i) (V i) = E) ↔
        (ω₁ * Jstar) * ∑ i ∈ S, (n i : ℝ) * |(r i : ℝ)| ≤ E := by
  have hn (i) : (0 : ℝ) < n i := by exact_mod_cast (n i).pos
  rw [(modal_spectrum_realizable S hS μ hμ (fun i => (n i : ℝ) * ω₁)
    (fun i => Jstar * r i) (fun i => mul_pos (hn i) hω) E).1, Finset.mul_sum]
  simp only [abs_mul, abs_of_pos hJ]
  simp only [mul_comm, mul_assoc, mul_left_comm]

/-- Instance of `signature_energy_ray`. The BSMNEW c1 arithmetic test on the two
registered signatures. Both energy scales remain variables; AS-P11 is UNTRACED.
The third clause cites `Roster.partner_floors`' first and fifth clauses (`cost` = 11, 3)
as its instances, the floor being E_*·`cost r`, E_* = ω₁J_*. -/
theorem partner_floor_substitutions (μ ω₁ Jstar E : ℝ) (hμ : 0 < μ) (hω : 0 < ω₁)
    (hJ : 0 < Jstar) :
    let n := fun i : Fin 5 => (⟨i.val + 1, by omega⟩ : ℕ+)
    let reaches := fun r : Fin 5 → ℤ => ∃ X V : Fin 5 → ℝ × ℝ,
      (∀ i, modeJ μ (X i) (V i) = Jstar * r i) ∧
      ∑ i, modeEnergy μ ((n i : ℝ) * ω₁) (X i) (V i) = E
    (reaches ![-1,1,0,2,0] ↔ (ω₁ * Jstar) * 11 ≤ E) ∧
    (reaches ![-1,1,0,0,0] ↔ (ω₁ * Jstar) * 3 ≤ E) ∧
    (Roster.cost [-1,1,0,2,0] = 11 ∧ Roster.cost [-1,1,0,0,0] = 3) := by
  intro n reaches
  have test (r : Fin 5 → ℤ) := signature_energy_ray Finset.univ Finset.univ_nonempty
    μ ω₁ Jstar E hμ hω hJ n r
  refine ⟨?_, ?_, Roster.partner_floors.1, Roster.partner_floors.2.2.2.2.1⟩
  · have t := test ![-1,1,0,2,0]
    norm_num [reaches, n, Fin.sum_univ_succ] at t ⊢
    exact t
  · have t := test ![-1,1,0,0,0]
    norm_num [reaches, n, Fin.sum_univ_succ] at t ⊢
    exact t

end Patterns.Finite.Modal

/-! ## geometry-baryon-constraints -/

namespace History
open CollapseFromObservation TotalsKept ConservationAxiom CollapseAxiom

def Step {n : ℕ} (Occurs : (Fin n → ℂ) → (Fin n → ℂ) → Prop) (x y : Fin n → ℂ) :=
  (∃ θ, y = phaseMap θ x) ∨ Occurs x y

/-- BARYON C1 converse, §3.3. DERIVED for arbitrary relations: a total is kept on
every finite history exactly when it is kept on both kinds of single step. -/
theorem history_total_kept_iff {n : ℕ} (q : Fin n → ℝ) (Occurs : (Fin n → ℂ) → (Fin n → ℂ) → Prop) :
    (∀ N (b : ℕ → Fin n → ℂ), (∀ i < N, Step Occurs (b i) (b (i+1))) →
      weightedTotal q (b N) = weightedTotal q (b 0)) ↔
    (∀ x θ, weightedTotal q (phaseMap θ x) = weightedTotal q x) ∧
    (∀ x y, Occurs x y → weightedTotal q y = weightedTotal q x) := by
  constructor
  · intro h
    have one (x y) (hs : Step Occurs x y) := h 1 (fun i => if i = 0 then x else y)
      (fun i hi => by
        have : i = 0 := by omega
        subst i
        simpa using hs)
    exact ⟨fun x θ => by simpa using one x _ (Or.inl ⟨θ,rfl⟩),
      fun x y hy => by simpa using one x y (Or.inr hy)⟩
  · rintro ⟨free, collapse⟩ N b steps
    induction N with
    | zero => rfl
    | succ N ih =>
      refine Eq.trans ?_ (ih fun i hi => steps i (by omega))
      rcases steps N (by omega) with ⟨θ, hθ⟩ | hc
      · rw [hθ]; exact free _ _
      · exact collapse _ _ hc

/-- BARYON C1, §3.3. A3 item 5 is the named axiom `hax` with conserved reading `hq`;
its per-roll formal reading is UNTRACED. The named `steps` use GEO-X-20 free
evolution (selected Form UNTRACED) or an occurring collapse. ATTR-READ (UNTRACED) is needed to identify a physical attribute with this sum. The two total
definitions unfold to the same finite sum. The implication is DERIVED.
The free step is every phase map: it contains GEO-X-20's free evolution and the library's
centre-shift reading of the same map (AlwaysCollapse, UNTRACED as a general law).
`history_one_roll` and `history_mixed_control` also use HAPPENS, WHOLE-OPTIONS and SUPPORT
(UNTRACED as formalizations). Each conserved reading is read by one named observer (A3.2);
with q the amount of energy the history form is A3.1's, with q a momentum component A3.4's;
nothing about how the Collapse works is used. -/
theorem history_total_kept {n : ℕ} (q : Fin n → ℝ) (Occurs : (Fin n → ℂ) → (Fin n → ℂ) → Prop)
    (Conserved : (Fin n → ℝ) → Prop) (hax : Conservation Occurs Conserved) (hq : Conserved q)
    (N : ℕ) (b : ℕ → Fin n → ℂ) (steps : ∀ i < N, Step Occurs (b i) (b (i+1))) :
    weightedTotal q (b N) = weightedTotal q (b 0) :=
  (history_total_kept_iff q Occurs).2
    ⟨fun x θ => weightedTotal_phaseMap q θ x, hax q hq⟩ N b steps

/-- Corollary of `history_total_kept_iff` (general; no number). The C1 one-roll test uses the UNTRACED
ROLLS-OCCUR reading only at `x` (`hocc`), A3 (`hax`), its membership `hq`, and
the given roll `hr`. The endpoint equality and the per-input face condition are DERIVED. -/
theorem history_one_roll {n : ℕ} (q : Fin n → ℝ) (passes : Fin n → Prop)
    (Occurs : (Fin n → ℂ) → (Fin n → ℂ) → Prop) (Conserved : (Fin n → ℝ) → Prop)
    (hax : Conservation Occurs Conserved) (hq : Conserved q) (x y : Fin n → ℂ)
    (hocc : RollsOccurAt passes Occurs x) (hr : Roll passes x y) :
    weightedTotal q y = weightedTotal q x ∧ FaceCondition passes q x := by
  have H := (history_total_kept_iff q Occurs).1 (history_total_kept q Occurs Conserved hax hq)
  exact ⟨H.2 x y (hocc y hr), face_condition_of_conservation passes Occurs Conserved hax x hocc hq⟩

/-- Corollary of `history_total_kept_iff` (general; no number). The indicator of face `k` changes on
any occurring step from normalized mixed data to whole shares under the named
conditions. DERIVED from `mixed_every_whole_outcome_changes` and A3 (`hax`);
it cannot belong to `Conserved`. -/
theorem history_mixed_control {n : ℕ} (Occurs : (Fin n → ℂ) → (Fin n → ℂ) → Prop)
    (Conserved : (Fin n → ℝ) → Prop) (hax : Conservation Occurs Conserved)
    (x y : Fin n → ℂ) (hc : Occurs x y) (hn : SharesSumOne x)
    (j k : Fin n) (hjk : j ≠ k) (hj : x j ≠ 0) (hk : x k ≠ 0) (hy : WholeShares y) :
    ¬ Conserved (fun i => if i = k then 1 else 0) := by
  intro hq
  have h := (history_total_kept_iff _ Occurs).1 (history_total_kept _ Occurs Conserved hax hq)
  exact mixed_every_whole_outcome_changes x y hn hjk hj hk hy
    (by simpa [weightedTotal, ite_mul] using h.2 x y hc)

end History

/-! ## force-carrying-excitation -/

namespace Emission
open CollapseFromObservation OddsJoin Trips

/-- FCE X-1, §3.1. The settled ODDS-1 input has domain `hP₀`. FILTER-ODDS
(UNTRACED) is the identification `hg` of the mask with the participating-space tests
and the renormalization `hfilter`. The positive unit `hs` (AN-1) and positive surviving total `hZ`
specify the domain. The support, minimum positive action and route equivalence are
DERIVED. The route clause takes TRIP-PHASE explicitly. TripsWholeTurn labels TRIP-PHASE,
ROUTE-TURN and EXIST-READING AXIOM (the standing-wave axiom, msg_1047) and ANCHOR-EXT
OBSERVED, provisional. An option whose emitted whole has no internal wave passes by the
definition of g; what makes its amount whole is not stated here (SPEC n5). -/
theorem emission_outcome_admitted {Ω : Type*} [Fintype Ω] (A : Ω → Type*)
    (P₀ P₁ g : Ω → ℝ) (s : ℝ) (J : (o : Ω) → A o → ℝ)
    (hP₀ : ∀ o, 0 ≤ P₀ o) (hs : 0 < s)
    (hg : ∀ o, (g o = 1 ∧ ∀ a, WholeTurn s (J o a)) ∨
      (g o = 0 ∧ ¬ ∀ a, WholeTurn s (J o a)))
    (hZ : 0 < ∑ o, P₀ o * g o) (hfilter : ∀ o, P₁ o = volumeOdds P₀ g o) :
    (∀ o, g o = 0 → P₁ o = 0) ∧
    (∀ o, 0 < P₁ o ↔ 0 < P₀ o ∧ ∀ a, WholeTurn s (J o a)) ∧
    (∀ o, 0 < P₁ o → ∀ a, 0 < J o a → s ≤ J o a) ∧
    (∀ o a (R : TripRoutes), TripPhase s (2 * Real.pi * J o a) R →
      (R.WaveExists ↔ WholeTurn s (J o a))) := by
  have hz o (h : g o = 0) : P₁ o = 0 := by simp [hfilter, volumeOdds, h]
  have hp o : 0 < P₁ o ↔ 0 < P₀ o ∧ ∀ a, WholeTurn s (J o a) := by
    rcases hg o with ⟨h, hall⟩ | ⟨h, hfail⟩
    · rcases (hP₀ o).eq_or_lt with hzero | hpos
      · simp [hfilter, volumeOdds, ← hzero]
      · simp [hfilter, volumeOdds, h, hZ, hpos, hall]
    · simp [hz o h, hfail]
  exact ⟨hz, hp, fun o ho a ha => wholeTurn_pos_ge hs ha (((hp o).1 ho).2 a),
    fun _ _ _ h => wave_exists_iff_wholeTurn h⟩

/-- Corollary of `OddsJoin.filtered_odds` (general; no number). For the settled ODDS-1 probability `volumeOdds p w`,
the actual finite-bin odds satisfy the renormalization and positive denominator of
`emission_outcome_admitted`. The chance premises `merge, nn, certain`, REGION-ACTION
`reg`, and the volume form `hvol` are UNTRACED. The reference volume `hV`, pre-filter
total `hpre`, and surviving total `hlive` are positive. Renormalization is DERIVED. -/
theorem emission_filtered_odds {k n : ℕ} (passes : Fin k → Prop) [DecidablePred passes]
    {b : Fin k → Fin n → ℂ} {h : ℝ → ℝ} (merge : ChanceMerge h)
    (nn : ChanceNonneg h) (certain : ChanceCertain h) {c V : ℝ} {p w vol : Fin k → ℝ}
    (reg : RegionAction c b vol) (hV : 0 < V) (hvol : PhysVolOfOption V p w vol)
    (hpre : 0 < ∑ j, p j * w j) (hlive : 0 < ∑ j, (if passes j then p j else 0) * w j) :
    let P₀ := volumeOdds p w
    let g := fun o => if passes o then (1 : ℝ) else 0
    (0 < ∑ j, P₀ j * g j) ∧ ∀ o, Defined.odds passes b h o = volumeOdds P₀ g o := by
  intro P₀ g
  have hterm (j : Fin k) : P₀ j * g j =
      (if passes j then p j else 0) * w j / (∑ t, p t * w t) := by
    by_cases hj : passes j <;> simp [P₀, g, volumeOdds, hj]
  have hden : (∑ j, P₀ j * g j) =
      (∑ j, (if passes j then p j else 0) * w j) / (∑ t, p t * w t) := by
    simp_rw [hterm]
    rw [Finset.sum_div]
  refine ⟨hden ▸ div_pos hlive hpre, fun o => ?_⟩
  rw [OddsJoin.filtered_odds merge nn certain reg hV hvol hlive]
  unfold volumeOdds
  rw [hterm, hden]
  field_simp [hpre.ne', hlive.ne']

/-- Instance of `emission_outcome_admitted`. For one participating space and arbitrary
positive input odds, the option at `s` passes and the option at `s/2` fails. Their
normalized odds are exactly one and zero (DERIVED for every positive unit `hs`).
FILTER-ODDS is UNTRACED as the physical interpretation of this arithmetic test. -/
theorem emission_two_options (s : ℝ) (hs : 0 < s) (P₀ : Bool → ℝ) (hP₀ : ∀ o, 0 < P₀ o) :
    let g := fun o : Bool => if o then (1 : ℝ) else 0
    WholeTurn s s ∧ ¬ WholeTurn s (s / 2) ∧
      volumeOdds P₀ g true = 1 ∧ volumeOdds P₀ g false = 0 := by
  intro g
  have hpass : WholeTurn s s := (wholeTurn_iff hs.ne').2 ⟨1, by simp⟩
  have hfail : ¬ WholeTurn s (s / 2) := fun hh => by
    have hbound := wholeTurn_pos_ge hs (half_pos hs) hh
    linarith
  let J (o : Bool) (_ : Unit) := if o then s else s / 2
  have hgate o : (g o = 1 ∧ ∀ a, WholeTurn s (J o a)) ∨
      (g o = 0 ∧ ¬ ∀ a, WholeTurn s (J o a)) := by
    cases o <;> simp [g, J, hpass, hfail]
  have hsum : (∑ o, P₀ o * g o) = P₀ true := by simp [g]
  have H := emission_outcome_admitted (fun _ => Unit) P₀ (volumeOdds P₀ g) g s J
    (fun o => (hP₀ o).le) hs hgate (hsum ▸ hP₀ true) (fun _ => rfl)
  refine ⟨hpass, hfail, ?_, H.1 false rfl⟩
  simp [volumeOdds, g, (hP₀ true).ne']

end Emission

#print axioms WaveCone.deriv_twist
#print axioms WaveCone.direction_nonneg
#print axioms WaveCone.direction_empty
#print axioms WaveCone.split_readings
#print axioms WaveCone.slice_laws
#print axioms WaveCone.wave_smooth
#print axioms WaveCone.line_square_mean
#print axioms WaveCone.pair_direction_readings
#print axioms WaveCone.realize
#print axioms colour_wave_cone
#print axioms colour_wave_two_occupied_iff
#print axioms colour_wave_inside
#print axioms colour_wave_outside
#print axioms Patterns.Analysis.Colour.directional_unit
#print axioms Patterns.Analysis.Colour.lines_from_directional_counts
#print axioms Patterns.Analysis.Colour.lines_free_at_reading
#print axioms Patterns.Analysis.Colour.zero_energy_no_lines
#print axioms Patterns.Analysis.Colour.zero_wave_no_lines
#print axioms Patterns.Analysis.Colour.line_count_iff
#print axioms Patterns.Analysis.Colour.three_harmonics_at_reading
#print axioms Patterns.Analysis.Colour.k_harmonics_at_reading
#print axioms ColourForward.colour_forward_rows
#print axioms ColourForward.colour_wave_scale_invariance
#print axioms InternalModes.clock_change_canonical
#print axioms Quarks.Up.Colour.clock_registration_finite
#print axioms Patterns.Analysis.Electric.clockChange_modal
#print axioms Patterns.Finite.Modal.modal_spectrum_realizable
#print axioms Patterns.Finite.Modal.modal_floor_circular
#print axioms Patterns.Finite.Modal.signature_energy_ray
#print axioms Patterns.Finite.Modal.partner_floor_substitutions
#print axioms History.history_total_kept_iff
#print axioms History.history_total_kept
#print axioms History.history_one_roll
#print axioms History.history_mixed_control
#print axioms Emission.emission_outcome_admitted
#print axioms Emission.emission_filtered_odds
#print axioms Emission.emission_two_options
```

## Last `lake env lean` output

**The corrected file** (FIX-DRAFTS-5, Sat 5 Dec 2026, 23:10:51 to 23:11:03 PST, by `date`): a byte-identical copy compiled with `lake -d LEAN\patterns env lean fix_drafts_5/GeneralBatch2.lean`, run from `LEAN\patterns_codex2\`, the way CHECK-DRAFT-GENERAL-BATCH-2 compiled the first draft. Exit 0, no other diagnostic. 37 declarations, every one on `propext`, `Classical.choice`, `Quot.sound` only:

```text
'_private.fix_drafts_5.GeneralBatch2.0.WaveCone.deriv_twist' depends on axioms: [propext, Classical.choice, Quot.sound]
'_private.fix_drafts_5.GeneralBatch2.0.WaveCone.direction_nonneg' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'_private.fix_drafts_5.GeneralBatch2.0.WaveCone.direction_empty' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'_private.fix_drafts_5.GeneralBatch2.0.WaveCone.split_readings' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'_private.fix_drafts_5.GeneralBatch2.0.WaveCone.slice_laws' depends on axioms: [propext, Classical.choice, Quot.sound]
'_private.fix_drafts_5.GeneralBatch2.0.WaveCone.wave_smooth' depends on axioms: [propext, Classical.choice, Quot.sound]
'_private.fix_drafts_5.GeneralBatch2.0.WaveCone.line_square_mean' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'_private.fix_drafts_5.GeneralBatch2.0.WaveCone.pair_direction_readings' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'_private.fix_drafts_5.GeneralBatch2.0.WaveCone.realize' depends on axioms: [propext, Classical.choice, Quot.sound]
'colour_wave_cone' depends on axioms: [propext, Classical.choice, Quot.sound]
'colour_wave_two_occupied_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'colour_wave_inside' depends on axioms: [propext, Classical.choice, Quot.sound]
'colour_wave_outside' depends on axioms: [propext, Classical.choice, Quot.sound]
'_private.fix_drafts_5.GeneralBatch2.0.Patterns.Analysis.Colour.directional_unit' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'_private.fix_drafts_5.GeneralBatch2.0.Patterns.Analysis.Colour.lines_from_directional_counts' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'Patterns.Analysis.Colour.lines_free_at_reading' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Analysis.Colour.zero_energy_no_lines' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Analysis.Colour.zero_wave_no_lines' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Analysis.Colour.line_count_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Analysis.Colour.three_harmonics_at_reading' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Analysis.Colour.k_harmonics_at_reading' depends on axioms: [propext, Classical.choice, Quot.sound]
'ColourForward.colour_forward_rows' depends on axioms: [propext, Classical.choice, Quot.sound]
'ColourForward.colour_wave_scale_invariance' depends on axioms: [propext, Classical.choice, Quot.sound]
'InternalModes.clock_change_canonical' depends on axioms: [propext, Classical.choice, Quot.sound]
'Quarks.Up.Colour.clock_registration_finite' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Analysis.Electric.clockChange_modal' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Finite.Modal.modal_spectrum_realizable' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Finite.Modal.modal_floor_circular' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Finite.Modal.signature_energy_ray' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Finite.Modal.partner_floor_substitutions' depends on axioms: [propext, Classical.choice, Quot.sound]
'History.history_total_kept_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'History.history_total_kept' depends on axioms: [propext, Classical.choice, Quot.sound]
'History.history_one_roll' depends on axioms: [propext, Classical.choice, Quot.sound]
'History.history_mixed_control' depends on axioms: [propext, Classical.choice, Quot.sound]
'Emission.emission_outcome_admitted' depends on axioms: [propext, Classical.choice, Quot.sound]
'Emission.emission_filtered_odds' depends on axioms: [propext, Classical.choice, Quot.sound]
'Emission.emission_two_options' depends on axioms: [propext, Classical.choice, Quot.sound]
```

**Codex's last run on the first draft, before the corrections** (`Drafts/GeneralBatch2.lean` in the `patterns` root's `lake env lean` environment, as the second paragraph says; 37 declarations):

```text
'_private.Drafts.GeneralBatch2.0.WaveCone.deriv_twist' depends on axioms: [propext, Classical.choice, Quot.sound]
'_private.Drafts.GeneralBatch2.0.WaveCone.direction_nonneg' depends on axioms: [propext, Classical.choice, Quot.sound]
'_private.Drafts.GeneralBatch2.0.WaveCone.direction_empty' depends on axioms: [propext, Classical.choice, Quot.sound]
'_private.Drafts.GeneralBatch2.0.WaveCone.split_readings' depends on axioms: [propext, Classical.choice, Quot.sound]
'_private.Drafts.GeneralBatch2.0.WaveCone.slice_laws' depends on axioms: [propext, Classical.choice, Quot.sound]
'_private.Drafts.GeneralBatch2.0.WaveCone.wave_smooth' depends on axioms: [propext, Classical.choice, Quot.sound]
'_private.Drafts.GeneralBatch2.0.WaveCone.line_square_mean' depends on axioms: [propext, Classical.choice, Quot.sound]
'_private.Drafts.GeneralBatch2.0.WaveCone.pair_direction_readings' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'_private.Drafts.GeneralBatch2.0.WaveCone.realize' depends on axioms: [propext, Classical.choice, Quot.sound]
'colour_wave_cone' depends on axioms: [propext, Classical.choice, Quot.sound]
'colour_wave_two_occupied_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'colour_wave_inside' depends on axioms: [propext, Classical.choice, Quot.sound]
'colour_wave_outside' depends on axioms: [propext, Classical.choice, Quot.sound]
'_private.Drafts.GeneralBatch2.0.Patterns.Analysis.Colour.directional_unit' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'_private.Drafts.GeneralBatch2.0.Patterns.Analysis.Colour.lines_from_directional_counts' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'Patterns.Analysis.Colour.lines_free_at_reading' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Analysis.Colour.zero_energy_no_lines' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Analysis.Colour.zero_wave_no_lines' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Analysis.Colour.line_count_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Analysis.Colour.three_harmonics_at_reading' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Analysis.Colour.k_harmonics_at_reading' depends on axioms: [propext, Classical.choice, Quot.sound]
'ColourForward.colour_forward_rows' depends on axioms: [propext, Classical.choice, Quot.sound]
'ColourForward.colour_wave_scale_invariance' depends on axioms: [propext, Classical.choice, Quot.sound]
'InternalModes.clock_change_canonical' depends on axioms: [propext, Classical.choice, Quot.sound]
'Quarks.Up.Colour.clock_registration_finite' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Analysis.Electric.clockChange_modal' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Finite.Modal.modal_spectrum_realizable' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Finite.Modal.modal_floor_circular' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Finite.Modal.signature_energy_ray' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Finite.Modal.partner_floor_substitutions' depends on axioms: [propext, Classical.choice, Quot.sound]
'History.history_total_kept_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'History.history_total_kept' depends on axioms: [propext, Classical.choice, Quot.sound]
'History.history_one_roll' depends on axioms: [propext, Classical.choice, Quot.sound]
'History.history_mixed_control' depends on axioms: [propext, Classical.choice, Quot.sound]
'Emission.emission_outcome_admitted' depends on axioms: [propext, Classical.choice, Quot.sound]
'Emission.emission_filtered_odds' depends on axioms: [propext, Classical.choice, Quot.sound]
'Emission.emission_two_options' depends on axioms: [propext, Classical.choice, Quot.sound]
```
