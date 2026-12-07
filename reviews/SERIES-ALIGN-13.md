# SERIES-ALIGN-13: the thirteenth consistency pass (the queue `specs\SERIES_ALIGN_13_QUEUE.md`)

State: DONE. Files written Sun 6 December 2026, 03:32 PST (by `date`); the reading copy rebuilt at 03:32 PST (by `date`); this report composed at 03:35 PST (by `date`) by `SERIES-ALIGN-13_work\compose_report.py` from the rows of `rows.json`, the lists of `c13_8_lists.json`, the check's output and the word check's output, after the check script passed; the prose is the agent's. Read: PHYSICS_RULES (7 to 14) and PROOF_GATE.md whole; the queue (C13-1 to C13-8); SERIES-ALIGN-12's report (sections 0 to 7, its C12-4 lists whole) and its work folder (`apply_align12.py`, `compare_cw.py`, `check_align12.py` in part, `find_c12_4.py` in part); SPEC granularity-the-grain (state, a6, H6 to H9); SPEC gr-doc10-causal-boundary (Part F, the next-release list whole, "For the controlling session", "For the author"); SPEC gr-doc11-beyond (Parts F and T, the next-release list whole, "For the controlling session", "For the author"); DERIVE-GRAIN-PREMISE (state, section 1, 4.7, at their lines); the two cosmology SPECs at their lines on "Document 10"; Document 6's published 3.3 (iv) to (vi) and Document 10's 3.3 heading (visible text); BEYOND_GENERAL T6.1, T6.2 and line 38; EDGE_CLOCK's P10; every line of ATONCE_GENERAL (.md and .html), ATONCE_SUPPLEMENT, Document_5_Problem_Statement_DRAFT, PAST_ZERO and DERIVE-T that names msg_611; the published Document 5 at lines 699 to 706 and its H_T rows; the public Lean at its msg_611 lines (git grep in the clones of general-relativity, lean-proofs, physics-proofs, general-relativity-lean-proofs and the index repository); the end of `GR\HANDOFF.md`; `GR\FOR_CHRIS_WHEN_HE_RETURNS.md` 12.4 whole; `GR\FOR_CHRIS_UPDATE_tools\make_for_chris_html.py` in part; the author's msg_137, msg_139, msg_611, msg_629, msg_631, msg_969 (the archive of 12 November on), msg_1228, msg_1397, msg_1399, msg_1400 (`GR\chris_words\`), each whole.

- **Applied:** C13-1, C13-2, C13-5, C13-6, C13-7, C13-8. Not this pass's: C13-3 (the project manager's: the generators) and C13-4 (a decision already carried out).
- **9 files changed, 35 rows** (section 1: 25 edits, 6 state sentences, 4 appended lines), each file backed up first beside itself (`.before_align13` before the extension; a derivation `<name>.md.before_align13`; the pre-pass sha256 of each is in `rows.json`, and the check compares it with the backup):
  - `TR\docs\object-granularity\derive\DERIVE-GRAIN-PREMISE.md` (3 rows), backup `DERIVE-GRAIN-PREMISE.md.before_align13`;
  - `TR\docs\cosmo-registered-edge\SPEC.md` (4 rows), backup `SPEC.before_align13.md`;
  - `TR\docs\cosmo-earliest-registered\SPEC.md` (2 rows), backup `SPEC.before_align13.md`;
  - `GR\doc5\derive\ATONCE_GENERAL.md` (5 rows), backup `ATONCE_GENERAL.md.before_align13`;
  - `GR\doc5\derive\ATONCE_GENERAL.html` (5 rows), backup `ATONCE_GENERAL.before_align13.html`;
  - `GR\doc5\derive\ATONCE_SUPPLEMENT.md` (6 rows), backup `ATONCE_SUPPLEMENT.md.before_align13`;
  - `GR\doc10\derive\PAST_ZERO.md` (3 rows), backup `PAST_ZERO.md.before_align13`;
  - `GR\HANDOFF.md` (4 rows), backup `HANDOFF.before_align13.md`;
  - `GR\FOR_CHRIS_WHEN_HE_RETURNS.md` (3 rows), backup `FOR_CHRIS_WHEN_HE_RETURNS.before_align13.md`;
- **The reading copy** `READING-COPIES\FOR_CHRIS_WHEN_HE_RETURNS.html` rebuilt with `GR\FOR_CHRIS_UPDATE_tools\make_for_chris_html.py <in.md> <out.html> "<kicker>"`. Before this pass the tool was run on the Markdown file as it stood with the old copy's own line under the title: its output was the old copy byte for byte (`cmp`). The old copy is kept as `SERIES-ALIGN-13_work\FOR_CHRIS_WHEN_HE_RETURNS.before_align13.html`. The new line under the title: "Reading copy of GR-Dec 3\FOR_CHRIS_WHEN_HE_RETURNS.md, made 6 December 2026, 03:32 PST. The Markdown file is the source. Newest: Part 12 (nothing is required of you; four questions wait, each with its default; my corrections come first); in 12.4, items 12 to 15 are new for your next release (the index line of "The grain", Document 10, Document 11, and the published places that cite msg_611 as naming the time), and item 2 now names 24 printed places." 17 parts in the contents, no duplicate ids.
- **How.** `build_edits.py` cuts every placed text from its source and checks it there (the SPECs' H6, NR-1 to NR-10, N1 to N11 and T.2 item 1; the title proposal of F.2; the index line from `register.json`, `TR\README.md` and the public index's README; Document 5's lines 702 and 706 from the site clone, its local copy and its part; the public Lean's lines; the author's words from the archives) and writes `edits.json` and `c13_8_lists.json`; `apply_align13.py` checked that every old text occurs exactly once in its file at the moment it is applied, then backed up and wrote each file, each read again just before it was written (no other writer in between), and wrote `rows.json`. HANDOFF.md was written by an append only: its last non-empty lines were the next-release lines under the heading, and the project manager's log lines stand above it.
- **Not touched:** the live axioms folder; any Lean file; any rule, hook or config file; HASHES.sha256, RELEASE.md, .zenodo.json, CITATION.cff; anything published (the site, the public Lean, the index repository: read only, with git grep); the folders where agents write now, except DERIVE-GRAIN-PREMISE.md, as the brief allows (`docs\object-granularity\derive` otherwise, `force-electrostatic-overlap`, `gr-doc9-round-star`, `gr-doc12-real-systems`, `gr-doc5-at-once`, `space-spin`, `freeze_cores`, `plan`); no Downloads folder opened or listed; no search from the home folder or a drive root. No build, no Lean run.
- **Checks.** `check_align13.py` passes (section 6). The project's `check_words.py` on each changed file and on its backup gives the same hits in our own sentences before and after, in every file (`SERIES-ALIGN-13_work\cw\`); the check script finds no listed word of the brief in the added texts; the listed words in quoted texts are the author's "mass" in msg_611 (quoted whole, as the brief asks) and the id `gr-field-equations` inside two SPEC texts.
- **One file shared with a writer (DERIVE-GRAIN-PREMISE.md).** FIX-DERIVE-OPT wrote it at 03:10 to 03:18 (its backup `.before_fix_opt`). This pass read it after that write, wrote at 03:32 with the check that it had not changed since it was read, and found the edit standing at 03:33. If FIX-DERIVE-OPT writes the file again from a reading made before 03:32, this pass's three changes there would be lost: the check script's row 4 tells.


## 0. No watering down (rule 9 of the physics instructions)

- **Weakened: nothing.** No result on file is written weaker than before. C13-1 brings the author's sentence back whole; C13-6 corrects where results are cited, with no result changed; C13-8 (ii) adds notes beside statements that stay as they were; C13-2, C13-5, C13-7 and C13-8 (i) are entries in the next-release list, and nothing published changes.
- **Narrowed, said in so many words:**
  1. C13-8 (ii): where a working file cited msg_611 as naming the time, a note now says, in CHECK-DERIVE-T's words as SERIES-ALIGN-12 placed them, that msg_611 gives that one time must be named, that msg_1397 is the hint that names the free observers' shared time, that this phrase names more than one time, and that the onset observations decide. This narrows what a hint is cited as carrying; no result rests on it as a premise (DERIVE-T keeps T-NAME "as the hint's reading; never as a premise of a result"), and the hint stands (msg_1397). The premise of general relativity it touches, the relativity of simultaneity, keeps the burden (CHECK-DERIVE-T 5.5); nothing here moves it. In PAST_ZERO the note also says that "A's time carried inward", given there as the author's words, is the session's.
  2. In the release texts for the author (not on any page): C13-2's narrower index line leaves out "every quantity is resolved only to the grain, the least separation in space and time" (wider than its carriers: SPEC H6) and puts what is shown (Theorem 4.4) in place of the first clause, which restates msg_1399, a hint; FOR_CHRIS 12.4 item 12 says so in so many words, and the author's words stay quoted whole. NR-7 narrows NU-10 to the class its carrier holds (where f = 0). N1's three more places are narrowed as the check's twenty-one are, to readings in one make, with readings that compare different makes on ONE-RATE; nothing shown for readings in one make is removed. The titles (NR-2, N4) are with the author.
- **A published WATERING DOWN, entered for the next release (C13-5, NR-8):** Document 10's NU-3 and its B.2 row say "not yet understood" of the area radius on the rulers, while the change of the rulers between observers is on file ((R-c); the bridge for every rulers h), against the author's msg_1228 ("We already showed this, it's just f dot dr."). Where: the published Document 10 (v2.24.0). Why it is weaker: the page withholds a result on file. The replacement (the SPEC's NR-8): write exactly what is not on file, the platforms' own rods h for an arrangement that is not round, as a derivation task by the author's method. The SPEC names no premise of general relativity for this line, and none is named here. FOR_CHRIS 12.4 item 13 tells the author in so many words.
- **Strengthened or widened here:** C13-1 (the author's whole sentence, the comparison frame named); NR-1, NR-3, NR-4, NR-6 and NR-8 (published lines weaker than the file, each brought up to it at the next edition); N5, N8 (with msg_629, msg_631 and msg_969 quoted exactly), N9 and N10; N1 (24 printed places, not 21).
- **C13-1, said in so many words:** the cut form of msg_137 changed the meaning: it widened it (any other observer's frame, where the author compares with one frame "which is constant throughout the thought experiment", which his msg_139 names "far observer's frame"). What was claimed from it: 4.7 reads it against the observer at infinite distance, HINT, not load bearing. That reading is the full sentence's, so it stands; nothing rested on the wider form.
- **C13-6, one addition beside the SPEC's correction:** P10's carrier is Document 6's 3.3 (vi) (F6.18, the energy factors e = γ·f), as the SPEC names it; the note adds that the constancy of e = γ·f along every free path, for an arrangement every part of which is still, is Document 6's 3.3 (iv) (F6.8), which P10's "DERIVED for still arrangements" also uses (Document 6's visible text, lines 676 to 694). Not weaker: a second carrier named.


## 1. Every change, with its file, its line and the exact old and new text

Line numbers are those of the files as written at 03:32. A state sentence is appended to the file's state line; HANDOFF's four lines are appended at its end, under the heading "### Next-release list (SERIES-ALIGN-11)".

### 1. `TR\docs\object-granularity\derive\DERIVE-GRAIN-PREMISE.md`, line 30, C13-1, section 1: msg_137 quoted whole, with the note

Old:

````text
"We'll show that planks constant is constant in this frame of reference, but get's more and more granular compared to someone else's frame of reference"; and "the photon will see growing granularity until it's impossible to make a single observation."
````

New:

````text
"We'll show that planks constant is constant in this frame of reference, but get's more and more granular compared to someone else's frame of reference which is constant throughout the thought experiment."; and "the photon will see growing granularity until it's impossible to make a single observation." *[SERIES-ALIGN-13 (queue C13-1; SPEC granularity-the-grain, H8): msg_137's sentence quoted whole from the archive; before this pass the quotation ended at "someone else's frame of reference". The second quotation is msg_139's, of the same day. The shortened form changed the meaning: it widened it. Cut there, the comparison could be with any other observer's frame; his sentence compares with one frame, "which is constant throughout the thought experiment", and his msg_139 names that frame: to the session's question "Is the constant one A's frame, or the far observer's frame?", which he repeats before answering, the author (17 November 2026, msg_139): "far observer's frame". What was claimed from the quotation: 4.7 reads it against the observer at infinite distance, the frame msg_139 names, as "the form of the author's 17 November words", HINT, not load bearing. That reading is the full sentence's reading, so it stands as it was; nothing rested on the wider form, and nothing is weakened (item 9 of the physics instructions).]*
````

### 2. `TR\docs\object-granularity\derive\DERIVE-GRAIN-PREMISE.md`, line 137, C13-1, 4.7: msg_137 quoted to the end of its sentence

Old:

````text
("more and more granular compared to someone else's frame of reference"), HINT, not load bearing.
````

New:

````text
("more and more granular compared to someone else's frame of reference which is constant throughout the thought experiment", msg_137, whole in section 1), HINT, not load bearing. *[SERIES-ALIGN-13 (queue C13-1): quoted to the end of his sentence; the note beside msg_137 in section 1 says what the cut changed and that this reading stands.]*
````

### 3. `TR\docs\object-granularity\derive\DERIVE-GRAIN-PREMISE.md`, line 5, state sentence

Old: none.

New:

````text
**Changed Sun 6 Dec 2026, 03:32 PST (by `date`)** by SERIES-ALIGN-13 (`reviews\SERIES-ALIGN-13.md`): C13-1 (msg_137 quoted whole from the archive in section 1 and in 4.7, with a note in section 1 on what the shortened form changed and what stands; nothing else changed). The state before this pass is `DERIVE-GRAIN-PREMISE.md.before_align13` beside this file. Nothing derived; no build.
````

### 4. `TR\docs\cosmo-registered-edge\SPEC.md`, line 56, C13-6, R3.3's hypotheses: P10's carrier

Old:

````text
(BRIDGE C2; Document 10, 3.3 (vi))
````

New:

````text
(BRIDGE C2; Document 6, 3.3 (vi)) *[SERIES-ALIGN-13 (queue C13-6; SPEC gr-doc10-causal-boundary, "For the controlling session", item 3: the folder `GR\doc10` is Document 11): this was "Document 10, 3.3 (vi)". The energy factors e = γ·f of any observers are Document 6's 3.3 (vi) (F6.18); that e = γ·f is the same at every point of every free path, for an arrangement every part of which is still, is Document 6's 3.3 (iv) (F6.8).]*
````

### 5. `TR\docs\cosmo-registered-edge\SPEC.md`, line 56, C13-6, R3.3: the factor between members

Old:

````text
Document 10's Γ = e_(k−1)/e_k (T6.2)
````

New:

````text
Document 11's Γ = e_(k−1)/e_k (BEYOND T6.2) *[SERIES-ALIGN-13 (queue C13-6; SPEC gr-doc10-causal-boundary, "For the controlling session", item 3: the folder `GR\doc10` is Document 11): this was "Document 10's ... (T6.2)". T6.2 is in `GR\doc10\derive\BEYOND_GENERAL.md`, Document 11's working derivation; Document 11 publishes it as 3.8.]*
````

### 6. `TR\docs\cosmo-registered-edge\SPEC.md`, line 60, C13-6, the depth on the own clock: (R)

Old:

````text
(Document 10, T6.1, the transitive argument made explicit)
````

New:

````text
(Document 11's derivation, BEYOND T6.1, the transitive argument made explicit) *[SERIES-ALIGN-13 (queue C13-6; SPEC gr-doc10-causal-boundary, "For the controlling session", item 3: the folder `GR\doc10` is Document 11): this was "Document 10, T6.1". T6.1 is in `GR\doc10\derive\BEYOND_GENERAL.md`, Document 11's working derivation.]*
````

### 7. `TR\docs\cosmo-registered-edge\SPEC.md`, line 3, state sentence

Old: none.

New:

````text
**Changed Sun 6 Dec 2026, 03:32 PST (by `date`)** by SERIES-ALIGN-13 (`reviews\SERIES-ALIGN-13.md`): C13-6 (three citations of "Document 10" corrected as SPEC gr-doc10-causal-boundary names them: Document 6's 3.3 (vi), Document 11's T6.2 and Document 11's T6.1; a note beside each; nothing else changed). The state before this pass is `SPEC.before_align13.md` beside this file. Nothing derived; no build.
````

### 8. `TR\docs\cosmo-earliest-registered\SPEC.md`, line 66, C13-6, the depth on the own clock: (R)

Old:

````text
(Document 10, T6.1, the transitive argument made explicit)
````

New:

````text
(Document 11's derivation, BEYOND T6.1, the transitive argument made explicit) *[SERIES-ALIGN-13 (queue C13-6; SPEC gr-doc10-causal-boundary, "For the controlling session", item 3: the folder `GR\doc10` is Document 11): this was "Document 10, T6.1". T6.1 is in `GR\doc10\derive\BEYOND_GENERAL.md`, Document 11's working derivation.]*
````

### 9. `TR\docs\cosmo-earliest-registered\SPEC.md`, line 3, state sentence

Old: none.

New:

````text
**Changed Sun 6 Dec 2026, 03:32 PST (by `date`)** by SERIES-ALIGN-13 (`reviews\SERIES-ALIGN-13.md`): C13-6 (one citation of "Document 10" corrected as SPEC gr-doc10-causal-boundary names it: Document 11's T6.1; a note beside it; nothing else changed). The state before this pass is `SPEC.before_align13.md` beside this file. Nothing derived; no build.
````

### 10. `GR\doc5\derive\ATONCE_GENERAL.md`, line 52, C13-8 (ii), section 1: "The time" (full note)

Old:

````text
HINT, his conditional yes of msg_611; a hypothesis of every statement below (section 10, row "The time").
````

New:

````text
HINT, his conditional yes of msg_611; a hypothesis of every statement below (section 10, row "The time"). *[SERIES-ALIGN-13 (queue C13-8 (ii)), the correction of CHECK-DERIVE-T (5.3, 5.6; section 10, items 1 and 2), as SERIES-ALIGN-12 placed it (queue C12-4): msg_611 gives that one time must be named. The author (25 November 2026, msg_611), answering the session's three questions, the third being "at once in whose time (the time that the frames with no force share, which is A's time carried inward)" (the session's words): "I think the two points above agree with both (a) my premise as stated above, and (b) conservation of mass energy. (3) follows naturally from (1) and (2). If that is correct, then the answer to all three of them is yes." The mathematics shows that (1) and (2) need one named time, and do not say which (DERIVE-T, DT-3 and DT-5): so his condition holds for "one moment exists" and not for "it is the time the frames with no force share". His later word names that time and stands as the hint (HINT T-NAME): the author (5 December 2026, msg_1397), answering whether a free observer reads the amount against the free observers' shared time (the session's question): "1. Yes, because it seems like this is what I previously said." and "2. Do you see a path to it workig in the general form with the rulers allowed to change and items 1 and 3 settled?" The phrase "the free observers' shared time" names more than one time: the observers that fall freely from rest at infinite distance and those that rise freely and come to rest there both keep the clock of infinite distance, and their moments tilt opposite ways wherever the integral of f · dr from infinite distance is not zero. Which family, if any, carries the moment is what the onset observations decide (DERIVE-T, DT-10 (f)).]*
````

### 11. `GR\doc5\derive\ATONCE_GENERAL.md`, line 332, C13-8 (ii), section 6, the premise table: the time

Old:

````text
| HINT (msg_611, conditional) | everywhere |
````

New:

````text
| HINT (msg_611, conditional) *[SERIES-ALIGN-13 (queue C13-8 (ii)), from CHECK-DERIVE-T: msg_611 gives that one time must be named; msg_1397 is the hint that names the free observers' shared time; that phrase names more than one time (the observers that fall freely from rest at infinite distance, and those that rise freely and come to rest there); the onset observations decide which, if any (the note in section 1, beside "The time").]* | everywhere |
````

### 12. `GR\doc5\derive\ATONCE_GENERAL.md`, line 369, C13-8 (ii), section 8: "at once" apart from an observer

Old:

````text
Every statement here is in the named time (msg_611, conditional);
````

New:

````text
Every statement here is in the named time (msg_611, conditional) *[SERIES-ALIGN-13 (queue C13-8 (ii)), from CHECK-DERIVE-T: msg_611 gives that one time must be named; msg_1397 is the hint that names the free observers' shared time; that phrase names more than one time (the observers that fall freely from rest at infinite distance, and those that rise freely and come to rest there); the onset observations decide which, if any (the note in section 1, beside "The time").]*;
````

### 13. `GR\doc5\derive\ATONCE_GENERAL.md`, line 411, C13-8 (ii), section 10, the hypotheses: the time

Old:

````text
the time says which "at once" is shown | HINT (msg_611, conditional) |
````

New:

````text
the time says which "at once" is shown | HINT (msg_611, conditional) *[SERIES-ALIGN-13 (queue C13-8 (ii)), from CHECK-DERIVE-T: msg_611 gives that one time must be named; msg_1397 is the hint that names the free observers' shared time; that phrase names more than one time (the observers that fall freely from rest at infinite distance, and those that rise freely and come to rest there); the onset observations decide which, if any (the note in section 1, beside "The time").]* |
````

### 14. `GR\doc5\derive\ATONCE_GENERAL.md`, line 1, state sentence

Old: none.

New:

````text
**Changed Sun 6 Dec 2026, 03:32 PST (by `date`)** by SERIES-ALIGN-13 (`theory_repo\reviews\SERIES-ALIGN-13.md`): C13-8 (ii) (CHECK-DERIVE-T's correction on msg_611 placed beside each statement here that cites msg_611 as naming the time: in full in section 1, in short in sections 6, 8 and 10; the reading copy `ATONCE_GENERAL.html` the same; nothing else changed). The state before this pass is `ATONCE_GENERAL.md.before_align13` beside this file. Nothing derived; no build.
````

### 15. `GR\doc5\derive\ATONCE_GENERAL.html`, line 58, C13-8 (ii), reading copy, section 1: "The time" (full note)

Old:

````text
HINT, his conditional yes of msg_611; a hypothesis of every statement below (section 10, row "The time").
````

New:

````text
HINT, his conditional yes of msg_611; a hypothesis of every statement below (section 10, row "The time"). <i>[SERIES-ALIGN-13 (queue C13-8 (ii)), the correction of CHECK-DERIVE-T (5.3, 5.6; section 10, items 1 and 2), as SERIES-ALIGN-12 placed it (queue C12-4): msg_611 gives that one time must be named. The author (25 November 2026, msg_611), answering the session's three questions, the third being "at once in whose time (the time that the frames with no force share, which is A's time carried inward)" (the session's words): "I think the two points above agree with both (a) my premise as stated above, and (b) conservation of mass energy. (3) follows naturally from (1) and (2). If that is correct, then the answer to all three of them is yes." The mathematics shows that (1) and (2) need one named time, and do not say which (DERIVE-T, DT-3 and DT-5): so his condition holds for "one moment exists" and not for "it is the time the frames with no force share". His later word names that time and stands as the hint (HINT T-NAME): the author (5 December 2026, msg_1397), answering whether a free observer reads the amount against the free observers' shared time (the session's question): "1. Yes, because it seems like this is what I previously said." and "2. Do you see a path to it workig in the general form with the rulers allowed to change and items 1 and 3 settled?" The phrase "the free observers' shared time" names more than one time: the observers that fall freely from rest at infinite distance and those that rise freely and come to rest there both keep the clock of infinite distance, and their moments tilt opposite ways wherever the integral of f · dr from infinite distance is not zero. Which family, if any, carries the moment is what the onset observations decide (DERIVE-T, DT-10 (f)).]</i>
````

### 16. `GR\doc5\derive\ATONCE_GENERAL.html`, line 210, C13-8 (ii), reading copy, section 6, the premise table: the time

Old:

````text
<td>HINT (msg_611, conditional)</td><td>everywhere</td>
````

New:

````text
<td>HINT (msg_611, conditional) <i>[SERIES-ALIGN-13 (queue C13-8 (ii)), from CHECK-DERIVE-T: msg_611 gives that one time must be named; msg_1397 is the hint that names the free observers' shared time; that phrase names more than one time (the observers that fall freely from rest at infinite distance, and those that rise freely and come to rest there); the onset observations decide which, if any (the note in section 1, beside "The time").]</i></td><td>everywhere</td>
````

### 17. `GR\doc5\derive\ATONCE_GENERAL.html`, line 244, C13-8 (ii), reading copy, section 8: "at once" apart from an observer

Old:

````text
Every statement here is in the named time (msg_611, conditional);
````

New:

````text
Every statement here is in the named time (msg_611, conditional) <i>[SERIES-ALIGN-13 (queue C13-8 (ii)), from CHECK-DERIVE-T: msg_611 gives that one time must be named; msg_1397 is the hint that names the free observers' shared time; that phrase names more than one time (the observers that fall freely from rest at infinite distance, and those that rise freely and come to rest there); the onset observations decide which, if any (the note in section 1, beside "The time").]</i>;
````

### 18. `GR\doc5\derive\ATONCE_GENERAL.html`, line 281, C13-8 (ii), reading copy, section 10, the hypotheses: the time

Old:

````text
the time says which "at once" is shown</td><td>HINT (msg_611, conditional)</td></tr>
````

New:

````text
the time says which "at once" is shown</td><td>HINT (msg_611, conditional) <i>[SERIES-ALIGN-13 (queue C13-8 (ii)), from CHECK-DERIVE-T: msg_611 gives that one time must be named; msg_1397 is the hint that names the free observers' shared time; that phrase names more than one time (the observers that fall freely from rest at infinite distance, and those that rise freely and come to rest there); the onset observations decide which, if any (the note in section 1, beside "The time").]</i></td></tr>
````

### 19. `GR\doc5\derive\ATONCE_GENERAL.html`, line 27, state sentence (reading copy)

Old:

````text
No Lean file, no page and no other document changed; no Lean build.</p>
````

New:

````text
No Lean file, no page and no other document changed; no Lean build. <b>Changed Sun 6 Dec 2026, 03:32 PST (by <code>date</code>)</b> by SERIES-ALIGN-13 (<code>theory_repo\reviews\SERIES-ALIGN-13.md</code>): C13-8 (ii) (CHECK-DERIVE-T's correction on msg_611 placed beside each statement here that cites msg_611 as naming the time, as in <code>ATONCE_GENERAL.md</code>; nothing else changed). The state before this pass is <code>ATONCE_GENERAL.before_align13.html</code> beside this file. Nothing derived; no build.</p>
````

### 20. `GR\doc5\derive\ATONCE_SUPPLEMENT.md`, line 11, C13-8 (ii), section 0, item 1: the time (full note)

Old:

````text
(HINT, msg_611), every result of AG and of this file is in that time, and no open set of other linear times keeps the parts' own momenta.
````

New:

````text
(HINT, msg_611), every result of AG and of this file is in that time, and no open set of other linear times keeps the parts' own momenta. *[SERIES-ALIGN-13 (queue C13-8 (ii)), the correction of CHECK-DERIVE-T (5.3, 5.6; section 10, items 1 and 2), as SERIES-ALIGN-12 placed it (queue C12-4): msg_611 gives that one time must be named. The author (25 November 2026, msg_611), answering the session's three questions, the third being "at once in whose time (the time that the frames with no force share, which is A's time carried inward)" (the session's words): "I think the two points above agree with both (a) my premise as stated above, and (b) conservation of mass energy. (3) follows naturally from (1) and (2). If that is correct, then the answer to all three of them is yes." The mathematics shows that (1) and (2) need one named time, and do not say which (DERIVE-T, DT-3 and DT-5): so his condition holds for "one moment exists" and not for "it is the time the frames with no force share". His later word names that time and stands as the hint (HINT T-NAME): the author (5 December 2026, msg_1397), answering whether a free observer reads the amount against the free observers' shared time (the session's question): "1. Yes, because it seems like this is what I previously said." and "2. Do you see a path to it workig in the general form with the rulers allowed to change and items 1 and 3 settled?" The phrase "the free observers' shared time" names more than one time: the observers that fall freely from rest at infinite distance and those that rise freely and come to rest there both keep the clock of infinite distance, and their moments tilt opposite ways wherever the integral of f · dr from infinite distance is not zero. Which family, if any, carries the moment is what the onset observations decide (DERIVE-T, DT-10 (f)).]*
````

### 21. `GR\doc5\derive\ATONCE_SUPPLEMENT.md`, line 80, C13-8 (ii), 3.1, the hypothesis H_T

Old:

````text
A's time carried inward: HINT, msg_611, conditional; a HYPOTHESIS of every statement of AG and of this file other than T and T3)
````

New:

````text
A's time carried inward: HINT, msg_611, conditional; a HYPOTHESIS of every statement of AG and of this file other than T and T3) *[SERIES-ALIGN-13 (queue C13-8 (ii)), from CHECK-DERIVE-T: msg_611 gives that one time must be named; msg_1397 is the hint that names the free observers' shared time; that phrase names more than one time (the observers that fall freely from rest at infinite distance, and those that rise freely and come to rest there); the onset observations decide which, if any (the note in section 0, item 1).]*
````

### 22. `GR\doc5\derive\ATONCE_SUPPLEMENT.md`, line 217, C13-8 (ii), section 6, W-1 (the moment)

Old:

````text
and the conservation laws alone do not name it (Corollary T3)".
````

New:

````text
and the conservation laws alone do not name it (Corollary T3)". *[SERIES-ALIGN-13 (queue C13-8 (ii)), from CHECK-DERIVE-T: msg_611 gives that one time must be named; msg_1397 is the hint that names the free observers' shared time; that phrase names more than one time (the observers that fall freely from rest at infinite distance, and those that rise freely and come to rest there); the onset observations decide which, if any (the note in section 0, item 1).]*
````

### 23. `GR\doc5\derive\ATONCE_SUPPLEMENT.md`, line 281, C13-8 (ii), section 8, the premise table: H_T

Old:

````text
| HINT (msg_611, conditional) | every statement of AG and here but T, T3 |
````

New:

````text
| HINT (msg_611, conditional) *[SERIES-ALIGN-13 (queue C13-8 (ii)), from CHECK-DERIVE-T: msg_611 gives that one time must be named; msg_1397 is the hint that names the free observers' shared time; that phrase names more than one time (the observers that fall freely from rest at infinite distance, and those that rise freely and come to rest there); the onset observations decide which, if any (the note in section 0, item 1).]* | every statement of AG and here but T, T3 |
````

### 24. `GR\doc5\derive\ATONCE_SUPPLEMENT.md`, line 333, C13-8 (ii), section 12, for the author: the time

Old:

````text
Your yes of 25 November (msg_611) names it as the time the observers in free motion share; here that stands as a hypothesis of every statement.
````

New:

````text
Your yes of 25 November (msg_611) names it as the time the observers in free motion share; here that stands as a hypothesis of every statement. *[SERIES-ALIGN-13 (queue C13-8 (ii)), from CHECK-DERIVE-T: msg_611 gives that one time must be named; msg_1397 is the hint that names the free observers' shared time; that phrase names more than one time (the observers that fall freely from rest at infinite distance, and those that rise freely and come to rest there); the onset observations decide which, if any (the note in section 0, item 1).]*
````

### 25. `GR\doc5\derive\ATONCE_SUPPLEMENT.md`, line 1, state sentence

Old: none.

New:

````text
**Changed Sun 6 Dec 2026, 03:32 PST (by `date`)** by SERIES-ALIGN-13 (`theory_repo\reviews\SERIES-ALIGN-13.md`): C13-8 (ii) (CHECK-DERIVE-T's correction on msg_611 placed beside each statement here that cites msg_611 as naming the time: in full in section 0, item 1, in short in 3.1 and sections 6, 8 and 12; nothing else changed). The state before this pass is `ATONCE_SUPPLEMENT.md.before_align13` beside this file. Nothing derived; no build.
````

### 26. `GR\doc10\derive\PAST_ZERO.md`, line 120, C13-8 (ii), PZ-4: the premises (full note, with the session's words named)

Old:

````text
the author's "A's time carried inward" (msg_611) and his "1. Yes" (msg_1397), HINT; it is T for the family with e_C = 1.
````

New:

````text
the author's "A's time carried inward" (msg_611) and his "1. Yes" (msg_1397), HINT; it is T for the family with e_C = 1. *[SERIES-ALIGN-13 (queue C13-8 (ii)), the correction of CHECK-DERIVE-T (5.3, 5.6; section 10, items 1 and 2), as SERIES-ALIGN-12 placed it (queue C12-4): msg_611 gives that one time must be named. The author (25 November 2026, msg_611), answering the session's three questions, the third being "at once in whose time (the time that the frames with no force share, which is A's time carried inward)" (the session's words): "I think the two points above agree with both (a) my premise as stated above, and (b) conservation of mass energy. (3) follows naturally from (1) and (2). If that is correct, then the answer to all three of them is yes." The mathematics shows that (1) and (2) need one named time, and do not say which (DERIVE-T, DT-3 and DT-5): so his condition holds for "one moment exists" and not for "it is the time the frames with no force share". His later word names that time and stands as the hint (HINT T-NAME): the author (5 December 2026, msg_1397), answering whether a free observer reads the amount against the free observers' shared time (the session's question): "1. Yes, because it seems like this is what I previously said." and "2. Do you see a path to it workig in the general form with the rulers allowed to change and items 1 and 3 settled?" The phrase "the free observers' shared time" names more than one time: the observers that fall freely from rest at infinite distance and those that rise freely and come to rest there both keep the clock of infinite distance, and their moments tilt opposite ways wherever the integral of f · dr from infinite distance is not zero. Which family, if any, carries the moment is what the onset observations decide (DERIVE-T, DT-10 (f)). Here "A's time carried inward", given above as the author's words, is the session's, in its question (3).]*
````

### 27. `GR\doc10\derive\PAST_ZERO.md`, line 341, C13-8 (ii), section 4, the premise table: P11

Old:

````text
| HINT (msg_611, msg_1397), for the family with e_C = 1 | PZ-4 |
````

New:

````text
| HINT (msg_611, msg_1397), for the family with e_C = 1 *[SERIES-ALIGN-13 (queue C13-8 (ii)), from CHECK-DERIVE-T: msg_611 gives that one time must be named; msg_1397 is the hint that names the free observers' shared time; that phrase names more than one time (the observers that fall freely from rest at infinite distance, and those that rise freely and come to rest there); the onset observations decide which, if any (the note in PZ-4, beside "Premises").]* | PZ-4 |
````

### 28. `GR\doc10\derive\PAST_ZERO.md`, line 3, state sentence

Old: none.

New:

````text
**Changed Sun 6 Dec 2026, 03:32 PST (by `date`)** by SERIES-ALIGN-13 (`theory_repo\reviews\SERIES-ALIGN-13.md`): C13-8 (ii) (CHECK-DERIVE-T's correction on msg_611 placed beside each statement here that cites msg_611 as naming the time: in full in PZ-4, in short in the premise table; nothing else changed). The state before this pass is `PAST_ZERO.md.before_align13` beside this file. Nothing derived; no build.
````

### 29. `GR\HANDOFF.md`, line 1409, C13-2, the next-release line

Old: none.

New:

````text
03:32 PST (6 Dec, by date), SERIES-ALIGN-13, queue C13-2 (nothing published changes here; it needs the author's yes; FOR_CHRIS 12.4 item 12 carries the same text): the index line of `granularity-the-grain` (item 34 of the index: `TR\register.json`, `TR\README.md` line 80, and the public index, the README of the repository A-Theory-of-Geometry-granularity-and-collapse, line 80), printed: "**The grain.** The universe is granular, and the mathematics breaks if it is done over a continuous universe: every quantity is resolved only to the grain, the least separation in space and time. *To be written.*"; wider than its carriers at "every quantity" (SPEC-granularity-the-grain H6, word for word up to the line it offers: **H6. The index line** (`register.json`, management's text after msg_1400): "every quantity is resolved only to the grain, the least separation in space and time" is wider than the carriers at "every quantity": carried for configurations of one pattern that differ by a displacement (U-ii, U-iii) and for the waves of a space with an action floor (U-iv); a quantity carried by several patterns needs PROD-OV (3.3 (i)); and "the least separation" is a floor of separations, each observer's own. Its first clause is the author's msg_1399, a HINT; what is shown is Theorem 4.4 and the settings of 3.5.); the exact narrower line H6 offers: "The grain. A continuous universe is impossible: no pattern of finite positive action has distinguishable configurations at every separation, and with the standing-wave axiom each observer's class keeps one floor in time and in space and time. To be written."; said in so many words: the narrower line leaves out "every quantity is resolved only to the grain, the least separation in space and time", which is wider than the carriers, and puts what is shown, Theorem 4.4 with the settings of 3.5, in place of the first clause, which restates the author's msg_1399, a hint; his words stay in the SPEC as the hint, quoted whole; marked: the index's ids are the author's outline and are never merged or removed; only the line's words change, on his yes.
````

### 30. `GR\HANDOFF.md`, line 1410, C13-5, the next-release line

Old: none.

New:

````text
03:32 PST (6 Dec, by date), SERIES-ALIGN-13, queue C13-5 (Document 10, "One Causal Boundary for Every Observer Holds Exactly Where the Integral of f · dr Between Them Is Zero", v2.24.0; nothing published changes here; each entry needs the author's yes; from SPEC-gr-doc10-causal-boundary's next-release list, each word for word; FOR_CHRIS 12.4 item 13 carries the same texts): **NR-1 (K)** "Lean proof built, not yet public" (34 places) and "Lean instance built, not yet public" (17 places), with Appendix C's "22 cards": the files are public since v2.24.0 (lean-proofs 9d988ef, tag `gr-site-v2.24.0`), and the page's own links point there. Change each pill to PROVED with its review (REV-14; REV-15) and add the cards of `Merge.lean` and `OwnSurfaces.lean` to Appendix C (RELEASE-PREP-V2240, decision D2: left for the next rebuild). · **NR-2 (W)** The title (F.2): three readings wider than the carrier; the final proposal is with the author (block 14). (the narrower title with the author: "One Causal Boundary for Every Observer Holds Exactly Where the Integral of f · dr Between Every Two of Them Is Zero; Each Observer Has Its Own") · **NR-3 (K)** 3.5 (iii) "None of the quantities on file lacks a value there" and NU-2 "None is on file": since 5 December, for the round class, the share of P's one-number calculation is zero exactly on P's own surface (T1.5) and its time has no bound there (the check's step); Document 11's NU-9 and al-1 carry the reading with its label. Change to the exact state: on file in the round class (SPECIFIC, flagged), with the reading P17 (UNTRACED); for an arbitrary distribution not yet understood (O1). · **NR-4 (K)** 3.5 (ii), NU-1 and B.2's NU-1 row: add that the overlap route, with the total overlap, gives both surfaces exactly (OE-3; W7), so msg_1407 (B) holds for both, and OE-4's exact condition for the two to be one surface, with msg_43's case; quote msg_1406 and msg_1407 there. · **NR-6 (K)** "proof to come with "Conservation Requires That Changes Are Instantaneous"" (3 places: 3.1's line "At every moment", 3.6's class, NU-9) and "to come with Document 5" (3.6's hypothesis table): Document 5 is published and carries the moment (Theorem T, a HINT hypothesis) and f at a moment (Corollary A3, on Theorem A's hypotheses), as Document 6, 3.6 (d) now says. Change to Document 6's wording; what stays to come: how a causal boundary changes as the observer and the energy move, and a quantum on its way while the arrangement changes (a8). · **NR-7 (W, in one reading)** NU-10 "Places where no observer can be on a platform": carried where f = 0 and 𝓜_inside > 0 (law (T), 3.4 (iii)). Where F < 0, the value f = ±i√(−F) for an observer on a platform there is representable (FREEZE-GEO-DEFS C6; GEO line 0.9, CB-6), and the page states nothing there. Write the class: where f = 0; and say that where F < 0 nothing is stated. · A PUBLISHED WATERING DOWN (item 9 of the physics instructions): **NR-8 (K, against msg_1228)** NU-3 and its B.2 row say "not yet understood" of the area radius on the rulers: the change of the rulers between observers is on file ((R-c); the bridge for every rulers h). Write exactly what is not on file, the platforms' own rods h for an arrangement that is not round, as a derivation task by the author's method (THEORY_COMMON 2a; `gr-field-equations` CU1). The author (3 December 2026): "We already showed this, it's just f dot dr." · not entered (not in the queue): NR-5, NR-9, NR-10.
````

### 31. `GR\HANDOFF.md`, line 1411, C13-7, the next-release line

Old: none.

New:

````text
03:32 PST (6 Dec, by date), SERIES-ALIGN-13, queue C13-7 (Document 11, v2.26.0; nothing published changes here; each entry needs the author's yes; from SPEC-gr-doc11-beyond's next-release list, each word for word; FOR_CHRIS 12.4 item 2 (24 printed places, the three more places) and item 14 carry the same texts; this takes the place of "twenty-one printed places" in the SERIES-ALIGN-12 line above): **N1 · F2, the release texts** (CHECK-PUBLISHED-F1-F2 5.7; HTML lines of the published page): [own] (632; 1265 in short); P5 (1432) as two rows, P5 and P5′; 3.7's hypothesis table (895) as two rows; 3.3 (iii) (719) and its carrier (721); 3.7 (i) (869) and its carrier (870); the 3.7 line of the claim box (328) and of both index pages (421); the "marks" sentences (541, 620, 883, 1412, 1497, 1513, where the item moves out of "Shown with no hypothesis past Z"); Requires (342); the chain (1118). With a1: 878 and 1170, and, **new**, the claim box's words (318) and the card at both index addresses (410). Said in so many words: each is narrowed to readings in one make, with readings that compare different makes stated on ONE-RATE; nothing shown for readings in one make is removed. (T.2 item 1: three places the check did not list carry the same sentence, "No reading of B's own instruments marks any surface it passes": the claim box's words (Document 11, HTML line 318) and the main page's card at both addresses (`GR-conservation-law-definition/index.html` and the series `index.html`, line 410 each). So 24 printed places, not 21.) · **N2 · Weaker than the mathematics:** 3.7's "Without it: no own reading to compare between places" (895): without ONE-RATE, readings in one make compare by definition, and cross-make readings compare by exp(∫(w_k − w_inst)·dr/C²) between places of platforms, with no jump there (the check 5.6). · **N5 · Weaker than the facts:** "Lean proof built, not yet public" (313 places of the visible text) and "Lean instance built, not yet public" (22); Section 5's two "not yet public" rows and their plan, its physics-proof line ("until they are public"), B.2's Lean rows; every file is public (`gr-site-v2.25.0`, `gr-site-v2.26.0`). Held (d1); FOR_CHRIS v2.25.0 and v2.26.0 entries. · **N8 · Weaker than the files:** 7.4, al-7 on "The reason is one of our premises." does not quote msg_631 or msg_969 (a4). (the author (25 November 2026, msg_629): "The reason is one of our premises."; the author (25 November 2026, msg_631): "A. Also, this premise is a direct consequence of conservation laws. We've already proved this."; the author (1 December 2026, msg_969): "The causal boundary is a function of a frame of reference. If a particle's frame of reference changes, so does the causal boundary.") · **N4 · Wider in one reading:** the kicker "Beyond an Observer's Causal Boundary" (F.2); his words (msg_1283), listed. · **N6 · A worked example where the gate asks a class:** "an object in free motion can reach its own surface" (2.7, 3.7 (ii), (iv), A.7, 7.4, B.1) rests on Worked Example I, I.7 (a3, c5); al-2's "finite wherever f > 0 there (Worked Example I, I.5)" has its general carrier in 3.2 (a citation). (not a release edit: its general derivation is the SPEC's list (a), a3) · **N9 · Stale holders:** the stubs "proof to come with "Conservation Requires That Changes Are Instantaneous"" (NU-2, NU-8, NU-10, NU-11; 7.5): Document 5 is published and does not carry them; holder now `gr-field-equations` CO3 or Document 5. Held (d1). · **N10 · Citations:** F11.16 cites `inward_path` (REVIEW PENDING) where round five's `inward_path_sharp` (PROVED) stands beside it; Section 5's "the items NU-3 to NU-14 of 7.3" leaves out NU-15. Held (d1). · not entered (not in the queue): N3, N7, N11.
````

### 32. `GR\HANDOFF.md`, line 1412, C13-8 (i), the next-release line

Old: none.

New:

````text
03:32 PST (6 Dec, by date), SERIES-ALIGN-13, queue C13-8 (i) (published places that cite msg_611 as naming the time; nothing published changes here; each needs the author's yes; FOR_CHRIS 12.4 item 15 carries the same text; the text to set beside each: "msg_611 gives that one time must be named; msg_1397 is the hint that names the free observers' shared time; that phrase names more than one time (the observers that fall freely from rest at infinite distance, and those that rise freely and come to rest there); the onset observations decide which, if any."): Document 5, 3.1 (vi) (page line 706, site and local copy; part `doc5\parts\p05a_s3.html`): "Label HINT (the author's conditional yes, (v)); a HYPOTHESIS of every statement other than Theorem T and T3.", with its (v) (line 702); the public Lean (lean-proofs, tag `gr-site-v2.26.0`, `general-relativity/Proofs/General/`), docstrings, with the next Lean writer: `AtOnce.lean` line 142, `PastZero2.lean` line 1249 (it also gives "A's time carried inward", the session's words, as msg_611's), `PastZero3.lean` line 1289.
````

### 33. `GR\FOR_CHRIS_WHEN_HE_RETURNS.md`, line 705, C13-7, 12.4 item 2: 24 printed places

Old:

````text
Twenty-one printed places carry it: nineteen lines of Document 11 and the 3.7 line of each index page.
````

New:

````text
Twenty-four printed places carry it: twenty lines of Document 11 and, on each of the two index pages, the 3.7 line and the main page's card (the check found twenty-one; the SPEC of Document 11 found three more: "Three more places" below; *corrected by SERIES-ALIGN-13 at 03:32*).
````

### 34. `GR\FOR_CHRIS_WHEN_HE_RETURNS.md`, line 712, C13-7, 12.4 item 2: the three more places

Old:

````text
   - **The seven "marks" sentences** (lines 541, 620, 883, 1412, 1497, 1513, and 869 above): "no reading of an object's own instruments in the make that fixes its own units marks any surface it passes; with ONE-RATE, no reading that compares different makes it carries does either (3.7 (i) says what holds without it)". At line 1513 the item moves from "Shown with no hypothesis past Z" to: "shown for readings in one make; for readings that compare different makes, on ONE-RATE".
````

New:

````text
   - **The seven "marks" sentences** (lines 541, 620, 883, 1412, 1497, 1513, and 869 above): "no reading of an object's own instruments in the make that fixes its own units marks any surface it passes; with ONE-RATE, no reading that compares different makes it carries does either (3.7 (i) says what holds without it)". At line 1513 the item moves from "Shown with no hypothesis past Z" to: "shown for readings in one make; for readings that compare different makes, on ONE-RATE".
   - **Three more places** (the SPEC of Document 11, `TR\docs\gr-doc11-beyond\SPEC.md`, T.2 item 1, word for word: "three places the check did not list carry the same sentence, "No reading of B's own instruments marks any surface it passes": the claim box's words (Document 11, HTML line 318) and the main page's card at both addresses (`GR-conservation-law-definition/index.html` and the series `index.html`, line 410 each). So 24 printed places, not 21."): each prints "No reading of B's own instruments marks any surface it passes.", and each is narrowed as the "marks" sentences above are (its N1: "each is narrowed to readings in one make, with readings that compare different makes stated on ONE-RATE; nothing shown for readings in one make is removed"). *Added by SERIES-ALIGN-13 at 03:32.*
````

### 35. `GR\FOR_CHRIS_WHEN_HE_RETURNS.md`, line 727, C13-2, C13-5, C13-7, C13-8 (i), 12.4 items 12 to 15

Old:

````text
11. **The gap list v1.2:** its row on the Clay problems (12.3, item 1) is listed for correction, not yet changed.
````

New:

````text
11. **The gap list v1.2:** its row on the Clay problems (12.3, item 1) is listed for correction, not yet changed.
12. **The index line of "The grain"** (needs your yes; item 34 of the index: `TR\register.json`, `TR\README.md` line 80, and the public index, the README of the repository A-Theory-of-Geometry-granularity-and-collapse, line 80). Printed: "**The grain.** The universe is granular, and the mathematics breaks if it is done over a continuous universe: every quantity is resolved only to the grain, the least separation in space and time. *To be written.*" Its first clause restates your words. The author (5 December 2026, msg_1399): "Remember that the universe is granular. The math will break if we try to do this over a consinious universe." The SPEC of the grain finds the line wider than its carriers at "every quantity" (`TR\docs\granularity-the-grain\SPEC.md`, its H6, word for word up to the line it offers): **H6. The index line** (`register.json`, management's text after msg_1400): "every quantity is resolved only to the grain, the least separation in space and time" is wider than the carriers at "every quantity": carried for configurations of one pattern that differ by a displacement (U-ii, U-iii) and for the waves of a space with an action floor (U-iv); a quantity carried by several patterns needs PROD-OV (3.3 (i)); and "the least separation" is a floor of separations, each observer's own. Its first clause is the author's msg_1399, a HINT; what is shown is Theorem 4.4 and the settings of 3.5.
   - **The narrower line, word for word from the SPEC's H6** ("A line at the carriers' strength, if you want one"): "The grain. A continuous universe is impossible: no pattern of finite positive action has distinguishable configurations at every separation, and with the standing-wave axiom each observer's class keeps one floor in time and in space and time. To be written."
   - *Said in so many words:* the narrower line leaves out "every quantity is resolved only to the grain, the least separation in space and time", which is wider than the carriers, and puts what is shown, Theorem 4.4 with the settings of 3.5, in place of the first clause, which restates your msg_1399, a hint; your words stay in the SPEC as the hint, quoted whole.
   - *Marked:* the index's ids are your outline and are never merged or removed; only the line's words change, and only on your yes. *Added by SERIES-ALIGN-13 at 03:32.*
13. **Document 10, "One Causal Boundary for Every Observer Holds Exactly Where the Integral of f · dr Between Them Is Zero" (v2.24.0): seven published lines weaker (K) or wider (W) than their carriers** (each needs your yes; from the next-release list of its SPEC, `TR\docs\gr-doc10-causal-boundary\SPEC.md`, word for word; *added by SERIES-ALIGN-13 at 03:32*):
   - **NR-1 (K)** "Lean proof built, not yet public" (34 places) and "Lean instance built, not yet public" (17 places), with Appendix C's "22 cards": the files are public since v2.24.0 (lean-proofs 9d988ef, tag `gr-site-v2.24.0`), and the page's own links point there. Change each pill to PROVED with its review (REV-14; REV-15) and add the cards of `Merge.lean` and `OwnSurfaces.lean` to Appendix C (RELEASE-PREP-V2240, decision D2: left for the next rebuild).
   - **NR-2 (W)** The title (F.2): three readings wider than the carrier; the final proposal is with the author (block 14). The narrower title already with you: "One Causal Boundary for Every Observer Holds Exactly Where the Integral of f · dr Between Every Two of Them Is Zero; Each Observer Has Its Own".
   - **NR-3 (K)** 3.5 (iii) "None of the quantities on file lacks a value there" and NU-2 "None is on file": since 5 December, for the round class, the share of P's one-number calculation is zero exactly on P's own surface (T1.5) and its time has no bound there (the check's step); Document 11's NU-9 and al-1 carry the reading with its label. Change to the exact state: on file in the round class (SPECIFIC, flagged), with the reading P17 (UNTRACED); for an arbitrary distribution not yet understood (O1).
   - **NR-4 (K)** 3.5 (ii), NU-1 and B.2's NU-1 row: add that the overlap route, with the total overlap, gives both surfaces exactly (OE-3; W7), so msg_1407 (B) holds for both, and OE-4's exact condition for the two to be one surface, with msg_43's case; quote msg_1406 and msg_1407 there.
   - **NR-6 (K)** "proof to come with "Conservation Requires That Changes Are Instantaneous"" (3 places: 3.1's line "At every moment", 3.6's class, NU-9) and "to come with Document 5" (3.6's hypothesis table): Document 5 is published and carries the moment (Theorem T, a HINT hypothesis) and f at a moment (Corollary A3, on Theorem A's hypotheses), as Document 6, 3.6 (d) now says. Change to Document 6's wording; what stays to come: how a causal boundary changes as the observer and the energy move, and a quantum on its way while the arrangement changes (a8).
   - **NR-7 (W, in one reading)** NU-10 "Places where no observer can be on a platform": carried where f = 0 and 𝓜_inside > 0 (law (T), 3.4 (iii)). Where F < 0, the value f = ±i√(−F) for an observer on a platform there is representable (FREEZE-GEO-DEFS C6; GEO line 0.9, CB-6), and the page states nothing there. Write the class: where f = 0; and say that where F < 0 nothing is stated.
   - **A published WATERING DOWN, in so many words (item 9 of the physics instructions):** the page says "not yet understood" of the rulers where the change of the rulers between observers is on file; that is weaker than the file and than your msg_1228, which the SPEC's text quotes at its end. The SPEC's text: **NR-8 (K, against msg_1228)** NU-3 and its B.2 row say "not yet understood" of the area radius on the rulers: the change of the rulers between observers is on file ((R-c); the bridge for every rulers h). Write exactly what is not on file, the platforms' own rods h for an arrangement that is not round, as a derivation task by the author's method (THEORY_COMMON 2a; `gr-field-equations` CU1). The author (3 December 2026): "We already showed this, it's just f dot dr."
   - Not entered here (not in this pass's queue): NR-5, NR-9 and NR-10, three lines the page is missing (M).
14. **Document 11 (v2.26.0): the rest of its SPEC's next-release list** (each needs your yes; `TR\docs\gr-doc11-beyond\SPEC.md`, N1 to N11, word for word; *added by SERIES-ALIGN-13 at 03:32*):
   - **N1 and N2** belong to item 2 above, which now names 24 printed places (three more than the check found) and carries the "Without it" cell. N1, word for word: **N1 · F2, the release texts** (CHECK-PUBLISHED-F1-F2 5.7; HTML lines of the published page): [own] (632; 1265 in short); P5 (1432) as two rows, P5 and P5′; 3.7's hypothesis table (895) as two rows; 3.3 (iii) (719) and its carrier (721); 3.7 (i) (869) and its carrier (870); the 3.7 line of the claim box (328) and of both index pages (421); the "marks" sentences (541, 620, 883, 1412, 1497, 1513, where the item moves out of "Shown with no hypothesis past Z"); Requires (342); the chain (1118). With a1: 878 and 1170, and, **new**, the claim box's words (318) and the card at both index addresses (410). Said in so many words: each is narrowed to readings in one make, with readings that compare different makes stated on ONE-RATE; nothing shown for readings in one make is removed. N2, word for word: **N2 · Weaker than the mathematics:** 3.7's "Without it: no own reading to compare between places" (895): without ONE-RATE, readings in one make compare by definition, and cross-make readings compare by exp(∫(w_k − w_inst)·dr/C²) between places of platforms, with no jump there (the check 5.6).
   - **N5 · Weaker than the facts:** "Lean proof built, not yet public" (313 places of the visible text) and "Lean instance built, not yet public" (22); Section 5's two "not yet public" rows and their plan, its physics-proof line ("until they are public"), B.2's Lean rows; every file is public (`gr-site-v2.25.0`, `gr-site-v2.26.0`). Held (d1); FOR_CHRIS v2.25.0 and v2.26.0 entries.
   - **N8 · Weaker than the files:** 7.4, al-7 on "The reason is one of our premises." does not quote msg_631 or msg_969 (a4). Your words, each exactly: the author (25 November 2026, msg_629): "The reason is one of our premises."; the author (25 November 2026, msg_631, his answer A to the session's question A or B, A being that the boundary is read by a frame): "A. Also, this premise is a direct consequence of conservation laws. We've already proved this."; the author (1 December 2026, msg_969, after the first line of his message quotes the draft's central result 1, "The causal boundary can be crossed. The photon passes it, using energy gained on the journey out."): "The causal boundary is a function of a frame of reference. If a particle's frame of reference changes, so does the causal boundary." The derivation they call for is a4 of the SPEC (a derivation, not a question).
   - **N4 · Wider in one reading:** the kicker "Beyond an Observer's Causal Boundary" (F.2); his words (msg_1283), listed.
   - **N6 · A worked example where the gate asks a class:** "an object in free motion can reach its own surface" (2.7, 3.7 (ii), (iv), A.7, 7.4, B.1) rests on Worked Example I, I.7 (a3, c5); al-2's "finite wherever f > 0 there (Worked Example I, I.5)" has its general carrier in 3.2 (a citation). Not a release edit: one worked example cannot carry a class (the proof gate, 5a), and the general derivation is the SPEC's list (a), item a3.
   - **N9 · Stale holders:** the stubs "proof to come with "Conservation Requires That Changes Are Instantaneous"" (NU-2, NU-8, NU-10, NU-11; 7.5): Document 5 is published and does not carry them; holder now `gr-field-equations` CO3 or Document 5. Held (d1).
   - **N10 · Citations:** F11.16 cites `inward_path` (REVIEW PENDING) where round five's `inward_path_sharp` (PROVED) stands beside it; Section 5's "the items NU-3 to NU-14 of 7.3" leaves out NU-15. Held (d1).
   - Not entered here (not in this pass's queue): N3 (line 2044, unchecked: a2), N7 (the title, held, with the reframed titles) and N11 (for the rows of Documents 9 and 10).
15. **Published places that cite your msg_611 as naming the time** (each needs your yes; CHECK-DERIVE-T's correction, which SERIES-ALIGN-12 placed in the working files at 03:09 and SERIES-ALIGN-13 in four more files; *added by SERIES-ALIGN-13 at 03:32*). The text to set beside each: "msg_611 gives that one time must be named; msg_1397 is the hint that names the free observers' shared time; that phrase names more than one time (the observers that fall freely from rest at infinite distance, and those that rise freely and come to rest there); the onset observations decide which, if any." The author (5 December 2026, msg_1397): "1. Yes, because it seems like this is what I previously said."
   - **Document 5, 3.1 (vi), the named time (H_T)** (line 706 of the page, in the site and in its local copy; its source part `doc5\parts\p05a_s3.html`): "Label HINT (the author's conditional yes, (v)); a HYPOTHESIS of every statement other than Theorem T and T3." Its (v) quotes your msg_611 whole, with point (3) in the session's words (line 702): "and, as point (3), "at once in whose time (the time that the frames with no force share, which is A's time carried inward)", in today's words the time the observers in free motion share."
   - **The public Lean, docstrings** (lean-proofs, tag `gr-site-v2.26.0`, `general-relativity/Proofs/General/`; they change with the next Lean writer): `AtOnce.lean` line 142, "The time: ‘at every moment’ is the time that the observers with no force between them share (HINT, msg_611, conditional), a hypothesis of every statement."; `PastZero2.lean` line 1249, "HINT — msg_611/1397 select T (T is msg_611's 'A's time carried inward' at fixed places for the family with e_C = 1; …", which also gives "A's time carried inward", the session's words in point (3), as msg_611's; `PastZero3.lean` line 1289, "Family identification in msg_611/1397 is HINT."
````


## 2. Each item's state

| Item | State | Where |
|---|---|---|
| C13-1 | **Applied** | DERIVE-GRAIN-PREMISE, section 1 (msg_137 whole, with the note on what the cut changed and what stands) and 4.7 (to the end of his sentence); the state sentence. Meaning changed by the cut: yes, widened; what was claimed (4.7, HINT, not load bearing) stands |
| C13-2 | **Entered** | HANDOFF's next-release list (line 1 of 4) and FOR_CHRIS 12.4 item 12: the printed line, H6 word for word up to the line it offers, the narrower line word for word, marked (the ids never merged or removed; only the words, on his yes) |
| C13-3 | Not this pass's | the project manager's: `tools\make_lists.py`, `tools\make_catalog.py` |
| C13-4 | Not this pass's | a decision already carried out |
| C13-5 | **Entered** | HANDOFF (line 2 of 4) and FOR_CHRIS 12.4 item 13: NR-1 (the 51 labels and Appendix C's cards), NR-2 (the title, with the proposal on file), NR-3 (3.5 (iii), NU-2), NR-4 (NU-1: both routes, both surfaces), NR-6 (the four "to come" lines), NR-7 (NU-10 where F < 0), NR-8 (NU-3: a published WATERING DOWN, said so), each the SPEC's text word for word. Not entered, not in the queue: NR-5, NR-9, NR-10 (lines the page is missing) |
| C13-6 | **Applied** | `docs\cosmo-registered-edge\SPEC.md` (three: Document 6's 3.3 (vi); Document 11's T6.2; Document 11's T6.1) and `docs\cosmo-earliest-registered\SPEC.md` (one: Document 11's T6.1), each with a note and the state sentence |
| C13-7 | **Entered** | FOR_CHRIS 12.4 item 2 (24 printed places; "Three more places": lines 318 and 410) and item 14 (N1 and N2 pointed to item 2, N5, N8 with msg_629, msg_631, msg_969 exactly, N4, N6 marked not a release edit, N9, N10); HANDOFF (line 3 of 4), which takes the place of "twenty-one printed places" in the SERIES-ALIGN-12 line. Not entered, not in the queue: N3, N7, N11 |
| C13-8 | **Applied** | (i) four published places entered (HANDOFF line 4 of 4; FOR_CHRIS 12.4 item 15); (ii) 15 lines in four live files carry the correction; DERIVE-T already carries it; one Lean line listed; (iii) 61 lines in 33 files left and listed (section 3) |


## 3. C13-8: the three lists

From SERIES-ALIGN-12's list of the places outside its zones that cite msg_611 as naming the time (its section 5: 77 lines in 38 files, DERIVE-T and the published Document 5), each read again at its line. Three published places beyond that list were found by this pass's git grep of the public clones and are added to list (i), each said so.

**(i) PUBLISHED: entered in the next-release list, with the correction's text** (4 places, 5 lines):

| File | Lines | Why | Applied |
|---|---|---|---|
| `site general-relativity: Relativity\Textbook-Solution-Does-Not-Conserve-Energy\Document_5_...html` | 702, 706 | Document 5 (v2.24.0), 3.1 (v) and (vi): H_T labelled HINT on "the author's conditional yes, (v)"; local copy GR\Document_5_...html 702, 706; part GR\doc5\parts\p05a_s3.html; visible text GR\doc5\page_visible.txt 540, 548; renders dark and light p3-1 (SERIES-ALIGN-12 listed line 702 and its parts and renders) | entered |
| `lean-proofs: general-relativity\Proofs\General\PastZero2.lean` | 1249 | the public copy of the listed draft `TR\docs\past-zero\codex_draft\PastZero2.lean` 1251: "msg_611/1397 select T", with "A's time carried inward" given as msg_611's | entered |
| `lean-proofs: general-relativity\Proofs\General\PastZero3.lean` | 1289 | found by this pass in the public clone (git grep): "Family identification in msg_611/1397 is HINT"; its draft (`TR\docs\past-zero\codex_draft\PastZero3.lean` 1312) was on SERIES-ALIGN-12's Lean list, not its list of about 70 | entered |
| `lean-proofs: general-relativity\Proofs\General\AtOnce.lean` | 142 | found by this pass in the public clone (git grep): the time "(HINT, msg_611, conditional)"; its earlier copies were on SERIES-ALIGN-12's history list, not its list of about 70 | entered |

**(ii) live working files of TR or GR: the correction applied beside the sentence** (6 places, 26 lines):

| File | Lines | Why | Applied |
|---|---|---|---|
| `GR\doc5\derive\ATONCE_GENERAL.md` | 52, 332, 369, 411 | Document 5's working derivation | yes |
| `GR\doc5\derive\ATONCE_GENERAL.html` | 58, 210, 244, 281 | its reading copy, kept equal to it | yes |
| `GR\doc5\derive\ATONCE_SUPPLEMENT.md` | 11, 80, 217, 281, 333 | Document 5's supplement derivation | yes |
| `GR\doc10\derive\PAST_ZERO.md` | 120, 341 | Document 11's working derivation (it also gave "A's time carried inward", the session's words, as the author's: said in the note) | yes |
| `TR\docs\objects-framework\derive\DERIVE-T.md` | 21, 26, 28, 50, 86, 92, 159, 202, 204, 264 | nothing applied: the correction's own source; FIX-DERIVE-T applied CHECK-DERIVE-T (03:03), and DERIVE-T now carries it (ALARM 1 "in the check's words" at 204; T-NAME "as the hint's reading; never as a premise" at 92) | no |
| `TR\docs\overlap-edge\derive\OverlapEdge.lean` | 44 | nothing applied: a Lean file, never touched; for the next Lean writer | no |

**(iii) logs, reviews, archives, older sprint files: left, listed** (33 places, 61 lines):

| File | Lines | Why | Applied |
|---|---|---|---|
| `GR\doc5\Document_5_Problem_Statement_DRAFT.md` | 95, 159 | an older working file: the first-draft problem statement of 3 December, written before Document 5 was built; Document 5 is published (v2.24.0) | no |
| `GR\doc3\audit\AUDIT-3.md` | 113, 331, 1116, 1315 | an audit | no |
| `GR\doc5\AUDIT-5.md` | 43, 162, 211, 231 | an audit | no |
| `GR\doc6\audit\AUDIT-6-B.md` | 92, 156 | an audit | no |
| `GR\doc6\audit\AUDIT-6-C.md` | 123, 130 | an audit | no |
| `GR\doc6\audit\AUDIT-6-D.md` | 96 | an audit | no |
| `GR\reviews\CHECK-ATONCE.md` | 150, 236 | a review | no |
| `GR\reviews\CHECK-ATONCE2.md` | 237 | a review | no |
| `GR\reviews\REV-11.md` | 250 | a review | no |
| `GR\reviews\CHECK-B2.md` | 174 | a review | no |
| `GR\reviews\CHECK-DOC11-PZ-A.md` | 280 | a review | no |
| `TR\docs\cosmo-closure\reviews\CHECK-EDGE-CLOCK.md` | 49, 298 | a review | no |
| `TR\docs\overlap-edge\reviews\CHECK-OVERLAP-EDGE.md` | 207 | a review | no |
| `TR\docs\past-zero\reviews\CHECK-PAST-ZERO-1.md` | 20, 115 | a review | no |
| `TR\docs\past-zero\reviews\CHECK-PAST-ZERO-2.md` | 74, 104, 120, 141 | a review | no |
| `TR\docs\past-zero\reviews\CHECK-PAST-ZERO-3.md` | 151, 176 | a review | no |
| `GR\reviews\ATONCE-FIX_HANDBACK.md` | 180 | a handback (a log of a finished task) | no |
| `GR\reviews\DOC-5-PREP_HANDBACK.md` | 25 | a handback (a log of a finished task) | no |
| `TR\specs\CHECK-PAST-ZERO-1_MESSAGE.md` | 33 | the brief of a finished task (what was sent) | no |
| `TR\specs\CHECK-PAST-ZERO-2_MESSAGE.md` | 33 | the brief of a finished task (what was sent) | no |
| `TR\specs\EDGE-CLOCK_MESSAGE.md` | 17 | the brief of a finished task (what was sent) | no |
| `TR\specs\OVERLAP-EDGE_MESSAGE.md` | 38 | the brief of a finished task (what was sent) | no |
| `TR\codex\draft_general_batch_2\MESSAGE.md` | 885 | a Codex message or task of a finished round (what was sent) | no |
| `TR\codex\past_zero_lean_2\MESSAGE.md` | 8, 437 | a Codex message or task of a finished round (what was sent) | no |
| `TR\codex\past_zero_lean_3\MESSAGE.md` | 27, 429, 524 | a Codex message or task of a finished round (what was sent) | no |
| `TR\codex\past_zero_lean_4\MESSAGE.md` | 796, 821, 2483 | a Codex message or task of a finished round (what was sent) | no |
| `TR\codex\past_zero_lean_5\MESSAGE.md` | 1211, 1290, 1385, 2026, 2159 | a Codex message or task of a finished round (what was sent) | no |
| `TR\codex_tasks\PAST_ZERO_LEAN_2.md` | 6 | a Codex message or task of a finished round (what was sent) | no |
| `TR\codex_tasks\PAST_ZERO_LEAN_3.md` | 25 | a Codex message or task of a finished round (what was sent) | no |
| `TR\docs\past-zero\codex_draft\CODEX_REPLY_02.md` | 1326 | a Codex reply (an archive) | no |
| `TR\docs\past-zero\codex_draft\CODEX_REPLY_03.md` | 1317, 1467 | a Codex reply (an archive) | no |
| `TR\docs\past-zero\codex_draft\PastZero2.lean` | 1251 | a Codex draft (an archive; Lean, never touched); its public copy is on list (i) | no |
| `GR\HANDOFF.md` | 1163, 1164, 1191 | the log | no |

Tally: (i) 4 places (1 from the list, Document 5, with its copies; 3 found here in the public Lean); (ii) 15 lines applied in 4 files, DERIVE-T's 10 lines already carrying the correction, 1 Lean line listed; (iii) 61 lines. With (ii)'s 16 lines, (iii)'s 61 make the list's 77; DERIVE-T and Document 5 are the list's two places without line numbers.


## 4. For the project manager

1. **`TR\docs\cosmo-closure\derive\EDGE_CLOCK.md` line 182** (P10) carries the same slip, "DERIVED for still arrangements (BRIDGE C2; Document 10, 3.3 (vi))"; it is not a SPEC and not on the SPEC's list, so it is not changed here.
2. **`TR\docs\cosmo-registered-edge\SPEC.md` line 99** says `Merge.lean` is "built, not yet public"; it is public since v2.24.0 (NR-1). Not in the queue; not changed.
3. **Published pages that state "T is the time that the frames with no force share" and cite no message** (site clone: `Reconciling-the-Schwarzschild-Solution-with-Conservation-of-Mass-Energy` premise 6 and lines 198, 268 with their .md and index twins; `Relativity\The-Pull-That-Does-Not-Wait` 38; `Bridge\Force-Carrying-Excitation` 35, 146, 203, 408 and its index twin): not on C12-4's list, since none cites msg_611; listed here, not classified.
4. **DERIVE-GRAIN-PREMISE.md** is shared with FIX-DERIVE-OPT (the state paragraph above): please confirm the three SERIES-ALIGN-13 marks are still there after that fix finishes.
5. **Classification choices, each the PM's to reverse:** `GR\doc5\Document_5_Problem_Statement_DRAFT.md` (lines 95, 159) is put in (iii) as the problem statement of 3 December written before Document 5 was built; if it is live, the short note applies at both lines. The briefs in `TR\specs` (CHECK-PAST-ZERO-1 and -2, EDGE-CLOCK, OVERLAP-EDGE) are put in (iii) as what was sent for finished tasks (SERIES-ALIGN-12 changed the briefs in `GR\specs` because its queue's zones held them).
6. **The catalog** reads every `docs/*/SPEC.md` and `docs/*/derive/*.md`: DERIVE-GRAIN-PREMISE and the two cosmology SPECs changed here (with C13-3). The backups end in `.md.before_align13` (derivations) and `SPEC.before_align13.md`; in GR, `ATONCE_GENERAL.before_align13.html`, `HANDOFF.before_align13.md` and `FOR_CHRIS_WHEN_HE_RETURNS.before_align13.md` stand in their folders.
7. **FOR_CHRIS 12.6** still lists work that has finished (outside this queue).


## 5. The check script, the word check, and the files

`check_align13.py` (run `python -I -B -X utf8 check_align13.py` in `SERIES-ALIGN-13_work\`), its output:

```
1. 35 rows in 9 files: each new text once, each replaced text gone; backups equal the pre-pass files: PASS
2. listed words in the added texts (quotations set apart): 0; in the quoted texts themselves: [('field', '**N9 · Stale holders:** the stubs "proof'), ('field', '**NR-8 (K, against msg_1228)** NU-3 and '), ('mass', 'I think the two points above agree with ')]: PASS
3. every quoted text stands in its source (45); the author's words placed, each from the archive: ['MSG1228', 'MSG137', 'MSG1397_1', 'MSG1397_2', 'MSG1399', 'MSG139_A', 'MSG139_Q', 'MSG611', 'MSG629', 'MSG631', 'MSG969', 'MSG969_DRAFT']: PASS
4. C13-1: msg_137 whole in section 1 (1), to its end in 4.7 (1); the cut quotation gone (True): PASS
5. C13-6: the three slips stand only inside this pass's notes ("this was ..."): PASS
6. C13-8 (ii): lines that cite msg_611 for the time, each with this pass's note: 15: PASS
7. HANDOFF four lines at the end under the heading (True); FOR_CHRIS items 12 to 15 and item 2 (True); reading copy rebuilt after the file and holding the new entries (True): PASS
8. files written: 9, none in a forbidden place (in object-granularity\derive only DERIVE-GRAIN-PREMISE.md): PASS
ALL PASS
```

The project's `check_words.py` on each changed file and on its backup (`compare_cw.py`; outputs in `cw\`), the hits in our own sentences, before and after:

```
GRAIN     hits before    0, after    0; new: none
CRE       hits before    0, after    0; new: none
CER       hits before    0, after    0; new: none
AG        hits before    0, after    0; new: none
AGH       hits before    0, after    0; new: none
AS        hits before    0, after    0; new: none
PZ        hits before    6, after    6; new: none
HANDOFF   hits before  210, after  210; new: none
FORCHRIS  hits before   26, after   26; new: none
NEW HITS IN ALL FILES: 0
```

Files in `TR\reviews\SERIES-ALIGN-13_work\`: `build_edits.py`, `edits.json` and `c13_8_lists.json`; `apply_align13.py` and `rows.json`; `check_align13.py` and `check_align13_output.txt`; `compare_cw.py`, `cw_compare_output.txt` and `cw\`; `FOR_CHRIS_WHEN_HE_RETURNS.before_align13.html`, `html_time.txt` and `html_kicker.txt`; `compose_report.py` (this report).
