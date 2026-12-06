STATE (4 December 2026, 19:25 PST by `TZ=PST8PDT date`): DONE. THEORY_COMMON read; GR_PROMPT.md read; 2020 rules read (with rule 8 reworded and rule 14, `PHYSICS_FRAMING.md`, read at 18:50; the framing touches only the prose of section 6). 17 lemmas and 5 definitions written as Lean statements of pure mathematics. Both scratch files elaborate with `lake env lean` in `LEAN\patterns`: no error, and the only warnings are the 17 `sorry` warnings (`docs\space-charge\reviews\math_for_codex_2\ELABORATION_LOG.txt`, 19:18 to 19:20). Every statement and file context below is copied by program from the scratch files (LF line ends) and its sha256 checked (`build_md.py`). The controlling session has not yet reviewed or frozen them. Nothing in `LEAN\gemini\` or in either Lean root was written or built; no `lake build` was run; no Downloads folder was opened. The run was interrupted once by a dropped network connection (resumed at 19:18, on the coordinator's message); nothing written before it was lost.

# MATH-LIB-2: LEAN-P1's two pieces of pure mathematics, as Lean statements to freeze for Codex

Brief: `specs\MATH-LIB-2_MESSAGE.md`. Paths are under `TR\` unless they start with a drive letter; on the 2020 Laptop `HOME\` is `C:\physics\user\` (`specs\ON_THE_2020_LAPTOP.md`). Scratch files: `docs\space-charge\reviews\math_for_codex_2\` (two `.lean` files, one per piece; every proof `sorry`; each elaborates with `lake env lean` in `LEAN\patterns`, Mathlib commit 31ce06eaad, with no message other than the `sorry` warnings).

**The division's test (section 1 of `CODEX_CLAUDE_DIVISION.md`), for every statement below:** it is not general relativity and does not state, derive or depend on anything against textbook physics; it is pure mathematics with no physical word in its name, docstring or variables. Codex may prove it. The physics statements that call these lemmas (candidate 5's equation from its action; the identification of the line's data with the modal data of `Charge.lean`) stay with the Claude Lean writer (section 6).

## 0. In a few lines

- **17 lemmas for Codex**, with **5 definitions** frozen with them (the definitions are part of the statements). Piece 1 (the Euler–Lagrange equation and its separated solutions): 5 lemmas and 1 definition (`P1_Stationary.lean`). Piece 2 (`W.TRACE.QCFIGE`): 12 lemmas and 4 definitions (`P2_SineModes.lean`).
- **Mathlib already has** (not sent to Codex; the provers and the Claude writer call them): integration by parts and the fundamental theorem of calculus for absolutely continuous functions, Lebesgue's differentiation theorem, Parseval and the Hilbert basis of exponentials on a circle, the fundamental lemma of the calculus of variations for all smooth test functions, termwise differentiation of series, ODE uniqueness (section 1, with exact names and files). **The root already has** narrower forms: the whole of piece 1 with `Ω₀ = 0` (`Patterns.Analysis.Variation`), the Dirichlet spectrum and the oscillator's solutions (`Patterns.Analysis.Spectra`, `Pilot.Closed`), sine and mean-zero cosine Parseval for continuous functions and A.12 for `C¹` data (`Pilot.Proof.MA`, `Pilot.Closed`). Each narrower form is an instance of a lemma below (section 8, item 1).
- **Batches** (two runs at once): 1 = piece 1 whole beside piece 2's foundations (P2.0 to P2.4, P2.10); 2 = piece 2's identities, uniqueness and converse evolution (P2.5, P2.8, P2.9, P2.11) beside its two Riesz–Fischer statements (P2.6, P2.7) (section 9).
- **Not pure mathematics, so not sent:** candidate 5's action and energy as the physical selection, the fixed ends, `μ = αL/2`, the reading of the sine coefficients as the modes, the definition of the line's free evolution through the modal one, and the targets restated on the line's data (section 5). **REV-LEAN-P1's cores:** (a) and (b) are these two pieces; (c) overlaps in part; (d) does not (section 7).

## 1. Mathlib and the root first: what they have (not sent to Codex) and what they lack

Searched in `LEAN\patterns\.lake\packages\mathlib\Mathlib\` (text search only, no build) and in the root's own library (`Patterns\`, `Pilot\`). Names are exact; Mathlib files are under that folder, root files under `LEAN\patterns\`.

| Piece the derivations use | Who has it | Name, file | Used by |
|---|---|---|---|
| Fundamental lemma of the calculus of variations (∫ θ h = 0 for every smooth test θ ⇒ h = 0 a.e.), every smooth test on an open set of a finite-dimensional space | Mathlib | `IsOpen.ae_eq_zero_of_integral_contDiff_smul_eq_zero`, `ae_eq_zero_of_integral_contDiff_smul_eq_zero`, `Analysis/Distribution/AEEqOfIntegralContDiff.lean` | a possible route for P1.3 (P1.3's tests are products only, so it is not enough alone) |
| Integration by parts for differentiable functions on an interval | Mathlib | `intervalIntegral.integral_mul_deriv_eq_deriv_mul`, `MeasureTheory/Integral/IntervalIntegral/IntegrationByParts.lean` | inside P1.2 |
| Absolutely continuous functions on an interval; continuity, boundedness, a.e. differentiability | Mathlib | `AbsolutelyContinuousOnInterval`, `AbsolutelyContinuousOnInterval.continuousOn`, `.exists_bound`, `.ae_differentiableAt`, `MeasureTheory/Function/AbsolutelyContinuous.lean` | the definition `MemH10`; inside P2.0, P2.9 |
| Fundamental theorem of calculus and integration by parts for absolutely continuous functions | Mathlib | `AbsolutelyContinuousOnInterval.integral_deriv_eq_sub`, `.integral_deriv_mul_eq_sub`, `.integral_mul_deriv_eq_deriv_mul`, `MeasureTheory/Integral/IntervalIntegral/AbsolutelyContinuousFun.lean`; `AbsolutelyContinuousOnInterval.intervalIntegrable_deriv`, `.../DerivIntegrable.lean` | inside P2.2, P2.3, P2.5, P2.7 |
| The integral of an integrable function is absolutely continuous; Lebesgue's differentiation theorem | Mathlib | `IntervalIntegrable.absolutelyContinuousOnInterval_intervalIntegral`, `MeasureTheory/Function/AbsolutelyContinuous.lean`; `IntervalIntegrable.ae_hasDerivAt_integral`, `MeasureTheory/Integral/IntervalIntegral/LebesgueDifferentiationThm.lean` | a route for P2.7 |
| Fourier coefficients on an interval, Parseval for square-integrable complex functions, the Hilbert basis of exponentials on a circle and the series of an `L²` element | Mathlib | `fourierCoeffOn`, `fourierCoeffOn_eq_integral`, `hasSum_sq_fourierCoeffOn`, `tsum_sq_fourierCoeffOn`, `fourierBasis`, `fourierBasis_repr`, `hasSum_fourier_series_L2`, `Analysis/Fourier/AddCircle.lean` | inside P2.1, P2.4, P2.6 (through the odd and even extensions to `(−L, L]`) |
| Polarized Parseval in a Hilbert basis | Mathlib | `HilbertBasis.hasSum_inner_mul_inner`, `Analysis/InnerProductSpace/l2Space.lean` | inside P2.1, P2.4 |
| A bounded measurable function is in `Lᵖ` of a finite measure | Mathlib | `MemLp.of_bound`, `MeasureTheory/Function/LpSeminorm/Basic.lean` | inside P2.0 |
| Termwise differentiation; derivative of a locally uniform limit | Mathlib | `hasDerivAt_tsum`, `Analysis/Calculus/SmoothSeries.lean`; `hasDerivAt_of_tendstoLocallyUniformlyOn`, `hasDerivAt_of_tendstoUniformlyOn`, `Analysis/Calculus/UniformLimitsDeriv.lean` | inside P2.11 |
| Two continuous functions equal on a dense subset are equal (closure) | Mathlib | `Set.EqOn.of_subset_closure`, `Topology/Separation/Hausdorff.lean` | inside P2.9; the Claude writer's step from `Ioo 0 L` to `Icc 0 L` (section 6) |
| Piece 1 with `Ω₀ = 0` (no term of order zero): the first variation, the fundamental lemma for products of a time bump and a spatial test, and the equation at a stationary point, with fixed, periodic or twisted ends | root | `Patterns.Analysis.Variation.action`, `actionPair`, `action_addSmul`, `hasDerivAt_action_addSmul`, `actionPair_eq_interior`, `firstVariation`, `eq_zero_of_pairings`, `euler_core`, `euler_fixed`, `euler_periodic`, `electricAction`, `electric_variation`, `electric_euler`, `Patterns\Analysis\Variation.lean`; `Pilot.Closed.Q_VAR_euler`, `Pilot\R\Rect.lean` | the route for P1.1 to P1.4; each is an instance of P1.4 with `c = 0` (section 8, item 1) |
| A nonzero solution of `−X″ = λX` with zero ends has `λ = (nπ/L)²` and `X = C sin(nπx/L)`: on all of ℝ, and on `[0, L]` with derivatives within the interval | root | `Patterns.Analysis.Spectra.dirichlet_spectrum`, `Patterns\Analysis\Spectra.lean`; `Pilot.Closed.dirichlet_spectrum_interval_goal_closed` (of `Patterns.Analysis.Targets.dirichlet_spectrum_interval_goal`), `Pilot\MA\Closures.lean` | the Claude writer, after P1.5 (section 6) |
| Every solution of `y″ = −k²y`, `k > 0`, is `y(0) cos kx + (y′(0)/k) sin kx` | root | `Patterns.Analysis.Spectra.harmonic_classification`, `Patterns\Analysis\Spectra.lean` | the Claude writer: separated solutions (after P1.5) and uniqueness of the evolution (after P2.10) |
| Spectrum part of candidate 5: every Dirichlet profile gives `v²λ + Ω₀² = restSpectrum v L Ω₀ n ^ 2` for some `n` | root | `Patterns.Spaces.Charge.electric_form_not_unique` (second conjunct), `Patterns\Spaces\Charge.lean` | the Claude writer, after P1.5 |
| Sine Parseval and mean-zero cosine Parseval for continuous functions (index `n + 1` on ℕ, not polarized) | root | `Pilot.Proof.MA.sine_parseval`, `Pilot.Proof.MA.cosine_parseval` (of `Pilot.Leaf.MA.sine_parseval`, `cosine_parseval`), `Pilot\MA\ProofsParseval.lean` | instances of P2.1 and P2.4 (section 8, item 1) |
| A.12: the energy identity on `C¹` data with zero ends | root | `Pilot.Closed.electric_modal_identification_goal_closed` (of `Patterns.Analysis.Targets.electric_modal_identification_goal`), `Pilot\MA\Assembled.lean`, line 47; split `Pilot.Split.electric_modal_identification_goal_split`, `Pilot\MA\Splits.lean` | an instance of P2.1 with P2.5 (section 8, item 1) |
| The modal targets on every spectrum; free evolution of each mode and its invariants | root | `Patterns.Spaces.Charge.FormTargets`, `formTargets_of_spectrum`, `restSpectrum`; `Patterns.Analysis.Electric.evolveMode`, `evolveMode_invariants`, `free_evolution_conserves`, `ModalState`, `modeEnergy`, `modeJ` | the Claude writer (section 6) |

**Searched and not found** (each becomes a lemma below): Sobolev spaces on an interval (Mathlib's `Analysis/Distribution/Sobolev.lean` is on the whole space, through tempered distributions; no `H¹₀` on an interval: the definition `MemH10` below uses the textbook characterization by absolute continuity); sine or cosine series on `[0, L]` (no match for "sine series", "cosine series", "odd extension", "even extension"; P2.1, P2.4, P2.6, P2.7); the Euler–Lagrange equation of a double integral (no match for "Euler-Lagrange"; P1.1 to P1.4); separation of variables (P1.5); weak solutions of a second-order evolution equation (the only match is a docstring of `TestFunction.lean`; P2.10, P2.11); the sine coefficients of a derivative of an absolutely continuous function (P2.2, P2.3).

**What the hand-back and the review said was missing, and where it went.** LEAN-P1 section 3, point 2: "Candidate 5's spectrum enters as the definition `restSpectrum` ...; its equation is not derived from its action in Lean": P1.1 to P1.5. Point 3: "the identification with the line's data of finite energy is the gap `W.TRACE.QCFIGE` (A.12 covers `C¹` data)": P2.0 to P2.11. SEL-01's own line for the gap: "for the full `H_0^1×L^2` equivalence, convergence of the readings and transport of evolution. A theorem on a summable series alone cannot discharge this line": the equivalence is P2.5 with P2.1 (into the summable data), P2.6 with P2.7 (onto), P2.8 with P2.9 (one to one); the readings are P2.1 and P2.5; the transport of the evolution is P2.10 with P2.11.

## 2. The context and the definitions (frozen with the statements)

**The context.** Every declaration is self-contained in its binders (no `variable` line in either file). Each is read in its file's header below, which fixes the notation (`∞`, `π`, `𝓝`, `∀ᶠ`, `=ᵐ[·]`); both files are `import Mathlib` only. The context hash is of these lines joined by LF.

`P1_Stationary.lean`, context sha256 `3cf06c93cd10d39e5557bb49878e4c2ec2187065a77d1e85c1b107d0776f996f`:

```lean
import Mathlib
open rectangle vanish is zero there; the equation `y₁₁ = b y₂₂ − c y` at a stationary point;
open MeasureTheory Set Filter Topology
open scoped ContDiff
noncomputable section
namespace MathForCodex2
open sides, the quadratic double integral along `ε ↦ (y₁ + ε φ′ψ, y₂ + ε φψ′, y + ε φψ)` has
```

`P2_SineModes.lean`, context sha256 `8497f7122c9d310b293fa57ab1cc94db350cc9e9303de5a999b792f4a89b45d0`:

```lean
import Mathlib
open MeasureTheory Set Filter Topology Real
noncomputable section
namespace MathForCodex2
```


**The definitions.**

### P1.D `quadIntegral`
sha256 `43299fcf5d69be5659bb5860475f2217a075766c1405f36e6e9f90fc735cb568` (def, `P1_Stationary.lean`)

```lean
def quadIntegral (a : ℝ) (b : ℝ → ℝ) (c : ℝ → ℝ → ℝ) (t₀ t₁ x₀ x₁ : ℝ)
    (p q r : ℝ → ℝ → ℝ) : ℝ :=
  a / 2 * ∫ τ in t₀..t₁, ∫ ξ in x₀..x₁, (p τ ξ ^ 2 - b τ * q τ ξ ^ 2 - c τ ξ * r τ ξ ^ 2)
