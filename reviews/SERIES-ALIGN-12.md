# SERIES-ALIGN-12: the twelfth consistency pass (the queue `specs\SERIES_ALIGN_12_QUEUE.md`)

State: DONE. Files written Sun 6 December 2026, 03:09 PST (by `date`); the reading copy rebuilt at 03:09 PST (by `date`); this report composed at 03:14 PST (by `date`) by `SERIES-ALIGN-12_work\compose_report.py` from the rows of `rows.json`, the check's output and the list of places, after the check script passed; the prose is the agent's. Read: PHYSICS_RULES (7 to 14), PROOF_GATE.md and GR_PROMPT.md whole; the queue (C12-1 to C12-4); SERIES-ALIGN-11 whole and its work folder (`apply_align11.py`, `check_align11.py`, `compose_report.py`); CHECK-PUBLISHED-F1-F2 whole; CHECK-DERIVE-UNITS-A2 sections 5.1 and 5.2; DERIVE-UNITS-A2 (sections 0, 1 at its law list, 4, 5, 6, 9, 10, at their lines); CHECK-DERIVE-T sections 1, 5.6 to 5.9, 7 to 10; DERIVE-T (read only, at its msg_611 lines; its folder is one other agents write in); the archive's msg_611 and msg_1397 (both archives); the end of `GR\HANDOFF.md`; `GR\FOR_CHRIS_WHEN_HE_RETURNS.md` Part 12; `GR\FOR_CHRIS_UPDATE_tools\make_for_chris_html.py` whole; every line of GR and TR that names msg_611 or the phrase "frames with no force share" (by `find_c12_4.py`, a walk of the folder GR-Dec 3 only).

- **Applied:** C12-1, C12-2, C12-3, C12-4.
- **13 files changed: 40 edits, 6 state sentences, one appended line** (47 rows, section 1), each file backed up first beside itself (`.before_align12` before the extension; a derivation `<name>.md.before_align12`; the pre-pass sha256 of each is in `rows.json`, and the check compares it with the backup):
  - `TR\docs\units-distance-velocity\derive\DERIVE-UNITS-A2.md` (C12-1: 16 edits and its state sentence), as `DERIVE-UNITS-A2.md.before_align12`;
  - for C12-4, in `TR\docs`: `cosmo-closure\derive\EDGE_CLOCK.md` (3 places), `cosmo-closure\derive\PART_B_CLOSURE.md` (4), `cosmo-registered-edge\SPEC.md` (2), `force-carrying-excitation\SPEC.md` (1), `overlap-edge\derive\OVERLAP_EDGE.md` (5), each with its state sentence; in `GR\specs`: `DERIVE-ATONCE_MESSAGE.md` (1), `DERIVE-ATONCE2_MESSAGE.md` (1), `DOC-3_SPEC.md` (3), `DOC-6_SPEC.md` (1), `DOC-6_SPEC_v2.md` (1), with no state sentence (none of them has a state line of this kind; each note names this pass);
  - for C12-2 and C12-3: `GR\HANDOFF.md` (one line, appended: now line 1400), `GR\FOR_CHRIS_WHEN_HE_RETURNS.md` (Part 12.4, items 1 and 2, lines 700 and 705).
