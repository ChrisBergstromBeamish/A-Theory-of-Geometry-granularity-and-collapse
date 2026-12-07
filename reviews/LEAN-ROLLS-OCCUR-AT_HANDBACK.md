**State, Sat 5 Dec 2026, 22:07 PST (by `date`): DONE.** LEAN-ROLLS-OCCUR-AT, the one Lean writer of `LEAN\patterns` for this task. Read first: `docs\collapse-decay\reviews\CHECK-DRAFT-COLLAPSE-DECAY.md` (whole: C1, K1, K1b, K4a to K4e, K5, K6, "C1 reaches beyond this draft"), the checker's scratch `LEAN\patterns_codex2\check_collapse_decay\CollapseDecayCheck.lean` (lines 700 to 978), `ConservationAxiom.lean` (whole), `CollapseAxiom.lean` (1 to 104, 290 to 469), `Handedness.lean` (440 to 503), COL-14 of the candidate, and the published page's sentences. Nothing of the theory is weakened: every changed statement has a weaker hypothesis and the same conclusion.

# LEAN-ROLLS-OCCUR-AT: ROLLS-OCCUR read at the input that collapses

## 1. What changed (file and line)

**`LEAN\patterns\collapse\collapse-from-observation\CollapseFromObservation\ConservationAxiom.lean`** (107 lines before, 207 after; sha256 before `9c3f36c2…5e474f`, after `ffbe1ff8…1cd1224`).

