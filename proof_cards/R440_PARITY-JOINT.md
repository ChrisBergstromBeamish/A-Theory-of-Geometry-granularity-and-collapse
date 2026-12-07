# R440 PARITY-JOINT: the function card

Written by PRE-PROOF-GATE-W1, Sun Dec  6 16:54:34 PST 2026 (by `date`; the 2026 Laptop), from `reviews/MIN-CHAIN-BATCH-B.json` (verdict WRITE) and the gate `specs/PRE_PROOF_GATE.md`. One card per statement: a later run updates this file in place and says what changed. The prover and the Lean writer start FROM this card: its pseudo code goes, word for word, into the theorem's docstring above the statement, and the proof follows its steps; a step that cannot be followed is reported against the card (msg_1463).

**Gate verdict: GO** (LIKELY).

- **Name:** Patterns.Finite.JointGeneral.parity_joint_strict (register; pattern-overview SPEC c1)
- **Root and file:** ROOT-L; Patterns/Finite/JointGeneral.lean (the register's name)
- **Inputs (hypotheses, labelled):**
  - T a finite type of coordinates with at least two members (MATH; the claim's joint lists of several spaces)
  - X : T → Type with two marked values a_t ≠ b_t in each X t; decidable equality (MATH)
- **Output:** ∃ J : Set (∀ t, X t), J ≠ Set.univ ∧ ∀ s : T, ∀ y : (∀ t : {t // t ≠ s}, X t), ∃ x ∈ J, ∀ t (h : t ≠ s), x t = y ⟨t, h⟩
- **Anchor:** Mathematics; it serves the joint lists of A2's spaces (no physical premise: OBJECTS none).

## Pseudo code (numbered steps: include / call / step / GAP)

1. include Mathlib's Finset and Fintype.
2. define J := {x | (∃ t, x t ≠ a_t ∧ x t ≠ b_t) ∨ Even (Finset.univ.filter (fun t => x t = b_t)).card}.
3. strict: the point x₀ with x₀ t₀ = b_(t₀) and a_t elsewhere has every value marked and one b: odd (Nat.not_even_one), so x₀ ∉ J.
4. full: given s and y: if some y t is unmarked, take x s := a_s (the first disjunct); else with e := the number of t ≠ s with y t = b_t, take x s := a_s when e is even and b_s when e is odd; the number for x is then even (split the filter at s: Finset.filter_insert, Finset.card_insert_of_not_mem; Nat.even_add_one).
5. conclude.

**Mathlib lemmas:** Found: Finset.card_insert_of_not_mem, Nat.even_add_one, Nat.not_even_one. Gap: none.

**Test case (is it possible to do; how to tell that it worked):** Possible. With two coordinates of two values each, J holds 2 of the 4 points and both projections are full (an instance, not load bearing).

**SPEC card:** pattern-overview SPEC c1 (parity_joint_strict) holds the statement; this card adds the steps; agrees.

## The eight checks

| Check | Result | Reason |
|---|---|---|
| 1 Questions answered | PASS | Pure mathematics. |
| 2 General | PASS | Every n and every family of value types; 'two marked values' is the parity's structure, not a chosen case. |
| 3 On the chain | PASS | particle-standing-waves 3.3 (ii); pattern-overview 2.4, 3.4 (audit). |
| 4 Not already proved | PASS | No Lean under this name. |
| 5 Anchor | PASS | Mathematics. |
| 6 Function card | PASS | SPEC c1 cited; card written here. |
| 7 A good chance it works | PASS | LIKELY; size S. |
| 8 Not weaker, not one objection | PASS | No objection. |
