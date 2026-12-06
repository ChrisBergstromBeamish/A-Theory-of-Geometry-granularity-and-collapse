import Mathlib
import Proofs.SR.FromConservation

/-!
# CHECK-DERIVE-HAND-C4: proofs of the statements proposed for the freeze (scratch, not built)

The definitions are copied word for word from DERIVE-HAND-C4's `DeriveHandC4Statement.lean`
(sha256 5B58673F...B172E3). The theorem statements are copied word for word. Checker's scratch
copy; never in a Lean root; compiled with `lake -d LEAN\gemini env lean`.
-/

namespace CheckC4

open Proofs.SR.FromConservation

section General

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

noncomputable def formK (κ : ℝ) (X : ℝ × E) : ℝ := X.1 ^ 2 - κ * ‖X.2‖ ^ 2

noncomputable def alongLine (κ : ℝ) (u : E) : ℝ × E →ₗ[ℝ] ℝ × E where
  toFun X := (gam κ ‖u‖ * (X.1 - κ * inner ℝ u X.2),
    X.2 + (κ * gam κ ‖u‖ ^ 2 / (1 + gam κ ‖u‖) * inner ℝ u X.2) • u - (gam κ ‖u‖ * X.1) • u)
  map_add' X Y := by
    simp only [Prod.fst_add, Prod.snd_add, inner_add_right, Prod.mk_add_mk]
    congr 1
    · ring
    · rw [mul_add, add_smul, mul_add, add_smul]
      abel
  map_smul' r X := by
    simp only [Prod.smul_fst, Prod.smul_snd, inner_smul_right, RingHom.id_apply, Prod.smul_mk,
      smul_eq_mul]
    congr 1
    · ring
    · rw [smul_sub, smul_add, smul_smul, smul_smul]
      congr 2 <;> ring_nf

noncomputable def turnOf (Q : E ≃ₗᵢ[ℝ] E) : ℝ × E →ₗ[ℝ] ℝ × E :=
  LinearMap.prodMap LinearMap.id Q.toLinearIsometry.toLinearMap

noncomputable def addVel (κ : ℝ) (u₁ u₂ : E) : E :=
  (1 + κ * inner ℝ u₁ u₂)⁻¹ • (u₁ + (gam κ ‖u₁‖)⁻¹ • u₂ +
    (κ * gam κ ‖u₁‖ / (1 + gam κ ‖u₁‖) * inner ℝ u₁ u₂) • u₁)

/-! ## Basic facts -/

theorem alongLine_apply (κ : ℝ) (u : E) (X : ℝ × E) :
    alongLine κ u X = (gam κ ‖u‖ * (X.1 - κ * inner ℝ u X.2),
      X.2 + (κ * gam κ ‖u‖ ^ 2 / (1 + gam κ ‖u‖) * inner ℝ u X.2) • u -
        (gam κ ‖u‖ * X.1) • u) := rfl

theorem turnOf_apply (Q : E ≃ₗᵢ[ℝ] E) (X : ℝ × E) : turnOf Q X = (X.1, Q X.2) := rfl

theorem gfacts {κ : ℝ} {u : E} (h : κ * ‖u‖ ^ 2 < 1) :
    0 < gam κ ‖u‖ ∧ gam κ ‖u‖ ^ 2 * (1 - κ * ‖u‖ ^ 2) = 1 ∧
    κ * gam κ ‖u‖ ^ 2 / (1 + gam κ ‖u‖) * ‖u‖ ^ 2 = gam κ ‖u‖ - 1 ∧
    κ * gam κ ‖u‖ ^ 2 / (1 + gam κ ‖u‖) * (1 + gam κ ‖u‖) = κ * gam κ ‖u‖ ^ 2 := by
  have hpos := gam_pos h
  have hsq := gam_sq h
  have h1 : 1 + gam κ ‖u‖ ≠ 0 := by positivity
  refine ⟨hpos, hsq, ?_, ?_⟩
  · rw [div_mul_eq_mul_div, div_eq_iff h1]
    linear_combination (-1) * hsq
  · field_simp

theorem gam_zero_kappa (v : ℝ) : gam 0 v = 1 := by
  simp [gam]

/-- The change at `-u` undoes the change at `u`. -/
theorem alongLine_neg_comp {κ : ℝ} {u : E} (h : κ * ‖u‖ ^ 2 < 1) :
    alongLine κ (-u) ∘ₗ alongLine κ u = LinearMap.id := by
  obtain ⟨hγ, hsq, hk, hk2⟩ := gfacts h
  refine LinearMap.ext fun X => ?_
  obtain ⟨t, x⟩ := X
  simp only [LinearMap.comp_apply, alongLine_apply, norm_neg, LinearMap.id_apply, inner_neg_left,
    inner_sub_right, inner_add_right, real_inner_smul_right, real_inner_self_eq_norm_sq]
  generalize κ * gam κ ‖u‖ ^ 2 / (1 + gam κ ‖u‖) = k at *
  generalize gam κ ‖u‖ = γ at *
  generalize inner ℝ u x = a
  refine Prod.ext ?_ ?_
  · simp only
    linear_combination t * hsq + γ * κ * a * hk
  · simp only
    linear_combination (norm := module) (a * hk2 + k * a * hk - γ * t * hk) • u

/-- The change along a line keeps `t² − κ|x|²`. -/
theorem alongLine_formK {κ : ℝ} {u : E} (h : κ * ‖u‖ ^ 2 < 1) (X : ℝ × E) :
    formK κ (alongLine κ u X) = formK κ X := by
  obtain ⟨hγ, hsq, hk, hk2⟩ := gfacts h
  obtain ⟨t, x⟩ := X
  simp only [formK, alongLine_apply]
  have e : x + (κ * gam κ ‖u‖ ^ 2 / (1 + gam κ ‖u‖) * inner ℝ u x) • u - (gam κ ‖u‖ * t) • u =
      x + (κ * gam κ ‖u‖ ^ 2 / (1 + gam κ ‖u‖) * inner ℝ u x - gam κ ‖u‖ * t) • u := by
    rw [sub_smul, add_sub_assoc]
  rw [e, norm_add_sq_real, norm_smul, real_inner_smul_right, real_inner_comm u x]
  simp only [mul_pow, Real.norm_eq_abs, sq_abs]
  generalize κ * gam κ ‖u‖ ^ 2 / (1 + gam κ ‖u‖) = k at *
  generalize gam κ ‖u‖ = γ at *
  generalize inner ℝ u x = a
  linear_combination t ^ 2 * hsq - κ * a ^ 2 * hk2 - κ * k * a ^ 2 * hk + 2 * κ * a * γ * t * hk

theorem alongLine_one (κ : ℝ) (u : E) :
    alongLine κ u (1, 0) = (gam κ ‖u‖, -(gam κ ‖u‖ • u)) := by
  simp [alongLine_apply]

/-- The change along the line of `-w` reads the first frame's tick as `γ (1, w)`. -/
theorem alongLine_neg_one (κ : ℝ) (w : E) :
    alongLine κ (-w) (1, 0) = (gam κ ‖w‖, gam κ ‖w‖ • w) := by
  simp [alongLine_apply]

/-- The frame moving at `w` reads its own tick `γ (1, w)` (read by the first frame) as `(1, 0)`. -/
theorem alongLine_gam_point {κ : ℝ} {w : E} (h : κ * ‖w‖ ^ 2 < 1) :
    alongLine κ w (gam κ ‖w‖, gam κ ‖w‖ • w) = (1, 0) := by
  obtain ⟨hγ, hsq, hk, hk2⟩ := gfacts h
  simp only [alongLine_apply, real_inner_smul_right, real_inner_self_eq_norm_sq]
  generalize κ * gam κ ‖w‖ ^ 2 / (1 + gam κ ‖w‖) = k at *
  generalize gam κ ‖w‖ = γ at *
  refine Prod.ext ?_ ?_
  · simp only
    linear_combination hsq
  · simp only
    linear_combination (norm := module) (γ * hk) • w

theorem turnOf_formK (κ : ℝ) (Q : E ≃ₗᵢ[ℝ] E) (X : ℝ × E) :
    formK κ (turnOf Q X) = formK κ X := by
  simp [formK, turnOf_apply]

theorem turnOf_one (Q : E ≃ₗᵢ[ℝ] E) : turnOf Q (1, 0) = (1, 0) := by
  simp [turnOf_apply]

theorem turnOf_refl : turnOf (LinearIsometryEquiv.refl ℝ E) = LinearMap.id := by
  refine LinearMap.ext fun X => ?_
  simp [turnOf_apply]

theorem turnOf_comp_symm (Q : E ≃ₗᵢ[ℝ] E) : turnOf Q ∘ₗ turnOf Q.symm = LinearMap.id := by
  refine LinearMap.ext fun X => ?_
  simp [turnOf_apply]

theorem turnOf_injective_param {Q Q' : E ≃ₗᵢ[ℝ] E} (h : turnOf Q = turnOf Q') : Q = Q' := by
  ext x
  have := congrArg (fun c => (c (0, x)).2) h
  simpa [turnOf_apply] using this

