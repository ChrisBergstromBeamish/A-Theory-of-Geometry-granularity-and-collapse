import MinimumScale.Pairing
import MinimumScale.Geometric
import MinimumScale.LeastStep

/-!
# DERIVE-ISPEED scratch (`object-granularity` a3, SPEC 3.8): the least length and the least time
step of a wave on each internal space, and their ratio

Scratch for the derivation `docs\object-granularity\derive\DERIVE-ISPEED.md`; compiled with
`lake -d LEAN\patterns env lean`. Not a library file, not built, nothing public.
The mathematics is load bearing; every docstring is narrative only (msg_993).

Fixed by FIX-DERIVE-ISPEED (6 December 2026) after CHECK-DERIVE-ISPEED: no statement and no proof
of the 13 declarations changed; their docstrings now name the isotropic subclass 𝔔_iso where the
Killing bound enters (correction 5), name `internal_readInside` as card c5-1's new statement and
`internal_combined_floor` as a call (correction 17), and keep CB-INSIDE apart from the predicate
`ReadInside d` (correction 7). The checker's witnesses that every hypothesis can be met are carried
in at the end, as the checker wrote them (`CheckIspeed.lean`, sha256
`101fe0ba6abd3ed4fdb6d84045647b48eed26b35bd5adc21bd4bb49d8e4c593b`), with the import of
`MinimumScale.Geometric` that file compiled with. The state before the fix is
`DeriveIspeed.lean.before_fix` beside this file.

How an internal wave enters `MinimumScale.MS.Packet`: its canonical amplitudes `b j` (action
`|b j|²`, energy `ω j |b j|²`), its frequencies `ω j` on the clock of the whole that carries it,
and, for a family of displacements `g α = exp(α X)` of the carrier (`α` real), its index `n j`
under that family divided by the path length per unit of `α`, written as `P.k j = κ j • u` along one unit
vector `u` of `Space` (only one coordinate of `Space` is used; nothing of M³ enters). The overlap
of the wave with its displaced and delayed self is then `P.pairing (s • u) t` (A3 read on the
internal space, UNTRACED, and the Form's own evolution, the variation as physics IMPORT).

Class of every statement: every `Packet μ` (any mode type, any mode measure), every speed `d > 0`,
every size, every displacement `s`, every delay `t`, every threshold `η`. No number of bodies,
no chosen space, no chosen clock.
-/

namespace MinimumScale.MS.IspeedScratch

open MeasureTheory
open scoped RealInnerProductSpace

variable {ι : Type*} [MeasurableSpace ι] {μ : Measure ι}

/-! ## IS-2: on the isotropic subclass 𝔔_iso, the index of a mode under a displacement is bounded
by its frequency over the Form's speed (the Killing bound), and so the predicate `ReadInside d`
holds at the Form's speed (CB-INSIDE's form with c := d; CB-INSIDE itself, c read as C on M^{3,1},
is unchanged) -/

/-- The algebraic core of the Killing bound. `X2 = ‖X e‖²`, `N = ‖e‖² > 0`, `q = 𝔮(e, e)`:
`X e = i n e` gives `X2 = n² N` (`hX`); the pointwise bound `|X·∇e| ≤ ‖X‖_∞ |∇e|`, integrated,
gives `X2 ≤ M² q` (`hCS`, KILL-CS, by hand in the derivation, on the isotropic subclass 𝔔_iso
only: on the wider class 𝔔 it fails, CHECK-DERIVE-ISPEED K3); `e` an eigenvector of `𝔮` gives
`q = λ N` (`hq`). Conclusion: `|n| ≤ M √λ`. -/
theorem killing_bound {n M lam N X2 q : ℝ} (hM : 0 ≤ M) (hN : 0 < N)
    (hX : X2 = n ^ 2 * N) (hCS : X2 ≤ M ^ 2 * q) (hq : q = lam * N) :
    |n| ≤ M * Real.sqrt lam := by
  have h1 : n ^ 2 * N ≤ (M ^ 2 * lam) * N := by rw [← hX, mul_assoc, ← hq]; exact hCS
  have h2 : n ^ 2 ≤ M ^ 2 * lam := le_of_mul_le_mul_right h1 hN
  have h3 : Real.sqrt (n ^ 2) ≤ Real.sqrt (M ^ 2 * lam) := Real.sqrt_le_sqrt h2
  rwa [Real.sqrt_sq_eq_abs, Real.sqrt_mul (sq_nonneg M), Real.sqrt_sq hM] at h3

