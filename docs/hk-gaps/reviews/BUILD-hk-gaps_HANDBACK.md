# BUILD-hk-gaps · hand-back (build wave 8; Part 0, item 3; its data in Part X)

**State:** DONE (first pass), Sunday 6 December 2026, started 14:45 PST, final build and checks 15:13 PST (rerun once: another page had been built meanwhile, which changes a link), written 15:12 PST (by `date`). Read: `BUILD_WAVE_1_MESSAGE.md` and `BUILD_COMMON_v2.md` whole; `THEORY_COMMON.md` whole; `THEORY_STEP_BRIEFS.md` T7, T-GAP, the hint loop and both standing additions; the standing additions of `SERIES_WAVE_1_MESSAGES.md`; the article template; `GR\specs\BUILD-DOC11_MESSAGE.md`; the SPEC whole; the heads and structure of the register, the three property lists, `CENTRAL_INSIGHTS_v0.5.md` (its list at a glance), the Collapse's list (head and question sections) and `plan\04_QUESTIONS_FOR_CHRIS.md` (heads); `register.json` (Part 0 and Part X entries); `plan\PROOFS.json` (rows tied to this id). Physics rules 7 to 14 as handed at the start. **Not read whole:** `PROOF_GATE.md` and `GR_PROMPT.md` (the page states no physics and writes no proof; its rows on clocks, rulers and the causal boundary are cited from their holders and the page states none of them). The page `docs\hk-gaps\hk-gaps.html` is made by `tools\build.py` from `parts\body.html`, `parts\style.css` and the files; no row, holder, state or closure is typed. No sub-agent; nothing outside `docs\hk-gaps\` changed (SPEC, register, property lists and the Collapse's list untouched); no `lake`; no push; no proof of any kind written (msg_1449). **NEXT:** rerun `tools\build.py` after the wave-8 pass (the page reads whatever the files hold then; d1: "Write this after you finish all the docs"); the wave pass merges the two JSON files (both empty, below).

