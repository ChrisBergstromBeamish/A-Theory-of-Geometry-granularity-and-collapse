# SPEC · `hk-setup` · How this project is set up

**State:** DONE, Sunday 6 December 2026, written 00:06 to 00:13 PST (by `date`; reading from 23:58 on 5 December). THEORY_COMMON read; GR_PROMPT.md read (this page states no physics; read for the sister page `hk-testing`). Template T0, with its PORT part (the older forms: the published page "How This Project Is Organised" of 3 December, written for the relativity documents; this id's `DRAFT.md` of 4 December, written before any specification). A housekeeping page: it states no physics and proves nothing (N = S = W = T = 0). Lists: (a) 7; (b) 0 (B5 and B12 are already with the author: cited, not asked again, their defaults applied); (c) 0; (d) 3. Four findings for the controlling session. No new question for the author. No other file changed; nothing built; no `lake`. Checks: see the last line.

**Sources** (large files by headings and the parts named): the wave file (COMMON; 21:12, 21:21, 21:24; the form of 21:38); THEORY_COMMON and its read-first list; T0; this id in `plan\DOCUMENTS.json`, `02_MAP.md`, `LISTS.md`, `BUILD_ORDER.md`; `04_QUESTIONS_FOR_CHRIS.md` (B5, B12); `QVET_1.md` (HS-1); `reviews\PLAN-TOOLS-FIX.md`; `register.json` (Parts 0 and XI); `tools\make_index.py`; `THEORY_STEP_BRIEFS.md`; `CODEX_CLAUDE_DIVISION.md`; the heads and lists of the four `lib-*` specifications on file; the published page (`GR-Dec 3\How_This_Project_Is_Organised.html`, byte-identical to the site's copy); `HANDOFF.md`'s table "The parts, in his metaphor"; this id's `DRAFT.md`; the author's msg_1029, msg_1109, msg_1110, msg_1132, msg_1159, msg_1326, msg_1327, msg_1329, msg_1389, msg_1427, msg_1428 at their files; the catalog.

---

## Part F · functional (not load bearing)

**F.1 Working title** (the strongest statement its carriers hold): *How This Project Is Set Up: the Index Is the Readme, Each Document Is a Function That Calls the Library, and the Plan Reads Each Document's State From Its Files.* Each clause has its carrier: the published table ("The main page | The readme"; "A document | A function"), the library entries of Part XI, and `reviews\PLAN-TOOLS-FIX.md` ("the plan programs read every status from the files"). The title says nothing of physics.

**F.2 What the page builds.** (1) For a reader of any document of the theory, the map of how the work is arranged, in the author's software metaphor. The author (4 December 2026): "1. How this project is setup - explain the software development metaphor, and how it's used." (2) The steps every document passes, each with the file or program that carries it, so that a reader can find, for any document, its specification, its derivation and the check of it, its Lean and its review. (3) The pointers: to the library (Part XI), to "How to test" (`hk-testing`) for how each step is checked, and to "Gaps" and "Verification", which are written last.

**F.3 Header.** *Requires:* `register.json` with `tools\make_index.py`; the step table of `specs\THEORY_STEP_BRIEFS.md`; the article template; `project\WORDS.md` (the labels and the status words); the library entries' specifications; `reviews\PLAN-TOOLS-FIX.md` and the programs it names. *Already proved (called):* none. *Proves here:* none. *Exports:* the names of the metaphor's parts and of the steps, which every page of Part 0 and Part XI uses; `hk-testing` calls 2.3 (the steps) and 2.6 (the lists).

**F.4 The points** (prose; T.2 carries each).
- **2.1 The metaphor.** The theory is written the way a software project is written: the main logic up front, the details one level down, behind names. The published page's own paragraph and its table of six parts are carried word for word (PORT). For the whole theory: the index is the readme; a document is a function (one claim, one simple argument, calling proofs by name); the library of Part XI is what every document includes and calls (the axioms are the include file; the functions are results proved once and given a name); a Lean proof is compiled code; words are comments; mathematics is the code. The author (1 December 2026): "We write functions and call functions." And (3 December 2026): "We can link from the main index page to a reference page that explains this idea and how the abstraction is done."
- **2.2 The index is made by a program from one register.** Every document has an id, a short name that never changes; its number is only its place in the reading order, and moves when the author regroups the parts. File names, links and briefs use the id. Part I's documents keep the numbers of the series in which they were first published ("Document 6"); those are not index numbers.
- **2.3 The steps of every document, in order.** The specification (functional and technical, with the four lists); the derivation, general case first; its independent check; the statement frozen, with the fingerprint of its text; the Lean (coding); compiling (the build, the replay in Lean's kernel, the axioms printed); the independent review of the Lean; a physics derivation beside each Lean proof; the page in the article template; its independent review; one round of editing; deploy (the index's link, the library's rows, the release). The author (2 December 2026): "Coding: Writing the lean code" and "Compiling: Verifying the lean code with out tool." A document that exists in an older form starts at the specification, which says what carries over, what is rebuilt and what is retired. Before any gap is reported or any question is written, the catalog and the author's archive are searched. Who does each step, and how each is checked: `hk-testing`.
- **2.4 Three supports behind every document,** each linked from it. The author (4 December 2026): "If needed, we can create a list of secondary docs. We'll have - secondary docs - lean proofs - physics derivations". A physics derivation is one short proof in physics beside each Lean proof, and carries nothing (`lib-requirements` R24). The author (3 December 2026): "Each lean proof should have a corresponding derivation (physics proof). The physics proof will be bare bones (just the physics proof). Also, we'll make a note that the physics proof is NOT load bearing."
- **2.5 The library, Part XI.** The author (4 December 2026): "Let's also have a section at the end called "Library Functions and Reference". We'll use the web development metaphor, and put the relevant docs here." One entry each: the axioms (`lib-axioms`), the functions (`lib-functions`), the anchors (`lib-anchors`), the requirements of the proofs (`lib-requirements`), the Lean proofs (`lib-lean`), the physics proofs (`lib-physics-proofs`), the prompts (`lib-prompts`). A changed entry is a new version beside the old one, never an edit in place, so a document always cites the text it was checked against.
- **2.6 The four lists, and the loop.** Every specification keeps (a) what can be done now, (b) what cannot be done without a hint, with one full question for the author, (c) the Lean proofs to write, in order, and (d) what the author has set aside, with his words. The questions of (b) go into one numbered list for him; his answers are kept word for word and enter the next derivation as hints, which say where to look while the mathematics carries the result. The author (1 December 2026): "while (a or B not equal to zero) {".
- **2.7 Every state of the plan is read from the files.** Programs write each document's step (the furthest step whose files are present), its build status (READY; BLOCKED, with every blocker and the line it was read from; NOT READ, with why) and its four lists. Nothing is kept by hand; a cycle of requirements is reported, never broken; what a program cannot read, it lists, and it guesses nothing.
- **2.8 How to read a document, and how to check a claim yourself.** The claim twice (in words, not load bearing; in mathematics, load bearing); the header (requires, already proved, proves here, exports); the seven sections; the labels of premises; the status words; the block on established physics, written as a bridge and then an extension; a particular case only as a marked instance of a general result. The published page's four steps "How to check a claim yourself" close the page, widened from the main page to any document.

**F.5 Pictures** (no claim; light and dark). P1 the metaphor: the index (readme) calling documents (functions), which call the library (include file, functions) and the Lean (compiled code). P2 the steps as one line, each with the file it leaves under the document's folder. P3 how a state is read: the files on the left, the four programs, the plan's views on the right.

**F.6 Form.** The reference form, as the published page (B12's default, applied): no claim box of physics. Kept from the template: the header line, the author's words word for word with their dates, and a closing line saying what the page does not cover (`hk-testing`, `hk-gaps`, `hk-verification`).

## Part T · technical (it carries this page's statements; none is physics)

**T.1 Labels.** Every statement of the page describes a file or a program of the project: label EXPLANATION (nothing of the theory rests on it). The author's words: HINT, quoted word for word with their dates. No body, place or clock appears; G8: N = 0, S = 0, W = 0, T = 0.

**T.2 Each point, its carrier and its test** (the test case: how to tell that it worked).

| Point | Carrier | Test |
|---|---|---|
| 2.1 | the published page (its paragraph "The idea" and its table); msg_1029, msg_1132 | `tools\check_author_quotes.py`: every quotation found in the archive |
| 2.2 | `register.json`; `tools\make_index.py`, whose docstring reads: "A document is known by its id (a slug that never changes); its number is only where it stands in the list, and is given by this program." | `make_index.py --check` exits 0 ("README.md matches the register") |
| 2.3 | the step table P0 to P11 and templates T0 to T9, T-GAP of `specs\THEORY_STEP_BRIEFS.md`; `tools\plan_status.py` (`STAGES`); msg_1109 | the page's table is made by program from the step table: the same rows, in the same order |
| 2.4 | msg_1329, msg_1159; `register.json`'s opening ("each of those links to its Lean proofs and its physics proofs") | each built page's `check.py` finds the three links |
| 2.5 | `register.json` Part XI; msg_1327; `docs\lib-axioms\SPEC.md`, `docs\lib-functions\SPEC.md`, `docs\lib-anchors\SPEC.md`, `docs\lib-requirements\SPEC.md` (R1 to R25, each once with its source); THEORY_COMMON section 2, last line | one line per library id of the register, each linking its page, or saying "to be written" |
| 2.6 | msg_1029; T0's four lists; `plan\LISTS.md` (by `tools\make_lists.py`); `plan\04_QUESTIONS_FOR_CHRIS.md`; `tools\catalog_search.py` | cited |
| 2.7 | `reviews\PLAN-TOOLS-FIX.md` sections 1 and 2 (`make_proofs.py`, `make_catalog.py`, `make_status.py`, `make_lists.py`, `plan_status.py`); `plan\BUILD_ORDER.md` "How it is made" | the four programs, run again on unchanged files, write the same plan files |
| 2.8 | the published page's "How the details are abstracted" and "How to check a claim yourself"; the article template; `WORDS.md` "Labels for premises"; `PHYSICS_FRAMING.md` | quotations word for word |

**T.3 What the page names.** Each step and each program by what it does, with a link where the file is public. On the page, never: a message number, a version number, a local path, a private detail, the words `WORDS.md` keeps off a page ("builder", "reviewer", "agent", "Codex"); who does each step is `hk-testing`'s subject.

**T.4 Lean and function cards:** none.

## The four lists

**(a) Solvable now (7).**
- a1 The page in the reference form, from the published page (carried word for word where it still holds) and points 2.1 to 2.8; the DRAFT is its starting text (PORT). Codex writes it (CODEX_CLAUDE_DIVISION section 2: "how the project is set up"); Claude writes the title and checks every quotation and the whole page.
- a2 The table of steps (2.3), made by program from the step table of `THEORY_STEP_BRIEFS.md`, so that the page changes when the table changes (Codex: software).
- a3 The library lines (2.5), made from `register.json` Part XI, each linking its entry's page when one exists (Codex).
- a4 The paragraph on states (2.7), from PLAN-TOOLS-FIX and BUILD_ORDER's "How it is made"; Claude checks that it says no more than the programs do.
- a5 Pictures P1 to P3 (Codex writes the code; Claude looks at each in light and dark).
- a6 The page's `check.py`: `check_words.py`, `check_numbers.py`, `check_local_links.py`, `check_author_quotes.py`; no local path, message number or private detail.
- a7 The register's line for this id ("*To be written.*") changes when the page is built (the controlling session, P11).

**(b) Not solvable without a hint (0).** Cited, not asked again; every point stands on every answer:
- **B5** (the specification step). Its default, "one specification file with a functional part and a technical part, your three lists inside it, and your placeholder sentence where data waits for a proof", is what every specification of the index does, and 2.3 states what is done. Should his answer differ, the practice and its sentence change together.
- **B12** (the form of the Part 0 and Part XI pages). Its default, the reference form, is applied (F.6).

**(c) Lean proofs to write (0).** None: a housekeeping page.

**(d) Set aside by his word (3).**
- d1 The first paper. The author (25 November 2026): "Ignore paper number 1. Please make a note somewhere so we stop referring to it. Paper #1 has errors." The page names no older page that rests on it.
- d2 Editing until the first pass of all the documents is done. The author (5 December 2026): "I want to focus on physics, not editing. This is a standing rule until we finish the first pass of all our docs." The page's one round of editing (P10) waits for that.
- d3 "Gaps" and "Verification" come last. The author (4 December 2026): "Write this after you finish all the docs." The page points to them as written last.

## What exists and what must change (PORT)

- **Exists.** The published page (3 December; the relativity series only; four sections: the idea, the parts, how the details are abstracted, how to check a claim yourself). `docs\hk-setup\DRAFT.md` (4 December, 11:40, before any specification; 2,414 words; its writer checked its 19 quotations against the archive).
- **Carried word for word, listed:** the published page's paragraph "The idea" with its two quotations; its table of six rows; "How the details are abstracted" (five paragraphs); "How to check a claim yourself" (four steps and the closing sentence).
- **Listed as out of date for the whole theory** (the old page stays as published; the new page words these for every document, and the list goes with the next relativity release): "The main page | The readme | The main logic. One claim for each document" (the theory's readme is the index, which lists documents; Part I's main page keeps one claim each); "The axioms document | An include file" (for the whole theory, the library of Part XI); "Look up any term you do not know in the axioms document" (Section 6 of the document, or the library); the status words, which lack DEFINITION and INPUT (the template's Part 2b).
- **From the DRAFT, carried** as a1's starting text: "The idea", "The metaphor, part by part", "How to read any document", "The three supports", "Gaps and hints", "The library", "How the index numbers its documents", "How to check a claim yourself". **Rebuilt:** its table of 13 steps, now made from P0 to P11 (it lacks the search of the catalog before any question, and who does each step); its library section, which now cites the entries' specifications; a new paragraph, 2.7. **Retired:** its "Sentences that rest on a decision" items 5 and 8 (item 5: whether each particle is an instance of one general construction is decided by the proof gate, section "Added 21:12" of the wave file; item 8 and its "For the author" question 1 are ANSWERED ON FILE, QVET_1 HS-1, msg_1159, quoted in 2.4); item 7's "to be written" for the prompts (a cleaned set is on file, `library\prompts_candidate\`; what is published is B12's).
- **The Lean against the gate:** none.

## Exactly where this goes against established physics

Nowhere: the page states no physics. It says that every document that meets established physics carries the block "Exactly where this goes against established physics", written as a bridge and then an extension (`PHYSICS_FRAMING.md`), and it points to `hk-testing` for how a reader tests one. **Premises:** the files are what their state lines say. **Law list:** none. **Unreviewed laws and imports this page rests on:** none.

## Secondary documents

S1 The published page (the relativity series), linked from the new page as its earlier form, as the register already does. S2 The cleaned step templates and standing instructions (`library\prompts_candidate\`): the developer's view of each step; what is published is B12's.

## For Codex

a1 to a6, with these parts Claude's: the title; the reading of every quotation; every sentence on the block on established physics. A writable copy; no physics stated or judged.

## For the controlling session

- **K1** The DRAFT (4 December) predates this specification; T0 comes first, so the DRAFT is a1's starting text, not a step passed. `plan\DOCUMENTS.json` reads "draft written" (by program) for this id.
- **K2** The DRAFT's question on "physics derivations" is ANSWERED ON FILE (QVET_1 HS-1): it is asked nowhere.
- **K3** The register's line changes when the page is built (a7).
- **K4** `docs\lib-requirements\SPEC.md` (on file from 6 December, 00:10) is the one holder of the requirements R1 to R25: this page names the entry in 2.5 and states none of them; `hk-testing` cites them by number.

## For the author

**No new question.** Two already with you bear on this page's form only; each is cited, not asked again: **B5** (one specification file or two; its default is what is done) and **B12** (the form of the Part 0 pages; its default is applied).
Searched: `functional (and|&) technical|technical specification|functional specification|two specifications|one specification` in `GR-Dec 3\chris_words\` and in the archive of 12 November on: msg_1109 (2 December, the metaphor and "functional and technical specification"), msg_1110 ("yes." to "Functional is the intro and the numbered points in prose. Technical is the mathematics, the function cards and the definitions."), msg_1115, msg_1131; none says one file or two. `reference form|seven.section|reference page|housekeeping`: msg_1132 (the reference page on the organisation), msg_1153, msg_1155 to 1158, msg_1326, msg_664; none says whether the Part 0 pages take the seven sections. QVET_1 HT-1: B12 "ALREADY ASKED"; QVET_1 HS-1: ANSWERED ON FILE.
Catalog: searched "one specification per document with a functional and a technical part, before coding"; nearest: MSG:1109, Q04:B5, MSG:1110. Searched "housekeeping pages take the seven-section template or a reference form"; nearest: Q04:B12, QVET1:HT-1, MSG:1143.

**Weaker or narrower than a source:** none.

*Checks (00:13 PST):* `check_words.py`: 0 in my own sentences, 1 inside the author's quoted words (d2); `check_numbers.py`: APPROX 0, CHOICE 0, VALUE 0; every quotation after "The author (" found word for word in his archive (20 of 20; the checker's two other hits are section titles of the published page); `plan_status.spec_lists` reads list (b) as declared 0, no waits. About 3,100 words.
