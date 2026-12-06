/-
DERIVE-OWN-SURFACE-GENERAL (6 December 2026). Item a1 of the SPEC of `gr-doc10-causal-boundary`
(O1): where P's one-number calculation (β) stops, for an arbitrary distribution. Report:
theory_repo/docs/gr-doc10-causal-boundary/derive/DERIVE-OWN-SURFACE-GENERAL.md. Scratch file, not in
any library; compiled with `lake -d LEAN\gemini env lean OwnSurfaceGeneral.lean`
(the Lean root `gemini` supplies the built module `Proofs.General.Beyond`, whose general theorem
`time_without_bound_before` is called, not proved again). Nothing here is built with `lake build`.

Card c1 `one_number_account_stops_on_own_surface`, in its parts (the name
`one_number_account_zero_set` is reserved for the headline theorem "on Z̃_P, Λ_P/R̃ = 1 − D̃_P(0)" when
it exists; no theorem here carries that headline: `decomposition_on_stretch` is one stretch (Fix 6)):
* `decomposition_on_stretch` (S2): the exact decomposition of the share of (β) along a stretch of
  nested closed clock surfaces, for every rods (the rods enter only through `R`, `R'`).
* `share_from_step_line`, `share_sign_iff` (S3): the step's point amount at the area radius, written
  at a place: `s² = e·(e − t)`, `1 − s² − t = (1 − e)(1 + e − t)`.
* `factor_closed_form`, `factor_le_one_of_monotone`, `factor_lt_one_of_strict` (round class step;
  the statements themselves are general in their variables).
* `share_at_most_linear_of_lipschitz`, `one_number_light_time_without_bound`: an instance of S4 with
  a stronger (Lipschitz) hypothesis. S4 itself is the call of `time_without_bound_before` with the
  at-most-linear hypothesis (`light_time_at_most_linear` of CHECK-DERIVE-OWN-SURFACE-GENERAL); it is
  frozen in that form, not with the Lipschitz one (Fix 5).
* Two INSTANCES (docstrings begin "Instance of"): T1.5 (`round_no_content_outside_instance`) and
  the round light time (`round_light_time_instance`).

Every theorem is stated for every value of its variables; no place is singled out, no number of
bodies is named and nothing is replaced by an estimate. There is no difference between inside and
outside L: no hypothesis or conclusion names L.

Labels in the docstrings: DERIVED (on file, with its place), DEFINITION, HYPOTHESIS, IMPORT,
mathematics.
-/
import Mathlib
import Proofs.General.Beyond

open Filter Topology Set

namespace DeriveOwnSurfaceGeneral

