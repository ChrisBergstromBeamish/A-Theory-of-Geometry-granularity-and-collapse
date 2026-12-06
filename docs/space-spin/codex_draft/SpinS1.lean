import Mathlib
import Pilot.MF.Splits
import Patterns.Finite.Algebra
import Patterns.Analysis.Spin
import Patterns.Analysis.Inertia
import InternalWaveSpeed.WholeEnergy

/-!
# `space-spin` · S1 `round_character_harmonics` and S2 `spin_modal_waves` (draft by a Claude agent
in Codex's place, msg_776; corrected by FIX-DRAFT-SPACE-SPIN on 6 December 2026 with C1 to C15 of
`docs\space-spin\reviews\CHECK-DRAFT-SPACE-SPIN.md`; corrected by FIX-SPIN-BRIDGE on 6 December
2026 with CB1 to CB9 of `docs\space-spin\reviews\CHECK-SPIN-BRIDGE.md`, whose Lean B3 to B6 is
carried into the section "The bridge")

The spin space `K_S`: the standing waves on its Form, the round three-sphere `S³ ≅ SU(2)` with one
complex value at each point, on every winding `k`, and how a turn acts on them.

## The approach, and why

The specification's note: S1 "needs a Laplacian on S³ defined in Lean first; mathlib has none".
Chosen: the embedding `S³ ⊂ ℂ² ≅ ℝ⁴` with

* **DEFINED** `roundLaplacian F z = Σ_{a=1}^{3} (d²/dt²) F(cos t·z + sin t·V_a(z)) |_{t=0}`, where
  `V_a(z)` is the first column of `U(z)·(iσ_a)` (`turnFrame`, `turnFrame_eq_right_translation`).

The definition names no polynomial, no degree and no eigenvalue; it acts on every function (on a
function not twice differentiable along the circles, Lean's `deriv` gives 0 by convention; every
theorem that reads Δ_K as the Laplacian has a polynomial or C^∞ function). Proved about it: the
three velocities are orthonormal and tangent at every point of `S³` (`turnFrame_orthonormal`); each
circle stays on `S³` (`greatCircle_S3`); its speed is 1 and its acceleration −γ(t) is normal to `S³`
(not Lean statements: both follow from `turnFrame_orthonormal` and γ'' = −γ), so these are the
unit-speed geodesics of the round unit `S³`, and the definition is the trace of the Hessian along an
orthonormal frame of geodesics. Each circle is `U(z)·exp(t·iσ_a)` (`greatCircle_eq_right_translation`,
`oneParam_add`), so the definition is also the Casimir `Σ_a X_a²` of the left-invariant fields of
`SU(2)` with the generators iσ_a: −Δ_K = 4Σ_a J_a², J_a = σ_a/2, so ℓ(ℓ + 2) = 4j(j + 1) (the
brief's second route; one definition carries both). The Hopf chart carries GEO-S-1's metric
`dη² + cos²η dα² + sin²η dβ²` (`hopf_chart_metric`). Not formalized: the identity with the
Laplace–Beltrami operator of that metric (Mathlib has no Laplace–Beltrami operator; the check's R1
confirms the equality at every one of 50 digits on five non-polynomial functions), and the Casimir
identity. Formalized: the derived radial formula `Δ_K = |z|²Δ_{ℝ⁴} − E(E + 2)` on polynomials
(`roundLaplacian_polyFun`, `euclidLaplacian_polyFun`), and, for every function twice differentiable
at a point of `S³`, `Δ_K F = Δ_{ℝ⁴} F − D²F(z)(z, z) − 3 DF(z) z` with Mathlib's Laplacian of `ℝ⁴`
(`roundLaplacian_eq_ambient`). The hypothesis that `z` is on `S³` is needed: the identity holds on
`S³` and fails off it (R1 of CHECK-SPIN-BRIDGE).

**One round Laplacian (C2 of the check).** The frozen goal's carrier and operator are the Pilot's
(`Pilot.MF.Carrier.SmoothRightChar`, `Pilot.MF.Carrier.negRoundLap`, built from Mathlib's Laplacian
of `ℝ⁴`). On that carrier, at every point of `S³`, `−Δ_K` is the Pilot's operator
(`roundLaplacian_eq_negRoundLap`, proved), and the section "The bridge" carries this file's results
over to it. The Pilot's leaf `round_carrier_closed` is proved there (`B5d_round_carrier_closed`), and
the frozen goal on the Pilot's carrier as a type holds exactly when GAP 1 does
(`B6c_goal_iff_gap1`, `B6d_goal_iff_draft_gap`).

Why this route: the eigenvalue `ℓ(ℓ + 2)` is then a theorem, not a definition, for every degree and
every winding; its proof needs only one-variable derivatives of polynomials along curves (a chain
rule proved here by induction on `MvPolynomial`); and the turn invariance holds for every function,
with no smoothness, because the frame is carried along by `SU(2)` (`act_turnFrame`).

## Labels

DERIVED marks a mathematical implication from the named hypotheses. The Form (`K_S = SU(2) ≃ S³`,
round, GEO-S-1 to S-3, A1) is UNTRACED (selected, no selector yet: S6); every theorem below is a
statement about this Form and uses no physical premise inside its proof. The wave law
`Φ_ττ = Ω_S²Δ_KΦ` (3.1: the spin Form's premise A3 (the action S_S, GEO-S-3), UNTRACED; not axiom A3
of conservation (A3.1 to A3.4), which this draft does not use; its variation IMPORT) appears only as
the conclusion of `separated_wave`. S-POS (OPL-0179, UNTRACED) is the named hypothesis `hSPOS` of
`spin_mode_relations`, and it enters `spin_modal_minimum` through its hypothesis `hA`. The modal
energy and action expressions are those of GRN-40 / 3.3 (the spin Form's premise A3 (the action
S_S, GEO-S-3), UNTRACED; not axiom A3 of conservation (A3.1 to A3.4), which this draft does not
use). M1 (OPL-0177, UNTRACED; GEO-S-5) is the reading of `turnMat n θ` as the element a turn of a
body acts by; the statements are about these elements as mathematics. Nothing here is general
relativity, and no line compares with it.

## Gate (G8)

As checked (C11 of the check): two cards drafted: S1, and S2 at the level of the modes. 102
declarations: 42 general statements, 49 steps inside proofs, 6 instances with no chosen number
(`turn_invariant_is_constant`, `spin_inertia_zero_iff`, `spin_modal_minimum`,
`spin_energy_zero_winding`, `full_turn_sign_winding`, `round_character_spectrum_poly`), W = 2
(`doublet_test` at (p, q) = (0, 1), `constant_test` at ℓ = 0: the card's tests, each waiting for the
author's yes by name before it enters a document), S = 2 flagged (`axial_projection`,
`axial_weight_range`: the third axis, C4), T = 0, 1 GAP.

