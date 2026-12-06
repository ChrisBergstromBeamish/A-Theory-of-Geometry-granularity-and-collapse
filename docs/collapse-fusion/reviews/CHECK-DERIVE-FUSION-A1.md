**State, Sun 6 Dec 2026, 00:48 PST (by `date`): DONE.** CHECK-DERIVE-FUSION-A1, the one independent check of `docs\collapse-fusion\derive\DERIVE-FUSION-A1.md` (sha256 `5a0208b6…ba68c`), which I did not write. Template: T2 of `specs\THEORY_STEP_BRIEFS.md` (line 59), that is T1 of `...\GR-Dec 3\specs\SERIES_STAGE_BRIEFS_2026-12-04.md`, its eight points in its order, with the standing addition of 6 December 2026 (section 7 below). Read: both templates, `PROOF_GATE.md` and `PREMISE_RULE.md` (whole), the derivation (whole), its scratch Lean and run, the SPEC (whole), `reviews\CHECK-DRAFT-COLLAPSE-FUSION.md` (whole), the fusion draft `codex_draft\CollapseFusion.lean` (sha256 `73a5508a…649e`; lines 1 to 420), the decay draft lines 128 to 195, `Decay.lean` 1 to 260, `ConservationAxiom.lean` 60 to 80, object-collapse SPEC 3.1, 3.2, 3.7, registry 2.1 to 2.3, and every quotation of the author at its source. Recomputed: the deriver's file compiled from a copy (identical output); my own two Lean files, 21 statements and one check example, all exit 0, no warning, no `sorry`, every declaration on `propext`, `Classical.choice`, `Quot.sound` only. No `lake build`; nothing written in a Lean root, in the deriver's folder or in FIX-DRAFTS-3's folder (its built oleans were read through LEAN_PATH). No number enters any calculation.

# CHECK-DERIVE-FUSION-A1

## 0. Headline

