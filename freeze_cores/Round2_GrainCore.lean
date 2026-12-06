import Mathlib

/-!
# FREEZE-PREP-2: the cards of DERIVE-GRAIN-PREMISE proposed for the freeze (statements only)

Proposed by FREEZE-PREP-2, Sunday 6 December 2026, for the project manager's decision (step T3).
From the corrected derivation `docs\object-granularity\derive\DERIVE-GRAIN-PREMISE.md` (section 11,
after FIX-DERIVE-GRAIN-PREMISE and SERIES-ALIGN-10) and its check `CHECK-DERIVE-GRAIN-PREMISE.md`.
Every proof is `sorry`. Mathlib only. Compiled with `lake env lean` (no build).

* c3 `whole_value_leaves_modes_unbounded`, its (i) and its (ii) (`modes_unbounded_near_one_mode`),
  as the scratch `GrainPremise.lean` states and proves them.
* c4 `finite_modes_under_band_trips`: the scratch declaration `finite_modes_under_floor`, written
  under the card's one name (SERIES-ALIGN-10, queue C10-6: "the freeze, T3, writes the proof under
  it").
* GP-3 `distinguishable_waves_finite`: (i) without the number, (ii) as correction 9 gives it,
  (iii). NO LEAN STATEMENT OF GP-3 IS ON FILE (the derivation gives it in words; its scratch has
  only the steps `unit_sep`, `finite_of_near_finite_dim`, `tail_share_le`, and the check's
  `truncated_mean_core`). The statement below is FREEZE-PREP-2's writing of the card's words on
  `ℓ²(ι) = lp (fun _ : ι => ℂ) 2`, with `P_Ω u` the part of `u` on the finite set of modes with
  `ω i ≤ Ω` (`partOn`); it needs an independent read of the formalization before it is frozen.
-/

set_option linter.unusedVariables false

open scoped BigOperators

namespace Round2Grain

/-- c3 (i) (DERIVE-GRAIN-PREMISE 4.9): for every infinite family of modes with frequencies
`ω n ≥ 0`, every reading with positive coefficients `c n`, and every value `T > 0`, there are
actions `q n > 0` at every mode with finite sum, finite energy and reading exactly `T`. (Proved:
`DeriveGrain.whole_value_leaves_modes_unbounded`, `GrainPremise.lean`.) -/
theorem whole_value_leaves_modes_unbounded (ω c : ℕ → ℝ) (hω : ∀ n, 0 ≤ ω n)
    (hc : ∀ n, 0 < c n) {T : ℝ} (hT : 0 < T) :
    ∃ q : ℕ → ℝ, (∀ n, 0 < q n) ∧ Summable q ∧ Summable (fun n => c n * q n) ∧
      ∑' n, c n * q n = T ∧ Summable (fun n => ω n * q n) := by
  sorry

/-- c3 (ii): the same, with energy at most that of the one-mode wave at `n₀` with the same
reading, plus `ε`. (Proved: `DeriveGrain.modes_unbounded_near_one_mode`.) -/
theorem modes_unbounded_near_one_mode (ω c : ℕ → ℝ) (hω : ∀ n, 0 ≤ ω n)
    (hc : ∀ n, 0 < c n) {T : ℝ} (hT : 0 < T) (n₀ : ℕ) {ε : ℝ} (hε : 0 < ε) :
    ∃ q : ℕ → ℝ, (∀ n, 0 < q n) ∧ Summable q ∧ Summable (fun n => c n * q n) ∧
      ∑' n, c n * q n = T ∧ Summable (fun n => ω n * q n) ∧
      ∑' n, ω n * q n ≤ ω n₀ * T / c n₀ + ε := by
  sorry

