# TOOLS-4 · hand-back: the number check's toy boxes, and verify_codex_lean.py's comments

**State: DONE.** Sunday 6 December 2026, 05:02 to 05:38 PST (by `date`), on the 2026 Laptop. No sub-agent. Not opened: any Downloads folder, FROZEN.json for writing (read only, section 4), any rule, hook, config, SPEC or derivation for writing. Python always as `python -I -B -X utf8`.

GR = `GR\`; TR = `GR\theory_repo\`; WORK = `TR\reviews\TOOLS-4_work\`.

**For the project manager, one action:** rows 53, 73 and 75 now pass `verify_codex_lean.py` on their own lines, on the proving files and on the placed copies (section 4). Promote them to `verified` if you agree. Their state in FROZEN.json is `placed` (LEAN-WRITER-2), `verified` is empty, and `verify_codex_lean` still holds FREEZE-MERGE-2's note "not passed on the row's lines: forbidden tokens: ['sorry']". I did not edit FROZEN.json.

---

## 1. Files

| File | What |
|---|---|
| `GR\project\tools\check_numbers.py` | **Fixed.** The number check is in `project\tools`, not `TR\tools`. sha256 `f2838afe…baaae8`. |
| `GR\project\tools\check_numbers.py.before_tools4` | Backup, sha256 `f021083d…03ed4`. |
| `TR\tools\verify_codex_lean.py` | **Fixed.** sha256 `f6d15072…eea52c`. |
| `TR\tools\verify_codex_lean.py.before_tools4` | Backup, sha256 `783662e9…2c5c`. |
| `TR\tools\check_numbers_tests.py` and `TR\tools\check_numbers_fixtures\` (10 fixtures) | New. They import the tool from `GR\project\tools`. |
| `TR\tools\verify_codex_lean_tests.py` and `TR\tools\verify_codex_lean_fixtures\` (11 fixtures) | New. |
| WORK | `check_numbers.diff`, `verify_codex_lean.diff`; the comparison scripts with their outputs (`compare_numbers.py`, `compare_verify.py`, `skipped_tokens.py`, `toy_boxes_everywhere.py`, `toy_spans.py`, `old_on_fixtures.py`); the test outputs, `baseline\*_before.txt` and `*_after.txt`. |

`catalog_tests.py` rewrites `TR\catalog\TEST_REPORT.md` each time it runs. I kept the original and restored it after each run, so the file is unchanged. The runs' reports are in `WORK\baseline\`.

---

## 2. `check_numbers.py`: where a toy box ends (diff: `WORK\check_numbers.diff`, 117 lines changed)

**The defect (FIX-DERIVE-JOIN).** For Markdown and text, the old tool turned "toy" on at any line holding `TOY CALCULATION`. It turned it off only at a line matching `^(\d+(\.\d+)*\s|[A-Z][a-z]+ \d|Figure|Table|Appendix|Section)`. A Markdown heading begins with `#`, so it never matched, and a mention inside a sentence switched the rest of the file off. HTML was right: there a box is the `<div class="toy">` block.

**The change.**
- Added `TOY_MARK`, `TOY_LABEL`, `TOY_END` (the old ending line, kept), the `MD_*` and `LEAN_*` patterns, `md_shape(lines)` and `md_toy_lines(lines)`.
- `audit()` now takes Markdown and text toy lines from `md_toy_lines`.
- The module docstring states the rule.
- HTML is unchanged. For Lean, a statement is TOY only if it holds the words itself; before, every later statement was TOY too.
- Module names other scripts import are unchanged: `APPROX`, `CHOICE`, `VALUE`, `ALLOW`, `quote_spans`, `audit`, `toy_lines`.

**The rule, from how the derivations write their boxes:**
- **Where a box opens.** A box opens only where the words head their line. Nothing may stand before them but marks, numbers and capitals (`> **TOY CALCULATION`, `**WORKED EXAMPLE · TOY CALCULATION`, `/-- TOY CALCULATION`, `"""TOY CALCULATION`), or a one- or two-word label (`Part C.`, `(h)`). A heading that holds the words anywhere also opens one. A mention inside a sentence opens no box, for example DERIVE-JOIN 5.4's "a TOY CALCULATION, not load bearing, in the check".
- **Where a box ends**, by its form:
  - inside a fenced code block: at the fence's close. A Lean docstring headed by the words inside a fence covers only its own declaration (CODEX_REPLY.md, DRAFT_REPLY.md);
  - in a block quote: where the quote ends (MOMENTUM_GENERAL, RULERS_FROM_CYCLES, PART_A/B);
  - at a heading: before the next heading of its level or higher (ODDS_GENERAL 5.8, CHECK-ODDS 2.3);
  - in a list item: at the next item or a blank line;
  - plain paragraphs: before the next heading, a `---` rule, or an ending line such as "Box 2 ends here" (ATONCE_GENERAL, ATONCE_SUPPLEMENT, CE_I between its rules, PAST-ZERO-2).
- **Nesting.** Nested and adjacent boxes are each found, and their lines are joined.

