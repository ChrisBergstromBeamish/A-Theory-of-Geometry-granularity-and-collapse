import Mathlib
import Patterns.Analysis.Electric
import Patterns.Analysis.Spectra

/-!
# The electric charge space K_Q: the mirror (card c3), the clock change (card c1), and the
# selection of the Form (card c2), each over every wave of the space

Cards c3, c1 and c2 of `docs\space-charge\SPEC.md` (list (c)), in the general case: every modal
wave of the electric Form (`Patterns.Analysis.Electric.ModalState`, at every value of its
constants), every map of the value plane that meets the stated conditions, every clock rate, every
spectrum. The physical premises are not inside the statements: each enters as a named hypothesis
or is named in the docstring with its label (DERIVED, OBSERVED, EXPLANATION, HINT, IMPORT,
UNTRACED, AXIOM, DEFINITION).

The carrier is the modal data of the electric wave at one reading of its clock `τ_Q`: for each mode
`n ≥ 1` a displacement `X n` and a velocity `V n` in the value plane, with summable modal energy
(`ModalState`). That these modal sums equal the integrals over the line `[0, L_Q]` is card A.12 of
the electric article for `C¹` data; for every wave of finite energy it is the gap
`W.TRACE.QCFIGE` (SEL-01, section 2, pseudo code line 13; the SPEC's question b3 concerns the same
modal sums).

Names: `L` is the length `L_Q` of the electric line, `v` its wave speed `v_Q`, `α` its constant
`α_Q` (the names the electric Lean already uses); `L` here is not the length `2G𝓜/C²` of Part I.

No statement here uses a number other than one the mathematics produces, and none singles out a
place. None tests any of Einstein's objects (his test, his one fixed number, a solution of his
equations).
-/

namespace Patterns.Spaces.Charge

open Real Patterns.Analysis.Electric

/-! ## Card c3: the mirror of the value plane -/

/-- **Card c3, `mirror_modal`** (`docs\space-charge\SPEC.md`, points 2.5 and 3.5).

In words: let `M` be any map of the electric value plane that reverses the area form
(`ε(M x, M y) = −ε(x, y)`) and keeps the squared length (`|M x|² = |x|²`). For every modal wave `x`
of the electric Form, applying `M` to the displacement and the velocity of every mode gives again a
modal wave of the Form (its energy is finite), whose turning is the negative of `x`'s and whose
energy is `x`'s: `J_Q(M x) = −J_Q(x)`, `E_Q(M x) = E_Q(x)`. With the definition `q = κ_Q J_Q`
(P5), the mirror reverses the charge and keeps the energy.

The mirror of the two values, `(a, b) ↦ (a, −b)`, meets both conditions: card A.31,
`Patterns.Finite.Algebra.reflection_reverses` (its `eps` and `sq2` are this file's `eps` and `nsq`,
the same formulas).

Pseudo code (the card's): the conditions on `M` on each mode (A.31 for the mirror of the two
values); the energies equal term by term, so the energy is finite; the turnings negated term by
term, `tsum_neg`.

Hypotheses and their labels:
* `hε`, `hn`: the two conditions on `M`: mathematics (met by the mirror of the two values, A.31).
* `x`: a modal wave of the electric Form at any constants (the Form: P1 to P4 and P6, UNTRACED,
  selected; SEL-01).
The reading of `M` as the antiparticle is AS-P11 (UNTRACED) and is NOT a hypothesis here; it waits
on the SPEC's question b6.

The premise of established physics it touches: that a particle and its antiparticle carry opposite
charges at the same amount of energy as a property of the laws, with no wave of an internal space
behind it. Here the opposite turning at the same energy is mathematics on the Form, for every map
with the two conditions; whether a map of the class is the antiparticle is AS-P11 (UNTRACED,
question b6).

