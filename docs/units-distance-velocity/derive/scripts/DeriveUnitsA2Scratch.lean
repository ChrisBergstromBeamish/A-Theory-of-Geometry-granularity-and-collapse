import Mathlib
import Proofs.General.Base

/-!
# DERIVE-UNITS-A2, scratch (no build; `lake -d LEAN\gemini env lean <this file>`)

Written 6 December 2026 for `docs\units-distance-velocity\derive\DERIVE-UNITS-A2.md`. Not a file
of the library; the names, the module and the proofs are the Lean writer's (T4). It calls one
general theorem of the Part I root: `Proofs.FieldEquations.log_ratio_eq_integral`
(`Proofs\General\Base.lean`, OB-2), the step that `clock_ratio_eq_fdr_integral` and
`clockStep_from_conservation` (ii) rest on.

Readings (each a hypothesis here, with its label in the derivation):
* `f`: the clock rate of the observers on platforms along a path, against A's (A3.2; the make of
  the observers' own clocks and rulers fixes it: SA-4's "one make").
* `μ₁`, `μ₂`: the rest amounts of two probes of two makes, each as the observer on the platform at
  the place reads it in its own units (CLOCKSTEP's P3 drops out: neither is assumed constant).
* `w₁`, `w₂`: the work per unit rest amount the holder delivers along the path's velocity for each
  probe, read by the observer on the platform (CLOCKSTEP's P4, a DEFINITION of the reading).
* The balance of each probe along the path, `d(f·μ)/ds = f·μ·w/c²`: A3.1 (the complete amount of
  the closed system does not change) with A3.2 (the probe's entry is `f·μ·c²` in A's units) and the
  moment (STUB-AT-ONCE): CLOCKSTEP Step 3 for a probe whose rest amount may change with the place.

Fix (FIX-DERIVE-UNITS-A2, 6 December 2026, from CHECK-DERIVE-UNITS-A2): CU-1 states
`energy_factor_from_action` for one nonzero action (its earlier form, every action kept, is an
instance); CU-14 adds section (F), the card's conjuncts (a′), (c′), (d) in every real normed space
of places, with the checker's statements and proofs. Nothing proved before is removed.
-/

open Real

namespace DeriveUnitsA2

/-! ## (A) The action unit is the same number in every observer's units (3.6 (ii)) -/

/-- An observer on a platform with clock rate `f ≠ 0`: an energy `E` it reads comes to `f·E` in
A's units (A3.2) and a duration `Δτ` of its clock to `Δτ/f` (the definition of the clock rate), so
every action `E·Δτ` it reads is the same number in A's units. -/
theorem action_same_in_A_units (f E Δτ : ℝ) (hf : f ≠ 0) : (f * E) * (Δτ / f) = E * Δτ := by
  field_simp

/-- Conversely, given RATE (a duration `Δτ` of the observer's clock is `Δτ/f` of A's time): if ONE
nonzero action `E·Δτ` is the same number in A's units under the energy conversion `κ`, then
`κ = f`. A3.2's factor is the clock rate exactly when one nonzero action, Planck's included, is
kept.

Fix CU-1 (FIX-DERIVE-UNITS-A2, 6 December 2026): the hypothesis was every action kept
(`∀ E Δτ, (κ * E) * (Δτ / f) = E * Δτ`); that form is the instance `E = 1`, `Δτ = f` of this one.
The statement and proof follow CHECK-DERIVE-UNITS-A2's `energy_factor_iff_action_kept`; without
RATE the converse fails (its `rate_needed`). -/
theorem energy_factor_from_action (f κ E Δτ : ℝ) (hf : f ≠ 0) (hE : E ≠ 0) (hτ : Δτ ≠ 0)
    (h : (κ * E) * (Δτ / f) = E * Δτ) : κ = f := by
  have hEτ : E * Δτ ≠ 0 := mul_ne_zero hE hτ
  have key : (κ * E) * (Δτ / f) = κ * (E * Δτ) / f := by ring
  rw [key, div_eq_iff hf] at h
  have h2 : κ * (E * Δτ) = f * (E * Δτ) := by rw [h]; ring
  exact mul_right_cancel₀ hEτ h2

/-! ## (B) Two makes: the ratio of their rest amounts and the difference of their work readings -/

/-- Pointwise, on the entries: along a path, `ln(f μ₁) − ln(f μ₂)`, which is `ln(μ₁/μ₂)` wherever
`f, μ₁, μ₂ > 0`, changes at `(w₁ − w₂)/c²`. -/
theorem log_entry_ratio_hasDerivAt (f μ₁ μ₂ w₁ w₂ : ℝ → ℝ) (c s : ℝ)
    (h₁ : HasDerivAt (fun s => f s * μ₁ s) (f s * μ₁ s * (w₁ s / c ^ 2)) s)
    (h₂ : HasDerivAt (fun s => f s * μ₂ s) (f s * μ₂ s * (w₂ s / c ^ 2)) s)
    (hf : 0 < f s) (hμ₁ : 0 < μ₁ s) (hμ₂ : 0 < μ₂ s) :
    HasDerivAt (fun s => Real.log (f s * μ₁ s) - Real.log (f s * μ₂ s))
      ((w₁ s - w₂ s) / c ^ 2) s := by
  have e₁ : 0 < f s * μ₁ s := mul_pos hf hμ₁
  have e₂ : 0 < f s * μ₂ s := mul_pos hf hμ₂
  have d := (h₁.log e₁.ne').sub (h₂.log e₂.ne')
  convert d using 1
  field_simp

/-- The entries' logarithm is the make ratio's logarithm wherever the clock rate and both rest
amounts are positive (mathematics). -/
theorem log_entry_ratio_eq (f μ₁ μ₂ : ℝ) (hf : 0 < f) (hμ₁ : 0 < μ₁) (hμ₂ : 0 < μ₂) :
    Real.log (f * μ₁) - Real.log (f * μ₂) = Real.log (μ₁ / μ₂) := by
  rw [← Real.log_div (mul_pos hf hμ₁).ne' (mul_pos hf hμ₂).ne']
  congr 1
  field_simp

/-- **The make ratio and the work readings, along every path.** With the balance of each probe on
the path, positive clock rate and rest amounts, and continuous work readings:
`ln( (μ₁/μ₂)(b) / (μ₁/μ₂)(a) ) = ∫ (w₁ − w₂)/c²`. -/
theorem make_ratio_eq_work_difference (f μ₁ μ₂ w₁ w₂ : ℝ → ℝ) (c a b : ℝ)
    (h₁ : ∀ s ∈ Set.uIcc a b,
      HasDerivAt (fun s => f s * μ₁ s) (f s * μ₁ s * (w₁ s / c ^ 2)) s)
    (h₂ : ∀ s ∈ Set.uIcc a b,
      HasDerivAt (fun s => f s * μ₂ s) (f s * μ₂ s * (w₂ s / c ^ 2)) s)
    (hf : ∀ s ∈ Set.uIcc a b, 0 < f s)
    (hμ₁ : ∀ s ∈ Set.uIcc a b, 0 < μ₁ s) (hμ₂ : ∀ s ∈ Set.uIcc a b, 0 < μ₂ s)
    (hw₁ : ContinuousOn (fun s => w₁ s / c ^ 2) (Set.uIcc a b))
    (hw₂ : ContinuousOn (fun s => w₂ s / c ^ 2) (Set.uIcc a b)) :
    Real.log ((μ₁ b / μ₂ b) / (μ₁ a / μ₂ a)) = ∫ s in a..b, (w₁ s - w₂ s) / c ^ 2 := by
  have pos₁ : ∀ s ∈ Set.uIcc a b, 0 < f s * μ₁ s := fun s hs => mul_pos (hf s hs) (hμ₁ s hs)
  have pos₂ : ∀ s ∈ Set.uIcc a b, 0 < f s * μ₂ s := fun s hs => mul_pos (hf s hs) (hμ₂ s hs)
  have L₁ := Proofs.FieldEquations.log_ratio_eq_integral (fun s => f s * μ₁ s)
    (fun s => w₁ s / c ^ 2) a b h₁ pos₁ hw₁
  have L₂ := Proofs.FieldEquations.log_ratio_eq_integral (fun s => f s * μ₂ s)
    (fun s => w₂ s / c ^ 2) a b h₂ pos₂ hw₂
  have hsplit : (∫ s in a..b, (w₁ s - w₂ s) / c ^ 2) =
      (∫ s in a..b, w₁ s / c ^ 2) - ∫ s in a..b, w₂ s / c ^ 2 := by
    rw [← intervalIntegral.integral_sub hw₁.intervalIntegrable hw₂.intervalIntegrable]
    congr 1
    funext s
    ring
  rw [hsplit, ← L₁, ← L₂]
  have ha := Set.left_mem_uIcc (a := a) (b := b)
  have hb := Set.right_mem_uIcc (a := a) (b := b)
  have fa := hf a ha
  have fb := hf b hb
  have m1a := hμ₁ a ha
  have m1b := hμ₁ b hb
  have m2a := hμ₂ a ha
  have m2b := hμ₂ b hb
  rw [← Real.log_div (div_pos (mul_pos fb m1b) (mul_pos fa m1a)).ne'
    (div_pos (mul_pos fb m2b) (mul_pos fa m2a)).ne']
  congr 1
  field_simp

/-- **ONE-RATE between the ends of a path, for one pair of makes**, exactly when the integral of
the difference of their work readings along it is zero. -/
theorem one_rate_iff_work_difference_integral_zero (f μ₁ μ₂ w₁ w₂ : ℝ → ℝ) (c a b : ℝ)
    (h₁ : ∀ s ∈ Set.uIcc a b,
      HasDerivAt (fun s => f s * μ₁ s) (f s * μ₁ s * (w₁ s / c ^ 2)) s)
    (h₂ : ∀ s ∈ Set.uIcc a b,
      HasDerivAt (fun s => f s * μ₂ s) (f s * μ₂ s * (w₂ s / c ^ 2)) s)
    (hf : ∀ s ∈ Set.uIcc a b, 0 < f s)
    (hμ₁ : ∀ s ∈ Set.uIcc a b, 0 < μ₁ s) (hμ₂ : ∀ s ∈ Set.uIcc a b, 0 < μ₂ s)
    (hw₁ : ContinuousOn (fun s => w₁ s / c ^ 2) (Set.uIcc a b))
    (hw₂ : ContinuousOn (fun s => w₂ s / c ^ 2) (Set.uIcc a b)) :
    μ₁ b / μ₂ b = μ₁ a / μ₂ a ↔ ∫ s in a..b, (w₁ s - w₂ s) / c ^ 2 = 0 := by
  have h := make_ratio_eq_work_difference f μ₁ μ₂ w₁ w₂ c a b h₁ h₂ hf hμ₁ hμ₂ hw₁ hw₂
  have ha := Set.left_mem_uIcc (a := a) (b := b)
  have hb := Set.right_mem_uIcc (a := a) (b := b)
  have ra : 0 < μ₁ a / μ₂ a := div_pos (hμ₁ a ha) (hμ₂ a ha)
  have rb : 0 < μ₁ b / μ₂ b := div_pos (hμ₁ b hb) (hμ₂ b hb)
  rw [← h]
  constructor
  · intro e
    rw [e, div_self ra.ne', Real.log_one]
  · intro e
    have hq : 0 < (μ₁ b / μ₂ b) / (μ₁ a / μ₂ a) := div_pos rb ra
    have h1 : (μ₁ b / μ₂ b) / (μ₁ a / μ₂ a) = 1 := by
      have := Real.exp_log hq
      rw [e, Real.exp_zero] at this
      exact this.symm
    exact (div_eq_one_iff_eq ra.ne').mp h1

/-- **The same along every path in every real normed space of places.** The balance of each probe
is written at each place of the path with the derivative in the place (`HasFDerivAt`), the work
reading of probe `k` being the linear form `W k` (work per unit rest amount for a step), read
along the path's velocity. -/
theorem make_ratio_along_path {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    (f μ₁ μ₂ : E → ℝ) (W₁ W₂ : E → E →L[ℝ] ℝ) (x x' : ℝ → E) (c a b : ℝ)
    (hx : ∀ s ∈ Set.uIcc a b, HasDerivAt x (x' s) s)
    (h₁ : ∀ s ∈ Set.uIcc a b, HasFDerivAt (fun y => f y * μ₁ y)
      ((f (x s) * μ₁ (x s) / c ^ 2) • W₁ (x s)) (x s))
    (h₂ : ∀ s ∈ Set.uIcc a b, HasFDerivAt (fun y => f y * μ₂ y)
      ((f (x s) * μ₂ (x s) / c ^ 2) • W₂ (x s)) (x s))
    (hf : ∀ s ∈ Set.uIcc a b, 0 < f (x s))
    (hμ₁ : ∀ s ∈ Set.uIcc a b, 0 < μ₁ (x s)) (hμ₂ : ∀ s ∈ Set.uIcc a b, 0 < μ₂ (x s))
    (hk₁ : ContinuousOn (fun s => W₁ (x s) (x' s) / c ^ 2) (Set.uIcc a b))
    (hk₂ : ContinuousOn (fun s => W₂ (x s) (x' s) / c ^ 2) (Set.uIcc a b)) :
    Real.log ((μ₁ (x b) / μ₂ (x b)) / (μ₁ (x a) / μ₂ (x a))) =
      ∫ s in a..b, (W₁ (x s) (x' s) - W₂ (x s) (x' s)) / c ^ 2 := by
  refine make_ratio_eq_work_difference (fun s => f (x s)) (fun s => μ₁ (x s))
    (fun s => μ₂ (x s)) (fun s => W₁ (x s) (x' s)) (fun s => W₂ (x s) (x' s)) c a b
    ?_ ?_ hf hμ₁ hμ₂ hk₁ hk₂
  · intro s hs
    have d := (h₁ s hs).comp_hasDerivAt s (hx s hs)
    have e : ((f (x s) * μ₁ (x s) / c ^ 2) • W₁ (x s)) (x' s) =
        f (x s) * μ₁ (x s) * (W₁ (x s) (x' s) / c ^ 2) := by
      rw [ContinuousLinearMap.smul_apply, smul_eq_mul]
      ring
    rw [e] at d
    exact d
  · intro s hs
    have d := (h₂ s hs).comp_hasDerivAt s (hx s hs)
    have e : ((f (x s) * μ₂ (x s) / c ^ 2) • W₂ (x s)) (x' s) =
        f (x s) * μ₂ (x s) * (W₂ (x s) (x' s) / c ^ 2) := by
      rw [ContinuousLinearMap.smul_apply, smul_eq_mul]
      ring
    rw [e] at d
    exact d

/-! ## (C) The general counterexample: A3.1 and A3.2 hold for every make ratio -/

/-- For every probe that meets the balance with work reading `w₂`, and every ratio `ρ` with a
derivative and `ρ ≠ 0`, the probe of rest amount `ρ·μ₂` meets the balance with the work reading
`w₂ + c²·ρ′/ρ`. So A3.1 with A3.2 holds for every make ratio, constant or not. -/
theorem balance_for_every_ratio (f μ₂ w₂ ρ ρ' : ℝ → ℝ) (c s : ℝ) (hc : c ≠ 0)
    (h₂ : HasDerivAt (fun s => f s * μ₂ s) (f s * μ₂ s * (w₂ s / c ^ 2)) s)
    (hρ : HasDerivAt ρ (ρ' s) s) (hρne : ρ s ≠ 0) :
    HasDerivAt (fun s => f s * (ρ s * μ₂ s))
      (f s * (ρ s * μ₂ s) * ((w₂ s + c ^ 2 * (ρ' s / ρ s)) / c ^ 2)) s := by
  have d := hρ.mul h₂
  have e : (fun s => f s * (ρ s * μ₂ s)) = fun s => ρ s * (f s * μ₂ s) := by
    funext s; ring
  rw [e]
  convert d using 1
  field_simp
  ring

/-- With the ratio of the probe built so: the make ratio is `ρ`, so ONE-RATE between two places
of the path holds exactly when `ρ` is the same there; every nonconstant `ρ` is a member of the
class on which A3.1 with A3.2 holds and ONE-RATE fails. -/
theorem ratio_of_built_probe (ρ μ₂ : ℝ) (hμ : μ₂ ≠ 0) : (ρ * μ₂) / μ₂ = ρ := by
  field_simp

/-! ## (D) Pure modes with whole action: the frequency ratio carries the energy ratio -/

/-- Two pure modes read at one place by one observer, with whole actions `n₁ s`, `n₂ s` (the
standing-wave axiom) and the action reading `E = n s ω` of a pure mode: their frequency ratio is
the whole-number ratio times their energy ratio. The observer's `s` cancels. -/
theorem mode_frequency_ratio (n₁ n₂ s E₁ E₂ ω₁ ω₂ : ℝ) (hs : s ≠ 0) (hn₁ : n₁ ≠ 0)
    (hω₂ : ω₂ ≠ 0) (h₁ : E₁ = n₁ * s * ω₁) (h₂ : E₂ = n₂ * s * ω₂) (hn₂ : n₂ ≠ 0) :
    ω₁ / ω₂ = (n₂ / n₁) * (E₁ / E₂) := by
  subst h₁ h₂
  field_simp

/-- At two places `P`, `Q`, with the same whole numbers (no collapse along the way): the two
clocks' frequency ratio is the same at `P` and `Q` exactly when their energy ratio is. -/
theorem mode_ratio_same_iff (n₁ n₂ sP sQ E₁P E₂P ω₁P ω₂P E₁Q E₂Q ω₁Q ω₂Q : ℝ)
    (hsP : sP ≠ 0) (hsQ : sQ ≠ 0) (hn₁ : n₁ ≠ 0) (hn₂ : n₂ ≠ 0)
    (hωP : ω₂P ≠ 0) (hωQ : ω₂Q ≠ 0)
    (h₁P : E₁P = n₁ * sP * ω₁P) (h₂P : E₂P = n₂ * sP * ω₂P)
    (h₁Q : E₁Q = n₁ * sQ * ω₁Q) (h₂Q : E₂Q = n₂ * sQ * ω₂Q) :
    ω₁P / ω₂P = ω₁Q / ω₂Q ↔ E₁P / E₂P = E₁Q / E₂Q := by
  rw [mode_frequency_ratio n₁ n₂ sP E₁P E₂P ω₁P ω₂P hsP hn₁ hωP h₁P h₂P hn₂,
    mode_frequency_ratio n₁ n₂ sQ E₁Q E₂Q ω₁Q ω₂Q hsQ hn₁ hωQ h₁Q h₂Q hn₂]
  have hk : n₂ / n₁ ≠ 0 := div_ne_zero hn₂ hn₁
  constructor
  · intro h
    exact mul_left_cancel₀ hk h
  · intro h
    rw [h]

/-! ## (E) The anchor units of an observer, with and without ONE-RATE -/

/-- A triple of units with action unit `s` and speed unit `C` read on an observer's own
instruments, rescaled by `d > 0`, converted into A's units by the observer's clock rate `f > 0`
(durations by `1/f`, energies by `f`): the action and the speed in the observer's own readings stay
`s` and `C` (`scale_orbit`'s content), and its unit of time comes to `d·T/f` and its unit of energy
to `f·E/d` in A's units. They are A's `T` and `E` exactly when `d = f`. -/
theorem anchor_time_energy_in_A (T E d f : ℝ) (hT : 0 < T) (hE : 0 < E) (hd : 0 < d)
    (hf : 0 < f) :
    ((d * T) / f = T ↔ d = f) ∧ (f * (E / d) = E ↔ d = f) := by
  constructor
  · constructor
    · intro h
      field_simp at h
      nlinarith
    · intro h
      rw [h]
      field_simp
  · constructor
    · intro h
      field_simp at h
      nlinarith
    · intro h
      rw [h]
      field_simp

/-! ## (F) In every real normed space of places (Fix CU-14, FIX-DERIVE-UNITS-A2, 6 December 2026)

Card U-1R's conjuncts (a′), (c′) and (d) in the place, in the form of Part I's `BalanceOn`
(`HasFDerivAt` with `(f μ / c²) • W`). The statements and proofs are those of
CHECK-DERIVE-UNITS-A2's `CheckUnitsA2.lean` (Mathlib only), copied here so that the card's
conjuncts have their carriers in this scratch. `balance_for_every_ratio` above, in the variable of
a path, stays proved. -/

/-- At one place `x` of any real normed space, with the balance of each make there, the logarithm
of the ratio of the two entries has the derivative `(1/c²) • (W₁ − W₂)`. -/
theorem entry_log_ratio_hasFDerivAt {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    (f μ₁ μ₂ : E → ℝ) (W₁ W₂ : E →L[ℝ] ℝ) (c : ℝ) (x : E)
    (h₁ : HasFDerivAt (fun y => f y * μ₁ y) ((f x * μ₁ x / c ^ 2) • W₁) x)
    (h₂ : HasFDerivAt (fun y => f y * μ₂ y) ((f x * μ₂ x / c ^ 2) • W₂) x)
    (e₁ : f x * μ₁ x ≠ 0) (e₂ : f x * μ₂ x ≠ 0) :
    HasFDerivAt (fun y => Real.log (f y * μ₁ y) - Real.log (f y * μ₂ y))
      ((1 / c ^ 2) • (W₁ - W₂)) x := by
  have d := (h₁.log e₁).sub (h₂.log e₂)
  have hf : f x ≠ 0 := left_ne_zero_of_mul e₁
  have hm₁ : μ₁ x ≠ 0 := right_ne_zero_of_mul e₁
  have hm₂ : μ₂ x ≠ 0 := right_ne_zero_of_mul e₂
  convert d using 1
  ext v
  simp only [ContinuousLinearMap.sub_apply, ContinuousLinearMap.coe_smul', Pi.smul_apply,
    smul_eq_mul]
  field_simp

/-- (a′) **At one place**: two makes need the same work reading per unit rest amount, in every
direction, exactly when the derivative of `ln(f μ₁) − ln(f μ₂)` there is zero. -/
theorem same_holding_iff_ratio_stationary {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    (f μ₁ μ₂ : E → ℝ) (W₁ W₂ : E →L[ℝ] ℝ) (c : ℝ) (x : E) (hc : c ≠ 0)
    (h₁ : HasFDerivAt (fun y => f y * μ₁ y) ((f x * μ₁ x / c ^ 2) • W₁) x)
    (h₂ : HasFDerivAt (fun y => f y * μ₂ y) ((f x * μ₂ x / c ^ 2) • W₂) x)
    (e₁ : f x * μ₁ x ≠ 0) (e₂ : f x * μ₂ x ≠ 0) :
    W₁ = W₂ ↔ fderiv ℝ (fun y => Real.log (f y * μ₁ y) - Real.log (f y * μ₂ y)) x = 0 := by
  rw [(entry_log_ratio_hasFDerivAt f μ₁ μ₂ W₁ W₂ c x h₁ h₂ e₁ e₂).fderiv, smul_eq_zero,
    sub_eq_zero]
  have hk : (1 / c ^ 2 : ℝ) ≠ 0 := one_div_ne_zero (pow_ne_zero 2 hc)
  constructor
  · intro h
    exact Or.inr h
  · rintro (h | h)
    · exact absurd h hk
    · exact h

/-- (c′) **On an open preconnected set of places**: the two makes need the same work reading per
unit rest amount at every place of `s` exactly when `ln(f μ₁) − ln(f μ₂)` is the same at every
place of `s`. -/
theorem same_holding_on_connected_iff {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    (f μ₁ μ₂ : E → ℝ) (W₁ W₂ : E → E →L[ℝ] ℝ) (c : ℝ) (s : Set E) (hc : c ≠ 0)
    (hs : IsOpen s) (hconn : IsPreconnected s)
    (h₁ : ∀ x ∈ s, HasFDerivAt (fun y => f y * μ₁ y) ((f x * μ₁ x / c ^ 2) • W₁ x) x)
    (h₂ : ∀ x ∈ s, HasFDerivAt (fun y => f y * μ₂ y) ((f x * μ₂ x / c ^ 2) • W₂ x) x)
    (e₁ : ∀ x ∈ s, f x * μ₁ x ≠ 0) (e₂ : ∀ x ∈ s, f x * μ₂ x ≠ 0) :
    (∀ x ∈ s, W₁ x = W₂ x) ↔
      ∀ x ∈ s, ∀ y ∈ s, Real.log (f x * μ₁ x) - Real.log (f x * μ₂ x) =
        Real.log (f y * μ₁ y) - Real.log (f y * μ₂ y) := by
  have hd : ∀ x ∈ s, HasFDerivAt (fun y => Real.log (f y * μ₁ y) - Real.log (f y * μ₂ y))
      ((1 / c ^ 2) • (W₁ x - W₂ x)) x := fun x hx =>
    entry_log_ratio_hasFDerivAt f μ₁ μ₂ (W₁ x) (W₂ x) c x (h₁ x hx) (h₂ x hx) (e₁ x hx) (e₂ x hx)
  constructor
  · intro hW x hx y hy
    have hdiff : DifferentiableOn ℝ
        (fun y => Real.log (f y * μ₁ y) - Real.log (f y * μ₂ y)) s :=
      fun z hz => (hd z hz).differentiableAt.differentiableWithinAt
    have hzero : s.EqOn (fderiv ℝ (fun y => Real.log (f y * μ₁ y) - Real.log (f y * μ₂ y))) 0 := by
      intro z hz
      rw [(hd z hz).fderiv, hW z hz, sub_self, smul_zero]
      rfl
    exact hs.is_const_of_fderiv_eq_zero hconn hdiff hzero hx hy
  · intro hconst x hx
    have hev : (fun y => Real.log (f y * μ₁ y) - Real.log (f y * μ₂ y)) =ᶠ[nhds x]
        fun _ => Real.log (f x * μ₁ x) - Real.log (f x * μ₂ x) := by
      filter_upwards [hs.mem_nhds hx] with z hz
      exact hconst z hz x hx
    have h0 : HasFDerivAt (fun y => Real.log (f y * μ₁ y) - Real.log (f y * μ₂ y))
        (0 : E →L[ℝ] ℝ) x :=
      (hasFDerivAt_const (Real.log (f x * μ₁ x) - Real.log (f x * μ₂ x)) x).congr_of_eventuallyEq
        hev
    have h3 := (hd x hx).unique h0
    rw [smul_eq_zero, sub_eq_zero] at h3
    rcases h3 with h | h
    · exact absurd h (one_div_ne_zero (pow_ne_zero 2 hc))
    · exact h

/-- (d) **The general counterexample, in every real normed space of places.** For every make that
meets its balance at `x` with the work reading `W`, and every ratio `ρ` with a derivative and
`ρ x ≠ 0`, the probe of rest amount `ρ·μ` meets the balance at `x` with `W + (c²/ρ x) • ρ'`. -/
theorem balance_for_every_ratio_anySpace {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    (f μ ρ : E → ℝ) (W ρ' : E →L[ℝ] ℝ) (c : ℝ) (x : E) (hc : c ≠ 0)
    (h : HasFDerivAt (fun y => f y * μ y) ((f x * μ x / c ^ 2) • W) x)
    (hρ : HasFDerivAt ρ ρ' x) (hρx : ρ x ≠ 0) :
    HasFDerivAt (fun y => f y * (ρ y * μ y))
      ((f x * (ρ x * μ x) / c ^ 2) • (W + (c ^ 2 / ρ x) • ρ')) x := by
  have d := hρ.mul h
  have e : (fun y => f y * (ρ y * μ y)) = fun y => ρ y * (f y * μ y) := by
    funext y
    ring
  rw [e]
  convert d using 1
  ext v
  simp only [ContinuousLinearMap.add_apply, ContinuousLinearMap.coe_smul', Pi.smul_apply,
    smul_eq_mul]
  field_simp

end DeriveUnitsA2

#print axioms DeriveUnitsA2.action_same_in_A_units
#print axioms DeriveUnitsA2.energy_factor_from_action
#print axioms DeriveUnitsA2.log_entry_ratio_hasDerivAt
#print axioms DeriveUnitsA2.log_entry_ratio_eq
#print axioms DeriveUnitsA2.make_ratio_eq_work_difference
#print axioms DeriveUnitsA2.one_rate_iff_work_difference_integral_zero
#print axioms DeriveUnitsA2.make_ratio_along_path
#print axioms DeriveUnitsA2.balance_for_every_ratio
#print axioms DeriveUnitsA2.ratio_of_built_probe
#print axioms DeriveUnitsA2.mode_frequency_ratio
#print axioms DeriveUnitsA2.mode_ratio_same_iff
#print axioms DeriveUnitsA2.anchor_time_energy_in_A
#print axioms DeriveUnitsA2.entry_log_ratio_hasFDerivAt
#print axioms DeriveUnitsA2.same_holding_iff_ratio_stationary
#print axioms DeriveUnitsA2.same_holding_on_connected_iff
#print axioms DeriveUnitsA2.balance_for_every_ratio_anySpace
