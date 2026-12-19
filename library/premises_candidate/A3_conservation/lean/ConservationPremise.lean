import Mathlib

/-!
# Conservation (axiom A3), its items 1 to 5 without the note beside item 4: the definitions in Lean

Written by a Claude helper for the lead, 18 December 2026, on `premise_conservation/BRIEF_conservation_lean.md`.
This file writes in Lean the objects of section 0 and the items under the sentences S1 to S21, S29 and S30 of
`premise_conservation/CONSERVATION_MATH_UNDER_EACH_SENTENCE_v0.3.md` that the brief lists: A3's row, its items 1, 2
and 3, the first sentences of item 4, and item 5. Each definition and each theorem carries the number of the item
it writes. The mathematics is what carries; every docstring is narrative only.

Nothing is taken as given in this file. Conservation is an axiom by the author's word (msg_956), and it is never
derived here. A model premise of the document (N4a, N17c, N20a, N21b, N21c, N30c) is a predicate or a structure,
and it enters a theorem only as a hypothesis. A theorem whose conclusion is one of these predicates is always the
document's own item, and it is of one of three kinds: a family of values built, or chosen, to meet the predicate
(N4b (i) and (iii)); an equivalence with a condition that the item states (N4b (ii), N17e, N18a, and N21e with
N21d, under N21c); or the predicate Cons of N17a for a value that the item names (N17f). None of them derives a
premise from other premises.

## The author's decision of 9 December 2026

On 9 December 2026 the author answered "yes" (msg_1686) to the split that the head of the document quotes, and he
wrote (msg_1692): "the total amount of energy of a closed system, every kind added in once, does not change; energy
cannot be created or destroyed." By these words, conservation of energy in his words is the amount of N4a (with
N32a and N33a): 𝓜 the same at every two moments, with no place, no observer and no clock rate. The statement about
each observer's reading (N15a, N17c), written with the clock rate f, is a separate premise. This file keeps the two
apart. The section "Conservation of energy" holds N4a to N12b and has no clock rate: no definition and no theorem
of it takes the clock rate as an argument. The section "Each observer's reading" holds N14a to N18a, with the clock
rate. The sections on momentum (item 4) and on the totals at a collapse (item 5) take no clock rate either.

## Objects of the mathematics library used, and why they are the document's objects

* The entries and their values (O4): a type `ι` of entry labels and a `Finset ι`, a finite set of members of ι
  with each member once (N10a: the multiset of members of a `Finset` has no member twice). The empty set is one of
  them. Their values: a map `ι → ℝ`. A set of entries that may change from moment to moment (N4a): a map
  `ℝ → Finset ι`, with values `ℝ → ι → ℝ`.
* The entries of an arrangement of N bodies (N9a, O3): the type `Entry N U = (Fin N ⊕ Fin N) ⊕ U`, the disjoint
  union of the rest entries R_i, the entries of motion K_i (i = 1, …, N, written as the members 0, …, N − 1 of
  `Fin N`) and the potential energies U_k, k in a finite type U. A disjoint union keeps its parts apart and each
  part one to one (`N9a_labels_differ`), so all these labels are different, as N9a asks. N = 0 and an empty U are
  allowed.
* The number C (O5): a real number with a proof of C ≠ 0, which `amount` takes as an argument, as the Collapse
  file's `odds` takes a proof of Q_pass > 0. So 𝓜 is defined exactly when C ≠ 0, as N11a asks (the Lean on file
  allows C = 0, a difference the document lists; here it does not arise).
* The amount 𝓜 (O12, N11a): `amount C hC s E = 1 / C ^ 2 * ∑ e ∈ s, E e`.
* A continuum of entries (N11b): a measurable space α and `MeasureTheory.SignedMeasure α`, the library's signed
  measure: finite real values on the measurable sets, 0 on the empty set, and summing over every sequence of
  disjoint measurable sets. That is the document's "signed measure (finite values)". 𝓜 = E(α)/C² is
  `amountMeasure`. The pieces of N12b are indexed by any type with an encoding into the whole numbers
  (`Encodable`): `Fin k` for k pieces, and ℕ itself, are such types, and every such type is one to one with a
  finite set or with ℕ.
* The moments (O9): the real numbers ℝ. Where an item speaks of a set of moments (N21f), a `Set ℝ`.
* The places (O1) and the events: a type V in the place of ℝ³, and `Event V = ℝ × V`. Where an item uses no
  structure of the places (N14a, N15a, N15b, N15c, N17a, N17d, N17e, N17f, N18a), V is any type. Where it uses
  linear maps or derivatives (N17b, N17c and the consequence of N17d for it, N17g, item 4), V is a real normed
  space (`NormedAddCommGroup V`, `NormedSpace ℝ V`). ℝ³ with any norm is such a V, and so is every real space of finite dimension, the dimension
  zero included. No theorem below uses that the dimension is finite, so none asks it; the only theorem that names
  a finite dimension is `linear_maps_are_continuous`.
* The clock rate f on the set D_f (O10): a map `Event V → ℝ` together with a set `Df : Set (Event V)`. Every
  definition and theorem below evaluates f only at events of D_f (each carries p ∈ D_f or D ⊆ D_f as an argument),
  so the values of the map off D_f are not used: the document's f, a map D_f → ℝ, is the map written here read on
  D_f, and every map D_f → ℝ is so read from one (extend it by 0). No sign of f is asked (N15e).
* The amount m (O11): a map `Event V → ℝ`, read on D only.
* The function Λ and the holding acceleration g (O13): `Lam : Event V → ℝ → (V →L[ℝ] ℝ)` and
  `g : Event V → (V →L[ℝ] ℝ)`. The document's "linear map from ℝ³ to ℝ" is written as a continuous linear map; on
  a space of finite dimension every linear map is continuous (`linear_maps_are_continuous`), so on ℝ³ these are
  the document's linear maps.
* The bodies (O3): `Fin N` for every N : ℕ, zero included. Momentum p_i and force F_i (O14): maps
  `Fin N → ℝ → V` (`BodyMaps`), V a real normed space in the place of ℝ³. The derivative dp_i/dT: `HasDerivAt`,
  which says both that p_i has a derivative at T and what it is; within a set of moments, `HasDerivWithinAt`.
* Item 5 (O15, O16): n faces, `Fin n` for every n : ℕ; an input b and an outcome c, maps `Fin n → ℂ`; |b_j|² is
  `Complex.normSq (b j)`; the test, the set of passing faces, is `pass : Set (Fin n)`; a reading q is a map
  `Fin n → ℝ`; the set Conserved is a `Set (Fin n → ℝ)`; the relation Occurs is a map
  `(Fin n → ℂ) → (Fin n → ℂ) → Prop`, always an argument.

## What is proved, what is a premise, what is only stated

Proved: N4b (i), (ii), (iii); N9b, with its cases N = 0 and N = 1; N10b, with its two consequences; N10c; N10d;
N11c; N11d; N12a (i), (ii), (iii); N12b; N15b; N15c; N17d, with its consequence for N17c; N17e; N17f; N17g (i), (ii)
and its closing sentence with its example; N18a; N19a's value for N = 0; N20c, with its remark for d = 0; N21d; N21e,
and the equivalence of the two; N21f (i), (ii), (iii); N21g; N30d; N30e (i), (ii), (iii); N30f; N30g; N30h. Also
proved, for the objects: N9a's labels are all different (`N9a_labels_differ`), N10a (`N10a`), and the linear maps
on a space of finite dimension (`linear_maps_are_continuous`).

Definitions: `amount` (N11a), `amountMeasure` (N11b), `Entry` and its labels (N9a), `BindingNegative` (N9a),
`balancing` (the family of N4b (i)), `pieceAmount` (N12a), `Reading` (N14a), `toA` (N15a), `Cons` (N17a), `Rel`
(N17b), `total` and `TotalSame` (N19a), `IsInterval`, `ForcesAddToZeroOn`, `RateIsForceOn` (N21f), and `wtotal`,
`SharesSumOne`, `WholeShares`, `OnDice`, `Roll`, `FaceCondition` (N30a), `Cons5`, `RollsOccurAt` (N30b).

Model premises, as predicates or structures, never as given: N4a (`SameAtEveryMoment`), N17c (`ReadingPremise`),
N20a (`ForcesAtOnce`), N21b (`ForcesAddToZero`), N21c (`RateIsForce`), N30c (`ItemFivePremise`).

Stated only: none. Every item in scope is proved or is a definition or a premise.

## Where a statement here differs in its wording from the document

* N4b (i): the hypothesis that 𝓔 has at least two members is kept as the item states it; the proof does not use it.
* N10c: the hypothesis c ≠ 0 is kept as the item states it; the proof (`ring`) does not use it. N10d is written for
  every real c ≠ 0, as the item's last sentence says; the Lean on file asks G > 0, c > 0 and 𝓜 > 0 through its
  `Setting`, and G and 𝓜 do not occur in the identity. Both are identities for two bodies and one potential
  energy, as the document's DIFFERENCE under S10 says; their general form is N12a (i).
* N11d: "every real number y is the 𝓜 of some family (one entry ...)" is written for every entry label e: the
  family of the one entry e with value yC². A type of labels with no member has only 𝓜 = 0.
* N12a: the Lean on file takes any C; here 𝓜 is N11a's, defined for C ≠ 0; the proofs do not use C ≠ 0. Equality
  decidable on κ is asked only where it is used, in (iii).
* N15c is written as the item has it, at one moment T; its parenthesis (where f(T, y) = 0, E_x = 0) is proved too.
* N17c: "D_f = ℝ × ℝ³" is written by passing the set of all events as D_f.
* N17g (i) is written as: with any two choices of Λ and g that meet the relation of N17b, Cons(D) holds with both
  or fails with both.
* N17g (ii), its first sentence, and N21f (i) need a place space V with a nonzero member. For V of dimension zero
  every continuous linear map V → ℝ is 0, so the set of N17g (ii) is all of ℝ for every Λ and g
  (`N17g_ii_dim_zero`), and every momentum is 0, so P takes one value (`N21f_i_dim_zero`). On ℝ³, the document's
  space, both items hold as written; here they are proved for every V with a nonzero member. N21f (iii) says, in
  the item's words, that the values on the set do not single out a derivative; it is written as: every vector of V
  is a limit of the difference quotients there (in the ε-δ form, which needs no convention), and V has two
  different vectors exactly when it has a nonzero member.
* N21f (i): the hypothesis that the set of moments is open is kept as the item states it. The proof does not use
  it: the step map built in the proof is constant near every moment of the set, since its one jump is at a moment
  c that is not in the set.
* N20c is written for every real vector space, the item's own setting (a type `W`, apart from the places V).
* N30g: "for every n ≥ 2" and "for n = 0 and n = 1 there is no such input" are written as: two different faces
  exist exactly when 2 ≤ n (`N30g_faces`).

## What is not written here, and why

* The items that only name other items: N1a, N2a, N3a, N4c, N5a, N6a, N7a, N8a, N13a, N16a, N19a's sentence on the
  row, N29a. N1b (all the premises together) is not written as one predicate: by the author's decision of
  9 December 2026 conservation of energy and each observer's reading stand apart, each as its own predicate.
