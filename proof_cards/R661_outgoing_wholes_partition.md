# Card OW-1 · `outgoing_wholes_partition` (DERIVE-OUTGOING-WHOLES 5.1, Theorem O1)

Written 6 December 2026, 18:14 PST onward (by `date`), by DERIVE-OUTGOING-WHOLES (register row R661 OUTGOING-WHOLES; Collapse row C54). Form: `specs\PRE_PROOF_GATE.md`, last section. A statement only: not written in Lean; waits on the independent check (CHECK-OUTGOING-WHOLES), the minimum-chain audit and the pre-proof gate run.

- **Name:** `outgoing_wholes_partition` (DERIVE-OUTGOING-WHOLES 5.1, O1 (i) to (iv)).
- **Root and file:** ROOT-L (`LEAN\patterns\`), beside `CollapseDecay` of collapse-decay's draft (`docs\collapse-decay\codex_draft\CollapseDecay.lean`), so that D-6 `decay_totals_of_conservation` can take its `owner` from it. Pure mathematics about a finite set: for Codex to draft (THEORY_COMMON section 8).
- **Inputs (hypotheses, labelled):** a finite type of pieces `P` with `[Fintype P] [DecidableEq P]` (P12 OUTCOME-PLACED, DEFINITION); `apart : P → P → Prop` with `[DecidableRel apart]` and `hsymm : Symmetric apart` (P11: the Geometry's separation predicate, X-21 NOT FIXED; any symmetric relation).
- **Output** (Lean-like): with `r := EqvGen (fun p q => ¬ apart p q)`,
  1. `Equivalence r` (each piece in exactly one class);
  2. `∀ p q, ¬ r p q → apart p q` (different classes are apart);
  3. `∀ {D} (owner : P → D), (∀ p q, owner p ≠ owner q → apart p q) → ∀ p q, r p q → owner p = owner q` (every grouping whose groups are pairwise apart is a union of classes);
  4. `(∃ p q, ¬ r p q) ↔ ∃ Q : Finset P, Q.Nonempty ∧ Qᶜ.Nonempty ∧ ∀ p ∈ Q, ∀ q ∉ Q, apart p q` (two or more outgoing wholes exactly when some nonempty proper set is apart from the rest).
  - [Fix 1] (iii′) A partition has its blocks pairwise apart exactly when it is a coarsening of the classes (Bell(k_o) of them). (iv′) The sets Q apart from the rest are exactly the nonempty proper unions of classes (2^{k_o} − 2 of them). (CHECK-OUTGOING-WHOLES K1.3+, K1.4+; no new Lean proof needed beyond OW-1's own steps.)
- **Anchor:** mathematics. Its reading as the outgoing wholes of a collapse rests on P13 OUTGOING-WHOLES-DEF (DEFINITION; the author's "far enough away", msg_1470, HINT). With it, D-6 (`decay_totals_of_conservation`, on A3 with ROLLS-OCCUR at the parent's wave, OBSERVED for energy and momentum) gives the sum over the wholes with `owner := Quotient.mk (EqvGen.setoid _)`: card OW-2, ONE-LINE.
- **Pseudo code:**
  1. include: `EqvGen.is_equivalence` gives (1).
  2. (2): by_contra on `apart p q`; then `EqvGen.rel p q` gives `r p q`, against the hypothesis.
  3. (3): induction on `EqvGen` (`EqvGen.rec`): the base case is the contrapositive of the hypothesis on `owner`; refl, symm, trans by `Eq.refl`, `Eq.symm`, `Eq.trans`.
  4. (4) (→): given p, q with `¬ r p q`, Q := `Finset.univ.filter (r p)`; Q contains p (refl), misses q; for p′ ∈ Q, q′ ∉ Q: `¬ r p′ q′` (else `r p q′` by trans), so `apart p′ q′` by (2).
  5. (4) (←): given Q, take p ∈ Q, q ∉ Q; show by `EqvGen` induction that `r a b → (a ∈ Q ↔ b ∈ Q)` (a base step `¬ apart a b` cannot cross Q, since every pair across Q is apart, using `hsymm` for the direction); so `¬ r p q`. ∎
- **Mathlib lemmas:** `EqvGen.is_equivalence`, `EqvGen.rel`, `EqvGen.rec` (or `EqvGen.ind`), `Finset.filter`, `Finset.mem_filter`, `Finset.compl` with `Finset.mem_compl`. Found by name in Mathlib (`Mathlib.Logic.Relation`; `Mathlib.Data.Finset.Basic`). No gap.
- **Test case:** possible; how to tell that it worked: on `Fin 3` with `apart 0 2`, `apart 2 0` only, the classes are {0, 1, 2} (0 and 2 are joined through 1) and (4) gives no cut; with `apart` true off the diagonal the classes are the three singletons and every nonempty proper Q is a cut. The script `docs\collapse-decay\derive\scripts\outgoing_wholes_checks.py` (section A) checks (1) to (4) on every symmetric relation of up to five pieces.
- **Gate (this deriver's reading):** 1 PASS (mathematics; the physics readings named); 2 PASS (every finite set of pieces, every symmetric "apart"; no number); 3 PASS (the claim: DAUGHTER-PARTITION, R661; D-6's `owner`); 4 PASS (searched: `one_or_several` gives one-or-several only; `Candidate.separated` takes the daughters as given; `branch_partition_balance` and `transported_total` take a partition as data; none builds the partition from "apart"); 5 PASS (mathematics); 6 PASS; 7 LIKELY; 8 PASS (general; it replaces the UNTRACED premise DAUGHTER-PARTITION, not one case). **Verdict: GO**, pending the minimum-chain audit and the author's go.
