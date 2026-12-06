
## RLP1-S1 · `Patterns\Spaces\Charge.lean` · after `formTargets_of_spectrum` · STATEMENT, OPTIONAL (adds a theorem; changes none)

Why: target T7 of `FormTargets` is called "the energy is a norm" and states definiteness only; SEL-01 (section 1, Inputs) asks of the energy "a conserved norm of the state that controls the displacement". This adds the control, for every positive inertia and every spectrum with a positive least lowest frequency. Not needed by any verdict; RLP1-08 (a) is enough without it. Compiled by the reviewer in place, inside a copy of the module with every comment correction applied (`rev-lean-p1_scratch\R3.lean`); `#print axioms`: propext, Classical.choice, Quot.sound. Apply after RLP1-01 to RLP1-11. Two replacements.

Old text (1 of 2):

````text
    exact signed_return_iff _ s hs
````

New text (1 of 2):

````text
    exact signed_return_iff _ s hs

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
````

Old text (2 of 2):

````text
#print axioms Patterns.Spaces.Charge.formTargets_of_spectrum
````

New text (2 of 2):

````text
#print axioms Patterns.Spaces.Charge.formTargets_of_spectrum
#print axioms Patterns.Spaces.Charge.energy_controls_modes
````
