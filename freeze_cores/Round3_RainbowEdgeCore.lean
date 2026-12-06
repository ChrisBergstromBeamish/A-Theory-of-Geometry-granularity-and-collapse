import Mathlib

/-! # FREEZE-PREP-3 core `Round3_RainbowEdgeCore.lean` (statements only; every proof is `sorry`)

Proposed by FREEZE-PREP-3, Sunday 6 December 2026, for the project manager's decision (step T3).
DERIVE-RAINBOW-EDGE (gr-doc11-beyond), card RE-1 `own_surface_along_quantum_path` with conjunct (E) in K1's form, and K1 to K4 (CHECK-DERIVE-RAINBOW-EDGE), as carried by FIX-DERIVE-RAINBOW-EDGE. K2' (a member with chosen numbers) is not here. Source: the fixed scratch RainbowEdge.lean.
Source file: `LEAN/patterns_codex2/fix_rainbow_edge/RainbowEdge.lean`; each statement below is its text, character for character; the
definitions, `open` and `variable` lines the statements rest on are the source's. Compile with
`lake -d LEAN/patterns_codex2 env lean` (no build). -/

set_option linter.unusedVariables false

/-
DERIVE-RAINBOW-EDGE (6 December 2026), item a4 of `gr-doc11-beyond`. Scratch Lean, Mathlib only.