/-- **IS-2, card c5-1's statement.** For every packet whose modes have the Form's frequencies
`ω j = d √λ_j / r` and whose indices under a displacement family with path length `r M` per unit
of `α` obey the Killing bound `|n j| ≤ M √λ_j` (`hkill` stands for KILL-CS on 𝔔_iso), every mode
is read inside or on the boundary at the Form's own speed `d`: `P.ReadInside d`. No `C` enters. -/
theorem internal_readInside (P : Packet μ) {d r M : ℝ} (hd : 0 < d) (hr : 0 < r) (hM : 0 < M)
    (u : Space) (hu : ‖u‖ = 1) (n lam : ι → ℝ)
    (hk : ∀ j, P.k j = (n j / (r * M)) • u)
    (hω : ∀ j, P.ω j = d * Real.sqrt (lam j) / r)
    (hkill : ∀ j, |n j| ≤ M * Real.sqrt (lam j)) :
    P.ReadInside d := by
  rw [P.readInside_iff hd]
  intro j
  have hrM : 0 < r * M := mul_pos hr hM
  have hrhs : d * Real.sqrt (lam j) / r / d = Real.sqrt (lam j) / r := by
    field_simp
  rw [hk j, hω j, hrhs, norm_smul, hu, mul_one, Real.norm_eq_abs, abs_div, abs_of_pos hrM,
    div_le_div_iff₀ hrM hr]
  nlinarith [hkill j, hr]

/-- **IS-3, the internal combined floor: a call, not a card.** `ms25_strict` with `c := d` and
`internal_readInside` (card c5-1); named in c5-1's test, not frozen as a proof of its own (G2;
CHECK-DERIVE-ISPEED correction 17). Every displacement `s` along the group and delay `t` at which
the wave is distinguishable from itself at `η < 1` has `(1 − η) Q d / E < |s| + d |t|`: on 𝔔_iso
the Form's own speed `d` is the conversion of a delay into a length on the internal space. -/
theorem internal_combined_floor (P : Packet μ) {d r M η : ℝ} (hd : 0 < d) (hr : 0 < r)
    (hM : 0 < M) (u : Space) (hu : ‖u‖ = 1) (n lam : ι → ℝ)
    (hk : ∀ j, P.k j = (n j / (r * M)) • u)
    (hω : ∀ j, P.ω j = d * Real.sqrt (lam j) / r)
    (hkill : ∀ j, |n j| ≤ M * Real.sqrt (lam j))
    (hQ : 0 < P.Q) (hE : 0 < P.E) (hη : η < 1) (s t : ℝ)
    (hA4 : ‖P.pairing (s • u) t‖ ≤ η) :
    (1 - η) * P.Q * d / P.E < |s| + d * |t| := by
  have h := LeastStep.ms25_strict P (s • u) t hd hQ hE hη hA4
    (internal_readInside P hd hr hM u hu n lam hk hω hkill)
  rwa [norm_smul, hu, mul_one, Real.norm_eq_abs] at h

/-! ## IS-4: a wave that moves one way at speed d is carried rigidly; its least length is exactly
d times its least time step, at every threshold -/

theorem one_direction_phase (P : Packet μ) {d : ℝ} (hd : 0 < d) (u : Space) (hu : ‖u‖ = 1)
    (hk : ∀ j, P.k j = (P.ω j / d) • u) (s t : ℝ) (j : ι) :
    P.phase (s • u) t j = P.phase ((s - d * t) • u) 0 j := by
  simp only [Packet.phase, hk, real_inner_smul_left, real_inner_smul_right,
    real_inner_self_eq_norm_sq, hu]
  field_simp
  ring

