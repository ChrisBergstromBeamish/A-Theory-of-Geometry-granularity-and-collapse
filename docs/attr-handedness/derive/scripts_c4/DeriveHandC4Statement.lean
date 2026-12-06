import Mathlib
import Proofs.SR.FromConservation

/-!
# Scratch: the statements of HAND C4 `change_of_frame_every_direction`, proposed for the freeze

DERIVE-HAND-C4 (6 December 2026). This file checks only that the proposed statements
elaborate against gemini's modules. Every theorem's proof is `sorry`: nothing here is proved,
and nothing here is a Lean result. It is not in any Lean root and is never built. The four
definitions are complete (`alongLine`'s linearity is proved).
-/

namespace DeriveHandC4

open Proofs.SR.FromConservation

section General

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- The form `t² − κ|x|²` of the readings `(t, x)` of a step at one event. A definition. -/
noncomputable def formK (κ : ℝ) (X : ℝ × E) : ℝ := X.1 ^ 2 - κ * ‖X.2‖ ^ 2

/-- The change along the line of `u` (SR-1's (2.9) with (2.10), turned onto the line of `u`):
`t′ = γ(t − κ u·x)`, `x′ = x + (κγ²/(1 + γ))(u·x) u − γ t u`, `γ = gam κ |u|`. A definition. -/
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

/-- The composition of velocities in every direction: the velocity the first frame reads for
the frame reached by the change along `u₁` and then the change along `u₂` (read by the middle
frame): `w = [u₁ + u₂/γ₁ + (κγ₁/(1 + γ₁))(u₁·u₂) u₁]/(1 + κ u₁·u₂)`. A definition. -/
noncomputable def addVel (κ : ℝ) (u₁ u₂ : E) : E :=
  (1 + κ * inner ℝ u₁ u₂)⁻¹ • (u₁ + (gam κ ‖u₁‖)⁻¹ • u₂ +
    (κ * gam κ ‖u₁‖ / (1 + gam κ ‖u₁‖) * inner ℝ u₁ u₂) • u₁)

/-- **HAND C4 `change_of_frame_every_direction`** (statement proposed for the freeze).
For every finite number of distance coordinates (`E`), every `κ ≥ 0`, and every set `𝒞` of
linear maps of the readings of a step at one event (the changes between the frames there).
Hypotheses, each with the label of DERIVE-HAND-C4 section 2: `hSR1` SR-1's change along one line
((2.9) with (2.10): FOLLOWS in SR-1; its joins prose, D-L1); `hturn` L-4 (S-I, with E-R);
`hcomp` L-3 (A-2) with the composition of maps; `hrest` and `hvel` A-1 and L-1 in every direction
(the anchor's words, written as mathematics in DERIVE-HAND-C4: UNTRACED as a writing). -/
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
  sorry

/-- The card's test, an instance of (iv) on one line: the composed velocity is SR-L7's
`(v₁ + v₂)/(1 + κ v₁ v₂)`, and the turn is the identity. -/
theorem addVel_line (κ : ℝ) (hκ : 0 ≤ κ) (e : E) (he : ‖e‖ = 1) (v₁ v₂ : ℝ)
    (h₁ : κ * v₁ ^ 2 < 1) (h₂ : κ * v₂ ^ 2 < 1) :
    addVel κ (v₁ • e) (v₂ • e) = ((v₁ + v₂) / (1 + κ * v₁ * v₂)) • e ∧
      alongLine κ (v₂ • e) ∘ₗ alongLine κ (v₁ • e) =
        alongLine κ (((v₁ + v₂) / (1 + κ * v₁ * v₂)) • e) := by
  sorry

/-- The guard (a step, as SR-1's `headline_hypotheses_jointly_met`): the form keepers that keep
the direction of time meet every hypothesis of the theorem, for every `κ > 0`. -/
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

section ThreeCoordinates

open scoped Matrix

/-- The readings as a Hermitian matrix, `X = C t · 1 + x·σ`. A definition. -/
noncomputable def toHerm (C : ℝ) (X : ℝ × EuclideanSpace ℝ (Fin 3)) :
    Matrix (Fin 2) (Fin 2) ℂ :=
  !![((C * X.1 + X.2 2 : ℝ) : ℂ), (X.2 0 : ℂ) - (X.2 1 : ℂ) * Complex.I;
     (X.2 0 : ℂ) + (X.2 1 : ℂ) * Complex.I, ((C * X.1 - X.2 2 : ℝ) : ℂ)]

/-- `A` acts as the change `c`: `X ↦ A X A†` on the readings. A definition. -/
def ActsAs (C : ℝ) (A : Matrix (Fin 2) (Fin 2) ℂ)
    (c : ℝ × EuclideanSpace ℝ (Fin 3) →ₗ[ℝ] ℝ × EuclideanSpace ℝ (Fin 3)) : Prop :=
  ∀ X, toHerm C (c X) = A * toHerm C X * Aᴴ

/-- **HAND C4, the two-by-two form** (statement proposed for the freeze; the allowed specific
case of one time coordinate and three distance coordinates, `κ = 1/C²`). Every change of frame
with determinant one acts on `X = Ct·1 + x·σ` as `X ↦ A X A†` for an `A ∈ SL(2,ℂ)`, unique up to
sign; every `A ∈ SL(2,ℂ)` acts so as a change of frame with determinant one; and the actions
compose as the matrices multiply. Hypotheses as `change_of_frame_every_direction`. -/
theorem change_of_frame_SL2C (C : ℝ) (hC : 0 < C)
    (𝒞 : Set (ℝ × EuclideanSpace ℝ (Fin 3) →ₗ[ℝ] ℝ × EuclideanSpace ℝ (Fin 3)))
    (e : EuclideanSpace ℝ (Fin 3)) (he : ‖e‖ = 1)
    (hSR1 : ∀ v : ℝ, 1 / C ^ 2 * v ^ 2 < 1 → alongLine (1 / C ^ 2) (v • e) ∈ 𝒞)
    (hturn : ∀ Q : EuclideanSpace ℝ (Fin 3) ≃ₗᵢ[ℝ] EuclideanSpace ℝ (Fin 3), turnOf Q ∈ 𝒞)
    (hcomp : ∀ c₁ ∈ 𝒞, ∀ c₂ ∈ 𝒞, c₂ ∘ₗ c₁ ∈ 𝒞)
    (hrest : ∀ c ∈ 𝒞, (∃ a : ℝ, c (1, 0) = (a, 0)) →
      ∃ Q : EuclideanSpace ℝ (Fin 3) ≃ₗᵢ[ℝ] EuclideanSpace ℝ (Fin 3), c = turnOf Q)
    (hvel : ∀ c ∈ 𝒞, ∃ w : EuclideanSpace ℝ (Fin 3), 1 / C ^ 2 * ‖w‖ ^ 2 < 1 ∧
      ∃ a : ℝ, 0 < a ∧ c (a, a • w) = (1, 0)) :
    (∀ c ∈ 𝒞, LinearMap.det c = 1 → ∃ A : Matrix.SpecialLinearGroup (Fin 2) ℂ,
        ActsAs C A c ∧
        ∀ A' : Matrix.SpecialLinearGroup (Fin 2) ℂ, ActsAs C A' c → A' = A ∨ A' = -A) ∧
    (∀ A : Matrix.SpecialLinearGroup (Fin 2) ℂ, ∃ c ∈ 𝒞, LinearMap.det c = 1 ∧ ActsAs C A c) ∧
    (∀ (A₁ A₂ : Matrix (Fin 2) (Fin 2) ℂ) (c₁ c₂ : ℝ × EuclideanSpace ℝ (Fin 3) →ₗ[ℝ]
        ℝ × EuclideanSpace ℝ (Fin 3)),
      ActsAs C A₁ c₁ → ActsAs C A₂ c₂ → ActsAs C (A₂ * A₁) (c₂ ∘ₗ c₁)) := by
  sorry

end ThreeCoordinates

end DeriveHandC4
