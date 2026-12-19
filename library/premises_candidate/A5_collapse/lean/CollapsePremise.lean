import Mathlib
import AllPossiblePaths

/-!
# The Collapse (axiom A5), its four clauses: the definitions in Lean

Written by a Claude helper for the lead, 18 December 2026, on `premise_collapse/BRIEF_collapse_lean.md`. This file
writes in Lean the objects of section 0 and the items under the sentences S1 to S4 (N1a to N3c) of
`premise_collapse/COLLAPSE_MATH_UNDER_EACH_SENTENCE_v0.4.md`; its items under S1 to S4 are word for word those of
versions 0.2 and 0.3 (compared by program by the lead, who set this version number). Each definition and each theorem carries the number of the item it writes. The mathematics is what
carries; every docstring is narrative only.

Nothing is taken as given in this file. A model premise of the document (N1b, N2d, N3b) is a predicate or a
structure, and it enters a theorem only as a hypothesis. A statement of the document that is not proved here is
written as `def Statement_<item> : Prop`: it names the proposition and claims nothing.

How the collapse works is out of scope by the author's word (msg_955): the items N4a to N4d are out of scope by the
author's word, and nothing in this file stands for them. No definition, function or theorem of this file selects,
constructs or computes which label is drawn, or gives values to the maps component_i: the drawn label and the maps
are arguments.

## Objects of the mathematics library used, and why they are the document's objects

* The options O (section 0): a type `O` with `[Fintype O]`, a type with finitely many members. The empty type is
  one of them, so every theorem below holds also for the empty set of options.
* The test passes : O → {true, false}: a map `O → Bool`; `Bool` has exactly the two members `true` and `false`.
* The complex space of finite dimension with ‖x‖² = Σ_i |x_i|²: `EuclideanSpace ℂ ι` for a type `ι` with
  `[Fintype ι]`: the maps ι → ℂ with the norm √(Σ_i ‖x_i‖²) (theorem `normSq_eq`), where ‖x_i‖ is the modulus
  |x_i| of the complex number x_i. Every finite dimension is one `ι`, the dimension zero included (`ι` empty).
* B_o, Q_pass and Choice (section 0): `B`, `Qpass`, and `Choice`, a subset `Set O`. The number of members |Choice|
  of a finite set is `Set.ncard`.
* The odds (N1a): `odds` takes, besides the label o, a proof that Q_pass > 0. So the odds are defined exactly when
  Q_pass > 0, as in the document; where Q_pass = 0 there is no such proof and there are no odds (N1c (iii)).
* The frames F, the blocks I and the value sets W_i (section 0): any types `F` and `I` and a family
  `W : I → Type`. Section 0 calls F nonempty; no item under S1 to S4 uses that, so F is any type here, the empty
  type included. A configuration on all frames is a member of `Config F I W`: for each block i a map F → W_i.
* The event (section 0, N3a): the structure `CollapseEvent`, with a real number `T`, a label `label` and the maps
  `component i : ℝ → O → (F → W i) → (F → W i)`; `CollapseEvent.after` is after_{T,o}. A map
  ℝ × O × (F → W_i) → (F → W_i) is written in its curried form, which is the same map.
* The step (section 0): ℝ³ is replaced by a real normed space `V` of finite dimension (`[NormedAddCommGroup V]`,
  `[NormedSpace ℝ V]`, `[FiniteDimensional ℝ V]`). ℝ³ with any norm is one such V, and so is every number of place
  coordinates. A step is a member of `V × ℝ`; d_c is `dc c`, written out as ‖x‖ + c|t|. The norm that the library
  gives `V × ℝ` (the larger of ‖x‖ and |t|) is used only inside the proof of N2f, to say that a set is bounded.
  A pairing is a map `V × ℝ → ℂ` (`Pairing V`); |A(s)| is the complex modulus ‖A s‖; Pass(A, η) is `Pass A η`.
* The infimum (N2e): `sInf` of the set of the values of d_c on Pass_k, a set of real numbers.
* The packet (section 0): the structure `Packet`, with shares `r j ≥ 0` that add to 1, wave vectors `k j` and
  frequencies `ω j`, for any finite set `J` of modes. The product k_j·x needs a dot product, which a normed space V
  does not carry. So the wave vector k_j is written as the map x ↦ k_j·x, a continuous linear map `V →L[ℝ] ℝ`. On ℝ³
  with the dot product, and on every finite-dimensional real inner product space, these are the same objects: for
  each continuous linear map φ there is exactly one vector k with φ(x) = ⟪k, x⟫ for every x (theorem
  `wave_map_dot`). So the packets of the document are the packets written here, and the packet is written for
  every norm on V.
* A probability on O (N2b): a map `O → ℝ` with values ≥ 0 that add to 1 (`IsProb`). The set K is a `Finset O`.
* Premise 2's objects (N1e, N1f) are imported from `AllPossiblePaths` (premise 2's Lean file, accepted, sha256
  1b9888cc4281ef5b8a2084b04f0b6091b498b3c74c6c759f9b344d83878c43e4) and are not written again: a collapse is a point
  (`Premise.AllPossiblePaths.Collapse`), and the wave from it after n steps is `Premise.AllPossiblePaths.waveFrom`.

## What is proved, what is only stated, and what is a premise

Proved: N1c (i), (ii), (iii); N1d; N2a; N2b (i), (ii), (iii); N2e; N2f, and the remark under it that the pairing of a
finite packet is continuous with A(0, 0) = 1 (`N2f_packet`); N2g; N3c (i), (ii). Also proved, for the objects: the
norm of section 0 (`normSq_eq`), the wave vectors as maps (`wave_map_dot`), and what N3b says of the configuration
after the event (`N3b_after`).

Definitions: the objects of section 0; N1a (`odds`); N2c (`step`, `Pass`, `dc`; a sequence `cfg : ℕ → V × ℝ` with
pairings `A : ℕ → Pairing V`, and Pass_k = `Pass (A k) η`); N3a is the type of `CollapseEvent.component`.

Model premises, as predicates or structures, never as given: N1b (`Occurrence`, with the drawn label as an
argument), N2d (`SuccOpt` and `Nearest`, two predicates on a sequence), N3b (`OneTimeOneLabel`).

