# SERIES-ALIGN-19: the nineteenth consistency pass (the queue `specs\SERIES_ALIGN_19_QUEUE.md`)

State: DONE. Started Sun 6 December 2026, 06:48 PST (by `date`). Backups taken at 06:53:20; edits 06:53 to 06:59; the reading copy rebuilt at 07:00:09; `check_align19.py` ALL PASS (47 checks) at 07:00; this report written from 07:00 PST with the Write tool (all times by `date`).

Read: `PHYSICS_RULES.md` (7 to 14); the standing additions of `specs\SERIES_WAVE_1_MESSAGES.md` (01:15 and 03:51: no sub-agents; none spawned); the queue (C19-1 to C19-4); the author's words in `GR\chris_words\` (msg_1434 to msg_1436, msg_1437, msg_1192, and msg_1438 to see what it answers); `reviews\SERIES-ALIGN-18.md` (the model); `reviews\AXIOMS-B2.md` sections 6 to 8 (where "B2's change 5" and its question were written); `library\edition1_candidate\` `A3_AND_P0_v0.7_candidate.md`, `CHANGES.md`, `FOR_THE_AUTHOR.md`, the head of `MANIFEST.json`; `docs\momentum\derive\MOMENTUM_GENERAL.md` 3.4 (1) to (5), section 2's notation lines, section 4's head and section 9 item 1 (line 303); `GR\FOR_CHRIS_WHEN_HE_RETURNS.md` Part 1a, Part 8 items 14 to 16, Parts 10, 11.0, 11.7, 12.0, 12.2's note of 00:07; `plan\04_QUESTIONS_FOR_CHRIS.md` whole; the Q1 lines of `docs\lib-requirements\SPEC.md` and the 2.8, (b) and For-the-author lines of `docs\hk-verification\SPEC.md`; `GR\reviews\ENGINE-FIRST-PASS-1.md` (head and section 4); `GR\HANDOFF.md` lines 1472, 1473, 1476 (read only).

- **Done:** C19-1, C19-2, C19-3, C19-4.
- **7 files changed,** each backed up first beside itself (`.before_align19` before the extension) at 06:53:20: `TR\library\edition1_candidate\A3_AND_P0_v0.7_candidate.md`, `...\CHANGES.md`, `...\FOR_THE_AUTHOR.md`, `GR\FOR_CHRIS_WHEN_HE_RETURNS.md`, `TR\plan\04_QUESTIONS_FOR_CHRIS.md`, `TR\docs\lib-requirements\SPEC.md`, `TR\docs\hk-verification\SPEC.md`. Edit tool only; each old text found once before its edit; every file keeps its CR LF line ends.
- **The reading copy** `READING-COPIES\FOR_CHRIS_WHEN_HE_RETURNS.html`, rebuilt at 07:00:09 with `make_for_chris_html.py <in.md> <out.html> "<kicker>"` (17 parts, no duplicate ids). Before it, the tool run on the backup with SERIES-ALIGN-18's kicker gave the old copy byte for byte. Old copy kept as `SERIES-ALIGN-19_work\FOR_CHRIS_WHEN_HE_RETURNS.before_align19.html`; kicker in `html_kicker.txt`.
- **Not touched:** version 0.6 and the live folder of the axioms; the principles and secondary candidates; `MANIFEST.json`; HANDOFF; any derivation, page, Lean file or FROZEN file. No Downloads folder opened or listed; no search from the home folder or a drive root. No sub-agent.


## 0. No watering down (item 9), and the strength of each statement

