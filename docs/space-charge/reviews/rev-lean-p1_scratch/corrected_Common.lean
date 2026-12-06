import Mathlib
import Patterns.Math.SpaceChargeMath

/-!
# Statements for every internal space: a whole turning does not change continuously (card c4);
# which constants a set of observations fixes (card c5)

Cards c4 and c5 of `docs\space-charge\SPEC.md` (list (c)). Each theorem below is a physics reading
of one theorem of pure mathematics in `Patterns.Math.SpaceChargeMath` (frozen statements, proved
and checked); its docstring names the theorem it applies. Card c4 is the same proof as card C4 of
`docs\attr-standing-waves\SPEC.md`: one proof for every internal space.

Every statement is GENERAL: no number, no chosen space, no chosen observation, no place singled
out. The physical premises are not inside the statements: each enters as a named hypothesis whose
label is given in the docstring (DERIVED, OBSERVED, EXPLANATION, HINT, IMPORT, UNTRACED, AXIOM,
DEFINITION). None of the statements tests any of Einstein's objects (his test, his one fixed
number, a solution of his equations).
-/

namespace Patterns.Spaces

open Matrix

/-- **Card c4, `turning_const_of_whole`** (`docs\space-charge\SPEC.md`, points 2.8 and 3.8, the
characteristic Q1d; the same statement is card C4 of `docs\attr-standing-waves\SPEC.md`).

In words: on any internal space, a turning `J` that is a whole number of steps `s` at every reading
of a preconnected set `S` of readings (for example an interval of clock readings between two
collapses), and that changes continuously over `S`, has one value on all of `S`. A whole turning
cannot change continuously: if it changes at all, it does not change continuously.

Applies `PureMath.eq_of_isPreconnected_of_mem_zmultiples` (`Patterns.Math.SpaceChargeMath`), with
its `s ≠ 0` from `0 < s`.

Hypotheses and their labels:
* `hS`: the readings form a preconnected set: mathematics (an interval of the clock readings of a
  space is one).
* `hs : 0 < s`: the step of the turning is positive. On the standing-wave axiom the step is the unit
  s fixed by Planck's action, one unit for every space (AXIOM, `AXIOM_STANDING_WAVES_v0.5.md`; the
  anchor AN-1). Here every positive `s`.
* `hJ`: the turning changes continuously over `S`: the hypothesis under test (the statement says
  what follows if it holds). Its label: on K_Q, DERIVED on the Form (P1 to P4 and P6, UNTRACED,
  selected): between collapses the turning is the same at every reading (the SPEC, 3.3; cards A.15,
  A.17); on the six other spaces, whose Forms are prose only (GEO-X-15), not yet written.
* `hwhole`: at every reading of `S` the turning is a whole number of steps: on the standing-wave
  axiom, for a wave that makes its own trips round the turn of its space (AXIOM; the domain of the
  axiom, D-SPACE or D-JOINT, is TRIP-DOMAIN, not yet understood: EP-12).

The premise of established physics it touches: that a charge keeps its value by a law of
conservation of its own (a continuity equation). Here, with whole steps from the standing-wave axiom
(AXIOM), a whole turning that changes continuously keeps its value by mathematics alone; no law of
conservation is added.

Class: GENERAL (every internal space, every topological space of readings, every preconnected set
of readings, every positive step, every turning). Gate: G3 passes the number test (no number);
G4 no place singled out. Einstein's objects: none tested. -/
theorem turning_const_of_whole {X : Type*} [TopologicalSpace X] {S : Set X}
    (hS : IsPreconnected S) {s : ℝ} (hs : 0 < s) {J : X → ℝ} (hJ : ContinuousOn J S)
    (hwhole : ∀ x ∈ S, ∃ n : ℤ, J x = (n : ℝ) * s) :
    ∀ x ∈ S, ∀ y ∈ S, J x = J y :=
  PureMath.eq_of_isPreconnected_of_mem_zmultiples hS hs.ne' hJ hwhole

/-- **Card c5, first half, `fixed_of_rowspan`** (`docs\space-charge\SPEC.md`, points 2.11 and
3.11).

