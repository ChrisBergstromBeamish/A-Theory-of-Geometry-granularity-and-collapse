import MinimumScale.Pairing
import MinimumScale.Geometric
import MinimumScale.LeastStep

/-! # FREEZE-PREP-3 core `Round3_IspeedCore.lean` (statements only; every proof is `sorry`)

Proposed by FREEZE-PREP-3, Sunday 6 December 2026, for the project manager's decision (step T3).
DERIVE-ISPEED (object-granularity), cards c5-1 (`internal_readInside` with `killing_bound`), c5-2, c5-3, c5-4 as corrected by FIX-DERIVE-ISPEED (section 12). U-2 and `internal_combined_floor` are calls, not cards. Source: the fixed scratch DeriveIspeed.lean.
Source file: `LEAN/patterns_codex2/derive_ispeed/DeriveIspeed.lean`; each statement below is its text, character for character; the
definitions, `open` and `variable` lines the statements rest on are the source's. Compile with
`lake -d LEAN/patterns env lean` (no build). -/

set_option linter.unusedVariables false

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
  sorry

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
  sorry

/-! ## IS-4: a wave that moves one way at speed d is carried rigidly; its least length is exactly
d times its least time step, at every threshold -/

theorem one_direction_phase (P : Packet μ) {d : ℝ} (hd : 0 < d) (u : Space) (hu : ‖u‖ = 1)
    (hk : ∀ j, P.k j = (P.ω j / d) • u) (s t : ℝ) (j : ι) :
    P.phase (s • u) t j = P.phase ((s - d * t) • u) 0 j := by
  sorry

/-- **IS-4 (i).** Displacing by `s` and delaying by `t` is displacing by `s − d t`. -/
theorem one_direction_pairing (P : Packet μ) {d : ℝ} (hd : 0 < d) (u : Space) (hu : ‖u‖ = 1)
    (hk : ∀ j, P.k j = (P.ω j / d) • u) (s t : ℝ) :
    P.pairing (s • u) t = P.pairing ((s - d * t) • u) 0 := by
  sorry

/-- **IS-4 (ii).** The pure displacement `s` and the pure delay `−s/d` give one overlap. -/
theorem one_direction_space_time (P : Packet μ) {d : ℝ} (hd : 0 < d) (u : Space) (hu : ‖u‖ = 1)
    (hk : ∀ j, P.k j = (P.ω j / d) • u) (s : ℝ) :
    P.pairing (s • u) 0 = P.pairing 0 (-s / d) := by
  sorry

/-- **IS-4 (iii), the floors.** For every threshold and every `L`: every passing pure
displacement is at least `L` long exactly when every passing pure delay is at least `L / d`. -/
theorem one_direction_least (P : Packet μ) {d : ℝ} (hd : 0 < d) (u : Space) (hu : ‖u‖ = 1)
    (hk : ∀ j, P.k j = (P.ω j / d) • u) (η L : ℝ) :
    (∀ s : ℝ, ‖P.pairing (s • u) 0‖ ≤ η → L ≤ |s|) ↔
    (∀ t : ℝ, ‖P.pairing 0 t‖ ≤ η → L / d ≤ |t|) := by
  sorry

/-- **IS-4 (iv), attainment.** A pure displacement of length `L` passes exactly when a pure
delay of length `L / d` passes. -/
theorem one_direction_attained (P : Packet μ) {d : ℝ} (hd : 0 < d) (u : Space) (hu : ‖u‖ = 1)
    (hk : ∀ j, P.k j = (P.ω j / d) • u) (η L : ℝ) :
    (∃ s : ℝ, |s| = L ∧ ‖P.pairing (s • u) 0‖ ≤ η) ↔
    (∃ t : ℝ, |t| = L / d ∧ ‖P.pairing 0 t‖ ≤ η) := by
  sorry

/-! ## IS-5: the wave meets its own past and future again -/

/-- Phases all in `2π(ℤ + c)`: the overlap has modulus one. -/
theorem pairing_norm_one_of_phases (P : Packet μ) (hQ : 0 < P.Q) (x : Space) (t c : ℝ)
    (m : ι → ℤ) (hph : ∀ j, P.phase x t j = 2 * Real.pi * ((m j : ℝ) + c)) :
    ‖P.pairing x t‖ = 1 := by
  sorry

/-- **IS-5 (i), time.** Every packet whose frequencies all lie in `g (ℤ + c)` (one common
offset `c`) is, at the delay `2π/g`, indistinguishable from itself at every `η < 1`. -/
theorem commensurate_return (P : Packet μ) (hQ : 0 < P.Q) {g c : ℝ} (hg : 0 < g)
    (m : ι → ℤ) (hω : ∀ j, P.ω j = g * ((m j : ℝ) + c)) :
    ‖P.pairing 0 (2 * Real.pi / g)‖ = 1 := by
  sorry

/-- **IS-5 (ii), the turn.** Every packet whose indices under a displacement of path length `r`
per unit of `α` all lie in `ℤ + c` is, after one turn `2π r`, indistinguishable from
itself. -/
theorem turn_return (P : Packet μ) (hQ : 0 < P.Q) {r c : ℝ} (hr : 0 < r) (u : Space)
    (hu : ‖u‖ = 1) (n : ι → ℤ) (hk : ∀ j, P.k j = (((n j : ℝ) + c) / r) • u) :
    ‖P.pairing ((2 * Real.pi * r) • u) 0‖ = 1 := by
  sorry

/-! ## IS-6: on the three-sphere's spectrum the frequency rises faster than the index -/

/-- For every `0 ≤ a < b`: `b − a < √(b(b+2)) − √(a(a+2))`. -/
theorem sphere_secant_gt {a b : ℝ} (ha : 0 ≤ a) (hab : a < b) :
    b - a < Real.sqrt (b * (b + 2)) - Real.sqrt (a * (a + 2)) := by
  sorry

/-! ## axis_separation's fourth coordinate: the per-axis bound does not see the conversion -/

/-! ## Carried in from CHECK-DERIVE-ISPEED (`CheckIspeed.lean`, the checker's file): the
hypotheses can be met (no statement is empty). Statements and proofs as the checker wrote them;
only the namespace is this file's. -/

end MinimumScale.MS.IspeedScratch
