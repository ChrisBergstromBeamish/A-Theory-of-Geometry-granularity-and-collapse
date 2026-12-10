import Mathlib

/-!
# The minimum proof chain

Written 10 December 2026, on the author's "Good." (msg_1835) to the minimum chain, and his words "think
like a software engineer here and build the simplest proof and also use data abstraction to make sure
it's easy to understand".

New and self-contained: Mathlib only, nothing from the older library (msg_1806). No `sorry`, no `admit`,
no axiom declaration.

How to read this file: three layers, each using only the layer above it.

* **Layer 1, one premise: `Balance`.** A body's energy in A's units, `μ C² γ f`, changes by exactly the
  work done on it from outside, converted by the clock rate (axioms A3.1 and A3.2, read for one body).
  Its three consequences:
  * `Balance.held`: a body held still (γ = 1). THE ONE INTEGRAL.
  * `Balance.held_to_infinity`: the same, out to infinite distance. The clock rate at every place.
  * `Balance.let_go`: a body let go (no outside work). γ · f does not change.
* **Layer 2, one number: `factor f P Q = f Q / f P`**, which is 1 + z. `factor_eq_exp_work` says it is
  the exponential of the one integral; `factor_chain` says it multiplies along N places.
* **Layer 3, the consequences, each one step from the one number:** `mass`, `clocks`, `scale`, `rulers`,
  and where one fixed amount stops holding: `one_fixed_amount_iff_no_work`, `fixed_amount_miss`.

Two "f"s. `f` (in this file also `φ`, the same thing along a path) is the clock rate. The bold **f** of
"f dot dr" is the force per unit amount that holds a body still; along a path its reading per unit of the
path's parameter is `w`, so the integral of **f** · d**r** along the path is `∫ w`.

Every statement holds for any type of places, any path, any force reading and any number N of places.
Labels on the hypotheses: DEFINITION (an axiom of A1 or A3, or a definition), DERIVED (with where),
IMPORT (special relativity at a place), or mathematics (so that a derivative or an integral is defined).
-/

namespace MinimalChain

open MeasureTheory Filter Topology Set
open scoped InnerProductSpace

/-! ## Layer 1. One premise: the balance -/

/-- **The balance.** Along a path with parameter `s` in the set `S`:

* `φ s` is the clock rate where the body is;
* `g s` is the body's energy factor γ, read by the observer on a platform where the body is
  (`g = 1`: the body is held still);
* `w s` is the work done on the body from outside per unit rest amount, per unit of `s`, read where
  the body is.

The body of rest amount `μ` has the entry `μ C² γ f` in A's units (A3.2). The entry changes by exactly
the outside work, converted by the clock rate (A3.1): `d(μ C² γ f) = f · μ w ds`.

Labels: `bal` DEFINITION (axioms A3.1 and A3.2); for a body in free motion it is DERIVED for an
arrangement that does not change in time (BRIDGE_PROOF D1). `pos` DEFINITION (A1, f > 0). `C_ne`,
`μ_ne` DEFINITION. -/
structure Balance (C μ : ℝ) (φ g w : ℝ → ℝ) (S : Set ℝ) : Prop where
  C_ne : C ≠ 0
  μ_ne : μ ≠ 0
  pos : ∀ s ∈ S, 0 < φ s
  bal : ∀ s ∈ S, HasDerivAt (fun s => μ * C ^ 2 * (g s * φ s)) (φ s * (μ * w s)) s

/-- The clock step along the path, for a body held still: `d ln f = w ds / C²`. A step inside the
proofs of `Balance.held` and `Balance.held_to_infinity`. -/
theorem Balance.clock_step {C μ : ℝ} {φ g w : ℝ → ℝ} {S : Set ℝ}
    (B : Balance C μ φ g w S) (hg : ∀ s, g s = 1) :
    ∀ s ∈ S, HasDerivAt (fun s => Real.log (φ s)) (w s / C ^ 2) s := by
  intro s hs
  have hC := B.C_ne
  have hμ := B.μ_ne
  have hC2 : C ^ 2 ≠ 0 := pow_ne_zero 2 hC
  have e : (fun y => μ * C ^ 2 * (g y * φ y) / (μ * C ^ 2)) = fun y => φ y := by
    funext y
    rw [hg y, one_mul]
    field_simp
  have h := (B.bal s hs).div_const (μ * C ^ 2)
  rw [e] at h
  have h2 := (h.congr_deriv (show φ s * (μ * w s) / (μ * C ^ 2) = φ s * w s / C ^ 2 by
    field_simp)).log (ne_of_gt (B.pos s hs))
  exact h2.congr_deriv (by field_simp [ne_of_gt (B.pos s hs)])

