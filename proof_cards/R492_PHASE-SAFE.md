# R492 PHASE-SAFE: the function card

Written by PRE-PROOF-GATE-W1, Sun Dec  6 16:54:34 PST 2026 (by `date`; the 2026 Laptop), from `reviews/MIN-CHAIN-BATCH-B.json` (verdict WRITE) and the gate `specs/PRE_PROOF_GATE.md`. One card per statement: a later run updates this file in place and says what changed. The prover and the Lean writer start FROM this card: its pseudo code goes, word for word, into the theorem's docstring above the statement, and the proof follows its steps; a step that cannot be followed is reported against the card (msg_1463).

**Gate verdict: GO** (LIKELY).

- **Name:** phase_safe_reading (space-flavour SPEC c2)
- **Root and file:** ROOT-L; Patterns/Analysis/Flavour.lean
- **Inputs (hypotheses, labelled):**
  - q r : ℕ+ → ℝ with Σ E_n summable (finite energy) (MATH)
  - ω : ℕ+ → ℝ with ω n > 0; I > 0 (MATH)
  - E_n := (I/2)(r_n² + ω_n² q_n²), E_F := Σ' E_n (DEFINITION)
  - Pure n := (∀ m ≠ n, E_m = 0) ∧ 0 < E_n (DEFINITION: space-flavour 3.4's reading of a pure wave)
- **Output:** (i) Pure n ↔ (∀ m ≠ n, q m = 0 ∧ r m = 0) ∧ 0 < E n; (ii) q n = 0 → 0 < E n → |r n| = ω n · A n with A n := √(2·E n/(I·ω n²)); (iii) E_F = 0 ↔ ∀ m, q m = 0 ∧ r m = 0
- **Anchor:** Mathematics; K_F (A2, registry 1.3).

## Pseudo code (numbered steps: include / call / step / GAP)

1. include Patterns/Analysis/Flavour.lean.
2. lemma: E_m = 0 ↔ q_m = 0 ∧ r_m = 0 (I > 0, ω_m > 0; add_eq_zero_iff_of_nonneg, pow_eq_zero_iff).
3. (i) from the lemma.
4. (ii): E_n = (I/2)r_n², so r_n² = 2E_n/I = ω_n²A_n²; Real.sqrt_sq_eq_abs.
5. (iii): call hasSum_zero_iff_of_nonneg (Mathlib, Topology/Algebra/InfiniteSum/Order.lean:188, the additive form of hasProd_one_iff_of_one_le) on the summable E: E_F = 0 ↔ every E_m = 0; then the lemma.

**Mathlib lemmas:** Found: hasSum_zero_iff_of_nonneg (by to_additive), Real.sqrt_sq_eq_abs. Gap: none.

**Test case (is it possible to do; how to tell that it worked):** A pure mode at q_n = 0 (the SPEC's test): E_n = (I/2)r_n² and |r_n| = ω_n A_n.

**SPEC card:** space-flavour SPEC card c2 cited; checked against today's statement: agrees; this card adds the definition of 'pure' and the steps.

## The eight checks

| Check | Result | Reason |
|---|---|---|
| 1 Questions answered | PASS | Pure mathematics. |
| 2 General | PASS | Every finite-energy state, every ω, I. |
| 3 On the chain | PASS | space-flavour 2.5, 3.4 (audit). |
| 4 Not already proved | PASS | F.WAVE.reading is BLOCKED on the claims page; nothing states (i) or (iii). |
| 5 Anchor | PASS | Mathematics; A2. |
| 6 Function card | PASS | SPEC c2 cited. |
| 7 A good chance it works | PASS | LIKELY; size S. |
| 8 Not weaker, not one objection | PASS | No objection. |