```

`(a/2) ∫_{t₀}^{t₁} ∫_{x₀}^{x₁} (p² − b q² − c r²)`. The weight `b` depends on the first variable only (as the root's `action`, whose `c₂ τ` it is), the weight `c` on both. The root's `action c₁ c₂ T a b w` is `quadIntegral c₁ c₂ (fun _ _ => 0) 0 T a b w.dt w.dx w.val`, and candidate 5's action, per component, is `quadIntegral α (fun _ => v ^ 2) (fun _ _ => Ω₀ ^ 2) 0 T 0 L u.dt u.dx u.val`.

### P2.D1 `sineCoeff`
sha256 `395ca0b7901928a48f7bc3a32a38752b0b25b6cd500da774f8c9178f0c267006` (def, `P2_SineModes.lean`)

```lean
def sineCoeff (L : ℝ) (f : ℝ → ℝ) (n : ℕ+) : ℝ :=
  2 / L * ∫ x in (0:ℝ)..L, f x * Real.sin ((n : ℝ) * π / L * x)
```

`bₙ(f) = (2/L) ∫₀ᴸ f(x) sin(nπx/L) dx`, `n ≥ 1` (index ℕ+, the root's index of modes). The angle is written `nπ/L · x`, as in `Patterns.Analysis.Spectra` (`sine_mode_props`, `sine_orthogonality`). With `μ = αL/2`, the root's modal data are `X n = (bₙ(u₀₁), bₙ(u₀₂))`, `V n = (bₙ(w₁), bₙ(w₂))`.

### P2.D2 `cosineCoeff`
sha256 `e8f0febd89d0042e7a09f30fe25a214f3a6bf1a8bee071170ad9ec00d54db72d` (def, `P2_SineModes.lean`)

```lean
def cosineCoeff (L : ℝ) (g : ℝ → ℝ) (n : ℕ+) : ℝ :=
  2 / L * ∫ x in (0:ℝ)..L, g x * Real.cos ((n : ℝ) * π / L * x)
