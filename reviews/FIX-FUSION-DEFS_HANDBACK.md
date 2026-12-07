**State, Sun 6 Dec 2026, 01:20 PST (by `date`): DONE.** FIX-FUSION-DEFS. **Both narrow texts are widened (choice (a)); neither widening makes a statement false.** The two texts are not in `CollapseFusion.lean` and not in SPEC.md 3.3: they are in `DERIVE-FUSION-A1.md`, section 2's definition "An input the earlier collapses left" and 3.3's Statement (G). Both named only `Candidate`, narrower than the derivation's own 3.3 Physics sentence (CHECK-DERIVE-FUSION-A1 correction 2). That is what FIX-FUSION-A1's hand-back, section 6, says. Both now read "`Candidate` or `CollisionCandidate`". The scratch compiles, exit 0, 11 declarations, all on the three standard axioms, no `sorry`. Each old statement, as the old declaration's own type, follows from its widened one. No draft declaration uses either text, so the draft and its reply are unchanged (backed up; recompiled, exit 0; the code block equals the file byte for byte).

# FIX-FUSION-DEFS: the two texts narrower than DERIVE-FUSION-A1 3.3, widened

T = `TR\`. Working folder `LEAN\patterns_codex2\fix_fusion_defs\` (new).

- Nothing was written in `patterns`, `patterns_codex`, `gemini` or any `Drafts\` folder. No `lake build`. Before each Lean run I checked for `lean`/`lake` processes; other agents' runs were going at 01:17 and 01:18, and I waited.
- No specification and no review was edited. No Downloads folder was opened or listed.
- The decay olean of FIX-DRAFTS-3 (`fix_drafts_3\build\Drafts\CollapseDecay.olean`, `45877128…ed7a`, built from the corrected decay draft `3a4a6704…741e`, both unchanged) was read only, through `LEAN_PATH`.

## 0. Where the two texts are (the brief's location, corrected)

The brief places them in `CollapseFusion.lean` and measures them against SPEC.md 3.3. Neither holds:
- SPEC.md 3.3 is M-1 and M-2 (the filter on overlapped options). It has no text on what the earlier collapses left.
- The draft has no declaration whose statement or hypothesis is "an input the earlier collapses left". Its definitions (`Fus`, `Sep`, `Keep`, `cell`, `source`, `CollisionCandidate`, `CanProduceFrom`) match SPEC 3.1 and DERIVE-FUSION-A1 section 9 word for word or equivalently. The draft cites the closure only in prose (header lines 17 to 19: "which is what the earlier collapses left (DERIVED on SOUND and SUCC-INPUT, both UNTRACED: DERIVE-FUSION-A1 3.3)").
- The handback's two items are in `docs\collapse-fusion\derive\DERIVE-FUSION-A1.md`:
  - section 2, "*An input the earlier collapses left:* a family x each of whose members is a daughter of a family that met `Candidate` at an earlier collapse.";
  - 3.3, Statement (G), "each x_j is a daughter of some family y_j that met `Candidate g test b_j z_j y_j`".
- The text they fall short of is the derivation's 3.3 Physics sentence: "that outcome met the candidate of the reading taken there (`Candidate` at a decay; `CollisionCandidate` at an earlier collision under R2), and each has the field `whole`".

I therefore applied the brief's rule-9 choice to those two texts where they stand.

## 1. Backups (beside each file, made at 01:15 before any change; sha256 equal to the file then)

| Backup | sha256 |
|---|---|
| `docs\collapse-fusion\codex_draft\CollapseFusion.lean.before_defs` | `6e9d57a4…2523` |
| `docs\collapse-fusion\codex_draft\CODEX_REPLY.md.before_defs` | `dd2da30b…f344` |
| `docs\collapse-fusion\derive\DERIVE-FUSION-A1.md.before_defs` | `2989e421…c143` |

The derivation is the file that changed, so it was backed up too.

## 2. The choice: (a) for both

The wider closure is true, so no case is false and nothing needs to stay narrow. Its proof uses only the field `whole`, which both `Candidate` and `CollisionCandidate` have (CHECK-DERIVE-FUSION-A1 C2, `whole_of_collision_candidate`).

**The derivation, four places** (diff: `T\reviews\FIX-FUSION-DEFS_work\DERIVE-FUSION-A1.md.diff`):

| Place | Old | New |
|---|---|---|
| Section 2, the definition | "a family x each of whose members is a daughter of a family that met `Candidate` at an earlier collapse." | "a family x each of whose members is a daughter of a family that met, at an earlier collapse, the candidate of the reading taken there: `Candidate` (at a decay, or at an earlier collision read as R1) or `CollisionCandidate` (at an earlier collision under R2, with any incoming family) (3.3)." |
| 3.3, Statement (G) | "… that met `Candidate g test b_j z_j y_j` (at any earlier collapse, any event, any boundary, any carrier): every x_j passes `Complete g test`. Scratch: `incoming_complete_of_produced` (proof: `Candidate.whole`)." | "… that met `Candidate g test b_j z_j y_j` or `CollisionCandidate g test b_j x′_j z_j y_j` (at any earlier collapse, any event, any boundary, any carrier, any earlier incoming family x′_j): every x_j passes `Complete g test`. Scratch: `incoming_complete_of_left` (FIX-FUSION-DEFS; proof: the field `whole`, which both candidates have, CHECK-DERIVE-FUSION-A1 C2); its `Candidate` case is `incoming_complete_of_produced` (proof: `Candidate.whole`), which follows from it (`old_incoming_complete_of_produced`)." |
| 0.1, the citation of the closure | "(3.3, `incoming_complete_of_produced`)" | "(3.3, `incoming_complete_of_left`; its `Candidate` case `incoming_complete_of_produced`)" |
| Under the State line | — | a second "**Corrected:**" paragraph (01:19 PST) naming this fix, the backup and the scratch |

After: `DERIVE-FUSION-A1.md` sha256 `2bf7ddd8…db28`, 287 lines. `project\tools\check_words.py` on the changed lines: 0 hits.

**Statements that use the definition, and where each now stands:**
- 3.3 Statement (G): widened above, re-proved (`incoming_complete_of_left`).
- 3.5 Statement (G), "every family x whose members all pass `Complete` (every input the earlier collapses left: 3.3)": its class is `hx` and its Lean (`r1_fails_or_agrees`, FU-1R with `hx`) is unchanged. The parenthesis now names the wider class, and the widened closure feeds `hx` on all of it (`collision_readings_of_left`).
- 0.2 ("At every input the earlier collapses left …"), the 3.5 Consequence paragraph, 3.7 ("3.3 uses only the earlier collapse's `whole`") and section 6, second bullet ("An observation at an input the collapses left cannot exclude R2's condition (3.3)"): no words change. Each now reaches inputs left by an earlier collision under R2, as 3.3's Physics sentence already said.
- Section 9's FU-1R card, "in Lean the form with `earlier` is equivalent, CHECK-DERIVE-FUSION-A1 C2": still exact. The widened `earlier` is equivalent too (`left_iff_members`). Not changed (correction 3's words).

## 3. The scratch: `LEAN\patterns_codex2\fix_fusion_defs\FusionDefs.lean`

sha256 `be335201…4637`, 184 lines; copied to `T\reviews\FIX-FUSION-DEFS_work\`.

What it imports:
- `CollapseFusion`: the draft, T's file byte for byte (`cmp`), compiled in my folder;
- `Old.FusionReadings`: DERIVE-FUSION-A1's own scratch, byte for byte (`8fcca12d…10cc`), compiled in my folder. Its `incoming_complete_of_produced` is 3.3's Statement (G) as it stood, and its `collision_readings` is FU-1R with `earlier`.

Each old statement is therefore the old declaration's own type (`type_of%`), not a restatement.

| Declaration | What it shows |
|---|---|
| `MetCandidate`, `MetCandidate.whole` | the candidate of the reading taken at the earlier collapse (`Candidate` ∨ ∃ m′ x′, `CollisionCandidate`); both have `whole` |
| `LeftByEarlier`, `LeftByEarlierOld`, `left_of_left_old` | section 2's definition widened, as it stood, and old ⇒ new |
| `incoming_complete_of_left` | 3.3's Statement (G), widened |
| `old_incoming_complete_of_produced : type_of% @DeriveFusionA1.incoming_complete_of_produced` | the old Statement (G) from the widened one |
| `collision_readings_of_left` | FU-1R with `earlier` (three clauses), on the widened definition |
| `old_collision_readings : type_of% @DeriveFusionA1.collision_readings` | the old FU-1R with `earlier` from it (on the deriver's own copy of `CollisionCandidate`, the same five fields) |
| `old_excludes_failing_carrier`, `new_includes_failing_carrier` | where the widening acts (below) |
| `candidate_witness`, `left_old_iff_members`, `left_iff_members` | with free witnesses, old, new and "every member passes `Complete`" are one class (C2, re-proved) |

**Compile.** Each run is from `LEAN\patterns_codex2\` in PowerShell with `lake -d LEAN\patterns env lean`. The outputs are in the folder and in `FIX-FUSION-DEFS_work\`. All three runs are on Sun 6 Dec 2026, PST:

| Run | Time | LEAN_PATH | Command | Result | Output file |
|---|---|---|---|---|---|
| draft | 01:18:35 to 01:18:41 | `fix_drafts_3\build` | `-R fix_fusion_defs -o fix_fusion_defs/build/CollapseFusion.olean fix_fusion_defs/CollapseFusion.lean` | exit 0; 20 axiom lines, all `[propext, Classical.choice, Quot.sound]`; no warning, no `sorry`; olean `e4ca3269…18c2`, the same as FIX-FUSION-A1's | `fusion_run.txt` |
| deriver's scratch | 01:18:41 to 01:18:47 | `fix_drafts_3\build` | `-R fix_fusion_defs -o fix_fusion_defs/build/Old/FusionReadings.olean fix_fusion_defs/Old/FusionReadings.lean` | exit 0; 15 lines, the same as its record | `old_readings_run.txt` |
| `FusionDefs.lean` | 01:18:47 to 01:18:53 | `fix_fusion_defs\build;fix_drafts_3\build` (mine first) | `fix_fusion_defs/FusionDefs.lean` | exit 0; 11 axiom lines, all standard; no warning, no `sorry` | `defs_run.txt` |

A first run of each at 01:17 gave the same result.

## 4. What the widening changes, in so many words (rule 9)

- **In Lean, no class changes.** The existential leaves the earlier carrier and boundary free, so the old definition, the widened one and "every member passes `Complete`" are equivalent (`left_old_iff_members`, `left_iff_members`; C2 found this for the old one). No Lean statement was weaker, and none is stronger now.
- **In the text, the class widens.** SUCC-INPUT and SOUND name the earlier collapse's own outcome as the witness. With that outcome's carrier and boundary given:
  - the old text admitted no outcome of an earlier collision whose carrier fails `Complete` (`old_excludes_failing_carrier`);
  - the widened text admits each such outcome that meets `CollisionCandidate` (`new_includes_failing_carrier`). That such outcomes exist is CHECK-DERIVE-FUSION-A1 C4, `r2_candidate_where_r1_none`.

  So under R2, the reading taken, the old wording left out every input that an earlier collision whose joint failed had left. 3.5, 0.2, 3.7 and section 6 now reach those inputs.
- **Nothing was weakened.** Two statements were widened, and each old form follows from its new one.

## 5. The draft and its reply

- Unchanged; sha256 equal to the backups (`6e9d57a4…2523`, `dd2da30b…f344`).
- No declaration uses either text. The header's prose sentence on the closure cites DERIVE-FUSION-A1 3.3, which now carries it in full.
- The reply's code block equals the file byte for byte (34 201 bytes, sha256 `6e9d57a4…2523`, checked by script).
- G8 is unchanged: N = 7, S = 0, W = 5, T = 0. The widened closure is not a card, since 3.3's Lean step is the field `whole` (DERIVE-FUSION-A1 0.4).

## 6. Premises and laws

- **Added premises:** none. SUCC-INPUT and SOUND keep their labels (UNTRACED), and 3.3 stays DERIVED conditional on them by name.
- **Law list:** none new.
- **Not touched:** no premise of general relativity. The first paper appears nowhere. No number enters, so full precision holds trivially.
- **SPEC:** no correction is needed from this fix. SPEC 3.3 has no such text, and SPEC 3.1's "each x_j `Complete`" is the class the widened closure feeds.

## 7. Files

- `LEAN\patterns_codex2\fix_fusion_defs\` holds:
  - `CollapseFusion.lean` (= T's draft);
  - `Old\FusionReadings.lean` (= the deriver's scratch);
  - `FusionDefs.lean`;
  - `build\` (`CollapseFusion.olean`, `Old\FusionReadings.olean`);
  - three run outputs.
- `T\reviews\FIX-FUSION-DEFS_work\` holds `FusionDefs.lean`, the three run outputs and `DERIVE-FUSION-A1.md.diff`.
- Changed in T: `docs\collapse-fusion\derive\DERIVE-FUSION-A1.md` only. New in T: the three `.before_defs` backups, this hand-back and its `_work` folder.
