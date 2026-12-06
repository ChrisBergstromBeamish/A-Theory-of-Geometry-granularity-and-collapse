# SPEC · `lib-physics-proofs` · The physics proofs

**State:** DONE, Sunday 6 December 2026, written 00:13 to 00:17 PST (by `date`; reading from Saturday 5 December, 23:57 PST); `check_words.py`: 0 hits; `check_numbers.py`: APPROX 0, CHOICE 0, VALUE 0. THEORY_COMMON read. Template T0 with its PORT part; a library entry in the reference form (B12's default), beside `lib-lean`. It proves nothing (N = 0, S = 0, W = 0, T = 0) and holds no Lean. Lists: (a) 8; (b) 0 new (B10 and B4 with the author, cited); (c) 0; (d) 2. Five findings for the controlling session (KP1 to KP5). No other file changed; nothing built; no `lake`. The read-only git commands named in `lib-lean`'s state line were run once for all three SPECs.

**Sources:** the wave file's COMMON and its sections 21:12, 21:21, 21:24, 21:38; THEORY_COMMON; T0 and T6 of `specs\THEORY_STEP_BRIEFS.md`; `plan\DOCUMENTS.json` (this id), `02_MAP.md` (lines 122, 252, 375), `LISTS.md` (this id), `BUILD_ORDER.md` (row 89, line 903), `02a` questions 6 and 34; `docs\lib-functions\SPEC.md`; `docs\lib-requirements\SPEC.md` (R24, R25); `docs\lib-lean\SPEC.md` (T.1, T.2); `plan\PROOFS.json` (`physics_derivation` of every row, by program); the clone of `physics-proofs` (README, `general-relativity/README.md` table, every page, every "Lean proof to come" link, by program) and of `lean-proofs` (every `.lean` path, matched to the pages); `RULES\CODEX_CLAUDE_DIVISION.md` (P7); the author's msg_1159, msg_1164, msg_1166, msg_1167, msg_1177/1178, msg_1184, msg_1185, msg_1198 at their files.

---

## Part F · functional (not load bearing)

**F.1 Working title:** *The Physics Proofs: Beside Each Lean Proof, the Same Derivation in Physics, Bare Bones and Not Load Bearing.*

**F.2 What the document builds.** The index of the physics proofs: for each Lean file, its page in `physics-proofs` at the same path, with one section per named result. The account of how the physics proofs of the theory build's Lean join that repository. The list of what is owed, read from files.

**F.3 Header.** *Requires:* `lib-lean` (each Lean file's repository and path); `lib-requirements` R24 ("Each Lean proof of the smallest set has one physics proof: bare bones, marked NOT load bearing, in the same folders; a lemma is a step inside its proof's physics proof") and R25; step T6 of the step briefs; `plan\PROOFS.json`. *Already proved (called):* none. *Proves here:* none. *Exports:* the index of pages; the owed list for each holder's step T6.

**F.4 The points** (prose; T.k carries 2.k).
- 2.1 The author (3 December 2026): "Each lean proof should have a corresponding derivation (physics proof). The physics proof will be bare bones (just the physics proof). Also, we'll make a note that the physics proof is NOT load bearing. This is just so AI and humans can understand the logic and physics better." And: "We can organize the physics proofs in the same way we organize the lean docs."
- 2.2 The physics proofs take the place of the working reports for readers. The author (3 December 2026), on that sentence: "This is exactly how we want to do it now, and in the future."
- 2.3 A Lean file and its physics page have the same path; only the repository and the ending differ. One section per named result, under its Lean name, with a link to its line; a helper lemma is a step inside its result's section.
- 2.4 Where the two differ, the Lean proof leads (the repository's own words).
- 2.5 A page whose Lean is not general has moved: it keeps its address and links each old result to its general proof (msg_1198).

**F.5 Pictures** (no claim; light and dark). P1 one Lean file and its page side by side, the same path, a line joining each theorem to its section. P2 the six parts of a page. P3 the step a theory-build Lean file passes before its page is written (T5, its corrections, then T6).

**F.6 Form.** The reference form (B12's default): the README table of each project folder, made by a program (P-P1).

## Part T · technical (load bearing for the build)

**T.1 What exists** (read 6 December; `main` d2a2ff8, equal to the last fetched `origin/main`). `physics-proofs`, v1.0.0 (3 December, 10.5281/zenodo.24789761; concept 10.5281/zenodo.24789760), site tags `gr-site-v2.22.0` to `gr-site-v2.26.0` as on `lean-proofs`; licence CC BY 4.0. One project folder, `general-relativity/`: 48 pages, 28 GENERAL, 7 INSTANCE, 13 MOVED, each a row of its README table. Of the 104 Lean files of `lean-proofs/general-relativity/`, 48 have a page and 56 have none: the 30 of `Gemini/` (the earlier manuscript's proof blocks), and 26 of `Proofs/` (`General/Base`, `General/PastZero` to `PastZero5`, `Odds/CurvedOdds`, `Odds/OddsForm`, `Spine`, `SR/FromConservation`, `SR/LightInertia`, five of `Math/`, three of `Frames/`, `CausalBoundary/SpeedCeiling`, `GRConservationValues`, five of `FieldEquations/`). ROOT-L: no page for any file, public or local (SURVEY_D 1c). In 16 pages (12 MOVED; `General/Clock`, `HiddenStaticConstant/Basic`, `CountFromConservation`, `InverseSquare`), 95 links read "Lean proof to come" and point to six files that now exist (`General/Clock.lean` 26, `Source.lean` 22, `DoesNotImply.lean` 22, `FieldEquations.lean` 16, `AtOnce.lean` 7, `Scale.lean` 2); whether each promised statement is in its file is read link by link (a1).

**T.2 The form of a page** (the repository's README, approved: the author (3 December 2026): "The layout is good."): at its top, "NOT load bearing"; one section per named result under its Lean name, linked to its line; each section: 1 what it proves, in one or two sentences; 2 the symbols; 3 what is given, each line with its name in the Lean; 4 the derivation in numbered steps; 5 the result; 6 what it means. A page for an instance file opens with "an instance of" and links the general page (T6; R4). A MOVED page keeps its address and holds a table from each old result to its general proof or to "Lean proof to come" with the file it will have (R10). The words of `GR-Dec 3\project\WORDS.md`; Lean names stay as code. Never weaker or stronger than its Lean statement: every hypothesis of the Lean is a line of "given", with its holder's label (R15, R16).

**T.3 How the physics proofs of the theory build's Lean join the repository.**
1. **When:** after the Lean file's independent review (T5) and its one round of corrections, so that the statement the page derives is the one published; never before its statement is frozen (T3). Pages for published general statements that will not change can be written now (the join's reading).
2. **Who:** step T6 (PD-{n}) of the holder document; by `CODEX_CLAUDE_DIVISION.md`, P7 goes to Codex where the content is not general relativity and goes against no textbook physics, to Claude otherwise; one Claude check of each Codex page.
3. **Where:** at the Lean file's own path, with `.md` for `.lean`. ROOT-G's Lean: `physics-proofs/general-relativity/`. ROOT-L's Lean, published in `particle-reconstruction-lean-proofs` (`lib-lean` T.1): the author's transformation of 3 December for the relativity repository (`general-relativity-lean-proofs` → `lean-proofs/general-relativity/` and `physics-proofs/general-relativity/`) gives `physics-proofs/particle-reconstruction/` with the Lean repository's own paths below it (KP3); if B10 moves that Lean into `lean-proofs`, the pages move with it. The pages are written either way (2.2); only their folder waits.
4. **With what:** each new folder has a readme pointing to the requirements (R25) and a README table row per page (P-P1); the Lean folder's readme links each file to its page (msg_1159).
5. **Release:** in the same release as its Lean file, the same tag name on both repositories (as `gr-site-v2.22.0` to `v2.26.0` are today); each section's line link pinned to that tag.
6. **Not published:** the working reports and derivation files the page is written from (`docs\*\derive\`, `reviews\`): the page takes their place for readers (2.2).

**T.4 What is owed, as the files give it.** PROOFS.json (5 December, 23:11) marks a physics section as present for 226 ROOT-G declarations and absent for 2,113 (definitions and helper lemmas among them) and for all 2,259 ROOT-L declarations. By R24 a lemma is a step of its result's section, so the owed list holds named results only (KP4). Named in LISTS.md for this id: six GENERAL statements with no section (`covDiv_zero`, `lower_zero`, `einstein_zero_of_ricci_zero`, `grSource_zero_of_ricci_zero`, `one_scale_loophole`, `static_constant_missing_share`), cited, not restated here.

**T.5 Card P-P1 `tools\make_physics_index.py`** (software; judges no physics). *In:* PROOFS.json; `lib-lean`'s `LEAN_INDEX.json`; the `physics-proofs` clone (pages, README tables). *Out:* `docs\lib-physics-proofs\data\PHYSICS_INDEX.json`, one row per Lean file: its page or "owed", its state (GENERAL, INSTANCE, MOVED, owed), the named results with and without a section, each "Lean proof to come" link with whether its file and statement now exist; the README tables made again for a release. *Pseudo:* read each input with its sha256; match by path; a named result is a theorem with a row in `lib-functions` or a docstring of its own, the rest are steps; write; print the owed lists by holder. *Test:* T.1 comes out (48 pages: 28, 7, 13; 56 files without; 95 links in 16 pages); a second run on unchanged inputs is byte-equal.

## The four lists

**(a) Solvable now (8).**
- a1 The 95 "Lean proof to come" links (T.1): each read against its file; where the file now holds the promised statement, the link names it and its line; where it does not, the link stays and names the statement still to come (Claude: general relativity).
- a2 Pages for the 26 `Proofs/` files without one: those GENERAL by the gate first; a file that is not general gets a MOVED page with its table (as the 13 do) (Claude: general relativity).
- a3 The 30 `Gemini/` files: after their gate audit (`lib-lean` a9; B10's second part, default "hints only"), the same choice as a2.
- a4 The six GENERAL statements of T.4.
- a5 ROOT-L: a page for each file as its holder's T5 is done, in the order of `plan\BUILD_ORDER.md`, at the path of T.3 item 3 (Codex where the division allows; Claude checks).
- a6 The theory build's Lean: one T6 per document after its T5 and corrections (T.3).
- a7 P-P1 (T.5) (Codex: software).
- a8 The repository README's sentence "The folders here are the folders of the repository lean-proofs" widened when the second project folder is added; a readme in each new folder (R25).

**(b) Not solvable without a hint (0 new).** With the author, cited, not asked again: **B10** = 02a 34 (where the Lean of Parts II to VIII lives, and whether its physics derivations go to `physics-proofs`; default "hints only; no move until you answer"): the pages are written on every answer; only the folder of T.3 item 3 waits. **B4** = 02a 6 (where the new documents live): it bears on the documents' links to the pages, not on the pages.

**(c) Lean to write (0).** None: a physics proof proves nothing.

**(d) Set aside by his word (2).**
- d1 The working reports, never published beside new Lean: the author (3 December 2026): "This is exactly how we want to do it now, and in the future."
- d2 Worked examples: the author (3 December 2026): "My expectation is we will ONLY include specific toy calculations of worked examples once the thoery is completed." A page adds no worked example beyond the instance files its Lean already holds; a toy calculation inside a counterexample stays in a box marked not load bearing, as the published page with the worked fall does.

## What exists and what must change (PORT)

- **Exists:** T.1; the README's form (T.2), approved; the sample of 3 December and the batches of 3 to 5 December.
- **Carried unchanged:** "A physics proof is NOT load bearing. The Lean proof carries the result … Where the two differ, the Lean proof leads." and the six parts.
- **Must change** (DOCUMENTS.json): one page per Lean file for every document, not general relativity only (a5, a6); the owed pages of the newest files (a2); the "Lean proof to come" links (a1; KP1).
- **Retired:** none.
- **The Lean against the gate:** none held here; each page's state follows its Lean file's gate verdict (`lib-functions` T.5).

## Exactly where this goes against established physics

This document states no physics. *Bridge first, on each page as in its holder:* where its Lean meets general relativity's own setting, the page says so in that setting's terms; then the extension, the general result past the premise. Each page carries the block its Lean holder gives: the premise of general relativity the result touches, as a premise, with its label. A page never fills a step with a textbook law the Lean does not use: such a step would be an IMPORT the Lean does not carry, and is a finding of the page's check (`PREMISE_RULE.md`, items 3, 7 and 11: "A gap stays a gap"). A page whose Lean is not general says so by moving (2.5), and names the general proof, so the burden stays on the premise the special case assumed. *The observation that could decide:* each holder's. **Premises:** the files. **Law list:** none. **Unreviewed laws and imports this document rests on:** none.

## Secondary documents

S1 `data\PHYSICS_INDEX.json` (P-P1). S2 the README table of each project folder.

## For Codex

P-P1 (T.5); the pages of a5 and a6 whose content is not general relativity and goes against no textbook physics (P7 of the division), each from its frozen Lean statement and its derivation, then one Claude check. Not Codex's: a1 to a4 (general relativity), every check.

## For the controlling session

- **KP1** DOCUMENTS.json's "109 links … to files that now exist" in 13 MOVED pages reads today 95 links in 16 pages (12 MOVED and 4 others; one MOVED page, `AgreementIsNotConfirmation`, has none).
- **KP2** DOCUMENTS.json's "34 pages, 21 GENERAL and 13 MOVED" reads today 48 pages: 28 GENERAL, 7 INSTANCE, 13 MOVED.
- **KP3** The folder `physics-proofs/particle-reconstruction/` (T.3 item 3) is read from the author's transformation of msg_1159; confirm it before the first ROOT-L page is published.
- **KP4** PROOFS.json's `physics_derivation` marks helper lemmas and definitions as owed; LISTS.md's owed lines inherit it. One reading of "named result" (P-P1's) for `make_proofs.py` and `make_lists.py`.
- **KP5** The plan's wait for this id, "LEAN-W3's hand-back and REV-14 for the new files": both are on file (`lib-functions` K5); the wait reads as met for those files; the files after them wait on their own reviews.

## For the author

**No new question.** B10 and B4 are with you, each in full in `plan\04_QUESTIONS_FOR_CHRIS.md`. Searched: `physics proof|physics-proofs|physics derivation` in `GR-Dec 3\chris_words\` (274 files): msg_1159, msg_1161, msg_1164, msg_1165, msg_1166, msg_1167, msg_1168, msg_1170, msg_1177/1178, msg_1185, msg_1211/1212, msg_1228/1229, msg_1236, msg_1241, msg_1249, msg_1329; none places the physics proofs of the internal spaces' Lean; `reports? (are|is) not|not publish|working report`: msg_1167 only. Catalog: searched "a physics proof for each Lean proof of the internal spaces, not load bearing"; nearest: MSG:1029, QVET1:SC-D4, MSG:1030. Searched "where the Lean of Parts II to VIII is published, one repository or two"; nearest: Q04:B10, MSG:1170, Q04:B4.

**Weaker or narrower than a source:** none.
