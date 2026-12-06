import Mathlib

/-!
# CHECK-DERIVE-UNITS-A2: the checker's own scratch statements

Written 6 December 2026 by the independent checker of `DERIVE-UNITS-A2.md`. Not a file of any
library; compiled with `lake -d LEAN\gemini env lean CheckUnitsA2.lean` (no build).
Imports Mathlib only: no statement of the deriver's scratch and no library theorem is called, so
each result below is recomputed on its own route.

* (K1) `energy_factor_iff_action_kept`, `rate_needed`: the iff of step 2 holds with ONE nonzero
  action and the duration factor `1/f` (RATE); without RATE the converse fails.
* (K2) `entry_log_ratio_hasFDerivAt`, `same_holding_iff_ratio_stationary`: in every real normed
  space of places, at ONE place, two makes need the same work reading per unit rest amount exactly
  when the logarithm of the ratio of their entries is stationary there (the exact pointwise class
  of Document 6's 3.1 (ii)).
* (K2') `make_ratio_integral`: the make ratio along a path, by the fundamental theorem of calculus
  (not through OB-2).
* (K3) `balance_for_every_ratio_anySpace`: the general counterexample in every real normed space.
* (K3') `closed_tour_A31`: a closed tour with conversions keeping the local energy returns no
  energy, whatever the ratios (telescoping of the A's-units entries).
* (K4) `mode_ratio_iff`; (K5) `anchor_units_iff_vibration_integral`; (K7) `kg_ratio_iff`.
-/

open Real

namespace CheckUnitsA2

/-- (K1) Given RATE (a duration `Δτ` of the observer's clock is `Δτ/f` of A's time), the energy
factor `κ` equals the clock rate `f` exactly when one nonzero action `E·Δτ` is the same number in
A's units. -/
theorem energy_factor_iff_action_kept (f κ E Δτ : ℝ) (hf : f ≠ 0) (hE : E ≠ 0) (hτ : Δτ ≠ 0) :
    (κ * E) * (Δτ / f) = E * Δτ ↔ κ = f := by
  have hEτ : E * Δτ ≠ 0 := mul_ne_zero hE hτ
  have key : (κ * E) * (Δτ / f) = κ * (E * Δτ) / f := by ring
  rw [key, div_eq_iff hf]
  constructor
  · intro h
    have h2 : κ * (E * Δτ) = f * (E * Δτ) := by rw [h]; ring
    exact mul_right_cancel₀ hEτ h2
  · rintro rfl
    ring

/-- (K1c) Without RATE the converse fails: an energy factor `2f` with durations by `1/(2f)` keeps
every action, and `2f ≠ f`. -/
theorem rate_needed (f : ℝ) (hf : f ≠ 0) :
    ∃ κ δ : ℝ, κ ≠ f ∧ ∀ E Δτ : ℝ, (κ * E) * (δ * Δτ) = E * Δτ := by
  refine ⟨2 * f, 1 / (2 * f), ?_, ?_⟩
  · intro h
    apply hf
    linarith
  · intro E Δτ
    have h2 : (2 * f) * (1 / (2 * f)) = 1 :=
      mul_one_div_cancel (mul_ne_zero two_ne_zero hf)
    calc (2 * f * E) * (1 / (2 * f) * Δτ) = ((2 * f) * (1 / (2 * f))) * (E * Δτ) := by ring
      _ = E * Δτ := by rw [h2, one_mul]

/-- (K2) At one place `x` of any real normed space, with the balance of each make there
(`C²∇(f μₖ) = f μₖ Wₖ`, written `HasFDerivAt` with `(f μₖ / c²) • Wₖ`), the logarithm of the ratio
of the two entries has the derivative `(1/c²) • (W₁ − W₂)`. -/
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

/-- (K2) **The exact pointwise class of "the same holding force per unit rest amount for every
body at a place".** At one place, two makes need the same work reading per unit rest amount, in
every direction, exactly when the logarithm of the ratio of their entries is stationary there. No
statement about any other place enters. -/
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

/-- (K2'') **On a connected open set of places.** With the balance of each make at every place of
an open preconnected set `s`, the two makes need the same work reading per unit rest amount at
every place of `s` exactly when the logarithm of the ratio of their entries is the same at every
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

/-- (K2') The make ratio along a path, by the fundamental theorem of calculus. -/
theorem make_ratio_integral (f μ₁ μ₂ w₁ w₂ : ℝ → ℝ) (c a b : ℝ)
    (h₁ : ∀ s ∈ Set.uIcc a b,
      HasDerivAt (fun s => f s * μ₁ s) (f s * μ₁ s * (w₁ s / c ^ 2)) s)
    (h₂ : ∀ s ∈ Set.uIcc a b,
      HasDerivAt (fun s => f s * μ₂ s) (f s * μ₂ s * (w₂ s / c ^ 2)) s)
    (hf : ∀ s ∈ Set.uIcc a b, 0 < f s) (hμ₁ : ∀ s ∈ Set.uIcc a b, 0 < μ₁ s)
    (hμ₂ : ∀ s ∈ Set.uIcc a b, 0 < μ₂ s)
    (hw : ContinuousOn (fun s => (w₁ s - w₂ s) / c ^ 2) (Set.uIcc a b)) :
    ∫ s in a..b, (w₁ s - w₂ s) / c ^ 2 = Real.log ((μ₁ b / μ₂ b) / (μ₁ a / μ₂ a)) := by
  have hd : ∀ s ∈ Set.uIcc a b,
      HasDerivAt (fun s => Real.log (f s * μ₁ s) - Real.log (f s * μ₂ s))
        ((w₁ s - w₂ s) / c ^ 2) s := by
    intro s hs
    have e₁ : f s * μ₁ s ≠ 0 := (mul_pos (hf s hs) (hμ₁ s hs)).ne'
    have e₂ : f s * μ₂ s ≠ 0 := (mul_pos (hf s hs) (hμ₂ s hs)).ne'
    have d := ((h₁ s hs).log e₁).sub ((h₂ s hs).log e₂)
    have hfs : f s ≠ 0 := (hf s hs).ne'
    have hm₁ : μ₁ s ≠ 0 := (hμ₁ s hs).ne'
    have hm₂ : μ₂ s ≠ 0 := (hμ₂ s hs).ne'
    convert d using 1
    field_simp
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hd hw.intervalIntegrable]
  have ha := Set.left_mem_uIcc (a := a) (b := b)
  have hb := Set.right_mem_uIcc (a := a) (b := b)
  have fa := (hf a ha).ne'
  have fb := (hf b hb).ne'
  have m1a := (hμ₁ a ha).ne'
  have m1b := (hμ₁ b hb).ne'
  have m2a := (hμ₂ a ha).ne'
  have m2b := (hμ₂ b hb).ne'
  show Real.log (f b * μ₁ b) - Real.log (f b * μ₂ b) -
      (Real.log (f a * μ₁ a) - Real.log (f a * μ₂ a)) = _
  rw [Real.log_mul fb m1b, Real.log_mul fb m2b, Real.log_mul fa m1a, Real.log_mul fa m2a,
    Real.log_div (div_ne_zero m1b m2b) (div_ne_zero m1a m2a), Real.log_div m1b m2b,
    Real.log_div m1a m2a]
  ring

/-- (K3) **The general counterexample, in every real normed space of places.** For every make
that meets its balance at `x` with the work reading `W`, and every ratio `ρ` with a derivative and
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

/-- (K3') A closed tour of `N` legs: `a i` is the body's entry in A's units as it leaves the `i`-th
place (a conversion between makes at a place keeps the local energy, so it keeps the entry); the
work delivered on leg `i` is `a i − a (i+1)`. The work delivered plus the final entry is the first
entry, whatever the ratios of the makes: A3.1 holds on every member. -/
theorem closed_tour_A31 (N : ℕ) (a : ℕ → ℝ) :
    (∑ i ∈ Finset.range N, (a i - a (i + 1))) + a N = a 0 := by
  rw [Finset.sum_range_sub']
  ring

/-- (K4) Pure modes of two makes with whole actions at two places, the same whole numbers: their
frequency ratio is the same at both places exactly when their energy ratio is. -/
theorem mode_ratio_iff (n₁ n₂ sP sQ ω₁P ω₂P ω₁Q ω₂Q : ℝ) (hsP : sP ≠ 0) (hsQ : sQ ≠ 0)
    (hn₁ : n₁ ≠ 0) (hn₂ : n₂ ≠ 0) (hωP : ω₂P ≠ 0) (hωQ : ω₂Q ≠ 0) :
    ω₁P / ω₂P = ω₁Q / ω₂Q ↔
      (n₁ * sP * ω₁P) / (n₂ * sP * ω₂P) = (n₁ * sQ * ω₁Q) / (n₂ * sQ * ω₂Q) := by
  have eP : (n₁ * sP * ω₁P) / (n₂ * sP * ω₂P) = (n₁ / n₂) * (ω₁P / ω₂P) := by
    field_simp
  have eQ : (n₁ * sQ * ω₁Q) / (n₂ * sQ * ω₂Q) = (n₁ / n₂) * (ω₁Q / ω₂Q) := by
    field_simp
  rw [eP, eQ]
  have hk : n₁ / n₂ ≠ 0 := div_ne_zero hn₁ hn₂
  constructor
  · intro h
    rw [h]
  · intro h
    exact mul_left_cancel₀ hk h

/-- (K5) With `d_O = exp(−(I_v − I_inst))` and `f_O/f_A = exp(I_inst)` (the clock step of the
instrument make), O's anchor time and energy units are A's after conversion exactly when the
vibration's own work integral `I_v` is zero. -/
theorem anchor_units_iff_vibration_integral (Iv Iinst fA fO : ℝ)
    (hf : fO / fA = Real.exp Iinst) :
    Real.exp (-(Iv - Iinst)) = fO / fA ↔ Iv = 0 := by
  rw [hf]
  constructor
  · intro h
    have := Real.exp_injective h
    linarith
  · intro h
    rw [h, zero_sub, neg_neg]

/-- (K7) The K_G receiver with the same `ν_G` at two places: its own frequency is the same at both
exactly when `λ_G (h_x − h_y) = 0`. -/
theorem kg_ratio_iff (ν lam hx hy : ℝ) (hν : 0 < ν) (hFx : 0 < 1 + lam * hx)
    (hFy : 0 < 1 + lam * hy) :
    ν * Real.sqrt (1 + lam * hx) = ν * Real.sqrt (1 + lam * hy) ↔ lam * (hx - hy) = 0 := by
  constructor
  · intro h
    have h1 : Real.sqrt (1 + lam * hx) = Real.sqrt (1 + lam * hy) := mul_left_cancel₀ hν.ne' h
    have h2 := (Real.sqrt_inj hFx.le hFy.le).mp h1
    linear_combination h2
  · intro h
    have h3 : 1 + lam * hx = 1 + lam * hy := by linear_combination h
    rw [h3]

end CheckUnitsA2

#print axioms CheckUnitsA2.energy_factor_iff_action_kept
#print axioms CheckUnitsA2.rate_needed
#print axioms CheckUnitsA2.entry_log_ratio_hasFDerivAt
#print axioms CheckUnitsA2.same_holding_iff_ratio_stationary
#print axioms CheckUnitsA2.same_holding_on_connected_iff
#print axioms CheckUnitsA2.make_ratio_integral
#print axioms CheckUnitsA2.balance_for_every_ratio_anySpace
#print axioms CheckUnitsA2.closed_tour_A31
#print axioms CheckUnitsA2.mode_ratio_iff
#print axioms CheckUnitsA2.anchor_units_iff_vibration_integral
#print axioms CheckUnitsA2.kg_ratio_iff