Paths are under `TR\docs\hk-gaps\` unless they start with a drive letter or `TR\`.

## The sources, by version and date (as the final build read them)

The wave-7 pass ran beside this build and rewrote every source while it ran; the final build (15:07) reads all of them at their wave-7 versions:

| Source | File | Written (read from the file) |
|---|---|---|
| the open-proofs register | `TR\plan\OPEN_PROOFS_REGISTER.json` | WAVE-PASS-7, Sun Dec 6 14:56:24 PST 2026 (827 rows: OPEN 655, ALREADY 106, REDUNDANT 29, SPECIFIC 23, NOT NEEDED 14; 24 groups; 58 columns after an insight) |
| the three property lists | `TR\library\LEDGER_COLLAPSE.json`, `LEDGER_GRANULARITY.json`, `LEDGER_GEOMETRY.json` | WAVE-PASS-7, 14:58 PST (65 + 50 + 67 = 182 rows) |
| the central insights | `TR\library\CENTRAL_INSIGHTS_v0.6.md` | WAVE-PASS-7, 15:01 PST (64 insights at a glance) |
| the Collapse's list | `TR\library\COLLAPSE_LIST_FOR_THE_AUTHOR.md` | WAVE-PASS-7, 15:03 PST (20 questions; renumbered against wave 6) |
| the author's list | `TR\plan\04_QUESTIONS_FOR_CHRIS.md` | as it stands (31 items) |
| the catalog's totals | `TR\catalog\COUNTS.json` | 04:36 PST (file time): 2139 gaps, totals only |

The page's 7.1 prints each with its SHA-256 (first 16 digits).

## The title, and why it is that strong

H1 "Gaps" (the register's short title, as the model pages do). Working title: *Gaps: Every Statement Still Open on the Open-Proofs Register, Every Property of the Geometry, Granularity and the Collapse Not Yet Understood, and Every Question and Alarm With the Author, Each With the Documents That Wait on It, Its State Read From the File and Row Named, and the Place That Answers It Where One Is on File; Made by a Program From the Files, Never by Hand.* Each clause is carried by the program and its check: every register row, every property and every question stands once (check (g)); each state names its file and row (data file, check (i)); the closure is the register's named theorem or row, its Lean names and its insights. It is **narrower than the SPEC's F.1** ("Every Gap, Alarm, Statement Not Yet Understood and Open Question on File") because this pass reads the register, the three lists, the insights, the Collapse's list and the author's list, not every source of SPEC T.3 (the catalog's rows, every SPEC's lists (b) and (d), the November lists, the hand-kept alarms, `PROOFS.json`, `verdicts.jsonl`); the page's 7.2 names each with why. The F.1 title is owed when the full program (a1) reads them. Not physics: nothing is weakened.

## Each claim with its carriers

| Claim (page) | Carrier | Check |
|---|---|---|
| Claim box: 827 register rows, 655 open; 109 of 182 properties are gaps today (NOT YET UNDERSTOOD 88, JUST IS candidate 16, HINT 5); 20 questions of the Collapse's list; 31 items of the author's list | the files of 7.1, read by `tools\build.py` | check (g): each row once; numbers filled by the program |
| "No row is typed, none is dropped" | `tools\build.py` (an assert that every register row stands once); `parts\body.html` holds no row | check (g), (h) |
| "A source not read yet is named, with why" | page 7.2 | read |
| 2.1 to 2.8 | SPEC F.4 and T.2 (R16 to R19, R3, R5; T-GAP; THEORY_COMMON 2a; registry 2.1; the author's words, 7 quotations) | `tools\check_quotes.py`: 7 of 7 found in his archive or DECISIONS.md |
| Section 4: the proof register ties no Lean row to this id | `TR\plan\PROOFS.json` (built 04:18): 0 rows name `hk-gaps` | read by script |
| The block on established physics: two premises of method | SPEC, "Exactly where this goes against established physics" | read |
| Part X: X.1 groups (24), X.2 open rows by group (655), X.3 rows not gaps today (172), X.4 properties (182), X.5 questions (20), X.6 the author's list (31), X.7 insights at a glance (64) | the files | check (g) |

## Where the page says less than a carrier, or differs from the SPEC (rule 9, in so many words)

Nothing of physics is weakened. Differences of form, each with its reason:
1. **The title and the sources** are narrower than SPEC F.1 and T.3 (above). Reason: a1 is built in part; the caller's brief named the register, the lists, the insights and the Collapse's list as today's source.
2. **ALREADY rows** show the register's own word, "ALREADY ON FILE", not the SPEC's "CLOSED ON FILE" (which needs the hunt's hypothesis-by-hypothesis check): the same strength as the carrier.
3. **Two states on one row.** R001 (D1-REST): head state SET ASIDE (its `state` and `note` fields) while its column `after_overlap` reads "ADDED WORK: d1 is back in scope for the overlap's part (msg_1446 (2))". Both are shown; the head state follows SPEC 2.5's order. Four rows carry SETTLED in `after_overlap` (R012 OV-QUANTITY, R013 PROD-OV, R107 PAIRING, R287 DO11) beside verdict OPEN: both shown, with a pill "ALSO MARKED SETTLED".
4. **Holders' text, two changes by program only:** each message number becomes "his message of <date>" (the date from the archive file's name; WORDS.md: never a message number on a page; 59 distinct numbers, all dated after the range names `msg_1228_1229` were read); each local path becomes a short label (TR, GR, LEAN, PROJECTS, HOME). Markdown bold marks (`**`) are dropped in rendering. Nothing else in a holder's text changes.
5. **X.2's group summaries** cut the register's missing-step sentence at 160 characters with "…"; the whole sentence stands in X.1 beside it.
6. **d1** ("Write this after you finish all the docs"): built now, in the last wave, on the project manager's order; the page's state line says so, and the program reruns after the last pass.

## The owed items (`OPEN_PROOFS.json`: 0 rows)

The page waits on no Lean statement and no derivation; both JSON lists are empty, each with a note saying why. Its own open items (page Section 5): **a1** the full program reading SPEC T.3's S-a to S-f (software: proposed `TR\tools\make_gaps.py`; for Codex per the SPEC); **a2** in part (same bytes and every row once are checked; a test row for each flag is not written); **a3** the catalog rebuilt before a1's first run (the project manager: it writes outside this folder); **a8** the plan's line for this id (the project manager). a4 to a7 are done in this pass (a7: K1's ties have left the id).

## Every premise the page uses, labelled (BUILD_WAVE_1 "open-proofs list"; the author: no premise leaves out the Granularity and the Collapse)

| Premise | Label | Could Granularity or the Collapse carry it? |
|---|---|---|
| Each file is what its own state lines and entries say | EXPLANATION (not DERIVABLE / JUST IS / OBSERVATION / IMPORT: not physics) | Neither: about files |
| A register row's holder is the document of the first member the register lists | EXPLANATION (a reading of the register's "how to read": "keep the strongest wording (the lead row's)"; that the lead row is listed first is not stated there) | Neither |
| A message number names the archive file whose name begins with it; that name carries its date | EXPLANATION | Neither |
| Rows naming the same row, property or question id are one gap seen twice | EXPLANATION (SPEC T.3's join) | Neither |

Physics premises: none. Law list: none. Unreviewed laws and imports the page rests on: none.

## The audit of this page's own Lean (BUILD_COMMON_v2 item 1)

The page holds no Lean statement: ON CHAIN 0, STEP 0, DUPLICATE 0, SPECIFIC 0, UNUSED 0. SPEC K1's 61 file-level ties: `plan\PROOFS.json` (built 04:18 PST) ties 0 rows to `hk-gaps` today; the ties have left the id.

## Candidate insights (BUILD_COMMON_v2 item 2; 4)

Each from the program's joins by id (`data\gap_register.jsonl`, rows GRP- and CQ-), numbering of the Collapse's list as written at 15:03.
1. **Seven questions of the Collapse's list each reach two or more groups of the register**, so one answer (a registry entry, or a derivation found) bears on several groups at once: Q1 ChanceMerge → ODDS-FORM, BETWEEN; Q3 ROLLS-OCCUR → OUTCOME, W; Q4 which reading a collapse keeps → OUTCOME, FORMS, SOURCES; Q5 NONNEG-BIND → ADMISSION, STORES; Q8 how a collapse groups its outcome → ADMISSION, OUTCOME; Q10 the registration floor ε → STEP, W; Q14 Carriage → OFFSET-ACC, BETWEEN, MOMENT, W. Status: DERIVED by reading the ids (the program's join); its use (the order of the author's list by reach) is a candidate. Rows: every open row of those groups (X.1 lists them).
2. **The OVERLAP group's sentence may be older than four of the register's own marks.** The group says the overlap "has no definition in mathematics"; RETRIAGE-OVERLAP's column marks R012 OV-QUANTITY SETTLED ("OV-0 and OV-1 (DERIVE-OVERLAP sections 4, 5): the pairing's data on M3,1, on each internal space and across spaces"), and R013, R107, R287 SETTLED too. If DERIVE-OVERLAP stands checked, the group's sentence is weaker than its rows (rule 9) and the group narrows to the overlap's energy and how overlaps combine. Status: candidate (a consistency finding for the wave pass; the page shows both texts). Rows: R012, R013, R107, R287 and the OVERLAP group.
3. **Every row that calls the rulers open is one derivation task by f · dr**: the eight rows of group RULERS (R091, R092, R093, R480, R510, R518, R593, R670), R095 (group READING) and property Y20. Status: HINT (the author, 3 December 2026: "We already showed this, it's just f dot dr.") with DERIVED carriers named in THEORY_COMMON 2a (Document 6, 3.3; `bridge_between_two_places`; central insights 1 and 31). Rows: those ten.
4. **Nine groups that need an insight reach no question of the Collapse's list**: OVERLAP, RULERS, READING, H1, BOUNDARY, TRIP-PHASE, WHOLE, FORWARD, GRAVITY-ENTRY (no question names their rows or the properties that name them). The Collapse's audit (msg_1447) alone does not reach them; each needs a derivation from the Geometry or Granularity, or an observation. Status: DERIVED by reading the joins; candidate as a plan. Rows: the open rows of those groups.

## Object properties (BUILD_COMMON_v2 item 3)

`OBJECT_PROPERTIES.json`: 0 rows. The page needs no property of any object; X.4 shows all 182 rows of the three lists at their strength, gaps first.

## Rebuilds (BUILD_COMMON_v2 item 4)

No earlier page of this id on the relativity site or in the index. The earlier forms (the gap lists of 9 and 10 November, `GR\project\GAPS.md` of 3 December, the `wf` register of 2 December) are history: not read row by row; their status words are never a state. Nothing published changes.

## Findings for the controlling session

- **F1** (candidate insight 2) the OVERLAP group's sentence against the SETTLED marks of R012, R013, R107, R287.
- **F2** R001's `state` still says set aside while `after_overlap` says d1 is back in scope for the overlap's part (msg_1446).
- **F3** SPEC K2: A9 (DECIDED ON FILE) and B3 (ANSWERED) are now marked; **A11** still carries no mark, so the page shows it OPEN, WITH THE AUTHOR (the SPEC records it decided by the proof gate, wave file 21:12). B4 and B12 are open with their defaults applied.
- **F4** Words in the holders' own text (shown as written; for the holders' next round, not this page's): the project's word check finds 162 (rule 107, mostly "the Born rule"/"square rule"; ledger 47; count 8); "Codex" 62 and "builder" 24 (WORDS.md: never on a page); the number test finds CHOICE 121 ("the three objects", "one place") and VALUE 71.
- **F5** "orthogonal" stands in six holders' texts, each about functions or vectors (`sine_orthogonality`, `profiles_orthogonal`, an orthogonal projection, orthogonal harmonics over the circle); none says anything of the internal spaces. The page's own sentences never use the word.
- **F6** Flags, each read: 13. Workings of the Collapse: R062, R065, R072, each citing registry 2.1 as out of scope (none asks for the workings; R065 names a JUST IS candidate "if the identification is how the Collapse works"). The rulers: the ten rows of candidate insight 3 (R091 to R093 among them). L as a place: 0. The first paper: 0.
- **F7** The page is 2.2 MB (X.2 about 1.5 MB). Part X's pages are still to be decided (`register.json`; the author: "The exact pages are TBD."); the program can write X.2 as one page per group if that is chosen.
- **F8** The sources moved during the build (the wave-7 pass wrote the register 14:56, the lists 14:58, the insights 15:01, the Collapse's list 15:03 with renumbered questions); the final build reads all of them at wave 7. Run `tools\build.py` then `tools\check.py` back to back after each pass: check (h) fails, correctly, when a source changes between the two.

## The checks (outputs in `reviews\BUILD-hk-gaps_work\`)

- `tools\check.py` (adapted from the model pages): **PROBLEMS 0**. Ids 1245 unique; 499 in-page links resolve; the required ids exist; no message number, local path or user name in the page or the data file; own-sentence word hits 0; own-sentence number test APPROX 0, CHOICE 0, VALUE 0 (NUMERAL 1847: row ids, row numbers, dates and section numbers; read by sample, not one by one); every register row, property, question, author's item and insight stands once; two runs give the same bytes as on disk; 1084 data rows, each state with its file and row.
- `tools\check_quotes.py`: the author's quotations 7 of 7 found word for word.
- `GR\project\tools\check_words.py`: on the page, 162 hits, all inside the holders' words (the run on `own_only.html`, made by `tools\split_for_checks.py` with the holders' words blanked: 0 in our own sentences); `check_numbers.py`: on the page CHOICE 121, VALUE 71, all inside the holders' words (own: 0); `check_local_links.py`: 5773 local links, 0 problems.
- Rendered with headless Edge (`tools\render.py`), 13 blocks in light and dark (26 shots), and looked at: the top (light), Pictures 1 (dark), 2 (light and dark; an arrow that crossed the alarm box was moved), 3 (dark), X.1 (light), the first group of X.2 (dark), the first property list (light), X.6 (dark). Readable in both.

## For Codex (THEORY_COMMON 8; not done here)

a1 (the full program of SPEC T.3, reading S-a to S-f, writing `catalog\gap_register.jsonl`) and a2's test rows for each flag: software, from `tools\build.py` as the start.

## For the author

The Gaps page is built as a first pass. A program makes it from the files; nothing in it is typed by hand. Today it shows 827 rows of the open-proofs list (655 still open: 266 wait on a missing step of physics or mathematics, 389 are tasks such as freezing proofs already proved in scratch), 109 of the 182 properties of the Geometry, Granularity and the Collapse that are not yet understood or waiting for your word, the Collapse's 20 questions, and the 31 items of your list, each with the documents that wait on it and where the answer would come from. It asks you nothing; it runs again when the last documents are built.

## Tokens

About 260,000 (an estimate from the length of this run; no meter is available): reading the briefs and the SPEC about 60,000, the sources' structure about 50,000, writing the program and the prose about 70,000, checks and renders (with eight screenshots looked at) about 80,000.

## Files

`hk-gaps.html` (2,220,352 bytes); `data\gap_register.jsonl` (1084 rows); `OPEN_PROOFS.json` and `OBJECT_PROPERTIES.json` (empty, with notes); `parts\body.html`, `parts\style.css`; `tools\build.py`, `check.py`, `check_quotes.py`, `split_for_checks.py`, `render.py`; `reviews\BUILD-hk-gaps_work\` (CHECKS_*.txt, own_only.html, held_only.html, renders\).
