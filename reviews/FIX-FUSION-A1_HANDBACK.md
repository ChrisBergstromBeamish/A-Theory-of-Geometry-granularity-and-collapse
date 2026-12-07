**State, Sun 6 Dec 2026, 01:09 PST (by `date`): DONE.** FIX-FUSION-A1. Read first: `docs\collapse-fusion\reviews\CHECK-DERIVE-FUSION-A1.md` (whole: 20 verdict rows, the six tests, corrections 1 to 14, its sections 7 and 8), the checker's two scratch files (`CheckFusionA1.lean`, `CheckDraftRebase.lean`), the derivation and its scratch `FusionReadings.lean` (whole), the fusion draft and its reply (whole), the model hand-back `reviews\FIX-DRAFTS-3_HANDBACK.md`, and the author's msg_28, msg_84, msg_660 and msg_1095 at their source. **All 14 corrections are applied to `DERIVE-FUSION-A1.md`, with R1′ added and "Alarm: none" made an alarm listing (later words lead, so R2 is carried forward).** **The fusion draft: `fusion_share` and `product_survival` are re-based on R2; `collision_output` keeps its statement and takes its first conclusion from FU-1R's clause for a failing carrier. It compiles, exit 0: 20 theorems, every one on `propext`, `Classical.choice`, `Quot.sound` only, no warning, no `sorry`.** **Nothing is weaker: the three drafted statements, as the old declarations' own types, follow from the corrected ones (`OldFromNewA1.lean`, 11 statements, exit 0).** The reply's code block equals the file byte for byte. No STOP was needed.

# FIX-FUSION-A1: CHECK-DERIVE-FUSION-A1 applied to the derivation and the fusion draft

