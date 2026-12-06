import Mathlib

/-! # FREEZE-PREP-3 core `Round3_RouteACore.lean` (statements only; every proof is `sorry`)

Proposed by FREEZE-PREP-3, Sunday 6 December 2026, for the project manager's decision (step T3).
DERIVE-ROUTE-A (force-electrostatic-overlap E-3), cards RA-1 to RA-4 as corrected by FIX-DERIVE-ROUTE-A (section 13). PAIR-ONLY (UNTRACED) is a named premise of RA-2's reading (iii), in prose; it enters no Lean statement here. Source: the fixed DeriveRouteA.lean.
Source file: `LEAN/patterns_codex2/fix_route_a/DeriveRouteA.lean`; each statement below is its text, character for character; the
definitions, `open` and `variable` lines the statements rest on are the source's. Compile with
`lake -d LEAN/patterns_codex2 env lean` (no build). -/

set_option linter.unusedVariables false

/-!
# DERIVE-ROUTE-A scratch (force-electrostatic-overlap, E-3, route (a) under P-WAVE-KEPT)

Scratch only: compiled with `lake -d LEAN\patterns env lean DeriveRouteA.lean`,
never built into a root. Four general statements, each over its whole class:

* RA-1 `parity_decomposition`, `e4i_iff_parity`, `e4i_parity_necessary`, `e4i_parity_sufficient`,
  `equal_sizes_iff_parity`: for every function of the receiver's and the source's charge signs (four
  reals: the offset along n at (+,+), (−,−), (+,−), (−,+)), its four parity parts; E-4 (i) (like apart,
  opposite together) exactly when minus the part odd in both exceeds every combination of the other
  three; one size in the pattern O(+,+) = O(−,−) = −O(+,−) = −O(−,+) exactly when the other three
  parts are zero, and, besides, the observed signs exactly when also the part odd in both is
  negative (FIX-DERIVE-ROUTE-A, correction C1 of CHECK-DERIVE-ROUTE-A: `equal_sizes_iff_parity`
  carries the one size only; X1h is one size with like together).
* RA-2 `offsetAlong_eq`, `route_a_reversal_iff`: for every finite share and every factor f = g ± e
  positive at every option, the offset along n of the odds under 1/(g + e) and under 1/(g − e) have
  opposite signs exactly when |S(e/(g² − e²))| > |S(g/(g² − e²))|, S the share's covariance sum with
  the place along n.
* RA-3 `stationary_odd`, `stationary_interaction_even`: for every member Ω of the charge-coupling family
  with Ω(−z) = 2Ω(0) − Ω(z) and derivative dΩ, every k and every symmetric set I in which the
  stationary point of k z²/2 + J Ω(z) is unique for every J: the stationary point is odd in J, and
  the interaction J Ω at it changes by −2 J Ω(0) when J reverses (even in J exactly when Ω(0) = 0).
* RA-4 `tilted_mean_mono`: for every finite share and every function u of the options, the mean of u
  under the share tilted by e^{t u} does not decrease as t grows. Its reading (in the derivation, not
  here): where the clock-rate gradient a_f := −C²∇ln f is one vector across the receiver's places,
  the offset (the force) is a strictly increasing bounded function of |a_f|; a_f is not a force.

