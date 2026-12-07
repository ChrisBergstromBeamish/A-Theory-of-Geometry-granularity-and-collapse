**State: DONE, Mon 7 December 2026, 05:22 to 05:34 PST (by `date`), on the 2026 Laptop. Next: the project manager's items in section 7.** FIX-LEAN-7G, the one Lean writer of the gr root `LEAN\gemini` for this task. THEORY_COMMON read; its read-first list read (PREMISE_RULE, PROOF_GATE, the Iron Man protocol, WORDS and the Words of COMMON_RULES, the article template's opening); GR_PROMPT.md read. Work folder: `reviews\FIX-LEAN-7G_work\`.

# FIX-LEAN-7G · hand-back

Read: `specs\THEORY_COMMON.md` and its list; `reviews\REV-LEAN-7G.md` whole and `.json` whole; `gemini_scratch\rev_7g\corrections_7g.json` whole, `apply_check_7g.py` and the card check of `check_7g.py`; `reviews\FIX-LEAN-5G_HANDBACK.md` and its `apply_fix.py`, `frozen_update.py`, `axioms_fix.py`, run logs; `reviews\LEAN-WRITER-7G_HANDBACK.md` and its `check_hashes.py`; the card `proof_cards\R281_SPAN.md`; FROZEN.json rows 373, 386, 387, 434 to 436 (by script); the corrected docstring of row 434 in place. About 40,000 words in all.

## 0. In brief

- **Corrections: all applied, 14 items (R7G-01 to R7G-06, R7G-07a to g, R7G-08), exactly as written in `corrections_7g.json`.** Each old text was found exactly once. None weakens a statement (section 6).
- **The results match the review's tests byte for byte.** Each corrected file equals the reviewer's tested copy: `ClockExists.lean`, `Span_with08.lean` and `R281_SPAN.md` in `rev_7g\corrected\`.
- **The Lean code is unchanged.** Once comments are removed, both Lean files are the same as before. Every declaration name is the same, and so is every statement hash (full and v1).
- **Build:** `lake build` of the two named modules only, exit 0.
- **Kernel checker:** `leanchecker` exit 0 on each module.
- **Axioms:** `#print axioms` on all 49 declarations of the two modules gives `[propext, Classical.choice, Quot.sound]` for 49 of 49. That includes the three changed theorems.
- **Hashes:** `tools\freeze_hash.py` was run as a program. 6 of 6 frozen statements are equal to their FROZEN.json rows on `sha256_full`, on v1 and on text. The 6 definition blocks (`eps`, `vel`, `shell`, for rows 435 and 436) are equal too.
- **FROZEN.json:** backed up to `plan\FROZEN.before_rev7g.json`. Rows 434, 435 and 436 moved from `proved` to **`reviewed`**. Rows 373, 386 and 387 were already `reviewed`, as the review expects, and stay unchanged. Every other row is unchanged, and the file keeps indent 1 and still parses.
- **Not acted on:** N7G-1 and N7G-2.

## 1. The history copies (`FIX-LEAN-7G_work\make_history.py`)

