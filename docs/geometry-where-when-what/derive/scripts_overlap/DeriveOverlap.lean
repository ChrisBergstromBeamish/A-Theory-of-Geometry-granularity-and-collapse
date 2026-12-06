import Mathlib
import CollapseFromObservation.Ownership

/-!
# DERIVE-OVERLAP scratch (geometry-where-when-what; blocker 1 of the open proofs)

Scratch only: compiled with `lake env lean` from `LEAN\patterns_codex2`, never built
into a root. Two definitions are the cards of DERIVE-OVERLAP (verdict WRITE in its minimum-chain
audit); every theorem below is a CHECK of a statement the audit gives the verdict ONE-LINE (an
identity from definitions, or one call of Mathlib), compiled here so that the derivation's text can
cite a compiled form. None is proposed as a card.

* Card OV-DEF, `PairingData` with `density`, `onRegion`, `pairing`: the pairing of two waves over
  M3,1 and the internal spaces (GEO-X-17, proposed). The comparison space at each point carries a
  bilinear form with cross blocks allowed, zero cross blocks an instance.
* Card OV-TYPE, `BlocksX`: the metric of M3,1 and the internal directions with a cross block between
  them, zero an instance (`ofBlocks`), in place of `CollapseFromObservation.Ownership.Blocks`, which
  has no cross block (NOTES-OVERLAP, alarm A3).
* The checker's six statements (`CheckDeriveOverlap`, at the end of this file), carried in unchanged
  from `check_overlap/CheckOverlapExtra.lean` by FIX-DERIVE-OVERLAP, where the corrected derivation
  cites them: `zero_momentum_is_zero_momentum`, `zero_momentum_full_clock`,
  `inverse_external_block`, `inverse_cross_block`, `inverse_internal_block`,
  `reversal_isometry_iff`.

Nothing here says that any two spaces are orthogonal, or that they are not: the angle is not
determined (the author, 6 December 2026, msg_1446).
-/

set_option linter.style.longLine false

namespace DeriveOverlap

open MeasureTheory Matrix
open CollapseFromObservation.Ownership

noncomputable section

/-! ## Card OV-DEF: the pairing -/

