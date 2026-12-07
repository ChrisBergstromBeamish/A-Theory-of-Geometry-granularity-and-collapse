**State: DONE, Sun 6 December 2026, 19:07 to 19:27 PST (by `date`), on the 2026 Laptop. Next: the project manager's items in section 6.** FIX-LEAN-5G, the one Lean writer of the gr root `LEAN\gemini` for this task. THEORY_COMMON read; its read-first list read; GR_PROMPT.md read. State file: `reviews\FIX-LEAN-5G_STATE.md`. Work folder: `reviews\FIX-LEAN-5G_work\`.

# FIX-LEAN-5G · hand-back

Read: `specs\THEORY_COMMON.md` and its list (PREMISE_RULE, PROOF_GATE, PHYSICS_IRON_MAN_PROTOCOL, WORDS, COMMON_RULES, the article template, GR_PROMPT); `reviews\REV-LEAN-5G.md` whole, `.json` by script, `REV-LEAN-5G_work\corrections.json` whole and `apply_check.py`, `recompute.py`; `reviews\LEAN-WRITER-5G_HANDBACK.md` and `_STATE.md`, `rows.json` by script, `build_run.txt`, `leanchecker_run.txt`, `make_axioms.py`; `reviews\FREEZE-MERGE-5_HANDBACK.md`; FROZEN.json's `_how_to_read` and the rows touched (by script); `tools\freeze_hash.py`; the headers and the corrected docstrings of the modules. About 45,000 words read in all.

## 0. In brief

- **Corrections: R5G-01 to R5G-16 applied, all 16 (18 edits), in the review's words, comment only**, to 10 files. ScaleRods has no correction and is unchanged.
- **Builds and checks:** `lake build` of the 10 corrected modules only, exit 0. `leanchecker` exit 0 on each of the 10. `#print axioms` on all 98 theorems of the 11 modules: `[propext, Classical.choice, Quot.sound]` for 98 of 98.
- **Hashes:** `tools\freeze_hash.py`, run as a program on the 11 files: **33 of 33 `sha256_full` and 33 of 33 v1 hashes equal to FROZEN.json** (the 30, and the three extra frozen rows).
- **FROZEN.json:** backed up to `plan\FROZEN.before_rev5g.json`; **32 rows set to `reviewed`** (the 30, the guard `c4_hypotheses_met_every_kappa`, and `meets_before_platforms_inside`); no row added (section 4.3 says why). It parses; every other row is unchanged.
- **Proofs.lean:** the 11 imports added after a history copy. Every imported module has its build output and is up to date. `lake env lean Proofs.lean`: exit 0, no error.
- **N1 not applied** (it would change a frozen statement): listed for the next freeze (section 6), and written into the row's `next_round_note`.

## 1. The history copies