/-- **IS-4 (i).** Displacing by `s` and delaying by `t` is displacing by `s − d t`. -/
theorem one_direction_pairing (P : Packet μ) {d : ℝ} (hd : 0 < d) (u : Space) (hu : ‖u‖ = 1)
    (hk : ∀ j, P.k j = (P.ω j / d) • u) (s t : ℝ) :
    P.pairing (s • u) t = P.pairing ((s - d * t) • u) 0 := by
  simp only [Packet.pairing, one_direction_phase P hd u hu hk s t]

/-- **IS-4 (ii).** The pure displacement `s` and the pure delay `−s/d` give one overlap. -/
theorem one_direction_space_time (P : Packet μ) {d : ℝ} (hd : 0 < d) (u : Space) (hu : ‖u‖ = 1)
    (hk : ∀ j, P.k j = (P.ω j / d) • u) (s : ℝ) :
    P.pairing (s • u) 0 = P.pairing 0 (-s / d) := by
  have h1 := one_direction_pairing P hd u hu hk 0 (-s / d)
  rw [zero_smul] at h1
  have h2 : (0 - d * (-s / d)) = s := by field_simp; ring
  rw [h1, h2]

/-- **IS-4 (iii), the floors.** For every threshold and every `L`: every passing pure
displacement is at least `L` long exactly when every passing pure delay is at least `L / d`. -/
theorem one_direction_least (P : Packet μ) {d : ℝ} (hd : 0 < d) (u : Space) (hu : ‖u‖ = 1)
    (hk : ∀ j, P.k j = (P.ω j / d) • u) (η L : ℝ) :
    (∀ s : ℝ, ‖P.pairing (s • u) 0‖ ≤ η → L ≤ |s|) ↔
    (∀ t : ℝ, ‖P.pairing 0 t‖ ≤ η → L / d ≤ |t|) := by
  constructor
  · intro h t ht
    have hs : -(-(d * t)) / d = t := by field_simp
    have h2 := h (-(d * t)) (by rw [one_direction_space_time P hd u hu hk, hs]; exact ht)
    rw [abs_neg, abs_mul, abs_of_pos hd] at h2
    rw [div_le_iff₀ hd]
    linarith
  · intro h s hs
    have h2 := h (-s / d) (by rw [← one_direction_space_time P hd u hu hk]; exact hs)
    rw [abs_div, abs_neg, abs_of_pos hd, div_le_iff₀ hd] at h2
    have h4 : |s| / d * d = |s| := by field_simp
    linarith

/-- **IS-4 (iv), attainment.** A pure displacement of length `L` passes exactly when a pure
delay of length `L / d` passes. -/
theorem one_direction_attained (P : Packet μ) {d : ℝ} (hd : 0 < d) (u : Space) (hu : ‖u‖ = 1)
    (hk : ∀ j, P.k j = (P.ω j / d) • u) (η L : ℝ) :
    (∃ s : ℝ, |s| = L ∧ ‖P.pairing (s • u) 0‖ ≤ η) ↔
    (∃ t : ℝ, |t| = L / d ∧ ‖P.pairing 0 t‖ ≤ η) := by
  constructor
  · rintro ⟨s, hs, hp⟩
    refine ⟨-s / d, ?_, ?_⟩
    · rw [abs_div, abs_neg, abs_of_pos hd, hs]
    · rw [← one_direction_space_time P hd u hu hk]; exact hp
  · rintro ⟨t, ht, hp⟩
    refine ⟨-(d * t), ?_, ?_⟩
    · rw [abs_neg, abs_mul, abs_of_pos hd, ht]; field_simp
    · have hs : -(-(d * t)) / d = t := by field_simp
      rw [one_direction_space_time P hd u hu hk, hs]; exact hp

/-! ## IS-5: the wave meets its own past and future again -/

