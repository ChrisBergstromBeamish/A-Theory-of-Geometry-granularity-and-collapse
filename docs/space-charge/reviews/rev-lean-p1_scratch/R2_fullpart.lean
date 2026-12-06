/-! # REV-LEAN-P1, scratch part 1: members of each class, the cards' tests again, the axioms

Nothing here is a claim of the theory. Each `example` or `theorem` shows that a statement's
hypotheses can all hold, on a member written by the reviewer, where possible one on which the
conclusion has content. -/

open Matrix Patterns.Analysis.Electric Patterns.Spaces Patterns.Spaces.Charge

namespace RevLeanP1

/-! ## c4 `turning_const_of_whole` -/

/-- A member on readings that are not real numbers (a plane of readings), value three steps. The
turning is constant by construction: the conclusion has no content on it. -/
example (s : ℝ) (hs : 0 < s) : ∀ x ∈ (Set.univ : Set (ℝ × ℝ)), ∀ y ∈ (Set.univ : Set (ℝ × ℝ)),
    (fun _ : ℝ × ℝ => (3 : ℝ) * s) x = (fun _ : ℝ × ℝ => (3 : ℝ) * s) y :=
  turning_const_of_whole isPreconnected_univ hs continuousOn_const
    (fun _ _ => ⟨3, by norm_num⟩)

