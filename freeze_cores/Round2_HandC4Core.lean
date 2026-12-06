import Mathlib

/-!
# FREEZE-PREP-2: the statements DERIVE-HAND-C4 proposes for the freeze (scratch; statements only)

Proposed by FREEZE-PREP-2, Sunday 6 December 2026, for the project manager's decision (step T3).
Each statement is written exactly as the corrected derivation
`docs\attr-handedness\derive\DERIVE-HAND-C4.md` (section 8, after FIX-DERIVE-HAND-C4) and its
check `docs\attr-handedness\reviews\CHECK-DERIVE-HAND-C4.md` give it; every proof is `sorry`.
Mathlib only: `gam` is copied byte for byte from the gemini root
(`Proofs\SR\FromConservation.lean` line 110), and the four definitions from the check's
`C4Proofs.lean` (= the derivation's section 8). Compiled with `lake env lean` (no build).

* C4 `change_of_frame_every_direction`, with (iv) as it should freeze (correction 10): (2.3), the
  plane and det Q = 1 inside the existential over Q. NOT proved in this form; the form without
  correction 10's three conjuncts is proved (`CheckC4.change_of_frame_every_direction`). The angle
  (2.4) is a stated obligation in words (no Lean text on file): not written here.
* `addVel_line`: the card's test, an instance of (iv) on one line (proved).
* The guard `c4_hypotheses_met_every_kappa` (correction 11; proved), and the first guard
  `c4_hypotheses_jointly_met` (κ > 0; proved; the controller's choice).

`hrest` (A-1e) and `hvel` (L-1e) are UNTRACED readings of the anchor's words, which carry the
converse (given `hSR1`, `hturn`, `hcomp`, equivalent to (i)'s existence part: `rest_vel_iff_inside`).
-/

set_option linter.unusedVariables false

namespace Round2HandC4

/-- The factor of the change of frame with the constant `κ`: `1/√(1 − κ w²)`. Copied byte for
byte from `Proofs.SR.FromConservation.gam` (gemini, `Proofs\SR\FromConservation.lean` line 110). -/
noncomputable def gam (κ w : ℝ) : ℝ := 1 / Real.sqrt (1 - κ * w ^ 2)

section General

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- The form `t² − κ|x|²` of the readings `(t, x)` of a step at one event. A definition. -/
noncomputable def formK (κ : ℝ) (X : ℝ × E) : ℝ := X.1 ^ 2 - κ * ‖X.2‖ ^ 2

/-- The change along the line of `u`. A definition (copied from `C4Proofs.lean`). -/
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

/-- A turn of the axes, with or without a reversal: `(t, x) ↦ (t, Q x)`. A definition. -/
noncomputable def turnOf (Q : E ≃ₗᵢ[ℝ] E) : ℝ × E →ₗ[ℝ] ℝ × E :=
  LinearMap.prodMap LinearMap.id Q.toLinearIsometry.toLinearMap

/-- The composition of velocities in every direction. A definition. -/
noncomputable def addVel (κ : ℝ) (u₁ u₂ : E) : E :=
  (1 + κ * inner ℝ u₁ u₂)⁻¹ • (u₁ + (gam κ ‖u₁‖)⁻¹ • u₂ +
    (κ * gam κ ‖u₁‖ / (1 + gam κ ‖u₁‖) * inner ℝ u₁ u₂) • u₁)

/-- **C4** (DERIVE-HAND-C4 section 8, with (iv) as correction 10 freezes it). For every finite
number of distance coordinates and every κ ≥ 0: (i) every change is one change along one line
followed by a turn, both unique; (ii) every change keeps t² − κ|x|² and the direction of time;
(iii) the change along every line is a change of frame; (iv) two changes along any two lines are
the change along the composed velocity, below the ceiling, with γ(w) = γ₁γ₂(1 + κu₁·u₂), followed
by a turn Q that is the identity off the plane of u₁ and u₂ and has determinant one, and for κ > 0
Q is the identity exactly when the two lines agree; (v) for κ > 0 the changes are exactly the
linear maps that keep t² − κ|x|² and the direction of time. -/
theorem change_of_frame_every_direction [FiniteDimensional ℝ E] (κ : ℝ) (hκ : 0 ≤ κ)
    (𝒞 : Set (ℝ × E →ₗ[ℝ] ℝ × E)) (e : E) (he : ‖e‖ = 1)
    (hSR1 : ∀ v : ℝ, κ * v ^ 2 < 1 → alongLine κ (v • e) ∈ 𝒞)
    (hturn : ∀ Q : E ≃ₗᵢ[ℝ] E, turnOf Q ∈ 𝒞)
    (hcomp : ∀ c₁ ∈ 𝒞, ∀ c₂ ∈ 𝒞, c₂ ∘ₗ c₁ ∈ 𝒞)
    (hrest : ∀ c ∈ 𝒞, (∃ a : ℝ, c (1, 0) = (a, 0)) → ∃ Q : E ≃ₗᵢ[ℝ] E, c = turnOf Q)
    (hvel : ∀ c ∈ 𝒞, ∃ w : E, κ * ‖w‖ ^ 2 < 1 ∧ ∃ a : ℝ, 0 < a ∧ c (a, a • w) = (1, 0)) :
    (∀ c ∈ 𝒞, ∃ w : E, κ * ‖w‖ ^ 2 < 1 ∧ ∃ Q : E ≃ₗᵢ[ℝ] E,
        c = turnOf Q ∘ₗ alongLine κ w ∧
        ∀ (w' : E) (Q' : E ≃ₗᵢ[ℝ] E), κ * ‖w'‖ ^ 2 < 1 → c = turnOf Q' ∘ₗ alongLine κ w' →
          w' = w ∧ Q' = Q) ∧
    (∀ c ∈ 𝒞, (∀ X, formK κ (c X) = formK κ X) ∧ 0 < (c (1, 0)).1) ∧
    (∀ u : E, κ * ‖u‖ ^ 2 < 1 → alongLine κ u ∈ 𝒞) ∧
    (∀ u₁ u₂ : E, κ * ‖u₁‖ ^ 2 < 1 → κ * ‖u₂‖ ^ 2 < 1 →
      κ * ‖addVel κ u₁ u₂‖ ^ 2 < 1 ∧
      ∃ Q : E ≃ₗᵢ[ℝ] E,
        alongLine κ u₂ ∘ₗ alongLine κ u₁ = turnOf Q ∘ₗ alongLine κ (addVel κ u₁ u₂) ∧
        gam κ ‖addVel κ u₁ u₂‖ = gam κ ‖u₁‖ * gam κ ‖u₂‖ * (1 + κ * inner ℝ u₁ u₂) ∧
        (∀ z, inner ℝ u₁ z = 0 → inner ℝ u₂ z = 0 → Q z = z) ∧
        LinearMap.det Q.toLinearMap = 1 ∧
        (0 < κ → (Q = LinearIsometryEquiv.refl ℝ E ↔ ∃ r : ℝ, u₂ = r • u₁ ∨ u₁ = r • u₂))) ∧
    (0 < κ → ∀ c : ℝ × E →ₗ[ℝ] ℝ × E,
      c ∈ 𝒞 ↔ ((∀ X, formK κ (c X) = formK κ X) ∧ 0 < (c (1, 0)).1)) := by
  sorry

/-- The card's test, an instance of C4 (iv) on one line (no turn). (Proved as worded:
`CheckC4.addVel_line`, `C4Proofs.lean`.) -/
theorem addVel_line (κ : ℝ) (hκ : 0 ≤ κ) (e : E) (he : ‖e‖ = 1) (v₁ v₂ : ℝ)
    (h₁ : κ * v₁ ^ 2 < 1) (h₂ : κ * v₂ ^ 2 < 1) :
    addVel κ (v₁ • e) (v₂ • e) = ((v₁ + v₂) / (1 + κ * v₁ * v₂)) • e ∧
      alongLine κ (v₂ • e) ∘ₗ alongLine κ (v₁ • e) =
        alongLine κ (((v₁ + v₂) / (1 + κ * v₁ * v₂)) • e) := by
  sorry

/-- The guard for every κ ≥ 0 (correction 11): the turns after changes along lines meet all five
hypotheses at once. (Proved: `CheckC4.c4_hypotheses_met_every_kappa`, `C4Proofs.lean`.) -/
theorem c4_hypotheses_met_every_kappa [FiniteDimensional ℝ E] (κ : ℝ) (hκ : 0 ≤ κ) (e : E)
    (he : ‖e‖ = 1) :
    let 𝒞 : Set (ℝ × E →ₗ[ℝ] ℝ × E) :=
      {c | ∃ w : E, κ * ‖w‖ ^ 2 < 1 ∧ ∃ Q : E ≃ₗᵢ[ℝ] E, c = turnOf Q ∘ₗ alongLine κ w}
    (∀ v : ℝ, κ * v ^ 2 < 1 → alongLine κ (v • e) ∈ 𝒞) ∧
    (∀ Q : E ≃ₗᵢ[ℝ] E, turnOf Q ∈ 𝒞) ∧
    (∀ c₁ ∈ 𝒞, ∀ c₂ ∈ 𝒞, c₂ ∘ₗ c₁ ∈ 𝒞) ∧
    (∀ c ∈ 𝒞, (∃ a : ℝ, c (1, 0) = (a, 0)) → ∃ Q : E ≃ₗᵢ[ℝ] E, c = turnOf Q) ∧
    (∀ c ∈ 𝒞, ∃ w : E, κ * ‖w‖ ^ 2 < 1 ∧ ∃ a : ℝ, 0 < a ∧ c (a, a • w) = (1, 0)) := by
  sorry

/-- The first guard, κ > 0 only (the form keepers): the controller's choice beside the guard
above (DERIVE-HAND-C4 section 8, "Guard"). (Proved: `CheckC4.c4_hypotheses_jointly_met`.) -/
theorem c4_hypotheses_jointly_met [FiniteDimensional ℝ E] (κ : ℝ) (hκ : 0 < κ) (e : E)
    (he : ‖e‖ = 1) :
    let 𝒞 : Set (ℝ × E →ₗ[ℝ] ℝ × E) :=
      {c | (∀ X, formK κ (c X) = formK κ X) ∧ 0 < (c (1, 0)).1}
    (∀ v : ℝ, κ * v ^ 2 < 1 → alongLine κ (v • e) ∈ 𝒞) ∧
    (∀ Q : E ≃ₗᵢ[ℝ] E, turnOf Q ∈ 𝒞) ∧
    (∀ c₁ ∈ 𝒞, ∀ c₂ ∈ 𝒞, c₂ ∘ₗ c₁ ∈ 𝒞) ∧
    (∀ c ∈ 𝒞, (∃ a : ℝ, c (1, 0) = (a, 0)) → ∃ Q : E ≃ₗᵢ[ℝ] E, c = turnOf Q) ∧
    (∀ c ∈ 𝒞, ∃ w : E, κ * ‖w‖ ^ 2 < 1 ∧ ∃ a : ℝ, 0 < a ∧ c (a, a • w) = (1, 0)) := by
  sorry

end General

end Round2HandC4