/-- (1.1): a turn carries the change along `u` to the change along `Q u`. -/
theorem turn_conj (κ : ℝ) (Q : E ≃ₗᵢ[ℝ] E) (u : E) :
    turnOf Q ∘ₗ alongLine κ u ∘ₗ turnOf Q.symm = alongLine κ (Q u) := by
  refine LinearMap.ext fun X => ?_
  obtain ⟨t, y⟩ := X
  have hi : inner ℝ u (Q.symm y) = inner ℝ (Q u) y := by
    rw [← LinearIsometryEquiv.inner_map_map Q u (Q.symm y), LinearIsometryEquiv.apply_symm_apply]
  simp only [LinearMap.comp_apply, turnOf_apply, alongLine_apply, LinearIsometryEquiv.norm_map, hi,
    map_sub, map_add, map_smul, LinearIsometryEquiv.apply_symm_apply]

/-- Step 1's reflection: a turn (a reversal) that takes `‖u‖ e` to `u`. -/
theorem exists_turn_to {e : E} (he : ‖e‖ = 1) {u : E} (hu : u ≠ 0) :
    ∃ Q : E ≃ₗᵢ[ℝ] E, Q (‖u‖ • e) = u := by
  have hn : ‖u‖ ≠ 0 := norm_ne_zero_iff.mpr hu
  have hnorm : ‖e‖ = ‖‖u‖⁻¹ • u‖ := by
    rw [he, norm_smul, norm_inv, norm_norm, inv_mul_cancel₀ hn]
  refine ⟨(ℝ ∙ (e - ‖u‖⁻¹ • u))ᗮ.reflection, ?_⟩
  rw [map_smul, Submodule.reflection_sub hnorm, smul_smul, mul_inv_cancel₀ hn, one_smul]

theorem gam_norm_smul_unit (κ v : ℝ) {e : E} (he : ‖e‖ = 1) : gam κ ‖v • e‖ = gam κ v := by
  rw [norm_smul, he, mul_one, Real.norm_eq_abs]
  unfold gam
  rw [sq_abs]

theorem alongLine_zero (κ : ℝ) : alongLine κ (0 : E) = LinearMap.id := by
  refine LinearMap.ext fun X => ?_
  simp [alongLine_apply, gam]

/-- (iii) from `hSR1`, `hturn`, `hcomp`: the change along every line is in `𝒞`. -/
theorem every_line_in {κ : ℝ} (𝒞 : Set (ℝ × E →ₗ[ℝ] ℝ × E)) {e : E} (he : ‖e‖ = 1)
    (hSR1 : ∀ v : ℝ, κ * v ^ 2 < 1 → alongLine κ (v • e) ∈ 𝒞)
    (hturn : ∀ Q : E ≃ₗᵢ[ℝ] E, turnOf Q ∈ 𝒞)
    (hcomp : ∀ c₁ ∈ 𝒞, ∀ c₂ ∈ 𝒞, c₂ ∘ₗ c₁ ∈ 𝒞) :
    ∀ u : E, κ * ‖u‖ ^ 2 < 1 → alongLine κ u ∈ 𝒞 := by
  intro u hu
  by_cases h0 : u = 0
  · have := hSR1 0 (by simp)
    simpa [h0] using this
  · obtain ⟨Q, hQ⟩ := exists_turn_to he h0
    have hline := hSR1 ‖u‖ hu
    have h1 := hcomp _ (hturn Q.symm) _ hline
    have h2 := hcomp _ h1 _ (hturn Q)
    have e2 : turnOf Q ∘ₗ (alongLine κ (‖u‖ • e) ∘ₗ turnOf Q.symm) = alongLine κ u := by
      rw [turn_conj, hQ]
    rwa [e2] at h2


theorem alongLine_comp_neg {κ : ℝ} {u : E} (h : κ * ‖u‖ ^ 2 < 1) :
    alongLine κ u ∘ₗ alongLine κ (-u) = LinearMap.id := by
  have h' : κ * ‖-u‖ ^ 2 < 1 := by rwa [norm_neg]
  simpa using alongLine_neg_comp h'

theorem formK_add (κ : ℝ) (X Y : ℝ × E) :
    formK κ (X + Y) = formK κ X + formK κ Y + 2 * (X.1 * Y.1 - κ * inner ℝ X.2 Y.2) := by
  simp only [formK, Prod.fst_add, Prod.snd_add, norm_add_sq_real]
  ring

theorem keeps_bilin {κ : ℝ} {c : ℝ × E →ₗ[ℝ] ℝ × E} (hc : ∀ X, formK κ (c X) = formK κ X)
    (X Y : ℝ × E) :
    (c X).1 * (c Y).1 - κ * inner ℝ (c X).2 (c Y).2 = X.1 * Y.1 - κ * inner ℝ X.2 Y.2 := by
  have h := hc (X + Y)
  rw [map_add, formK_add, formK_add, hc X, hc Y] at h
  linarith

