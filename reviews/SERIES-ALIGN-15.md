# SERIES-ALIGN-15: the fifteenth consistency pass (the queue `specs\SERIES_ALIGN_15_QUEUE.md`)

State: DONE. Files written Sun 6 December 2026 from 04:35 to 04:47 PST (by `date`): the four SPECs from 04:35, `GR\HANDOFF.md` at 04:40, `GR\FOR_CHRIS_WHEN_HE_RETURNS.md` at 04:41, the reading copy rebuilt at 04:41, the last SPEC edits (section 3) at 04:46 to 04:47; the check script passed at 04:47 and again at 04:53; this report written from 04:50 PST with the Write tool (section 1 then checked against `rows.json` by `check_report.py`, 04:53). Read: PHYSICS_RULES (7 to 14, as handed) and PROOF_GATE.md whole; the queue (C15-1 to C15-6); SERIES-ALIGN-14's report whole and its work folder (`build_edits.py`, `apply_align14.py`, `compare_cw.py`, the kicker); SPEC `collapse-minimum-step` (header, the line with the neighbours, F.3, the cards, the Lean against the gate, PORT with its PS table and next-release list, physics item 8, the objections, "For the controller", "For the author"); SPEC `granularity-the-grain` (header, the line with the neighbours, F.1, F.3, 3.1, 3.4, the cards, the Lean table, the lists, "For the controller"); SPEC `object-granularity` (header, F.3, 3.5 to 3.9, the cards, the lists, PORT, "For the controller"); SPEC `space-spin` (state line, card S1, the gate table, the lists); `reviews\MERGE-SPIN-GAP1_HANDBACK.md` whole; `docs\space-spin\reviews\CHECK-SPIN-GAP1.md` (state, headline, sections 7, 8, 11); `reviews\FIX-SPIN-BRIDGE_HANDBACK.md` section 5; `reviews\FREEZE-MERGE-2_HANDBACK.md` (state, section 5); `reviews\CHECK-FREEZE-ROUND2.md` (rows 23 to 26, section 7); `plan\BUILD_ORDER.md` (as made at 04:36) and `plan\BUILD_ORDER.md.before_tools3` (as made at 00:55), read only; `plan\FROZEN.json`, `plan\PROOFS.json` (one row) and `plan\LISTS.md` (two lines), read only; `docs\lib-lean\SPEC.md` (T.1 to T.3); `docs\units-distance-velocity\SPEC.md` and `docs\attr-exclusion\SPEC.md` at the lines named; `docs\object-granularity\derive\DERIVE-GRAIN-PREMISE.md` section 11 and `reviews\CHECK-DERIVE-TICK.md` (one row); the LEAST-STEP-2, CB-INSIDE and CB-INSIDE-SOURCE reports in ROOT-L; the public release `particle-reconstruction-lean-proofs` at tag v1.2.0 by `git grep` and `git ls-tree` (read only); the end of `GR\HANDOFF.md` and its entries of 03:50 and 04:28; `GR\FOR_CHRIS_WHEN_HE_RETURNS.md` 12.0 and 12.4; `GR\FOR_CHRIS_UPDATE_tools\make_for_chris_html.py` in part.

- **Applied:** C15-1, C15-2, C15-5, C15-6. **Entered** in the next-release list: C15-3. **Searched, nothing to change in a live file:** C15-4 (section 4). **Checked, in place:** the C11-5 clause that C14-4 placed (section 2).
- **6 files changed, 34 rows** (section 1), each file backed up first beside itself (`.before_align15` before the extension; no derivation was changed):
  - `TR\docs\granularity-the-grain\SPEC.md` (13 rows), backup `SPEC.before_align15.md`;
  - `TR\docs\object-granularity\SPEC.md` (8 rows), backup `SPEC.before_align15.md`;
  - `TR\docs\collapse-minimum-step\SPEC.md` (4 rows), backup `SPEC.before_align15.md`;
  - `TR\docs\space-spin\SPEC.md` (7 rows), backup `SPEC.before_align15.md`;
  - `GR\HANDOFF.md` (1 row), backup `HANDOFF.before_align15.md`;
  - `GR\FOR_CHRIS_WHEN_HE_RETURNS.md` (1 row), backup `FOR_CHRIS_WHEN_HE_RETURNS.before_align15.md`.
- **The reading copy** `READING-COPIES\FOR_CHRIS_WHEN_HE_RETURNS.html` rebuilt with `GR\FOR_CHRIS_UPDATE_tools\make_for_chris_html.py <in.md> <out.html> "<kicker>"`. Before the rebuild the tool was run on the pre-pass file (`FOR_CHRIS_WHEN_HE_RETURNS.before_align15.md`) with SERIES-ALIGN-14's line under the title: its output was the old copy byte for byte (`cmp`). The old copy is kept as `SERIES-ALIGN-15_work\FOR_CHRIS_WHEN_HE_RETURNS.before_align15.html`. The new line under the title (`html_kicker.txt`): "Reading copy of GR-Dec 3\FOR_CHRIS_WHEN_HE_RETURNS.md, made 6 December 2026, 04:41 PST. The Markdown file is the source. Newest: Part 12 (nothing is required of you; four questions wait, each with its default; my corrections come first); in 12.4, item 19 is new for your next release (your published page on the minimum collapse step: lines weaker than their carriers, and three wider ones that wait on the general forms)." 17 parts in the contents, no duplicate ids.
- **How.** Every edit was made with the Edit tool, on a file read just before; each old text was checked to stand once first. The texts placed from sources were cut from them (the SPEC's next-release lines and PS rows, the hand-back's six new texts); `check_align15.py` cuts them again from their files and finds every one in place. HANDOFF.md got its line at the end, under "### Next-release list (SERIES-ALIGN-11)"; the project manager wrote above the heading meanwhile (two lines of his own, changed or added after the backup), and the check confirms that from the heading on, the file is the backup with this pass's line.
- **Not touched:** the live axioms folder; any Lean file; any instruction, hook or config file; `FROZEN.json` and `PROOFS.json` (read only); HASHES.sha256, RELEASE.md, .zenodo.json, CITATION.cff; anything published (the public release read by `git grep` at its tag only); the folders where agents write now (`collapse-minimum-step\derive`, `force-electrostatic-overlap\derive`, `gr-doc10-causal-boundary\derive` and `reviews`, `gr-doc11-beyond\reviews`, `gr-doc12-real-systems\reviews`, `space-spin\codex_draft`, `freeze_cores`, `plan`); no `tools\make_*.py` run; no Downloads folder opened or listed; no search from the home folder or a drive root (Grep and `git grep` on TR and GR only). No build, no Lean run. No sub-agent.
- **Checks.** `check_align15.py` passes (section 6). The project's `check_words.py` on each changed file and on its backup gives the same hits before and after (HANDOFF: the backup with this pass's line only, since other writers added lines meanwhile); the check finds no listed word of the brief in this pass's own words.


## 0. No watering down (item 9 of the physics instructions)

- **Weakened: nothing.** No result on file is written weaker than before.
  - C15-1 corrects where four proved statements stand (built, local only, not in the public release 1.2.0), not what they prove: each is still proved, with its kernel replay (LEAST-STEP-2: exit 0), and the five statements that are public stay public.
  - C15-5 moves the holding of GP-3, c3 and c4; no card's text is cut: `object-granularity`'s cards keep their text, marked as citations, and the holder points to the general forms of the derivation's section 11, which are stronger than the earlier forms (CHECK-FREEZE-ROUND2, section 7). `object-granularity`'s N falls from 3 to 2 and its list (c) from 3 + 3 conditional + 1 to 2 + 1 conditional + 1 because the three cards are held elsewhere, not because anything was withdrawn.
  - C15-2 names the holder of three statements; no statement changes.
  - C15-6 brings card S1 up to the merged Lean: GAP 1 closed, the frozen goal discharged as frozen on the Pilot's carrier, and the stronger `smoothExhaustion_complex` for every complex λ; GAPs 2 to 5 stand at full strength, word for word as the draft's reply has them.
