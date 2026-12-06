/-
DERIVE-MOMENTUM-UNITS (`gr-doc5-at-once` a4, O3): scratch Lean, Mathlib only.
Compiled with `lake env lean` run from `LEAN\patterns_codex2`. Not a library file;
nothing here is imported by any root. Every statement is general: every space, every index set,
every map; no number is chosen.
-/
import Mathlib

open Filter Topology

namespace DeriveMomentumUnits

/-! ## MU-1, route 1: a momentum reading takes no factor of the clock rate -/

/-- **MU-1 (route 1).** For every real normed space `V` of momenta, every moment `T₀`, every clock
rate `f ≠ 0` and every force `F ≠ 0`: let `p` be the momentum that the observer on the platform reads,
zero at `T₀` (the part at rest on the platform at that instant), with rate `f • F` in A's time at
`T₀` (A4 on the platform, `dp/dτ = F`, with RATE `dτ = f dT`); let `c` be any conversion factor of
the place and the moment, so that `c • p` is the momentum in A's units. If its rate at `T₀` is `f • F`
(A4 in A's units, with the force read as work per unit step, converted by A3.2 for the work and with
no factor for the step), then `c T₀ = 1`. -/
theorem momentum_factor_one {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]
    (c : ℝ → ℝ) (p : ℝ → V) (T₀ f c' : ℝ) (F : V)
    (hp0 : p T₀ = 0) (hp : HasDerivAt p (f • F) T₀) (hc : HasDerivAt c c' T₀)
    (hA : HasDerivAt (fun T => c T • p T) (f • F) T₀) (hf : f ≠ 0) (hF : F ≠ 0) :
    c T₀ = 1 := by
  have h := hc.smul hp
  have e := h.unique hA
  rw [hp0, smul_zero, add_zero] at e
  have h0 : (c T₀ - 1) • (f • F) = 0 := by rw [sub_smul, e, one_smul, sub_self]
  rcases smul_eq_zero.mp h0 with h1 | h1
  · exact sub_eq_zero.mp h1
  · exact absurd h1 (smul_ne_zero hf hF)

/-! ## MU-1 and MU-2: the reading as the coefficients of one action element -/

/-- **MU-1 and MU-2 (the reading in one observer's time and grid).** For every two real inner-product
spaces `E` (A's grid of places) and `F` (the rods of the observer on the platform), both complete,
every map `B : E →L F` from a grid step to its reading on the rods (SA-4's `dℓ = B dx`), every clock
rate `f`, every energy `e` and momentum `p` read on the platform, and every tilt `g` of the moments of
the time against the platform's own moments (`dτ = f (dT − ⟪g, dx⟫)`; `g = ∇k` for the time `T_A + k`):
(i) the action element `−e dτ + ⟪p, dℓ⟫` is `−(f e) dT + ⟪B† p + (f e) • g, dx⟫` for every step;
(ii) the energy and the momentum in that time and grid are fixed by it: `E_A = f e` (A3.2's factor,
the same for every tilt) and `P = B† p + (f e) • g` (no factor of `f` on `p`). -/
theorem reading_as_covector {E F : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    [CompleteSpace E] [NormedAddCommGroup F] [InnerProductSpace ℝ F] [CompleteSpace F]
    (B : E →L[ℝ] F) (f e : ℝ) (p : F) (g : E) :
    (∀ (dT : ℝ) (dx : E),
      -e * (f * (dT - inner ℝ g dx)) + inner ℝ p (B dx) =
        -(f * e) * dT + inner ℝ (ContinuousLinearMap.adjoint B p + (f * e) • g) dx) ∧
    (∀ (EA : ℝ) (P : E), (∀ (dT : ℝ) (dx : E),
        -e * (f * (dT - inner ℝ g dx)) + inner ℝ p (B dx) = -EA * dT + inner ℝ P dx) →
      EA = f * e ∧ P = ContinuousLinearMap.adjoint B p + (f * e) • g) := by
  have hid : ∀ (dT : ℝ) (dx : E),
      -e * (f * (dT - inner ℝ g dx)) + inner ℝ p (B dx) =
        -(f * e) * dT + inner ℝ (ContinuousLinearMap.adjoint B p + (f * e) • g) dx := by
    intro dT dx
    rw [inner_add_left, ContinuousLinearMap.adjoint_inner_left, real_inner_smul_left]
    ring
  refine ⟨hid, fun EA P hP => ?_⟩
  have hE : EA = f * e := by
    have h1 := hP 1 0
    simp only [inner_zero_right, map_zero, sub_zero, mul_one, add_zero] at h1
    linarith
  refine ⟨hE, ?_⟩
  apply ext_inner_right ℝ
  intro v
  have h2 := hP 0 v
  rw [hid 0 v] at h2
  simp only [mul_zero, zero_add] at h2
  rw [h2]

/-! ## MU-3: the grid in which momenta at N places are summed -/

/-- **MU-3 (the grid).** For every index type of places, every finite set `S` of places, every two
real vector spaces `V`, `W` and every family of linear maps `A a : V → W` (the change of the momentum's
components at the place `a` under a change of grid; for covectors, the inverse transpose of the
Jacobian there) and every linear map `L`: (i) the total of every family of momenta at the places of
`S` maps by the one map `L` exactly when `A a = L` at every place of `S`; (ii) every family whose
total is zero (a balanced account, a jump and its compensations included) maps to a family whose
total is zero exactly when the maps at the places of `S` are all equal. -/
theorem regridding_keeps_balance_iff {ι V W : Type*} [DecidableEq ι] [AddCommGroup V] [Module ℝ V]
    [AddCommGroup W] [Module ℝ W] (S : Finset ι) (A : ι → V →ₗ[ℝ] W) (L : V →ₗ[ℝ] W) :
    ((∀ P : ι → V, ∑ a ∈ S, A a (P a) = L (∑ a ∈ S, P a)) ↔ ∀ a ∈ S, A a = L) ∧
    ((∀ P : ι → V, ∑ a ∈ S, P a = 0 → ∑ a ∈ S, A a (P a) = 0) ↔
      ∀ a ∈ S, ∀ b ∈ S, A a = A b) := by
  -- a step: the sum against one place
  have hone : ∀ (M : ι → V →ₗ[ℝ] W) (a : ι), a ∈ S → ∀ v : V,
      ∑ i ∈ S, M i ((Pi.single a v : ι → V) i) = M a v := by
    intro M a ha v
    rw [Finset.sum_eq_single a]
    · simp
    · intro b _ hb
      simp [hb]
    · intro h
      exact absurd ha h
  have hsum : ∀ (a : ι), a ∈ S → ∀ v : V, ∑ i ∈ S, (Pi.single a v : ι → V) i = v := by
    intro a ha v
    rw [Finset.sum_eq_single a]
    · simp
    · intro b _ hb
      simp [hb]
    · intro h
      exact absurd ha h
  refine ⟨⟨fun h a ha => ?_, fun h P => ?_⟩, ⟨fun h a ha b hb => ?_, fun h P hP => ?_⟩⟩
  · ext v
    have e := h (Pi.single a v)
    rw [hone A a ha v, hsum a ha v] at e
    exact e
  · rw [map_sum]
    exact Finset.sum_congr rfl fun a ha => by rw [h a ha]
  · ext v
    by_cases hab : a = b
    · rw [hab]
    · have hz : ∑ i ∈ S, (Pi.single a v - Pi.single b v : ι → V) i = 0 := by
        simp only [Pi.sub_apply, Finset.sum_sub_distrib, hsum a ha v, hsum b hb v, sub_self]
      have e := h (Pi.single a v - Pi.single b v) hz
      simp only [Pi.sub_apply, map_sub, Finset.sum_sub_distrib, hone A a ha v, hone A b hb v] at e
      exact sub_eq_zero.mp e
  · by_cases hS : S.Nonempty
    · obtain ⟨a₀, ha₀⟩ := hS
      have e : ∑ a ∈ S, A a (P a) = ∑ a ∈ S, A a₀ (P a) :=
        Finset.sum_congr rfl fun a ha => by rw [h a ha a₀ ha₀]
      rw [e, ← map_sum, hP, map_zero]
    · rw [Finset.not_nonempty_iff_eq_empty.mp hS, Finset.sum_empty]

/-! ## BN-3: the exact class of the energy part of Theorem B′ at N clock rates -/

/-- **A step of BN-3 (linear algebra).** For every finite index type, every two real vector spaces
`W`, `V` and every two families `Q : ι → W`, `g : ι → V`: every linear relation among the `Q i` is a
relation among the `g i` exactly when one linear map carries each `Q i` to `g i`. -/
theorem relations_iff_linear {ι W V : Type*} [Fintype ι] [DecidableEq ι] [AddCommGroup W]
    [Module ℝ W] [AddCommGroup V] [Module ℝ V] (Q : ι → W) (g : ι → V) :
    (∀ δ : ι → ℝ, ∑ i, δ i • Q i = 0 → ∑ i, δ i • g i = 0) ↔
      ∃ Ψ : W →ₗ[ℝ] V, ∀ i, g i = Ψ (Q i) := by
  constructor
  · intro h
    set Am : (ι → ℝ) →ₗ[ℝ] W := Fintype.linearCombination ℝ Q with hAm
    set Gm : (ι → ℝ) →ₗ[ℝ] V := Fintype.linearCombination ℝ g with hGm
    have hker : LinearMap.ker Am ≤ LinearMap.ker Gm := by
      intro δ hδ
      rw [LinearMap.mem_ker, hAm, Fintype.linearCombination_apply] at hδ
      rw [LinearMap.mem_ker, hGm, Fintype.linearCombination_apply]
      exact h δ hδ
    set Ψ₀ : LinearMap.range Am →ₗ[ℝ] V :=
      ((LinearMap.ker Am).liftQ Gm hker).comp Am.quotKerEquivRange.symm.toLinearMap with hΨ₀
    obtain ⟨Ψ, hΨ⟩ := LinearMap.exists_extend Ψ₀
    refine ⟨Ψ, fun i => ?_⟩
    have hQ : Am (Pi.single i 1) = Q i := by
      rw [hAm, Fintype.linearCombination_apply_single, one_smul]
    have hG : Gm (Pi.single i 1) = g i := by
      rw [hGm, Fintype.linearCombination_apply_single, one_smul]
    have hmem : Am (Pi.single i 1) ∈ LinearMap.range Am := LinearMap.mem_range_self Am _
    have e1 : Ψ (Am (Pi.single i 1)) = Ψ₀ ⟨Am (Pi.single i 1), hmem⟩ := by
      rw [← hΨ]
      rfl
    have e2 : Ψ₀ ⟨Am (Pi.single i 1), hmem⟩ = Gm (Pi.single i 1) := by
      rw [hΨ₀, LinearMap.comp_apply, LinearEquiv.coe_coe,
        LinearMap.quotKerEquivRange_symm_apply_image]
      rfl
    rw [← hQ, e1, e2, hG]
  · rintro ⟨Ψ, hΨ⟩ δ hδ
    calc ∑ i, δ i • g i = ∑ i, δ i • Ψ (Q i) := Finset.sum_congr rfl fun i _ => by rw [hΨ i]
      _ = Ψ (∑ i, δ i • Q i) := by rw [map_sum]; simp [map_smul]
      _ = 0 := by rw [hδ, map_zero]

/-- **BN-3 (the energy part of Theorem B′ at N clock rates, its exact class).** For every finite
index type of the parts of `l`, every real vector space `V` of momenta (covectors on A's grid), every
family `q` (each part's momentum per unit of its energy in A's units, `q_a = h v_a/(f C²)`) and every
family `g` (each part's rate of momentum per unit of its energy, from law (F):
`g_a = −∇ ln f(x_a) + ∂h(v_a, v_a)/(2C²)`): the sum `Σ δ_a g_a` is zero for every redistribution `δ`
of energy among the parts that keeps their energy (`Σ δ_a = 0`, A3.1) and their momentum
(`Σ δ_a q_a = 0`, A3.4) exactly when `g` is affine in `q`: `g_a = Γ₀ + Λ q_a` for one vector `Γ₀`
and one linear map `Λ`. -/
theorem energy_part_iff_affine {ι V : Type*} [Fintype ι] [DecidableEq ι] [AddCommGroup V]
    [Module ℝ V] (q g : ι → V) :
    (∀ δ : ι → ℝ, ∑ i, δ i = 0 → ∑ i, δ i • q i = 0 → ∑ i, δ i • g i = 0) ↔
      ∃ (Γ₀ : V) (Λ : V →ₗ[ℝ] V), ∀ i, g i = Γ₀ + Λ (q i) := by
  have key := relations_iff_linear (fun i => ((1 : ℝ), q i)) g
  have hsplit : ∀ δ : ι → ℝ, ∑ i, δ i • ((1 : ℝ), q i) = (∑ i, δ i, ∑ i, δ i • q i) := by
    intro δ
    ext
    · simp [Prod.fst_sum]
    · simp [Prod.snd_sum]
  constructor
  · intro h
    obtain ⟨Ψ, hΨ⟩ := key.mp (fun δ hδ => by
      rw [hsplit, Prod.mk_eq_zero] at hδ
      exact h δ hδ.1 hδ.2)
    refine ⟨Ψ (1, 0), Ψ.comp (LinearMap.inr ℝ ℝ V), fun i => ?_⟩
    rw [hΨ i, LinearMap.comp_apply, LinearMap.inr_apply, ← map_add, Prod.mk_add_mk, add_zero,
      zero_add]
  · rintro ⟨Γ₀, Λ, hg⟩ δ h1 h2
    calc ∑ i, δ i • g i = ∑ i, (δ i • Γ₀ + δ i • Λ (q i)) :=
          Finset.sum_congr rfl fun i _ => by rw [hg i, smul_add]
      _ = (∑ i, δ i) • Γ₀ + Λ (∑ i, δ i • q i) := by
          rw [Finset.sum_add_distrib, Finset.sum_smul, map_sum]
          simp [map_smul]
      _ = 0 := by rw [h1, h2, zero_smul, map_zero, add_zero]

/-- **BN-3 with one momentum per unit energy for every part of `l`** (every `q_a` equal, the parts
with zero momentum in A's grid included): the energy part is zero for every redistribution that keeps
the energy exactly when `g_a` is the same for every part; with law (F) and zero velocities, exactly
when `∇ ln f` is the same at the place of every part of `l`. -/
theorem energy_part_iff_same {ι V : Type*} [Fintype ι] [DecidableEq ι] [AddCommGroup V]
    [Module ℝ V] (g : ι → V) :
    (∀ δ : ι → ℝ, ∑ i, δ i = 0 → ∑ i, δ i • g i = 0) ↔ ∀ i j, g i = g j := by
  constructor
  · intro h i j
    by_cases hij : i = j
    · rw [hij]
    · have h1 : ∑ k, (Pi.single i (1 : ℝ) - Pi.single j 1 : ι → ℝ) k = 0 := by
        simp [Finset.sum_sub_distrib]
      have e := h _ h1
      simp only [Pi.sub_apply, sub_smul, Finset.sum_sub_distrib] at e
      have hi : ∑ k, (Pi.single i (1 : ℝ) : ι → ℝ) k • g k = g i := by
        rw [Finset.sum_eq_single i]
        · simp
        · intro b _ hb
          simp [hb]
        · intro h
          exact absurd (Finset.mem_univ i) h
      have hj : ∑ k, (Pi.single j (1 : ℝ) : ι → ℝ) k • g k = g j := by
        rw [Finset.sum_eq_single j]
        · simp
        · intro b _ hb
          simp [hb]
        · intro h
          exact absurd (Finset.mem_univ j) h
      rw [hi, hj] at e
      exact sub_eq_zero.mp e
  · intro h δ hδ
    by_cases hι : Nonempty ι
    · obtain ⟨i₀⟩ := hι
      calc ∑ i, δ i • g i = ∑ i, δ i • g i₀ := Finset.sum_congr rfl fun i _ => by rw [h i i₀]
        _ = (∑ i, δ i) • g i₀ := by rw [Finset.sum_smul]
        _ = 0 := by rw [hδ, zero_smul]
    · rw [not_nonempty_iff] at hι
      simp

end DeriveMomentumUnits

#print axioms DeriveMomentumUnits.momentum_factor_one
#print axioms DeriveMomentumUnits.reading_as_covector
#print axioms DeriveMomentumUnits.regridding_keeps_balance_iff
#print axioms DeriveMomentumUnits.relations_iff_linear
#print axioms DeriveMomentumUnits.energy_part_iff_affine
#print axioms DeriveMomentumUnits.energy_part_iff_same
