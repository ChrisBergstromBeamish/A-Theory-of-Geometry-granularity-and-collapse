import Mathlib
import CollapseFromObservation.OddsJoin
import OddsGeneralScratch

/-!
# CHECK-ODDS probes: the checker's own scratch (not a module of any library; no build)

Compiled with `lake env lean` from `LEAN\patterns`, with `LEAN_PATH` extended by a
scratch folder that holds the olean of the deriver's scratch file `OddsGeneralScratch.lean`
(compiled with `lean -o`, not `lake build`). Every docstring is narrative; each statement is the
mathematics.

* P1: SUM-ONE over waves is equivalent to `ChanceMerge ∧ ChanceCertain` (the deriver proved `→`).
* P2: ONE-READING with the reading `a` left free is equivalent to REGION-ACTION.
* P3: the odds do not change when every local factor is multiplied by one nonzero number.
* P4: REG0 cannot be dropped from SQ-D's class as written: for every `a > 1`, every function `g`
  periodic with period `d · log a`, and every intensity `n0`, the dilation by `a^k` keeps the
  total of `G(n) = n · g(log n)` for every `k`.
-/

set_option linter.unusedVariables false

open Finset Filter Topology MeasureTheory

namespace CheckOdds

open CollapseFromObservation CollapseFromObservation.Defined CollapseFromObservation.OddsJoin
open WfBornRule.DeriveOdds

/-! ## P1. SUM-ONE is equivalent to ChanceMerge and ChanceCertain -/

/-- On `ChanceMerge`, the chances of any finite family of shares with total at most one add to
the chance of the total. -/
theorem merge_family {h : ℝ → ℝ} (hm : ChanceMerge h) :
    ∀ (k : ℕ) (s : Fin k → ℝ), (∀ l, 0 ≤ s l) → ∑ l, s l ≤ 1 →
      ∑ l, h (s l) = h (∑ l, s l) := by
  have h0 : h 0 = 0 := by
    have := hm 0 0 le_rfl le_rfl (by norm_num)
    simp at this
    linarith
  intro k
  induction k with
  | zero => intro s _ _; simp [h0]
  | succ k ih =>
    intro s hs hsum
    rw [Fin.sum_univ_castSucc] at hsum
    have hlast := hs (Fin.last k)
    have hrest0 : 0 ≤ ∑ i : Fin k, s (Fin.castSucc i) := Finset.sum_nonneg fun i _ => hs _
    have hrest : ∑ i : Fin k, s (Fin.castSucc i) ≤ 1 := by linarith
    have e := ih (fun i => s (Fin.castSucc i)) (fun i => hs _) hrest
    rw [Fin.sum_univ_castSucc (fun l => h (s l)), Fin.sum_univ_castSucc s, e]
    exact (hm _ _ hrest0 hlast hsum).symm

