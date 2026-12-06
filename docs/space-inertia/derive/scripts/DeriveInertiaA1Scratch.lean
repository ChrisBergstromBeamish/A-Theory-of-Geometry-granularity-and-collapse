import Mathlib
import Proofs.General.Motion

/-!
# DERIVE-INERTIA-A1, scratch (no build; `lake -d LEAN\gemini env lean` only)

Tests of the steps of
`...\GR-Dec 3\theory_repo\docs\space-inertia\derive\DERIVE-INERTIA-A1.md`. Nothing here is frozen
and nothing is a Lean writer's file. Every statement is general: every real inner-product space `E`
of rods (the rods of the observer on a platform at a whole's place, read as an inner product: the
rulers `h` of that place are one such inner product, for every positive-definite `h`; any number of
distance coordinates; every direction), every `C > 0`, every clock rate `f > 0` at that place, every
velocity of the whole below `C` relative to that observer, every family of wholes indexed by any type,
every real rest energy of any sign.
-/

set_option linter.unusedVariables false

open scoped InnerProductSpace RealInnerProductSpace
open Proofs.General.Motion Proofs.KnownFalse.HiddenStaticConstant Proofs.SR.FromConservation

namespace DeriveInertiaA1

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- GEO-I-3's clock at rate `f`, as GEO-I-3 writes it: `k = √(f² − h(V, V)/C²)`, with `h(V, V)` the
square of `V` on the rods of the observer on the platform (here `‖V‖²`). A definition of the
expression only. -/
noncomputable def geoClock (C f : ℝ) (V : E) : ℝ := Real.sqrt (f ^ 2 - ‖V‖ ^ 2 / C ^ 2)

/-- The centre's clock against the platform's clock, `q(u) = √(1 − ‖u‖²/C²)` (the C3 derivation's
`cq`; SA-5, SR-L8). A definition. -/
noncomputable def cq (C : ℝ) (u : E) : ℝ := Real.sqrt (1 - ‖u‖ ^ 2 / C ^ 2)

/-- Step S1. The speed the observer on the platform reads, on its rods per its clock: a step `dx =
V dt` of A's time `dt` takes `f dt` on the platform's clock, so `u = f⁻¹ V`, `‖u‖ = ‖V‖/f`. -/
theorem speed_read {f : ℝ} (hf : 0 < f) (V : E) : ‖f⁻¹ • V‖ = ‖V‖ / f := by
  rw [norm_smul, Real.norm_eq_abs, abs_inv, abs_of_pos hf, inv_mul_eq_div]

/-- Step S1′. Below `C` for the platform exactly when `h(V, V) < C² f²`. -/
theorem below_C_iff {C f : ℝ} (hC : 0 < C) (hf : 0 < f) (V : E) :
    ‖f⁻¹ • V‖ ^ 2 < C ^ 2 ↔ ‖V‖ ^ 2 < C ^ 2 * f ^ 2 := by
  rw [speed_read hf, div_pow, div_lt_iff₀ (by positivity)]

/-- Step T-2. GEO-I-3's clock is `f` times the centre's clock at the velocity the platform reads, at
every velocity (no bound needed for the identity of the expressions). -/
theorem geoClock_eq {C f : ℝ} (hC : 0 < C) (hf : 0 < f) (X : E) :
    geoClock C f X = f * cq C (f⁻¹ • X) := by
  unfold geoClock cq
  rw [speed_read hf]
  have hf0 : f ≠ 0 := hf.ne'
  have hC0 : C ≠ 0 := hC.ne'
  have e : f ^ 2 - ‖X‖ ^ 2 / C ^ 2 = f ^ 2 * (1 - (‖X‖ / f) ^ 2 / C ^ 2) := by
    field_simp
  rw [e, Real.sqrt_mul (sq_nonneg f), Real.sqrt_sq hf.le]

/-- Step S2, **the substitution.** M-4's clock rate of the moving observer, `f / γ(u)`, at
`u = f⁻¹ V`, is GEO-I-3's `k`. Past C both sides are 0 by Lean's conventions; the identity carries
no reading there (CHECK-DERIVE-INERTIA-A1, CI-13; `CheckInertiaA1.substitution_beyond_C`). -/
theorem clock_substitution {C f : ℝ} (hC : 0 < C) (hf : 0 < f) (V : E) :
    f / energyFactor C (f⁻¹ • V) = geoClock C f V := by
  rw [geoClock_eq hC hf]
  unfold energyFactor gam cq
  rw [div_div_eq_mul_div, div_one]
  rw [show (1 : ℝ) - 1 / C ^ 2 * ‖f⁻¹ • V‖ ^ 2 = 1 - ‖f⁻¹ • V‖ ^ 2 / C ^ 2 by ring]

