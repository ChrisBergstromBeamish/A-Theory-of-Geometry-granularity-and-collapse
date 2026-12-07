# R495 TIMING-INVARIANT: the function card

Written by PRE-PROOF-GATE-W1, Sun Dec  6 16:54:34 PST 2026 (by `date`; the 2026 Laptop), from `reviews/MIN-CHAIN-BATCH-B.json` (verdict WRITE) and the gate `specs/PRE_PROOF_GATE.md`. One card per statement: a later run updates this file in place and says what changed. The prover and the Lean writer start FROM this card: its pseudo code goes, word for word, into the theorem's docstring above the statement, and the proof follows its steps; a step that cannot be followed is reported against the card (msg_1463).

**Gate verdict: GO** (LIKELY).

- **Name:** flavour_timing_invariant (space-flavour SPEC f2)
- **Root and file:** ROOT-L; Patterns/Analysis/Flavour.lean
- **Inputs (hypotheses, labelled):**
  - m n : ℕ+ (m, n ≥ 1) (MATH)
  - x : FlavourFEModes (Patterns/Analysis/Flavour.lean:32) and Ω real (MATH)
  - ε : ℕ+ → ℝ with each ε k ∈ {1, −1} (MATH)
  - T_mn(z) := z_m^n · conj(z_n)^m (DEFINITION)
- **Output:** (a) ∀ t, T_mn(evolveF Ω t x) = T_mn(x.z); (b) T_mn(ε • z) = ε_m^n ε_n^m · T_mn(z); (c) with ε_k = (−1)^(k+1): ε_m^n ε_n^m = (−1)^(m+n); (d) T_mn(conj ∘ z) = conj(T_mn z); (e) z_m = 0 ∨ z_n = 0 → T_mn(z) = 0
- **Anchor:** Mathematics; K_F (A2, registry 1.3); FL3 (OBSERVED) at the use.

## Pseudo code (numbered steps: include / call / step / GAP)

1. include Patterns/Analysis/Flavour.lean (evolveF:37).
2. (a): mul_pow; e^(−imΩt)^n · conj(e^(−inΩt))^m = e^(−imnΩt)·e^(inmΩt) = 1 (Complex.exp_conj, Complex.exp_nat_mul, Complex.exp_add), as in phase_witness_constant (Patterns/Analysis/Flavour.lean:338).
3. (b): mul_pow and the conjugate of a real scalar (Complex.conj_ofReal).
4. (c): (−1)^((m+1)n)·(−1)^((n+1)m) = (−1)^(2mn + m + n) = (−1)^(m+n) (pow_add, pow_mul, Even.neg_one_pow).
5. (d): map_mul, map_pow.
6. (e): zero_pow (n ≥ 1, m ≥ 1).
7. instances: phase_witness_constant is the real part of (a) at (m, n) = (1, 2); reflection_reverses_witness (Patterns/Analysis/Flavour.lean:364) is (c) at (1, 2); quark-strange's c6 is one line from (a) to (c).

**Mathlib lemmas:** Found: Complex.exp_conj, Complex.exp_add, Complex.exp_nat_mul, mul_pow, map_pow, Even.neg_one_pow. Gap: none.

**Test case (is it possible to do; how to tell that it worked):** (1, 2) returns phase_witness_constant; the reflection sign at (1, 2) is −1.

**SPEC card:** space-flavour SPEC f2 (widened to every sign family) cited; agrees.

## The eight checks

| Check | Result | Reason |
|---|---|---|
| 1 Questions answered | PASS | Pure mathematics. |
| 2 General | PASS | Every m, n ≥ 1 and every sign family. |
| 3 On the chain | PASS | space-flavour 2.8; attr-mixing 2.5, 2.7; quark-strange C2, 3.5; quark-charm C3, 3.5; pattern-flavour 2.8, 3.8 (b) (audit). |
| 4 Not already proved | PASS | Only modes 1 and 2 are on file (SPECIFIC). |
| 5 Anchor | PASS | Mathematics; A2. |
| 6 Function card | PASS | SPEC f2 cited. |
| 7 A good chance it works | PASS | LIKELY; size S. |
| 8 Not weaker, not one objection | PASS | Covers phase_witness_constant, reflection_reverses_witness, flavour_phase, flavour_signs_phase. |
