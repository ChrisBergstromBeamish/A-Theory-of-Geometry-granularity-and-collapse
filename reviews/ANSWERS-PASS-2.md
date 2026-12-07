# ANSWERS-PASS-2 · the second pass on the author's words of 6 December 2026: the register, the lists of properties version 8, CENTRAL_INSIGHTS_v0.9, the Collapse list, DOCUMENTS.json

**State:** DONE. Sunday 6 December 2026, 20:17 to 20:48 PST (times by `date`; the 2026 Laptop). THEORY_COMMON read, with its read-first list (PREMISE_RULE, PROOF_GATE, the Iron Man protocol, WORDS and COMMON_RULES' Words, the article template); GR_PROMPT.md read; `PHYSICS_RULES.md` items 7 to 14 read. Model: `reviews\ANSWERS-PASS-1.md` with its work folder and `specs\WAVE_PASS_BRIEF.md`. The author's ask (msg_1464): "(a) make sure all our docs are updated with the status of the new proofs and (b) if we obtain new insights, let's add the insights and make sure the results flow and/or inform into the other proofs". No page, part, derivation, card, SPEC, FROZEN.json, registry or Lean file was edited; no `lake`; no sub-agents; no Codex. Next: the project manager's items in section 7.

**Written** (each file copied beside itself first as `.before_answers2`):
- `TR\plan\OPEN_PROOFS_REGISTER.json` and `.md`;
- `TR\library\LEDGER_COLLAPSE`, `LEDGER_GRANULARITY`, `LEDGER_GEOMETRY` (`.json` and `.md`, version 8);
- `TR\library\CENTRAL_INSIGHTS_v0.9.md` (new; v0.8 copied whole and added to);
- `TR\library\COLLAPSE_LIST_FOR_THE_AUTHOR.md`, with its reading copy `READING-COPIES\COLLAPSE_LEDGER_FOR_THE_AUTHOR.html` (the same document, light and dark, as the last pass kept it);
- `TR\plan\DOCUMENTS.json` (copy `DOCUMENTS.before_answers2.json`);
- this file, and in `TR\reviews\ANSWERS-PASS-2_work\`: `register_a2.py`, `ledgers_a2.py`, `insights_parts_a2.md` with `insights_a2.py`, `collapse_list_a2.py`, `documents_a2.py`, `lean_match_a2.py`, `verify_a2.py`, `words_a2.py`, and their numbers (`register_numbers.json`, `ledger_numbers.json`, `insights_numbers.json`, `collapse_list_numbers.json`, `verify_numbers.json`, `words_numbers.json`). Every judgment is written in the scripts with its source; each script runs again to the same result from the `.before_answers2` copies.

**Verified by script** (`verify_a2.py`): the 882 earlier register rows keep key, statement, verdict, group, kind, missing, every earlier column, and their members, waits, Lean names and notes as prefixes; a row's state moved only where its Lean state moved, the old state kept in `state_before_answers2` and at the end of the new one; no SETTLED without its carrier; every earlier field of the three lists of properties kept as a prefix; v0.9 keeps every line of v0.8 except the title and the table's note (both extended by addition); the Collapse list keeps every earlier line except its head paragraph and written line (extended by addition), the start-here section (replaced; kept in `.before_answers2.md`) and the headings it marks; DOCUMENTS.json keeps every earlier entry and key unchanged. Every quotation of the author in the insights and the Collapse list is checked against his archive by script (16 in the insights, 16 in the Collapse list; none not found).

## 1. What was carried, read at source

- **The author's words msg_1466 to msg_1488** (`GR\chris_words\`), word for word. Physics: msg_1466 (the shared tick), msg_1467 (observations as anchors), msg_1468 (both general forms; no N-port form), msg_1470 and msg_1471 (outgoing wholes), msg_1473 (ε and relativity), msg_1474 to msg_1476 (registry 2.6, 2.7), msg_1477 to msg_1480 (one event; distance does not matter), msg_1483 (2.7 literal; the minimum distance in x, y, z and t), msg_1484 (the index line), msg_1485 (2.2's frame), msg_1486 (the literal reading's consequence: "Not really, but if it follow naturally and we can write a lean proof to prove it, then we can adopt it."). Not physics, not carried into the library: msg_1469, msg_1472 (the order of the questions), msg_1481 (the public history rewrite), msg_1482 (uploading the pages), msg_1487, msg_1488 (agents and tokens).
- **The registry v0.10**, entries 2.1 to 2.7 and its Changes (not edited).
- **The anchors**, each checked and fixed: SOURCE-ROLLS-OCCUR (C1 to C13, 18:04 PST; its state line still reads "first pass"); SOURCE-EXCHANGE-SIGN (Fix 1 to 20, 18:25 PST).
- **The derivations**: DERIVE-PATHS-ODDS, DERIVE-KEPT-READINGS and DERIVE-NONNEG-STORES are unchanged since ANSWERS-PASS-1 carried them (files last written 16:39, 16:57 and 16:53 PST). DERIVE-OUTGOING-WHOLES (Fix 1 to 15), DERIVE-EPSILON-FLOOR (C1 to C11), DERIVE-SHARED-TICK (Fix 1 to 15, Fix D) and DERIVE-SHARED-TICK-2 (Fix C1 to C21) at their checked and fixed strength. **DERIVE-FOUR-DISTANCE**: its fix was running when this pass started (file written 20:17 PST, no corrections section); it read CHECKED AND FIXED at 20:30 PST (fixed 20:10 to 20:25 PST, 26 corrections, its one statement that did not agree replaced), and every line here is carried at its fixed strength, which is the check's corrected wording. Registry v0.10's 2.2 frame settles its NU-1, and its consistency alert does not arise (the alert concerns the observer-frame reading of 2.2; the author chose the frame that moves with the particle). DERIVE-STEP-EVERY-WAVE was running and is not carried.
- **The Lean states**: `plan\FROZEN.json` (381 rows; at this pass's start frozen 172, proved 105, placed 43, reviewed 33, verified 28; the project manager merged LEAN-WRITER-5L-3 at 20:44 PST, during the pass, and the pass ran again on the file as it then stood: frozen 111, proved 166, placed 43, reviewed 33, verified 28), with REV-LEAN-5G (applied by FIX-LEAN-5G), REV-LEAN-5L-1 and REV-LEAN-5L-2 (their corrections not yet applied), and `reviews\LEAN-WRITER-5L-3_HANDBACK.md` (61 statements: 49 placed, 12 written from their cards; built, kernel-checked, hashes equal; no review yet).
- **The index's new entry** collapse-odds-paths (Part IV after object-collapse; the author's line, msg_1484; already in `register.json`).

## 2. The register

| | Before | After |
|---|---|---|
| Rows in | 1913 | 1918 (five WRITE cards of the derivations) |
| Distinct statements | 882 | 887 |
| OPEN | 708 | 713 |
| in groups waiting on a missing step | 296 | 296 |
| SPECIFIC / REDUNDANT / ALREADY / NOT NEEDED | 25 / 29 / 106 / 14 | unchanged |

**New rows (5), each a derivation's WRITE card, registered so the batch sees it (group MATH, state "to come"):** R883 OUTGOING-PARTITION (OW-1), R884 WARPED-PIECE (OW-4), R885 PLACEMENT-PAIRING (JT-1), R886 JOINT-FLOOR (JT-2), R887 PHASE-VARIANCE-FLOOR (FD1). Card R675 `registration_floor_of_window` is the row's own (batch column). ONE-LINE cards held by their derivations, not registered: OW-2, OW-3, OW-5; SH-1, SH-2; SE-4, SE-5 (b), SE-6 (c); EF-2, EF-3, EA-2 to EA-4; FD2 (i) (its (ii) WRITE only if a page states N-1); N-2, Q-3, Q-4.

**New columns.** `after_answers2` (what these inputs did), `kind_after_answers2` (9 rows: R661, R675, R647, R060, R062, R065, R081, R082, R692), `lean_after_answers2` (each proved statement that carries the row, with its state word, review and file), `state_before_answers2` (where the Lean state moved), and the seven insight columns `after_eps_window` to `after_exchange_sign`. The verdict column does not follow these columns, as before.

**`after_answers2`: SETTLED 33, NARROWED 162, ADDED WORK 4, UNCHANGED 8 named (688 untouched).**
- SETTLED by the registry and the author's word (3): R647 A8 (registry 2.6), R060 NOT-INTERFERE (his literal reading, msg_1475, msg_1483), R062 STEP-A4 (A4 with η_max = 0 on 2.7 read literally; DERIVE-EPSILON-FLOOR 5, Fix C2; registry v0.10's note).
- SETTLED by a proved and independently reviewed Lean statement that carries the whole row (30): R121 to R131 (Document 5's cards), R165, R166, R168, R173 to R176, R183, R184, R187, R191, R212, R214, R236, R259, R270, R274, R573 (row 50), R574. R130 carries the review's note A1 (conjunct (ii) removed as a duplicate, narrower in its types); R175 keeps the batch's W verdict SPECIFIC for the project manager.
- NARROWED by the evening's results (21; R132, R545, R549 and R672 also by Lean): R661, R053, R829, R442, R132 (outgoing wholes); R675, R056, R649, R672, R835 (ε; R056's threshold half fixed at η_max = 0, R649 reading "E_cap one number in every observer's own units" on 2.7 literal); R065, R061, R063 (2.6, 2.7, 2.2's frame); R081, R082, R086 (the shared moment and one event); R091 (q_P's common floor); R549, R545, R556 (the exchange sign; the two general forms, now proved and placed by LEAN-WRITER-5L-3, their review pending); R692 (ROLLS-OCCUR checked, narrowed lines in section 6). R168 is SETTLED by its reviewed Lean statement and carries the evening's line on its physics too.
- NARROWED by Lean (145, R132, R545, R549 and R672 among them; a review to come (LEAN-WRITER-5L-3's 61), corrections to apply, a part still frozen, or the row naming further statements): the list is in `register_numbers.json`; R265 is narrowed, not settled: its C1 core is proved and reviewed and its part (b) is the card's named GAP. In all, NARROWED 162 = 17 by the evening alone + 145 by Lean.
- ADDED WORK (4): R099 (T2 on C2-JOINT), R010 and R071 (OE-2 and the composition; the entangled pairing), R087 (FLAT-STEP).
- UNCHANGED, named: R024, R058 (candidates), R089 (an observation decides), R487, R699, R713, R797 (their use of ROLLS-OCCUR unchanged), R725 (a candidate); R787 is now NARROWED by its Lean (LEAN-WRITER-5L-3).

**The Lean states.** 212 register rows carry a statement that FROZEN.json holds at proved or beyond; the state of 196 moved, and 16 already said so (47 rows and 46 state moves of these come from LEAN-WRITER-5L-3's merge). State words (WORDS.md): PROVED, reviewed (REV-LEAN-5G with its corrections applied; or REV-LEAN-5L-1's verdict REVIEWED, no correction); PROVED, reviewed after correction (its comment-only corrections not yet applied: the 5L reviews); PROVED, REVIEW PENDING (placed on 4 to 6 December, no review on file); proved in a verified core, not placed. 27 FROZEN rows at proved or beyond sit on no register row: 25 statements proved before the register was built (it took FROZEN's rows in state frozen: space-charge 3, momentum 12, object-collapse 4, attr-amount-of-energy 5, space-colour 1; three of them named in the text of rows R386 and R388, both ALREADY, and R261) and two steps of row 50 (`addVel_line`, `c4_hypotheses_met_every_kappa`, both reviewed; R573 holds row 50).

## 3. The lists of properties (version 8)

| List | Rows | New | Widened by addition | Status words moved |
|---|---|---|---|---|
| Collapse | 68 → 68 | none | 23 | C34 NOT YET UNDERSTOOD → DERIVED; C36 NOT YET UNDERSTOOD → DERIVED; C49 NOT YET UNDERSTOOD → JUST IS; C50 JUST IS candidate → JUST IS; C54 NOT YET UNDERSTOOD → DERIVED; C58 JUST IS candidate → DERIVED |
| Granularity | 57 → 58 | G58 (the floor's four-dimensional distance, q_P) | 12 | G44 JUST IS candidate → DERIVED |
| Geometry | 77 → 78 | Y78 (FLAT-STEP, one chart over a finite step; NOT YET UNDERSTOOD) | 19 | none |

After: Collapse JUST IS 7, DERIVED 20, OBSERVED 1, JUST IS candidate 6, NOT YET UNDERSTOOD 31, HINT 2, DEFINITION 1; Granularity DERIVED 24, JUST IS 2, JUST IS candidate 5, NOT YET UNDERSTOOD 25, HINT 2; Geometry NOT YET UNDERSTOOD 39, DERIVED 31, DEFINITION 3, JUST IS 2, HINT 2, JUST IS candidate 1. C03 stays OBSERVED with the check's narrowings; C07 takes 2.2's frame (msg_1485); every row serving a register row whose Lean state moved carries that state in its carrier.

## 4. The insights (CENTRAL_INSIGHTS v0.9)

| No. | Insight | Status | Register rows (column) | Derivations it informs |
|---|---|---|---|---|
| 84 | ε = κ(η_max,O)·ħ/T_O; with 2.7 literal h/(4T_O) exactly; an action on every clock, converted as clocks and rest amounts are | DERIVED in form; the window NOT YET UNDERSTOOD | R675, R056, R649, R168, R672, R835 NARROWED; R062 SETTLED | DERIVE-FOUR-DISTANCE 10 (its ε rows); collapse-minimum-step (the cap and the window, two caps of one inequality) |
| 85 | Outgoing wholes by "not apart"; no dimension split; anything stable goes together with odds one | DERIVED on named premises (TRIP-APART UNTRACED) | R661, R053, R829, R442, R132 NARROWED; R099 ADDED WORK; R725 a candidate | DERIVE-NONNEG-STORES (R442's division supplied: O1's classes); collapse-decay's D-6 (OW-2, one line) |
| 86 | The moment across overlapping bodies is the Collapse's class | DERIVED (MEET, EXIST-T) | R081, R082, R086 NARROWED; R089 unchanged | DERIVE-T (TC-3 with CONN on each component) |
| 87 | One event: the step is the configuration's move; one tick for every member at every separation | DERIVED on OE-1 and OE-2 (UNTRACED) | R081, R082, R086 NARROWED; R010, R071 ADDED WORK | DERIVE-C2's JOINT (the entangled pairing); row C28 |
| 88 | Entries 2.6 and 2.7 just are; 2.7 literal gives A4 with η_max = 0 | JUST IS + DERIVED + a candidate on the author's condition | R647, R060, R062 SETTLED; R065, R061, R063, R053 NARROWED | DERIVE-EPSILON-FLOOR (A4's margin, its 10.3, closed on the literal reading); DERIVE-SHARED-TICK-2 (its NU-2c closed the same way); DERIVE-OUTGOING-WHOLES (2.7 is where TRIP-APART should be weighed: a candidate, not settled) |
| 89 | Granularity's floor in four dimensions is q_P, π²/4 at every zero, one number for every observer; 2.2 in the particle's own frame | DERIVED (FLAT-STEP UNTRACED for the form reading) | R091, R063, R061, R675 NARROWED; R087 ADDED WORK; R024, R058 candidates | DERIVE-SHARED-TICK-2 (its wait on DERIVE-FOUR-DISTANCE answered: SE-2 stands for every candidate distance; at η = 0 the J× joint floor is the members' least own floor at every N and S2 is forced for undisplaced identical members, so "room for N ≥ 5" and "goes to zero as N grows" hold for η > 0 only) |
| 90 | The exchange sign anchored kind by kind; η per kind derived on the general mixer form; the balanced mixer not required | OBSERVED + DERIVED on UNTRACED premises | R549, R556 NARROWED | attr-exclusion C9 and EX-P11 (mixer part constrained, detector IMPORT, mixture UNTRACED) |

Lines added under insights 6, 9, 18, 19, 22, 27, 28 with S1 (the Lean numbers), 29, 30, 32, 58, 67, 73, 74, 82 (the check's narrowings) and 83. None of the seven is SETTLED as a whole; each carrier holds its statement on named premises, some untraced.

**(b) What closes or narrows an owed item elsewhere, with its carrier** (each in the register's `after_answers2`):
1. Entry 2.7 read literally (msg_1483) closes A4's margin: R062 SETTLED (DERIVE-EPSILON-FLOOR 5, Fix C2; registry v0.10). With it R056's threshold half is fixed (η_max,O = 0) and R649's ONE-CLASS reads "E_cap one number in every observer's own units"; G21's floor reads s·C/E_cap by substitution.
2. At η = 0, DERIVE-FOUR-DISTANCE 11.2 (checked) narrows DERIVE-SHARED-TICK-2's SE-6 statements on the product form (room for N ≥ 5; the tick going to zero with N) to η > 0, and answers that derivation's wait on DERIVE-FOUR-DISTANCE (its section 17): R081.
3. DERIVE-OUTGOING-WHOLES O1 supplies R442's "division into parts" (DERIVE-NONNEG-STORES left it open): R442 now waits on X-21 only for a named arrangement.
4. DERIVE-OUTGOING-WHOLES OW-2 makes D-6's owner map one line: R132.
5. Registry 2.6 settles A8 (R647); registry 2.7 with the author's word settles which reading of "not interfering" is meant (R060).
6. FOUR-DISTANCE's common floor in q_P narrows R091 ("a grain common to every observer"): one exists in q_P, on SHARE-M.
7. Candidates only (they settle nothing): T_C's classes as the "one shared moment" that DERIVE-EPSILON-FLOOR's W2 needs (it would fix events, not one window on every clock, since each clock reads the durations at its own rate, ST-4); O1 and ATTACH (R725); q_P and the spread of a wave against its tick (R024); the motion factors and HIST-DIFF (R058); entry 2.7 and TRIP-APART (R053).

## 5. The Collapse list and DOCUMENTS.json

**The Collapse list.** Questions 6, 8, 9 and 10 marked ANSWERED (evening) with his words, word for word, and what each now rests on; questions 4 (the anchor checked; two lines narrowed to the sources' print), 7 (his word carries his transitive step) and 11 (O1 does not reach ATTACH) marked "changed in the evening"; sections 2 and 5 note C49, C50 (now just are) and C34, C36, C54, C58 (now derived). 9 questions stay open. **Start here (by documents plus register rows, the lists version 8):** 1. question 11 ATTACH and PERSISTENCE (7); 2. question 15 spectator identity (7); 3. question 12 event numbers (6); 4. question 14 carriage (4); 5. question 16 one amplitude per species (3).

**DOCUMENTS.json.** `collapse-odds-paths` added to "documents" after `object-collapse`, in the form of the entries added from a SPEC: title, part IV, index_row, index_text (the author's line, read from `register.json`), spec, spec_title, working_title (F.1), spec_state, requires and requires_ids (F.3), spec_lists (a) to (d), page, hand-back, derivation, open proofs, object properties, next_step, entry_source. The program keys (status, status_steps, build_status, waits_on, waits_by_program, the lean keys) are left for `tools\make_status.py`, whose field they are. 91 → 92 entries; no other key changed.

## 6. No watering down; physics item 8; premises; words

**Physics item 9.** No result is written weaker than its carrier. The narrowings carried are the checks', each as its derivation states it: SOURCE-ROLLS-OCCUR C12 and C13 narrow two lines of ANSWERS-PASS-1 (insight 82, R692, C03): the angle coupling is OBSERVED as an excess, its per-event strictness carried through an IMPORT (Bothe and Maier-Leibnitz's rate comparison) and Compton and Simon's finding of no non-conforming event, where the last pass wrote "the angle relation" per event; the charge line is a 90% C.L. upper limit of 379 signal events, where the last pass wrote no event; the narrower wording assumes no premise of general relativity, it follows the printed sources. The derivations' own narrowings are carried at their words (OUTGOING-WHOLES Fix 3, 4, 6, 7; EPSILON-FLOOR C5, C6; SHARED-TICK Fix 1, 2, 3, 11, 13, D; SHARED-TICK-2's seven; FOUR-DISTANCE N1 to N6; EXCHANGE-SIGN's fourteen). Strengthenings carried: R647, R060, R062 settled; C34, C36, C54, C58, G44 moved to derived; C49, C50 to just is. R265 is written NARROWED, not SETTLED, because its review names its part (b) a GAP.

**Physics item 8.** Each insight names the premise of general relativity it touches, as a premise, with the burden on it: 84, general relativity's local premise against one registration edge for every observer (the one surface is not the edge of what observers register where clock rates differ; Pound and Rebka are no test between the two accounts); 86 and 87, the relativity of simultaneity (its merge of every family's moments) and its front; 89, P-INT and P-CONT (the interval carries no floor on special relativity's own chart); 85, the textbook premise that the grouping into particles is given from outside the Geometry (IMPORT, DERIVE-OUTGOING-WHOLES 10). 88 and 90 touch none.

**Premises reported** (none of the pass's own): A3, A3.1, A3.2, A3.4, A3 item 5; registry 2.1 to 2.3, 2.5 to 2.7; and the UNTRACED and IMPORT premises each entry names (REG-WINDOW, REG-PURE, REG-IN, REG-4D, D8, ONE-RATE, TRIP-APART, C2-JOINT, DIM-CHART, OE-2, the composition, SHARE-M, FLAT-STEP, EX-P11 with the mixture reading, each experiment's reduction). **Alarm (physics item 7), listed and deciding nothing:** DERIVE-FOUR-DISTANCE NU-8 (with 2.6 and 2.7 literal the Collapse acts only on packets whose zero set is not empty) stands beside the author's "Not really" (msg_1486); its premises are his entries 2.6 and 2.7, his literal reading and mathematics on the class, with no IMPORT and no unreviewed law; he named what would adopt it (a natural derivation and a Lean proof); it is carried as a candidate (insight 88; row C50), and DERIVE-STEP-EVERY-WAVE is on it. Nothing here says whether any two internal spaces pair to zero.

**Words** (`words_a2.py`, `GR\project\tools\check_words.py` on every file written, against its copy before): 0 new hits in the pass's own sentences, this file included. The 13 hits the tool reports as new in the other files are earlier text whose excerpt moved (the three lists' titles, and earlier notes and carriers that end in the flagged word for the lists, before the appended "answers 2"), and the document id `wf-born-rule` (three times).

## 7. For the project manager

1. LEAN-WRITER-5L-3's 61 statements (merged at 20:44 PST) wait on their independent review; the register reads them PROVED, REVIEW PENDING. REV-LEAN-5L-1's 19 statements with verdict REVIEWED are `proved` in FROZEN.json; the review proposes `reviewed`. The 32 and 54 statements reviewed after correction wait on their comment-only corrections (and R5L2-10's proof change) by the next writer of the patterns root.
2. REV-LEAN-5L-2: R171's private `least_under_comparison` has no caller (G7); and the collapse-minimum-step page links nine names private in the placed module.
3. SOURCE-ROLLS-OCCUR's state line still reads "first pass"; its corrections section shows it fixed. The check's four further IMPORTs (v. Baeyer, Ellis and Mott, Shankland's "Expected", Borexino's Monte Carlo and quenching) are not yet in its law list.
4. DERIVE-FOUR-DISTANCE section 15 keeps its consistency ALERT as a clash between readings; registry v0.10 records that on the author's frame (msg_1485) it does not arise. Its ten "candidates for the next check" stand (section 23).
5. 27 FROZEN rows at proved or beyond have no register row (section 2); whether to register them is yours.
6. The author's page for this pass (the last pass wrote `ANSWERS_1_INSIGHTS.html`) was not written: it is not among the files this brief names.
7. The batch has not yet seen R883 to R887 and card R675; the pre-proof gate is next for them.

**For the author:** none. Every question this pass met is answered on file or is a task for the mathematics or an observation (TRIP-APART, OE-2, the composition, the window T_O, FLAT-STEP, X-21).

## 8. Token use

About 290,000 tokens (an estimate from the context in use at the end of the run; about 330 KB of files read, the large ones by headings and named sections).