/-- The data of a pairing (GEO-X-17, proposed). `proj` sends each point of the domain to the event
it lies over; `form y` is the inner product of the comparison space at `y`, a bilinear form whose
cross blocks between the parts from different spaces may be zero or not; `vol` is the measure on the
physical volume. The readings of the two waves (the wave, its density, a derivative, a response it
makes, or its value carried into another space's values by a comparison) are sections `∀ y, W y`. -/
structure PairingData (D E : Type*) [MeasurableSpace D] (W : D → Type*)
    [∀ y, AddCommGroup (W y)] [∀ y, Module ℝ (W y)] where
  proj : D → E
  form : ∀ y, LinearMap.BilinForm ℝ (W y)
  vol : Measure D

variable {D E : Type*} [MeasurableSpace D] {W : D → Type*}
  [∀ y, AddCommGroup (W y)] [∀ y, Module ℝ (W y)]

/-- The pairing density at `y` of two readings. -/
def PairingData.density (P : PairingData D E W) (a b : ∀ y, W y) (y : D) : ℝ :=
  P.form y (a y) (b y)

/-- The pairing on a region `V` of events: the density integrated over the points lying over `V`. -/
def PairingData.onRegion (P : PairingData D E W) (V : Set E) (a b : ∀ y, W y) : ℝ :=
  ∫ y in P.proj ⁻¹' V, P.density a b y ∂P.vol

/-- The pairing over every event. -/
def PairingData.pairing (P : PairingData D E W) (a b : ∀ y, W y) : ℝ :=
  P.onRegion Set.univ a b

/-- CHECK (ONE-LINE): the density is linear in the first reading. -/
theorem density_add_left (P : PairingData D E W) (a a' b : ∀ y, W y) (y : D) :
    P.density (a + a') b y = P.density a b y + P.density a' b y := by
  simp [PairingData.density]

/-- CHECK (ONE-LINE): the density is linear in the second reading. -/
theorem density_add_right (P : PairingData D E W) (a b b' : ∀ y, W y) (y : D) :
    P.density a (b + b') y = P.density a b y + P.density a b' y := by
  simp [PairingData.density]

/-- Witness of card OV-DEF, the F1 instance: one wave's density against a response on places, with
the measure on the physical volume given by a factor `w` (√det h on the rulers). -/
def f1Data {E : Type*} [MeasurableSpace E] (μ : Measure E) (w : E → ℝ) :
    PairingData E E (fun _ => ℝ) where
  proj := id
  form := fun _ => LinearMap.mul ℝ ℝ
  vol := μ.withDensity (fun x => ENNReal.ofReal (w x))

theorem f1Data_density {E : Type*} [MeasurableSpace E] (μ : Measure E) (w : E → ℝ)
    (p u : E → ℝ) (y : E) : (f1Data μ w).density p u y = p y * u y := by
  simp [PairingData.density, f1Data]

/-- The comparison form on the joint jet `m ⊕ n` with a cross block `X`. -/
def jointForm {m n : Type*} [Fintype m] [Fintype n] [DecidableEq m] [DecidableEq n]
    (gE : Matrix m m ℝ) (X : Matrix m n ℝ) (gI : Matrix n n ℝ) :
    LinearMap.BilinForm ℝ (m ⊕ n → ℝ) :=
  Matrix.toBilin' (Matrix.fromBlocks gE X Xᵀ gI)

/-- Witness of card OV-DEF with a cross block (the F6b and F6a instances): every point carries the
joint jet with the form `jointForm`. -/
def crossData {D E m n : Type*} [MeasurableSpace D] [Fintype m] [Fintype n] [DecidableEq m]
    [DecidableEq n] (proj : D → E) (gE : D → Matrix m m ℝ) (X : D → Matrix m n ℝ)
    (gI : D → Matrix n n ℝ) (ν : Measure D) : PairingData D E (fun _ => m ⊕ n → ℝ) where
  proj := proj
  form := fun y => jointForm (gE y) (X y) (gI y)
  vol := ν

/-- CHECK (ONE-LINE; OV-1 (iii)): with the cross block zero, the joint form is the sum of the two
blocks' forms. -/
theorem jointForm_zero_cross {m n : Type*} [Fintype m] [Fintype n] [DecidableEq m] [DecidableEq n]
    (gE : Matrix m m ℝ) (gI : Matrix n n ℝ) (v w : m ⊕ n → ℝ) :
    jointForm gE 0 gI v w =
      Matrix.toBilin' gE (fun i => v (Sum.inl i)) (fun i => w (Sum.inl i)) +
        Matrix.toBilin' gI (fun j => v (Sum.inr j)) (fun j => w (Sum.inr j)) := by
  simp [jointForm, Matrix.toBilin'_apply, Fintype.sum_sum_type]

/-! ## Checks: the part of a quadratic reading that the receiver's reversal reverses (OV-3 (ii)) -/

/-- CHECK (ONE-LINE): Q(a + b) − Q(a − b) is twice the polar form. -/
theorem odd_part_eq_polar {V : Type*} [AddCommGroup V] [Module ℝ V] (Q : QuadraticMap ℝ V ℝ)
    (a b : V) : Q (a + b) - Q (a - b) = 2 * QuadraticMap.polar Q a b := by
  have h := QuadraticMap.polar_neg_right Q a b
  simp only [QuadraticMap.polar, QuadraticMap.map_neg] at h
  unfold QuadraticMap.polar
  rw [sub_eq_add_neg a b]
  linarith

/-- CHECK (ONE-LINE): for every involution `R`, a quadratic reading is kept by `R` exactly when its
polar form pairs every vector `R` keeps with every vector `R` reverses to zero. -/
theorem invariant_iff_no_cross {V : Type*} [AddCommGroup V] [Module ℝ V] (Q : QuadraticMap ℝ V ℝ)
    (R : V →ₗ[ℝ] V) (hR : ∀ v, R (R v) = v) :
    (∀ v, Q (R v) = Q v) ↔ ∀ a b, R a = a → R b = -b → QuadraticMap.polar Q a b = 0 := by
  constructor
  · intro h a b ha hb
    have h1 : R (a + b) = a - b := by rw [map_add, ha, hb, sub_eq_add_neg]
    have h2 := h (a + b)
    rw [h1] at h2
    have h3 := odd_part_eq_polar Q a b
    linarith
  · intro h v
    set a : V := (1 / 2 : ℝ) • (v + R v) with ha_def
    set b : V := (1 / 2 : ℝ) • (v - R v) with hb_def
    have hab : a + b = v := by
      rw [ha_def, hb_def, ← smul_add, add_add_sub_cancel, ← two_smul ℝ v, smul_smul]
      norm_num
    have hRa : R a = a := by
      rw [ha_def, map_smul, map_add, hR, add_comm]
    have hRb : R b = -b := by
      rw [hb_def, map_smul, map_sub, hR, ← smul_neg, neg_sub]
    have hRv : R v = a - b := by
      rw [← hab, map_add, hRa, hRb, sub_eq_add_neg]
    have h3 := odd_part_eq_polar Q a b
    rw [hab, ← hRv] at h3
    have h4 := h a b hRa hRb
    linarith

/-! ## Checks: the cross block and the volume (OV-4) -/

/-- CHECK (ONE-LINE, Mathlib `Matrix.det_fromBlocks₂₂`): the joint volume factor is the internal
one times the horizontal one, for every cross block. -/
theorem joint_det {m n : Type*} [Fintype m] [Fintype n] [DecidableEq m] [DecidableEq n]
    (gE : Matrix m m ℝ) (X : Matrix m n ℝ) (gI : Matrix n n ℝ) [Invertible gI] :
    (Matrix.fromBlocks gE X Xᵀ gI).det = gI.det * (gE - X * ⅟gI * Xᵀ).det :=
  Matrix.det_fromBlocks₂₂ gE X Xᵀ gI

/-- CHECK (ONE-LINE): the horizontal metric is the same for a cross block and its reverse. -/
theorem horizontal_even {m n : Type*} [Fintype m] [Fintype n]
    (gE : Matrix m m ℝ) (X : Matrix m n ℝ) (gIinv : Matrix n n ℝ) :
    gE - (-X) * gIinv * (-X)ᵀ = gE - X * gIinv * Xᵀ := by
  simp [Matrix.transpose_neg, Matrix.neg_mul, Matrix.mul_neg]

/-- CHECK (ONE-LINE): so is the joint volume factor. -/
theorem joint_det_even {m n : Type*} [Fintype m] [Fintype n] [DecidableEq m] [DecidableEq n]
    (gE : Matrix m m ℝ) (X : Matrix m n ℝ) (gI : Matrix n n ℝ) [Invertible gI] :
    (Matrix.fromBlocks gE (-X) (-X)ᵀ gI).det = (Matrix.fromBlocks gE X Xᵀ gI).det := by
  rw [joint_det, joint_det, horizontal_even]

/-! ## Card OV-TYPE: the metric with a cross block -/

/-- The external and internal metric with a cross block between M3,1 and the internal directions,
and the curvature slots of `Blocks`. A zero cross block is an instance (`ofBlocks`). -/
structure BlocksX (U D : Type*) where
  externalMetric : M31 → U → MetricBlock (Fin 4)
  crossMetric : M31 → U → Matrix (Fin 4) D ℝ
  internalMetric : M31 → U → MetricBlock D
  externalCurvature : M31 → U → CurvatureBlock (Fin 4)
  internalCurvature : M31 → U → CurvatureBlock D

variable {U D' : Type*}

/-- Witness of card OV-TYPE: every `Blocks` is the member of `BlocksX` with a zero cross block. -/
def ofBlocks (g : Blocks U D') : BlocksX U D' where
  externalMetric := g.externalMetric
  crossMetric := fun _ _ => 0
  internalMetric := g.internalMetric
  externalCurvature := g.externalCurvature
  internalCurvature := g.internalCurvature

/-- The same member with its cross block set to zero. -/
def withoutCross (g : BlocksX U D') : BlocksX U D' := { g with crossMetric := fun _ _ => 0 }

/-- The horizontal metric: the external block less X gI⁻¹ Xᵀ. -/
def horizontal [Fintype D'] [DecidableEq D'] (g : BlocksX U D') (x : M31) (u : U) :
    MetricBlock (Fin 4) :=
  g.externalMetric x u - g.crossMetric x u * (g.internalMetric x u)⁻¹ * (g.crossMetric x u)ᵀ

/-- The clock read with the horizontal metric on the projected tangent. -/
def pathRateH [Fintype D'] [DecidableEq D'] (g : BlocksX U D') (x : ℝ → M31) (u : ℝ → U)
    (t : ℝ) : ℝ :=
  Real.sqrt (clockSquare (horizontal g (x t) (u t)) (tangent x t))

/-- The full clock square of a store moving with tangent `v` in M3,1 and `w` in the internal
directions. -/
def fullClockSquare [Fintype D'] (g : BlocksX U D') (x : M31) (u : U) (v : M31) (w : D' → ℝ) : ℝ :=
  clockSquare (g.externalMetric x u) v + 2 * (v ⬝ᵥ (g.crossMetric x u *ᵥ w)) +
    w ⬝ᵥ (g.internalMetric x u *ᵥ w)

/-- CHECK (ONE-LINE): at a zero cross block the horizontal metric is the external block. -/
theorem horizontal_ofBlocks [Fintype D'] [DecidableEq D'] (g : Blocks U D') (x : M31) (u : U) :
    horizontal (ofBlocks g) x u = g.externalMetric x u := by
  simp [horizontal, ofBlocks]

/-- CHECK (ONE-LINE): every clock of `Blocks` is the horizontal clock of its zero-cross member, for
every store and every internal motion: each result on `Blocks` is the zero-cross instance. -/
theorem pathRateH_ofBlocks [Fintype D'] [DecidableEq D'] (g : Blocks U D') (x : ℝ → M31)
    (u : ℝ → U) (t : ℝ) : pathRateH (ofBlocks g) x u t = pathRate g x u t := by
  simp [pathRateH, pathRate, horizontal_ofBlocks]

/-- CHECK (ONE-LINE): the full clock square differs from the zero-cross one by the cross term. -/
theorem fullClock_cross_difference [Fintype D'] (g : BlocksX U D') (x : M31) (u : U) (v : M31)
    (w : D' → ℝ) :
    fullClockSquare g x u v w - fullClockSquare (withoutCross g) x u v w =
      2 * (v ⬝ᵥ (g.crossMetric x u *ᵥ w)) := by
  simp [fullClockSquare, withoutCross]

/-- CHECK (ONE-LINE; the general counterexample of section 10): for every cross block and every
tangent it does not annihilate, an internal velocity at which the full clock differs from the
zero-cross one. The full clock already differs between co-located stores of different internal
velocities at zero cross block; at zero internal momentum the full clock is the horizontal clock
(`CheckDeriveOverlap.zero_momentum_full_clock`), so `one_clock` carries, on `pathRateH`, to stores
of zero internal momentum (CHECK-DERIVE-OVERLAP V17, V20; Fix 35). -/
theorem cross_changes_full_clock [Fintype D'] (g : BlocksX U D') (x : M31) (u : U) (v : M31)
    (hv : v ᵥ* g.crossMetric x u ≠ 0) :
    ∃ w : D' → ℝ, fullClockSquare g x u v w ≠ fullClockSquare (withoutCross g) x u v w := by
  refine ⟨v ᵥ* g.crossMetric x u, ?_⟩
  intro h
  have hd := fullClock_cross_difference g x u v (v ᵥ* g.crossMetric x u)
  rw [h, sub_self, Matrix.dotProduct_mulVec] at hd
  have h0 : (v ᵥ* g.crossMetric x u) ⬝ᵥ (v ᵥ* g.crossMetric x u) = 0 := by linarith
  exact hv (dotProduct_self_eq_zero.mp h0)

end

end DeriveOverlap

/-!
## The checker's six statements (CHECK-DERIVE-OVERLAP), carried in unchanged

From `check_overlap/CheckOverlapExtra.lean` (SHA-256
`2d4262f20d2b339085c4d99c741d40d25e757c88a3752767c8fcdb4edb46d2a3`), statements and proofs as the
checker wrote them. Each is over every finite index of directions, every external block, every cross
block and every invertible internal block; no number stands for a class. Cited in the corrected
derivation at Fix 1 (`reversal_isometry_iff`), Fix 5, 6, 35, 38 (`zero_momentum_full_clock`, with
`zero_momentum_is_zero_momentum`), Fix 5, 6, 10, 36 (`inverse_external_block`), Fix 11, 36
(`inverse_cross_block`), Fix 10 (`inverse_internal_block`).
-/

namespace CheckDeriveOverlap

open Matrix

variable {m n : Type*} [Fintype m] [Fintype n] [DecidableEq m] [DecidableEq n]

/-- The internal velocity at which the internal momentum Xᵀ v + g_I w is zero. -/
noncomputable def zeroMomentumVelocity (X : Matrix m n ℝ) (gI : Matrix n n ℝ) [Invertible gI]
    (v : m → ℝ) : n → ℝ :=
  -(⅟gI *ᵥ (Xᵀ *ᵥ v))

theorem zero_momentum_is_zero_momentum (X : Matrix m n ℝ) (gI : Matrix n n ℝ) [Invertible gI]
    (v : m → ℝ) : Xᵀ *ᵥ v + gI *ᵥ zeroMomentumVelocity X gI v = 0 := by
  unfold zeroMomentumVelocity
  rw [Matrix.mulVec_neg, Matrix.mulVec_mulVec, mul_invOf_self, Matrix.one_mulVec, add_neg_cancel]

/-- The full clock square of a store with external tangent `v` and internal velocity
`zeroMomentumVelocity` is the horizontal clock square, for every cross block. -/
theorem zero_momentum_full_clock (gE : Matrix m m ℝ) (X : Matrix m n ℝ) (gI : Matrix n n ℝ)
    [Invertible gI] (v : m → ℝ) :
    v ⬝ᵥ (gE *ᵥ v) + 2 * (v ⬝ᵥ (X *ᵥ zeroMomentumVelocity X gI v)) +
        zeroMomentumVelocity X gI v ⬝ᵥ (gI *ᵥ zeroMomentumVelocity X gI v) =
      v ⬝ᵥ ((gE - X * ⅟gI * Xᵀ) *ᵥ v) := by
  unfold zeroMomentumVelocity
  have hX : ∀ z : n → ℝ, v ⬝ᵥ (X *ᵥ z) = (Xᵀ *ᵥ v) ⬝ᵥ z := fun z => by
    rw [Matrix.dotProduct_mulVec, ← Matrix.mulVec_transpose]
  have h2 : v ⬝ᵥ (X *ᵥ (-(⅟gI *ᵥ (Xᵀ *ᵥ v)))) = -((Xᵀ *ᵥ v) ⬝ᵥ (⅟gI *ᵥ (Xᵀ *ᵥ v))) := by
    rw [hX, dotProduct_neg]
  have h3 : ∀ y : n → ℝ, (-(⅟gI *ᵥ y)) ⬝ᵥ (gI *ᵥ (-(⅟gI *ᵥ y))) = y ⬝ᵥ (⅟gI *ᵥ y) :=
    fun y => by
      rw [Matrix.mulVec_neg, neg_dotProduct, dotProduct_neg, neg_neg, Matrix.mulVec_mulVec,
        mul_invOf_self, Matrix.one_mulVec, dotProduct_comm]
  have hM : (X * ⅟gI * Xᵀ) *ᵥ v = X *ᵥ (⅟gI *ᵥ (Xᵀ *ᵥ v)) := by
    rw [Matrix.mulVec_mulVec, Matrix.mulVec_mulVec, Matrix.mul_assoc]
  have h4 : v ⬝ᵥ ((gE - X * ⅟gI * Xᵀ) *ᵥ v) =
      v ⬝ᵥ (gE *ᵥ v) - (Xᵀ *ᵥ v) ⬝ᵥ (⅟gI *ᵥ (Xᵀ *ᵥ v)) := by
    rw [Matrix.sub_mulVec, dotProduct_sub, hM, hX]
  rw [h2, h3, h4]
  ring

/-- The external block of the inverse joint metric is the inverse of the horizontal metric. -/
theorem inverse_external_block (gE : Matrix m m ℝ) (X : Matrix m n ℝ) (gI : Matrix n n ℝ)
    [Invertible gI] [Invertible (gE - X * ⅟gI * Xᵀ)] [Invertible (fromBlocks gE X Xᵀ gI)] :
    (⅟(fromBlocks gE X Xᵀ gI)).toBlocks₁₁ = ⅟(gE - X * ⅟gI * Xᵀ) := by
  rw [Matrix.invOf_fromBlocks₂₂_eq]
  simp

/-- The cross block of the inverse joint metric is −g_hor⁻¹ X g_I⁻¹. -/
theorem inverse_cross_block (gE : Matrix m m ℝ) (X : Matrix m n ℝ) (gI : Matrix n n ℝ)
    [Invertible gI] [Invertible (gE - X * ⅟gI * Xᵀ)] [Invertible (fromBlocks gE X Xᵀ gI)] :
    (⅟(fromBlocks gE X Xᵀ gI)).toBlocks₁₂ = -(⅟(gE - X * ⅟gI * Xᵀ) * X * ⅟gI) := by
  rw [Matrix.invOf_fromBlocks₂₂_eq]
  simp

/-- The internal block of the inverse joint metric is g_I⁻¹ plus g_I⁻¹ Xᵀ g_hor⁻¹ X g_I⁻¹: a cross
block also changes the part of the energy that is even in the internal momenta. -/
theorem inverse_internal_block (gE : Matrix m m ℝ) (X : Matrix m n ℝ) (gI : Matrix n n ℝ)
    [Invertible gI] [Invertible (gE - X * ⅟gI * Xᵀ)] [Invertible (fromBlocks gE X Xᵀ gI)] :
    (⅟(fromBlocks gE X Xᵀ gI)).toBlocks₂₂ =
      ⅟gI + ⅟gI * Xᵀ * ⅟(gE - X * ⅟gI * Xᵀ) * X * ⅟gI := by
  rw [Matrix.invOf_fromBlocks₂₂_eq]
  simp

/-- A reversal that is the identity on the external directions and `M` on the internal ones keeps
the joint form with cross block `X` exactly when `X * M = X`, whenever `M` keeps the internal
block and `M * M = 1`. -/
theorem reversal_isometry_iff (gE : Matrix m m ℝ) (X : Matrix m n ℝ) (gI : Matrix n n ℝ)
    (M : Matrix n n ℝ) (hM : M * M = 1) (hI : Mᵀ * gI * M = gI) :
    (fromBlocks 1 0 0 M)ᵀ * fromBlocks gE X Xᵀ gI * fromBlocks 1 0 0 M = fromBlocks gE X Xᵀ gI ↔
      X * M = X := by
  rw [Matrix.fromBlocks_transpose, Matrix.fromBlocks_multiply, Matrix.fromBlocks_multiply]
  simp only [Matrix.transpose_one, Matrix.transpose_zero, Matrix.one_mul, Matrix.zero_mul,
    add_zero, zero_add, Matrix.mul_one, Matrix.mul_zero, hI]
  constructor
  · intro h
    have h12 := congrArg Matrix.toBlocks₁₂ h
    simpa using h12
  · intro h
    have hT : Mᵀ * Xᵀ = Xᵀ := by rw [← Matrix.transpose_mul, h]
    rw [h, hT]

end CheckDeriveOverlap

#print axioms DeriveOverlap.density_add_left
#print axioms DeriveOverlap.density_add_right
#print axioms DeriveOverlap.f1Data_density
#print axioms DeriveOverlap.jointForm_zero_cross
#print axioms DeriveOverlap.odd_part_eq_polar
#print axioms DeriveOverlap.invariant_iff_no_cross
#print axioms DeriveOverlap.joint_det
#print axioms DeriveOverlap.horizontal_even
#print axioms DeriveOverlap.joint_det_even
#print axioms DeriveOverlap.horizontal_ofBlocks
#print axioms DeriveOverlap.pathRateH_ofBlocks
#print axioms DeriveOverlap.fullClock_cross_difference
#print axioms DeriveOverlap.cross_changes_full_clock
#print axioms CheckDeriveOverlap.zero_momentum_is_zero_momentum
#print axioms CheckDeriveOverlap.zero_momentum_full_clock
#print axioms CheckDeriveOverlap.inverse_external_block
#print axioms CheckDeriveOverlap.inverse_cross_block
#print axioms CheckDeriveOverlap.inverse_internal_block
#print axioms CheckDeriveOverlap.reversal_isometry_iff