| Line | Declaration | Change |
|---|---|---|
| 5 to 46 | header | ROLLS-OCCUR is now `RollsOccurAt` at the input `b` (registry 2.1, first clause, said of the wave that collapses; the dice clause; UNTRACED as a formalization); Theorems 1 and 2 are said "at an input where ROLLS-OCCUR holds"; "needed and sufficient" is said "at each input"; a pointer to the section on the universal reading (CHECK-DRAFT-COLLAPSE-DECAY, C1 and K1) |
| 58 | `Conservation` | unchanged |
| 66 | `RollsOccurAt passes Occurs b : Prop := ∀ c, Roll passes b c → Occurs b c` | NEW (ROLLS-OCCUR at the input `b`; UNTRACED as a formalization) |
| 72 | `face_condition_of_conservation` | same name; hypothesis `(b) (hocc : RollsOccurAt passes Occurs b)` in place of `(hocc : RollsOccur passes Occurs)`; conclusion `FaceCondition passes q b` unchanged |
| 82 | `collapse_keeps_of_conservation` | same name; `(b) (hocc : RollsOccurAt passes Occurs b) … (c) (hc : Roll passes b c) : wtotal q c = wtotal q b`; same proof route (face condition, then `keeps_on_every_roll_iff`) |
| 93 | `faces_agree_of_conservation` | same name; at the input `b` with `RollsOccurAt passes Occurs b`; conclusion `q j = q k` unchanged |
| 104 | `conservation_axiom_needed_and_sufficient` | same name; stated PER INPUT: `(b) (hocc : RollsOccurAt passes Occurs b) : (∀ q, Conserved q → ∀ c, Roll passes b c → wtotal q c = wtotal q b) ∧ ¬ ∀ passes' b', SharesSumOne b' → …` (the hypothesis is not quantified back over every input) |
| 113 | section "The universal reading, kept: degenerate with the axiom" | NEW prose: K1's two inputs (2·e_j gives q_j = 4 q_j; e_j + e_i gives q_i = 0), K1b (normalized inputs do not repair it), why each theorem is now stronger |
| 132 | `RollsOccur` | kept, moved below the theorems; docstring now says DEGENERATE with `Conservation` (`rollsOccur_degenerate`) |
| 137 | `rollsOccurAt_of_rollsOccur` | NEW: `RollsOccur passes Occurs → ∀ b, RollsOccurAt passes Occurs b` (K4a) |
| 146 | `rollsOccur_degenerate` | NEW (K1, credited to CHECK-DRAFT-COLLAPSE-DECAY): `Conservation Occurs Conserved → RollsOccur passes Occurs → Conserved q → passes j → ∀ i, q i = 0` |
| 185 | `rollsOccurAt_nonvacuous` | NEW (K5's two-option member): ∃ passes, Occurs, Conserved, b, q with every option passing, `SharesSumOne b`, `Conservation`, `RollsOccurAt passes Occurs b`, `Roll passes b b` (a roll exists), `Conserved q`, `wtotal q b ≠ 0`, `q 0 ≠ q 1`, and no `Occurs'` with `Conservation Occurs' Conserved ∧ RollsOccur passes Occurs'`. Witness: both options pass; b = e_0 (whole on option 0); q = (1, 2); `Occurs` the rolls from b. Mathematics only: a member of the class, not a case of the theory |

**`LEAN\patterns\particle-patterns\ParticlePatterns\Handedness.lean`** (sha256 before `c7170f56…a7d8`, after `dd45e47e…7609`).

| Line | Declaration | Change |
|---|---|---|
| 481 to 486 | docstring of `separation_test` | names ROLLS-OCCUR at the registered wave `b` and the degeneracy of the universal form |
| 492 | `separation_test` | `(roll : ConservationAxiom.RollsOccurAt passes occurs b)` in place of `(roll : ConservationAxiom.RollsOccur passes occurs)`; conclusion unchanged (stronger) |
| 495 | its proof | `face_condition_of_conservation passes occurs conserved hc b roll hq` |

**`CollapseAxiom.lean`: not changed.** It does not use `RollsOccur`; its one mention (line 52, "The face condition is what the conservation axiom says, applied to the collapse (CONSERVATION-AXIOM, `face_condition_of_conservation`)") holds of the repaired statement.

**Callers.** `grep -rn RollsOccur` over the root, outside `reports\` and `.lake\`, finds only `ConservationAxiom.lean` and `Handedness.lean`; nothing else in the root calls the four theorems, and nothing imports the aggregates `CollapseFromObservation` or `ParticlePatterns`. No caller had to stop: both moved without weakening.

**Every changed statement is stronger.** Checked in Lean (scratch, not for the library; `LEAN-ROLLS-OCCUR-AT_work\old_from_new.lean`, exit 0, all four on the three standard axioms): each earlier statement (on the universal `RollsOccur`) follows from the repaired one in one line through `rollsOccurAt_of_rollsOccur`. `separation_test` likewise (its old hypothesis gives the new one at `b`).

**Library candidate.** `T\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`, line 258 (COL-14): backed up first beside it as `OBJECT_COLLAPSE_v0.3_candidate.before_rolls_at.md` (sha256 `04a40e2f…892e04f`, identical to the file before the change). COL-14's formal reading is now `RollsOccurAt passes Occurs b := ∀ c, Roll passes b c → Occurs b c` (ROLLS-OCCUR at the input b, the wave that collapses), Theorem 1 at every input b with it, Theorem 2 "every roll from that input"; one sentence on why (K1: the universal form with `Conservation` makes every conserved reading zero once one option passes, `rollsOccur_degenerate`; the per-input form is weaker, so each theorem is stronger, and holds with a nonzero conserved total, `rollsOccurAt_nonvacuous`); label "RollsOccurAt's content REGISTRY 2.1 (first clause, said of the wave that collapses), its formal reading UNTRACED"; the Lean lines updated (the old ones, :53, :59, :64, :74, :85, :96, were already one line off the file before this task). The files under `patterns\reports\unified\axioms_premises\` are not touched.

Backups of the two Lean files and every check file: `T\reviews\LEAN-ROLLS-OCCUR-AT_work\` (`ConservationAxiom.lean.before`, `Handedness.lean.before`, `build1.txt`, `check_axioms.lean`, `check_axioms_out.txt`, `old_from_new.lean`, `old_from_new_out.txt`, `scratch_run2.txt`).

## 2. Builds and exit codes

One Lean process at a time; never a full `lake build`.
1. Before editing: `lake build --no-build CollapseFromObservation.ConservationAxiom ParticlePatterns.Handedness CollapseFromObservation ParticlePatterns --log-level=error` from `LEAN\patterns`: exit 0, "All targets up-to-date".
2. The new file compiled first as a scratch copy (`lake env lean`, from the root, nothing written in the root): exit 0, no warning, no line over 100 characters.
3. First edit of the root 22:02:22 PST; `lake build CollapseFromObservation.ConservationAxiom ParticlePatterns.Handedness CollapseFromObservation ParticlePatterns --log-level=error`: **exit 0**, 23 s, finished 22:02:48 PST. Rebuilt: `CollapseFromObservation.ConservationAxiom` (4.4 s), `CollapseFromObservation` (5.4 s), `ParticlePatterns.Handedness` (6.3 s), `ParticlePatterns` (5.4 s); everything else up to date. The root was not left broken: 26 s between the first edit and the last successful build.
4. `lake env lean LEAN-ROLLS-OCCUR-AT_work\check_axioms.lean` against the built root: exit 0.

## 3. Axiom lines (`#print axioms`, from the built root)

```
'CollapseFromObservation.ConservationAxiom.face_condition_of_conservation' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseFromObservation.ConservationAxiom.collapse_keeps_of_conservation' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseFromObservation.ConservationAxiom.faces_agree_of_conservation' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseFromObservation.ConservationAxiom.conservation_axiom_needed_and_sufficient' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseFromObservation.ConservationAxiom.rollsOccurAt_of_rollsOccur' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseFromObservation.ConservationAxiom.rollsOccur_degenerate' depends on axioms: [propext, Classical.choice, Quot.sound]
'CollapseFromObservation.ConservationAxiom.rollsOccurAt_nonvacuous' depends on axioms: [propext, Classical.choice, Quot.sound]
'ParticlePatterns.Handedness.separation_test' depends on axioms: [propext, Classical.choice, Quot.sound]
```

No `sorry` in either file. No Lean `axiom` declaration.

## 4. The published page

`general-relativity` repository, `Relativity/Textbook-Solution-Does-Not-Conserve-Energy/AXIOMS_GR_v0.1.html` (local clone `SITES\general-relativity`), lines 44 and 283: "**Charge and the signed baryon count.** The totals of the readings are kept in every collapse (C4; `collapse_keeps_of_conservation`)."; line 844: "The collapse moves content and never removes it (C4; `collapse_keeps_of_conservation`)."

**The sentence holds of the repaired statement, and now with a nonzero charge.** Every collapse has its input, the wave that collapses; registry 2.1 says that collapse occurs and rolls the dice, which is `RollsOccurAt` at that input; the repaired `collapse_keeps_of_conservation` then gives `wtotal q c = wtotal q b` for every roll c from it and every conserved reading q. On the earlier statement the sentence was carried only by zero readings: a nonzero charge made its hypotheses unsatisfiable (K1). `rollsOccurAt_nonvacuous` shows the repaired hypotheses hold together with a nonzero conserved total. The name is kept, so the citation stands. One detail goes stale: the page's table of cited names (line 1003) gives "Line today: 75" for `collapse_keeps_of_conservation`; it is now line 82. Not edited (a published page; not in this brief).

## 5. Where the universal reading is named (search of T for `ROLLS-OCCUR` and `RollsOccur`, 22:07 PST)

Not edited (specifications, drafts, reviews and messages are another agent's or are records).

**Specifications.** All seven current `SPEC.md` files that name ROLLS-OCCUR were already aligned by SERIES-ALIGN-2 (stamp 22:04 PST) to `RollsOccurAt passes Occurs b`, the same name and form as the library now has; each names the universal form only as the degenerate one:
- `docs\collapse-decay\SPEC.md` lines 3, 39, 51, 54, 75
- `docs\collapse-fusion\SPEC.md` lines 3, 38
- `docs\particle-electron\SPEC.md` lines 1, 41
- `docs\quark-up\SPEC.md` lines 1, 80
- `docs\space-charge\SPEC.md` lines 3, 43
- `docs\unit-electric-charge\SPEC.md` lines 3, 48

Their backups still carry the universal reading (records): `docs\collapse-decay\SPEC.before_align2.md` 39, 51, 54; `docs\collapse-fusion\SPEC.before_align2.md` 38; `docs\particle-electron\SPEC.before_align2.md` 41; `docs\space-charge\SPEC.before_align2.md` 43; `docs\unit-electric-charge\SPEC.before_align2.md` 48.

**Drafts that state the universal form in Lean** (they need C1; see 6 on compiling):
- `docs\collapse-decay\codex_draft\CollapseDecay.lean` lines 94, 110, 130, 247, 578, 589, 606 (`occurs : RollsOccur passes Occurs`), 676 (open item); old-signature calls at 98 (`collapse_keeps_of_conservation … ax occurs hq b c roll`) and 114 (`face_condition_of_conservation … ax occurs hq b …`). Same file: `LEAN\patterns_codex\Drafts\CollapseDecay.lean`, same lines.
- `docs\collapse-decay\codex_draft\CODEX_REPLY.md` lines 5, 16, 17, 18, 47 (prose), 167, 183, 203, 320, 651, 662, 679, 749 (code block).
- `docs\collapse-fusion\codex_draft\CollapseFusion.lean` lines 177, 221, 328, 448 (imports `Drafts.CollapseDecay`; calls `CollapseDecay.supported_family_total … ax occurs` at 185, 238). Same file: `LEAN\patterns_codex\Drafts\CollapseFusion.lean`, same lines.
- `docs\collapse-fusion\codex_draft\CODEX_REPLY.md` lines 28, 31, 240, 284, 391, 511.
- `docs\quark-up\codex_draft\QuarkUp.lean` line 240 (docstring); its own universal form at 245 (`hOccurs : ∀ x y, roll x y → occurs x y`, `branchTotals`) and 852 (`bothBranches`); same in `LEAN\patterns_codex\Drafts\QuarkUp.lean`. `docs\quark-up\codex_draft\CODEX_REPLY.md` lines 28, 299.

**Codex messages (records of what Codex was sent):** `codex\draft_collapse_decay\MESSAGE.md` 431, 443, 446; `codex\draft_collapse_fusion\MESSAGE.md` 431, 582, 598, 618, 735, 1066, 1077, 1094, 1164; `codex\draft_attr_standing_waves\MESSAGE.md` 567; `codex\draft_pattern_charge\MESSAGE.md` 512; `codex\draft_general_batch_1\MESSAGE.md` 447.

**Reviews:** `docs\collapse-decay\reviews\CHECK-DRAFT-COLLAPSE-DECAY.md` (the finding; 12 lines); `docs\quark-up\reviews\CHECK-DRAFT-QUARK-UP.md` 32, 82, 153 (passes the universal form; its C5 did not see the degeneracy).

**Library:** `library\objects_candidate\OBJECT_COLLAPSE_v0.2_candidate.md` 258 (the older candidate, universal form; not edited); `OBJECT_COLLAPSE_v0.3_candidate.md` 258 (corrected here; names the universal form only as degenerate); `OBJECT_COLLAPSE_v0.3_candidate.before_rolls_at.md` 258 (the backup).

**Catalog** (generated indexes; they reflect the old reading until regenerated): `catalog\edges.jsonl` (16 lines), `catalog\lean_deps_patterns.jsonl` (128 to 132, 41560), `catalog\statements_lean.jsonl` (5369, 5994), `catalog\statements_prose.jsonl` (478, 4649, 4793), `catalog\statements_reports.jsonl` (19 lines, 8274 to 12646), `catalog\statements_words.jsonl` (849); two binary caches in `catalog\.cache\`.

**Outside T, for the record:** `GR-Dec 3\reviews\AUDIT-D_helpers\S-A\notes_appA_and_lean.md` line 7 ("RollsOccur (INPUT)"); `GR-Dec 3\HANDOFF.md` 1243, 1255, 1258, 1259 (the session log); `LEAN\patterns\reports\unified\axioms_premises\` (9 files, 13 occurrences; change only on the author's yes); `LEAN\patterns_codex2\` keeps its own older copy of `ConservationAxiom.lean` and `Handedness.lean` (not this root).

## 6. For the project manager

- **Drafts that will no longer compile against the root until C1 is applied** (expected; the drafts' checks carry the correction): the collapse-decay draft (both copies) at lines 98 and 114, and so the collapse-fusion draft (it imports it); the checker's copies `LEAN\patterns_codex2\check_collapse_decay\CollapseDecay.lean` and `CollapseDecayCheck.lean` (same two lines). C1's replacement compiles as written: `(occurs : ∀ c, Roll passes b c → Occurs b c)` is `RollsOccurAt passes Occurs b` by definition, and the library calls are now `face_condition_of_conservation passes Occurs Conserved ax b occurs hq` and `collapse_keeps_of_conservation passes Occurs Conserved ax b occurs hq c roll`. A draft that keeps the universal hypothesis can pass `rollsOccurAt_of_rollsOccur occurs b`, but that keeps the degeneracy. `QuarkUpCheck.lean` (patterns_codex2) uses `RollsOccur` only as a hypothesis type (still defined) and calls none of the four theorems, so it still compiles; its `k1_library_instance` states the universal form.
- **Premise table of the repaired module:** `Conservation` (A3, the author's AXIOM; per-roll reading UNTRACED); `RollsOccurAt` (registry 2.1, first clause, said of the wave that collapses, with the dice clause SUPPORT; HINT msg_55, msg_919; UNTRACED as a formalization); `Roll` = HAPPENS, WHOLE-OPTIONS, SUPPORT (UNTRACED readings); COUNT-FORM (UNTRACED). **Law list:** none new. No premise of general relativity is used; the first paper appears nowhere. No number enters a calculation.
- **Not yet understood (unchanged by this task):** whether ROLLS-OCCUR should be carried over a stated class of prepared waves beyond the wave that collapses (CHECK-DRAFT-COLLAPSE-DECAY section 8, item 1); this task takes registry 2.1's own subject, the wave that collapses.