- **The reading copy** `READING-COPIES\FOR_CHRIS_WHEN_HE_RETURNS.html` rebuilt with `GR\FOR_CHRIS_UPDATE_tools\make_for_chris_html.py <in.md> <out.html> "<kicker>"`. Before the rebuild the tool was run on the backup of the Markdown file with the old copy's own line under the title: its output was the old copy byte for byte (`cmp`), so the tool and the file agree. The old copy is kept as `SERIES-ALIGN-12_work\FOR_CHRIS_WHEN_HE_RETURNS.before_align12.html` (in the work folder, not in the author's reading folder). The new line under the title: "Reading copy of GR-Dec 3\FOR_CHRIS_WHEN_HE_RETURNS.md, made 6 December 2026, 03:09 PST. The Markdown file is the source. Newest: Part 12 (nothing is required of you; four questions wait, each with its default; my corrections come first); in 12.4, items 1 and 2 now carry the independently checked texts for your next release." 200,310 bytes, 17 parts in the contents, no duplicate ids.
- **How.** `build_edits.py` cuts every placed text from its source and checks it there (the published check's 4.6, 5.6, 5.7, section 1 and the new texts of CP-1, CP-3, CP-4, CP-5; the author's msg_611 and msg_1397 from the archive, whole; the first check's 5.1 text, which K-6 carried) and writes `edits.json`; `apply_align12.py` checked that every old text occurs exactly once in its file at the moment it is applied, then backed up and wrote each file (a check that it did not change during the run), and wrote `rows.json`. HANDOFF.md was written by an append only: the SERIES-ALIGN-11 line was the file's last line, and the project manager's log lines stand above the heading.
- **Not touched:** the live axioms folder; any Lean file; any instruction, hook or config file; HASHES.sha256, RELEASE.md, .zenodo.json, CITATION.cff; anything published (Document 6, Document 11 and the index pages are changed nowhere; their texts go to the author); the eight folders where agents write now (DERIVE-T, in `objects-framework\derive`, was read only; FIX-DERIVE-T is applying CHECK-DERIVE-T there); the library candidates (section 5 says why); the reviews (CHECK-DERIVE-UNITS-A2 included, section 0). No build, no Lean run.
- **Checks.** `check_align12.py` passes (section 7). The project's `check_words.py` on each changed file and on its backup gives the same number of hits in our own sentences before and after, in every file (`SERIES-ALIGN-12_work\cw\`), and the check script finds no listed word in the added texts; the one listed word in a quoted text stands in msg_611, the author's own words, quoted whole as the brief asks.


## 0. No watering down (rule 9 of the physics instructions)

- **Weakened: nothing.** No result on file is written weaker than before. Each text this pass removed is: a sentence wider than the mathematics, narrowed to what the mathematics gives (below); a text replaced by the independent check's wider text; a misquotation of a published line; a state line that the independent check has made out of date ("not yet independently checked", "not computed" for what is now computed); or, for C12-4, nothing: the notes are added beside the statements, which stay as they were.
- **Narrowed, said in so many words:**
  1. DERIVE-UNITS-A2, section 0 item 8, K-6 and R1: "held bodies of different make test ONE-RATE's gradient, not A3.2" (with "which holds for every ratio" in K-6 and R1) now reads "at a place, held bodies of different make test ONE-RATE's gradient, not A3.2, which holds for every ratio; carried round closed paths they test A3.1 with A3.2" (CHECK-PUBLISHED-F1-F2 CP-1). Why: without "at a place" the sentence is wider than the mathematics. Round a closed path at a moment the integral of each held body's holding reading is zero, and a reading with a nonzero integral meets A3.1 with A3.2 for no rest amount that is a function of the place (`closed_path_reading_integral_zero`, `nonzero_loop_meets_no_balance`; its checks F1-g, F1-h). The first check's support sentence, "any holding reading w_k is met by ρ_k with C²∇ln ρ_k = w_k − w", DOES NOT AGREE as written (F1-S); its true form is at a place (`every_reading_met_at_a_place`). This narrows an overstatement and widens what held bodies test: nothing derived is lost. No premise of general relativity is assumed by the narrower words; the wider words had hidden a test of A3.1 with A3.2.
  2. C12-4: where a file cited msg_611 as naming the time (as confirmed, as "the time of msg_611", as "msg_611: the time the observers with no force on them share"), a note now says, in the check's words, that msg_611 gives that one time must be named, that msg_1397 is the hint that names the free observers' shared time, that this phrase names more than one time (the family that falls freely from rest at infinite distance and the family that rises freely and comes to rest there), and that the onset observations decide. This narrows what a hint is cited as carrying; no result rested on it as a premise (DERIVE-T keeps T-NAME "as the hint's reading; never as a premise of a result"), and the hint itself stands (msg_1397). The author's words are quoted whole from the archive and given no new meaning. The premise of general relativity the check names here, the relativity of simultaneity, keeps the burden (CHECK-DERIVE-T 5.5); nothing here moves it.
  3. In the release texts for the author (not on any page): each printed sentence of Document 6's 3.1 (ii) and each of Document 11's twenty-one places is narrowed to what its carrier gives, with the rest stated on ONE-RATE, a named premise; the printed sentences are the texts' special cases, so nothing proved is removed (CHECK-PUBLISHED-F1-F2 4.5, 7). This is the check's narrowing, placed in the next-release list as it stands.
- **Strengthened or widened here:** K-6's texts (the three widenings below); K-8: "does not exclude" (a model each way), SA-4's own source (one make; GR3 under "Not included"), eleven further lines of Document 11 and the related use at line 2044, the "Without it" cell that says less than the mathematics, and the 5.7 texts; n9: computed at places of platforms (no jump, with or without ONE-RATE, for an arrangement every part of which is still; a reading the same on one side of a surface and different on the other neither given nor excluded); the state of the finding on Document 11, independently checked; Document 11's line 895 quoted as the page prints it.
- **The published check's widenings of the first check's proposals** (the queue asks for them here):
  1. Document 6, first sentence: bodies compared with each other: two bodies need the same holding force per unit rest amount along a direction at a place exactly when the ratio of their rest amounts does not change along it there (`pair_same_along_iff`; F1-d), so two bodies whose rest amounts both change, with the same logarithmic gradient, need the same holding force as each other and not (i)'s. The first check's text spoke of each body against (i) only.
  2. The same sentence, along a direction: a body needs (i)'s holding force along v exactly when its rest amount does not change along v there (`varying_rest_amount_along_iff`).
  3. The same sentence, every open set, not only connected ones: on every open set a body needs (i)'s holding force at every place exactly when its rest amount is the same near each place of the set (`same_holding_open_iff_locally_same_ratio`; F1-f); "connected" is needed only for "the same at every place".
  4. The same sentence: "whatever the value of its rest amount" keeps the printed "does not depend on it" in sight.
  5. Document 6, second sentence: held bodies carried round a closed path at a moment, of every make, test A3.1 with A3.2, with no reading of the ratio (`closed_path_reading_integral_zero`, `nonzero_loop_meets_no_balance`); and with an independent reading of the ratio they test them between places, Δln(μ_k/μ_k′) = ∫(w_k − w_k′)·dr/C² (kept).
  6. Document 11: "does not give" becomes "neither gives nor excludes": a model each way (`step7_neither_gives_nor_excludes`).
  7. Document 11: SA-4's own source names one make and lists GR3 under "Not included" (stronger than "SA-4 as published does not state it").
  8. Document 11: eleven further lines carry the premise (twenty-one printed places in all, the index pages included).
  9. Document 11: at places of platforms a reading that compares different makes has no jump at any surface, with or without ONE-RATE (`cross_make_ratio_continuous_along_path`); whether such a reading is the same on one side of a given surface and different on the other is neither given nor excluded (`marking_member`, every differentiable surface); at Z not computed. The first check left all of it not computed.
  10. Document 11: the printed cell "Without it: no own reading to compare between places" says less than the mathematics.
  11. Not placed here (not in the queue; for the project manager): the check's D7, held bodies carried round a closed path as a deciding observation (CP-7), and its unfounded objections 15 to 20 (CP-6). Both are widenings of the derivation; leaving them for its next fix round weakens nothing on file.
- **The published check's one narrowing of the first check's proposal:** "not A3.2" holds at a place only (item 1 of "Narrowed" above).
- **Not applied, and why:** CP-2 (the first check's 5.1 sentence, in CHECK-DERIVE-UNITS-A2): a review's text, and the queue names the derivation; the derivation no longer carries that sentence's universal form. CP-6 and CP-7: not in the queue (above).


## 1. Every change, with its file, its line and the exact old and new text

Line numbers are those of the files as written now. In the notes of C12-4, "full" is the note that quotes msg_611 and msg_1397 whole; "short" points to it.

### 1. `TR\docs\units-distance-velocity\derive\DERIVE-UNITS-A2.md`, line 5, the state sentence (appended to the state line)

Old: none.

New:

````text
**Changed Sun 6 Dec 2026, 03:09 PST (by `date`)** by SERIES-ALIGN-12 (`reviews\SERIES-ALIGN-12.md`): C12-1 (CHECK-PUBLISHED-F1-F2, the independent check of K-6 and K-8, applied in its words: K-6's exact texts are its 4.6 texts; K-8 quotes Document 11's line 895 exactly and carries its 5.7 texts, "does not exclude", SA-4's source, the eleven further lines and the "Without it" cell; section 0 item 8 and R1 say "at a place" and add the closed-path test; n9 carries what is now computed; item 8, the P5 row of the law list, K-8 and R1b say the finding on Document 11 is independently checked). The state before this pass is `DERIVE-UNITS-A2.md.before_align12` beside this file. Nothing derived; no build.
````

### 2. `TR\docs\units-distance-velocity\derive\DERIVE-UNITS-A2.md`, line 32, C12-1 (i), section 0 item 8

Old:

````text
Its second printed sentence is also wider than its carrier: held bodies of different make test ONE-RATE's gradient, not A3.2 (K-6). The same premise is published in Document 11 (its P5; K-8; the checker's finding, not yet independently checked).
````

New:

````text
Its second printed sentence is also wider than its carrier: at a place, held bodies of different make test ONE-RATE's gradient, not A3.2, which holds for every ratio; carried round closed paths they test A3.1 with A3.2 (K-6). The same premise is published in Document 11 (its P5; K-8; independently checked: CHECK-PUBLISHED-F1-F2, F2 AGREE). *[SERIES-ALIGN-12 (queue C12-1; CHECK-PUBLISHED-F1-F2 4.4, its correction CP-1): "at a place" and the closed-path test added, in the check's words, and the state of the finding on Document 11 brought up to date. Why: without "at a place" the sentence was wider than the mathematics; round a closed path at a moment the integral of each held body's holding reading is zero, and a reading with a nonzero integral meets A3.1 with A3.2 for no rest amount that is a function of the place (`nonzero_loop_meets_no_balance`). A narrowing of an overstatement, and a widening of what held bodies test; the text before this pass is in `DERIVE-UNITS-A2.md.before_align12`.]*
````

### 3. `TR\docs\units-distance-velocity\derive\DERIVE-UNITS-A2.md`, line 72, C12-1 (iv), the law list's P5 row

Old:

````text
To the author with R1b (the checker's finding, not yet independently checked).
````

New:

````text
To the author with R1b (independently checked: CHECK-PUBLISHED-F1-F2, F2 AGREE; SERIES-ALIGN-12, queue C12-1).
````

### 4. `TR\docs\units-distance-velocity\derive\DERIVE-UNITS-A2.md`, line 196, C12-1 (iii), K-6's exact texts

Old:

````text
Exact text to set beside 3.1 (ii): "At a place, the holding force per unit rest amount is the same for every body whose rest amount, read in the own units of the observers on platforms, does not change there (for every body, w_k = w + C²∇ln(μ_k/μ), μ the rest amount of the make that fixes the own units); on a connected open set of places, for every body whose rest amount is the same at every place of it: for the make that fixes the own units by definition, for every other make on ONE-RATE. Held bodies of different make test ONE-RATE's gradient, not A3.2, which holds for every ratio; with an independent reading of the ratio at the places compared they test A3.1 with A3.2; bodies let go bear on it through A3.4 with the inertia (A3-M, UNTRACED)."
````

New:

````text
Exact texts to set beside 3.1 (ii), each beside its printed sentence (CHECK-PUBLISHED-F1-F2 4.6, the independent check of this finding): beside "The holding force per unit rest amount is the same for every body at a place: the conclusion of (i) holds for every rest amount of the probe and does not depend on it.": "For every body, axioms A3.1 and A3.2 give C²∇ₓ(f·μ_k) = f·μ_k·w_k, with μ_k its rest amount read in the own units of the observers on platforms; so w_k = w + C²∇ₓln(μ_k/μ), with w the reading of (i) and μ the rest amount of the make that fixes the own units. At a place, bodies need the same holding force per unit rest amount along a direction exactly when the ratios of their rest amounts do not change along it there, and a body needs the holding force of (i), whatever the value of its rest amount, exactly when its rest amount does not change there. On every open set of places, a body needs it at every place exactly when its rest amount is the same near each place of the set; on a connected open set, exactly when its rest amount is the same at every place of it: for the make that fixes the own units by definition, for every other make on ONE-RATE." Beside "The observations of bodies of different make held or let go at a place are a test that axiom A3.2 passes or fails.": "At a place, held bodies of different make test ONE-RATE's gradient, not A3.2: A3.1 with A3.2 hold for every ratio of rest amounts, and every holding reading that another make shows at a place is met by such a ratio. Carried round a closed path at a moment, held bodies of every make test A3.1 with A3.2: the integral of each make's holding reading round the path is zero, each make's rest amount being a function of the place. With an independent reading of the ratio at the places compared, held bodies test A3.1 with A3.2 between places: Δln(μ_k/μ_k′) = ∫(w_k − w_k′)·dr/C². Bodies let go bear on ONE-RATE's gradient only through A3.4 with the inertia (A3-M, UNTRACED)." Carrier line beside "Carried by (i), for every μ ≠ 0; no proof of its own.": "(i) for every constant μ ≠ 0 (`balanceOn_iff_clockStepOn`); for a rest amount that changes with the place, A3.1 with A3.2 (DERIVE-UNITS-A2, step 6; Lean statements to be frozen from `varying_rest_amount_reading`, `pair_same_along_iff`, `same_holding_open_iff_locally_same_ratio`, `nonzero_loop_meets_no_balance`, `every_reading_met_at_a_place`, scratch, not yet in the library)."
````

### 5. `TR\docs\units-distance-velocity\derive\DERIVE-UNITS-A2.md`, line 196, C12-1 (iii), K-6's note

Old:

````text
rule 9 (the first wording narrowed the printed sentence more than the mathematics does).]*
````

New:

````text
rule 9 (the first wording narrowed the printed sentence more than the mathematics does).]* *[SERIES-ALIGN-12 (queue C12-1; CHECK-PUBLISHED-F1-F2 4.3 to 4.6, its correction CP-1): the exact text above was CHECK-DERIVE-UNITS-A2 5.1's (it stands there word for word, and in `DERIVE-UNITS-A2.md.before_align12`); the independent check's texts replace it, each beside its printed sentence, with its carrier line. They are wider than it in three places, each true: bodies compared with each other along a direction (`pair_same_along_iff`); every open set of places, on which a body needs (i)'s holding force at every place exactly when its rest amount is the same near each place of the set, not only connected ones (`same_holding_open_iff_locally_same_ratio`); held bodies carried round a closed path test A3.1 with A3.2 (`nonzero_loop_meets_no_balance`). They are narrower in one, an overstatement: "not A3.2" holds at a place (`every_reading_met_at_a_place`). The printed sentences are their case of a rest amount that is the same at every place, so nothing proved is lost (CHECK-PUBLISHED-F1-F2 4.5).]*
````

### 6. `TR\docs\units-distance-velocity\derive\DERIVE-UNITS-A2.md`, line 197, C12-1 (ii), K-8's text: line 895

Old:

````text
the same row in 3.7's hypothesis table, whose column "Without it" reads "(a) no own reading to compare between places";
````

New:

````text
the same row in 3.7's hypothesis table, where the page prints With it "(i), (a)" and Without it "no own reading to compare between places" (line 895), as the check rendered it;
````

### 7. `TR\docs\units-distance-velocity\derive\DERIVE-UNITS-A2.md`, line 197, C12-1 (iv), K-8: the eleven further lines

Old:

````text
with 3.2, 3.3 and 3.6." The exact class: P5 is a DEFINITION
````

New:

````text
with 3.2, 3.3 and 3.6." Eleven further lines of Document 11 carry the same premise (CHECK-PUBLISHED-F1-F2 section 1, one of its additions): line 328 (the claim box, "In mathematics"): "3.7 Own units: a clock, a ruler or a quantum of a given make reads the same own value at every place; with 3.2, 3.3 and 3.6."; line 342 (Requires: "SA-4 (own units)"); line 541 (section 1, not load bearing: "B's own clock, rulers and quanta read their own values at Z as everywhere: nothing in B's own readings marks Z or any observer's surface."); line 620 (2.7: "No reading of an object's own instruments marks any surface it passes."); line 878 (3.7 (iii)'s carrier: "own units DEFINITION"); line 883 (3.7 (iv): "(a) no reading of an object's own instruments marks any surface it passes, A's Z, any observer's own surface and its own included ((i));"); line 1118 (the chain: "include own_units, special_relativity_at_a_place — SA-4; SA-5 (IMPORT, reduced)"); line 1170 ("3.7 Own units, and the results of 3.3 and 3.6 | no Lean statement of its own"); line 1412 (appendix: "Premises: own units (SA-4); ... Read as a statement that no reading of the object's own instruments marks the surface it passes, they hold for every object and every surface."); line 1497 (A.7: "no such reading marks any surface it passes"); line 1513 (listed under "Shown with no hypothesis past Z": "no reading of an object's own instruments marks any surface (3.7 (i))"). A related use, not checked: line 2044, the docstring of `registration_edge_of_every_observer` shown on the page: "`ε` and `E_cap` are own readings, the same number in every observer's own units (DEFINITION, SA-4, for `ε` through Planck's constant; for `E_cap` by its definition as one symbol for every observer's own units, CHECK-BOUNDARY C5)." The exact class: P5 is a DEFINITION
````

### 8. `TR\docs\units-distance-velocity\derive\DERIVE-UNITS-A2.md`, line 197, C12-1 (iv), K-8: does not exclude

Old:

````text
which A3 with the standing-wave axiom does not give (step 7). So 3.7 (i)'s first sentence
````

New:

````text
which A3 with the standing-wave axiom does not give (step 7) and does not exclude (ρ ≡ 1 meets every premise). So 3.7 (i)'s first sentence
````

### 9. `TR\docs\units-distance-velocity\derive\DERIVE-UNITS-A2.md`, line 197, C12-1 (iii), (iv), K-8: SA-4's source, the cell, the state, the 5.7 texts

Old:

````text
does not state P5. Whether, without ONE-RATE, a reading of B that compares two makes marks Z is not computed (n9). The checker's finding, not yet independently checked. It goes to the author (R1b); nothing on any page is changed here.
````

New:

````text
does not state P5. SA-4's source (SECONDARY v0.6, SA-4) names one make and lists GR3 under "Not included"; the published FD states sameness only for clocks of the same make inside a frame. Whether, without ONE-RATE, a reading of B that compares two makes marks Z is not computed (n9); at places of platforms it is now computed (n9). The printed cell "Without it: no own reading to compare between places" says less than the mathematics (CHECK-PUBLISHED-F1-F2 5.6; F2-e and 5.4 are that check's places): "without ONE-RATE for a second make, readings in the make that fixes B's own units still compare between places (a definition), and a reading that compares different makes compares by exp(∫(w_k − w_inst)·dr/C²) between places of platforms (F2-e), with no jump there (5.4)". Independently checked: CHECK-PUBLISHED-F1-F2 (F2 AGREE, with four additions, placed here: SA-4's source, the eleven further lines, line 895 quoted exactly, and n9 computed at places of platforms). Exact texts to set beside the printed lines, word for word from CHECK-PUBLISHED-F1-F2 5.7: (1) **[own]** (line 632): "[own] read on the object's own instruments, of the make that fixes its own units (SA-4): for that make the same number at every place by definition; for a clock, ruler or quantum of another make, the same number at every place of the path on ONE-RATE for that pair, and otherwise changed along the path by exp(∫(w_k − w_inst)·dr/C²) between the places of platforms it passes (DERIVE-UNITS-A2, step 6, with (L)'s clause A-2 at each event)." Line 1265 the same in short. (2) **P5** (line 1432), two rows: "P5 | Own units: a clock, ruler or quantum of the make that fixes the object's own units reads the same own value at every place | DEFINITION (SA-4) | | 3.3 (ii), (iii); 3.7" and "P5′ | ONE-RATE: a clock, ruler or quantum of any other make that the object carries, read on its own instruments, reads the same value at every place of its path | PREMISE: A3 with the standing-wave axiom neither gives nor excludes it (DERIVE-UNITS-A2, step 7); between places of platforms it holds exactly where ∫(w_k − w_inst)·dr = 0 between them | | 3.3 (iii); 3.7 (i), (iv) (a), for readings that compare different makes". (3) **3.7's hypothesis table** (line 895), two rows: "Own units, the make that fixes B's own units | DEFINITION (SA-4) | (i), (a) for readings in that make | —" and "ONE-RATE for every other make B carries | PREMISE (A3 with the standing-wave axiom neither gives nor excludes it) | (i), (a) for readings that compare different makes | such a reading changes along B's path by exp(∫(w_k − w_inst)·dr/C²) between places of platforms, with no jump there for an arrangement every part of which is still; whether it is the same on one side of a given surface and different on the other is not decided by A3 with the axiom; at Z not computed". (4) **3.3 (iii)** (line 719): "B's own account. B's own clock and rulers, of the make that fixes B's own units, read their own values by definition; a quantum or an instrument of another make that B carries reads its make value on B's own instruments on ONE-RATE for that pair along B's path, and otherwise a value that changes along the path by exp(∫(w_k − w_inst)·dr/C²) between the places of platforms B passes." Carrier (line 721): "... own units DEFINITION (SA-4) for the make that fixes B's own units; ONE-RATE, a PREMISE, for readings that compare different makes." (5) **3.7 (i)** (line 869), first sentence: "At the place of Z, B's own clock and rulers read their own values, as at every place (a definition); a quantum or an instrument of another make that B carries does so on ONE-RATE for that pair along B's path." Second sentence: "Nothing in B's readings in the make that fixes its own units marks Z, A's own surface, or any observer's own surface. A reading that compares different makes B carries marks none of them on ONE-RATE; without ONE-RATE, at places of platforms it has no jump at any surface (for an arrangement every part of which is still), and A3 with the standing-wave axiom neither gives nor excludes one that is the same on one side of a given surface there and different on the other; at Z it is not computed." Third sentence unchanged. Carrier (line 870): "DEFINITION own units (SA-4) for readings in one make; ONE-RATE (PREMISE) for readings that compare different makes; the carrier's own account (carrier_at_place PROVED)." (6) **3.7 line** of both index pages (line 421) and of Document 11 (line 328): "3.7 Own units: a clock, a ruler or a quantum of the make that fixes the object's own units reads the same own value at every place (a definition); one of another make does so on ONE-RATE, which A3 with the standing-wave axiom neither gives nor excludes; with 3.2, 3.3 and 3.6." (7) **The seven "marks" sentences** (lines 541, 620, 883, 1412, 1497, 1513, and 869 above): "no reading of an object's own instruments in the make that fixes its own units marks any surface it passes; with ONE-RATE, no reading that compares different makes it carries does either (3.7 (i) says what holds without it)". At line 1513 the item moves from "Shown with no hypothesis past Z" to: "shown for readings in one make; for readings that compare different makes, on ONE-RATE". (8) **Requires** (line 342): "SA-4 (own units, one make); ONE-RATE for readings that compare different makes (a premise; DERIVE-UNITS-A2)". **The chain** (line 1118): add "hypothesis one_rate — readings that compare different makes". (9) **Beside SA-4** on the axioms page (offered; the page is the author's): "Own units are fixed by one make. That a clock, ruler or quantum of another make reads the same value at every place is ONE-RATE, which this definition does not state." It goes to the author (R1b); nothing on any page is changed here.
````

### 10. `TR\docs\units-distance-velocity\derive\DERIVE-UNITS-A2.md`, line 197, C12-1 (ii), K-8's fix note: line 895

Old:

````text
One rendering differs from the checker's: the check writes the hypothesis table's cell as "Without it: no own reading to compare between places"; the local copy prints the column "Without it" with the cell "(a) no own reading to compare between places", which is quoted here.
````

New:

````text
The check writes the hypothesis table's cell as "Without it: no own reading to compare between places"; the page prints With it "(i), (a)" and Without it "no own reading to compare between places" (line 895), as the check rendered it.
````

### 11. `TR\docs\units-distance-velocity\derive\DERIVE-UNITS-A2.md`, line 197, C12-1 (ii) to (iv), K-8's note

Old:

````text
while SA-4 as published does not state it.]*
````

New:

````text
while SA-4 as published does not state it.]* *[SERIES-ALIGN-12 (queue C12-1; CHECK-PUBLISHED-F1-F2 5.1, 5.2, 5.4 to 5.7 and its corrections CP-3, CP-4): the fix note's sentence on line 895 misquoted the page ("(a)" belongs to the column "With it"), and so did the text's rendering of that row: both now give the page's line as the check rendered it. Added in the check's words: "does not exclude", SA-4's source, the eleven further lines and the related use at line 2044, the "Without it" cell, and the 5.7 texts. The finding's state is the independent check's verdict. The text before this pass is in `DERIVE-UNITS-A2.md.before_align12`.]*
````

### 12. `TR\docs\units-distance-velocity\derive\DERIVE-UNITS-A2.md`, line 270, C12-1 (iv), n9

Old:

````text
where there is no platform. Not computed. *[Fix CU-15:
````

New:

````text
where there is no platform. At places of platforms it is computed: such a reading has no jump at any surface, with or without ONE-RATE, for an arrangement every part of which is still (`cross_make_ratio_continuous_along_path`), and A3 with the standing-wave axiom neither give nor exclude one that is the same on one side of a given surface and different on the other (`marking_member`); at Z, where no platform is, neither is computed. *[SERIES-ALIGN-12 (queue C12-1; CHECK-PUBLISHED-F1-F2 5.4, its correction CP-5): the last sentence, which said that this is not computed, is replaced by what the check computed, in its words. A widening.]* *[Fix CU-15:
````

### 13. `TR\docs\units-distance-velocity\derive\DERIVE-UNITS-A2.md`, line 277, C12-1 (i), R1: at a place

Old:

````text
and so held bodies of different make read ONE-RATE's gradient, not A3.2, which holds for every ratio (K-6).
````

New:

````text
and so, at a place, held bodies of different make test ONE-RATE's gradient, not A3.2, which holds for every ratio; carried round closed paths they test A3.1 with A3.2 (K-6).
````

### 14. `TR\docs\units-distance-velocity\derive\DERIVE-UNITS-A2.md`, line 277, C12-1 (iii), R1: the texts in K-6

Old:

````text
The exact text to set beside 3.1 (ii), both sentences, is in K-6, for your next release.
````

New:

````text
The exact texts to set beside 3.1 (ii), both sentences and the carrier line, are in K-6, for your next release: they are the independently checked texts of CHECK-PUBLISHED-F1-F2 4.6, wider than the first check's text in three places (bodies compared with each other along a direction; every open set of places, not only connected ones; held bodies carried round a closed path test A3.1 with A3.2) and narrower in one, an overstatement ("not A3.2" holds at a place). *[SERIES-ALIGN-12 (queue C12-1; CHECK-PUBLISHED-F1-F2 CP-1): "at a place" and the closed-path test added above, in the check's words; this sentence brought up to date.]*
````

### 15. `TR\docs\units-distance-velocity\derive\DERIVE-UNITS-A2.md`, line 278, C12-1 (iv), R1b: the state

Old:

````text
(the checker's finding, not yet independently checked; for your next release)
````

New:

````text
(independently checked: CHECK-PUBLISHED-F1-F2, F2 AGREE, with four additions; for your next release)
````

### 16. `TR\docs\units-distance-velocity\derive\DERIVE-UNITS-A2.md`, line 278, C12-1 (iv), R1b: the additions

Old:

````text
the premise ONE-RATE, which the conservation laws with the standing-wave axiom do not give. SA-4 as published does not state it. The printed words and the exact class are in K-8.
````

New:

````text
the premise ONE-RATE, which the conservation laws with the standing-wave axiom do not give and do not exclude (step 7). SA-4 as published does not state it, and SA-4's own source names one make and lists GR3 under "Not included". Eleven further lines of Document 11 carry the same premise: twenty-one printed places in all, nineteen lines of Document 11 and the 3.7 line of each index page. The printed cell "Without it: no own reading to compare between places" says less than the mathematics. The printed words, the exact class and the independently checked texts to set beside each printed line (CHECK-PUBLISHED-F1-F2 5.7) are in K-8. *[SERIES-ALIGN-12 (queue C12-1): the independent check's verdict and its additions placed.]*
````

### 17. `TR\docs\units-distance-velocity\derive\DERIVE-UNITS-A2.md`, line 285, C12-1, watering down: this pass's narrowing and widenings

Old:

````text
*[Fix: this list added. Why: CHECK-DERIVE-UNITS-A2 section 12 (closing paragraph) and section 14 item 4.]*
````

New:

````text
*[Fix: this list added. Why: CHECK-DERIVE-UNITS-A2 section 12 (closing paragraph) and section 14 item 4.]* **Made by SERIES-ALIGN-12 (queue C12-1), from CHECK-PUBLISHED-F1-F2, said in so many words:** one narrowing, of an overstatement: "held bodies of different make test ONE-RATE's gradient, not A3.2" now holds "at a place" (section 0 item 8, K-6, R1), because round a closed path held bodies test A3.1 with A3.2 (`nonzero_loop_meets_no_balance`). Widenings: K-6's texts (bodies compared with each other along a direction; every open set of places; the closed-path test); K-8's "does not exclude", SA-4's source, the eleven further lines and the "Without it" cell; n9 computed at places of platforms. Nothing proved is removed (CHECK-PUBLISHED-F1-F2 4.5).
````

### 18. `TR\docs\cosmo-closure\derive\EDGE_CLOCK.md`, line 1, the state sentence (appended to the state line)

Old: none.

New:

````text
**Changed Sun 6 Dec 2026, 03:09 PST (by `date`)** by SERIES-ALIGN-12 (`reviews\SERIES-ALIGN-12.md`): C12-4 (CHECK-DERIVE-T's correction on msg_611 placed beside each statement here that cites msg_611 as naming the time, in full at the first place and in short at the others; nothing else changed). The state before this pass is `EDGE_CLOCK.md.before_align12` beside this file. Nothing derived; no build.
````

### 19. `TR\docs\cosmo-closure\derive\EDGE_CLOCK.md`, line 33, C12-4, section 1: msg_611's quotation (full note)

Old:

````text
If that is correct, then the answer to all three of them is yes."
````

New:

````text
If that is correct, then the answer to all three of them is yes." *[SERIES-ALIGN-12 (queue C12-4), the correction of CHECK-DERIVE-T (5.3, 5.6; section 10, items 1 and 2): msg_611 gives that one time must be named. The author (25 November 2026, msg_611), answering the session's three questions, the third being "at once in whose time (the time that the frames with no force share, which is A's time carried inward)" (the session's words): "I think the two points above agree with both (a) my premise as stated above, and (b) conservation of mass energy. (3) follows naturally from (1) and (2). If that is correct, then the answer to all three of them is yes." The mathematics shows that (1) and (2) need one named time, and do not say which (DERIVE-T, DT-3 and DT-5): so his condition holds for "one moment exists" and not for "it is the time the frames with no force share". His later word names that time and stands as the hint (HINT T-NAME): the author (5 December 2026, msg_1397), answering whether a free observer reads the amount against the free observers' shared time (the session's question): "1. Yes, because it seems like this is what I previously said." and "2. Do you see a path to it workig in the general form with the rulers allowed to change and items 1 and 3 settled?" The phrase "the free observers' shared time" names more than one time: the observers that fall freely from rest at infinite distance and those that rise freely and come to rest there both keep the clock of infinite distance, and their moments tilt opposite ways wherever the integral of f · dr from infinite distance is not zero. Which family, if any, carries the moment is what the onset observations decide (DERIVE-T, DT-10 (f)).]*
````

### 20. `TR\docs\cosmo-closure\derive\EDGE_CLOCK.md`, line 140, C12-4, section 7, M2

Old:

````text
(msg_611, msg_1397 answer for free observers: HINT; for observers on platforms: UNTRACED)
````

New:

````text
(msg_611, msg_1397 answer for free observers: HINT; for observers on platforms: UNTRACED) *[SERIES-ALIGN-12 (queue C12-4), from CHECK-DERIVE-T: msg_611 gives that one time must be named; msg_1397 is the hint that names the free observers' shared time; that phrase names more than one time (the observers that fall freely from rest at infinite distance, and those that rise freely and come to rest there); the onset observations decide which, if any (the note beside msg_611's quotation in section 1).]*
````

### 21. `TR\docs\cosmo-closure\derive\EDGE_CLOCK.md`, line 185, C12-4, section 9, P13

Old:

````text
HINT for free observers (msg_611, msg_1397);
````

New:

````text
HINT for free observers (msg_611, msg_1397) *[SERIES-ALIGN-12 (queue C12-4), from CHECK-DERIVE-T: msg_611 gives that one time must be named; msg_1397 is the hint that names the free observers' shared time; that phrase names more than one time (the observers that fall freely from rest at infinite distance, and those that rise freely and come to rest there); the onset observations decide which, if any (the note beside msg_611's quotation in section 1).]*;
````

