import Mathlib

/-! # FREEZE-PREP-3 core `Round3_LocalFactorCore.lean` (statements only; every proof is `sorry`)

Proposed by FREEZE-PREP-3, Sunday 6 December 2026, for the project manager's decision (step T3).
DERIVE-LOCAL-FACTOR (force-electrostatic-overlap), cards LF-2 and LF-4 (its seven declarations, correction 21) as corrected by FIX-DERIVE-LOCAL-FACTOR; the fix added no card. Source: the fixed scratch DeriveLocalFactor.lean.
Source file: `LEAN/patterns_codex2/fix_local_factor/DeriveLocalFactor.lean`; each statement below is its text, character for character; the
definitions, `open` and `variable` lines the statements rest on are the source's. Compile with
`lake -d LEAN/patterns_codex2 env lean` (no build). -/

set_option linter.unusedVariables false

/-!
# DERIVE-LOCAL-FACTOR scratch (force-electrostatic-overlap, list (a) item a5)

Scratch only: compiled with `lake -d LEAN\patterns env lean`, never built into a root.
Two general statements, each over its whole class:

* LF-2 `offset_zero_on_region_iff_factor_const`: for every factor that is a function of place,
  every share on every finite set of places in a region has its centre of odds at its own centre
  exactly when the factor is the same at every place of the region (every real vector space of places).