The copies are in `GR\project\history\lean_before_FIX-LEAN-7G_2026-12-07\`, with paths under the root and a `SHA256_BEFORE.txt`. They were taken at 05:24, before any change:
- `Proofs/General/ClockExists.lean` (`3195487d…5371`);
- `Proofs/General/Span.lean` (`5d5013fe…83a1`);
- the card `theory_repo/proof_cards/R281_SPAN.md` (`81c65ea9…1d0f`).

The two Lean sums equal REV-LEAN-7G's `root_files_sha256_at_end`, so nothing changed between the review and this fix. FROZEN.json's sha256 (`b7a6a335…120c`) also equals the one the review read.

## 2. The corrections (`FIX-LEAN-7G_work\apply_fix.py`, output `apply_fix_out.json`)

One program applies the corrections from the history copies, so a second run gives the same bytes. Its checks are listed in its docstring. All of them passed:
- each old text occurs exactly once;
- in every Lean edit, the comment delimiters `/-` and `-/` occur as often in the new text as in the old;
- the code with comments removed (`freeze_hash.py`'s own scanner) is unchanged;
- every declaration name, and every statement hash (full and v1), is unchanged;
- card part (a)'s name, inputs, output and anchor are unchanged, and so is part (b) to the end of the file;
- the card has 7 steps before and after, and exactly steps 1, 3, 4, 5 and 6 change;
- in the corrected `Span.lean`, the card's new part (a) steps stand word for word, as one block in order, and so does card (b)'s line;
- card R266 (b)'s four steps stand so in the corrected `ClockExists.lean`;
- the files keep LF line endings and UTF-8 without BOM;
- the bytes equal the reviewer's tested copies.

R7G-08 was applied together with R7G-07, as the brief says.

| Id | Applied | File | Lines before → after the fix |
|---|---|---|---|
| R7G-01 | yes | `LEAN\gemini\Proofs\General\ClockExists.lean` (module header: "Six lemmas of mathematics, for steps 2 and 3 …") | 18 → 18 |
| R7G-02 | yes | ClockExists.lean (module header: the "Physics item 8" paragraph, DERIVE-CLOCK-EXIST point (c): E1 and E3, the burden on them, the observation that could decide; CE-2 (iii) carried, CE-1, CE-3, CE-4 not in Lean yet; no causal boundary placed) | after 26 → 28 to 57 |
| R7G-03 | yes | ClockExists.lean (docstring of `clock_class_needs_continuous_density`: pointer to the header; it carries CE-2 (iii), not point (c)'s zero clock rate) | 137–138 → 171–175 |
| R7G-04 | yes | ClockExists.lean (same docstring, Inputs: card (b) reads "C ≠ 0, G ≠ 0"; the frozen `0 < G` is narrower; the proof needs only `G ≠ 0`; N7G-1 named) | 128–130 → 159–164 |
| R7G-05 | yes | `LEAN\gemini\Proofs\General\Span.lean` (module header: the "Physics item 8" paragraph, DERIVE-SPAN section 7; COL-OPEN new against COL; the observation; the burden) | after 35 → 37 to 51 |
| R7G-06 | yes | Span.lean (docstring of `span_every_direction`: the card's `Pi.single` qualifier restored) | 1272–1273 → 1288–1290 |
| R7G-07a | yes | `TR\proof_cards\R281_SPAN.md` (the "Change, round 7" line) | after 7 → 9 |
| R7G-07b | yes | R281_SPAN.md, step 1 | 29 → 31 |
| R7G-07c | yes | R281_SPAN.md, step 3 | 31 → 33 |
| R7G-07d | yes | R281_SPAN.md, step 4 | 32 → 34 |
| R7G-07e | yes | R281_SPAN.md, step 5 | 33 → 35 |
| R7G-07f | yes | R281_SPAN.md, step 6 | 34 → 36 |
| R7G-07g | yes | R281_SPAN.md, the Mathlib lemmas line | 37 → 39 |
| R7G-08 | yes (with R7G-07) | Span.lean (docstring of `span_every_direction`: the pseudo code takes the new card steps word for word; the list of departures becomes one sentence on what the steps read before) | 1294–1323 → 1311–1325 |

The files after the fix:

| File | sha256 before | sha256 after | Lines |
|---|---|---|---|
| ClockExists.lean | `3195487d35167f7811d6a244d71c92d75abc161a46602279d80c56d678ed5371` | `a3687ad30fceebe6857790c4f57cb90ad42294cce5eaf18b077cc30f8c2c6ebb` | 208 → 245 |
| Span.lean | `5d5013fe1f94a0baffe831ad25603ad675a224ec770de0abe84785916a9d83a1` | `5922a67a72c27f0c99c967245f9e741ef9bffc8c957ece591b7c03a1cb9455c1` | 1649 → 1651 |
| proof_cards\R281_SPAN.md | `81c65ea92243579c75734b638b0fc9117c5f01e4ddff41904acbd58b987c1d0f` | `7fc5449556aaf37893788cdcfd2a9f181fe4daae34ac6a12bc64c7ec7f369ab4` | 61 → 63 |

Not changed: `ScaleRods.lean` (`15f5e31c…565f`) and `Proofs.lean` (`c546e553…b9a7`; its two imports were already there).

## 3. Build, kernel checker, axioms

- **Imports first.** `lake build --no-build` of the two modules and of the two modules they import (`Proofs.FieldEquations.CurvatureForm`, `Proofs.General.Scale`) gave "All targets up-to-date", exit 0 (05:25 to 05:28). No module but `Proofs.lean` imports ClockExists or Span (searched), so nothing else needed a rebuild.
- **Build.** `lake build --log-level=error Proofs.General.ClockExists Proofs.General.Span` ran 05:28:39 to 05:29:13. It built those two only and exited 0 (`build_run.txt`). The whole root was not built.
- **Kernel checker.** `lake env leanchecker -v` printed "replaying" and exited 0 for each module (`leanchecker_run.txt`):
  - ClockExists: 05:29:19 to 05:29:51;
  - Span: 05:29:51 to 05:30:13.
- **Axioms.** `axioms_fix.py` wrote `Axioms7G_fix.lean` with every declaration of the two files: 5 theorems, 38 lemmas and 6 definitions. There is no `private` declaration. Its finder agrees with `freeze_hash.py`'s for theorems and lemmas. It was compiled with `lake env lean` in the root (exit 0, 05:30:44) (`axioms_output.txt`, `axioms_check.json`).
  - **49 of 49 print exactly `[propext, Classical.choice, Quot.sound]`.** There is no `sorryAx` and no error.
  - The three changed theorems are among them: `clock_class_needs_continuous_density`, `span_every_direction` and `span_confined_two_parts`.
  - The first parse missed `norm_eq_of_sq_eq'` because of the prime in its name. The parser was fixed, and the same log was re-read.

