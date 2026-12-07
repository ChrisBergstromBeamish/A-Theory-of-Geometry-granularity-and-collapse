# Card COP05 · `subset_sums_const_iff` (PO-3 of DERIVE-PATHS-ODDS)

Written 6 December 2026 by BUILD-collapse-odds-paths (row COP05 of `docs\collapse-odds-paths\OPEN_PROOFS.json`; no register row yet). Form: `specs\PRE_PROOF_GATE.md`, last section. Not written in Lean; waits on the pre-proof gate run and the author's go.

- **Name:** `subset_sums_const_iff` (DERIVE-PATHS-ODDS 4.1, Corollary A3; checked: CHECK-PATHS-ODDS row 4, A-3 exhaustive, AGREE).
- **Root and file:** ROOT-L, a file of mathematics only (as COP04); pure mathematics, for Codex by the division.
- **Inputs (hypotheses, labelled):** `[Fintype ι] [DecidableEq ι]`; `P : ι → ℝ`; `m : ℕ`; `hm : 1 ≤ m`; `hmn : m < Fintype.card ι` (mathematics; the numbers 1 and the card bound sit inside the transitive argument, PROOF_GATE G3).
- **Output:** `(∀ s t : Finset ι, s.card = m → t.card = m → ∑ i ∈ s, P i = ∑ i ∈ t, P i) ↔ ∀ x y, P x = P y`.
- **Anchor:** mathematics. Its reading: "half the options by number" gives the factor 2 for every choice of the half exactly when all options are equally likely (page 3.3; the author's msg_1452 setup as one substitution).
- **Pseudo code:**
  1. (⟸) intro h; every m-set sums to m · P x₀ for a fixed x₀ (`Finset.sum_congr`, `Finset.sum_const`, `nsmul_eq_mul`); so any two m-sets agree.
  2. (⟹) intro h x y; if x = y, rfl.
  3. else let C := (univ \ {x, y}); its card is card ι − 2 ≥ m − 1 (`Finset.card_sdiff`, `hmn`).
  4. call `Finset.exists_subset_card_eq` on C with m − 1: T ⊆ C with card T = m − 1.
  5. s := insert x T, t := insert y T; both have card m (`Finset.card_insert_of_not_mem`, x, y ∉ T).
  6. h s t gives ∑ s P = ∑ t P; `Finset.sum_insert` on both sides; cancel ∑ T P: P x = P y.
- **Mathlib lemmas:** `Finset.exists_subset_card_eq` (found, `Mathlib/Data/Finset/Card.lean`, line 679 at this writing: `(hns : n ≤ #s) : ∃ t ⊆ s, #t = n`); `Finset.card_sdiff` / `Finset.le_card_sdiff` (found, same file); `Finset.sum_insert`, `Finset.card_insert_of_not_mem` (standard; the second's name may be `card_insert_of_notMem` in this Mathlib: the writer checks). No gap.
- **Test case:** possible; worked when it compiles; CHECK-PATHS-ODDS A-3 holds the exhaustive members (n from 2 to 6, entries 0 to 3).
- **Gate (this builder's reading):** 1 PASS; 2 PASS (every finite type, every m strictly inside); 3 PASS (page 3.3's "exactly when"); 4 PASS (searched in the derivation; not by name in FROZEN.json at this writing); 5 PASS (mathematics); 6 PASS; 7 LIKELY; 8 PASS. **Verdict: GO**, pending the author's go.