`GR\project\history\lean_before_FIX-LEAN-5G_2026-12-06\`, in the layout the earlier Lean writers used (paths under the root, `SHA256_BEFORE.txt`): the 11 modules and `Proofs.lean`, copied at 19:09 before any change. Their sums equal the writer's hand-back table, so nothing changed between the placement and this fix.

## 2. The corrections (`FIX-LEAN-5G_work\apply_fix.py`, output `apply_fix_out.json`)

One program applies `REV-LEAN-5G_work\corrections.json` as written. It starts from the history copies, so a second run gives the same bytes. Its checks, all passed:
- each old text occurs exactly once in its file;
- no edit changes the number of comment delimiters `/-` and `-/`;
- for each file, the text with every comment removed (string literals kept; `freeze_hash.py`'s own scanner) is the same before and after: **the code is unchanged in all 10 files**;
- every theorem's statement hash, whole cut and v1 cut, is the same before and after;
- the files keep LF line endings and UTF-8 without BOM.

| Id | File | What (the review's words) |
|---|---|---|
| R5G-01 | CircumstancesInertia | header: rule 8 (Einstein's one fixed number for each body, carried to observers in motion) |
| R5G-02 | ChangeOfFrame | header: rule 8 (special relativity's global inertial frames; A2 in its region form; the textbook turn) |
| R5G-03 | ChangeOfFrame | R573's docstring: the hypotheses' labels from row 50's `premises` |
| R5G-04 | ChangeOfFrame | `addVel_line`: "an instance of (iv) on one line" now reads as a STEP of row 50 |
| R5G-05 | ChangeOfFrame | `c4_hypotheses_met_every_kappa`: the holder sentence |
| R5G-06 | AtOnceGeneral | header: rule 8 (FF-GR; the four-vector premise and 𝔇; (RS), (F), (F′)) |
| R5G-07 | AtOnceGeneral | `member_place`, `member_event`: docstrings begin "Instance of …" |
| R5G-08 | AtOnceN | header: rule 8 (𝔇 read for the clocks) |
| R5G-09 | BeyondStretch | header: rule 8 (the merge with A's number) |
| R5G-10 | CausalBoundaryJoin | header: rule 8 (the merge and the zero-rate edge, kept apart) |
| R5G-11 | MeetingClass | header: rule 8 (each object meets its OWN surface) |
| R5G-12 | MeetingClass | `passage_time`: the docstring no longer asks `D τ₀ > 0`, which the statement does not ask |
| R5G-13 | MeetingClass | `meets_before_platforms_inside`: its placement paragraph |
| R5G-14 | RainbowEdge | header: rule 8; R184's "name proposed for the freeze" now reads "frozen as `own_surface_along_quantum_path`, register row R184" |
| R5G-15 | RulersAllCarriers | header: rule 8 (the one fixed number; the B-1 reading) |
| R5G-16 | EdgeClock | header: rule 8 (E1, E2; (X)) |

sha256 of the files after the fix (before: the writer's table):

| Module | sha256 after |
|---|---|
| CircumstancesInertia | `70f59898046eceb057789b1b8371550b587f7b1761db38ee28ad04a41a167234` |
| ChangeOfFrame | `00afcf7b0fbb774b9c8ea959d963062bb2fbff48ba4be82e993ce03693b0443b` |
| ScaleRods (unchanged) | `4af353129a332c0326f1398100de1e35c76283d9a17c32f7174ad95ff45f5817` |
| AtOnceGeneral | `b1d56149c63213658fb363e4e6ce53c6789a16edefc5aca28e3b5c6d00e31c63` |
| AtOnceN | `6dfaef573aedf21a8eabe880899b18be74d36f76816ec051b622eadb6563fab5` |
| BeyondStretch | `d983258240fde9ee915ec1946013b4d0bb74fdafdd63b7ff26c7305b76fe29f4` |
| CausalBoundaryJoin | `3090a2e9ba48f09cb112926ef6e32a6fb6ab6b053512a1aa7da91b303575de14` |
| MeetingClass | `9aa422fcb5c2f93876324654f4a02e5da042d0b880f1f33afc4b0bec0f350735` |
| RainbowEdge | `7701e12953fd46ac77eabc3283e83d885bee9ccc963c22a2ef13bf739032b104` |
| RulersAllCarriers | `1a56a2fe194039a957b0c34bc3d7cceb80dcc30b331e807e701ac81bec6d41a4` |
| EdgeClock | `0bcf63b1e413a20ecd39e9190c2f3e2ec84330efa85a178116cb09dc73fc458d` |

## 3. Builds and checks

- **Imports first:** `lake build --no-build` of the four root modules the 10 import, and of ScaleRods: "All targets up-to-date", exit 0 (19:11). The 11 new modules do not import each other.
- **Build:** `lake build --log-level=error Proofs.General.<M>` for the 10 corrected modules, in one call: "Built" for those 10 only, exit 0, 19:12:00 to 19:12:28 (`build_run.txt`). The whole root was not built.
- **Kernel checker:** `lake env leanchecker -v Proofs.General.<M>`, as the writer ran it: "replaying" and exit 0 for each of the 10, 15 to 20 s each, 19:12:33 to 19:15:25 (`leanchecker_run.txt`). ScaleRods' run of 18:38 stands (file unchanged).
- **Axioms:** `Axioms5G_fix.lean` (written by `axioms_fix.py`: every `theorem` and `lemma` of the 11 files, by `freeze_hash.py`'s own finder), compiled with `lake env lean` in the root, exit 0 (19:15:43 to 19:15:51): **98 of 98 `[propext, Classical.choice, Quot.sound]` exactly; no `sorryAx`; no error** (`axioms_output.txt`, `axioms_check.json`). The ten corrected files hold no private theorem. ScaleRods' private `joinedRods_toMatrix` cannot be printed from outside its file; its file is unchanged, and the reviewer's in-file run gave it the three standard axioms (REV-LEAN-5G section 1, point 3: 99 of 99).
- **No `sorry`, no new axiom:** the code is unchanged (section 2), and the writer's and reviewer's token scans stand.

## 4. FROZEN.json (`FIX-LEAN-5G_work\frozen_update.py`, output `frozen_update_out.json`)

### 4.1 The hashes (step 4 of the brief)

`tools\freeze_hash.py` run as a program (`--json`, and `--json --v1`) on each of the 11 corrected files. For each of the 33 statements, compared with its one FROZEN.json row, found by name: **`sha256_full` 33 of 33 equal; `sha256` (v1) 33 of 33 equal.** Each name has exactly one row and one placed declaration. Per statement, with line and both hashes: `frozen_update_out.json`.

### 4.2 The write

- Backup first: `plan\FROZEN.before_rev5g.json`, byte for byte the file before (sha256 `8009ab7a9bee0e791689c66a984bc55b846490ea92d34e3ff90de8dd35ae9ca4`, FREEZE-MERGE-5's sha after its merge, so nothing changed it since).
- The form kept: `json.dumps(ensure_ascii=False, indent=1)` plus a newline. The program first checks that this form gives the old file back byte for byte.
- After: sha256 `4167e8bf90ab9996c965370bb64dbae840bb731d8a55cbc05a811039a72540a3`; 381 rows; it parses (read back by a fresh process); every row's name, statement, `sha256` and `sha256_full` equal to the backup's; the 349 rows not named here unchanged field for field.
- States after: reviewed 32, frozen 277, placed 43, verified 28, proved 1.
- Fields: each changed row gets `state` = `reviewed` and a `reviewed` field in the file's form ("2026-12-06 19:18 PST by the 2026 Laptop (FIX-LEAN-5G): REV-LEAN-5G … verdict …; corrections … applied …; the checks"). Rows with no placement on file also get `placed` (the writer's own `proposed_placed` words from `LEAN-WRITER-5G_work\rows.json`) and `file_placed` (`LEAN/gemini/Proofs/General/<M>.lean:<line>`, the line after the fix), as LEAN-WRITER-2's rows have them.
- `_how_to_read`: one sentence added at its end, naming the state `reviewed` (its list of states named only frozen, sent, proved, verified, placed).

### 4.3 The rows

| Rows | Before | After |
|---|---|---|
| The 30 (index: R631 375, R574 266, R573 49, R263 373 and 374, R131 212, R123 204, R126 207, R128 209, R129 210, R130 211, R122 203, R127 208, R125 206, R124 205, R121 202, R236 213, R168 199, R185/R186 216, R191 184, R174 185, R176 189, R173 193, R184 195, R187 197, R166 198, R165 181, R183 182, R671 214, R672 215) | frozen (29); proved (R573) | **reviewed**: 2 REVIEWED (R263 ×2), 28 REVIEWED AFTER CORRECTION, each row naming its corrections |
| `c4_hypotheses_met_every_kappa` (index 51; R5G-05) | placed (patterns root, LEAN-WRITER-2) | **reviewed**; `placed` and `file_placed` now name the gr root (`ChangeOfFrame.lean:1268`) as its **one holder**; a new `holder_note` keeps the patterns-root record word for word and says that copy is a duplicate across the roots, to be retired by that root's writer when the project manager decides |
| `meets_before_platforms_inside` (index 188; R5G-13) | frozen | **reviewed**, as its own frozen row, completed with FREEZE-MERGE-5's placement fields (`cited_by`, `card_file`, `kind` PLACE, `register_row` "FRZ:meets_before_platforms_inside", `root` ROOT-G, `module`, `module_path`, `calls` [`meets_at_finite_own_time`], `private_step` false, `source_name`, `proof_on_file`), `placed`, `file_placed` (`MeetingClass.lean:144`), and a `merge_note` |
| `addVel_line` (index 50) | proved | **unchanged** (see below) |

**Where I departed from the brief, and why.** The brief says to compose the row for `meets_before_platforms_inside` "and add it". The row is already in FROZEN.json: index 188, merged by FREEZE-MERGE-3, state `frozen`, and its `sha256_full` (`96d1caa70b90db1b…`) equals the hash `freeze_hash.py` gives on the placed file. A second row of the same name would make two holders of one statement. So I completed the existing row in place with FREEZE-MERGE-5's fields, and added none. Fields FREEZE-MERGE-5's rows carry from the gate (`gate_entry`, `gate_n`, `gate_list`) have no value on file for this row, so they are left out, not invented. Its `merge_note` says all this.

**`addVel_line`:** the brief names no change for it, and REV-LEAN-5G section 7 item 1 says "Row 51 stays `proved`" (the review's `.json` proposes `reviewed` for it; the two differ). Left as it is: see "For the project manager".

**`joinedRods_heldMetric` (index 374):** N1 written into a `next_round_note` field (a field name the file already uses), with N2. Its statement, hash and `check_hypotheses` are unchanged.

## 5. `Proofs.lean`

- History copy first (section 1). Then 11 lines added at the end, one `import Proofs.General.<M>` for each of the 11 modules, in the plan's order. Nothing else changed.
- Every one of the 85 imported modules has its `.olean` under `.lake\build\lib\lean\`, none older than its source, and `lake build --no-build` on all 85 gives "All targets up-to-date", exit 0 (19:18:25 to 19:18:48). So no module lacks its build output, and the root was not built.
- `lake env lean Proofs.lean`, in the root: **exit 0, no error and no warning in its output**, 19:18:53 to 19:26:21 (`proofs_lean_check.txt`). `Proofs.lean` after: sha256 `261bd67d416121054d8ebe695f5c40e9613a653fadf4106632ab74d54188bcb2`, 85 imports. So `lake build Proofs` now reaches the 11 modules (the writer's pick-up P1 is done); I did not run it.

## 6. For the next freeze, and for the project manager

1. **N1 (for the next freeze; not applied).** `joinedRods_heldMetric` carries `hn` and `hΓ`, which its proof does not use; the reviewer compiled the statement without them (exit 0, standard axioms). Dropping them would strengthen the statement and change its text and hash, so it is a re-freeze, not a correction. Also in the row's `next_round_note`. With it, **N2**: the general matrix statement (every orthonormal basis, every dimension) is the private `joinedRods_toMatrix`; by G2 and G3 it is the one to hold publicly, with the three-coordinate form its instance.
2. **N3** (harmless, for the same round): `level_where_share_rises_of_unbounded`'s `hc₀ : c₀ < 1` is unused.
3. **`addVel_line` (index 50):** its state stays `proved`, and no `placed` is recorded. REV-LEAN-5G's `.md` says "stays `proved`; its `placed` can record `Proofs.General.ChangeOfFrame.addVel_line` as a step", while its `.json` proposes `reviewed`. Which to enter is yours. It stands at `ChangeOfFrame.lean:403`, with R5G-04 applied.
4. **The patterns-root copy of `c4_hypotheses_met_every_kappa`** (`LEAN\patterns\Patterns\Round2\AttrHandedness.lean:400`) is still there; I did not touch the patterns root. Its retirement is a governed change by that root's writer.
5. **R5G-13's paragraph, in the review's words, says "state frozen"**: that was the row's state at the placement. The row is now `reviewed`. Not changed: the brief asks for the review's words.
6. **Not touched (not in the brief):** `plan\STAGE1_WRITING_PLAN.json` and `.md` (their state column for ROOT-G part 1); the writer's pick-ups P2 (the plan's proof-on-file column for R573 should name `prove_row50\Row50Angle.lean`), P3 (cards R263 and R631), and P4 (members of R165 and R183 with `g` explicit).
7. **A1, as the review told it (rule 9; for the project manager and the author):** R130's removed conjunct (ii) is called a duplicate of `delayed_law_breaks_momentum` (c), which is narrower in its types (one space `E`, parts `Fin n`, weights ρ). The two agree on the derivation's class, so nothing the derivation uses is lost; a page that cites (ii) in its `V → W` form beyond that class would need (ii) itself. Nothing here changes it.

**For the author:** none from this fix. (A1 above is the review's, told to him in REV-LEAN-5G section 7.)

## 7. Premises, laws, rules 7 to 9

- **Rule 7.** No statement, hypothesis or proof term is changed (the code is byte-equal once comments are removed). The premise labels added are the review's (R5G-03: the hypotheses of row 50 with their labels from FROZEN.json row 50's `premises`, `hrest` and `hvel` UNTRACED). I added no premise and no law, and relabelled nothing. Unreviewed laws or imports this fix rests on: none.
- **Rule 8.** Ten module headers now name the premise of general relativity (or of special relativity) that their statements touch, each as an IMPORT on the comparison side, never a premise here, each with "The burden is on the premise". The words are the review's, taken from each derivation's item-8 section.
- **Rule 9.** Nothing is weakened. R5G-12 makes a docstring match a statement that is stronger than the docstring said. N1 would strengthen a statement and is left for the freeze, not dropped.
- **Proof gate.** No new proof and no new statement (N = S = W = T = 0). R5G-07's "Instance of" openings mark the two members as instances of R125 and R124.

## 8. Files

- `reviews\FIX-LEAN-5G_STATE.md`, this hand-back.
- `reviews\FIX-LEAN-5G_work\`: `apply_fix.py` (+ `apply_fix_out.json`), `build_run.txt`, `leanchecker_run.txt`, `axioms_fix.py`, `Axioms5G_fix.lean`, `axioms_output.txt`, `axioms_check.json`, `frozen_update.py` (+ `frozen_update_out.json`), `proofs_lean_check.txt`.
- Changed: the 10 modules in `LEAN\gemini\Proofs\General\`, `LEAN\gemini\Proofs.lean`, `plan\FROZEN.json`. New: `plan\FROZEN.before_rev5g.json`, the history folder of section 1.
- No sub-agents, no Codex. Nothing pushed or committed. The patterns root and the Downloads folder were not touched.

Tokens used: about 150,000 (my estimate; the harness has the exact figure).
