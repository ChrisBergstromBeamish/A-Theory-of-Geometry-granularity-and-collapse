import Mathlib

/-!
# DERIVE-COLOUR-C6: scratch statements for the freeze of `space-colour` c6

Scratch only (not a root file). Compiled with
`lake -d LEAN\patterns env lean DeriveColourC6.lean`.

Fix copy (FIX-DERIVE-COLOUR-C6, 6 December 2026), in `patterns_codex2\fix_colour_c6\`: the one
change is CHECK-COLOUR-C6's C30, in the docstring of `select_form_colour` ((iii) "one harmonic
set", not "one Form"). No statement and no proof is changed.

* `closed_cycle_lattice`: the closed cycles of the three commuting flows of the twisted loop
  (translation, common phase, time), over every band.
* `continuous_unit_sign_const`: a continuous family of value maps of one real value that keep
  its square and start at the identity is the identity (C0 has no continuous value map).
* `rotation_point_form`: a rotation of one mode's (x, ẋ/ω) acts by one map on the displacement
  and the same map on the velocity only where its sine vanishes.
* `eight_only_su3`: among n(n−1)/2, d², d² − 1, the value 8 occurs only as d² − 1 at d = 3.
* `select_form_colour`: the modal targets of the colour selector met by the twisted loop
  (ε = 1/2, C0) and by the periodic loop (ε = 0, C+); on the circuit with its sign the
  occupied zero of C0 never closes, while that of C+ closes; the two band sets differ.
-/

noncomputable section
open scoped BigOperators

namespace DeriveColourC6

/-! ## 1. The closed cycles of the twisted loop -/

/-- **The closed cycles over every band.** The cycle with rates (α, β, γ) advances the phase
of the directed line m = b + 1/2 by 2π(αm + β + γ|m|) per parameter turn 2π. It returns every
line exactly iff α, γ ∈ ℤ and β − (α + γ)/2 ∈ ℤ (written β = k + (a + c)/2). -/
theorem closed_cycle_lattice (α β γ : ℝ) :
    (∀ b : ℤ, ∃ k : ℤ, α * ((b : ℝ) + 1/2) + β + γ * |(b : ℝ) + 1/2| = k) ↔
    ∃ a c k : ℤ, α = a ∧ γ = c ∧ β = k + ((a : ℝ) + c) / 2 := by
  constructor
  · intro h
    obtain ⟨k0, h0⟩ := h 0
    obtain ⟨k1, h1⟩ := h (-1)
    obtain ⟨k2, h2⟩ := h 1
    norm_num at h0 h1 h2
    refine ⟨k0 - k1, k2 - 2 * k0 + k1, 2 * k0 - k2, ?_, ?_, ?_⟩ <;> push_cast <;> linarith
  · rintro ⟨a, c, k, rfl, rfl, rfl⟩ b
    rcases le_or_gt 0 b with hb | hb
    · have hb' : (0 : ℝ) ≤ (b : ℝ) := by exact_mod_cast hb
      have hpos : (0 : ℝ) ≤ (b : ℝ) + 1/2 := by linarith
      refine ⟨(a + c) * (b + 1) + k, ?_⟩
      rw [abs_of_nonneg hpos]
      push_cast
      ring
    · have hb1 : b ≤ -1 := by omega
      have hb' : (b : ℝ) ≤ -1 := by exact_mod_cast hb1
      have hneg : (b : ℝ) + 1/2 < 0 := by linarith
      refine ⟨(a - c) * b + a + k, ?_⟩
      rw [abs_of_neg hneg]
      push_cast
      ring

/-! ## 2. C0's values have no continuous map -/

/-- A continuous family R(t) of maps of one real value keeping its square (R(t)² = 1) that
starts at the identity is the identity at every t. -/
theorem continuous_unit_sign_const (R : ℝ → ℝ) (hR : Continuous R) (hsq : ∀ t, R t ^ 2 = 1)
    (h0 : R 0 = 1) : ∀ t, R t = 1 := by
  intro t
  by_contra hne
  have hval : R t = -1 := by
    have h' : (R t - 1) * (R t + 1) = 0 := by
      have := hsq t
      ring_nf
      linarith
    rcases mul_eq_zero.mp h' with h | h
    · exact absurd (by linarith) hne
    · linarith
  have hmem : (0 : ℝ) ∈ Set.uIcc (R 0) (R t) := by
    rw [h0, hval]
    exact Set.mem_uIcc.mpr (Or.inr ⟨by norm_num, by norm_num⟩)
  obtain ⟨c, -, hc⟩ := intermediate_value_uIcc (a := (0 : ℝ)) (b := t) hR.continuousOn hmem
  have := hsq c
  rw [hc] at this
  norm_num at this

/-! ## 3. Phase rotations are not maps of the Geometry -/

/-- A rotation by θ of one mode's pair (x, ẋ/ω) equals one scalar map l acting alike on both
entries exactly when sin θ = 0 (and then l = cos θ). -/
theorem rotation_point_form (θ l : ℝ) :
    (∀ x y : ℝ, (Real.cos θ * x - Real.sin θ * y, Real.sin θ * x + Real.cos θ * y) = (l * x, l * y))
      ↔ Real.sin θ = 0 ∧ Real.cos θ = l := by
  constructor
  · intro h
    have h10 := h 1 0
    simp only [Prod.mk.injEq, mul_one, mul_zero, sub_zero, add_zero] at h10
    exact ⟨h10.2.trans (by ring), h10.1⟩
  · rintro ⟨hs, hc⟩ x y
    simp [hs, hc]

/-! ## 4. Where 8 occurs -/

/-- dim so(n) = n(n−1)/2 never equals 8 (n(n−1) = 16 has no whole root), dim u(d) = d² never
equals 8, and dim su(d) = d² − 1 equals 8 exactly at d = 3. -/
theorem eight_only_su3 (n d : ℕ) :
    n * n ≠ n + 16 ∧ d ^ 2 ≠ 8 ∧ (d ^ 2 = 9 ↔ d = 3) := by
  refine ⟨?_, ?_, ?_⟩
  · intro h
    have hn : n ≤ 5 := by nlinarith
    interval_cases n <;> omega
  · intro h
    have hd : d ≤ 3 := by nlinarith
    interval_cases d <;> omega
  · constructor
    · intro h
      have hd : d ≤ 3 := by nlinarith
      interval_cases d <;> omega
    · rintro rfl
      norm_num

/-! ## 5. The colour selector's modal targets -/

/-- The harmonic of index b on a loop with half-shift ε: m = b + ε (ε = 1/2: the twisted loop,
return −1; ε = 0: the periodic loop, return +1). -/
def harm (ε : ℝ) (b : ℤ) : ℝ := (b : ℝ) + ε

/-- The signed reading J = Σ m·n_m over a finite set of lines with canonical actions n. -/
def readJ (ε : ℝ) (S : Finset ℤ) (n : ℤ → ℝ) : ℝ := ∑ b ∈ S, harm ε b * n b

/-- The energy over the loop's rate, E/ν = Σ |m|·n_m. -/
def readE (ε : ℝ) (S : Finset ℤ) (n : ℤ → ℝ) : ℝ := ∑ b ∈ S, |harm ε b| * n b

/-- A finite wave: nonnegative actions on lines with nonzero harmonic (zero mean). -/
def Wave (ε : ℝ) (S : Finset ℤ) (n : ℤ → ℝ) : Prop := ∀ b ∈ S, 0 ≤ n b ∧ harm ε b ≠ 0

/-- The targets of `select_form(colour)` that are mathematics on the Form (SEL-Q.generic's
"distinguishable source states ... including reversal and an occupied zero if claimed", and
the energy bound by the reading, a requirement of method as in SEL-01). -/
structure ColourTargets (ε : ℝ) : Prop where
  bound : ∀ S n, Wave ε S n → |readJ ε S n| ≤ readE ε S n
  reversal : ∃ ρ : ℤ → ℤ, Function.Involutive ρ ∧ ∀ b, harm ε (ρ b) = -harm ε b
  signs : ∀ j : ℝ, ∃ S n, Wave ε S n ∧ readJ ε S n = j
  occupiedZero : ∃ S n, Wave ε S n ∧ readJ ε S n = 0 ∧ 0 < readE ε S n

theorem bound_general (ε : ℝ) (S : Finset ℤ) (n : ℤ → ℝ) (hw : Wave ε S n) :
    |readJ ε S n| ≤ readE ε S n := by
  unfold readJ readE
  refine (Finset.abs_sum_le_sum_abs _ _).trans (le_of_eq (Finset.sum_congr rfl fun b hb => ?_))
  rw [abs_mul, abs_of_nonneg (hw b hb).1]

/-- One line, with its harmonic h ≠ 0, carrying the action n: its readings. -/
theorem one_line (ε : ℝ) (b : ℤ) (x : ℝ) :
    readJ ε {b} (fun _ => x) = harm ε b * x ∧ readE ε {b} (fun _ => x) = |harm ε b| * x := by
  unfold readJ readE
  simp

/-- **Every real loop meets the colour targets.** For every half-shift ε with 2ε ∈ ℤ (the loops
whose return e^{2πiε} is real: +1 or −1), with one real value: the reading is bounded by the
energy, the reflection of the harmonics reverses it, every real reading occurs, and an occupied
zero exists. General in ε; the twisted loop (ε = 1/2) and the periodic loop (ε = 0) are
instances. -/
theorem loop_targets (ε : ℝ) (hε : ∃ k : ℤ, 2 * ε = k) : ColourTargets ε := by
  obtain ⟨k, hk⟩ := hε
  -- a line with a positive harmonic, and its reflection
  set bp : ℤ := ⌊-ε⌋ + 1 with hbp
  have hpos : 0 < harm ε bp := by
    unfold harm
    have := Int.lt_floor_add_one (-ε)
    rw [hbp]; push_cast; linarith
  let ρ : ℤ → ℤ := fun b => -b - k
  have hρ : ∀ b, harm ε (ρ b) = -harm ε b := by
    intro b; unfold harm; simp only [ρ]; push_cast; linarith
  have hinv : Function.Involutive ρ := fun b => by simp only [ρ]; ring
  have hneg : harm ε (ρ bp) < 0 := by rw [hρ]; linarith
  have hne : ρ bp ≠ bp := by
    intro h; have := hρ bp; rw [h] at this; linarith
  refine ⟨bound_general ε, ⟨ρ, hinv, hρ⟩, ?_, ?_⟩
  · intro j
    rcases le_or_gt 0 j with hj | hj
    · refine ⟨{bp}, fun _ => j / harm ε bp, ?_, ?_⟩
      · intro b hb
        rw [Finset.mem_singleton] at hb; subst hb
        exact ⟨div_nonneg hj hpos.le, hpos.ne'⟩
      · rw [(one_line ε bp _).1]; field_simp
    · refine ⟨{ρ bp}, fun _ => -j / harm ε bp, ?_, ?_⟩
      · intro b hb
        rw [Finset.mem_singleton] at hb; subst hb
        exact ⟨div_nonneg (by linarith) hpos.le, hneg.ne⟩
      · rw [(one_line ε (ρ bp) _).1, hρ]; field_simp
  · refine ⟨{bp, ρ bp}, fun _ => 1, ?_, ?_, ?_⟩
    · intro b hb
      simp only [Finset.mem_insert, Finset.mem_singleton] at hb
      rcases hb with rfl | rfl
      · exact ⟨zero_le_one, hpos.ne'⟩
      · exact ⟨zero_le_one, hneg.ne⟩
    · unfold readJ
      rw [Finset.sum_pair hne.symm, hρ]; ring
    · unfold readE
      rw [Finset.sum_pair hne.symm, hρ, abs_neg, abs_of_pos hpos]; linarith

/-- **The occupied zero on the circuit with its own return.** On a loop with half-shift ε the
circuit returns the wave times e^{2πiε}·(on the harmonics); its closing in the unit s ≠ 0 reads
J ∈ (ℤ − ε)s (for ε = 1/2 the circuit with its sign, TRIP-SIGN). A wave with J = 0 closes exactly
when ε ∈ ℤ, that is, exactly when the return is +1. -/
theorem zero_closes_iff (ε s : ℝ) (hs : s ≠ 0) :
    (∃ k : ℤ, (0 : ℝ) = ((k : ℝ) - ε) * s) ↔ ∃ k : ℤ, ε = k := by
  constructor
  · rintro ⟨k, hk⟩
    refine ⟨k, ?_⟩
    rcases mul_eq_zero.mp hk.symm with h | h
    · linarith
    · exact absurd h hs
  · rintro ⟨k, rfl⟩
    exact ⟨k, by ring⟩

/-- **Two loops are one Form only if their harmonic sets agree, which happens exactly when the
half-shifts differ by a whole number.** -/
theorem harmonics_eq_iff (ε ε' : ℝ) :
    Set.range (harm ε) = Set.range (harm ε') ↔ ∃ k : ℤ, ε' - ε = k := by
  constructor
  · intro h
    have : harm ε' 0 ∈ Set.range (harm ε) := h ▸ ⟨0, rfl⟩
    obtain ⟨b, hb⟩ := this
    unfold harm at hb
    exact ⟨b, by push_cast at hb; linarith⟩
  · rintro ⟨k, hk⟩
    ext x
    constructor
    · rintro ⟨b, rfl⟩
      exact ⟨b - k, by unfold harm; push_cast; linarith⟩
    · rintro ⟨b, rfl⟩
      exact ⟨b + k, by unfold harm; push_cast; linarith⟩

/-- **`select_form_colour`, as proposed for the freeze (modal level, general in ε and s).**
(i) Every real loop meets the colour targets that are mathematics on the Form. (ii) On the
circuit with its own return, in one unit s ≠ 0, a wave with J = 0 closes exactly when the return
is +1. (iii) Two loops have one harmonic set exactly when their half-shifts differ by a whole number. So
the twisted loop C0 (ε = 1/2) is sufficient and not unique (the periodic loop, ε = 0, meets the
same targets and is another Form), and the occupied zero, if it is claimed to stand alone on the
circuit with its sign, excludes C0 and keeps the periodic loop. -/
theorem select_form_colour :
    (∀ ε : ℝ, (∃ k : ℤ, 2 * ε = k) → ColourTargets ε) ∧
    (∀ ε s : ℝ, s ≠ 0 → ((∃ k : ℤ, (0 : ℝ) = ((k : ℝ) - ε) * s) ↔ ∃ k : ℤ, ε = k)) ∧
    (∀ ε ε' : ℝ, Set.range (harm ε) = Set.range (harm ε') ↔ ∃ k : ℤ, ε' - ε = k) :=
  ⟨loop_targets, zero_closes_iff, harmonics_eq_iff⟩

/-- Instance of `select_form_colour` (i) at ε = 1/2: the twisted loop C0 meets the targets. -/
theorem twisted_targets : ColourTargets (1/2) := loop_targets (1/2) ⟨1, by norm_num⟩

/-- Instance of `select_form_colour` (i) at ε = 0: the periodic loop C+ meets the targets. -/
theorem periodic_targets : ColourTargets 0 := loop_targets 0 ⟨0, by norm_num⟩

/-- Instance of `select_form_colour` (ii) at ε = 1/2: on the circuit with its sign no wave of C0
with J = 0 closes (the library's `circuit_closing_excludes_zero` says the same in its form). -/
theorem twisted_zero_fails (s : ℝ) (hs : s ≠ 0) : ¬ ∃ k : ℤ, (0 : ℝ) = ((k : ℝ) - 1/2) * s := by
  rw [zero_closes_iff _ _ hs]
  rintro ⟨k, hk⟩
  have h2 : ((2 * k : ℤ) : ℝ) = 1 := by push_cast; linarith
  have h3 : (2 * k : ℤ) = 1 := by exact_mod_cast h2
  omega

/-- Instance of `select_form_colour` (iii) at ε = 0, ε' = 1/2: C0 and C+ are two Forms. -/
theorem twisted_ne_periodic : Set.range (harm 0) ≠ Set.range (harm (1/2)) := by
  rw [Ne, harmonics_eq_iff]
  rintro ⟨k, hk⟩
  have h2 : ((2 * k : ℤ) : ℝ) = 1 := by push_cast; linarith
  have h3 : (2 * k : ℤ) = 1 := by exact_mod_cast h2
  omega

end DeriveColourC6


#print axioms DeriveColourC6.closed_cycle_lattice
#print axioms DeriveColourC6.continuous_unit_sign_const
#print axioms DeriveColourC6.rotation_point_form
#print axioms DeriveColourC6.eight_only_su3
#print axioms DeriveColourC6.bound_general
#print axioms DeriveColourC6.one_line
#print axioms DeriveColourC6.loop_targets
#print axioms DeriveColourC6.zero_closes_iff
#print axioms DeriveColourC6.harmonics_eq_iff
#print axioms DeriveColourC6.select_form_colour
#print axioms DeriveColourC6.twisted_targets
#print axioms DeriveColourC6.periodic_targets
#print axioms DeriveColourC6.twisted_zero_fails
#print axioms DeriveColourC6.twisted_ne_periodic
