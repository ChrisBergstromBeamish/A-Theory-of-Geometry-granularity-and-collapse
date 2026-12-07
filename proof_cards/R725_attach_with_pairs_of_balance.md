# Card AT-1 · `attach_with_pairs_of_balance` (DERIVE-ATTACH 6.1, Theorem AT-1)

Written Monday 7 December 2026, 04:01 PST (by `date`), by DERIVE-ATTACH (register row R725 ATTACH; Collapse row C57; R661's incoming side). Form: `specs\PRE_PROOF_GATE.md`, last section. A statement with its mathematics compiled in scratch only (`LEAN\patterns_codex2\derive_attach\Attach.lean`, `lake env lean` exit 0, axioms `propext`, `Classical.choice`, `Quot.sound`); not placed in any library; waits on the independent check (CHECK-ATTACH), the minimum-chain audit and the pre-proof gate run.

Updated in place, Monday 7 December 2026 (by `date`), by FIX-ATTACH, on CHECK-ATTACH's correction 12 (`TR\docs\object-collapse\reviews\CHECK-ATTACH.md`, its section 10; its section 9 point 7): the library form now carries the checker's compiled statement exactly, with `[Fintype O]`, and says that it meets `attach_goal` for `Isolated.positiveEvent ev w`; step 8; the anchor line names FIN; the minimum-chain note. Each change is marked [Fix C12]. Copy before the fix, beside this card: `R725_attach_with_pairs_of_balance.md.before_fix`. The check: the card's statement GENERAL and sound; the deriver's scratch compiled by the check, exit 0, standard axioms only.

- **Name:** `attach_with_pairs_of_balance`, with its converse `balance_of_attach`; in the library form `Decay.attach_iff_balance` (below).
- **Root and file:** ROOT-L (`LEAN\patterns\`), beside `Decay.Attach` and `attach_balance` (`CFO\Decay.lean`, lines 273 to 289) or in `DecayTargets.lean` beside `attach_goal`, so that `attach_goal` (DECAY-C2 G3) is met on every event where the balance holds. Pure mathematics on finite sums: for Codex to draft (THEORY_COMMON section 8).
- **Inputs (hypotheses, labelled):**
  - `A` an additive commutative group (`[AddCommGroup A]`): the signed readings (charge, signed baryon number, momentum components, or a vector of them). MATHEMATICS.
  - Outcomes: a finite type `O` with `[DecidableEq O]`; `pos : O → Prop`, the outcomes of positive odds (`0 < w o`). DEFINITION.
  - `n : O → ℕ` and `hn : ∀ o, pos o → 0 < n o`: every outcome of positive odds has at least one whole (on file: `occupied : 0 < y.count` in `Decay.Candidate`). DEFINITION / the candidate's condition.
  - `r : O → ℕ → A`: the wholes' readings (DAUGHTER-READ, P10 of the derivation: a whole's reading is the sum over its pieces). DEFINITION.
  - Incoming pieces: a finite type `P` and `q₀ : P → A` (P11: any division of the incoming reading). DEFINITION.
  - `bal : ∀ o, pos o → ∑ j ∈ range (n o), r o j = ∑ p, q₀ p`: B0, the balance on every outcome of positive odds. In the physics: DERIVED on A3 item 5 and A3.4 (AXIOM) with ROLLS-OCCUR (registry 2.1's first clause with the dice clause; OBSERVED for energy and momentum per event) and O1 (`collapse_keeps_of_conservation`, `decay_totals_of_conservation`). In the statement: a hypothesis carried openly.
- **Output** (Lean-like):
  `∃ (K : Type) (_ : Fintype K) (pr : K → A) (dest : P ⊕ (K × Bool) → O → ℕ),`
  `(∀ x o, pos o → dest x o < n o) ∧ (∑ x, val q₀ pr x = ∑ p, q₀ p) ∧`
  `∀ o, pos o → ∀ j < n o, r o j = ∑ x, if dest x o = j then val q₀ pr x else 0`,
  with `val q₀ pr (inl p) = q₀ p`, `val q₀ pr (inr (k, true)) = pr k`, `val q₀ pr (inr (k, false)) = -pr k`. Converse `balance_of_attach`: from any family `q : J → A` with `∑ q = Q`, `dest` with every item on a whole, and every reading the attached sum, `∀ o, pos o → ∑ j ∈ range (n o), r o j = Q`.
  - **Library form** (`Decay` namespace) [Fix C12]: the checker's compiled statement, exactly (`attach_positive_iff_balance`, `LEAN\patterns_codex2\check_attach\CheckAttach.lean`, under `variable {I O F : Type} {W : I → Type}` and `open CollapseFromObservation CollapseFromObservation.Decay`; compiled again by FIX-ATTACH from a byte-identical copy in `LEAN\patterns_codex2\fix_attach\`):

    ```lean
    theorem attach_positive_iff_balance [Fintype O] [DecidableEq O] {A : Type} [AddCommGroup A]
        (ev : Event W O F) (T : ℝ) (z : Ownership.History W F) (w : O → ℝ)
        (charge : Ownership.History W F → A)
        (hn : ∀ o, 0 < w o → 0 < ev.count o) :
        Attach (Isolated.positiveEvent ev w) T z (fun o => w o.val) charge ↔
          ∀ o, 0 < w o →
            ∑ j : Fin (ev.count o), charge ((ev.output T z o).daughter j) = charge z
    ```

    The library form needs `[Fintype O]` (and `[DecidableEq O]` or `classical`) [Fix C12]. It meets `attach_goal (Isolated.positiveEvent ev w) T z (fun o => w o.val) charge`, the event restricted to its labels of positive odds, not `attach_goal ev …` [Fix C12]. (`positiveEvent` restricts to the labels of positive odds, as `attach_on_positive_labels` does, so that a zero-odds label with no slot is allowed.)
- **Anchor:** mathematics. Its reading as ATTACH for the physical readings rests on B0, whose chain ends at A3 (AXIOM), registry 2.1 (JUST IS) and the anchor of ROLLS-OCCUR (OBSERVED, `SOURCE-ROLLS-OCCUR.md`). The class includes FIN [Fix C12]: the event has finitely many outcomes of positive odds (more exactly: finitely many lists of the wholes' readings on them); DEFINITION of the class, as on file (COLLAPSE-AXIOM's faces `Fin n`; 'every finite set of options', DERIVE-C2-FDR); not derived. Load bearing for AT-1's one family across every outcome (`attach_readings_finite`, CHECK-ATTACH); not needed by B0, AT-2 or the per-outcome form (`transport_iff_balance`).
- **Pseudo code** (the scratch proof's steps):
  1. `K := Σ o : O, Fin (n o)`; `pr ⟨o', j'⟩ := r o' j'`.
  2. `dest (inl p) o := 0`; `dest (inr (⟨o', j'⟩, true)) o := if o' = o then j' else 0`; `dest (inr (_, false)) o := 0`.
  3. Bounds: `hn` for 0; `j'.isLt` after `subst` when `o' = o`.
  4. Total: `Fintype.sum_sum_type`, `Fintype.sum_prod_type`, `Fintype.sum_bool`; each pair adds `pr k + -pr k = 0`; `simp [val]`.
  5. Reading at `(o, j)`: split the item sum by `Fintype.sum_sum_type`, `Fintype.sum_prod_type`, `Fintype.sum_bool`; the pair sum by `Fintype.sum_sigma` and `Finset.sum_eq_single o` (for `o' ≠ o` the two members sit on the same whole and add zero); at `o`, `Fin.sum_univ_eq_sum_range` and `Finset.sum_ite_eq'` give `r o j`, and the minus members give `-(∑ i ∈ range (n o), r o i)` on whole 0; the incoming pieces give `∑ q₀` on whole 0.
  6. If `j = 0`: `∑ q₀ + r o 0 - ∑ r o i = r o 0` by `bal o ho` and `abel`; else the pieces and minus members add nothing.
  7. Converse: `Finset.sum_congr` with the hypothesis, `Finset.sum_comm`, `Finset.sum_ite_eq` with `Finset.mem_range` from the bound. ∎
  8. Library form: instantiate with `P := Unit`, `q₀ () := charge z`, `n o := ev.count o.val`, `r o j := charge ((ev.output T z o.val).daughter j)` (indices below `ev.count o.val`), and repackage `dest` as `Fin (ev.count o)` values using the bound; `Fin.sum_univ_eq_sum_range` for the balance. Proved in scratch by CHECK-ATTACH (`attach_positive_iff_balance`, `LEAN\patterns_codex2\check_attach\CheckAttach.lean`) [Fix C12].
- **Mathlib lemmas:** `Fintype.sum_sum_type`, `Fintype.sum_prod_type`, `Fintype.sum_bool`, `Fintype.sum_sigma`, `Finset.sum_eq_single`, `Finset.sum_add_distrib`, `Finset.sum_neg_distrib`, `Fin.sum_univ_eq_sum_range`, `Finset.sum_ite_eq`, `Finset.sum_ite_eq'`, `Finset.sum_comm`, `Finset.mem_range`. All found (the scratch file compiles). No gap. Step 8's repackaging into `Fin (ev.count o)` is routine (`Fin.mk` with the bound).
- **Test case:** possible; how to tell that it worked: the script `docs\object-collapse\derive\scripts\attach_checks.py`, sections A and E (12 000 random members over ℤ, ℚ and vectors; both channels of the Λ on (charge, baryon number) with one family); and a member where the balance fails (charge 0 in, wholes (1, 0) out), where `bal` is false and `balance_of_attach` shows no attachment exists (check A3).
- **Gate (this deriver's reading):** 1 PASS (mathematics; its physical reading rests on B0, on A3, registry 2.1 and an anchor; question 4 answered). 2 PASS (every group, every finite set of outcomes, every number of wholes and pieces; no number). 3 PASS (`attach_goal`, R725, R661's incoming side). 4 PASS (searched: `transport_iff_balance` is one outcome with the pieces chosen for it; `attach_balance` one direction; `attach_on_positive_labels` needs one host and `KeepsValue`; `carried_total`, `branch_carried_total` take one host as given). 5 PASS (mathematics). 6 PASS. 7 LIKELY (compiled in scratch). 8 PASS (it supplies the converse that `attach_balance` lacks; it answers no single objection). **Verdict: GO**, pending the check, the minimum-chain audit and the author's go.
- **Minimum-chain note** (CHECK-ATTACH, its section 9 point 7, in its words; "mine" there is the checker's) [Fix C12]: For the minimum-chain audit, not a verdict of the check's: G7 ("take it away, and some claim is left unproved") holds only while `attach_goal` (DECAY-C2 G3) and the attachment form of question 11 are kept as claims. The derivation itself says no result of the pages needs ATTACH once they take the balance (sections 10, 11), and R725's carried_balance premises are met by AT-2 (ONE-LINE). If the audit keeps no claim on `attach_goal`, the verdict is NOT NEEDED.