/-- **A1-S. GEO-I-3's clock at rate `f` is `moving_observer_reads`' clock, by substitution.**
For every setting `S`, every real inner-product space `E` of the platform's rods, every clock rate
`fx > 0` of the observer on the platform at the whole's place with its amount `fx · mx = 𝓜`
(axiom A3, item 3), and every velocity `V` of the whole in A's time on those rods with
`h(V, V) < C² fx²`: at `u = fx⁻¹ V` the hypothesis of M-4 holds, `‖u‖ = ‖V‖/fx`, M-4's clock
`fx/γ(u)` is GEO-I-3's `k`, `0 < k ≤ fx`, `k = fx` exactly when `V = 0`, and the amount the moving
whole's law holds is `γ(u) mx`. -/
theorem centre_clock_is_M4 (S : Setting) (fx mx : ℝ) (hfx : 0 < fx) (hmx : fx * mx = S.M)
    (V : E) (hV : ‖V‖ ^ 2 < S.c ^ 2 * fx ^ 2) :
    ‖fx⁻¹ • V‖ ^ 2 < S.c ^ 2 ∧ ‖fx⁻¹ • V‖ = ‖V‖ / fx ∧
      fx / energyFactor S.c (fx⁻¹ • V) = geoClock S.c fx V ∧
      0 < geoClock S.c fx V ∧ geoClock S.c fx V ≤ fx ∧
      (geoClock S.c fx V = fx ↔ V = 0) ∧
      (∀ mP : ℝ, geoClock S.c fx V * mP = S.M → mP = energyFactor S.c (fx⁻¹ • V) * mx) := by
  have hu : ‖fx⁻¹ • V‖ ^ 2 < S.c ^ 2 := (below_C_iff S.hc hfx V).2 hV
  obtain ⟨-, -, -, hpos, hle, hamt, -, -, -, -, -, hzero, -⟩ :=
    moving_observer_reads S fx mx hfx hmx (fx⁻¹ • V) hu
  have hk := clock_substitution S.hc hfx V
  refine ⟨hu, speed_read hfx V, hk, by rw [← hk]; exact hpos, by rw [← hk]; exact hle, ?_, ?_⟩
  · rw [← hk]
    constructor
    · intro h
      have h0 := hzero.2 h
      exact (smul_eq_zero.1 h0).resolve_left (inv_ne_zero hfx.ne')
    · intro h
      apply hzero.1
      rw [h, smul_zero]
  · intro mP hmP
    rw [← hk] at hmP
    exact (hamt mP hmP).1

/-- **A1-N. N wholes, N places, N clocks.** For every index type `ι` of wholes, each at its own
place with its own rods `Ew w`, its own platform clock rate `f w > 0` and amount `m w`, and its own
velocity `V w` below `C` relative to the platform there: each whole's clock is M-4's at its own
`u w = (f w)⁻¹ V w`, and equals GEO-I-3's `k` for that whole. -/
theorem n_wholes_n_clocks {ι : Type*} {Ew : ι → Type*} [∀ w, NormedAddCommGroup (Ew w)]
    [∀ w, InnerProductSpace ℝ (Ew w)] (S : Setting) (f m : ι → ℝ) (hf : ∀ w, 0 < f w)
    (hm : ∀ w, f w * m w = S.M) (V : ∀ w, Ew w) (hV : ∀ w, ‖V w‖ ^ 2 < S.c ^ 2 * f w ^ 2) :
    ∀ w, ‖(f w)⁻¹ • V w‖ ^ 2 < S.c ^ 2 ∧
      f w / energyFactor S.c ((f w)⁻¹ • V w) = geoClock S.c (f w) (V w) := fun w =>
  ⟨(centre_clock_is_M4 S (f w) (m w) (hf w) (hm w) (V w) (hV w)).1,
    (centre_clock_is_M4 S (f w) (m w) (hf w) (hm w) (V w) (hV w)).2.2.1⟩

/-- **A1-W. The clock is the whole's, not the event's.** Two wholes at one place (one platform
clock rate `f`, one set of rods) have the same clock exactly when the platform reads the same speed
for both. -/
theorem clock_of_each_whole {C f : ℝ} (hC : 0 < C) (hf : 0 < f) (V₁ V₂ : E)
    (h₁ : ‖V₁‖ ^ 2 < C ^ 2 * f ^ 2) (h₂ : ‖V₂‖ ^ 2 < C ^ 2 * f ^ 2) :
    geoClock C f V₁ = geoClock C f V₂ ↔ ‖V₁‖ = ‖V₂‖ := by
  have hC2 : 0 < C ^ 2 := by positivity
  have a₁ : 0 ≤ f ^ 2 - ‖V₁‖ ^ 2 / C ^ 2 := by
    rw [sub_nonneg, div_le_iff₀ hC2]; nlinarith
  have a₂ : 0 ≤ f ^ 2 - ‖V₂‖ ^ 2 / C ^ 2 := by
    rw [sub_nonneg, div_le_iff₀ hC2]; nlinarith
  unfold geoClock
  rw [Real.sqrt_inj a₁ a₂]
  constructor
  · intro h
    have h2 : ‖V₁‖ ^ 2 = ‖V₂‖ ^ 2 := by
      have := h
      field_simp at this
      linarith
    exact (sq_eq_sq₀ (norm_nonneg _) (norm_nonneg _)).1 h2
  · intro h
    rw [h]

/-- A step: GEO-I-3's clock is positive and its square is `f² − ‖V‖²/C²` below `C`. -/
theorem geoClock_pos_sq {C f : ℝ} (hC : 0 < C) {V : E} (hV : ‖V‖ ^ 2 < C ^ 2 * f ^ 2) :
    0 < geoClock C f V ∧ geoClock C f V ^ 2 = f ^ 2 - ‖V‖ ^ 2 / C ^ 2 := by
  have hC2 : 0 < C ^ 2 := by positivity
  have a : 0 < f ^ 2 - ‖V‖ ^ 2 / C ^ 2 := by
    rw [sub_pos, div_lt_iff₀ hC2]; linarith
  exact ⟨Real.sqrt_pos.2 a, Real.sq_sqrt a.le⟩

/-- Step R1. The derivative of GEO-I-3's clock in the whole's velocity, at the place:
`dk(V) = −(1/(C² k)) ⟪V, ·⟫`. -/
theorem geoClock_hasFDerivAt {C f : ℝ} (hC : 0 < C) {V : E} (hV : ‖V‖ ^ 2 < C ^ 2 * f ^ 2) :
    HasFDerivAt (geoClock C f) (-(1 / (C ^ 2 * geoClock C f V)) • innerSL ℝ V) V := by
  obtain ⟨hk, -⟩ := geoClock_pos_sq hC hV
  have hC2 : 0 < C ^ 2 := by positivity
  have hrad : 0 < f ^ 2 - ‖V‖ ^ 2 / C ^ 2 := by
    rw [sub_pos, div_lt_iff₀ hC2]; linarith
  have hg : HasDerivAt (fun r : ℝ => f ^ 2 - r / C ^ 2) (-(1 / C ^ 2)) (‖V‖ ^ 2) := by
    have := ((hasDerivAt_id (‖V‖ ^ 2)).div_const (C ^ 2)).const_sub (f ^ 2)
    convert this using 1; simp
  have hs := hg.sqrt hrad.ne'
  have hn : HasFDerivAt (fun W : E => ‖W‖ ^ 2) (2 • innerSL ℝ V) V :=
    (hasStrictFDerivAt_norm_sq V).hasFDerivAt
  have hc := hs.comp_hasFDerivAt V hn
  have hk0 : geoClock C f V ≠ 0 := hk.ne'
  have hcoef : -(1 / C ^ 2) / (2 * √(f ^ 2 - ‖V‖ ^ 2 / C ^ 2)) * 2 =
      -(1 / (C ^ 2 * geoClock C f V)) := by
    unfold geoClock at hk0 ⊢
    field_simp
  have hder : (-(1 / C ^ 2) / (2 * √(f ^ 2 - ‖V‖ ^ 2 / C ^ 2))) • (2 • innerSL ℝ V) =
      -(1 / (C ^ 2 * geoClock C f V)) • innerSL ℝ V := by
    rw [two_nsmul, ← two_smul ℝ (innerSL ℝ V), smul_smul, hcoef]
  rw [hder] at hc
  exact hc

/-- **A1-R. The readings at rate `f`: GEO.centre's `H_A` and GEO-I-3's `P` are A3.2 applied to SA-5's
pair as the observer on the platform reads it.** For every rest energy `E₀` (any sign), with
`K(X) = E₀ k(X)` (one store on the centre's clock; the action route, VAR IMPORT, γ-STORE UNTRACED),
`u = f⁻¹ V`, `γ = γ(u)`:
(i) `K` has derivative `dK = E₀ dk(V)` at `V`;
(ii) `H_A = K(V) − dK(V) = f · (γ E₀)`: `f` times SR-L12's energy (A3.2 after SA-5);
(iii) `P = −dK = (γ E₀/C²) ⟪u, ·⟫`: SR-L12's and SR-L14's momentum `γ E₀ u/C²` on the platform's
rods, the same linear form for A and for the platform;
(iv) `H_A² = f² (E₀² + C² ‖γ E₀ u/C²‖²)`, for every sign of `E₀`: the square of GEO.centre's
root form. So `H_A = f √(E₀² + C² h^{ij} P_i P_j)`, `f` times SR-L15's root, for `E₀ ≥ 0`, and
`H_A = −f √(E₀² + C² h^{ij} P_i P_j)` for `E₀ < 0` (CHECK-DERIVE-INERTIA-A1, CI-1;
`CheckInertiaA1.root_form_negative`). -/
theorem readings_at_rate_f {C f : ℝ} (hC : 0 < C) (hf : 0 < f) {V : E}
    (hV : ‖V‖ ^ 2 < C ^ 2 * f ^ 2) (E₀ : ℝ) :
    HasFDerivAt (fun X => E₀ * geoClock C f X)
        (E₀ • (-(1 / (C ^ 2 * geoClock C f V)) • innerSL ℝ V)) V ∧
      E₀ * geoClock C f V - (E₀ • (-(1 / (C ^ 2 * geoClock C f V)) • innerSL ℝ V)) V =
        f * (energyFactor C (f⁻¹ • V) * E₀) ∧
      -(E₀ • (-(1 / (C ^ 2 * geoClock C f V)) • innerSL ℝ V)) =
        (energyFactor C (f⁻¹ • V) * E₀ / C ^ 2) • innerSL ℝ (f⁻¹ • V) ∧
      (f * (energyFactor C (f⁻¹ • V) * E₀)) ^ 2 =
        f ^ 2 * (E₀ ^ 2 + C ^ 2 * ‖(energyFactor C (f⁻¹ • V) * E₀ / C ^ 2) • (f⁻¹ • V)‖ ^ 2) := by
  have hC0 : C ≠ 0 := hC.ne'
  have hf0 : f ≠ 0 := hf.ne'
  have hu : ‖f⁻¹ • V‖ ^ 2 < C ^ 2 := (below_C_iff hC hf V).2 hV
  obtain ⟨hk1, hγpos, -, -⟩ := energyFactor_facts hC0 (f⁻¹ • V) hu
  have hγsq0 : energyFactor C (f⁻¹ • V) ^ 2 * (1 - 1 / C ^ 2 * ‖f⁻¹ • V‖ ^ 2) = 1 :=
    gam_sq hk1
  -- the energy factor and its square
  set γ := energyFactor C (f⁻¹ • V) with hγdef
  set k := geoClock C f V with hkdef
  have hγsq : γ ^ 2 * (1 - 1 / C ^ 2 * ‖f⁻¹ • V‖ ^ 2) = 1 := hγsq0
  have hk : k = f / γ := (clock_substitution hC hf V).symm
  have hγ0 : γ ≠ 0 := hγpos.ne'
  obtain ⟨hkpos, hk2⟩ := geoClock_pos_sq hC hV
  have hk0 : k ≠ 0 := hkpos.ne'
  have hg2 : γ ^ 2 = 1 + γ ^ 2 * ‖f⁻¹ • V‖ ^ 2 / C ^ 2 := by linear_combination hγsq
  refine ⟨(geoClock_hasFDerivAt hC hV).const_mul E₀, ?_, ?_, ?_⟩
  · have e1 : (E₀ • (-(1 / (C ^ 2 * k)) • innerSL ℝ V)) V = -(E₀ * ‖V‖ ^ 2 / (C ^ 2 * k)) := by
      simp only [ContinuousLinearMap.smul_apply, innerSL_apply_apply, smul_eq_mul,
        real_inner_self_eq_norm_sq]
      ring
    rw [e1, sub_neg_eq_add]
    calc E₀ * k + E₀ * ‖V‖ ^ 2 / (C ^ 2 * k) = E₀ * (k ^ 2 + ‖V‖ ^ 2 / C ^ 2) / k := by
          field_simp
      _ = E₀ * f ^ 2 / k := by rw [hk2]; ring
      _ = f * (γ * E₀) := by rw [hk]; field_simp
  · ext x
    simp only [ContinuousLinearMap.neg_apply, ContinuousLinearMap.smul_apply, innerSL_apply_apply,
      smul_eq_mul, inner_smul_left, RCLike.conj_to_real]
    rw [hk]
    field_simp
  · have hn2 : ‖(γ * E₀ / C ^ 2) • (f⁻¹ • V)‖ ^ 2 = (γ * E₀ / C ^ 2) ^ 2 * ‖f⁻¹ • V‖ ^ 2 := by
      rw [norm_smul, Real.norm_eq_abs, mul_pow, sq_abs]
    rw [hn2]
    have e2 : C ^ 2 * ((γ * E₀ / C ^ 2) ^ 2 * ‖f⁻¹ • V‖ ^ 2) =
        E₀ ^ 2 * (γ ^ 2 * ‖f⁻¹ • V‖ ^ 2 / C ^ 2) := by
      field_simp
    rw [e2]
    linear_combination (f ^ 2 * E₀ ^ 2) * hg2

/-- **T-1. Every reading of the platform converts to A's units by substitution.** For every real
normed space `F` of velocities, every `f ≠ 0`, every function `K` of the platform's velocity
reading with derivative `D` at `u = f⁻¹ V`: A's function `K_A(X) = f K(f⁻¹ X)` has the same derivative
`D` at `V` (the momentum, a linear form, is the same for A and for the platform), and
`K_A(V) − D(V) = f (K(u) − D(u))` (the energy is `f` times the platform's, A3.2's factor). Every
equivalence of the C3 derivation between readings of the platform at one event therefore holds in
A's units. -/
theorem transport_readings {F : Type*} [NormedAddCommGroup F] [NormedSpace ℝ F] {f : ℝ}
    (hf : f ≠ 0) (K : F → ℝ) (D : F →L[ℝ] ℝ) (V : F) (hK : HasFDerivAt K D (f⁻¹ • V)) :
    HasFDerivAt (fun X => f * K (f⁻¹ • X)) D V ∧
      f * K (f⁻¹ • V) - D V = f * (K (f⁻¹ • V) - D (f⁻¹ • V)) := by
  have hs : HasFDerivAt (fun X : F => f⁻¹ • X) (f⁻¹ • ContinuousLinearMap.id ℝ F) V :=
    (hasFDerivAt_id V).const_smul f⁻¹
  have hc := (hK.comp V hs).const_mul f
  have hD : f • D.comp (f⁻¹ • ContinuousLinearMap.id ℝ F) = D := by
    ext x
    simp [hf]
  refine ⟨?_, ?_⟩
  · rw [hD] at hc
    exact hc
  · have : D V = f * D (f⁻¹ • V) := by
      rw [map_smul, smul_eq_mul, ← mul_assoc, mul_inv_cancel₀ hf, one_mul]
    rw [this]
    ring

/-- T-1 for N clocks: the clock functions convert one by one, `k_i^A(X) = f k_i(f⁻¹ X)`, and the one
function `K_A = Σ eᵢ k_i^A` of the C3 derivation is `f K(f⁻¹ ·)`. -/
theorem transport_one_function {ι : Type*} [Fintype ι] {F : Type*} [NormedAddCommGroup F]
    [NormedSpace ℝ F] (f : ℝ) (e : ι → ℝ) (k : ι → F → ℝ) (X : F) :
    ∑ i, e i * (f * k i (f⁻¹ • X)) = f * ∑ i, e i * k i (f⁻¹ • X) := by
  rw [Finset.mul_sum]
  exact Finset.sum_congr rfl fun i _ => by ring

end DeriveInertiaA1

#print axioms DeriveInertiaA1.centre_clock_is_M4
#print axioms DeriveInertiaA1.n_wholes_n_clocks
#print axioms DeriveInertiaA1.clock_of_each_whole
#print axioms DeriveInertiaA1.geoClock_eq
#print axioms DeriveInertiaA1.geoClock_hasFDerivAt
#print axioms DeriveInertiaA1.readings_at_rate_f
#print axioms DeriveInertiaA1.transport_readings
#print axioms DeriveInertiaA1.transport_one_function
