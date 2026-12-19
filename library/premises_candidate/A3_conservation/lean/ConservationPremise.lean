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
* The note beside item 4 (S22 to S28) and the items under the author's own sentences (S31 to S48): a later brief.
* Nothing of general relativity, and nothing that selects or computes which outcome of a collapse occurs: in item 5
  the relation Occurs and the outcomes are arguments.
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

end

end Premise.Conservation
