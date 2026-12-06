import MinimumScale.LeastStep

/-!
# Scratch for DERIVE-GRAIN-PREMISE (not a library file; nothing here is published)

Written 6 December 2026 by the deriver of `docs\object-granularity\derive\DERIVE-GRAIN-PREMISE.md`
to check that the steps of that derivation typecheck. Compiled with
`lake -d LEAN\patterns env lean` on this file. No `sorry`, no new axiom.

The math is load bearing; every docstring is narrative only (msg_993). Each hypothesis carries the
label its file gives it in the derivation's premise table.

Parts:
* A. `separated_finite`: a local copy of conjunct (ii) of `PastZero.Round2.grain_sites`
  (gemini `Proofs\General\PastZero2.lean`), copied so that this file compiles in the patterns root.
* B. U-ii and U-iii of the derivation: distinguishable configurations of one packet, in time alone
  (`pure_time`, no read-inside premise) and in space and time (`ms25_strict`, with CB-INSIDE), are
  uniformly separated, so each bounded set holds finitely many of them. A composition of results
  on file: no new card.
* C. Card c4 in its general form: a positive floor on every occupied band's action bounds every
  occupied frequency by E/σ, and the occupied bands are finitely many where the spectrum has
  finitely many modes below every frequency.
* D. Card c3 in its general form: for every infinite family of frequencies and every positive
  reading of the complete wave, a wave that occupies every mode has the prescribed whole value and
  a finite energy.
* E. The core of card GP-3 (ii): the share of a wave above a frequency Ω is at most its mean
  frequency divided by Ω.
-/

namespace DeriveGrain

open MeasureTheory
open MinimumScale.MS

/-! ## A. Finiteness from a uniform separation (local copy of `grain_sites` (ii)) -/

/-- Local copy of conjunct (ii) of `PastZero.Round2.grain_sites` (gemini
`Proofs\General\PastZero2.lean`), the same proof. Pure mathematics. -/
theorem separated_finite {X : Type*} [MetricSpace X] [ProperSpace X] (S : Set X)
    {ℓ : ℝ} (hℓ : 0 < ℓ) (hs : S.Pairwise fun x y => ℓ ≤ dist x y) :
    ∀ B : Set X, Bornology.IsBounded B → (S ∩ B).Finite := by
  intro B hb
  obtain ⟨K, hK, hfin, hcover⟩ := Metric.finite_approx_of_totallyBounded
    (hb.isCompact_closure.totallyBounded.subset
      (Set.inter_subset_right.trans subset_closure)) ℓ hℓ
  apply hfin.subset
  intro x hx
  obtain ⟨y, hy, hxy⟩ := Set.mem_iUnion₂.mp (hcover hx)
  have he : x = y := by
    by_contra hne
    exact (Metric.mem_ball.mp hxy).not_ge (hs hx.1 (hK hy).1 hne)
  exact he ▸ hy

/-! ## B. U-ii and U-iii: distinguishable configurations of one packet -/

variable {ι : Type*} [MeasurableSpace ι] {μ : Measure ι}

/-- **U-ii (time alone).** For every packet (any mode measure) with a positive action and a
positive finite energy, and every threshold η < 1: the moments at which its configurations at
one place are mutually distinguishable at η (each pairing of norm at most η) are separated by at
least (1 − η)Q/E, and every bounded set of moments holds finitely many of them.
Premises: A3's time part (the delay acts on each mode by its frequency; `pairing 0 t`); the
reading of "distinguishable" as A4's test. No read-inside premise. -/
theorem distinguishable_times (P : Packet μ) {η : ℝ} (hQ : 0 < P.Q) (hE : 0 < P.E)
    (hη : η < 1) (S : Set ℝ) (hS : S.Pairwise fun a b => ‖P.pairing 0 (b - a)‖ ≤ η) :
    S.Pairwise (fun a b => (1 - η) * P.Q / P.E ≤ dist a b) ∧
      ∀ B : Set ℝ, Bornology.IsBounded B → (S ∩ B).Finite := by
  have hsep : S.Pairwise (fun a b => (1 - η) * P.Q / P.E ≤ dist a b) := by
    intro a ha b hb hab
    have h := P.pure_time (b - a) hQ hE (hS ha hb hab)
    rw [Real.dist_eq, abs_sub_comm]
    exact h
  have hpos : 0 < (1 - η) * P.Q / P.E := div_pos (mul_pos (sub_pos.mpr hη) hQ) hE
  exact ⟨hsep, separated_finite S hpos hsep⟩

