# Card COP04 · `sum_one_leaves_kept_odds_free` (PO-2 of DERIVE-PATHS-ODDS)

Written 6 December 2026 by BUILD-collapse-odds-paths (the page `docs\collapse-odds-paths\`, row COP04 of its `OPEN_PROOFS.json`; no register row yet). Form: `specs\PRE_PROOF_GATE.md`, last section. Not written in Lean; waits on the pre-proof gate run and the author's go.

- **Name:** `sum_one_leaves_kept_odds_free` (DERIVE-PATHS-ODDS 4.1, Corollary A2; checked: CHECK-PATHS-ODDS row 3, A-2, AGREE).
- **Root and file:** ROOT-L (the patterns root), a file of mathematics only (proposed: beside `CollapseFromObservation/OddsJoin.lean`, e.g. `OddsMath.lean`); pure mathematics, for Codex by the division (no physical word).
- **Inputs (hypotheses, labelled):** `P : ι → ℝ` (mathematics; no sign needed); `K : Finset ι`; `hS : 0 < ∑ i ∈ K, P i` (mathematics); `hK : 1 < K.card` (mathematics: the class is every kept set with more than one option).
- **Output:** `∃ Q : ι → ℝ, (∀ i, 0 ≤ Q i) ∧ (∀ i ∉ K, Q i = 0) ∧ ∑ i ∈ K, Q i = 1 ∧ ∃ i ∈ K, Q i ≠ P i / ∑ j ∈ K, P j`.
- **Anchor:** mathematics (no physical premise). Its reading: entry 2.1 per event (REGISTRY) fixes only the total after a removal; the page's claim "adding to one alone does not give a common factor" (claim box, 3.2 (iii)).
- **Pseudo code** (goes word for word into the docstring):
  1. call `Finset.one_lt_card` on `hK`: elements a ≠ b in K.
  2. let S := ∑ j ∈ K, P j (positive by `hS`).
  3. case A: P a / S ≠ 1. Take Q := indicator of a (`if i = a then 1 else 0`). Then Q ≥ 0; Q = 0 off K (a ∈ K); ∑ over K is 1 (`Finset.sum_ite_eq'`); at a, Q a = 1 ≠ P a / S.
  4. case B: P a / S = 1. Take Q := indicator of b. Q ≥ 0; Q = 0 off K; ∑ over K is 1; at a, Q a = 0 ≠ 1 = P a / S.
  5. (The derivation's split "P/S_K one at a single option or not" is this case split at a.)
- **Mathlib lemmas:** `Finset.one_lt_card` (found, `Mathlib/Data/Finset/Card.lean`); `Finset.sum_ite_eq'` (the additive form of `Finset.prod_ite_eq'`, found, `Mathlib/Algebra/BigOperators/Group/Finset/Piecewise.lean`). No gap.
- **Test case:** possible. It worked when it compiles on the three standard axioms; a member: ι = Fin 3, P = (1/2, 1/4, 1/4), K = univ: the program's Q is the indicator of 0 (P 0 / S = 1/2 ≠ 1), and Q 0 = 1 ≠ 1/2.
- **Gate (this builder's reading; the gate run confirms):** 1 questions answered PASS (mathematics only); 2 general PASS (every ι, P, K with more than one element); 3 on the chain PASS (claim box and 3.2 (iii) of the page; without it "adding to one does not give it" is unproved); 4 not already proved PASS (DERIVE-PATHS-ODDS section 19 searched; not in FROZEN.json by name at this writing); 5 anchor PASS (mathematics); 6 card PASS (this card); 7 good chance LIKELY (two indicator functions); 8 not weaker PASS. **Verdict: GO**, pending the author's go.
