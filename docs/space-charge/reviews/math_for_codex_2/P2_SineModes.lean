import Mathlib

/-!
# MATH-LIB-2, group P2: sine coefficients on an interval, the space `H¹₀(0, L)`, weak solutions

Scratch statements for freezing (every proof is `sorry`). Pure mathematics: the sine and cosine
coefficients of a function on `[0, L]`; Parseval's identity for both systems on square-integrable
functions, in polarized form; the coefficients of a derivative; the identity
`∫ y′ z′ = Σ (L/2)(nπ/L)² bₙ(y) bₙ(z)` on `H¹₀(0, L)`; Riesz–Fischer for `L²` and for `H¹₀`;
uniqueness; and the equivalence between weak solutions of `∂²y/∂τ² = b ∂²y/∂x² − c y` with zero end
values and the second-order linear equations of its sine coefficients.
-/

open MeasureTheory Set Filter Topology Real

noncomputable section

namespace MathForCodex2

/-- P2.D1. The `n`-th sine coefficient of `f` on `[0, L]`, `bₙ(f) = (2/L) ∫₀ᴸ f(x) sin(nπx/L) dx`. -/
def sineCoeff (L : ℝ) (f : ℝ → ℝ) (n : ℕ+) : ℝ :=
  2 / L * ∫ x in (0:ℝ)..L, f x * Real.sin ((n : ℝ) * π / L * x)

/-- P2.D2. The `n`-th cosine coefficient of `g` on `[0, L]`, `aₙ(g) = (2/L) ∫₀ᴸ g(x) cos(nπx/L) dx`
(`n ≥ 1`; the mean of `g` enters P2.4 separately). -/
def cosineCoeff (L : ℝ) (g : ℝ → ℝ) (n : ℕ+) : ℝ :=
  2 / L * ∫ x in (0:ℝ)..L, g x * Real.cos ((n : ℝ) * π / L * x)

/-- P2.D3. `u` lies in `H¹₀(0, L)`: absolutely continuous on `[0, L]`, with square-integrable
derivative, and zero at both ends. -/
def MemH10 (L : ℝ) (u : ℝ → ℝ) : Prop :=
  AbsolutelyContinuousOnInterval u 0 L ∧ MemLp (deriv u) 2 (volume.restrict (Ioc 0 L)) ∧
    u 0 = 0 ∧ u L = 0

/-- P2.D4. The path `τ ↦ (y τ, z τ)` is a weak solution of `∂y/∂τ = z`, `∂z/∂τ = b ∂²y/∂x² − c y`
on `[0, L]` with zero end values: tested against every twice continuously differentiable `φ` with
`φ(0) = φ(L) = 0`, at every `τ`. -/
def IsWeakSol (L b c : ℝ) (y z : ℝ → ℝ → ℝ) : Prop :=
  ∀ φ : ℝ → ℝ, ContDiff ℝ 2 φ → φ 0 = 0 → φ L = 0 → ∀ τ : ℝ,
    HasDerivAt (fun t => ∫ x in (0:ℝ)..L, y t x * φ x) (∫ x in (0:ℝ)..L, z τ x * φ x) τ ∧
    HasDerivAt (fun t => ∫ x in (0:ℝ)..L, z t x * φ x)
      (∫ x in (0:ℝ)..L, y τ x * (b * deriv (deriv φ) x - c * φ x)) τ

/-- P2.0. A function in `H¹₀(0, L)` is square integrable on `(0, L]`. -/
theorem MemH10.memLp {L : ℝ} {u : ℝ → ℝ} (hu : MemH10 L u) :
    MemLp u 2 (volume.restrict (Ioc 0 L)) := by
  sorry

/-- P2.1. Parseval's identity for the sine system, polarized: for `f`, `h` square integrable on
`(0, L]`, `∫₀ᴸ f h = Σ_{n ≥ 1} (L/2) bₙ(f) bₙ(h)`. -/
theorem hasSum_sineCoeff_mul {L : ℝ} (hL : 0 < L) {f h : ℝ → ℝ}
    (hf : MemLp f 2 (volume.restrict (Ioc 0 L))) (hh : MemLp h 2 (volume.restrict (Ioc 0 L))) :
    HasSum (fun n : ℕ+ => L / 2 * (sineCoeff L f n * sineCoeff L h n))
      (∫ x in (0:ℝ)..L, f x * h x) := by
  sorry

/-- P2.2. For `u` absolutely continuous on `[0, L]` and zero at both ends, the cosine coefficients
of its derivative are `nπ/L` times its sine coefficients. -/
theorem cosineCoeff_deriv {L : ℝ} {u : ℝ → ℝ} (hu : AbsolutelyContinuousOnInterval u 0 L)
    (h₀ : u 0 = 0) (h₁ : u L = 0) (n : ℕ+) :
    cosineCoeff L (deriv u) n = (n : ℝ) * π / L * sineCoeff L u n := by
  sorry

/-- P2.3. For `g` absolutely continuous on `[0, L]`, the sine coefficients of its derivative are
`−nπ/L` times its cosine coefficients (no condition at the ends). -/
theorem sineCoeff_deriv {L : ℝ} {g : ℝ → ℝ} (hg : AbsolutelyContinuousOnInterval g 0 L)
    (n : ℕ+) : sineCoeff L (deriv g) n = -((n : ℝ) * π / L * cosineCoeff L g n) := by
  sorry