/-- **ROOT 1, a body held still: THE ONE INTEGRAL.** For a body held still (γ = 1) and carried along
any path from `s = a` to `s = b`, the clock rates at the two ends differ by the work integral:
`f(b) = f(a) · exp(∫ w / C²)`. The left side depends only on the two ends, so every path gives the
same value.

Labels: `B` DEFINITION (the balance); `hg` DEFINITION (held still); `hw` mathematics (the integral is
defined). -/
theorem Balance.held {C μ : ℝ} {φ g w : ℝ → ℝ} {a b : ℝ}
    (B : Balance C μ φ g w (uIcc a b)) (hg : ∀ s, g s = 1)
    (hw : ContinuousOn w (uIcc a b)) :
    φ b = φ a * Real.exp ((∫ s in a..b, w s) / C ^ 2) := by
  have hlog := B.clock_step hg
  have hint : IntervalIntegrable (fun s => w s / C ^ 2) volume a b :=
    (hw.div_const (C ^ 2)).intervalIntegrable
  have hFTC := intervalIntegral.integral_eq_sub_of_hasDerivAt hlog hint
  have hdiv : (∫ s in a..b, w s / C ^ 2) = (∫ s in a..b, w s) / C ^ 2 := by
    rw [intervalIntegral.integral_div]
  have ha := B.pos a left_mem_uIcc
  have hb := B.pos b right_mem_uIcc
  rw [← hdiv, hFTC, Real.exp_sub, Real.exp_log ha, Real.exp_log hb]
  field_simp