T = `TR\`. Working folder `LEAN\patterns_codex2\fix_fusion_a1\` (new).

- Nothing was written in `patterns`, `patterns_codex`, `gemini` or any `Drafts\` folder. The decay and MomCore oleans of FIX-DRAFTS-3 (`fix_drafts_3\build\`) were read only, through `LEAN_PATH`.
- No `lake build`. One Lean process at a time: before each run I checked for `lean`/`lake` processes. Other agents' runs were going at 00:58, 01:00, 01:04, 01:05 and 01:07, and I waited each time.
- No specification and no review was edited. No Downloads folder was opened or listed.
- Diffs, run outputs, the scratch file and the two scripts are in `T\reviews\FIX-FUSION-A1_work\`.

## 0. Backups (beside each file, made at 00:56 before any change; sha256 equal to the file then)

| Backup | sha256 (= the file checked) |
|---|---|
| `docs\collapse-fusion\derive\DERIVE-FUSION-A1.md.before_fixa1` | `5a0208b6…ba68c` |
| `docs\collapse-fusion\codex_draft\CollapseFusion.lean.before_fixa1` | `73a5508a…649e` |
| `docs\collapse-fusion\codex_draft\CODEX_REPLY.md.before_fixa1` | `b9f2595c…d16f` |

After:

| File | sha256 | Notes |
|---|---|---|
| `DERIVE-FUSION-A1.md` | `2989e421…c143` | 285 lines |
| `CollapseFusion.lean` | `6e9d57a4…2523` | 556 lines, 20 theorems; `cmp`-identical to the compiled copy |
| `CODEX_REPLY.md` | `dd2da30b…f344` | its code block's sha256 = the file's |

The decay draft is unchanged (`3a4a6704…741e`), and so is its olean (`45877128…ed7a`).

## 1. The derivation: the 14 corrections, place by place

Each correction is applied in the checker's words unless section 4 says otherwise.

| Corr. | Places | Applied |
|---|---|---|
| 1 | 3.2 Statement (G); section 9's FU-1 card and freeze; G7 | 3.2: the new Statement (G), word for word. The freeze is now `one_or_several_of_fields`, word for word (line breaks added). The card's heading, inputs and test follow the check ("Its test: `one_or_several` and R2's form, one line each. N stays 2"). The G7 note is word for word. Consequential edits: E1. |
| 2 | 3.3 Physics; 3.3 last sentence | Both, word for word. |
| 3 | section 9's FU-1R freeze and inputs; 0.4; 3.5's Scratch line | Freeze: `earlier` and the closure clause → `(hx : ∀ j, Complete g test (x j)) :`, word for word. Inputs and 0.4: word for word. The Scratch line has no text in the check, so its wording is mine (E2). |
| 4 | 3.4 (c); 0.2 | Both, word for word. |
| 5 | 3.5 (i); 0.2; 3.8's SPEC sentence | All three, word for word. |
| 6 | 3.5 Consequence; 0.5; section 6 | The new Consequence, the R1′ paragraph, the general statement (C4) and "Sections 3.1 to 3.5 do not decide …" are word for word. 0.5 is word for word. Section 6: the first bullet gets the restriction, and the new bullet "R1′ against R2: an outcome decides" is word for word. The second bullet also gets the restriction (E3). |
| 7 | 3.7; 3.8 ground (3); section 4, R1 column of FU-3 and `collision_total`; section 5 | All, word for word. The section 5 heading is now "What the closure gives (both readings)", and "Under R1 the right side has no source in the input." is deleted. |
| 8 | 3.8 (4); 3.6 last sentence | Both, word for word. |
| 9 | section 4, row `collision_output` | Word for word, except "FU-1R's second clause" (E4). |
| 10 | section 9 "Re-base"; section 4, row `fusion_share` | Section 9: word for word. The section 4 row has no text in the check, so its wording is mine, from correction 10 (E2). |
| 11 | section 4, row "3.5 to 3.7 of the SPEC"; section 9 | Both, word for word. |
| 12 | 0.6; 7 item 1, last sentence; 7 item 2 heading; 7 item 3 | All four, word for word. Added to 0.6 as the brief asks (E5): "Later words lead" with msg_84 quoted at source, R2 carried forward, and the observation that could decide. Section 7's opening "**No alarm.**" now reads "**Alarm (a listing; it decides nothing: 0.6).**" (E6). |
| 13 | 0.3; 3.8 ground (2); G6 | All three, word for word. |
| 14 | section 2, JOINT and OCCURS rows | Both, word for word. |

**The brief's points, where they now stand:**
- **"R1 has exactly R2's candidates" is restricted** to the inputs whose members and joint history both pass `Complete`. A new paragraph after 3.5's Consequence says so in the words of the check's test 1. It covers the Lean theorem's class, the two steps that extend it (closure on SUCC-INPUT and SOUND; JOINT at every input with OCCURS at z), and C4 where the carrier fails.
- **The contradiction names its two readings:** JOINT at every collision input and OCCURS at the carrier, both UNTRACED. This is in 3.5 (i), 0.2, 3.8's SPEC sentence, section 6 and the premise table.
- **R1′ is added** (3.5), with C4's general statement:
  - R1′ is not R2 plus a premise;
  - where the joint fails, R2 admits a fusion outcome and R1′ does not;
  - "no outcome can tell R1 from R2" is now said only of R1 with JOINT at every collision input (3.5, 0.5, section 6).
- **The alarm listing** (0.6):
  - msg_28 reads as R1′; msg_660 and msg_1095 read as R2.
  - Later words lead (msg_84), so R2 stays the reading carried forward.
  - The observation that could decide is named: a collision whose joint state fails the one-particle test, with or without a fusion outcome.
- **FU-1 on the output fields alone** (correction 1). **FU-1R with `hx`**, "every member passes `Complete`", in place of `earlier` (correction 3, C2).

**Also added, to keep the document level with the corrections** (each named again in section 4):
- section 8, item 6: the check's own section 8, item 2 (R2 or R1′ not yet understood);
- section 11: a row for R1′'s two premises (UNTRACED), which the check found missing (its section 1);
- the "Unreviewed laws" line: R1′'s two premises;
- section 12: the For the author line (the alarm) and the For Codex line (`product_survival` re-based);
- one "Corrected:" paragraph under the State line.

## 2. The fusion draft and its reply (task 2)

Full diff: `FIX-FUSION-A1_work\CollapseFusion.lean.diff`.

| Declaration | Change |
|---|---|
| `CollisionCandidate`, `CanProduceFrom` (new definitions) | DERIVE-FUSION-A1 section 9's text, word for word, placed before `collision_output`. Both re-bases need them. They are definitions, so the counts stay at 20 theorems and G8 is unchanged. |
| `fusion_share` | **Re-based on R2 (C11):** `x : Fin (m+1) → History` and a carrier `z` replace the subtype family and `joint`. `sound` takes `CollisionCandidate g test b x z`. The conclusion keeps the bounds and `A := Fus ∧ (requireSep → Sep)`, with `CanProduceFrom … x z` in place of `CanProduce … (joint x)`. The proof is FU-2's reading-free positive part, written out (it waits for the freeze), with `outcome_chance_bounds` for the bounds. |
| `product_survival` | **Re-based on R2 (C9):** a family `x : Fin m → History` is added, and `sound` takes `CollisionCandidate g test boundary x z`. The conclusion and proof are unchanged (`.whole` serves both candidates). The family shares σ's index m; see E7. |
| `collision_output` | **Statement unchanged.** The proof is now C13's route. The first conclusion comes from FU-1R's clause for a failing carrier (a `have`), applied to the produced option with odds one. The other three conclusions are unchanged (`one_or_several`, `whole`). The docstring says that it retires at the freeze and that its first conclusion is R1's premise handed back. |
| header | R2 is taken (DERIVE-FUSION-A1 3.8). It names the two re-bases, `collision_output` as R1's (JOINT-COMPLETE, R1's own premise), σ's index as the family's index, and R1′ as not drafted. "FU-1 belongs to R2" → "FU-1 and FU-1R wait for the freeze". |

**Compile.** Run from `LEAN\patterns_codex2\` in PowerShell, Sun 6 Dec 2026, 01:08:09 to 01:08:15 PST: `$env:LEAN_PATH = "LEAN\patterns_codex2\fix_drafts_3\build"; lake -d LEAN\patterns env lean -R fix_fusion_a1 -o fix_fusion_a1/build/CollapseFusion.olean fix_fusion_a1/CollapseFusion.lean`.
- It ran against the decay olean built by FIX-DRAFTS-3 from the corrected decay draft.
- **Exit 0**, the same on the first run at 01:03. No warning, no `sorry`.
- 20 axiom lines, all `[propext, Classical.choice, Quot.sound]` (`fusion_run.txt`). These are the same 20 names as before the fix.
- The olean's sha256 is `e4ca3269…18c2`.

**The reply** (diff `FIX-FUSION-A1_work\CollapseFusion_CODEX_REPLY.md.diff`):
- line 1: the count after this fix;
- line 3: the R2 paragraph, as the header;
- register rows `collision_output`, `product_survival`, `fusion_share`;
- notes 3.2 and 3.7: one sentence each;
- "Complete file": the corrected file, spliced by `splice_reply.py`. The block's sha256 equals the file's, `6e9d57a4…2523`.
- "Last `lake env lean` output": my run comes first. FIX-DRAFTS-3's run is then named in one sentence; the script checked that it printed the same 20 lines. The check's sentence and Codex's run are kept below it.

## 3. Nothing is weaker (`OldFromNewA1.lean`, scratch, not a draft)

How it works:
- `make_old.py` copies the backup (`73a5508a…649e`) to `fix_fusion_a1\Old\CollapseFusion.lean`. It changes only the namespace (`CollapseFusionOld`) and the `#print` lines. That copy compiled, exit 0, with the same 20 axiom lines (`old_copy_run.txt`).
- The scratch imports the old and the new drafts side by side. Each old statement is therefore the old declaration's own type (`type_of%`), not a restatement.
- Compiled with `LEAN_PATH` = my build folder and `fix_drafts_3\build`: 01:08:30 to 01:08:36 PST, `lake -d LEAN\patterns env lean fix_fusion_a1/OldFromNewA1.lean`. **Exit 0**, no warning. All 11 statements are on the three standard axioms (`old_from_new_run.txt`).