/-- Phases all in `2π(ℤ + c)`: the overlap has modulus one. -/
theorem pairing_norm_one_of_phases (P : Packet μ) (hQ : 0 < P.Q) (x : Space) (t c : ℝ)
    (m : ι → ℤ) (hph : ∀ j, P.phase x t j = 2 * Real.pi * ((m j : ℝ) + c)) :
    ‖P.pairing x t‖ = 1 := by
  have hj : ∀ j, Packet.phasor (P.phase x t j) = Packet.phasor (2 * Real.pi * c) := by
    intro j
    rw [hph j, Packet.phasor, Packet.phasor]
    have e : (Complex.I * ((2 * Real.pi * ((m j : ℝ) + c) : ℝ) : ℂ)) =
        (m j : ℂ) * (2 * Real.pi * Complex.I) + Complex.I * ((2 * Real.pi * c : ℝ) : ℂ) := by
      push_cast; ring
    rw [e, Complex.exp_add, Complex.exp_int_mul_two_pi_mul_I, one_mul]
  simp only [Packet.pairing, hj, integral_smul_const, P.shares_one hQ, one_smul,
    Packet.phasor_norm]

/-- **IS-5 (i), time.** Every packet whose frequencies all lie in `g (ℤ + c)` (one common
offset `c`) is, at the delay `2π/g`, indistinguishable from itself at every `η < 1`. -/
theorem commensurate_return (P : Packet μ) (hQ : 0 < P.Q) {g c : ℝ} (hg : 0 < g)
    (m : ι → ℤ) (hω : ∀ j, P.ω j = g * ((m j : ℝ) + c)) :
    ‖P.pairing 0 (2 * Real.pi / g)‖ = 1 := by
  apply pairing_norm_one_of_phases P hQ 0 _ (-c) (fun j => -(m j))
  intro j
  simp only [Packet.phase, inner_zero_right, zero_sub, hω]
  push_cast
  field_simp; ring

/-- **IS-5 (ii), the turn.** Every packet whose indices under a displacement of path length `r`
per unit of `α` all lie in `ℤ + c` is, after one turn `2π r`, indistinguishable from
itself. -/
theorem turn_return (P : Packet μ) (hQ : 0 < P.Q) {r c : ℝ} (hr : 0 < r) (u : Space)
    (hu : ‖u‖ = 1) (n : ι → ℤ) (hk : ∀ j, P.k j = (((n j : ℝ) + c) / r) • u) :
    ‖P.pairing ((2 * Real.pi * r) • u) 0‖ = 1 := by
  apply pairing_norm_one_of_phases P hQ _ 0 c n
  intro j
  simp only [Packet.phase, hk, real_inner_smul_left, real_inner_smul_right,
    real_inner_self_eq_norm_sq, hu, mul_zero, sub_zero]
  field_simp

/-! ## IS-6: on the three-sphere's spectrum the frequency rises faster than the index -/

/-- For every `0 ≤ a < b`: `b − a < √(b(b+2)) − √(a(a+2))`. -/
theorem sphere_secant_gt {a b : ℝ} (ha : 0 ≤ a) (hab : a < b) :
    b - a < Real.sqrt (b * (b + 2)) - Real.sqrt (a * (a + 2)) := by
  have hb : 0 < b := lt_of_le_of_lt ha hab
  set u := Real.sqrt (a * (a + 2)) with hu_def
  set v := Real.sqrt (b * (b + 2)) with hv_def
  have hu2 : u ^ 2 = a * (a + 2) := Real.sq_sqrt (by positivity)
  have hv2 : v ^ 2 = b * (b + 2) := Real.sq_sqrt (by positivity)
  have hu0 : 0 ≤ u := Real.sqrt_nonneg _
  have hv0 : 0 ≤ v := Real.sqrt_nonneg _
  have hu1 : u < a + 1 := by nlinarith
  have hv1 : v < b + 1 := by nlinarith
  have key : (v - u) * (v + u) = (b - a) * (a + b + 2) := by linear_combination hv2 - hu2
  by_contra hcon0
  have hcon : v - u ≤ b - a := not_lt.mp hcon0
  have h1 : (v - u) * (v + u) ≤ (b - a) * (v + u) :=
    mul_le_mul_of_nonneg_right hcon (by linarith)
  have h2 : 0 < (b - a) * (a + b + 2 - v - u) :=
    mul_pos (sub_pos.mpr hab) (by linarith)
  nlinarith