/-- Content (the card's test, "a jump is excluded"): a whole turning that steps from `0` to `s`
inside an interval of readings does not change continuously there, for every step `s > 0`. -/
theorem jump_excluded (s : ℝ) (hs : 0 < s) :
    ¬ ContinuousOn (fun t : ℝ => if t < 1 then (0 : ℝ) else s) (Set.Icc 0 2) := by
  intro hc
  have hw : ∀ x ∈ Set.Icc (0 : ℝ) 2,
      ∃ n : ℤ, (fun t : ℝ => if t < 1 then (0 : ℝ) else s) x = (n : ℝ) * s := by
    intro x _
    by_cases h : x < 1
    · exact ⟨0, by simp [h]⟩
    · exact ⟨1, by simp [h]⟩
  have h := turning_const_of_whole isPreconnected_Icc hs hc hw 0 ⟨le_rfl, by norm_num⟩ 2
    ⟨by norm_num, le_rfl⟩
  norm_num at h
  linarith

/-! ## c5 `fixed_of_rowspan`, `needed_of_dual` -/

/-- A member with content: two constants, two observations with rows `(1, 1)` and `(1, −1)`;
the weights `1/2, 1/2` give the unit vector of the first constant, so two values of the constants
that agree on both observations agree on the first constant (they need not agree anywhere else
a priori). -/
example (θ θ' : Fin 2 → ℝ) (h0 : ![(1 : ℝ), 1] ⬝ᵥ θ = ![(1 : ℝ), 1] ⬝ᵥ θ')
    (h1 : ![(1 : ℝ), -1] ⬝ᵥ θ = ![(1 : ℝ), -1] ⬝ᵥ θ') : θ 0 = θ' 0 := by
  refine fixed_of_rowspan (Finset.univ : Finset (Fin 2))
    (fun a => if a = 0 then ![(1 : ℝ), 1] else ![(1 : ℝ), -1]) (fun _ => (1 / 2 : ℝ)) 0 ?_ θ θ' ?_
  · funext y
    fin_cases y <;> simp [Fin.sum_univ_two] <;> norm_num
  · intro a _
    fin_cases a
    · simpa using h0
    · simpa using h1

/-- A member with an infinite set of observations: every observation `a : ℕ` reads only the
first constant (row `(a, 0)`); the second constant is not fixed by all of them together. -/
example (θ : Fin 2 → ℝ) : ∃ θ' : Fin 2 → ℝ,
    (∀ a ∈ (Set.univ : Set ℕ), ![(a : ℝ), 0] ⬝ᵥ θ' = ![(a : ℝ), 0] ⬝ᵥ θ) ∧ θ' 1 ≠ θ 1 :=
  needed_of_dual Set.univ (fun a : ℕ => ![(a : ℝ), 0]) ![0, 1]
    (fun a _ => by simp [dotProduct, Fin.sum_univ_two]) 1 (by simp) θ

/-- G2 and G6: the library's earlier form, `Pilot.Lin.coord_fixed_of_combination` (Lemma 2 of
`Pilot.P.Lemmas`: rational rows and weights, every observation of a finite type, agreement on the
rows with a nonzero weight), is an instance of `fixed_of_rowspan`. -/
theorem lemma2_is_instance {ι κ : Type*} [Fintype ι] [DecidableEq ι] [Fintype κ]
    (rows : κ → ι → ℚ) (w : κ → ℚ) (x : ι)
    (hw : ∀ y, ∑ a, w a * rows a y = if y = x then 1 else 0) (θ θ' : ι → ℝ)
    (hag : ∀ a, w a ≠ 0 → Pilot.Lin.dot (rows a) θ = Pilot.Lin.dot (rows a) θ') :
    θ x = θ' x := by
  classical
  refine fixed_of_rowspan (Finset.univ.filter fun a => w a ≠ 0)
    (fun a y => (rows a y : ℝ)) (fun a => (w a : ℝ)) x ?_ θ θ' ?_
  · funext y
    have h := congrArg (fun q : ℚ => (q : ℝ)) (hw y)
    simp only [Rat.cast_sum, Rat.cast_mul] at h
    rw [Finset.sum_apply]
    simp only [Pi.smul_apply, smul_eq_mul]
    rw [Finset.sum_filter_of_ne (p := fun a => w a ≠ 0) (by
      intro a _ ha hw0
      apply ha
      simp [hw0])]
    rw [h, Pi.single_apply]
    split_ifs <;> simp
  · intro a ha
    simp only [Finset.mem_filter, Finset.mem_univ, true_and] at ha
    exact hag a ha

/-! ## c3 `mirror_modal` -/

/-- A second map of the class besides the mirror of the two values: the exchange of the two
values. -/
def swap2 (x : ℝ × ℝ) : ℝ × ℝ := (x.2, x.1)

lemma swap2_eps (x y : ℝ × ℝ) : eps (swap2 x) (swap2 y) = -eps x y := by
  simp only [swap2, eps]; ring

lemma swap2_nsq (x : ℝ × ℝ) : nsq (swap2 x) = nsq x := by
  simp only [swap2, nsq]; ring

lemma om_one : om 1 Real.pi 1 = 1 := by
  simp only [om, PNat.one_coe, Nat.cast_one]
  field_simp

/-- The lowest circular wave of the Form at `L = π`, `v = 1`, inertia `1`: energy `1`, turning `1`. -/
noncomputable def circ : ModalState 1 1 Real.pi :=
  ⟨firstMode (1, 0), firstMode (0, 1), (firstMode_readings 1 (om 1 Real.pi) (1, 0) (0, 1)).2.1⟩

lemma circ_E : electricEnergy circ = 1 := by
  have h := (firstMode_readings 1 (om 1 Real.pi) (1, 0) (0, 1)).2.2.1
  show spectralEnergy 1 (om 1 Real.pi) (firstMode (1, 0)) (firstMode (0, 1)) = 1
  rw [h, om_one]
  simp [modeEnergy, nsq]
  norm_num

lemma circ_J : electricJ circ = 1 := by
  have h := (firstMode_readings 1 (om 1 Real.pi) (1, 0) (0, 1)).2.2.2
  show spectralJ 1 (firstMode (1, 0)) (firstMode (0, 1)) = 1
  rw [h]
  simp [modeJ, eps]

/-- Content: the exchange of the two values sends the circle of turning `1` and energy `1` to a
wave of turning `−1` and energy `1`. -/
example : ∃ y : ModalState 1 1 Real.pi, electricJ y = -1 ∧ electricEnergy y = 1 := by
  obtain ⟨y, -, hJ, hE⟩ := mirror_modal swap2 swap2_eps swap2_nsq circ
  exact ⟨y, by rw [hJ, circ_J], by rw [hE, circ_E]⟩

/-! ## c1 `clockChange_modal` -/

/-- Content: on every clock rate `f > 0`, the circle above is read with energy `f` and turning `1`
(for `f ≠ 1` the energy changes and the turning does not). -/
example (f : ℝ) (hf : 0 < f) :
    ∃ y : ModalState (1 / f) (f * 1) Real.pi, electricEnergy y = f ∧ electricJ y = 1 := by
  obtain ⟨y, -, -, -, -, -, -, -, hE, hJ, -⟩ := clockChange_modal hf 0 circ
  exact ⟨y, by rw [hE, circ_E, mul_one], by rw [hJ, circ_J]⟩

/-- Whichever clock the answer to b5 names, if it runs at a positive rate `g` against `t`, the
statement applies with that rate; for instance the rate `f/γ` of a clock in motion. -/
example (f γ : ℝ) (hf : 0 < f) (hγ : 0 < γ) :
    ∃ y : ModalState (1 / (f / γ)) (f / γ * 1) Real.pi,
      electricEnergy y = f / γ ∧ electricJ y = 1 := by
  obtain ⟨y, -, -, -, -, -, -, -, hE, hJ, -⟩ := clockChange_modal (div_pos hf hγ) 0 circ
  exact ⟨y, by rw [hE, circ_E, mul_one], by rw [hJ, circ_J]⟩

/-! ## c2 -/

/-- `formTargets_of_spectrum` on a spectrum that is not the Form's: every frequency equal. The
targets T1 to T9 hold; they do not ask the frequencies to differ. -/
example : FormTargets 1 (fun _ : ℕ+ => (1 : ℝ)) :=
  formTargets_of_spectrum one_pos one_pos (fun _ => le_rfl)

/-- And on the spectrum `ω_n = n²` (a dispersion `k²`, as in SEL-01's first-order comparison). -/
example : FormTargets 1 (fun n : ℕ+ => ((n : ℕ) : ℝ) ^ 2) := by
  refine formTargets_of_spectrum one_pos (by simp) (fun n => ?_)
  have h : (1 : ℝ) ≤ ((n : ℕ) : ℝ) := by exact_mod_cast n.pos
  simp only [PNat.one_coe, Nat.cast_one, one_pow]
  nlinarith

/-- `select_form_electric` at other constants. -/
example : FormTargets (3 * 2 / 2) (om 5 2) :=
  (select_form_electric (by norm_num) (by norm_num) (by norm_num)).1

/-- `electric_form_not_unique`: the card's test again, `ω̃₂²/ω̃₁² = 5/2` at `L = π`, `v = 1`,
`Ω₀ = 1`, from the statement's own identity, and a second instance `n = 3`, `L = 1`, `v = 1`,
`Ω₀ = π`: `ω̃₃² − 9ω̃₁² = −8π² ≠ 0`. -/
example : restSpectrum 1 Real.pi 1 2 ^ 2 = (5 / 2) * restSpectrum 1 Real.pi 1 1 ^ 2 := by
  have h := (electric_form_not_unique Real.pi_pos one_pos one_pos one_pos).2.2.1 2
  have h1 : restSpectrum 1 Real.pi 1 1 ^ 2 = 2 := by
    unfold restSpectrum
    rw [Real.sq_sqrt (by positivity), om_one]
    norm_num
  rw [h1] at h ⊢
  norm_num at h ⊢
  linarith

example : restSpectrum 1 1 Real.pi 3 ^ 2 - ((3 : ℕ+) : ℝ) ^ 2 * restSpectrum 1 1 Real.pi 1 ^ 2 =
    -8 * Real.pi ^ 2 := by
  rw [(electric_form_not_unique one_pos one_pos one_pos Real.pi_pos).2.2.1 3]
  norm_num

end RevLeanP1

/-! ## The axioms of every declaration LEAN-P1 added -/

#print axioms PureMath.eq_of_isPreconnected_of_mem_zmultiples
#print axioms PureMath.coord_eq_of_sum_rows
#print axioms PureMath.exists_agree_ne_of_dual
#print axioms PureMath.coord_fixed_iff_mem_span
#print axioms Patterns.Spaces.turning_const_of_whole
#print axioms Patterns.Spaces.fixed_of_rowspan
#print axioms Patterns.Spaces.needed_of_dual
#print axioms Patterns.Spaces.Charge.mirror_modal
#print axioms Patterns.Spaces.Charge.evolveMode_clock
#print axioms Patterns.Spaces.Charge.clockChange_modal
#print axioms Patterns.Spaces.Charge.firstMode_readings
#print axioms Patterns.Spaces.Charge.formTargets_of_spectrum
#print axioms Patterns.Spaces.Charge.select_form_electric
#print axioms Patterns.Spaces.Charge.electric_form_not_unique
#print axioms RevLeanP1.jump_excluded
#print axioms RevLeanP1.lemma2_is_instance
/-! # REV-LEAN-P1, scratch part 2: the corrected copies elaborate; the optional statement RLP1-S1

This part follows the three modules with every COMMENT ONLY correction applied (copies made by
`corrections.py check`, never written into the root). Then the optional statement RLP1-S1, as it
would be added to `Patterns.Spaces.Charge` after `formTargets_of_spectrum`, with a member. -/

namespace Patterns.Spaces.Charge

open Patterns.Analysis.Electric

/-- **The energy controls every mode** (the control SEL-01 asks of the energy as a norm of the
state: section 1, Inputs, "the energy is a conserved norm of the state that controls the
displacement"; added beside target T7 of `FormTargets`).

In words: for every positive inertia `μ` and every spectrum `ω` whose lowest frequency is positive
and least, modal data of finite energy `E` have, at every mode `n`, `μ ω_1² |X_n|² ≤ 2E` and
`μ |V_n|² ≤ 2E`: the energy bounds every displacement and every velocity.

Pseudo code: each mode's energy is not negative, so it is at most the sum (`Summable.le_tsum`);
`ω_1² ≤ ω_n²`; the two terms of the mode's energy are not negative.

Hypotheses: `hμ`, `h1`, `hle` as in `formTargets_of_spectrum` (the inertia: P6, UNTRACED, on the
Form; the spectrum: mathematics); `hX`: the data have finite energy (the carrier).

Class: GENERAL (every positive inertia, every such spectrum, every wave of finite energy, every
mode). Gate: G3 passes the number test (the `2` and the square are produced by the mathematics); G4
no place singled out. Established physics: none touched. Einstein's objects: none tested. -/
theorem energy_controls_modes {μ : ℝ} (hμ : 0 < μ) {ω : ℕ+ → ℝ} (h1 : 0 < ω 1)
    (hle : ∀ n, ω 1 ≤ ω n) (X V : ℕ+ → ℝ × ℝ) (hX : FiniteEnergy μ ω X V) (n : ℕ+) :
    μ * ω 1 ^ 2 * nsq (X n) ≤ 2 * spectralEnergy μ ω X V ∧
      μ * nsq (V n) ≤ 2 * spectralEnergy μ ω X V := by
  have hs : Summable fun m => modeEnergy μ (ω m) (X m) (V m) := hX
  have hnn : ∀ m, 0 ≤ modeEnergy μ (ω m) (X m) (V m) := fun m => energy_nonneg hμ.le _ _ _
  have hle_n : modeEnergy μ (ω n) (X n) (V n) ≤ spectralEnergy μ ω X V :=
    hs.le_tsum n (fun m _ => hnn m)
  have hX2 : 0 ≤ nsq (X n) := by unfold nsq; positivity
  have hV2 : 0 ≤ nsq (V n) := by unfold nsq; positivity
  have hω : ω 1 ^ 2 ≤ ω n ^ 2 := by nlinarith [hle n]
  unfold modeEnergy at hle_n
  constructor
  · nlinarith [mul_le_mul_of_nonneg_left hω (mul_nonneg hμ.le hX2)]
  · nlinarith [mul_nonneg hμ.le (mul_nonneg (sq_nonneg (ω n)) hX2)]

end Patterns.Spaces.Charge

namespace RevLeanP1

open Patterns.Analysis.Electric Patterns.Spaces.Charge

/-- A member of RLP1-S1 with content: the Form at `L = π`, `v = 1`, inertia `1`, the lowest
circular wave of energy `1`: its first displacement `(1, 0)` has `μ ω_1² |X_1|² = 1 ≤ 2`. -/
example : (1 : ℝ) * om 1 Real.pi 1 ^ 2 * nsq (firstMode (1, 0) 1) ≤
    2 * spectralEnergy 1 (om 1 Real.pi) (firstMode (1, 0)) (firstMode (0, 1)) :=
  (energy_controls_modes one_pos (om_pos one_pos Real.pi_pos 1) (om_ge one_pos Real.pi_pos)
    (firstMode (1, 0)) (firstMode (0, 1))
    (firstMode_readings 1 (om 1 Real.pi) (1, 0) (0, 1)).2.1 1).1

end RevLeanP1

#print axioms Patterns.Spaces.Charge.energy_controls_modes
#print axioms Patterns.Spaces.Charge.clockChange_modal
#print axioms Patterns.Spaces.Charge.formTargets_of_spectrum
#print axioms Patterns.Spaces.turning_const_of_whole
#print axioms PureMath.coord_fixed_iff_mem_span