/-- The combined length of a step bounded by the product distance: `‖x‖ + c|t| ≤ (1 + c)·dist`. -/
theorem d_le_dist {c : ℝ} (hc : 0 < c) (a b : Space × ℝ) :
    ‖(b - a).1‖ + c * |(b - a).2| ≤ (1 + c) * dist a b := by
  have h1 : ‖(b - a).1‖ ≤ dist a b := by
    rw [Prod.fst_sub, ← dist_eq_norm, dist_comm]
    exact (le_max_left _ _).trans (le_of_eq Prod.dist_eq.symm)
  have h2 : |(b - a).2| ≤ dist a b := by
    rw [Prod.snd_sub, ← Real.dist_eq, dist_comm]
    exact (le_max_right _ _).trans (le_of_eq Prod.dist_eq.symm)
  nlinarith [mul_le_mul_of_nonneg_left h2 hc.le]

/-- **U-iii (space and time).** For every packet (any mode measure) with every mode read inside
or on the observer's causal boundary (CB-INSIDE), a positive action and a positive finite energy,
and every threshold η < 1: mutually distinguishable placements are separated by strictly more than
(1 − η)QC/E in the combined length ‖Δx‖ + C|Δt|, and every bounded region of space and time holds
finitely many of them. Premises: A3 (the translate), CB-INSIDE (UNTRACED), A4's test. -/
theorem distinguishable_placements (P : Packet μ) {c η : ℝ} (hc : 0 < c) (hQ : 0 < P.Q)
    (hE : 0 < P.E) (hη : η < 1) (hIn : P.ReadInside c) (S : Set (Space × ℝ))
    (hS : S.Pairwise fun a b => ‖P.pairing (b - a).1 (b - a).2‖ ≤ η) :
    S.Pairwise (fun a b => (1 - η) * P.Q * c / P.E < ‖(b - a).1‖ + c * |(b - a).2|) ∧
      ∀ B : Set (Space × ℝ), Bornology.IsBounded B → (S ∩ B).Finite := by
  have hstrict : S.Pairwise
      (fun a b => (1 - η) * P.Q * c / P.E < ‖(b - a).1‖ + c * |(b - a).2|) := by
    intro a ha b hb hab
    exact LeastStep.ms25_strict P (b - a).1 (b - a).2 hc hQ hE hη (hS ha hb hab) hIn
  have hℓ : 0 < (1 - η) * P.Q * c / P.E / (1 + c) := by
    have : 0 < (1 - η) * P.Q * c / P.E := by
      have := sub_pos.mpr hη
      positivity
    positivity
  have hsep : S.Pairwise (fun a b => (1 - η) * P.Q * c / P.E / (1 + c) ≤ dist a b) := by
    intro a ha b hb hab
    have h := (hstrict ha hb hab).le.trans (d_le_dist hc a b)
    rw [div_le_iff₀ (by linarith)]
    linarith
  exact ⟨hstrict, separated_finite S hℓ hsep⟩

/-! ## C. Card c4, general form: a floor on every occupied band -/