## 4. The hashes (`FIX-LEAN-7G_work\frozen_update.py`, output `frozen_update_out.json`)

`tools\freeze_hash.py` was run as a program (`--json`, and `--json --v1`) on each corrected file. The rows to confirm were also checked on ScaleRods, which is unchanged. Each statement was compared with its one live FROZEN.json row of the same module. No row of another module carries any of these names.

| Row | Statement | File:line now | sha256_full (file = row) | v1 (file = row) | Text |
|---|---|---|---|---|---|
| 434 | `clock_class_needs_continuous_density` | ClockExists.lean:197 | `a47664418090845e7496d5bcddb9fb74c24f04e37c858cf7a505931329f80333` equal | equal | equal |
| 435 | `span_every_direction` | Span.lean:1336 | `f52a17ece75a9c040b4920a725e71ba3fcf9041155287b9ffdbb3d4cf8918439` equal | equal | equal |
| 436 | `span_confined_two_parts` | Span.lean:1461 | `4d7f2f0846302563e1434520a4be2b69a7e55da28624e42b8f17466b6c18eace` equal | equal | equal |
| 373 | `joinedRods_det` | ScaleRods.lean:104 (unchanged file) | `d2fe9a9d3129cf1044bf2c153a9105b211b200c047a4b24f331cdcd765e8a6cd` equal | equal | equal |
| 386 | `joinedRods_toMatrix` | ScaleRods.lean:62 (unchanged file) | `aa8a463b446b455feaacf29dd89d95cf8ef49daddb84d41f749d474f76684c81` equal | equal | equal |
| 387 | `joinedRods_heldMetric` | ScaleRods.lean:173 (unchanged file) | `5dcec17863790b810aeabd3deb733225a1a953138eaf77c6ae69db23a261182b` equal | equal | equal |
| 435, 436 | definitions `eps`, `vel`, `shell` (block from keyword to end of body) | Span.lean | `145d3b6e…a262`, `0b997914…85df`, `ad254c89…c4cd` equal (6 of 6) | — | found once each |

No hash moved.

## 5. FROZEN.json (`frozen_update.py --write` at 05:32; checked by `verify_frozen.py`, output `verify_frozen_out.json`)

