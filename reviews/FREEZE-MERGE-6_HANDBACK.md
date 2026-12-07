# FREEZE-MERGE-6: the round-6 merge into `plan\FROZEN.json`, and the round-6 writing plan

**State:** DONE, Sunday 6 December 2026, 21:21 to 21:40 PST (by `date`), on the 2026 Laptop. Model opus. THEORY_COMMON read, with its read-first list (PREMISE_RULE, PROOF_GATE, the Iron Man protocol, WORDS and the Words of COMMON_RULES, the article template; physics rules 7 to 14 handed at the start). The model followed: FREEZE-MERGE-5's hand-back and its `merge.py`. I applied CHECK-FREEZE-6's verdicts and the brief's decisions mechanically; no physics was written or judged here.

**In brief.** FROZEN.json: **381 rows before, 390 after.** 9 rows added (state `frozen`), 2 rows set to `replaced` (none deleted), 7 rows given round-6 fields without any change to their text, hashes, state or `frozen_at`. The three corrections are in, with the check's hashes, each compiled in scratch. The writing plan is `plan\ROUND6_WRITING_PLAN.md` and `.json`. The JSON parses.

## 1. What I read and what I wrote

**What I read** (about 250 kB, large files by script or by the lines used):
- the brief; THEORY_COMMON and its list; FREEZE-MERGE-5's hand-back and its `merge.py` (the row form);
- `tools\freeze_hash.py`;
- the proposal (by script), `reviews\FREEZE-PREP-6.md` whole, and `FREEZE-PREP-6_work\not_proposed.json`;
- `reviews\CHECK-FREEZE-6.md` whole, `.json` by script, and its work scripts (`assemble_placed.py`, `assemble_overlap.py`, `assemble_roots.py`), with its scratch files and logs where used;
- FROZEN.json's `_how_to_read`, and rows 123, 133, 134, 304 to 306, 313, 326 and 374;
- the headers of the placed modules I copied in scratch.

No sub-agents, no Codex.

