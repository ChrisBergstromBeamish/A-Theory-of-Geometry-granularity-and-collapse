# REV-LEAN-P1 corrections, the list alone, for the next Lean writer of `LEAN\patterns\`

*REV-LEAN-P1, 4 December 2026. Review: `docs\space-charge\reviews\REV-LEAN-P1.md`. Scratch: `docs\space-charge\reviews\rev-lean-p1_scratch\`.*

RLP1-01 to RLP1-11 (16 replacements) are COMMENT ONLY (docstrings; no statement, no proof). Each old text is found exactly once in its live file (checked by `rev-lean-p1_scratch\corrections.py check`, which also checks that every statement hash is unchanged after all of them: `RESULT: PASS`), and the three modules with all of them applied compile (scratch R2, no error). Apply in the order given. Paths are under the root.

At the end, RLP1-S1 is the one STATEMENT correction, and it is OPTIONAL: it adds a theorem after `formTargets_of_spectrum` and changes no statement; it was compiled by the reviewer in place (scratch R3, no error, Lean's three standard axioms). It is for the controlling session to take or leave; no verdict depends on it.

None of these weakens a statement: there is no weakening correction for the author. No Codex core is needed for any of them (the optional cores are in the review, section 7, item 12).

## RLP1-01 · `Patterns\Math\SpaceChargeMath.lean` · module docstring

Why: `tools\verify_codex_lean.py` FAILS on the placed file (its forbidden-token check reads the words of this docstring); the title names a physical attribute in a file of pure mathematics.

Old text:

````text
# Pure mathematics for the cards c4 and c5 of the electric charge space
````

New text:

````text
# Pure mathematics for the cards c4 and c5 of `space-charge`
````

## RLP1-01 · `Patterns\Math\SpaceChargeMath.lean` · module docstring

Why: (second half of RLP1-01)

Old text:

````text
Certified: no `sorry`, `admit`, axiom declaration or `native_decide`; `#print axioms` below shows
````

New text:

````text
Certified: `tools\verify_codex_lean.py` passes on this file against the frozen file (no proof left
open, no axiom declaration, no decision by compiled code); `#print axioms` below shows
````

## RLP1-02 · `Patterns\Spaces\Common.lean` · turning_const_of_whole

Why: `hJ` carries no label.

Old text:

````text
* `hJ`: the turning changes continuously over `S`: the hypothesis under test (the statement says
  what follows if it holds).
````

New text:

````text
* `hJ`: the turning changes continuously over `S`: the hypothesis under test (the statement says
  what follows if it holds). Its label: on K_Q, DERIVED on the Form (P1 to P4 and P6, UNTRACED,
  selected): between collapses the turning is the same at every reading (the SPEC, 3.3; cards A.15,
  A.17); on the six other spaces, whose Forms are prose only (GEO-X-15), not yet written.
````

## RLP1-03 · `Patterns\Spaces\Common.lean` · turning_const_of_whole

Why: Physics instruction 8: the premise of established physics it touches is not named.

Old text:

````text
Class: GENERAL (every internal space, every topological space of readings, every preconnected set
of readings, every positive step, every turning).
````

New text:

````text
The premise of established physics it touches: that a charge keeps its value by a law of
conservation of its own (a continuity equation). Here, with whole steps from the standing-wave axiom
(AXIOM), a whole turning that changes continuously keeps its value by mathematics alone; no law of
conservation is added.

Class: GENERAL (every internal space, every topological space of readings, every preconnected set
of readings, every positive step, every turning).
````

## RLP1-04 · `Patterns\Spaces\Common.lean` · fixed_of_rowspan

Why: G2: the search is not recorded, and the library's earlier form is not named; "A.116 to A.123 ... do inline ... each is an instance" is not exact (A.116 to A.120 call a lemma; A.121 to A.123 are the other form, as `needed_of_dual` says).

Old text:

````text
Class: GENERAL (every set of constants, every finite set of observations, every family of rows,
every constant). Gate: G3 passes the number test; G4 no place singled out. Its common case is the
step that the cards A.116 to A.123 of the electric article do inline (A.116: the voltage row fixes
`κ_Q`); each is an instance. Einstein's objects: none tested. -/
````

New text:

