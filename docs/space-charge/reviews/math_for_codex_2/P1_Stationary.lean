import Mathlib

/-!
# MATH-LIB-2, group P1: stationary points of a quadratic double integral on a rectangle

Scratch statements for freezing (every proof is `sorry`). Pure mathematics: the derivative along a
line of the double integral `(a/2) ∫∫ (p² − b q² − c r²)`; integration by parts on a rectangle; a
continuous function whose integrals against every product of smooth functions supported inside
the open rectangle vanish is zero there; the equation `y₁₁ = b y₂₂ − c y` at a stationary point;
separation of variables in that equation.
-/

open MeasureTheory Set Filter Topology
open scoped ContDiff

noncomputable section

namespace MathForCodex2

/-- P1.D. The quadratic double integral `(a/2) ∫_{t₀}^{t₁} ∫_{x₀}^{x₁} (p² − b q² − c r²)`, with a
weight `b` that depends on the first variable and a weight `c` that depends on both. -/
def quadIntegral (a : ℝ) (b : ℝ → ℝ) (c : ℝ → ℝ → ℝ) (t₀ t₁ x₀ x₁ : ℝ)
    (p q r : ℝ → ℝ → ℝ) : ℝ :=
  a / 2 * ∫ τ in t₀..t₁, ∫ ξ in x₀..x₁, (p τ ξ ^ 2 - b τ * q τ ξ ^ 2 - c τ ξ * r τ ξ ^ 2)

