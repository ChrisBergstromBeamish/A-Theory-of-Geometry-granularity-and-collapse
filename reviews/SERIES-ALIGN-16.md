# SERIES-ALIGN-16: the sixteenth consistency pass (the queue `specs\SERIES_ALIGN_16_QUEUE.md`)

State: DONE. Started Sun 6 December 2026, 04:54 PST (by `date`). Files written from 05:02 to 05:07 PST (by `date`): the SPECs of `lib-requirements` and `attr-magnetism` at 05:02, the two neutrino SPECs and `hk-verification` at 05:03, `granularity-the-grain` and `object-granularity` at 05:04, `GR\reviews\REV-16.md` at 05:05, `GR\FOR_CHRIS_WHEN_HE_RETURNS.md` and `GR\HANDOFF.md` at 05:06, the reading copy rebuilt at 05:07; one quotation in HANDOFF's new line set right at about 05:08 (section 1, row 16). The check script passed at 05:10, 05:12 and 05:15 (the same output each time); this report written from 05:12 PST with the Write tool, and its section 1 and its own words checked by `check_report.py` at 05:15 (ALL PASS).

Read: `PHYSICS_RULES.md` (7 to 14) and `PROOF_GATE.md`, whole; the queue (C16-1 to C16-7); SERIES-ALIGN-15's report whole and its work folder (`check_align15.py`, `rows.json`, the kicker); `reviews\PLAN-TOOLS-3_HANDBACK.md` whole; `reviews\FIX-DERIVE-RB-SLOPE_HANDBACK.md` whole; `docs\gr-doc12-real-systems\derive\DERIVE-RB-SLOPE.md`, sections 0, 1, 4.1, 4.5, 5.2 and 6 (read only); `GR\reviews\REV-16.md`, its head, its line 2057 and its line 1403; the list (b) lines of all 95 SPECs and, for the 35 whose list (b) the plan programs read as not 0 or not read, the items and the "For the author" paragraphs they point to; the SPECs changed here at the lines named; `docs\particle-electron-neutrino\SPEC.md`, list (d); `plan\04_QUESTIONS_FOR_CHRIS.md` (the heads of A9, A11, B3), `plan\LISTS.md`, `plan\BUILD_ORDER.md` and `.json`, `plan\FROZEN.json` (all read only); `reviews\LEAN-WRITER-2_HANDBACK.md` (sections 0, 5, 8) and its `leanchecker_run.txt`; `reviews\FREEZE-MERGE-2_HANDBACK.md` (its head); `reviews\SERIES-ALIGN-4.md` and its queue (G1); the archive files of msg_1427 and msg_1428 (`GR\chris_words\`) and msg_1086 (the archive of 12 November); `tools\plan_status.py` (the readers of lists (b) and (d); run from this pass's folder to read the changed SPECs; it writes nothing); `GR\project\tools\check_words.py`; `GR\FOR_CHRIS_UPDATE_tools\make_for_chris_html.py`; the end of `GR\HANDOFF.md` and its next-release list; `GR\FOR_CHRIS_WHEN_HE_RETURNS.md` Part 12, 12.0 and 12.4.

- **Applied:** C16-1, C16-2, C16-4, C16-5, C16-7. **Entered** in the next-release lists: C16-6. **On file before this pass, checked, nothing to change:** C16-3 (section 2).
- **10 files changed, 17 edits in 30 places** (section 1), each file backed up first beside itself (`.before_align16` before the extension; no derivation was changed):
  - `TR\docs\lib-requirements\SPEC.md` (2 rows), backup `SPEC.before_align16.md`;
  - `TR\docs\attr-magnetism\SPEC.md` (2 rows), backup `SPEC.before_align16.md`;
  - `TR\docs\particle-muon-neutrino\SPEC.md` (2 rows), backup `SPEC.before_align16.md`;
  - `TR\docs\particle-tau-neutrino\SPEC.md` (2 rows), backup `SPEC.before_align16.md`;
  - `TR\docs\hk-verification\SPEC.md` (2 rows), backup `SPEC.before_align16.md`;
  - `TR\docs\granularity-the-grain\SPEC.md` (2 rows; the reason in 10 places), backup `SPEC.before_align16.md`;
  - `TR\docs\object-granularity\SPEC.md` (2 rows; the reason in 5 places), backup `SPEC.before_align16.md`;
  - `GR\reviews\REV-16.md` (1 row: the erratum at its head; its body as written), backup `REV-16.before_align16.md`;
  - `GR\HANDOFF.md` (1 row), backup `HANDOFF.before_align16.md`;
  - `GR\FOR_CHRIS_WHEN_HE_RETURNS.md` (1 row), backup `FOR_CHRIS_WHEN_HE_RETURNS.before_align16.md`.
- **The reading copy** `READING-COPIES\FOR_CHRIS_WHEN_HE_RETURNS.html`, rebuilt at 05:07 with `GR\FOR_CHRIS_UPDATE_tools\make_for_chris_html.py <in.md> <out.html> "<kicker>"`. Before the rebuild the tool was run on the backup with SERIES-ALIGN-15's kicker: its output was the old copy byte for byte (`cmp`). The old copy is kept as `SERIES-ALIGN-16_work\FOR_CHRIS_WHEN_HE_RETURNS.before_align16.html`. The new line under the title (`html_kicker.txt`): "Reading copy of GR-Dec 3\FOR_CHRIS_WHEN_HE_RETURNS.md, made 6 December 2026, 05:07 PST. The Markdown file is the source. Newest: Part 12 (nothing is required of you; four questions wait, each with its default; my corrections come first); in 12.4, item 20 is new for your next release (Document 12: six of your published sentences stand as written, now carried for every slope; Exports is narrowed to the conditions of what it exports)." 17 parts in the contents, no duplicate ids.
- **How.** Every edit was made with the Edit tool on a file read just before (the C16-7 reason with one replace-all edit per SPEC). The texts placed from sources were cut from them; `check_align16.py` finds each again in its source. HANDOFF got its line at the end, under "### Next-release list (SERIES-ALIGN-11)"; the project manager wrote above the heading meanwhile (at 05:07), and the check confirms that from the heading on, the file is the backup with this pass's line.
- **Not touched:** the live axioms folder; any Lean file; any instruction, hook or config file; `FROZEN.json` and `PROOFS.json` (read only); HASHES.sha256, RELEASE.md, .zenodo.json, CITATION.cff; anything published; `plan\04_QUESTIONS_FOR_CHRIS.md` (last written 04:08:15, by PLAN-TOOLS-3); the folders where agents write now (`collapse-minimum-step\reviews`, `gr-doc11-beyond\derive`, `gr-doc10-causal-boundary\derive`, `gr-doc5-at-once\derive`, `force-electrostatic-overlap\derive`, `freeze_cores`); no `tools\make_*.py` run; no Downloads folder opened or listed; no search from the home folder or a drive root (Grep, Glob and `grep` on named folders of TR and GR, and Glob on the two archive folders only). No build, no Lean run. No sub-agent.
- **Checks.** `check_align16.py` passes (section 6). The project's `check_words.py` on each changed file and on its backup gives the same hits before and after (HANDOFF: the backup with this pass's line only); the check finds no listed word of the brief in this pass's own words, nor in the kicker.


