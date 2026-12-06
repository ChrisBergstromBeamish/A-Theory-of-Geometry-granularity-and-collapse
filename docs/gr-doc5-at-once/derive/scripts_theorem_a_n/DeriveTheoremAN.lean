import Mathlib

/-!
# DERIVE-THEOREM-A-N (scratch): Theorem A at N clock rates

Scratch file of the derivation `docs\gr-doc5-at-once\derive\DERIVE-THEOREM-A-N.md` (item a3 of
`gr-doc5-at-once`, O2; DERIVE-T NU-5). Mathlib only. Compiled with `lake env lean` run from
`LEAN\patterns_codex2`. No `sorry`, no axiom declaration. Not a library file: the
freeze (T3) decides the name and the file.

`mismatchPower`, `mismatchPower_add` and `mismatchPower_supported` are copied word for word from
`Proofs.General.AtOnce` (`LEAN\gemini\Proofs\General\AtOnce.lean`, lines 375, 393,
419), so that the statements below are about the same object without importing the gemini root.

## The class

Every number `n` of parts, every real inner-product space `E` of places, every set `K` of the parts
of a body `k`, every type `Ω` of outcomes of `k`'s change (two outcomes may have the same velocity
differences), every list of what acts, every derivative `𝒰'` of the potential-energy entry, every
real number `X` (the clock term of the history `H` just after the change's moment) and every value
`X' o` (the clock term of the history `H'` with outcome `o`). The clock term is the sum over the
parts of what each part's entry gains, in one observer's units, beyond the work of what acts on it
(DT-8 (iii) of DERIVE-T: `X_a = γ_a μ_a C² ∂_T f(T, x_a)` in M-2's form); the statements below hold
for every such term, of any form. No number of bodies, no clock, no place is named.
-/

namespace DeriveTheoremAN

open scoped BigOperators

section General

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- Copied word for word from `Proofs.General.AtOnce.mismatchPower` (DEFINITION there). -/
def mismatchPower {n : ℕ} (F : Fin n → E) (𝒰' : (Fin n → E) →L[ℝ] ℝ) (v : Fin n → E) : ℝ :=
  ∑ a, (inner ℝ (F a) (v a) + 𝒰' (Pi.single a (v a)))

/-- Copied from `Proofs.General.AtOnce.mismatchPower_add` (mathematics). -/
theorem mismatchPower_add {n : ℕ} (F : Fin n → E) (𝒰' : (Fin n → E) →L[ℝ] ℝ)
    (v z : Fin n → E) :
    mismatchPower F 𝒰' (v + z) = mismatchPower F 𝒰' v + mismatchPower F 𝒰' z := by
  simp only [mismatchPower, Pi.add_apply, inner_add_right, Pi.single_add, map_add,
    ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun a _ => ?_
  ring

/-- Copied from `Proofs.General.AtOnce.mismatchPower_supported` (mathematics). -/
theorem mismatchPower_supported {n : ℕ} (F : Fin n → E) (𝒰' : (Fin n → E) →L[ℝ] ℝ)
    (K : Finset (Fin n)) (z : Fin n → E) (hz : ∀ a ∉ K, z a = 0) :
    mismatchPower F 𝒰' z = ∑ a ∈ K, (inner ℝ (F a) (z a) + 𝒰' (Pi.single a (z a))) := by
  unfold mismatchPower
  symm
  apply Finset.sum_subset (Finset.subset_univ K)
  intro a _ ha
  simp [hz a ha]

/-- The power of the mismatch on the parts of `K`, as a linear map of the velocity list. A
definition (mathematics). -/
def mismatchOnL {n : ℕ} (K : Finset (Fin n)) (F : Fin n → E) (𝒰' : (Fin n → E) →L[ℝ] ℝ) :
    (Fin n → E) →ₗ[ℝ] ℝ where
  toFun y := ∑ a ∈ K, (inner ℝ (F a) (y a) + 𝒰' (Pi.single a (y a)))
  map_add' y y' := by
    simp only [Pi.add_apply, inner_add_right, Pi.single_add, map_add, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun a _ => ?_
    ring
  map_smul' c y := by
    simp only [Pi.smul_apply, inner_smul_right, Pi.single_smul', map_smul, smul_eq_mul,
      RingHom.id_apply, Finset.mul_sum]
    refine Finset.sum_congr rfl fun a _ => ?_
    ring

theorem mismatchOnL_apply {n : ℕ} (K : Finset (Fin n)) (F : Fin n → E)
    (𝒰' : (Fin n → E) →L[ℝ] ℝ) (y : Fin n → E) :
    mismatchOnL K F 𝒰' y = ∑ a ∈ K, (inner ℝ (F a) (y a) + 𝒰' (Pi.single a (y a))) := rfl

/-- A step: on a single entry of a part of `K`, the mismatch on `K` is that part's term. -/
theorem mismatchOnL_single {n : ℕ} (K : Finset (Fin n)) (F : Fin n → E)
    (𝒰' : (Fin n → E) →L[ℝ] ℝ) (a : Fin n) (ha : a ∈ K) (u : E) :
    mismatchOnL K F 𝒰' (Pi.single a u) = inner ℝ (F a) u + 𝒰' (Pi.single a u) := by
  rw [mismatchOnL_apply, Finset.sum_eq_single a]
  · simp
  · intro b _ hba
    simp [hba]
  · intro h
    exact absurd ha h

/-- **TA-1. Theorem A at N clock rates: what the conservation of the amount of energy gives just
after a change, with the clock term `X(H) − X(H′)`.**

The setting is `at_once_from_energy`'s (a history `H`, its extension `H′ o` by a change of body
`k` with outcome `o` at the moment `T`; just after `T` the places are those of `T`), with every
entry in one observer's units, so that the rate of the amount of energy just after `T` is
`mismatchPower + X` in `H` and `mismatchPower + X' o` in `H′ o` (DT-8 (iii)).

For every `n`, `E`, `K`, every type `Ω` of outcomes with velocity differences `z o` on `K`, every
`F`, `F'`, `v`, `𝒰'`, `X`, `X'`:
* (i) the identity: `Σ_{a∈K} ŵ_a · z_a(o) = X − X'(o)` for every outcome;
* (ii) the linearity condition: some linear map `ℓ` of the velocity list has `ℓ(v) = −X` and
  `ℓ(z o) = X − X' o` at every outcome (the mismatch over every part); so for every finite set of
  outcomes and reals `c₀`, `c` with `c₀ v + Σ c_o z_o = 0`, `−c₀ X + Σ c_o (X − X' o) = 0`
  (with `c₀ = 0`: the values `X − X' o` meet every linear relation among the outcomes);
* (iii) the exact class: the power of the mismatch on `K` vanishes on the span of the outcomes
  (`at_once_from_energy`'s first conjunct) exactly when `X' o = X` at every outcome;
* (iv) with outcomes that span every list on `K`: what acts on each part `a` of `K` is fixed,
  `⟪F_a, u⟫ + 𝒰'(Pi.single a u) = ℓ(Pi.single a u)` for every linear `ℓ` that agrees with `X − X'`
  on the outcomes; and `F_a = −∇_a𝒰` on `K` (Corollary A1's form) exactly when `X' o = X` at every
  outcome.

Hypotheses and labels: `hvel` (the change is a change of `k`'s parts: D7 with COL); `hsame` (V0,
UNTRACED); `hE` (A3.1, DEFINITION, with H1, H2, H5, HYPOTHESES, read at N clock rates: the rate is
`mismatchPower + X`, DT-8 (iii)). Class: GENERAL. `at_once_from_energy`'s first conjunct is the
instance `X' o = X` (the `example` below). -/
theorem at_once_at_N_clock_rates {n : ℕ} {Ω : Type*} (K : Finset (Fin n)) (F : Fin n → E)
    (F' : Ω → Fin n → E) (v : Fin n → E) (𝒰' : (Fin n → E) →L[ℝ] ℝ)
    (z : Ω → Fin n → E) (X : ℝ) (X' : Ω → ℝ)
    (hvel : ∀ o, ∀ a ∉ K, z o a = 0)
    (hsame : ∀ o, F' o = F)
    (hE : mismatchPower F 𝒰' v + X = 0 ∧
      ∀ o, mismatchPower (F' o) 𝒰' (v + z o) + X' o = 0) :
    (∀ o, ∑ a ∈ K, (inner ℝ (F a) (z o a) + 𝒰' (Pi.single a (z o a))) = X - X' o) ∧
    ((∃ ℓ : (Fin n → E) →ₗ[ℝ] ℝ, ℓ v = -X ∧ ∀ o, ℓ (z o) = X - X' o) ∧
      ∀ (s : Finset Ω) (c₀ : ℝ) (c : Ω → ℝ), c₀ • v + ∑ o ∈ s, c o • z o = 0 →
        c₀ * (-X) + ∑ o ∈ s, c o * (X - X' o) = 0) ∧
    ((∀ y ∈ Submodule.span ℝ (Set.range z),
        ∑ a ∈ K, (inner ℝ (F a) (y a) + 𝒰' (Pi.single a (y a))) = 0) ↔ ∀ o, X' o = X) ∧
    ((∀ y : Fin n → E, (∀ a ∉ K, y a = 0) → y ∈ Submodule.span ℝ (Set.range z)) →
      (∀ ℓ : (Fin n → E) →ₗ[ℝ] ℝ, (∀ o, ℓ (z o) = X - X' o) →
        ∀ a ∈ K, ∀ u : E, inner ℝ (F a) u + 𝒰' (Pi.single a u) = ℓ (Pi.single a u)) ∧
      ((∀ a ∈ K, ∀ u : E, inner ℝ (F a) u = -𝒰' (Pi.single a u)) ↔ ∀ o, X' o = X)) := by
  -- (i) the identity
  have hid : ∀ o, ∑ a ∈ K, (inner ℝ (F a) (z o a) + 𝒰' (Pi.single a (z o a))) = X - X' o := by
    intro o
    have h1 := hE.2 o
    rw [hsame o, mismatchPower_add, mismatchPower_supported F 𝒰' K (z o) (hvel o)] at h1
    have h0 := hE.1
    linarith
  have hL : ∀ o, mismatchOnL K F 𝒰' (z o) = X - X' o := fun o => by
    rw [mismatchOnL_apply]; exact hid o
  -- (ii) the linearity condition: the mismatch over every part is the linear map
  have hAll_v : mismatchOnL Finset.univ F 𝒰' v = -X := by
    have h0 := hE.1
    have : mismatchOnL Finset.univ F 𝒰' v = mismatchPower F 𝒰' v := rfl
    linarith
  have hAll_z : ∀ o, mismatchOnL Finset.univ F 𝒰' (z o) = X - X' o := by
    intro o
    have : mismatchOnL Finset.univ F 𝒰' (z o) = mismatchPower F 𝒰' (z o) := rfl
    rw [this, mismatchPower_supported F 𝒰' K (z o) (hvel o)]
    exact hid o
  have hlin : ∀ (s : Finset Ω) (c₀ : ℝ) (c : Ω → ℝ), c₀ • v + ∑ o ∈ s, c o • z o = 0 →
      c₀ * (-X) + ∑ o ∈ s, c o * (X - X' o) = 0 := by
    intro s c₀ c hs
    have h := congrArg (mismatchOnL Finset.univ F 𝒰') hs
    rw [map_add, map_sum, map_zero, map_smul, hAll_v] at h
    simp only [map_smul, smul_eq_mul, hAll_z] at h
    exact h
  -- a linear map that vanishes at every outcome vanishes on their span
  have hspan0 : ∀ (ℓ : (Fin n → E) →ₗ[ℝ] ℝ), (∀ o, ℓ (z o) = 0) →
      ∀ y ∈ Submodule.span ℝ (Set.range z), ℓ y = 0 := by
    intro ℓ hℓ y hy
    have hle : Submodule.span ℝ (Set.range z) ≤ LinearMap.ker ℓ := by
      rw [Submodule.span_le]
      rintro _ ⟨o, rfl⟩
      exact hℓ o
    exact hle hy
  -- (iii) the exact class
  have hclass : (∀ y ∈ Submodule.span ℝ (Set.range z),
        ∑ a ∈ K, (inner ℝ (F a) (y a) + 𝒰' (Pi.single a (y a))) = 0) ↔ ∀ o, X' o = X := by
    constructor
    · intro h o
      have := h (z o) (Submodule.subset_span ⟨o, rfl⟩)
      rw [hid o] at this
      linarith
    · intro h y hy
      have h0 : ∀ o, mismatchOnL K F 𝒰' (z o) = 0 := fun o => by rw [hL o, h o, sub_self]
      have := hspan0 _ h0 y hy
      rw [mismatchOnL_apply] at this
      exact this
  refine ⟨hid, ⟨⟨mismatchOnL Finset.univ F 𝒰', hAll_v, hAll_z⟩, hlin⟩, hclass, fun hspan => ?_⟩
  -- (iv) the full span
  have hfix : ∀ ℓ : (Fin n → E) →ₗ[ℝ] ℝ, (∀ o, ℓ (z o) = X - X' o) →
      ∀ a ∈ K, ∀ u : E, inner ℝ (F a) u + 𝒰' (Pi.single a u) = ℓ (Pi.single a u) := by
    intro ℓ hℓ a ha u
    have hsingle : (Pi.single a u : Fin n → E) ∈ Submodule.span ℝ (Set.range z) := by
      apply hspan
      intro b hb
      have hba : b ≠ a := fun h => hb (h ▸ ha)
      simp [hba]
    have hdiff : ∀ o, (ℓ - mismatchOnL K F 𝒰') (z o) = 0 := by
      intro o
      rw [LinearMap.sub_apply, hℓ o, hL o, sub_self]
    have := hspan0 _ hdiff _ hsingle
    rw [LinearMap.sub_apply, mismatchOnL_single K F 𝒰' a ha u] at this
    linarith
  refine ⟨hfix, ?_⟩
  constructor
  · intro h o
    have h0 : mismatchOnL K F 𝒰' (z o) = 0 := by
      rw [mismatchOnL_apply]
      refine Finset.sum_eq_zero fun a ha => ?_
      rw [h a ha (z o a)]
      ring
    rw [hL o] at h0
    linarith
  · intro h a ha u
    have h0 : ∀ o, mismatchOnL K F 𝒰' (z o) = 0 := fun o => by rw [hL o, h o, sub_self]
    have hsingle : (Pi.single a u : Fin n → E) ∈ Submodule.span ℝ (Set.range z) := by
      apply hspan
      intro b hb
      have hba : b ≠ a := fun h => hb (h ▸ ha)
      simp [hba]
    have := hspan0 _ h0 _ hsingle
    rw [mismatchOnL_single K F 𝒰' a ha u] at this
    linarith

/-- **The instance: `at_once_from_energy`'s first conjunct** (Document 5's Theorem A, written for
one clock rate) is TA-1 (iii) with the outcomes `Z` as the type `Ω` (the subtype), `X = 0` and
`X' o = 0`. Its hypotheses are word for word those of `at_once_from_energy` (`hvel`, `hsame`, `hE`).
-/
example {n : ℕ} (K : Finset (Fin n)) (F : Fin n → E)
    (F' : (Fin n → E) → Fin n → E) (v : Fin n → E) (𝒰' : (Fin n → E) →L[ℝ] ℝ)
    (Z : Set (Fin n → E))
    (hvel : ∀ z ∈ Z, ∀ a ∉ K, z a = 0)
    (hsame : ∀ z ∈ Z, F' z = F)
    (hE : mismatchPower F 𝒰' v = 0 ∧ ∀ z ∈ Z, mismatchPower (F' z) 𝒰' (v + z) = 0) :
    ∀ z ∈ Submodule.span ℝ Z,
      ∑ a ∈ K, (inner ℝ (F a) (z a) + 𝒰' (Pi.single a (z a))) = 0 := by
  have h := at_once_at_N_clock_rates (Ω := Z) K F (fun o => F' o.1) v 𝒰' (fun o => o.1) 0
    (fun _ => 0) (fun o => hvel o.1 o.2) (fun o => hsame o.1 o.2)
    ⟨by rw [hE.1, add_zero], fun o => by rw [hE.2 o.1 o.2, add_zero]⟩
  have hr : Set.range (fun o : Z => o.1) = Z := Subtype.range_coe
  intro y hy
  rw [← hr] at hy
  exact (h.2.2.1.2 (fun _ => rfl)) y hy

/-- **TA-3 and TA-4. The clock term under the at-once reading of the clocks, and the kinematic
piece.**

The at-once reading of the clocks (the form of Corollary A3): the rate in the moment of the clock
rate at each part's place just after `T` is a linear map `Λ_c` of the velocity list (the derivative
of the clock rate at that place in the places of the arrangement at `T`). In M-2's form part `c`'s
clock term is `m_c Λ_c(v)`, `m_c` the amount the observer on the platform at its place reads for
it (`γ_c μ_c C²`); `m' o` the amounts after the outcome `o` (equal to `m` off `K`).

For every `n`, `E`, `K`, `Ω`, every family `Λ` of continuous linear maps and every amounts:
* (a) the clock term is absorbed: for every list `G` of what acts, every velocity list `w` and every
  amounts `mt`, `mismatchPower G 𝒰' w + Σ_c mt_c Λ_c(w) = mismatchPower G (𝒰' + Σ_c mt_c • Λ_c) w`;
* (b) the law that is at once in that form (`⟪G_a, u⟫ = −(𝒰' + Σ_c mt_c • Λ_c)(Pi.single a u)` for
  every part and every direction) keeps the rate zero at every velocity list, with no condition;
* (c) with V0 and A3.1 at N clock rates in `H` and every `H′ o`: Theorem A in its N-clock form,
  `Σ_{a∈K} (⟪F_a, z_a⟫ + (𝒰' + Ψ_m)(Pi.single a z_a)) = −S1(o)`, with the kinematic residual
  `S1(o) = Σ_{c∈K} (m'_c(o) − m_c) Λ_c(v + z o)`; obtained from TA-1 (i) (an instance);
* (d) the kinematic piece and the jump: for every finite set `K`, every `f`, `δm`, `θ` with
  `Σ_{c∈K} f_c δm_c = 0`: `Σ_{c∈K} f_c δm_c θ_c = Σ_{c∈K} f_c δm_c (θ_c − r)` for every `r`, and
  it is zero wherever `θ_c = r` at every part of `K` with `δm_c ≠ 0`.

Labels: `Λ` linear in the velocity list is the at-once reading of the clocks (Corollary A3's form,
a reading, not a premise of TA-1); `m` in M-2's form (the moving work step, UNTRACED for an
arrangement that changes in time); the rest as TA-1. Class: GENERAL. -/
theorem clock_term_absorbed {n : ℕ} {Ω : Type*} (K : Finset (Fin n)) (F : Fin n → E)
    (F' : Ω → Fin n → E) (v : Fin n → E) (𝒰' : (Fin n → E) →L[ℝ] ℝ)
    (Λ : Fin n → (Fin n → E) →L[ℝ] ℝ) (m : Fin n → ℝ) (m' : Ω → Fin n → ℝ)
    (z : Ω → Fin n → E) :
    (∀ (G w : Fin n → E) (mt : Fin n → ℝ),
      mismatchPower G 𝒰' w + ∑ c, mt c * Λ c w =
        mismatchPower G (𝒰' + ∑ c, mt c • Λ c) w) ∧
    (∀ (G w : Fin n → E) (mt : Fin n → ℝ),
      (∀ a u, inner ℝ (G a) u = -((𝒰' + ∑ c, mt c • Λ c) (Pi.single a u))) →
        mismatchPower G 𝒰' w + ∑ c, mt c * Λ c w = 0) ∧
    ((∀ o, ∀ a ∉ K, z o a = 0) → (∀ o, ∀ c ∉ K, m' o c = m c) → (∀ o, F' o = F) →
      (mismatchPower F 𝒰' v + ∑ c, m c * Λ c v = 0 ∧
        ∀ o, mismatchPower (F' o) 𝒰' (v + z o) + ∑ c, m' o c * Λ c (v + z o) = 0) →
      ∀ o, ∑ a ∈ K, (inner ℝ (F a) (z o a) + (𝒰' + ∑ c, m c • Λ c) (Pi.single a (z o a))) =
        -∑ c ∈ K, (m' o c - m c) * Λ c (v + z o)) ∧
    (∀ (f δm θ : Fin n → ℝ) (r : ℝ), ∑ c ∈ K, f c * δm c = 0 →
      ∑ c ∈ K, f c * δm c * θ c = ∑ c ∈ K, f c * δm c * (θ c - r) ∧
      ((∀ c ∈ K, δm c ≠ 0 → θ c = r) → ∑ c ∈ K, f c * δm c * θ c = 0)) := by
  -- (a) the absorption identity
  have habs : ∀ (G w : Fin n → E) (mt : Fin n → ℝ),
      mismatchPower G 𝒰' w + ∑ c, mt c * Λ c w =
        mismatchPower G (𝒰' + ∑ c, mt c • Λ c) w := by
    intro G w mt
    have hΨ : ∑ c, mt c * Λ c w = ∑ a, (∑ c, mt c • Λ c) (Pi.single a (w a)) := by
      rw [← map_sum, Finset.univ_sum_single w]
      simp [smul_eq_mul]
    unfold mismatchPower
    rw [hΨ, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun a _ => ?_
    simp only [FunLike.coe_add, Pi.add_apply]
    ring
  refine ⟨habs, ?_, ?_, ?_⟩
  -- (b) the N-clock at-once law keeps the rate zero
  · intro G w mt hG
    rw [habs G w mt]
    unfold mismatchPower
    refine Finset.sum_eq_zero fun a _ => ?_
    rw [hG a (w a)]
    ring
  -- (c) Theorem A in its N-clock form, an instance of TA-1 (i)
  · intro hvel hm hsame hE o
    set Ψ : (Fin n → E) →L[ℝ] ℝ := ∑ c, m c • Λ c with hΨdef
    have hS : ∀ o, ∑ c, m' o c * Λ c (v + z o) - ∑ c, m c * Λ c (v + z o) =
        ∑ c ∈ K, (m' o c - m c) * Λ c (v + z o) := by
      intro o
      rw [← Finset.sum_sub_distrib]
      have h1 : ∀ c, m' o c * Λ c (v + z o) - m c * Λ c (v + z o) =
          (m' o c - m c) * Λ c (v + z o) := fun c => by ring
      simp only [h1]
      symm
      apply Finset.sum_subset (Finset.subset_univ K)
      intro c _ hc
      rw [hm o c hc]
      ring
    have hE' : mismatchPower F (𝒰' + Ψ) v + 0 = 0 ∧
        ∀ o, mismatchPower (F' o) (𝒰' + Ψ) (v + z o) +
          ∑ c ∈ K, (m' o c - m c) * Λ c (v + z o) = 0 := by
      refine ⟨?_, fun o => ?_⟩
      · rw [add_zero, ← habs F v m]
        exact hE.1
      · rw [← hS o, ← habs (F' o) (v + z o) m]
        have := hE.2 o
        linarith
    have h := (at_once_at_N_clock_rates K F F' v (𝒰' + Ψ) z 0
      (fun o => ∑ c ∈ K, (m' o c - m c) * Λ c (v + z o)) hvel hsame hE').1 o
    rw [zero_sub] at h
    exact h
  -- (d) the kinematic piece and the jump
  · intro f δm θ r hjump
    have hshift : ∑ c ∈ K, f c * δm c * θ c = ∑ c ∈ K, f c * δm c * (θ c - r) := by
      have : ∑ c ∈ K, f c * δm c * (θ c - r) =
          ∑ c ∈ K, f c * δm c * θ c - r * ∑ c ∈ K, f c * δm c := by
        rw [Finset.mul_sum, ← Finset.sum_sub_distrib]
        refine Finset.sum_congr rfl fun c _ => ?_
        ring
      rw [this, hjump, mul_zero, sub_zero]
    refine ⟨hshift, fun hθ => ?_⟩
    rw [hshift]
    refine Finset.sum_eq_zero fun c hc => ?_
    by_cases hd : δm c = 0
    · rw [hd]; ring
    · rw [hθ c hc hd]; ring

end General

end DeriveTheoremAN

/-! The axioms of every statement. -/
#print axioms DeriveTheoremAN.at_once_at_N_clock_rates
#print axioms DeriveTheoremAN.clock_term_absorbed
