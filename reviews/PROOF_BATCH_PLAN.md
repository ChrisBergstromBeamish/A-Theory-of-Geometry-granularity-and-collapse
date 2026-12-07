# The proof batch: plan and cost, after the minimum-chain audit

Written 6 December 2026, 16:15 PST, by the project manager (the 2026 Laptop), from the four audits `MIN-CHAIN-BATCH-A.md` to `-D.md` (this folder; brief `specs\MIN_CHAIN_BATCH_BRIEF.md`; lists `PROOF_BATCH_SPLIT.json`), which read the 325 OPEN rows of groups W and MATH sized in `PROOF_BATCH_INPUTS.md`. The audit cost about 1.78M tokens (A 0.44, B 0.33, C 0.55, D 0.46, by the harness).

## What the audit found (rows)

| List | Rows | WRITE | ONE-LINE | ON CHAIN / ALREADY (place) | DUPLICATE | SPECIFIC | NOT NEEDED | WAITS |
|---|---|---|---|---|---|---|---|---|
| A, ROOT-G | 40 | 27 (25 already proved in scratch, to write into the root; 2 new proofs: R263 S, R849 L with a Mathlib gap, the divergence theorem beyond boxes) | 13 | 25 rows, 26 statements | 2 | 3 | 0 | 0 |
| B, ROOT-L mathematics | 104 | 65 (S 28, M 22, L 15; 13 name a Mathlib gap) | 17 | 11 | 0 | 0 | 7 | 4 |
| C, ROOT-L proved | 87 | 2 S (the general forms of R190, R565) | 0 | 76 rows: 92 statements + 9 private steps | 9 | 2 | 0 | 0 |
| D, ROOT-L proved | 94 | 2 S (R217, R748) | 0 | 66 rows + 1 already placed: 82 entries | 18 | 8 | 1 | 0 |

New proofs to write: about 71 (S about 33, M 22, L 16; 14 meet a Mathlib gap). Already proved, to place: about 220 statements. Needing no proof of their own: about 30 one-liners, 29 duplicates, 13 specific cases folded into general forms, 8 not needed, plus 18 named statements and 7 conjuncts inside list C's rows. R499 (the neutrinos' "has positive rest energy"): ONE-LINE by the limit V -> C.

## The plan, in three stages (each reported with its measured cost before the next)
1. **Place what is proved, and write the small general forms.** The about 220 statements proved in scratch, the one-liners, R499, and the small general forms that turn special cases into instances (R217, R748, R190, R565, R263, and list B's S rows that close specific cases). One Lean writer per root (never two in one root), each followed by an independent review (REV-LEAN). Estimate 4 to 6M tokens (rough; measured after the first writer).
2. **The medium proofs of list B** (22 M, with the remaining S): freeze the statements (FREEZE-PREP, CHECK-FREEZE), prove, review. Estimate 5 to 7M.
3. **The large proofs** (16 L, 14 of them at a Mathlib gap, e.g. the divergence theorem on closed surfaces): the most uncertain; some may stay owed with the gap named. Estimate 5 to 8M.

Total about 14 to 21M tokens (a wave of ten page builders was about 5.5M). Running now and not in these numbers: DERIVE-PATHS-ODDS, DERIVE-KEPT-READINGS, DERIVE-NONNEG-STORES, SOURCE-ROLLS-OCCUR; their checks may add cards.

## The pre-proof gate (the author's msg_1462; `specs\PRE_PROOF_GATE.md`; 6 December 16:55 PST)
Reports `PRE-PROOF-GATE-W1.md`, `-W2.md`, `-P.md` and `CHECK-PROVE-ROW-50.md` (this folder); 72 cards in `TR\proof_cards\` (msg_1463: the pseudo code stays with the proof). About 1.3M tokens.
- **To place (already proved): 222 PLACE**, 0 HOLD (R573, R574 passed CHECK-PROVE-ROW-50), **2 REWRITE with the author** (R545 `antisymmetric_repeated_zero`: its part (iii) is the two-slot case of an N-slot form; R549 `two_port_share`: fixed at the balanced mixer c = 1/sqrt 2, general form every lossless two-port mixer).
- **New proofs (72 gated): GO 42** (W1 25, W2 17), **HOLD 24** (Mathlib gap 9: R275, R470 (the harmonic decomposition on S3, size L, after R475), R551, R572, R575, R583, R586, R648, R849 (3 with a form writable now); their own derivation owed first 12: R266, R281, R282, R286, R488, R524, R526, R554, R581, R585, R592, R723 (4 with clauses ready); waiting on an earlier row 2: R771 on R501, R807 on R275; R754, held only by the author's hold, which has lifted: re-gate), **REWRITE 6** (R271 to GEN-PARSEVAL, the card gives it; R630 and R631 one line each; R732 and R735 restated in their general form, GO once restated; R866 weaker than the 290 statements it would replace: not written). Feasibility: LIKELY 37, POSSIBLE 21, BLOCKED 14. No HOLD waits on a question for the author or on an observation not yet read.
- Split rows: R265 and R271 GO on the C1 core (the rest waits on a2's energy domain); R501 GO for (i) to (iii), (iv) waits on T1.

## Also from the audit (for the next pass, no proof)
- R266, R281 (list B) and R574 (list C) belong in ROOT-G.
- 19 register notes on collapse-minimum-step rows are out of date (the page is built and cites each statement).
- R572 WU-ABSTRACT may be NOT NEEDED (R571 carries its claim for every J >= 1).
