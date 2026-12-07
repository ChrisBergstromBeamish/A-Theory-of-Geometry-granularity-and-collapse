# FREEZE-MERGE-5: the round-5 merge into `plan\FROZEN.json`, and the stage-1 writing plan

**State:** DONE, Sunday 6 December 2026, 18:08 to 18:18 PST (by `date`), on the 2026 Laptop. Model opus. Template T3 of `specs\THEORY_STEP_BRIEFS.md`; method of `reviews\FREEZE-MERGE-3_HANDBACK.md` (its round trip, its `merge.py` and check script). I applied CHECK-FREEZE-5's verdicts mechanically.

**Rows added: 179, all with state `frozen`. FROZEN.json now holds 202 + 179 = 381 rows.**
- 175 rows as FREEZE-PREP-5 proposed them (verdict FREEZE).
- 2 rows with the check's corrected text and hashes: R469 `charge_action_euler_lagrange` and R473 `squashed_character_dispersion` (FREEZE AFTER CORRECTION).
- 2 general forms the author approved (msg_1465, msg_1468): `antisymmetric_norm_gram` (R545 (iii)) and `two_port_share_lossless` (R549), with the check's hashes.
- Left out: R220 `modal_energy_sum` and R238 `overlap_factorizes` (DO NOT FREEZE).
- The 202 rows already in FROZEN.json are unchanged, byte for byte. That includes the 86 rows the proposal kept from it.

**A note on the count.** The check counts 177 FREEZE, and that number already includes the two general forms. So the rows added are 175 + 2 + 2 = 179, not 177 + 2 + 2.

## 1. What I read and what I wrote

**What I read:**
- The brief; T3; FREEZE-MERGE-3's hand-back; FROZEN.json's `_how_to_read`, with one row of each state.
- `tools\freeze_hash.py`.
- The proposal (by script), with `reviews\FREEZE-PREP-5.md` sections 0 to 4 and 6 to 8, and its `step3_plan.py` (the ordering method).
- CHECK-FREEZE-5 (`.md` sections 0 to 5.1, 7 to 10; `.json` by script; `check_place.py`, `check_place_out.json`).
- `reviews\GENERAL-FORMS-R545-R549.md`, and the two general-form cards (their root and file lines).
- The register's rows R545 and R549 (by script), and the PRE-PROOF-GATE-P entries for R545 and R549.
- No sub-agents.