/-- A form keeper that fixes the time axis is a turn (`κ > 0`, finite dimension). -/
theorem fix_time [FiniteDimensional ℝ E] {κ : ℝ} (hκ : 0 < κ) {c : ℝ × E →ₗ[ℝ] ℝ × E}
    (hc : ∀ X, formK κ (c X) = formK κ X) (h1 : c (1, 0) = (1, 0)) :
    ∃ Q : E ≃ₗᵢ[ℝ] E, c = turnOf Q := by
  have ht : ∀ x : E, (c (0, x)).1 = 0 := by
    intro x
    have := keeps_bilin hc (0, x) (1, 0)
    rw [h1] at this
    simpa using this
  let Ql : E →ₗ[ℝ] E := LinearMap.snd ℝ ℝ E ∘ₗ c ∘ₗ LinearMap.inr ℝ ℝ E
  have hcx : ∀ x, c (0, x) = (0, Ql x) := fun x => Prod.ext (ht x) rfl
  have hnorm : ∀ x, ‖Ql x‖ = ‖x‖ := by
    intro x
    have h0 := hc (0, x)
    rw [hcx x] at h0
    simp only [formK] at h0
    have h2 : ‖Ql x‖ ^ 2 = ‖x‖ ^ 2 := by
      have h3 : κ * ‖Ql x‖ ^ 2 = κ * ‖x‖ ^ 2 := by linarith
      exact mul_left_cancel₀ hκ.ne' h3
    rw [← Real.sqrt_sq (norm_nonneg (Ql x)), h2, Real.sqrt_sq (norm_nonneg x)]
  let Li : E →ₗᵢ[ℝ] E := { Ql with norm_map' := hnorm }
  refine ⟨Li.toLinearIsometryEquiv rfl, LinearMap.ext fun X => ?_⟩
  obtain ⟨t, x⟩ := X
  have hX : ((t, x) : ℝ × E) = t • ((1 : ℝ), (0 : E)) + (0, x) := by simp
  rw [hX, map_add, map_smul, h1, hcx]
  simp [turnOf_apply, Li]

/-- The polar form at a given preimage of the time axis (`κ > 0`, finite dimension). -/
theorem polar_at [FiniteDimensional ℝ E] {κ : ℝ} (hκ : 0 < κ) {c : ℝ × E →ₗ[ℝ] ℝ × E}
    (hc : ∀ X, formK κ (c X) = formK κ X) {s : ℝ} (hs : 0 < s) {w : E}
    (hcw : c (s, s • w) = (1, 0)) :
    κ * ‖w‖ ^ 2 < 1 ∧ gam κ ‖w‖ = s ∧ ∃ Q : E ≃ₗᵢ[ℝ] E, c = turnOf Q ∘ₗ alongLine κ w := by
  have hn : ‖s • w‖ = s * ‖w‖ := by rw [norm_smul, Real.norm_eq_abs, abs_of_pos hs]
  have hF := hc (s, s • w)
  rw [hcw] at hF
  simp only [formK, hn, norm_zero] at hF
  have hF' : s ^ 2 * (1 - κ * ‖w‖ ^ 2) = 1 := by linear_combination (-1 : ℝ) * hF
  have hs2 : 0 < s ^ 2 := by positivity
  have hlt : κ * ‖w‖ ^ 2 < 1 := by
    by_contra hge
    push Not at hge
    have : s ^ 2 * (1 - κ * ‖w‖ ^ 2) ≤ 0 :=
      mul_nonpos_of_nonneg_of_nonpos hs2.le (by linarith)
    linarith
  have hg : gam κ ‖w‖ = s := by
    have h1 : 1 - κ * ‖w‖ ^ 2 = (s⁻¹) ^ 2 := by
      field_simp
      linarith
    unfold gam
    rw [h1, Real.sqrt_sq (by positivity), one_div, inv_inv]
  refine ⟨hlt, hg, ?_⟩
  have hd : ∀ X, formK κ ((c ∘ₗ alongLine κ (-w)) X) = formK κ X := by
    intro X
    rw [LinearMap.comp_apply, hc, alongLine_formK (by rwa [norm_neg])]
  have hd1 : (c ∘ₗ alongLine κ (-w)) (1, 0) = (1, 0) := by
    rw [LinearMap.comp_apply, alongLine_neg_one, hg, hcw]
  obtain ⟨Q, hQ⟩ := fix_time hκ hd hd1
  refine ⟨Q, ?_⟩
  calc c = c ∘ₗ (alongLine κ (-w) ∘ₗ alongLine κ w) := by
        rw [alongLine_neg_comp hlt, LinearMap.comp_id]
    _ = (c ∘ₗ alongLine κ (-w)) ∘ₗ alongLine κ w := by rw [LinearMap.comp_assoc]
    _ = turnOf Q ∘ₗ alongLine κ w := by rw [hQ]

/-- The polar form (3.3): a linear form keeper with a positive time part of `c (1, 0)` is
`turnOf Q ∘ alongLine w` (`κ > 0`, finite dimension). -/
theorem polar [FiniteDimensional ℝ E] {κ : ℝ} (hκ : 0 < κ) {c : ℝ × E →ₗ[ℝ] ℝ × E}
    (hc : ∀ X, formK κ (c X) = formK κ X) (hpos : 0 < (c (1, 0)).1) :
    ∃ w : E, κ * ‖w‖ ^ 2 < 1 ∧ ∃ Q : E ≃ₗᵢ[ℝ] E, c = turnOf Q ∘ₗ alongLine κ w := by
  have hinj : Function.Injective c := by
    rw [injective_iff_map_eq_zero]
    intro X hX
    have h1 := keeps_bilin hc X (X.1, 0)
    have h2 := keeps_bilin hc X (0, X.2)
    rw [hX] at h1 h2
    simp only [Prod.fst_zero, Prod.snd_zero, zero_mul, inner_zero_left, mul_zero, sub_zero,
      inner_zero_right, zero_sub] at h1 h2
    have hx1 : X.1 = 0 := by nlinarith
    have hx2 : inner ℝ X.2 X.2 = 0 := by
      have : κ * inner ℝ X.2 X.2 = 0 := by linarith
      rcases mul_eq_zero.mp this with h | h
      · exact absurd h hκ.ne'
      · exact h
    exact Prod.ext hx1 (inner_self_eq_zero.mp hx2)
  obtain ⟨X₀, hX₀⟩ := (LinearMap.injective_iff_surjective.mp hinj) (1, 0)
  have hs : X₀.1 = (c (1, 0)).1 := by
    have := keeps_bilin hc X₀ (1, 0)
    rw [hX₀] at this
    simp only [one_mul, inner_zero_left, mul_zero, sub_zero, inner_zero_right, mul_one] at this
    exact this.symm
  have hs0 : 0 < X₀.1 := hs ▸ hpos
  have hX : ((X₀.1, X₀.1 • (X₀.1⁻¹ • X₀.2)) : ℝ × E) = X₀ := by
    rw [smul_smul, mul_inv_cancel₀ hs0.ne', one_smul]
  have hcw : c (X₀.1, X₀.1 • (X₀.1⁻¹ • X₀.2)) = (1, 0) := by rw [hX, hX₀]
  obtain ⟨hlt, -, Q, hQ⟩ := polar_at hκ hc hs0 hcw
  exact ⟨_, hlt, Q, hQ⟩

/-- `1 + κ u₁·u₂ > 0` below the ceiling (Cauchy–Schwarz). -/
theorem one_add_pos {κ : ℝ} (hκ : 0 ≤ κ) {u₁ u₂ : E} (h₁ : κ * ‖u₁‖ ^ 2 < 1)
    (h₂ : κ * ‖u₂‖ ^ 2 < 1) : 0 < 1 + κ * inner ℝ u₁ u₂ := by
  have hcs := abs_real_inner_le_norm u₁ u₂
  have h2 : (inner ℝ u₁ u₂) ^ 2 ≤ (‖u₁‖ * ‖u₂‖) ^ 2 := by
    rw [← sq_abs]
    exact pow_le_pow_left₀ (abs_nonneg _) hcs 2
  have ha : 0 ≤ κ * ‖u₁‖ ^ 2 := mul_nonneg hκ (sq_nonneg _)
  have hb : 0 ≤ κ * ‖u₂‖ ^ 2 := mul_nonneg hκ (sq_nonneg _)
  have h3 : (κ * inner ℝ u₁ u₂) ^ 2 < 1 := by
    have h4 : (κ * inner ℝ u₁ u₂) ^ 2 ≤ (κ * (‖u₁‖ * ‖u₂‖)) ^ 2 := by
      rw [mul_pow, mul_pow κ]
      exact mul_le_mul_of_nonneg_left h2 (sq_nonneg κ)
    have h5 : (κ * ‖u₁‖ ^ 2) * (κ * ‖u₂‖ ^ 2) < 1 := by
      nlinarith [mul_nonneg ha (sub_nonneg.2 h₂.le)]
    have e : (κ * (‖u₁‖ * ‖u₂‖)) ^ 2 = (κ * ‖u₁‖ ^ 2) * (κ * ‖u₂‖ ^ 2) := by ring
    linarith
  nlinarith [sq_nonneg (1 + κ * inner ℝ u₁ u₂)]

/-- The change along `u₂` after the change along `u₁` reads `s (1, addVel)` as `(1, 0)`, with
`s = γ₁ γ₂ (1 + κ u₁·u₂)`. -/
theorem comp_preimage {κ : ℝ} (hκ : 0 ≤ κ) {u₁ u₂ : E} (h₁ : κ * ‖u₁‖ ^ 2 < 1)
    (h₂ : κ * ‖u₂‖ ^ 2 < 1) :
    (alongLine κ u₂ ∘ₗ alongLine κ u₁)
      (gam κ ‖u₁‖ * gam κ ‖u₂‖ * (1 + κ * inner ℝ u₁ u₂),
       (gam κ ‖u₁‖ * gam κ ‖u₂‖ * (1 + κ * inner ℝ u₁ u₂)) • addVel κ u₁ u₂) = (1, 0) := by
  have hp := one_add_pos hκ h₁ h₂
  obtain ⟨hγ1, hsq1, hk1, hk21⟩ := gfacts h₁
  have hX : ((gam κ ‖u₁‖ * gam κ ‖u₂‖ * (1 + κ * inner ℝ u₁ u₂),
       (gam κ ‖u₁‖ * gam κ ‖u₂‖ * (1 + κ * inner ℝ u₁ u₂)) • addVel κ u₁ u₂) : ℝ × E)
      = alongLine κ (-u₁) (alongLine κ (-u₂) (1, 0)) := by
    rw [alongLine_neg_one]
    simp only [alongLine_apply, norm_neg, inner_neg_left, real_inner_smul_right, addVel]
    have ha : (1 + κ * inner ℝ u₁ u₂) * (1 + κ * inner ℝ u₁ u₂)⁻¹ = 1 :=
      mul_inv_cancel₀ hp.ne'
    have hb : gam κ ‖u₁‖ * (gam κ ‖u₁‖)⁻¹ = 1 := mul_inv_cancel₀ hγ1.ne'
    generalize (1 + κ * inner ℝ u₁ u₂)⁻¹ = P at *
    generalize (gam κ ‖u₁‖)⁻¹ = I at *
    generalize gam κ ‖u₂‖ = γ₂
    generalize inner ℝ u₁ u₂ = d at *
    generalize gam κ ‖u₁‖ = γ₁ at *
    refine Prod.ext ?_ ?_
    · simp only
      ring
    · simp only
      linear_combination (norm := module)
        (γ₁ * γ₂ * ha + κ * γ₁ ^ 2 * γ₂ * d * (1 + γ₁)⁻¹ * ha) • u₁ +
        (γ₂ * γ₁ * I * ha + γ₂ * hb) • u₂
  rw [hX, LinearMap.comp_apply, ← LinearMap.comp_apply (alongLine κ u₁) (alongLine κ (-u₁)),
    alongLine_comp_neg h₁, LinearMap.id_apply,
    ← LinearMap.comp_apply (alongLine κ u₂) (alongLine κ (-u₂)), alongLine_comp_neg h₂,
    LinearMap.id_apply]


/-- A change along the line of a unit `e`, in the line's own terms. -/
theorem alongLine_line {κ v : ℝ} {e : E} (he : ‖e‖ = 1) (h : κ * v ^ 2 < 1) (t : ℝ) (x : E) :
    alongLine κ (v • e) (t, x) = (gam κ v * (t - κ * v * inner ℝ e x),
      x + ((gam κ v - 1) * inner ℝ e x - gam κ v * t * v) • e) := by
  have hn : ‖v • e‖ ^ 2 = v ^ 2 := by rw [norm_smul, he, mul_one, Real.norm_eq_abs, sq_abs]
  have h' : κ * ‖v • e‖ ^ 2 < 1 := by rwa [hn]
  obtain ⟨hγ, hsq, hk, hk2⟩ := gfacts h'
  rw [hn, gam_norm_smul_unit κ v he] at hk
  simp only [alongLine_apply, gam_norm_smul_unit κ v he, real_inner_smul_left]
  generalize κ * gam κ v ^ 2 / (1 + gam κ v) = k at *
  generalize gam κ v = γ at *
  generalize inner ℝ e x = ξ
  refine Prod.ext ?_ ?_
  · simp only
    ring
  · simp only
    linear_combination (norm := module) (ξ * hk) • e

/-- **The card's test** (an instance of (iv) on one line): SR-L7's composition, and no turn. -/
theorem addVel_line (κ : ℝ) (hκ : 0 ≤ κ) (e : E) (he : ‖e‖ = 1) (v₁ v₂ : ℝ)
    (h₁ : κ * v₁ ^ 2 < 1) (h₂ : κ * v₂ ^ 2 < 1) :
    addVel κ (v₁ • e) (v₂ • e) = ((v₁ + v₂) / (1 + κ * v₁ * v₂)) • e ∧
      alongLine κ (v₂ • e) ∘ₗ alongLine κ (v₁ • e) =
        alongLine κ (((v₁ + v₂) / (1 + κ * v₁ * v₂)) • e) := by
  obtain ⟨hp, h₃⟩ := compose_inside κ v₁ v₂ hκ h₁ h₂
  have hg3 := gam_compose κ v₁ v₂ hκ h₁ h₂
  have hee : inner ℝ e e = 1 := by rw [real_inner_self_eq_norm_sq, he, one_pow]
  have hγ1 := gam_pos h₁
  have hsq1 := gam_sq h₁
  constructor
  · have hs : (gam κ v₁)⁻¹ + κ * gam κ v₁ / (1 + gam κ v₁) * v₁ ^ 2 = 1 := by
      have h1 : 1 + gam κ v₁ ≠ 0 := by positivity
      field_simp
      linear_combination (-1 : ℝ) * hsq1
    simp only [addVel, gam_norm_smul_unit κ v₁ he, real_inner_smul_left, real_inner_smul_right,
      hee]
    have hP : (1 + κ * (v₂ * (v₁ * 1)))⁻¹ = (1 + κ * v₁ * v₂)⁻¹ := by ring
    rw [hP]
    linear_combination (norm := module) ((1 + κ * v₁ * v₂)⁻¹ * v₂ * hs) • e
  · refine LinearMap.ext fun X => ?_
    obtain ⟨t, x⟩ := X
    rw [LinearMap.comp_apply, alongLine_line he h₁, alongLine_line he h₂, alongLine_line he h₃, hg3]
    simp only [inner_add_right, real_inner_smul_right, hee]
    have hv3 : (v₁ + v₂) / (1 + κ * v₁ * v₂) * (1 + κ * v₁ * v₂) = v₁ + v₂ :=
      div_mul_cancel₀ _ hp.ne'
    generalize (v₁ + v₂) / (1 + κ * v₁ * v₂) = v₃ at *
    generalize gam κ v₁ = γ₁ at *
    generalize gam κ v₂ = γ₂ at *
    generalize inner ℝ e x = ξ
    refine Prod.ext ?_ ?_
    · simp only
      linear_combination (γ₁ * γ₂ * κ * ξ) * hv3
    · simp only
      linear_combination (norm := module) (γ₁ * γ₂ * t * hv3) • e

/-- Two changes along one line (or with one of them zero) make one change, with no turn. -/
theorem dep_comp {κ : ℝ} (hκ : 0 ≤ κ) {u₁ u₂ : E} (h₁ : κ * ‖u₁‖ ^ 2 < 1)
    (h₂ : κ * ‖u₂‖ ^ 2 < 1) (hdep : ∃ r : ℝ, u₂ = r • u₁ ∨ u₁ = r • u₂) :
    alongLine κ u₂ ∘ₗ alongLine κ u₁ = alongLine κ (addVel κ u₁ u₂) := by
  have key : ∀ (e : E), ‖e‖ = 1 → ∀ a b : ℝ, κ * a ^ 2 < 1 → κ * b ^ 2 < 1 →
      alongLine κ (b • e) ∘ₗ alongLine κ (a • e) = alongLine κ (addVel κ (a • e) (b • e)) := by
    intro e he a b ha hb
    obtain ⟨h1, h2⟩ := addVel_line κ hκ e he a b ha hb
    rw [h1, h2]
  have hzero : addVel κ (0 : E) 0 = 0 := by simp [addVel]
  obtain ⟨r, hr | hr⟩ := hdep
  · by_cases hu : u₁ = 0
    · have hu2 : u₂ = 0 := by rw [hr, hu, smul_zero]
      rw [hu, hu2, hzero, alongLine_zero, LinearMap.id_comp]
    · obtain ⟨e, he_def⟩ : ∃ e : E, e = ‖u₁‖⁻¹ • u₁ := ⟨_, rfl⟩
      have hn : ‖u₁‖ ≠ 0 := norm_ne_zero_iff.mpr hu
      have he : ‖e‖ = 1 := by rw [he_def, norm_smul, norm_inv, norm_norm, inv_mul_cancel₀ hn]
      have hu1 : u₁ = ‖u₁‖ • e := by rw [he_def, smul_smul, mul_inv_cancel₀ hn, one_smul]
      have hu2 : u₂ = (r * ‖u₁‖) • e := by
        rw [hr, he_def, smul_smul, mul_assoc, mul_inv_cancel₀ hn, mul_one]
      have hb : κ * (r * ‖u₁‖) ^ 2 < 1 := by
        have h3 : ‖u₂‖ = |r| * ‖u₁‖ := by rw [hr, norm_smul, Real.norm_eq_abs]
        rw [h3, mul_pow, sq_abs] at h₂
        rwa [mul_pow]
      have := key e he ‖u₁‖ (r * ‖u₁‖) h₁ hb
      rw [← hu1, ← hu2] at this
      exact this
  · by_cases hu : u₂ = 0
    · have hu1 : u₁ = 0 := by rw [hr, hu, smul_zero]
      rw [hu, hu1, hzero, alongLine_zero, LinearMap.id_comp]
    · obtain ⟨e, he_def⟩ : ∃ e : E, e = ‖u₂‖⁻¹ • u₂ := ⟨_, rfl⟩
      have hn : ‖u₂‖ ≠ 0 := norm_ne_zero_iff.mpr hu
      have he : ‖e‖ = 1 := by rw [he_def, norm_smul, norm_inv, norm_norm, inv_mul_cancel₀ hn]
      have hu2 : u₂ = ‖u₂‖ • e := by rw [he_def, smul_smul, mul_inv_cancel₀ hn, one_smul]
      have hu1 : u₁ = (r * ‖u₂‖) • e := by
        rw [hr, he_def, smul_smul, mul_assoc, mul_inv_cancel₀ hn, mul_one]
      have ha : κ * (r * ‖u₂‖) ^ 2 < 1 := by
        have h3 : ‖u₁‖ = |r| * ‖u₂‖ := by rw [hr, norm_smul, Real.norm_eq_abs]
        rw [h3, mul_pow, sq_abs] at h₁
        rwa [mul_pow]
      have := key e he (r * ‖u₂‖) ‖u₂‖ ha h₂
      rw [← hu1, ← hu2] at this
      exact this


/-- For `κ > 0`: if the two changes compose to one change along a line with no turn, the two
velocities lie on one line (or one is zero). -/
theorem no_turn_dep {κ : ℝ} (hκ : 0 < κ) {u₁ u₂ w : E}
    (h₁ : κ * ‖u₁‖ ^ 2 < 1) (h₂ : κ * ‖u₂‖ ^ 2 < 1)
    (hL : alongLine κ u₂ ∘ₗ alongLine κ u₁ = alongLine κ w) :
    ∃ r : ℝ, u₂ = r • u₁ ∨ u₁ = r • u₂ := by
  by_contra hnd
  have hu1 : u₁ ≠ 0 := fun h => hnd ⟨0, Or.inr (by rw [h, zero_smul])⟩
  have hu2 : u₂ ≠ 0 := fun h => hnd ⟨0, Or.inl (by rw [h, zero_smul])⟩
  obtain ⟨hγ1, hsq1, hk1, hk21⟩ := gfacts h₁
  obtain ⟨hγ2, hsq2, hk2, hk22⟩ := gfacts h₂
  have colL : ((alongLine κ u₂ ∘ₗ alongLine κ u₁) (1, 0)).2 =
      -(gam κ ‖u₁‖ • u₁) - (gam κ ‖u₂‖ * gam κ ‖u₁‖ +
        κ * gam κ ‖u₂‖ ^ 2 / (1 + gam κ ‖u₂‖) * gam κ ‖u₁‖ * inner ℝ u₁ u₂) • u₂ := by
    rw [LinearMap.comp_apply, alongLine_one, alongLine_apply]
    simp only [inner_neg_right, real_inner_smul_right, real_inner_comm u₁ u₂]
    module
  have rowL : ∀ x : E, ((alongLine κ u₂ ∘ₗ alongLine κ u₁) (0, x)).1 =
      -κ * inner ℝ (gam κ ‖u₂‖ • ((gam κ ‖u₁‖ +
        κ * gam κ ‖u₁‖ ^ 2 / (1 + gam κ ‖u₁‖) * inner ℝ u₁ u₂) • u₁ + u₂)) x := by
    intro x
    rw [LinearMap.comp_apply, alongLine_apply, alongLine_apply]
    simp only [inner_add_right, inner_sub_right, real_inner_smul_right, real_inner_smul_left,
      inner_add_left, real_inner_comm u₁ u₂]
    ring
  have rowR : ∀ x : E, (alongLine κ w (0, x)).1 = -κ * inner ℝ (gam κ ‖w‖ • w) x := by
    intro x
    rw [alongLine_apply]
    simp only [real_inner_smul_left]
    ring
  have vB : gam κ ‖w‖ • w = gam κ ‖u₂‖ • ((gam κ ‖u₁‖ +
      κ * gam κ ‖u₁‖ ^ 2 / (1 + gam κ ‖u₁‖) * inner ℝ u₁ u₂) • u₁ + u₂) := by
    refine ext_inner_right ℝ fun x => ?_
    have h := (rowL x).symm.trans
      ((congrArg (fun c : ℝ × E →ₗ[ℝ] ℝ × E => (c (0, x)).1) hL).trans (rowR x))
    have hκ0 : -κ ≠ 0 := neg_ne_zero.mpr hκ.ne'
    exact (mul_left_cancel₀ hκ0 h).symm
  have vA : gam κ ‖w‖ • w = gam κ ‖u₁‖ • u₁ + (gam κ ‖u₂‖ * gam κ ‖u₁‖ +
        κ * gam κ ‖u₂‖ ^ 2 / (1 + gam κ ‖u₂‖) * gam κ ‖u₁‖ * inner ℝ u₁ u₂) • u₂ := by
    have hR : (alongLine κ w (1, 0)).2 = -(gam κ ‖w‖ • w) := by rw [alongLine_one]
    have h := colL.symm.trans
      ((congrArg (fun c : ℝ × E →ₗ[ℝ] ℝ × E => (c (1, 0)).2) hL).trans hR)
    linear_combination (norm := module) h
  have hk1pos : 0 < κ * gam κ ‖u₁‖ ^ 2 / (1 + gam κ ‖u₁‖) :=
    div_pos (mul_pos hκ (pow_pos hγ1 2)) (by linarith)
  have hk2pos : 0 < κ * gam κ ‖u₂‖ ^ 2 / (1 + gam κ ‖u₂‖) :=
    div_pos (mul_pos hκ (pow_pos hγ2 2)) (by linarith)
  generalize κ * gam κ ‖u₁‖ ^ 2 / (1 + gam κ ‖u₁‖) = k₁ at *
  generalize κ * gam κ ‖u₂‖ ^ 2 / (1 + gam κ ‖u₂‖) = k₂ at *
  generalize gam κ ‖u₁‖ = γ₁ at *
  generalize gam κ ‖u₂‖ = γ₂ at *
  generalize hd : inner ℝ u₁ u₂ = d at *
  have hcomb : (γ₂ * γ₁ + γ₂ * k₁ * d - γ₁) • u₁ + (γ₂ - γ₂ * γ₁ - k₂ * γ₁ * d) • u₂ = 0 := by
    linear_combination (norm := module) vA - vB
  have hb0 : γ₂ - γ₂ * γ₁ - k₂ * γ₁ * d = 0 := by
    by_contra hb
    apply hnd
    refine ⟨-(γ₂ * γ₁ + γ₂ * k₁ * d - γ₁) / (γ₂ - γ₂ * γ₁ - k₂ * γ₁ * d), Or.inl ?_⟩
    have hbu : (γ₂ - γ₂ * γ₁ - k₂ * γ₁ * d) • u₂ = -((γ₂ * γ₁ + γ₂ * k₁ * d - γ₁) • u₁) := by
      linear_combination (norm := module) hcomb
    calc u₂ = (γ₂ - γ₂ * γ₁ - k₂ * γ₁ * d)⁻¹ • ((γ₂ - γ₂ * γ₁ - k₂ * γ₁ * d) • u₂) := by
          rw [smul_smul, inv_mul_cancel₀ hb, one_smul]
      _ = (-(γ₂ * γ₁ + γ₂ * k₁ * d - γ₁) / (γ₂ - γ₂ * γ₁ - k₂ * γ₁ * d)) • u₁ := by
          rw [hbu, smul_neg, smul_smul, ← neg_smul]
          congr 1
          ring
  have ha0 : γ₂ * γ₁ + γ₂ * k₁ * d - γ₁ = 0 := by
    rw [hb0, zero_smul, add_zero] at hcomb
    exact (smul_eq_zero.mp hcomb).resolve_right hu1
  have h1 : γ₂ * k₁ * d = -(γ₁ * k₂ * ‖u₂‖ ^ 2) := by linear_combination ha0 + γ₁ * hk2
  have h2 : γ₁ * k₂ * d = -(γ₂ * k₁ * ‖u₁‖ ^ 2) := by linear_combination -hb0 + γ₂ * hk1
  have h12 : (γ₁ * γ₂ * k₁ * k₂) * (d ^ 2 - ‖u₁‖ ^ 2 * ‖u₂‖ ^ 2) = 0 := by
    linear_combination (γ₁ * k₂ * d) * h1 + (-(γ₁ * k₂ * ‖u₂‖ ^ 2)) * h2
  have hne : γ₁ * γ₂ * k₁ * k₂ ≠ 0 :=
    (mul_pos (mul_pos (mul_pos hγ1 hγ2) hk1pos) hk2pos).ne'
  have hd2 : d ^ 2 = (‖u₁‖ * ‖u₂‖) ^ 2 := by
    have := (mul_eq_zero.mp h12).resolve_left hne
    rw [mul_pow]
    linarith
  have hpos12 : 0 < ‖u₁‖ * ‖u₂‖ := mul_pos (norm_pos_iff.mpr hu1) (norm_pos_iff.mpr hu2)
  have habs : |d| = ‖u₁‖ * ‖u₂‖ := by
    rw [← Real.sqrt_sq_eq_abs, hd2, Real.sqrt_sq hpos12.le]
  have hone : |inner ℝ u₁ u₂ / (‖u₁‖ * ‖u₂‖)| = 1 := by
    rw [hd, abs_div, habs, abs_of_pos hpos12, div_self hpos12.ne']
  obtain ⟨-, r, -, hr⟩ := (abs_real_inner_div_norm_mul_norm_eq_one_iff u₁ u₂).mp hone
  exact hnd ⟨r, Or.inl hr⟩


/-- **HAND C4 `change_of_frame_every_direction`**, the statement proposed for the freeze, word for
word. -/
theorem change_of_frame_every_direction [FiniteDimensional ℝ E] (κ : ℝ) (hκ : 0 ≤ κ)
    (𝒞 : Set (ℝ × E →ₗ[ℝ] ℝ × E)) (e : E) (he : ‖e‖ = 1)
    (hSR1 : ∀ v : ℝ, κ * v ^ 2 < 1 → alongLine κ (v • e) ∈ 𝒞)
    (hturn : ∀ Q : E ≃ₗᵢ[ℝ] E, turnOf Q ∈ 𝒞)
    (hcomp : ∀ c₁ ∈ 𝒞, ∀ c₂ ∈ 𝒞, c₂ ∘ₗ c₁ ∈ 𝒞)
    (hrest : ∀ c ∈ 𝒞, (∃ a : ℝ, c (1, 0) = (a, 0)) → ∃ Q : E ≃ₗᵢ[ℝ] E, c = turnOf Q)
    (hvel : ∀ c ∈ 𝒞, ∃ w : E, κ * ‖w‖ ^ 2 < 1 ∧ ∃ a : ℝ, 0 < a ∧ c (a, a • w) = (1, 0)) :
    -- (i) every change is one change along one line followed by a turn, both unique
    (∀ c ∈ 𝒞, ∃ w : E, κ * ‖w‖ ^ 2 < 1 ∧ ∃ Q : E ≃ₗᵢ[ℝ] E,
        c = turnOf Q ∘ₗ alongLine κ w ∧
        ∀ (w' : E) (Q' : E ≃ₗᵢ[ℝ] E), κ * ‖w'‖ ^ 2 < 1 → c = turnOf Q' ∘ₗ alongLine κ w' →
          w' = w ∧ Q' = Q) ∧
    -- (ii) every change keeps t² − κ|x|² and the direction of time
    (∀ c ∈ 𝒞, (∀ X, formK κ (c X) = formK κ X) ∧ 0 < (c (1, 0)).1) ∧
    -- (iii) the change along every line is a change of frame
    (∀ u : E, κ * ‖u‖ ^ 2 < 1 → alongLine κ u ∈ 𝒞) ∧
    -- (iv) two changes along any two lines: the change along the composed velocity's line,
    -- then a turn; for κ > 0 the turn is the identity exactly when the two lines agree
    (∀ u₁ u₂ : E, κ * ‖u₁‖ ^ 2 < 1 → κ * ‖u₂‖ ^ 2 < 1 →
      κ * ‖addVel κ u₁ u₂‖ ^ 2 < 1 ∧
      ∃ Q : E ≃ₗᵢ[ℝ] E,
        alongLine κ u₂ ∘ₗ alongLine κ u₁ = turnOf Q ∘ₗ alongLine κ (addVel κ u₁ u₂) ∧
        (0 < κ → (Q = LinearIsometryEquiv.refl ℝ E ↔ ∃ r : ℝ, u₂ = r • u₁ ∨ u₁ = r • u₂))) ∧
    -- (v) for κ > 0 the changes are exactly the linear maps that keep t² − κ|x|² and the
    -- direction of time
    (0 < κ → ∀ c : ℝ × E →ₗ[ℝ] ℝ × E,
      c ∈ 𝒞 ↔ ((∀ X, formK κ (c X) = formK κ X) ∧ 0 < (c (1, 0)).1)) := by
  have hiii := every_line_in 𝒞 he hSR1 hturn hcomp
  -- cancelling a change along a line on the right
  have cancel : ∀ {w : E}, κ * ‖w‖ ^ 2 < 1 → ∀ {Q Q' : E ≃ₗᵢ[ℝ] E},
      turnOf Q' ∘ₗ alongLine κ w = turnOf Q ∘ₗ alongLine κ w → Q' = Q := by
    intro w hw Q Q' h3
    apply turnOf_injective_param
    calc turnOf Q' = (turnOf Q' ∘ₗ alongLine κ w) ∘ₗ alongLine κ (-w) := by
          rw [LinearMap.comp_assoc, alongLine_comp_neg hw, LinearMap.comp_id]
      _ = (turnOf Q ∘ₗ alongLine κ w) ∘ₗ alongLine κ (-w) := by rw [h3]
      _ = turnOf Q := by rw [LinearMap.comp_assoc, alongLine_comp_neg hw, LinearMap.comp_id]
  -- (i)
  have hi : ∀ c ∈ 𝒞, ∃ w : E, κ * ‖w‖ ^ 2 < 1 ∧ ∃ Q : E ≃ₗᵢ[ℝ] E,
      c = turnOf Q ∘ₗ alongLine κ w ∧
      ∀ (w' : E) (Q' : E ≃ₗᵢ[ℝ] E), κ * ‖w'‖ ^ 2 < 1 → c = turnOf Q' ∘ₗ alongLine κ w' →
        w' = w ∧ Q' = Q := by
    intro c hc
    obtain ⟨w, hw, a, ha, hca⟩ := hvel c hc
    have hwneg : κ * ‖-w‖ ^ 2 < 1 := by rwa [norm_neg]
    have hd : c ∘ₗ alongLine κ (-w) ∈ 𝒞 := hcomp _ (hiii _ hwneg) _ hc
    have hd1 : ∃ a' : ℝ, (c ∘ₗ alongLine κ (-w)) (1, 0) = (a', 0) := by
      refine ⟨gam κ ‖w‖ / a, ?_⟩
      have hpt : ((gam κ ‖w‖, gam κ ‖w‖ • w) : ℝ × E) = (gam κ ‖w‖ / a) • ((a, a • w) : ℝ × E) := by
        refine Prod.ext ?_ ?_
        · simp only [Prod.smul_fst, smul_eq_mul]
          field_simp
        · simp only [Prod.smul_snd, smul_smul]
          congr 1
          field_simp
      rw [LinearMap.comp_apply, alongLine_neg_one, hpt, map_smul, hca]
      simp
    obtain ⟨Q, hQ⟩ := hrest _ hd hd1
    have hcQ : c = turnOf Q ∘ₗ alongLine κ w := by
      calc c = c ∘ₗ (alongLine κ (-w) ∘ₗ alongLine κ w) := by
            rw [alongLine_neg_comp hw, LinearMap.comp_id]
        _ = (c ∘ₗ alongLine κ (-w)) ∘ₗ alongLine κ w := by rw [LinearMap.comp_assoc]
        _ = turnOf Q ∘ₗ alongLine κ w := by rw [hQ]
    refine ⟨w, hw, Q, hcQ, ?_⟩
    intro w' Q' hw' hc'
    have e1 : c (gam κ ‖w'‖, gam κ ‖w'‖ • w') = (1, 0) := by
      rw [hc', LinearMap.comp_apply, alongLine_gam_point hw', turnOf_one]
    have e2 : c (gam κ ‖w‖, gam κ ‖w‖ • w) = (1, 0) := by
      rw [hcQ, LinearMap.comp_apply, alongLine_gam_point hw, turnOf_one]
    have key : ∀ Z, alongLine κ (-w) (turnOf Q.symm (c Z)) = Z := by
      intro Z
      rw [hcQ, LinearMap.comp_apply]
      have h5 : turnOf Q.symm (turnOf Q (alongLine κ w Z)) = alongLine κ w Z := by
        simp [turnOf_apply]
      rw [h5, ← LinearMap.comp_apply (alongLine κ (-w)), alongLine_neg_comp hw,
        LinearMap.id_apply]
    have hinj : Function.Injective c := by
      intro X Y hXY
      rw [← key X, ← key Y, hXY]
    have hpt := hinj (e1.trans e2.symm)
    have hg : gam κ ‖w'‖ = gam κ ‖w‖ := congrArg Prod.fst hpt
    have hww : w' = w := by
      have h2 := congrArg Prod.snd hpt
      simp only at h2
      rw [hg] at h2
      exact smul_right_injective E (gam_pos hw).ne' h2
    subst hww
    exact ⟨rfl, cancel hw (hc'.symm.trans hcQ)⟩
  -- (ii)
  have hii : ∀ c ∈ 𝒞, (∀ X, formK κ (c X) = formK κ X) ∧ 0 < (c (1, 0)).1 := by
    intro c hc
    obtain ⟨w, hw, Q, hcQ, -⟩ := hi c hc
    refine ⟨fun X => ?_, ?_⟩
    · rw [hcQ, LinearMap.comp_apply, turnOf_formK, alongLine_formK hw]
    · rw [hcQ, LinearMap.comp_apply, alongLine_one, turnOf_apply]
      exact gam_pos hw
  -- (iv)
  have hiv : ∀ u₁ u₂ : E, κ * ‖u₁‖ ^ 2 < 1 → κ * ‖u₂‖ ^ 2 < 1 →
      κ * ‖addVel κ u₁ u₂‖ ^ 2 < 1 ∧
      ∃ Q : E ≃ₗᵢ[ℝ] E,
        alongLine κ u₂ ∘ₗ alongLine κ u₁ = turnOf Q ∘ₗ alongLine κ (addVel κ u₁ u₂) ∧
        (0 < κ → (Q = LinearIsometryEquiv.refl ℝ E ↔ ∃ r : ℝ, u₂ = r • u₁ ∨ u₁ = r • u₂)) := by
    intro u₁ u₂ h₁ h₂
    rcases hκ.eq_or_lt with h0 | hpos
    · subst h0
      refine ⟨by simp, LinearIsometryEquiv.refl ℝ E, ?_, fun h => absurd h (lt_irrefl 0)⟩
      rw [turnOf_refl, LinearMap.id_comp]
      refine LinearMap.ext fun X => ?_
      obtain ⟨t, x⟩ := X
      simp only [LinearMap.comp_apply, alongLine_apply, addVel, gam_zero_kappa]
      refine Prod.ext ?_ ?_
      · simp only
        ring
      · simp only
        module
    · have hp := one_add_pos hκ h₁ h₂
      have hs0 : 0 < gam κ ‖u₁‖ * gam κ ‖u₂‖ * (1 + κ * inner ℝ u₁ u₂) :=
        mul_pos (mul_pos (gam_pos h₁) (gam_pos h₂)) hp
      have hkeep : ∀ X, formK κ ((alongLine κ u₂ ∘ₗ alongLine κ u₁) X) = formK κ X := by
        intro X
        rw [LinearMap.comp_apply, alongLine_formK h₂, alongLine_formK h₁]
      obtain ⟨hlt, -, Q, hQ⟩ := polar_at hpos hkeep hs0 (comp_preimage hκ h₁ h₂)
      refine ⟨hlt, Q, hQ, fun _ => ⟨fun hQr => ?_, fun hdep => ?_⟩⟩
      · have hL : alongLine κ u₂ ∘ₗ alongLine κ u₁ = alongLine κ (addVel κ u₁ u₂) := by
          rw [hQ, hQr, turnOf_refl, LinearMap.id_comp]
        exact no_turn_dep hpos h₁ h₂ hL
      · have hL := dep_comp hκ h₁ h₂ hdep
        apply cancel hlt
        rw [← hQ, turnOf_refl, LinearMap.id_comp, hL]
  -- (v)
  have hv : 0 < κ → ∀ c : ℝ × E →ₗ[ℝ] ℝ × E,
      c ∈ 𝒞 ↔ ((∀ X, formK κ (c X) = formK κ X) ∧ 0 < (c (1, 0)).1) := by
    intro hpos c
    refine ⟨hii c, fun ⟨hk, ht⟩ => ?_⟩
    obtain ⟨w, hw, Q, hcQ⟩ := polar hpos hk ht
    rw [hcQ]
    exact hcomp _ (hiii w hw) _ (hturn Q)
  exact ⟨hi, hii, hiii, hiv, hv⟩

/-- The guard (a step, as SR-1's `headline_hypotheses_jointly_met`): the form keepers that keep
the direction of time meet every hypothesis of the theorem, for every `κ > 0`. Word for word. -/
theorem c4_hypotheses_jointly_met [FiniteDimensional ℝ E] (κ : ℝ) (hκ : 0 < κ) (e : E)
    (he : ‖e‖ = 1) :
    let 𝒞 : Set (ℝ × E →ₗ[ℝ] ℝ × E) :=
      {c | (∀ X, formK κ (c X) = formK κ X) ∧ 0 < (c (1, 0)).1}
    (∀ v : ℝ, κ * v ^ 2 < 1 → alongLine κ (v • e) ∈ 𝒞) ∧
    (∀ Q : E ≃ₗᵢ[ℝ] E, turnOf Q ∈ 𝒞) ∧
    (∀ c₁ ∈ 𝒞, ∀ c₂ ∈ 𝒞, c₂ ∘ₗ c₁ ∈ 𝒞) ∧
    (∀ c ∈ 𝒞, (∃ a : ℝ, c (1, 0) = (a, 0)) → ∃ Q : E ≃ₗᵢ[ℝ] E, c = turnOf Q) ∧
    (∀ c ∈ 𝒞, ∃ w : E, κ * ‖w‖ ^ 2 < 1 ∧ ∃ a : ℝ, 0 < a ∧ c (a, a • w) = (1, 0)) := by
  intro 𝒞
  have hline : ∀ u : E, κ * ‖u‖ ^ 2 < 1 → alongLine κ u ∈ 𝒞 := fun u hu =>
    ⟨alongLine_formK hu, by rw [alongLine_one]; exact gam_pos hu⟩
  refine ⟨fun v hv => hline _ ?_, fun Q => ⟨turnOf_formK κ Q, by rw [turnOf_one]; exact one_pos⟩,
    ?_, ?_, ?_⟩
  · rwa [norm_smul, he, mul_one, Real.norm_eq_abs, sq_abs]
  · rintro c₁ ⟨hk₁, ht₁⟩ c₂ ⟨hk₂, ht₂⟩
    refine ⟨fun X => by rw [LinearMap.comp_apply, hk₂, hk₁], ?_⟩
    obtain ⟨w, hw, Q, hcQ⟩ := polar hκ hk₂ ht₂
    have hF := hk₁ (1, 0)
    simp only [formK, norm_zero] at hF
    rw [LinearMap.comp_apply, hcQ, LinearMap.comp_apply, turnOf_apply, alongLine_apply]
    simp only
    apply mul_pos (gam_pos hw)
    have hτ : 0 < (c₁ (1, 0)).1 := ht₁
    generalize (c₁ (1, 0)).1 = τ at hF hτ ⊢
    generalize (c₁ (1, 0)).2 = z at hF ⊢
    have hcs := abs_real_inner_le_norm w z
    have h2 : (inner ℝ w z) ^ 2 ≤ (‖w‖ * ‖z‖) ^ 2 := by
      rw [← sq_abs]
      exact pow_le_pow_left₀ (abs_nonneg _) hcs 2
    have hz : 0 ≤ κ * ‖z‖ ^ 2 := mul_nonneg hκ.le (sq_nonneg _)
    have hw0 : 0 ≤ κ * ‖w‖ ^ 2 := mul_nonneg hκ.le (sq_nonneg _)
    have h4 : (κ * inner ℝ w z) ^ 2 ≤ (κ * ‖w‖ ^ 2) * (κ * ‖z‖ ^ 2) := by
      have e1 : (κ * inner ℝ w z) ^ 2 = κ ^ 2 * (inner ℝ w z) ^ 2 := by ring
      have e2 : (κ * ‖w‖ ^ 2) * (κ * ‖z‖ ^ 2) = κ ^ 2 * (‖w‖ * ‖z‖) ^ 2 := by ring
      rw [e1, e2]
      exact mul_le_mul_of_nonneg_left h2 (sq_nonneg κ)
    have h6 : (κ * ‖w‖ ^ 2) * (κ * ‖z‖ ^ 2) ≤ κ * ‖z‖ ^ 2 := by nlinarith
    have h5 : (κ * inner ℝ w z) ^ 2 < τ ^ 2 := by nlinarith
    nlinarith [sq_nonneg (κ * inner ℝ w z - τ)]
  · rintro c ⟨hk, ht⟩ ⟨a, ha⟩
    have hF := hk (1, 0)
    rw [ha] at hF ht
    simp only [formK, norm_zero] at hF ht
    have ha1 : a = 1 := by nlinarith
    rw [ha1] at ha
    exact fix_time hκ hk ha
  · rintro c ⟨hk, ht⟩
    obtain ⟨w, hw, Q, hcQ⟩ := polar hκ hk ht
    refine ⟨w, hw, gam κ ‖w‖, gam_pos hw, ?_⟩
    rw [hcQ, LinearMap.comp_apply, alongLine_gam_point hw, turnOf_one]

end General


section CheckerAdditions

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- The checker's addition (not a proposed freeze): `⇐` of the equivalence. If every member of
`𝒞` is a turn after a change along a line, then `hrest` and `hvel` hold. -/
theorem rest_vel_of_inside {κ : ℝ} (𝒞 : Set (ℝ × E →ₗ[ℝ] ℝ × E))
    (hin : ∀ c ∈ 𝒞, ∃ w : E, κ * ‖w‖ ^ 2 < 1 ∧ ∃ Q : E ≃ₗᵢ[ℝ] E,
      c = turnOf Q ∘ₗ alongLine κ w) :
    (∀ c ∈ 𝒞, (∃ a : ℝ, c (1, 0) = (a, 0)) → ∃ Q : E ≃ₗᵢ[ℝ] E, c = turnOf Q) ∧
    (∀ c ∈ 𝒞, ∃ w : E, κ * ‖w‖ ^ 2 < 1 ∧ ∃ a : ℝ, 0 < a ∧ c (a, a • w) = (1, 0)) := by
  constructor
  · rintro c hc ⟨a, ha⟩
    obtain ⟨w, hw, Q, rfl⟩ := hin c hc
    rw [LinearMap.comp_apply, alongLine_one, turnOf_apply] at ha
    have h2 := congrArg Prod.snd ha
    simp only [map_neg, map_smul, neg_eq_zero] at h2
    have hQw : Q w = 0 := (smul_eq_zero.mp h2).resolve_left (gam_pos hw).ne'
    have hw0 : w = 0 := Q.injective (hQw.trans (map_zero Q).symm)
    refine ⟨Q, ?_⟩
    rw [hw0, alongLine_zero, LinearMap.comp_id]
  · intro c hc
    obtain ⟨w, hw, Q, rfl⟩ := hin c hc
    exact ⟨w, hw, gam κ ‖w‖, gam_pos hw,
      by rw [LinearMap.comp_apply, alongLine_gam_point hw, turnOf_one]⟩

/-- The checker's addition: given `hSR1`, `hturn`, `hcomp`, the two hypotheses written by the
derivation in every direction (`hrest`, `hvel`) are together EQUIVALENT to the conclusion that every
change of frame is a turn after a change along a line. -/
theorem rest_vel_iff_inside [FiniteDimensional ℝ E] (κ : ℝ) (hκ : 0 ≤ κ)
    (𝒞 : Set (ℝ × E →ₗ[ℝ] ℝ × E)) (e : E) (he : ‖e‖ = 1)
    (hSR1 : ∀ v : ℝ, κ * v ^ 2 < 1 → alongLine κ (v • e) ∈ 𝒞)
    (hturn : ∀ Q : E ≃ₗᵢ[ℝ] E, turnOf Q ∈ 𝒞)
    (hcomp : ∀ c₁ ∈ 𝒞, ∀ c₂ ∈ 𝒞, c₂ ∘ₗ c₁ ∈ 𝒞) :
    ((∀ c ∈ 𝒞, (∃ a : ℝ, c (1, 0) = (a, 0)) → ∃ Q : E ≃ₗᵢ[ℝ] E, c = turnOf Q) ∧
      (∀ c ∈ 𝒞, ∃ w : E, κ * ‖w‖ ^ 2 < 1 ∧ ∃ a : ℝ, 0 < a ∧ c (a, a • w) = (1, 0))) ↔
    (∀ c ∈ 𝒞, ∃ w : E, κ * ‖w‖ ^ 2 < 1 ∧ ∃ Q : E ≃ₗᵢ[ℝ] E, c = turnOf Q ∘ₗ alongLine κ w) := by
  constructor
  · rintro ⟨hrest, hvel⟩ c hc
    obtain ⟨hi, -⟩ := change_of_frame_every_direction κ hκ 𝒞 e he hSR1 hturn hcomp hrest hvel
    obtain ⟨w, hw, Q, hcQ, -⟩ := hi c hc
    exact ⟨w, hw, Q, hcQ⟩
  · exact rest_vel_of_inside 𝒞

theorem turnOf_comp (Q Q' : E ≃ₗᵢ[ℝ] E) : turnOf Q ∘ₗ turnOf Q' = turnOf (Q'.trans Q) := by
  refine LinearMap.ext fun X => ?_
  simp [turnOf_apply]

/-- Two changes along lines: a change along one line and a turn (every `κ ≥ 0`). -/
theorem two_changes [FiniteDimensional ℝ E] {κ : ℝ} (hκ : 0 ≤ κ) {u₁ u₂ : E}
    (h₁ : κ * ‖u₁‖ ^ 2 < 1) (h₂ : κ * ‖u₂‖ ^ 2 < 1) :
    κ * ‖addVel κ u₁ u₂‖ ^ 2 < 1 ∧ ∃ Q : E ≃ₗᵢ[ℝ] E,
      alongLine κ u₂ ∘ₗ alongLine κ u₁ = turnOf Q ∘ₗ alongLine κ (addVel κ u₁ u₂) := by
  rcases hκ.eq_or_lt with h0 | hpos
  · subst h0
    refine ⟨by simp, LinearIsometryEquiv.refl ℝ E, ?_⟩
    rw [turnOf_refl, LinearMap.id_comp]
    refine LinearMap.ext fun X => ?_
    obtain ⟨t, x⟩ := X
    simp only [LinearMap.comp_apply, alongLine_apply, addVel, gam_zero_kappa]
    refine Prod.ext ?_ ?_
    · simp only
      ring
    · simp only
      module
  · have hp := one_add_pos hκ h₁ h₂
    have hs0 : 0 < gam κ ‖u₁‖ * gam κ ‖u₂‖ * (1 + κ * inner ℝ u₁ u₂) :=
      mul_pos (mul_pos (gam_pos h₁) (gam_pos h₂)) hp
    have hkeep : ∀ X, formK κ ((alongLine κ u₂ ∘ₗ alongLine κ u₁) X) = formK κ X := by
      intro X
      rw [LinearMap.comp_apply, alongLine_formK h₂, alongLine_formK h₁]
    obtain ⟨hlt, -, Q, hQ⟩ := polar_at hpos hkeep hs0 (comp_preimage hκ h₁ h₂)
    exact ⟨hlt, Q, hQ⟩

/-- The checker's addition: the guard for EVERY `κ ≥ 0` (`κ = 0` included), with `𝒞` the set of
turns after changes along lines. The proposed guard covers `κ > 0` only, and at `κ = 0` its set of
form keepers does not meet `hrest`. -/
theorem c4_hypotheses_met_every_kappa [FiniteDimensional ℝ E] (κ : ℝ) (hκ : 0 ≤ κ) (e : E)
    (he : ‖e‖ = 1) :
    let 𝒞 : Set (ℝ × E →ₗ[ℝ] ℝ × E) :=
      {c | ∃ w : E, κ * ‖w‖ ^ 2 < 1 ∧ ∃ Q : E ≃ₗᵢ[ℝ] E, c = turnOf Q ∘ₗ alongLine κ w}
    (∀ v : ℝ, κ * v ^ 2 < 1 → alongLine κ (v • e) ∈ 𝒞) ∧
    (∀ Q : E ≃ₗᵢ[ℝ] E, turnOf Q ∈ 𝒞) ∧
    (∀ c₁ ∈ 𝒞, ∀ c₂ ∈ 𝒞, c₂ ∘ₗ c₁ ∈ 𝒞) ∧
    (∀ c ∈ 𝒞, (∃ a : ℝ, c (1, 0) = (a, 0)) → ∃ Q : E ≃ₗᵢ[ℝ] E, c = turnOf Q) ∧
    (∀ c ∈ 𝒞, ∃ w : E, κ * ‖w‖ ^ 2 < 1 ∧ ∃ a : ℝ, 0 < a ∧ c (a, a • w) = (1, 0)) := by
  intro 𝒞
  obtain ⟨hrest, hvel⟩ := rest_vel_of_inside (κ := κ) 𝒞 (fun c hc => hc)
  refine ⟨fun v hv => ?_, fun Q => ?_, ?_, hrest, hvel⟩
  · refine ⟨v • e, ?_, LinearIsometryEquiv.refl ℝ E, ?_⟩
    · rwa [norm_smul, he, mul_one, Real.norm_eq_abs, sq_abs]
    · rw [turnOf_refl, LinearMap.id_comp]
  · exact ⟨0, by simp, Q, by rw [alongLine_zero, LinearMap.comp_id]⟩
  · rintro c₁ ⟨w₁, hw₁, Q₁, rfl⟩ c₂ ⟨w₂, hw₂, Q₂, rfl⟩
    have hw₂' : κ * ‖Q₁.symm w₂‖ ^ 2 < 1 := by rwa [LinearIsometryEquiv.norm_map]
    obtain ⟨hlt, Q', hQ'⟩ := two_changes hκ hw₁ hw₂'
    refine ⟨addVel κ w₁ (Q₁.symm w₂), hlt, Q'.trans (Q₁.trans Q₂), ?_⟩
    have hconj : alongLine κ w₂ ∘ₗ turnOf Q₁ = turnOf Q₁ ∘ₗ alongLine κ (Q₁.symm w₂) := by
      have h := turn_conj κ Q₁ (Q₁.symm w₂)
      rw [LinearIsometryEquiv.apply_symm_apply] at h
      rw [← h]
      refine LinearMap.ext fun X => ?_
      simp [turnOf_apply]
    calc (turnOf Q₂ ∘ₗ alongLine κ w₂) ∘ₗ (turnOf Q₁ ∘ₗ alongLine κ w₁)
        = turnOf Q₂ ∘ₗ ((alongLine κ w₂ ∘ₗ turnOf Q₁) ∘ₗ alongLine κ w₁) := by
          simp only [LinearMap.comp_assoc]
      _ = turnOf Q₂ ∘ₗ (turnOf Q₁ ∘ₗ (alongLine κ (Q₁.symm w₂) ∘ₗ alongLine κ w₁)) := by
          rw [hconj, LinearMap.comp_assoc]
      _ = turnOf Q₂ ∘ₗ (turnOf Q₁ ∘ₗ (turnOf Q' ∘ₗ alongLine κ (addVel κ w₁ (Q₁.symm w₂)))) := by
          rw [hQ']
      _ = turnOf (Q'.trans (Q₁.trans Q₂)) ∘ₗ alongLine κ (addVel κ w₁ (Q₁.symm w₂)) := by
          rw [← LinearMap.comp_assoc, ← LinearMap.comp_assoc, turnOf_comp, turnOf_comp]

end CheckerAdditions


section ThreeCoordinates

open scoped Matrix

noncomputable def toHerm (C : ℝ) (X : ℝ × EuclideanSpace ℝ (Fin 3)) :
    Matrix (Fin 2) (Fin 2) ℂ :=
  !![((C * X.1 + X.2 2 : ℝ) : ℂ), (X.2 0 : ℂ) - (X.2 1 : ℂ) * Complex.I;
     (X.2 0 : ℂ) + (X.2 1 : ℂ) * Complex.I, ((C * X.1 - X.2 2 : ℝ) : ℂ)]

def ActsAs (C : ℝ) (A : Matrix (Fin 2) (Fin 2) ℂ)
    (c : ℝ × EuclideanSpace ℝ (Fin 3) →ₗ[ℝ] ℝ × EuclideanSpace ℝ (Fin 3)) : Prop :=
  ∀ X, toHerm C (c X) = A * toHerm C X * Aᴴ

/-- The third conjunct of `change_of_frame_SL2C` (the actions compose as the matrices
multiply); the checker proved this conjunct only. -/
theorem actsAs_comp (C : ℝ) (A₁ A₂ : Matrix (Fin 2) (Fin 2) ℂ)
    (c₁ c₂ : ℝ × EuclideanSpace ℝ (Fin 3) →ₗ[ℝ] ℝ × EuclideanSpace ℝ (Fin 3)) :
    ActsAs C A₁ c₁ → ActsAs C A₂ c₂ → ActsAs C (A₂ * A₁) (c₂ ∘ₗ c₁) := by
  intro h₁ h₂ X
  rw [LinearMap.comp_apply, h₂, h₁, Matrix.conjTranspose_mul]
  simp only [Matrix.mul_assoc]

end ThreeCoordinates

#print axioms change_of_frame_every_direction
#print axioms addVel_line
#print axioms c4_hypotheses_jointly_met
#print axioms rest_vel_iff_inside
#print axioms c4_hypotheses_met_every_kappa
#print axioms actsAs_comp

end CheckC4
