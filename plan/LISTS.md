# LISTS: the four lists for every document of the index

**STATE (Sunday 06 December 2026, 04:36 Pacific Standard Time, by the program's clock): made by `tools/make_lists.py` from `plan/PROOFS.json` (2026-12-06T04:18:04-08:00). Never edit by hand: change a source and run `tools/make_proofs.py`, then `tools/make_lists.py`.**

## How to read

- **(a) Solvable now**: work that needs no hint from the author. **(b) Not solvable without a hint**: work that waits on his word (a HINT on physics or a DECISION about the index or the system). **(c) Lean proofs to write.** **(d) Set aside by his word.** The form is that of `wf/views/lists.json`, widened to every document.
- Every line names its source in brackets: **[SPEC]** the document's own `docs/<id>/SPEC.md`, section "The four lists", copied word for word (where a SPEC exists its lists lead; the lines after it are what the other sources add); **[PROOFS]** counted from `plan/PROOFS.json`; **[join]** copied from `plan/DOCUMENTS.json` (the join of the six surveys; the letters in square brackets are the surveys'); **[02a]** a question of the joined list, `plan/02a_MISSING_AND_SECONDARY.md` section (c), read there in full by its number; **[holds, text match]** words of the author's that the join files under the document and that contain "set aside", "on hold", "the hold", "out of scope", "leave(s) the documents", "postpone" or "ignore": a match of text, not a reading.
- **[PROOFS] lines.** "Tied at statement level": a source ties the statement itself to the document (a page cites it, a survey or a SPEC names it, the seed register's page). "File level": a source ties only its file (the mapped TSVs, a module SURVEY_D lists, a page's stub). The mechanical work in (a) counts statement-level rows only: a review is owed where a statement is GENERAL and proved but no source names an independent review of it; a physics proof is owed where it is GENERAL and the physics-proofs page has no section for it (SURVEY_D section 6, item 2: these can start now); a gate audit is owed where it has no verdict or a first verdict only (SURVEY_D section 6, item 1: read only, can start now).
- **Settled entries.** THEORY_COMMON section 2a lists what is already settled (the odds follow the curvature; the rulers are f · dr; the value of G; the constants fixed by definition). A joined question that one of them answers is not a question: the program does not judge which; the controlling session strikes it.
- Nothing here is a physics judgment. A count is a count of rows; a name list is cut at 12 names and the rest is in PROOFS.json.
- **Where it stands** is read from the files under `docs/<id>/` by `tools/plan_status.py` (the steps of `specs/THEORY_STEP_BRIEFS.md`), never kept by hand; the build status is `plan/BUILD_ORDER.json`'s. **[SPEC, read by program]** is the SPEC's list (b) as the program reads it: its declared count and the waits it names, or why it is not read. **Question codes**: a SPEC's list (b) and `04_QUESTIONS_FOR_CHRIS.md` use the author's codes; [02a] lines use the joined numbers; [join] lines use the surveys' own codes. Each is resolved through one table, with the file and line it is read at.

## Summary

| Part | id | SPEC | proofs tied (statement / file only) | by state (statement level) | (b) questions | (c) to state | (d) [SPEC] or matches |
|---|---|---|---|---|---|---|---|
| 0 | `hk-setup` | yes | 0 / 0 | none | 2 | 0 | SPEC |
| 0 | `hk-testing` | yes | 0 / 0 | none | 3 | 0 | SPEC |
| 0 | `hk-gaps` | yes | 0 / 0 | none | 1 | 0 | SPEC |
| 0 | `hk-verification` | yes | 2 / 0 | reviewed 2 | 2 | 0 | SPEC |
| I | `gr-definition` | yes | 162 / 599 | proved 50, reviewed 112 | 2 | 0 | SPEC |
| I | `gr-field-equations` | yes | 64 / 432 | proved 13, reviewed 51 | 3 | 0 | SPEC |
| I | `gr-compared-einsteins-definition` | yes | 40 / 454 | proved 4, reviewed 36 | 1 | 0 | SPEC |
| I | `gr-compared-our-definition` | yes | 2 / 172 | proved 1, reviewed 1 | 1 | 0 | SPEC |
| I | `gr-doc5-at-once` | yes | 50 / 38 | to state 1, proved 15, reviewed 34 | 0 | 1 | SPEC |
| I | `gr-doc9-round-star` | yes | 46 / 55 | proved 4, reviewed 42 | 0 | 0 | SPEC |
| I | `gr-doc10-causal-boundary` | yes | 28 / 54 | to state 1, proved 5, reviewed 22 | 0 | 1 | SPEC |
| I | `gr-doc11-beyond` | yes | 35 / 41 | proved 3, reviewed 32 | 0 | 0 | SPEC |
| I | `gr-doc12-real-systems` | yes | 38 / 100 | proved 18, reviewed 20 | 0 | 0 | SPEC |
| I | `gr-benchmark` | yes | 2 / 121 | proved 1, reviewed 1 | 2 | 0 | SPEC |
| II | `wf-curvature` | yes | 15 / 195 | to state 3, proved 2, reviewed 10 | 2 | 3 | SPEC |
| II | `wf-born-rule` | yes | 55 / 141 | to state 6, frozen 1, proved 46, reviewed 1, set aside 1 | 4 | 6 | SPEC |
| II | `force-gravity-overlap` | yes | 40 / 111 | to state 6, proved 27, reviewed 7 | 2 | 6 | SPEC |
| II | `force-electrostatic-overlap` | yes | 24 / 0 | to state 13, proved 11 | 1 | 13 | SPEC |
| II | `geometry-where-when-what` | yes | 13 / 110 | to state 3, proved 7, reviewed 3 | 3 | 3 | SPEC |
| II | `force-weak-overlap` | yes | 22 / 0 | to state 8, proved 12, reviewed 2 | 2 | 8 | SPEC |
| II | `force-strong-overlap` | yes | 25 / 0 | to state 10, proved 10, reviewed 5 | 2 | 10 | SPEC |
| II | `force-carrying-excitation` | yes | 26 / 0 | to state 4, proved 11, reviewed 11 | 0 | 4 | SPEC |
| III | `attr-standing-waves` | yes | 46 / 145 | to state 7, frozen 4, proved 30, reviewed 5 | 1 | 7 | SPEC |
| III | `particle-standing-waves` | yes | 26 / 34 | to state 2, proved 24 | 2 | 2 | SPEC |
| III | `quark-attributes` | yes | 19 / 0 | to state 1, frozen 1, proved 10, reviewed 7 | 3 | 1 | SPEC |
| III | `space-charge` | yes | 161 / 487 | to state 20, proved 59, reviewed 82 | 1 | 20 | SPEC |
| III | `unit-electric-charge` | yes | 29 / 0 | to state 7, frozen 2, proved 13, reviewed 7 | 0 | 7 | SPEC |
| III | `space-spin` | yes | 71 / 339 | to state 11, frozen 5, proved 54, reviewed 1 | 2 | 11 | SPEC |
| III | `space-colour` | yes | 84 / 359 | to state 7, frozen 4, proved 73 | 1 | 7 | SPEC |
| III | `space-flavour` | yes | 70 / 346 | to state 10, frozen 1, proved 58, reviewed 1 | 1 | 10 | SPEC |
| III | `space-inertia` | yes | 72 / 332 | to state 6, frozen 3, proved 59, reviewed 4 | 0 | 6 | SPEC |
| III | `space-gravitational-coupling` | yes | 50 / 332 | to state 8, frozen 2, proved 36, reviewed 4 | 0 | 8 | SPEC |
| III | `space-charge-coupling` | yes | 52 / 279 | to state 8, frozen 2, proved 42 | 1 | 8 | SPEC |
| III | `attr-exclusion` | yes | 24 / 0 | to state 12, frozen 2, proved 9, reviewed 1 | 0 | 12 | SPEC |
| III | `attr-handedness` | yes | 19 / 0 | to state 13, proved 6 | 0 | 13 | SPEC |
| III | `attr-magnetism` | yes | 23 / 0 | to state 10, proved 11, reviewed 2 | 0 | 10 | SPEC |
| III | `attr-mixing` | yes | 34 / 0 | to state 9, frozen 1, proved 19, reviewed 5 | 0 | 9 | SPEC |
| III | `attr-antiparticle` | yes | 11 / 0 | to state 5, proved 3, reviewed 3 | 0 | 5 | SPEC |
| III | `attr-amount-of-energy` | yes | 45 / 0 | to state 4, proved 32, reviewed 9 | 0 | 4 | SPEC |
| IV | `objects-framework` | yes | 23 / 0 | to state 2, proved 17, reviewed 4 | 2 | 2 | SPEC |
| IV | `object-geometry` | yes | 54 / 376 | to state 9, frozen 1, proved 35, reviewed 9 | 4 | 9 | SPEC |
| IV | `object-granularity` | yes | 36 / 102 | to state 7, frozen 1, proved 24, reviewed 4 | 3 | 7 | SPEC |
| IV | `object-collapse` | yes | 42 / 296 | to state 4, proved 29, reviewed 5, set aside 4 | 4 | 4 | SPEC |
| IV | `collapse-decay` | yes | 13 / 0 | to state 8, proved 4, reviewed 1 | 0 | 8 | SPEC |
| IV | `collapse-fusion` | yes | 10 / 0 | to state 5, proved 5 | 0 | 5 | SPEC |
| IV | `collapse-velocity` | yes | 21 / 0 | to state 3, proved 15, reviewed 3 | 0 | 3 | SPEC |
| IV | `collapse-minimum-step` | yes | 28 / 0 | to state 2, proved 22, reviewed 4 | 0 | 2 | SPEC |
| IV | `granularity-the-grain` | yes | 23 / 0 | to state 7, proved 13, reviewed 3 | 0 | 7 | SPEC |
| IV | `geometry-baryon-constraints` | yes | 11 / 0 | to state 3, proved 7, reviewed 1 | 0 | 3 | SPEC |
| IV | `units-distance-velocity` | yes | 97 / 0 | to state 6, proved 87, reviewed 4 | 0 | 6 | SPEC |
| V | `unify-gravity` | yes | 39 / 54 | to state 5, proved 14, reviewed 20 | 1 | 5 | SPEC |
| V | `unify-electrostatics` | yes (its lists are not in one section) | 21 / 0 | to state 12, proved 9 | 1 | 12 | 0 |
| V | `unify-strong` | yes | 23 / 0 | to state 7, proved 15, reviewed 1 | 2 | 7 | SPEC |
| V | `unify-weak` | yes (its lists are not in one section) | 15 / 0 | to state 5, proved 10 | 1 | 5 | 0 |
| VI | `build-particle-overview` | yes | 5 / 0 | to state 1, proved 3, reviewed 1 | 3 | 1 | SPEC |
| VI | `quark-up` | yes | 22 / 405 | to state 1, frozen 3, proved 13, reviewed 5 | 0 | 1 | SPEC |
| VI | `quark-down` | yes | 13 / 0 | frozen 2, proved 10, reviewed 1 | 0 | 0 | SPEC |
| VI | `quark-strange` | yes | 21 / 0 | frozen 2, proved 19 | 0 | 0 | SPEC |
| VI | `quark-charm` | yes | 18 / 0 | frozen 1, proved 15, reviewed 2 | 0 | 0 | SPEC |
| VI | `quark-bottom` | yes | 20 / 0 | frozen 2, proved 18 | 0 | 0 | SPEC |
| VI | `quark-top` | yes | 12 / 0 | proved 12 | 0 | 0 | SPEC |
| VII | `pattern-overview` | yes | 55 / 248 | to state 1, frozen 2, proved 45, reviewed 7 | 0 | 1 | SPEC |
| VII | `pattern-charge` | yes | 28 / 45 | proved 5, reviewed 23 | 0 | 0 | SPEC |
| VII | `pattern-spin` | yes | 56 / 69 | to state 2, frozen 5, proved 46, reviewed 3 | 1 | 2 | SPEC |
| VII | `pattern-colour` | yes | 53 / 46 | frozen 1, proved 47, reviewed 5 | 0 | 0 | SPEC |
| VII | `pattern-flavour` | yes | 80 / 105 | to state 3, frozen 1, proved 73, reviewed 3 | 0 | 3 | SPEC |
| VII | `pattern-inertia` | yes | 79 / 37 | to state 3, frozen 3, proved 70, reviewed 3 | 0 | 3 | SPEC |
| VII | `pattern-gravitational-coupling` | yes | 48 / 69 | frozen 4, proved 34, reviewed 10 | 0 | 0 | SPEC |
| VII | `pattern-charge-coupling` | yes | 37 / 20 | to state 2, frozen 1, proved 29, reviewed 5 | 0 | 2 | SPEC |
| VII | `particle-electron` | yes | 15 / 0 | to state 3, proved 9, reviewed 3 | 0 | 3 | SPEC |
| VII | `particle-photon` | yes | 27 / 9 | to state 3, proved 12, reviewed 12 | 0 | 3 | SPEC |
| VII | `particle-muon` | yes | 14 / 0 | to state 5, proved 8, reviewed 1 | 0 | 5 | SPEC |
| VII | `particle-tau` | yes | 14 / 0 | to state 6, proved 7, reviewed 1 | 0 | 6 | SPEC |
| VII | `particle-electron-neutrino` | yes | 21 / 0 | to state 4, proved 17 | 0 | 4 | SPEC |
| VII | `particle-muon-neutrino` | yes | 4 / 0 | to state 4 | 0 | 4 | SPEC |
| VII | `particle-tau-neutrino` | yes | 3 / 0 | to state 3 | 0 | 3 | SPEC |
| VII | `particle-gluon` | yes | 20 / 0 | to state 8, proved 10, reviewed 2 | 0 | 8 | SPEC |
| VII | `particle-w` | yes | 6 / 0 | to state 3, proved 3 | 0 | 3 | SPEC |
| VII | `particle-z` | yes | 0 / 0 | none | 0 | 0 | SPEC |
| VII | `particle-higgs` | yes | 33 / 24 | to state 2, proved 30, reviewed 1 | 0 | 2 | SPEC |
| VIII | `bsm-pattern` | yes | 28 / 0 | to state 2, proved 22, reviewed 4 | 1 | 2 | SPEC |
| VIII | `bsm-new-particles` | yes | 28 / 0 | to state 2, proved 19, reviewed 7 | 1 | 2 | SPEC |
| IX | `cosmology-list` | yes | 28 / 15 | to state 4, proved 10, reviewed 14 | 3 | 4 | SPEC |
| XI | `lib-axioms` | yes | 160 / 11 | proved 123, reviewed 37 | 3 | 0 | SPEC |
| XI | `lib-functions` | yes | 168 / 39 | to state 3, proved 43, reviewed 122 | 2 | 3 | SPEC |
| XI | `lib-anchors` | yes | 50 / 541 | proved 46, reviewed 4 | 2 | 0 | SPEC |
| XI | `lib-requirements` | yes | 4 / 0 | proved 1, reviewed 3 | 0 | 0 | SPEC |
| XI | `lib-lean` | yes | 26 / 0 | proved 22, reviewed 4 | 3 | 0 | SPEC |
| XI | `lib-physics-proofs` | yes | 254 / 0 | proved 254 | 2 | 0 | SPEC |
| XI | `lib-prompts` | yes | 0 / 0 | none | 1 | 0 | SPEC |

## Part 0 · Housekeeping, and how to read these documents

### `hk-setup` · How this project is set up

*SPEC:* `docs/hk-setup/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* draft written. Build status (`plan/BUILD_ORDER.json`): READY.

*Proofs tied to it ([PROOFS]):* 0 at statement level (none); 0 more at file level only (none). Gate, statement level: none.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (7).** - a1 The page in the reference form, from the published page (carried word for word where it still holds) and points 2.1 to 2.8; the DRAFT is its starting text (PORT). Codex writes it (CODEX_CLAUDE_DIVISION section 2: "how the project is set up"); Claude writes the title and checks every quotation and the whole page. - a2 The table of steps (2.3), made by program from the step table of `THEORY_STEP_BRIEFS.md`, so that the page changes when the table changes (Codex: software). - a3 The library lines (2.5), made from `register.json` Part XI, each linking its entry's page when one exists (Codex). - a4 The paragraph on states (2.7), from PLAN-TOOLS-FIX and BUILD_ORDER's "How it is made"; Claude checks that it says no more than the programs do. - a5 Pictures P1 to P3 (Codex writes the code; Claude looks at each in light and dark). - a6 The page's `check.py`: `check_words.py`, `check_numbers.py`, `check_local_links.py`, `check_author_quotes.py`; no local path, message number or private detail. - a7 The register's line for this id ("*To be written.*") changes when the page is built (the controlling session, P11).
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "yes". The surveys' views: A: can start (the organisation page, msg_1029/1030, the template file, FUNCTIONS' header); C: can start (the metaphor part); the paragraph on 'one pipeline' waits on C1.

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint (0).** Cited, not asked again; every point stands on every answer: - **B5** (the specification step). Its default, "one specification file with a functional part and a technical part, your three lists inside it, and your placeholder sentence where data waits for a proof", is what every specification of the index does, and 2.3 states what is done. Should his answer differ, the practice and its sentence change together. - **B12** (the form of the Part 0 and Part XI pages). Its default, the reference form, is applied (F.6).
- [SPEC, read by program] it declares 0; it waits on no question.
- [02a] Question 1 [DECISION] One pipeline, and the specification step. (C1) Blocks: `hk-setup`; the form of every T0 SPEC for Parts II to IX. [= 04 B5 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 73), by the crosswalk of plan/02_MAP.md]
- [02a] Question 3 [DECISION] The form of the housekeeping and library pages. (C6) Blocks: `hk-setup`, `hk-testing`, `hk-gaps`, `hk-verification`, every `lib-*`. [= 04 B12 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 87), by the crosswalk of plan/02_MAP.md]
- [join, 4 December; superseded by its SPEC's list (b)] one paragraph (the one pipeline) waits on C1.

**(c) Lean proofs to write**

- [SPEC] **(c) Lean proofs to write (0).** None: a housekeeping page.
- [join] Lean missing: nothing [D]
- [files] Lean on file: read by program: none found on file by program (its SPEC's gate tables and plan\PROOFS.json); the join of 4 December names: none (housekeeping, by its nature)
- [files] proof gate: read by program: no verdict on file (no gate table in a SPEC, no row in plan\PROOFS.json)
- [join, 4 December] proof gate: not applicable

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by his word (3).** - d1 The first paper. The author (25 November 2026): "Ignore paper number 1. Please make a note somewhere so we stop referring to it. Paper #1 has errors." The page names no older page that rests on it. - d2 Editing until the first pass of all the documents is done. The author (5 December 2026): "I want to focus on physics, not editing. This is a standing rule until we finish the first pass of all our docs." The page's one round of editing (P10) waits for that. - d3 "Gaps" and "Verification" come last. The author (4 December 2026): "Write this after you finish all the docs." The page points to them as written last.
- [SPEC, read by program] list (d): d1, d2, d3 (3 items; it declares 3).

### `hk-testing` · How to test

*SPEC:* `docs/hk-testing/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* draft written. Build status (`plan/BUILD_ORDER.json`): READY.

*Proofs tied to it ([PROOFS]):* 0 at statement level (none); 0 more at file level only (none). Gate, statement level: none.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (7).** - a1 Section 1 (2.1, 2.2): Claude (it compares with general relativity: CODEX_CLAUDE_DIVISION question 1). The published paragraphs word for word; the DRAFT's cases, each quotation checked against the archive. - a2 Section 2 (2.3): the roles table, made from the step table and the division of 4 December (Codex drafts it; Claude checks it); product names as B16's default. - a3 Section 3 (2.4 to 2.7): what a brief carries, and the tests, each citing its requirement by number and stating none again (`lib-requirements` a5: one holder) (Codex drafts from the files; Claude writes the job and objection lines and checks the whole). - a4 Section 4 (2.8, 2.9): test it yourself; the review form carried; its verdict sentence written as a bridge and then an extension (K2), every conclusion kept. - a5 Pictures P1 to P3 (Codex writes the code; Claude looks at each in light and dark). - a6 The page's `check.py`: words, numbers, links, quotations against the archive; the published paragraphs compared with the page, character for character. - a7 The objections line in every review template (K1; the controlling session).
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "yes". The surveys' views: A: can start (the AI-reviews page, the second paper's reviewer sections for method only, the Requirements page); C: can start (why AI is hard, and the roles); the record of rounds waits on C3 and C4.

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint (0).** Cited, not asked again; every point stands on every answer: - **B12**, three parts: (1) the form (default, the reference form: applied, F.6); (2) which rounds are shown (default, "'How to test' records the published debate with Codex as your words ask": 2.9); (3) "100% approval" (default, "stays the gate for the relativity documents until you extend it": 2.5 says so). - **B16** (names of the AI products in each role): its default, "the page names Codex where it shows the published debate, and names no product for the other roles", is applied (T.3).
- [SPEC, read by program] it declares 0; it waits on no question.
- [02a] Question 3 [DECISION] The form of the housekeeping and library pages. (C6) Blocks: `hk-setup`, `hk-testing`, `hk-gaps`, `hk-verification`, every `lib-*`. [= 04 B12 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 87), by the crosswalk of plan/02_MAP.md]
- [02a] Question 4 [DECISION] Which AI rounds go into "How to test". (C3) Blocks: `hk-testing`. [= 04 B12 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 87), by the crosswalk of plan/02_MAP.md]
- [02a] Question 5 [DECISION] "100% approval". (C4) Blocks: `hk-testing`, `hk-verification`; the gate of every document. [= 04 B12 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 87), by the crosswalk of plan/02_MAP.md]
- [join, 4 December; superseded by its SPEC's list (b)] the record of the AI rounds waits on C3 and C4.

**(c) Lean proofs to write**

- [SPEC] **(c) Lean proofs to write (0).** None: a housekeeping page.
- [join] Lean missing: nothing [D]
- [files] Lean on file: read by program: none found on file by program (its SPEC's gate tables and plan\PROOFS.json)
- [files] proof gate: read by program: no verdict on file (no gate table in a SPEC, no row in plan\PROOFS.json)
- [join, 4 December] proof gate: not applicable

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by his word (3).** - d1 The first paper. The author (25 November 2026): "Ignore paper number 1. Please make a note somewhere so we stop referring to it. Paper #1 has errors." No case or method on the page comes from it. - d2 The rounds of the published debate wait for the physics. The author (3 December 2026): "We'll do all the physics before we ask for the Codex reviews." The page shows the form and where the rounds will stand; round 1 for Document 1 is "Not yet run". - d3 Editing until the first pass of all the documents is done. The author (5 December 2026): "I want to focus on physics, not editing." The page's one round of editing waits for that.
- [SPEC, read by program] list (d): d1, d2, d3 (3 items; it declares 3).

### `hk-gaps` · Gaps

*SPEC:* `docs/hk-gaps/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): READY.

*Proofs tied to it ([PROOFS]):* 0 at statement level (none); 0 more at file level only (none). Gate, statement level: none.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (8).** - a1 The register's program (T.3), a new tool (proposed `tools\make_gaps.py`), reading S-a to S-f and writing the outputs of T.3 (Codex: software; Claude checks the holders, states, closures and flags against T.3). - a2 Its tests: the second run byte-identical; every source row in exactly one gap; every state with its line; each flag on a test row; no row without its source. - a3 The catalog rebuilt before the first run (`make_catalog.py`, on this laptop): the build of 00:55 predates about half the SPECs and the B54 correction of SERIES-ALIGN-10 (its section 2: "Must the catalog be regenerated? Yes"). - a4 The page's text (Claude: it names L and the settled entries; CODEX_CLAUDE_DIVISION section 1, test 1). - a5 Pictures P1 to P3 (Codex writes the code; Claude looks at each in light and dark). - a6 The page's `check.py`: `check_words.py`, `check_numbers.py`, `check_local_links.py`, `check_author_quotes.py`; no local path, message number or private detail. - a7 The 61 file-level ties leave this id (K1; the controlling session's program input). - a8 The register's line for this id changes when the page is built (the controlling session, P11).
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "no".

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint (0).** Cited, not asked again; every point stands on every answer: - **B12** (the form of the Part 0 and Part XI pages). Its default, the reference form, is applied (F.6). - **B4** (where the new documents live). Its default, "build locally, publish nothing", holds; the page and its data are built in the theory repository.
- [SPEC, read by program] it declares 0; it waits on no question.
- [02a] Question 3 [DECISION] The form of the housekeeping and library pages. (C6) Blocks: `hk-setup`, `hk-testing`, `hk-gaps`, `hk-verification`, every `lib-*`. [= 04 B12 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 87), by the crosswalk of plan/02_MAP.md]
- [join, 4 December; superseded by its SPEC's list (b)] every other document (the author's word, msg_1326); the gap register by program can be built now as method work (C).

**(c) Lean proofs to write**

- [SPEC] **(c) Lean proofs to write (0).** None: a housekeeping page.
- [join] Lean missing: a gap register by program. [C]
- [files] Lean on file: read by program: none found on file by program (its SPEC's gate tables and plan\PROOFS.json); the join of 4 December names: the data are the gaps of every other document
- [files] proof gate: read by program: no verdict on file (no gate table in a SPEC, no row in plan\PROOFS.json)
- [join, 4 December] proof gate: not applicable

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by his word (4).** (Written on this one line so that `plan_status.spec_lists` reads each item: K9.) d1 The page is written after every other document. The author (4 December 2026): "3. Gaps: Write this after you finish all the docs." Only the register's program (a1 to a3) starts now. d2 The first paper. The author (25 November 2026): "Ignore paper number 1. Please make a note somewhere so we stop referring to it. Paper #1 has errors." No row rests on it as a source (flag, T.3). d3 Editing until the first pass of all the documents is done. The author (5 December 2026): "I want to focus on physics, not editing. This is a standing rule until we finish the first pass of all our docs." The page's one round of editing waits for that. d4 The workings of the Collapse. The author (1 December 2026): "We might want to put a note saying "How collapse works is out of scope of this document"." A row that asks for them is flagged, never listed as a gap to derive (registry 2.1).
- [SPEC, read by program] list (d): d1, d2, d3, d4 (4 items; it declares 4).

### `hk-verification` · Verification

*SPEC:* `docs/hk-verification/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): BLOCKED: through lib-lean.

*Proofs tied to it ([PROOFS]):* 2 at statement level (reviewed 2); 0 more at file level only (none). Gate, statement level: GENERAL 2.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (7).** - a1 The table's program (proposed `tools\make_verification.py`), reading the files of T.3 and writing Part X's table of 2.11 (Codex: software; Claude checks the cells of 2.9 and every status word against `lib-functions`). - a2 Its tests: the second run byte-identical; every result of the proof register that a document cites has one row; every cell names its file and line; the block cells equal the pages' blocks. - a3 The page's text (Claude: it names Einstein's test and general relativity's premises; CODEX_CLAUDE_DIVISION section 1, test 1). - a4 The freeze paragraph (2.3) is written from the tool as it stands when the page is built, after CHECK-FREEZE-ROUND2 reports and the project manager decides on its fix (K1). - a5 Pictures P1 to P3 (Codex writes the code; Claude looks at each in light and dark). - a6 The page's `check.py`: `check_words.py`, `check_numbers.py`, `check_local_links.py`, `check_author_quotes.py`; no local path, message number or private detail. - a7 The register's line for this id changes when the page is built (the controlling session, P11).
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "no".

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint (0).** Cited, not asked again; nothing waits on either: - **B12**, its third part ("100% approval"; question 5 of `02a`, the test plan's D8 and D9). Its default, "100% approval" stays the gate for the relativity documents until the author extends it, is applied: the page states the chain of 2.2 to 2.7 for every document, and D8 and D9 for the relativity documents only. - **Q1 of `lib-requirements`** (= FOR_CHRIS 12.0 item 4: the four checks of 2.8). Its default, "optional engine checks, not requirements" (12.0; `lib-requirements`: "not on the page; nothing waits on it"), is applied: 2.8 lists them as not adopted. Never written here as decided.
- [SPEC, read by program] it declares 0; it waits on no question.
- [02a] Question 3 [DECISION] The form of the housekeeping and library pages. (C6) Blocks: `hk-setup`, `hk-testing`, `hk-gaps`, `hk-verification`, every `lib-*`. [= 04 B12 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 87), by the crosswalk of plan/02_MAP.md]
- [02a] Question 5 [DECISION] "100% approval". (C4) Blocks: `hk-testing`, `hk-verification`; the gate of every document. [= 04 B12 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 87), by the crosswalk of plan/02_MAP.md]
- [join, 4 December; superseded by its SPEC's list (b)] every other document (the author's word, msg_1326).

**(c) Lean proofs to write**

- [SPEC] **(c) Lean proofs to write (0).** None: a housekeeping page.
- [join] Lean missing: the register by program. [C]
- [files] Lean on file: read by program: plan\PROOFS.json ties 2 rows to it at statement level (reviewed 2)
- [files] proof gate: read by program: plan\PROOFS.json at statement level: GENERAL 2
- [join, 4 December] proof gate: not applicable

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by his word (4).** (Written on this one line so that `plan_status.spec_lists` reads each item: `hk-gaps` K9.) d1 The page is written after every other document. The author (4 December 2026): "4. Verification: Write this after you finish all the docs." Only the table's program (a1, a2) starts now. d2 The first paper. The author (25 November 2026): "Ignore paper number 1. Please make a note somewhere so we stop referring to it. Paper #1 has errors." No result it holds is verified here, and no check uses it. d3 Editing until the first pass of all the documents is done. The author (5 December 2026): "I want to focus on physics, not editing. This is a standing rule until we finish the first pass of all our docs." The page's one round of editing waits for that. d4 The Lean that is not general leaves the documents now and the public repository in a later release (PROOF_GATE point 9; msg_1199, his answers "1. yes" and "3. they leave the documents now."). Until that release the table shows such a published file with its gate verdict, never as a general result.
- [SPEC, read by program] list (d): d1, d2, d3, d4 (4 items; it declares 4).

## Part I · General relativity derived by conservation

### `gr-definition` · The definition of conservation used by Einstein, why it fails, and what we use instead

*SPEC:* `docs/gr-definition/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): READY.

*Proofs tied to it ([PROOFS]):* 162 at statement level (proved 50, reviewed 112); 599 more at file level only (proved 332, reviewed 267). Gate, statement level: GENERAL 123, FIRST VERDICT ONLY 17, NOT GENERAL 11, NOT YET THROUGH THE PROOF GATE 7, SPECIFIC 2, INSTANCE 2.

**(a) Solvable now**

- [SPEC] **(a) Solvable now** (every input on file; for the next release of these pages, each kept at full strength): - a1 **Stale pointer, the comparison.** Document 1 says "the comparison, to come", "for the comparison" or "a separate piece to come" in 17 places, Document 2 in 6, the main page in 1. Documents 7 and 8 are published: each place names what now carries it for every still arrangement (Document 3, 3.5 (iv); Document 7, (2) to (4); Document 8, (1)) and what still waits (N-1, item T.2.6). - a2 **Stale pointer, Document 5.** "proof to come with "Conservation Requires That Changes Are Instantaneous"" stands in Document 3 (5 places), Counterexample 1, Counterexample 2 and the main page (1 each). Document 5 is published: each place names it, what it carries there (Theorem A on its hypotheses; f at a moment set by the arrangement then, Corollary A3) and what still waits (the cycle through an arrangement that changes in time; the exchanges across places of different clock rate in relative motion, which need Document 6's paths at a moment). - a3 **The clock step's Lean.** Beside `clockStep_from_conservation` for "which A3.1 and A3.2 give" (occurrences of the name in the page source: Document 1, 21; Document 2, 20; Document 3, 10; the main page, 11; the axioms page, 2; of `clockStep_from_closed_total`: Document 6, 2, the others none), cite `clockStep_from_closed_total` with its hypothesis `hrest` (P6; "at the moment" STUB-AT-ONCE), as Document 6 already does (AXIOMS-B2, 3.1 and finding 1). The sentence stays as derived. - a4 **"Lean proof built, not yet public"** now describes public files (`RELEASE-PREP-V2240_HANDBACK.md` D2, its option (A)); Document 3's "its file is public with the next release" likewise; the review cells read from the reviews (D4; `lib-functions` K1). - a5 **The verdict sentence** of `AI-reviews/index.html` (line 45: "This document disagrees with established physics here: . Established physics is wrong because , and this document is correct."), the author's own form of 3 December, written for the reviewer as a bridge then an extension, every conclusion kept. Holder: `hk-testing` (K2); to the author with the reframed titles. - a6 **The axioms page's line 90:** `AXIOMS_GR_v0.1.html` line 1003, the "Line today" cell of `collapse_keeps_of_conservation`, 75 → 90 (queue L3; SERIES_ALIGN_7 AX2). Holder: `lib-axioms`. - a7 **The reframed titles** of the main page and Documents 1, 2, 3 (`TITLES_FINAL_FOR_AUTHOR.html`), and this row's index text (F.2), together, for his review. - a8 **The axioms page's AN-4 line** (G "Fixed by torsion-balance readings (Cavendish 1798)") against the settled value, CODATA 2022 as printed, "6.674 30(15) x 10-11 m3 kg-1 s-2" (THEORY_COMMON 2a). Holder: `lib-anchors`. - a9 **GO-3's card frozen** (c1 below): its derivation is checked.
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "yes". The surveys' views: A: already in template form; the remaining work is in the v2.24.0 run (Document 5 closes A3.4; Stage 6 moved pages; the main page's freeze); D: the last Lean steps (LO-16, LO-17; the removal of what is not general) wait on LEAN-W3 item 4, and for the removal, D-H2 (Q7).
- [PROOFS] 18 GENERAL statements proved with no independent review named for them (review owed): `covDiv_zero`, `clock_one_iff_fdr_integral_to_infinity_zero`, `clock_ratio_eq_fdr_integral`, `same_clock_iff_fdr_integral_zero`, `tendsto_fdr_integral_atTop`, `causal_response_cycle`, `local_balance_no_exchange`, `momentum_every_time_local_balance`, `residue_same_along_zero_set`, `own_length_surface_equality`, `clockStep_from_closed_total`, `conserved_iff_ricci_totals`, and 6 more (PROOFS.json, filter by id).
- [PROOFS] 30 GENERAL statements with no section on a physics-proofs page (physics proof owed): `curv_eq`, `covDiv_zero`, `clock_one_iff_fdr_integral_to_infinity_zero`, `tendsto_fdr_integral_atTop`, `coupling_eq_mixed_deriv`, `no_coupling_no_action`, `signed_count_crossing`, `signed_count_falling`, `signed_count_rising`, `balanceOn_iff_clockStepOn`, `balance_iff_clockStep_anySpace`, `clockStep_from_closed_total`, and 18 more (PROOFS.json, filter by id).
- [PROOFS] 24 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `forces_sum_zero`, `ruler_from_two_integrals`, `surface_patch_not_open`, `zero_work_zero_force_nd`, `same_clock_iff_no_force`, `covDiv_einsteinUp_still`, `gr_conservation_does_not_close_count`, `gr_conservation_holds_identically_still`, `source_read_still`, `amounts_at_twelve_sevenths`, `grConserves_zero_iff`, `countCloses_iff_law_holds_countRead`, and 12 more (PROOFS.json, filter by id).
- [PROOFS] 11 statements tied to it that a physics-proofs moved page marks NOT GENERAL; each moved page names the general proof (msg_1198: find every reference, find the general proof, replace, then scrub): `conservation_and_bianchi_do_not_imply_einstein_lambda`, `conservation_and_bianchi_do_not_imply_einstein_lorentzian`, `covDiv_einsteinUp_flrwT2`, `einstein_flrwT2_00`, `gr_conservation_holds_identically`, `gr_conservation_passes_where_count_breaks`, `gr_conservation_cannot_tell_short_exact_long`, `gr_conservation_passes_where_count_is_long`, `schwarzschild_holding_acceleration_carries_function`, `schwarzschild_violates_static_constant`, `power_law_clock`.

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint:** 0. Every item of T.2 is a derivation, a source task or a Lean statement, or is already with the author (cited under "For the author").
- [SPEC, read by program] it declares 0; it waits on no question.
- [02a] Question 7 [DECISION] Index placement of the run's documents (Part I, Part IX). (A1; the same question as D-H4, which asks it for Documents 5, 10, 11 and 12 as numbered items or secondary documents under items 1 and 2.) Blocks: `gr-definition`, `gr-field-equations`, `gr-compared-einsteins-definition`, `gr-compared-our-definition`, `gr-benchmark`, `cosmology-list`. [= 04 B1 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 58), by the crosswalk of plan/02_MAP.md]
- [02a] Question 8 [DECISION] Part I and Part XI: your Q7, restated in full. (D-H2) Blocks: `gr-definition`, `gr-field-equations`, `gr-benchmark`, `lib-lean`.
- [join, 4 December; superseded by its SPEC's list (b)] published; remaining work runs in the v2.24.0 run: Document 5, Stage 6 moved pages, Stage 7 main-page freeze, LEAN-W3 item 4 (LO-16, LO-17); the removal of non-general Lean waits on D-H2.

**(c) Lean proofs to write**

- [SPEC] **(c) The Lean to write, in order** (each a card; holders as said): - c1 **GO-3 `still_amount_over_every_closed_surface`** (Document 3, 3.5 (iv), for every closed surface around the source; Lean today for boxes). *Inputs:* a still arrangement (f > 0, h with three continuous derivatives, no term joining the time and a place), a solution of his equation for empty space outside a source of bounded extent read with its own clock (IMPORT, comparison side), a closed surface around the source with the divergence theorem on the region it bounds (named hypothesis until the library has it; the same need as F7.5S, `gr-compared-einsteins-definition` c1). *Output:* every observer on a platform on the surface holds 𝓜/f. *Pseudo code:* include `StillSolutions`; call the box form; the divergence theorem in place of the box sum; gap: none beyond the named hypothesis. *Test:* the box form is an instance; Schwarzschild's exterior (`Instances/Schwarzschild.lean`) an instance. *Freeze:* now (derived and checked: `doc3\derive\CE_I.md` 3.6, `reviews\CHECK-CE-I.md`). Document 8 (7.3, 3) cites it. - c2 **N-4 `einsteins_definition_holds_only_in_two_circumstances`** as one statement. Not freezable: the joined statement with every hypothesis is written first (T1). - c3 **N-2.** Not freezable: a derivation first. - c4 **N-3.** Not freezable: the exact statement of the comparison side's N-body metric first. (The clock from the distribution, and the law at every moment, are `gr-field-equations`' cards.)
- [join] Lean missing: N-2, N-3, N-4 need a derivation before any Lean (LEAN-OPEN §2); a physics proof for StillSolutions; removal of the non-general Lean from the public repository waits on D-H2. [D]
- [files] Lean on file: read by program: plan\PROOFS.json ties 162 rows to it at statement level (proved 50, reviewed 112); 599 more at file level only; it is the index home of 126 rows (Proofs/General/Circumstances.lean, Proofs/General/CircumstancesCounterexamples.lean, Proofs/General/DoesNotImply.lean)
- [files] proof gate: read by program: plan\PROOFS.json at statement level: FIRST VERDICT ONLY 17, GENERAL 123, INSTANCE 2, NOT GENERAL 11, NOT YET THROUGH THE PROOF GATE 7, SPECIFIC 2
- [join, 4 December] proof gate: GENERAL for Proofs/General and the four files beside it (GEN-SWEEP, REV-7 to REV-11B); the older files are mostly NOT GENERAL (LEAN_GENERALITY_VERDICTS, 3 Dec 11:27). [D]

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by the author's word:** - d1 The AI review rounds with Codex of Document 1 (round 1 has no reply on file): the author (3 December 2026): "We'll do all the physics before we ask for the Codex reviews. ... I'd rather get all the GR physics up first." (msg_1161). - d2 No comparison inside the derivation of our field equations: the author (3 December 2026): "Don't even compare. If you do that, you might drift." (msg_1190); "We can ONLY compare after we finish." The comparisons stand in Documents 7 and 8.
- [SPEC, read by program] list (d): d1, d2 (2 items).
- [holds, text match] "3. they leave the documents now. Replace them with a stub to the lean proof that will come when we write document 6." (msg_1199)

### `gr-field-equations` · The field equations, derived from conservation (f · dr)

*SPEC:* `docs/gr-field-equations/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): READY.

*Proofs tied to it ([PROOFS]):* 64 at statement level (proved 13, reviewed 51); 432 more at file level only (proved 259, reviewed 173). Gate, statement level: GENERAL 62, FIRST VERDICT ONLY 2.

**(a) Solvable now**

- [SPEC] **(a) Solvable now** (for the next release of these pages; every result kept at full strength): - a1 **Document 10's citation of OVERLAP-EDGE and EDGE-CLOCK**, the causal boundary by both routes the author asked for (the integral of f · dr, and the overlaps): `docs\overlap-edge\derive\OVERLAP_EDGE.md` with `reviews\CHECK-OVERLAP-EDGE.md`, and `docs\cosmo-closure\derive\EDGE_CLOCK.md` with `reviews\CHECK-EDGE-CLOCK.md`. Held in `unify-gravity` (UG-1, UG-2; SERIES_ALIGN_6 UG1); Document 10 carries this row's causal boundary (6.6) further and cites them at its next release. - a2 **"Lean proof built, not yet public"** in 51 places of Document 6 now describes public files (`RELEASE-PREP-V2240_HANDBACK.md` D2); the review cells as the reviews give them (D4; `lib-functions` K1). - a3 **The physics proofs of T.2.9**: their derivations are on file (`GR\doc6\derive\CLOCKSTEP_DERIVATION.md`, REV-10; Document 6, 3.1); a Claude physics-proof writer. - a4 **The reframed title** (`TITLES_FINAL_FOR_AUTHOR.html`) and this row's index text (F.2), for his review. - a5 **T.2.4's restatement** of the law with no observer at infinite distance: written as a derivation (T1) from 6.2 and the bridge, which converts every reading between observers by their clock rates alone.
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "yes".
- [PROOFS] 11 GENERAL statements proved with no independent review named for them (review owed): `clock_one_iff_fdr_integral_to_infinity_zero`, `clock_ratio_eq_fdr_integral`, `same_clock_iff_fdr_integral_zero`, `clockStep_from_closed_total`, `angular_momentum_conserved`, `free_amount_constant_derived`, `free_amount_rate`, `free_amount_rate_still`, `moving_observer_reads`, `torques_sum_zero`, `complete_amount_measure`.
- [PROOFS] 19 GENERAL statements with no section on a physics-proofs page (physics proof owed): `clock_one_iff_fdr_integral_to_infinity_zero`, `coupling_eq_mixed_deriv`, `shift_identity`, `turn_identity`, `lengthOf_between`, `balanceOn_iff_clockStepOn`, `balance_iff_clockStep_anySpace`, `clockStep_from_closed_total`, `fdr_integral_eq_log_ratio`, `superposition_and_point_amount`, `covHess_spatial`, `ricci_00`, and 7 more (PROOFS.json, filter by id).
- [PROOFS] 2 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `momentum_conserved`, `energy_function`.

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint:** 0. NU-1 is a derivation task by the author's method (THEORY_COMMON 2a); the others are derivations, Lean or library mathematics; the axioms' items wait on B2, already with the author.
- [SPEC, read by program] it declares 0; it waits on no question.
- [02a] Question 7 [DECISION] Index placement of the run's documents (Part I, Part IX). (A1; the same question as D-H4, which asks it for Documents 5, 10, 11 and 12 as numbered items or secondary documents under items 1 and 2.) Blocks: `gr-definition`, `gr-field-equations`, `gr-compared-einsteins-definition`, `gr-compared-our-definition`, `gr-benchmark`, `cosmology-list`. [= 04 B1 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 58), by the crosswalk of plan/02_MAP.md]
- [02a] Question 8 [DECISION] Part I and Part XI: your Q7, restated in full. (D-H2) Blocks: `gr-definition`, `gr-field-equations`, `gr-benchmark`, `lib-lean`.
- [02a] Question 22 [DECISION] Part IV, 20 and 21: is the manuscript you promised the pair of index documents? (F5) Blocks: `object-granularity`, `object-collapse`; the pointer in `gr-field-equations`. [= 04 B13 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 95), by the crosswalk of plan/02_MAP.md]
- [join, 4 December; superseded by its SPEC's list (b)] published; remaining work runs in the v2.24.0 run (Document 5 for A3.4; LO-13 to LO-17); the NU-1 / msg_1228 alarm is with the author.

**(c) Lean proofs to write**

- [SPEC] **(c) The Lean to write, in order:** - c1 **LO-14 `clock_unique_for_given_rulers`** (3.1 (vii)), in `General/Clock.lean`. *Inputs:* rulers h (given; three continuous derivatives), f > 0 with the clock step and law (P), f → 1 at infinite distance; the Green's function of the uniformly elliptic divergence-form operator, a named hypothesis until the library has it (as LO-10 and LO-11 carry theirs). *Output:* every clock rate with these properties is the same function of the place (uniqueness). *Pseudo code:* include `Clock`, `FieldEquations`; the steps of 3.1 (vii) as Document 6 derives them (its derivation in `GR\doc6\derive\`), each a call or the named hypothesis; gap: the named hypothesis only. *Test:* possible; the round still case of Document 9 is an instance, and the statement must hold with no hypothesis beyond its inputs. *Freeze:* now (derived). - c2 **LO-15**, pure mathematics: the Green's function's existence and properties, Sard's theorem, the co-area formula, each frozen as a statement of mathematics first; then the named hypotheses of D0-S, D0-K and c1 are discharged. - c3 **NU-7, existence** of a positive clock rate for every distribution. Not freezable: a derivation first. - c4 **CO3, the law at every moment** (T.2.3) and **STUB-AT-ONCE-5**. Not freezable: a derivation first (T1), from Document 5's Theorem A and Corollary A3 on their hypotheses. - c5 **CU1, NU-1 by the author's method; NU-4; NU-5.** Not freezable: derivations first; "the exact data will be provided with the output of lean proof" of each, once named.
- [join] Lean missing: LO-13 to LO-17; arrangements that change in time (group T, STUB-D5-1 to 12). [D]
- [files] Lean on file: read by program: plan\PROOFS.json ties 64 rows to it at statement level (proved 13, reviewed 51); 432 more at file level only; it is the index home of 179 rows (Proofs/General/CausalBoundary.lean, Proofs/General/Clock.lean, Proofs/General/Curvature.lean, Proofs/General/FieldEquations.lean, Proofs/General/Scale.lean, Proofs/General/Source.lean)
- [files] proof gate: read by program: plan\PROOFS.json at statement level: FIRST VERDICT ONLY 2, GENERAL 62
- [join, 4 December] proof gate: GENERAL [D]

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by the author's word:** - d1 No comparison inside this row: the author (3 December 2026): "Don't even compare. If you do that, you might drift." and "We can ONLY compare after we finish." (msg_1190). Every next edition keeps it; the comparison stays in Documents 7 and 8. - d2 The centre (NU-2) waits on his manuscript: the author (3 December 2026): "You can make a note that we have a manuscript in the works to explain this. We'll release the manuscript in the next 10 days." (msg_1227).
- [SPEC, read by program] list (d): d1, d2 (2 items).

### `gr-compared-einsteins-definition` · Einstein's field equations beside ours, with Einstein's definition of conservation and his test on both sides

*SPEC:* `docs/gr-compared-einsteins-definition/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): READY.

*Proofs tied to it ([PROOFS]):* 40 at statement level (proved 4, reviewed 36); 454 more at file level only (proved 174, reviewed 280). Gate, statement level: GENERAL 40.

**(a) Solvable now**

- [SPEC] **(a) Solvable now** (next release; every result at full strength): - a1 **"Lean proof built, not yet public"** (Document 7: 65 places, Document 8: 61, by `RELEASE-PREP-V2240_HANDBACK.md` D2) and Document 7's B.2 row "the push of Proofs/General/FieldEquationsCompared.lean to the public repository": that file and its physics proof are public. Document 8's B.2 says REV-16's corrections to the two forms are not yet applied; the staged Lean of v2.24.0 carried 22 of REV-16's 24 (`RELEASE-PREP-V2240_HANDBACK.md` D4; the items held for the author are in FOR_CHRIS Part 9.3 and Part 10, item 4): read each state again, from the reviews (D4). - a2 **The reframed titles** of Documents 7 and 8 (`TITLES_FINAL_FOR_AUTHOR.html`; where the frame stands is his choice) and this row's index text, together. - a3 **Freeze c2's statement** (W7 is derived and independently checked; no general statement is missing for it).
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "in part". The surveys' views: A: cannot start (as a new item): it is Documents 7 and 8 of the run; D: waits on the instance files' build, leanchecker and check_instances.py, and on D-H4 for the run's other documents.
- [PROOFS] 4 GENERAL statements proved with no independent review named for them (review owed): `same_clock_iff_fdr_integral_zero`, `conserved_iff_ricci_totals`, `einstein_multiple_iff`, `complete_amount_measure`.
- [PROOFS] 7 GENERAL statements with no section on a physics-proofs page (physics proof owed): `balanceOn_iff_clockStepOn`, `ricci_00`, `arrangementMetric_det`, `contDiff_placeOf`, `conserved_iff_ricci_totals`, `laplacian_divergence_form`, `einstein_multiple_iff`.

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint:** 0.
- [SPEC, read by program] it declares 0; it waits on no question.
- [02a] Question 7 [DECISION] Index placement of the run's documents (Part I, Part IX). (A1; the same question as D-H4, which asks it for Documents 5, 10, 11 and 12 as numbered items or secondary documents under items 1 and 2.) Blocks: `gr-definition`, `gr-field-equations`, `gr-compared-einsteins-definition`, `gr-compared-our-definition`, `gr-benchmark`, `cosmology-list`. [= 04 B1 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 58), by the crosswalk of plan/02_MAP.md]
- [join, 4 December; superseded by its SPEC's list (b)] the v2.24.0 run: instance build, leanchecker, check_instances.py, review, one edit round, release.

**(c) Lean proofs to write**

- [SPEC] **(c) The Lean to write, in order:** - c1 **The divergence theorem** for a bounded region with a continuously differentiable boundary: pure mathematics; frozen as such; it discharges F7.5S's named hypothesis and serves `gr-definition` c1 (GO-3). - c2 **W7's instance** in `Proofs/Instances/FieldEquationsCompared.lean`. *Inputs:* the round rulers near a place (the case's data, a worked example). *Output:* W7. *Pseudo code:* the Christoffel symbols of the round rulers and their first derivatives (calculus); call `einstein_along_direction`; no gap. *Test:* possible; the file imports general files only and its docstring begins "Instance of". *Freeze:* now. - c3 **F7.5S's instance:** after c1. - c4 **General statements over Document 7's round-class statements.** Not freezable: derivations first. - c5 **N-1.** Not freezable: a derivation first. - c6 **The rulers under the fixed number.** Not freezable; no result waits on it.
- [join] Lean missing: round_radial_identity; N-1 needs a derivation before any Lean. [D]
- [files] Lean on file: read by program: plan\PROOFS.json ties 40 rows to it at statement level (proved 4, reviewed 36); 454 more at file level only; it is the index home of 83 rows (Proofs/General/FieldEquationsCompared.lean, Proofs/Instances/FieldEquationsCompared.lean, Proofs/Instances/Schwarzschild.lean)
- [files] proof gate: read by program: plan\PROOFS.json at statement level: GENERAL 40
- [join, 4 December] proof gate: GENERAL by brief ('General statements only in Proofs/General'); no entry yet in the verdicts file; instances not yet leancheckered or reviewed. [D]

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by the author's word:** - d1 The comparison is made only after our derivation is finished: the author (3 December 2026): "We can ONLY compare after we finish." (msg_1190). Kept: this row cites Document 6 and adds nothing to it.
- [SPEC, read by program] list (d): d1 (1 item).

### `gr-compared-our-definition` · Einstein's field equations beside ours, with the conservation laws' definition of conservation and its test on both sides

*SPEC:* `docs/gr-compared-our-definition/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): READY.

*Proofs tied to it ([PROOFS]):* 2 at statement level (proved 1, reviewed 1); 172 more at file level only (proved 55, reviewed 117). Gate, statement level: GENERAL 2.

**(a) Solvable now**

- [SPEC] **(a) Solvable now:** 0 of its own. For Documents 7 and 8, the next-release items (the words "Lean proof built, not yet public", the review states, the reframed titles) are held once, in `gr-compared-einsteins-definition` a1 and a2.
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "in part". The surveys' views: A: cannot start (as a new item): it is Documents 7 and 8 of the run; D: waits on the instance files' build, leanchecker and check_instances.py.
- [PROOFS] 1 GENERAL statements proved with no independent review named for them (review owed): `conserved_iff_ricci_totals`.
- [PROOFS] 1 GENERAL statements with no section on a physics-proofs page (physics proof owed): `conserved_iff_ricci_totals`.

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint:** 0.
- [SPEC, read by program] it declares 0; it waits on no question.
- [02a] Question 7 [DECISION] Index placement of the run's documents (Part I, Part IX). (A1; the same question as D-H4, which asks it for Documents 5, 10, 11 and 12 as numbered items or secondary documents under items 1 and 2.) Blocks: `gr-definition`, `gr-field-equations`, `gr-compared-einsteins-definition`, `gr-compared-our-definition`, `gr-benchmark`, `cosmology-list`. [= 04 B1 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 58), by the crosswalk of plan/02_MAP.md]
- [join, 4 December; superseded by its SPEC's list (b)] the v2.24.0 run: instance build, leanchecker, check_instances.py, review, one edit round, release.

**(c) Lean proofs to write**

- [SPEC] **(c) The Lean to write, in order:** - c1 **The stresses against the potential energies** (T.2.1). Not freezable: a derivation first, on a named solution of his and NU-10's values. - c2 **The amount inside each ball inside a round body** (T.2.2). Not freezable: a derivation first. - c3 **The inside against a printed inside solution** (T.2.3). Not freezable: the exhibit first (source), then the derivation. - c4 **A general file that holds `Setting`** (T.2.4): a move, no new statement and no published name changed (LEAN-W3 item 4's condition). Waits on LO-17's block and on D-H2.
- [join] Lean missing: round_radial_identity; physics proofs. [D]
- [files] Lean on file: read by program: plan\PROOFS.json ties 2 rows to it at statement level (proved 1, reviewed 1); 172 more at file level only; it is the index home of 83 rows (Proofs/General/FieldEquationsCompared.lean, Proofs/Instances/FieldEquationsCompared.lean, Proofs/Instances/Schwarzschild.lean)
- [files] proof gate: read by program: plan\PROOFS.json at statement level: GENERAL 2
- [join, 4 December] proof gate: instances in instance form (each file says "every theorem in it applies a general theorem to the case's data ... No physical step is proved here"); not yet built or reviewed. [D]

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by the author's word:** - d1 The comparison only after our derivation is finished (msg_1190: "We can ONLY compare after we finish."): kept; this row adds nothing to Document 6.
- [SPEC, read by program] list (d): d1 (1 item).

### `gr-doc5-at-once` · Document 5: Conservation Requires That Changes Are Instantaneous

*SPEC:* `docs/gr-doc5-at-once/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 5 blockers (OBJ:COLLAPSE:COL-10, OBJ:COLLAPSE:COL-13, OBJ:COLLAPSE:TM-3, OBJ:COLLAPSE:X-20, OBJ:GEOMETRY:GEO-X-17); through force-carrying-excitation, object-collapse.

*Proofs tied to it ([PROOFS]):* 50 at statement level (to state 1, proved 15, reviewed 34); 38 more at file level only (reviewed 38). Gate, statement level: GENERAL 44, NOT YET THROUGH THE PROOF GATE 3, NOT GENERAL 2, FIRST VERDICT ONLY 1.

**(a) Solvable now**

- [SPEC] **(a) Solvable now** (every input on file; the physics items can start now; the page items are prepared now and applied at the next edition, which waits on d1): - a1 **(page) The next edition**: the next-release list NR-1 to NR-13 below, each with its carrier; NR-5's lines on the moment after c1 to c4 are proved (until then, "to come", with the cards linked). - a2 **(page) Appendix A gains U8 to U26** (the unfounded objections below), each with its answer and carrier. - a3 **(physics, T1) Theorem A at N clock rates** (O2). Source: DT-8 (iii) with CHECK-DERIVE-T 5.4 (the term X_a, `check_discrete.py`), `at_once_from_energy` and its hypotheses, Corollary A3 and the clock step on Theorem A's hypotheses (for ∂_T f at a part's place along a change), A3.1, A3.2, A4 (IMPORT), SR-P (IMPORT reduced). Derive what Theorem A gives with the term X(H) − X(H′), for every N and every outcome set, and whether Corollary A3, C1, R1 and R2 carry the same condition; say exactly how far the mathematics carries it. General relativity's premise touched: the class 𝔇 read for the clocks (E1). A card, if one comes out. - a4 **(physics, T1) A momentum reading in one observer's units, and Theorem B′ at N clock rates** (O3). Source: A3.2 and its note on what is converted, the bridge, `moving_observer_reads` (the split with u·ξ/(C²F)), SR-P, COL-9's Y_A = (E_A, P_A), DT-8 (iii) with correction 17. If the derivation stops, the exact statement that is not yet understood; no premise is offered to close it. - a5 **(physics, T1) Theorem T in the families' times** (O4). Source: DT-2 (i), (ii) (each family's moments, the criterion for a shared time), B2 `faller_split`, Theorem T (a) to (c) and C-16, ATONCE_SUPPLEMENT section 9, item 1. Derive, for N parts at places of different clock rate exchanging momentum by forces, what an open set of the families' times keeping the parts' own momenta requires; with one clock rate across the region it is T1. - a6 **(physics, T1) The onset at a separated site, in the general case** (O5). Source: R1, R2 (3.6; `coupling_eq_mixed_deriv`, `instrument_registers_at_once`), Corollary A3 (the clock rate at the site changes at T₀), DT-10's observables. Derive the onset of what acts and of the clock rate at site j for a change at site i, for N bodies of any form and any clock rates, as the general statement DT-10's instruments must resolve. A number for a chosen instrument is a worked example: to the author first (proof gate, point 5). - a7 **(physics, T1) A free family's shared time** (O6). Source: DT-2 (ii), (v) with correction 8, B2's criterion, the past-zero work round two, claim C (`onSharedTime`, UNTRACED; CHECK-PAST-ZERO-2 row C), and its claim E. Derive whether some family with e = 1 meets B2's criterion for N bodies of any form, and whether claim C's family has e = 1. - a8 **(Lean, T5) The one independent review of `responseMatrix_own_zero_of_instant`** (O11), against REV-17's R17-01 as written; with it the check that R17-02 to R17-07 stand as REV-17 wrote them in the public file (sha256 `54ce9108…`). R17-08 stays held for the author. - a9 **(file) Head lines for the derivations** (O12): at the head of `GR\doc5\derive\ATONCE_SUPPLEMENT.md`, a line pointing to CHECK-DERIVE-T 5.4 and correction 13 (part 8 is outside T's class; T does not contain it) for its line 74 and its gate row; at the head of `ATONCE_GENERAL.md`, a line pointing to REV-DOC5 for Theorem B′'s "with V0". The texts stay as they are (the checked versions); for the controlling session. - a10 **(plan) The plan programs' pick-up** listed in "For the controlling session", item 1.
- [plan] its entry is made by program from its index row and the SPECs that cite it (24 lines cite it).
- [PROOFS] 11 GENERAL statements proved with no independent review named for them (review owed): `clock_ratio_eq_fdr_integral`, `causal_response_cycle`, `local_balance_no_exchange`, `momentum_every_time_local_balance`, `periodic_every_time_no_exchange`, `periodic_every_time_no_momentum_exchange`, `responseMatrix_own_zero_of_instant`, `angular_momentum_conserved`, `free_amount_rate`, `moving_observer_reads`, `torques_sum_zero`.
- [PROOFS] 9 GENERAL statements with no section on a physics-proofs page (physics proof owed): `curv_eq`, `coupling_eq_mixed_deriv`, `no_coupling_no_action`, `rigid_turning_energy_rate_eq_turning_rate`, `rigid_turning_line_three`, `shift_identity`, `turn_identity`, `cycle_legs_along_path`, `contDiff_placeOf`.
- [PROOFS] 3 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `momentum_conserved`, `lift_expand_fall_cycle`, `two_surfaces_cycle`.
- [PROOFS] 2 statements tied to it that a physics-proofs moved page marks NOT GENERAL; each moved page names the general proof (msg_1198: find every reference, find the general proof, replace, then scrub): `delayed_force_changes_momentum`, `forces_at_one_moment_add_to_zero`.

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint (0):** none new. Already with the author and cited, not asked again: the final title (F.2; `TITLES_FINAL_FOR_AUTHOR.md`, block 9); R17-08 (LEAN-FIX-16-17, section 7); A6 for NU-14 (`unify-gravity` b1). Which family's moments are T_C's is not his to decide: the observation of N9 decides it (msg_1408: "I think the math has already answered it"; his msg_1397 stands as the HINT). Every open point above is a derivation task or an observation. - Searched: `simultan|whose time|shared time|same moment|share a time` in both archives (msg_63, msg_611, msg_750, msg_1397, msg_1398); `carried inward|free motion|free fall|fall(s|ing)? freely|from rest at infinit|rise|rising` (msg_608, msg_611, msg_1243, msg_1408 and pages on other subjects); `That is my decision|propagate instantaneously|instantan` in `GR\chris_words\` (msg_1206, msg_1209/1210, msg_1249); the words on what is held still (msg_723 to msg_725, by their titles). Each answers a point above; none asks it again. - Catalog: searched "which family of free observers carries the moment shared by separated bodies"; nearest: MSG:611, OBJ:COLLAPSE:COL-10, OBJ:COLLAPSE:TM-3: held by `object-collapse`, decided by N9's observation. - Catalog: searched "the time the observers in free motion share names one time or more than one"; nearest: SPEC:momentum:h3dcac469, DER:doc5/ATONCE_SUPPLEMENT:H_T, OBJ:COLLAPSE:TM-3: answered on file by DT-6 (N5). - Catalog: searched "Theorem A at N clock rates when the change alters the time derivative of the clock rate at the parts' places"; nearest: MSG:524, MSG:434, DER:doc5/ATONCE_SUPPLEMENT:h9369201b (the clocks with Corollary A3): not on file; a3. - Catalog: searched "momentum read at a place converted into one observer's units"; nearest: ROOT-G `Proofs.FieldEquations.momentum_conserved`, MSG:152, REP:L:PRINCIPLES_DRAFT_v0.6#h8fe8d963 (none states the conversion): a4.
- [SPEC, read by program] it declares 0; it waits on no question.

**(c) Lean proofs to write**

- [SPEC] **(c) The Lean to write, in order** (none for the published claims: F5.1 to F5.8 are PROVED, public and reviewed; the instances are public and reviewed). c1 to c4 are DERIVE-T's cards as its fix restates them (section 12 there); their statements in Lean are in `docs\objects-framework\derive\scripts_T\DeriveT.lean` (sha256 `5bb386ca…ecef`), compiled with `lake env lean` from `LEAN\patterns_codex2`, every declaration on `propext`, `Classical.choice`, `Quot.sound`. They are mathematics only (Mathlib, no hypothesis of physics). Proposed file: one general file in the gemini root (for example `Proofs/General/Moment.lean`), so that Part I and `object-collapse` cite one proof; the freeze decides the name and the file. - c1 **TC-1 `rate_fixes_no_offset`** (N1). *Inputs:* every normed real space of places E, every time T(t, x), every offset k of the place (mathematics). *Output:* along every platform worldline T has rate r exactly when T + k does; along every path the rate of T + k is the rate of T plus the rate q of k, and a clock of nonzero rate has one rate in both exactly when q = 0. *Pseudo code:* the derivative of a constant; the derivative of a composite function; division. *Test:* possible; the deriver's and the checker's compiles; it fails if a nonconstant k changed a platform's rate. What it does not carry: the open-set bound on the offsets (section 2 of DERIVE-T; `check_algebra.py`), not a conjunct and not needed by the Lean (corr. 1). *Freeze:* now, as written. - c2 **TC-2 `account_kept_iff_each_moment_balances`** with `account`, `account_split`, `account_below`, `account_before`, and its companion **`compensation_apart_without_iso`** (N3). *Inputs:* every finite set of jumps J, values d in any additive group, moments m (mathematics); for the companion, four distinct jumps with values d, −d, d, −d in two classes and two distinct moments. *Output:* the account is the same at every moment exactly when Σ_{m_i = s} d_i = 0 at every s; the companion: a time that keeps the account while a jump and its compensation sit at two moments. *Pseudo code:* split the account at s; the fibres. *Test:* the J empty member; the companion's member in `Fin 4` over ℝ (the check's file). *Freeze:* now, with the companion (corr. 27), so that DT-3's second sentence is carried as TC-2 with ISO. - c3 **TC-3 `moments_fixed_by_pairing`** with its companions **`moments_agree_where_pairing_reaches`** and **`offsets_free_between_unreached_groups`** (N4). *Inputs:* every type of events, parts and groups, every pairing (a `Setoid`), every two times each constant on the classes and one-to-one along each part's events; for TC-3, CONN (`hconn`, HYPOTHESIS). *Output:* the same moments, and T′ = φ ∘ T; without CONN, agreement where a class meets a worldline, and offsets free between groups the pairing does not join. *Pseudo code:* CONN gives a partner on the other worldline; one-to-one gives equality. *Test:* the deriver's member (events ι × ℝ). Its Lean hypotheses (one-to-one) are weaker than the words' "increase along every worldline": the statement is stronger than its words. *Freeze:* now, with both companions (corr. 27). - c4 **TC-4 `onset_lags_decide`** with **`swapped_pairs_not_enough`** (N9). *Inputs:* every set of sites, every lags m, every clock offsets c, every change and onset readings a, b, every light times L and delays D (mathematics). *Output:* one value per site exactly when the triangle sums hold; free of every offset; at once in T + k gives that form; every law that waits at least D with D_ij + D_ji > 0 for one pair does not; the one-site lead is the light time and the swapped leads add to the two light times; with three distinct sites, swapped pairs that sum to zero give no single value. *Test:* the check's members (two sites with a one-unit wait; `Fin 3`). *Freeze:* now. Recommendation beyond the check's list: freeze **`swapped_pairs_enough_at_most_two_sites`** with it if the next edition writes "three is the least number of sites" (G7: without it that clause has no carrier); otherwise it stays in the scratch. - c5 **The parts of GL-1, GL-5 and GL-7 their Lean does not state** (O10; Section 5 of the page), and the order ∀ᶠ ε, ∀ T₀ for GL-5's conjuncts (iii) and (iv), which REV-17 3.5 shows holds under the statement's own hypotheses (its proof needs the integrability facts that `GL5_Kernels.lean` proves in private helpers). *Freeze:* not now: the statements are to be written from the supplement first. For the freeze (T3): each row of `plan\PROOFS.json` with its statement as `scripts_T\DeriveT.lean` gives it, the documents that call it (`object-collapse` COL-10 and TM-3; this row's 2.8 and D5-1; `gr-doc10-causal-boundary` and `gr-field-equations` for "at every moment"), list (a), and the sha256 of the statement.
- [PROOFS] to state: `conservation_requires_changes_at_once` (card F5 of `docs/gr-doc5-at-once/SPEC.md`).
- [files] Lean on file: read by program: plan\PROOFS.json ties 50 rows to it at statement level (proved 15, reviewed 34, to state 1); 38 more at file level only; it is the index home of 65 rows (Proofs/General/AtOnce.lean, Proofs/General/AtOnceCycles.lean, Proofs/Instances/Machine.lean)
- [files] proof gate: read by program: plan\PROOFS.json at statement level: FIRST VERDICT ONLY 1, GENERAL 44, NOT GENERAL 2, NOT YET THROUGH THE PROOF GATE 3

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by the author's word:** - d1 Physics first, editing after the first pass: The author (5 December 2026): "I want to focus on physics, not editing. This is a standing rule until we finish the first pass of all our docs." and "I don't want to use tokens on editing yet." (msg_1389). The next edition (a1, a2) is prepared, not applied; a3 to a8 run now. - d2 No Codex on this document's general relativity: The author (3 December 2026): "Don't use codex for anything." (msg_1119; with the division's Claude-only part for general relativity). The mathematics of c1 to c4 passes the division's test; who writes it is the holder's and the controller's call ("For Codex"). - d3 The title: The author (3 December 2026): "That is my decision." (msg_1209/1210). The final proposal is with him (F.2). - d4 How the Collapse works, which events it pairs: The author (1 December 2026): "We might want to put a note saying "How collapse works is out of scope of this document"." (msg_955; registry 2.1). ISO, CONN and SYM stay HYPOTHESES; no derivation of the pairing is proposed.
- [SPEC, read by program] list (d): d1, d2, d3, d4 (4 items).

### `gr-doc9-round-star` · Document 9: The Conservation Laws Give the Clock Rate, the Rulers and the Light Paths of a Round Star That Does Not Turn

*SPEC:* `docs/gr-doc9-round-star/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 1 blocker (GAP-KEY:gr-doc9-round-star:b1).

*Proofs tied to it ([PROOFS]):* 46 at statement level (proved 4, reviewed 42); 55 more at file level only (reviewed 55). Gate, statement level: GENERAL 35, NOT YET THROUGH THE PROOF GATE 10, INSTANCE 1.

**(a) Solvable now**

- [SPEC] **(a) Solvable now** (every input on file; a3 and a4 can start now; the page items are prepared now and applied at the page's next edition, which waits on d2): - a1 **(page) The next edition**: the next-release list NR-1 to NR-9 below, each with its carrier. - a2 **(page) Appendix A gains U8 to U16** (the unfounded objections below), each with its answer and its carrier. - a3 **(physics, T1) GO-1 across a surface where the clock rate and the rulers have fewer continuous derivatives** (O4). Source: GO-1 (`PathConstant.lean`; 7.1, steps 1 to 7), law (F) and its grid form (Document 6, 3.5 (ii); `free_path`), law (T) on every ball (which reaches such a sphere, 3.2 (i)), 3.2 (i)'s statement of what the class leaves out. Derive, for every f > 0 and every h of the class on each side of a surface, continuous across it with one-sided derivatives, what ξ·p does along a free path that crosses it, and say exactly how far the mathematics carries it; the round star's surface with a density that does not fall to zero there is an instance. General relativity's premise touched: E2. Card c4. - a4 **(controller, T3) Freeze c1** (GO-2): its general derivation is on file and checked (Document 6, 3.3 (viii); the page's 7.1, "DERIVED in the general case on file, independently checked"); the reading of the rulers in a grid stays a named hypothesis (HINT). Proposed holder `gr-field-equations`. - a5 **(source, cite) The Sun's G𝓜** (O7): `gr-benchmark` a4 reads each of the repository's values at its source, with its printed uncertainty and its time scale; Document 9's 7.3, item 8 takes its output beside Document 12's V4 (NR-6). - a6 **(files, controller) Stale status lines elsewhere**: the public README's line for `roundStar_own_lengths_along_path` ("reviewed by REV-16, its corrections to its Lean not yet applied", while REV-16 has no correction for `RoundStar.lean`); `plan\PROOFS.json`'s review state of `same_clock_iff_fdr_integral_zero` (REV-6, REV-7) and `clock_one_iff_fdr_integral_to_infinity_zero` (REV-12), as the page names them; `docs\gr-benchmark\SPEC.md` T.2, item 3 ("the seventh instance theorem's review": done, REV-16). - a7 **(physics proofs, cite)** the four sections of N10, by `lib-physics-proofs`. - a8 **(index) The title and its subtitle**: block 13 of `TITLES_FINAL_FOR_AUTHOR.md`, completed by NR-7, with his review of the final titles (d4).
- [plan] its entry is made by program from its index row and the SPECs that cite it (3 lines cite it).
- [PROOFS] 2 GENERAL statements proved with no independent review named for them (review owed): `clock_one_iff_fdr_integral_to_infinity_zero`, `same_clock_iff_fdr_integral_zero`.
- [PROOFS] 4 GENERAL statements with no section on a physics-proofs page (physics proof owed): `clock_one_iff_fdr_integral_to_infinity_zero`, `lengthOf_between`, `ricci_00`, `laplacian_divergence_form`.
- [PROOFS] 10 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `roundRods_eq_fallerH`, `roundStar_class`, `roundStar_conserved_outside`, `roundStar_free_path`, `roundStar_joined_rods`, `roundStar_lap_zero`, `roundStar_light_path`, `roundStar_own_lengths`, `roundStar_own_lengths_along_path`, `roundStar_turn_constant`.

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without the author (1):** - b1 **The NICER repository's own text on its observer at D and on its values of the Sun's G𝓜.** In full under "For the author". It is the full form of FOR_CHRIS 12.4, item 7 ("Document 9's P-D and the source of the Sun's GM: on none of your lists; added to your list."). The physics is decided on file (P-D; N1); the question is about the wording of his repository. Already with the author and cited, not asked again: the worked example with X-PSI's numbers, W = 1 (FOR_CHRIS 9.2, item 1: "Worked examples went in on msg_1284"; his go to build it by name, msg_1283: "Let's build doce A, B C, D", with B, "one round star in numbers, the physics of the NICER test case", in the plan he answered, HANDOFF 07:22 PST, 4 December); the final titles (msg_1361); the second paper marked superseded (B9; Document 9 "replaces the core" of it, `02a` a4); `Setting` (D-H2, his question 7). Decided on file, not asked: the uncertainty of the example's inputs, which ROUND_STAR (section 12, item 4) and REV-DOC7 (section 8, item 8) named his. The page labels them INPUT OF THE EXAMPLE, definitions of a synthetic star (3.7's table; Q-table, "the example's amount, radius and distance"; "X-PSI's G·M_sun/C²: INPUT OF THE EXAMPLE"), and no result reads them as observations (7.3, item 8: "For the example's synthetic star the value is a definition, so no result here changes."); the kiloparsec is exact by IAU definition (N1). So each enters at the digits the example defines it with, exactly, as the example's 1.4 and 12 km do. If a5 finds an uncertainty printed at X-PSI's own source, it is carried beside the value.
- [SPEC, read by program] it declares 1; it waits on b1.
- [plan, by program] waits on: b1 (its SPEC's list (b), with the join's waits that name an index id).

**(c) Lean proofs to write**

- [SPEC] **(c) The Lean to write, in order** (none for the published claims: F9.1 is PROVED, reviewed and public; the seven instances are reviewed and public): - c1 **GO-2, `point_amount_step` and `rods_in_grid`** (names for the freeze; in `Proofs/General/Scale.lean`; proposed holder `gr-field-equations`). *Inputs:* every arrangement, every place where the clock rate is positive, the holding acceleration g there (the clock step, DERIVED); for the grid form, the reading of the rulers in a grid as a named hypothesis (HINT). *Output:* the step of f · dr at the place is the step of a point amount on the line of the force at the distance s, lending the factor Y_s with Y_s² + 2s·g·Y_s/C² = 1; the rulers in a grid from it. *Pseudo code:* include `Scale`, `Clock`; call `bridge_between_two_places`, `joined_rods_from_bridge`; the steps of Document 6, 3.3 (viii) (`GR\doc6\derive\`), each a call or the named hypothesis. *Test:* possible; outside a round content Y = f solves it; it fails if a place gives a second positive root in (0, 1]. *Freeze:* now (a4). - c2 **`roundStar_rulers_inside`** (this row; in `RoundStar.lean`). *Inputs:* the case's 𝓜_in with three continuous derivatives on an open set of spheres; c1; c3; `joined_rods_from_bridge` with the reference of each sphere. *Output:* the rulers inside: ds/Y along the force, s·dψ across it, Y² + 2qY = 1. *Pseudo code:* instance only: apply c1 and c3, discharge their hypotheses with calculus on the case's functions; docstring "Instance of". *Test:* at the outer surface Y = f; towards the centre, for a density with a value there, Y → 1. *Freeze:* after c1 and c3. - c3 **The selection of the reference** (`reference_from_build_order`, a name for the freeze; general; proposed holder `gr-field-equations`). *Output:* an order of building in which no element changes a value of f · dr on what is built selects, at each place, the reference of the arrangement as it was when that place was first reached from outside; with premise 6 (Document 5's Corollary A3) and the reference carried with the region (HINT) named. *Freeze:* not now: its statement in Lean terms first (T1 of the holder); or the page's "stays a physics proof" kept and said so at the next edition (the gate's point 8). - c4 **`path_constant_across_surface`** (a3). *Output:* what a3 gives for ξ·p across a surface of fewer derivatives. *Freeze:* after a3. "the exact data will be provided with the output of lean proof `path_constant_across_surface`." - c5 **The further instances, optional** (O5): `roundStar_clock_step` (of `clockStep_from_conservation`), `roundStar_own_surface` (of `own_length_surface_of_every_observer`), `roundStar_curvature` (of `still_metric_curvature` and its components), `roundStar_frequency_ratio` (of the bridge, part (i)), and b and the plane read from `roundStar_turn_constant`. Each an instance of the named general theorem; no claim waits on them (G7). *Freeze:* now, if the controlling session keeps them; otherwise the page's sentence "Further instance statements, not yet written" is withdrawn at the next edition (NR-8 notes it).
- [files] Lean on file: read by program: plan\PROOFS.json ties 46 rows to it at statement level (proved 4, reviewed 42); 55 more at file level only; it is the index home of 72 rows (Proofs/General/PathConstant.lean, Proofs/Instances/RoundStar.lean)
- [files] proof gate: read by program: plan\PROOFS.json at statement level: GENERAL 35, INSTANCE 1, NOT YET THROUGH THE PROOF GATE 10

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by the author's word:** - d1 No Codex on this document: The author (3 December 2026): "Don't use codex for anything." (msg_1119; general relativity is Claude's in the division; Codex is out until 10 December in any case). - d2 Physics first, editing after the first pass: The author (5 December 2026): "I want to focus on physics, not editing." and "I don't want to use tokens on editing yet." (msg_1389). The page's next edition (a1, a2) is prepared, not applied, until the first pass of the index is done or he says otherwise; a3, a4 and c1 run now. - d3 The centre (7.3, item 2): The author (3 December 2026): "You can make a note that we have a manuscript in the works to explain this. We'll release the manuscript in the next 10 days." (msg_1227). - d4 The titles wait on his review of the final set: The author (4 December 2026): "I'll review all final titles once they're all changed." (msg_1361).
- [SPEC, read by program] list (d): d1, d2, d3, d4 (4 items).

### `gr-doc10-causal-boundary` · Document 10: One Causal Boundary for Every Observer Holds Exactly Where the Integral of f · dr Between Them Is Zero

*SPEC:* `docs/gr-doc10-causal-boundary/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* derivation written. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 2 blockers (OBJ:COLLAPSE:COL-10, OBJ:COLLAPSE:TM-3); through unify-gravity.

*Proofs tied to it ([PROOFS]):* 28 at statement level (to state 1, proved 5, reviewed 22); 54 more at file level only (reviewed 54). Gate, statement level: GENERAL 25, NOT YET THROUGH THE PROOF GATE 2, INSTANCE 1.

**(a) Solvable now**

- [SPEC] **(a) Solvable now** (every input on file; the physics items can start now; the page items are prepared now and applied at the page's next edition, which waits on d3): - a1 **(physics, T1) Where P's one-number calculation stops, for an arbitrary distribution** (O1). Source: BEYOND T1.1 (the definition of (β)), T1.5 (its round-class instance), (M2) (that (β) is the step α_i/β_i = 1/f_P), law (T), the rulers by the author's method: the integral of f · dr taken step by step with the arrangement modelled as point amounts whose setup changes at each step (THEORY_COMMON 2a; msg_1228, msg_1229, msg_1244, HINT), with `gr-field-equations` CU1. Derive the share of (β) and the set where it is zero, and say exactly how far the mathematics carries it. Then the light time of (β) near that set, at every zero at which the share is at most linear, as a general statement in place of the check's round-class step. General relativity's premise touched: one number laid over every place (E1). Card c1. - a2 **(physics, T1) The join** (O2). Source: OE-4 (`own_length_and_registration`, in `docs\overlap-edge\derive\OverlapEdge.lean`), CHECK-OVERLAP-EDGE (C6, C7, W7), Document 6, 3.6 (b) to (d), BOUNDARY_DERIVATION's answers of 3 December, msg_43 (HINT; quoted by its archive file at the derivation), msg_179, msg_310, msg_1240, msg_1243. Derive, at the full class, the exact condition under which the own surface and the registration edge are one statement, its case of one point amount, and whether D8 and law (T) supply OE-4's relation there; if nothing beyond OE-4 comes out, say so and place OE-4 (c4). Keep the two surfaces apart in every sentence: no result about one carries to the other without this join. - a3 **(physics, T1) P12** (O3). Source: the bridge (C1 to C10, D3), `carrier_at_place`, `moving_observer_reads`, RULERS_BY_POINT_AMOUNTS T8.1. Derive the conversion of the area of a surface at other places by a motion at the observer's place; with it, (M3), (M6), (M7) in motion lose P12 or state the factor it carries. Card c2. - a4 **(physics, T1) The exponent j** (O4). Source: A3.2, the bridge (B4 to B6), law (T). Derive how a holding acceleration enters an account whose lengths take a factor β ≠ 1; the value of G_i then follows from (M4). Card c3. - a5 **(page) The next edition**: the next-release list NR-1 to NR-10 below, each with its carrier. - a6 **(page) Appendix A gains U7 to U15** (the unfounded objections below), each with its answer and carrier. - a7 **(file) `OWN_BOUNDARY.md`**: a line at its head that points to CHECK-OWNB K1 to K12 and to the page's 3.2 and 3.3 as the corrected statements (REV-DOC8, section 6, item 1). For the controlling session. - a8 **(physics, cite) Document 10's 3.6 for an arrangement that changes in time**: the share of a quantum on its way while the arrangement changes, from OE-2's general form with its exchange term ψ(T_r) − ψ(T_s), without H-W or H-E as premises. Held by `gr-field-equations` (CO3, STUB-AT-ONCE-5) or `gr-doc5-at-once`; this row cites it when it exists. - a9 **(index) The title and the index text** follow the author's choice on `TITLES_FINAL_FOR_AUTHOR.md`, block 14 (F.2, F.3).
- [plan] its entry is made by program from its index row and the SPECs that cite it (12 lines cite it).
- [PROOFS] 4 GENERAL statements proved with no independent review named for them (review owed): `clock_one_iff_fdr_integral_to_infinity_zero`, `same_clock_iff_fdr_integral_zero`, `own_length_surface_equality`, `moving_observer_reads`.
- [PROOFS] 4 GENERAL statements with no section on a physics-proofs page (physics proof owed): `clock_one_iff_fdr_integral_to_infinity_zero`, `lengthOf_between`, `cond_platform_iff`, `same_condition_iff`.
- [PROOFS] 1 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `round_merge`.

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint (0):** none new. Already with the author and cited, not asked again: which surface the words "causal boundary" name (Document 11's NU-9; FOR_CHRIS Part 9.1, item 1), on which his msg_1243 and msg_1407 are on file and N4 is applied (msg_1408: "I think the math has already answered it."); the final title (F.2). REV-DOC8's items for him (the msg_132 quotation kept with its note; the worked example under msg_1284) stand as decided on the page.
- [SPEC, read by program] it declares 0; it waits on no question.

**(c) Lean proofs to write**

- [SPEC] **(c) The Lean to write, in order** (none for the published claims: F10.1 to F10.3 are PROVED, reviewed and public; the instances are reviewed and public; F10.4 has no Lean of its own): - c1 **`one_number_account_stops_on_own_surface`** (a name for the freeze; a1). *Inputs:* the rulers h of the arrangement (on a1's statement of them); law (T); P's own number laid over every place (A3.3 in its one-number form, inside (β) only, named as Einstein's definition, a HYPOTHESIS of the account, never a premise of ours); the clock step (DERIVED). *Output:* the share of (β) is zero exactly on P's own surface, or the exact set a1 gives; with it, the time of (β) without bound there where the share is at most linear. *Pseudo code:* include `CausalBoundary`, `Merge`, `Beyond`; call (M2) with α_i/β_i = 1/f_P; call `own_length_surface_equality`; gap: a1's rulers. *Test:* possible; T1.5 in the round class is an instance (with `Instances` importing only general files); it fails if the share has a zero off the own surface. *Freeze:* not now (a1 first). The exact data will be provided with the output of lean proof `one_number_account_stops_on_own_surface`. - c2 **`moving_observer_area_radius`** (a3). *Inputs:* the bridge's carrier, γ at the observer's place, the surface and its area. *Output:* the factor with which the area radius enters the moving observer's account; with it, P12 discharged in (M3), (M6), (M7). *Pseudo code:* include `Scale`, `Motion`, `Merge`; call `carrier_at_place`, `moving_observer_reads`; gap: a3. *Test:* at γ = 1 it gives the platform's account. *Freeze:* not now. - c3 **`acceleration_in_scaled_account`** (a4). *Output:* the exponent j as a function of A3.2 and the bridge; then G_i from (M4) by substitution. *Freeze:* not now. - c4 **The join** (a2): first the gate's G2: OE-4 `own_length_and_registration` is compiled outside the library and held by `unify-gravity` UG-1; if a2 adds nothing beyond it, c4 is that placement, no new proof. *Freeze:* after a2.
- [PROOFS] to state: `one_causal_boundary_exactly_where_fdr_zero` (card F10 of `docs/gr-doc10-causal-boundary/SPEC.md`).
- [files] Lean on file: read by program: plan\PROOFS.json ties 28 rows to it at statement level (proved 5, reviewed 22, to state 1); 54 more at file level only; it is the index home of 25 rows (Proofs/General/Merge.lean, Proofs/Instances/OwnSurfaces.lean)
- [files] proof gate: read by program: plan\PROOFS.json at statement level: GENERAL 25, INSTANCE 1, NOT YET THROUGH THE PROOF GATE 2

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by the author's word:** - d1 No Codex on this document: The author (3 December 2026): "Don't use codex for anything." (msg_1119; with the division's Claude-only part for general relativity). - d2 The old word for the boundary is never written in our own sentences (msg_1119): "causal boundary", with the observer whose boundary it is. - d3 Physics first, editing after the first pass: The author (5 December 2026): "I want to focus on physics, not editing." and "I don't want to use tokens on editing yet." (msg_1389). The page's next edition (a5, a6) is prepared, not applied, until the first pass of the index is done or he says otherwise; a1 to a4 are physics and run now. - d4 The interior and the centre (NU-7): The author (3 December 2026): "You can make a note that we have a manuscript in the works to explain this. We'll release the manuscript in the next 10 days." (msg_1227). - d5 The smallest transition: The author (3 December 2026): "This is held by granularity and collapse. You can reference these object and say that we will be releasing a manuscript abou them in the near future" (msg_1241).
- [SPEC, read by program] list (d): d1, d2, d3, d4, d5 (5 items).

### `gr-doc11-beyond` · Document 11: A's Time Along a Body Has No Bound Where the Clock Rate Is Zero and Runs the Other Way Past It in Every Continued Account of an Observer in Free Motion

*SPEC:* `docs/gr-doc11-beyond/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* derivation checked. Build status (`plan/BUILD_ORDER.json`): READY.

*Proofs tied to it ([PROOFS]):* 35 at statement level (proved 3, reviewed 32); 41 more at file level only (proved 1, reviewed 40). Gate, statement level: GENERAL 31, SPECIFIC 3, INSTANCE 1.

**(a) Solvable now**

- [SPEC] **(a) Solvable now** (every input on file; every result kept at full strength): - a1 **F2's release texts** are written and independently checked (CHECK-PUBLISHED-F1-F2 5.7); with T.2.1's three new places (the claim box's words and the card: the 5.7 "marks" text applies word for word) and the two lines 5.7 gives no text (HTML 878, 3.7 (iii)'s carrier "own units DEFINITION"; 1170, the row "3.7 Own units … no Lean statement of its own"): texts in 5.7's pattern. They wait on the author's yes for the release (FOR_CHRIS 12.4 item 2), not on a hint. - a2 **Line 2044**: the check T.2.2 names, with DERIVE-UNITS-A2 steps 6 and 7 (T2). - a3 **The general class for 3.7 (ii)'s meeting** (derivation T1): for every arrangement and every free path with e > 0, the condition f(x)²R(x) = e·2G·𝓜_inside(x)/C² met at a finite own time, from `moving_observer_reads`, Document 6, 3.6 (b) and (I4); the round still shell then an instance. Where R and 𝓜_inside need the rulers of an arrangement that is not round, say how far `gr-field-equations`' c5 carries it. - a4 **msg_629's premise, with msg_631 and msg_969** (derivation T1; THEORY_COMMON 2a: answered on file, never asked again): with the boundary read by each frame (each observer's own surface, `own_length_surface_of_every_observer`; the continuously updated frame, 3.8), along an outgoing quantum's path, whether it passes the own surface of each observer it is with and whether that surface recedes ("you never reach it"); then 7.4, al-7 states what the mathematics gives with the premise he named. What 3.9 (viii), (xii) to (xiv) carry at Z stays as it is: Z is not that surface (3.1 (iii)). - a5 **NU-13 for N bodies of arbitrary shape** (derivation T1, then T2): one source and one exterior leave more than one continuation past a regular zero, for every exterior of the class, on 3.9's hypotheses, from `isotropic_profile_deformation` (the construction needs no roundness, 3.9 (xi)) and PAST_ZERO PZ-5, PZ-13, GAP-PZ-2. - a6 **NU-3, A's own surface against Z for an arbitrary distribution:** cs-1's integrals in the general case, once `gr-field-equations`' c5 (Document 6's NU-1 by the author's method) gives the area radius on the rulers. Where (β) stops for an arbitrary distribution (cs-2's general statement) is proposed for `gr-doc10-causal-boundary` (its O1, a1, c1: the causal boundary's general statement, with BEYOND T1.5 as its round-class instance): cited, never held twice. - a7 **NU-4, NU-6, NU-7, NU-14 for rulers that are not flat, and NU-15's transport and share on reaching a platform** (Document 6, 3.6): derivations, each saying where it stops; a detector's response stays UNTRACED (P24). - a8 **NU-1 and NU-5** (R_V = 0 and the regional law past Z with the amount the family reads there): a derivation task. Where it stops on file, exactly: A3.2 converts the readings of observers on platforms, and none can be on a platform past Z (E3, part 4); what it needs first is the moving form of A3.3 written with no platform at the place (NU-5). - a9 **The plan rows:** `plan\PROOFS.json` ties no statement to this id; T.3's gate table gives the names (the generator's). - a10 **Physics proofs** (T6) for `PastZero.lean` to `PastZero5.lean`, one per statement the page cites (G9), from 7.1's bare bones and the checks. - a11 **`BEYOND_GENERAL.md`** brought to its checked state (C1 to C17), or the page named in it as the carrier of the corrected text. - a12 **The working title** of F.2 to the author with the reframed titles (TITLES_FINAL item 15 lacks v2.25.0's "Every").
- [plan] its entry is made by program from its index row and the SPECs that cite it (8 lines cite it).
- [PROOFS] 2 GENERAL statements proved with no independent review named for them (review owed): `residue_same_along_zero_set`, `own_length_surface_equality`.
- [PROOFS] 11 GENERAL statements with no section on a physics-proofs page (physics proof owed): `signed_count_crossing`, `signed_count_falling`, `signed_count_rising`, `time_without_bound_after`, `value_taken_after`, `value_taken_before`, `relay_endpoint`, `inward_path_sharp`, `regional_amounts_general`, `stationary_no_first_return`, `two_readings_native`.

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint (0).** Nothing here waits on a hint. Already with the author, cited, not asked again: the F2 release texts (FOR_CHRIS 12.4 item 2); the flagged classes of 7.2 and Worked Example I by name (FOR_CHRIS 9.2 item 1); the alarm on msg_629 (FOR_CHRIS 9.1 item 1) and which surface "causal boundary" names (NU-9; `gr-doc10-causal-boundary`; `cosmo-registered-edge` reports it "not raised again"); the reframed titles. msg_629's "one of our premises" is answered on file (msg_631, msg_969): a4.
- [SPEC, read by program] it declares 0; it waits on no question.

**(c) Lean proofs to write**

- [SPEC] **(c) The Lean to write, in order** (Part I root `LEAN\gemini\`; one writer): - c1 **R17-03**, `Beyond.lean`, section `ZeroSet`: the added theorem beside `residue_same_along_zero_set` (with R17-03 (b), R17-04), text in `GR\reviews\REV-17_CORRECTIONS.md` from line 102, compiled by REV-17 (exit 0, three standard axioms). *Inputs, output:* as there. *Test:* builds; F11.10's pill then drops REVIEW PENDING. *Freeze:* now. - c2 **3.7's carriers for the F2 texts:** `step7_neither_gives_nor_excludes`, `cross_make_ratio_continuous_along_path`, `marking_member` (CHECK-PUBLISHED-F1-F2's own Lean, GENERAL, exit 0; file sha256 3c18068075b3954e48209c1425592233321dce8f6a232608cdcba7dedf415556). *Inputs:* every real normed space of places, every arrangement through f, every make meeting its balance, every positive ratio ρ, every differentiable σ. *Output:* a model each way for ONE-RATE; no jump of a cross-make reading along a continuous path at places of platforms; a member that marks any given surface. *Pseudo code:* include Mathlib and `Proofs.General.Clock` (as the check's file does); the check's own steps; no gap. *Test:* builds; each is a member-of-class statement with its member. *Freeze:* now; the holder of step 7 is `units-distance-velocity`, this row calls it. Card goes to the library edition, not re-proved by either row. - c3 **The general statements with no Lean of their own** (the page's section 5 list): 3.3 (iii) (C's account through Z: the unique solution of the straightest-path equations through Z, on HC, HP); 3.6 (iii); nothing passes Z inward along the reversed continuation; in 3.9, the chart of (ii), "not relabelings" of (iv), the integral of f · dr between two members in (vi), the source marks of (vii), the reversed half of (xiii) and one direction on each connected piece of Z where dF ≠ 0. *Freeze:* where a check's own Lean holds it, now (placing); else after its written derivation is checked. The sphere and torus of (x), the sampled members of (xi) and the paths through (xiv)'s event are particular: no Lean (G3, G7). - c4 **a5's general counterexample.** Not freezable: derivation first; the exact data will be provided with the output of lean proof `continuations_not_unique_general` (name proposed). - c5 **a3's general class.** Not freezable: derivation first; the exact data will be provided with the output of lean proof `free_path_meets_own_surface` (name proposed). - c6 **NU-6**, the residue where dF = 0. Not freezable: derivation first.
- [files] Lean on file: read by program: 82 declarations named in its SPEC's gate tables are on file; modules or files named and on file: General/Beyond.lean, General/PastZero.lean, PastZero5.lean, General/PastZero5.lean, Instances/BeyondExamples.lean; plan\PROOFS.json ties 35 rows to it at statement level (proved 3, reviewed 32); 41 more at file level only; it is the index home of 61 rows (Proofs/General/Beyond.lean, Proofs/Instances/BeyondExamples.lean)
- [files] proof gate: read by program: its SPEC's gate tables give GENERAL 41, INSTANCE 10, SPECIFIC 19, TEXTBOOK CASE 12 (names on file with a verdict; TR\docs\gr-doc11-beyond\SPEC.md); plan\PROOFS.json at statement level: GENERAL 31, INSTANCE 1, SPECIFIC 3

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by the author's word:** - d1 Editing until the first pass of every document. The author (5 December 2026): "I want to focus on physics, not editing. This is a standing rule until we finish the first pass of all our docs." (msg_1389). Held: N5, N7, N9 to N11 below, the comment-only Lean corrections (R16-50; REV-17's comment-only items), and the title change. Not held: N1 to N3, which narrow a published premise (physics) and wait on his yes. - d2 Paper 1's constructs (the photon's own frame and scale; the older page "What Comes After Forever?", which STAYS, MOVED-AUDIT row 6). The author (25 November 2026): "Ignore paper number 1. Please make a note somewhere so we stop referring to it. Paper #1 has errors." (msg_628). Lifted, so no one holds it again: msg_1401's hold on Example II, by msg_1429 ("yes").
- [SPEC, read by program] list (d): d1, d2 (2 items).

### `gr-doc12-real-systems` · Document 12: None of Nine Real Systems Meets the Two Requirements, and with Every Rulers Computed, Mercury and Cassini Exclude the One Fixed Number in Every Observer's Law

*SPEC:* `docs/gr-doc12-real-systems/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* derivation checked. Build status (`plan/BUILD_ORDER.json`): READY.

*Proofs tied to it ([PROOFS]):* 38 at statement level (proved 18, reviewed 20); 100 more at file level only (proved 100). Gate, statement level: GENERAL 33, INSTANCE 4, NOT YET THROUGH THE PROOF GATE 1.

**(a) Solvable now**

- [SPEC] **(a) Solvable now** (every input on file, or its holder named; every result kept at full strength; the page items are prepared now and applied at the next release, d1): - a1 **(page) The status words** (O1; N1, N2, N4): each pill brought to the public files and to LEAN-FIX-16-17 (PROVED, REV-16, its corrections applied but R16-32); the key's two "to come" entries dropped; Appendix C gains the cards of `RulersAll.lean`, `RealSystems.lean` and `path_constant_of_symmetry`; the card's status line at both addresses. - a2 **(page) The stale holder** (O2; N3): Document 7, 5.2, published with its check. - a3 **(physics, T1) R-b for every slope** (O3): for slopes at or above 753780.3 at these K, the class condition Y > u fails at 1.6 R_S, so no ray of such a rulers has its closest approach there and R3 says nothing; derive whether Mercury's orbit alone (R2, whose rulers stay positive across the orbit for every slope below 1/u_p, u_p = 3.209984029202732749 × 10⁻⁸) or R-a's coefficient (R1) carries the miss for those slopes. If it does, the seven sentences of N5 stand as written and gain a carrier (with c7); if not, each states the class, told in so many words. Never narrowed before this is tried. - a4 **(page, cite) The rulers of an arrangement that is not round** (O4; N6): NU-1 to NU-3 and their B.2 rows say what is on file: the bridge fixes the change of the rulers between every two observers; the platforms' own rods for a body that turns or is flattened, or for bodies of comparable amounts, are a derivation by the author's method (msg_1228, msg_1244), held by `gr-field-equations` CU1. - a5 **(physics, T1, after CO3 and CU1) PSR B1913+16 from the conservation laws**, an instance of NU-2's general statement for N bodies of comparable amounts (held by `gr-field-equations`): the turn of the periastron, the Einstein delay and the decay of the orbit, with the variable and with the fixed number, against V21 (E5 of physics item 8); Sirius A and B and PSR J0740+6620's binary are further instances. - a6 **(physics, T1, after CU1 and CO3) G12.1 to G12.3 for an arrangement that is not round and not still**, so that the round still setting becomes an instance (closes B-1's specific case whatever his answer). - a7 **(computation, Claude) NU-7:** the NICER pulse profiles of PSR J0030+0451 and PSR J0740+6620 read with the fixed number's clock rate and paths (REAL_SYSTEMS 13, item 4: "the repository of the fast pulse-profile calculation could run it"), and J0740+6620's timing value of the amount with the light time's coefficient G𝓜/C³ in place of 2G𝓜/C³. The decision to spend the computation is the controlling session's. - a8 **(sources) NU-6 and NU-8:** the turning of Sirius B, 4U 1820−30 and EXO 0748−676; whether the ranging data to Mercury and Cassini's Doppler data are public in a form that can be read with the fixed number's paths, and, if so, with the impact of each ray (physics item 8, E4). - a9 **(physics, T1) NU-3 and the grid figures** (O5; N7): the light time between the parts where a path outside the content carries it (the round instance gives it exactly there: Document 9, 3.5 (iv), with the turn constant); the share for a diameter through the content waits on d3. Where no exact calculation is on file, the grid figures leave the displayed numbers (msg_1196 item 5); requirement (ii)'s failure is unchanged (it rests only on a moving part). - a10 **(physics, T1) NU-5:** sharper bounds or a rulers that meets both: the bounds reach 0.50 of R_M and 0.785 of the rays' part from k in the tests (7.3, NU-5); whether some rulers above the K limits lets the fixed number meet Mercury and Cassini together. - a11 **(Lean, after c1)** the worst-case and photosphere rows as Lean statements (c4). - a12 **(precision) One stored value per threshold:** the R-a threshold is stored as 227.779206780845 (`rall4`, the lower end of the last bracket), 227.77920680673 (CHECK-RALL) and 227.779206806848 (REV-16); R-b's as 20.474659761776 and 20.4746597617854. Name the stored value, its computation and its uncertainty in the derivation (item 11 of the physics instructions: one stored full value); every displayed K is below all of them. - a13 **(file) The validation file's framing** (O10): line 7 states the conservation derivation "gives the same figure"; the text for the next release of the site files says what Document 12's 3.4 carries (the redshift cannot tell the fixed number from the variable; agreement is not a result) and links it.
- [plan] its entry is made by program from its index row and the SPECs that cite it (3 lines cite it).
- [PROOFS] 15 GENERAL statements proved with no independent review named for them (review owed): `same_clock_iff_fdr_integral_zero`, `energyFactor_facts`, `light_time_coefficient_every_rulers`, `light_turn_bound_slope_le_minus_one`, `light_turn_bound_slope_le_minus_one_inverse_exists`, `light_turn_enclosure`, `light_turn_enclosure_inverse_exists`, `light_turn_enclosure_variable`, `light_turn_enclosure_variable_inverse_exists`, `light_turn_inverse_exists`, `light_turn_representation`, `orbitE_divided_difference_bounds`, and 3 more (PROOFS.json, filter by id).
- [PROOFS] 6 GENERAL statements with no section on a physics-proofs page (physics proof owed): `energyFactor_facts`, `light_turn_bound_slope_le_minus_one_inverse_exists`, `light_turn_enclosure_inverse_exists`, `light_turn_enclosure_variable_inverse_exists`, `light_turn_inverse_exists`, `orbitE_divided_difference_bounds`.
- [PROOFS] 1 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `energyFactor_zero`.

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint (0).** B-1 is told, not asked, under "For the author": a6 closes it. *[SERIES-ALIGN-14 (queue C14-3, the project manager's decision of 6 December 2026, 03:25 PST): before this pass this list held one item, B-1, a question for the author, given in full under "For the author"; it is told there now, and this list holds none.]* Already with him and cited, not asked again: the nine worked examples by name (FOR_CHRIS 9.2, item 1); the title's reading and "R4's line" (9.6, items 2, 3); S2's word (9.2, item 2); R16-32 (answered yes, msg_1387). Answered on file and applied: the placement of Documents 9 and 12 (msg_1354; `04_QUESTIONS_FOR_CHRIS.md` B1 still lists it); the lead reading of Cassini (msg_1330: "Let's use the reading which is stronger for us and more in line with what the math says"; the page leads with R-b and states R-a beside it).
- [SPEC, read by program] it declares 0; it waits on no question.

**(c) Lean proofs to write**

- [SPEC] **(c) The Lean to write, in order** (Part I root `LEAN\gemini\`; one writer; none for the published claims, which are PROVED and public): - c1 **`family_turn_certified`** (name proposed; O8). *Inputs:* the nominal data as exact rationals; every γ₁ in (−1, g_c] for each of the four g_c of the file. *Output:* the family's turn per century at most each stated T, so that `mercury_cassini_every_bounded_rulers` holds with no NUMERICAL hypothesis. *Pseudo code:* the integrand rises with γ₁ on [−1, 13/10] (REV-16 MC2, on paper: to prove); an enclosure of the periodic integral at g_c with a proved error bound (MC2 used the midpoint sum with Trefethen and Weideman's bound; gap: certified quadrature is not in the library). *Test:* the instance's hypotheses discharged; it fails if any T is below the enclosure. *Freeze:* now (the statement is the four hypotheses as written). - c2 **R16-32** (`RealSystems.lean`, docstring; COMMENT ONLY): "by exactly these four hypotheses." becomes "by these four hypotheses, and by the further differences listed in the last paragraph below." His yes, msg_1387; applied after the first pass (d1). - c3 **The module text** of `RealSystems.lean`: "whose physics proof, to come, is `Proofs/General/RulersAll.md`" (public); COMMENT ONLY; d1. - c4 **The worst-case and photosphere rows** (a11). REV-16 MC2: four of the six rows close with the same lemmas, new literals and one NUMERICAL hypothesis each; the photosphere's 12.2 closes only at the metre's C (or at 12.1); the worst case's 13.2 at the derivation's corner (12.9 for every b_min in [1.55, 1.65] R_S). *Freeze:* after c1. - c5 **G12.1 to G12.3 for an arrangement that is not round and not still** (a6). Not freezable: the exact data will be provided with the output of lean proof `rulers_all_every_arrangement` (name proposed). - c6 **PSR B1913+16** (a5). Not freezable: after `gr-field-equations`' CO3 and CU1 Lean. - c7 **R-b for every slope** (a3). Not freezable: derivation first; a statement beside `mercury_cassini_every_bounded_rulers`.
- [files] Lean on file: read by program: 40 declarations named in its SPEC's gate tables are on file; modules or files named and on file: General/RulersAll.lean, Instances/RealSystems.lean; plan\PROOFS.json ties 38 rows to it at statement level (proved 18, reviewed 20); 100 more at file level only; it is the index home of 118 rows (Proofs/General/RulersAll.lean, Proofs/Instances/RealSystems.lean)
- [files] proof gate: read by program: its SPEC's gate tables give GENERAL 21, INSTANCE 4 (names on file with a verdict; TR\docs\gr-doc12-real-systems\SPEC.md); names in a gate-table row whose verdicts the program cannot assign one by one: light_time_coefficient_every_rulers, light_turn_representation_every_clock, light_turn_representation, light_turn_inverse_exists, light_turn_enclosure_inverse_exists, light_turn_bound_slope_le_minus_one_inverse_exists, light_turn_enclosure, light_turn_bound_slope_le_minus_one, light_turn_enclosure_v; plan\PROOFS.json at statement level: GENERAL 33, INSTANCE 4, NOT YET THROUGH THE PROOF GATE 1

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by the author's word:** - d1 Editing until the first pass of every document. The author (5 December 2026): "I want to focus on physics, not editing. This is a standing rule until we finish the first pass of all our docs." (msg_1389). Held: N1 to N4, N6, N8 to N10, c2, c3. Not held: N5 and N7, which carry or narrow a published result (physics); each waits on its derivation (a3, a9) and on his yes. - d2 No Codex on this document. The author (3 December 2026): "Don't use codex for anything." (msg_1119). c1 is pure mathematics, but on a general-relativity page: Claude. - d3 The centre of a body. The author (3 December 2026): "You can make a note that we have a manuscript in the works to explain this. We'll release the manuscript in the next 10 days." (msg_1227). The light time along a diameter through a body's content passes the centre: that part of NU-3 waits on the manuscript.
- [SPEC, read by program] list (d): d1, d2, d3 (3 items).

### `gr-benchmark` · Benchmarking (NICER)

*SPEC:* `docs/gr-benchmark/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): READY.

*Proofs tied to it ([PROOFS]):* 2 at statement level (proved 1, reviewed 1); 121 more at file level only (proved 2, reviewed 119). Gate, statement level: GENERAL 1, NOT YET THROUGH THE PROOF GATE 1.

**(a) Solvable now**

- [SPEC] **(a) Solvable now** (for the page's next release; every result at full strength): - a1 **The light-path sentence.** The page: "the step from those paths to this constant, for a round star that does not spin, is not yet written out". Document 9 writes it (GO-1, public with its physics proof): the page cites it. This is the item the v2.24.0 run named for "the NICER page's sentence on the light paths, once Document 7 carries it" (Document 9's working folder is `doc7`). - a2 **The clock rate, the rulers and light's speed** are cited on the page as "labelled DERIVED in the author's second paper (... draft v0.46)". The second paper is HINT until derived here (THEORY_COMMON 2a); Document 9 derives them for a round still star as worked examples of Document 6: the page cites Document 9. - a3 **The superposition paragraph:** "Lean statement to come: Lean proof to come: General/Clock.lean" now has its Lean, `superposition_and_point_amount`, with `hrep` named; the uniqueness and existence stay to come (T.2.4). - a4 **The source of the repository's value of the Sun's G𝓜, with the clock it was read on:** read in the repository at commit 3f5dc29 and at the source it cites (a source task, Claude). - a5 **The validation file's framing** (line 7: "by Section 4 the conservation derivation gives the same figure", the second paper v1.0.0's words): agreement is never a result (PHYSICS_RULES item 8); its framing goes with Document 12 (`plan\DOCUMENTS.json`, this id), to be placed with that row. - a6 **This row's index text** (F.2), with the reframed titles, for his review.
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "yes".
- [PROOFS] 1 GENERAL statements with no section on a physics-proofs page (physics proof owed): `superposition_and_point_amount`.
- [PROOFS] 1 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `roundStar_own_lengths_along_path`.

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint:** 0. T.2.2 is decided as physics by Document 9; the repository's wording is listed for the controlling session.
- [SPEC, read by program] it declares 0; it waits on no question.
- [02a] Question 7 [DECISION] Index placement of the run's documents (Part I, Part IX). (A1; the same question as D-H4, which asks it for Documents 5, 10, 11 and 12 as numbered items or secondary documents under items 1 and 2.) Blocks: `gr-definition`, `gr-field-equations`, `gr-compared-einsteins-definition`, `gr-compared-our-definition`, `gr-benchmark`, `cosmology-list`. [= 04 B1 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 58), by the crosswalk of plan/02_MAP.md]
- [02a] Question 8 [DECISION] Part I and Part XI: your Q7, restated in full. (D-H2) Blocks: `gr-definition`, `gr-field-equations`, `gr-benchmark`, `lib-lean`.
- [join, 4 December; superseded by its SPEC's list (b)] nothing for the index; Document 9 (RoundStar instance) runs in the v2.24.0 run.

**(c) Lean proofs to write**

- [SPEC] **(c) The Lean to write:** 0 of its own (T.2.1 and T.2.4 are `gr-field-equations`' cards; T.2.3 is `gr-doc9-round-star`'s).
- [join] Lean missing: physics proofs for PathConstant and RoundStar. [D]
- [files] Lean on file: read by program: plan\PROOFS.json ties 2 rows to it at statement level (proved 1, reviewed 1); 121 more at file level only
- [files] proof gate: read by program: plan\PROOFS.json at statement level: GENERAL 1, NOT YET THROUGH THE PROOF GATE 1
- [join, 4 December] proof gate: PathConstant GENERAL by brief, under REV-14; RoundStar in instance form, building. [D]

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by the author's word:** - d1 The template form for this row: a link line. The author (4 December 2026): "Benchmarking: The field equations in (2) were used in a sample Nicely NASA calculation (just link to the GitHub page)." (msg_1326).
- [SPEC, read by program] list (d): d1 (1 item).

## Part II · The link between the wave function, curvature, general relativity and the forces (overlaps)

### `wf-curvature` · The curvature, derived from the mathematical definition of curvature on M3,1

*SPEC:* `docs/wf-curvature/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 1 blocker (OBJ:GEOMETRY:GEO-X-14).

*Proofs tied to it ([PROOFS]):* 15 at statement level (to state 3, proved 2, reviewed 10); 195 more at file level only (proved 54, reviewed 141). Gate, statement level: GENERAL 11, NOT YET THROUGH THE PROOF GATE 4.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (4).** a1 Sections 2, 3, 4, 5, 6 for points 2.1 to 2.3 and 2.5, from reviewed Lean and Document 6's text. a2 DERIVE-WAVE-READING (T1) for W1, then its CHECK (T2): inputs on file (II-R and U.2 as roadmap, U.2's "General static geometry" line (U6) as an assistant's line to be traced, A3.2, SA-4, GRN-26). a3 Section 7.3's list of common specific cases. a4 The block on established physics.
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "in part". The surveys' views: A: cannot start: waits on A2 (the second paper's two sections as starting hints); D: can start for arrangements that do not change in time (Lean, physics proofs and Document 6's derivation on file); for those that change in time, only what is not yet understood (row T); F: can start without a hint: Sections 1 to 6; the general wave reading as new mathematics with its card; a physics proof beside CurvatureAlongPaths; carry the NU-1 / msg_1228 alarm into Section 7, not decide it.
- [PROOFS] 1 GENERAL statements proved with no independent review named for them (review owed): `conserved_iff_ricci_totals`.
- [PROOFS] 3 GENERAL statements with no section on a physics-proofs page (physics proof owed): `conserved_iff_ricci_totals`, `laplacian_divergence_form`, `ray_frequency_from_crests`.
- [PROOFS] 1 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `Riem_static`.

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint (1).** b1 The lengths that the platforms' own rulers read between places for an arrangement that is not round, and so the values of the curvature for a given such arrangement. It stops at Document 6 NU-1 and BRIDGE_PROOF §9 item 1. Question: see "For the author".
- [SPEC, read by program] it declares 1; it waits on b1.
- [02a] Question 9 [DECISION] The second paper and Part II, items 1 and 2. (A2) Blocks: `wf-curvature`, `wf-born-rule`. [= 04 B9 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 81), by the crosswalk of plan/02_MAP.md]
- [02a] Question 10 [DECISION] Part II, 1 to 3 and 5: is the earlier main manuscript a source or only a hint? (D-H3) Blocks: `wf-curvature`, `wf-born-rule`, `force-gravity-overlap`, `geometry-where-when-what`. [= 04 B10 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 83), by the crosswalk of plan/02_MAP.md]
- [plan, by program] waits on: b1 (its SPEC's list (b), with the join's waits that name an index id).
- [join, 4 December; superseded by its SPEC's list (b)] A2 by Survey A's reading (THEORY_COMMON section 2 already labels the second paper's results HINT or IMPORT until derived here) | arrangements that change in time: a derivation (LEAN-OPEN row T) | the NU-1 / msg_1228 alarm, carried and not decided.

**(c) Lean proofs to write**

- [SPEC] **(c) Lean to write, in order (3).** W1 `curvature_read_by_waves`: frozen after DERIVE and CHECK (its form above can be frozen then; HW-1 and HW-2 stay in it unless DERIVE derives them). W2: not written unless a claim is added (G7). WT: cannot be frozen now (waits on A5:12, NU-4, row T). Owed elsewhere, not by this document: LO-17 (the definitions out of `Proofs.KnownFalse`); the review of CurvatureAlongPaths' steps (LEAN-OPEN §4.1).
- [PROOFS] to state: `curvature_read_by_waves` (card W1 of `docs/wf-curvature/SPEC.md`).
- [PROOFS] to state: `W2` (card W2 of `docs/wf-curvature/SPEC.md`).
- [PROOFS] to state: `WT` (card WT of `docs/wf-curvature/SPEC.md`).
- [join] Lean missing: the wave-reading step; arrangements that change in time (LEAN-OPEN row T); the time-and-place cross term; the move of the definitions (LO-17). [D, F]
- [files] Lean on file: read by program: plan\PROOFS.json ties 15 rows to it at statement level (proved 2, reviewed 10, to state 3); 195 more at file level only
- [files] proof gate: read by program: plan\PROOFS.json at statement level: GENERAL 11, NOT YET THROUGH THE PROOF GATE 4
- [join, 4 December] proof gate: GENERAL for arrangements that do not change in time (REV-9); Gemini files never checked. [D, F]

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by the author's word (4).** d1 Curvature of the internal spaces: the author (30 November 2026, msg_888): "curvature is a function of m3,1 not m3,m1,<internal spaces>"; (3 December 2026, msg_1223) "It's just the mathematical definition of curvature on m3,1." d2 Worked examples with numbers (II-R's integration between named places): the author (3 December 2026, msg_1184, in PROOF_GATE): "My expectation is we will ONLY include specific toy calculations of worked examples once the thoery is completed." d3 Where a potential energy's rest-energy equivalent sits: msg_1214 (3 December 2026), quoted in 3.5. d4 The rulers at the centre of a body: the author (3 December 2026, msg_1227): "You can make a note that we have a manuscript in the works to explain this. We'll release the manuscript in the next 10 days."
- [SPEC, read by program] list (d): d1, d2, d3, d4 (4 items; it declares 4).

### `wf-born-rule` · The probability as the square of the wave function, from the Collapse and M3,1

*SPEC:* `docs/wf-born-rule/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* derivation corrected after its check. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 3 blockers (OBJ:GRANULARITY:GRN-2, OBJ:GRANULARITY:GRN-OPT, GAP-KEY:Q04:A4).

*Proofs tied to it ([PROOFS]):* 55 at statement level (to state 6, frozen 1, proved 46, reviewed 1, set aside 1); 141 more at file level only (proved 138, set aside 3). Gate, statement level: NOT YET THROUGH THE PROOF GATE 49, FIRST VERDICT ONLY 3, GENERAL 2, SPECIFIC 1.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (10):** C1, C2, C3, C5; C4's statement; C6's statement with ACTION-AT-PLACE named; DERIVE-ODDS; DERIVE-SQ (E1 to E9 under B24's exact motion, which would put B24's premises in place of the IMPORT LT-P16 for a free body); the physics derivations for the cited general Lean and for C1 to C6; the gate verdicts below as the audit's input.
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "in part". The surveys' views: A: cannot start: A2; D: waits on D-H3 and on the gate audit; F: Sections 2 and 3 for the M3,1 square can start (E1 to E9 and E10, labels as on file; then the Collapse's share and the join, exactly as far as ODDS-JOIN goes); F1 shapes the final framing but does not block the mathematics.
- [PROOFS] 1 statements frozen, proof not yet written: `ChanceRule_goal`.
- [PROOFS] 1 GENERAL statements proved with no independent review named for them (review owed): `additive_unit_interval_linear`.
- [PROOFS] 1 GENERAL statements with no section on a physics-proofs page (physics proof owed): `additive_unit_interval_linear`.
- [PROOFS] 45 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `AA_1_4_i`, `AA_1_4_ii`, `AA_2_10`, `AA_2_11`, `AA_2_12`, `AA_2_2`, `AA_2_3`, `AA_3_2_i`, `AA_3_7`, `AA_4_1`, `AA_4_2`, `AA_4_3`, and 33 more (PROOFS.json, filter by id).

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint (1):** the wave's motion in M3,1 between collapses, free and beside other bodies. It carries LT-P16 (IMPORT) and decides P-WAVE-KEPT; it stops at AP1 ("Not built"), CurvedOdds D.2, II-P Appendix D row 4 and B24 §6. Its question is A4 of the author's list, restated under "For the author".
- [SPEC, read by program] it declares 1; it waits on A4 (= 04 A4 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 22)).
- [02a] Question 9 [DECISION] The second paper and Part II, items 1 and 2. (A2) Blocks: `wf-curvature`, `wf-born-rule`. [= 04 B9 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 81), by the crosswalk of plan/02_MAP.md]
- [02a] Question 10 [DECISION] Part II, 1 to 3 and 5: is the earlier main manuscript a source or only a hint? (D-H3) Blocks: `wf-curvature`, `wf-born-rule`, `force-gravity-overlap`, `geometry-where-when-what`. [= 04 B10 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 83), by the crosswalk of plan/02_MAP.md]
- [02a] Question 11 [HINT] Part II, 2: which curved space makes the collapse more likely? (F1) Blocks: `wf-born-rule`, `force-gravity-overlap`, `force-electrostatic-overlap`, `object-collapse`. [= 04 A3 (ANSWERED; plan\04_QUESTIONS_FOR_CHRIS.md line 19), by the crosswalk of plan/02_MAP.md]
- [02a] Question 12 [HINT] Part II, 2 and Part IV, 19: is the wave's motion in M3,1 between collapses to be derived, or anchored on observations? (F2) Blocks: `wf-born-rule`, `object-geometry`, `particle-standing-waves`. [= 04 A4 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 22), by the crosswalk of plan/02_MAP.md]
- [plan, by program] waits on: A4 (04 A4 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 22)) (its SPEC's list (b), with the join's waits that name an index id).
- [join, 4 December; superseded by its SPEC's list (b)] the mathematics of Sections 2 and 3 can start (F) | the Lean side: D-H3 and the gate audit (D) | the free-evolution premise: F2 | A2 by Survey A's reading.

**(c) Lean proofs to write**

- [SPEC] **(c) Lean to write, in order (6):** C1, C2, C5, C3 (frozen now); C6 (frozen with ACTION-AT-PLACE named; root by B10 or a mirror); C4 (frozen now; long).
- [PROOFS] to state: `chanceCertain_of_merge_sumOne` (card C5 of `docs/wf-born-rule/SPEC.md`).
- [PROOFS] to state: `odds_from_local_rulers` (card C2 of `docs/wf-born-rule/SPEC.md`).
- [PROOFS] to state: `odds_join_iff_filtered` (card C3 of `docs/wf-born-rule/SPEC.md`).
- [PROOFS] to state: `odds_strictMono_general` (card C1 of `docs/wf-born-rule/SPEC.md`).
- [PROOFS] to state: `regionAction_of_actionAtPlace` (card C6 of `docs/wf-born-rule/SPEC.md`).
- [PROOFS] to state: `square_from_local_conserved_volume` (card C4 of `docs/wf-born-rule/SPEC.md`).
- [join] Lean missing: E1 to E9; E10 with REGION-ACTION; the statement from the Collapse and M3,1; physics proofs. [D, F]
- [files] Lean on file: read by program: plan\PROOFS.json ties 55 rows to it at statement level (frozen 1, proved 46, reviewed 1, set aside 1, to state 6); 141 more at file level only
- [files] proof gate: read by program: plan\PROOFS.json at statement level: FIRST VERDICT ONLY 3, GENERAL 2, NOT YET THROUGH THE PROOF GATE 49, SPECIFIC 1
- [join, 4 December] proof gate: never checked against the gate [D]

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by the author's word (5):** the Collapse's workings (1 December 2026: "How collapse works is out of scope of this document"); which curvature (4 December 2026: "The higher the curvature, the more likely the collapse. We've already discussed this."); outcomes of more than one unit (1 December 2026: "mark anything related to N5 as not solvable until de have fully defined N5"); approximations (3 December 2026: "'First order' and 'second order' imply approximations. They need to be replaced with the general calculation."), which keeps ODDS-5 out; the first paper (standing note, 25 November 2026).
- [SPEC, read by program] list (d): d1, d2, d3, d4, d5 (5 items; it declares 5; numbered by position, the SPEC writes no labels).
- [PROOFS] set aside: `FibreData_goal`.
- [holds, text match] "How collapse works is out of scope of this document": the document may not derive the collapse's workings (msg_955)

### `force-gravity-overlap` · How gravity flows naturally from the overlap

*SPEC:* `docs/force-gravity-overlap/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 2 blockers (OBJ:COLLAPSE:M-6, OBJ:COLLAPSE:TM-5).

*Proofs tied to it ([PROOFS]):* 40 at statement level (to state 6, proved 27, reviewed 7); 111 more at file level only (frozen 2, proved 109). Gate, statement level: NOT YET THROUGH THE PROOF GATE 26, GENERAL 7, FIRST VERDICT ONLY 6, SPECIFIC 1.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (8).** a1 Sections 1 to 3 and 6 for 2.1 to 2.3, 2.5, 2.6 from on-file Lean and Document 6's text. a2 DERIVE-OFFSET (T1) for F-2, then CHECK (T2); one physics derivation each for F-2, C2 and F-5. a3 The call chain C2 (check `joinedRods (1/f) n = heldMetric (f²) n` and the types). a4 Replace ODDS-5's input `hlog` (the gravity paper's premise 3) by `clockStep_from_conservation`, and check that its g (= f·w) and the limit −g are Document 6's −a read on the platform's own rulers. a5 DERIVE-ACC: P-LOCAL-READ from A3.2 (a reading belongs to the observer who makes it); P-SPREAD-TICK as the constraint that the offset route give Document 6's −a (the author, 1 December 2026: "Treat the force as a constraint."); P-TICK2 from registry 2.3 with A3.4, as far as the mathematics goes; the exact difference at finite spread stated, not hidden. a6 The block on established physics. a7 Stubs where the SPECIFIC Lean leaves the document (gate point 9). a8 Independent reviews of the called Lean still "PROVED, review pending" (CurvedOdds' general theorems, OddsForm, OddsJoin, `filtered_mean`) and their physics derivations (CurvedOdds has none).
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "in part". The surveys' views: A: no page derives a force from an overlap; Survey F's region decides the inputs; D: waits on D-H3 and on the gate audit; E: can start: F-1 v0.1 is the starting text, if the document states the gap exactly ('no theorem from an overlap of two waves to the clock rate f yet'); ordering is the author's: Part I comes first in the index.
- [PROOFS] 26 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `function_keeps_count`, `bodyForce_bound`, `acceleration_candidate_held_eq_hold`, `centre_eq_odds_mean`, `curved_odds_gt_flat`, `curved_odds_strictMono`, `curved_region_odds_gt_flat`, `held_odds_eq_clock_odds`, `held_rulers_favour_slower_clock`, `hold_of_clock_step`, `iso_on_local_rulers`, `no_curvature_no_offset`, and 14 more (PROOFS.json, filter by id).

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint (3).** b1 Which quantity the overlap is, so that a theorem overlap → f can be stated (stops: FIELDS.md T-30 "'The overlap' has no definition in math yet"; WHO_HOLDS_WHAT item 22, "Its mathematics is still to define"; the memory note of 2 December, line 38). b2 How one collapse's outcome enters the motion carried to the next (stops: Collapse M-6 NOT FIXED; ODDS_CurvedOdds §6 item 1, "Nothing on file derives that successive collapses add offsets as second differences of the position per tick."). b3 Whether this document derives L1 (H-P) from the waves (stops: Document 6, 7.5, L1 HINT; FIELDS.md link 3, "no theorem computes f, B or w from an overlap of two waves"). Each question in full under "For the author".
- [SPEC, read by program] it declares 3; it waits on b1, b2, b3.
- [02a] Question 10 [DECISION] Part II, 1 to 3 and 5: is the earlier main manuscript a source or only a hint? (D-H3) Blocks: `wf-curvature`, `wf-born-rule`, `force-gravity-overlap`, `geometry-where-when-what`. [= 04 B10 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 83), by the crosswalk of plan/02_MAP.md]
- [02a] Question 11 [HINT] Part II, 2: which curved space makes the collapse more likely? (F1) Blocks: `wf-born-rule`, `force-gravity-overlap`, `force-electrostatic-overlap`, `object-collapse`. [= 04 A3 (ANSWERED; plan\04_QUESTIONS_FOR_CHRIS.md line 19), by the crosswalk of plan/02_MAP.md]
- [plan, by program] waits on: b1 | b2 | b3 (its SPEC's list (b), with the join's waits that name an index id).
- [join, 4 December; superseded by its SPEC's list (b)] the gate audit of its Lean (D) | D-H3 (D).

**(c) Lean proofs to write**

- [SPEC] **(c) Lean to write, in order (4 + 1 call chain).** 1 F-2 (freeze now). 2 C2 (call chain; freeze now). 3 F-5 (freeze now). 4 F-4 (after b2 and a5). 5 F-6 (after b1 and b3). Gemini root, after the root's current Lean writer has finished.
- [PROOFS] to state: `acceleration_from_offset` (card F-4 of `docs/force-gravity-overlap/SPEC.md`).
- [PROOFS] to state: `acceleration_zero_where_clock_least` (card F-5 of `docs/force-gravity-overlap/SPEC.md`).
- [PROOFS] to state: `local_factor_is_inverse_clock` (card C2 of `docs/force-gravity-overlap/SPEC.md`).
- [PROOFS] to state: `odds_centre_offset_every_wave` (card F-2 of `docs/force-gravity-overlap/SPEC.md`).
- [PROOFS] to state: `overlap_gives_clock_rate` (card F-6 of `docs/force-gravity-overlap/SPEC.md`).
- [PROOFS] to state: `ForceFromOdds (file stub)` (stubs.json links Proofs/General/ForceFromOdds.lean, which is neither in the public clone nor in the local root).
- [join] Lean missing: a theorem from an overlap of two waves to the clock rate f; review of CollapseOffset; physics proofs. [D, E]
- [files] Lean on file: read by program: plan\PROOFS.json ties 40 rows to it at statement level (proved 27, reviewed 7, to state 6); 111 more at file level only; it is the index home of 1 rows (Proofs/General/ForceFromOdds.lean)
- [files] proof gate: read by program: plan\PROOFS.json at statement level: FIRST VERDICT ONLY 6, GENERAL 7, NOT YET THROUGH THE PROOF GATE 26, SPECIFIC 1
- [join, 4 December] proof gate: never checked against the gate [D]

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by the author's word (5).** d1 The rulers at a body's centre: the author (3 December 2026): "You can make a note that we have a manuscript in the works to explain this. We'll release the manuscript in the next 10 days." d2 Worked examples with numbers (3 December 2026): "My expectation is we will ONLY include specific toy calculations of worked examples once the thoery is completed." d3 How the collapse works (registry 2.1; the author, msg_955): "We might want to put a note saying "How collapse works is out of scope of this document"." The document derives odds and offsets, never the workings. d4 Where a potential energy's rest-energy equivalent sits (3 December 2026): "For now, we don't know how the universe encodes the rest energy." d5 The first paper: never opened or cited.
- [SPEC, read by program] list (d): d1, d2, d3, d4, d5 (5 items; it declares 5).

### `force-electrostatic-overlap` · How the electrostatic force flows naturally from the overlap

*SPEC:* `docs/force-electrostatic-overlap/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* derivation checked. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 6 blockers (OBJ:COLLAPSE:COL-13, OBJ:COLLAPSE:M-6, OBJ:COLLAPSE:TM-5, OBJ:GEOMETRY:D-13, OBJ:GEOMETRY:GEO-X-17, OBJ:GRANULARITY:GRN-OPT); through wf-born-rule, geometry-where-when-what, object-collapse.

*Proofs tied to it ([PROOFS]):* 24 at statement level (to state 13, proved 11); 0 more at file level only (none). Gate, statement level: NOT YET THROUGH THE PROOF GATE 23, GENERAL 1.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (9).** - a1 Sections 1 to 3 and 6 for 2.1 to 2.3, 2.7 and 2.8, from the called results. - a2 E-5: T1, T2, then the Lean writer after the freeze (Codex's; a Claude agent while Codex is out). - a3 E-4's structure (the same). - a4 E-1, once F-2 is frozen. - a5 DERIVE-LOCAL-FACTOR (Claude, T1): E-3 as far as the mathematics goes on routes (a) to (e) and every candidate on file (SEQ_AUDIT's W-F options; the cancellation of msg_926), each put to E-4. First step: whether route (a) makes E-3 an instance of F-2 with C2 (then no card). BUILD_ORDER classes it "a derivation, not a hint"; where it stops, the stop is named, and only then is a question written. - a6 The gate audit of the forces Lean (77 theorems) and of the separation statements: G1 to G10 by `--decl`, kernel replay, guard audit; the eleven results of E-6 named one by one; then E-6. - a7 Sources (a data task; Codex's, a Claude data agent while Codex is out): Coulomb 1785 at its primary source; DO-11 and DO-18; Williams, Faller and Hill 1971 at the source; every printed digit with its uncertainty. - a8 The block on established physics (Claude); stubs where SPECIFIC Lean leaves the document (gate point 9). - a9 One physics derivation each for E-1, E-4's structure and E-5 (not load bearing).
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "in part". The surveys' views: E: in part: waits on the derivation of the electric overlap's local factor (not yet understood); the text can be written with that stop; D: check against the gate first; A: no page derives a force from an overlap.
- [PROOFS] 1 GENERAL statements proved with no independent review named for them (review owed): `receiver_centre_fixed_controls`.
- [PROOFS] 1 GENERAL statements with no section on a physics-proofs page (physics proof owed): `receiver_centre_fixed_controls`.
- [PROOFS] 10 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `odds_eq_share_of_physical_volume`, `odds_gt_flat_iff`, `offset_eq`, `twice_sum`, `two_point_offset`, `radial_comparison`, `inverse_square_iff`, `electric_strength`, `inverse_square_from_inverse_distance`, `no_overlap_no_force`.

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint (0).** No new question. E-3 is a derivation (msg_962; a5); the dependence on the charges of each pair waits on an observation (DO-11; a7); the step to an acceleration is DT-16; P-WAVE-KEPT is `wf-born-rule`'s, with A4 in its list (b). See "For the author".
- [SPEC, read by program] it declares 0; it waits on no question.
- [02a] Question 11 [HINT] Part II, 2: which curved space makes the collapse more likely? (F1) Blocks: `wf-born-rule`, `force-gravity-overlap`, `force-electrostatic-overlap`, `object-collapse`. [= 04 A3 (ANSWERED; plan\04_QUESTIONS_FOR_CHRIS.md line 19), by the crosswalk of plan/02_MAP.md]
- [join, 4 December; superseded by its SPEC's list (b)] the electric overlap's local factor (not yet understood; a derivation, not a hint) | the gate audit of the Forces Lean (D).

**(c) Lean proofs to write**

- [SPEC] **(c) Lean to write, in order (5, and 1 call chain).** 1 E-5 (freeze now). 2 E-4's structure (freeze now). 3 E-1 (call chain; with F-2). 4 E-3 (after a5; Claude states it; none if route (a) holds). 5 E-4's selection (after E-3). 6 E-6 (after a6). E-1 in F-2's root (gemini); the rest in the patterns root beside `Forces` and the K_Q definitions, after that root's current writer.
- [PROOFS] to state: `acceleration_from_offset` (card F-4 of `docs/force-gravity-overlap/SPEC.md`).
- [PROOFS] to state: `clockChange_modal` (card c1 of `docs/space-charge/SPEC.md`).
- [PROOFS] to state: `electric_form_not_unique` (card c2 of `docs/space-charge/SPEC.md`).
- [PROOFS] to state: `electric_local_factor` (card E-3 of `docs/force-electrostatic-overlap/SPEC.md`).
- [PROOFS] to state: `electric_offset_every_wave` (card E-1 of `docs/force-electrostatic-overlap/SPEC.md`).
- [PROOFS] to state: `electric_results_in_offset_frame` (card E-6 of `docs/force-electrostatic-overlap/SPEC.md`).
- [PROOFS] to state: `mirror_modal` (card c3 of `docs/space-charge/SPEC.md`).
- [PROOFS] to state: `odds_centre_offset_every_wave` (card F-2 of `docs/force-gravity-overlap/SPEC.md`).
- [PROOFS] to state: `offset_bounded_every_separation` (card E-5 of `docs/force-electrostatic-overlap/SPEC.md`).
- [PROOFS] to state: `overlap_factorizes` (card c2 of `docs/geometry-where-when-what/SPEC.md`).
- [PROOFS] to state: `select_local_factor_electric` (card E-4 of `docs/force-electrostatic-overlap/SPEC.md`).
- [PROOFS] to state: `turning_const_of_whole` (card C4 of `docs/attr-standing-waves/SPEC.md`; card c4 of `docs/space-charge/SPEC.md`).
- [PROOFS] to state: `ForceFromOdds (file stub)` (stubs.json links Proofs/General/ForceFromOdds.lean, which is neither in the public clone nor in the local root; its home: `force-gravity-overlap`).
- [join] Lean missing: the electric overlap's local factor; the offset-frame derivation; physics proofs. [D, E]
- [files] Lean on file: read by program: plan\PROOFS.json ties 24 rows to it at statement level (proved 11, to state 13)
- [files] proof gate: read by program: plan\PROOFS.json at statement level: GENERAL 1, NOT YET THROUGH THE PROOF GATE 23
- [join, 4 December] proof gate: never checked against the gate; no kernel replay [D]

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by the author's word (5).** d1 Where a pair's potential energy keeps its rest-energy equivalent (msg_114; the first idea of msg_116): "For now, we don't know how the universe encodes the rest energy." (3 December 2026). d2 Worked examples: "My expectation is we will ONLY include specific toy calculations of worked examples once the thoery is completed." (3 December 2026). d3 How the collapse works: "We might want to put a note saying "How collapse works is out of scope of this document"." (1 December 2026). d4 Why gravity is weaker than the electric force: "I basically was just saying "don't worry about Why gravity is so much weaker than the electric force". Once you figure out who all the forces work, the answer will be obvious (and impossible before)." (13 November 2026). d5 The first paper: never opened or cited.
- [SPEC, read by program] list (d): d1, d2, d3, d4, d5 (5 items; it declares 5).

### `geometry-where-when-what` · The where, when, what Geometry, only as far as the two documents below need it

*SPEC:* `docs/geometry-where-when-what/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* derivation checked. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 24 blockers (OBJ:COLLAPSE:COL-10, OBJ:COLLAPSE:COL-13, OBJ:COLLAPSE:COL-22, OBJ:COLLAPSE:M-10, OBJ:COLLAPSE:TM-3, OBJ:COLLAPSE:X-12, OBJ:COLLAPSE:X-21, OBJ:GEOMETRY:D-13, OBJ:GEOMETRY:GEO-0, OBJ:GEOMETRY:GEO-M3-4, OBJ:GEOMETRY:GEO-T-2, OBJ:GEOMETRY:GEO-X-11, OBJ:GEOMETRY:GEO-X-14, OBJ:GEOMETRY:GEO-X-17, OBJ:GEOMETRY:GEO-X-4, OBJ:GEOMETRY:GEO-X-5, OBJ:GEOMETRY:M3-b, OBJ:GEOMETRY:M3-d, OBJ:GEOMETRY:M3-h, OBJ:GEOMETRY:X-g, OBJ:GRANULARITY:K-M3.4, OBJ:GRANULARITY:K-X.13, OBJ:GRANULARITY:K-X.15, GAP-KEY:Q04:A2).

*Proofs tied to it ([PROOFS]):* 13 at statement level (to state 3, proved 7, reviewed 3); 110 more at file level only (proved 110). Gate, statement level: NOT YET THROUGH THE PROOF GATE 8, GENERAL 5.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (9).** - a1 **DERIVE-WWW** (T1, Claude; then CHECK): 3.4's definitions in the general case on `Decay`'s types; `Candidate` and `one_or_several` read with them; S-3 giving the overlap inside and between; the finding of 3.4 with what the mathematics gives under each reading, and which reading the files carry. - a2 **DERIVE-APART** (T1, Claude): the separation comparison in the general case. The candidates on file, each with what it gives for `one_or_several` and COL-22's split share: (i) disjoint supports on M3,1: on C2 (HINT, PROSE ONLY: "Every object's wave is nonzero everywhere in the observable universe") no two wholes have disjoint supports, so the comparison would hold of no pair and every outcome would be one particle, while a parent at rest decays into daughters that move apart (OBSERVED, X-12); (ii) distinct centres on M3,1; (iii) a distance between centres at least Granularity's least passing step (GRN-20, MS 26, NEAREST), beside the HINTs "far enough apart" and "sufficiently apart" (3.6); (iv) each whole with its own history on M3,1 (the complement of ONE-SUPPORT). Name the observation that separates them, or the exact statement that is not yet understood. - a3 **DERIVE-OVERLAP-DATA** (T1): 3.5's data in the general case, tested against `unify-strong` (3.A3, a5) and `unify-weak` (2.3, W-2); whether II-wF's F_mn is an instance; then DT-11 (M-10's zero pairing) compared with it. It is `unify-weak`'s a3 for the internal spaces: one task (For the controller, 1). - a4 **The observation for A2** (Codex reads; Claude states): read at their sources the elastic electric form factors of the neutron and of the proton and the neutron–electron scattering length, every printed digit with its uncertainty and each reduction's imports labelled (no value from memory); then state what each branch of 3.6 gives for the electric reading on M3,1 of a whole whose total electric reading is zero, and whether the observations separate the branches, every import named. - a5 c1 and c2 to Codex (frozen first), then one Claude check; one physics derivation each (not load bearing). - a6 The gate audit (`--decl`) of every Lean name in the PORT table; stubs where SPECIFIC Lean leaves (`warped_countermodel`, `warped_example` → 3.3 (ii), whose two directions already carry the general counterexample). - a7 Sections 1, 2, 6 and the block on established physics from on-file text; the approved line word for word; Section 6 defines event, reading, place of a whole, fibre, whole, part, inside, between, overlap, and the separation comparison (to define). - a8 The cross-reference lines, listed for the alignment pass (not written here): `unify-strong` 3.A3 ("That these cross terms are "the overlap": HINT … not yet a definition") → 3.4; `unify-weak` a3 → a3 here; `collapse-decay` 3.1's supplied `apart` → a2; `attr-standing-waves` C7's C_a, C_b, ν → 3.5. - a9 The block's item 2 completed once a4 is done and A2 is answered.
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "yes". The surveys' views: E: waits on E2 (a distance inside a particle); D: a derivation of its own; D-H3; A: not in its list of what can start.
- [PROOFS] 2 GENERAL statements proved with no independent review named for them (review owed): `same_clock_iff_fdr_integral_zero`, `zero_mixed_derivative`.
- [PROOFS] 1 GENERAL statements with no section on a physics-proofs page (physics proof owed): `zero_mixed_derivative`.
- [PROOFS] 5 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `radial_comparison`, `internal_change_preserves_clock`, `wave_exists_iff_wholeTurn`, `inverse_square_iff`, `separated_electric`.

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint (1), already with the author:** A2. In full under the last heading. Everything else is a derivation task (THEORY_COMMON 2a).
- [SPEC, read by program] it declares 1; it waits on A2 (= 04 A2 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 15)).
- [02a] Question 10 [DECISION] Part II, 1 to 3 and 5: is the earlier main manuscript a source or only a hint? (D-H3) Blocks: `wf-curvature`, `wf-born-rule`, `force-gravity-overlap`, `geometry-where-when-what`. [= 04 B10 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 83), by the crosswalk of plan/02_MAP.md]
- [02a] Question 18 [DECISION] (Part III, 11 to 17, and Part IV, 19) Each space as axiom A2 has it, and "how to make the decision". (B3) Blocks: the seven `space-*`, `object-geometry`, `geometry-where-when-what`, `attr-standing-waves`. [= 04 A9 (DECIDED ON FILE; plan\04_QUESTIONS_FOR_CHRIS.md line 37), by the crosswalk of plan/02_MAP.md]
- [02a] Question 20 [DECISION] The older Bridge pages (Part IV). (A5) Blocks: `objects-framework`, `object-geometry`, `object-granularity`, `object-collapse`, `geometry-where-when-what`. [= 04 B9 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 81), by the crosswalk of plan/02_MAP.md]
- [plan, by program] waits on: A2 (04 A2 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 15)) (its SPEC's list (b), with the join's waits that name an index id).

**(c) Lean proofs to write**

- [SPEC] **(c) Lean to write, in order:** 1 c1 (Codex; freeze now). 2 c2 (Codex; freeze now). 3 c3, `Whole`, `Parts`, `Inside` (freeze now), `Between` after a2. ROOT-L; build named modules only.
- [PROOFS] to state: `overlap_factorizes` (card c2 of `docs/geometry-where-when-what/SPEC.md`).
- [PROOFS] to state: `share_centre_eq_whole_centre` (card c1 of `docs/geometry-where-when-what/SPEC.md`).
- [PROOFS] to state: `whole_reading_parts_plus_overlap` (card S-3 of `docs/force-strong-overlap/SPEC.md`; card S-3 of `docs/unify-strong/SPEC.md`).
- [join] Lean missing: a derivation of its own. [D]
- [files] Lean on file: read by program: 17 declarations named in its SPEC's gate tables are on file; plan\PROOFS.json ties 13 rows to it at statement level (proved 7, reviewed 3, to state 3); 110 more at file level only
- [files] proof gate: read by program: its SPEC's gate tables give GENERAL 8, SPECIFIC 2 (names on file with a verdict; TR\docs\geometry-where-when-what\SPEC.md); names in a gate-table row whose verdicts the program cannot assign one by one: Ownership.one_clock, one_clock_any_reading, internal_change_preserves_clock; plan\PROOFS.json at statement level: GENERAL 5, NOT YET THROUGH THE PROOF GATE 8
- [join, 4 December] proof gate: never checked [D]

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by the author's word (7).** d1 How the collapse works (1 December 2026): "We might want to put a note saying "How collapse works is out of scope of this document"." d2 Worked examples (3 December 2026): "My expectation is we will ONLY include specific toy calculations of worked examples once the thoery is completed." (the published page's finite binding and transition examples). d3 The decision on the pairing between spaces (2 December 2026): "We need to "know how to make the decision". We don't need to make the decision." d4 Combining internal spaces (26 November 2026): "I disagree with your premise of combining internal spaces. We tried that and it didn't work." d5 A change of basis, after the work (1 December 2026): "after we finish, we can investigate a change of basis set". d6 The 26-dimension Geometry (2 December 2026): "We'll treat the 26D version as an earlier version which might provide hints." d7 The first paper: never opened or cited.
- [SPEC, read by program] list (d): d1, d2, d3, d4, d5, d6, d7 (7 items; it declares 7).

### `force-weak-overlap` · How the weak nuclear force flows naturally from the overlap in the internal dimensions

*SPEC:* `docs/force-weak-overlap/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 2 blockers (OBJ:COLLAPSE:COL-22, OBJ:COLLAPSE:M-12).

*Proofs tied to it ([PROOFS]):* 22 at statement level (to state 8, proved 12, reviewed 2); 0 more at file level only (none). Gate, statement level: NOT YET THROUGH THE PROOF GATE 17, GENERAL 3, FIRST VERDICT ONLY 2.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (7).** Claude writes them now (Codex is out until 10 December). - a1 Sections 1 to 3 and 6 for 2.1 to 2.4 and 2.6 from the cited statements, cited and never restated as new; Section 5 with each called card's state as on file. - a2 Data (a Claude data agent): the observations of 3.5 at their sources, every value with its printed uncertainty and unit (rest energies of nuclei and of free nucleons; sizes; which nuclei are stable); none from memory. FORCES_MECHANISM's "about 1 to 2 femtometres" names no source and is not carried. - a3 3.5 (a) and (c) written out as the substitutions they are (3.1 with w > 0 into `collapse-decay` 3.4; A3.1 with `attr-amount-of-energy` 3.2), each checked once; nothing beyond substitution. - a4 The block on established physics (Claude; bridge first, PHYSICS_FRAMING), every textbook statement read at its source. - a5 Stubs where SPECIFIC Lean leaves the document (gate point 9): `skew_away`, `one_condition`, `overlap_passes_iff`, `passing_phases_null` (to M-1, M-2); `favours_higher_weight`, `no_overlap_no_force`, `two_point_offset` (to F-2); MATH_PASS F1.5's w_A = 1 + s·ω_B (to W-2, d1). - a6 Section 7: the set-aside list of d1, each item with its holder, so the reader sees exactly what is held back and why. - a7 The PORT edits below.
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "no". The surveys' views: E: waits on E1 (which phenomenon); D: no Lean and no derivation on file: waits on a derivation.
- [PROOFS] 1 GENERAL statements proved with no independent review named for them (review owed): `signed_binding`.
- [PROOFS] 1 GENERAL statements with no section on a physics-proofs page (physics proof owed): `signed_binding`.
- [PROOFS] 11 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `curved_odds_gt_flat`, `curved_odds_strictMono`, `odds_eq_share_of_physical_volume`, `odds_greater_in_curved_space`, `odds_gt_flat_iff`, `offset_eq`, `two_point_offset`, `wholeTurn_iff`, `c3_odds_eq_f1_odds_iff`, `wave_exists_iff_wholeTurn`, `no_overlap_no_force`.

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint (0).** A1 (which phenomenon "the weak nuclear force" names; 04 A1, `unify-weak` b1) is with the author and is not asked again: this document stands under every reading (2.1 to 2.4 and 2.6 under all; 2.5 is reading (a); the hand, readings (b) and (c), is set aside). A4 bears only through 3.1's C2 alarm, A2 not at all (MP-2). A9, A11 and B3 are decided on file (SERIES_WAVE_1, "Added 21:12", "21:24"; msg_1427, msg_1428). Every gap here is a derivation task or is set aside.
- [SPEC, read by program] it declares 0; it waits on no question.
- [02a] Question 13 [HINT] (Part II, 6 and Part V, 25) Which phenomenon is "the weak nuclear force" in the index? (E1) Blocks: `force-weak-overlap`, `unify-weak`. [= 04 A1 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 11), by the crosswalk of plan/02_MAP.md]
- [02a] Question 27 [DECISION] (Index coverage) Decay, antimatter, momentum and hadrons have no index item. (E4) Blocks: `object-collapse`, `build-particle-overview`, `bsm-pattern`, `force-weak-overlap`, `unify-*`. [= 04 B1 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 58), by the crosswalk of plan/02_MAP.md]
- [join, 4 December; superseded by its SPEC's list (b)] E1: which phenomenon 'the weak nuclear force' is in the index.

**(c) Lean proofs to write**

- [SPEC] **(c) Lean to write here: 0.** Called, in the order this document needs them: 1 F-2 (with H-2); 2 M-1, M-2; 3 c2; 4 S-3; 5 STUB:force-from-odds (held by `force-gravity-overlap`: queue FW5). `filtered_mean`, `separation_test`, `wave_exists_iff_wholeTurn` exist. W-2 and W-4: set aside (d1).
- [PROOFS] to state: `factor_from_internal_overlap` (card W-2 of `docs/unify-weak/SPEC.md`).
- [PROOFS] to state: `filtered_centre_every_body` (card M-2 of `docs/momentum/SPEC.md`).
- [PROOFS] to state: `hand_from_cross_space_overlap` (card W-4 of `docs/unify-weak/SPEC.md`).
- [PROOFS] to state: `odds_centre_offset_every_wave` (card F-2 of `docs/force-gravity-overlap/SPEC.md`).
- [PROOFS] to state: `overlap_factorizes` (card c2 of `docs/geometry-where-when-what/SPEC.md`).
- [PROOFS] to state: `overlapped_options_null` (card M-1 of `docs/momentum/SPEC.md`).
- [PROOFS] to state: `whole_reading_parts_plus_overlap` (card S-3 of `docs/force-strong-overlap/SPEC.md`; card S-3 of `docs/unify-strong/SPEC.md`).
- [PROOFS] to state: `ForceFromOdds (file stub)` (stubs.json links Proofs/General/ForceFromOdds.lean, which is neither in the public clone nor in the local root; its home: `force-gravity-overlap`).
- [join] Lean missing: a derivation and Lean; no Lean and no derivation are on file. [D]
- [files] Lean on file: read by program: plan\PROOFS.json ties 22 rows to it at statement level (proved 12, reviewed 2, to state 8)
- [files] proof gate: read by program: plan\PROOFS.json at statement level: FIRST VERDICT ONLY 2, GENERAL 3, NOT YET THROUGH THE PROOF GATE 17
- [join, 4 December] proof gate: not applicable

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by the author's word (9).** - d1 **The weak mechanism.** The author (30 November 2026): "yes", to "(a) The weak force (Part F) waits until both gravity and the strong force are finished. I recommend yes." With msg_916 and msg_1359 as quoted above. What it holds back, each with its holder: (i) OVERLAP-ENERGY, W-2's step 2 (this id); (ii) which route leads at which separation, the fall-off and the reach, Part I's a6 solved (this id; principles v0.6 F1 level 2: "which internal space's overlap holds a nucleus, and its fall-off", "Math: to define", which spaces answered on file); (iii) the factor input of U-2 (`unify-weak`); (iv) W-4, the hand from an overlap joining spin and M3,1 (this id; `attr-handedness` d2 sets aside the pairing it needs), and the hand and channel strengths in the W's and Z's decays (`particle-w` d5, `particle-z` d5); (v) whether a weak overlap emits any whole (FCE n4; `particle-w` w3); (vi) `attr-mixing` n4, n5 (its d3) and `geometry-baryon-constraints` n5; (vii) the candidates on file, HINT: D06's operator-valued overlap and II-forces §II-wF's F_mn on the flavour interval. It ends when gravity's and the strong force's documents are finished, in the author's words; the controlling session marks it (H-4). - d2 How the Collapse works. The author (1 December 2026): "We might want to put a note saying "How collapse works is out of scope of this document"." - d3 Worked examples. The author (3 December 2026): "My expectation is we will ONLY include specific toy calculations of worked examples once the thoery is completed." - d4 How the rest energy is encoded. The author (3 December 2026): "For now, we don't know how the universe encodes the rest energy." The overlap's energy is never placed. - d5 Combining internal spaces. The author (26 November 2026): "I disagree with your premise of combining internal spaces. We tried that and it didn't work. This is an idea inherited from existing attempts from well know physics." So the electroweak product group is never a premise. - d6 The 26-dimension version, its weak-type dimension included. The author (2 December 2026): "We'll treat the 26D version as an earlier version which might provide hints." The author (12 November 2026, msg_29): "No. This was plain wrong. We shouldn't try to replace it with something else." - d7 Curvature of the internal spaces. The author (30 November 2026, msg_888), quoted at 3.3; and (3 December 2026, msg_1223) "It's just the mathematical definition of curvature on m3,1." - d8 The msg_970 quotation. The author (1 December 2026): "We can remove this entirely because we now know the answer and have stated it better in other parts of our manuscript and Axioms." - d9 The first paper: never opened or cited.
- [SPEC, read by program] list (d): d1, d2, d3, d4, d5, d6, d7, d8, d9 (9 items; it declares 9).

### `force-strong-overlap` · How the strong nuclear force flows naturally from the overlap in the internal dimensions

*SPEC:* `docs/force-strong-overlap/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 4 blockers (OBJ:GEOMETRY:GEO-M3-4, OBJ:GEOMETRY:GEO-X-11, GAP-KEY:Q04:A2, GAP-KEY:Q04:A7).

*Proofs tied to it ([PROOFS]):* 25 at statement level (to state 10, proved 10, reviewed 5); 0 more at file level only (none). Gate, statement level: NOT YET THROUGH THE PROOF GATE 19, GENERAL 6.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (11; a9 to a11 held here with Part A by queue FS1).** a1 Sections 1, 2 and 6 and the header from on-file text and the cited cards (Claude). a2 DERIVE-CENTRE-M31 (T1, Claude; then CHECK): 3.2 and 3.5 in the general case; the call of c1 at ρ·w with its hypotheses checked; without ONE-SUPPORT, each share's offset from 3.1. a3 DERIVE-STRONG-FACTOR (T1, Claude; it is `unify-strong` a5 with its target at M3,1's places, H-2): R1 on W-2's chain at the inside decomposition, R2 with and without `InternalIndependent`, which space or spaces carry the overlap (3.4), the force as the constraint (the author, 1 December 2026: "Treat the force as a constraint. What overlaps could cause the force."), in both branches of A2, as far as the mathematics goes, with the exact statement where it stops. a4 The call-chain check of 3.5 against c1 as frozen (pure mathematics: Codex's class; Codex is out until 10 December, so Claude drafts now). a5 The list of common specific cases (the author, 3 December 2026: "We can create a list of common, specific cases. Each item on the list can have a one sentence explanation of how this specific case has been solved by the general case."): three shares of a baryon, a share and its opposite, a lone share, two wholes prepared apart, two shares at a separation; one sentence each naming 3.5, S-1, A.5 or 3.7 (Claude). a6 The block on established physics (Claude). a7 The PORT list (below) for the alignment pass and the library's next edition (Claude). a8 Pictures P1 to P4 (Codex's class; Claude drafts now). a9 DERIVE-CONF (T1) for S-1, then CHECK (T2); one physics derivation each (`unify-strong` a2; S-2 at its holder, `attr-standing-waves` C3). a10 S-3 (pure mathematics: Codex's class; Claude drafts while Codex is out), then CHECK (`unify-strong` a3). a11 D7 for colour restated as an offset target; D07's tube labelled IMPORT (`unify-strong` a10).
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "no". The surveys' views: E: waits on E2; D: waits on a derivation of the separated colour energy (Forces D7).
- [PROOFS] 2 GENERAL statements proved with no independent review named for them (review owed): `complete_cancellation`, `free_separation_work`.
- [PROOFS] 2 GENERAL statements with no section on a physics-proofs page (physics proof owed): `complete_cancellation`, `free_separation_work`.
- [PROOFS] 9 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `odds_eq_share_of_physical_volume`, `odds_gt_flat_iff`, `eps_add`, `positive_odds_iff`, `dSpace_imp_dJoint`, `colour_line_sign`, `electric_colour_joint_only`, `separated_electric`, `free_separation_closed`.

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint (2; both already on his list, entered once; no new question).** b1 = A2 (stops: GEO-M3-4 MISSING; GWW 3.6 (ii); SEQ_AUDIT W-A). b2 = A7 (stop: registry 3.3, "not yet registered"; it bears only on b1's distance branch). In full under "For the author".
- [SPEC, read by program] it declares 2; it waits on b1 (= 04 A2 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 15)), b2 (= 04 A7 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 32)).
- [02a] Question 14 [HINT] (Part II, 7 and Part V, 24) Is there a distance between the quarks inside one particle? (E2) Blocks: `force-strong-overlap`, `unify-strong`. [= 04 A2 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 15), by the crosswalk of plan/02_MAP.md]
- [02a] Question 28 [HINT] (All numerical items of Parts VI to VIII) Registry entry 3.3, "what small is", has no vibration registered. (E7) Blocks: the six `quark-*`, `force-strong-overlap`, `unify-strong`, `lib-anchors`, `object-geometry`. [= 04 A7 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 32), by the crosswalk of plan/02_MAP.md]
- [plan, by program] waits on: b1 (= 04 A2 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 15)) | b2 (= 04 A7 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 32)) (its SPEC's list (b), with the join's waits that name an index id).
- [join, 4 December; superseded by its SPEC's list (b)] E2: is there a distance between the quarks inside one particle? | a derivation of the separated colour energy (Forces D7).

**(c) Lean proofs to write**

- [SPEC] **(c) Lean to write, in order: 7, of which S-3, S-1 and S-5 are held here (moved with Part A by SERIES-ALIGN-6, queue FS1: two new proofs and one stub) and four called** (each at its holder): 1 F-2; 2 c1 (GWW) at ρ·w; 3 S-3; 4 S-1; 5 W-2; 6 S-5; 7 F-4 (distance branch only). 1 to 4 freeze now; 5 to 7 cannot be frozen.
- [PROOFS] to state: `acceleration_from_offset` (card F-4 of `docs/force-gravity-overlap/SPEC.md`).
- [PROOFS] to state: `domain_tests_general` (card C3 of `docs/attr-standing-waves/SPEC.md`).
- [PROOFS] to state: `factor_from_internal_overlap` (card W-2 of `docs/unify-weak/SPEC.md`).
- [PROOFS] to state: `lone_share_odds_zero` (card S-1 of `docs/force-strong-overlap/SPEC.md`; card S-1 of `docs/unify-strong/SPEC.md`).
- [PROOFS] to state: `odds_centre_offset_every_wave` (card F-2 of `docs/force-gravity-overlap/SPEC.md`).
- [PROOFS] to state: `share_centre_eq_whole_centre` (card c1 of `docs/geometry-where-when-what/SPEC.md`).
- [PROOFS] to state: `share_domains_every_space` (card S-2 of `docs/force-strong-overlap/SPEC.md`; card S-2 of `docs/unify-strong/SPEC.md`).
- [PROOFS] to state: `strong_overlap_local_factor` (card S-5 of `docs/force-strong-overlap/SPEC.md`; card S-5 of `docs/unify-strong/SPEC.md`).
- [PROOFS] to state: `whole_reading_parts_plus_overlap` (card S-3 of `docs/force-strong-overlap/SPEC.md`; card S-3 of `docs/unify-strong/SPEC.md`).
- [PROOFS] to state: `ForceFromOdds (file stub)` (stubs.json links Proofs/General/ForceFromOdds.lean, which is neither in the public clone nor in the local root; its home: `force-gravity-overlap`).
- [join] Lean missing: a derivation of the separated colour energy (Forces D7). [D]
- [files] Lean on file: read by program: plan\PROOFS.json ties 25 rows to it at statement level (proved 10, reviewed 5, to state 10)
- [files] proof gate: read by program: plan\PROOFS.json at statement level: GENERAL 6, NOT YET THROUGH THE PROOF GATE 19
- [join, 4 December] proof gate: never checked [D]

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by the author's word (8).** d1 How the collapse works (1 December 2026): "We might want to put a note saying "How collapse works is out of scope of this document"." d2 Worked examples (3 December 2026): "My expectation is we will ONLY include specific toy calculations of worked examples once the thoery is completed." d3 Where the rest energy sits (3 December 2026): "For now, we don't know how the universe encodes the rest energy." R1 takes the rest-energy equivalent as an input with its label. d4 Decays are not a force (1 December 2026): "This is just a natural result of the collapse acting on each dimension independently". d5 The 26-D version (2 December 2026): "We'll treat the 26D version as an earlier version which might provide hints." Its SU(3) invariants and β function are HINT only. d6 (1 December 2026): "FLUX is a red flag word. It has no meaning in our geometry. ... So is "field"." D07's tube stays an IMPORT comparison. d7 (2 December 2026): "In our system, operators and fields don't exist." d8 The first paper: never opened or cited.
- [SPEC, read by program] list (d): d1, d2, d3, d4, d5, d6, d7, d8 (8 items; it declares 8).

### `force-carrying-excitation` · A force-carrying geometric excitation

*SPEC:* `docs/force-carrying-excitation/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 3 blockers (GAP-KEY:Q04:A4, GAP-KEY:Q04:A6, GAP-KEY:Q04:B9); through object-granularity.

*Proofs tied to it ([PROOFS]):* 26 at statement level (to state 4, proved 11, reviewed 11); 0 more at file level only (none). Gate, statement level: GENERAL 14, NOT YET THROUGH THE PROOF GATE 10, FIRST VERDICT ONLY 1, NOT GENERAL 1.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (9).** a1 DERIVE-INVENTORY (Claude, T1): 3.2 in the general case with every observer named, X-2's statement, the reading of 3.2's UNTRACED line. a2 X-1 (Codex). a3 X-2's Lean (Codex), after a1 and the freeze. a4 the list of common specific cases (the author, 3 December 2026: "We can create a list of common, specific cases. Each item on the list can have a one sentence explanation of how this specific case has been solved by the general case."): R15 to R17 and COL-9's split, each with Document 5's result (Claude). a5 DERIVE-INFLIGHT (Claude, T1): 3.5 (i) after the G2 search; (ii) as far as the mathematics carries, then the exact statement that is not yet understood. a6 physics derivations: X-1 (Codex), X-2 (Claude). a7 the claim box and the block on established physics (Claude). a8 Figures P1 to P4 (Codex). a9 the moved-page lists for S1: the gate table above and the retired words (Codex).
- [plan] not part of the join of 4 December: its entry was added from its SPEC (Added Saturday 5 December 2026, 22:06 PST (by date) by PLAN-REGISTER-SYNC, from the SPEC alone. Not part of the survey join of 4 December: no can_start, feeds, holds or survey_views; the SPEC carries ).
- [PROOFS] 3 GENERAL statements proved with no independent review named for them (review owed): `angular_momentum_conserved`, `torques_sum_zero`, `photon_momentum`.
- [PROOFS] 3 GENERAL statements with no section on a physics-proofs page (physics proof owed): `light_signal_time`, `ray_frequency_from_crests`, `photon_momentum`.
- [PROOFS] 7 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `forces_sum_zero`, `momentum_conserved`, `offset_eq`, `wholeTurn_pos_ge`, `collapse_keeps_of_conservation`, `wave_exists_iff_wholeTurn`, `pair_tests`.
- [PROOFS] 1 statements tied to it that a physics-proofs moved page marks NOT GENERAL; each moved page names the general proof (msg_1198: find every reference, find the general proof, replace, then scrub): `delayed_force_changes_momentum`.

**(b) Not solvable without a hint**

- [SPEC] - **(b) Not solvable without a hint (3; all already with the author; no new question):** b1 A4 (the wave law between collapses; blocks 3.7 and n3); b2 A6 (gravitational waves; decides whether this document carries option (b) and n6); b3 B9 (the older Bridge pages; decides S1's form). Each in full under "For the author".
- [SPEC, read by program] it declares 3; it waits on b1 (= 04 A4 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 22)), b2 (= 04 A6 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 29)), b3 (= 04 B9 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 81)).
- [plan, by program] waits on: b1 (= 04 A4 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 22)) | b2 (= 04 A6 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 29)) | b3 (= 04 B9 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 81)) (its SPEC's list (b), with the join's waits that name an index id).

**(c) Lean proofs to write**

- [SPEC] - **(c) Lean to write, in order (3: 1 call chain + 2 new):** c1 X-1 (freeze now); c2 X-2 (freeze now); c3 X-3 (after a5; cannot be frozen).
- [PROOFS] to state: `emission_outcome_admitted` (card X-1 of `docs/force-carrying-excitation/SPEC.md`).
- [PROOFS] to state: `excitation_amount_in_flight` (card X-3 of `docs/force-carrying-excitation/SPEC.md`).
- [PROOFS] to state: `holders_inventory_across_collapses` (card X-2 of `docs/force-carrying-excitation/SPEC.md`).
- [PROOFS] to state: `ForceFromOdds (file stub)` (stubs.json links Proofs/General/ForceFromOdds.lean, which is neither in the public clone nor in the local root; its home: `force-gravity-overlap`).
- [files] Lean on file: read by program: plan\PROOFS.json ties 26 rows to it at statement level (proved 11, reviewed 11, to state 4)
- [files] proof gate: read by program: plan\PROOFS.json at statement level: FIRST VERDICT ONLY 1, GENERAL 14, NOT GENERAL 1, NOT YET THROUGH THE PROOF GATE 10

**(d) Set aside by his word**

- [SPEC] - **(d) Set aside by the author's word (3).** d1 the worked interaction (§17, §18's T_A = 45.9015912014 τ₀ as printed, §20, FC28): the author (3 December 2026): "My expectation is we will ONLY include specific toy calculations of worked examples once the thoery is completed." d2 the inner workings of emitting and taking up (FC-TRANSFER, FC-TRIGGER, C1's buffer and three-well "record", the capacity domains FC38, FC47, the capture anchor): the author (1 December 2026): "We might want to put a note saying "How collapse works is out of scope of this document"." d3 the old audit's verdict that a delayed response is only "unnecessary": the author (28 November 2026): "In our explanation, the interactions are immediate. We proved this with conservation laws. It would be impossible to have a late response." **Gate report (G8):** new general proofs N = 2 (X-2, X-3) and 1 call chain (X-1); S = 0; W = 0; T = 0; thought experiments 0. G4: no place singled out. G6: X-2 and 3.3 show everything R06, R10, R14 and R15 to R18 showed, for every N.
- [SPEC, read by program] list (d): d1, d2, d3 (3 items; it declares 3).

## Part III · Internal spaces: the "what" in a where, when, what Geometry

### `attr-standing-waves` · How attributes can be explained by standing waves

*SPEC:* `docs/attr-standing-waves/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* Codex draft checked. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 5 blockers (OBJ:GEOMETRY:GEO-X-15, OBJ:GEOMETRY:GEO-X-17, OBJ:GEOMETRY:GEO-X-5, OBJ:GEOMETRY:GEO-X-6, OBJ:GEOMETRY:GEO-X-8).

*Proofs tied to it ([PROOFS]):* 46 at statement level (to state 7, frozen 4, proved 30, reviewed 5); 145 more at file level only (frozen 6, proved 139). Gate, statement level: NOT YET THROUGH THE PROOF GATE 34, GENERAL 8, SPECIFIC 2, INSTANCE 2.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (6).** a1: T1 to T6 for C1, C2, C3, C5. a2: one physics derivation each for E1's headline (`wave_exists_iff_int`), C1, C2, C3, C4, C5 (none exists). a3: the G-1 step above: carried by Document 6, 3.5 (ii) and (iv) (cited); what remains is DEF Part 6's G-1 rows restated on it (the controller; as `pattern-gravitational-coupling` a5). a4: branch (i) for the seven rows "existing readings taken together", with C5. a5 (the controller): a new `AXIOM_STANDING_WAVES_v0.6.md` beside v0.5, its header on the v0.6 core and without "Until v0.5 is assembled". a6 (the controller): a new DEF citing the v0.6 core, `ANCHORS_v0.2.md` and `SECONDARY_AXIOMS_v0.6.md` (it cites v0.4 and `ANCHORS_v0.1.md`).
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "in part". The surveys' views: B: can start: SWA and ATTRIBUTES_BY_SPACE (approved, msg_1057) are on file; the overlap branch is written as not yet understood until the overlap has its mathematics (Part II's work); E: waits on 'the definitions file (msg_1043; Survey B)' (B shows it exists; see 'disagreements'); D: check against the gate.
- [PROOFS] 4 statements frozen, proof not yet written: `CircleTurn_goal`, `ColourTurn_goal`, `TripDomain_goal`, `TripPhase_goal`.
- [PROOFS] 3 GENERAL statements proved with no independent review named for them (review owed): `local_on_complete`, `product_turnFactors`, `electric_whole_turn`.
- [PROOFS] 6 GENERAL statements with no section on a physics-proofs page (physics proof owed): `force_on_every_carrier`, `electric_energy_bound`, `single_mode_realizable`, `local_on_complete`, `product_turnFactors`, `electric_whole_turn`.
- [PROOFS] 27 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `factors_on_fibres`, `gc_orientation_ratios`, `sphere_period`, `transition_circuit`, `wholeTurn_iff`, `wholeTurn_iff_nat`, `wholeTurn_pos_ge`, `dJoint_iff_lattice`, `dSpace_iff_lattices`, `dSpace_imp_dJoint`, `phase_joint_only_iff`, `turnFactor_add`, and 15 more (PROOFS.json, filter by id).

**(b) Not solvable without a hint**

- [SPEC] - **(b) Not solvable without a hint: none (0).** A9 is decided on file by the author's own words and is not asked (wave file `specs\SERIES_WAVE_1_MESSAGES.md`, "Added 21:12" and "Added 21:24"; under "For the author"). The phase of one trip is already asked by `space-charge`'s b2 ("Which part of the Geometry did you have in mind ...?"); here it is C6, a task (THEORY_COMMON §2a), and one answer serves both. B3 (the hold on particles) does not block this document: it builds no particle. *Not yet understood, tasks for the mathematics or an observation (no question):* why a trip's multiplier is a function of its action alone (C6, steps 1 and 2; SWA "Proof to write"; PR6 [^sw]); which trip domain is physical (SWA; EP-12); the overlap's mathematics (GEO-X-10; Part II); the turn on K_C, K_F, K_I, K_G, K_E (GEO-X-15; the space documents' selectors); the joint wave's existence (rows 9, 12, 29); "stable" has no mathematics (GEO-X-8 (a)).
- [SPEC, read by program] it declares 0; it waits on no question.
- [02a] Question 18 [DECISION] (Part III, 11 to 17, and Part IV, 19) Each space as axiom A2 has it, and "how to make the decision". (B3) Blocks: the seven `space-*`, `object-geometry`, `geometry-where-when-what`, `attr-standing-waves`. [= 04 A9 (DECIDED ON FILE; plan\04_QUESTIONS_FOR_CHRIS.md line 37), by the crosswalk of plan/02_MAP.md]
- [join, 4 December; superseded by its SPEC's list (b)] the gate audit of its Lean (D) | the overlap's mathematics for the overlap branch (Part II).

**(c) Lean proofs to write**

- [SPEC] - **(c) Lean to write, in order (6):** C1, C3, C2 (freeze now: yes); C5, a call of `factors_on_fibres` (freeze now: yes); C6, C7 (no). C4 is `space-charge`'s c4.
- [PROOFS] to state: `attribute_by_overlap` (card C7 of `docs/attr-standing-waves/SPEC.md`).
- [PROOFS] to state: `domain_tests_general` (card C3 of `docs/attr-standing-waves/SPEC.md`).
- [PROOFS] to state: `existing_readings_carry_iff` (card C5 of `docs/attr-standing-waves/SPEC.md`).
- [PROOFS] to state: `share_domains_every_space` (card S-2 of `docs/force-strong-overlap/SPEC.md`; card S-2 of `docs/unify-strong/SPEC.md`).
- [PROOFS] to state: `tripPhase_not_implied_general` (card C2 of `docs/attr-standing-waves/SPEC.md`).
- [PROOFS] to state: `turn_action_general` (card C1 of `docs/attr-standing-waves/SPEC.md`).
- [PROOFS] to state: `turning_const_of_whole` (card C4 of `docs/attr-standing-waves/SPEC.md`; card c4 of `docs/space-charge/SPEC.md`).
- [join] Lean missing: "To write: from the Geometry, that the phase one trip adds is that action over s"; physics proofs. [B, D]
- [files] Lean on file: read by program: 12 declarations named in its SPEC's gate tables are on file; modules or files named and on file: LEAN\patterns\Pilot\P\ManualLeaves.lean; plan\PROOFS.json ties 46 rows to it at statement level (frozen 4, proved 30, reviewed 5, to state 7); 145 more at file level only
- [files] proof gate: read by program: its SPEC's gate tables give GENERAL 5, INSTANCE 2, SPECIFIC 1 (names on file with a verdict; TR\docs\attr-standing-waves\SPEC.md); names in a gate-table row whose verdicts the program cannot assign one by one: sevenReturns, joint_support; plan\PROOFS.json at statement level: GENERAL 8, INSTANCE 2, NOT YET THROUGH THE PROOF GATE 34, SPECIFIC 2
- [join, 4 December] proof gate: never checked [D]

**(d) Set aside by his word**

- [SPEC] - **(d) Set aside by the author (5):** the 26D Geometry (2 December 2026: "We'll treat the 26D version as an earlier version which might provide hints."); a change of basis of the spaces (1 December 2026: "after we finish, we can investigate a change of basis set"); making the decision on the seven (2 December 2026: "We need to "know how to make the decision". We don't need to make the decision."); how the collapse works (1 December 2026: "it's not something we can or should attempt to solve as we build these papers"); the first paper (25 November 2026: "Ignore paper number 1.").
- [SPEC, read by program] list (d): d1, d2, d3, d4, d5 (5 items; it declares 5; numbered by position, the SPEC writes no labels).

### `particle-standing-waves` · How a particle can be described completely by standing waves

*SPEC:* `docs/particle-standing-waves/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 5 blockers (OBJ:GEOMETRY:GEO-X-11, OBJ:GEOMETRY:X-d, OBJ:GEOMETRY:X-e, OBJ:GEOMETRY:X-g, GAP-KEY:Q04:A4).

*Proofs tied to it ([PROOFS]):* 26 at statement level (to state 2, proved 24); 34 more at file level only (proved 34). Gate, statement level: GENERAL 12, NOT YET THROUGH THE PROOF GATE 10, SPECIFIC 2, INSTANCE 2.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (7).** - a1 **DERIVE-WHOLE** (T1, Claude; then T2): 3.1 in the general case on gww 3.4's types: ρ_a with the clock at the whole's place (gww 3.3; `object-geometry` G-g; the second clock on file, EXT-CLOCK UNTRACED, named as such); (iii) by c2; (vi) whether ρ_a is a property of the whole only; (vii) the two-store clause shown an instance of `attr-amount-of-energy` C3 with `object-geometry` G-e, or flagged SPECIFIC with its general statement named; (viii) whether T-04 is one definition; what the mathematics gives for a whole with shares with ONE-SUPPORT and without it (gww 3.6's two readings, neither chosen; A2 is the author's); Y_W with a named restriction and without one. Claude's: the clock is Part I's, the definitions the theory's own. - a2 **COMPLETE** (T1, Claude): 3.4 row by row over the 31 measured attributes, through `attr-standing-waves` 3.8's sort (cited), saying for each whether it factors through R_W on the files (one space; several taken together; M³ + M¹; the joint wave, which waits on a1 and H2; the Collapse; a preparation), and which direction of the test each row carries. - a3 The gate audit (`--decl`) of the 52 declarations the plan ties to this id at file level (the PORT table), citing each holder's verdict where one exists and naming the 18 with no holder (For the controller, 4). - a4 Sections 1, 2, 6 and the block on established physics from on-file text: §3.1's approved sentences word for word (H4); `pattern-overview`'s Section 1 cited (one copy only); Section 6 defines particle (a whole), history, block, restriction, the reading map, the description, and complete as 3.4 states it. - a5 Pictures P1 and P2 (code). - a6 The cross-reference lines for the alignment pass, listed, not written: `pattern-overview` n2 and the "Library" cell of its 3.4; `object-geometry` 3.5's "Also cited, not held" line; the label "GEO-X-11" on gww 3.5's FACTOR and 3.6's ONE-SUPPORT; `build-particle-overview` c1's `joint` GAP; the plan's waits_on lines (For the controller, 5). - a7 One physics derivation each for c1's restriction and for c2 and c3 (not load bearing).
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "no". The surveys' views: E: waits on the D-SPACE / D-JOINT question being settled by mathematics or observation (not a hint question); B: the two lines above (one definition of a whole; ρ_a) are what must change; D: the gate audit.
- [PROOFS] 12 GENERAL statements proved with no independent review named for them (review owed): `same_clock_iff_fdr_integral_zero`, `factor_nonneg`, `budget_iff`, `cap_iff_remainder`, `doublet_rest_size`, `neutrino_effective`, `photon_empty`, `rest_size`, `signed_binding`, `unit_charge_size`, `modal_minimum`, `whole_action_minimum`.
- [PROOFS] 11 GENERAL statements with no section on a physics-proofs page (physics proof owed): `factor_nonneg`, `budget_iff`, `cap_iff_remainder`, `doublet_rest_size`, `neutrino_effective`, `photon_empty`, `rest_size`, `signed_binding`, `unit_charge_size`, `modal_minimum`, `whole_action_minimum`.
- [PROOFS] 8 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `factors_on_fibres`, `product_image`, `whole_in_product`, `wave_exists_iff_wholeTurn`, `historical_electric_numerator`, `flavour_window_size`, `shared_sizes`, `spin_whole`.

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint (1), already with the author:** A4 (b1 under "For the author"). Nothing else here waits on him: D-SPACE or D-JOINT, and X-g, are for the mathematics or an observation (02_MAP: "That waits on mathematics or an observation, not a hint").
- [SPEC, read by program] it declares 1; it waits on b1 (= 04 A4 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 22)).
- [02a] Question 12 [HINT] Part II, 2 and Part IV, 19: is the wave's motion in M3,1 between collapses to be derived, or anchored on observations? (F2) Blocks: `wf-born-rule`, `object-geometry`, `particle-standing-waves`. [= 04 A4 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 22), by the crosswalk of plan/02_MAP.md]
- [02a] Question 26 [DECISION] (Parts VI to VIII) The instance requirement for the particles. (C7) Blocks: `build-particle-overview`, `quark-*`, `particle-*`, `pattern-*`, `bsm-*`, `particle-standing-waves`, `quark-attributes`. [= 04 A11 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 43), by the crosswalk of plan/02_MAP.md]
- [plan, by program] waits on: b1 (= 04 A4 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 22)) (its SPEC's list (b), with the join's waits that name an index id).
- [join, 4 December; superseded by its SPEC's list (b)] D-SPACE or D-JOINT settled by mathematics or observation (not a hint) | ρ_a of a named whole (GEO-X-11).

**(c) Lean proofs to write**

- [SPEC] **(c) Lean to write, in order (3):** 1 c2 (freeze now; a call; Claude drafts while Codex is out). 2 c1 (after `object-geometry` c2 and gww c3; Claude freezes and types). 3 c3 (after c1; a call). ROOT-L; build named modules only.
- [PROOFS] to state: `restriction_rate` (card c2 of `docs/particle-standing-waves/SPEC.md`).
- [PROOFS] to state: `whole_description_complete_iff` (card c3 of `docs/particle-standing-waves/SPEC.md`).
- [join] Lean missing: ρ_a for a named whole; physics proofs. [B, D]
- [files] Lean on file: read by program: 12 declarations named in its SPEC's gate tables are on file; modules or files named and on file: Gemini/B/Reconstruction.lean; plan\PROOFS.json ties 26 rows to it at statement level (proved 24, to state 2); 34 more at file level only
- [files] proof gate: read by program: its SPEC's gate tables give GENERAL 3, SPECIFIC 4 (names on file with a verdict; TR\docs\particle-standing-waves\SPEC.md); names in a gate-table row whose verdicts the program cannot assign one by one: product_image, common_history_subset, whole_in_product; plan\PROOFS.json at statement level: GENERAL 12, INSTANCE 2, NOT YET THROUGH THE PROOF GATE 10, SPECIFIC 2
- [join, 4 December] proof gate: never checked [D]

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by the author's word (7).** d1 How the collapse works, with D2's event maps, I03-TIME, I03-SPACE, (T), (S) and the CE example (1 December 2026): "We might want to put a note saying "How collapse works is out of scope of this document"." d2 Worked examples and toy calculations (3 December 2026): "My expectation is we will ONLY include specific toy calculations of worked examples once the thoery is completed." (§3.1's fixed-total example is `pattern-overview`'s toy box.) d3 Combining internal spaces (26 November 2026): "I disagree with your premise of combining internal spaces. We tried that and it didn't work." d4 The decision on the seven and on a tilt between two spaces (2 December 2026): "We need to "know how to make the decision". We don't need to make the decision." d5 The 26-dimension Geometry (2 December 2026): "We'll treat the 26D version as an earlier version which might provide hints." d6 A change of basis (1 December 2026): "after we finish, we can investigate a change of basis set". d7 The first paper (25 November 2026): "Ignore paper number 1."
- [SPEC, read by program] list (d): d1, d2, d3, d4, d5, d6, d7 (7 items; it declares 7).

### `quark-attributes` · The fundamental attributes of quarks

*SPEC:* `docs/quark-attributes/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 2 blockers (OBJ:GEOMETRY:GEO-X-17, OBJ:GRANULARITY:GRN-46).

*Proofs tied to it ([PROOFS]):* 19 at statement level (to state 1, frozen 1, proved 10, reviewed 7); 0 more at file level only (none). Gate, statement level: GENERAL 6, NOT YET THROUGH THE PROOF GATE 6, SPECIFIC 4, INSTANCE 3.

**(a) Solvable now**

- [SPEC] **(a) Solvable now** (inputs on file; B3 answered, msg_1427 and msg_1428): a1 the words (PORT 4); a2 the seven attributes as A2 and the approved table have them, with the decision section; a3 the November verdicts at their words (at95 K4, cu1, ap1); a4 the six values as the table above, the two holders of the Δ labels cited; a5 composition (3.4, 3.5) and the residual as a constraint check, Gell-Mann–Nishijima on the law list; a6 spin composition (3.6) at the README's strength, both identifications side by side; a7 the approved prose, copied word for word (PORT 2); a8 the block on established physics; a9 FOR CODEX (data; not general relativity, nothing against textbook physics): the Δ(1232) charge set at its sources, each member's charge with its label and its printed source line; the S5 tallies (574, 63, 511, 116, 458, 50, 38, 288, 282, 4) regenerated by script from `spincomp_ed3.json`; a10 the Collapse's workings set aside (d1). **Total: 10.**
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "in part". The surveys' views: E: can start: from the Lean, Baryon-Number-Constraints and II-unification Part B, with the thirds stated as on file (AUDIT_C row 1); D: waits on the gate audit; A: the particle hold (A6) for Parts VI and VII.
- [PROOFS] 1 statements frozen, proof not yet written: `bottom_share_family_goal`.
- [PROOFS] 4 GENERAL statements proved with no independent review named for them (review owed): `spin_degree_lattice`, `coherent_thirds`, `no_separate_up_spin`, `whole_wave_no_separate_up_spin`.
- [PROOFS] 6 GENERAL statements with no section on a physics-proofs page (physics proof owed): `delta_share_identity`, `pion_relations`, `spin_degree_lattice`, `coherent_thirds`, `no_separate_up_spin`, `whole_wave_no_separate_up_spin`.
- [PROOFS] 5 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `difference_alone_value`, `factors_on_fibres`, `electric_thirds`, `separated_electric`, `positive_subdivisions`.

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint:** none new. A5 (the spin sixths) has one home in the series, `pattern-spin`'s list (b), and is cited here (under "For the author", with what this document adds; its reading (a) is what would need c6). A11, B3 and A9 are decided on file and not asked (above). A7 (E7), which the plan joins to this id: no point here carries a length (the table's lengths are the up's c8, where A7 is asked). **Total: 0 here (A5 is counted at its holder).**
- [SPEC, read by program] it declares 0; it waits on no question.
- [02a] Question 19 [HINT] (Part VII, 35 and Part III, 10) The spin sixths. (E5) Blocks: `pattern-spin`, `quark-attributes`, `space-spin`, the six `quark-*`. [= 04 A5 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 26), by the crosswalk of plan/02_MAP.md]
- [02a] Question 25 [DECISION] The hold on particles (Parts VI and VII). (A6) Blocks: `build-particle-overview`, the six `quark-*`, `quark-attributes`, the eleven `particle-*`. [= 04 B3 (ANSWERED; plan\04_QUESTIONS_FOR_CHRIS.md line 69), by the crosswalk of plan/02_MAP.md]
- [02a] Question 26 [DECISION] (Parts VI to VIII) The instance requirement for the particles. (C7) Blocks: `build-particle-overview`, `quark-*`, `particle-*`, `pattern-*`, `bsm-*`, `particle-standing-waves`, `quark-attributes`. [= 04 A11 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 43), by the crosswalk of plan/02_MAP.md]
- [join, 4 December; superseded by its SPEC's list (b)] the gate audit of the Quarks Lean (D) | E5 (the spin sixths) for the spin part.

**(c) Lean proofs to write**

- [SPEC] **(c) Lean, in order** (cards; one Lean writer for the patterns root; none is general relativity or against textbook physics, unless the card says so): - c1 RE-POINT. In: `Composition`, `QuarkReading`, `SpinComposition`, `Confinement`, as built (statements and hashes unchanged). Out: the same statements importing only general files and Mathlib (`Quarks.Up.Spin`, `Quarks.Up.Flavour` → the general files of the up's c1); the G′ and "→" cards cite their holders. Pseudo: after the up's c1, re-point; search every caller before a copy leaves; build, axioms. Test: no import of `Quarks.<Flavour>.*` from these files; every remaining hash unchanged. Freeze now: yes. Codex: yes. - c2 ONE HOLDER. In: `net_count_integrality`, `net_counts` (mathematics, DERIVED; their reading on OPL-0107 UNTRACED, SIGNED-B IMPORT). Out: they hold the statement, the series' one holder (gate findings above); the up's `triality` follows with u = n_u − n_ū, d = n_d − n_d̄, the down's `net_turn` calls it, CC-E05 and `geometry-baryon-constraints` 3.6 (ii) cite it. Test: the up's frozen goal is unchanged and follows by substitution. Freeze now: yes. Codex: yes. - c3 THE Δ INSTANCES. In: the down's c2 (`family_inverse_goal`, every N, M, complete family, on H-ADD and DN_exhaust, UNTRACED); the Δ charges (DELTA-Q, IMPORT). Out: the five S cards above restated as "Instance of" c2 at the four Δ rows. Waits on the down's c2. Codex: yes. - c4 WIDEN-ANCHORS. In: u, d, P ∈ ℝ; H-ADD (u − d = 1, UNTRACED); the reversed share (reading 1, AS-P11, UNTRACED). Out: (i) for every proton total P, the antiproton relation −(2u + d) = −P holds exactly when 2u + d = P, and on H-ADD exactly one share pair meets it; (ii) its general counterexample (proof gate 5a): H-ADD alone does not fix the reversed total, over the whole class of share pairs off that one. `antiproton_closure` becomes the instance at AN-8's P = 1; `nucleon_inverse`, `real_nucleon_inverse` become instances of `two_and_one`; `difference_alone_value` stays as a toy calculation, listed. Test: the four old statements follow by substitution. Freeze now: yes. Codex: yes (algebra). - c5 CONSTRAINT LABELS. In: `classified_residual` (the library's `Roster.classified_residual`, the one holder of the residual's check: cited here, its docstring labelled; queue B2), `roster_distinct` (AS-P11, UNTRACED and IMPORT at source), `neutron_decay_totals` (contents IMPORT; the e⁻ and ν̄ charges OBSERVED), the S5 row certificates. Out: each docstring says "constraint check on listed assignments, not a claim of the theory"; no general statement for the residual. Freeze now: yes. Codex: yes. - c6 SPIN-UNITS. In: N ∈ ℤ. Out: e^{iπN/3} ∈ {1, −1} ⟺ 3 ∣ N (GRN-46's arithmetic, prose only today; SA-8's check table). Freeze now: yes as mathematics; needed (G7) only on A5's reading (a). Codex: yes. - c7 KERNEL: `leanchecker` on `Composition`, `QuarkReading`, `SpinComposition`, `Confinement`, `Patterns.Finite.Algebra`, `Roster`, module by module, after c1 to c5 (the method of QVET_2 L-3). - c8 `whole_charge_range` (general; **held here for the series**, moved whole from `bsm-pattern` card c2 by SERIES-ALIGN-3, queue B3: composition is this document's, and it comes earlier in the build order; `bsm-pattern` 2.4, n4 and `bsm-new-particles` cite it). *Name:* `Patterns.Finite.Totals.whole_charge_range` (the file of `bsm-pattern` c1). *Inputs:* u d : ℚ with u − d = 1 (H-ADD's step, a hypothesis); p q : ℕ (forward and reversed parts). *Output:* the set {Σ_{i<p} x_i − Σ_{j<q} y_j : x, y with values in {u, d}} equals {p·d − q·u + m : m ∈ ℕ, m ≤ p + q}. *Pseudo code:* (1) the forward total takes exactly p·u − k, k ≤ p (`Patterns.Finite.Algebra.delta_share_identity`, the step of `charge_at_position`, which is not called while its file imports a case file: c1 here); (2) the reversed total, the same with the sign reversed; (3) the sum of two integer intervals of step one is the interval from the sum of the least to the sum of the greatest (a Finset lemma or induction); a gap if Mathlib has none. *Test case:* possible; it worked when u = 2/3, d = −1/3 at (p, q) = (3, 0), (0, 3), (1, 1) give `signed_images`' three sets. *Freeze now:* yes. *Writer:* Codex (pure mathematics). Needed (G7) for `bsm-pattern` 2.4 at every number of parts. `signed_images` (class I above) is its instance. Cited, not cards here: the down's c2; the up's c8 (the join) and c9 (the thirds from the joint closing); `attr-standing-waves` C3, C5; `attr-antiparticle` C3. **Total: 8.**
- [PROOFS] to state: `existing_readings_carry_iff` (card C5 of `docs/attr-standing-waves/SPEC.md`).
- [join] Lean missing: QS-18 (never ran); gate audit; physics proofs. [D, E]
- [files] Lean on file: read by program: 43 declarations named in its SPEC's gate tables are on file; plan\PROOFS.json ties 19 rows to it at statement level (frozen 1, proved 10, reviewed 7, to state 1)
- [files] proof gate: read by program: its SPEC's gate tables give GENERAL 27, INSTANCE 10, SPECIFIC 6 (names on file with a verdict; TR\docs\quark-attributes\SPEC.md); plan\PROOFS.json at statement level: GENERAL 6, INSTANCE 3, NOT YET THROUGH THE PROOF GATE 6, SPECIFIC 4
- [join, 4 December] proof gate: never checked [D]

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by the author's word.** d1 The Collapse's workings: the up's d1 and the author's words of 1 December 2026 quoted there; neutron decay keeps its totals (arithmetic, `neutron_decay_totals`); which modes a whole holds through a decay (QMC-1 F4) is not derived here. d2 Worked examples: the up's d2 and the author's words of 3 December 2026 quoted there: the seven class-I statements and the toy calculation wait for his yes by name. d3 The decision on the seven: the author (2 December 2026): "We don't need to make the decision." **Total: 3.**
- [SPEC, read by program] list (d): d1, d2, d3 (3 items; it declares 3).

### `space-charge` · The electric charge space (K_Q)

*SPEC:* `docs/space-charge/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* Lean reviewed. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 8 blockers (OBJ:GEOMETRY:GEO-Q-5, OBJ:GEOMETRY:GEO-X-15, OBJ:GEOMETRY:GEO-X-5, OBJ:GEOMETRY:GEO-X-6, OBJ:GEOMETRY:Q-a, OBJ:GEOMETRY:Q-g, OBJ:GEOMETRY:X-c, OBJ:GRANULARITY:K-Q.8).

*Proofs tied to it ([PROOFS]):* 161 at statement level (to state 20, proved 59, reviewed 82); 487 more at file level only (frozen 32, proved 455). Gate, statement level: NOT YET THROUGH THE PROOF GATE 125, SPECIFIC 17, GENERAL 15, INSTANCE 4.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (5):** the reviews of the 47 cards "PROVED, review pending" and the re-audit of A.5, A.15, A.105; build `main` ("NOT COMPILED (R04)") and relabel include lines 01 to 07 (selector; DEF Q-1; the axiom); bring labels and lines to the edition (GEO Q-a to Q-k now at lines 477 to 487; Q-e a pointer to AN-1; K-Q.5 a pointer to TRIP-DOMAIN; PRINCIPLES v0.6; DEF's "BLOCKED" on gaps 10, 28, 29, 41: cite the proved Lean); the established-physics block; nine physics derivations (2.2, 2.3, 2.5, 2.6, 2.7, 2.8, 2.10, 2.11, 2.12). After D3: move the read-back cards and v0.2's 2.11.
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "in part". The surveys' views: B: can start: bring the article v0.2 up to v0.6 and today's files (msg_1105: "yes"); A: cannot: A4 (the verdict on the electric sample) and A3; C: as a final document cannot: the proof gate on its cards and his approval of the template (msg_1035 answer 2); D: the gate audit.
- [PROOFS] 4 GENERAL statements proved with no independent review named for them (review owed): `electric_whole_turn`, `trip_electric_minimum`, `electric_realization`, `electric_whole`.
- [PROOFS] 15 GENERAL statements with no section on a physics-proofs page (physics proof owed): `electric_energy_bound`, `free_evolution_conserves`, `mode_bound`, `mode_bound_eq_iff`, `oscillator_invariants`, `empty_signal`, `signed_cosine_readout`, `momentum_density`, `delta_share_identity`, `pion_relations`, `single_mode_realizable`, `electric_whole_turn`, and 3 more (PROOFS.json, filter by id).
- [PROOFS] 105 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `dot_D`, `electric_equality_case`, `eps_R`, `evolveMode_invariants`, `signed_return_iff`, `signed_turn_integral`, `third_phase_multipliers`, `whole_turn_charge`, `circulation_expand`, `cosine_moment_integral`, `dirichlet_spectrum`, `hasDerivAt_wave`, and 93 more (PROOFS.json, filter by id).

**(b) Not solvable without a hint**

- [SPEC] - **(b) Not solvable without a hint (6):** b1 the Form (gap 42); b2 the phase of one trip; b3 a finite sum of modes (gaps 32 to 34); b4 a composite's charge (Q5c); b5 τ_Q's clock; b7 the index's sentence. In full below. b6 the antiparticle (Q3b) has left the list: it is answered on file (QVET_1 SC-b6: msg_937, msg_940, msg_941), a task DT-6 (`attr-antiparticle`, list (b) and a2); its answer is cited under "For the author". Not this document's: the electric force (Q6a, Q6b, QB2), to `force-electrostatic-overlap`. Waits on observation, no question (the author, 30 November 2026: "The science can tell us"): TRIP-DOMAIN, stated on both domains.
- [SPEC, read by program] it declares 6; it waits on b1, b2, b3, b4, b5, b7.
- [02a] Question 17 [HINT] (Part III, 11 to 17) "How it sharpens the account of gravity". (B2) Blocks: `space-charge`, `space-spin`, `space-colour`, `space-flavour`, `space-charge-coupling`. [= 04 A8 (WITHDRAWN; plan\04_QUESTIONS_FOR_CHRIS.md line 35), by the crosswalk of plan/02_MAP.md]
- [plan, by program] waits on: b1 | b2 | b3 | b4 | b5 | b7 (its SPEC's list (b), with the join's waits that name an index id).
- [join, 4 December; superseded by its SPEC's list (b)] A4: is the electric sample the one he likes (A) | the proof gate on its 132 cards (C, D) | his approval of the template, msg_1035 answer 2 as policy.json gives it (C).

**(c) Lean proofs to write**

- [SPEC] - **(c) Lean to write, in order (6):** c4, c3, c1 (calls of `object-geometry` c1: queue S1), c2, c5 (a citation of `Pilot.P.Lemmas`: queue F4), c6 (moved here from `bsm-new-particles`: queue N1); all freezable now; c1's physical reading waits on b5.
- [PROOFS] to state: `clockChange_modal` (card c1 of `docs/space-charge/SPEC.md`).
- [PROOFS] to state: `clock_change_canonical` (card c5 of `docs/space-colour/SPEC.md`).
- [PROOFS] to state: `electric_form_not_unique` (card c2 of `docs/space-charge/SPEC.md`).
- [PROOFS] to state: `fixed_of_rowspan` (card c5 of `docs/space-charge/SPEC.md`).
- [PROOFS] to state: `mirror_modal` (card c3 of `docs/space-charge/SPEC.md`).
- [PROOFS] to state: `modal_spectrum_realizable` (card c6 of `docs/space-charge/SPEC.md`).
- [PROOFS] to state: `modal_totals_kept` (card c1 of `docs/object-geometry/SPEC.md`).
- [PROOFS] to state: `needed_of_dual` (card c5 of `docs/space-charge/SPEC.md`).
- [PROOFS] to state: `select_form_electric` (card c2 of `docs/space-charge/SPEC.md`).
- [PROOFS] to state: `turning_const_of_whole` (card C4 of `docs/attr-standing-waves/SPEC.md`; card c4 of `docs/space-charge/SPEC.md`).
- [PROOFS] to state: `Q.MOM.FE` (the seed register `wf/register.json`, outcome 'open', source status 'BLOCKED').
- [PROOFS] to state: `Q.ROW.1-110` (the seed register `wf/register.json`, outcome 'open', source status 'BLOCKED').
- [PROOFS] to state: `Q.SCALE.tests.D.covariance` (the seed register `wf/register.json`, outcome 'open', source status 'BLOCKED').
- [PROOFS] to state: `Q.SPECT.modalsums` (the seed register `wf/register.json`, outcome 'open', source status 'BLOCKED').
- [PROOFS] to state: `W.TRACE.QCFIGE.Q` (the seed register `wf/register.json`, outcome 'open', source status 'BLOCKED').
- [PROOFS] to state: `derive.CU-P11` (the seed register `wf/register.json`, outcome 'open', source status 'the summary's item 5').
- [PROOFS] to state: `derive.P1-P4.P6` (the seed register `wf/register.json`, outcome 'open', source status 'the summary's item 5').
- [PROOFS] to state: `derive.P5` (the seed register `wf/register.json`, outcome 'open', source status 'the summary's item 5').
- [PROOFS] to state: `q-O1` (the seed register `wf/register.json`, outcome 'open', source status 'BLOCKED').
- [PROOFS] to state: `q-O4` (the seed register `wf/register.json`, outcome 'open', source status 'BLOCKED', waits on: the clause 'with shared calibration covariances retained' waits on the covariances (gap 37, the author's entry 6); its disjointness clauses are q-O4.disjoint (proved, WF-08 r1)).
- [join] Lean missing: gate audit; re-audit of the 43 repaired statements; physics proofs; Lean for the admissions not written. [D]
- [files] Lean on file: read by program: 5 declarations named in its SPEC's gate tables are on file; plan\PROOFS.json ties 161 rows to it at statement level (proved 59, reviewed 82, to state 20); 487 more at file level only
- [files] proof gate: read by program: its SPEC's gate tables give GENERAL 4, SPECIFIC 1 (names on file with a verdict; TR\docs\space-charge\SPEC.md); plan\PROOFS.json at statement level: GENERAL 15, INSTANCE 4, NOT YET THROUGH THE PROOF GATE 125, SPECIFIC 17
- [join, 4 December] proof gate: never checked against the gate (audit not run on ROOT-L) [D]

**(d) Set aside by his word**

- [SPEC] - **(d) Set aside by the author (3):** gap 31 (2 December 2026: "set it aside."); gaps 37 and 38 (2 December 2026: "yes to both"); gap 40's covariance clause waits on 37. `views\lists.md` still shows (d) "None".
- [SPEC, read by program] list (d): d1, d2, d3 (3 items; it declares 3; numbered by position, the SPEC writes no labels).

### `unit-electric-charge` · The unit of electric charge

*SPEC:* `docs/unit-electric-charge/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 1 blocker (OBJ:GEOMETRY:GEO-X-17).

*Proofs tied to it ([PROOFS]):* 29 at statement level (to state 7, frozen 2, proved 13, reviewed 7); 0 more at file level only (none). Gate, statement level: NOT YET THROUGH THE PROOF GATE 26, INSTANCE 1, GENERAL 1, SPECIFIC 1.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (8).** a1 Sections 1 to 3 and 6 for 2.1 to 2.3, 2.5, 2.6 (i) and (ii) from the called results, at the labels of the premise table below. a2 C-U1 and C-U2 (Codex: T1, T2, then the Lean writer after the freeze). a3 The relabel c3. a4 Sources (Codex): each observation read at its primary source at every printed digit with its uncertainty (full precision): Dylla and King 1973, Bressi et al. 2011, Baumann et al. 1988, LaRue, Fairbank and Hebard 1977, Halyo 2000 (the one drop near 0.29 e that Lee 2002 did not confirm), Lee 2002, Kim 2007, the microsphere search of 2014, Saminadayar 1997, de-Picciotto 1997, Anderson 1933, STAR 2011, AMS 2018, Rochester and Butler 1947; Millikan 1913 and 1916 as AN-1 and AN-7 already hold them; and the date and exact words of the page's "action anchor" hint from its archive file (msg_1089's note places the author's words on 7 November, with other wording). a5 The decision section and the block on established physics (Claude). a6 Two physics derivations (C-U1, C-U2). a7 The words (below). a8 For the controller: `space-charge` (secondary 5) and `pattern-charge` (secondary 4) list this page as their secondary document; since msg_1353 it is an index document: their lines point here (done on 5 December 2026 by SERIES-ALIGN-2 item 5).
- [plan] not part of the join of 4 December: its entry was added from its SPEC (Added Saturday 5 December 2026, 22:06 PST (by date) by PLAN-REGISTER-SYNC, from the SPEC alone. Not part of the survey join of 4 December: no can_start, feeds, holds or survey_views; the SPEC carries ).
- [PROOFS] 2 statements frozen, proof not yet written: `CircleTurn_goal`, `ColourTurn_goal`.
- [PROOFS] 1 GENERAL statements proved with no independent review named for them (review owed): `electric_whole_turn`.
- [PROOFS] 1 GENERAL statements with no section on a physics-proofs page (physics proof owed): `electric_whole_turn`.
- [PROOFS] 19 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `signed_turn_integral`, `third_phase_multipliers`, `whole_turn_charge`, `circular_witness`, `sector_scaling`, `signed_shares`, `three_senses`, `wholeTurn_iff`, `collapse_keeps_of_conservation`, `closing_of_two_pi`, `cycle_action`, `cycle_wave_exists_iff`, and 7 more (PROOFS.json, filter by id).

**(b) Not solvable without a hint**

- [SPEC] - **(b) Not solvable without a hint: none.** Every candidate is answered on file or is a task: the trip's phase (QVET_1 SC-b2, DT-2: n1); the whole or each mode (msg_865: n2); which cycle (TURN-Q, a task of the selector and of C-U1: n3); a composite's charge (QVET_1 SC-b4, DT-4: n5); κ_Q's uncertainty (QVET_1 SC-D5, QVET_2 PC-3: read at the source); A9, A11 (decided on file), B3 (answered). Searches under "For the author".
- [SPEC, read by program] it declares 0; it waits on no question.

**(c) Lean proofs to write**

- [SPEC] - **(c) Lean to write, in order (2 + relabel).** c1 C-U1 (freeze now). c2 C-U2 (freeze now). c3 the relabel (freeze now). Root: `LEAN\patterns\`, after the current writer of that root.
- [PROOFS] to state: `clockChange_modal` (card c1 of `docs/space-charge/SPEC.md`).
- [PROOFS] to state: `domain_tests_general` (card C3 of `docs/attr-standing-waves/SPEC.md`).
- [PROOFS] to state: `existing_readings_carry_iff` (card C5 of `docs/attr-standing-waves/SPEC.md`).
- [PROOFS] to state: `mirror_modal` (card c3 of `docs/space-charge/SPEC.md`).
- [PROOFS] to state: `tripPhase_not_implied_general` (card C2 of `docs/attr-standing-waves/SPEC.md`).
- [PROOFS] to state: `turn_action_general` (card C1 of `docs/attr-standing-waves/SPEC.md`).
- [PROOFS] to state: `turning_const_of_whole` (card C4 of `docs/attr-standing-waves/SPEC.md`; card c4 of `docs/space-charge/SPEC.md`).
- [files] Lean on file: read by program: plan\PROOFS.json ties 29 rows to it at statement level (frozen 2, proved 13, reviewed 7, to state 7)
- [files] proof gate: read by program: plan\PROOFS.json at statement level: GENERAL 1, INSTANCE 1, NOT YET THROUGH THE PROOF GATE 26, SPECIFIC 1

**(d) Set aside by his word**

- [SPEC] - **(d) Set aside by the author (4).** d1 How the collapse works: "We might want to put a note saying "How collapse works is out of scope of this document"." (1 December 2026); the totals kept in every collapse stay in scope (3.6). d2 Worked examples and toy calculations: "My expectation is we will ONLY include specific toy calculations of worked examples once the thoery is completed." (3 December 2026). d3 Making the decision on the seven: "We don't need to make the decision." (2 December 2026). d4 The first paper: never opened or cited (the page's comparison links the second paper only, a HINT source).
- [SPEC, read by program] list (d): d1, d2, d3, d4 (4 items; it declares 4).

### `space-spin` · The spin space (K_S)

*SPEC:* `docs/space-spin/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* Codex draft checked. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 7 blockers (OBJ:COLLAPSE:S-8, OBJ:GEOMETRY:GEO-X-15, OBJ:GEOMETRY:S-a, OBJ:GEOMETRY:S-b, OBJ:GRANULARITY:GRN-46, OBJ:GRANULARITY:K-S.10, OBJ:GRANULARITY:K-S.9).

*Proofs tied to it ([PROOFS]):* 71 at statement level (to state 11, frozen 5, proved 54, reviewed 1); 339 more at file level only (frozen 23, proved 291, reviewed 25). Gate, statement level: NOT YET THROUGH THE PROOF GATE 38, GENERAL 23, INSTANCE 10.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (9).** a1 T1 and T2 for S1 (Δ_K first), S2, S5; then Codex drafts (division 4a). S4 only on C6's route. a2 S3 with its holder (H1). a3 (Claude) DT-5 on K_S: at one place τ_S is the clock of the observer on a platform at the packet's place (QVET_1 SC-b5); the moving packet through `moving_observer_reads` and `attr-handedness` C4; and DT-7 (2.10). a4 the reviews: the GENERAL Lean above; whether `spin_axis_witness_goal_closed` closes its claim ("not yet checked"); the gate verdict of `Pilot.Closed.S_CHART_forms`, `_curv`, `_orbit` (not read here; `_scalar`'s is GENERAL, read by `particle-higgs`, and it is held here: queue HG2); the 6 repair-round statements not yet re-audited. a5 (the Lean writer, no proof change) "Instance of" docstrings for the instance row and the register's spin rows; the up file's re-proofs become calls (H7). a6 labels to the edition: C-LIFT AXIOM (K-S.3); s_S = ħ by AN-1 and X-h; H2 to H5. a7 (Codex, sources) S6's inputs at their sources, every printed digit and uncertainty: Werner 1975, Stern and Gerlach 1922 (no uncertainties in the extraction on file), Einstein and de Haas 1915, Barnett 1915, Beck 1919. a8 one physics derivation for each proof in the minimum set (S1, S2, S3, S5 and the GENERAL Lean in the chain; none exists). a9 (Claude) the PORT: the introduction word for word with the standing exception, L1 to L10, the construction page's words, the figures, the block on established physics.
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "in part". The surveys' views: B: can start: its Layer 2 and 3, the published spin Granularity paper and the DOMAIN file are on file; A: cannot: A4 and A3; D: the gate audit.
- [PROOFS] 5 statements frozen, proof not yet written: `projective_phase_lift_goal`, `round_character_complete_goal`, `round_character_multiplicity_goal`, `round_character_spectrum_goal`, `spin_metric_family_goal`.
- [PROOFS] 18 GENERAL statements proved with no independent review named for them (review owed): `inertia_zero_iff`, `bounded_scalar`, `chart_connection_forms`, `chart_curvature_integral`, `invariant_is_constant`, `spin_clock_energy_derivative`, `bloch_identity`, `doublet_allocations`, `doublet_vector_square`, `spin_character_parity`, `spin_degree_lattice`, `Pilot.ForAll.spin_shape_every_member`, and 6 more (PROOFS.json, filter by id).
- [PROOFS] 18 GENERAL statements with no section on a physics-proofs page (physics proof owed): `inertia_zero_iff`, `bounded_scalar`, `chart_connection_forms`, `chart_curvature_integral`, `invariant_is_constant`, `spin_clock_energy_derivative`, `bloch_identity`, `doublet_allocations`, `doublet_vector_square`, `spin_character_parity`, `spin_degree_lattice`, `Pilot.ForAll.spin_shape_every_member`, and 6 more (PROOFS.json, filter by id).
- [PROOFS] 27 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `signed_turn_integral`, `beta_integral`, `bounded_scalar_velocity`, `doublet_fringe`, `hopfIntegral_radial`, `spin_highest_norm`, `spin_witness_values`, `doublet_operator_square`, `spin_bidegree_count`, `spin_event_balance`, `spin_event_numbers`, `spin_weight_count`, and 15 more (PROOFS.json, filter by id).

**(b) Not solvable without a hint**

- [SPEC] - **(b) Not solvable without a hint: none new (0).** What is not yet understood is a task for the mathematics or waits on an observation (2.12).
- [SPEC, read by program] it declares 0; it waits on no question.
- [02a] Question 17 [HINT] (Part III, 11 to 17) "How it sharpens the account of gravity". (B2) Blocks: `space-charge`, `space-spin`, `space-colour`, `space-flavour`, `space-charge-coupling`. [= 04 A8 (WITHDRAWN; plan\04_QUESTIONS_FOR_CHRIS.md line 35), by the crosswalk of plan/02_MAP.md]
- [02a] Question 19 [HINT] (Part VII, 35 and Part III, 10) The spin sixths. (E5) Blocks: `pattern-spin`, `quark-attributes`, `space-spin`, the six `quark-*`. [= 04 A5 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 26), by the crosswalk of plan/02_MAP.md]
- [join, 4 December; superseded by its SPEC's list (b)] A4 and A3 (A) | the gate audit (D).

**(c) Lean proofs to write**

- [SPEC] - **(c) Lean to write, in order (7):** S3 (calls of `object-geometry` c1 (ii): queue S1; freeze with it), S1 ((ii) to (iv) frozen; the rest after T1), S2, S5 (after S1), S6 (to state; waits on `build-particle-overview` c2), S4 (freeze now; written only on C6's route), S7 (freeze now; pure mathematics, Codex; moved here: queue HG5).
- [PROOFS] to state: `clock_change_canonical` (card c5 of `docs/space-colour/SPEC.md`).
- [PROOFS] to state: `clock_reading_modal_general` (card S3 of `docs/space-spin/SPEC.md`).
- [PROOFS] to state: `existing_readings_carry_iff` (card C5 of `docs/attr-standing-waves/SPEC.md`).
- [PROOFS] to state: `modal_energy_sum` (card c3 of `docs/object-geometry/SPEC.md`).
- [PROOFS] to state: `modal_totals_kept` (card c1 of `docs/object-geometry/SPEC.md`).
- [PROOFS] to state: `projective_phase_lift` (card S4 of `docs/space-spin/SPEC.md`).
- [PROOFS] to state: `round_character_harmonics` (card S1 of `docs/space-spin/SPEC.md`).
- [PROOFS] to state: `select_form_spin` (card S6 of `docs/space-spin/SPEC.md`).
- [PROOFS] to state: `spin_modal_waves` (card S2 of `docs/space-spin/SPEC.md`).
- [PROOFS] to state: `squashed_character_dispersion` (card S5 of `docs/space-spin/SPEC.md`).
- [PROOFS] to state: `turn_signs_agree` (card S7 of `docs/space-spin/SPEC.md`).
- [join] Lean missing: gate audit; re-audit of the 43 repaired statements; physics proofs; Lean for the admissions not written. [D]
- [files] Lean on file: read by program: 36 declarations named in its SPEC's gate tables are on file; plan\PROOFS.json ties 71 rows to it at statement level (frozen 5, proved 54, reviewed 1, to state 11); 339 more at file level only
- [files] proof gate: read by program: its SPEC's gate tables give GENERAL 12, INSTANCE 13 (names on file with a verdict; TR\docs\space-spin\SPEC.md); names in a gate-table row whose verdicts the program cannot assign one by one: amplitude_symmetry, Pilot.P.Constants, k_ΩS, k_sS, wc_ΩS, wc_sS, n_cS_beat, n_cS_flip, Pilot.Fits.SpinShape; plan\PROOFS.json at statement level: GENERAL 23, INSTANCE 10, NOT YET THROUGH THE PROOF GATE 38
- [join, 4 December] proof gate: never checked against the gate (audit not run on ROOT-L) [D]

**(d) Set aside by his word**

- [SPEC] - **(d) Set aside by the author (4).** d1 the Collapse's workings: CE's analyser event, trigger, branch selection and reset (COL-33; spin S-4; V1, V2 as its sampling); the author (1 December 2026), quoted in `pattern-overview` d1 (registry 2.1); the totals kept (A3) and the odds (THEORY_COMMON §2a) stay. d2 worked examples and toy calculations: the j = 3/2 release example (`pattern-spin` d2); CE's worked event; the construction page's model-unit fixture, packet–rotor trajectory and exterior table at r/L = 2, 3, 5, 10 (one round body: G3, G4); GRN-44's fillings: the author (3 December 2026), quoted in `pattern-overview` d2. d3 approximations: the construction page §17's "local low-speed expansion of the center action" (the author, 3 December 2026: "We need to remove them because I can't think of a valid reason to use an approximation."); its general form, every speed, is `attr-amount-of-energy` 3.3 (E3) and Document 6, 3.5 (ii), cited. d4 the basis of the seven spaces (GEO X-c): the author (1 December 2026): "after we finish, we can investigate a change of basis set".
- [SPEC, read by program] list (d): d1, d2, d3, d4 (4 items; it declares 4).

### `space-colour` · The colour space (K_C)

*SPEC:* `docs/space-colour/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* derivation checked. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 14 blockers (OBJ:COLLAPSE:C-1, OBJ:COLLAPSE:COL-35, OBJ:GEOMETRY:C-a, OBJ:GEOMETRY:C-b, OBJ:GEOMETRY:C-e, OBJ:GEOMETRY:C-f, OBJ:GEOMETRY:GEO-C-5, OBJ:GEOMETRY:GEO-X-17, OBJ:GEOMETRY:GEO-X-4, OBJ:GEOMETRY:GEO-X-5, OBJ:GRANULARITY:GRN-50, OBJ:GRANULARITY:K-C.1, OBJ:GRANULARITY:K-C.3, OBJ:GRANULARITY:K-C.7).

*Proofs tied to it ([PROOFS]):* 84 at statement level (to state 7, frozen 4, proved 73); 359 more at file level only (frozen 16, proved 318, reviewed 25). Gate, statement level: NOT YET THROUGH THE PROOF GATE 51, GENERAL 20, INSTANCE 13.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (9):** a1 the gate verdicts above into Sections 4 and 5; docstrings "Instance of" (the Lean writer). a2 labels and lines to the edition: CC-P04 → DEF C-1 (DEFINITION); TRIP-PHASE, ROUTE-TURN, EXIST-READING already AXIOM; the docstrings "The unit s_C is not calibrated" (`same_lattice_up_to_unit`) and CONFINE-1's "registry entry 3.4" → one unit s = ħ (K-C.4), under which J ∈ sℤ and 2J ∈ sℤ are different lattices (`pattern-colour` L2 lists them; the fix is here); GEO's v_C (C-b) and the Pilot's and GRN's ν_C named as one set of constants (v_C = a_Cν_C); CC-P05's J_* and the trial ratio J/J_* kept as a preparation's normalization, not a unit. a3 one independent audit of the pilot's `colour_fibre_function_space_goal_closed` and of the three repair-round colour statements. a4 G2 checks: `colour_cycle_actions` as an instance of `attr-standing-waves` C1 (V = ℂ^S as a real space, D = i·diag(band)); `colour_closings` already calls the axiom's 3.1. a5 2.12, the gravity section: T1 DERIVE-KC-GRAVITY (Claude; it touches gravity), DT-7's colour instance from on-file statements only. a6 2.13, the decision section, from on-file statements. a7 physics derivations, one per Lean proof held here: 2.2, 2.3, 2.4, 2.6, 2.7, 2.8, 2.10, 2.11, and c1 to c5. a8 the established-physics block. a9 the word check of the carried prose (L1 to L9) and Figures A to C.
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "in part". The surveys' views: B: can start, with the gravity section waiting on B2; the admission written as MISSING with the file's 'Stopped at' line; A: cannot: A4 and A3; D: the gate audit.
- [PROOFS] 4 statements frozen, proof not yet written: `colour_fibre_function_space_goal`, `inertia_modal_identification_goal`, `full_energy_transform_goal`, `ColourTurn_goal`.
- [PROOFS] 20 GENERAL statements proved with no independent review named for them (review owed): `colour_fibre`, `band_signed_action`, `colour_cone`, `colour_directional_unique`, `colour_fixed_action_floor`, `colour_two_band_realization`, `c_ranks`, `rank_no_rows`, `local_on_complete`, `circuit_closing_excludes_zero`, `circuit_closing_imp_double`, `colour_closings`, and 8 more (PROOFS.json, filter by id).
- [PROOFS] 20 GENERAL statements with no section on a physics-proofs page (physics proof owed): `colour_fibre`, `band_signed_action`, `colour_cone`, `colour_directional_unique`, `colour_fixed_action_floor`, `colour_two_band_realization`, `c_ranks`, `rank_no_rows`, `local_on_complete`, `circuit_closing_excludes_zero`, `circuit_closing_imp_double`, `colour_closings`, and 8 more (PROOFS.json, filter by id).
- [PROOFS] 44 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `chart_forms`, `chart_period`, `chart_return_iff`, `colour_fixed_action`, `direction_vector`, `directional_sums`, `free_evolution_isometry`, `harmonic_frequency`, `harmonic_twisted_iff`, `leaf_reading`, `leaf_reading_range`, `opposite_drives_power`, and 32 more (PROOFS.json, filter by id).

**(b) Not solvable without a hint**

- [SPEC] - **(b) Not solvable without a hint: none new.** What is not yet understood is a task for the mathematics or waits on an observation: - **n1** which cycle reads colour (K-C.1, GEO C-e, COL C-1, `ColourTurn_goal`; the general admission, `object-granularity` c6, moved from `build-particle-overview` c3: queue G3): c6. Catalog: searched "which cycle of the colour space is its internal turn read by the standing-wave axiom"; nearest OBJ:GRANULARITY:TRIP-PHASE, `CollapseFromObservation.Trips.colour_closings`, MSG:857. - **n2** the derivation of the Form (CC-P01, CC-P02; DT-8, the Form of a general internal space, GEO-X-5, X-15 PROSE ONLY): c6. Catalog: searched "selector for the colour Form marked circle sign-reversing return select_form colour"; nearest `BuildParticleOverview.select_form` (draft, with sorry), GEO-C-2, `harmonic_twisted_iff`. - **n3** τ_C against a frame's clock (GEO-C-5 MISSING; DT-5, msg_888's hint). Catalog: searched "the colour clock tau_C identification with the frame clock"; nearest GEO.C.spectrum, GEO-C-3, NYC-8. - **n4** which waves make their own trips (TRIP-DOMAIN; EP-12): the author (30 November 2026): "The science can tell us". - **n5** whether every physical wave is a finite sum of modes (DT-3; GRN-U): it decides c2. Catalog: searched "completeness of half-integer exponentials Parseval twisted L2 colour function space fibre"; nearest `colour_fibre_function_space_goal`, REP:L:LEAN-2B_report. - **n6** a signed colour reading of a tagged whole, h ↦ s_C(h) (CB1): an observation; `pattern-colour` n2. - **n7** how a colour wave produces the rates of CL1 to CL3: `pattern-colour` n3. - **n8** the local factor the overlap inside one whole gives on K_C: `unify-strong` a5, cited. Joined, not asked again: B8 (the colour introduction beyond the orthogonality sentence); A7 (a_C is a length: `lib-anchors`); A2 (whether a separation enters: `unify-strong` b1). Decided on file, not asked: A9 (his words of 2 December, quoted in the decision section below); A11 (the proof gate; the author, 3 December 2026: "Every single proof needs to be in the general case"); B3 (the author, 5 December 2026: "We don't just have to do the cosmology right now, we can work on all the docs in the series." and msg_1428); SC-D4 (QVET_1: ANSWERED ON FILE by the proof gate; its task is DT-8); B2 (QVET_1: a derivation task in each space document, DT-7). Searched: "colou?r" (14 messages, msg_106 to msg_1077/1078; in the December archive only msg_1326 and msg_1328, the index), "tilt|orthogon" (msg_23, msg_104, msg_660, msg_1085, msg_1105), "fourier" (msg_112), "selector|constraint based" (msg_1045, msg_1077), in both archives; none answers n1 to n8. Catalog: searched "the energy of the colour wave as an entry of the complete amount of energy and gravity"; nearest MSG:427, MSG:114, MSG:116 (DT-7's sources).
- [SPEC, read by program] it declares 0; it waits on no question.
- [02a] Question 17 [HINT] (Part III, 11 to 17) "How it sharpens the account of gravity". (B2) Blocks: `space-charge`, `space-spin`, `space-colour`, `space-flavour`, `space-charge-coupling`. [= 04 A8 (WITHDRAWN; plan\04_QUESTIONS_FOR_CHRIS.md line 35), by the crosswalk of plan/02_MAP.md]
- [join, 4 December; superseded by its SPEC's list (b)] A4 and A3 (A) | the gate audit (D).

**(c) Lean proofs to write**

- [SPEC] - **(c) Lean to write, in order (6):** c1, c3, c4, c5 (freeze now; Codex); c2 (freeze now; Codex; only if n5 leaves infinite sums); c6 (derivation first; Claude). Called after quark-up's c1, not new: the up's colour Lemma in this document's general file.
- [PROOFS] to state: `clock_change_canonical` (card c5 of `docs/space-colour/SPEC.md`).
- [PROOFS] to state: `colour_forward_rows` (card c4 of `docs/space-colour/SPEC.md`).
- [PROOFS] to state: `colour_wave_cone` (card c1 of `docs/space-colour/SPEC.md`).
- [PROOFS] to state: `holonomy_circle_bridge` (card c2 of `docs/space-colour/SPEC.md`).
- [PROOFS] to state: `lines_free_at_reading` (card c3 of `docs/space-colour/SPEC.md`).
- [PROOFS] to state: `modal_totals_kept` (card c1 of `docs/object-geometry/SPEC.md`).
- [PROOFS] to state: `select_form_colour` (card c6 of `docs/space-colour/SPEC.md`).
- [join] Lean missing: gate audit; re-audit of the 43 repaired statements; physics proofs; Lean for the admissions not written. [D]
- [files] Lean on file: read by program: 58 declarations named in its SPEC's gate tables are on file; modules or files named and on file: Variation, Spectra, TripsColour; plan\PROOFS.json ties 84 rows to it at statement level (frozen 4, proved 73, to state 7); 359 more at file level only
- [files] proof gate: read by program: its SPEC's gate tables give GENERAL 23, INSTANCE 15 (names on file with a verdict; TR\docs\space-colour\SPEC.md); plan\PROOFS.json at statement level: GENERAL 20, INSTANCE 13, NOT YET THROUGH THE PROOF GATE 51
- [join, 4 December] proof gate: never checked against the gate (audit not run on ROOT-L) [D]

**(d) Set aside by his word**

- [SPEC] - **(d) Set aside by the author (4):** d1 the Collapse's workings (registry 2.1): the author (1 December 2026): "We might want to put a note saying "How collapse works is out of scope of this document"." The event map of K_C and the support of the intrinsic colour event (COL C-4) leave; the totals kept and the odds (THEORY_COMMON §2a) stay. d2 worked examples: the author (3 December 2026): "My expectation is we will ONLY include specific toy calculations of worked examples once the thoery is completed." The instances above and the construction page's two sources (§10) and three-line preparation (§13) wait for his yes by name. d3 the 26-dimension version: the author (2 December 2026): "We'll treat the 26D version as an earlier version which might provide hints." Its colour rows (NYC-2, 4, 8, 9, 11, 12: SU(3) invariants, −4/3, β function) are hints only; so is the older six-coordinate sphere (wp21_colour, 16 November). d4 the basis of the seven (X-c): the author (1 December 2026): "after we finish, we can investigate a change of basis set".
- [SPEC, read by program] list (d): d1, d2, d3, d4 (4 items; it declares 4).

### `space-flavour` · The flavour space (K_F)

*SPEC:* `docs/space-flavour/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 13 blockers (OBJ:COLLAPSE:COL-36, OBJ:COLLAPSE:F-1, OBJ:COLLAPSE:F-5, OBJ:GEOMETRY:F-a, OBJ:GEOMETRY:F-c, OBJ:GEOMETRY:GEO-F-6, OBJ:GEOMETRY:GEO-X-15, OBJ:GEOMETRY:GEO-X-17, OBJ:GRANULARITY:GRN-55, OBJ:GRANULARITY:K-1.3, OBJ:GRANULARITY:K-F.1, OBJ:GRANULARITY:K-F.3, OBJ:GRANULARITY:K-F.7); through object-geometry, build-particle-overview, quark-up.

*Proofs tied to it ([PROOFS]):* 70 at statement level (to state 10, frozen 1, proved 58, reviewed 1); 346 more at file level only (frozen 20, proved 311, reviewed 15). Gate, statement level: NOT YET THROUGH THE PROOF GATE 46, GENERAL 14, SPECIFIC 9, INSTANCE 1.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (9).** a1 T1 and T2 for c1, c2, c4, f1, f2, f3 (general first); Codex drafts the Lean from the cards (division 4a). a2 (Claude; Part I) the one joint check, run once: `pattern-flavour` a6 = `attr-mixing` a2 = `quark-up` c4: is MX-P05's clock half an instance of `moving_observer_reads` (f_O = f/γ), and does anything on file carry H = γE_* for an energy carried by the moving whole? The result is held at 3.11. a3 (Claude) DT-5 on K_F: τ_F at one place is the clock of the observer on a platform at the wave's place (QVET_1 SC-b5; the author, 30 November 2026: "curvature is a function of m3,1 not m3,m1,<internal spaces>"); the moving case from a2. a4 (Claude) DT-7 for K_F: section 3.13. a5 the reviews of the GENERAL Lean above, the five re-audits, the two statuses brought up. a6 (the Lean writer, after the cards and `quark-up` c1) re-point the SPECIFIC rows and the Pilot constants as "Instance of"; cite the up file's statements by their new names. a7 labels to the edition: P4 a DEFINITION; the admission the axiom on K-F.1 with s = ħ (K-F.4, K-X.2, AN-1); P1 to P3 stay UNTRACED (selected); DEF F-1's own table still says "UNTRACED today" (a second holder; the later word, msg_1043, leads). a8 one physics derivation for each proof in the minimum set (c1, c2, c4, f1 to f3, and the general Lean of 3.3, 3.6, 3.9, 3.11, 3.12). a9 the words and the PORT list L1 to L9; Figures A to C; the established-physics block (Claude).
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "in part". The surveys' views: B: can start, with the gravity section waiting on B2; A: cannot: A4 and A3; D: the gate audit.
- [PROOFS] 1 statements frozen, proof not yet written: `full_energy_transform_goal`.
- [PROOFS] 14 GENERAL statements proved with no independent review named for them (review owed): `momentum_hamiltonian`, `carried_flavour_clock`, `flavour_period_iff`, `flight_high_speed`, `flight_inverse`, `flight_phase`, `pure_wave_energy`, `reflection_sign`, `registered_neutral_copy`, `shortest_return`, `single_line_constant`, `zero_reversal_rate`, and 2 more (PROOFS.json, filter by id).
- [PROOFS] 14 GENERAL statements with no section on a physics-proofs page (physics proof owed): `momentum_hamiltonian`, `carried_flavour_clock`, `flavour_period_iff`, `flight_high_speed`, `flight_inverse`, `flight_phase`, `pure_wave_energy`, `reflection_sign`, `registered_neutral_copy`, `shortest_return`, `single_line_constant`, `zero_reversal_rate`, and 2 more (PROOFS.json, filter by id).
- [PROOFS] 36 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `phase_witness_constant`, `flavour_modes_orthonormal`, `sine_orthogonality`, `flavour_energy_const`, `flavour_euler`, `flavour_variation`, `f_matched_ceiling`, `f_frequency_row_same`, `f_successive_ranks`, `full_energy_transform_goal`, `dirichlet_spectrum_interval_goal_closed`, `coord_fixed_of_combination`, and 24 more (PROOFS.json, filter by id).

**(b) Not solvable without a hint**

- [SPEC] - **(b) Not solvable without a hint: none new (0).** What is not yet understood is a task for the mathematics or waits on an observation (2.15 below).
- [SPEC, read by program] it declares 0; it waits on no question.
- [02a] Question 17 [HINT] (Part III, 11 to 17) "How it sharpens the account of gravity". (B2) Blocks: `space-charge`, `space-spin`, `space-colour`, `space-flavour`, `space-charge-coupling`. [= 04 A8 (WITHDRAWN; plan\04_QUESTIONS_FOR_CHRIS.md line 35), by the crosswalk of plan/02_MAP.md]
- [join, 4 December; superseded by its SPEC's list (b)] A4 and A3 (A) | the gate audit (D).

**(c) Lean proofs to write**

- [SPEC] - **(c) Lean to write, in order (8):** c2, c4, f2, f3, f1, c1 (all freezable after T1; c1 is the K_F instance of `object-geometry` c4, written as calls of it: queue S1; its (iv) after c4 (iii)'s derivation), c3 (to state; waits on `build-particle-overview` c2), c5 (to state; Claude, Part I's clock; moved here: queue NE2).
- [PROOFS] to state: `carried_action_substitution` (card c4 of `docs/space-flavour/SPEC.md`).
- [PROOFS] to state: `clock_change_canonical` (card c5 of `docs/space-colour/SPEC.md`).
- [PROOFS] to state: `existing_readings_carry_iff` (card C5 of `docs/attr-standing-waves/SPEC.md`).
- [PROOFS] to state: `fixed_end_interval_general` (card c4 of `docs/object-geometry/SPEC.md`; card c1 of `docs/space-flavour/SPEC.md`).
- [PROOFS] to state: `flavour_phase_read_by_observer` (card c5 of `docs/space-flavour/SPEC.md`).
- [PROOFS] to state: `modal_energy_sum` (card c3 of `docs/object-geometry/SPEC.md`).
- [PROOFS] to state: `modal_totals_kept` (card c1 of `docs/object-geometry/SPEC.md`).
- [PROOFS] to state: `phase_safe_reading` (card c2 of `docs/space-flavour/SPEC.md`).
- [PROOFS] to state: `select_form_flavour` (card c3 of `docs/space-flavour/SPEC.md`).
- [PROOFS] to state: `tag_share_general` (card f1 of `docs/attr-mixing/SPEC.md`; card f1 of `docs/space-flavour/SPEC.md`).
- [join] Lean missing: gate audit; re-audit of the 43 repaired statements; physics proofs; Lean for the admissions not written. [D]
- [files] Lean on file: read by program: 14 declarations named in its SPEC's gate tables are on file; plan\PROOFS.json ties 70 rows to it at statement level (frozen 1, proved 58, reviewed 1, to state 10); 346 more at file level only
- [files] proof gate: read by program: its SPEC's gate tables give GENERAL 3, SPECIFIC 10 (names on file with a verdict; TR\docs\space-flavour\SPEC.md); plan\PROOFS.json at statement level: GENERAL 14, INSTANCE 1, NOT YET THROUGH THE PROOF GATE 46, SPECIFIC 9
- [join, 4 December] proof gate: never checked against the gate (audit not run on ROOT-L) [D]

**(d) Set aside by his word**

- [SPEC] - **(d) Set aside by the author (6).** d1 the Collapse's workings, so the map of an intrinsic flavour event (COL F-4) and branch selection: the author (1 December 2026): "We might want to put a note saying "How collapse works is out of scope of this document"." (registry 2.1); the totals kept (A3) stay. d2 worked examples and toy calculations: the author (3 December 2026): "My expectation is we will ONLY include specific toy calculations of worked examples once the thoery is completed." (the J₁ = s/2 wave, the matched-action family J_* (P5), the published and two-port preparations, I-fl V3's numbers). d3 the weak mechanism behind FL4: the author (30 November 2026), "yes", to "(a) The weak force (Part F) waits until both gravity and the strong force are finished. I recommend yes." d4 approximations: the author (3 December 2026): "We need to remove them because I can't think of a valid reason to use an approximation." (the phase "to leading order as ℓ/H"; `flight_high_speed` is exact and stays). d5 the basis of the seven spaces (GEO X-c): the author (1 December 2026): "after we finish, we can investigate a change of basis set". d6 the first paper: the author (25 November 2026): "Ignore paper number 1."; nothing here rests on it.
- [SPEC, read by program] list (d): d1, d2, d3, d4, d5, d6 (6 items; it declares 6).

### `space-inertia` · The inertia space (K_I)

*SPEC:* `docs/space-inertia/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* derivation checked. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 8 blockers (OBJ:GEOMETRY:GEO-X-13, OBJ:GEOMETRY:GEO-X-17, OBJ:GEOMETRY:I-a, OBJ:GRANULARITY:GRN-60, OBJ:GRANULARITY:K-1.3, OBJ:GRANULARITY:K-I.1, OBJ:GRANULARITY:K-I.3, OBJ:GRANULARITY:K-I.6); through object-geometry, particle-w.

*Proofs tied to it ([PROOFS]):* 72 at statement level (to state 6, frozen 3, proved 59, reviewed 4); 332 more at file level only (frozen 14, proved 303, reviewed 15). Gate, statement level: NOT YET THROUGH THE PROOF GATE 29, GENERAL 28, INSTANCE 12, SPECIFIC 3.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (9).** a1 (Claude; clock rates) T1 DERIVE-I-CLOCK, then T2: (i) DT-5 on K_I (QVET_1 SC-b5): τ_I is the clock of the observer moving with the centre at its place; (ii) the K_I instance of the one joint check (`space-flavour` a2 = `pattern-flavour` a6 = `attr-mixing` a2 = `quark-up` c4): are IP3's clock and GEO-I-3's k substitutions into `moving_observer_reads`; (iii) GEO.centre's H_A and its condition, restated on SA-5 and Document 6's clock step and bridge; (iv) what C3 gives for part (γ), with NONNEG-BIND and without it. It may stop, and says where. a2 (Claude; general relativity) T1 DERIVE-I-SHARPEN (DT-7 on K_I): 2.12, then T2. a3 T1 for c1; Codex drafts c1 and c2 (4a); one Claude T2. a4 SEL-I, the selector of K_I's Form (the author, 2 December 2026: "If we need it, we can ask Codex for the selctor which is the logic we used."; model SEL-01): targets IN1 to IN3 and I-1's reading; its verdict at its strength (sufficient, or unique), with any other Form that meets every target; Codex, Claude review; IP3's clock half is a1's. a5 (the Lean writer; no proof change) the gate table's docstrings "Instance of"; `Analysis.Inertia`'s header: IP3's clock as SA-5 with A3-M named; the case-file lemmas to a general module (with `pattern-inertia` a2). a6 reviews owed: the GENERAL Lean above against the gate (none was), the three re-audits, whether the Parseval closure closes I.MODE.superpose and `full_energy_transform_goal`. a7 (the controller) labels to the edition: the Form as the selector's output; K-I.4; C as AN-2 and GEO-I-3's c as C; DEF IN1's "at low speed P = (D/C²)V" becomes the exact ∂P/∂V at V = 0 (d4); the two holders of E₀ and of IP3's clock (H4, H5). a8 one physics derivation each for c1, c2 and the GENERAL Lean of 3.2 to 3.4 (3.6's are `attr-amount-of-energy`'s; 3.7's are Part I's). a9 Section 1 (the summary word for word, L1 to L12 listed), the pictures, the block on established physics, the word check of the carried prose.
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "in part". The surveys' views: B: can start, with the gravity section waiting on B2 (for K_I the files name E₀/c²); A: cannot: A4 and A3; D: the gate audit.
- [PROOFS] 3 statements frozen, proof not yet written: `inertia_centre_vector_goal`, `inertia_modal_identification_goal`, `full_energy_transform_goal`.
- [PROOFS] 24 GENERAL statements proved with no independent review named for them (review owed): `inertia_positive_range`, `inertia_zero_iff`, `periodic_spectrum`, `profile_normalization`, `euler_periodic`, `inertia_energy_const`, `inertia_euler`, `inertia_means_persist`, `inertia_variation`, `waveEnergy_hasDerivAt`, `zero_of_energy_zero`, `higgs_preparation_combination`, and 12 more (PROOFS.json, filter by id).
- [PROOFS] 26 GENERAL statements with no section on a physics-proofs page (physics proof owed): `force_on_every_carrier`, `inertia_positive_range`, `inertia_zero_iff`, `periodic_spectrum`, `profile_normalization`, `euler_periodic`, `inertia_energy_const`, `inertia_euler`, `inertia_means_persist`, `inertia_variation`, `momentum_density`, `waveEnergy_hasDerivAt`, and 14 more (PROOFS.json, filter by id).
- [PROOFS] 23 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `discrete_mean`, `energy_double`, `standing_action`, `standing_energy`, `profiles_orthogonal`, `inertia_centre_vector_goal`, `inertia_modal_identification_goal`, `factors_on_fibres`, `inertia_doubling`, `full_energy_transform_goal`, `C_by_candidates`, `cI_clock`, and 11 more (PROOFS.json, filter by id).

**(b) Not solvable without a hint**

- [SPEC] - **(b) Not solvable without a hint: none (0).** What is not yet understood is a task for the mathematics or waits on an observation (2.14).
- [SPEC, read by program] it declares 0; it waits on no question.
- [join, 4 December; superseded by its SPEC's list (b)] A4 and A3 (A) | the gate audit (D).

**(c) Lean proofs to write**

- [SPEC] - **(c) Lean to write, in order (2):** c2 (calls of `object-geometry` c6: queue R1; freeze with it); c1 (after T1). c3 is not needed (DERIVE-INERTIA-A1, G-3; CHECK-DERIVE-INERTIA-A1, test 4).
- [PROOFS] to state: `circle_modes_general` (card c6 of `docs/object-geometry/SPEC.md`).
- [PROOFS] to state: `circle_profiles_any_phase` (card c2 of `docs/space-inertia/SPEC.md`).
- [PROOFS] to state: `clock_change_canonical` (card c5 of `docs/space-colour/SPEC.md`).
- [PROOFS] to state: `existing_readings_carry_iff` (card C5 of `docs/attr-standing-waves/SPEC.md`).
- [PROOFS] to state: `inertia_admitted_image` (card c1 of `docs/pattern-inertia/SPEC.md`; card c1 of `docs/space-inertia/SPEC.md`).
- [PROOFS] to state: `modal_totals_kept` (card c1 of `docs/object-geometry/SPEC.md`).
- [join] Lean missing: gate audit; re-audit of the 43 repaired statements; physics proofs; Lean for the admissions not written. [D]
- [files] Lean on file: read by program: 83 declarations named in its SPEC's gate tables are on file; modules or files named and on file: Variation, Spectra; plan\PROOFS.json ties 72 rows to it at statement level (frozen 3, proved 59, reviewed 4, to state 6); 332 more at file level only
- [files] proof gate: read by program: its SPEC's gate tables give GENERAL 37, INSTANCE 22, SPECIFIC 2 (names on file with a verdict; TR\docs\space-inertia\SPEC.md); plan\PROOFS.json at statement level: GENERAL 28, INSTANCE 12, NOT YET THROUGH THE PROOF GATE 29, SPECIFIC 3
- [join, 4 December] proof gate: never checked against the gate (audit not run on ROOT-L) [D]

**(d) Set aside by his word**

- [SPEC] - **(d) Set aside by the author (7).** d1 how the Collapse works, so the inertia event map (I03-TIME, I03-SPACE): the author (1 December 2026): "We might want to put a note saying "How collapse works is out of scope of this document"."; the totals kept (A3) stay. d2 worked examples and toy calculations: the author (3 December 2026): "My expectation is we will ONLY include specific toy calculations of worked examples once the thoery is completed." (the construction's spring test of two copies in model units, IP5 and IP6; the numbers of the summary's animation; GEO-I-3's moving and two-store numbers; the two-store toy `inertia_two_carriage_value`, which the author quoted in msg_886; K-I.2's two-mode example; the normalized example, I.EXTRA.481; the witness above every listed energy). d3 where the rest-energy equivalent sits: the author (3 December 2026): "For now, we don't know how the universe encodes the rest energy. We can forshadow that we have a manuscript in progress to show how". d4 approximations ("low-speed limit", "nonrelativistic limit", "at low speed", N5's first-order bounds): the author (3 December 2026): "We need to remove them because I can't think of a valid reason to use an approximation."; the exact derivative at V = 0 and the tensor at every V stay. d5 the basis of the seven (X-c): the author (1 December 2026): "after we finish, we can investigate a change of basis set". d6 the first paper: the author (25 November 2026): "Ignore paper number 1."; nothing here rests on it. d7 the 26-dimension Geometry (its NYC-6, the W and Z rest energies, whose statement is held by `particle-w` WZ-3: queue W1): the author (2 December 2026): "We'll treat the 26D version as an earlier version which might provide hints."
- [SPEC, read by program] list (d): d1, d2, d3, d4, d5, d6, d7 (7 items; it declares 7).

### `space-gravitational-coupling` · The gravitational-coupling space (K_G)

*SPEC:* `docs/space-gravitational-coupling/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 13 blockers (OBJ:COLLAPSE:COL-38, OBJ:COLLAPSE:G-1, OBJ:GEOMETRY:G-a, OBJ:GEOMETRY:G-e, OBJ:GEOMETRY:GEO-X-14, OBJ:GEOMETRY:GEO-X-15, OBJ:GEOMETRY:GEO-X-17, OBJ:GEOMETRY:X-m, OBJ:GRANULARITY:GRN-65, OBJ:GRANULARITY:K-G.1, OBJ:GRANULARITY:K-G.2, OBJ:GRANULARITY:K-G.5, OBJ:GRANULARITY:K-G.6); through object-geometry, build-particle-overview.

*Proofs tied to it ([PROOFS]):* 50 at statement level (to state 8, frozen 2, proved 36, reviewed 4); 332 more at file level only (frozen 11, proved 279, reviewed 42). Gate, statement level: NOT YET THROUGH THE PROOF GATE 20, GENERAL 18, SPECIFIC 11, INSTANCE 1.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (10).** a1 T1 and T2 for c1 and c2 (general first); Codex drafts the Lean from the cards (division 4a). a2 (Claude; general relativity) DERIVE-TIDE, T1 for c3, then its T2. a3 (Claude; general relativity) DERIVE-RELEASE, T1 for c4, then its T2; it replaces the route of `pattern-gravitational-coupling` n4; after it, what OC-25's η values bound on λ_G (AN-9: "not worked out"). a4 (Claude) DT-5 on K_G: τ_G at one place is the clock of the observer on a platform at the receiver's place (QVET_1 SC-b5; msg_888); the moving receiver from `moving_observer_reads`. a5 (Claude) DT-7 for K_G: section 2.13 written. a6 the reviews of the GENERAL Lean above (T5), the re-audit of the repaired statements among the wave claims moving here, the claims page's statuses brought up. a7 (the Lean writer, after c1 and c2) re-point `gc_orientation_ratios` and the one-mode statements as "Instance of", the Pilot K_G constants as instances of the register; mark `g_design_rank_general` superseded (H7). a8 labels to the edition: G-2 a DEFINITION (msg_1043); GP2 to GP4 stay UNTRACED (selected); the unit on K_G is the axiom with s = ħ (K-G.3, K-X.2, AN-1), not "UNTRACED"; GP1's metric reading IMPORT, replaced by c3; the external moment's expansion out, `attr-amount-of-energy` 3.7 in; "held receiver" to "a receiver on a platform". a9 one physics derivation for each proof in the minimum set (c1 to c4; the GENERAL Lean of 3.1 to 3.4 and 3.12). a10 the words and the PORT list L1 to L12; Figures A to C; the claim box and the established-physics block (Claude).
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "in part". The surveys' views: B: can start (the files name λ_G and the tide for its gravity section); A: cannot: A4 and A3; D: the gate audit.
- [PROOFS] 2 statements frozen, proof not yet written: `external_moment_bound_goal`, `stroke_series_goal`.
- [PROOFS] 14 GENERAL statements proved with no independent review named for them (review owed): `carried_residual`, `tidal_differential`, `periodic_spectrum`, `chart_connection_forms`, `chart_curvature_integral`, `receiver_energy_power`, `receiver_euler`, `receiver_variation`, `waveEnergy_hasDerivAt`, `gc_cos_squares`, `gc_frequency_families`, `gc_tide_reading_zero`, and 2 more (PROOFS.json, filter by id).
- [PROOFS] 15 GENERAL statements with no section on a physics-proofs page (physics proof owed): `force_on_every_carrier`, `carried_residual`, `tidal_differential`, `periodic_spectrum`, `chart_connection_forms`, `chart_curvature_integral`, `receiver_energy_power`, `receiver_euler`, `receiver_variation`, `waveEnergy_hasDerivAt`, `gc_cos_squares`, `gc_frequency_families`, and 3 more (PROOFS.json, filter by id).
- [PROOFS] 12 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `gc_stroke_exists`, `gc_stroke_unique`, `stroke_energy`, `fixed_action_elimination`, `stroke_energy_identity`, `external_moment_bound_goal`, `stroke_series_goal`, `gc_orientation_ratios`, `gc_ratio_30_60`, `gc_torque_inverse`, `coord_fixed_of_combination`, `row_needed`.

**(b) Not solvable without a hint**

- [SPEC] - **(b) Not solvable without a hint: none new (0).** What is not yet understood is a task for the mathematics or waits on an observation (2.15).
- [SPEC, read by program] it declares 0; it waits on no question.
- [join, 4 December; superseded by its SPEC's list (b)] A4 and A3 (A) | the gate audit (D).

**(c) Lean proofs to write**

- [SPEC] - **(c) Lean to write, in order (5):** c1, c2 ((i) to (v) calls of `object-geometry` c6: queue R1; (vi), (vii) freezable now), c3, c4 (after their T1), c5 (to state; waits on `build-particle-overview` c2).
- [PROOFS] to state: `circle_modes_general` (card c6 of `docs/object-geometry/SPEC.md`).
- [PROOFS] to state: `clock_reading_modal_general` (card S3 of `docs/space-spin/SPEC.md`).
- [PROOFS] to state: `existing_readings_carry_iff` (card C5 of `docs/attr-standing-waves/SPEC.md`).
- [PROOFS] to state: `receiver_circle_modes_general` (card c2 of `docs/space-gravitational-coupling/SPEC.md`).
- [PROOFS] to state: `receiver_frequency_ratio_general` (card c1 of `docs/space-gravitational-coupling/SPEC.md`).
- [PROOFS] to state: `release_of_a_tide_dependent_store` (card c4 of `docs/space-gravitational-coupling/SPEC.md`).
- [PROOFS] to state: `select_form_gc` (card c5 of `docs/space-gravitational-coupling/SPEC.md`).
- [PROOFS] to state: `tide_of_each_observer` (card c3 of `docs/space-gravitational-coupling/SPEC.md`).
- [join] Lean missing: gate audit; re-audit of the 43 repaired statements; physics proofs; Lean for the admissions not written. [D]
- [files] Lean on file: read by program: 23 declarations named in its SPEC's gate tables are on file; plan\PROOFS.json ties 50 rows to it at statement level (frozen 2, proved 36, reviewed 4, to state 8); 332 more at file level only
- [files] proof gate: read by program: its SPEC's gate tables give GENERAL 14, SPECIFIC 7 (names on file with a verdict; TR\docs\space-gravitational-coupling\SPEC.md); names in a gate-table row whose verdicts the program cannot assign one by one: gc_orientation_ratios; plan\PROOFS.json at statement level: GENERAL 18, INSTANCE 1, NOT YET THROUGH THE PROOF GATE 20, SPECIFIC 11
- [join, 4 December] proof gate: never checked against the gate (audit not run on ROOT-L) [D]

**(d) Set aside by his word**

- [SPEC] - **(d) Set aside by the author (5).** d1 the Collapse's workings, so the intrinsic K_G event (COL G-4: admission, support, map, recipients), the event map and I03-TIME, I03-SPACE: the author (1 December 2026): "We might want to put a note saying "How collapse works is out of scope of this document"." (registry 2.1); the totals kept (A3) stay. d2 worked examples and toy calculations: the author (3 December 2026): "My expectation is we will ONLY include specific toy calculations of worked examples once the thoery is completed." (GP5's rotor and GP6's stroke with its 7/5, its work 0.163727964788 and its Airy values; the removal history; the half-amplitude stroke; GP1's cosh(kx) profile; the sensitivity estimate at r = 6.4 × 10⁶ m). d3 approximations: the author (3 December 2026): "We need to remove them because I can't think of a valid reason to use an approximation." (the second-order external moment; "at monopole order"; the slow-change reading of the action under a changing tide). d4 the basis of the seven (GEO X-c): the author (1 December 2026): "after we finish, we can investigate a change of basis set". d5 the first paper: the author (25 November 2026): "Ignore paper number 1."; nothing here rests on it.
- [SPEC, read by program] list (d): d1, d2, d3, d4, d5 (5 items; it declares 5).

### `space-charge-coupling` · The charge-coupling space (K_E)

*SPEC:* `docs/space-charge-coupling/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 9 blockers (OBJ:COLLAPSE:COL-39, OBJ:COLLAPSE:E-1, OBJ:GEOMETRY:E-a, OBJ:GEOMETRY:GEO-X-15, OBJ:GEOMETRY:GEO-X-17, OBJ:GRANULARITY:GRN-70, OBJ:GRANULARITY:K-E.1, OBJ:GRANULARITY:K-E.2, OBJ:GRANULARITY:K-E.5); through force-electrostatic-overlap, space-charge, unit-electric-charge, build-particle-overview, quark-up.

*Proofs tied to it ([PROOFS]):* 52 at statement level (to state 8, frozen 2, proved 42); 279 more at file level only (frozen 7, proved 255, reviewed 17). Gate, statement level: NOT YET THROUGH THE PROOF GATE 25, GENERAL 17, INSTANCE 8, SPECIFIC 2.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (9).** a1 T1 and T2 for e1, e2, e4 (general first); Codex drafts the Lean from the cards (division 4a); e3 is a Mathlib call (Codex). a2 the reviews of the GENERAL Lean above; the re-audit of the five repair-round statements; the claims' statuses brought up. a3 (Claude) DT-5 for K_E: τ_E is the apparatus clock K_Q keeps (EQP1, GEO-E-4), so the answer held for K_Q (QVET_1 SC-b5; the author (30 November 2026): "curvature is a function of m3,1 not m3,m1,<internal spaces>") is cited, not derived twice (H6). a4 (Claude) DT-7 for K_E: section 2.14. a5 labels to the edition: EQP4's "the reading is the attribute" → DEFINITION E-1 (msg_1043) with the functions of 3.4; EQP1 to EQP3, EQP4's form and EQP5 stay UNTRACED (selected; no selector); q = κ_QJ_Q a DEFINITION (DEF Q-1); s = ħ (K-E.3, K-X.2, AN-1). a6 (the Lean writer, after the cards and `quark-up` c1) re-point `receiver_power`, `neutral_controller_zero`, the up file's K_E statements and the Pilot constants as "Instance of". a7 one physics derivation for each proof in the minimum set (e1, e2, e4, and the general Lean of 3.2, 3.7, 3.8, 3.11, 3.13); `pattern-charge-coupling` a6 sends those of its 3.2 and 3.9 here. a8 (Claude) the words and the PORT list L1 to L8; Figures A to C; the established-physics block. a9 the withheld tests of the five measurements (E.N5) as e4's test cases (Codex).
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "in part". The surveys' views: B: can start, with the gravity section waiting on B2; A: cannot: A4 and A3; D: the gate audit.
- [PROOFS] 2 statements frozen, proof not yet written: `ec_pulse_endpoint_goal`, `stationary_branch_exists_goal`.
- [PROOFS] 17 GENERAL statements proved with no independent review named for them (review owed): `neutral_controller_zero`, `receiver_centre_fixed_controls`, `stationary_receiver`, `zero_mixed_derivative`, `periodic_spectrum`, `profile_normalization`, `profile_overlap`, `chart_connection_forms`, `chart_curvature_integral`, `ec_receiver_euler`, `euler_periodic`, `ec_force_derivative`, and 5 more (PROOFS.json, filter by id).
- [PROOFS] 17 GENERAL statements with no section on a physics-proofs page (physics proof owed): `neutral_controller_zero`, `receiver_centre_fixed_controls`, `stationary_receiver`, `zero_mixed_derivative`, `periodic_spectrum`, `profile_normalization`, `profile_overlap`, `chart_connection_forms`, `chart_curvature_integral`, `ec_receiver_euler`, `euler_periodic`, `ec_force_derivative`, and 5 more (PROOFS.json, filter by id).
- [PROOFS] 17 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `chart_return_iff`, `standing_action`, `standing_energy`, `radial_comparison`, `receiver_force_image`, `receiver_power`, `profiles_orthogonal`, `ec_pulse_endpoint_goal`, `stationary_branch_exists_goal`, `ec_two_mode_samples`, `factors_on_fibres`, `coord_fixed_of_combination`, and 5 more (PROOFS.json, filter by id).

**(b) Not solvable without a hint**

- [SPEC] - **(b) Not solvable without a hint: none new (0).** What is not yet understood is a task for the mathematics or waits on an observation (2.16).
- [SPEC, read by program] it declares 0; it waits on no question.
- [02a] Question 17 [HINT] (Part III, 11 to 17) "How it sharpens the account of gravity". (B2) Blocks: `space-charge`, `space-spin`, `space-colour`, `space-flavour`, `space-charge-coupling`. [= 04 A8 (WITHDRAWN; plan\04_QUESTIONS_FOR_CHRIS.md line 35), by the crosswalk of plan/02_MAP.md]
- [join, 4 December; superseded by its SPEC's list (b)] A4 and A3 (A) | the gate audit (D).

**(c) Lean proofs to write**

- [SPEC] - **(c) Lean to write, in order (5):** e1, e2, e4 (freezable after T1; e2 (i) to (iii), e4 (i), (ii) now), e3 (a Mathlib call; now), e5 (to state; waits on `build-particle-overview` c2).
- [PROOFS] to state: `circle_modes_general` (card c6 of `docs/object-geometry/SPEC.md`).
- [PROOFS] to state: `clock_change_canonical` (card c5 of `docs/space-colour/SPEC.md`).
- [PROOFS] to state: `existing_readings_carry_iff` (card C5 of `docs/attr-standing-waves/SPEC.md`).
- [PROOFS] to state: `receiver_rows_from_forward` (card e4 of `docs/space-charge-coupling/SPEC.md`).
- [PROOFS] to state: `registered_sector` (card e2 of `docs/space-charge-coupling/SPEC.md`).
- [PROOFS] to state: `select_form_charge_coupling` (card e5 of `docs/space-charge-coupling/SPEC.md`).
- [PROOFS] to state: `stationary_branch_exists` (card e3 of `docs/space-charge-coupling/SPEC.md`).
- [PROOFS] to state: `uniform_turning_receiver` (card e1 of `docs/space-charge-coupling/SPEC.md`).
- [join] Lean missing: gate audit; re-audit of the 43 repaired statements; physics proofs; Lean for the admissions not written. [D]
- [files] Lean on file: read by program: 38 declarations named in its SPEC's gate tables are on file; plan\PROOFS.json ties 52 rows to it at statement level (frozen 2, proved 42, to state 8); 279 more at file level only
- [files] proof gate: read by program: its SPEC's gate tables give GENERAL 23, INSTANCE 5 (names on file with a verdict; TR\docs\space-charge-coupling\SPEC.md); names in a gate-table row whose verdicts the program cannot assign one by one: receiver_power, neutral_controller_zero, ec_zero_coupling, neutral, neutral_impulse, no_centre_force, centre_state_free; plan\PROOFS.json at statement level: GENERAL 17, INSTANCE 8, NOT YET THROUGH THE PROOF GATE 25, SPECIFIC 2
- [join, 4 December] proof gate: never checked against the gate (audit not run on ROOT-L) [D]

**(d) Set aside by his word**

- [SPEC] - **(d) Set aside by the author (5).** d1 the Collapse's workings: the receiver-initiated event (COL E-5) and the event map; the author (1 December 2026): "We might want to put a note saying "How collapse works is out of scope of this document"." (registry 2.1); the totals kept (A3) stay. d2 worked examples and toy calculations: the author (3 December 2026): "My expectation is we will ONLY include specific toy calculations of worked examples once the thoery is completed." (the controller pulse, printed W = 0.0411758988559 E₀ in I-ec and 0.041175898856 E₀ on the pattern page; I-ec EQ-G11's six runs; K-E.4's two readings; the up file's pulses). d3 approximations: the author (3 December 2026): "We need to remove them because I can't think of a valid reason to use an approximation." (N6's first-order resolution bounds; I-ec EQ-G10's linearized perturbation about a trajectory; its Lyapunov bound is exact and stays). d4 the basis of the seven spaces (GEO X-c): the author (1 December 2026): "after we finish, we can investigate a change of basis set". d5 the first paper: the author (25 November 2026): "Ignore paper number 1."; nothing here rests on it.
- [SPEC, read by program] list (d): d1, d2, d3, d4, d5 (5 items; it declares 5).

### `attr-exclusion` · Exclusion and the complete state of two electrons

*SPEC:* `docs/attr-exclusion/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* Codex draft checked. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 3 blockers (OBJ:COLLAPSE:COL-35, OBJ:COLLAPSE:COL-37, OBJ:GRANULARITY:GRN-9); through attr-standing-waves.

*Proofs tied to it ([PROOFS]):* 24 at statement level (to state 12, frozen 2, proved 9, reviewed 1); 0 more at file level only (none). Gate, statement level: NOT YET THROUGH THE PROOF GATE 18, GENERAL 5, INSTANCE 1.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (6).** a1: T1 for C1 to C11 (every input on file: EX §§9 to 14, CHECK_ex1 F1 to F7). a2: Codex Lean drafts of C1 to C11 after the freeze. a3: one physics derivation per card (none exists). a4: E1 to E5 written as calls, never re-proved. a5 (Codex, sources): the VIP values read at their source at every printed digit (2721 ± 52, 2742 ± 52, −21 ± 73 counts; 14 510 minutes each; 7.564 to 7.894 keV), the twelve DOIs re-resolved. a6: the six toy boxes recomputed at full precision, each saying how many digits it shows (the page shows 10.2418, 0.52703: display roundings).
- [plan] not part of the join of 4 December: its entry was added from its SPEC (Added Saturday 5 December 2026, 22:06 PST (by date) by PLAN-REGISTER-SYNC, from the SPEC alone. Not part of the survey join of 4 December: no can_start, feeds, holds or survey_views; the SPEC carries ).
- [PROOFS] 2 statements frozen, proof not yet written: `round_character_multiplicity_goal`, `round_character_spectrum_goal`.
- [PROOFS] 2 GENERAL statements proved with no independent review named for them (review owed): `additive_unit_interval_linear`, `literal_separation`.
- [PROOFS] 2 GENERAL statements with no section on a physics-proofs page (physics proof owed): `additive_unit_interval_linear`, `literal_separation`.
- [PROOFS] 6 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `doublet_fringe`, `spin_highest_norm`, `sphere_period`, `transition_circuit`, `wholeTurn_iff`, `wholeTurn_pos_ge`.

**(b) Not solvable without a hint**

- [SPEC] - **(b) Not solvable without a hint: none.** Not yet understood, tasks for the mathematics (rule 10; no question): the wave of several patterns (EX-P05: the Geometry of the joint pattern); one sign per kind (EX-P06) and the admissible direction-free pair for every kind (EX-P07): the Granularity of the joint pattern (EX-A07: "Determining whether 𝒜_s contains a member is the task for the Granularity of the joint pattern"); one pattern becoming two: the Geometry and Collapse of parent and daughters (with `collapse-decay` 3.1, whose daughters carry no joint amplitude yet); a direction-free source carrying action (C8 (i)); the particle reading of one wave of action ns; integer-spin and travelling patterns (`particle-photon`); interacting atoms, solids and stars. Searched: "exclusion|pauli|fermion|boson|two electrons|same state|spin.?statistic|exchange sign|antisymmetr", "identical|tensor product|joint wave|wave of (the|a) pair" in both archives (found msg_62, msg_88, msg_670, msg_682, msg_683 (the session's paragraph), msg_684, msg_686, msg_691; nothing after 27 November); `04_QUESTIONS_FOR_CHRIS.md` (A9, A11, B3 only touch it, none open for it), QVET_1, QVET_2 (no hit); the two report folders by file name ("exclu", "exchange", "pauli", "identical"): none; Lean declarations by name: only `excl_iff_same_site`, `literal_separation`, `pair_exchange` (below). Catalog: searched "two identical electrons cannot share one complete state exclusion"; nearest: IDX:attr-exclusion, MSG:683, DEF Part 8. Searched "a direction-free pair wave unchanged by every common rotation is admissible for every kind"; nearest: MSG:30, OBJ:GRANULARITY:GRN-10, MSG:76. Searched "all pairs of one kind share one exchange sign"; nearest: OBJ:GEOMETRY:NYC-5, COL-35, COL-37 (none carries it). Searched "prescribed tensor product adds a physical commitment joint state"; nearest: OBJECT_GEOMETRY Layer 2 "Misuses on file". No gap is CLOSED ON FILE elsewhere.
- [SPEC, read by program] it declares 0; it waits on no question.

**(c) Lean proofs to write**

- [SPEC] - **(c) Lean to write, in order (11):** C6, C2, C1, C7, C11, C4, C5, C3, C9, C8, C10; every statement can be frozen now (C3 and C9 with their GAP data as hypotheses).
- [PROOFS] to state: `antisymmetric_repeated_zero` (card C6 of `docs/attr-exclusion/SPEC.md`).
- [PROOFS] to state: `block_exchange_sign` (card C5 of `docs/attr-exclusion/SPEC.md`).
- [PROOFS] to state: `channel_filling` (card C10 of `docs/attr-exclusion/SPEC.md`).
- [PROOFS] to state: `class_volumes_add` (card C2 of `docs/attr-exclusion/SPEC.md`).
- [PROOFS] to state: `existing_readings_carry_iff` (card C5 of `docs/attr-standing-waves/SPEC.md`).
- [PROOFS] to state: `filled_family` (card C9 of `docs/attr-exclusion/SPEC.md`).
- [PROOFS] to state: `invariant_pair_sign` (card C3 of `docs/attr-exclusion/SPEC.md`).
- [PROOFS] to state: `kind_character` (card C4 of `docs/attr-exclusion/SPEC.md`).
- [PROOFS] to state: `release_route_stops` (card C8 of `docs/attr-exclusion/SPEC.md`).
- [PROOFS] to state: `repeated_state_lift` (card C7 of `docs/attr-exclusion/SPEC.md`).
- [PROOFS] to state: `slot_symmetric_commutes` (card C1 of `docs/attr-exclusion/SPEC.md`).
- [PROOFS] to state: `two_port_share` (card C11 of `docs/attr-exclusion/SPEC.md`).
- [files] Lean on file: read by program: 4 declarations named in its SPEC's gate tables are on file; plan\PROOFS.json ties 24 rows to it at statement level (frozen 2, proved 9, reviewed 1, to state 12)
- [files] proof gate: read by program: its SPEC's gate tables give GENERAL 4 (names on file with a verdict; TR\docs\attr-exclusion\SPEC.md); plan\PROOFS.json at statement level: GENERAL 5, INSTANCE 1, NOT YET THROUGH THE PROOF GATE 18

**(d) Set aside by his word**

- [SPEC] - **(d) Set aside by the author (5):** how the collapse works (1 December 2026: "it's not something we can or should attempt to solve as we build these papers"; registry 2.1); the collapse's outcome as a placement of whole units, so EX §12's terminal allocations (2,0), (1,1), (0,2) on C-END (1 December 2026: "mark anything related to N5 as not solvable until de have fully defined N5"); the 26D Geometry (2 December 2026: "We'll treat the 26D version as an earlier version which might provide hints."); making the decision on the seven spaces (2 December 2026: "We need to "know how to make the decision". We don't need to make the decision."); the first paper (25 November 2026: "Ignore paper number 1.").
- [SPEC, read by program] list (d): d1, d2, d3, d4, d5 (5 items; it declares 5; numbered by position, the SPEC writes no labels).

### `attr-handedness` · Handedness in the weak interaction

*SPEC:* `docs/attr-handedness/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* derivation checked. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 1 blocker (OBJ:GEOMETRY:GEO-0); through attr-standing-waves, space-flavour.

*Proofs tied to it ([PROOFS]):* 19 at statement level (to state 13, proved 6); 0 more at file level only (none). Gate, statement level: NOT YET THROUGH THE PROOF GATE 18, GENERAL 1.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (8).** a1 Codex drafts the Lean of C5a, C1, C2, C3, C5, C6, C8, C9 from frozen statements (CODEX_CLAUDE_DIVISION 4a), then one Claude check (T2). a2 DERIVE-FRAME (T1, Claude, general relativity): C4, then CHECK. a3 DERIVE-HAND (T1, Claude): 3.6 and 3.7 as far as the files carry them, from PR6 result 10, C1 and G4 with HAND-1 (msg_1015 says the answer is stated "in other parts of our manuscript and Axioms"; the ingredients are on file, a statement of the hand is not, as `unify-weak` found), ending at ODD-SHARE and T-ACTION stated exactly. a4 Section 6: handedness in DEF's form (level 3): the decision; characteristics H1 to H4 (reverses in a mirror; defined only where p ≠ 0; two signs for one resolved projection; reversed on overtaking), and the measured preference kept apart as what is measured. a5 The PORT edits below. a6 The claim box, Sections 1, 2, the block on established physics (Claude; textbook statements read at their sources). a7 One physics derivation per Lean proof: HAND-1's general theorems and each new card (none exists). a8 Gate replacements: C6 for `time_lifts`, `continued_step`, `quarter_conjugation`; `sketch_characters` as an instance of `sign_classification`; `projected_event_clock` as an instance of `Ownership.one_clock`; T3 out with stubs.
- [plan] not part of the join of 4 December: its entry was added from its SPEC (Added Saturday 5 December 2026, 22:06 PST (by date) by PLAN-REGISTER-SYNC, from the SPEC alone. Not part of the survey join of 4 December: no can_start, feeds, holds or survey_views; the SPEC carries ).
- [PROOFS] 1 GENERAL statements proved with no independent review named for them (review owed): `doublet_vector_square`.
- [PROOFS] 1 GENERAL statements with no section on a physics-proofs page (physics proof owed): `doublet_vector_square`.
- [PROOFS] 5 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `curved_odds_strictMono`, `odds_eq_share_of_physical_volume`, `odds_gt_flat_iff`, `compose_inside`, `no_negative_kappa`.

**(b) Not solvable without a hint**

- [SPEC] - **(b) Not solvable without a hint: none new.** Not asked, each decided on file (searches under "For the author"): A11 (the gate; "Added 21:12 PST"); B3 (msg_1427, msg_1428); where the hand comes from (a3); the neutrino tag (msg_937); the weak readout (ODD-SHARE); local special relativity (msg_609; C4).
- [SPEC, read by program] it declares 0; it waits on no question.

**(c) Lean proofs to write**

- [SPEC] - **(c) Lean to write, in order (11):** C5a, C1, C2, C3, C5, C6, C8, C9 (freeze now: yes); C4 (no: after a2; gemini root); C7 (no: after D-3 and a3; a call chain); C10 (no: after `space-flavour` c5; a call chain, moved here: queue NE3).
- [PROOFS] to state: `attribute_by_overlap` (card C7 of `docs/attr-standing-waves/SPEC.md`).
- [PROOFS] to state: `boosted_shares` (card C5 of `docs/attr-handedness/SPEC.md`).
- [PROOFS] to state: `change_of_frame_every_direction` (card C4 of `docs/attr-handedness/SPEC.md`).
- [PROOFS] to state: `existing_readings_carry_iff` (card C5 of `docs/attr-standing-waves/SPEC.md`).
- [PROOFS] to state: `hand_from_separated_odds` (card C7 of `docs/attr-handedness/SPEC.md`).
- [PROOFS] to state: `handed_reading` (card C1 of `docs/attr-handedness/SPEC.md`).
- [PROOFS] to state: `mirror_form_general` (card C8 of `docs/attr-handedness/SPEC.md`).
- [PROOFS] to state: `one_phase_on_any_clock` (card C2 of `docs/attr-handedness/SPEC.md`).
- [PROOFS] to state: `opposite_bin_of_changing_tag` (card C10 of `docs/attr-handedness/SPEC.md`).
- [PROOFS] to state: `split_share_curved` (card D-3 of `docs/collapse-decay/SPEC.md`).
- [PROOFS] to state: `time_lifts_general` (card C6 of `docs/attr-handedness/SPEC.md`).
- [PROOFS] to state: `two_boost_actions` (card C3 of `docs/attr-handedness/SPEC.md`).
- [PROOFS] to state: `wu_from_polarization` (card C9 of `docs/attr-handedness/SPEC.md`).
- [files] Lean on file: read by program: 28 declarations named in its SPEC's gate tables are on file; plan\PROOFS.json ties 19 rows to it at statement level (proved 6, to state 13)
- [files] proof gate: read by program: its SPEC's gate tables give GENERAL 13, INSTANCE 2, SPECIFIC 9 (names on file with a verdict; TR\docs\attr-handedness\SPEC.md); names in a gate-table row whose verdicts the program cannot assign one by one: mirror_form, mirror_contrast, pure_helicity; plan\PROOFS.json at statement level: GENERAL 1, NOT YET THROUGH THE PROOF GATE 18

**(d) Set aside by his word**

- [SPEC] - **(d) Set aside by the author (6).** d1 How the Collapse works (1 December 2026: "it's not something we can or should attempt to solve as we build these papers"). d2 The pairing of two spaces, so Idea C (2 December 2026: "We need to "know how to make the decision". We don't need to make the decision."). d3 The msg_970 quotation (1 December 2026: "We can remove this entirely because we now know the answer and have stated it better in other parts of our manuscript and Axioms."). d4 Worked examples (3 December 2026: "My expectation is we will ONLY include specific toy calculations of worked examples once the thoery is completed."): the Wigner angle at 0.9 and 1.2, the transverse readings, the cobalt-60 share, the pion ratio, the SLD arithmetic. d5 The 26D Geometry (2 December 2026: "We'll treat the 26D version as an earlier version which might provide hints."). d6 The first paper (25 November 2026: "Ignore paper number 1.").
- [SPEC, read by program] list (d): d1, d2, d3, d4, d5, d6 (6 items; it declares 6).

### `attr-magnetism` · Magnetism: what turns when a spinning charge passes moving charges

*SPEC:* `docs/attr-magnetism/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* Codex draft checked. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 1 blocker (OBJ:GEOMETRY:GEO-X-17).

*Proofs tied to it ([PROOFS]):* 23 at statement level (to state 10, proved 11, reviewed 2); 0 more at file level only (none). Gate, statement level: NOT YET THROUGH THE PROOF GATE 12, GENERAL 7, FIRST VERDICT ONLY 2, SPECIFIC 2.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (7).** a1 (Codex): T1 and T4 for M1, M4, M5, M7, M8. a2 (Claude): T1 for M2 and M3 in the general form (every path, every setting; the composition of boosts in different directions from `moving_observer_reads`; clock rates that differ over the laboratory through the clock step), and the orbital slope at every speed in place of the low-speed Hamiltonian (G3). a3: M6's G2 check against `momentum` (M-1 to M-5; its E3) before T1. a4 (For Codex: sources): every value of MG-D01 to MG-D10 at its primary source with every printed digit and its uncertainty, QED-reduced ones as "OBSERVED through a QED model"; one task with `unify-electrostatics` a4. On disk: PDG 2026 node S016MM, proton 2.79284734463 μ_N, uncertainty 8.2 × 10⁻¹⁰ μ_N; S004MPR, μ/p 3.183345142, 7.1 × 10⁻⁸ (`LEAN\patterns\evidence\UNI-21\mom\moments_pdg_nodes.csv`). MG-D04, the muon: as the listing on file now prints it, AGUILLARD 25 combined with BENNETT 06, (11659207.15 ± 1.45) × 10⁻¹⁰, read through the QED model labelled as such; never the 2021 run alone (queue U2). a5: one physics derivation each for E2 and M1 to M8 (none exists). a6: MG-P3: DERIVED in SR-1 along one line of motion, on its premises: A3-M (UNTRACED, gap D-2), S-H and S-I (UNTRACED, gap D-1), the anchor of msg_609 (HINT). `moving_observer_reads` (proved, review pending) gives the split of the interval for any velocity as algebra; its reading as the change of frame in every direction rests on S-I (UNTRACED, gap D-1) (queue M2: the DERIVED label keeps its conditions). a7 (Claude): the block on established physics; the word fixes.
- [plan] not part of the join of 4 December: its entry was added from its SPEC (Added Saturday 5 December 2026, 22:06 PST (by date) by PLAN-REGISTER-SYNC, from the SPEC alone. Not part of the survey join of 4 December: no can_start, feeds, holds or survey_views; the SPEC carries ).
- [PROOFS] 5 GENERAL statements proved with no independent review named for them (review owed): `same_clock_iff_fdr_integral_zero`, `receiver_centre_fixed_controls`, `bloch_identity`, `doublet_allocations`, `doublet_vector_square`.
- [PROOFS] 5 GENERAL statements with no section on a physics-proofs page (physics proof owed): `receiver_centre_fixed_controls`, `signed_cosine_readout`, `bloch_identity`, `doublet_allocations`, `doublet_vector_square`.
- [PROOFS] 4 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `headline_hypotheses_jointly_met`, `ob4_hypotheses_from_conservation`, `ec_two_mode_samples`, `proton_spectra_closed`.

**(b) Not solvable without a hint**

- [SPEC] - **(b) Not solvable without a hint: none new.** Already with the author: B11, in full under "For the author". A9 is decided on file by the author's own words and is not asked (wave file `specs\SERIES_WAVE_1_MESSAGES.md`, "Added 21:12" and "Added 21:24"; queue A4; under "For the author"). B3 is answered (msg_1427, msg_1428) and A11 is decided by the proof gate (section "Added 21:12 PST"): neither is asked. *Not yet understood, tasks for the mathematics or an observation (no question):* the electric local factor that moves a centre (`force-electrostatic-overlap` E-3); whether the offset of a moving charge's odds over the whole history gives 3.3's **V** × **B** term (`unify-electrostatics` Q-4; the author's whole-history overlap, 16 November 2026); STATIC and COMMON-ANGLE; what turns a packet's rest axes, and its comparison with the charge-coupling response (`unify-electrostatics` Q-5; the angle between spaces, GEO-X-17); the species' excess; the whole proton and neutron waves (the general construction, `build-particle-overview`) and the reading that tells a neutral wave from its reflection; the profile w and Λ; the silver slope and the analyser's readout; iron's recipients and slopes; a specimen's occupations (`attr-exclusion`'s pair wave); whose time "one moment" is (FIELDS F-4, T-18).
- [SPEC, read by program] not read: its list (b) says "none new" with no number, and names B11 with no words saying whether it blocks this document (named as not blocking: A9 (decided), B3 (answered), A11 (answered)): which of them it waits on is not read by program (line 74). Nothing is guessed.

**(c) Lean proofs to write**

- [SPEC] - **(c) Lean to write, in order (8):** M1, M4, M5, M7, M8 (freeze now); M2, M3 (freeze now, hypotheses named); M6 (after a3). Called, not written here: C5 and C7 (`attr-standing-waves`), Q-4 and Q-5 (`unify-electrostatics`).
- [PROOFS] to state: `attribute_by_overlap` (card C7 of `docs/attr-standing-waves/SPEC.md`).
- [PROOFS] to state: `curl_has_no_source` (card M8 of `docs/attr-magnetism/SPEC.md`).
- [PROOFS] to state: `existing_readings_carry_iff` (card C5 of `docs/attr-standing-waves/SPEC.md`).
- [PROOFS] to state: `joint_turn_axial_balance` (card M6 of `docs/attr-magnetism/SPEC.md`).
- [PROOFS] to state: `path_comparison_centre_force` (card M1 of `docs/attr-magnetism/SPEC.md`).
- [PROOFS] to state: `rest_axes_transport` (card M3 of `docs/attr-magnetism/SPEC.md`).
- [PROOFS] to state: `sampled_readout_general` (card M5 of `docs/attr-magnetism/SPEC.md`).
- [PROOFS] to state: `susceptibility_identity` (card M7 of `docs/attr-magnetism/SPEC.md`).
- [PROOFS] to state: `uniform_source_comparison` (card M2 of `docs/attr-magnetism/SPEC.md`).
- [PROOFS] to state: `vector_reading_is_spin_multiple` (card M4 of `docs/attr-magnetism/SPEC.md`).
- [files] Lean on file: read by program: 10 declarations named in its SPEC's gate tables are on file; plan\PROOFS.json ties 23 rows to it at statement level (proved 11, reviewed 2, to state 10)
- [files] proof gate: read by program: its SPEC's gate tables give GENERAL 6, SPECIFIC 2 (names on file with a verdict; TR\docs\attr-magnetism\SPEC.md); names in a gate-table row whose verdicts the program cannot assign one by one: ec_two_mode_samples; plan\PROOFS.json at statement level: FIRST VERDICT ONLY 2, GENERAL 7, NOT YET THROUGH THE PROOF GATE 12, SPECIFIC 2

**(d) Set aside by his word**

- [SPEC] - **(d) Set aside by the author (5):** the first paper (25 November 2026: "Ignore paper number 1."); how the collapse works (1 December 2026: "it's not something we can or should attempt to solve as we build these papers"); the 26D Geometry (2 December 2026: "We'll treat the 26D version as an earlier version which might provide hints."); making the decision on the seven (2 December 2026: "We don't need to make the decision."); a factor two or any other law imposed on the spin, by the author's words of 27 November 2026 quoted above: the November check's ten "decisions" (impose k = 1, the static law, the pair admission) are each not yet understood with the construction that must give it, the observations constraints or anchors.
- [SPEC, read by program] list (d): d1, d2, d3, d4, d5 (5 items; it declares 5; numbered by position, the SPEC writes no labels).

### `attr-mixing` · Mixing, oscillation, and the difference between a reaction and its mirror-reversed partner

*SPEC:* `docs/attr-mixing/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): BLOCKED: through attr-standing-waves, space-flavour, pattern-flavour.

*Proofs tied to it ([PROOFS]):* 34 at statement level (to state 9, frozen 1, proved 19, reviewed 5); 0 more at file level only (none). Gate, statement level: GENERAL 17, NOT YET THROUGH THE PROOF GATE 11, SPECIFIC 6.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (8).** a1: T1 to T6 for c1 to c5, c7 and c6 (i), (ii). a2 (Claude; it touches Part I), joined with `pattern-flavour` a6 and `quark-up` c4, not run twice: is MX-P05's clock conjunct M-4's f_P = f_x/γ, and does anything on file carry H = γE_* for an energy at rest with the moving pattern, which M-4 states is "not a conjunct here"? Until then that half stays IMPORT CS-P11 (reduced). a3: the port's numbers at full precision (every digit of the source, with its uncertainty): 36.04 → 17770/493 = 36.0446247464503042596348884381 (30 significant digits, from the two IMPORT rates with their uncertainties); 0.353584 ps → 2π/17.77 ps = 0.353583866470432553569233920459 ps; "θ ≃ 12.60°" → arctan(1/√20) = 12.6043826483791820431607314927°; "about two per thousand", "roughly one in twenty", "about thirty apart", "33" → the printed values with their uncertainties (`pattern-flavour` 3.9 for the two scales). a4: relabel P4 as a DEFINITION (DEF F-1, msg_1043); set P04 beside `wf-born-rule` C1, C2 (THEORY_COMMON §2a), UNTRACED here until that general form is carried; P11's exponential loss beside `collapse-decay` D-1 and D-5 (survival on the own clock). a5 (Codex): MX §1's raw observations as rows of a new observations file beside OBSERVATIONS_v0.1, every digit and uncertainty as printed (CPLEAR 1998, KTeV 2011, BABAR and Belle 2001, BABAR 2002, CDF 2006, BABAR 2012, Super-Kamiokande 1998, SNO 2002, KamLAND 2002 to 2005 with its resolved spacing, Daya Bay 2012, T2K 2014, LHCb 2012, E865 2003; Christenson 1964 is OC-15). a6: one physics derivation each for c1 to c7 (f1 to f3 with `space-flavour`). a7: the words and constructs of the PORT; pictures P1 to P5; the block on established physics (Claude). a8 (the Lean writer, after c4, f1, f2): re-point the SPECIFIC theorems of the gate table as "Instance of"; cite `oscillator_invariants` once.
- [plan] not part of the join of 4 December: its entry was added from its SPEC (Added Saturday 5 December 2026, 22:06 PST (by date) by PLAN-REGISTER-SYNC, from the SPEC alone. Not part of the survey join of 4 December: no can_start, feeds, holds or survey_views; the SPEC carries ).
- [PROOFS] 1 statements frozen, proof not yet written: `self_conjugacy_goal`.
- [PROOFS] 12 GENERAL statements proved with no independent review named for them (review owed): `momentum_hamiltonian`, `carried_flavour_clock`, `flavour_period_iff`, `flight_high_speed`, `flight_inverse`, `flight_phase`, `pure_wave_energy`, `reflection_sign`, `registered_neutral_copy`, `shortest_return`, `single_line_constant`, `zero_reversal_rate`.
- [PROOFS] 14 GENERAL statements with no section on a physics-proofs page (physics proof owed): `free_evolution_conserves`, `oscillator_invariants`, `momentum_hamiltonian`, `carried_flavour_clock`, `flavour_period_iff`, `flight_high_speed`, `flight_inverse`, `flight_phase`, `pure_wave_energy`, `reflection_sign`, `registered_neutral_copy`, `shortest_return`, and 2 more (PROOFS.json, filter by id).
- [PROOFS] 2 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `phase_witness_constant`, `self_conjugacy_goal`.

**(b) Not solvable without a hint**

- [SPEC] - **(b) Not solvable without a hint: none new (0).** *Not yet understood, tasks for the mathematics or an observation (no question):* **n1** which modes occur, which blend a source makes and which a detector reads: the Granularity and the Collapse of the flavour space (= `pattern-flavour` n1, n2; DEF FL1b). **n2** where the neutral sign is held, and which operation is the physical antiparticle (DEF D-6; `attr-antiparticle`'s): the author (30 November 2026), "We don't get to make this decision. It's what the math and observations tell us." **n3** what turns a neutral pattern into its partner while the charge is kept, at a rate of its own: the Geometry of the space that holds the sign, or the Collapse on that space (= `pattern-flavour` n4; DEF FL3); the Collapse obeys conservation and its workings are out of scope (registry 2.1). **n4** which reading a transition takes for the mirror and the reversed differences, and HAND-1's CP-RESIDUAL, "At the neutral-kaon comparison, the departure W(σ,h)−W(−σ,−h) from the leading two-bin symmetry and its channel-dependent origin are not yet understood." (`unify-weak` places it here; OC-15): waits on the weak mechanism (d3). **n5** what sets the profile of a family-changing transition (the same construction). **n6** whether the flavour wave's energy belongs to the moving pattern's rest amount: the assembly of a pattern (04 A8, withdrawn as a derivation task; with a2). **n7** row 17's overlap verdict: `attr-standing-waves` C7, waiting on Part II.
- [SPEC, read by program] it declares 0; it waits on no question.

**(c) Lean proofs to write**

- [SPEC] - **(c) Lean to write, in order (7 + 3):** c1, c2, c4, c5, c7, c6 (i, ii), c3 (freeze now: yes); c6 (iii) (no); f1, f2, f3 with `space-flavour`.
- [PROOFS] to state: `attribute_by_overlap` (card C7 of `docs/attr-standing-waves/SPEC.md`).
- [PROOFS] to state: `fixed_energy_path_to_partner` (card c2 of `docs/attr-mixing/SPEC.md`).
- [PROOFS] to state: `neutral_at_every_time_iff` (card c3 of `docs/attr-mixing/SPEC.md`).
- [PROOFS] to state: `odd_phase_difference` (card c5 of `docs/attr-mixing/SPEC.md`).
- [PROOFS] to state: `partner_and_exchange_table` (card c6 of `docs/attr-mixing/SPEC.md`).
- [PROOFS] to state: `reverse_difference_identity` (card c7 of `docs/attr-mixing/SPEC.md`).
- [PROOFS] to state: `separable_motion_keeps_each_circulation` (card c1 of `docs/attr-mixing/SPEC.md`).
- [PROOFS] to state: `tag_share_general` (card f1 of `docs/attr-mixing/SPEC.md`; card f1 of `docs/space-flavour/SPEC.md`).
- [PROOFS] to state: `uniform_coupling_keeps_total` (card c4 of `docs/attr-mixing/SPEC.md`).
- [files] Lean on file: read by program: 23 declarations named in its SPEC's gate tables are on file; plan\PROOFS.json ties 34 rows to it at statement level (frozen 1, proved 19, reviewed 5, to state 9)
- [files] proof gate: read by program: its SPEC's gate tables give GENERAL 15, SPECIFIC 7 (names on file with a verdict; TR\docs\attr-mixing\SPEC.md); plan\PROOFS.json at statement level: GENERAL 17, NOT YET THROUGH THE PROOF GATE 11, SPECIFIC 6

**(d) Set aside by his word**

- [SPEC] - **(d) Set aside by the author (5).** d1 the Collapse's workings: the author (1 December 2026), "We might want to put a note saying "How collapse works is out of scope of this document"." d2 worked examples and toy calculations, until the theory is complete: the author (3 December 2026), "My expectation is we will ONLY include specific toy calculations of worked examples once the thoery is completed." (5/32 against 13/32; the three-mode Fourier values; the 5/2, 3/2 exchange at t = π; the 1/√20 profile and its angle; the phase ratios at H/E_* = 10 and 100, exactly √101/10 and √101; the values at H = 2 and 4, exactly 2/√3 and 4/√15; the numbers of triples, 7 and 102; the period 2π/17.77 ps). d3 the weak mechanism behind n4 and n5: the author (30 November 2026), "yes", to "(a) The weak force (Part F) waits until both gravity and the strong force are finished. I recommend yes." d4 approximations: the author (3 December 2026), "We need to remove them because I can't think of a valid reason to use an approximation." (the high-speed expansion, its O(E_*⁴/H⁴), "to leading order with ℓ/H"). d5 the first paper (25 November 2026: "Ignore paper number 1."): nothing here rests on it.
- [SPEC, read by program] list (d): d1, d2, d3, d4, d5 (5 items; it declares 5).

### `attr-antiparticle` · What tells a particle from its antiparticle: baryon number, isospin and signed flavour

*SPEC:* `docs/attr-antiparticle/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 1 blocker (OBJ:GEOMETRY:GEO-X-17).

*Proofs tied to it ([PROOFS]):* 11 at statement level (to state 5, proved 3, reviewed 3); 0 more at file level only (none). Gate, statement level: NOT YET THROUGH THE PROOF GATE 9, GENERAL 2.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (9).** a1 3.1 to 3.3 on E1 to E3 with C1. a2 the six readings (3.4), "one distance" above, and the annihilation test applied (3.5), the exclusions conditional on QUADRATIC-READOUT and SIGNED-ATTRIBUTES. a3 the pair's amounts and clocks (3.6) on A3.1, A3.2, each observer named. a4 the run (3.7) at R7's strength, its stop exact, with C2. a5 the parity (3.8), the positronium line weakened on the author's word and said so. a6 the boundary (3.9) on Document 10. a7 the room (3.10) at the re-check's strength, with C3; baryon number AXIOM (A3 item 5), not the page's "IMPORT P10". a8 the block on established physics; the decision section. a9 one physics derivation each for C1 to C3 and the headlines of E1, E5, E6, E7 (none exists).
- [plan] not part of the join of 4 December: its entry was added from its SPEC (Added Saturday 5 December 2026, 22:06 PST (by date) by PLAN-REGISTER-SYNC, from the SPEC alone. Not part of the survey join of 4 December: no can_start, feeds, holds or survey_views; the SPEC carries ).
- [PROOFS] 1 GENERAL statements with no section on a physics-proofs page (physics proof owed): `oscillator_invariants`.
- [PROOFS] 4 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `circular_witness`, `Pilot.Closed.E_VAR_phase`, `collapse_keeps_of_conservation`, `s4_reversal_on_mturn`.

**(b) Not solvable without a hint**

- [SPEC] - **(b) Not solvable without a hint: none new.** A11, B3, A9 are decided on file (above). `space-charge`'s b6 (which distance carries G4's i) is ANSWERED ON FILE (QVET_1 SC-b6: msg_937, msg_940, msg_941), a task DT-6, here a2 and the not-yet-understood items. Already with the author and not blocking the content: B1 (where antimatter sits in the index; if he gives it an item of its own, 2.3 to 2.9 move there unchanged). *Not yet understood, tasks for the mathematics or an observation (no question):* which reading is the physical antiparticle (result 9; msg_937); which placement of the i is physical (EP-13); the decoders on continued coordinates (QUADRATIC-READOUT, SIGNED-ATTRIBUTES); JOINT-HISTORY, G-EVENT, PIECE-ROUTES, G-CUT (R7); the internal clock beyond ωk (ENERGY-CLOCK); which wave belongs to each tagged hadron; what moves the neutral sign (to `attr-mixing`); an added direction's attribute and return.
- [SPEC, read by program] it declares 0; it waits on no question.

**(c) Lean proofs to write**

- [SPEC] - **(c) Lean to write, in order (3):** C1, C2 (written at its holder, `object-collapse` OC-2: queue O1), C3 (freeze now: yes). The draft's `reversal_readings` is placed by the controller (build-particle-overview); quark-up's c6 widens `annihilation_count`.
- [PROOFS] to state: `continued_readings_general` (card C1 of `docs/attr-antiparticle/SPEC.md`).
- [PROOFS] to state: `domain_tests_general` (card C3 of `docs/attr-standing-waves/SPEC.md`).
- [PROOFS] to state: `existing_readings_carry_iff` (card C5 of `docs/attr-standing-waves/SPEC.md`).
- [PROOFS] to state: `kept_totals_allow_absence` (card C2 of `docs/attr-antiparticle/SPEC.md`; card OC-2 of `docs/object-collapse/SPEC.md`).
- [PROOFS] to state: `modal_room_general` (card C3 of `docs/attr-antiparticle/SPEC.md`).
- [files] Lean on file: read by program: 11 declarations named in its SPEC's gate tables are on file; plan\PROOFS.json ties 11 rows to it at statement level (proved 3, reviewed 3, to state 5)
- [files] proof gate: read by program: its SPEC's gate tables give GENERAL 6, INSTANCE 4, SPECIFIC 2 (names on file with a verdict; TR\docs\attr-antiparticle\SPEC.md); plan\PROOFS.json at statement level: GENERAL 2, NOT YET THROUGH THE PROOF GATE 9

**(d) Set aside by his word**

- [SPEC] - **(d) Set aside by the author (6):** the Collapse's workings (1 December 2026: "We might want to put a note saying "How collapse works is out of scope of this document"."); the positronium line kept weakened (1 December 2026, "agreed" to "keep the line weakened as it is now, put the two steps we can now carry ourselves into Lean (small and cheap), and fold the missing pair energy into the electric-force gap work after the paper pass"); making the decision on the spaces (2 December 2026, above); worked examples until the theory is complete (3 December 2026: "My expectation is we will ONLY include specific toy calculations of worked examples once the thoery is completed."); the 26D Geometry (2 December 2026: "We'll treat the 26D version as an earlier version which might provide hints."); the first paper (25 November 2026: "Ignore paper number 1.").
- [SPEC, read by program] list (d): d1, d2, d3, d4, d5, d6 (6 items; it declares 6; numbered by position, the SPEC writes no labels).

### `attr-amount-of-energy` · What the amount of energy of a particle is made of: its attributes, with the photon as the example

*SPEC:* `docs/attr-amount-of-energy/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* derivation checked. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 2 blockers (OBJ:COLLAPSE:COL-17, OBJ:COLLAPSE:M-12).

*Proofs tied to it ([PROOFS]):* 45 at statement level (to state 4, proved 32, reviewed 9); 0 more at file level only (none). Gate, statement level: GENERAL 17, NOT YET THROUGH THE PROOF GATE 13, INSTANCE 7, FIRST VERDICT ONLY 5, SPECIFIC 3.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (7).** a1: freeze C1; Codex drafts it (pure mathematics). a2: T1 for C3 (Claude) and C2 (Codex draft under 4a, Claude check), with one physics derivation each for C1, C2, C3 and LI-1 (none exists). a3 (Codex, sources and data): the older page's observation rows and `OBSERVATIONS_photon_nuclear_forces.md` (A1 to B5) read at their sources with every digit and printed uncertainty; its rounded table ("R rounded") and the "recalled" inputs (the 1987 burst's photon density and distance) are not carried until read (rule 11). a4: HUNT the zero-energy kernels of the other six spaces in both roots; each found or written as an instance of `inertia_zero_iff` with that space's Form (Codex once the Form is frozen). a5 (the Lean writer, no proof change): docstrings "Instance of" for LI-2, LI-3 (of SR-L12, SR-L14 with C1 and `complete_amount`), `photon_empty`, `photon_excludes_internal_spin` (of C2), `inertia_two_carriage_value` (of `mixed_response_separates`), `CoupledAction.centre_derivatives` (of `own_clock_deriv`); references to `monopole_release` and `centre_momentum_force` replaced by E4 (gate 9). a6 (the controller): the v0.6 entry "mass": "E₀ = Σ_s E_s" against A3.1 and DEF row 1's E₀ = e + B (two holders), and its retired words ("count", "far away", "OB-6"); the IP3 clock's two holders. a7 (Codex): pictures P1 to P5.
- [plan] not part of the join of 4 December: its entry was added from its SPEC (Added Saturday 5 December 2026, 22:06 PST (by date) by PLAN-REGISTER-SYNC, from the SPEC alone. Not part of the survey join of 4 December: no can_start, feeds, holds or survey_views; the SPEC carries ).
- [PROOFS] 8 GENERAL statements proved with no independent review named for them (review owed): `photon_momentum`, `inertia_zero_iff`, `zero_of_energy_zero`, `budget_iff`, `photon_empty`, `signed_binding`, `occupied_positive_inertia`, `vector_centre_three`.
- [PROOFS] 10 GENERAL statements with no section on a physics-proofs page (physics proof owed): `variable_every_direction`, `force_on_every_carrier`, `photon_momentum`, `inertia_zero_iff`, `zero_of_energy_zero`, `budget_iff`, `photon_empty`, `signed_binding`, `occupied_positive_inertia`, `vector_centre_three`.
- [PROOFS] 14 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `ruler_from_two_integrals`, `balance_kept_in_every_frame`, `centre_of_count`, `energy_function`, `energy_momentum_change_of_frame`, `meeting_keeps_first_moment`, `rest_energy_relation`, `work_identity`, `allocation_freedom`, `carried_stores_deriv`, `finite_speed_tensor`, `mixed_response`, and 2 more (PROOFS.json, filter by id).

**(b) Not solvable without a hint**

- [SPEC] - **(b) Not solvable without a hint: none.** A9 is applied (section below); A11 is decided by the proof gate (msg_1408: "I think the math has already answered it"), B3 by msg_1427 and msg_1428; A5 (the spin sixths) and A7 ("What small is") stay open and do not bear on this document: it uses no spin sixth and no length of a particle. *Not yet understood, tasks (no question):* which local energies of one whole are its distinct stores and how binding enters (DEF IN1b; the Geometry of the whole pattern); whether an interacting light preparation can carry a negative entry among its stores (NONNEG-BIND; `signed_binding`); fall where entries of the arrangement move (Document 6); λ_G's value (AN-9); the travelling pattern's own Geometry and Granularity, and E = hν's origin (`particle-photon`); which target stores make light's hadronic channels (the overlap, Part II).
- [SPEC, read by program] it declares 0; it waits on no question.

**(c) Lean proofs to write**

- [SPEC] - **(c) Lean to write, in order (3):** C1 (freeze now: yes; Codex), C3 (yes; Claude), C2 (statement yes; step (4) waits).
- [PROOFS] to state: `co_moving_stores_empty` (card C2 of `docs/attr-amount-of-energy/SPEC.md`).
- [PROOFS] to state: `every_store_on_the_centre_clock` (card C3 of `docs/attr-amount-of-energy/SPEC.md`).
- [PROOFS] to state: `existing_readings_carry_iff` (card C5 of `docs/attr-standing-waves/SPEC.md`).
- [PROOFS] to state: `rest_invariant_superadditive` (card C1 of `docs/attr-amount-of-energy/SPEC.md`).
- [files] Lean on file: read by program: 13 declarations named in its SPEC's gate tables are on file; plan\PROOFS.json ties 45 rows to it at statement level (proved 32, reviewed 9, to state 4)
- [files] proof gate: read by program: its SPEC's gate tables give GENERAL 6, INSTANCE 5, SPECIFIC 2 (names on file with a verdict; TR\docs\attr-amount-of-energy\SPEC.md); plan\PROOFS.json at statement level: FIRST VERDICT ONLY 5, GENERAL 17, INSTANCE 7, NOT YET THROUGH THE PROOF GATE 13, SPECIFIC 3

**(d) Set aside by his word**

- [SPEC] - **(d) Set aside by the author (6):** how the universe encodes the rest energy (3 December 2026: "For now, we don't know how the universe encodes the rest energy. We can forshadow that we have a manuscript in progress to show how"); worked examples until the theory is complete (3 December 2026: "My expectation is we will ONLY include specific toy calculations of worked examples once the thoery is completed."), so the older page's numbered examples wait; how the Collapse works, so the balance of every particle split (the older page §17, last row) (1 December 2026: "it's not something we can or should attempt to solve as we build these papers"); making the decision on the seven (2 December 2026: "We need to "know how to make the decision". We don't need to make the decision."); the first paper (25 November 2026: "Ignore paper number 1."); the 26D Geometry (2 December 2026: "We'll treat the 26D version as an earlier version which might provide hints.").
- [SPEC, read by program] list (d): d1, d2, d3, d4, d5, d6 (6 items; it declares 6; numbered by position, the SPEC writes no labels).

## Part IV · The three objects: Geometry, Granularity and Collapse

### `objects-framework` · The framework: which object owns what, and how they work together

*SPEC:* `docs/objects-framework/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* derivation checked. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 44 blockers (OBJ:COLLAPSE:COL-10, OBJ:COLLAPSE:COL-13, OBJ:COLLAPSE:COL-17, OBJ:COLLAPSE:COL-20, OBJ:COLLAPSE:COL-22, OBJ:COLLAPSE:COL-3, OBJ:COLLAPSE:F-5, OBJ:COLLAPSE:I-6, OBJ:COLLAPSE:TM-12, OBJ:COLLAPSE:TM-3, OBJ:COLLAPSE:TM-5, OBJ:COLLAPSE:X-20, OBJ:COLLAPSE:X-6, OBJ:COLLAPSE:X-7, OBJ:GEOMETRY:D-13, OBJ:GEOMETRY:G-d, OBJ:GEOMETRY:GEO-0, OBJ:GEOMETRY:GEO-T-2, OBJ:GEOMETRY:GEO-X-15, OBJ:GEOMETRY:GEO-X-17, OBJ:GEOMETRY:GEO-X-6, OBJ:GEOMETRY:M3-e, OBJ:GEOMETRY:M3-g, OBJ:GEOMETRY:S-a, OBJ:GEOMETRY:S-b, OBJ:GEOMETRY:X-k, OBJ:GRANULARITY:GRN-50, OBJ:GRANULARITY:GRN-7, OBJ:GRANULARITY:GRN-8, OBJ:GRANULARITY:GRN-OPT, OBJ:GRANULARITY:K-C.7, OBJ:GRANULARITY:K-E.5, OBJ:GRANULARITY:K-F.7, OBJ:GRANULARITY:K-G.5, OBJ:GRANULARITY:K-G.6, OBJ:GRANULARITY:K-I.6, OBJ:GRANULARITY:K-M3.4, OBJ:GRANULARITY:K-Q.8, OBJ:GRANULARITY:K-S.8, OBJ:GRANULARITY:K-S.9, OBJ:GRANULARITY:K-X.13, OBJ:GRANULARITY:K-X.15, GAP-KEY:Q04:B9, GAP-KEY:Q04:A10).

*Proofs tied to it ([PROOFS]):* 23 at statement level (to state 2, proved 17, reviewed 4); 0 more at file level only (none). Gate, statement level: NOT YET THROUGH THE PROOF GATE 13, GENERAL 6, NOT GENERAL 2, SPECIFIC 1, FIRST VERDICT ONLY 1.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (25).** *Holder tasks* (FIX_LOG_2 §6; CHECK-OBJ D-g; read both texts, point the non-holder to the home by WHW or by GRN's own Layer 1, which gives the waves, spectra and constants to the Geometry; keep what the home lacks): - H1 Ω: GEO S-a (L500) home; GRN K-S.8 (L334) points. - H2 λ_G: GEO G-d (L581) home; GRN K-G.5 (L410) points, keeping its sentence that general relativity's premise λ_G = 0 (GR1) carries the burden if the home lacks it. - H3 I against I_s (GEO S-b, L501; GRN K-S.9, L335): read IIG and II-gran first. - H4 each space's speed over radius or length (GRN K-Q.8, K-C.7, K-F.7, K-I.6, K-G.6, K-E.5) against GEO's two constants and common scale per space (Q-j, C-h, I-g, G-h, E-i). - H5 a class's spectral cutoff (COL F-5, L407; I-6, L425) against GRN K-X.13 (L453); H6 the time floor on a space (COL Q-4, L353; C-5, L390) against GRN-25: both read II-M Interface 5. - H7 the standing-wave axiom written out and tallied DEFINED at GEO-X-6 (L365) and GRN-3 (L222): both point to SWA (WHW row 12). - H8 AN-3 tallied twice in GEO (M3-e, L439; X-k, L627). AN-3 is held by `lib-anchors` (its For the controlling session 6: queue K4); both GEO rows point there. - H9 D-g, CB-INSIDE's inequality written out in COL's premise table (L549, L660): may a premise table point to the premise's home (GRN-20, K-M3.4)? Both texts stay until decided. - H10 the one unit still written out beside references (GRN L136, L146, L317, L361, L378, L396, L414, L431, L663, L752; GEO L636); H11 GRN K-Q.8 (L311), two bars that split the row: wording. - H12 stability, held at COL-22 in the candidates while B15 stands open with another default (For the controller, 2). - H13 M-10 (COL L313), the zero pairing ⟨φ_μ, φ_λ⟩ = 0 of the photon's outcomes: QVET_1's DT-11; which quantity it is follows from the definitions of the Geometry's overlap (D-13, msg_1110) and the Collapse's pairing (X-20, msg_1101), both homes on file. *Definitions and derivations:* D1 GEO-0 with its open fields (3.4 (i); held by `object-geometry` c5: cited). D2 how the pairing would be decided (3.4 (ii); the pairing between two spaces is held by `object-geometry` 3.6, which states the type, its scope and how it is decided; cited: the coordinator's message of 5 December). D3 G_a on the five spaces, J_a and T_a named open (3.4 (iii)). D4 DERIVE-T, then CHECK-T (3.4 (iv)). D5 a proposal of the Collapse's compact line from II-C's symbols, in the form he asked of the Geometry's line (2 December 2026: "I' dlike it to read more like equation."; with no semicolons or commas), to join A10. D6 the stability clause (QVET_1 DT-14): stable exactly when the chance of a collapse into another admissible state is zero, with the one odds over the options Granularity passes. D7 FIX_LOG_2's T-1 (P-TICK2) and T-2 (the tick's scale against the pure-time step); T-1's result lands in `object-collapse`, its holder, T-2's in `object-granularity` 3.5 (v), the tick's size (SERIES-ALIGN-5, queue A4-2). D8 GEO-X-19 and M3-g brought to every arrangement: w_i = √det h_i (`wf-born-rule` C2), h from Document 6's bridge with the f · dr method (2a). *Writing:* W1 Sections 1, 2, 6 and the block below from on-file text, the approved line and table word for word. W2 the readme of the system as Section 7's working material (the author, 2 December 2026: "We also might need the equaivalent of a readme.txt file for the metephor."), from the AX README (IMPORT until traced) and `HOW_TO_ADD.md`. W3 FIELDS, OPERATORS, BRIDGE_INDEX brought to v0.6 and the candidates. W4 stubs where the exports cite SPECIFIC Lean (gate point 9).
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "in part". The surveys' views: B: can start without a hint: WHO_HOLDS_WHAT is settled (msg_1101); the first task is a fix round that closes the v0.3 findings, which needs no hint since 'one holder' is his (msg_1095); A: cannot: the 2 December object files are its inputs; A5 for the old Bridge pages; D: no Lean.
- [PROOFS] 2 GENERAL statements proved with no independent review named for them (review owed): `zero_mixed_derivative`, `pure_time`.
- [PROOFS] 3 GENERAL statements with no section on a physics-proofs page (physics proof owed): `free_evolution_conserves`, `zero_mixed_derivative`, `pure_time`.
- [PROOFS] 12 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `iso_on_local_rulers`, `odds_eq_share_of_physical_volume`, `odds_greater_in_curved_space`, `odds_gt_flat_iff`, `flavour_energy_const`, `wholeTurn_iff`, `dice_does_not_imply_keeps`, `collapse_keeps_of_conservation`, `positive_odds_iff`, `c3_odds_eq_f1_odds_iff`, `wave_exists_iff_wholeTurn`, `no_overlap_no_force`.
- [PROOFS] 2 statements tied to it that a physics-proofs moved page marks NOT GENERAL; each moved page names the general proof (msg_1198: find every reference, find the general proof, replace, then scrub): `delayed_force_changes_momentum`, `forces_at_one_moment_add_to_zero`.

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint (2), both already with the author:** B9 (the older Bridge pages; it decides only the PORT part) and A10 (Granularity's compact line; D5 adds the Collapse's). In full under the last heading.
- [SPEC, read by program] it declares 2; it waits on B9 (= 04 B9 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 81)), A10 (= 04 A10 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 40)).
- [02a] Question 20 [DECISION] The older Bridge pages (Part IV). (A5) Blocks: `objects-framework`, `object-geometry`, `object-granularity`, `object-collapse`, `geometry-where-when-what`. [= 04 B9 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 81), by the crosswalk of plan/02_MAP.md]
- [02a] Question 32 [DECISION] (Part XI.) Four more library entries? (B5) Blocks: `lib-axioms`, `lib-anchors`, `lib-functions`, `objects-framework`. [= 04 B7 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 77), by the crosswalk of plan/02_MAP.md]
- [plan, by program] waits on: B9 (04 B9 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 81)) | A10 (04 A10 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 40)) (its SPEC's list (b), with the join's waits that name an index id).
- [join, 4 December; superseded by its SPEC's list (b)] the fix round of the three object files (one holder per item) | A5 for what becomes of the old Bridge pages.

**(c) Lean proofs to write**

- [SPEC] **(c) Lean to write: 0 here.** Waited on: FE-1 (`object-geometry` c1 (i), frozen now: queue S1); `wf-born-rule` C1, C2, C3, C6; `force-gravity-overlap` F-2; `momentum` M-1 to M-6.
- [PROOFS] to state: `modal_totals_kept` (card c1 of `docs/object-geometry/SPEC.md`).
- [PROOFS] to state: `phase_evolution_keeps_summable_totals` (card FE-1 of `docs/objects-framework/SPEC.md`).
- [join] Lean missing: no Lean on file for this item [D]
- [files] Lean on file: read by program: plan\PROOFS.json ties 23 rows to it at statement level (proved 17, reviewed 4, to state 2)
- [files] proof gate: read by program: plan\PROOFS.json at statement level: FIRST VERDICT ONLY 1, GENERAL 6, NOT GENERAL 2, NOT YET THROUGH THE PROOF GATE 13, SPECIFIC 1
- [join, 4 December] proof gate: not applicable

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by his word (5):** the Collapse's workings (1 December 2026, above); the outcome's form and all on it, keeping on his model included (1 December 2026: "mark anything related to N5 as not solvable until de have fully defined N5"); the decision on the pairing (2 December 2026, 3.4 (ii)); the 26-dimension Geometry (2 December 2026: "1. We'll treat the 26D version as an earlier version which might provide hints.") with the GC series (RL-840); the first paper (25 November 2026).
- [SPEC, read by program] list (d): d1, d2, d3, d4, d5 (5 items; it declares 5; numbered by position, the SPEC writes no labels).

### `object-geometry` · The complete Geometry

*SPEC:* `docs/object-geometry/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* derivation checked. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 8 blockers (OBJ:COLLAPSE:COL-10, OBJ:COLLAPSE:COL-22, OBJ:COLLAPSE:TM-3, OBJ:COLLAPSE:X-20, OBJ:GRANULARITY:GRN-50, OBJ:GRANULARITY:GRN-OPT, OBJ:GRANULARITY:K-X.13, GAP-KEY:Q04:A4).

*Proofs tied to it ([PROOFS]):* 54 at statement level (to state 9, frozen 1, proved 35, reviewed 9); 376 more at file level only (frozen 9, proved 361, reviewed 6). Gate, statement level: GENERAL 26, NOT YET THROUGH THE PROOF GATE 21, SPECIFIC 6, FIRST VERDICT ONLY 1.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (10).** - a1 **DERIVE-GEO** (T1, Claude): c5's fields from the library; 3.2 (iv)'s class and what stays open; 3.2 (viii)'s HIDDEN CHOICE; lines 0.9, 0.10 as the listed case. - a2 **DERIVE-FORM** (T1, Claude; DT-8): c2's class written; each of the seven shown a member, its completeness named; the table of 3.4 checked instance by instance. - a3 **DERIVE-CLOCK** (T1, Claude, Part I; DT-5 for every a): τ_a at a place and in motion; GEO-T-2 settled by `pathRate` on ĝ (3.2 (vii)). It meets `space-flavour` a2 (the joint check of the carried clock, held there): one run. - a4 The rulers and w for every arrangement by result 13 (iii) and 2a's method (GEO-M3-5, M3-g; GEO-X-19 with `wf-born-rule` C2). - a5 The constants layer: 3.7's rows to the holder round; `amplitude_symmetry`'s instance in each space document for its own coefficient; tallies by program. - a6 The gate audit of the Lean below (`--decl`, or the file where the catalog has no row); stubs for the SPECIFIC rows. - a7 c1, c3, c4, c6 to Codex once frozen; one Claude check; one physics derivation each (not load bearing). - a8 Words: "far away" (1-g; AN-5's text, `lib-anchors`') becomes "at infinite distance"; a frame or place "held" becomes an observer on a platform; the retired word for 𝓜 becomes the amount of energy; "apart" in line 0.6 becomes separate laws; "orthogonal" is never said of two spaces. - a9 Sections 1, 2, 6 and the block below from on-file text: the line, "+" and the table word for word; the expansions word for word (3.9); "What the terms mean" as Section 1's glossary for "a really smart PHD in biology" (msg_1069; EXPLANATION). - a10 The v15 section carried as GEO's audit wrote it (3.9's last row).
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "in part". The surveys' views: B: can start in the template after the fix round; the object file is the source; the not-yet-understood entries stand as exact statements; A: cannot: the object files are its inputs; A5; D: the gate audit.
- [PROOFS] 1 statements frozen, proof not yet written: `full_energy_transform_goal`.
- [PROOFS] 17 GENERAL statements proved with no independent review named for them (review owed): `inertia_zero_iff`, `zero_mixed_derivative`, `periodic_spectrum`, `local_on_complete`, `lowest_le_factor`, `factor_nonneg`, `factor_sq`, `frequency_speedC`, `indexed_inverses`, `rate_radius`, `modal_minimum`, `time_return_energy`, and 5 more (PROOFS.json, filter by id).
- [PROOFS] 18 GENERAL statements with no section on a physics-proofs page (physics proof owed): `free_evolution_conserves`, `inertia_zero_iff`, `zero_mixed_derivative`, `periodic_spectrum`, `local_on_complete`, `lowest_le_factor`, `factor_nonneg`, `factor_sq`, `frequency_speedC`, `indexed_inverses`, `rate_radius`, `modal_minimum`, and 6 more (PROOFS.json, filter by id).
- [PROOFS] 13 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `one_law_allows_inside`, `profiles_orthogonal`, `flavour_energy_const`, `factors_on_fibres`, `full_energy_transform_goal`, `dirichlet_spectrum_interval_goal_closed`, `internal_change_preserves_clock`, `wave_exists_iff_wholeTurn`, `published_rates`, `electric_symmetry`, `fundamental_of_rescaling`, `three_fundamental`, and 1 more (PROOFS.json, filter by id).

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint (1), already with the author:** A4 (b1 below). Nothing else here waits on him.
- [SPEC, read by program] it declares 1; it waits on b1 (= 04 A4 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 22)).
- [02a] Question 12 [HINT] Part II, 2 and Part IV, 19: is the wave's motion in M3,1 between collapses to be derived, or anchored on observations? (F2) Blocks: `wf-born-rule`, `object-geometry`, `particle-standing-waves`. [= 04 A4 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 22), by the crosswalk of plan/02_MAP.md]
- [02a] Question 18 [DECISION] (Part III, 11 to 17, and Part IV, 19) Each space as axiom A2 has it, and "how to make the decision". (B3) Blocks: the seven `space-*`, `object-geometry`, `geometry-where-when-what`, `attr-standing-waves`. [= 04 A9 (DECIDED ON FILE; plan\04_QUESTIONS_FOR_CHRIS.md line 37), by the crosswalk of plan/02_MAP.md]
- [02a] Question 20 [DECISION] The older Bridge pages (Part IV). (A5) Blocks: `objects-framework`, `object-geometry`, `object-granularity`, `object-collapse`, `geometry-where-when-what`. [= 04 B9 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 81), by the crosswalk of plan/02_MAP.md]
- [02a] Question 28 [HINT] (All numerical items of Parts VI to VIII) Registry entry 3.3, "what small is", has no vibration registered. (E7) Blocks: the six `quark-*`, `force-strong-overlap`, `unify-strong`, `lib-anchors`, `object-geometry`. [= 04 A7 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 32), by the crosswalk of plan/02_MAP.md]
- [plan, by program] waits on: b1 (= 04 A4 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 22)) (its SPEC's list (b), with the join's waits that name an index id).
- [join, 4 December; superseded by its SPEC's list (b)] the fix round of the object file (3 NEW DIFFERS, 15 TWO HOLDERS) | the gate audit of its Lean (D).

**(c) Lean proofs to write**

- [SPEC] **(c) Lean to write, in order (6):** 1 c1 (freeze now); 2 c4 (i), (ii) (freeze now; (iii) after T1); 3 c6 (i) to (iv) (freeze now; (v) after T1); 4 c2 (after a2); 5 c3 (after c2); 6 c5 (after c2). ROOT-L; named modules only.
- [PROOFS] to state: `circle_modes_general` (card c6 of `docs/object-geometry/SPEC.md`).
- [PROOFS] to state: `circle_profiles_any_phase` (card c2 of `docs/space-inertia/SPEC.md`).
- [PROOFS] to state: `clockChange_modal` (card c1 of `docs/space-charge/SPEC.md`).
- [PROOFS] to state: `clock_change_canonical` (card c5 of `docs/space-colour/SPEC.md`).
- [PROOFS] to state: `existing_readings_carry_iff` (card C5 of `docs/attr-standing-waves/SPEC.md`).
- [PROOFS] to state: `fixed_end_interval_general` (card c4 of `docs/object-geometry/SPEC.md`; card c1 of `docs/space-flavour/SPEC.md`).
- [PROOFS] to state: `modal_energy_sum` (card c3 of `docs/object-geometry/SPEC.md`).
- [PROOFS] to state: `modal_totals_kept` (card c1 of `docs/object-geometry/SPEC.md`).
- [PROOFS] to state: `phase_evolution_keeps_summable_totals` (card FE-1 of `docs/objects-framework/SPEC.md`).
- [join] Lean missing: gate audit; physics proofs. [D]
- [files] Lean on file: read by program: 26 declarations named in its SPEC's gate tables are on file; plan\PROOFS.json ties 54 rows to it at statement level (frozen 1, proved 35, reviewed 9, to state 9); 376 more at file level only
- [files] proof gate: read by program: its SPEC's gate tables give GENERAL 16, INSTANCE 1, SPECIFIC 6 (names on file with a verdict; TR\docs\object-geometry\SPEC.md); names in a gate-table row whose verdicts the program cannot assign one by one: three_fundamental; plan\PROOFS.json at statement level: FIRST VERDICT ONLY 1, GENERAL 26, NOT YET THROUGH THE PROOF GATE 21, SPECIFIC 6
- [join, 4 December] proof gate: never checked [D]

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by the author's word (8).** d1 the decision on the pairing (2 December 2026): "We need to "know how to make the decision". We don't need to make the decision." d2 a change of basis (1 December 2026): "after we finish, we can investigate a change of basis set". d3 the 26-dimension Geometry (2 December 2026): "1. We'll treat the 26D version as an earlier version which might provide hints." d4 combining internal spaces (26 November 2026): "I disagree with your premise of combining internal spaces. We tried that and it didn't work." d5 how the collapse works (1 December 2026): "How collapse works is out of scope of this document". d6 worked examples (3 December 2026): "My expectation is we will ONLY include specific toy calculations of worked examples once the thoery is completed." d7 the GC series and P-T8 (RL-840, on hold). d8 the first paper: never opened or cited.
- [SPEC, read by program] list (d): d1, d2, d3, d4, d5, d6, d7, d8 (8 items; it declares 8).
- [holds, text match] The GC series is on hold (RL-840); GEO-X-14 (b) is "IMPORT ... on hold with the GC series" (RL-840)

### `object-granularity` · The complete Granularity

*SPEC:* `docs/object-granularity/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* derivation checked. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 13 blockers (OBJ:COLLAPSE:COL-12, OBJ:COLLAPSE:COL-17, OBJ:COLLAPSE:COL-20, OBJ:COLLAPSE:COL-6, OBJ:COLLAPSE:F-5, OBJ:COLLAPSE:I-6, OBJ:COLLAPSE:M-5, OBJ:COLLAPSE:TM-5, OBJ:COLLAPSE:X-20, OBJ:GEOMETRY:GEO-0, OBJ:GEOMETRY:GEO-X-15, GAP-KEY:Q04:A10, GAP-KEY:Q04:B9).

*Proofs tied to it ([PROOFS]):* 36 at statement level (to state 7, frozen 1, proved 24, reviewed 4); 102 more at file level only (frozen 6, proved 96). Gate, statement level: NOT YET THROUGH THE PROOF GATE 24, GENERAL 10, SPECIFIC 2.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (12).** - a1 The gate audit, read only, of the 119 `PROOFS.json` rows tied to this id (3 at statement level, 116 at file level; frozen 6, proved 113; none through the gate): the verdicts above for the exports; the rest by their home documents where one gives them (`attr-standing-waves` E1 to E3; COL.placements; `space-charge`); the three of `LISTS.md`: `action_difference` GENERAL, `ruler_floor` GENERAL, `three_fundamental` `units-distance-velocity`'s FUND-1. `LeastStep.lean` (`ms25_strict`, `least_step_bound`, `least_step_exists`, `least_step`, `route_not_least`, `ms41_facts`) and `InsideSource.lean` have no row tied to this id: a1 adds them. Claude. - a2 The tensor build's problem statement (3.3 (iv); T-4's eight steps on each of the nine terms, what each starts from, which wait on GEO-0), for the controller to send before any run (PR6 line 108; V05 item 20). Claude. - a3 DERIVE-ISPEED (3.8; U1). T1; Codex may draft the internal-space mathematics in Lean first (division 4a), Claude checks; the past, the future and the time step are Claude's. It may stop, and says where. Then CHECK (T2). - a4 DERIVE-GRAIN-PREMISE (3.7; DT-3; msg_1048, msg_1399): the statement in mathematics, the candidates of U-9 compared, B54, the proof, and where it stops; then DT-10. Claude (against the textbook continuum; touches general relativity's). Then CHECK (T2). **Held by `granularity-the-grain`** (SERIES-ALIGN-4, queue G1: the index item of msg_1400 holds the premise task, its statement in mathematics and its proof, msg_1048; its plan entry is added by the plan programs); this document cites it. - a5 DERIVE-OPT (3.4; GRN-OPT, K-X.15; DA T-09, T-10): what an option is, `passes` from 𝒜_a, registry 2.2's second clause; then the definitions (Lean `def`, no proof) and `wf-born-rule` C6. Claude (rulers). - a6 DERIVE-STEP-OBS (3.5): each observer's own step on its own instruments, and its reading by another observer through A3.2, `moving_observer_reads` and the bridge (K-M3.8), in the general case: N bodies, N places, N clocks. Claude (general relativity). Holder: `collapse-minimum-step` (placed: queue G2; it takes a6 and the general counterexamples of 3.5 when it is specified); cited here. - a7 Errata for the next candidates (the live files change only on the author's yes): (i) PR6's note to A4, line 67, as DOMAIN row 7 writes it; (ii) GRN-26's "for a passing monochromatic packet" and DOMAIN's "held" clock written as "on its own clock and on the clock of every observer on a platform"; (iii) the gate verdicts of 3.2 to 3.5 beside the Exports (GRN.min_step, GRN.least, GRN.step, GRN.calibrated, GRN.ordinary_vs_signed); (iv) K-X.14 by R-2's lead (For the controller 5); (v) the tick's home moved here by the project manager's decision: GRN-28 and K-1.7 become the home of the tick's size (3.5 (v)), and TM-5 and COL-20 point here for it, keeping "a collapse happens only at a tick" (RL-617) and P-TICK2. Claude. - a8 Sections 1, 2, 6 and 7 and the block below from on-file text: the author's words of U-1, T-1 and the table of his words as HINT quotations, word for word; the recipes and misuses; the order "How to answer a question this file does not answer" (GRN L727). Claude. - a9 The holder round's GRN rows, `objects-framework` H1 to H7, H10, H11 (K-S.8, K-G.5, K-S.9 with queue S3's ‘I_S free by result’, the ratios, K-X.13 against COL F-5 and I-6, GRN-25 against the Collapse's time floors, GRN-3 against SWA, the unit's text): taken from there, not repeated; then Layer 3's tallies recomputed by `check.py`. - a10 For Codex: c1, c2 from their frozen statements; B54's sources read at source (Poincaré 1911 to 1912, Ehrenfest 1911, FIRAS's spectrum, Planck 2018's vacuum energy, the Clay problems' status), each with what it states and its numbers at full precision with uncertainty and unit; pictures P2 to P4; the physics derivations (T6) of the called GENERAL Lean of this id (`least_sector`, `action_difference`, `trip_least`, `trip_scale`, `calibrated_packet`). - a11 The list of common specific cases (msg_1208), one sentence each naming its general result: the doublet's period (c1); the spin space's least-energy packet (GRN-43: `modal_minimum` at the lowest frequency, `space-spin` S2 (iii)); the electron's whole charge step (3.2 (i) on the electric turn); the pure-time step (`pure_time`, no premise on the modes); MS (41)'s packet (LS section 4's κ_P(η)); E = nħω for one frequency (3.6 on the spin instance). - a12 DERIVE-TICK (FIX_LOG_2 T-2; 3.5 (v)): for packets whose top frequency is ω_max, whether π/ω_max is a lower bound, an upper bound or neither of the least pure-time step, and for which packets the two are equal; mathematics of a packet's overlap in time on its own clock (division 4a: Codex may draft, Claude checks); the identification with (1 − η_max)ħ/E_cap (DT-10) waits on a4.
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "in part". The surveys' views: B: can start, with one thing it waits on for its final form: the compact line (B4) for Section 3's opening; building the tensor GRN-T waits on its problem statement going to the author; F: cannot start: an object file that passes its consistency read against axioms v0.6; A: cannot: the object files are its inputs; A5; D: the gate audit.
- [PROOFS] 1 statements frozen, proof not yet written: `projective_phase_lift_goal`.
- [PROOFS] 7 GENERAL statements proved with no independent review named for them (review owed): `modal_minimum`, `calibrated_packet`, `axis_separation`, `literal_separation`, `ruler_floor`, `euclidean_step`, `pure_time`.
- [PROOFS] 8 GENERAL statements with no section on a physics-proofs page (physics proof owed): `mode_bound`, `modal_minimum`, `calibrated_packet`, `axis_separation`, `literal_separation`, `ruler_floor`, `euclidean_step`, `pure_time`.
- [PROOFS] 17 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `third_phase_multipliers`, `sphere_period`, `transition_circuit`, `wholeTurn_iff`, `wholeTurn_pos_ge`, `positive_odds_iff`, `own_share_differs`, `orthTrips_one_unit_placement`, `wave_exists_iff_wholeTurn`, `ground_amplitude`, `spin_whole`, `subunit_ground`, and 5 more (PROOFS.json, filter by id).

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint (2), both already with the author:** A10 (the compact line; it stops at L28 to L32, "PROPOSED notation (for the author's yes or fix)", and decides only Layer 1's line) and B9 (the older Bridge pages; it decides only the PORT part). In full under the last heading.
- [SPEC, read by program] it declares 2; it waits on A10 (= 04 A10 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 40)), B9 (= 04 B9 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 81)).
- [02a] Question 20 [DECISION] The older Bridge pages (Part IV). (A5) Blocks: `objects-framework`, `object-geometry`, `object-granularity`, `object-collapse`, `geometry-where-when-what`. [= 04 B9 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 81), by the crosswalk of plan/02_MAP.md]
- [02a] Question 21 [DECISION] (Part IV, 20) The compact line of Granularity. (B4) Blocks: `object-granularity`. [= 04 A10 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 40), by the crosswalk of plan/02_MAP.md]
- [02a] Question 22 [DECISION] Part IV, 20 and 21: is the manuscript you promised the pair of index documents? (F5) Blocks: `object-granularity`, `object-collapse`; the pointer in `gr-field-equations`. [= 04 B13 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 95), by the crosswalk of plan/02_MAP.md]
- [plan, by program] waits on: A10 (04 A10 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 40)) | B9 (04 B9 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 81)) (its SPEC's list (b), with the join's waits that name an index id).
- [join, 4 December; superseded by its SPEC's list (b)] the fix round of GRN (seven TWO HOLDERS) and its move to v0.6 | B4 (the compact line) | the tensor's problem statement to the author (V05 item 20).

**(c) Lean proofs to write**

- [SPEC] **(c) Lean to write, in order: 3 + 3 conditional + 1 after its derivation** (GP-3 added by SERIES-ALIGN-10, queue C10-6; before, "2 + 3 conditional + 1 after its derivation"). c1, c2 (frozen now; one writer of ROOT-L, after its current writer); GP-3 (frozen: (i) without its number, (ii) in the form of CHECK-DERIVE-GRAIN-PREMISE correction 9, (iii); its number after the controller decides G7 for it); c3 after a4's check; c4 after a4, only if a4 states a statement of S-BAND's kind; c5 after a3, only if a3 derives the least steps; c6 after its derivation (moved here from `build-particle-overview` c3: queue G3). Waited on, not written here: `space-spin` S4 (conditional); `wf-born-rule` C6; `attr-standing-waves` C2, C6; `object-geometry`'s general clock card (queue S1); `collapse-minimum-step`'s general counterexamples (3.5).
- [PROOFS] to state: `admitted_readings_differ_by_unit` (card c2 of `docs/object-granularity/SPEC.md`).
- [PROOFS] to state: `distinguishable_waves_finite` (card GP-3 of `docs/object-granularity/SPEC.md`).
- [PROOFS] to state: `finite_modes_under_band_trips` (card c4 of `docs/object-granularity/SPEC.md`).
- [PROOFS] to state: `granularity_two_form_period` (card c1 of `docs/object-granularity/SPEC.md`).
- [PROOFS] to state: `least_steps_each_space` (card c5 of `docs/object-granularity/SPEC.md`).
- [PROOFS] to state: `projective_phase_lift` (card S4 of `docs/space-spin/SPEC.md`).
- [PROOFS] to state: `whole_value_leaves_modes_unbounded` (card c3 of `docs/object-granularity/SPEC.md`).
- [join] Lean missing: gate audit; physics proofs; the tensor; the five admissions. [B, D]
- [files] Lean on file: read by program: plan\PROOFS.json ties 36 rows to it at statement level (frozen 1, proved 24, reviewed 4, to state 7); 102 more at file level only
- [files] proof gate: read by program: plan\PROOFS.json at statement level: GENERAL 10, NOT YET THROUGH THE PROOF GATE 24, SPECIFIC 2
- [join, 4 December] proof gate: never checked [D]

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by his word (7).** - d1 How the collapse works (the author, 1 December 2026: "How collapse works is out of scope of this document"; registry 2.1, msg_955). - d2 Further proofs about clock ticks (28 October 2026, K-168): "Proving any additional clock tick info is beyond the scope of what we want to work on right now." His later words lead where they reach: the fundamental frequency F that "will define the minimum clock tick" (5 December 2026) brings the tick's size back (3.5 (v); a12, DT-10); what stays set aside is any further tick result beyond that size. - d3 The 26-dimension Geometry v15 and its ten-prompt granularity sequence, with the GC series (RL-840): the author (2 December 2026): "1. We'll treat the 26D version as an earlier version which might provide hints." Hints only; never a source. - d4 The first paper (the author, 25 November 2026: "Ignore paper number 1."). - d5 Everything on the outcome's form, the use of the placements of whole units among them (GRN-11; the author, 1 December 2026: "mark anything related to N5 as not solvable until de have fully defined N5"). - d6 A change of basis of the seven spaces, on which registry 2.2's second clause depends (A2's footnote): the author (1 December 2026): "after we finish, we can investigate a change of basis set". - d7 The decision whether the seven spaces are fundamental or sit at a tilt (the author, 2 December 2026: "We need to "know how to make the decision". We don't need to make the decision."); how to make it stays (`objects-framework` 3.4 (ii)).
- [SPEC, read by program] list (d): d1, d2, d3, d4, d5, d6, d7 (7 items; it declares 7).

### `object-collapse` · The complete Collapse

*SPEC:* `docs/object-collapse/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* derivation checked. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 6 blockers (OBJ:GEOMETRY:D-13, OBJ:GRANULARITY:GRN-OPT, OBJ:GRANULARITY:K-M3.4, OBJ:GRANULARITY:K-M3.5, OBJ:GRANULARITY:K-X.13, OBJ:GRANULARITY:K-X.15).

*Proofs tied to it ([PROOFS]):* 42 at statement level (to state 4, proved 29, reviewed 5, set aside 4); 296 more at file level only (frozen 7, proved 289). Gate, statement level: NOT YET THROUGH THE PROOF GATE 34, GENERAL 5, NOT GENERAL 2, FIRST VERDICT ONLY 1.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (9).** a1 **REV-LEAN-COL** (T5, Claude): the one independent review of today's change to `ConservationAxiom.lean` (four statements moved to `RollsOccurAt`; `rollsOccurAt_of_rollsOccur`, `rollsOccur_degenerate`, `rollsOccurAt_nonvacuous` new) and `Handedness.separation_test`; the module had no independent review before (CFO README, CONSERVATION-AXIOM). a2 **GATE-COL** (Claude, a review): the gate audit of the 39 CFO modules and of `Gemini/B/Coverage.lean`, card by card, from the verdicts below; with each module's home (the trips and domains of the whole-turn test, TRIP-DOMAIN; ownership and one clock, COL-37). a3 **DERIVE-C2** (T1, Claude), then CHECK-C2 (T2): 3.8. a4 **DEF-COL** (Claude, from on-file text, nothing derived): 3.4 (iv) and (v) as applied, 3.10 (iii) with its data, 3.7 with the domain's written form, held here (queue O2); each with the library row it changes at the next candidate. a5 **W1** (Claude): the claim box, Sections 1, 2, 6 and the block on established physics. a6 **Stubs and exports** (gate point 9): the old and new text of the candidate's export rows that cite SPECIFIC Lean (COL.at-once → Document 5's general results; COL.offset → F-2; COL.curved-odds → its general parts; COL.axiom-needed → 3.4 (iii); COL.keeps → "at the input that collapses"), for the controller to apply. a7 **The CFO README's CONSERVATION-AXIOM section** brought to `RollsOccurAt` (it still states the universal ROLLS-OCCUR and glosses `Conservation` with the retired word for the collapse). a8 **PD-COL** (T6, Claude: the Collapse at all times on every space goes against textbook physics): one physics derivation for each Lean proof of the minimum set, after a2. a9 **The per-space rows** COL-31 to COL-39: each row's Form, worked band and constants pointed to its space document, the Collapse part kept (a holder task, as `objects-framework` H1 to H13).
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "in part". The surveys' views: B: can start in the template after the fix round; N5 items marked as msg_992 asks; F: cannot start: an object file that passes its consistency read against axioms v0.6; A: cannot: the object files are its inputs; A5; D: the gate audit; publish the 18 local modules; review Momentum.
- [PROOFS] 27 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `AF_13_3`, `AF_15_3`, `AF_15_5`, `waiting_force_breaks_momentum`, `curved_odds_strictMono`, `odds_eq_share_of_physical_volume`, `odds_greater_in_curved_space`, `odds_gt_flat_iff`, `offset_toward_body`, `centreShift_leaves_shares_free`, `total_centreShift`, `fibreData_not_implied`, and 15 more (PROOFS.json, filter by id).
- [PROOFS] 2 statements tied to it that a physics-proofs moved page marks NOT GENERAL; each moved page names the general proof (msg_1198: find every reference, find the general proof, replace, then scrub): `delayed_force_changes_momentum`, `forces_at_one_moment_add_to_zero`.

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint (0).** No new question; see "For the author".
- [SPEC, read by program] it declares 0; it waits on no question.
- [02a] Question 11 [HINT] Part II, 2: which curved space makes the collapse more likely? (F1) Blocks: `wf-born-rule`, `force-gravity-overlap`, `force-electrostatic-overlap`, `object-collapse`. [= 04 A3 (ANSWERED; plan\04_QUESTIONS_FOR_CHRIS.md line 19), by the crosswalk of plan/02_MAP.md]
- [02a] Question 20 [DECISION] The older Bridge pages (Part IV). (A5) Blocks: `objects-framework`, `object-geometry`, `object-granularity`, `object-collapse`, `geometry-where-when-what`. [= 04 B9 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 81), by the crosswalk of plan/02_MAP.md]
- [02a] Question 22 [DECISION] Part IV, 20 and 21: is the manuscript you promised the pair of index documents? (F5) Blocks: `object-granularity`, `object-collapse`; the pointer in `gr-field-equations`. [= 04 B13 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 95), by the crosswalk of plan/02_MAP.md]
- [02a] Question 27 [DECISION] (Index coverage) Decay, antimatter, momentum and hadrons have no index item. (E4) Blocks: `object-collapse`, `build-particle-overview`, `bsm-pattern`, `force-weak-overlap`, `unify-*`. [= 04 B1 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 58), by the crosswalk of plan/02_MAP.md]
- [join, 4 December; superseded by its SPEC's list (b)] the fix round of COL (1 NEW DIFFERS, 2 TWO HOLDERS) and its move to v0.6 | the gate audit of the CFO Lean (D).

**(c) Lean proofs to write**

- [SPEC] **(c) Lean to write, in order (2).** OC-2 (freeze now; placed here, queue O1; drafted in GeneralBatch1 and checked, its correction D6 for the Lean writer); OC-1 (after DERIVE-C2 and its check). One writer per root.
- [PROOFS] to state: `collapse_changes_overlapped_odds` (card OC-1 of `docs/object-collapse/SPEC.md`).
- [PROOFS] to state: `history_total_kept` (card C1 of `docs/geometry-baryon-constraints/SPEC.md`).
- [PROOFS] to state: `kept_totals_allow_absence` (card C2 of `docs/attr-antiparticle/SPEC.md`; card OC-2 of `docs/object-collapse/SPEC.md`).
- [PROOFS] to state: `odds_from_local_rulers` (card C2 of `docs/wf-born-rule/SPEC.md`).
- [join] Lean missing: gate audit; publication of 18 modules; review of Momentum; physics proofs. [D]
- [files] Lean on file: read by program: plan\PROOFS.json ties 42 rows to it at statement level (proved 29, reviewed 5, set aside 4, to state 4); 296 more at file level only
- [files] proof gate: read by program: plan\PROOFS.json at statement level: FIRST VERDICT ONLY 1, GENERAL 5, NOT GENERAL 2, NOT YET THROUGH THE PROOF GATE 34
- [join, 4 December] proof gate: never checked [D]

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by the author's word (7).** d1 **How the collapse works**: which option is drawn, the values of 𝒞, how daughters are assembled, how a pair's content passes into light, why each piece comes out with its sign (COL-25). The author (1 December 2026): "We might want to put a note saying "How collapse works is out of scope of this document"." and "it's not something we can or should attempt to solve as we build these papers". d2 **N5, the outcome's form** (X-14, ALARM 2) and all on it: the physics reading of 3.4 (ii) on `Roll`; C5 for two or more units and FIBRE-DATA; the goals `AlwaysCollapseFamily_goal`, `PhaseRetained_goal`, `WholesAreParts_goal`, `FibreData_goal` (they leave LISTS' "solvable now"); placements as the outcome; the part of 3.8 that rests on the form. The author (1 December 2026): "mark anything related to N5 as not solvable until de have fully defined N5". d3 **The complete definition of the domain's edge** (as `collapse-velocity` d2). The author (1 December 2026): "I think the cosmology work will be required in order for us to get the complete definition." (Cited for it: `cosmo-registered-edge`, SERIES-ALIGN-7, queue CR3.) d4 **Worked examples and toy calculations** (COL-22's muon numbers, CE's analyser times, the worked bands of COL-35 to COL-39). The author (3 December 2026): "My expectation is we will ONLY include specific toy calculations of worked examples once the thoery is completed." d5 **The 26-dimension version and the GC series** (COL-23's notation). The author (2 December 2026): "We'll treat the 26D version as an earlier version which might provide hints." d6 **The first paper**: never opened or cited. The author (25 November 2026): "Ignore paper number 1." d7 **The life hypothesis** (msg_895), in its place in the order. The author (30 November 2026): "Let's run this after all other lean proofs finish and only if Claude usage is less then 95%. It is lowest priority, and we have limited tokens."
- [SPEC, read by program] list (d): d1, d2, d3, d4, d5, d6, d7 (7 items; it declares 7).
- [PROOFS] set aside: `AlwaysCollapseFamily_goal`, `FibreData_goal`, `PhaseRetained_goal`, `WholesAreParts_goal`.
- [holds, text match] "Conservation laws require collapse to moves content and never removes it. --> Collapse obeys conservation." And: "We might want to put a note saying "How collapse works is out of scope of this document"." (msg_955)

### `collapse-decay` · Decay

*SPEC:* `docs/collapse-decay/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* Codex draft checked. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 8 blockers (OBJ:COLLAPSE:COL-22, OBJ:COLLAPSE:M-12, OBJ:COLLAPSE:X-25, OBJ:GEOMETRY:GEO-X-8, OBJ:GRANULARITY:GRN-6, OBJ:GRANULARITY:GRN-9, OBJ:GRANULARITY:GRN-OPT, OBJ:GRANULARITY:K-X.15).

*Proofs tied to it ([PROOFS]):* 13 at statement level (to state 8, proved 4, reviewed 1); 0 more at file level only (none). Gate, statement level: NOT YET THROUGH THE PROOF GATE 12, GENERAL 1.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (7).** a1 DERIVE-DECAY (T1; Codex may draft its Lean first, section 4a, then one Claude check): 3.1 to 3.5, 3.7, 3.8 in the class above; first step, the join of D-2's pseudo code; the obligation of 3.3; OCCUPY with C2 (3.4); then CHECK-DECAY (T2). a2 DERIVE-DECAY-CLOCK (T1, Claude, general relativity): 3.6 and the block E2; then CHECK. a3 The claim box, Sections 1, 2, 6 and the block on established physics, from on-file text (Claude). a4 The list of common specific cases (the author, 3 December 2026: "We can create a list of common, specific cases."), one sentence each naming the general result, no number: the spin packet through the analyser (3.4); the electron and the proton (3.4, on their complete geometries, not yet on file; the null searches as constraints); the free and the bound neutron (3.4 with 3.7: a channel whose daughters' amount of energy exceeds the parent's is closed); the muon stopped and stored (3.3, 3.6); Λ → pπ⁻ (3.7); the neutrino tags (3.4, on their complete geometries, not yet on file; S066TMR as a constraint through its model: SERIES-ALIGN-5, queue NE5, `particle-electron-neutrino` H6). a5 For Codex: the observations of Section 7 (the page's table), each read at its source with every printed digit and its uncertainty (rule 11), OBSERVED for what the apparatus registered, IMPORT for evaluated means; TM-10's anchor (the reported muon mean, TISHCHENKO 13, PR D87 052003, 2.1969803 ± 0.0000021 ± 0.0000007 μs, 1.6 × 10¹² μ⁺ events, IMPORT; positive muons only, so no CPT pairing enters: the anchor, queue U3; the listing's OUR AVERAGE, 2.1969811 ± 0.0000022 μs, pools both signs and so rests on the CPT pairing, IMPORT: a second reading, never the anchor; the PDG RPP 2026 listing on file marks MuLan's 2011 letter, WEBBER 11, 2.1969803 ± 0.0000022 μs, as superseded by it: CHECK-DRAFT-COLLAPSE-DECAY S3) fixes only the one combination r p. a6 Reviews owed on called Lean: `filtered_mean` (shared with the momentum SPEC's a4), `moving_observer_reads`. a7 Stubs where SPECIFIC Lean is cited (gate point 9; list below).
- [plan] not part of the join of 4 December: its entry was added from its SPEC (Added Saturday 5 December 2026, 22:06 PST (by date) by PLAN-REGISTER-SYNC, from the SPEC alone. Not part of the survey join of 4 December: no can_start, feeds, holds or survey_views; the SPEC carries ).
- [PROOFS] 4 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `odds_gt_flat_iff`, `collapse_keeps_of_conservation`, `positive_odds_iff`, `decay_totals_kept`.

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint (0).** No new question; see "For the author".
- [SPEC, read by program] it declares 0; it waits on no question.

**(c) Lean proofs to write**

- [SPEC] **(c) Lean to write, in order (5 + 1).** D-1 (freeze now); D-6, D-2 for any set A (`no_outcome_without_totals`, held here: queue F3) with D-2 (i) its instance, D-3, D-8 (after a1's first step); D-2 (ii) (after a1); D-5 (after a2; possibly a substitution). One writer per root, after the root's current writer.
- [PROOFS] to state: `channel_shares` (card D-8 of `docs/collapse-decay/SPEC.md`).
- [PROOFS] to state: `decay_totals_of_conservation` (card D-6 of `docs/collapse-decay/SPEC.md`).
- [PROOFS] to state: `history_total_kept` (card C1 of `docs/geometry-baryon-constraints/SPEC.md`).
- [PROOFS] to state: `split_share_curved` (card D-3 of `docs/collapse-decay/SPEC.md`).
- [PROOFS] to state: `stable_iff_no_separating_option` (card D-2 of `docs/collapse-decay/SPEC.md`).
- [PROOFS] to state: `survival_product` (card D-1 of `docs/collapse-decay/SPEC.md`).
- [PROOFS] to state: `survival_read_by_observer` (card D-5 of `docs/collapse-decay/SPEC.md`).
- [PROOFS] to state: `turn_signs_agree` (card S7 of `docs/space-spin/SPEC.md`).
- [files] Lean on file: read by program: plan\PROOFS.json ties 13 rows to it at statement level (proved 4, reviewed 1, to state 8)
- [files] proof gate: read by program: plan\PROOFS.json at statement level: GENERAL 1, NOT YET THROUGH THE PROOF GATE 12

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by the author's word (5).** d1 How the collapse works: the draw, the assembly of daughters, the order inside one event, "why a piece arrives with its sign" (COL-25). The author (1 December 2026): "We might want to put a note saying "How collapse works is out of scope of this document"." and "it's not something we can or should attempt to solve as we build these papers." It retires the page's running-phase draw (D1) and DECAY-C2's stop at the signed attachment. d2 Every piece remains, piece by piece. The author (1 December 2026): "No piece is lost --> this is easy to prove logically. Honestly, I don't even think we need it. Maybe start by defining what you mean by lost.", then "please do this" to the totals route (3.7). d3 Worked examples and toy calculations. The author (3 December 2026): "My expectation is we will ONLY include specific toy calculations of worked examples once the thoery is completed." d4 The 26-dimensional version (the `Witness` models use 26 coordinates). The author (2 December 2026): "We'll treat the 26D version as an earlier version which might provide hints." d5 The first paper: never opened or cited.
- [SPEC, read by program] list (d): d1, d2, d3, d4, d5 (5 items; it declares 5).

### `collapse-fusion` · Fusion

*SPEC:* `docs/collapse-fusion/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* Codex draft checked. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 12 blockers (OBJ:COLLAPSE:COL-10, OBJ:COLLAPSE:COL-13, OBJ:COLLAPSE:COL-17, OBJ:COLLAPSE:M-12, OBJ:COLLAPSE:TM-3, OBJ:COLLAPSE:X-12, OBJ:COLLAPSE:X-14, OBJ:COLLAPSE:X-21, OBJ:COLLAPSE:X-23, OBJ:GEOMETRY:D-13, OBJ:GRANULARITY:GRN-OPT, OBJ:GRANULARITY:K-X.15); through object-collapse, collapse-decay.

*Proofs tied to it ([PROOFS]):* 10 at statement level (to state 5, proved 5); 0 more at file level only (none). Gate, statement level: NOT YET THROUGH THE PROOF GATE 9, GENERAL 1.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (7).** a1 DERIVE-FUSION (T1; Codex may draft its Lean first, section 4a, then one Claude check; 3.5's reading of w and 3.6 are Claude's): first step, R1 or R2 and the definition of σ (3.1); 3.1 to 3.7 in the class above; the obligation of 3.3; then CHECK-FUSION (T2). a2 For the controller, no question: freeze FU-2 (it replaces `split_chance_*` as instances); D-2 for any set A is placed once, in `collapse-decay` (queue F3), and this document calls it (G2, G7). a3 The claim box, Sections 1, 2, 6 and the block on established physics, from on-file text (Claude). a4 The list of common specific cases (the author, 3 December 2026: "We can create a list of common, specific cases."), one sentence each naming the general result, no number: the neutron captured on the proton with its photon (3.4, 3.7; III-19); two baryons with a sole product (3.4 (i); BNC-T16); the neutron and proton coming out as they went in (Keep, 3.3 with M-2); two unit waves on one mode (M-1's instance, MOMENTUM-1). a5 For Codex: the observations of Section 7, the measured cross-sections and products of the reactions on a4's list, each read at its source with every printed digit and its uncertainty (rule 11), OBSERVED for what the apparatus registered, IMPORT for evaluated values; which combination of χ_Fus and the epochs a measured cross-section fixes (the counterpart of decay's r p) is a1's (Claude). a6 Reviews owed on called Lean: MOMENTUM-1 (proved, review pending), the M-1 and M-2 cores and their physics statements (`momentum`), `filtered_mean` (shared with decay's a6 and momentum's a4). a7 Stubs where SPECIFIC Lean is cited (gate point 9; MOMENTUM-1's two-wave theorems → M-1, M-2).
- [plan] not part of the join of 4 December: its entry was added from its SPEC (Added Saturday 5 December 2026, 22:06 PST (by date) by PLAN-REGISTER-SYNC, from the SPEC alone. Not part of the survey join of 4 December: no can_start, feeds, holds or survey_views; the SPEC carries ).
- [PROOFS] 1 GENERAL statements proved with no independent review named for them (review owed): `literal_separation`.
- [PROOFS] 1 GENERAL statements with no section on a physics-proofs page (physics proof owed): `literal_separation`.
- [PROOFS] 4 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `odds_gt_flat_iff`, `collapse_keeps_of_conservation`, `positive_odds_iff`, `decay_totals_kept`.

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint (0).** No new question; see "For the author".
- [SPEC, read by program] it declares 0; it waits on no question.

**(c) Lean proofs to write**

- [SPEC] **(c) Lean to write, in order (2 + 1 conditional + 1 shared).** FU-2 (freeze now); FU-3 (after a1's first step); FU-1 (only on R2); D-2 for any set A (held by `collapse-decay`, queue F3; called here). One writer per root, after the root's current writer. M-1 and M-2 are `momentum`'s cards; D-1, D-3, D-6, D-8 are `collapse-decay`'s, called by substitution.
- [PROOFS] to state: `one_or_several_of_collision` (card FU-1 of `docs/collapse-fusion/SPEC.md`).
- [PROOFS] to state: `outcome_chance_bounds` (card FU-2 of `docs/collapse-fusion/SPEC.md`).
- [PROOFS] to state: `outcome_chance_positive_iff` (card FU-2 of `docs/collapse-fusion/SPEC.md`).
- [PROOFS] to state: `overlapped_options_null` (card M-1 of `docs/momentum/SPEC.md`).
- [PROOFS] to state: `regroup_of_count` (card FU-3 of `docs/collapse-fusion/SPEC.md`).
- [files] Lean on file: read by program: plan\PROOFS.json ties 10 rows to it at statement level (proved 5, to state 5)
- [files] proof gate: read by program: plan\PROOFS.json at statement level: GENERAL 1, NOT YET THROUGH THE PROOF GATE 9

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by the author's word (4).** d1 How the collapse works: the draw, the assembly of a product (COL-25). The author (1 December 2026): "it's not something we can or should attempt to solve as we build these papers." d2 Worked examples and toy calculations. The author (3 December 2026): "My expectation is we will ONLY include specific toy calculations of worked examples once the thoery is completed." d3 The 26-dimensional version (the notes of 19 October: "the same 26D location", W-0158). The author (2 December 2026): "We'll treat the 26D version as an earlier version which might provide hints." d4 The first paper: never opened or cited.
- [SPEC, read by program] list (d): d1, d2, d3, d4 (4 items; it declares 4).

### `collapse-velocity` · Velocity

*SPEC:* `docs/collapse-velocity/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 9 blockers (OBJ:COLLAPSE:COL-10, OBJ:COLLAPSE:COL-17, OBJ:COLLAPSE:COL-3, OBJ:COLLAPSE:M-12, OBJ:COLLAPSE:M-5, OBJ:COLLAPSE:M-6, OBJ:COLLAPSE:TM-3, OBJ:GRANULARITY:GRN-OPT, OBJ:GRANULARITY:M-5); through object-collapse, units-distance-velocity.

*Proofs tied to it ([PROOFS]):* 21 at statement level (to state 3, proved 15, reviewed 3); 0 more at file level only (none). Gate, statement level: NOT YET THROUGH THE PROOF GATE 11, GENERAL 5, FIRST VERDICT ONLY 3, SPECIFIC 1, NOT GENERAL 1.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (7).** a1 DERIVE-VEL (T1): 3.2, 3.4 in the class above (QVET_2's DT-16: one derivation; if the controller has queued DT-16 under force-gravity-overlap, this document calls it); Codex may draft 3.4 (i), (ii) in Lean first (section 4a), Claude writes (iii) and the check; then CHECK-VEL (T2). a2 DERIVE-VEL-READ (T1, Claude, general relativity): 3.5 and 3.6, whether V-2 and V-3 are substitutions, and whether SR-1 replaces CS-P11 inside `moving_observer_reads`; then CHECK. a3 The claim box, Sections 1, 2, 6 and the block on established physics, from on-file text (Claude). a4 The list of common specific cases (the author, 3 December 2026: "We can create a list of common, specific cases."), one sentence each naming the general result, no number: a free body between collapses (3.2, M-5 (e)); a body let go on a platform (3.4 (iii)); bodies whose odds overlap (3.3); a body from rest at one place to another (3.5 (I)); an observer in motion (3.6); a body through A's boundary (3.7); light (no observer moves with light, OWN_BOUNDARY item 6). a5 For Codex: V-1 (i)'s core; the observations of E1 and E2, each read at its source with every printed digit and its uncertainty (rule 11), OBSERVED for what the apparatus registered, IMPORT for evaluated values. a6 Reviews owed on called Lean: `moving_observer_reads`; `filtered_mean` (shared with momentum a4); `accepted_successor`. a7 Not cited, listed for the Part I edition: CB-5 `speed_at_boundary` and CB-6 `boundary_one_statement` (they place the boundary where the clock rate reaches zero, which the standing words exclude, and use two retired words, for an observer on a platform and for the amount of energy).
- [plan] not part of the join of 4 December: its entry was added from its SPEC (Added Saturday 5 December 2026, 22:06 PST (by date) by PLAN-REGISTER-SYNC, from the SPEC alone. Not part of the survey join of 4 December: no can_start, feeds, holds or survey_views; the SPEC carries ).
- [PROOFS] 2 GENERAL statements proved with no independent review named for them (review owed): `free_amount_rate`, `centre_from_momentum`.
- [PROOFS] 1 GENERAL statements with no section on a physics-proofs page (physics proof owed): `centre_from_momentum`.
- [PROOFS] 11 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `speed_at_boundary`, `headline_hypotheses_jointly_met`, `ob4_hypotheses_from_conservation`, `all_times_countermodels`, `clock_speed_inverse`, `energy_tendsto_at_edge`, `finite_energy_domain`, `finite_speed_supremum`, `speed_coordinate`, `zero_in_frame`, `three_fundamental`.
- [PROOFS] 1 statements tied to it that a physics-proofs moved page marks NOT GENERAL; each moved page names the general proof (msg_1198: find every reference, find the general proof, replace, then scrub): `delayed_force_changes_momentum`.

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint (0).** No new question; see "For the author".
- [SPEC, read by program] it declares 0; it waits on no question.

**(c) Lean proofs to write**

- [SPEC] **(c) Lean to write, in order (1 + 2).** V-1 (i) (freeze now), (ii) (after a1's first step), (iii) (after a1); V-2 and V-3 (after a2; possibly substitutions). M-2 and M-5 are momentum's, built there first. One writer per root, after the root's current writer.
- [PROOFS] to state: `carried_velocity_successive_events` (card V-1 of `docs/collapse-velocity/SPEC.md`).
- [PROOFS] to state: `speed_below_C_from_conservation` (card V-2 of `docs/collapse-velocity/SPEC.md`).
- [PROOFS] to state: `velocity_read_by_observer` (card V-3 of `docs/collapse-velocity/SPEC.md`).
- [files] Lean on file: read by program: plan\PROOFS.json ties 21 rows to it at statement level (proved 15, reviewed 3, to state 3)
- [files] proof gate: read by program: plan\PROOFS.json at statement level: FIRST VERDICT ONLY 3, GENERAL 5, NOT GENERAL 1, NOT YET THROUGH THE PROOF GATE 11, SPECIFIC 1

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by the author's word (5).** d1 How the collapse works, the draw included. The author (1 December 2026): "We might want to put a note saying "How collapse works is out of scope of this document"." d2 The complete definition of the domain's edge. The author (1 December 2026): "I think the cosmology work will be required in order for us to get the complete definition. If needed, we can work on these gaps, and mark anything related to N5 as not solvable until de have fully defined N5." (The edge is the work of COSMO-CLOSURE and OVERLAP-EDGE.) d3 Worked examples and toy calculations. The author (3 December 2026): "My expectation is we will ONLY include specific toy calculations of worked examples once the thoery is completed." d4 The 26-dimensional version. The author (2 December 2026): "We'll treat the 26D version as an earlier version which might provide hints." d5 The first paper: never opened or cited.
- [SPEC, read by program] list (d): d1, d2, d3, d4, d5 (5 items; it declares 5).

### `collapse-minimum-step` · The minimum collapse step in an accessible region

*SPEC:* `docs/collapse-minimum-step/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* derivation written. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 6 blockers (OBJ:GRANULARITY:K-1.3, OBJ:GRANULARITY:K-M3.5, OBJ:GRANULARITY:K-M3.6, OBJ:GRANULARITY:K-M3.8, OBJ:GRANULARITY:K-X.13, OBJ:GRANULARITY:K-X.7).

*Proofs tied to it ([PROOFS]):* 28 at statement level (to state 2, proved 22, reviewed 4); 0 more at file level only (none). Gate, statement level: GENERAL 26, NOT YET THROUGH THE PROOF GATE 2.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (9).** - a1 **The freeze (T3) of c1 to c3** (the controller): `step_one_number_iff` carded as new, `conservedAmong_fixed_iff` cited for the durations half (K12); then one writer of ROOT-L places them beside `LeastStep.lean`. - a2 **DERIVE-GC** (T1; pure mathematics, For Codex, a Claude agent in its place while Codex is out): GC-2 and GC-3 in the general case with GC-2's class written exactly; GC-4 (ii) in the general case; GC-1's composition written out; then CHECK (T2). Hints: none needed; LS section 5 is the one-packet form. - a3 **The gate's scrub** (PROOF_GATE point 9; Claude): every reference to `ms26_needs_inside`, `route_not_least`, `ms41_facts` and the independence models as carriers (TR, the object files, `object-granularity` 3.5, the minimum-scale README, the catalog) found, listed, and replaced by GC-1 to GC-3 once proved; a stub now where none is proved yet. Nothing to remove from the public repository: none of them is in release 1.2.0. - a4 **The list of common specific cases** (msg_1208; Claude), one sentence each naming its general result: MS (41)'s packet (c4; its zero is DERIVE-TICK's attained band floor); MS (37) to (40) (GC-4); MS (44) and the ground doublet (`common_frequency`; DERIVE-TICK R6); 6.2's two-share family (`phase_estimate`, first moment only); `ms26_needs_inside` (GC-1); the geometric manuscript's shrinking compact packet (`ruler_floor` needs P5, P6: `object-granularity` 3.5 (iv)); the textbook's one least length for every observer (3.3 (iv)); equal speeds in different directions (3.3 (ii)). - a5 **The page's text from on-file text** (Claude): the claim box (F.1 with its conditions), Sections 1, 2, 6, 7, the appendix of unfounded objections (below), the appendix of what is shown and not yet shown (DERIVE-STEP-OBS section 9, word for word; the next-release list); the author's published prose copied word for word where it stands, every sentence of the next-release list LISTED for him, not changed. - a6 **Physics derivations (T6)** of c1 to c3 from DERIVE-STEP-OBS section 17, after the freeze. - a7 **The deciding observations at their sources** (Claude; P-CONT and P-INT): the minimum-scale README's (line 156), "successive collapse configurations of one registered particle, their displacement measured on one observer's registered rulers, compared with the floor for its class"; DERIVE-TICK section 16's (it decides nothing about A3 and A4 until η_max is fixed); for P-INT none on file (what would have to be observed: physics item 8). Search first; Mandelstam and Tamm, Margolus and Levitin read at source as comparison (For Codex: sources). - a8 **DERIVE-SHARE-M** (T1; Claude: special relativity at a place): whether each mode carries the same action |b_j|² for observers in relative motion at a place, for a general mode; on file SR-L26 for light along the motion and the platforms' case. It may stop, and says where. Hint, quoted whole: the author (17 November 2026, msg_139): "3. It's what the math says. Planck's constant stays the same in every frame". Needed only by `least_step_motion`. - a9 **Pictures P1 to P4** (For Codex), light and dark.
- [plan] its entry is made by program from its index row and the SPECs that cite it (24 lines cite it).
- [PROOFS] 22 GENERAL statements proved with no independent review named for them (review owed): `clock_ratio_eq_fdr_integral`, `same_clock_iff_fdr_integral_zero`, `planck_fixes_scale`, `calibrated_packet`, `observer_class`, `axis_separation`, `literal_separation`, `overlap_neg`, `ruler_floor`, `action_floor`, `admission_gap`, `canonical_pairing`, and 10 more (PROOFS.json, filter by id).
- [PROOFS] 20 GENERAL statements with no section on a physics-proofs page (physics proof owed): `planck_fixes_scale`, `calibrated_packet`, `observer_class`, `axis_separation`, `literal_separation`, `overlap_neg`, `ruler_floor`, `action_floor`, `admission_gap`, `canonical_pairing`, `chord_bound`, `common_frequency`, and 8 more (PROOFS.json, filter by id).

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint (0).** No question is new, and none waiting on the author blocks a statement here. A7 (what small is: AN-3) and the NOT FIXED constants E_cap,O, η_max,O block only the floor's value; no statement here holds a value.
- [SPEC, read by program] it declares 0; it waits on no question.

**(c) Lean proofs to write**

- [SPEC] **(c) Lean to write, in order (5 + 1 conditional).** c1, c2, c3 (frozen after a1; held here); c5 (a call chain, after C10-7 places g2); c4 (after a2 and its check); c6 only if the rebuilt page keeps the bounded-region clause; then their physics derivations (T6). Waited on, not written here: g2 (`granularity-the-grain`); DERIVE-TICK's cards and `class_floor_strict` (`object-granularity` 3.5 (v)); c5 of `object-granularity` (3.8).
- [PROOFS] to state: `bounded_form_no_floor` (card c6 of `docs/collapse-minimum-step/SPEC.md`).
- [PROOFS] to state: `space_floor_needs_inside` (card c5 of `docs/collapse-minimum-step/SPEC.md`).
- [files] Lean on file: read by program: 19 declarations named in its SPEC's gate tables are on file; plan\PROOFS.json ties 28 rows to it at statement level (proved 22, reviewed 4, to state 2)
- [files] proof gate: read by program: its SPEC's gate tables give GENERAL 19 (names on file with a verdict; TR\docs\collapse-minimum-step\SPEC.md); plan\PROOFS.json at statement level: GENERAL 26, NOT YET THROUGH THE PROOF GATE 2

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by the author's word (3).** - d1 The first paper and the work packages built for it. The author (25 November 2026): "Ignore paper number 1." The published page never cites it. - d2 How the collapse works, the draw included: NEAREST restricts the set the collapse draws from, never how. The author (1 December 2026, msg_955): "We might want to put a note saying "How collapse works is out of scope of this document"." - d3 Worked examples and toy calculations in the rebuilt page (MS (37) to (44), 6.2's family): they stay on the published version 1.0; in the rebuilt page only as toy boxes after their general counterexamples, each listed to the author. The author (3 December 2026): "My expectation is we will ONLY include specific toy calculations of worked examples once the thoery is completed."
- [SPEC, read by program] list (d): d1, d2, d3 (3 items; it declares 3).

### `granularity-the-grain` · The grain

*SPEC:* `docs/granularity-the-grain/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 5 blockers (OBJ:GRANULARITY:K-M3.5, OBJ:GRANULARITY:K-M3.6, OBJ:GRANULARITY:K-M3.8, OBJ:GRANULARITY:K-X.13, OBJ:GRANULARITY:K-X.7).

*Proofs tied to it ([PROOFS]):* 23 at statement level (to state 7, proved 13, reviewed 3); 0 more at file level only (none). Gate, statement level: NOT YET THROUGH THE PROOF GATE 12, GENERAL 11.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (7).** - a1 **The project manager's decisions that unblock list (c)** (the controller; no agent): C10-7 (SERIES-ALIGN-10 section 3: G2 and G7 pass for L1 in its general form, L2 and L3; L2, L3 and `rescaled_comparison` are instances of one general scaling statement); the holder of g1 and g2 (proposed here, H3); the file of g3 (H4). - a2 **B54's sources, read at source** (For Codex; held here with a4, H1): Ehrenfest 1911; Poincaré 1911 to 1912; FIRAS's spectrum; Planck 2018's vacuum energy; the Clay Mathematics Institute's official statements of the Navier–Stokes and Yang–Mills problems and the Navier–Stokes status as of the reading (the gap list writes "apparently settled", not verified); Mandelstam and Tamm; Margolus and Levitin. Each with what it states, and every number at full precision with its uncertainty and unit. - a3 **The deciding observations at their primary sources** (Claude; they bear on P-HIST): the minimum-scale README's (line 156), "successive collapse configurations of one registered particle, their displacement measured on one observer's registered rulers, compared with the floor for its class", and on the same data whether the displacements cluster at d_min = κ_P QC/E (NEAREST) or spread above it; the least time between distinguishable configurations of one registered pattern of known energy that differ by a delay alone, against (1 − η)ħ/E and DERIVE-TICK's sharp comparisons; timing an indexed mode and measuring its wavelength on independently registered rulers (CB-INSIDE); for U-v, II-gran App. C row 1. Search first: none is on file. - a4 **The list of common specific cases** (msg_1208; Claude), one sentence each naming its general result: a packet of one frequency (`common_frequency`: U-ii with a set of one member); `ms26_needs_inside` (L3); U-4's witness (c3); the electric line under S-BAND, n ≤ E L_Q/(π v_Q ħ) (c4 at σ = ħ); MS (41)'s packet (`object-granularity` 3.5 (iii), κ_P); a point source at r → 0 (U-2 row 6, 3.5); the textbook's one least length for every observer (3.3 (ii): each observer's own floor; not derived as common). - a5 **The page's text from on-file text** (Claude): the claim box (F.1 with its conditions), Sections 1, 2, 6 and 7, the appendix of unfounded objections (below), the appendix of what is shown and not yet shown (the derivation's section 10, word for word), each statement at the check's strength. - a6 **DERIVE-GRAIN-EPOCH** (T1; Claude: general relativity): in the general case, a pattern's grain as O reads configurations of it at other moments, past and future, through A3.2 and the clock rates along the path at each moment (OE-1, OE-2, held by `unify-gravity`), and what of the author's hint the mathematics carries; it may stop, and says where. Hints: The author (5 December 2026, msg_1381, one sentence): "Granularity is smallest at the persent, and grows in the past and future." The author (17 November 2026, msg_137, one sentence): "We'll show that planks constant is constant in this frame of reference, but get's more and more granular compared to someone else's frame of reference which is constant throughout the thought experiment." Then CHECK (T2). - a7 **Pictures P1 to P3** (For Codex), light and dark.
- [plan] its entry is made by program from its index row and the SPECs that cite it (14 lines cite it). Placed here by `TR\docs\object-granularity\SPEC.md`: a4 (line 74).
- [PROOFS] 9 GENERAL statements proved with no independent review named for them (review owed): `same_clock_iff_fdr_integral_zero`, `calibrated_packet`, `canonical_pairing`, `common_frequency`, `packet_step`, `phase_estimate`, `pure_time`, `rescaled_comparison`, `smaller_action_same_pairing`.
- [PROOFS] 8 GENERAL statements with no section on a physics-proofs page (physics proof owed): `calibrated_packet`, `canonical_pairing`, `common_frequency`, `packet_step`, `phase_estimate`, `pure_time`, `rescaled_comparison`, `smaller_action_same_pairing`.
- [PROOFS] 5 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `grain_site_derivative`, `wholeTurn_iff`, `wave_exists_iff_wholeTurn`, `action_difference`, `least_sector`.

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint (0).** No new question, and none waiting on the author blocks a statement here. A7 (what small is: AN-3) and the NOT FIXED values E_cap,O and η_max,O block only the grain's value; no statement here holds a value.
- [SPEC, read by program] it declares 0; it waits on no question.

**(c) Lean proofs to write**

- [SPEC] **(c) Lean to write, in order (3).** g1 and g2 (new, general, pure mathematics; frozen after C10-7; For Codex; then their physics derivations, T6), and g3 (call chains placed where the controller says; no new proof). Waited on, not written here: GP-3, c3, c4 (`object-granularity`); the tick's cards (DERIVE-TICK section 17, `object-granularity` 3.5 (v)); `collapse-minimum-step`'s general counterexamples.
- [PROOFS] to state: `d_le_dist` (card g3 of `docs/granularity-the-grain/SPEC.md`).
- [PROOFS] to state: `distinguishable_finite_action` (card g1 of `docs/granularity-the-grain/SPEC.md`).
- [PROOFS] to state: `distinguishable_placements` (card g3 of `docs/granularity-the-grain/SPEC.md`).
- [PROOFS] to state: `distinguishable_times` (card g3 of `docs/granularity-the-grain/SPEC.md`).
- [PROOFS] to state: `distinguishable_waves_finite` (card GP-3 of `docs/object-granularity/SPEC.md`).
- [PROOFS] to state: `finite_modes_under_band_trips` (card c4 of `docs/object-granularity/SPEC.md`).
- [PROOFS] to state: `whole_value_leaves_modes_unbounded` (card c3 of `docs/object-granularity/SPEC.md`).
- [files] Lean on file: read by program: 9 declarations named in its SPEC's gate tables are on file; modules or files named and on file: PastZero2.lean, PastZero3.lean, InsideSource.lean; plan\PROOFS.json ties 23 rows to it at statement level (proved 13, reviewed 3, to state 7)
- [files] proof gate: read by program: its SPEC's gate tables give GENERAL 8 (names on file with a verdict; TR\docs\granularity-the-grain\SPEC.md); plan\PROOFS.json at statement level: GENERAL 11, NOT YET THROUGH THE PROOF GATE 12

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by the author's word (4).** - d1 The first paper and the work packages built for it (msg_338, which the catalog lists beside this subject, is the first paper's and is not used). The author (25 November 2026): "Ignore paper number 1." - d2 How the collapse works. The author (1 December 2026, msg_955): "We might want to put a note saying "How collapse works is out of scope of this document"." - d3 The 26-dimension Geometry v15, hints only. The author (2 December 2026, msg_1086): "1. We'll treat the 26D version as an earlier version which might provide hints." - d4 Worked examples and toy calculations (U-4's witness, the electric instance, the numbers of a chosen pattern). The author (3 December 2026): "My expectation is we will ONLY include specific toy calculations of worked examples once the thoery is completed."
- [SPEC, read by program] list (d): d1, d2, d3, d4 (4 items; it declares 4).

### `geometry-baryon-constraints` · How the Geometry obeys the constraints from baryon numbers

*SPEC:* `docs/geometry-baryon-constraints/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 3 blockers (OBJ:GEOMETRY:GEO-C-5, OBJ:GEOMETRY:GEO-X-17, GAP-KEY:Q04:B9); through attr-standing-waves.

*Proofs tied to it ([PROOFS]):* 11 at statement level (to state 3, proved 7, reviewed 1); 0 more at file level only (none). Gate, statement level: NOT YET THROUGH THE PROOF GATE 6, GENERAL 2, SPECIFIC 2, INSTANCE 1.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (9).** a1 DERIVE-BNC (T1, Claude): 3.2 to 3.8 in the class above, the common specific cases as instances, n1 to n6 stated exactly; then CHECK-BNC (T2). a2 C1 and C2 to Codex on the frozen statements; then the one check of each draft. a3 (Codex) every number recomputed exactly: the 41 residuals and the coefficient solve, the two partner predictions, the event balances of 3.2 and 3.7, the parity of 2I₃ + B + H_f on each row; the three search limits and the three nuclear spins read at their sources, with units and confidence levels, never from the page. a4 (Codex) the population: the page's Particle Data Group 2024 rows against census edition 5 (OC-1) and `Roster`'s 41 names; state which carries. a5 the common specific cases, one sentence each, as above. a6 the decision section, as above. a7 the block on established physics (Claude). a8 Sections 1, 2, 6 from on-file text, the author's words exact; the label table and the word list of the PORT part. a9 one physics derivation each for C1 and C2; P1 to P6.
- [plan] not part of the join of 4 December: its entry was added from its SPEC (Added Saturday 5 December 2026, 22:06 PST (by date) by PLAN-REGISTER-SYNC, from the SPEC alone. Not part of the survey join of 4 December: no can_start, feeds, holds or survey_views; the SPEC carries ).
- [PROOFS] 1 GENERAL statements proved with no independent review named for them (review owed): `spin_character_parity`.
- [PROOFS] 2 GENERAL statements with no section on a physics-proofs page (physics proof owed): `free_evolution_conserves`, `spin_character_parity`.
- [PROOFS] 3 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `factors_on_fibres`, `collapse_keeps_of_conservation`, `wave_exists_iff_wholeTurn`.

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint (1), already with the author:** B9 (the older Bridge pages; it decides only what becomes of the published page). In full under the last heading. None new: A11, B3, A9 are decided on file (above); the label of baryon-number keeping is decided by the newer word (R2).
- [SPEC, read by program] it declares 1; it waits on B9 (= 04 B9 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 81)).
- [plan, by program] waits on: B9 (04 B9 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 81)) (its SPEC's list (b), with the join's waits that name an index id).

**(c) Lean proofs to write**

- [SPEC] **(c) Lean to write, in order (2):** C1, C2; both freeze now; Codex. Waited on: `attr-antiparticle` C3; `collapse-decay` D-6, D-2.
- [PROOFS] to state: `decay_totals_of_conservation` (card D-6 of `docs/collapse-decay/SPEC.md`).
- [PROOFS] to state: `history_total_kept` (card C1 of `docs/geometry-baryon-constraints/SPEC.md`).
- [PROOFS] to state: `separate_readings_match` (card C2 of `docs/geometry-baryon-constraints/SPEC.md`).
- [files] Lean on file: read by program: plan\PROOFS.json ties 11 rows to it at statement level (proved 7, reviewed 1, to state 3)
- [files] proof gate: read by program: plan\PROOFS.json at statement level: GENERAL 2, INSTANCE 1, NOT YET THROUGH THE PROOF GATE 6, SPECIFIC 2

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by the author's word (3):** d1 the Collapse's workings (1 December 2026: "We might want to put a note saying "How collapse works is out of scope of this document"."): the page's analyser event (C-APP, C-END, C-VOL, C-PHASE, C-TRIG, C-JUMP, the apparatus, its buffer and mark) leaves; the totals kept (A3 item 5) and the odds (settled, ODDS-1) stay. d2 making the decision on the spaces (2 December 2026, above). d3 worked examples until the theory is complete (3 December 2026: "My expectation is we will ONLY include specific toy calculations of worked examples once the thoery is completed."); none is carried.
- [SPEC, read by program] list (d): d1, d2, d3 (3 items; it declares 3).

### `units-distance-velocity` · The fundamental units of distance and velocity

*SPEC:* `docs/units-distance-velocity/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* derivation checked. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 2 blockers (OBJ:GEOMETRY:M3-e, OBJ:GRANULARITY:K-X.13); through object-granularity, lib-anchors.

*Proofs tied to it ([PROOFS]):* 97 at statement level (to state 6, proved 87, reviewed 4); 0 more at file level only (none). Gate, statement level: NOT YET THROUGH THE PROOF GATE 82, GENERAL 12, SPECIFIC 2, INSTANCE 1.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (9; a9 added by SERIES-ALIGN-7, queue CU2).** a1 The port's relabels and pointers, from on-file text (Claude; the docstrings by the patterns root's Lean writer in a later release): IP3 in `ClockEnergy` → SR-1 through V-2; PRODUCT-EXT → SA-5 with SA-6; RP premise 2 → SA-6 with O-LIGHT; the instance theorems cited as instances (PORT); the page's numbers at `lib-anchors`' digits. a2 DERIVE-UNITS-OBS (T1, Claude, general relativity): 3.4's conversion and 3.6; whether U-1 is a substitution; ONE-RATE, with it and without it; msg_1403's clock, citing COSMO-CLOSURE; then CHECK (T2). a3 DERIVE-ISPEED (T1; Codex may draft in Lean first, section 4a; Claude checks): 3.7 (iii) item 2, **held by `object-granularity`** 3.8 with its card c5, Granularity's grain (SERIES-ALIGN-5, queue A4-1: one holder for the least length per least time step on each internal space; held here before, by queue U1; `granularity-the-grain` holds the premise task a4 only, queue G1); cited here, and U-2 calls its least steps; it may stop, and says where. a4 The claim box, Sections 1, 2, 6 and the block on established physics, from on-file text (Claude). a5 The list of common specific cases (msg_1208), one sentence each naming its general result, no number: the SI's units (3.3 (I)); a body still in the frame taking the reading (`zero_in_frame`); light at an observer's own place (SA-6); a body with rest energy at any finite energy (V-2); the observer at infinite distance (3.6 (I)); an electric wave at twice or half C with the same frequencies (3.7 (i) at d); a moving inertia wave at any internal speed (`moving_family`). a6 For Codex: U-3; the physics derivations (T6) of the called general Lean of 3.1 to 3.3 and 3.7 (i), (ii), pure mathematics of a change of units and of a dilation (question 2 lifted for drafts, section 4a; Claude checks); the code of P1, P2, P5. a7 Owed on the called Lean: the kernel replay of `InternalWaveSpeed.SpeedFix` in the project (its README: "No kernel replay or guard audit was run in the project for this unit"); one review against the gate (T5) of MinimumScale.Fundamental, MinimumScale.Units, SpeedUnit and SpeedFix (their reviews of 30 November came before the gate; `lib-anchors`: "proof_gate: never checked"). a8 To `lib-anchors` (placed: `lib-anchors` holds them, its For the controlling session 6, queue K4): the register of the constants of the seven spaces with the library's newer states (pattern-overview a4, R1, R2); `millikan_training`, `millikan_action` and `millikan_inverse` as AN-1's test; AN-3's two tallies (objects-framework H8). a9 DERIVE-SOURCE-LENGTH (T1, Claude, general relativity; SERIES-ALIGN-7, queue CU2): 3.8 in the general case, beginning now for an arrangement every part of which is still, from Document 6, 3.6 (a) and the bridge's rulers; for an arrangement whose parts move apart it waits on `cosmology-list` c5 and on the law at every moment of an arrangement that changes (Part I; SERIES-ALIGN-6, CO3); it may stop, and says where.
- [plan] not part of the join of 4 December: its entry was added from its SPEC (Added Saturday 5 December 2026, 22:06 PST (by date) by PLAN-REGISTER-SYNC, from the SPEC alone. Not part of the survey join of 4 December: no can_start, feeds, holds or survey_views; the SPEC carries ).
- [PROOFS] 8 GENERAL statements proved with no independent review named for them (review owed): `planck_fixes_scale`, `electric_whole`, `translation_minimum`, `axis_separation`, `overlap_neg`, `euclidean_step`, `pure_time`, `millikan_inverse`.
- [PROOFS] 9 GENERAL statements with no section on a physics-proofs page (physics proof owed): `light_signal_time`, `planck_fixes_scale`, `electric_whole`, `translation_minimum`, `axis_separation`, `overlap_neg`, `euclidean_step`, `pure_time`, `millikan_inverse`.
- [PROOFS] 76 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `colour_signed_size`, `complete_size`, `electric_size`, `minimum_energy_inverse`, `speed_not_forced`, `shared_sizes`, `all_times_countermodels`, `ceiling_excludes_two_not_forces`, `dilate_onFile`, `dilate_readings`, `dispersion_dilate`, `frequency_premise_not_forcing`, and 64 more (PROOFS.json, filter by id).

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint (0).** No new question; A7 is cited (For the author).
- [SPEC, read by program] it declares 0; it waits on no question.

**(c) Lean proofs to write**

- [SPEC] **(c) Lean to write, in order (1 + 2 conditional).** U-3 (freeze now; Codex); U-1 (after a2, only if not a substitution; gemini root); U-2 (after a3, only if a3 derives it; patterns root). One writer per root, after the root's current writer.
- [PROOFS] to state: `anchors_in_every_observers_units` (card U-1 of `docs/units-distance-velocity/SPEC.md`).
- [PROOFS] to state: `equation_part_forces_no_speed` (card U-3 of `docs/units-distance-velocity/SPEC.md`).
- [PROOFS] to state: `internal_speed_from_least_steps` (card U-2 of `docs/units-distance-velocity/SPEC.md`).
- [PROOFS] to state: `shift_with_distance` (card c5 of `docs/cosmo-shift/SPEC.md`).
- [PROOFS] to state: `speed_below_C_from_conservation` (card V-2 of `docs/collapse-velocity/SPEC.md`).
- [PROOFS] to state: `velocity_read_by_observer` (card V-3 of `docs/collapse-velocity/SPEC.md`).
- [files] Lean on file: read by program: plan\PROOFS.json ties 97 rows to it at statement level (proved 87, reviewed 4, to state 6)
- [files] proof gate: read by program: plan\PROOFS.json at statement level: GENERAL 12, INSTANCE 1, NOT YET THROUGH THE PROOF GATE 82, SPECIFIC 2

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by the author's word (3).** d1 The page's three toy calculations: the made-up units (6, 2, 5) with their table; the electric wave at twice C as an illustration; the inertia wave at speeds 5 and 10 at 3/5 of C. The author (3 December 2026): "My expectation is we will ONLY include specific toy calculations of worked examples once the thoery is completed." 3.7 carries the general counterexample in their place. d2 The first paper: never opened or cited. The author (25 November 2026): "Ignore paper number 1." d3 How the Collapse works: the update at every time enters only as the map of a history (`update_keeps_step`). The author (1 December 2026): "We might want to put a note saying "How collapse works is out of scope of this document"."
- [SPEC, read by program] list (d): d1, d2, d3 (3 items; it declares 3).

## Part V · Full unification of general relativity and the quantum forces

### `unify-gravity` · The complete quantum theory of gravity

*SPEC:* `docs/unify-gravity/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 6 blockers (OBJ:COLLAPSE:M-12, OBJ:COLLAPSE:M-6, OBJ:GRANULARITY:K-1.3, GAP-KEY:Q04:A6, GAP-KEY:Q04:A4, GAP-KEY:Q04:B13).

*Proofs tied to it ([PROOFS]):* 39 at statement level (to state 5, proved 14, reviewed 20); 54 more at file level only (proved 54). Gate, statement level: GENERAL 22, NOT YET THROUGH THE PROOF GATE 10, NOT GENERAL 3, SPECIFIC 2, FIRST VERDICT ONLY 2.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (7).** - a1 Sections 1 to 3 and 6 for U2.1 to U2.8 and U2.10 from the called results, each condition kept (Claude). - a2 The block on established physics below, bridge then extension, E1 to E9 (Claude). - a3 The gate audit of the older gravity Lean the plan cites, from `LEAN_GENERALITY_VERDICTS.md` (Claude, a review): PROOF-2, PROOF-3, FIELD-1, `Forces.Projection` (`gravity_strength`, `radialOverlap`, `radial_shell_average`; `LISTS.md`: "gate audit owed"), CollapseOffset's gravity statements; a stub wherever SPECIFIC Lean leaves (gate point 9). - a4 The measurement section's sources at full precision (U3.10's list; a data agent, Claude: Codex is out until 10 December, SERIES_ALIGN_4, the particle-muon data tasks); no result rests on them. - a5 The PORT list below applied to the plan's cards: the card map, the retired words, the retired premises (Claude). - a6 The return U3.R written as its pseudo code over the holders, with each holder's state (Claude). - a7 Physics derivations: none new (N = 0); link each called result's own.
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "no".
- [PROOFS] 2 GENERAL statements proved with no independent review named for them (review owed): `own_length_surface_equality`, `pure_time`.
- [PROOFS] 2 GENERAL statements with no section on a physics-proofs page (physics proof owed): `force_on_every_carrier`, `pure_time`.
- [PROOFS] 7 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `bodyForce_bound`, `inverse_square_from_premise1`, `odds_eq_share_of_physical_volume`, `odds_gt_flat_iff`, `offset_toward_body`, `gravity_strength`, `spin_whole`.
- [PROOFS] 3 statements tied to it that a physics-proofs moved page marks NOT GENERAL; each moved page names the general proof (msg_1198: find every reference, find the general proof, replace, then scrub): `schwarzschild_holding_acceleration_carries_function`, `delayed_force_changes_momentum`, `two_body_instances`.

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint (3; all already with the author; entered once; no new question).** b1 A6 (gravitational waves; blocks U2.10's carrier; stop on file: Document 5 NU-14). b2 A4 (the wave between collapses; blocks U2.9 and UG-4; stop on file: `object-geometry` b1). b3 B13 (b) (which index document holds how the rest energy enters the curvature; decides UG-5; stop on file: msg_1214, QVET_2 FG-b3). In full under "For the author".
- [SPEC, read by program] it declares 3; it waits on b1 (= 04 A6 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 29)), b2 (= 04 A4 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 22)), b3 (= 04 B13 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 95)).
- [02a] Question 24 [HINT] (Part V, 22) Gravitational waves: what takes a binary's orbital energy and moves the detector's arms? (E6) Blocks: `unify-gravity`. [= 04 A6 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 29), by the crosswalk of plan/02_MAP.md]
- [plan, by program] waits on: force-gravity-overlap | b1 (= 04 A6 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 29)) | b2 (= 04 A4 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 22)) | b3 (= 04 B13 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 95)) (its SPEC's list (b), with the join's waits that name an index id).
- [join, 4 December; superseded by its SPEC's list (b)] E6 (gravitational waves).

**(c) Lean proofs to write**

- [SPEC] **(c) Lean to write, in order (4).** 1 UG-1 (placement and call chain; after the held corrections). 2 UG-2 (placement; after the held corrections). 3 UG-4 (stub; after A4 and DT-16). 4 UG-5 (stub; only on B13 (b)). ROOT-G, one writer at a time; neither placement needs a new proof.
- [PROOFS] to state: `boundary_by_both_routes` (card UG-1 of `docs/unify-gravity/SPEC.md`).
- [PROOFS] to state: `curvature_read_by_waves` (card W1 of `docs/wf-curvature/SPEC.md`).
- [PROOFS] to state: `matter_waves_set_curvature` (card UG-5 of `docs/unify-gravity/SPEC.md`).
- [PROOFS] to state: `observers_quantum_floors` (card UG-2 of `docs/unify-gravity/SPEC.md`).
- [PROOFS] to state: `standing_states_on_curvature` (card UG-4 of `docs/unify-gravity/SPEC.md`).
- [join] Lean missing: everything under force-gravity-overlap. [D, E]
- [files] Lean on file: read by program: plan\PROOFS.json ties 39 rows to it at statement level (proved 14, reviewed 20, to state 5); 54 more at file level only
- [files] proof gate: read by program: plan\PROOFS.json at statement level: FIRST VERDICT ONLY 2, GENERAL 22, NOT GENERAL 3, NOT YET THROUGH THE PROOF GATE 10, SPECIFIC 2
- [join, 4 December] proof gate: Part I general; the rest never checked [D]

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by the author's word (8).** - d1 How the collapse works (registry 2.1). The author (1 December 2026): "We might want to put a note saying "How collapse works is out of scope of this document"." - d2 Worked examples and toy calculations. The author (3 December 2026): "My expectation is we will ONLY include specific toy calculations of worked examples once the thoery is completed." - d3 Every expansion in place of the general calculation (the plan's series in G; msg_756's estimate). The author (3 December 2026): "I'm very nervous about this. We need to remove them because I can't think of a valid reason to use an approximation." and (28 November 2026) "This isn't part of the derivation." - d4 Where a potential energy's rest-energy equivalent sits. The author (3 December 2026): "For now, we don't know how the universe encodes the rest energy." - d5 The rulers at a body's centre. The author (3 December 2026): "You can make a note that we have a manuscript in the works to explain this. We'll release the manuscript in the next 10 days." - d6 Why gravity is weaker than the electric force. The author (13 November 2026): "I basically was just saying "don't worry about Why gravity is so much weaker than the electric force". Once you figure out who all the forces work, the answer will be obvious (and impossible before)." - d7 The comparison of the rulers between bodies with a rebuilt solution of Einstein's for the same comparison. The author (27 November 2026): "I think we're making this much too complicated. Also, we've established that the GR solutions have errors. So, this seems like a waste of tokens." - d8 The first paper: never opened or cited. The author (25 November 2026): "Ignore paper number 1."
- [SPEC, read by program] list (d): d1, d2, d3, d4, d5, d6, d7, d8 (8 items; it declares 8).

### `unify-electrostatics` · The complete quantum theory of electrostatics

*SPEC:* `docs/unify-electrostatics/SPEC.md`; its four lists are not in one section headed "The four lists" (a SPEC of more than one document): they are not copied here; read them in the SPEC.

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 2 blockers (GAP-KEY:Q04:B11, GAP-KEY:Q04:A4); through force-gravity-overlap, force-electrostatic-overlap.

*Proofs tied to it ([PROOFS]):* 21 at statement level (to state 12, proved 9); 0 more at file level only (none). Gate, statement level: NOT YET THROUGH THE PROOF GATE 21.

**(a) Solvable now**

- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "no".
- [PROOFS] 9 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `odds_eq_share_of_physical_volume`, `odds_gt_flat_iff`, `offset_eq`, `twice_sum`, `two_point_offset`, `inverse_square_iff`, `electric_strength`, `inverse_square_from_inverse_distance`, `no_overlap_no_force`.

**(b) Not solvable without a hint**

- [SPEC, read by program] it declares 2; it waits on b1 (= 04 B11 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 85)), b2 (= 04 A4 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 22)). 2 list (b) lines (lines 209, 410); line 410 is the one whose nearest heading naming an index id names `unify-electrostatics`.
- [02a] Question 23 [DECISION] (Part V, 23) Magnetism and light in the electrostatics document. (E3) Blocks: `unify-electrostatics`. [= 04 B11 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 85), by the crosswalk of plan/02_MAP.md]
- [plan, by program] waits on: force-electrostatic-overlap | b1 (= 04 B11 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 85)) | b2 (= 04 A4 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 22)) (its SPEC's list (b), with the join's waits that name an index id).
- [join, 4 December; superseded by its SPEC's list (b)] E3 (does it include magnetism and light).

**(c) Lean proofs to write**

- [PROOFS] to state: `clockChange_modal` (card c1 of `docs/space-charge/SPEC.md`).
- [PROOFS] to state: `electric_form_not_unique` (card c2 of `docs/space-charge/SPEC.md`).
- [PROOFS] to state: `electric_local_factor` (card E-3 of `docs/force-electrostatic-overlap/SPEC.md`).
- [PROOFS] to state: `electric_offset_every_wave` (card E-1 of `docs/force-electrostatic-overlap/SPEC.md`).
- [PROOFS] to state: `electric_results_in_offset_frame` (card E-6 of `docs/force-electrostatic-overlap/SPEC.md`).
- [PROOFS] to state: `holders_inventory_across_collapses` (card X-2 of `docs/force-carrying-excitation/SPEC.md`).
- [PROOFS] to state: `mirror_modal` (card c3 of `docs/space-charge/SPEC.md`).
- [PROOFS] to state: `odds_centre_offset_every_wave` (card F-2 of `docs/force-gravity-overlap/SPEC.md`).
- [PROOFS] to state: `offset_bounded_every_separation` (card E-5 of `docs/force-electrostatic-overlap/SPEC.md`).
- [PROOFS] to state: `select_form_electric` (card c2 of `docs/space-charge/SPEC.md`).
- [PROOFS] to state: `select_local_factor_electric` (card E-4 of `docs/force-electrostatic-overlap/SPEC.md`).
- [PROOFS] to state: `turning_const_of_whole` (card C4 of `docs/attr-standing-waves/SPEC.md`; card c4 of `docs/space-charge/SPEC.md`).
- [join] Lean missing: everything under force-electrostatic-overlap. [D, E]
- [files] Lean on file: read by program: plan\PROOFS.json ties 21 rows to it at statement level (proved 9, to state 12)
- [files] proof gate: read by program: plan\PROOFS.json at statement level: NOT YET THROUGH THE PROOF GATE 21
- [join, 4 December] proof gate: never checked [D]

**(d) Set aside by his word**

- [SPEC, read by program] list (d): d1, d2, d3, d4, d5 (5 items; it declares 5).

### `unify-strong` · The complete quantum theory of the strong nuclear force

*SPEC:* `docs/unify-strong/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 2 blockers (GAP-KEY:Q04:A2, GAP-KEY:Q04:A7).

*Proofs tied to it ([PROOFS]):* 23 at statement level (to state 7, proved 15, reviewed 1); 0 more at file level only (none). Gate, statement level: NOT YET THROUGH THE PROOF GATE 19, GENERAL 3, INSTANCE 1.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (10; a2, a3, a5 and a10 are held by `force-strong-overlap` with Part A, queue FS1, and cited here).** a1 (A) Sections 1 to 3 and 6 for A.1, A.3, A.4, A.5, A.7 from the on-file Lean above, with result 8's wording. a2 (A) DERIVE-CONF (T1) for S-1 (S-2 at its holder, `attr-standing-waves` C3: queue L-b), then CHECK (T2); one physics derivation each. a3 (A) S-3 to Codex, then CHECK. a4 (A, B) The gate audit (G1 to G10) of every cited theorem, verdicts as in PORT; stubs where SPECIFIC Lean leaves (`colour_scan`; II-sF's numbers). a5 (A) DERIVE-KC-LOCAL-FACTOR: the local factor an internal overlap sets at M3,1's places, from each space's own metric (GEO-X-3) (SERIES-ALIGN-6, queue FS2: 3.A6's task takes its corrected target; before, "the local factor the odds take on an internal space's options"; `force-strong-overlap` a3 is this task), carried as far as the mathematics goes, with both answers of b1 stated. a6 (B) DT-13 and DT-4 for the electric and spin parts. a7 (B) B-2 DERIVE-COLOUR-FORM (Claude; held by `space-colour` c6, cited: queue C1). a8 (B) The constraints of 3.B2 and 3.B4 as exact statements a candidate must meet (msg_884). a9 (A, B) The block on established physics. a10 (A) D7 for colour restated as an offset target; D07's tube labelled IMPORT.
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "no".
- [PROOFS] 3 GENERAL statements proved with no independent review named for them (review owed): `colour_closings`, `complete_cancellation`, `free_separation_work`.
- [PROOFS] 3 GENERAL statements with no section on a physics-proofs page (physics proof owed): `colour_closings`, `complete_cancellation`, `free_separation_work`.
- [PROOFS] 12 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `colour_J_power`, `eps_add`, `scalar_branch`, `wholeTurn_iff`, `positive_odds_iff`, `dSpace_imp_dJoint`, `colour_line_sign`, `electric_colour_joint_only`, `three_fundamental`, `electric_thirds`, `separated_electric`, `free_separation_closed`.

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint (2; both already on his list, entered once).** b1 = A2, with his words of 4 December (stops: SEQ_AUDIT W-A; FORCES_MECHANISM, "to derive (UNI-37)"; II-sF, "Physical hadronic binding is stopped at [no derived relative-support interaction or complete separated-product map]"). b2 = A7 (stop: registry 3.3, "not yet registered"). In full under "For the author".
- [SPEC, read by program] it declares 2; it waits on b1 (= 04 A2 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 15)), b2 (= 04 A7 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 32)).
- [02a] Question 14 [HINT] (Part II, 7 and Part V, 24) Is there a distance between the quarks inside one particle? (E2) Blocks: `force-strong-overlap`, `unify-strong`. [= 04 A2 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 15), by the crosswalk of plan/02_MAP.md]
- [02a] Question 28 [HINT] (All numerical items of Parts VI to VIII) Registry entry 3.3, "what small is", has no vibration registered. (E7) Blocks: the six `quark-*`, `force-strong-overlap`, `unify-strong`, `lib-anchors`, `object-geometry`. [= 04 A7 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 32), by the crosswalk of plan/02_MAP.md]
- [plan, by program] waits on: force-strong-overlap | b1 (= 04 A2 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 15)) | b2 (= 04 A7 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 32)) (its SPEC's list (b), with the join's waits that name an index id).
- [join, 4 December; superseded by its SPEC's list (b)] E2.

**(c) Lean proofs to write**

- [SPEC] **(c) Lean to write, in order (4 + 4 stubs).** 1 S-2 (at its holder, `attr-standing-waves` C3: queue L-b; cited). 2 S-3 (Codex; freeze now). 3 S-1 (Claude; freeze now). 4 S-5 (after a5 and b1; not freezable); 2 to 4 are held by `force-strong-overlap`, its list (c) (SERIES-ALIGN-6, queue FS1), and cited here. 5 to 8 B-3 to B-6 (stubs; not freezable: b1, b2, a7). ROOT-L, after LEAN-P1-FIX has finished; build named modules only (the Quarks closure is about 50 GB).
- [PROOFS] to state: `acceleration_from_offset` (card F-4 of `docs/force-gravity-overlap/SPEC.md`).
- [PROOFS] to state: `domain_tests_general` (card C3 of `docs/attr-standing-waves/SPEC.md`).
- [PROOFS] to state: `lone_share_odds_zero` (card S-1 of `docs/force-strong-overlap/SPEC.md`; card S-1 of `docs/unify-strong/SPEC.md`).
- [PROOFS] to state: `select_form_colour` (card c6 of `docs/space-colour/SPEC.md`).
- [PROOFS] to state: `share_domains_every_space` (card S-2 of `docs/force-strong-overlap/SPEC.md`; card S-2 of `docs/unify-strong/SPEC.md`).
- [PROOFS] to state: `strong_overlap_local_factor` (card S-5 of `docs/force-strong-overlap/SPEC.md`; card S-5 of `docs/unify-strong/SPEC.md`).
- [PROOFS] to state: `whole_reading_parts_plus_overlap` (card S-3 of `docs/force-strong-overlap/SPEC.md`; card S-3 of `docs/unify-strong/SPEC.md`).
- [join] Lean missing: a derivation of the separated colour energy. [D]
- [files] Lean on file: read by program: plan\PROOFS.json ties 23 rows to it at statement level (proved 15, reviewed 1, to state 7)
- [files] proof gate: read by program: plan\PROOFS.json at statement level: GENERAL 3, INSTANCE 1, NOT YET THROUGH THE PROOF GATE 19
- [join, 4 December] proof gate: never checked [D]

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by the author's word (7).** d1 How the collapse works (registry 2.1); the author (1 December 2026): "We might want to put a note saying "How collapse works is out of scope of this document"." d2 Worked examples (3 December 2026): "My expectation is we will ONLY include specific toy calculations of worked examples once the thoery is completed." This holds II-sF's numbers (2.52527096, ±0.26263548) and the three-share example (B14). d3 Decays are not a force (1 December 2026): "a natural result of the collapse acting on each dimension independently ... based on what granularity allows." d4 The 26-D version (2 December 2026): "We'll treat the 26D version as an earlier version which might provide hints." Its SU(3) invariants, −4/3 and β function are HINT only. d5 (1 December 2026): "FLUX is a red flag word. It has no meaning in our geometry. ... So is "field"." D07's tube stays an IMPORT comparison. d6 (2 December 2026): "In our system, operators and fields don't exist." d7 The first paper: never opened or cited.
- [SPEC, read by program] list (d): d1, d2, d3, d4, d5, d6, d7 (7 items; it declares 7).

### `unify-weak` · The complete quantum theory of the weak nuclear force

*SPEC:* `docs/unify-weak/SPEC.md`; its four lists are not in one section headed "The four lists" (a SPEC of more than one document): they are not copied here; read them in the SPEC.

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 4 blockers (OBJ:COLLAPSE:COL-22, OBJ:COLLAPSE:COL-36, OBJ:GEOMETRY:D-13, GAP-KEY:Q04:A1); through wf-born-rule, geometry-where-when-what, force-weak-overlap, force-strong-overlap, space-spin, objects-framework, collapse-decay, particle-w, particle-z.

*Proofs tied to it ([PROOFS]):* 15 at statement level (to state 5, proved 10); 0 more at file level only (none). Gate, statement level: NOT YET THROUGH THE PROOF GATE 15.

**(a) Solvable now**

- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "no".
- [PROOFS] 10 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `odds_eq_share_of_physical_volume`, `odds_gt_flat_iff`, `offset_eq`, `two_point_offset`, `wholeTurn_iff`, `c3_odds_eq_f1_odds_iff`, `decay_totals_kept`, `wave_exists_iff_wholeTurn`, `inverse_square_from_inverse_distance`, `no_overlap_no_force`.

**(b) Not solvable without a hint**

- [SPEC, read by program] it declares 1; it waits on b1 (= 04 A1 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 11)). 2 list (b) lines (lines 81, 163); line 163 is the one whose nearest heading naming an index id names `unify-weak`.
- [02a] Question 13 [HINT] (Part II, 6 and Part V, 25) Which phenomenon is "the weak nuclear force" in the index? (E1) Blocks: `force-weak-overlap`, `unify-weak`. [= 04 A1 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 11), by the crosswalk of plan/02_MAP.md]
- [plan, by program] waits on: force-weak-overlap | b1 (= 04 A1 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 11)) (its SPEC's list (b), with the join's waits that name an index id).
- [join, 4 December; superseded by its SPEC's list (b)] E1 (which phenomenon).

**(c) Lean proofs to write**

- [PROOFS] to state: `attribute_by_overlap` (card C7 of `docs/attr-standing-waves/SPEC.md`).
- [PROOFS] to state: `factor_from_internal_overlap` (card W-2 of `docs/unify-weak/SPEC.md`).
- [PROOFS] to state: `hand_from_cross_space_overlap` (card W-4 of `docs/unify-weak/SPEC.md`).
- [PROOFS] to state: `internal_overlap_filter` (card W-3 of `docs/unify-weak/SPEC.md`).
- [PROOFS] to state: `weak_offset_every_wave` (card W-1 of `docs/unify-weak/SPEC.md`).
- [join] Lean missing: everything. [D]
- [files] Lean on file: read by program: plan\PROOFS.json ties 15 rows to it at statement level (proved 10, to state 5)
- [files] proof gate: read by program: plan\PROOFS.json at statement level: NOT YET THROUGH THE PROOF GATE 15
- [join, 4 December] proof gate: not applicable

**(d) Set aside by his word**

- [SPEC, read by program] list (d): d1, d2, d3, d4, d5, d6, d7, d8, d9, d10 (10 items; it declares 10).

## Part VI · Particle reconstruction: quarks

### `build-particle-overview` · An overview of how we build a particle

*SPEC:* `docs/build-particle-overview/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* Codex draft checked. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 3 blockers (OBJ:GEOMETRY:GEO-X-11, OBJ:GRANULARITY:GRN-46, GAP-KEY:Q04:A11).

*Proofs tied to it ([PROOFS]):* 5 at statement level (to state 1, proved 3, reviewed 1); 0 more at file level only (none). Gate, statement level: NOT YET THROUGH THE PROOF GATE 3, GENERAL 2.

**(a) Solvable now**

- [SPEC] **(a) Solvable now** (execution waits on B3): a1 the step table above, every untried part marked (QS-18; UNI-14 to UNI-70; the gate audit; the physics derivations); a2 each step's library entry; a3 the roles as they ran, labelled EXPLANATION; a4 the template and the words of 3 December. **Total: 4.**
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "in part". The surveys' views: E: can start: from QS-01 and what was done; A: cannot: the particle hold (A6); D: the gate audit.
- [PROOFS] 1 GENERAL statements proved with no independent review named for them (review owed): `pure_wave_energy`.
- [PROOFS] 2 GENERAL statements with no section on a physics-proofs page (physics proof owed): `pure_wave_energy`, `signed_cosine_readout`.
- [PROOFS] 2 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `wave_exists_iff_wholeTurn`, `three_fundamental`.

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint:** B3 and A11, in full below; none new. **Total: 2.**
- [SPEC, read by program] it declares 2; it waits on B3 (= 04 B3 (ANSWERED; plan\04_QUESTIONS_FOR_CHRIS.md line 69)), A11 (= 04 A11 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 43)).
- [02a] Question 25 [DECISION] The hold on particles (Parts VI and VII). (A6) Blocks: `build-particle-overview`, the six `quark-*`, `quark-attributes`, the eleven `particle-*`. [= 04 B3 (ANSWERED; plan\04_QUESTIONS_FOR_CHRIS.md line 69), by the crosswalk of plan/02_MAP.md]
- [02a] Question 26 [DECISION] (Parts VI to VIII) The instance requirement for the particles. (C7) Blocks: `build-particle-overview`, `quark-*`, `particle-*`, `pattern-*`, `bsm-*`, `particle-standing-waves`, `quark-attributes`. [= 04 A11 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 43), by the crosswalk of plan/02_MAP.md]
- [02a] Question 27 [DECISION] (Index coverage) Decay, antimatter, momentum and hadrons have no index item. (E4) Blocks: `object-collapse`, `build-particle-overview`, `bsm-pattern`, `force-weak-overlap`, `unify-*`. [= 04 B1 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 58), by the crosswalk of plan/02_MAP.md]
- [plan, by program] waits on: B3 (04 B3 (ANSWERED; plan\04_QUESTIONS_FOR_CHRIS.md line 69)) | A11 (04 A11 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 43)) (its SPEC's list (b), with the join's waits that name an index id).
- [join, 4 December; superseded by its SPEC's list (b)] A6 (the particle hold) by Survey A's reading | C7 (whether each particle is an instance of one general construction).

**(c) Lean proofs to write**

- [SPEC] **(c) Lean, in order:** c1 `build_particle` as a general statement (reading 1 only; waits on A11; its parts are quark-up's c1; its export carries the whole's readings on M³ + M¹ beside the seven Forms': queue P1; its `joint` GAP in the checked draft, "construct one common preparation on sufficient Forms for the observed whole and every eligible row" (CHECK-DRAFT-BUILD-OVERVIEW C9), is X-g at the observed whole, held by `particle-standing-waves` 3.3 with GEO-X-11's restriction at its 3.1: SERIES-ALIGN-6, queue PS1, the GAP's statement unchanged); c2 `select_form(a)` for the six other spaces (`SEL-Q.generic` holds the inputs only): a derivation first, to state (on colour, the derivation is held by `space-colour` c6 `select_form_colour`, Claude's: queue C1; cited); c3 the complete-packet comparison on colour, flavour, inertia and the two couplings, the general admission G_a: **held by `object-granularity`**, its card c6 (SERIES-ALIGN-4, queue G3: a general statement shared across documents is held by the library object); cited here, as stated there: a derivation first, to state (on colour, on the Form of `space-colour` c6: queue C1); where it stops, the exact statement that is not yet understood. The join (QS-18) is quark-up's c8. **Total: 3.**
- [PROOFS] to state: `select_form_colour` (card c6 of `docs/space-colour/SPEC.md`).
- [join] Lean missing: gate audit. [D]
- [files] Lean on file: read by program: plan\PROOFS.json ties 5 rows to it at statement level (proved 3, reviewed 1, to state 1)
- [files] proof gate: read by program: plan\PROOFS.json at statement level: GENERAL 2, NOT YET THROUGH THE PROOF GATE 3
- [join, 4 December] proof gate: never checked [D]

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by the author's word:** d1 the Collapse's workings in step 5. The author (1 December 2026): "We might want to put a note saying "How collapse works is out of scope of this document"." d2 who writes. The author (29 November 2026): "I'd like to error on the side of NOT using Codex". **Total: 2.**
- [SPEC, read by program] list (d): d1, d2 (2 items; it declares 2).

### `quark-up` · The up quark

*SPEC:* `docs/quark-up/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* Codex draft checked. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 2 blockers (OBJ:GRANULARITY:GRN-46, GAP-KEY:Q04:A7); through pattern-spin.

*Proofs tied to it ([PROOFS]):* 22 at statement level (to state 1, frozen 3, proved 13, reviewed 5); 405 more at file level only (frozen 98, proved 307). Gate, statement level: NOT YET THROUGH THE PROOF GATE 11, GENERAL 9, SPECIFIC 1, INSTANCE 1.

**(a) Solvable now**

- [SPEC] **(a) Solvable now** (inputs on file; B3 answered, msg_1427 and msg_1428): a1 the words (PORT 3); a2 CU-P11's whole-turn clause and C-LIFT labelled AXIOM (msg_1047; the later word leads); a3 G and s_Q as the library holds them (PORT 5, 6); a4 the thirds as above; a5 the anti-up reading by reading; a6 the block on established physics; a7 the Collapse's workings set aside, the totals kept on both branches carried. **Total: 7.**
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "in part". The surveys' views: E: can start: Lean certified unit by unit, appendices agreed; a builder can write each in the template now, stating the antiquark reading by reading; A: cannot: the particle hold (A6); D: waits on the gate audit.
- [PROOFS] 3 statements frozen, proof not yet written: `monopole_release_goal`, `own_clock_motion_goal`, `centre_goal`.
- [PROOFS] 4 GENERAL statements proved with no independent review named for them (review owed): `pure_wave_energy`, `modal_persistence_closed`, `coherent_thirds`, `whole_wave_no_separate_up_spin`.
- [PROOFS] 6 GENERAL statements with no section on a physics-proofs page (physics proof owed): `force_on_every_carrier`, `pure_wave_energy`, `signed_cosine_readout`, `modal_persistence_closed`, `coherent_thirds`, `whole_wave_no_separate_up_spin`.
- [PROOFS] 10 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `odds_eq_share_of_physical_volume`, `collapse_keeps_of_conservation`, `wave_exists_iff_wholeTurn`, `separated_electric`, `least_energy_whole_closed`, `modal_additivity_closed`, `example_modes`, `monopole_release_goal`, `own_clock_motion_goal`, `centre_goal`.

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint:** A7, in full under "For the author"; none new. A5 (the spin sixths) has one home in the series, `pattern-spin`'s list (b), and is cited here (under "For the author", with what the up's files add). A11 and B3 are decided on file and not asked (above). **Total: 1 here (A5 is counted at its holder).**
- [SPEC, read by program] it declares 1; it waits on A7 (= 04 A7 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 32)).
- [plan, by program] waits on: A7 (04 A7 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 32)) (its SPEC's list (b), with the join's waits that name an index id).
- [join, 4 December; superseded by its SPEC's list (b)] the gate audit of the Quarks Lean (D) | A6, the particle hold (A); E reads the later words as acting on particles.

**(c) Lean proofs to write**

- [SPEC] **(c) Lean, in order** (cards): - c1 GENERAL-MOVE. In: the 61 class-G statements and the general `Lemma` theorems, as frozen (`claims.json` hashes). Out: the same propositions in general per-space files. Pseudo: search `Patterns`, `Pilot`, `CollapseFromObservation`, `ParticlePatterns` (call if found); else move unchanged; re-point the up closures and the five flavours (their word-for-word copies become calls: down 7, strange 7, charm 8, bottom 6, top 6). Test: the up files import only general files, Mathlib and their targets; every hash unchanged; build, axioms, kernel replay. Freeze now: yes. - c2 RELABEL: CU-P11, C-LIFT to AXIOM in docstrings and a new `claims.json` edition. Freeze now: yes. - c3 KERNEL: `leanchecker` on `Quarks.Up.Constants`, `Anti`, `Export` (receipts: G13; the whole-library replay hit the guard's 3600 s limit). - c4 PART-I CLOCKS: check whether IP3's k, the supplied N and h, and R-C-CLOCK (Δ ln f = gh/C²: one uniform acceleration over one height, a specific case of the integral of f · dr) are instances of `moving_observer_reads` (General/Motion.lean), `bridge_between_two_places` (General/Scale.lean), `clock_eq_exp_neg_fdr_integral_path` (AnyClock.lean); restate `centre_goal`, `own_clock_motion_goal` on them, or state exactly what differs; `monopole_release_goal` (the fall) cites Document 6, 3.5 (ii) and (iv) (`force_on_every_carrier`, `free_path`). The two Lean roots share no definitions (B10). To state, derivation first. - c5 ANCHORS: G as CODATA 2022 (`Fixes.torsion` kept as history); s_Q as K-Q.6 holds it; **calls `lib-anchors` c1** (the register regenerated, the one holder of the joint register: queue K3) rather than rerunning this file's own copy (`Targets.Constants`, `Constants.Closed.baseline`, `ForAll.full_rank`), whose removal is Lean task L4 (queue K3). To state. - c6 WIDEN: `capacity` for every parent charge and every N_Q; `annihilation_count` as a bound for every total energy and charge. To state. - c7 THE INSTANCE: `Quarks.Up.Export` restated as the up's substitution into `build_particle` (build-particle-overview c1; A11 decided on file), every docstring "Instance of". Waits on that card. - c8 QS-18, `Quarks.All.Constants`, `Quarks.All.Table`: after c1 to c5 on all six flavours; lengths as ratios until A7. "the exact data will be provided with the output of lean proof Quarks.All.Table." - c9 THIRDS: the joint closing and m from the Geometry; a derivation (T1) first. To state. **Total: 9.**
- [PROOFS] to state: `modal_spectrum_realizable` (card c6 of `docs/space-charge/SPEC.md`).
- [join] Lean missing: gate audit; QS-18 (the shared constants and the six-by-seven table) never ran; physics proofs. [D, E]
- [files] Lean on file: read by program: 5 declarations named in its SPEC's gate tables are on file; plan\PROOFS.json ties 22 rows to it at statement level (frozen 3, proved 13, reviewed 5, to state 1); 405 more at file level only
- [files] proof gate: read by program: its SPEC's gate tables give SPECIFIC 4 (names on file with a verdict; TR\docs\quark-up\SPEC.md); plan\PROOFS.json at statement level: GENERAL 9, INSTANCE 1, NOT YET THROUGH THE PROOF GATE 11, SPECIFIC 1
- [join, 4 December] proof gate: never checked against the gate [D]

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by the author's word.** d1 The Collapse's workings. The author (1 December 2026): "We might want to put a note saying "How collapse works is out of scope of this document". Personally, I think this (explaining collapse) is where mysticism enters into the picture." So the CE event's branch selection by the oscillator phase and its analyser threshold (III-15; `ce_event`, the branch values of `owner_totals`) leave; the totals kept on both branches stay, cited as an instance of `collapse_keeps_of_conservation` if its hypotheses hold (ROLLS-OCCUR taken at the input that collapses, `RollsOccurAt passes Occurs b`, never over every input vector: with A3 read per roll that form forces every conserved reading to zero, CHECK-DRAFT-COLLAPSE-DECAY C1, K1, which finds it in this document's draft, `branchTotals`, `bothBranches`; the per-input form is implied by it, so the citation only gets stronger, K4a). d2 Worked examples. The author (3 December 2026): "My expectation is we will ONLY include specific toy calculations of worked examples once the thoery is completed." The 27 instances and the two verdicts (A11 decided) wait for his yes by name. **Total: 2.**
- [SPEC, read by program] list (d): d1, d2 (2 items; it declares 2).
- [holds, text match] "In any case, we need to answer this question before we build any more particles." (msg_683 (27 Nov); answered by Attributes v2.6.0; whether the hold is lifted is A6)

### `quark-down` · The down quark

*SPEC:* `docs/quark-down/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 3 blockers (OBJ:GRANULARITY:GRN-46, GAP-KEY:Q04:A7, GAP-KEY:Q04:A5).

*Proofs tied to it ([PROOFS]):* 13 at statement level (frozen 2, proved 10, reviewed 1); 0 more at file level only (none). Gate, statement level: NOT YET THROUGH THE PROOF GATE 6, GENERAL 6, INSTANCE 1.

**(a) Solvable now**

- [SPEC] **(a) Solvable now** (inputs on file; B3 answered, msg_1427 and msg_1428): a1 the words (PORT 3); a2 the up's a2 (CU-P11's whole-turn clause and C-LIFT are AXIOM, msg_1047); a3 G and s_Q as settled (QVET_2 LIB-G, LIB-sQ); a4 the thirds as above, DN-COVER at its true size; a5 the antidown reading by reading; a6 the block on established physics; a7 the Collapse's workings set aside, the totals kept on every branch carried (`carried_balance` at its premises); a8 the three premises with two holders, both cited (PORT 4); a9 FOR CODEX (sources; not general relativity, nothing against textbook physics): the extracts DN-G14 names (the search coverage for a fifth Δ state; the Δ⁻ charge, channel and spin observations), every printed digit with its uncertainty. **Total: 9.**
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "in part". The surveys' views: E: can start: Lean certified unit by unit, appendices agreed; a builder can write each in the template now, stating the antiquark reading by reading; A: cannot: the particle hold (A6); D: waits on the gate audit.
- [PROOFS] 2 statements frozen, proof not yet written: `signs_goal`, `modal_persistence_goal`.
- [PROOFS] 6 GENERAL statements proved with no independent review named for them (review owed): `pure_wave_energy`, `modal_persistence_closed`, `pure_mode_closed`, `standing_wave_closed`, `coherent_thirds`, `whole_wave_no_separate_up_spin`.
- [PROOFS] 6 GENERAL statements with no section on a physics-proofs page (physics proof owed): `pure_wave_energy`, `modal_persistence_closed`, `pure_mode_closed`, `standing_wave_closed`, `coherent_thirds`, `whole_wave_no_separate_up_spin`.
- [PROOFS] 6 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `odds_eq_share_of_physical_volume`, `least_energy_whole_closed`, `sine_coeff`, `turn_closed`, `signs_goal`, `modal_persistence_goal`.

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint:** A7, A5, in full under "For the author"; the up's two; none new. A11 and B3 are decided on file and not asked (above). **Total: 2.**
- [SPEC, read by program] it declares 2; it waits on A7 (= 04 A7 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 32)), A5 (= 04 A5 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 26)).
- [plan, by program] waits on: A7 (04 A7 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 32)) | A5 (04 A5 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 26)) (its SPEC's list (b), with the join's waits that name an index id).
- [join, 4 December; superseded by its SPEC's list (b)] the gate audit of the Quarks Lean (D) | A6, the particle hold (A); E reads the later words as acting on particles.

**(c) Lean proofs to write**

- [SPEC] **(c) Lean, in order** (cards; one Lean writer for the patterns root; no card is general relativity or against textbook physics): - c1 GENERAL-MOVE (the down's part of the up's c1). In: the 18 class-G statements and the general lemmas of column "Down Lean", as frozen (QS-13 `claims.json` hashes). Out: each statement once, in the general per-space files; the seven proved-again closures become calls of the up's theorems, and the four Constants calls cite the general statements in place of `Quarks.Up.Constants` (gate table); where two statements hold one content, keep the wider (D_θ over `Electric.reflect`; complex over real data; `family_law` with `charge_at_position`), the other its instance; `conjugate_multiplier` widened to every j. Pseudo: search `Patterns`, `Pilot`, `ParticlePatterns`, `CollapseFromObservation`, the up's files (call if found); else move unchanged; re-point. Test: the down files import only general files, Mathlib and their targets; every hash unchanged; build, axioms, kernel replay. Freeze now: yes. Codex: yes. - c2 COMPLETE-FAMILY INVERSE. In: N, M ∈ ℕ; q_u, q_d ∈ ℝ; observed whole charges Q : ℕ → ℝ (OBSERVED as reported); `H_ADD N q_u q_d Q`, `DN_exhaust N M` (UNTRACED). Out: the frozen `family_inverse_goal M N (Q 0) (Q N) q_u q_d`, for every such family. Pseudo: `family_law` at the first and last positions; 0 < N from M ≥ 2; divide. With it its general counterexample (proof gate 5a): without DN_exhaust, every N ≥ 3 and every H-ADD family whose readings hold {2, 1, 0, −1} at four consecutive positions, with its q_d, and which of them NUCLEON-ADD keeps. Test: `delta_inverse` and `real_delta_inverse` follow by substitution; the two five-member theorems are instances of the counterexample. Freeze now: the inverse, yes; the counterexample after its derivation (T1). Codex: yes (pure mathematics). - c3 KERNEL: `leanchecker` on `Quarks.Down.*`, module by module (QVET_2 L-3; the hold was answered: msg_949, msg_951, msg_952). - c4 ANCHORS: after the up's c5 (G as CODATA 2022; s_Q = ħ), rerun the four Constants calls on the new edition. To state. - c5 RELABEL: QS-13's `claims.json` and docstrings: CU-P11's whole-turn clause and C-LIFT as AXIOM where cited; the words of PORT 3. Freeze now: yes. - c6 THE INSTANCE: the up's c7 for the down (`Quarks.Down.Export` as its substitution into `build_particle`; A11 decided on file). Waits on build-particle-overview c1. - c7 QS-18, the down's row of `Quarks.All.Constants` and `Quarks.All.Table` (the up's c8): "the exact data will be provided with the output of lean proof Quarks.All.Table." - c8 THIRDS: the up's c9 (the joint closing and m from the Geometry), which would fix −1/3 with 2/3; a derivation (T1) first. **Total: 8.**
- [join] Lean missing: gate audit; QS-18 (the shared constants and the six-by-seven table) never ran; physics proofs. [D, E]
- [files] Lean on file: read by program: 1 declarations named in its SPEC's gate tables are on file; plan\PROOFS.json ties 13 rows to it at statement level (frozen 2, proved 10, reviewed 1)
- [files] proof gate: read by program: its SPEC's gate tables give SPECIFIC 1 (names on file with a verdict; TR\docs\quark-down\SPEC.md); plan\PROOFS.json at statement level: GENERAL 6, INSTANCE 1, NOT YET THROUGH THE PROOF GATE 6
- [join, 4 December] proof gate: never checked against the gate [D]

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by the author's word.** d1 The Collapse's workings: the up's d1 and his words of 1 December 2026 quoted there. The down's instances leave: the CE analyser event on the neutron's spin (III-15, its branch values) and the selection on the C9 branch; the totals kept on every branch stay. d2 Worked examples: the up's d2 and his words of 3 December 2026 quoted there: DN-V2-READ, the Lemma instances and both verdicts (A11 decided) wait for his yes by name. **Total: 2.**
- [SPEC, read by program] list (d): d1, d2 (2 items; it declares 2).
- [holds, text match] "In any case, we need to answer this question before we build any more particles." (msg_683 (27 Nov); answered by Attributes v2.6.0; whether the hold is lifted is A6)

### `quark-strange` · The strange quark

*SPEC:* `docs/quark-strange/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 3 blockers (OBJ:GEOMETRY:M3-e, GAP-KEY:Q04:A7, GAP-KEY:Q04:A5).

*Proofs tied to it ([PROOFS]):* 21 at statement level (frozen 2, proved 19); 0 more at file level only (none). Gate, statement level: GENERAL 10, NOT YET THROUGH THE PROOF GATE 8, SPECIFIC 3.

**(a) Solvable now**

- [SPEC] **(a) Solvable now** (inputs on file; B3 answered, msg_1427 and msg_1428): a1 the words (PORT 3); a2 CU-P11's whole-turn clause and C-LIFT labelled AXIOM (the up's a2); a3 G and s_Q as the library holds them (the up's a3); a4 the thirds as above, TYPE-EXTENSION named among the claim's premises; a5 the antistrange reading by reading, flavour reflected or kept; a6 the flavour sign at its strength (kept between collapses, independent of the charge, not yet identified with S); a7 the block on established physics; a8 the Collapse's workings set aside, the totals kept on every branch carried, and the decay material (the Λ survival law, DY T3, the daughter maps) handed to `collapse-decay`, the channel balances kept here as checks. **Total: 8.**
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "in part". The surveys' views: E: can start: Lean certified unit by unit, appendices agreed; a builder can write each in the template now, stating the antiquark reading by reading; A: cannot: the particle hold (A6); D: waits on the gate audit.
- [PROOFS] 2 statements frozen, proof not yet written: `involution_goal`, `modal_persistence_goal`.
- [PROOFS] 9 GENERAL statements proved with no independent review named for them (review owed): `pure_wave_energy`, `reflection_sign`, `zero_reversal_rate`, `modal_persistence_closed`, `circle_readings`, `pure_mode_closed`, `standing_wave_closed`, `coherent_thirds`, `whole_wave_no_separate_up_spin`.
- [PROOFS] 9 GENERAL statements with no section on a physics-proofs page (physics proof owed): `pure_wave_energy`, `reflection_sign`, `zero_reversal_rate`, `modal_persistence_closed`, `circle_readings`, `pure_mode_closed`, `standing_wave_closed`, `coherent_thirds`, `whole_wave_no_separate_up_spin`.
- [PROOFS] 8 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `odds_eq_share_of_physical_volume`, `phase_witness_constant`, `wave_exists_iff_wholeTurn`, `observation_partner`, `sine_coeff`, `port_transfer`, `turn_closed`, `modal_persistence_goal`.

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint:** A7, A5, in full under "For the author"; none new. A11 and B3 are decided on file and not asked (above). **Total: 2.**
- [SPEC, read by program] it declares 2; it waits on A7 (= 04 A7 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 32)), A5 (= 04 A5 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 26)).
- [plan, by program] waits on: A7 (04 A7 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 32)) | A5 (04 A5 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 26)) (its SPEC's list (b), with the join's waits that name an index id).
- [join, 4 December; superseded by its SPEC's list (b)] the gate audit of the Quarks Lean (D) | A6, the particle hold (A); E reads the later words as acting on particles.

**(c) Lean proofs to write**

- [SPEC] **(c) Lean, in order** (cards; who writes each, CODEX_CLAUDE_DIVISION 1 and 4a): - c1 GENERAL-MOVE (the up's c1). In: the 19 frozen and 25 Lemma class-G statements (QS-14 `claims.json` hashes); the 31 declarations of the up (16) and the down (15) the strange calls (`register.json`, `cross_flavour_reuse`). Out: one statement each in general per-space files; the repeated up goals become calls of the up's theorems and the charm copies are kept once; every call of an up or down case file cites the general statement instead (the instance requirement); STR-XI re-pointed at `Patterns.Analysis.Flavour`. Pseudo and test: the up's c1, on `Quarks.Strange.*`. Freeze now: yes. Codex: yes (4a; no statement changes; Claude checks). - c2 RELABEL: the up's c2. Freeze now: yes. - c3 KERNEL: `leanchecker` on `Quarks.Strange.*`; QS-14 records it HELD (G13: Windows Application Control blocked `leanchecker.exe`; the guards ran without `--kernel`). - c4 PART-I CLOCKS: the up's c4; the strange adds no clock statement (its moving view rests on IP3, IMPORT, and carries no result). Claude. - c5 ANCHORS: the up's c5; one rerun serves both. - c6 WIDEN-XI. In: `phase_witness_constant`, `reflection_sign`, `reflection_reverses_witness`, `single_mode`; flavour P1–P3, P6 (UNTRACED). Out (the statement a derivation is to check; not on file): for every two occupied fixed-end modes n, m with ω_m = pω_n (p a positive integer), every amplitude and phase, Re(z_n^p z̄_m)/(\|z_n\|^p\|z_m\|) is constant on free evolution, and ξ ↦ L − ξ multiplies it by (−1)^{p(n+1)+(m+1)} at fixed modal energies; STR-XI is its instance (n, m, p) = (1, 2, 2). Test: the instance returns σ cos δ. T1 first; once frozen, pure mathematics: Codex. - c7 NEUTRAL TAG (K-MAP). In: `constant_mode`, `opposite_tag_unreachable`, `neutral_path`; AS-P11 (UNTRACED), CPLEAR-TAG (IMPORT). Out: the motion or the supported discrete map taking a neutral whole between its tags, its rate, its readout in the charged daughters. T1 first, from the Geometry of the space that holds the neutral sign; where the change is a Collapse, only what conservation and Granularity's options fix (registry 2.1). Test: CPLEAR's sign-by-time bins, both survival distributions, KTeV's material dependence (after PRIMARY-PACKET). To state. Claude (against the textbook's neutral-meson law). - c8 THE INSTANCE: the up's c7 for the strange (`Quarks.Strange.Export` as its substitution into `build_particle`; A11 decided on file). Waits on build-particle-overview c1. - c9 QS-18 (the up's c8). "the exact data will be provided with the output of lean proof Quarks.All.Table." - c10 THIRDS (the up's c9, widened): the strange's share from the joint closing, or fixed on its own observed wholes (the Ω⁻, the census's strange rows; contents IMPORT) as route A does for the nucleons. T1 first. Claude. - c11 FLAVOUR READING (C9-ATTACH; DECAY-C2 G5): which C9 hypothesis fails for flavour pieces on the Λ channels, or whether S is Ξ_F at all; with `collapse-decay`. T1 first. Claude. **Total: 11.**
- [join] Lean missing: gate audit; QS-18 (the shared constants and the six-by-seven table) never ran; physics proofs. [D, E]
- [files] Lean on file: read by program: 77 declarations named in its SPEC's gate tables are on file; plan\PROOFS.json ties 21 rows to it at statement level (frozen 2, proved 19)
- [files] proof gate: read by program: its SPEC's gate tables give GENERAL 22, INSTANCE 21, SPECIFIC 3 (names on file with a verdict; TR\docs\quark-strange\SPEC.md); plan\PROOFS.json at statement level: GENERAL 10, NOT YET THROUGH THE PROOF GATE 8, SPECIFIC 3
- [join, 4 December] proof gate: never checked against the gate [D]

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by the author's word.** d1 The Collapse's workings: the up's d1, his words of 1 December 2026. For the strange, III-15's analyser branch selection and the choice of "which flavour blend, baryon reading and outgoing supports occur in a hadron event" leave; the totals kept on every branch stay (`attached_branch`). d2 Worked examples: the up's d2 and the author's words of 3 December 2026 quoted there (QVET_2 QU-5, answered on file); the 22 instances and both verdicts (A11 decided) wait for his yes by name. **Total: 2.**
- [SPEC, read by program] list (d): d1, d2 (2 items; it declares 2).
- [holds, text match] "In any case, we need to answer this question before we build any more particles." (msg_683 (27 Nov); answered by Attributes v2.6.0; whether the hold is lifted is A6)

### `quark-charm` · The charm quark

*SPEC:* `docs/quark-charm/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 2 blockers (GAP-KEY:Q04:A7, GAP-KEY:Q04:A5).

*Proofs tied to it ([PROOFS]):* 18 at statement level (frozen 1, proved 15, reviewed 2); 0 more at file level only (none). Gate, statement level: GENERAL 9, NOT YET THROUGH THE PROOF GATE 8, SPECIFIC 1.

**(a) Solvable now**

- [SPEC] **(a) Solvable now** (inputs on file; B3 answered, msg_1427 and msg_1428; each card says the division's test). a1 the words (PORT 3). a2 CU-P11's whole-turn clause and C-LIFT as AXIOM: the up's a2, at `Wholes.Lemma.separated` and III-14. a3 G and s_Q: the up's a3. a4 the flavour reading as instances, no new proof: CH-KF and `detuned` restated as instances of `phase_witness_constant` (Ω = 1, z₁ = e^{−it}, z₂ = (s/2)e^{−iδ}e^{−2it}); `phase_under_reflection` replaced by `reflection_reverses_witness`, `interval_modes` by `reflection_sign`; inputs: the three Patterns theorems, flavour P1 to P3, P6 (UNTRACED); against textbook, not general relativity: Codex may draft (division 4a), Claude checks. a5 the anticharm reading by reading with its flavour column. a6 the block on established physics. a7 the Collapse's workings set aside, the totals kept on both branches (the up's a7); the decay balance by `CollapseFromObservation.TotalsKept.decay_totals_kept`, cited (its seven formalization premises UNTRACED). a8 the flavour labels, applied, not asked: "Flavour labels in weak decays. Flavour is observed to change in weak decays, so it is not among the conserved totals. No question." (`UNI\QUESTIONS_FOR_CHRIS_2026-12-01.md`, "Decided without a question"; its ground, the catalogue's labels, IMPORT). CH-KPI stays a constraint check; `classified_attachment_test`'s "Which, is not yet understood" narrows to: which flavour-space readings are modal totals the collapse keeps (ATTR-READ on flavour; DECAY-C2 G5), a task of `collapse-decay`. a9 outside data (the author, 1 December 2026, "11,13: yes" to fetching public outside data): the samples III-21 names (LHCb, Phys. Rev. Lett. 111, 251801; BESIII, Phys. Rev. Lett. 116, 052001; the PDG 2024 charmed rows' primary sources; Phys. Rev. D 66, 012002) into `evidence\III-charm\` with `sources.md`, each quantity reduced with quantum electrodynamics or general relativity marked (Appendix D row 1; msg_913); For Codex (sources and data). a10 the charm share's value at its label (T1): SA-8's route A on one charmed whole (contents IMPORT, charge OBSERVED via daughters), tested on the other charmed rows; a new secondary-axioms version beside v0.6 with its consistency table; Codex may draft, Claude checks. **Total: 10.**
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "in part". The surveys' views: E: can start: Lean certified unit by unit, appendices agreed; a builder can write each in the template now, stating the antiquark reading by reading; A: cannot: the particle hold (A6); D: waits on the gate audit.
- [PROOFS] 1 statements frozen, proof not yet written: `involution_goal`.
- [PROOFS] 7 GENERAL statements proved with no independent review named for them (review owed): `pure_wave_energy`, `reflection_sign`, `modal_persistence_closed`, `circle_readings`, `pure_mode_closed`, `standing_wave_closed`, `coherent_thirds`.
- [PROOFS] 7 GENERAL statements with no section on a physics-proofs page (physics proof owed): `pure_wave_energy`, `reflection_sign`, `modal_persistence_closed`, `circle_readings`, `pure_mode_closed`, `standing_wave_closed`, `coherent_thirds`.
- [PROOFS] 8 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `phase_witness_constant`, `circular_witness`, `decay_totals_kept`, `wave_exists_iff_wholeTurn`, `three_fundamental`, `circle_readings_closed`, `mode_energy_bound_closed`, `turn_closed`.

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint:** A7, A5, in full under "For the author"; none new. A11 and B3 are decided on file and not asked (above). **Total: 2.**
- [SPEC, read by program] it declares 2; it waits on A7 (= 04 A7 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 32)), A5 (= 04 A5 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 26)).
- [plan, by program] waits on: A7 (04 A7 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 32)) | A5 (04 A5 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 26)) (its SPEC's list (b), with the join's waits that name an index id).
- [join, 4 December; superseded by its SPEC's list (b)] the gate audit of the Quarks Lean (D) | A6, the particle hold (A); E reads the later words as acting on particles.

**(c) Lean proofs to write**

- [SPEC] **(c) Lean, in order** (cards): - c1 GENERAL-MOVE (the up's c1, its pseudo code and test). In: classes G and G′ as frozen (`claims.json` hashes) and the charm's general lemmas. Out: the same propositions in general per-space files (F560 already in `Patterns`); the charm's copies of class G become calls of the up's theorems; class G′ cites the general statements; `Quarks.Charm.*` re-pointed from the case files it imports today (`Quarks.Up.{Electric, Export, Constants}`, `Quarks.Down.{Electric, Anti, Wholes}`, `Quarks.Strange.Wholes`) to general files. Freeze now: yes. Mathematics moved: Codex. - c2 RELABEL: the up's c2 on the charm docstrings. Freeze now: yes. - c3 KERNEL: `leanchecker` on the eleven `Quarks.Charm` modules (QS-15: G13 not run; G4, the root's import order, operational). - c4 PART-I CLOCKS: the up's c4; for the charm also III-10's release −C²∂_ℓ ln f_clk (carrying hypothesis; the second paper's premises 2, 3, 5), which cites Document 6, 3.5 (ii) and (iv) for the fall, as the up's 3.6, and the reconstructed whole energy d_h of III-charm section 5 (premise 2, IMPORT), its covariance "at first order" replaced by the exact propagation (an approximation never passes G3). No charm Lean carries them. To state, derivation first. General relativity: Claude. - c5 ANCHORS: the up's c5; the charm follows through `Quarks.Up.Constants`. - c6 WIDEN: (i) `sharp_floor`, `daughter_minimum` from five modes (AS-P11's five columns) to every finite set of modes; (ii) `continuum` to the general counterexample (PROOF_GATE 5a): for every whole charge and every whole electric energy above its floor, a continuum of mode splits with those readings. To state, T1 first. Codex may draft. - c7 THE INSTANCE: the up's c7 for the charm (`Quarks.Charm.Export` as its substitution into `build_particle`; A11 decided on file). Waits on build-particle-overview c1. - c8 QS-18 (the up's c8): "the exact data will be provided with the output of lean proof Quarks.All.Table." - c9 THIRDS (the up's c9), with a10 for the charm's row. To state. **Total: 9.**
- [join] Lean missing: gate audit; QS-18 (the shared constants and the six-by-seven table) never ran; physics proofs. [D, E]
- [files] Lean on file: read by program: 4 declarations named in its SPEC's gate tables are on file; plan\PROOFS.json ties 18 rows to it at statement level (frozen 1, proved 15, reviewed 2)
- [files] proof gate: read by program: its SPEC's gate tables give GENERAL 1, INSTANCE 2, SPECIFIC 1 (names on file with a verdict; TR\docs\quark-charm\SPEC.md); plan\PROOFS.json at statement level: GENERAL 9, NOT YET THROUGH THE PROOF GATE 8, SPECIFIC 1
- [join, 4 December] proof gate: never checked against the gate [D]

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by the author's word.** d1 The Collapse's workings: the up's d1, with his words of 1 December; for the charm, the CE analyser's branch selection by the oscillator phase (III-15; Appendix C's "+ on [0, 3/4)"), the map that creates the K and π supports and changes both flavours (III-13's stop), how a pair's content passes into light (III-19, III-31): registry 2.1; the totals kept stay. d2 Worked examples (the up's d2): the 3 instances and both verdicts (A11 decided) wait for his yes by name. **Total: 2.**
- [SPEC, read by program] list (d): d1, d2 (2 items; it declares 2).
- [holds, text match] "In any case, we need to answer this question before we build any more particles." (msg_683 (27 Nov); answered by Attributes v2.6.0; whether the hold is lifted is A6)

### `quark-bottom` · The bottom quark

*SPEC:* `docs/quark-bottom/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 3 blockers (OBJ:GRANULARITY:GRN-46, GAP-KEY:Q04:A7, GAP-KEY:Q04:A5).

*Proofs tied to it ([PROOFS]):* 20 at statement level (frozen 2, proved 18); 0 more at file level only (none). Gate, statement level: NOT YET THROUGH THE PROOF GATE 12, GENERAL 7, INSTANCE 1.

**(a) Solvable now**

- [SPEC] **(a) Solvable now** (inputs on file; B3 answered, msg_1427 and msg_1428): a1 the words (PORT 3); a2 CU-P11's whole-turn clause and C-LIFT labelled AXIOM: the up's a2; a3 G and s_Q as the library holds them: the up's a3 (PORT 5, 6); a4 the share as above; a5 the antibottom reading by reading; a6 the block on established physics; a7 the Collapse's workings set aside, the totals kept on both branches carried: the up's a7, and the decay lines (B⁻ → D⁰K⁻, B⁺ → D̄⁰K⁺, Λb⁰ → J/ψ pK⁻, their conjugates) move to `collapse-decay`; a8 the two holders of the family (`Quarks.Bottom.Electric.encode`; `Pilot.Instance.BottomFamily` with `Patterns.Finite.Targets.bottom_share_family_goal`): both cited, reported to the library; a9 the ρ search (T-GAP, then T1): an observation on whole systems whose value depends on ρ, starting from what is on file: the tagged energies 1 + 4ρ, 6ρ, 7ρ (s_e ω₁) and III-09's own limit ("Whole calorimetry would need the state and ownership information to resolve these preparations"; the factor cosh(2a) at fixed Jₙ). **Total: 9.**
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "in part". The surveys' views: E: can start: Lean certified unit by unit, appendices agreed; a builder can write each in the template now, stating the antiquark reading by reading; A: cannot: the particle hold (A6); D: waits on the gate audit.
- [PROOFS] 2 statements frozen, proof not yet written: `bottom_share_family_goal`, `modal_persistence_goal`.
- [PROOFS] 7 GENERAL statements proved with no independent review named for them (review owed): `pure_wave_energy`, `modal_persistence_closed`, `circle_readings`, `pure_mode_closed`, `standing_wave_closed`, `coherent_thirds`, `whole_wave_no_separate_up_spin`.
- [PROOFS] 7 GENERAL statements with no section on a physics-proofs page (physics proof owed): `pure_wave_energy`, `modal_persistence_closed`, `circle_readings`, `pure_mode_closed`, `standing_wave_closed`, `coherent_thirds`, `whole_wave_no_separate_up_spin`.
- [PROOFS] 12 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `odds_eq_share_of_physical_volume`, `five_column_sums_freedoms`, `Pilot.Closed.bottom_share_family_goal_closed`, `Pilot.ForAll.bottom_fifth_depends_on_share`, `Pilot.ForAll.bottom_totals_every_share`, `wave_exists_iff_wholeTurn`, `three_fundamental`, `without_vibration`, `fractional_product_excluded_closed`, `probe_inverse_closed`, `turn_closed`, `modal_persistence_goal`.

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint:** A7, A5, in full under "For the author"; the same two as the up's; none new. A11 and B3 are decided on file and not asked (above). **Total: 2.**
- [SPEC, read by program] it declares 2; it waits on A7 (= 04 A7 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 32)), A5 (= 04 A5 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 26)).
- [plan, by program] waits on: A7 (04 A7 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 32)) | A5 (04 A5 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 26)) (its SPEC's list (b), with the join's waits that name an index id).
- [join, 4 December; superseded by its SPEC's list (b)] the gate audit of the Quarks Lean (D) | A6, the particle hold (A); E reads the later words as acting on particles.

**(c) Lean proofs to write**

- [SPEC] **(c) Lean, in order** (cards): - c1 GENERAL-MOVE (the up's c1, applied here). In: the 15 class-G targets and the 15 general theorems, as frozen. Out: the bottom's files call the general statements: the six second proofs call the general files the up's c1 makes, the eight calls of the up's and the down's case files cite the general statements instead, and `reflected_index`, `reflected_band` the down's; `both_columns`, `column_twice`, `signed_pair`, `reading_S4`, `extra_projection` call the down's θ-general statements at θ = 0; `quarter_velocity`, `work_inverse`, `work_axis` call the up's `probe_inverse_closed` (`reading_real_clock`, `reading_joint_clock`, `reading_hermitian` already call the down's); c1 checks whether each of the up's other 3.5 statements covers the fifth-mode share. Test: the bottom's files import only general files, Mathlib and their targets; every hash unchanged; build, axioms, kernel replay. Freeze now: yes. - c2 RELABEL: the whole-turn clause and C-LIFT to AXIOM in `Wholes.Lemma.separated`'s docstring and a new `claims.json` edition; e = κ_Q s_* stays UNTRACED. Freeze now: yes. - c3 KERNEL: `leanchecker` on `Quarks.Bottom` again after c1, c2 (passed on 1 December). - c4 PART-I CLOCKS: the up's c4; III-10's IP3 and RP premises 2, 3, 5 are the same items. No card of its own. - c5 ANCHORS: the up's c5; the bottom calls the up's constants and reruns after it. - c6 WIDEN-CODING. In: AS-E03 (Particle-and-Antiparticle, E3; AS-P11 UNTRACED); the roster identity (IMPORT classifications); nearest on file `Patterns.Finite.Ranks.five_column_sums_freedoms` (5 × 5 over ℚ, 20 freedoms; itself SPECIFIC by the number test). Out: for every N classified columns coded onto N modes, every set of wholes, and every real N × N coding matrix whose column sums are 1/2: the modal sum equals Q on every whole with 2Q = Σr; the codings with those column sums form an affine family of dimension N(N − 1); a coding is invertible exactly when its determinant is nonzero; the fifth share is the fifth row applied to r. Pseudo: search `Patterns`, `Pilot`, `ParticlePatterns` (call if found); else the column-sum map and rank–nullity (as T380 does), `Matrix.det`. Test: (1) is the instance with determinant ρ²/8; `sum_encode`, `inverse`, `family`, `roster` and the Pilot closure follow by substitution; one holder kept. To state; a derivation (T1) first. - c7 QS-18, `Quarks.All.Constants`, `Quarks.All.Table`: the up's c8; ρ enters as the bottom's constant with its form and no anchor. "the exact data will be provided with the output of lean proof Quarks.All.Table." - c8 THE INSTANCE: the up's c7 for the bottom (`Quarks.Bottom.Export` as its substitution into `build_particle`, every ρ; A11 decided on file). Waits on build-particle-overview c1. The up's c9 (the joint closing, m from the Geometry) is the general card for 3.4; the bottom adds none. **Total: 8.**
- [join] Lean missing: gate audit; QS-18 (the shared constants and the six-by-seven table) never ran; physics proofs. [D, E]
- [files] Lean on file: read by program: 95 declarations named in its SPEC's gate tables are on file; plan\PROOFS.json ties 20 rows to it at statement level (frozen 2, proved 18)
- [files] proof gate: read by program: its SPEC's gate tables give GENERAL 21, INSTANCE 6, SPECIFIC 1 (names on file with a verdict; TR\docs\quark-bottom\SPEC.md); plan\PROOFS.json at statement level: GENERAL 7, INSTANCE 1, NOT YET THROUGH THE PROOF GATE 12
- [join, 4 December] proof gate: never checked against the gate [D]

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by the author's word.** d1 The Collapse's workings: the up's d1, with the author's words of 1 December 2026 quoted there; here III-15's branch selection and threshold, and the outcome choice of the decay lines ("stops at registry entry 2.1 (just is); how the collapse works is out of scope", QS-16). d2 Worked examples: the up's d2 and the author's words of 3 December 2026 quoted there. The 5 class-I statements, both verdicts (A11 decided) and the numbers of III-09 to III-11 wait for his yes by name. **Total: 2.**
- [SPEC, read by program] list (d): d1, d2 (2 items; it declares 2).
- [holds, text match] "In any case, we need to answer this question before we build any more particles." (msg_683 (27 Nov); answered by Attributes v2.6.0; whether the hold is lifted is A6)

### `quark-top` · The top quark

*SPEC:* `docs/quark-top/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 3 blockers (OBJ:GEOMETRY:M3-e, GAP-KEY:Q04:A7, GAP-KEY:Q04:A5).

*Proofs tied to it ([PROOFS]):* 12 at statement level (proved 12); 0 more at file level only (none). Gate, statement level: NOT YET THROUGH THE PROOF GATE 7, GENERAL 5.

**(a) Solvable now**

- [SPEC] **(a) Solvable now** (inputs on file; B3 answered, msg_1427 and msg_1428): a1 the words (PORT 3); a2 CU-P11's whole-turn clause and C-LIFT as AXIOM (up a2); a3 G and s_Q as the library holds them (up a3; s_Q answered on file, QVET_2 LIB-sQ); a4 the top's +2/3 as above, its holders cited; a5 the anti-top reading by reading, with its two colour operations; a6 the block on established physics; a7 the Collapse's workings set aside; the top's decay (III-20, III-32, T-ENDS's chain, the parent's survival) handed to `collapse-decay`; its odds read against `odds_eq_share_of_physical_volume` (the shares of `CollapseFromObservation.Chances.chance_eq_share`, UNTRACED premises); a8 the top's observations at every printed digit with labels (For Codex: sources); a9 the observed wholes stated as the manifest holds them (the author's msg_112 applied). **Total: 9.**
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "in part". The surveys' views: E: can start: Lean certified unit by unit, appendices agreed; a builder can write each in the template now, stating the antiquark reading by reading; A: cannot: the particle hold (A6); D: waits on the gate audit.
- [PROOFS] 5 GENERAL statements proved with no independent review named for them (review owed): `pure_wave_energy`, `modal_persistence_closed`, `circle_readings`, `pure_mode_closed`, `standing_wave_closed`.
- [PROOFS] 5 GENERAL statements with no section on a physics-proofs page (physics proof owed): `pure_wave_energy`, `modal_persistence_closed`, `circle_readings`, `pure_mode_closed`, `standing_wave_closed`.
- [PROOFS] 7 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `odds_eq_share_of_physical_volume`, `chance_eq_share`, `wave_exists_iff_wholeTurn`, `band_reflect`, `reflectBand_reflectBand`, `sine_coeff`, `turn_closed`.

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint:** A7, A5, in full under "For the author"; none new. A11 and B3 are decided on file and not asked (above). **Total: 2.**
- [SPEC, read by program] it declares 2; it waits on A7 (= 04 A7 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 32)), A5 (= 04 A5 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 26)).
- [plan, by program] waits on: A7 (04 A7 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 32)) | A5 (04 A5 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 26)) (its SPEC's list (b), with the join's waits that name an index id).
- [join, 4 December; superseded by its SPEC's list (b)] the gate audit of the Quarks Lean (D) | A6, the particle hold (A); E reads the later words as acting on particles.

**(c) Lean proofs to write**

- [SPEC] **(c) Lean, in order** (cards): - c1 GENERAL-MOVE (the top's part of quark-up c1). In: the 24 claims and 25 theorems as frozen (QS-17 `claims.json` hashes). Out: the 9 re-proofs replaced by calls of the up's closures; the 8 calls of the up's and the down's case files cite the general statements instead; the 4 shared Anti and share-reading statements, `share_real`, `share_joint` and `column_twice` proved once for the five flavours; `marks`, `continued_overlap` and the 8 detector and kinematic lemmas moved to files of mathematics. Pseudo: search `Patterns`, `Pilot`, `CollapseFromObservation`, `ParticlePatterns` and the five flavour files (call if found); else move unchanged; re-point the top closures. Test: top files import only general files, Mathlib and their targets; every hash unchanged; build, axioms, kernel replay. Freeze now: yes. - c2 RELABEL (quark-up c2): the top's docstrings, III-33's "conditional on CU-P11". Freeze now: yes. - c3 KERNEL: `Quarks.Top` replayed, 0 rejected (1 December, 11:30); still to replay what it imports: `Quarks.Up.Constants`, `Quarks.Up.Electric` (quark-up c3) and `Quarks.Down.Anti` (no replay log under `quarks\reports\`). - c4 ANCHORS (quark-up c5): rerun the top's four Constants calls on the new edition; "species_number_fixed": false stays until a conversion is derived. - c5 WIDEN: (i) T-ZERO and `real_coefficient` over the census's `topness_T` column for every classified whole; (ii) `signed_inverse` for every finite response matrix with nonzero determinant, the general form of III-27's equation for the number of events N_{dεB}. To state. - c6 T-ENDS RESTATED: RP premise 2 (E² = D² + p²c²) and the momentum balance sit inside `restFrameEnergy` and `leptonEnergy`; state each as a named hypothesis with its label (IMPORT; OP-G2; momentum per MOMENTUM-1, not yet general). Touches general relativity: Claude. To state. - c7 THE INSTANCE: quark-up c7 for the top (`Quarks.Top.Export` as its substitution into `build_particle`; A11 decided on file). Waits on build-particle-overview c1. - c8 QS-18 (quark-up c8): the top's row. "the exact data will be provided with the output of lean proof Quarks.All.Table." - c9 THIRDS (quark-up c9): no observed whole gives the top a route; a derivation (T1) first. To state. **Total: 9.**
- [join] Lean missing: gate audit; QS-18 (the shared constants and the six-by-seven table) never ran; physics proofs. [D, E]
- [files] Lean on file: read by program: 7 declarations named in its SPEC's gate tables are on file; plan\PROOFS.json ties 12 rows to it at statement level (proved 12)
- [files] proof gate: read by program: its SPEC's gate tables give INSTANCE 2 (names on file with a verdict; TR\docs\quark-top\SPEC.md); plan\PROOFS.json at statement level: GENERAL 5, NOT YET THROUGH THE PROOF GATE 7
- [join, 4 December] proof gate: never checked against the gate [D]

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by the author's word.** d1 The Collapse's workings: the up's d1, with the author's words of 1 December 2026 quoted there. So the CE branch selection by the oscillator phase (III-15; III-01's `spinBranch`; Appendix C's "phase fraction \(1/2\) gives \(+\), \(7/8\) gives \(-\)") and "how the collapse picks the outcome and assembles the daughters" (`gaps.json`) leave. d2 Worked examples: the up's d2 and the author's words of 3 December 2026 quoted there. The top's: T-SP, T-MARK, the 4 instance lemmas, both verdicts (A11 decided), and the appendix's numbers (III-27's D = 10, d_b = 2, D_W = 4; III-28's stroke and pulse; III-01's prototype; III-31's Poisson example; E15's three modes). **Total: 2.**
- [SPEC, read by program] list (d): d1, d2 (2 items; it declares 2).
- [holds, text match] "In any case, we need to answer this question before we build any more particles." (msg_683 (27 Nov); answered by Attributes v2.6.0; whether the hold is lifted is A6)

## Part VII · Particle reconstruction: the Standard Model

### `pattern-overview` · The pattern we observed in each space

*SPEC:* `docs/pattern-overview/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 3 blockers (OBJ:GEOMETRY:GEO-X-11, OBJ:GEOMETRY:X-g, OBJ:GRANULARITY:K-C.1).

*Proofs tied to it ([PROOFS]):* 55 at statement level (to state 1, frozen 2, proved 45, reviewed 7); 248 more at file level only (frozen 15, proved 196, reviewed 37). Gate, statement level: NOT YET THROUGH THE PROOF GATE 27, SPECIFIC 13, INSTANCE 9, GENERAL 6.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (7):** a1 docstrings: the 25 census-wide theorems as "Read-back of census edition k (an observation, not a claim of the theory)"; `common_history_subset` and `whole_in_product` as "Instance of `product_image` (n = 7)"; the two ln 10 theorems replaced by their general statements in every citation (msg_1198 (a) to (c)) (the Lean writer; Codex may draft). a2 the joint table and the bases at census edition 5 (OC-1), by program from the census files (Codex). a3 the cross-space associations and the classes of identical readings re-read on the 1,196 census rows, as checks of observations (Codex). a4 hand `lib-anchors` the register's update: one unit s = ħ for every space (AN-1; so s_Q and s_S are one constant); C the author's anchor, exact by the SI metre (AN-2; Document 6's reference §3.1), printed with no value; G as CODATA 2022 prints it (THEORY_COMMON §2a), the Cavendish reading as history (the series' one form, below); the identification row s_Q = s_S that the claims page left BLOCKED (C.T693.ident); then `Pilot.P.Constants` regenerated on the library's register: "the exact data will be provided with the output of lean proof `Pilot.Split.P5.constants`." a5 the word check of the carried prose (L1 to L12). a6 physics derivations for 3.2, 3.4 with c1, 3.5, 3.8, 3.9. a7 Figures A to D; the toy box, opening with the proof gate's sentence ("This is a toy calculation to help explain the general counterexample above. It is not load bearing and is not required for the proof."); the established-physics block.
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "in part". The surveys' views: A: can start (the patterns pages exist with Lean); E: can start: a rebuild in the template; D: the gate audit.
- [PROOFS] 2 statements frozen, proof not yet written: `spin_axis_witness_goal`, `ProductReturn_goal`.
- [PROOFS] 5 GENERAL statements proved with no independent review named for them (review owed): `no_uniform_exposure`, `zero_mixed_derivative`, `higgs_preparation_combination`, `fixed_total_reading`, `local_on_complete`.
- [PROOFS] 6 GENERAL statements with no section on a physics-proofs page (physics proof owed): `empty_signal`, `no_uniform_exposure`, `zero_mixed_derivative`, `higgs_preparation_combination`, `fixed_total_reading`, `local_on_complete`.
- [PROOFS] 26 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `poisson_x90`, `spin_axis_witness_goal`, `factors_on_fibres`, `gc_orientation_ratios`, `product_image`, `capacity_and_sampling`, `capacity_condition`, `capacity_eighth`, `ce_branch_balances`, `independent_draw_share`, `multiplier_family_preserves`, `q_ratio_rank`, and 14 more (PROOFS.json, filter by id).

**(b) Not solvable without a hint**

- [SPEC] - **(b) Not solvable without a hint: none.** A5 (`pattern-spin`) and A7 (`lib-anchors`, the unit of length) stay open with their documents; no statement here needs either. What is not yet understood is a task for the mathematics or waits on observation: - **n1** which waves make their own trips across the spaces, D-SPACE or D-JOINT (EP-12; `attr-standing-waves` 3.7). The author (30 November 2026): "The science can tell us, but we need a standing wave in all internal dimensions, and it can't interfere with itself in the past and future." Catalog: nearest GAP:not_yet_understood:e94aae18 (`attr-standing-waves` 3.7), `CollapseFromObservation.Domain.Targets.ProductReturn_goal`. - **n2** the converse of 3.4: one history whose seven readings are a given list (the page's D2, "One whole, one event"); the predicate `Whole` is `geometry-where-when-what` 3.4's; the restriction of one history to each space (GEO-X-11), the joint restriction a named whole realizes (GEO X-g, NOT FIXED) and this converse are **held by `particle-standing-waves`** 3.1, 3.3 (SERIES-ALIGN-6, queue PS1), cited here. Catalog: nearest `Pilot.ForAll.P3.whole_in_product`, `common_history_subset` (no carrier of the converse). - **n3** a production map and a positive lower bound on a family's detectable rates (D4): Part VIII; the odds of a collapse are settled (THEORY_COMMON §2a, ODDS-1). Catalog: nearest `Pilot.Leaf.P4.R_lower_bound`, `exposure_excludes`. - **n4** the relationships that would read the four unrouted spaces (R-colour, R-flavour, R-gravity, R-receiver): each pattern document's. - **n5** whether a derivation within scope fixes the constants the anchors leave (msg_811; the definition: Document 6's reference §1). Catalog: nearest MSG:809, MSG:811. Searched (`git grep -i --no-index`, both archives): "numerically defined|fully numerically" (msg_43, msg_793, msg_811, msg_1052 to msg_1054, msg_1208, msg_1236); "k or f\(k\)" (msg_811); "one history|common history|seven readings|seven together" (msg_861, msg_1276, msg_1326: none on the joint image); "fixture|independent draws|joint image|product of images", "exposure|lower bound on the rate" (none); "what small is|registered vibration" (msg_864, msg_872, msg_1089, msg_1385: "Honestly, I'm not sure", A7 not answered).
- [SPEC, read by program] it declares 0; it waits on no question.
- [join, 4 December; superseded by its SPEC's list (b)] the gate audit of the census Lean (D).

**(c) Lean proofs to write**

- [SPEC] - **(c) Lean to write (1):** c1, frozen now, Codex.
- [PROOFS] to state: `c1` (card c1 of `docs/pattern-overview/SPEC.md`).
- [join] Lean missing: gate audit; publication; physics proofs. [D]
- [files] Lean on file: read by program: 89 declarations named in its SPEC's gate tables are on file; plan\PROOFS.json ties 55 rows to it at statement level (frozen 2, proved 45, reviewed 7, to state 1); 248 more at file level only
- [files] proof gate: read by program: its SPEC's gate tables give GENERAL 10, INSTANCE 6, SPECIFIC 14 (names on file with a verdict; TR\docs\pattern-overview\SPEC.md); plan\PROOFS.json at statement level: GENERAL 6, INSTANCE 9, NOT YET THROUGH THE PROOF GATE 27, SPECIFIC 13
- [join, 4 December] proof gate: never checked [D]

**(d) Set aside by his word**

- [SPEC] - **(d) Set aside by the author (3):** d1 the Collapse's workings: the event map, I03-SPACE, necessity at (T) and (S), the CE branch arithmetic and its independent-draw share 3/8; the author (1 December 2026): "We might want to put a note saying "How collapse works is out of scope of this document"." (registry 2.1). The totals kept (A3 item 5) and the odds stay in scope. d2 toy calculations and worked examples (the zero-event Poisson X_90; the Ξ_cc⁺ and P_c partner thresholds move to `bsm-new-particles`): the author (3 December 2026): "My expectation is we will ONLY include specific toy calculations of worked examples once the thoery is completed." The c1 box is the one toy kept, on his words of the same day for a general counterexample. d3 the page's D3 demands of individual preparation (46 tied pairs, 205 components): "yes to all 6 questions above." (1 December 2026), item 3 of which, as the archive records it, was "drop the "independent identification" demands, census rows as constraints".
- [SPEC, read by program] list (d): d1, d2, d3 (3 items; it declares 3).

### `pattern-charge` · The pattern in the electric charge space (K_Q)

*SPEC:* `docs/pattern-charge/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* Codex draft checked. Build status (`plan/BUILD_ORDER.json`): BLOCKED: through space-charge.

*Proofs tied to it ([PROOFS]):* 28 at statement level (proved 5, reviewed 23); 45 more at file level only (proved 32, reviewed 13). Gate, statement level: SPECIFIC 13, NOT YET THROUGH THE PROOF GATE 8, INSTANCE 5, GENERAL 2.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (7):** a1 regenerate the census Lean's docstrings as "Instance of …" naming 3.2 to 3.5 (`gen_reconcile.py`, `gen_pairs.py`; the Lean writer; no proof changes); a2 bring labels to the edition (next section); a3 state the population: census edition 5, Lean edition 3, the page's 109 and 1,170 lists kept with the published page; a4 the reviews of the E1 proofs used ("PROVED, review pending": `turnImage`, `sectorsLeft`, `observedInImage`, `fracIds`, `pairIds`, `extra52` to `extra414`, `anchorTestDisjoint`); a5 the word check of the carried prose (L1 to L9); a6 three physics derivations (3.3, 3.5, 3.8; those of 3.2 and 3.4 are `space-charge`'s 2.8 and 2.10); a7 Figures C to F and the established-physics block.
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "in part". The surveys' views: A: can start: the rebuild is mechanical once the space intros settle; E: can start: published pages plus census Lean; D: waits on the gate audit.
- [PROOFS] 2 GENERAL statements with no section on a physics-proofs page (physics proof owed): `empty_signal`, `pion_relations`.
- [PROOFS] 8 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `lee_expectation`, `q_scaling_family`, `q_ratio_rank`, `five_mode_counts`, `shear_roster`, `observedInImage_proof`, `sectorsLeft_proof`, `turnImage_proof`.

**(b) Not solvable without a hint**

- [SPEC] - **(b) Not solvable without a hint: none.** What is not yet understood is a task for the mathematics or waits on observation: **n1** which waves make their own trips (D-SPACE or D-JOINT, EP-12): the author (30 November 2026): "The science can tell us"; a separated fractional whole would select D-JOINT; none found (OC-6: none between 0.15 e and 0.85 e among 1.7 × 10⁷ drops). **n2** which wave a tagged antiparticle prepares (AS-P11, G4): the author (30 November 2026): "We don't get to make this decision. It's what the math and observations tell us."; charge observed on both signs: 3 pairs. **n3** why listed wholes stop at ±2: on file only on the composition H-ADD (S3; `quark-attributes`; UNTRACED and IMPORT); no general statement for a whole of any number of parts; nuclei reach +3. **n4** the rate at which a whole of a given step is made: none from charge alone; the odds of a collapse are settled (THEORY_COMMON §2a, ODDS-1), and writing them for a production event is Part VIII's task. **n5** a part's charge inside a tagged whole: ⟨J[g_k]⟩ = −J_k/2 (`space-charge`'s); no registered internal probe on file.
- [SPEC, read by program] it declares 0; it waits on no question.
- [join, 4 December; superseded by its SPEC's list (b)] the gate audit of the ParticlePatterns and Patterns Lean (D) | the space intros (A3, A4) for the shared updates (A).

**(c) Lean proofs to write**

- [SPEC] - **(c) Lean to write: none.**
- [join] Lean missing: gate audit; publication of ParticlePatterns; physics proofs. [D]
- [files] Lean on file: read by program: 49 declarations named in its SPEC's gate tables are on file; modules or files named and on file: PairsEd3; plan\PROOFS.json ties 28 rows to it at statement level (proved 5, reviewed 23); 45 more at file level only
- [files] proof gate: read by program: its SPEC's gate tables give GENERAL 11, INSTANCE 5, SPECIFIC 11 (names on file with a verdict; TR\docs\pattern-charge\SPEC.md); plan\PROOFS.json at statement level: GENERAL 2, INSTANCE 5, NOT YET THROUGH THE PROOF GATE 8, SPECIFIC 13
- [join, 4 December] proof gate: never checked against the gate [D]

**(d) Set aside by his word**

- [SPEC] - **(d) Set aside by the author (3):** d1 gap 31, the table's fourth column: "set it aside." (2 December 2026). d2 the page's Appendix D row on individual placement: "yes to all 6 questions above." (1 December 2026), item 3 of which, as the archive records it, was "drop the "independent identification" demands, census rows as constraints". d3 the inner workings of a charge-changing event: the author (1 December 2026): "We might want to put a note saying "How collapse works is out of scope of this document"." The totals kept in every collapse (A3 item 5) and the odds (n4) stay in scope.
- [SPEC, read by program] list (d): d1, d2, d3 (3 items; it declares 3).

### `pattern-spin` · The pattern in the spin space (K_S)

*SPEC:* `docs/pattern-spin/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 4 blockers (OBJ:GEOMETRY:S-a, OBJ:GRANULARITY:GRN-46, OBJ:GRANULARITY:GRN-5, GAP-KEY:Q04:A5).

*Proofs tied to it ([PROOFS]):* 56 at statement level (to state 2, frozen 5, proved 46, reviewed 3); 69 more at file level only (frozen 11, proved 49, reviewed 9). Gate, statement level: NOT YET THROUGH THE PROOF GATE 17, SPECIFIC 15, INSTANCE 14, GENERAL 10.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (8):** a1 regenerate the spin and sector certificates' docstrings as "Instance of `Certifies` (3.5), given meaning by 3.2 and 3.3 through `admitted_every_value`" and "Instance of the BN-E03 comparison (3.7)" (`gen_reconcile.py`; the Lean writer; no proof changes; Codex may do it); a2 the labels to edition 5 and to the library (C-LIFT AXIOM; s_* = ħ AN-1; the next section); a3 route the photon row's J (CEN-0001; Beth 1936, "OBSERVED through a QED model") as the page does, an external reading (index row 30; WM MS-P3, IMPORT), NO-READING on K_S with its relationship, as for the part rows (the generator; R2); a4 the checks named "not yet checked" or "not yet re-audited" that 3.5 and 3.9 use (`roster_name_spin_goal_closed`, `row_join_goal_closed`, `S_OWNER_eq8`); a5 the word check of the carried prose (L1 to L13); a6 physics derivations for 3.2, 3.3, 3.5, 3.7, 3.8 and c1, c2 (3.4's is `space-spin`'s); a7 Figures A to D and the established-physics block; a8 the Δ⁺⁺ direction measure (R2) and the analyser shares (OPL-0180 to OPL-0182) read against the settled odds, `odds_eq_share_of_physical_volume`, `curved_odds_strictMono` (THEORY_COMMON §2a; a T1 task, not a question).
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "in part". The surveys' views: A: can start: the rebuild is mechanical once the space intros settle; E: can start: published pages plus census Lean; D: waits on the gate audit.
- [PROOFS] 5 statements frozen, proof not yet written: `spin_axis_witness_goal`, `projective_phase_lift_goal`, `roster_name_spin_goal`, `row_join_goal`, `spin_metric_family_goal`.
- [PROOFS] 8 GENERAL statements proved with no independent review named for them (review owed): `bloch_identity`, `doublet_allocations`, `spin_character_parity`, `spin_degree_lattice`, `whole_difference_split`, `full_turn`, `degree_one_no_square`, `whole_wave_no_separate_up_spin`.
- [PROOFS] 8 GENERAL statements with no section on a physics-proofs page (physics proof owed): `bloch_identity`, `doublet_allocations`, `spin_character_parity`, `spin_degree_lattice`, `whole_difference_split`, `full_turn`, `degree_one_no_square`, `whole_wave_no_separate_up_spin`.
- [PROOFS] 15 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `curved_odds_strictMono`, `odds_eq_share_of_physical_volume`, `doublet_fringe`, `spin_witness_values`, `spin_axis_witness_goal`, `spin_bidegree_count`, `spin_owner_differences`, `spin_weight_count`, `s_ranks`, `spin_axis_witness_goal_closed`, `Pilot.Closed.roster_name_spin_goal_closed`, `scalar_branch`, and 3 more (PROOFS.json, filter by id).

**(b) Not solvable without a hint**

- [SPEC] - **(b) Not solvable without a hint: A5, already asked; none new (1).** What is not yet understood is a task for the mathematics or waits on observation: **n1** why a whole's winding follows its baryon number (DEF S-1 SP4: "NOT YET SHOWN"); no census column reads k. Catalog: searched "which winding a whole occupies, k congruent to the baryon number mod 2, trip domain"; nearest: MSG:865, the ANTI-P and ANTI-P2 READMEs (S5, line 695). **n2** the physical packets of whole-number spin and which even winding each occupies (SP1b); C-DOMAIN for that family (the page's D2). **n3** the Δ⁺⁺ magnitude: R1 the formation map (S5: coherent addition of the scalar pion and the proton doublet gives degrees 0 and 1 only), R2 the direction response (a8), R3 the tagged contribution and phases. **n4** the allocation of a whole's rest energy among its stores (D3): `pattern-inertia` n3, with the author's words of 3 December 2026 quoted there. **n5** the two-share/three-share parity (288 whole, 282 half-odd; R-BN) and the arithmetic of the sixths (card c6): `quark-attributes`'; the question A5 itself has its one home here (list (b) and "For the author"; `quark-up` and `quark-attributes` cite it). **n6** the spin part of angular momentum at a collapse (DT-17, `momentum`), on which the page's branch test rests.
- [SPEC, read by program] it declares 1; it waits on A5 (= 04 A5 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 26)).
- [02a] Question 19 [HINT] (Part VII, 35 and Part III, 10) The spin sixths. (E5) Blocks: `pattern-spin`, `quark-attributes`, `space-spin`, the six `quark-*`. [= 04 A5 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 26), by the crosswalk of plan/02_MAP.md]
- [plan, by program] waits on: A5 (04 A5 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 26)) (its SPEC's list (b), with the join's waits that name an index id).
- [join, 4 December; superseded by its SPEC's list (b)] the gate audit of the ParticlePatterns and Patterns Lean (D) | the space intros (A3, A4) for the shared updates (A).

**(c) Lean proofs to write**

- [SPEC] - **(c) Lean to write (2):** c1, c2, cards above; neither frozen before its T1.
- [PROOFS] to state: `pair_share_even` (card c1 of `docs/pattern-spin/SPEC.md`).
- [PROOFS] to state: `whole_difference_fixes_only_sum` (card c2 of `docs/pattern-spin/SPEC.md`).
- [join] Lean missing: gate audit; publication of ParticlePatterns; physics proofs. [D]
- [files] Lean on file: read by program: 49 declarations named in its SPEC's gate tables are on file; plan\PROOFS.json ties 56 rows to it at statement level (frozen 5, proved 46, reviewed 3, to state 2); 69 more at file level only
- [files] proof gate: read by program: its SPEC's gate tables give GENERAL 10, INSTANCE 15, SPECIFIC 13 (names on file with a verdict; TR\docs\pattern-spin\SPEC.md); plan\PROOFS.json at statement level: GENERAL 10, INSTANCE 14, NOT YET THROUGH THE PROOF GATE 17, SPECIFIC 15
- [join, 4 December] proof gate: never checked against the gate [D]

**(d) Set aside by his word**

- [SPEC] - **(d) Set aside by the author (3):** d1 the Collapse's workings: the analyser's branch selection by the prepared phase and its threshold leave (the author's note of 1 December 2026, quoted in `pattern-overview` d1). The totals kept on both branches stay. d2 worked examples and toy calculations (the author, 3 December 2026, quoted in `pattern-overview` d2): the j = 3/2 release example, to `space-spin`; the pair of densities. d3 the page's Appendix D product list for "physical placement" (D1): the author's "yes to all 6 questions above." (1 December 2026), item 3 (census rows as constraints), quoted in `pattern-overview` d3.
- [SPEC, read by program] list (d): d1, d2, d3 (3 items; it declares 3).

### `pattern-colour` · The pattern in the colour space (K_C)

*SPEC:* `docs/pattern-colour/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* Codex draft checked. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 5 blockers (OBJ:COLLAPSE:C-1, OBJ:GEOMETRY:GEO-C-5, OBJ:GEOMETRY:GEO-X-15, OBJ:GRANULARITY:K-C.1, OBJ:GRANULARITY:K-C.7); through attr-standing-waves, space-colour.

*Proofs tied to it ([PROOFS]):* 53 at statement level (frozen 1, proved 47, reviewed 5); 46 more at file level only (proved 39, reviewed 7). Gate, statement level: NOT YET THROUGH THE PROOF GATE 24, GENERAL 12, SPECIFIC 10, INSTANCE 7.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (8):** a1 C1 (Codex), then regenerate the colour certificates' docstrings as "Instance of `unrouted_no_reading` (σ = colour)" (the generator; the Lean writer; as `pattern-charge` a1). a2 bring labels to the edition (the table below). a3 state the population: census edition 5, Lean edition 3; the page's 110 and 1,170 lists and its V table kept with the published page. a4 recompute every number the document keeps, at full precision (Codex): the Z-peak 16 points (3455.58 to 3540.10; 166.25 to 170.32 times 20.785), 3R/2 at BAI 01 (3.570, 0.090, 0.22491), the π⁰ conversion with ħ exact (R2), DAMPE's 0.01426; and Lee 2002's window, printed on the page as 0.18e ≤ |Q| ≤ 0.82e and in OC-6 as "between 0.15 e and 0.85 e", against the paper. a5 the word check of the carried prose (L1 to L11). a6 two physics derivations (C1; 3.7); those of 3.2, 3.6 and 3.9 are `space-colour`'s. a7 Figures C1 to C5 and the block on established physics. a8 the toy box, opening with the proof gate's sentence ("This is a toy calculation to help explain the general counterexample above. It is not load bearing and is not required for the proof."), listed to the author.
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "in part". The surveys' views: A: can start: the rebuild is mechanical once the space intros settle; E: can start: published pages plus census Lean; D: waits on the gate audit.
- [PROOFS] 1 statements frozen, proof not yet written: `ColourTurn_goal`.
- [PROOFS] 11 GENERAL statements proved with no independent review named for them (review owed): `colour_fibre`, `band_signed_action`, `colour_cone`, `colour_directional_unique`, `c_ranks`, `rank_no_rows`, `local_on_complete`, `circuit_closing_excludes_zero`, `circuit_closing_imp_double`, `colour_closings`, `same_lattice_up_to_unit`.
- [PROOFS] 12 GENERAL statements with no section on a physics-proofs page (physics proof owed): `colour_fibre`, `empty_signal`, `band_signed_action`, `colour_cone`, `colour_directional_unique`, `c_ranks`, `rank_no_rows`, `local_on_complete`, `circuit_closing_excludes_zero`, `circuit_closing_imp_double`, `colour_closings`, `same_lattice_up_to_unit`.
- [PROOFS] 24 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `chart_return_iff`, `directional_sums`, `leaf_reading_range`, `registered_overlap`, `alternating_three_count`, `det_swap_rows`, `factors_on_fibres`, `lee_expectation`, `colour_fibre_function_space_goal_closed`, `Pilot.Closed.colour_comparison_values_goal_closed`, `Pilot.Closed.traceless_hermitian_dimension_goal_closed`, `cC_energy`, and 12 more (PROOFS.json, filter by id).

**(b) Not solvable without a hint**

- [SPEC] - **(b) Not solvable without a hint: none.** What is not yet understood is a task for the mathematics or waits on an observation (Catalog lines from `tools\catalog_search.py --line`): - **n1** which cycle reads colour (K-C.1; `ColourTurn_goal`; the axiom file: "Which turn reads an attribute ... belongs to the space's selector"). The author (2 December 2026): "we chose it using a consraint based approach"; `select_form(colour)` has its inputs (SEL-Q.generic). The catalog's gap "Physical admission stops at the complete-packet action-phase comparison" (GAP:not_yet_understood:0780b912) is this item, narrowed by the axiom to the cycle. Catalog: nearest K-C.1, `Quarks.Up.Colour.Leaf.complete_packet_closing`, `TripsColour.colour_common_returns`; verdict on file RELATED (GAP:lean_sorry:9986c43a). - **n2** a signed colour reading of an independently tagged whole, h ↦ s_C(h) (CB1, "None known"; E2.P2.C): an observation. Catalog: nearest msg_854, msg_857 (no candidate). - **n3** how a colour wave produces the rates, angles and lifetimes of CL1 to CL3: the production equation, which needs the colour space's Granularity and Collapse (DEF C-1). The totals kept and the odds of a collapse are in scope (A3 item 5; THEORY_COMMON §2a, ODDS-1); its inner workings are not (d1). Catalog: nearest DEF C-1 CL2, CL1. - **n4** which waves make their own trips (TRIP-DOMAIN; EP-12; `attr-standing-waves` 3.7): the author (30 November 2026): "The science can tell us"; his longer words of that day ("we need to allow for this idea") are quoted in `attr-standing-waves`. - **n5** whether a given neutral whole carries an occupied zero or an empty colour wave: an observation (a wave-energy or resolved-profile reading; the page's L). Catalog: nearest `Quarks.Up.Colour.Lemma.neutral_pair_on_loop`, NYC-4. - **n6** the colour clock τ_C against a frame's clock (GEO-C-5, MISSING). Catalog: nearest GEO-C-5. Searched for n1 to n6 (`git grep -i --no-index`, both archives): "colou?r" (14 messages, msg_106 to msg_1077/1078; none in the 3 December archive); "complete packet|closing|which cycle|comparison cycle"; "gluon|three colours|colourless|singlet|confine"; "jet|R ratio|hadron to muon|pion"; "destructive interference|cancel"; "internal clock|local clock"; "fourier" (msg_112 only). None answers n1 to n6; msg_112 and msg_113 bear on 2.6 (R5).
- [SPEC, read by program] it declares 0; it waits on no question.
- [join, 4 December; superseded by its SPEC's list (b)] the gate audit of the ParticlePatterns and Patterns Lean (D) | the space intros (A3, A4) for the shared updates (A).

**(c) Lean proofs to write**

- [SPEC] - **(c) Lean to write (1):** C1, frozen now, Codex. Nothing else: every other statement is called from the library or is an instance by substitution (G2).
- [join] Lean missing: gate audit; publication of ParticlePatterns; physics proofs. [D]
- [files] Lean on file: read by program: 64 declarations named in its SPEC's gate tables are on file; modules or files named and on file: Variation, Spectra, Algebra, Pilot; plan\PROOFS.json ties 53 rows to it at statement level (frozen 1, proved 47, reviewed 5); 46 more at file level only
- [files] proof gate: read by program: its SPEC's gate tables give GENERAL 14, INSTANCE 9, SPECIFIC 11 (names on file with a verdict; TR\docs\pattern-colour\SPEC.md); plan\PROOFS.json at statement level: GENERAL 12, INSTANCE 7, NOT YET THROUGH THE PROOF GATE 24, SPECIFIC 10
- [join, 4 December] proof gate: never checked against the gate [D]

**(d) Set aside by his word**

- [SPEC] - **(d) Set aside by the author (2):** d1 the event map of K_C and the inner workings of a colour-changing collapse (the page's N7 "event map of this space", I03-SPACE): the author's note of 1 December 2026, quoted in `pattern-overview` d1. The totals (A3 item 5) and the odds (n3) stay in scope. d2 census rows as constraints: the author's "yes to all 6 questions above." (1 December 2026), item 3, quoted in `pattern-overview` d3.
- [SPEC, read by program] list (d): d1, d2 (2 items; it declares 2).

### `pattern-flavour` · The pattern in the flavour space (K_F)

*SPEC:* `docs/pattern-flavour/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 8 blockers (OBJ:COLLAPSE:COL-36, OBJ:COLLAPSE:F-1, OBJ:GEOMETRY:F-a, OBJ:GEOMETRY:F-c, OBJ:GRANULARITY:GRN-55, OBJ:GRANULARITY:K-F.1, OBJ:GRANULARITY:K-F.3, OBJ:GRANULARITY:K-F.7); through space-flavour, pattern-overview.

*Proofs tied to it ([PROOFS]):* 80 at statement level (to state 3, frozen 1, proved 73, reviewed 3); 105 more at file level only (frozen 15, proved 81, reviewed 9). Gate, statement level: NOT YET THROUGH THE PROOF GATE 25, SPECIFIC 22, INSTANCE 17, GENERAL 16.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (9):** a1 regenerate the 1,196 flavour certificates' docstrings per edition as "Instance of `unrouted_no_reading` (σ = flavour)", as `pattern-colour` a1 (`gen_reconcile.py`; the Lean writer; no proof changes; Codex may do it); a2 the labels to the library (the next section: P4 a DEFINITION; the admission as the axiom on the cycle K-F.1; s = ħ, K-F.4; MX-P06 with msg_886 beside it; OPL-0003/0004 as A3); a3 regenerate the neutrino comparison: the ratios of S067DM1 (both orderings) to S067DM3 and their endpoint windows from the listing's printed digits in exact rational arithmetic, and the gap-32 witness against them (F.PREP.neutrino copied the claimed windows; Codex); a4 generated read-backs on census edition 5 for the BLOCKED rows V.F.types and V.F.isolabels, and the window corollaries F.GAPS.ratio-obey and F.EXTRA.395-533.noCPT (5.299 < 8.81) (Codex; checks of observations, not proofs: G8 unchanged); a5 the four meson rate entries with their AC and no-CPT lines, S067DM1, S067DM3 and S007NE/NI, at the listing's printed values, flags and labels, proposed as rows of a new observations file beside OBSERVATIONS_v0.1 (Codex; the controller places them); a6 a T1 check, the same as `quark-up` c4: is MX-P05's γ with the carried clock g = 1/γ of `carried_flavour_clock` an instance of Part I's `moving_observer_reads` (f_O = f/γ; PROVED, REVIEW PENDING)? If so MX-P05 is DERIVED on A3 and H-FWD keeps only MX-P06; the result is `space-flavour`'s (Claude: it touches Part I); a7 the word check of the carried prose (L1 to L13); a8 physics derivations for 3.2, 3.4 and c1, c2 (3.5 is an instance; those of 3.6, 3.8, 3.9 are `space-flavour`'s); a9 Figures A to D and the established-physics block.
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "in part". The surveys' views: A: can start: the rebuild is mechanical once the space intros settle; E: can start: published pages plus census Lean; D: waits on the gate audit.
- [PROOFS] 1 statements frozen, proof not yet written: `dirichlet_spectrum_interval_goal`.
- [PROOFS] 16 GENERAL statements proved with no independent review named for them (review owed): `momentum_hamiltonian`, `carried_flavour_clock`, `flavour_period_iff`, `flight_high_speed`, `flight_inverse`, `pure_wave_energy`, `registered_neutral_copy`, `shortest_return`, `single_line_constant`, `zero_reversal_rate`, `dilation_preserves_rates`, `exists_mult_in_window`, and 4 more (PROOFS.json, filter by id).
- [PROOFS] 16 GENERAL statements with no section on a physics-proofs page (physics proof owed): `momentum_hamiltonian`, `carried_flavour_clock`, `flavour_period_iff`, `flight_high_speed`, `flight_inverse`, `pure_wave_energy`, `registered_neutral_copy`, `shortest_return`, `single_line_constant`, `zero_reversal_rate`, `dilation_preserves_rates`, `exists_mult_in_window`, and 4 more (PROOFS.json, filter by id).
- [PROOFS] 22 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `phase_witness_constant`, `flavour_modes_orthonormal`, `dirichlet_spectrum_interval_goal`, `f_matched_ceiling`, `f_neutrino_witness`, `endpoint_rounding`, `flavour_display_endpoint`, `four_gap_witness`, `literal_set_omits`, `literal_speed_bound_fails`, `speed_bound_digits`, `witness_interval`, and 10 more (PROOFS.json, filter by id).

**(b) Not solvable without a hint**

- [SPEC] - **(b) Not solvable without a hint: none new (0).** What is not yet understood is a task for the mathematics or waits on observation: **n1** which cycle on K_F the standing-wave axiom compares (K-F.1; on file the common coefficient turn Σ_n I_n and the complete free time Σ_n nI_n = E_F/ω₁), hence which flavour packets are complete (G_F, K-F.3), which indices are occupied and which are vacant: the selector's `select_form(flavour)` and `space-flavour`'s; the author (30 November 2026): "The science can tell us". **n2** which preparation each tag makes (FL1b): what decides is a registered mode-sensitive reading on a tagged whole (both quadratures or the nodes; R-flavour). **n3** which store carries the clock in a named whole (MX-P06), on which H-FWD rests; what decides is the rates against the selected samples' momentum spectra (the block below). **n4** what turns a neutral meson tag into its antimeson tag at fixed total charge (FL3): the Geometry that carries the neutral sign, or the Collapse on it. **n5** the change of flavour in weak decays and its balance in strong and electromagnetic channels (FL4): `collapse-decay`'s. **n6** why three charged types at each sign: no general statement fixes how many indices are occupied (GEO NYC-12: "Exclusion of candidates, among them a fourth family", not yet carried); the S007 numbers read no index (the block below); what separates the wholes of one charge and spin (e, μ, τ; and, at m = 0, the neutral tags: queue NE1) is card c3, held here.
- [SPEC, read by program] it declares 0; it waits on no question.
- [join, 4 December; superseded by its SPEC's list (b)] the gate audit of the ParticlePatterns and Patterns Lean (D) | the space intros (A3, A4) for the shared updates (A).

**(c) Lean proofs to write**

- [SPEC] - **(c) Lean to write (3):** c1, c2, c3, cards above; none frozen before its T1.
- [PROOFS] to state: `charged_family` (card c3 of `docs/pattern-flavour/SPEC.md`).
- [PROOFS] to state: `placements_agree_without_index_reading` (card c1 of `docs/pattern-flavour/SPEC.md`).
- [PROOFS] to state: `rate_windows_fix_no_spacing` (card c2 of `docs/pattern-flavour/SPEC.md`).
- [join] Lean missing: gate audit; publication of ParticlePatterns; physics proofs. [D]
- [files] Lean on file: read by program: 52 declarations named in its SPEC's gate tables are on file; plan\PROOFS.json ties 80 rows to it at statement level (frozen 1, proved 73, reviewed 3, to state 3); 105 more at file level only
- [files] proof gate: read by program: its SPEC's gate tables give GENERAL 10, INSTANCE 12, SPECIFIC 20 (names on file with a verdict; TR\docs\pattern-flavour\SPEC.md); plan\PROOFS.json at statement level: GENERAL 16, INSTANCE 17, NOT YET THROUGH THE PROOF GATE 25, SPECIFIC 22
- [join, 4 December] proof gate: never checked against the gate [D]

**(d) Set aside by his word**

- [SPEC] - **(d) Set aside by the author (4):** d1 the Collapse's workings: branch selection in tag events and the CE and DY end states (OPL-0005, OPL-0007) leave (the author's note of 1 December 2026, quoted in `pattern-overview` d1). The totals kept in every collapse (A3) stay. d2 worked examples and toy calculations (the author, 3 December 2026, quoted in `pattern-overview` d2): the witness (1, 2, 96, 3358) with its residuals and interval; μ_sig = 140 σ_fb⟨𝓑ε⟩; "315 signal decays before efficiency"; the matched-action ceilings 3, 6 and E_max ≥ 3353 J_*Ω on P5; B14 (c). d3 the page's demands of independent placement (Appendix D rows 1 and 2, fl-O1's physical form): the author's "yes to all 6 questions above." (1 December 2026), item 3 (census rows as constraints), quoted in `pattern-overview` d3; n2 stays what is not yet understood. d4 the weak mechanism behind FL4: the author (30 November 2026), "yes", to "(a) The weak force (Part F) waits until both gravity and the strong force are finished. I recommend yes."; FL4's observations stay as constraints.
- [SPEC, read by program] list (d): d1, d2, d3, d4 (4 items; it declares 4).

### `pattern-inertia` · The pattern in the inertia space (K_I)

*SPEC:* `docs/pattern-inertia/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 8 blockers (OBJ:GEOMETRY:I-a, OBJ:GEOMETRY:I-c, OBJ:GEOMETRY:X-l, OBJ:GRANULARITY:GRN-60, OBJ:GRANULARITY:K-1.3, OBJ:GRANULARITY:K-I.1, OBJ:GRANULARITY:K-I.3, OBJ:GRANULARITY:K-I.6); through space-inertia, particle-w.

*Proofs tied to it ([PROOFS]):* 79 at statement level (to state 3, frozen 3, proved 70, reviewed 3); 37 more at file level only (proved 27, reviewed 10). Gate, statement level: GENERAL 32, NOT YET THROUGH THE PROOF GATE 32, SPECIFIC 8, INSTANCE 7.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (9):** a1 regenerate the 1,196 inertia certificates' docstrings as "Instance of `Certifies` (3.3), given meaning by 3.2 through `admitted_every_value`" (`gen_reconcile.py`; the Lean writer; no proof change; Codex may do it). a2 the general lemmas held in `Quarks.Up.Inertia` (class 2) moved or re-exported to a general module, and `inertia_image` to call `inertia_positive_range` directly (the Lean writer; no proof change). a3 route the twelve quark rows on K_I as the page routes them, "Comparison only" ("No forward equation from an isolated, measured inertia wave to a running or generator quantity"): NO-READING with the relationship `Leaf.ownership_map`, labels unchanged (the top's OBSERVED as evaluated stays, msg_883); the tallies become 1,022 / 0 / 174 with bases 296 / 724 / 0 / 2, to be confirmed by the generator (R3). a4 labels to the library: the Form as the selector's output (msg_1045); IP3's clock as SA-5 with A3-M named (R2); C as AN-2 (R1); s = ħ (K-I.4); the PDG labels to edition 5; an OBSERVATIONS row for the census rest-energy column, as OC-1 and OC-10 hold the charges and J (the controller). a5 full precision: where the census node holds more digits than the printed summary (the Higgs, the neutron, the top, others by script), recompute N4's combination, the 24 differences, the four relation families and the pair residuals at the database's digits, both carried, rounded only at display (Codex; R4). a6 close by citation the claims 3.2 to 3.4 use: I.MODE.image, positive part (`standing_wave_on_wave`, `wave_equation`, `wave_periodic`, `wave_mean_zero`); I.OWNER.binding (one line of algebra); and check the pilot closures marked "whether it closes the claim is not yet checked" that this document uses (`row_join_goal_closed`, `V_I_sign`). a7 the word check of the carried prose (L1 to L12). a8 physics derivations for 3.3, 3.4, 3.6 and c1 to c3 (3.2's is `space-inertia`'s). a9 Figures A to D and the established-physics block.
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "in part". The surveys' views: A: can start: the rebuild is mechanical once the space intros settle; E: can start: published pages plus census Lean; D: waits on the gate audit.
- [PROOFS] 3 statements frozen, proof not yet written: `inertia_centre_vector_goal`, `inertia_modal_identification_goal`, `full_energy_transform_goal`.
- [PROOFS] 29 GENERAL statements proved with no independent review named for them (review owed): `inertia_positive_range`, `inertia_zero_iff`, `periodic_spectrum`, `profile_normalization`, `bounded_scalar`, `euler_periodic`, `inertia_energy_const`, `inertia_euler`, `inertia_means_persist`, `inertia_variation`, `zero_of_energy_zero`, `higgs_preparation_combination`, and 17 more (PROOFS.json, filter by id).
- [PROOFS] 31 GENERAL statements with no section on a physics-proofs page (physics proof owed): `inertia_positive_range`, `inertia_zero_iff`, `empty_signal`, `periodic_spectrum`, `profile_normalization`, `bounded_scalar`, `euler_periodic`, `inertia_energy_const`, `inertia_euler`, `inertia_means_persist`, `inertia_variation`, `momentum_density`, and 19 more (PROOFS.json, filter by id).
- [PROOFS] 29 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `discrete_mean`, `energy_double`, `standing_action`, `standing_energy`, `survival_exponential`, `survival_mean`, `profiles_orthogonal`, `inertia_centre_vector_goal`, `inertia_modal_identification_goal`, `inertia_doubling`, `held_out_values`, `higgs_coefficient`, and 17 more (PROOFS.json, filter by id).

**(b) Not solvable without a hint**

- [SPEC] - **(b) Not solvable without a hint: none.** What is not yet understood is a task for the mathematics or waits on observation: **n1** which cycle a complete inertia wave closes (K-I.1) and with it the admission G_I (K-I.3): "Derive which operation a reference can compare on an independently complete inertia wave. Measure that comparison on the two-mode example alongside its centre energy and frequencies." (GRN, II-gran App. D); c1 carries both readings. **n2** which waves make their own trips (TRIP-DOMAIN, D-SPACE or D-JOINT, EP-12): the author (30 November 2026): "The science can tell us". **n3** which stores a whole carries, how binding enters and which ride its centre's clock (DEF I-1 IN1b; `Leaf.ownership_map`): the author (30 November 2026): "Remember that granularity supplies values for every dimension, and collapse operates on every dimension, not just m3,1."; and (3 December 2026): "For now, we don't know how the universe encodes the rest energy. We can forshadow that we have a manuscript in progress to show how". **n4** the constants a_I, v_I, κ_I and ν_I: not fixed; their fixing observations are named (`space-inertia`, the page's N5); the author's words of 29 November 2026 on what the constraints can define are quoted in `pattern-overview` 2.10. **n5** energy against inertia on one prepared particle: the residual 2eW + W² − C²I² = 0 (`impulse_residual`) waits on a measured quartet; DAUM 2019's input unit (S008M note 1, "2.0 ± 2.0 MeV"), TRASSINELLI 2016's budget and Rainville's tables are not on file (D3). **n6** the neutrino rest energies: only effective bounds (S066); no absolute reading.
- [SPEC, read by program] it declares 0; it waits on no question.
- [join, 4 December; superseded by its SPEC's list (b)] the gate audit of the ParticlePatterns and Patterns Lean (D) | the space intros (A3, A4) for the shared updates (A).

**(c) Lean proofs to write**

- [SPEC] - **(c) Lean to write (3):** c1 (held by `space-inertia`, its c1: queue I1; listed here as a citation), c2 (not frozen before its T1), c3 (frozen now); cards above.
- [PROOFS] to state: `census_on_admitted_image` (card c2 of `docs/pattern-inertia/SPEC.md`).
- [PROOFS] to state: `inertia_admitted_image` (card c1 of `docs/pattern-inertia/SPEC.md`; card c1 of `docs/space-inertia/SPEC.md`).
- [PROOFS] to state: `nuisance_rank_any` (card c3 of `docs/pattern-inertia/SPEC.md`).
- [join] Lean missing: gate audit; publication of ParticlePatterns; physics proofs. [D]
- [files] Lean on file: read by program: 44 declarations named in its SPEC's gate tables are on file; plan\PROOFS.json ties 79 rows to it at statement level (frozen 3, proved 70, reviewed 3, to state 3); 37 more at file level only
- [files] proof gate: read by program: its SPEC's gate tables give GENERAL 32, INSTANCE 8, SPECIFIC 6 (names on file with a verdict; TR\docs\pattern-inertia\SPEC.md); plan\PROOFS.json at statement level: GENERAL 32, INSTANCE 7, NOT YET THROUGH THE PROOF GATE 32, SPECIFIC 8
- [join, 4 December] proof gate: never checked against the gate [D]

**(d) Set aside by his word**

- [SPEC] - **(d) Set aside by the author (3):** d1 the Collapse's workings: the event map (daughter support, branch shares, the I03-TIME and I03-SPACE constructions) leaves (the author's note of 1 December 2026, quoted in `pattern-overview` d1). The totals kept in every collapse (A3) stay. d2 worked examples and toy calculations: the two stores 3 and 2 at 0.9C (6.36631 against 5), the spring e = W = C = 1, I = √3, the normalized example a = v_I = 2, the 200 GeV witness, the two-cycle example, the Higgs number 15.819608 (to `particle-higgs`); each has its general statement named above; the author's words of 3 December 2026 are quoted in `pattern-overview` d2. d3 the page's demand of a tagged placement per row (P2.I, D-PARTICLE.I): the author's "yes to all 6 questions above." (1 December 2026), item 3 (census rows as constraints), quoted in `pattern-overview` d3.
- [SPEC, read by program] list (d): d1, d2, d3 (3 items; it declares 3).

### `pattern-gravitational-coupling` · The pattern in the gravitational-coupling space (K_G)

*SPEC:* `docs/pattern-gravitational-coupling/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 9 blockers (OBJ:COLLAPSE:COL-38, OBJ:GEOMETRY:G-a, OBJ:GEOMETRY:G-d, OBJ:GRANULARITY:GRN-65, OBJ:GRANULARITY:K-E.1, OBJ:GRANULARITY:K-G.1, OBJ:GRANULARITY:K-G.2, OBJ:GRANULARITY:K-G.5, OBJ:GRANULARITY:K-G.6); through force-gravity-overlap, pattern-overview.

*Proofs tied to it ([PROOFS]):* 48 at statement level (frozen 4, proved 34, reviewed 10); 69 more at file level only (proved 51, reviewed 18). Gate, statement level: GENERAL 20, SPECIFIC 19, NOT YET THROUGH THE PROOF GATE 8, INSTANCE 1.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (9):** a1 regenerate the K_G row certificates' docstrings as "Instance of `unrouted_no_reading` (σ = gravity)", as `pattern-colour` a1 (the same run as `pattern-charge` a1; Codex may do it). a2 a generator of the comparison list from `gravity_tests.md` with a stated distinctness criterion (V.G.distinct is "copied from the program list"), the six further quoted values brought in or their omission stated, `fall_width_counts` regenerated (Codex). a3 full precision: the seven printed signed ratios as exact rationals (2.10: 71/18, not "3.944"); N·erfc(k/√2) with a certified enclosure (G.WIDTH.expect, G.EXTRA.251); check whether the two pilot-closed goals close their claims (Codex computes; Claude checks). a4 the arithmetic of P (G.EXTRA.263: (Z, A − Z, Z), the envelope [0.46, 1.04], √0.0425, the interval [9.8102, 9.8138]) and the wider-row tallies (G.EXTRA.237) as checks of observations (Codex). a5 the fall relabelled: 3.3 cites Document 6; G1, G2 and the carriage leave the fall's premises; msg_1198 (a) to (c) on the SPECIFIC G.CENTRE Lean, its references found in this page, DEF G-1 (GF1, GF2), the census README line "DERIVED on G1, IMPORT, and G2, UNTRACED", `quark-up` 3.6 and `attr-standing-waves` 3.5, each replaced by 3.3 (Claude: general relativity's premise is touched). a6 reconcile the README's 1,032 rows with `counts_inertia`'s 1,034 admitted by program (the photon's and graviton's upper limits carry no location). a7 G as CODATA 2022 prints it, "6.674 30(15) x 10-11 m3 kg-1 s-2"; Cavendish as history (QVET_2 L-1). a8 physics derivations for 3.2 and 3.8 (3.3's is Document 6's 7.1). a9 the word check of the carried prose (L1 to L14); Figures A to D; the established-physics block.
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "in part". The surveys' views: A: can start: the rebuild is mechanical once the space intros settle; E: can start: published pages plus census Lean; D: waits on the gate audit.
- [PROOFS] 4 statements frozen, proof not yet written: `external_moment_bound_goal`, `stroke_series_goal`, `full_energy_transform_goal`, `gaussian_expectations_goal`.
- [PROOFS] 11 GENERAL statements proved with no independent review named for them (review owed): `carried_residual`, `tidal_differential`, `periodic_spectrum`, `receiver_energy_power`, `receiver_euler`, `receiver_variation`, `waveEnergy_hasDerivAt`, `zero_of_energy_zero`, `outside_iff`, `rank_no_rows`, `local_on_complete`.
- [PROOFS] 15 GENERAL statements with no section on a physics-proofs page (physics proof owed): `balanceOn_iff_clockStepOn`, `force_on_every_carrier`, `carried_residual`, `empty_signal`, `tidal_differential`, `periodic_spectrum`, `momentum_density`, `receiver_energy_power`, `receiver_euler`, `receiver_variation`, `waveEnergy_hasDerivAt`, `zero_of_energy_zero`, and 3 more (PROOFS.json, filter by id).
- [PROOFS] 8 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `fixed_action_elimination`, `stroke_energy_identity`, `external_moment_bound_goal`, `stroke_series_goal`, `gc_orientation_ratios`, `full_energy_transform_goal`, `gaussian_expectations_goal`, `whole_in_product`.

**(b) Not solvable without a hint**

- [SPEC] - **(b) Not solvable without a hint: none.** What is not yet understood is a task for the mathematics or waits on observation. **n1** the four constants wait on their named observations (AN-9, DO-6; what OC-25 and OC-26 bound on λ_G is not worked out). The author's words of 29 November 2026 on what the constraints can define are quoted in `pattern-overview` 2.10. Where to look (HINT, 30 November 2026): "I think the internal dimensions are largely uneffected by GR." The Form admits λ_G = 0 and every λ_G with 1 + λ_G h > 0; nothing here chooses. **n2** the admission on complete receivers (K-G.1, K-G.2; which waves make their own trips, EP-12), with the unit s = ħ fixed (K-G.3). **n3** 2.10 at detector level: the transition scans, systematic shifts and a co-located reference (not on disk). **n4** the release difference's route through −∇U_G against the author's standing word (30 November 2026): "Forces are just the center of mass of a probability density function not in the same place as the center of mass."; to rebuild in `space-gravitational-coupling` as Document 6's force on a carrier whose own energy depends on the place, or through the offset (`force-gravity-overlap`). **n5** a direct test of A3.2's one factor: clocks of different kinds compared at one place (AUDIT_A S-6; OWN-1's small-effect test); the clock comparisons on file (7.x, Pound–Rebka) compare clocks of one make. **n6** G's connection to the overlaps (OP-G1): `force-gravity-overlap`'s.
- [SPEC, read by program] it declares 0; it waits on no question.
- [join, 4 December; superseded by its SPEC's list (b)] the gate audit of the ParticlePatterns and Patterns Lean (D) | the space intros (A3, A4) for the shared updates (A).

**(c) Lean proofs to write**

- [SPEC] - **(c) Lean to write: none.**
- [join] Lean missing: gate audit; publication of ParticlePatterns; physics proofs. [D]
- [files] Lean on file: read by program: 33 declarations named in its SPEC's gate tables are on file; plan\PROOFS.json ties 48 rows to it at statement level (frozen 4, proved 34, reviewed 10); 69 more at file level only
- [files] proof gate: read by program: its SPEC's gate tables give GENERAL 9, SPECIFIC 22 (names on file with a verdict; TR\docs\pattern-gravitational-coupling\SPEC.md); plan\PROOFS.json at statement level: GENERAL 20, INSTANCE 1, NOT YET THROUGH THE PROOF GATE 8, SPECIFIC 19
- [join, 4 December] proof gate: never checked against the gate [D]

**(d) Set aside by his word**

- [SPEC] - **(d) Set aside by the author (2):** d1 the Collapse's workings on K_G (the GC event, recipient map and odds; I03-TIME and I03-SPACE): the author's note of 1 December 2026, quoted in `pattern-overview` d1. The totals kept in every collapse (A3) and the settled odds (ODDS-1) stay. d2 worked examples and toy calculations (the author, 3 December 2026, quoted in `pattern-overview` d2): the degree-one wave witness of M; the far-branch sensitivity at r = 6.4 × 10⁶ m.
- [SPEC, read by program] list (d): d1, d2 (2 items; it declares 2).

### `pattern-charge-coupling` · The pattern in the charge-coupling space (K_E)

*SPEC:* `docs/pattern-charge-coupling/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 6 blockers (OBJ:GEOMETRY:E-a, OBJ:GEOMETRY:E-b, OBJ:GRANULARITY:K-E.1, OBJ:GRANULARITY:K-E.2, OBJ:GRANULARITY:K-E.5, OBJ:GRANULARITY:K-G.1); through geometry-where-when-what, pattern-overview, pattern-charge.

*Proofs tied to it ([PROOFS]):* 37 at statement level (to state 2, frozen 1, proved 29, reviewed 5); 20 more at file level only (proved 15, reviewed 5). Gate, statement level: GENERAL 11, SPECIFIC 10, INSTANCE 9, NOT YET THROUGH THE PROOF GATE 7.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (8):** a1 regenerate the receiver certificates' docstrings as "Instance of `unrouted_no_reading` (σ = receiver); gap R-receiver", as `pattern-colour` a1 (`gen_reconcile.py`; the Lean writer; no proof changes; Codex may do it); a2 the labels to edition 5 and to the library (the next section); a3 state the population: census edition 5 (1,196 rows; 567 · 628 · 1 by listed charge), Lean edition 3, the page's 110 frozen entries (109 rows) and 1,170 wider rows kept with the published page; a4 the read-backs 2.6 and 2.7 use, as instances of interval arithmetic on source numbers (E.EXTRA.240-242: zero inside S017Q's intervals, α_p, α_n, α_π⁻ positive at their quoted uncertainties, zero inside the dipole reductions; E.EXTRA.372.cmp; the 567 · 628 · 1 split): Codex may do them, not general relativity; a5 the word check of the carried prose (L1 to L12); a6 physics derivations for 3.3, 3.4, 3.6, 3.7, 3.8 (those of 3.2, 3.9 are `space-charge-coupling`'s); a7 Figures A to D and the established-physics block; a8 the re-audit of the repair-round claims 3.5 uses (`E_EXT_witness`) and of `row_join_goal_closed`.
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "in part". The surveys' views: A: can start: the rebuild is mechanical once the space intros settle; E: can start: published pages plus census Lean; D: waits on the gate audit.
- [PROOFS] 1 statements frozen, proof not yet written: `row_join_goal`.
- [PROOFS] 11 GENERAL statements proved with no independent review named for them (review owed): `neutral_controller_zero`, `receiver_centre_fixed_controls`, `stationary_receiver`, `periodic_spectrum`, `profile_overlap`, `ec_receiver_euler`, `ec_force_derivative`, `ec_joint_unit_circle`, `ec_regraduation`, `ec_zero_coupling`, `local_on_complete`.
- [PROOFS] 11 GENERAL statements with no section on a physics-proofs page (physics proof owed): `neutral_controller_zero`, `receiver_centre_fixed_controls`, `stationary_receiver`, `periodic_spectrum`, `profile_overlap`, `ec_receiver_euler`, `ec_force_derivative`, `ec_joint_unit_circle`, `ec_regraduation`, `ec_zero_coupling`, `local_on_complete`.
- [PROOFS] 5 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `radial_comparison`, `receiver_force_image`, `receiver_power`, `profiles_orthogonal`, `ec_two_mode_samples`.

**(b) Not solvable without a hint**

- [SPEC] - **(b) Not solvable without a hint: none (0).** A9 is decided on file by the author's own words and is not asked (wave file, "Added 21:24"; under "For the author"). What is not yet understood is a task for the mathematics or waits on observation: **n1** the comparison between a laboratory instrument and the internal wave: no forward map from any census or V reading to F_z, z or U is on file (R-receiver); the observation that decides: DO-10 (an amplitude scan and a centre response on one preparation; a receiver reading on a tagged J_Q = 0 whole), none on file. **n2** the admission of a complete receiver: the closing K-E.1 and G_E K-E.2 are NOT FIXED; the unit is s = ħ (K-E.3); which waves make their own trips is TRIP-DOMAIN (AXW; EP-12). **n3** how the interaction depends on separation and source motion: F1's electric factor, the overlap's offset (`force-electrostatic-overlap`, E-3: queue Q3; the author, 1 December 2026: "The electrostatic force is similar. I remember that we have a "gravity coupling internal space? Is this right, if so, then we can apply it to the electrostatic internal space."). **n4** the induced electric response of a neutral whole: the neutron's positive α_n needs a response that EQP4 does not contain (c1); which space or overlap carries it is not yet understood; the moments are `attr-magnetism`'s. **n5** the relation from g to the measured strength near 1/137 (CC3; AN-6; DO-18 not found).
- [SPEC, read by program] it declares 0; it waits on no question.
- [join, 4 December; superseded by its SPEC's list (b)] the gate audit of the ParticlePatterns and Patterns Lean (D) | the space intros (A3, A4) for the shared updates (A).

**(c) Lean proofs to write**

- [SPEC] - **(c) Lean to write (1):** c1, card above, frozen now (a call of `space-charge-coupling` e1 (iv) once e1 stands: queue Q1). c2 stays listed as a citation: it is `pattern-colour`'s C1 at σ = receiver, written once there and counted there.
- [PROOFS] to state: `neutral_setting_response_zero` (card c1 of `docs/pattern-charge-coupling/SPEC.md`).
- [PROOFS] to state: `receiver_no_reading` (card c2 of `docs/pattern-charge-coupling/SPEC.md`).
- [join] Lean missing: gate audit; publication of ParticlePatterns; physics proofs. [D]
- [files] Lean on file: read by program: 31 declarations named in its SPEC's gate tables are on file; plan\PROOFS.json ties 37 rows to it at statement level (frozen 1, proved 29, reviewed 5, to state 2); 20 more at file level only
- [files] proof gate: read by program: its SPEC's gate tables give GENERAL 14, INSTANCE 10, SPECIFIC 7 (names on file with a verdict; TR\docs\pattern-charge-coupling\SPEC.md); plan\PROOFS.json at statement level: GENERAL 11, INSTANCE 9, NOT YET THROUGH THE PROOF GATE 7, SPECIFIC 10
- [join, 4 December] proof gate: never checked against the gate [D]

**(d) Set aside by his word**

- [SPEC] - **(d) Set aside by the author (3):** d1 the Collapse's workings: the event map of this space within one common history and the occurrence of a receiver event (the author's note of 1 December 2026, quoted in `pattern-overview` d1). The totals kept in every collapse (A3) stay in scope. d2 worked examples and toy calculations (the author, 3 December 2026, quoted in `pattern-overview` d2): the controller pulse, H_E = W = 0.041175898856 E₀ as the page prints it, to `space-charge-coupling`; the S015DY yield, s = 138 (σ_visible/fb); the moment-ratio example on MG-P9, to `attr-magnetism`; B14 (c) is the same question for `pattern-charge`. d3 the page's "independently identified" in P_z and Appendix D's placement row: the author's "yes to all 6 questions above." (1 December 2026), item 3 (census rows as constraints), quoted in `pattern-overview` d3. P_z stays ∅ without that demand: no measurement of F_z is on file for any preparation.
- [SPEC, read by program] list (d): d1, d2, d3 (3 items; it declares 3).

### `particle-electron` · The electron

*SPEC:* `docs/particle-electron/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 1 blocker (GAP-KEY:Q04:A7); through pattern-flavour.

*Proofs tied to it ([PROOFS]):* 15 at statement level (to state 3, proved 9, reviewed 3); 0 more at file level only (none). Gate, statement level: NOT YET THROUGH THE PROOF GATE 7, GENERAL 6, SPECIFIC 2.

**(a) Solvable now**

- [SPEC] **(a) Solvable now** (inputs on file; B3 answered): a1 the rows CEN-0009, CEN-0010 and the S016DQ bound at their edition-5 labels, every printed digit, by script (For Codex: data). a2 the gate table above, item by item. a3 the November verdicts at their words (mm1, ex1, wh1, cu1, ap1). a4 the words and labels (PORT 3, 4). a5 the positron reading by reading (3.10). a6 the block on established physics. a7 the Collapse's workings set aside (d1). a8 the family's table: Q, J, D, survival and k of e, μ, τ at full precision with labels, no relation imposed (For Codex: data). a9 the electron's lines on the lists of common specific cases (the author, 3 December 2026: "We can create a list of common, specific cases."), one sentence each, no number: exclusion of two electrons (EX-E11, `attr-exclusion`); its stability (`collapse-decay` 3.4); its charge on the lattice (`pattern-charge` 3.5); its spin on k = 1 (`pattern-spin`); the positron's equal store energies (AS-E02, `attr-antiparticle`); its fall at −C²∇ln f (`pattern-gravitational-coupling` 3.3, Document 6's). **Total: 9.**
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "in part". The surveys' views: A: cannot: the particle hold (A6); E: a construction of its own for each, in Lean; none exists. Documents stating what exists can be written now; D: everything must change; no reconstruction Lean.
- [PROOFS] 5 GENERAL statements proved with no independent review named for them (review owed): `cap_iff_remainder`, `doublet_rest_size`, `rest_size`, `signed_binding`, `unit_charge_size`.
- [PROOFS] 6 GENERAL statements with no section on a physics-proofs page (physics proof owed): `electric_energy_bound`, `cap_iff_remainder`, `doublet_rest_size`, `rest_size`, `signed_binding`, `unit_charge_size`.
- [PROOFS] 4 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `odds_eq_share_of_physical_volume`, `lepton_ratio`, `wave_exists_iff_wholeTurn`, `least_energy_whole_closed`.

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint:** A7, in full under "For the author"; none new. A11 and B3 are decided on file and not asked (above). **Total: 1.**
- [SPEC, read by program] it declares 1; it waits on A7 (= 04 A7 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 32)).
- [plan, by program] waits on: A7 (04 A7 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 32)) (its SPEC's list (b), with the join's waits that name an index id).
- [join, 4 December; superseded by its SPEC's list (b)] A6 (the particle hold) | a construction of its own, in Lean (none exists).

**(c) Lean proofs to write**

- [SPEC] **(c) Lean, in order** (cards): - c1 `electron_instance` (THE INSTANCE). In: `build_particle` after build-particle-overview c1 to c3 and the `december` freeze; W = the electron's tag (CEN-0009, constraint); the general per-space statements of 3.2 to 3.10 after quark-up c1 (GENERAL-MOVE). Out: the electron's Export (Forms, readings, verdicts, constants' state, reversal readings). Pseudo: (1) include `build_particle`; (2) substitute W; (3) call `electric_return` and `lattice_iff` at q = −1; (4) call `Images.spin_projection` at j = ½; (5) call `pattern-inertia`'s band test; (6) cite the four NO-READING certificates; (7) call `constants_procedure`; (8) the reversal readings (3.10). Test: imports only general files and Mathlib; docstring begins "Instance of"; the only `sorry` are `build_particle`'s named GAPs; axioms printed. Possible today: steps 3 to 6 on the census; not step 1. Freeze now: no (waits on those cards and on the author's yes by name, d2). Particles built from waves go against textbook physics: Codex may draft (CODEX_CLAUDE_DIVISION 4a), Claude checks. - c2 `electron_spin_coefficient`: k_e as the instance of `attr-magnetism`'s general statement of the source-dependent spin response on one doublet, for every arrangement of N sources (P8; written there, derivation first); then fix k_e on MG-D03 and test on a second electron reading (none named on file yet: correction 12). Touches general relativity (the one-place comparison of clocks and rulers between frames): Claude. To state. - c3 `charged_family` (general; T1 first): **held by `pattern-flavour`** (its card c3, moved there whole, every input, label, quotation and stop as written here: SERIES-ALIGN-2 item 7; `pattern-flavour` places the separation of the generations nowhere else); cited here for 3.11 and n4, and by the muon's and tau's SPECs there. Its statement, for the reader: for every electric reading m ≠ 0 and spin j, which Form data can differ among the admitted wholes with readings (m, j), and the rest energies they admit; fix on D_e, test on D_μ and D_τ. To state. - c4 WIDEN `signed_total_allows_pair_absence`: for every n, readings q : Fin n → ℝ and nonempty S with Σ_{j∈S} q_j = 0, occupying S and emptying it give one signed total. Holder: `object-collapse`, its card OC-2 `kept_totals_allow_absence` (queue O1), of which c4 is the instance with b the indicator of S (OC-2's test); the electron cites it. Freeze now: yes. **Total: 4.**
- [PROOFS] to state: `charged_family` (card c3 of `docs/pattern-flavour/SPEC.md`).
- [PROOFS] to state: `kept_totals_allow_absence` (card C2 of `docs/attr-antiparticle/SPEC.md`; card OC-2 of `docs/object-collapse/SPEC.md`).
- [PROOFS] to state: `stable_iff_no_separating_option` (card D-2 of `docs/collapse-decay/SPEC.md`).
- [join] Lean missing: a reconstruction for the particle, in Lean. [D, E]
- [files] Lean on file: read by program: 57 declarations named in its SPEC's gate tables are on file (48 of them census certificates); modules or files named and on file: CensusEd2, CensusEd3, InternalWaveSpeed; plan\PROOFS.json ties 15 rows to it at statement level (proved 9, reviewed 3, to state 3)
- [files] proof gate: read by program: its SPEC's gate tables give GENERAL 7, INSTANCE 4, SPECIFIC 2 (names on file with a verdict; TR\docs\particle-electron\SPEC.md); names in a gate-table row whose verdicts the program cannot assign one by one: TotalsKept.signed_total_allows_pair_absence; plan\PROOFS.json at statement level: GENERAL 6, NOT YET THROUGH THE PROOF GATE 7, SPECIFIC 2
- [join, 4 December] proof gate: never checked [D]

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by the author's word.** d1 The Collapse's workings. The author (1 December 2026): "We might want to put a note saying "How collapse works is out of scope of this document". Personally, I think this (explaining collapse) is where mysticism enters into the picture." So how a pair's content passes into light, and which outcome occurs, stop at registry 2.1; the totals kept stay. d2 Worked examples. The author (3 December 2026): "My expectation is we will ONLY include specific toy calculations of worked examples once the thoery is completed." c1's instance and SPEED-3's numbers wait for his yes by name. d3 The factor two is not imposed. The author (27 November 2026): "We can fix as long as there are parameters to fix. We can never have a rule. A rule means we don't understand something." and "I didn't make the rule. I never make rules. The observations above can be one of two things. 1. Constraints used to help us choose geomery, or 2. observations that can be used as anchors to fully numerically define the geometry." The offer made that day to impose g = 2 is set aside; k_e stays a coefficient to fix (c2). **Total: 3.**
- [SPEC, read by program] list (d): d1, d2, d3 (3 items; it declares 3).
- [holds, text match] The question was answered by v2.6.0 ("no new space shown to be needed"). "No message on file says in words that the hold is lifted." Later words act on particles: msg_847; msg_880 "make sure the rest of the observed particles (all particles in the SM + all particles found in particle accelerators fit the pattern)"; msg_914 "now that we have the particle reconstructions"; the index of 4 Dec lists items 41 to 51. (E's reading)

### `particle-photon` · The photon

*SPEC:* `docs/particle-photon/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 4 blockers (OBJ:COLLAPSE:COL-21, OBJ:COLLAPSE:M-10, OBJ:COLLAPSE:X-24, GAP-KEY:Q04:A4); through object-granularity, object-collapse.

*Proofs tied to it ([PROOFS]):* 27 at statement level (to state 3, proved 12, reviewed 12); 9 more at file level only (proved 9). Gate, statement level: GENERAL 18, NOT YET THROUGH THE PROOF GATE 6, INSTANCE 3.

**(a) Solvable now**

- [SPEC] **(a) Solvable now** (inputs on file): a1 the row CEN-0001 at edition 5's labels, every printed digit and the J source's premises, by script (For Codex: data). a2 the gate table above, item by item, with the docstrings "Instance of" it names (the Lean writer; Codex may do it). a3 the ph1 verdicts at their words with H1 to H3 and M1 to M5 (cited, never redone). a4 the observations of the page's §1 and III-36 read at their sources with every digit and printed uncertainty, each labelled constraint or anchor: C is AN-2's (exact, the SI), so Fizeau 1849 is history and a test; Millikan tests AN-1 (For Codex: sources and data). a5 freeze c2 and c3 (pure mathematics; Codex writes, Claude checks). a6 DERIVE-LIGHT-UNIT (T1, Claude: clock rates): 3.7 as far as the mathematics carries, the ratio along a ray and at one place by substitution, E = ωQ as G-c's instance on the class of quadratic Forms, the emitter's whole step (`object-granularity` 3.6) with X-2's inventory; where it stops, n2 stated exactly; then CHECK (T2). a7 the claim box, Sections 1, 2, 6 and the block on established physics (Claude). a8 the photon's lines on the list of common specific cases (the author, 3 December 2026: "We can create a list of common, specific cases."), one sentence each, no number: its empty stores (C2); momentum H/C (LI-1); light in a box (LI-3); the ray past a round star (Document 9); the shift between platforms (Document 6, 3.5 (iii)); its own antiparticle (`attr-antiparticle` E1); the two-photon array (E8); one unit in one arm (conditional, 3.9); the coincidence dip (c3); no pair from one photon in vacuum (C1 (iii)). a9 physics derivations for c2, c3 (Codex); LI-1's is `attr-amount-of-energy` a2's. a10 pictures P1 to P5 (Codex). **Total: 10.**
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "in part". The surveys' views: A: cannot: the particle hold (A6); E: a construction of its own for each, in Lean; none exists. Documents stating what exists can be written now; D: everything must change; no reconstruction Lean.
- [PROOFS] 7 GENERAL statements proved with no independent review named for them (review owed): `planck_fixes_scale`, `scale_closed_by_unmarked`, `photon_momentum`, `inertia_zero_iff`, `zero_of_energy_zero`, `electric_whole_turn`, `photon_empty`.
- [PROOFS] 10 GENERAL statements with no section on a physics-proofs page (physics proof owed): `light_signal_time`, `ray_frequency_from_crests`, `planck_fixes_scale`, `scale_closed_by_unmarked`, `photon_momentum`, `inertia_zero_iff`, `empty_signal`, `zero_of_energy_zero`, `electric_whole_turn`, `photon_empty`.
- [PROOFS] 3 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `roundStar_light_path`, `fibreData_not_implied`, `speed_not_forced`.

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint:** A4, in full under "For the author"; none new. A11 and B3 are decided on file (above); A9's words are applied (3.4). **Total: 1.**
- [SPEC, read by program] it declares 1; it waits on A4 (= 04 A4 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 22)).
- [plan, by program] waits on: A4 (04 A4 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 22)) (its SPEC's list (b), with the join's waits that name an index id).
- [join, 4 December; superseded by its SPEC's list (b)] A6 (the particle hold) | a construction of its own, in Lean (none exists).

**(c) Lean proofs to write**

- [SPEC] **(c) Lean, in order** (cards): - c1 `photon_instance` (THE INSTANCE). In: `build_particle` after build-particle-overview c1 to c3, the `december` freeze and H-1's external step; W = every light preparation (H = C‖P‖ > 0; CEN-0001, constraint); C2. Out: the photon's export (seven empty cells, the readings on M³ + M¹, the constants' state, the reversal reading). Pseudo: (1) include `build_particle`; (2) substitute W; (3) call C2, then the zero kernel per space (G-c and its instances); (4) call LI-1; (5) call c2 at the ray's direction; (6) call `light_path`; (7) call `constants_procedure` (no Form constant fixed); (8) call `Reversal.reverse` at the empty tuple. Test: imports only general files and Mathlib; docstring "Instance of"; the only `sorry` are `build_particle`'s named GAPs; axioms printed. Possible today: steps 3 (once C2 is proved), 4, 5, 6, 8; not step 1. Freeze now: no (waits on those cards and on the author's yes by name, d2). Particles built from waves go against textbook physics: Codex may draft (CODEX_CLAUDE_DIVISION 4a), Claude checks. - c2 `transverse_plane` (GENERAL; pure mathematics: Codex). In: a unit n in a three-dimensional real inner-product space; a right-handed pair e₁, e₂ across n; α ∈ ℝ; σ = ±1. Out: Π_n symmetric, idempotent, Π_n n = 0, rank 2; R_n(α)e_σ = e^{−iσα}e_σ; R_n(2π) the identity on the plane; (b₊, b₋) ↦ b₊e₊ + b₋e₋ one to one and onto. Pseudo: Mathlib's orthogonal projection onto (ℝn)ᗮ; the rotation in the basis (e₁, e₂, n); complexify; the inverse by inner products with e₊, e₋. Test: three standard axioms; the doublet's 4π as contrast only. G2: none on file (catalog searched "projector onto the plane across a direction has rank two and a circular vector returns after one full turn"; nearest: `Receivers.empty_signal`, `Bridge.fibreData_not_implied`, `Trips.electric_whole_turn`: none states it). Freeze: yes. - c3 `direction_free_pair_even` (GENERAL; pure mathematics: Codex; held here on `attr-exclusion` 3.6's routing). In: T on unit vectors of ℝ³, values 3×3 complex arrays, T(n)n = 0 = nᵀT(n), T(Rn) = RT(n)Rᵀ for every R ∈ SO(3). Out: T(n) = a(I − nnᵀ) + d[n]ₓ, a, d constants; T(−n)ᵀ = T(n); without transversality c·nnᵀ is added, still even. Pseudo: (1) at n = e₃ call `rotation_invariant_arrays` on the transverse block; (2) every n by equivariance; (3) transpose and reverse: I − nnᵀ symmetric and even, [n]ₓ odd twice. Test: the check's G8 to G11 as a member, not a worked example. G2: catalog searched "pair of transverse vectors invariant under every rotation is symmetric under exchange"; nearest: `Quarks.Up.Colour.Lemma.neutral_pair_symmetric`, `Clock.clock_response_symmetric`, POSITRONIUM_QED_CHECK §B4: none states it. Freeze: yes. **Total: 3.**
- [PROOFS] to state: `co_moving_stores_empty` (card C2 of `docs/attr-amount-of-energy/SPEC.md`).
- [PROOFS] to state: `existing_readings_carry_iff` (card C5 of `docs/attr-standing-waves/SPEC.md`).
- [PROOFS] to state: `holders_inventory_across_collapses` (card X-2 of `docs/force-carrying-excitation/SPEC.md`).
- [join] Lean missing: a reconstruction for the particle, in Lean. [D, E]
- [files] Lean on file: read by program: 137 declarations named in its SPEC's gate tables are on file (24 of them census certificates); modules or files named and on file: Census, CensusEd2, CensusEd3, RestEnergy.lean, TwoPhotonParity; plan\PROOFS.json ties 27 rows to it at statement level (proved 12, reviewed 12, to state 3); 9 more at file level only
- [files] proof gate: read by program: its SPEC's gate tables give GENERAL 9, INSTANCE 7 (names on file with a verdict; TR\docs\particle-photon\SPEC.md); names in a gate-table row whose verdicts the program cannot assign one by one: light_path, free_path, light_signal_time, ray_frequency_from_crests, own_length_surface_of_every_observer, registration_edge_of_every_observer, merge_of_own_surfaces, roundStar_light_path; plan\PROOFS.json at statement level: GENERAL 18, INSTANCE 3, NOT YET THROUGH THE PROOF GATE 6
- [join, 4 December] proof gate: never checked [D]

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by the author's word.** d1 The Collapse's workings. The author (1 December 2026): "We might want to put a note saying "How collapse works is out of scope of this document". Personally, I think this (explaining collapse) is where mysticism enters into the picture." So how a pair's or an emitter's content passes into light, and which arm is taken, stop at registry 2.1 (COL-25); the totals kept stay. d2 Worked examples. The author (3 December 2026): "My expectation is we will ONLY include specific toy calculations of worked examples once the thoery is completed." The page's 589 nm values, its bending series, III-57's cross-section ratios and c1's instance wait for his yes by name. d3 The first paper. The author (25 November 2026): "Ignore paper number 1." Its Photon Thought Experiment and the page "The Photon and the End of the Rainbow" (flagged by SP-2 as possibly descending from it) are not sources; the page's subject is Document 10's (`02a_MISSING_AND_SECONDARY.md`). The author's words of those weeks stay hints (3.6). d4 No transverse restriction imposed. The author (27 November 2026): "We can fix as long as there are parameters to fix. We can never have a rule. A rule means we don't understand something." and "The observations above can be one of two things. 1. Constraints used to help us choose geomery, or 2. observations that can be used as anchors to fully numerically define the geometry." The draft's eleven offers to adopt (ph1 H2, among them PH-P07 and PH-P08) left before publication (the published page has none); this document keeps it so: PH-P07 and PH-P08 stay a constraint and n1, never a law adopted. **Total: 4.**
- [SPEC, read by program] list (d): d1, d2, d3, d4 (4 items; it declares 4).
- [holds, text match] The question was answered by v2.6.0 ("no new space shown to be needed"). "No message on file says in words that the hold is lifted." Later words act on particles: msg_847; msg_880 "make sure the rest of the observed particles (all particles in the SM + all particles found in particle accelerators fit the pattern)"; msg_914 "now that we have the particle reconstructions"; the index of 4 Dec lists items 41 to 51. (E's reading)

### `particle-muon` · The muon

*SPEC:* `docs/particle-muon/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 1 blocker (GAP-KEY:Q04:A7); through collapse-decay, pattern-charge, pattern-flavour, particle-electron.

*Proofs tied to it ([PROOFS]):* 14 at statement level (to state 5, proved 8, reviewed 1); 0 more at file level only (none). Gate, statement level: NOT YET THROUGH THE PROOF GATE 10, GENERAL 4.

**(a) Solvable now**

- [SPEC] **(a) Solvable now** (inputs on file; B3 answered): a1 (For Codex: data) CEN-0011, CEN-0012 at their edition-5 labels by script; every muon line used here read again on the listing's PDF (`census-ed2\raw\rpp2026-list-muon.pdf`), since the extracted text offsets columns (the family-labelled limits, the comments of the lifetime and anomaly rows, BARDIN 84's sign column, note 2's "127 ppm" beside 1.48 on 11659207.05 in units of 10⁻¹⁰). Read by DATA-2 (5 December 2026): M7, M15, M23, M24 applied at 3.6 and 3.8 (queue DA1). a2 (For Codex: sources) at the source, every printed digit and uncertainty: Bailey et al. 1977 (the two ring means, γ and its reduction), Rossi and Hall 1941, the J sources the census did not reach (Garwin et al. 1957; Hughes et al. 1960), AGUILLARD 25's R and its reduction's inputs; QED-reduced values as "OBSERVED through a QED model"; TISHCHENKO 13's kind of uncertainty is `lib-anchors` a1. a3 the gate table above, item by item. a4 the November verdicts at their words (mm1, ex1, wh1, cu1, ap1, as `particle-electron` a3). a5 the words and labels (PORT 3, 4). a6 μ⁺ and μ⁻ reading by reading (3.10). a7 (Claude: E2 touches general relativity) the block on established physics. a8 the muon's lines on the lists of common specific cases (the author, 3 December 2026: "We can create a list of common, specific cases."), one sentence each, no number: the stopped muon (already on `collapse-decay`'s a4, cited); the stored and the cosmic-ray muon (D-5); the negative muon in material (3.3 over every body); its channels (D-8); exclusion of two muons (EX-E11); its charge on the lattice (`pattern-charge` 3.5); its fall at −C²∇ln f (`pattern-gravitational-coupling` 3.3). a9 the Collapse's workings set aside (d1). **Total: 9.**
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "in part". The surveys' views: A: cannot: the particle hold (A6); E: a construction of its own for each, in Lean; none exists. Documents stating what exists can be written now; D: everything must change; no reconstruction Lean.
- [PROOFS] 3 GENERAL statements proved with no independent review named for them (review owed): `held_out_roots`, `cap_iff_remainder`, `unit_charge_size`.
- [PROOFS] 4 GENERAL statements with no section on a physics-proofs page (physics proof owed): `electric_energy_bound`, `held_out_roots`, `cap_iff_remainder`, `unit_charge_size`.
- [PROOFS] 5 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `held_out_values`, `lepton_ratio`, `pion_reconstruction`, `wave_exists_iff_wholeTurn`, `least_energy_whole_closed`.

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint:** A7, in full under "For the author"; none new. A9, A11 and B3 are decided on file and not asked (wave file, sections "Added 21:12", "Added 21:24"; msg_1427, msg_1428). **Total: 1.**
- [SPEC, read by program] it declares 1; it waits on A7 (= 04 A7 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 32)).
- [plan, by program] waits on: A7 (04 A7 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 32)) (its SPEC's list (b), with the join's waits that name an index id).
- [join, 4 December; superseded by its SPEC's list (b)] A6 (the particle hold) | a construction of its own, in Lean (none exists).

**(c) Lean proofs to write**

- [SPEC] **(c) Lean, in order** (cards): - c1 `muon_instance` (THE INSTANCE). In: `build_particle` after build-particle-overview c1 to c3 and the `december` freeze; W = the muon's tag (CEN-0011, constraint); the general per-space statements `particle-electron` c1 calls. Out: the muon's Export (Forms, readings, verdicts, constants' state, reversal readings, the place of TM-10). Pseudo: the electron's steps (1) to (8) with q = −1, j = ½ (on the IMPORT assignment) and the band of 3.4; (9) call `poisson_epochs` and `rate_anchor` at TM-10's anchor (`collapse-decay`, `lib-anchors` MU), no new proof. Test, possible today (steps 3 to 6 on the census), freeze (no: waits on those cards and the author's yes by name, d2) and who drafts (Codex under 4a, Claude checks): as the electron's c1. - c2 `muon_spin_coefficient`: k_μ as the instance of `attr-magnetism`'s general statement of the source-dependent spin response (P8, M3 (ii), for every arrangement of N sources), the same statement as `particle-electron` c2: two instances, one statement. Steps: the ring's reading as M3 (ii)'s instance in the ring's setting; that k_μ − 1 equals the listing's (g−2)/2 on M3 (iii)'s pure-B case with 3.3's ω_c is a substitution T1 checks, with every term the reduction removes named IMPORT; then fix k_μ on one reading and test on another of a different kind (none named on file: BNL's and FNAL's rings are one kind). Touches general relativity (the spin read in motion; the one-place comparison of clocks and rulers between frames): Claude. To state. - c3 `charged_family` (general; T1 first): **held by `pattern-flavour`** (its card c3, SERIES-ALIGN-2 item 7); cited here for 3.12 and m4, never restated. D_μ is the first test it names. - c4 `survival_read_by_observer` (D-5): **held by `collapse-decay`** (Claude, after its a2); the ring and the cosmic-ray muons are instances (a8), no card here. **Total: 4** (two here, both instances; two cited at their holders).
- [PROOFS] to state: `channel_shares` (card D-8 of `docs/collapse-decay/SPEC.md`).
- [PROOFS] to state: `charged_family` (card c3 of `docs/pattern-flavour/SPEC.md`).
- [PROOFS] to state: `decay_totals_of_conservation` (card D-6 of `docs/collapse-decay/SPEC.md`).
- [PROOFS] to state: `survival_product` (card D-1 of `docs/collapse-decay/SPEC.md`).
- [PROOFS] to state: `survival_read_by_observer` (card D-5 of `docs/collapse-decay/SPEC.md`).
- [join] Lean missing: a reconstruction for the particle, in Lean. [D, E]
- [files] Lean on file: read by program: 55 declarations named in its SPEC's gate tables are on file (48 of them census certificates); modules or files named and on file: Census, CensusEd2, CensusEd3, InternalWaveSpeed; plan\PROOFS.json ties 14 rows to it at statement level (proved 8, reviewed 1, to state 5)
- [files] proof gate: read by program: its SPEC's gate tables give GENERAL 1, INSTANCE 7, SPECIFIC 2 (names on file with a verdict; TR\docs\particle-muon\SPEC.md); plan\PROOFS.json at statement level: GENERAL 4, NOT YET THROUGH THE PROOF GATE 10
- [join, 4 December] proof gate: never checked [D]

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by the author's word.** d1 The Collapse's workings: which channel a decay takes and how the daughters are assembled stop at registry 2.1. The author (1 December 2026): "We might want to put a note saying "How collapse works is out of scope of this document"." The totals kept stay. d2 Worked examples. The author (3 December 2026): "My expectation is we will ONLY include specific toy calculations of worked examples once the thoery is completed." So c1's instance, the ring comparison of 3.9, the Decay page's cosmic-ray survival with illustrative inputs, III-leptons' two detector targets for μ⁺ → e⁺γ and SPEED-3's muon size wait for his yes by name. d3 No factor imposed on k_μ. The author (27 November 2026): "We can fix as long as there are parameters to fix. We can never have a rule. A rule means we don't understand something." k_μ stays a coefficient to fix (c2). d4 The weak mechanism. The author (30 November 2026), "yes", to "(a) The weak force (Part F) waits until both gravity and the strong force are finished. I recommend yes." No decay strength is fixed here; the decay parameters and channel shares stay constraints. **Total: 4.**
- [SPEC, read by program] list (d): d1, d2, d3, d4 (4 items; it declares 4).
- [holds, text match] The question was answered by v2.6.0 ("no new space shown to be needed"). "No message on file says in words that the hold is lifted." Later words act on particles: msg_847; msg_880 "make sure the rest of the observed particles (all particles in the SM + all particles found in particle accelerators fit the pattern)"; msg_914 "now that we have the particle reconstructions"; the index of 4 Dec lists items 41 to 51. (E's reading)

### `particle-tau` · The tau

*SPEC:* `docs/particle-tau/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 1 blocker (GAP-KEY:Q04:A7); through collapse-decay, pattern-charge, pattern-flavour, particle-electron, particle-muon-neutrino.

*Proofs tied to it ([PROOFS]):* 14 at statement level (to state 6, proved 7, reviewed 1); 0 more at file level only (none). Gate, statement level: NOT YET THROUGH THE PROOF GATE 10, GENERAL 4.

**(a) Solvable now**

- [SPEC] **(a) Solvable now** (inputs on file; B3 answered): a1 (data; Codex is out until 10 December, so a Claude data agent) CEN-0013, CEN-0014 at their edition-5 labels by script; every tau line used here read again on the listing's PDF (`census-ed2\raw\rpp2026-list-tau.pdf`): its text layer, with and without layout, shifts the document-ID column one row against the values in the rest-energy and mean-life tables and scatters the decay-mode table; the violating-mode limits and S044CTT/CTN read there. a2 (sources, at the source, every printed digit and uncertainty) BELOUS 14 (Phys. Rev. Lett. 112, 031801, III-34's link): its reduction of flight lengths to the own clock, its momentum spectra, any mean for each sign; BELOUS 07's and AUBERT 09AK's sign-resolved rest energies; the threshold readings' cross-section models (ABLIKIM 14D, ANASHIN 23A, BAI 96); BRANDELIK 78 (pointlike spin 0 or spin 1: queue DA2), FELDMAN 78 and KIRKBY 79 (J = 3/2); AAD 25BB's reduction; values with a comparison theory inside labelled "OBSERVED through a model". a3 the gate table above, item by item. a4 the November verdicts at their words (mm1, ex1, wh1, cu1, ap1, as `particle-electron` a3). a5 the words and labels (PORT 3, 4). a6 τ⁺ and τ⁻ reading by reading, U3 applied (3.12). a7 (Claude: E2 touches general relativity) the block on established physics. a8 the tau's lines on the lists of common specific cases (the author, 3 December 2026: "We can create a list of common, specific cases."), one sentence each, no number: the tau in flight (D-5); its channels (D-8, D-6); the hadronic options open to the tau and closed to the muon (3.9, A3.1); each hadron daughter tested on its own (`geometry-baryon-constraints` 3.2); the strange channels (C-4); exclusion of two taus (EX-E11); its charge on the lattice (`pattern-charge` 3.5); its fall at −C²∇ln f (`pattern-gravitational-coupling` 3.3; no tau fall observation on file, its 2.6). a9 the Collapse's workings set aside (d1). **Total: 9.**
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "in part". The surveys' views: A: cannot: the particle hold (A6); E: a construction of its own for each, in Lean; none exists. Documents stating what exists can be written now; D: everything must change; no reconstruction Lean.
- [PROOFS] 3 GENERAL statements proved with no independent review named for them (review owed): `held_out_roots`, `cap_iff_remainder`, `unit_charge_size`.
- [PROOFS] 4 GENERAL statements with no section on a physics-proofs page (physics proof owed): `electric_energy_bound`, `held_out_roots`, `cap_iff_remainder`, `unit_charge_size`.
- [PROOFS] 4 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `held_out_values`, `lepton_ratio`, `wave_exists_iff_wholeTurn`, `least_energy_whole_closed`.

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint:** A7, in full under "For the author"; none new. A9, A11 and B3 are decided on file and not asked (wave file, sections "Added 21:12", "Added 21:24"; msg_1427, msg_1428). **Total: 1.**
- [SPEC, read by program] it declares 1; it waits on A7 (= 04 A7 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 32)).
- [plan, by program] waits on: A7 (04 A7 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 32)) (its SPEC's list (b), with the join's waits that name an index id).
- [join, 4 December; superseded by its SPEC's list (b)] A6 (the particle hold) | a construction of its own, in Lean (none exists).

**(c) Lean proofs to write**

- [SPEC] **(c) Lean, in order** (cards): - c1 `tau_instance` (THE INSTANCE). In: `build_particle` after build-particle-overview c1 to c3 and the `december` freeze; W = the tau's tag (CEN-0013, constraint); the general per-space statements `particle-electron` c1 calls. Out: the tau's Export (Forms, readings, verdicts, constants' state, reversal readings). Pseudo: the electron's steps (1) to (8) with q = −1, j = ½ and the band of 3.4; (9) the Collapse's constant: λ_τ NOT FIXED (3.8); `rate_anchor` is called only once a single-sign mean is on file (a2) and H1 has placed its row; no new proof. Test, possible today (steps 3 to 6 on the census), freeze (no: waits on those cards and the author's yes by name, d2): as the electron's c1. Who drafts: Codex under 4a, Claude checks; while Codex is out (to 10 December), Claude drafts and another Claude agent checks. - c2 `charged_family` (general; T1 first): **held by `pattern-flavour`** (its card c3), cited here for 3.14 and t4, never restated. D_τ is its second test. - c3 `survival_read_by_observer` (D-5): **held by `collapse-decay`** (Claude, after its a2); every listed tau mean is an instance (a8), no card here. - c4 `decay_totals_of_conservation` (D-6) with `history_total_kept` (C1): **held by `collapse-decay` and `geometry-baryon-constraints`** (one file, SERIES-ALIGN-2 item 12); the hadronic channels are instances, the 144 mode certificates their constraint checks, no card here. No spin-coefficient card: k_τ is the third instance of the statement `particle-electron` c2 and `particle-muon` c2 state; with no fixing reading on file, a card would leave no claim unproved without it (G7). **Total: 4** (one here, an instance; three cited at their holders).
- [PROOFS] to state: `channel_shares` (card D-8 of `docs/collapse-decay/SPEC.md`).
- [PROOFS] to state: `charged_family` (card c3 of `docs/pattern-flavour/SPEC.md`).
- [PROOFS] to state: `decay_totals_of_conservation` (card D-6 of `docs/collapse-decay/SPEC.md`).
- [PROOFS] to state: `history_total_kept` (card C1 of `docs/geometry-baryon-constraints/SPEC.md`).
- [PROOFS] to state: `survival_product` (card D-1 of `docs/collapse-decay/SPEC.md`).
- [PROOFS] to state: `survival_read_by_observer` (card D-5 of `docs/collapse-decay/SPEC.md`).
- [join] Lean missing: a reconstruction for the particle, in Lean. [D, E]
- [files] Lean on file: read by program: 202 declarations named in its SPEC's gate tables are on file (48 of them census certificates); modules or files named and on file: Census, CensusEd2, CensusEd3, InternalWaveSpeed; plan\PROOFS.json ties 14 rows to it at statement level (proved 7, reviewed 1, to state 6)
- [files] proof gate: read by program: its SPEC's gate tables give GENERAL 1, INSTANCE 9, SPECIFIC 4 (names on file with a verdict; TR\docs\particle-tau\SPEC.md); plan\PROOFS.json at statement level: GENERAL 4, NOT YET THROUGH THE PROOF GATE 10
- [join, 4 December] proof gate: never checked [D]

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by the author's word.** d1 The Collapse's workings: which channel a decay takes and how the daughters, hadrons included, are assembled stop at registry 2.1. The author (1 December 2026): "We might want to put a note saying "How collapse works is out of scope of this document"." The totals kept stay. d2 Worked examples. The author (3 December 2026): "My expectation is we will ONLY include specific toy calculations of worked examples once the thoery is completed." So c1's instance, SPEED-3's tau size, III-46's illustrative tau kinematics (W = 5, W_h = 2, d_ν = 1) and the held-out root of `Numerics` wait for his yes by name. d3 No factor imposed on k_τ. The author (27 November 2026): "We can fix as long as there are parameters to fix. We can never have a rule. A rule means we don't understand something." k_τ stays a coefficient to fix. d4 The weak mechanism. The author (30 November 2026), "yes", to "(a) The weak force (Part F) waits until both gravity and the strong force are finished. I recommend yes." No decay strength is fixed here; the decay parameters and channel shares stay constraints. **Total: 4.**
- [SPEC, read by program] list (d): d1, d2, d3, d4 (4 items; it declares 4).
- [holds, text match] The question was answered by v2.6.0 ("no new space shown to be needed"). "No message on file says in words that the hold is lifted." Later words act on particles: msg_847; msg_880 "make sure the rest of the observed particles (all particles in the SM + all particles found in particle accelerators fit the pattern)"; msg_914 "now that we have the particle reconstructions"; the index of 4 Dec lists items 41 to 51. (E's reading)

### `particle-electron-neutrino` · The electron neutrino

*SPEC:* `docs/particle-electron-neutrino/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 1 blocker (GAP-KEY:Q04:A7); through space-flavour, attr-handedness, collapse-decay, pattern-flavour, particle-electron.

*Proofs tied to it ([PROOFS]):* 21 at statement level (to state 4, proved 17); 0 more at file level only (none). Gate, statement level: SPECIFIC 9, NOT YET THROUGH THE PROOF GATE 6, GENERAL 6.

**(a) Solvable now**

- [SPEC] **(a) Solvable now** (inputs on file; B3 answered): a1 (data; Codex is out until 10 December: a Claude data agent) CEN-0015, CEN-0016 at their edition-5 labels by script; every S066, S067 and S007 value used here read again in the frozen database extraction and, for S066, on the listing's PDF (its extracted text pairs values with the wrong rows, e.g. in the charge table), with the SN 1987A rows. a2 (sources, at the source, every printed digit and uncertainty) Goldhaber 1958 (on file), AKER 2025A, ALPERT 2025, ABDUL-KARIM 2025, CAPRINI 2005, GERDA 2020, Daya Bay 2012, T2K 2014, KamLAND: joined with `attr-mixing` a5, not run twice; reductions through a model labelled "OBSERVED through" that model. a3 the gate table above, item by item. a4 the November verdicts at their words (cp1, wh1, ap1, as above). a5 (Claude, T1: Part I's clock) DERIVE-NU-CLOCK: c2, then c3's chain with every premise labelled, general over every whole whose reading changes in flight (the three tags are instances), ending where each stops. a6 the words and labels (PORT 3, 4). a7 (Claude: E2 touches general relativity) the block on established physics. a8 the tag's lines on the lists of common specific cases (the author, 3 December 2026: "We can create a list of common, specific cases."), one sentence each, no number: the reactor ν̄_e disappearance (`attr-mixing` 3.1, 3.3); the solar ν_e (3.1 with v5); the tritium endpoint (3.4's model chain); Goldhaber's helicity (`attr-handedness` 3.8); its charge on the lattice (`pattern-charge` 3.3); its fall (Document 6 3.5). a9 the Collapse's workings set aside (d1). **Total: 9.**
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "in part". The surveys' views: A: cannot: the particle hold (A6); E: a construction of its own for each, in Lean; none exists. Documents stating what exists can be written now; D: everything must change; no reconstruction Lean.
- [PROOFS] 6 GENERAL statements proved with no independent review named for them (review owed): `carried_flavour_clock`, `flavour_period_iff`, `flight_inverse`, `flight_phase`, `single_line_constant`, `neutrino_effective`.
- [PROOFS] 6 GENERAL statements with no section on a physics-proofs page (physics proof owed): `carried_flavour_clock`, `flavour_period_iff`, `flight_inverse`, `flight_phase`, `single_line_constant`, `neutrino_effective`.
- [PROOFS] 2 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `odds_eq_share_of_physical_volume`, `wave_exists_iff_wholeTurn`.

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint:** A7, in full under "For the author"; none new. A9, A11 and B3 are decided on file and not asked (wave file, "Added 21:12", "Added 21:24"; msg_1427, msg_1428). The neutrino tag is decided as a method (the author, 30 November 2026: "We don't get to make this decision. It's what the math and observations tell us."): v6 is a task. **Total: 1.**
- [SPEC, read by program] it declares 1; it waits on A7 (= 04 A7 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 32)).
- [plan, by program] waits on: A7 (04 A7 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 32)) (its SPEC's list (b), with the join's waits that name an index id).
- [join, 4 December; superseded by its SPEC's list (b)] A6 (the particle hold) | a construction of its own, in Lean (none exists).

**(c) Lean proofs to write**

- [SPEC] **(c) Lean, in order** (cards): - c1 `electron_neutrino_instance` (THE INSTANCE). In: `build_particle` after build-particle-overview c1 to c3, P1's export on M³ + M¹ and the `december` freeze; W = the ν_e tag (CEN-0015, constraint); the general statements of 3.2 to 3.10. Out: the tag's Export (Forms, readings, verdicts, constants' state, reversal readings, readings on M³ + M¹). Pseudo: the electron's steps (1) to (8) at q = 0 (with `only_zero_under_one_step`) and j = ½ (IMPORT assignment), the inertia cell NO-READING; (9) call `flight_phase` and c2 for the readings on M³ + M¹, under MX-P05, MX-P06 as named hypotheses. Test: imports only general files and Mathlib; docstring "Instance of"; the only `sorry` are `build_particle`'s named GAPs. Possible today: steps 3, 4, 6. Freeze: no (waits on those cards and on the author's yes by name, d2). Particles built from waves go against textbook physics: Claude drafts (Codex out until 10 December; then CODEX_CLAUDE_DIVISION 4a), Claude checks. - c2 `flavour_phase_read_by_observer` (general; **held by `space-flavour`**, its card c5 beside c4, 3.11: SERIES-ALIGN-5, queue NE2; cited here with its statement as written). In: every path with f > 0 and \|u\| < C; `moving_observer_reads`; the carried branch of 3.11 (iii) with MX-P05 and MX-P06 as named hypotheses. Out: ΔΦ_d(t) = dω₁ τ(t), τ(t) = ∫₀ᵗ f/γ dt′; at f = 1 and constant u, `flight_phase`. Pseudo: (1) call `moving_observer_reads`; (2) the own time as the integral (DEFINITION, as D-5's step 2); (3) call `flight_phase`. Test: f = 1, constant u. Touches general relativity (the clock along a path): Claude. If a5 finds it a substitution, no new proof (G2). To state. - c3 `opposite_bin_of_changing_tag` (a call chain, no new proof; **held by `attr-handedness`**, its card C10 beside 3.8: SERIES-ALIGN-5, queue NE3; cited here with its statement as written). In: a whole whose reading changes in flight (OBSERVED for the tags); 3.11 (iii) with MX-P05, MX-P06; P15(c) UNTRACED. Out: its opposite-helicity share on the s = −1 branch is > 0 at every finite H. Pseudo: 3.11 (iii) → E_* > 0; C5 (iv); `mirror_contrast`. Test: E_* = 0 is outside 3.4's class (no moving packet, 3.8). Claude (its first link is Part I's clock). After c2. - c4 `charged_family` (general; T1 first): **held by `pattern-flavour`**, cited for 3.12, never restated; its class, widened to every m (queue NE1), takes in the neutral tags. - c5 `survival_read_by_observer` (D-5): **held by `collapse-decay`**; a tag's survival read in motion is an instance, no card here. **Total: 5** (one here, the instance; four cited at their holders: c2, c3 and c4 by queue NE1 to NE3, c5 at `collapse-decay`).
- [PROOFS] to state: `charged_family` (card c3 of `docs/pattern-flavour/SPEC.md`).
- [PROOFS] to state: `flavour_phase_read_by_observer` (card c5 of `docs/space-flavour/SPEC.md`).
- [PROOFS] to state: `opposite_bin_of_changing_tag` (card C10 of `docs/attr-handedness/SPEC.md`).
- [PROOFS] to state: `survival_read_by_observer` (card D-5 of `docs/collapse-decay/SPEC.md`).
- [join] Lean missing: a reconstruction for the particle, in Lean. [D, E]
- [files] Lean on file: read by program: 76 declarations named in its SPEC's gate tables are on file (48 of them census certificates); modules or files named and on file: Census, CensusEd2, CensusEd3, PairsEd3; plan\PROOFS.json ties 21 rows to it at statement level (proved 17, to state 4)
- [files] proof gate: read by program: its SPEC's gate tables give GENERAL 9, INSTANCE 10, SPECIFIC 11 (names on file with a verdict; TR\docs\particle-electron-neutrino\SPEC.md); plan\PROOFS.json at statement level: GENERAL 6, NOT YET THROUGH THE PROOF GATE 6, SPECIFIC 9
- [join, 4 December] proof gate: never checked [D]

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by the author's word.** d1 The Collapse's workings: which outcome a source or a detector registers, and how the daughters are assembled, stop at registry 2.1. The author (1 December 2026): "We might want to put a note saying "How collapse works is out of scope of this document"." The totals kept stay. d2 Worked examples. The author (3 December 2026): "My expectation is we will ONLY include specific toy calculations of worked examples once the thoery is completed." So c1's instance, SPEED-3's neutrino floor at U = 0.45 eV, III-49's shares at β = 0.6, III-50's phases at H = 2 and 4, III-51's detector matrices, III-52's threshold 11/4 and III-53's GERDA prefactor wait for his yes by name. d3 The weak mechanism. The author (30 November 2026), "yes", to "(a) The weak force (Part F) waits until both gravity and the strong force are finished. I recommend yes." No transition strength is fixed here; the beta spectrum's form, the mixing angles and δ stay constraints (`unify-weak`: "no reduction on file"). d4 Approximations. The author (3 December 2026): "We need to remove them because I can't think of a valid reason to use an approximation." (III-50's high-energy expansion; the listing's "approximately 50 meV" is its own). **Total: 4.**
- [SPEC, read by program] list (d): d1, d2, d3, d4 (4 items; it declares 4).
- [holds, text match] The question was answered by v2.6.0 ("no new space shown to be needed"). "No message on file says in words that the hold is lifted." Later words act on particles: msg_847; msg_880 "make sure the rest of the observed particles (all particles in the SM + all particles found in particle accelerators fit the pattern)"; msg_914 "now that we have the particle reconstructions"; the index of 4 Dec lists items 41 to 51. (E's reading)

### `particle-muon-neutrino` · The muon neutrino

*SPEC:* `docs/particle-muon-neutrino/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 1 blocker (GAP-KEY:Q04:A7).

*Proofs tied to it ([PROOFS]):* 4 at statement level (to state 4); 0 more at file level only (none). Gate, statement level: NOT YET THROUGH THE PROOF GATE 4.

**(a) Solvable now**

- [SPEC] **(a) Solvable now:** a1 (data; a Claude data agent until 10 December) CEN-0017, CEN-0018 at their edition-5 labels by script; every S066, S067 and S008 value used here read again at the frozen extraction and at the PDFs (S066: its text layer misplaces rows, so each row is read on the page; S067: its PDF is not on file, SERIES_ALIGN_5_QUEUE's data task); joined with EN a1. a2 (sources at the source, every printed digit and uncertainty) ASSAMAGAN 1996, DAUM 2019 and JECKELMANN 1994 (the pion listing's notes), MICHAEL 2006, AHN 2006A, ASHIE 2005, ABE 2023D, ADAMSON 2012B, AUERBACH 2001, RAFFELT 1999; joined with EN a2. a3 the gate list above, item by item. a4 the words and labels (PORT 3, 4). a5 (Claude: E2 touches general relativity) the block on established physics. a6 the tag's lines on the lists of common specific cases, one sentence each, no number: the pion's two-body bound and its joint constraint with D_π± (EN 3.4 with III-53's form); the accelerator disappearance (`attr-mixing` 3.1); the up-going atmospheric phase (c2); its charge on the lattice (`pattern-charge` 3.3). a7 the Collapse's workings set aside (d1). **Total: 7.**
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "in part". The surveys' views: A: cannot: the particle hold (A6); E: a construction of its own for each, in Lean; none exists. Documents stating what exists can be written now; D: everything must change; no reconstruction Lean.

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint:** A7, in full under "For the author", already asked; none new. A9, A11 and B3 are decided on file (EN (b)). **Total: 1.**
- [SPEC, read by program] it declares 1; it waits on A7 (= 04 A7 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 32)).
- [plan, by program] waits on: A7 (04 A7 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 32)) (its SPEC's list (b), with the join's waits that name an index id).
- [join, 4 December; superseded by its SPEC's list (b)] A6 (the particle hold) | a construction of its own, in Lean (none exists).

**(c) Lean proofs to write**

- [SPEC] **(c) Lean, in order:** c1 `muon_neutrino_instance` (THE INSTANCE): EN's card c1 at W = the ν_μ tag (CEN-0017), the same steps, inputs and test; possible today: steps 3, 4, 6; freeze: no (waits on `build_particle` and on the author's yes by name, d2); Claude drafts and checks (particles built from waves go against textbook physics). c2 `flavour_phase_read_by_observer` (held at `space-flavour` 3.11, NE2), c3 the opposite-bin chain (held at `attr-handedness` 3.8, NE3), c4 `charged_family` (held at `pattern-flavour`, widened, NE1), c5 `survival_read_by_observer` (`collapse-decay` D-5): cited, no card here. **Total: 5** (one here, four at their holders).
- [PROOFS] to state: `charged_family` (card c3 of `docs/pattern-flavour/SPEC.md`).
- [PROOFS] to state: `flavour_phase_read_by_observer` (card c5 of `docs/space-flavour/SPEC.md`).
- [PROOFS] to state: `history_total_kept` (card C1 of `docs/geometry-baryon-constraints/SPEC.md`).
- [PROOFS] to state: `survival_read_by_observer` (card D-5 of `docs/collapse-decay/SPEC.md`).
- [join] Lean missing: a reconstruction for the particle, in Lean. [D, E]
- [files] Lean on file: read by program: plan\PROOFS.json ties 4 rows to it at statement level (to state 4)
- [files] proof gate: read by program: plan\PROOFS.json at statement level: NOT YET THROUGH THE PROOF GATE 4
- [join, 4 December] proof gate: never checked [D]

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by the author's word:** EN d1 to d4, the same words and dates. In d2 for this tag: the two-body evaluation of S066MNM from D_π±, D_μ and the μ⁺ momentum, and III-52's threshold for an outgoing μ⁻ on a named target. **Total: 4.**
- [SPEC, read by program] no item of list (d) read: line 58: no item labelled dN (it cites a range of items, "d1 to d4", written in another list); it declares 4, and its words cut at ';' outside brackets give 1 parts. Its words are still read for the ids it sets aside.
- [holds, text match] The question was answered by v2.6.0 ("no new space shown to be needed"). "No message on file says in words that the hold is lifted." Later words act on particles: msg_847; msg_880 "make sure the rest of the observed particles (all particles in the SM + all particles found in particle accelerators fit the pattern)"; msg_914 "now that we have the particle reconstructions"; the index of 4 Dec lists items 41 to 51. (E's reading)

### `particle-tau-neutrino` · The tau neutrino

*SPEC:* `docs/particle-tau-neutrino/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 1 blocker (GAP-KEY:Q04:A7); through particle-tau.

*Proofs tied to it ([PROOFS]):* 3 at statement level (to state 3); 0 more at file level only (none). Gate, statement level: NOT YET THROUGH THE PROOF GATE 3.

**(a) Solvable now**

- [SPEC] **(a) Solvable now:** a1 (data; a Claude data agent until 10 December) CEN-0019, CEN-0020 at their edition-5 labels by script; every S066 and S067 value used here read again at the frozen extraction and at the PDFs (S066: its text layer misplaces rows, e.g. BABU's line beside "solar cooling", so each row is read on the page, with the confidence levels of DAVIDSON 1991 and BABU 1994; S067: its PDF is not on file, SERIES_ALIGN_5_QUEUE's data task); joined with EN a1. a2 (sources at the source, every printed digit and uncertainty) BARATE 1998F, ANASTASSOV 1997, AGAFONOVA 2015A and 2018, DAVIDSON 1991, BABU 1994, SCHWIENHORST 2001, AHARMIM 2005A, with the tau's threshold and endpoint readings at full digits for the joint constraint (`particle-tau` a2); joined with EN a2. a3 the gate list above, item by item. a4 the words and labels (PORT 3, 4). a5 (Claude: E2 touches general relativity) the block on established physics. a6 the tag's lines on the lists of common specific cases, one sentence each, no number: OPERA's tau appearance (`attr-mixing` 3.1); the joint (D_τ, d_ντ) constraint (EN 3.4 with `particle-tau` 3.4); its charge on the lattice with the tau's (`pattern-charge` 3.3 with A3). a7 the Collapse's workings set aside (d1). **Total: 7.**
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "in part". The surveys' views: A: cannot: the particle hold (A6); E: a construction of its own for each, in Lean; none exists. Documents stating what exists can be written now; D: everything must change; no reconstruction Lean.

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint:** A7, in full under "For the author", already asked; none new. A9, A11 and B3 are decided on file (EN (b)). **Total: 1.**
- [SPEC, read by program] it declares 1; it waits on A7 (= 04 A7 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 32)).
- [plan, by program] waits on: A7 (04 A7 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 32)) (its SPEC's list (b), with the join's waits that name an index id).
- [join, 4 December; superseded by its SPEC's list (b)] A6 (the particle hold) | a construction of its own, in Lean (none exists).

**(c) Lean proofs to write**

- [SPEC] **(c) Lean, in order:** c1 `tau_neutrino_instance` (THE INSTANCE): EN's card c1 at W = the ν_τ tag (CEN-0019), the same steps, inputs and test; step (9) holds for the wholes of 3.4 only; possible today: steps 3, 4, 6; freeze: no (waits on `build_particle` and on the author's yes by name, d2); Claude drafts and checks. c2 (`space-flavour` 3.11, NE2), c3 (`attr-handedness` 3.8, NE3), c4 `charged_family` (`pattern-flavour`, widened, NE1), c5 `survival_read_by_observer` (`collapse-decay` D-5): cited, no card here. **Total: 5** (one here, four at their holders).
- [PROOFS] to state: `charged_family` (card c3 of `docs/pattern-flavour/SPEC.md`).
- [PROOFS] to state: `history_total_kept` (card C1 of `docs/geometry-baryon-constraints/SPEC.md`).
- [PROOFS] to state: `survival_read_by_observer` (card D-5 of `docs/collapse-decay/SPEC.md`).
- [join] Lean missing: a reconstruction for the particle, in Lean. [D, E]
- [files] Lean on file: read by program: plan\PROOFS.json ties 3 rows to it at statement level (to state 3)
- [files] proof gate: read by program: plan\PROOFS.json at statement level: NOT YET THROUGH THE PROOF GATE 3
- [join, 4 December] proof gate: never checked [D]

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by the author's word:** EN d1 to d4, the same words and dates. In d2 for this tag: III-52's threshold for an outgoing τ⁻ on a named target, and any evaluation of the joint (D_τ, d_ντ) constraint. **Total: 4.**
- [SPEC, read by program] no item of list (d) read: line 58: no item labelled dN (it cites a range of items, "d1 to d4", written in another list); it declares 4, and its words cut at ';' outside brackets give 1 parts. Its words are still read for the ids it sets aside.
- [holds, text match] The question was answered by v2.6.0 ("no new space shown to be needed"). "No message on file says in words that the hold is lifted." Later words act on particles: msg_847; msg_880 "make sure the rest of the observed particles (all particles in the SM + all particles found in particle accelerators fit the pattern)"; msg_914 "now that we have the particle reconstructions"; the index of 4 Dec lists items 41 to 51. (E's reading)

### `particle-gluon` · The gluon

*SPEC:* `docs/particle-gluon/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 3 blockers (OBJ:COLLAPSE:C-1, OBJ:GRANULARITY:K-C.1, GAP-KEY:Q04:A2); through space-colour, attr-amount-of-energy, unify-strong, pattern-gravitational-coupling, particle-electron.

*Proofs tied to it ([PROOFS]):* 20 at statement level (to state 8, proved 10, reviewed 2); 0 more at file level only (none). Gate, statement level: NOT YET THROUGH THE PROOF GATE 16, GENERAL 4.

**(a) Solvable now**

- [SPEC] **(a) Solvable now** (inputs on file; B3 answered): a1 (For Codex: data and sources) CEN-0002 at its edition-5 labels, every column by script, with the listing's header lines at their labels; the five analyses of G021K each read at its source with its model named (the listing's reference block on file is out of order in its text layer: read the PDF); TASSO's quoted sentence checked against the paper. a2 the gate table above, item by item, with the docstrings "Instance of" it names (the generator; the Lean writer; Codex may do it). a3 (For Codex: sources) the evidence of 3.9 at its labels, every printed digit: DEF CL1's planar events in their three layers (tracks OBSERVED; jets IMPORT; partons IMPORT); III-36's gluon evidence verdict; nothing read as an anchor. a4 the two readings of msg_57 applied to the gluon (3.8), FCE R1 cited (Claude). a5 3.4's rest-energy line by substitution into C1 (ii), C2 and the colour and spin kernels, each hypothesis at its label; no proof of its own (Claude: it goes against textbook physics). a6 the gluon's lines on the list of common specific cases (the author, 3 December 2026: "We can create a list of common, specific cases."), one sentence each, no number: its four unrouted cells (`pattern-colour` C1); its electric closing at zero net quark number (`net_count_integrality`); B and Q kept in every collapse (`history_total_kept`); its reversal (`space-colour` 3.7); emission only as a whole (FCE X-1); its inventory (FCE X-2); what acts at a moment (FCE 3.3); zero free separation work of separately prepared colour wholes (`unify-strong` A.5); a colour exchange inside each receiver's cone (C-3); its rest energy and stores (3.4). a7 the claim box, Sections 1, 2, 6 and the block on established physics (Claude). a8 the words and labels of the carried items (PORT 3, 4) and H-3's census label. a9 pictures P1 to P4 (Codex). a10 3.10's decision section from on-file statements (A9's words; Claude). **Total: 10.**
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "in part". The surveys' views: A: cannot: the particle hold (A6); E: a construction of its own for each, in Lean; none exists. Documents stating what exists can be written now; D: everything must change; no reconstruction Lean.
- [PROOFS] 2 GENERAL statements proved with no independent review named for them (review owed): `signed_binding`, `free_separation_work`.
- [PROOFS] 2 GENERAL statements with no section on a physics-proofs page (physics proof owed): `signed_binding`, `free_separation_work`.
- [PROOFS] 8 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `leaf_reading_range`, `twisted_reconstruction`, `alternating_three_count`, `Pilot.Closed.traceless_hermitian_dimension_goal_closed`, `positive_odds_iff`, `wave_exists_iff_wholeTurn`, `electric_thirds`, `separated_electric`.

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint:** A2, in full under "For the author"; none new. A9, A11 and B3 are decided on file and not asked (wave file, sections "Added 21:12" and "Added 21:24"; msg_1427, msg_1428). A4 (the wave law between collapses) and A7 ("what small is") bear here only through their holders (FCE b1 for a free packet's flight; `space-colour` and `lib-anchors` for a_C): not repeated. **Total: 1.**
- [SPEC, read by program] it declares 1; it waits on A2 (= 04 A2 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 15)).
- [plan, by program] waits on: A2 (04 A2 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 15)) (its SPEC's list (b), with the join's waits that name an index id).
- [join, 4 December; superseded by its SPEC's list (b)] A6 (the particle hold) | a construction of its own, in Lean (none exists).

**(c) Lean proofs to write**

- [SPEC] **(c) Lean, in order** (cards): - c1 `gluon_instance` (THE INSTANCE). In: `build_particle` after build-particle-overview c1 to c3, the `december` freeze and `particle-photon` H-1; W: a tagged gluon preparation (none on file) or the emitted whole of g1; CEN-0002 as a constraint; the general statements of 3.2 to 3.8 after quark-up c1 (GENERAL-MOVE). Out: the gluon's export (Forms, readings, verdicts, constants' state, reversal reading). Pseudo: (1) include `build_particle`; (2) substitute W (a GAP until a tag or g1); (3) call `electric_return` and `lattice_iff` at q = 0; (4) call `Images.spin_projection` at j = 1; (5) call `unrouted_no_reading` for the four unrouted cells, and cite `r0002_inertia` for the inertia cell (no rest-energy node); (6) call C2 and the kernels (3.4) on the hypothesis that names the gluon's rest energy; (7) call `constants_procedure`; (8) the reversal reading (3.7). Test: imports only general files and Mathlib; docstring begins "Instance of"; the only `sorry` are `build_particle`'s named GAPs and step (2); axioms printed. Possible today: steps 3 to 5 on the census; not steps 1, 2. Freeze now: no (waits on those cards, on W and on the author's yes by name, d2). Particles built from waves go against textbook physics: Codex may draft (CODEX_CLAUDE_DIVISION 4a), Claude checks. - c2 `select_form_colour`: **held by `space-colour`** (its c6; SERIES_ALIGN_3 C1, decided; Claude's); cited for 3.5, g2. - c3 B-6, the colour exchanges: **held by `unify-strong`** (a stub, not freezable; the holder of g3, NYC-8: SERIES-ALIGN-5, queue GL1, as H-1 proposed; its observation side `pattern-colour`'s); cited for 3.5, g3. - c4 C1 `rest_invariant_superadditive` and C2 `co_moving_stores_empty`: **held by `attr-amount-of-energy`** (C1 freeze yes, Codex; C2 statement yes, step (4) waits on the spin Form); called by 3.4. **Total: 4** (one here, an instance; three cited at their holders).
- [PROOFS] to state: `co_moving_stores_empty` (card C2 of `docs/attr-amount-of-energy/SPEC.md`).
- [PROOFS] to state: `domain_tests_general` (card C3 of `docs/attr-standing-waves/SPEC.md`).
- [PROOFS] to state: `emission_outcome_admitted` (card X-1 of `docs/force-carrying-excitation/SPEC.md`).
- [PROOFS] to state: `existing_readings_carry_iff` (card C5 of `docs/attr-standing-waves/SPEC.md`).
- [PROOFS] to state: `history_total_kept` (card C1 of `docs/geometry-baryon-constraints/SPEC.md`).
- [PROOFS] to state: `holders_inventory_across_collapses` (card X-2 of `docs/force-carrying-excitation/SPEC.md`).
- [PROOFS] to state: `rest_invariant_superadditive` (card C1 of `docs/attr-amount-of-energy/SPEC.md`).
- [PROOFS] to state: `select_form_colour` (card c6 of `docs/space-colour/SPEC.md`).
- [join] Lean missing: a reconstruction for the particle, in Lean. [D, E]
- [files] Lean on file: read by program: 30 declarations named in its SPEC's gate tables are on file (24 of them census certificates); modules or files named and on file: CensusEd2, CensusEd3, PairsEd3; plan\PROOFS.json ties 20 rows to it at statement level (proved 10, reviewed 2, to state 8)
- [files] proof gate: read by program: its SPEC's gate tables give INSTANCE 3, SPECIFIC 3 (names on file with a verdict; TR\docs\particle-gluon\SPEC.md); names in a gate-table row whose verdicts the program cannot assign one by one: electric_thirds, separated_electric; plan\PROOFS.json at statement level: GENERAL 4, NOT YET THROUGH THE PROOF GATE 16
- [join, 4 December] proof gate: never checked [D]

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by the author's word.** d1 The Collapse's workings. The author (1 December 2026): "We might want to put a note saying "How collapse works is out of scope of this document". Personally, I think this (explaining collapse) is where mysticism enters into the picture." So how a colour event's content passes into outgoing hadrons, and which outcome occurs, stop at registry 2.1; the totals kept and the odds (ODDS-1) stay. d2 Worked examples. The author (3 December 2026): "My expectation is we will ONLY include specific toy calculations of worked examples once the thoery is completed." III-62 to III-66's preparations, drive, scan and tensor values, and c1's instance, wait for his yes by name. d3 The 26-dimension version. The author (2 December 2026): "We'll treat the 26D version as an earlier version which might provide hints." v15's gluon species, "dim Im(P_adC)=8" and "M²_H,C = 0" (NYC-8) are hints only. d4 Fields are not things. The author (2 December 2026): "In our system, operators and fields don't exist." and "Field --> A result of Curvature and overlaps, but make sure the math agrees with my framing/understanding". The comparison theory's gluon field enters as its term only, on the comparison side. **Total: 4.**
- [SPEC, read by program] list (d): d1, d2, d3, d4 (4 items; it declares 4).
- [holds, text match] The question was answered by v2.6.0 ("no new space shown to be needed"). "No message on file says in words that the hold is lifted." Later words act on particles: msg_847; msg_880 "make sure the rest of the observed particles (all particles in the SM + all particles found in particle accelerators fit the pattern)"; msg_914 "now that we have the particle reconstructions"; the index of 4 Dec lists items 41 to 51. (E's reading)

### `particle-w` · The W boson

*SPEC:* `docs/particle-w/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): BLOCKED: through force-carrying-excitation, attr-amount-of-energy, object-geometry, collapse-decay, particle-electron.

*Proofs tied to it ([PROOFS]):* 6 at statement level (to state 3, proved 3); 0 more at file level only (none). Gate, statement level: NOT YET THROUGH THE PROOF GATE 4, GENERAL 1, INSTANCE 1.

**(a) Solvable now**

- [SPEC] **(a) Solvable now** (inputs on file; B3 answered): a1 (data and sources; Codex is out until 10 December: a Claude data agent) CEN-0004 and CEN-0005 at their edition-5 labels, every column by script; the listing read on the PDF (its text layer shifts the decay-mode table): the 28 rest-energy and 15 width measurements, the m_W⁺ − m_W⁻ node, every mode with its printed uncertainty and confidence level, the lepton ratios, the triple-coupling section (its κ_γ, λ_γ readings through the comparison theory's vertex, IMPORT); whether any sign-resolved width or W⁻ mode is printed. a2 the gate table above, item by item, with the docstrings "Instance of" it names (the Lean writer). a3 the J source re-read (UA1 1989, its premises at their labels); the census's "exclusion of 0 and 2" traced to the paper or withdrawn (H-4). a4 the two readings of msg_57 applied to the W (3.7), FCE R1 cited (Claude). a5 WZ-1 to WZ-9 written once, in the claim box's terms (Claude). a6 the W's lines on the list of common specific cases (the author, 3 December 2026: "We can create a list of common, specific cases."), one sentence each, no number: its four unrouted cells (`pattern-colour` C1); its charges on the lattice (`electric_return`); its J on K_S (`spin_projection`); its band (`particle-electron` 3.4); its totals kept in every option (D-6); channels closed by rest energies (`collapse-decay` 3.7); its reversal at equal energy (`attr-antiparticle` 3.1); no other pattern's rest energy (`particle-higgs` 3.7); emission only as a whole (FCE X-1); what acts at a moment (FCE 3.3). a7 the claim box, Sections 1, 2, 6 and the block on established physics (Claude). a8 the words and labels of the carried items (PORT 3 to 5). a9 pictures P1 to P5. a10 3.8's decision section from on-file statements (A9's words; Claude). **Total: 10.**
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "in part". The surveys' views: A: cannot: the particle hold (A6); E: a construction of its own for each, in Lean; none exists. Documents stating what exists can be written now; D: everything must change; no reconstruction Lean.
- [PROOFS] 1 GENERAL statements proved with no independent review named for them (review owed): `zero_mixed_derivative`.
- [PROOFS] 1 GENERAL statements with no section on a physics-proofs page (physics proof owed): `zero_mixed_derivative`.
- [PROOFS] 1 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `wave_exists_iff_wholeTurn`.

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint:** none new. A9, A11 and B3 are decided on file and not asked (wave file, sections "Added 21:12" and "Added 21:24"; msg_1427, msg_1428). A1 (the weak documents' scope) bears only on where `unify-weak` places the W (its b1; V3.7 either way); A4 (the wave law between collapses) only through its holders (FCE b1, `particle-photon`): not repeated. **Total: 0.**
- [SPEC, read by program] it declares 0; it waits on no question.
- [join, 4 December; superseded by its SPEC's list (b)] A6 (the particle hold) | a construction of its own, in Lean (none exists).

**(c) Lean proofs to write**

- [SPEC] **(c) Lean, in order** (cards): - c1 `w_instance` (THE INSTANCE). In: `build_particle` after build-particle-overview c1 to c3, the `december` freeze and SERIES-ALIGN-4 P1; W: the W's observed preparations in each sign (above; III-69's hypothesis IMPORT); CEN-0004, CEN-0005 as constraints; the general statements of 3.2 to 3.7. Out: the W's export (Forms, readings, verdicts, constants' state, reversal reading, separating options). Pseudo: (1) include `build_particle`; (2) substitute W (a GAP until the sign-resolved data); (3) call `electric_return` and `lattice_iff` at q = ±1; (4) call `Images.spin_projection` at j = 1; (5) call `unrouted_no_reading` for the four unrouted cells and the band test for the inertia cell; (6) call D-6 and 3.7 (`collapse-decay`, to write) on the W's options; (7) call `constants_procedure`; (8) call `Reversal.reverse` for the pair. Test: imports only general files and Mathlib; docstring begins "Instance of"; the only `sorry` are `build_particle`'s named GAPs and step (2); axioms printed. Possible today: steps 3 to 5 and 8 on the census and E1; not steps 1, 2, 6. Freeze now: no (waits on those cards and on the author's yes by name, d2). Particles built from waves go against textbook physics: Codex may draft (CODEX_CLAUDE_DIVISION 4a), Claude checks. - c2 `wz_rest_energies` (HELD HERE for the W and the Z, NYC-6: SERIES-ALIGN-5, queue W1; `particle-z` and the others cite it; a stub, not freezable). In: the stores the W and the Z occupy, each space's Form (`select_form`, build-particle-overview c2), the Granularity of each store (IN1), the strengths (CC3, NOT YET SHOWN). Out: D_W, D_Z and D_W/D_Z as functions of the Forms' constants, or the exact statement that is not yet understood. Pseudo: GAP at every step (w1). Test: against CEN-0004 and the Z's row, constraints at their labels. "the exact data will be provided with the output of lean proof wz_rest_energies." Claude (it replaces part of the comparison theory). - c3 D-1, D-5, D-6, D-8 and 3.7: **held by `collapse-decay`**; C1: **held by `attr-amount-of-energy`**; X-1, X-2: **held by `force-carrying-excitation`**; `zero_mixed_derivative`: **held by `object-geometry`**, applied in `particle-higgs` 3.7. Cited for 3.4 to 3.7. **Total: 3** (one instance and one stub here; the third a citation of four holders).
- [PROOFS] to state: `emission_outcome_admitted` (card X-1 of `docs/force-carrying-excitation/SPEC.md`).
- [PROOFS] to state: `existing_readings_carry_iff` (card C5 of `docs/attr-standing-waves/SPEC.md`).
- [PROOFS] to state: `holders_inventory_across_collapses` (card X-2 of `docs/force-carrying-excitation/SPEC.md`).
- [join] Lean missing: a reconstruction for the particle, in Lean. [D, E]
- [files] Lean on file: read by program: 59 declarations named in its SPEC's gate tables are on file (48 of them census certificates); modules or files named and on file: Census, CensusEd2, CensusEd3; plan\PROOFS.json ties 6 rows to it at statement level (proved 3, to state 3)
- [files] proof gate: read by program: its SPEC's gate tables give INSTANCE 5, SPECIFIC 8 (names on file with a verdict; TR\docs\particle-w\SPEC.md); plan\PROOFS.json at statement level: GENERAL 1, INSTANCE 1, NOT YET THROUGH THE PROOF GATE 4
- [join, 4 December] proof gate: never checked [D]

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by the author's word.** d1 The Collapse's workings. The author (1 December 2026): "We might want to put a note saying "How collapse works is out of scope of this document". Personally, I think this (explaining collapse) is where mysticism enters into the picture." So how a collision's content passes into a W and its daughters, and which outcome occurs, stop at registry 2.1; the totals kept and the odds (ODDS-1) stay. d2 Worked examples. The author (3 December 2026): "My expectation is we will ONLY include specific toy calculations of worked examples once the thoery is completed." III-69's v = 3C/5 line, III-73's 40.2 GeV, III-74's lifetime figure (on ħ rounded to "6.58212×10⁻²⁵" GeV s and DØ's 2.028 GeV; full precision, item 11: ħ = 6.582119569509065698073512182441931335286 × 10⁻²⁵ GeV s, exact through h and e, 40 digits shown), III-84's two ratios, and c1's instance wait for his yes by name. d3 The 26-dimension version. The author (2 December 2026): "We'll treat the 26D version as an earlier version which might provide hints." NYC-6's v15 formulas and its calibrated values (80.241446493487 and 91.516143525770 GeV) are hints only. d4 Fields are not things. The author (2 December 2026): "In our system, operators and fields don't exist." The comparison theory's W field and its scalar enter as their terms only, on the comparison side. d5 The weak mechanism (Part F). The author (30 November 2026, msg_922): "yes", to "(a) The weak force (Part F) waits until both gravity and the strong force are finished. I recommend yes."; and his "Agreed." (30 November 2026, msg_916) to the line that ends "Your Geometry doesn't derive the weak force yet; that is Part F." So the hand in the W's decays and the strengths of its channels are cited from `attr-handedness` (3.6, ODD-SHARE) as set aside, never derived here; msg_1359's later word leads for the specification only (`unify-weak` d9). d6 Combining internal spaces. The author (26 November 2026): "I disagree with your premise of combining internal spaces. We tried that and it didn't work. This is an idea inherited from existing attempts from well know physics." So the comparison theory's product group is never a premise here (`unify-weak` d4, E2). **Total: 6.**
- [SPEC, read by program] list (d): d1, d2, d3, d4, d5, d6 (6 items; it declares 6).
- [holds, text match] The question was answered by v2.6.0 ("no new space shown to be needed"). "No message on file says in words that the hold is lifted." Later words act on particles: msg_847; msg_880 "make sure the rest of the observed particles (all particles in the SM + all particles found in particle accelerators fit the pattern)"; msg_914 "now that we have the particle reconstructions"; the index of 4 Dec lists items 41 to 51. (E's reading)

### `particle-z` · The Z boson

*SPEC:* `docs/particle-z/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 1 blocker (OBJ:COLLAPSE:Q-5); through attr-antiparticle, collapse-decay, pattern-colour, pattern-flavour, particle-w.

*Proofs tied to it ([PROOFS]):* 0 at statement level (none); 0 more at file level only (none). Gate, statement level: none.

**(a) Solvable now**

- [SPEC] **(a) Solvable now** (inputs on file; B3 answered): a1 (data; a Claude data agent while Codex is out) CEN-0006 by script; the Z listing on the PDF (its text layer shifts): the 16 rest-energy and 14 width measurements and which enter "OUR AVERAGE" (where LHCb 2025 stands), every mode with its uncertainty and confidence level, the partial widths and ratios, the Γ(invisible) lines, the light–Z interference contributions (ACCIARRI 00Q: "± 2.3 MeV due to the uncertainty on the γ Z interference"), the effective-angle lines, the τ polarization and asymmetries; S007NE and S007NI at source (H-4); SLD's A_LR and polarization at the paper, statistical and systematic parts apart. a2 the gate table, item by item, with its "Instance of" docstrings (the Lean writer). a3 the J source re-read (LEP-SLC 2006) and H-2. a4 WZ-1 to WZ-9 cited in the claim box's terms (Claude). a5 the Z's lines on the list of common specific cases (the author, 3 December 2026: "We can create a list of common, specific cases."), one sentence each, no number, as `particle-w` a6 with q = 0, the invisible share as what the visible shares leave (D-8) and the reversal reading itself (E1). a6 the claim box, Sections 1, 2, 6 and the block on established physics (Claude). a7 the words and labels of the carried items (PORT 3 to 5); pictures P1 to P4. a8 the decision section from WZ-6 (A9's words; Claude). **Total: 8.**
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "in part". The surveys' views: A: cannot: the particle hold (A6); E: a construction of its own for each, in Lean; none exists. Documents stating what exists can be written now; D: everything must change; no reconstruction Lean.

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint:** none new. A9, A11 and B3 are decided on file and not asked (wave file, "Added 21:12", "Added 21:24"; msg_1427, msg_1428); A1 and A4 bear only through their holders, as in `particle-w` (b). **Total: 0.**
- [SPEC, read by program] it declares 0; it waits on no question.
- [join, 4 December; superseded by its SPEC's list (b)] A6 (the particle hold) | a construction of its own, in Lean (none exists).

**(c) Lean proofs to write**

- [SPEC] **(c) Lean, in order** (cards): - c1 `z_instance` (THE INSTANCE). `particle-w` c1's card with these changes: W = the Z's observed preparations (above); CEN-0006 as constraint; step (3) at q = 0 (m = 0); step (8) the reversal reading itself (`Reversal.reverse` at the all-zero reversed readings); step (6) adds D-8's sum for the invisible share. Test, possible steps and freeze: as there (steps 3 to 5 and 8 today; not 1, 2, 6; freeze no; the author's yes by name, d2). Codex may draft (4a), Claude checks. - c2 `wz_rest_energies`: **held by `particle-w`** (SERIES-ALIGN-5 W1), cited; its test uses CEN-0006's node beside CEN-0004's. - c3 D-1, D-5, D-6, D-8, 3.7: **held by `collapse-decay`**; E1: **held by `attr-antiparticle`**; the species line: **held by `pattern-flavour`**; the Z-peak hadron ratio: **held by `pattern-colour`**. Cited for 3.4 to 3.7. **Total: 3** (one instance; two citations of holders).
- [join] Lean missing: a reconstruction for the particle, in Lean. [D, E]
- [files] Lean on file: read by program: 31 declarations named in its SPEC's gate tables are on file (24 of them census certificates); modules or files named and on file: Census, CensusEd2, CensusEd3, Roster
- [files] proof gate: read by program: its SPEC's gate tables give INSTANCE 4, SPECIFIC 8 (names on file with a verdict; TR\docs\particle-z\SPEC.md)
- [join, 4 December] proof gate: never checked [D]

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by the author's word:** `particle-w` d1 to d6, each with his words and date there, applied to the Z's items: d1 (1 December 2026) how a collision's content passes into a Z and its daughters, and which outcome occurs. d2 (3 December 2026) III-76's two-setting arithmetic (0.10240525, 0.16254801, 0.814215, 0.71999 ± 0.01124), III-80's line example, III-81's 45.595 GeV per daughter and 2.64 × 10⁻²⁵ s, III-84's two ratios, and c1's instance. Full precision (item 11): III-76 and §13 carry ±0.0076, the quadrature of the printed ±0.0071 and ±0.0028 rounded (exact: √0.00005825 = 0.0076321687612368740…, 20 digits shown), into σ_r (0.01124174… against 0.01128932…); III-81 uses ħ rounded to "6.58212×10⁻²⁵" GeV s and OPAL's 2001 width. d3 (2 December 2026) NYC-6's v15 Z formula and its calibrated 91.516143525770 GeV. d4 (2 December 2026) the comparison theory's Z field and its scalar, on the comparison side only. d5 (30 November 2026, msg_922 and msg_916) the hand in the Z's readings (3.8) and the strengths of its channels. d6 (26 November 2026) the product group's neutral mixture, which the comparison theory uses to join the Z with light. **Total: 6.**
- [SPEC, read by program] list (d): d1, d2, d3, d4, d5, d6 (6 items; it declares 6).
- [holds, text match] The question was answered by v2.6.0 ("no new space shown to be needed"). "No message on file says in words that the hold is lifted." Later words act on particles: msg_847; msg_880 "make sure the rest of the observed particles (all particles in the SM + all particles found in particle accelerators fit the pattern)"; msg_914 "now that we have the particle reconstructions"; the index of 4 Dec lists items 41 to 51. (E's reading)

### `particle-higgs` · The Higgs boson

*SPEC:* `docs/particle-higgs/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 4 blockers (OBJ:GEOMETRY:GEO-X-17, OBJ:GRANULARITY:K-G.1, OBJ:GRANULARITY:K-I.1, OBJ:GRANULARITY:K-I.3); through space-spin, space-inertia, particle-photon.

*Proofs tied to it ([PROOFS]):* 33 at statement level (to state 2, proved 30, reviewed 1); 24 more at file level only (proved 24). Gate, statement level: NOT YET THROUGH THE PROOF GATE 15, GENERAL 11, INSTANCE 4, SPECIFIC 2, FIRST VERDICT ONLY 1.

**(a) Solvable now**

- [SPEC] **(a) Solvable now** (inputs on file): a1 the row CEN-0007 at edition 5's labels, every printed and database digit, the J source's premises and the node S126.3, by script; the summary table's decay fractions, signal strengths, cross sections and modifiers read again on the PDF on file (the extracted text shifts its columns), each labelled: a fraction OBSERVED-as-evaluated, a strength or modifier IMPORT (the textbook's denominator) (data; Codex is out until 10 December: a Claude data agent now). a2 the gate table above, item by item, with its docstrings "Instance of" and the SPECIFIC flag on `I_OWNER_higgs_occupancy` (the Lean writer; no proof change). a3 the hg1 verdicts at their words, with its section 6 (each not-yet-understood item and the construction that gives it), cited, never redone. a4 the page's HG-D01 to D10 read at their sources with every printed digit and uncertainty, each labelled constraint or anchor: the 13 candidates (6 + 5 + 2) in ATLAS's Table 3; the older width readings beside the census's 2026 average; the 190 fs limit; and a search for a published peak position in bins of the parent's speed (the DO-7 instance), "none on file" if none (data). a5 rename and move `higgs_preparation_combination` into `space-inertia` 3.4's general module, its docstring without the Higgs (H-1, placed by queue HG1; the Lean task L6, the Lean writer). a6 DERIVE-HIGGS (T1, Claude: clock rates and the comparison with established physics): 3.1 to 3.12 in the general class, each an instance named; HG-E03 restated on today's library (C3, G-g, the ownership map), its condition kept; where it stops, n1 to n10 stated exactly; then CHECK (T2). a7 freeze c2 and c3 (pure mathematics; Claude drafts now, one Claude check). a8 the claim box, Sections 1, 2, 6 and the block on established physics (Claude); the word check of the carried prose (PORT 4). a9 the Higgs's lines on the list of common specific cases (the author, 3 December 2026: "We can create a list of common, specific cases."), one sentence each, no number: its empty spin store (`space-spin` S2 (iv)); its band on K_I (`pattern-inertia` 3.2); its readings on M³ + M¹ (SA-5); no other pattern's rest energy (`zero_mixed_derivative`); free pairs and daughter groups (C1 (ii)); two waves on one circle (`space-inertia` 3.5); the direct-pairing reading (c2 with C2); the turn signs of its daughters (c3, conditional); its survival (`collapse-decay` D-1); its fall (`pattern-gravitational-coupling` 3.3); the second-peak search (`bsm-new-particles` 3.3, 3.8). a10 physics derivations for c2, c3; pictures P1 to P5. **Total: 10.**
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "in part". The surveys' views: A: cannot: the particle hold (A6); E: a construction of its own for each, in Lean; none exists. Documents stating what exists can be written now; D: everything must change; no reconstruction Lean.
- [PROOFS] 11 GENERAL statements proved with no independent review named for them (review owed): `zero_mixed_derivative`, `bounded_scalar`, `invariant_is_constant`, `higgs_preparation_combination`, `spin_character_parity`, `nuisance_amplitude_rank`, `Pilot.Closed.S_CHART_scalar`, `hopfIntegral_zero`, `electric_whole_turn`, `signed_binding`, `off_clock_store_readings`.
- [PROOFS] 11 GENERAL statements with no section on a physics-proofs page (physics proof owed): `zero_mixed_derivative`, `bounded_scalar`, `invariant_is_constant`, `higgs_preparation_combination`, `spin_character_parity`, `nuisance_amplitude_rank`, `Pilot.Closed.S_CHART_scalar`, `hopfIntegral_zero`, `electric_whole_turn`, `signed_binding`, `off_clock_store_readings`.
- [PROOFS] 14 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `acceleration_candidate_held_eq_hold`, `signed_turn_integral`, `standing_energy`, `bounded_scalar_velocity`, `higgs_coefficient`, `coord_fixed_of_combination`, `row_needed`, `scalar_branch`, `electric_turn_action`, `inverse_square_iff`, `inverse_square_from_inverse_distance`, `allocation_freedom`, and 2 more (PROOFS.json, filter by id).

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint: none.** A11 and B3 are decided on file; A9's words are applied (3.12). A4 does not bear (the centre's velocity enters as a reading V; no statement uses the wave's motion in M3,1 between collapses); A5 (no spin sixth enters) and A7 (no absolute length enters; ν_I = v_I/a_I only) do not bear. **Total: 0.**
- [SPEC, read by program] it declares 0; it waits on no question.
- [join, 4 December; superseded by its SPEC's list (b)] A6 (the particle hold) | a construction of its own, in Lean (none exists).

**(c) Lean proofs to write**

- [SPEC] **(c) Lean, in order** (cards): - c1 `higgs_instance` (THE INSTANCE). In: `build_particle` after build-particle-overview c1 to c3, the `december` freeze and P1's step on M³ + M¹; W = the Higgs's preparations (CEN-0007, constraint). Out: the Higgs's export (Forms, readings, verdicts, constants' state, reversal reading, readings on M³ + M¹). Pseudo: (1) include `build_particle`; (2) substitute W; (3) call `lattice_iff` at m = 0; (4) call `Images.spin_projection` at j = 0, then S2 (iv) at k = 0 (`S_CHART_scalar`); (5) call `pattern-inertia`'s band test on the database's band; (6) cite the four NO-READING certificates; (7) call SA-5 at E₀ = D_H; (8) call `zero_mixed_derivative` for every partner; (9) call `constants_procedure`; (10) `Reversal.reverse` on the listed readings. Test: imports only general files and Mathlib; docstring "Instance of"; the only `sorry` are `build_particle`'s named GAPs; axioms printed. Possible today: steps 3 to 9; not step 1. Freeze now: no (waits on those cards and on the author's yes by name, d2). Particles built from waves go against textbook physics: Claude drafts and checks (CODEX_CLAUDE_DIVISION 4a would let Codex draft; it is out until 10 December). - c2 `store_pairing_bound_and_freedom` (GENERAL; pure mathematics). In: a real inner-product space Z; Z_H and a finite family Z_f; E_s := ½‖Z_s‖², B_{Hf} := ½⟨Z_H, Z_f⟩; targets r : ι → ℝ≥0. Out: (i) B_{Hf}² ≤ E_H E_f; (ii) E_f = 0 → B_{Hf} = 0; (iii) E_H > 0 ∧ (∀f, E_f > 0) → ∃ g > 0, ∃ c : ι → [0, 1], ∀f, r_f = g E_H E_f c_f. Pseudo: (i) Mathlib's Cauchy–Schwarz (`real_inner_mul_inner_self_le`); (ii) from (i); (iii) g := max(1, max_f r_f/(E_H E_f)), c_f := r_f/(g E_H E_f). Test: the common-mode B of HG-E04 as a member; an empty family. G2: none on file (catalog searched "squared pairing of two stores at most the product of their energies Cauchy Schwarz overlap rate any order"; nearest: `inverse_square_from_inverse_distance`, `inverse_square_iff`, `acceleration_candidate_held_eq_hold`: none states it). G7: 2.8's failure and "no order" rest on it. Freeze: yes. - c3 `turn_signs_agree` (GENERAL; pure mathematics; **held by `space-spin`**, its card S7, the turn sign being the spin space's (its 3.6): SERIES-ALIGN-5, queue HG5; `collapse-decay` cites it beside D-6; cited here with its statement as written). In: a group G, a central z ∈ G; representations D_in on V_in, D_orb on V_orb, D_k on V_k for k in a finite index; D_in(z) = ε_in·id, D_orb(z) = id, D_k(z) = ε_k·id, each ε ∈ {±1}; T : V_in → V_orb ⊗ ⨂_k V_k linear with T ∘ D_in(g) = (D_orb ⊗ ⨂_k D_k)(g) ∘ T for every g. Out: T ≠ 0 → ε_in = Π_k ε_k. Pseudo: apply the intertwining at g = z; the scalars give ε_in T = (Π_k ε_k) T; if the signs differ, 2T = 0. Test: one doublet into four doublets gives T = 0 (the page's case, a member); a scalar into two photon planes (light's plane returns: `particle-photon` c2) allows T. G2: catalog searched "a linear map that intertwines two turns whose full-turn signs differ is zero" (`--kind lean_theorem`); nearest: `signed_turn_integral`, `electric_whole_turn`, `electric_turn_action`: none states it. Freeze: yes. **Total: 3** (c3 written at its holder, `space-spin` S7: queue HG5).
- [PROOFS] to state: `existing_readings_carry_iff` (card C5 of `docs/attr-standing-waves/SPEC.md`).
- [PROOFS] to state: `turn_signs_agree` (card S7 of `docs/space-spin/SPEC.md`).
- [join] Lean missing: a reconstruction for the particle, in Lean. [D, E]
- [files] Lean on file: read by program: 48 declarations named in its SPEC's gate tables are on file (24 of them census certificates); modules or files named and on file: Census, CensusEd2, CensusEd3, SpinScalar; plan\PROOFS.json ties 33 rows to it at statement level (proved 30, reviewed 1, to state 2); 24 more at file level only
- [files] proof gate: read by program: its SPEC's gate tables give GENERAL 12, INSTANCE 12, SPECIFIC 4 (names on file with a verdict; TR\docs\particle-higgs\SPEC.md); plan\PROOFS.json at statement level: FIRST VERDICT ONLY 1, GENERAL 11, INSTANCE 4, NOT YET THROUGH THE PROOF GATE 15, SPECIFIC 2
- [join, 4 December] proof gate: never checked [D]

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by the author's word.** d1 The Collapse's workings. The author (1 December 2026): "We might want to put a note saying "How collapse works is out of scope of this document". Personally, I think this (explaining collapse) is where mysticism enters into the picture." So how the Higgs's content passes into light or leptons, and which channel occurs, stop at registry 2.1; the totals kept stay. d2 Worked examples. The author (3 December 2026): "My expectation is we will ONLY include specific toy calculations of worked examples once the thoery is completed." The page's numbers wait for his yes by name, each with its general statement: the 125 GeV preparation and 15.819608(6953) GeV^½ (3.5); the free-pair table 160.80, 171.59, 182.38, 344.80 GeV and the remainders 33.81 and 44.60 GeV (3.7); cos α = −0.2226368 for two W-sized waves (3.7); \|A_W/A_Z\| = 0.938976 and 0.881676 (3.12, NYC-6); the 7:8:11 and 52:59:81 trials (their general statement: a small enough unit makes every finite-precision table integer, so no ratio is predicted); the √(e₁e₂) list 80.40 to 172.40 GeV and the Z–top proximity (hg1: "it is not a result"); the 100-event example (3.2); the spin-2 template (1 + 6x² + x⁴)/8 (3.3); 500 GeV at 2A (3.10); 2.057 × 10⁻²² s (3.9); c1's instance. d3 Where the rest energy sits. The author (3 December 2026): "For now, we don't know how the universe encodes the rest energy. We can forshadow that we have a manuscript in progress to show how, but for now, we just know that the curvature is determined by the potential energy's rest-energy equivalent." d4 No rule imposed. The author (27 November 2026): "We can fix as long as there are parameters to fix. We can never have a rule. A rule means we don't understand something." and "I didn't make the rule. I never make rules. The observations above can be one of two things. 1. Constraints used to help us choose geomery, or 2. observations that can be used as anchors to fully numerically define the geometry." The draft's offers to adopt (hg1 F1, more than twenty places) left before publication; no rate law is adopted (the direct pairing is tested and fails; the textbook's rate as the partner's rest energy is IMPORT); the peak is a preparation's anchor and a constraint, never a law for the amplitude. d5 The first paper. The author (25 November 2026): "Ignore paper number 1." Nothing here rests on it; the page's comparison links the second paper (HINT only). **Total: 5.**
- [SPEC, read by program] list (d): d1, d2, d3, d4, d5 (5 items; it declares 5).
- [holds, text match] The question was answered by v2.6.0 ("no new space shown to be needed"). "No message on file says in words that the hold is lifted." Later words act on particles: msg_847; msg_880 "make sure the rest of the observed particles (all particles in the SM + all particles found in particle accelerators fit the pattern)"; msg_914 "now that we have the particle reconstructions"; the index of 4 Dec lists items 41 to 51. (E's reading)

## Part VIII · Particle reconstruction: beyond the Standard Model

### `bsm-pattern` · The pattern, and how it explains the particles we have observed

*SPEC:* `docs/bsm-pattern/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): BLOCKED: through quark-attributes, pattern-overview.

*Proofs tied to it ([PROOFS]):* 28 at statement level (to state 2, proved 22, reviewed 4); 0 more at file level only (none). Gate, statement level: NOT YET THROUGH THE PROOF GATE 15, SPECIFIC 8, GENERAL 3, INSTANCE 2.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (7):** a1 the census on Π at edition 5 by program (family × space × basis; Π's part of CONFINE-1's whole charges; every number exact, from `LEAN\patterns\quarks\evidence\census-ed5\`) (Codex). a2 docstrings: `blind_daughters` "Instance of `factors_on_fibres` (`Patterns.Finite.Algebra`); a check on AS-P11 assignments, not a claim"; `shear_roster` "TEXTBOOK CASE: … names `sum_fixes_no_part`"; `total_fixes_no_component` "Instance of `sum_fixes_no_part`" once c1 is frozen (the Lean writer; Codex may draft). a3 DERIVE-BSM (T1, Claude): 3.1 to 3.9 in the general class (every row of Π, every family), each family an instance, n1 to n7 stated exactly; then its check (T2). a4 one physics derivation each for c1 and c2 (c2's with its holder, `quark-attributes` c8). a5 each of the 41 roster entries traced to its census row with its label (`gen_roster.py` read an assistant's table: until traced, UNTRACED; their values are the listing's classifications, IMPORT; queue B3: the draft's "IMPORT" for the rows follows this label at its next edition, CHECK-DRAFT-GENERAL-BATCH-1 D8) (Codex). a6 the word check of the carried prose (L1). a7 Figures A to D (Codex) and the block on established physics (Claude).
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "in part". The surveys' views: E: can start: from the census, III-hadrons and III-search, with the IMPORT labels kept; F: waits on the patterns (Survey E's region); D: the gate audit.
- [PROOFS] 2 GENERAL statements proved with no independent review named for them (review owed): `zero_reversal_rate`, `zero_mixed_derivative`.
- [PROOFS] 3 GENERAL statements with no section on a physics-proofs page (physics proof owed): `zero_reversal_rate`, `zero_mixed_derivative`, `delta_share_identity`.
- [PROOFS] 13 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `odds_eq_share_of_physical_volume`, `whole_turn_charge`, `factors_on_fibres`, `dictionaries_in_box`, `extended_composition`, `five_mode_counts`, `partner_floors`, `shear_roster`, `xi_cc_squeeze`, `wholeTurn_iff`, `electric_thirds`, `separated_electric`, and 1 more (PROOFS.json, filter by id).

**(b) Not solvable without a hint**

- [SPEC] - **(b) Not solvable without a hint: none.** What is not yet understood is a task for the mathematics or waits on observation: - **n1** which domain is physical, D-SPACE or D-JOINT (EP-12; `attr-standing-waves` 3.7). The author (30 November 2026): "The science can tell us". A verified isolated fractional charge would select D-JOINT; none on file (OC-6). Catalog: as `pattern-overview` n1. - **n2** one history whose seven readings are a given whole's (`pattern-overview` n2; `build_particle`'s joint registration, III-up D2, D3). Catalog: as `pattern-overview` n2. - **n3** which options an encounter offers the Collapse, so the rate of making a given whole (the odds themselves are settled, 3.9). Catalog: searched "production rate of an observed hadron: which wholes an encounter offers the collapse, production map"; nearest QVET1:GH-B, MSG:112, MSG:884 (none carries it). - **n4** whether the listed stop at ±2 is a consequence of composition or a constraint on preparations: read off c2 (`quark-attributes` c8) once it stands. By c2's own formula (recomputed, queue N2; the computation at the meeting point above), every whole of at most four parts carries |Q| ≤ 2, and |Q| = 3 at a whole signed baryon number first needs p + q = 5, at (p, q) = (4, 1) or (1, 4); so the question is read at p + q ≥ 5. Catalog: searched "listed whole charges stop at plus or minus two"; nearest MSG:113, `whole_turn_charge` (none). - **n5** rest energy and binding of each whole (APP III-hadrons, Appendix D, "Missing the physical ownership map and relative-support interaction for each heavy whole"); with `attr-amount-of-energy` (each entry added in once) and A2 (with `unify-strong`). Catalog: searched "rest energy and binding of a hadron: ownership map and relative-support interaction"; nearest MSG:646, MSG:660 (none). - **n6** whether each listed exotic line is one whole, an opening or a continuum (III-R: the three primary channel packages are absent). Catalog: searched "resonance line identification: a whole, an opening, or a continuum above threshold"; nearest UNI-18_BOUND (a plan card, not run). - **n7** what moves a neutral meson to its partner (`attr-mixing` 2.5). Catalog: nearest `Patterns.Analysis.Flavour.zero_reversal_rate` (zero as built: RELATED). Searched (`git grep -i --no-index`, both archives): "beyond the standard|accelerator|exotic|pentaquark|tetraquark|higher energy particle" (msg_713, msg_880, msg_1326 only); "hadron|proton|neutron|baryon|composite" (msg_1326, msg_1332; the older archive as QVET_1 GH-B lists); "yes to all 6|independent identification" (msg_950). No question survives.
- [SPEC, read by program] it declares 0; it waits on no question.
- [02a] Question 27 [DECISION] (Index coverage) Decay, antimatter, momentum and hadrons have no index item. (E4) Blocks: `object-collapse`, `build-particle-overview`, `bsm-pattern`, `force-weak-overlap`, `unify-*`. [= 04 B1 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 58), by the crosswalk of plan/02_MAP.md]
- [join, 4 December; superseded by its SPEC's list (b)] the gate audit of the census Lean (D) | the pattern documents (F) | E4 for whether hadrons sit here.

**(c) Lean proofs to write**

- [SPEC] - **(c) Lean to write (2):** c1, then c2; both frozen now, Codex. c2 is held by `quark-attributes` (its card c8: queue B3), listed here as a citation and written there.
- [PROOFS] to state: `c1` (card c1 of `docs/bsm-pattern/SPEC.md`).
- [PROOFS] to state: `c2` (card c2 of `docs/bsm-pattern/SPEC.md`).
- [join] Lean missing: gate audit; publication; physics proofs. [D]
- [files] Lean on file: read by program: 59 declarations named in its SPEC's gate tables are on file; plan\PROOFS.json ties 28 rows to it at statement level (proved 22, reviewed 4, to state 2)
- [files] proof gate: read by program: its SPEC's gate tables give GENERAL 6, INSTANCE 6, SPECIFIC 9 (names on file with a verdict; TR\docs\bsm-pattern\SPEC.md); names in a gate-table row whose verdicts the program cannot assign one by one: shear_roster; plan\PROOFS.json at statement level: GENERAL 3, INSTANCE 2, NOT YET THROUGH THE PROOF GATE 15, SPECIFIC 8
- [join, 4 December] proof gate: never checked [D]

**(d) Set aside by his word**

- [SPEC] - **(d) Set aside by the author (3):** d1 the Collapse's workings in a production or a decay: the author (1 December 2026): "We might want to put a note saying "How collapse works is out of scope of this document"." (registry 2.1); the totals kept (A3 item 5) and the odds stay in scope. d2 worked examples and toy calculations (the partner floors and their squeeze, the zero-event exposure): the author (3 December 2026): "My expectation is we will ONLY include specific toy calculations of worked examples once the thoery is completed." d3 the demand that a row be independently identified before it constrains: the author (1 December 2026): "yes to all 6 questions above.", item 3 of which, as the archive gives it, was "drop the "independent identification" demands, census rows as constraints". The separating reading of each class stays named (3.7), as a deciding observation.
- [SPEC, read by program] list (d): d1, d2, d3 (3 items; it declares 3).

### `bsm-new-particles` · New particles: the constraints we can apply to possible new particles

*SPEC:* `docs/bsm-new-particles/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 1 blocker (OBJ:GEOMETRY:GEO-X-8); through quark-attributes, space-charge, pattern-overview, bsm-pattern.

*Proofs tied to it ([PROOFS]):* 28 at statement level (to state 2, proved 19, reviewed 7); 0 more at file level only (none). Gate, statement level: NOT YET THROUGH THE PROOF GATE 15, GENERAL 9, SPECIFIC 2, INSTANCE 2.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (7):** a1 docstrings: `whole_candidates`, `spin_candidates` "Instance of `Candidate` at the census's occupied set (read-back)"; `Split.P4.yield`, `P4Yield.*` "Instance of `Pilot.Lin`"; the seven Lean of the worked example "WORKED EXAMPLE · an instance of `modal_spectrum_realizable` at chosen settings (not load bearing)", with `partner_thresholds`' rounded bands replaced by the exact sums of its own inputs (R3) (the Lean writer; Codex may draft). a2 the candidate cells at census edition 5, per space, over all 1,196 rows, by program: P_σ (Π's part from `bsm-pattern`, E's part), each occupied cell's basis kept, every number exact (Codex). a3 DERIVE-BSM-NEW (T1, Claude): 3.1 to 3.10 in the general class, n1 to n5 stated exactly; then its check (T2). a4 the search register: every search line on file that bears on a candidate class or an empty support (S027's 218 lines with its nine lines with events; S015, S025, S028, S029, S056, S064, S077, G033M, Q008, Q009; the proton-decay, n → n̄, μ⁺ → e⁺γ, neutrinoless double-beta and two-photon lines of III-PRED), each with the class it constrains, its window, its events, its confidence construction (IMPORT), every digit at its source (Codex). a5 one physics derivation for c1. a6 the word check of the carried prose (L1, L2). a7 Figures A to D (Codex) and the block on established physics (Claude).
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "in part". The surveys' views: E: can start: from the census and III-search, with the IMPORT labels kept; F: waits on F4 (whether a 26D candidate may enter); the III-search part could start once bsm-pattern exists; D: the gate audit.
- [PROOFS] 3 GENERAL statements proved with no independent review named for them (review owed): `no_uniform_exposure`, `colour_cone`, `mode_floor_le_energy`.
- [PROOFS] 8 GENERAL statements with no section on a physics-proofs page (physics proof owed): `electric_energy_bound`, `mode_bound`, `mode_bound_eq_iff`, `empty_signal`, `no_uniform_exposure`, `colour_cone`, `single_mode_realizable`, `mode_floor_le_energy`.
- [PROOFS] 13 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `poisson_x90`, `receiver_force_image`, `factors_on_fibres`, `partner_thresholds`, `s065_combination`, `dictionaries_in_box`, `extended_composition`, `five_mode_counts`, `partner_floors`, `xi_cc_squeeze`, `sectorsLeft_proof`, `separated_electric`, and 1 more (PROOFS.json, filter by id).

**(b) Not solvable without a hint**

- [SPEC] - **(b) Not solvable without a hint: none.** What is not yet understood is a task for the mathematics or waits on observation: - **n1** the options an encounter offers the Collapse, so a candidate family's produced yield and a positive lower bound on its detectable rates (`pattern-overview` n3; `pattern-charge` n4; SITE D4). The odds are settled (ODDS-1); the Collapse's workings stay out of scope (d1). The author (30 November 2026): "After the decay, all standing waves/energy needs to be part of a valid particle." (HINT). Catalog: searched "which options an encounter offers the collapse: the production rate of a new particle in a collision"; nearest MSG:932, MSG:1351, MSG:1095; and "positive lower bound on the detectable rate of a candidate family, production map"; nearest `Pilot.Leaf.P4.R_lower_bound`, `exposure_excludes` (the relationship named, none supplies it). - **n2** one history whose seven readings are a given list (`pattern-overview` n2), so no seven-space candidate is demonstrated. Catalog: as `pattern-overview` n2. - **n3** which domain is physical, D-SPACE or D-JOINT (EP-12; `attr-standing-waves` 3.7). The author (30 November 2026): "The science can tell us". A separated fractional whole, verified, would select D-JOINT; the observations that bear on it are S027's nine lines with events and its printed candidates (`pattern-charge`'s check, C9), each at its own reduction. Catalog: as `pattern-overview` n1. - **n4** whether a whole of electric step 0 couples to light in any other way (its overlap with light: the overlap has a type only, GEO-X-10; the 26-dimension work left it "Not computed"). Catalog: searched "a neutral whole with empty electric wave: does it couple to light, overlap with light of a dark candidate"; nearest MSG:700, MSG:965, MSG:116 (none carries it). - **n5** the stability of each candidate: `collapse-decay` 3.4 states it; a candidate's separating options wait on n1 and n2. Catalog: searched "is a candidate whole stable: separating options of a whole not yet observed"; nearest MSG:968, MSG:112, GEO-X-8 (none computes it). Searched (`git grep -i --no-index`, both archives): "future particle|new particle|predict(ed)? particle|undiscovered|could exist|beyond the standard|graviton|axion|dark candidate|dark particle|26d|26-d|26 dim|higher energy particle" (msg_44, 76, 83, 106, 107, 141, 142, 330, 332, 713, 871, 1072, 1076, 1085 to 1087, 1090, 1109, 1326); "predict|dark matter|not couple to light|exclude|search" (the dark-matter messages, msg_151 to msg_556, are the first paper's cosmology, Part IX's). No question survives.
- [SPEC, read by program] it declares 0; it waits on no question.
- [02a] Question 29 [DECISION] Part VIII, 53, and Part IX, 59: may a new-particle candidate come from the 26D construction? (F4) Blocks: `bsm-new-particles`, `cosmology-list`. [= 04 A12 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 46), by the crosswalk of plan/02_MAP.md]
- [plan, by program] waits on: bsm-pattern (F) (its SPEC's list (b), with the join's waits that name an index id).
- [join, 4 December; superseded by its SPEC's list (b)] F4 (a candidate from the 26D construction) | the gate audit (D).

**(c) Lean proofs to write**

- [SPEC] - **(c) Lean to write (1):** c1, frozen now, Codex; held by `space-charge` as its card c6 (queue N1), listed here as a citation and written there.
- [PROOFS] to state: `c1` (card c1 of `docs/bsm-new-particles/SPEC.md`).
- [PROOFS] to state: `modal_spectrum_realizable` (card c6 of `docs/space-charge/SPEC.md`).
- [join] Lean missing: gate audit; publication; physics proofs. [D]
- [files] Lean on file: read by program: 98 declarations named in its SPEC's gate tables are on file; plan\PROOFS.json ties 28 rows to it at statement level (proved 19, reviewed 7, to state 2)
- [files] proof gate: read by program: its SPEC's gate tables give GENERAL 9, INSTANCE 6, SPECIFIC 1 (names on file with a verdict; TR\docs\bsm-new-particles\SPEC.md); plan\PROOFS.json at statement level: GENERAL 9, INSTANCE 2, NOT YET THROUGH THE PROOF GATE 15, SPECIFIC 2
- [join, 4 December] proof gate: never checked [D]

**(d) Set aside by his word**

- [SPEC] - **(d) Set aside by the author (5):** d1 the Collapse's workings in a production or a decay: the author (1 December 2026): "We might want to put a note saying "How collapse works is out of scope of this document"." (registry 2.1); the totals kept (A3 item 5) and the odds stay in scope. d2 worked examples and toy calculations: the five-mode search at its settings, the nearest distances, the partners' floors, squeeze and thresholds, the zero-event Poisson exposure: the author (3 December 2026): "My expectation is we will ONLY include specific toy calculations of worked examples once the thoery is completed." d3 a constraint that would allow no internal standing waves we do not observe: the author (13 November 2026), asked whether that constraint and the prediction of new particles both stand: "Let's remove this. We've discussed it in other places. It's redundant and misleading." d4 the demand that a row be independently identified before it constrains (the Ξcc⁺ row constrains as listed): the author (1 December 2026): "yes to all 6 questions above.", item 3 of which, as the archive gives it, was "drop the "independent identification" demands, census rows as constraints". d5 the 26-dimension construction as a source of candidates: the author (2 December 2026): "1. We'll treat the 26D version as an earlier version which might provide hints." and "3. We'll treat the 26D as a previous version that might be a source of forgotten info or hints on what we can do."
- [SPEC, read by program] list (d): d1, d2, d3, d4, d5 (5 items; it declares 5).

## Part IX · Cosmology

### `cosmology-list` · Cosmology: the list of documents is to be decided

*SPEC:* `docs/cosmology-list/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 3 blockers (OBJ:GRANULARITY:K-X.13, GAP-KEY:cosmology-list:b1, GAP-KEY:Q04:A7); through object-granularity, unify-gravity.

*Proofs tied to it ([PROOFS]):* 28 at statement level (to state 4, proved 10, reviewed 14); 15 more at file level only (proved 2, reviewed 13). Gate, statement level: GENERAL 15, NOT YET THROUGH THE PROOF GATE 13.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (6).** - a1 **DERIVE-COSMO-EDGE** (T1, Claude, GR): IX-1 (i) to (vi) in the general case, from the files above at their checked states (corrections included: "Two surfaces, never one word"; (J) of `free_family_edges` empty; (D), (P) definitional); STOP-A tested for one point amount (msg_43; one point amount representing N passes the number test). Then CHECK (T2). - a2 **IX-2 (ii)**, the filter, frozen as c4 (held by `cosmo-shift`, its card c4 and its a3, since SERIES-ALIGN-9, queue CS2: cited here, frozen there once). - a3 The block above, written out per document after its derivation (Claude). - a4 The 29 observation rows re-read at their sources, each labelled raw or with a model inside (CO-01 to CO-04, CO-25 through a model), every digit and uncertainty as printed. - a5 Each document's list of common specific cases (D1): the background's evenness (IX-3); the observable universe by temperature (IX-1, needing a spectrum, d5); the photon at infinite redshift (IX-1 with Document 11, 3.8); past the edge (Document 11). - a6 The hints page: the author's cosmology words, word for word (secondary).
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "in part". The surveys' views: F: proposed 56 (what shifts a known spectrum) can start: IV-03's mathematics is free of paper 1; 54 and 55 wait on the causal-boundary alarm and on where Documents 10 and 11 sit; 57 to 59 wait on F3; 60 and 61 wait on the Geometry (object-geometry); A: waits on A1 (where Documents 10 and 11 go).
- [PROOFS] 1 GENERAL statements proved with no independent review named for them (review owed): `own_length_surface_equality`.
- [PROOFS] 4 GENERAL statements with no section on a physics-proofs page (physics proof owed): `limiting_tests_of_W`, `share_limit_same`, `what_an_observer_receives`, `what_an_observer_receives_along_paths`.
- [PROOFS] 9 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `AC_7_1`, `AC_7_1_Rij_as_printed_fails`, `AC_7_1_Rij_computed`, `AC_7_2`, `Ric00_flrw`, `Ric_flrw`, `Riem_flrw`, `W6_5_1`, `flrw_eq`.

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint (2; no new question: both are with the author).** - b1 **T_H.** Not yet understood: a definition of T_H that does not wait on the observable region and is one own reading for every observer (COLLAPSE-DOMAIN STOP-5; W-0051 reads it through the observable universe). Stops: IX-3's value; IX-1's edge needs only ε. With the author: `GR\FOR_CHRIS_WHEN_HE_RETURNS.md` Part 10 item 2 ("This is for you to think about, not a yes or no."); not asked again. Searched: "T_H|hbar/T|age of the universe" in CW and ARC: msg_317 ("ε is anchored at ħ/T_H"), msg_318, msg_1377 (his quotation of the session); with W-0051 (`ROOT_HINTS_v0.1.md` line 749), no definition. Catalog: searched "a definition of T_H that does not wait on the observable universe"; nearest COLLAPSE_DOMAIN_DERIVATION:STOP-5, P10, line 209. - b2 **"What small is"** (A7): Granularity's top frequency K-X.13, so E_cap's value (the form needs only 𝓜_max, msg_1247). Stops: the value of IX-3's depth. With the author (A7); not asked again. Searched: "what small is|top frequency|fundamental frequency" in CW and ARC: msg_1089, msg_1101, msg_1384, and msg_1385 ("Honestly, I'm not sure."); no value. Catalog: searched "the vacuum energy is finite only if the number of allowed standing waves is finite"; nearest OBJ:GRANULARITY:K-X.13.
- [SPEC, read by program] it declares 2; it waits on b1, b2 (= 04 A7 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 32)).
- [02a] Question 7 [DECISION] Index placement of the run's documents (Part I, Part IX). (A1; the same question as D-H4, which asks it for Documents 5, 10, 11 and 12 as numbered items or secondary documents under items 1 and 2.) Blocks: `gr-definition`, `gr-field-equations`, `gr-compared-einsteins-definition`, `gr-compared-our-definition`, `gr-benchmark`, `cosmology-list`. [= 04 B1 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 58), by the crosswalk of plan/02_MAP.md]
- [02a] Question 29 [DECISION] Part VIII, 53, and Part IX, 59: may a new-particle candidate come from the 26D construction? (F4) Blocks: `bsm-new-particles`, `cosmology-list`. [= 04 A12 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 46), by the crosswalk of plan/02_MAP.md]
- [02a] Question 30 [DECISION] Part IX: does your verdict of 21 November carry into the cosmology part, and is this the list? (F3) Blocks: `cosmology-list`. [= 04 A12 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 46), by the crosswalk of plan/02_MAP.md]
- [plan, by program] waits on: b1 | b2 (= 04 A7 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 32)) (its SPEC's list (b), with the join's waits that name an index id).
- [join, 4 December; superseded by its SPEC's list (b)] F3 (the list, and msg_332's verdict) | A1 (where Documents 10 and 11 go) | the causal-boundary alarm (FOR_CHRIS Part 3 item 2) for 54 and 55.

**(c) Lean proofs to write**

- [SPEC] **(c) Lean to write, in order (6 listed; c1 and c2 are citations of `unify-gravity` UG-1, UG-2 since SERIES-ALIGN-7, queue CR1; c4 and c5 are citations of `cosmo-shift` since SERIES-ALIGN-9, queue CS2, and c6 of `cosmo-earliest-registered` since SERIES-ALIGN-9, queue CE2, and c3 of `cosmo-registered-edge`, its card c1, since SERIES-ALIGN-10, queue C10-1; so none to write here; before, "so 1 to write here, c3", and before SERIES-ALIGN-9, "so 4 to write here"), each by the one Lean writer of ROOT-G.** - c1 **A citation** (SERIES-ALIGN-7, queue CR1, as SERIES-ALIGN-6 UG1 placed them): OE-1 to OE-5 are held by `unify-gravity` UG-1, cited, never ported twice; as written before, not to be run: Port OE-1 to OE-5 (`OverlapEdge.lean`) to `Proofs/General/RegisteredEdge.lean`, statements as checked. Inputs: the shares, clock rates, rods' rate, ε, E_cap, Λ_x, R(x) as named hypotheses. Pseudo code: copy; replace local `W` by `bridge_between_two_places`'s factor where it is the same; `#print axioms`. Test: builds; three standard axioms; the seven class witnesses kept as `example`, marked not load bearing. **Freezable now.** - c2 **A citation** (queue CR1): EdgeClock's statements are held by `unify-gravity` UG-2, cited; as written before, not to be run: Port `clock_map`, `free_family_edges`, `own_depth_reading` (and `depth_on_own_clock` as a definition-level lemma) with CHECK-EDGE-CLOCK's corrections to their docstrings and (J) dropped as empty. **Freezable now** (the corrections are the check's exact texts). - c3 **A citation** (SERIES-ALIGN-10, queue C10-1): held by `cosmo-registered-edge` (its card c1, R3.8), cited, written there only if its a2 finds that R3.8 is not given by substitution, and freezable after that a2; as written before, not to be run: `registered_edge_in_bridge_ratios`: IX-1 (i) to (iii) with only the ratio f_Q/f_P = exp(−W/C²) between two observers (no f → 1). Inputs: two observers' clock rates, W between them, E₀, ε, D8 as hypothesis. Pseudo code: from `registration_edge_of_every_observer` (I1), (I2), dividing out the observer at infinite distance; `clock_map` (X). Test: (I1) and (I2) as corollaries with f_A = 1. **Freezable after a1.** - c4 **A citation** (SERIES-ALIGN-9, queue CS2): held by `cosmo-shift` (its card c4, SH3.4), cited, where it is widened to lines of finite width (its conjuncts (iii) and (iv): under a filter the mean frequency over any interval stays inside that interval, so a line's centre moves at most across its width; a shift moves the mean of every line by the factor s), a strengthening; frozen there; as written before, not to be run: `filter_moves_no_line`: for every t ≥ 0 and S, (t·S)(ν) = 0 where S(ν) = 0; for every s > 0 the shifted spectrum's zero set is s times S's. Pure mathematics. **Freezable now.** - c5 **A citation** (queue CS2): held by `cosmo-shift` (its card c5, SH3.7, with what it needs listed there), cited; as written before: `shift_with_distance`: W along the light's path, read moment by moment, against the receiver's ruler distance, for an arrangement whose parts move apart. **Not freezable**: waits on the law at every moment of an arrangement that changes and on STUB-AT-ONCE-5. "the exact data will be provided with the output of lean proof shift_with_distance." - c6 **A citation** (SERIES-ALIGN-9, queue CE2): held by `cosmo-earliest-registered` (its card c6, ER3.1, ER3.2), cited, written there only if its a2 finds it is not a substitution, and freezable after that a2 (it does not need c3); as written before, not to be run, quoted with its overclaim: "`earliest_registered_depth`: for every s_γ(T) given as a function of depth, T* exists and is unique where s_γ is continuous and strictly falling through ε/E₀; one depth for two observers exactly where their clock rates agree (from c3). **Form freezable after c3**; its value waits on c5, b1, b2." Its "one depth for two observers exactly where their clock rates agree" said more than its carriers give (queue CE1, as at IX-3): on file, one start there, and equal depths on the observers' own clocks only where, in addition, the light times from it agree (`own_depth_reading` (O4)); the holder states that form in its F.1 and a1, and its card c6 holds no statement between observers. - IX-4 adds no Lean statement (a composition).
- [PROOFS] to state: `earliest_registered_depth` (card c6 of `docs/cosmo-earliest-registered/SPEC.md`).
- [PROOFS] to state: `filter_moves_no_line` (card c4 of `docs/cosmo-shift/SPEC.md`).
- [PROOFS] to state: `registered_edge_in_bridge_ratios` (card c1 of `docs/cosmo-registered-edge/SPEC.md`).
- [PROOFS] to state: `shift_with_distance` (card c5 of `docs/cosmo-shift/SPEC.md`).
- [join] Lean missing: everything for proposed items 56 to 61. [D, F]
- [files] Lean on file: read by program: 12 declarations named in its SPEC's gate tables are on file; plan\PROOFS.json ties 28 rows to it at statement level (proved 10, reviewed 14, to state 4); 15 more at file level only
- [files] proof gate: read by program: its SPEC's gate tables give GENERAL 9 (names on file with a verdict; TR\docs\cosmology-list\SPEC.md); names in a gate-table row whose verdicts the program cannot assign one by one: merge_of_own_surfaces, own_surfaces_one_iff_fdr_zero, own_surface_at_own_place; plan\PROOFS.json at statement level: GENERAL 15, NOT YET THROUGH THE PROOF GATE 13
- [join, 4 December] proof gate: Merge and Beyond GENERAL by brief (under REV-14); Gemini comparison metrics never checked. [D]

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by the author's word (5).** - d1 Paper 1 and its cosmology (wp24, the wp26 pages, wp28 to wp34, wp37): the author (25 November 2026): "Ignore paper number 1. Please make a note somewhere so we stop referring to it. Paper #1 has errors." The observation rows stay (data, not paper 1). - d2 The 26-dimension construction (EX1, DP1, TH1, CT1 of 20 November): the author (2 December 2026): "1. We'll treat the 26D version as an earlier version which might provide hints." - d3 How the Collapse works (the one joint state beyond what conservation requires of it): the author (1 December 2026): "We might want to put a note saying "How collapse works is out of scope of this document"." - d4 Invented names and forced models: the author (4 December 2026): "I don't want to make up words like "record" to give a name to something we don't understand." and "we don't want to force a solution of explanation". - d5 Worked examples and toy calculations (the temperature tables, the moving-apart picture of 18 November, the floor at the background light's temperature, the cap on temperature): the author (3 December 2026): "My expectation is we will ONLY include specific toy calculations of worked examples once the thoery is completed."
- [SPEC, read by program] list (d): d1, d2, d3, d4, d5 (5 items; it declares 5).

## Part XI · Library functions and reference

### `lib-axioms` · The axioms

*SPEC:* `docs/lib-axioms/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 5 blockers (OBJ:COLLAPSE:COL-10, OBJ:GEOMETRY:GEO-0, OBJ:GEOMETRY:GEO-X-6, GAP-KEY:Q04:B2, GAP-KEY:Q04:B6).

*Proofs tied to it ([PROOFS]):* 160 at statement level (proved 123, reviewed 37); 11 more at file level only (proved 1, reviewed 10). Gate, statement level: FIRST VERDICT ONLY 79, GENERAL 41, NOT GENERAL 26, NOT YET THROUGH THE PROOF GATE 9, SPECIFIC 4, INSTANCE 1.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (12).** - a1 The core table (T.2) from v0.6, the page's wording beside it where the page is ahead (cite both, say so), every line with one link (Claude: the core carries general relativity). - a2 A3.1 to A3.5 as one holder (T.3), A3.5 at `Conservation` with ROLLS-OCCUR at the input; the universal reading named only as degenerate. - a3 The secondary table (T.4), REGION-ACTION held beside it. - a4 The consistency rerun (T.5) of SA-1 to SA-8, FD, (L) and REGION-ACTION against the core as it stands and the general results, each row saying which of (i) to (iii) carries it; any contradiction is a HIGH-LEVEL ALERT told at once (Claude). - a5 The borrowed-physics procedure (T.6) written as the library's one statement of it; every IMPORT a document of the index meets passes through it. - a6 EP-1 to EP-15 and Part 6 (T.7) with X5, X7, X9 applied in the change list (Claude). - a7 Level 3 (T.8) and level 4's links (T.9). - a8 The read-only gate audit of the 86 FIRST VERDICT ONLY rows; the 26 NOT GENERAL by the four steps (T.10). - a9 The change list X2 to X10 (T.11), old and new text, for the author's yes (with B2's). - a10 The census's J line relabelled (T.3.4) and the "mass" entry's two holders (T.3.3), applied in this document; the files' next versions on his yes. - a11 The page's `check.py`: every quotation against its line, every Lean name against its file and line (`collapse_keeps_of_conservation` at :90), every link resolving, every id unique (Codex: software). - a12 Pictures P1 to P4 (Codex).
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "in part". The surveys' views: B: can start, with one thing it waits on: a single source (B1); C: cannot start yet: which edition is the source of truth (C2 for the frozen edition).
- [PROOFS] 4 GENERAL statements proved with no independent review named for them (review owed): `scale_closed_by_unmarked`, `photon_momentum`, `signed_binding`, `calibrated_packet`.
- [PROOFS] 5 GENERAL statements with no section on a physics-proofs page (physics proof owed): `no_coupling_no_action`, `scale_closed_by_unmarked`, `photon_momentum`, `signed_binding`, `calibrated_packet`.
- [PROOFS] 88 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `AA_2_11`, `read_speed`, `speed_at_boundary`, `speed_below_iff`, `continued_minus_one_law`, `crossing_interval`, `one_law_allows_inside`, `one_law_of_count`, `csA05_ruler_root`, `eq35_any_arrangement`, `gr37_interior_ruler`, `momentum_conserved`, and 76 more (PROOFS.json, filter by id).
- [PROOFS] 26 statements tied to it that a physics-proofs moved page marks NOT GENERAL; each moved page names the general proof (msg_1198: find every reference, find the general proof, replace, then scrub): `conservation_and_bianchi_do_not_imply_einstein`, `count_closes_iff_einstein_vacuum`, `einstein_corrected`, `function_keeps_both`, `static_constant_fails_both`, `published_sum_cannot_give_both`, `two_body_count_headline`, `gr_conservation_holds_identically`, `gr_conservation_passes_where_count_breaks`, `gr_definition_of_conservation_incorrect`, `schwarzschild_holding_acceleration_carries_function`, `schwarzschild_violates_static_constant`, and 14 more (PROOFS.json, filter by id).

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint (2), both already with the author:** b1 **04 B2** ("May the candidate edition become the axioms' source, version 0.7?"; `02a` question 31): what waits is the text in force for G3, SA-6, EP-1, EP-2 and A3's one holder, and FOR_THE_AUTHOR's items 1 to 5 (SA-4's general form; AN-5, held by `lib-anchors`; fourteen entries where the page is ahead; one-body lines, tied to his question 7 of 3 December; P0 in two files). Its default: v0.6 stays the source; the document cites both. b2 **04 B6** (the frozen edition, `02a` question 2): the edition's number and hash (FP-5's idea) wait on the controller's freeze after B2. Cited, not asked again.
- [SPEC, read by program] it declares 2; it waits on b1 (= 04 B2 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 67)), b2 (= 04 B6 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 75)).
- [02a] Question 2 [DECISION] The final pass before Parts II to IX. (C2) Blocks: `lib-axioms`; every document of Parts II to IX that calls the library. [= 04 B6 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 75), by the crosswalk of plan/02_MAP.md]
- [02a] Question 31 [DECISION] (Part XI, the axioms; and every document that cites an axiom.) May the axioms' source move to version 0.7 now? (B1) Blocks: `lib-axioms`; every document that cites an axiom. [= 04 B2 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 67), by the crosswalk of plan/02_MAP.md]
- [02a] Question 32 [DECISION] (Part XI.) Four more library entries? (B5) Blocks: `lib-axioms`, `lib-anchors`, `lib-functions`, `objects-framework`. [= 04 B7 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 77), by the crosswalk of plan/02_MAP.md]
- [plan, by program] waits on: b1 (= 04 B2 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 67)) | b2 (= 04 B6 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 75)) (its SPEC's list (b), with the join's waits that name an index id).
- [join, 4 December; superseded by its SPEC's list (b)] B1 (may the source move to v0.7) | C2 (the frozen edition).

**(c) Lean proofs to write**

- [SPEC] **(c) Lean to write (0).** None here (G2: every statement is carried elsewhere; G7: no claim of this document is left unproved). The "Proof to write" lines stay with their holders: SWA's proof from the Geometry (`attr-standing-waves`, DT-2); the tensor 𝖦_Q (`object-granularity`); C2 (`object-collapse`, DERIVE-C2); the spin sixths (A5, with the author); the joint closing of SA-8 (gap 17 (ii), `quark-up`); the general clock rate of a given distribution (Document 6, "Lean proof to come").
- [join] Lean missing: the lines marked 'Proof to write'. [B]
- [files] Lean on file: read by program: plan\PROOFS.json ties 160 rows to it at statement level (proved 123, reviewed 37); 11 more at file level only
- [files] proof gate: read by program: plan\PROOFS.json at statement level: FIRST VERDICT ONLY 79, GENERAL 41, INSTANCE 1, NOT GENERAL 26, NOT YET THROUGH THE PROOF GATE 9, SPECIFIC 4
- [join, 4 December] proof gate: as each carrier

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by his word (5).** d1 The first paper (25 November 2026: "Ignore paper number 1. Please make a note somewhere so we stop referring to it. Paper #1 has errors."): no axiom rests on it. d2 How the Collapse works (1 December 2026: "How collapse works is out of scope of this document"): A5 and NEAREST say that it occurs and which step, never how. d3 Worked examples until the theory is complete (3 December 2026: "My expectation is we will ONLY include specific toy calculations of worked examples once the thoery is completed."): X7. d4 SA-9 (1 December 2026: "It needs to go in the section of established physics which is not consistent with our physics."): EP-15. d5 Lines stated at an order, never the general calculation (3 December 2026: "I can't think of a valid reason to use an approximation. 'First order' and 'second order' imply approximations."): X9.
- [SPEC, read by program] list (d): d1, d2, d3, d4, d5 (5 items; it declares 5).

### `lib-functions` · The functions

*SPEC:* `docs/lib-functions/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): BLOCKED: through force-gravity-overlap.

*Proofs tied to it ([PROOFS]):* 168 at statement level (to state 3, proved 43, reviewed 122); 39 more at file level only (proved 13, reviewed 26). Gate, statement level: GENERAL 116, NOT YET THROUGH THE PROOF GATE 31, INSTANCE 13, FIRST VERDICT ONLY 4, NOT GENERAL 3, SPECIFIC 1.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (11).** - a1 P-1 (T.8): Codex writes the readers of T.2 to T.5 and steps 1 to 6, 8, 9 in a writable copy (software: it states and judges no physics, CODEX_CLAUDE_DIVISION section 2); Claude writes step 7 and the Part I reading (T.6) and checks every output. - a2 `tools\review_states.py`, one reader of review cells per declaration, called by `make_proofs.py` and P-1 (K1); then `make_lists.py` again, so that LISTS.md's "review owed" lines (65 for this id, `momentum_rate_eq_mismatch_sum` among them) carry only the rows no review names (Codex; Claude checks it against the published pills). - a3 The holder reading (T.4) and its first lists, for the controlling session (K2, K3). - a4 The gate reading (T.5), every verdict with its source line, a first verdict printed as one. - a5 The replay reading (T.3), after the dumps are made again (K6). - a6 The groups of one statement (T.5; K7), for each root's Lean writer. - a7 The relativity section and its list of differences (T.6) (Claude: general relativity). - a8 The objects' Exports (T.7), from the edition in force. - a9 The page and its data companion in the reference form, with its `check.py` (every pill derived again from the files and compared; every link resolved; the words and numbers checks; no row with an unlabelled premise shown without its UNTRACED) (Codex: software; Claude: the claim box, the opening and the block on established physics). - a10 The catalog indexes `FUNCTIONS.json` as rows of their own kind, so that `catalog_search.py` finds a function by words, symbols or Lean type (msg_1050) (Codex: software). - a11 The owed lists as work for each holder's next step, never written here: review owed (T5), physics proof owed (T6), gate audit owed (read only), class or premise labels owed at the holder.
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "in part". The surveys' views: B: what must change listed; the exports are the functions of Parts II to VIII; D: general_links.json and the verdicts file wait on LEAN-W3's hand-back; the cross-root library waits on D-H1.
- [PROOFS] 27 GENERAL statements proved with no independent review named for them (review owed): `covDiv_zero`, `clock_one_iff_fdr_integral_to_infinity_zero`, `same_clock_iff_fdr_integral_zero`, `causal_response_cycle`, `local_balance_no_exchange`, `momentum_every_time_local_balance`, `periodic_every_time_no_exchange`, `periodic_every_time_no_momentum_exchange`, `residue_same_along_zero_set`, `angular_momentum_conserved`, `free_amount_constant_derived`, `free_amount_rate`, and 15 more (PROOFS.json, filter by id).
- [PROOFS] 20 GENERAL statements with no section on a physics-proofs page (physics proof owed): `covDiv_zero`, `clock_one_iff_fdr_integral_to_infinity_zero`, `energy_factor_rate_zero`, `signed_count_crossing`, `signed_count_falling`, `signed_count_rising`, `time_without_bound_after`, `value_taken_after`, `value_taken_before`, `lengthOf_between`, `balanceOn_iff_clockStepOn`, `balance_iff_clockStep_anySpace`, and 8 more (PROOFS.json, filter by id).
- [PROOFS] 32 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `momentum_conserved`, `grConserves_zero_iff`, `exterior_agreement_is_the_function`, `not_updated_count_fails`, `round_fixed_number_not_empty`, `round_variable_empty`, `lift_expand_fall_cycle`, `two_surfaces_cycle`, `round_B_on_D_surface`, `round_chain`, `round_merge`, `round_own_surface_B_outside`, and 20 more (PROOFS.json, filter by id).
- [PROOFS] 3 statements tied to it that a physics-proofs moved page marks NOT GENERAL; each moved page names the general proof (msg_1198: find every reference, find the general proof, replace, then scrub): `conservation_and_bianchi_do_not_imply_einstein_lambda`, `schwarzschild_holding_acceleration_carries_function`, `schwarzschild_violates_static_constant`.

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint (0).** Already with the author and bearing on form only, each cited, not asked again: B10 (one Lean library or two; the default "hints only; no move until you answer"): the rows carry their root and their link, so an answer moves files and links, never a row; the Lean of one root calling a function of the other waits on it, a task of the documents of Parts II to VIII. B7 (Part XI's further entries; default yes, "added when each is ready"): the Exports stand here as rows pointing to their homes, whether or not the object files become entries of their own. B12 (the form of the library pages): its default, the reference form, is applied (F.6).
- [SPEC, read by program] it declares 0; it waits on no question.
- [02a] Question 32 [DECISION] (Part XI.) Four more library entries? (B5) Blocks: `lib-axioms`, `lib-anchors`, `lib-functions`, `objects-framework`. [= 04 B7 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 77), by the crosswalk of plan/02_MAP.md]
- [02a] Question 34 [DECISION] Part XI: where does the Lean of Parts II to VIII live, and as one library or two? (D-H1) Blocks: `lib-lean`, `lib-functions`, `lib-physics-proofs`; the Lean of every document of Parts II to VIII. [= 04 B10 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 83), by the crosswalk of plan/02_MAP.md]
- [join, 4 December; superseded by its SPEC's list (b)] D-H1 (one library or two).
- [plan, by program] met on file: "LEAN-W3's hand-back (for the new general files)" (GR\reviews\LEAN-W3_HANDBACK.md (04 December 2026, 12:16 Pacific Standard Time)).

**(c) Lean proofs to write**

- [SPEC] **(c) Lean to write (0).** None. The groups of one statement (a6) are removals by each root's Lean writer after every reference is moved (msg_1198's order), not new proofs.
- [PROOFS] to state: `acceleration_from_offset` (card F-4 of `docs/force-gravity-overlap/SPEC.md`).
- [PROOFS] to state: `charged_family` (card c3 of `docs/pattern-flavour/SPEC.md`).
- [PROOFS] to state: `kept_totals_allow_absence` (card C2 of `docs/attr-antiparticle/SPEC.md`; card OC-2 of `docs/object-collapse/SPEC.md`).
- [join] Lean missing: the newest general files and instances; any ROOT-L export (never gate-checked). [D]
- [files] Lean on file: read by program: plan\PROOFS.json ties 168 rows to it at statement level (proved 43, reviewed 122, to state 3); 39 more at file level only
- [files] proof gate: read by program: plan\PROOFS.json at statement level: FIRST VERDICT ONLY 4, GENERAL 116, INSTANCE 13, NOT GENERAL 3, NOT YET THROUGH THE PROOF GATE 31, SPECIFIC 1
- [join, 4 December] proof gate: the ROOT-G general files only

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by his word (5).** - d1 The first paper. The author (25 November 2026): "Ignore paper number 1. Please make a note somewhere so we stop referring to it. Paper #1 has errors." No row cites it as a source. - d2 Worked examples until the theory is complete. The author (3 December 2026): "My expectation is we will ONLY include specific toy calculations of worked examples once the thoery is completed." The library adds none; the published instances stay under their general rows as published. - d3 Lean that is not general. The author (3 December 2026): "If it is NOT general, then we need to (a) find all the references to it, (b) find the general proof, (c) replace (a) with (b) and then (c) scrub this lean proof and all references to it from our documents." Such a row is never a function; it stands in the replacement list until it leaves. - d4 Retired constructs as hidden functions. The author (1 December 2026): "These can be considered low level library functions which need to exist, but should be hidden so they don't distract from what's important". They form the hidden level. - d5 N5. The author (1 December 2026): "mark anything related to N5 as not solvable until de have fully defined N5." The four Targets goals PROOFS.json sets aside (`object-collapse` d2) stand with these words.
- [SPEC, read by program] list (d): d1, d2, d3, d4, d5 (5 items; it declares 5).

### `lib-anchors` · The anchors

*SPEC:* `docs/lib-anchors/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 5 blockers (OBJ:GEOMETRY:M3-e, OBJ:GEOMETRY:S-b, OBJ:GEOMETRY:X-k, OBJ:GRANULARITY:K-S.9, GAP-KEY:Q04:A7).

*Proofs tied to it ([PROOFS]):* 50 at statement level (proved 46, reviewed 4); 541 more at file level only (frozen 6, proved 522, reviewed 13). Gate, statement level: NOT YET THROUGH THE PROOF GATE 19, SPECIFIC 16, GENERAL 10, INSTANCE 5.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (11).** - a1 Level 1 (T.2) from candidate 2 section 2 and T.4, each row with every printed digit, its uncertainty and kind, unit, source and address (Claude: it carries the flags on GR1 and the axiom's unit). - a2 The series' one form (T.3) held here; `pattern-overview`'s paragraph and every document cite this holder. - a3 κ_Q by T.4.2: applied; `unit-electric-charge` item 1 and `quark-up` PORT 6 cite it; E18 for the anchors file. - a4 The register's table under the library's states (T.5): Claude writes the rows of `Constants.json` (fixed rows for κ_Q, s_Q and s_S as one s, C, G with their labels; oil, voltage, torsion, `cS_flip`, `cI_clock` as tests and history); then c1. - a5 The Layer 3 register (T.6), generated from the edition frozen at build time (Codex: software; Claude checks). - a6 Levels 2 to 4 (T.7), with the rebuilt DO-1 and IO-1 to IO-3 (Claude: the causal boundary and the premises of general relativity). - a7 The page's `check.py`: every evaluation of T.2 and T.4 recomputed at 80 digits, exact forms where rational, E19 included (Codex: computation). - a8 Docstrings (T.8): read-backs, instances, history (the patterns root's one Lean writer; Codex may draft; Claude checks). - a9 Holder tasks: AN-3 at home here, the Geometry's M3-e and X-k pointing here (H8); AN-11's list and registry 3.5's "the 24 of the Pilot and the rest of the 27" brought to the 22 (listed for the registry's next version, on the author's word as its earlier versions); `units-distance-velocity` a8 received (its secondary S4 points here). - a10 Under B14 (a)'s default, the electric article's anchor cards A.106 (`q_si_values`), A.107 (`q_separate_tests`) and A.130 (`q-O4.disjoint`) arrive here as checks of observations; the electric document links them (`space-charge` D3 draws the line). - a11 Errata E1 to E17 (`SOURCE_FILE_ERRATA.md`), E18 and E19, for the next versions of the anchors, observations and object files (the fix round; never in place).
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "yes". The surveys' views: A: can start: a full anchors file from the seven summaries' section 4, the Patterns pages' section A, Fundamental Units and Minimum-Collapse-Step (full precision); B: can start: its inputs are AN2, the three Layer 3 tables, AXIOMS_GR_v0.4 section 5 and OBSERVATIONS_v0.1; under no hold, and asked for in msg_1327; C: waited on Survey B's reading of ANCHORS_v0.2 against rule 11, which is now on file.
- [PROOFS] 8 GENERAL statements proved with no independent review named for them (review owed): `c_ranks`, `oil_alone_family`, `rank_no_rows`, `rank_of_li_rows`, `rank_of_minor`, `rank_of_selected`, `amplitude_symmetry`, `millikan_inverse`.
- [PROOFS] 8 GENERAL statements with no section on a physics-proofs page (physics proof owed): `c_ranks`, `oil_alone_family`, `rank_no_rows`, `rank_of_li_rows`, `rank_of_minor`, `rank_of_selected`, `amplitude_symmetry`, `millikan_inverse`.
- [PROOFS] 19 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `pi_bounds`, `sqrt_bracket`, `multiplier_family_preserves`, `physical_scale_count`, `sQ`, `cI_clock`, `cS_flip`, `fits_shift`, `fits_shift`, `coord_fixed_of_combination`, `dot_add_of_qdot_zero`, `exists_fit`, and 7 more (PROOFS.json, filter by id).

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint (1), already with the author:** **A7, "what small is"** (04 A7; `02a` question 28, the survey's E7; asked on 1 December as question 10; QVET_1 FX-2 and QVET_2 QU-3: ALREADY ASKED). What is not yet understood: which vibration registers AN-3, so every length in the theory's own units waits on it. Where it stops: registry 3.3, "not yet registered"; AN-3. His words on file do not answer it (5 December 2026: "Honestly, I'm not sure."). Cited, not asked again, not decided: `units-distance-velocity` 3.3 holds both readings, and every statement here holds on either. *Waits on observation, no question* (the author, 27 November 2026: "We can fix as long as there are parameters to fix."): AN-5 for a named arrangement (with Document 6's 6.5, a derivation of `gr-field-equations`), AN-6 (DO-18), AN-9 (DO-6), the 22 (each its reading), CA-1, CA-2.
- [SPEC, read by program] it declares 1; it waits on A7 (= 04 A7 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 32)).
- [02a] Question 28 [HINT] (All numerical items of Parts VI to VIII) Registry entry 3.3, "what small is", has no vibration registered. (E7) Blocks: the six `quark-*`, `force-strong-overlap`, `unify-strong`, `lib-anchors`, `object-geometry`. [= 04 A7 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 32), by the crosswalk of plan/02_MAP.md]
- [02a] Question 32 [DECISION] (Part XI.) Four more library entries? (B5) Blocks: `lib-axioms`, `lib-anchors`, `lib-functions`, `objects-framework`. [= 04 B7 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 77), by the crosswalk of plan/02_MAP.md]
- [plan, by program] waits on: A7 (04 A7 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 32)) (its SPEC's list (b), with the join's waits that name an index id).

**(c) Lean proofs to write**

- [SPEC] **(c) Lean to write (1).** **c1 · the register regenerated** (`Pilot.P.Constants`; home here; ROOT-L). *Inputs:* a4's table (27 constants; five fixed rows with their library labels; 22 candidate rows; the test rows); and the `nAH` rows of `Pilot.P.InertiaHiggs` (instances of R-1 to R-4; SERIES-ALIGN-5, queue HG4; `particle-higgs` H-4): the `higgs` row enters at the database's digits as a constraint, and nAH, the Higgs's own mode and amplitude, a variable of a preparation and not a constant of a Form, is marked a preparation variable (or leaves the constants' unknowns); `space-inertia` keeps the aI, vI, κI rows. *Output:* the generated R-1 to R-4 on the library's table: every pair of points that reproduce the fixed values and read the same candidate values are equal in all 27; for every constant other than the five, every agreeing point has an agreeing partner differing in it; the per-space blocks to each `space-*`. *Pseudo code:* 1 the table, its sha256; 2 `gen_system.py`; 3 each theorem a call of `exists_fit`, `coord_fixed_of_combination`, `row_needed` or `fits_shift`; 4 kernel replay; 5 the printed axioms. *Test:* possible; the old table's theorems still hold as stated (history); "the exact data will be provided with the output of lean proof `Pilot.Split.P5.constants`." *Gate:* instances only (G2: no new general proof); G7: needed, since the exports' states rest on the library's anchors. *Freeze:* after a4. Codex runs the generator in a writable copy (software); the patterns root's one Lean writer builds.
- [join] Lean missing: nothing for the file itself. [D]
- [files] Lean on file: read by program: 100 declarations named in its SPEC's gate tables are on file; plan\PROOFS.json ties 50 rows to it at statement level (proved 46, reviewed 4); 541 more at file level only
- [files] proof gate: read by program: its SPEC's gate tables give GENERAL 8, INSTANCE 9, SPECIFIC 19 (names on file with a verdict; TR\docs\lib-anchors\SPEC.md); names in a gate-table row whose verdicts the program cannot assign one by one: InternalWaveSpeed.historical_electric_numerator; plan\PROOFS.json at statement level: GENERAL 10, INSTANCE 5, NOT YET THROUGH THE PROOF GATE 19, SPECIFIC 16
- [join, 4 December] proof gate: never checked [D]

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by his word (4).** d1 The first paper (25 November 2026: "Ignore paper number 1. Please make a note somewhere so we stop referring to it. Paper #1 has errors."): nothing here rests on it; frames A to D leave levels 3 and 4. d2 Cavendish's 1798 reading as the value of G: his "yes" (3 December 2026, msg_1225) to G as CODATA 2022 prints it; history only. d3 Worked examples until the theory is complete (3 December 2026: "My expectation is we will ONLY include specific toy calculations of worked examples once the thoery is completed."): SURF's predicted 20.8 % and 23.5 % at L/R = 0.3445 (a single body at a chosen ratio, for each power) stay out of the page; SURF is stated as the observation it is. d4 The Collapse's workings (1 December 2026: "How collapse works is out of scope of this document"): CA-2's p is a reading of the odds per attempt, never a derivation of how the Collapse works.
- [SPEC, read by program] list (d): d1, d2, d3, d4 (4 items; it declares 4).

### `lib-requirements` · The requirements of the proofs

*SPEC:* `docs/lib-requirements/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): BLOCKED: 1 blocker (GAP-KEY:lib-requirements:Q1).

*Proofs tied to it ([PROOFS]):* 4 at statement level (proved 1, reviewed 3); 0 more at file level only (none). Gate, statement level: GENERAL 3, NOT YET THROUGH THE PROOF GATE 1.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (7).** - a1 The page's text: sections 1 to 6 of the published page widened with R1 to R25 (T.2), the author's words quoted exactly and compared by program with his archive (Claude: it names L, the clock rate's edge of a formula and Einstein's approximation; CODEX_CLAUDE_DIVISION §1, test 1). - a2 One source text that builds the page and every REQUIREMENTS.md (the theory repository's too), L1 to L5 applied (Codex: software). - a3 The readmes of every folder of the theory repository with the pointer of R25 (`put_readmes.py`'s successor) (Codex: software). - a4 The checks: `check_words.py`, `check_numbers.py`, `check_local_links.py` and the quotation check (Codex: software; Claude reads every hit). - a5 Holders: `hk-testing` §3 ("The tests a result must pass") cites this page for the requirements and keeps its steps for readers (one holder: here); `PROOF_GATE.md`'s next version takes R3, R4, R10 to R19 and L1 (the controlling session). - a6 PROOFS.json: the five ties of T.5 leave this id (the controlling session's program). - a7 L1 to L5 told to the author with the release (For the author, "to know").
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "yes". The surveys' views: C: can start: widened from relativity to the whole theory, with the instance requirement (both on file as his words); B: published, and outside its region's change.
- [PROOFS] 1 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `band_reflect`.

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without his word (1).** Q1, a new requirement for his yes (For the author). Until he answers, the page states none of the four checks; nothing waits on it.
- [SPEC, read by program] it declares 1; it waits on Q1.
- [plan, by program] waits on: Q1 (its SPEC's list (b), with the join's waits that name an index id).

**(c) Lean proofs to write**

- [SPEC] **(c) Lean to write (0).** The page proves nothing; R1 to R25 bind every Lean proof.
- [join] Lean missing: nothing
- [files] Lean on file: read by program: plan\PROOFS.json ties 4 rows to it at statement level (proved 1, reviewed 3)
- [files] proof gate: read by program: plan\PROOFS.json at statement level: GENERAL 3, NOT YET THROUGH THE PROOF GATE 1
- [join, 4 December] proof gate: it is the gate

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by his word (4).** d1 The first paper (25 November 2026: "Ignore paper number 1."): never a source, premise or judge. d2 Worked examples until the theory is complete (msg_1184: "My expectation is we will ONLY include specific toy calculations of worked examples once the thoery is completed."), except by name (msg_1429: "yes" to Document 11's Worked Example II). d3 The Lean that is not general leaves the documents now and the public repository "in a later release" (msg_1199, answer 1). d4 Lean names that hold the retired word for the amount of energy: "rename them in a later release." (msg_1160).
- [SPEC, read by program] list (d): d1, d2, d3, d4 (4 items; it declares 4).

### `lib-lean` · The Lean proofs

*SPEC:* `docs/lib-lean/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): BLOCKED: through lib-requirements.

*Proofs tied to it ([PROOFS]):* 26 at statement level (proved 22, reviewed 4); 0 more at file level only (none). Gate, statement level: NOT YET THROUGH THE PROOF GATE 14, GENERAL 5, NOT GENERAL 2, FIRST VERDICT ONLY 2, SPECIFIC 2, INSTANCE 1.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (9).** - a1 P-L1 (T.6) (Codex: software; Claude checks the output against T.1 and T.2). - a2 The readme of `lean-proofs/general-relativity`, "What the proofs show" (lines 87 to 103): the specific cases msg_1198 orders scrubbed still stand there ("For one body the clock is F = 1 − L/r", "for two bodies the clock is 1 − q₁ − q₂", "across L the law gives a finite proper time …", "R₀₀ = 0 holds only for n = 1"); each replaced by the general statement with its link, in the next release (Claude: general relativity). - a3 `LEAN_MAP.md` line 30 names the first repository: ROOT-G is `lean-proofs`; add `Proofs/General/` and `Proofs/Instances/`. The Forces readme's reference to `Proofs.Odds.CurvedOdds` (line 111, "`general-relativity-lean-proofs`"; line 150, "not yet published", with a local path) points to `lean-proofs`, the path removed before Forces is published. - a4 Publication of the 235 local modules and the 10 changed files of T.2, each after T.3, by ROOT-L's one Lean writer, in one release of `particle-reconstruction-lean-proofs` (msg_831, msg_920). - a5 That repository's readmes: 54 of its 71 folders have none, and it has no `REQUIREMENTS.md` (R25; msg_1185 was applied to `lean-proofs` and `physics-proofs` only). - a6 The holders of T.5 to each root's Lean writer, references moved first. - a7 T.4's row in `lib-functions`; and the two docstrings of T.3 step 5 (`Quarks.Up.Inertia`, `Quarks.Up.Spin`) written as "The author (16 November 2026)", in the same release as a4 (a docstring only; no statement changes). - a8 One DataCite query for v1.2.0's DOI (msg_862 allows searching by the repository's address); then its README and CITATION (KL4). - a9 The gate audit of ROOT-L and of `Gemini/` (read only here; owed at each holder, T5): the join's "Lean missing" line.
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "in part". The surveys' views: D: the maps can be updated now; any Lean change in ROOT-L waits on the end of the v2.24.0 run's Lean work ('ONE Lean writer or Lean reviewer that builds at a time') and, for the layout, D-H1; the removal waits on D-H2; A: adding particle-reconstruction-lean-proofs to the library list can start.
- [PROOFS] 3 GENERAL statements proved with no independent review named for them (review owed): `free_amount_rate_still`, `chart_curvature_integral`, `circle_readings`.
- [PROOFS] 3 GENERAL statements with no section on a physics-proofs page (physics proof owed): `free_amount_rate_still`, `chart_curvature_integral`, `circle_readings`.
- [PROOFS] 16 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `W6_6_8_n`, `W6_6_8`, `premise7_factor`, `parting_q1q2`, `premise7_two_complex_solutions`, `setting_L_pos`, `round_L_pos`, `Pilot.MF.Check.bottom_totals_are_charges`, `Pilot.ForAll.bottom_totals_every_share`, `Pilot.Closed.T_EVENT_momentum`, `bump_smooth'`, `bump_smooth`, and 4 more (PROOFS.json, filter by id).
- [PROOFS] 2 statements tied to it that a physics-proofs moved page marks NOT GENERAL; each moved page names the general proof (msg_1198: find every reference, find the general proof, replace, then scrub): `conservation_and_bianchi_do_not_imply_einstein_lambda`, `deficits_add_vs_rates_multiply`.

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint (0 new).** With the author, cited, not asked again: **B10** = 02a 34 (where the Lean of Parts II to VIII lives, one Lean project or two; default "hints only; no move until you answer"): T.1 to T.5 stand on every answer; an answer moves files and links, never a row. **Q7** = 02a 8 (in which release the Lean that is not general leaves `lean-proofs`, and whether the same holds for `general-relativity-lean-proofs`; msg_1251 asked it restated, and it is open): G2 to G5 and G7 wait on it for the removal only. **B4** = 02a 6 (where the new documents live): msg_1428 says where the documents are built; it does not say where the Lean lives (KL5).
- [SPEC, read by program] it declares 0; it waits on no question.
- [02a] Question 6 [DECISION] Where the new documents live. (C8) Blocks: every document of Parts II to XI (its address and release); `lib-lean`, `lib-physics-proofs`. [= 04 B4 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 71), by the crosswalk of plan/02_MAP.md]
- [02a] Question 8 [DECISION] Part I and Part XI: your Q7, restated in full. (D-H2) Blocks: `gr-definition`, `gr-field-equations`, `gr-benchmark`, `lib-lean`.
- [02a] Question 34 [DECISION] Part XI: where does the Lean of Parts II to VIII live, and as one library or two? (D-H1) Blocks: `lib-lean`, `lib-functions`, `lib-physics-proofs`; the Lean of every document of Parts II to VIII. [= 04 B10 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 83), by the crosswalk of plan/02_MAP.md]
- [join, 4 December; superseded by its SPEC's list (b)] the end of the v2.24.0 run's Lean work | D-H1 (layout) | D-H2 (removal of what is not general).

**(c) Lean proofs to write**

- [SPEC] **(c) Lean to write (0).** None. The removals of T.5 and of Q7 are moves by each root's Lean writer, not new proofs; the general forms G4 and G5 need are obligations of their holders (`gr-definition`, `gr-field-equations`).
- [join] Lean missing: the gate audit of ROOT-L, Gemini and Odds; publication of the local Lean. [D]
- [files] Lean on file: read by program: plan\PROOFS.json ties 26 rows to it at statement level (proved 22, reviewed 4); it is the index home of 1 rows (Patterns/Finite/Roster.lean)
- [files] proof gate: read by program: plan\PROOFS.json at statement level: FIRST VERDICT ONLY 2, GENERAL 5, INSTANCE 1, NOT GENERAL 2, NOT YET THROUGH THE PROOF GATE 14, SPECIFIC 2
- [join, 4 December] proof gate: ROOT-G Proofs/General only

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by his word (3).** - d1 The author (3 December 2026): "Every lean proof must prove that it is general. If it is NOT general, then we need to (a) find all the references to it, (b) find the general proof, (c) replace (a) with (b) and then (c) scrub this lean proof and all references to it from our documents." Such a file is never indexed as a result here. - d2 The author (3 December 2026), on that Lean: "3. they leave the documents now. Replace them with a stub to the lean proof that will come when we write document 6." (and the repository "in a later release"): nothing leaves a public repository before Q7. - d3 The working reports: the author (3 December 2026), on "The physics proofs take their place for readers": "This is exactly how we want to do it now, and in the future." No report is published beside new Lean.
- [SPEC, read by program] list (d): d1, d2, d3 (3 items; it declares 3).
- [holds, text match] "3. they leave the documents now. Replace them with a stub to the lean proof that will come when we write document 6." (and the public repository "in a later release") (msg_1199)

### `lib-physics-proofs` · The physics proofs

*SPEC:* `docs/lib-physics-proofs/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): BLOCKED: through lib-lean.

*Proofs tied to it ([PROOFS]):* 254 at statement level (proved 254); 0 more at file level only (none). Gate, statement level: FIRST VERDICT ONLY 144, NOT GENERAL 100, GENERAL 8, SPECIFIC 2.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (8).** - a1 The 95 "Lean proof to come" links (T.1): each read against its file; where the file now holds the promised statement, the link names it and its line; where it does not, the link stays and names the statement still to come (Claude: general relativity). - a2 Pages for the 26 `Proofs/` files without one: those GENERAL by the gate first; a file that is not general gets a MOVED page with its table (as the 13 do) (Claude: general relativity). - a3 The 30 `Gemini/` files: after their gate audit (`lib-lean` a9; B10's second part, default "hints only"), the same choice as a2. - a4 The six GENERAL statements of T.4. - a5 ROOT-L: a page for each file as its holder's T5 is done, in the order of `plan\BUILD_ORDER.md`, at the path of T.3 item 3 (Codex where the division allows; Claude checks). - a6 The theory build's Lean: one T6 per document after its T5 and corrections (T.3). - a7 P-P1 (T.5) (Codex: software). - a8 The repository README's sentence "The folders here are the folders of the repository lean-proofs" widened when the second project folder is added; a readme in each new folder (R25).
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "in part". The surveys' views: D: physics proofs for published general statements that will not change (LEAN-OPEN §4.4) can start now; those of the six newest general files and the seven instance files wait on LEAN-W3's hand-back and REV-14 (their statements can still change).
- [PROOFS] 8 GENERAL statements proved with no independent review named for them (review owed): `covDiv_zero`, `lower_zero`, `clock_ratio_eq_fdr_integral`, `same_clock_iff_fdr_integral_zero`, `einstein_zero_of_ricci_zero`, `grSource_zero_of_ricci_zero`, `one_scale_loophole`, `static_constant_missing_share`.
- [PROOFS] 6 GENERAL statements with no section on a physics-proofs page (physics proof owed): `covDiv_zero`, `lower_zero`, `einstein_zero_of_ricci_zero`, `grSource_zero_of_ricci_zero`, `one_scale_loophole`, `static_constant_missing_share`.
- [PROOFS] 144 statements not yet through the proof gate or with a first verdict only (gate audit owed, read only): `christoffel_flrwT2`, `einsteinUp_flrwT2`, `flrwT2_apply`, `flrwT2_contDiff`, `flrwT2_det`, `flrwT2_symm`, `metricInv_flrwT2`, `one_mem_U`, `pd_christoffel_flrwT2`, `pd_einsteinUp_flrwT2`, `pd_flrwT2`, `ricci_flrwT2`, and 132 more (PROOFS.json, filter by id).
- [PROOFS] 100 statements tied to it that a physics-proofs moved page marks NOT GENERAL; each moved page names the general proof (msg_1198: find every reference, find the general proof, replace, then scrub): `christoffel_flrwT2_values`, `conservation_and_bianchi_do_not_imply_einstein`, `conservation_and_bianchi_do_not_imply_einstein_lambda`, `conservation_and_bianchi_do_not_imply_einstein_lorentzian`, `covDiv_einsteinUp_flrwT2`, `einstein_fails_at_every_point`, `einstein_flrwT2`, `einstein_flrwT2_00`, `einstein_flrwT2_offdiag`, `einstein_flrwT2_spatial`, `einstein_minkowski`, `flrwT2_isLorentzianOn`, and 88 more (PROOFS.json, filter by id).

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint (0 new).** With the author, cited, not asked again: **B10** = 02a 34 (where the Lean of Parts II to VIII lives, and whether its physics derivations go to `physics-proofs`; default "hints only; no move until you answer"): the pages are written on every answer; only the folder of T.3 item 3 waits. **B4** = 02a 6 (where the new documents live): it bears on the documents' links to the pages, not on the pages.
- [SPEC, read by program] it declares 0; it waits on no question.
- [02a] Question 6 [DECISION] Where the new documents live. (C8) Blocks: every document of Parts II to XI (its address and release); `lib-lean`, `lib-physics-proofs`. [= 04 B4 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 71), by the crosswalk of plan/02_MAP.md]
- [02a] Question 34 [DECISION] Part XI: where does the Lean of Parts II to VIII live, and as one library or two? (D-H1) Blocks: `lib-lean`, `lib-functions`, `lib-physics-proofs`; the Lean of every document of Parts II to VIII. [= 04 B10 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 83), by the crosswalk of plan/02_MAP.md]
- [plan, by program] met on file: "LEAN-W3's hand-back and REV-14 for the new files" (GR\reviews\LEAN-W3_HANDBACK.md (04 December 2026, 12:16 Pacific Standard Time); GR\reviews\REV-14.md (04 December 2026, 10:48 Pacific Standard Time)).

**(c) Lean proofs to write**

- [SPEC] **(c) Lean to write (0).** None: a physics proof proves nothing.
- [join] Lean missing: see must_change. [D]
- [files] Lean on file: read by program: plan\PROOFS.json ties 254 rows to it at statement level (proved 254)
- [files] proof gate: read by program: plan\PROOFS.json at statement level: FIRST VERDICT ONLY 144, GENERAL 8, NOT GENERAL 100, SPECIFIC 2
- [join, 4 December] proof gate: as each Lean file

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by his word (2).** - d1 The working reports, never published beside new Lean: the author (3 December 2026): "This is exactly how we want to do it now, and in the future." - d2 Worked examples: the author (3 December 2026): "My expectation is we will ONLY include specific toy calculations of worked examples once the thoery is completed." A page adds no worked example beyond the instance files its Lean already holds; a toy calculation inside a counterexample stays in a box marked not load bearing, as the published page with the worked fall does.
- [SPEC, read by program] list (d): d1, d2 (2 items; it declares 2).

### `lib-prompts` · The prompts

*SPEC:* `docs/lib-prompts/SPEC.md` (its four lists lead). 

*Where it stands ([files], `tools/plan_status.py`):* SPEC written. Build status (`plan/BUILD_ORDER.json`): READY.

*Proofs tied to it ([PROOFS]):* 0 at statement level (none); 0 more at file level only (none). Gate, statement level: none.

**(a) Solvable now**

- [SPEC] **(a) Solvable now (6).** - a1 P-R1 (T.5) and the rebuilt set (Codex: software; Claude checks every output against its source). - a2 The reading notes again on the rebuilt set (Claude). - a3 The index page in the reference form: each file, what it is, from which source and date; the published debates linked (Claude writes the opening; Codex the table). - a4 The block of T.3 (ii) at the head of each published step template, cleaned, word for word. - a5 The slips the notes list in the sources (`THEORY_STEP_BRIEFS.md` names `plan_BUILD_PLAN_AND_MASTER.md` where `THEORY_COMMON.md` names `03_BUILD_PLAN_AND_MASTER.md`; `PROOF_GATE.md` lists point 9 before point 8), listed for each source's owner; a copy never differs from its source except by the cleaning. - a6 Each later change of a standing file or template rebuilds the set before the next release (the program's run reads the sources' dates).
- [join, 4 December: a record; its SPEC's list (b) decides its waits, under (b)] can_start: "in part". The surveys' views: C: the cleaning program and the standing set can start; publication waits on C5.

**(b) Not solvable without a hint**

- [SPEC] **(b) Not solvable without a hint (0 new).** With the author, cited, not asked again: **B12** = 02a 33 = C5 (which prompts are published and in what form; "Defaults: a reference form; … the standing instructions and templates only"): T.1 applies the default; the individual briefs wait on its answer. **B16** (whether "How to test" names the AI products in each role; default: Codex named where the published debate is shown, no product for the other roles): the prompts themselves keep the products' names as sent (they are not persons; the notes' item 3.2).
- [SPEC, read by program] it declares 0; it waits on no question.
- [02a] Question 33 [DECISION] (Part XI, the prompts.) What to publish and in what form. (C5) Blocks: `lib-prompts`. [= 04 B12 (open: with the author; plan\04_QUESTIONS_FOR_CHRIS.md line 87), by the crosswalk of plan/02_MAP.md]
- [join, 4 December; superseded by its SPEC's list (b)] C5 (what to publish and in what form).

**(c) Lean proofs to write**

- [SPEC] **(c) Lean to write (0).** None.
- [join] Lean missing: nothing
- [files] Lean on file: read by program: none found on file by program (its SPEC's gate tables and plan\PROOFS.json); the join of 4 December names: not applicable
- [files] proof gate: read by program: no verdict on file (no gate table in a SPEC, no row in plan\PROOFS.json)
- [join, 4 December] proof gate: not applicable

**(d) Set aside by his word**

- [SPEC] **(d) Set aside by his word (2).** - d1 Review rounds before a document is ready: the author (3 December 2026): "We'll do all the physics before we ask for the Codex reviews. We'll only do the codex reviews where we're ready to have people review it." A debate's prompts are published with that debate, once run. - d2 The first paper: the author (25 November 2026): "Ignore paper number 1. Please make a note somewhere so we stop referring to it. Paper #1 has errors." Its prompts and its audit prompts are not published here; the standing note stays in `PHYSICS_RULES.md` as sent.
- [SPEC, read by program] list (d): d1, d2 (2 items; it declares 2).

## Working documents (not in the index)

Ids a specification proposes that `register.json` does not hold. The plan lists them; the public index shows a document only when it is published, and the author can stop that. Their own SPECs, where written, hold their lists.

- `cosmo-registered-edge` (IX-1, proposed by `TR\docs\cosmology-list\SPEC.md` line 28): *Each Observer's Edge of What It Registers Lies at a Finite Value of the Integral of f · dr Set by the Quantum's Own Energy, and Observers, Even Observers Who Share a Time, Share an Edge Exactly Where the Integral of f · dr Between Them, the Work That Changes Their Motion Included, Is Zero*. Where it stands: SPEC written. SPEC: `docs/cosmo-registered-edge/SPEC.md`.
- `cosmo-shift` (IX-2, proposed by `TR\docs\cosmology-list\SPEC.md` line 29): *Every Frequency and Every Duration an Observer Receives from a Place Is Shifted by One Factor, Set by the Integral of f · dr Between Sender and Receiver with the Work That Changes Their Motion, and No Filter of What Is Registered Moves a Line*. Where it stands: SPEC written. SPEC: `docs/cosmo-shift/SPEC.md`.
- `cosmo-earliest-registered` (IX-3, proposed by `TR\docs\cosmology-list\SPEC.md` line 30): *Where What Each Observer Registers Starts: Along Every Light Path into the Past, the Depth on the Observer's Own Clock at Which the Share Reaches the Smallest Transition over the Quantum's Own Energy, the Same for Observers Exactly Where the Integral of f · dr Between Them Is Zero (the same start, a*. Where it stands: SPEC written. SPEC: `docs/cosmo-earliest-registered/SPEC.md`.
- `cosmo-unregistered-amounts` (IX-4, proposed by `TR\docs\cosmology-list\SPEC.md` line 31): *What Every Observer's Law Holds That No Quantum It Registers Shows: Amounts Whose Quanta Lie Beyond Its Edge and Wholes That Do Not Couple to Light, Each Read in That Observer's Own Units, Set Beside the Observed Accelerations*. Where it stands: SPEC written. SPEC: `docs/cosmo-unregistered-amounts/SPEC.md`.

## Sources

- index: `TR\register.json` (sha256 4f1dce8ca6b320557541629a77bc59d35c02935c3eea971f0b7d3bc208d45586)
- proofs: `TR\plan\PROOFS.json` (sha256 bba6228f8a1cc948a38129430d085658c3db831ab155813a3e4b0ba4510e3c72)
- documents_join: `TR\plan\DOCUMENTS.json` (sha256 2c4bdd11a2522292c7d03781fe0cbeda5e6c6618e3d67f81d8c90ccfe92f04b0)
- questions: `TR\plan\02a_MISSING_AND_SECONDARY.md` (sha256 52be8c1100694fdae65575ae01498c684505b7cf7a6b41449e5026502fe420ed)
- SPEC attr-amount-of-energy: `TR\docs\attr-amount-of-energy\SPEC.md` (sha256 039a1a1f02fa05cdc6223c71d82d8754f9bdf4d9cab284308c24c95d76825770)
- SPEC attr-antiparticle: `TR\docs\attr-antiparticle\SPEC.md` (sha256 9e0d1ed16fc62fd4863accf9aff63d1e68ac520be5df025fc6303738381ca1c0)
- SPEC attr-exclusion: `TR\docs\attr-exclusion\SPEC.md` (sha256 7cb30da76e89055d5c34bf73ecb13b8cd62f3beb9115ef38cb7b1db6b0ccbb02)
- SPEC attr-handedness: `TR\docs\attr-handedness\SPEC.md` (sha256 294c56b42a5782a31ca145d3c854f373aec64c60a7dde1353bf9b38e70baf9f6)
- SPEC attr-magnetism: `TR\docs\attr-magnetism\SPEC.md` (sha256 06dd68d02fe0f1f0ba1d5519f133aceb3f1d6de3fd925978aa0857c7ed0d9009)
- SPEC attr-mixing: `TR\docs\attr-mixing\SPEC.md` (sha256 4afff0ad9d49430aa516f786d587d34f5f66a16995c23909655120788eec9d49)
- SPEC attr-standing-waves: `TR\docs\attr-standing-waves\SPEC.md` (sha256 bd31101620d9ac5509f1e3aca01e1f6fa24bd05975afad5854d5ac66a3b7c9f5)
- SPEC bsm-new-particles: `TR\docs\bsm-new-particles\SPEC.md` (sha256 df965d2579fa60e39429c862df28b040f3cddfb6c6d97086b029cf4b155c37cc)
- SPEC bsm-pattern: `TR\docs\bsm-pattern\SPEC.md` (sha256 0674baa883cc4f91209490ff118959873e622f4323aea7ace24553c34f0f6415)
- SPEC build-particle-overview: `TR\docs\build-particle-overview\SPEC.md` (sha256 f411b3d1fd573b3eb6c4540761e56883643bc1119a3274bffafd1ca498cdd89d)
- SPEC collapse-decay: `TR\docs\collapse-decay\SPEC.md` (sha256 1bc8435a3ab11351f60bef797f05db6fbf92f555024ccb2c41ee2236ebbcb8f1)
- SPEC collapse-fusion: `TR\docs\collapse-fusion\SPEC.md` (sha256 2174376a3caa304beed41ef452c55756751a3a7f0a990cca7195dfa003d4651a)
- SPEC collapse-minimum-step: `TR\docs\collapse-minimum-step\SPEC.md` (sha256 cbaf0faa08690577fcfff95b5f7a063c0cf3698429b0c0d6b8124a7f6335893c)
- SPEC collapse-velocity: `TR\docs\collapse-velocity\SPEC.md` (sha256 76c15f35b4905df0b382d075289d3198050a55c61bb4887d9faadfafc2b487f3)
- SPEC cosmo-earliest-registered: `TR\docs\cosmo-earliest-registered\SPEC.md` (sha256 f997b5baddae45e998a9963fe8d05e632bb8d78462d05429a8fd4b4a8a24e85f)
- SPEC cosmo-registered-edge: `TR\docs\cosmo-registered-edge\SPEC.md` (sha256 651483303ba4f2eba96f80b8b61c8570b56f6dfb76984d18cb557c3ac6b8a93c)
- SPEC cosmo-shift: `TR\docs\cosmo-shift\SPEC.md` (sha256 9541df1b818d9242955b0601511554ef18f46d264b5419e9e0d029a28b2af99c)
- SPEC cosmo-unregistered-amounts: `TR\docs\cosmo-unregistered-amounts\SPEC.md` (sha256 a38f42437f8ad9a0d12e9239d4dc9953dd033b64b05bbadf72b60e9aa543af33)
- SPEC cosmology-list: `TR\docs\cosmology-list\SPEC.md` (sha256 14c3af6e20c94b1272ad153668231fb5e8f79b4034039c783faeb3b5f797714b)
- SPEC force-carrying-excitation: `TR\docs\force-carrying-excitation\SPEC.md` (sha256 044df46900e6a373b111f855043dab4867747980d994b1991136aa3007db8758)
- SPEC force-electrostatic-overlap: `TR\docs\force-electrostatic-overlap\SPEC.md` (sha256 f7b24c3d4b0cd2b50f8d658bba432e84f4df698e739b4b1f789e923dd05dc0a3)
- SPEC force-gravity-overlap: `TR\docs\force-gravity-overlap\SPEC.md` (sha256 c95f5fc334d402a900d3536497684946a9a136e9499655279ca2fab17c8016c3)
- SPEC force-strong-overlap: `TR\docs\force-strong-overlap\SPEC.md` (sha256 51bdb73058b0c4b0bb486866c8a4487e8f3c2e2c3e43e2eda2e49a854f52cc7c)
- SPEC force-weak-overlap: `TR\docs\force-weak-overlap\SPEC.md` (sha256 a3866220a47a4bc4af3f9c2dfe563578f97ba07b4c6e6e47420266f38b0ac359)
- SPEC geometry-baryon-constraints: `TR\docs\geometry-baryon-constraints\SPEC.md` (sha256 9d88dcf3cda302b6d952c3f12296e07baf2828700ffb2808acb32005ef1c6743)
- SPEC geometry-where-when-what: `TR\docs\geometry-where-when-what\SPEC.md` (sha256 a615eaa7ef9e48145f572edf49480061273f38b8f534643c93561bfd72231ad5)
- SPEC gr-benchmark: `TR\docs\gr-benchmark\SPEC.md` (sha256 8cc207492b6e2051f1155d7ed99a2041a637dc66a24efee8fe91e9fab4bdf7f3)
- SPEC gr-compared-einsteins-definition: `TR\docs\gr-compared-einsteins-definition\SPEC.md` (sha256 df01c64d74b6d6964c30e0434272a4cd7693fcedb298b5ee6e6d3c3958486fc8)
- SPEC gr-compared-our-definition: `TR\docs\gr-compared-our-definition\SPEC.md` (sha256 f07e68084e2a2c4d99dbe5867f6ce6b796fd09c21451cf4a8372c564328a9f5f)
- SPEC gr-definition: `TR\docs\gr-definition\SPEC.md` (sha256 6dfa399fe406e24ce80b07b2cba8b1e902de1c5550e860b31dfd54b3043fae9d)
- SPEC gr-doc10-causal-boundary: `TR\docs\gr-doc10-causal-boundary\SPEC.md` (sha256 5074393bbbd6c92f167bd8655435585d419e60b45e854c52d9c934e6027d1d3c)
- SPEC gr-doc11-beyond: `TR\docs\gr-doc11-beyond\SPEC.md` (sha256 1887d1d9438eb2a74bdac0fd444505f6d2c10abc3afc0c3600933ceed9091c36)
- SPEC gr-doc12-real-systems: `TR\docs\gr-doc12-real-systems\SPEC.md` (sha256 eb0ac2e734ef687458054fc3696e4f12a2a08775282987c73000fde376527659)
- SPEC gr-doc5-at-once: `TR\docs\gr-doc5-at-once\SPEC.md` (sha256 e763e0703b29943f2fb4d11a5e2c5159ce4715f786d1168a8b70395de4141c3d)
- SPEC gr-doc9-round-star: `TR\docs\gr-doc9-round-star\SPEC.md` (sha256 5e9712d396d483c4baf54beab779de81540149e5eaf85e0ccebed3fdf77d18c7)
- SPEC gr-field-equations: `TR\docs\gr-field-equations\SPEC.md` (sha256 ac9be88725555a916ed6cb0d1ae7ca59b3b5b05ce72231afecf6cbde3f3dbd98)
- SPEC granularity-the-grain: `TR\docs\granularity-the-grain\SPEC.md` (sha256 9af8b3868605743eb38bb58c7d6c4e228ccecb24f3ccafda8daf38f17663c626)
- SPEC hk-gaps: `TR\docs\hk-gaps\SPEC.md` (sha256 7e1c39096f93cbaba3c17986542e56de611dbb4ea4bbb8716425d0ac21e82ee2)
- SPEC hk-setup: `TR\docs\hk-setup\SPEC.md` (sha256 8ed950d1427806f3969f7ced9240a7add8aa48d1715b0a7883dbecfdd3552014)
- SPEC hk-testing: `TR\docs\hk-testing\SPEC.md` (sha256 e590365303685586448d7c9585d3d0c5d60f8fa7b0f6036ab7b796a0f7aeb089)
- SPEC hk-verification: `TR\docs\hk-verification\SPEC.md` (sha256 9f29f867380c13145ad6c4b3b9285b1cf11bf0e0b280a0ae6cbe1a01a0322e7b)
- SPEC lib-anchors: `TR\docs\lib-anchors\SPEC.md` (sha256 547994bea83e58d2130b8c3f4f1e7587a437f0ee2438771424489bffeb53a3b7)
- SPEC lib-axioms: `TR\docs\lib-axioms\SPEC.md` (sha256 a41a7f217f7a65e80e3f226f0a1f1fc9b6bdbc309e2c10f5296e68c75f778b23)
- SPEC lib-functions: `TR\docs\lib-functions\SPEC.md` (sha256 a7fca6069452007a48dc0abc63d9242246ba67573dde85e35f63190b8742fb16)
- SPEC lib-lean: `TR\docs\lib-lean\SPEC.md` (sha256 6cd152a12fbe2639a87ed6b61ae8fcf2d1e91365e27af2584c8ff0014e20f3f1)
- SPEC lib-physics-proofs: `TR\docs\lib-physics-proofs\SPEC.md` (sha256 a7e94453b4b7ea9439db42aedd9bc7bdfe2c531093462e7e47162c46ac4b95d0)
- SPEC lib-prompts: `TR\docs\lib-prompts\SPEC.md` (sha256 23c9c9a73f0952a90e41ddbd4cd060b1e8ab60e00060d05c27f87506592d4b1d)
- SPEC lib-requirements: `TR\docs\lib-requirements\SPEC.md` (sha256 28a3acdb08403e5052bd20004b4b59657dc9a35c1d617d99184124e28b52bc08)
- SPEC momentum: `TR\docs\momentum\SPEC.md` (sha256 897880b22387244b3a93875d0572710bb1bec3c84f5b6f0ea114ae66dda8b8db)
- SPEC object-collapse: `TR\docs\object-collapse\SPEC.md` (sha256 f3b1e321d4a94993253d88f6e3a35b9a3d2b5d4c3adbe34dfca1281cd8ca3f1d)
- SPEC object-geometry: `TR\docs\object-geometry\SPEC.md` (sha256 ba1e1ee1edff3d1da18925d093e645eb923c24d4adc32d8760fd41f697ab4f8f)
- SPEC object-granularity: `TR\docs\object-granularity\SPEC.md` (sha256 1353663f7cbfdc7951dfa67b302929436917e5c23c839183f2f7eafbf64ab844)
- SPEC objects-framework: `TR\docs\objects-framework\SPEC.md` (sha256 a36313c2e133f035af3acc698317a4e7d0ff89719348ae999137266d0f333ee7)
- SPEC particle-electron: `TR\docs\particle-electron\SPEC.md` (sha256 e38de7533dcd80f89c3613ed7ee32d2fba4a35a67b8afbf3723ca69ba2fe1a1e)
- SPEC particle-electron-neutrino: `TR\docs\particle-electron-neutrino\SPEC.md` (sha256 70e7d159578139ff2ef882cfb423f184e4d773ea28943ad86ba55628778bf2e9)
- SPEC particle-gluon: `TR\docs\particle-gluon\SPEC.md` (sha256 cf40bebc1bfc9665e246511ad00b81c22e8dd1dbc1fd4f251feb1477a199ad1e)
- SPEC particle-higgs: `TR\docs\particle-higgs\SPEC.md` (sha256 d7fe4a108cd8cb6b14c981d4442554bdc64398a451f11c42c631bd27e89e44e5)
- SPEC particle-muon: `TR\docs\particle-muon\SPEC.md` (sha256 6d5270441e8c6704459b539d1145a1f86d71134acc0425caba781bb0bb68869c)
- SPEC particle-muon-neutrino: `TR\docs\particle-muon-neutrino\SPEC.md` (sha256 3d3597e73f0a5e3865fd92ec9d61675b5818587bca1ef6030cb337b51ec4b6ab)
- SPEC particle-photon: `TR\docs\particle-photon\SPEC.md` (sha256 080a1fae488432b61f58c7efb9453bc4126e48d1a002db12baa8bf8ae64ed0e1)
- SPEC particle-standing-waves: `TR\docs\particle-standing-waves\SPEC.md` (sha256 2f33cfac55ab80758bdb9276883acb521e13aacb76ac955c608f6d8786c2029f)
- SPEC particle-tau: `TR\docs\particle-tau\SPEC.md` (sha256 0ed32f789003dda590cccbe5d0266415608b868ae4bd9cfcdb27fcf8899b9a02)
- SPEC particle-tau-neutrino: `TR\docs\particle-tau-neutrino\SPEC.md` (sha256 8dc364e166e14141a5c261ac76b9f339bffe4e1d6850dacb39539d47a29c5cea)
- SPEC particle-w: `TR\docs\particle-w\SPEC.md` (sha256 ae164bb45ffd44e23c462dd51c2c6ac6558afd6494b1358d27bf1e3f458db6ec)
- SPEC particle-z: `TR\docs\particle-z\SPEC.md` (sha256 b6ad36ce9cf4d4c4661326e8d60282e47e2d6262f810072fad6f9e0cd7815778)
- SPEC pattern-charge: `TR\docs\pattern-charge\SPEC.md` (sha256 c97de7e96fcbf200b9a8171029785c7989b9bf4b7e4f373cfc3774dd2c21056c)
- SPEC pattern-charge-coupling: `TR\docs\pattern-charge-coupling\SPEC.md` (sha256 4e83e20176df97f801dc718702b1621b5f5fd7a6f8e693c802c361f2ff333c21)
- SPEC pattern-colour: `TR\docs\pattern-colour\SPEC.md` (sha256 bbb8171cfdca31d73437460008e8ef6af3b5aafba9d7b1e8ecd4278927d2d8dc)
- SPEC pattern-flavour: `TR\docs\pattern-flavour\SPEC.md` (sha256 69d2b39f1a77735e806328294318ba1c71a9a9be8a9d06affd1fd9228c368c87)
- SPEC pattern-gravitational-coupling: `TR\docs\pattern-gravitational-coupling\SPEC.md` (sha256 87adf3b3b25b0ac5e31c517f6fdcd2eabb9aad582e3a83b72aee2078e6612fcc)
- SPEC pattern-inertia: `TR\docs\pattern-inertia\SPEC.md` (sha256 a3fe7dc9a5e45aaabf5355f3ca54cdbb3268a6f3687e67e2a76efdb2d88dfa7b)
- SPEC pattern-overview: `TR\docs\pattern-overview\SPEC.md` (sha256 c17283320000baaf79fab474375f289b6e74c0744a94ca0f7fb232566c6ff708)
- SPEC pattern-spin: `TR\docs\pattern-spin\SPEC.md` (sha256 b121ffcd5695402acd205b921875cb450a9f147e4fd97496dd3b291ec92f95e3)
- SPEC quark-attributes: `TR\docs\quark-attributes\SPEC.md` (sha256 a87eb2fe74f7d38cad16f8851073643761fea135ca769ad62db884b40b723644)
- SPEC quark-bottom: `TR\docs\quark-bottom\SPEC.md` (sha256 753bae4662d91b8fe9ab7473e463b0e11ad52d7e2d4aa6834144f6e4da31f665)
- SPEC quark-charm: `TR\docs\quark-charm\SPEC.md` (sha256 9b8e62f9d910c24790fffac07531307d63f415243b43b99fb6c83b6d2322a797)
- SPEC quark-down: `TR\docs\quark-down\SPEC.md` (sha256 e97fc0b69e001f1b18445a591760328677b0c9096f5e7a9fcf53703d323c59c8)
- SPEC quark-strange: `TR\docs\quark-strange\SPEC.md` (sha256 d8cd69402f5b4fca29caaecad43c230d81c89e340d1081500491277def40f909)
- SPEC quark-top: `TR\docs\quark-top\SPEC.md` (sha256 9d67a6a872898210b9f6aaa251a53054db243de03646ced4ecd4cc701d82e0de)
- SPEC quark-up: `TR\docs\quark-up\SPEC.md` (sha256 a43daab6256a429dd455c032ce7d8e66749b68067b7c56847eb565a0f4b4a08d)
- SPEC space-charge: `TR\docs\space-charge\SPEC.md` (sha256 369d0d887c58954638ffe905c0a951471be5eab83aa301055e3b4c27b8e9c251)
- SPEC space-charge-coupling: `TR\docs\space-charge-coupling\SPEC.md` (sha256 a0c6b0fb724382d409bb3b47c55d85c3ccff5604d74a842a0760cffa5c4f4041)
- SPEC space-colour: `TR\docs\space-colour\SPEC.md` (sha256 fd7ed9c3b9d4ad0d99eab1f8741756a9308e4726267449aeb1cd57a8a838d0b6)
- SPEC space-flavour: `TR\docs\space-flavour\SPEC.md` (sha256 d94c82c7eb2229f7fa56cc9d9de22c17fe842b33c3a88e8cb69c6e2add30fa2d)
- SPEC space-gravitational-coupling: `TR\docs\space-gravitational-coupling\SPEC.md` (sha256 23db4e6e3e9684719595b6a3eb1e3aba2ba91c3e36781c20ee28df890ae3141b)
- SPEC space-inertia: `TR\docs\space-inertia\SPEC.md` (sha256 7a4765210740f6688ce56f024c8a831730bb752ebb9ecca1edd2e9314f4be54e)
- SPEC space-spin: `TR\docs\space-spin\SPEC.md` (sha256 5b56006a74d4d59f30ad1e8c25b1cc2de64fe7dd3df41e06740cbc8f2898d7c8)
- SPEC unify-electrostatics: `TR\docs\unify-electrostatics\SPEC.md` (sha256 3b0dbe3dea270f699de6a128e8f6ad460ececf8f98b2b0a457995e9ab392e805)
- SPEC unify-gravity: `TR\docs\unify-gravity\SPEC.md` (sha256 ea230ceb4e0cf17222409e4c7df55631bb1836e1eed528f87223dac077484c54)
- SPEC unify-strong: `TR\docs\unify-strong\SPEC.md` (sha256 7b98ba69c47ef26b5275d0fed0a67b3d86216e865276ec2401bd2a0ed2fbf0ab)
- SPEC unify-weak: `TR\docs\unify-weak\SPEC.md` (sha256 b73c9b246803482a580f48ba33e8728e8cfeb2f480e2bcbd62254b44a97af472)
- SPEC unit-electric-charge: `TR\docs\unit-electric-charge\SPEC.md` (sha256 ad67e4e28c7da47769df7741ba57289da6bb2990fb7e1a2bdc96e438ec99ec97)
- SPEC units-distance-velocity: `TR\docs\units-distance-velocity\SPEC.md` (sha256 cf68d37da2836bacefb41b80a09209b67f66403ecc28415761da2b5299ee902e)
- SPEC wf-born-rule: `TR\docs\wf-born-rule\SPEC.md` (sha256 30360f71d80d02b3202bc85be0b56a3af67fec6fc79ce5bd147e41c8e941725f)
- SPEC wf-curvature: `TR\docs\wf-curvature\SPEC.md` (sha256 5662588aeb9623a4c1628b73e734a676c93629d3ff3ceacfd64cc97d64e60474)

