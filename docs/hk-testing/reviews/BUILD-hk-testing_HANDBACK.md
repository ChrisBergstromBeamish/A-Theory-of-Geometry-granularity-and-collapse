# BUILD-hk-testing: hand-back

**State (Sunday 6 December 2026, 15:12 PST, by `date`; work from 14:45 PST):** DONE, first pass. THEORY_COMMON read; GR_PROMPT.md read; PROOF_GATE.md read. The page `TR\docs\hk-testing\hk-testing.html` is built from `parts\` by `tools\build.py`; its `check.py` gives PROBLEMS 0; `check_quotes.py` 0 not found (33 quotations of the author, all in his archive; 39 quotations of files, all found); `check_words.py` 0; `check_local_links.py` 0 problems (110 local, 18 web); `check_numbers.py` APPROX 2 (read: the name of the requirements' group "no approximation (R5 to R7)", a mention of the requirement, not an approximation), CHOICE 0, VALUE 0. Rendered in light and dark (11 blocks each, headless Edge) and looked at. `OPEN_PROOFS.json` (0 rows; 5 waits that are not proofs, listed apart) and `OBJECT_PROPERTIES.json` (0 rows) written. No proof of any kind written (msg_1449); no sub-agent; no `lake`; no file changed outside `docs\hk-testing\`; nothing pushed. Next: the wave-8 pass; the author's word on the items under "For the author".

## The page

- **Title:** *How to Test Any Document of the Theory: Every Brief for a Check Names the Premise Under Test and Where Each Unfounded Objection Is Answered, Every Proof and Draft Has One Independent Check, and the Lean Is Rebuilt With Its Axioms Printed.*
- **Why that strong.** It is the SPEC's F.1 title with the same three clauses, each at its carrier: (1) item 8 of `PHYSICS_RULES.md` ("Every AI reviewer gets the same job in its brief."), item 9 ("Every AI reviewer gets the list of unfounded objections, with the place in the document that refutes each."), and the standing addition of 6 December 00:13 to `THEORY_STEP_BRIEFS.md` that attaches that list to every check template; (2) R23; (3) R22 with step P5 (the controller's rebuild). The one change from F.1: "the Reviewer Is Told" became "Every Brief for a Check Names", because `WORDS.md` keeps "reviewer" off a page; same strength. The title states no physics.
- **Form.** The SPEC (F.6, B12's default) asks for the reference form; the build brief asks for the template's order. Both are met: the claim box (in mathematics: "None"), the header, the block on established physics, Sections 1 to 7 in the template's order (Section 3 holds each point's exact form, carriers and test, since the page has no mathematics; Sections 4 and 5 say "none" and list what the page waits on), Appendices A (seven objections to the method, each with its answer) and B (what is in force and what is not). About 10,000 visible words; three static pictures (no motion is the idea).
- **Placement.** The brief says "Part X"; `register.json` places `hk-testing` in Part 0 (item 2, "Housekeeping, and how to read these documents"), and Part X ("Gaps and verification") has no items yet. The page's kicker follows the register: Part 0. For the project manager to confirm.

## Each claim with its carriers

| Point | Claim (short) | Carriers |
|---|---|---|
| Claim box, title | as above | PHYSICS_RULES items 8, 9; THEORY_STEP_BRIEFS standing addition (6 Dec, 00:13); R22, R23 (`docs\lib-requirements\SPEC.md` T.2); TEST_PLAN L1 to L5 |
| 2.1 | Why an assistant has trouble; the pull in two directions | the published page "The AI Reviews" (its three paragraphs, copied by program, compared character for character); PHYSICS_RULES item 7; msg_1143, msg_13/14, msg_297 |
| 2.2 | The cases on file | the run log `wp52...\OVERNIGHT_PLAN_AND_STATE.md` lines 115, 132 to 165 (772 declarations in 41 modules; the cut; the three steps; the take-down); msg_1117, msg_1120, msg_1124 to 1127, msg_1162 (with its note: REV-5's three sentences), msg_1180 to 1182; `MISTAKES.md` rows 6, 7, 8, 10, 22, 23 (msg_1052); lib-requirements T.3 K-b, K-d, K-j; Document 10 (public title) |
| 2.3 | Roles; who drafts what; the author's part | THEORY_STEP_BRIEFS step table and T0 to T9, T-GAP; CODEX_CLAUDE_DIVISION §1 to §4a; msg_767 (Iron Man); msg_1148 |
| 2.4 | What a brief for a check carries | PHYSICS_RULES items 7 to 12, 14; msg_297, msg_742; Document 6 Appendix A (public, `#appxA`, `#A9`); the standing addition of 00:13; R9 |
| 2.5 | One independent check; weakening to the author; "100% approval" | R23, R15; T1 of SERIES_STAGE_BRIEFS (eight points); WORDS.md status words; msg_1128, msg_1143; TEST_PLAN D8, D9 (waiting) |
| 2.6 | The Lean rebuilt; frozen statement; member; sentence; two audits; the hold; four checks to come | msg_1029; R22, R13, R15; TEST_PLAN L1 to L5; `plan\FROZEN.json`, `tools\freeze_hash.py`; BUILD_COMMON_v2 addition 1, msg_1447; THEORY_STEP_BRIEFS standing addition 06:56, msg_1441; msg_1449; FULL_SEQUENCE_PLAN step 6; lib-requirements Q1 text with msg_1437 |
| 2.7 | Requirements by number; each kind of result | lib-requirements F.4 groups and T.2 (one holder, its a5 and finding 4); R16, R18, R20, R21; Document 12 (public) |
| 2.8 | Test it yourself; the signs of the pull | the published page's form; PROMPT_ROUND_1 R2; T1 point 1 of SERIES_STAGE_BRIEFS (the six signs, quoted); PHYSICS_RULES item 9; T1 point 7; Document 1 (public) |
| 2.9, 3.9 | The published debate; not yet run | the published page; msg_1143, msg_1148, msg_1161; the readme of `AI-reviews\document-1\` |
| 3.3 | The roles table | made by `build.py` from the step table P0 to P11; `check.py` (g) compares |
| 3.8 | The review form; the verdict sentence proposed as a bridge and then an extension | the published page (its five items copied by program); msg_1143 (his form, quoted); PHYSICS_FRAMING.md ("reviewer prompts"; the check before any framing edit); msg_1360 |
| 7.1 | The earlier page's lines that say less or other than today's carriers | the published page; register.json (gr-definition's line); `gr_test_passes_every_metric` and `fixed_amount_conserved_iff_fdr_zero` (public, lean-proofs at gr-site-v2.26.0, lines 1029 and 419, read by `git show`; GR_PROMPT §2 and §5: proved, reviewed) |

**Where the page says less than its carrier:** none. **Where it says other than its SPEC, and why** (each carried, each newer than the SPEC of 00:13): (i) 2.4's objections list is now in force (the standing addition placed K1 at 00:13); (ii) 2.6 adds the per-article Lean audit (msg_1447, BUILD_COMMON_v2), the minimum-chain audit (msg_1441) and the hold (msg_1449); (iii) 2.6 states the four further Lean checks as decided (msg_1437 answered lib-requirements' Q1, which the SPEC's K5 awaited); (iv) 2.7 adds "by kind of result" (the brief's "the observations that could decide"); (v) 7.1 lists the earlier page's lines (BUILD_COMMON_v2, addition 4); (vi) 2.3 names no product for the roles (B16's default; the SPEC's own 2.3 names both products, its T.3 and B16's default do not: the default was applied). Left out from the DRAFT (hints only): its sentence that the corrected clock statement "was then proved in Lean", and its case of a sentence shown as the author's words, whose carrier this pass did not trace.

## Owed items

No Lean statement and no owed derivation: `OPEN_PROOFS.json` has 0 rows (searched `plan\OPEN_PROOFS_REGISTER.md` for `hk-testing`: no row). The page waits on five things that are not proofs, listed apart in that file: the published debate's rounds (after all the physics, msg_1161); the four further Lean checks (after the documents are finished and uploaded, msg_1437); "100% approval" by three readers (B12); the verdict sentence as bridge and extension (K2, with the titles); the earlier page's four out-of-date lines (its next published version).

## Lean audit (BUILD_COMMON_v2, addition 1)

This document holds no Lean statement. It cites two public statements only in 7.1, as the carriers against which the earlier page's lines are measured; both are held by the relativity documents (Document 1 and Document 3, `gr-definition` and the circumstances), not here. Verdicts: ON CHAIN 0, STEP 0, DUPLICATE 0, SPECIFIC 0, UNUSED 0 (no statement held).

## Premises (each labelled for the pass; none from the three objects)

| Premise | Page label | Brief's label | Could the Granularity or the Collapse carry it? |
|---|---|---|---|
| An assistant trained on textbooks reads their premises as settled and measures a document with the premise under test (the published paragraphs) | EXPLANATION | OBSERVATION (the cases of 2.2 are the observations on file of assistants doing so; not an observation of physics) | No: a statement about assistants |
| Each statement of 2.3 to 2.9 and of Section 3 describes a file or a program of the project | EXPLANATION | OBSERVATION (the files on disk) | No |
| The author's words | HINT | HINT (not one of the four; carries nothing) | No |

None is DERIVABLE, JUST IS or IMPORT. `OBJECT_PROPERTIES.json`: 0 rows (the page needs no property of the Collapse, the Granularity or the Geometry).

## Candidate insights (method, not physics; none settles an OPEN_PROOFS row)

1. **The external review prompt lacks the objections list.** `AI-reviews\document-1\PROMPT_ROUND_1.md` puts textbook matters "outside the question" (its R3) but carries no list of the document's unfounded objections with the places that answer them; item 9 gives that list to every AI reviewer, and the standing addition of 00:13 placed it in the internal check templates only. When the prompt is rebuilt before round 1, it needs the same line. Status: candidate (a finding by reading). Rows settled: none.
2. **Four verdict vocabularies for overlapping audits.** GENERAL/SPECIFIC (G1 to G10, R9), ON CHAIN/STEP/DUPLICATE/SPECIFIC/UNUSED (the per-article audit), WRITE/ONE-LINE/ALREADY/NOT NEEDED (the minimum-chain audit), AGREE/AGREE AFTER CORRECTION/DOES NOT AGREE (the checks) apply to the same statements; one table mapping them (for example DUPLICATE and ALREADY; SPECIFIC in both) would let the pass merge the audits by program. Status: candidate. Rows: none.
3. **The debate's conclusions block should be generated from each document's claim box.** The published page's statement of Document 1's conclusions is narrower than today's Lean (7.1 (d)); since the two blanks "have to match the document's own conclusions in full", a hand-written block drifts from the claim it is measured against. Status: candidate. Rows: none.

## Rebuild list (BUILD_COMMON_v2, addition 4): where the earlier page says more or less than today's carriers

The published page "The AI Reviews" (3 December; nothing published changes here): (a) Document 1's older title ("Incorrect"); the register's line now reads "The definition of conservation used by Einstein, why it fails, and what we use instead."; (b) "Documents 2, 3 and 4 are added here as each is written." (Documents up to 12 are published since); (c) "The first prompt is sent when the document has passed its own checks." (the author's later msg_1161: after all the physics); (d) LESS than today's carriers: "the statement holds for every round, still clock and ruler" (today `gr_test_passes_every_metric`: every metric of its class) and "it is off wherever there is a redshift between two places" (today `fixed_amount_conserved_iff_fdr_zero`: the exact criterion between every two observers, the work that changes the motion included). The DRAFT of 4 December: carried as starting text; its ten tests rebuilt as citations by number; its four questions retired (B12, B16).

## Checks (every hit read)

- `tools\check.py`: PROBLEMS 0. (a) 2 Lean links at gr-site-v2.26.0, both at their lines; (b) 15 repository links exist; (c) no placeholder; (d) 53 ids unique, 95 in-page links resolve, 47 required ids present; (e) both blockquotes equal the published text character for character (853 and 1,445 characters), both inline quotations found; (f) R1 to R25 all named, no requirement sentence stated; (g) roles table = step table P0 to P11; (l) no message number, local path or private detail; (m) 0 failing words in our own sentences. Reported, read: "pull" 9 times, all the pull toward textbook physics, none of gravity; "may be drafted" (a permission, not a hedge); "agree"/"match" 13 (verdict tokens and "the blanks must match", none a claim of agreement with established physics).
- `check_quotes.py`: 0 not found or unlisted (33 of the author, 39 of files, 14 of the page's own objectors in Appendix A, 1 the page's own proposed sentence).
- `check_words.py`: 0 / 0 / 0. `check_local_links.py`: 0 problems. `check_numbers.py`: APPROX 2 (the group name "no approximation (R5 to R7)", twice; the requirement against approximations named, none used); CHOICE 0 and VALUE 0 after three rewordings (the six signs of the pull now quoted from T1; "the three objects" written out; the round-1 prompt's "chosen clocks" without a number).
- Renders: `reviews\BUILD-hk-testing_work\renders\` (top, the block on established physics, Figures 1 to 3, 2.1, 2.2, 3.3, 3.8, Section 5, Appendix B; light and dark). Looked at: the figures' text sits inside its boxes in both themes; the published blockquotes and the proposed sentence read in dark.

## For the author

This is the page "How to test": why AI is hard to use as a tester here, how AI was used, and how anyone can test the work without trusting it. It states no physics and needs no proof. Two things wait for you, neither new: whether "100% approval" (three readers, every step) binds every document or only the relativity ones (B12), and a rewording of the review's verdict sentence as "extends established physics here ..." in place of "Established physics is wrong because ...", which keeps every conclusion and goes to you with the reframed titles (3.8). The published AI-reviews page has four lines that are out of date, listed for its next version; one of them states Document 1's conclusions more narrowly than the Lean now proves.

## Tokens

About 230,000 input tokens read in all (the brief's files, the SPEC and DRAFT, PROOF_GATE, GR_PROMPT, THEORY_COMMON, the step templates, CODEX_CLAUDE_DIVISION, PHYSICS_FRAMING, the lib-requirements and hk-setup SPECs whole, the published page and prompt, the test plan, the mistakes list, the run log's 3 December section, CENTRAL_INSIGHTS v0.5 by its heads and entries 28 and S1 to S9, eight archived messages whole, the model tools), and about 45,000 output tokens; an estimate, not a meter reading. No sub-agent.