Added by FIX-DRAFT-SPACE-SPIN: 37 theorems and lemmas. General statements (10):
`full_turn_sign_character` (K1), `circle_second_deriv_C2`, `roundLaplacian_eq_ambient`,
`radial_derivs_zero`, `roundLaplacian_eq_negRoundLap` (the bridge), `negRoundLap_eigen_iff`,
`rayExt_smoothRightChar`, `pilot_round_character_existence`, `pilot_exhaustion_poly`,
`smoothExhaustion_iff_pilot`. Instances with no chosen number (2): `full_turn_sign_harmonicPiece`
(of K1), `pilot_leftTurn_eigen` (of `leftTurn_eigen`). The two directions of GAP 1's equivalence
(2): `smoothExhaustion_of_pilot`, `pilotExhaustion_of_smooth`. Steps inside proofs (23): the rest.
S = 0, W = 0, T = 0 added; no GAP added (`SmoothExhaustion` and `PilotSmoothExhaustion` are
definitions: GAP 1 in its two forms). One statement changed, stronger: `constant_test` (the
conjunct "character `0`" added, C5; its proof is K3's).

Added by FIX-SPIN-BRIDGE (CHECK-SPIN-BRIDGE's B3 to B6, statements and proofs word for word; the
namespace `SpaceSpin.CheckBridge` dropped, names kept): 27 theorems and lemmas, 7 definitions
(`leftTurnE`, `rotE`, `twoE`, `PCar`, `PCar.mk`, `PL`, `zeroAt0`) and 2 instances (`Zero`, `SMul ℝ`
on `PCar k`). General statements (7): `B3a_turn_in_carrier`, `B4a_laplacianWithin_rot`,
`B4b_negRoundLap_char`, `B5a_laplacianWithin_punctured`, `B5b_laplacian_zero_of_degree_zero`,
`B5d_round_carrier_closed`, `B6c_goal_iff_gap1`. Instance with no chosen number (1):
`B3b_pilot_turn_eigen` (of `leftTurn_eigen`, in the Pilot's form). The equivalence (1):
`B6d_goal_iff_draft_gap` (`B6c_goal_iff_gap1` with `smoothExhaustion_iff_pilot`). Steps inside
proofs (18): the rest. S = 0, W = 0, T = 0 added; no GAP added; GAP 6 closed. No statement changed.

## GAPs (`sorry` only in the first)

* S1 (ii), exhaustion on the smooth functions: `round_character_spectrum_smooth_exhaustion`
  (stated, `sorry`; proved on the polynomial functions). Its form on the frozen goal's carrier,
  `PilotSmoothExhaustion`, is the same statement (`smoothExhaustion_iff_pilot`, proved). At full
  strength: the frozen goal `round_character_spectrum_goal` on the Pilot's carrier as a type holds
  exactly when GAP 1 does (`B6c_goal_iff_gap1`, `B6d_goal_iff_draft_gap`, proved).
* S1 (iii), the identification of the geometric eigenspace with the harmonic piece (the leaf
  `rcm_identification`); S1 (iv), completeness; S1 (v), "once each", irreducible, unitary;
  S2 (i), (ii) for the whole wave Φ (the K_S instance of `object-geometry` c3): comments at the end
  of the file, not Lean statements (their carriers, the `L²` space of `S³` and the energy domain,
  are not built here).

Closed (formerly GAP 6, by CB3 of CHECK-SPIN-BRIDGE): the frozen goal on the Pilot's carrier as a
type is GAP 1 and nothing else. `round_carrier_closed` is proved (B5d of CHECK-SPIN-BRIDGE).
Existence on that carrier as a type is proved (B6a). `round_character_spectrum_goal PCar PL ↔
PilotSmoothExhaustion ↔ SmoothExhaustion` (B6c, B6d). At the origin, Mathlib's Laplacian within
`{y ≠ 0}` is its Laplacian (B5a), and it is 0 there on every degree-zero function (B5b).

STOPs: none.
-/

set_option linter.unusedSimpArgs false
set_option linter.unusedTactic false
set_option linter.unreachableTactic false

open MvPolynomial

namespace SpaceSpin

noncomputable section

/-- The variables `z₁, z₂` (`Sum.inl`) and `z̄₁, z̄₂` (`Sum.inr`) of a polynomial in `z, z̄`. -/
abbrev Var := Fin 2 ⊕ Fin 2

/-! ## The calculus: polynomials along curves (mathematics) -/

/-- Chain rule for a polynomial along a curve, for every polynomial and every curve. DERIVED. -/
theorem hasDerivAt_eval_curve (x x' : ℝ → Var → ℂ)
    (hx : ∀ j t, HasDerivAt (fun s => x s j) (x' t j) t) (P : MvPolynomial Var ℂ) (t : ℝ) :
    HasDerivAt (fun s => eval (x s) P) (∑ j, eval (x t) (pderiv j P) * x' t j) t := by
  induction P using MvPolynomial.induction_on with
  | C a =>
    simp only [eval_C, pderiv_C, map_zero, zero_mul, Finset.sum_const_zero]
    exact hasDerivAt_const t a
  | add p q hp hq =>
    simp only [map_add, add_mul, Finset.sum_add_distrib]
    exact hp.add hq
  | mul_X p n hp =>
    have h := hp.mul (hx n t)
    convert h using 1
    · funext s; simp
    · simp only [pderiv_mul, pderiv_X, map_add, map_mul, eval_X, add_mul, Finset.sum_add_distrib,
        Pi.single_apply]
      congr 1
      · rw [Finset.sum_mul]
        refine Finset.sum_congr rfl fun j _ => by ring
      · simp [mul_comm]

/-- Second derivative of a polynomial along a curve, for every polynomial and every curve with
two derivatives. DERIVED. -/
theorem deriv_deriv_eval_curve (x x' x'' : ℝ → Var → ℂ)
    (hx : ∀ j t, HasDerivAt (fun s => x s j) (x' t j) t)
    (hx' : ∀ j t, HasDerivAt (fun s => x' s j) (x'' t j) t) (P : MvPolynomial Var ℂ) (t : ℝ) :
    deriv (deriv fun s => eval (x s) P) t =
      ∑ j, ∑ k, eval (x t) (pderiv k (pderiv j P)) * x' t k * x' t j +
        ∑ j, eval (x t) (pderiv j P) * x'' t j := by
  have h1 : deriv (fun s => eval (x s) P) = fun s => ∑ j, eval (x s) (pderiv j P) * x' s j :=
    funext fun s => (hasDerivAt_eval_curve x x' hx P s).deriv
  rw [h1]
  have h2 : HasDerivAt (fun s => ∑ j, eval (x s) (pderiv j P) * x' s j)
      (∑ j, ((∑ k, eval (x t) (pderiv k (pderiv j P)) * x' t k) * x' t j +
        eval (x t) (pderiv j P) * x'' t j)) t := by
    apply HasDerivAt.fun_sum
    intro j _
    exact (hasDerivAt_eval_curve x x' hx (pderiv j P) t).mul (hx' j t)
  rw [h2.deriv, Finset.sum_add_distrib]
  congr 1
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [Finset.sum_mul]

local notation "cj" => starRingEnd ℂ

/-! ## S1 · the Form and its Laplacian (definitions) -/

/-- The unit round three-sphere in `ℂ² ≅ ℝ⁴` (GEO-S-1; `K_S = SU(2) ≃ S³`, 3.1). -/
def S3 (z : Fin 2 → ℂ) : Prop := Complex.normSq (z 0) + Complex.normSq (z 1) = 1

/-- The quaternionic partner `J z = (−z̄₂, z̄₁)`. -/
def jPartner (z : Fin 2 → ℂ) : Fin 2 → ℂ := ![-(cj (z 1)), cj (z 0)]

/-- The three tangent vectors at `z`: the first columns of `U·(iσ₁)`, `U·(iσ₂)`, `U·(iσ₃)`. -/
def turnFrame (z : Fin 2 → ℂ) : Fin 3 → Fin 2 → ℂ :=
  ![fun i => Complex.I * jPartner z i, fun i => -(jPartner z i), fun i => Complex.I * z i]

/-- The great circle through `z` with velocity `V`. -/
def greatCircle (z V : Fin 2 → ℂ) (t : ℝ) : Fin 2 → ℂ :=
  fun i => (Real.cos t : ℂ) * z i + (Real.sin t : ℂ) * V i

/-- **DEFINITION: the round Laplacian `Δ_K`**, the sum of the second derivatives of `F` along the
three great circles through `z` whose velocities are `V_a(z)`. Each circle stays on `S³`
(`greatCircle_S3`); its speed is 1 and its acceleration −γ(t) is normal to `S³` (not Lean
statements: both follow from `turnFrame_orthonormal` and γ'' = −γ), so these are the unit-speed
geodesics of the round unit `S³` and the definition is the trace of the Hessian along an orthonormal
frame of geodesics; it is also the Casimir of `SU(2)` with the generators iσ_a: −Δ_K = 4Σ_a J_a²,
J_a = σ_a/2, so ℓ(ℓ + 2) = 4j(j + 1) (neither identity is formalized). It acts on every function (on
a function not twice differentiable along the circles, Lean's `deriv` gives 0 by convention; every
theorem that reads Δ_K as the Laplacian has a polynomial or C^∞ function). On the frozen goal's
carrier, at every point of `S³`, it is minus the Pilot's operator (`roundLaplacian_eq_negRoundLap`,
proved). -/
def roundLaplacian (F : (Fin 2 → ℂ) → ℂ) (z : Fin 2 → ℂ) : ℂ :=
  ∑ a : Fin 3, deriv (deriv fun t : ℝ => F (greatCircle z (turnFrame z a) t)) 0

/-- The point `(z₁, z₂, z̄₁, z̄₂)` at which a polynomial in `z` and `z̄` is evaluated. -/
def pt (z : Fin 2 → ℂ) : Var → ℂ := Sum.elim z (fun i => cj (z i))

/-- The function `z ↦ P(z, z̄)`. -/
def polyFun (P : MvPolynomial Var ℂ) (z : Fin 2 → ℂ) : ℂ := eval (pt z) P

/-- Euler's operator `Σ_j X_j ∂_j`. -/
def eulerOp : MvPolynomial Var ℂ →ₗ[ℂ] MvPolynomial Var ℂ :=
  ∑ j : Var, (LinearMap.mulLeft ℂ (X j : MvPolynomial Var ℂ)) ∘ₗ (pderiv j).toLinearMap

lemma eulerOp_apply (P : MvPolynomial Var ℂ) : eulerOp P = ∑ j : Var, X j * pderiv j P := by
  simp [eulerOp]

lemma harmOp_apply (P : MvPolynomial Var ℂ) :
    Pilot.MF.Carrier.harmOp P = ∑ i : Fin 2, pderiv (Sum.inl i) (pderiv (Sum.inr i) P) := by
  simp [Pilot.MF.Carrier.harmOp]

lemma pt_greatCircle (z V : Fin 2 → ℂ) (t : ℝ) :
    pt (greatCircle z V t) = fun j => (Real.cos t : ℂ) * pt z j + (Real.sin t : ℂ) * pt V j := by
  funext j
  rcases j with i | i
  · simp [pt, greatCircle]
  · simp only [pt, greatCircle, Sum.elim_inr, map_add, map_mul, Complex.conj_ofReal]

/-! ## S1 · the round Laplacian of every polynomial -/

/-- Second derivative of a polynomial along `t ↦ cos t·u + sin t·v` at `t = 0`. DERIVED. -/
theorem circle_second_deriv (u v : Var → ℂ) (P : MvPolynomial Var ℂ) :
    deriv (deriv fun t : ℝ => eval (fun j => (Real.cos t : ℂ) * u j + (Real.sin t : ℂ) * v j) P) 0 =
      ∑ j, ∑ k, eval u (pderiv k (pderiv j P)) * v k * v j - ∑ j, eval u (pderiv j P) * u j := by
  have hx : ∀ j t, HasDerivAt (fun s : ℝ => (Real.cos s : ℂ) * u j + (Real.sin s : ℂ) * v j)
      (((-Real.sin t : ℝ) : ℂ) * u j + ((Real.cos t : ℝ) : ℂ) * v j) t := fun j t =>
    ((Real.hasDerivAt_cos t).ofReal_comp.mul_const (u j)).add
      ((Real.hasDerivAt_sin t).ofReal_comp.mul_const (v j))
  have hx' : ∀ j t, HasDerivAt (fun s : ℝ => ((-Real.sin s : ℝ) : ℂ) * u j + ((Real.cos s : ℝ) : ℂ) * v j)
      (((-Real.cos t : ℝ) : ℂ) * u j + ((-Real.sin t : ℝ) : ℂ) * v j) t := fun j t =>
    ((Real.hasDerivAt_sin t).neg.ofReal_comp.mul_const (u j)).add
      ((Real.hasDerivAt_cos t).ofReal_comp.mul_const (v j))
  rw [deriv_deriv_eval_curve (fun t j => (Real.cos t : ℂ) * u j + (Real.sin t : ℂ) * v j)
    (fun t j => ((-Real.sin t : ℝ) : ℂ) * u j + ((Real.cos t : ℝ) : ℂ) * v j)
    (fun t j => ((-Real.cos t : ℝ) : ℂ) * u j + ((-Real.sin t : ℝ) : ℂ) * v j) hx hx' P 0]
  simp only [Real.cos_zero, Real.sin_zero, Complex.ofReal_one, Complex.ofReal_zero, neg_zero,
    Complex.ofReal_neg, one_mul, zero_mul, add_zero, zero_add]
  have e : (fun j => u j) = u := rfl
  simp only [e, mul_neg, neg_mul, one_mul, Finset.sum_neg_distrib]
  ring

/-- The pair indicator: `1` on `(z_i, z̄_i)` and `(z̄_i, z_i)`, else `0`. -/
def pairInd : Var → Var → ℂ
  | Sum.inl i, Sum.inr i' => if i = i' then 1 else 0
  | Sum.inr i, Sum.inl i' => if i = i' then 1 else 0
  | _, _ => 0

/-- The frame's second moment: `Σ_a v^a_k v^a_j = −u_k u_j + 2|z|² δ_pair(k, j)` for every `z`. -/
theorem frame_moment (z : Fin 2 → ℂ) (k j : Var) :
    ∑ a : Fin 3, pt (turnFrame z a) k * pt (turnFrame z a) j =
      -(pt z k * pt z j) + 2 * (z 0 * cj (z 0) + z 1 * cj (z 1)) * pairInd k j := by
  rcases k with i | i <;> rcases j with i' | i' <;> fin_cases i <;> fin_cases i' <;>
    simp [pt, turnFrame, jPartner, pairInd, Fin.sum_univ_three] <;> ring_nf <;>
    simp [Complex.I_sq] <;> ring


/-- **The round Laplacian of every polynomial in `z, z̄`**, at every point `z`:
`Δ_K P = 4|z|²·(ΔP/4) − E(E P) − 2E P`, with `E` Euler's operator and `ΔP/4 = harmOp P`. -/
theorem roundLaplacian_polyFun (P : MvPolynomial Var ℂ) (z : Fin 2 → ℂ) :
    roundLaplacian (polyFun P) z =
      4 * (z 0 * cj (z 0) + z 1 * cj (z 1)) * polyFun (Pilot.MF.Carrier.harmOp P) z -
        polyFun (eulerOp (eulerOp P)) z - 2 * polyFun (eulerOp P) z := by
  set u := pt z with hu
  set N := z 0 * cj (z 0) + z 1 * cj (z 1) with hN
  have hA : ∀ a : Fin 3, deriv (deriv fun t : ℝ => polyFun P (greatCircle z (turnFrame z a) t)) 0 =
      ∑ j, ∑ k, eval u (pderiv k (pderiv j P)) * pt (turnFrame z a) k * pt (turnFrame z a) j -
        ∑ j, eval u (pderiv j P) * u j := by
    intro a
    simp only [polyFun, pt_greatCircle]
    exact circle_second_deriv u (pt (turnFrame z a)) P
  unfold roundLaplacian
  simp only [hA]
  rw [Finset.sum_sub_distrib]
  have hswap : ∑ a : Fin 3, ∑ j, ∑ k, eval u (pderiv k (pderiv j P)) * pt (turnFrame z a) k *
      pt (turnFrame z a) j =
        ∑ j, ∑ k, eval u (pderiv k (pderiv j P)) * (-(u k * u j) + 2 * N * pairInd k j) := by
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun k _ => ?_
    rw [← frame_moment z k j, Finset.mul_sum]
    exact Finset.sum_congr rfl fun a _ => by ring
  rw [hswap]
  simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
  simp only [polyFun, eulerOp_apply, harmOp_apply, map_sum, map_mul, eval_X, pderiv_mul, pderiv_X,
    map_add]
  simp only [Fintype.sum_sum_type, Fin.sum_univ_two, pairInd, Pi.single_apply, Sum.inl.injEq,
    Sum.inr.injEq, reduceCtorEq, Fin.isValue]
  rw [pderiv_comm (Sum.inr 0) (Sum.inl 0), pderiv_comm (Sum.inr 1) (Sum.inl 1)]
  simp
  ring


lemma S3_iff (z : Fin 2 → ℂ) : S3 z ↔ z 0 * cj (z 0) + z 1 * cj (z 1) = 1 := by
  unfold S3
  rw [Complex.mul_conj, Complex.mul_conj, ← Complex.ofReal_add]
  norm_cast

/-- The real inner product of `ℝ⁴ ≅ ℂ²`. -/
def realInner (u v : Fin 2 → ℂ) : ℝ := ∑ i : Fin 2, (cj (u i) * v i).re

/-- The frame is orthonormal and tangent: at every `z` of the round three-sphere, `z, V₁, V₂, V₃`
are an orthonormal basis of `ℝ⁴`. -/
theorem turnFrame_orthonormal {z : Fin 2 → ℂ} (hz : S3 z) (a b : Fin 3) :
    realInner z (turnFrame z a) = 0 ∧
      realInner (turnFrame z a) (turnFrame z b) = (if a = b then 1 else 0) ∧
      realInner z z = 1 := by
  unfold S3 at hz
  simp only [Complex.normSq_apply] at hz
  refine ⟨?_, ?_, ?_⟩
  · fin_cases a <;> simp [realInner, turnFrame, jPartner, Fin.sum_univ_two, Complex.mul_re,
      Complex.mul_im] <;> ring
  · fin_cases a <;> fin_cases b <;> simp [realInner, turnFrame, jPartner, Fin.sum_univ_two,
      Complex.mul_re, Complex.mul_im] <;> first | linear_combination hz | ring
  · simp [realInner, Fin.sum_univ_two, Complex.mul_re]; linear_combination hz

/-- Every great circle through a point of the three-sphere with a unit tangent velocity stays on
the three-sphere. -/
theorem greatCircle_S3 {z V : Fin 2 → ℂ} (hz : S3 z) (hV : realInner V V = 1)
    (hzV : realInner z V = 0) (t : ℝ) : S3 (greatCircle z V t) := by
  unfold S3 at hz ⊢
  simp only [realInner, Fin.sum_univ_two, Complex.mul_re, Complex.conj_re, Complex.conj_im] at hV hzV
  simp only [Complex.normSq_apply] at hz ⊢
  simp only [greatCircle, Complex.add_re, Complex.add_im, Complex.mul_re, Complex.mul_im,
    Complex.ofReal_re, Complex.ofReal_im, zero_mul, sub_zero, add_zero]
  have hc := Real.sin_sq_add_cos_sq t
  linear_combination (Real.cos t ^ 2) * hz + (Real.sin t ^ 2) * hV +
    (2 * Real.cos t * Real.sin t) * hzV + hc

/-- `Δ_K F` at a point of the three-sphere depends only on the values of `F` on the three-sphere. -/
theorem roundLaplacian_congr {F G : (Fin 2 → ℂ) → ℂ} {z : Fin 2 → ℂ} (hz : S3 z)
    (hFG : ∀ w, S3 w → F w = G w) : roundLaplacian F z = roundLaplacian G z := by
  unfold roundLaplacian
  refine Finset.sum_congr rfl fun a _ => ?_
  have h := turnFrame_orthonormal hz a a
  have e : (fun t : ℝ => F (greatCircle z (turnFrame z a) t)) =
      fun t => G (greatCircle z (turnFrame z a) t) :=
    funext fun t => hFG _ (greatCircle_S3 hz (by simpa using h.2.1) h.1 t)
  rw [e]


/-- On the three-sphere, for every polynomial homogeneous of degree `ℓ`:
`Δ_K P = 4·harmOp P − ℓ(ℓ + 2)P`. -/
theorem roundLaplacian_homogeneous {P : MvPolynomial Var ℂ} {ℓ : ℕ} (hP : P.IsHomogeneous ℓ)
    {z : Fin 2 → ℂ} (hz : S3 z) :
    roundLaplacian (polyFun P) z =
      4 * polyFun (Pilot.MF.Carrier.harmOp P) z - (ℓ : ℂ) * ((ℓ : ℂ) + 2) * polyFun P z := by
  have hE : eulerOp P = ℓ • P := by rw [eulerOp_apply]; exact hP.sum_X_mul_pderiv
  rw [roundLaplacian_polyFun, (S3_iff z).1 hz, hE, map_nsmul, hE]
  simp only [polyFun, nsmul_eq_mul, map_mul, map_natCast]
  ring

/-- **The eigenvalue on every degree** (S1 (ii), its existence half, for every degree `ℓ` and every
harmonic polynomial): every polynomial in `z, z̄` homogeneous of degree `ℓ` with `harmOp P = 0`
gives `−Δ_K Y = ℓ(ℓ + 2) Y` at every point of the three-sphere. -/
theorem round_harmonic_eigen {P : MvPolynomial Var ℂ} {ℓ : ℕ} (hP : P.IsHomogeneous ℓ)
    (hH : Pilot.MF.Carrier.harmOp P = 0) {z : Fin 2 → ℂ} (hz : S3 z) :
    -roundLaplacian (polyFun P) z = (ℓ : ℂ) * ((ℓ : ℂ) + 2) * polyFun P z := by
  rw [roundLaplacian_homogeneous hP hz, hH]
  simp [polyFun]

/-- The four real coordinate directions of `ℝ⁴ ≅ ℂ²`. -/
def euclidDir : Fin 4 → Fin 2 → ℂ := ![![1, 0], ![Complex.I, 0], ![0, 1], ![0, Complex.I]]

/-- The Euclidean Laplacian of `ℝ⁴`: the sum of the second derivatives along the four real
coordinate lines. -/
def euclidLaplacian (F : (Fin 2 → ℂ) → ℂ) (z : Fin 2 → ℂ) : ℂ :=
  ∑ e : Fin 4, deriv (deriv fun t : ℝ => F (fun i => z i + (t : ℂ) * euclidDir e i)) 0

/-- `harmOp` is the Euclidean Laplacian of `ℝ⁴` divided by four: for every polynomial and every
point, `Δ_{ℝ⁴} P = 4·harmOp P`. So `harmOp P = 0` says exactly that `P` is harmonic on `ℝ⁴`. -/
theorem euclidLaplacian_polyFun (P : MvPolynomial Var ℂ) (z : Fin 2 → ℂ) :
    euclidLaplacian (polyFun P) z = 4 * polyFun (Pilot.MF.Carrier.harmOp P) z := by
  have hline : ∀ e : Fin 4, deriv (deriv fun t : ℝ => polyFun P (fun i => z i + (t : ℂ) * euclidDir e i)) 0 =
      ∑ j, ∑ k, eval (pt z) (pderiv k (pderiv j P)) * pt (euclidDir e) k * pt (euclidDir e) j := by
    intro e
    have hpt : ∀ t : ℝ, pt (fun i => z i + (t : ℂ) * euclidDir e i) =
        fun j => pt z j + (t : ℂ) * pt (euclidDir e) j := by
      intro t; funext j; rcases j with i | i
      · simp [pt]
      · simp only [pt, Sum.elim_inr, map_add, map_mul, Complex.conj_ofReal]
    simp only [polyFun, hpt]
    have hx : ∀ j t, HasDerivAt (fun s : ℝ => pt z j + (s : ℂ) * pt (euclidDir e) j)
        (pt (euclidDir e) j) t := fun j t => by
      simpa using ((hasDerivAt_id t).ofReal_comp.mul_const (pt (euclidDir e) j)).const_add (pt z j)
    have hx' : ∀ j t, HasDerivAt (fun _ : ℝ => pt (euclidDir e) j) ((fun _ _ => (0 : ℂ)) t j) t :=
      fun j t => hasDerivAt_const t _
    rw [deriv_deriv_eval_curve (fun t j => pt z j + (t : ℂ) * pt (euclidDir e) j)
      (fun _ j => pt (euclidDir e) j) (fun _ _ => 0) hx hx' P 0]
    simp
  unfold euclidLaplacian
  simp only [hline]
  have hmom : ∀ k j : Var, ∑ e : Fin 4, pt (euclidDir e) k * pt (euclidDir e) j = 2 * pairInd k j := by
    intro k j
    rcases k with i | i <;> rcases j with i' | i' <;> fin_cases i <;> fin_cases i' <;>
      simp [pt, euclidDir, pairInd, Fin.sum_univ_four] <;> norm_num
  have hswap : ∑ e : Fin 4, ∑ j, ∑ k, eval (pt z) (pderiv k (pderiv j P)) * pt (euclidDir e) k *
      pt (euclidDir e) j = ∑ j, ∑ k, eval (pt z) (pderiv k (pderiv j P)) * (2 * pairInd k j) := by
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun k _ => ?_
    rw [← hmom k j, Finset.mul_sum]
    exact Finset.sum_congr rfl fun a _ => by ring
  rw [hswap]
  simp only [polyFun, harmOp_apply, map_sum]
  simp only [Fintype.sum_sum_type, Fin.sum_univ_two, pairInd, Fin.isValue]
  rw [pderiv_comm (Sum.inr 0) (Sum.inl 0), pderiv_comm (Sum.inr 1) (Sum.inl 1)]
  simp
  ring

/-- **Every polynomial homogeneous for an index map scales by its index.** For every index map
`w : Var → M`, every `χ : M → ℂ` with `χ 0 = 1` and `χ (a + b) = χ a χ b`, and every `P`
homogeneous for `w` of index `n` (Mathlib's `IsWeightedHomogeneous`): `P(χ(w_j)·x_j) = χ(n)·P(x)`. -/
theorem eval_weight_scale {M : Type*} [AddCommMonoid M] (w : Var → M) (χ : M → ℂ) (h0 : χ 0 = 1)
    (hadd : ∀ a b, χ (a + b) = χ a * χ b) {P : MvPolynomial Var ℂ} {n : M}
    (hP : P.IsWeightedHomogeneous w n) (x : Var → ℂ) :
    eval (fun j => χ (w j) * x j) P = χ n * eval x P := by
  have hns : ∀ (k : ℕ) (a : M), χ (k • a) = χ a ^ k := by
    intro k a
    induction k with
    | zero => simp [h0]
    | succ k ih => rw [succ_nsmul, hadd, ih, pow_succ]
  have hsum : ∀ (s : Finset Var) (f : Var → M), χ (∑ i ∈ s, f i) = ∏ i ∈ s, χ (f i) := by
    intro s f
    induction s using Finset.induction_on with
    | empty => simp [h0]
    | insert i s hi ih => rw [Finset.sum_insert hi, Finset.prod_insert hi, hadd, ih]
  rw [eval_eq, eval_eq, Finset.mul_sum]
  refine Finset.sum_congr rfl fun d hd => ?_
  have hw : Finsupp.weight w d = n := hP (mem_support_iff.1 hd)
  have hprod : ∏ i ∈ d.support, (χ (w i) * x i) ^ d i =
      χ (Finsupp.weight w d) * ∏ i ∈ d.support, x i ^ d i := by
    rw [Finsupp.weight_apply, Finsupp.sum, hsum]
    simp_rw [mul_pow, Finset.prod_mul_distrib, hns]
  rw [hprod, hw]
  ring

/-- The right circle `h_ξ` acting on a point: `z ↦ e^{iξ} z` (the first column of `U h_ξ`). -/
def rightTurn (ξ : ℝ) (z : Fin 2 → ℂ) : Fin 2 → ℂ := fun i => Complex.exp (ξ * Complex.I) * z i

/-- **The character of a bidegree** (3.1): every polynomial of bidegree `(p, q)` (`p` factors
`z`, `q` factors `z̄`) has character `k = q − p`: `Y(z h_ξ) = e^{−ikξ} Y(z)` for every `ξ`, every `z`. -/
theorem bidegree_character {p q : ℕ} {P : MvPolynomial Var ℂ}
    (hP : P.IsWeightedHomogeneous Pilot.MF.Carrier.bweight (p, q)) (ξ : ℝ) (z : Fin 2 → ℂ) :
    polyFun P (rightTurn ξ z) =
      Complex.exp (-((((q : ℤ) - p : ℤ) : ℂ) * ξ) * Complex.I) * polyFun P z := by
  let χ : ℕ × ℕ → ℂ := fun m =>
    Complex.exp (ξ * Complex.I) ^ m.1 * Complex.exp (-(ξ * Complex.I)) ^ m.2
  have h0 : χ 0 = 1 := by simp [χ]
  have hadd : ∀ a b, χ (a + b) = χ a * χ b := by
    intro a b; simp only [χ, Prod.fst_add, Prod.snd_add, pow_add]; ring
  have hpt : pt (rightTurn ξ z) = fun j => χ (Pilot.MF.Carrier.bweight j) * pt z j := by
    funext j
    rcases j with i | i
    · simp [pt, rightTurn, χ, Pilot.MF.Carrier.bweight]
    · simp only [pt, rightTurn, Sum.elim_inr, map_mul, χ, Pilot.MF.Carrier.bweight, Sum.elim_inr,
        pow_zero, pow_one, one_mul, ← Complex.exp_conj, map_mul, Complex.conj_ofReal, Complex.conj_I]
      ring_nf
  unfold polyFun
  rw [hpt, eval_weight_scale _ χ h0 hadd hP]
  congr 1
  simp only [χ, ← Complex.exp_natCast_mul, ← Complex.exp_add]
  congr 1
  push_cast
  ring

/-- Bidegree `(p, q)` is total degree `p + q`. -/
theorem bidegree_isHomogeneous {p q : ℕ} {P : MvPolynomial Var ℂ}
    (hP : P.IsWeightedHomogeneous Pilot.MF.Carrier.bweight (p, q)) : P.IsHomogeneous (p + q) := by
  intro d hd
  have hw := hP hd
  rw [Finsupp.weight_apply, Finsupp.sum] at hw ⊢
  have h1 : ∑ c ∈ d.support, (d c • Pilot.MF.Carrier.bweight c).1 = p := by
    rw [← Prod.fst_sum, hw]
  have h2 : ∑ c ∈ d.support, (d c • Pilot.MF.Carrier.bweight c).2 = q := by
    rw [← Prod.snd_sum, hw]
  rw [← h1, ← h2, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun i _ => ?_
  rcases i with i | i <;> simp [Pilot.MF.Carrier.bweight]


/-- **Each harmonic piece is an eigenspace of character `q − p` and degree `p + q`** (S1 (ii), the
existence half, for every bidegree): every `Y` in `harmonicPiece p q` (the carrier of
`Pilot.MF.Carrier`) has character `k = q − p` and `−Δ_K Y = ℓ(ℓ + 2) Y`, `ℓ = p + q`, at every point
of the three-sphere. -/
theorem harmonicPiece_eigen {p q : ℕ} {P : MvPolynomial Var ℂ}
    (hP : P ∈ Pilot.MF.Carrier.harmonicPiece p q) :
    (∀ (ξ : ℝ) (z : Fin 2 → ℂ), polyFun P (rightTurn ξ z) =
      Complex.exp (-((((q : ℤ) - p : ℤ) : ℂ) * ξ) * Complex.I) * polyFun P z) ∧
    ∀ z, S3 z → -roundLaplacian (polyFun P) z =
      ((p + q : ℕ) : ℂ) * (((p + q : ℕ) : ℂ) + 2) * polyFun P z := by
  rw [Pilot.MF.Carrier.harmonicPiece, Submodule.mem_inf, mem_weightedHomogeneousSubmodule,
    LinearMap.mem_ker] at hP
  exact ⟨bidegree_character hP.1, fun z hz =>
    round_harmonic_eigen (bidegree_isHomogeneous hP.1) hP.2 hz⟩

/-- The harmonic of highest axial index, `z₂^p z̄₁^q` (S.EXTRA.265). -/
def highestHarmonic (p q : ℕ) : MvPolynomial Var ℂ := X (Sum.inr 0) ^ q * X (Sum.inl 1) ^ p

/-- **S1 (vi): `z₂^p z̄₁^q` is harmonic**, of bidegree `(p, q)`, for every `p, q`. -/
theorem highestHarmonic_mem (p q : ℕ) :
    highestHarmonic p q ∈ Pilot.MF.Carrier.harmonicPiece p q := by
  rw [Pilot.MF.Carrier.harmonicPiece, Submodule.mem_inf, mem_weightedHomogeneousSubmodule,
    LinearMap.mem_ker]
  refine ⟨?_, ?_⟩
  · have h := ((isWeightedHomogeneous_X ℂ Pilot.MF.Carrier.bweight (Sum.inr (0 : Fin 2))).pow q).mul
      ((isWeightedHomogeneous_X ℂ Pilot.MF.Carrier.bweight (Sum.inl (1 : Fin 2))).pow p)
    have e : ((p, q) : ℕ × ℕ) = q • Pilot.MF.Carrier.bweight (Sum.inr 0) +
        p • Pilot.MF.Carrier.bweight (Sum.inl 1) := by
      simp [Pilot.MF.Carrier.bweight, Prod.ext_iff]
    rw [e]; exact h
  · rw [harmOp_apply]
    simp [highestHarmonic, Pi.single_apply, Fin.sum_univ_two]

lemma polyFun_highestHarmonic (p q : ℕ) (z : Fin 2 → ℂ) :
    polyFun (highestHarmonic p q) z = cj (z 0) ^ q * z 1 ^ p := by
  simp [polyFun, highestHarmonic, pt]

/-- A point of the three-sphere with both coordinates nonzero. -/
def midPoint : Fin 2 → ℂ := fun _ => ((Real.sqrt 2)⁻¹ : ℝ)

lemma midPoint_S3 : S3 midPoint := by
  unfold S3 midPoint
  simp only [Complex.normSq_ofReal]
  have h : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  field_simp
  nlinarith [h]

lemma midPoint_ne (i : Fin 2) : midPoint i ≠ 0 := by
  simp [midPoint]

lemma bideg_diff (k : ℤ) (h : ℕ) :
    (((Pilot.MF.Carrier.bideg k h).2 : ℤ) - (Pilot.MF.Carrier.bideg k h).1) = k := by
  unfold Pilot.MF.Carrier.bideg
  by_cases hk : k < 0
  · have h1 : ¬ (0 ≤ k) := by omega
    have h2 : |k| = -k := abs_of_neg hk
    simp [hk, h1, h2] <;> omega
  · have h1 : 0 ≤ k := by omega
    have h2 : |k| = k := abs_of_nonneg h1
    simp [hk, h1, h2] <;> omega

/-- **S1 (ii), existence, for every winding `k` and every level `h`** (the circle's analogue: the
second clause of `circle_modes_general_spectrum`): with `ℓ = |k| + 2h` and `(p, q) = bideg k h`
(`q − p = k`, `p + q = ℓ`), the harmonic `z₂^p z̄₁^q` is a nonzero function on the three-sphere,
of character `k`, with `−Δ_K Y = ℓ(ℓ + 2) Y` at every point of the three-sphere. -/
theorem round_character_existence (k : ℤ) (h : ℕ) :
    ∃ P ∈ Pilot.MF.Carrier.harmonicPiece (Pilot.MF.Carrier.bideg k h).1
        (Pilot.MF.Carrier.bideg k h).2,
      (∃ z, S3 z ∧ polyFun P z ≠ 0) ∧
      (∀ (ξ : ℝ) (z : Fin 2 → ℂ),
        polyFun P (rightTurn ξ z) = Complex.exp (-((k : ℂ) * ξ) * Complex.I) * polyFun P z) ∧
      ∀ z, S3 z → -roundLaplacian (polyFun P) z =
        ((k.natAbs + 2 * h : ℕ) : ℂ) * (((k.natAbs + 2 * h : ℕ) : ℂ) + 2) * polyFun P z := by
  set p := (Pilot.MF.Carrier.bideg k h).1
  set q := (Pilot.MF.Carrier.bideg k h).2
  refine ⟨highestHarmonic p q, highestHarmonic_mem p q, ⟨midPoint, midPoint_S3, ?_⟩, ?_, ?_⟩
  · rw [polyFun_highestHarmonic]
    exact mul_ne_zero (pow_ne_zero _ ((map_ne_zero _).2 (midPoint_ne 0)))
      (pow_ne_zero _ (midPoint_ne 1))
  · intro ξ z
    rw [(harmonicPiece_eigen (highestHarmonic_mem p q)).1, bideg_diff]
  · intro z hz
    rw [(harmonicPiece_eigen (highestHarmonic_mem p q)).2 z hz, Pilot.MF.bideg_sum]

/-- **S1 (i): the winding is a whole number** (S.EXTRA.240). For every real `κ` and every function
`Φ` on `ℂ²` that is nonzero somewhere and satisfies `Φ(z h_ξ) = e^{−iκξ} Φ(z)` for every `ξ`:
`κ ∈ ℤ`. The return `h_{2π} = 1` is proved here (`e^{2πi} = 1`), not assumed; no smoothness is used. -/
theorem character_integer (κ : ℝ) (Φ : (Fin 2 → ℂ) → ℂ) (hne : ∃ z, Φ z ≠ 0)
    (hchar : ∀ (ξ : ℝ) z, Φ (rightTurn ξ z) = Complex.exp (-((κ : ℂ) * ξ) * Complex.I) * Φ z) :
    ∃ k : ℤ, κ = k := by
  obtain ⟨z, hz⟩ := hne
  have hret : rightTurn (2 * Real.pi) z = z := by
    funext i
    simp only [rightTurn]
    rw [show ((2 * Real.pi : ℝ) : ℂ) * Complex.I = 2 * Real.pi * Complex.I by push_cast; ring,
      Complex.exp_two_pi_mul_I, one_mul]
  have h := hchar (2 * Real.pi) z
  rw [hret] at h
  have h1 : Complex.exp (-((κ : ℂ) * ((2 * Real.pi : ℝ) : ℂ)) * Complex.I) = 1 := by
    have h' : Complex.exp (-((κ : ℂ) * ((2 * Real.pi : ℝ) : ℂ)) * Complex.I) * Φ z = 1 * Φ z := by
      rw [one_mul]; exact h.symm
    exact mul_right_cancel₀ hz h'
  obtain ⟨n, hn⟩ := Complex.exp_eq_one_iff.1 h1
  have hpi : (Real.pi : ℂ) ≠ 0 := Complex.ofReal_ne_zero.2 Real.pi_ne_zero
  have h2pi : (2 * (Real.pi : ℂ) * Complex.I) ≠ 0 :=
    mul_ne_zero (mul_ne_zero two_ne_zero hpi) Complex.I_ne_zero
  have h2 : ((κ : ℂ) + n) * (2 * Real.pi * Complex.I) = 0 := by
    push_cast at hn
    linear_combination -hn
  have h3 : (κ : ℂ) = ((-n : ℤ) : ℂ) := by
    have := (mul_eq_zero.1 h2).resolve_right h2pi
    push_cast
    linear_combination this
  exact ⟨-n, by exact_mod_cast h3⟩


/-! ### The turns `T_g Φ(U) = Φ(g⁻¹U)` on `S³ ≅ SU(2)` -/

/-- The entries of every element of `SU(2)`: `g = [[a, −b̄], [b, ā]]` with `|a|² + |b|² = 1`. -/
lemma su2_entries {g : Matrix (Fin 2) (Fin 2) ℂ} (hg : g ∈ Matrix.specialUnitaryGroup (Fin 2) ℂ) :
    g 1 1 = cj (g 0 0) ∧ g 0 1 = -cj (g 1 0) ∧ cj (g 0 0) * g 0 0 + cj (g 1 0) * g 1 0 = 1 := by
  rw [Matrix.mem_specialUnitaryGroup_iff, Matrix.mem_unitaryGroup_iff'] at hg
  obtain ⟨hu, hdet⟩ := hg
  have e : ∀ i j, (star g * g) i j = (1 : Matrix (Fin 2) (Fin 2) ℂ) i j := fun i j => by rw [hu]
  have e00 := e 0 0
  have e01 := e 0 1
  have e10 := e 1 0
  have e11 := e 1 1
  simp only [Matrix.mul_apply, Matrix.star_apply, Fin.sum_univ_two, Matrix.one_apply_eq,
    Matrix.one_apply_ne (show (0 : Fin 2) ≠ 1 by decide),
    Matrix.one_apply_ne (show (1 : Fin 2) ≠ 0 by decide)] at e00 e01 e10 e11
  rw [Matrix.det_fin_two] at hdet
  change cj (g 0 0) * g 0 0 + cj (g 1 0) * g 1 0 = 1 at e00
  change cj (g 0 0) * g 0 1 + cj (g 1 0) * g 1 1 = 0 at e01
  change cj (g 0 1) * g 0 0 + cj (g 1 1) * g 1 0 = 0 at e10
  change cj (g 0 1) * g 0 1 + cj (g 1 1) * g 1 1 = 1 at e11
  have h11 : g 1 1 = cj (g 0 0) := by
    linear_combination (-(g 1 1)) * e00 + (g 1 0) * e01 + (cj (g 0 0)) * hdet
  have h01 : g 0 1 = -cj (g 1 0) := by
    linear_combination (-(g 0 1 + cj (g 1 0))) * e00 + (g 0 0) * e01 + (cj (g 1 0)) * e00 -
      (cj (g 1 0)) * hdet
  exact ⟨h11, h01, e00⟩

lemma su2_star_mem {g : Matrix (Fin 2) (Fin 2) ℂ} (hg : g ∈ Matrix.specialUnitaryGroup (Fin 2) ℂ) :
    star g ∈ Matrix.specialUnitaryGroup (Fin 2) ℂ := by
  have := (star (⟨g, hg⟩ : Matrix.specialUnitaryGroup (Fin 2) ℂ)).prop
  simpa using this

/-- `SU(2)` acting on a point of `ℂ²` (the first column of `g U`). -/
def act (g : Matrix (Fin 2) (Fin 2) ℂ) (z : Fin 2 → ℂ) : Fin 2 → ℂ := g.mulVec z

lemma act_apply (g : Matrix (Fin 2) (Fin 2) ℂ) (z : Fin 2 → ℂ) (i : Fin 2) :
    act g z i = g i 0 * z 0 + g i 1 * z 1 := by
  simp [act, Matrix.mulVec, dotProduct, Fin.sum_univ_two]

/-- Every element of `SU(2)` keeps the three-sphere. -/
theorem act_S3 {g : Matrix (Fin 2) (Fin 2) ℂ} (hg : g ∈ Matrix.specialUnitaryGroup (Fin 2) ℂ)
    {z : Fin 2 → ℂ} (hz : S3 z) : S3 (act g z) := by
  obtain ⟨h11, h01, hn⟩ := su2_entries hg
  rw [S3_iff] at hz ⊢
  simp only [act_apply, h11, h01, map_add, map_mul, map_neg, Complex.conj_conj]
  linear_combination (z 0 * cj (z 0) + z 1 * cj (z 1)) * hn + hz

/-- The frame is carried along by every element of `SU(2)`: `g V_a(z) = V_a(g z)`. So the three
great circles at `g z` are the images of those at `z`. -/
theorem act_turnFrame {g : Matrix (Fin 2) (Fin 2) ℂ}
    (hg : g ∈ Matrix.specialUnitaryGroup (Fin 2) ℂ) (z : Fin 2 → ℂ) (a : Fin 3) :
    act g (turnFrame z a) = turnFrame (act g z) a := by
  obtain ⟨h11, h01, -⟩ := su2_entries hg
  funext i
  fin_cases a <;> fin_cases i <;>
    simp [act_apply, turnFrame, jPartner, h11, h01] <;> ring

lemma act_greatCircle (g : Matrix (Fin 2) (Fin 2) ℂ) (z V : Fin 2 → ℂ) (t : ℝ) :
    act g (greatCircle z V t) = greatCircle (act g z) (act g V) t := by
  funext i
  simp only [act_apply, greatCircle]
  ring

/-- `T_g F (z) = F(g⁻¹ z)`, `g⁻¹ = g†` on `SU(2)`. -/
def leftTurn (g : Matrix (Fin 2) (Fin 2) ℂ) (F : (Fin 2 → ℂ) → ℂ) : (Fin 2 → ℂ) → ℂ :=
  fun z => F (act (star g) z)

/-- **`Δ_K` commutes with every turn** (S1 (v), its first part): for every `g ∈ SU(2)`, every
function `F` and every point `z`, `Δ_K (T_g F)(z) = (T_g Δ_K F)(z)`. No smoothness is used: the
turn carries the three great circles at `z` onto the three great circles at `g⁻¹z`. -/
theorem roundLaplacian_leftTurn {g : Matrix (Fin 2) (Fin 2) ℂ}
    (hg : g ∈ Matrix.specialUnitaryGroup (Fin 2) ℂ) (F : (Fin 2 → ℂ) → ℂ) (z : Fin 2 → ℂ) :
    roundLaplacian (leftTurn g F) z = leftTurn g (roundLaplacian F) z := by
  have hs : star g ∈ Matrix.specialUnitaryGroup (Fin 2) ℂ := su2_star_mem hg
  unfold roundLaplacian leftTurn
  refine Finset.sum_congr rfl fun a _ => ?_
  simp only [act_greatCircle, act_turnFrame hs]

/-- **Every eigenspace of `Δ_K` is carried into itself by every turn** (S1 (v)): if
`−Δ_K F = λF` on the three-sphere, then `−Δ_K (T_g F) = λ T_g F` on the three-sphere, for every
`g ∈ SU(2)` and every `λ`. -/
theorem leftTurn_eigen {g : Matrix (Fin 2) (Fin 2) ℂ}
    (hg : g ∈ Matrix.specialUnitaryGroup (Fin 2) ℂ) {F : (Fin 2 → ℂ) → ℂ} {lam : ℂ}
    (hF : ∀ w, S3 w → -roundLaplacian F w = lam * F w) {z : Fin 2 → ℂ} (hz : S3 z) :
    -roundLaplacian (leftTurn g F) z = lam * leftTurn g F z := by
  rw [roundLaplacian_leftTurn hg]
  exact hF _ (act_S3 (su2_star_mem hg) hz)

/-- The Pauli matrices. -/
def pauli : Fin 3 → Matrix (Fin 2) (Fin 2) ℂ :=
  ![!![0, 1; 1, 0], !![0, -Complex.I; Complex.I, 0], !![1, 0; 0, -1]]

/-- The element of SU(2) that M1 (OPL-0177, UNTRACED; GEO-S-5) assigns to a turn of a body by `θ`
about the unit axis `n`: `cos(θ/2)·1 − i sin(θ/2) (n·σ)`. The statements below are about these
elements as mathematics; reading them as a body's turn is M1. -/
def turnMat (n : Fin 3 → ℝ) (θ : ℝ) : Matrix (Fin 2) (Fin 2) ℂ :=
  (Real.cos (θ / 2) : ℂ) • 1 -
    (Complex.I * Real.sin (θ / 2)) • ∑ a : Fin 3, (n a : ℂ) • pauli a

lemma turnMat_two_pi (n : Fin 3 → ℝ) : turnMat n (2 * Real.pi) = -1 := by
  simp [turnMat, show 2 * Real.pi / 2 = Real.pi by ring]

lemma turnMat_four_pi (n : Fin 3 → ℝ) : turnMat n (4 * Real.pi) = 1 := by
  simp [turnMat, show 4 * Real.pi / 2 = 2 * Real.pi by ring]

/-- **The full turn on every function of character `k`, about every axis** (S1 (v); K1 of the
check, word for word): for every axis `n`, every `k`, every function `F` of character `k` (no
polynomial, no smoothness, no degree) and every point, `T_{2π} F = (−1)^k F` and `T_{4π} F = F`. The
right circle at `ξ = π` is `−1`, which is also the full turn of `SU(2)`. This is the general statement
of S1 (v)'s sign; it needs neither GAP 1 nor GAP 2. DERIVED. -/
theorem full_turn_sign_character (n : Fin 3 → ℝ) (k : ℤ) (F : (Fin 2 → ℂ) → ℂ)
    (hchar : ∀ (ξ : ℝ) (z : Fin 2 → ℂ),
      F (rightTurn ξ z) = Complex.exp (-((k : ℂ) * ξ) * Complex.I) * F z)
    (z : Fin 2 → ℂ) :
    leftTurn (turnMat n (2 * Real.pi)) F z = (-1 : ℂ) ^ k * F z ∧
      leftTurn (turnMat n (4 * Real.pi)) F z = F z := by
  constructor
  · have hpt : act (star (turnMat n (2 * Real.pi))) z = rightTurn Real.pi z := by
      rw [turnMat_two_pi]
      funext i
      simp [act, rightTurn, Matrix.neg_mulVec, Complex.exp_pi_mul_I]
    rw [leftTurn, hpt, hchar]
    congr 1
    have e : -((k : ℂ) * (Real.pi : ℝ)) * Complex.I = ((-k : ℤ) : ℂ) * (Real.pi * Complex.I) := by
      push_cast; ring
    rw [e, Complex.exp_intCast_mul, Complex.exp_pi_mul_I, zpow_neg]
    rcases Int.even_or_odd k with he | ho
    · rw [he.neg_one_zpow]; simp
    · rw [ho.neg_one_zpow]; simp
  · rw [leftTurn, turnMat_four_pi]
    simp [act]

/-- **The full turn on the homogeneous polynomials of degree `ℓ`, whatever their characters**: for
every axis `n`, every polynomial homogeneous of degree `ℓ` and every point, `T_{2π} Y = (−1)^ℓ Y` and
`T_{4π} Y = Y`. For S1 (v)'s sign this is superseded by `full_turn_sign_character`, which needs no
polynomial; on a harmonic piece the two agree (`full_turn_sign_harmonicPiece`). Kept for its own
class: a homogeneous polynomial of degree `ℓ` may mix the characters `ℓ − 2p`. -/
theorem full_turn_sign (n : Fin 3 → ℝ) {P : MvPolynomial Var ℂ} {ℓ : ℕ} (hP : P.IsHomogeneous ℓ)
    (z : Fin 2 → ℂ) :
    leftTurn (turnMat n (2 * Real.pi)) (polyFun P) z = (-1) ^ ℓ * polyFun P z ∧
      leftTurn (turnMat n (4 * Real.pi)) (polyFun P) z = polyFun P z := by
  constructor
  · rw [leftTurn, turnMat_two_pi]
    have hpt : pt (act (star (-1 : Matrix (Fin 2) (Fin 2) ℂ)) z) = (-1 : ℂ) • pt z := by
      funext j
      rcases j with i | i <;> simp [pt, act, Matrix.neg_mulVec]
    rw [polyFun, hpt, hP.eval_smul]
    rfl
  · rw [leftTurn, turnMat_four_pi]
    simp [act]

/-- On a harmonic piece the full-turn sign is the winding's: `(−1)^ℓ = (−1)^k`, `ℓ = p + q`,
`k = q − p` (calls `spin_character_parity`). -/
theorem full_turn_sign_winding (p q : ℕ) :
    (-1 : ℂ) ^ (p + q) = (-1 : ℂ) ^ ((q : ℤ) - p) := by
  have hpar := Patterns.Finite.Algebra.spin_character_parity p q
  obtain ⟨c, hc⟩ := (Int.modEq_iff_dvd.1 hpar)
  have : ((q : ℤ) - p) = ((p + q : ℕ) : ℤ) + 2 * c := by linarith
  rw [this, zpow_add₀ (by norm_num), zpow_mul, zpow_natCast]
  norm_num

/-- Instance of `full_turn_sign_character` (this file) at `k = q − p`, on every harmonic piece
`(p, q)`, with `full_turn_sign_winding`: `T_{2π} Y = (−1)^{p+q} Y = (−1)^{q−p} Y` and `T_{4π} Y = Y`,
about every axis. -/
theorem full_turn_sign_harmonicPiece (n : Fin 3 → ℝ) {p q : ℕ} {P : MvPolynomial Var ℂ}
    (hP : P ∈ Pilot.MF.Carrier.harmonicPiece p q) (z : Fin 2 → ℂ) :
    leftTurn (turnMat n (2 * Real.pi)) (polyFun P) z = (-1 : ℂ) ^ (p + q) * polyFun P z ∧
      leftTurn (turnMat n (4 * Real.pi)) (polyFun P) z = polyFun P z := by
  obtain ⟨h1, h2⟩ :=
    full_turn_sign_character n ((q : ℤ) - p) (polyFun P) (harmonicPiece_eigen hP).1 z
  exact ⟨by rw [h1, full_turn_sign_winding], h2⟩


/-! ### The projection values: the turn about one axis (the third; SPECIFIC in the axis, C4) -/

/-- The axial index `2m` of each variable under the turn about the third axis:
`z₁ ↦ −1`, `z₂ ↦ 1`, `z̄₁ ↦ 1`, `z̄₂ ↦ −1`. -/
def axialWeight : Var → ℤ := Sum.elim ![-1, 1] ![1, -1]

lemma exp_real_I (x : ℝ) : Complex.exp (x * Complex.I) = (Real.cos x : ℂ) + (Real.sin x : ℂ) * Complex.I := by
  rw [Complex.exp_mul_I, ← Complex.ofReal_cos, ← Complex.ofReal_sin]

/-- **The projection value about the third axis** (S1 (v); SPECIFIC in the axis by the number test,
flagged to the author): for every turn angle `θ` about the third axis, every polynomial of axial
index `2m` (homogeneous for `axialWeight`) is multiplied by `e^{−imθ}` under `T_θ`, at every point.
Every other unit axis n is g·e₃ for some g ∈ SU(2); with `roundLaplacian_leftTurn` the same holds
about n for the turned polynomial. Not proved here. -/
theorem axial_projection {P : MvPolynomial Var ℂ} {w2 : ℤ}
    (hP : P.IsWeightedHomogeneous axialWeight w2) (θ : ℝ) (z : Fin 2 → ℂ) :
    leftTurn (turnMat ![0, 0, 1] θ) (polyFun P) z =
      Complex.exp (-((w2 : ℂ) * (θ / 2 : ℝ)) * Complex.I) * polyFun P z := by
  let χ : ℤ → ℂ := fun n => Complex.exp (-((n : ℂ) * (θ / 2 : ℝ)) * Complex.I)
  have h0 : χ 0 = 1 := by simp [χ]
  have hadd : ∀ a b, χ (a + b) = χ a * χ b := by
    intro a b; simp only [χ, ← Complex.exp_add]; congr 1; push_cast; ring
  have hc : Complex.exp (((θ / 2 : ℝ) : ℂ) * Complex.I) =
      (Real.cos (θ / 2) : ℂ) + (Real.sin (θ / 2) : ℂ) * Complex.I := exp_real_I _
  have hc' : Complex.exp (-(((θ / 2 : ℝ) : ℂ)) * Complex.I) =
      (Real.cos (θ / 2) : ℂ) - (Real.sin (θ / 2) : ℂ) * Complex.I := by
    rw [show -(((θ / 2 : ℝ) : ℂ)) = ((-(θ / 2) : ℝ) : ℂ) by push_cast; ring, exp_real_I,
      Real.cos_neg, Real.sin_neg]
    push_cast; ring
  have hstar : star (turnMat ![0, 0, 1] θ) =
      !![Complex.exp (((θ / 2 : ℝ) : ℂ) * Complex.I), 0;
        0, Complex.exp (-(((θ / 2 : ℝ) : ℂ)) * Complex.I)] := by
    rw [hc, hc']
    ext a b
    fin_cases a <;> fin_cases b <;>
      simp [turnMat, pauli, Matrix.star_apply, Fin.sum_univ_three, -Complex.ofReal_cos,
        -Complex.ofReal_sin, Complex.conj_ofReal] <;> ring
  have hconj : ∀ x : ℝ, cj (Complex.exp ((x : ℂ) * Complex.I)) = Complex.exp (-(x : ℂ) * Complex.I) := by
    intro x
    rw [← Complex.exp_conj, map_mul, Complex.conj_ofReal, Complex.conj_I]
    ring_nf
  have hconj' : ∀ x : ℝ, cj (Complex.exp (-(x : ℂ) * Complex.I)) = Complex.exp ((x : ℂ) * Complex.I) := by
    intro x
    rw [← Complex.exp_conj, map_mul, map_neg, Complex.conj_ofReal, Complex.conj_I]
    ring_nf
  have hpt : pt (act (star (turnMat ![0, 0, 1] θ)) z) = fun j => χ (axialWeight j) * pt z j := by
    rw [hstar]
    funext j
    rcases j with i | i <;> fin_cases i
    · simp only [pt, Sum.elim_inl, act_apply, χ, axialWeight]
      simp only [Matrix.of_apply, Matrix.cons_val', Matrix.cons_val_zero, Matrix.cons_val_one,
        Matrix.empty_val', Matrix.cons_val_fin_one, Fin.zero_eta, Fin.isValue, Fin.mk_one, zero_mul, add_zero]
      congr 2; push_cast; ring
    · simp only [pt, Sum.elim_inl, act_apply, χ, axialWeight]
      simp only [Matrix.of_apply, Matrix.cons_val', Matrix.cons_val_zero, Matrix.cons_val_one,
        Matrix.empty_val', Matrix.cons_val_fin_one, Fin.zero_eta, Fin.isValue, Fin.mk_one, zero_mul, zero_add]
      congr 2; push_cast; ring
    · simp only [pt, Sum.elim_inr, act_apply, χ, axialWeight]
      simp only [Matrix.of_apply, Matrix.cons_val', Matrix.cons_val_zero, Matrix.cons_val_one,
        Matrix.empty_val', Matrix.cons_val_fin_one, Fin.zero_eta, Fin.isValue, Fin.mk_one, zero_mul, add_zero,
        map_mul, hconj]
      congr 2; push_cast; ring
    · simp only [pt, Sum.elim_inr, act_apply, χ, axialWeight]
      simp only [Matrix.of_apply, Matrix.cons_val', Matrix.cons_val_zero, Matrix.cons_val_one,
        Matrix.empty_val', Matrix.cons_val_fin_one, Fin.zero_eta, Fin.isValue, Fin.mk_one, zero_mul, zero_add,
        map_mul, hconj']
      congr 2; push_cast; ring
  unfold leftTurn polyFun
  rw [hpt, eval_weight_scale _ χ h0 hadd hP]

/-- **The projection values about the third axis lie in `−j, …, j`** (S1 (v); SPECIFIC in the axis,
C4): every monomial of every polynomial homogeneous of degree `ℓ = 2j` has axial index `2m = 2i − ℓ`
for some `i ≤ ℓ`. -/
theorem axial_weight_range {P : MvPolynomial Var ℂ} {ℓ : ℕ} (hP : P.IsHomogeneous ℓ)
    {d : Var →₀ ℕ} (hd : P.coeff d ≠ 0) :
    ∃ i : ℕ, i ≤ ℓ ∧ Finsupp.weight axialWeight d = 2 * (i : ℤ) - ℓ := by
  have hdeg := hP hd
  rw [Finsupp.weight_apply, Finsupp.sum_fintype _ _ (by simp)] at hdeg ⊢
  simp only [Fintype.sum_sum_type, Fin.sum_univ_two, Pi.one_apply, smul_eq_mul, mul_one] at hdeg
  simp only [Fintype.sum_sum_type, Fin.sum_univ_two, axialWeight, Sum.elim_inl, Sum.elim_inr,
    Matrix.cons_val_zero, Matrix.cons_val_one, smul_eq_mul]
  refine ⟨d (Sum.inl 1) + d (Sum.inr 0), by omega, ?_⟩
  push_cast
  have : (ℓ : ℤ) = d (Sum.inl 0) + d (Sum.inl 1) + (d (Sum.inr 0) + d (Sum.inr 1)) := by
    exact_mod_cast hdeg.symm
  rw [this]; ring


/-! ### Exhaustion on the polynomial functions of character `k` -/

/-- The winding index of each variable: `z_i ↦ −1`, `z̄_i ↦ 1`; bidegree `(p, q)` has index
`q − p`. -/
def windingWeight : Var → ℤ := Sum.elim (fun _ => -1) (fun _ => 1)

/-- The polynomials of winding `k`, a submodule. -/
abbrev windingSubmodule (k : ℤ) : Submodule ℂ (MvPolynomial Var ℂ) :=
  weightedHomogeneousSubmodule ℂ windingWeight k

/-- Every polynomial of winding `k` has character `k`. -/
theorem winding_character {P : MvPolynomial Var ℂ} {k : ℤ}
    (hP : P.IsWeightedHomogeneous windingWeight k) (ξ : ℝ) (z : Fin 2 → ℂ) :
    polyFun P (rightTurn ξ z) = Complex.exp (-((k : ℂ) * ξ) * Complex.I) * polyFun P z := by
  let χ : ℤ → ℂ := fun n => Complex.exp (-((n : ℂ) * ξ) * Complex.I)
  have h0 : χ 0 = 1 := by simp [χ]
  have hadd : ∀ a b, χ (a + b) = χ a * χ b := by
    intro a b; simp only [χ, ← Complex.exp_add]; congr 1; push_cast; ring
  have hpt : pt (rightTurn ξ z) = fun j => χ (windingWeight j) * pt z j := by
    funext j
    rcases j with i | i
    · simp only [pt, rightTurn, Sum.elim_inl, χ, windingWeight]
      congr 2; push_cast; ring
    · simp only [pt, rightTurn, Sum.elim_inr, map_mul, χ, windingWeight, ← Complex.exp_conj,
        Complex.conj_ofReal, Complex.conj_I]
      congr 2; push_cast; ring
  unfold polyFun
  rw [hpt, eval_weight_scale _ χ h0 hadd hP]

/-- `−Δ_K` on polynomials: `T P = E(E P) + 2E P − 4·harmOp P`. -/
def lapT : MvPolynomial Var ℂ →ₗ[ℂ] MvPolynomial Var ℂ :=
  eulerOp ∘ₗ eulerOp + (2 : ℂ) • eulerOp - (4 : ℂ) • Pilot.MF.Carrier.harmOp

lemma lapT_apply (P : MvPolynomial Var ℂ) :
    lapT P = eulerOp (eulerOp P) + (2 : ℂ) • eulerOp P - (4 : ℂ) • Pilot.MF.Carrier.harmOp P := by
  simp [lapT]

/-- On the three-sphere, `−Δ_K P = T P` for every polynomial. -/
theorem neg_roundLaplacian_eq_lapT (P : MvPolynomial Var ℂ) {z : Fin 2 → ℂ} (hz : S3 z) :
    -roundLaplacian (polyFun P) z = polyFun (lapT P) z := by
  rw [roundLaplacian_polyFun, (S3_iff z).1 hz, lapT_apply]
  simp only [polyFun, map_add, map_sub, smul_eval]
  ring

lemma eulerOp_mem {k : ℤ} {P : MvPolynomial Var ℂ} (hP : P ∈ windingSubmodule k) :
    eulerOp P ∈ windingSubmodule k := by
  rw [eulerOp_apply]
  refine Submodule.sum_mem _ fun j _ => ?_
  rw [mem_weightedHomogeneousSubmodule] at hP ⊢
  have h1 := hP.pderiv (i := j) (n' := k - windingWeight j) (by ring)
  have h2 := (isWeightedHomogeneous_X ℂ windingWeight j).mul h1
  rwa [show windingWeight j + (k - windingWeight j) = k by ring] at h2

lemma harmOp_mem {k : ℤ} {P : MvPolynomial Var ℂ} (hP : P ∈ windingSubmodule k) :
    Pilot.MF.Carrier.harmOp P ∈ windingSubmodule k := by
  rw [harmOp_apply]
  refine Submodule.sum_mem _ fun i _ => ?_
  rw [mem_weightedHomogeneousSubmodule] at hP ⊢
  have h1 := hP.pderiv (i := Sum.inr i) (n' := k - 1) (by simp [windingWeight])
  exact h1.pderiv (i := Sum.inl i) (by simp only [windingWeight, Sum.elim_inl]; ring)

lemma lapT_mem {k : ℤ} {P : MvPolynomial Var ℂ} (hP : P ∈ windingSubmodule k) :
    lapT P ∈ windingSubmodule k := by
  rw [lapT_apply]
  exact Submodule.sub_mem _ (Submodule.add_mem _ (eulerOp_mem (eulerOp_mem hP))
    (Submodule.smul_mem _ _ (eulerOp_mem hP))) (Submodule.smul_mem _ _ (harmOp_mem hP))

lemma lapT_homogeneous {P : MvPolynomial Var ℂ} {d : ℕ} (hP : P.IsHomogeneous d) :
    lapT P = ((d * (d + 2) : ℕ) : ℂ) • P - (4 : ℂ) • Pilot.MF.Carrier.harmOp P := by
  have hE : eulerOp P = d • P := by rw [eulerOp_apply]; exact hP.sum_X_mul_pderiv
  rw [lapT_apply, hE, map_nsmul, hE]
  simp only [← Nat.cast_smul_eq_nsmul ℂ, smul_smul]
  rw [← sub_eq_zero]
  simp only [← add_smul]
  rw [sub_eq_zero]
  congr 1
  push_cast; ring_nf

lemma harmOp_homogeneous {P : MvPolynomial Var ℂ} {d : ℕ} (hP : P.IsHomogeneous d) :
    (Pilot.MF.Carrier.harmOp P).IsHomogeneous (d - 2) := by
  rw [harmOp_apply]
  have : ∀ i : Fin 2, (pderiv (Sum.inl i) (pderiv (Sum.inr i) P)).IsHomogeneous (d - 2) := by
    intro i
    have := (hP.pderiv (i := Sum.inr i)).pderiv (i := Sum.inl i)
    rwa [show d - 1 - 1 = d - 2 by omega] at this
  exact IsHomogeneous.sum _ _ _ fun i _ => this i

lemma totalDegree_sum_le {ι : Type*} (s : Finset ι) (f : ι → MvPolynomial Var ℂ) (N : ℕ)
    (h : ∀ i ∈ s, (f i).totalDegree ≤ N) : (∑ i ∈ s, f i).totalDegree ≤ N := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | insert i s hi ih =>
    rw [Finset.sum_insert hi]
    exact (totalDegree_add _ _).trans (max_le (h i (Finset.mem_insert_self i s))
      (ih fun j hj => h j (Finset.mem_insert_of_mem hj)))

lemma sum_homogeneousComponent_le {P : MvPolynomial Var ℂ} {N : ℕ} (hP : P.totalDegree ≤ N) :
    ∑ d ∈ Finset.range (N + 1), homogeneousComponent d P = P := by
  conv_rhs => rw [← sum_homogeneousComponent P]
  symm
  apply Finset.sum_subset
  · intro d hd; simp only [Finset.mem_range] at hd ⊢; omega
  · intro d _ hd
    simp only [Finset.mem_range, not_lt] at hd
    exact homogeneousComponent_eq_zero _ _ (by omega)

/-- **The degree drops**: for every polynomial of total degree at most `N + 1`,
`T P − (N + 1)(N + 3) P` has total degree at most `N`. -/
theorem lapT_degree_drop {P : MvPolynomial Var ℂ} {N : ℕ} (hP : P.totalDegree ≤ N + 1) :
    (lapT P - (((N + 1) * (N + 1 + 2) : ℕ) : ℂ) • P).totalDegree ≤ N := by
  set c : ℂ := (((N + 1) * (N + 1 + 2) : ℕ) : ℂ)
  have hsum := sum_homogeneousComponent_le hP
  rw [← hsum, map_sum, Finset.smul_sum, ← Finset.sum_sub_distrib]
  apply totalDegree_sum_le
  intro d hd
  simp only [Finset.mem_range] at hd
  have hH := homogeneousComponent_isHomogeneous d P
  rw [lapT_homogeneous hH]
  have e : ((d * (d + 2) : ℕ) : ℂ) • homogeneousComponent d P -
      (4 : ℂ) • Pilot.MF.Carrier.harmOp (homogeneousComponent d P) - c • homogeneousComponent d P =
      (((d * (d + 2) : ℕ) : ℂ) - c) • homogeneousComponent d P -
        (4 : ℂ) • Pilot.MF.Carrier.harmOp (homogeneousComponent d P) := by
    rw [sub_smul]; abel
  rw [e]
  refine (totalDegree_sub _ _).trans (max_le ?_ ?_)
  · by_cases hdN : d = N + 1
    · subst hdN
      simp [c]
    · exact (totalDegree_smul_le _ _).trans (hH.totalDegree_le.trans (by omega))
  · exact (totalDegree_smul_le _ _).trans ((harmOp_homogeneous hH).totalDegree_le.trans (by omega))


lemma homogeneousComponent_mem {k : ℤ} {P : MvPolynomial Var ℂ} (hP : P ∈ windingSubmodule k)
    (d : ℕ) : homogeneousComponent d P ∈ windingSubmodule k := by
  rw [mem_weightedHomogeneousSubmodule] at hP ⊢
  intro m hm
  rw [coeff_homogeneousComponent] at hm
  split_ifs at hm
  · exact hP hm
  · exact absurd rfl hm

/-- **Only the degrees `|k| + 2h` occur in winding `k`** (calls `spin_degree_lattice`): if a
polynomial of winding `k` has a nonzero component of degree `N`, then `N = |k| + 2h` for some `h`. -/
theorem winding_degree_allowed {k : ℤ} {P : MvPolynomial Var ℂ} (hP : P ∈ windingSubmodule k)
    {N : ℕ} (hN : homogeneousComponent N P ≠ 0) : ∃ h : ℕ, N = k.natAbs + 2 * h := by
  obtain ⟨m, hm⟩ := ne_zero_iff.1 hN
  rw [coeff_homogeneousComponent] at hm
  split_ifs at hm with hdeg
  · have hw := (mem_weightedHomogeneousSubmodule _ _ _ _).1 hP hm
    rw [Finsupp.weight_apply, Finsupp.sum_fintype _ _ (by simp)] at hw
    simp only [Fintype.sum_sum_type, Fin.sum_univ_two, windingWeight, Sum.elim_inl, Sum.elim_inr,
      nsmul_eq_mul, mul_neg, mul_one] at hw
    rw [Finsupp.degree_eq_sum] at hdeg
    simp only [Fintype.sum_sum_type, Fin.sum_univ_two] at hdeg
    apply (Patterns.Finite.Algebra.spin_degree_lattice k N).1
    refine ⟨m (Sum.inl 0) + m (Sum.inl 1), m (Sum.inr 0) + m (Sum.inr 1), ?_, by omega⟩
    push_cast; linarith
  · exact absurd rfl hm

lemma totalDegree_le_of_top_zero {P : MvPolynomial Var ℂ} {N : ℕ} (hP : P.totalDegree ≤ N + 1)
    (h0 : homogeneousComponent (N + 1) P = 0) : P.totalDegree ≤ N := by
  rw [totalDegree]
  refine Finset.sup_le fun m hm => ?_
  have h1 := le_totalDegree hm
  have h2 : (m.sum fun _ e => e) ≠ N + 1 := by
    intro h
    have hdeg : m.degree = N + 1 := by rw [Finsupp.degree]; exact h
    have : (homogeneousComponent (N + 1) P).coeff m = P.coeff m := by
      rw [coeff_homogeneousComponent]
      split_ifs
      · rfl
    have hz : (0 : MvPolynomial Var ℂ).coeff m = 0 := by simp
    rw [h0, hz] at this
    exact (mem_support_iff.1 hm) this.symm
  omega

lemma lapT_C (c : ℂ) : lapT (C c) = 0 := by
  simp [lapT_apply, eulerOp_apply, harmOp_apply, pderiv_C]

/-- **S1 (ii), exhaustion, on the polynomial functions** (the circle's analogue: the first clause
of `circle_modes_general_spectrum`): for every winding `k`, every complex `λ` and every polynomial
`P` of winding `k` whose function is nonzero somewhere on the three-sphere, if `−Δ_K P = λP` at
every point of the three-sphere, then `λ = ℓ(ℓ + 2)` with `ℓ = |k| + 2h` for some `h`. -/
theorem round_character_exhaustion_poly {k : ℤ} {lam : ℂ} {P : MvPolynomial Var ℂ}
    (hP : P ∈ windingSubmodule k) (hne : ∃ z, S3 z ∧ polyFun P z ≠ 0)
    (heig : ∀ z, S3 z → -roundLaplacian (polyFun P) z = lam * polyFun P z) :
    ∃ h : ℕ, lam = ((k.natAbs + 2 * h : ℕ) : ℂ) * (((k.natAbs + 2 * h : ℕ) : ℂ) + 2) := by
  suffices H : ∀ N : ℕ, ∀ P : MvPolynomial Var ℂ, P.totalDegree ≤ N → P ∈ windingSubmodule k →
      (∃ z, S3 z ∧ polyFun P z ≠ 0) →
      (∀ z, S3 z → -roundLaplacian (polyFun P) z = lam * polyFun P z) →
      ∃ h : ℕ, lam = ((k.natAbs + 2 * h : ℕ) : ℂ) * (((k.natAbs + 2 * h : ℕ) : ℂ) + 2) from
    H _ P le_rfl hP hne heig
  intro N
  induction N with
  | zero =>
    intro P hdeg hP hne heig
    have hC : P = C (P.coeff 0) := totalDegree_eq_zero_iff_eq_C.1 (by omega)
    obtain ⟨z, hz, hPz⟩ := hne
    have hval : polyFun P z = P.coeff 0 := by rw [hC]; simp [polyFun]
    have hc0 : P.coeff 0 ≠ 0 := hval ▸ hPz
    have hk : k = 0 := by
      have := (mem_weightedHomogeneousSubmodule _ _ _ _).1 hP hc0
      simpa using this.symm
    have hl := heig z hz
    rw [neg_roundLaplacian_eq_lapT P hz, hC, lapT_C] at hl
    simp only [polyFun, map_zero, eval_C] at hl
    have hlam : lam = 0 := by
      rcases mul_eq_zero.1 hl.symm with h | h
      · exact h
      · exact absurd h hc0
    refine ⟨0, ?_⟩
    simp [hk, hlam]
  | succ N ih =>
    intro P hdeg hP hne heig
    set c : ℂ := (((N + 1) * (N + 1 + 2) : ℕ) : ℂ) with hc
    by_cases hlam : lam = c
    · by_cases htop : homogeneousComponent (N + 1) P = 0
      · exact ih P (totalDegree_le_of_top_zero hdeg htop) hP hne heig
      · obtain ⟨h, hh⟩ := winding_degree_allowed hP htop
        refine ⟨h, ?_⟩
        rw [hlam, hc, ← hh]
        push_cast; ring
    · set R := lapT P - c • P with hR
      set P' := (lam - c)⁻¹ • R with hP'
      have hsub : lam - c ≠ 0 := sub_ne_zero.2 hlam
      have hRval : ∀ z, S3 z → polyFun R z = (lam - c) * polyFun P z := by
        intro z hz
        simp only [hR, polyFun, map_sub, smul_eval]
        rw [← polyFun, ← polyFun, ← neg_roundLaplacian_eq_lapT P hz, heig z hz]
        ring
      have hval : ∀ z, S3 z → polyFun P' z = polyFun P z := by
        intro z hz
        simp only [hP', polyFun, smul_eval]
        rw [← polyFun, hRval z hz, ← mul_assoc, inv_mul_cancel₀ hsub, one_mul]
        rfl
      apply ih P'
      · exact (totalDegree_smul_le _ _).trans (lapT_degree_drop hdeg)
      · exact Submodule.smul_mem _ _ (Submodule.sub_mem _ (lapT_mem hP) (Submodule.smul_mem _ _ hP))
      · obtain ⟨z, hz, hPz⟩ := hne
        exact ⟨z, hz, by rw [hval z hz]; exact hPz⟩
      · intro z hz
        rw [roundLaplacian_congr hz (fun w hw => hval w hw), heig z hz, hval z hz]


/-! ### The smooth carrier and the frozen goals -/

/-- Every polynomial function in `z, z̄` is smooth on `ℝ⁴`. -/
theorem polyFun_contDiff (P : MvPolynomial Var ℂ) : ContDiff ℝ (⊤ : ℕ∞) (polyFun P) := by
  induction P using MvPolynomial.induction_on with
  | C a =>
    have : polyFun (C a) = fun _ => a := by funext z; simp [polyFun]
    rw [this]; exact contDiff_const
  | add p q hp hq =>
    have : polyFun (p + q) = fun z => polyFun p z + polyFun q z := by funext z; simp [polyFun]
    rw [this]; exact hp.add hq
  | mul_X p n hp =>
    have : polyFun (p * X n) = fun z => polyFun p z * pt z n := by funext z; simp [polyFun]
    rw [this]
    refine hp.mul ?_
    rcases n with i | i
    · show ContDiff ℝ (⊤ : ℕ∞) fun z : Fin 2 → ℂ => z i
      fun_prop
    · show ContDiff ℝ (⊤ : ℕ∞) fun z : Fin 2 → ℂ => Complex.conjCLE (z i)
      exact Complex.conjCLE.contDiff.comp (by fun_prop)

/-- **S1 (ii), existence, on the smooth functions**: for every winding `k` and every level `h`,
a smooth function on `ℝ⁴`, nonzero somewhere on the three-sphere, of character `k`, with
`−Δ_K F = ℓ(ℓ + 2) F` on the three-sphere, `ℓ = |k| + 2h`. -/
theorem round_character_spectrum_smooth_existence (k : ℤ) (h : ℕ) :
    ∃ F : (Fin 2 → ℂ) → ℂ, ContDiff ℝ (⊤ : ℕ∞) F ∧
      (∀ (ξ : ℝ) (z : Fin 2 → ℂ), F (rightTurn ξ z) = Complex.exp (-((k : ℂ) * ξ) * Complex.I) * F z) ∧
      (∃ z, S3 z ∧ F z ≠ 0) ∧
      ∀ z, S3 z → -roundLaplacian F z =
        ((k.natAbs + 2 * h : ℕ) : ℂ) * (((k.natAbs + 2 * h : ℕ) : ℂ) + 2) * F z := by
  obtain ⟨P, -, hne, hchar, heig⟩ := round_character_existence k h
  exact ⟨polyFun P, polyFun_contDiff P, hchar, hne, heig⟩

/-- The polynomial functions of winding `k` on the three-sphere (taken zero off it): the carrier at
which the proposition of `round_character_spectrum_goal` is instantiated below. It is not the frozen
goal's carrier: the goal's docstring excludes the polynomial span (C1 of the check). -/
def PolyCharFun (k : ℤ) : Type :=
  {F : (Fin 2 → ℂ) → ℂ // (∀ z, ¬ S3 z → F z = 0) ∧
    ∃ P ∈ windingSubmodule k, ∀ z, S3 z → F z = polyFun P z}

instance (k : ℤ) : Zero (PolyCharFun k) :=
  ⟨⟨0, fun _ _ => rfl, 0, Submodule.zero_mem _, fun z _ => by simp [polyFun]⟩⟩

instance (k : ℤ) : SMul ℝ (PolyCharFun k) :=
  ⟨fun r F => ⟨fun z => (r : ℂ) * F.1 z, fun z hz => by simp [F.2.1 z hz],
    by
      obtain ⟨P, hP, hFP⟩ := F.2.2
      exact ⟨(r : ℂ) • P, Submodule.smul_mem _ _ hP, fun z hz => by
        simp only [hFP z hz, polyFun, smul_eval]⟩⟩⟩

lemma PolyCharFun.smul_apply {k : ℤ} (r : ℝ) (F : PolyCharFun k) (z : Fin 2 → ℂ) :
    (r • F).1 z = (r : ℂ) * F.1 z := rfl

open Classical in
/-- `−Δ_K` on the carrier (zero off the three-sphere). -/
def negLapOp (k : ℤ) (F : PolyCharFun k) : PolyCharFun k :=
  ⟨fun z => if S3 z then -roundLaplacian F.1 z else 0, fun z hz => by simp [hz],
    by
      obtain ⟨P, hP, hFP⟩ := F.2.2
      refine ⟨lapT P, lapT_mem hP, fun z hz => ?_⟩
      simp only [hz, ite_true]
      rw [roundLaplacian_congr hz hFP, neg_roundLaplacian_eq_lapT P hz]⟩

lemma negLapOp_apply {k : ℤ} (F : PolyCharFun k) {z : Fin 2 → ℂ} (hz : S3 z) :
    (negLapOp k F).1 z = -roundLaplacian F.1 z := by
  simp [negLapOp, hz]

lemma negLapOp_apply_off {k : ℤ} (F : PolyCharFun k) {z : Fin 2 → ℂ} (hz : ¬ S3 z) :
    (negLapOp k F).1 z = 0 := by
  simp [negLapOp, hz]

lemma bweight_winding {p q : ℕ} {P : MvPolynomial Var ℂ}
    (hP : P.IsWeightedHomogeneous Pilot.MF.Carrier.bweight (p, q)) :
    P ∈ windingSubmodule ((q : ℤ) - p) := by
  rw [mem_weightedHomogeneousSubmodule]
  intro d hd
  have hw := hP hd
  rw [Finsupp.weight_apply, Finsupp.sum_fintype _ _ (by simp)] at hw ⊢
  simp only [Fintype.sum_sum_type, Fin.sum_univ_two, Pilot.MF.Carrier.bweight, Sum.elim_inl,
    Sum.elim_inr, Prod.ext_iff, Prod.fst_add, Prod.snd_add, Prod.smul_mk, smul_eq_mul, mul_one,
    mul_zero, add_zero, zero_add] at hw
  simp only [Fintype.sum_sum_type, Fin.sum_univ_two, windingWeight, Sum.elim_inl, Sum.elim_inr,
    nsmul_eq_mul, mul_neg, mul_one]
  push_cast
  rw [← hw.1, ← hw.2]
  push_cast; ring

/-- The leaf `rcs_existence` on the carrier `PolyCharFun`, proved. -/
theorem polyChar_rcs_existence : Pilot.Leaf.rcs_existence PolyCharFun negLapOp := by
  intro k h
  obtain ⟨P, hPmem, hne, -, heig⟩ := round_character_existence k h
  have hP : P ∈ windingSubmodule k := by
    rw [Pilot.MF.Carrier.harmonicPiece, Submodule.mem_inf, mem_weightedHomogeneousSubmodule] at hPmem
    have := bweight_winding hPmem.1
    rwa [bideg_diff] at this
  classical
  let u : PolyCharFun k := ⟨fun z => if S3 z then polyFun P z else 0, fun z hz => by simp [hz],
    P, hP, fun z hz => by simp [hz]⟩
  refine ⟨u, ?_, ?_⟩
  · intro h0
    obtain ⟨z, hz, hPz⟩ := hne
    have := congrArg (fun F : PolyCharFun k => F.1 z) h0
    simp only [u, hz, ↓reduceIte] at this
    exact hPz this
  · apply Subtype.ext
    funext z
    rw [PolyCharFun.smul_apply]
    by_cases hz : S3 z
    · have hu : ∀ w, S3 w → u.1 w = polyFun P w := fun w hw => by simp [u, hw]
      rw [negLapOp_apply _ hz, roundLaplacian_congr hz hu, heig z hz, hu z hz]
      push_cast; ring
    · rw [negLapOp_apply_off _ hz, u.2.1 z hz, mul_zero]


/-- The leaf `rcs_exhaustion` on the carrier `PolyCharFun`, proved. -/
theorem polyChar_rcs_exhaustion : Pilot.Leaf.rcs_exhaustion PolyCharFun negLapOp := by
  intro k lam u hu hL
  obtain ⟨P, hP, huP⟩ := u.2.2
  have hne : ∃ z, S3 z ∧ polyFun P z ≠ 0 := by
    by_contra hcon
    push Not at hcon
    apply hu
    apply Subtype.ext
    funext z
    by_cases hz : S3 z
    · rw [huP z hz, hcon z hz]; rfl
    · rw [u.2.1 z hz]; rfl
  have heig : ∀ z, S3 z → -roundLaplacian (polyFun P) z = (lam : ℂ) * polyFun P z := by
    intro z hz
    have h1 := congrArg (fun F : PolyCharFun k => F.1 z) hL
    simp only [PolyCharFun.smul_apply, negLapOp_apply _ hz] at h1
    rw [← roundLaplacian_congr hz huP, h1, huP z hz]
  obtain ⟨h, hh⟩ := round_character_exhaustion_poly hP hne heig
  exact ⟨h, by exact_mod_cast hh⟩

/-- Instance of `Pilot.Split.round_character_spectrum_goal_split` (`Pilot/MF/Splits.lean`).
**Not the frozen goal:** the proposition `round_character_spectrum_goal` at the carrier
`PolyCharFun`, the polynomial functions of character `k` (S1 (ii) on that carrier), through the
Pilot's split. The goal's docstring excludes this carrier; the goal is not discharged until GAP 1
(`round_character_spectrum_smooth_exhaustion`) holds on its carrier: for every `k` and every real
`λ`, `−Δ_K` has a nonzero eigenfunction of eigenvalue `λ` among the polynomial functions of
character `k` exactly when `λ = ℓ(ℓ + 2)`, `ℓ = |k| + 2h`. The operator is the geometric `Δ_K`; the
carrier is the polynomial functions, not all smooth functions. On the frozen goal's own carrier:
existence `pilot_round_character_existence` (proved), exhaustion `PilotSmoothExhaustion` (GAP 1);
as a type, existence is proved (`B6a_existence`) and the goal there holds exactly when GAP 1 does
(`B6c_goal_iff_gap1`, `B6d_goal_iff_draft_gap`). -/
theorem round_character_spectrum_poly :
    Patterns.Finite.Targets.round_character_spectrum_goal PolyCharFun negLapOp :=
  Pilot.Split.round_character_spectrum_goal_split PolyCharFun negLapOp polyChar_rcs_existence
    polyChar_rcs_exhaustion

/-! ### The bridge to the frozen goal's carrier (C2 of the check): one round Laplacian

The Pilot built the frozen goal's carrier and operator from Mathlib's Laplacian of `ℝ⁴`:
`Pilot.MF.Carrier.SmoothRightChar` (degree zero, smooth off the origin, character `k`) and
`Pilot.MF.Carrier.negRoundLap` (`Pilot/MF/Splits.lean` lines 116 and 121). Below: for every function
twice differentiable at a point of the three-sphere, `Δ_K F = Δ_{ℝ⁴} F − D²F(z)(z, z) − 3 DF(z) z`
(`roundLaplacian_eq_ambient`; the hypothesis that `z` is on the three-sphere is needed: the identity
holds on `S³` and fails off it, R1 of CHECK-SPIN-BRIDGE); on the Pilot's carrier the last two terms
vanish, so `−Δ_K` is the Pilot's operator there, at every point of the three-sphere
(`roundLaplacian_eq_negRoundLap`). Then the results of this file that the bridge carries over to the
Pilot's carrier: the eigen-equations are one (`negRoundLap_eigen_iff`); existence on every `k` and
`h` (`pilot_round_character_existence`); exhaustion among the functions that are polynomial on the
three-sphere (`pilot_exhaustion_poly`); GAP 1 is one statement on the two carriers
(`smoothExhaustion_iff_pilot`); every turn carries every eigenfunction of the Pilot's operator to an
eigenfunction of `Δ_K` on `S³` with the same `λ` (`pilot_leftTurn_eigen`), and to a member of the
Pilot's carrier with `negRoundLap (T_g F) = λ T_g F` off the origin (`B3a_turn_in_carrier`,
`B3b_pilot_turn_eigen`); the Pilot's leaf `round_carrier_closed` (`B5d_round_carrier_closed`); and
the frozen goal on the Pilot's carrier as a type is GAP 1 and nothing else (`B6c_goal_iff_gap1`,
`B6d_goal_iff_draft_gap`). One definition of the round Laplacian stands: −Δ_K and negRoundLap are
proved equal at every point of `S³`, where the eigen-equations are read. -/

section Bridge

open Filter Topology Laplacian

/-- `ℂ² ≅ ℝ⁴` as Mathlib's Euclidean space, the space of the Pilot's carrier. -/
abbrev E4 : Type := EuclideanSpace ℂ (Fin 2)

/-- The second derivative along `t ↦ cos t·u + sin t·v` at `t = 0`, for every real normed space,
every function twice differentiable at `u` and every `v`: `D²F(u)(v, v) − DF(u) u`. DERIVED. -/
theorem circle_second_deriv_C2 {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    {F : E → ℂ} {u : E} (hF : ContDiffAt ℝ 2 F u) (v : E) :
    deriv (deriv fun t : ℝ => F (Real.cos t • u + Real.sin t • v)) 0 =
      fderiv ℝ (fderiv ℝ F) u v v - fderiv ℝ F u u := by
  set γ : ℝ → E := fun t => Real.cos t • u + Real.sin t • v with hγ
  set γ' : ℝ → E := fun t => -Real.sin t • u + Real.cos t • v with hγ'
  have hγd : ∀ t, HasDerivAt γ (γ' t) t := fun t => by
    have h1 := (Real.hasDerivAt_cos t).smul_const u
    have h2 := (Real.hasDerivAt_sin t).smul_const v
    exact h1.add h2
  have hγ'd : HasDerivAt γ' (-u) 0 := by
    have h1 := ((Real.hasDerivAt_sin 0).neg).smul_const u
    have h2 := (Real.hasDerivAt_cos 0).smul_const v
    convert h1.add h2 using 1
    simp
  have hγ0 : γ 0 = u := by simp [γ]
  have hγ'0 : γ' 0 = v := by simp [γ']
  have hγc : Continuous γ := by
    simp only [γ]; fun_prop
  have hev : ∀ᶠ y in 𝓝 u, ContDiffAt ℝ 2 F y := hF.eventually (by simp)
  have hev' : ∀ᶠ t in 𝓝 (0 : ℝ), ContDiffAt ℝ 2 F (γ t) := by
    have h := hγc.continuousAt (x := 0)
    rw [ContinuousAt, hγ0] at h
    exact h.eventually hev
  have hderiv : deriv (fun t => F (γ t)) =ᶠ[𝓝 0] fun t => fderiv ℝ F (γ t) (γ' t) := by
    filter_upwards [hev'] with t ht
    exact ((ht.differentiableAt (by norm_num)).hasFDerivAt.comp_hasDerivAt t (hγd t)).deriv
  rw [hderiv.deriv_eq]
  have hF1 : DifferentiableAt ℝ (fderiv ℝ F) u :=
    (hF.fderiv_right (m := 1) (by norm_num)).differentiableAt (by norm_num)
  have hF1' : HasFDerivAt (fderiv ℝ F) (fderiv ℝ (fderiv ℝ F) u) (γ 0) := by
    rw [hγ0]; exact hF1.hasFDerivAt
  have h2 : HasDerivAt (fun t => fderiv ℝ F (γ t) (γ' t))
      (fderiv ℝ (fderiv ℝ F) u (γ' 0) (γ' 0) + fderiv ℝ F (γ 0) (-u)) 0 :=
    (hF1'.comp_hasDerivAt (0 : ℝ) (hγd 0)).clm_apply hγ'd
  rw [h2.deriv, hγ'0, hγ0, map_neg, sub_eq_add_neg]

lemma toLp_greatCircle (z V : Fin 2 → ℂ) (t : ℝ) :
    WithLp.toLp 2 (greatCircle z V t) =
      Real.cos t • WithLp.toLp 2 z + Real.sin t • (WithLp.toLp 2 V : E4) := by
  ext i
  simp [greatCircle, Complex.real_smul]

lemma realInner_comm (u v : Fin 2 → ℂ) : realInner u v = realInner v u := by
  unfold realInner
  refine Finset.sum_congr rfl fun i _ => ?_
  simp only [Complex.mul_re, Complex.conj_re, Complex.conj_im]
  ring

/-- The real inner product of `E4` is `realInner`. -/
lemma inner_toLp (u v : Fin 2 → ℂ) :
    inner ℝ (WithLp.toLp 2 u : E4) (WithLp.toLp 2 v) = realInner u v := by
  simp [realInner, PiLp.inner_apply, Fin.sum_univ_two, Complex.inner]
  ring

lemma norm_toLp_sq (w : Fin 2 → ℂ) : ‖(WithLp.toLp 2 w : E4)‖ ^ 2 = realInner w w := by
  rw [← real_inner_self_eq_norm_sq, inner_toLp]

/-- A point of `ℂ²` is on the round three-sphere exactly when its point of `E4` has norm one. -/
lemma S3_iff_norm (w : Fin 2 → ℂ) : S3 w ↔ ‖(WithLp.toLp 2 w : E4)‖ = 1 := by
  have h : realInner w w = Complex.normSq (w 0) + Complex.normSq (w 1) := by
    simp [realInner, Fin.sum_univ_two, Complex.mul_re, Complex.normSq_apply]
  have h2 := norm_toLp_sq w
  constructor
  · intro hw
    unfold S3 at hw
    have : ‖(WithLp.toLp 2 w : E4)‖ ^ 2 = 1 := by rw [h2, h, hw]
    nlinarith [norm_nonneg (WithLp.toLp 2 w : E4)]
  · intro hn
    unfold S3
    rw [← h, ← h2, hn, one_pow]

/-- The orthonormal frame `z, V₁, V₂, V₃` of `ℝ⁴` at a point of the three-sphere, in `E4`. -/
def sphereFrame (z : Fin 2 → ℂ) : Fin 4 → E4 :=
  ![WithLp.toLp 2 z, WithLp.toLp 2 (turnFrame z 0), WithLp.toLp 2 (turnFrame z 1),
    WithLp.toLp 2 (turnFrame z 2)]

/-- At every point of the three-sphere the frame is orthonormal in `E4` (from
`turnFrame_orthonormal`). -/
lemma sphereFrame_orthonormal {z : Fin 2 → ℂ} (hz : S3 z) : Orthonormal ℝ (sphereFrame z) := by
  rw [orthonormal_iff_ite]
  have h := turnFrame_orthonormal hz
  intro i j
  fin_cases i <;> fin_cases j <;>
    simp only [sphereFrame, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
      Matrix.cons_val_three, Matrix.head_cons, Matrix.tail_cons] <;>
    refine (inner_toLp _ _).trans ?_ <;>
    simp [(h 0 0).1, (h 1 1).1, (h 2 2).1, (h 0 0).2.2,
      (h 0 0).2.1, (h 0 1).2.1, (h 0 2).2.1, (h 1 0).2.1, (h 1 1).2.1, (h 1 2).2.1,
      (h 2 0).2.1, (h 2 1).2.1, (h 2 2).2.1, realInner_comm _ z]

lemma finrank_E4 : Module.finrank ℝ E4 = 4 := by
  rw [← Module.finrank_mul_finrank ℝ ℂ E4, Complex.finrank_real_complex, finrank_euclideanSpace_fin]

/-- The orthonormal basis of `E4` given by the frame at a point of the three-sphere. -/
def sphereBasis {z : Fin 2 → ℂ} (hz : S3 z) : OrthonormalBasis (Fin 4) ℝ E4 :=
  OrthonormalBasis.mk (sphereFrame_orthonormal hz)
    ((sphereFrame_orthonormal hz).linearIndependent.span_eq_top_of_card_eq_finrank
      (by simp [finrank_E4])).ge

/-- Mathlib's Laplacian of `ℝ⁴` at a point of the three-sphere, in the frame there. -/
lemma laplacian_sphere {F : E4 → ℂ} {z : Fin 2 → ℂ} (hz : S3 z) :
    Δ F (WithLp.toLp 2 z) = ∑ i : Fin 4,
      fderiv ℝ (fderiv ℝ F) (WithLp.toLp 2 z) (sphereFrame z i) (sphereFrame z i) := by
  rw [InnerProductSpace.laplacian_eq_iteratedFDeriv_orthonormalBasis F (sphereBasis hz)]
  simp [sphereBasis, iteratedFDeriv_two_apply]

/-- **`Δ_K` and the Laplacian of `ℝ⁴`** (the check's R1b, in Lean): for every function `F` on `ℝ⁴`
twice differentiable at a point `z` of the three-sphere,
`Δ_K F(z) = Δ_{ℝ⁴} F(z) − D²F(z)(z, z) − 3 DF(z) z`, with `Δ_{ℝ⁴}` Mathlib's
`InnerProductSpace.laplacian`. The hypothesis `S3 z` is needed: the identity holds on `S³` and fails
off it (R1 of CHECK-SPIN-BRIDGE, at 50 digits; off `S³` the form `|w|²Δ_{ℝ⁴}F − D²F(w)(w, w) −
3 DF(w) w` holds there, not a Lean statement). The `3` is the number of frame vectors of
`S³ ⊂ ℝ⁴`, produced by the mathematics. DERIVED. -/
theorem roundLaplacian_eq_ambient {F : E4 → ℂ} {z : Fin 2 → ℂ} (hz : S3 z)
    (hF : ContDiffAt ℝ 2 F (WithLp.toLp 2 z)) :
    roundLaplacian (fun w => F (WithLp.toLp 2 w)) z =
      Δ F (WithLp.toLp 2 z) -
        fderiv ℝ (fderiv ℝ F) (WithLp.toLp 2 z) (WithLp.toLp 2 z) (WithLp.toLp 2 z) -
        3 * fderiv ℝ F (WithLp.toLp 2 z) (WithLp.toLp 2 z) := by
  unfold roundLaplacian
  simp only [toLp_greatCircle]
  rw [Fin.sum_univ_three, circle_second_deriv_C2 hF, circle_second_deriv_C2 hF,
    circle_second_deriv_C2 hF, laplacian_sphere hz, Fin.sum_univ_four]
  simp only [sphereFrame, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
    Matrix.cons_val_three, Matrix.head_cons, Matrix.tail_cons]
  ring

/-- For every function on a real normed space that is unchanged along the ray through `x`
(`F (t • x) = F x` for every `t > 0`) and twice differentiable at `x`: `DF(x) x = 0` and
`D²F(x)(x, x) = 0`. DERIVED. -/
theorem radial_derivs_zero {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    {F : E → ℂ} {x : E} (hF : ContDiffAt ℝ 2 F x)
    (h0 : ∀ t : ℝ, 0 < t → F (t • x) = F x) :
    fderiv ℝ F x x = 0 ∧ fderiv ℝ (fderiv ℝ F) x x x = 0 := by
  have hray : ∀ t : ℝ, HasDerivAt (fun s : ℝ => s • x) x t := fun t => by
    simpa using (hasDerivAt_id t).smul_const x
  have hcont : Continuous (fun t : ℝ => t • x) := by fun_prop
  have htend : Tendsto (fun t : ℝ => t • x) (𝓝 1) (𝓝 x) := by
    have := hcont.tendsto 1
    rwa [one_smul] at this
  have hev : ∀ᶠ t in 𝓝 (1 : ℝ), ContDiffAt ℝ 2 F (t • x) :=
    htend.eventually (hF.eventually (by simp))
  have hconst : ∀ t : ℝ, 0 < t → (fun s : ℝ => F (s • x)) =ᶠ[𝓝 t] fun _ => F x := by
    intro t ht
    filter_upwards [lt_mem_nhds ht] with s hs
    exact h0 s hs
  have hd : (fun t : ℝ => fderiv ℝ F (t • x) x) =ᶠ[𝓝 1] fun _ => 0 := by
    filter_upwards [lt_mem_nhds one_pos, hev] with t ht hct
    have h1 : HasDerivAt (fun s : ℝ => F (s • x)) (fderiv ℝ F (t • x) x) t :=
      (hct.differentiableAt (by norm_num)).hasFDerivAt.comp_hasDerivAt t (hray t)
    rw [← h1.deriv, (hconst t ht).deriv_eq, deriv_const]
  refine ⟨by simpa using hd.self_of_nhds, ?_⟩
  have hF1 : DifferentiableAt ℝ (fderiv ℝ F) x :=
    (hF.fderiv_right (m := 1) (by norm_num)).differentiableAt (by norm_num)
  have hF1' : HasFDerivAt (fderiv ℝ F) (fderiv ℝ (fderiv ℝ F) x) ((1 : ℝ) • x) := by
    rw [one_smul]; exact hF1.hasFDerivAt
  have h3 : HasDerivAt (fun t : ℝ => fderiv ℝ F (t • x) x) (fderiv ℝ (fderiv ℝ F) x x x) 1 := by
    have hc := HasFDerivAt.comp_hasDerivAt (f := fun s : ℝ => s • x) (1 : ℝ) hF1' (hray 1)
    convert hc.clm_apply (hasDerivAt_const (1 : ℝ) x) using 1
    all_goals simp only [Function.comp_apply, map_zero, add_zero]
  rw [← h3.deriv, hd.deriv_eq, deriv_const]

/-- **The bridge (C2 of the check): on the frozen goal's carrier, at every point of the three-sphere,
the draft's `Δ_K` is minus the Pilot's operator (`−Δ_K = negRoundLap`).** For every `k`, every `F`
with `Pilot.MF.Carrier.SmoothRightChar k F` and every point `z` of the three-sphere: `Δ_K (F ∘ toLp)(z) = −(negRoundLap F)(z)`. Only the smoothness off the origin
and the degree zero of the carrier are used. DERIVED. -/
theorem roundLaplacian_eq_negRoundLap {k : ℤ} {F : E4 → ℂ}
    (hF : Pilot.MF.Carrier.SmoothRightChar k F) {z : Fin 2 → ℂ} (hz : S3 z) :
    roundLaplacian (fun w => F (WithLp.toLp 2 w)) z =
      -Pilot.MF.Carrier.negRoundLap F (WithLp.toLp 2 z) := by
  set Z : E4 := WithLp.toLp 2 z with hZdef
  have hn : ‖Z‖ = 1 := (S3_iff_norm z).1 hz
  have hZ0 : Z ≠ 0 := by intro h; rw [h, norm_zero] at hn; exact zero_ne_one hn
  have hopen : IsOpen {y : E4 | y ≠ 0} := isOpen_ne
  have hC : ContDiffAt ℝ 2 F Z :=
    (hF.1.contDiffAt (hopen.mem_nhds hZ0)).of_le (WithTop.coe_le_coe.2 le_top)
  have hdeg : ∀ t : ℝ, 0 < t → F (t • Z) = F Z := fun t ht => by
    rw [← Complex.coe_smul]; exact hF.2.1 t Z ht
  obtain ⟨h1, h2⟩ := radial_derivs_zero hC hdeg
  rw [roundLaplacian_eq_ambient hz hC, ← hZdef, h1, h2]
  unfold Pilot.MF.Carrier.negRoundLap
  rw [hn, Complex.ofReal_one, inv_one, one_smul, neg_neg,
    InnerProductSpace.laplacianWithin_eq_iteratedFDerivWithin_orthonormalBasis F
      hopen.uniqueDiffOn hZ0 (sphereBasis hz),
    InnerProductSpace.laplacian_eq_iteratedFDeriv_orthonormalBasis F (sphereBasis hz)]
  simp only [iteratedFDerivWithin_of_isOpen 2 hopen hZ0]
  ring

/-! #### What the bridge carries over to the Pilot's carrier -/

/-- The point `x/‖x‖`, written as the Pilot writes it inside `negRoundLap`. -/
def unitE (x : E4) : E4 := (‖x‖⁻¹ : ℂ) • x

lemma unitE_eq_real_smul (x : E4) : unitE x = ‖x‖⁻¹ • x := by
  rw [unitE, ← Complex.ofReal_inv, Complex.coe_smul]

lemma norm_unitE {x : E4} (hx : x ≠ 0) : ‖unitE x‖ = 1 := by
  rw [unitE_eq_real_smul, norm_smul, norm_inv, norm_norm, inv_mul_cancel₀ (norm_ne_zero_iff.2 hx)]

lemma unitE_of_norm_one {x : E4} (h : ‖x‖ = 1) : unitE x = x := by
  rw [unitE_eq_real_smul, h, inv_one, one_smul]

lemma negRoundLap_unitE (F : E4 → ℂ) {x : E4} (hx : x ≠ 0) :
    Pilot.MF.Carrier.negRoundLap F (unitE x) = Pilot.MF.Carrier.negRoundLap F x := by
  show -(InnerProductSpace.laplacianWithin F {y | y ≠ 0} (unitE (unitE x))) =
    -(InnerProductSpace.laplacianWithin F {y | y ≠ 0} (unitE x))
  rw [unitE_of_norm_one (norm_unitE hx)]

lemma S3_ofLp_unitE {x : E4} (hx : x ≠ 0) : S3 (WithLp.ofLp (unitE x)) := by
  rw [S3_iff_norm, WithLp.toLp_ofLp]; exact norm_unitE hx

/-- A function unchanged along every ray takes at `x/‖x‖` its value at `x`. -/
lemma ray_unitE {F : E4 → ℂ} (h0 : ∀ (t : ℝ) x, 0 < t → F ((t : ℂ) • x) = F x) {x : E4}
    (hx : x ≠ 0) : F (unitE x) = F x := by
  rw [unitE, ← Complex.ofReal_inv]
  exact h0 _ x (inv_pos.2 (norm_pos_iff.2 hx))

lemma toLp_ne_zero {z : Fin 2 → ℂ} (hz : S3 z) : (WithLp.toLp 2 z : E4) ≠ 0 := by
  intro h
  have := (S3_iff_norm z).1 hz
  rw [h, norm_zero] at this
  exact zero_ne_one this

/-- **The eigen-equations on the two carriers are one** (by the bridge): for every `F` of the
Pilot's carrier and every `λ ∈ ℂ`, `−Δ_K (F ∘ toLp) = λ (F ∘ toLp)` at every point of the
three-sphere exactly when `negRoundLap F = λ F` at every point other than the origin. DERIVED. -/
theorem negRoundLap_eigen_iff {k : ℤ} {F : E4 → ℂ}
    (hF : Pilot.MF.Carrier.SmoothRightChar k F) (lam : ℂ) :
    (∀ z, S3 z → -roundLaplacian (fun w => F (WithLp.toLp 2 w)) z = lam * F (WithLp.toLp 2 z)) ↔
      ∀ x : E4, x ≠ 0 → Pilot.MF.Carrier.negRoundLap F x = lam * F x := by
  constructor
  · intro h x hx
    have hw := S3_ofLp_unitE hx
    have h1 := h _ hw
    rw [roundLaplacian_eq_negRoundLap hF hw, neg_neg, WithLp.toLp_ofLp] at h1
    rw [← negRoundLap_unitE F hx, h1, ray_unitE hF.2.1 hx]
  · intro h z hz
    rw [roundLaplacian_eq_negRoundLap hF hz, neg_neg]
    exact h _ (toLp_ne_zero hz)

/-- The extension of a function on `ℂ²` that is constant along every ray: `x ↦ G(x/‖x‖)`. -/
def rayExt (G : (Fin 2 → ℂ) → ℂ) (x : E4) : ℂ := G (WithLp.ofLp (unitE x))

lemma rayExt_S3 (G : (Fin 2 → ℂ) → ℂ) {z : Fin 2 → ℂ} (hz : S3 z) :
    rayExt G (WithLp.toLp 2 z) = G z := by
  rw [rayExt, unitE_of_norm_one ((S3_iff_norm z).1 hz), WithLp.ofLp_toLp]

lemma unitE_smul_pos {t : ℝ} (ht : 0 < t) (x : E4) : unitE ((t : ℂ) • x) = unitE x := by
  rw [unitE_eq_real_smul, unitE_eq_real_smul, Complex.coe_smul, norm_smul, Real.norm_eq_abs,
    abs_of_pos ht, smul_smul]
  by_cases hx : x = 0
  · simp [hx]
  · have hn : ‖x‖ ≠ 0 := norm_ne_zero_iff.2 hx
    congr 1
    field_simp

lemma unitE_exp_smul (ξ : ℝ) (x : E4) :
    unitE (Complex.exp (ξ * Complex.I) • x) = Complex.exp (ξ * Complex.I) • unitE x := by
  rw [unitE, unitE, norm_smul, Complex.norm_exp_ofReal_mul_I, one_mul, smul_comm]

lemma ofLp_exp_smul (ξ : ℝ) (y : E4) :
    WithLp.ofLp (Complex.exp (ξ * Complex.I) • y) = rightTurn ξ (WithLp.ofLp y) := by
  funext i
  simp [rightTurn]

lemma contDiffAt_unitE {x : E4} (hx : x ≠ 0) : ContDiffAt ℝ (⊤ : ℕ∞) unitE x := by
  have h : unitE = fun y : E4 => ‖y‖⁻¹ • y := funext unitE_eq_real_smul
  rw [h]
  exact ((contDiffAt_norm ℝ hx).inv (norm_ne_zero_iff.2 hx)).smul contDiffAt_id

/-- **Every smooth function of character `k` on `ℂ²` gives a member of the Pilot's carrier**, its
extension constant along every ray, equal to it on the three-sphere (`rayExt_S3`). DERIVED. -/
theorem rayExt_smoothRightChar {k : ℤ} {G : (Fin 2 → ℂ) → ℂ} (hG : ContDiff ℝ (⊤ : ℕ∞) G)
    (hchar : ∀ (ξ : ℝ) (z : Fin 2 → ℂ),
      G (rightTurn ξ z) = Complex.exp (-((k : ℂ) * ξ) * Complex.I) * G z) :
    Pilot.MF.Carrier.SmoothRightChar k (rayExt G) := by
  refine ⟨fun x hx => ?_, fun t x ht => ?_, fun ξ x => ?_⟩
  · have h1 : ContDiffAt ℝ (⊤ : ℕ∞) (fun y : E4 => WithLp.ofLp (unitE y)) x :=
      (PiLp.contDiff_ofLp (𝕜 := ℝ)).contDiffAt.comp x (contDiffAt_unitE hx)
    exact (hG.contDiffAt.comp x h1).contDiffWithinAt
  · simp only [rayExt, unitE_smul_pos ht]
  · simp only [rayExt, unitE_exp_smul, ofLp_exp_smul, hchar]

/-- **S1 (ii), existence, on the frozen goal's carrier** (carried over from
`round_character_existence` by the bridge): for every winding `k` and every level `h`, a member of
the Pilot's carrier, nonzero off the origin, with `negRoundLap F = ℓ(ℓ + 2) F` at every point other
than the origin, `ℓ = |k| + 2h` (the extension constant along every ray of the harmonic
`z₂^p z̄₁^q`). DERIVED. -/
theorem pilot_round_character_existence (k : ℤ) (h : ℕ) :
    ∃ F : E4 → ℂ, Pilot.MF.Carrier.SmoothRightChar k F ∧ (∃ x : E4, x ≠ 0 ∧ F x ≠ 0) ∧
      ∀ x : E4, x ≠ 0 → Pilot.MF.Carrier.negRoundLap F x =
        ((k.natAbs + 2 * h : ℕ) : ℂ) * (((k.natAbs + 2 * h : ℕ) : ℂ) + 2) * F x := by
  obtain ⟨P, -, ⟨z, hz, hPz⟩, hchar, heig⟩ := round_character_existence k h
  have hF := rayExt_smoothRightChar (polyFun_contDiff P) hchar
  refine ⟨rayExt (polyFun P), hF, ⟨_, toLp_ne_zero hz, by rw [rayExt_S3 _ hz]; exact hPz⟩, ?_⟩
  refine (negRoundLap_eigen_iff hF _).1 fun w hw => ?_
  rw [roundLaplacian_congr hw (fun v hv => rayExt_S3 (polyFun P) hv), heig w hw, rayExt_S3 _ hw]

/-- **S1 (ii), exhaustion, on the frozen goal's carrier, among the functions that are polynomial on
the three-sphere** (carried over from `round_character_exhaustion_poly` by the bridge): for every
member `F` of the Pilot's carrier equal on the three-sphere to a polynomial of winding `k`, nonzero
off the origin, with `negRoundLap F = λF` off the origin: `λ = ℓ(ℓ + 2)`, `ℓ = |k| + 2h`. DERIVED. -/
theorem pilot_exhaustion_poly {k : ℤ} {lam : ℂ} {F : E4 → ℂ}
    (hF : Pilot.MF.Carrier.SmoothRightChar k F) {P : MvPolynomial Var ℂ}
    (hP : P ∈ windingSubmodule k) (hFP : ∀ z, S3 z → F (WithLp.toLp 2 z) = polyFun P z)
    (hne : ∃ x : E4, x ≠ 0 ∧ F x ≠ 0)
    (heig : ∀ x : E4, x ≠ 0 → Pilot.MF.Carrier.negRoundLap F x = lam * F x) :
    ∃ h : ℕ, lam = ((k.natAbs + 2 * h : ℕ) : ℂ) * (((k.natAbs + 2 * h : ℕ) : ℂ) + 2) := by
  have hS := (negRoundLap_eigen_iff hF lam).2 heig
  refine round_character_exhaustion_poly hP ?_ fun z hz => ?_
  · obtain ⟨x, hx, hFx⟩ := hne
    refine ⟨_, S3_ofLp_unitE hx, ?_⟩
    rw [← hFP _ (S3_ofLp_unitE hx), WithLp.toLp_ofLp, ray_unitE hF.2.1 hx]
    exact hFx
  · rw [← roundLaplacian_congr hz hFP, hS z hz, hFP z hz]

/-- Instance of `leftTurn_eigen` (this file). **Every turn carries every eigenfunction of the
Pilot's operator to an eigenfunction of `Δ_K` on `S³` with the same `λ`** (carried over by the
bridge): for every member `F` of the Pilot's carrier with `negRoundLap F = λF` off the origin and
every `g ∈ SU(2)`, the turned function `T_g (F ∘ toLp)` has `−Δ_K = λ` at every point of the
three-sphere. The form on the Pilot's carrier, in the Pilot's operator, is `B3a_turn_in_carrier`
with `B3b_pilot_turn_eigen` (below). DERIVED. -/
theorem pilot_leftTurn_eigen {k : ℤ} {F : E4 → ℂ} (hF : Pilot.MF.Carrier.SmoothRightChar k F)
    {lam : ℂ} (heig : ∀ x : E4, x ≠ 0 → Pilot.MF.Carrier.negRoundLap F x = lam * F x)
    {g : Matrix (Fin 2) (Fin 2) ℂ} (hg : g ∈ Matrix.specialUnitaryGroup (Fin 2) ℂ)
    {z : Fin 2 → ℂ} (hz : S3 z) :
    -roundLaplacian (leftTurn g (fun w => F (WithLp.toLp 2 w))) z =
      lam * leftTurn g (fun w => F (WithLp.toLp 2 w)) z :=
  leftTurn_eigen hg ((negRoundLap_eigen_iff hF lam).2 heig) hz

/-! #### B3 of CHECK-SPIN-BRIDGE (CB2): the turn of a member of the Pilot's carrier is a member, and
an eigenfunction of the Pilot's operator off the origin (what `pilot_leftTurn_eigen` does not state).
Statements, docstrings and proofs are the checker's, word for word. -/

/-- The turn `T_g` on functions on `E4`. -/
def leftTurnE (g : Matrix (Fin 2) (Fin 2) ℂ) (F : E4 → ℂ) : E4 → ℂ :=
  fun x => F (WithLp.toLp 2 (act (star g) (WithLp.ofLp x)))

lemma act_contDiff (h : Matrix (Fin 2) (Fin 2) ℂ) :
    ContDiff ℝ (⊤ : ℕ∞) (fun x : E4 => (WithLp.toLp 2 (act h (WithLp.ofLp x)) : E4)) := by
  have h1 : ContDiff ℝ (⊤ : ℕ∞) (fun v : Fin 2 → ℂ => act h v) := by
    rw [contDiff_pi]
    intro i
    simp only [act_apply]
    fun_prop
  exact PiLp.contDiff_toLp.comp (h1.comp PiLp.contDiff_ofLp)

lemma act_smul (h : Matrix (Fin 2) (Fin 2) ℂ) (c : ℂ) (x : E4) :
    (WithLp.toLp 2 (act h (WithLp.ofLp (c • x))) : E4) = c • WithLp.toLp 2 (act h (WithLp.ofLp x)) := by
  ext i
  simp [act_apply]
  ring

lemma act_ne_zero {g : Matrix (Fin 2) (Fin 2) ℂ} (hg : g ∈ Matrix.specialUnitaryGroup (Fin 2) ℂ)
    {x : E4} (hx : x ≠ 0) : (WithLp.toLp 2 (act (star g) (WithLp.ofLp x)) : E4) ≠ 0 := by
  intro h0
  apply hx
  have hu : g * star g = 1 := (Matrix.mem_unitaryGroup_iff.1 (Matrix.mem_specialUnitaryGroup_iff.1 hg).1)
  have h1 : act (star g) (WithLp.ofLp x) = 0 := by
    have := congrArg WithLp.ofLp h0
    simpa using this
  have h2 : act g (act (star g) (WithLp.ofLp x)) = WithLp.ofLp x := by
    rw [act, act, Matrix.mulVec_mulVec, hu, Matrix.one_mulVec]
  rw [h1] at h2
  have h3 : WithLp.ofLp x = 0 := by rw [← h2]; simp [act]
  have := congrArg (WithLp.toLp 2) h3
  simpa using this

/-- B3a. For every `k`, every member `F` of the Pilot's carrier and every `g ∈ SU(2)`, the turned
function `T_g F` is a member of the Pilot's carrier. -/
theorem B3a_turn_in_carrier {k : ℤ} {F : E4 → ℂ} (hF : Pilot.MF.Carrier.SmoothRightChar k F)
    {g : Matrix (Fin 2) (Fin 2) ℂ} (hg : g ∈ Matrix.specialUnitaryGroup (Fin 2) ℂ) :
    Pilot.MF.Carrier.SmoothRightChar k (leftTurnE g F) := by
  refine ⟨fun x hx => ?_, fun t x ht => ?_, fun ξ x => ?_⟩
  · have hFat : ContDiffAt ℝ (⊤ : ℕ∞) F (WithLp.toLp 2 (act (star g) (WithLp.ofLp x))) :=
      hF.1.contDiffAt (isOpen_ne.mem_nhds (act_ne_zero hg hx))
    exact (hFat.comp x (act_contDiff (star g)).contDiffAt).contDiffWithinAt
  · simp only [leftTurnE, act_smul]
    exact hF.2.1 t _ ht
  · simp only [leftTurnE, act_smul]
    exact hF.2.2 ξ _

/-- B3b. For every member `F` of the Pilot's carrier with `negRoundLap F = λF` off the origin and
every `g ∈ SU(2)`: `negRoundLap (T_g F) = λ T_g F` off the origin. -/
theorem B3b_pilot_turn_eigen {k : ℤ} {F : E4 → ℂ} (hF : Pilot.MF.Carrier.SmoothRightChar k F)
    {lam : ℂ} (heig : ∀ x : E4, x ≠ 0 → Pilot.MF.Carrier.negRoundLap F x = lam * F x)
    {g : Matrix (Fin 2) (Fin 2) ℂ} (hg : g ∈ Matrix.specialUnitaryGroup (Fin 2) ℂ) :
    ∀ x : E4, x ≠ 0 →
      Pilot.MF.Carrier.negRoundLap (leftTurnE g F) x = lam * leftTurnE g F x := by
  have hT := B3a_turn_in_carrier hF hg
  refine (negRoundLap_eigen_iff hT lam).1 fun z hz => ?_
  have e : (fun w => leftTurnE g F (WithLp.toLp 2 w)) = leftTurn g (fun w => F (WithLp.toLp 2 w)) := by
    funext w
    simp [leftTurnE, leftTurn]
  rw [e]
  exact pilot_leftTurn_eigen hF heig hg hz

/-- GAP 1 in the draft's form: the statement of `round_character_spectrum_smooth_exhaustion`. -/
def SmoothExhaustion : Prop :=
  ∀ (k : ℤ) (lam : ℝ) (F : (Fin 2 → ℂ) → ℂ), ContDiff ℝ (⊤ : ℕ∞) F →
    (∀ (ξ : ℝ) (z : Fin 2 → ℂ),
      F (rightTurn ξ z) = Complex.exp (-((k : ℂ) * ξ) * Complex.I) * F z) →
    (∃ z, S3 z ∧ F z ≠ 0) → (∀ z, S3 z → -roundLaplacian F z = (lam : ℂ) * F z) →
    ∃ h : ℕ, lam = ((k.natAbs + 2 * h : ℕ) : ℝ) * (((k.natAbs + 2 * h : ℕ) : ℝ) + 2)

/-- GAP 1 on the frozen goal's carrier (the Pilot's `SmoothRightChar` and `negRoundLap`), at every
point other than the origin: the leaf `Pilot.Leaf.rcs_exhaustion` read on that carrier. By `B6c`
(`B6c_goal_iff_gap1`) it is also the leaf `rcs_exhaustion` on the carrier type, the origin
included. -/
def PilotSmoothExhaustion : Prop :=
  ∀ (k : ℤ) (lam : ℝ) (F : E4 → ℂ), Pilot.MF.Carrier.SmoothRightChar k F →
    (∃ x : E4, x ≠ 0 ∧ F x ≠ 0) →
    (∀ x : E4, x ≠ 0 → Pilot.MF.Carrier.negRoundLap F x = (lam : ℂ) * F x) →
    ∃ h : ℕ, lam = ((k.natAbs + 2 * h : ℕ) : ℝ) * (((k.natAbs + 2 * h : ℕ) : ℝ) + 2)

/-- The draft's form of GAP 1 follows from its form on the Pilot's carrier (by `rayExt`). -/
theorem smoothExhaustion_of_pilot (hX : PilotSmoothExhaustion) : SmoothExhaustion := by
  intro k lam G hG hchar hne heig
  have hF := rayExt_smoothRightChar hG hchar
  refine hX k lam (rayExt G) hF ?_ ((negRoundLap_eigen_iff hF lam).1 fun z hz => ?_)
  · obtain ⟨z, hz, hGz⟩ := hne
    exact ⟨_, toLp_ne_zero hz, by rw [rayExt_S3 G hz]; exact hGz⟩
  · rw [roundLaplacian_congr hz (fun v hv => rayExt_S3 G hv), heig z hz, rayExt_S3 G hz]

/-- A smooth cut-off: `0` on `(−∞, 1/2]`, `1` on `[1, ∞)`. -/
def cutoff (r : ℝ) : ℝ := Real.smoothTransition (2 * r - 1)

/-- The extension of a member of the Pilot's carrier to a smooth function on all of `ℂ²`:
`w ↦ ψ(|w|) F(w)`, `ψ` the cut-off; it equals `F` on the three-sphere (`cutExt_S3`). -/
def cutExt (F : E4 → ℂ) (w : Fin 2 → ℂ) : ℂ :=
  (cutoff ‖(WithLp.toLp 2 w : E4)‖ : ℂ) * F (WithLp.toLp 2 w)

lemma cutExt_S3 (F : E4 → ℂ) {z : Fin 2 → ℂ} (hz : S3 z) : cutExt F z = F (WithLp.toLp 2 z) := by
  rw [cutExt, (S3_iff_norm z).1 hz, cutoff, Real.smoothTransition.one_of_one_le (by norm_num)]
  simp

lemma cutExt_contDiff {k : ℤ} {F : E4 → ℂ} (hF : Pilot.MF.Carrier.SmoothRightChar k F) :
    ContDiff ℝ (⊤ : ℕ∞) (cutExt F) := by
  rw [contDiff_iff_contDiffAt]
  intro w
  have hto : ContDiff ℝ (⊤ : ℕ∞) (fun v : Fin 2 → ℂ => (WithLp.toLp 2 v : E4)) :=
    PiLp.contDiff_toLp
  by_cases hw : (WithLp.toLp 2 w : E4) = 0
  · have hc : Continuous fun v : Fin 2 → ℂ => ‖(WithLp.toLp 2 v : E4)‖ := hto.continuous.norm
    have hsmall : ∀ᶠ v in 𝓝 w, ‖(WithLp.toLp 2 v : E4)‖ < 1 / 2 :=
      hc.continuousAt.eventually
        (gt_mem_nhds (by show ‖(WithLp.toLp 2 w : E4)‖ < 1 / 2; rw [hw, norm_zero]; norm_num))
    have hzero : cutExt F =ᶠ[𝓝 w] fun _ => 0 := by
      filter_upwards [hsmall] with v hv
      rw [cutExt, cutoff, Real.smoothTransition.zero_of_nonpos (by linarith)]
      simp
    exact contDiffAt_const.congr_of_eventuallyEq hzero
  · have hFat : ContDiffAt ℝ (⊤ : ℕ∞) F (WithLp.toLp 2 w) :=
      hF.1.contDiffAt (isOpen_ne.mem_nhds hw)
    have h1 : ContDiffAt ℝ (⊤ : ℕ∞) (fun v : Fin 2 → ℂ => F (WithLp.toLp 2 v)) w :=
      hFat.comp w hto.contDiffAt
    have hs : ContDiff ℝ (⊤ : ℕ∞) cutoff := by
      unfold cutoff
      exact Real.smoothTransition.contDiff.comp ((contDiff_const.mul contDiff_id).sub contDiff_const)
    have h2 : ContDiffAt ℝ (⊤ : ℕ∞) (fun v : Fin 2 → ℂ => cutoff ‖(WithLp.toLp 2 v : E4)‖) w :=
      hs.contDiffAt.comp w ((contDiffAt_norm ℝ hw).comp w hto.contDiffAt)
    have h3 : ContDiffAt ℝ (⊤ : ℕ∞)
        (fun v : Fin 2 → ℂ => ((cutoff ‖(WithLp.toLp 2 v : E4)‖ : ℝ) : ℂ)) w :=
      Complex.ofRealCLM.contDiff.contDiffAt.comp w h2
    exact h3.mul h1

lemma cutExt_char {k : ℤ} {F : E4 → ℂ} (hF : Pilot.MF.Carrier.SmoothRightChar k F) (ξ : ℝ)
    (w : Fin 2 → ℂ) :
    cutExt F (rightTurn ξ w) = Complex.exp (-((k : ℂ) * ξ) * Complex.I) * cutExt F w := by
  have e : (WithLp.toLp 2 (rightTurn ξ w) : E4) = Complex.exp (ξ * Complex.I) • WithLp.toLp 2 w := by
    ext i; simp [rightTurn]
  rw [cutExt, cutExt, e, norm_smul, Complex.norm_exp_ofReal_mul_I, one_mul, hF.2.2]
  ring

/-- The form of GAP 1 on the Pilot's carrier follows from the draft's form (by `cutExt`). -/
theorem pilotExhaustion_of_smooth (hX : SmoothExhaustion) : PilotSmoothExhaustion := by
  intro k lam F hF hne heig
  have hS := (negRoundLap_eigen_iff hF lam).2 heig
  refine hX k lam (cutExt F) (cutExt_contDiff hF) (cutExt_char hF) ?_ fun z hz => ?_
  · obtain ⟨x, hx, hFx⟩ := hne
    refine ⟨_, S3_ofLp_unitE hx, ?_⟩
    rw [cutExt_S3 F (S3_ofLp_unitE hx), WithLp.toLp_ofLp, ray_unitE hF.2.1 hx]
    exact hFx
  · rw [roundLaplacian_congr hz (fun v hv => cutExt_S3 F hv), hS z hz, cutExt_S3 F hz]

/-- **GAP 1 is one statement on the two carriers**: the draft's smooth exhaustion and the
exhaustion on the frozen goal's carrier (the Pilot's) imply each other. So the one `sorry`
(`round_character_spectrum_smooth_exhaustion`) is the frozen goal's exhaustion leaf, read off the
origin, and nothing proved here depends on it; with `B6c_goal_iff_gap1` (below) it is the frozen
goal itself on the Pilot's carrier as a type (`B6d_goal_iff_draft_gap`). DERIVED. -/
theorem smoothExhaustion_iff_pilot : SmoothExhaustion ↔ PilotSmoothExhaustion :=
  ⟨pilotExhaustion_of_smooth, smoothExhaustion_of_pilot⟩

/-! #### B4 to B6 of CHECK-SPIN-BRIDGE (CB3): the Pilot's leaf `round_carrier_closed`, the origin,
and the frozen goal on the Pilot's carrier as a type (formerly GAP 6, now closed). Statements,
docstrings and proofs are the checker's, word for word; the namespace `SpaceSpin.CheckBridge` is
dropped and the names are kept. -/

/-! ##### B4. GAP 6 (now closed), the leaf `round_carrier_closed`, off the origin -/

/-- Multiplication by `e^{iξ}`, a real linear isometry of `E4`. -/
def rotE (ξ : ℝ) : E4 ≃ₗᵢ[ℝ] E4 where
  toFun x := Complex.exp (ξ * Complex.I) • x
  invFun x := Complex.exp (-(ξ * Complex.I)) • x
  map_add' x y := smul_add _ x y
  map_smul' r x := by
    simp only [RingHom.id_apply]
    rw [smul_comm]
  left_inv x := by
    simp only [smul_smul, ← Complex.exp_add, neg_add_cancel, Complex.exp_zero, one_smul]
  right_inv x := by
    simp only [smul_smul, ← Complex.exp_add, add_neg_cancel, Complex.exp_zero, one_smul]
  norm_map' x := by
    simp only [LinearEquiv.coe_mk, LinearMap.coe_mk, AddHom.coe_mk, norm_smul,
      Complex.norm_exp_ofReal_mul_I, one_mul]

lemma rotE_apply (ξ : ℝ) (x : E4) : rotE ξ x = Complex.exp (ξ * Complex.I) • x := rfl

/-- B4a. Mathlib's Laplacian within `{y ≠ 0}` commutes with `x ↦ e^{iξ}x` at every point other than
the origin, for EVERY function (no smoothness): from `ContinuousLinearEquiv.iteratedFDerivWithin_comp_right`
(`Mathlib/Analysis/Calculus/ContDiff/Basic.lean` line 430) and the formula of the Laplacian in any
orthonormal basis. -/
theorem B4a_laplacianWithin_rot (F : E4 → ℂ) (ξ : ℝ) {x : E4} (hx : x ≠ 0) :
    InnerProductSpace.laplacianWithin (F ∘ rotE ξ) {y : E4 | y ≠ 0} x =
      InnerProductSpace.laplacianWithin F {y : E4 | y ≠ 0} (rotE ξ x) := by
  set s : Set E4 := {y : E4 | y ≠ 0} with hsdef
  have hs : UniqueDiffOn ℝ s := isOpen_ne.uniqueDiffOn
  have hgx : rotE ξ x ∈ s := by
    show rotE ξ x ≠ 0
    rw [← (rotE ξ).map_zero]
    exact (rotE ξ).injective.ne hx
  have hpre : (rotE ξ).toContinuousLinearEquiv ⁻¹' s = s := by
    ext y
    show rotE ξ y ≠ 0 ↔ y ≠ 0
    constructor
    · intro h h0
      exact h (by rw [h0, map_zero])
    · intro h h0
      exact h ((rotE ξ).injective (by rw [h0, map_zero]))
  have key := (rotE ξ).toContinuousLinearEquiv.iteratedFDerivWithin_comp_right F hs hgx 2
  rw [hpre] at key
  let b := stdOrthonormalBasis ℝ E4
  rw [InnerProductSpace.laplacianWithin_eq_iteratedFDerivWithin_orthonormalBasis _ hs hx b,
    InnerProductSpace.laplacianWithin_eq_iteratedFDerivWithin_orthonormalBasis _ hs hgx
      (b.map (rotE ξ))]
  refine Finset.sum_congr rfl fun i _ => ?_
  have hF : (F ∘ (rotE ξ).toContinuousLinearEquiv) = F ∘ rotE ξ := rfl
  rw [← hF, key]
  simp only [ContinuousMultilinearMap.compContinuousLinearMap_apply, OrthonormalBasis.map_apply]
  congr 1
  funext j
  fin_cases j <;> rfl

/-- B4b. The character clause of `round_carrier_closed` at every point other than the origin: for
every `k`, every member `F` of the Pilot's carrier, every `ξ` and every `x ≠ 0`,
`negRoundLap F (e^{iξ}x) = e^{−ikξ} negRoundLap F x`. -/
theorem B4b_negRoundLap_char {k : ℤ} {F : E4 → ℂ} (hF : Pilot.MF.Carrier.SmoothRightChar k F)
    (ξ : ℝ) {x : E4} (hx : x ≠ 0) :
    Pilot.MF.Carrier.negRoundLap F (Complex.exp (ξ * Complex.I) • x) =
      Complex.exp (-(k * ξ) * Complex.I) * Pilot.MF.Carrier.negRoundLap F x := by
  have hu : unitE x ≠ 0 := by
    intro h; have := norm_unitE hx; rw [h, norm_zero] at this; exact zero_ne_one this
  have hcomp : F ∘ rotE ξ = Complex.exp (-(k * ξ) * Complex.I) • F := by
    funext y
    simp only [Function.comp_apply, rotE_apply, Pi.smul_apply, smul_eq_mul]
    exact hF.2.2 ξ y
  have hC : ContDiffWithinAt ℝ 2 F {y : E4 | y ≠ 0} (unitE x) :=
    ((hF.1 _ hu).of_le (WithTop.coe_le_coe.2 le_top))
  show -(InnerProductSpace.laplacianWithin F {y | y ≠ 0} (unitE (Complex.exp (ξ * Complex.I) • x))) =
    Complex.exp (-(k * ξ) * Complex.I) * -(InnerProductSpace.laplacianWithin F {y | y ≠ 0} (unitE x))
  rw [unitE_exp_smul, ← rotE_apply, ← B4a_laplacianWithin_rot F ξ hu, hcomp,
    InnerProductSpace.laplacianWithin_smul _ hC isOpen_ne.uniqueDiffOn hu, smul_eq_mul]
  ring

/-- B4c. The degree-zero clause of `round_carrier_closed`, at every point (by the definition). -/
theorem B4c_negRoundLap_degree_zero (F : E4 → ℂ) (t : ℝ) (x : E4) (ht : 0 < t) :
    Pilot.MF.Carrier.negRoundLap F ((t : ℂ) • x) = Pilot.MF.Carrier.negRoundLap F x := by
  show -(InnerProductSpace.laplacianWithin F {y | y ≠ 0} (unitE ((t : ℂ) • x))) =
    -(InnerProductSpace.laplacianWithin F {y | y ≠ 0} (unitE x))
  rw [unitE_smul_pos ht]

/-- B4d. The smoothness clause of `round_carrier_closed`: for every member `F` of the Pilot's
carrier, `negRoundLap F` is smooth off the origin. -/
theorem B4d_negRoundLap_smooth {k : ℤ} {F : E4 → ℂ} (hF : Pilot.MF.Carrier.SmoothRightChar k F) :
    ContDiffOn ℝ (⊤ : ℕ∞) (Pilot.MF.Carrier.negRoundLap F) {x : E4 | x ≠ 0} := by
  set s : Set E4 := {y : E4 | y ≠ 0} with hsdef
  have hs : UniqueDiffOn ℝ s := isOpen_ne.uniqueDiffOn
  let b := stdOrthonormalBasis ℝ E4
  have hL : ContDiffOn ℝ (⊤ : ℕ∞) (InnerProductSpace.laplacianWithin F s) s := by
    intro y hy
    have h2 : ContDiffWithinAt ℝ (⊤ : ℕ∞) (iteratedFDerivWithin ℝ 2 F s) s y :=
      (hF.1 y hy).iteratedFDerivWithin_right hs (by simp) hy
    have hsum : ContDiffWithinAt ℝ (⊤ : ℕ∞)
        (fun w => ∑ i, iteratedFDerivWithin ℝ 2 F s w ![b i, b i]) s y := by
      refine ContDiffWithinAt.sum fun i _ => ?_
      exact (ContinuousMultilinearMap.apply ℝ (fun _ : Fin 2 => E4) ℂ ![b i, b i]).contDiff
        |>.contDiffAt.comp_contDiffWithinAt y h2
    refine hsum.congr (fun w hw => ?_) ?_
    · exact InnerProductSpace.laplacianWithin_eq_iteratedFDerivWithin_orthonormalBasis F hs hw b
    · exact InnerProductSpace.laplacianWithin_eq_iteratedFDerivWithin_orthonormalBasis F hs hy b
  have hU : ContDiffOn ℝ (⊤ : ℕ∞) unitE s := fun y hy => (contDiffAt_unitE hy).contDiffWithinAt
  have hmaps : Set.MapsTo unitE s s := fun y hy => by
    show unitE y ≠ 0
    intro h; have := norm_unitE hy; rw [h, norm_zero] at this; exact zero_ne_one this
  have : Pilot.MF.Carrier.negRoundLap F = fun x => -(InnerProductSpace.laplacianWithin F s (unitE x)) :=
    rfl
  rw [this]
  exact (hL.comp hU hmaps).neg

/-- B4e. What is left of `round_carrier_closed`: the leaf holds for every `k` and every member `F`
exactly when `negRoundLap F` satisfies the character clause at the origin. -/
theorem B4e_round_carrier_closed_iff_origin :
    Pilot.Leaf.round_carrier_closed ↔
      ∀ (k : ℤ) (F : E4 → ℂ), Pilot.MF.Carrier.SmoothRightChar k F → ∀ ξ : ℝ,
        Pilot.MF.Carrier.negRoundLap F (Complex.exp (ξ * Complex.I) • (0 : E4)) =
          Complex.exp (-(k * ξ) * Complex.I) * Pilot.MF.Carrier.negRoundLap F 0 := by
  constructor
  · intro h k F hF ξ
    exact (h k F hF).2.2 ξ 0
  · intro h k F hF
    refine ⟨B4d_negRoundLap_smooth hF, fun t x ht => B4c_negRoundLap_degree_zero F t x ht,
      fun ξ x => ?_⟩
    by_cases hx : x = 0
    · subst hx; exact h k F hF ξ
    · exact B4b_negRoundLap_char hF ξ hx

/-! ##### B5. The origin: Mathlib's Laplacian within `{y ≠ 0}` is its Laplacian, and it is `0` at the
origin on every degree-zero function -/

/-- For every function `g` on `E4`, its derivative within `{y ≠ 0}` is its derivative, at every
point, the origin included (the set and `E4` agree near the origin, away from the origin). -/
lemma fderivWithin_punctured {G : Type*} [NormedAddCommGroup G] [NormedSpace ℝ G] (g : E4 → G) :
    fderivWithin ℝ g {y : E4 | y ≠ 0} = fderiv ℝ g := by
  funext x
  by_cases hx : x = 0
  · subst hx
    rw [← fderivWithin_univ]
    apply fderivWithin_congr_set' (0 : E4)
    filter_upwards [self_mem_nhdsWithin] with y hy
    exact ⟨fun _ => trivial, fun _ => by simpa using hy⟩
  · exact fderivWithin_of_isOpen isOpen_ne hx

/-- B5a. For every `F`, Mathlib's Laplacian within `{y ≠ 0}` is Mathlib's Laplacian of `ℝ⁴`, at
every point, the origin included. -/
theorem B5a_laplacianWithin_punctured (F : E4 → ℂ) :
    InnerProductSpace.laplacianWithin F {y : E4 | y ≠ 0} = Δ F := by
  funext x
  simp [Laplacian.laplacian, InnerProductSpace.laplacianWithin, tensorIteratedFDerivTwo,
    bilinearIteratedFDerivTwo, tensorIteratedFDerivWithinTwo, bilinearIteratedFDerivWithinTwo,
    fderivWithin_punctured]

/-- Scaling by `2`, a continuous linear equivalence of `E4`. -/
def twoE : E4 ≃L[ℝ] E4 := (LinearEquiv.smulOfNeZero ℝ E4 2 two_ne_zero).toContinuousLinearEquiv

/-- B5b. For every function `F` unchanged along every ray (degree zero; no smoothness), Mathlib's
second derivative at the origin is `0`, so its Laplacian there is `0`. -/
theorem B5b_laplacian_zero_of_degree_zero {F : E4 → ℂ}
    (h0 : ∀ (t : ℝ) x, 0 < t → F ((t : ℂ) • x) = F x) : Δ F (0 : E4) = 0 := by
  have hcomp : F ∘ twoE = F := by
    funext x
    show F ((2 : ℝ) • x) = F x
    rw [← Complex.coe_smul]
    exact h0 2 x two_pos
  have key := twoE.iteratedFDerivWithin_comp_right F uniqueDiffOn_univ (Set.mem_univ (twoE 0)) 2
  rw [Set.preimage_univ, iteratedFDerivWithin_univ, iteratedFDerivWithin_univ, hcomp,
    map_zero] at key
  have hD : ∀ m : Fin 2 → E4, iteratedFDeriv ℝ 2 F 0 m = 0 := by
    intro m
    have e1 := congrArg (fun A => A m) key
    simp only [ContinuousMultilinearMap.compContinuousLinearMap_apply] at e1
    have e2 : (fun j => (twoE : E4 →L[ℝ] E4) (m j)) = fun j => (fun _ : Fin 2 => (2 : ℝ)) j • m j := rfl
    rw [e2, ContinuousMultilinearMap.map_smul_univ] at e1
    simp only [Finset.prod_const, Finset.card_univ, Fintype.card_fin] at e1
    have e3 : (3 : ℝ) • iteratedFDeriv ℝ 2 F 0 m = 0 := by
      have : ((2 : ℝ) ^ 2) • iteratedFDeriv ℝ 2 F 0 m - iteratedFDeriv ℝ 2 F 0 m =
          (3 : ℝ) • iteratedFDeriv ℝ 2 F 0 m := by
        rw [show (3 : ℝ) = 2 ^ 2 - 1 by norm_num, sub_smul, one_smul]
      rw [← this, ← e1, sub_self]
    exact (smul_eq_zero.1 e3).resolve_left (by norm_num)
  rw [InnerProductSpace.laplacian_eq_iteratedFDeriv_orthonormalBasis F (stdOrthonormalBasis ℝ E4)]
  simp [hD]

/-- B5c. For every `k` and every member `F` of the Pilot's carrier, `negRoundLap F 0 = 0`. -/
theorem B5c_negRoundLap_zero {k : ℤ} {F : E4 → ℂ} (hF : Pilot.MF.Carrier.SmoothRightChar k F) :
    Pilot.MF.Carrier.negRoundLap F 0 = 0 := by
  show -(InnerProductSpace.laplacianWithin F {y | y ≠ 0} ((‖(0 : E4)‖⁻¹ : ℂ) • (0 : E4))) = 0
  rw [smul_zero, B5a_laplacianWithin_punctured, B5b_laplacian_zero_of_degree_zero hF.2.1, neg_zero]

/-- B5d. **The Pilot's open leaf `round_carrier_closed` holds**: for every `k`, the Pilot's
operator maps the Pilot's carrier of character `k` into itself. -/
theorem B5d_round_carrier_closed : Pilot.Leaf.round_carrier_closed := by
  refine B4e_round_carrier_closed_iff_origin.2 fun k F hF ξ => ?_
  rw [smul_zero, B5c_negRoundLap_zero hF, mul_zero]

/-! ##### B6. The frozen goal on the Pilot's carrier, as a type: it is GAP 1, and nothing else -/

/-- The Pilot's carrier as a type. -/
def PCar (k : ℤ) : Type := {F : E4 → ℂ // Pilot.MF.Carrier.SmoothRightChar k F}

instance (k : ℤ) : Zero (PCar k) :=
  ⟨⟨fun _ => 0, contDiffOn_const, fun _ _ _ => rfl, fun _ _ => by simp⟩⟩

instance (k : ℤ) : SMul ℝ (PCar k) :=
  ⟨fun r F => ⟨fun x => (r : ℂ) * F.1 x, contDiffOn_const.mul F.2.1,
    fun t x ht => by simp only [F.2.2.1 t x ht],
    fun ξ x => by simp only [F.2.2.2 ξ x]; ring⟩⟩

lemma PCar.zero_val (k : ℤ) (x : E4) : (0 : PCar k).1 x = 0 := rfl

lemma PCar.smul_val {k : ℤ} (r : ℝ) (F : PCar k) (x : E4) : (r • F).1 x = (r : ℂ) * F.1 x := rfl

/-- A member of the carrier type. -/
def PCar.mk {k : ℤ} (F : E4 → ℂ) (hF : Pilot.MF.Carrier.SmoothRightChar k F) : PCar k := ⟨F, hF⟩

lemma PCar.mk_val {k : ℤ} (F : E4 → ℂ) (hF : Pilot.MF.Carrier.SmoothRightChar k F) (x : E4) :
    (PCar.mk F hF).1 x = F x := rfl

lemma PCar.ext' {k : ℤ} {u v : PCar k} (h : ∀ x, u.1 x = v.1 x) : u = v := Subtype.ext (funext h)

/-- The Pilot's operator on that type (well defined by `B5d_round_carrier_closed`). -/
def PL (k : ℤ) (u : PCar k) : PCar k :=
  ⟨Pilot.MF.Carrier.negRoundLap u.1, B5d_round_carrier_closed k u.1 u.2⟩

/-- A function set to `0` at the origin. -/
def zeroAt0 (F : E4 → ℂ) : E4 → ℂ := fun x => if x = 0 then 0 else F x

lemma zeroAt0_mem {k : ℤ} {F : E4 → ℂ} (hF : Pilot.MF.Carrier.SmoothRightChar k F) :
    Pilot.MF.Carrier.SmoothRightChar k (zeroAt0 F) := by
  refine ⟨hF.1.congr fun x hx => ?_, fun t x ht => ?_, fun ξ x => ?_⟩
  · have hx' : x ≠ 0 := hx
    simp [zeroAt0, hx']
  · by_cases hx : x = 0
    · simp [zeroAt0, hx]
    · have h1 : (t : ℂ) • x ≠ 0 := smul_ne_zero (by exact_mod_cast ht.ne') hx
      simp only [zeroAt0, hx, h1, ↓reduceIte]
      exact hF.2.1 t x ht
  · by_cases hx : x = 0
    · simp [zeroAt0, hx]
    · have h1 : Complex.exp (ξ * Complex.I) • x ≠ 0 := smul_ne_zero (Complex.exp_ne_zero _) hx
      simp only [zeroAt0, hx, h1, ↓reduceIte]
      exact hF.2.2 ξ x

/-- `negRoundLap` reads a function only off the origin. -/
lemma negRoundLap_congr_off {F G : E4 → ℂ} (h : ∀ y : E4, y ≠ 0 → G y = F y) {x : E4}
    (hx : x ≠ 0) : Pilot.MF.Carrier.negRoundLap G x = Pilot.MF.Carrier.negRoundLap F x := by
  have hu : unitE x ≠ 0 := by
    intro h0; have := norm_unitE hx; rw [h0, norm_zero] at this; exact zero_ne_one this
  show -(InnerProductSpace.laplacianWithin G {y | y ≠ 0} (unitE x)) =
    -(InnerProductSpace.laplacianWithin F {y | y ≠ 0} (unitE x))
  rw [B5a_laplacianWithin_punctured, B5a_laplacianWithin_punctured]
  congr 1
  have hev : G =ᶠ[𝓝 (unitE x)] F := by
    filter_upwards [isOpen_ne.mem_nhds hu] with w hw
    exact h w hw
  exact (InnerProductSpace.laplacian_congr_nhds hev).self_of_nhds

/-- B6a. **The leaf `rcs_existence` on the Pilot's carrier, as a type, proved.** -/
theorem B6a_existence : Pilot.Leaf.rcs_existence PCar PL := by
  intro k h
  obtain ⟨F, hF, ⟨x0, hx0, hFx0⟩, heig⟩ := pilot_round_character_existence k h
  refine ⟨PCar.mk (zeroAt0 F) (zeroAt0_mem hF), fun h0 => ?_, ?_⟩
  · have h1 := congrArg (fun u : PCar k => u.1 x0) h0
    have h2 : (PCar.mk (zeroAt0 F) (zeroAt0_mem hF)).1 x0 = (0 : PCar k).1 x0 := h1
    rw [PCar.mk_val, PCar.zero_val] at h2
    simp only [zeroAt0, hx0, ↓reduceIte] at h2
    exact hFx0 h2
  · refine PCar.ext' fun x => ?_
    rw [PCar.smul_val, PCar.mk_val]
    show Pilot.MF.Carrier.negRoundLap (zeroAt0 F) x = _
    by_cases hx : x = 0
    · rw [hx, B5c_negRoundLap_zero (zeroAt0_mem hF)]
      simp [zeroAt0]
    · rw [negRoundLap_congr_off (F := F) (G := zeroAt0 F) (fun y hy => by simp [zeroAt0, hy]) hx,
        heig x hx]
      simp only [zeroAt0, hx, ↓reduceIte]
      push_cast
      ring

/-- A member of the Pilot's carrier that is nonzero at the origin has character `0`. -/
lemma char_zero_of_origin {k : ℤ} {F : E4 → ℂ} (hF : Pilot.MF.Carrier.SmoothRightChar k F)
    (h0 : F 0 ≠ 0) : k = 0 := by
  by_contra hk
  have hc := hF.2.2 (Real.pi / k) 0
  rw [smul_zero] at hc
  have hk' : (k : ℂ) ≠ 0 := by exact_mod_cast hk
  have e : -((k : ℂ) * ((Real.pi / k : ℝ) : ℂ)) * Complex.I = -((Real.pi : ℂ) * Complex.I) := by
    push_cast
    field_simp
  rw [e, Complex.exp_neg, Complex.exp_pi_mul_I] at hc
  apply h0
  have : (2 : ℂ) * F 0 = 0 := by
    have hc' : F 0 = -F 0 := by simpa using hc
    linear_combination hc'
  simpa using this

/-- B6b. **The leaf `rcs_exhaustion` on the Pilot's carrier, as a type, from GAP 1** (in the form
`PilotSmoothExhaustion`). -/
theorem B6b_exhaustion (hX : PilotSmoothExhaustion) : Pilot.Leaf.rcs_exhaustion PCar PL := by
  intro k lam u hu hL
  have hpt : ∀ x, Pilot.MF.Carrier.negRoundLap u.1 x = (lam : ℂ) * u.1 x := fun x => by
    have := congrFun (congrArg Subtype.val hL) x
    rw [PCar.smul_val] at this
    exact this
  by_cases hoff : ∃ x : E4, x ≠ 0 ∧ u.1 x ≠ 0
  · exact hX k lam u.1 u.2 hoff fun x _ => hpt x
  · push Not at hoff
    have h0 : u.1 0 ≠ 0 := by
      intro h0
      apply hu
      apply Subtype.ext
      funext x
      rw [PCar.zero_val]
      by_cases hx : x = 0
      · rw [hx]; exact h0
      · exact hoff x hx
    have hlam : (lam : ℂ) = 0 := by
      have := hpt 0
      rw [B5c_negRoundLap_zero u.2] at this
      exact (mul_eq_zero.1 this.symm).resolve_right h0
    have hk := char_zero_of_origin u.2 h0
    refine ⟨0, ?_⟩
    subst hk
    have : lam = 0 := by exact_mod_cast hlam
    rw [this]
    norm_num

/-- B6c. **The frozen goal on the Pilot's carrier, as a type, is GAP 1**: the goal
`round_character_spectrum_goal PCar PL` holds exactly when `PilotSmoothExhaustion` holds. -/
theorem B6c_goal_iff_gap1 :
    Patterns.Finite.Targets.round_character_spectrum_goal PCar PL ↔ PilotSmoothExhaustion := by
  constructor
  · intro hG k lam F hF hne heig
    refine (hG k lam).1 ⟨PCar.mk (zeroAt0 F) (zeroAt0_mem hF), fun h0 => ?_, ?_⟩
    · obtain ⟨x0, hx0, hFx0⟩ := hne
      have h1 := congrArg (fun u : PCar k => u.1 x0) h0
      have h2 : (PCar.mk (zeroAt0 F) (zeroAt0_mem hF)).1 x0 = (0 : PCar k).1 x0 := h1
      rw [PCar.mk_val, PCar.zero_val] at h2
      simp only [zeroAt0, hx0, ↓reduceIte] at h2
      exact hFx0 h2
    · refine PCar.ext' fun x => ?_
      rw [PCar.smul_val, PCar.mk_val]
      show Pilot.MF.Carrier.negRoundLap (zeroAt0 F) x = _
      by_cases hx : x = 0
      · rw [hx, B5c_negRoundLap_zero (zeroAt0_mem hF)]
        simp [zeroAt0]
      · rw [negRoundLap_congr_off (F := F) (G := zeroAt0 F) (fun y hy => by simp [zeroAt0, hy]) hx,
          heig x hx]
        simp only [zeroAt0, hx, ↓reduceIte]
  · intro hX
    exact Pilot.Split.round_character_spectrum_goal_split PCar PL B6a_existence (B6b_exhaustion hX)

/-- B6d. The same with GAP 1 in the draft's form: the frozen goal on the Pilot's carrier holds
exactly when the one `sorry` of the draft (`round_character_spectrum_smooth_exhaustion`) holds. -/
theorem B6d_goal_iff_draft_gap :
    Patterns.Finite.Targets.round_character_spectrum_goal PCar PL ↔ SmoothExhaustion :=
  B6c_goal_iff_gap1.trans smoothExhaustion_iff_pilot.symm

end Bridge

/-! ### The tests of S1 (instances) -/

/-- Instance of `harmonicPiece_eigen` (this file) at `(p, q) = (0, 1)` (S1's test; GEO-S-4; a worked
example, W, waiting for the author's yes by name): `√2 z̄₁` and `√2 z̄₂` have character `k = 1` and
`−Δ_K Y = 3Y` on the three-sphere. -/
theorem doublet_test (i : Fin 2) :
    (∀ (ξ : ℝ) (z : Fin 2 → ℂ), polyFun (C (Real.sqrt 2 : ℂ) * X (Sum.inr i)) (rightTurn ξ z) =
      Complex.exp (-((1 : ℂ) * ξ) * Complex.I) * polyFun (C (Real.sqrt 2 : ℂ) * X (Sum.inr i)) z) ∧
    ∀ z, S3 z → -roundLaplacian (polyFun (C (Real.sqrt 2 : ℂ) * X (Sum.inr i))) z =
      3 * polyFun (C (Real.sqrt 2 : ℂ) * X (Sum.inr i)) z := by
  have hmem : C (Real.sqrt 2 : ℂ) * X (Sum.inr i) ∈ Pilot.MF.Carrier.harmonicPiece 0 1 := by
    rw [Pilot.MF.Carrier.harmonicPiece, Submodule.mem_inf, mem_weightedHomogeneousSubmodule,
      LinearMap.mem_ker]
    refine ⟨?_, ?_⟩
    · have := (isWeightedHomogeneous_X ℂ Pilot.MF.Carrier.bweight (Sum.inr i)).C_mul (Real.sqrt 2 : ℂ)
      simpa [Pilot.MF.Carrier.bweight] using this
    · rw [harmOp_apply]
      simp only [Fin.sum_univ_two, pderiv_mul, pderiv_C, zero_mul, zero_add, pderiv_X,
        Pi.single_apply, Sum.inr.injEq]
      split_ifs <;> simp [pderiv_C]
  obtain ⟨h1, h2⟩ := harmonicPiece_eigen hmem
  refine ⟨fun ξ z => by rw [h1 ξ z]; norm_num, fun z hz => by rw [h2 z hz]; norm_num⟩

/-- Instance of `harmonicPiece_eigen` (this file) at `(p, q) = (0, 0)` (S1's test; a worked
example, W, waiting for the author's yes by name): every constant has character `0` and
`−Δ_K Y = 0` on the three-sphere. The proof is K3 of the check: it applies `harmonicPiece_eigen`. -/
theorem constant_test (c : ℂ) :
    (∀ (ξ : ℝ) (z : Fin 2 → ℂ), polyFun (C c) (rightTurn ξ z) =
      Complex.exp (-((0 : ℂ) * ξ) * Complex.I) * polyFun (C c) z) ∧
    ∀ z, S3 z → -roundLaplacian (polyFun (C c)) z = 0 := by
  have hmem : (C c : MvPolynomial Var ℂ) ∈ Pilot.MF.Carrier.harmonicPiece 0 0 := by
    rw [Pilot.MF.Carrier.harmonicPiece, Submodule.mem_inf, mem_weightedHomogeneousSubmodule,
      LinearMap.mem_ker]
    refine ⟨isWeightedHomogeneous_C _ _, ?_⟩
    rw [harmOp_apply]
    simp [pderiv_C]
  obtain ⟨h1, h2⟩ := harmonicPiece_eigen hmem
  refine ⟨fun ξ z => by rw [h1 ξ z]; norm_num, fun z hz => ?_⟩
  rw [h2 z hz]
  simp


/-! ### `S³ ≅ SU(2)`: the frame is the Casimir's, the great circles are the one-parameter subgroups -/

/-- The element of `SU(2)` whose first column is `z`: `U = [[z₁, −z̄₂], [z₂, z̄₁]]`. -/
def suMatrix (z : Fin 2 → ℂ) : Matrix (Fin 2) (Fin 2) ℂ := !![z 0, -cj (z 1); z 1, cj (z 0)]

/-- `U(z) ∈ SU(2)` for every point of the three-sphere (3.1: `K_S = SU(2) ≃ S³`). -/
theorem suMatrix_mem {z : Fin 2 → ℂ} (hz : S3 z) :
    suMatrix z ∈ Matrix.specialUnitaryGroup (Fin 2) ℂ := by
  rw [S3_iff] at hz
  rw [Matrix.mem_specialUnitaryGroup_iff, Matrix.mem_unitaryGroup_iff']
  refine ⟨?_, ?_⟩
  · ext i j
    fin_cases i <;> fin_cases j <;>
      simp [suMatrix, Matrix.mul_apply, Matrix.star_apply, Fin.sum_univ_two] <;>
      first | linear_combination hz | ring
  · rw [Matrix.det_fin_two]
    simp [suMatrix]
    linear_combination hz

lemma suMatrix_col (z : Fin 2 → ℂ) : act (suMatrix z) ![1, 0] = z := by
  funext i; fin_cases i <;> simp [act_apply, suMatrix]

/-- **The frame is the right translation by `iσ_a`** (the Casimir of `SU(2)`): `V_a(z)` is the first
column of `U(z)·(iσ_a)`, for every `z` and every `a`. -/
theorem turnFrame_eq_right_translation (z : Fin 2 → ℂ) (a : Fin 3) (i : Fin 2) :
    (suMatrix z * (Complex.I • pauli a)) i 0 = turnFrame z a i := by
  fin_cases a <;> fin_cases i <;>
    simp [suMatrix, pauli, turnFrame, jPartner, Matrix.mul_apply, Fin.sum_univ_two] <;> ring

/-- The one-parameter subgroup `exp(t·iσ_a) = cos t + sin t·iσ_a`. -/
def oneParam (a : Fin 3) (t : ℝ) : Matrix (Fin 2) (Fin 2) ℂ :=
  (Real.cos t : ℂ) • 1 + (Real.sin t : ℂ) • (Complex.I • pauli a)

lemma pauli_sq (a : Fin 3) : (Complex.I • pauli a) * (Complex.I • pauli a) = -1 := by
  ext i j
  fin_cases a <;> fin_cases i <;> fin_cases j <;>
    simp [pauli, Matrix.mul_apply, Fin.sum_univ_two]

/-- `oneParam a` is a one-parameter group: `E(s)E(t) = E(s + t)`, `E(0) = 1`. -/
theorem oneParam_add (a : Fin 3) (s t : ℝ) : oneParam a s * oneParam a t = oneParam a (s + t) := by
  unfold oneParam
  have h := pauli_sq a
  generalize Complex.I • pauli a = A at h ⊢
  rw [Real.cos_add, Real.sin_add]
  simp only [add_mul, mul_add, smul_mul_smul_comm, one_mul, mul_one, h]
  push_cast
  module

/-- **Each great circle of the definition is a right translate of a one-parameter subgroup**:
`γ_a(t) = U(z)·exp(t·iσ_a)` (first column), so `Δ_K = Σ_a X_a²` with `X_a` the left-invariant fields
of `SU(2)`. -/
theorem greatCircle_eq_right_translation (z : Fin 2 → ℂ) (a : Fin 3) (t : ℝ) (i : Fin 2) :
    greatCircle z (turnFrame z a) t i = (suMatrix z * oneParam a t) i 0 := by
  rw [oneParam, Matrix.mul_add, Matrix.mul_smul, Matrix.mul_smul, Matrix.mul_one, Matrix.add_apply,
    Matrix.smul_apply, Matrix.smul_apply, turnFrame_eq_right_translation]
  simp [greatCircle, suMatrix]
  fin_cases i <;> simp

/-- Instance of `Patterns.Analysis.Spin.invariant_is_constant` (`Patterns/Analysis/Spin.lean`), on
`K_S` (S1's test,
`k = 0, ℓ = 0`): a function on the three-sphere unchanged by every turn `T_g`, `g ∈ SU(2)`, is
constant on the three-sphere. -/
theorem turn_invariant_is_constant {F : (Fin 2 → ℂ) → ℂ}
    (hinv : ∀ g ∈ Matrix.specialUnitaryGroup (Fin 2) ℂ, ∀ w, S3 w → leftTurn g F w = F w)
    {z : Fin 2 → ℂ} (hz : S3 z) : F z = F ![1, 0] := by
  have he : S3 ![1, 0] := by simp [S3]
  let Φ : Matrix.specialUnitaryGroup (Fin 2) ℂ → ℂ := fun U => F (act U.1 ![1, 0])
  have hΦ : ∀ g U, Φ (g⁻¹ * U) = Φ U := by
    intro g U
    simp only [Φ, ← Matrix.star_eq_inv, Submonoid.coe_mul, Matrix.specialUnitaryGroup.coe_star]
    have := hinv g.1 g.2 (act U.1 ![1, 0]) (act_S3 U.2 he)
    rw [leftTurn] at this
    rw [← this]
    simp only [act, Matrix.mulVec_mulVec]
  have := Patterns.Analysis.Spin.invariant_is_constant Φ hΦ ⟨suMatrix z, suMatrix_mem hz⟩
  simp only [Φ, suMatrix_col] at this
  rw [this]
  simp [act]


/-! ## S2 `spin_modal_waves` (3.3, 3.4) -/

/-- The frequency of degree `ℓ` on `K_S`: `ω_ℓ = Ω_S √(ℓ(ℓ + 2))`. -/
def spinFreq (Ω : ℝ) (ℓ : ℕ) : ℝ := Ω * Real.sqrt ((ℓ : ℝ) * ((ℓ : ℝ) + 2))

lemma spinFreq_zero (Ω : ℝ) : spinFreq Ω 0 = 0 := by simp [spinFreq]

/-- `ω_ℓ` increases strictly with the degree, for every `Ω_S > 0`. -/
lemma spinFreq_strictMono {Ω : ℝ} (hΩ : 0 < Ω) : StrictMono (spinFreq Ω) := by
  intro a b hab
  unfold spinFreq
  apply mul_lt_mul_of_pos_left _ hΩ
  apply Real.sqrt_lt_sqrt (by positivity)
  have : (a : ℝ) < b := by exact_mod_cast hab
  nlinarith [(Nat.cast_nonneg a : (0 : ℝ) ≤ a)]

/-- Every degree `ℓ ≥ 1` has a positive frequency. -/
lemma spinFreq_pos {Ω : ℝ} (hΩ : 0 < Ω) {ℓ : ℕ} (hℓ : 1 ≤ ℓ) : 0 < spinFreq Ω ℓ := by
  rw [← spinFreq_zero Ω]; exact spinFreq_strictMono hΩ (by omega)

/-- Instance of `InternalWaveSpeed.modal_minimum`
(`internal-wave-speed/InternalWaveSpeed/WholeEnergy.lean`). **S2 (iii), the floor on every winding**
(with `w = ω_{|k|}`): for every winding `k`, every family of modes of degrees `|k| + 2hᵢ` with
nonnegative actions `Aᵢ` of total `Q` and energy `E = Σ ω_{|k|+2hᵢ} Aᵢ`: `E ≥ ω_{|k|} Q`, with
equality exactly when every action sits on the lowest degree `|k|`. The hypothesis `hA` (every modal
action nonnegative) is where S-POS (OPL-0179, UNTRACED) enters: on a mode with a negative-frequency
part the action I_Sω(|A|² − |B|²) can be negative. -/
theorem spin_modal_minimum {ι : Type*} {Ω : ℝ} (hΩ : 0 < Ω) (k : ℤ) (h : ι → ℕ) {A : ι → ℝ}
    {Q E : ℝ} (hA : ∀ i, 0 ≤ A i) (hQ : HasSum A Q)
    (hE : HasSum (fun i => spinFreq Ω (k.natAbs + 2 * h i) * A i) E) :
    spinFreq Ω k.natAbs * Q ≤ E ∧ (E = spinFreq Ω k.natAbs * Q ↔ ∀ i, A i = 0 ∨ h i = 0) := by
  have hlow : ∀ i, spinFreq Ω k.natAbs ≤ spinFreq Ω (k.natAbs + 2 * h i) :=
    fun i => (spinFreq_strictMono hΩ).monotone (by omega)
  obtain ⟨h1, h2⟩ := InternalWaveSpeed.modal_minimum hA hlow hQ hE
  refine ⟨h1, h2.trans (forall_congr' fun i => or_congr Iff.rfl ?_)⟩
  constructor
  · intro he
    by_contra hne
    have := (spinFreq_strictMono hΩ) (show k.natAbs < k.natAbs + 2 * h i by omega)
    linarith
  · intro he; rw [he]; simp

/-- Instance of `Patterns.Analysis.Inertia.inertia_zero_iff` (`Patterns/Analysis/Inertia.lean`).
**S2 (iv), `k ≠ 0`, on `K_S`** (`attr-amount-of-energy` C2 step 4; its a4): on every winding `k ≠ 0` every degree `|k| + 2h` is at
least one, so every frequency is positive, and the modal energy `Σ (κ/2)(rⱼ² + ωⱼ² xⱼ²)` vanishes
exactly when every quadrature vanishes. -/
theorem spin_inertia_zero_iff {Ω κ : ℝ} (hΩ : 0 < Ω) (hκ : 0 < κ) {k : ℤ} (hk : k ≠ 0)
    (h : ℕ → ℕ) (x r : ℕ → ℝ)
    (hs : Summable fun j => κ / 2 * (r j ^ 2 + spinFreq Ω (k.natAbs + 2 * h j) ^ 2 * x j ^ 2)) :
    (∑' j, κ / 2 * (r j ^ 2 + spinFreq Ω (k.natAbs + 2 * h j) ^ 2 * x j ^ 2)) = 0 ↔
      ∀ j, x j = 0 ∧ r j = 0 :=
  Patterns.Analysis.Inertia.inertia_zero_iff hκ _ x r
    (fun j => spinFreq_pos hΩ (by have := Int.natAbs_pos.2 hk; omega)) hs

/-- **S2 (iv), every winding, complex modes**: for every index type, every `I_S > 0`, every family
of frequencies and every family of mode amplitudes `aⱼ` with velocities `ȧⱼ`, the modal energy
`E = Σ (I_S/2)(|ȧⱼ|² + ωⱼ²|aⱼ|²)` vanishes exactly when every mode has zero velocity (ȧⱼ = 0) and
every mode of nonzero frequency is empty; then every modal action `−I_S Im(āⱼ ȧⱼ)` is zero. Nothing of
`K_S` is in it (every frequency family): its holder is `object-geometry` 3.4, a kernel row beside G-d
(it widens `inertia_zero_iff`: frequency zero allowed, every index type, complex amplitudes), and
`K_S` would cite it (C12 of the check, for the project manager). -/
theorem spin_energy_zero_iff {ι : Type*} {I : ℝ} (hI : 0 < I) (ω : ι → ℝ) (a a' : ι → ℂ) {E : ℝ}
    (hE : HasSum (fun j => I / 2 * (‖a' j‖ ^ 2 + ω j ^ 2 * ‖a j‖ ^ 2)) E) :
    (E = 0 ↔ ∀ j, a' j = 0 ∧ (ω j = 0 ∨ a j = 0)) ∧
      (E = 0 → ∀ j, -I * (cj (a j) * a' j).im = 0) := by
  have hnn : ∀ j, 0 ≤ I / 2 * (‖a' j‖ ^ 2 + ω j ^ 2 * ‖a j‖ ^ 2) := fun j => by positivity
  have key : E = 0 ↔ ∀ j, a' j = 0 ∧ (ω j = 0 ∨ a j = 0) := by
    constructor
    · intro h0 j
      have hall := (hasSum_zero_iff_of_nonneg hnn).1 (h0 ▸ hE)
      have hj := congrFun hall j
      simp only [Pi.zero_apply] at hj
      have h1 : ‖a' j‖ ^ 2 + ω j ^ 2 * ‖a j‖ ^ 2 = 0 := by
        rcases mul_eq_zero.1 hj with h | h
        · linarith
        · exact h
      have hb0 : 0 ≤ ω j ^ 2 * ‖a j‖ ^ 2 := by positivity
      have ha' : ‖a' j‖ ^ 2 = 0 := le_antisymm (by linarith) (sq_nonneg _)
      have hb : ω j ^ 2 * ‖a j‖ ^ 2 = 0 := by linarith
      refine ⟨norm_eq_zero.1 (pow_eq_zero_iff two_ne_zero |>.1 ha'), ?_⟩
      rcases mul_eq_zero.1 hb with h | h
      · exact Or.inl (pow_eq_zero_iff two_ne_zero |>.1 h)
      · exact Or.inr (norm_eq_zero.1 (pow_eq_zero_iff two_ne_zero |>.1 h))
    · intro hall
      have : (fun j => I / 2 * (‖a' j‖ ^ 2 + ω j ^ 2 * ‖a j‖ ^ 2)) = fun _ => 0 := by
        funext j
        obtain ⟨h1, h2⟩ := hall j
        rcases h2 with h2 | h2 <;> simp [h1, h2]
      rw [this] at hE
      exact hE.unique hasSum_zero
  refine ⟨key, fun h0 j => ?_⟩
  rw [((key.1 h0) j).1]
  simp

/-- **S2 (i), (ii): relations (4) for every eigenmode** (S.EXTRA.274 beyond the highest one), at
the modal level. For every `I_S > 0`, every frequency `ω > 0`, every amplitude `A` and every time
`τ`, the positive-frequency mode `a(τ) = A e^{−iωτ}` (S-POS, OPL-0179: UNTRACED, a named premise of
the statement through the form of `a`) solves `ä = −ω² a`, and with `b = √(I_S ω) A`:
`Q = −I_S Im(ā ȧ) = |b|²` and `E = (I_S/2)(|ȧ|² + ω²|a|²) = ω|b|²`, the same at every `τ`. Nothing
of `K_S` is in it (one positive-frequency mode of every frequency): its holder is `object-geometry`
3.4 with c3 (G-c: the complex, positive-frequency form of `|b_j|² = E_j/ω_j`), and `K_S` would cite
it (C12 of the check, for the project manager). -/
theorem spin_mode_relations {I ω : ℝ} (hI : 0 < I) (hω : 0 < ω) (A : ℂ) (a : ℝ → ℂ)
    (hSPOS : ∀ s, a s = A * Complex.exp (-((ω : ℂ) * s) * Complex.I)) (τ : ℝ) :
    let a' : ℝ → ℂ := fun s => -((ω : ℂ) * Complex.I) * a s
    HasDerivAt a (a' τ) τ ∧ HasDerivAt a' (-((ω : ℂ) ^ 2) * a τ) τ ∧
      -I * (cj (a τ) * a' τ).im = ‖((Real.sqrt (I * ω) : ℝ) : ℂ) * A‖ ^ 2 ∧
      I / 2 * (‖a' τ‖ ^ 2 + ω ^ 2 * ‖a τ‖ ^ 2) = ω * ‖((Real.sqrt (I * ω) : ℝ) : ℂ) * A‖ ^ 2 := by
  obtain rfl : a = fun s : ℝ => A * Complex.exp (-((ω : ℂ) * s) * Complex.I) := funext hSPOS
  intro a'
  have hexp : ∀ s : ℝ, HasDerivAt (fun s : ℝ => Complex.exp (-((ω : ℂ) * s) * Complex.I))
      (-((ω : ℂ) * Complex.I) * Complex.exp (-((ω : ℂ) * s) * Complex.I)) s := by
    intro s
    have h1 : HasDerivAt (fun s : ℝ => -((ω : ℂ) * s) * Complex.I) (-((ω : ℂ) * Complex.I)) s := by
      have := ((hasDerivAt_id s).ofReal_comp.const_mul (ω : ℂ)).neg.mul_const Complex.I
      convert this using 1 <;> simp
    have := h1.cexp
    convert this using 1; ring
  have hnorm : ∀ s : ℝ, ‖Complex.exp (-((ω : ℂ) * s) * Complex.I)‖ = 1 := by
    intro s
    rw [show -((ω : ℂ) * s) * Complex.I = ((-(ω * s) : ℝ) : ℂ) * Complex.I by push_cast; ring,
      Complex.norm_exp_ofReal_mul_I]
  have hsq : Real.sqrt (I * ω) ^ 2 = I * ω := Real.sq_sqrt (by positivity)
  refine ⟨?_, ?_, ?_, ?_⟩
  · exact (hexp τ).const_mul A |>.congr_deriv (by simp only [a']; ring)
  · have := ((hexp τ).const_mul A).const_mul (-((ω : ℂ) * Complex.I))
    convert this using 1
    linear_combination (-(ω : ℂ) ^ 2 * A * Complex.exp (-((ω : ℂ) * τ) * Complex.I)) * Complex.I_sq
  · simp only [a']
    have e : cj (A * Complex.exp (-((ω : ℂ) * τ) * Complex.I)) *
        (-((ω : ℂ) * Complex.I) * (A * Complex.exp (-((ω : ℂ) * τ) * Complex.I))) =
        -((ω : ℂ) * Complex.I) * (Complex.normSq A : ℂ) := by
      rw [show cj (A * Complex.exp (-((ω : ℂ) * τ) * Complex.I)) *
          (-((ω : ℂ) * Complex.I) * (A * Complex.exp (-((ω : ℂ) * τ) * Complex.I))) =
          -((ω : ℂ) * Complex.I) * ((cj A * A) * (cj (Complex.exp (-((ω : ℂ) * τ) * Complex.I)) *
            Complex.exp (-((ω : ℂ) * τ) * Complex.I))) by simp only [map_mul]; ring]
      rw [Complex.conj_mul', Complex.conj_mul', hnorm]
      simp [Complex.normSq_eq_norm_sq]
    rw [e]
    simp only [Complex.neg_im, Complex.mul_im, Complex.ofReal_re, Complex.ofReal_im, Complex.I_re,
      Complex.I_im, Complex.mul_re]
    rw [norm_mul, Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg (Real.sqrt_nonneg _), mul_pow,
      hsq, Complex.normSq_eq_norm_sq]
    ring
  · simp only [a', norm_mul, norm_neg, hnorm, Complex.norm_real, Complex.norm_I, Real.norm_eq_abs,
      abs_of_pos hω, abs_of_nonneg (Real.sqrt_nonneg _), mul_one]
    rw [mul_pow (Real.sqrt (I * ω)), hsq]
    ring


lemma spinFreq_eq_zero_iff {Ω : ℝ} (hΩ : 0 < Ω) (ℓ : ℕ) : spinFreq Ω ℓ = 0 ↔ ℓ = 0 := by
  constructor
  · intro h; by_contra hne
    exact (spinFreq_pos hΩ (Nat.one_le_iff_ne_zero.2 hne)).ne' h
  · intro h; rw [h, spinFreq_zero]

/-- Instance of `spin_energy_zero_iff` (this file), with `ω = ω_{|k|+2h}`. **S2 (iv) on every
winding:** `E = 0` exactly when every mode has zero velocity (ȧ_j = 0) and every occupied mode has
degree zero, which happens only on `k = 0` at `h = 0` (the constant wave); on every `k ≠ 0`, `E = 0`
exactly when every mode is empty and has zero velocity (ȧ_j = 0). Then every modal action is zero.
The SPEC's S2 (iv) also says S = 0 (the spin vector). That is not stated here: the reading S_a on
modal data is defined in 3.5 for the doublet only; on k = 0, h = 0 the multiplet is j = 0. -/
theorem spin_energy_zero_winding {ι : Type*} {Ω I : ℝ} (hΩ : 0 < Ω) (hI : 0 < I) (k : ℤ)
    (h : ι → ℕ) (a a' : ι → ℂ) {E : ℝ}
    (hE : HasSum (fun j => I / 2 * (‖a' j‖ ^ 2 + spinFreq Ω (k.natAbs + 2 * h j) ^ 2 * ‖a j‖ ^ 2)) E) :
    (E = 0 ↔ ∀ j, a' j = 0 ∧ ((k = 0 ∧ h j = 0) ∨ a j = 0)) ∧
      (E = 0 → ∀ j, -I * (cj (a j) * a' j).im = 0) := by
  obtain ⟨h1, h2⟩ := spin_energy_zero_iff hI (fun j => spinFreq Ω (k.natAbs + 2 * h j)) a a' hE
  refine ⟨h1.trans (forall_congr' fun j => and_congr Iff.rfl (or_congr ?_ Iff.rfl)), h2⟩
  rw [spinFreq_eq_zero_iff hΩ]
  omega

lemma roundLaplacian_const_mul (c : ℂ) (Y : (Fin 2 → ℂ) → ℂ) (z : Fin 2 → ℂ) :
    roundLaplacian (fun w => c * Y w) z = c * roundLaplacian Y z := by
  unfold roundLaplacian
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun a _ => ?_
  rw [deriv_const_mul_field', deriv_const_mul_field']

/-- **S2 (i), the separated waves** (`Φ_ττ = Ω_S² Δ_K Φ`, 3.1): for every `Ω_S`, every degree `ℓ`,
every eigenfunction `Y` with `−Δ_K Y = ℓ(ℓ + 2) Y` on the three-sphere and every amplitude `A`, the
wave `Φ(τ, z) = A e^{−iω_ℓ τ} Y(z)` with `ω_ℓ = Ω_S √(ℓ(ℓ + 2))` solves the wave equation at every
time and every point of the three-sphere. -/
theorem separated_wave (Ω : ℝ) {ℓ : ℕ} {Y : (Fin 2 → ℂ) → ℂ}
    (hY : ∀ z, S3 z → -roundLaplacian Y z = (ℓ : ℂ) * ((ℓ : ℂ) + 2) * Y z) (A : ℂ)
    {z : Fin 2 → ℂ} (hz : S3 z) (τ : ℝ) :
    deriv (deriv fun s : ℝ =>
        A * Complex.exp (-((spinFreq Ω ℓ : ℂ) * s) * Complex.I) * Y z) τ =
      (Ω : ℂ) ^ 2 * roundLaplacian
        (fun w => A * Complex.exp (-((spinFreq Ω ℓ : ℂ) * τ) * Complex.I) * Y w) z := by
  set ω : ℝ := spinFreq Ω ℓ with hωdef
  have hexp : ∀ s : ℝ, HasDerivAt (fun s : ℝ => A * Complex.exp (-((ω : ℂ) * s) * Complex.I) * Y z)
      (-((ω : ℂ) * Complex.I) * (A * Complex.exp (-((ω : ℂ) * s) * Complex.I) * Y z)) s := by
    intro s
    have h1 : HasDerivAt (fun s : ℝ => -((ω : ℂ) * s) * Complex.I) (-((ω : ℂ) * Complex.I)) s := by
      have := ((hasDerivAt_id s).ofReal_comp.const_mul (ω : ℂ)).neg.mul_const Complex.I
      convert this using 1 <;> simp
    have := (h1.cexp.const_mul A).mul_const (Y z)
    convert this using 1; ring
  have hd : deriv (fun s : ℝ => A * Complex.exp (-((ω : ℂ) * s) * Complex.I) * Y z) =
      fun s : ℝ => -((ω : ℂ) * Complex.I) * (A * Complex.exp (-((ω : ℂ) * s) * Complex.I) * Y z) :=
    funext fun s => (hexp s).deriv
  rw [hd, deriv_const_mul_field']
  simp only
  rw [(hexp τ).deriv]
  have hfun : (fun w => A * Complex.exp (-((ω : ℂ) * τ) * Complex.I) * Y w) =
      fun w => (A * Complex.exp (-((ω : ℂ) * τ) * Complex.I)) * Y w := rfl
  rw [hfun, roundLaplacian_const_mul]
  have hY' : roundLaplacian Y z = -((ℓ : ℂ) * ((ℓ : ℂ) + 2) * Y z) := by
    rw [← hY z hz]; ring
  rw [hY']
  have hω2 : (ω : ℂ) ^ 2 = (Ω : ℂ) ^ 2 * ((ℓ : ℂ) * ((ℓ : ℂ) + 2)) := by
    have : ω ^ 2 = Ω ^ 2 * ((ℓ : ℝ) * ((ℓ : ℝ) + 2)) := by
      rw [hωdef, spinFreq, mul_pow, Real.sq_sqrt (by positivity)]
    exact_mod_cast this
  linear_combination (A * Complex.exp (-((ω : ℂ) * τ) * Complex.I) * Y z) * (-hω2) +
    ((ω : ℂ) ^ 2 * (A * Complex.exp (-((ω : ℂ) * τ) * Complex.I) * Y z)) * Complex.I_sq


/-! ### S1 (iii): the dimension of the harmonic pieces (the leaf `rcm_polynomial_dimension`) -/

/-- The polynomials of bidegree `(p, q)`. -/
abbrev bideg_W (p q : ℕ) : Submodule ℂ (MvPolynomial Var ℂ) :=
  weightedHomogeneousSubmodule ℂ Pilot.MF.Carrier.bweight (p, q)

lemma weight_bweight (d : Var →₀ ℕ) :
    Finsupp.weight Pilot.MF.Carrier.bweight d =
      (d (Sum.inl 0) + d (Sum.inl 1), d (Sum.inr 0) + d (Sum.inr 1)) := by
  rw [Finsupp.weight_apply, Finsupp.sum_fintype _ _ (by simp)]
  simp only [Fintype.sum_sum_type, Fin.sum_univ_two, Pilot.MF.Carrier.bweight, Sum.elim_inl,
    Sum.elim_inr, Prod.smul_mk, smul_eq_mul, mul_one, mul_zero, Prod.mk_add_mk, add_zero, zero_add]

/-- The monomial `z₁^a z₂^(p−a) z̄₁^c z̄₂^(q−c)`. -/
def bmono (p q a c : ℕ) : Var →₀ ℕ :=
  Finsupp.single (Sum.inl 0) a + Finsupp.single (Sum.inl 1) (p - a) +
    Finsupp.single (Sum.inr 0) c + Finsupp.single (Sum.inr 1) (q - c)

lemma bmono_apply (p q a c : ℕ) :
    bmono p q a c (Sum.inl 0) = a ∧ bmono p q a c (Sum.inl 1) = p - a ∧
      bmono p q a c (Sum.inr 0) = c ∧ bmono p q a c (Sum.inr 1) = q - c := by
  simp [bmono, Finsupp.single_apply]

/-- The monomials of bidegree `(p, q)` are `(p + 1)(q + 1)` in number. -/
def bidegEquiv (p q : ℕ) :
    {d : Var →₀ ℕ | Finsupp.weight Pilot.MF.Carrier.bweight d = (p, q)} ≃ Fin (p + 1) × Fin (q + 1) where
  toFun d := by
    have h := d.2
    simp only [Set.mem_ofPred_eq, weight_bweight, Prod.mk.injEq] at h
    exact (⟨d.1 (Sum.inl 0), by omega⟩, ⟨d.1 (Sum.inr 0), by omega⟩)
  invFun x := ⟨bmono p q x.1 x.2, by
    simp only [Set.mem_ofPred_eq, weight_bweight, (bmono_apply p q x.1 x.2).1,
      (bmono_apply p q x.1 x.2).2.1, (bmono_apply p q x.1 x.2).2.2.1, (bmono_apply p q x.1 x.2).2.2.2,
      Prod.mk.injEq]
    have := x.1.2; have := x.2.2
    omega⟩
  left_inv d := by
    have h := d.2
    simp only [Set.mem_ofPred_eq, weight_bweight, Prod.mk.injEq] at h
    apply Subtype.ext
    ext v
    rcases v with i | i <;> fin_cases i <;> simp [bmono_apply] <;> omega
  right_inv x := by
    ext <;> simp [bmono_apply]

/-- `dim (bidegree (p, q)) = (p + 1)(q + 1)`. -/
theorem finrank_bideg_W (p q : ℕ) : Module.finrank ℂ (bideg_W p q) = (p + 1) * (q + 1) := by
  have e : bideg_W p q = restrictSupport ℂ
      {d : Var →₀ ℕ | Finsupp.weight Pilot.MF.Carrier.bweight d = (p, q)} := by
    rw [bideg_W, weightedHomogeneousSubmodule_eq_finsupp_supported]; rfl
  rw [e, Module.finrank_eq_nat_card_basis (basisRestrictSupport ℂ _), Nat.card_congr (bidegEquiv p q),
    Nat.card_eq_fintype_card, Fintype.card_prod, Fintype.card_fin, Fintype.card_fin]

lemma harmOp_maps {p q : ℕ} {P : MvPolynomial Var ℂ} (hP : P ∈ bideg_W (p + 1) (q + 1)) :
    Pilot.MF.Carrier.harmOp P ∈ bideg_W p q := by
  rw [harmOp_apply]
  refine Submodule.sum_mem _ fun i _ => ?_
  rw [mem_weightedHomogeneousSubmodule] at hP ⊢
  have h1 := hP.pderiv (i := Sum.inr i) (n' := (p + 1, q))
    (by simp [Pilot.MF.Carrier.bweight])
  exact h1.pderiv (i := Sum.inl i) (by simp [Pilot.MF.Carrier.bweight])

lemma harmOp_monomial_lift (m : Var →₀ ℕ) :
    Pilot.MF.Carrier.harmOp (monomial (m + Finsupp.single (Sum.inl 0) 1 + Finsupp.single (Sum.inr 0) 1) 1) =
      monomial m (((m (Sum.inl 0) + 1) * (m (Sum.inr 0) + 1) : ℕ) : ℂ) +
        monomial (m + Finsupp.single (Sum.inl 0) 1 + Finsupp.single (Sum.inr 0) 1 -
          Finsupp.single (Sum.inr 1) 1 - Finsupp.single (Sum.inl 1) 1)
          ((m (Sum.inl 1) * m (Sum.inr 1) : ℕ) : ℂ) := by
  rw [harmOp_apply, Fin.sum_univ_two, pderiv_monomial, pderiv_monomial, pderiv_monomial,
    pderiv_monomial]
  have e1 : m + Finsupp.single (Sum.inl 0) 1 + Finsupp.single (Sum.inr 0) 1 -
      Finsupp.single (Sum.inr 0) 1 - Finsupp.single (Sum.inl 0) 1 = m := by
    ext v
    rcases v with i | i <;> fin_cases i <;> simp [Finsupp.single_apply]
  rw [e1]
  congr 2
  · simp [Finsupp.single_apply]; ring
  · simp [Finsupp.single_apply]; ring

/-- `harmOp` maps bidegree `(p + 1, q + 1)` onto bidegree `(p, q)` (the triangular argument on the
monomials, by induction on the exponent of `z₂`). -/
theorem harmOp_onto (p q : ℕ) :
    bideg_W p q ≤ Submodule.map Pilot.MF.Carrier.harmOp (bideg_W (p + 1) (q + 1)) := by
  have hmono : ∀ n : ℕ, ∀ m : Var →₀ ℕ, m (Sum.inl 1) = n →
      Finsupp.weight Pilot.MF.Carrier.bweight m = (p, q) →
      monomial m (1 : ℂ) ∈ Submodule.map Pilot.MF.Carrier.harmOp (bideg_W (p + 1) (q + 1)) := by
    intro n
    induction n using Nat.strong_induction_on with
    | _ n ih =>
      intro m hmn hw
      rw [weight_bweight, Prod.mk.injEq] at hw
      set L := m + Finsupp.single (Sum.inl 0) 1 + Finsupp.single (Sum.inr 0) 1 with hL
      have hLmem : monomial L (1 : ℂ) ∈ bideg_W (p + 1) (q + 1) := by
        rw [mem_weightedHomogeneousSubmodule]
        apply isWeightedHomogeneous_monomial
        rw [weight_bweight]
        simp only [hL, Finsupp.add_apply, Finsupp.single_apply]
        simp; omega
      have hH := harmOp_monomial_lift m
      rw [← hL] at hH
      have himg : Pilot.MF.Carrier.harmOp (monomial L 1) ∈
          Submodule.map Pilot.MF.Carrier.harmOp (bideg_W (p + 1) (q + 1)) :=
        Submodule.mem_map_of_mem hLmem
      set c1 : ℂ := (((m (Sum.inl 0) + 1) * (m (Sum.inr 0) + 1) : ℕ) : ℂ) with hc1
      have hc1ne : c1 ≠ 0 := by rw [hc1]; exact Nat.cast_ne_zero.2 (by positivity)
      have hmono_eq : monomial m (1 : ℂ) = c1⁻¹ • monomial m c1 := by
        rw [smul_monomial, smul_eq_mul, inv_mul_cancel₀ hc1ne]
      set m' := L - Finsupp.single (Sum.inr 1) 1 - Finsupp.single (Sum.inl 1) 1 with hm'
      by_cases h0 : m (Sum.inl 1) * m (Sum.inr 1) = 0
      · rw [h0, Nat.cast_zero, monomial_zero, add_zero] at hH
        rw [hmono_eq, ← hH]
        exact Submodule.smul_mem _ _ himg
      · have hpos1 : 1 ≤ m (Sum.inl 1) := by
          rcases Nat.eq_zero_or_pos (m (Sum.inl 1)) with h | h
          · rw [h, zero_mul] at h0; exact absurd rfl h0
          · exact h
        have hpos2 : 1 ≤ m (Sum.inr 1) := by
          rcases Nat.eq_zero_or_pos (m (Sum.inr 1)) with h | h
          · rw [h, mul_zero] at h0; exact absurd rfl h0
          · exact h
        have hm'1 : m' (Sum.inl 1) = n - 1 := by
          simp [hm', hL, Finsupp.single_apply]; omega
        have hm'w : Finsupp.weight Pilot.MF.Carrier.bweight m' = (p, q) := by
          rw [weight_bweight]
          simp [hm', hL, Finsupp.single_apply]
          omega
        have hIH := ih (n - 1) (by omega) m' hm'1 hm'w
        set c2 : ℂ := ((m (Sum.inl 1) * m (Sum.inr 1) : ℕ) : ℂ)
        have hsplit : monomial m c1 = Pilot.MF.Carrier.harmOp (monomial L 1) - c2 • monomial m' 1 := by
          rw [hH, smul_monomial, smul_eq_mul, mul_one]; abel
        rw [hmono_eq, hsplit]
        exact Submodule.smul_mem _ _ (Submodule.sub_mem _ himg (Submodule.smul_mem _ _ hIH))
  intro P hP
  have e : bideg_W p q = restrictSupport ℂ
      {d : Var →₀ ℕ | Finsupp.weight Pilot.MF.Carrier.bweight d = (p, q)} := by
    rw [bideg_W, weightedHomogeneousSubmodule_eq_finsupp_supported]; rfl
  rw [e, restrictSupport, AddMonoidAlgebra.supported_eq_span_single] at hP
  refine Submodule.span_le.2 ?_ hP
  rintro _ ⟨d, hd, rfl⟩
  exact hmono _ d rfl hd


lemma pderiv_inl_eq_zero {q : ℕ} {P : MvPolynomial Var ℂ} (hP : P ∈ bideg_W 0 q) (i : Fin 2) :
    pderiv (Sum.inl i) P = 0 := by
  rw [mem_weightedHomogeneousSubmodule] at hP
  ext m
  rw [coeff_pderiv]
  have hz : (0 : MvPolynomial Var ℂ).coeff m = 0 := by simp
  rw [hz]
  by_contra hne
  have h := hP (left_ne_zero_of_mul hne)
  rw [weight_bweight, Prod.mk.injEq] at h
  fin_cases i <;> simp [Finsupp.single_apply] at h <;> omega

lemma pderiv_inr_eq_zero {p : ℕ} {P : MvPolynomial Var ℂ} (hP : P ∈ bideg_W p 0) (i : Fin 2) :
    pderiv (Sum.inr i) P = 0 := by
  rw [mem_weightedHomogeneousSubmodule] at hP
  ext m
  rw [coeff_pderiv]
  have hz : (0 : MvPolynomial Var ℂ).coeff m = 0 := by simp
  rw [hz]
  by_contra hne
  have h := hP (left_ne_zero_of_mul hne)
  rw [weight_bweight, Prod.mk.injEq] at h
  fin_cases i <;> simp [Finsupp.single_apply] at h <;> omega

/-- **The leaf `rcm_polynomial_dimension`, proved: `dim harmonicPiece (p, q) = p + q + 1`** for every
`p, q` (S1 (iii), the polynomial part): `harmOp` maps bidegree `(p + 1, q + 1)` onto `(p, q)`
(`harmOp_onto`), so by rank–nullity the kernel has dimension `(p + 2)(q + 2) − (p + 1)(q + 1)`
(`spin_bidegree_count`'s arithmetic); on `p = 0` or `q = 0` every polynomial of the bidegree is
harmonic. -/
theorem polynomial_dimension : Pilot.Leaf.rcm_polynomial_dimension := by
  intro p q
  have hpiece : Pilot.MF.Carrier.harmonicPiece p q = bideg_W p q ⊓ LinearMap.ker Pilot.MF.Carrier.harmOp :=
    rfl
  rcases Nat.eq_zero_or_pos p with hp | hp
  · subst hp
    have hle : bideg_W 0 q ≤ LinearMap.ker Pilot.MF.Carrier.harmOp := by
      intro P hP
      rw [LinearMap.mem_ker, harmOp_apply]
      refine Finset.sum_eq_zero fun i _ => ?_
      rw [pderiv_comm, pderiv_inl_eq_zero hP, map_zero]
    rw [hpiece, inf_eq_left.2 hle, finrank_bideg_W]; ring
  rcases Nat.eq_zero_or_pos q with hq | hq
  · subst hq
    have hle : bideg_W p 0 ≤ LinearMap.ker Pilot.MF.Carrier.harmOp := by
      intro P hP
      rw [LinearMap.mem_ker, harmOp_apply]
      refine Finset.sum_eq_zero fun i _ => ?_
      rw [pderiv_inr_eq_zero hP, map_zero]
    rw [hpiece, inf_eq_left.2 hle, finrank_bideg_W]; ring
  obtain ⟨p', rfl⟩ : ∃ p', p = p' + 1 := ⟨p - 1, by omega⟩
  obtain ⟨q', rfl⟩ : ∃ q', q = q' + 1 := ⟨q - 1, by omega⟩
  have : Module.Finite ℂ (bideg_W (p' + 1) (q' + 1)) :=
    Module.finite_of_finrank_pos (by rw [finrank_bideg_W]; positivity)
  set f := Pilot.MF.Carrier.harmOp.domRestrict (bideg_W (p' + 1) (q' + 1)) with hf
  have hrange : LinearMap.range f = bideg_W p' q' := by
    rw [hf, LinearMap.range_domRestrict]
    refine le_antisymm ?_ (harmOp_onto p' q')
    rintro _ ⟨P, hP, rfl⟩
    exact harmOp_maps hP
  have hker : Module.finrank ℂ (LinearMap.ker f) =
      Module.finrank ℂ (Pilot.MF.Carrier.harmonicPiece (p' + 1) (q' + 1)) := by
    rw [hf, LinearMap.ker_domRestrict,
      (Submodule.equivMapOfInjective _ (Submodule.injective_subtype _) _).finrank_eq,
      Submodule.map_comap_subtype, hpiece]
  have hrn := LinearMap.finrank_range_add_finrank_ker f
  rw [hrange, hker, finrank_bideg_W, finrank_bideg_W] at hrn
  have := Patterns.Finite.Algebra.spin_bidegree_count (p' + 1) (q' + 1)
  nlinarith

/-- **S1 (iii), reduced to the identification** (the Pilot's split, with its leaf
`rcm_polynomial_dimension` now proved): on every carrier `V` whose degree-`ℓ`, winding-`k` space is
linearly equivalent to the harmonic piece of bidegree `bideg k h` (the leaf `rcm_identification`),
that space has complex dimension `ℓ + 1`. The identification for the geometric eigenspace is the
GAP named in the reply. -/
theorem round_character_multiplicity_of_identification (V : ℤ → ℕ → Type)
    [∀ k l, AddCommGroup (V k l)] [∀ k l, Module ℂ (V k l)] (hI : Pilot.Leaf.rcm_identification V) :
    Patterns.Finite.Targets.round_character_multiplicity_goal V :=
  Pilot.Split.round_character_multiplicity_goal_split V hI polynomial_dimension

/-- The total: the degree-`ℓ` harmonic pieces of all windings, `p + q = ℓ`, have dimensions adding to
`(ℓ + 1)²`. -/
theorem harmonic_total_dimension (ℓ : ℕ) :
    ∑ p ∈ Finset.range (ℓ + 1),
      Module.finrank ℂ (Pilot.MF.Carrier.harmonicPiece p (ℓ - p)) = (ℓ + 1) ^ 2 := by
  have hc : ∀ p ∈ Finset.range (ℓ + 1),
      Module.finrank ℂ (Pilot.MF.Carrier.harmonicPiece p (ℓ - p)) = ℓ + 1 := by
    intro p hp
    rw [polynomial_dimension]
    simp only [Finset.mem_range] at hp
    omega
  rw [Finset.sum_congr rfl hc]
  simp [sq]


/-! ### The Hopf chart: the embedding carries GEO-S-1's metric -/

/-- The Hopf chart `z₁ = cos η e^{iα}`, `z₂ = sin η e^{iβ}` (S238). -/
def hopfChart (η α β : ℝ) : Fin 2 → ℂ :=
  ![(Real.cos η : ℂ) * Complex.exp (α * Complex.I), (Real.sin η : ℂ) * Complex.exp (β * Complex.I)]

lemma hopfChart_S3 (η α β : ℝ) : S3 (hopfChart η α β) := by
  unfold S3 hopfChart
  simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Complex.normSq_mul, Complex.normSq_ofReal]
  rw [show Complex.normSq (Complex.exp (α * Complex.I)) = 1 by
      rw [Complex.normSq_eq_norm_sq, Complex.norm_exp_ofReal_mul_I]; norm_num,
    show Complex.normSq (Complex.exp (β * Complex.I)) = 1 by
      rw [Complex.normSq_eq_norm_sq, Complex.norm_exp_ofReal_mul_I]; norm_num]
  have := Real.sin_sq_add_cos_sq η
  nlinarith

/-- The three coordinate velocities of the Hopf chart. -/
def hopfVel (η α β : ℝ) : Fin 3 → Fin 2 → ℂ :=
  ![![-(Real.sin η : ℂ) * Complex.exp (α * Complex.I), (Real.cos η : ℂ) * Complex.exp (β * Complex.I)],
    ![Complex.I * (Real.cos η : ℂ) * Complex.exp (α * Complex.I), 0],
    ![0, Complex.I * (Real.sin η : ℂ) * Complex.exp (β * Complex.I)]]

/-- **The embedding carries GEO-S-1's metric** `g = dη² + cos²η dα² + sin²η dβ²`: the coordinate
velocities of the Hopf chart have the real inner products `1, cos²η, sin²η` and are orthogonal. -/
theorem hopf_chart_metric (η α β : ℝ) :
    realInner (hopfVel η α β 0) (hopfVel η α β 0) = 1 ∧
    realInner (hopfVel η α β 1) (hopfVel η α β 1) = Real.cos η ^ 2 ∧
    realInner (hopfVel η α β 2) (hopfVel η α β 2) = Real.sin η ^ 2 ∧
    realInner (hopfVel η α β 0) (hopfVel η α β 1) = 0 ∧
    realInner (hopfVel η α β 0) (hopfVel η α β 2) = 0 ∧
    realInner (hopfVel η α β 1) (hopfVel η α β 2) = 0 := by
  have hα : cj (Complex.exp (α * Complex.I)) * Complex.exp (α * Complex.I) = 1 := by
    rw [mul_comm, Complex.mul_conj, Complex.normSq_eq_norm_sq, Complex.norm_exp_ofReal_mul_I]; norm_num
  have hβ : cj (Complex.exp (β * Complex.I)) * Complex.exp (β * Complex.I) = 1 := by
    rw [mul_comm, Complex.mul_conj, Complex.normSq_eq_norm_sq, Complex.norm_exp_ofReal_mul_I]; norm_num
  have key : ∀ (a b : ℂ) (e : ℂ), cj e * e = 1 → (cj (a * e) * (b * e)).re = (cj a * b).re := by
    intro a b e he
    rw [map_mul, show cj a * cj e * (b * e) = cj a * b * (cj e * e) by ring, he, mul_one]
  have hs := Real.sin_sq_add_cos_sq η
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;>
    simp only [realInner, Fin.sum_univ_two, hopfVel, Matrix.cons_val_zero, Matrix.cons_val_one,
      Matrix.cons_val_two, Matrix.tail_cons, Matrix.head_cons, map_zero, zero_mul, mul_zero,
      Complex.zero_re, add_zero, zero_add]
  · rw [show -(Real.sin η : ℂ) * Complex.exp (α * Complex.I) =
      (-(Real.sin η : ℂ)) * Complex.exp (α * Complex.I) by ring, key _ _ _ hα, key _ _ _ hβ]
    simp [Complex.mul_re, -Complex.ofReal_cos, -Complex.ofReal_sin, Complex.conj_ofReal]
    nlinarith
  · rw [key _ _ _ hα]
    simp [Complex.mul_re, -Complex.ofReal_cos, -Complex.ofReal_sin, Complex.conj_ofReal]
    ring
  · rw [key _ _ _ hβ]
    simp [Complex.mul_re, -Complex.ofReal_cos, -Complex.ofReal_sin, Complex.conj_ofReal]
    ring
  · rw [key _ _ _ hα]
    simp [Complex.mul_re, -Complex.ofReal_cos, -Complex.ofReal_sin, Complex.conj_ofReal]
  · rw [key _ _ _ hβ]
    simp [Complex.mul_re, -Complex.ofReal_cos, -Complex.ofReal_sin, Complex.conj_ofReal]

/-- The velocities of the Hopf chart are its derivatives in `η`, `α`, `β`. -/
theorem hopfVel_hasDerivAt (η α β : ℝ) (i : Fin 2) :
    HasDerivAt (fun x => hopfChart x α β i) (hopfVel η α β 0 i) η ∧
    HasDerivAt (fun x => hopfChart η x β i) (hopfVel η α β 1 i) α ∧
    HasDerivAt (fun x => hopfChart η α x i) (hopfVel η α β 2 i) β := by
  have he : ∀ x : ℝ, HasDerivAt (fun y : ℝ => Complex.exp (y * Complex.I))
      (Complex.I * Complex.exp (x * Complex.I)) x := by
    intro x
    have := ((hasDerivAt_id x).ofReal_comp.mul_const Complex.I).cexp
    convert this using 1 <;> simp [mul_comm]
  fin_cases i <;> refine ⟨?_, ?_, ?_⟩ <;> simp only [hopfChart, hopfVel, Matrix.cons_val_zero,
    Matrix.cons_val_one, Matrix.cons_val_two, Matrix.tail_cons, Matrix.head_cons, Fin.zero_eta,
    Fin.isValue, Fin.mk_one]
  · have := (Real.hasDerivAt_cos η).ofReal_comp.mul_const (Complex.exp (α * Complex.I))
    convert this using 1; push_cast; ring
  · have := (he α).const_mul (Real.cos η : ℂ)
    convert this using 1; ring
  · exact hasDerivAt_const _ _
  · have := (Real.hasDerivAt_sin η).ofReal_comp.mul_const (Complex.exp (β * Complex.I))
    convert this using 1
  · exact hasDerivAt_const _ _
  · have := (he β).const_mul (Real.sin η : ℂ)
    convert this using 1; ring

/-- The on-file highest monomial (`Patterns.Analysis.Spin.highestMonomial`, normalized by
`spin_highest_norm`) is `z₂^p z̄₁^q` (`highestHarmonic`) in the Hopf chart, times its normalization:
so `spin_highest_norm` normalizes an eigenfunction of `Δ_K` (`harmonicPiece_eigen`). -/
theorem highestMonomial_eq (p q : ℕ) (η α β : ℝ) :
    Patterns.Analysis.Spin.highestMonomial p q η α β =
      (Real.sqrt ((p + q + 1).factorial / (p.factorial * q.factorial)) : ℂ) *
        polyFun (highestHarmonic p q) (hopfChart η α β) := by
  rw [polyFun_highestHarmonic]
  simp only [Patterns.Analysis.Spin.highestMonomial, hopfChart, Matrix.cons_val_zero,
    Matrix.cons_val_one]
  ring

end

end SpaceSpin

/-! ## S1 (ii), exhaustion, on the smooth functions (formerly GAP 1; HUNT-SPIN-GAP1, checked by
CHECK-SPIN-GAP1)

`Δ_K` is the sum of the squares of the three frame fields, whose flows are rotations of `ℝ⁴`. The
pairing `∫_{0<‖x‖<1} F(x/‖x‖)·G(x/‖x‖) dx` is invariant under them, so each field is skew and
`Δ_K` is symmetric; a degree induction gives orthogonality to every polynomial, and
Stone–Weierstrass gives density. -/

open MvPolynomial

namespace SpaceSpin.Gap1

open SpaceSpin MeasureTheory Filter Topology Metric

noncomputable section

/-! ### 1. The flows of the three frame fields -/

/-- The flow of the `a`-th frame field: `t ↦ cos t·z + sin t·V_a(z)`, the curve that
`roundLaplacian` differentiates along, read at every point `z` of `ℂ²`. -/
def rotFun (a : Fin 3) (t : ℝ) (z : Fin 2 → ℂ) : Fin 2 → ℂ := greatCircle z (turnFrame z a) t

lemma turnFrame_add (a : Fin 3) (z w : Fin 2 → ℂ) :
    turnFrame (z + w) a = turnFrame z a + turnFrame w a := by
  funext i
  fin_cases a <;> fin_cases i <;> simp [turnFrame, jPartner] <;> ring

lemma turnFrame_smul (a : Fin 3) (r : ℝ) (z : Fin 2 → ℂ) :
    turnFrame (r • z) a = r • turnFrame z a := by
  funext i
  fin_cases a <;> fin_cases i <;> simp [turnFrame, jPartner, Complex.real_smul] <;> ring

lemma turnFrame_turnFrame (a : Fin 3) (z : Fin 2 → ℂ) : turnFrame (turnFrame z a) a = -z := by
  funext i
  fin_cases a <;> fin_cases i <;> simp [turnFrame, jPartner] <;> ring_nf <;> simp [Complex.I_sq]

lemma realInner_turnFrame (a : Fin 3) (z : Fin 2 → ℂ) :
    realInner z (turnFrame z a) = 0 ∧ realInner (turnFrame z a) (turnFrame z a) = realInner z z := by
  constructor <;> fin_cases a <;>
    simp [realInner, turnFrame, jPartner, Fin.sum_univ_two, Complex.mul_re, Complex.mul_im] <;> ring

lemma rotFun_zero (a : Fin 3) (z : Fin 2 → ℂ) : rotFun a 0 z = z := by
  funext i; simp [rotFun, greatCircle]

lemma rotFun_add (a : Fin 3) (t : ℝ) (z w : Fin 2 → ℂ) :
    rotFun a t (z + w) = rotFun a t z + rotFun a t w := by
  funext i
  simp only [rotFun, greatCircle, turnFrame_add, Pi.add_apply]
  ring

lemma rotFun_smul (a : Fin 3) (t r : ℝ) (z : Fin 2 → ℂ) :
    rotFun a t (r • z) = r • rotFun a t z := by
  funext i
  simp only [rotFun, greatCircle, turnFrame_smul, Pi.smul_apply, Complex.real_smul]
  ring

lemma turnFrame_rotFun (a : Fin 3) (t : ℝ) (z : Fin 2 → ℂ) :
    turnFrame (rotFun a t z) a =
      fun i => ((-Real.sin t : ℝ) : ℂ) * z i + (Real.cos t : ℂ) * turnFrame z a i := by
  have e : rotFun a t z = Real.cos t • z + Real.sin t • turnFrame z a := by
    funext i; simp [rotFun, greatCircle, Complex.real_smul]
  rw [e, turnFrame_add, turnFrame_smul, turnFrame_smul, turnFrame_turnFrame]
  funext i
  simp [Complex.real_smul]
  ring

/-- The group law of each flow. -/
lemma rotFun_rotFun (a : Fin 3) (s t : ℝ) (z : Fin 2 → ℂ) :
    rotFun a s (rotFun a t z) = rotFun a (s + t) z := by
  have h := turnFrame_rotFun a t z
  funext i
  simp only [rotFun] at h ⊢
  rw [h]
  simp only [greatCircle, Real.cos_add, Real.sin_add]
  push_cast
  ring

lemma realInner_rotFun (a : Fin 3) (t : ℝ) (z : Fin 2 → ℂ) :
    realInner (rotFun a t z) (rotFun a t z) = realInner z z := by
  obtain ⟨h1, h2⟩ := realInner_turnFrame a z
  have h1' : realInner (turnFrame z a) z = 0 := by rw [realInner_comm]; exact h1
  have hc := Real.sin_sq_add_cos_sq t
  have e : realInner (rotFun a t z) (rotFun a t z) =
      Real.cos t ^ 2 * realInner z z +
        Real.cos t * Real.sin t * (realInner z (turnFrame z a) + realInner (turnFrame z a) z) +
        Real.sin t ^ 2 * realInner (turnFrame z a) (turnFrame z a) := by
    simp only [realInner, rotFun, greatCircle, Fin.sum_univ_two, map_add, map_mul,
      Complex.conj_ofReal, Complex.add_re, Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im,
      Complex.add_im, Complex.mul_im, Complex.conj_re, Complex.conj_im]
    ring
  rw [e, h1, h1', h2]
  linear_combination (realInner z z) * hc

lemma norm_toLp_rotFun (a : Fin 3) (t : ℝ) (z : Fin 2 → ℂ) :
    ‖(WithLp.toLp 2 (rotFun a t z) : E4)‖ = ‖(WithLp.toLp 2 z : E4)‖ := by
  have h1 := norm_toLp_sq (rotFun a t z)
  have h2 := norm_toLp_sq z
  rw [realInner_rotFun] at h1
  exact (pow_left_inj₀ (norm_nonneg _) (norm_nonneg _) two_ne_zero).1 (h1.trans h2.symm)

/-- The flow of the `a`-th frame field at time `t`, a real linear isometry of `ℝ⁴`. -/
def rotL (a : Fin 3) (t : ℝ) : E4 ≃ₗᵢ[ℝ] E4 where
  toFun x := WithLp.toLp 2 (rotFun a t (WithLp.ofLp x))
  invFun x := WithLp.toLp 2 (rotFun a (-t) (WithLp.ofLp x))
  map_add' x y := by
    simp only [WithLp.ofLp_add, rotFun_add, WithLp.toLp_add]
  map_smul' r x := by
    simp only [WithLp.ofLp_smul, rotFun_smul, WithLp.toLp_smul, RingHom.id_apply]
  left_inv x := by
    simp only [WithLp.ofLp_toLp, rotFun_rotFun, neg_add_cancel, rotFun_zero, WithLp.toLp_ofLp]
  right_inv x := by
    simp only [WithLp.ofLp_toLp, rotFun_rotFun, add_neg_cancel, rotFun_zero, WithLp.toLp_ofLp]
  norm_map' x := by
    show ‖(WithLp.toLp 2 (rotFun a t (WithLp.ofLp x)) : E4)‖ = ‖x‖
    rw [norm_toLp_rotFun, WithLp.toLp_ofLp]

lemma ofLp_rotL (a : Fin 3) (t : ℝ) (x : E4) :
    WithLp.ofLp (rotL a t x) = rotFun a t (WithLp.ofLp x) := rfl

lemma rotFun_eq (a : Fin 3) (t : ℝ) (z : Fin 2 → ℂ) :
    rotFun a t z = Real.cos t • z + Real.sin t • turnFrame z a := by
  funext i; simp [rotFun, greatCircle, Complex.real_smul]

/-- The frame field `z ↦ V_a(z)` as a real linear map of `ℂ²`. -/
def frameLin (a : Fin 3) : (Fin 2 → ℂ) →ₗ[ℝ] (Fin 2 → ℂ) where
  toFun z := turnFrame z a
  map_add' := turnFrame_add a
  map_smul' r z := turnFrame_smul a r z

lemma contDiff_turnFrame (a : Fin 3) :
    ContDiff ℝ (⊤ : ℕ∞) (fun z : Fin 2 → ℂ => turnFrame z a) :=
  (LinearMap.toContinuousLinearMap (frameLin a)).contDiff

lemma contDiff_rotFun (a : Fin 3) (t : ℝ) : ContDiff ℝ (⊤ : ℕ∞) (rotFun a t) := by
  have e : rotFun a t = fun z => Real.cos t • z + Real.sin t • turnFrame z a :=
    funext (rotFun_eq a t)
  rw [e]
  exact (contDiff_id.const_smul _).add ((contDiff_turnFrame a).const_smul _)

/-! ### 2. The derivative along each flow; `Δ_K` is the sum of the three squares -/

/-- The derivative of `F` along the `a`-th frame field, `(X_a F)(z) = (d/dt) F(R_t z)` at `t = 0`,
for every function `F`. -/
def vd (a : Fin 3) (F : (Fin 2 → ℂ) → ℂ) (z : Fin 2 → ℂ) : ℂ :=
  deriv (fun t : ℝ => F (rotFun a t z)) 0

/-- Along each flow, the derivative at every time is the field derivative at the moved point. For
every function (no smoothness is used: the group law of the flow). -/
lemma deriv_flow (a : Fin 3) (F : (Fin 2 → ℂ) → ℂ) (z : Fin 2 → ℂ) :
    deriv (fun t : ℝ => F (rotFun a t z)) = fun s => vd a F (rotFun a s z) := by
  funext s
  unfold vd
  have e : (fun t : ℝ => F (rotFun a t (rotFun a s z))) = fun t => F (rotFun a (t + s) z) := by
    funext t; rw [rotFun_rotFun]
  rw [e, deriv_comp_add_const (fun t => F (rotFun a t z)) s 0, zero_add]

/-- **`Δ_K` is the sum of the squares of the three frame-field derivatives**, at every point of
`ℂ²` and for every function (no smoothness). -/
theorem roundLaplacian_eq_vd (F : (Fin 2 → ℂ) → ℂ) (z : Fin 2 → ℂ) :
    roundLaplacian F z = ∑ a : Fin 3, vd a (vd a F) z := by
  unfold roundLaplacian
  refine Finset.sum_congr rfl fun a _ => ?_
  show deriv (deriv fun t : ℝ => F (rotFun a t z)) 0 = _
  rw [deriv_flow]
  rfl

lemma hasDerivAt_rotFun (a : Fin 3) (t : ℝ) (z : Fin 2 → ℂ) :
    HasDerivAt (fun s => rotFun a s z) (turnFrame (rotFun a t z) a) t := by
  rw [turnFrame_rotFun, hasDerivAt_pi]
  intro i
  exact ((Real.hasDerivAt_cos t).ofReal_comp.mul_const (z i)).add
    ((Real.hasDerivAt_sin t).ofReal_comp.mul_const (turnFrame z a i))

lemma hasDerivAt_flow (a : Fin 3) {F : (Fin 2 → ℂ) → ℂ} (z : Fin 2 → ℂ) (t : ℝ)
    (hF : DifferentiableAt ℝ F (rotFun a t z)) :
    HasDerivAt (fun s => F (rotFun a s z))
      (fderiv ℝ F (rotFun a t z) (turnFrame (rotFun a t z) a)) t :=
  hF.hasFDerivAt.comp_hasDerivAt t (hasDerivAt_rotFun a t z)

lemma vd_eq_fderiv (a : Fin 3) {F : (Fin 2 → ℂ) → ℂ} {z : Fin 2 → ℂ}
    (hF : DifferentiableAt ℝ F z) : vd a F z = fderiv ℝ F z (turnFrame z a) := by
  have h := hasDerivAt_flow a z 0 (by rw [rotFun_zero]; exact hF)
  rw [rotFun_zero] at h
  exact h.deriv

lemma hasDerivAt_flow_vd (a : Fin 3) {F : (Fin 2 → ℂ) → ℂ} (hF : Differentiable ℝ F)
    (z : Fin 2 → ℂ) (t : ℝ) :
    HasDerivAt (fun s => F (rotFun a s z)) (vd a F (rotFun a t z)) t := by
  rw [vd_eq_fderiv a (hF _)]
  exact hasDerivAt_flow a z t (hF _)

lemma vd_mul (a : Fin 3) {F G : (Fin 2 → ℂ) → ℂ} (hF : Differentiable ℝ F)
    (hG : Differentiable ℝ G) (z : Fin 2 → ℂ) :
    vd a (fun w => F w * G w) z = vd a F z * G z + F z * vd a G z := by
  have h1 := hasDerivAt_flow_vd a hF z 0
  have h2 := hasDerivAt_flow_vd a hG z 0
  rw [rotFun_zero] at h1 h2
  have h := h1.mul h2
  rw [rotFun_zero] at h
  exact h.deriv

lemma vd_contDiff (a : Fin 3) {F : (Fin 2 → ℂ) → ℂ} (hF : ContDiff ℝ (⊤ : ℕ∞) F) :
    ContDiff ℝ (⊤ : ℕ∞) (vd a F) := by
  have hD : Differentiable ℝ F := hF.differentiable (by simp)
  have e : vd a F = fun z => fderiv ℝ F z (turnFrame z a) :=
    funext fun z => vd_eq_fderiv a (hD z)
  rw [e]
  exact (hF.fderiv_right (m := ((⊤ : ℕ∞) : WithTop ℕ∞)) (by simp)).clm_apply
    (contDiff_turnFrame a)

/-! ### 3. Integrals over the round three-sphere, read through the punctured unit ball -/

/-- The punctured open unit ball of `ℝ⁴`. -/
def PBall : Set E4 := ball (0 : E4) 1 \ {0}

/-- The point `x/‖x‖` of `ℂ²`. -/
def toS3 (x : E4) : Fin 2 → ℂ := WithLp.ofLp (unitE x)

lemma measurableSet_PBall : MeasurableSet PBall :=
  measurableSet_ball.diff (measurableSet_singleton 0)

lemma isOpen_PBall : IsOpen PBall := isOpen_ball.sdiff isClosed_singleton

lemma ne_zero_of_mem_PBall {x : E4} (hx : x ∈ PBall) : x ≠ 0 := fun h => hx.2 (by simp [h])

lemma volume_PBall_lt_top : volume PBall < ⊤ :=
  (measure_mono Set.sdiff_subset).trans_lt measure_ball_lt_top

instance : IsFiniteMeasure (volume.restrict PBall) :=
  isFiniteMeasure_restrict.2 volume_PBall_lt_top.ne

lemma S3_toS3 {x : E4} (hx : x ≠ 0) : S3 (toS3 x) := S3_ofLp_unitE hx

lemma norm_unitE_le (x : E4) : ‖unitE x‖ ≤ 1 := by
  by_cases hx : x = 0
  · simp [hx, unitE]
  · rw [norm_unitE hx]

lemma norm_toLp_toS3_le (x : E4) : ‖(WithLp.toLp 2 (toS3 x) : E4)‖ ≤ 1 := by
  simpa [toS3] using norm_unitE_le x

lemma measurable_toS3 : Measurable toS3 := by
  have h1 : Measurable unitE := by
    have e : unitE = fun y : E4 => ‖y‖⁻¹ • y := funext unitE_eq_real_smul
    rw [e]
    exact (measurable_norm.inv).smul measurable_id
  exact (PiLp.continuous_ofLp 2 (fun _ : Fin 2 => ℂ)).measurable.comp h1

lemma continuousAt_toS3 {x : E4} (hx : x ≠ 0) : ContinuousAt toS3 x :=
  (PiLp.continuous_ofLp 2 (fun _ : Fin 2 => ℂ)).continuousAt.comp
    (contDiffAt_unitE hx).continuousAt

/-- Every continuous function on `ℂ²` is bounded on the closed unit ball. -/
lemma exists_bound_ball {E : Type*} [NormedAddCommGroup E] {h : (Fin 2 → ℂ) → E}
    (hh : Continuous h) :
    ∃ C, ∀ w : Fin 2 → ℂ, ‖(WithLp.toLp 2 w : E4)‖ ≤ 1 → ‖h w‖ ≤ C := by
  obtain ⟨C, hC⟩ := (isCompact_closedBall (0 : E4) 1).exists_bound_of_continuousOn
    ((hh.comp (PiLp.continuous_ofLp 2 (fun _ : Fin 2 => ℂ))).continuousOn)
  refine ⟨C, fun w hw => ?_⟩
  have := hC (WithLp.toLp 2 w) (by simpa [mem_closedBall_zero_iff] using hw)
  simpa using this

/-- Every continuous function on `ℂ²`, read at `x/‖x‖`, is integrable on the punctured ball. -/
lemma integrableOn_comp {E : Type*} [NormedAddCommGroup E] {h : (Fin 2 → ℂ) → E}
    (hh : Continuous h) : IntegrableOn (fun x => h (toS3 x)) PBall volume := by
  obtain ⟨C, hC⟩ := exists_bound_ball hh
  exact Integrable.of_bound (hh.comp_aestronglyMeasurable measurable_toS3.aestronglyMeasurable) C
    (Eventually.of_forall fun x => hC _ (norm_toLp_toS3_le x))

lemma integrableOn_mul {f g : (Fin 2 → ℂ) → ℂ} (hf : Continuous f) (hg : Continuous g) :
    IntegrableOn (fun x => f (toS3 x) * g (toS3 x)) PBall volume :=
  integrableOn_comp (h := fun w => f w * g w) (hf.mul hg)

lemma preimage_PBall (R : E4 ≃ₗᵢ[ℝ] E4) : R ⁻¹' PBall = PBall := by
  ext x
  simp [PBall, mem_ball_zero_iff, R.norm_map]

/-- **Invariance under every real linear isometry of `ℝ⁴`.** -/
lemma setIntegral_PBall_comp (R : E4 ≃ₗᵢ[ℝ] E4) (g : E4 → ℂ) :
    ∫ x in PBall, g (R x) = ∫ x in PBall, g x := by
  have h := R.measurePreserving.setIntegral_preimage_emb R.toHomeomorph.measurableEmbedding g PBall
  rw [preimage_PBall] at h
  exact h

lemma unitE_map (R : E4 ≃ₗᵢ[ℝ] E4) (x : E4) : unitE (R x) = R (unitE x) := by
  rw [unitE_eq_real_smul, unitE_eq_real_smul, R.norm_map, map_smul]

lemma toS3_rotL (a : Fin 3) (t : ℝ) (x : E4) : toS3 (rotL a t x) = rotFun a t (toS3 x) := by
  rw [toS3, unitE_map]; rfl

lemma toS3_rotE (ξ : ℝ) (x : E4) : toS3 (rotE ξ x) = rightTurn ξ (toS3 x) := by
  rw [toS3, unitE_map, rotE_apply, ofLp_exp_smul]; rfl

/-! ### 4. Each frame field is skew under the pairing (no Green's identity: the flow keeps `ℝ⁴`'s
volume) -/

/-- **The integral of a frame-field derivative is zero**: for every smooth `H` on `ℂ²` and every
`a`, `∫_{0<‖x‖<1} (X_a H)(x/‖x‖) dx = 0`. Proof: `t ↦ ∫ H(R_t(x/‖x‖)) dx` is constant (the flow is
a linear isometry, `setIntegral_PBall_comp`), and its derivative at `0` is the integral of
`X_a H` (Mathlib's `hasDerivAt_integral_of_dominated_loc_of_deriv_le`). -/
theorem integral_vd_eq_zero (a : Fin 3) {H : (Fin 2 → ℂ) → ℂ} (hH : ContDiff ℝ (⊤ : ℕ∞) H) :
    ∫ x in PBall, vd a H (toS3 x) = 0 := by
  have hD : Differentiable ℝ H := hH.differentiable (by simp)
  have hV : Continuous (vd a H) := (vd_contDiff a hH).continuous
  obtain ⟨C, hC⟩ := exists_bound_ball hV
  have hconst : ∀ t : ℝ, ∫ x in PBall, H (rotFun a t (toS3 x)) = ∫ x in PBall, H (toS3 x) := by
    intro t
    rw [← setIntegral_PBall_comp (rotL a t) (fun x => H (toS3 x))]
    simp only [toS3_rotL]
  have key := hasDerivAt_integral_of_dominated_loc_of_deriv_le (μ := volume.restrict PBall)
    (F := fun t x => H (rotFun a t (toS3 x))) (x₀ := (0 : ℝ)) (bound := fun _ => C)
    (s := Set.univ) Filter.univ_mem
    (Eventually.of_forall fun t =>
      ((hH.continuous.comp (contDiff_rotFun a t).continuous).comp_aestronglyMeasurable
        measurable_toS3.aestronglyMeasurable))
    (integrableOn_comp (hH.continuous.comp (contDiff_rotFun a 0).continuous))
    (F' := fun t x => vd a H (rotFun a t (toS3 x)))
    ((hV.comp (contDiff_rotFun a 0).continuous).comp_aestronglyMeasurable
        measurable_toS3.aestronglyMeasurable)
    (Eventually.of_forall fun x t _ => hC _ (by
      rw [norm_toLp_rotFun]; exact norm_toLp_toS3_le x))
    (integrable_const C)
    (Eventually.of_forall fun x t _ => hasDerivAt_flow_vd a hD (toS3 x) t)
  obtain ⟨-, hderiv⟩ := key
  have hderiv0 : HasDerivAt (fun t : ℝ => ∫ x in PBall, H (rotFun a t (toS3 x))) 0 0 := by
    have e : (fun t : ℝ => ∫ x in PBall, H (rotFun a t (toS3 x))) =
        fun _ => ∫ x in PBall, H (toS3 x) := funext hconst
    rw [e]
    exact hasDerivAt_const _ _
  have h := hderiv.unique hderiv0
  simpa [rotFun_zero] using h

/-- Each frame field is skew: `∫ (X_a F) G = −∫ F (X_a G)` for every smooth `F`, `G`. -/
theorem integral_vd_mul (a : Fin 3) {F G : (Fin 2 → ℂ) → ℂ} (hF : ContDiff ℝ (⊤ : ℕ∞) F)
    (hG : ContDiff ℝ (⊤ : ℕ∞) G) :
    ∫ x in PBall, vd a F (toS3 x) * G (toS3 x) =
      -∫ x in PBall, F (toS3 x) * vd a G (toS3 x) := by
  have h0 := integral_vd_eq_zero a (hF.mul hG)
  have hFD : Differentiable ℝ F := hF.differentiable (by simp)
  have hGD : Differentiable ℝ G := hG.differentiable (by simp)
  simp only [vd_mul a hFD hGD] at h0
  rw [integral_add (integrableOn_mul (vd_contDiff a hF).continuous hG.continuous)
    (integrableOn_mul hF.continuous (vd_contDiff a hG).continuous)] at h0
  exact eq_neg_of_add_eq_zero_left h0

/-- **`Δ_K` is symmetric under the pairing**: for every smooth `F`, `G` on `ℂ²`,
`∫ (Δ_K F) G = ∫ F (Δ_K G)` over `x/‖x‖`, `0 < ‖x‖ < 1`. From `Δ_K = Σ_a X_a²`
(`roundLaplacian_eq_vd`) and the skewness of each `X_a` (`integral_vd_mul`), twice. -/
theorem integral_roundLaplacian_symm {F G : (Fin 2 → ℂ) → ℂ} (hF : ContDiff ℝ (⊤ : ℕ∞) F)
    (hG : ContDiff ℝ (⊤ : ℕ∞) G) :
    ∫ x in PBall, roundLaplacian F (toS3 x) * G (toS3 x) =
      ∫ x in PBall, F (toS3 x) * roundLaplacian G (toS3 x) := by
  simp only [roundLaplacian_eq_vd, Finset.sum_mul, Finset.mul_sum]
  rw [integral_finsetSum _ fun a _ =>
      integrableOn_mul (vd_contDiff a (vd_contDiff a hF)).continuous hG.continuous,
    integral_finsetSum _ fun a _ =>
      integrableOn_mul hF.continuous (vd_contDiff a (vd_contDiff a hG)).continuous]
  refine Finset.sum_congr rfl fun a _ => ?_
  rw [integral_vd_mul a (vd_contDiff a hF) hG, integral_vd_mul a hF (vd_contDiff a hG), neg_neg]

/-! ### 5. Different characters are orthogonal -/

/-- **Characters `k` and `j` with `k + j ≠ 0` are orthogonal**: for every `F` of character `k` and
every `G` of character `j` (no smoothness), `∫ F G = 0` over `x/‖x‖`, `0 < ‖x‖ < 1`. Proof: the
turn `x ↦ e^{iξ}x` keeps the volume (`setIntegral_PBall_comp` with the checker's `rotE`) and
multiplies the integrand by `e^{−i(k+j)ξ}`, which is `−1` at `ξ = π/(k + j)`. -/
theorem integral_char_orth {k j : ℤ} (hkj : k + j ≠ 0) {F G : (Fin 2 → ℂ) → ℂ}
    (hFc : ∀ (ξ : ℝ) (z : Fin 2 → ℂ),
      F (rightTurn ξ z) = Complex.exp (-((k : ℂ) * ξ) * Complex.I) * F z)
    (hGc : ∀ (ξ : ℝ) (z : Fin 2 → ℂ),
      G (rightTurn ξ z) = Complex.exp (-((j : ℂ) * ξ) * Complex.I) * G z) :
    ∫ x in PBall, F (toS3 x) * G (toS3 x) = 0 := by
  have hkj' : ((k + j : ℤ) : ℂ) ≠ 0 := by exact_mod_cast hkj
  set ξ : ℝ := Real.pi / ((k + j : ℤ) : ℝ) with hξ
  have hc : Complex.exp (-((k : ℂ) * (ξ : ℂ)) * Complex.I) *
      Complex.exp (-((j : ℂ) * (ξ : ℂ)) * Complex.I) = -1 := by
    rw [← Complex.exp_add]
    have e : -((k : ℂ) * (ξ : ℂ)) * Complex.I + -((j : ℂ) * (ξ : ℂ)) * Complex.I =
        -((Real.pi : ℂ) * Complex.I) := by
      rw [hξ]
      push_cast at hkj' ⊢
      field_simp
      ring
    rw [e, Complex.exp_neg, Complex.exp_pi_mul_I]
    norm_num
  have hrot := setIntegral_PBall_comp (rotE ξ) (fun x => F (toS3 x) * G (toS3 x))
  have e : ∀ x : E4, F (toS3 (rotE ξ x)) * G (toS3 (rotE ξ x)) =
      (-1 : ℂ) * (F (toS3 x) * G (toS3 x)) := by
    intro x
    rw [toS3_rotE, hFc, hGc, ← hc]
    ring
  simp only [e, integral_const_mul] at hrot
  linear_combination (-1 / 2 : ℂ) * hrot

/-! ### 6. Under the hypothesis that `λ` is no `ℓ(ℓ + 2)` of winding `k`: orthogonal to every
polynomial -/

section Orth

variable {k : ℤ} {lam : ℂ} {F : (Fin 2 → ℂ) → ℂ}

/-- The eigen-equation, read through the pairing: `∫ F·(T P) = λ ∫ F·P` for every polynomial and
every complex `λ`. -/
theorem integral_lapT (hF : ContDiff ℝ (⊤ : ℕ∞) F)
    (heig : ∀ z, S3 z → -roundLaplacian F z = lam * F z) (P : MvPolynomial Var ℂ) :
    ∫ x in PBall, F (toS3 x) * polyFun (lapT P) (toS3 x) =
      lam * ∫ x in PBall, F (toS3 x) * polyFun P (toS3 x) := by
  have h2 := integral_roundLaplacian_symm hF (polyFun_contDiff P)
  have hA : ∫ x in PBall, F (toS3 x) * polyFun (lapT P) (toS3 x) =
      -∫ x in PBall, F (toS3 x) * roundLaplacian (polyFun P) (toS3 x) := by
    rw [← integral_neg]
    refine setIntegral_congr_fun measurableSet_PBall fun x hx => ?_
    have := neg_roundLaplacian_eq_lapT P (S3_toS3 (ne_zero_of_mem_PBall hx))
    rw [← this]
    ring
  have hB : ∫ x in PBall, roundLaplacian F (toS3 x) * polyFun P (toS3 x) =
      -(lam * ∫ x in PBall, F (toS3 x) * polyFun P (toS3 x)) := by
    rw [← integral_const_mul, ← integral_neg]
    refine setIntegral_congr_fun measurableSet_PBall fun x hx => ?_
    have := heig _ (S3_toS3 (ne_zero_of_mem_PBall hx))
    linear_combination (-(polyFun P (toS3 x))) * this
  rw [hA, ← h2, hB, neg_neg]

lemma integral_polyFun_sub_smul (hF : Continuous F) (P Q : MvPolynomial Var ℂ) (c : ℂ) :
    ∫ x in PBall, F (toS3 x) * polyFun (P - c • Q) (toS3 x) =
      (∫ x in PBall, F (toS3 x) * polyFun P (toS3 x)) -
        c * ∫ x in PBall, F (toS3 x) * polyFun Q (toS3 x) := by
  rw [← integral_const_mul, ← integral_sub (integrableOn_mul hF (polyFun_contDiff P).continuous)
    ((integrableOn_mul hF (polyFun_contDiff Q).continuous).const_mul c)]
  refine setIntegral_congr_fun measurableSet_PBall fun x _ => ?_
  simp only [polyFun, map_sub, smul_eval]
  ring

lemma integral_polyFun_zero : ∫ x in PBall, F (toS3 x) * polyFun 0 (toS3 x) = 0 := by
  simp [polyFun]

/-- **On winding `−k`, every polynomial is orthogonal to `F`** (the induction of
`round_character_exhaustion_poly`, read through the pairing). -/
theorem integral_poly_winding (hF : ContDiff ℝ (⊤ : ℕ∞) F)
    (heig : ∀ z, S3 z → -roundLaplacian F z = lam * F z)
    (hlam : ∀ h : ℕ, lam ≠ ((k.natAbs + 2 * h : ℕ) : ℂ) * (((k.natAbs + 2 * h : ℕ) : ℂ) + 2)) :
    ∀ N : ℕ, ∀ P : MvPolynomial Var ℂ, P.totalDegree ≤ N → P ∈ windingSubmodule (-k) →
      ∫ x in PBall, F (toS3 x) * polyFun P (toS3 x) = 0 := by
  intro N
  induction N with
  | zero =>
    intro P hdeg hP
    have hC : P = C (P.coeff 0) := totalDegree_eq_zero_iff_eq_C.1 (by omega)
    by_cases hc0 : P.coeff 0 = 0
    · rw [hC, hc0, C_0]; exact integral_polyFun_zero
    · have hk : k = 0 := by
        have := (mem_weightedHomogeneousSubmodule _ _ _ _).1 hP hc0
        simp at this
        omega
      have hl : lam ≠ 0 := by
        have := hlam 0
        rw [hk] at this
        simpa using this
      have h1 := integral_lapT hF heig P
      rw [hC, lapT_C, integral_polyFun_zero, ← hC] at h1
      exact (mul_eq_zero.1 h1.symm).resolve_left hl
  | succ N ih =>
    intro P hdeg hP
    set c : ℂ := (((N + 1) * (N + 1 + 2) : ℕ) : ℂ) with hc
    by_cases hlc : lam = c
    · by_cases htop : homogeneousComponent (N + 1) P = 0
      · exact ih P (totalDegree_le_of_top_zero hdeg htop) hP
      · obtain ⟨h, hh⟩ := winding_degree_allowed hP htop
        rw [Int.natAbs_neg] at hh
        exfalso
        apply hlam h
        rw [hlc, hc, ← hh]
        push_cast
        ring
    · have hR := ih (lapT P - c • P) (lapT_degree_drop hdeg)
        (Submodule.sub_mem _ (lapT_mem hP) (Submodule.smul_mem _ _ hP))
      rw [integral_polyFun_sub_smul hF.continuous, integral_lapT hF heig, ← sub_mul] at hR
      exact (mul_eq_zero.1 hR).resolve_left (sub_ne_zero.2 hlc)

/-- **Every polynomial is orthogonal to `F`**: by monomials, each of one winding; winding `−k` by
`integral_poly_winding`, every other winding by `integral_char_orth`. -/
theorem integral_poly (hF : ContDiff ℝ (⊤ : ℕ∞) F)
    (hchar : ∀ (ξ : ℝ) (z : Fin 2 → ℂ),
      F (rightTurn ξ z) = Complex.exp (-((k : ℂ) * ξ) * Complex.I) * F z)
    (heig : ∀ z, S3 z → -roundLaplacian F z = lam * F z)
    (hlam : ∀ h : ℕ, lam ≠ ((k.natAbs + 2 * h : ℕ) : ℂ) * (((k.natAbs + 2 * h : ℕ) : ℂ) + 2))
    (P : MvPolynomial Var ℂ) :
    ∫ x in PBall, F (toS3 x) * polyFun P (toS3 x) = 0 := by
  have hsum : ∀ x, F (toS3 x) * polyFun P (toS3 x) =
      ∑ m ∈ P.support, F (toS3 x) * polyFun (monomial m (P.coeff m)) (toS3 x) := by
    intro x
    conv_lhs => rw [P.as_sum]
    simp only [polyFun, map_sum, Finset.mul_sum]
  simp only [hsum]
  rw [integral_finsetSum _ fun m _ =>
    integrableOn_mul hF.continuous (polyFun_contDiff (monomial m (P.coeff m))).continuous]
  refine Finset.sum_eq_zero fun m _ => ?_
  have hm : monomial m (P.coeff m) ∈ windingSubmodule (Finsupp.weight windingWeight m) := by
    rw [mem_weightedHomogeneousSubmodule]
    exact isWeightedHomogeneous_monomial _ _ _ rfl
  by_cases hw : Finsupp.weight windingWeight m = -k
  · rw [hw] at hm
    exact integral_poly_winding hF heig hlam _ _ le_rfl hm
  · exact integral_char_orth (j := Finsupp.weight windingWeight m) (by omega) hchar
      (winding_character hm)

end Orth

/-! ### 7. Density: the polynomials in `z, z̄` on the round three-sphere (Stone–Weierstrass) -/

/-- The unit sphere of `ℝ⁴`, a compact space. -/
abbrev Sph : Type := Metric.sphere (0 : E4) 1

/-- The coordinate functions `z₁, z₂, z̄₁, z̄₂` on the sphere. -/
def coordFun (j : Var) (s : Sph) : ℂ := pt (WithLp.ofLp (s : E4)) j

lemma continuous_coordFun (j : Var) : Continuous (coordFun j) := by
  rcases j with i | i
  · exact (continuous_apply i).comp
      ((PiLp.continuous_ofLp 2 (fun _ : Fin 2 => ℂ)).comp continuous_subtypeVal)
  · exact Complex.continuous_conj.comp ((continuous_apply i).comp
      ((PiLp.continuous_ofLp 2 (fun _ : Fin 2 => ℂ)).comp continuous_subtypeVal))

/-- Every polynomial in `z, z̄` as a continuous function on the sphere. -/
def polyC : MvPolynomial Var ℂ →ₐ[ℂ] C(Sph, ℂ) :=
  MvPolynomial.aeval fun j => (⟨coordFun j, continuous_coordFun j⟩ : C(Sph, ℂ))

lemma polyC_apply (P : MvPolynomial Var ℂ) (s : Sph) :
    polyC P s = polyFun P (WithLp.ofLp (s : E4)) := by
  induction P using MvPolynomial.induction_on with
  | C a => simp [polyC, polyFun]
  | add p q hp hq => rw [map_add, ContinuousMap.add_apply, hp, hq]; simp [polyFun]
  | mul_X p n hp =>
    rw [map_mul, ContinuousMap.mul_apply, hp]
    simp [polyC, polyFun, coordFun]

/-- The conjugate polynomial: conjugate coefficients, `z ↔ z̄`. -/
def conjP (P : MvPolynomial Var ℂ) : MvPolynomial Var ℂ := rename Sum.swap (map (starRingEnd ℂ) P)

lemma star_polyFun (P : MvPolynomial Var ℂ) (z : Fin 2 → ℂ) :
    star (polyFun P z) = polyFun (conjP P) z := by
  induction P using MvPolynomial.induction_on with
  | C a => simp [conjP, polyFun]
  | add p q hp hq =>
    simp only [conjP, polyFun, map_add, star_add] at hp hq ⊢
    rw [hp, hq]
  | mul_X p n hp =>
    simp only [conjP, polyFun, map_mul, star_mul', map_X, rename_X, eval_X] at hp ⊢
    rw [hp]
    congr 1
    rcases n with i | i <;> simp [pt]

/-- The polynomials in `z, z̄` on the sphere: a star subalgebra of `C(S³, ℂ)`. -/
def polyAlg : StarSubalgebra ℂ C(Sph, ℂ) :=
  { polyC.range with
    star_mem' := by
      intro f hf
      obtain ⟨P, rfl⟩ := (AlgHom.mem_range polyC).1 hf
      refine (AlgHom.mem_range polyC).2 ⟨conjP P, ?_⟩
      ext s
      rw [ContinuousMap.star_apply, polyC_apply, polyC_apply, star_polyFun] }

lemma polyAlg_separatesPoints : polyAlg.SeparatesPoints := by
  intro x y hxy
  have hne : WithLp.ofLp (x : E4) ≠ WithLp.ofLp (y : E4) := fun h =>
    hxy (Subtype.ext (by simpa using congrArg (WithLp.toLp 2) h))
  obtain ⟨i, hi⟩ := Function.ne_iff.1 hne
  refine ⟨_, ⟨polyC (X (Sum.inl i)), (AlgHom.mem_range polyC).2 ⟨_, rfl⟩, rfl⟩, ?_⟩
  simpa [polyC_apply, polyFun, pt] using hi

/-- **Every continuous function on `ℂ²` is uniformly near a polynomial in `z, z̄` on the round
three-sphere** (Mathlib's Stone–Weierstrass,
`ContinuousMap.starSubalgebra_topologicalClosure_eq_top_of_separatesPoints`). -/
theorem exists_poly_near {g : (Fin 2 → ℂ) → ℂ} (hg : Continuous g) {ε : ℝ} (hε : 0 < ε) :
    ∃ P : MvPolynomial Var ℂ, ∀ x : E4, ‖x‖ = 1 →
      ‖g (WithLp.ofLp x) - polyFun P (WithLp.ofLp x)‖ < ε := by
  let f : C(Sph, ℂ) := ⟨fun s => g (WithLp.ofLp (s : E4)),
    hg.comp ((PiLp.continuous_ofLp 2 (fun _ : Fin 2 => ℂ)).comp continuous_subtypeVal)⟩
  have hdense :=
    ContinuousMap.starSubalgebra_topologicalClosure_eq_top_of_separatesPoints polyAlg
      polyAlg_separatesPoints
  have hf : f ∈ polyAlg.topologicalClosure := by rw [hdense]; trivial
  rw [← SetLike.mem_coe, StarSubalgebra.topologicalClosure_coe, Metric.mem_closure_iff] at hf
  obtain ⟨b, hb, hfb⟩ := hf ε hε
  obtain ⟨P, rfl⟩ := (AlgHom.mem_range polyC).1 hb
  refine ⟨P, fun x hx => ?_⟩
  have hs : x ∈ Metric.sphere (0 : E4) 1 := by simpa using hx
  have h1 := ContinuousMap.dist_apply_le_dist (f := f) (g := polyC P) ⟨x, hs⟩
  rw [dist_eq_norm, polyC_apply] at h1
  exact lt_of_le_of_lt h1 hfb

/-! ### 8. GAP 1 closed -/

/-- **S1 (ii), exhaustion, on the smooth functions, for every complex eigenvalue.** For every
winding `k`, every complex `λ` and every smooth `F` on `ℝ⁴` of character `k`, nonzero somewhere on
the three-sphere, with `−Δ_K F = λF` on the three-sphere: `λ = ℓ(ℓ + 2)`, `ℓ = |k| + 2h` for some
`h`. The class of `round_character_exhaustion_poly` (complex `λ`), on every smooth function.

The proof. If `λ` is no `ℓ(ℓ + 2)` of winding `k`, then `F` is orthogonal to every polynomial in
`z, z̄` (`integral_poly`), the pairing being `∫_{0<‖x‖<1} F(x/‖x‖)·G(x/‖x‖) dx`. Uniform
approximation of `F̄` by such polynomials on the sphere (`exists_poly_near`) gives
`∫ |F(x/‖x‖)|² dx = 0`, so `F = 0` on the three-sphere, against the hypothesis. -/
theorem smoothExhaustion_complex (k : ℤ) (lam : ℂ) (F : (Fin 2 → ℂ) → ℂ)
    (hF : ContDiff ℝ (⊤ : ℕ∞) F)
    (hchar : ∀ (ξ : ℝ) (z : Fin 2 → ℂ),
      F (rightTurn ξ z) = Complex.exp (-((k : ℂ) * ξ) * Complex.I) * F z)
    (hne : ∃ z, S3 z ∧ F z ≠ 0) (heig : ∀ z, S3 z → -roundLaplacian F z = lam * F z) :
    ∃ h : ℕ, lam = ((k.natAbs + 2 * h : ℕ) : ℂ) * (((k.natAbs + 2 * h : ℕ) : ℂ) + 2) := by
  by_contra hcon
  have hlam : ∀ h : ℕ,
      lam ≠ ((k.natAbs + 2 * h : ℕ) : ℂ) * (((k.natAbs + 2 * h : ℕ) : ℂ) + 2) :=
    fun h heq => hcon ⟨h, heq⟩
  have horth := integral_poly hF hchar heig hlam
  have hFc : Continuous F := hF.continuous
  have hcj : Continuous fun w => starRingEnd ℂ (F w) := Complex.continuous_conj.comp hFc
  obtain ⟨M, hM⟩ := exists_bound_ball hFc
  have hM0 : 0 ≤ M := (norm_nonneg _).trans (hM 0 (by simp))
  set V : ℝ := volume.real PBall with hV
  have hV0 : 0 ≤ V := measureReal_nonneg
  -- Step 1: `∫ F·F̄ = 0`.
  have hFF : ∫ x in PBall, F (toS3 x) * starRingEnd ℂ (F (toS3 x)) = 0 := by
    refine norm_le_zero_iff.1 (_root_.le_of_forall_pos_le_add fun ε hε => ?_)
    have hpos : 0 < (M + 1) * (V + 1) := by positivity
    obtain ⟨P, hP⟩ := exists_poly_near hcj (div_pos hε hpos)
    have e : ∫ x in PBall, F (toS3 x) * starRingEnd ℂ (F (toS3 x)) =
        ∫ x in PBall, F (toS3 x) * (starRingEnd ℂ (F (toS3 x)) - polyFun P (toS3 x)) := by
      have h0 := horth P
      have hsub := integral_sub (integrableOn_mul hFc hcj)
        (integrableOn_mul hFc (polyFun_contDiff P).continuous)
      rw [h0, sub_zero] at hsub
      rw [← hsub]
      refine setIntegral_congr_fun measurableSet_PBall fun x _ => ?_
      ring
    rw [e, zero_add]
    have hb : ∀ x ∈ PBall,
        ‖F (toS3 x) * (starRingEnd ℂ (F (toS3 x)) - polyFun P (toS3 x))‖ ≤
          M * (ε / ((M + 1) * (V + 1))) := by
      intro x hx
      have hx0 := ne_zero_of_mem_PBall hx
      rw [norm_mul]
      refine mul_le_mul (hM _ (norm_toLp_toS3_le x)) ?_ (norm_nonneg _) hM0
      exact (hP (unitE x) (norm_unitE hx0)).le
    refine (norm_setIntegral_le_of_norm_le_const volume_PBall_lt_top hb).trans ?_
    have e2 : M * (ε / ((M + 1) * (V + 1))) * volume.real PBall =
        ε * (M * V) / ((M + 1) * (V + 1)) := by
      rw [← hV]; ring
    rw [e2, div_le_iff₀ hpos]
    have : M * V ≤ (M + 1) * (V + 1) := by nlinarith
    exact mul_le_mul_of_nonneg_left this hε.le
  -- Step 2: `|F|² = 0` almost everywhere on the punctured ball, so everywhere there.
  have hnc : Continuous fun w => Complex.normSq (F w) := Complex.continuous_normSq.comp hFc
  have hint : ∫ x in PBall, Complex.normSq (F (toS3 x)) = 0 := by
    have h1 : ∫ x in PBall, ((Complex.normSq (F (toS3 x)) : ℝ) : ℂ) = 0 := by
      rw [← hFF]
      refine setIntegral_congr_fun measurableSet_PBall fun x _ => ?_
      rw [Complex.mul_conj]
    rw [integral_complex_ofReal] at h1
    exact_mod_cast h1
  have hae := (integral_eq_zero_iff_of_nonneg (fun x => Complex.normSq_nonneg _)
    (integrableOn_comp hnc)).1 hint
  have heq := Measure.eqOn_open_of_ae_eq (μ := volume) hae isOpen_PBall
    (fun x hx => (hnc.continuousAt.comp (continuousAt_toS3 (ne_zero_of_mem_PBall hx))).continuousWithinAt)
    continuousOn_const
  -- Step 3: the point where `F ≠ 0`.
  obtain ⟨z, hz, hFz⟩ := hne
  have hn : ‖(WithLp.toLp 2 z : E4)‖ = 1 := (S3_iff_norm z).1 hz
  set x0 : E4 := (((1 / 2 : ℝ)) : ℂ) • WithLp.toLp 2 z with hx0
  have hx0m : x0 ∈ PBall := by
    refine ⟨?_, ?_⟩
    · rw [mem_ball_zero_iff, hx0, norm_smul, hn]
      norm_num
    · rw [Set.mem_singleton_iff, hx0]
      exact smul_ne_zero (by norm_num) (toLp_ne_zero hz)
  have ht : toS3 x0 = z := by
    rw [toS3, hx0, unitE_smul_pos (by norm_num), unitE_of_norm_one hn, WithLp.ofLp_toLp]
  have := heq hx0m
  simp only [ht, Pi.zero_apply, Complex.normSq_eq_zero] at this
  exact hFz this

/-- **GAP 1, proved.** Instance of `smoothExhaustion_complex` (this file) at real `λ`: the draft's
`SmoothExhaustion`, word for word (the type of `round_character_spectrum_smooth_exhaustion`, B0 of
CHECK-SPIN-BRIDGE). -/
theorem smoothExhaustion_proved : SmoothExhaustion := by
  intro k lam F hF hchar hne heig
  obtain ⟨h, hh⟩ := smoothExhaustion_complex k (lam : ℂ) F hF hchar hne heig
  exact ⟨h, by exact_mod_cast hh⟩

/-- Instance of `smoothExhaustion_complex` (this file) on the polynomial functions: the statement of
the draft's `round_character_exhaustion_poly`, word for word. -/
theorem round_character_exhaustion_poly_of_smooth {k : ℤ} {lam : ℂ} {P : MvPolynomial Var ℂ}
    (hP : P ∈ windingSubmodule k) (hne : ∃ z, S3 z ∧ polyFun P z ≠ 0)
    (heig : ∀ z, S3 z → -roundLaplacian (polyFun P) z = lam * polyFun P z) :
    ∃ h : ℕ, lam = ((k.natAbs + 2 * h : ℕ) : ℂ) * (((k.natAbs + 2 * h : ℕ) : ℂ) + 2) :=
  smoothExhaustion_complex k lam (polyFun P) (polyFun_contDiff P) (winding_character hP) hne heig

/-- GAP 1 on the frozen goal's carrier (the Pilot's `SmoothRightChar`, `negRoundLap`), off the
origin: by the draft's `smoothExhaustion_iff_pilot`. -/
theorem pilotSmoothExhaustion_proved : PilotSmoothExhaustion :=
  smoothExhaustion_iff_pilot.1 smoothExhaustion_proved

/-- **The frozen goal `round_character_spectrum_goal`, on the Pilot's carrier as a type** (the
checker's `PCar`, `PL`): through the checker's `B6d_goal_iff_draft_gap`. -/
theorem round_character_spectrum_goal_pilot :
    Patterns.Finite.Targets.round_character_spectrum_goal PCar PL :=
  B6d_goal_iff_draft_gap.2 smoothExhaustion_proved

/-- The Pilot's leaf `rcs_exhaustion` on that carrier (the checker's `B6b_exhaustion`). -/
theorem rcs_exhaustion_pilot : Pilot.Leaf.rcs_exhaustion PCar PL :=
  B6b_exhaustion pilotSmoothExhaustion_proved

end

end SpaceSpin.Gap1

namespace SpaceSpin

/-- **S1 (ii), exhaustion, on the smooth functions.** For every winding `k`, every real `λ`
and every smooth `F` on `ℝ⁴` of character `k`, nonzero somewhere on the three-sphere, with
`−Δ_K F = λF` on the three-sphere: `λ = ℓ(ℓ + 2)`, `ℓ = |k| + 2h`. Full strength: every smooth
character-`k` function on the three-sphere extends to this class. Instance of
`Gap1.smoothExhaustion_complex` (this file) at real `λ`. The same statement on the frozen goal's
carrier is `PilotSmoothExhaustion` (`smoothExhaustion_iff_pilot`); with `B6d_goal_iff_draft_gap`
it gives the frozen goal `round_character_spectrum_goal` on the Pilot's carrier as a type
(`Gap1.round_character_spectrum_goal_pilot`). -/
theorem round_character_spectrum_smooth_exhaustion (k : ℤ) (lam : ℝ) (F : (Fin 2 → ℂ) → ℂ)
    (hF : ContDiff ℝ (⊤ : ℕ∞) F)
    (hchar : ∀ (ξ : ℝ) (z : Fin 2 → ℂ),
      F (rightTurn ξ z) = Complex.exp (-((k : ℂ) * ξ) * Complex.I) * F z)
    (hne : ∃ z, S3 z ∧ F z ≠ 0) (heig : ∀ z, S3 z → -roundLaplacian F z = lam * F z) :
    ∃ h : ℕ, lam = ((k.natAbs + 2 * h : ℕ) : ℝ) * (((k.natAbs + 2 * h : ℕ) : ℝ) + 2) :=
  Gap1.smoothExhaustion_proved k lam F hF hchar hne heig

end SpaceSpin

/-! ## The GAPs that are not Lean statements -/

-- GAP (S1 (iii), the identification; the leaf `rcm_identification` for the geometric carrier): the
-- degree-`ℓ`, winding-`k` eigenspace of `Δ_K` (on the smooth functions, on the Pilot's carrier
-- `SmoothRightChar`, or on the polynomial functions `PolyCharFun k`) is linearly equivalent to
-- `harmonicPiece (bideg k h)`. Proved here: the piece has dimension `ℓ + 1` (`polynomial_dimension`),
-- lies in the eigenspace (`harmonicPiece_eigen`; on the Pilot's carrier through
-- `pilot_round_character_existence`), and the reduction
-- (`round_character_multiplicity_of_identification`). What blocks it: (a) restriction to `S³` is
-- injective on a harmonic piece (a polynomial in `z, z̄` that vanishes on `ℂ²` is zero:
-- `MvPolynomial.funext_set` after the change of variables `z = x + iy`, `z̄ = x − iy`, with
-- homogeneity); (b) every eigenfunction of eigenvalue `ℓ(ℓ + 2)` is the restriction of an element of
-- the piece: the Fischer decomposition `W(p + 1, q + 1) = ker harmOp ⊕ |z|²·W(p, q)` (the dimensions
-- already match by `polynomial_dimension` and `finrank_bideg_W`; the intersection is zero by the
-- Fischer inner product), and on the smooth carrier the exhaustion GAP above. On the polynomial
-- carrier, (a) and (b) are pure algebra now (Fischer decomposition; dimensions already match); only
-- the smooth carrier waits on GAP 1.

-- GAP (S1 (iv), `round_character_complete_goal`): the carrier, the `L²` space of the character-`k`
-- functions for the normalized round measure `μ` of `S³` (not built here), and density in it of the
-- span of the character-`k` harmonics. What blocks it: `μ` in Mathlib (the Hopf-chart measure of
-- `hopfIntegral`, or the Haar measure of `SU(2)`); Stone–Weierstrass on the compact `S³` (the
-- coordinates separate points), `ContinuousMap.toLp_denseRange`; the projection to character `k` by
-- averaging over `h_ξ`; the Fischer decomposition (every polynomial restricted to `S³` is a sum of
-- harmonics).

-- GAP (S1 (v), the rest): proved here: `Δ_K` commutes with every `T_g` on every function, every
-- eigenspace is carried into itself, `T_{2π} F = (−1)^k F` and `T_{4π} F = F` on every function of
-- character `k`, about every axis (`full_turn_sign_character`, K1); about the third axis (SPECIFIC in
-- the axis, C4) every projection value lies in `−j, …, j` and `T_θ` acts on it by `e^{−imθ}`. What
-- blocks the rest: that each value `m = −j, …, j` occurs exactly once in a harmonic piece (an explicit
-- harmonic of each axial index, `Σ_c (−1)^c z₁^{c+s} z₂^{p−c−s} z̄₁^c z̄₂^{q−c} / (c!(c+s)!(p−c−s)!(q−c)!)`,
-- and the decomposition of the piece by axial index with `polynomial_dimension`); irreducibility (from
-- multiplicity one and the raising operator); unitarity (the left invariance of `μ`); and the
-- projections about every unit axis n = g·e₃ (by `roundLaplacian_leftTurn`; not proved here). On the
-- polynomial carrier, once each, irreducibility and unitarity for the Fischer inner product
-- (invariant under SU(2), no measure needed) are pure algebra now; unitarity for μ waits on μ.

-- GAP (S2 (i), (ii) for the whole wave Φ): on S-POS (OPL-0179, UNTRACED), the integral action and
-- energy of a finite-energy wave of character `k` are the sums of the modal ones of
-- `spin_mode_relations` (without S-POS a mode's action is I_Sω(|A|² − |B|²)). Candidate on file: the
-- drafted c3 `ObjectGeometry.modal_energy_sum` (`docs\general-batch-4\codex_draft\GeneralBatch4.lean`
-- line 252), which closes it once (a) the normalized character-`k` harmonics are a Hilbert basis of
-- the character-`k` part of L²(S³, μ) (GAPs 2, 3) and (b) each is an eigenmode of the form,
-- 𝔟(Y, ψ) = ℓ(ℓ + 2)⟨Y, ψ⟩ (Green's identity on S³). What blocks it besides: c2's freeze (the `K_S`
-- Form a member of the general class). The case of highest axial index of (b)'s gradient integral is
-- `Pilot.Closed.spin_axis_witness_goal_closed`. At the level of the modes S2 (i), (ii), (iii), (iv)
-- are proved here.

-- CLOSED (formerly GAP 6; CB3 and CB4 of CHECK-SPIN-BRIDGE, carried by FIX-SPIN-BRIDGE): the
-- frozen goal `round_character_spectrum_goal` on the Pilot's carrier as a type (`PCar k` the members
-- `F` with `SmoothRightChar k F`, `PL k` the map `negRoundLap`). The frozen goal on the Pilot's
-- carrier as a type is GAP 1 and nothing else. `round_carrier_closed` is proved (B5d of
-- CHECK-SPIN-BRIDGE, `B5d_round_carrier_closed`). Existence on that carrier as a type is proved
-- (B6a, `B6a_existence`). `round_character_spectrum_goal PCar PL ↔ PilotSmoothExhaustion ↔
-- SmoothExhaustion` (B6c, B6d: `B6c_goal_iff_gap1`, `B6d_goal_iff_draft_gap`). At the origin,
-- Mathlib's Laplacian within `{y ≠ 0}` is its Laplacian (B5a, `B5a_laplacianWithin_punctured`), and
-- it is 0 there on every degree-zero function (B5b, `B5b_laplacian_zero_of_degree_zero`). The
-- character clause off the origin is from Mathlib's `ContinuousLinearEquiv.iteratedFDerivWithin_comp_right`
-- (`Mathlib/Analysis/Calculus/ContDiff/Basic.lean` line 430), which needs no smoothness, with the
-- Laplacian's formula in any orthonormal basis (B4a of CHECK-SPIN-BRIDGE, `B4a_laplacianWithin_rot`).

/-! ## Axiom audit -/

#print axioms SpaceSpin.hasDerivAt_eval_curve
#print axioms SpaceSpin.deriv_deriv_eval_curve
#print axioms SpaceSpin.eulerOp_apply
#print axioms SpaceSpin.harmOp_apply
#print axioms SpaceSpin.pt_greatCircle
#print axioms SpaceSpin.circle_second_deriv
#print axioms SpaceSpin.frame_moment
#print axioms SpaceSpin.roundLaplacian_polyFun
#print axioms SpaceSpin.S3_iff
#print axioms SpaceSpin.turnFrame_orthonormal
#print axioms SpaceSpin.greatCircle_S3
#print axioms SpaceSpin.roundLaplacian_congr
#print axioms SpaceSpin.roundLaplacian_homogeneous
#print axioms SpaceSpin.round_harmonic_eigen
#print axioms SpaceSpin.euclidLaplacian_polyFun
#print axioms SpaceSpin.eval_weight_scale
#print axioms SpaceSpin.bidegree_character
#print axioms SpaceSpin.bidegree_isHomogeneous
#print axioms SpaceSpin.harmonicPiece_eigen
#print axioms SpaceSpin.highestHarmonic_mem
#print axioms SpaceSpin.polyFun_highestHarmonic
#print axioms SpaceSpin.midPoint_S3
#print axioms SpaceSpin.midPoint_ne
#print axioms SpaceSpin.bideg_diff
#print axioms SpaceSpin.round_character_existence
#print axioms SpaceSpin.character_integer
#print axioms SpaceSpin.su2_entries
#print axioms SpaceSpin.su2_star_mem
#print axioms SpaceSpin.act_apply
#print axioms SpaceSpin.act_S3
#print axioms SpaceSpin.act_turnFrame
#print axioms SpaceSpin.act_greatCircle
#print axioms SpaceSpin.roundLaplacian_leftTurn
#print axioms SpaceSpin.leftTurn_eigen
#print axioms SpaceSpin.turnMat_two_pi
#print axioms SpaceSpin.turnMat_four_pi
#print axioms SpaceSpin.full_turn_sign_character
#print axioms SpaceSpin.full_turn_sign
#print axioms SpaceSpin.full_turn_sign_winding
#print axioms SpaceSpin.full_turn_sign_harmonicPiece
#print axioms SpaceSpin.exp_real_I
#print axioms SpaceSpin.axial_projection
#print axioms SpaceSpin.axial_weight_range
#print axioms SpaceSpin.winding_character
#print axioms SpaceSpin.lapT_apply
#print axioms SpaceSpin.neg_roundLaplacian_eq_lapT
#print axioms SpaceSpin.eulerOp_mem
#print axioms SpaceSpin.harmOp_mem
#print axioms SpaceSpin.lapT_mem
#print axioms SpaceSpin.lapT_homogeneous
#print axioms SpaceSpin.harmOp_homogeneous
#print axioms SpaceSpin.totalDegree_sum_le
#print axioms SpaceSpin.sum_homogeneousComponent_le
#print axioms SpaceSpin.lapT_degree_drop
#print axioms SpaceSpin.homogeneousComponent_mem
#print axioms SpaceSpin.winding_degree_allowed
#print axioms SpaceSpin.totalDegree_le_of_top_zero
#print axioms SpaceSpin.lapT_C
#print axioms SpaceSpin.round_character_exhaustion_poly
#print axioms SpaceSpin.polyFun_contDiff
#print axioms SpaceSpin.round_character_spectrum_smooth_existence
#print axioms SpaceSpin.round_character_spectrum_smooth_exhaustion
#print axioms SpaceSpin.PolyCharFun.smul_apply
#print axioms SpaceSpin.negLapOp_apply
#print axioms SpaceSpin.negLapOp_apply_off
#print axioms SpaceSpin.bweight_winding
#print axioms SpaceSpin.polyChar_rcs_existence
#print axioms SpaceSpin.polyChar_rcs_exhaustion
#print axioms SpaceSpin.round_character_spectrum_poly
#print axioms SpaceSpin.circle_second_deriv_C2
#print axioms SpaceSpin.toLp_greatCircle
#print axioms SpaceSpin.realInner_comm
#print axioms SpaceSpin.inner_toLp
#print axioms SpaceSpin.norm_toLp_sq
#print axioms SpaceSpin.S3_iff_norm
#print axioms SpaceSpin.sphereFrame_orthonormal
#print axioms SpaceSpin.finrank_E4
#print axioms SpaceSpin.laplacian_sphere
#print axioms SpaceSpin.roundLaplacian_eq_ambient
#print axioms SpaceSpin.radial_derivs_zero
#print axioms SpaceSpin.roundLaplacian_eq_negRoundLap
#print axioms SpaceSpin.unitE_eq_real_smul
#print axioms SpaceSpin.norm_unitE
#print axioms SpaceSpin.unitE_of_norm_one
#print axioms SpaceSpin.negRoundLap_unitE
#print axioms SpaceSpin.S3_ofLp_unitE
#print axioms SpaceSpin.ray_unitE
#print axioms SpaceSpin.toLp_ne_zero
#print axioms SpaceSpin.negRoundLap_eigen_iff
#print axioms SpaceSpin.rayExt_S3
#print axioms SpaceSpin.unitE_smul_pos
#print axioms SpaceSpin.unitE_exp_smul
#print axioms SpaceSpin.ofLp_exp_smul
#print axioms SpaceSpin.contDiffAt_unitE
#print axioms SpaceSpin.rayExt_smoothRightChar
#print axioms SpaceSpin.pilot_round_character_existence
#print axioms SpaceSpin.pilot_exhaustion_poly
#print axioms SpaceSpin.pilot_leftTurn_eigen
#print axioms SpaceSpin.act_contDiff
#print axioms SpaceSpin.act_smul
#print axioms SpaceSpin.act_ne_zero
#print axioms SpaceSpin.B3a_turn_in_carrier
#print axioms SpaceSpin.B3b_pilot_turn_eigen
#print axioms SpaceSpin.smoothExhaustion_of_pilot
#print axioms SpaceSpin.cutExt_S3
#print axioms SpaceSpin.cutExt_contDiff
#print axioms SpaceSpin.cutExt_char
#print axioms SpaceSpin.pilotExhaustion_of_smooth
#print axioms SpaceSpin.smoothExhaustion_iff_pilot
#print axioms SpaceSpin.rotE_apply
#print axioms SpaceSpin.B4a_laplacianWithin_rot
#print axioms SpaceSpin.B4b_negRoundLap_char
#print axioms SpaceSpin.B4c_negRoundLap_degree_zero
#print axioms SpaceSpin.B4d_negRoundLap_smooth
#print axioms SpaceSpin.B4e_round_carrier_closed_iff_origin
#print axioms SpaceSpin.fderivWithin_punctured
#print axioms SpaceSpin.B5a_laplacianWithin_punctured
#print axioms SpaceSpin.B5b_laplacian_zero_of_degree_zero
#print axioms SpaceSpin.B5c_negRoundLap_zero
#print axioms SpaceSpin.B5d_round_carrier_closed
#print axioms SpaceSpin.PCar.zero_val
#print axioms SpaceSpin.PCar.smul_val
#print axioms SpaceSpin.PCar.mk_val
#print axioms SpaceSpin.PCar.ext'
#print axioms SpaceSpin.zeroAt0_mem
#print axioms SpaceSpin.negRoundLap_congr_off
#print axioms SpaceSpin.B6a_existence
#print axioms SpaceSpin.char_zero_of_origin
#print axioms SpaceSpin.B6b_exhaustion
#print axioms SpaceSpin.B6c_goal_iff_gap1
#print axioms SpaceSpin.B6d_goal_iff_draft_gap
#print axioms SpaceSpin.doublet_test
#print axioms SpaceSpin.constant_test
#print axioms SpaceSpin.suMatrix_mem
#print axioms SpaceSpin.suMatrix_col
#print axioms SpaceSpin.turnFrame_eq_right_translation
#print axioms SpaceSpin.pauli_sq
#print axioms SpaceSpin.oneParam_add
#print axioms SpaceSpin.greatCircle_eq_right_translation
#print axioms SpaceSpin.turn_invariant_is_constant
#print axioms SpaceSpin.spinFreq_zero
#print axioms SpaceSpin.spinFreq_strictMono
#print axioms SpaceSpin.spinFreq_pos
#print axioms SpaceSpin.spin_modal_minimum
#print axioms SpaceSpin.spin_inertia_zero_iff
#print axioms SpaceSpin.spin_energy_zero_iff
#print axioms SpaceSpin.spin_mode_relations
#print axioms SpaceSpin.spinFreq_eq_zero_iff
#print axioms SpaceSpin.spin_energy_zero_winding
#print axioms SpaceSpin.roundLaplacian_const_mul
#print axioms SpaceSpin.separated_wave
#print axioms SpaceSpin.weight_bweight
#print axioms SpaceSpin.bmono_apply
#print axioms SpaceSpin.finrank_bideg_W
#print axioms SpaceSpin.harmOp_maps
#print axioms SpaceSpin.harmOp_monomial_lift
#print axioms SpaceSpin.harmOp_onto
#print axioms SpaceSpin.pderiv_inl_eq_zero
#print axioms SpaceSpin.pderiv_inr_eq_zero
#print axioms SpaceSpin.polynomial_dimension
#print axioms SpaceSpin.round_character_multiplicity_of_identification
#print axioms SpaceSpin.harmonic_total_dimension
#print axioms SpaceSpin.hopfChart_S3
#print axioms SpaceSpin.hopf_chart_metric
#print axioms SpaceSpin.hopfVel_hasDerivAt
#print axioms SpaceSpin.highestMonomial_eq
#print axioms SpaceSpin.Gap1.turnFrame_add
#print axioms SpaceSpin.Gap1.turnFrame_smul
#print axioms SpaceSpin.Gap1.turnFrame_turnFrame
#print axioms SpaceSpin.Gap1.realInner_turnFrame
#print axioms SpaceSpin.Gap1.rotFun_zero
#print axioms SpaceSpin.Gap1.rotFun_add
#print axioms SpaceSpin.Gap1.rotFun_smul
#print axioms SpaceSpin.Gap1.turnFrame_rotFun
#print axioms SpaceSpin.Gap1.rotFun_rotFun
#print axioms SpaceSpin.Gap1.realInner_rotFun
#print axioms SpaceSpin.Gap1.norm_toLp_rotFun
#print axioms SpaceSpin.Gap1.rotL
#print axioms SpaceSpin.Gap1.ofLp_rotL
#print axioms SpaceSpin.Gap1.rotFun_eq
#print axioms SpaceSpin.Gap1.contDiff_turnFrame
#print axioms SpaceSpin.Gap1.contDiff_rotFun
#print axioms SpaceSpin.Gap1.deriv_flow
#print axioms SpaceSpin.Gap1.roundLaplacian_eq_vd
#print axioms SpaceSpin.Gap1.hasDerivAt_rotFun
#print axioms SpaceSpin.Gap1.hasDerivAt_flow
#print axioms SpaceSpin.Gap1.vd_eq_fderiv
#print axioms SpaceSpin.Gap1.hasDerivAt_flow_vd
#print axioms SpaceSpin.Gap1.vd_mul
#print axioms SpaceSpin.Gap1.vd_contDiff
#print axioms SpaceSpin.Gap1.measurableSet_PBall
#print axioms SpaceSpin.Gap1.isOpen_PBall
#print axioms SpaceSpin.Gap1.ne_zero_of_mem_PBall
#print axioms SpaceSpin.Gap1.volume_PBall_lt_top
#print axioms SpaceSpin.Gap1.S3_toS3
#print axioms SpaceSpin.Gap1.norm_unitE_le
#print axioms SpaceSpin.Gap1.norm_toLp_toS3_le
#print axioms SpaceSpin.Gap1.measurable_toS3
#print axioms SpaceSpin.Gap1.continuousAt_toS3
#print axioms SpaceSpin.Gap1.exists_bound_ball
#print axioms SpaceSpin.Gap1.integrableOn_comp
#print axioms SpaceSpin.Gap1.integrableOn_mul
#print axioms SpaceSpin.Gap1.preimage_PBall
#print axioms SpaceSpin.Gap1.setIntegral_PBall_comp
#print axioms SpaceSpin.Gap1.unitE_map
#print axioms SpaceSpin.Gap1.toS3_rotL
#print axioms SpaceSpin.Gap1.toS3_rotE
#print axioms SpaceSpin.Gap1.integral_vd_eq_zero
#print axioms SpaceSpin.Gap1.integral_vd_mul
#print axioms SpaceSpin.Gap1.integral_roundLaplacian_symm
#print axioms SpaceSpin.Gap1.integral_char_orth
#print axioms SpaceSpin.Gap1.integral_lapT
#print axioms SpaceSpin.Gap1.integral_polyFun_sub_smul
#print axioms SpaceSpin.Gap1.integral_polyFun_zero
#print axioms SpaceSpin.Gap1.integral_poly_winding
#print axioms SpaceSpin.Gap1.integral_poly
#print axioms SpaceSpin.Gap1.continuous_coordFun
#print axioms SpaceSpin.Gap1.polyC_apply
#print axioms SpaceSpin.Gap1.star_polyFun
#print axioms SpaceSpin.Gap1.polyAlg
#print axioms SpaceSpin.Gap1.polyAlg_separatesPoints
#print axioms SpaceSpin.Gap1.exists_poly_near
#print axioms SpaceSpin.Gap1.smoothExhaustion_complex
#print axioms SpaceSpin.Gap1.smoothExhaustion_proved
#print axioms SpaceSpin.Gap1.round_character_exhaustion_poly_of_smooth
#print axioms SpaceSpin.Gap1.pilotSmoothExhaustion_proved
#print axioms SpaceSpin.Gap1.round_character_spectrum_goal_pilot
#print axioms SpaceSpin.Gap1.rcs_exhaustion_pilot