- **Weakened: nothing.** The sentence "Linear and angular by one condition" stands word for word (item 4 of A3 is line 52 of `PRINCIPLES_DRAFT_v0.6.md`, byte for byte, checked).
- **Beside it, not in its place** (C19-1, said so in the note itself): (i) its class in his words (msg_1435) and in the mathematics' (MOMENTUM_GENERAL 3.4 (3)); (ii) the N-body form, cited, not added as a premise (3.4 (2), (4), (4′); CHECK-MOM), with msg_1192 quoted; "His later words (msg_1435) lead and neither is dropped".
- **Exact beyond the queue's short form, from the same carrier:** the note also says, from 3.4 (2) and (3), "in two or more coordinates", and that "for two bodies on whole-history options it does not follow at a moment at which a removed history has the two apart". Not new to him: alert C1 (04 Part C) and AXIOMS-B2 section 6 told him both. It adds the premises with their labels and the one item not yet understood (MOMENTUM_GENERAL section 9, item 1).
- **C19-4:** his words say "our own lean docs, but not external ones" and "wait until ... finished and all docs are uploaded". The decided sentence is the project manager's reading of them (the queue's words, labelled so at each place). "Mathlib" is the queue's example of external code, not his word. Check (4), no local name copied from Mathlib, audits our own Lean, so it stays inside his words.
- **C19-2:** "the repository's own text stays as it is" is the project manager's reading of "5. nothing changes" (HANDOFF 06:37), labelled so. One consequence is written at Part 8, item 16 (e): "so this section of CLAIMS.md is not written".
- **Premise of general relativity touched:** none by this pass, which derives nothing. A3's "against 4" stands as it was.
- **Unreviewed laws and imports the entered note rests on:** none (MOMENTUM_GENERAL section 9, item 1: "no IMPORT and no unreviewed law"). UNTRACED: FILTER-ODDS's premises, OVERLAP-REMOVED (ONE-MODE, PHASE-DENSITY), APART-PASSES. A hypothesis: AMOUNT-FIXED. Alarm from this pass: none.


## 1. Every change: file, line (at 07:00), old and new text

### C19-1. Axiom change 5 (msg_1435)

**What was already there.** Change 5 had been applied in the candidate by LIB-EDITION on 4 December: `A3_AND_P0_v0.7_candidate.md` is the one holder, and item 4 carries the MOMENTUM-1 sentences word for word, "Linear and angular by one condition" included. The principles candidate points to it (CHANGES P-2, P-3). Confirmed by `verify_item4.py`. So this pass made no new copy. It added the note and the DECIDED marks.

A1. `A3_AND_P0_v0.7_candidate.md`, line 13 (new, after item 4, before item 5, a paragraph of item 4). Old: nothing. New, the whole paragraph (also in CHANGES A-4 (a), byte for byte, checked):

