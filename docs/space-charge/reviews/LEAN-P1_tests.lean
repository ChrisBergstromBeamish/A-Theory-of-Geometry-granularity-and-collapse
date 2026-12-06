import Mathlib
import Patterns.Spaces.Common
import Patterns.Spaces.Charge
import Patterns.Finite.Algebra
import Pilot.P.Constants

/-!
# LEAN-P1: the cards' tests and a member of each new general statement's class

A scratch file (not in the Lean root; checked with `lake env lean` from `LEAN\patterns`).
Nothing here is a claim: each `example` shows that a general statement's hypotheses can all hold,
or runs the test that the card names.
-/

open Patterns.Analysis.Electric Patterns.Spaces Patterns.Spaces.Charge

/-! ## c4 `turning_const_of_whole`: a member of the class (the zero turning, step `1`, every reading) -/

example : ∀ x ∈ (Set.univ : Set ℝ), ∀ y ∈ (Set.univ : Set ℝ), (fun _ : ℝ => (0 : ℝ)) x = (fun _ => 0) y :=
  turning_const_of_whole isPreconnected_univ one_pos continuousOn_const
    (fun _ _ => ⟨0, by simp⟩)

/-! ## c5 `fixed_of_rowspan`: the card's test, card A.116 (`Pilot.Fixes.Constants.κQ`) as an instance

