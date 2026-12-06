import Mathlib

/-!
# FREEZE-PREP-2: the statements DERIVE-C2 proposes for the freeze (scratch; statements only)

Proposed by FREEZE-PREP-2, Sunday 6 December 2026, for the project manager's decision (step T3 of
`specs\THEORY_STEP_BRIEFS.md`). Each statement is written exactly as the corrected derivation
`docs\object-collapse\derive\DERIVE-C2.md` (section 14) and its check
`docs\object-collapse\reviews\CHECK-DERIVE-C2.md` give it; every proof is `sorry`. Mathlib only:
the four library definitions the statements use are copied byte for byte (bodies and signatures)
from the patterns root's `CollapseFromObservation` (named at each). Compiled with `lake env lean`
only (no build). Nothing here is frozen until the project manager merges it into `plan\FROZEN.json`.

* OC-1 `collapse_changes_overlapped_odds` (the derivation's name; correction 16 offers the core's
  own name `volumeOdds_eq_iff_pairwise_ratio`: the project manager's choice).
* OC-1b `joint_data_kept_by_pairing_map`, with its change formula `occ_joint_change`.
* OC-1c (a) `density_identity_of_ratio_on_open` and (b) `ratio_on_open_forces_one`.
-/

set_option linter.unusedVariables false

open Finset Set Filter Topology

namespace Round2C2

/-- Copied from `CollapseFromObservation.OddsJoin.volumeOdds` (`OddsJoin.lean` line 74). -/
noncomputable def volumeOdds {ι : Type*} [Fintype ι] (p w : ι → ℝ) (i : ι) : ℝ :=
  p i * w i / ∑ j, p j * w j

/-- Copied from `CollapseFromObservation.pair` (`Basic.lean` line 33). -/
def pair {n : ℕ} (x y : Fin n → ℂ) : ℂ := ∑ i, star (x i) * y i

/-- Copied from `CollapseFromObservation.joint` (`Joint.lean` line 47; the file's
`variable {n m k : ℕ}` written into the signature). -/
def joint {n m k : ℕ} (b : Fin k → Fin n → ℂ) (φ : Fin k → Fin m → ℂ) : Fin n × Fin m → ℂ :=
  fun p => ∑ l, b l p.1 * φ l p.2

/-- Copied from `CollapseFromObservation.occ` (`Joint.lean` line 58; the file's
`variable {n m k : ℕ}` written into the signature). -/
def occ {n m : ℕ} (Ψ : Fin n × Fin m → ℂ) : Fin n → Fin n → ℂ :=
  fun i j => ∑ r, Ψ (i, r) * star (Ψ (j, r))

/-- OC-1 (DERIVE-C2 section 14; CHECK-DERIVE-C2 V32 AGREE). For every finite set of options,
every share `p` of wave B that is not zero, and every two families of positive local factors:
B's odds agree at every option exactly when `w' i * w j = w' j * w i` for every two options B
occupies. The odds' core; the collapse enters only through `w` and `w'`. -/
theorem collapse_changes_overlapped_odds {ι : Type*} [Fintype ι] (p w w' : ι → ℝ)
    (hp : ∀ i, 0 ≤ p i) (hw : ∀ i, 0 < w i) (hw' : ∀ i, 0 < w' i) (hP : ∃ i, 0 < p i) :
    (∀ i, volumeOdds p w' i = volumeOdds p w i) ↔
      ∀ i j, 0 < p i → 0 < p j → w' i * w j = w' j * w i := by
  sorry

/-- OC-1b (DERIVE-C2 section 14; CHECK-DERIVE-C2 V33 AGREE). For every map `U` of A's fibre that
keeps the pairing, applying it to every one of A's outcomes leaves the observed fibre's data
unchanged. (Scratch: `DeriveC2.occ_joint_map`.) -/
theorem joint_data_kept_by_pairing_map {n m k : ℕ} (b : Fin k → Fin n → ℂ) (φ : Fin k → Fin m → ℂ)
    (U : (Fin m → ℂ) → (Fin m → ℂ)) (hU : ∀ x y, pair (U x) (U y) = pair x y) :
    occ (joint b (fun l => U (φ l))) = occ (joint b φ) := by
  sorry

/-- OC-1b's second statement, its change formula (DERIVE-C2 section 14). -/
theorem occ_joint_change {n m k : ℕ} (b : Fin k → Fin n → ℂ) (φ φ' : Fin k → Fin m → ℂ)
    (i : Fin n) :
    occ (joint b φ') i i - occ (joint b φ) i i =
      ∑ l, ∑ l', b l i * star (b l' i) * (pair (φ' l') (φ' l) - pair (φ l') (φ l)) := by
  sorry

section Analytic

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]

/-- OC-1c (a) (DERIVE-C2 section 14). `Lop` local and taking out a constant factor; the law
before and after; real-analytic read densities: a ratio `c` of the clock rates on a nonempty open
set gives `ρm = c² ρp` at every place. (Scratch: `DeriveC2.density_identity_of_ratio_on_open`; the
section variable `E` as there, so that the statement's text is the scratch's.) -/
theorem density_identity_of_ratio_on_open (Lop : (E → ℝ) → (E → ℝ))
    (hLocal : ∀ g g' : E → ℝ, ∀ V : Set E, IsOpen V → EqOn g g' V → EqOn (Lop g) (Lop g') V)
    (hHom : ∀ (a : ℝ) (g : E → ℝ), Lop (fun y => a * g y) = fun y => a * Lop g y)
    {κ : ℝ} (hκ : κ ≠ 0) {fm fp ρm ρp : E → ℝ}
    (hLawm : Lop (fun y => fm y ^ 2) = fun y => κ * ρm y)
    (hLawp : Lop (fun y => fp y ^ 2) = fun y => κ * ρp y)
    (hm : AnalyticOnNhd ℝ ρm univ) (hp : AnalyticOnNhd ℝ ρp univ)
    (c : ℝ) {V : Set E} (hV : IsOpen V) {y0 : E} (hy0 : y0 ∈ V)
    (hratio : EqOn fm (fun y => c * fp y) V) : ∀ y, ρm y = c ^ 2 * ρp y := by
  sorry

end Analytic

/-- OC-1c (b), the corrected card (CHECK-DERIVE-C2 correction 17; section 6 of the check). A
constant ratio `c` of the clock rates on a nonempty open set, with `(f⁻)² − c²(f⁺)²` real-analytic
and both clock rates tending to 1 along the cocompact filter, forces `c = 1` and equal clock rates
at every place. (Scratch: `CheckC2.ratio_on_open_forces_one`.) -/
theorem ratio_on_open_forces_one {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    [Nontrivial E] {fm fp : E → ℝ} (hm : ∀ y, 0 < fm y) (hp : ∀ y, 0 < fp y) {c : ℝ}
    (hc : 0 < c)
    (hH : AnalyticOnNhd ℝ (fun y => fm y ^ 2 - c ^ 2 * fp y ^ 2) univ)
    {V : Set E} (hV : IsOpen V) {y0 : E} (hy0 : y0 ∈ V)
    (hratio : EqOn fm (fun y => c * fp y) V)
    (hm1 : Tendsto fm (cocompact E) (𝓝 1)) (hp1 : Tendsto fp (cocompact E) (𝓝 1)) :
    c = 1 ∧ ∀ y, fm y = fp y := by
  sorry

end Round2C2