> *Beside the sentence "Linear and angular by one condition" (change 5, decided by the author's msg_1435; added by SERIES-ALIGN-19, 6 December 2026). The sentence stands above word for word as version 0.6 wrote it; what follows is stated beside it, never in its place.* (i) **Its class, in the author's words.** The author (msg_1435, 6 December 2026): "This is for a collision of two particles. In nature, two particles often collide, which means this is OK." The class in the mathematics: two bodies with options at one moment, every removed option having the two at one place (an overlap); there one condition, X_R = X₀, keeps both the centre of energy and the moment about every point, for every joint odds (`docs\momentum\derive\MOMENTUM_GENERAL.md`, 3.4 (3)). Here X₀ is the centre of energy, X_R the energy-scaled mean place of the removed options, x̄_a the mean place of body a, m_a its mean place over the removed options and 𝓔_a its amount of energy (MOMENTUM_GENERAL, section 2). (ii) **The N-body form the mathematics gives, cited here and not added as a premise.** The author (3 December 2026, msg_1192): "Also, we shouldn't have one body, or two bodies. It should always by N bodies." For N bodies, in two or more coordinates, the moment about every point is zero exactly when X_R = X₀ and S = Σ_a 𝓔_a (x̄_a − X₀) ∧ (m_a − X₀) = 0 (3.4 (2)), and the two conditions together keep both; for every N of 3 or more the second does not follow from the first (3.4 (4), (4′); checked in `docs\momentum\reviews\CHECK-MOM.md`), and for two bodies on whole-history options it does not follow at a moment at which a removed history has the two apart (3.4 (3)). Its premises, with their labels (MOMENTUM_GENERAL, section 9, item 1): no IMPORT and no unreviewed law; FILTER-ODDS in its 0/1 form, DERIVED on UNTRACED premises; OVERLAP-REMOVED (on ONE-MODE and PHASE-DENSITY) and APART-PASSES, UNTRACED; AMOUNT-FIXED, a hypothesis. Not yet understood: whether the odds the Collapse and Granularity give contain, for N of 3 or more, a member that keeps the centre of energy with S ≠ 0. His later words (msg_1435) lead and neither is dropped: the sentence stands, for a collision of two particles, and the N-body form stands beside it.

A2. Same file, line 1 (the header), added after "Each change, with its old and new text: the edition's `CHANGES.md`.": "**Change 5 DECIDED** (the author's msg_1435, 6 December 2026; marked by SERIES-ALIGN-19): this file as the one holder of A3, with item 4's sentences on MOMENTUM-1 word for word. One addition since 4 December: a note beside item 4's sentence "Linear and angular by one condition", giving its class in the author's words and citing the N-body form the mathematics gives (the edition's `CHANGES.md`, A-4). The sentences of item 4 are unchanged. This file becomes the source only when it is released."

A3. `CHANGES.md`, line 3 (new): "STATE added (SERIES-ALIGN-19, ... 06:54 PST by `date`): **change 5 DECIDED** by the author's msg_1435 (section 1.3, with P-2, P-3 and A-1 to A-3); one addition ... (A-4 below). Out of date by A-4 and not changed here: section 1.5's line check for that file, and its sha256 and bytes in `MANIFEST.json` ...".
A4. `CHANGES.md`, line 48, the first paragraph of 1.3 (new): "**DECIDED (the author's msg_1435, 6 December 2026; marked by SERIES-ALIGN-19).**", then his words, which question they answer, "Beside the sentence ..., its class in his words and the N-body form the mathematics gives, cited and not added as a premise: A-4."
A5. `CHANGES.md`, lines 226 to 263, a new entry **A-4**, after A-3 and before S-1: (a) the note, old "(nothing ...)", new as A1; (b) the header passage, old and new as A2; its authority (his words; the question as AXIOMS-B2 wrote it; the queue); its Lean: `one_condition` (written for two bodies), and the N-body cards M-4, M-4b, M-4c are scratch ("Scratch proofs are not a build, a kernel replay or a review.", MOMENTUM_GENERAL section 4).
A6. `FOR_THE_AUTHOR.md`, line 3 (new state line) and line 17, item 5, added at its end: "**DECIDED (msg_1435, 6 December 2026; marked by SERIES-ALIGN-19).**", then his words, the class beside the sentence, the N-body form (S = 0; 3.4 (4), (4′); CHECK-MOM) with msg_1192, "Your later words lead, and neither is dropped. The sentence itself is unchanged (`CHANGES.md`, A-4)."
A7. FOR_CHRIS 12.0, item 3 (line 560). Old start: "3. **Axiom change 5.** It would gather ...". New start: "3. **ANSWERED (msg_1435, 6 December): yes to axiom change 5, for a collision of two particles.**", then his words. Then what was entered: the candidate only; the class; the N-body form, cited; msg_1192; later words lead. Then "Changes 1 to 3 of the edition still wait for their Lean (the note of 00:07 in 12.2), and the edition becomes the source only when it is released." Then "The question was: " and the old item, unchanged.
A8. 04, B2 (line 67), added at its end: "**Change 5 (A3 in one file): DECIDED (msg_1435, ...).**", then his words, the two notes, "The rest of this question stays with you; the edition becomes the source only when it is released." 04, C1, line 107 (new, after its last line): "*Added by SERIES-ALIGN-19 ...*", then his words, then "The sentence "Linear and angular by one condition" now stands in the candidate A3 with that class beside it and the N-body form cited (B2). Central result 11's sentence is not part of change 5 and is not changed."

### C19-2. The NICER repository's own text (msg_1436)

B1. FOR_CHRIS 12.0, a new item 5 (line 562): "5. **ANSWERED (msg_1436, 6 December): the NICER repository's own text.** Asked in my message of 6 December; it was not on this list before (its place here: Part 8, item 15 (e), and item 16 (e)). Your answer, word for word: The author (msg_1436, 6 December 2026): "5. nothing changes" Read as that question (the project manager, the run log, 06:37): the repository's own text stays as it is."
B2. FOR_CHRIS Part 8, item 16 (e) (line 277), added at its end: "**Your answer of 6 December** (12.0, item 5): The author (msg_1436, 6 December 2026): "5. nothing changes" The repository's own text stays as it is, so this section of CLAIMS.md is not written."
04 has no entry on it (searched: NICER).

### C19-3. The engine upgrade (msg_1434)

C1. FOR_CHRIS 12.0, item 2 (line 559). Old start: "2. **The engine upgrade** failed its go/no-go test after both fix rounds:". New start: "2. **ANSWERED (msg_1434, 6 December): (c), used now as a first pass, with Claude checking every result.** Your message quotes option (c), then answers, word for word: The author (msg_1434, 6 December 2026): "How many tokens does it take each time? It seem like we should run it, and we can check the results together." The first run: `GR-Dec 3\reviews\ENGINE-FIRST-PASS-1.md`. At 06:43 it had stopped at its first step with 0 rows (the engine refused the theory's folder, and the report says what it needs), so no figure per checked row is measured yet; its section 4 gives the engine's own cost (a local program, no model tokens) and an estimate for Claude's check of each row. The project manager resumed it the same minute on another route (the run log, 06:43). The question was: ", then the old item, unchanged.
C2. FOR_CHRIS 11.0, a new line under its heading (line 445): "**ANSWERED (msg_1434, 6 December): option 3, used now as a first pass, with Claude checking every result.** Your words and the first run: 12.0, item 2." (The heading is unchanged, so its anchor stays.)
C3. FOR_CHRIS 12.0, the line after the list. Old: "Question 2 is 11.0 asked again; its figures are shown rounded here, and 11.0 gives them in full." New: the same, then " 11.0 is answered with it."
04 has no entry on it (searched).

### C19-4. The four Lean integrity checks (msg_1437)

D1. FOR_CHRIS 12.0, item 4 (line 561). Old start: "4. **Four Lean integrity checks** from the document you showed on 5 December:". New start: "4. **ANSWERED (msg_1437, 6 December): our own Lean only, after the documents are finished and uploaded.**", then his words in full with the address. Then: "Decided from these words (the project manager, SERIES-ALIGN-19's queue, C19-4): the four checks apply to our own Lean only, never to Mathlib or other external code, and they run after the documents being written are finished and every document is uploaded to that repository. Entered in the specifications `lib-requirements` (its Q1) and `hk-verification` (its 2.8). The question was: ", then the old item, unchanged.
D2. `lib-requirements\SPEC.md`:
- line 3, a "Changed ... 06:56 PST" sentence at the end;
- line 99. Old: "None waits: Q1 is with the author under its default, on the line below." New: "None waits: Q1 is answered (msg_1437), on the line below.", with a note quoting the old;
- line 101. Old: "With the author, default applies: Q1 (optional engine checks, not requirements). Q1 is a new requirement for his yes (For the author). Until he answers, the page states none of the four checks; nothing waits on it." New: "Answered: Q1 (the author's msg_1437, ...). Decided from his words (the project manager, ...): [the decided sentence, with the repository's address]. Nothing waits on it now.", with a note quoting the old. SERIES-ALIGN-16's note is kept after it;
- line 140, a new paragraph before Q1: "**Q1. ANSWERED (msg_1437, 6 December 2026).**", his words, the decided sentence, "The question as it was asked follows, unchanged."
D3. `hk-verification\SPEC.md`, each old text quoted in a note beside its new text:
- line 3, a "Changed ... 06:57 PST" sentence;
- line 25, 2.8. Head old: "Four further checks the author showed on 5 December, not adopted." Head new: "Four further checks the author showed on 5 December: for our own Lean only, run after the documents being written are finished and uploaded." Old last two sentences: "They are ... both with the author. Until he answers, the page lists them as not adopted, says what each would add, and claims nothing that only they would check." New: "... both answered by the author: The author (msg_1437, ...): "..."", then the decided sentence, then "Until they have run, the page says what each adds and claims nothing that only they would check.";
- line 49, the table row: msg_1437 added to the sources; the test "the page says "not adopted" for each until the author answers" becomes "the page says, for each, that it applies to our own Lean only and runs after the documents being written are finished and uploaded; until it has run, nothing that only it would check is claimed";
- line 87, list (b): "ANSWERED by the author's msg_1437 ...; 2.8 carries his words and what is decided from them. No longer with the author.";
- line 138, For the author: "One already with you bears on this page ...: **B12** ...". The four checks "are answered by your msg_1437: our own Lean only, run after the documents being written are finished and uploaded (2.8, with your words)."
D4. 04: no entry on the four checks (searched); its home is `lib-requirements` Q1.

### FOR_CHRIS, the lead lines

E1. Line 5. Old: "... nothing is required of you; four questions wait, each with its default; my corrections ...". New: "... nothing is required of you; of the four questions that waited there, your answers of 6 December settle questions 2, 3 and 4, and a fifth on the NICER repository's own text (12.0, each with your words); my corrections ...".
E2. 12.0's first line (556). Old: "Four questions are waiting. Each has a default, and the work goes on under the default until you answer." New: "Four questions were waiting here, each with a default. Your answers of 6 December (msg_1434 to msg_1437) settle questions 2, 3 and 4 and a fifth, asked in my message (the NICER repository's own text); each is marked below with your words (SERIES-ALIGN-19, 06:55 PST)." Item 1 (the weak mechanism) is left as it was.