```

`aₙ(g) = (2/L) ∫₀ᴸ g(x) cos(nπx/L) dx`, `n ≥ 1`. The mean `∫₀ᴸ g` is kept apart (P2.4).

### P2.D3 `MemH10`
sha256 `9658934a9110dc7c833a1dc6a5578798e023c81bc4a7ebe48b03e34ccf312609` (def, `P2_SineModes.lean`)

```lean
def MemH10 (L : ℝ) (u : ℝ → ℝ) : Prop :=
  AbsolutelyContinuousOnInterval u 0 L ∧ MemLp (deriv u) 2 (volume.restrict (Ioc 0 L)) ∧
    u 0 = 0 ∧ u L = 0
```

`H¹₀(0, L)` by its textbook characterization: absolutely continuous on `[0, L]`, derivative (Mathlib's `deriv`, defined almost everywhere) square integrable, zero at both ends (Brezis, *Functional Analysis, Sobolev Spaces and Partial Differential Equations*, Theorem 8.2 and Theorem 8.12). SEL-01's P6 is `H¹₀ × L²` with values in ℝ²: each of the two components is one `MemH10` function and one square-integrable function.

### P2.D4 `IsWeakSol`
sha256 `68e304821ca9f632672a57eb2420d91be0215f7407eec95df049d4df38aeed34` (def, `P2_SineModes.lean`)

```lean
def IsWeakSol (L b c : ℝ) (y z : ℝ → ℝ → ℝ) : Prop :=
  ∀ φ : ℝ → ℝ, ContDiff ℝ 2 φ → φ 0 = 0 → φ L = 0 → ∀ τ : ℝ,
    HasDerivAt (fun t => ∫ x in (0:ℝ)..L, y t x * φ x) (∫ x in (0:ℝ)..L, z τ x * φ x) τ ∧
    HasDerivAt (fun t => ∫ x in (0:ℝ)..L, z t x * φ x)
      (∫ x in (0:ℝ)..L, y τ x * (b * deriv (deriv φ) x - c * φ x)) τ
