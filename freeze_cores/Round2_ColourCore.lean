import Mathlib

/-!
# FREEZE-PREP-2: c6 (i) and (ii) of DERIVE-COLOUR-C6 proposed for the freeze (statements only)

Proposed by FREEZE-PREP-2, Sunday 6 December 2026, for the project manager's decision (step T3).
Each statement is written exactly as the corrected derivation
`docs\space-colour\derive\DERIVE-COLOUR-C6.md` (section 8, after FIX-DERIVE-COLOUR-C6; its
section 7 item 1: "T3 may freeze c6 (i) and (ii) as section 8 states them (the Lean statements
unchanged)") and its check `CHECK-COLOUR-C6.md` give it; every proof is `sorry`. The five
definitions are section 8's, word for word (= the fix's copy
`LEAN\patterns_codex2\fix_colour_c6\DeriveColourC6.lean`, lines 124 to 142).
Mathlib only. Compiled with `lake env lean` (no build).

c6 (iii) `turns_of_geometry` is frozen in words now; its Lean statement is to state after
`object-geometry` a2 (section 8): not here.
-/

set_option linter.unusedVariables false

open scoped BigOperators

namespace Round2Colour

/-- The harmonic of index b on a loop with half-shift ε: m = b + ε (ε = 1/2: the twisted loop,
return −1; ε = 0: the periodic loop, return +1). -/
def harm (ε : ℝ) (b : ℤ) : ℝ := (b : ℝ) + ε

/-- The signed reading J = Σ m·n_m over a finite set of lines with canonical actions n. -/
def readJ (ε : ℝ) (S : Finset ℤ) (n : ℤ → ℝ) : ℝ := ∑ b ∈ S, harm ε b * n b

/-- The energy over the loop's rate, E/ν = Σ |m|·n_m. -/
def readE (ε : ℝ) (S : Finset ℤ) (n : ℤ → ℝ) : ℝ := ∑ b ∈ S, |harm ε b| * n b

/-- A finite wave: nonnegative actions on lines with nonzero harmonic (zero mean). -/
def Wave (ε : ℝ) (S : Finset ℤ) (n : ℤ → ℝ) : Prop := ∀ b ∈ S, 0 ≤ n b ∧ harm ε b ≠ 0

/-- The targets of `select_form(colour)` that are mathematics on the Form. -/
structure ColourTargets (ε : ℝ) : Prop where
  bound : ∀ S n, Wave ε S n → |readJ ε S n| ≤ readE ε S n
  reversal : ∃ ρ : ℤ → ℤ, Function.Involutive ρ ∧ ∀ b, harm ε (ρ b) = -harm ε b
  signs : ∀ j : ℝ, ∃ S n, Wave ε S n ∧ readJ ε S n = j
  occupiedZero : ∃ S n, Wave ε S n ∧ readJ ε S n = 0 ∧ 0 < readE ε S n

/-- c6 (ii) `closed_cycle_lattice`: the cycle with rates (α, β, γ) returns every band of the
twisted loop exactly when α, γ ∈ ℤ and β − (α + γ)/2 ∈ ℤ. (Proved:
`DeriveColourC6.closed_cycle_lattice`.) -/
theorem closed_cycle_lattice (α β γ : ℝ) :
    (∀ b : ℤ, ∃ k : ℤ, α * ((b : ℝ) + 1/2) + β + γ * |(b : ℝ) + 1/2| = k) ↔
    ∃ a c k : ℤ, α = a ∧ γ = c ∧ β = k + ((a : ℝ) + c) / 2 := by
  sorry

/-- c6 (i) `select_form_colour` (C30's words): (i) every real loop meets the colour targets that
are mathematics on the Form; (ii) on the circuit with its own return (on TRIP-SIGN when the return
is −1), in one unit s ≠ 0, a wave with zero reading closes exactly when the return is +1; (iii) two
loops have one harmonic set exactly when their half-shifts differ by a whole number. (Proved:
`DeriveColourC6.select_form_colour`.) -/
theorem select_form_colour :
    (∀ ε : ℝ, (∃ k : ℤ, 2 * ε = k) → ColourTargets ε) ∧
    (∀ ε s : ℝ, s ≠ 0 → ((∃ k : ℤ, (0 : ℝ) = ((k : ℝ) - ε) * s) ↔ ∃ k : ℤ, ε = k)) ∧
    (∀ ε ε' : ℝ, Set.range (harm ε) = Set.range (harm ε') ↔ ∃ k : ℤ, ε' - ε = k) := by
  sorry

end Round2Colour
