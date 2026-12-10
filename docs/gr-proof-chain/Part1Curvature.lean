import Mathlib

/-!
# Part 1 of the proof chain: the curvature from the conservation laws

Written 9 December 2026, on the author's msg_1810 and his route of msg_1811, word for word: "Here's
what I think. The curvature between two places is the integral of f dot dr. This means the curavature
as a function of r in any place is just f(r). Agreed."

New and self-contained: Mathlib only, nothing from the older library. No `sorry`, no `admit`, no axiom
declaration. Two "f"s: `f` below is the clock rate; "f dot dr" is the work integral, written here with
`w`, the work per unit rest amount that the observer on a platform reads for a step.

The chain (PART1_CURVATURE.md): S1 the work integral fixes the clock rate (`clock_rate_between_two_places`,
`clock_rate_from_work_integral`); S2 the curvature built from the clock rate holds the amount at
infinite distance (HOLD in Lean: carried openly as the hypothesis `hcurv` of S4); S3 the premises A3.1,
H1, H2 (no proof); S4 the balance (`curvature_balances_kinetic_amount`).
-/

namespace Part1Curvature

open MeasureTheory Filter Topology Set

/-- **S1, between two places.** Card `P1S1_clock_rate_from_work_integral`.
At one moment, `f` is the clock rate at each place and `w x` the work per unit rest amount that the
observer on a platform at `x` reads for a step (a linear map on steps). `γ` is any path between two
places, `γ'` its velocity. The probe of rest amount `μ ≠ 0` has the entry `μ C² f` in A's units (A3.2);
along the path it changes by the work the observer there reads, converted by the clock rate (A3.1): the
balance `hbal`. Then, along every such path, the clock rates of the two places differ by the work
integral: `ln f(Q) − ln f(P) = ∫ w·dr / C²`, so `f(Q) = f(P) · exp(∫ w·dr / C²)`. Every path gives the
same value, since the left side does not depend on the path. Any space of places, any path, any work
reading, any moment, moving parts included.

Pseudo code (the card):
1. include `hbal`, divide by `μ C² ≠ 0`: `(f ∘ γ)' = (f ∘ γ) · w(γ') / C²` on the path
   (`HasDerivAt.div_const`, `HasDerivAt.congr_deriv`).
2. call `HasDerivAt.log` with `f > 0`: `(ln ∘ f ∘ γ)' = w(γ') / C²`.
3. call `ContinuousOn.intervalIntegrable` on `w(γ')/C²`.
4. call `intervalIntegral.integral_eq_sub_of_hasDerivAt`: `∫ w(γ')/C² = ln f(Q) − ln f(P)`.
5. include `Real.exp_log`, `Real.exp_add`: `f(Q) = f(P) · exp(∫ w(γ')/C²)`. -/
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

