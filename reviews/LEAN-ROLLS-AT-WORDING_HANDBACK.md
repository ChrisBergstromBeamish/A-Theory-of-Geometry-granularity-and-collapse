**State, Sat 5 Dec 2026, 23:10 PST (by `date`): DONE.** LEAN-ROLLS-AT-WORDING, the one Lean writer of `LEAN\patterns` for this task. I applied CHECK-LIB-ROLLS-OCCUR-AT's corrections C1 to C8 (C7 too) with the reviewer's own text. C9, C10 and C11 are listed, not applied, because they fall outside this brief's places. R6 is added as one general theorem: it compiled in the module with only a rename. No statement of any existing declaration changed. Nothing proved is weakened.

# LEAN-ROLLS-AT-WORDING

## 1. Files, backups, hashes

| File | Backup (beside it) | sha256 before | sha256 after |
|---|---|---|---|
| `LEAN\patterns\collapse\collapse-from-observation\CollapseFromObservation\ConservationAxiom.lean` (207 to 238 lines) | `ConservationAxiom.lean.before_wording` | `ffbe1ff828c290f3…1cd1224` (the reviewed file, byte for byte) | `ad771b1db2d6ba63e7f4d65a1f2f1df01da1cbfc78283d2408b462b44991eac2` |
| `LEAN\patterns\collapse\collapse-from-observation\README.md` | `README.md.before_wording` | `d1805383…2e7c981b` | `19562a9f…c3d187fd` |
| `T\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md` | `OBJECT_COLLAPSE_v0.3_candidate.md.before_wording` | `d0703177…01999f5ae` | `faab95f9…801391938` |

I did not touch `Handedness.lean`, `patterns\reports\` (including `reports\unified\axioms_premises\`), `patterns_codex`, `patterns_codex2` (I only read the reviewer's folder), `gemini` or any `Drafts\`. My check files are in `T\reviews\LEAN-ROLLS-AT-WORDING_work\`: `ConservationAxiom_new.lean`, `run1_scratch.txt`, `build1.txt`, `check_axioms.lean`, `check_axioms_out.txt` and `leanchecker.txt`.

## 2. Each correction, where it went

- **C1.** The `Conservation` docstring now reads `Occurs b c` as "the collapse of the input `b` can have the outcome `c` in nature: one collapse lands on one face, and `Occurs b c` holds for every outcome its collapse can have." The `RollsOccurAt` docstring now reads "(msg_55, HINT): every roll the dice allows from `b` is an outcome its collapse can have." This is the reviewer's text.
- **C2.** The header's ROLLS-OCCUR bullet gains the sentence on the two directions: SUPPORT gives "only", and ROLLS-OCCUR gives the converse (msg_55).
- **C3.** COL-14's Theorem 1 now says "for every conserved q". The label gains the dice clause: "(SUPPORT, msg_55 and msg_919, HINT; msg_55 "Collapse rolls the dice", HINT)". I also updated every Lean line number to the new file: :65, :74, :80, :90, :101, :112, :141, :146, :155 and :196, with the CollapseAxiom lines unchanged. I added one item beyond the review: `rollsOccurAt_class_iff` (:225; R6). Without it, COL-14's index would miss a declaration of the module. It is easy to revert.
- **C4, C5, C6.** Applied in the header and docstrings, with the reviewer's text (see 4).
- **C7.** Applied to the `rollsOccurAt_nonvacuous` docstring, after "differs between the options." One point for a later wording round: the next sentence, "For that reading…", now follows the mention of R3's signed total, so "that reading" reads less clearly. I left it as it is, because the brief said exact text.
- **C8.** Applied to the README: line 1011, the dateline, the structure bullets, the two premise rows, the law list and the Checks paragraph. The retired word for the collapse no longer appears in the section. I made three additions beyond the reviewer's text, each needed so the README is true of the module as it now stands:
  - one sentence on the dateline, about this round;
  - one bullet for `rollsOccurAt_class_iff`;
  - in Checks, after the reviewer's sentences, this round's build, the axioms of the 11 declarations, the replay, and the new SHA-256 in place of `ffbe1ff…`, which is no longer the file's hash.

## 3. R6: added

`rollsOccurAt_class_iff` is the reviewer's `R6_class_on_iff`, renamed. I checked it line by line against `CheckLibRollsAt.lean` lines 274 to 285: no other change. Its docstring credits CHECK-LIB-ROLLS-OCCUR-AT, R6. It holds for every `n`, `passes`, `Conserved` and every class `S`: `(∃ Occurs, Conservation Occurs Conserved ∧ ∀ b, S b → RollsOccurAt passes Occurs b) ↔ ∀ b, S b → ∀ q, Conserved q → FaceCondition passes q b`. With `S = (· = b)` it is the statement at one input.

Proof gate: N = 1 (general), S = W = T = 0.

The following are not added. They are offered to GATE-COL as general forms (section 4 of the review), for a later round:
- `R6_class_at_iff` with `rollsFrom`, which is the instance S = {b};
- `R6_constant_face_iff`, `R6_every_normalized_wave`, `R6_normalized_of_hypotheses`;
- `R5_needed_at`.

The premise table is unchanged: A3 is the author's AXIOM, with its per-roll reading UNTRACED; `RollsOccurAt` (registry 2.1 with msg_55), `Roll` and COUNT-FORM are UNTRACED readings. Law list: no new law and no IMPORT. No premise of general relativity is used, paper 1 does not appear, and no number enters.

## 4. Rule 9: sentences narrowed to what the Lean proves

- **C4, header.** Before: "two faces the dice can land on carry the same value of every conserved total. With the axiom, a superposition spans only faces with the same conserved totals." Now: "at an input where ROLLS-OCCUR holds, two faces the dice can land on carry the same value of every conserved total. With the axiom, the faces a superposition occupies that granularity passes carry the same conserved totals."
- **C4, the `faces_agree_of_conservation` docstring.** Before: "a superposition spans only faces with the same conserved totals". Now: "the faces the superposition `b` occupies that granularity passes carry the same conserved totals".
- Why C4: the theorem takes `passes j` and `passes k`, so faces that granularity removes were never constrained by the Lean.
- **C6, the section on the universal reading.** Before: "held only for zero conserved readings, and any nonzero conserved total (an electric charge) made their hypotheses unsatisfiable." Now: "…once one option passes granularity, … unsatisfiable with one passing option (with none there is no roll at all)." Why: `rollsOccur_degenerate` takes `passes j`.
- **C5** removes "at each input" from the needed half. That claim was false at whole inputs (`dice_keeps_on_whole`). The replacement names the per-input form, which comes from `mixed_every_whole_outcome_changes` with `single_is_roll`.

None of these changes a statement. The broader C4 sentence still stands in `PRINCIPLES_DRAFT_v0.6.md` C4, Level 2. Changing it needs the author's yes.

## 5. Builds and checks (one Lean process at a time)

1. Before editing, `lake build --no-build CollapseFromObservation.ConservationAxiom ParticlePatterns.Handedness CollapseFromObservation ParticlePatterns --log-level=error`: exit 0, all up to date.
2. Scratch copy, compiled with the root's options: exit 0, no message, no line over 100 characters.
3. The copy went into the root at 23:06:20. Then `lake build CollapseFromObservation.ConservationAxiom ParticlePatterns.Handedness CollapseFromObservation ParticlePatterns --log-level=error` from `LEAN\patterns` gave **exit 0** at 23:06:48 (28 s), rebuilding exactly these four. The root was unbroken throughout.
4. `#print axioms` on all 11 declarations of the built module: every one is on `[propext, Classical.choice, Quot.sound]` only. An environment listing confirms these 11 are all of the module's declarations: 3 definitions and 8 theorems.
5. `lake env leanchecker CollapseFromObservation.ConservationAxiom`: exit 0, no message, 21 s.
6. No `sorry`, `admit`, `native_decide` or `axiom` declaration.