- **Strengthened here:** card S1 of `space-spin` (C15-6); in the release texts (C15-3), the published page's PS 1 to 5, 4 and 22, 12 and 15, 16, 19 and 20, each brought up to its carrier at the next release: the bounds strict, the class floor never reached, the sharp floor attained, no least step common to every observer.
- **Narrowed, said in so many words** (entries for the release, nothing narrowed in a file): C15-3's wider entries, PS 11, PS 8 and PS 25's "generally ≠", would narrow published sentences only if the general forms do not carry them, and only with the author's yes; they are entered as pending DERIVE-GC's check, not as narrowings. FOR_CHRIS 12.4 item 19 says so to the author.
- **The premise of general relativity at stake** (from the SPEC's physics item 8, not restated here): the published page's "Not derived" for a common minimum (PS 19) leaves standing P-INT, the interval as the carrier of a least size, with GR-MERGE, the one metric for every observer; the files derive that no least step is common to every observer, with the exact condition for a set (SO-MERGE, SO-INTERVAL). The burden stays on P-INT; the next release states it.


## 1. Every change, with its file, its line and the exact old and new text

Line numbers are those of the files at the check's last run, 04:53 (`rows.json`); HANDOFF's line moves down as other writers add lines above its heading (it was 1438 at 04:47). In the C15-5 rows, ⟨DEC⟩ stands for the decision's line, word for word as it is written in every one of those places:

````text
the project manager's decision of 6 December 2026, 03:50 PST (queue C15-5): GP-3, c3 and c4 are held by `granularity-the-grain`, by the build order (the earlier document in `plan\BUILD_ORDER.md` holds them: in the order made at 00:55, on which the decision was taken, `granularity-the-grain` is row 6 and `object-granularity` row 22; the order made at 04:36 sets both in one cycle, to be built together, `object-granularity` at row 24 and `granularity-the-grain` at row 28: SERIES-ALIGN-15's report, section 3), with SERIES-ALIGN-4 G1; `object-granularity` cites them; `plan\FROZEN.json` carries the same holder on their three rows (FREEZE-MERGE-2, section 5)
````

Where a row adds text after an old text that stays, it gives the old text as "Kept" and the new text as "Added".

### 1. `TR\docs\granularity-the-grain\SPEC.md`, line 14, C15-5, the line with the neighbours, the row of GP-3, c3, c4: the holder

Old:

````text
| `object-granularity` list (c) (SERIES-ALIGN-10 C10-6; the S1 holding of a general statement shared across documents by the library object) | cited, not restated |
````

New:

````text
| **this document** (SERIES-ALIGN-15, queue C15-5) | held: the cards of the derivation's section 11, in their general forms; `object-granularity` cites them *[SERIES-ALIGN-15 (queue C15-5), ⟨DEC⟩. This row read: holder "`object-granularity` list (c) (SERIES-ALIGN-10 C10-6; the S1 holding of a general statement shared across documents by the library object)"; here "cited, not restated".]* |
````

### 2. `TR\docs\granularity-the-grain\SPEC.md`, line 21, C15-5, the line on cycles

Old:

````text
GRAIN-U calls `object-granularity` 3.2, 3.5, GP-3, c3 and c4; none of those calls GRAIN-U or Theorem 4.4.
````

New:

````text
GRAIN-U calls `object-granularity` 3.2 and 3.5, and this document's cards GP-3, c3 and c4 *[SERIES-ALIGN-15 (queue C15-5), ⟨DEC⟩. This read "calls `object-granularity` 3.2, 3.5, GP-3, c3 and c4".]*; none of those calls GRAIN-U or Theorem 4.4.
````

### 3. `TR\docs\granularity-the-grain\SPEC.md`, line 36, C15-5, F.3, Requires

Old:

````text
`object-granularity` (3.2 U-i and c2; 3.5 the least step and the tick; 3.8; GP-3, c3, c4);
````

New:

````text
`object-granularity` (3.2 U-i and c2; 3.5 the least step and the tick; 3.8) *[SERIES-ALIGN-15 (queue C15-5), ⟨DEC⟩. This read "(3.2 U-i and c2; 3.5 the least step and the tick; 3.8; GP-3, c3, c4)"; the three are held here.]*;
````

### 4. `TR\docs\granularity-the-grain\SPEC.md`, line 37, C15-1, F.3, Already proved

Old:

````text
`rescaled_comparison` (290) (MinimumScale, public 1.2.0, kernel replay passed);
````

New:

````text
`rescaled_comparison` (290) (MinimumScale: `pure_time`, `calibrated_packet`, `common_frequency`, `smaller_action_same_pairing` and `rescaled_comparison` public 1.2.0, kernel replay passed; `ms25_strict`, `least_step_exists`, `least_step_bound` and `least_step` built, local only, in ROOT-L's `LeastStep.lean` (LEAST-STEP-2, 2 December: kernel replay exit 0; not imported by the library root), not in release 1.2.0; they would join the next release of `particle-reconstruction-lean-proofs` after v1.2.0, through the steps of `lib-lean` T.3 (no version number on file; `lib-lean` T.2 lists `MinimumScale`'s two files not yet public) *[SERIES-ALIGN-15 (queue C15-1; SPEC collapse-minimum-step, For the controller, H2): this read "(MinimumScale, public 1.2.0, kernel replay passed)" for all nine. The public release 1.2.0 (tag v1.2.0, commit 0de9212) holds `Action`, `Bridge`, `Forms`, `Fundamental`, `Geometric`, `Pairing`, `Targets` and `Units`, and no `LeastStep.lean` (read by `git grep` at the tag: the five public names are there, the four others are not).]*);
````

### 5. `TR\docs\granularity-the-grain\SPEC.md`, line 67, C15-5, 3.1 (U-iv), its carrier

Old:

