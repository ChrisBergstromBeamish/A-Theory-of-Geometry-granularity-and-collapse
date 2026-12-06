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
import Mathlib

open Set

namespace DeriveJoin

/-! ## JOIN-0. Each surface as a threshold on the observer's clock rate, place by place -/

/-- **JOIN-0 `own_and_edge_as_thresholds`** (a step of JOIN-1's reading; mathematics on the
statements on file). Not a card of the minimum set (CHECK-DERIVE-JOIN correction 2): its
conjuncts are rearrangements of carriers on file, `own_length_surface_of_every_observer` and F10.3
`own_surface_at_own_place` for (own) and (law (T)), the definition `onOrBeyond` for (edge); by
PROOF_GATE point 7 and G2 it stays a step in this file.

For every clock rate `t` of an observer, every area radius `R > 0` of the surface of equal clock
rate through a place, every `Lin = 2G·𝓜_inside/C²` (A's units), every clock rate `fx` at the
place, every `ε > 0`, `E_cap`:
* (own) `t·R ≤ Lin ⟺ t ≤ Lin/R` and `t·R = Lin ⟺ Lin/R = t`: R6.6b (DERIVED, Document 6,
  3.6 (b); `own_length_surface_of_every_observer`) written as a threshold `φ = Lin/R`;
* (edge) `E_cap·fx ≤ ε·t ⟺ (E_cap/ε)·fx ≤ t` and the equality: D9 (DERIVED given D8, HINT;
  `registration_edge_of_every_observer`) written as a threshold `ψ = (E_cap/ε)·fx`;
* (relation) `Lin/R = (E_cap/ε)·fx ⟺ Lin·ε = E_cap·fx·R`: OE-4's relation;
* (law (T)) with `ā·R² = G·𝓜_inside/fx` (law (T), DERIVED in LAW_DERIVATION D0-S from H-P, HINT,
  and the law at infinite distance, OBSERVED; a hypothesis here) and `C > 0`, `fx > 0`:
  `Lin/R = fx·(2ā·R/C²)`, and the relation holds exactly when `2ā·R/C² = E_cap/ε`
  (`Λ_x/R(x) = E_cap/ε`, D7b's threshold equal to κ). -/
theorem own_and_edge_as_thresholds (t R Lin fx ε Ecap : ℝ) (hR : 0 < R) (hε : 0 < ε) :
    (t * R ≤ Lin ↔ t ≤ Lin / R) ∧ (t * R = Lin ↔ Lin / R = t) ∧
    (Ecap * fx ≤ ε * t ↔ Ecap / ε * fx ≤ t) ∧ (Ecap * fx = ε * t ↔ Ecap / ε * fx = t) ∧
    (Lin / R = Ecap / ε * fx ↔ Lin * ε = Ecap * fx * R) ∧
    (∀ G C Min abar : ℝ, 0 < C → 0 < fx → Lin = 2 * G * Min / C ^ 2 →
      abar * R ^ 2 = G * Min / fx →
      Lin / R = fx * (2 * abar * R / C ^ 2) ∧
      (Lin / R = Ecap / ε * fx ↔ 2 * abar * R / C ^ 2 = Ecap / ε)) := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · rw [le_div_iff₀ hR]
  · rw [div_eq_iff hR.ne']
    constructor <;> intro h <;> linarith
  · rw [div_mul_eq_mul_div, div_le_iff₀ hε]
    constructor <;> intro h <;> linarith
  · rw [div_mul_eq_mul_div, div_eq_iff hε.ne']
    constructor <;> intro h <;> linarith
  · rw [div_mul_eq_mul_div, div_eq_div_iff hR.ne' hε.ne']
  · intro G C Min abar hC hfx hLin hT
    have hGM : G * Min = abar * R ^ 2 * fx := by
      rw [hT]; field_simp
    have h1 : Lin / R = fx * (2 * abar * R / C ^ 2) := by
      rw [hLin, show 2 * G * Min = 2 * (G * Min) by ring, hGM]
      field_simp
    refine ⟨h1, ?_⟩
    rw [h1]
    constructor
    · intro h
      have h' : fx * (2 * abar * R / C ^ 2) = fx * (Ecap / ε) := by rw [h]; ring
      exact mul_left_cancel₀ hfx.ne' h'
    · intro h
      rw [h]; ring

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
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · -- (i)
    intro t x
    constructor
    · rintro ⟨h1, h2⟩
      exact ⟨h2, h1.trans h2.symm⟩
    · rintro ⟨h2, h3⟩
      exact ⟨h3.trans h2, h2⟩
  · -- (ii)
    intro O
    constructor
    · intro h x hx
      rcases hx with hx | hx
      · exact ((h (φ x) hx x).1 rfl).symm
      · exact (h (ψ x) hx x).2 rfl
    · intro h t ht x
      constructor
      · intro hφ
        have hO : φ x ∈ O ∨ ψ x ∈ O := Or.inl (hφ ▸ ht)
        rw [← h x hO]; exact hφ
      · intro hψ
        have hO : φ x ∈ O ∨ ψ x ∈ O := Or.inr (hψ ▸ ht)
        rw [h x hO]; exact hψ
  · -- (iii)
    intro O
    constructor
    · intro h t ht x ⟨hlo, hhi⟩
      have e := h t ht x
      rcases le_total (φ x) (ψ x) with hle | hle
      · rw [min_eq_left hle] at hlo
        rw [max_eq_right hle] at hhi
        have := e.2 hhi
        linarith
      · rw [min_eq_right hle] at hlo
        rw [max_eq_left hle] at hhi
        have := e.1 hhi
        linarith
    · intro h t ht x
      have hn := h t ht x
      constructor
      · intro hφ
        by_contra hψ
        push Not at hψ
        exact hn ⟨lt_of_le_of_lt (min_le_right _ _) hψ, hφ.trans (le_max_left _ _)⟩
      · intro hψ
        by_contra hφ
        push Not at hφ
        exact hn ⟨lt_of_le_of_lt (min_le_left _ _) hφ, hψ.trans (le_max_right _ _)⟩
  · -- (iv)
    intro hφ hψ
    constructor
    · constructor
      · intro h x
        exact ((h (φ x) (hφ x) x).1 rfl).symm
      · intro h t _ x
        rw [h x]
    · constructor
      · intro h x
        rcases lt_trichotomy (φ x) (ψ x) with hl | he | hg
        · have := (h (ψ x) (hψ x) x).2 le_rfl
          linarith
        · exact he
        · have := (h (φ x) (hφ x) x).1 le_rfl
          linarith
      · intro h t _ x
        rw [h x]
  · -- (v) U upward
    intro t₁ t₂ h12 hU x hx
    have := hU x (h12.trans hx)
    linarith
  · -- (v) D downward
    intro t₁ t₂ h12 hD x hx
    have := hD x (hx.trans h12)
    linarith
  · -- (v) U fails exactly
    intro t
    constructor
    · intro h
      push Not at h
      exact h
    · rintro ⟨x, hx1, hx2⟩ hU
      have := hU x hx1
      linarith
  · -- (v) D fails exactly
    intro t
    constructor
    · intro h
      push Not at h
      exact h
    · rintro ⟨x, hx1, hx2⟩ hD
      have := hD x hx1
      linarith
  · -- (v) above every bound of min(φ, ψ), U holds
    intro m hm t ht x hx
    have h1 := hm x
    rcases le_total (φ x) (ψ x) with hle | hle
    · rw [min_eq_left hle] at h1
      linarith
    · rw [min_eq_right hle] at h1
      linarith
  · -- (v) below every lower bound of max(φ, ψ), D holds
    intro m hm t ht x hx
    have h1 := hm x
    rcases le_total (φ x) (ψ x) with hle | hle
    · rw [max_eq_right hle] at h1
      linarith
    · rw [max_eq_left hle] at h1
      linarith
  · -- (vi)
    intro S a b hS hφ hψ ha hb hab hba
    have hg : ContinuousOn (fun y => φ y - ψ y) S := hφ.sub hψ
    have hmem : (0 : ℝ) ∈ Icc ((fun y => φ y - ψ y) a) ((fun y => φ y - ψ y) b) := by
      simp only [mem_Icc]
      constructor <;> linarith
    obtain ⟨c, hcS, hc⟩ := hS.intermediate_value ha hb hg hmem
    refine ⟨c, hcS, ?_⟩
    simp only at hc
    linarith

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
  have hdec : ∀ s₁ ∈ I, ∀ s₂ ∈ I, s₁ < s₂ → Lin / R s₂ - ρ * s₂ < Lin / R s₁ - ρ * s₁ := by
    intro s₁ h₁ s₂ h₂ h12
    have hR := hRmono s₁ h₁ s₂ h₂ h12.le
    have hdiv : Lin / R s₂ ≤ Lin / R s₁ :=
      div_le_div_of_nonneg_left hLin (hRpos s₁ h₁) hR
    have hρs : ρ * s₁ < ρ * s₂ := mul_lt_mul_of_pos_left h12 hρ
    linarith
  refine ⟨hdec, ?_⟩
  intro s₁ h₁ s₂ h₂ e₁ e₂
  rcases lt_trichotomy s₁ s₂ with h | h | h
  · have := hdec s₁ h₁ s₂ h₂ h
    linarith
  · exact h
  · have := hdec s₂ h₂ s₁ h₁ h
    linarith

/-! ## Instance: one point amount (the vacuum part of the round class), SPECIFIC, flagged -/

/-- The clock rate (A's units) on the joined surface of the one-point-amount instance:
`t_J = (√(ρ² + 4) − ρ)/2`, with `ρ = E_cap/ε`. DEFINITION (a name for a formula). -/
noncomputable def tJ (ρ : ℝ) : ℝ := (Real.sqrt (ρ ^ 2 + 4) - ρ) / 2

/-- The clock rate of the joined observer of the one-point-amount instance: `t* = ρ·t_J`.
DEFINITION (a name for a formula). -/
noncomputable def tStar (ρ : ℝ) : ℝ := ρ * tJ ρ

/-- **JOIN-I `join_one_point_amount`.** Instance of `join_of_own_surface_and_registration_edge`
(ii), (v) and of `join_on_a_stretch` (this file), with the clock of BEYOND_GENERAL T1.4
(SPECIFIC, the round class; flagged), all the amount inside (one point amount, which may represent
N point amounts: the number test passes, PROOF_GATE G3). Observers on platforms only (for an
observer in motion the registration edge carries the direction factor of DERIVE-JOIN 5.5 and is in
general not a union of whole surfaces `s`; nothing here is computed for it).

Substitution. T1.4 (law (T) on H-P, HINT, and the law at infinite distance, OBSERVED; the clock
step, DERIVED; the joined rulers, premise 4, HINT) gives `d(f²)/dr = u/r²` with `u = L` constant
in the vacuum part, so `f² = 1 − L/R` there (R the area radius; L = 2G𝓜/C²; there is no difference
between inside and outside L). Label each surface of equal clock rate of the vacuum part by its
clock rate `s ∈ (0, 1)`; then `φ s = L/R = 1 − s²` and `ψ s = ρ·s` (JOIN-0), `ρ = E_cap/ε ≥ 1`
(`ε ≤ E_cap`, the class of `registration_edge_of_every_observer`). The observers: on platforms in
the vacuum part, `t ∈ (0, 1)`; the observer at infinite distance, `t = 1`.

Conclusions:
* (a) `t*` is the one positive root of `t² + ρ²·t = ρ²`; `0 < t* < 1`; `1 − t* = t_J²`, and the
  bounds are strict: `0 < 1 − t* < 1/ρ²`; `t_J² + ρ·t_J = 1`, `0 < t_J < 1/ρ`
  (CHECK-DERIVE-JOIN correction 4 (e), W1);
* (b) for every observer on a platform with `t ∈ (0, 1)`: its own surface and its registration
  edge are the same set of places (both are then one surface, not empty) exactly when
  `t² + ρ²·t = ρ²`, that is exactly when `t = t*` (JOIN-1 (ii) with `O = {t}`);
* (c) `U t` (every place on or inside the own surface lies on or beyond the registration edge)
  holds for `t ∈ (0, 1]` exactly when `t* ≤ t` (through the exact failure of `U` in JOIN-1 (v));
* (d) `D t` (the converse inclusion) holds for `t ∈ (0, 1)` exactly when `t ≤ t*` (through the
  exact failure of `D` in JOIN-1 (v));
* (e) with one observer's number laid over every place, A's own surface for every observer
  (`φ = 1`, the set `s = 0`, outside the places with `s > 0`), no observer with `t ∈ (0, 1)` has
  that surface as its registration edge, for every `ρ ≥ 1` (the one-point class;
  CHECK-DERIVE-JOIN W2 (d) gives the form for T1.4's whole round class);
* (f) (JOIN-I2, folded in; formerly `join_on_a_stretch_one_point`) for every `L > 0` the vacuum
  part meets the hypotheses of `join_on_a_stretch` (the area radius `L/(1 − s²)` is positive and
  does not decrease as the clock rate increases; the amount inside is the same), so at most one
  surface of the vacuum part has `Λ/R = E_cap/ε`; (a), (b) give that it is `s = t_J`.
Labels: as above; the rest mathematics. Numerals: the `4` and `2` of the root are the mathematics'
own; `1` is A's units (f → 1 at infinite distance, DEFINITION). -/
theorem join_one_point_amount (ρ : ℝ) (hρ : 1 ≤ ρ) :
    -- (a) the joined clock rates, with the strict bounds
    (0 < tStar ρ ∧ tStar ρ < 1 ∧ tStar ρ ^ 2 + ρ ^ 2 * tStar ρ = ρ ^ 2 ∧
      1 - tStar ρ = tJ ρ ^ 2 ∧ 0 < 1 - tStar ρ ∧ 1 - tStar ρ < 1 / ρ ^ 2 ∧
      0 < tJ ρ ∧ tJ ρ ^ 2 + ρ * tJ ρ = 1 ∧ tJ ρ < 1 / ρ ∧
      ∀ t : ℝ, 0 < t → (t ^ 2 + ρ ^ 2 * t = ρ ^ 2 ↔ t = tStar ρ)) ∧
    -- (b) one surface exactly for the joined observer
    (∀ t : ℝ, 0 < t → t < 1 →
      ((∀ s : {s : ℝ // 0 < s ∧ s < 1}, 1 - s.1 ^ 2 = t ↔ ρ * s.1 = t) ↔ t = tStar ρ)) ∧
    -- (c) U: the inclusion holds from t* on
    (∀ t : ℝ, 0 < t → t ≤ 1 →
      ((∀ s : ℝ, 0 < s → s < 1 → t ≤ 1 - s ^ 2 → ρ * s ≤ t) ↔ tStar ρ ≤ t)) ∧
    -- (d) D: the converse inclusion holds up to t*
    (∀ t : ℝ, 0 < t → t < 1 →
      ((∀ s : ℝ, 0 < s → s < 1 → ρ * s ≤ t → t ≤ 1 - s ^ 2) ↔ t ≤ tStar ρ)) ∧
    -- (e) the merged surface is no observer's registration edge
    (∀ t : ℝ, 0 < t → t < 1 →
      ¬ ∀ s : {s : ℝ // 0 < s ∧ s < 1}, 1 - s.1 ^ 2 = 1 ↔ ρ * s.1 = t) ∧
    -- (f) JOIN-I2, folded in: at most one surface of the vacuum part with Λ/R = E_cap/ε
    (∀ L : ℝ, 0 < L → ∀ s₁ ∈ Ioo (0 : ℝ) 1, ∀ s₂ ∈ Ioo (0 : ℝ) 1,
      L / (L / (1 - s₁ ^ 2)) = ρ * s₁ → L / (L / (1 - s₂ ^ 2)) = ρ * s₂ → s₁ = s₂) := by
  have hρ0 : 0 < ρ := lt_of_lt_of_le one_pos hρ
  have hρ2 : 0 < ρ ^ 2 := by positivity
  set q := Real.sqrt (ρ ^ 2 + 4) with hqdef
  have hq2 : q ^ 2 = ρ ^ 2 + 4 := Real.sq_sqrt (by positivity)
  have hq0 : 0 ≤ q := Real.sqrt_nonneg _
  have hqρ : ρ < q := by nlinarith
  have hJdef : tJ ρ = (q - ρ) / 2 := rfl
  have hSdef : tStar ρ = ρ * ((q - ρ) / 2) := rfl
  have hS : tStar ρ = ρ * tJ ρ := rfl
  have hJpos : 0 < tJ ρ := by rw [hJdef]; linarith
  have hJeq : tJ ρ ^ 2 + ρ * tJ ρ = 1 := by
    rw [hJdef]
    have : ((q - ρ) / 2) ^ 2 + ρ * ((q - ρ) / 2) = (q ^ 2 - ρ ^ 2) / 4 := by ring
    rw [this, hq2]; ring
  have hSpos : 0 < tStar ρ := by rw [hSdef]; nlinarith
  have hSeq : tStar ρ ^ 2 + ρ ^ 2 * tStar ρ = ρ ^ 2 := by
    have : tStar ρ ^ 2 + ρ ^ 2 * tStar ρ = ρ ^ 2 * (tJ ρ ^ 2 + ρ * tJ ρ) := by
      rw [hS]; ring
    rw [this, hJeq]; ring
  have hSlt : tStar ρ < 1 := by nlinarith
  have hgap : 1 - tStar ρ = tJ ρ ^ 2 := by rw [hS]; linarith
  -- uniqueness of the positive root
  have huniq : ∀ t : ℝ, 0 < t → (t ^ 2 + ρ ^ 2 * t = ρ ^ 2 ↔ t = tStar ρ) := by
    intro t ht
    constructor
    · intro h
      have hfac : (t - tStar ρ) * (t + tStar ρ + ρ ^ 2) = 0 := by nlinarith
      have hpos : t + tStar ρ + ρ ^ 2 ≠ 0 := by positivity
      have := (mul_eq_zero.mp hfac).resolve_right hpos
      linarith
    · intro h; rw [h]; exact hSeq
  -- the root as a threshold of the monotone map t ↦ t² + ρ² t
  have hge : ∀ t : ℝ, 0 < t → (ρ ^ 2 ≤ t ^ 2 + ρ ^ 2 * t ↔ tStar ρ ≤ t) := by
    intro t ht
    constructor
    · intro h
      by_contra hlt
      push Not at hlt
      nlinarith
    · intro h
      nlinarith
  have hle : ∀ t : ℝ, 0 < t → (t ^ 2 + ρ ^ 2 * t ≤ ρ ^ 2 ↔ t ≤ tStar ρ) := by
    intro t ht
    constructor
    · intro h
      by_contra hlt
      push Not at hlt
      nlinarith
    · intro h
      nlinarith
  -- JOIN-1 on the places of the vacuum part, labelled by their clock rate s ∈ (0, 1)
  have hgen := join_of_own_surface_and_registration_edge
    (X := {s : ℝ // 0 < s ∧ s < 1}) (fun s => 1 - s.1 ^ 2) (fun s => ρ * s.1)
  refine ⟨⟨hSpos, hSlt, hSeq, hgap, by linarith, ?_, hJpos, hJeq, ?_, huniq⟩,
    ?_, ?_, ?_, ?_, ?_⟩
  · -- 1 − t* = t_J² = t*²/ρ² < 1/ρ², strictly, since t* < 1
    rw [lt_div_iff₀ hρ2, hgap]
    have : tJ ρ ^ 2 * ρ ^ 2 = tStar ρ ^ 2 := by rw [hS]; ring
    rw [this]; nlinarith
  · -- t_J = t*/ρ < 1/ρ, strictly
    rw [lt_div_iff₀ hρ0]
    have : tJ ρ * ρ = tStar ρ := by rw [hS]; ring
    rw [this]; exact hSlt
  · -- (b), through JOIN-1 (ii) with O = {t}
    intro t ht ht1
    have e1 : (∀ s : {s : ℝ // 0 < s ∧ s < 1}, 1 - s.1 ^ 2 = t ↔ ρ * s.1 = t) ↔
        (∀ t' ∈ ({t} : Set ℝ), ∀ x : {s : ℝ // 0 < s ∧ s < 1},
          (fun s : {s : ℝ // 0 < s ∧ s < 1} => 1 - s.1 ^ 2) x = t' ↔
            (fun s : {s : ℝ // 0 < s ∧ s < 1} => ρ * s.1) x = t') := by
      simp only [mem_singleton_iff, forall_eq]
    rw [e1, hgen.2.1 {t}, ← huniq t ht]
    simp only [mem_singleton_iff]
    constructor
    · intro h
      have hs : 0 < t / ρ ∧ t / ρ < 1 :=
        ⟨div_pos ht hρ0, by rw [div_lt_one hρ0]; linarith⟩
      have hx := h ⟨t / ρ, hs⟩ (Or.inr (by field_simp))
      simp only at hx
      have hx' : 1 - (t / ρ) ^ 2 = t := by
        rw [hx]; field_simp
      field_simp at hx'
      nlinarith
    · intro hq x hx
      obtain ⟨s, hs0, hs1⟩ := x
      simp only at hx ⊢
      rcases hx with hx | hx
      · -- 1 − s² = t: then s = t/ρ
        have hs2 : ρ ^ 2 * s ^ 2 = t ^ 2 := by nlinarith
        have hρs : ρ * s = t := by
          have h0 : 0 ≤ ρ * s := by positivity
          nlinarith [sq_nonneg (ρ * s - t), sq_nonneg (ρ * s + t)]
        rw [hx, hρs]
      · -- ρ s = t: then 1 − s² = t
        have hs' : s = t / ρ := by field_simp; linarith
        rw [hx, hs']
        field_simp
        nlinarith
  · -- (c), through the exact failure of U in JOIN-1 (v); the instance computes only the root
    intro t ht ht1
    have hfail : (¬ ∀ x : {s : ℝ // 0 < s ∧ s < 1}, t ≤ 1 - x.1 ^ 2 → ρ * x.1 ≤ t) ↔
        ∃ x : {s : ℝ // 0 < s ∧ s < 1}, t ≤ 1 - x.1 ^ 2 ∧ t < ρ * x.1 :=
      hgen.2.2.2.2.2.2.1 t
    have e : (∀ s : ℝ, 0 < s → s < 1 → t ≤ 1 - s ^ 2 → ρ * s ≤ t) ↔
        ∀ x : {s : ℝ // 0 < s ∧ s < 1}, t ≤ 1 - x.1 ^ 2 → ρ * x.1 ≤ t :=
      ⟨fun h x => h x.1 x.2.1 x.2.2, fun h s h0 h1 => h ⟨s, h0, h1⟩⟩
    rw [e, ← hge t ht]
    constructor
    · intro hU
      by_contra hlt
      push Not at hlt
      -- ρ²(1 − t) > t² ≥ 0, so t < 1; the place s = √(1 − t) makes U fail
      have h1t : 0 < 1 - t := by nlinarith
      set s := Real.sqrt (1 - t) with hsdef
      have hs2 : s ^ 2 = 1 - t := Real.sq_sqrt h1t.le
      have hs0 : 0 < s := Real.sqrt_pos.mpr h1t
      have hs1 : s < 1 := by nlinarith
      have hρs2 : (ρ * s) ^ 2 = ρ ^ 2 * (1 - t) := by rw [mul_pow, hs2]
      have hlt2 : t ^ 2 < (ρ * s) ^ 2 := by rw [hρs2]; nlinarith
      have hts : t < ρ * s := by
        by_contra hc
        push Not at hc
        nlinarith [mul_nonneg (sub_nonneg.mpr hc) ht.le,
          mul_nonneg (sub_nonneg.mpr hc) (mul_pos hρ0 hs0).le]
      exact hfail.2 ⟨⟨s, hs0, hs1⟩, by show t ≤ 1 - s ^ 2; rw [hs2]; linarith, hts⟩ hU
    · intro hq
      by_contra hU
      obtain ⟨x, h1, h2⟩ := hfail.1 hU
      have hx0 : 0 < x.1 := x.2.1
      nlinarith [mul_pos (sub_pos.mpr h2) ht, mul_pos (sub_pos.mpr h2) (mul_pos hρ0 hx0),
        mul_le_mul_of_nonneg_left h1 hρ2.le]
  · -- (d), through the exact failure of D in JOIN-1 (v); the instance computes only the root
    intro t ht ht1
    have hfail : (¬ ∀ x : {s : ℝ // 0 < s ∧ s < 1}, ρ * x.1 ≤ t → t ≤ 1 - x.1 ^ 2) ↔
        ∃ x : {s : ℝ // 0 < s ∧ s < 1}, ρ * x.1 ≤ t ∧ 1 - x.1 ^ 2 < t :=
      hgen.2.2.2.2.2.2.2.1 t
    have e : (∀ s : ℝ, 0 < s → s < 1 → ρ * s ≤ t → t ≤ 1 - s ^ 2) ↔
        ∀ x : {s : ℝ // 0 < s ∧ s < 1}, ρ * x.1 ≤ t → t ≤ 1 - x.1 ^ 2 :=
      ⟨fun h x => h x.1 x.2.1 x.2.2, fun h s h0 h1 => h ⟨s, h0, h1⟩⟩
    rw [e, ← hle t ht]
    constructor
    · intro hD
      by_contra hlt
      push Not at hlt
      -- the place s = t/ρ makes D fail
      have hs : 0 < t / ρ ∧ t / ρ < 1 :=
        ⟨div_pos ht hρ0, by rw [div_lt_one hρ0]; linarith⟩
      have hin : 1 - (t / ρ) ^ 2 < t := by
        by_contra hc
        push Not at hc
        have h3 : t * ρ ^ 2 ≤ ρ ^ 2 - t ^ 2 := by
          have := mul_le_mul_of_nonneg_right hc hρ2.le
          have e2 : (1 - (t / ρ) ^ 2) * ρ ^ 2 = ρ ^ 2 - t ^ 2 := by field_simp
          nlinarith
        nlinarith
      exact hfail.2 ⟨⟨t / ρ, hs⟩, le_of_eq (by show ρ * (t / ρ) = t; field_simp), hin⟩ hD
    · intro hq
      by_contra hD
      obtain ⟨x, h1, h2⟩ := hfail.1 hD
      have hx0 : 0 < x.1 := x.2.1
      have h3 : ρ ^ 2 * (1 - t) < ρ ^ 2 * x.1 ^ 2 :=
        mul_lt_mul_of_pos_left (by linarith) hρ2
      nlinarith [mul_nonneg (sub_nonneg.mpr h1) (add_pos ht (mul_pos hρ0 hx0)).le]
  · -- (e)
    intro t ht ht1 h
    have hs : 0 < t / ρ ∧ t / ρ < 1 :=
      ⟨div_pos ht hρ0, by rw [div_lt_one hρ0]; linarith⟩
    have hx := (h ⟨t / ρ, hs⟩).2 (by simp only; field_simp)
    simp only at hx
    have : (t / ρ) ^ 2 = 0 := by linarith
    have hz : t / ρ = 0 := by
      have := pow_eq_zero_iff (n := 2) (by norm_num) |>.mp this
      exact this
    linarith [hs.1]
  · -- (f), JOIN-I2 folded in: an instance of `join_on_a_stretch`
    intro L hL
    have hpos : ∀ s ∈ Ioo (0 : ℝ) 1, 0 < L / (1 - s ^ 2) := by
      intro s hs
      have : 0 < 1 - s ^ 2 := by nlinarith [hs.1, hs.2]
      positivity
    have hmono : ∀ s₁ ∈ Ioo (0 : ℝ) 1, ∀ s₂ ∈ Ioo (0 : ℝ) 1, s₁ ≤ s₂ →
        L / (1 - s₁ ^ 2) ≤ L / (1 - s₂ ^ 2) := by
      intro s₁ h₁ s₂ h₂ h12
      have hc : 0 < 1 - s₂ ^ 2 := by nlinarith [h₂.1, h₂.2]
      have hcb : 1 - s₂ ^ 2 ≤ 1 - s₁ ^ 2 := by nlinarith [h₁.1, h₂.1]
      exact div_le_div_of_nonneg_left hL.le hc hcb
    exact (join_on_a_stretch (Ioo 0 1) (fun s => L / (1 - s ^ 2)) L ρ hL.le hρ0 hpos hmono).2

end DeriveJoin

#print axioms DeriveJoin.own_and_edge_as_thresholds
#print axioms DeriveJoin.join_of_own_surface_and_registration_edge
#print axioms DeriveJoin.join_on_a_stretch
#print axioms DeriveJoin.join_one_point_amount