/-- P2.4. Parseval's identity for the cosine system, polarized: for `g`, `h` square integrable on
`(0, L]`, `∫₀ᴸ g h − (1/L)(∫₀ᴸ g)(∫₀ᴸ h) = Σ_{n ≥ 1} (L/2) aₙ(g) aₙ(h)`. -/
theorem hasSum_cosineCoeff_mul {L : ℝ} (hL : 0 < L) {g h : ℝ → ℝ}
    (hg : MemLp g 2 (volume.restrict (Ioc 0 L))) (hh : MemLp h 2 (volume.restrict (Ioc 0 L))) :
    HasSum (fun n : ℕ+ => L / 2 * (cosineCoeff L g n * cosineCoeff L h n))
      ((∫ x in (0:ℝ)..L, g x * h x) - (∫ x in (0:ℝ)..L, g x) * (∫ x in (0:ℝ)..L, h x) / L) := by
  sorry

/-- P2.5. For `y`, `z` in `H¹₀(0, L)`: `∫₀ᴸ y′ z′ = Σ_{n ≥ 1} (L/2) (nπ/L)² bₙ(y) bₙ(z)`. -/
theorem hasSum_sineCoeff_mul_deriv {L : ℝ} (hL : 0 < L) {y z : ℝ → ℝ} (hy : MemH10 L y)
    (hz : MemH10 L z) :
    HasSum (fun n : ℕ+ => L / 2 * (((n : ℝ) * π / L) ^ 2 * (sineCoeff L y n * sineCoeff L z n)))
      (∫ x in (0:ℝ)..L, deriv y x * deriv z x) := by
  sorry

/-- P2.6. Riesz–Fischer for the sine system: every square-summable sequence is the sequence of sine
coefficients of a function square integrable on `(0, L]`. -/
theorem exists_sineCoeff_eq {L : ℝ} (hL : 0 < L) {B : ℕ+ → ℝ}
    (hB : Summable fun n => B n ^ 2) :
    ∃ f : ℝ → ℝ, MemLp f 2 (volume.restrict (Ioc 0 L)) ∧ ∀ n, sineCoeff L f n = B n := by
  sorry

/-- P2.7. Riesz–Fischer for `H¹₀(0, L)`: every sequence with `Σ (nπ/L)² Bₙ²` finite is the sequence
of sine coefficients of a function in `H¹₀(0, L)`. -/
theorem exists_memH10_sineCoeff_eq {L : ℝ} (hL : 0 < L) {B : ℕ+ → ℝ}
    (hB : Summable fun n : ℕ+ => ((n : ℝ) * π / L) ^ 2 * B n ^ 2) :
    ∃ u : ℝ → ℝ, MemH10 L u ∧ ∀ n, sineCoeff L u n = B n := by
  sorry

/-- P2.8. Two functions square integrable on `(0, L]` with the same sine coefficients are equal
almost everywhere on `(0, L]`. -/
theorem ae_eq_of_sineCoeff_eq {L : ℝ} (hL : 0 < L) {f h : ℝ → ℝ}
    (hf : MemLp f 2 (volume.restrict (Ioc 0 L))) (hh : MemLp h 2 (volume.restrict (Ioc 0 L)))
    (heq : ∀ n, sineCoeff L f n = sineCoeff L h n) : f =ᵐ[volume.restrict (Ioc 0 L)] h := by
  sorry

/-- P2.9. Two functions in `H¹₀(0, L)` with the same sine coefficients are equal at every point of
`[0, L]`. -/
theorem eqOn_of_memH10_sineCoeff_eq {L : ℝ} (hL : 0 < L) {y z : ℝ → ℝ} (hy : MemH10 L y)
    (hz : MemH10 L z) (heq : ∀ n, sineCoeff L y n = sineCoeff L z n) : EqOn y z (Icc 0 L) := by
  sorry

/-- P2.10. The sine coefficients of a weak solution solve the linear equations
`bₙ(y)′ = bₙ(z)` and `bₙ(z)′ = −(b (nπ/L)² + c) bₙ(y)`, for every `n` and at every `τ`. -/
theorem hasDerivAt_sineCoeff_of_isWeakSol {L b c : ℝ} {y z : ℝ → ℝ → ℝ}
    (h : IsWeakSol L b c y z) (n : ℕ+) (τ : ℝ) :
    HasDerivAt (fun t => sineCoeff L (y t) n) (sineCoeff L (z τ) n) τ ∧
      HasDerivAt (fun t => sineCoeff L (z t) n)
        (-(b * ((n : ℝ) * π / L) ^ 2 + c) * sineCoeff L (y τ) n) τ := by
  sorry

/-- P2.11. Conversely, a path of square-integrable functions whose square integrals are bounded
near every `τ`, and whose sine coefficients solve the linear equations of P2.10, is a weak solution. -/
theorem isWeakSol_of_hasDerivAt_sineCoeff {L b c : ℝ} (hL : 0 < L) {y z : ℝ → ℝ → ℝ}
    (hy : ∀ τ, MemLp (y τ) 2 (volume.restrict (Ioc 0 L)))
    (hz : ∀ τ, MemLp (z τ) 2 (volume.restrict (Ioc 0 L)))
    (hbd : ∀ τ₀ : ℝ, ∃ M : ℝ, ∀ᶠ τ in 𝓝 τ₀,
      ∫ x in (0:ℝ)..L, y τ x ^ 2 ≤ M ∧ ∫ x in (0:ℝ)..L, z τ x ^ 2 ≤ M)
    (hode : ∀ (n : ℕ+) (τ : ℝ),
      HasDerivAt (fun t => sineCoeff L (y t) n) (sineCoeff L (z τ) n) τ ∧
        HasDerivAt (fun t => sineCoeff L (z t) n)
          (-(b * ((n : ℝ) * π / L) ^ 2 + c) * sineCoeff L (y τ) n) τ) :
    IsWeakSol L b c y z := by
  sorry

end MathForCodex2