/-- c4 `finite_modes_under_band_trips` (the card's one name; proved in scratch as the declaration
`DeriveGrain.finite_modes_under_floor`, whose text is this one with that name): a floor `σ > 0`
on every occupied band bounds every occupied frequency by `E/σ`, and with SPEC-DISC the occupied
bands are finitely many. -/
theorem finite_modes_under_band_trips {κ : Type*} (ω q : κ → ℝ) (hω : ∀ i, 0 ≤ ω i)
    (hq : ∀ i, 0 ≤ q i) (hsum : Summable fun i => ω i * q i) {σ : ℝ} (hσ : 0 < σ)
    (hfloor : ∀ i, q i = 0 ∨ σ ≤ q i) :
    (∀ i, q i ≠ 0 → ω i ≤ (∑' i, ω i * q i) / σ) ∧
      ((∀ Ω : ℝ, {i | ω i ≤ Ω}.Finite) → {i | q i ≠ 0}.Finite) := by
  sorry

/-- The part of `u ∈ ℓ²(ι)` on the modes of a finite set `S`, `Σ_{i ∈ S} u i · e_i`. With
`S = {i | ω i ≤ Ω}` (finite by SPEC-DISC) it is `P_Ω u`. A definition (FREEZE-PREP-2's). -/
noncomputable def partOn {ι : Type*} [DecidableEq ι] (S : Finset ι)
    (u : lp (fun _ : ι => ℂ) 2) : lp (fun _ : ι => ℂ) 2 :=
  ∑ i ∈ S, lp.single 2 i (u i)

/-- GP-3 `distinguishable_waves_finite` (DERIVE-GRAIN-PREMISE section 11; correction 9 for (ii);
FREEZE-PREP-2's writing of the card's words, to be read before the freeze). For a countable index
of modes with frequencies `ω ≥ 0` and finitely many below every `Ω` (SPEC-DISC), every `K ≥ 0` and
every `0 ≤ η < 1`, on `ℓ²(ι)`: (i) every family of unit vectors of energy `Σ ω|u|² ≤ K` whose every
two members have `|⟨u, v⟩| ≤ η` is finite; (ii) for every such `u` and every `Ω > K/(1 − η²)`,
`‖P_Ω u‖ > η` and `⟨u, P_Ω u/‖P_Ω u‖⟩ = ‖P_Ω u‖`, and for every `Ω` with `P_Ω u ≠ 0` the mean
frequency below `Ω` is at most the mean of all; (iii) if infinitely many `ω i` are positive, then
for every `K' > 0` the waves `√(K'/ω i) e_i`, one for each mode with `ω i > 0`, each have energy
exactly `K'` and are mutually orthogonal. -/
theorem distinguishable_waves_finite {ι : Type*} [Countable ι] [DecidableEq ι] (ω : ι → ℝ)
    (hω : ∀ i, 0 ≤ ω i) (hdisc : ∀ Ω : ℝ, {i | ω i ≤ Ω}.Finite) {K η : ℝ} (hK : 0 ≤ K)
    (hη0 : 0 ≤ η) (hη1 : η < 1) :
    (∀ F : Set (lp (fun _ : ι => ℂ) 2),
      (∀ u ∈ F, ‖u‖ = 1 ∧ Summable (fun i => ω i * ‖u i‖ ^ 2) ∧ ∑' i, ω i * ‖u i‖ ^ 2 ≤ K) →
      F.Pairwise (fun u v => ‖(inner ℂ u v : ℂ)‖ ≤ η) → F.Finite) ∧
    (∀ u : lp (fun _ : ι => ℂ) 2, ‖u‖ = 1 → Summable (fun i => ω i * ‖u i‖ ^ 2) →
      ∑' i, ω i * ‖u i‖ ^ 2 ≤ K →
      (∀ Ω : ℝ, K / (1 - η ^ 2) < Ω →
        η < ‖partOn (hdisc Ω).toFinset u‖ ∧
        inner ℂ u (((‖partOn (hdisc Ω).toFinset u‖ : ℝ) : ℂ)⁻¹ • partOn (hdisc Ω).toFinset u) =
          ((‖partOn (hdisc Ω).toFinset u‖ : ℝ) : ℂ)) ∧
      (∀ Ω : ℝ, partOn (hdisc Ω).toFinset u ≠ 0 →
        (∑ i ∈ (hdisc Ω).toFinset, ω i * ‖u i‖ ^ 2) / ‖partOn (hdisc Ω).toFinset u‖ ^ 2 ≤
          ∑' i, ω i * ‖u i‖ ^ 2)) ∧
    ({i | 0 < ω i}.Infinite → ∀ K' : ℝ, 0 < K' →
      (∀ i, 0 < ω i →
        ∑' j, ω j * ‖(lp.single 2 i ((Real.sqrt (K' / ω i) : ℝ) : ℂ) :
          lp (fun _ : ι => ℂ) 2) j‖ ^ 2 = K') ∧
      (∀ i j, 0 < ω i → 0 < ω j → i ≠ j →
        inner ℂ (lp.single 2 i ((Real.sqrt (K' / ω i) : ℝ) : ℂ) : lp (fun _ : ι => ℂ) 2)
          (lp.single 2 j ((Real.sqrt (K' / ω j) : ℝ) : ℂ) : lp (fun _ : ι => ℂ) 2) = 0)) := by
  sorry

end Round2Grain