- **The mathematics of the derivation is right.** Every one of its 15 statements and 4 instances compiles as written; I re-proved the ones that carry its results with my own definitions and proofs. Its counterexamples meet every hypothesis, for either domain test and every m. Its dichotomy (3.5) holds for every input whose members pass `Complete`.
- **Verdicts: 7 AGREE, 13 AGREE AFTER CORRECTION, 0 DOES NOT AGREE** (section 3). Fourteen corrections (section 6). None weakens a result. Three widen a statement (FU-1, FU-1R, the closure's physics sentence). One adds a reading the derivation does not cover.
- **The main finding (corrections 5 and 6): the contradiction with registry 2.1 needs one more reading, and it matters.** "R1 with SOUND contradicts registry 2.1" holds only with JOINT at every collision input (the collapse at that time acts on the joint history z, and no incoming particle collapses on its own) and with OCCURS read at z. Both are UNTRACED, both are in the premise table, but the sentence names neither. A second reading of R1, called R1′ here, makes JOINT conditional: the event acts on z where z passes `Complete`, and each incoming particle collapses on its own where z fails. That is the author's "If it isn't admissible, the particles bounce away" (msg_28), if "the overlap" means the joint state. R1′ does not contradict registry 2.1, and it is not "R2 plus a premise". Where the joint fails, R1′ has no fusion outcome. R2 does: wherever a one-particle product passes, R2 admits that fusion outcome (C4, general class, Lean). So "No outcome, share or total can tell R1 from R2. Only JOINT-COMPLETE can decide" is right for R1 with JOINT at every input. It is not right for R1′. An observed fusion at an input whose joint state fails Granularity's test would exclude R1′ and leave R2. Taking R2 still stands on ground (1) of 3.8, but ground (2) does not reach R1′.
- **"Taking R2 weakens nothing": true after three corrections, checked card by card against the drafted declarations (`PHYSICS_RULES` 9).**
  - The scratch re-base of `fusion_share` drops the bounds and the share of both fusion and separation (`requireSep`). Corrected, the full form re-based on R2 gives the drafted statement word for word (C11, C12).
  - The draft's `product_survival` also carries JOINT-COMPLETE through `pos` and `sound`, and 3.4 (c) misses this. Re-based on R2, it gives the drafted statement word for word (C6, C9, C10).
  - `collision_output`'s first conclusion is R1's premise handed back. It comes from FU-1R's second clause, not from FU-1 and `whole`. The drafted statement follows from the replacing cards (C5, C13).
- **The author's hint that points to R2 carries no step.** The M-1 STOP is untouched. The derivation's "Alarm: none" should become an alarm listing (correction 12). With "the overlap" read as the joint state, R2 reads against msg_28. His later words read with R2: msg_660 of 26 November and msg_1095 of 2 December, which the derivation found but did not list.

## 1. The premises, audited before anything was recomputed

**Premise table (the derivation's section 2).** Every premise carries a label. Every UNTRACED one is named as a hypothesis. No IMPORT carries anything. The one use of conservation (section 5) names A3 items 1, 2, 4 and 5 (A3.1 with A3.2, A3.4, item 5). Findings:

| Premise | Derivation's label | Audit |
|---|---|---|
| EVENT-FORM, CAND-OUT, COMPLETE | DEFINITION | right (`Decay.lean` 81 to 87, 147 to 153, 59 to 66 read). msg_932 is labelled a reading of CAND-OUT and carries nothing: right |
| JOINT | UNTRACED registration, both readings | right label. **The form 3.5 (i) uses, at every collision input, is not stated** (correction 14). The other form, conditional on JOINT-COMPLETE, gives R1′ (correction 6) |
| SOUND | UNTRACED | right |
| OCCURS | REGISTRY 2.1, formal reading UNTRACED | right. Its formal reading is taken **at the registered carrier z** (correction 14). With R1 at a failing z no option passes, so `exists_positive_choice` (positive surviving action) does not apply. OCCURS there is "odds that add to one" (object 3.2: "The odd some something happenning is 1 by definition."), as the table allows |
| SUCC-INPUT | REGISTRY 2.3 with 2.2; formal reading UNTRACED | right. **But 3.3's physics sentence reads SOUND at the earlier collapse as giving `Candidate` (R1's candidate)**: under R2 an earlier collision gives `CollisionCandidate` (correction 2) |
| JOINT-COMPLETE | UNTRACED, R1 only | right |
| INCOMING-PARTITION, TOTALS-ADD, OCCUPY, ROLLS-OCCUR-AT, the chance premises, REGION-ACTION | UNTRACED | right. ROLLS-OCCUR is at the one wave b (`RollsOccurAt`, `ConservationAxiom.lean` 74), never universal (draft lines 249, 266 to 274 read) |
| A3; registry 2.1 to 2.3; WHOLE-TURN | AXIOM; REGISTRY | the theory's own, not laws to review |
| ONE-MODE, PHASE-DENSITY | not used | right (section 4, test 6) |
| "in-states only at infinite separation" | IMPORT, comparison side | right, not load bearing |

**What came in silently** (point 1's list): no one number for the amount of energy carried between observers; no zero divergence; no description general relativity gives of a region; no straightest paths; no delay in describing a change; no place singled out, and no L; no older document as a source; the first paper nowhere. Two readings came in silently, both inside the sentences rather than the table: JOINT's unconditional form in 3.5 (i) (correction 5), and SOUND giving R1's `Candidate` at an earlier collision (correction 2). One label is short: SPEC 3.1's "each x_j `Complete`" is called DERIVED, but it is derived on SOUND and SUCC-INPUT, both UNTRACED, so it is conditional on them by name (`PREMISE_RULE` 3; correction 2).

**Law list (section 11).** Complete, except that R1′'s premises are not named, since R1′ is not considered. With correction 6 they are JOINT conditional on JOINT-COMPLETE, and each incoming particle's own collapse where the joint fails, both UNTRACED. Unreviewed laws and imports that any agreed result rests on: SOUND, SUCC-INPUT's formal reading, OCCURS's formal reading, JOINT, and, for R1 only, JOINT-COMPLETE. IMPORT: none load bearing.

## 2. Recomputation (own scripts)

All files are in `LEAN\patterns_codex2\check_derive_fusion_a1\` and copied to `reviews\check_derive_fusion_a1_scripts\`. Command, from `LEAN\patterns_codex2\`: `lake -d LEAN\patterns env lean check_derive_fusion_a1/<file>`.

- **The deriver's file, as a copy** (`FusionReadings_copy.lean`, sha256 `8fcca12d…10cc`, the same as the deriver's and as `scripts\FusionReadings.lean`): exit 0, 6.5 s. Its 15 axiom lines are identical to `run3_output.txt` (`copy_run.txt`).
- **`CheckFusionA1.lean`** (sha256 `285cd54a…8e1`, 378 lines; imports the library's `Decay` only; every definition retyped, every proof mine): exit 0, no warning, 19 axiom lines, standard only (`check_run.txt`). It contains:
  - C1 `one_or_several_of_fields`: FU-1 from the output fields alone; `c1_library` and `c1_r2` are one-line instances.
  - C2 `earlier_iff_members`, `closure_of_whole`, `whole_of_collision_candidate`.
  - C3 `r1_needs_joint`, `same_candidates`: the dichotomy, my proofs.
  - C4 `passOn`, `complete_passOn`, `r2_candidate_where_r1_none`, `r2_occurs_where_r1_cannot`, `one_product_is_fusion`.
  - C5 `r2_hyp_without_joint`, `first_conclusion_from_fu1r_ii`.
  - C6 `product_survival_forces_joint`, `product_complete_r2`, `sound_r2_of_sound_r1`.
  - C7 `oc_bounds`, `oc_pos_iff`, `fusion_share_r2`, `draft_fusion_share_from_r2`.
  - C8: a check that the counterexample's class hypothesis can be met. It is a check step, not a toy calculation for the document.
- **`CheckDraftRebase.lean`** (sha256 `350ffb19…7d79`, 173 lines). It imports the fusion draft as FIX-DRAFTS-3 built it (sha256 `73a5508a…649e`, the current file; `fix_drafts_3\fusion_run.txt` is its compile), with `LEAN_PATH` set to `LEAN\patterns_codex2\fix_drafts_3\build` (read only). Result: exit 0, no warning, 6 axiom lines, standard only (`rebase_run.txt`). It contains:
  - C9 `product_survival_r2`: the drafted conclusion, word for word, on R2's `sound`.
  - C10 `sound_r2_of_draft`, `draft_product_survival_from_r2`: proves `type_of% @CollapseFusion.product_survival`, the draft's statement exactly.
  - C11 `fusion_share_r2`: the full drafted form on R2, on the draft's own `outcomeChance`, `Fus` and `Sep`.
  - C12 `draft_fusion_share_from_r2`: proves `type_of% @CollapseFusion.fusion_share`.
  - C13 `draft_collision_output_from_cards`: proves `type_of% @CollapseFusion.collision_output` from FU-1R's second clause, FU-1 and `whole`.
- **Not recompiled:** the draft itself. FIX-DRAFTS-3's run of the same file is the compile on record. C10, C12 and C13 import its olean and use its statements' types, so that run is in effect checked again.

## 3. Verdicts, one per statement

| # | Statement (place) | Class shown for | Gate | Verdict |
|---|---|---|---|---|
| 1 | Both readings act on one carrier and differ only in `incoming` (3.1; `readings_agree`) | every m, x, z, g, test, b, y | GENERAL | **AGREE** (C3 `same_candidates`) |
| 2 | FU-1 `one_or_several_of_collision`, with `one_or_several` its m = 1 instance (3.2; `canProduceFrom_one_iff`) | every m, x, z, event, g, test, b, T | GENERAL, but narrower than its proof | **AGREE AFTER CORRECTION** (1) |
| 3 | Closure: R2's input condition is what the earlier collapses left (3.3; `incoming_complete_of_produced`) | every family meeting `earlier` | GENERAL | **AGREE AFTER CORRECTION** (2, 3) |
| 4 | R1 with SOUND and a positive option needs `Complete z` (3.4 (a); `r1_forces_joint_complete`) | every event, g, test, b, T, z, P | GENERAL | **AGREE** (C3 `r1_needs_joint`) |
| 5 | General counterexample in each direction (3.4 (b); `members_not_joint`, `joint_not_members`, `complete_onlyOn_iff`) | every m, x, z with the class hypothesis, either test | GENERAL (gate 5a) | **AGREE** (my own granularity and proof, C4 `complete_passOn`; the hypothesis can be met, C8) |
| 6 | The draft's `fusion_share` forces JOINT-COMPLETE without naming it (3.4 (c); `fusion_share_hypotheses_force_joint`) | the draft's hypotheses | GENERAL | **AGREE AFTER CORRECTION** (4) |
| 7 | Dichotomy (i): where z fails, R1 with SOUND contradicts registry 2.1 (3.5) | members complete, every z | GENERAL | **AGREE AFTER CORRECTION** (5) |
| 8 | Dichotomy (ii): where z passes, R1's and R2's candidates are the same (3.5; `r1_fails_or_agrees`) | members complete, every z, y | GENERAL | **AGREE** (C3) |
| 9 | R1 is R2 plus JOINT-COMPLETE; no outcome, share or total tells them apart; only JOINT-COMPLETE decides (0.2, 0.5, 3.5 Consequence, 6) | R1 with JOINT at every collision input | GENERAL for that reading | **AGREE AFTER CORRECTION** (6) |
| 10 | Not weaker: every statement R1 gives, R2 gives (0.3; 3.8 ground (2); G6) | as row 9 | GENERAL | **AGREE AFTER CORRECTION** (13) |
| 11 | What R1 asserts beyond R2 (3.6; `single_passes`, `r1_single_candidate_iff_step`) | every z passing; R1 with SOUND, OCCURS | GENERAL | **AGREE** (compiled; `single`'s `separated` re-proved, C1's `one_separated`). The last paragraph is under correction 8 |
| 12 | The incoming index of σ: R1 needs the family as an extra registration (3.7) | — | — | **AGREE AFTER CORRECTION** (7) |
| 13 | The choice R2, on four grounds (3.8) | — | — | **AGREE AFTER CORRECTION** (6, 7, 8, 13): ground (1) stands; (2) stands against R1 with JOINT at every input; (3) does not tell the readings apart; (4) holds for the input condition only |
| 14 | Section 4's table, row by row | — | — | **AGREE AFTER CORRECTION** (9, 10, 11; 7 for the R1 column) |
| 15 | The fusion totals test at the one wave b, the same under both readings (5) | the class of `no_outcome_without_totals` | GENERAL; instance A := Fus | **AGREE** (draft lines 245 to 275 and decay draft 175 to 195 read: no candidate, no `Complete`, no x; `RollsOccurAt` at b). "What R2 adds" is under correction 7 |
| 16 | What observation could tell R1 from R2 (6) | — | — | **AGREE AFTER CORRECTION** (6) |
| 17 | The author's words, the STOP, established physics (7) | — | — | **AGREE AFTER CORRECTION** (12). STOP: AGREE, untouched |
| 18 | Not yet understood (8) | — | — | **AGREE**. Add correction 6's item (section 8 below) |
| 19 | The cards (9): FU-1; FU-1R; FU-2 reading-free; FU-3; the totals test; retire `collision_output`; re-base `fusion_share` | — | FU-2, FU-3, totals test GENERAL | FU-2 **AGREE** (the draft's form and R2's are one-line instances, compiled). FU-3 and the totals test **AGREE**. FU-1 (1), FU-1R (3), retire (9) and re-base (10): **AGREE AFTER CORRECTION**. Add the re-base of `product_survival` (11) |
| 20 | Gate lines G1 to G10 and the premise table (10, 2) | — | — | **AGREE AFTER CORRECTION** (1's G7 note, 13's G6 line, 14). N = 2, S = 0, W = 0, T = 0 stay |

**The scratch Lean, statement by statement** (as mathematics). All 15 declarations and 4 `example`s compile and carry what their docstrings say: AGREE. Three of them are fine as mathematics but carry less as cards than the text says:
- `incoming_complete_of_produced` and `collision_readings`' first clause: their hypothesis `earlier` is equivalent to "every member passes `Complete`" (C2). Correction 3.
- `one_or_several_of_collision`: the input field is never used (C1). Correction 1.
- The re-based `fusion_share` `example`: A := Fus only, no bounds. Correction 10.

## 4. The six tests of the brief

1. **"R1 has exactly R2's candidates": proved for every input, or for a class?** For the class of inputs whose members all pass `Complete` and whose carrier passes `Complete`. It is a Lean theorem for every m, x, z, event, g, test, b and y (`readings_agree`; my `same_candidates`). Two steps extend it to every input that occurs:
   - the members: closure, which rests on SUCC-INPUT and SOUND (UNTRACED);
   - the carrier: R1 with JOINT at every collision input and OCCURS at z, which excludes inputs whose carrier fails.

   Where the carrier fails, R2 can have candidates where R1 has none (C4), so the equality does not reach those inputs. For R1 with unconditional JOINT that does not matter, because those inputs cannot occur under it. For R1′ it does (correction 6).
2. **"Taking R2 weakens nothing", statement by statement against the drafted cards (`PHYSICS_RULES` 9).**
   - `outcome_chance_bounds`, `regroup_of_count`, `outcome_partition`, `keep_iff_unique`, `phase_sources`, `collision_total`, `modal_collision_total`, `zero_share_iff`, `fusion_totals_test`, `fusion_reweight`, `collision_channels`, `decay_partition`, `decay_share`, `sole_product`: none takes a reading's candidate at a collision. Unchanged.
   - `outcome_chance_positive_iff`: the reading-free form gives the drafted form in one line (the deriver's `example`, compiled).
   - `collision_output`: follows, as drafted, from FU-1R's second clause, FU-1 and `whole` (C13). The derivation's text says otherwise (correction 9).
   - `fusion_share`: the scratch re-base would drop the bounds and χ_{Fus∩Sep}. The full form re-based gives the drafted statement (C11, C12; correction 10).
   - `product_survival`: the derivation does not list it. Its `sound` is R1's. Re-based on R2 it gives the drafted statement (C9, C10; correction 11).

   With corrections 9 to 11, nothing drafted is weakened. What R2 does not assert: JOINT-COMPLETE and 3.6, which rest on R1's own premise, and R1′'s zero fusion share at failing joints, which rests on R1′'s premises. Neither is derived from the objects, so not asserting them waters nothing down. The text should say so (correction 13).
3. **The contradiction with registry 2.1: real, or resting on an extra reading?** It is a theorem inside the formal frame: SOUND at z and a positive option give `Complete z`. But "registry 2.1 says the collapse occurs" only becomes "some option of the event at z has positive odds" through JOINT at every collision input and OCCURS read at z. Both are UNTRACED. The sentence names only SOUND (correction 5). Without those two readings there is no contradiction (R1′).
4. **Do the counterexamples meet every hypothesis?** Yes. `members_not_joint` and `joint_not_members` each have one class hypothesis (`new`). It can be met (C8), and both proofs hold for either domain test, every m and every history. The granularity is a member of the interface's class: `Granularity` constrains only `positive`. My construction differs (unit 2, failing return 3), and my proof of the same equivalence is independent (C4).
5. **Does any step rest on the author's hint pointing to R2?** No. msg_932 is quoted and carries nothing. CAND-OUT is the Lean definition. 3.3's closure is the field `whole` with SUCC-INPUT and SOUND; msg_871 is cited beside registry 2.3, which carries. 3.3's "No subset singled out" uses C2 and msg_1381 (HINT, PROSE ONLY) to say the incoming account is a registration. The mathematical point does not need the hint (R2's input condition holds for every subset). None of 3.8's grounds is a hint.
6. **Is the M-1 STOP untouched?** Yes. No statement uses M-1, ONE-MODE or PHASE-DENSITY, and 3.8 does not rest on 7.3. One addition to 7.3's listing: it applies M-1 to the incoming joint state, while SPEC 3.3 states ONE-MODE for the overlapped options. That identification is a further UNTRACED step (correction 12).

## 5. The template's points 5 to 8

**5. The author's words (each checked at its source, word for word).**
- RL-502: `DECISIONS.md` line 947, exact.
- msg_932, both passages: exact.
- msg_871: exact.
- msg_28: `msg_28_root_b1_b2_f_gaps_d2.txt` line 21, exact.
- msg_1351: exact, "overap" included.
- msg_1381, 5 December: exact as far as it goes (the source goes on "(this includes in the past and future)").
- W-0157: `PHYSICS_RESTATEMENT_REVIEW_v0.1\CHRIS_WORDS_v0.3.md` lines 819 to 823, exact, with the ellipsis.
- NEW-F12, as pasted in msg_28 line 6: exact, except 7.2's heading capitalizes "The" (correction 12).
- Registry 2.1 "this entry keeps that the collapse occurs", 2.2 "A step is the move of the whole wave configuration between two successive collapses" and 2.3 "It happens at all times, and carries motion to the next frame": exact.
- CHECK-DRAFT's S3 and K4 quotations: exact.
- The tool `tools\check_author_quotes.py` prints 41 passages. All are false positives (quote marks paired across paragraphs, and W-0157, which is older than the archives), except the capital T above.
- **Where the derivation says a result reads against his words:** 7.1 reads msg_28 and W-0157 against R1. Its premises are listed. But the difference is real only for R1 with JOINT at every input. With "the overlap" read as the joint state, his words describe R1′, and R2 reads against "If it isn't admissible, the particles bounce away" (C4). That is a conflict with a hint, so an alarm to list, with its UNTRACED premises (correction 12). His later words use "overlap" of the collapse options and speak of one collapse choosing at random between bouncing and fusing:
  - the author (26 November 2026, msg_660): "particles can either bounce off each other, of fuse together depending on how collapse unfolds (what random version is selected once the internal spaces overlap)";
  - the author (2 December 2026, msg_1095): "Basically, there will be virtually zero valid collapse options where the particles overlap."

  Both are R2's form, and both are hints: they decide nothing.

**6. `PHYSICS_RULES` 8.** No premise of general relativity is touched, and the derivation says so. The premise of established physics it names, in-states defined only at infinite separation (IMPORT), stands as a premise. The mathematics bears on it: 3.3 puts `Complete` on every frame of each incoming particle, the frames of the overlap included, with no limit taken. "No observation named on file yet" is exact. Correction 6 adds an observation inside the theory, between R1′ and R2; it does not bear on the IMPORT.

**7. The pull, both ways.**
- *"Cannot" conclusions:* "R1 cannot hold where z fails" (3.5 (i)) and "no outcome can tell R1 from R2" (3.5, 6). Their premises: SOUND, plus JOINT in its unconditional form and OCCURS at z, which the sentences do not name. No textbook law entered.
- *A sentence of the author's shown:* none is claimed. "The mathematics carries R2" enters at 3.8 ground (1), derived (on SOUND, SUCC-INPUT), not put in by hand.
- *Pull toward the standard:* none. The textbook reading of a collision acts on the joint in-state, which is R1-like, and the derivation takes the other reading on its grounds.

**8. Both directions of a tested equivalence.**
- "R1 = R2 + JOINT-COMPLETE": both directions computed (C3), and it holds for R1 with JOINT at every input. I tried to break it with a member of the class: broken for R1′ (C4).
- The counterexamples: both directions given by the deriver; I re-proved the first with a different granularity.
- FU-2's equivalence: both directions in Lean.

## 6. Corrections (id, place, old words, new words, why)

**1. FU-1 stated on the output fields** (3.2 Statement (G); section 9's FU-1 card; G7).
- *Old (3.2):* "**Statement (G).** For every m, family x, carrier z, event, granularity, test, boundary and event time: `CanProduceFrom ev g test b T x z y` ⇒ `y.count = 1 ∨ (2 ≤ y.count ∧ every pair of outgoing particles apart)`."
- *New:* "**Statement (G).** For every boundary b and every family y with `0 < y.count` and every pair of outgoing particles apart: `y.count = 1 ∨ (2 ≤ y.count ∧ every pair of outgoing particles apart)`. No input field of either reading enters. `CanProduceFrom` (R2, every m, x, z) and `CanProduce` (R1, and decay) each give the two output fields, so FU-1 in R2's form and the library's `one_or_several` are both one-line instances (CHECK-DERIVE-FUSION-A1 C1)."
- *Section 9 freeze:* `theorem one_or_several_of_fields (b : Boundary W F) (y : Family W F) (occupied : 0 < y.count) (separated : ∀ i k, i ≠ k → b.apart (y.daughter i) (y.daughter k)) : y.count = 1 ∨ (2 ≤ y.count ∧ ∀ i k, i ≠ k → b.apart (y.daughter i) (y.daughter k))`. Its test: `one_or_several` and R2's form, one line each. N stays 2.
- *G7 note:* like `outcome_partition` (CHECK-DRAFT 3a, row 4), its content is the fields and `omega`. It is a card only because `one_or_several` asks `Complete z`.
- *Why:* the proof uses no input field ("The input field is not used", 3.2). A statement narrower than what its proof covers is weaker than the mathematics shows (G3; `PHYSICS_RULES` 9). It is also the step the derivation already took for FU-2.

**2. The closure's physics sentence and its label** (3.3 Physics; 3.3 last sentence).
- *Old:* "by SOUND at that collapse, that outcome met `Candidate`; so each incoming particle passes Granularity's test."
- *New:* "by SOUND at that collapse, that outcome met the candidate of the reading taken there (`Candidate` at a decay; `CollisionCandidate` at an earlier collision under R2), and each has the field `whole`; so each incoming particle passes Granularity's test."
- *Old:* "SPEC 3.1's \"each x_j `Complete`\" is DERIVED here, not a setup assumption."
- *New:* "SPEC 3.1's \"each x_j `Complete`\" is DERIVED here on SOUND and SUCC-INPUT (both UNTRACED, and the result is conditional on them by name), not a setup assumption."
- *Why:* under R2, the reading taken, an earlier collision whose joint failed has outcomes that meet `CollisionCandidate` and not `Candidate`. `whole` is the field both have (C2, `whole_of_collision_candidate`). `PREMISE_RULE` 3: "conditional on" by name.

**3. FU-1R with `hx` in place of `earlier`** (section 9's FU-1R card; 0.4; 3.5's "Scratch" line).
- *Old (freeze, lines 212 to 214 of the derivation):* `(earlier : ∀ j, ∃ (b' : Boundary W F) (z' : Ownership.History W F) (y' : Family W F) (k : Fin y'.count), Candidate g test b' z' y' ∧ x j = y'.daughter k) : (∀ j, Complete g test (x j)) ∧`
- *New:* `(hx : ∀ j, Complete g test (x j)) :`, and the conclusion keeps its two clauses: FU-1R is `r1_fails_or_agrees` as written in the scratch (its lines 108 to 116).
- *Old (Inputs):* "`earlier` (each member is a daughter of a family that met `Candidate` at an earlier collapse: SUCC-INPUT with SOUND there)."
- *New:* "`hx` (every member passes `Complete`: carried by 3.3's physics derivation on SUCC-INPUT and SOUND; in Lean the form with `earlier` is equivalent, CHECK-DERIVE-FUSION-A1 C2)."
- *Old (0.4):* "FU-1R (new) carries the choice: closure and the dichotomy in one statement."
- *New:* "FU-1R (new) carries the dichotomy; the closure is 3.3's physics derivation, whose Lean step is the field `whole`."
- *Why:* `earlier_iff_members` (C2). The Lean `earlier` is equivalent to "every member passes `Complete`": the witness z' := x j, y' := the family of x j alone, and a boundary that admits every pair. Nothing in it ties the witness to an earlier event, odds or SOUND. So the first conclusion of `collision_readings` restates its hypothesis. The equivalent statement is not weaker (G6), and it no longer suggests the Lean carries SUCC-INPUT or SOUND.

**4. What carries JOINT-COMPLETE in the draft** (3.4 (c); 0.2).
- *Old (3.4 (c)):* "This is the premise CHECK S3 found unnamed (\"it needs the joint history to pass `Complete` as one history\"), shown forced."
- *New:* "This is the premise CHECK S3 found unnamed (\"it needs the joint history to pass `Complete` as one history\"). Since CHECK D3 the draft names it in prose (its header, lines 14 to 17; `fusion_share`'s docstring: \"under R1's premise\"), but it is no hypothesis of its own: `total` and `sound` force it. The draft's `product_survival` (lines 332 to 363; SPEC 3.7) carries it in the same way: its `pos` and `sound` (R1's `Candidate` at z) give `Complete g test z` (CHECK-DERIVE-FUSION-A1 C6)."
- *Old (0.2):* "The draft's R1 instance `fusion_share` already carries JOINT-COMPLETE without naming it: its hypotheses imply it (3.4 (c))."
- *New:* "The draft's `fusion_share` and `product_survival` carry JOINT-COMPLETE through their hypotheses (`total` or `pos`, with `sound` at the joint history), not as a hypothesis of their own (3.4 (c))."
- *Why:* the current draft, sha256 `73a5508a…649e`, has had D3 applied; `product_survival` was missed (C6).

**5. The premises of the contradiction** (3.5 (i); 0.2; 3.8's SPEC sentence).
- *Old (3.5 (i)):* "there R1 contradicts registry 2.1, \"the collapse occurs\";"
- *New:* "there R1 with SOUND, with JOINT at every collision input (the collapse at that time acts on z, and no incoming particle collapses on its own) and with OCCURS read at z, contradicts registry 2.1, \"the collapse occurs\" (JOINT and OCCURS's formal reading are UNTRACED);"
- *Old (0.2):* "R1 with SOUND is either impossible (where the joint history fails `Complete`, no option can have positive odds, against registry 2.1, \"the collapse occurs\")"
- *New:* "R1 with SOUND, with JOINT at every collision input and with OCCURS read at the carrier, is either impossible (where the joint history fails `Complete`, no option can have positive odds, against registry 2.1, \"the collapse occurs\")"
- *Old (3.8):* "and where it fails, R1 with SOUND contradicts registry 2.1 (DERIVE-FUSION-A1, 3.5)."
- *New:* "and where it fails, R1 with SOUND, JOINT at every collision input and OCCURS at the carrier contradicts registry 2.1 (DERIVE-FUSION-A1, 3.5); the reading R1′ of 3.5 is not covered by this sentence."
- *Why:* test 3 of section 4. Registry 2.1 does not say on which carrier the collapse occurs.

**6. The reading R1′** (3.5 Consequence; 0.5; 6, first two bullets).
- *Old (3.5):* "**Consequence.** At every input that occurs, R1 either cannot hold or has exactly R2's candidates. R1 is R2 plus JOINT-COMPLETE. No outcome, share or total tells them apart."
- *New:* "**Consequence.** At every input that occurs, R1 (with JOINT at every collision input) either cannot hold or has exactly R2's candidates. That R1 is R2 plus JOINT-COMPLETE. No outcome, share or total tells them apart.

  **A reading the dichotomy does not cover (R1′).** Suppose JOINT applies only where the joint history passes `Complete`: the event acts on z there, and where z fails, each incoming particle undergoes its own collapse. This is the author's \"If it isn't admissible, the particles bounce away\" (12 November 2026, msg_28, HINT), read with \"the overlap\" as the joint state (UNTRACED). R1′ does not contradict registry 2.1 and is not R2 plus a premise. Where z passes, it has R2's candidates (3.5 (ii)). Where z fails, it has no outcome in which one outgoing particle holds the content of two incoming particles, while R2 admits such an outcome wherever a one-particle product passes.

  General statement (CHECK-DERIVE-FUSION-A1 C4, `r2_candidate_where_r1_none`, `r2_occurs_where_r1_cannot`, `one_product_is_fusion`): take every m, family x, carrier z and product p such that z's state at some frame is no state of any member and no state of p at any frame, and every boundary whose `successor` admits z and the family of p alone. Then there is a granularity under which every member and p pass `Complete` and z fails it; R2 with SOUND and odds that add to one holds, with that family as its candidate; and R1 has no candidate at z. With m ≥ 2 and every incoming particle related to the one product, that outcome is in Fus.

  Sections 3.1 to 3.5 do not decide which of R2 and R1′ the Collapse object carries. R1′ rests on JOINT made conditional on JOINT-COMPLETE and on each incoming particle's own collapse (both UNTRACED), and it needs Granularity's test of the joint state at every collision (section 8, item 1). R2 needs neither (3.8, ground (1))."
- *Old (0.5):* "None of the outcomes, shares or totals at an input that occurs: where R1 is consistent it has R2's candidates (3.5 (ii))."
- *New:* "None of the outcomes, shares or totals at an input that occurs, for R1 with JOINT at every collision input: where it is consistent it has R2's candidates (3.5 (ii)). The reading R1′ (3.5) differs from R2 in the fusion share at inputs whose joint fails. A fusion observed at an incoming account whose joint state fails Granularity's test excludes R1′ and leaves R2."
- *Section 6:* the first bullet gets the same restriction; a bullet is added after the second: "**R1′ against R2: an outcome decides.** A fusion at an input whose joint state fails Granularity's test excludes R1′; it is allowed under R2 wherever a fusion option passes. Applying it waits on the same blocker (G_a on C, F, I, G, E; the overlap as a quantity, D-13)."
- *Why:* test 1 and point 8. The claim is right for the reading it is proved for, and wrong as a claim about every reading of R1. The SPEC's R1 says nothing about the failing case: "once the joint history passes `Complete` as one history".

**7. The family is registered in both readings** (3.7; 3.8 ground (3); section 4, R1 column of FU-3 and `collision_total`; section 5 "What R2 adds").
- *Old (3.7):* "Under R1 the carrier carries no index of incoming particles: j and src are registrations with no source in the input (CHECK K4: \"nothing links it to x or joint\"). So the definition of fusion itself reads the input as a family. R1 needs that family as an extra registration, and then adds JOINT-COMPLETE to it."
- *New:* "Under both readings the family x is registered (JOINT, \"both readings\" in the premise table; the draft's R1 takes x : Fin (m + 1) → … and σ on Fin (m + 1)). By 3.3, each member passes `Complete` whichever reading the current collision takes, since 3.3 uses only the earlier collapse's `whole`. So j, src and each member's own totals are defined under R1 as under R2, and the definition of fusion reads the input as a family in both. In neither reading does the Lean link σ to x beyond its index type (σ is supplied, X-14; CHECK K4: \"nothing links it to x or joint\"). The readings differ only in the field of 3.1."
- *Old (3.8):* "(3) The definition of fusion reads the input as a family (3.7)."
- *New:* "(3) [Not a ground: both readings register the family, 3.7.]"
- *Section 4, R1 column:* FU-3 "the same Lean; j and src are unrelated to the input (3.7)" becomes "the same Lean; j and src as under R2 (3.7)". `collision_total`: "its `incoming` is a registration with no source in x" becomes "as under R2 (3.3, 3.7)".
- *Section 5:* "Under R1 the right side has no source in the input." is deleted, and the heading "What R2 adds" becomes "What the closure gives (both readings)".
- *Why:* the derivation's own 3.1, "they differ in exactly one field", and its premise table, "JOINT … both readings".

**8. Ground (4) for the input condition only** (3.8 (4); 3.6 last sentence).
- *Old (3.8):* "(4) Under R2 no particle and no subset is singled out (3.3); under R1 the set of possible outcomes depends on the registered set unless JOINT-COMPLETE holds for every set (3.6)."
- *New:* "(4) Under R2 the input condition holds for every set of particles registered as the incoming account (3.3); under R1 whether the input condition holds depends on the registered set unless JOINT-COMPLETE holds for every set (3.6). In both readings the candidates depend on the registered carrier through the event's support and outputs at z and through `step` (JOINT, UNTRACED)."
- *Old (3.6):* "R2's condition holds for every such choice (3.3)."
- *New:* "R2's input condition holds for every such choice (3.3); R2's candidates, like R1's, still depend on the registered carrier through the event at z and `step`."
- *Why:* `CollisionCandidate.step` and `CanProduceFrom`'s support and output are at z (3.1).

**9. What carries `collision_output`'s four conclusions** (section 4, row `collision_output`).
- *Old:* "retires: its four conclusions are FU-1 and the fields `whole` of `CollisionCandidate`"
- *New:* "retires: its second to fourth conclusions are FU-1 and the field `whole`; its first, `Complete g test (joint x)`, is R1's premise handed back (`Candidate.incoming`) and is carried by FU-1R's second clause (CHECK-DERIVE-FUSION-A1 C13: the drafted statement follows from FU-1R, FU-1 and `whole`; under R2's hypothesis the first conclusion fails, C5 `r2_hyp_without_joint`)"
- *Why:* C5, C13.

**10. `fusion_share` re-based in full** (section 4, row `fusion_share`; section 9 "Re-base").
- *Old (9):* "**Re-base:** `fusion_share` on FU-2's reading-free positive part with R := `CanProduceFrom`."
- *New:* "**Re-base:** `fusion_share` on FU-2 with R := `CanProduceFrom` at the family x, in its full drafted form: the bounds (`outcome_chance_bounds`) and A := Fus ∧ (requireSep → Sep), so the share of both fusion and separation (the author's \"both decay and fusion\", msg_932; SPEC 3.2 (I)) is kept (CHECK-DERIVE-FUSION-A1 C11; C12: the drafted statement, exactly as drafted, follows from it)."
- *Why:* the scratch re-base (its lines 284 to 294) has A := Fus only and no bounds. As the replacement of the drafted declaration it would drop χ_{Fus∩Sep} and the bounds (`PHYSICS_RULES` 9).

**11. `product_survival` re-based** (section 4, row "3.5 to 3.7 of the SPEC"; section 9).
- *Old:* "| 3.5 to 3.7 of the SPEC | unchanged: the input never enters (`split_share_curved`, `survival_product`, `channel_shares`, `stable_parent`) | unchanged |"
- *New:* "| 3.5 to 3.7 of the SPEC | the library statements called, unchanged (`split_share_curved`, `survival_product`, `channel_shares`, `stable_parent`); the draft's `product_survival` (3.7) is re-based: its `sound` takes `CollisionCandidate` at the family x in place of `Candidate` at z, with the conclusion unchanged (CHECK-DERIVE-FUSION-A1 C9; C10: the drafted statement follows from it) | the draft's `product_survival`: its `pos` and `sound` force JOINT-COMPLETE (C6) |"
- *Section 9:* add "**Re-base:** `product_survival` on R2's `sound` (C9)."
- *Why:* C6, C9, C10.

**12. The author's words, the alarm, and 7.3** (0.6; 7 item 1, last sentence; 7 item 2 heading; 7 item 3).
- *Old (0.6):* "6. **Alarm: none.** The author's words of 30 November 2026 point to R2 and the mathematics carries R2; no step cites a HINT, and the result would read the same without his words."
- *New:* "6. **Alarm (a listing; it decides nothing).** No step cites a HINT, and the result would read the same without his words. With \"the overlap\" read as the incoming account's joint state (UNTRACED), R2 admits a fusion outcome at an input whose joint fails Granularity's test (3.5, R1′; CHECK-DERIVE-FUSION-A1 C4). That reads against the author's \"If it isn't admissible, the particles bounce away\" (12 November 2026, msg_28). R2's premises there (SOUND, SUCC-INPUT, JOINT) are UNTRACED, so the conflict is reported as his hint against them. His later words use the overlap as a property of the collapse options, and the outcome as one collapse's random choice between bouncing and fusing, which is R2's form. The author (26 November 2026, msg_660): \"particles can either bounce off each other, of fuse together depending on how collapse unfolds (what random version is selected once the internal spaces overlap)\". The author (2 December 2026, msg_1095): \"Basically, there will be virtually zero valid collapse options where the particles overlap.\""
- *Old (7.1):* "Under R2 his three cases each have a home: the overlap passing as one particle is a fusion option that passes; where it fails, that option is removed and the options apart carry the odds."
- *New:* "Under R2, with \"the overlap\" read as the overlapped options (his later usage, msg_1095), his three cases each have a home: an overlapped option that passes as one particle is a fusion option that passes; where every fusion option fails, those options are removed and the options apart carry the odds (M-2's skew away). With \"the overlap\" read as the joint state, R2 admits fusion where it fails (0.6), and his words describe R1′ (3.5)."
- *Old (7.2 heading):* "**\"The only states that can exist\"**". *New:* "**\"the only states that can exist\"**".
- *7.3, after "(both UNTRACED)":* add ", with the incoming account's joint state identified with M-1's overlapped wave (UNTRACED; SPEC 3.3 states ONE-MODE for the overlapped options)".
- *Why:* `PREMISE_RULE` 8 (a conflict with a hint is an alarm, listed with its premises, and never settled by giving his words a new meaning); point 5; the archive (msg_660 line 9, msg_1095, msg_28 line 21, msg_28 line 6).

**13. "Not weaker", stated at its strength** (0.3; 3.8 ground (2); G6 line).
- *Old (0.3):* "3. **Not weaker (G6).** Every statement R1 gives at an input that occurs, R2 gives (3.5 (ii))."
- *New:* "3. **Not weaker (G6).** Every statement about candidates, outcomes, shares and totals that R1 (with JOINT at every collision input) gives at an input that occurs, R2 gives (3.5 (ii)). Besides these, R1 asserts JOINT-COMPLETE and 3.6, which rest on R1's own premise. Against R1′ (3.5), R2 does not assert R1′'s zero fusion share at inputs whose joint fails, which rests on R1′'s premises (UNTRACED). Card by card against the draft: corrections 9 to 11 of CHECK-DERIVE-FUSION-A1, after which every drafted statement follows from the cards that replace it (C10, C12, C13)."
- *Old (3.8):* "(2) Where R1 is consistent, it has exactly R2's candidates (3.5 (ii)), so R2 loses nothing R1 gives (G6)."
- *New:* "(2) Where R1 (with JOINT at every collision input) is consistent, it has exactly R2's candidates (3.5 (ii)), so R2 loses no candidate, outcome, share or total that R1 gives (G6). Ground (2) does not compare R2 with R1′ (3.5)."
- *G6 line, old:* "FU-1R carries that every R1 statement at an input that occurs is an R2 statement". *New:* "FU-1R carries that every candidate of R1 at an input that occurs is a candidate of R2".
- *Why:* JOINT-COMPLETE is itself a statement R1 gives that R2 does not; and test 2.

**14. The premise table: JOINT's form and OCCURS' carrier** (section 2).
- *Old (JOINT row):* "| JOINT | the incoming family is registered as the one carrier z the event acts on | both readings |"
- *New:* "| JOINT | the incoming family is registered as the one carrier z the event acts on, at every collision input (3.5 (i) uses this form; R1′ makes it conditional on JOINT-COMPLETE) | both readings |"
- *Old (OCCURS row):* "at every input that collapses, some option has positive odds"
- *New:* "at every input that collapses, some option of the event at the registered carrier has positive odds"
- *Why:* correction 5.

## 7. The document's unfounded objections, each with the place that answers it

The derivation has no list, so it is written here from its premise table and law list (standing addition of 6 December 2026). Each objection below is unfounded, and each place given answers it. The founded findings are the corrections of section 6, not this list.

1. "The collapse acts on the joint state of the colliding particles, so the input must be one complete state (R1)." Answered by 3.1 (both readings act on the one carrier z; they differ only in `incoming`), 3.4 (a) and (b) (JOINT-COMPLETE is an added premise the definitions do not carry), and 3.5.
2. "R2 ignores the interaction between the incoming particles." Answered by 3.1: the event's support, outputs, `step` and odds are taken at the registered carrier z in both readings.
3. "Incoming particles are defined only at infinite separation, so a completeness test during the overlap means nothing." Answered by section 7's established-physics block (IMPORT, comparison side) and 3.3 (`Complete` holds at every frame of each incoming particle's history, the frames of the overlap included).
4. "The counterexample's granularity is unphysical, so it proves nothing." Answered by 3.4 (b): it is a member of the interface's class (like `emit`), it supplies witnesses for a non-implication between definitions, and the class is general (gate 5a).
5. "R1 contradicts the collapse occurring, so R1 is refuted." Answered by 3.8: R1 is not refuted; it is consistent exactly where JOINT-COMPLETE holds (with correction 5's premises).
6. "Taking R2 is a convenience of reuse, not physics." Answered by 3.8, grounds (1) and (2).
7. "The reading-free FU-2 is weaker than the SPEC's FU-2." Answered by section 9 and G6: the SPEC's form and the draft's are one-line instances (compiled).
8. "Conservation must be derived from the collapse." Answered by section 5: A3 is the premise and the collapse obeys it (registry 2.1); nothing derives conservation from the collapse.
9. "ROLLS-OCCUR with A3 forces every conserved reading to zero." Answered by section 5: it is taken at the one wave b that collapses (`RollsOccurAt`), never in the universal form (`rollsOccur_degenerate`).
10. "M-1 shows the overlapped turning almost never passes, so fusion cannot happen and R2 is refuted." Answered by 7.3: STOP; ONE-MODE and PHASE-DENSITY are UNTRACED and not used; nothing rests on M-1.
11. "The instance m = 1 is a chosen number and fails the number test." Answered by G3: it is FU-1's test line showing that decay is FU-1's case, not a statement of the document.
12. "Fusion needs a force across a potential barrier." Answered by SPEC E1 and section 4: the fusion share is the odds of the passing options (FU-2); no force and no potential enter.

## 8. Not yet understood (exact statements)

1. Granularity's test of the joint state of two or more overlapped waves on each internal space, and so whether JOINT-COMPLETE holds for any named collision. Blocked by G_a on C, F, I, G, E (objects-framework (iii), MISSING) and the overlap as a quantity (objects-framework (vi), D-13). (The derivation's item 1, unchanged.)
2. Which reading the Collapse object carries between R2 and R1′: whether the collision event acts on the registered carrier at every collision input (R2), or only where the joint passes `Complete`, with each incoming particle's own collapse elsewhere (R1′). Nothing on file gives either form of JOINT (UNTRACED). R1′ would need item 1 at every collision; R2 does not.
3. Items 2 to 5 of the derivation's section 8, unchanged.

## 9. For the author

Nothing to ask. Things to know:
- The derivation's choice holds: a fusion event acts on a family of complete particles, each complete because an earlier collapse left it so. Where the other reading is consistent, it has exactly the same outcomes, and its one extra statement is that the incoming particles together pass the test of one particle.
- The check found one more way to read "the joint history read as one complete history": the collision event acts on the joint only where the joint passes, and the particles go their own way where it does not. That matches your words of 12 November, "If it isn't admissible, the particles bounce away", if "the overlap" means the incoming particles' joint state. That reading predicts no fusion wherever the joint fails, while the derivation's reading allows fusion wherever a fused product passes. So a fusion observed where the joint state fails the test would tell them apart.
- Your later words read the overlap as a property of the collapse options. On 26 November: "particles can either bounce off each other, of fuse together depending on how collapse unfolds (what random version is selected once the internal spaces overlap)". On 2 December: "Basically, there will be virtually zero valid collapse options where the particles overlap." That is the derivation's reading.
- Every premise involved is an assistant's (UNTRACED), so nothing here decides against your words.

## 10. Files

- Report: `TR\docs\collapse-fusion\reviews\CHECK-DERIVE-FUSION-A1.md`.
- Scripts and runs: `LEAN\patterns_codex2\check_derive_fusion_a1\`, with these files:
  - `FusionReadings_copy.lean`, `copy_run.txt`;
  - `CheckFusionA1.lean` (sha256 `285cd54a747d43458e0159b689edf735cb6e6597154d135e46eaf37c689058e1`), `check_run.txt`;
  - `CheckDraftRebase.lean` (sha256 `350ffb19624fc9f2c868b44ff49edc65c99cd1916358739bea7b460243697d79`), `rebase_run.txt`.

  The last five are also copied to `...\theory_repo\docs\collapse-fusion\reviews\check_derive_fusion_a1_scripts\`. No other file changed.