In words: let the constants of the spaces be the coordinates of `θ` (their logarithms, indexed by
`n`), and let each observation `a` read the value `r a ⬝ᵥ θ` (its logarithm is a combination of the
constants' logarithms with the exponents `r a`). If the unit vector of the constant `i` is a
combination `∑ a ∈ A, w a • r a` of the rows of a finite set `A` of observations, then any two
values of the constants that give every observation of `A` the same reading give the constant `i`
the same value: the observations of `A` fix the constant `i`.

Applies `PureMath.coord_eq_of_sum_rows` (`Patterns.Math.SpaceChargeMath`) over the real numbers.
The exact criterion over a field (the constant `i` is fixed by the rows of `A` exactly when its unit
vector lies in their span) is `PureMath.coord_fixed_iff_mem_span`, in the same file.

Hypotheses and their labels:
* the rows `r`: the exponents with which each observation depends on the constants. For the
  observations on file they are the rows of the table `Pilot.P.Constants.row`, whose physics is
  labelled at 3.11 of the SPEC (the instrument readings CU-P01/P12 OBSERVED; L5, L6, L8 IMPORT;
  the step relation UNTRACED). Here every family of rows.
* `hw`: the weights `w` combine the rows of `A` into the unit vector of `i`: mathematics, checked
  on the rows (for the rows on file, by computation).
* `hagree`: the two values of the constants agree on every observation of `A`: the hypothesis that
  both meet the observations.

Class: GENERAL (every set of constants, every finite set of observations, every family of rows,
every constant). Gate: G3 passes the number test; G4 no place singled out. G2, the search: the
library's earlier form is `Pilot.Lin.coord_fixed_of_combination` (`Pilot.P.Lemmas`, Lemma 2:
rational rows and weights, every observation of a finite type, agreement on the rows with a nonzero
weight), an instance of this statement with `A` the observations of nonzero weight; the cards A.116
to A.120 of the electric article call it (A.116: the voltage row fixes `κ_Q`), so each is an
instance of this statement through it. The cards A.121 to A.123 are of another form (see
`needed_of_dual`). Einstein's objects: none tested. -/
theorem fixed_of_rowspan {ι n : Type*} [Fintype n] [DecidableEq n]
    (A : Finset ι) (r : ι → n → ℝ) (w : ι → ℝ) (i : n)
    (hw : ∑ a ∈ A, w a • r a = Pi.single i 1) (θ θ' : n → ℝ)
    (hagree : ∀ a ∈ A, r a ⬝ᵥ θ = r a ⬝ᵥ θ') :
    θ i = θ' i :=
  PureMath.coord_eq_of_sum_rows A r w i hw θ θ' hagree

/-- **Card c5, second half, `needed_of_dual`** (`docs\space-charge\SPEC.md`, points 2.11 and
3.11).

In words: with the constants and the rows as in `fixed_of_rowspan`, if a vector `v` gives zero on
every row of a set `A` of observations and is not zero at the constant `i`, then for every value
`θ` of the constants there is another, `θ'`, that gives every observation of `A` the same reading
and gives the constant `i` a different value: the observations of `A` do not fix the constant `i`.
So when `A` is every observation but one, and all of them together fix `i`, that one observation
cannot be dropped.

Applies `PureMath.exists_agree_ne_of_dual` (`Patterns.Math.SpaceChargeMath`) over the real numbers.

Hypotheses and their labels:
* the rows `r`: as in `fixed_of_rowspan`.
* `hv`: `v` gives zero on every row of `A`: mathematics, checked on the rows.
* `hvi`: `v` is not zero at the constant `i`: mathematics, checked on the rows.

Class: GENERAL (every set of constants, every set of observations, finite or not, every family of
rows, every constant, every value of the constants). Gate: G3 passes the number test; G4 no place
singled out. Its common case is the step that the cards A.113 to A.115 of the electric article do
(`L_Q`, `v_Q`, `α_Q` not fixed by the observations on file) through `Pilot.P.Constants.fits_shift`
(on `Pilot.Lin.dot_add_of_qdot_zero`) and `Pilot.Lin.add_toReal_ne`, the library's earlier form of
this statement with a rational vector `v` (G2, the search), with the rows of the
constraints on file among the rows of `A` (a value of the constants that keeps every such row's
reading keeps every bound on it). The cards A.121 to A.123 state a different form (a partner that
agrees on every other observation and differs on the dropped observation's own reading): that is
the lemma `Pilot.Lin.row_needed`, not this statement. Einstein's objects: none tested. -/
theorem needed_of_dual {ι n : Type*} [Fintype n]
    (A : Set ι) (r : ι → n → ℝ) (v : n → ℝ) (hv : ∀ a ∈ A, r a ⬝ᵥ v = 0)
    (i : n) (hvi : v i ≠ 0) (θ : n → ℝ) :
    ∃ θ' : n → ℝ, (∀ a ∈ A, r a ⬝ᵥ θ' = r a ⬝ᵥ θ) ∧ θ' i ≠ θ i :=
  PureMath.exists_agree_ne_of_dual A r v hv i hvi θ

end Patterns.Spaces

#print axioms Patterns.Spaces.turning_const_of_whole
#print axioms Patterns.Spaces.fixed_of_rowspan
#print axioms Patterns.Spaces.needed_of_dual
