import Mathlib

/-!
# DERIVE-ONSET scratch (`gr-doc5-at-once` a6, O5): the onset at a separated site, in the general case

Scratch for `docs\gr-doc5-at-once\derive\DERIVE-ONSET.md` (theory repository). Compiled with
`lake env lean` run from `LEAN\patterns_codex2` (Mathlib only). Not a library file,
not built, nothing public. The mathematics is load bearing; every docstring is narrative only.

Class of every statement: every real normed space `X` of arrangements (the places of N parts in
bodies of any form, any N; a space of functions for the continuous case), every real normed space
`F` of values of a quantity, every quantity `G` set by the arrangement (or by the state) at the
moment, every two histories, every moment `T₀`, every outcome `u` of the change; every index type
of sites and observers, every light times, every clock that increases. No number of bodies, no
chosen clock, no place singled out. There is no difference between inside and outside L; no
statement here names L.

Cards: OS-1 `onset_at_change`; OS-2 `rate_jump_at_change`; OS-3 `onset_value_jump`;
OS-4 `onset_window_bound`; OS-5 `registration_order`; OS-6 `onset_now_or_never_after` with
`onset_now_or_never_after'` (Fix 1: the checker's C-3 and C-3′ in the place of `onset_now_or_never`).
Brought from CHECK-DERIVE-ONSET (`check_onset\CheckOnset.lean`), statements and proofs as the checker
wrote them: C-3, C-3′ (Fix 1); C-4 `window_then_change` (Fix 2); C-5 `onset_window_sup_bound`
(Fix 7); C-6 `registration_order_moving`, C-7 `order_needs_light_order` (Fix 6); C-8
`swapped_leads_two_way` (Fix 8).
A check, not a card: `coupling_rate_is_instance` (Document 5's `coupling_eq_mixed_deriv`, first
conjunct, is the instance of OS-1 with `G x = 𝒰′(x) z`).
-/

namespace DeriveOnset

open Filter Topology Set

section Steps

variable {F : Type*} [NormedAddCommGroup F] [NormedSpace ℝ F]

/-- A step (mathematics): a function zero at `T₀` with a nonzero one-sided derivative just after
`T₀` is not zero at any moment of some interval just after `T₀`. -/
theorem ne_zero_after {φ : ℝ → F} {d : F} {T₀ : ℝ} (hd : HasDerivWithinAt φ d (Ici T₀) T₀)
    (h0 : φ T₀ = 0) (hne : d ≠ 0) : ∀ᶠ T in 𝓝[>] T₀, φ T ≠ 0 := by
  have hs : Tendsto (slope φ T₀) (𝓝[>] T₀) (𝓝 d) :=
    (hasDerivWithinAt_iff_tendsto_slope' (lt_irrefl T₀)).mp hd.Ioi_of_Ici
  have hev : ∀ᶠ T in 𝓝[>] T₀, slope φ T₀ T ≠ 0 := hs.eventually_ne hne
  filter_upwards [hev] with T hT
  intro hφ
  apply hT
  rw [slope_def_module, hφ, h0, sub_self, smul_zero]

/-- A step (mathematics): a function zero at `T₀` and at every moment of a window `(T₀, T₀ + τ)`,
`τ > 0`, has the one-sided derivative zero at `T₀`. -/
theorem deriv_zero_of_vanish {φ : ℝ → F} {d : F} {T₀ τ : ℝ} (hτ : 0 < τ)
    (hd : HasDerivWithinAt φ d (Ici T₀) T₀) (h0 : φ T₀ = 0)
    (hW : ∀ T ∈ Ioo T₀ (T₀ + τ), φ T = 0) : d = 0 := by
  have hs : Tendsto (slope φ T₀) (𝓝[>] T₀) (𝓝 d) :=
    (hasDerivWithinAt_iff_tendsto_slope' (lt_irrefl T₀)).mp hd.Ioi_of_Ici
  have hev : slope φ T₀ =ᶠ[𝓝[>] T₀] fun _ => (0 : F) := by
    filter_upwards [Ioo_mem_nhdsGT (show T₀ < T₀ + τ by linarith)] with T hT
    rw [slope_def_module, hW T hT, h0, sub_self, smul_zero]
  exact tendsto_nhds_unique hs (tendsto_const_nhds.congr' hev.symm)

end Steps

section Onset

variable {X F : Type*} [NormedAddCommGroup X] [NormedSpace ℝ X]
  [NormedAddCommGroup F] [NormedSpace ℝ F]

/-- **OS-1. The onset of every quantity set by the arrangement at the moment.**

For every real normed space `X` of arrangements, every real normed space `F`, every quantity
`G : X → F` with a derivative at the arrangement of `T₀`, and every two histories `x^α` (without the
change) and `x^β` (with it) that are at the same places at `T₀` and whose one-sided velocities just
after `T₀` are `v₀` and `v₀ + u` (`u` the outcome of the change, on the parts of the changing body):

* (i) `G(x^β(T₀)) − G(x^α(T₀)) = 0`: the places do not jump, so the quantity does not;
* (ii) `T ↦ G(x^β(T)) − G(x^α(T))` has, just after `T₀`, the one-sided derivative `DG(x(T₀)) u`;
* (iii) if `DG(x(T₀)) u ≠ 0`, the two histories give different values of `G` at every moment of
  some interval just after `T₀`;
* (iv) if they give the same value at every moment of a window `(T₀, T₀ + τ)`, `τ > 0` (what every
  delayed law asks of the quantities at a site within the light time), then `DG(x(T₀)) u = 0`.

Labels: mathematics. `hG` (a derivative of `G` at the arrangement), `hplace` (the places do not jump
at a change: Document 5's D7, DEFINITION), `hxα`, `hxβ` (the velocities just after the change
differ by the outcome: D7 with COL). Class: GENERAL. -/
theorem onset_at_change (G : X → F) (xα xβ : ℝ → X) (T₀ : ℝ) (v₀ u : X)
    (hG : DifferentiableAt ℝ G (xα T₀))
    (hplace : xβ T₀ = xα T₀)
    (hxα : HasDerivWithinAt xα v₀ (Ici T₀) T₀)
    (hxβ : HasDerivWithinAt xβ (v₀ + u) (Ici T₀) T₀) :
    G (xβ T₀) - G (xα T₀) = 0 ∧
    HasDerivWithinAt (fun T => G (xβ T) - G (xα T)) (fderiv ℝ G (xα T₀) u) (Ici T₀) T₀ ∧
    (fderiv ℝ G (xα T₀) u ≠ 0 → ∀ᶠ T in 𝓝[>] T₀, G (xβ T) ≠ G (xα T)) ∧
    (∀ τ : ℝ, 0 < τ → (∀ T ∈ Ioo T₀ (T₀ + τ), G (xβ T) = G (xα T)) →
      fderiv ℝ G (xα T₀) u = 0) := by
  have hD : HasFDerivAt G (fderiv ℝ G (xα T₀)) (xα T₀) := hG.hasFDerivAt
  have hα : HasDerivWithinAt (fun T => G (xα T)) (fderiv ℝ G (xα T₀) v₀) (Ici T₀) T₀ :=
    hD.comp_hasDerivWithinAt (l := G) T₀ hxα
  have hβ : HasDerivWithinAt (fun T => G (xβ T)) (fderiv ℝ G (xα T₀) (v₀ + u)) (Ici T₀) T₀ := by
    have hD' : HasFDerivAt G (fderiv ℝ G (xα T₀)) (xβ T₀) := by rw [hplace]; exact hD
    exact hD'.comp_hasDerivWithinAt (l := G) T₀ hxβ
  have h0 : G (xβ T₀) - G (xα T₀) = 0 := by rw [hplace, sub_self]
  have hderiv : HasDerivWithinAt (fun T => G (xβ T) - G (xα T)) (fderiv ℝ G (xα T₀) u)
      (Ici T₀) T₀ := by
    convert hβ.sub hα using 1
    rw [map_add]; abel
  refine ⟨h0, hderiv, fun hne => ?_, fun τ hτ hW => ?_⟩
  · filter_upwards [ne_zero_after hderiv h0 hne] with T hT
    exact fun h => hT (by rw [h, sub_self])
  · exact deriv_zero_of_vanish hτ hderiv h0 (fun T hT => by rw [hW T hT, sub_self])

/-- **OS-2. The onset on the one history that happens: a jump of the rate.**

For every quantity `G : X → F` with a derivative at the arrangement of `T₀` and every history `x`
whose one-sided velocities at `T₀` are `v₀` before and `v₀ + u` after (the outcome `u` of a change
at `T₀`): the rate of `G` along the history is `DG(x(T₀)) v₀` just before `T₀` and
`DG(x(T₀)) v₀ + DG(x(T₀)) u` just after, so it jumps by `DG(x(T₀)) u` at `T₀`; and if the rate of `G`
along the history has no jump at `T₀` (a two-sided derivative there, as every delayed law gives at a
site within the light time when the history without the change has one), then `DG(x(T₀)) u = 0`.
Nothing about a history that did not happen is needed. Mathematics. Class: GENERAL. -/
theorem rate_jump_at_change (G : X → F) (x : ℝ → X) (T₀ : ℝ) (v₀ u : X)
    (hG : DifferentiableAt ℝ G (x T₀))
    (hleft : HasDerivWithinAt x v₀ (Iic T₀) T₀)
    (hright : HasDerivWithinAt x (v₀ + u) (Ici T₀) T₀) :
    HasDerivWithinAt (fun T => G (x T)) (fderiv ℝ G (x T₀) v₀) (Iic T₀) T₀ ∧
    HasDerivWithinAt (fun T => G (x T)) (fderiv ℝ G (x T₀) v₀ + fderiv ℝ G (x T₀) u)
      (Ici T₀) T₀ ∧
    (∀ d : F, HasDerivAt (fun T => G (x T)) d T₀ → fderiv ℝ G (x T₀) u = 0) := by
  have hD : HasFDerivAt G (fderiv ℝ G (x T₀)) (x T₀) := hG.hasFDerivAt
  have hl : HasDerivWithinAt (fun T => G (x T)) (fderiv ℝ G (x T₀) v₀) (Iic T₀) T₀ :=
    hD.comp_hasDerivWithinAt (l := G) T₀ hleft
  have hr : HasDerivWithinAt (fun T => G (x T)) (fderiv ℝ G (x T₀) v₀ + fderiv ℝ G (x T₀) u)
      (Ici T₀) T₀ := by
    have h := hD.comp_hasDerivWithinAt (l := G) T₀ hright
    rw [map_add] at h
    exact h
  refine ⟨hl, hr, fun d hd => ?_⟩
  have e1 : d = fderiv ℝ G (x T₀) v₀ :=
    (uniqueDiffWithinAt_Iic T₀).eq_deriv _ hd.hasDerivWithinAt hl
  have e2 : d = fderiv ℝ G (x T₀) v₀ + fderiv ℝ G (x T₀) u :=
    (uniqueDiffWithinAt_Ici T₀).eq_deriv _ hd.hasDerivWithinAt hr
  calc fderiv ℝ G (x T₀) u
      = (fderiv ℝ G (x T₀) v₀ + fderiv ℝ G (x T₀) u) - fderiv ℝ G (x T₀) v₀ := by abel
    _ = d - d := by rw [← e2, ← e1]
    _ = 0 := sub_self d

end Onset

/-- **OS-3. The onset where the state that sets the quantity jumps at the change.**

For every topological space `S` of states at a moment (the places, the velocities, or both), every
topological space `F` of values, every quantity `G : S → F` set by the state at the moment, and
every history of states `σ` with the one-sided limits `σL` before `T₀` and `σR` after (a change at
`T₀` that alters the velocities of the changing body's parts, as in Document 5's D7, or the places, as
in a collapse with a shift of its centre), with `G` continuous at both: the quantity has the
one-sided limits `G(σL)` before `T₀` and `G(σR)` after. Where they differ, the onset at the site is a
jump of the value at `T₀`; where they agree (the places do not jump and `G` does not depend on the
velocities, V0), OS-2 gives the jump of the rate. Mathematics. Class: GENERAL. -/
theorem onset_value_jump {S F : Type*} [TopologicalSpace S] [TopologicalSpace F] (G : S → F)
    (σ : ℝ → S) (T₀ : ℝ) (σL σR : S)
    (hL : Tendsto σ (𝓝[<] T₀) (𝓝 σL)) (hR : Tendsto σ (𝓝[>] T₀) (𝓝 σR))
    (hGL : ContinuousAt G σL) (hGR : ContinuousAt G σR) :
    Tendsto (fun T => G (σ T)) (𝓝[<] T₀) (𝓝 (G σL)) ∧
    Tendsto (fun T => G (σ T)) (𝓝[>] T₀) (𝓝 (G σR)) :=
  ⟨hGL.tendsto.comp hL, hGR.tendsto.comp hR⟩

section Window

variable {F : Type*} [NormedAddCommGroup F] [NormedSpace ℝ F]

/-- **OS-4. The size of the onset over a window, exactly.**

For every real normed space `F`, every function `φ` (the difference a change makes to a quantity at
a site, OS-1) continuous on `[T₀, T₀ + Δ]` with right derivatives `φ′` on `[T₀, T₀ + Δ)`, `φ(T₀) = 0`,
every value `J` (the onset rate of OS-1 (ii)) and every `κ` with `‖φ′(s) − J‖ ≤ κ (s − T₀)` on the
window: at every moment `T` of the window,
`‖φ(T) − (T − T₀) J‖ ≤ κ (T − T₀)²/2` and `(T − T₀)‖J‖ − κ (T − T₀)²/2 ≤ ‖φ(T)‖`.
An inequality, exact; no approximation. Mathematics. Class: GENERAL. -/
theorem onset_window_bound (φ φ' : ℝ → F) (T₀ Δ κ : ℝ) (J : F)
    (hφc : ContinuousOn φ (Icc T₀ (T₀ + Δ)))
    (hφ : ∀ s ∈ Ico T₀ (T₀ + Δ), HasDerivWithinAt φ (φ' s) (Ici s) s)
    (h0 : φ T₀ = 0)
    (hbound : ∀ s ∈ Ico T₀ (T₀ + Δ), ‖φ' s - J‖ ≤ κ * (s - T₀)) :
    ∀ T ∈ Icc T₀ (T₀ + Δ),
      ‖φ T - (T - T₀) • J‖ ≤ κ * (T - T₀) ^ 2 / 2 ∧
      (T - T₀) * ‖J‖ - κ * (T - T₀) ^ 2 / 2 ≤ ‖φ T‖ := by
  set g : ℝ → F := fun s => φ s - (s - T₀) • J with hgdef
  have hgc : ContinuousOn g (Icc T₀ (T₀ + Δ)) :=
    hφc.sub ((continuous_id.sub continuous_const).smul continuous_const).continuousOn
  have hg' : ∀ s ∈ Ico T₀ (T₀ + Δ), HasDerivWithinAt g (φ' s - J) (Ici s) s := by
    intro s hs
    have h1 : HasDerivAt (fun y : ℝ => (y - T₀) • J) ((1 : ℝ) • J) s :=
      ((hasDerivAt_id' s).sub_const T₀).smul_const J
    have h2 := (hφ s hs).sub h1.hasDerivWithinAt
    rw [one_smul] at h2
    exact h2
  have hB : ∀ s, HasDerivAt (fun s => κ * (s - T₀) ^ 2 / 2) (κ * (s - T₀)) s := by
    intro s
    have h := ((((hasDerivAt_id' s).sub_const T₀).pow 2).const_mul κ).div_const 2
    convert h using 1
    push_cast
    ring
  have ha : ‖g T₀‖ ≤ κ * (T₀ - T₀) ^ 2 / 2 := by simp [hgdef, h0]
  intro T hT
  have hup : ‖g T‖ ≤ κ * (T - T₀) ^ 2 / 2 :=
    image_norm_le_of_norm_deriv_right_le_deriv_boundary hgc hg' ha hB hbound hT
  refine ⟨hup, ?_⟩
  have hTT : 0 ≤ T - T₀ := by linarith [hT.1]
  have hsm : ‖(T - T₀) • J‖ = (T - T₀) * ‖J‖ := by
    rw [norm_smul, Real.norm_of_nonneg hTT]
  have htri : ‖(T - T₀) • J‖ ≤ ‖φ T‖ + ‖φ T - (T - T₀) • J‖ := by
    have h := norm_sub_le (φ T) (φ T - (T - T₀) • J)
    rw [sub_sub_cancel] at h
    exact h
  have hgT : ‖φ T - (T - T₀) • J‖ ≤ κ * (T - T₀) ^ 2 / 2 := hup
  linarith [hsm, htri, hgT]

-- Fix 7: the checker's C-5, brought word for word from CHECK-DERIVE-ONSET.

/-- **C-5. The window bound where `κ Δ ≥ ‖J‖`.** On OS-4's hypotheses, with `κ > 0` and
`‖J‖ ≤ κ Δ`: at the moment `T₀ + ‖J‖/κ` of the window, `‖φ‖ ≥ ‖J‖²/(2κ)`. With OS-4 at the window's
end for `κ Δ ≤ ‖J‖` (`Δ‖J‖ − κΔ²/2 ≥ Δ‖J‖/2`), the difference somewhere in the window is at least
`‖J‖²/(2κ)` or `Δ‖J‖ − κΔ²/2`, whichever case holds. Mathematics. -/
theorem onset_window_sup_bound (φ φ' : ℝ → F) (T₀ Δ κ : ℝ) (J : F)
    (hφc : ContinuousOn φ (Icc T₀ (T₀ + Δ)))
    (hφ : ∀ s ∈ Ico T₀ (T₀ + Δ), HasDerivWithinAt φ (φ' s) (Ici s) s)
    (h0 : φ T₀ = 0)
    (hbound : ∀ s ∈ Ico T₀ (T₀ + Δ), ‖φ' s - J‖ ≤ κ * (s - T₀))
    (hκ : 0 < κ) (hJ : ‖J‖ ≤ κ * Δ) :
    ‖J‖ ^ 2 / (2 * κ) ≤ ‖φ (T₀ + ‖J‖ / κ)‖ := by
  have hq : 0 ≤ ‖J‖ / κ := div_nonneg (norm_nonneg J) hκ.le
  have hq2 : ‖J‖ / κ ≤ Δ := by
    rw [div_le_iff₀ hκ]
    linarith
  have hT : T₀ + ‖J‖ / κ ∈ Icc T₀ (T₀ + Δ) := ⟨by linarith, by linarith⟩
  have h := (DeriveOnset.onset_window_bound φ φ' T₀ Δ κ J hφc hφ h0 hbound _ hT).2
  have e : (T₀ + ‖J‖ / κ - T₀) * ‖J‖ - κ * (T₀ + ‖J‖ / κ - T₀) ^ 2 / 2 = ‖J‖ ^ 2 / (2 * κ) := by
    field_simp
    ring
  linarith [h, e]

end Window

section NowOrNever

variable {F : Type*} [NormedAddCommGroup F] [NormedSpace ℝ F]

-- OS-6 (Fix 1): `onset_now_or_never` (input `T₀ ∈ U`) is replaced by the checker's C-3 and C-3′,
-- brought word for word from CHECK-DERIVE-ONSET (`check_onset\CheckOnset.lean`). With the
-- difference of section 2 (α and β agree before `T₀`), `T₀ ∈ U` is met only by the zero difference
-- (the checker's C-1 `ana_through_change_forces_zero`, C-2 `kink_not_analyticAt`).

/-- **C-3. OS-6, with its hypothesis placed after the change.** For every real normed space `F`,
every `φ` analytic on a preconnected set `U` of moments that contains the window `(T₀, T₀ + τ)`,
`τ > 0` (`T₀` itself need not be in `U`): if `φ` is zero at every moment of the window, it is zero
at every moment of `U`. Mathematics (the identity theorem). -/
theorem onset_now_or_never_after {φ : ℝ → F} {U : Set ℝ} (hφ : AnalyticOnNhd ℝ φ U)
    (hU : IsPreconnected U) {T₀ τ : ℝ} (hτ : 0 < τ) (hsub : Ioo T₀ (T₀ + τ) ⊆ U)
    (hW : ∀ T ∈ Ioo T₀ (T₀ + τ), φ T = 0) : EqOn φ 0 U := by
  have hT₁ : T₀ + τ / 2 ∈ Ioo T₀ (T₀ + τ) := ⟨by linarith, by linarith⟩
  refine hφ.eqOn_zero_of_preconnected_of_frequently_eq_zero hU (hsub hT₁) ?_
  have hev : ∀ᶠ T in 𝓝 (T₀ + τ / 2), φ T = 0 := by
    filter_upwards [Ioo_mem_nhds hT₁.1 hT₁.2] with T hT using hW T hT
  exact (hev.filter_mono nhdsWithin_le_nhds).frequently

/-- **C-3′. The same, read as "now or never".** Where `φ` is analytic on a preconnected `U` that
contains every window `(T₀, T₀ + τ)` it is asked about, and not zero at some moment of `U`, it is not
zero at some moment of every such window. -/
theorem onset_now_or_never_after' {φ : ℝ → F} {U : Set ℝ} (hφ : AnalyticOnNhd ℝ φ U)
    (hU : IsPreconnected U) {T₀ : ℝ} (hne : ∃ T ∈ U, φ T ≠ 0) :
    ∀ τ : ℝ, 0 < τ → Ioo T₀ (T₀ + τ) ⊆ U → ∃ T ∈ Ioo T₀ (T₀ + τ), φ T ≠ 0 := by
  intro τ hτ hsub
  by_contra h
  push_neg at h
  obtain ⟨T, hT, hTne⟩ := hne
  exact hTne (onset_now_or_never_after hφ hU hτ hsub h hT)

/-- A member of C-3′'s class with `φ` not zero (it carries nothing): the difference after the change
for a part that takes the outcome `J` and moves freely, on the moments after `T₀`. -/
example (J : F) (hJ : J ≠ 0) (T₀ : ℝ) :
    AnalyticOnNhd ℝ (fun T : ℝ => (T - T₀) • J) (Ioi T₀) ∧ IsPreconnected (Ioi T₀) ∧
      ∃ T ∈ Ioi T₀, (fun T : ℝ => (T - T₀) • J) T ≠ 0 := by
  refine ⟨fun T _ => ?_, isPreconnected_Ioi, T₀ + 1, by simp, ?_⟩
  · exact (analyticAt_id.sub analyticAt_const).smul analyticAt_const
  · simp [hJ]

end NowOrNever

section NoAnalytic

-- Fix 2: the checker's C-4, brought word for word from CHECK-DERIVE-ONSET.

/-- **C-4. Without ANA: a window of zeros, then a change (a general counterexample).** For every real
normed spaces `X`, `F`, every quantity `G : X → F` that is constant on a ball of radius `r > 0` about
`x₀` and differs from `G x₀` at `x₀ + s • u` (`s > 0`, `u ≠ 0`), and the histories `x^α ≡ x₀` and
`x^β(T) = x₀ + (T − T₀) • u` (both meet OS-1's hypotheses with `v₀ = 0`): `G` has the derivative `0`
at `x₀` (so `J = 0`), the difference is zero at every moment of `(T₀, T₀ + r/‖u‖)`, and it is not
zero at `T₀ + s`. A smooth `G` of this kind exists on every real normed space with smooth bumps
(Mathlib's `ContDiffBump`); none is analytic unless it is constant along the ray. Mathematics. -/
theorem window_then_change {X F : Type*} [NormedAddCommGroup X] [NormedSpace ℝ X]
    [NormedAddCommGroup F] [NormedSpace ℝ F] (G : X → F) (x₀ u : X) (T₀ r s : ℝ) (hr : 0 < r)
    (hu : u ≠ 0) (hflat : ∀ y ∈ Metric.ball x₀ r, G y = G x₀) (hfar : G (x₀ + s • u) ≠ G x₀) :
    HasFDerivAt G (0 : X →L[ℝ] F) x₀ ∧
    (∀ T ∈ Ioo T₀ (T₀ + r / ‖u‖), G (x₀ + (T - T₀) • u) - G x₀ = 0) ∧
    G (x₀ + ((T₀ + s) - T₀) • u) - G x₀ ≠ 0 := by
  have hupos : 0 < ‖u‖ := norm_pos_iff.mpr hu
  refine ⟨?_, ?_, ?_⟩
  · refine (hasFDerivAt_const (G x₀) x₀).congr_of_eventuallyEq ?_
    filter_upwards [Metric.ball_mem_nhds x₀ hr] with y hy using hflat y hy
  · intro T hT
    have hlt : (T - T₀) * ‖u‖ < r := by
      have h1 : T - T₀ < r / ‖u‖ := by linarith [hT.2]
      calc (T - T₀) * ‖u‖ < r / ‖u‖ * ‖u‖ := by
            exact mul_lt_mul_of_pos_right h1 hupos
        _ = r := div_mul_cancel₀ r hupos.ne'
    have hmem : x₀ + (T - T₀) • u ∈ Metric.ball x₀ r := by
      rw [Metric.mem_ball, dist_eq_norm, add_sub_cancel_left, norm_smul,
        Real.norm_of_nonneg (by linarith [hT.1])]
      exact hlt
    rw [hflat _ hmem, sub_self]
  · rw [add_sub_cancel_left]
    exact sub_ne_zero.mpr hfar

end NoAnalytic

section Registration

/-- **OS-5. What each observer registers through light, and in which order.**

For every index type of sites and observers, every light times `D` read in one time (with
`D i O ≤ D i j + D j O`: the light from `i` that reaches `j` and goes on reaches `O` no sooner than the
light from `i` that reaches `O` first), every moment `t₀` of a change at `i`, every onset moment `s` at
`j`, and every clock `τO` of `O` that increases:

* at once (`s = t₀`), `O` registers through light the onset at `j` before the change at `i` exactly
  when `D j O < D i O`;
* for every law whose onset at `j` waits at least the light time `D i j`, `O` never registers the
  onset at `j` before the change at `i`;
* the order of the two registrations is the same on `O`'s own clock as in the time.

The case `O = j` with `D j j = 0` is the one-site lead of TC-4 (`onset_lags_decide`, fifth conjunct).
Mathematics. Class: GENERAL. -/
theorem registration_order {ι : Type*} (D : ι → ι → ℝ) (t₀ s : ℝ) (i j O : ι)
    (htri : D i O ≤ D i j + D j O) (τO : ℝ → ℝ) (hτ : StrictMono τO) :
    (s = t₀ → (s + D j O < t₀ + D i O ↔ D j O < D i O)) ∧
    (t₀ + D i j ≤ s → t₀ + D i O ≤ s + D j O) ∧
    (s + D j O < t₀ + D i O ↔ τO (s + D j O) < τO (t₀ + D i O)) := by
  refine ⟨fun h => ?_, fun h => by linarith, hτ.lt_iff_lt.symm⟩
  subst h
  constructor <;> intro h' <;> linarith

-- Fix 6: the checker's C-6 and C-7, brought word for word from CHECK-DERIVE-ONSET.

/-- **C-6. The order at an observer, with light times read at the moment each light is sent.**
For every light-time functions `DiO`, `Dij`, `DjO` of the moment of sending, every `t₀` and every
onset moment `s ≥ t₀ + Dij t₀` at `j`: if light from `i` that reaches `j` and goes on reaches `O` no
sooner than the first light from `i` (`htri`), and light from `j` to `O` keeps its order (`hord`:
`t + DjO t` does not decrease), then `O` never registers the onset at `j` before the change at `i`.
For the onset exactly at the light from `i` (`s = t₀ + Dij t₀`, (F)'s front), `hord` is not needed.
Mathematics. -/
theorem registration_order_moving (DiO Dij DjO : ℝ → ℝ) (t₀ s : ℝ)
    (htri : DiO t₀ ≤ Dij t₀ + DjO (t₀ + Dij t₀)) :
    (Monotone (fun t => t + DjO t) → t₀ + Dij t₀ ≤ s → t₀ + DiO t₀ ≤ s + DjO s) ∧
    (s = t₀ + Dij t₀ → t₀ + DiO t₀ ≤ s + DjO s) := by
  refine ⟨fun hord hs => ?_, fun hs => ?_⟩
  · have h := hord hs
    simp only at h
    linarith
  · subst hs
    linarith

/-- **C-7. Without `hord`, a law that waits longer than the light time can be registered first (a
general counterexample).** For every `t₀` and every `d > 0` there are light-time functions, all
values non-negative, with `htri`, and an onset moment `s > t₀ + Dij t₀`, such that `O` registers the
onset at `j` before the change at `i`. Mathematics. -/
theorem order_needs_light_order (t₀ d : ℝ) (hd : 0 < d) :
    ∃ DiO Dij DjO : ℝ → ℝ, ∃ s : ℝ,
      DiO t₀ ≤ Dij t₀ + DjO (t₀ + Dij t₀) ∧ t₀ + Dij t₀ < s ∧ (∀ t, 0 ≤ DjO t) ∧
      s + DjO s < t₀ + DiO t₀ := by
  refine ⟨fun _ => 2 * d, fun _ => d, fun t => if t = t₀ + d then d else d / 10,
    t₀ + 3 * d / 2, ?_, ?_, ?_, ?_⟩
  · simp only [if_true]
    linarith
  · linarith
  · intro t
    show 0 ≤ (if t = t₀ + d then d else d / 10)
    split_ifs <;> linarith
  · have hne : t₀ + 3 * d / 2 ≠ t₀ + d := by
      intro h
      linarith
    simp only [hne, if_false]
    linarith

end Registration

section Leads

-- Fix 8: the checker's C-8, brought word for word from CHECK-DERIVE-ONSET.

/-- **C-8. The two leads of a swapped pair separate the at-once law from every law that waits a
part of the light time.** For every index type of sites, every light times `L` in a time `T`, every
offsets `k` (`T_C = T + k`), every `λ` and every runs whose onset waits `λ` of the light time read in
`T_C` (`b i j + k j = a i j + k i + λ (L i j + k j − k i)`): the two leads of every swapped pair add
to `(1 − λ)(L i j + L j i)`, free of every offset; so they add to the two-way light time exactly when
`λ = 0` (wherever `L i j + L j i ≠ 0`). Mathematics. -/
theorem swapped_leads_two_way {ι : Type*} (L a b : ι → ι → ℝ) (k : ι → ℝ) (lam : ℝ)
    (hb : ∀ i j, b i j + k j = a i j + k i + lam * (L i j + k j - k i)) (i j : ι) :
    (a i j + L i j - b i j) + (a j i + L j i - b j i) = (1 - lam) * (L i j + L j i) ∧
    (L i j + L j i ≠ 0 →
      ((a i j + L i j - b i j) + (a j i + L j i - b j i) = L i j + L j i ↔ lam = 0)) := by
  have h1 := hb i j
  have h2 := hb j i
  have hsum : (a i j + L i j - b i j) + (a j i + L j i - b j i) = (1 - lam) * (L i j + L j i) := by
    linear_combination (-1 : ℝ) * h1 - h2
  refine ⟨hsum, fun hL => ?_⟩
  rw [hsum]
  constructor
  · intro h
    have : lam * (L i j + L j i) = 0 := by linarith
    rcases mul_eq_zero.mp this with h' | h'
    · exact h'
    · exact absurd h' hL
  · intro h
    rw [h]
    ring

end Leads

section Check

/-- A check, not a card. Instance of `onset_at_change` (OS-1 (ii)) with `X = Fin n → E` and
`G x = 𝒰′(x) z`: the first conjunct of Document 5's `coupling_eq_mixed_deriv` (R1), word for word in
its conclusion. -/
theorem coupling_rate_is_instance {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] {n : ℕ}
    (𝒰 : (Fin n → E) → ℝ) (xα xβ : ℝ → Fin n → E) (T₀ : ℝ) (v₀ u z : Fin n → E)
    (hU2 : DifferentiableAt ℝ (fderiv ℝ 𝒰) (xα T₀))
    (hplace : xβ T₀ = xα T₀)
    (hxα : HasDerivWithinAt xα v₀ (Ici T₀) T₀)
    (hxβ : HasDerivWithinAt xβ (v₀ + u) (Ici T₀) T₀) :
    HasDerivWithinAt (fun T => fderiv ℝ 𝒰 (xβ T) z - fderiv ℝ 𝒰 (xα T) z)
      (fderiv ℝ (fderiv ℝ 𝒰) (xα T₀) u z) (Ici T₀) T₀ := by
  have hF : HasFDerivAt (fun x => fderiv ℝ 𝒰 x z)
      ((fderiv ℝ (fderiv ℝ 𝒰) (xα T₀)).flip z) (xα T₀) := by
    have h := hU2.hasFDerivAt.clm_apply (hasFDerivAt_const z (xα T₀))
    convert h using 1
    ext w
    simp
  have hG : DifferentiableAt ℝ (fun x => fderiv ℝ 𝒰 x z) (xα T₀) := hF.differentiableAt
  have h := (onset_at_change (fun x => fderiv ℝ 𝒰 x z) xα xβ T₀ v₀ u hG hplace hxα hxβ).2.1
  rw [hF.fderiv] at h
  simpa using h

end Check

end DeriveOnset

#print axioms DeriveOnset.onset_at_change
#print axioms DeriveOnset.rate_jump_at_change
#print axioms DeriveOnset.onset_value_jump
#print axioms DeriveOnset.onset_window_bound
#print axioms DeriveOnset.onset_now_or_never_after
#print axioms DeriveOnset.onset_now_or_never_after'
#print axioms DeriveOnset.registration_order
#print axioms DeriveOnset.coupling_rate_is_instance
#print axioms DeriveOnset.window_then_change
#print axioms DeriveOnset.onset_window_sup_bound
#print axioms DeriveOnset.registration_order_moving
#print axioms DeriveOnset.order_needs_light_order
#print axioms DeriveOnset.swapped_leads_two_way