* LF-4, the declarations `phase_keeps`, `mirror_reverses`, `like_pair`, `mirror_pair`,
  `circular_iff_no_mirror_cross`, `circular_floor`, `circular_mirror_no_interference` (no declaration
  is named `charge_pair_cross_terms`; the card's name stands for these together): on one mode of the
  electric space K_Q, the joint of a state with a phase-shifted copy (like charge) and with the mirror
  of a phase-shifted copy (opposite charge), their charge and energy, exactly, for every state,
  amplitudes and phase; the mirror cross terms vanish at every phase exactly on the circular states.

Fix round (FIX-DERIVE-LOCAL-FACTOR, 6 December 2026): docstrings corrected (the card's name; `Kc` is
ω·K(m)); carried from the check's `CheckLocalFactor.lean` (CHECK-DERIVE-LOCAL-FACTOR), each general in
its class and a step inside a result, not a card: `reversal_ratio_common_iff` (LF-3 (i)) and
`mixed_part_sign` (objection 20); and the check's two members of LF-2, as LF-2's tests. No statement
of the first version changed.

Variables of LF-4: `u = ω·A` (the amplitude scaled by the mode's angular frequency) and `B` (the
velocity), so that the free motion over a phase φ is the rotation u' = u cos φ + B sin φ,
B' = B cos φ − u sin φ in each component; `Jn u B = u₁B₂ − u₂B₁` is ω J/μ and
`En u B = |B|² + |u|²` is 2E/μ, for the mode's constants μ, ω > 0.
-/

open Finset Real

namespace DeriveLocalFactor

/-! ## LF-2 -/

section Offset

variable {E : Type*} [AddCommGroup E] [Module ℝ E]

/-- F-2's centre of the odds: the centre of the places weighted by share times factor. -/
noncomputable def oddsCentre {ι : Type*} [Fintype ι] (p v : ι → ℝ) (x : ι → E) : E :=
  (∑ i, p i * v i)⁻¹ • ∑ i, (p i * v i) • x i

/-- F-2's own centre of the wave: the centre of the places weighted by the share alone. -/
noncomputable def ownCentre {ι : Type*} [Fintype ι] (p : ι → ℝ) (x : ι → E) : E :=
  (∑ i, p i)⁻¹ • ∑ i, p i • x i

/-- **LF-2.** For every real vector space of places, every factor `w` that is positive on a region
`V`: every share on every finite set of places in `V` (shares ≥ 0, total > 0) has its centre of odds
at its own centre, exactly when `w` takes one value at every place of `V`. -/
theorem offset_zero_on_region_iff_factor_const (w : E → ℝ) (V : Set E)
    (hpos : ∀ y ∈ V, 0 < w y) :
    (∀ (ι : Type) [Fintype ι] (p : ι → ℝ) (x : ι → E),
        (∀ i, 0 ≤ p i) → (∀ i, x i ∈ V) → 0 < ∑ i, p i →
        oddsCentre p (fun i => w (x i)) x = ownCentre p x) ↔
      ∀ y ∈ V, ∀ z ∈ V, w y = w z := by
  sorry

end Offset

/-! ## LF-4: the charge and energy of two charges on one mode of K_Q -/

section Cancel

/-- ω·J/μ of one mode, in the variables u = ω·A and B. -/
def Jn (u1 u2 B1 B2 : ℝ) : ℝ := u1 * B2 - u2 * B1

/-- 2E/μ of one mode, in the variables u = ω·A and B. -/
def En (u1 u2 B1 B2 : ℝ) : ℝ := B1 ^ 2 + B2 ^ 2 + u1 ^ 2 + u2 ^ 2

/-- The mirror cross coefficient for the charge, (u₁u₂ + B₁B₂) = ω·K(m) in the derivation's
notation: K(m) = ω A₁A₂ + B₁B₂/ω = (u₁u₂ + B₁B₂)/ω. -/
def Kc (u1 u2 B1 B2 : ℝ) : ℝ := u1 * u2 + B1 * B2

/-- The mirror cross coefficient for the energy, Q(m) = B₁² − B₂² + ω²(A₁² − A₂²). -/
def Qc (u1 u2 B1 B2 : ℝ) : ℝ := B1 ^ 2 - B2 ^ 2 + u1 ^ 2 - u2 ^ 2

/-- The free motion over a phase keeps the charge and the energy of the mode. -/
theorem phase_keeps (u1 u2 B1 B2 φ : ℝ) :
    Jn (u1 * cos φ + B1 * sin φ) (u2 * cos φ + B2 * sin φ)
        (B1 * cos φ - u1 * sin φ) (B2 * cos φ - u2 * sin φ) = Jn u1 u2 B1 B2 ∧
    En (u1 * cos φ + B1 * sin φ) (u2 * cos φ + B2 * sin φ)
        (B1 * cos φ - u1 * sin φ) (B2 * cos φ - u2 * sin φ) = En u1 u2 B1 B2 := by
  sorry

/-- The mirror reverses the charge and keeps the energy. -/
theorem mirror_reverses (u1 u2 B1 B2 : ℝ) :
    Jn u1 (-u2) B1 (-B2) = -Jn u1 u2 B1 B2 ∧ En u1 (-u2) B1 (-B2) = En u1 u2 B1 B2 := by
  sorry

/-- **LF-4 (i), like charges.** A state and `b` times its copy a phase φ later, with `a` times the
state: charge and energy are (a² + b² + 2ab cos φ) times the state's, for every state, a, b, φ. -/
theorem like_pair (u1 u2 B1 B2 a b φ : ℝ) :
    Jn (a * u1 + b * (u1 * cos φ + B1 * sin φ)) (a * u2 + b * (u2 * cos φ + B2 * sin φ))
        (a * B1 + b * (B1 * cos φ - u1 * sin φ)) (a * B2 + b * (B2 * cos φ - u2 * sin φ))
      = (a ^ 2 + b ^ 2 + 2 * a * b * cos φ) * Jn u1 u2 B1 B2 ∧
    En (a * u1 + b * (u1 * cos φ + B1 * sin φ)) (a * u2 + b * (u2 * cos φ + B2 * sin φ))
        (a * B1 + b * (B1 * cos φ - u1 * sin φ)) (a * B2 + b * (B2 * cos φ - u2 * sin φ))
      = (a ^ 2 + b ^ 2 + 2 * a * b * cos φ) * En u1 u2 B1 B2 := by
  sorry

/-- **LF-4 (ii), opposite charges.** A state and `b` times the mirror of its copy a phase φ later,
with `a` times the state: the charge is (a² − b²) times the state's plus 2ab·Kc·sin φ, the energy
(a² + b²) times the state's plus 2ab·Qc·cos φ, for every state, a, b, φ. -/
theorem mirror_pair (u1 u2 B1 B2 a b φ : ℝ) :
    Jn (a * u1 + b * (u1 * cos φ + B1 * sin φ)) (a * u2 + b * (-(u2 * cos φ + B2 * sin φ)))
        (a * B1 + b * (B1 * cos φ - u1 * sin φ)) (a * B2 + b * (-(B2 * cos φ - u2 * sin φ)))
      = (a ^ 2 - b ^ 2) * Jn u1 u2 B1 B2 + 2 * a * b * Kc u1 u2 B1 B2 * sin φ ∧
    En (a * u1 + b * (u1 * cos φ + B1 * sin φ)) (a * u2 + b * (-(u2 * cos φ + B2 * sin φ)))
        (a * B1 + b * (B1 * cos φ - u1 * sin φ)) (a * B2 + b * (-(B2 * cos φ - u2 * sin φ)))
      = (a ^ 2 + b ^ 2) * En u1 u2 B1 B2 + 2 * a * b * Qc u1 u2 B1 B2 * cos φ := by
  sorry

/-- **LF-4 (iii).** Both mirror cross coefficients vanish exactly on the circular states,
B = (−u₂, u₁) or B = (u₂, −u₁) (B = ±ω·R₉₀·A), the states on which ω|J| = E. -/
theorem circular_iff_no_mirror_cross (u1 u2 B1 B2 : ℝ) :
    (Kc u1 u2 B1 B2 = 0 ∧ Qc u1 u2 B1 B2 = 0) ↔
      ((B1 = -u2 ∧ B2 = u1) ∨ (B1 = u2 ∧ B2 = -u1)) := by
  sorry

/-- On the circular states, ω|J| = E: in these variables |Jn| · 2 = En. -/
theorem circular_floor (u1 u2 : ℝ) :
    2 * Jn u1 u2 (-u2) u1 = En u1 u2 (-u2) u1 ∧ 2 * Jn u1 u2 u2 (-u1) = -En u1 u2 u2 (-u1) := by
  sorry

/-- **LF-4 (iv), the cancellation (msg_926) at every phase.** For every circular state, every a, b
and every phase φ, a times the state joined with b times the mirror of its copy a phase φ later has
charge (a² − b²) times the state's and energy (a² + b²) times the state's: no cross term at all. -/
theorem circular_mirror_no_interference (u1 u2 B1 B2 a b φ : ℝ)
    (hc : (B1 = -u2 ∧ B2 = u1) ∨ (B1 = u2 ∧ B2 = -u1)) :
    Jn (a * u1 + b * (u1 * cos φ + B1 * sin φ)) (a * u2 + b * (-(u2 * cos φ + B2 * sin φ)))
        (a * B1 + b * (B1 * cos φ - u1 * sin φ)) (a * B2 + b * (-(B2 * cos φ - u2 * sin φ)))
      = (a ^ 2 - b ^ 2) * Jn u1 u2 B1 B2 ∧
    En (a * u1 + b * (u1 * cos φ + B1 * sin φ)) (a * u2 + b * (-(u2 * cos φ + B2 * sin φ)))
        (a * B1 + b * (B1 * cos φ - u1 * sin φ)) (a * B2 + b * (-(B2 * cos φ - u2 * sin φ)))
      = (a ^ 2 + b ^ 2) * En u1 u2 B1 B2 := by
  sorry

end Cancel

/-! ## Carried from the check (CHECK-DERIVE-LOCAL-FACTOR, `CheckLocalFactor.lean` and
`DeriveLocalFactor_members.lean` in `LEAN\patterns_codex2\check_local_factor\`) -/

section Carried

end Carried

end DeriveLocalFactor
