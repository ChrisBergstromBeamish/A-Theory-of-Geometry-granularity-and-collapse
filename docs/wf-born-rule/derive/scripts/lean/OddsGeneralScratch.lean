import Mathlib
import CollapseFromObservation.OddsJoin

/-!
# DERIVE-ODDS scratch: the cards C1, C2, C3, C5, C6 and two lemmas of SQ-D, checked by `lake env lean`

Scratch only (not a module of any library; no build). Compiled from `LEAN\patterns`
with `lake env lean <this file>`. Every docstring is narrative; each statement is the mathematics.
`volumeOdds` is the copy of `Proofs.Odds.odds` (`OddsForm.lean`, `odds_form`, by `rfl`).
-/

set_option linter.unusedVariables false

open Finset Filter Topology MeasureTheory

namespace WfBornRule.DeriveOdds

open CollapseFromObservation CollapseFromObservation.Defined CollapseFromObservation.OddsJoin

/-! ## C1. The odds of an option, compared between any two arrangements of curvature -/

/-- C1, general: for any two families of nonnegative physical volumes `a`, `a'` on the same finite
set of options, option `i`'s share is larger under `a'` exactly when its volume grows by a larger
ratio than the total does. -/
theorem share_lt_share_iff {ι : Type*} [Fintype ι] (a a' : ι → ℝ) (i : ι)
    (hai : 0 < a i) (hA : 0 < ∑ j, a j) (hA' : 0 < ∑ j, a' j) :
    a i / ∑ j, a j < a' i / ∑ j, a' j ↔ (∑ j, a' j) / (∑ j, a j) < a' i / a i := by
  rw [div_lt_div_iff₀ hA hA', div_lt_div_iff₀ hA hai]
  constructor <;> intro h <;> linarith [mul_comm (a i) (∑ j, a' j), mul_comm (a' i) (∑ j, a j)]

/-- Instance of `share_lt_share_iff` (`OddsGeneral.lean`). C1 on the odds `p w`: with the wave's own share `p` kept, option `i`'s odds rise from the
local factors `w` to `w'` exactly when its factor rises by a larger ratio than the wave's mean
factor does. -/
theorem odds_lt_odds_iff {ι : Type*} [Fintype ι] (p w w' : ι → ℝ) (i : ι)
    (hp : 0 < p i) (hw : 0 < w i) (hS : 0 < ∑ j, p j * w j) (hS' : 0 < ∑ j, p j * w' j) :
    volumeOdds p w i < volumeOdds p w' i ↔
      (∑ j, p j * w' j) / (∑ j, p j * w j) < w' i / w i := by
  unfold volumeOdds
  have h := share_lt_share_iff (fun j => p j * w j) (fun j => p j * w' j) i (mul_pos hp hw) hS hS'
  rw [h, mul_div_mul_left _ _ hp.ne']

/-- Instance of `share_lt_share_iff` (`OddsGeneral.lean`): `w = 1`, the statement `odds_gt_flat_iff` of `CurvedOdds.lean`. -/
theorem flat_instance {ι : Type*} [Fintype ι] (p w : ι → ℝ) (i : ι)
    (hp : 0 < p i) (hP : 0 < ∑ j, p j) (hPW : 0 < ∑ j, p j * w j) :
    volumeOdds p (fun _ => 1) i < volumeOdds p w i ↔ (∑ j, p j * w j) / ∑ j, p j < w i := by
  have hP1 : 0 < ∑ j, p j * (fun _ => (1 : ℝ)) j := by simpa using hP
  rw [odds_lt_odds_iff p (fun _ => 1) w i hp one_pos hP1 hPW]
  simp

/-- Instance of `share_lt_share_iff` (`OddsGeneral.lean`): `w' = w` off `i`; the card C1 of the SPEC, `odds_strictMono_general`, as an
equivalence: with `p i > 0` and `w i < w' i`, the odds of `i` rise strictly exactly when the other
options carry physical volume. -/
theorem odds_strictMono_general {ι : Type*} [Fintype ι] [DecidableEq ι] (p w w' : ι → ℝ) (i : ι)
    (hp : 0 < p i) (hw : 0 < w i) (hlt : w i < w' i) (hoff : ∀ j, j ≠ i → w' j = w j)
    (hR : 0 ≤ ∑ j ∈ univ.erase i, p j * w j) :
    volumeOdds p w i < volumeOdds p w' i ↔ 0 < ∑ j ∈ univ.erase i, p j * w j := by
  set R := ∑ j ∈ univ.erase i, p j * w j with hRdef
  have hS : ∑ j, p j * w j = p i * w i + R :=
    (Finset.add_sum_erase univ (fun j => p j * w j) (Finset.mem_univ i)).symm
  have hR' : ∑ j ∈ univ.erase i, p j * w' j = R :=
    Finset.sum_congr rfl fun j hj => by rw [hoff j (Finset.ne_of_mem_erase hj)]
  have hS' : ∑ j, p j * w' j = p i * w' i + R := by
    rw [← hR']; exact (Finset.add_sum_erase univ (fun j => p j * w' j) (Finset.mem_univ i)).symm
  have hw' : 0 < w' i := hw.trans hlt
  have h1 : 0 < p i * w i + R := by have := mul_pos hp hw; linarith
  have h2 : 0 < p i * w' i + R := by have := mul_pos hp hw'; linarith
  unfold volumeOdds
  rw [hS, hS', div_lt_div_iff₀ h1 h2]
  constructor
  · intro h
    by_contra hneg
    have hR0 : R = 0 := le_antisymm (not_lt.mp hneg) hR
    rw [hR0] at h
    nlinarith [mul_pos hp hw, mul_pos hp hw']
  · intro hpos
    nlinarith [mul_pos (mul_pos hp hpos) (sub_pos.mpr hlt)]

/-! ## C2. The odds as the share of physical volume, for every rulers and every metric -/

/-- The product of the volume factors is a theorem of the determinant, for every metric `γ` and
every rulers `h` with `det h > 0`, in every number `d` of distance coordinates: the physical volume
factor is the wave's own factor relative to the local rulers times the local factor. -/
theorem vol_split {d : ℕ} (γ h : Matrix (Fin d) (Fin d) ℝ) (hh : 0 < h.det) :
    Real.sqrt γ.det = Real.sqrt (h⁻¹ * γ).det * Real.sqrt h.det := by
  rw [Matrix.det_mul, Matrix.det_nonsing_inv, Ring.inverse_eq_inv', ← Real.sqrt_mul' _ hh.le]
  congr 1
  field_simp

/-- Instance of `vol_split` (`OddsGeneral.lean`). P-AA-ISO is the instance `γ = λ² h` of `vol_split`: the own factor is `λ^d`. -/
theorem iso_instance {d : ℕ} (lam : ℝ) (hl : 0 < lam) (h : Matrix (Fin d) (Fin d) ℝ)
    (hh : 0 < h.det) : Real.sqrt (h⁻¹ * (lam ^ 2 • h)).det = lam ^ d := by
  rw [Matrix.mul_smul, Matrix.nonsing_inv_mul h (isUnit_iff_ne_zero.mpr hh.ne'), Matrix.det_smul,
    Matrix.det_one, mul_one, Fintype.card_fin, ← pow_mul, mul_comm 2 d, pow_mul,
    Real.sqrt_sq (pow_pos hl d).le]

/-- C2, general: on P-AA-SAMPLE, with the physical volume of option `i` read on its whole metric
`γ i` and the wave's own factor relative to the local rulers `h i` equal to `V p i / v0 i`, the
chance of option `i` is its odds with the local factor `√det h`. No isotropy is assumed. -/
theorem odds_from_local_rulers {ι : Type*} [Fintype ι] {d : ℕ}
    (P vol p v0 : ι → ℝ) (γ h : ι → Matrix (Fin d) (Fin d) ℝ) (V : ℝ) (hV : 0 < V)
    (hh : ∀ i, 0 < (h i).det)
    (hsample : UniformPhysVolSampling P vol)
    (hgeom : ∀ i, vol i = Real.sqrt (γ i).det * v0 i)
    (hown : ∀ i, Real.sqrt ((h i)⁻¹ * γ i).det * v0 i = V * p i) :
    ∀ i, P i = volumeOdds p (fun j => Real.sqrt (h j).det) i := by
  have hvol : PhysVolOfOption V p (fun j => Real.sqrt (h j).det) vol := by
    intro i
    rw [hgeom i, vol_split (γ i) (h i) (hh i)]
    calc Real.sqrt ((h i)⁻¹ * γ i).det * Real.sqrt (h i).det * v0 i
        = (Real.sqrt ((h i)⁻¹ * γ i).det * v0 i) * Real.sqrt (h i).det := by ring
      _ = V * p i * Real.sqrt (h i).det := by rw [hown i]
  intro i
  rw [hsample i, volumeOdds_eq_vol_share hV hvol i]

/-! ## C5. The three chance premises from SUM-ONE (registry 2.1) and the definition of a chance -/

/-- SUM-ONE on shares: for every finite family of shares adding to one, the chances add to one. -/
def SumOne (h : ℝ → ℝ) : Prop :=
  ∀ (k : ℕ) (s : Fin k → ℝ), (∀ l, 0 ≤ s l) → ∑ l, s l = 1 → ∑ l, h (s l) = 1

/-- SUM-ONE on waves: for every wave cut into parts, with a positive total action, the chances of
the parts' outcomes, each a function `h` of the part's share alone (CHANCE-LOCAL's form), add to
one. -/
def SumOneWaves (h : ℝ → ℝ) : Prop :=
  ∀ (k n : ℕ) (b : Fin k → Fin n → ℂ), 0 < ∑ l, action (b l) →
    ∑ l, h (action (b l) / ∑ m, action (b m)) = 1

/-- Every family of shares is the family of the parts' shares of a wave. -/
theorem sumOne_of_waves {h : ℝ → ℝ} (hw : SumOneWaves h) : SumOne h := by
  intro k s hs hsum
  let b : Fin k → Fin 1 → ℂ := fun l _ => ((Real.sqrt (s l) : ℝ) : ℂ)
  have hact : ∀ l, action (b l) = s l := by
    intro l
    simp only [action, b, Fin.sum_univ_one, Complex.normSq_ofReal]
    exact Real.mul_self_sqrt (hs l)
  have htot : ∑ l, action (b l) = 1 := by simp only [hact, hsum]
  have := hw k 1 b (by rw [htot]; exact one_pos)
  simpa only [hact, hsum, div_one] using this

theorem chanceCertain_of_sumOne {h : ℝ → ℝ} (hs : SumOne h) : ChanceCertain h := by
  have := hs 1 (fun _ => 1) (fun _ => zero_le_one) (by simp)
  show h 1 = 1
  simpa using this

theorem chanceMerge_of_sumOne {h : ℝ → ℝ} (hs : SumOne h) : ChanceMerge h := by
  intro p q hp hq hpq
  have h3 := hs 3 ![p, q, 1 - p - q]
    (by intro l; fin_cases l <;> simp <;> linarith) (by simp [Fin.sum_univ_three])
  have h2 := hs 2 ![p + q, 1 - p - q]
    (by intro l; fin_cases l <;> simp <;> linarith) (by simp [Fin.sum_univ_two])
  simp [Fin.sum_univ_three, Fin.sum_univ_two] at h3 h2
  linarith

/-- C5: on SUM-ONE over waves (registry 2.1 with the additivity of exclusive outcomes, in
CHANCE-LOCAL's form) and the definition of a chance as nonnegative, the chance of each outcome is
its part's share. `ChanceMerge` and `ChanceCertain` are theorems here, not premises. -/
theorem chance_eq_share_of_sumOne {h : ℝ → ℝ} (hw : SumOneWaves h) (hnn : ChanceNonneg h) :
    ChanceMerge h ∧ ChanceCertain h ∧ h 0 = 0 ∧ ∀ p, 0 ≤ p → p ≤ 1 → h p = p := by
  have hs := sumOne_of_waves hw
  have hm := chanceMerge_of_sumOne hs
  have hc := chanceCertain_of_sumOne hs
  refine ⟨hm, hc, ?_, additive_unit_interval_linear hm hnn hc⟩
  have := hm 0 0 le_rfl le_rfl (by norm_num)
  simp at this
  linarith

/-! ## C3. The join for every filter -/

/-- C3: for every filter, the Collapse's odds are the odds of the restricted share exactly when the
action of each passing part is one positive multiple of its physical volume. -/
theorem odds_join_iff_filtered {k n : ℕ} {passes : Fin k → Prop} [DecidablePred passes]
    {b : Fin k → Fin n → ℂ} {h : ℝ → ℝ}
    (merge : ChanceMerge h) (nn : ChanceNonneg h) (certain : ChanceCertain h)
    {V : ℝ} {p w vol : Fin k → ℝ} (hV : 0 < V) (hvol : PhysVolOfOption V p w vol)
    (live : 0 < survivingAction passes b)
    (hposf : 0 < ∑ j, (if passes j then p j else 0) * w j) :
    (∀ i, odds passes b h i = volumeOdds (fun j => if passes j then p j else 0) w i) ↔
      ∃ c, 0 < c ∧ ∀ i, passes i → action (b i) = c * vol i := by
  set T := ∑ j, (if passes j then p j else 0) * w j with hT
  set S := survivingAction passes b with hSdef
  have hodds : ∀ i, odds passes b h i = action (filteredBin passes b i) / S :=
    fun i => odds_eq_share merge nn certain live i
  constructor
  · intro heq
    refine ⟨S / (T * V), div_pos live (mul_pos hposf hV), fun i hi => ?_⟩
    have hi' := heq i
    rw [hodds i] at hi'
    unfold volumeOdds at hi'
    have hfb : filteredBin passes b i = b i := by simp [filteredBin, hi]
    rw [hfb] at hi'
    simp only [hi, ↓reduceIte] at hi'
    rw [div_eq_div_iff live.ne' hposf.ne'] at hi'
    rw [hvol i]
    field_simp
    linarith
  · rintro ⟨c, hc, hact⟩
    have hactf : ∀ o, action (filteredBin passes b o) =
        c * V * ((if passes o then p o else 0) * w o) := by
      intro o
      by_cases hp : passes o
      · have e : filteredBin passes b o = b o := by simp [filteredBin, hp]
        rw [e, hact o hp, hvol o]
        simp only [hp, ↓reduceIte]
        ring
      · have e : filteredBin passes b o = 0 := by simp [filteredBin, hp]
        rw [e, (action_eq_zero_iff _).mpr rfl]
        simp only [hp, ↓reduceIte]
        ring
    have hS : S = c * V * T := by
      rw [hSdef]
      unfold survivingAction
      rw [hT, Finset.mul_sum]
      exact Finset.sum_congr rfl fun j _ => hactf j
    intro i
    rw [hodds i, hactf i, hS, mul_div_mul_left _ _ (mul_pos hc hV).ne']
    rfl

/-! ## C6. REGION-ACTION from ACTION-AT-PLACE, and from one reading -/

/-- Instance of `regionAction_of_oneReading` (card C6's file), with `a = p w`. C6: on
ACTION-AT-PLACE (the part's action at option `i` is `p i * w i`), REGION-ACTION holds with the
factor `1/V`. -/
theorem regionAction_of_actionAtPlace {k n : ℕ} {V : ℝ} (hV : 0 < V) {p w vol : Fin k → ℝ}
    {b : Fin k → Fin n → ℂ} (hvol : PhysVolOfOption V p w vol)
    (hat : ∀ i, action (b i) = p i * w i) : RegionAction (1 / V) b vol := by
  refine ⟨one_div_pos.mpr hV, fun i => ?_⟩
  rw [hat i, hvol i]
  field_simp

/-- The converse: REGION-ACTION with any factor `c` is ACTION-AT-PLACE up to the common factor
`c V`; the odds do not depend on that factor. -/
theorem actionAtPlace_of_regionAction {k n : ℕ} {V c : ℝ} {p w vol : Fin k → ℝ}
    {b : Fin k → Fin n → ℂ} (hvol : PhysVolOfOption V p w vol) (hreg : RegionAction c b vol) :
    ∀ i, action (b i) = (c * V) * (p i * w i) := by
  intro i
  rw [hreg.2 i, hvol i]
  ring

/-- C6, the general form (ONE-READING): if the part's action at option `i` and the option's
physical volume are read from one number `a i` (the integral of the squared wave over the option on
the rulers of the observer on a platform there), with the volume `V` times it, REGION-ACTION holds
with the factor `1/V`, whatever the rulers and whatever the wave's share. -/
theorem regionAction_of_oneReading {k n : ℕ} {V : ℝ} (hV : 0 < V) {a vol : Fin k → ℝ}
    {b : Fin k → Fin n → ℂ} (hact : ∀ i, action (b i) = a i) (hvolr : ∀ i, vol i = V * a i) :
    RegionAction (1 / V) b vol := by
  refine ⟨one_div_pos.mpr hV, fun i => ?_⟩
  rw [hact i, hvolr i]
  field_simp

/-! ## SQ-D, two of its lemmas -/

/-- SQ-D, lemma 1 (a faint wave's total): on any measure space, for an intensity `n ≥ 0` with
total one and every value at most `ε`, if `|G x − V x| ≤ δ x` on `[0, ε]`, the total of `G ∘ n`
is within `δ` of `V`. -/
theorem total_near_of_faint {α : Type*} [MeasurableSpace α] (μ : Measure α)
    (n : α → ℝ) (G : ℝ → ℝ) (V δ ε : ℝ) (hδ : 0 ≤ δ)
    (hn : ∀ x, 0 ≤ n x) (hsmall : ∀ x, n x ≤ ε) (hint : Integrable n μ)
    (hGint : Integrable (fun x => G (n x)) μ) (htot : ∫ x, n x ∂μ = 1)
    (hG : ∀ y, 0 ≤ y → y ≤ ε → |G y - V * y| ≤ δ * y) :
    |(∫ x, G (n x) ∂μ) - V| ≤ δ := by
  have h1 : (∫ x, G (n x) ∂μ) - V = ∫ x, (G (n x) - V * n x) ∂μ := by
    rw [integral_sub hGint (hint.const_mul V), integral_const_mul, htot, mul_one]
  rw [h1]
  calc |∫ x, (G (n x) - V * n x) ∂μ| ≤ ∫ x, |G (n x) - V * n x| ∂μ := abs_integral_le_integral_abs
    _ ≤ ∫ x, δ * n x ∂μ := by
        apply integral_mono_of_nonneg (Eventually.of_forall fun x => abs_nonneg _)
          (hint.const_mul δ)
        exact Eventually.of_forall fun x => hG (n x) (hn x) (hsmall x)
    _ = δ := by rw [integral_const_mul, htot, mul_one]

/-- SQ-D, lemma 2 (the plateau's leading term): two cubics in `R` that agree at every `R > 0`
have the same leading coefficient. The numbers `1, 2, 3, 4` sit inside this transitive argument
only. -/
theorem leading_coeff_eq (a b c e a' b' c' e' : ℝ)
    (h : ∀ R : ℝ, 0 < R → a * R ^ 3 + b * R ^ 2 + c * R + e = a' * R ^ 3 + b' * R ^ 2 + c' * R + e') :
    a = a' := by
  have h1 := h 1 one_pos
  have h2 := h 2 two_pos
  have h3 := h 3 three_pos
  have h4 := h 4 four_pos
  norm_num at h1 h2 h3 h4
  linarith

/-! ## Axioms of every statement above -/

#print axioms share_lt_share_iff
#print axioms odds_lt_odds_iff
#print axioms flat_instance
#print axioms odds_strictMono_general
#print axioms vol_split
#print axioms iso_instance
#print axioms odds_from_local_rulers
#print axioms sumOne_of_waves
#print axioms chanceCertain_of_sumOne
#print axioms chanceMerge_of_sumOne
#print axioms chance_eq_share_of_sumOne
#print axioms odds_join_iff_filtered
#print axioms regionAction_of_actionAtPlace
#print axioms actionAtPlace_of_regionAction
#print axioms regionAction_of_oneReading
#print axioms total_near_of_faint
#print axioms leading_coeff_eq

end WfBornRule.DeriveOdds