/-- **S2 `decomposition_on_stretch`** (mathematics; the general decomposition). For every `k`, every
stretch `c₀ ≤ c₁` of values of the share, and every pair of functions `m` (the content inside the
clock surface of share `c`, in P's number) and `R` (its area radius on the rods of the calculation),
positive and with continuous derivatives `m'`, `R'` on the stretch, put `Φ = k·m/R` (with
`k = 2G/C²`, `Φ = Λ_P,in/R`) and `Y = (Φ/2)·(R'/R)` (the mean factor of the rods along the force,
by law (T) of the calculation). Then
`(1 − c₀²) − Φ(c₀) = (1 − c₁²) − Φ(c₁) + ∫_{c₀}^{c₁} (2(c − Y) + Φ·m'/m)`.
Every rods: they enter only through `R` and `R'`. Mathematics (the fundamental theorem of calculus). -/
theorem decomposition_on_stretch (k c₀ c₁ : ℝ) (hc : c₀ ≤ c₁)
    (m R m' R' : ℝ → ℝ)
    (hm : ∀ c ∈ Icc c₀ c₁, HasDerivAt m (m' c) c)
    (hR : ∀ c ∈ Icc c₀ c₁, HasDerivAt R (R' c) c)
    (hmpos : ∀ c ∈ Icc c₀ c₁, 0 < m c) (hRpos : ∀ c ∈ Icc c₀ c₁, 0 < R c)
    (hm'c : ContinuousOn m' (Icc c₀ c₁)) (hR'c : ContinuousOn R' (Icc c₀ c₁)) :
    (1 - c₀ ^ 2) - k * m c₀ / R c₀ =
      (1 - c₁ ^ 2) - k * m c₁ / R c₁ +
        ∫ c in c₀..c₁, (2 * (c - (k * m c / R c) / 2 * (R' c / R c)) +
          (k * m c / R c) * (m' c / m c)) := by
  set g : ℝ → ℝ := fun c => 2 * (c - (k * m c / R c) / 2 * (R' c / R c)) +
    (k * m c / R c) * (m' c / m c) with hg
  set F : ℝ → ℝ := fun c => -((1 - c ^ 2) - k * m c / R c) with hF
  have hderiv : ∀ c ∈ uIcc c₀ c₁, HasDerivAt F (g c) c := by
    intro c hc'
    rw [uIcc_of_le hc] at hc'
    have hm0 := (hmpos c hc').ne'
    have hR0 := (hRpos c hc').ne'
    have h1 : HasDerivAt (fun x => k * m x / R x)
        ((k * m' c * R c - k * m c * R' c) / (R c) ^ 2) c :=
      ((hm c hc').const_mul k).div (hR c hc') hR0
    have h2 : HasDerivAt (fun x : ℝ => (1 - x ^ 2)) (-(2 * c)) c := by
      have := (hasDerivAt_pow 2 c).const_sub 1
      simpa using this
    have h3 := (h2.sub h1).neg
    refine h3.congr_deriv ?_
    simp only [hg]
    field_simp
    ring
  have hcont : ContinuousOn g (Icc c₀ c₁) := by
    have hmc : ContinuousOn m (Icc c₀ c₁) := fun c hc' => (hm c hc').continuousAt.continuousWithinAt
    have hRc : ContinuousOn R (Icc c₀ c₁) := fun c hc' => (hR c hc').continuousAt.continuousWithinAt
    have hR0 : ∀ c ∈ Icc c₀ c₁, R c ≠ 0 := fun c hc' => (hRpos c hc').ne'
    have hm0 : ∀ c ∈ Icc c₀ c₁, m c ≠ 0 := fun c hc' => (hmpos c hc').ne'
    have hΦ : ContinuousOn (fun c => k * m c / R c) (Icc c₀ c₁) :=
      (continuousOn_const.mul hmc).div hRc hR0
    have hY : ContinuousOn (fun c => (k * m c / R c) / 2 * (R' c / R c)) (Icc c₀ c₁) :=
      (hΦ.div_const 2).mul (hR'c.div hRc hR0)
    have hlast : ContinuousOn (fun c => (k * m c / R c) * (m' c / m c)) (Icc c₀ c₁) :=
      hΦ.mul (hm'c.div hmc hm0)
    exact ((continuousOn_const.mul (continuousOn_id.sub hY))).add hlast
  have hint : IntervalIntegrable g MeasureTheory.volume c₀ c₁ := by
    apply ContinuousOn.intervalIntegrable
    rw [uIcc_of_le hc]
    exact hcont
  have hftc := intervalIntegral.integral_eq_sub_of_hasDerivAt hderiv hint
  simp only [hF] at hftc
  rw [hftc]
  ring

/-- **S3 `share_from_step_line`** (mathematics on RULERS_BY_POINT_AMOUNTS T1.3, DERIVED). At a place,
the step's point amount at the area radius `R` gives the line `Y² + 2RgY/C² = 1`; with law (T) of
the calculation on the clock surface, `2Rg/C² = t/s`, where `s > 0` is the share of the calculation
at the place and `t = Φ·g/ā` (the threshold `Φ = Λ_P,in/R` times the ratio of the local holding
acceleration to its mean over the clock surface). For every `s > 0`, `Y > 0` and `t` with
`Y² + (t/s)·Y = 1`, put `e = s/Y` (the energy factor, in the calculation, of the carrier of the step's
point amount): then `s² = e·(e − t)` and `1 − s² − t = (1 − e)·(1 + e − t)`. Mathematics. -/
theorem share_from_step_line (s Y t : ℝ) (hs : 0 < s) (hY : 0 < Y)
    (hline : Y ^ 2 + (t / s) * Y = 1) :
    s ^ 2 = (s / Y) * ((s / Y) - t) ∧ 1 - s ^ 2 - t = (1 - s / Y) * (1 + s / Y - t) := by
  have hs0 := hs.ne'
  have hY0 := hY.ne'
  have hl : Y ^ 2 * s + t * Y = s := by
    have := hline
    field_simp at this
    linarith
  have h1 : s ^ 2 = (s / Y) * ((s / Y) - t) := by
    field_simp
    nlinarith [hl]
  refine ⟨h1, ?_⟩
  have : (1 - s / Y) * (1 + s / Y - t) = 1 - t - (s / Y) * ((s / Y) - t) := by ring
  rw [this, ← h1]
  ring

/-- **S3 `share_sign_iff`** (mathematics). For every `e > 0` and every `t`: `e·(e − t) = 0` exactly
when `t = e`, and `e·(e − t) > 0` exactly when `t < e`. So the share is zero at a place exactly where
the carrier's energy factor equals the local threshold. Mathematics. -/
theorem share_sign_iff (e t : ℝ) (he : 0 < e) :
    (e * (e - t) = 0 ↔ t = e) ∧ (0 < e * (e - t) ↔ t < e) := by
  constructor
  · constructor
    · intro h
      rcases mul_eq_zero.mp h with h0 | h0
      · exact absurd h0 he.ne'
      · linarith
    · intro h; rw [h]; ring
  · constructor
    · intro h
      by_contra hc
      have hc' : e ≤ t := not_lt.mp hc
      have : e * (e - t) ≤ 0 := mul_nonpos_of_nonneg_of_nonpos he.le (by linarith)
      linarith
    · intro h
      exact mul_pos he (by linarith)

/-- **R1 `factor_closed_form`** (mathematics). For every `Φ ≥ 0` and `F ≥ 0` with `Φ + F > 0`, the
number `N = (Φ + √(Φ² + 4F))/2` is positive, satisfies `N·(N − Φ) = F`, and `N ≤ 1` exactly when
`F ≤ 1 − Φ`. (In the round class with R4's rods, `F = s²`, `Φ = Λ_P/R` and `N = s/Y`, the factor by
which the content outside the sphere multiplies the share inside it.) Mathematics. -/
theorem factor_closed_form (Φ F : ℝ) (hΦ : 0 ≤ Φ) (hF : 0 ≤ F) (hpos : 0 < Φ + F) :
    0 < (Φ + Real.sqrt (Φ ^ 2 + 4 * F)) / 2 ∧
      ((Φ + Real.sqrt (Φ ^ 2 + 4 * F)) / 2) * ((Φ + Real.sqrt (Φ ^ 2 + 4 * F)) / 2 - Φ) = F ∧
      ((Φ + Real.sqrt (Φ ^ 2 + 4 * F)) / 2 ≤ 1 ↔ F ≤ 1 - Φ) := by
  have hq : 0 ≤ Φ ^ 2 + 4 * F := by positivity
  have hsq := Real.sq_sqrt hq
  have hsn := Real.sqrt_nonneg (Φ ^ 2 + 4 * F)
  refine ⟨?_, ?_, ?_⟩
  · rcases (lt_or_eq_of_le hΦ) with h | h
    · have : 0 < Φ + Real.sqrt (Φ ^ 2 + 4 * F) := by linarith
      linarith
    · have hF' : 0 < F := by rw [← h] at hpos; linarith
      have : 0 < Real.sqrt (Φ ^ 2 + 4 * F) := Real.sqrt_pos.mpr (by positivity)
      linarith
  · nlinarith [hsq]
  · constructor
    · intro h
      have h2 : Real.sqrt (Φ ^ 2 + 4 * F) ≤ 2 - Φ := by linarith
      have h3 : 0 ≤ 2 - Φ := le_trans hsn h2
      have := mul_self_le_mul_self hsn h2
      nlinarith [hsq]
    · intro h
      have h3 : 0 ≤ 2 - Φ := by nlinarith
      have : Real.sqrt (Φ ^ 2 + 4 * F) ≤ 2 - Φ := by
        rw [Real.sqrt_le_left h3]
        nlinarith
      linarith

/-- **R2 `factor_le_one_of_monotone`** (mathematics). For every function `N` that does not decrease
on `[r, ∞)` and tends to `1` at infinite distance: `N(r) ≤ 1`. (In the round class with R4's rods,
`N' = N·Φ·(ln m)'/√(Φ² + 4s²) ≥ 0`, checked symbolically in `own_general_checks.py` R2.)
Mathematics. -/
theorem factor_le_one_of_monotone (N : ℝ → ℝ) (r : ℝ)
    (hmono : ∀ r₁ r₂, r ≤ r₁ → r₁ ≤ r₂ → N r₁ ≤ N r₂) (hlim : Tendsto N atTop (𝓝 1)) :
    N r ≤ 1 :=
  ge_of_tendsto hlim (eventually_atTop.2 ⟨r, fun r₂ h => hmono r r₂ le_rfl h⟩)

/-- **R2 `factor_lt_one_of_strict`** (mathematics). If moreover `N(r) < N(r₁)` for some `r₁ > r`
(content added between `r` and `r₁`), then `N(r) < 1`. Mathematics. -/
theorem factor_lt_one_of_strict (N : ℝ → ℝ) (r r₁ : ℝ) (hr : r < r₁)
    (hmono : ∀ a b, r ≤ a → a ≤ b → N a ≤ N b) (hlim : Tendsto N atTop (𝓝 1))
    (hstrict : N r < N r₁) : N r < 1 :=
  lt_of_lt_of_le hstrict (factor_le_one_of_monotone N r₁
    (fun a b ha hab => hmono a b (le_trans hr.le ha) hab) hlim)

/-- **S4 step `share_at_most_linear_of_lipschitz`** (mathematics). For every `s` with
`|s x − s y| ≤ K·|x − y|` on `[ℓ₀, ℓ*]` and `s(ℓ*) = 0`: `s(ℓ) ≤ K·(ℓ* − ℓ)` there. So a share whose
gradient along the path is bounded by `K` near its zero is at most linear there. Mathematics. -/
theorem share_at_most_linear_of_lipschitz (s : ℝ → ℝ) (K ℓ₀ ℓs : ℝ)
    (hlip : ∀ x ∈ Icc ℓ₀ ℓs, ∀ y ∈ Icc ℓ₀ ℓs, |s x - s y| ≤ K * |x - y|)
    (hzero : s ℓs = 0) (ℓ : ℝ) (hℓ : ℓ ∈ Icc ℓ₀ ℓs) :
    s ℓ ≤ K * (ℓs - ℓ) := by
  have hend : ℓs ∈ Icc ℓ₀ ℓs := ⟨le_trans hℓ.1 hℓ.2, le_rfl⟩
  have h := hlip ℓ hℓ ℓs hend
  rw [hzero, sub_zero] at h
  have habs : |ℓ - ℓs| = ℓs - ℓ := by
    rw [abs_sub_comm]
    exact abs_of_nonneg (by linarith [hℓ.2])
  rw [habs] at h
  exact le_trans (le_abs_self _) h

/-- **`one_number_light_time_without_bound`**, an instance of S4 with a stronger hypothesis (Fix 5:
S4 is the call of `time_without_bound_before` with `0 < s ≤ K(ℓ* − ℓ)`, `light_time_at_most_linear`
of the check; the Lipschitz condition below is one sufficient condition for it, not a new general
proof) (mathematics; calls the general library theorem
`Proofs.General.Beyond.time_without_bound_before`, DERIVED and reviewed on file). For every `C > 0`,
`K > 0`, `ℓ₀ < ℓ*` and every share `s` along a path of light, continuous and positive on `[ℓ₀, ℓ*)`,
with `|s x − s y| ≤ K|x − y|` on `[ℓ₀, ℓ*]` and `s(ℓ*) = 0` (the path reaches the zero set of the
calculation at a finite own length `ℓ*`, `ℓ` the calculation's own length along the path): the
calculation's time for the light, `∫ dℓ/(C·s)`, has no upper bound as `ℓ → ℓ*`. That the time of
light along the path is `dℓ/(C·s)` is light at `C` on the calculation's own clock and rods
(`hlight`, SA-5, IMPORT, reduced); every rods. Mathematics. -/
theorem one_number_light_time_without_bound (C K ℓ₀ ℓs : ℝ) (hC : 0 < C) (hK : 0 < K)
    (h0 : ℓ₀ < ℓs) (s : ℝ → ℝ) (hsc : ContinuousOn s (Ico ℓ₀ ℓs))
    (hpos : ∀ ℓ ∈ Ico ℓ₀ ℓs, 0 < s ℓ)
    (hlip : ∀ x ∈ Icc ℓ₀ ℓs, ∀ y ∈ Icc ℓ₀ ℓs, |s x - s y| ≤ K * |x - y|)
    (hzero : s ℓs = 0) :
    Tendsto (fun ℓ => ∫ u in ℓ₀..ℓ, (1 / C) / s u) (𝓝[<] ℓs) atTop :=
  Proofs.General.Beyond.time_without_bound_before (1 / C) K ℓ₀ ℓs (by positivity) hK h0 s hsc
    (fun ℓ hℓ => ⟨hpos ℓ hℓ,
      share_at_most_linear_of_lipschitz s K ℓ₀ ℓs hlip hzero ℓ ⟨hℓ.1, hℓ.2.le⟩⟩)

/-! ## Instances (each an instance of a general theorem above; SPECIFIC class, flagged) -/

/-- Instance of `share_from_step_line` (with `e = 1`, no content outside) and of `share_sign_iff`,
by substitution: BEYOND_GENERAL T1.5. In the vacuum part of the round class with all the amount
inside, with R4's rods, `Y = s` and `t = Λ/R`; for every `Λ > 0` and `R > Λ`, `s = √(1 − Λ/R)` meets
the line, its square is `1·(1 − Λ/R)`, and the share is zero exactly at `R = Λ` (`Λ = Λ_P = L/f_P`,
P's own surface). The proof below is algebra inside the case: it does not call `share_from_step_line`
or `share_sign_iff`. For the freeze, its first two conjuncts are proved by calling
`share_from_step_line` with `s = Y = √(1 − Λ/R)`, `t = Λ/R`, and its third by `share_sign_iff` with
`e = 1` (Fix 7). SPECIFIC (round class), flagged. -/
theorem round_no_content_outside_instance (Λ R : ℝ) (hΛ : 0 < Λ) (hR : Λ < R) :
    (Real.sqrt (1 - Λ / R)) ^ 2 + ((Λ / R) / Real.sqrt (1 - Λ / R)) * Real.sqrt (1 - Λ / R) = 1 ∧
      (Real.sqrt (1 - Λ / R)) ^ 2 = 1 * (1 - Λ / R) ∧
      (1 - Λ / R = 0 ↔ R = Λ) := by
  have hRpos : 0 < R := lt_trans hΛ hR
  have hlt : Λ / R < 1 := (div_lt_one hRpos).mpr hR
  have hpos : 0 < 1 - Λ / R := by linarith
  have hsq := Real.sq_sqrt hpos.le
  have hne : Real.sqrt (1 - Λ / R) ≠ 0 := (Real.sqrt_pos.mpr hpos).ne'
  refine ⟨?_, by rw [hsq]; ring, ?_⟩
  · rw [div_mul_cancel₀ _ hne, hsq]; ring
  · constructor
    · intro h
      have : Λ / R = 1 := by linarith
      rw [div_eq_one_iff_eq hRpos.ne'] at this
      exact this.symm
    · intro h; rw [h, div_self hΛ.ne']; ring

/-- Instance of `Proofs.General.Beyond.time_without_bound_before` (the general theorem S4 calls):
the radial light time of (β) in the round class with no content outside. With `τ = −R` and
`φ(τ) = 1 − Λ/(−τ) = s²` on `[−R₁, −Λ)` (`Λ < R₁`), `0 < φ(τ) ≤ (1/Λ)·(−Λ − τ)`, so
`∫_{−R₁}^{τ} (1/C)/φ`, which is `∫_R^{R₁} dR'/(C·s(R')²)` at `R = −τ`, has no upper bound as
`R → Λ` from outside. SPECIFIC (round class), flagged. -/
theorem round_light_time_instance (C Λ R₁ : ℝ) (hC : 0 < C) (hΛ : 0 < Λ) (hR₁ : Λ < R₁) :
    Tendsto (fun τ => ∫ u in (-R₁)..τ, (1 / C) / (1 - Λ / (-u))) (𝓝[<] (-Λ)) atTop := by
  refine Proofs.General.Beyond.time_without_bound_before (1 / C) (1 / Λ) (-R₁) (-Λ)
    (by positivity) (by positivity) (by linarith) (fun u => 1 - Λ / (-u)) ?_ ?_
  · refine ContinuousOn.sub continuousOn_const (ContinuousOn.div continuousOn_const
      continuousOn_neg ?_)
    intro u hu
    have hnu : (0 : ℝ) < -u := by linarith [hu.2]
    exact hnu.ne'
  · intro u hu
    have hu2 : u < -Λ := hu.2
    have hnu : Λ < -u := by linarith
    have hnupos : 0 < -u := by linarith
    constructor
    · have : Λ / (-u) < 1 := (div_lt_one hnupos).mpr hnu
      linarith
    · -- 1 − Λ/(−u) = (−u − Λ)/(−u) ≤ (−u − Λ)/Λ = (1/Λ)(−Λ − u)
      have hkey : 1 - Λ / (-u) = (-u - Λ) / (-u) := by
        rw [sub_div, div_self hnupos.ne']
      rw [hkey]
      have h1 : (-u - Λ) / (-u) ≤ (-u - Λ) / Λ :=
        div_le_div_of_nonneg_left (by linarith) hΛ hnu.le
      have h2 : (-u - Λ) / Λ = 1 / Λ * (-Λ - u) := by ring
      linarith [h1, h2.le, h2.ge]

end DeriveOwnSurfaceGeneral

#print axioms DeriveOwnSurfaceGeneral.decomposition_on_stretch
#print axioms DeriveOwnSurfaceGeneral.share_from_step_line
#print axioms DeriveOwnSurfaceGeneral.share_sign_iff
#print axioms DeriveOwnSurfaceGeneral.factor_closed_form
#print axioms DeriveOwnSurfaceGeneral.factor_le_one_of_monotone
#print axioms DeriveOwnSurfaceGeneral.factor_lt_one_of_strict
#print axioms DeriveOwnSurfaceGeneral.share_at_most_linear_of_lipschitz
#print axioms DeriveOwnSurfaceGeneral.one_number_light_time_without_bound
#print axioms DeriveOwnSurfaceGeneral.round_no_content_outside_instance
#print axioms DeriveOwnSurfaceGeneral.round_light_time_instance