```

The weak form of `∂²y/∂τ² = b ∂²y/∂x² − c y` on `[0, L]` with zero end values, in first-order form (`z` is the velocity), tested against every `C²` function `φ` with `φ(0) = φ(L) = 0`. The zero end values of `y` are carried by the tests: for a smooth `y`, `∫ y φ″ = ∫ y″ φ + [y φ′]₀ᴸ`, and `φ′` at the ends is free. The candidate's equation `ü = v²u″ − Ω₀²u` is `b = v²`, `c = Ω₀²`; the Form's is `c = 0`.

## 3. Piece 1, the Euler–Lagrange equation of candidate 5 and its separated solutions: five lemmas

The class, as pure mathematics: every rectangle `[t₀, t₁] × [x₀, x₁]`, every constant `a ≠ 0`, every continuous weight `b` of the first variable and every jointly continuous weight `c` of both; every jointly continuous `y`, `y₁`, `y₂` with continuous derivatives `y₁₁` (of `y₁`, first variable) and `y₂₂` (of `y₂`, second variable). The caller's constants are `a = α`, `b = v²`, `c = Ω₀²`, the rectangle `[0, T] × [0, L]`, and `y, y₁, y₂, y₁₁, y₂₂ = u.val, u.dt, u.dx, u.dtt, u.dxx` of a root `Field`, per component.

### P1.1 `hasDerivAt_quadIntegral_line`
sha256 `3eb2d4175fb8421cebeae3630bafaf150becf234c2be8825341ea920a966bc9a` (theorem, `P1_Stationary.lean`)

```lean
theorem hasDerivAt_quadIntegral_line (a : ℝ) {b : ℝ → ℝ} {c : ℝ → ℝ → ℝ} (hb : Continuous b)
    (hc : Continuous (Function.uncurry c)) (t₀ t₁ x₀ x₁ : ℝ) {p q r p' q' r' : ℝ → ℝ → ℝ}
    (hp : Continuous (Function.uncurry p)) (hq : Continuous (Function.uncurry q))
    (hr : Continuous (Function.uncurry r)) (hp' : Continuous (Function.uncurry p'))
    (hq' : Continuous (Function.uncurry q')) (hr' : Continuous (Function.uncurry r')) :
    HasDerivAt
      (fun ε => quadIntegral a b c t₀ t₁ x₀ x₁ (fun τ ξ => p τ ξ + ε * p' τ ξ)
        (fun τ ξ => q τ ξ + ε * q' τ ξ) (fun τ ξ => r τ ξ + ε * r' τ ξ))
      (a * ∫ τ in t₀..t₁, ∫ ξ in x₀..x₁,
        (p τ ξ * p' τ ξ - b τ * (q τ ξ * q' τ ξ) - c τ ξ * (r τ ξ * r' τ ξ))) 0 
```

- **Says:** along `ε ↦ (p + εp′, q + εq′, r + εr′)`, the quadratic double integral has derivative `a ∫∫ (p p′ − b q q′ − c r r′)` at `ε = 0`.
- **Called by:** P1.4, the first step ("for smooth variations ... `δS_Q = ...`", SEL-01 §1, "What establishes sufficiency", with the term `−αΩ₀²|u|²/2` of candidate 5).
- **Caller's use:** P1.4 with `p, q, r = y₁, y₂, y` and `p′, q′, r′ = φ′ψ, φψ′, φψ`; with `hstat` and the uniqueness of the derivative (`HasDerivAt.unique`) the bilinear term is zero.
- **Textbook:** the first variation of a quadratic functional (Gelfand and Fomin, *Calculus of Variations*, chapter 1, section 3).
- **Difficulty:** small. The integrand is an exact quadratic in `ε`; linearity of the iterated interval integral for jointly continuous integrands. The root's `action_addSmul` and `hasDerivAt_action_addSmul` are the same proof without the term in `c`.

### P1.2 `integral_pairing_eq_neg_integral`
sha256 `9f80cdd9f0caff97c7a1dd0c182e0a6ab24c9ba4f25649404009dc89131864ef` (theorem, `P1_Stationary.lean`)

```lean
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
      -∫ τ in t₀..t₁, ∫ ξ in x₀..x₁, (y₁₁ τ ξ - b τ * y₂₂ τ ξ + c τ ξ * y τ ξ) * d τ ξ 
```

- **Says:** integration by parts on a rectangle: `∫∫ (y₁ d₁ − b y₂ d₂ − c y d) = −∫∫ (y₁₁ − b y₂₂ + c y) d`, when `d` vanishes on the sides `τ = t₀, t₁` and the products `y₂ d` agree on the sides `ξ = x₀, x₁`.
- **Called by:** P1.4, the second step ("integration by parts in P3 gives `δS_Q = −α∫∫(ü − v²u″)·δu`", SEL-01 §1, here with `+Ω₀²u`).
- **Caller's use:** P1.4 with `d = φψ` (zero on all four sides, since the supports of `φ`, `ψ` lie inside the open sides).
- **Textbook:** integration by parts and Fubini's theorem for continuous integrands on a rectangle (any analysis text; Evans, *Partial Differential Equations*, 2nd ed., section 8.1.2, for its use here).
- **Difficulty:** small to medium. The root's `actionPair_eq_interior` is this proof without the term in `c` (which needs no integration by parts): `intervalIntegral.integral_mul_deriv_eq_deriv_mul` on each slice and the swap of the iterated integrals of continuous functions. The side hypothesis is the root's (it covers fixed, periodic and twisted ends at once).

### P1.3 `eq_zero_of_integral_mul_prod_eq_zero`
sha256 `65373ab15e95f4ba0d068281453b848171c36f78773c361f168c3c23dd80f37a` (theorem, `P1_Stationary.lean`)

```lean
theorem eq_zero_of_integral_mul_prod_eq_zero {g : ℝ → ℝ → ℝ}
    (hg : Continuous (Function.uncurry g)) {t₀ t₁ x₀ x₁ : ℝ}
    (h : ∀ φ ψ : ℝ → ℝ, ContDiff ℝ ∞ φ → ContDiff ℝ ∞ ψ → tsupport φ ⊆ Ioo t₀ t₁ →
      tsupport ψ ⊆ Ioo x₀ x₁ → ∫ τ in t₀..t₁, ∫ ξ in x₀..x₁, g τ ξ * (φ τ * ψ ξ) = 0) :
    ∀ τ ∈ Ioo t₀ t₁, ∀ ξ ∈ Ioo x₀ x₁, g τ ξ = 0 
```

- **Says:** a jointly continuous function whose integrals over the rectangle against every product of smooth functions supported inside the open sides vanish is zero on the open rectangle.
- **Called by:** P1.4, the third step ("Arbitrary interior variations give `ü = v²u″`", SEL-01 §1).
- **Caller's use:** P1.4 with `g = y₁₁ − b y₂₂ + c y`.
- **Textbook:** the fundamental lemma of the calculus of variations in two variables (Gelfand and Fomin, chapter 7; with products of bumps as tests, the proof is a positive box around a point where `g ≠ 0`).
- **Difficulty:** medium. Route of the root's `eq_zero_of_pairings` (`exists_box`, `pairing_pos`, `Patterns\Analysis\Variation.lean`), with smooth bumps on both sides (Mathlib's `ContDiffBump`, or `expNegInvGlue` as the root's `bump`, which is smooth: `expNegInvGlue.contDiff`). Mathlib's `IsOpen.ae_eq_zero_of_integral_contDiff_smul_eq_zero` needs every smooth test of the plane, not only products, so it is not enough alone.

### P1.4 `eq_of_hasDerivAt_quadIntegral_eq_zero`
sha256 `c965507bff8a34263d9df453c6ad35e4efec6668545bd0b565bcc731d25b42c9` (theorem, `P1_Stationary.lean`)

```lean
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
    ∀ τ ∈ Ioo t₀ t₁, ∀ ξ ∈ Ioo x₀ x₁, y₁₁ τ ξ = b τ * y₂₂ τ ξ - c τ ξ * y τ ξ 
```

- **Says:** at a stationary point of the quadratic double integral, for variations by products of smooth functions supported inside the open sides, `y₁₁ = b y₂₂ − c y` at every point of the open rectangle.
- **Called by:** the derivation of candidate 5's equation from its action (LEAN-P1 section 3, point 2; SEL-01 §1, candidate 5: "Fixed-end sines still solve the equation"), the step "stationarity gives `ü = v²u″ − Ω₀²u`".
- **Caller's use:** per component, `a = α`, `b = fun _ => v ^ 2`, `c = fun _ _ => Ω₀ ^ 2`, rectangle `[0, T] × [0, L]`, `y ... y₂₂` from a root `Field`. The caller's stationarity is for every variation that vanishes on the boundary of the rectangle; each product `φψ` of the hypothesis is such a variation (the root's `prodTrial φ ψ`, whose `dt` and `dx` are `deriv φ τ * ψ ξ` and `φ τ * deriv ψ ξ`, so `(u.addSmul (prodTrial φ ψ _ _) ε).dt` is the first argument as written). The two components are separated as in `electric_euler` (the other component's variation zero).
- **Textbook:** the Euler–Lagrange equation of a quadratic Lagrangian density in one time and one space variable (Evans, section 8.1.2; Gelfand and Fomin, chapter 7).
- **Difficulty:** small given P1.1 to P1.3 (the root's `euler_core` is the same assembly with `c = 0`).

### P1.5 `separated_iff`
sha256 `45fa2eb56e2b6daa5d936e7cef82aec7a6d5e00b7c888a1469c3038e52aa80d5` (theorem, `P1_Stationary.lean`)

```lean
theorem separated_iff {I J : Set ℝ} {b c f f₂ X X₂ : ℝ → ℝ}
    (hf : ∃ ξ₀ ∈ J, f ξ₀ ≠ 0) (hX : ∃ τ₀ ∈ I, X τ₀ ≠ 0 ∧ b τ₀ ≠ 0) :
    (∀ τ ∈ I, ∀ ξ ∈ J, f ξ * X₂ τ = b τ * (f₂ ξ * X τ) - c τ * (f ξ * X τ)) ↔
      ∃ lam : ℝ, (∀ ξ ∈ J, f₂ ξ = -lam * f ξ) ∧ ∀ τ ∈ I, X₂ τ = -(b τ * lam + c τ) * X τ 
```

- **Says:** a product `X(τ) f(ξ)` solves `X₂ f = b f₂ X − c f X` on `I × J` exactly when, for one number `lam`, `f₂ = −lam f` on `J` and `X₂ = −(b lam + c) X` on `I` (when `f` is nonzero somewhere on `J` and `X` nonzero somewhere on `I` where `b` is nonzero).
- **Called by:** the derivation of candidate 5's separated solutions (SEL-01 §1, "A separated nonzero profile solves `−f″ = k²f, f(0) = f(L) = 0`", and candidate 5: "Fixed-end sines still solve the equation, now with `ω̃_n² = v²(nπ/L)² + Ω₀²`").
- **Caller's use:** after P1.4, with `I = Ioo 0 T`, `J = Ioo 0 L`, `b = fun _ => v ^ 2`, `c = fun _ => Ω₀ ^ 2`, `f₂ = f″`, `X₂ = X″`. Forward: `f″ = −lam f` (then `Pilot.Closed.dirichlet_spectrum_interval_goal_closed`, after extending from `Ioo 0 L` to `Icc 0 L` by continuity, gives `lam = (nπ/L)²` and `f = C sin(nπξ/L)`), and `X″ = −(v² lam + Ω₀²) X = −restSpectrum v L Ω₀ n ^ 2 · X` (`Real.sq_sqrt`). Backward: every `f = sin(nπξ/L)` with `X″ = −ω̃_n² X` solves the equation.
- **Textbook:** separation of variables (Strauss, *Partial Differential Equations: An Introduction*, 2nd ed., section 4.1).
- **Difficulty:** small (algebra: divide at the two points where `f` and `X` are nonzero).

## 4. Piece 2, `W.TRACE.QCFIGE`: the line's `H¹₀ × L²` data as summable modal data, with the energy, the turning and the free evolution: twelve lemmas

The class, as pure mathematics: every length `L > 0`, every mode `n ≥ 1`, every function in `H¹₀(0, L)` and every square-integrable function on `(0, L]`; for the evolution, every pair of constants `b`, `c` and every path of such functions. The caller's data are the two components of `(u₀, w₀)` in P6, separately; the caller's constants are `b = v²` and `c = 0` (the Form) or `c = Ω₀²` (candidate 5).

### P2.0 `MemH10.memLp`
sha256 `4ef60556b953f814fc4ea62f7e29b369d1f3b3f86084464640d5ea49e1720cbc` (theorem, `P2_SineModes.lean`)

```lean
theorem MemH10.memLp {L : ℝ} {u : ℝ → ℝ} (hu : MemH10 L u) :
    MemLp u 2 (volume.restrict (Ioc 0 L)) 
```

- **Says:** a function in `H¹₀(0, L)` is square integrable on `(0, L]`.
- **Called by:** the identification, wherever P2.1 is applied to a displacement (the turning, the term in `Ω₀²` of candidate 5's energy); inside P2.9.
- **Caller's use:** `hf` or `hh` of P2.1 for `u₀`'s components.
- **Textbook:** a continuous function on a compact interval is bounded (elementary).
- **Difficulty:** small (`AbsolutelyContinuousOnInterval.continuousOn`, `.exists_bound`, `MemLp.of_bound`).

### P2.1 `hasSum_sineCoeff_mul`
sha256 `980695b19559ed0df6e9efaa31c73a8f12add9216a80f2836ee99db9d5edcf63` (theorem, `P2_SineModes.lean`)

```lean
theorem hasSum_sineCoeff_mul {L : ℝ} (hL : 0 < L) {f h : ℝ → ℝ}
    (hf : MemLp f 2 (volume.restrict (Ioc 0 L))) (hh : MemLp h 2 (volume.restrict (Ioc 0 L))) :
    HasSum (fun n : ℕ+ => L / 2 * (sineCoeff L f n * sineCoeff L h n))
      (∫ x in (0:ℝ)..L, f x * h x) 
```

- **Says:** Parseval's identity for the sine system on `[0, L]`, polarized: `∫₀ᴸ f h = Σ_{n ≥ 1} (L/2) bₙ(f) bₙ(h)` for square-integrable `f`, `h`.
- **Called by:** `W.TRACE.QCFIGE`, the readings: "Sine completeness and Parseval give `‖w₀‖₂² = (L/2) Σ |Ẋ_n(0)|²`" (SEL-01 §1), and the turning `J_Q = α ∫ ε(u, u̇)`; inside P2.8, P2.11.
- **Caller's use:** the kinetic term (`f = h = wᵢ`), the term in `Ω₀²` (`f = h = u₀ᵢ`, with P2.0), the turning (`f = u₀₁, h = w₂` and `f = u₀₂, h = w₁`, subtracted): `α ∫₀ᴸ (u₀₁ w₂ − u₀₂ w₁) = Σ μ ε(X n, V n)` with `μ = αL/2`, which is `spectralJ μ X V`.
- **Textbook:** completeness of `{√(2/L) sin(nπx/L)}` in `L²(0, L)` and Parseval's identity (Folland, *Fourier Analysis and Its Applications*, chapters 2 and 3; Rudin, *Real and Complex Analysis*, 3rd ed., Theorem 4.18).
- **Difficulty:** medium to hard. The odd extension of `f` to `(−L, L]` and Mathlib's Parseval on the circle of length `2L` (`hasSum_sq_fourierCoeffOn`, or `fourierBasis` with `HilbertBasis.hasSum_inner_mul_inner` for the polarized form), complex to real, and the sum over ℤ folded onto ℕ+. The root's `Pilot.Proof.MA.sine_parseval` (`Pilot\MA\ProofsParseval.lean`, line 127) does this for continuous `g`, not polarized, and is a template.

### P2.2 `cosineCoeff_deriv`
sha256 `21f2f7464ff528cd4860adc4966e96e8a2e49baedd4a5b8eb71c147a195d45f8` (theorem, `P2_SineModes.lean`)

```lean
theorem cosineCoeff_deriv {L : ℝ} {u : ℝ → ℝ} (hu : AbsolutelyContinuousOnInterval u 0 L)
    (h₀ : u 0 = 0) (h₁ : u L = 0) (n : ℕ+) :
    cosineCoeff L (deriv u) n = (n : ℝ) * π / L * sineCoeff L u n 
```

- **Says:** for `u` absolutely continuous on `[0, L]` with `u(0) = u(L) = 0`, `aₙ(u′) = (nπ/L) bₙ(u)`.
- **Called by:** the identification of the potential term: "`‖u₀′‖₂² = (L/2) Σ k_n² |X_n(0)|²`" (SEL-01 §1); inside P2.5, P2.11, and a route for P2.7.
- **Caller's use:** inside P2.5.
- **Textbook:** integration by parts for absolutely continuous functions (Brezis, Corollary 8.10).
- **Difficulty:** small (`AbsolutelyContinuousOnInterval.integral_mul_deriv_eq_deriv_mul` with the cosine).

### P2.3 `sineCoeff_deriv`
sha256 `2d663254acdaef605db0051c34f341a30934df46a712e44d4d5cfe7e93f55368` (theorem, `P2_SineModes.lean`)

```lean
theorem sineCoeff_deriv {L : ℝ} {g : ℝ → ℝ} (hg : AbsolutelyContinuousOnInterval g 0 L)
    (n : ℕ+) : sineCoeff L (deriv g) n = -((n : ℝ) * π / L * cosineCoeff L g n) 
```

- **Says:** for `g` absolutely continuous on `[0, L]`, `bₙ(g′) = −(nπ/L) aₙ(g)`, with no condition at the ends (the sine vanishes there).
- **Called by:** P2.11 (the coefficients of a test's second derivative).
- **Caller's use:** with P2.2, for `φ` of class `C²` with `φ(0) = φ(L) = 0`: `bₙ(φ″) = −(nπ/L) aₙ(φ′) = −(nπ/L)² bₙ(φ)`.
- **Textbook:** as P2.2.
- **Difficulty:** small.

### P2.4 `hasSum_cosineCoeff_mul`
sha256 `572662454fc7d03a956332291b7f610f2a3ca35114fb816db5645903cea45937` (theorem, `P2_SineModes.lean`)

```lean
theorem hasSum_cosineCoeff_mul {L : ℝ} (hL : 0 < L) {g h : ℝ → ℝ}
    (hg : MemLp g 2 (volume.restrict (Ioc 0 L))) (hh : MemLp h 2 (volume.restrict (Ioc 0 L))) :
    HasSum (fun n : ℕ+ => L / 2 * (cosineCoeff L g n * cosineCoeff L h n))
      ((∫ x in (0:ℝ)..L, g x * h x) - (∫ x in (0:ℝ)..L, g x) * (∫ x in (0:ℝ)..L, h x) / L) 
```

- **Says:** Parseval's identity for the cosine system on `[0, L]`, polarized, with the mean apart: `∫₀ᴸ g h − (1/L)(∫₀ᴸ g)(∫₀ᴸ h) = Σ_{n ≥ 1} (L/2) aₙ(g) aₙ(h)`.
- **Called by:** P2.5 (the derivative of a function in `H¹₀` is only square integrable, so the root's continuous `cosine_parseval` does not reach it).
- **Caller's use:** inside P2.5 with `g = y′`, `h = z′`, whose means are zero (`AbsolutelyContinuousOnInterval.integral_deriv_eq_sub` and the zero ends).
- **Textbook:** completeness of `{1/√L, √(2/L) cos(nπx/L)}` in `L²(0, L)` (Folland, chapters 2 and 3).
- **Difficulty:** medium to hard, as P2.1, with the even extension; the mean is the coefficient of index zero. The root's `Pilot.Proof.MA.cosine_parseval` (`Pilot\MA\ProofsParseval.lean`, line 219) is a template for continuous functions of mean zero.

### P2.5 `hasSum_sineCoeff_mul_deriv`
sha256 `6f601d55ad8cb886a1de9d474db630010cea9204f33291b5797d84886ad46bc8` (theorem, `P2_SineModes.lean`)

```lean
theorem hasSum_sineCoeff_mul_deriv {L : ℝ} (hL : 0 < L) {y z : ℝ → ℝ} (hy : MemH10 L y)
    (hz : MemH10 L z) :
    HasSum (fun n : ℕ+ => L / 2 * (((n : ℝ) * π / L) ^ 2 * (sineCoeff L y n * sineCoeff L z n)))
      (∫ x in (0:ℝ)..L, deriv y x * deriv z x) 
```

- **Says:** for `y`, `z` in `H¹₀(0, L)`, `∫₀ᴸ y′ z′ = Σ_{n ≥ 1} (L/2)(nπ/L)² bₙ(y) bₙ(z)`.
- **Called by:** `W.TRACE.QCFIGE`, the potential term of the energy, "`‖u₀′‖₂² = (L/2) Σ k_n² |X_n(0)|²`" (SEL-01 §1); with `y = z` it is also the step "line data → summable modal data".
- **Caller's use:** `y = z = u₀ᵢ`, times `αv²/2`: `(αv²/2) ∫ |u₀′|² = Σ (μ/2) om v L n ^ 2 · nsq (X n)`. With P2.1 for the kinetic term: `(α/2) ∫ (|w₀|² + v²|u₀′|²) = spectralEnergy μ (om v L) X V`, summable (`FiniteEnergy`); with the term `(αΩ₀²/2) ∫ |u₀|²` added (P2.1, P2.0), candidate 5's energy is `spectralEnergy μ (restSpectrum v L Ω₀) X V`.
- **Textbook:** the sine system is an orthogonal basis of `H¹₀(0, L)` (Brezis, section 8.6, the eigenfunctions of `−u″` with zero ends).
- **Difficulty:** small given P2.2 and P2.4 (`HasSum.congr`, the FTC for the zero mean, `MemLp` of the derivatives from `MemH10`).

### P2.6 `exists_sineCoeff_eq`
sha256 `6a3eae8d0e472fba571070a45fbde82eecd2250e89db0b93887b88f7b29265c0` (theorem, `P2_SineModes.lean`)

```lean
theorem exists_sineCoeff_eq {L : ℝ} (hL : 0 < L) {B : ℕ+ → ℝ}
    (hB : Summable fun n => B n ^ 2) :
    ∃ f : ℝ → ℝ, MemLp f 2 (volume.restrict (Ioc 0 L)) ∧ ∀ n, sineCoeff L f n = B n 
```

- **Says:** every square-summable sequence `(Bₙ)` is the sequence of sine coefficients of a square-integrable function on `(0, L]` (Riesz–Fischer).
- **Called by:** `W.TRACE.QCFIGE`, the direction "modal data → line data", the velocity component.
- **Caller's use:** `B n = (V n).1`, then `(V n).2`; summable because `nsq (V n) ≤ (2/μ) modeEnergy μ (ω n) (X n) (V n)`.
- **Textbook:** Riesz–Fischer (Rudin, *Real and Complex Analysis*, Theorem 4.17 and 4.18).
- **Difficulty:** medium. Mathlib's `fourierBasis.repr.symm` on the circle of length `2L` applied to the odd sequence `(Bₙ)`, the real part, and the computation of its sine coefficients by P2.1's correspondence.

### P2.7 `exists_memH10_sineCoeff_eq`
sha256 `ab70dfc8a0523ae47f87d4457502a81853eb1aa3cbc5ea416dc6eaddc144284b` (theorem, `P2_SineModes.lean`)

```lean
theorem exists_memH10_sineCoeff_eq {L : ℝ} (hL : 0 < L) {B : ℕ+ → ℝ}
    (hB : Summable fun n : ℕ+ => ((n : ℝ) * π / L) ^ 2 * B n ^ 2) :
    ∃ u : ℝ → ℝ, MemH10 L u ∧ ∀ n, sineCoeff L u n = B n 
```

- **Says:** every sequence with `Σ (nπ/L)² Bₙ²` finite is the sequence of sine coefficients of a function in `H¹₀(0, L)`.
- **Called by:** `W.TRACE.QCFIGE`, the direction "modal data → line data", the displacement component.
- **Caller's use:** `B n = (X n).1`, then `(X n).2`; summable because `om v L n ^ 2 · nsq (X n) ≤ (2/μ) modeEnergy`.
- **Textbook:** the characterization of `H¹₀(0, L)` by its sine coefficients (Brezis, section 8.6).
- **Difficulty:** medium. The route is free: either the cosine Riesz–Fischer function `g` with `aₙ(g) = (nπ/L)Bₙ` and mean zero, then `u(x) = ∫₀ˣ g` (`IntervalIntegrable.absolutelyContinuousOnInterval_intervalIntegral`, `IntervalIntegrable.ae_hasDerivAt_integral`, P2.2); or the series `Σ Bₙ sin(nπx/L)`, which converges uniformly because `Σ |Bₙ| ≤ (Σ (nπ/L)² Bₙ²)^{1/2} (Σ (L/nπ)²)^{1/2}`.

### P2.8 `ae_eq_of_sineCoeff_eq`
sha256 `a3060f1342bc43754a03f1c043171a5ea40e2fdc741d16ea2cef30f17af9eb59` (theorem, `P2_SineModes.lean`)

```lean
theorem ae_eq_of_sineCoeff_eq {L : ℝ} (hL : 0 < L) {f h : ℝ → ℝ}
    (hf : MemLp f 2 (volume.restrict (Ioc 0 L))) (hh : MemLp h 2 (volume.restrict (Ioc 0 L)))
    (heq : ∀ n, sineCoeff L f n = sineCoeff L h n) : f =ᵐ[volume.restrict (Ioc 0 L)] h 
```

- **Says:** two square-integrable functions on `(0, L]` with the same sine coefficients are equal almost everywhere there.
- **Called by:** `W.TRACE.QCFIGE`, the identification is one to one on the velocity; the uniqueness of the line's free evolution.
- **Caller's use:** velocities with the same modal data are the same element of `L²`.
- **Textbook:** completeness of the sine system (as P2.1).
- **Difficulty:** small (P2.1 for `f − h` with itself, and `integral_eq_zero_iff_of_nonneg_ae`).

### P2.9 `eqOn_of_memH10_sineCoeff_eq`
sha256 `cb0f1dd44313cfb2ea4b2efc6031034f402027eb52eef0702c08c9df4db26080` (theorem, `P2_SineModes.lean`)

```lean
theorem eqOn_of_memH10_sineCoeff_eq {L : ℝ} (hL : 0 < L) {y z : ℝ → ℝ} (hy : MemH10 L y)
    (hz : MemH10 L z) (heq : ∀ n, sineCoeff L y n = sineCoeff L z n) : EqOn y z (Icc 0 L) 
```

- **Says:** two functions in `H¹₀(0, L)` with the same sine coefficients are equal at every point of `[0, L]`.
- **Called by:** as P2.8, for the displacement.
- **Caller's use:** displacements with the same modal data are the same function on `[0, L]`.
- **Textbook:** as P2.8, with continuity.
- **Difficulty:** small (P2.8 with P2.0, then continuity on `[0, L]` and the zero ends).

### P2.10 `hasDerivAt_sineCoeff_of_isWeakSol`
sha256 `1d3670bff56836992541fb7755c9d1a7d9bf09d1b40fd29eacbfc833f5802110` (theorem, `P2_SineModes.lean`)

```lean
theorem hasDerivAt_sineCoeff_of_isWeakSol {L b c : ℝ} {y z : ℝ → ℝ → ℝ}
    (h : IsWeakSol L b c y z) (n : ℕ+) (τ : ℝ) :
    HasDerivAt (fun t => sineCoeff L (y t) n) (sineCoeff L (z τ) n) τ ∧
      HasDerivAt (fun t => sineCoeff L (z t) n)
        (-(b * ((n : ℝ) * π / L) ^ 2 + c) * sineCoeff L (y τ) n) τ 
```

- **Says:** the sine coefficients of a weak solution solve the oscillator equations `bₙ(y)′ = bₙ(z)`, `bₙ(z)′ = −(b(nπ/L)² + c) bₙ(y)`, for every `n` and at every `τ`.
- **Called by:** `W.TRACE.QCFIGE`, the transport of the evolution: every weak solution of the line is the modal evolution (uniqueness).
- **Caller's use:** with `b = v²`, `c = Ω₀²` (or `0`), the coefficients solve `Ẍ_n = −ω̃_n² X_n`; `harmonic_classification` gives `evolveMode (restSpectrum v L Ω₀ n) τ`; P2.8 and P2.9 then give that a weak solution with given initial data is unique.
- **Textbook:** projection on the eigenfunctions (Strauss, chapter 5; Evans, section 7.2, the Galerkin method).
- **Difficulty:** small (the test `φ(x) = sin(nπx/L)`, with `φ″ = −(nπ/L)² φ`; no hypothesis on `L` is needed).

### P2.11 `isWeakSol_of_hasDerivAt_sineCoeff`
sha256 `91d79d4f2394e47d79a3e43f58cdf6578f08f71d65b404da9b09a1781e6310c9` (theorem, `P2_SineModes.lean`)

```lean
theorem isWeakSol_of_hasDerivAt_sineCoeff {L b c : ℝ} (hL : 0 < L) {y z : ℝ → ℝ → ℝ}
    (hy : ∀ τ, MemLp (y τ) 2 (volume.restrict (Ioc 0 L)))
    (hz : ∀ τ, MemLp (z τ) 2 (volume.restrict (Ioc 0 L)))
    (hbd : ∀ τ₀ : ℝ, ∃ M : ℝ, ∀ᶠ τ in 𝓝 τ₀,
      ∫ x in (0:ℝ)..L, y τ x ^ 2 ≤ M ∧ ∫ x in (0:ℝ)..L, z τ x ^ 2 ≤ M)
    (hode : ∀ (n : ℕ+) (τ : ℝ),
      HasDerivAt (fun t => sineCoeff L (y t) n) (sineCoeff L (z τ) n) τ ∧
        HasDerivAt (fun t => sineCoeff L (z t) n)
          (-(b * ((n : ℝ) * π / L) ^ 2 + c) * sineCoeff L (y τ) n) τ) :
    IsWeakSol L b c y z 
```

- **Says:** a path of square-integrable functions whose square integrals are bounded near every `τ`, and whose sine coefficients solve the oscillator equations, is a weak solution.
- **Called by:** `W.TRACE.QCFIGE`, the transport of the evolution: the line's data built from the modal evolution (`evolveX`, `evolveV`) by P2.6 and P2.7 solve the line's equation.
- **Caller's use:** `y τ`, `z τ` from P2.7 and P2.6 applied to `evolveX`, `evolveV` of the root at each `τ`; the local bound from T5 (the energy is constant) with P2.1 and P2.5; the oscillator equations from the derivative of `evolveMode` (Mathlib's `HasDerivAt.cos`, `HasDerivAt.sin`).
- **Textbook:** convergence of the eigenfunction expansion of a weak solution (Evans, section 7.2; Brezis, section 10.3).
- **Difficulty:** medium. `∫₀ᴸ y(t) φ = Σ (L/2) bₙ(y(t)) bₙ(φ)` (P2.1); the series of derivatives converges uniformly near `τ₀`, because its tail is at most `(L/2)(Σ bₙ(z(t))²)^{1/2}(Σ_{n>N} bₙ(φ)²)^{1/2}` and `Σ bₙ(z(t))² ≤ (2/L) M` (Bessel, from P2.1); likewise for the second equation with `bₙ(bφ″ − cφ) = −(b(nπ/L)² + c) bₙ(φ)` (P2.3 with P2.2); then `hasDerivAt_of_tendstoUniformlyOn`. A crude Weierstrass bound does not suffice for the second equation (`(nπ/L)² bₙ(φ)` is square summable, not always summable, for `φ` of class `C²`), hence the tail estimate.

## 5. Not pure mathematics (it stays with Claude)

- **Candidate 5's action as a physical selection.** `S = (α/2) ∫∫ (|u̇|² − v²|u′|² − Ω₀²|u|²)` on the two components, written in the root's vocabulary (`Trial`, `Field`), with `0 < Ω₀` labelled EXPLANATION (an alternative action, SEL-01, as REV-LEAN-P1 records). Its identity with `quadIntegral` per component is an unfolding; the choice of the action is the physics.
- **The fixed ends** as the boundary condition of the variations and of the line's data (SEL-01's P3 and P6).
- **The energy of candidate 5** as `(α/2) ∫ (|w|² + v²|u′|² + Ω₀²|u|²)`, "including the potential energy of the wave" (SEL-01, candidate 5): the reading of the energy is a definition of the physics; its identity with the modal energy is P2.1 with P2.5.
- **The modal reading:** `μ = αL/2`, `X n = bₙ(u₀)`, `V n = bₙ(w₀)` as "the modes"; P6 as the preparation class (UNTRACED, OPL-0149; its identification as the energy completion of the smooth fixed-end data is DERIVED, by these lemmas).
- **The line's free evolution** defined through the modal one, and the targets T1 to T9 of `FormTargets` restated on the line's data, in the root's vocabulary.

None of these needs a premise beyond those LEAN-P1 already labels. They depend on the theory's own reading of the charge space (an attribute as a standing wave), so question 2 of the division is "yes" for them; under section 4a of the division Codex may still draft them, with one Claude check. The brief keeps them with the Claude writer.

## 6. What stays with the Claude writer: the physics step of each piece, once its lemmas exist

- **Piece 1 (closes LEAN-P1 section 3, point 2).** Define candidate 5's action on two `Field`s (the sum of two `quadIntegral`s, as `electricAction_eq`); state stationarity under every variation vanishing on the boundary of `[0, T] × [0, L]`; P1.4 per component (other component's variation `Trial.zero`) gives `ü = v²u″ − Ω₀²u` on the open rectangle, and by continuity on the closed one. Separated solutions `u = X(τ) f(ξ)`: P1.5, then `Pilot.Closed.dirichlet_spectrum_interval_goal_closed` (after `Set.EqOn.of_subset_closure` from `Ioo 0 L` to `Icc 0 L`) gives `f = C sin(nπξ/L)` and `X″ = −restSpectrum v L Ω₀ n ^ 2 · X`; `harmonic_classification` gives `X`. Then `restSpectrum` is the spectrum of the equation derived from the action, and `electric_form_not_unique`'s docstring sentence "the derivation of that equation from its action is not in Lean" is retired. The Form's `electric_euler` is the instance `Ω₀ = 0`.
- **Piece 2 (closes LEAN-P1 section 3, point 3).** Into: for `(u₀, w₀)` in P6, the modal data `X n = (bₙ(u₀₁), bₙ(u₀₂))`, `V n = (bₙ(w₁), bₙ(w₂))` have `FiniteEnergy μ ω X V`, and `(α/2) ∫ (|w₀|² + v²|u₀′|²) = spectralEnergy μ (om v L) X V` (P2.1, P2.5; for candidate 5 with the term in `Ω₀²`, `restSpectrum`), and `α ∫ ε(u₀, w₀) = spectralJ μ X V` (P2.1, P2.0). Onto: every `ModalState` is such data (P2.6, P2.7). One to one: P2.8, P2.9. Evolution: the line's free evolution is the data of `evolveX`, `evolveV` (P2.6, P2.7); it is a weak solution (P2.11), and every weak solution with the same initial data is it (P2.10, `harmonic_classification`, P2.8, P2.9); so T5 on modal data is T5 on the line's data (energy and turning kept). The targets on the line's data follow from `FormTargets` on modal data through this identification; T8 is read on the modal data as before. A.12 (`C¹` data) is then an instance.
- **Framing (rule 14).** The only meeting points with established physics are textbook ones: with constant coefficients, P1.4 is the textbook Euler–Lagrange equation of a string with a uniform restoring term, and P2.10 with P2.11 is the textbook modal solution of the wave equation with zero ends. The Claude writer states each as a bridge (the textbook result, its domain: constant coefficients, fixed ends, finite energy) and says what the general statements add (P1.4: a weight `b` of time and a weight `c` of time and place; P2.10, P2.11: the whole energy space, both directions). Nothing here concludes against a textbook result.

## 7. REV-LEAN-P1's four optional cores (`docs\space-charge\reviews\REV-LEAN-P1.md`, section 7, item 12)

- **(a) "candidate 5's equation `ü = v²u″ − Ω₀²u` and its modal energy from its action":** the same as piece 1 (the equation: P1.1 to P1.5) together with P2.1 and P2.5 (the modal energy, with the weights `α`, `αv²`, `αΩ₀²`). Written here.
- **(b) "`W.TRACE.QCFIGE`, modal data as the line's data of finite energy":** the same as piece 2. Written here.
- **(c) "the square root of the energy is a norm of summable modal data (homogeneity and the triangle inequality)":** overlaps in part. P2.1 with P2.5 makes the line's energy the square of a weighted `ℓ²` norm of the modal data, and the line's `‖w₀‖₂² + v²‖u₀′‖₂²` the square of a norm on `H¹₀ × L²`; the homogeneity and the triangle inequality on the summable modal data themselves are a statement about weighted `ℓ²` (Mathlib's `lp` has both: the instance `lp.normedAddCommGroup`, `Analysis/Normed/Lp/lpSpace.lean`, for `1 ≤ p`), not written here.
- **(d) "the free evolution under a rate that changes along the interval, `τ_Q = ∫ f dt`, only if a document needs it":** no overlap. P2.10 and P2.11 are for constant `b`, `c`. P1.1 to P1.4 allow a weight `b` of time in the equation (as the root's `action` does), but not the modal evolution under it. Not written.

## 8. Findings for the controlling session

1. **The root's narrower forms are instances (the G2 search, as REV-LEAN-P1 did for c5).** `euler_fixed`, `euler_core`'s fixed-end use and `electric_euler` are P1.4 with `c = 0` (and `t₀ = 0`); `Pilot.Proof.MA.sine_parseval` is P2.1 with `f = h` continuous (and the index `n + 1` on ℕ moved to ℕ+); `Pilot.Proof.MA.cosine_parseval` is P2.4 with `g = h` continuous of mean zero; A.12 (`Pilot.Closed.electric_modal_identification_goal_closed`) is P2.1 with P2.5 (a `C¹` function with zero ends is in `H¹₀`, and its derivative is `deriv`). Whether they are re-pointed to the general statements once proved is the project manager's (the instance requirement of THEORY_COMMON section 4).
2. **The root's `eq_zero_of_pairings` is P1.3's fact in the root's vocabulary** (time bumps `bump p q` on `[0, T]`, `C¹` spatial tests with a class `Adm`), in a physics file (`Variation.lean`'s module docstring names the spaces). P1.3 is the Mathlib-only form for every rectangle; it is not weaker for any caller of the root's (the root's callers supply products of smooth bumps).
3. **P1's weights are wider than candidate 5 needs, at no cost:** `b` may depend on time (the root's `action` has `c₂ τ`, used by the receiver of G) and `c` on time and place; P1.5 allows `b`, `c` of time. Nothing is lost for the caller.
4. **`H¹₀` is a definition here (P2.D3),** because Mathlib has no Sobolev space on an interval. The definition is the textbook characterization (absolutely continuous with square-integrable derivative, zero ends); the caller's P6 is read through it. If Mathlib later gains `H¹₀` on intervals, the equivalence is one lemma.
5. **The weak form carries the zero ends (P2.D4).** Tests with `φ(0) = φ(L) = 0` and free `φ′` at the ends; SEL-01's "There is no endpoint evaluation of a general `L²` velocity in this proof" holds: no statement evaluates `z` at an end.
6. **P2.11 needs a local `L²` bound, P2.10 does not.** For the caller the bound is the constant energy (T5). The uniqueness of the evolution (P2.10) holds for every weak solution, bounded or not.
7. **Nothing here is weaker than its caller needs.** Where a lemma is wider than its caller (items 1 and 3), the caller may use it as is.

## 9. The order for Codex (two runs at once: `LEAN\patterns_codex` and `LEAN\patterns_codex2`)

Within a run, the lemmas go in the order listed; the two runs of a batch share no lemma and neither needs the other's result. Each run gets its group's definitions.

| Batch | Run in `patterns_codex` | Run in `patterns_codex2` | Waits on |
|---|---|---|---|
| 1 | Piece 1: P1.1, P1.2, P1.3, P1.4, P1.5 (definition `quadIntegral`) | Piece 2's foundations: P2.0, P2.1, P2.2, P2.3, P2.4, P2.10 (definitions `sineCoeff`, `cosineCoeff`, `MemH10`, `IsWeakSol`) | nothing |
| 2 | Piece 2's identities, uniqueness and converse evolution: P2.5, P2.8, P2.9, P2.11 | Piece 2's Riesz–Fischer: P2.6, P2.7 | batch 1's right run (P2.5 on P2.2, P2.4; P2.8 on P2.1; P2.9 on P2.0, P2.8; P2.11 on P2.1, P2.2, P2.3; P2.7 may use P2.2) |

Piece 1 and piece 2 share nothing: piece 1 can also run alone, at any time.

## 10. Hashes, checks, files

- **The hash.** sha256 of the UTF-8 bytes of the text from `theorem` to just before the first `:=` after it (the space before `:=` included; line ends LF as in the scratch files, no CR); for a `def`, from `def` through the last character of its body. Program: `docs\space-charge\reviews\math_for_codex_2\hash_statements.py` (the model's, copied; only its docstring differs), run as `python -I -B -X utf8 hash_statements.py .` in that folder; it writes `STATEMENTS_SHA256.txt` and `STATEMENTS.md`. This file is assembled from `MATH_FOR_CODEX_2.template.md` by `build_md.py` (the model's, copied; only the file names differ), which copies each statement and each file context byte for byte from the scratch files and checks every hash again.
- **Elaboration.** `lake env lean <file>` in `LEAN\patterns` on each of the two scratch files, one at a time (19:18 to 19:20 PST, while LEAN-FIX-16-17 built in `gemini`): no error, no warning other than `declaration uses 'sorry'` (one per theorem: 5 in `P1_Stationary.lean`, 12 in `P2_SineModes.lean`, 17 in all); both exit 0, on the first run. Log: `docs\space-charge\reviews\math_for_codex_2\ELABORATION_LOG.txt`. `lake` also printed, before each file, nine warnings that the dependency repositories under `.lake\packages` (mathlib, plausible, LeanSearchClient, importGraph, proofwidgets, aesop, Qq, batteries, Cli) have local changes; these are messages of `lake` about the root's packages, not of the scratch files, and the log filters them out (said here so that nothing is hidden). An earlier run of `P1_Stationary.lean` (18:59) also exited 0; its output went to a temporary file outside `C:\physics\`, which was not read, so the logged run is the one above.
- **Files.** `docs\space-charge\reviews\math_for_codex_2\P1_Stationary.lean`, `P2_SineModes.lean`, `hash_statements.py`, `build_md.py`, `MATH_FOR_CODEX_2.template.md`, `STATE_LINE.txt`, `STATEMENTS_SHA256.txt`, `STATEMENTS.md`, `ELABORATION_LOG.txt`; this file. Nothing else was written. No file in `LEAN\gemini\` or in either Lean root was written or built; no `lake build` was run; no Downloads folder was opened.
- **Missing on this laptop.** THEORY_COMMON's read-first list names the article template; it is not on this laptop and was not looked for elsewhere.
- **References.** The book references are given from memory, not read off the books here. The section and theorem numbers (Brezis 8.2, 8.10, 8.12, sections 8.6 and 10.3; Rudin 4.17, 4.18; Evans 7.2 and 8.1.2; Gelfand and Fomin chapters 1 and 7; Strauss 4.1 and chapter 5; Folland chapters 2 and 3) should be checked against the editions before a document cites them. They tell a prover where the proof is; no statement rests on them.
- **Namespace.** Every declaration is in `MathForCodex2` (scratch); its place in a file of mathematics in the library is the controlling session's choice (the division: "placed in a file of mathematics, never in a physics file").

## 11. Premise table, law list, gate

- **Premise table.** Every statement here is mathematics (DEFINITION, or a theorem of analysis on intervals and rectangles). No physical premise, no law, no IMPORT. The physics readings of section 5 rest on: candidate 5's action (`0 < Ω₀`, EXPLANATION, SEL-01), the Form's constants (`0 < L, α, v`, values not fixed), P3's fixed ends, P6 (UNTRACED, OPL-0149) for the preparation class, `μ = αL/2` (P6 on the Form, UNTRACED), as LEAN-P1 and REV-LEAN-P1 label them.
- **Unreviewed laws and imports these statements rest on:** none.
- **Gate (PROOF_GATE.md).** G1: each lemma names its caller and step (sections 3 and 4): LEAN-P1 section 3, points 2 and 3; SEL-01 §1 and §2, line 13. G2: Mathlib and the root searched (section 1); none of the 17 is on file in this generality; the root's narrower forms are instances (section 8, item 1). G3: GENERAL for all: every rectangle and interval length, every mode `n ≥ 1`, every `a ≠ 0`, every continuous weight `b` and `c` (P1), every pair of constants `b`, `c` (P2.10, P2.11), every function of the class; no approximation (no truncated series: every sum is an exact `HasSum`), no chosen number (the `2`, `π`, `L/2` are produced by the mathematics; the order `2` of `C²` is the number of derivatives a statement needs). G4: no place singled out: `[0, L]` is the interval the statement is about, with every `L > 0`, and no hypothesis or conclusion is confined to a region named by the length L of the physics. G5: none answers one objection. G6: none is weaker than its caller's need (section 8, item 7). G7: each is used by a caller or by a lemma that is (sections 3 and 4). G8: N = 17 new general statements of mathematics, S = 0, W = 0, T = 0. G9: no physics proof for a lemma of mathematics; the physics proofs are the Claude writer's (section 6). G10: the freezing review should carry G1 to G9 and give GENERAL or SPECIFIC for each.
