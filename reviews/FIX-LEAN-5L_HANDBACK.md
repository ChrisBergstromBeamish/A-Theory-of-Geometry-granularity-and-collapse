**State: DONE, Sun 6 December 2026, 23:00 PST, to Mon 7 December 2026, 03:54 PST (by `date`; the laptop slept from about 23:36 to 03:13), on the 2026 Laptop. Every correction applied (229 replacements, 83 ids, none skipped, none not found) and the project manager's decisions done; 161 modules built by name, exit 0; leanchecker 161 of 161 exit 0; axioms standard on all 8256 theorems; every frozen hash unchanged but row 132's (removed as decided); FROZEN.json written after FREEZE-MERGE-7. Next: the project manager's items in section 5.** FIX-LEAN-5L, the one Lean writer of the patterns root `LEAN\patterns` for this task. THEORY_COMMON read; its read-first list read (PREMISE_RULE, PROOF_GATE, PHYSICS_IRON_MAN_PROTOCOL, WORDS, COMMON_RULES, the article template); PHYSICS_RULES read. GR_PROMPT.md not needed (every comment text is a review's own, word for word; the one proof change of mine is order mathematics). State file: `reviews\FIX-LEAN-5L_STATE.md`. Work folder: `reviews\FIX-LEAN-5L_work\`.

# FIX-LEAN-5L · hand-back

## 0. In brief

- **Corrections applied, each old text found exactly once, in each review's order and words** (`apply_fix.py`, from the history copies; `apply_out_A.json`, `apply_out_B.json`). **Skipped: none. Not found: none.**
  - REV-LEAN-5L-1: R5L1-01 to -16, all 16 (18 replacements, 11 files).
  - REV-LEAN-5L-2: R5L2-01 to -09 (21 replacements) and R5L2-10 (6: the import of `MinimumScale.PairingShift`; R205's and R210's calls of `pairing_shift_across_occupied`; the private `parallel_pairing_shift` and `share_eq_zero_of_b` removed; the header sentence).
  - REV-LEAN-5L-3: R5L3-01 to -20, all 20 (86 replacements, 13 files; R5L3-20 is `Charge.lean`'s `restSpectrum` docstring).
  - REV-LEAN-5L-4: R5L4-01 to -35, all 35 (96 replacements, 33 files: the 24 new modules; R5L4-28, the two titles without "count"; R5L4-29 to -35 in the nine existing files).
  - REV-LEAN-R475: R475-01, R475-02 (2 replacements; the project manager's addition of 23:15).
  - In all: 229 replacements, 83 ids, 62 files.
- **The project manager's decisions on REV-LEAN-5L-2** (`decisions_src.py` -> `decision_edits.json`; 7 exact edits after the reviews' edits):
  - **PM-D1, PM-D2:** `read_step_motion` (R192, FROZEN index 123) and `share_split_identity` (R376, index 134) are public where they stand (`private ` removed); each docstring names its row and the decision. Both hashes equal; `freeze_hash.py`'s finder now sees them.
  - `boost_d_ge` and `boostStep_back` stay private (no edit).
  - **PM-D3: `least_step_motion`'s proof calls `least_under_comparison`: it fits as a step.** S = the passing steps of P, d = the first observer's measure, d′ = the moving reader's measure of the boosted step, K = γ(1 + |β|) (`read_step_motion` both ways); the moving reader's least step s₁ is the boost of `boostStep n γ (-β) c s₁` (`boostStep_back`). A proof change only; the statement hash is unchanged.
  - **PM-D4:** the comments these make false, made true: R5L2-05's header sentence ("`least_under_comparison` has no caller") now says it is a step of `least_step_motion` and names the two public rows and the two private ones; `least_step_motion`'s docstring no longer says "proof copied unchanged".
- **R475's card step 6 (item 5): not done, listed.** R275 has no Lean in the root (register: HOLD, BLOCKED; no FROZEN row). R473's proof (`Squashed.lean`) works on the ambient operators: its step 2 is the frozen definition (`rw [squashedLaplacian, hR]`), never Hopf coordinates, so a call of `roundLaplacian_eq_hopf_operator` is no step of it. No hash moved.
- **Builds:** phase A, 67 modules by name, exit 0 (23:13 to 23:16); the final build, 161 modules by name (the 62 corrected and every module importing one, less five never built and the library root files), exit 0 (23:23:50 to 23:29:31; 138 rebuilt, 23 already up to date); then `--no-build` on the 161: "All targets up-to-date".
- **Kernel checker:** **161 of 161 exit 0, no message** (`lake env leanchecker <Module>`, three at a time, 23:30:34 to 03:43:16; the laptop slept from about 23:36 to 03:13, so the runs that spanned it read about 13,200 s of wall time; the longest awake run, `Patterns.Spaces.Spin`, 807 s at about 15 GB).
- **Axioms:** every theorem constant of the 161 modules, private steps and auxiliary lemmas included (8256; `Lean.collectAxioms`, the function `#print axioms` calls): **all within propext, Classical.choice, Quot.sound; no sorryAx; no error.** Of the 233 rows the first FROZEN.json write touched (section 4; row 326 among them, later restored): the 225 theorem rows in the 161 modules print exactly the three (`read_step_motion`, `share_split_identity`, `least_step_motion`, `least_under_comparison`, R205, R210 and R475 among them); 3 rows are definitions (R212, R233, R260); 5 rows stand in two modules this fix neither touched nor rebuilt (`CollapseFromObservation.AdmissionLeaves`, `Patterns.Math.Packing`), whose reviewers' axiom runs stand (and `separated_card_le` printed the three in my test of 23:14).
- **Hashes** (`snap.py`, `tools\freeze_hash.py`'s own functions; before on the history copies, after on the root): 227 FROZEN rows in the 62 files; **226 of 227 equal, sha256_full and v1**; the 227th is row 132 `parallel_pairing_shift`, removed by R5L2-10 as decided. Row 341: `d4a6a8af…` before and after (`freeze_hash.py` run as a program, full and v1), now at line 936. No definition block changed. The code with comments removed is unchanged in 61 of 62 files; CollapseMinimumStep changes in its proofs only (R5L2-10, PM-D3).
- **FROZEN.json** (after FREEZE-MERGE-7 reported DONE, read fresh, sha `cf8b5f0a…`, 442 rows; backup `plan\FROZEN.before_fix5l.json`; `indent=1` kept; two writes, section 4): **230 rows set `reviewed`** (229 statements of REV-LEAN-5L-1 to -4, and row 341 R475), each with a `reviewed` field and `file_placed` at its line after the fix (row 341: `HopfCoordinates.lean:936`); **rows 123 and 134 placed public** (state `proved`); row 326 left `replaced` (section 4); rows 432 and 403 given the project manager's two label fixes. Every row's name, statement and both hashes unchanged. Final sha `fb50fdf0…`; states: reviewed 262, frozen 103, placed 43, verified 28, proved 4, replaced 2.

## 1. The history copies

`GR\project\history\lean_before_FIX-LEAN-5L_2026-12-06\`: the 61 files at 23:07 and `HopfCoordinates.lean` at 23:16 (sha `4a9de184…`, the writer's), each before any change; paths under the root; `SHA256_BEFORE.txt`. After: `FIX-LEAN-5L_work\SHA256_AFTER.txt`.

## 2. Order of work, and why two phases

Six existing files (`Patterns/Analysis/Flavour.lean`, `Patterns/Analysis/Spectra.lean`, `quarks/Quarks/Up/Flavour.lean`, `Patterns/Analysis/Receivers.lean`, `Pilot/MF/Splits.lean`, `Patterns/Finite/Targets.lean`; R5L4-30, -31, -32, -35 and R5L4-34's Receivers part) lie in the import closure of `HopfCoordinates`, which the reviewer REV-LEAN-R475 was compiling against from 23:03 (`phases.py`). Rebuilding them would have rewritten .olean files the reviewer loaded. So phase A (the other 55 files) was written (23:12) and built first; phase B waited. At 23:15 the project manager said the R475 review was done and HopfCoordinates may change; phase B (the six and HopfCoordinates) was written at 23:17:24, and the final build covered both.

## 3. Builds and checks (files in the work folder)

- **Phase A:** `build_A.sh`, 67 modules: "Built" 67 of 67, exit 0, 23:13:51 to 23:16:50 (`build_A_run.txt`). A first call at 23:12:54 named no module (the list file had CRLF ends: "unknown target"; nothing built; `build_A_run_failed_crlf.txt`).
- **Left out, never built before this fix (no .olean):** `Pilot.ReadFinite`, `Pilot.MA.Axioms`, `Pilot.MA.Read`, `Pilot.MF.Read`, `Pilot.R.Read` (`lake build --no-build` before phase B: "out-of-date" for these five only; `nobuild_AB_before_B.txt`). Also left out: the library root files (`Patterns`, `Pilot`, `Quarks`, `Forces`, `MinimumScale`, `CollapseFromObservation`, `ParticlePatterns`, `InternalWaveSpeed`), which hold only `import` lines; building them would build the libraries.
- **Final build:** `build_final.sh`, 161 modules (`build_final_modules.txt`): exit 0, 23:23:50 to 23:29:31 (`build_final_run.txt`). The harness's command check gave no verdict eight times from 23:18 before it ran.
- **Kernel checker:** `checker.sh`, `lake env leanchecker <Module>` on each of the 161, three at a time (`checker_run.txt`): **161 of 161 exit 0, no message**, 23:30:34 to 03:43:16. (A first call at 23:30:05 checked nothing: the list path was relative; `checker_run_failed_relpath.txt`.)
- **Axioms:** `axioms_gen.py` -> `AxiomsFix5L.lean` (161 imports; for every theorem constant of each module, `Lean.collectAxioms`), `lake env lean` in the root, 23:30, exit 0, 15 s (`axioms_output.txt`, `axioms_check.json`): 8256 theorems; axiom sets: the three 4785, propext alone 1612, none 1167, Classical.choice and propext 659, Quot.sound and propext 31, Quot.sound alone 2; nonstandard 0; sorryAx 0; errors 0. Of the 3295 that are not compiler lemmas, 3060 print exactly the three, the rest a part of them.
- **The proof change, compiled first in scratch:** the whole corrected CollapseMinimumStep, `lake env lean`, exit 0 (23:11; `scratch_CMS.log`).

## 4. FROZEN.json

- **Waited for FREEZE-MERGE-7** (the project manager's note): its hand-back appeared at 03:39 marked IN PROGRESS; FROZEN.json changed at 03:50; its state read DONE at 03:52 ("FIX-LEAN-5L may update states in FROZEN.json; it starts from sha256 `cf8b5f0a…` (442 rows)"). Only then was FROZEN.json read, fresh.
- **First write, 03:52** (`frozen_update.py --write`; `frozen_update_out.json`): the file read fresh (sha `cf8b5f0a…`, equal to FREEZE-MERGE-7's); the form checked (re-dumping it gives the file back byte for byte); backup `plan\FROZEN.before_fix5l.json` (byte-equal to that read); each review's `frozen_index` checked to still name its row; each row's sha256_full and v1 recomputed on the root file before its change. Rows: every statement of the four reviews with verdict REVIEWED or REVIEWED AFTER CORRECTION (5L-1's found by its hash, R212 and R233 by name) and row 341 -> `reviewed`, with a `reviewed` field ("2026-12-07 03:52 PST by the 2026 Laptop (FIX-LEAN-5L): <review> verdict …; corrections … applied in the review's words; [the proof change, for R205, R210, R171's two]; the hashes; the builds, the checker and the axioms") and `file_placed` moved to the statement's line after the fix (221 lines moved); rows 123 and 134: `placed`, `file_placed` (`CollapseMinimumStep.lean:1223` and `:1385`), `private_step` false, state `proved`.
- **Second write, 03:53** (`frozen_fix2.py --write`; it stops unless the file is still the first write, sha `4ba7d382…`):
  - **Row 326 restored exactly** as it stood (state `replaced`). The first write had set it `reviewed`: it is REV-LEAN-5L-2's R652 `separate_readings_match` (frozen_index 326), but FREEZE-MERGE-6 marked it `replaced` by row 389 (the stronger text, state `frozen`); setting it `reviewed` would have erased that record. The module still holds row 326's text (sha256_full `8c5d0084…`, the text the review read).
  - **Row 432 (`turn_law`), `gate`:** the words "COMPAT-P UNTRACED only in the reading" were found once and now read "COMPAT-P DERIVED on FORM's premises (A-1e, L-1e, S-I and A3-M UNTRACED; DERIVE-FORM-KEPT, CHECK-FREEZE-7 4.1), named in the docstring". The field already went on ", named in the docstring", so I replaced the phrase together with those words, to avoid writing them twice.
  - **Row 403 (`eqp4_tau_a_is_derivative`), `instance_of`:** now "Mathlib's chain rule (HasDerivAt.mul, .cos, .sin, .const_mul) at EQP4's U", CHECK-FREEZE-7's own words for what it is an instance of (`CHECK-FREEZE-7.json`, its row 13, field `general`; the .md's table, line 150, says "INSTANCE of Mathlib's chain rule"). A sentence added to `instance_of_check` records the change and the old value.
- **Result** (sha `fb50fdf0…`): 234 rows differ from the backup (232 state changes, rows 432 and 403); in every one of the 442 rows the name, the statement, sha256 and sha256_full are unchanged; it parses. The 230 `reviewed`: REV-LEAN-5L-1 51, REV-LEAN-5L-2 53 (its 54 less row 326), REV-LEAN-5L-3 61, REV-LEAN-5L-4 64, REV-LEAN-R475 1. Rows 118, 125, 132 untouched.
- The brief asked for the two label fixes in the same single write as the state changes; they came in a second write, one minute after the first, because I found the row 326 mistake after the first write and the message arrived then. Nobody wrote the file between the two (the second write checks it).

## 5. For the project manager

0. **R652 `separate_readings_match`: the placed text is the replaced row's.** Row 326 (reviewed by REV-LEAN-5L-2, REVIEWED AFTER CORRECTION; corrections R5L2-03, -04 applied) stays `replaced`; row 389, the stronger text that replaces it (state `frozen`), is not placed: `Patterns/Finite/SeparateReadings.lean:30` still holds row 326's statement. Placing row 389 (FREEZE-MERGE-6's note: drop the instance and change the proof's `intro K _ X …` to `intro K X …`) is a writer's task, then its review.
1. **Row 132 `parallel_pairing_shift`** (frozen, SPECIFIC) is held nowhere in the root now (R5L2-10). The row is unchanged; whether it becomes `replaced` (by R190 `pairing_shift_across_occupied`) is yours.
2. **Rows 123 and 134** are set `proved`, not `reviewed`: REV-LEAN-5L-2 checked them as private steps (hash equal, identical to the source, standard axioms) and gave no verdict on a public row. A short review of the two public rows, or your word, would make them `reviewed`.
3. **PM-D3 and PM-D4 are my edits, not a reviewer's;** the proof change was compiled and checked (sections 3 and 0) but no independent reviewer has read it.
4. **Five never-built modules** were left out of the build (section 3); building them is not this fix's.
5. **R5L4-34** is split across the phases (Numerics in A, Receivers in B); both applied.
6. **The six places now out of date since R475 is proved** (REV-LEAN-R475 section 8 item 2; for the page pass; no page edited). Full Lean name `Patterns.Spaces.Spin.HopfCoordinates.roundLaplacian_eq_hopf_operator`:
   - `docs\space-spin\parts\p05_s3.html` lines 15 and 42 ("Not formalized ... Mathlib holds no Laplace–Beltrami operator");
   - `docs\space-spin\parts\p07_s5.html` line 8 (5.1);
   - `docs\space-spin\parts\p09_s7.html` line 9 ("the Laplace–Beltrami identity not formalized");
   - `docs\space-spin\parts\p10_appx.html` line 6 (Appendix A2) and line 24;
   - `docs\space-spin\OPEN_PROOFS.json` ref "3.1 (ii)" (`lean_name` null, "to come");
   - `docs\pattern-spin\OPEN_PROOFS.json` ref "3.4 (i)", R475 (`lean_name` null, "to come (needs Mathlib's operator)").
7. **R475's card step 6** (section 0) and **FROZEN row 342's `calls`** (R473 names `roundLaplacian_eq_hopf_operator`, which its proof does not call; REV-LEAN-5L-4 section 9 item 6): not changed here.
8. The reviews' other items for you stand as written (REV-LEAN-5L-1 N1 to N10; 5L-2 section 9; 5L-3 section 9; 5L-4 section 9; R475 section 8 items 3, 4).

**For the author:** none.

## 6. Premises, laws, rules 7 to 9

- **Rule 7.** Every comment text is a review's, word for word. My own words are the decision edits' sentences (rows, decision, callers, and the proof's step comment). I added no premise and relabelled nothing. The one proof change of mine (PM-D3) is order mathematics. Unreviewed laws or imports this fix rests on: none.
- **Rule 8.** The item-8 paragraphs are the reviews' (one per module header; R475-01 for HopfCoordinates).
- **Rule 9.** Nothing weakened: no statement changed; PM-D3 proves the same statement through a general step; R5L2-10 replaces a specific step by the general R190.
- **Proof gate.** No new statement (N = S = W = T = 0). PM-D3 makes `least_step_motion` go through the general `least_under_comparison`; R5L2-10 makes R205 and R210 go through the general R190.

## 7. Files

- Changed in the root: the 62 files of `FIX-LEAN-5L_work\files.json` (55 new modules of parts 1 to 4, `HopfCoordinates.lean`, and the existing `Charge.lean`, `Numerics.lean`, `Quarks/Down/Electric.lean`, `Quarks/Top/Wholes.lean`, `Flavour.lean`, `Spectra.lean`, `Quarks/Up/Flavour.lean`, `Receivers.lean`, `Pilot/MF/Splits.lean`, `Finite/Targets.lean`). Their build outputs, and those of the importers built.
- `plan\FROZEN.json`; backup `plan\FROZEN.before_fix5l.json`.
- Work folder: `collect.py` (`all_edits.json`, `files.json`), `phases.py` (`phases.json`), `history.py`, `snap.py` (`snap_before.json`, `snap_final.json`, `compare_before_final.json`), `apply_fix.py` (`apply_out_A.json`, `apply_out_B.json`), `decisions_src.py` (`decision_edits.json`), `build_A.sh`, `build_final.sh` and their runs, `checker.sh` (`checker_run.txt`), `axioms_gen.py` (`AxiomsFix5L.lean`, `axioms_output.txt`, `axioms_check.json`), `make_checks.py` (`checks.json`), `frozen_update.py` (`frozen_update_out.json`), `SHA256_AFTER.txt`, `scratch\` (the corrected copies compiled at 23:11).
- No sub-agents, no Codex. Nothing committed or pushed. `LEAN\gemini\` and the Downloads folder not touched; no page, card or register edited.

Tokens used: about 330,000 of context (my estimate; the harness has the exact figure).
