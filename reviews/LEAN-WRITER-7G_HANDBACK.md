# LEAN-WRITER-7G: hand-back

**State line:** DONE, Monday 7 December 2026, 03:52 to 04:58 PST (by `date`). THEORY_COMMON read (with its read-first list as it bears on a Lean writer), PHYSICS_RULES.md, PROOF_GATE.md, template T4 with series T2 and the model LEAN-W3_MESSAGE.md, PRE_PROOF_GATE.md's last section. All three rows of ROOT-G round 7 are proved as frozen; REV-LEAN-6G's R6G-01 and R6G-02 are in. Nothing next for this writer. State file: `reviews\LEAN-WRITER-7G_STATE.md`; work files: `reviews\LEAN-WRITER-7G_work\`.

Lean root: `LEAN\gemini\` (the one Lean writer of round 7 there). No commit, no push. FROZEN.json not edited.

## 1. The rows

| # | FROZEN row | Register | Statement | Module, line | Hashes (full, v1) | State now -> proposed |
|---|---|---|---|---|---|---|
| 1 | 434 | R266 (b) | `clock_class_needs_continuous_density` | `Proofs/General/ClockExists.lean:160` (new) | equal, equal | frozen -> **proved** |
| 2 | 435 | R281 (a) | `span_every_direction` (with `eps`, `vel`, `shell`) | `Proofs/General/Span.lean:1334` (new; defs at :55, :58, :64) | equal, equal; the three definition blocks equal | frozen -> **proved** |
| 3 | 436 | R281 (b) | `span_confined_two_parts` | `Proofs/General/Span.lean:1459` | equal, equal | frozen -> **proved** |
| 4 | 386 | R263 | `joinedRods_toMatrix` (R6G-02, module title) | `Proofs/General/ScaleRods.lean:62` | equal (unchanged) | proved -> **reviewed** |
| 5 | 387 | R263 | `joinedRods_heldMetric` (R6G-01, docstring) | `Proofs/General/ScaleRods.lean:173` (was :171) | equal (unchanged) | proved -> **reviewed** |

Row 373 (`joinedRods_det`, `ScaleRods.lean:104`) keeps its hash (checked) and its state. The rows' new states, in the fields of LEAN-WRITER-6G's: `reviews\LEAN-WRITER-7G_work\rows.json` (made by `make_rows.py`). Hash check: `check_hashes.py` runs `tools\freeze_hash.py` as a program (full and `--v1`) on the three root files, and reads each definition block of `eps`, `vel`, `shell` against FROZEN.json: 12 entries, ALL EQUAL (`check_hashes_out.txt`, `check_hashes_root.json`).

### Row 434, R266 (b): WRITE, done

`Proofs.General.ClockExists`, a new module (imports Mathlib and `Proofs.FieldEquations.CurvatureForm`, as card (b) step 1). The card's four pseudo-code steps stand word for word in the docstring; the proof follows them: step 2 (`contDiffOn_det`, `contDiffOn_adjugate`, `contDiffOn_inv_entry`, `contDiffOn_pd3`, Mathlib `ContDiffOn.sqrt` on `det h > 0` from `Matrix.PosDef.det_pos`), step 3 (`continuousOn_pd3`, `continuousOn_finsetSum`), step 4 (`ContinuousOn.div`, `ContinuousOn.congr`). One point: **`hC : C ≠ 0` is not used by the proof** (the conclusion holds without it); the frozen text carries it, nothing is dropped, and the docstring says so (the proof references it once, so that no unused-variable warning stands). R266 (a) `clock_rate_exists` is not in the module: it is not frozen (CHECK-FREEZE-7, DO NOT FREEZE: Mathlib gap of size L), as the plan says.

### Rows 435 and 436, R281 (a) and (b): WRITE, done

`Proofs.General.Span`, a new module (imports Mathlib and `Proofs.General.Scale` for `exists_across`), 1649 lines, 39 declarations: the three frozen definitions, the two frozen theorems and 34 steps of mathematics, each with a docstring. Proved first in scratch (`gemini_scratch\lean_writer_7g\SP.lean`), then generated into the root by `make_span.py` (proof text unchanged; header, namespace, docstrings from `span_docstrings.txt`, the axioms section). The boost identities were checked first with sympy (`gemini_scratch\lean_writer_7g\py\boost_check.py`: all six differences 0).

Both cards' pseudo code stands word for word in the docstrings. **(b) follows its three steps.** **(a) does not follow every step word for word; for the card's update (the project manager's):**
1. Step 1: `Proofs/General/AtOnce.lean` is not imported (neither statement nor proof uses it; FROZEN.json's module field names `import Mathlib`); `Scale.lean` is imported for `exists_across`.
2. Step 3 (analyticity on the whole shell, DERIVE-SPAN 4.2) is not used. The proof works at one point `p1` of the open part and needs constancy only on each pair's sphere through `p1`: along every circle of that sphere the cleared value is a polynomial in the circle's parameter vanishing near the base, so it vanishes on the whole sphere (`circle_ext`, `sphere_ext`, Mathlib `Polynomial.eq_zero_of_infinite_isRoot`). No analyticity, no connectedness of the shell.
3. Step 4 (the construction of `p*`, DERIVE-SPAN 4.5's dimension argument) is replaced by `exists_good_pair`: inside the open part, a point with a pair of different velocities whose momentum is not zero (if the first such pair has zero momentum, `n = 2` would force `P = 0`, so a third part exists, and one of three turns of the pair on its sphere gives the good pair). Every other part is reached from that pair by `pair_moving` or `pair_zero` (each other part's velocity differs from one of the pair's).
4. Steps 5 and 6: `pair_moving` (Lemma S2). The outcome `out2` is `fwd`, the change of readings written without `V̂` (so it holds at zero momentum too), with the base state's own parameters from the inverse change `inv_boost`; the two values of `s` are `0` and `3/5`; the degree-two identity along the motion is extended to every value and read at the two poles, in place of the linear system.

**Stronger than frozen, available:** the proof of (a) uses neither `hOut` nor `hpb`: the span is full for every outcome set that holds an open part of the conserved set and for every `pb`. The frozen text carries both (nothing dropped; said in the docstring).

Members of the classes (FROZEN.json `check_member`), in the docstrings: (a) `E = ℝ²`, `n = 3`, `C = 1`, rest amounts `3/4`, `P = 0`, momenta `(x, −x, 0)`, `‖x‖ = 1`, `Etot = 13/4`; (b) the same with two parts, `Etot = 5/2`. Gate lines G1 to G8 in the docstrings (from CHECK-FREEZE-7 and CHECK-HOLD-G); G8: N = 1 each, S = W = T = 0.

### R6G-01 and R6G-02: done (comments only)

Applied with the exact old and new text of `REV-LEAN-6G.json` to `Proofs/General/ScaleRods.lean`: R6G-02 the module title ("in every orthonormal basis"); R6G-01 the docstring of `joinedRods_heldMetric` ("At `Γ = 0` only the right side divides ..."). Hashes of rows 373, 386, 387 recompute equal. R6G-03 (the card text) is the project manager's, not done here.

## 2. Builds, kernel checker, axioms, Proofs.lean

- History copies first: `GR\project\history\lean_before_LEAN-WRITER-7G_2026-12-07\` (ScaleRods.lean, Proofs.lean; `SHA256_BEFORE.txt`). The two new modules had no file before.
- `lake build Proofs.General.ClockExists Proofs.General.Span` 04:51:12 to 04:51:53, exit 0; after the last change to Span (two unused polynomial lemmas dropped, the polynomial written out), `lake build Proofs.General.Span` 04:53, exit 0; `lake build Proofs.General.ScaleRods` 04:53:48 to 04:54:13, exit 0. No importer of these modules but `Proofs.lean` (searched). Build lines: `build_lines_round1.txt`, `build_lines_span.txt`, `build_lines_scalerods.txt`. Warnings left: the header linter ("Copyright too short", every file of the root has it) and lines over 100 characters (mostly the cards' pseudo code, kept word for word on one line each); no error, no `sorry`.
- `lake env leanchecker -v` on each: ClockExists 04:54:18 to 04:54:44, Span 04:54:44 to 04:55:08, ScaleRods 04:55:08 to 04:55:30, each exit 0, replayed (`leanchecker_run.txt`).
- `#print axioms`: every theorem of the two new modules and the three of ScaleRods: `propext`, `Classical.choice`, `Quot.sound` only (`axioms_output.txt`, with a final check from a scratch file importing the three built modules).
- `Proofs.lean`: `import Proofs.General.ClockExists` and `import Proofs.General.Span` added at the end; `lake env lean Proofs.lean` 04:55:35 to 04:55:44, exit 0, no output.
- Checks on the three files (`checks_output.txt`): check_words 0 in our own sentences (one "chain rule" reworded); check_numbers FAILED 0 on the new files (ScaleRods' VALUE 1 is the false reading of the frozen `L = 1 + …` that LEAN-WRITER-6G reported); check_L REGION 0.
- sha256 after: ClockExists.lean `3195487d…5371`; Span.lean `5d5013fe…83a1`; ScaleRods.lean `15f5e31c…565f`; Proofs.lean `c546e553…b9a7` (full values in the state file).

## 3. Names against the cards

All three statement names are the cards' and the plan's. New helper names (not on any card): those listed in Span.lean's module docstring and ClockExists.lean's; `fwd` stands for the card's `out2`.

## 4. For the project manager

1. The card updates of section 1 (R281 (a), steps 1, 3, 4, 5, 6 followed in another form), and R6G-03.
2. Whether a later row should state R281 (a) without `hOut` and `hpb` (stronger; proved by the same proof).
3. Physics derivations (T6) for the two new modules are next.

For Codex: none. For the author: none (no question; no result reads against the author's words; no premise added: COL-OPEN and SA-5 stand as the frozen hypotheses and definitions, labelled in the docstrings).

## 5. Premises and laws

Row 434: law (P) carried as the statement's equation (DERIVED in Document 6 on H-P, HINT; the law of gravity at infinite distance, OBSERVED, in its derivation); the proof adds none. Rows 435, 436: SA-5 (IMPORT reduced to its anchors) in `eps`, `vel`, `fwd`; `shell` (DERIVED, A3.4 and A3.1 with D7); COL-OPEN (HYPOTHESIS, `hopen`); `pb` (DEFINITION). Unreviewed laws or imports added by this writer: none.

Reading done: the brief's files whole where short (cards, PROOF_GATE, T4/T2, PRE_PROOF_GATE's last section, THEORY_COMMON); DERIVE-SPAN sections 2 to 4 and 7; FROZEN.json rows 434 to 436 only; REV-LEAN-6G's corrections only.