````text
*Carrier:* GP-3, frozen in `object-granularity` list (c) ((i) without its number, (ii) in correction 9's form, (iii));
````

New:

````text
*Carrier:* GP-3, held here and frozen ((i) without its number, (ii) in correction 9's form, (iii)) *[SERIES-ALIGN-15 (queue C15-5), ⟨DEC⟩. This read "GP-3, frozen in `object-granularity` list (c)".]*;
````

### 6. `TR\docs\granularity-the-grain\SPEC.md`, line 83, C15-5, 3.4, its head

Old:

````text
(held here as a statement; its cards c3, c4 held by `object-granularity`; 4.9).
````

New:

````text
(held here as a statement, with its cards c3 and c4 *[SERIES-ALIGN-15 (queue C15-5), ⟨DEC⟩. This read "its cards c3, c4 held by `object-granularity`".]*; 4.9).
````

### 7. `TR\docs\granularity-the-grain\SPEC.md`, line 144, C15-1, the cards in one line: proved, with their Lean

Old:

````text
`rescaled_comparison` (ROOT-L, public 1.2.0); `grain_sites` (ROOT-G, reviewed).
````

New:

````text
`rescaled_comparison` (ROOT-L; of these, `pure_time`, `calibrated_packet`, `common_frequency`, `smaller_action_same_pairing` and `rescaled_comparison` public 1.2.0, and `ms25_strict`, `least_step_exists`, `least_step_bound` and `least_step` built, local only, not in release 1.2.0, with the release they would join: F.3's "Already proved" line) *[SERIES-ALIGN-15 (queue C15-1): this read "(ROOT-L, public 1.2.0)".]*; `grain_sites` (ROOT-G, reviewed).
````

### 8. `TR\docs\granularity-the-grain\SPEC.md`, line 144, C15-5, the cards in one line: frozen

Old:

````text
*Frozen:* GP-3 (held by `object-granularity`, C10-6). *To freeze:* g1 and g2 here (after C10-7); c3 and c4 in their general forms (held by `object-granularity`, H2).
````

New:

````text
*Frozen, held here:* GP-3 (C10-6), and c3 (its output (ii)) and c4 in their general forms (FREEZE-MERGE-2). *To freeze:* g1 and g2 here (after C10-7). *[SERIES-ALIGN-15 (queue C15-5), ⟨DEC⟩. This read "*Frozen:* GP-3 (held by `object-granularity`, C10-6). *To freeze:* g1 and g2 here (after C10-7); c3 and c4 in their general forms (held by `object-granularity`, H2)."]*
````

### 9. `TR\docs\granularity-the-grain\SPEC.md`, line 150, C15-5, the function cards: the held entry (new), and the cited list

Old:

````text
- *Cited, not restated:* GP-3, c3, c4 (`object-granularity` list (c)); `class_floor_strict`,
````

New:

````text
- **GP-3 · `distinguishable_waves_finite`, c3 · `whole_value_leaves_modes_unbounded`, c4 · `finite_modes_under_band_trips`** (**held here**; pure mathematics, GENERAL): the cards of the derivation's section 11 (`docs\object-granularity\derive\DERIVE-GRAIN-PREMISE.md`), in their general forms: GP-3 as SERIES-ALIGN-10 (C10-6) froze it, (ii) in CHECK-DERIVE-GRAIN-PREMISE correction 9's form; c3 over every ℕ-indexed infinite spectrum; c4 for every floor σ > 0 met by every occupied band. Their rows in `plan\FROZEN.json`: `distinguishable_waves_finite` (GP-3, in CHECK-FREEZE-ROUND2's text), `modes_unbounded_near_one_mode` (c3's output (ii); c3 (i), its substitution, is not frozen: CHECK-FREEZE-ROUND2, row 23) and `finite_modes_under_band_trips` (c4). `object-granularity`'s cards c3, c4 and GP-3 cite them and keep their text there. *[SERIES-ALIGN-15 (queue C15-5), ⟨DEC⟩. Before this pass the three stood under "Cited, not restated" below, as "GP-3, c3, c4 (`object-granularity` list (c));".]*
- *Cited, not restated:* `class_floor_strict`,
````

### 10. `TR\docs\granularity-the-grain\SPEC.md`, line 161, C15-5, the Lean against the gate, the row of GP-3, c3, c4

Old:

````text
| GENERAL (c3 over every ℕ-indexed infinite spectrum) | cited (3.1 U-iv, 3.4) |
````

New:

````text
| GENERAL (c3 over every ℕ-indexed infinite spectrum) | held here (3.1 U-iv, 3.4) *[SERIES-ALIGN-15 (queue C15-5), ⟨DEC⟩. This read "cited (3.1 U-iv, 3.4)".]* |
````

### 11. `TR\docs\granularity-the-grain\SPEC.md`, line 182, C15-5, list (c)

Old:

````text
Waited on, not written here: GP-3, c3, c4 (`object-granularity`); the tick's cards
````

New:

````text
Held here, not in this list's number: GP-3, c3 (its output (ii)) and c4, frozen rows of `plan\FROZEN.json` (FREEZE-MERGE-2), whose state is read there *[SERIES-ALIGN-15 (queue C15-5), ⟨DEC⟩. This read "Waited on, not written here: GP-3, c3, c4 (`object-granularity`);"; the number (3) is left as it was.]*. Waited on, not written here: the tick's cards
````

### 12. `TR\docs\granularity-the-grain\SPEC.md`, line 245, C15-5, For the controller, H2

Old:

````text
- **H2. GP-3, c3, c4 stay with `object-granularity`** (C10-6; S1), cited here. Its c3 still reads "Freeze: after a4's check"; the check is done, and the derivation's section 11 cards c3 and c4 in their general forms with "Freeze: now" (seen by SERIES-ALIGN-10, section 6). The freeze is yours.
````

New:

````text
- **H2. GP-3, c3, c4 are held here** (⟨DEC⟩, where it is written "PM decision 6 Dec 03:56"). *[SERIES-ALIGN-15 (queue C15-5): this read "**H2. GP-3, c3, c4 stay with `object-granularity`** (C10-6; S1), cited here. Its c3 still reads".]* `object-granularity`'s c3 still reads "Freeze: after a4's check"; the check is done, and the derivation's section 11 cards c3 and c4 in their general forms with "Freeze: now" (seen by SERIES-ALIGN-10, section 6). The freeze is yours. *[SERIES-ALIGN-15: frozen since, by FREEZE-MERGE-2: c3's output (ii) (`modes_unbounded_near_one_mode`), c4 (`finite_modes_under_band_trips`) and GP-3 (`distinguishable_waves_finite`, in CHECK-FREEZE-ROUND2's text), each with this document as its holder; `object-granularity`'s cards c3 and c4 keep their earlier forms there (FREEZE-MERGE-2, section 5), marked as citations.]*
````

### 13. `TR\docs\granularity-the-grain\SPEC.md`, line 3, state, the state line: the state sentence

Kept:

````text
Next: a1 (the project manager's C10-7 and the place of g3), then the freeze (T3) of g1 and g2; a2 to a7 can start.
````

Added:

````text
 **Changed Sun 6 Dec 2026, 04:47 PST (by `date`)** by SERIES-ALIGN-15 (`reviews\SERIES-ALIGN-15.md`): C15-1 (the four statements of `LeastStep.lean`, `ms25_strict`, `least_step_exists`, `least_step_bound`, `least_step`, which two places called public 1.2.0: built, local only, with the release they would join; the five public ones stay public); C15-5 (GP-3, c3 and c4 held here, by the project manager's decision, `object-granularity` citing them: the holder table, the cycle line, Requires, U-iv's carrier, 3.4's head, the cards line, a held entry among the function cards, the Lean table, list (c) and H2, each with the decision's line; list (c)'s number left as it was; nothing else changed). The state before this pass is `SPEC.before_align15.md` beside this file. Nothing derived; no build.
````

### 14. `TR\docs\object-granularity\SPEC.md`, line 15, C15-5, F.3, Proves here

Old:

````text
*Proves here:* c1, c2 (N = 2, both pure mathematics) and GP-3 (frozen here from a4's derivation, pure mathematics; N = 3 with it: SERIES-ALIGN-10, queue C10-6; before, "c1, c2 (N = 2, both pure mathematics)"); c3 to c5 only after a4 or a3; S = 0, W = 0, T = 0.
````

New:

````text
*Proves here:* c1, c2 (N = 2, both pure mathematics); c5 only after a3; S = 0, W = 0, T = 0. GP-3, c3 and c4 are cited here, held by `granularity-the-grain` *[SERIES-ALIGN-15 (queue C15-5), ⟨DEC⟩. This read "c1, c2 (N = 2, both pure mathematics) and GP-3 (frozen here from a4's derivation, pure mathematics; N = 3 with it: SERIES-ALIGN-10, queue C10-6; before, "c1, c2 (N = 2, both pure mathematics)"); c3 to c5 only after a4 or a3; S = 0, W = 0, T = 0."]*.
````

### 15. `TR\docs\object-granularity\SPEC.md`, line 62, C15-2, 3.5, its head: the decision

Kept:

````text
**3.5 (G) The least step** (GRN-20, GRN-21, GRN-25; home GRN, WHW §7 Q7; the index's article `collapse-minimum-step`).
````

Added:

````text
 *[SERIES-ALIGN-15 (queue C15-2), decided by the build order, the earlier document in `plan\BUILD_ORDER.md` holds (this document row 22 and `collapse-minimum-step` row 61 in the order made at 00:55; rows 24 and 27 of one cycle in the order made at 04:36, this document still first): three statements that other SPECs give to `collapse-minimum-step` are held here, and `collapse-minimum-step` cites them (its 3.1 calls 3.5; its For the controller, H1): (a) the lengths of one step, d = ‖x‖ + c|t| with MS (26) and its Euclidean form, and MS A3 to A7 with their labels ((i), *Hypotheses*); (b) CB-INSIDE's restatement, `readInside_iff`, `readInside_iff_real_clocks`, `readInside_iff_rest_frequency` (*Hypotheses*, *Gate*); (c) the literal separation, `literal_separation` ((iv)). `collapse-minimum-step` holds the published page's text and its premise register as printed. The lines that give the three to `collapse-minimum-step` are not changed here: `units-distance-velocity` SPEC lines 15, 40, 70 and 96; `attr-exclusion` SPEC line 104.]*
````

### 16. `TR\docs\object-granularity\SPEC.md`, line 95, C15-5, card c3, its head

Old:

````text
- **c3 · `whole_value_leaves_modes_unbounded`** (conditional; ROOT-L, beside
````

New:

````text
- **c3 · `whole_value_leaves_modes_unbounded`** (**cited here; held by `granularity-the-grain`** *[SERIES-ALIGN-15 (queue C15-5), ⟨DEC⟩. The text of this card stands as it was written here, in its earlier form; the holder's card is the general form of `derive\DERIVE-GRAIN-PREMISE.md` section 11, its output (ii) frozen as `modes_unbounded_near_one_mode` (`plan\FROZEN.json`).]*; conditional; ROOT-L, beside
````

### 17. `TR\docs\object-granularity\SPEC.md`, line 96, C15-5, card c4, its head

Old:

````text
- **c4 · `finite_modes_under_band_trips`** (one name everywhere, SERIES-ALIGN-10, queue C10-6:
````

New:

````text
- **c4 · `finite_modes_under_band_trips`** (**cited here; held by `granularity-the-grain`** *[SERIES-ALIGN-15 (queue C15-5), ⟨DEC⟩. The text of this card stands as it was written here, in its earlier form; the holder's card is the general form of `derive\DERIVE-GRAIN-PREMISE.md` section 11, frozen as `finite_modes_under_band_trips` (`plan\FROZEN.json`).]*; one name everywhere, SERIES-ALIGN-10, queue C10-6:
````

### 18. `TR\docs\object-granularity\SPEC.md`, line 99, C15-5, card GP-3, its head

Old:

````text
- **GP-3 · `distinguishable_waves_finite`** (**frozen here** by SERIES-ALIGN-10, queue C10-6, from a4's derivation,
````

New:

````text
- **GP-3 · `distinguishable_waves_finite`** (**cited here; held by `granularity-the-grain`** *[SERIES-ALIGN-15 (queue C15-5), ⟨DEC⟩. This read "**frozen here** by SERIES-ALIGN-10"; the text of this card stands as it was written here, the derivation's section 11 card; its row in `plan\FROZEN.json` is `distinguishable_waves_finite`, in CHECK-FREEZE-ROUND2's text.]*; frozen by SERIES-ALIGN-10, queue C10-6, from a4's derivation,
````

### 19. `TR\docs\object-granularity\SPEC.md`, line 119, C15-5, list (c)

Old:

````text
**(c) Lean to write, in order: 3 + 3 conditional + 1 after its derivation** (GP-3 added by SERIES-ALIGN-10, queue C10-6; before, "2 + 3 conditional + 1 after its derivation"). c1, c2 (frozen now; one writer of ROOT-L, after its current writer); GP-3 (frozen: (i) without its number, (ii) in the form of CHECK-DERIVE-GRAIN-PREMISE correction 9, (iii); its number after the controller decides G7 for it); c3 after a4's check; c4 after a4, only if a4 states a statement of S-BAND's kind; c5 after a3, only if a3 derives the least steps; c6 after its derivation (moved here from `build-particle-overview` c3: queue G3). Waited on, not written here: `space-spin` S4
````

New:

````text
**(c) Lean to write, in order: 2 + 1 conditional + 1 after its derivation** *[SERIES-ALIGN-15 (queue C15-5), ⟨DEC⟩. This read "**(c) Lean to write, in order: 3 + 3 conditional + 1 after its derivation** (GP-3 added by SERIES-ALIGN-10, queue C10-6; before, "2 + 3 conditional + 1 after its derivation")", and the list held "GP-3 (frozen: (i) without its number, (ii) in the form of CHECK-DERIVE-GRAIN-PREMISE correction 9, (iii); its number after the controller decides G7 for it); c3 after a4's check; c4 after a4, only if a4 states a statement of S-BAND's kind;" after c1, c2.]* c1, c2 (frozen now; one writer of ROOT-L, after its current writer); c5 after a3, only if a3 derives the least steps; c6 after its derivation (moved here from `build-particle-overview` c3: queue G3). Waited on, not written here: GP-3, c3, c4 (`granularity-the-grain`, which holds them: SERIES-ALIGN-15, queue C15-5); `space-spin` S4
````

### 20. `TR\docs\object-granularity\SPEC.md`, line 132, C15-1, PORT, Exists: the Lean of 3.2 to 3.5

Old:

````text
the Lean of 3.2 to 3.5 (MinimumScale public 1.2.0, kernel replay passed).
````

New:

````text
the Lean of 3.2 to 3.5 (MinimumScale public 1.2.0, kernel replay passed, except 3.5's `ms25_strict`, `least_step_exists`, `least_step_bound`, `Nearest`, `least_step` (ROOT-L's `LeastStep.lean`, LEAST-STEP-2) and CB-INSIDE's forms `ReadInside`, `readInside_iff`, `readInside_of_real_clocks`, `readInside_iff_real_clocks`, `readInside_iff_rest_frequency`, `beyond_two_values` (ROOT-L's `Pairing.lean` and `InsideSource.lean`: CB-INSIDE, CB-INSIDE-SOURCE): built, local only, with their kernel replays in ROOT-L (exit 0), not in release 1.2.0; they would join the next release of `particle-reconstruction-lean-proofs` after v1.2.0, through the steps of `lib-lean` T.3 (no version number on file)) *[SERIES-ALIGN-15 (queue C15-1; SPEC collapse-minimum-step, F.3 and For the controller, H2): this read "(MinimumScale public 1.2.0, kernel replay passed)" for all of 3.2 to 3.5. The public release 1.2.0 (tag v1.2.0, commit 0de9212) holds none of these eleven names (read by `git grep` at the tag).]*.
````

### 21. `TR\docs\object-granularity\SPEC.md`, line 3, state, the state line: the state sentence

Kept:

````text
**Changed Sun 6 Dec 2026, 02:01 PST (by `date`)** by SERIES-ALIGN-10 (`reviews\SERIES-ALIGN-10.md`): C10-6. Nothing derived; no build.
````

Added:

````text
 **Changed Sun 6 Dec 2026, 04:47 PST (by `date`)** by SERIES-ALIGN-15 (`reviews\SERIES-ALIGN-15.md`): C15-1 (the PORT line: 3.5's `LeastStep.lean` statements and CB-INSIDE's forms built, local only, not in release 1.2.0, with the release they would join); C15-2 (beside 3.5's head: the three cross-holdings decided by the build order, held here, `collapse-minimum-step` citing them); C15-5 (GP-3, c3 and c4 held by `granularity-the-grain`, cited here: "Proves here", the heads of the three cards, whose text stays as it was, and list (c), now 2 + 1 conditional + 1, each with the decision's line; nothing else changed). The state before this pass is `SPEC.before_align15.md` beside this file. Nothing derived; no build.
````

### 22. `TR\docs\collapse-minimum-step\SPEC.md`, line 14, C15-2, the line with the neighbours, the row of the least step's general statements

Old:

````text
| `object-granularity` 3.5 | called (3.1); three cross-holdings to settle (H1) |
````

New:

````text
| `object-granularity` 3.5 | called (3.1); the three cross-holdings decided: `object-granularity` 3.5 holds, this document cites (H1) *[SERIES-ALIGN-15 (queue C15-2): this read "three cross-holdings to settle (H1)".]* |
````

### 23. `TR\docs\collapse-minimum-step\SPEC.md`, line 317, C15-2, For the controller, H1: the decision

Kept:

````text
and calls 3.5. Listed, not applied.
````

Added:

````text
 **Decided** *[SERIES-ALIGN-15 (queue C15-2)]*: by the build order, the earlier document in `plan\BUILD_ORDER.md` holds; `object-granularity` is row 22 and this document row 61 in the order made at 00:55, and rows 24 and 27 of one cycle in the order made at 04:36, `object-granularity` still first, so `object-granularity` 3.5 holds (a), (b) and (c), and this document cites them (3.1 calls 3.5), as proposed above. Each with both SPECs' lines, and the line that gave it to this document. (a) `object-granularity` 3.5 (i): "every step between successive collapse configurations has (1 − η_max)sc/cap < d(cfg(k + 1) − cfg(k)), d(x, t) = ‖x‖ + c|t| (`least_step_bound`, on SUCC-OPT, A1, A4, A6, A7, CB-INSIDE); MS (26) and its Euclidean form (`ms26`, `euclidean_step`)", and its *Hypotheses*: "A3 (the pairing, home X-20, NOT FIXED), A4, A6, A7, A8 UNTRACED"; here, the line with the neighbours: "The published page's statements, its premise register A1 to A8 as printed, the step's lengths d₊, d₂ (MS (1), (2)), MS (34) to (40), (46)" (the page's text, held here) and "The least step's general statements (`ms25_strict`, `pure_time`, `least_step_bound`, `least_step_exists`, `least_step`, NEAREST as 3.5 (iii)), CB-INSIDE's forms, the literal separation (3.5 (iv)), the tick and `class_floor_strict` (3.5 (v)) | `object-granularity` 3.5" (called); given to this document by `units-distance-velocity` (its line 40): "The four lengths of one step, d₊ = ‖x‖ + C|Δt| and its Euclidean form (MS (26), (29); `ms26`, `euclidean_step`, `pure_time`, `axis_separation`, `overlap_neg`), are `collapse-minimum-step`'s", and (its line 96) "MS A3 to A7 (UNTRACED, `collapse-minimum-step`'s)". (b) `object-granularity` 3.5, *Hypotheses*: "CB-INSIDE (MS A5): ω_j² − c²‖k_j‖² ≥ 0, UNTRACED for a physical packet, for c > 0 the same as ‖k_j‖ ≤ ω_j/c (`readInside_iff`)", and its *Gate*: "`readInside_iff`, `readInside_iff_real_clocks`, `readInside_iff_rest_frequency`, `beyond_two_values`"; here, "CB-INSIDE's forms" (the line with the neighbours, called) and the Lean against the gate: "`readInside_iff`, `readInside_of_real_clocks`, `readInside_iff_real_clocks`, `readInside_iff_rest_frequency`, `beyond_two_values`", GENERAL by "`object-granularity` 3.5's gate"; given to this document by `units-distance-velocity` (its line 70): "MIN-1's A5 became CB-INSIDE on 2 December with every conclusion unchanged (its SUPERSEDES note): `collapse-minimum-step`'s." (c) `object-granularity` 3.5 (iv): "One profile's literal separation: overlap 0 ⇒ ΔX·K·ΔX ≥ 2, and d ≥ √(2(1 − η_max))/Λ (`literal_separation`, `ruler_floor`; P1 to P6 UNTRACED); it bounds separation, not action."; here, "the literal separation (3.5 (iv))" (the line with the neighbours, called) and the Lean against the gate: "`literal_separation`, `ruler_floor`, `axis_separation`, `overlap_neg` (Geometric) | GENERAL | cited (3.6 (iv))"; given to this document by `attr-exclusion` (its line 104): "Corrected here; its home is `collapse-minimum-step`". The lines of `units-distance-velocity` (40, 70, 96, with its line 15, "`collapse-minimum-step` (the four lengths of a step)") and of `attr-exclusion` (104) still name this document; they are not in the queue, and are listed for the project manager in SERIES-ALIGN-15's report. `object-granularity` 3.5 carries the decision beside its head.
````

### 24. `TR\docs\collapse-minimum-step\SPEC.md`, line 318, C15-1, For the controller, H2: applied

Kept:

````text
those are in ROOT-L only (not imported by the library root). Listed, not applied.
````

Added:

````text
 **Applied** *[SERIES-ALIGN-15 (queue C15-1)]*: the grain SPEC's "Already proved" line and its cards line (its Lean table's first row names no release and is unchanged), and `object-granularity`'s PORT line, which said the same of the Lean of 3.5; each now gives these statements as built, local only, not in release 1.2.0, with the release they would join: the next release of `particle-reconstruction-lean-proofs` after v1.2.0 (no version number on file).
````

### 25. `TR\docs\collapse-minimum-step\SPEC.md`, line 3, state, the state line: the state sentence

Kept:

````text
No build, no `lake`, no other file changed. Checks: the last paragraph of this file.
````

Added:

````text
 **Changed Sun 6 Dec 2026, 04:47 PST (by `date`)** by SERIES-ALIGN-15 (`reviews\SERIES-ALIGN-15.md`): C15-1 (H2 applied, said under H2); C15-2 (H1 decided by the build order, `object-granularity` 3.5 holding the three statements and this document citing them, each with both SPECs' lines; the neighbours' line marked; nothing else changed). The next-release list (C15-3) is entered in `GR\HANDOFF.md` and FOR_CHRIS 12.4, item 19, from this file word for word. The state before this pass is `SPEC.before_align15.md` beside this file. Nothing derived; no build.
````

### 26. `TR\docs\space-spin\SPEC.md`, line 49, C15-6, card S1, Out (ii) (MERGE-SPIN-GAP1 5 (a), 1)

Old:

````text
(ii) `round_character_spectrum_goal`;
````

New:

````text
(ii) `round_character_spectrum_goal`, discharged as frozen on the Pilot's carrier `PCar` with operator `PL` (`SpaceSpin.Gap1.round_character_spectrum_goal_pilot`; the exhaustion `SpaceSpin.Gap1.smoothExhaustion_complex`, every complex λ; HUNT-SPIN-GAP1, checked by CHECK-SPIN-GAP1, merged by MERGE-SPIN-GAP1);
````

### 27. `TR\docs\space-spin\SPEC.md`, line 49, C15-6, card S1, Code (4) (MERGE-SPIN-GAP1 5 (a), 2)

Old:

````text
(4) density by Stone–Weierstrass on the character-k subspace.
````

New:

````text
(4) density by Stone–Weierstrass: `SpaceSpin.Gap1.exists_poly_near`, uniform on S³ (used in `smoothExhaustion_complex`).
````

### 28. `TR\docs\space-spin\SPEC.md`, line 49, C15-6, card S1, Freeze (MERGE-SPIN-GAP1 5 (a), 3), and the GAP sentence (5 (b); queue C15-6)

Old:

````text
Freeze: (ii) to (iv) are frozen as definitions in `Patterns\Finite\Targets.lean`; (i), (v), (vi) after T1, with Δ_K first.
````

New:

````text
Freeze: (ii) to (iv) are frozen as definitions in `Patterns\Finite\Targets.lean`, (ii) discharged in the draft (MERGE-SPIN-GAP1); (i), (v), (vi) after T1, with Δ_K first. GAPs (this file held no GAP list before SERIES-ALIGN-15; the draft's list is its reply's §3, `codex_draft\DRAFT_REPLY.md`, as MERGE-SPIN-GAP1 §4 and §5 (b) give it): **GAP 1 CLOSED**: `SpaceSpin.round_character_spectrum_smooth_exhaustion`, its statement unchanged character for character, is proved by `SpaceSpin.Gap1.smoothExhaustion_proved` (HUNT-SPIN-GAP1; checked by CHECK-SPIN-GAP1; merged by MERGE-SPIN-GAP1; `leanchecker` exit 0 on the checker's files and on the merged draft; the draft has no `sorry`), and `SpaceSpin.Gap1.smoothExhaustion_complex` proves it for every complex λ; **GAPs 2 to 5 unchanged**, at full strength, as the draft's reply writes them: the pairing, its invariance, the skewness and the density built for GAP 1 are pieces those GAPs name, and none is claimed for them (CHECK-SPIN-GAP1 §11). *[SERIES-ALIGN-15 (queue C15-6): this sentence on the GAPs added; the Freeze line read "Freeze: (ii) to (iv) are frozen as definitions in `Patterns\Finite\Targets.lean`; (i), (v), (vi) after T1, with Δ_K first."]*
````

### 29. `TR\docs\space-spin\SPEC.md`, line 80, C15-6, list (c), S1 (MERGE-SPIN-GAP1 5 (a), 4)

Old:

````text
S1 ((ii) to (iv) frozen; the rest after T1)
````

New:

````text
S1 ((ii) discharged on the Pilot's carrier, in the draft (MERGE-SPIN-GAP1); (iii), (iv) frozen; the rest after T1)
````

### 30. `TR\docs\space-spin\SPEC.md`, line 65, C15-6, the gate table, the row General, in this document's chain (MERGE-SPIN-GAP1 5 (a), 5)

Old:

````text
`ForAll.spin_shape_every_member` | GENERAL; one cited per claim | Section 4 |
````

New:

````text
`ForAll.spin_shape_every_member`; `SpaceSpin.Gap1.smoothExhaustion_complex` with `roundLaplacian_eq_vd`, `integral_vd_eq_zero`, `integral_vd_mul`, `integral_roundLaplacian_symm`, `integral_char_orth`, `integral_lapT`, `integral_poly`, `exists_poly_near` (GENERAL: CHECK-SPIN-GAP1 §8) | GENERAL; one cited per claim | Section 4 |
````

### 31. `TR\docs\space-spin\SPEC.md`, line 66, C15-6, the gate table, the instance row (MERGE-SPIN-GAP1 5 (a), 6)

Old:

````text
`fringe` (already a call) | INSTANCE;
````

New:

````text
`fringe` (already a call); `smoothExhaustion_proved`, `round_character_exhaustion_poly_of_smooth`, `pilotSmoothExhaustion_proved`, `round_character_spectrum_goal_pilot`, `rcs_exhaustion_pilot` (GENERAL (I), no chosen number) | INSTANCE;
````

### 32. `TR\docs\space-spin\SPEC.md`, line 3, state, the state line: the state sentence

Kept:

````text
The state before this pass is `SPEC.before_align14.md` beside this file. Nothing derived; no build.
````

Added:

````text
 **Changed Sun 6 Dec 2026, 04:41 PST (by `date`)** by SERIES-ALIGN-15 (`reviews\SERIES-ALIGN-15.md`): C15-6 (card S1 (ii): the six lines of MERGE-SPIN-GAP1's hand-back, section 5 (a), in its words: the frozen goal discharged as frozen on the Pilot's carrier `PCar` with operator `PL`, the stronger `smoothExhaustion_complex` for every complex λ, Code (4), the Freeze line, list (c) and the two gate rows; a GAP sentence in card S1: GAP 1 CLOSED, GAPs 2 to 5 unchanged; the C11-5 clause of SERIES-ALIGN-14 checked and in place; nothing else changed). The state before this pass is `SPEC.before_align15.md` beside this file. Nothing derived; no build.
````

### 33. `GR\HANDOFF.md`, line 1440, C15-3, the next-release line, at the end, under the heading

Kept (the end of SERIES-ALIGN-14's last line):

````text
NR-4, NR-5, NR-10 and NR-11 bring sentences up to stronger carriers; NR-6 also adds Theorem B at N clock rates.
````

Added, on a line of its own:

````text
04:40 PST (6 Dec, by date), SERIES-ALIGN-15, queue C15-3 (the published page "Minimum Collapse Step in an Accessible Region", Bridge/Minimum-Collapse-Step, version 1.0, release v2.8.0, DOI 10.5281/zenodo.24629949; nothing published changes here; each entry needs the author's yes; from SPEC-collapse-minimum-step's next-release list and the rows of its PORT table that the list names (PS: the page's section and equation; then its published statement | its carrier today | its strength), each word for word; FOR_CHRIS 12.4 item 19 carries the same texts): weaker, the SPEC's line: *Weaker:* PS 1 to 5 (strict: no step meets the floor; `least_step_bound` and `ms25_strict` are in ROOT-L, not yet public); PS 4 and 22 (the class floor is never reached; at least 5/4 times it in time, scratch until frozen); PS 12 and 15 (in time the band floor is sharp and attained, and MS (41)'s zero is exactly it); PS 16 (the floor never reached; no least step common to every observer); PS 19 and 20 (how each observer's step reads for every other, and exactly when a set reads one: derived, checked and fixed; epochs unchanged). · the ≥ bounds (the carriers are strict): PS 1: Result box, (26), (27), the final theorem: r + c\|Δt\| ≥ (1 − η_max)ħc/E_cap > 0 on A1 to A7 | `ms26`, `uniform_floor`, `observer_class` (public); `least_step_bound` (ROOT-L) | WEAKER: the carrier is strict; no step meets the floor · PS 2: (25) per packet | `packet_step`; `ms25_strict` | WEAKER (strict) · PS 3: (29) to (31), Euclidean and η_max = 0 forms | `euclidean_step` with the strict forms | WEAKER (strict) · PS 5: (33) pure space under A5 | `packet_step` at t = 0; `ms25_strict` | WEAKER (strict) · MS (32), the class floor 5/4 times higher (`class_floor_strict`): PS 4: (32) pure time, no A5 | `pure_time`; `pure_time_five_fourths`, `class_floor_strict` (scratch, checked) | WEAKER: at least (5/4) times each bound, per packet and for the class · PS 22: 7.1: "a lower bound, not an exact universal tick or a proven attained infimum across all physical states" | `class_floor_strict` ("not the least pure-time step of the class, nor its infimum") | WEAKER · "a factor of π, conservative", the sharp floor attained (`class_tick_attained`, CHECK-DERIVE-TICK; the SPEC's carriers DERIVE-TICK R1, R2, R7): PS 12: (41) to (43): "The exact time is larger by a factor of π, consistent with a conservative inequality" | `ms41`, `ms41_facts`, `route_not_least` (SPECIFIC); DERIVE-TICK R1, R2 | WEAKER: t* = π/(2Ω) is exactly the sharp band floor 2·arccos(0)/Δω, attained (half the action at each end) · PS 15: 5.6: "The numerical coefficients are conservative bounds, not claims of optimal sharpness." | in time: DERIVE-TICK R1, R2, R7 (sharp, attained) | WEAKER in time; in space and time sharpness not derived · "not derived" for a common minimum (DERIVE-STEP-OBS derives that none is common to every observer, with the exact condition for a set): PS 19: 6.3 row 7: "The same positive minimum applies to every observer and every epoch." "Not derived." | 3.3 (SO-MERGE, SO-INTERVAL) | WEAKER for observers; for epochs unchanged (`granularity-the-grain` a6) · PS 16: 5.6: "It does not establish equal steps, an integer coordinate lattice, a common cosmic clock, or an attained global minimum over all possible profiles." | `class_floor_strict`; 3.3 (ii), (iv) | WEAKER: the floor is shown never reached; no least step is common to every observer, with the exact condition for a set · PS 20: Section 1: "Both are expressed in one observer's clock and rulers."; 6.3: "The cap and admissible class may depend on observer and comparison interval." | 3.2 (SO-READ) | WEAKER: how every part converts is derived · WIDER, PENDING THE GENERAL FORMS, NOT NARROWINGS (each would narrow a published sentence only if the general forms do not carry it, and only with the author's yes; DERIVE-GC returned at 04:28 PST, not yet checked; CHECK-DERIVE-GC running), the SPEC's line: *Wider:* PS 11 (a bounded region and Planck's constant alone: one family carries it; GC-4); PS 8 (the converse of (16): one example); PS 25's "generally ≠" (no general statement). · PS 11: (37) to (40); the repository README's line for the page ("a bounded region and Planck's constant alone give no smallest step"), 6.3 row 3, Section 8 | one two-mode family on one Form | WIDER than its carrier until GC-4 · PS 8: (15), (16): \|A\| ≤ B; "The converse need not hold" | by hand; the converse: one example (MS (44)) | the converse clause WIDER than its carrier · PS 25: (45), (46): the finite domain and its profile route | by hand; `ruler_floor` its all-space translate instance | at strength as a route; (45)'s "generally ≠" has no general statement (PS 25 stands in the same line of the SPEC; the queue names PS 11 and PS 8) · not entered (not in the queue): the SPEC's "*Out of date:* PS 27, 28." and its line on the words of the words list in the published prose.
````

### 34. `GR\FOR_CHRIS_WHEN_HE_RETURNS.md`, line 784, C15-3, 12.4, item 19 (after item 18)

Kept (item 18's last line):

````text
   - *Said in so many words, the SPEC's own line under its list:* Nothing on this list weakens a result. NR-3, NR-6 and NR-9 narrow published sentences to their carriers and are told above; NR-4, NR-5, NR-10 and NR-11 bring sentences up to stronger carriers; NR-6 also adds Theorem B at N clock rates.
````

Added, on lines of their own:

````text
19. **Your published page "Minimum Collapse Step in an Accessible Region" (Bridge/Minimum-Collapse-Step, version 1.0, release v2.8.0, DOI 10.5281/zenodo.24629949): published sentences weaker than their carriers, and three wider ones that wait on the general forms** (each needs your yes; nothing published changes; from the next-release list of its SPEC, `TR\docs\collapse-minimum-step\SPEC.md`, and the rows of its PORT table that the list names, word for word: PS is the page's section and equation, then its published statement | its carrier today | its strength; *added by SERIES-ALIGN-15 at 04:41*):
   - **Weaker, the SPEC's line:** *Weaker:* PS 1 to 5 (strict: no step meets the floor; `least_step_bound` and `ms25_strict` are in ROOT-L, not yet public); PS 4 and 22 (the class floor is never reached; at least 5/4 times it in time, scratch until frozen); PS 12 and 15 (in time the band floor is sharp and attained, and MS (41)'s zero is exactly it); PS 16 (the floor never reached; no least step common to every observer); PS 19 and 20 (how each observer's step reads for every other, and exactly when a set reads one: derived, checked and fixed; epochs unchanged).
   - **The ≥ bounds (the carriers are strict):** PS 1: Result box, (26), (27), the final theorem: r + c\|Δt\| ≥ (1 − η_max)ħc/E_cap > 0 on A1 to A7 | `ms26`, `uniform_floor`, `observer_class` (public); `least_step_bound` (ROOT-L) | WEAKER: the carrier is strict; no step meets the floor · PS 2: (25) per packet | `packet_step`; `ms25_strict` | WEAKER (strict) · PS 3: (29) to (31), Euclidean and η_max = 0 forms | `euclidean_step` with the strict forms | WEAKER (strict) · PS 5: (33) pure space under A5 | `packet_step` at t = 0; `ms25_strict` | WEAKER (strict)
   - **MS (32): the class floor is 5/4 times higher** (`class_floor_strict`): PS 4: (32) pure time, no A5 | `pure_time`; `pure_time_five_fourths`, `class_floor_strict` (scratch, checked) | WEAKER: at least (5/4) times each bound, per packet and for the class · PS 22: 7.1: "a lower bound, not an exact universal tick or a proven attained infimum across all physical states" | `class_floor_strict` ("not the least pure-time step of the class, nor its infimum") | WEAKER
   - **"A factor of π, conservative": the sharp floor is attained** (`class_tick_attained`, CHECK-DERIVE-TICK; the SPEC's carriers DERIVE-TICK R1, R2, R7): PS 12: (41) to (43): "The exact time is larger by a factor of π, consistent with a conservative inequality" | `ms41`, `ms41_facts`, `route_not_least` (SPECIFIC); DERIVE-TICK R1, R2 | WEAKER: t* = π/(2Ω) is exactly the sharp band floor 2·arccos(0)/Δω, attained (half the action at each end) · PS 15: 5.6: "The numerical coefficients are conservative bounds, not claims of optimal sharpness." | in time: DERIVE-TICK R1, R2, R7 (sharp, attained) | WEAKER in time; in space and time sharpness not derived
   - **"Not derived" for a common minimum: DERIVE-STEP-OBS derives that none is common to every observer, with the exact condition for a set:** PS 19: 6.3 row 7: "The same positive minimum applies to every observer and every epoch." "Not derived." | 3.3 (SO-MERGE, SO-INTERVAL) | WEAKER for observers; for epochs unchanged (`granularity-the-grain` a6) · PS 16: 5.6: "It does not establish equal steps, an integer coordinate lattice, a common cosmic clock, or an attained global minimum over all possible profiles." | `class_floor_strict`; 3.3 (ii), (iv) | WEAKER: the floor is shown never reached; no least step is common to every observer, with the exact condition for a set · PS 20: Section 1: "Both are expressed in one observer's clock and rulers."; 6.3: "The cap and admissible class may depend on observer and comparison interval." | 3.2 (SO-READ) | WEAKER: how every part converts is derived
   - **Wider, pending the general forms, not narrowings** (each would narrow a published sentence only if the general forms do not carry it, and only with your yes; DERIVE-GC returned at 04:28 PST, not yet checked, and CHECK-DERIVE-GC is running; until its check each is listed as pending. The SPEC's line:) *Wider:* PS 11 (a bounded region and Planck's constant alone: one family carries it; GC-4); PS 8 (the converse of (16): one example); PS 25's "generally ≠" (no general statement). PS 11: (37) to (40); the repository README's line for the page ("a bounded region and Planck's constant alone give no smallest step"), 6.3 row 3, Section 8 | one two-mode family on one Form | WIDER than its carrier until GC-4 · PS 8: (15), (16): \|A\| ≤ B; "The converse need not hold" | by hand; the converse: one example (MS (44)) | the converse clause WIDER than its carrier · PS 25: (45), (46): the finite domain and its profile route | by hand; `ruler_floor` its all-space translate instance | at strength as a route; (45)'s "generally ≠" has no general statement (PS 25 stands in the same line of the SPEC; the queue names PS 11 and PS 8.)
   - Not entered here (not in this pass's queue): the SPEC's "*Out of date:* PS 27, 28." and its line on the words of the words list in your published prose.
   - *Said in so many words (item 9 of the physics instructions):* nothing on this list weakens a result, and nothing of your text is changed. The weaker entries bring your published sentences up to their carriers: the bounds are strict, the class floor is never reached, the sharp floor is attained, and no least step is common to every observer. Each wider entry would narrow a published sentence only if the general forms do not carry it, and only with your yes.
````


## 2. Each item's state

| Item | State | Where |
|---|---|---|
| C15-1 | **Applied** | `granularity-the-grain` SPEC: F.3's "Already proved" (row 4) and the cards line (row 7): `ms25_strict`, `least_step_exists`, `least_step_bound`, `least_step` built, local only (ROOT-L's `LeastStep.lean`, LEAST-STEP-2, kernel replay exit 0; not imported by the library root), not in release 1.2.0; the release they would join: the next release of `particle-reconstruction-lean-proofs` after v1.2.0, through `lib-lean` T.3 (no version number on file; `lib-lean` T.2 lists `MinimumScale`'s two files, `LeastStep.lean` and `InsideSource.lean`, as not yet public); `pure_time`, `calibrated_packet`, `common_frequency`, `smaller_action_same_pairing`, `rescaled_comparison` stay public (all five found at the tag). The same claim stood in `object-granularity`'s PORT line for the Lean of 3.5 (row 20: eleven names, none at the tag). The grain SPEC's Lean table, first row, names no release: unchanged. `collapse-minimum-step` H2 marked applied (row 24) |
| C15-2 | **Applied** | `object-granularity` 3.5 holds (a) the lengths of one step with MS A3 to A7 and their labels, (b) CB-INSIDE's restatement, (c) the literal separation; `collapse-minimum-step` cites them (its 3.1 already calls 3.5). Each decision with both SPECs' lines: `collapse-minimum-step` H1 (row 23), its line with the neighbours (row 22), `object-granularity` 3.5's head (row 15). By the build order of 00:55 (`object-granularity` row 22, `collapse-minimum-step` row 61) and by that of 04:36 (rows 24 and 27 of one cycle): the same holder (section 3) |
| C15-3 | **Entered** | HANDOFF (one line, row 33) and FOR_CHRIS 12.4 item 19 (row 34), with the SPEC's texts word for word: the Weaker line and its PS rows 1 to 5, 4 and 22, 12 and 15, 19, 16 and 20, under the queue's four heads; the Wider line and its rows 11, 8 and 25 as pending the general forms (DERIVE-GC returned at 04:28, unchecked; CHECK-DERIVE-GC running), not as narrowings. Not entered, not in the queue: "*Out of date:* PS 27, 28." and the words line. The queue's carrier for "a factor of π" is `class_tick_attained` (CHECK-DERIVE-TICK's table; the SPEC's carriers: DERIVE-TICK R1, R2, R7); both named. The reading copy rebuilt |
| C15-4 | **Searched; no live file to change** | Section 4 |
| C15-5 | **Applied** | the PM's decision, with the decision's line at every place: `granularity-the-grain` holds GP-3, c3, c4 (rows 1 to 3, 5, 6, 8 to 12: holder table, cycle line, Requires, U-iv's carrier, 3.4's head, the cards line, a held entry among the function cards pointing to the derivation's section 11 and the three FROZEN rows, the Lean table, list (c) with its number (3) left, H2); `object-granularity` cites them (rows 14, 16 to 19: "Proves here" N = 2, the three cards' heads with their text kept, list (c) 2 + 1 conditional + 1). The build order the decision rests on changed at 04:36 (section 3) |
| C15-6 | **Applied** | `space-spin` card S1 (rows 26 to 31): MERGE-SPIN-GAP1's six lines of 5 (a), word for word; a GAP sentence (5 (b)): GAP 1 CLOSED (`smoothExhaustion_proved`; CHECK-SPIN-GAP1; `leanchecker` exit 0), GAPs 2 to 5 unchanged; the frozen goal discharged as frozen on `PCar` with `PL` (`round_character_spectrum_goal_pilot`); `smoothExhaustion_complex` for every complex λ. **The C11-5 clause (C14-4): in place**, the parenthesis whole as FIX-SPIN-BRIDGE section 5 gives it, and "Code: (1) GAP: Δ_K" gone (CHECK-SPIN-GAP1 section 11 still names both as waiting; it was written at 04:06 from an earlier reading of the SPEC, which SERIES-ALIGN-14 had changed at 03:49). Listed, not this pass's: section 5, item 3 |


## 3. The build order under the holder decisions (C15-2, C15-5): for the project manager

- **The queue's test** is the build order: the earlier document in `plan\BUILD_ORDER.md` holds. The decision of C15-5 (03:50) rests on the order as made at 00:55 (now `plan\BUILD_ORDER.md.before_tools3`): `granularity-the-grain` row 6 (READY, "the plan's entry only"), `object-granularity` row 22 (in a cycle), `collapse-minimum-step` row 61 (READY, "the plan's entry only"). That order was made before either SPEC was written (`granularity-the-grain` at 02:53, `collapse-minimum-step` at 03:49), so it read neither.
- **PLAN-TOOLS-3 made the order again at 04:36** (HANDOFF, 04:38), reading both SPECs: `object-granularity` row 24, `collapse-minimum-step` row 27, `granularity-the-grain` row 28, all three "(cycle)" in the one cycle that runs from row 9. Its own words: "**A cycle** is reported and never broken: its entries stand together in the order, to be built together." The grain SPEC said as much before this pass: "The cycle `BUILD_ORDER.md` shows for `object-granularity` is at the level of files (its 3.7 cites this document)."
- **C15-2** gives the same holder under both orders (`object-granularity` first in each): applied.
- **C15-5** is applied as the project manager decided it, and `plan\FROZEN.json` carries it since FREEZE-MERGE-2. Under the order of 04:36, read row by row, `object-granularity` (24) comes before `granularity-the-grain` (28), which would give the other holder; read as one cycle, neither comes first, and the build order alone does not decide. The decision's line names both orders at every place, so the files say exactly what the decision rests on. **For you:** whether C15-5 stands under the new order (on SERIES-ALIGN-4 G1, the granular premise held by `granularity-the-grain`), or how "earlier" reads inside one cycle. Nothing else here waits on it.


## 4. C15-4: the 28 November finding on ħ

**Searched** (Grep on TR and GR, case ignored; never a disk search): `cut off,? not rounded|cut off rather than rounded|is cut off|it is cut off|\.\.\.56[45]|…56[45]|1\.054571817646156[45]`; then `(cut off.{0,80}round|round.{0,80}cut off|\.\.\.56[45]\b|…56[45]\b|ending in .{0,5}56[45]|1\.054571817646156[45]\b)`; then `truncat` and `cut off` within 120 characters of ħ, "not rounded", "(5) prints", "calls it rounded"; then every `1.05457181764615…` within 150 characters of "round", "cut" or "trunc". Each hit was read.

- **Live working files that repeat the finding:** one, `TR\docs\collapse-minimum-step\SPEC.md`, at three places (objection 18, line 304; For the controller H6, line 322; For the author, line 338), and each already carries the correction beside it, as written at 03:49. Nothing to add.
- **Logs:** `GR\HANDOFF.md` line 1411, the project manager's entry of 03:50, which is the correction itself.
- **Generated:** `TR\catalog\statements_words.jsonl` line 1471, the entry `MEM:minimum-collapse-step` (made at 04:36 from the memory note): it carries the finding, "(3) eq. (5) prints hbar ending in ...564 and calls it rounded: it is cut off (rounded: ...565, as its own code prints)", without the correction, which the memory note holds at its line 29, past the part of the note the entry gives. Made by `tools\make_catalog.py`; not run, not edited.
- **Archives and backups:** `TR\catalog\statements_words.jsonl.before_tools2` and `.before_tools3` (line 1471); `GR\specs\general_reach_stop1\catalog\statements_words.jsonl`, `general_reach_stop1_r2\…` and `general_reach_stop1_r3\…` (line 1469).
- **Hits that do not repeat it** (each agrees with the correction): `TR\library\ANCHORS_candidate.md` and `ANCHORS_candidate2.md` ("AGREES (correctly rounded)" for the page's 1.0545718176461564), with their JSON and build script; `OBJECT_COLLAPSE_v0.2_candidate.md`, `v0.3_candidate.md` and `FIX_LOG.md` (ħ written at more digits, "II-M gives 1.0545718176461564"); `SOURCE_FILE_ERRATA.md` line 377 (II-M's 1.0545718176461564 "correct at every digit shown"); the rows on `Numerics.q_si_values` (DIFF-30) in `plan\PROOFS.json` and the catalog (another page's printed …565 is the binary64 form; the correctly rounded value is …564); the queue itself.
- **Outside TR and GR:** the memory note, corrected by the project manager (its line 29).


## 5. For the project manager (listed, not changed)

1. **C15-5 under the build order of 04:36** (section 3).
2. **Lines that still give C15-2's statements to `collapse-minimum-step`** (not in the queue): `units-distance-velocity` SPEC lines 15 ("`collapse-minimum-step` (the four lengths of a step)"), 40, 70 and 96; `attr-exclusion` SPEC line 104 ("its home is `collapse-minimum-step`"). Of the same kind, not among H1's three: `units-distance-velocity` line 38, "The floor is `granularity-the-grain`'s (msg_1400) and `collapse-minimum-step`'s (GRN-20, GRN-25)", while `object-granularity` 3.5 states the floor (GRN-20, GRN-25).
3. **C15-6, not this pass's** (the queue's words):
   - the catalog's verdict: `plan\PROOFS.json` line 5898, the row `ROOT-L:Patterns/Finite/Targets.lean:Patterns.Finite.Targets.round_character_spectrum_goal`, still `"state": "frozen"`, `"review": null` (MERGE-SPIN-GAP1 5 (d) gives the texts); `plan\LISTS.md` lines 1185 and 1456 (the hand-back's 1138 and 1403, before the lists were made again at 04:36) still list the goal as "frozen, proof not yet written";
   - the draft's Lean texts that still call GAP 1 open, for LEAN-WRITER-3 (MERGE-SPIN-GAP1 5 (c), lines of the merged draft): the module note 51, 82, 89 to 92, 105 to 111, 118 to 119; the docstring of `round_character_spectrum_poly` 1266 to 1273; the section note 1291, 1296; docstrings 1707, 1715, 1725, 1784, 1795 to 1799, 2004, 2105, 2136, 2161 to 2162; comments 3592 to 3594, 3627 to 3638; and the one step not yet a Lean statement (5 (e));
   - reports that call GAP 1 open, as history: CHECK-SPIN-BRIDGE sections 14 and 15; FIX-SPIN-BRIDGE_HANDBACK sections 3, 4 (item 1), 7 and 8.
4. **The grain SPEC, stale beside C15-5** (not in the queue): "*To freeze:* g1 and g2 here (after C10-7)" and list (c)'s "frozen after C10-7", while `plan\FROZEN.json` now carries g1 (`distinguishable_finite_action`) and g2 (`packet_scaling`) with `doc` = `granularity-the-grain`.
5. **`object-granularity`'s cards c3 and c4** keep their earlier forms, marked as citations; the holder's forms are the derivation's section 11 (FREEZE-MERGE-2, section 5, noted the same).
6. **The catalog's memory entry** (section 4): its next run gives the corrected note only if it reads the note past its line 29.
7. **The plan programs** (not run): `object-granularity`'s list (c) now reads "2 + 1 conditional + 1 after its derivation"; `granularity-the-grain`'s list (c) keeps "(3)"; `collapse-minimum-step` H1 and H2 now say decided and applied; `space-spin`'s list (c) S1 entry changed (row 29). Their next runs pick these up.
8. **C15-3 after CHECK-DERIVE-GC:** HANDOFF's 04:28 entry gives DERIVE-GC's findings on PS 11 and PS 8; once checked, each wider entry becomes either carried or a narrowing for the author's yes.
9. **The backups:** `SPEC.before_align15.md` beside each of the four SPECs; in GR, `HANDOFF.before_align15.md` and `FOR_CHRIS_WHEN_HE_RETURNS.before_align15.md`; the old reading copy in the work folder.


## 6. The check script, the word check, and the files

`check_align15.py` (run `python -I -B -X utf8 check_align15.py` in `SERIES-ALIGN-15_work\`), its output at its last run, 04:53 (`check_align15_output.txt`; the run of 04:47 gave the same, with 2 lines of other writers):

```
PASS  HANDOFF other writers
         above the heading, other writers changed or added 4 lines since the backup (['replace']); from the heading on, the file is the backup with this pass's line
PASS  1. 34 edits in 6 files: each new text once; each replaced text gone; undoing them gives the backups
PASS  2. every quoted text stands in its source (47), the five neighbour lines at the line numbers given (True)
PASS  3. release 1.2.0 at its tag: the five public (missing: []); none of the eleven there (found: []); no LeastStep.lean or InsideSource.lean ([]); its MinimumScale files: ['Action.lean', 'Bridge.lean', 'Forms.lean', 'Fundamental.lean', 'Geometric.lean', 'Pairing.lean', 'Targets.lean', 'Units.lean']
PASS  4. C15-6: the C11-5 parenthesis whole (True); "Code: (1) GAP: Δ_K" gone (True); the hand-back's six new texts once each (True); GAP 1 CLOSED stated (True)
PASS  5. HANDOFF: this pass's line last under the heading, only next-release lines below it (True); FOR_CHRIS: item 19 after 18 in 12.4 (True); the reading copy written after the file and holding item 19 (True)
PASS  6a. listed words in this pass's own words: 0 []; in quoted texts only: []
PASS  6b. the project's check_words.py, each file against its backup: new hits 0
         GRAIN     hits before    0, after    0; new: none
         OG        hits before    1, after    1; new: none
         MS        hits before    0, after    0; new: none
         SPIN      hits before    3, after    3; new: none
         HANDOFF   hits before  221, after  221; new: none
         FORCHRIS  hits before   26, after   26; new: none
PASS  7. files written: 13 (6 files, 6 backups, the reading copy), none in a forbidden place
ALL PASS
```

Files in `TR\reviews\SERIES-ALIGN-15_work\`: `check_align15.py` and `check_align15_output.txt`; `rows.json` (every row with its line, old and new text); `cw\` (the word check's outputs, before and after); `check_report.py` and `check_report_output.txt` (section 1 of this report against `rows.json`); `FOR_CHRIS_WHEN_HE_RETURNS.before_align15.html`, `html_time.txt` and `html_kicker.txt`.