## 0. No watering down (item 9 of the physics instructions)

- **Weakened: nothing.** No result on file is written weaker than before.
  - C16-1 and C16-2 change how two lists are numbered and written, not what waits: Q1 stays with the author under the default its own SPEC states, and B11 stays cited; the two neutrino lists (d) now write out the four items they cited, each with the author's words and date; the rest of each electron-neutrino item, which names that document's own instances, stays there.
  - C16-4 states the `leanchecker` replay on file; nothing is removed from K3.
  - C16-7 adds the reason for a decision on file; no card, holder or statement changes.
- **Narrowed, said in so many words** (nothing narrowed in a published file; each waits on the author's yes):
  - **Exports (Document 12, HTML line 363)**, entered for the next release (C16-6): one sentence of the header narrowed to the conditions of the statements it exports. The derivation's words: "What is narrowed: one sentence of the header, to the conditions of the statements it exports." "Why: no carrier for the wider sentence exists, and for G12.2 none can (G-RB4)." "What is not narrowed: no result." The other six sentences of N5 stand as written and gain a carrier for every slope, card c7, on a class wider than the page's own (c7 needs only Y > 0 at the rays' bound).
  - **REV-16's sentence at its line 2057** (C16-5): "and for γ_P ≥ 753780.3 no ray reaches 1.6 R_S." said more than holds; it holds from γ_c, not from γ_b. The erratum at the head gives the derivation's text. This is a correction of a review's sentence to what the mathematics carries; no result rests on it (DERIVE-RB-SLOPE, section 1: Mercury's orbit alone carries the whole band on either reading).
- **The premise of general relativity at stake** (from DERIVE-RB-SLOPE, section 0, item 6, and section 6; not restated beyond them): the one amount, fixed at infinite distance and the same for every observer, held in every observer's law (the merge's printed form (b)); with c7 it is excluded for every slope, the steep slopes by Mercury's orbit alone. For Exports, the derivation: "The premise of general relativity the wider wording would need: none; the gap is in the sentence, not in the physics."
- **Unreviewed laws and imports** the entered texts rest on (this pass derives nothing; from FIX-DERIVE-RB-SLOPE's hand-back, its closing lines): the hint R, special relativity at a place, Table 3's GE row (P14), the Sun's G𝓜 through INPOP21a (V4), Mercury's a and e through JPL (V9) read as area radii (P13), and Mercury read as a probe about the Sun alone, round and still (B-1); the comparison with the 575.3100″ total also rests on the source's ephemeris (IMPORT, V11). Alarm: none.


## 1. Every change, with its file, its line and the exact old and new text

Line numbers are those of the files at the check's last run, 05:12. HANDOFF's line moves down as other writers add lines above its heading. In rows 11 and 13, ⟨DEC⟩ stands for C15-5's decision line and ⟨R16⟩ for the reason this pass adds after it, each word for word as it is written in every one of those places:

⟨DEC⟩:

````text
the project manager's decision of 6 December 2026, 03:50 PST (queue C15-5): GP-3, c3 and c4 are held by `granularity-the-grain`, by the build order (the earlier document in `plan\BUILD_ORDER.md` holds them: in the order made at 00:55, on which the decision was taken, `granularity-the-grain` is row 6 and `object-granularity` row 22; the order made at 04:36 sets both in one cycle, to be built together, `object-granularity` at row 24 and `granularity-the-grain` at row 28: SERIES-ALIGN-15's report, section 3), with SERIES-ALIGN-4 G1; `object-granularity` cites them; `plan\FROZEN.json` carries the same holder on their three rows (FREEZE-MERGE-2, section 5)
````

⟨R16⟩ (it follows ⟨DEC⟩ after one space):