**Effect on the corpus** (`WORK\compare_numbers_output.txt`: the old and new tools on every file of GR that holds the words or a toy div; 340 files):
- HTML: 137 of 137 unchanged. Lean: 2 of 2 unchanged.
- Markdown and text: 173 changed.
- **Newly set apart.** Only in `cosmo-closure\derive\PART_A_RECOVERY.md`: 41 VALUE and 146 NUMERAL hits that lie inside its two toy fences (the toy script's printed output, headed "TOY CALCULATION", and the toy script itself). The old switch had turned off partway through them.
- **Newly checked.** 2004 APPROX, CHOICE and VALUE hits that the old switch had hidden after a mention or past a Markdown heading. Most are in SPECs and reviews that mention the words.
- **DERIVE-JOIN.md:** the fixed tool finds no toy box and gives every hit exactly as FIX-DERIVE-JOIN's wrapper did (CHOICE 79, VALUE 17; same groups, hit for hit). The wrapper is no longer needed.
- **Every box found, with its first and last line:** `WORK\toy_spans_derivations.txt` and `WORK\toy_boxes_everywhere.txt` (51 files with a box, 150 with mentions only). I read each ending against its file. Each ends where its author's form ends it.

**For the derivations' owners (not changed by me; derivations are outside my brief):** failures the old tool hid now show.

| Derivation | APPROX | CHOICE | VALUE | What was hidden |
|---|---|---|---|---|
| `momentum\derive\MOMENTUM_GENERAL.md` | 0 → 1 | 22 → 85 | 10 → 21 | A mention on line 14 hid lines 14 to 322. The APPROX is "no approximation", a negation. |
| `wf-born-rule\derive\ODDS_GENERAL.md` | — | 13 → 16 | 15 → 16 | The premise table after 5.8. |
| `cosmo-closure\derive\PART_B_CLOSURE.md` | — | — | 12 → 18 | Text after its quote box. |
| `cosmo-closure\derive\PART_A_RECOVERY.md` | — | — | 114 → 103 | Toy fences now set apart; `source_checks.py` output and script, and the premise table, now checked. |

Each hit is for a reader, as the tool's docstring says. I did not judge them.

---

## 3. `verify_codex_lean.py`: the forbidden-token scan skips comments (diff: `WORK\verify_codex_lean.diff`, 67 lines changed)

**The change.**
- New `code_only(text)`. It blanks every comment and docstring to spaces and keeps every newline, so lines and columns do not move. It blanks `--` to the end of the line, and `/- … -/` with `/-- … -/` and `/-! … -/`, nested to any depth as Lean's reader nests them.
- `main()` runs the same `BAD` pattern on `code_only(rt)` instead of `rt`.
- The docstring says so.
- Nothing else changed: the theorem comparison, the `def` comparison, `TOP`, `BAD`, `defs`, and the output lines and their format.

**Literals.**
- String literals (with escapes), raw strings `r"…"` and `r#"…"#`, character literals such as `'"'`, and names in guillemets `«a--b»` are read as code. A `--` or `/-` inside one opens no comment.
- **A string literal holding the word:** Lean statements can hold strings (`theorem s_len : "sorry".length = 5`). The tool **flags it**, as before. A string's text is code, and the tool does not try to tell a string from an interpolation hole (`s!"{sorry}"`, which is a real `sorry`). A reader looks at it.
- A block comment that is never closed is not skipped. The file would not compile, and the scan stays on the safe side.

**Two consequences, both stricter or cosmetic:**
- An `axiom` declaration on the same line as a docstring before it (`/-- doc -/ axiom bad : False`) is now found. The old tool passed it, because its line-anchored `^\s*axiom\s` saw the docstring first.
- The printed match for such an `axiom` carries the blanked whitespace before it (`['\n      …axiom ']`). The old tool printed matches the same way.

**Effect.**
- On the 25 pairs FREEZE-MERGE-2 and LEAN-WRITER-2 ran, plus freeze_hash_tests' 3 (`WORK\compare_verify_output.txt`), the theorem and def lines are identical before and after, 25 of 25. Only the forbidden-token line changed, on 4 files, from `['sorry']` to `none`:
  - `TestEnergyColour.lean`
  - `GrainPremise.lean`
  - `TestGP3.lean`
  - `TestGrainTheGrain.lean`
- Across all 3643 `.lean` files under `LEAN\patterns`, `patterns_codex2` and TR (no `.lake`), `code_only` kept the length and every newline in 3643 of 3643. 308 tokens are now skipped (`WORK\skipped_tokens.txt`, each with file, line and text). I read every non-`sorry` line and every distinct `sorry` line. All are prose in comments or docstrings: "No `sorry`", "every proof is `sorry`", "admit" as a verb, "axiom A3.2 …" opening a docstring line, a `sorry` in a proof template inside a comment block of `PastZero.lean`. No token went from code to skipped.

---

## 4. The three FROZEN rows (FREEZE-MERGE-2 section 5: rows 53, 73, 75)

Each row is read on its own lines: its theorem line, each `def` of `file_frozen` its statement uses, and the forbidden-token line (FREEZE-MERGE-2's rule). The whole-file RESULT stays FAIL because of other rows' lines, as before.

| Row | Name | File | Before | After |
|---|---|---|---|---|
| 53 | `modes_unbounded_near_one_mode` | `patterns_codex2\derive_grain\GrainPremise.lean` (proving file) | SAME theorem; forbidden `['sorry']` → FAIL | SAME theorem; forbidden none → **PASS** |
| 53 | | `patterns\Patterns\Round2\GranularityTheGrain.lean` (placed) | SAME; none → PASS | SAME; none → **PASS** |
| 73 | `closed_cycle_lattice_loop` | `patterns_codex2\check_freeze_round2\TestEnergyColour.lean` (proving file) | SAME theorem; `['sorry']` → FAIL | SAME theorem; none → **PASS** |
| 73 | | `Round2\SpaceColour.lean` (placed) | SAME; none → PASS | SAME; none → **PASS** |
| 75 | `c3x_f_fails_below` | `TestEnergyColour.lean` (proving file) | SAME theorem, SAME def cq, SAME def kx; `['sorry']` → FAIL | same SAMEs; none → **PASS** |
| 75 | | `Round2\AttrAmountOfEnergy.lean` (placed) | SAMEs; none → PASS | SAMEs; none → **PASS** |

Frozen files: `freeze_cores\Round2_GrainCore.lean` (row 53) and `reviews\CHECK-FREEZE-ROUND2_work\lean\Replacements_Mathlib.lean` (rows 73, 75).

**To promote to `verified`, your decision:** rows **53, 73, 75**.

Rows 46, 54, 55, 56 and 57 lose their `['sorry']` too (their files are among the four in section 3). They still fail on the name match, the reason FREEZE-MERGE-2 gave, so they are not listed.

---

## 5. Tests and their results

**Existing tests in `TR\tools`.** Run before the change and after the final change:
- `freeze_hash_tests.py`: exit 0, PASS (0 failures). Its output is identical before and after, including its three `verify_codex_lean.py` PASS lines.
- `plan_status_tests.py`: exit 0, 0 failed. Output identical.
- `catalog_tests.py`: exit 0. Output identical before and after, and so is the TEST_REPORT it writes. Its tests 3 and 4 print `"passed": false` both before and after. That comes from the catalog's data, not from these tools.

**`check_numbers_tests.py`: 30 of 30 ok.**
- Toy lines exact, every "checked" line failed and not set apart, and no failure inside a box, for each of:
  - a heading box with a deeper heading inside;
  - a quote box;
  - a fence box, and a Lean docstring box inside a ```lean fence;
  - a mention (no box);
  - nested boxes (a toy section holding a quote box and a fence box, going on after them);
  - adjacent boxes (two plain boxes ended by "Box 2 ends here", two quote boxes in one quote, a box between `---` rules, a list item);
  - a script output with a `Part C.` box and a trailing-tag mention.
- HTML boxes as before. A Lean statement holding the words set apart, and the next one checked.
- The command line exits 0 and 1 as it should.
- The old tool on the same fixtures (`WORK\old_on_fixtures.txt`) hides the checked lines in 8 of the 9 Markdown and text fixtures, and sets apart the second Lean statement.

**`verify_codex_lean_tests.py`: 12 of 12 ok.**
1. A docstring saying "No `sorry`", with the other words in comments: PASS.
2. A real `sorry` in a proof, under docstrings saying "No `sorry`.": **FAIL**, one `sorry`.
3. `sorry` inside nested comments, before the outer close: PASS.
4. A real `sorry` right after a nested comment closes: FAIL.
5. A string literal `"sorry"` in a statement: SAME, flagged, FAIL.
6. `"--"`, `"/-"`, `'"'`, `r"C:\"`, `r#"…"#` and `«a--b»` open no comment: all five real `sorry` found.
7. An axiom after a docstring on the same line: FAIL.
8. A changed `def`: DIFFERS, so the other checks are untouched.
9. An unclosed comment is not skipped.
10. `code_only` keeps the length and every newline, plus two exact-output checks.

The old tool on these fixtures fails 1 and 3, misses 7, and over-counts 2, 4 and 6 (it counts the words in docstrings).

## 6. Notes

- The brief placed the number check in `TR\tools`. It lives in `GR\project\tools`, and I fixed it there. Its tests sit in `TR\tools` as the brief asked, and import it from there.
- FIX-DERIVE-JOIN's wrapper (`TR\reviews\FIX-DERIVE-JOIN_work\numbers_without_toy_switch.py`) is no longer needed. Left as it was.
- The `.before_tools4` backups can go once you are satisfied. The comparison scripts in WORK read them.

**Finished** 05:38 PST, Sunday 6 December 2026, by `date`. The final run of all five test files in `TR\tools` ended at 05:37 PST. All exited 0. The three existing ones gave output identical to the baseline. `TR\catalog\TEST_REPORT.md` was restored, and its sha256 equals the original's (`ee98efd5…c41a`).