/-- **ROOT 1, held still, out to infinite distance: the clock rate at every place.** The same balance
along a path from the place at `s = a` out to infinite distance, on which the clock rate tends to 1
(A's units) and the work integral converges. Then `f(a) = exp(−∫ w / C²)`: the author's "the curvature
as a function of r in any place is just f(r)".

Labels: `B` DEFINITION (the balance); `hg` DEFINITION (held still); `hw` mathematics (the integral
converges); `hA` DEFINITION (A's units: the clock rate is 1 at infinite distance). -/
theorem Balance.held_to_infinity {C μ : ℝ} {φ g w : ℝ → ℝ} {a : ℝ}
    (B : Balance C μ φ g w (Ici a)) (hg : ∀ s, g s = 1)
    (hw : IntegrableOn (fun s => w s / C ^ 2) (Ioi a))
    (hA : Tendsto φ atTop (𝓝 1)) :
    φ a = Real.exp (-∫ s in Ioi a, w s / C ^ 2) := by
  have hlog := B.clock_step hg
  have hlim : Tendsto (fun s => Real.log (φ s)) atTop (𝓝 0) := by
    have h := ((Real.continuousAt_log one_ne_zero).tendsto).comp hA
    rw [Real.log_one] at h
    exact h
  have hI := integral_Ioi_of_hasDerivAt_of_tendsto' hlog hw hlim
  rw [hI, zero_sub, neg_neg]
  exact (Real.exp_log (B.pos a (mem_Ici.mpr le_rfl))).symm

/-- **ROOT 1, a body let go: γ · f does not change.** With no work done on the body from outside
(`w = 0` on the way), its energy in A's units per unit of its own, `γ · f`, is the same at the two ends.

Labels: `B` DEFINITION (the balance; DERIVED for free motion in an arrangement that does not change in
time, BRIDGE_PROOF D1); `hw` DEFINITION (let go: no outside work). -/
theorem Balance.let_go {C μ : ℝ} {φ g w : ℝ → ℝ} {a b : ℝ}
    (B : Balance C μ φ g w (uIcc a b)) (hw : ∀ s ∈ uIcc a b, w s = 0) :
    g b * φ b = g a * φ a := by
  have hC2 : C ^ 2 ≠ 0 := pow_ne_zero 2 B.C_ne
  have hzero : ∀ s ∈ uIcc a b, HasDerivAt (fun s => μ * C ^ 2 * (g s * φ s)) 0 s := by
    intro s hs
    exact (B.bal s hs).congr_deriv (by rw [hw s hs]; ring)
  have hFTC := intervalIntegral.integral_eq_sub_of_hasDerivAt (f' := fun _ => (0 : ℝ)) hzero
    intervalIntegrable_const
  rw [intervalIntegral.integral_zero] at hFTC
  have h : μ * C ^ 2 * (g b * φ b) = μ * C ^ 2 * (g a * φ a) := by linarith
  exact mul_left_cancel₀ (mul_ne_zero B.μ_ne hC2) h

/-! ## Layer 2. One number: the factor between two places -/

/-- **THE ONE NUMBER.** The factor between two places `P` and `Q`: `f Q / f P`, which is 1 + z, the
redshift of light climbing from `P` to `Q`. Everything in Layer 3 uses only this number. -/
noncomputable def factor {X : Type*} (f : X → ℝ) (P Q : X) : ℝ := f Q / f P

/-- **The one number is the exponential of the one integral.** Any type of places `X`, any clock rate
`f`, any path `x` from `P = x a` to `Q = x b`, with `W = ∫ w` the integral of **f** · d**r** along it:
`factor f P Q = exp(W / C²)`. Every path between the two places gives the same value.

Labels: as in `Balance.held`. -/
theorem factor_eq_exp_work {X : Type*} {C μ : ℝ} (f : X → ℝ) (x : ℝ → X) {g w : ℝ → ℝ} {a b : ℝ}
    (B : Balance C μ (fun s => f (x s)) g w (uIcc a b)) (hg : ∀ s, g s = 1)
    (hw : ContinuousOn w (uIcc a b)) :
    factor f (x a) (x b) = Real.exp ((∫ s in a..b, w s) / C ^ 2) := by
  have h : f (x b) = f (x a) * Real.exp ((∫ s in a..b, w s) / C ^ 2) := B.held hg hw
  have ha : 0 < f (x a) := B.pos a left_mem_uIcc
  unfold factor
  rw [h]
  field_simp

/-- **The one number along N places.** Any type of places, any chain of places `p 0, p 1, …, p N`,
for every `N`, with a positive clock rate at each. (i) The factors of the links multiply to the factor
between the ends; every place in between drops out. (ii) If each link's factor is the exponential of
that link's own integral `I k` (the one integral on that link, divided by C²), then the factor between
the ends is the exponential of the sum of the links' integrals.

Labels: `hpos` DEFINITION (A1, f > 0); `hlink` DERIVED (`factor_eq_exp_work` on each link). -/
theorem factor_chain {X : Type*} (f : X → ℝ) (p : ℕ → X) (I : ℕ → ℝ) (N : ℕ)
    (hpos : ∀ k ≤ N, 0 < f (p k))
    (hlink : ∀ k < N, factor f (p k) (p (k + 1)) = Real.exp (I k)) :
    (∏ k ∈ Finset.range N, factor f (p k) (p (k + 1))) = factor f (p 0) (p N) ∧
      factor f (p 0) (p N) = Real.exp (∑ k ∈ Finset.range N, I k) := by
  have hprod : (∏ k ∈ Finset.range N, factor f (p k) (p (k + 1))) = factor f (p 0) (p N) := by
    clear hlink
    induction N with
    | zero =>
      have h0 := hpos 0 le_rfl
      simp [factor, div_self h0.ne']
    | succ n ih =>
      have ih' := ih (fun k hk => hpos k (Nat.le_succ_of_le hk))
      have hn := hpos n (Nat.le_succ n)
      have h0 := hpos 0 (Nat.zero_le _)
      rw [Finset.prod_range_succ, ih']
      unfold factor
      field_simp
  refine ⟨hprod, ?_⟩
  rw [← hprod, Real.exp_sum]
  exact Finset.prod_congr rfl (fun k hk => hlink k (Finset.mem_range.mp hk))

/-! ## Layer 3. The consequences, each one step from the one number -/

/-- **Mass (the author's paragraph "Mass").** A3, item 3: `f · m = 𝓜` at every place, with the same `𝓜`
everywhere; `m` is the amount that the law of gravity of the observer on a platform holds there. Then
`m P = factor · m Q`, and, when `𝓜 ≠ 0`, `m P / m Q = factor`.

Labels: `hP`, `hQ` DEFINITION (A3, item 3, at P and at Q); `fP`, `fQ` DEFINITION (A1, f > 0). -/
theorem mass {X : Type*} (f m : X → ℝ) (𝓜 : ℝ) (P Q : X)
    (hP : f P * m P = 𝓜) (hQ : f Q * m Q = 𝓜) (fP : 0 < f P) (fQ : 0 < f Q) :
    m P = factor f P Q * m Q ∧ (𝓜 ≠ 0 → m P / m Q = factor f P Q) := by
  have eP : m P = 𝓜 / f P := (eq_div_iff fP.ne').mpr (by rw [mul_comm]; exact hP)
  have eQ : m Q = 𝓜 / f Q := (eq_div_iff fQ.ne').mpr (by rw [mul_comm]; exact hQ)
  unfold factor
  refine ⟨?_, fun h𝓜 => ?_⟩
  · rw [eP, eQ]
    field_simp
  · rw [eP, eQ]
    field_simp

/-- **Clocks.** `f` is the clock rate: a clock at rest at a place keeps the share `f` of the time `T`
of the observer at infinite distance, `dτ = f dT`. At every moment `T` (the arrangement may change in
time), two clocks tick in the ratio of their rates: `dτ_Q / dτ_P = factor`.

Labels: `hP`, `hQ` DEFINITION (f is the clock rate: dτ = f dT, at P and at Q). -/
theorem clocks {X : Type*} (f : X → ℝ) (τ : X → ℝ → ℝ) (P Q : X) (T : ℝ)
    (hP : HasDerivAt (τ P) (f P) T) (hQ : HasDerivAt (τ Q) (f Q) T) :
    deriv (τ Q) T / deriv (τ P) T = factor f P Q := by
  unfold factor
  rw [hP.deriv, hQ.deriv]

/-- **Scale (a): the observer let go at rest at Q arrives at P with energy factor γ = factor.** The
path `x` runs from `Q = x a`, where it is let go at rest (`g a = 1`), to `P = x b`, with no outside work
on the way.

Labels: `B` DEFINITION (the balance; DERIVED for free motion in an arrangement that does not change in
time, BRIDGE_PROOF D1); `hw` DEFINITION (let go); `hrest` DEFINITION (at rest at Q). -/
theorem scale {X : Type*} {C μ : ℝ} (f : X → ℝ) (x : ℝ → X) {g w : ℝ → ℝ} {a b : ℝ}
    (B : Balance C μ (fun s => f (x s)) g w (uIcc a b))
    (hw : ∀ s ∈ uIcc a b, w s = 0) (hrest : g a = 1) :
    g b = factor f (x b) (x a) := by
  have h : g b * f (x b) = g a * f (x a) := B.let_go hw
  have hb : 0 < f (x b) := B.pos b right_mem_uIcc
  unfold factor
  rw [hrest, one_mul] at h
  exact (eq_div_iff hb.ne').mpr h

/-- **Scale (b): what the falling observer's rulers read of P's.** `S` is the space of steps at P, with
P's own rulers as its inner product: any real inner-product space, so any rulers and any number of
distance coordinates. `V` is the falling observer's velocity on P's instruments, with energy factor
`Γ`: `⟪V, V⟫ = C²(1 − 1/Γ²)`. `σ` is its reading of the steps of P's platform. Then a step `t • V` along
its fall that P's rulers read as ℓ_P, its rulers read as ℓ_P/Γ; and across its fall (`⟪V, u⟫ = 0`) the
two read the same.

Labels: `hV`, `hσ` IMPORT (special relativity at a place); `hC`, `hΓ` DEFINITION. -/
theorem rulers {S : Type*} [NormedAddCommGroup S] [InnerProductSpace ℝ S]
    (C Γ : ℝ) (hC : C ≠ 0) (hΓ : 0 < Γ) (V : S) (σ : S → S → ℝ)
    (hV : ⟪V, V⟫_ℝ = C ^ 2 * (1 - 1 / Γ ^ 2))
    (hσ : ∀ u v, σ u v = ⟪u, v⟫_ℝ - ⟪V, u⟫_ℝ * ⟪V, v⟫_ℝ / C ^ 2) :
    σ V V = ⟪V, V⟫_ℝ / Γ ^ 2 ∧
      (∀ t : ℝ, Real.sqrt (σ (t • V) (t • V)) = Real.sqrt ⟪t • V, t • V⟫_ℝ / Γ) ∧
      (∀ u, ⟪V, u⟫_ℝ = 0 → ∀ v, σ u v = ⟪u, v⟫_ℝ) := by
  have hC2 : C ^ 2 ≠ 0 := pow_ne_zero 2 hC
  have hΓ2 : Γ ^ 2 ≠ 0 := pow_ne_zero 2 hΓ.ne'
  have key : ∀ t : ℝ, σ (t • V) (t • V) = ⟪t • V, t • V⟫_ℝ / Γ ^ 2 := by
    intro t
    rw [hσ]
    simp only [real_inner_smul_left, real_inner_smul_right]
    rw [hV]
    field_simp
    ring
  refine ⟨?_, fun t => ?_, fun u hu v => ?_⟩
  · have h := key 1
    simpa using h
  · rw [key t, Real.sqrt_div' _ (sq_nonneg Γ), Real.sqrt_sq hΓ.le]
  · rw [hσ, hu]
    ring

/-- **Where one fixed amount stops holding.** The premise of general relativity: one fixed amount, the
same in the law of gravity of every observer. With A3, item 3 (`f · m = 𝓜` at P and at Q, `𝓜 ≠ 0`):
the two observers' laws hold the same amount exactly when the one number is 1.

Labels: `hP`, `hQ` DEFINITION (A3, item 3); `fP` DEFINITION (A1, f > 0); `h𝓜` DEFINITION. -/
theorem one_fixed_amount_iff {X : Type*} (f m : X → ℝ) (𝓜 : ℝ) (P Q : X)
    (hP : f P * m P = 𝓜) (hQ : f Q * m Q = 𝓜) (fP : 0 < f P) (h𝓜 : 𝓜 ≠ 0) :
    m P = m Q ↔ factor f P Q = 1 := by
  unfold factor
  rw [div_eq_one_iff_eq fP.ne']
  constructor
  · intro h
    have hm : m Q ≠ 0 := by
      intro h0
      rw [h0, mul_zero] at hQ
      exact h𝓜 hQ.symm
    have e : f Q * m Q = f P * m Q := by rw [hQ, ← h, hP]
    exact mul_right_cancel₀ hm e
  · intro h
    have e : f P * m P = f P * m Q := by rw [hP, ← h, hQ]
    exact mul_left_cancel₀ fP.ne' e

/-- **Where one fixed amount stops holding, in terms of the one integral.** With the one number equal
to `exp(W / C²)` (`factor_eq_exp_work`), `W` the integral of **f** · d**r** between the two places: the
two observers' laws hold the same amount exactly when `W = 0`.

Labels: as in `one_fixed_amount_iff`; `hW` DERIVED (`factor_eq_exp_work`); `hC` DEFINITION. -/
theorem one_fixed_amount_iff_no_work {X : Type*} (f m : X → ℝ) (𝓜 C W : ℝ) (P Q : X)
    (hP : f P * m P = 𝓜) (hQ : f Q * m Q = 𝓜) (fP : 0 < f P) (h𝓜 : 𝓜 ≠ 0)
    (hC : C ≠ 0) (hW : factor f P Q = Real.exp (W / C ^ 2)) :
    m P = m Q ↔ W = 0 := by
  rw [one_fixed_amount_iff f m 𝓜 P Q hP hQ fP h𝓜, hW, Real.exp_eq_one_iff, div_eq_zero_iff]
  constructor
  · rintro (h | h)
    · exact h
    · exact absurd h (pow_ne_zero 2 hC)
  · exact Or.inl

/-- **The size of the miss.** The amount that Q's law holds, `m Q = 𝓜 / f Q`, kept unchanged at P, is
`f P · m Q` in A's units. It misses the complete amount `𝓜` by exactly `𝓜 (1 − f P / f Q)`.

Labels: `hQ` DEFINITION (A3, item 3, at Q); `fQ` DEFINITION (A1, f > 0). -/
theorem fixed_amount_miss {X : Type*} (f m : X → ℝ) (𝓜 : ℝ) (P Q : X)
    (hQ : f Q * m Q = 𝓜) (fQ : 0 < f Q) :
    𝓜 - f P * m Q = 𝓜 * (1 - f P / f Q) := by
  have eQ : m Q = 𝓜 / f Q := (eq_div_iff fQ.ne').mpr (by rw [mul_comm]; exact hQ)
  rw [eQ]
  field_simp

end MinimalChain

#print axioms MinimalChain.Balance.held
#print axioms MinimalChain.Balance.held_to_infinity
#print axioms MinimalChain.Balance.let_go
#print axioms MinimalChain.factor_eq_exp_work
#print axioms MinimalChain.factor_chain
#print axioms MinimalChain.mass
#print axioms MinimalChain.clocks
#print axioms MinimalChain.scale
#print axioms MinimalChain.rulers
#print axioms MinimalChain.one_fixed_amount_iff
#print axioms MinimalChain.one_fixed_amount_iff_no_work
#print axioms MinimalChain.fixed_amount_miss