- **Backup.** `plan\FROZEN.before_rev7g.json` is byte for byte the file before (sha256 `b7a6a3358ff17d2055cc7c050ab6bfbb556e385aac2ff6710dbdadeb8dfd120c`).
- **After.** sha256 `dd252f1f22d79cc98f96f735bb5c87429a377601c87d7c5df682fe815ce8cb1e`.
- **The fresh-process check** found:
  - the file parses;
  - it is `json.dumps(ensure_ascii=False, indent=1)` plus a newline of itself, so indent 1 is kept, with LF and no BOM;
  - it has 442 rows, the same top-level keys and the same `_how_to_read`;
  - **only rows 434, 435 and 436 differ from the backup.** In each, name, statement, `sha256` and `sha256_full` are unchanged. Only `state`, `reviewed`, `file_placed` and `placed_note` changed.
- **States.** Before: reviewed 264, proved 64, placed 44, frozen 39, verified 28, replaced 3. After: reviewed 267, proved 61, with the others unchanged.

| Row | Name | Before | After | Fields |
|---|---|---|---|---|
| 434 (R266 (b)) | `clock_class_needs_continuous_density` | proved | **reviewed** | `reviewed` (REV-LEAN-7G verdict REVIEWED AFTER CORRECTION; R7G-01 to R7G-04 applied; the checks of sections 2 to 4; N7G-1 and N7G-2 not acted on); `file_placed` `ClockExists.lean:160` → `:197`; `placed_note` "line moved 160 -> 197 by FIX-LEAN-7G …" (the form of row 373's) |
| 435 (R281 (a)) | `span_every_direction` | proved | **reviewed** | the same; corrections R7G-05, R7G-06, R7G-07a to g (the card), R7G-08; `Span.lean:1334` → `:1336` |
| 436 (R281 (b)) | `span_confined_two_parts` | proved | **reviewed** | the same; correction R7G-05 (the shared header); `Span.lean:1459` → `:1461` |
| 373, 386, 387 (R263; R6G-01, R6G-02) | `joinedRods_det`, `joinedRods_toMatrix`, `joinedRods_heldMetric` | reviewed | **reviewed, unchanged** | The review marks them REVIEWED and says they "stay `reviewed`". Their state is the one it expects, so nothing needed setting. Their hashes recompute equal (section 4). |
| — (`Proofs.lean`, REVIEWED) | — | — | — | It has no FROZEN.json row. The file is unchanged. |

**Where I went beyond "set the state".** I brought each changed row's `file_placed` to the line where its theorem now stands, and added a `placed_note`. The comment corrections had moved the lines, and row 373's `placed_note` is the precedent for this. Each row's identity fields and hashes are unchanged.

## 6. Physics items 7 to 9, the proof gate, the checks

- **Physics item 9 (no watering down).** No correction weakens a statement. The code is byte-equal once comments are removed, and every statement hash is unchanged.
  - R7G-02 and R7G-03 restore a result the docstring had left out (DERIVE-CLOCK-EXIST point (c), with the burden on E1 and E3).
  - R7G-04 states that the frozen `0 < G` is narrower than the card.
  - R7G-05 adds the premise under test, the observation that could decide and the burden.
  - R7G-06 narrows one docstring sentence to what the Lean carries: the `hspan` form needs the parts placed in the global index. No statement changes; the review lists it apart as well.
  - R7G-07 and R7G-08 bring the card and the docstring to the proof. The card's inputs, output and part (b) are unchanged (checked).
- **Physics item 7.** I added no premise and no law, and relabelled nothing; the words are the review's. Unreviewed laws or imports this fix rests on: none. The rows already rest on H-P (HINT) through law (P) for 434, and on SA-5 (IMPORT reduced) for 435 and 436, as REV-LEAN-7G lists.
- **Physics item 8.** The two module headers now carry the comparison side's premise as an IMPORT, never a premise here. Each names the observation that could decide and puts the burden on the premise. ClockExists names E1 and E3; Span names the premise that what acts at a moment is fixed a light-time earlier.
- **Proof gate.** No new proof and no new statement (N = S = W = T = 0).
- **check_words.** 0 / 0 / 0 on the three changed files (`checks_output.txt`).
- **check_numbers on the two Lean files.** FAILED 0.
- **check_numbers on the card.** Before: CHOICE 3, VALUE 7. After: CHOICE 3, VALUE 8 (`check_numbers_card_before.txt`, `_after.txt`). The flags that change all sit inside the review's new step text, and each is a false reading:
  - "two poles": the two factors of the cleared denominator, a number the mathematics produces;
  - "F takes one value": F is constant;
  - "n = 2 would give P = 0": the mathematics' exception, inside a case argument;
  - "p1 c + p1 d = 0": a vector equation, where `d` names a part.

  The flags they replace ("two values", "three points", "k = 0.") were of the same kind. I left the text as the review wrote it, as the brief requires.

## 7. For the project manager

1. **N7G-1 (row 434: without `hC`, with `G ≠ 0`) and N7G-2 (row 435: without `hOut` and `hpb`) were not acted on.** They are for freeze round 8, as the brief says. I wrote no `next_round_note`; the review's Lean text is in `REV-LEAN-7G.json` `notes`.
2. **Row 434's `check_against_card` still reads "SAME as card (b)".** REV-LEAN-7G found that it missed the `G` difference. R7G-04 states the difference in the docstring, but the row field is not mine to change under this brief.
3. **R6G-03** (the card text of R263) is not part of this brief and was not touched. LEAN-WRITER-7G left it to you.
4. **`Proofs.lean` is unchanged.** I did not run `lake env lean Proofs.lean`: its imports did not change, and the two modules it gained in round 7 were rebuilt here.

**For the author:** none.

**For Codex:** none.

## 8. Files

- **This hand-back.** `reviews\FIX-LEAN-7G_HANDBACK.md`.
- **Work folder `reviews\FIX-LEAN-7G_work\`:**
  - `make_history.py`;
  - `apply_fix.py`, with `apply_fix_out.json`;
  - `build_run.txt` and `leanchecker_run.txt`;
  - `axioms_fix.py`, `Axioms7G_fix.lean`, `axioms_output.txt` and `axioms_check.json`;
  - `frozen_update.py`, with `frozen_update_out.json`;
  - `verify_frozen.py`, with `verify_frozen_out.json`;
  - `checks_output.txt`, `check_numbers_card_before.txt` and `check_numbers_card_after.txt`.
- **Changed:**
  - `LEAN\gemini\Proofs\General\ClockExists.lean`;
  - `LEAN\gemini\Proofs\General\Span.lean`;
  - `TR\proof_cards\R281_SPAN.md`;
  - `TR\plan\FROZEN.json`;
  - the two modules' build outputs.
- **New:** `TR\plan\FROZEN.before_rev7g.json`, and the history folder of section 1.
- **Not touched:** the patterns root and the Downloads folder.
- **Not done:** no sub-agents, no Codex, no commit and no push.

## Final report

**FIX-LEAN-7G is done.** All 14 items of REV-LEAN-7G were applied exactly as written in `corrections_7g.json`, each old text found once:
- R7G-01 to R7G-04 in ClockExists.lean;
- R7G-05, R7G-06 and R7G-08 in Span.lean;
- R7G-07a to g in `proof_cards\R281_SPAN.md`.

**Checks:**
- Each result equals the reviewer's tested copy byte for byte, and the code with comments removed is unchanged.
- `lake build` of the two modules only: exit 0.
- `leanchecker`: exit 0 on both.
- `#print axioms`: 49 of 49 declarations rest on the three standard axioms.
- `freeze_hash.py`, run as a program: rows 434, 435, 436, 373, 386 and 387 all equal on full hash, v1 and text, and the 6 definition blocks are equal too. No hash moved.

**FROZEN.json:**
- Backed up to `FROZEN.before_rev7g.json`.
- Rows 434, 435 and 436 moved from proved to reviewed, with each `file_placed` brought to its new line.
- Rows 373, 386 and 387 were already reviewed, as the review expects, and are unchanged.
- The file keeps indent 1 and parses, and every other row is unchanged.

**Nothing weakened.** N7G-1 and N7G-2 were not acted on.

**Token estimate:** about 120,000.
