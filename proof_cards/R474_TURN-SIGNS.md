# R474 TURN-SIGNS: the function card

Written by PRE-PROOF-GATE-W1, Sun Dec  6 16:54:34 PST 2026 (by `date`; the 2026 Laptop), from `reviews/MIN-CHAIN-BATCH-B.json` (verdict WRITE) and the gate `specs/PRE_PROOF_GATE.md`. One card per statement: a later run updates this file in place and says what changed. The prover and the Lean writer start FROM this card: its pseudo code goes, word for word, into the theorem's docstring above the statement, and the proof follows its steps; a step that cannot be followed is reported against the card (msg_1463).

**Gate verdict: GO** (LIKELY).

- **Name:** turn_signs_agree (register; space-spin SPEC)
- **Root and file:** ROOT-L; Patterns/Spaces/Spin/Signs.lean (proposed)
- **Inputs (hypotheses, labelled):**
  - 𝕂 any division ring of scalars (ℂ on file); G a group with a central z (MATH)
  - representations D_in, D_orb and D_k (k in a finite index) with D_in z = ε_in • 1, D_orb z = 1, D_k z = ε_k • 1, each ε ∈ {1, −1} (MATH)
  - T : W_in →ₗ[𝕂] W_out intertwining D_in with D_out := D_orb ⊗ (⨂_k D_k), and T ≠ 0 (MATH)
- **Output:** ε_in = ∏_k ε_k
- **Anchor:** Mathematics; K_S (A2, registry 1.4). INTERTWINE (C19, NOT YET UNDERSTOOD, the Collapse list section 4) is the hypothesis of its use, not of this statement.

## Pseudo code (numbered steps: include / call / step / GAP)

1. include Mathlib's Representation and PiTensorProduct.
2. step: D_out z = (∏_k ε_k) • 1: a tensor product of maps that are scalars is the product scalar (on pure tensors by PiTensorProduct.map_tprod and TensorProduct.map_tmul, then PiTensorProduct.induction_on); a small lemma written inside the proof if Mathlib has no direct form.
3. step: pick x with T x ≠ 0 (T ≠ 0; not_forall).
4. step: ε_in • T x = T (D_in z x) = D_out z (T x) = (∏ ε_k) • T x; so (ε_in − ∏ ε_k) • T x = 0 and T x ≠ 0 give ε_in = ∏ ε_k (sub_smul, smul_eq_zero, sub_eq_zero).

**Mathlib lemmas:** Found: PiTensorProduct.map_tprod, PiTensorProduct.induction_on, smul_eq_zero. Possible small gap: the scalar-map lemma for a finite tensor family (size S, written in the proof).

**Test case (is it possible to do; how to tell that it worked):** Possible; an instance (not load bearing): a parent with ε_in = −1 and every outgoing factor +1 forces T = 0 (particle-higgs C4).

**SPEC card:** space-spin SPEC (3.6 (v)) and collapse-decay, particle-higgs SPECs name turn_signs_agree; card written here.

## The eight checks

| Check | Result | Reason |
|---|---|---|
| 1 Questions answered | PASS | Pure mathematics; INTERTWINE sits at the use. |
| 2 General | PASS | Every group, central element, finite family of representations, every T. |
| 3 On the chain | PASS | space-spin 3.6 (v); particle-higgs C4; the decay's D-6 (audit). |
| 4 Not already proved | PASS | No statement on file gives it: searched by name in the patterns and gemini roots (find_frag.py, find_decls.py in this run's work folder) and plan/FROZEN.json; the audit's ONE-LINE / ALREADY search re-confirmed. |
| 5 Anchor | PASS | Mathematics; A2. |
| 6 Function card | PASS | Written here. |
| 7 A good chance it works | PASS | LIKELY; size S. |
| 8 Not weaker, not one objection | PASS | No objection. |