**What I wrote:**
- `plan\FROZEN.before_merge5.json`: the file before the merge, byte for byte (sha256 `d17eb3d7c99ac692dba9c4d59c7953ab3bbb0ea10e2d075a1858421c280e8fb8`).
- `plan\FROZEN.json`: 179 rows appended. sha256 after the merge: `8009ab7a9bee0e791689c66a984bc55b846490ea92d34e3ff90de8dd35ae9ca4`.
- `plan\STAGE1_WRITING_PLAN.json` and `plan\STAGE1_WRITING_PLAN.md`: the writing plan (section 4).
- The work folder `reviews\FREEZE-MERGE-5_work\`:
  - `merge.py` (builds the rows and the plan, checks everything, and writes only with `--write`) and `check_frozen_5.py` (re-reads the written files);
  - `rows.json` (the 179 rows), `plan.json` and `plan.md` (copies of the plan);
  - `statements_written.lean` and `statements_check.lean`: the 179 statements, each closed by ` :=\n  sorry`, used only as input to `freeze_hash.py`;
  - `merge_out.txt`, `merge_stdout.txt` and `check_frozen_5_out.txt`.

**What I did not touch:** no Lean root, page, register, card, proposal or check file, and not `freeze_hash.py`. Check 7 below confirms it from the modification times of 50 protected files, the 42 cards among them. No `lake build`, and no Lean run of any kind. No Downloads folder, and no search from the home folder or a drive root.

## 2. The rows added, by state and kind

| | PLACE (proof on file) | WRITE (new proof from a card) | All |
|---|---|---|---|
| ROOT-L | 113 | 43 (including R469 and R473 corrected, the 2 general forms, and R268, whose card names its root twice) | 156 |
| ROOT-G | 16 | 3 | 19 |
| Root pending (R213 ×3, R226) | 4 | 0 | 4 |
| **All** | **133** | **46** | **179** |

Ten of the placements are private steps (marked `private_step`). Three are restricted (R130 conjunct (i), R671 conjunct (iii), R547 all but (ii′)); each keeps `statement_as_proved` and its hash.

**State: `frozen` for all 179.** The brief allowed `proved` for a placement whose proof is on file and checked; I did not use it, for three reasons.
1. In FROZEN.json, `proved` has been given only where the merger or a prover compiled the statement byte for byte and read its axioms (FREEZE-MERGE-2's `addVel_line`; PROVE-ROW-50). CHECK-FREEZE-5 found each placement's text character for character in its proving file, but it did not recompile those files in this round. Each proof was checked earlier, by its own check report (PRE-PROOF-GATE-P check A).
2. Three placements are restricted texts. The proof on file proves a larger statement.
3. FREEZE-MERGE-3 entered its 127 rows that already had proofs on file as `frozen`, with the proof in `proved_already`. I did the same here.

So the proof on file is named in each placement's `proved_already`, with the check's words in `proved_already_check`. The PLACE/WRITE split is in `kind` and in the plan. `placed` comes when the Lean writer has built it.

**The fields of each new row.** These follow FROZEN.json's form:
- name, doc, `cited_by` (the documents that call it), card, `card_file` (`proof_cards\…` for every WRITE row; null for placements, as in the proposal), `file_frozen`, statement, sha256 (v1), sha256_full;
- `general_or_specific` (the check's words), division, state, `proposed_at`, kind, `register_row`, root, module and `module_path` (the target module), calls, check, `proved_already` or `proof`, `frozen_from`, `frozen_at` (2026-12-06 18:17 PST);
- every field of the proposal (gate, parse check, definitions with their text, restriction, private step);
- the check's findings for the row: `check_against_card`, `check_hypotheses`, `check_elaborates`, `check_note`.

R469 and R473 also carry:
- `statement_proposed`, `sha256_proposed`, `sha256_full_proposed` and `file_proposed`;
- `module_note`: the module needs `open scoped ContDiff` for `∞`;
- a `merge_note`.

Their `file_frozen` is the check's fix file, where the corrected text stands character for character. The only difference from the proposal is `ContDiff ℝ ⊤` changed to `ContDiff ℝ ∞`; `merge.py` asserts this. Their definitions (`chargeAction`, and R473's two) are found word for word in the fix files.

The two general forms carry:
- `general_form_of`, naming the instance that each one carries;
- `context`: the scratch file's `variable {V H : Type*}` lines and its `open scoped` line, which the writer copies;
- for R549, a `premises_note`: EX-P11 (UNTRACED) is carried as the named hypothesis `mixer`.

## 3. The hashes, verified three ways (179 of 179)

1. **`freeze_hash.py`'s own functions, on each row's statement text.** `statements` (the whole cut) and `statements_v1` both recompute `sha256_full` and `sha256`. The whole cut is the statement itself.
   - Every `definitions` block hash recomputes from its text (8 blocks).
   - Every `statement_as_proved` hash recomputes (3).
2. **`tools\freeze_hash.py` run as a program.** I ran `--json` and `--json --v1` on one file holding all 179 statements in row order. Both hashes are equal for every row, and done a second time from the written FROZEN.json by `check_frozen_5.py`.
3. **Against the check:**
   - R469 `aeaa2ba0914cf81cc1600e208d0ef3d6678e0e9511ae094ad8bdab1ea0736eb9` (both cuts) and R473 `cfd8dfed26fbab387daa272eb87c7956cbdfba5e30def7609c9e4ceb9a74d3ee` (both cuts): equal to CHECK-FREEZE-5 section 4.
   - `antisymmetric_norm_gram` `9d5a259564a51842413ebbff9a0663d41516fcd16e614f4bac72159635f5ed5b` and `two_port_share_lossless` `315f8a8838d5812efa1e09e4e6ccd13fc1553d98f9023f0e918764d831cddffe`: equal to section 5.1. Each text is also found character for character in `GeneralForms545549.lean` (lines 26 and 58).
   - The other 175 hashes equal the proposal's values, which the check recomputed (`sha256_recomputed` and `sha256_v1_recomputed` true for each).
   - In 157 rows the two cuts are equal. In 22 they differ, because the statement holds a `let` or `have` at depth 0; both cuts match.

`check_frozen_5_out.txt` gives RESULT: PASS (0 failures). It checks:
1. the backup is the file before the merge, and the new file round-trips;
2. rows 1 to 202 are unchanged field for field, and are a byte-for-byte prefix of the new file;
3. the 179 names are exactly the check's passed rows, and R220 and R238 are absent;
4. the hashes, as above;
5. no row of FROZEN.json states `ContDiff ℝ ⊤`;
6. the plan agrees with FROZEN.json;
7. the 50 protected files were not written.

## 4. The writing plan (`plan\STAGE1_WRITING_PLAN.json` and `.md`)

The plan is FREEZE-PREP-5's parts with the verdicts applied:
- One Lean writer per part, and one part at a time in each root.
- The statements are in dependency order: FREEZE-PREP-5's topological `plan_position`, renumbered without R220 and R238.
- Each statement gives its module, its card file (or, for a placement, the derivation's card), whether it is a PLACE (the proof's file and theorem are named) or a WRITE (from its card), its state, its `sha256_full` and what it calls.

| Part | Lean root | Statements | PLACE | WRITE | New in this merge | Modules |
|---|---|---|---|---|---|---|
| ROOT-L part 1 | `LEAN\patterns` | 51 (52 − R220) | 41 | 10 | 27 | 15 |
| ROOT-L part 2 | the same | 54 (55 − R238) | 53 | 1 | 14 | 4 |
| ROOT-L part 3 | the same | 61 (59 + 2 general forms) | 49 | 12 | 60 | 12 |
| ROOT-L part 4 | the same | 65 | 45 | 20 | 55 | 25 |
| ROOT-G part 1 | `LEAN\gemini` | 30 | 27 | 3 | 19 | 11 |
| Root pending (R213 ×3: SPEC H4; R226: the author's B10) | — | 4 | 4 | 0 | 4 | — |
| **All** | | **265** | **219** | **46** | **179** | |

**Where the changed statements stand:**
- **R469** `charge_action_euler_lagrange`: ROOT-L part 3, # 152, `Patterns/Spaces/ChargeAction.lean`. Nothing in the plan calls it.
- **R473** `squashed_character_dispersion`: ROOT-L part 4, # 209, `Patterns/Spaces/Spin/Squashed.lean`. It comes after the statement it calls, `roundLaplacian_eq_hopf_operator` (# 207).
- Both carry "CORRECTED text; `open scoped ContDiff` in the module".
- **The two general forms:** ROOT-L part 3, in attr-exclusion's module `Patterns/Stage1/AttrExclusion.lean`, at the draft positions their cards name.
  - `antisymmetric_norm_gram` is # 155, first in the module ("section C6, beside `antisymmetric_repeated_zero`").
  - `two_port_share_lossless` is # 159 ("in place of `two_port_share`", after `repeated_state_lift`, before `kind_character`).
  - Each calls Mathlib only. Their instances (R545's pair case and R549's balanced mixer) are not in this plan, so no caller in the plan constrains their place.

**The order check:**
- No call is placed at or after its caller.
- No call crosses the two roots.
- No statement calls R220 or R238.
- Among the root-pending rows, `d_le_dist` now comes before its caller `distinguishable_placements`.

## 5. For the project manager (no change made for these)

1. **R238 and the frozen GEO core.** The core placed at ROOT-L # 1, `docs\object-geometry\derive\FreezeGeoDefs.lean` (R212, frozen), carries its own copy `DraftCopy.WhereWhenWhat.overlap_factorizes`: line 134, with its proof. The core uses that copy at lines 154, 161, 1126 and 1140. Leaving R238 out does not take that copy out of the core. Decide whether the part 1 writer places the core with it as it stands.
2. **R268's root** is named twice: the card's SPEC F-2 says the gr root, and the audit says ROOT-L. It is planned in ROOT-L part 4, as FREEZE-PREP-5 proposed; the check says the text does not depend on the root. Its `root` field keeps the proposal's words.
3. **Stronger texts available** (the check's findings, kept in each row's `check_hypotheses` and `check_note`, not applied):
   - R473: `hF` and `hlam` are not used;
   - R440: `hT`;
   - R495: `hε`;
   - R497: `κ > 0` and `ω > 0`;
   - R516: `hF`;
   - R493: `hgC` (continuity suffices);
   - R262: `hT₀`;
   - R469: `hv` and `hΩ`;
   - `antisymmetric_norm_gram`: P's multilinearity.

   Each is frozen at its card's strength. Dropping a hypothesis changes the text and the hash, so it would be a re-freeze.
4. **`division`** is named by neither FREEZE-PREP-5 nor the check. Each row says so, and names its part's Lean writer (T4).
5. **Context lines:** several texts use names bound by their file's `variable` lines (check section 9). The writer copies them with the statement.
6. **Next round:**
   - R220 and R238 need their restatements (check section 7).
   - The seven cards not written; R644 needs only the writing (check section 8).
   - R545 (i) and (ii), and the instances of the two general forms, are not in this plan.

## 6. Physics rules 7 to 9

- **Rule 7.** No premise is changed, added or dropped by this merge. The labels in the rows are the cards' and the check's. The imports and unreviewed laws the frozen rows' readings rest on are those the check lists (section 9):
  - H_ADD and DN_exhaust (UNTRACED, R447);
  - MX-P05 (IMPORT) and MX-P06 (UNTRACED), behind R493 and R499;
  - the receiver's equation (R516);
  - EX-P11 (UNTRACED, carried as `mixer` in `two_port_share_lossless`);
  - the Collapse-list premises carried as hypotheses (R224, R787, R797, R226).

  None is added here.
- **Rule 8.** R631 and R263 sit in the gr root. Neither assumes one clock rate for every observer (the check), and nothing here narrows a statement toward the premise of general relativity.
- **Rule 9.** Nothing is frozen weaker than the check passed it:
  - the two corrections widen the proposed text back to the card's class (smooth, not analytic), and make R469 true;
  - R220 and R238 are left out on the check's verdict, and their proofs on file stay at full strength;
  - the stronger texts available are listed in section 5 and in the rows, not dropped.

## 7. Tokens

About 120,000 tokens, estimated from the session; the harness's own count is not visible to me. The budget was about 150,000.