Report: theory_repo/docs/gr-doc11-beyond/derive/DERIVE-RAINBOW-EDGE.md. Compiled with
`lake env lean derive_rainbow_edge/RainbowEdge.lean`, run from `LEAN\patterns_codex2\`
(no `lake build`). Nothing here is in a library.

FIX-DERIVE-RAINBOW-EDGE (6 December 2026), after the independent check
CHECK-DERIVE-RAINBOW-EDGE (`theory_repo/docs/gr-doc11-beyond/reviews/CHECK-DERIVE-RAINBOW-EDGE.md`):
* the check's Lean (`LEAN\patterns_codex2\check_rainbow_edge\RainbowEdgeCheck.lean`,
  namespace `RainbowEdgeCheck`) is carried in, statement and proof word for word, in namespace
  `RainbowEdge`: K1 `receding_chain_iff_lower_bound` (Step 5′), and, cited and not part of card
  RE-1, K2 `never_on_iff_strictly_inside`, K2′ `never_on_ne_strictly_inside_without_continuity`,
  K3 `own_surfaces_same_iff`, K4 `inside_sets_same_iff`;
* conjunct (E) of the headline `own_surface_along_quantum_path` takes K1's exact form (the check's
  correction C20): no continuity, both directions, and the strictly falling chain;
* the docstring of Step 4 (b) says what its statement gives: the energy factor tends to infinity
  (`Tendsto γ l atTop`; corrections C10 to C13);
* the docstrings of Step 5 and of the headline no longer say "on every path with an amount inside"
  (corrections C14 to C19).
The state before this fix is `RainbowEdge.lean.before_fix` beside the deriver's file. This version
was compiled as a copy, `lake env lean fix_rainbow_edge/RainbowEdge.lean`, from the same folder.

What it carries: the own surface of every observer an outgoing quantum is with, along the
quantum's path, for every chain of such observers (on platforms or in any motion below C), every
arrangement (the statements are made at each moment and place, as given), every path. Every
definition below is restated from the library file named in its docstring. No body, centre, number
of bodies, shape, chosen clock, power or region is named. There is no difference between inside and
outside L: no hypothesis and no conclusion names L.

Labels in the docstrings: DEFINITION (an axiom of the axioms page, or a name for a formula),
DERIVED (on file, with its place), HINT (the author's words), IMPORT, UNTRACED, HYPOTHESIS,
mathematics.
-/

open Filter Topology Set

namespace RainbowEdge

/-- `lengthOf G C m = 2·G·m/C²`, restated from `Proofs.General.CausalBoundary.lengthOf`
(gemini `Proofs/General/CausalBoundary.lean`, line 138: `2 * S.G * m / S.c ^ 2`), with the
setting's `S.G` and `S.c` written as the reals `G` and `C`. DEFINITION. -/
noncomputable def lengthOf (G C m : ℝ) : ℝ := 2 * G * m / C ^ 2

/-- A's ratio at a place: `Q = 2·G·𝓜_in/(C²·R)`, the length of the amount inside the surface of
equal clock rate through the place, in A's units, over that surface's area radius `R`. A name for a
formula (DEFINITION); no law enters it. -/
noncomputable def ratioA (G C Min R : ℝ) : ℝ := 2 * G * Min / (C ^ 2 * R)

/-- **Step 5′ (K1 of the check). The receding chain exists exactly when `min(f, Q)` has a positive
lower bound on the stretch; and then a strictly falling chain exists.** No continuity is needed.

Carried in by FIX-DERIVE-RAINBOW-EDGE, statement and proof word for word, from
`RainbowEdgeCheck.receding_chain_iff_lower_bound` (CHECK-DERIVE-RAINBOW-EDGE,
`LEAN\patterns_codex2\check_rainbow_edge\RainbowEdgeCheck.lean`, its (K1)). It is
conjunct (E) of the headline (the check's correction C20). Over every real function and every
stretch `[a, b]`: GENERAL. -/
theorem receding_chain_iff_lower_bound (fx Qx : ℝ → ℝ) (a b : ℝ) (hab : a ≤ b) :
    ((∃ φ : ℝ → ℝ, AntitoneOn φ (Icc a b) ∧
        ∀ s ∈ Icc a b, 0 < φ s ∧ φ s ≤ fx s ∧ φ s < Qx s) ↔
      ∃ c : ℝ, 0 < c ∧ ∀ s ∈ Icc a b, c ≤ fx s ∧ c ≤ Qx s) ∧
    ((∃ c : ℝ, 0 < c ∧ ∀ s ∈ Icc a b, c ≤ fx s ∧ c ≤ Qx s) →
      ∃ φ : ℝ → ℝ, StrictAntiOn φ (Icc a b) ∧
        ∀ s ∈ Icc a b, 0 < φ s ∧ φ s ≤ fx s ∧ φ s < Qx s) := by
  sorry

/-- **DERIVE-RAINBOW-EDGE, the one general statement** (card RE-1, name proposed for the freeze:
`own_surface_along_quantum_path`). Steps 1 to 6, together, for every `G > 0` and `C > 0`:
(T) the threshold; (N) the nesting; (I) the change exactly with `I = W − ln(γ'/γ)`; (S) the strict
growth; (P) the passage on a path; (L) never reaching it toward infinite distance, and the chains
that end outside; (E) the receding chain exactly on the stretches along which `min(f, Q)` has a
positive lower bound, and then a strictly falling one (Step 5′, K1 of the check; correction C20; no
continuity); (A) the place of A's own surface and the observers there. -/
theorem own_surface_along_quantum_path (G C : ℝ) (hG : 0 < G) (hC : 0 < C) :
    -- (T)
    (∀ φ Min R : ℝ, 0 < φ → 0 < R →
      (R ≤ lengthOf G C (Min / φ) ↔ φ ≤ ratioA G C Min R) ∧
      (R = lengthOf G C (Min / φ) ↔ φ = ratioA G C Min R) ∧
      (R < lengthOf G C (Min / φ) ↔ φ < ratioA G C Min R)) ∧
    -- (N)
    (∀ φ φ' Min R : ℝ, 0 < φ' → φ' ≤ φ → 0 < R →
      R ≤ lengthOf G C (Min / φ) → R ≤ lengthOf G C (Min / φ')) ∧
    -- (I)
    (∀ f f' γ γ' W : ℝ, 0 < f → 0 < γ → 0 < γ' → f' = f * Real.exp W →
      (f' / γ' = f / γ ↔ W - Real.log (γ' / γ) = 0) ∧
      (f' / γ' < f / γ ↔ W - Real.log (γ' / γ) < 0) ∧
      (f / γ < f' / γ' ↔ 0 < W - Real.log (γ' / γ))) ∧
    -- (S)
    (∀ φ φ' Min : ℝ, 0 < φ' → φ' < φ → 0 < Min →
      ∃ R : ℝ, 0 < R ∧ R ≤ lengthOf G C (Min / φ') ∧ ¬ R ≤ lengthOf G C (Min / φ)) ∧
    -- (P)
    (∀ (Qx φ : ℝ → ℝ) (a b : ℝ), a ≤ b → ContinuousOn Qx (Icc a b) →
      ContinuousOn φ (Icc a b) → φ a ≤ Qx a → Qx b < φ b → ∃ s ∈ Icc a b, Qx s = φ s) ∧
    -- (L)
    (∀ (ι : Type) (l : Filter ι) (Qx φ fx γ : ι → ℝ), Tendsto Qx l (𝓝 0) →
      ((∀ᶠ s in l, 0 < φ s ∧ φ s < Qx s) → Tendsto φ l (𝓝 0)) ∧
      ((∀ᶠ s in l, 0 < φ s ∧ φ s < Qx s) → Tendsto fx l (𝓝 1) →
        (∀ᶠ s in l, 0 < γ s ∧ φ s = fx s / γ s) → Tendsto γ l atTop) ∧
      (∀ c : ℝ, 0 < c → (∀ᶠ s in l, c ≤ φ s) → ∀ᶠ s in l, Qx s < φ s) ∧
      (∀ Γ : ℝ, 0 < Γ → Tendsto fx l (𝓝 1) →
        (∀ᶠ s in l, 0 < γ s ∧ γ s ≤ Γ ∧ φ s = fx s / γ s) → ∀ᶠ s in l, Qx s < φ s)) ∧
    -- (E), in K1's exact form (correction C20)
    (∀ (fx Qx : ℝ → ℝ) (a b : ℝ), a ≤ b →
      ((∃ φ : ℝ → ℝ, AntitoneOn φ (Icc a b) ∧
          ∀ s ∈ Icc a b, 0 < φ s ∧ φ s ≤ fx s ∧ φ s < Qx s) ↔
        ∃ c : ℝ, 0 < c ∧ ∀ s ∈ Icc a b, c ≤ fx s ∧ c ≤ Qx s) ∧
      ((∃ c : ℝ, 0 < c ∧ ∀ s ∈ Icc a b, c ≤ fx s ∧ c ≤ Qx s) →
        ∃ φ : ℝ → ℝ, StrictAntiOn φ (Icc a b) ∧
          ∀ s ∈ Icc a b, 0 < φ s ∧ φ s ≤ fx s ∧ φ s < Qx s)) ∧
    -- (A)
    (∀ f γ Min R : ℝ, 0 < f → f < 1 → 1 ≤ γ → 0 < R → R = lengthOf G C (Min / 1) →
      f / γ < 1 ∧ R < lengthOf G C (Min / (f / γ)) ∧ R ≠ lengthOf G C (Min / (f / γ))) := by
  sorry

/-! ## The check's other statements, carried in (not part of card RE-1)

From `LEAN\patterns_codex2\check_rainbow_edge\RainbowEdgeCheck.lean`
(CHECK-DERIVE-RAINBOW-EDGE, namespace `RainbowEdgeCheck`), statement and proof word for word. The
check calls them checks, not proposed new proofs; they are cited by name in the derivation (G4 (b),
G2, G7) and propose no card. K2, K3 and K4 are over every real function and every set of places:
GENERAL. K2′ is a member with chosen numbers: it carries no result (the general statement it
illustrates is G4 (b)), and under the proof gate's number test it is not a proof of the derivation. -/

/-- (K2) With `D = Q − φ` continuous on `[s₀, s₁]` and `D s₀ ≥ 0`: on the surface at no moment
exactly when strictly inside at every moment. -/
theorem never_on_iff_strictly_inside (D : ℝ → ℝ) (s₀ s₁ : ℝ)
    (hD : ContinuousOn D (Icc s₀ s₁)) (h0 : 0 ≤ D s₀) :
    (∀ s ∈ Icc s₀ s₁, D s ≠ 0) ↔ (∀ s ∈ Icc s₀ s₁, 0 < D s) := by
  sorry

/-- (K3) In one arrangement (every set `Y` of places, every function `Q` on it), two own surfaces
`{Q = φ}` and `{Q = φ'}` are the same set exactly when `φ = φ'` or neither has a place. -/
theorem own_surfaces_same_iff {Y : Type*} (Q : Y → ℝ) (φ φ' : ℝ) :
    {y | Q y = φ} = {y | Q y = φ'} ↔ (φ = φ' ∨ ∀ y, Q y ≠ φ ∧ Q y ≠ φ') := by
  sorry

/-- (K4) In one arrangement, for `φ' < φ`: the set inside the own surface of clock rate `φ'`
holds the other's, and the two are the same exactly when no place has `Q` in `[φ', φ)`. -/
theorem inside_sets_same_iff {Y : Type*} (Q : Y → ℝ) (φ φ' : ℝ) (hlt : φ' < φ) :
    {y | φ ≤ Q y} ⊆ {y | φ' ≤ Q y} ∧
      ({y | φ ≤ Q y} = {y | φ' ≤ Q y} ↔ ∀ y, ¬ (φ' ≤ Q y ∧ Q y < φ)) := by
  sorry

/-! ## Members of the class (non-vacuity of the hypotheses; not load bearing)

Each `example` exhibits functions meeting the hypotheses of a conjunct whose hypotheses are not
trivially met, so that no conjunct is empty. They carry no result and name no arrangement. -/

end RainbowEdge

/-! ## The axioms of every theorem -/
