# R447 DELTA-INVERSE: the function card

Written by PRE-PROOF-GATE-W1, Sun Dec  6 16:54:34 PST 2026 (by `date`; the 2026 Laptop), from `reviews/MIN-CHAIN-BATCH-B.json` (verdict WRITE) and the gate `specs/PRE_PROOF_GATE.md`. One card per statement: a later run updates this file in place and says what changed. The prover and the Lean writer start FROM this card: its pseudo code goes, word for word, into the theorem's docstring above the statement, and the proof follows its steps; a step that cannot be followed is reported against the card (msg_1463).

**Gate verdict: GO** (LIKELY). Adds the hypothesis 0 < N, which family_inverse_goal needs.

- **Name:** delta_inverse_general (proposed); target family_inverse_goal (quarks/Quarks/Down/Targets/Electric.lean:25)
- **Root and file:** ROOT-L; quarks/Quarks/Down/Electric.lean, beside delta_inverse (which becomes 'Instance of')
- **Inputs (hypotheses, labelled):**
  - N : ℕ with 0 < N (MATH: a whole of at least one share; family_inverse_goal asks 0 < shares)
  - u d : ℝ and Q : ℕ → ℝ (MATH)
  - H_ADD N u d Q: u = d + 1 and Q k = (N − k)u + k d for k ≤ N (UNTRACED, code ROW, carried as a hypothesis: quarks/Quarks/Core/Premises.lean:466)
  - DN_exhaust N members: members = N + 1 (UNTRACED, carried: Premises.lean:471)
- **Output:** family_inverse_goal members N (Q 0) (Q N) u d (members = N + 1 ∧ 0 < N ∧ u = Q 0 / N ∧ d = Q N / N ∧ u = d + 1) ∧ (N : ℝ) = Q 0 − Q N
- **Anchor:** Mathematics; the electric space (A2, registry 1.1). The claims that use it carry H-ADD and DELTA-EXHAUST as named hypotheses (UNTRACED): listed, not new.

## Pseudo code (numbered steps: include / call / step / GAP)

1. include Quarks.Core.Premises (H_ADD, DN_exhaust) and Quarks.Down.Targets.Electric (family_inverse_goal).
2. from H_ADD at k = 0: Q 0 = N·u; at k = N: Q N = N·d (simp, Nat.cast_le).
3. u = Q 0 / N and d = Q N / N (eq_div_iff, N ≠ 0).
4. u = d + 1 (H_ADD's first part); Q 0 − Q N = N(u − d) = N (linarith).
5. members = N + 1 from DN_exhaust.
6. instance: delta_inverse (quarks/Quarks/Down/Electric.lean:231) at N = 3 and Q = familyReadings, rewritten as 'Instance of' this statement; the five Delta statements likewise.

**Mathlib lemmas:** None beyond field_simp and linarith.

**Test case (is it possible to do; how to tell that it worked):** Possible. At N = 3 with the Δ(1232) family it returns delta_inverse's conclusion.

**SPEC card:** quark-attributes and quark-down SPECs name family_inverse_goal; no card with pseudo code; written here.

## The eight checks

| Check | Result | Reason |
|---|---|---|
| 1 Questions answered | PASS | H-ADD and DELTA-EXHAUST (UNTRACED) are carried as hypotheses; the instance's Δ charges (DELTA-Q: IMPORT in the register, 'OBSERVED as reported' in the Lean docstring, BNC-E01) are not a premise of the general statement. |
| 2 General | PASS | Every N > 0 and every family; it replaces the SPECIFIC N = 3 form. |
| 3 On the chain | PASS | quark-attributes 3.4; quark-up C2; quark-down C2, 3.3 (audit). |
| 4 Not already proved | PASS | Only the N = 3 form is on file (SPECIFIC). |
| 5 Anchor | PASS | Mathematics; A2. The UNTRACED premises sit at the use, named. |
| 6 Function card | PASS | Written here. |
| 7 A good chance it works | PASS | LIKELY; size S. |
| 8 Not weaker, not one objection | PASS | Covers delta_inverse and the five Delta statements. |