**What I wrote:**
- `plan\FROZEN.before_merge6.json`: the file before the merge, byte for byte (sha256 `8d64bcdf569a5f9432969ed1a2b08e7ad7d3eb55ff287285a5a7253070500f1e`).
- `plan\FROZEN.json`: sha256 after the merge `91570e89579a7657f2e9a68ec0b41608a181de9bea3d0d53e949b1676b1c5f4e`.
- `plan\ROUND6_WRITING_PLAN.json` and `.md`.
- The work folder `reviews\FREEZE-MERGE-6_work\`:
  - `assemble.py`: builds the scratch files; every edit is an exact replacement that must match once;
  - `merge6.py`: builds the rows and the plan, checks everything, and writes only with `--write`, after asserting that FROZEN.json did not change while it ran;
  - `check_frozen_6.py`: re-reads what was written;
  - the outputs `assemble_out.json`, `merge_out.txt`, `merge_stdout.txt`, `rows_new.json`, `rows_changed.json` (each changed row before and after), `summary.json`, `plan.json`, `plan.md`, `check_frozen_6_out.txt` and `roots_before.json`.
- Scratch:
  - `LEAN\patterns_codex2\freeze_merge_6\`: `FM6_R523.lean`, `FM6_Overlap.lean`, `FM6_ModalEnergy.lean`, `FM6_Sep.lean` and `FM6_CMS.lean`, with their `.log` files, and `run_one.sh`;
  - `LEAN\gemini_scratch\freeze_merge_6\`: `FM6_ScaleRods.lean` and its log, and a copy of the gemini root's `lean-toolchain`. Lean runs from this scratch folder, never from the root. This avoids the slip CHECK-FREEZE-6 reported, where a log was written into the root.

**What I did not touch:**
- no card, page, derivation, register, proposal, check file or root file, and not `freeze_hash.py`;
- no `lake build`;
- no Downloads folder, and no search from the home folder or a drive root.

`check_frozen_6.py`'s roots check reports one failure, and it is not mine. At 21:36:38 to 21:36:39, while my gemini run was waiting, another agent's Lean writer added 15 stage-1 modules to `LEAN\patterns\Patterns\Stage1` and `\Finite`: `AttrMagnetism.lean`, `SpaceColour.lean`, `QuarkUp.lean`, `RanksGeneral.lean` and others.
- No FM6 file stands in either root.
- The gemini root and both `.lake` folders are unchanged.
- The five placed modules I copied (CMS, SeparateReadings, ObjectGeometry, GeometryWhereWhenWhat, ScaleRods) are unchanged since before my runs.

The note is at the end of `check_frozen_6_out.txt`. Every other check passes.

## 2. The rows

### 2.1 Added: 9 rows, all `frozen` (row indices 381 to 389)

| Index | Register | Statement | Kind | Root, module | Verdict applied | sha256_full (v1 if it differs) |
|---|---|---|---|---|---|---|
| 381 | R523 | `uniform_turning_receiver` | WRITE | ROOT-L, `Patterns/Stage1/SpaceChargeCoupling.lean` (new) | AFTER CORRECTION, choice B | `b043f954e4cab235ad0059ac10c688fedbe6e26a9f93d55ec78a8a583843ae5f` |
| 382 | R555 | `channel_filling` | WRITE | ROOT-L, `Patterns/Stage1/AttrExclusion.lean` | AS PROPOSED | `05268f5eee0496288238ecfd65c3f1ebfd9f82cec9712c5972ea91565982e3ba` (v1 `51de7011f012…`, a depth-0 `let`) |
| 383 | R220 | `modal_energy_sum` | WRITE | ROOT-L, `Patterns/Stage1/ObjectGeometry.lean` | AS PROPOSED, with the check's `context` | `da5fd20da7fd877268f2bf8ec03ee45e93e6493c9e5a41ff7e31c367062bd379` |
| 384 | R238 (definitions) | OV-DEF (`PairingData`, `density`, `onRegion`, `pairing`) | PLACE | ROOT-L, `Patterns/Stage1/GeometryWhereWhenWhat.lean` | AFTER CORRECTION | `392fe606b48594410e457ccb12c53e8a40ca7096bf8c2debaf6cd81d9281d445` (the joined blocks) |
| 385 | R238 | `overlap_factorizes` | WRITE (proved in scratch) | the same, after OV-DEF | AFTER CORRECTION (`factorData` only) | `803fc556a81d49e9972fbb180f26e0fb977210a1ed8d7c11c5a1c3546e4e1e65` (unchanged) |
| 386 | R263 | `joinedRods_toMatrix` | PLACE | ROOT-G, `Proofs/General/ScaleRods.lean` (public where it stands) | AS PROPOSED | `aa8a463b446b455feaacf29dd89d95cf8ef49daddb84d41f749d474f76684c81` |
| 387 | R263 | `joinedRods_heldMetric` (no `hn`, `hΓ`) | PLACE | the same | AS PROPOSED; replaces row 374 | `5dcec17863790b810aeabd3deb733225a1a953138eaf77c6ae69db23a261182b` |
| 388 | R210 | `zero_interval_passing_flat` | PLACE | ROOT-L, `Patterns/Stage1/CollapseMinimumStep.lean` | AS PROPOSED | `a62bede4b4a7fd9267087a2bda477e20b1d9cb0978ea8c5f9da4011c3665a269` |
| 389 | R652 | `separate_readings_match` (no `[Fintype K]`) | PLACE | ROOT-L, `Patterns/Finite/SeparateReadings.lean` | AS PROPOSED; replaces row 326 | `144acc11f192d62bd1a7eac60bf854c1116d099ca6e8bf7381a2ec33021412bd` |

**The fields of each row** follow FREEZE-MERGE-5's form:
- name, doc, `cited_by`, card, `card_file`, `file_frozen`, statement, sha256 (v1), sha256_full;
- `general_or_specific` (the check's words), division, state, `proposed_at`, kind, `register_row`, root, module, `module_path`, calls, check;
- the source proof (`proved_already` for each PLACE, `proof` for each WRITE);
- every proposal field (gate, `parse_check`, definitions, context, premises, `fixed_in_this_freeze`, `told_rule9`, replaces, `old_row_fate`);
- the check's findings (`check_against_card`, `check_hypotheses`, `check_member`, `check_module_note` / `check_hash_note` / `check_old_row`);
- `compiled_merge6` (this merge's scratch run: file, root, exit, errors, sorry, axioms);
- `frozen_from` and `frozen_at`: `2026-12-06 21:38 PST`, by `date`.

### 2.2 The corrections applied (CHECK-FREEZE-6 section 4)

1. **R523**, choice B: `hJsum` and `hHsum` are kept, on the project manager's decision and the check's recommendation.
   - The only change is (iv)'s last line, the setting clause: `∀ (ζ : ℝ) (lamε : ℝ → ℝ) (ε : ℝ), HasDerivAt (fun ε => U Ω (JQ X₁ X₂ P₁ P₂ t) (ζ, lamε ε)) 0 ε`. The preparer's Ḣ_E = 0 stays.
   - The diff from the proposed text is exactly that line (`assemble_out.json`).
   - The proposed text and its hash `1c4fe8ab…` are kept in `statement_proposed`.
   - Choice A (without the two hypotheses, `4d8dc8b5d481143becacea5eea7ac95be1834e5eb6db40d840eff452372cf8c0`) is recorded in `stronger_text_available`. It is not frozen.
   - `pm_decision` records the decision.
2. **OV-DEF:**
   - `PairingData` gains `form_symm : ∀ y, (form y).IsSymm` between `form` and `vol`. Its block hash is `04fc82fdd5d5ef65cafa41fb9bf069ee3623d1d09cd178ce1a591e51bb24852b`.
   - `density`, `onRegion` and `pairing` are unchanged.
   - The joined hash is `392fe606…`. The proposed blocks and the hash `3c58697d…` are kept in `definitions_proposed` and `sha256_proposed`.
   - `source` now says that the structure is the card's after Fix 33, and the other three blocks are byte copies of DeriveOverlap.lean.
3. **R238:**
   - `factorData` gains the three lines that prove `form_symm` (`inner_re_symm`). Its block hash is `0aba90e43ab177fa278b1e4d3683680b8be95508fde612d3116102d68c856883`.
   - The statement and both of its hashes are unchanged (`803fc556…`).
   - The proposed block is kept in `definitions_proposed`.

**R220.** The check's verdict is AS PROPOSED. It asks one thing of the row: "the row has no `context` field: add the variable line, `open MeasureTheory`, `open scoped ENNReal` and `open FreezeGeoDefs`" (section 6 item 2). The row now carries:
- `context`, with exactly those lines;
- `check_module_note`;
- `check_told_rule9`: the check's told item, word for word. The wording should read "wider in 𝕜; equal on c2's class".
- `card_note`: the change the check asks of the draft card's gate line 8 and its "Root and file". I did not make that change, because no card is edited here.

The text and hash are unchanged. I compiled the text in the module's own context with the new `context`, and an `example` checks that it is stated on `FreezeGeoDefs.QuadraticForm`, not on Mathlib's (exit 0).

### 2.3 Replaced: 2 rows, state `replaced`

FROZEN.json had no state for a replaced statement: its states were frozen, sent, proved, verified, placed and reviewed. So, as the brief says, I used **`replaced`**. One sentence defining it was added to `_how_to_read`.

Each replaced row keeps every other field. It gains:
- `state_before_replaced`;
- `replaced_by` (the new row's index, name and both hashes);
- `replaced_at` and `replaced_note` (the check's words).

| Row | Was | Replaced by | What changes for the writer |
|---|---|---|---|
| 374 `joinedRods_heldMetric` (`0caaa180…`) | reviewed | row 387 (`5dcec178…`) | drop `(hn : ‖n‖ = 1)` and `(hΓ : Γ ≠ 0)`; `field_simp` becomes `rw [one_div_one_div]`; the example's call drops the two arguments; the docstring and card R263 step 6 change with it (`writer_note`) |
| 326 `separate_readings_match` (`8c5d0084…`) | proved | row 389 (`144acc11…`) | drop ` [Fintype K]`; the proof's `intro K _ X I M b f hd hr step j k` becomes `intro K X I M b f hd hr step j k` (`proof_change`, correcting the proposal's "the proof is unchanged") |

### 2.4 Rows given round-6 fields (text, both hashes, state and `frozen_at` unchanged)

- **Row 133, R210 `zero_interval_passing`** (state `proved`). It is kept as the instance of row 388. It gains:
  - `instance_of` (row 388, its hash);
  - `instance_proof`, the check's one-call proof, below;
  - `instance_note`: the proof supersedes step 3 of R5L2-10, so the writer skips that step;
  - the root, module, kind and `card_file` fields it lacked.

  The one-call proof:
  ```
    obtain ⟨e, he, he1⟩ := exists_unit_across n
    exact zero_interval_passing_flat P (u := e)
      (by intro h; rw [h, norm_zero] at he1; exact zero_ne_one he1)
      (Filter.Eventually.of_forall fun j _ => by
        obtain ⟨κ, hκ⟩ := hk j
        rw [hκ, real_inner_smul_left, he, mul_zero]) hc h₀
  ```
- **Rows 123 `read_step_motion` (R192) and 134 `share_split_identity` (R376)**, both state `frozen`:
  - `placement_round6`: public where each stands, at CMS lines 1191 and 1349; the writer removes `private`;
  - root, module, kind and `card_file`, which these round-3 rows lacked;
  - `check_round6`.
- **Rows 306 `d_le_dist`, 304 `distinguishable_times` and 305 `distinguishable_placements` (R213), and 313 `odds_join_iff_filtered` (R226)**, all `frozen`:
  - `root`, `module` and `module_path` are set to the decided roots: ROOT-L, the new `Patterns/Stage1/GranularityTheGrainChains.lean`, and `Patterns/Stage1/WfBornRule.lean`;
  - the old values are in `root_before_round6`;
  - the fields `root_reason`, `division_round6` and `check_round6` are added.

**Why `frozen_at` is not rewritten on these 7 rows:** it records when each statement was frozen, and none was re-frozen here. Rewriting it would be false. Each row gains `round6_merged_at` = `2026-12-06 21:38 PST` instead. The 9 new rows carry that time in `frozen_at`.

`check_frozen_6.py` confirms all of this field by field. In the 9 rows changed in place, the only existing fields that changed are `state` (374 and 326) and `root`, `module` and `module_path` (304 to 306 and 313). Every other row of the backup stands at its index, unchanged.

## 3. The hashes, verified three ways

1. **`freeze_hash.py`'s own functions** were run on each theorem row's text, both cuts. Every definition block's own hash recomputes. The OV-DEF joined hash recomputes by its `sha256_method`.
2. **`tools\freeze_hash.py` run as a program** (`--json` and `--json --v1`) gives equal hashes in two places: on each row's `file_frozen`, where the text stands once, character for character, and on this merge's compile file.
   - The program found the kept texts in `FM6_CMS.lean`, where they are now public: `read_step_motion`, `share_split_identity` and `zero_interval_passing` recompute rows 123, 134 and 133.
   - `check_frozen_6.py` ran it again on the written FROZEN.json.
3. **Against the check:** R523 `b043f954…`, PairingData `04fc82fd…`, OV-DEF `392fe606…`, R238 `803fc556…` and `factorData` `0aba90e4…` equal CHECK-FREEZE-6 section 4. The other six new rows equal the proposal's hashes, which the check recomputed.

`file_frozen` for the three corrected rows is this merge's compile file, where the corrected text stands: `FM6_R523.lean` for R523, and `FM6_Overlap.lean` for OV-DEF and R238. The proposal's file is kept in `file_proposed`.

## 4. The scratch compiles (`lake -d <root> env lean`, one Lean process at a time, never `lake build`)

| File | Root | What | Run (PST) | Exit | Errors | sorry | Axioms |
|---|---|---|---|---|---|---|---|
| `FM6_R523.lean` | patterns | the nine definition blocks (byte for byte) and the corrected R523, under the new module's imports | 21:26:58 to 21:27:18 | 0 | 0 | 1 (the WRITE text) | — |
| `FM6_Overlap.lean` | patterns | the corrected OV-DEF, the corrected `factorData`, and R238 with its proof (FP6's, byte for byte), under GeometryWhereWhenWhat's import and namespace | 21:27:20 to 21:27:43 | 0 | 0 | 0 | standard |
| `FM6_ModalEnergy.lean` | patterns | R220 in ObjectGeometry's context with the new `context`, and the frozen-class `example` | 21:27:44 to 21:28:05 | 0 | 0 | 1 (the WRITE text) | — |
| `FM6_Sep.lean` | patterns | the placed SeparateReadings without ` [Fintype K]`, with `intro K X …` | 21:28:06 to 21:28:25 | 0 | 0 | 0 | standard |
| `FM6_CMS.lean` | patterns | the placed CMS with the writer's edits: the PairingShift import, row 388 before R210, R210's proof as the one call, `private` removed twice | 21:28:27 to 21:28:45 | 0 | 0 | 0 | standard (row 388, R210, 123, 134 and every other line) |
| `FM6_ScaleRods.lean` | gemini | the placed ScaleRods with `joinedRods_toMatrix` public and row 387's text and proof | 21:29:12 to 21:37:47 | 0 | 0 | 0 | standard |

"Standard" means propext, Classical.choice and Quot.sound only.

## 5. The writing plan (`plan\ROUND6_WRITING_PLAN.md` and `.json`)

It has the form of STAGE1_WRITING_PLAN: parts by root, then modules, then statements in order. Each entry gives:
- the FROZEN row index;
- the kind (PLACE or WRITE) and the action;
- how: the proof's file and theorem, or the card;
- the card, the state, `sha256_full` and what the entry calls.

| Part | Lean root | Entries | PLACE | WRITE | New rows | Modules |
|---|---|---|---|---|---|---|
| ROOT-L round 6 | `LEAN\patterns` | 14 | 10 | 4 | 7 | 8: GeometryWhereWhenWhat (OV-DEF, R238), CollapseMinimumStep (row 388, R210's proof, two made public), SeparateReadings (row 389), GranularityTheGrainChains (new; R213 ×3, `d_le_dist` before `distinguishable_placements`), WfBornRule (R226, with the OddsJoin import), ObjectGeometry (R220), AttrExclusion (R555), SpaceChargeCoupling (new; R523) |
| ROOT-G round 6 | `LEAN\gemini` | 2 | 2 | 0 | 2 | ScaleRods (`joinedRods_toMatrix`, then row 387) |

- **Order check:** no call is placed at or after its caller, and no call crosses the two roots.
- **The placements come first** in ROOT-L, then the four new proofs (R238's is already in scratch). No statement of the plan calls one in another module.
- **The stage-1 plan is unchanged.** Where the two touch (R213 ×3 and R226, which were "root pending" there), this plan leads, and says so.
- **"Not in this plan"** lists:
  - FREEZE-PREP-6's rows left out (R267, R501, R589, R279, R644, R866, the 13 HOLD rows and R754), each with its reason;
  - the check's finding on SPEC e1 (v) to (vii).

## 6. The tally of states

| State | Before (381 rows) | After (390 rows) |
|---|---|---|
| frozen | 111 | 120 (+9 new) |
| proved | 166 | 165 (row 326 replaced) |
| reviewed | 33 | 32 (row 374 replaced) |
| placed | 43 | 43 |
| verified | 28 | 28 |
| replaced | — | 2 |

## 7. For the project manager (no change made for these)

1. **R220's draft card:** before it moves to `proof_cards\`, its gate line 8 should read "equal on c2's class, wider in 𝕜", and its "Root and file" should name the context (check point 1). The same holds for R238's draft card: both draft cards move on your word.
2. **Pages** (check point 1):
   - `object-geometry` 3.6 and Appendix C print b_j as a complex number. After this freeze they must print the pair.
   - G-c's "exactly when" is not carried by the frozen text. Either the page says "when", or a STRONGER text is frozen.
3. **SPEC e1 (v) to (vii)** (`uniform_turning_receiver_readings`, GeneralBatch4.lean:1602): no FROZEN row holds them (check point 7). Freeze that statement, or name where the clauses are held.
4. **R523's namespace:** the Stage1 modules use `namespace Stage1.<Module>`, and the frozen module note keeps the proposal's `SpaceChargeCoupling`. This has no effect on the hash. The writer or you decide.
5. **R238's twin** `DraftCopy.WhereWhenWhat.overlap_factorizes` stays inside R212's frozen file. It is cited as frozen nowhere. Drop it or re-point it at R212's next re-freeze (check point 2).
6. **Another Lean writer was active in the patterns root during this merge**, adding 15 stage-1 modules at 21:36. If its rows are merged into FROZEN.json next, that merge starts from `91570e89…` (390 rows). The round-6 rows are at indices 381 to 389.

## 8. Physics rules 7 to 9

- **Rule 7.** No premise is changed, added or dropped by this merge. The labels are the cards' and the check's (check section 7):
  - R523: EQP2 to EQP4, the electric Form and λ (UNTRACED); Hamilton's equations (IMPORT, named as its hypothesis);
  - R555: EX-P14 (UNTRACED);
  - R220: QUAD (UNTRACED);
  - R238: FACTOR (GEO-X-11, UNTRACED);
  - R210's widening: A3 and A4 inside `Pass` (UNTRACED);
  - R213: CB-INSIDE and others (UNTRACED);
  - R226: the three chance premises (UNTRACED).

  **Laws introduced: none. Unreviewed laws or imports a merge step rests on: none.**
- **Rule 8.** R263's two rows sit in the gr root: the matrix of the joined rods, whose factor Γ is the bridge `bridge_between_two_places` derives. Dropping `hn` and `hΓ` widens the row. Nothing here assumes one clock rate for every observer. Row 388 widens the general counterexample to P-INT.
- **Rule 9.** Nothing is frozen weaker than the check passed it:
  - correction 1 adds the clause the card asks;
  - corrections 2 and 3 make the definition the card's;
  - rows 387 and 389 are STRONGER than the rows they replace, and the replaced rows stay as the record;
  - choice A (the stronger R523 text) is recorded, not dropped; keeping `hJsum` and `hHsum` was the project manager's decision, on the check's stated reason.

## 9. For the author

Nothing is asked.

## 10. Tokens

About 140,000 tokens, estimated from the session; the harness's own count is not visible to me.