````text
(C15-5 stands, by the project manager's decision of 6 December 2026, 04:55 PST, SERIES-ALIGN-16, queue C16-7, for this reason: in the order made at 04:36, `object-granularity` (row 24), `collapse-minimum-step` (row 27) and `granularity-the-grain` (row 28) sit in one cycle, the first of the order's two, which runs from row 9, and there the build order names no earlier document; the holder is then decided by the decision on file for these very statements, SERIES-ALIGN-4 G1: the index item of msg_1400, `granularity-the-grain`, holds the granular premise's task, its statement in mathematics and its proof)
````

Where a row adds text after an old text that stays, it gives the old text as "Kept" and the new text as "Added".

### 1. `TR\docs\lib-requirements\SPEC.md`, line 99 (the new Q1 line is line 101), C16-1, list (b)

Old:

````text
**(b) Not solvable without his word (1).** Q1, a new requirement for his yes (For the author). Until he answers, the page states none of the four checks; nothing waits on it.
````

New:

````text
**(b) Not solvable without his word (0).** None waits: Q1 is with the author under its default, on the line below.

With the author, default applies: Q1 (optional engine checks, not requirements). Q1 is a new requirement for his yes (For the author). Until he answers, the page states none of the four checks; nothing waits on it. *[SERIES-ALIGN-16 (queue C16-1, the project manager's decision of 6 December 2026, on PLAN-TOOLS-3's hand-back, section 8, item 1): the SPEC's own words lead: Q1 has a default that holds until the author answers (For the author: "Default until you answer: not on the page; nothing waits on it."), so nothing waits on it, and list (b) is 0. This list read: "(b) Not solvable without his word (1)." in its bold head, then "Q1, a new requirement for his yes (For the author). Until he answers, the page states none of the four checks; nothing waits on it."]*
````

### 2. `TR\docs\lib-requirements\SPEC.md`, line 3, C16-1, the state line

Kept:

````text
No other file changed; nothing built; no `lake`.
````

Added:

````text
**Changed Sun 6 Dec 2026, 05:02 PST (by `date`)** by SERIES-ALIGN-16 (`reviews\SERIES-ALIGN-16.md`): C16-1 (list (b) is now 0: Q1 has its default and nothing waits on it, by this SPEC's own words; Q1 stands on a line of its own under list (b), "With the author, default applies"; the "(b) 1" above is the list as first written; nothing else changed). The state before this pass is `SPEC.before_align16.md` beside this file. Nothing derived; no build.
````

### 3. `TR\docs\attr-magnetism\SPEC.md`, line 74, C16-2, list (b)

Old:

````text
- **(b) Not solvable without a hint: none new.** Already with the author: B11, in full under "For the author". A9 is decided
````

New:

````text
- **(b) Not solvable without a hint (0):** none new. Already with the author, cited, not blocking this document: B11, in full under "For the author", where this SPEC says "With either answer this document carries the attribute's verdict and its general statements" *[SERIES-ALIGN-16 (queue C16-2, from PLAN-TOOLS-3's hand-back, section 7): the number written in the form the plan programs read, decided by this SPEC's own content: under either answer to B11 this document carries its verdict and its general statements, so nothing here waits on B11. This read: "(b) Not solvable without a hint: none new." in its bold head, then "Already with the author: B11, in full under "For the author"."]*. A9 is decided
````

### 4. `TR\docs\attr-magnetism\SPEC.md`, line 3, C16-2, the state line

Kept:

````text
U2 (the muon's g−2 as the listing prints it). Nothing derived; no build.
````

Added:

````text
**Changed Sun 6 Dec 2026, 05:02 PST (by `date`)** by SERIES-ALIGN-16 (`reviews\SERIES-ALIGN-16.md`): C16-2 (list (b) declares its number, 0, in its bold head: B11 is cited, and by this SPEC's own words under "For the author" nothing here waits on it; nothing else changed). The state before this pass is `SPEC.before_align16.md` beside this file. Nothing derived; no build.
````

### 5. `TR\docs\particle-muon-neutrino\SPEC.md`, line 58, C16-2, list (d)

Old:

````text
**(d) Set aside by the author's word:** EN d1 to d4, the same words and dates. In d2 for this tag: the two-body evaluation of S066MNM from D_π±, D_μ and the μ⁺ momentum, and III-52's threshold for an outgoing μ⁻ on a named target. **Total: 4.**
````

New:

````text
**(d) Set aside by the author's word:** the four items of `particle-electron-neutrino`'s list (d), with the same words and dates, each written here with its text cited from there. d1 The Collapse's workings: which outcome a source or a detector registers, and how the daughters are assembled, stop at registry 2.1. The author (1 December 2026): "We might want to put a note saying "How collapse works is out of scope of this document"." d2 Worked examples. The author (3 December 2026): "My expectation is we will ONLY include specific toy calculations of worked examples once the thoery is completed." In d2 for this tag: the two-body evaluation of S066MNM from D_π±, D_μ and the μ⁺ momentum, and III-52's threshold for an outgoing μ⁻ on a named target. d3 The weak mechanism. The author (30 November 2026), "yes", to "(a) The weak force (Part F) waits until both gravity and the strong force are finished. I recommend yes." d4 Approximations. The author (3 December 2026): "We need to remove them because I can't think of a valid reason to use an approximation." **Total: 4.** *[SERIES-ALIGN-16 (queue C16-2, from PLAN-TOOLS-3's hand-back, section 7): the four items written out so that the plan programs read them; each is `particle-electron-neutrino`'s item of the same label, its first sentence and the author's words with their date cited word for word from there; the rest of each item there is that document's own (its instances and readings) and stays there. This line read: "EN d1 to d4, the same words and dates.", then this tag's sentence for d2, which now stands in d2 unchanged.]*
````

### 6. `TR\docs\particle-muon-neutrino\SPEC.md`, line 1, C16-2, the state line

Kept:

````text
Read about 270 KB, in excerpts. **Changed Sun 6 Dec 2026, 00:08 PST (by `date`)** by SERIES-ALIGN-6 (`reviews\SERIES-ALIGN-6.md`): NU1; NU2; NU3. Nothing derived; no build.
````

Added:

````text
**Changed Sun 6 Dec 2026, 05:03 PST (by `date`)** by SERIES-ALIGN-16 (`reviews\SERIES-ALIGN-16.md`): C16-2 (list (d): EN's d1 to d4 written out as this list's four items, each with its first sentence and the author's words and date cited from `particle-electron-neutrino`; this tag's sentence for d2 unchanged, in d2; nothing else changed). The state before this pass is `SPEC.before_align16.md` beside this file. Nothing derived; no build.
````

### 7. `TR\docs\particle-tau-neutrino\SPEC.md`, line 58, C16-2, list (d)

Old:

````text
**(d) Set aside by the author's word:** EN d1 to d4, the same words and dates. In d2 for this tag: III-52's threshold for an outgoing τ⁻ on a named target, and any evaluation of the joint (D_τ, d_ντ) constraint. **Total: 4.**
````

New:

````text
**(d) Set aside by the author's word:** the four items of `particle-electron-neutrino`'s list (d), with the same words and dates, each written here with its text cited from there. d1 The Collapse's workings: which outcome a source or a detector registers, and how the daughters are assembled, stop at registry 2.1. The author (1 December 2026): "We might want to put a note saying "How collapse works is out of scope of this document"." d2 Worked examples. The author (3 December 2026): "My expectation is we will ONLY include specific toy calculations of worked examples once the thoery is completed." In d2 for this tag: III-52's threshold for an outgoing τ⁻ on a named target, and any evaluation of the joint (D_τ, d_ντ) constraint. d3 The weak mechanism. The author (30 November 2026), "yes", to "(a) The weak force (Part F) waits until both gravity and the strong force are finished. I recommend yes." d4 Approximations. The author (3 December 2026): "We need to remove them because I can't think of a valid reason to use an approximation." **Total: 4.** *[SERIES-ALIGN-16 (queue C16-2, from PLAN-TOOLS-3's hand-back, section 7): the four items written out so that the plan programs read them; each is `particle-electron-neutrino`'s item of the same label, its first sentence and the author's words with their date cited word for word from there; the rest of each item there is that document's own (its instances and readings) and stays there. This line read: "EN d1 to d4, the same words and dates.", then this tag's sentence for d2, which now stands in d2 unchanged.]*
````

### 8. `TR\docs\particle-tau-neutrino\SPEC.md`, line 1, C16-2, the state line

Kept:

````text
Read about 270 KB, in excerpts (shared with `particle-muon-neutrino`). **Changed Sun 6 Dec 2026, 00:08 PST (by `date`)** by SERIES-ALIGN-6 (`reviews\SERIES-ALIGN-6.md`): NU1; NU2; NU3. Nothing derived; no build.
````

Added: the same sentence as row 6's Added, word for word.

### 9. `TR\docs\hk-verification\SPEC.md`, line 130, C16-4, For the controlling session, K3

Kept:

````text
R22's replay for them is `lib-functions`' "replay to read" until the verify script (P5) runs TEST_PLAN L2 on each and the line says so.
````

Added:

````text
*[SERIES-ALIGN-16 (queue C16-4, from FREEZE-MERGE-2 and PLAN-TOOLS-3's hand-back, section 8, item 3): the practice on file, stated here and not in `plan\FROZEN.json`, which is the project manager's. Since FREEZE-MERGE-2, `FROZEN.json` holds 75 rows; its 73 verify lines (59 `verified`, 14 `verify_codex_lean`) still name no `leanchecker` replay. The replay stands in the rows' `placed` entries, all 44 of them: 4 by LEAN-P1 (4 December 2026, 18:13 PST, `Patterns\Math\SpaceChargeMath.lean`: "lake build and leanchecker exit 0") and 40 by LEAN-WRITER-2 (6 December 2026, 04:25 PST: "lake build of the new modules only, exit 0; leanchecker exit 0"). LEAN-WRITER-2 ran `lake env leanchecker Patterns.Round2.<Module>` on each of the 8 new modules of `Patterns\Round2\` in `LEAN\patterns`: "exit 0 for all 8 (16 to 19 s each), no message" (`reviews\LEAN-WRITER-2_HANDBACK.md`, section 5; `reviews\LEAN-WRITER-2_work\leanchecker_run.txt`, one line per module, each "exit=0"). So the replay on file for a placed row is the one its `placed` entry names; for the 31 rows not placed (28 verified, 2 frozen, 1 proved), R22's replay stays "replay to read".]*
````

### 10. `TR\docs\hk-verification\SPEC.md`, line 3, C16-4, the state line

Kept:

````text
Nothing built; no `lake`; no tool, `FROZEN.json`, instruction file or published file touched. Checks: the last line.
````

Added:

````text
**Changed Sun 6 Dec 2026, 05:03 PST (by `date`)** by SERIES-ALIGN-16 (`reviews\SERIES-ALIGN-16.md`): C16-4 (beside K3: the `leanchecker` replay on file, in the `placed` entries of `plan\FROZEN.json`'s 44 placed rows, with LEAN-WRITER-2's run on its 8 modules, exit 0; FROZEN.json not touched; nothing else changed). The state before this pass is `SPEC.before_align16.md` beside this file. Nothing derived; no build.
````

### 11. `TR\docs\granularity-the-grain\SPEC.md`, lines 14, 21, 36, 67, 83, 144, 150, 161, 182 and 245, C16-7, beside each C15-5 decision line

Kept: ⟨DEC⟩, at each of the ten places (the holder table, the cycle line, Requires, U-iv's carrier, 3.4's head, the cards line, the held entry among the function cards, the Lean table, list (c), H2). Added after it at each: ⟨R16⟩. What followed ⟨DEC⟩ at each place (". This read …", ", where it is written …") follows ⟨R16⟩ unchanged.

### 12. `TR\docs\granularity-the-grain\SPEC.md`, line 3, C16-7, the state line

Kept:

````text
list (c)'s number left as it was; nothing else changed). The state before this pass is `SPEC.before_align15.md` beside this file. Nothing derived; no build.
````

Added:

````text
**Changed Sun 6 Dec 2026, 05:04 PST (by `date`)** by SERIES-ALIGN-16 (`reviews\SERIES-ALIGN-16.md`): C16-7 (C15-5 stands, by the project manager's decision of 04:55: its reason, the one cycle of the order made at 04:36 and SERIES-ALIGN-4 G1, added beside each of the ten places that carry C15-5's decision line; C15-2's rows keep their own decisions; nothing else changed). The state before this pass is `SPEC.before_align16.md` beside this file. Nothing derived; no build.
````

### 13. `TR\docs\object-granularity\SPEC.md`, lines 15, 95, 96, 99 and 119, C16-7, beside each C15-5 decision line

Kept: ⟨DEC⟩, at each of the five places ("Proves here", the heads of cards c3, c4 and GP-3, list (c)). Added after it at each: ⟨R16⟩. The C15-2 note beside 3.5's head (line 62) is not touched.

### 14. `TR\docs\object-granularity\SPEC.md`, line 3, C16-7, the state line

Kept:

````text
and list (c), now 2 + 1 conditional + 1, each with the decision's line; nothing else changed). The state before this pass is `SPEC.before_align15.md` beside this file. Nothing derived; no build.
````

Added:

````text
**Changed Sun 6 Dec 2026, 05:04 PST (by `date`)** by SERIES-ALIGN-16 (`reviews\SERIES-ALIGN-16.md`): C16-7 (C15-5 stands, by the project manager's decision of 04:55: its reason, the one cycle of the order made at 04:36 and SERIES-ALIGN-4 G1, added beside each of the five places that carry C15-5's decision line; C15-2's line beside 3.5's head keeps its own decision; nothing else changed). The state before this pass is `SPEC.before_align16.md` beside this file. Nothing derived; no build.
````

### 15. `GR\reviews\REV-16.md`, line 3 (a new paragraph between the STATE line and the title, now line 5), C16-5, the erratum at its head

Kept: line 1 (the STATE line) and everything from the title on, unchanged (the check: the file without this paragraph is the backup). Added, on a line of its own:

````text
**ERRATUM (SERIES-ALIGN-16, queue C16-5, Sun 6 Dec 2026, 05:05 PST by `date`; a line set at the head of this review; the review's text below is the reviewer's and is not changed).** The "Why:" of the R-b item under "Listed apart, for the author" (line 2057 as the review was written, two lines lower under this erratum) says "and for γ_P ≥ 753780.3 no ray reaches 1.6 R_S." That holds from γ_c, not from γ_b (`TR\docs\gr-doc12-real-systems\derive\DERIVE-RB-SLOPE.md`, section 1; CHECK-DERIVE-RB-SLOPE, correction 3): from γ_b up to γ_c, rulers of the page's own class (Y > u on (0, u*]) exist, and their rays do reach 1.6 R_S. Read it as: "and for γ_P ≥ (1 − u* + K·u*²)/u* (753780.9092410 at K = 2.25 × 10⁵, 753780.6107732 at K = 20.4; seven decimals shown) no ray of a rulers with |k| ≤ K on (0, u*] reaches 1.6 R_S, while from (1 − u* − K·u*²)/u* (753780.3122511 and 753780.6107190) up to there rulers with Y > u on (0, u*] exist whose rays do (DERIVE-RB-SLOPE, G-RB1)." That is the derivation's text with one change: where it says "seven significant digits shown", its four edges show 13 significant digits, seven after the decimal point, so it reads "seven decimals shown" (FIX-DERIVE-RB-SLOPE's hand-back, section 6, item 4). The same sentence stands in row P12 of section 2 (line 1403 as written: "For γ_P ≥ 753780.3 no ray reaches 1.6 R_S;"), and the same correction holds there. The derivation's conclusion rests on neither reading: Mercury's orbit alone carries the whole band (DERIVE-RB-SLOPE, sections 1 and 4.5).
````

### 16. `GR\HANDOFF.md`, line 1448, C16-6, the next-release line, at the end, under the heading

Kept (the end of SERIES-ALIGN-15's line):

````text
· not entered (not in the queue): the SPEC's "*Out of date:* PS 27, 28." and its line on the words of the words list in the published prose.
````

Added, on a line of its own (written at 05:06; at about 05:08 its words "this takes the place of N5's "Pending a3"" were set to the heading as the SERIES-ALIGN-14 line prints it, as below):

````text
05:06 PST (6 Dec, by date), SERIES-ALIGN-16, queue C16-6 (Document 12, "None of Nine Real Systems Meets the Two Requirements, and with Every Rulers Computed, Mercury and Cassini Exclude the One Fixed Number in Every Observer's Law", v2.24.0; nothing published changes here; each entry needs the author's yes; from DERIVE-RB-SLOPE (`TR\docs\gr-doc12-real-systems\derive\DERIVE-RB-SLOPE.md`, item a3, checked and fixed), sections 0, 4.5 and 6, and FIX-DERIVE-RB-SLOPE's hand-back, section 3, word for word; this takes the place of N5's entry under "PENDING a3 (DERIVE-RB-SLOPE, running) AND a9" in the SERIES-ALIGN-14 line above (queue C14-2); FOR_CHRIS 12.4 item 20 carries the same texts): **N5 after a3.** STAND AS WRITTEN, no narrowing, carried for every slope by card c7: the claim box (iii) (329), E1 part 3 (374), the introduction (578), 2.5 (654), 3.5 (v) (809, 810), A.4 (1303); the derivation (section 0, item 4): "The six sentences of N5 that state the miss stand as written and gain a carrier: card c7 (section 8), proved in scratch Lean with `propext`, `Classical.choice` and `Quot.sound` only, its part 1 with no NUMERICAL hypothesis." · NARROWED, told (item 9): Exports (363); the derivation (section 6): "What is narrowed: one sentence of the header, to the conditions of the statements it exports." "Why: no carrier for the wider sentence exists, and for G12.2 none can (G-RB4)." "What is not narrowed: no result." Old: `<dt>4. Exports</dt><dd>G12.1 to G12.3: for every rulers that tends to 1 at infinite distance, the light time's coefficient, the turn of a ray and the turn of a bound orbit, each with its exact bound in the second coefficient (<a href="#r35-all">3.5 (iv′)</a>). The table of the systems` New (the rest of the line unchanged): `<dt>4. Exports</dt><dd>G12.1 to G12.3, for every rulers Y = 1 − γ_P·u + u²·k(u) that tends to 1 at infinite distance, k measurable: the light time's coefficient, exactly 1 + γ_P (G12.1); the turn of each ray whose closest approach u₀ is at most u_*, exactly, and, with |k| ≤ K on (0, u_*], enclosed with its exact bound in the second coefficient when 1 + γ_P &gt; K·u_* and 1 − (1 + γ_P)·u_* − K·u_*² &gt; 0, and bounded above when γ_P ≤ −1 and K·u_*² &lt; 1 (G12.2); the turn of a bound orbit between u_a and u_p, exactly, and, with |k| ≤ K on [u_a, u_p], within R_M of the family member's with the same slope when γ_P &gt; −1 and four conditions of positivity hold (G12.3) (<a href="#r35-all">3.5 (iv′)</a>). The table of the systems` (the fix's hand-back, section 3: "It states both conditions of G12.2 because the Lean that carries it (`light_turn_enclosure`) states both; G-RB4 shows only that 1 − (1 + γ_P)·u_* − K·u_*² > 0 cannot be dropped.") · LOWER BOUNDS shown cut, never rounded upward (item 11; section 4.5, Fix 12): 4.4996 × 10⁹ at the photosphere (the bound is 4 499 689 547.543311051161468409503403230…; 4.4997 × 10⁹ would round it upward at its fifth digit), 7.1995 × 10⁹ at 1.6 R_S (7 199 528 097.212088970620560622040762602…) · UPGRADE, not a narrowing (section 6): 3.5 (iv′)'s R-b paragraph (803), the instance paragraph (806) and E7 (882) "can say that with c7 every slope is held: above γ_b by Mercury's orbit alone, at least 7.1995 × 10⁹ standard uncertainties, and from γ_e on no rulers exists."
````

### 17. `GR\FOR_CHRIS_WHEN_HE_RETURNS.md`, lines 793 to 802, C16-6, 12.4, item 20 (after item 19, before 12.5)

Kept (item 19's last line ends):

````text
Each wider entry would narrow a published sentence only if the general forms do not carry it, and only with your yes.
````

Added, on lines of their own:

````text
20. **Document 12, "None of Nine Real Systems Meets the Two Requirements, and with Every Rulers Computed, Mercury and Cassini Exclude the One Fixed Number in Every Observer's Law" (v2.24.0): N5 after its derivation. Six published sentences stand as written, now carried for every slope; one, Exports, is narrowed to the conditions of what it exports** (each needs your yes; nothing published changes; from `TR\docs\gr-doc12-real-systems\derive\DERIVE-RB-SLOPE.md`, item a3, checked by CHECK-DERIVE-RB-SLOPE and fixed by FIX-DERIVE-RB-SLOPE, its sections 0, 4.5 and 6, and the fix's hand-back, section 3, word for word; this takes the place of item 16's "N5 waits on a3"; *added by SERIES-ALIGN-16 at 05:06*):
   - **The six sentences stand as written (no narrowing):** the claim box (iii) (HTML line 329), E1 part 3 (374), the introduction (578), 2.5 (654), 3.5 (v) (809 and 810) and A.4 (1303). The derivation (section 0, item 4): "The six sentences of N5 that state the miss stand as written and gain a carrier: card c7 (section 8), proved in scratch Lean with `propext`, `Classical.choice` and `Quot.sound` only, its part 1 with no NUMERICAL hypothesis." The class they then hold (section 6): "every rulers (Y > 0, P8) Y = 1 − γ_P·u + u²·k(u) tending to 1 at infinite distance, with any real slope γ_P and any measurable second coefficient with |k| ≤ K from infinite distance to the rays' bound (R-b) or across Mercury's orbit (R-a); the setting round and still (B-1, unchanged). Wider than the page's own class (which asks Y > u): c7 needs only Y > 0 at u_*."
   - **Exports (HTML line 363) does not stand as written: it is narrowed, told in so many words (item 9 of the physics instructions).** The derivation's words (section 6): "What is narrowed: one sentence of the header, to the conditions of the statements it exports." "Why: no carrier for the wider sentence exists, and for G12.2 none can (G-RB4)." "What is not narrowed: no result." "The premise of general relativity the wider wording would need: none; the gap is in the sentence, not in the physics."
   - **The Exports text now:** `<dt>4. Exports</dt><dd>G12.1 to G12.3: for every rulers that tends to 1 at infinite distance, the light time's coefficient, the turn of a ray and the turn of a bound orbit, each with its exact bound in the second coefficient (<a href="#r35-all">3.5 (iv′)</a>). The table of the systems`
   - **The Exports text for the next release (the rest of the line unchanged):** `<dt>4. Exports</dt><dd>G12.1 to G12.3, for every rulers Y = 1 − γ_P·u + u²·k(u) that tends to 1 at infinite distance, k measurable: the light time's coefficient, exactly 1 + γ_P (G12.1); the turn of each ray whose closest approach u₀ is at most u_*, exactly, and, with |k| ≤ K on (0, u_*], enclosed with its exact bound in the second coefficient when 1 + γ_P &gt; K·u_* and 1 − (1 + γ_P)·u_* − K·u_*² &gt; 0, and bounded above when γ_P ≤ −1 and K·u_*² &lt; 1 (G12.2); the turn of a bound orbit between u_a and u_p, exactly, and, with |k| ≤ K on [u_a, u_p], within R_M of the family member's with the same slope when γ_P &gt; −1 and four conditions of positivity hold (G12.3) (<a href="#r35-all">3.5 (iv′)</a>). The table of the systems`
   - **Why both conditions of G12.2 are written** (the fix's hand-back, section 3): "It states both conditions of G12.2 because the Lean that carries it (`light_turn_enclosure`) states both; G-RB4 shows only that 1 − (1 + γ_P)·u_* − K·u_*² > 0 cannot be dropped."
   - **Every lower bound is shown cut, never rounded upward** (item 11 of the physics instructions; the derivation's section 4.5, Fix 12): at the photosphere, 4.4996 × 10⁹ standard uncertainties (the bound is 4 499 689 547.543311051161468409503403230…; 4.4997 × 10⁹ would round it upward at its fifth digit); at 1.6 R_S, 7.1995 × 10⁹ (the bound is 7 199 528 097.212088970620560622040762602…).
   - **An upgrade the derivation makes possible, not a narrowing** (section 6, word for word): "3.5 (iv′), the R-b paragraph (line 803), "each rulers of the class there: for γ_P > −1, every rulers with 1 − |γ_P|·u_* − K·u_*² > u_* (every γ_P below 753780.3 at these K …)", and the instance paragraph (line 806) and E7 (line 882), which say the Lean asks that condition, can say that with c7 every slope is held: above γ_b by Mercury's orbit alone, at least 7.1995 × 10⁹ standard uncertainties, and from γ_e on no rulers exists."
   - *Said in so many words (item 9 of the physics instructions):* nothing here weakens a result. The six sentences stand as written and now have a carrier for every slope, on a class wider than the page's own; Exports is narrowed to the conditions of the statements it exports, and no result is removed.
````


## 2. Each item's state

| Item | State | Where |
|---|---|---|
| C16-1 | **Applied** | `lib-requirements` list (b): 1 → 0, by the SPEC's own words (Q1's default, "nothing waits on it"); Q1 on a line of its own, "With the author, default applies: Q1 (optional engine checks, not requirements)" (rows 1, 2). The plan reader now reads 0, reliable, no wait. **Same treatment elsewhere: none changed**; every other SPEC whose list (b) is read as not 0 was read, and none says that nothing waits on an item that carries a default (section 3) |
| C16-2 | **Applied** | `attr-magnetism` list (b): "(0)" in its bold head, B11 cited as not blocking, by its own "With either answer this document carries the attribute's verdict and its general statements" (rows 3, 4): the reader now reads 0, reliable (before: not read). The two neutrino SPECs' list (d): EN's d1 to d4 written out, each with its first sentence and the author's words and date cited word for word from `particle-electron-neutrino`; each tag's d2 sentence unchanged, now in d2 (rows 5 to 8): the reader now takes d1 to d4 in both (before: none) |
| C16-3 | **On file before this pass; checked; no edit** | `plan\04_QUESTIONS_FOR_CHRIS.md` is a hand file: no program writes it (`tools\make_catalog.py` and `tools\plan_status.py` only read it; PLAN-TOOLS-3 changed its two heads by hand, backup `.before_tools3`). B3's head, "ANSWERED (5 December 2026, msg_1427 and msg_1428, word for word: …)", and A9's, "DECIDED ON FILE (your words of 2 December 2026, msg_1086, item 3, …)", were entered by PLAN-TOOLS-3 at 04:08; each quotation stands word for word in the archive (`GR\chris_words\msg_1427_1428_2026-12-05_…txt`; `chris_words_2026-11-12\msg_1086_2026-12-02_…txt`). A11's head is unchanged and open. The file was not written by this pass (last written 04:08:15) |
| C16-4 | **Applied** | `hk-verification` K3 (rows 9, 10): FROZEN.json's 73 verify lines name no `leanchecker` replay; its 44 `placed` entries do (4 LEAN-P1, 40 LEAN-WRITER-2); LEAN-WRITER-2's run on its 8 modules, each exit 0. FROZEN.json not touched |
| C16-5 | **Applied** | REV-16: one erratum paragraph at its head (row 15): the derivation's new text, "from γ_c, not from γ_b", with "seven decimals shown" for "seven significant digits shown"; the body as written (the check: the file without the erratum is the backup) |
| C16-6 | **Entered** | HANDOFF's next-release list (row 16) and FOR_CHRIS 12.4, item 20 (row 17): the six sentences of N5 stand (c7, no narrowing); Exports narrowed, told, with its old and new text word for word from the derivation's section 6 and the hand-back's section 3 (the two are the same); every lower bound cut (4.4996 × 10⁹ at the photosphere, the bound 4 499 689 547.543311051161468409503403230…; 7.1995 × 10⁹ at 1.6 R_S); the upgrade of section 6. The reading copy rebuilt. Nothing published changes |
| C16-7 | **Applied** | ⟨R16⟩ after each of the 15 places of ⟨DEC⟩: 10 in the grain SPEC, 5 in `object-granularity`'s (rows 11, 13); state lines (rows 12, 14). The build order of 04:36 read again: rows 24, 27 and 28, "(cycle)", in the first of its two cycles, which runs from row 9 (`wf-born-rule`); C15-2's notes not touched |


## 3. C16-1, the other SPECs read for the same treatment (none changed)

The test: a list (b) item that carries a default, where the SPEC's own words say nothing waits on it. Read: the 35 SPECs whose list (b) the plan programs read as not 0, or did not read (`plan\LISTS.md`), each (b) line and the "For the author" paragraph it points to.

- **A default, but the SPEC names what waits on it** (not changed):
  - `force-carrying-excitation` b3 (B9): "(Default: nothing is moved until you say. Here it decides whether the published page becomes S1.)"
  - `lib-axioms` b1 (B2): "what waits is the text in force for G3, SA-6, EP-1, EP-2 and A3's one holder, and FOR_THE_AUTHOR's items 1 to 5 … Its default: v0.6 stays the source; the document cites both"; b2 (B6): "the edition's number and hash … wait on the controller's freeze after B2".
  - `unify-gravity` b3 (B13 (b)): "decides UG-5"; its default on the author's list, "it is noted in your words in each document that needs it, and no index item is named".
  - `unify-electrostatics` b1 (B11): its (b) names the stop, "`DOCUMENTS.json`, can start "no", waits on "E3 (does it include magnetism and light)""; its line 294 builds on the default ("Magnetism and light are included on the default of question B11"), and under the other reading "Q2.5 and Q2.6 move there with their cards unchanged". The closest case: the SPEC does not say that nothing waits, so it is listed (section 4, item 1).
- **No default, and the SPEC names what the item decides** (not changed): `object-granularity` and `objects-framework` (B9, "it decides only the PORT part"; A10, the compact line), `geometry-baryon-constraints` (B9, "it decides only what becomes of the published page"), `wf-curvature` b1 (the values of the curvature of an arrangement that is not round), `gr-doc9-round-star` b1 (the NICER repository's wording: "The physics is decided on file (P-D; N1); the question is about the wording of his repository", and under "For the author" "nothing in Document 9 rests on either"; no default is named; listed, section 4, item 2), and the A1, A2, A4, A5, A6, A7 items and `space-charge` b1 to b7, `force-gravity-overlap` b1 to b3, `cosmology-list` b1 and b2, each with its stop.
- **Of another kind:** `build-particle-overview` (b) "B3 and A11 … **Total: 2.**", with B3 now ANSWERED on file (C16-3); its own words, "Until you answer, the particle documents are specified and nothing is built.", name no default that nothing waits on. The plan reader already reads B3 as answered (PLAN-TOOLS-3, section 3). Listed (section 4, item 3).


## 4. For the project manager (listed, not changed)

1. **`unify-electrostatics` b1 (B11)** (section 3): the document is built on B11's default, and the SPEC says what moves under the other answer, but its list (b) still numbers B11 among its stops. Whether its own words say nothing waits is yours to read; under C16-1's test it was not changed.
2. **`gr-doc9-round-star` b1**: the question is about the wording of the author's repository, and the SPEC says nothing in Document 9 rests on it; no default is named, so it is not of C16-1's kind.
3. **`build-particle-overview`**: its list (b) "Total: 2" still includes B3, answered on file.
4. **REV-16, line 1403** (row P12 of its section 2) carries the same sentence as line 2057; the erratum names it; the body is not changed.
5. **The SPEC of Document 12**: its next-release list (N5) and O3 still read "a3 first"; the hand-back (section 3): "The SPEC's next-release list was not edited in this round; the text is ready for it." Not in this pass's queue. FOR_CHRIS item 16's "N5 waits on a3" and the HANDOFF line of C14-2 stay as dated entries; the new ones say they take their place.
6. **`hk-verification` K3** still opens on "`FROZEN.json`'s 32 rows" (written at 03:46, before FREEZE-MERGE-2); the note beside it gives the 75 rows as they stand. Its T.5 against the two statement-level ties (PLAN-TOOLS-3, section 8, item 4) is not in the queue.
7. **The plan programs** (not run): `lib-requirements` list (b) now 0, so at their next run it loses its only wait (Q1), and with it `lib-lean`, `hk-verification` and `lib-physics-proofs` lose that blocker (PLAN-TOOLS-3, section 8, item 1); `attr-magnetism` list (b) is read (0); the two neutrino lists (d) give d1 to d4.
8. **DERIVE-RB-SLOPE**, the letter L for a Lipschitz constant in G-RB4's proof (FIX-DERIVE-RB-SLOPE's hand-back, section 6, item 6): not in the queue; the derivation is not changed here.
9. **The backups:** `SPEC.before_align16.md` beside each of the seven SPECs; in GR, `HANDOFF.before_align16.md`, `FOR_CHRIS_WHEN_HE_RETURNS.before_align16.md` and `reviews\REV-16.before_align16.md`; the old reading copy in the work folder.


## 5. The plan reader, before and after (run from the work folder; `tools\plan_status.py` writes nothing)

| SPEC | list (b): declared / read | list (d): items read |
|---|---|---|
| `lib-requirements` | 1 / read (wait Q1) → 0 / read, no wait | 4 → 4 |
| `attr-magnetism` | not read → 0 / read, no wait | 5 → 5 |
| `particle-muon-neutrino` | 1 / read (A7) → the same | 0 → 4 (d1 to d4) |
| `particle-tau-neutrino` | 1 / read (A7) → the same | 0 → 4 (d1 to d4) |
| `hk-verification`, `granularity-the-grain`, `object-granularity` | unchanged (0, 0, 2) | unchanged (4, 4, 7) |


## 6. The check script, the word check, and the files

`check_align16.py` (run `python -I -B -X utf8 check_align16.py` in `SERIES-ALIGN-16_work\`), its output at its last run, 05:15, the same as at 05:12 (`check_align16_output.txt`):

```
PASS  1. 17 edits (30 places) in 10 files: each new text as often as placed; each replaced text gone; undoing them gives the backups (HANDOFF from its heading on)
PASS  HANDOFF other writers
         above the heading, other writers changed or added lines since the backup (['replace']); from the heading on, the file is the backup with this pass's line
PASS  2. every quoted text stands in its source (34)
PASS  3. numbers: the bounds cut at five significant digits, 4.4997e9 above the bound (True); the four edges at seven decimals, 13 significant digits (True); FROZEN.json as the K3 note says it (True) {'rows': 75, 'verify': 73, 'verified': 59, 'vcl': 14, 'verify_leanchecker': 0, 'placed': 44, 'placed_leanchecker': 44, 'lean_p1': 4, 'writer2': 40, 'states': {'placed': 44, 'verified': 28, 'frozen': 2, 'proved': 1}}; leanchecker_run 8 lines exit=0 (True); the build order: rows 24, 27, 28 in the first of two cycles, which runs from row 9 (True)
PASS  4. the plan reader: lib-requirements (b) 0, attr-magnetism (b) 0 and read, the two neutrinos' (d) d1 to d4 read; nothing else read differently
         []
         {'LIBREQ': '1/True -> 0/True; d 4 -> 4', 'MAGN': 'None/False -> 0/True; d 5 -> 5', 'MUNU': '1/True -> 1/True; d 0 -> 4', 'TAUNU': '1/True -> 1/True; d 0 -> 4', 'HKVER': '0/True -> 0/True; d 4 -> 4', 'GRAIN': '0/True -> 0/True; d 4 -> 4', 'OG': '2/True -> 2/True; d 7 -> 7'}
PASS  5. HANDOFF: this pass's line last under the heading, only next-release lines below it (True); FOR_CHRIS: item 20 after 19 in 12.4 (True); the reading copy written after the file, holding item 20, the old copy kept (True); REV-16: its body the backup's, the erratum at its head only (True); 04_QUESTIONS_FOR_CHRIS.md untouched (written 04:08:15), B3's and A9's quotations word for word in the archive, A11 open (True)
PASS  6a. listed words in this pass's own words: 0 []; in quoted texts only: []
PASS  6b. the project's check_words.py, each file against its backup: new hits 0
         LIBREQ    hits before    0, after    0; new: none
         MAGN      hits before    0, after    0; new: none
         MUNU      hits before    0, after    0; new: none
         TAUNU     hits before    0, after    0; new: none
         HKVER     hits before    0, after    0; new: none
         GRAIN     hits before    0, after    0; new: none
         OG        hits before    1, after    1; new: none
         REV16     hits before    0, after    0; new: none
         HANDOFF   hits before  225, after  225; new: none
         FORCHRIS  hits before   26, after   26; new: none
PASS  7. files written: 31 (10 files, 10 backups, the reading copy and its old copy, the work folder, the report), none in a forbidden place
ALL PASS
```

Files in `TR\reviews\SERIES-ALIGN-16_work\`: `check_align16.py` and `check_align16_output.txt`; `rows.json` (every row with its file, line, old and new text); `cw\` (the word check's outputs, before and after); `check_report.py` and `check_report_output.txt` (section 1 of this report against `rows.json`); `FOR_CHRIS_WHEN_HE_RETURNS.before_align16.html` (the old reading copy), `replay_before.html` (the tool's output on the backup, identical to it), `html_kicker.txt` and `html_time.txt`; `show_b.py` and `read_lists.py` (the readers used for section 3 and the plan reader's readings).
