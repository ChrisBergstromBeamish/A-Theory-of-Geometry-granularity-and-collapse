import Mathlib

/-! # FREEZE-PREP-3 core `Round3_JoinCore.lean` (statements only; every proof is `sorry`)

Proposed by FREEZE-PREP-3, Sunday 6 December 2026, for the project manager's decision (step T3).
DERIVE-JOIN (gr-doc10-causal-boundary), card c4's general statements c4.2 and c4.3 as corrected by FIX-DERIVE-JOIN. c4.1 is a step (not a card); c4.4 `join_one_point_amount` is SPECIFIC and waits on the author's yes (S1): not here. Source: the fixed Join.lean.
Source file: `LEAN/patterns_codex2/fix_join/Join.lean`; each statement below is its text, character for character; the
definitions, `open` and `variable` lines the statements rest on are the source's. Compile with
`lake -d LEAN/patterns_codex2 env lean` (no build). -/

set_option linter.unusedVariables false

/-
DERIVE-JOIN (6 December 2026). The join of the two surfaces of Document 6, 3.6: each observer's
own surface (R6.6b, 3.6 (b); `own_length_surface_of_every_observer`) and the edge of what it
registers (D9, 3.6 (c); `registration_edge_of_every_observer`). Item a2 of the SPEC of
`gr-doc10-causal-boundary` (O2). Report: theory_repo/docs/gr-doc10-causal-boundary/derive/
DERIVE-JOIN.md. Scratch file: imports Mathlib only. Not in the library; nothing here is built with
`lake build`.

FIX-DERIVE-JOIN (6 December 2026): the corrections of CHECK-DERIVE-JOIN applied to this file.
Correction 4 (e): conjunct (a) of `join_one_point_amount` carries the strict bounds and
`1 − t* = t_J²`. Correction 2 and 15: `own_and_edge_as_thresholds` is a step of JOIN-1's reading,
not a card of the minimum set; the content of the former `join_on_a_stretch_one_point` (JOIN-I2)
is conjunct (f) of `join_one_point_amount` and calls `join_on_a_stretch`; conjuncts (c) and (d)
go through the exact failures of `join_of_own_surface_and_registration_edge` (v), so that the
instance computes only the root. The deriver's file is kept as `Join.lean.before_fix`.