Class: GENERAL (every map with the two conditions, every modal wave, every value of `μ`, `v`, `L`).
Gate: G3 passes the number test; G4 no place singled out. Einstein's objects: none tested. -/
theorem mirror_modal {μ v L : ℝ} (M : ℝ × ℝ → ℝ × ℝ)
    (hε : ∀ x y, eps (M x) (M y) = -eps x y) (hn : ∀ x, nsq (M x) = nsq x)
    (x : ModalState μ v L) :
    ∃ y : ModalState μ v L, (∀ n, y.X n = M (x.X n) ∧ y.V n = M (x.V n)) ∧
      electricJ y = -electricJ x ∧ electricEnergy y = electricEnergy x := by
  have hE : ∀ n, modeEnergy μ (om v L n) (M (x.X n)) (M (x.V n)) =
      modeEnergy μ (om v L n) (x.X n) (x.V n) := by
    intro n
    simp only [modeEnergy, hn]
  have hJ : ∀ n, modeJ μ (M (x.X n)) (M (x.V n)) = -modeJ μ (x.X n) (x.V n) := by
    intro n
    simp only [modeJ, hε]
    ring
  have hs : Summable fun n => modeEnergy μ (om v L n) (M (x.X n)) (M (x.V n)) := by
    simp_rw [hE]
    exact x.summable
  refine ⟨⟨fun n => M (x.X n), fun n => M (x.V n), hs⟩, fun n => ⟨rfl, rfl⟩, ?_, ?_⟩
  · show (∑' n, modeJ μ (M (x.X n)) (M (x.V n))) = -∑' n, modeJ μ (x.X n) (x.V n)
    simp_rw [hJ]
    exact tsum_neg
  · show (∑' n, modeEnergy μ (om v L n) (M (x.X n)) (M (x.V n))) =
      ∑' n, modeEnergy μ (om v L n) (x.X n) (x.V n)
    simp_rw [hE]

/-! ## Card c1: a change of clock -/

/-- One mode, any frequency: the free evolution of the mode of frequency `f ω` and velocity `f V`
over `t` is the evolution of the mode of frequency `ω` and velocity `V` over `f t`, with the
velocity multiplied by `f`. A lemma inside `clockChange_modal`. -/
lemma evolveMode_clock {f : ℝ} (hf : f ≠ 0) (ω t : ℝ) (X V : ℝ × ℝ) :
    evolveMode (f * ω) t X (f • V) =
      ((evolveMode ω (f * t) X V).1, f • (evolveMode ω (f * t) X V).2) := by
  have h1 : f * ω * t = ω * (f * t) := by ring
  have h2 : ∀ a : ℝ, sin (ω * (f * t)) / (f * ω) * (f * a) = sin (ω * (f * t)) / ω * a := by
    intro a
    rcases eq_or_ne ω 0 with h | h
    · simp [h]
    · field_simp
  simp only [evolveMode, Prod.smul_mk, Prod.smul_fst, Prod.smul_snd, smul_eq_mul, h1, h2]
  refine Prod.ext (Prod.ext ?_ ?_) (Prod.ext ?_ ?_) <;> simp only <;> ring

/-- **Card c1, `clockChange_modal`** (`docs\space-charge\SPEC.md`, points 2.12 and 3.12; it
replaces the one-mode card A.131, `Q.S4.clock`, which it contains mode by mode).

In words: let the electric wave keep time by its clock `τ_Q`, and let another clock `t` be related
to it by `dτ_Q = f dt` with a clock rate `f > 0` (CU-E1). A modal wave `x` of the electric Form with
inertia `μ`, speed `v` and length `L` on the clock `τ_Q` is, read on the clock `t`, the modal wave
`y` of the Form with inertia `μ/f`, speed `f v` and the same length `L`, with the same
displacements and every velocity multiplied by `f`. The inertia `μ/f` and the speed `f v` are those
of the action of P3 written on `t`: with `dτ_Q = f dt` and every velocity on `t` equal to `f` times
its velocity on `τ_Q`, `S_Q = ∫ ℒ dτ_Q = ∫ (f ℒ) dt`, and `f ℒ` is the Lagrangian of the Form with
inertia `μ/f` and frequencies `f ω_n` (the third conjunct below; a change of variable, mathematics).
Then, at every mode `n`:
* the frequency is multiplied by `f`: `ω′_n = f ω_n`;
* the Lagrangian per unit of `t` is `f` times the Lagrangian per unit of `τ_Q`;
* the free evolution over `t` is the evolution over `τ_Q = f t` (displacements equal, velocities
  multiplied by `f`), for a rate `f` that is the same over the interval of evolution (a rate that
  changes along the interval, `τ_Q = ∫ f dt`, is not stated here; the other conjuncts are readings
  at one moment and hold with the rate of that moment);
* the momentum `P_n = μ V_n` is kept: `(μ/f)(f V_n) = μ V_n`;
* the energy is multiplied by `f`, and the turning is kept;
and for the whole wave: its energy is finite on `t` too, `E′_Q = f · E_Q`, `J′_Q = J_Q`, and
`q′ = κ J′_Q = κ J_Q = q` for every `κ`.

Pseudo code (the card's): A.131 on each mode (here proved for every frequency, `evolveMode_clock`
and the identities of the mode, not by calling A.131, which is SPECIFIC); summability of
`f · E_n`; the sums.

The physical reading WAITS on the SPEC's question b5 (which clock `τ_Q` the electric wave keeps
time by: that of the observer on a platform at its place, the particle's own clock when it moves,
or another). No file identifies `τ_Q` with a clock of M3,1 (the SPEC, 3.12: "τ_Q's identification
MISSING"). The statement above is the mathematics, for every `f > 0` and every clock `τ_Q` so
related to `t`: it holds whichever clock b5's answer names, provided that clock runs at a positive rate
against `t` (for the particle's own clock when it moves, the rate `f/γ` of `moving_observer_reads`,
Part I's `General/Motion.lean`). If `τ_Q` is the clock of the observer on a platform at the wave's place and `t` that of
the observer at infinite distance, with `f` the clock rate there, the energy conversion is that of
axiom A3.2 (an energy read at a place comes to `f · E` in the units of the observer at infinite
distance), and the statement adds that the turning and the charge are read unchanged; that reading
is conditional on b5's answer.

The premise of established physics it touches (the SPEC's block "Exactly where this goes against
established physics"; Einstein–Maxwell, IMPORT): charge enters the source of gravity only through an
energy set by `q`. On the Form, with P5 a definition, the turning and the charge are read the same on
every clock while the energy of the electric wave, which `q` does not set (cards A.43, A.48), is read
`f` times; the burden is on the premise. The observation that could decide is the SPEC's DO-8; none
is on file. Agreement with the textbook statement that charge is the same for every observer is not
a result.

Hypotheses and their labels:
* `hf : 0 < f`: the clock rate: CU-E1, `dτ_Q = f dt` (UNTRACED in the SPEC, 3.12).
* `x`: a modal wave of the electric Form at any constants (P1 to P4 and P6, UNTRACED, selected).
* `κ`: any number; with P5 (`q = κ_Q J_Q`, DEFINITION) the last conjunct is the charge.
The card's hypotheses `0 < μ, v, L` are not needed and are not taken: the statement holds for every
value of them.

Class: GENERAL (every clock rate, every modal wave, every value of the constants, every mode).
Gate: G3 passes the number test (the card's test values `f = 1` and one mode are instances, not
hypotheses); G4 no place singled out. Einstein's objects: none tested. -/
theorem clockChange_modal {μ v L f : ℝ} (hf : 0 < f) (κ : ℝ) (x : ModalState μ v L) :
    ∃ y : ModalState (μ / f) (f * v) L,
      (∀ n, y.X n = x.X n ∧ y.V n = f • x.V n) ∧
      (∀ n, om (f * v) L n = f * om v L n) ∧
      (∀ n, μ / f / 2 * (nsq (y.V n) - om (f * v) L n ^ 2 * nsq (y.X n)) =
        f * (μ / 2 * (nsq (x.V n) - om v L n ^ 2 * nsq (x.X n)))) ∧
      (∀ n t, evolveMode (om (f * v) L n) t (y.X n) (y.V n) =
        ((evolveMode (om v L n) (f * t) (x.X n) (x.V n)).1,
          f • (evolveMode (om v L n) (f * t) (x.X n) (x.V n)).2)) ∧
      (∀ n, (μ / f) • y.V n = μ • x.V n) ∧
      (∀ n, modeEnergy (μ / f) (om (f * v) L n) (y.X n) (y.V n) =
        f * modeEnergy μ (om v L n) (x.X n) (x.V n)) ∧
      (∀ n, modeJ (μ / f) (y.X n) (y.V n) = modeJ μ (x.X n) (x.V n)) ∧
      electricEnergy y = f * electricEnergy x ∧
      electricJ y = electricJ x ∧
      κ * electricJ y = κ * electricJ x := by
  have hf' : f ≠ 0 := hf.ne'
  have hom : ∀ n, om (f * v) L n = f * om v L n := by
    intro n
    unfold om
    ring
  have hEm : ∀ n, modeEnergy (μ / f) (om (f * v) L n) (x.X n) (f • x.V n) =
      f * modeEnergy μ (om v L n) (x.X n) (x.V n) := by
    intro n
    rw [hom]
    simp only [modeEnergy, nsq, Prod.smul_fst, Prod.smul_snd, smul_eq_mul]
    field_simp
  have hJm : ∀ n, modeJ (μ / f) (x.X n) (f • x.V n) = modeJ μ (x.X n) (x.V n) := by
    intro n
    simp only [modeJ, eps, Prod.smul_fst, Prod.smul_snd, smul_eq_mul]
    field_simp
  have hs : Summable fun n => modeEnergy (μ / f) (om (f * v) L n) (x.X n) (f • x.V n) := by
    simp_rw [hEm]
    exact x.summable.mul_left f
  refine ⟨⟨x.X, fun n => f • x.V n, hs⟩, fun n => ⟨rfl, rfl⟩, hom, ?_, ?_, ?_, hEm, hJm, ?_, ?_, ?_⟩
  · intro n
    show μ / f / 2 * (nsq (f • x.V n) - om (f * v) L n ^ 2 * nsq (x.X n)) = _
    rw [hom]
    simp only [nsq, Prod.smul_fst, Prod.smul_snd, smul_eq_mul]
    field_simp
  · intro n t
    show evolveMode (om (f * v) L n) t (x.X n) (f • x.V n) = _
    rw [hom]
    exact evolveMode_clock hf' _ t _ _
  · intro n
    show (μ / f) • (f • x.V n) = μ • x.V n
    rw [smul_smul, div_mul_cancel₀ μ hf']
  · show (∑' n, modeEnergy (μ / f) (om (f * v) L n) (x.X n) (f • x.V n)) =
      f * ∑' n, modeEnergy μ (om v L n) (x.X n) (x.V n)
    simp_rw [hEm]
    exact tsum_mul_left
  · show (∑' n, modeJ (μ / f) (x.X n) (f • x.V n)) = ∑' n, modeJ μ (x.X n) (x.V n)
    simp_rw [hJm]
  · show κ * (∑' n, modeJ (μ / f) (x.X n) (f • x.V n)) = κ * ∑' n, modeJ μ (x.X n) (x.V n)
    simp_rw [hJm]

/-! ## Card c2: the electric Form meets every target, and it is not the only one that does

The Form's selector (SEL-01, `SELECTORS_v0.1.md`, sections 1 and 2) checks a candidate against
construction targets. On the modal carrier those targets read the candidate's wave through its
inertia `μ` and its spectrum `ω` (the frequency of each mode `n ≥ 1`). The targets are stated
below for EVERY spectrum, and proved once for every spectrum whose lowest frequency is positive and
least (`formTargets_of_spectrum`). The electric Form (`select_form_electric`) and the selector's
candidate 5, the action with a common rest frequency (`electric_form_not_unique`), are both such
spectra; their frequency ratios differ at every value of their constants. -/

/-- Modal data with finite energy on the spectrum `ω`. -/
def FiniteEnergy (μ : ℝ) (ω : ℕ+ → ℝ) (X V : ℕ+ → ℝ × ℝ) : Prop :=
  Summable fun n => modeEnergy μ (ω n) (X n) (V n)

/-- The energy of modal data on the spectrum `ω`, `E = Σ_n E_n`. -/
noncomputable def spectralEnergy (μ : ℝ) (ω : ℕ+ → ℝ) (X V : ℕ+ → ℝ × ℝ) : ℝ :=
  ∑' n, modeEnergy μ (ω n) (X n) (V n)

/-- The turning of modal data, `J = Σ_n J_n` (it does not depend on the spectrum). -/
noncomputable def spectralJ (μ : ℝ) (X V : ℕ+ → ℝ × ℝ) : ℝ :=
  ∑' n, modeJ μ (X n) (V n)

/-- The integral of the canonical one-form along the simultaneous rotation of the value plane,
`ψ ∈ [0, 2π]` (the same integral as `canonicalTurnIntegral`, on modal data of any spectrum). -/
noncomputable def turnIntegral (μ : ℝ) (X V : ℕ+ → ℝ × ℝ) : ℝ :=
  ∫ ψ in (0:ℝ)..(2 * π), ∑' n, dot (R ψ (μ • V n)) (deriv (fun ψ => R ψ (X n)) ψ)

/-- Modal data with only its lowest mode: `p` at `n = 1`, zero elsewhere. -/
def firstMode (p : ℝ × ℝ) : ℕ+ → ℝ × ℝ := fun n => if n = 1 then p else 0

/-- The free evolution of modal data over a clock time `τ`, mode by mode, on the spectrum `ω`. -/
noncomputable def evolveX (ω : ℕ+ → ℝ) (τ : ℝ) (X V : ℕ+ → ℝ × ℝ) : ℕ+ → ℝ × ℝ :=
  fun n => (evolveMode (ω n) τ (X n) (V n)).1

/-- The velocities of the free evolution, as `evolveX`. -/
noncomputable def evolveV (ω : ℕ+ → ℝ) (τ : ℝ) (X V : ℕ+ → ℝ × ℝ) : ℕ+ → ℝ × ℝ :=
  fun n => (evolveMode (ω n) τ (X n) (V n)).2

/-- **The construction targets of the Form's selector, on the modal carrier** (SEL-01, section 2,
`Meets`; each target is a requirement of method or an observed characteristic used as a
constraint, labelled there: EXPLANATION as a target; the observations Anderson, STAR, AMS
OBSERVED, their calibrations IMPORT). For inertia `μ` and spectrum `ω`:

* (T1) the lowest frequency is positive and no frequency is lower;
* (T2) standing: every mode returns after its own period `2π/ω_n`;
* (T3) both senses and an occupied zero at one energy: for every positive energy `E` there are
  three waves in the lowest mode alone, each of finite energy `E`, with turnings `+J_*`, `−J_*`
  (`J_* > 0`) and `0`;
* (T4) every relative reading: for every real `j` there is a wave in the lowest mode alone, of
  finite energy, with turning `j`;
* (T5) isolated persistence: the free evolution of every wave of finite energy has finite energy,
  the same energy and the same turning, at every clock time;
* (T6) the bound: on every wave of finite energy the turnings of the modes are absolutely
  summable and `ω_1 |J| ≤ E`;
* (T7) the energy is not negative, and it is zero only for the zero wave (definiteness; that its
  square root is a norm of the modal data, and that it bounds each displacement,
  `μ ω_1² |X_n|² ≤ 2E`, are not stated in `FormTargets`);
* (T8) the turn: the integral of the canonical one-form round the simultaneous rotation is `2πJ`
  (card A.53's statement on every spectrum);
* (T9) the whole turn: for every `s > 0`, `exp(i ∮Θ/s) = 1` exactly when `J` is a whole multiple
  of `s` (card A.56's first part; the standing-wave axiom applies it to a wave that makes its own
  trips, AXIOM).

The selector's target "the free reading uses only electric data" is met by construction: every
target reads the electric modal data alone. Against SEL-01's `Meets`: T3 and T4 ask more (every
positive energy, where `Meets` asks one; every real turning, where `Meets` asks a finite list of
relative readings); T5, T6 and T7 are its persistence, its bound and the definiteness of its norm;
T1 and T2 are the setting (the lowest frequency of the bound; a mode alone stands); T8 and T9 are
not in `Meets`: they are the card's targets A.53 and A.56 (the SPEC, card c2), mathematics on the
turn with no axiom applied. -/
def FormTargets (μ : ℝ) (ω : ℕ+ → ℝ) : Prop :=
  (0 < ω 1 ∧ ∀ n, ω 1 ≤ ω n) ∧
  (∀ n X V τ, evolveMode (ω n) (τ + 2 * π / ω n) X V = evolveMode (ω n) τ X V) ∧
  (∀ E : ℝ, 0 < E → ∃ Xp Vp Xm Vm Xz Vz : ℕ+ → ℝ × ℝ,
      (∀ n, n ≠ 1 → Xp n = 0 ∧ Vp n = 0 ∧ Xm n = 0 ∧ Vm n = 0 ∧ Xz n = 0 ∧ Vz n = 0) ∧
      FiniteEnergy μ ω Xp Vp ∧ FiniteEnergy μ ω Xm Vm ∧ FiniteEnergy μ ω Xz Vz ∧
      spectralEnergy μ ω Xp Vp = E ∧ spectralEnergy μ ω Xm Vm = E ∧
      spectralEnergy μ ω Xz Vz = E ∧
      0 < spectralJ μ Xp Vp ∧ spectralJ μ Xm Vm = -spectralJ μ Xp Vp ∧ spectralJ μ Xz Vz = 0) ∧
  (∀ j : ℝ, ∃ X V : ℕ+ → ℝ × ℝ,
      (∀ n, n ≠ 1 → X n = 0 ∧ V n = 0) ∧ FiniteEnergy μ ω X V ∧ spectralJ μ X V = j) ∧
  (∀ X V, FiniteEnergy μ ω X V → ∀ τ,
      FiniteEnergy μ ω (evolveX ω τ X V) (evolveV ω τ X V) ∧
      spectralEnergy μ ω (evolveX ω τ X V) (evolveV ω τ X V) = spectralEnergy μ ω X V ∧
      spectralJ μ (evolveX ω τ X V) (evolveV ω τ X V) = spectralJ μ X V) ∧
  (∀ X V, FiniteEnergy μ ω X V →
      Summable (fun n => |modeJ μ (X n) (V n)|) ∧
        ω 1 * |spectralJ μ X V| ≤ spectralEnergy μ ω X V) ∧
  (∀ X V, FiniteEnergy μ ω X V →
      0 ≤ spectralEnergy μ ω X V ∧ (spectralEnergy μ ω X V = 0 → ∀ n, X n = 0 ∧ V n = 0)) ∧
  (∀ X V, turnIntegral μ X V = 2 * π * spectralJ μ X V) ∧
  (∀ X V (s : ℝ), 0 < s →
      (Complex.exp (((turnIntegral μ X V / s : ℝ) : ℂ) * Complex.I) = 1 ↔
        ∃ m : ℤ, spectralJ μ X V = (m : ℝ) * s))

/-- The readings of modal data with only its lowest mode. A lemma inside
`formTargets_of_spectrum`. -/
lemma firstMode_readings (μ : ℝ) (ω : ℕ+ → ℝ) (X V : ℝ × ℝ) :
    (∀ n, n ≠ 1 → firstMode X n = 0 ∧ firstMode V n = 0) ∧
    FiniteEnergy μ ω (firstMode X) (firstMode V) ∧
    spectralEnergy μ ω (firstMode X) (firstMode V) = modeEnergy μ (ω 1) X V ∧
    spectralJ μ (firstMode X) (firstMode V) = modeJ μ X V := by
  have hz : ∀ n, n ≠ 1 → modeEnergy μ (ω n) (firstMode X n) (firstMode V n) = 0 := by
    intro n hn
    simp [firstMode, hn, modeEnergy, nsq]
  have hzJ : ∀ n, n ≠ 1 → modeJ μ (firstMode X n) (firstMode V n) = 0 := by
    intro n hn
    simp [firstMode, hn, modeJ, eps]
  refine ⟨fun n hn => by simp [firstMode, hn], ?_, ?_, ?_⟩
  · exact summable_of_ne_finset_zero (s := {1}) (fun n hn => hz n (by simpa using hn))
  · unfold spectralEnergy
    rw [tsum_eq_single 1 hz]
    simp [firstMode]
  · unfold spectralJ
    rw [tsum_eq_single 1 hzJ]
    simp [firstMode]

/-- **The general statement behind card c2.** For every positive inertia `μ` and every spectrum
`ω` whose lowest frequency is positive and least, the modal waves on that spectrum meet every
construction target of the Form's selector (`FormTargets`, T1 to T9).

Pseudo code: (T1) the hypotheses; (T2) the period of each mode; (T3), (T4) waves in the lowest
mode alone (`firstMode_readings`: a circle of each sense and a line, at one energy; a wave with any
turning); (T5) card A.16's invariants on each mode, `evolveMode_invariants`, summed (card A.17's
proof, on every spectrum); (T6) card A.44, `mode_bound`, on each mode with `ω_1 ≤ ω_n`, summed
(card A.43's proof, on every spectrum); (T7) a sum of terms that are not negative is zero only when
every term is, and one mode's energy is zero only for the zero mode (`four_sq_zero`); (T8) card
A.53's proof, on every spectrum; (T9) (T8) with card A.55, `signed_return_iff`.

Hypotheses: `hμ : 0 < μ` (the inertia of a mode, `μ = α L/2` on the Form: P6, UNTRACED);
`h1`, `hle`: the spectrum's lowest frequency is positive and least (mathematics on the spectrum).

Class: GENERAL (every positive inertia, every spectrum with a positive least lowest frequency).
Gate: G3 passes the number test (the "1" is the label of the lowest mode, and `2π` is produced by
the mathematics); G4 no place singled out. G2, the search: no result of the library states these
targets on a spectrum other than `nπv/L` (cards A.17, A.43 and A.53 are stated on `ModalState`,
whose spectrum is `om v L`); at that spectrum, with `0 < μ`, `0 < v` and `0 < L`, T5, T6 and T8
give those cards' statements, read on `spectralEnergy` and `spectralJ` (A.43's middle bound is
inside T6's proof). Einstein's objects: none tested. -/
theorem formTargets_of_spectrum {μ : ℝ} (hμ : 0 < μ) {ω : ℕ+ → ℝ} (h1 : 0 < ω 1)
    (hle : ∀ n, ω 1 ≤ ω n) : FormTargets μ ω := by
  have hωpos : ∀ n, 0 < ω n := fun n => lt_of_lt_of_le h1 (hle n)
  have hωne : ∀ n, ω n ≠ 0 := fun n => (hωpos n).ne'
  -- (T8) first: (T9) uses it
  have hT8 : ∀ X V : ℕ+ → ℝ × ℝ, turnIntegral μ X V = 2 * π * spectralJ μ X V := by
    intro X V
    have hpt : ∀ ψ, (∑' n, dot (R ψ (μ • V n)) (deriv (fun ψ => R ψ (X n)) ψ)) =
        spectralJ μ X V := by
      intro ψ
      unfold spectralJ
      congr 1
      funext n
      rw [(hasDerivAt_R ψ (X n)).deriv]
      have : dot (R ψ (μ • V n)) (D (R ψ (X n))) = eps (R ψ (X n)) (R ψ (μ • V n)) := by
        simp only [dot, D, eps]; ring
      rw [this, eps_R]
      simp only [modeJ, eps, Prod.smul_fst, Prod.smul_snd, smul_eq_mul]; ring
    unfold turnIntegral
    simp_rw [hpt]
    rw [intervalIntegral.integral_const, smul_eq_mul]
    ring
  refine ⟨⟨h1, hle⟩, ?_, ?_, ?_, ?_, ?_, ?_, hT8, ?_⟩
  · -- (T2) standing: the period of each mode
    intro n X V τ
    have h : ω n * (τ + 2 * π / ω n) = ω n * τ + 2 * π := by
      field_simp [hωne n]
    simp only [evolveMode, h, Real.cos_add_two_pi, Real.sin_add_two_pi]
  · -- (T3) a circle of each sense and a line, at one energy
    intro E hE
    have hw := h1
    set w := ω 1 with hwdef
    have hden : 0 < μ * w ^ 2 := by positivity
    set a := Real.sqrt (E / (μ * w ^ 2)) with hadef
    have ha2 : a ^ 2 = E / (μ * w ^ 2) := Real.sq_sqrt (div_pos hE hden).le
    have ha : 0 < a := Real.sqrt_pos.2 (div_pos hE hden)
    obtain ⟨zp, fp, ep, jp⟩ := firstMode_readings μ ω (a, 0) (0, w * a)
    obtain ⟨zm, fm, em, jm⟩ := firstMode_readings μ ω (a, 0) (0, -(w * a))
    obtain ⟨zz, fz, ez, jz⟩ := firstMode_readings μ ω (a, 0) (w * a, 0)
    have hEa : μ * w ^ 2 * a ^ 2 = E := by
      rw [ha2]; field_simp
    refine ⟨firstMode (a, 0), firstMode (0, w * a), firstMode (a, 0), firstMode (0, -(w * a)),
      firstMode (a, 0), firstMode (w * a, 0), ?_, fp, fm, fz, ?_, ?_, ?_, ?_, ?_, ?_⟩
    · intro n hn
      exact ⟨(zp n hn).1, (zp n hn).2, (zm n hn).1, (zm n hn).2, (zz n hn).1, (zz n hn).2⟩
    · rw [ep, ← hEa]; simp only [modeEnergy, nsq]; ring
    · rw [em, ← hEa]; simp only [modeEnergy, nsq]; ring
    · rw [ez, ← hEa]; simp only [modeEnergy, nsq]; ring
    · rw [jp]; simp only [modeJ, eps]; nlinarith [mul_pos (mul_pos hμ hw) (mul_pos ha ha)]
    · rw [jm, jp]; simp only [modeJ, eps]; ring
    · rw [jz]; simp only [modeJ, eps]; ring
  · -- (T4) every reading
    intro j
    obtain ⟨z, fe, -, jj⟩ := firstMode_readings μ ω (1, 0) (0, j / μ)
    refine ⟨firstMode (1, 0), firstMode (0, j / μ), z, fe, ?_⟩
    rw [jj]; simp only [modeJ, eps]; field_simp; ring
  · -- (T5) isolated persistence
    intro X V hX τ
    have hE : ∀ n, modeEnergy μ (ω n) (evolveX ω τ X V n) (evolveV ω τ X V n) =
        modeEnergy μ (ω n) (X n) (V n) :=
      fun n => (evolveMode_invariants (hωne n) τ (X n) (V n)).1
    have hJ : ∀ n, modeJ μ (evolveX ω τ X V n) (evolveV ω τ X V n) = modeJ μ (X n) (V n) :=
      fun n => (evolveMode_invariants (μ := μ) (hωne n) τ (X n) (V n)).2
    refine ⟨?_, ?_, ?_⟩
    · unfold FiniteEnergy at hX ⊢
      simp_rw [hE]
      exact hX
    · unfold spectralEnergy
      simp_rw [hE]
    · unfold spectralJ
      simp_rw [hJ]
  · -- (T6) the bound
    intro X V hX
    have hX' : Summable fun n => modeEnergy μ (ω n) (X n) (V n) := hX
    have hle' : ∀ n, |modeJ μ (X n) (V n)| ≤ modeEnergy μ (ω n) (X n) (V n) / ω 1 := by
      intro n
      rw [le_div_iff₀ h1]
      calc |modeJ μ (X n) (V n)| * ω 1 ≤ ω n * |modeJ μ (X n) (V n)| := by
            rw [mul_comm]; exact mul_le_mul_of_nonneg_right (hle n) (abs_nonneg _)
        _ ≤ _ := mode_bound hμ.le (ω n) _ _
    have hsum : Summable (fun n => |modeJ μ (X n) (V n)|) :=
      Summable.of_nonneg_of_le (fun n => abs_nonneg _) hle' (hX'.div_const _)
    refine ⟨hsum, ?_⟩
    have i1 : |spectralJ μ X V| ≤ ∑' n, |modeJ μ (X n) (V n)| := by
      unfold spectralJ
      have := norm_tsum_le_tsum_norm (f := fun n => modeJ μ (X n) (V n)) (by simpa using hsum)
      simpa using this
    have i2 : (∑' n, |modeJ μ (X n) (V n)|) ≤ spectralEnergy μ ω X V / ω 1 :=
      calc (∑' n, |modeJ μ (X n) (V n)|) ≤ ∑' n, modeEnergy μ (ω n) (X n) (V n) / ω 1 :=
            Summable.tsum_le_tsum hle' hsum (hX'.div_const _)
        _ = spectralEnergy μ ω X V / ω 1 := by rw [tsum_div_const]; rfl
    rw [← le_div_iff₀' h1]
    exact i1.trans i2
  · -- (T7) the energy is a norm
    intro X V hX
    have hX' : Summable fun n => modeEnergy μ (ω n) (X n) (V n) := hX
    have hnn : ∀ n, 0 ≤ modeEnergy μ (ω n) (X n) (V n) := fun n => energy_nonneg hμ.le _ _ _
    refine ⟨tsum_nonneg hnn, ?_⟩
    intro h0 n
    have hs : HasSum (fun n => modeEnergy μ (ω n) (X n) (V n)) 0 := by
      have := hX'.hasSum
      unfold spectralEnergy at h0
      rwa [h0] at this
    have hz := congrFun ((hasSum_zero_iff_of_nonneg hnn).1 hs) n
    simp only [modeEnergy, nsq, Pi.zero_apply] at hz
    have hsq : (V n).1 ^ 2 + (V n).2 ^ 2 + ω n ^ 2 * ((X n).1 ^ 2 + (X n).2 ^ 2) = 0 := by
      rcases mul_eq_zero.1 hz with h | h
      · linarith
      · exact h
    obtain ⟨a1, a2, a3, a4⟩ := four_sq_zero (pow_pos (hωpos n) 2) hsq
    exact ⟨Prod.ext a3 a4, Prod.ext a1 a2⟩
  · -- (T9) the whole turn
    intro X V s hs
    rw [hT8 X V]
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

/-- **Card c2, first statement, `select_form_electric`** (`docs\space-charge\SPEC.md`, points
2.1 and 3.1; SEL-01, section 2: "DERIVED in this file; Lean to write").

In words: at every value of its constants `L, α, v > 0`, the electric Form (the line `[0, L]` with
both ends held, two values at each point, the action with constants `v` and `α`; on the modal
carrier: inertia `μ = α L/2` and spectrum `ω_n = nπv/L`) meets every construction target of its
selector (T1 to T9 of `FormTargets`). Its spectrum is that of its standing profiles: every
twice-differentiable profile that solves `−X'' = λ X` on the whole line (as card A.6 takes it; a
solution on `[0, L]` extends to one), vanishes at both ends and is not zero somewhere on `[0, L]` has
`v² λ = ω_n²` for some mode `n` (card A.6, `dirichlet_spectrum`). And the targets are read on the
electric article's own carrier: for every modal wave `x` of the Form, its energy, its turning and
its turn integral are those of `FormTargets`, and its energy is finite.

Pseudo code (the card's, "one call per target (A.6, A.17, A.43, A.53, A.56)"): A.6 is called; the
statements of A.17, A.43 and A.53, and the first part of A.56, are the targets T5, T6, T8 and T9,
which `formTargets_of_spectrum` proves once for every spectrum (by A.17's, A.43's and A.53's own
proofs) and which are called here at the Form's spectrum (`om_pos`, `om_ge`).

Hypotheses and their labels: `0 < L, α, v` (the Form's constants; the Form itself, P1 to P4 and
P6, is UNTRACED and selected, SEL-01; their values are not fixed: the SPEC, 3.11).

What the statement does NOT carry: the selector's `SameForm` and its full candidate family are not
formalized; the identification of modal data with the line's data of finite energy is the gap
`W.TRACE.QCFIGE` (card A.12 for `C¹` data).

Class: GENERAL (every value of the Form's constants; every target over every wave). Gate: G3
passes the number test; G4 no place singled out. Einstein's objects: none tested. -/
theorem select_form_electric {L α v : ℝ} (hL : 0 < L) (hα : 0 < α) (hv : 0 < v) :
    FormTargets (α * L / 2) (om v L) ∧
    (∀ (X X' : ℝ → ℝ) (lam : ℝ), (∀ ξ, HasDerivAt X (X' ξ) ξ) →
        (∀ ξ, HasDerivAt X' (-lam * X ξ) ξ) → X 0 = 0 → X L = 0 →
        (∃ ξ ∈ Set.Icc 0 L, X ξ ≠ 0) → ∃ n : ℕ+, v ^ 2 * lam = om v L n ^ 2) ∧
    (∀ x : ModalState (α * L / 2) v L,
        FiniteEnergy (α * L / 2) (om v L) x.X x.V ∧
        electricEnergy x = spectralEnergy (α * L / 2) (om v L) x.X x.V ∧
        electricJ x = spectralJ (α * L / 2) x.X x.V ∧
        canonicalTurnIntegral x = turnIntegral (α * L / 2) x.X x.V) := by
  refine ⟨formTargets_of_spectrum (by positivity) (om_pos hv hL 1) (om_ge hv hL), ?_,
    fun x => ⟨x.summable, rfl, rfl, rfl⟩⟩
  intro X X' lam hX hX' h0 hL0 hne
  obtain ⟨n, hn, hlam, -⟩ := Patterns.Analysis.Spectra.dirichlet_spectrum hL hX hX' h0 hL0 hne
  refine ⟨⟨n, hn⟩, ?_⟩
  rw [hlam]
  simp only [om, PNat.mk_coe]
  field_simp

/-- The spectrum of the selector's candidate 5, the action with a common rest frequency `Ω₀`
(SEL-01, section 1, candidate 5): `ω̃_n = √((nπv/L)² + Ω₀²)`. -/
noncomputable def restSpectrum (v L Ω₀ : ℝ) (n : ℕ+) : ℝ := Real.sqrt (om v L n ^ 2 + Ω₀ ^ 2)

/-- **Card c2, second statement, `electric_form_not_unique`** (`docs\space-charge\SPEC.md`,
points 2.1 and 3.1; SEL-01, section 1, candidate 5, and section 2).

In words: the targets do not select the Form. For every `Ω₀ > 0` and every `L, α, v > 0`, the
selector's candidate 5 (the same line, ends and values, with a common rest frequency `Ω₀` added to
the action; inertia `μ = α L/2`, spectrum `ω̃_n² = (nπv/L)² + Ω₀²`) meets every construction target
(T1 to T9). Its spectrum is that of the same standing profiles: every nonzero profile of card A.6
has `v² λ + Ω₀² = ω̃_n²` for some mode `n`. Its frequencies are not those of the Form at any value
of the Form's constants: for every mode `n`, `ω̃_n² − n² ω̃_1² = (1 − n²) Ω₀²`, which is not zero
for every `n ≠ 1`, while the Form has `ω_n² = n² ω_1²` at every value of its constants; so for every
`v', L' > 0` and every `n ≠ 1`, the ratio `ω̃_n²/ω̃_1²` differs from the Form's `ω_n²/ω_1²`. The
selector's `SameForm` preserves the dimensionless frequency ratios (SEL-01, section 2), so candidate
5 is not the Form at any value of the constants. The observation that would decide between them
(SEL-01, section 1, candidate 5, quoting the premise audit's Appendix D): "the ratios ω_n/ω_1 = n
of an identified electric mode spectrum". (The card's test value `ω̃_2²/ω̃_1² = 5/2` against
`4` is the instance `n = 2`, `L = π`, `v = 1`, `Ω₀ = 1` of the identity above.)

This is a general counterexample (the proof gate, point 5a): it holds on the whole class
`Ω₀, L, α, v > 0`.

Hypotheses and their labels: `0 < L, α, v` as in `select_form_electric`; `0 < Ω₀`: the rest
frequency of candidate 5 (EXPLANATION: an alternative choice of action, SEL-01, section 1; its
consequences there are DERIVED on its displayed equation).

What the statement does NOT carry: candidate 5's spectrum enters as the definition
`restSpectrum`, the spectrum of its equation `ü = v² u'' − Ω₀² u` on the profiles of card A.6
(SEL-01, section 1, candidate 5, RECONSTRUCTED there); the derivation of that equation from its
action is not in Lean. The selector's `SameForm` is not formalized; the difference shown is the
frequency ratio, which `SameForm` preserves.

Class: GENERAL (every `Ω₀ > 0`, every value of the constants of candidate 5 and of the Form, every
mode). Gate: G3 passes the number test (the numbers `1`, `n²`, `π` are produced by the
mathematics; the card's `5/2` is an instance, not a hypothesis); G4 no place singled out.
Einstein's objects: none tested. -/
theorem electric_form_not_unique {L α v Ω₀ : ℝ} (hL : 0 < L) (hα : 0 < α) (hv : 0 < v)
    (hΩ : 0 < Ω₀) :
    FormTargets (α * L / 2) (restSpectrum v L Ω₀) ∧
    (∀ (X X' : ℝ → ℝ) (lam : ℝ), (∀ ξ, HasDerivAt X (X' ξ) ξ) →
        (∀ ξ, HasDerivAt X' (-lam * X ξ) ξ) → X 0 = 0 → X L = 0 →
        (∃ ξ ∈ Set.Icc 0 L, X ξ ≠ 0) → ∃ n : ℕ+, v ^ 2 * lam + Ω₀ ^ 2 = restSpectrum v L Ω₀ n ^ 2) ∧
    (∀ n : ℕ+, restSpectrum v L Ω₀ n ^ 2 - (n : ℝ) ^ 2 * restSpectrum v L Ω₀ 1 ^ 2 =
        (1 - (n : ℝ) ^ 2) * Ω₀ ^ 2) ∧
    (∀ n : ℕ+, n ≠ 1 →
        restSpectrum v L Ω₀ n ^ 2 - (n : ℝ) ^ 2 * restSpectrum v L Ω₀ 1 ^ 2 ≠ 0) ∧
    (∀ (v' L' : ℝ) (n : ℕ+), om v' L' n ^ 2 = (n : ℝ) ^ 2 * om v' L' 1 ^ 2) ∧
    (∀ (v' L' : ℝ), 0 < v' → 0 < L' → ∀ n : ℕ+, n ≠ 1 →
        restSpectrum v L Ω₀ n ^ 2 * om v' L' 1 ^ 2 ≠
          om v' L' n ^ 2 * restSpectrum v L Ω₀ 1 ^ 2) := by
  have hsq : ∀ n, restSpectrum v L Ω₀ n ^ 2 = om v L n ^ 2 + Ω₀ ^ 2 := fun n =>
    Real.sq_sqrt (by positivity)
  have hform : ∀ (v' L' : ℝ) (n : ℕ+), om v' L' n ^ 2 = (n : ℝ) ^ 2 * om v' L' 1 ^ 2 := by
    intro v' L' n
    simp only [om, PNat.one_coe, Nat.cast_one]
    ring
  have hid : ∀ n : ℕ+, restSpectrum v L Ω₀ n ^ 2 - (n : ℝ) ^ 2 * restSpectrum v L Ω₀ 1 ^ 2 =
      (1 - (n : ℝ) ^ 2) * Ω₀ ^ 2 := by
    intro n
    rw [hsq, hsq, hform v L n]
    ring
  have hne : ∀ n : ℕ+, n ≠ 1 →
      restSpectrum v L Ω₀ n ^ 2 - (n : ℝ) ^ 2 * restSpectrum v L Ω₀ 1 ^ 2 ≠ 0 := by
    intro n hn
    rw [hid]
    have h2 : (1 : ℝ) < (n : ℝ) := by
      have : 1 < (n : ℕ) := by
        rcases Nat.lt_or_ge 1 n with h | h
        · exact h
        · exfalso; apply hn; exact PNat.coe_eq_one_iff.1 (by have := n.pos; omega)
      exact_mod_cast this
    have : (1 - (n : ℝ) ^ 2) * Ω₀ ^ 2 < 0 :=
      mul_neg_of_neg_of_pos (by nlinarith) (by positivity)
    exact this.ne
  have hpos1 : 0 < restSpectrum v L Ω₀ 1 := Real.sqrt_pos.2 (by positivity)
  have hmono : ∀ n, restSpectrum v L Ω₀ 1 ≤ restSpectrum v L Ω₀ n := by
    intro n
    apply Real.sqrt_le_sqrt
    have h0 := (om_pos hv hL 1).le
    have := om_ge hv hL n
    nlinarith
  refine ⟨formTargets_of_spectrum (by positivity) hpos1 hmono, ?_, hid, hne, hform, ?_⟩
  · intro X X' lam hX hX' h0 hL0 hnz
    obtain ⟨n, hn, hlam, -⟩ := Patterns.Analysis.Spectra.dirichlet_spectrum hL hX hX' h0 hL0 hnz
    refine ⟨⟨n, hn⟩, ?_⟩
    have e := hsq ⟨n, hn⟩
    rw [e, hlam]
    simp only [om, PNat.mk_coe]
    field_simp
  · intro v' L' hv' hL' n hn heq
    have h1' : 0 < om v' L' 1 ^ 2 := pow_pos (om_pos hv' hL' 1) 2
    apply hne n hn
    have e : (restSpectrum v L Ω₀ n ^ 2 - (n : ℝ) ^ 2 * restSpectrum v L Ω₀ 1 ^ 2) *
        om v' L' 1 ^ 2 = 0 := by
      rw [sub_mul, heq, hform v' L' n]
      ring
    rcases mul_eq_zero.1 e with h | h
    · exact h
    · exact absurd h h1'.ne'

end Patterns.Spaces.Charge

#print axioms Patterns.Spaces.Charge.mirror_modal
#print axioms Patterns.Spaces.Charge.evolveMode_clock
#print axioms Patterns.Spaces.Charge.clockChange_modal
#print axioms Patterns.Spaces.Charge.firstMode_readings
#print axioms Patterns.Spaces.Charge.formTargets_of_spectrum
#print axioms Patterns.Spaces.Charge.energy_controls_modes
#print axioms Patterns.Spaces.Charge.select_form_electric
#print axioms Patterns.Spaces.Charge.electric_form_not_unique