## 2. Each item's state

| Item | State | Where |
|---|---|---|
| C19-1 | **Done.** Change 5 was already in the candidate (LIB-EDITION, 4 December; confirmed). Marked DECIDED; the note added beside the sentence; moved off the open lists | A1 to A8 |
| C19-2 | **Done.** It was on no open list; entered as answered in 12.0 and at its place in Part 8 | B1, B2 |
| C19-3 | **Done.** Moved off with his words, pointing to ENGINE-FIRST-PASS-1.md (it exists; stopped at step 1 at 06:43, resumed) | C1 to C3 |
| C19-4 | **Done.** Entered in both SPECs with his words; moved off 12.0 | D1 to D3 |


## 3. For the project manager (listed, not changed)

1. **Waiting question 1 (the weak mechanism)** has an answer on file, msg_1438: "2. sure. it can be set aside". It is not in this queue, so 12.0 item 1 is unmarked. The new lead lines do not say it still waits.
2. **His question "How many tokens does it take each time?"** has no measured answer yet. HANDOFF 06:37 gives about 620 tokens per checked row (GOLD-A). ENGINE-FIRST-PASS-1 section 4 estimates 1,500 to 2,500. The two differ, so neither number was entered. He should get the measured figure when the resumed run returns.
3. **Out of date by A1 and A2** (not changed, outside this pass's files): `MANIFEST.json` (the sha256 and bytes of the A3 candidate) and CHANGES 1.5's line check. Also, `program\build_edition1.py` checks that the holder equals the principles draft's text byte for byte. Rerun, it would meet the note.
4. **Central result 11** ("... one condition keeps both the centre of energy and the moment about every point") is in the principles candidate. It is not part of change 5 and was not touched. 04 C1 still lists it. Its class beside it would need its own word.
5. **Not in this queue and left as they are:** FOR_THE_AUTHOR still says "Your word for changes 1 to 4 is on file", although AXIOMS-B2 found that msg_1236 decides change 4 alone. 04 B2 does not mention change 4's mark. `hk-verification` line 139's search note ("none adopts the four checks") is a dated search and was left as it was.
6. **C19-4, what the page states:** nothing in the R table of `lib-requirements` was added. Whether the four become rows of the requirements, run after the upload, is a writer's step.
7. **Line 665 of FOR_CHRIS** ("change 5 is question 3 above", 12.2, dated 00:07) still reads right: question 3 is now marked answered.


## 4. The checks

`check_align19.py` (run `python -I -B -X utf8 check_align19.py` in `SERIES-ALIGN-19_work\`; output in `check_align19_output.txt`): ALL PASS, 47 checks.
1. Each of his quoted sentences stands word for word in its archive file (msg_1434 to msg_1436, msg_1437, msg_1192).
2. The words this pass took out are listed: FOR_CHRIS (E1, E2, as above), `lib-requirements` (D2) and `hk-verification` (D3); the other four files only gained text.
3. Each "The author (msg_n ...)" quotation in the added text is in the archive.
4. Each old text of the two SPECs is once in the backup, is gone from the file outside the notes, and is quoted in a note of this pass.
5. None of the brief's listed words is in the text this pass added, in any of the seven files.
6. A3: undoing the note and the header passage gives the backup byte for byte (line ends alike). Item 4 is line 52 of `PRINCIPLES_DRAFT_v0.6.md`. CHANGES A-4 carries both texts exactly.
7. `check_words.py`: each file has the same set of hits as its backup, line numbers left out. In our own sentences: A3 8 → 8, CHANGES 22 → 22, FOR_THE_AUTHOR 0 → 0, FOR_CHRIS 26 → 26, 04 0 → 0, `lib-requirements` 0 → 0, `hk-verification` 0 → 0; the reading copy 26 → 26. **No new hit.**

Files in `TR\reviews\SERIES-ALIGN-19_work\`: `check_align19.py`, `check_align19_output.txt`, `verify_item4.py`, `cw\` (the word check's outputs, before and after), `FOR_CHRIS_WHEN_HE_RETURNS.before_align19.html`, `html_kicker.txt`. Backups: `ED\A3_AND_P0_v0.7_candidate.before_align19.md`, `ED\CHANGES.before_align19.md`, `ED\FOR_THE_AUTHOR.before_align19.md`, `GR\FOR_CHRIS_WHEN_HE_RETURNS.before_align19.md`, `TR\plan\04_QUESTIONS_FOR_CHRIS.before_align19.md`, `TR\docs\lib-requirements\SPEC.before_align19.md`, `TR\docs\hk-verification\SPEC.before_align19.md`.