/-- `ChanceMerge` and `ChanceCertain` give SUM-ONE over waves. -/
theorem sumOneWaves_of_merge_certain {h : ℝ → ℝ} (hm : ChanceMerge h) (hc : ChanceCertain h) :
    SumOneWaves h := by
  intro k n b hpos
  have hs : ∀ l, 0 ≤ action (b l) / ∑ m, action (b m) :=
    fun l => div_nonneg (action_nonneg _) hpos.le
  have hsum : ∑ l, action (b l) / ∑ m, action (b m) = 1 := by
    rw [← Finset.sum_div, div_self hpos.ne']
  have e := merge_family hm k (fun l => action (b l) / ∑ m, action (b m)) hs (le_of_eq hsum)
  rw [e, hsum]
  exact hc

/-- **P1.** SUM-ONE over waves is equivalent to `ChanceMerge ∧ ChanceCertain`. -/
theorem sumOneWaves_iff {h : ℝ → ℝ} : SumOneWaves h ↔ ChanceMerge h ∧ ChanceCertain h :=
  ⟨fun hw => ⟨chanceMerge_of_sumOne (sumOne_of_waves hw),
      chanceCertain_of_sumOne (sumOne_of_waves hw)⟩,
    fun hmc => sumOneWaves_of_merge_certain hmc.1 hmc.2⟩

/-! ## P2. ONE-READING with the reading left free is REGION-ACTION -/

/-- **P2.** "There are a positive `V` and readings `a` with the part's action `a i` and the
option's physical volume `V · a i`" is equivalent to "REGION-ACTION holds with some factor". -/
theorem oneReading_iff_regionAction {k n : ℕ} (b : Fin k → Fin n → ℂ) (vol : Fin k → ℝ) :
    (∃ V : ℝ, ∃ a : Fin k → ℝ, 0 < V ∧ (∀ i, action (b i) = a i) ∧ (∀ i, vol i = V * a i)) ↔
      ∃ c, RegionAction c b vol := by
  constructor
  · rintro ⟨V, a, hV, hact, hvol⟩
    exact ⟨1 / V, regionAction_of_oneReading hV hact hvol⟩
  · rintro ⟨c, hc, hreg⟩
    refine ⟨1 / c, fun i => action (b i), one_div_pos.mpr hc, fun i => rfl, fun i => ?_⟩
    show vol i = 1 / c * action (b i)
    rw [hreg i, one_div, inv_mul_cancel_left₀ hc.ne']

/-! ## P3. Only the ratios of the local factors enter the odds -/

/-- **P3.** Multiplying every local factor by one nonzero number leaves every option's odds
unchanged. -/
theorem volumeOdds_const_mul {ι : Type*} [Fintype ι] (p w : ι → ℝ) (c : ℝ) (hc : c ≠ 0)
    (i : ι) : volumeOdds p (fun j => c * w j) i = volumeOdds p w i := by
  unfold volumeOdds
  have hs : ∑ j, p j * (c * w j) = c * ∑ j, p j * w j := by
    rw [Finset.mul_sum]
    exact Finset.sum_congr rfl fun j _ => by ring
  rw [hs, show p i * (c * w i) = c * (p i * w i) by ring, mul_div_mul_left _ _ hc]

/-! ## P4. A class of motions with NORM and DISP on which LT-P17 holds and G is not linear -/

/-- **P4.** For every number of distance coordinates `d`, every `a > 1`, every `g` periodic with
period `d · log a`, every intensity `n0` and every `k`: the dilation
`n_k(x) = (a^k)⁻¹^d · n0((a^k)⁻¹ • x)` keeps the total of `G(n) = n · g(log n)`. -/
theorem total_kept_by_dilation {d : ℕ} (a : ℝ) (ha : 1 < a) (g : ℝ → ℝ)
    (hg : Function.Periodic g (d * Real.log a)) (n0 : EuclideanSpace ℝ (Fin d) → ℝ) (k : ℕ) :
    ∫ x, ((a ^ k)⁻¹ ^ d * n0 ((a ^ k)⁻¹ • x)) *
        g (Real.log ((a ^ k)⁻¹ ^ d * n0 ((a ^ k)⁻¹ • x))) =
      ∫ x, n0 x * g (Real.log (n0 x)) := by
  have hR : 0 < a ^ k := pow_pos (by linarith) k
  have hspos : 0 < (a ^ k)⁻¹ ^ d := by positivity
  have hlogs : Real.log ((a ^ k)⁻¹ ^ d) = -((k : ℝ) * (d * Real.log a)) := by
    rw [Real.log_pow, Real.log_inv, Real.log_pow]
    ring
  have hG : ∀ y : ℝ, ((a ^ k)⁻¹ ^ d * y) * g (Real.log ((a ^ k)⁻¹ ^ d * y)) =
      (a ^ k)⁻¹ ^ d * (y * g (Real.log y)) := by
    intro y
    by_cases hy : y = 0
    · simp [hy]
    · rw [Real.log_mul hspos.ne' hy, hlogs,
        show -((k : ℝ) * (d * Real.log a)) + Real.log y = Real.log y - (k : ℕ) * (d * Real.log a) by
          ring,
        hg.sub_nat_mul_eq k]
      ring
  simp only [hG]
  rw [integral_const_mul,
    MeasureTheory.Measure.integral_comp_inv_smul (μ := volume)
      (fun y => n0 y * g (Real.log (n0 y))) (a ^ k),
    finrank_euclideanSpace_fin, abs_of_pos (pow_pos hR d), smul_eq_mul, ← mul_assoc, inv_pow,
    inv_mul_cancel₀ (pow_pos hR d).ne', one_mul]

/-! ## Axioms -/

#print axioms merge_family
#print axioms sumOneWaves_of_merge_certain
#print axioms sumOneWaves_iff
#print axioms oneReading_iff_regionAction
#print axioms volumeOdds_const_mul
#print axioms total_kept_by_dilation

end CheckOdds