/-- **c4, general.** For every family of modes with frequencies ω ≥ 0 and actions q ≥ 0 of finite
energy Σ ω q, and every floor σ > 0 that every occupied band meets (q i = 0 or σ ≤ q i; S-BAND is
the instance σ = s, every occupied band's action a positive whole multiple of s): every occupied
frequency is at most (Σ ω q)/σ, and where the spectrum has finitely many modes below every
frequency, finitely many bands are occupied. Pure mathematics. -/
theorem finite_modes_under_floor {κ : Type*} (ω q : κ → ℝ) (hω : ∀ i, 0 ≤ ω i)
    (hq : ∀ i, 0 ≤ q i) (hsum : Summable fun i => ω i * q i) {σ : ℝ} (hσ : 0 < σ)
    (hfloor : ∀ i, q i = 0 ∨ σ ≤ q i) :
    (∀ i, q i ≠ 0 → ω i ≤ (∑' i, ω i * q i) / σ) ∧
      ((∀ Ω : ℝ, {i | ω i ≤ Ω}.Finite) → {i | q i ≠ 0}.Finite) := by
  have hbound : ∀ i, q i ≠ 0 → ω i ≤ (∑' i, ω i * q i) / σ := by
    intro i hi
    have hσq : σ ≤ q i := (hfloor i).resolve_left hi
    have hterm : ω i * q i ≤ ∑' j, ω j * q j :=
      hsum.le_tsum i (fun j _ => mul_nonneg (hω j) (hq j))
    rw [le_div_iff₀ hσ]
    calc ω i * σ ≤ ω i * q i := mul_le_mul_of_nonneg_left hσq (hω i)
      _ ≤ _ := hterm
  refine ⟨hbound, fun hfin => ?_⟩
  exact (hfin ((∑' i, ω i * q i) / σ)).subset (fun i hi => hbound i hi)

/-! ## D. Card c3, general form: a whole value of the complete wave leaves the modes unbounded -/

/-- The positive sequence used in c3. -/
noncomputable def spread (ω c : ℕ → ℝ) (n : ℕ) : ℝ :=
  (1 / 2 : ℝ) ^ n / ((1 + ω n) * (1 + c n))

theorem spread_pos (ω c : ℕ → ℝ) (hω : ∀ n, 0 ≤ ω n) (hc : ∀ n, 0 < c n) (n : ℕ) :
    0 < spread ω c n := by
  unfold spread
  have := hω n
  have := hc n
  positivity

theorem spread_le (ω c : ℕ → ℝ) (hω : ∀ n, 0 ≤ ω n) (hc : ∀ n, 0 < c n) (n : ℕ)
    (w : ℝ) (hw0 : 0 ≤ w) (hw : w ≤ 1 + ω n ∨ w ≤ 1 + c n) :
    w * spread ω c n ≤ (1 / 2 : ℝ) ^ n := by
  unfold spread
  have h1 : 0 < 1 + ω n := by linarith [hω n]
  have h2 : 0 < 1 + c n := by linarith [hc n]
  have hg : (0 : ℝ) ≤ (1 / 2) ^ n := by positivity
  rw [mul_div_assoc', div_le_iff₀ (mul_pos h1 h2)]
  have hw' : w ≤ (1 + ω n) * (1 + c n) := by
    rcases hw with hw | hw
    · nlinarith [hω n, hc n]
    · nlinarith [hω n, hc n]
  calc w * (1 / 2 : ℝ) ^ n ≤ ((1 + ω n) * (1 + c n)) * (1 / 2 : ℝ) ^ n :=
        mul_le_mul_of_nonneg_right hw' hg
    _ = (1 / 2 : ℝ) ^ n * ((1 + ω n) * (1 + c n)) := by ring

theorem geom_summable : Summable fun n : ℕ => (1 / 2 : ℝ) ^ n :=
  summable_geometric_of_lt_one (by norm_num) (by norm_num)

/-- **c3, general.** For every countably infinite family of modes, indexed by ℕ, with frequencies
ω ≥ 0 (any values at all), every reading of the complete wave Σ c q with positive weights c, and
every value T > 0 (a whole value m·s is the instance T = m·s): there are actions q with every
q n > 0 (every mode occupied), finite total action, finite energy Σ ω q, and the reading equal to
T exactly. So no whole-value condition on one positive reading of the complete wave bounds the
number of occupied modes. Pure mathematics. -/
theorem whole_value_leaves_modes_unbounded (ω c : ℕ → ℝ) (hω : ∀ n, 0 ≤ ω n)
    (hc : ∀ n, 0 < c n) {T : ℝ} (hT : 0 < T) :
    ∃ q : ℕ → ℝ, (∀ n, 0 < q n) ∧ Summable q ∧ Summable (fun n => c n * q n) ∧
      ∑' n, c n * q n = T ∧ Summable (fun n => ω n * q n) := by
  set a := spread ω c with ha
  have hapos : ∀ n, 0 < a n := spread_pos ω c hω hc
  have hsa : Summable a := by
    refine geom_summable.of_nonneg_of_le (fun n => (hapos n).le) (fun n => ?_)
    simpa using spread_le ω c hω hc n 1 zero_le_one (Or.inl (by linarith [hω n]))
  have hsca : Summable (fun n => c n * a n) := by
    refine geom_summable.of_nonneg_of_le (fun n => (mul_pos (hc n) (hapos n)).le) (fun n => ?_)
    exact spread_le ω c hω hc n (c n) (hc n).le (Or.inr (by linarith))
  have hswa : Summable (fun n => ω n * a n) := by
    refine geom_summable.of_nonneg_of_le (fun n => mul_nonneg (hω n) (hapos n).le) (fun n => ?_)
    exact spread_le ω c hω hc n (ω n) (hω n) (Or.inl (by linarith))
  set A := ∑' n, c n * a n with hA
  have hApos : 0 < A := hsca.tsum_pos (fun n => (mul_pos (hc n) (hapos n)).le) 0
    (mul_pos (hc 0) (hapos 0))
  refine ⟨fun n => T / A * a n, fun n => mul_pos (div_pos hT hApos) (hapos n),
    hsa.mul_left _, ?_, ?_, ?_⟩
  · have : (fun n => c n * (T / A * a n)) = fun n => T / A * (c n * a n) := by
      funext n; ring
    rw [this]; exact hsca.mul_left _
  · have : (fun n => c n * (T / A * a n)) = fun n => T / A * (c n * a n) := by
      funext n; ring
    rw [this, tsum_mul_left, ← hA]
    field_simp
  · have : (fun n => ω n * (T / A * a n)) = fun n => T / A * (ω n * a n) := by
      funext n; ring
    rw [this]; exact hswa.mul_left _

/-- **c3, general, (ii): every class whose cap exceeds the energy of a one-mode wave with the same
reading holds a wave that occupies every mode.** For every mode n₀ and every ε > 0 there are
actions q with every q n > 0, the reading Σ c q = T exactly, and energy at most
ω n₀ · T / c n₀ + ε (the one-mode wave at n₀ with the same reading has energy ω n₀ · T / c n₀).
Pure mathematics. -/
theorem modes_unbounded_near_one_mode (ω c : ℕ → ℝ) (hω : ∀ n, 0 ≤ ω n)
    (hc : ∀ n, 0 < c n) {T : ℝ} (hT : 0 < T) (n₀ : ℕ) {ε : ℝ} (hε : 0 < ε) :
    ∃ q : ℕ → ℝ, (∀ n, 0 < q n) ∧ Summable q ∧ Summable (fun n => c n * q n) ∧
      ∑' n, c n * q n = T ∧ Summable (fun n => ω n * q n) ∧
      ∑' n, ω n * q n ≤ ω n₀ * T / c n₀ + ε := by
  obtain ⟨q₀, hq₀pos, hq₀s, hcq₀s, hcq₀, hwq₀s⟩ :=
    whole_value_leaves_modes_unbounded ω c hω hc hT
  set E₀ := ∑' n, ω n * q₀ n with hE₀
  have hE₀nn : 0 ≤ E₀ := tsum_nonneg (fun n => mul_nonneg (hω n) (hq₀pos n).le)
  set δ := min (1 / 2 : ℝ) (ε / (E₀ + 1)) with hδ
  have hδpos : 0 < δ := lt_min (by norm_num) (div_pos hε (by linarith))
  have hδlt : δ < 1 := (min_le_left _ _).trans_lt (by norm_num)
  have hδE : δ * E₀ ≤ ε := by
    have h1 : δ ≤ ε / (E₀ + 1) := min_le_right _ _
    have h2 : ε / (E₀ + 1) * E₀ ≤ ε := by
      rw [div_mul_eq_mul_div, div_le_iff₀ (by linarith)]
      nlinarith
    exact (mul_le_mul_of_nonneg_right h1 hE₀nn).trans h2
  set v := (1 - δ) * (T / c n₀) with hv
  have hvnn : 0 ≤ v := mul_nonneg (by linarith) (div_pos hT (hc n₀)).le
  let q : ℕ → ℝ := fun n => (if n = n₀ then v else 0) + δ * q₀ n
  have hite : ∀ (w : ℝ), Summable (fun n : ℕ => if n = n₀ then w else 0) :=
    fun w => (hasSum_ite_eq n₀ w).summable
  refine ⟨q, fun n => ?_, ?_, ?_, ?_, ?_, ?_⟩
  · have : 0 ≤ (if n = n₀ then v else 0) := by split_ifs <;> simp [hvnn]
    exact add_pos_of_nonneg_of_pos this (mul_pos hδpos (hq₀pos n))
  · exact (hite v).add (hq₀s.mul_left δ)
  · have : (fun n => c n * q n) =
        fun n => (if n = n₀ then c n₀ * v else 0) + δ * (c n * q₀ n) := by
      funext n; simp only [q]; split_ifs with h <;> simp [h] <;> ring
    rw [this]; exact (hite _).add (hcq₀s.mul_left δ)
  · have : (fun n => c n * q n) =
        fun n => (if n = n₀ then c n₀ * v else 0) + δ * (c n * q₀ n) := by
      funext n; simp only [q]; split_ifs with h <;> simp [h] <;> ring
    rw [this, Summable.tsum_add (hite _) (hcq₀s.mul_left δ), tsum_ite_eq, tsum_mul_left, hcq₀, hv]
    field_simp [(hc n₀).ne']
    ring
  · have : (fun n => ω n * q n) =
        fun n => (if n = n₀ then ω n₀ * v else 0) + δ * (ω n * q₀ n) := by
      funext n; simp only [q]; split_ifs with h <;> simp [h] <;> ring
    rw [this]; exact (hite _).add (hwq₀s.mul_left δ)
  · have : (fun n => ω n * q n) =
        fun n => (if n = n₀ then ω n₀ * v else 0) + δ * (ω n * q₀ n) := by
      funext n; simp only [q]; split_ifs with h <;> simp [h] <;> ring
    rw [this, Summable.tsum_add (hite _) (hwq₀s.mul_left δ), tsum_ite_eq, tsum_mul_left, ← hE₀]
    have hle : ω n₀ * v ≤ ω n₀ * T / c n₀ := by
      rw [hv, mul_div_assoc]
      have : (1 - δ) * (T / c n₀) ≤ T / c n₀ := by
        have := (div_pos hT (hc n₀)).le
        nlinarith
      exact mul_le_mul_of_nonneg_left this (hω n₀)
    linarith

/-! ## E. The core of GP-3 (ii): the share above a frequency -/

/-- **GP-3 (ii), its core.** For shares p ≥ 0 of finite total and finite mean frequency
Σ ω p (ω ≥ 0), and every Ω > 0: the total share on modes with ω > Ω is at most (Σ ω p)/Ω.
Pure mathematics (the step of Markov's inequality). -/
theorem tail_share_le {κ : Type*} (ω p : κ → ℝ) (hω : ∀ i, 0 ≤ ω i) (hp : ∀ i, 0 ≤ p i)
    (hs : Summable p) (hsum : Summable fun i => ω i * p i) {Ω : ℝ} (hΩ : 0 < Ω) :
    ∑' i, (if Ω < ω i then p i else 0) ≤ (∑' i, ω i * p i) / Ω := by
  have hterm : ∀ i, (if Ω < ω i then p i else 0) ≤ ω i * p i / Ω := by
    intro i
    split_ifs with h
    · rw [le_div_iff₀ hΩ]
      nlinarith [hp i]
    · exact div_nonneg (mul_nonneg (hω i) (hp i)) hΩ.le
  have hsl : Summable fun i => (if Ω < ω i then p i else 0) := by
    refine hs.of_nonneg_of_le (fun i => ?_) (fun i => ?_)
    · split_ifs
      · exact hp i
      · exact le_rfl
    · split_ifs
      · exact le_rfl
      · exact hp i
  calc ∑' i, (if Ω < ω i then p i else 0) ≤ ∑' i, ω i * p i / Ω :=
        hsl.tsum_le_tsum hterm (hsum.div_const Ω)
    _ = (∑' i, ω i * p i) / Ω := tsum_div_const

/-! ## F. GP-3 (i), its abstract core: finitely many distinguishable waves near a finite part -/

/-- Two unit vectors whose overlap has modulus at most η are at least √(2(1 − η)) apart. -/
theorem unit_sep {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E] {u v : E}
    (hu : ‖u‖ = 1) (hv : ‖v‖ = 1) {η : ℝ} (h : ‖(inner ℂ u v : ℂ)‖ ≤ η) :
    Real.sqrt (2 * (1 - η)) ≤ ‖u - v‖ := by
  have hsq : ‖u - v‖ ^ 2 = ‖u‖ ^ 2 - 2 * RCLike.re (inner ℂ u v : ℂ) + ‖v‖ ^ 2 :=
    @norm_sub_sq ℂ E _ _ _ u v
  have hre : RCLike.re (inner ℂ u v : ℂ) ≤ ‖(inner ℂ u v : ℂ)‖ := RCLike.re_le_norm _
  have h2 : 2 * (1 - η) ≤ ‖u - v‖ ^ 2 := by
    rw [hsq, hu, hv]
    nlinarith
  calc Real.sqrt (2 * (1 - η)) ≤ Real.sqrt (‖u - v‖ ^ 2) := Real.sqrt_le_sqrt h2
    _ = ‖u - v‖ := Real.sqrt_sq (norm_nonneg _)

/-- **GP-3 (i), abstract core.** In every complex inner product space, let every member of a set
F of unit vectors lie within τ of its image under a map P into a finite-dimensional subspace V,
and let the members be mutually distinguishable at η (each overlap of modulus at most η). If
2τ < √(2(1 − η)), F is finite. (In the derivation, V is spanned by the modes of frequency at most
Ω, finitely many by SPEC-DISC; P keeps those modes; τ² = K/Ω by `tail_share_le`.) Pure
mathematics. -/
theorem finite_of_near_finite_dim {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    (V : Submodule ℂ E) [FiniteDimensional ℂ V] (P : E → E) (hP : ∀ u, P u ∈ V)
    (F : Set E) (hunit : ∀ u ∈ F, ‖u‖ = 1) {η τ : ℝ}
    (htail : ∀ u ∈ F, ‖u - P u‖ ≤ τ) (hτ : 2 * τ < Real.sqrt (2 * (1 - η)))
    (hpair : F.Pairwise fun u v => ‖(inner ℂ u v : ℂ)‖ ≤ η) : F.Finite := by
  set g : E → V := fun u => ⟨P u, hP u⟩ with hg
  set δ := Real.sqrt (2 * (1 - η)) - 2 * τ with hδ
  have hδpos : 0 < δ := by rw [hδ]; linarith
  -- the images are separated by δ
  have hsep : ∀ u ∈ F, ∀ v ∈ F, u ≠ v → δ ≤ ‖P u - P v‖ := by
    intro u hu v hv huv
    have h1 := unit_sep (hunit u hu) (hunit v hv) (hpair hu hv huv)
    have h2 : ‖u - v‖ ≤ ‖P u - P v‖ + ‖u - P u‖ + ‖v - P v‖ := by
      have : u - v = (P u - P v) + (u - P u) - (v - P v) := by abel
      have e1 := norm_sub_le ((P u - P v) + (u - P u)) (v - P v)
      have e2 := norm_add_le (P u - P v) (u - P u)
      rw [this]
      linarith
    have := htail u hu
    have := htail v hv
    rw [hδ]; linarith
  -- g is injective on F
  have hinj : Set.InjOn g F := by
    intro u hu v hv he
    by_contra hne
    have h := hsep u hu v hv hne
    have : P u = P v := by
      have := congrArg Subtype.val he
      simpa [hg] using this
    rw [this, sub_self, norm_zero] at h
    linarith
  -- the image is separated and bounded in the proper space V
  have himsep : (g '' F).Pairwise fun x y => δ ≤ dist x y := by
    rintro _ ⟨u, hu, rfl⟩ _ ⟨v, hv, rfl⟩ hne
    have huv : u ≠ v := fun h => hne (by rw [h])
    rw [dist_eq_norm]
    exact le_of_le_of_eq (hsep u hu v hv huv) rfl
  have hbdd : Bornology.IsBounded (g '' F) := by
    rw [Metric.isBounded_iff_subset_closedBall 0]
    refine ⟨1 + τ, ?_⟩
    rintro _ ⟨u, hu, rfl⟩
    rw [Metric.mem_closedBall, dist_zero_right]
    change ‖((⟨P u, hP u⟩ : V) : E)‖ ≤ 1 + τ
    have h1 : ‖P u‖ ≤ ‖u‖ + ‖u - P u‖ :=
      calc ‖P u‖ = ‖u - (u - P u)‖ := by congr 1; abel
        _ ≤ ‖u‖ + ‖u - P u‖ := norm_sub_le _ _
    simp only
    rw [hunit u hu] at h1
    linarith [htail u hu]
  have hfin : (g '' F).Finite := by
    have := separated_finite (g '' F) hδpos himsep (g '' F) hbdd
    simpa using this
  exact Set.Finite.of_finite_image hfin hinj

end DeriveGrain

/-! Axioms check. -/
#print axioms DeriveGrain.separated_finite
#print axioms DeriveGrain.distinguishable_times
#print axioms DeriveGrain.distinguishable_placements
#print axioms DeriveGrain.finite_modes_under_floor
#print axioms DeriveGrain.whole_value_leaves_modes_unbounded
#print axioms DeriveGrain.tail_share_le
#print axioms DeriveGrain.modes_unbounded_near_one_mode
#print axioms DeriveGrain.unit_sep
#print axioms DeriveGrain.finite_of_near_finite_dim