/-- **S1, at every place, in A's units.** Card `P1S1_clock_rate_from_work_integral`.
The same balance along every path `γ` from the place `γ a` out to infinite distance, on which the
clock rate tends to 1 (A's units: A, the observer at infinite distance, has `f = 1`) and the work
integral converges. Then the clock rate at the place is `f = exp(−I)`, with `I = ∫ w·dr / C²` the
integral of f dot dr from the place out to infinite distance. So the work integral fixes the clock rate
at every place, at every moment, for every arrangement, moving parts included.

Pseudo code (the card):
1. as steps 1 and 2 of `clock_rate_between_two_places`, on `[a, ∞)`: `(ln ∘ f ∘ γ)' = w(γ')/C²`.
2. include `f ∘ γ → 1` and `Real.continuousAt_log`: `ln ∘ f ∘ γ → ln 1 = 0`.
3. call `MeasureTheory.integral_Ioi_of_hasDerivAt_of_tendsto'`: `∫_a^∞ w(γ')/C² = 0 − ln f(γ a)`.
4. include `Real.exp_log`: `f(γ a) = exp(−∫_a^∞ w(γ')/C²)`. -/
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

/-- **S4, the balance: the curvature balances the kinetic energy's amount.** Card
`P1S4_curvature_balances_kinetic_amount`. Any number of bodies `ι` with rest amounts `μ` (the same at
every moment: potential energy turns into kinetic energy), their places `x T` in any space `P` of
arrangements, the kinetic energy `K T` and the light `L T` inside, each in A's units.
* `hH1` (A3.1 with H1 and H2): the complete amount `𝓜 T` holds every entry once, the bodies' and the
  light's only, the potential energy `𝒰` a function of the places at that moment; the clocks and
  rulers hold no entry.
* `hobs` (OBSERVED with A3.3): `F T`, the amount the force at infinite distance holds
  (`r²·g → G·F T`), is the complete amount, at every moment.
* `hcurv` (S2, carried openly: HOLD in Lean): `𝒦 T`, the total over all places of the curvature built
  from the clock rate, `(C²/4πG)∫ Δ_h f dV_h`, equals `F T`: S1's clock step `C²∇f = f·w = g` with the
  divergence theorem on the rulers `h`. For an arrangement whose metric does not change in time and has
  no joining term, `C²Δ_h f = R₀₀/f`, the time–time curvature of A1's line element.

The curvature's balance `B T = 𝒦 T − Σ μ − K T / C²` is what the curvature total holds beyond the bodies'
own amounts. Then: (i) the amount is the same at every moment (A3.1) exactly when the balance changes by
`−ΔK/C²` at every moment; (ii) then the curvature total and the amount the force outside holds are the
same at every moment; (iii) the balance is `(𝒰(x T) + L T)/C²`: the potential energy's amount, set by
where the bodies are at that moment, with the light's. It is no entry of the curvature (H1): the
curvature reads it. (i) and (ii) need neither H1 nor H2; (iii) is where they enter.

Pseudo code (the card):
1. (i) ⇒: include `hcurv`, `hobs` at T and T₀; `linear_combination` with A3.1 at T.
2. (i) ⇐: include `hcurv`, `hobs` at T and T₀ in the balance; `linear_combination` gives A3.1 at T.
3. (ii): include `hcurv`, `hobs`; A3.1 at T.
4. (iii): include `hcurv`, `hobs`, `hH1` at T; `ring`. -/
theorem curvature_balances_kinetic_amount {ι P : Type*} [Fintype ι]
    (C : ℝ) (μ : ι → ℝ) (x : ℝ → P) (K L 𝓜 F 𝒦 : ℝ → ℝ) (𝒰 : P → ℝ) (T₀ : ℝ)
    (hH1 : ∀ T, 𝓜 T = ∑ a, μ a + K T / C ^ 2 + 𝒰 (x T) / C ^ 2 + L T / C ^ 2)
    (hobs : ∀ T, F T = 𝓜 T)
    (hcurv : ∀ T, 𝒦 T = F T) :
    ((∀ T, 𝓜 T = 𝓜 T₀) ↔
      ∀ T, (𝒦 T - ∑ a, μ a - K T / C ^ 2) - (𝒦 T₀ - ∑ a, μ a - K T₀ / C ^ 2)
        = -(K T - K T₀) / C ^ 2) ∧
    ((∀ T, 𝓜 T = 𝓜 T₀) → ∀ T, 𝒦 T = 𝒦 T₀ ∧ F T = F T₀) ∧
    (∀ T, 𝒦 T - ∑ a, μ a - K T / C ^ 2 = (𝒰 (x T) + L T) / C ^ 2) := by
  refine ⟨⟨fun h T => ?_, fun h T => ?_⟩, fun h T => ⟨?_, ?_⟩, fun T => ?_⟩
  · -- step 1
    rw [hcurv T, hcurv T₀, hobs T, hobs T₀]
    linear_combination h T
  · -- step 2
    have h1 := h T
    rw [hcurv T, hcurv T₀, hobs T, hobs T₀] at h1
    linear_combination h1
  · -- step 3
    rw [hcurv T, hcurv T₀, hobs T, hobs T₀]
    exact h T
  · rw [hobs T, hobs T₀]
    exact h T
  · -- step 4
    rw [hcurv T, hobs T, hH1 T]
    ring

end Part1Curvature

#print axioms Part1Curvature.clock_rate_between_two_places
#print axioms Part1Curvature.clock_rate_from_work_integral
#print axioms Part1Curvature.curvature_balances_kinetic_amount