````text
Class: GENERAL (every set of constants, every finite set of observations, every family of rows,
every constant). Gate: G3 passes the number test; G4 no place singled out. G2, the search: the
library's earlier form is `Pilot.Lin.coord_fixed_of_combination` (`Pilot.P.Lemmas`, Lemma 2:
rational rows and weights, every observation of a finite type, agreement on the rows with a nonzero
weight), an instance of this statement with `A` the observations of nonzero weight; the cards A.116
to A.120 of the electric article call it (A.116: the voltage row fixes `κ_Q`), so each is an
instance of this statement through it. The cards A.121 to A.123 are of another form (see
`needed_of_dual`). Einstein's objects: none tested. -/
````

## RLP1-05 · `Patterns\Spaces\Common.lean` · needed_of_dual

Why: G2: the library's earlier form is not named; "do inline" is not exact.

Old text:

````text
Its common case is the step that the cards A.113 to A.115 of the electric article do
inline (`L_Q`, `v_Q`, `α_Q` not fixed by the observations on file),
````

New text:

````text
Its common case is the step that the cards A.113 to A.115 of the electric article do
(`L_Q`, `v_Q`, `α_Q` not fixed by the observations on file) through `Pilot.P.Constants.fits_shift`
(on `Pilot.Lin.dot_add_of_qdot_zero`) and `Pilot.Lin.add_toReal_ne`, the library's earlier form of
this statement with a rational vector `v` (G2, the search),
````

## RLP1-06 · `Patterns\Spaces\Charge.lean` · mirror_modal

Why: Physics instruction 8: the premise of established physics it touches is not named.

Old text:

````text
Class: GENERAL (every map with the two conditions, every modal wave, every value of `μ`, `v`, `L`).
````

New text:

````text
The premise of established physics it touches: that a particle and its antiparticle carry opposite
charges at the same amount of energy as a property of the laws, with no wave of an internal space
behind it. Here the opposite turning at the same energy is mathematics on the Form, for every map
with the two conditions; whether a map of the class is the antiparticle is AS-P11 (UNTRACED,
question b6).

Class: GENERAL (every map with the two conditions, every modal wave, every value of `μ`, `v`, `L`).
````

## RLP1-07 · `Patterns\Spaces\Charge.lean` · clockChange_modal

Why: (a) Why the inertia read on `t` is `μ/f` is not said.

Old text:

````text
`y` of the Form with inertia `μ/f`, speed `f v` and the same length `L`, with the same
displacements and every velocity multiplied by `f`. Then, at every mode `n`:
````

New text:

````text
`y` of the Form with inertia `μ/f`, speed `f v` and the same length `L`, with the same
displacements and every velocity multiplied by `f`. The inertia `μ/f` and the speed `f v` are those
of the action of P3 written on `t`: with `dτ_Q = f dt` and every velocity on `t` equal to `f` times
its velocity on `τ_Q`, `S_Q = ∫ ℒ dτ_Q = ∫ (f ℒ) dt`, and `f ℒ` is the Lagrangian of the Form with
inertia `μ/f` and frequencies `f ω_n` (the third conjunct below; a change of variable, mathematics).
Then, at every mode `n`:
````

## RLP1-07 · `Patterns\Spaces\Charge.lean` · clockChange_modal

Why: (b) The evolution conjunct holds for a rate that is the same over the interval; not said.

Old text:

````text
* the free evolution over `t` is the evolution over `τ_Q = f t` (displacements equal, velocities
  multiplied by `f`);
````

New text:

````text
* the free evolution over `t` is the evolution over `τ_Q = f t` (displacements equal, velocities
  multiplied by `f`), for a rate `f` that is the same over the interval of evolution (a rate that
  changes along the interval, `τ_Q = ∫ f dt`, is not stated here; the other conjuncts are readings
  at one moment and hold with the rate of that moment);
````

## RLP1-07 · `Patterns\Spaces\Charge.lean` · clockChange_modal

Why: (c) That the statement covers every answer to b5 with a positive rate is not said; and "every pair of clocks" picks no case but reads as one under the number test: "every clock `τ_Q` so related to `t`".

Old text:

````text
The statement above is the mathematics, for every `f > 0` and every pair of clocks so
related.
````

New text:

