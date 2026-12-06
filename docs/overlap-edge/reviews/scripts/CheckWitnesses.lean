/-
OVERLAP-EDGE (5 December 2026). Each observer's causal boundary by two routes, the integral of
f · dr and the overlaps, on the observer's own ruler over curved space, updated moment by moment.

Brief: theory_repo/specs/OVERLAP-EDGE_MESSAGE.md. Report: theory_repo/docs/overlap-edge/derive/
OVERLAP_EDGE.md. Imports Mathlib only. Every definition below is restated from the documents named
in its docstring. Every theorem is stated for every space of places, every clock rate, every
moment, every observer and every place; no place is singled out, no number of bodies is named and
nothing is replaced by an estimate. There is no difference between inside and outside L: no
hypothesis or conclusion names L.

Labels in the docstrings: DERIVED (on file, with its place), HINT (the author's words), IMPORT,
UNTRACED, DEFINITION, HYPOTHESIS (a named hypothesis of the theorem), mathematics.
-/
import Mathlib

open Real MeasureTheory intervalIntegral Set

namespace OverlapEdge

/-- The integral of f · dr from a place up to the observer P, at one moment, per unit of the
current energy: `W fP fx = ln (f_P / f(T,x))`. Source: Document 6, BOUNDARY_DERIVATION section 2,
"W_T(P,x) := ln(f_P/f(T,x))" (DERIVED through the clock step, CLOCKSTEP CS-H; Lean
`length_between_observers`, gemini `General/CausalBoundary.lean`). `fP` is P's clock rate as a
share of A's (for P in any motion, f(T,x_P)/γ_P, `moving_observer_reads`); `fx` the clock rate of
the observer on the platform at x. -/
noncomputable def W (fP fx : ℝ) : ℝ := Real.log (fP / fx)

/-- The share `s = f(T,x)/f_P = exp(−W)`: Document 6, D1 (DERIVED, BRIDGE B4 to B6). -/
noncomputable def share (fP fx : ℝ) : ℝ := fx / fP

lemma exp_W (fP fx : ℝ) (hP : 0 < fP) (hx : 0 < fx) : Real.exp (W fP fx) = fP / fx := by
  unfold W; exact Real.exp_log (div_pos hP hx)

lemma share_eq_exp_neg_W (fP fx : ℝ) (hP : 0 < fP) (hx : 0 < fx) :
    share fP fx = Real.exp (-W fP fx) := by
  rw [Real.exp_neg, exp_W fP fx hP hx]; unfold share; field_simp

/-! ## OE-1. The viewer's depth along the light's path, moment by moment (Q1, Q5, Q6) -/

/-- **OE-1 `viewer_depth_along_light_path`.**

Setting. The moments `T` are the slices of the time the observers with no force share (the
author's msg_611 with msg_1397: "at once" is in that time; HINT; STUB-AT-ONCE-1 for the moment
itself). `f T y` is the clock rate of the observer on the platform at `y` at the moment `T`, as a
share of A's (A at infinite distance), set by the arrangement at `T` (Document 5, Corollary A3).
The light's path is `x : ℝ → E`, leaving the place `x Ts` at `Ts` and reaching P at `Tr`. `ℓ' T`
is the rate at which the length of the path on the arrangement's rods, read by the observers on
the platforms it passes at the moment it passes them, grows with `T`. `fP T` is P's clock rate at
the moment `T` (P on a platform, or in any motion: f(T,x_P(T))/γ_P(T), `moving_observer_reads`).

HYPOTHESIS `hlight` (the light at C on the own clock and own rods of each observer it passes,
SA-5: IMPORT, reduced by SR-L18 and SR-L19; with A3.2 for durations, an interval dT of the shared
time is f·dT on the local clock): `ℓ' T = C * f T (x T)`.

Conclusions, for every space of places, every clock rate, every path and every observer:
(i) P's time along the path, `∫ fP`, is `(1/C) ∫ exp(W_T(P, x T)) · ℓ'`: each step of the path on
    the rods, weighted by `exp(W)` taken between P and the step at the moment the light passes it.
    This is where the time enters the length (msg_1403): no leg C·(time) is added to a length;
    C times P's time along the light's path IS the rods' length with each step weighted by the
    integral of f · dr from it to P at that moment.
(ii) For every two observers P, Q whose clock rates stand in one ratio `c` at every moment of the
    path (Document 6, D5; zero f · dr between them is `c = 1`), their times along the same path
    stand in the same ratio: P's ruler and Q's ruler differ by exactly the bridge factor.
(iii) Where the clock rate along the path is at least `m > 0` and P's at most `M`, P's time along
    the path is at most `(M/(C m))` times the rods' length: the depth on every observer's clock
    is finite along every path on which the clock rate stays above zero; it can have no bound
    only where the clock rate along the path goes to zero (Document 6, D7, at one moment; here at
    every moment).
(iv) The share of a quantum that keeps its entry (HYPOTHESIS H-E of OE-2: `fxs / fP Tr`, the clock
    rate at the sending place at the sending moment over P's at the registering moment) times P's
    time along the path is `fxs · ∫ (fP T / fP Tr)`: P's clock rate enters only through its ratios
    at the moments of the flight to its value at registration, never through its level. For an
    observer whose clock rate does not change during the flight it is `fxs · (Tr − Ts)`: the
    clock rate at the sending place times the shared-time duration of the path, the same for every
    observer whose path takes that shared time. So any condition on this product (an energy times
    a duration on the same receiver's clock, against ħ) does not hold the f · dr between
    observers: it is the merge (report, Q5, M5). -/
theorem viewer_depth_along_light_path {E : Type*} (C : ℝ) (hC : 0 < C)
    (f : ℝ → E → ℝ) (x : ℝ → E) (fP fQ ℓ' : ℝ → ℝ) (Ts Tr : ℝ)
    (hf : ∀ T ∈ uIcc Ts Tr, 0 < f T (x T))
    (hfP : ∀ T ∈ uIcc Ts Tr, 0 < fP T)
    (hlight : ∀ T ∈ uIcc Ts Tr, ℓ' T = C * f T (x T)) :
    ((∫ T in Ts..Tr, fP T) =
        (1 / C) * ∫ T in Ts..Tr, Real.exp (W (fP T) (f T (x T))) * ℓ' T) ∧
    (∀ c : ℝ, (∀ T ∈ uIcc Ts Tr, fP T = c * fQ T) →
        (∫ T in Ts..Tr, fP T) = c * ∫ T in Ts..Tr, fQ T) ∧
    (∀ m M : ℝ, 0 < m → Ts ≤ Tr →
        IntervalIntegrable fP volume Ts Tr → IntervalIntegrable ℓ' volume Ts Tr →
        (∀ T ∈ Icc Ts Tr, m ≤ f T (x T)) → (∀ T ∈ Icc Ts Tr, fP T ≤ M) →
        (∫ T in Ts..Tr, fP T) ≤ M / (C * m) * ∫ T in Ts..Tr, ℓ' T) ∧
    (∀ fxs : ℝ, fP Tr ≠ 0 →
        share (fP Tr) fxs * (∫ T in Ts..Tr, fP T) = fxs * ∫ T in Ts..Tr, fP T / fP Tr) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · rw [← intervalIntegral.integral_const_mul]
    refine intervalIntegral.integral_congr (fun T hT => ?_)
    rw [exp_W (fP T) (f T (x T)) (hfP T hT) (hf T hT), hlight T hT]
    have h1 := (hf T hT).ne'
    field_simp
  · intro c hc
    rw [← intervalIntegral.integral_const_mul]
    exact intervalIntegral.integral_congr (fun T hT => hc T hT)
  · intro m M hm hle hiP hiℓ hfm hPM
    rw [← intervalIntegral.integral_const_mul]
    refine intervalIntegral.integral_mono_on hle hiP (hiℓ.const_mul _) (fun T hT => ?_)
    have hT' : T ∈ uIcc Ts Tr := by rw [uIcc_of_le hle]; exact hT
    rw [hlight T hT']
    have hmf := hfm T hT
    have hPM' := hPM T hT
    have hM : 0 ≤ M := le_trans (hfP T hT').le hPM'
    have key : M ≤ M / m * f T (x T) := by
      rw [div_mul_eq_mul_div, le_div_iff₀ hm]
      exact mul_le_mul_of_nonneg_left hmf hM
    calc fP T ≤ M := hPM'
      _ ≤ M / m * f T (x T) := key
      _ = M / (C * m) * (C * f T (x T)) := by field_simp
  · intro fxs hp
    unfold share
    rw [intervalIntegral.integral_div]
    field_simp

/-- Instance (one moment, flat rulers, no instance of its own): an observer at infinite distance's
clock rate everywhere (`f ≡ 1`, `fP ≡ 1`) gives C times P's time equal to the rods' length: on the
light's path the time is the length, not a leg beside it (msg_1403). -/
example (C : ℝ) (hC : 0 < C) (Ts Tr : ℝ) :
    (∫ T in Ts..Tr, (1 : ℝ)) =
      (1 / C) * ∫ T in Ts..Tr, Real.exp (W 1 1) * (C * 1) := by
  have := (viewer_depth_along_light_path (E := ℝ) C hC (fun _ _ => 1) (fun T => T)
    (fun _ => 1) (fun _ => 1) (fun _ => C * 1) Ts Tr (fun _ _ => one_pos) (fun _ _ => one_pos)
    (fun _ _ => rfl)).1
  simpa using this

/-- Instance of (ii): two observers whose clock rates differ by a net force (ratio `2` here is a
label of the example only, not load bearing). -/
example (fQ : ℝ → ℝ) (Ts Tr : ℝ) (hQ : ∀ T ∈ uIcc Ts Tr, 0 < fQ T) :
    (∫ T in Ts..Tr, 2 * fQ T) = 2 * ∫ T in Ts..Tr, fQ T :=
  (viewer_depth_along_light_path (E := ℝ) 1 one_pos (fun _ _ => 1) (fun T => T)
    (fun T => 2 * fQ T) fQ (fun _ => 1 * 1) Ts Tr (fun _ _ => one_pos)
    (fun T hT => by have := hQ T hT; positivity) (fun _ _ => rfl)).2.1 2 (fun _ _ => rfl)

/-- Instance of (iv): an observer whose clock rate `p` does not change during the flight: the
product of the share and its time along the path is the sending place's clock rate times the
shared-time duration, whatever `p` is. -/
example (p fx Ts Tr : ℝ) (hp : 0 < p) :
    share p fx * (∫ T in Ts..Tr, p) = fx * ∫ T in Ts..Tr, p / p :=
  (viewer_depth_along_light_path (E := ℝ) 1 one_pos (fun _ _ => 1) (fun T => T) (fun _ => p)
    (fun _ => p) (fun _ => 1 * 1) Ts Tr (fun _ _ => one_pos) (fun _ _ => hp)
    (fun _ _ => rfl)).2.2.2 fx hp.ne'

/-! ## OE-2. The share of a quantum along its path while the arrangement changes (Q1, Q3) -/

/-- **OE-2 `moment_updated_share`.**

Along the light's path, `φ T = ln f(T, x T)` (the log of the clock rate of the platform the
quantum passes at the moment it passes it) and `ψ T = ln 𝓔(T)` (the log of the quantum's entry in
A's units, f·H, A3.2). The quantum's energy as the platform it passes reads it is `H = 𝓔/f`, so
`ln H = ψ − φ`, and the share it arrives with is `H(Tr)/H(Ts)` (Document 6, D2 at one moment).
HYPOTHESIS `hφ`: the change of `φ` splits into `a T`, the change of the clock rate at the fixed
place (∂_T ln f; STUB-AT-ONCE-2), and `b T`, the f · dr of the step taken at that moment
(∇ ln f · ẋ = w·ẋ/C², the clock step CS-H at the moment T).

Conclusions:
(i) the general statement: `ln H(Tr) − ln H(Ts) = (ψ Tr − ψ Ts) − ∫ (a + b)`; the change of the
    entry, `ψ Tr − ψ Ts`, is the quantum's exchange with the entries that change while it travels
    (BRIDGE D7; STUB-AT-ONCE-5): it is not on file;
(ii) HYPOTHESIS H-W (the entry changes only with the clock at fixed places, `ψ' = a`, i.e. the
    platforms' reading changes by the f · dr of each step at the moment it is taken):
    `ln H(Tr) − ln H(Ts) = −∫ b`, the integral of f · dr along the light's path with each step's
    work read at the moment the light takes it;
(iii) HYPOTHESIS H-E (no exchange, `ψ' = 0`): `ln H(Tr) − ln H(Ts) = −(φ Tr − φ Ts)`, the ratio of
    the clock rate at the sending place at the sending moment to the clock rate at P at the
    registering moment;
(iv) the two differ by exactly `∫ a`; where the clock rate at every place of the path does not
    change (`a = 0`, the still arrangement) both are Document 6's `−W` (D2). -/
theorem moment_updated_share (φ ψ a b : ℝ → ℝ) (Ts Tr : ℝ)
    (hφ : ∀ T ∈ uIcc Ts Tr, HasDerivAt φ (a T + b T) T)
    (ha : IntervalIntegrable a volume Ts Tr) (hb : IntervalIntegrable b volume Ts Tr) :
    ((ψ Tr - φ Tr) - (ψ Ts - φ Ts) = (ψ Tr - ψ Ts) - ∫ T in Ts..Tr, (a T + b T)) ∧
    ((∀ T ∈ uIcc Ts Tr, HasDerivAt ψ (a T) T) →
        (ψ Tr - φ Tr) - (ψ Ts - φ Ts) = -∫ T in Ts..Tr, b T) ∧
    ((∀ T ∈ uIcc Ts Tr, HasDerivAt ψ 0 T) →
        (ψ Tr - φ Tr) - (ψ Ts - φ Ts) = -(φ Tr - φ Ts)) ∧
    (((ψ Tr - ψ Ts) - ∫ T in Ts..Tr, (a T + b T)) + ∫ T in Ts..Tr, b T
        = (ψ Tr - ψ Ts) - ∫ T in Ts..Tr, a T) ∧
    ((∀ T ∈ uIcc Ts Tr, a T = 0) → (∫ T in Ts..Tr, b T) = φ Tr - φ Ts) := by
  have hab : (∫ T in Ts..Tr, (a T + b T)) = φ Tr - φ Ts :=
    intervalIntegral.integral_eq_sub_of_hasDerivAt hφ (ha.add hb)
  have hsplit : (∫ T in Ts..Tr, (a T + b T)) =
      (∫ T in Ts..Tr, a T) + ∫ T in Ts..Tr, b T := intervalIntegral.integral_add ha hb
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · rw [hab]; ring
  · intro hψ
    have hψa : (∫ T in Ts..Tr, a T) = ψ Tr - ψ Ts :=
      intervalIntegral.integral_eq_sub_of_hasDerivAt hψ ha
    have : (∫ T in Ts..Tr, b T) = (φ Tr - φ Ts) - (ψ Tr - ψ Ts) := by
      rw [← hab, hsplit, hψa]; ring
    rw [this]; ring
  · intro hψ
    have h0 : (∫ T in Ts..Tr, (0 : ℝ)) = ψ Tr - ψ Ts :=
      intervalIntegral.integral_eq_sub_of_hasDerivAt hψ intervalIntegrable_const
    simp at h0
    linarith
  · rw [hsplit]; ring
  · intro h0
    have : (∫ T in Ts..Tr, a T) = 0 := by
      rw [intervalIntegral.integral_congr (g := fun _ => (0 : ℝ)) (fun T hT => h0 T hT)]
      simp
    rw [← hab, hsplit, this, zero_add]

/-- Instance (a still arrangement seen along the path: the clock rate at every place does not
change, `a = 0`; the step's f · dr `b` is the derivative of `φ`): H-W and H-E give the same share,
Document 6's. Here `φ T = T` is a label of the example only. -/
example (Ts Tr : ℝ) :
    (∫ T in Ts..Tr, (1 : ℝ)) = Tr - Ts :=
  ((moment_updated_share (fun T => T) (fun _ => 0) (fun _ => 0) (fun _ => 1) Ts Tr
    (fun T _ => by simpa using hasDerivAt_id' T) intervalIntegrable_const
    intervalIntegrable_const).2.2.2.2 (fun _ _ => rfl))

/-! ## OE-3. The f · dr route written with the overlaps (Q4) -/

/-- **OE-3 `boundary_from_total_overlap`.**

DERIVED on file (Document 6, LAW_DERIVATION D0-K, from law (T) and the Green's function of the
arrangement's own rods, held as they are): `1 − f(T,y) = Σ_j u_j(T,y)`, `u_j` the response
overlap O-i of a probe at `y` with the part `j` (COLLAPSE_DOMAIN, section 2, O-i; QVET_2 FG-b1:
gravity's overlap is O-i). Write `U y = Σ_j u_j(T,y)` for the TOTAL overlap of a probe at `y` with
the whole arrangement: `f = 1 − U`, for every division into parts. With `UP = U(x_P)` (for P in
motion, `1 − UP` is replaced by P's clock rate) and `Ux = U(x)`:

(i) the integral of f · dr between x and P is `ln((1 − UP)/(1 − Ux))`;
(ii) x lies on or beyond P's registration edge (D9: `E_cap · f(x) ≤ ε · f_P`) exactly when P's own
    reading of the overlap deficit, `1 − s = 1 − (1 − Ux)/(1 − UP)`, is at least `1 − ε/E_cap`:
    one threshold, the same number in every observer's own units (ε and E_cap own readings, D3);
(iii) the PAIRWISE overlap does not fix the share: for every pair of values `uP`, `ux` in [0,1) of
    one part's overlap at P and at x (msg_1378: "the overlap of the particle observing, and the
    particle being observed in m3,1"), every share `σ > 0` is reached by some values `rP`, `rx ≥ 0`
    of the rest of the arrangement. So the boundary is set by the total overlap at each end, and a
    pairwise overlap enters it only as one term of that total.
For (iii), which values of the rest an arrangement realises is the class (an arbitrary
distribution of energy); the theorem is the algebra that every share is reached. -/
theorem boundary_from_total_overlap (UP Ux ε Ecap : ℝ) (hP : UP < 1) (hx : Ux < 1)
    (hε : 0 < ε) (hE : 0 < Ecap) :
    (W (1 - UP) (1 - Ux) = Real.log ((1 - UP) / (1 - Ux))) ∧
    (Ecap * (1 - Ux) ≤ ε * (1 - UP) ↔ 1 - ε / Ecap ≤ 1 - share (1 - UP) (1 - Ux)) ∧
    (∀ uP ux σ : ℝ, 0 ≤ uP → uP < 1 → 0 ≤ ux → ux < 1 → 0 < σ →
      ∃ rP rx : ℝ, 0 ≤ rP ∧ 0 ≤ rx ∧ uP + rP < 1 ∧ ux + rx < 1 ∧
        (1 - (ux + rx)) / (1 - (uP + rP)) = σ) := by
  refine ⟨rfl, ?_, ?_⟩
  · have hP' : 0 < 1 - UP := by linarith
    unfold share
    constructor
    · intro h
      have : (1 - Ux) / (1 - UP) ≤ ε / Ecap := by
        rw [div_le_div_iff₀ hP' hE]; linarith
      linarith
    · intro h
      have h2 : (1 - Ux) / (1 - UP) ≤ ε / Ecap := by linarith
      rw [div_le_div_iff₀ hP' hE] at h2; linarith
  · intro uP ux σ _ huP _ hux hσ
    set d := min (1 - uP) ((1 - ux) / σ) with hd
    have hd1 : d ≤ 1 - uP := min_le_left _ _
    have hd2 : d ≤ (1 - ux) / σ := min_le_right _ _
    have hdpos : 0 < d := lt_min (by linarith) (div_pos (by linarith) hσ)
    have hσd : σ * d ≤ 1 - ux := by
      rw [le_div_iff₀ hσ] at hd2; linarith
    refine ⟨1 - uP - d, 1 - ux - σ * d, by linarith, by linarith, by linarith, ?_, ?_⟩
    · nlinarith
    · have : (1 - (ux + (1 - ux - σ * d))) = σ * d := by ring
      have h2 : (1 - (uP + (1 - uP - d))) = d := by ring
      rw [this, h2]; field_simp

/-- Instance: an observer at infinite distance (`UP = 0`, clock rate 1) and a place whose total
overlap is `Ux`: the share is `1 − Ux`, read off the overlap alone. -/
example (Ux : ℝ) (hx : Ux < 1) : W (1 - 0) (1 - Ux) = Real.log ((1 - 0) / (1 - Ux)) :=
  (boundary_from_total_overlap 0 Ux 1 1 (by norm_num) hx one_pos one_pos).1

/-! ## OE-4. The own-length surface (R6.6b) and the registration edge (D9): one statement? (Q4) -/

/-- **OE-4 `own_length_and_registration`.**

Restated from Document 6 (DERIVED there; Lean `own_length_surface_of_every_observer`,
`registration_edge_of_every_observer`, gemini `General/CausalBoundary.lean`). For an observer with
clock rate `t` (as a share of A's) and a place x whose clock surface has area radius `R > 0` on the
rods and amount inside with length `Lin = 2G·𝓜_inside(x)/C² > 0` (A's units):
* R6.6b: x lies strictly inside P's own-length surface exactly when `t · R < Lin`
  (R < Λ_P, Λ_P = Lin/t); P's one-number calculation (β) stops on `t · R = Lin`
  (BEYOND_GENERAL T1.5, round class; T1.6 general: `own_length_surface_equality`);
* D9: x lies on or beyond P's registration edge exactly when `Ecap · fx ≤ ε · t`.
Conclusions:
(i) the two surfaces are one surface for EVERY observer (every `t > 0`) exactly when
    `Lin · ε = Ecap · fx · R`, i.e. `Λ_x / R(x) = E_cap/ε = e^κ`, i.e. `2ā(x)R(x)/C² = e^κ`
    (D7b's threshold `k_b(x)` equal to κ at the place);
(ii) when they are one surface, the sides are reversed: strictly inside P's own-length surface
    (where P's one-number calculation has no real clock rate, BEYOND_GENERAL T1.5) is exactly
    where P registers quanta of energy
    E_cap with more than ε;
(iii) read with "beyond" on both (inside the own-length surface = on or beyond the registration
    edge), two observers with clock rates `t₁ < t₂` (a net force between them, msg_182, msg_1119)
    can both have the two statements as one only if NO place has `ε t₁ < Ecap f ≤ ε t₂`;
(iv) on every preconnected set of places on which the clock rate is continuous and which holds a
    place on or beyond the deeper observer's edge and a place the higher observer registers from
    with at least ε (its own place does), such a place exists (intermediate values): so in that
    reading the two statements are never one for two observers joined by a net force. -/
theorem own_length_and_registration
    {X : Type*} [TopologicalSpace X] (ε Ecap : ℝ) (hε : 0 < ε) (hE : 0 < Ecap) :
    (∀ R Lin fx : ℝ, 0 < R → 0 < Lin → 0 < fx →
      ((∀ t : ℝ, 0 < t → (t * R = Lin ↔ Ecap * fx = ε * t)) ↔ Lin * ε = Ecap * fx * R)) ∧
    (∀ R Lin fx : ℝ, 0 < R → Lin * ε = Ecap * fx * R →
      ∀ t : ℝ, (t * R < Lin ↔ ε * t < Ecap * fx)) ∧
    (∀ (R Lin f : X → ℝ) (t₁ t₂ : ℝ), t₁ < t₂ → (∀ y, 0 ≤ R y) →
      (∀ y, (t₁ * R y < Lin y ↔ Ecap * f y ≤ ε * t₁)) →
      (∀ y, (t₂ * R y < Lin y ↔ Ecap * f y ≤ ε * t₂)) →
      ∀ y, ¬ (ε * t₁ < Ecap * f y ∧ Ecap * f y ≤ ε * t₂)) ∧
    (∀ (S : Set X) (f : X → ℝ) (a b : X) (t₁ t₂ : ℝ), IsPreconnected S → ContinuousOn f S →
      a ∈ S → b ∈ S → t₁ < t₂ → Ecap * f a ≤ ε * t₁ → ε * t₂ ≤ Ecap * f b →
      ∃ c ∈ S, ε * t₁ < Ecap * f c ∧ Ecap * f c ≤ ε * t₂) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro R Lin fx hR hLin hfx
    constructor
    · intro h
      have ht : 0 < Lin / R := div_pos hLin hR
      have h1 : Lin / R * R = Lin := by field_simp
      have h2 := (h (Lin / R) ht).1 h1
      have h3 : Ecap * fx * R = ε * (Lin / R) * R := by rw [h2]
      rw [h3]; field_simp
    · intro h t _
      constructor
      · intro htR
        have : ε * t * R = Ecap * fx * R := by rw [← h, ← htR]; ring
        have := mul_right_cancel₀ hR.ne' this
        linarith
      · intro hEt
        have : t * R * ε = Lin * ε := by rw [h, hEt]; ring
        exact mul_right_cancel₀ hε.ne' this
  · intro R Lin fx hR h t
    constructor
    · intro htR
      have : t * R * ε < Lin * ε := mul_lt_mul_of_pos_right htR hε
      rw [h] at this
      have h2 : ε * t * R < Ecap * fx * R := by linarith
      exact lt_of_mul_lt_mul_right h2 hR.le
    · intro hEt
      have h2 : ε * t * R < Ecap * fx * R := mul_lt_mul_of_pos_right hEt hR
      have : t * R * ε < Lin * ε := by rw [h]; linarith
      exact lt_of_mul_lt_mul_right this hε.le
  · intro R Lin f t₁ t₂ ht hR h₁ h₂ y ⟨hlo, hhi⟩
    have hb2 : t₂ * R y < Lin y := (h₂ y).2 hhi
    have hb1 : t₁ * R y < Lin y :=
      lt_of_le_of_lt (mul_le_mul_of_nonneg_right ht.le (hR y)) hb2
    have := (h₁ y).1 hb1
    linarith
  · intro S f a b t₁ t₂ hS hf ha hb ht hfa hfb
    have hg : ContinuousOn (fun y => Ecap * f y) S := continuousOn_const.mul hf
    have hmem : ε * t₂ ∈ Icc (Ecap * f a) (Ecap * f b) := by
      constructor
      · have : ε * t₁ < ε * t₂ := mul_lt_mul_of_pos_left ht hε
        linarith
      · exact hfb
    obtain ⟨c, hcS, hc⟩ := hS.intermediate_value ha hb hg hmem
    refine ⟨c, hcS, ?_, le_of_eq hc⟩
    simp only at hc
    rw [hc]; exact mul_lt_mul_of_pos_left ht hε

/-- Instance of (i): a place whose own length is `e^κ` times its area radius. With `ε = 1`,
`E_cap = 2`, `fx = 1`, `R = 1`, `Lin = 2` (labels of the example only, not load bearing), the two
surfaces are one for every observer. -/
example : ∀ t : ℝ, 0 < t → (t * 1 = 2 ↔ 2 * 1 = 1 * t) :=
  ((own_length_and_registration (X := ℝ) 1 2 one_pos two_pos).1 1 2 1 one_pos two_pos
    one_pos).2 (by norm_num)

/-! ## OE-5. The overlap O-i with a threshold, against the registration edge (Q2, Q4) -/

/-- **OE-5 `response_overlap_threshold_and_registration`.**

COLLAPSE_DOMAIN, candidate C-b on O-i: `O-i(A|B) ≥ θ` (θ = 1/n_A there), with
`O-i(A|B) = k · fx · E · g`, `k = 4πG/C⁴`, `fx` the clock rate at B's place (B's amount in A's units,
A3.2), `E` B's own energy, `g = ⟨𝒢_h⟩_AB` the double mean of the rods' kernel over the observing
particle's and the observed particle's shares (D0-K, DERIVED; the placing of B's amount by its
share, P13 of COLLAPSE_DOMAIN, UNTRACED). Registration (D8): `ε · fP ≤ E · fx`.
Conclusion: at a place x, the two conditions admit the same own energies `E > 0` exactly when
`θ = k · g · ε · fP`: the kernel's mean from the observer to x must be `θ/(k ε f_P)`. -/
theorem response_overlap_threshold_and_registration (k fx g θ ε fP : ℝ) (hk : 0 < k)
    (hfx : 0 < fx) (hg : 0 < g) (hθ : 0 < θ) (hε : 0 < ε) (hfP : 0 < fP) :
    (∀ E : ℝ, 0 < E → (θ ≤ k * fx * E * g ↔ ε * fP ≤ E * fx)) ↔ θ = k * g * ε * fP := by
  constructor
  · intro h
    -- take E at each threshold
    have hA : 0 < ε * fP / fx := div_pos (mul_pos hε hfP) hfx
    have hB : 0 < θ / (k * fx * g) := div_pos hθ (by positivity)
    have h1 := (h (ε * fP / fx) hA).2 (le_of_eq (by field_simp))
    have h2 := (h (θ / (k * fx * g)) hB).1 (le_of_eq (by field_simp))
    have e1 : θ ≤ k * g * ε * fP := by
      have : k * fx * (ε * fP / fx) * g = k * g * ε * fP := by field_simp
      linarith
    have e2 : ε * fP * (k * fx * g) ≤ θ * fx := by
      have := mul_le_mul_of_nonneg_right h2 (le_of_lt (by positivity : 0 < k * fx * g))
      rw [div_mul_eq_mul_div, div_mul_cancel₀ _ (by positivity : (k * fx * g) ≠ 0)] at this
      linarith
    have e3 : k * g * ε * fP ≤ θ := by
      have : (k * g * ε * fP) * fx ≤ θ * fx := by nlinarith
      exact le_of_mul_le_mul_right this hfx
    linarith
  · intro h E hE
    rw [h]
    constructor
    · intro hle
      have : (ε * fP) * (k * g) ≤ (E * fx) * (k * g) := by nlinarith
      exact le_of_mul_le_mul_right this (by positivity)
    · intro hle
      have := mul_le_mul_of_nonneg_left hle (le_of_lt (by positivity : 0 < k * g))
      nlinarith

/-- Instance: with every factor `1` (labels of the example only), the threshold `θ = 1` admits
the same energies as registration at `ε = 1`. -/
example : ∀ E : ℝ, 0 < E → ((1 : ℝ) ≤ 1 * 1 * E * 1 ↔ (1 : ℝ) * 1 ≤ E * 1) :=
  (response_overlap_threshold_and_registration 1 1 1 1 1 1 one_pos one_pos one_pos one_pos one_pos
    one_pos).2 (by norm_num)

end OverlapEdge

#print axioms OverlapEdge.viewer_depth_along_light_path
#print axioms OverlapEdge.moment_updated_share
#print axioms OverlapEdge.boundary_from_total_overlap
#print axioms OverlapEdge.own_length_and_registration
#print axioms OverlapEdge.response_overlap_threshold_and_registration

/-! ## CHECK-OVERLAP-EDGE: the checker's witnesses (appended to a copy of OverlapEdge.lean;
the theorems above are unchanged). Every numeral below is a label of a witness only, to show a
class is not empty; nothing here is load bearing. -/

namespace OverlapEdgeCheck
open OverlapEdge

/-- W1. OE-1 (iii): its inner hypotheses can be met together with a clock rate that changes
with the moment (`f T y = 1 + T^2`). -/
example : (∫ T in (0:ℝ)..1, (2:ℝ)) ≤ 2 / (1 * 1) * ∫ T in (0:ℝ)..1, (1:ℝ) * (1 + T ^ 2) :=
  (viewer_depth_along_light_path (E := ℝ) 1 one_pos (fun T _ => 1 + T ^ 2) (fun T => T)
    (fun _ => 2) (fun _ => 2) (fun T => 1 * (1 + T ^ 2)) 0 1 (fun T _ => by positivity)
    (fun _ _ => two_pos) (fun _ _ => rfl)).2.2.1 1 2 one_pos zero_le_one
    intervalIntegrable_const
    (by apply Continuous.intervalIntegrable; fun_prop)
    (fun T _ => by nlinarith [sq_nonneg T]) (fun _ _ => le_refl _)

/-- W2. OE-2: the difference the report states, H-W's closed form minus H-E's, is exactly the
integral of `a`, from conjunct (i) with linearity (the Lean conjunct (iv) states another
identity). -/
example (φ a b : ℝ → ℝ) (Ts Tr : ℝ)
    (hφ : ∀ T ∈ uIcc Ts Tr, HasDerivAt φ (a T + b T) T)
    (ha : IntervalIntegrable a volume Ts Tr) (hb : IntervalIntegrable b volume Ts Tr) :
    (-(∫ T in Ts..Tr, b T)) - (-(φ Tr - φ Ts)) = ∫ T in Ts..Tr, a T := by
  have h1 : ((0:ℝ) - φ Tr) - (0 - φ Ts) = (0 - 0) - ∫ T in Ts..Tr, (a T + b T) :=
    (moment_updated_share φ (fun _ => 0) a b Ts Tr hφ ha hb).1
  have hsplit : (∫ T in Ts..Tr, (a T + b T)) = (∫ T in Ts..Tr, a T) + ∫ T in Ts..Tr, b T :=
    intervalIntegral.integral_add ha hb
  linarith

/-- W3. OE-2 with the moment entering (`a ≠ 0`): `φ T = T^2`, `a T = b T = T`. Its hypotheses
are met, and the two closed forms differ by `∫ a`, which is not zero here. -/
example : (∀ T ∈ uIcc (0:ℝ) 1, HasDerivAt (fun T : ℝ => T ^ 2) (T + T) T) ∧
    (∫ T in (0:ℝ)..1, T) ≠ 0 := by
  refine ⟨fun T _ => ?_, ?_⟩
  · have h := hasDerivAt_pow 2 T
    convert h using 1
    push_cast
    ring
  · rw [integral_id]; norm_num

/-- W4. OE-1 (iv) as the cancellation M5 states: scaling P's clock rate at every moment by any
`c > 0` leaves the product of the share and P's time along the path unchanged. -/
example (fP : ℝ → ℝ) (fxs c Ts Tr : ℝ) (hc : 0 < c) (hp : fP Tr ≠ 0) :
    share (c * fP Tr) fxs * (∫ T in Ts..Tr, c * fP T) =
      share (fP Tr) fxs * ∫ T in Ts..Tr, fP T := by
  unfold share
  rw [intervalIntegral.integral_const_mul]
  have hc' : c ≠ 0 := hc.ne'
  field_simp

/-- W5. OE-4 (iii): its hypotheses can be met together with a positive area radius. -/
example : ∀ y : ℝ, ¬ ((1:ℝ) * 1 < 1 * (fun _ => (1:ℝ) / 2) y ∧
    (1:ℝ) * (fun _ => (1:ℝ) / 2) y ≤ 1 * 2) :=
  (own_length_and_registration (X := ℝ) 1 1 one_pos one_pos).2.2.1
    (fun _ => 1) (fun _ => 3) (fun _ => 1 / 2) 1 2 one_lt_two (fun _ => zero_le_one)
    (fun _ => by constructor <;> intro _ <;> norm_num)
    (fun _ => by constructor <;> intro _ <;> norm_num)

/-- W6. OE-4 (iv): its hypotheses can be met together. -/
example : ∃ c ∈ (Set.univ : Set ℝ), (1:ℝ) * 1 < 1 * id c ∧ (1:ℝ) * id c ≤ 1 * 2 :=
  (own_length_and_registration (X := ℝ) 1 1 one_pos one_pos).2.2.2
    Set.univ id 0 3 1 2 isPreconnected_univ continuousOn_id (Set.mem_univ _) (Set.mem_univ _)
    one_lt_two (by norm_num) (by norm_num)

/-- W7 (the checker's statement, by the same substitution as OE-3 (ii)). R6.6b written with the
total overlap: with `f = 1 − U` (D0-K), `L = 2G·𝓜_inside(x)/C² > 0` and `Λ_x = L/(1 − Ux)`, x lies on
or inside P's own-length surface, `f_P·R(x) ≤ L`, exactly when P's own reading of the overlap
deficit is at most the place's threshold `1 − R(x)/Λ_x`. So the overlap route, read with the total
overlap, gives R6.6b's surface as exactly as it gives the registration edge. -/
theorem own_length_surface_from_total_overlap (UP Ux R L : ℝ) (hP : UP < 1) (hx : Ux < 1)
    (hR : 0 < R) (hL : 0 < L) :
    (1 - UP) * R ≤ L ↔ 1 - share (1 - UP) (1 - Ux) ≤ 1 - R / (L / (1 - Ux)) := by
  unfold share
  have hP' : 0 < 1 - UP := by linarith
  have hx' : 0 < 1 - Ux := by linarith
  rw [div_div_eq_mul_div]
  constructor
  · intro h
    have : R * (1 - Ux) / L ≤ (1 - Ux) / (1 - UP) := by
      rw [div_le_div_iff₀ hL hP']
      nlinarith [mul_le_mul_of_nonneg_left h hx'.le]
    linarith
  · intro h
    have h2 : R * (1 - Ux) / L ≤ (1 - Ux) / (1 - UP) := by linarith
    rw [div_le_div_iff₀ hL hP'] at h2
    by_contra hc
    have hc2 : L < (1 - UP) * R := not_le.mp hc
    have : (1 - Ux) * L < (1 - Ux) * ((1 - UP) * R) := mul_lt_mul_of_pos_left hc2 hx'
    nlinarith

end OverlapEdgeCheck

#print axioms OverlapEdgeCheck.own_length_surface_from_total_overlap