/-- P1.1. Along the line `ε ↦ (p + ε p', q + ε q', r + ε r')` of jointly continuous functions, the
quadratic double integral has derivative `a ∫∫ (p p' − b q q' − c r r')` at `ε = 0`. -/
theorem hasDerivAt_quadIntegral_line (a : ℝ) {b : ℝ → ℝ} {c : ℝ → ℝ → ℝ} (hb : Continuous b)
    (hc : Continuous (Function.uncurry c)) (t₀ t₁ x₀ x₁ : ℝ) {p q r p' q' r' : ℝ → ℝ → ℝ}
    (hp : Continuous (Function.uncurry p)) (hq : Continuous (Function.uncurry q))
    (hr : Continuous (Function.uncurry r)) (hp' : Continuous (Function.uncurry p'))
    (hq' : Continuous (Function.uncurry q')) (hr' : Continuous (Function.uncurry r')) :
    HasDerivAt
      (fun ε => quadIntegral a b c t₀ t₁ x₀ x₁ (fun τ ξ => p τ ξ + ε * p' τ ξ)
        (fun τ ξ => q τ ξ + ε * q' τ ξ) (fun τ ξ => r τ ξ + ε * r' τ ξ))
      (a * ∫ τ in t₀..t₁, ∫ ξ in x₀..x₁,
        (p τ ξ * p' τ ξ - b τ * (q τ ξ * q' τ ξ) - c τ ξ * (r τ ξ * r' τ ξ))) 0 := by
  sorry

/-- P1.2. Integration by parts on a rectangle. Let `y₁` have derivative `y₁₁` in the first
variable and `y₂` have derivative `y₂₂` in the second (`y`, `y₁`, `y₂` need not be related), and
let `d` have partial derivatives `d₁`, `d₂`; all jointly continuous. If `d` vanishes on the sides
`τ = t₀` and `τ = t₁`, and the products `y₂ d` agree on the sides `ξ = x₀` and `ξ = x₁`, then
`∫∫ (y₁ d₁ − b y₂ d₂ − c y d) = −∫∫ (y₁₁ − b y₂₂ + c y) d`. -/
theorem integral_pairing_eq_neg_integral {b : ℝ → ℝ} {c : ℝ → ℝ → ℝ} (hb : Continuous b)
    (hc : Continuous (Function.uncurry c)) {t₀ t₁ x₀ x₁ : ℝ}
    {y y₁ y₂ y₁₁ y₂₂ d d₁ d₂ : ℝ → ℝ → ℝ}
    (hy₁ : ∀ τ ξ, HasDerivAt (fun t => y₁ t ξ) (y₁₁ τ ξ) τ)
    (hy₂ : ∀ τ ξ, HasDerivAt (fun x => y₂ τ x) (y₂₂ τ ξ) ξ)
    (hd₁ : ∀ τ ξ, HasDerivAt (fun t => d t ξ) (d₁ τ ξ) τ)
    (hd₂ : ∀ τ ξ, HasDerivAt (fun x => d τ x) (d₂ τ ξ) ξ)
    (cy : Continuous (Function.uncurry y)) (cy₁ : Continuous (Function.uncurry y₁))
    (cy₂ : Continuous (Function.uncurry y₂)) (cy₁₁ : Continuous (Function.uncurry y₁₁))
    (cy₂₂ : Continuous (Function.uncurry y₂₂)) (cd : Continuous (Function.uncurry d))
    (cd₁ : Continuous (Function.uncurry d₁)) (cd₂ : Continuous (Function.uncurry d₂))
    (h₀ : ∀ ξ, d t₀ ξ = 0) (h₁ : ∀ ξ, d t₁ ξ = 0)
    (hside : ∀ τ, y₂ τ x₁ * d τ x₁ = y₂ τ x₀ * d τ x₀) :
    ∫ τ in t₀..t₁, ∫ ξ in x₀..x₁,
        (y₁ τ ξ * d₁ τ ξ - b τ * (y₂ τ ξ * d₂ τ ξ) - c τ ξ * (y τ ξ * d τ ξ)) =
      -∫ τ in t₀..t₁, ∫ ξ in x₀..x₁, (y₁₁ τ ξ - b τ * y₂₂ τ ξ + c τ ξ * y τ ξ) * d τ ξ := by
  sorry

/-- P1.3. A jointly continuous function whose integral over the rectangle against every product
`φ(τ) ψ(ξ)` of smooth functions, with closed supports inside the open sides, vanishes is zero at
every point of the open rectangle. -/
theorem eq_zero_of_integral_mul_prod_eq_zero {g : ℝ → ℝ → ℝ}
    (hg : Continuous (Function.uncurry g)) {t₀ t₁ x₀ x₁ : ℝ}
    (h : ∀ φ ψ : ℝ → ℝ, ContDiff ℝ ∞ φ → ContDiff ℝ ∞ ψ → tsupport φ ⊆ Ioo t₀ t₁ →
      tsupport ψ ⊆ Ioo x₀ x₁ → ∫ τ in t₀..t₁, ∫ ξ in x₀..x₁, g τ ξ * (φ τ * ψ ξ) = 0) :
    ∀ τ ∈ Ioo t₀ t₁, ∀ ξ ∈ Ioo x₀ x₁, g τ ξ = 0 := by
  sorry

/-- P1.4. The equation at a stationary point. Let `a ≠ 0`; let `y₁` have derivative `y₁₁` in the
first variable and `y₂` derivative `y₂₂` in the second, with `y`, `y₁`, `y₂`, `y₁₁`, `y₂₂` jointly
continuous. If, for every product `φ(τ) ψ(ξ)` of smooth functions with closed supports inside
the open sides, the quadratic double integral along `ε ↦ (y₁ + ε φ′ψ, y₂ + ε φψ′, y + ε φψ)` has
derivative zero at `ε = 0`, then `y₁₁ = b y₂₂ − c y` at every point of the open rectangle. -/
theorem eq_of_hasDerivAt_quadIntegral_eq_zero {a : ℝ} (ha : a ≠ 0) {b : ℝ → ℝ}
    {c : ℝ → ℝ → ℝ} (hb : Continuous b) (hc : Continuous (Function.uncurry c))
    {t₀ t₁ x₀ x₁ : ℝ} {y y₁ y₂ y₁₁ y₂₂ : ℝ → ℝ → ℝ}
    (hy₁ : ∀ τ ξ, HasDerivAt (fun t => y₁ t ξ) (y₁₁ τ ξ) τ)
    (hy₂ : ∀ τ ξ, HasDerivAt (fun x => y₂ τ x) (y₂₂ τ ξ) ξ)
    (cy : Continuous (Function.uncurry y)) (cy₁ : Continuous (Function.uncurry y₁))
    (cy₂ : Continuous (Function.uncurry y₂)) (cy₁₁ : Continuous (Function.uncurry y₁₁))
    (cy₂₂ : Continuous (Function.uncurry y₂₂))
    (hstat : ∀ φ ψ : ℝ → ℝ, ContDiff ℝ ∞ φ → ContDiff ℝ ∞ ψ → tsupport φ ⊆ Ioo t₀ t₁ →
      tsupport ψ ⊆ Ioo x₀ x₁ →
      HasDerivAt (fun ε => quadIntegral a b c t₀ t₁ x₀ x₁
        (fun τ ξ => y₁ τ ξ + ε * (deriv φ τ * ψ ξ))
        (fun τ ξ => y₂ τ ξ + ε * (φ τ * deriv ψ ξ))
        (fun τ ξ => y τ ξ + ε * (φ τ * ψ ξ))) 0 0) :
    ∀ τ ∈ Ioo t₀ t₁, ∀ ξ ∈ Ioo x₀ x₁, y₁₁ τ ξ = b τ * y₂₂ τ ξ - c τ ξ * y τ ξ := by
  sorry

/-- P1.5. Separation of variables. Let `f` be nonzero at a point of `J`, and `X` nonzero at a point
of `I` where `b` is nonzero. Then `f(ξ) X₂(τ) = b(τ) f₂(ξ) X(τ) − c(τ) f(ξ) X(τ)` for all `τ ∈ I` and
`ξ ∈ J` exactly when, for one number `lam`, `f₂ = −lam f` on `J` and `X₂ = −(b lam + c) X` on `I`. -/
theorem separated_iff {I J : Set ℝ} {b c f f₂ X X₂ : ℝ → ℝ}
    (hf : ∃ ξ₀ ∈ J, f ξ₀ ≠ 0) (hX : ∃ τ₀ ∈ I, X τ₀ ≠ 0 ∧ b τ₀ ≠ 0) :
    (∀ τ ∈ I, ∀ ξ ∈ J, f ξ * X₂ τ = b τ * (f₂ ξ * X τ) - c τ * (f ξ * X τ)) ↔
      ∃ lam : ℝ, (∀ ξ ∈ J, f₂ ξ = -lam * f ξ) ∧ ∀ τ ∈ I, X₂ τ = -(b τ * lam + c τ) * X τ := by
  sorry

end MathForCodex2