The two surfaces are kept apart in every statement. Each is written as a threshold, place by place,
on the clock rate `t` of the observer whose surfaces they are (as a share of A's), for an observer
on a platform (for an observer in motion the registration edge carries the direction factor of
DERIVE-JOIN 5.5, and nothing of the instance below is computed for it):
* the own surface: `x` lies on or inside it exactly when `t ≤ φ x`, with
  `φ x = 2G·𝓜_inside(x)/(C²·R(x))` (R6.6b, `f_P·R(x) ≤ 2G·𝓜_inside(x)/C²`; JOIN-0);
* the registration edge: `x` lies on or beyond it exactly when `ψ x ≤ t`, with
  `ψ x = (E_cap/ε)·f(x)` (D9, `E_cap·f(x) ≤ ε·f_P`; JOIN-0).
`φ` and `ψ` are properties of the place, the same for every observer: the observer enters only
through `t`. No result about one surface is carried to the other except through the statements
of JOIN-1, each with its condition.

Every theorem is stated for every type of places, every pair of place functions, every set of
observers (N observers, any index set), every threshold; no place is singled out, no number of
bodies is named and nothing is replaced by an estimate. There is no difference between inside and
outside L: no hypothesis or conclusion names L. The last section is an INSTANCE (one point amount,
the vacuum part of the round class, with the clock of BEYOND_GENERAL T1.4: SPECIFIC, flagged); its
docstring begins "Instance of".

Labels in the docstrings: DERIVED (on file, with its place), HINT (the author's words), IMPORT,
UNTRACED, DEFINITION, HYPOTHESIS (a named hypothesis of the theorem), mathematics.
-/

open Set

namespace DeriveJoin

/-! ## JOIN-0. Each surface as a threshold on the observer's clock rate, place by place -/

/-! ## JOIN-1. The join, for every set of observers, in each reading -/

/-- **JOIN-1 `join_of_own_surface_and_registration_edge`** (GENERAL).

For every type `X` of places with a topology, every pair of place functions `φ` (the own
surface's threshold, JOIN-0) and `ψ` (the registration edge's threshold, JOIN-0), every set `O` of
observers' clock rates (N observers, any index set) and every threshold `t`:
* (i) **meeting places.** `x` lies on the own surface of the observer `t` and on its registration
  edge exactly when `x` lies on that edge and `φ x = ψ x` (the place is in
  `Σ = {Λ_x/R(x) = E_cap/ε}`, JOIN-0 (relation));
* (ii) **one surface, observer by observer, for the set `O`.** For every `t ∈ O` the own surface
  and the registration edge are the same set of places exactly when `φ x = ψ x` at every place
  that lies on any of those surfaces (both directions);
* (iii) **the reversed reading for the set `O`** ("on or inside the own surface" = "registered
  from", `t ≤ φ x ⟺ t ≤ ψ x`): exactly when no `t ∈ O` lies in `(min(φ x, ψ x), max(φ x, ψ x)]`
  at any place;
* (iv) **every observer** (every positive `t`, with `φ, ψ > 0`): (ii) holds exactly when `φ = ψ`
  at every place, and so does (iii) (OE-4 (i) at every place, and OE-4 (ii) at every place with
  its converse added, which OE-4 does not state);
* (v) **the same-direction reading** ("on or inside the own surface" = "on or beyond the
  registration edge", the reading of msg_179, msg_310, msg_43). Write
  `U t := ∀ x, t ≤ φ x → ψ x ≤ t` (every place on or inside the own surface lies on or beyond the
  registration edge) and `D t := ∀ x, ψ x ≤ t → t ≤ φ x` (the converse inclusion). `U` is closed
  upward and `D` downward in the clock rate; `U t` fails exactly when some place has `t ≤ φ x` and
  `t < ψ x` (strictly inside or on the own surface, and registered with more than ε);
  `D t` fails exactly when some place has `ψ x ≤ t` and `φ x < t`; every bound `m` of
  `min(φ, ψ)` over the places gives `U t` for every `t > m`, and every lower bound `m` of
  `max(φ, ψ)` gives `D t` for every `t < m`. Only the inclusion `U` is an up-set; the join itself,
  `U t ∧ D t`, is an interval;
* (vi) **the meeting exists by intermediate values.** On every preconnected set of places on which
  `φ` and `ψ` are continuous and which holds a place with `φ ≤ ψ` and a place with `ψ ≤ φ`, some
  place has `φ = ψ`: some observer's two surfaces meet there.

For two observers joined by a net force, the same-direction reading is OE-4 (iii), (iv) (on file,
`own_length_and_registration`; not restated). Labels: `φ`, `ψ` as JOIN-0; the rest mathematics.
Class (G3): every type of places, every `φ`, `ψ`, every set of observers, every threshold. There
is no difference between inside and outside L: no hypothesis or conclusion names L. -/
theorem join_of_own_surface_and_registration_edge {X : Type*} [TopologicalSpace X]
    (φ ψ : X → ℝ) :
    -- (i) the meeting places of one observer's two surfaces
    (∀ (t : ℝ) (x : X), (φ x = t ∧ ψ x = t) ↔ (ψ x = t ∧ φ x = ψ x)) ∧
    -- (ii) one surface, observer by observer, for every set of observers
    (∀ O : Set ℝ, (∀ t ∈ O, ∀ x, φ x = t ↔ ψ x = t) ↔
      (∀ x, (φ x ∈ O ∨ ψ x ∈ O) → φ x = ψ x)) ∧
    -- (iii) the reversed reading, for every set of observers
    (∀ O : Set ℝ, (∀ t ∈ O, ∀ x, t ≤ φ x ↔ t ≤ ψ x) ↔
      (∀ t ∈ O, ∀ x, ¬ (min (φ x) (ψ x) < t ∧ t ≤ max (φ x) (ψ x)))) ∧
    -- (iv) every observer
    ((∀ x, 0 < φ x) → (∀ x, 0 < ψ x) →
      (((∀ t, 0 < t → ∀ x, φ x = t ↔ ψ x = t) ↔ ∀ x, φ x = ψ x) ∧
       ((∀ t, 0 < t → ∀ x, t ≤ φ x ↔ t ≤ ψ x) ↔ ∀ x, φ x = ψ x))) ∧
    -- (v) the same-direction reading: order, exact failures, thresholds
    (∀ t₁ t₂ : ℝ, t₁ ≤ t₂ → (∀ x, t₁ ≤ φ x → ψ x ≤ t₁) → ∀ x, t₂ ≤ φ x → ψ x ≤ t₂) ∧
    (∀ t₁ t₂ : ℝ, t₁ ≤ t₂ → (∀ x, ψ x ≤ t₂ → t₂ ≤ φ x) → ∀ x, ψ x ≤ t₁ → t₁ ≤ φ x) ∧
    (∀ t : ℝ, (¬ ∀ x, t ≤ φ x → ψ x ≤ t) ↔ ∃ x, t ≤ φ x ∧ t < ψ x) ∧
    (∀ t : ℝ, (¬ ∀ x, ψ x ≤ t → t ≤ φ x) ↔ ∃ x, ψ x ≤ t ∧ φ x < t) ∧
    (∀ m : ℝ, (∀ x, min (φ x) (ψ x) ≤ m) → ∀ t, m < t → ∀ x, t ≤ φ x → ψ x ≤ t) ∧
    (∀ m : ℝ, (∀ x, m ≤ max (φ x) (ψ x)) → ∀ t, t < m → ∀ x, ψ x ≤ t → t ≤ φ x) ∧
    -- (vi) the meeting exists by intermediate values
    (∀ (S : Set X) (a b : X), IsPreconnected S → ContinuousOn φ S → ContinuousOn ψ S →
      a ∈ S → b ∈ S → φ a ≤ ψ a → ψ b ≤ φ b → ∃ c ∈ S, φ c = ψ c) := by
  sorry

/-! ## JOIN-2. A stretch of surfaces with the same amount inside -/

/-- **JOIN-2 `join_on_a_stretch`** (GENERAL, with its hypotheses named).

The surfaces of equal clock rate of a stretch are labelled by their clock rate `s ∈ I` (A's units);
`R s > 0` is the area radius of the surface `s` on the rulers, and the amount inside is the same on
every surface of the stretch, `Lin = 2G·𝓜_inside/C² ≥ 0` (no energy between them: the stretch as
CHECK-OVERLAP-EDGE states it). HYPOTHESIS (named): the area radius does not decrease as the clock
rate increases along the stretch (DERIVED in the round class on the rulers of Document 6,
3.3 (viii), BEYOND_GENERAL T1.4; for an arrangement that is not round it rests on the platforms'
own rods h, a derivation task by the author's method, `gr-field-equations` CU1). With `ρ > 0`
(`ρ = E_cap/ε`), `φ s = Lin/R s` and `ψ s = ρ·s` (JOIN-0):
* `φ − ψ` is strictly decreasing along the stretch;
* so at most one surface of the stretch has `φ = ψ`: on every such stretch, law (T) and D8 give
  the relation `Λ/R = E_cap/ε` on at most one surface, and the own surface and the registration
  edge are one statement there for at most one clock rate of observer (JOIN-1 (i), (ii)).
Labels: `Lin`, `R`, `ρ` as JOIN-0; the monotone area radius HYPOTHESIS as above; the rest
mathematics. Class: every stretch, every area radius meeting the hypothesis, every amount inside,
every `ρ > 0`. There is no difference between inside and outside L. -/
theorem join_on_a_stretch (I : Set ℝ) (R : ℝ → ℝ) (Lin ρ : ℝ) (hLin : 0 ≤ Lin) (hρ : 0 < ρ)
    (hRpos : ∀ s ∈ I, 0 < R s)
    (hRmono : ∀ s₁ ∈ I, ∀ s₂ ∈ I, s₁ ≤ s₂ → R s₁ ≤ R s₂) :
    (∀ s₁ ∈ I, ∀ s₂ ∈ I, s₁ < s₂ → Lin / R s₂ - ρ * s₂ < Lin / R s₁ - ρ * s₁) ∧
    (∀ s₁ ∈ I, ∀ s₂ ∈ I, Lin / R s₁ = ρ * s₁ → Lin / R s₂ = ρ * s₂ → s₁ = s₂) := by
  sorry

/-! ## Instance: one point amount (the vacuum part of the round class), SPECIFIC, flagged -/

end DeriveJoin
