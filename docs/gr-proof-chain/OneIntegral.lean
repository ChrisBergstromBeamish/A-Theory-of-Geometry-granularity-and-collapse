import Mathlib

/-!
# The one integral and its four consequences

Written 9 December 2026, on the author's msg_1814 to msg_1817: his "yes" (msg_1817) to rebuilding the
proof chain around the one integral and its four consequences. The text these theorems carry is the
section "From the Work Integral to Curved Space" of the page "Requirements of a Theory of General
Relativity": four paragraphs, Curvature, Mass, Scale and Clocks (msg_1816).

New and self-contained: Mathlib only, nothing from the older library (msg_1806). No `sorry`, no `admit`,
no axiom declaration. Each hypothesis that is a premise carries its label in a comment: DEFINITION (an
axiom of A1 or A3, or a definition), DERIVED (with where), IMPORT (special relativity at a place), or
mathematics (so that a derivative or an integral is defined).

Two "f"s, as in Part 1. `f` below is the clock rate. The bold **f** of "f dot dr" is the force per unit
amount that holds a body still; its reading for a step is `w`, so the integral of **f** · d**r** along
a path `x` is `∫ w (x s) (x' s) ds`.

The chain:
* 0. The one integral: `clock_rate_between_two_places` (copied from Part 1, same statement and proof),
  the same along every path; for N places the factors multiply: `factors_multiply`.
* 1. Curvature: `clock_rate_from_work_integral` (copied from Part 1, same statement and proof): the
  clock rate at every place, with the clock rate 1 at infinite distance.
* 2. Mass: `amount_ratio`.
* 3. Scale: `fall_energy_factor` (a) and `carrier_reads_rulers` (b).
* 4. Clocks: `clock_ratio`.
* The headline: `four_ratios_one_number`: the four ratios are the one number exp(W/C²), with W the
  integral of **f** · d**r** from P to Q along any path.
-/

namespace OneIntegral

open MeasureTheory Filter Topology Set
open scoped InnerProductSpace

/-! ## 0. The one integral

The two theorems below are copied from `GR-Dec 3\proof_chain\Part1Curvature.lean` (namespace
`Part1Curvature`, checked 9 December 2026, sha256 b96e6fb0…c1a9e), with the same statements and the same
proofs: scratch files cannot import each other. Their card is `P1S1_clock_rate_from_work_integral`. -/

/-- **0. The one integral, between two places** (copied from Part 1: `Part1Curvature.clock_rate_between_two_places`).
At one moment, `f` is the clock rate at each place and `w x` the work per unit rest amount that the
observer on a platform at `x` reads for a step (a linear map on steps). `γ` is any path between two
places, `γ'` its velocity. The probe of rest amount `μ ≠ 0` has the entry `μ C² f` in A's units (A3.2);
along the path it changes by the work the observer there reads, converted by the clock rate (A3.1): the
balance `hbal`. Then, along every such path, the clock rates of the two places differ by the work
integral: `ln f(Q) − ln f(P) = ∫ w·dr / C²`, so `f(Q) = f(P) · exp(∫ w·dr / C²)`. Every path gives the
same value, since the left side does not depend on the path. Any space of places, any path, any work
reading, any moment, moving parts included.