/-! ## axis_separation's fourth coordinate: the per-axis bound does not see the conversion -/

/-- The algebraic core: a coordinate `x = v t` gives the displacement `v Δt` and the gradient
norm `K / v²`; the bound's right side `z² K` is the same for every `v ≠ 0`. -/
theorem axis_scale_free {v z K : ℝ} (hv : v ≠ 0) : (v * z) ^ 2 * (K / v ^ 2) = z ^ 2 * K := by
  field_simp

/-! ## Carried in from CHECK-DERIVE-ISPEED (`CheckIspeed.lean`, the checker's file): the
hypotheses can be met (no statement is empty). Statements and proofs as the checker wrote them;
only the namespace is this file's. -/

/-- A two-mode packet: modes `j = 0, 1` with index and frequency `j + 1`, amplitude 1 each, along the
first unit vector `u₀` of `Space`. -/
noncomputable def u₀ : Space := EuclideanSpace.single 0 1

theorem u₀_norm : ‖u₀‖ = 1 := by simp [u₀]

noncomputable def twoMode : Packet (Measure.count : Measure (Fin 2)) where
  b := fun _ => 1
  k := fun j => (((j : ℕ) : ℝ) + 1) • u₀
  ω := fun j => ((j : ℕ) : ℝ) + 1
  measurable_b := measurable_of_finite _
  measurable_projection := fun _ => measurable_of_finite _
  measurable_ω := measurable_of_finite _
  nonneg_ω := fun j => by positivity
  action_finite := Integrable.of_finite
  energy_finite := Integrable.of_finite

theorem twoMode_Q : twoMode.Q = 2 := by
  simp [Packet.Q, twoMode]

theorem twoMode_E : twoMode.E = 3 := by
  simp [Packet.E, twoMode, integral_count, Fin.sum_univ_two]
  norm_num

theorem twoMode_share (j : Fin 2) : twoMode.share j = 1 / 2 := by
  rw [Packet.share, twoMode_Q]
  simp [twoMode]

theorem twoMode_phase (j : Fin 2) :
    twoMode.phase (Real.pi • u₀) 0 j = (((j : ℕ) : ℝ) + 1) * Real.pi := by
  simp [Packet.phase, twoMode, real_inner_smul_left, real_inner_smul_right, u₀_norm]
  ring

theorem twoMode_pairing_pi : twoMode.pairing (Real.pi • u₀) 0 = 0 := by
  rw [Packet.pairing, integral_count, Fin.sum_univ_two, twoMode_share, twoMode_share,
    twoMode_phase, twoMode_phase, Packet.phasor, Packet.phasor]
  have h1 : Complex.exp (Complex.I * ((((((0 : Fin 2) : ℕ) : ℝ) + 1) * Real.pi : ℝ) : ℂ)) = -1 := by
    rw [show Complex.I * ((((((0 : Fin 2) : ℕ) : ℝ) + 1) * Real.pi : ℝ) : ℂ) = Real.pi * Complex.I by
      push_cast; simp; ring]
    exact Complex.exp_pi_mul_I
  have h2 : Complex.exp (Complex.I * ((((((1 : Fin 2) : ℕ) : ℝ) + 1) * Real.pi : ℝ) : ℂ)) = 1 := by
    rw [show Complex.I * ((((((1 : Fin 2) : ℕ) : ℝ) + 1) * Real.pi : ℝ) : ℂ) = 2 * Real.pi * Complex.I by
      push_cast; simp; ring]
    exact Complex.exp_two_pi_mul_I
  rw [h1, h2]
  simp