The rows are the table's (`Pilot.P.Constants.row`, read in the real numbers); `A = {voltage}`;
the weight of the voltage row is `−1` (the table's `w_κQ`). The conclusion is A.116's statement. -/

example (θ θ' : Pilot.P.Constants.Idx → ℝ)
    (h_voltage : Pilot.Lin.dot (Pilot.P.Constants.row .voltage) θ =
      Pilot.Lin.dot (Pilot.P.Constants.row .voltage) θ') :
    θ .κQ = θ' .κQ := by
  refine fixed_of_rowspan (n := Pilot.P.Constants.Idx) {Pilot.P.Constants.Obs.voltage}
    (fun a y => (Pilot.P.Constants.row a y : ℝ))
    (fun a => (Pilot.P.Constants.w_κQ a : ℝ)) .κQ ?_ θ θ' ?_
  · funext y
    cases y <;> simp [Pilot.P.Constants.row, Pilot.P.Constants.w_κQ]
  · intro a ha
    simp only [Finset.mem_singleton] at ha
    subst ha
    exact h_voltage

/-! ## c5 `needed_of_dual`: a member of the class (two constants, one observation of the first) -/

example (θ : Fin 2 → ℝ) :
    ∃ θ' : Fin 2 → ℝ, (∀ a ∈ ({0} : Set (Fin 1)), dotProduct ((fun _ => ![(1 : ℝ), 0]) a) θ' =
      dotProduct ((fun _ => ![(1 : ℝ), 0]) a) θ) ∧ θ' 1 ≠ θ 1 :=
  needed_of_dual {0} (fun _ => ![(1 : ℝ), 0]) ![0, 1]
    (fun a _ => by simp [dotProduct, Fin.sum_univ_two]) 1 (by simp) θ

/-! ## c3 `mirror_modal`: the mirror of the two values meets its hypotheses (card A.31), and the
card's test "a circle of sense + goes to −" -/

/-- The mirror of the two values. -/
def mirror2 (x : ℝ × ℝ) : ℝ × ℝ := (x.1, -x.2)

lemma mirror2_eps (x y : ℝ × ℝ) : eps (mirror2 x) (mirror2 y) = -eps x y :=
  (Patterns.Finite.Algebra.reflection_reverses x y).1

lemma mirror2_nsq (x : ℝ × ℝ) : nsq (mirror2 x) = nsq x :=
  (Patterns.Finite.Algebra.reflection_reverses x x).2

/-- The test: a lowest circular wave of positive turning (sense +) goes to a lowest circular wave
(card A.46, `electric_equality_case`) of negative turning (sense −), at the same energy. -/
example {μ v L : ℝ} (hμ : 0 < μ) (hv : 0 < v) (hL : 0 < L) (x : ModalState μ v L)
    (hJ : 0 < electricJ x) (hcirc : FirstCircular x) :
    ∃ y : ModalState μ v L, FirstCircular y ∧ electricJ y < 0 ∧
      electricEnergy y = electricEnergy x := by
  obtain ⟨y, -, hJy, hEy⟩ := mirror_modal mirror2 mirror2_eps mirror2_nsq x
  have hfloor : electricEnergy x = om v L 1 * |electricJ x| :=
    (electric_equality_case hμ hv hL x hJ.ne').2 hcirc
  have hJy' : electricJ y < 0 := by rw [hJy]; linarith
  refine ⟨y, (electric_equality_case hμ hv hL y hJy'.ne).1 ?_, hJy', hEy⟩
  rw [hEy, hJy, abs_neg]
  exact hfloor

/-! ## c1 `clockChange_modal`: the card's two tests -/

/-- Test 1: `f = 1` gives back the wave (same data, same energy, same turning). -/
example {μ v L : ℝ} (x : ModalState μ v L) :
    ∃ y : ModalState (μ / 1) (1 * v) L, (∀ n, y.X n = x.X n ∧ y.V n = x.V n) ∧
      electricEnergy y = electricEnergy x ∧ electricJ y = electricJ x := by
  obtain ⟨y, hXV, -, -, -, -, -, -, hE, hJ, -⟩ := clockChange_modal one_pos 0 x
  exact ⟨y, fun n => ⟨(hXV n).1, by rw [(hXV n).2, one_smul]⟩, by rw [hE, one_mul], hJ⟩

/-- Test 2: one mode gives card A.131 (`Targets.clockChange`, its statement copied here): every
frequency `ω > 0` is the lowest frequency of the Form at `v = ωL/π`, and a wave in that mode alone
is a modal wave. -/
example : ∀ (f μ ω κ : ℝ) (X V : ℝ × ℝ), 0 < f → 0 < ω →
    μ / f / 2 * (nsq (f • V) - (f * ω) ^ 2 * nsq X) = f * (μ / 2 * (nsq V - ω ^ 2 * nsq X)) ∧
    (∀ t : ℝ, (evolveMode (f * ω) t X (f • V)).1 = (evolveMode ω (f * t) X V).1 ∧
      (evolveMode (f * ω) t X (f • V)).2 = f • (evolveMode ω (f * t) X V).2) ∧
    (μ / f) • (f • V) = μ • V ∧
    modeEnergy (μ / f) (f * ω) X (f • V) = f * modeEnergy μ ω X V ∧
    modeJ (μ / f) X (f • V) = modeJ μ X V ∧
    κ * modeJ (μ / f) X (f • V) = κ * modeJ μ X V := by
  intro f μ ω κ X V hf hω
  -- the Form with L = 1 and v = ω/π has lowest frequency ω
  have hom : om (ω / Real.pi) 1 1 = ω := by
    simp only [om, PNat.one_coe, Nat.cast_one]; field_simp
  obtain ⟨-, hsum, -, -⟩ := firstMode_readings μ (om (ω / Real.pi) 1) X V
  let x : ModalState μ (ω / Real.pi) 1 := ⟨firstMode X, firstMode V, hsum⟩
  obtain ⟨y, hXV, hfreq, hLag, hev, hP, hEm, hJm, -, -, -⟩ := clockChange_modal hf κ x
  have hx1 : x.X 1 = X ∧ x.V 1 = V := by simp [x, firstMode]
  have hy1 : y.X 1 = X ∧ y.V 1 = f • V := by
    rw [(hXV 1).1, (hXV 1).2, hx1.1, hx1.2]; exact ⟨rfl, rfl⟩
  have hf1 : om (f * (ω / Real.pi)) 1 1 = f * ω := by rw [hfreq, hom]
  have L1 := hLag 1
  have E1 := hEm 1
  have J1 := hJm 1
  have P1 := hP 1
  rw [hy1.1, hy1.2, hx1.1, hx1.2, hf1, hom] at L1 E1
  rw [hy1.1, hy1.2, hx1.1, hx1.2] at J1
  rw [hy1.2, hx1.2] at P1
  refine ⟨L1, fun t => ?_, P1, E1, J1, by rw [J1]⟩
  have ev := hev 1 t
  rw [hy1.1, hy1.2, hx1.1, hx1.2, hf1, hom] at ev
  rw [ev]
  exact ⟨rfl, rfl⟩

/-! ## c2: the card's test, `ω̃₂²/ω̃₁² = 5/2 ≠ 4` (the instance `n = 2`, `L = π`, `v = 1`, `Ω₀ = 1`)
of the identity in `electric_form_not_unique` -/

example : restSpectrum 1 Real.pi 1 2 ^ 2 / restSpectrum 1 Real.pi 1 1 ^ 2 = 5 / 2 ∧
    (5 / 2 : ℝ) ≠ 4 := by
  have h : ∀ n : ℕ+, restSpectrum 1 Real.pi 1 n ^ 2 = (n : ℝ) ^ 2 + 1 := by
    intro n
    unfold restSpectrum
    rw [Real.sq_sqrt (by positivity)]
    simp only [om]
    field_simp
  refine ⟨?_, by norm_num⟩
  rw [h, h]
  norm_num

/-! ## c2: the hypotheses of the general statements can all hold (members) -/

example : FormTargets (2 / Real.pi * Real.pi / 2) (om 1 Real.pi) :=
  (select_form_electric Real.pi_pos (by positivity) one_pos).1

example : FormTargets (2 / Real.pi * Real.pi / 2) (restSpectrum 1 Real.pi 1) :=
  (electric_form_not_unique Real.pi_pos (by positivity) one_pos one_pos).1
