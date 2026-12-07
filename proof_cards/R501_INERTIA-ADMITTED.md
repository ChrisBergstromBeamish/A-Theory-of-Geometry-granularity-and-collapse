# R501 INERTIA-ADMITTED: the function card

Written by PRE-PROOF-GATE-W1, Sun Dec  6 16:54:34 PST 2026 (by `date`; the 2026 Laptop), from `reviews/MIN-CHAIN-BATCH-B.json` (verdict WRITE) and the gate `specs/PRE_PROOF_GATE.md`. One card per statement: a later run updates this file in place and says what changed. The prover and the Lean writer start FROM this card: its pseudo code goes, word for word, into the theorem's docstring above the statement, and the proof follows its steps; a step that cannot be followed is reported against the card (msg_1463).

**Gate verdict: GO** (POSSIBLE). Order: after R463 and R273.

**Split:** Part (iv): HOLD (its statement is owed by T1, a3).

- **Name:** inertia_admitted_image (space-inertia SPEC c1)
- **Root and file:** ROOT-L; Patterns/Analysis/Inertia.lean (proposed)
- **Inputs (hypotheses, labelled):**
  - K_I's modal data b with finite energy; ν_I > 0 the Form's frequency unit (MATH)
  - s = ħ (A6, registry 3.1; AN-1 OBSERVED)
  - the standing-wave axiom (AXIOM; its math wave_exists_iff_int, collapse/collapse-from-observation/CollapseFromObservation/TripsWholeTurn.lean:227) applied on D-SPACE (TRIP-DOMAIN's reading carried as a hypothesis: which domain is physical is not yet understood, R053)
  - K_I's modal identification (R273, card R273_MEMBER-CIRCLE.md)
- **Output:** (i) on the common phase: the wave exists and b ≠ 0 → s·ν_I ≤ E_I; the image of E_I is {0} ∪ [s·ν_I, ∞); (ii) on the time return: E_I ∈ s·ν_I·ℕ; (iii) the two readings differ by Σ_j (n_j − 1)|b_j|² ≥ 0, zero exactly when only degree 1 is occupied; (iv) to be stated by T1 (a3)
- **Anchor:** The standing-wave axiom; A6 (registry 3.1) with AN-1 (OBSERVED); K_I (A2, registry 1.5).

## Pseudo code (numbered steps: include / call / step / GAP)

1. include Patterns/Analysis/Inertia.lean, TripsWholeTurn.lean (wave_exists_iff_int), R273's IsMember for K_I.
2. (i): on the common phase the action of one trip is the sum of the modal actions; call wave_exists_iff_int: it is a whole multiple of s; with b ≠ 0 it is at least s, and the energy is at least ν_I times it (each degree n_j ≥ 1), as the page's c1 states; the image: call R463 (MODAL-REALIZABLE, OPEN, 'freeze now'; Lean name modal_spectrum_realizable) for every value at or above s·ν_I.
3. (ii): on the time return the action of one trip is E_I/ν_I; wave_exists_iff_int gives E_I ∈ s·ν_I·ℕ.
4. (iii): E_I/ν_I − (the common-phase action) = Σ_j (n_j − 1)|b_j|² ≥ 0 (Finset.sum_nonneg, or tsum with hasSum_zero_iff_of_nonneg), zero exactly when b_j = 0 for every n_j > 1.
5. GAP: (iv), what the translation cycle and D-JOINT give, to be stated by T1 (a3).

**Mathlib lemmas:** Found: hasSum_zero_iff_of_nonneg, Finset.sum_nonneg. Gap: none for (i) to (iii).

**Test case (is it possible to do; how to tell that it worked):** Possible for (i) to (iii): one degree-1 mode gives equal readings; a degree-2 mode gives a positive difference.

**SPEC card:** space-inertia SPEC card c1 cited (and pattern-inertia's c2 export); this card adds the steps; (iv) is the SPEC's own GAP for T1.

## The eight checks

| Check | Result | Reason |
|---|---|---|
| 1 Questions answered | PASS | (i) to (iii): the axiom, A6 and D-SPACE are carried as hypotheses. (iv): T1 owes its statement: HOLD for that part only. |
| 2 General | PASS | Every modal datum; 'degree 1' is the lowest degree the mathematics produces. |
| 3 On the chain | PASS | space-inertia C7 (3.8); pattern-inertia C6 through c2; particle-higgs C10 (audit). |
| 4 Not already proved | PASS | No statement on file gives it: searched by name in the patterns and gemini roots (find_frag.py, find_decls.py in this run's work folder) and plan/FROZEN.json; the audit's ONE-LINE / ALREADY search re-confirmed. |
| 5 Anchor | PASS | The standing-wave axiom; A6 with AN-1; A2. |
| 6 Function card | PASS | SPEC c1 cited; (iv) a named GAP. |
| 7 A good chance it works | PASS | POSSIBLE: after R463 and R273; size M. |
| 8 Not weaker, not one objection | PASS | No objection; (iv) is listed, not dropped. |