/-- **Not empty: `internal_combined_floor`.** Every hypothesis is met at once (d = r = M = 1, indices and
frequencies 1 and 2, η = 0, s = π, t = 0). -/
theorem internal_combined_floor_hyps_met :
    ∃ (d r M η s t : ℝ) (n lam : Fin 2 → ℝ), 0 < d ∧ 0 < r ∧ 0 < M ∧ ‖u₀‖ = 1 ∧
      (∀ j, twoMode.k j = (n j / (r * M)) • u₀) ∧ (∀ j, twoMode.ω j = d * Real.sqrt (lam j) / r) ∧
      (∀ j, |n j| ≤ M * Real.sqrt (lam j)) ∧ 0 < twoMode.Q ∧ 0 < twoMode.E ∧ η < 1 ∧
      ‖twoMode.pairing (s • u₀) t‖ ≤ η := by
  refine ⟨1, 1, 1, 0, Real.pi, 0, fun j => ((j : ℕ) : ℝ) + 1, fun j => (((j : ℕ) : ℝ) + 1) ^ 2,
    one_pos, one_pos, one_pos, u₀_norm, ?_, ?_, ?_, ?_, ?_, by norm_num, ?_⟩
  · intro j; simp [twoMode]
  · intro j; simp [twoMode, Real.sqrt_sq (by positivity : (0:ℝ) ≤ ((j : ℕ) : ℝ) + 1)]
  · intro j; rw [Real.sqrt_sq (by positivity), abs_of_pos (by positivity)]; simp
  · rw [twoMode_Q]; norm_num
  · rw [twoMode_E]; norm_num
  · rw [twoMode_pairing_pi]; simp

/-- The integer index of each mode. -/
def mInt (j : Fin 2) : ℤ := (j : ℕ) + 1

/-- **Not empty: the one-direction, return and turn statements.** The same packet meets
`one_direction_*` (d = 1), `commensurate_return` (g = 1, c = 0) and `turn_return` (r = 1, c = 0). -/
theorem one_direction_return_hyps_met :
    (∀ j, twoMode.k j = (twoMode.ω j / 1) • u₀) ∧
    (∀ j, twoMode.ω j = 1 * ((mInt j : ℝ) + 0)) ∧
    (∀ j, twoMode.k j = (((mInt j : ℝ) + 0) / 1) • u₀) ∧ 0 < twoMode.Q := by
  refine ⟨fun j => by simp [twoMode], fun j => by simp [twoMode, mInt], fun j => by simp [twoMode, mInt], ?_⟩
  rw [twoMode_Q]; norm_num

end MinimumScale.MS.IspeedScratch

#print axioms MinimumScale.MS.IspeedScratch.killing_bound
#print axioms MinimumScale.MS.IspeedScratch.internal_readInside
#print axioms MinimumScale.MS.IspeedScratch.internal_combined_floor
#print axioms MinimumScale.MS.IspeedScratch.one_direction_phase
#print axioms MinimumScale.MS.IspeedScratch.one_direction_pairing
#print axioms MinimumScale.MS.IspeedScratch.one_direction_space_time
#print axioms MinimumScale.MS.IspeedScratch.one_direction_least
#print axioms MinimumScale.MS.IspeedScratch.one_direction_attained
#print axioms MinimumScale.MS.IspeedScratch.pairing_norm_one_of_phases
#print axioms MinimumScale.MS.IspeedScratch.commensurate_return
#print axioms MinimumScale.MS.IspeedScratch.turn_return
#print axioms MinimumScale.MS.IspeedScratch.sphere_secant_gt
#print axioms MinimumScale.MS.IspeedScratch.axis_scale_free
#print axioms MinimumScale.MS.IspeedScratch.twoMode_pairing_pi
#print axioms MinimumScale.MS.IspeedScratch.internal_combined_floor_hyps_met
#print axioms MinimumScale.MS.IspeedScratch.one_direction_return_hyps_met