FIX-DERIVE-ROUTE-A (6 December 2026): this file is the checker's `CheckRouteA.lean` (the deriver's
scratch byte for byte, SHA-256 5cb50b82…6d299892, with the checker's additions appended), with two
docstrings corrected (this header's RA-1 line and RA-1 (iv)); no statement changed. Carried from the
check: `CheckRouteA.source_as_receiver_iff` (a step inside RA-2 (ii)), `CheckRouteA.lfc1_signs_one_size_iff`
(LF-C1 widened, an instance of RA-1 by substitution), and three members (`example`s). The X4 and X10
computations are in the check's `check_route_a.py`, not in Lean.
-/

open Finset Real

namespace DeriveRouteA

/-! ## RA-1: the parity parts of the offset along n, and E-4 (i) -/

section Parity

/-- The part even in both signs. Arguments: L₁ = O(+,+), L₂ = O(−,−), P₁ = O(+,−), P₂ = O(−,+). -/
noncomputable def Oee (L₁ L₂ P₁ P₂ : ℝ) : ℝ := (L₁ + L₂ + P₁ + P₂) / 4
/-- The part odd in the receiver's sign, even in the source's. -/
noncomputable def Ooe (L₁ L₂ P₁ P₂ : ℝ) : ℝ := (L₁ - L₂ + P₁ - P₂) / 4
/-- The part even in the receiver's sign, odd in the source's. -/
noncomputable def Oeo (L₁ L₂ P₁ P₂ : ℝ) : ℝ := (L₁ - L₂ - P₁ + P₂) / 4
/-- The part odd in both signs (it depends on the signs through their product). -/
noncomputable def Ooo (L₁ L₂ P₁ P₂ : ℝ) : ℝ := (L₁ + L₂ - P₁ - P₂) / 4

/-- **RA-1 (i).** Every function of the two signs is the sum of its four parity parts. -/
theorem parity_decomposition (L₁ L₂ P₁ P₂ : ℝ) :
    L₁ = Oee L₁ L₂ P₁ P₂ + Ooe L₁ L₂ P₁ P₂ + Oeo L₁ L₂ P₁ P₂ + Ooo L₁ L₂ P₁ P₂ ∧
    L₂ = Oee L₁ L₂ P₁ P₂ - Ooe L₁ L₂ P₁ P₂ - Oeo L₁ L₂ P₁ P₂ + Ooo L₁ L₂ P₁ P₂ ∧
    P₁ = Oee L₁ L₂ P₁ P₂ + Ooe L₁ L₂ P₁ P₂ - Oeo L₁ L₂ P₁ P₂ - Ooo L₁ L₂ P₁ P₂ ∧
    P₂ = Oee L₁ L₂ P₁ P₂ - Ooe L₁ L₂ P₁ P₂ + Oeo L₁ L₂ P₁ P₂ - Ooo L₁ L₂ P₁ P₂ := by
  sorry

/-- **RA-1 (ii).** E-4 (i), with n toward the source (like pairs apart: L < 0; opposite pairs
together: P > 0), holds exactly when minus the part odd in both signs exceeds each of the four
combinations of the other three parts. -/
theorem e4i_iff_parity (L₁ L₂ P₁ P₂ : ℝ) :
    (L₁ < 0 ∧ L₂ < 0 ∧ 0 < P₁ ∧ 0 < P₂) ↔
      (Oee L₁ L₂ P₁ P₂ + Ooe L₁ L₂ P₁ P₂ + Oeo L₁ L₂ P₁ P₂ < -Ooo L₁ L₂ P₁ P₂ ∧
       Oee L₁ L₂ P₁ P₂ - Ooe L₁ L₂ P₁ P₂ - Oeo L₁ L₂ P₁ P₂ < -Ooo L₁ L₂ P₁ P₂ ∧
       -Oee L₁ L₂ P₁ P₂ - Ooe L₁ L₂ P₁ P₂ + Oeo L₁ L₂ P₁ P₂ < -Ooo L₁ L₂ P₁ P₂ ∧
       -Oee L₁ L₂ P₁ P₂ + Ooe L₁ L₂ P₁ P₂ - Oeo L₁ L₂ P₁ P₂ < -Ooo L₁ L₂ P₁ P₂) := by
  sorry

/-- **RA-1 (iii), necessary.** Under E-4 (i), minus the part odd in both signs exceeds the size of
each other part. -/
theorem e4i_parity_necessary (L₁ L₂ P₁ P₂ : ℝ) (h : L₁ < 0 ∧ L₂ < 0 ∧ 0 < P₁ ∧ 0 < P₂) :
    |Oee L₁ L₂ P₁ P₂| < -Ooo L₁ L₂ P₁ P₂ ∧ |Ooe L₁ L₂ P₁ P₂| < -Ooo L₁ L₂ P₁ P₂ ∧
      |Oeo L₁ L₂ P₁ P₂| < -Ooo L₁ L₂ P₁ P₂ := by
  sorry

/-- **RA-1 (iii), sufficient.** If minus the part odd in both signs exceeds the sum of the sizes of
the other three parts, E-4 (i) holds. -/
theorem e4i_parity_sufficient (L₁ L₂ P₁ P₂ : ℝ)
    (h : |Oee L₁ L₂ P₁ P₂| + |Ooe L₁ L₂ P₁ P₂| + |Oeo L₁ L₂ P₁ P₂| < -Ooo L₁ L₂ P₁ P₂) :
    L₁ < 0 ∧ L₂ < 0 ∧ 0 < P₁ ∧ 0 < P₂ := by
  sorry

/-- **RA-1 (iv).** The four values have one size in the pattern L₁ = L₂ = −P₁ = −P₂ exactly when
the parts even in both, odd in the receiver's alone and odd in the source's alone are all zero. They
have, besides, the observed signs exactly when also the part odd in both is negative (CHECK-DERIVE-
ROUTE-A, correction C1 and X1h; this statement carries the one size only). -/
theorem equal_sizes_iff_parity (L₁ L₂ P₁ P₂ : ℝ) :
    (L₁ = L₂ ∧ L₂ = -P₁ ∧ P₁ = P₂) ↔
      (Oee L₁ L₂ P₁ P₂ = 0 ∧ Ooe L₁ L₂ P₁ P₂ = 0 ∧ Oeo L₁ L₂ P₁ P₂ = 0) := by
  sorry

end Parity

/-! ## RA-2: route (a), the receiver's reversal f = g + e ↦ g − e -/

section RouteA

variable {ι : Type*} [Fintype ι]

/-- The share's covariance sum of the place along n (`u`) with a quantity `v`:
S = Σ p (u − ū) v, ū the share's own centre along n. -/
noncomputable def S (p u v : ι → ℝ) : ℝ :=
  ∑ i, p i * (u i - (∑ j, p j * u j) / (∑ j, p j)) * v i

/-- The offset along n of the centre of the odds under the factor `w`, from the share's own centre. -/
noncomputable def offsetAlong (p w u : ι → ℝ) : ℝ :=
  (∑ i, p i * w i * u i) / (∑ i, p i * w i) - (∑ i, p i * u i) / (∑ i, p i)

/-- **RA-2.** Route (a) (w = 1/f, card C2), the receiver's reversal turning f = g + e into g − e at
every option (g the part of f even in the receiver's charge, e the part odd in it; both values of f
positive). For every finite set of options, every share ≥ 0 with a positive total and every place
along n: the offsets along n of the centre of the odds for the two signs have opposite signs exactly
when |S(e/(g² − e²))| > |S(g/(g² − e²))|. -/
theorem route_a_reversal_iff (p u g e : ι → ℝ) (hp : ∀ i, 0 ≤ p i) (hP : 0 < ∑ i, p i)
    (hplus : ∀ i, 0 < g i + e i) (hminus : ∀ i, 0 < g i - e i) :
    offsetAlong p (fun i => 1 / (g i + e i)) u * offsetAlong p (fun i => 1 / (g i - e i)) u < 0 ↔
      |S p u (fun i => g i / (g i ^ 2 - e i ^ 2))| <
        |S p u (fun i => e i / (g i ^ 2 - e i ^ 2))| := by
  sorry

end RouteA

/-! ## RA-3: the charge-coupling interaction at its stationary point -/

section Stationary

/-- **RA-3 (i).** For every member Ω of the family with derivative dΩ and Ω(−z) = 2Ω(0) − Ω(z), every
k, every set I closed under z ↦ −z in which, for every J, the stationary point of k z²/2 + J Ω(z)
(k z + J dΩ(z) = 0) is unique and is zs J: the stationary point is odd in J. -/
theorem stationary_odd (k : ℝ) (Ω dΩ : ℝ → ℝ) (hder : ∀ z, HasDerivAt Ω (dΩ z) z)
    (hodd : ∀ z, Ω (-z) = 2 * Ω 0 - Ω z) (I : Set ℝ) (hI : ∀ z ∈ I, -z ∈ I) (zs : ℝ → ℝ)
    (hzs : ∀ J, zs J ∈ I ∧ k * zs J + J * dΩ (zs J) = 0)
    (huniq : ∀ J z, z ∈ I → k * z + J * dΩ z = 0 → z = zs J) (J : ℝ) :
    zs (-J) = -zs J := by
  sorry

/-- **RA-3 (ii).** On the same class, the interaction at the stationary point, U*(J) = J Ω(zs J),
changes by −2 J Ω(0) when J reverses; it is even in J exactly when J Ω(0) = 0 (EQP4: Ω(0) = 0). -/
theorem stationary_interaction_even (k : ℝ) (Ω dΩ : ℝ → ℝ) (hder : ∀ z, HasDerivAt Ω (dΩ z) z)
    (hodd : ∀ z, Ω (-z) = 2 * Ω 0 - Ω z) (I : Set ℝ) (hI : ∀ z ∈ I, -z ∈ I) (zs : ℝ → ℝ)
    (hzs : ∀ J, zs J ∈ I ∧ k * zs J + J * dΩ (zs J) = 0)
    (huniq : ∀ J z, z ∈ I → k * z + J * dΩ z = 0 → z = zs J) (J : ℝ) :
    (-J) * Ω (zs (-J)) = J * Ω (zs J) - 2 * J * Ω 0 := by
  sorry

/-- **RA-3 (iii).** The source's reversal Ω ↦ −Ω gives the stationary equation of the receiver's
reversal J ↦ −J: k z + J (−dΩ z) = k z + (−J) dΩ z, so at the stationary point it changes U* as
RA-3 (ii) says. -/
theorem source_reversal_same_equation (k J z d : ℝ) : k * z + J * (-d) = k * z + (-J) * d := by
  sorry

end Stationary

/-! ## RA-4: the tilted mean -/

section Tilt

variable {ι : Type*} [Fintype ι]

/-- The mean of u under the share p tilted by e^{t u}. -/
noncomputable def tiltedMean (p u : ι → ℝ) (t : ℝ) : ℝ :=
  (∑ i, p i * u i * exp (t * u i)) / (∑ i, p i * exp (t * u i))

/-- **RA-4.** For every finite set of options, every share ≥ 0 with a positive total and every
function u of the options, the tilted mean of u does not decrease as the tilt grows. -/
theorem tilted_mean_mono (p u : ι → ℝ) (hp : ∀ i, 0 ≤ p i) (hP : 0 < ∑ i, p i) {a b : ℝ}
    (hab : a ≤ b) : tiltedMean p u a ≤ tiltedMean p u b := by
  sorry

end Tilt

end DeriveRouteA

/-! # CHECK-DERIVE-ROUTE-A additions (the checker's; appended to an unchanged copy of the scratch)

Each `example` applies a statement of the scratch to a member of its class, so that no hypothesis
set is empty; the two theorems are the checker's own, each general in its class.
Carried by FIX-DERIVE-ROUTE-A unchanged, from `reviews\CHECK-DERIVE-ROUTE-A_work\CheckRouteA.lean`. -/

namespace CheckRouteA
open DeriveRouteA

end CheckRouteA