Labels: `hbal` DEFINITION (axioms A3.1 and A3.2, the probe's balance); `hpos` DEFINITION (A1, f > 0);
`hcont` mathematics (the integral is defined); `hC`, `hμ` DEFINITION. -/
theorem clock_rate_between_two_places {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    (C μ : ℝ) (hC : C ≠ 0) (hμ : μ ≠ 0)
    (f : E → ℝ) (w : E → E →L[ℝ] ℝ) (γ γ' : ℝ → E) (a b : ℝ)
    (hbal : ∀ s ∈ uIcc a b,
      HasDerivAt (fun s => μ * C ^ 2 * f (γ s)) (f (γ s) * (μ * w (γ s) (γ' s))) s)
    (hpos : ∀ s ∈ uIcc a b, 0 < f (γ s))
    (hcont : ContinuousOn (fun s => w (γ s) (γ' s)) (uIcc a b)) :
    Real.log (f (γ b)) - Real.log (f (γ a)) = ∫ s in a..b, w (γ s) (γ' s) / C ^ 2 ∧
      f (γ b) = f (γ a) * Real.exp (∫ s in a..b, w (γ s) (γ' s) / C ^ 2) := by
  have hC2 : C ^ 2 ≠ 0 := pow_ne_zero 2 hC
  -- step 1: the clock step along the path
  have hstep : ∀ s ∈ uIcc a b,
      HasDerivAt (fun s => f (γ s)) (f (γ s) * w (γ s) (γ' s) / C ^ 2) s := by
    intro s hs
    have h := (hbal s hs).div_const (μ * C ^ 2)
    have e : (fun y => μ * C ^ 2 * f (γ y) / (μ * C ^ 2)) = fun y => f (γ y) := by
      funext y; field_simp
    rw [e] at h
    exact h.congr_deriv (by field_simp)
  -- step 2: the logarithm of the clock rate
  have hlog : ∀ s ∈ uIcc a b,
      HasDerivAt (fun s => Real.log (f (γ s))) (w (γ s) (γ' s) / C ^ 2) s := by
    intro s hs
    have h := (hstep s hs).log (ne_of_gt (hpos s hs))
    exact h.congr_deriv (by field_simp [ne_of_gt (hpos s hs)])
  -- steps 3 and 4: the fundamental theorem of calculus
  have hint : IntervalIntegrable (fun s => w (γ s) (γ' s) / C ^ 2) volume a b :=
    (hcont.div_const (C ^ 2)).intervalIntegrable
  have hFTC := intervalIntegral.integral_eq_sub_of_hasDerivAt hlog hint
  refine ⟨hFTC.symm, ?_⟩
  -- step 5: the clock rate itself
  have ha := hpos a left_mem_uIcc
  have hb := hpos b right_mem_uIcc
  rw [hFTC, Real.exp_sub, Real.exp_log ha, Real.exp_log hb]
  field_simp

/-- **1. Curvature: the clock rate at every place, from the one integral** (copied from Part 1:
`Part1Curvature.clock_rate_from_work_integral`). The same balance along every path `γ` from the place
`γ a` out to infinite distance, on which the clock rate tends to 1 (A's units: A, the observer at
infinite distance, has `f = 1`) and the work integral converges. Then the clock rate at the place is
`f = exp(−I)`, with `I = ∫ w·dr / C²` the integral of f dot dr from the place out to infinite distance.
So the work integral fixes the clock rate at every place, at every moment, for every arrangement, moving
parts included: the author's "the curvature as a function of r in any place is just f(r)".

Labels: `hbal` DEFINITION (axioms A3.1 and A3.2); `hpos` DEFINITION (A1); `hint` mathematics (the
integral converges); `hA` DEFINITION (A's units). -/
theorem clock_rate_from_work_integral {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    (C μ : ℝ) (hC : C ≠ 0) (hμ : μ ≠ 0)
    (f : E → ℝ) (w : E → E →L[ℝ] ℝ) (γ γ' : ℝ → E) (a : ℝ)
    (hbal : ∀ s ∈ Ici a,
      HasDerivAt (fun s => μ * C ^ 2 * f (γ s)) (f (γ s) * (μ * w (γ s) (γ' s))) s)
    (hpos : ∀ s ∈ Ici a, 0 < f (γ s))
    (hint : IntegrableOn (fun s => w (γ s) (γ' s) / C ^ 2) (Ioi a))
    (hA : Tendsto (fun s => f (γ s)) atTop (𝓝 1)) :
    f (γ a) = Real.exp (-∫ s in Ioi a, w (γ s) (γ' s) / C ^ 2) := by
  have hC2 : C ^ 2 ≠ 0 := pow_ne_zero 2 hC
  -- step 1
  have hlog : ∀ s ∈ Ici a,
      HasDerivAt (fun s => Real.log (f (γ s))) (w (γ s) (γ' s) / C ^ 2) s := by
    intro s hs
    have h := (hbal s hs).div_const (μ * C ^ 2)
    have e : (fun y => μ * C ^ 2 * f (γ y) / (μ * C ^ 2)) = fun y => f (γ y) := by
      funext y; field_simp
    rw [e] at h
    have h2 := (h.congr_deriv (show f (γ s) * (μ * w (γ s) (γ' s)) / (μ * C ^ 2)
        = f (γ s) * w (γ s) (γ' s) / C ^ 2 by field_simp)).log (ne_of_gt (hpos s hs))
    exact h2.congr_deriv (by field_simp [ne_of_gt (hpos s hs)])
  -- step 2
  have hlim : Tendsto (fun s => Real.log (f (γ s))) atTop (𝓝 0) := by
    have h := ((Real.continuousAt_log one_ne_zero).tendsto).comp hA
    rw [Real.log_one] at h
    exact h
  -- step 3
  have hI := integral_Ioi_of_hasDerivAt_of_tendsto' hlog hint hlim
  -- step 4
  rw [hI, zero_sub, neg_neg]
  exact (Real.exp_log (hpos a (mem_Ici.mpr le_rfl))).symm

/-- **0, for N places: the factors multiply.** Any type of places, any clock rate `f`, any chain of
places `p 0, p 1, …, p N`, for every `N`, with a positive clock rate at each. (i) The factors of the
links multiply to the factor between the ends, and every place in between drops out; Γ(P, R) =
Γ(P, Q) · Γ(Q, R) is the chain with two links. (ii) If each link's clock rates differ by that link's
own integral, `f(p (k+1)) = f(p k) · exp(I k)` (the one integral on that link, `I k` its integral of
f · dr divided by C²), then the factor between the ends is the exponential of the sum of the links'
integrals.

Labels: `hpos` DEFINITION (A1, f > 0); `hlink` DERIVED (`clock_rate_between_two_places` on each link). -/
theorem factors_multiply {X : Type*} (f : X → ℝ) (p : ℕ → X) (I : ℕ → ℝ) (N : ℕ)
    (hpos : ∀ k ≤ N, 0 < f (p k))
    (hlink : ∀ k < N, f (p (k + 1)) = f (p k) * Real.exp (I k)) :
    (∏ k ∈ Finset.range N, f (p (k + 1)) / f (p k)) = f (p N) / f (p 0) ∧
      f (p N) / f (p 0) = Real.exp (∑ k ∈ Finset.range N, I k) := by
  induction N with
  | zero =>
    have h0 := hpos 0 le_rfl
    simp [div_self h0.ne']
  | succ n ih =>
    have ih' := ih (fun k hk => hpos k (Nat.le_succ_of_le hk))
      (fun k hk => hlink k (Nat.lt_succ_of_lt hk))
    have hn := hpos n (Nat.le_succ n)
    have h0 := hpos 0 (Nat.zero_le _)
    have hl := hlink n (Nat.lt_succ_self n)
    rw [Finset.prod_range_succ, Finset.sum_range_succ, ih'.1, Real.exp_add, ← ih'.2, hl]
    constructor
    · field_simp
    · field_simp

/-! ## The four consequences -/

/-- **2. Mass (the author's paragraph "Mass"): the amount each observer's law of gravity holds.**
A3, item 3: `f · m = 𝓜` at every place, with the same `𝓜` everywhere; `m` is the amount that the law of
gravity of the observer on a platform holds there. For any two places `P`, `Q` with positive clock
rates: `m P = (f Q / f P) · m Q`, and, when `𝓜 ≠ 0`, `m P / m Q = f Q / f P`, which is 1 + z.

Labels: `hmP`, `hmQ` DEFINITION (A3, item 3, at P and at Q); `hP`, `hQ` DEFINITION (A1, f > 0). -/
theorem amount_ratio {X : Type*} (𝓜 : ℝ) (f m : X → ℝ) (P Q : X)
    (hmP : f P * m P = 𝓜) (hmQ : f Q * m Q = 𝓜)
    (hP : 0 < f P) (hQ : 0 < f Q) :
    m P = f Q / f P * m Q ∧ (𝓜 ≠ 0 → m P / m Q = f Q / f P) := by
  have eP : m P = 𝓜 / f P := (eq_div_iff hP.ne').mpr (by rw [mul_comm]; exact hmP)
  have eQ : m Q = 𝓜 / f Q := (eq_div_iff hQ.ne').mpr (by rw [mul_comm]; exact hmQ)
  refine ⟨?_, fun h𝓜 => ?_⟩
  · rw [eP, eQ]
    field_simp
  · rw [eP, eQ]
    field_simp

/-- **3 (a). Scale: the energy factor of the observer let go at rest at Q.** `γP` is its energy factor
at P, read by the observer on a platform at P, and `γQ` the one at Q; `fP`, `fQ` the clock rates there.
Its energy in A's units, `γ · f` times its own, does not change on the way (`hfree`); it starts at rest at
Q (`γQ = 1`). Then `γP = fQ / fP`, which is 1 + z. P is any place of its fall.

Labels: `hfree` DERIVED (BRIDGE_PROOF D1, from A3.1 and A3.2: the observer's entry in A's units is
`γ f` times its own, and the complete amount does not change); `hrest` DEFINITION (let go at rest at Q);
`hP` DEFINITION (A1, f > 0). -/
theorem fall_energy_factor (γP γQ fP fQ : ℝ)
    (hfree : γP * fP = γQ * fQ) (hrest : γQ = 1) (hP : 0 < fP) :
    γP = fQ / fP := by
  rw [hrest, one_mul] at hfree
  exact (eq_div_iff hP.ne').mpr hfree

/-- **3 (b). Scale: what the falling observer's rulers read of P's** (BRIDGE_PROOF C5, C7). `S` is the
space of steps at P, with P's own rulers as its inner product: any real inner-product space, so any
rulers and any number of distance coordinates. `V` is the falling observer's velocity on P's
instruments, with energy factor `Γ`: `⟪V, V⟫ = C²(1 − 1/Γ²)`. `σ` is its reading of the steps of P's
platform. Then `σ(V, V) = ⟪V, V⟫/Γ²`; a step `t • V` along its fall that P's rulers read as ℓ_P, its
rulers read as ℓ_P/Γ; and across its fall (`⟪V, u⟫ = 0`) the two read the same.

Labels: `hV` IMPORT (special relativity at a place: γ²(1 − |v|²/C²) = 1); `hσ` IMPORT (special
relativity at a place: the reading of the steps of P's platform by an observer moving with `V`);
`hC`, `hΓ` DEFINITION. -/
theorem carrier_reads_rulers {S : Type*} [NormedAddCommGroup S] [InnerProductSpace ℝ S]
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

/-- **4. Clocks.** `f` is the clock rate: a clock at rest at a place keeps the share `f` of the time `T`
of the observer at infinite distance, `dτ = f dT`. At every moment `T`, with `f` the clock rates at that
moment (the arrangement may change in time), two clocks tick in the ratio of their rates:
`dτ_Q/dτ_P = f_Q/f_P`, which is 1 + z.

Labels: `hτP`, `hτQ` DEFINITION (f is the clock rate: dτ = f dT, at P and at Q). -/
theorem clock_ratio {X : Type*} (f : X → ℝ) (τ : X → ℝ → ℝ) (P Q : X) (T : ℝ)
    (hτP : HasDerivAt (τ P) (f P) T) (hτQ : HasDerivAt (τ Q) (f Q) T) :
    deriv (τ Q) T / deriv (τ P) T = f Q / f P := by
  rw [hτP.deriv, hτQ.deriv]

/-- **The headline: the four ratios are one number.** Any space of places `E`, any moment, any path `x`
from P = `x a` to Q = `x b` on which the one integral's hypotheses hold, and `W` the integral of
**f** · d**r** along it. Let Z = exp(W/C²), which is 1 + z. Then:
* curvature, between the two places: `f_Q / f_P = Z`;
* Mass (the author's label), the amount each observer's law of gravity holds: `m_P / m_Q = Z`;
* clocks: `dτ_Q / dτ_P = Z`;
* scale: the observer let go at rest at Q arrives at P with energy factor `Z`; a step along its fall that
  P's rulers read as ℓ_P, its rulers read as ℓ_P / Z; across its fall the two read the same.
W, and so Z, is the same along every path between the two places (the one integral).

Labels: `hbal` DEFINITION (A3.1 and A3.2); `hpos` DEFINITION (A1); `hcont` mathematics; `hW` DEFINITION
(W, the integral of f · dr); `h𝓜` DEFINITION (the complete amount is not zero); `hmP`, `hmQ` DEFINITION
(A3, item 3); `hτP`, `hτQ` DEFINITION (dτ = f dT); `hfree` DERIVED (BRIDGE_PROOF D1); `hrest` DEFINITION;
`hV`, `hσ` IMPORT (special relativity at a place). -/
theorem four_ratios_one_number {E S : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    [NormedAddCommGroup S] [InnerProductSpace ℝ S]
    (C μ 𝓜 : ℝ) (hC : C ≠ 0) (hμ : μ ≠ 0) (h𝓜 : 𝓜 ≠ 0)
    (f m : E → ℝ) (w : E → E →L[ℝ] ℝ) (x x' : ℝ → E) (a b W : ℝ)
    (hbal : ∀ s ∈ uIcc a b,
      HasDerivAt (fun s => μ * C ^ 2 * f (x s)) (f (x s) * (μ * w (x s) (x' s))) s)
    (hpos : ∀ s ∈ uIcc a b, 0 < f (x s))
    (hcont : ContinuousOn (fun s => w (x s) (x' s)) (uIcc a b))
    (hW : W = ∫ s in a..b, w (x s) (x' s))
    (hmP : f (x a) * m (x a) = 𝓜) (hmQ : f (x b) * m (x b) = 𝓜)
    (τ : E → ℝ → ℝ) (T : ℝ)
    (hτP : HasDerivAt (τ (x a)) (f (x a)) T) (hτQ : HasDerivAt (τ (x b)) (f (x b)) T)
    (γP γQ : ℝ) (hfree : γP * f (x a) = γQ * f (x b)) (hrest : γQ = 1)
    (V : S) (σ : S → S → ℝ)
    (hV : ⟪V, V⟫_ℝ = C ^ 2 * (1 - 1 / γP ^ 2))
    (hσ : ∀ u v, σ u v = ⟪u, v⟫_ℝ - ⟪V, u⟫_ℝ * ⟪V, v⟫_ℝ / C ^ 2) :
    f (x b) / f (x a) = Real.exp (W / C ^ 2) ∧
      m (x a) / m (x b) = Real.exp (W / C ^ 2) ∧
      deriv (τ (x b)) T / deriv (τ (x a)) T = Real.exp (W / C ^ 2) ∧
      γP = Real.exp (W / C ^ 2) ∧
      (∀ t : ℝ, Real.sqrt (σ (t • V) (t • V)) = Real.sqrt ⟪t • V, t • V⟫_ℝ / Real.exp (W / C ^ 2)) ∧
      (∀ u, ⟪V, u⟫_ℝ = 0 → ∀ v, σ u v = ⟪u, v⟫_ℝ) := by
  obtain ⟨_, hQ⟩ := clock_rate_between_two_places C μ hC hμ f w x x' a b hbal hpos hcont
  have hPpos := hpos a left_mem_uIcc
  have hQpos := hpos b right_mem_uIcc
  have hint : (∫ s in a..b, w (x s) (x' s) / C ^ 2) = W / C ^ 2 := by
    rw [hW, intervalIntegral.integral_div]
  rw [hint] at hQ
  -- curvature between the two places
  have hZ : f (x b) / f (x a) = Real.exp (W / C ^ 2) := by
    rw [hQ]
    field_simp
  -- Mass: the amount each observer's law of gravity holds
  have hm := (amount_ratio 𝓜 f m (x a) (x b) hmP hmQ hPpos hQpos).2 h𝓜
  -- clocks
  have hc := clock_ratio f τ (x a) (x b) T hτP hτQ
  -- scale (a)
  have hγ := fall_energy_factor γP γQ (f (x a)) (f (x b)) hfree hrest hPpos
  rw [hZ] at hm hc hγ
  -- scale (b)
  rw [hγ] at hV
  obtain ⟨_, hrul, hacross⟩ := carrier_reads_rulers C _ hC (Real.exp_pos _) V σ hV hσ
  exact ⟨hZ, hm, hc, hγ, hrul, hacross⟩

end OneIntegral

#print axioms OneIntegral.clock_rate_between_two_places
#print axioms OneIntegral.clock_rate_from_work_integral
#print axioms OneIntegral.factors_multiply
#print axioms OneIntegral.amount_ratio
#print axioms OneIntegral.fall_energy_factor
#print axioms OneIntegral.carrier_reads_rulers
#print axioms OneIntegral.clock_ratio
#print axioms OneIntegral.four_ratios_one_number