### 22. `TR\docs\cosmo-closure\derive\PART_B_CLOSURE.md`, line 1, the state sentence (appended to the state line)

Old: none.

New:

````text
**Changed Sun 6 Dec 2026, 03:09 PST (by `date`)** by SERIES-ALIGN-12 (`reviews\SERIES-ALIGN-12.md`): C12-4 (CHECK-DERIVE-T's correction on msg_611 placed beside each statement here that cites msg_611 as naming the time, in full at the first place and in short at the others; nothing else changed). The state before this pass is `PART_B_CLOSURE.md.before_align12` beside this file. Nothing derived; no build.
````

### 23. `TR\docs\cosmo-closure\derive\PART_B_CLOSURE.md`, line 43, C12-4, 1a: the free observers' shared time (full note)

Old:

````text
(msg_611: "the time that the frames with no force share, which is A's time carried inward"; msg_1397, item 1: "Yes").
````

New:

````text
(msg_611: "the time that the frames with no force share, which is A's time carried inward"; msg_1397, item 1: "Yes"). *[SERIES-ALIGN-12 (queue C12-4), the correction of CHECK-DERIVE-T (5.3, 5.6; section 10, items 1 and 2): msg_611 gives that one time must be named. The author (25 November 2026, msg_611), answering the session's three questions, the third being "at once in whose time (the time that the frames with no force share, which is A's time carried inward)" (the session's words): "I think the two points above agree with both (a) my premise as stated above, and (b) conservation of mass energy. (3) follows naturally from (1) and (2). If that is correct, then the answer to all three of them is yes." The mathematics shows that (1) and (2) need one named time, and do not say which (DERIVE-T, DT-3 and DT-5): so his condition holds for "one moment exists" and not for "it is the time the frames with no force share". His later word names that time and stands as the hint (HINT T-NAME): the author (5 December 2026, msg_1397), answering whether a free observer reads the amount against the free observers' shared time (the session's question): "1. Yes, because it seems like this is what I previously said." and "2. Do you see a path to it workig in the general form with the rulers allowed to change and items 1 and 3 settled?" The phrase "the free observers' shared time" names more than one time: the observers that fall freely from rest at infinite distance and those that rise freely and come to rest there both keep the clock of infinite distance, and their moments tilt opposite ways wherever the integral of f · dr from infinite distance is not zero. Which family, if any, carries the moment is what the onset observations decide (DERIVE-T, DT-10 (f)).]*
````

### 24. `TR\docs\cosmo-closure\derive\PART_B_CLOSURE.md`, line 80, C12-4, section 2: msg_1397

Old:

````text
This answers: a free observer reads the amount against the free observers' shared time, the "at once" time of msg_611.
````

New:

````text
This answers: a free observer reads the amount against the free observers' shared time, the "at once" time of msg_611. *[SERIES-ALIGN-12 (queue C12-4), from CHECK-DERIVE-T: msg_611 gives that one time must be named; msg_1397 is the hint that names the free observers' shared time; that phrase names more than one time (the observers that fall freely from rest at infinite distance, and those that rise freely and come to rest there); the onset observations decide which, if any (the note in 1a, beside "The free observers' shared time").]*
````

### 25. `TR\docs\cosmo-closure\derive\PART_B_CLOSURE.md`, line 97, C12-4, 3.1 (ii)

Old:

````text
(the time of msg_611, which msg_1397 makes the reading time of a free observer)
````

New:

````text
(the time of msg_611, which msg_1397 makes the reading time of a free observer) *[SERIES-ALIGN-12 (queue C12-4), from CHECK-DERIVE-T: msg_611 gives that one time must be named; msg_1397 is the hint that names the free observers' shared time; that phrase names more than one time (the observers that fall freely from rest at infinite distance, and those that rise freely and come to rest there); the onset observations decide which, if any (the note in 1a, beside "The free observers' shared time").]*
````

### 26. `TR\docs\cosmo-closure\derive\PART_B_CLOSURE.md`, line 231, C12-4, the verdict's (ii)

Old:

````text
In the free observers' shared time (msg_1397, msg_611), the edge
````

New:

````text
In the free observers' shared time (msg_1397, msg_611) *[SERIES-ALIGN-12 (queue C12-4), from CHECK-DERIVE-T: msg_611 gives that one time must be named; msg_1397 is the hint that names the free observers' shared time; that phrase names more than one time (the observers that fall freely from rest at infinite distance, and those that rise freely and come to rest there); the onset observations decide which, if any (the note in 1a, beside "The free observers' shared time").]*, the edge
````

### 27. `TR\docs\cosmo-registered-edge\SPEC.md`, line 3, the state sentence (appended to the state line)

Old: none.

New:

````text
**Changed Sun 6 Dec 2026, 03:09 PST (by `date`)** by SERIES-ALIGN-12 (`reviews\SERIES-ALIGN-12.md`): C12-4 (CHECK-DERIVE-T's correction on msg_611 placed beside each statement here that cites msg_611 as naming the time, in full at the first place and in short at the others; nothing else changed). The state before this pass is `SPEC.before_align12.md` beside this file. Nothing derived; no build.
````

### 28. `TR\docs\cosmo-registered-edge\SPEC.md`, line 58, C12-4, R3.5's hypotheses: the moment (full note)

Old:

````text
(the slices of the shared time; msg_611 and msg_1397, HINT)
````

New:

````text
(the slices of the shared time; msg_611 and msg_1397, HINT) *[SERIES-ALIGN-12 (queue C12-4), the correction of CHECK-DERIVE-T (5.3, 5.6; section 10, items 1 and 2): msg_611 gives that one time must be named. The author (25 November 2026, msg_611), answering the session's three questions, the third being "at once in whose time (the time that the frames with no force share, which is A's time carried inward)" (the session's words): "I think the two points above agree with both (a) my premise as stated above, and (b) conservation of mass energy. (3) follows naturally from (1) and (2). If that is correct, then the answer to all three of them is yes." The mathematics shows that (1) and (2) need one named time, and do not say which (DERIVE-T, DT-3 and DT-5): so his condition holds for "one moment exists" and not for "it is the time the frames with no force share". His later word names that time and stands as the hint (HINT T-NAME): the author (5 December 2026, msg_1397), answering whether a free observer reads the amount against the free observers' shared time (the session's question): "1. Yes, because it seems like this is what I previously said." and "2. Do you see a path to it workig in the general form with the rulers allowed to change and items 1 and 3 settled?" The phrase "the free observers' shared time" names more than one time: the observers that fall freely from rest at infinite distance and those that rise freely and come to rest there both keep the clock of infinite distance, and their moments tilt opposite ways wherever the integral of f · dr from infinite distance is not zero. Which family, if any, carries the moment is what the onset observations decide (DERIVE-T, DT-10 (f)).]*
````

### 29. `TR\docs\cosmo-registered-edge\SPEC.md`, line 79, C12-4, premise table, P8

Old:

````text
HINT for the slices (msg_611, msg_1397),
````

New:

````text
HINT for the slices (msg_611, msg_1397) *[SERIES-ALIGN-12 (queue C12-4), from CHECK-DERIVE-T: msg_611 gives that one time must be named; msg_1397 is the hint that names the free observers' shared time; that phrase names more than one time (the observers that fall freely from rest at infinite distance, and those that rise freely and come to rest there); the onset observations decide which, if any (the note at R3.5's hypotheses).]*,
````

### 30. `TR\docs\force-carrying-excitation\SPEC.md`, line 3, the state sentence (appended to the state line)

Old: none.

New:

````text
**Changed Sun 6 Dec 2026, 03:09 PST (by `date`)** by SERIES-ALIGN-12 (`reviews\SERIES-ALIGN-12.md`): C12-4 (CHECK-DERIVE-T's correction on msg_611 placed beside each statement here that cites msg_611 as naming the time, in full at the first place and in short at the others; nothing else changed). The state before this pass is `SPEC.before_align12.md` beside this file. Nothing derived; no build.
````

### 31. `TR\docs\force-carrying-excitation\SPEC.md`, line 32, C12-4, the class of every statement: the named time (full note)

Old:

````text
the named time, the time the observers with no force between them share (HINT, msg_611).
````

New:

````text
the named time, the time the observers with no force between them share (HINT, msg_611). *[SERIES-ALIGN-12 (queue C12-4), the correction of CHECK-DERIVE-T (5.3, 5.6; section 10, items 1 and 2): msg_611 gives that one time must be named. The author (25 November 2026, msg_611), answering the session's three questions, the third being "at once in whose time (the time that the frames with no force share, which is A's time carried inward)" (the session's words): "I think the two points above agree with both (a) my premise as stated above, and (b) conservation of mass energy. (3) follows naturally from (1) and (2). If that is correct, then the answer to all three of them is yes." The mathematics shows that (1) and (2) need one named time, and do not say which (DERIVE-T, DT-3 and DT-5): so his condition holds for "one moment exists" and not for "it is the time the frames with no force share". His later word names that time and stands as the hint (HINT T-NAME): the author (5 December 2026, msg_1397), answering whether a free observer reads the amount against the free observers' shared time (the session's question): "1. Yes, because it seems like this is what I previously said." and "2. Do you see a path to it workig in the general form with the rulers allowed to change and items 1 and 3 settled?" The phrase "the free observers' shared time" names more than one time: the observers that fall freely from rest at infinite distance and those that rise freely and come to rest there both keep the clock of infinite distance, and their moments tilt opposite ways wherever the integral of f · dr from infinite distance is not zero. Which family, if any, carries the moment is what the onset observations decide (DERIVE-T, DT-10 (f)).]*
````

### 32. `TR\docs\overlap-edge\derive\OVERLAP_EDGE.md`, line 1, the state sentence (appended to the state line)

Old: none.

New:

````text
**Changed Sun 6 Dec 2026, 03:09 PST (by `date`)** by SERIES-ALIGN-12 (`reviews\SERIES-ALIGN-12.md`): C12-4 (CHECK-DERIVE-T's correction on msg_611 placed beside each statement here that cites msg_611 as naming the time, in full at the first place and in short at the others; nothing else changed). The state before this pass is `OVERLAP_EDGE.md.before_align12` beside this file. Nothing derived; no build.
````

### 33. `TR\docs\overlap-edge\derive\OVERLAP_EDGE.md`, line 44, C12-4, section 1: msg_611 and msg_1397 (full note)

Old:

````text
With msg_1397 (5 December 2026): "1. Yes, because it seems like this is what I previously said."
````

New:

````text
With msg_1397 (5 December 2026): "1. Yes, because it seems like this is what I previously said." *[SERIES-ALIGN-12 (queue C12-4), the correction of CHECK-DERIVE-T (5.3, 5.6; section 10, items 1 and 2): msg_611 gives that one time must be named. The author (25 November 2026, msg_611), answering the session's three questions, the third being "at once in whose time (the time that the frames with no force share, which is A's time carried inward)" (the session's words): "I think the two points above agree with both (a) my premise as stated above, and (b) conservation of mass energy. (3) follows naturally from (1) and (2). If that is correct, then the answer to all three of them is yes." The mathematics shows that (1) and (2) need one named time, and do not say which (DERIVE-T, DT-3 and DT-5): so his condition holds for "one moment exists" and not for "it is the time the frames with no force share". His later word names that time and stands as the hint (HINT T-NAME): the author (5 December 2026, msg_1397), answering whether a free observer reads the amount against the free observers' shared time (the session's question): "1. Yes, because it seems like this is what I previously said." and "2. Do you see a path to it workig in the general form with the rulers allowed to change and items 1 and 3 settled?" The phrase "the free observers' shared time" names more than one time: the observers that fall freely from rest at infinite distance and those that rise freely and come to rest there both keep the clock of infinite distance, and their moments tilt opposite ways wherever the integral of f · dr from infinite distance is not zero. Which family, if any, carries the moment is what the onset observations decide (DERIVE-T, DT-10 (f)).]*
````

### 34. `TR\docs\overlap-edge\derive\OVERLAP_EDGE.md`, line 55, C12-4, section 2: the moments

Old:

````text
("at once", msg_611 with msg_1397, HINT; the moment itself is STUB-AT-ONCE-1)
````

New:

````text
("at once", msg_611 with msg_1397, HINT; the moment itself is STUB-AT-ONCE-1) *[SERIES-ALIGN-12 (queue C12-4), from CHECK-DERIVE-T: msg_611 gives that one time must be named; msg_1397 is the hint that names the free observers' shared time; that phrase names more than one time (the observers that fall freely from rest at infinite distance, and those that rise freely and come to rest there); the onset observations decide which, if any (the note beside msg_611's quotation in section 1).]*
````

### 35. `TR\docs\overlap-edge\derive\OVERLAP_EDGE.md`, line 90, C12-4, section 3: GAP-1

Old:

````text
(msg_611 and msg_1397 say in whose time "at once" is: HINT; the moment itself is STUB-AT-ONCE-1).
````

New:

````text
(msg_611 and msg_1397 say in whose time "at once" is: HINT; the moment itself is STUB-AT-ONCE-1). *[SERIES-ALIGN-12 (queue C12-4), from CHECK-DERIVE-T: msg_611 gives that one time must be named; msg_1397 is the hint that names the free observers' shared time; that phrase names more than one time (the observers that fall freely from rest at infinite distance, and those that rise freely and come to rest there); the onset observations decide which, if any (the note beside msg_611's quotation in section 1).]*
````

### 36. `TR\docs\overlap-edge\derive\OVERLAP_EDGE.md`, line 165, C12-4, section 7: M1

Old:

````text
(msg_611 and msg_1397 say "at once" is in it: HINT; that it is each observer's depth: UNTRACED)
````

New:

````text
(msg_611 and msg_1397 say "at once" is in it: HINT; that it is each observer's depth: UNTRACED) *[SERIES-ALIGN-12 (queue C12-4), from CHECK-DERIVE-T: msg_611 gives that one time must be named; msg_1397 is the hint that names the free observers' shared time; that phrase names more than one time (the observers that fall freely from rest at infinite distance, and those that rise freely and come to rest there); the onset observations decide which, if any (the note beside msg_611's quotation in section 1).]*
````

### 37. `TR\docs\overlap-edge\derive\OVERLAP_EDGE.md`, line 205, C12-4, section 11: P4

Old:

````text
| HINT (msg_611, msg_1397); STUB-AT-ONCE-1 |
````

New:

````text
| HINT (msg_611, msg_1397) *[SERIES-ALIGN-12 (queue C12-4), from CHECK-DERIVE-T: msg_611 gives that one time must be named; msg_1397 is the hint that names the free observers' shared time; that phrase names more than one time (the observers that fall freely from rest at infinite distance, and those that rise freely and come to rest there); the onset observations decide which, if any (the note beside msg_611's quotation in section 1).]*; STUB-AT-ONCE-1 |
````

### 38. `GR\specs\DERIVE-ATONCE_MESSAGE.md`, line 25, C12-4, the time "as confirmed" (full note)

Old:

````text
The time in which "at once" is meant, as confirmed: the time that the observers with no force between them share (A's time carried inward).
````

New:

````text
The time in which "at once" is meant, as confirmed: the time that the observers with no force between them share (A's time carried inward). *[SERIES-ALIGN-12 (queue C12-4), the correction of CHECK-DERIVE-T (5.3, 5.6; section 10, items 1 and 2): msg_611 gives that one time must be named. The author (25 November 2026, msg_611), answering the session's three questions, the third being "at once in whose time (the time that the frames with no force share, which is A's time carried inward)" (the session's words): "I think the two points above agree with both (a) my premise as stated above, and (b) conservation of mass energy. (3) follows naturally from (1) and (2). If that is correct, then the answer to all three of them is yes." The mathematics shows that (1) and (2) need one named time, and do not say which (DERIVE-T, DT-3 and DT-5): so his condition holds for "one moment exists" and not for "it is the time the frames with no force share". His later word names that time and stands as the hint (HINT T-NAME): the author (5 December 2026, msg_1397), answering whether a free observer reads the amount against the free observers' shared time (the session's question): "1. Yes, because it seems like this is what I previously said." and "2. Do you see a path to it workig in the general form with the rulers allowed to change and items 1 and 3 settled?" The phrase "the free observers' shared time" names more than one time: the observers that fall freely from rest at infinite distance and those that rise freely and come to rest there both keep the clock of infinite distance, and their moments tilt opposite ways wherever the integral of f · dr from infinite distance is not zero. Which family, if any, carries the moment is what the onset observations decide (DERIVE-T, DT-10 (f)).]*
````

### 39. `GR\specs\DERIVE-ATONCE2_MESSAGE.md`, line 17, C12-4, item 1, the time (full note)

Old:

````text
With the hypothesis that it is the time the observers in free motion share (the author's yes of 25 November, msg_611: a HINT): what follows.
````

New:

````text
With the hypothesis that it is the time the observers in free motion share (the author's yes of 25 November, msg_611: a HINT): what follows. *[SERIES-ALIGN-12 (queue C12-4), the correction of CHECK-DERIVE-T (5.3, 5.6; section 10, items 1 and 2): msg_611 gives that one time must be named. The author (25 November 2026, msg_611), answering the session's three questions, the third being "at once in whose time (the time that the frames with no force share, which is A's time carried inward)" (the session's words): "I think the two points above agree with both (a) my premise as stated above, and (b) conservation of mass energy. (3) follows naturally from (1) and (2). If that is correct, then the answer to all three of them is yes." The mathematics shows that (1) and (2) need one named time, and do not say which (DERIVE-T, DT-3 and DT-5): so his condition holds for "one moment exists" and not for "it is the time the frames with no force share". His later word names that time and stands as the hint (HINT T-NAME): the author (5 December 2026, msg_1397), answering whether a free observer reads the amount against the free observers' shared time (the session's question): "1. Yes, because it seems like this is what I previously said." and "2. Do you see a path to it workig in the general form with the rulers allowed to change and items 1 and 3 settled?" The phrase "the free observers' shared time" names more than one time: the observers that fall freely from rest at infinite distance and those that rise freely and come to rest there both keep the clock of infinite distance, and their moments tilt opposite ways wherever the integral of f · dr from infinite distance is not zero. Which family, if any, carries the moment is what the onset observations decide (DERIVE-T, DT-10 (f)).]*
````

### 40. `GR\specs\DOC-3_SPEC.md`, line 233, C12-4, A.4.3, 3.3 (mathematics): the time (full note)

Old:

````text
Time: "at every moment" means every moment of the time that the observers with no force between them share (msg_611, a conditional yes: HINT; its construction: the stub of Document 5).
````

New:

````text
Time: "at every moment" means every moment of the time that the observers with no force between them share (msg_611, a conditional yes: HINT; its construction: the stub of Document 5). *[SERIES-ALIGN-12 (queue C12-4), the correction of CHECK-DERIVE-T (5.3, 5.6; section 10, items 1 and 2): msg_611 gives that one time must be named. The author (25 November 2026, msg_611), answering the session's three questions, the third being "at once in whose time (the time that the frames with no force share, which is A's time carried inward)" (the session's words): "I think the two points above agree with both (a) my premise as stated above, and (b) conservation of mass energy. (3) follows naturally from (1) and (2). If that is correct, then the answer to all three of them is yes." The mathematics shows that (1) and (2) need one named time, and do not say which (DERIVE-T, DT-3 and DT-5): so his condition holds for "one moment exists" and not for "it is the time the frames with no force share". His later word names that time and stands as the hint (HINT T-NAME): the author (5 December 2026, msg_1397), answering whether a free observer reads the amount against the free observers' shared time (the session's question): "1. Yes, because it seems like this is what I previously said." and "2. Do you see a path to it workig in the general form with the rulers allowed to change and items 1 and 3 settled?" The phrase "the free observers' shared time" names more than one time: the observers that fall freely from rest at infinite distance and those that rise freely and come to rest there both keep the clock of infinite distance, and their moments tilt opposite ways wherever the integral of f · dr from infinite distance is not zero. Which family, if any, carries the moment is what the onset observations decide (DERIVE-T, DT-10 (f)).]*
````

### 41. `GR\specs\DOC-3_SPEC.md`, line 259, C12-4, A.4.3's table, the time

Old:

````text
| HINT (msg_611, conditional) |
````

New:

````text
| HINT (msg_611, conditional) *[SERIES-ALIGN-12 (queue C12-4), from CHECK-DERIVE-T: msg_611 gives that one time must be named; msg_1397 is the hint that names the free observers' shared time; that phrase names more than one time (the observers that fall freely from rest at infinite distance, and those that rise freely and come to rest there); the onset observations decide which, if any (the note at A.4.3, 3.3 (mathematics), beside "Time").]* |
````

### 42. `GR\specs\DOC-3_SPEC.md`, line 372, C12-4, A.7, L8

Old:

````text
| HINT (msg_611, conditional); construction UNTRACED |
````

New:

````text
| HINT (msg_611, conditional) *[SERIES-ALIGN-12 (queue C12-4), from CHECK-DERIVE-T: msg_611 gives that one time must be named; msg_1397 is the hint that names the free observers' shared time; that phrase names more than one time (the observers that fall freely from rest at infinite distance, and those that rise freely and come to rest there); the onset observations decide which, if any (the note at A.4.3, 3.3 (mathematics), beside "Time").]*; construction UNTRACED |
````

### 43. `GR\specs\DOC-6_SPEC.md`, line 65, C12-4, STUB-D5-1 (full note)

Old:

````text
(msg_611: the time the observers with no force on them share)
````

New:

````text
(msg_611: the time the observers with no force on them share) *[SERIES-ALIGN-12 (queue C12-4), the correction of CHECK-DERIVE-T (5.3, 5.6; section 10, items 1 and 2): msg_611 gives that one time must be named. The author (25 November 2026, msg_611), answering the session's three questions, the third being "at once in whose time (the time that the frames with no force share, which is A's time carried inward)" (the session's words): "I think the two points above agree with both (a) my premise as stated above, and (b) conservation of mass energy. (3) follows naturally from (1) and (2). If that is correct, then the answer to all three of them is yes." The mathematics shows that (1) and (2) need one named time, and do not say which (DERIVE-T, DT-3 and DT-5): so his condition holds for "one moment exists" and not for "it is the time the frames with no force share". His later word names that time and stands as the hint (HINT T-NAME): the author (5 December 2026, msg_1397), answering whether a free observer reads the amount against the free observers' shared time (the session's question): "1. Yes, because it seems like this is what I previously said." and "2. Do you see a path to it workig in the general form with the rulers allowed to change and items 1 and 3 settled?" The phrase "the free observers' shared time" names more than one time: the observers that fall freely from rest at infinite distance and those that rise freely and come to rest there both keep the clock of infinite distance, and their moments tilt opposite ways wherever the integral of f · dr from infinite distance is not zero. Which family, if any, carries the moment is what the onset observations decide (DERIVE-T, DT-10 (f)).]*
````

### 44. `GR\specs\DOC-6_SPEC_v2.md`, line 92, C12-4, STUB-D5-1 (full note)

Old:

````text
(msg_611: the time the observers with no force on them share)
````

New:

````text
(msg_611: the time the observers with no force on them share) *[SERIES-ALIGN-12 (queue C12-4), the correction of CHECK-DERIVE-T (5.3, 5.6; section 10, items 1 and 2): msg_611 gives that one time must be named. The author (25 November 2026, msg_611), answering the session's three questions, the third being "at once in whose time (the time that the frames with no force share, which is A's time carried inward)" (the session's words): "I think the two points above agree with both (a) my premise as stated above, and (b) conservation of mass energy. (3) follows naturally from (1) and (2). If that is correct, then the answer to all three of them is yes." The mathematics shows that (1) and (2) need one named time, and do not say which (DERIVE-T, DT-3 and DT-5): so his condition holds for "one moment exists" and not for "it is the time the frames with no force share". His later word names that time and stands as the hint (HINT T-NAME): the author (5 December 2026, msg_1397), answering whether a free observer reads the amount against the free observers' shared time (the session's question): "1. Yes, because it seems like this is what I previously said." and "2. Do you see a path to it workig in the general form with the rulers allowed to change and items 1 and 3 settled?" The phrase "the free observers' shared time" names more than one time: the observers that fall freely from rest at infinite distance and those that rise freely and come to rest there both keep the clock of infinite distance, and their moments tilt opposite ways wherever the integral of f · dr from infinite distance is not zero. Which family, if any, carries the moment is what the onset observations decide (DERIVE-T, DT-10 (f)).]*
````

### 45. `GR\HANDOFF.md`, line 1400 (line 1399 when written), C12-2, C12-3: the next-release line (one line, appended under the heading "### Next-release list (SERIES-ALIGN-11)", directly below that heading's SERIES-ALIGN-11 line)

Old: none.

New:

````text
03:09 PST (6 Dec, by date), SERIES-ALIGN-12, queues C12-2 and C12-3 (nothing published changes here; each entry needs the author's yes; these two entries take the place of the texts of the SERIES-ALIGN-11 line above: Document 6's text is now the independent check's, and Document 11's entry is INDEPENDENTLY CHECKED; FOR_CHRIS Part 12.4 items 1 and 2 carry the same texts): (1) Document 6, 3.1 (ii), INDEPENDENTLY CHECKED (CHECK-PUBLISHED-F1-F2 4.6; DERIVE-UNITS-A2 K-6 and R1), word for word: beside "The holding force per unit rest amount is the same for every body at a place: the conclusion of (i) holds for every rest amount of the probe and does not depend on it.": "For every body, axioms A3.1 and A3.2 give C²∇ₓ(f·μ_k) = f·μ_k·w_k, with μ_k its rest amount read in the own units of the observers on platforms; so w_k = w + C²∇ₓln(μ_k/μ), with w the reading of (i) and μ the rest amount of the make that fixes the own units. At a place, bodies need the same holding force per unit rest amount along a direction exactly when the ratios of their rest amounts do not change along it there, and a body needs the holding force of (i), whatever the value of its rest amount, exactly when its rest amount does not change there. On every open set of places, a body needs it at every place exactly when its rest amount is the same near each place of the set; on a connected open set, exactly when its rest amount is the same at every place of it: for the make that fixes the own units by definition, for every other make on ONE-RATE." Beside "The observations of bodies of different make held or let go at a place are a test that axiom A3.2 passes or fails.": "At a place, held bodies of different make test ONE-RATE's gradient, not A3.2: A3.1 with A3.2 hold for every ratio of rest amounts, and every holding reading that another make shows at a place is met by such a ratio. Carried round a closed path at a moment, held bodies of every make test A3.1 with A3.2: the integral of each make's holding reading round the path is zero, each make's rest amount being a function of the place. With an independent reading of the ratio at the places compared, held bodies test A3.1 with A3.2 between places: Δln(μ_k/μ_k′) = ∫(w_k − w_k′)·dr/C². Bodies let go bear on ONE-RATE's gradient only through A3.4 with the inertia (A3-M, UNTRACED)." Carrier line beside "Carried by (i), for every μ ≠ 0; no proof of its own.": "(i) for every constant μ ≠ 0 (`balanceOn_iff_clockStepOn`); for a rest amount that changes with the place, A3.1 with A3.2 (DERIVE-UNITS-A2, step 6; Lean statements to be frozen from `varying_rest_amount_reading`, `pair_same_along_iff`, `same_holding_open_iff_locally_same_ratio`, `nonzero_loop_meets_no_balance`, `every_reading_met_at_a_place`, scratch, not yet in the library)." (2) Document 11 ("As Time Along a Body Has No Bound ...") and the 3.7 line of the two index pages (`Textbook-Solution-Does-Not-Conserve-Energy\index.html`, `GR-conservation-law-definition\index.html`), INDEPENDENTLY CHECKED (CHECK-PUBLISHED-F1-F2: F2 AGREE, with additions: SA-4's source names one make and lists GR3 under "Not included"; eleven further lines of Document 11 carry P5, twenty-one printed places in all; the printed "Without it" cell says less than the mathematics; at places of platforms a reading that compares different makes is now computed; DERIVE-UNITS-A2 K-8 and R1b), word for word from the check's 5.7: (1) **[own]** (line 632): "[own] read on the object's own instruments, of the make that fixes its own units (SA-4): for that make the same number at every place by definition; for a clock, ruler or quantum of another make, the same number at every place of the path on ONE-RATE for that pair, and otherwise changed along the path by exp(∫(w_k − w_inst)·dr/C²) between the places of platforms it passes (DERIVE-UNITS-A2, step 6, with (L)'s clause A-2 at each event)." Line 1265 the same in short. (2) **P5** (line 1432), two rows: "P5 | Own units: a clock, ruler or quantum of the make that fixes the object's own units reads the same own value at every place | DEFINITION (SA-4) | | 3.3 (ii), (iii); 3.7" and "P5′ | ONE-RATE: a clock, ruler or quantum of any other make that the object carries, read on its own instruments, reads the same value at every place of its path | PREMISE: A3 with the standing-wave axiom neither gives nor excludes it (DERIVE-UNITS-A2, step 7); between places of platforms it holds exactly where ∫(w_k − w_inst)·dr = 0 between them | | 3.3 (iii); 3.7 (i), (iv) (a), for readings that compare different makes". (3) **3.7's hypothesis table** (line 895), two rows: "Own units, the make that fixes B's own units | DEFINITION (SA-4) | (i), (a) for readings in that make | —" and "ONE-RATE for every other make B carries | PREMISE (A3 with the standing-wave axiom neither gives nor excludes it) | (i), (a) for readings that compare different makes | such a reading changes along B's path by exp(∫(w_k − w_inst)·dr/C²) between places of platforms, with no jump there for an arrangement every part of which is still; whether it is the same on one side of a given surface and different on the other is not decided by A3 with the axiom; at Z not computed". (4) **3.3 (iii)** (line 719): "B's own account. B's own clock and rulers, of the make that fixes B's own units, read their own values by definition; a quantum or an instrument of another make that B carries reads its make value on B's own instruments on ONE-RATE for that pair along B's path, and otherwise a value that changes along the path by exp(∫(w_k − w_inst)·dr/C²) between the places of platforms B passes." Carrier (line 721): "... own units DEFINITION (SA-4) for the make that fixes B's own units; ONE-RATE, a PREMISE, for readings that compare different makes." (5) **3.7 (i)** (line 869), first sentence: "At the place of Z, B's own clock and rulers read their own values, as at every place (a definition); a quantum or an instrument of another make that B carries does so on ONE-RATE for that pair along B's path." Second sentence: "Nothing in B's readings in the make that fixes its own units marks Z, A's own surface, or any observer's own surface. A reading that compares different makes B carries marks none of them on ONE-RATE; without ONE-RATE, at places of platforms it has no jump at any surface (for an arrangement every part of which is still), and A3 with the standing-wave axiom neither gives nor excludes one that is the same on one side of a given surface there and different on the other; at Z it is not computed." Third sentence unchanged. Carrier (line 870): "DEFINITION own units (SA-4) for readings in one make; ONE-RATE (PREMISE) for readings that compare different makes; the carrier's own account (carrier_at_place PROVED)." (6) **3.7 line** of both index pages (line 421) and of Document 11 (line 328): "3.7 Own units: a clock, a ruler or a quantum of the make that fixes the object's own units reads the same own value at every place (a definition); one of another make does so on ONE-RATE, which A3 with the standing-wave axiom neither gives nor excludes; with 3.2, 3.3 and 3.6." (7) **The seven "marks" sentences** (lines 541, 620, 883, 1412, 1497, 1513, and 869 above): "no reading of an object's own instruments in the make that fixes its own units marks any surface it passes; with ONE-RATE, no reading that compares different makes it carries does either (3.7 (i) says what holds without it)". At line 1513 the item moves from "Shown with no hypothesis past Z" to: "shown for readings in one make; for readings that compare different makes, on ONE-RATE". (8) **Requires** (line 342): "SA-4 (own units, one make); ONE-RATE for readings that compare different makes (a premise; DERIVE-UNITS-A2)". **The chain** (line 1118): add "hypothesis one_rate — readings that compare different makes". (9) **Beside SA-4** on the axioms page (offered; the page is the author's): "Own units are fixed by one make. That a clock, ruler or quantum of another make reads the same value at every place is ONE-RATE, which this definition does not state."
````

### 46. `GR\FOR_CHRIS_WHEN_HE_RETURNS.md`, line 700, C12-3, 12.4 item 1

Old:

````text
1. **Document 6, 3.1 (ii)** (needs your yes). Printed: "The holding force per unit rest amount is the same for every body at a place". Its carrier, `probeEntry`, takes one rest amount for every place. The exact statement: at a place, for every body whose rest amount, read in the own units, does not change there; on a connected open set, exactly for the bodies whose rest amount is the same at every place of it; held bodies of different make test ONE-RATE's gradient, not A3.2. The new text contains the printed sentence as its case. **Its independent check (CHECK-PUBLISHED-F1-F2) is running.**
````

New:

````text
1. **Document 6, 3.1 (ii)** (needs your yes). *Independently checked* (CHECK-PUBLISHED-F1-F2, 02:31): both printed sentences say more than their carrier, `probeEntry`, which takes one rest amount for every place. Printed: "The holding force per unit rest amount is the same for every body at a place: the conclusion of (i) holds for every rest amount of the probe and does not depend on it. The observations of bodies of different make held or let go at a place are a test that axiom A3.2 passes or fails." The texts to set beside them, word for word from the check (its 4.6):
   - Beside the first sentence: "For every body, axioms A3.1 and A3.2 give C²∇ₓ(f·μ_k) = f·μ_k·w_k, with μ_k its rest amount read in the own units of the observers on platforms; so w_k = w + C²∇ₓln(μ_k/μ), with w the reading of (i) and μ the rest amount of the make that fixes the own units. At a place, bodies need the same holding force per unit rest amount along a direction exactly when the ratios of their rest amounts do not change along it there, and a body needs the holding force of (i), whatever the value of its rest amount, exactly when its rest amount does not change there. On every open set of places, a body needs it at every place exactly when its rest amount is the same near each place of the set; on a connected open set, exactly when its rest amount is the same at every place of it: for the make that fixes the own units by definition, for every other make on ONE-RATE."
   - Beside the second sentence: "At a place, held bodies of different make test ONE-RATE's gradient, not A3.2: A3.1 with A3.2 hold for every ratio of rest amounts, and every holding reading that another make shows at a place is met by such a ratio. Carried round a closed path at a moment, held bodies of every make test A3.1 with A3.2: the integral of each make's holding reading round the path is zero, each make's rest amount being a function of the place. With an independent reading of the ratio at the places compared, held bodies test A3.1 with A3.2 between places: Δln(μ_k/μ_k′) = ∫(w_k − w_k′)·dr/C². Bodies let go bear on ONE-RATE's gradient only through A3.4 with the inertia (A3-M, UNTRACED)."
   - Beside its carrier line, "Carried by (i), for every μ ≠ 0; no proof of its own.": "(i) for every constant μ ≠ 0 (`balanceOn_iff_clockStepOn`); for a rest amount that changes with the place, A3.1 with A3.2 (DERIVE-UNITS-A2, step 6; Lean statements to be frozen from `varying_rest_amount_reading`, `pair_same_along_iff`, `same_holding_open_iff_locally_same_ratio`, `nonzero_loop_meets_no_balance`, `every_reading_met_at_a_place`, scratch, not yet in the library)."
   - *Said in so many words:* these narrow the printed sentences to what their carrier and the mathematics give. The printed sentence is their case of a rest amount that is the same at every place, so nothing proved is lost. They are wider than the first check's text in three places (bodies compared with each other along a direction; every open set of places, not only connected ones; held bodies carried round a closed path test A3.1 with A3.2) and narrower in one, where that text said more than the mathematics ("not A3.2" holds at a place only). *Brought up to date by SERIES-ALIGN-12 at 03:09; the first check's text that stood here is replaced.*
````

### 47. `GR\FOR_CHRIS_WHEN_HE_RETURNS.md`, line 705, C12-3, 12.4 item 2

Old:

````text
2. **Document 11's P5, [own], 3.3 (iii) and 3.7 (i), and the 3.7 line of the two index pages** (needs your yes). "Own units: a clock, ruler or quantum of a given make reads the same own value at every place" is labelled DEFINITION (SA-4). It is a definition for the make that fixes B's own units; for every other make B carries, it is the premise ONE-RATE, which the conservation laws do not give, and SA-4 as published does not state it. **The checker's finding; its independent check (CHECK-PUBLISHED-F1-F2) is running.**
````

New:

````text
2. **Document 11: own units (P5) and the lines that rest on it, with the 3.7 line of the two index pages** (needs your yes). *Independently checked* (CHECK-PUBLISHED-F1-F2: the finding agrees, with additions). Printed, P5: "Own units: a clock, ruler or quantum of a given make reads the same own value at every place", labelled DEFINITION (SA-4). It is a definition for the make that fixes the object's own units. For every other make the object carries, it is the premise ONE-RATE, which the conservation laws with the standing-wave axiom neither give nor exclude. SA-4 as published does not state it, and SA-4's own source names one make and lists GR3, "every clock at one place runs at one rate, whatever it is made of", under "Not included". Twenty-one printed places carry it: nineteen lines of Document 11 and the 3.7 line of each index page. The texts to set beside them, word for word from the check (its 5.7):
   - **[own]** (line 632): "[own] read on the object's own instruments, of the make that fixes its own units (SA-4): for that make the same number at every place by definition; for a clock, ruler or quantum of another make, the same number at every place of the path on ONE-RATE for that pair, and otherwise changed along the path by exp(∫(w_k − w_inst)·dr/C²) between the places of platforms it passes (DERIVE-UNITS-A2, step 6, with (L)'s clause A-2 at each event)." Line 1265 the same in short.
   - **P5** (line 1432), two rows: "P5 | Own units: a clock, ruler or quantum of the make that fixes the object's own units reads the same own value at every place | DEFINITION (SA-4) | | 3.3 (ii), (iii); 3.7" and "P5′ | ONE-RATE: a clock, ruler or quantum of any other make that the object carries, read on its own instruments, reads the same value at every place of its path | PREMISE: A3 with the standing-wave axiom neither gives nor excludes it (DERIVE-UNITS-A2, step 7); between places of platforms it holds exactly where ∫(w_k − w_inst)·dr = 0 between them | | 3.3 (iii); 3.7 (i), (iv) (a), for readings that compare different makes".
   - **3.7's hypothesis table** (line 895), two rows: "Own units, the make that fixes B's own units | DEFINITION (SA-4) | (i), (a) for readings in that make | —" and "ONE-RATE for every other make B carries | PREMISE (A3 with the standing-wave axiom neither gives nor excludes it) | (i), (a) for readings that compare different makes | such a reading changes along B's path by exp(∫(w_k − w_inst)·dr/C²) between places of platforms, with no jump there for an arrangement every part of which is still; whether it is the same on one side of a given surface and different on the other is not decided by A3 with the axiom; at Z not computed".
   - **3.3 (iii)** (line 719): "B's own account. B's own clock and rulers, of the make that fixes B's own units, read their own values by definition; a quantum or an instrument of another make that B carries reads its make value on B's own instruments on ONE-RATE for that pair along B's path, and otherwise a value that changes along the path by exp(∫(w_k − w_inst)·dr/C²) between the places of platforms B passes." Carrier (line 721): "... own units DEFINITION (SA-4) for the make that fixes B's own units; ONE-RATE, a PREMISE, for readings that compare different makes."
   - **3.7 (i)** (line 869), first sentence: "At the place of Z, B's own clock and rulers read their own values, as at every place (a definition); a quantum or an instrument of another make that B carries does so on ONE-RATE for that pair along B's path." Second sentence: "Nothing in B's readings in the make that fixes its own units marks Z, A's own surface, or any observer's own surface. A reading that compares different makes B carries marks none of them on ONE-RATE; without ONE-RATE, at places of platforms it has no jump at any surface (for an arrangement every part of which is still), and A3 with the standing-wave axiom neither gives nor excludes one that is the same on one side of a given surface there and different on the other; at Z it is not computed." Third sentence unchanged. Carrier (line 870): "DEFINITION own units (SA-4) for readings in one make; ONE-RATE (PREMISE) for readings that compare different makes; the carrier's own account (carrier_at_place PROVED)."
   - **3.7 line** of both index pages (line 421) and of Document 11 (line 328): "3.7 Own units: a clock, a ruler or a quantum of the make that fixes the object's own units reads the same own value at every place (a definition); one of another make does so on ONE-RATE, which A3 with the standing-wave axiom neither gives nor excludes; with 3.2, 3.3 and 3.6."
   - **The seven "marks" sentences** (lines 541, 620, 883, 1412, 1497, 1513, and 869 above): "no reading of an object's own instruments in the make that fixes its own units marks any surface it passes; with ONE-RATE, no reading that compares different makes it carries does either (3.7 (i) says what holds without it)". At line 1513 the item moves from "Shown with no hypothesis past Z" to: "shown for readings in one make; for readings that compare different makes, on ONE-RATE".
   - **Requires** (line 342): "SA-4 (own units, one make); ONE-RATE for readings that compare different makes (a premise; DERIVE-UNITS-A2)". **The chain** (line 1118): add "hypothesis one_rate — readings that compare different makes".
   - **Beside SA-4** on the axioms page (offered; the page is the author's): "Own units are fixed by one make. That a clock, ruler or quantum of another make reads the same value at every place is ONE-RATE, which this definition does not state."
   - *One printed cell says less than the mathematics:* 3.7's "Without it: no own reading to compare between places". The check (its 5.6): Without ONE-RATE for a second make, readings in the make that fixes B's own units still compare between places (a definition), and a reading that compares different makes compares by exp(∫(w_k − w_inst)·dr/C²) between places of platforms, with no jump there.
   - *Computed newly by the check:* at places of platforms, a reading that compares different makes has no jump at any surface, with or without ONE-RATE, for an arrangement every part of which is still; whether such a reading is the same on one side of a surface and different on the other is neither given nor excluded by the conservation laws with the standing-wave axiom; at Z it is not computed.
   - *Said in so many words:* each line is narrowed to readings in one make, with readings that compare different makes stated on ONE-RATE; nothing shown for readings in one make is removed. *Brought up to date by SERIES-ALIGN-12 at 03:09; the earlier entry, written while the check was running, is replaced.*
````


## 2. Each item's state

| Item | State | Where |
|---|---|---|
| C12-1 (i) | **Applied**, CP-1's words | DERIVE-UNITS-A2 section 0 item 8 (line 32), K-6 (line 196, the exact texts), R1 (line 277); the derivation never carried "any holding reading is met by ρ" itself: it came in by the fix as K-6's exact text and as the universal "not A3.2" of item 8 and R1, each replaced |
| C12-1 (ii) | **Applied**, CP-3's words | K-8's text and K-8's fix note (line 197): the page prints With it "(i), (a)" and Without it "no own reading to compare between places" (line 895) |
| C12-1 (iii) | **Applied** | K-6: the 4.6 texts, each beside its printed sentence, with the carrier line; K-8: the 5.7 texts, word for word; R1 and R1b point to them |
| C12-1 (iv) | **Applied** | K-8: SA-4's source (CP-4), the eleven further lines with line 2044 (CP-4), the "Without it" cell (5.6), "does not exclude" (CP-4); n9 computed (CP-5); R1b and the law list's P5 row: independently checked |
| C12-1, rule 9 | **Listed** | section 0 above: the published check's widenings of the first check's proposals, and its one narrowing |
| C12-2 | **Applied** | `GR\HANDOFF.md` line 1400, under the heading at line 1398 (the SERIES-ALIGN-11 line is 1399); `GR\FOR_CHRIS_WHEN_HE_RETURNS.md` 12.4 items 1 and 2; both INDEPENDENTLY CHECKED, both with the check's 4.6 and 5.7 texts word for word |
| C12-3 | **Applied** | 12.4 items 1 (line 700) and 2 (line 705), merged with C12-2's (one entry for Document 6, one for Document 11 with the index pages and SA-4); the reading copy rebuilt at 03:09 |
| C12-4 | **Applied** | 22 places in 10 files (section 5); 33 lines in the zones left, each with its reason; every other place listed |


## 3. C12-1: what the published check's texts replace in DERIVE-UNITS-A2

- **K-6** carried the first check's text (CHECK-DERIVE-UNITS-A2 5.1). It now carries the published check's 4.6 texts, one beside each printed sentence of 3.1 (ii), with the carrier line, each word for word (the check script compares them with the check). The first check's text stands in CHECK-DERIVE-UNITS-A2 (a review, unchanged) and in the backup; it appears nowhere in the derivation now.
- **K-8** gave the 3.7 table's row as "whose column "Without it" reads "(a) no own reading to compare between places"", and its fix note said the local copy prints that. The published check read line 895 of the page's HTML: `<td>(i), (a)</td><td>no own reading to compare between places</td>`, so "(a)" belongs to "With it". Both places now carry CP-3's words. K-8 also carries the published check's additions and the 5.7 texts, and its state is the independent check's verdict (F2 AGREE).
- **Every "not A3.2" left in the derivation is at a place** (seven; the check script lists them by context): item 8, the K-6 discussion ("held at a place"), the 4.6 text ("At a place"), the K-6 note and R1's sentence (quoting the narrowing), R1 ("at a place"), and the watering-down paragraph.
- **The P5 row of the law list** (line 72) said "the checker's finding, not yet independently checked"; it now names the independent check. No other place in the derivation said so after the pass (checked).
- **The derivation's own watering-down paragraph** (line 285) gained one sentence naming this pass's narrowing and widenings, as the derivation names the fix's.


## 4. C12-2 and C12-3: the next-release list

- **HANDOFF.md, line 1400** (line numbers as the file stands when this report is composed; the project manager's log lines go above the heading), directly under the SERIES-ALIGN-11 line (1399) and its heading (1398): one line carrying (1) Document 6's three texts and (2) Document 11's nine 5.7 texts, word for word, both marked INDEPENDENTLY CHECKED, and saying that they take the place of the texts of the SERIES-ALIGN-11 line above. The SERIES-ALIGN-11 line is kept as it was (a log).
- **FOR_CHRIS, 12.4 items 1 and 2**: the earlier entries ("Its independent check (CHECK-PUBLISHED-F1-F2) is running") are replaced by one entry for Document 6, 3.1 (ii) (the printed sentences; the three texts as sub-items; what is narrowed and widened, in so many words) and one for Document 11 with the 3.7 line of both index pages and the line offered beside SA-4 (the nine 5.7 texts as sub-items; the "Without it" cell; what the check newly computed; what is narrowed, in so many words). Each says when SERIES-ALIGN-12 brought it up to date. Nothing else in FOR_CHRIS is changed (12.2 item 12 and 12.6 still describe CHECK-DERIVE-T and CHECK-PUBLISHED-F1-F2 as running: section 6).


## 5. C12-4: msg_611 and "the time the frames with no force share"

**The correction placed** (the full note, in each file where the statement first stands; the author's words from the archive, whole; the line break between msg_1397's two items falls between its two quotations):

````text
*[SERIES-ALIGN-12 (queue C12-4), the correction of CHECK-DERIVE-T (5.3, 5.6; section 10, items 1 and 2): msg_611 gives that one time must be named. The author (25 November 2026, msg_611), answering the session's three questions, the third being "at once in whose time (the time that the frames with no force share, which is A's time carried inward)" (the session's words): "I think the two points above agree with both (a) my premise as stated above, and (b) conservation of mass energy. (3) follows naturally from (1) and (2). If that is correct, then the answer to all three of them is yes." The mathematics shows that (1) and (2) need one named time, and do not say which (DERIVE-T, DT-3 and DT-5): so his condition holds for "one moment exists" and not for "it is the time the frames with no force share". His later word names that time and stands as the hint (HINT T-NAME): the author (5 December 2026, msg_1397), answering whether a free observer reads the amount against the free observers' shared time (the session's question): "1. Yes, because it seems like this is what I previously said." and "2. Do you see a path to it workig in the general form with the rulers allowed to change and items 1 and 3 settled?" The phrase "the free observers' shared time" names more than one time: the observers that fall freely from rest at infinite distance and those that rise freely and come to rest there both keep the clock of infinite distance, and their moments tilt opposite ways wherever the integral of f · dr from infinite distance is not zero. Which family, if any, carries the moment is what the onset observations decide (DERIVE-T, DT-10 (f)).]*
````

**The short note** (at the other places in the same file; its last words name where the full note stands):

````text
*[SERIES-ALIGN-12 (queue C12-4), from CHECK-DERIVE-T: msg_611 gives that one time must be named; msg_1397 is the hint that names the free observers' shared time; that phrase names more than one time (the observers that fall freely from rest at infinite distance, and those that rise freely and come to rest there); the onset observations decide which, if any (where the full note stands).]*
````

**The search.** `find_c12_4.py` walks the folder GR-Dec 3 (GR, with TR inside it; neither is a git repository) for "msg_611", "msg 611" and "frames with no force share", and writes every line found to `c12_4_places.tsv` (before the pass) and `c12_4_places_after.tsv` (after), each with its category. Before the pass, apart from this pass's work folder: 1109 lines in 191 files.

**The criterion.** A place is changed when it is in the zones (TR\docs outside the folders where agents write now, the TR\library candidates, GR\specs) and cites msg_611 as naming or confirming the time in which "at once" or "at every moment" is meant. A place that cites msg_611 for something else (point 1, the momentum premise HOLD), names it in a list, quotes it with the session's questions as they stand, or cites it as a conditional yes while keeping the time NOT FIXED or MISSING (the library's TM-3 and COL-10) does not state that msg_611 confirmed the time as THE time, and is left as it is.

**Changed: 22 places in 10 files.**

| File | Line | Place | Note |
|---|---|---|---|
| `TR\docs\cosmo-closure\derive\EDGE_CLOCK.md` | 33 | section 1: msg_611's quotation | full |
| `TR\docs\cosmo-closure\derive\EDGE_CLOCK.md` | 140 | section 7, M2 | short |
| `TR\docs\cosmo-closure\derive\EDGE_CLOCK.md` | 185 | section 9, P13 | short |
| `TR\docs\cosmo-closure\derive\PART_B_CLOSURE.md` | 43 | 1a: the free observers' shared time | full |
| `TR\docs\cosmo-closure\derive\PART_B_CLOSURE.md` | 80 | section 2: msg_1397 | short |
| `TR\docs\cosmo-closure\derive\PART_B_CLOSURE.md` | 97 | 3.1 (ii) | short |
| `TR\docs\cosmo-closure\derive\PART_B_CLOSURE.md` | 231 | the verdict's (ii) | short |
| `TR\docs\cosmo-registered-edge\SPEC.md` | 58 | R3.5's hypotheses: the moment | full |
| `TR\docs\cosmo-registered-edge\SPEC.md` | 79 | premise table, P8 | short |
| `TR\docs\force-carrying-excitation\SPEC.md` | 32 | the class of every statement: the named time | full |
| `TR\docs\overlap-edge\derive\OVERLAP_EDGE.md` | 44 | section 1: msg_611 and msg_1397 | full |
| `TR\docs\overlap-edge\derive\OVERLAP_EDGE.md` | 55 | section 2: the moments | short |
| `TR\docs\overlap-edge\derive\OVERLAP_EDGE.md` | 90 | section 3: GAP-1 | short |
| `TR\docs\overlap-edge\derive\OVERLAP_EDGE.md` | 165 | section 7: M1 | short |
| `TR\docs\overlap-edge\derive\OVERLAP_EDGE.md` | 205 | section 11: P4 | short |
| `GR\specs\DERIVE-ATONCE_MESSAGE.md` | 25 | the time "as confirmed" | full |
| `GR\specs\DERIVE-ATONCE2_MESSAGE.md` | 17 | item 1, the time | full |
| `GR\specs\DOC-3_SPEC.md` | 233 | A.4.3, 3.3 (mathematics): the time | full |
| `GR\specs\DOC-3_SPEC.md` | 259 | A.4.3's table, the time | short |
| `GR\specs\DOC-3_SPEC.md` | 372 | A.7, L8 | short |
| `GR\specs\DOC-6_SPEC.md` | 65 | STUB-D5-1 | full |
| `GR\specs\DOC-6_SPEC_v2.md` | 92 | STUB-D5-1 | full |

**In the zones, left as they are: 33 lines, each with its reason.**

| File | Line | Why it is left as it is |
|---|---|---|
| `GR\specs\AUDIT-3_MESSAGE.md` | 21 | a list of the author's messages for an agent to read; it names no time |
| `GR\specs\DERIVE-ATONCE_MESSAGE.md` | 17 | names msg_611 among the words to read, for the two points; it names no time (the time is line 25, which carries the note) |
| `GR\specs\DOC-3_SPEC.md` | 249 | msg_611 cited for the momentum premise (HOLD), not for the time |
| `GR\specs\DOC-3_SPEC.md` | 366 | msg_611 cited for the momentum premise (HOLD), not for the time |
| `TR\docs\cosmo-closure\derive\EDGE_CLOCK.md` | 204 | a list of the author's words no result reads against; it names no time |
| `TR\docs\cosmo-closure\derive\EDGE_CLOCK.md` | 229 | a line on the word check; it names no time |
| `TR\docs\force-carrying-excitation\SPEC.md` | 37 | msg_611 cited for the balances HOLD (H1, HOLD-P), not for the time |
| `TR\docs\space-gravitational-coupling\SPEC.md` | 149 | an archive search on one rate for every clock; it names no time |
| `TR\docs\units-distance-velocity\SPEC.md` | 93 | an archive search; it names no time |
| `TR\docs\units-distance-velocity\derive\DERIVE-UNITS-A2.md` | 7 | the read list; it names no time |
| `TR\docs\units-distance-velocity\derive\DERIVE-UNITS-A2.md` | 204 | msg_611 as the answer to the restatement of msg_610 (point 1), quoted exactly; it names no time |
| `TR\docs\units-distance-velocity\derive\DERIVE-UNITS-A2.md` | 209 | the same: point 1, quoted exactly; it names no time |
| `TR\docs\units-distance-velocity\derive\DERIVE-UNITS-A2.md` | 279 | the same: point 1, quoted exactly; it names no time |
| `TR\library\ANCHORS_candidate.json` | 6220 | TM-3 (NOT FIXED): cites msg_611 as a conditional yes, which is what CHECK-DERIVE-T 5.6 finds it to be; it does not state that msg_611 confirmed the time as THE time |
| `TR\library\ANCHORS_candidate.json` | 6223 | the same TM-3 row, its data form |
| `TR\library\ANCHORS_candidate.md` | 473 | TM-3 (NOT FIXED), as above |
| `TR\library\ANCHORS_candidate2.json` | 6729 | TM-3 (NOT FIXED), as above |
| `TR\library\ANCHORS_candidate2.json` | 6732 | the same TM-3 row, its data form |
| `TR\library\ANCHORS_candidate2.md` | 534 | TM-3 (NOT FIXED), as above |
| `TR\library\objects_candidate\OBJECT_COLLAPSE_v0.2_candidate.md` | 123 | COL-10 (state MISSING): cites msg_611's yes as conditional, a yes to a restatement (HINT); what T reads across separated bodies stays to define; it does not state THE time |
| `TR\library\objects_candidate\OBJECT_COLLAPSE_v0.2_candidate.md` | 329 | TM-3 (NOT FIXED), as above |
| `TR\library\objects_candidate\OBJECT_COLLAPSE_v0.2_candidate.md` | 522 | quotes msg_611 and the session's three points as they stand; it names no time as THE time |
| `TR\library\objects_candidate\OBJECT_COLLAPSE_v0.2_candidate.md` | 576 | keeps whose time T is to settle |
| `TR\library\objects_candidate\OBJECT_COLLAPSE_v0.2_candidate.md` | 592 | a comparison with an audit; it names no time |
| `TR\library\objects_candidate\OBJECT_COLLAPSE_v0.2_candidate.md` | 663 | the file's watering-down line; it names no time |
| `TR\library\objects_candidate\OBJECT_COLLAPSE_v0.2_candidate.md` | 797 | a row of the file's change list; it names no time |
| `TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md` | 123 | COL-10 (state MISSING), as in v0.2 |
| `TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md` | 329 | TM-3 (NOT FIXED), as above |
| `TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md` | 522 | quotes msg_611 and the session's three points as they stand |
| `TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md` | 576 | keeps whose time T is to settle |
| `TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md` | 592 | a comparison with an audit; it names no time |
| `TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md` | 663 | the file's watering-down line; it names no time |
| `TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md` | 797 | a row of the file's change list; it names no time |

**Outside the zones, read here and found to cite msg_611 as naming the time** (not changed; for the project manager): `GR\doc5\derive\ATONCE_GENERAL.md` 52, 332, 369, 411 (and its `.html` 58, 210, 244, 281); `GR\doc5\derive\ATONCE_SUPPLEMENT.md` 11, 80, 217, 281, 333; `GR\doc5\Document_5_Problem_Statement_DRAFT.md` 95, 159; `GR\doc10\derive\PAST_ZERO.md` 120, 341 (it also gives "A's time carried inward", the session's words, as the author's); the audits `GR\doc3\audit\AUDIT-3.md` 113, 331, 1116, 1315, `GR\doc5\AUDIT-5.md` 43, 162, 211, 231, `GR\doc6\audit\AUDIT-6-B.md` 92, 156, `AUDIT-6-C.md` 123, 130, `AUDIT-6-D.md` 96; the reviews `GR\reviews\CHECK-ATONCE.md` 150, 236, `CHECK-ATONCE2.md` 237, `ATONCE-FIX_HANDBACK.md` 180, `REV-11.md` 250, `CHECK-B2.md` 174, `CHECK-DOC11-PZ-A.md` 280, `DOC-5-PREP_HANDBACK.md` 25, and in TR `docs\cosmo-closure\reviews\CHECK-EDGE-CLOCK.md` 49, 298, `docs\overlap-edge\reviews\CHECK-OVERLAP-EDGE.md` 207, `docs\past-zero\reviews\CHECK-PAST-ZERO-1.md` 20, 115, `CHECK-PAST-ZERO-2.md` 74, 104, 120, 141, `CHECK-PAST-ZERO-3.md` 151, 176; the briefs `TR\specs\CHECK-PAST-ZERO-1_MESSAGE.md` 33 ("the "at once" time he confirmed in msg_611"), `CHECK-PAST-ZERO-2_MESSAGE.md` 33, `EDGE-CLOCK_MESSAGE.md` 17, `OVERLAP-EDGE_MESSAGE.md` 38; the Codex messages and tasks `TR\codex\draft_general_batch_2\MESSAGE.md` 885, `past_zero_lean_2\MESSAGE.md` 8 ("the "at once" time he confirmed on 25 November"), 437, `past_zero_lean_3\MESSAGE.md` 27, 429, 524, `past_zero_lean_4\MESSAGE.md` 796, 821, 2483, `past_zero_lean_5\MESSAGE.md` 1211, 1290, 1385, 2026, 2159, `TR\codex_tasks\PAST_ZERO_LEAN_2.md` 6, `PAST_ZERO_LEAN_3.md` 25; the Codex replies `TR\docs\past-zero\codex_draft\CODEX_REPLY_02.md` 1326, `CODEX_REPLY_03.md` 1317, 1467; the Lean (never touched) `TR\docs\overlap-edge\derive\OverlapEdge.lean` 44, `TR\docs\past-zero\codex_draft\PastZero2.lean` 1251 ("msg_611/1397 select T"); DERIVE-T (its folder: FIX-DERIVE-T applies the check there); and the HANDOFF log's entries 1163, 1164, 1191 (excepted: a log). The published Document 5 (line 702, with its parts and renders) gives point (3) in the session's words, "in today's words the time the observers in free motion share", beside his conditional yes; it is published and is never touched.

**Every other place, by category** (file and lines, before the pass; every line with its words is in `c12_4_places.tsv`):

**HANDOFF log (excepted)** (1 files, 9 lines):
- `GR\HANDOFF.md`: 702, 1163, 1164, 1191, 1364, 1368, 1377, 1378, 1391

**FOR_CHRIS (the author's list; outside the zones)** (1 files, 3 lines):
- `GR\FOR_CHRIS_WHEN_HE_RETURNS.md`: 134, 209, 689

**published page or its parts (never touched)** (6 files, 9 lines):
- `GR\Document_5_Conservation_Requires_That_Changes_Are_Instantaneous.html`: 702
- `GR\doc5\Document_5_Problem_Statement_DRAFT.md`: 39, 95, 158, 159
- `GR\doc5\page_visible.txt`: 540
- `GR\doc5\parts\p05a_s3.html`: 32
- `GR\doc5\renders\dark_p3-1.html`: 365
- `GR\doc5\renders\light_p3-1.html`: 365

**Lean (never touched)** (4 files, 4 lines):
- `TR\docs\overlap-edge\derive\OverlapEdge.lean`: 44
- `TR\docs\overlap-edge\reviews\scripts\CheckWitnesses.lean`: 44
- `TR\docs\past-zero\codex_draft\PastZero2.lean`: 1251
- `TR\docs\past-zero\codex_draft\PastZero3.lean`: 1312

**folder agents write in now (listed, not edited)** (3 files, 12 lines):
- `TR\docs\objects-framework\derive\DERIVE-T.md`: 21, 26, 28, 50, 86, 92, 159, 202, 204, 264
- `TR\docs\objects-framework\derive\scripts_T\fix_words.py`: 15
- `TR\plan\02a_MISSING_AND_SECONDARY.md`: 207

**TR docs: a review (listed, not edited)** (8 files, 32 lines):
- `TR\docs\cosmo-closure\reviews\CHECK-EDGE-CLOCK.md`: 5, 49, 298, 316
- `TR\docs\cosmo-closure\reviews\scripts_edge\ce2_quotes_output.txt`: 5, 6
- `TR\docs\objects-framework\reviews\CHECK-DERIVE-T.md`: 3, 31, 55, 123, 166, 168, 173, 175, 177, 185, 231, 274
- `TR\docs\objects-framework\reviews\CHECK-DERIVE-T_work\check_my_quotes.py`: 34, 36, 37
- `TR\docs\overlap-edge\reviews\CHECK-OVERLAP-EDGE.md`: 207
- `TR\docs\past-zero\reviews\CHECK-PAST-ZERO-1.md`: 7, 20, 113, 115
- `TR\docs\past-zero\reviews\CHECK-PAST-ZERO-2.md`: 74, 104, 120, 141
- `TR\docs\past-zero\reviews\CHECK-PAST-ZERO-3.md`: 151, 176

**TR docs: a Codex draft or reply (listed, not edited)** (2 files, 3 lines):
- `TR\docs\past-zero\codex_draft\CODEX_REPLY_02.md`: 1326
- `TR\docs\past-zero\codex_draft\CODEX_REPLY_03.md`: 1317, 1467

**TR specs (briefs; outside the zones)** (5 files, 5 lines):
- `TR\specs\CHECK-PAST-ZERO-1_MESSAGE.md`: 33
- `TR\specs\CHECK-PAST-ZERO-2_MESSAGE.md`: 33
- `TR\specs\EDGE-CLOCK_MESSAGE.md`: 17
- `TR\specs\OVERLAP-EDGE_MESSAGE.md`: 38
- `TR\specs\SERIES_ALIGN_12_QUEUE.md`: 8

**TR, other (outside the zones)** (7 files, 13 lines):
- `TR\reviews\FIX-DERIVE-T_HANDBACK.md`: 3, 97
- `TR\reviews\FIX-DERIVE-T_work\apply_fix.py`: 68, 70, 78
- `TR\reviews\FIX-DERIVE-UNITS-A2_HANDBACK.md`: 105, 108, 138
- `TR\reviews\FIX-DERIVE-UNITS-A2_work\fix_units_a2_text_check.py`: 113
- `TR\reviews\FIX-DERIVE-UNITS-A2_work\fix_units_a2_text_check_output.txt`: 34
- `TR\surveys\SURVEY_E.md`: 471
- `TR\surveys\SURVEY_SIX.md`: 23, 70

**Codex messages and tasks (outside the zones)** (10 files, 43 lines):
- `TR\codex\draft_general_batch_1\MESSAGE.md`: 1082
- `TR\codex\draft_general_batch_2\MESSAGE.md`: 885, 890
- `TR\codex\past_zero_lean_2\MESSAGE.md`: 8, 436, 437
- `TR\codex\past_zero_lean_3\MESSAGE.md`: 27, 416, 429, 522, 524, 683, 713, 729, 750, 810, 811, 3919, 5309
- `TR\codex\past_zero_lean_4\MESSAGE.md`: 565, 590, 796, 820, 821, 2188, 2338, 2416, 2446, 2462, 2483
- `TR\codex\past_zero_lean_5\MESSAGE.md`: 1211, 1277, 1290, 1383, 1385, 1502, 2026, 2159
- `TR\codex_tasks\PAST_ZERO_LEAN_2.md`: 6
- `TR\codex_tasks\PAST_ZERO_LEAN_3.md`: 25
- `TR\codex_tasks\PAST_ZERO_WORDS_2.md`: 5, 6
- `TR\codex_tasks\PAST_ZERO_WORDS_3.md`: 3

**GR working files outside the zones** (11 files, 60 lines):
- `GR\doc10\derive\PAST_ZERO.md`: 120, 341
- `GR\doc11\DOCSTRINGS_HELD.txt`: 5
- `GR\doc11\cards.json`: 7435, 7675, 7720, 7810, 7825
- `GR\doc3\DOCSTRINGS_HELD.txt`: 5, 13, 15
- `GR\doc3\cards.json`: 6695, 6935, 6980, 7070, 7085
- `GR\doc5\DOCSTRINGS_HELD.txt`: 6, 12, 14
- `GR\doc5\cards.json`: 6663, 6903, 6948, 7038, 7053
- `GR\doc5\derive\ATONCE_GENERAL.html`: 54, 58, 70, 113, 187, 206, 210, 228, 244, 272, 281
- `GR\doc5\derive\ATONCE_GENERAL.md`: 44, 52, 65, 151, 278, 328, 332, 351, 369, 402, 411
- `GR\doc5\derive\ATONCE_SUPPLEMENT.md`: 11, 33, 41, 80, 217, 276, 277, 281, 333
- `GR\doc9\cards.json`: 3639, 3879, 3924, 4014, 4029

**GR reviews and audits (outside the zones)** (28 files, 84 lines):
- `GR\doc3\audit\AUDIT-3.md`: 27, 51, 53, 113, 314, 325, 331, 569, 593, 614, 1090, 1113, 1116, 1134, 1137, 1139, 1256, 1258, 1309, 1315, 1325, 1399
- `GR\doc5\AUDIT-5.md`: 28, 43, 63, 110, 162, 210, 211, 231
- `GR\doc6\audit\AUDIT-6-B.md`: 92, 156
- `GR\doc6\audit\AUDIT-6-C.md`: 21, 123, 130
- `GR\doc6\audit\AUDIT-6-D.md`: 34, 96
- `GR\reviews\ATONCE-FIX_HANDBACK.md`: 27, 58, 93, 172, 180, 201, 227
- `GR\reviews\AUDIT-3_HANDBACK.md`: 15
- `GR\reviews\BUILD-DOC5_HANDBACK.md`: 69
- `GR\reviews\CHECK-ATONCE.md`: 95, 98, 141, 150, 219, 236
- `GR\reviews\CHECK-ATONCE2.md`: 37, 70, 135, 138, 168, 202, 237
- `GR\reviews\CHECK-B2.md`: 174
- `GR\reviews\CHECK-DOC11-PZ-A.md`: 280
- `GR\reviews\DOC-5-PREP_HANDBACK.md`: 25
- `GR\reviews\EDIT-D3_HANDBACK.md`: 93
- `GR\reviews\LEAN-ATONCE_HANDBACK.md`: 36
- `GR\reviews\LEAN-OPEN.md`: 70
- `GR\reviews\LEAN-PZ-PLACE_HANDBACK.md`: 52, 129
- `GR\reviews\PP-AO_HANDBACK.md`: 47
- `GR\reviews\REV-11.md`: 60, 250
- `GR\reviews\REV-13.md`: 88, 89
- `GR\reviews\moved_audit\newtext\D05_doc5.txt`: 225
- `GR\reviews\moved_audit\sec_curvedA.md`: 48, 193
- `GR\reviews\moved_audit\sec_curvedB.md`: 112
- `GR\reviews\moved_audit\sec_pull.md`: 22
- `GR\reviews\moved_audit\text\curved.txt`: 175, 381, 540
- `GR\reviews\moved_audit\text\pull.txt`: 18
- `GR\reviews\moved_audit\words\curved.txt`: 304, 305
- `GR\reviews\revdoc5_scripts\q_quotes.out.txt`: 13

**the author's archive** (1 files, 1 lines):
- `GR\chris_words\msg_1397_2026-12-05_item1_yes_shared_time_item2_do_you_see_a_path.txt`: 1

**backup or history** (54 files, 287 lines):
- `GR\FOR_CHRIS_WHEN_HE_RETURNS.before_part12.md`: 132, 207
- `GR\FOR_CHRIS_WHEN_HE_RETURNS.md.before_part11`: 132, 207
- `GR\HANDOFF.before_align11.md`: 702, 1163, 1164, 1191, 1364, 1368, 1377, 1378
- `GR\doc10\derive\PAST_ZERO.md.before_fix_pz`: 116, 249
- `GR\doc10\derive\PAST_ZERO.md.before_fix_pz5`: 120, 341
- `GR\doc10\derive\PAST_ZERO.md.before_pz5`: 116, 249
- `GR\project\history\FOR_CHRIS.before_part9_2026-12-04.md`: 132, 207
- `GR\project\history\derivations_before_CHECK-ATONCE_2026-12-03\ATONCE_GENERAL.html`: 46, 50, 62, 143, 146, 160, 174, 188
- `GR\project\history\derivations_before_CHECK-ATONCE_2026-12-03\ATONCE_GENERAL.md`: 31, 39, 52, 194, 197, 212, 227, 241
- `GR\project\history\derivations_before_CHECK-B2_2026-12-03\ATONCE_GENERAL.html`: 55, 59, 71, 114, 190, 209, 213, 231, 247, 275, 284
- `GR\project\history\derivations_before_CHECK-B2_2026-12-03\ATONCE_GENERAL.md`: 44, 52, 65, 151, 274, 324, 328, 347, 365, 398, 407
- `GR\project\history\editdoc5_2026-12-04\before\doc5\parts\p05a_s3.html`: 32
- `GR\project\history\lean_before_LEAN-FIX-11_2026-12-04\AtOnce.lean`: 110, 141, 460, 1259, 1565
- `GR\project\history\lean_before_LEAN-W1_2026-12-04\General\AtOnce.lean`: 112, 143, 468, 1281, 1591, 2039, 2127
- `GR\project\history\lean_before_LEAN-W2_2026-12-04\Proofs\General\AtOnce.lean`: 112, 143
- `GR\project\history\lean_before_LEAN-W3_2026-12-04\Proofs\General\AtOnce.lean`: 112, 143
- `GR\project\history\lean_before_LEAN-W4_2026-12-04\Proofs\General\AtOnce.lean`: 112, 143
- `GR\project\history\pages_c_common_2026-12-04\built_before\Document_5_Conservation_Requires_That_Changes_Are_Instantaneous.html`: 701
- `GR\project\history\pages_c_common_2026-12-04\built_before\doc5\DOCSTRINGS_HELD.txt`: 6, 12, 14
- `GR\project\history\pages_lean_doc5_2026-12-04\before\doc5\parts\p05a_s3.html`: 32
- `GR\reviews\rev12_scratch\a_docstrings.txt`: 507, 549
- `GR\reviews\rev13_scratch\head.md`: 88, 89
- `GR\reviews\rev16_scratch\snapshot_w4\Proofs\General\AtOnce.lean`: 112, 143
- `GR\reviews\rev_d3_scratch\revd3_quotes.md`: 1, 80, 111
- `GR\specs\general_reach_stop1_r2\frozen\doc10\derive\PAST_ZERO.md`: 116, 249
- `GR\specs\general_reach_stop1_r3\frozen\doc10\derive\PAST_ZERO.md`: 116, 249
- `TR\catalog\gap_hunt.jsonl.before_tools2`: 89, 517, 729, 766, 967, 1066, 1101, 1217, 1295, 1435, 1570, 1605, 1691, 1698, 1720, 1737, 1744
- `TR\catalog\gaps.jsonl.before_tools2`: 89, 729, 766, 1220, 1570, 1605, 1698, 1737
- `TR\catalog\statements_prose.jsonl.before_tools2`: 872, 874, 3559, 4433, 4923, 4976, 5004, 5015, 5024, 5238, 5239, 5240, 5263, 5271, 5355, 5583, 5588, 5609, 5650, 5674, 6172, 6276, 7318, 7322, 7331, 7367, 7433, 7470, 7474, 7488, 7501, 7519, 7528, 7550, 7562, 7566, 7586, 7675, 7705, 7706, 7710, 7747, 10020, 10127, 10249, 10289, 10302, 10361, 10479, 14294
- `TR\catalog\statements_reports.jsonl.before_tools2`: 7529, 8718, 8749, 8773, 8780, 8782, 8786, 8805, 8839, 8865, 8872, 8875, 8883, 8920, 8955, 8982, 8990, 8993, 9003, 9032, 9057, 9089, 9114, 9121, 9124, 9128, 9153, 9189, 9218, 9226, 9229, 9240, 9269, 11826, 11836, 12256, 12257, 12259, 12262, 12379, 12423, 12632, 12653, 12667, 12816, 12874
- `TR\catalog\statements_words.jsonl.before_tools2`: 404, 949, 1391, 1395
- `TR\docs\cosmo-registered-edge\SPEC.before_align7.md`: 58, 79
- `TR\docs\force-carrying-excitation\SPEC.before_align3.md`: 32, 37
- `TR\docs\force-carrying-excitation\SPEC.before_align4.md`: 32, 37
- `TR\docs\force-carrying-excitation\SPEC.before_align5.md`: 32, 37
- `TR\docs\force-carrying-excitation\SPEC.before_align6.md`: 32, 37
- `TR\docs\objects-framework\derive\DERIVE-T.md.before_fix`: 21, 26, 28, 50, 85, 91, 155, 198, 248
- `TR\docs\objects-framework\derive\scripts_T\DERIVE-T.before_wording.md`: 21, 26, 28, 50, 85, 91, 155, 198, 248
- `TR\docs\space-gravitational-coupling\SPEC.before_align3.md`: 149
- `TR\docs\space-gravitational-coupling\SPEC.before_align4.md`: 149
- `TR\docs\units-distance-velocity\SPEC.before_align3.md`: 91
- `TR\docs\units-distance-velocity\SPEC.before_align4.md`: 91
- `TR\docs\units-distance-velocity\SPEC.before_align5.md`: 91
- `TR\docs\units-distance-velocity\SPEC.before_align6.md`: 91
- `TR\docs\units-distance-velocity\SPEC.before_align7.md`: 91
- `TR\docs\units-distance-velocity\derive\DERIVE-UNITS-A2.md.before_fix`: 5, 197
- `TR\library\ANCHORS_candidate2.before_align3.md`: 529
- `TR\library\ANCHORS_candidate2.before_align5.md`: 532
- `TR\library\ANCHORS_candidate2.before_data1.md`: 530
- `TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.before_align5.md`: 123, 329, 522, 576, 592, 663, 797
- `TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.before_rolls_at.md`: 123, 329, 522, 576, 592, 663, 797
- `TR\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md.before_wording`: 123, 329, 522, 576, 592, 663, 797
- `TR\plan\02a_MISSING_AND_SECONDARY.md.before_sync`: 206
- `TR\plan\PROOFS.json.before_tools`: 1677, 1692, 1694, 1699, 1700

**generated catalog or analysis data** (30 files, 489 lines):
- `GR\specs\general_reach_stop1\catalog\gap_hunt.jsonl`: 114, 555, 585, 593, 720, 764, 838, 930, 1173, 1205, 1286, 1288, 1291, 1294, 1295, 1315, 1328, 1335
- `GR\specs\general_reach_stop1\catalog\gaps.jsonl`: 114, 555, 585, 872, 1173, 1205, 1295, 1328
- `GR\specs\general_reach_stop1\catalog\statements_lean.jsonl`: 1046, 1063, 1068, 1069
- `GR\specs\general_reach_stop1\catalog\statements_prose.jsonl`: 1615, 1668, 1696, 1707, 1716, 1930, 1931, 1932, 1955, 1963, 2047, 2275, 2280, 2301, 2342, 2366, 2860, 2923, 3916, 3920, 3929, 3965, 4031, 4068, 4072, 4086, 4099, 4117, 4126, 4148, 4160, 4164, 4184, 4273, 4303, 4304, 4308, 4345, 6422, 6529, 6651, 6691, 6704, 6763, 6881, 10679
- `GR\specs\general_reach_stop1\catalog\statements_reports.jsonl`: 7529, 8718, 8749, 8773, 8780, 8782, 8786, 8805, 8839, 8865, 8872, 8875, 8883, 8920, 8955, 8982, 8990, 8993, 9003, 9032, 9057, 9089, 9114, 9121, 9124, 9128, 9153, 9189, 9218, 9226, 9229, 9240, 9269, 11826, 11836, 12256, 12257, 12259, 12262, 12379, 12423, 12632, 12653, 12667, 12816, 12874
- `GR\specs\general_reach_stop1\catalog\statements_words.jsonl`: 404, 947, 1389, 1393
- `GR\specs\general_reach_stop1\links_new_rows.jsonl`: 29, 45, 81, 145, 238, 242, 258, 259, 263
- `GR\specs\general_reach_stop1_r2\analysis_false_rows.jsonl`: 94
- `GR\specs\general_reach_stop1_r2\analysis_false_rows_after_P1245.jsonl`: 63
- `GR\specs\general_reach_stop1_r2\analysis_false_rows_by_cause.jsonl`: 94
- `GR\specs\general_reach_stop1_r2\catalog\statements_lean.jsonl`: 1046, 1063, 1068, 1069
- `GR\specs\general_reach_stop1_r2\catalog\statements_prose.jsonl`: 1615, 1668, 1696, 1707, 1716, 1930, 1931, 1932, 1955, 1963, 2047, 2275, 2280, 2301, 2342, 2366, 2860, 2923, 3916, 3920, 3929, 3965, 4031, 4068, 4072, 4086, 4099, 4117, 4126, 4148, 4160, 4164, 4184, 4273, 4303, 4304, 4308, 4345, 6422, 6529, 6651, 6691, 6704, 6763, 6881, 10679
- `GR\specs\general_reach_stop1_r2\catalog\statements_reports.jsonl`: 7529, 8718, 8749, 8773, 8780, 8782, 8786, 8805, 8839, 8865, 8872, 8875, 8883, 8920, 8955, 8982, 8990, 8993, 9003, 9032, 9057, 9089, 9114, 9121, 9124, 9128, 9153, 9189, 9218, 9226, 9229, 9240, 9269, 11826, 11836, 12256, 12257, 12259, 12262, 12379, 12423, 12632, 12653, 12667, 12816, 12874
- `GR\specs\general_reach_stop1_r2\catalog\statements_words.jsonl`: 404, 947, 1389, 1393
- `GR\specs\general_reach_stop1_r2\closure_HC.jsonl`: 193
- `GR\specs\general_reach_stop1_r2\false_links.jsonl`: 94
- `GR\specs\general_reach_stop1_r2\links_new_rows.jsonl`: 29, 45, 81, 145, 238, 242, 258, 259, 263
- `GR\specs\general_reach_stop1_r3\analysis_false_rows.jsonl`: 40
- `GR\specs\general_reach_stop1_r3\catalog\statements_lean.jsonl`: 1046, 1063, 1068, 1069
- `GR\specs\general_reach_stop1_r3\catalog\statements_prose.jsonl`: 1615, 1668, 1696, 1707, 1716, 1930, 1931, 1932, 1955, 1963, 2047, 2275, 2280, 2301, 2342, 2366, 2860, 2923, 3916, 3920, 3929, 3965, 4031, 4068, 4072, 4086, 4099, 4117, 4126, 4148, 4160, 4164, 4184, 4273, 4303, 4304, 4308, 4345, 6422, 6529, 6651, 6691, 6704, 6763, 6881, 10679
- `GR\specs\general_reach_stop1_r3\catalog\statements_reports.jsonl`: 7529, 8718, 8749, 8773, 8780, 8782, 8786, 8805, 8839, 8865, 8872, 8875, 8883, 8920, 8955, 8982, 8990, 8993, 9003, 9032, 9057, 9089, 9114, 9121, 9124, 9128, 9153, 9189, 9218, 9226, 9229, 9240, 9269, 11826, 11836, 12256, 12257, 12259, 12262, 12379, 12423, 12632, 12653, 12667, 12816, 12874
- `GR\specs\general_reach_stop1_r3\catalog\statements_words.jsonl`: 404, 947, 1389, 1393
- `GR\specs\general_reach_stop1_r3\closure_HC.jsonl`: 113
- `GR\specs\general_reach_stop1_r3\false_links.jsonl`: 40
- `GR\specs\general_reach_stop1_r3\links_new_rows.jsonl`: 29, 45, 81, 145, 238, 242, 258, 259, 263
- `TR\catalog\gap_hunt.jsonl`: 89, 551, 789, 833, 881, 943, 1054, 1210, 1419, 1530, 1717, 1722, 1753, 1842, 1849, 1858, 1896, 1906
- `TR\catalog\gaps.jsonl`: 89, 789, 833, 1343, 1717, 1753, 1849, 1896
- `TR\catalog\statements_prose.jsonl`: 1028, 1041, 1505, 1507, 5837, 6827, 7825, 7878, 7906, 7917, 7926, 8140, 8141, 8142, 8165, 8173, 8257, 8798, 8803, 8824, 8865, 8889, 9387, 9491, 10533, 10537, 10546, 10582, 10648, 10685, 10689, 10703, 10716, 10734, 10743, 10765, 10777, 10781, 10801, 10890, 10920, 10921, 10925, 10962, 13237, 13344, 13466, 13506, 13519, 13578, 13696, 17511
- `TR\catalog\statements_reports.jsonl`: 7529, 8718, 8749, 8773, 8780, 8782, 8786, 8805, 8839, 8865, 8872, 8875, 8883, 8920, 8955, 8982, 8990, 8993, 9003, 9032, 9057, 9089, 9114, 9121, 9124, 9128, 9153, 9189, 9218, 9226, 9229, 9240, 9269, 11826, 11836, 12256, 12257, 12259, 12262, 12379, 12423, 12632, 12653, 12667, 12816, 12874
- `TR\catalog\statements_words.jsonl`: 404, 949, 1391, 1395


## 6. For the project manager

1. **CP-2, CP-6, CP-7** of CHECK-PUBLISHED-F1-F2 are not placed (section 0): CP-6 (unfounded objections 15 to 20) and CP-7 (D7) for the derivation's next fix round; CP-2 for the first check's reader.
2. **The places outside the zones that cite msg_611 as naming the time** (section 5): the Document 5 derivations (ATONCE_GENERAL, ATONCE_SUPPLEMENT) and PAST_ZERO carry it as a hypothesis or hint row; the briefs and Codex messages carry it as "confirmed"; two Lean docstrings carry it ("msg_611/1397 select T"; "the author's msg_611 with msg_1397"). None is in the zones; Lean is never touched here.
3. **The library candidates** TM-3 and COL-10 (ANCHORS_candidate and ANCHORS_candidate2, OBJECT_COLLAPSE v0.2 and v0.3) cite msg_611 as a conditional yes and keep the time NOT FIXED or MISSING, which is what CHECK-DERIVE-T finds; they are left as they are. If wanted, the check's two further points (msg_1397 as the naming hint; two families) could be added beside them.
4. **EDGE_CLOCK's P13** still has CHECK-EDGE-CLOCK's owed correction ("label stated too strongly"; edit round held, msg_1389); this pass's short note stands beside it and does not apply it.
5. **FOR_CHRIS 12.2 item 12 and 12.6** still list CHECK-DERIVE-T and CHECK-PUBLISHED-F1-F2 as running (outside this queue).
6. **The catalog** reads every `docs/*/SPEC.md` and `docs/*/derive/*.md`: DERIVE-UNITS-A2, EDGE_CLOCK, PART_B_CLOSURE, OVERLAP_EDGE and two SPECs changed here; regenerate it at a quiet moment. The derivations' backups end in `.md.before_align12` and the SPECs' in `SPEC.before_align12.md`, so the catalog does not read them. The five backups in `GR\specs` end in `.before_align12.md` (the brief's form); a tool that reads every `specs\*.md` would read them.
7. **The reading copy's backup** is in the work folder, not beside the copy on the Desktop.


## 7. The check script, the word check, and the files

`check_align12.py` (run `python -I -B -X utf8 check_align12.py` in `SERIES-ALIGN-12_work\`), its output:

```
1. 47 rows in 13 files: each new text once, each replaced text gone; backups present with the pre-pass sha256: PASS
2. listed words in the added texts (quotations set apart): 0; in the quoted texts themselves: [('MSG611', 'mass')]: PASS
3. the author's words: msg_611 whole and msg_1397 whole (its two items, each quoted exactly; the archive's line break between them falls between the two quotations), both archives agree; in all 10 full notes: PASS [True, True, True, True, True, True, True]
4. C12-1: 4.6 texts once each True; 5.7 texts once each (9) True; 5.6 text once True; the eleven further lines and line 2044 once True; does not exclude; SA-4's source True; n9 computed (CP-5) once True; CP-1's text at item 8 and R1 True; line 895 as the page prints it, twice (text and fix note) True; the first check's K-6 text gone True; '(a) no own reading' gone True; 'not yet independently checked' gone True; 'read ONE-RATE's gradient, not A3.2' gone True; 'Not computed.' gone from n9 True; every 'not A3.2' is at a place or quoted (7) True: PASS
5. C12-2, C12-3: HANDOFF: heading once True; HANDOFF: SERIES-ALIGN-11 line under it True; HANDOFF: this pass's line once, under the heading, no heading between True; HANDOFF: the line carries 4.6 (3 texts) and 5.7 (9 texts), INDEPENDENTLY CHECKED True; FOR_CHRIS: the old items gone True; FOR_CHRIS: the new items carry 4.6 and 5.7 True; reading copy: rebuilt after the file, from it True; reading copy: holds the new entries True: PASS
6. C12-4: full and short notes per file as planned True; 22 places, each with its note True; zone hits after the pass: 83 on lines with a note, 41 left with a reason, 10 in this pass's own state sentences, 0 unexplained True; zone lines before the pass: 55, of them 33 on the list left and 22 changed by this pass True: PASS
7. files written: 13, none in a forbidden place: PASS
ALL PASS
```

The project's `check_words.py` on each changed file and on its backup (`compare_cw.py`; outputs in `cw\`), the hits in our own sentences, before and after:

```
UNITS     hits before    9, after    9; new: none
EDGE      hits before    0, after    0; new: none
PARTB     hits before    0, after    0; new: none
CRESPEC   hits before    0, after    0; new: none
FCESPEC   hits before    0, after    0; new: none
OVERLAP   hits before    0, after    0; new: none
DA1       hits before    9, after    9; new: none
DA2       hits before    0, after    0; new: none
DOC3      hits before    0, after    0; new: none
DOC6      hits before   22, after   22; new: none
DOC6V2    hits before    0, after    0; new: none
HANDOFF   hits before  203, after  203; new: none
FORCHRIS  hits before   26, after   26; new: none
NEW HITS IN ALL FILES: 0
```

Files in `TR\reviews\SERIES-ALIGN-12_work\`: `build_edits.py` (every placed text, cut from its source and checked there) and `edits.json`; `apply_align12.py` and `rows.json` (the rows of section 1, the pre-pass sha256 of each file, the backups); `check_align12.py` and `check_align12_output.txt`; `find_c12_4.py`, `c12_4_places.tsv`, `c12_4_places_after.tsv` and `c12_4_left.json` (C12-4's places); `compare_cw.py`, `cw_compare_output.txt` and `cw\`; `FOR_CHRIS_WHEN_HE_RETURNS.before_align12.html` and `html_time.txt`; `compose_report.py` (this report).