````text
The statement above is the mathematics, for every `f > 0` and every clock `τ_Q` so
related to `t`: it holds whichever clock b5's answer names, provided that clock runs at a positive rate
against `t` (for the particle's own clock when it moves, the rate `f/γ` of `moving_observer_reads`,
Part I's `General/Motion.lean`).
````

## RLP1-07 · `Patterns\Spaces\Charge.lean` · clockChange_modal

Why: (d) Physics instruction 8: the premise of established physics it touches is not named.

Old text:

````text
and the statement adds that the turning and the charge are read unchanged; that reading
is conditional on b5's answer.
````

New text:

````text
and the statement adds that the turning and the charge are read unchanged; that reading
is conditional on b5's answer.

The premise of established physics it touches (the SPEC's block "Exactly where this goes against
established physics"; Einstein–Maxwell, IMPORT): charge enters the source of gravity only through an
energy set by `q`. On the Form, with P5 a definition, the turning and the charge are read the same on
every clock while the energy of the electric wave, which `q` does not set (cards A.43, A.48), is read
`f` times; the burden is on the premise. The observation that could decide is the SPEC's DO-8; none
is on file. Agreement with the textbook statement that charge is the same for every observer is not
a result.
````

## RLP1-08 · `Patterns\Spaces\Charge.lean` · FormTargets

Why: (a) T7 is called "a norm" and states definiteness only.

Old text:

````text
* (T7) the energy is a norm: it is not negative, and it is zero only for the zero wave;
````

New text:

````text
* (T7) the energy is not negative, and it is zero only for the zero wave (definiteness; that its
  square root is a norm of the modal data, and that it bounds each displacement,
  `μ ω_1² |X_n|² ≤ 2E`, are not stated in `FormTargets`);
````

## RLP1-08 · `Patterns\Spaces\Charge.lean` · FormTargets

Why: (b) Which targets are SEL-01's `Meets` and which are not is not said.

Old text:

````text
The selector's target "the free reading uses only electric data" is met by construction: every
target reads the electric modal data alone. -/
````

New text:

````text
The selector's target "the free reading uses only electric data" is met by construction: every
target reads the electric modal data alone. Against SEL-01's `Meets`: T3 and T4 ask more (every
positive energy, where `Meets` asks one; every real turning, where `Meets` asks a finite list of
relative readings); T5, T6 and T7 are its persistence, its bound and the definiteness of its norm;
T1 and T2 are the setting (the lowest frequency of the bound; a mode alone stands); T8 and T9 are
not in `Meets`: they are the card's targets A.53 and A.56 (the SPEC, card c2), mathematics on the
turn with no axiom applied. -/
````

## RLP1-09 · `Patterns\Spaces\Charge.lean` · formTargets_of_spectrum

Why: G2: the search is not recorded in the docstring.

Old text:

````text
the mathematics); G4 no place singled out. Einstein's objects: none tested. -/
theorem formTargets_of_spectrum
````

New text:

````text
the mathematics); G4 no place singled out. G2, the search: no result of the library states these
targets on a spectrum other than `nπv/L` (cards A.17, A.43 and A.53 are stated on `ModalState`,
whose spectrum is `om v L`); at that spectrum, with `0 < μ`, `0 < v` and `0 < L`, T5, T6 and T8
give those cards' statements, read on `spectralEnergy` and `spectralJ` (A.43's middle bound is
inside T6's proof). Einstein's objects: none tested. -/
theorem formTargets_of_spectrum
````

## RLP1-10 · `Patterns\Spaces\Charge.lean` · select_form_electric

Why: The profile is said to be "on [0, L]"; the statement (as card A.6) takes it on the whole line.

Old text:

````text
every nonzero
twice-differentiable profile on `[0, L]` that vanishes at both ends and solves `−X'' = λ X` has
````

New text:

````text
every
twice-differentiable profile that solves `−X'' = λ X` on the whole line (as card A.6 takes it; a
solution on `[0, L]` extends to one), vanishes at both ends and is not zero somewhere on `[0, L]` has
````

## RLP1-11 · `Patterns\Spaces\Charge.lean` · electric_form_not_unique

Why: The observation that would decide between the two Forms, named in SEL-01, is not given.

Old text:

````text
so candidate
5 is not the Form at any value of the constants.
````

New text:

````text
so candidate
5 is not the Form at any value of the constants. The observation that would decide between them
(SEL-01, section 1, candidate 5, quoting the premise audit's Appendix D): "the ratios ω_n/ω_1 = n
of an identified electric mode spectrum".
````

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