* N12c (an entry read at a place, in A's units) is N15a applied to an entry; it needs the clock rate and is not
  written apart. N14b is OC's formula, not in the brief's list.
* The items labelled NOT YET UNDERSTOOD, NOT STATED ON FILE, NOT FIXED or OBSERVED: N9c, N9d, N12d, N12e, N15d,
  N15e, N20b, N20d, N30i to N30n. There is no mathematics to write. The COMPARISON SIDE item N31b likewise.
* The document's toy calculations (under N21f and N30g) are not written.
* The note beside item 4 (S22 to S28) and the items under the author's own sentences (S31 to S48): a later brief;
  they are the second part, appended on 19 December 2026 (see the end of this head).
* Nothing of general relativity, and nothing that selects or computes which outcome of a collapse occurs: in item 5
  the relation Occurs and the outcomes are arguments.

# Second part: the note beside item 4 (S22 to S28) and the author's own sentences (S31 to S48)

Written by a Claude helper for the lead, 19 December 2026, on `premise_conservation/BRIEF_conservation_lean_part2.md`.
It is appended after the section on item 5, in the same namespace; no declaration of the first part is changed. It
writes the items under S22 to S28 of the document (the note beside item 4: an overlap, the centres, the moment) and
the mathematics under the author's own sentences S31 to S48 that the brief lists. Each declaration carries the number
of the item it writes; the mathematics is what carries, every docstring is narrative only.

## The second part: objects of the mathematics library used, and why they are the document's objects (O17)

* The places: `κ → ℝ` for a finite type κ of coordinates; d is the number of its members, `Fintype.card κ`. Every d
  is covered, d = 0 and d = 1 included; the document's ℝ³ is κ = `Fin 3`. Coordinates are used, and not
  `EuclideanSpace ℝ κ`, because the wedge is written with coordinates and asks no inner product. Where an item uses
  no wedge (N22b, N27b, the centre's part of N27c), the places are any real vector space V, of any dimension.
* The wedge (O17): `wedge u w i j = u i * w j - u j * w i`, the document's (u ∧ w)_ij for every two coordinates i, j.
  In ℝ³ its entries (1, 2), (2, 0) and (0, 1) are the three entries of the cross product (`wedge_fin_three`); and
  u ∧ w = 0 exactly when u and w are linearly dependent (`wedge_eq_zero_iff`, `wedge_eq_zero_iff_not_independent`).
* A finite set of options with odds and a pass share of 0 and 1 (N27a): `OverlapOdds Ω`, a structure over a finite
  type Ω of options: the odds before P₀ with Σ_o P₀(o) = 1, the removed options R (a `Finset Ω`), the pass share g
  (0 on R, 1 elsewhere), the odds after P₁ = P₀g/ΣP₀g, and 0 < ρ < 1 for ρ = Σ_{o ∈ R} P₀(o) (`OverlapOdds.ρ`);
  k = ρ/(1 − ρ) is `OverlapOdds.k`. The odds and the pass share are given: nothing selects or computes which option
  occurs.
* The bodies a = 1, …, N (`Fin N`, for every N : ℕ), their places x_a(o) (`x : Fin N → Ω → V`) and their amounts
  𝓔_a > 0 (`Amounts N`), one number for each body, the same in every option (AMOUNT-FIXED, by its form). Each body's
  mean place before and after is `mean P₀ (x a)` and `mean P₁ (x a)`; m_a is `removedMean`, Δ_a is `shift`.
* The centres X₀, X_R, X₁ (`X₀`, `X_R`, `X₁`) are `centre A hN y` = (Σ_a 𝓔_a)⁻¹ Σ_a 𝓔_a y_a, which takes a proof of
  1 ≤ N: the centres are defined exactly for N ≥ 1, as version 0.3 says (`N48a_centres_defined`). S is `wedgeS`; M(O)
  is `momentM`.
* The two-body setting of N22a: a finite type ι of places, x : ι → V, the odds pA, pB on ι, and the joint odds P₀,
  the pass share g and the odds after P₁ as maps on ι × ι, with Momentum.lean's hypotheses (normA, normB, product,
  apart, overlapped, filt, 0 < ρ < 1, E_A > 0, E_B > 0) as hypotheses; ρ, x_ov, X(c_A, c_B) and M(O) are
  `overlapShare`, `overlapPlace`, `centreTwo` (which takes a proof of E_A + E_B ≠ 0) and `momentTwo`.
* The construction of N28b: the options are the maps `Fin N → Bool` (false: body a at p_a; true: at p_{a+1}), and
  a + 1 is `finRotate N a`, indices taken mod N (`cornerPlace`, `productOdds`, `TwoAtOnePlace`, `betaAfter`). Its
  "Members" sentence: `polygonPlace` (p_a = c₀ + x_a e₁ + y_a e₂), `shoelace` (Σ_a (x_a y_{a+1} − x_{a+1} y_a), the
  document's 2A) and `ConvexInOrder`.

## The second part: the two-body items as instances of the N-body items, and the form in ℝ³

N22b and N22c are proved as instances of N27b, N27c and N27d (the general case first, the proof gate's G2): the odds
of N22a are odds of N27a whose options are ι × ι and whose removed options are the pairs (i, i) (`two_body_overlap`),
with the amounts (E_A, E_B) and the bodies x_A(i, j) = x_i, x_B(i, j) = x_j. N22c (b) is written with the wedge in
κ → ℝ. In ℝ³ (κ = `Fin 3`) a sum Σ_b c_b (u_b × w_b) is 0 exactly when Σ_b c_b (u_b ∧ w_b) is 0
(`cross_sum_eq_zero_iff`). Momentum.lean's moment E_A (x̄_A − O) × Δ_A + E_B (x̄_B − O) × Δ_B is such a sum, with the
terms of `momentTwo`; so its statement (b) is N22c (b) here at κ = `Fin 3`.

## The second part: what is proved, what is a hypothesis, what is only stated

Proved: for O17, `wedge_eq_zero_iff`, `wedge_eq_zero_iff_not_independent`, `wedge_fin_three`,
`wedge_eq_zero_iff_cross`, `cross_sum_eq_zero_iff`, `wedge_eq_zero_of_card_le_one`, `exists_wedge_ne_zero`; N22b;
N22c, with its case d ≤ 1 (`N22c_dim_le_one`); N27b; N27c (`N27c_centre`, `N27c_moment`); N27d; N27e; N28a, with its
remark for d ≤ 1 (`N28a_dim_le_one`); N28b, with the existence of its odds
(`N28b_odds_exist`) and its "Members" sentence (`N28b_members`); N28c, with its last sentence (`N28c_one_place`);
N34b; N35a; N36a; N37b; N40b; N48a (`N48a_centres_defined`, `N48a_moment_no_bodies`, `N48a_balance`).

Hypotheses, never premises of A3: the conditions of an overlap's setting (what `OverlapOdds` and `Amounts` hold, and
the hypotheses of N22b, N22c and N28b: FILTER-ODDS, PRODUCT-ODDS, APART-PASSES, OVERLAP-REMOVED and AMOUNT-FIXED, as
MG and PR label them). No model premise of A3 (N4a, N17c, N20a, N21b, N21c, N30c) is a hypothesis of a theorem of
S22 to S28. N25a is a statement about which hypotheses a theorem has, and it is not written as a theorem: the
hypotheses of `N22b` and `N22c` (normA, normB, product, apart, overlapped, filt, 0 < ρ < 1, E_A > 0, E_B > 0) hold no
statement that a total (energy, momentum or any other) is kept, as a reader can see from their statements. Item 5's
premise (`ItemFivePremise`) is a hypothesis of N34b (iii), N35a and N36a only.

Momentum is not derived here, and nothing is added to item 4. The theorems of S22 to S28 say what a pass share at an
overlap does to the centres and to the moment, on their own hypotheses: none of them states that momentum is kept,
and none is a derivation of N21b. What gives the condition X_R = X₀ is not yet understood (S24): no definition and
no theorem here says what gives it. N27e and N28c construct odds under which X_R = X₀ holds, as the items do; they
say nothing of which odds the Collapse and Granularity give (N28d, not yet understood).

Stated only: none.

## The second part: where a statement differs in its wording from the document

* d ≥ 2 is asked where the moment needs it and nowhere else: N22c (b) ⟺ (c), N27d's last part, N27e, N28a, N28c.
  With at most one coordinate every wedge is 0 (`wedge_eq_zero_of_card_le_one`): there M(O) = 0 for every odds
  (`N22c_dim_le_one`, `N28a_dim_le_one`), so in d = 1, (b) ⟺ (c) of N22c fails on the whole class with x_ov ≠ X₀.
  N22c (a) ⟺ (c) is proved for every d.
* N27c, N28a and N28c are for N ≥ 1, where the centres are defined (version 0.3); for N = 0 no centre can be formed
  (`N48a_centres_defined`), and M(O) = 0 (`N48a_moment_no_bodies`).
* N27d is written for N = 2, as the item states (the class of the author's msg_1435, two bodies); its step for the S
  of two bodies is `wedge_two_terms`. N27e is written with the odds on two options of its proof; it states also that
  the two bodies are apart in both options, and the item's closing sentence (the centre kept, the moment about X₀
  not 0).
* N28b: the hypothesis d ≥ 2 is kept as the item states it; the proof does not use it (Σ_a 𝓔_a p_a ∧ p_{a+1} ≠ 0
  already asks it). The proof uses N ≥ 2 of the item's N ≥ 3. The theorem holds for every odds Q of N27a with the
  product odds and the removed options of the item; `N28b_odds_exist` shows that such odds exist (0 < ρ < 1).
* N28b, its "Members" sentence: "the corners of a convex polygon in a plane, numbered in order round it" is written
  as `ConvexInOrder`: every other corner lies strictly on one side of the line through each edge, the same side for
  every edge (either order round the polygon). This characterization is this file's wording; the document gives
  none. That the shoelace sum is twice the area of the polygon's region is not written (no measure of the region is
  used): what carries "this is not zero" is that the shoelace sum is not 0 (`shoelace_ne_zero`). The theorem shows
  also that such corners are distinct places and that with equal amounts they meet N28b's balance.
* N28c: the statement is the item's; the proof differs from the document's in its route (removed places along one
  vector u with coefficients δ + εη, one real parameter ε chosen off a finite set, in place of the choice of (t, η)
  near 0). Its last sentence is proved for every N ≥ 1.
* N34b (ii) is written for an input b with SharesSumOne(b), WholeShares(b) and its occupied face passing: then
  Roll(b, b), and every roll from b keeps wtotal(q, ·) for every q. N34b (iii), N35a and N36a take item 5's premise
  (`ItemFivePremise`) as hypothesis.

## The second part: what is not written, and why

* N22d, N24a and N28d (NOT FIXED, NOT YET UNDERSTOOD): no mathematics to write. N23a is N22c. N25a is said above.
  N26a names a place in a file.
* Under S31 to S48: the model premises and definitions that only name items of the first part (N31a, N32a, N33a,
  N34a, N42a, N43a, N44a, N45a) are not written again; N39a names N9a and N11a; N37a names the odds of the Collapse
  premise (CM N1c), which this file does not join to item 5, as the document says under S37. N31b (COMPARISON SIDE),
  N33b, N35b, N38a, N41a, N41b (NOT STATED ON FILE), N33c (NOT FIXED), N40a (NOT YET UNDERSTOOD), N46a, N46b, N46c and
  N47a (OBSERVED): nothing in Lean.
* The document's toy calculations are not written.
* Nothing of general relativity, and nothing that selects or computes which outcome of a collapse occurs.
-/

namespace Premise.Conservation

noncomputable section

/-! ## Section 0: the events -/

/-- O1, O9 (section 0). An event: a moment T, a real number, and a place x in a type V that stands in the place of
ℝ³. Where an item speaks of a set of moments, it is a `Set ℝ` (N21f). -/
abbrev Event (V : Type*) : Type _ := ℝ × V

/-! ## Conservation of energy (no clock rate): N4a, N4b, N9a to N12b -/

section ConservationOfEnergy

variable {ι κ : Type*}

/-- N11a (DEFINITION), with O4, O5 and O12. The amount 𝓜 = (1/C²)·Σ_{e ∈ 𝓔} E_e of a finite set `s` of entries
(O4: any `Finset`, the empty set included; each member once, N10a) with the values `E e` (in A's units, by item 2;
no clock rate enters here). The number C (O5) comes with a proof of C ≠ 0, which `amount` takes as an argument: 𝓜
is defined exactly when C ≠ 0. -/
def amount (C : ℝ) (_hC : C ≠ 0) (s : Finset ι) (E : ι → ℝ) : ℝ := 1 / C ^ 2 * ∑ e ∈ s, E e

/-- N4a (MODEL PREMISE, the complete amount at every moment), with O4, O5, O9 and O12. With 𝓔(T) the entries at the
moment T (`ents T`, a finite set that may change from moment to moment) and E_e(T) their values in A's units
(`E T e`): 𝓜(T₁) = 𝓜(T₂) for every two moments T₁, T₂. Conservation of energy in the author's words (N32a, N33a):
no place, no observer and no clock rate. A predicate, never taken as given. -/
def SameAtEveryMoment (C : ℝ) (hC : C ≠ 0) (ents : ℝ → Finset ι) (E : ℝ → ι → ℝ) : Prop :=
  ∀ T₁ T₂ : ℝ, amount C hC (ents T₁) (E T₁) = amount C hC (ents T₂) (E T₂)

/-- N4b (i), the family of the item. Given values E_e : ℝ → ℝ for the entries e ≠ e₀ (the values of `E` at e₀ are
not read), put E_{e₀}(T) = C²K − Σ_{e ∈ 𝓔, e ≠ e₀} E_e(T). -/
def balancing [DecidableEq ι] (C K : ℝ) (s : Finset ι) (e₀ : ι) (E : ℝ → ι → ℝ) : ℝ → ι → ℝ :=
  fun T e => if e = e₀ then C ^ 2 * K - ∑ e' ∈ s.erase e₀, E T e' else E T e

/-- N4b (i) (MATHEMATICS, the premise fixes only the sum). Let 𝓔 be a finite set of entries, the same at every
moment, with at least two members; let K be real, e₀ ∈ 𝓔, and let E_e : ℝ → ℝ be any maps for e ≠ e₀. With
E_{e₀}(T) = C²K − Σ_{e ≠ e₀} E_e(T), N4a holds, with 𝓜(T) = K at every T. (The hypothesis of at least two members
is the item's; the proof does not use it.) The family is built to meet N4a: this derives no conservation. -/
theorem N4b_i [DecidableEq ι] (C : ℝ) (hC : C ≠ 0) (s : Finset ι) (_h2 : 2 ≤ s.card) (K : ℝ) (e₀ : ι)
    (he₀ : e₀ ∈ s) (E : ℝ → ι → ℝ) :
    (∀ T, amount C hC s (balancing C K s e₀ E T) = K) ∧
      SameAtEveryMoment C hC (fun _ => s) (balancing C K s e₀ E) := by
  have hK : ∀ T, amount C hC s (balancing C K s e₀ E T) = K := by
    intro T
    have hrest : ∑ e ∈ s.erase e₀, balancing C K s e₀ E T e = ∑ e ∈ s.erase e₀, E T e :=
      Finset.sum_congr rfl (fun e he => ite_eq_right (Finset.ne_of_mem_erase he))
    have hfirst : balancing C K s e₀ E T e₀ = C ^ 2 * K - ∑ e ∈ s.erase e₀, E T e := ite_eq_left rfl
    have hsum : ∑ e ∈ s, balancing C K s e₀ E T e = C ^ 2 * K := by
      rw [← Finset.add_sum_erase s _ he₀, hrest, hfirst, sub_add_cancel]
    unfold amount
    rw [hsum, ← mul_assoc, one_div_mul_cancel (pow_ne_zero 2 hC), one_mul]
  exact ⟨hK, fun T₁ T₂ => (hK T₁).trans (hK T₂).symm⟩

/-- N4b (ii) (MATHEMATICS). If 𝓔 has one member e at every moment, N4a holds exactly when E_e(T) is the same at
every T. -/
theorem N4b_ii (C : ℝ) (hC : C ≠ 0) (e : ι) (E : ℝ → ι → ℝ) :
    SameAtEveryMoment C hC (fun _ => {e}) E ↔ ∀ T₁ T₂ : ℝ, E T₁ e = E T₂ e := by
  have h1 : ∀ T, amount C hC {e} (E T) = 1 / C ^ 2 * E T e := fun T => by
    unfold amount
    rw [Finset.sum_singleton]
  constructor
  · intro h T₁ T₂
    have h' : amount C hC {e} (E T₁) = amount C hC {e} (E T₂) := h T₁ T₂
    rw [h1, h1] at h'
    exact mul_left_cancel₀ (one_div_ne_zero (pow_ne_zero 2 hC)) h'
  · intro h T₁ T₂
    show amount C hC {e} (E T₁) = amount C hC {e} (E T₂)
    rw [h1, h1, h T₁ T₂]

/-- N4b (iii) (MATHEMATICS). If 𝓔(T) is empty at every T, then 𝓜(T) = 0 at every T and N4a holds. -/
theorem N4b_iii (C : ℝ) (hC : C ≠ 0) (ents : ℝ → Finset ι) (E : ℝ → ι → ℝ) (h : ∀ T, ents T = ∅) :
    (∀ T, amount C hC (ents T) (E T) = 0) ∧ SameAtEveryMoment C hC ents E := by
  have h0 : ∀ T, amount C hC (ents T) (E T) = 0 := fun T => by
    unfold amount
    rw [h T, Finset.sum_empty, mul_zero]
  exact ⟨h0, fun T₁ T₂ => by rw [h0, h0]⟩

/-- N9a (DEFINITION, the kinds of entries), with O3 and O4. The entry labels of an arrangement of N bodies whose
potential energies are the members of a type U: the disjoint union (Fin N ⊕ Fin N) ⊕ U. Its members are the rest
entries R_i, the entries of motion K_i (i = 1, …, N, written as the members 0, …, N − 1 of `Fin N`) and the
potential energies U_k, k ∈ U. N = 0 is allowed (`Fin 0` is empty), and U may be empty. -/
abbrev Entry (N : ℕ) (U : Type*) : Type _ := (Fin N ⊕ Fin N) ⊕ U

/-- N9a. The rest entry R_i of body i. -/
def Entry.rest {N : ℕ} {U : Type*} (i : Fin N) : Entry N U := Sum.inl (Sum.inl i)

/-- N9a. The entry K_i of the energy of motion of body i. -/
def Entry.motion {N : ℕ} {U : Type*} (i : Fin N) : Entry N U := Sum.inl (Sum.inr i)

/-- N9a. The entry U_k of the potential energy k of the arrangement. -/
def Entry.pot {N : ℕ} {U : Type*} (k : U) : Entry N U := Sum.inr k

/-- N9a: a binding entry has a negative value. For the set `bind` of the potential energies that are bindings of a
bound arrangement: E(U_k) < 0 for every k in it. A condition on the values, written as a predicate. -/
def BindingNegative {N : ℕ} {U : Type*} (bind : Set U) (E : Entry N U → ℝ) : Prop :=
  ∀ k ∈ bind, E (Entry.pot k) < 0

/-- N9a: all these labels are different. Each kind is one to one, and no label of one kind is a label of
another. -/
theorem N9a_labels_differ (N : ℕ) (U : Type*) :
    Function.Injective (Entry.rest : Fin N → Entry N U) ∧
      Function.Injective (Entry.motion : Fin N → Entry N U) ∧
      Function.Injective (Entry.pot : U → Entry N U) ∧
      (∀ i i' : Fin N, (Entry.rest i : Entry N U) ≠ Entry.motion i') ∧
      (∀ (i : Fin N) (k : U), (Entry.rest i : Entry N U) ≠ Entry.pot k) ∧
      (∀ (i : Fin N) (k : U), (Entry.motion i : Entry N U) ≠ Entry.pot k) := by
  refine ⟨fun i i' h => ?_, fun i i' h => ?_, fun k k' h => ?_, fun i i' h => ?_, fun i k h => ?_,
    fun i k h => ?_⟩
  · simpa [Entry.rest] using h
  · simpa [Entry.motion] using h
  · simpa [Entry.pot] using h
  · simp [Entry.rest, Entry.motion] at h
  · simp [Entry.rest, Entry.pot] at h
  · simp [Entry.motion, Entry.pot] at h

/-- N9b (MATHEMATICS). |𝓔| = 2N + |𝒰|, for every N : ℕ and every finite type U of potential energies. -/
theorem N9b (N : ℕ) (U : Type*) [Fintype U] :
    (Finset.univ : Finset (Entry N U)).card = 2 * N + Fintype.card U := by
  simp only [Finset.card_univ, Fintype.card_sum, Fintype.card_fin]
  ring

/-- N9b, its case N = 0 with 𝒰 empty: 𝓔 is empty. -/
theorem N9b_zero (U : Type*) [Fintype U] [IsEmpty U] : (Finset.univ : Finset (Entry 0 U)) = ∅ := by
  ext x
  rcases x with (i | i) | k
  · exact i.elim0
  · exact i.elim0
  · exact isEmptyElim k

/-- N9b, its case N = 1 with 𝒰 empty: 𝓔 = {R_1, K_1} (R_1 and K_1 are `Entry.rest 0` and `Entry.motion 0`). -/
theorem N9b_one (U : Type*) [IsEmpty U] :
    (Set.univ : Set (Entry 1 U)) = {Entry.rest 0, Entry.motion 0} := by
  ext x
  simp only [Set.mem_univ, true_iff, Set.mem_insert_iff, Set.mem_singleton_iff]
  rcases x with (i | i) | k
  · exact Or.inl (congrArg (fun z : Fin 1 => (Sum.inl (Sum.inl z) : Entry 1 U)) (Subsingleton.elim i 0))
  · exact Or.inr (congrArg (fun z : Fin 1 => (Sum.inl (Sum.inr z) : Entry 1 U)) (Subsingleton.elim i 0))
  · exact isEmptyElim k

/-- N10a (DEFINITION). Each entry is a member of the set 𝓔, and a set holds each member once: the multiset of
members of a `Finset` has no member twice. -/
theorem N10a (s : Finset ι) : s.val.Nodup := s.nodup

/-- N10b (MATHEMATICS, what "once" changes). Let 𝓔 be finite, E : 𝓔 → ℝ, C ≠ 0, and let μ say how many times each
entry is added. Then (1/C²)Σ_e μ_e E_e − 𝓜 = (1/C²)Σ_e (μ_e − 1)E_e. For 𝓔 empty both sides are 0. -/
theorem N10b (C : ℝ) (hC : C ≠ 0) (s : Finset ι) (E : ι → ℝ) (μ : ι → ℕ) :
    1 / C ^ 2 * ∑ e ∈ s, (μ e : ℝ) * E e - amount C hC s E =
      1 / C ^ 2 * ∑ e ∈ s, ((μ e : ℝ) - 1) * E e := by
  unfold amount
  rw [← mul_sub, ← Finset.sum_sub_distrib]
  congr 1
  exact Finset.sum_congr rfl (fun e _ => by ring)

/-- N10b, its first consequence. Adding one entry e₁ twice and every other once changes the total by E_{e₁}/C²,
which is zero exactly when E_{e₁} = 0. -/
theorem N10b_twice [DecidableEq ι] (C : ℝ) (hC : C ≠ 0) (s : Finset ι) (E : ι → ℝ) (e₁ : ι) (he₁ : e₁ ∈ s) :
    (1 / C ^ 2 * ∑ e ∈ s, ((if e = e₁ then 2 else 1 : ℕ) : ℝ) * E e - amount C hC s E = E e₁ / C ^ 2) ∧
      (1 / C ^ 2 * ∑ e ∈ s, ((if e = e₁ then 2 else 1 : ℕ) : ℝ) * E e - amount C hC s E = 0 ↔
        E e₁ = 0) := by
  have hterm : ∀ e ∈ s, ((if e = e₁ then 2 else 1 : ℕ) : ℝ) * E e = E e + if e = e₁ then E e else 0 := by
    intro e _
    by_cases h : e = e₁
    · rw [ite_eq_left h, ite_eq_left h]
      push_cast
      ring
    · rw [ite_eq_right h, ite_eq_right h]
      push_cast
      ring
  have hsplit : ∑ e ∈ s, ((if e = e₁ then 2 else 1 : ℕ) : ℝ) * E e = ∑ e ∈ s, E e + E e₁ := by
    rw [Finset.sum_congr rfl hterm, Finset.sum_add_distrib, Finset.sum_ite_eq' s e₁ E, ite_eq_left he₁]
  have key : 1 / C ^ 2 * ∑ e ∈ s, ((if e = e₁ then 2 else 1 : ℕ) : ℝ) * E e - amount C hC s E =
      E e₁ / C ^ 2 := by
    rw [hsplit]
    unfold amount
    ring
  refine ⟨key, ?_⟩
  rw [key, div_eq_zero_iff, or_iff_left (pow_ne_zero 2 hC)]

/-- N10b, its second consequence. Leaving e₁ out (every other entry once) changes the total by −E_{e₁}/C². -/
theorem N10b_left_out [DecidableEq ι] (C : ℝ) (hC : C ≠ 0) (s : Finset ι) (E : ι → ℝ) (e₁ : ι)
    (he₁ : e₁ ∈ s) :
    1 / C ^ 2 * ∑ e ∈ s, ((if e = e₁ then 0 else 1 : ℕ) : ℝ) * E e - amount C hC s E = -E e₁ / C ^ 2 := by
  have hterm : ∀ e ∈ s, ((if e = e₁ then 0 else 1 : ℕ) : ℝ) * E e = E e - if e = e₁ then E e else 0 := by
    intro e _
    by_cases h : e = e₁
    · rw [ite_eq_left h, ite_eq_left h]
      push_cast
      ring
    · rw [ite_eq_right h, ite_eq_right h]
      push_cast
      ring
  have hsplit : ∑ e ∈ s, ((if e = e₁ then 0 else 1 : ℕ) : ℝ) * E e = ∑ e ∈ s, E e - E e₁ := by
    rw [Finset.sum_congr rfl hterm, Finset.sum_sub_distrib, Finset.sum_ite_eq' s e₁ E, ite_eq_left he₁]
  rw [hsplit]
  unfold amount
  ring

/-- N10c (MATHEMATICS; the identity of GEM-X1 line 300, SB-9). For all real G, c, E₁, E₂, U₁₂ with c ≠ 0:
2G(E₁/c²)/c² + 2G(E₂/c²)/c² + 2G(U₁₂/c²)/c² = 2G((E₁ + E₂ + U₁₂)/c²)/c². (The hypothesis c ≠ 0 is the item's; the
proof does not use it.) An identity for two bodies and one potential energy; its general form is N12a (i). -/
theorem N10c (G c E₁ E₂ U₁₂ : ℝ) (_hc : c ≠ 0) :
    2 * G * (E₁ / c ^ 2) / c ^ 2 + 2 * G * (E₂ / c ^ 2) / c ^ 2 + 2 * G * (U₁₂ / c ^ 2) / c ^ 2 =
      2 * G * ((E₁ + E₂ + U₁₂) / c ^ 2) / c ^ 2 := by
  ring

/-- N10d (MATHEMATICS; the identity of Damage.lean line 62). For every real c ≠ 0 and any real E₁, E₂, U, σ₁, σ₂:
(E₁/c² + σ₁) + (E₂/c² + σ₂) + (U/c² − σ₁ − σ₂) = (E₁ + E₂ + U)/c². (The hypothesis c ≠ 0 is the item's; the proof
does not use it.) An identity for two bodies and one potential energy; its general form is N12a (i). -/
theorem N10d (c E₁ E₂ U σ₁ σ₂ : ℝ) (_hc : c ≠ 0) :
    (E₁ / c ^ 2 + σ₁) + (E₂ / c ^ 2 + σ₂) + (U / c ^ 2 - σ₁ - σ₂) = (E₁ + E₂ + U) / c ^ 2 := by
  ring

/-- N11c (MATHEMATICS, zero bodies). If 𝓔 is empty, 𝓜 = 0. -/
theorem N11c (C : ℝ) (hC : C ≠ 0) (E : ι → ℝ) : amount C hC ∅ E = 0 := by
  unfold amount
  rw [Finset.sum_empty, mul_zero]

/-- N11c, in particular: 𝓜 = 0 for N = 0 with no potential energy. -/
theorem N11c_no_bodies (U : Type*) [Fintype U] [IsEmpty U] (C : ℝ) (hC : C ≠ 0) (E : Entry 0 U → ℝ) :
    amount C hC Finset.univ E = 0 := by
  rw [N9b_zero U]
  exact N11c C hC E

/-- N11d (MATHEMATICS, the sign), its first part. In the setting of N11a, 𝓜 > 0 exactly when Σ_e E_e > 0. -/
theorem N11d_sign (C : ℝ) (hC : C ≠ 0) (s : Finset ι) (E : ι → ℝ) :
    0 < amount C hC s E ↔ 0 < ∑ e ∈ s, E e := by
  have h2 : (0 : ℝ) < C ^ 2 := lt_of_le_of_ne (sq_nonneg C) (Ne.symm (pow_ne_zero 2 hC))
  unfold amount
  exact mul_pos_iff_of_pos_left (one_div_pos.2 h2)

/-- N11d (MATHEMATICS), its second part. Every real number y is the 𝓜 of some family: the one entry e with
E_e = yC². -/
theorem N11d_every (C : ℝ) (hC : C ≠ 0) (e : ι) (y : ℝ) : amount C hC {e} (fun _ => y * C ^ 2) = y := by
  unfold amount
  rw [Finset.sum_singleton, mul_comm y, ← mul_assoc, one_div_mul_cancel (pow_ne_zero 2 hC), one_mul]

/-- N12a. The amount of the piece j under the shares σ: 𝓜_j(σ) = (1/C²)Σ_{e ∈ 𝓔} σ_{ej} E_e. -/
def pieceAmount (C : ℝ) (_hC : C ≠ 0) (s : Finset ι) (E : ι → ℝ) (σ : ι → κ → ℝ) (j : κ) : ℝ :=
  1 / C ^ 2 * ∑ e ∈ s, σ e j * E e

/-- N12a (i) (MATHEMATICS, `complete_amount`). For a finite set t of pieces and shares σ with Σ_{j ∈ t} σ_{ej} = 1
for every e ∈ 𝓔: Σ_{j ∈ t} 𝓜_j(σ) = 𝓜. (If 𝓔 is empty every sum is 0; if t is empty and 𝓔 is not, the hypothesis
fails, so nothing is asserted.) -/
theorem N12a_i (C : ℝ) (hC : C ≠ 0) (s : Finset ι) (E : ι → ℝ) (t : Finset κ) (σ : ι → κ → ℝ)
    (hσ : ∀ e ∈ s, ∑ j ∈ t, σ e j = 1) :
    ∑ j ∈ t, pieceAmount C hC s E σ j = amount C hC s E := by
  unfold pieceAmount amount
  rw [← Finset.mul_sum, Finset.sum_comm]
  congr 1
  refine Finset.sum_congr rfl (fun e he => ?_)
  rw [← Finset.sum_mul, hσ e he, one_mul]

/-- N12a (ii) (MATHEMATICS). For two such shares σ and σ′: Σ_j 𝓜_j(σ) = Σ_j 𝓜_j(σ′). -/
theorem N12a_ii (C : ℝ) (hC : C ≠ 0) (s : Finset ι) (E : ι → ℝ) (t : Finset κ) (σ σ' : ι → κ → ℝ)
    (hσ : ∀ e ∈ s, ∑ j ∈ t, σ e j = 1) (hσ' : ∀ e ∈ s, ∑ j ∈ t, σ' e j = 1) :
    ∑ j ∈ t, pieceAmount C hC s E σ j = ∑ j ∈ t, pieceAmount C hC s E σ' j :=
  (N12a_i C hC s E t σ hσ).trans (N12a_i C hC s E t σ' hσ').symm

/-- N12a (iii) (MATHEMATICS). For every assignment π : 𝓔 → t (`assign`, with π(e) ∈ t for every e ∈ 𝓔), the shares
σ_{ej} = 1 if π(e) = j and 0 otherwise give Σ_j 𝓜_j = 𝓜: the total is the same for every assignment of the entries
to pieces. -/
theorem N12a_iii [DecidableEq κ] (C : ℝ) (hC : C ≠ 0) (s : Finset ι) (E : ι → ℝ) (t : Finset κ)
    (assign : ι → κ) (hassign : ∀ e ∈ s, assign e ∈ t) :
    ∑ j ∈ t, pieceAmount C hC s E (fun e j => if assign e = j then 1 else 0) j = amount C hC s E := by
  apply N12a_i C hC s E t
  intro e he
  show ∑ j ∈ t, (if assign e = j then (1 : ℝ) else 0) = 1
  rw [Finset.sum_ite_eq, ite_eq_left (hassign e he)]

/-- N11b (DEFINITION, a continuum of entries), with O4, O5 and O12. For a measurable space α of entries and a signed
measure E on α (finite real values): 𝓜 = E(α)/C², written (1/C²)·E(α). -/
def amountMeasure {α : Type*} [MeasurableSpace α] (C : ℝ) (_hC : C ≠ 0)
    (E : MeasureTheory.SignedMeasure α) : ℝ :=
  1 / C ^ 2 * E Set.univ

/-- N12b (MATHEMATICS, `complete_amount_measure`). For pieces A_i, measurable, pairwise disjoint, with union α,
indexed by a finite set or by the whole numbers (any index type with an encoding into ℕ): the series
Σ_i E(A_i)/C² converges to E(α)/C². -/
theorem N12b {α : Type*} [MeasurableSpace α] (C : ℝ) (hC : C ≠ 0) (E : MeasureTheory.SignedMeasure α)
    {β : Type*} [Encodable β] (A : β → Set α) (hA : ∀ i, MeasurableSet (A i))
    (hdisj : Pairwise (Function.onFun Disjoint A)) (hunion : ⋃ i, A i = Set.univ) :
    HasSum (fun i => 1 / C ^ 2 * E (A i)) (amountMeasure C hC E) := by
  have h := MeasureTheory.VectorMeasure.hasSum_of_disjoint_iUnion (v := E) hA hdisj
  rw [hunion] at h
  exact h.mul_left (1 / C ^ 2)

/-- N12b (MATHEMATICS), its last clause: any two such divisions give the same sum. -/
theorem N12b_two {α : Type*} [MeasurableSpace α] (C : ℝ) (hC : C ≠ 0) (E : MeasureTheory.SignedMeasure α)
    {β : Type*} [Encodable β] (A : β → Set α) (hA : ∀ i, MeasurableSet (A i))
    (hdA : Pairwise (Function.onFun Disjoint A)) (huA : ⋃ i, A i = Set.univ)
    {γ : Type*} [Encodable γ] (B : γ → Set α) (hB : ∀ j, MeasurableSet (B j))
    (hdB : Pairwise (Function.onFun Disjoint B)) (huB : ⋃ j, B j = Set.univ) :
    ∑' i, 1 / C ^ 2 * E (A i) = ∑' j, 1 / C ^ 2 * E (B j) :=
  (N12b C hC E A hA hdA huA).tsum_eq.trans (N12b C hC E B hB hdB huB).tsum_eq.symm

end ConservationOfEnergy

/-! ## Each observer's reading (with the clock rate): N14a to N18a -/

section EachObserversReading

/-- N14a (DEFINITION), with O7 and O9. A reading: a real number E^loc (`value`) that the observer on a platform at
the place x (`place`) assigns to an energy at the moment T (`moment`), in that observer's units. The observer is
only its moment and place (O7). -/
structure Reading (V : Type*) where
  /-- the moment T -/
  moment : ℝ
  /-- the place x -/
  place : V
  /-- the value E^loc, in the observer's units -/
  value : ℝ

/-- N15a (DEFINITION), with O1, O7, O8, O9 and O10. For an event p = (T, x) in D_f and a reading E:
conv_p(E) = f(T, x)·E, its value in the units of the observer A at infinite distance. The clock rate f (O10) is a
map on events with the set `Df` of the events at which it is given; `toA` takes a proof that p ∈ D_f, so it reads f
only on D_f. -/
def toA {V : Type*} (Df : Set (Event V)) (f : Event V → ℝ) (p : Event V) (_hp : p ∈ Df) (E : ℝ) : ℝ :=
  f p * E

/-- N15b (MATHEMATICS). For each event p in D_f, conv_p is linear; it is one to one exactly when f(p) ≠ 0; and if
f(p) = 0, every reading converts to 0. -/
theorem N15b {V : Type*} (Df : Set (Event V)) (f : Event V → ℝ) (p : Event V) (hp : p ∈ Df) :
    (∀ E E' : ℝ, toA Df f p hp (E + E') = toA Df f p hp E + toA Df f p hp E') ∧
      (∀ c E : ℝ, toA Df f p hp (c * E) = c * toA Df f p hp E) ∧
      (Function.Injective (toA Df f p hp) ↔ f p ≠ 0) ∧
      (f p = 0 → ∀ E : ℝ, toA Df f p hp E = 0) := by
  refine ⟨fun E E' => ?_, fun c E => ?_, ⟨fun hinj hf => ?_, fun hf E E' h => ?_⟩, fun hf E => ?_⟩
  · unfold toA
    ring
  · unfold toA
    ring
  · have h01 : toA Df f p hp 0 = toA Df f p hp 1 := by
      unfold toA
      rw [hf]
      ring
    exact zero_ne_one (hinj h01)
  · unfold toA at h
    exact mul_left_cancel₀ hf h
  · unfold toA
    rw [hf, zero_mul]

/-- N15c (MATHEMATICS). Let (T, x) and (T, y) be in D_f with f(T, x) ≠ 0. If the readings E_x at x and E_y at y
have the same value in A's units, then E_x = (f(T, y)/f(T, x))·E_y; and where f(T, y) = 0, E_x = 0. -/
theorem N15c {V : Type*} (Df : Set (Event V)) (f : Event V → ℝ) (T : ℝ) (x y : V) (hx : (T, x) ∈ Df)
    (hy : (T, y) ∈ Df) (hfx : f (T, x) ≠ 0) (Ex Ey : ℝ)
    (h : toA Df f (T, x) hx Ex = toA Df f (T, y) hy Ey) :
    Ex = f (T, y) / f (T, x) * Ey ∧ (f (T, y) = 0 → Ex = 0) := by
  unfold toA at h
  refine ⟨?_, fun hfy => ?_⟩
  · rw [div_mul_eq_mul_div, eq_div_iff hfx, mul_comm Ex]
    exact h
  · rw [hfy, zero_mul] at h
    exact (mul_eq_zero.1 h).resolve_left hfx

/-- N17a (DEFINITION, `ConservedOn`), with O1, O10, O11 and O12. For a set D of events inside D_f (the proof `_hD`)
and the amount m (O11): Cons(D) means that f(T, x)·m(T, x) = 𝓜 at every (T, x) in D. Here 𝓜 is any real number
`M`; the premise N17c takes 𝓜 of N11a. -/
def Cons {V : Type*} (Df : Set (Event V)) (f m : Event V → ℝ) (M : ℝ) (D : Set (Event V))
    (_hD : D ⊆ Df) : Prop :=
  ∀ p ∈ D, f p * m p = M

/-- N17b (DEFINITION, the relation of the Lean on file), with O11 and O13. For the function Λ (`Lam`: an event and
an amount give a continuous linear map from V to ℝ), the amount m and the holding acceleration g:
Rel(Λ, m, g, D) means g(p) = Λ(p)(m(p)) at every p in D. -/
def Rel {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V] (Lam : Event V → ℝ → (V →L[ℝ] ℝ))
    (m : Event V → ℝ) (g : Event V → (V →L[ℝ] ℝ)) (D : Set (Event V)) : Prop :=
  ∀ p ∈ D, g p = Lam p (m p)

/-- N17c (MODEL PREMISE, item 3), with O1, O7, O10, O11, O12 and O13. D_f is every event (the set of all events is
passed as D_f), and Cons holds on every event with 𝓜 of N11a, whatever its value: f(T, x)·m(T, x) = 𝓜 at every
moment T and every place x; and m(T, x) is the amount that Λ(T, x) takes as its argument,
g(T, x) = Λ(T, x)(m(T, x)), at every event. A structure of two propositions, never taken as given. -/
structure ReadingPremise {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V] {ι : Type*}
    (f m : Event V → ℝ) (Lam : Event V → ℝ → (V →L[ℝ] ℝ)) (g : Event V → (V →L[ℝ] ℝ)) (C : ℝ)
    (hC : C ≠ 0) (s : Finset ι) (E : ι → ℝ) : Prop where
  /-- f(T, x)·m(T, x) = 𝓜 at every event, D_f being every event -/
  cons : Cons Set.univ f m (amount C hC s E) Set.univ Set.Subset.rfl
  /-- g(T, x) = Λ(T, x)(m(T, x)) at every event -/
  rel : Rel Lam m g Set.univ

/-- N17d (MATHEMATICS). If 𝓜 ≠ 0 and Cons(D), then f(p) ≠ 0 and m(p) ≠ 0 at every p ∈ D. -/
theorem N17d {V : Type*} (Df : Set (Event V)) (f m : Event V → ℝ) (M : ℝ) (D : Set (Event V)) (hD : D ⊆ Df)
    (hM : M ≠ 0) (h : Cons Df f m M D hD) : ∀ p ∈ D, f p ≠ 0 ∧ m p ≠ 0 := by
  intro p hp
  have e : f p * m p = M := h p hp
  constructor
  · intro hf
    rw [hf, zero_mul] at e
    exact hM e.symm
  · intro hm
    rw [hm, mul_zero] at e
    exact hM e.symm

/-- N17d, its consequence for N17c: with 𝓜 ≠ 0, N17c asks f to be given and not zero at every moment and every
place, and m not zero there. -/
theorem N17d_premise {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V] {ι : Type*} (f m : Event V → ℝ)
    (Lam : Event V → ℝ → (V →L[ℝ] ℝ)) (g : Event V → (V →L[ℝ] ℝ)) (C : ℝ) (hC : C ≠ 0) (s : Finset ι)
    (E : ι → ℝ) (h : ReadingPremise f m Lam g C hC s E) (hM : amount C hC s E ≠ 0) :
    ∀ p, f p ≠ 0 ∧ m p ≠ 0 :=
  fun p => N17d Set.univ f m _ Set.univ Set.Subset.rfl hM h.cons p (Set.mem_univ p)

/-- N17e (MATHEMATICS). If 𝓜 = 0 (for example 𝓔 empty, N11c), Cons(D) holds exactly when, at every p ∈ D,
f(p) = 0 or m(p) = 0. -/
theorem N17e {V : Type*} (Df : Set (Event V)) (f m : Event V → ℝ) (M : ℝ) (D : Set (Event V)) (hD : D ⊆ Df)
    (hM : M = 0) : Cons Df f m M D hD ↔ ∀ p ∈ D, f p = 0 ∨ m p = 0 := by
  subst hM
  exact ⟨fun h p hp => mul_eq_zero.1 (h p hp), fun h p hp => mul_eq_zero.2 (h p hp)⟩

/-- N17f (MATHEMATICS). Cons(D) gives f(p)m(p) = f(q)m(q) for all p, q ∈ D. Conversely, if f·m takes one value at
every point of D, then Cons(D) holds for 𝓜 equal to that value (its value at any p₀ ∈ D; a nonempty D has one). For
D empty, Cons(D) holds for every 𝓜. -/
theorem N17f {V : Type*} (Df : Set (Event V)) (f m : Event V → ℝ) (M : ℝ) (D : Set (Event V)) (hD : D ⊆ Df) :
    (Cons Df f m M D hD → ∀ p ∈ D, ∀ q ∈ D, f p * m p = f q * m q) ∧
      ((∀ p ∈ D, ∀ q ∈ D, f p * m p = f q * m q) → ∀ p₀ ∈ D, Cons Df f m (f p₀ * m p₀) D hD) ∧
      (D = ∅ → ∀ M' : ℝ, Cons Df f m M' D hD) := by
  refine ⟨fun h p hp q hq => (h p hp).trans (h q hq).symm, fun h p₀ hp₀ p hp => h p hp p₀ hp₀,
    fun hD0 M' p hp => ?_⟩
  rw [hD0] at hp
  simp at hp

/-- A nonzero continuous linear map V → ℝ takes a nonzero value somewhere (used in N17g). -/
theorem some_point_not_zero {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V] (ell : V →L[ℝ] ℝ)
    (hell : ell ≠ 0) : ∃ x, ell x ≠ 0 := by
  obtain ⟨x, hx⟩ := DFunLike.exists_ne hell
  exact ⟨x, by simpa using hx⟩

/-- O13: on a space of finite dimension every linear map to ℝ is continuous, so the continuous linear maps
V →L[ℝ] ℝ used for Λ and g are the document's linear maps from ℝ³ to ℝ. -/
theorem linear_maps_are_continuous {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V] [FiniteDimensional ℝ V]
    (φ : V →ₗ[ℝ] ℝ) : ∃ ψ : V →L[ℝ] ℝ, ∀ x, ψ x = φ x :=
  ⟨⟨φ, φ.continuous_of_finiteDimensional⟩, fun _ => rfl⟩

/-- N17g (i) (MATHEMATICS, what Λ carries). Cons(D) contains neither Λ nor g (`Cons` takes neither): for given f,
m and D it holds, or fails, for every Λ and g alike. Written: with any two choices of Λ and g that meet the relation
of N17b, Cons(D) holds with both or fails with both. -/
theorem N17g_i {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V] (Df : Set (Event V)) (f m : Event V → ℝ)
    (M : ℝ) (D : Set (Event V)) (hD : D ⊆ Df) :
    (∀ (Lam₁ Lam₂ : Event V → ℝ → (V →L[ℝ] ℝ)) (g₁ g₂ : Event V → (V →L[ℝ] ℝ)),
        Cons Df f m M D hD ∧ Rel Lam₁ m g₁ D → Rel Lam₂ m g₂ D → Cons Df f m M D hD ∧ Rel Lam₂ m g₂ D) ∧
      (¬ Cons Df f m M D hD → ∀ (Lam : Event V → ℝ → (V →L[ℝ] ℝ)) (g : Event V → (V →L[ℝ] ℝ)),
        ¬ (Cons Df f m M D hD ∧ Rel Lam m g D)) :=
  ⟨fun _ _ _ _ h h₂ => ⟨h.1, h₂⟩, fun hn _ _ h => hn h.1⟩

/-- N17g (ii) (MATHEMATICS), the first case of its proof. If Λ(p)(a) = 0 for every a: where g(p) = 0 the set
{a ∈ ℝ : Λ(p)(a) = g(p)} is all of ℝ, and where g(p) ≠ 0 it is empty. -/
theorem N17g_ii_zero_map {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]
    (Lam : Event V → ℝ → (V →L[ℝ] ℝ)) (g : Event V → (V →L[ℝ] ℝ)) (p : Event V) (h0 : ∀ a, Lam p a = 0) :
    (g p = 0 → {a : ℝ | Lam p a = g p} = Set.univ) ∧ (g p ≠ 0 → {a : ℝ | Lam p a = g p} = ∅) := by
  constructor
  · intro hg
    ext a
    simp [h0 a, hg]
  · intro hg
    ext a
    simp [h0 a, Ne.symm hg]

/-- N17g (ii) (MATHEMATICS), the second case of its proof. If Λ(p)(a) = a·ℓ for a nonzero continuous linear map ℓ
and g(p) = b·ℓ, the set {a ∈ ℝ : Λ(p)(a) = g(p)} is the one point b. -/
theorem N17g_ii_line {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]
    (Lam : Event V → ℝ → (V →L[ℝ] ℝ)) (g : Event V → (V →L[ℝ] ℝ)) (p : Event V) (ell : V →L[ℝ] ℝ)
    (hell : ell ≠ 0) (b : ℝ) (hΛ : ∀ a, Lam p a = a • ell) (hg : g p = b • ell) :
    {a : ℝ | Lam p a = g p} = {b} := by
  obtain ⟨x, hx⟩ := some_point_not_zero ell hell
  ext a
  simp only [Set.mem_ofPred_eq, Set.mem_singleton_iff, hΛ a, hg]
  constructor
  · intro h
    have e := congrArg (fun φ : V →L[ℝ] ℝ => φ x) h
    simp only [smul_apply, smul_eq_mul] at e
    exact mul_right_cancel₀ hx e
  · intro h
    rw [h]

/-- N17g (ii) (MATHEMATICS), its first sentence: for given Λ, g and p the set {a ∈ ℝ : Λ(p)(a) = g(p)} can be
empty, one point, or more than one point. Proved for every place space V with a nonzero member (ℝ³ is one); a
nonzero continuous linear map V → ℝ then exists (the library's Hahn-Banach theorem, `exists_dual_vector'`). For V
of dimension zero the set is all of ℝ for every Λ and g (`N17g_ii_dim_zero`). -/
theorem N17g_ii_cases {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V] [Nontrivial V] (p : Event V) :
    (∃ (Lam : Event V → ℝ → (V →L[ℝ] ℝ)) (g : Event V → (V →L[ℝ] ℝ)), {a : ℝ | Lam p a = g p} = ∅) ∧
      (∃ (Lam : Event V → ℝ → (V →L[ℝ] ℝ)) (g : Event V → (V →L[ℝ] ℝ)) (a₀ : ℝ),
        {a : ℝ | Lam p a = g p} = {a₀}) ∧
      (∃ (Lam : Event V → ℝ → (V →L[ℝ] ℝ)) (g : Event V → (V →L[ℝ] ℝ)) (a₁ a₂ : ℝ),
        a₁ ≠ a₂ ∧ Lam p a₁ = g p ∧ Lam p a₂ = g p) := by
  obtain ⟨ell, hell, -⟩ := exists_dual_vector' ℝ (0 : V)
  have hne : ell ≠ 0 := fun h => by
    rw [h, norm_zero] at hell
    exact zero_ne_one hell
  refine ⟨⟨fun _ _ => 0, fun _ => ell, ?_⟩, ⟨fun _ a => a • ell, fun _ => (0 : ℝ) • ell, 0, ?_⟩,
    ⟨fun _ _ => 0, fun _ => 0, 0, 1, zero_ne_one, rfl, rfl⟩⟩
  · exact (N17g_ii_zero_map (fun (_ : Event V) (_ : ℝ) => (0 : V →L[ℝ] ℝ)) (fun _ => ell) p
      (fun _ => rfl)).2 hne
  · exact N17g_ii_line (fun (_ : Event V) (a : ℝ) => a • ell) (fun _ => (0 : ℝ) • ell) p ell hne 0
      (fun _ => rfl) rfl

/-- N17g (ii), the case the item does not cover: for V of dimension zero (a type with one member) every continuous
linear map V → ℝ is 0, so the set {a ∈ ℝ : Λ(p)(a) = g(p)} is all of ℝ for every Λ, g and p. -/
theorem N17g_ii_dim_zero {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V] [Subsingleton V]
    (Lam : Event V → ℝ → (V →L[ℝ] ℝ)) (g : Event V → (V →L[ℝ] ℝ)) (p : Event V) :
    {a : ℝ | Lam p a = g p} = Set.univ := by
  ext a
  simp only [Set.mem_ofPred_eq, Set.mem_univ, iff_true]
  ext x
  rw [Subsingleton.elim x 0, map_zero, map_zero]

/-- N17g (ii) (MATHEMATICS), its second sentence: the set {a ∈ ℝ : Λ(p)(a) = w} has at most one point for every
value w of g(p) exactly when a ↦ Λ(p)(a) is one to one. -/
theorem N17g_ii_injective {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]
    (Lam : Event V → ℝ → (V →L[ℝ] ℝ)) (p : Event V) :
    (∀ w : V →L[ℝ] ℝ, {a : ℝ | Lam p a = w}.Subsingleton) ↔ Function.Injective (Lam p) := by
  constructor
  · intro h a₁ a₂ e
    exact h (Lam p a₂) e rfl
  · intro hinj w a₁ h₁ a₂ h₂
    exact hinj (Eq.trans h₁ (Eq.symm h₂))

/-- N17g, its closing sentence (version 0.3) with its example. The words "the amount that ... holds" name one
number at p exactly when the set {a ∈ ℝ : Λ(p)(a) = g(p)} has exactly one point; for one given value g(p), one to
one is not needed: for a nonzero linear map ℓ, a real a₀ and g(p) = 0, Λ(p)(a) = (a − a₀)²·ℓ gives exactly the point
a₀, while a₀ + 1 and a₀ − 1 give the same map, so a ↦ Λ(p)(a) is not one to one. For every nonzero ℓ and every
a₀. -/
theorem N17g_closing {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]
    (Lam : Event V → ℝ → (V →L[ℝ] ℝ)) (g : Event V → (V →L[ℝ] ℝ)) (p : Event V) (ell : V →L[ℝ] ℝ)
    (hell : ell ≠ 0) (a₀ : ℝ) (hΛ : ∀ a, Lam p a = (a - a₀) ^ 2 • ell) (hg : g p = 0) :
    {a : ℝ | Lam p a = g p} = {a₀} ∧ (∃! a, Lam p a = g p) ∧ Lam p (a₀ + 1) = Lam p (a₀ - 1) ∧
      ¬ Function.Injective (Lam p) := by
  obtain ⟨x, hx⟩ := some_point_not_zero ell hell
  have hset : {a : ℝ | Lam p a = g p} = {a₀} := by
    ext a
    simp only [Set.mem_ofPred_eq, Set.mem_singleton_iff, hΛ a, hg]
    constructor
    · intro h
      have e := congrArg (fun φ : V →L[ℝ] ℝ => φ x) h
      simp only [smul_apply, smul_eq_mul, zero_apply] at e
      have h2 : (a - a₀) ^ 2 = 0 := (mul_eq_zero.1 e).resolve_right hx
      have h3 : a - a₀ = 0 := (pow_eq_zero_iff two_ne_zero).1 h2
      linarith
    · intro h
      rw [h, sub_self]
      simp
  have heq : Lam p (a₀ + 1) = Lam p (a₀ - 1) := by
    rw [hΛ, hΛ]
    congr 1
    ring
  refine ⟨hset, ⟨a₀, ?_, fun a ha => ?_⟩, heq, fun hinj => ?_⟩
  · have hmem : a₀ ∈ {a : ℝ | Lam p a = g p} := by
      rw [hset]
      exact Set.mem_singleton a₀
    exact hmem
  · have hmem : a ∈ {a : ℝ | Lam p a = g p} := ha
    rw [hset] at hmem
    exact hmem
  · have h1 := hinj heq
    linarith

/-- N18a (MATHEMATICS; ConservationGeneral.lean line 172 of the Lean on file). If f(p) ≠ 0 at every p ∈ D, then
Cons(D) holds exactly when m(p) = 𝓜/f(p) at every p ∈ D. No sign of 𝓜 and no Λ is used; for every real 𝓜. -/
theorem N18a {V : Type*} (Df : Set (Event V)) (f m : Event V → ℝ) (M : ℝ) (D : Set (Event V)) (hD : D ⊆ Df)
    (hf : ∀ p ∈ D, f p ≠ 0) : Cons Df f m M D hD ↔ ∀ p ∈ D, m p = M / f p := by
  constructor
  · intro h p hp
    rw [eq_div_iff (hf p hp), mul_comm]
    exact h p hp
  · intro h p hp
    have e := h p hp
    rw [eq_div_iff (hf p hp), mul_comm] at e
    exact e

end EachObserversReading

/-! ## Momentum (no clock rate): N19a to N21g -/

section Momentum

/-- O3 and O14 (N19a, N21a). For each body i = 1, …, N (the members of `Fin N`, for every N : ℕ, zero included) a
map from the moments into V: the momentum p_i or the force F_i. V stands in the place of ℝ³. -/
abbrev BodyMaps (N : ℕ) (V : Type*) : Type _ := Fin N → ℝ → V

/-- N19a (DEFINITION). P(T) = Σ_i p_i(T). -/
def total {N : ℕ} {V : Type*} [AddCommMonoid V] (p : BodyMaps N V) (T : ℝ) : V := ∑ i, p i T

/-- N19a (DEFINITION). The row's "momentum at every moment" is the form P(T₁) = P(T₂) for every two moments. A
form, not taken as given. -/
def TotalSame {N : ℕ} {V : Type*} [AddCommMonoid V] (p : BodyMaps N V) : Prop :=
  ∀ T₁ T₂ : ℝ, total p T₁ = total p T₂

/-- N19a: P = 0 for N = 0. -/
theorem N19a_zero {V : Type*} [AddCommMonoid V] (p : BodyMaps 0 V) (T : ℝ) : total p T = 0 := by
  unfold total
  exact Fin.sum_univ_zero _

/-- N20a (MODEL PREMISE), with O3, O9 and O14. Each force F_i(T) is a map of the arrangement at the moment T alone:
there are maps Φ_i with F_i(T) = Φ_i(Z(T)) at every T, where Z(T), a member of a type A, holds the places and the
amounts of energy at T. What Z(T) holds, and the maps Φ_i, are not stated on file (N20b): A and Z are arguments. -/
def ForcesAtOnce {N : ℕ} {V A : Type*} (Z : ℝ → A) (F : BodyMaps N V) : Prop :=
  ∃ Φ : Fin N → A → V, ∀ i T, F i T = Φ i (Z T)

/-- N20c (MATHEMATICS, CM N14a; OC COL-9). Let W be a real vector space, d ∈ W with d ≠ 0, Y₀ ∈ W, T₁, T₂ ∈ ℝ, and
Y(T) = Y₀ + [T ≥ T₁]·d − [T ≥ T₂]·d, with [·] equal to 1 when the condition holds and 0 otherwise. Then Y(T) = Y₀ at
every T exactly when T₁ = T₂. -/
theorem N20c {W : Type*} [AddCommGroup W] [Module ℝ W] (d Y₀ : W) (hd : d ≠ 0) (T₁ T₂ : ℝ) :
    (∀ T : ℝ, Y₀ + (if T₁ ≤ T then (1 : ℝ) else 0) • d - (if T₂ ≤ T then (1 : ℝ) else 0) • d = Y₀) ↔
      T₁ = T₂ := by
  constructor
  · intro h
    by_contra hne
    rcases lt_or_gt_of_ne hne with hlt | hgt
    · have e := h T₁
      rw [ite_eq_left (le_refl T₁), ite_eq_right (not_le.2 hlt), one_smul, zero_smul, sub_zero] at e
      have e2 : d = (Y₀ + d) - Y₀ := by abel
      rw [e, sub_self] at e2
      exact hd e2
    · have e := h T₂
      rw [ite_eq_right (not_le.2 hgt), ite_eq_left (le_refl T₂), zero_smul, one_smul, add_zero] at e
      have e2 : d = Y₀ - (Y₀ - d) := by abel
      rw [e, sub_self] at e2
      exact hd e2
  · intro h T
    rw [h]
    abel

/-- N20c, its remark: for d = 0, Y = Y₀ for every T₁, T₂. -/
theorem N20c_d_zero {W : Type*} [AddCommGroup W] [Module ℝ W] (Y₀ : W) (T₁ T₂ T : ℝ) :
    Y₀ + (if T₁ ≤ T then (1 : ℝ) else 0) • (0 : W) - (if T₂ ≤ T then (1 : ℝ) else 0) • (0 : W) = Y₀ := by
  simp

/-- N21b (MODEL PREMISE), with O3, O9 and O14. Σ_{i=1}^{N} F_i(T) = 0 at every T ∈ ℝ. A predicate, never taken as
given. -/
def ForcesAddToZero {N : ℕ} {V : Type*} [AddCommMonoid V] (F : BodyMaps N V) : Prop :=
  ∀ T : ℝ, ∑ i, F i T = 0

/-- N21c (MODEL PREMISE, A4; marked IMPORT on file), with O14. Each p_i has a derivative at every T, and
dp_i/dT(T) = F_i(T). A predicate, never taken as given. -/
def RateIsForce {N : ℕ} {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V] (p F : BodyMaps N V) : Prop :=
  ∀ i T, HasDerivAt (p i) (F i T) T

/-- N21d (MATHEMATICS, `momentum_conserved`). Under N21b and N21c, P(T₁) = P(T₂) for all T₁, T₂ ∈ ℝ. For every
N : ℕ, zero and one included. -/
theorem N21d {N : ℕ} {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V] (p F : BodyMaps N V)
    (hF : ForcesAddToZero F) (hp : RateIsForce p F) (T₁ T₂ : ℝ) : total p T₁ = total p T₂ := by
  have hd : ∀ T, HasDerivAt (fun t => total p t) 0 T := by
    intro T
    have h2 : HasDerivAt (fun y => ∑ i, p i y) (∑ i, F i T) T := HasDerivAt.fun_sum (fun i _ => hp i T)
    rw [hF T] at h2
    exact h2
  exact is_const_of_deriv_eq_zero (fun T => (hd T).differentiableAt) (fun T => (hd T).deriv) T₁ T₂

/-- N21e (MATHEMATICS, the converse). If each p_i has the derivative F_i at every T (N21c) and P(T₁) = P(T₂) for
all T₁, T₂, then Σ_i F_i(T) = 0 at every T. The document's equivalence under its stated hypothesis N21c. -/
theorem N21e {N : ℕ} {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V] (p F : BodyMaps N V)
    (hp : RateIsForce p F) (hP : TotalSame p) : ForcesAddToZero F := by
  intro T
  have h1 : HasDerivAt (fun y => ∑ i, p i y) (∑ i, F i T) T := HasDerivAt.fun_sum (fun i _ => hp i T)
  have hc : (fun y => ∑ i, p i y) = fun _ => ∑ i, p i T := funext fun y => hP y T
  rw [hc] at h1
  exact h1.unique (hasDerivAt_const _ _)

/-- N21d with N21e: where N21c holds, the item's two forms, the forces adding to zero and Σ_i p_i(T) the same at
every moment, say the same. -/
theorem N21d_iff_N21e {N : ℕ} {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V] (p F : BodyMaps N V)
    (hp : RateIsForce p F) : ForcesAddToZero F ↔ TotalSame p :=
  ⟨fun hF T₁ T₂ => N21d p F hF hp T₁ T₂, N21e p F hp⟩

/-- N21f. A set I ⊆ ℝ is an interval when it holds [a, b] for every a < b in it; the empty set and a single point
are intervals. -/
def IsInterval (I : Set ℝ) : Prop := ∀ a ∈ I, ∀ b ∈ I, a < b → Set.Icc a b ⊆ I

/-- N21f. N21b on a set of moments: Σ_i F_i(T) = 0 at every T in the set. -/
def ForcesAddToZeroOn {N : ℕ} {V : Type*} [AddCommMonoid V] (Ts : Set ℝ) (F : BodyMaps N V) : Prop :=
  ∀ T ∈ Ts, ∑ i, F i T = 0

/-- N21f. N21c on a set of moments: at every T in the set, F_i(T) is the derivative of p_i within the set (which
reads p_i only on the set). On an open set it is the derivative at T. -/
def RateIsForceOn {N : ℕ} {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V] (Ts : Set ℝ)
    (p F : BodyMaps N V) : Prop :=
  ∀ i, ∀ T ∈ Ts, HasDerivWithinAt (p i) (F i T) Ts T

/-- N21f (i) (MATHEMATICS, the "then" needs the moments to fill an interval). For every N ≥ 1 and every open set of
moments that is not an interval, there are p_1, …, p_N and F_1, …, F_N that meet N21b and N21c on the set and give
P two different values on it. Proved for every V with a nonzero member (ℝ³ is one); for V of dimension zero see
`N21f_i_dim_zero`. (The hypothesis that the set is open is the item's; the proof does not use it.) -/
theorem N21f_i {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V] [Nontrivial V] (N : ℕ) (hN : 1 ≤ N)
    (Ts : Set ℝ) (_hopen : IsOpen Ts) (hnot : ¬ IsInterval Ts) :
    ∃ p F : BodyMaps N V, ForcesAddToZeroOn Ts F ∧ RateIsForceOn Ts p F ∧
      ∃ a ∈ Ts, ∃ b ∈ Ts, total p a ≠ total p b := by
  have hex : ∃ a ∈ Ts, ∃ b ∈ Ts, a < b ∧ ∃ c, a ≤ c ∧ c ≤ b ∧ c ∉ Ts := by
    by_contra hno
    apply hnot
    intro a ha b hb hab c hc
    by_contra hcT
    exact hno ⟨a, ha, b, hb, hab, c, hc.1, hc.2, hcT⟩
  obtain ⟨a, ha, b, hb, _, c, hac, hcb, hcT⟩ := hex
  obtain ⟨w, hw⟩ := exists_ne (0 : V)
  have hac' : a < c := lt_of_le_of_ne hac (fun h => hcT (by rw [← h]; exact ha))
  have hcb' : c < b := lt_of_le_of_ne hcb (fun h => hcT (by rw [h]; exact hb))
  have i₀ : Fin N := ⟨0, Nat.lt_of_lt_of_le Nat.zero_lt_one hN⟩
  refine ⟨fun i t => if i = i₀ then (if t < c then (0 : V) else w) else 0, fun _ _ => 0, ?_, ?_, a, ha, b, hb,
    ?_⟩
  · intro T _
    simp
  · intro i T hT
    have hTc : T ≠ c := fun h => hcT (by rw [← h]; exact hT)
    rcases lt_or_gt_of_ne hTc with hlt | hgt
    · have hev : (fun t : ℝ => if i = i₀ then (if t < c then (0 : V) else w) else 0) =ᶠ[nhds T]
          fun _ => (0 : V) := by
        filter_upwards [Iio_mem_nhds hlt] with t ht
        have ht' : t < c := ht
        simp [ht']
      have hconst : HasDerivAt (fun _ : ℝ => (0 : V)) 0 T := hasDerivAt_const _ _
      exact (hconst.congr_of_eventuallyEq hev).hasDerivWithinAt
    · have hev : (fun t : ℝ => if i = i₀ then (if t < c then (0 : V) else w) else 0) =ᶠ[nhds T]
          fun _ => (if i = i₀ then w else 0) := by
        filter_upwards [Ioi_mem_nhds hgt] with t ht
        have ht' : ¬ t < c := not_lt.2 (le_of_lt ht)
        simp [ht']
      have hconst : HasDerivAt (fun _ : ℝ => (if i = i₀ then w else 0 : V)) 0 T := hasDerivAt_const _ _
      exact (hconst.congr_of_eventuallyEq hev).hasDerivWithinAt
  · have hA : ∀ i : Fin N, (if i = i₀ then (if a < c then (0 : V) else w) else 0) = 0 := fun i => by
      simp [hac']
    have hB : ∑ i : Fin N, (if i = i₀ then (if b < c then (0 : V) else w) else 0) = w := by
      simp [not_lt.2 (le_of_lt hcb')]
    show ∑ i, (if i = i₀ then (if a < c then (0 : V) else w) else 0) ≠
      ∑ i, (if i = i₀ then (if b < c then (0 : V) else w) else 0)
    rw [Finset.sum_eq_zero (fun i _ => hA i), hB]
    exact fun h => hw h.symm

/-- N21f (i), the case the item does not cover: for V of dimension zero (a type with one member) every momentum is
0, so P takes one value at every two moments. -/
theorem N21f_i_dim_zero {N : ℕ} {V : Type*} [AddCommMonoid V] [Subsingleton V] (p : BodyMaps N V) (a b : ℝ) :
    total p a = total p b :=
  Subsingleton.elim _ _

/-- N21f (ii) (MATHEMATICS). For N = 0, P = 0 on every set of moments, so the "then" holds there. -/
theorem N21f_ii {V : Type*} [AddCommMonoid V] (p : BodyMaps 0 V) (Ts : Set ℝ) :
    (∀ T ∈ Ts, total p T = 0) ∧ ∀ a ∈ Ts, ∀ b ∈ Ts, total p a = total p b :=
  ⟨fun T _ => N19a_zero p T, fun a _ b _ => (N19a_zero p a).trans (N19a_zero p b).symm⟩

/-- N21f (iii) (MATHEMATICS). Let t₀ be an isolated point of a set of moments: some r > 0 has no other moment of the
set within r of t₀. Then the set is not open; and the values on the set do not single out a derivative at t₀: every
vector v of V is a limit of the difference quotients (q(t) − q(t₀))/(t − t₀) for t in the set, t ≠ t₀, t → t₀, in
the ε-δ form, for every map q. (V has two different vectors exactly when it has a nonzero member.) -/
theorem N21f_iii {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V] (Ts : Set ℝ) (t₀ : ℝ) (ht₀ : t₀ ∈ Ts)
    (hiso : ∃ r > 0, ∀ t ∈ Ts, |t - t₀| < r → t = t₀) :
    ¬ IsOpen Ts ∧ ∀ (q : ℝ → V) (v : V), ∀ ε > 0, ∃ δ > 0, ∀ t ∈ Ts, t ≠ t₀ → |t - t₀| < δ →
      ‖(t - t₀)⁻¹ • (q t - q t₀) - v‖ < ε := by
  obtain ⟨r, hr, hiso'⟩ := hiso
  refine ⟨fun hopen => ?_, fun q v ε _ => ⟨r, hr, fun t ht hne hlt => absurd (hiso' t ht hlt) hne⟩⟩
  obtain ⟨δ, hδ, hball⟩ := Metric.isOpen_iff.1 hopen t₀ ht₀
  have hm : 0 < min r δ := lt_min hr hδ
  have hpos : 0 < min r δ / 2 := half_pos hm
  have hlt_r : min r δ / 2 < r := by
    have := min_le_left r δ
    linarith
  have hlt_δ : min r δ / 2 < δ := by
    have := min_le_right r δ
    linarith
  have he : t₀ + min r δ / 2 - t₀ = min r δ / 2 := by ring
  have hmem : t₀ + min r δ / 2 ∈ Ts := by
    apply hball
    rw [Metric.mem_ball, Real.dist_eq, he, abs_of_pos hpos]
    exact hlt_δ
  have heq := hiso' (t₀ + min r δ / 2) hmem (by rw [he, abs_of_pos hpos]; exact hlt_r)
  linarith

/-- N21g (MATHEMATICS, `forces_sum_zero`, MV-4), for every number n of bodies and every real normed space V in the
place of ℝ³. Let B : (Fin n → V) → ℝ have the derivative B′ (a continuous linear map) at the point P, and let
B(P + t·(u, …, u)) = B(P) for every u ∈ V and t ∈ ℝ. Then Σ_i −c²·B′(u at i) = 0 for every u, where "u at i" puts u
at body i and 0 at the others. For n = 0 the sum is empty. -/
theorem N21g {n : ℕ} {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V] (c : ℝ) (B : (Fin n → V) → ℝ)
    (P : Fin n → V) (B' : (Fin n → V) →L[ℝ] ℝ) (hB : HasFDerivAt B B' P)
    (hshift : ∀ (u : V) (t : ℝ), B (P + t • (fun _ => u)) = B P) :
    ∀ u : V, ∑ i, -c ^ 2 * B' (Pi.single i u) = 0 := by
  intro u
  have hline : HasDerivAt (fun t : ℝ => P + t • (fun _ : Fin n => u)) (fun _ : Fin n => u) 0 := by
    have h1 := ((hasDerivAt_id' (x := (0 : ℝ))).smul_const (fun _ : Fin n => u)).const_add P
    simpa only [one_smul] using h1
  have hcomp := hB.comp_hasDerivAt_of_eq 0 hline (by simp)
  have hconst : (B ∘ fun t : ℝ => P + t • (fun _ : Fin n => u)) = fun _ => B P :=
    funext fun t => hshift u t
  have h0 : HasDerivAt (B ∘ fun t : ℝ => P + t • (fun _ : Fin n => u)) 0 0 := by
    rw [hconst]
    exact hasDerivAt_const _ _
  have hzero : B' (fun _ : Fin n => u) = 0 := hcomp.unique h0
  have hsingle : ∑ i : Fin n, Pi.single i u = (fun _ : Fin n => u) :=
    Finset.univ_sum_single (fun _ : Fin n => u)
  have hsum : ∑ i, B' (Pi.single i u) = B' (fun _ : Fin n => u) := by
    rw [← hsingle, map_sum]
  rw [← Finset.mul_sum, hsum, hzero, mul_zero]

end Momentum

/-! ## The totals at a collapse (no clock rate): N30a to N30h -/

section TotalsAtACollapse

variable {n : ℕ}

/-- N30a (DEFINITION), with O15 and O16. For n faces (the members of `Fin n`, for every n : ℕ), a reading
q ∈ ℝⁿ and an input or outcome b ∈ ℂⁿ: wtotal(q, b) = Σ_j q_j|b_j|². -/
def wtotal (q : Fin n → ℝ) (b : Fin n → ℂ) : ℝ := ∑ j, q j * Complex.normSq (b j)

/-- N30a (DEFINITION). SharesSumOne(c): Σ_j |c_j|² = 1. -/
def SharesSumOne (c : Fin n → ℂ) : Prop := ∑ j, Complex.normSq (c j) = 1

/-- N30a (DEFINITION). WholeShares(c): each |c_j|² is 0 or 1. -/
def WholeShares (c : Fin n → ℂ) : Prop := ∀ j, Complex.normSq (c j) = 0 ∨ Complex.normSq (c j) = 1

/-- N30a (DEFINITION), with O16 (the test: the set `pass` of passing faces). OnDice(b, c): c_j ≠ 0 only where j
passes and b_j ≠ 0. -/
def OnDice (pass : Set (Fin n)) (b c : Fin n → ℂ) : Prop := ∀ j, c j ≠ 0 → j ∈ pass ∧ b j ≠ 0

/-- N30a (DEFINITION). Roll(b, c): SharesSumOne(c), WholeShares(c) and OnDice(b, c). Nothing of how a face is
drawn. -/
def Roll (pass : Set (Fin n)) (b c : Fin n → ℂ) : Prop :=
  SharesSumOne c ∧ WholeShares c ∧ OnDice pass b c

/-- N30a (DEFINITION). FaceCondition(q, b): q_j = wtotal(q, b) for every passing j with b_j ≠ 0. -/
def FaceCondition (pass : Set (Fin n)) (q : Fin n → ℝ) (b : Fin n → ℂ) : Prop :=
  ∀ j ∈ pass, b j ≠ 0 → q j = wtotal q b

/-- N30b (DEFINITION), with O15 and O16. For a relation Occurs on ℂⁿ × ℂⁿ (the outcomes the collapse of b can have;
an argument, never computed) and a set Conserved of readings: Cons5 means wtotal(q, c) = wtotal(q, b) for every
q ∈ Conserved and every (b, c) with Occurs(b, c). -/
def Cons5 (Occurs : (Fin n → ℂ) → (Fin n → ℂ) → Prop) (Conserved : Set (Fin n → ℝ)) : Prop :=
  ∀ q ∈ Conserved, ∀ b c, Occurs b c → wtotal q c = wtotal q b

/-- N30b (DEFINITION). RollsOccurAt(b): every c with Roll(b, c) has Occurs(b, c). -/
def RollsOccurAt (pass : Set (Fin n)) (Occurs : (Fin n → ℂ) → (Fin n → ℂ) → Prop) (b : Fin n → ℂ) : Prop :=
  ∀ c, Roll pass b c → Occurs b c

/-- N30c (MODEL PREMISE, item 5), with O15 and O16. Cons5, with the readings of electric charge (`qCharge`) and of
the signed baryon number (`qBaryon`) in Conserved. Those readings on the faces are not stated on file (N30l): they
are arguments. A structure, never taken as given. -/
structure ItemFivePremise (Occurs : (Fin n → ℂ) → (Fin n → ℂ) → Prop) (Conserved : Set (Fin n → ℝ))
    (qCharge qBaryon : Fin n → ℝ) : Prop where
  /-- Cons5 -/
  keeps : Cons5 Occurs Conserved
  /-- the reading of electric charge is in Conserved -/
  charge_mem : qCharge ∈ Conserved
  /-- the reading of the signed baryon number is in Conserved -/
  baryon_mem : qBaryon ∈ Conserved

/-- N30d, a step of its proof: the total of a single face, wtotal(q, z·e_j) = q_j|z|². -/
theorem wtotal_single (q : Fin n → ℝ) (j : Fin n) (z : ℂ) :
    wtotal q (Pi.single j z) = q j * Complex.normSq z := by
  unfold wtotal
  rw [Finset.sum_eq_single j (fun i _ hi => by simp [hi]) (fun h => absurd (Finset.mem_univ j) h)]
  simp

/-- N30d, a step of its proof: an outcome whole on the face j has wtotal(q, c) = q_j. -/
theorem wtotal_on_one_face (q : Fin n → ℝ) (c : Fin n → ℂ) (j : Fin n) (hj : Complex.normSq (c j) = 1)
    (hz : ∀ i, i ≠ j → Complex.normSq (c i) = 0) : wtotal q c = q j := by
  unfold wtotal
  rw [Finset.sum_eq_single j (fun i _ hi => by rw [hz i hi, mul_zero])
    (fun h => absurd (Finset.mem_univ j) h), hj, mul_one]

/-- N30d, a step of its proof: for a passing j with b_j ≠ 0, the unit vector e_j is a roll from b. -/
theorem single_roll {pass : Set (Fin n)} {b : Fin n → ℂ} {j : Fin n} (hj : j ∈ pass) (hb : b j ≠ 0) :
    Roll pass b (Pi.single j 1) := by
  refine ⟨?_, ?_, ?_⟩
  · show ∑ i, Complex.normSq ((Pi.single j (1 : ℂ) : Fin n → ℂ) i) = 1
    rw [Finset.sum_eq_single j (fun i _ hi => by simp [hi]) (fun h => absurd (Finset.mem_univ j) h)]
    simp
  · intro i
    by_cases hi : i = j
    · right
      rw [hi]
      simp
    · left
      simp [hi]
  · intro i hi
    by_cases h : i = j
    · rw [h]
      exact ⟨hj, hb⟩
    · simp [h] at hi

/-- N30d, a step of its proof (`whole_on_one_face`): an outcome with SharesSumOne and WholeShares sits on exactly
one face j: |c_j|² = 1, and |c_i|² = 0 for every other i. -/
theorem one_face {c : Fin n → ℂ} (hs : SharesSumOne c) (hw : WholeShares c) :
    ∃ j, Complex.normSq (c j) = 1 ∧ ∀ i, i ≠ j → Complex.normSq (c i) = 0 := by
  have hex : ∃ j, Complex.normSq (c j) = 1 := by
    by_contra hno
    have h0 : ∀ i, Complex.normSq (c i) = 0 := fun i => (hw i).resolve_right (fun h1 => hno ⟨i, h1⟩)
    have hsum : ∑ i, Complex.normSq (c i) = 0 := Finset.sum_eq_zero (fun i _ => h0 i)
    unfold SharesSumOne at hs
    rw [hsum] at hs
    exact zero_ne_one hs
  obtain ⟨j, hj⟩ := hex
  refine ⟨j, hj, fun i hi => (hw i).resolve_right (fun h1 => ?_)⟩
  have hpair : ∑ x ∈ ({i, j} : Finset (Fin n)), Complex.normSq (c x) =
      Complex.normSq (c i) + Complex.normSq (c j) := Finset.sum_pair hi
  have hle : ∑ x ∈ ({i, j} : Finset (Fin n)), Complex.normSq (c x) ≤ ∑ x, Complex.normSq (c x) :=
    Finset.sum_le_sum_of_subset_of_nonneg (Finset.subset_univ _)
      (fun x _ _ => Complex.normSq_nonneg (c x))
  unfold SharesSumOne at hs
  rw [hpair, h1, hj, hs] at hle
  norm_num at hle

/-- N30d (MATHEMATICS, `keeps_on_every_roll_iff`). For any n, passing set, q and b: every roll c from b has
wtotal(q, c) = wtotal(q, b) exactly when FaceCondition(q, b) holds. For n = 0 there is no roll, and both sides
hold. -/
theorem N30d (pass : Set (Fin n)) (q : Fin n → ℝ) (b : Fin n → ℂ) :
    (∀ c, Roll pass b c → wtotal q c = wtotal q b) ↔ FaceCondition pass q b := by
  constructor
  · intro h j hj hb
    have hkeep := h _ (single_roll hj hb)
    rw [wtotal_single, Complex.normSq_one, mul_one] at hkeep
    exact hkeep
  · rintro hf c ⟨hs, hw, hd⟩
    obtain ⟨j, hj, hz⟩ := one_face hs hw
    have hcj : c j ≠ 0 := fun e => by
      rw [e, Complex.normSq_zero] at hj
      exact zero_ne_one hj
    obtain ⟨hp, hb⟩ := hd j hcj
    rw [wtotal_on_one_face q c j hj hz]
    exact hf j hp hb

/-- N30e (MATHEMATICS, `face_condition_of_conservation`, `collapse_keeps_of_conservation`,
`faces_agree_of_conservation`). With Cons5, an input b with RollsOccurAt(b), and q ∈ Conserved: (i) FaceCondition(q,
b); (ii) every roll c from b has wtotal(q, c) = wtotal(q, b); (iii) q_j = q_k for any two passing faces j, k with
b_j ≠ 0 and b_k ≠ 0. Cons5 is a hypothesis here. -/
theorem N30e (pass : Set (Fin n)) (Occurs : (Fin n → ℂ) → (Fin n → ℂ) → Prop) (Conserved : Set (Fin n → ℝ))
    (hax : Cons5 Occurs Conserved) (b : Fin n → ℂ) (hocc : RollsOccurAt pass Occurs b) (q : Fin n → ℝ)
    (hq : q ∈ Conserved) :
    FaceCondition pass q b ∧ (∀ c, Roll pass b c → wtotal q c = wtotal q b) ∧
      (∀ j ∈ pass, ∀ k ∈ pass, b j ≠ 0 → b k ≠ 0 → q j = q k) := by
  have hii : ∀ c, Roll pass b c → wtotal q c = wtotal q b := fun c hc => hax q hq b c (hocc c hc)
  have hi : FaceCondition pass q b := (N30d pass q b).1 hii
  exact ⟨hi, hii, fun j hj k hk hbj hbk => by rw [hi j hj hbj, hi k hk hbk]⟩

/-- N30f (MATHEMATICS, `dice_keeps_on_whole`). If SharesSumOne(b) and WholeShares(b), every roll from b keeps
wtotal(q, ·) for every q, with no premise of conservation. -/
theorem N30f (pass : Set (Fin n)) (b : Fin n → ℂ) (hs : SharesSumOne b) (hw : WholeShares b) :
    ∀ q : Fin n → ℝ, ∀ c, Roll pass b c → wtotal q c = wtotal q b := by
  intro q
  apply (N30d pass q b).2
  obtain ⟨j₀, hj₀, hz⟩ := one_face hs hw
  intro j _ hbj
  have hjj : j = j₀ := by
    by_contra hne
    exact hbj (Complex.normSq_eq_zero.1 (hz j hne))
  rw [hjj, wtotal_on_one_face q b j₀ hj₀ hz]

/-- N30g (MATHEMATICS, `dice_does_not_imply_keeps`, the general statement). For every input b with b_j ≠ 0 and
b_k ≠ 0 at two passing faces j ≠ k (whether SharesSumOne(b) holds or not), and every reading q with q_j ≠ q_k, some
roll from b changes wtotal(q, ·); and the reading q = e_k (1 on face k, 0 on every other face) is such a reading. -/
theorem N30g (pass : Set (Fin n)) (b : Fin n → ℂ) (j k : Fin n) (hjk : j ≠ k) (hj : j ∈ pass) (hk : k ∈ pass)
    (hbj : b j ≠ 0) (hbk : b k ≠ 0) :
    (∀ q : Fin n → ℝ, q j ≠ q k → ∃ c, Roll pass b c ∧ wtotal q c ≠ wtotal q b) ∧
      (Pi.single k (1 : ℝ) : Fin n → ℝ) j ≠ (Pi.single k (1 : ℝ) : Fin n → ℝ) k := by
  refine ⟨fun q hq => ?_, by simp [hjk]⟩
  by_contra hno
  have hall : ∀ c, Roll pass b c → wtotal q c = wtotal q b := by
    intro c hc
    by_contra hne
    exact hno ⟨c, hc, hne⟩
  have hf := (N30d pass q b).1 hall
  exact hq ((hf j hj hbj).trans (hf k hk hbk).symm)

/-- N30g, its number of faces: two different faces exist exactly when 2 ≤ n; so for n = 0 and n = 1 there is no
such input. -/
theorem N30g_faces (m : ℕ) : (∃ j k : Fin m, j ≠ k) ↔ 2 ≤ m := by
  rw [← Fin.nontrivial_iff_two_le, nontrivial_iff]

/-- N30h (MATHEMATICS, `rollsOccur_degenerate`). If Cons5 holds and every roll from every input (normalized or not)
occurs, then every reading q ∈ Conserved is 0 at every face as soon as one face j passes. -/
theorem N30h (pass : Set (Fin n)) (Occurs : (Fin n → ℂ) → (Fin n → ℂ) → Prop) (Conserved : Set (Fin n → ℝ))
    (hax : Cons5 Occurs Conserved) (hall : ∀ b, RollsOccurAt pass Occurs b) (q : Fin n → ℝ)
    (hq : q ∈ Conserved) (j : Fin n) (hj : j ∈ pass) : ∀ i, q i = 0 := by
  have h1 : wtotal q (Pi.single j (1 : ℂ)) = q j := by
    rw [wtotal_single, Complex.normSq_one, mul_one]
  have h4 : Complex.normSq (2 : ℂ) = 4 := by
    norm_num [Complex.normSq_apply]
  have e2 : wtotal q (Pi.single j (1 : ℂ)) = wtotal q (Pi.single j (2 : ℂ)) :=
    hax q hq _ _ (hall (Pi.single j (2 : ℂ)) _ (single_roll hj (by simp)))
  rw [h1, wtotal_single, h4] at e2
  have hqj : q j = 0 := by linarith
  intro i
  by_cases hij : i = j
  · rw [hij]
    exact hqj
  · have hb2 : wtotal q (Pi.single j (1 : ℂ) + Pi.single i (1 : ℂ)) = q j + q i := by
      unfold wtotal
      rw [Fintype.sum_eq_add j i (Ne.symm hij) (fun x hx => by simp [hx.1, hx.2])]
      simp [hij, Ne.symm hij]
    have e := hax q hq _ _ (hall (Pi.single j (1 : ℂ) + Pi.single i (1 : ℂ)) _
      (single_roll hj (by simp [Ne.symm hij])))
    rw [h1, hb2] at e
    linarith

end TotalsAtACollapse

/-! # Second part (19 December 2026): the note beside item 4 (S22 to S28) and the author's own sentences
(S31 to S48). The head of the file says what this part writes, what is proved and what is not written. -/

/-! ## The wedge of two vectors (O17) -/

section Wedge

variable {κ : Type*}

/-- A vector c • w with c ≠ 0 is 0 only when w is 0 (used throughout the second part). -/
theorem vec_eq_zero_of_smul {W : Type*} [AddCommGroup W] [Module ℝ W] {c : ℝ} (hc : c ≠ 0) {w : W}
    (h : c • w = 0) : w = 0 := by
  rw [← inv_smul_smul₀ hc w, h, smul_zero]

/-- O17 (DEFINITION). The wedge of two vectors u, w of the real space κ → ℝ of places, d being the number of
members of κ: (u ∧ w)_ij = u_i w_j − u_j w_i for every two coordinates i, j. -/
def wedge (u w : κ → ℝ) : κ → κ → ℝ := fun i j => u i * w j - u j * w i

/-- O17: u ∧ u = 0. -/
theorem wedge_self (u : κ → ℝ) : wedge u u = 0 := by
  funext i j
  simp only [wedge, Pi.zero_apply]
  ring

/-- O17: w ∧ u = −(u ∧ w). -/
theorem wedge_comm (u w : κ → ℝ) : wedge w u = -wedge u w := by
  funext i j
  simp only [wedge, Pi.neg_apply]
  ring

/-- O17: 0 ∧ w = 0. -/
theorem wedge_zero_left (w : κ → ℝ) : wedge 0 w = 0 := by
  funext i j
  simp only [wedge, Pi.zero_apply]
  ring

/-- O17: u ∧ 0 = 0. -/
theorem wedge_zero_right (u : κ → ℝ) : wedge u 0 = 0 := by
  funext i j
  simp only [wedge, Pi.zero_apply]
  ring

/-- O17: (u + v) ∧ w = u ∧ w + v ∧ w. -/
theorem wedge_add_left (u v w : κ → ℝ) : wedge (u + v) w = wedge u w + wedge v w := by
  funext i j
  simp only [wedge, Pi.add_apply]
  ring

/-- O17: (c u) ∧ w = c (u ∧ w). -/
theorem wedge_smul_left (c : ℝ) (u w : κ → ℝ) : wedge (c • u) w = c • wedge u w := by
  funext i j
  simp only [wedge, Pi.smul_apply, smul_eq_mul]
  ring

/-- O17: u ∧ (c w) = c (u ∧ w). -/
theorem wedge_smul_right (c : ℝ) (u w : κ → ℝ) : wedge u (c • w) = c • wedge u w := by
  funext i j
  simp only [wedge, Pi.smul_apply, smul_eq_mul]
  ring

/-- O17: Σ_a c_a (u_a ∧ w) = (Σ_a c_a u_a) ∧ w, for every finite set of indices. -/
theorem wedge_sum_smul_left {β : Type*} (s : Finset β) (c : β → ℝ) (u : β → κ → ℝ) (w : κ → ℝ) :
    ∑ a ∈ s, c a • wedge (u a) w = wedge (∑ a ∈ s, c a • u a) w := by
  funext i j
  simp only [wedge, Finset.sum_apply, Pi.smul_apply, smul_eq_mul, Finset.sum_mul, ← Finset.sum_sub_distrib]
  exact Finset.sum_congr rfl (fun a _ => by ring)

/-- O17: Σ_a c_a (u ∧ w_a) = u ∧ (Σ_a c_a w_a), for every finite set of indices. -/
theorem wedge_sum_smul_right {β : Type*} (s : Finset β) (c : β → ℝ) (u : κ → ℝ) (w : β → κ → ℝ) :
    ∑ a ∈ s, c a • wedge u (w a) = wedge u (∑ a ∈ s, c a • w a) := by
  funext i j
  simp only [wedge, Finset.sum_apply, Pi.smul_apply, smul_eq_mul, Finset.mul_sum, ← Finset.sum_sub_distrib]
  exact Finset.sum_congr rfl (fun a _ => by ring)

/-- O17 (MATHEMATICS): u ∧ w = 0 exactly when u and w are linearly dependent: some s, t, not both 0, have
s·u + t·w = 0. For every set of coordinates. -/
theorem wedge_eq_zero_iff (u w : κ → ℝ) :
    wedge u w = 0 ↔ ∃ s t : ℝ, (s ≠ 0 ∨ t ≠ 0) ∧ s • u + t • w = 0 := by
  constructor
  · intro h
    by_cases hu : u = 0
    · exact ⟨1, 0, Or.inl one_ne_zero, by rw [hu, smul_zero, zero_smul, add_zero]⟩
    · obtain ⟨k, hk⟩ : ∃ k, u k ≠ 0 := by
        by_contra hno
        apply hu
        funext k
        by_contra hk
        exact hno ⟨k, hk⟩
      refine ⟨w k, -u k, Or.inr (neg_ne_zero.2 hk), ?_⟩
      funext j
      have e : u k * w j - u j * w k = 0 := congrFun (congrFun h k) j
      simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply]
      linear_combination -e
  · rintro ⟨s, t, hst, h⟩
    have hs : ∀ j, s * u j + t * w j = 0 := fun j => by
      have e := congrFun h j
      simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply] at e
      exact e
    funext i j
    simp only [wedge, Pi.zero_apply]
    rcases hst with hs0 | ht0
    · have e : s * (u i * w j - u j * w i) = 0 := by
        linear_combination (w j) * hs i - (w i) * hs j
      exact (mul_eq_zero.1 e).resolve_left hs0
    · have e : t * (u i * w j - u j * w i) = 0 := by
        linear_combination (u i) * hs j - (u j) * hs i
      exact (mul_eq_zero.1 e).resolve_left ht0

/-- O17: u ∧ w = 0 exactly when the pair u, w is not linearly independent, in the library's words. -/
theorem wedge_eq_zero_iff_not_independent (u w : κ → ℝ) :
    wedge u w = 0 ↔ ¬ LinearIndependent ℝ ![u, w] := by
  rw [wedge_eq_zero_iff, LinearIndependent.pair_iff]
  constructor
  · rintro ⟨s, t, hst, h⟩ hind
    obtain ⟨hs, ht⟩ := hind s t h
    rcases hst with h0 | h0
    · exact h0 hs
    · exact h0 ht
  · intro hnot
    by_contra hno
    apply hnot
    intro s t h
    by_contra hst
    apply hno
    refine ⟨s, t, ?_, h⟩
    by_cases hs : s = 0
    · exact Or.inr (fun ht => hst ⟨hs, ht⟩)
    · exact Or.inl hs

/-- O17: with at most one coordinate (d = 0 or d = 1) every wedge is 0. -/
theorem wedge_eq_zero_of_card_le_one [Fintype κ] (h : Fintype.card κ ≤ 1) (u w : κ → ℝ) :
    wedge u w = 0 := by
  have hs : Subsingleton κ := Fintype.card_le_one_iff_subsingleton.1 h
  funext i j
  rw [Subsingleton.elim j i]
  simp only [wedge, Pi.zero_apply]
  ring

/-- O17: with d ≥ 2 coordinates, for every nonzero w there is a v with v ∧ w ≠ 0 and w ∧ v ≠ 0. -/
theorem exists_wedge_ne_zero [Fintype κ] (h2 : 2 ≤ Fintype.card κ) {w : κ → ℝ} (hw : w ≠ 0) :
    ∃ v : κ → ℝ, wedge v w ≠ 0 ∧ wedge w v ≠ 0 := by
  classical
  obtain ⟨k, hk⟩ : ∃ k, w k ≠ 0 := by
    by_contra hno
    apply hw
    funext k
    by_contra hk
    exact hno ⟨k, hk⟩
  obtain ⟨l, hl⟩ := Fintype.exists_ne_of_one_lt_card (Nat.lt_of_lt_of_le Nat.one_lt_two h2) k
  have hvw : wedge (Pi.single l 1) w ≠ 0 := by
    intro h
    have e : (Pi.single l (1 : ℝ) : κ → ℝ) l * w k - (Pi.single l (1 : ℝ) : κ → ℝ) k * w l = 0 :=
      congrFun (congrFun h l) k
    rw [Pi.single_eq_same, Pi.single_eq_of_ne (Ne.symm hl)] at e
    apply hk
    linarith
  refine ⟨Pi.single l 1, hvw, fun h => hvw ?_⟩
  rw [wedge_comm, h, neg_zero]

/-- O17: in ℝ³ (κ = `Fin 3`) the entries (1, 2), (2, 0), (0, 1) of u ∧ w are the cross product u × w. -/
theorem wedge_fin_three (u w : Fin 3 → ℝ) :
    crossProduct u w = ![wedge u w 1 2, wedge u w 2 0, wedge u w 0 1] :=
  cross_apply u w

/-- O17: in ℝ³, u ∧ w = 0 exactly when u × w = 0. -/
theorem wedge_eq_zero_iff_cross (u w : Fin 3 → ℝ) : wedge u w = 0 ↔ crossProduct u w = 0 := by
  rw [wedge_eq_zero_iff_not_independent, ← crossProduct_ne_zero_iff_linearIndependent, not_not]

/-- O17, and the form of N22c (b) in ℝ³: for every finite family, Σ_b c_b (u_b × w_b) = 0 exactly when
Σ_b c_b (u_b ∧ w_b) = 0. -/
theorem cross_sum_eq_zero_iff {β : Type*} [Fintype β] (c : β → ℝ) (u w : β → Fin 3 → ℝ) :
    ∑ b, c b • crossProduct (u b) (w b) = 0 ↔ ∑ b, c b • wedge (u b) (w b) = 0 := by
  have e0 : (∑ b, c b • crossProduct (u b) (w b)) 0 = (∑ b, c b • wedge (u b) (w b)) 1 2 := by
    simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, cross_apply, wedge, Matrix.cons_val_zero]
  have e1 : (∑ b, c b • crossProduct (u b) (w b)) 1 = (∑ b, c b • wedge (u b) (w b)) 2 0 := by
    simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, cross_apply, wedge, Matrix.cons_val_one,
      Matrix.cons_val_zero]
  have e2 : (∑ b, c b • crossProduct (u b) (w b)) 2 = (∑ b, c b • wedge (u b) (w b)) 0 1 := by
    simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, cross_apply, wedge, Matrix.cons_val_two,
      Matrix.tail_cons, Matrix.head_cons]
  have hanti : ∀ i j, (∑ b, c b • wedge (u b) (w b)) i j = -(∑ b, c b • wedge (u b) (w b)) j i := by
    intro i j
    simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, wedge, ← Finset.sum_neg_distrib]
    exact Finset.sum_congr rfl (fun b _ => by ring)
  constructor
  · intro h
    have h12 : (∑ b, c b • wedge (u b) (w b)) 1 2 = 0 := by rw [← e0, h, Pi.zero_apply]
    have h20 : (∑ b, c b • wedge (u b) (w b)) 2 0 = 0 := by rw [← e1, h, Pi.zero_apply]
    have h01 : (∑ b, c b • wedge (u b) (w b)) 0 1 = 0 := by rw [← e2, h, Pi.zero_apply]
    have h21 : (∑ b, c b • wedge (u b) (w b)) 2 1 = 0 := by rw [hanti, h12, neg_zero]
    have h02 : (∑ b, c b • wedge (u b) (w b)) 0 2 = 0 := by rw [hanti, h20, neg_zero]
    have h10 : (∑ b, c b • wedge (u b) (w b)) 1 0 = 0 := by rw [hanti, h01, neg_zero]
    have h00 : (∑ b, c b • wedge (u b) (w b)) 0 0 = 0 := by linarith [hanti 0 0]
    have h11 : (∑ b, c b • wedge (u b) (w b)) 1 1 = 0 := by linarith [hanti 1 1]
    have h22 : (∑ b, c b • wedge (u b) (w b)) 2 2 = 0 := by linarith [hanti 2 2]
    funext i j
    fin_cases i <;> fin_cases j
    exacts [h00, h01, h02, h10, h11, h12, h20, h21, h22]
  · intro h
    have c0 : (∑ b, c b • crossProduct (u b) (w b)) 0 = 0 := by
      rw [e0, h, Pi.zero_apply, Pi.zero_apply]
    have c1 : (∑ b, c b • crossProduct (u b) (w b)) 1 = 0 := by
      rw [e1, h, Pi.zero_apply, Pi.zero_apply]
    have c2 : (∑ b, c b • crossProduct (u b) (w b)) 2 = 0 := by
      rw [e2, h, Pi.zero_apply, Pi.zero_apply]
    funext k
    fin_cases k
    exacts [c0, c1, c2]

end Wedge

/-! ## An overlap of N bodies (S27, S28: N27a to N28c) -/

/-- N27a (DEFINITIONS, MG section 2, a filter of 0 and 1), with O17. Odds on a finite type Ω of options at one
moment: the odds before P₀ with Σ_o P₀(o) = 1; the removed options R; the pass share g, 0 on R and 1 elsewhere; the
odds after P₁ = P₀g/ΣP₀g; and the removed share ρ = Σ_{o ∈ R} P₀(o) with 0 < ρ < 1. No sign of the odds is asked,
as N27a asks none. The odds and the pass share are given: nothing here selects or computes an option. -/
structure OverlapOdds (Ω : Type*) [Fintype Ω] where
  /-- the odds before, P₀ -/
  P₀ : Ω → ℝ
  /-- the removed options R -/
  R : Finset Ω
  /-- the pass share g -/
  g : Ω → ℝ
  /-- the odds after, P₁ -/
  P₁ : Ω → ℝ
  /-- Σ_o P₀(o) = 1 -/
  sum_one : ∑ o, P₀ o = 1
  /-- g = 0 on R -/
  g_removed : ∀ o ∈ R, g o = 0
  /-- g = 1 off R -/
  g_kept : ∀ o ∉ R, g o = 1
  /-- P₁ = P₀ g / Σ P₀ g -/
  after : ∀ o, P₁ o = P₀ o * g o / ∑ b, P₀ b * g b
  /-- 0 < ρ -/
  share_pos : 0 < ∑ o ∈ R, P₀ o
  /-- ρ < 1 -/
  share_lt_one : ∑ o ∈ R, P₀ o < 1

/-- N27a, O17: the amounts 𝓔_a > 0 of the bodies a = 1, …, N (the members of `Fin N`), the same in every option
(AMOUNT-FIXED, a hypothesis of MG: an amount is one number for each body, not a map of the options). -/
structure Amounts (N : ℕ) where
  /-- 𝓔_a -/
  E : Fin N → ℝ
  /-- 𝓔_a > 0 -/
  pos : ∀ a, 0 < E a

section Overlap

variable {Ω V κ : Type*} [Fintype Ω] [AddCommGroup V] [Module ℝ V]

/-- N27a: the removed share ρ = Σ_{o ∈ R} P₀(o). -/
def OverlapOdds.ρ (Q : OverlapOdds Ω) : ℝ := ∑ o ∈ Q.R, Q.P₀ o

/-- N27a: k = ρ/(1 − ρ). -/
def OverlapOdds.k (Q : OverlapOdds Ω) : ℝ := Q.ρ / (1 - Q.ρ)

/-- N27a: k ≠ 0, since 0 < ρ < 1. -/
theorem OverlapOdds.k_ne_zero (Q : OverlapOdds Ω) : Q.k ≠ 0 := by
  unfold OverlapOdds.k OverlapOdds.ρ
  exact div_ne_zero Q.share_pos.ne' (sub_pos.2 Q.share_lt_one).ne'

/-- N27a: Σ_a 𝓔_a > 0 for every N ≥ 1. -/
theorem Amounts.total_pos {N : ℕ} (A : Amounts N) (hN : 1 ≤ N) : 0 < ∑ a, A.E a :=
  Finset.sum_pos (fun a _ => A.pos a) ⟨⟨0, Nat.lt_of_lt_of_le Nat.zero_lt_one hN⟩, Finset.mem_univ _⟩

/-- O17: the mean Σ_o P(o)·y(o) of a map y from a finite type of options to the places, under the odds P. Each
body's mean place before is `mean P₀ (x a)` (x̄_a), after `mean P₁ (x a)`. -/
def mean {α : Type*} [Fintype α] (P : α → ℝ) (y : α → V) : V := ∑ o, P o • y o

/-- N27a: m_a = ρ⁻¹ Σ_{o ∈ R} P₀(o) x_a(o), the mean place over the removed options. -/
def removedMean (Q : OverlapOdds Ω) (y : Ω → V) : V := (Q.ρ)⁻¹ • ∑ o ∈ Q.R, Q.P₀ o • y o

/-- N27a: Δ_a = Σ_o P₁(o) x_a(o) − x̄_a. -/
def shift (Q : OverlapOdds Ω) (y : Ω → V) : V := mean Q.P₁ y - mean Q.P₀ y

/-- N27a: the centre Σ_a 𝓔_a y_a / Σ_a 𝓔_a. It takes a proof of 1 ≤ N: it is defined exactly for N ≥ 1, as
version 0.3 says (for N = 0, Σ_a 𝓔_a = 0, `N48a_centres_defined`). -/
def centre {N : ℕ} (A : Amounts N) (_hN : 1 ≤ N) (y : Fin N → V) : V :=
  (∑ a, A.E a)⁻¹ • ∑ a, A.E a • y a

/-- N27a: the centre of energy X₀ = Σ_a 𝓔_a x̄_a / Σ_a 𝓔_a. -/
def X₀ (Q : OverlapOdds Ω) {N : ℕ} (A : Amounts N) (hN : 1 ≤ N) (x : Fin N → Ω → V) : V :=
  centre A hN (fun a => mean Q.P₀ (x a))

/-- N27a: X_R = Σ_a 𝓔_a m_a / Σ_a 𝓔_a, the energy-scaled mean place of the removed options. -/
def X_R (Q : OverlapOdds Ω) {N : ℕ} (A : Amounts N) (hN : 1 ≤ N) (x : Fin N → Ω → V) : V :=
  centre A hN (fun a => removedMean Q (x a))

/-- N27a: the centre after, X₁ = Σ_a 𝓔_a (x̄_a + Δ_a) / Σ_a 𝓔_a. -/
def X₁ (Q : OverlapOdds Ω) {N : ℕ} (A : Amounts N) (hN : 1 ≤ N) (x : Fin N → Ω → V) : V :=
  centre A hN (fun a => mean Q.P₀ (x a) + shift Q (x a))

/-- N27a: S = Σ_a 𝓔_a (x̄_a − X₀) ∧ (m_a − X₀). -/
def wedgeS (Q : OverlapOdds Ω) {N : ℕ} (A : Amounts N) (hN : 1 ≤ N) (x : Fin N → Ω → κ → ℝ) :
    κ → κ → ℝ :=
  ∑ a, A.E a • wedge (mean Q.P₀ (x a) - X₀ Q A hN x) (removedMean Q (x a) - X₀ Q A hN x)

/-- N27a: the moment M(O) = Σ_a 𝓔_a (x̄_a − O) ∧ Δ_a about the point O. -/
def momentM (Q : OverlapOdds Ω) {N : ℕ} (A : Amounts N) (x : Fin N → Ω → κ → ℝ) (O : κ → ℝ) :
    κ → κ → ℝ :=
  ∑ a, A.E a • wedge (mean Q.P₀ (x a) - O) (shift Q (x a))

/-- N27a: Σ_a 𝓔_a (z_a − c) = (Σ_a 𝓔_a)(centre(z) − c), for N ≥ 1. -/
theorem sum_smul_sub_centre {N : ℕ} (A : Amounts N) (hN : 1 ≤ N) (z : Fin N → V) (c : V) :
    ∑ a, A.E a • (z a - c) = (∑ a, A.E a) • (centre A hN z - c) := by
  have hT : (∑ a, A.E a) ≠ 0 := (A.total_pos hN).ne'
  simp only [smul_sub, Finset.sum_sub_distrib, ← Finset.sum_smul]
  unfold centre
  rw [smul_smul, mul_inv_cancel₀ hT, one_smul]

/-- N27a: Σ_a 𝓔_a (x̄_a − X₀) = 0. -/
theorem balance_X₀ (Q : OverlapOdds Ω) {N : ℕ} (A : Amounts N) (hN : 1 ≤ N) (x : Fin N → Ω → V) :
    ∑ a, A.E a • (mean Q.P₀ (x a) - X₀ Q A hN x) = 0 := by
  have e := sum_smul_sub_centre A hN (fun a => mean Q.P₀ (x a)) (X₀ Q A hN x)
  have e' : centre A hN (fun a => mean Q.P₀ (x a)) = X₀ Q A hN x := rfl
  rw [e', sub_self, smul_zero] at e
  exact e

/-- N27b (MATHEMATICS, MG 3.2 (ii)). Δ_a = −k(m_a − x̄_a), for every map y from the options to the places (every
body a, y = x_a) and every odds of N27a; no product of the odds is used. Places in any real vector space. -/
theorem N27b (Q : OverlapOdds Ω) (y : Ω → V) :
    shift Q y = -Q.k • (removedMean Q y - mean Q.P₀ y) := by
  classical
  have hρ0 : Q.ρ ≠ 0 := Q.share_pos.ne'
  have hρ1 : 1 - Q.ρ ≠ 0 := (sub_pos.2 Q.share_lt_one).ne'
  have hZ : ∑ b, Q.P₀ b * Q.g b = 1 - Q.ρ := by
    have h1 : ∑ b ∈ Q.R, Q.P₀ b * Q.g b = 0 :=
      Finset.sum_eq_zero (fun b hb => by rw [Q.g_removed b hb, mul_zero])
    have h2 : ∑ b ∈ Q.Rᶜ, Q.P₀ b * Q.g b = ∑ b ∈ Q.Rᶜ, Q.P₀ b :=
      Finset.sum_congr rfl (fun b hb => by rw [Q.g_kept b (Finset.mem_compl.1 hb), mul_one])
    have h3 : ∑ b ∈ Q.R, Q.P₀ b * Q.g b + ∑ b ∈ Q.Rᶜ, Q.P₀ b * Q.g b = ∑ b, Q.P₀ b * Q.g b :=
      Finset.sum_add_sum_compl _ _
    have h4 : ∑ b ∈ Q.R, Q.P₀ b + ∑ b ∈ Q.Rᶜ, Q.P₀ b = ∑ b, Q.P₀ b := Finset.sum_add_sum_compl _ _
    rw [← h3, h1, h2, zero_add]
    rw [Q.sum_one] at h4
    show ∑ b ∈ Q.Rᶜ, Q.P₀ b = 1 - ∑ o ∈ Q.R, Q.P₀ o
    linarith
  have hW : ∑ o, (Q.P₀ o * Q.g o) • y o = mean Q.P₀ y - ∑ o ∈ Q.R, Q.P₀ o • y o := by
    have h1 : ∑ o ∈ Q.R, (Q.P₀ o * Q.g o) • y o = 0 :=
      Finset.sum_eq_zero (fun o ho => by rw [Q.g_removed o ho, mul_zero, zero_smul])
    have h2 : ∑ o ∈ Q.Rᶜ, (Q.P₀ o * Q.g o) • y o = ∑ o ∈ Q.Rᶜ, Q.P₀ o • y o :=
      Finset.sum_congr rfl (fun o ho => by rw [Q.g_kept o (Finset.mem_compl.1 ho), mul_one])
    have h3 : ∑ o ∈ Q.R, (Q.P₀ o * Q.g o) • y o + ∑ o ∈ Q.Rᶜ, (Q.P₀ o * Q.g o) • y o =
        ∑ o, (Q.P₀ o * Q.g o) • y o := Finset.sum_add_sum_compl _ _
    have h4 : ∑ o ∈ Q.R, Q.P₀ o • y o + ∑ o ∈ Q.Rᶜ, Q.P₀ o • y o = ∑ o, Q.P₀ o • y o :=
      Finset.sum_add_sum_compl _ _
    rw [← h3, h1, h2, zero_add, show mean Q.P₀ y = ∑ o, Q.P₀ o • y o from rfl, ← h4]
    abel
  have hA : mean Q.P₁ y = (1 - Q.ρ)⁻¹ • ∑ o, (Q.P₀ o * Q.g o) • y o := by
    unfold mean
    rw [Finset.smul_sum]
    refine Finset.sum_congr rfl (fun o _ => ?_)
    rw [smul_smul, Q.after o, hZ, div_eq_inv_mul]
  have hm : Q.ρ • removedMean Q y = ∑ o ∈ Q.R, Q.P₀ o • y o := by
    unfold removedMean
    rw [smul_smul, mul_inv_cancel₀ hρ0, one_smul]
  have hc : (1 - Q.ρ)⁻¹ * (1 - Q.ρ) = 1 := inv_mul_cancel₀ hρ1
  unfold shift OverlapOdds.k
  rw [hA, hW, ← hm]
  linear_combination (norm := module) hc • mean Q.P₀ y

/-- N27c (MATHEMATICS, MG 3.3 (I) and 3.4 (1)), its first part: for every N ≥ 1, X₁ − X₀ = −k(X_R − X₀), so the
centre of energy is kept exactly when X_R = X₀. Places in any real vector space. -/
theorem N27c_centre (Q : OverlapOdds Ω) {N : ℕ} (A : Amounts N) (hN : 1 ≤ N) (x : Fin N → Ω → V) :
    X₁ Q A hN x - X₀ Q A hN x = -Q.k • (X_R Q A hN x - X₀ Q A hN x) ∧
      (X₁ Q A hN x = X₀ Q A hN x ↔ X_R Q A hN x = X₀ Q A hN x) := by
  have hT : (∑ a, A.E a) ≠ 0 := (A.total_pos hN).ne'
  have h1 : (∑ a, A.E a) • (X₁ Q A hN x - X₀ Q A hN x) =
      ∑ a, A.E a • (mean Q.P₀ (x a) + shift Q (x a) - X₀ Q A hN x) :=
    (sum_smul_sub_centre A hN (fun a => mean Q.P₀ (x a) + shift Q (x a)) (X₀ Q A hN x)).symm
  have h2 : (∑ a, A.E a) • (X_R Q A hN x - X₀ Q A hN x) =
      ∑ a, A.E a • (removedMean Q (x a) - X₀ Q A hN x) :=
    (sum_smul_sub_centre A hN (fun a => removedMean Q (x a)) (X₀ Q A hN x)).symm
  have hper : ∀ a, A.E a • (mean Q.P₀ (x a) + shift Q (x a) - X₀ Q A hN x) =
      (1 + Q.k) • (A.E a • (mean Q.P₀ (x a) - X₀ Q A hN x)) -
        Q.k • (A.E a • (removedMean Q (x a) - X₀ Q A hN x)) := by
    intro a
    rw [N27b Q (x a)]
    module
  have hmain : (∑ a, A.E a) • (X₁ Q A hN x - X₀ Q A hN x) =
      (∑ a, A.E a) • (-Q.k • (X_R Q A hN x - X₀ Q A hN x)) := by
    rw [h1, Finset.sum_congr rfl (fun a _ => hper a), Finset.sum_sub_distrib, ← Finset.smul_sum,
      ← Finset.smul_sum, balance_X₀ Q A hN x, ← h2]
    module
  have hc : X₁ Q A hN x - X₀ Q A hN x = -Q.k • (X_R Q A hN x - X₀ Q A hN x) := by
    rw [← inv_smul_smul₀ hT (X₁ Q A hN x - X₀ Q A hN x), hmain, inv_smul_smul₀ hT]
  refine ⟨hc, ⟨fun h => ?_, fun h => ?_⟩⟩
  · rw [h, sub_self] at hc
    exact sub_eq_zero.1 (vec_eq_zero_of_smul (neg_ne_zero.2 Q.k_ne_zero) hc.symm)
  · rw [h, sub_self, smul_zero] at hc
    exact sub_eq_zero.1 hc

/-- N27c (MATHEMATICS, MG 3.3 (I) and 3.4 (1)), its second part: for every N ≥ 1 and every point O,
M(O) = −k[S + (Σ_a 𝓔_a)(X₀ − O) ∧ (X_R − X₀)]. For every set of coordinates. -/
theorem N27c_moment (Q : OverlapOdds Ω) {N : ℕ} (A : Amounts N) (hN : 1 ≤ N) (x : Fin N → Ω → κ → ℝ)
    (O : κ → ℝ) :
    momentM Q A x O = -Q.k • (wedgeS Q A hN x +
      (∑ a, A.E a) • wedge (X₀ Q A hN x - O) (X_R Q A hN x - X₀ Q A hN x)) := by
  have h2 : ∑ a, A.E a • (removedMean Q (x a) - X₀ Q A hN x) =
      (∑ a, A.E a) • (X_R Q A hN x - X₀ Q A hN x) :=
    sum_smul_sub_centre A hN (fun a => removedMean Q (x a)) (X₀ Q A hN x)
  have key : ∀ a, A.E a • wedge (mean Q.P₀ (x a) - O) (shift Q (x a)) =
      -Q.k • (A.E a • wedge (mean Q.P₀ (x a) - X₀ Q A hN x) (removedMean Q (x a) - X₀ Q A hN x) +
        A.E a • wedge (mean Q.P₀ (x a) - X₀ Q A hN x) (X₀ Q A hN x - O) +
        A.E a • wedge (X₀ Q A hN x - O) (removedMean Q (x a) - X₀ Q A hN x)) := by
    intro a
    rw [N27b Q (x a)]
    funext i j
    simp only [wedge, Pi.add_apply, Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
    ring
  have hB : ∑ a, A.E a • wedge (mean Q.P₀ (x a) - X₀ Q A hN x) (X₀ Q A hN x - O) = 0 := by
    rw [wedge_sum_smul_left, balance_X₀ Q A hN x, wedge_zero_left]
  have hC : ∑ a, A.E a • wedge (X₀ Q A hN x - O) (removedMean Q (x a) - X₀ Q A hN x) =
      (∑ a, A.E a) • wedge (X₀ Q A hN x - O) (X_R Q A hN x - X₀ Q A hN x) := by
    rw [wedge_sum_smul_right, h2, wedge_smul_right]
  unfold momentM
  rw [Finset.sum_congr rfl (fun a _ => key a), ← Finset.smul_sum, Finset.sum_add_distrib,
    Finset.sum_add_distrib, hB, hC, add_zero]
  rfl

/-- N28a (MATHEMATICS, MG 3.4 (2)). With d ≥ 2 coordinates and N ≥ 1: M(O) = 0 for every O exactly when X_R = X₀
and S = 0. (With at most one coordinate every wedge is 0, `wedge_eq_zero_of_card_le_one`.) -/
theorem N28a [Fintype κ] (h2 : 2 ≤ Fintype.card κ) (Q : OverlapOdds Ω) {N : ℕ} (A : Amounts N)
    (hN : 1 ≤ N) (x : Fin N → Ω → κ → ℝ) :
    (∀ O, momentM Q A x O = 0) ↔ (X_R Q A hN x = X₀ Q A hN x ∧ wedgeS Q A hN x = 0) := by
  have hk : -Q.k ≠ 0 := neg_ne_zero.2 Q.k_ne_zero
  have hT : (∑ a, A.E a) ≠ 0 := (A.total_pos hN).ne'
  constructor
  · intro h
    have hS : wedgeS Q A hN x = 0 := by
      have e := h (X₀ Q A hN x)
      rw [N27c_moment Q A hN x, sub_self, wedge_zero_left, smul_zero, add_zero] at e
      exact vec_eq_zero_of_smul hk e
    refine ⟨?_, hS⟩
    by_contra hne
    have hw : X_R Q A hN x - X₀ Q A hN x ≠ 0 := fun h0 => hne (sub_eq_zero.1 h0)
    obtain ⟨v, hv, -⟩ := exists_wedge_ne_zero h2 hw
    have e := h (X₀ Q A hN x - v)
    rw [N27c_moment Q A hN x, hS, zero_add, sub_sub_cancel] at e
    exact hv (vec_eq_zero_of_smul hT (vec_eq_zero_of_smul hk e))
  · rintro ⟨hR, hS⟩ O
    rw [N27c_moment Q A hN x, hS, hR, sub_self, wedge_zero_right, smul_zero, add_zero, smul_zero]

/-- N28a, its remark (and N27d's): with at most one coordinate (d = 0 or d = 1), M(O) = 0 for every O, for every
number of bodies and every odds; so with d = 1 the condition M(O) = 0 for every O carries nothing, and only the
centre's condition is left. -/
theorem N28a_dim_le_one [Fintype κ] (h1 : Fintype.card κ ≤ 1) (Q : OverlapOdds Ω) {N : ℕ} (A : Amounts N)
    (x : Fin N → Ω → κ → ℝ) (O : κ → ℝ) : momentM Q A x O = 0 := by
  unfold momentM
  exact Finset.sum_eq_zero (fun a _ => by rw [wedge_eq_zero_of_card_le_one h1, smul_zero])

/-- N27d, a step of its proof: if E₀ u₀ + E₁ u₁ = 0, then E₀ (u₀ ∧ v₀) + E₁ (u₁ ∧ v₁) = E₀ u₀ ∧ (v₀ − v₁). -/
theorem wedge_two_terms (E₀ E₁ : ℝ) (u₀ u₁ v₀ v₁ : κ → ℝ) (h : E₀ • u₀ + E₁ • u₁ = 0) :
    E₀ • wedge u₀ v₀ + E₁ • wedge u₁ v₁ = E₀ • wedge u₀ (v₀ - v₁) := by
  have hi : ∀ i, E₀ * u₀ i + E₁ * u₁ i = 0 := fun i => by
    have e := congrFun h i
    simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply] at e
    exact e
  funext i j
  simp only [wedge, Pi.add_apply, Pi.smul_apply, Pi.sub_apply, smul_eq_mul]
  linear_combination (v₁ j) * hi i - (v₁ i) * hi j

/-- Two bodies: 1 ≤ 2, the proof the centres of two bodies take. -/
theorem one_le_two_bodies : 1 ≤ 2 := Nat.le_succ 1

/-- N27d (MATHEMATICS, MG 3.4 (3), the class of part (i)), for N = 2 (bodies A and B, the members 0 and 1 of
`Fin 2`), as the item states: S = 𝓔_A(x̄_A − X₀) ∧ (m_A − m_B); if every removed option has the two bodies at one
place, then m_A = m_B and S = 0; then, with d ≥ 2 coordinates, the centre of energy is kept and M(O) = 0 for every
O, each exactly when X_R = X₀, for every odds. (The centre's part holds for every d, `N27c_centre`.) -/
theorem N27d [Fintype κ] (Q : OverlapOdds Ω) (A : Amounts 2) (x : Fin 2 → Ω → κ → ℝ) :
    wedgeS Q A one_le_two_bodies x = A.E 0 • wedge (mean Q.P₀ (x 0) - X₀ Q A one_le_two_bodies x)
        (removedMean Q (x 0) - removedMean Q (x 1)) ∧
      ((∀ o ∈ Q.R, x 0 o = x 1 o) →
        removedMean Q (x 0) = removedMean Q (x 1) ∧ wedgeS Q A one_le_two_bodies x = 0 ∧
          (2 ≤ Fintype.card κ →
            (X₁ Q A one_le_two_bodies x = X₀ Q A one_le_two_bodies x ↔
              X_R Q A one_le_two_bodies x = X₀ Q A one_le_two_bodies x) ∧
            ((∀ O, momentM Q A x O = 0) ↔ X_R Q A one_le_two_bodies x = X₀ Q A one_le_two_bodies x))) := by
  have hb : A.E 0 • (mean Q.P₀ (x 0) - X₀ Q A one_le_two_bodies x) +
      A.E 1 • (mean Q.P₀ (x 1) - X₀ Q A one_le_two_bodies x) = 0 := by
    have e := balance_X₀ Q A one_le_two_bodies x
    rw [Fin.sum_univ_two] at e
    exact e
  have hS : wedgeS Q A one_le_two_bodies x = A.E 0 • wedge (mean Q.P₀ (x 0) - X₀ Q A one_le_two_bodies x)
      (removedMean Q (x 0) - removedMean Q (x 1)) := by
    unfold wedgeS
    rw [Fin.sum_univ_two, wedge_two_terms _ _ _ _ _ _ hb, sub_sub_sub_cancel_right]
  refine ⟨hS, fun hR => ?_⟩
  have hm : removedMean Q (x 0) = removedMean Q (x 1) := by
    unfold removedMean
    rw [Finset.sum_congr rfl (fun o (ho : o ∈ Q.R) =>
      show Q.P₀ o • x 0 o = Q.P₀ o • x 1 o by rw [hR o ho])]
  have hS0 : wedgeS Q A one_le_two_bodies x = 0 := by
    rw [hS, hm, sub_self, wedge_zero_right, smul_zero]
  refine ⟨hm, hS0, fun h2 => ⟨(N27c_centre Q A one_le_two_bodies x).2, ?_⟩⟩
  rw [N28a h2 Q A one_le_two_bodies x, and_iff_left hS0]

/-- N27e, N28c: for every ρ ∈ (0, 1), every centres c_a and every places m_a, odds on two options (option 0 removed,
with share ρ; option 1 kept, with share 1 − ρ) and places with exactly these centres: body a at m_a in option 0 and
at (c_a − ρ m_a)/(1 − ρ) in option 1. For every number of bodies and any real vector space of places. -/
theorem two_option_odds {N : ℕ} (ρ : ℝ) (hρ0 : 0 < ρ) (hρ1 : ρ < 1) (m c : Fin N → V) :
    ∃ (Q : OverlapOdds (Fin 2)) (x : Fin N → Fin 2 → V), Q.R = {0} ∧ Q.P₀ 0 = ρ ∧ Q.P₀ 1 = 1 - ρ ∧
      Q.ρ = ρ ∧ (∀ a, mean Q.P₀ (x a) = c a) ∧ (∀ a, removedMean Q (x a) = m a) ∧ (∀ a, x a 0 = m a) ∧
      (∀ a, x a 1 = (1 - ρ)⁻¹ • (c a - ρ • m a)) := by
  have h1ρ : (1 - ρ) ≠ 0 := (sub_pos.2 hρ1).ne'
  let Q : OverlapOdds (Fin 2) :=
    { P₀ := ![ρ, 1 - ρ]
      R := {0}
      g := ![0, 1]
      P₁ := ![0, 1]
      sum_one := by simp [Fin.sum_univ_two]
      g_removed := by
        intro o ho
        rw [Finset.mem_singleton] at ho
        subst ho
        rfl
      g_kept := by
        intro o ho
        rw [Finset.mem_singleton] at ho
        fin_cases o
        · exact (ho rfl).elim
        · rfl
      after := by
        intro o
        fin_cases o
        · simp
        · simp [Fin.sum_univ_two, div_self h1ρ]
      share_pos := by simpa using hρ0
      share_lt_one := by simpa using hρ1 }
  refine ⟨Q, fun a => ![m a, (1 - ρ)⁻¹ • (c a - ρ • m a)], rfl, rfl, rfl, ?_, ?_, ?_, fun a => rfl,
    fun a => rfl⟩
  · show ∑ o ∈ ({0} : Finset (Fin 2)), (![ρ, 1 - ρ] : Fin 2 → ℝ) o = ρ
    simp
  · intro a
    show ∑ o, (![ρ, 1 - ρ] : Fin 2 → ℝ) o • (![m a, (1 - ρ)⁻¹ • (c a - ρ • m a)] : Fin 2 → V) o = c a
    rw [Fin.sum_univ_two]
    show ρ • m a + (1 - ρ) • (1 - ρ)⁻¹ • (c a - ρ • m a) = c a
    rw [smul_inv_smul₀ h1ρ]
    abel
  · intro a
    show (∑ o ∈ ({0} : Finset (Fin 2)), (![ρ, 1 - ρ] : Fin 2 → ℝ) o)⁻¹ •
      ∑ o ∈ ({0} : Finset (Fin 2)), (![ρ, 1 - ρ] : Fin 2 → ℝ) o •
        (![m a, (1 - ρ)⁻¹ • (c a - ρ • m a)] : Fin 2 → V) o = m a
    rw [Finset.sum_singleton, Finset.sum_singleton]
    exact inv_smul_smul₀ hρ0.ne' (m a)

/-- N27e (MATHEMATICS, MG 3.4 (3), two bodies with a removed option that has them apart). For two bodies, d ≥ 2
coordinates, any amounts, any centres x̄_A ≠ x̄_B and any ρ ∈ (0, 1), there are odds (on two options) under which
X_R = X₀ and S ≠ 0, with the two bodies apart in both options; then, as the item's closing sentence says, the
centre of energy is kept and the moment about X₀ is not 0. -/
theorem N27e [Fintype κ] (h2 : 2 ≤ Fintype.card κ) (A : Amounts 2) (c : Fin 2 → κ → ℝ) (hc : c 0 ≠ c 1)
    (ρ : ℝ) (hρ0 : 0 < ρ) (hρ1 : ρ < 1) :
    ∃ (Q : OverlapOdds (Fin 2)) (x : Fin 2 → Fin 2 → κ → ℝ),
      Q.ρ = ρ ∧ (∀ a, mean Q.P₀ (x a) = c a) ∧ (∀ o, x 0 o ≠ x 1 o) ∧
      X_R Q A one_le_two_bodies x = X₀ Q A one_le_two_bodies x ∧ wedgeS Q A one_le_two_bodies x ≠ 0 ∧
      X₁ Q A one_le_two_bodies x = X₀ Q A one_le_two_bodies x ∧
      momentM Q A x (X₀ Q A one_le_two_bodies x) ≠ 0 := by
  have hT : A.E 0 + A.E 1 ≠ 0 := (add_pos (A.pos 0) (A.pos 1)).ne'
  have hinv : (A.E 0 + A.E 1)⁻¹ * (A.E 0 + A.E 1) = 1 := inv_mul_cancel₀ hT
  obtain ⟨v, -, hv⟩ := exists_wedge_ne_zero h2 (sub_ne_zero.2 hc)
  have hv0 : v ≠ 0 := fun h => hv (by rw [h, wedge_zero_right])
  obtain ⟨X, hX⟩ : ∃ X : κ → ℝ, X = centre A one_le_two_bodies c := ⟨_, rfl⟩
  have hXv : X = (A.E 0 + A.E 1)⁻¹ • (A.E 0 • c 0 + A.E 1 • c 1) := by
    rw [hX]
    unfold centre
    rw [Fin.sum_univ_two, Fin.sum_univ_two]
  obtain ⟨m, hm0, hm1⟩ : ∃ m : Fin 2 → κ → ℝ, m 0 = X + (A.E 1 / (A.E 0 + A.E 1)) • v ∧
      m 1 = X - (A.E 0 / (A.E 0 + A.E 1)) • v :=
    ⟨![X + (A.E 1 / (A.E 0 + A.E 1)) • v, X - (A.E 0 / (A.E 0 + A.E 1)) • v], rfl, rfl⟩
  have e1 : c 0 - X = (A.E 1 / (A.E 0 + A.E 1)) • (c 0 - c 1) := by
    rw [hXv]
    linear_combination (norm := module) -(hinv • c 0)
  have e2 : X + (A.E 1 / (A.E 0 + A.E 1)) • v - (X - (A.E 0 / (A.E 0 + A.E 1)) • v) = v := by
    linear_combination (norm := module) hinv • v
  obtain ⟨Q, x, -, -, -, hQρ, hmean, hrem, hx0, hx1⟩ := two_option_odds ρ hρ0 hρ1 m c
  have hX₀ : X₀ Q A one_le_two_bodies x = X := by
    rw [hX]
    unfold X₀
    congr 1
    funext a
    exact hmean a
  have hXR : X_R Q A one_le_two_bodies x = X := by
    have e3 : X_R Q A one_le_two_bodies x = centre A one_le_two_bodies m := by
      unfold X_R
      congr 1
      funext a
      exact hrem a
    rw [e3]
    unfold centre
    rw [Fin.sum_univ_two, Fin.sum_univ_two, hm0, hm1]
    linear_combination (norm := module) hinv • X
  have hS : wedgeS Q A one_le_two_bodies x =
      (A.E 0 * (A.E 1 / (A.E 0 + A.E 1))) • wedge (c 0 - c 1) v := by
    rw [(N27d Q A x).1, hmean, hX₀, hrem, hrem, hm0, hm1, e1, e2, wedge_smul_left, smul_smul]
  have hS0 : wedgeS Q A one_le_two_bodies x ≠ 0 := by
    rw [hS]
    intro h
    exact hv (vec_eq_zero_of_smul (mul_ne_zero (A.pos 0).ne' (div_ne_zero (A.pos 1).ne' hT)) h)
  have hapart : ∀ o, x 0 o ≠ x 1 o := by
    intro o
    fin_cases o
    · show x 0 0 ≠ x 1 0
      rw [hx0, hx0, hm0, hm1]
      intro h
      apply hv0
      linear_combination (norm := module) h - hinv • v
    · show x 0 1 ≠ x 1 1
      rw [hx1, hx1]
      intro h
      have h' : c 0 - c 1 = ρ • (m 0 - m 1) := by
        have e := congrArg (fun w => (1 - ρ) • w) h
        simp only [smul_inv_smul₀ (sub_pos.2 hρ1).ne'] at e
        linear_combination (norm := module) e
      rw [hm0, hm1, e2] at h'
      apply hv
      rw [h', wedge_smul_left, wedge_self, smul_zero]
  have hM : momentM Q A x (X₀ Q A one_le_two_bodies x) ≠ 0 := by
    rw [N27c_moment Q A one_le_two_bodies x, sub_self, wedge_zero_left, smul_zero, add_zero]
    intro h
    exact hS0 (vec_eq_zero_of_smul (neg_ne_zero.2 Q.k_ne_zero) h)
  exact ⟨Q, x, hQρ, hmean, hapart, hXR.trans hX₀.symm, hS0,
    (N27c_centre Q A one_le_two_bodies x).2.2 (hXR.trans hX₀.symm), hM⟩

/-- N28c (MATHEMATICS), its last sentence: where all the centres are at one place, S = 0 for every odds. For every
N ≥ 1, where the centres are defined. -/
theorem N28c_one_place (Q : OverlapOdds Ω) {N : ℕ} (A : Amounts N) (hN : 1 ≤ N) (x : Fin N → Ω → κ → ℝ)
    (hall : ∀ a b, mean Q.P₀ (x a) = mean Q.P₀ (x b)) : wedgeS Q A hN x = 0 := by
  have hc : ∀ a, mean Q.P₀ (x a) = X₀ Q A hN x := by
    intro a
    unfold X₀ centre
    rw [Finset.sum_congr rfl (fun b _ =>
        show A.E b • mean Q.P₀ (x b) = A.E b • mean Q.P₀ (x a) by rw [hall b a]),
      ← Finset.sum_smul, inv_smul_smul₀ (A.total_pos hN).ne']
  unfold wedgeS
  exact Finset.sum_eq_zero (fun a _ => by rw [hc a, sub_self, wedge_zero_left, smul_zero])

end Overlap

/-! ## Two bodies at an overlap (S22, S23: N22a to N22c), as instances of the N bodies of S27 -/

section TwoBodies

variable {ι V : Type*} [Fintype ι] [AddCommGroup V] [Module ℝ V]

/-- N22a (DEFINITION): the overlapped share ρ = Σ_i pA(i) pB(i). -/
def overlapShare (pA pB : ι → ℝ) : ℝ := ∑ i, pA i * pB i

/-- N22a (DEFINITION): the overlap's mean place x_ov = ρ⁻¹ Σ_i pA(i) pB(i) x_i. -/
def overlapPlace (pA pB : ι → ℝ) (x : ι → V) : V := (overlapShare pA pB)⁻¹ • ∑ i, (pA i * pB i) • x i

/-- N22a (DEFINITION): the centre of energy X(c_A, c_B) = (E_A c_A + E_B c_B)/(E_A + E_B), for E_A + E_B ≠ 0 (the
proof `_h`). -/
def centreTwo (EA EB : ℝ) (_h : EA + EB ≠ 0) (cA cB : V) : V := (EA + EB)⁻¹ • (EA • cA + EB • cB)

/-- N22a (DEFINITION): the moment of the shifts about O, M(O) = E_A (x̄_A − O) ∧ Δ_A + E_B (x̄_B − O) ∧ Δ_B, written
with the wedge (in ℝ³ with the cross product, `cross_sum_eq_zero_iff`). -/
def momentTwo {κ : Type*} (EA EB : ℝ) (cA cB ΔA ΔB O : κ → ℝ) : κ → κ → ℝ :=
  EA • wedge (cA - O) ΔA + EB • wedge (cB - O) ΔB

/-- N22a: a sum over the options (i, i) is a sum over ι. -/
theorem sum_filter_diag [DecidableEq ι] {W : Type*} [AddCommMonoid W] (f : ι × ι → W) :
    ∑ o ∈ Finset.univ.filter (fun o : ι × ι => o.1 = o.2), f o = ∑ i, f (i, i) := by
  rw [Finset.sum_filter, Fintype.sum_prod_type]
  exact Finset.sum_congr rfl (fun i _ =>
    Finset.sum_ite_eq_of_mem Finset.univ i (fun y => f (i, y)) (Finset.mem_univ i))

/-- N22a: under the product odds, body A's mean place is Σ_i pA(i) x_i. -/
theorem mean_fst {pA pB : ι → ℝ} {P₀ : ι × ι → ℝ} (product : ∀ o, P₀ o = pA o.1 * pB o.2)
    (normB : ∑ j, pB j = 1) (x : ι → V) : mean P₀ (fun o => x o.1) = mean pA x := by
  unfold mean
  rw [Fintype.sum_prod_type]
  refine Finset.sum_congr rfl (fun i _ => ?_)
  simp only [product]
  rw [← Finset.sum_smul, ← Finset.mul_sum, normB, mul_one]

/-- N22a: under the product odds, body B's mean place is Σ_j pB(j) x_j. -/
theorem mean_snd {pA pB : ι → ℝ} {P₀ : ι × ι → ℝ} (product : ∀ o, P₀ o = pA o.1 * pB o.2)
    (normA : ∑ i, pA i = 1) (x : ι → V) : mean P₀ (fun o => x o.2) = mean pB x := by
  unfold mean
  rw [Fintype.sum_prod_type_right]
  refine Finset.sum_congr rfl (fun j _ => ?_)
  simp only [product]
  rw [← Finset.sum_smul, ← Finset.sum_mul, normA, one_mul]

/-- N22a in the terms of N27a: the odds of N22a, with the hypotheses of N22b, are odds of an overlap whose options
are ι × ι and whose removed options are the pairs (i, i); body A is at x_i and body B at x_j in the option (i, j);
both removed means are x_ov, and in every removed option the two bodies are at one place. -/
theorem two_body_overlap [DecidableEq ι] {pA pB : ι → ℝ} {P₀ P₁ g : ι × ι → ℝ} (x : ι → V)
    (normA : ∑ i, pA i = 1) (normB : ∑ j, pB j = 1) (product : ∀ o, P₀ o = pA o.1 * pB o.2)
    (apart : ∀ o : ι × ι, o.1 ≠ o.2 → g o = 1) (overlapped : ∀ i, g (i, i) = 0)
    (filt : ∀ o, P₁ o = P₀ o * g o / ∑ b, P₀ b * g b)
    (hρ0 : 0 < overlapShare pA pB) (hρ1 : overlapShare pA pB < 1) :
    ∃ Q : OverlapOdds (ι × ι), Q.P₀ = P₀ ∧ Q.P₁ = P₁ ∧ Q.ρ = overlapShare pA pB ∧
      removedMean Q (fun o => x o.1) = overlapPlace pA pB x ∧
      removedMean Q (fun o => x o.2) = overlapPlace pA pB x ∧ ∀ o ∈ Q.R, x o.1 = x o.2 := by
  have hdiag : ∑ o ∈ Finset.univ.filter (fun o : ι × ι => o.1 = o.2), P₀ o = overlapShare pA pB := by
    rw [sum_filter_diag]
    exact Finset.sum_congr rfl (fun i _ => product (i, i))
  have hdiag2 : ∀ y : ι × ι → V, (∀ i, y (i, i) = x i) →
      ∑ o ∈ Finset.univ.filter (fun o : ι × ι => o.1 = o.2), P₀ o • y o = ∑ i, (pA i * pB i) • x i := by
    intro y hy
    rw [sum_filter_diag]
    exact Finset.sum_congr rfl (fun i _ => by simp only [product, hy i])
  let Q : OverlapOdds (ι × ι) :=
    { P₀ := P₀
      R := Finset.univ.filter (fun o : ι × ι => o.1 = o.2)
      g := g
      P₁ := P₁
      sum_one := by
        rw [Fintype.sum_prod_type]
        simp only [product, ← Finset.mul_sum, normB, mul_one, normA]
      g_removed := by
        rintro ⟨i, j⟩ ho
        have h : i = j := (Finset.mem_filter.1 ho).2
        subst h
        exact overlapped i
      g_kept := by
        rintro ⟨i, j⟩ ho
        exact apart (i, j) (fun h => ho (Finset.mem_filter.2 ⟨Finset.mem_univ _, h⟩))
      after := filt
      share_pos := by
        rw [hdiag]
        exact hρ0
      share_lt_one := by
        rw [hdiag]
        exact hρ1 }
  refine ⟨Q, rfl, rfl, hdiag, ?_, ?_, ?_⟩
  · show (∑ o ∈ Finset.univ.filter (fun o : ι × ι => o.1 = o.2), P₀ o)⁻¹ •
      ∑ o ∈ Finset.univ.filter (fun o : ι × ι => o.1 = o.2), P₀ o • x o.1 = overlapPlace pA pB x
    rw [hdiag]
    unfold overlapPlace
    congr 1
    exact hdiag2 _ (fun i => rfl)
  · show (∑ o ∈ Finset.univ.filter (fun o : ι × ι => o.1 = o.2), P₀ o)⁻¹ •
      ∑ o ∈ Finset.univ.filter (fun o : ι × ι => o.1 = o.2), P₀ o • x o.2 = overlapPlace pA pB x
    rw [hdiag]
    unfold overlapPlace
    congr 1
    exact hdiag2 _ (fun i => rfl)
  · intro o ho
    rw [(Finset.mem_filter.1 ho).2]

/-- N22b (MATHEMATICS, `skew_away`; hypotheses `normA`, `normB`, `product`, `apart`, `overlapped`, `filt` and
0 < ρ < 1), for places in any real vector space. With k = ρ/(1 − ρ): x̄_A¹ = x̄_A − k(x_ov − x̄_A) and
x̄_B¹ = x̄_B − k(x_ov − x̄_B). An instance of N27b. -/
theorem N22b {pA pB : ι → ℝ} {P₀ P₁ g : ι × ι → ℝ} (x : ι → V)
    (normA : ∑ i, pA i = 1) (normB : ∑ j, pB j = 1) (product : ∀ o, P₀ o = pA o.1 * pB o.2)
    (apart : ∀ o : ι × ι, o.1 ≠ o.2 → g o = 1) (overlapped : ∀ i, g (i, i) = 0)
    (filt : ∀ o, P₁ o = P₀ o * g o / ∑ b, P₀ b * g b)
    (hρ0 : 0 < overlapShare pA pB) (hρ1 : overlapShare pA pB < 1) :
    mean P₁ (fun o => x o.1) = mean pA x -
        (overlapShare pA pB / (1 - overlapShare pA pB)) • (overlapPlace pA pB x - mean pA x) ∧
      mean P₁ (fun o => x o.2) = mean pB x -
        (overlapShare pA pB / (1 - overlapShare pA pB)) • (overlapPlace pA pB x - mean pB x) := by
  classical
  obtain ⟨Q, hP₀, hP₁, hρ, hmA, hmB, -⟩ :=
    two_body_overlap x normA normB product apart overlapped filt hρ0 hρ1
  have hA := N27b Q (fun o => x o.1)
  have hB := N27b Q (fun o => x o.2)
  unfold shift OverlapOdds.k at hA hB
  rw [hmA, hρ, hP₀, hP₁, mean_fst product normB x] at hA
  rw [hmB, hρ, hP₀, hP₁, mean_snd product normA x] at hB
  exact ⟨by linear_combination (norm := module) hA, by linear_combination (norm := module) hB⟩

/-- N22c (MATHEMATICS, `one_condition`; the hypotheses of N22b and E_A > 0, E_B > 0), with the places in κ → ℝ for
every finite set κ of coordinates. (a) X(x̄_A¹, x̄_B¹) = X₀ (the centre of energy kept) holds exactly when (c) x_ov =
X₀, for every d; and, with d ≥ 2 coordinates, (b) M(O) = 0 for every O holds exactly when (c). So with d ≥ 2 the
three are equivalent. An instance of N27c and N27d. (With at most one coordinate every wedge is 0,
`wedge_eq_zero_of_card_le_one`, so (b) holds whatever the odds, and d ≥ 2 is needed for (b) ⟺ (c).) -/
theorem N22c {κ : Type*} [Fintype κ] {pA pB : ι → ℝ} {P₀ P₁ g : ι × ι → ℝ} {EA EB : ℝ} (x : ι → κ → ℝ)
    (normA : ∑ i, pA i = 1) (normB : ∑ j, pB j = 1) (product : ∀ o, P₀ o = pA o.1 * pB o.2)
    (apart : ∀ o : ι × ι, o.1 ≠ o.2 → g o = 1) (overlapped : ∀ i, g (i, i) = 0)
    (filt : ∀ o, P₁ o = P₀ o * g o / ∑ b, P₀ b * g b)
    (hρ0 : 0 < overlapShare pA pB) (hρ1 : overlapShare pA pB < 1) (hEA : 0 < EA) (hEB : 0 < EB) :
    (centreTwo EA EB (add_pos hEA hEB).ne' (mean P₁ (fun o => x o.1)) (mean P₁ (fun o => x o.2)) =
        centreTwo EA EB (add_pos hEA hEB).ne' (mean pA x) (mean pB x) ↔
      overlapPlace pA pB x = centreTwo EA EB (add_pos hEA hEB).ne' (mean pA x) (mean pB x)) ∧
    (2 ≤ Fintype.card κ →
      ((∀ O, momentTwo EA EB (mean pA x) (mean pB x) (mean P₁ (fun o => x o.1) - mean pA x)
          (mean P₁ (fun o => x o.2) - mean pB x) O = 0) ↔
        overlapPlace pA pB x = centreTwo EA EB (add_pos hEA hEB).ne' (mean pA x) (mean pB x))) := by
  classical
  obtain ⟨Q, hP₀, hP₁, -, hmA, hmB, hsame⟩ :=
    two_body_overlap x normA normB product apart overlapped filt hρ0 hρ1
  obtain ⟨A, hA0, hA1⟩ : ∃ A : Amounts 2, A.E 0 = EA ∧ A.E 1 = EB :=
    ⟨⟨![EA, EB], fun a => by fin_cases a <;> simp [hEA, hEB]⟩, rfl, rfl⟩
  obtain ⟨xb, hx0, hx1⟩ : ∃ xb : Fin 2 → ι × ι → κ → ℝ, xb 0 = (fun o => x o.1) ∧ xb 1 = (fun o => x o.2) :=
    ⟨![fun o => x o.1, fun o => x o.2], rfl, rfl⟩
  have hcentre : ∀ y : Fin 2 → κ → ℝ,
      centre A one_le_two_bodies y = centreTwo EA EB (add_pos hEA hEB).ne' (y 0) (y 1) := by
    intro y
    unfold centre centreTwo
    rw [Fin.sum_univ_two, Fin.sum_univ_two, hA0, hA1]
  have hps : ∀ y : ι × ι → κ → ℝ, mean Q.P₀ y + shift Q y = mean Q.P₁ y := fun y => by
    unfold shift
    abel
  have hX₀ : X₀ Q A one_le_two_bodies xb = centreTwo EA EB (add_pos hEA hEB).ne' (mean pA x) (mean pB x) := by
    unfold X₀
    rw [hcentre, hx0, hx1, hP₀, mean_fst product normB x, mean_snd product normA x]
  have hX₁ : X₁ Q A one_le_two_bodies xb =
      centreTwo EA EB (add_pos hEA hEB).ne' (mean P₁ (fun o => x o.1)) (mean P₁ (fun o => x o.2)) := by
    unfold X₁
    rw [hcentre, hps, hps, hx0, hx1, hP₁]
  have hXR : X_R Q A one_le_two_bodies xb = overlapPlace pA pB x := by
    unfold X_R
    rw [hcentre, hx0, hx1, hmA, hmB]
    unfold centreTwo
    rw [← add_smul, inv_smul_smul₀ (add_pos hEA hEB).ne']
  have hM : ∀ O, momentM Q A xb O = momentTwo EA EB (mean pA x) (mean pB x)
      (mean P₁ (fun o => x o.1) - mean pA x) (mean P₁ (fun o => x o.2) - mean pB x) O := by
    intro O
    unfold momentM shift momentTwo
    rw [Fin.sum_univ_two, hA0, hA1, hx0, hx1, hP₀, hP₁, mean_fst product normB x, mean_snd product normA x]
  constructor
  · rw [← hX₀, ← hX₁, ← hXR]
    exact (N27c_centre Q A one_le_two_bodies xb).2
  · intro h2
    have hR : ∀ o ∈ Q.R, xb 0 o = xb 1 o := by
      rw [hx0, hx1]
      exact hsame
    have key := (((N27d Q A xb).2 hR).2.2 h2).2
    rw [← hX₀, ← hXR]
    simp only [← hM]
    exact key

/-- N22c, the case its (b) ⟺ (c) does not cover: with at most one coordinate (d = 0 or d = 1), (b) holds, M(O) = 0
for every O, whatever the odds, the amounts and the places; so with d = 1, on the whole class with x_ov ≠ X₀, (b)
holds and (c) fails. This is why d ≥ 2 is asked for (b) ⟺ (c). -/
theorem N22c_dim_le_one {κ : Type*} [Fintype κ] (h1 : Fintype.card κ ≤ 1) (EA EB : ℝ) (cA cB ΔA ΔB : κ → ℝ)
    (O : κ → ℝ) : momentTwo EA EB cA cB ΔA ΔB O = 0 := by
  unfold momentTwo
  rw [wedge_eq_zero_of_card_le_one h1 (cA - O) ΔA, wedge_eq_zero_of_card_le_one h1 (cB - O) ΔB, smul_zero,
    smul_zero, add_zero]

end TwoBodies

/-! ## The N-body forms of S28 for N ≥ 3 (N28b, N28c) -/

section Constructions

variable {κ : Type*}

/-- N ≥ 3 gives N ≥ 1. -/
theorem one_le_of_three_le {N : ℕ} (hN : 3 ≤ N) : 1 ≤ N := by omega

/-- A sum against one coefficient: Σ_a (Pi.single k r)(a) f(a) = r f(k). -/
theorem sum_piSingle_smul {N : ℕ} {W : Type*} [AddCommGroup W] [Module ℝ W] (k : Fin N) (r : ℝ)
    (f : Fin N → W) : ∑ a, (Pi.single k r : Fin N → ℝ) a • f a = r • f k := by
  rw [Finset.sum_eq_single k (fun b _ hb => by rw [Pi.single_eq_of_ne hb, zero_smul])
    (fun h => absurd (Finset.mem_univ k) h), Pi.single_eq_same]

/-- A sum against one coefficient, real values: Σ_a f(a) (Pi.single k r)(a) = f(k) r. -/
theorem sum_mul_piSingle {N : ℕ} (k : Fin N) (r : ℝ) (f : Fin N → ℝ) :
    ∑ a, f a * (Pi.single k r : Fin N → ℝ) a = f k * r := by
  rw [Finset.sum_eq_single k (fun b _ hb => by rw [Pi.single_eq_of_ne hb, mul_zero])
    (fun h => absurd (Finset.mem_univ k) h), Pi.single_eq_same]

/-- N28c, a step of its proof: for N ≥ 3 and centres not all at one place, there are three different bodies i, j,
l with x̄_i ≠ x̄_j and 𝓔_i x̄_i + 𝓔_j x̄_j − (𝓔_i + 𝓔_j) x̄_l ≠ 0 (that is, μ_ij ≠ x̄_l). -/
theorem good_triple {N : ℕ} (hN : 3 ≤ N) (A : Amounts N) (c : Fin N → κ → ℝ) (hc : ∃ a b, c a ≠ c b) :
    ∃ i j l : Fin N, i ≠ j ∧ i ≠ l ∧ j ≠ l ∧ c i ≠ c j ∧
      A.E i • c i + A.E j • c j - (A.E i + A.E j) • c l ≠ 0 := by
  obtain ⟨a, b, hab⟩ := hc
  have hab' : a ≠ b := fun h => hab (by rw [h])
  obtain ⟨l, hla, hlb⟩ : ∃ l, l ≠ a ∧ l ≠ b := by
    have hcard : ({a, b} : Finset (Fin N)).card < (Finset.univ : Finset (Fin N)).card := by
      rw [Finset.card_univ, Fintype.card_fin]
      exact lt_of_le_of_lt Finset.card_le_two (by omega)
    obtain ⟨l, -, hl⟩ := Finset.exists_mem_notMem_of_card_lt_card hcard
    rw [Finset.mem_insert, Finset.mem_singleton, not_or] at hl
    exact ⟨l, hl.1, hl.2⟩
  by_cases hD : A.E a • c a + A.E b • c b - (A.E a + A.E b) • c l = 0
  · have hcal : c a ≠ c l := by
      intro h
      rw [← h] at hD
      have e : A.E b • (c b - c a) = 0 := by linear_combination (norm := module) hD
      exact hab (sub_eq_zero.1 (vec_eq_zero_of_smul (A.pos b).ne' e)).symm
    have hD2 : A.E a • c a + A.E l • c l - (A.E a + A.E l) • c b ≠ 0 := by
      intro hD2
      have e1 : (A.E a + A.E b + A.E l) • (c b - c l) = 0 := by
        linear_combination (norm := module) hD - hD2
      have hpos : A.E a + A.E b + A.E l ≠ 0 :=
        (add_pos (add_pos (A.pos a) (A.pos b)) (A.pos l)).ne'
      have hbl : c b = c l := sub_eq_zero.1 (vec_eq_zero_of_smul hpos e1)
      rw [← hbl] at hD
      have e2 : A.E a • (c a - c b) = 0 := by linear_combination (norm := module) hD
      exact hab (sub_eq_zero.1 (vec_eq_zero_of_smul (A.pos a).ne' e2))
    exact ⟨a, l, b, Ne.symm hla, hab', hlb, hcal, hD2⟩
  · exact ⟨a, b, l, hab', Ne.symm hla, Ne.symm hlb, hab, hD⟩

/-- N28c (MATHEMATICS, MG 3.4 (4′): every amounts, every centres not all at one place). For every N ≥ 3, d ≥ 2
coordinates, amounts 𝓔_a > 0, centres x̄_a not all at one place and ρ ∈ (0, 1), there are odds on two options, a
removed option (share ρ) with two bodies at one place and a kept option (share 1 − ρ) with no two bodies at one
place, with exactly these centres, under which X_R = X₀ and S ≠ 0. -/
theorem N28c [Fintype κ] (h2 : 2 ≤ Fintype.card κ) {N : ℕ} (hN : 3 ≤ N) (A : Amounts N)
    (c : Fin N → κ → ℝ) (hc : ∃ a b, c a ≠ c b) (ρ : ℝ) (hρ0 : 0 < ρ) (hρ1 : ρ < 1) :
    ∃ (Q : OverlapOdds (Fin 2)) (x : Fin N → Fin 2 → κ → ℝ),
      Q.R = {0} ∧ Q.P₀ 0 = ρ ∧ Q.P₀ 1 = 1 - ρ ∧ (∀ a, mean Q.P₀ (x a) = c a) ∧
      (∃ i j, i ≠ j ∧ x i 0 = x j 0) ∧ (∀ a b, a ≠ b → x a 1 ≠ x b 1) ∧
      X_R Q A (one_le_of_three_le hN) x = X₀ Q A (one_le_of_three_le hN) x ∧
      wedgeS Q A (one_le_of_three_le hN) x ≠ 0 := by
  have hN1 : 1 ≤ N := one_le_of_three_le hN
  have hT : (∑ a, A.E a) ≠ 0 := (A.total_pos hN1).ne'
  obtain ⟨i, j, l, hij, hil, hjl, hcij, hD⟩ := good_triple hN A c hc
  -- the coefficients δ: δ_i = δ_j = 𝓔_l, δ_l = −(𝓔_i + 𝓔_j), 0 elsewhere
  obtain ⟨δ, hδ⟩ : ∃ δ : Fin N → ℝ,
      δ = Pi.single i (A.E l) + Pi.single j (A.E l) - Pi.single l (A.E i + A.E j) := ⟨_, rfl⟩
  have hδi : δ i = A.E l := by
    rw [hδ]
    simp [hij, hil]
  have hδj : δ j = A.E l := by
    rw [hδ]
    simp [hij.symm, hjl]
  have hsumδ : ∀ w : Fin N → κ → ℝ,
      ∑ a, δ a • w a = A.E l • w i + A.E l • w j - (A.E i + A.E j) • w l := by
    intro w
    rw [hδ]
    simp only [Pi.add_apply, Pi.sub_apply, add_smul, sub_smul, Finset.sum_add_distrib,
      Finset.sum_sub_distrib, sum_piSingle_smul]
  have hsumδE : ∑ a, A.E a * δ a = 0 := by
    rw [hδ]
    simp only [Pi.add_apply, Pi.sub_apply, mul_add, mul_sub, Finset.sum_add_distrib, Finset.sum_sub_distrib,
      sum_mul_piSingle]
    ring
  -- the coefficients η: different for every two bodies but i and j, η_i = η_j, Σ_a 𝓔_a η_a = 0
  obtain ⟨θ, hθ⟩ : ∃ θ : Fin N → ℝ, ∀ y, θ y = if y = j then ((i : ℕ) : ℝ) else ((y : ℕ) : ℝ) :=
    ⟨fun y => if y = j then ((i : ℕ) : ℝ) else ((y : ℕ) : ℝ), fun y => rfl⟩
  obtain ⟨η, hη⟩ : ∃ η : Fin N → ℝ, ∀ y, η y = θ y - (∑ a, A.E a * θ a) / (∑ a, A.E a) :=
    ⟨fun y => θ y - (∑ a, A.E a * θ a) / (∑ a, A.E a), fun y => rfl⟩
  have hηsum : ∑ a, A.E a * η a = 0 := by
    have hTinv : (∑ a, A.E a) * (∑ a, A.E a)⁻¹ = 1 := mul_inv_cancel₀ hT
    simp only [hη, mul_sub, Finset.sum_sub_distrib, ← Finset.sum_mul]
    linear_combination (-(∑ a, A.E a * θ a)) * hTinv
  have hηij : η i = η j := by
    rw [hη, hη, hθ, hθ, ite_eq_right hij, ite_eq_left rfl]
  have hθinj : ∀ a b, a ≠ b → θ a = θ b → (a = i ∧ b = j) ∨ (a = j ∧ b = i) := by
    intro a b hab h
    rw [hθ, hθ] at h
    by_cases ha : a = j
    · by_cases hb : b = j
      · exact absurd (ha.trans hb.symm) hab
      · rw [ite_eq_left ha, ite_eq_right hb] at h
        exact Or.inr ⟨ha, (Fin.ext (Nat.cast_injective h)).symm⟩
    · by_cases hb : b = j
      · rw [ite_eq_right ha, ite_eq_left hb] at h
        exact Or.inl ⟨Fin.ext (Nat.cast_injective h), hb⟩
      · rw [ite_eq_right ha, ite_eq_right hb] at h
        exact absurd (Fin.ext (Nat.cast_injective h)) hab
  have hpair : ∀ a b, a ≠ b → η a = η b → δ a = δ b ∧ c a ≠ c b := by
    intro a b hab h
    have hθab : θ a = θ b := by
      rw [hη, hη] at h
      linarith
    rcases hθinj a b hab hθab with ⟨ha, hb⟩ | ⟨ha, hb⟩
    · rw [ha, hb, hδi, hδj]
      exact ⟨rfl, hcij⟩
    · rw [ha, hb, hδi, hδj]
      exact ⟨rfl, fun h => hcij h.symm⟩
  -- the centre X of the given centres, and the two vectors Wδ, Wη
  obtain ⟨X, hX⟩ : ∃ X : κ → ℝ, X = centre A hN1 c := ⟨_, rfl⟩
  obtain ⟨Wδ, hWδ⟩ : ∃ W : κ → ℝ, W = ∑ a, δ a • (A.E a • (c a - X)) := ⟨_, rfl⟩
  obtain ⟨Wη, hWη⟩ : ∃ W : κ → ℝ, W = ∑ a, η a • (A.E a • (c a - X)) := ⟨_, rfl⟩
  have hWδ0 : Wδ ≠ 0 := by
    have e : Wδ = A.E l • (A.E i • c i + A.E j • c j - (A.E i + A.E j) • c l) := by
      rw [hWδ]
      refine (hsumδ _).trans ?_
      module
    rw [e]
    intro h
    exact hD (vec_eq_zero_of_smul (A.pos l).ne' h)
  obtain ⟨u, -, hu⟩ := exists_wedge_ne_zero h2 hWδ0
  have hu0 : u ≠ 0 := fun h => hu (by rw [h, wedge_zero_right])
  -- one real parameter ε, chosen off a finite set
  have hfin : ({ε : ℝ | wedge Wδ u + ε • wedge Wη u = 0} ∪
      ⋃ p : Fin N × Fin N, {ε : ℝ | p.1 ≠ p.2 ∧
        c p.1 - c p.2 = (ρ * (δ p.1 + ε * η p.1 - (δ p.2 + ε * η p.2))) • u}).Finite := by
    apply Set.Finite.union
    · apply Set.Subsingleton.finite
      intro ε₁ h₁ ε₂ h₂
      have h₁' : wedge Wδ u + ε₁ • wedge Wη u = 0 := h₁
      have h₂' : wedge Wδ u + ε₂ • wedge Wη u = 0 := h₂
      by_contra hne
      have e : (ε₁ - ε₂) • wedge Wη u = 0 := by linear_combination (norm := module) h₁' - h₂'
      have hη0 : wedge Wη u = 0 := vec_eq_zero_of_smul (sub_ne_zero.2 hne) e
      rw [hη0, smul_zero, add_zero] at h₁'
      exact hu h₁'
    · apply Set.finite_iUnion
      rintro ⟨a, b⟩
      apply Set.Subsingleton.finite
      intro ε₁ h₁ ε₂ h₂
      obtain ⟨hab, h₁'⟩ := h₁
      obtain ⟨-, h₂'⟩ := h₂
      change a ≠ b at hab
      change c a - c b = (ρ * (δ a + ε₁ * η a - (δ b + ε₁ * η b))) • u at h₁'
      change c a - c b = (ρ * (δ a + ε₂ * η a - (δ b + ε₂ * η b))) • u at h₂'
      by_cases hηab : η a = η b
      · obtain ⟨hδab, hcab⟩ := hpair a b hab hηab
        exfalso
        apply hcab
        rw [← sub_eq_zero, h₁', hδab, hηab, sub_self, mul_zero, zero_smul]
      · have e : (ρ * (ε₁ - ε₂) * (η a - η b)) • u = 0 := by
          linear_combination (norm := module) h₂' - h₁'
        have hs : ρ * (ε₁ - ε₂) * (η a - η b) = 0 := by
          by_contra hs
          exact hu0 (vec_eq_zero_of_smul hs e)
        rcases mul_eq_zero.1 hs with h | h
        · rcases mul_eq_zero.1 h with h' | h'
          · exact absurd h' hρ0.ne'
          · linarith
        · exact absurd (sub_eq_zero.1 h) hηab
  obtain ⟨ε, hε⟩ := hfin.exists_notMem
  have hε1 : wedge Wδ u + ε • wedge Wη u ≠ 0 := fun h => hε (Set.mem_union_left _ h)
  have hε2 : ∀ a b, a ≠ b → c a - c b ≠ (ρ * (δ a + ε * η a - (δ b + ε * η b))) • u :=
    fun a b hab h => hε (Set.mem_union_right _ (Set.mem_iUnion.2 ⟨(a, b), hab, h⟩))
  -- the removed places m_a = X + (δ_a + ε η_a) u, and the odds on two options
  obtain ⟨m, hm⟩ : ∃ m : Fin N → κ → ℝ, ∀ a, m a = X + (δ a + ε * η a) • u :=
    ⟨fun a => X + (δ a + ε * η a) • u, fun a => rfl⟩
  obtain ⟨Q, x, hQR, hQ0, hQ1, -, hmean, hrem, hx0, hx1⟩ := two_option_odds ρ hρ0 hρ1 m c
  have hX₀ : X₀ Q A hN1 x = X := by
    rw [hX]
    unfold X₀
    congr 1
    funext a
    exact hmean a
  have hXR : X_R Q A hN1 x = X := by
    have e1 : X_R Q A hN1 x = centre A hN1 m := by
      unfold X_R
      congr 1
      funext a
      exact hrem a
    rw [e1]
    unfold centre
    have hlam : ∑ a, A.E a * (δ a + ε * η a) = 0 := by
      have e : ∑ a, A.E a * (δ a + ε * η a) = ∑ a, A.E a * δ a + ε * ∑ a, A.E a * η a := by
        rw [Finset.mul_sum, ← Finset.sum_add_distrib]
        exact Finset.sum_congr rfl (fun a _ => by ring)
      rw [e, hsumδE, hηsum, mul_zero, add_zero]
    have e2 : ∑ a, A.E a • m a = (∑ a, A.E a) • X + (∑ a, A.E a * (δ a + ε * η a)) • u := by
      simp only [hm, smul_add, smul_smul, Finset.sum_add_distrib, ← Finset.sum_smul]
    rw [e2, hlam, zero_smul, add_zero, inv_smul_smul₀ hT]
  refine ⟨Q, x, hQR, hQ0, hQ1, hmean, ⟨i, j, hij, ?_⟩, ?_, hXR.trans hX₀.symm, ?_⟩
  · rw [hx0, hx0, hm, hm, hδi, hδj, hηij]
  · intro a b hab h
    rw [hx1, hx1] at h
    apply hε2 a b hab
    have h' : c a - ρ • m a = c b - ρ • m b := by
      have e := congrArg (fun w => (1 - ρ) • w) h
      simp only [smul_inv_smul₀ (sub_pos.2 hρ1).ne'] at e
      exact e
    rw [hm, hm] at h'
    linear_combination (norm := module) h'
  · have e : wedgeS Q A hN1 x = wedge Wδ u + ε • wedge Wη u := by
      unfold wedgeS
      rw [hX₀]
      have e1 : ∀ a, A.E a • wedge (mean Q.P₀ (x a) - X) (removedMean Q (x a) - X) =
          δ a • wedge (A.E a • (c a - X)) u + (ε * η a) • wedge (A.E a • (c a - X)) u := by
        intro a
        rw [hmean, hrem, hm]
        funext p q
        simp only [wedge, Pi.add_apply, Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
        ring
      have e3 : ∑ a, (ε * η a) • (A.E a • (c a - X)) = ε • Wη := by
        rw [hWη, Finset.smul_sum]
        exact Finset.sum_congr rfl (fun a _ => mul_smul _ _ _)
      rw [Finset.sum_congr rfl (fun a _ => e1 a), Finset.sum_add_distrib, wedge_sum_smul_left,
        wedge_sum_smul_left, ← hWδ, e3, wedge_smul_left]
    rw [e]
    exact hε1

/-- N28b: the place of body a in the option o (a map `Fin N → Bool`): p_a where o_a is false, p_{a+1} where o_a
is true; a + 1 is `finRotate N a`, indices taken mod N. -/
def cornerPlace {N : ℕ} (p : Fin N → κ → ℝ) (a : Fin N) (o : Fin N → Bool) : κ → ℝ :=
  if o a then p (finRotate N a) else p a

/-- N28b: the product odds, share α where o_a is false and 1 − α where o_a is true. -/
def productOdds {N : ℕ} (α : ℝ) (o : Fin N → Bool) : ℝ := ∏ a, if o a then 1 - α else α

/-- N28b: the option o has two bodies at one place. -/
def TwoAtOnePlace {N : ℕ} (p : Fin N → κ → ℝ) (o : Fin N → Bool) : Prop :=
  ∃ a b, a ≠ b ∧ cornerPlace p a o = cornerPlace p b o

/-- N28b: β = α^N/(α^N + (1 − α)^N). -/
def betaAfter (N : ℕ) (α : ℝ) : ℝ := α ^ N / (α ^ N + (1 - α) ^ N)

/-- For N ≥ 2, a + 1 ≠ a in `Fin N` (indices mod N). -/
theorem rotate_ne_self {N : ℕ} (hN : 2 ≤ N) (a : Fin N) : finRotate N a ≠ a :=
  Equiv.Perm.mem_support.1 (by rw [support_finRotate_of_le hN]; exact Finset.mem_univ a)

/-- For N ≥ 3, a + 2 ≠ a in `Fin N` (indices mod N). -/
theorem rotate_twice_ne_self {N : ℕ} (hN : 3 ≤ N) (a : Fin N) : finRotate N (finRotate N a) ≠ a := by
  obtain ⟨n, rfl⟩ : ∃ n, N = n + 2 + 1 := ⟨N - 3, by omega⟩
  have hv : ∀ i : Fin (n + 2 + 1), ((finRotate (n + 2 + 1) i : Fin (n + 2 + 1)) : ℕ) =
      if (i : ℕ) = n + 2 then 0 else (i : ℕ) + 1 := by
    intro i
    obtain ⟨k, hk⟩ := i
    by_cases h : k = n + 2
    · subst h
      rw [finRotate_last']
      simp
    · rw [finRotate_of_lt (by omega : k < n + 2)]
      simp [h]
  intro h
  have e := congrArg Fin.val h
  rw [hv, hv] at e
  have ha := a.isLt
  split_ifs at e <;> omega

/-- N28b, a step of its proof (going round the cycle): if o is true somewhere and false somewhere, some a has o_a
true and o_{a+1} false. For every N ≥ 2. -/
theorem exists_true_then_false {N : ℕ} (hN : 2 ≤ N) (o : Fin N → Bool) (h1 : ∃ a, o a = true)
    (h0 : ∃ b, o b = false) : ∃ a, o a = true ∧ o (finRotate N a) = false := by
  obtain ⟨a₀, ha₀⟩ := h1
  obtain ⟨b, hb⟩ := h0
  by_contra hno
  have hstep : ∀ a, o a = true → o (finRotate N a) = true := by
    intro a ha
    by_contra hf
    exact hno ⟨a, ha, by simpa using hf⟩
  have hall : ∀ k : ℕ, o ((finRotate N ^ k) a₀) = true := by
    intro k
    induction k with
    | zero => simpa using ha₀
    | succ k ih =>
      rw [pow_succ', Equiv.Perm.mul_apply]
      exact hstep _ ih
  obtain ⟨k, hk⟩ := (isCycle_finRotate_of_le hN).exists_pow_eq (rotate_ne_self hN a₀) (rotate_ne_self hN b)
  have hkb := hall k
  rw [hk, hb] at hkb
  exact Bool.false_ne_true hkb

/-- N28b, a step of its proof: with distinct places and N ≥ 2, an option is kept (no two bodies at one place)
exactly when it is one of the two constant options. -/
theorem kept_iff_constant {N : ℕ} (hN : 2 ≤ N) (p : Fin N → κ → ℝ) (hp : Function.Injective p)
    (o : Fin N → Bool) : ¬ TwoAtOnePlace p o ↔ (o = fun _ => false) ∨ (o = fun _ => true) := by
  constructor
  · intro hno
    by_contra hnc
    have h1 : ∃ a, o a = true := by
      by_contra h
      apply hnc
      left
      funext a
      by_contra ha
      exact h ⟨a, by simpa using ha⟩
    have h0 : ∃ b, o b = false := by
      by_contra h
      apply hnc
      right
      funext a
      by_contra ha
      exact h ⟨a, by simpa using ha⟩
    obtain ⟨a, ha, ha'⟩ := exists_true_then_false hN o h1 h0
    apply hno
    refine ⟨a, finRotate N a, (rotate_ne_self hN a).symm, ?_⟩
    unfold cornerPlace
    rw [ha, ha', ite_eq_left rfl, ite_eq_right Bool.false_ne_true]
  · rintro (rfl | rfl) ⟨a, b, hab, h⟩
    · unfold cornerPlace at h
      rw [ite_eq_right Bool.false_ne_true, ite_eq_right Bool.false_ne_true] at h
      exact hab (hp h)
    · unfold cornerPlace at h
      rw [ite_eq_left rfl, ite_eq_left rfl] at h
      exact hab ((finRotate N).injective (hp h))

/-- N28b, a step of its proof: under the product odds, body a is at p_a with share α and at p_{a+1} with share
1 − α: Σ_o P₀(o) [o_a = t] is α for t false and 1 − α for t true. -/
theorem productOdds_marginal {N : ℕ} (α : ℝ) (a : Fin N) (t : Bool) :
    ∑ o : Fin N → Bool, productOdds α o * (if o a = t then 1 else 0) = if t then 1 - α else α := by
  have h1 : ∀ o : Fin N → Bool, productOdds α o * (if o a = t then 1 else 0) =
      ∏ b, ((if o b then 1 - α else α) * (if b = a then (if o b = t then 1 else 0) else 1)) := by
    intro o
    unfold productOdds
    rw [Finset.prod_mul_distrib, Finset.prod_ite_eq' Finset.univ a, ite_eq_left (Finset.mem_univ a)]
  calc ∑ o : Fin N → Bool, productOdds α o * (if o a = t then 1 else 0)
      = ∑ o : Fin N → Bool, ∏ b, ((if o b then 1 - α else α) *
          (if b = a then (if o b = t then 1 else 0) else 1)) := Finset.sum_congr rfl (fun o _ => h1 o)
    _ = ∏ b, ∑ s : Bool, ((if s then 1 - α else α) * (if b = a then (if s = t then 1 else 0) else 1)) :=
        (Fintype.prod_sum (fun (b : Fin N) (s : Bool) =>
          (if s then 1 - α else α) * (if b = a then (if s = t then 1 else 0) else 1))).symm
    _ = if t then 1 - α else α := by
        rw [Finset.prod_eq_single a]
        · cases t <;> simp
        · intro b _ hb
          simp [hb]
        · intro h
          exact absurd (Finset.mem_univ a) h

/-- N28b, a step of its proof: x̄_a = α p_a + (1 − α) p_{a+1} under the product odds. -/
theorem mean_cornerPlace {N : ℕ} (α : ℝ) (p : Fin N → κ → ℝ) (a : Fin N) :
    mean (productOdds α) (cornerPlace p a) = α • p a + (1 - α) • p (finRotate N a) := by
  have hsplit : ∀ o : Fin N → Bool, productOdds α o • cornerPlace p a o =
      (productOdds α o * (if o a = false then 1 else 0)) • p a +
        (productOdds α o * (if o a = true then 1 else 0)) • p (finRotate N a) := by
    intro o
    unfold cornerPlace
    cases h : o a <;> simp
  unfold mean
  rw [Finset.sum_congr rfl (fun o _ => hsplit o), Finset.sum_add_distrib, ← Finset.sum_smul,
    ← Finset.sum_smul, productOdds_marginal, productOdds_marginal]
  simp

/-- N28b: the odds of the all-false option are α^N. -/
theorem productOdds_false {N : ℕ} (α : ℝ) : productOdds α (fun _ : Fin N => false) = α ^ N := by
  unfold productOdds
  simp

/-- N28b: the odds of the all-true option are (1 − α)^N. -/
theorem productOdds_true {N : ℕ} (α : ℝ) : productOdds α (fun _ : Fin N => true) = (1 - α) ^ N := by
  unfold productOdds
  simp

/-- N28b (MATHEMATICS, MG 3.4 (4): for every N ≥ 3 the second condition does not follow). Let N ≥ 3, d ≥ 2,
p_0, …, p_{N−1} distinct places (indices mod N), amounts 𝓔_a > 0 with Σ_a 𝓔_a (p_{a+1} − p_a) = 0 and
Σ_a 𝓔_a p_a ∧ p_{a+1} ≠ 0, and α ∈ (0, 1) with α ≠ 1/2. Let body a be at p_a with share α and at p_{a+1} with share
1 − α, the joint odds the product (`hP₀`); remove every option with two bodies at one place and keep every other
(`hR`). Then the centre of energy is kept, and M(O) = −(β − α) Σ_a 𝓔_a p_a ∧ p_{a+1} ≠ 0 for every O, with
β = α^N/(α^N + (1 − α)^N). For every odds Q of N27a with these odds before and these removed options;
`N28b_odds_exist` shows that there is one. (The hypothesis d ≥ 2 is the item's; the proof does not use it.) -/
theorem N28b [Fintype κ] (_h2 : 2 ≤ Fintype.card κ) {N : ℕ} (hN : 3 ≤ N) (p : Fin N → κ → ℝ)
    (hp : Function.Injective p) (A : Amounts N)
    (hbal : ∑ a, A.E a • (p (finRotate N a) - p a) = 0)
    (hW : ∑ a, A.E a • wedge (p a) (p (finRotate N a)) ≠ 0)
    (α : ℝ) (hα0 : 0 < α) (hα1 : α < 1) (hα2 : α ≠ 1 / 2)
    (Q : OverlapOdds (Fin N → Bool)) (hP₀ : Q.P₀ = productOdds α)
    (hR : ∀ o, o ∈ Q.R ↔ TwoAtOnePlace p o) :
    X₁ Q A (one_le_of_three_le hN) (cornerPlace p) = X₀ Q A (one_le_of_three_le hN) (cornerPlace p) ∧
      ∀ O, momentM Q A (cornerPlace p) O =
          -(betaAfter N α - α) • ∑ a, A.E a • wedge (p a) (p (finRotate N a)) ∧
        momentM Q A (cornerPlace p) O ≠ 0 := by
  have hN2 : 2 ≤ N := by omega
  have hN1 : 1 ≤ N := one_le_of_three_le hN
  have hcfct : (fun _ : Fin N => false) ≠ (fun _ : Fin N => true) := by
    intro h
    exact Bool.false_ne_true (congrFun h ⟨0, by omega⟩)
  have hgcf : Q.g (fun _ => false) = 1 :=
    Q.g_kept _ (fun hmem => ((kept_iff_constant hN2 p hp _).2 (Or.inl rfl)) ((hR _).1 hmem))
  have hgct : Q.g (fun _ => true) = 1 :=
    Q.g_kept _ (fun hmem => ((kept_iff_constant hN2 p hp _).2 (Or.inr rfl)) ((hR _).1 hmem))
  have hgo : ∀ o, o ≠ (fun _ => false) ∧ o ≠ (fun _ => true) → Q.g o = 0 := by
    intro o ho
    apply Q.g_removed
    rw [hR o]
    by_contra hno
    rcases (kept_iff_constant hN2 p hp o).1 hno with h | h
    · exact ho.1 h
    · exact ho.2 h
  have hZ : ∑ b, Q.P₀ b * Q.g b = α ^ N + (1 - α) ^ N := by
    rw [Fintype.sum_eq_add (fun _ => false) (fun _ => true) hcfct
      (fun o ho => by simp only [hgo o ho, mul_zero]), hgcf, hgct, mul_one, mul_one, hP₀,
      productOdds_false, productOdds_true]
  have hZpos : 0 < α ^ N + (1 - α) ^ N := add_pos (pow_pos hα0 N) (pow_pos (sub_pos.2 hα1) N)
  have hcf : ∀ a, cornerPlace p a (fun _ => false) = p a := fun a => by
    unfold cornerPlace
    exact ite_eq_right Bool.false_ne_true
  have hct : ∀ a, cornerPlace p a (fun _ => true) = p (finRotate N a) := fun a => by
    unfold cornerPlace
    exact ite_eq_left rfl
  have hβ1 : 1 - betaAfter N α = (1 - α) ^ N / (α ^ N + (1 - α) ^ N) := by
    unfold betaAfter
    have hinv : (α ^ N + (1 - α) ^ N) * (α ^ N + (1 - α) ^ N)⁻¹ = 1 := mul_inv_cancel₀ hZpos.ne'
    linear_combination -hinv
  have hafter : ∀ a, mean Q.P₁ (cornerPlace p a) =
      betaAfter N α • p a + (1 - betaAfter N α) • p (finRotate N a) := by
    intro a
    unfold mean
    rw [Fintype.sum_eq_add (fun _ => false) (fun _ => true) hcfct
      (fun o ho => by simp only [Q.after o, hgo o ho, mul_zero, zero_div, zero_smul]),
      Q.after, Q.after, hZ, hgcf, hgct, mul_one, mul_one, hP₀, productOdds_false, productOdds_true,
      hcf, hct, hβ1]
    rfl
  have hbefore : ∀ a, mean Q.P₀ (cornerPlace p a) = α • p a + (1 - α) • p (finRotate N a) := by
    intro a
    rw [hP₀]
    exact mean_cornerPlace α p a
  have hshift : ∀ a, shift Q (cornerPlace p a) = (betaAfter N α - α) • (p a - p (finRotate N a)) := by
    intro a
    unfold shift
    rw [hafter a, hbefore a]
    module
  have hsumshift : ∑ a, A.E a • shift Q (cornerPlace p a) = 0 := by
    have e : ∀ a, A.E a • shift Q (cornerPlace p a) =
        (-(betaAfter N α - α)) • (A.E a • (p (finRotate N a) - p a)) := by
      intro a
      rw [hshift a]
      module
    rw [Finset.sum_congr rfl (fun a _ => e a), ← Finset.smul_sum, hbal, smul_zero]
  have hcentre : X₁ Q A hN1 (cornerPlace p) = X₀ Q A hN1 (cornerPlace p) := by
    have e0 := balance_X₀ Q A hN1 (cornerPlace p)
    have e2 : ∑ a, A.E a • (mean Q.P₀ (cornerPlace p a) + shift Q (cornerPlace p a) -
        X₀ Q A hN1 (cornerPlace p)) = 0 := by
      have e : ∀ a, A.E a • (mean Q.P₀ (cornerPlace p a) + shift Q (cornerPlace p a) -
          X₀ Q A hN1 (cornerPlace p)) = A.E a • (mean Q.P₀ (cornerPlace p a) - X₀ Q A hN1 (cornerPlace p)) +
            A.E a • shift Q (cornerPlace p a) := fun a => by module
      rw [Finset.sum_congr rfl (fun a _ => e a), Finset.sum_add_distrib, e0, hsumshift, add_zero]
    have e3 : (∑ a, A.E a) • (X₁ Q A hN1 (cornerPlace p) - X₀ Q A hN1 (cornerPlace p)) = 0 :=
      (sum_smul_sub_centre A hN1 (fun a => mean Q.P₀ (cornerPlace p a) + shift Q (cornerPlace p a))
        (X₀ Q A hN1 (cornerPlace p))).symm.trans e2
    exact sub_eq_zero.1 (vec_eq_zero_of_smul (A.total_pos hN1).ne' e3)
  have hmoment : ∀ O, momentM Q A (cornerPlace p) O =
      -(betaAfter N α - α) • ∑ a, A.E a • wedge (p a) (p (finRotate N a)) := by
    intro O
    have key : ∀ a, A.E a • wedge (mean Q.P₀ (cornerPlace p a) - O) (shift Q (cornerPlace p a)) =
        -(betaAfter N α - α) • (A.E a • wedge (p a) (p (finRotate N a)) +
          A.E a • wedge (p (finRotate N a) - p a) O) := by
      intro a
      rw [hshift a, hbefore a]
      funext i j
      simp only [wedge, Pi.add_apply, Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
      ring
    have hz : ∑ a, A.E a • wedge (p (finRotate N a) - p a) O = 0 := by
      rw [wedge_sum_smul_left, hbal, wedge_zero_left]
    unfold momentM
    rw [Finset.sum_congr rfl (fun a _ => key a), ← Finset.smul_sum, Finset.sum_add_distrib, hz, add_zero]
  have hβ : betaAfter N α - α ≠ 0 := by
    intro h
    apply hα2
    have hb : betaAfter N α = α := sub_eq_zero.1 h
    unfold betaAfter at hb
    rw [div_eq_iff hZpos.ne'] at hb
    obtain ⟨n, rfl⟩ : ∃ n, N = n + 1 := ⟨N - 1, by omega⟩
    have h1 : α * (1 - α) * (α ^ n - (1 - α) ^ n) = 0 := by linear_combination hb
    have hα' : 0 < 1 - α := sub_pos.2 hα1
    have h3 : α ^ n - (1 - α) ^ n = 0 :=
      (mul_eq_zero.1 h1).resolve_left (mul_ne_zero hα0.ne' hα'.ne')
    have h4 : α = 1 - α := (pow_left_inj₀ hα0.le hα'.le (by omega)).1 (sub_eq_zero.1 h3)
    linarith
  refine ⟨hcentre, fun O => ⟨hmoment O, ?_⟩⟩
  rw [hmoment O]
  intro h0
  exact hW (vec_eq_zero_of_smul (neg_ne_zero.2 hβ) h0)

/-- N28b: odds as the item has them exist: for N ≥ 3, distinct places and α ∈ (0, 1), the product odds and the
removal of every option with two bodies at one place give odds of N27a (0 < ρ < 1, with
ρ = 1 − α^N − (1 − α)^N). -/
theorem N28b_odds_exist {N : ℕ} (hN : 3 ≤ N) (p : Fin N → κ → ℝ) (hp : Function.Injective p)
    (α : ℝ) (hα0 : 0 < α) (hα1 : α < 1) :
    ∃ Q : OverlapOdds (Fin N → Bool), Q.P₀ = productOdds α ∧ ∀ o, o ∈ Q.R ↔ TwoAtOnePlace p o := by
  classical
  have hN2 : 2 ≤ N := by omega
  obtain ⟨R, hRdef⟩ : ∃ R : Finset (Fin N → Bool), R = Finset.univ.filter (fun o => TwoAtOnePlace p o) :=
    ⟨_, rfl⟩
  have hmem : ∀ o, o ∈ R ↔ TwoAtOnePlace p o := by
    intro o
    rw [hRdef, Finset.mem_filter]
    exact ⟨fun h => h.2, fun h => ⟨Finset.mem_univ o, h⟩⟩
  have hcfct : (fun _ : Fin N => false) ≠ (fun _ : Fin N => true) := by
    intro h
    exact Bool.false_ne_true (congrFun h ⟨0, by omega⟩)
  have hRc : Rᶜ = {(fun _ : Fin N => false), (fun _ : Fin N => true)} := by
    ext o
    rw [Finset.mem_compl, hmem, kept_iff_constant hN2 p hp o, Finset.mem_insert, Finset.mem_singleton]
  have hsum1 : ∑ o : Fin N → Bool, productOdds α o = 1 := by
    have e : ∏ _a : Fin N, ∑ s : Bool, (if s then 1 - α else α) =
        ∑ o : Fin N → Bool, ∏ a, (if o a then 1 - α else α) :=
      Fintype.prod_sum (fun (_ : Fin N) (s : Bool) => if s then 1 - α else α)
    unfold productOdds
    rw [← e]
    simp
  have hkept : ∑ o ∈ Rᶜ, productOdds α o = α ^ N + (1 - α) ^ N := by
    rw [hRc, Finset.sum_pair hcfct, productOdds_false, productOdds_true]
  have hρ : ∑ o ∈ R, productOdds α o = 1 - (α ^ N + (1 - α) ^ N) := by
    have e := Finset.sum_add_sum_compl R (productOdds α)
    rw [hsum1, hkept] at e
    linarith
  have h1 : α ^ N < α := pow_lt_self_of_lt_one₀ hα0 hα1 (by omega)
  have h2 : (1 - α) ^ N < 1 - α := pow_lt_self_of_lt_one₀ (sub_pos.2 hα1) (by linarith) (by omega)
  have h3 : 0 < α ^ N + (1 - α) ^ N := add_pos (pow_pos hα0 N) (pow_pos (sub_pos.2 hα1) N)
  let Q : OverlapOdds (Fin N → Bool) :=
    { P₀ := productOdds α
      R := R
      g := fun o => if o ∈ R then 0 else 1
      P₁ := fun o => productOdds α o * (if o ∈ R then 0 else 1) /
        ∑ b : Fin N → Bool, productOdds α b * (if b ∈ R then 0 else 1)
      sum_one := hsum1
      g_removed := fun o ho => ite_eq_left ho
      g_kept := fun o ho => ite_eq_right ho
      after := fun _ => rfl
      share_pos := by
        rw [hρ]
        linarith
      share_lt_one := by
        rw [hρ]
        linarith }
  exact ⟨Q, rfl, hmem⟩

/-- N28b, its "Members" sentence: the corners written p_a = c₀ + x_a e₁ + y_a e₂, with e₁, e₂ two vectors of a plane
and x_a, y_a the corners' coordinates in it. -/
def polygonPlace {N : ℕ} (c₀ e₁ e₂ : κ → ℝ) (xc yc : Fin N → ℝ) (a : Fin N) : κ → ℝ :=
  c₀ + xc a • e₁ + yc a • e₂

/-- N28b, its "Members" sentence: the corners of a convex polygon, numbered in order round it, in the coordinates
x, y. Written here as: every corner b other than a and a + 1 lies strictly on one side of the line through the
corners a and a + 1, the same side for every a (either order round the polygon). The orientation of b against the
edge from a to a + 1 is (x_{a+1} − x_a)(y_b − y_a) − (y_{a+1} − y_a)(x_b − x_a). -/
def ConvexInOrder {N : ℕ} (xc yc : Fin N → ℝ) : Prop :=
  (∀ a b, b ≠ a → b ≠ finRotate N a →
      0 < (xc (finRotate N a) - xc a) * (yc b - yc a) - (yc (finRotate N a) - yc a) * (xc b - xc a)) ∨
    (∀ a b, b ≠ a → b ≠ finRotate N a →
      (xc (finRotate N a) - xc a) * (yc b - yc a) - (yc (finRotate N a) - yc a) * (xc b - xc a) < 0)

/-- N28b, its "Members" sentence: the shoelace sum Σ_a (x_a y_{a+1} − x_{a+1} y_a), which is 2A in the document's
words (A = ½ Σ_a (x_a y_{a+1} − x_{a+1} y_a)). -/
def shoelace {N : ℕ} (xc yc : Fin N → ℝ) : ℝ := ∑ a, (xc a * yc (finRotate N a) - xc (finRotate N a) * yc a)

/-- N28b, its "Members" sentence: the corners of a convex polygon numbered in order are at distinct places. -/
theorem convex_corners_distinct {N : ℕ} (hN : 3 ≤ N) (xc yc : Fin N → ℝ) (h : ConvexInOrder xc yc)
    (a b : Fin N) (hx : xc a = xc b) (hy : yc a = yc b) : a = b := by
  by_contra hab
  by_cases hb : b = finRotate N a
  · have h1 : a ≠ b := hab
    have h2 : a ≠ finRotate N b := by
      rw [hb]
      exact (rotate_twice_ne_self hN a).symm
    rcases h with hpos | hneg
    · have e := hpos b a h1 h2
      rw [hx, hy] at e
      simp at e
    · have e := hneg b a h1 h2
      rw [hx, hy] at e
      simp at e
  · rcases h with hpos | hneg
    · have e := hpos a b (Ne.symm hab) hb
      rw [hx, hy] at e
      simp at e
    · have e := hneg a b (Ne.symm hab) hb
      rw [hx, hy] at e
      simp at e

/-- N28b, its "Members" sentence: for corners of a convex polygon numbered in order round it (N ≥ 3), the shoelace
sum is not 0. -/
theorem shoelace_ne_zero {N : ℕ} (hN : 3 ≤ N) (xc yc : Fin N → ℝ) (h : ConvexInOrder xc yc) :
    shoelace xc yc ≠ 0 := by
  have a₀ : Fin N := ⟨0, by omega⟩
  obtain ⟨a₁, h1, h2⟩ : ∃ a₁, a₀ ≠ a₁ ∧ a₀ ≠ finRotate N a₁ := by
    have hcard : ({a₀, (finRotate N).symm a₀} : Finset (Fin N)).card <
        (Finset.univ : Finset (Fin N)).card := by
      rw [Finset.card_univ, Fintype.card_fin]
      exact lt_of_le_of_lt Finset.card_le_two (by omega)
    obtain ⟨a₁, -, ha₁⟩ := Finset.exists_mem_notMem_of_card_lt_card hcard
    rw [Finset.mem_insert, Finset.mem_singleton, not_or] at ha₁
    refine ⟨a₁, fun e => ha₁.1 e.symm, fun e => ha₁.2 ?_⟩
    rw [e, Equiv.symm_apply_apply]
  have htri : shoelace xc yc = ∑ a, ((xc a - xc a₀) * (yc (finRotate N a) - yc a₀) -
      (xc (finRotate N a) - xc a₀) * (yc a - yc a₀)) := by
    have hx : ∑ a, xc (finRotate N a) = ∑ a, xc a := Equiv.sum_comp (finRotate N) xc
    have hy : ∑ a, yc (finRotate N a) = ∑ a, yc a := Equiv.sum_comp (finRotate N) yc
    have e : ∑ a, ((xc a - xc a₀) * (yc (finRotate N a) - yc a₀) -
        (xc (finRotate N a) - xc a₀) * (yc a - yc a₀)) =
        ∑ a, (xc a * yc (finRotate N a) - xc (finRotate N a) * yc a) +
          yc a₀ * (∑ a, xc (finRotate N a) - ∑ a, xc a) +
          xc a₀ * (∑ a, yc a - ∑ a, yc (finRotate N a)) := by
      simp only [mul_sub, Finset.mul_sum, ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
      exact Finset.sum_congr rfl (fun a _ => by ring)
    rw [e, hx, hy, sub_self, sub_self, mul_zero, mul_zero, add_zero, add_zero]
    rfl
  have hterm : ∀ a, (xc a - xc a₀) * (yc (finRotate N a) - yc a₀) -
      (xc (finRotate N a) - xc a₀) * (yc a - yc a₀) =
      (xc (finRotate N a) - xc a) * (yc a₀ - yc a) - (yc (finRotate N a) - yc a) * (xc a₀ - xc a) :=
    fun a => by ring
  have hzero : ∀ a, (a₀ = a ∨ a₀ = finRotate N a) →
      (xc a - xc a₀) * (yc (finRotate N a) - yc a₀) - (xc (finRotate N a) - xc a₀) * (yc a - yc a₀) = 0 := by
    rintro a (e | e)
    · rw [← e]
      ring
    · rw [e]
      ring
  rw [htri]
  rcases h with hpos | hneg
  · apply ne_of_gt
    apply Finset.sum_pos'
    · intro a _
      by_cases hc : a₀ = a ∨ a₀ = finRotate N a
      · exact le_of_eq (hzero a hc).symm
      · rw [not_or] at hc
        rw [hterm a]
        exact (hpos a a₀ hc.1 hc.2).le
    · exact ⟨a₁, Finset.mem_univ _, by rw [hterm a₁]; exact hpos a₁ a₀ h1 h2⟩
  · apply ne_of_lt
    have hneg' : 0 < ∑ a, -((xc a - xc a₀) * (yc (finRotate N a) - yc a₀) -
        (xc (finRotate N a) - xc a₀) * (yc a - yc a₀)) := by
      apply Finset.sum_pos'
      · intro a _
        by_cases hc : a₀ = a ∨ a₀ = finRotate N a
        · exact le_of_eq (by rw [hzero a hc, neg_zero])
        · rw [not_or] at hc
          rw [hterm a]
          linarith [hneg a a₀ hc.1 hc.2]
      · exact ⟨a₁, Finset.mem_univ _, by rw [hterm a₁]; linarith [hneg a₁ a₀ h1 h2]⟩
    rw [Finset.sum_neg_distrib] at hneg'
    linarith

/-- N28b, its "Members" sentence (version 0.3). Equal amounts and the corners of a convex polygon in a plane,
numbered in order round it: with linearly independent vectors e₁, e₂ and the corners p_a = c₀ + x_a e₁ + y_a e₂,
the corners are distinct places, the balance Σ_a 𝓔_a (p_{a+1} − p_a) = 0 holds, Σ_a p_a ∧ p_{a+1} =
(Σ_a (x_a y_{a+1} − x_{a+1} y_a)) (e₁ ∧ e₂) = 2A (e₁ ∧ e₂), e₁ ∧ e₂ ≠ 0, the shoelace sum 2A is not 0, and
Σ_a 𝓔_a p_a ∧ p_{a+1} ≠ 0: such corners and amounts meet the hypotheses of N28b. For every N ≥ 3. -/
theorem N28b_members {N : ℕ} (hN : 3 ≤ N) (c₀ e₁ e₂ : κ → ℝ) (he : LinearIndependent ℝ ![e₁, e₂])
    (xc yc : Fin N → ℝ) (hconv : ConvexInOrder xc yc) (A : Amounts N) (hEq : ∀ a b, A.E a = A.E b) :
    Function.Injective (polygonPlace c₀ e₁ e₂ xc yc) ∧
      ∑ a, A.E a • (polygonPlace c₀ e₁ e₂ xc yc (finRotate N a) - polygonPlace c₀ e₁ e₂ xc yc a) = 0 ∧
      ∑ a, wedge (polygonPlace c₀ e₁ e₂ xc yc a) (polygonPlace c₀ e₁ e₂ xc yc (finRotate N a)) =
        shoelace xc yc • wedge e₁ e₂ ∧
      wedge e₁ e₂ ≠ 0 ∧ shoelace xc yc ≠ 0 ∧
      ∑ a, A.E a • wedge (polygonPlace c₀ e₁ e₂ xc yc a) (polygonPlace c₀ e₁ e₂ xc yc (finRotate N a)) ≠ 0 := by
  have a₀ : Fin N := ⟨0, by omega⟩
  have hinj : Function.Injective (polygonPlace c₀ e₁ e₂ xc yc) := by
    intro a b hab
    have h0 : (xc a - xc b) • e₁ + (yc a - yc b) • e₂ = 0 := by
      have e : c₀ + xc a • e₁ + yc a • e₂ = c₀ + xc b • e₁ + yc b • e₂ := hab
      linear_combination (norm := module) e
    obtain ⟨h1, h2⟩ := LinearIndependent.pair_iff.1 he _ _ h0
    exact convex_corners_distinct hN xc yc hconv a b (sub_eq_zero.1 h1) (sub_eq_zero.1 h2)
  have hbal : ∑ a, A.E a • (polygonPlace c₀ e₁ e₂ xc yc (finRotate N a) - polygonPlace c₀ e₁ e₂ xc yc a) = 0 := by
    rw [Finset.sum_congr rfl (fun a _ => show A.E a • (polygonPlace c₀ e₁ e₂ xc yc (finRotate N a) -
        polygonPlace c₀ e₁ e₂ xc yc a) = A.E a₀ • (polygonPlace c₀ e₁ e₂ xc yc (finRotate N a) -
        polygonPlace c₀ e₁ e₂ xc yc a) by rw [hEq a a₀]),
      ← Finset.smul_sum, Finset.sum_sub_distrib, Equiv.sum_comp (finRotate N) (polygonPlace c₀ e₁ e₂ xc yc),
      sub_self, smul_zero]
  have hsum : ∑ a, wedge (polygonPlace c₀ e₁ e₂ xc yc a) (polygonPlace c₀ e₁ e₂ xc yc (finRotate N a)) =
      shoelace xc yc • wedge e₁ e₂ := by
    have hx : ∑ a, (xc (finRotate N a) - xc a) = 0 := by
      rw [Finset.sum_sub_distrib, Equiv.sum_comp (finRotate N) xc, sub_self]
    have hy : ∑ a, (yc (finRotate N a) - yc a) = 0 := by
      rw [Finset.sum_sub_distrib, Equiv.sum_comp (finRotate N) yc, sub_self]
    funext i j
    simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, wedge, polygonPlace, Pi.add_apply, shoelace]
    rw [show (∑ a, (xc a * yc (finRotate N a) - xc (finRotate N a) * yc a)) * (e₁ i * e₂ j - e₁ j * e₂ i) =
        (∑ a, (xc a * yc (finRotate N a) - xc (finRotate N a) * yc a)) * (e₁ i * e₂ j - e₁ j * e₂ i) +
          (c₀ i * e₁ j - c₀ j * e₁ i) * ∑ a, (xc (finRotate N a) - xc a) +
          (c₀ i * e₂ j - c₀ j * e₂ i) * ∑ a, (yc (finRotate N a) - yc a) by rw [hx, hy]; ring]
    rw [Finset.sum_mul, Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl (fun a _ => by ring)
  have hw : wedge e₁ e₂ ≠ 0 := fun h => (wedge_eq_zero_iff_not_independent e₁ e₂).1 h he
  have hs : shoelace xc yc ≠ 0 := shoelace_ne_zero hN xc yc hconv
  refine ⟨hinj, hbal, hsum, hw, hs, ?_⟩
  rw [Finset.sum_congr rfl (fun a _ => show A.E a • wedge (polygonPlace c₀ e₁ e₂ xc yc a)
      (polygonPlace c₀ e₁ e₂ xc yc (finRotate N a)) = A.E a₀ • wedge (polygonPlace c₀ e₁ e₂ xc yc a)
      (polygonPlace c₀ e₁ e₂ xc yc (finRotate N a)) by rw [hEq a a₀]), ← Finset.smul_sum, hsum, smul_smul]
  intro h
  exact hw (vec_eq_zero_of_smul (mul_ne_zero (A.pos a₀).ne' hs) h)

end Constructions

/-! ## The author's own sentences (S31 to S48): N34b, N35a, N36a, N37b, N40b, N48a -/

section AuthorsSentences

/-- N34b (MATHEMATICS, on file; both directions, version 0.3). At the collapse the keeping on every roll and the dice
premises (SharesSumOne, WholeShares and the dice clause, written in `Roll`) are independent: (i) keeping does not
follow (N30g): for every input b with b_j ≠ 0 and b_k ≠ 0 at two passing faces j ≠ k and every reading q with
q_j ≠ q_k, some roll from b changes wtotal(q, ·); (ii) keeping is not excluded (N30f): an input b with
SharesSumOne(b) and WholeShares(b) whose occupied face passes is a roll from itself, and every roll from it keeps
wtotal(q, ·) for every q; (iii) with item 5's premise and RollsOccurAt(b), every roll from b keeps every total in
Conserved (N30e). -/
theorem N34b {n : ℕ} (pass : Set (Fin n)) :
    (∀ (b : Fin n → ℂ) (j k : Fin n), j ≠ k → j ∈ pass → k ∈ pass → b j ≠ 0 → b k ≠ 0 →
        ∀ q : Fin n → ℝ, q j ≠ q k → ∃ c, Roll pass b c ∧ wtotal q c ≠ wtotal q b) ∧
      (∀ b : Fin n → ℂ, SharesSumOne b → WholeShares b → (∀ j, b j ≠ 0 → j ∈ pass) →
        Roll pass b b ∧ ∀ (q : Fin n → ℝ) (c : Fin n → ℂ), Roll pass b c → wtotal q c = wtotal q b) ∧
      (∀ (Occurs : (Fin n → ℂ) → (Fin n → ℂ) → Prop) (Conserved : Set (Fin n → ℝ))
          (qCharge qBaryon : Fin n → ℝ), ItemFivePremise Occurs Conserved qCharge qBaryon →
        ∀ b, RollsOccurAt pass Occurs b → ∀ q ∈ Conserved, ∀ c, Roll pass b c → wtotal q c = wtotal q b) :=
  ⟨fun b j k hjk hj hk hbj hbk => (N30g pass b j k hjk hj hk hbj hbk).1,
    fun b hs hw hp => ⟨⟨hs, hw, fun j hj => ⟨hp j hj, hj⟩⟩, N30f pass b hs hw⟩,
    fun Occurs Conserved _ _ h b hocc q hq => (N30e pass Occurs Conserved h.keeps b hocc q hq).2.1⟩

/-- N35a (MATHEMATICS): N30e (ii). From item 5's premise and RollsOccurAt(b), every roll from b keeps every total
in Conserved. -/
theorem N35a {n : ℕ} (pass : Set (Fin n)) (Occurs : (Fin n → ℂ) → (Fin n → ℂ) → Prop)
    (Conserved : Set (Fin n → ℝ)) (qCharge qBaryon : Fin n → ℝ)
    (h : ItemFivePremise Occurs Conserved qCharge qBaryon) (b : Fin n → ℂ) (hocc : RollsOccurAt pass Occurs b) :
    ∀ q ∈ Conserved, ∀ c, Roll pass b c → wtotal q c = wtotal q b :=
  fun q hq => (N30e pass Occurs Conserved h.keeps b hocc q hq).2.1

/-- N36a (MATHEMATICS): N30e, from item 5's premise: for every reading in Conserved (the readings of charge and of
the signed baryon number among them), (i), (ii) and (iii) of N30e. -/
theorem N36a {n : ℕ} (pass : Set (Fin n)) (Occurs : (Fin n → ℂ) → (Fin n → ℂ) → Prop)
    (Conserved : Set (Fin n → ℝ)) (qCharge qBaryon : Fin n → ℝ)
    (h : ItemFivePremise Occurs Conserved qCharge qBaryon) (b : Fin n → ℂ) (hocc : RollsOccurAt pass Occurs b) :
    ∀ q ∈ Conserved, FaceCondition pass q b ∧ (∀ c, Roll pass b c → wtotal q c = wtotal q b) ∧
      (∀ j ∈ pass, ∀ k ∈ pass, b j ≠ 0 → b k ≠ 0 → q j = q k) :=
  fun q hq => N30e pass Occurs Conserved h.keeps b hocc q hq

/-- N37b (MATHEMATICS): N30g. Shares that add to one, whole outcomes and the dice clause do not give keeping on
every roll from an input on two occupied passing faces. -/
theorem N37b {n : ℕ} (pass : Set (Fin n)) (b : Fin n → ℂ) (j k : Fin n) (hjk : j ≠ k) (hj : j ∈ pass)
    (hk : k ∈ pass) (hbj : b j ≠ 0) (hbk : b k ≠ 0) :
    ∀ q : Fin n → ℝ, q j ≠ q k → ∃ c, Roll pass b c ∧ wtotal q c ≠ wtotal q b :=
  (N30g pass b j k hjk hj hk hbj hbk).1

/-- N40b (MATHEMATICS): N12a (iii). The total is the same for every assignment of the entries to pieces. -/
theorem N40b {ι κ : Type*} [DecidableEq κ] (C : ℝ) (hC : C ≠ 0) (s : Finset ι) (E : ι → ℝ) (t : Finset κ)
    (assign : ι → κ) (hassign : ∀ e ∈ s, assign e ∈ t) :
    ∑ j ∈ t, pieceAmount C hC s E (fun e j => if assign e = j then 1 else 0) j = amount C hC s E :=
  N12a_iii C hC s E t assign hassign

/-- N48a (MATHEMATICS), the restrictions by the number of bodies: with amounts 𝓔_a > 0, Σ_a 𝓔_a > 0 exactly when
N ≥ 1, so the centres of N27a (which ask Σ_a 𝓔_a > 0) are defined exactly for N ≥ 1, and the statements on centres
(N27c to N28c) are for N ≥ 1. -/
theorem N48a_centres_defined {N : ℕ} (A : Amounts N) : 0 < ∑ a, A.E a ↔ 1 ≤ N := by
  constructor
  · intro h
    by_contra hN
    have h0 : N = 0 := by omega
    subst h0
    rw [Fin.sum_univ_zero] at h
    exact lt_irrefl 0 h
  · intro hN
    exact A.total_pos hN

/-- N48a: for N = 0, M(O) = 0 for every O (an empty sum). -/
theorem N48a_moment_no_bodies {Ω κ : Type*} [Fintype Ω] (Q : OverlapOdds Ω) (A : Amounts 0)
    (x : Fin 0 → Ω → κ → ℝ) (O : κ → ℝ) : momentM Q A x O = 0 :=
  Fin.sum_univ_zero _

/-- N48a: N28b's balance Σ_a 𝓔_a (p_{a+1} − p_a) = 0 says that in the two kept options the places of the bodies
times their amounts have one sum, Σ_a 𝓔_a p_{a+1} = Σ_a 𝓔_a p_a. -/
theorem N48a_balance {κ : Type*} {N : ℕ} (A : Amounts N) (p : Fin N → κ → ℝ) :
    ∑ a, A.E a • (p (finRotate N a) - p a) = 0 ↔ ∑ a, A.E a • p (finRotate N a) = ∑ a, A.E a • p a := by
  have e : ∑ a, A.E a • (p (finRotate N a) - p a) = ∑ a, A.E a • p (finRotate N a) - ∑ a, A.E a • p a := by
    rw [← Finset.sum_sub_distrib]
    exact Finset.sum_congr rfl (fun a _ => smul_sub _ _ _)
  rw [e, sub_eq_zero]

end AuthorsSentences

end

end Premise.Conservation