The statements:
- **Part 1 (the brief's test):**
  - `old_fusion_share : type_of% @CollapseFusionOld.fusion_share`, from the new `fusion_share` (C12's argument);
  - `old_product_survival : type_of% @CollapseFusionOld.product_survival`, from the new one with the family `fun _ => z` (complete by `pos` and R1's `sound`, C6);
  - `old_collision_output : type_of% @CollapseFusionOld.collision_output := @CollapseFusion.collision_output` (C13's route is now its proof).
- **Part 2 (the re-base is the checker's, at full strength):**
  - `c9_from_new` and `new_from_c9`: the corrected `product_survival` and the checker's C9 (its own index m′) imply each other;
  - `c11_from_new` and `new_from_c11`: the same for `fusion_share` and C11.
- **Part 3 (the derivation's corrected cards):**
  - `one_or_several_of_fields` and `collision_readings` with `hx`, as section 9 now freezes them, compile;
  - `one_or_several` is FU-1's instance (an `example`);
  - the forms they replace follow from them: `one_or_several_of_collision`, and `collision_readings_earlier` with `earlier` and three clauses.

Under rule 9, in so many words: **nothing was weakened.**
- `fusion_share` and `product_survival` now need less: R2's `sound` in place of R1's, which forced JOINT-COMPLETE. The drafted statements follow exactly from the new ones.
- `collision_output` is unchanged.
- FU-1 now needs less (the fields alone). FU-1R's `hx` is equivalent to `earlier` (C2), and its old three-clause form follows from it.
- In the derivation, every restriction added ("with JOINT at every collision input", "for R1 with JOINT …") is the check's finding that the earlier wording claimed more than the mathematics shows for R1′ (C4). This is not a weakening of a derived result; R1′ is a reading the derivation had not covered.

## 4. Deviations from the check's exact text (each named; none weakens anything)

- **E1 (correction 1's consequences).** FU-1 now freezes as `one_or_several_of_fields`, so the old name `one_or_several_of_collision` as "FU-1's freeze" was brought level in:
  - 0.4;
  - section 4's FU-1 row;
  - the FU-1 card's heading, inputs and test (the definitions stay in the freeze block, for R2's form and FU-1R);
  - G3 (the m = 1 is now named as 3.2's instance, not FU-1's test);
  - 3.2's Proof (the C1 name added);
  - section 9's opening sentence, which now names FIX-FUSION-A1's scratch, where the two corrected freezes compile.
- **E2 (places with no text in the check).** I wrote the words for:
  - correction 3's "3.5 Scratch line";
  - FU-1R's Output and Pseudo code (the closure item and `Candidate.whole` removed, since the clause is gone);
  - FU-1R's Inputs opening ("as FU-1" no longer fits);
  - correction 10's section 4 `fusion_share` row.
- **E3 (section 6, second bullet).** The check lists "6, first two bullets" as places but gives text only for the first. The second bullet claimed that an outcome at a failing joint "excludes R1 with SOUND … and leaves R2", which is wrong for R1′ when the outcome is a bounce. It now names JOINT at every input and OCCURS at the carrier, and says that such an outcome does not exclude R1′. I added the same restriction to the last sentence of 0.5.
- **E4 (correction 9's "FU-1R's second clause").** After correction 3, FU-1R has two clauses, and the failing-carrier clause is the first. The row reads "FU-1R's clause for a failing carrier, the second clause of the form with `earlier` and the first of the form with `hx`". The draft and reply say "FU-1R's clause for a failing carrier".
- **E5 (0.6, the brief's additions).** These are my wording, not the check's:
  - the msg_84 quotation (checked at source: `msg_84_2026-11-13_contradictions_check_the_math_the_more_recent_comment_is_probably_right.txt`, line 1);
  - "R2 stays the reading this derivation carries forward (3.8, ground (1))";
  - the observation that could decide. A fusion outcome excludes R1′. Without one, the observation bears on R2 only where R2's fusion share at that input is positive (FU-2), which waits on SPEC 3.3's obligation.

  msg_28 line 21, msg_660 line 9 and msg_1095 line 10 were also read at source, word for word.
- **E6 (consistency).** These are mine:
  - section 7's opening heading;
  - a parenthesis at the end of 3.4 (c) (its line numbers are the checked draft's, and both declarations are now re-based);
  - the clause "both are now re-based on R2 (section 4)" at the end of correction 4's 0.2 sentence;
  - section 12's For the author line (the alarm, R1′, later words lead) and For Codex line;
  - the "Corrected:" paragraph;
  - section 8 item 6 (the check's own words, its section 8 item 2);
  - the law-list row and the "Unreviewed laws" line for R1′.
- **E7 (`product_survival`'s family index).** C9 gives the family its own index m′. I used σ's index m, as `fusion_share` does (C11) and as corrected 3.7 says ("the draft's R1 takes x : Fin (m + 1) → … and σ on Fin (m + 1)"). The two forms imply each other (`c9_from_new`, `new_from_c9`), so nothing differs in strength.
- **E8 (`collision_output`).** It is not removed: retiring it is for Codex after the freeze (section 12). Its statement is unchanged, so the old statement follows trivially. "Its first conclusion comes from FU-1R" is done in the proof, as C13 does.

## 5. Premises and laws

- **Added premises:** none.
- **Labels changed:**
  - JOINT now names its form (at every collision input) and R1′'s conditional form;
  - OCCURS is read at the registered carrier;
  - SPEC 3.1's "each x_j `Complete`" is DERIVED conditional on SOUND and SUCC-INPUT by name;
  - R1′'s two premises (JOINT conditional on JOINT-COMPLETE; each incoming particle's own collapse where the joint fails) are on the law list as UNTRACED.
- **In the draft:** `CollisionCandidate` and `CanProduceFrom` are DEFINITIONS; the carrier's registration is JOINT (UNTRACED); `sound` is UNTRACED as before.
- **The alarm:** his hint msg_28 is set against R2's UNTRACED premises (SOUND, SUCC-INPUT, JOINT); it decides nothing.
- **Law list:** none new beyond R1′'s two premises.
- No premise of general relativity is touched, and the first paper appears nowhere. No number enters any calculation, so full precision holds trivially.

## 6. For the project manager (not changed here)

- **The derivation's title** still reads "R1 holds only as R2 with one added premise, and then gives exactly R2's outcomes". Since R1′ was added, that holds for R1 with JOINT at every collision input. Titles are held under msg_1389, so I did not change it; it is listed here for the edit round.
- **Not touched, but now narrower than 3.3's physics sentence (correction 2):**
  - section 2's definition "An input the earlier collapses left" still names only `Candidate`;
  - 3.3's Statement (G) still names only `Candidate`.

  The check's C2 `closure_of_whole` covers both. No correction names them.
- **The SPEC's 3.1 R1 sentence** and FU-1's "(only on R2)" wait for the SPEC's next edit (derivation 3.8 and section 12). The SPEC was not touched.
- **Next:** the freeze (T3) of FU-1 (`one_or_several_of_fields`), FU-1R (`collision_readings` with `hx`) and FU-2 (reading-free), with `CollisionCandidate` and `CanProduceFrom` placed once. When FU-2's reading-free form is placed, `fusion_share`'s written-out proof becomes one line.
- **Files:**
  - `LEAN\patterns_codex2\fix_fusion_a1\` holds:
    - `CollapseFusion.lean` (= T's file);
    - `Old\CollapseFusion.lean` (`d118bc9f…b509`);
    - `OldFromNewA1.lean` (`7a27b0b1…525a`);
    - `make_old.py` and `splice_reply.py`;
    - `build\` (`CollapseFusion.olean`, `Old\CollapseFusion.olean`);
    - three run outputs.
  - `T\reviews\FIX-FUSION-A1_work\` holds:
    - the three diffs;
    - the three run outputs;
    - `OldFromNewA1.lean` and the two scripts.