Stated only: N1f, as `Statement_N1f`. Premise 2's Lean file holds definitions and three statements and proves
nothing; N1f is its item M8a, so its proof belongs with premise 2's file, as the brief asks.

## Where a statement here differs in its wording from the document

* N1d: the document's h is a map [0, 1] → ℝ. Here h is a map ℝ → ℝ whose hypotheses and conclusion speak only of
  points of [0, 1]; its values elsewhere are not used, so the statement is the document's. It uses no set of
  options.
* N2e and N2g are stated for every real c and η and for every normed group V: their proofs use neither c > 0, nor
  0 ≤ η < 1, nor that V is a real space of finite dimension. The remark under N2f (`N2f_packet`) is stated for
  every real normed space V: its proof does not use the finite dimension. N3c (i) and (ii) are stated for a type ι
  of any size: they use the vectors b_o only through Choice. These are conditions of section 0's setting that the
  items do not state; each statement holds in that setting.
* The hypothesis 0 ≤ η of N2f, the hypothesis that P is a probability in N2b (ii), the hypothesis that F is finite
  in N3c (i), and the hypothesis that Choice is finite (O finite) in N3c (ii) are kept as the items state them;
  the proofs do not use them.
* N2g: in the proof, one passing step at each k is chosen by the library's ordinary means, the tactic `choose`
  (which rests on the choice principle `Classical.choice` of Lean's logic): at each k a member of the nonempty set
  Pass_k, and at the given k₀ the given step. It chooses steps, never a drawn label.

## What is not written here, and why

* N1e: premise 2's object, imported (see above).
* N1g, N1h, N2h, N2i, N2j, N3d, N3e: NOT STATED ON FILE or NOT FIXED in the document; there is no mathematics to
  write.
* N4a to N4d (S4): out of scope by the author's word; nothing here stands for them.
* The document's toy calculations (the two-mode packet under N2g, the dice) are not written.
* The other objects of section 0 (E, G, G/H, Φ, the second form of the odds, the domain) and the items under S5 to
  S26: a later brief.
-/

namespace Premise.Collapse

noncomputable section

universe u v

/-! ## Section 0: the options, and the items N1a to N1c, N2a, N2b -/

section Options

variable {O : Type*} {ι : Type*} [Fintype O] [Fintype ι]

/-- Section 0. The norm of the space of the vectors b_o: ‖x‖² = Σ_i |x_i|², where ‖x_i‖ is the modulus of the
complex number x_i. -/
theorem normSq_eq (x : EuclideanSpace ℂ ι) : ‖x‖ ^ 2 = ∑ i, ‖x i‖ ^ 2 :=
  EuclideanSpace.norm_sq_eq x

variable (passes : O → Bool) (b : O → EuclideanSpace ℂ ι)

/-- Section 0. B_o = b_o if passes(o), and B_o = 0 otherwise. -/
def B (o : O) : EuclideanSpace ℂ ι := if passes o = true then b o else 0

/-- Section 0. Q_pass = Σ_{o ∈ O} ‖B_o‖². -/
def Qpass : ℝ := ∑ o, ‖B passes b o‖ ^ 2

/-- Section 0. Choice = {o ∈ O : passes(o) and b_o ≠ 0}. -/
def Choice : Set O := {o | passes o = true ∧ b o ≠ 0}

/-- N1a (DEFINITION, the odds of the first form). When Q_pass > 0, odds(o) = ‖B_o‖²/Q_pass for o ∈ O. The odds
take a proof that Q_pass > 0 as an argument: they are defined exactly when Q_pass > 0. -/
def odds (_hQ : 0 < Qpass passes b) (o : O) : ℝ := ‖B passes b o‖ ^ 2 / Qpass passes b

/-- N1b (MODEL PREMISE, occurrence). At a collapse the set Choice is not empty, and the drawn label lies in
Choice. The drawn label is the argument `drawn`, given as data: one argument, so exactly one label. Which label it
is lies out of scope by the author's word (N4a); nothing in this file selects it. That the same drawn label serves
every block and every frame is N3b (`OneTimeOneLabel`) with o = drawn. -/
structure Occurrence (drawn : O) : Prop where
  /-- Choice is not empty. -/
  nonempty : (Choice passes b).Nonempty
  /-- The drawn label lies in Choice. -/
  drawn_mem : drawn ∈ Choice passes b

omit [Fintype O] [Fintype ι] in
/-- Section 0: B_o = b_o for a passing label. -/
theorem B_of_pass {o : O} (h : passes o = true) : B passes b o = b o := ite_eq_left h

omit [Fintype O] [Fintype ι] in
/-- Section 0: B_o = 0 for a label that does not pass. -/
theorem B_of_not_pass {o : O} (h : ¬ passes o = true) : B passes b o = 0 := ite_eq_right h

omit [Fintype O] in
/-- Section 0, the step of N1c's proof: ‖B_o‖² > 0 exactly when passes(o) and b_o ≠ 0, that is, when o ∈ Choice. -/
theorem normSq_B_pos_iff (o : O) : 0 < ‖B passes b o‖ ^ 2 ↔ o ∈ Choice passes b := by
  show 0 < ‖B passes b o‖ ^ 2 ↔ (passes o = true ∧ b o ≠ 0)
  by_cases hp : passes o = true
  · rw [B_of_pass passes b hp]
    constructor
    · intro h
      refine ⟨hp, fun hb => ?_⟩
      rw [hb, norm_zero] at h
      simp at h
    · rintro ⟨_, hb⟩
      exact pow_pos (norm_pos_iff.2 hb) 2
  · rw [B_of_not_pass passes b hp, norm_zero]
    constructor
    · intro h
      simp at h
    · rintro ⟨h, _⟩
      exact absurd h hp

/-- N1c (i) (MATHEMATICS). Let O be finite. Q_pass > 0 exactly when Choice is not empty. -/
theorem N1c_i : 0 < Qpass passes b ↔ (Choice passes b).Nonempty := by
  have hnn : ∀ o ∈ (Finset.univ : Finset O), 0 ≤ ‖B passes b o‖ ^ 2 := fun o _ => sq_nonneg _
  unfold Qpass
  rw [Finset.sum_pos_iff_of_nonneg hnn]
  constructor
  · rintro ⟨o, _, ho⟩
    exact ⟨o, (normSq_B_pos_iff passes b o).1 ho⟩
  · rintro ⟨o, ho⟩
    exact ⟨o, Finset.mem_univ o, (normSq_B_pos_iff passes b o).2 ho⟩

/-- N1c (ii) (MATHEMATICS). Let O be finite. If Q_pass > 0, then 0 ≤ odds(o) ≤ 1 for every o,
Σ_{o ∈ O} odds(o) = 1, and odds(o) > 0 exactly when o ∈ Choice. -/
theorem N1c_ii (hQ : 0 < Qpass passes b) :
    (∀ o, 0 ≤ odds passes b hQ o ∧ odds passes b hQ o ≤ 1) ∧
      ∑ o, odds passes b hQ o = 1 ∧
      ∀ o, (0 < odds passes b hQ o ↔ o ∈ Choice passes b) := by
  refine ⟨fun o => ⟨?_, ?_⟩, ?_, fun o => ?_⟩
  · show 0 ≤ ‖B passes b o‖ ^ 2 / Qpass passes b
    exact div_nonneg (by positivity) hQ.le
  · show ‖B passes b o‖ ^ 2 / Qpass passes b ≤ 1
    rw [div_le_one₀ hQ]
    exact Finset.single_le_sum (f := fun o => ‖B passes b o‖ ^ 2) (fun o _ => sq_nonneg _)
      (Finset.mem_univ o)
  · show ∑ o, ‖B passes b o‖ ^ 2 / Qpass passes b = 1
    rw [← Finset.sum_div]
    exact div_self hQ.ne'
  · show 0 < ‖B passes b o‖ ^ 2 / Qpass passes b ↔ o ∈ Choice passes b
    rw [div_pos_iff_of_pos_right hQ]
    exact normSq_B_pos_iff passes b o

/-- N1c (iii) (MATHEMATICS). Let O be finite. If O is empty, or no label passes, or b_o = 0 at every passing
label, then Q_pass = 0 and no odds are defined: `odds` asks for a proof of 0 < Q_pass, and there is none. -/
theorem N1c_iii (h : IsEmpty O ∨ (∀ o, passes o = false) ∨ (∀ o, passes o = true → b o = 0)) :
    Qpass passes b = 0 ∧ ¬ (0 < Qpass passes b) := by
  have hB : ∀ o, B passes b o = 0 := by
    intro o
    rcases h with hO | hO | hO
    · exact (hO.false o).elim
    · exact B_of_not_pass passes b (by simp [hO o])
    · by_cases hp : passes o = true
      · rw [B_of_pass passes b hp]
        exact hO o hp
      · exact B_of_not_pass passes b hp
  have hQ : Qpass passes b = 0 := by
    unfold Qpass
    simp [hB]
  exact ⟨hQ, by rw [hQ]; exact lt_irrefl 0⟩

omit [Fintype O] [Fintype ι] in
/-- N2a (MATHEMATICS), its remark (v0.2): B_o = 0 for every label that does not pass; this needs no Q_pass > 0. -/
theorem N2a_B (o : O) (ho : passes o = false) : B passes b o = 0 :=
  B_of_not_pass passes b (by simp [ho])

/-- N2a (MATHEMATICS, labels that do not pass have odds 0). Let Q_pass > 0. If passes(o) is false,
odds(o) = 0. -/
theorem N2a (hQ : 0 < Qpass passes b) (o : O) (ho : passes o = false) : odds passes b hQ o = 0 := by
  show ‖B passes b o‖ ^ 2 / Qpass passes b = 0
  rw [N2a_B passes b o ho, norm_zero]
  simp

/-- N2b. A probability on O: P_o ≥ 0 for every o, and Σ_o P_o = 1. -/
def IsProb (P : O → ℝ) : Prop := (∀ o, 0 ≤ P o) ∧ ∑ o, P o = 1

/-- N2b. Q_o = P_o/s for o ∈ K and Q_o = 0 otherwise, with s = Σ_{o ∈ K} P_o. -/
def renorm [DecidableEq O] (P : O → ℝ) (K : Finset O) (o : O) : ℝ :=
  if o ∈ K then P o / ∑ j ∈ K, P j else 0

/-- N2b (iii). P_o = ‖b_o‖²/Σ_{o'} ‖b_{o'}‖². -/
def share (o : O) : ℝ := ‖b o‖ ^ 2 / ∑ o', ‖b o'‖ ^ 2

/-- N2b (iii). K, the passing labels. -/
def passing : Finset O := Finset.univ.filter (fun o => passes o = true)

/-- N2b (i) (MATHEMATICS). Let P be a probability on a finite set O, K ⊆ O with s = Σ_{o ∈ K} P_o > 0. Then Q is
a probability on O and is 0 outside K. -/
theorem N2b_i [DecidableEq O] (P : O → ℝ) (hP : IsProb P) (K : Finset O) (hs : 0 < ∑ j ∈ K, P j) :
    IsProb (renorm P K) ∧ ∀ o, o ∉ K → renorm P K o = 0 := by
  refine ⟨⟨fun o => ?_, ?_⟩, fun o ho => by rw [renorm, ite_eq_right ho]⟩
  · unfold renorm
    split_ifs
    · exact div_nonneg (hP.1 o) hs.le
    · exact le_rfl
  · unfold renorm
    rw [Fintype.sum_ite_mem, ← Finset.sum_div, div_self hs.ne']

/-- N2b (ii) (MATHEMATICS). In the setting of (i), a probability Q′ on O that is 0 outside K equals Q exactly when
Q′_i·P_j = Q′_j·P_i for all i, j ∈ K. (The hypothesis that P is a probability is the document's; the proof does
not use it.) -/
theorem N2b_ii [DecidableEq O] (P : O → ℝ) (_hP : IsProb P) (K : Finset O) (hs : 0 < ∑ j ∈ K, P j)
    (Q' : O → ℝ) (hQ' : IsProb Q') (hQ'K : ∀ o, o ∉ K → Q' o = 0) :
    Q' = renorm P K ↔ ∀ i ∈ K, ∀ j ∈ K, Q' i * P j = Q' j * P i := by
  constructor
  · rintro rfl i hi j hj
    rw [renorm, renorm, ite_eq_left hi, ite_eq_left hj]
    ring
  · intro h
    have hsumK : ∑ j ∈ K, Q' j = 1 := by
      rw [← hQ'.2]
      exact Finset.sum_subset (Finset.subset_univ K) (fun x _ hx => hQ'K x hx)
    funext i
    by_cases hi : i ∈ K
    · rw [renorm, ite_eq_left hi, eq_div_iff hs.ne']
      have e : ∑ j ∈ K, Q' i * P j = ∑ j ∈ K, Q' j * P i :=
        Finset.sum_congr rfl (fun j hj => h i hi j hj)
      rw [← Finset.mul_sum, ← Finset.sum_mul, hsumK, one_mul] at e
      exact e
    · rw [renorm, ite_eq_right hi]
      exact hQ'K i hi

/-- N2b (iii) (MATHEMATICS). The odds of N1a are of the kind of (i): when Σ_{o ∈ O} ‖b_o‖² > 0 and Q_pass > 0, take
P_o = ‖b_o‖²/Σ_{o'} ‖b_{o'}‖² and K the passing labels; then P is a probability, s > 0, and odds = Q. -/
theorem N2b_iii [DecidableEq O] (hb : 0 < ∑ o, ‖b o‖ ^ 2) (hQ : 0 < Qpass passes b) :
    IsProb (share b) ∧ 0 < ∑ j ∈ passing passes, share b j ∧
      ∀ o, odds passes b hQ o = renorm (share b) (passing passes) o := by
  have hQK : Qpass passes b = ∑ o ∈ passing passes, ‖b o‖ ^ 2 := by
    unfold Qpass passing
    rw [Finset.sum_filter]
    refine Finset.sum_congr rfl (fun o _ => ?_)
    by_cases hp : passes o = true
    · rw [ite_eq_left hp, B_of_pass passes b hp]
    · rw [ite_eq_right hp, B_of_not_pass passes b hp]
      simp
  have hS : ∑ j ∈ passing passes, share b j = Qpass passes b / ∑ o, ‖b o‖ ^ 2 := by
    unfold share
    rw [← Finset.sum_div, hQK]
  refine ⟨⟨fun o => ?_, ?_⟩, ?_, fun o => ?_⟩
  · show 0 ≤ ‖b o‖ ^ 2 / ∑ o', ‖b o'‖ ^ 2
    exact div_nonneg (by positivity) hb.le
  · show ∑ o, ‖b o‖ ^ 2 / ∑ o', ‖b o'‖ ^ 2 = 1
    rw [← Finset.sum_div]
    exact div_self hb.ne'
  · rw [hS]
    exact div_pos hQ hb
  · by_cases hp : passes o = true
    · have hoK : o ∈ passing passes := Finset.mem_filter.2 ⟨Finset.mem_univ o, hp⟩
      show ‖B passes b o‖ ^ 2 / Qpass passes b = renorm (share b) (passing passes) o
      rw [renorm, ite_eq_left hoK, hS, B_of_pass passes b hp]
      unfold share
      rw [div_div_div_cancel_right₀ hb.ne']
    · have hoK : o ∉ passing passes := fun h => hp (Finset.mem_filter.1 h).2
      rw [renorm, ite_eq_right hoK]
      exact N2a passes b hQ o (by simpa using hp)

end Options

/-! ## N1d: the chance function is the share -/

/-- N1d (MATHEMATICS, the chance function is the share). Let h on [0, 1] satisfy (1) h(p + q) = h(p) + h(q)
whenever p, q ≥ 0 and p + q ≤ 1; (2) h(p) ≥ 0; (3) h(1) = 1. Then h(p) = p for every p ∈ [0, 1]. Here h is a map
ℝ → ℝ; the hypotheses and the conclusion speak only of points of [0, 1], so its values elsewhere are not used.
It holds for every such h, with no set of options. -/
theorem N1d (h : ℝ → ℝ)
    (hAdd : ∀ p q : ℝ, 0 ≤ p → 0 ≤ q → p + q ≤ 1 → h (p + q) = h p + h q)
    (hNonneg : ∀ p : ℝ, 0 ≤ p → p ≤ 1 → 0 ≤ h p)
    (hOne : h 1 = 1) :
    ∀ p : ℝ, 0 ≤ p → p ≤ 1 → h p = p := by
  have h0 : h 0 = 0 := by
    have e := hAdd 0 0 le_rfl le_rfl (by norm_num)
    rw [add_zero] at e
    linarith
  have hmono : ∀ p q : ℝ, 0 ≤ p → p ≤ q → q ≤ 1 → h p ≤ h q := by
    intro p q hp hpq hq
    have e := hAdd p (q - p) hp (by linarith) (by linarith)
    have e' : p + (q - p) = q := by ring
    rw [e'] at e
    have hn := hNonneg (q - p) (by linarith) (by linarith)
    linarith
  have hmul : ∀ (m : ℕ) (u : ℝ), 0 ≤ u → (m : ℝ) * u ≤ 1 → h ((m : ℝ) * u) = (m : ℝ) * h u := by
    intro m
    induction m with
    | zero =>
      intro u _ _
      simp [h0]
    | succ n ih =>
      intro u hu hle
      have e : ((n + 1 : ℕ) : ℝ) * u = (n : ℝ) * u + u := by push_cast; ring
      have hn0 : 0 ≤ (n : ℝ) * u := mul_nonneg (Nat.cast_nonneg n) hu
      rw [e] at hle ⊢
      have hnu : (n : ℝ) * u ≤ 1 := by linarith
      rw [hAdd _ _ hn0 hu hle, ih u hu hnu]
      push_cast
      ring
  have hfrac : ∀ n : ℕ, 0 < n → ∀ m : ℕ, m ≤ n → h ((m : ℝ) / n) = (m : ℝ) / n := by
    intro n hn m hm
    have hnR : (0 : ℝ) < n := by exact_mod_cast hn
    have hu : (0 : ℝ) ≤ 1 / n := by positivity
    have hn1 : (n : ℝ) * (1 / n) = 1 := by
      rw [mul_one_div]
      exact div_self hnR.ne'
    have h1n : h (1 / n) = 1 / n := by
      have e := hmul n (1 / n) hu (le_of_eq hn1)
      rw [hn1, hOne] at e
      rw [eq_div_iff hnR.ne']
      linear_combination (-1 : ℝ) * e
    have hle : (m : ℝ) * (1 / n) ≤ 1 := by
      rw [mul_one_div, div_le_one₀ hnR]
      exact_mod_cast hm
    have e2 : (m : ℝ) / n = (m : ℝ) * (1 / n) := (mul_one_div _ _).symm
    rw [e2, hmul m (1 / n) hu hle, h1n]
  have hlow : ∀ p : ℝ, 0 ≤ p → p ≤ 1 → ∀ n : ℕ, 0 < n → p - 1 / n < h p := by
    intro p hp0 hp1 n hn
    have hnR : (0 : ℝ) < n := by exact_mod_cast hn
    have hpn : 0 ≤ p * n := mul_nonneg hp0 hnR.le
    have hm1 : ((⌊p * n⌋₊ : ℕ) : ℝ) ≤ p * n := Nat.floor_le hpn
    have hm2 : p * n < (⌊p * n⌋₊ : ℝ) + 1 := Nat.lt_floor_add_one (p * n)
    have hmn : ⌊p * n⌋₊ ≤ n := by
      have hpn1 : p * (n : ℝ) ≤ 1 * n := mul_le_mul_of_nonneg_right hp1 hnR.le
      have h' : ((⌊p * n⌋₊ : ℕ) : ℝ) ≤ n := by linarith
      exact_mod_cast h'
    have hq : ((⌊p * n⌋₊ : ℕ) : ℝ) / n ≤ p := by
      rw [div_le_iff₀ hnR]
      linarith
    have hq0 : 0 ≤ ((⌊p * n⌋₊ : ℕ) : ℝ) / n := by positivity
    have hmono' := hmono _ _ hq0 hq hp1
    rw [hfrac n hn _ hmn] at hmono'
    have hlt : p - 1 / n < ((⌊p * n⌋₊ : ℕ) : ℝ) / n := by
      rw [lt_div_iff₀ hnR, sub_mul, div_mul_cancel₀ (1 : ℝ) hnR.ne']
      linarith
    linarith
  intro p hp0 hp1
  have hup : ∀ n : ℕ, 0 < n → h p < p + 1 / n := by
    intro n hn
    have e := hAdd p (1 - p) hp0 (by linarith) (by linarith)
    have e' : p + (1 - p) = 1 := by ring
    rw [e', hOne] at e
    have hl := hlow (1 - p) (by linarith) (by linarith) n hn
    linarith
  apply le_antisymm
  · by_contra hcon
    have hlt : p < h p := not_le.1 hcon
    obtain ⟨n, hn⟩ := exists_nat_one_div_lt (sub_pos.2 hlt)
    have hu := hup (n + 1) (by omega)
    push_cast at hu
    linarith
  · by_contra hcon
    have hlt : h p < p := not_le.1 hcon
    obtain ⟨n, hn⟩ := exists_nat_one_div_lt (sub_pos.2 hlt)
    have hl := hlow p hp0 hp1 (n + 1) (by omega)
    push_cast at hl
    linarith

/-! ## Section 0: the frames, the blocks and the event; the items N3a to N3c -/

/-- Section 0. A configuration on all frames: for each block i a map z_i : F → W_i. -/
abbrev Config (F I : Type*) (W : I → Type*) : Type _ := ∀ i, F → W i

/-- Section 0 and N3a. The maps of an event, one for each block: component_i takes T, a label o and a whole map
z_i : F → W_i, and returns a whole map F → W_i. -/
abbrev Components (O F I : Type*) (W : I → Type*) : Type _ := ∀ i, ℝ → O → (F → W i) → (F → W i)

/-- Section 0 (the event). A real number T, a label o ∈ O, and for each block a map component_i. Which label it
is, and the values of the maps, are out of scope by the author's word (N4a, N4b): they are given, never computed. -/
structure CollapseEvent (O F I : Type*) (W : I → Type*) where
  /-- T, the event time: one real number. -/
  T : ℝ
  /-- The label o of the event. -/
  label : O
  /-- N3a (DEFINITION, an event acts on every frame). For each block i the map component_i, which takes the whole
  map z_i : F → W_i and returns a whole map F → W_i. -/
  component : Components O F I W

section Event

variable {O F I : Type*} {W : I → Type*}

/-- Section 0. The configuration after the event: after_{T,o}(z)_i = component_i(T, o, z_i). -/
def CollapseEvent.after (e : CollapseEvent O F I W) (z : Config F I W) : Config F I W :=
  fun i => e.component i e.T e.label (z i)

/-- N3c. z^o = after_{T,o}(z): the configuration after the event with the time T, the maps comp and the label o. -/
def afterLabel (comp : Components O F I W) (T : ℝ) (z : Config F I W) (o : O) : Config F I W :=
  (⟨T, o, comp⟩ : CollapseEvent O F I W).after z

/-- N3b and N3c. The configuration in which the block i at the frame f takes the value that its map gives with the
time θ i f and the label lab i f. -/
def assembled (comp : Components O F I W) (θ : I → F → ℝ) (lab : I → F → O) (z : Config F I W) :
    Config F I W :=
  fun i f => comp i (θ i f) (lab i f) (z i) f

/-- N3b (MODEL PREMISE). One T and one label o serve every block and every frame of F: the time θ i f and the
label lab i f used at the block i and the frame f are T and o, for every i and every f. -/
def OneTimeOneLabel (T : ℝ) (o : O) (θ : I → F → ℝ) (lab : I → F → O) : Prop :=
  ∀ i f, θ i f = T ∧ lab i f = o

/-- N3b, read on the event of N3a: when one T and one label serve every block and every frame, the configuration
got is the configuration after the event, after_{T,o}(z). -/
theorem N3b_after (e : CollapseEvent O F I W) (θ : I → F → ℝ) (lab : I → F → O) (z : Config F I W)
    (h : OneTimeOneLabel e.T e.label θ lab) : assembled e.component θ lab z = e.after z := by
  funext i f
  obtain ⟨h1, h2⟩ := h i f
  simp only [assembled, CollapseEvent.after, h1, h2]

/-- N3c (ii). One label o_f drawn for each frame f separately, with one T: the configuration
f ↦ (z^{o_f}_i(f))_{i ∈ I}. -/
def perFrame (comp : Components O F I W) (T : ℝ) (z : Config F I W) (lab : F → O) : Config F I W :=
  assembled comp (fun _ _ => T) (fun _ f => lab f) z

end Event

section N3c

variable {O ι F I : Type*} {W : I → Type*}

/-- N3c (i) (MATHEMATICS, one label for all frames is not a draw at each frame). Let F and Choice be finite and z
fixed. The set {z^o : o ∈ Choice} has at most |Choice| members. Choice is finite because O is (`[Fintype O]`).
(The hypothesis that F is finite is the document's; the proof does not use it.) -/
theorem N3c_i [Fintype O] [Finite F] (passes : O → Bool) (b : O → EuclideanSpace ℂ ι) (comp : Components O F I W) (T : ℝ)
    (z : Config F I W) :
    (afterLabel comp T z '' Choice passes b).ncard ≤ (Choice passes b).ncard :=
  Set.ncard_image_le

/-- N3c (ii) (MATHEMATICS). Let F and Choice be finite and z fixed. Suppose one label o_f ∈ Choice were drawn for
each frame f separately, giving the configuration f ↦ (z^{o_f}_i(f))_{i ∈ I}. If, at each frame f, the values
(z^o_i(f))_{i ∈ I} differ for different o, this gives exactly |Choice|^{|F|} configurations, which is more than
|Choice| when |Choice| ≥ 2 and |F| ≥ 2. Choice is finite because O is (`[Fintype O]`; the hypothesis is the
document's, and the proof does not use it). -/
theorem N3c_ii [Fintype O] [Finite F] (passes : O → Bool) (b : O → EuclideanSpace ℂ ι) (comp : Components O F I W) (T : ℝ)
    (z : Config F I W)
    (hdiff : ∀ f, ∀ o ∈ Choice passes b, ∀ o' ∈ Choice passes b, o ≠ o' →
      (fun i => afterLabel comp T z o i f) ≠ (fun i => afterLabel comp T z o' i f)) :
    (Set.range fun lab : F → Choice passes b => perFrame comp T z (fun f => (lab f : O))).ncard =
        (Choice passes b).ncard ^ Nat.card F ∧
      (2 ≤ (Choice passes b).ncard → 2 ≤ Nat.card F →
        (Choice passes b).ncard < (Choice passes b).ncard ^ Nat.card F) := by
  have hinj : Function.Injective
      fun lab : F → Choice passes b => perFrame comp T z (fun f => (lab f : O)) := by
    intro lab lab' heq
    funext f
    by_contra hne
    apply hdiff f (lab f) (lab f).2 (lab' f) (lab' f).2 (fun h => hne (Subtype.ext h))
    funext i
    exact congrFun (congrFun heq i) f
  refine ⟨?_, fun hC hF => ?_⟩
  · rw [Set.ncard_range_of_injective hinj, Nat.card_fun, Nat.card_coe_set_eq]
  · calc (Choice passes b).ncard < (Choice passes b).ncard ^ 2 := by nlinarith [hC]
      _ ≤ (Choice passes b).ncard ^ Nat.card F := Nat.pow_le_pow_right (by omega) hF

end N3c

/-! ## Section 0: the step, and the items N2c to N2g -/

/-- Section 0. A pairing: a map A : V × ℝ → ℂ, V in the place of ℝ³. -/
abbrev Pairing (V : Type*) : Type _ := V × ℝ → ℂ

/-- Section 0. A packet with the finite set J of modes: action shares r_j ≥ 0 with Σ_j r_j = 1, wave vectors k_j,
written as the maps x ↦ k_j·x (continuous linear maps V → ℝ; see `wave_map_dot`), and frequencies ω_j. -/
structure Packet (V : Type*) [NormedAddCommGroup V] [NormedSpace ℝ V] (J : Type*) [Fintype J] where
  /-- the action shares r_j -/
  r : J → ℝ
  /-- r_j ≥ 0 -/
  r_nonneg : ∀ j, 0 ≤ r j
  /-- Σ_j r_j = 1 -/
  r_sum : ∑ j, r j = 1
  /-- the wave vectors, as the maps x ↦ k_j·x -/
  k : J → V →L[ℝ] ℝ
  /-- the frequencies ω_j -/
  ω : J → ℝ

/-- Section 0, the wave vectors. On every finite-dimensional real inner product space E (ℝ³ with the dot product is
one), each continuous linear map φ : E → ℝ is x ↦ ⟪k, x⟫ for exactly one vector k. So writing the wave vector k_j as
the map x ↦ k_j·x writes the same object. -/
theorem wave_map_dot {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] [FiniteDimensional ℝ E]
    (φ : E →L[ℝ] ℝ) : ∃! k : E, ∀ x : E, φ x = inner ℝ k x := by
  refine ⟨(InnerProductSpace.toDual ℝ E).symm φ, fun x => ?_, fun k hk => ?_⟩
  · exact InnerProductSpace.toDual_symm_apply.symm
  · apply (InnerProductSpace.toDual ℝ E).injective
    rw [LinearIsometryEquiv.apply_symm_apply]
    ext x
    rw [InnerProductSpace.toDual_apply_apply]
    exact (hk x).symm

section Step

variable {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V] [FiniteDimensional ℝ V]

/-- Section 0. d_c(x, t) = ‖x‖ + c|t|. -/
def dc (c : ℝ) (s : V × ℝ) : ℝ := ‖s.1‖ + c * |s.2|

/-- Section 0. Pass(A, η) = {s : |A(s)| ≤ η}; the document takes 0 ≤ η < 1. -/
def Pass (A : Pairing V) (η : ℝ) : Set (V × ℝ) := {s | ‖A s‖ ≤ η}

/-- N2c (DEFINITION, NEAREST's objects). For a sequence of configurations cfg_0, cfg_1, … in V × ℝ, one for each of
successive collapses k = 0, 1, 2, …, the k-th step s_k = cfg_{k+1} − cfg_k. With a pairing A_k for each k (an
argument `A : ℕ → Pairing V`), Pass_k = Pass(A_k, η) is `Pass (A k) η`. -/
def step (cfg : ℕ → V × ℝ) (k : ℕ) : V × ℝ := cfg (k + 1) - cfg k

/-- N2d (MODEL PREMISE), SUCC-OPT: s_k ∈ Pass_k for every k. -/
def SuccOpt (A : ℕ → Pairing V) (η : ℝ) (cfg : ℕ → V × ℝ) : Prop :=
  ∀ k, step cfg k ∈ Pass (A k) η

/-- N2d (MODEL PREMISE), NEAREST: d_c(s_k) ≤ d_c(s) for every s ∈ Pass_k, for every k. -/
def Nearest (c : ℝ) (A : ℕ → Pairing V) (η : ℝ) (cfg : ℕ → V × ℝ) : Prop :=
  ∀ k, ∀ s ∈ Pass (A k) η, dc c (step cfg k) ≤ dc c s

omit [NormedSpace ℝ V] [FiniteDimensional ℝ V] in
/-- N2e (MATHEMATICS; `least_step`). Under N2d, d_c(s_k) = inf{d_c(s) : s ∈ Pass_k} for every k, and the infimum is
attained, at s_k. Stated for every real c and η and every normed group V: the proof uses neither c > 0, nor
0 ≤ η < 1, nor that V is a real space of finite dimension. -/
theorem N2e (c η : ℝ) (A : ℕ → Pairing V) (cfg : ℕ → V × ℝ) (hS : SuccOpt A η cfg)
    (hN : Nearest c A η cfg) :
    ∀ k, step cfg k ∈ Pass (A k) η ∧ dc c (step cfg k) = sInf (dc c '' Pass (A k) η) := by
  intro k
  have hL : IsLeast (dc c '' Pass (A k) η) (dc c (step cfg k)) := by
    refine ⟨⟨step cfg k, hS k, rfl⟩, ?_⟩
    rintro _ ⟨s, hs, rfl⟩
    exact hN k s hs
  exact ⟨hS k, hL.csInf_eq.symm⟩

/-- N2f (MATHEMATICS, a least passing step exists). Let A : V × ℝ → ℂ be continuous with |A(0, 0)| = 1, let
0 ≤ η < 1, c > 0, and let V carry any norm. If Pass(A, η) is not empty, there is s* ∈ Pass(A, η) with
d_c(s*) ≤ d_c(s) for every s ∈ Pass(A, η), and d_c(s*) > 0. (The hypothesis 0 ≤ η is the document's; the proof does
not use it.) -/
theorem N2f (c η : ℝ) (hc : 0 < c) (_hη0 : 0 ≤ η) (hη1 : η < 1) (A : Pairing V) (hA : Continuous A)
    (hA0 : ‖A (0, 0)‖ = 1) (hne : (Pass A η).Nonempty) :
    ∃ s₀ ∈ Pass A η, (∀ s ∈ Pass A η, dc c s₀ ≤ dc c s) ∧ 0 < dc c s₀ := by
  obtain ⟨s₁, hs₁⟩ := hne
  have hdc : Continuous fun s : V × ℝ => dc c s := by
    show Continuous fun s : V × ℝ => ‖s.1‖ + c * |s.2|
    exact continuous_fst.norm.add (continuous_const.mul continuous_snd.abs)
  have hclosed : IsClosed (Pass A η) := isClosed_le (continuous_norm.comp hA) continuous_const
  have hKclosed : IsClosed (Pass A η ∩ {s | dc c s ≤ dc c s₁}) :=
    hclosed.inter (isClosed_le hdc continuous_const)
  have hKbdd : Bornology.IsBounded (Pass A η ∩ {s | dc c s ≤ dc c s₁}) := by
    refine isBounded_iff_forall_norm_le.2 ⟨max (dc c s₁) (dc c s₁ / c), fun s hs => ?_⟩
    have h1 : ‖s.1‖ + c * |s.2| ≤ dc c s₁ := hs.2
    have hx : 0 ≤ ‖s.1‖ := norm_nonneg _
    have ht : 0 ≤ c * |s.2| := mul_nonneg hc.le (abs_nonneg _)
    rw [Prod.norm_def]
    refine max_le (le_max_of_le_left (by linarith)) (le_max_of_le_right ?_)
    rw [Real.norm_eq_abs, le_div_iff₀ hc]
    linarith [mul_comm c |s.2|]
  have hKc : IsCompact (Pass A η ∩ {s | dc c s ≤ dc c s₁}) :=
    Metric.isCompact_of_isClosed_isBounded hKclosed hKbdd
  have hs₁K : s₁ ∈ Pass A η ∩ {s | dc c s ≤ dc c s₁} := by
    refine ⟨hs₁, ?_⟩
    show dc c s₁ ≤ dc c s₁
    exact le_rfl
  obtain ⟨s₀, hs₀, hmin⟩ := hKc.exists_isMinOn ⟨s₁, hs₁K⟩ hdc.continuousOn
  refine ⟨s₀, hs₀.1, fun s hs => ?_, ?_⟩
  · rcases le_or_gt (dc c s) (dc c s₁) with hle | hgt
    · exact isMinOn_iff.1 hmin s ⟨hs, hle⟩
    · have h2 : dc c s₀ ≤ dc c s₁ := isMinOn_iff.1 hmin s₁ hs₁K
      linarith
  · refine not_le.1 fun hpos => ?_
    have h0 : dc c s₀ = ‖s₀.1‖ + c * |s₀.2| := rfl
    have hx : 0 ≤ ‖s₀.1‖ := norm_nonneg _
    have ht : 0 ≤ c * |s₀.2| := mul_nonneg hc.le (abs_nonneg _)
    have hx0 : ‖s₀.1‖ = 0 := by linarith
    have ht0 : c * |s₀.2| = 0 := by linarith
    have hs0 : s₀ = (0, 0) := by
      refine Prod.ext (norm_eq_zero.1 hx0) ?_
      rcases mul_eq_zero.1 ht0 with h | h
      · exact absurd h hc.ne'
      · exact abs_eq_zero.1 h
    have hp : ‖A s₀‖ ≤ η := hs₀.1
    rw [hs0, hA0] at hp
    linarith

variable {J : Type*} [Fintype J]

/-- Section 0. The pairing of a finite packet: A(x, t) = Σ_j r_j e^{i(k_j·x − ω_j t)}. -/
def Packet.pairing (P : Packet V J) : Pairing V :=
  fun s => ∑ j, (P.r j : ℂ) * Complex.exp (Complex.I * ((P.k j s.1 - P.ω j * s.2 : ℝ) : ℂ))

omit [FiniteDimensional ℝ V] in
/-- N2f, its remark (MATHEMATICS). For a finite packet, A(x, t) = Σ_j r_j e^{i(k_j·x − ω_j t)} is continuous and
A(0, 0) = Σ_j r_j = 1; so |A(0, 0)| = 1 and N2f applies to it, for every norm on V. (The proof does not use that V
has finite dimension.) -/
theorem N2f_packet (P : Packet V J) : Continuous P.pairing ∧ P.pairing (0, 0) = 1 := by
  constructor
  · have hj : ∀ j, Continuous fun s : V × ℝ =>
        (P.r j : ℂ) * Complex.exp (Complex.I * ((P.k j s.1 - P.ω j * s.2 : ℝ) : ℂ)) := by
      intro j
      have h1 : Continuous fun s : V × ℝ => P.k j s.1 - P.ω j * s.2 :=
        ((P.k j).continuous.comp continuous_fst).sub (continuous_const.mul continuous_snd)
      have h2 : Continuous fun s : V × ℝ => ((P.k j s.1 - P.ω j * s.2 : ℝ) : ℂ) :=
        Complex.continuous_ofReal.comp h1
      exact continuous_const.mul (continuous_const.mul h2).cexp
    show Continuous fun s : V × ℝ =>
      ∑ j, (P.r j : ℂ) * Complex.exp (Complex.I * ((P.k j s.1 - P.ω j * s.2 : ℝ) : ℂ))
    exact continuous_finsetSum _ fun j _ => hj j
  · show ∑ j, (P.r j : ℂ) * Complex.exp (Complex.I * ((P.k j (0 : V) - P.ω j * 0 : ℝ) : ℂ)) = 1
    simp only [map_zero, mul_zero, sub_zero, Complex.ofReal_zero, Complex.exp_zero, mul_one]
    exact_mod_cast P.r_sum

omit [NormedSpace ℝ V] [FiniteDimensional ℝ V] in
/-- N2g (MATHEMATICS, every step passing does not make every step least). Let a pairing A_k be given for each k
(N2c), with Pass_k not empty for every k. A sequence of configurations whose steps meet SUCC-OPT and fail NEAREST
exists exactly when, for some k, d_c takes two different values on Pass_k. Stated for every real c and η and every
normed group V: the proof uses neither c > 0, nor 0 ≤ η < 1, nor that V is a real space of finite dimension. In the
proof the steps at the other k are chosen with `choose`, as said in the head of this file. -/
theorem N2g (c η : ℝ) (A : ℕ → Pairing V) (hne : ∀ k, (Pass (A k) η).Nonempty) :
    (∃ cfg : ℕ → V × ℝ, SuccOpt A η cfg ∧ ¬ Nearest c A η cfg) ↔
      ∃ k, ∃ s ∈ Pass (A k) η, ∃ s' ∈ Pass (A k) η, dc c s ≠ dc c s' := by
  constructor
  · rintro ⟨cfg, hS, hN⟩
    have hex : ∃ k, ∃ s ∈ Pass (A k) η, dc c s < dc c (step cfg k) := by
      by_contra hno
      apply hN
      intro k s hs
      by_contra hgt
      exact hno ⟨k, s, hs, not_le.1 hgt⟩
    obtain ⟨k, s, hs, hlt⟩ := hex
    exact ⟨k, s, hs, step cfg k, hS k, ne_of_lt hlt⟩
  · rintro ⟨k₀, s, hs, s', hs', hss'⟩
    obtain ⟨u, hu, u', hu', hlt⟩ :
        ∃ u ∈ Pass (A k₀) η, ∃ u' ∈ Pass (A k₀) η, dc c u < dc c u' := by
      rcases lt_or_gt_of_ne hss' with h | h
      · exact ⟨s, hs, s', hs', h⟩
      · exact ⟨s', hs', s, hs, h⟩
    have hex : ∀ k, ∃ x ∈ Pass (A k) η, (k = k₀ → x = u') := by
      intro k
      by_cases hk : k = k₀
      · subst hk
        exact ⟨u', hu', fun _ => rfl⟩
      · obtain ⟨x, hx⟩ := hne k
        exact ⟨x, hx, fun h => absurd h hk⟩
    choose st hst hst₀ using hex
    have hstep : ∀ k, step (fun n => ∑ j ∈ Finset.range n, st j) k = st k := by
      intro k
      simp only [step, Finset.sum_range_succ, add_sub_cancel_left]
    refine ⟨fun n => ∑ j ∈ Finset.range n, st j, fun k => ?_, fun hN => ?_⟩
    · rw [hstep k]
      exact hst k
    · have h1 := hN k₀ u hu
      rw [hstep k₀, hst₀ k₀ rfl] at h1
      linarith

end Step

/-! ## N1e and N1f: premise 2's objects -/

/-- N1f (MATHEMATICS; P2 M8a), stated only. In premise 2's setting, ψ_0^o(b) = 1 if b = o, and 0 otherwise, where
ψ_n^o(b) = G_n^τ(b, o) is the wave from the collapse o after n steps (N1e; premise 2's `waveFrom`). Not proved here:
premise 2's Lean file proves nothing, and N1f is its item M8a. -/
def Statement_N1f : Prop :=
  ∀ (Ω : Type u) [Fintype Ω] [DecidableEq Ω] (ι : Type v) [Fintype ι]
    (U : Premise.AllPossiblePaths.StepTable Ω) (coord : ι → Premise.AllPossiblePaths.SignedStep Ω)
    (τ : ι → ℂ) (o b : Ω),
    Premise.AllPossiblePaths.waveFrom U coord τ o 0 b = if b = o then 1 else 0

end

end Premise.Collapse