## 6. Not applied, for later rounds

- **C9.** `Handedness.lean`, lines 483 to 484. It is optional, and the file is not in this brief.
- **C10.** `AXIOMS_GR_v0.1.html` line 1003, the "Line today" cell for `collapse_keeps_of_conservation`. It should now be **90**, not 82: this round moved the line. To be done at the page's next version.
- **C11.** The 26 files below, 70 occurrences, found by a case-insensitive search for "rolls occur" under `LEAN\patterns\wf\`. Not edited. At each file's next edition, they should state `RollsOccurAt passes Occurs b`, at the input that collapses.
  - `pages\electric\article\Electric_Charge_Article_v0.1.html`: 547, 817, 1161
  - `pages\electric\article\Electric_Charge_Article_v0.2.html`: 579, 1181, 1673
  - `pages\electric\article\parts\p05_s3.html` 56; `parts\p06_s4.html` 72; `parts\p09_s7.html` 27
  - `pages\electric\article\parts_v02\p05_s3.html` 56; `parts_v02\p06_s4.html` 404; `parts_v02\p09_s7.html` 27
  - `pages\gr1_conservation_and_einsteins_equations\article\Conservation_Does_Not_Imply_Einsteins_Equations_v0.1.html`: 602, 807, 867 (card A.14), 868, 1155, 1251, 1285, 1292, 1548, 1550, 1562
  - same folder, `cards.json`: 167, 4518, 4519, 4522, 4523, 4524, 4540, 4541, 4542; `cards_list.txt` 220; `cards_order.json` 122
  - same folder, `parts\p06_s4.html` 24, 229, 289, 290; `parts\p06_s4.tmpl.html` 17; `parts\p07_s5.html` 18; `parts\p08_s6.html` 55; `parts\p09_s7.html` 28, 35; `parts\p12_appx.html` 204, 206, 218
  - same folder, `tools\extract_cards.py` 38; `tools\gen_cards.py` 27, 118, 248
  - `pages\master_the_whole_story\review_work\GR1.txt`: 490, 894, 1110, 1120, 2922, 3068, 3116, 3126, 3505, 3510, 3528
  - `specs\electric\Electric_Charge_TECHNICAL_SPEC_v0.1.html` 259, 942; `specs\electric\broken\…_BROKEN-2_nokind.html` 259, 942; `specs\electric\broken\…_BROKEN-3_number.html` 259, 942
  - `specs\tools_sp2\sp2_entries.json` 2705; `specs\tools_sp2\sp2_units.json` 1653, 2596
  - Also, C11's last item: `PRINCIPLES_DRAFT_v0.6.md` C4 ("from A3 and A5") and its Level 2 sentence, for the author's yes.
- **Records left stale by design.** `collapse-from-observation\reports\CONSERVATION-AXIOM\register.json` still holds the 1 December hash; the README says so. The older `OBJECT_COLLAPSE_v0.2_candidate.md` still cites `ConservationAxiom.lean:53`.
