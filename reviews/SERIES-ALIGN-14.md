# SERIES-ALIGN-14: the fourteenth consistency pass (the queue `specs\SERIES_ALIGN_14_QUEUE.md`)

State: DONE. Files written Sun 6 December 2026, 03:49 PST (by `date`); the reading copy rebuilt at 03:50 PST (by `date`); this report composed at 03:52 PST (by `date`) by `SERIES-ALIGN-14_work\compose_report.py` from the rows of `rows.json`, the sources of `edits.json`, the check's output and the word check's output, after the check script passed; the prose is the agent's. Read: PHYSICS_RULES (7 to 14, as handed) and PROOF_GATE.md whole; the queue (C14-1 to C14-9); SERIES-ALIGN-13's report whole and its work folder (`build_edits.py`, `apply_align13.py`, `check_align13.py`, `compare_cw.py`, `compose_report.py`); SPEC gr-doc12-real-systems whole; SPEC gr-doc10-causal-boundary whole; SPEC gr-doc9-round-star (its next-release list, PORT, "For the controlling session", "For the author"); SPEC gr-doc5-at-once (its next-release list, physics item 8's premises, PORT, "For the controlling session", "For the author"); SPEC space-spin (its state line and card S1); `reviews\FIX-SPIN-BRIDGE_HANDBACK.md` whole; `docs\cosmo-closure\derive\EDGE_CLOCK.md` (state, the project manager's note, sections 2 and its premise table, every line naming "Document 10"); `GR\doc10\derive\BEYOND_GENERAL.md` at its lines on 3.3 (vi), T2.3 and T6.1; the published Document 12 (visible text of the site clone's page: 3.3 (iii), (iv), 3.5 (i) to (vi) and its no-Lean line) and Document 10 (3.2 (i) to (vii), 3.3); the public Lean at tag `gr-site-v2.24.0` by `git show` (read only): `Proofs/Instances/RealSystems.lean` (module text, the docstring and statement of `mercury_cassini_every_bounded_rulers`) and `Proofs/General/Merge.lean`; `tools\plan_status.py`, `spec_lists` (read only); the end of `GR\HANDOFF.md`; `GR\FOR_CHRIS_WHEN_HE_RETURNS.md` 12.4; `GR\FOR_CHRIS_UPDATE_tools\make_for_chris_html.py` in part; the author's msg_1408 (both archives, whole), msg_1228, msg_1196 and msg_1397 at their quoted sentences.

- **Applied:** C14-1 (after reading the carriers: section 3), C14-3, C14-4, C14-9. **Entered** in the next-release list: C14-2, C14-6, C14-7. **Listed, no edit:** C14-8 (for freeze round 3). **Not this pass's:** C14-5 (done by the project manager at 03:36).
- **6 files changed, 22 rows** (section 1: 15 edits, 4 state sentences, 3 appended lines), each file backed up first beside itself (`.before_align14` before the extension; the derivation `EDGE_CLOCK.md.before_align14`; the pre-pass sha256 of each is in `rows.json`, and the check compares it with the backup):
  - `TR\docs\gr-doc12-real-systems\SPEC.md` (7 rows), backup `SPEC.before_align14.md`;
  - `TR\docs\gr-doc10-causal-boundary\SPEC.md` (4 rows), backup `SPEC.before_align14.md`;
  - `TR\docs\space-spin\SPEC.md` (4 rows), backup `SPEC.before_align14.md`;
  - `TR\docs\cosmo-closure\derive\EDGE_CLOCK.md` (3 rows), backup `EDGE_CLOCK.md.before_align14`;
  - `GR\HANDOFF.md` (3 rows), backup `HANDOFF.before_align14.md`;
  - `GR\FOR_CHRIS_WHEN_HE_RETURNS.md` (1 rows), backup `FOR_CHRIS_WHEN_HE_RETURNS.before_align14.md`;
- **The reading copy** `READING-COPIES\FOR_CHRIS_WHEN_HE_RETURNS.html` rebuilt with `GR\FOR_CHRIS_UPDATE_tools\make_for_chris_html.py <in.md> <out.html> "<kicker>"`. Before the rebuild the tool was run on the pre-pass Markdown file (`FOR_CHRIS_WHEN_HE_RETURNS.before_align14.md`) with the old copy's own line under the title (SERIES-ALIGN-13's): its output was the old copy byte for byte (`cmp`). The old copy is kept as `SERIES-ALIGN-14_work\FOR_CHRIS_WHEN_HE_RETURNS.before_align14.html`. The new line under the title: "Reading copy of GR-Dec 3\FOR_CHRIS_WHEN_HE_RETURNS.md, made 6 December 2026, 03:50 PST. The Markdown file is the source. Newest: Part 12 (nothing is required of you; four questions wait, each with its default; my corrections come first); in 12.4, items 16 to 18 are new for your next release (Documents 12, 9 and 5; item 16 names a published watering down in Document 12, and two of its lines wait on their derivations)." 17 parts in the contents, no duplicate ids.
- **How.** `build_edits.py` cuts every placed text from its source and checks it there (69 sources: the SPECs' next-release items, a4 and titles; FIX-SPIN-BRIDGE's section 5; the author's words from both archives; the published pages' visible text; the public Lean at its tag) and writes `edits.json`; `apply_align14.py` checked that every old text occurs exactly once in its file at the moment it is applied and that card S1 then reads the hand-back's parenthesis whole, backed up and wrote each file, each read again just before it was written (no other writer in between), and wrote `rows.json`. HANDOFF.md was written by an append only: its last non-empty lines were the next-release lines under the heading (the heading had moved from line 1408 to 1411 during the reading: the project manager's log lines stand above it).
- **Not touched:** the live axioms folder; any Lean file; any instruction, hook or config file; HASHES.sha256, RELEASE.md, .zenodo.json, CITATION.cff; anything published (the site and the public Lean: read only, the Lean by `git show` at the tag); the folders where agents write now (`object-granularity\derive`, `gr-doc11-beyond\derive`, `gr-doc12-real-systems\derive`, `force-electrostatic-overlap`, `hk-gaps`, `hk-verification`, `collapse-minimum-step`, `freeze_cores`, `plan`); the SPECs of Documents 9 and 5 (read only); no generator `tools\make_*.py` run; no Downloads folder opened or listed; no search from the home folder or a drive root. No build, no Lean run.
- **Checks.** `check_align14.py` passes (section 5). The project's `check_words.py` on each changed file and on its backup gives the same hits before and after, in every file (`SERIES-ALIGN-14_work\cw\`); the check script finds no listed word of the brief in the added texts; the only listed word in quoted texts is the id `gr-field-equations` inside two SPEC texts (Document 12's N6 and a4).


## 0. No watering down (item 9 of the physics instructions)

- **Weakened: nothing.** No result on file is written weaker than before. C14-1 cites, in Document 10's SPEC, a decision on file that the SPEC said was not on file; C14-4 brings card S1 up to the proved bridge and the proved leaf; C14-9 corrects where a result is cited, with no result changed; C14-3 turns a question into a told line, and every statement of Document 12's SPEC about the round still setting stays as it was (P21, O6, T.5: a HYPOTHESIS of the reading, SPECIFIC in the arrangement, flagged); C14-2, C14-6 and C14-7 are entries in the next-release list, and nothing published changes.
- **Narrowed, said in so many words** (entries for the release, each the SPEC's text, each needing the author's yes; nothing here narrows a file):
  1. Document 5 (C14-7): NR-3 (the named time written as one time: narrowed to the family whose moments are the moment), NR-6 (the readings at N clock rates: two readings narrowed to their carriers) and NR-9 ("Theorem T generalizes the pair result": it does not contain it). Each carries the SPEC's own "Told, item 9". The premise of general relativity NR-3 touches is (RS), the relativity of simultaneity in the form general relativity uses it (SPEC gr-doc5-at-once, physics item 8, 1); the burden stays on it, and nothing here moves it. For NR-6 and NR-9 the SPEC's texts name no premise of general relativity, and none is named here. NR-1 (the title, wider in two readings) is the author's decision, with him (block 9).
  2. Document 9 (C14-6): NR-7 adds to the subtitle the two HINT premises (H-P with the law at infinite distance for law (T); premise 4 for the rulers) that the claim box and the header already name; it narrows a reading of the title, not a result. For his review of the final titles.
  3. Document 12 (C14-2): N5 (the seven every-rulers sentences without R-b's class of slopes) and N7 (the grid figures, approximations, under msg_1196 item 5) are entered as **pending a3 and a9, not as narrowings**, as the queue says: each would narrow a published sentence only if its derivation does not carry it, and only with his yes; a3 is DERIVE-RB-SLOPE, running. The SPEC's own N7 text says what it would narrow ("by how much" for requirement (ii)); that text is quoted word for word under the pending heading.
- **A published WATERING DOWN, entered for the next release (C14-2, Document 12's N6):** NU-1 (HTML line 1212), NU-2 (1213) and NU-3 (1214) of the published Document 12 (v2.24.0) and their B.2 rows say "not yet understood" of the rulers, while the change of the rulers between every two observers is on file (the bridge), against the author's msg_1228 ("We already showed this, it's just f dot dr."). Why it is weaker: the page withholds a result on file. The replacement: the SPEC's a4, word for word (what is on file, and the platforms' own rods for a body that turns or is flattened, or for bodies of comparable amounts, as a derivation by the author's method). The SPEC names no premise of general relativity for this line, and none is named here. FOR_CHRIS 12.4 item 16 tells the author in so many words.
- **Strengthened here:** C14-1 (Document 10's SPEC: "none on file" becomes the decision on file, with every condition of its carrier); C14-4 (card S1: the bridge proved at every point of S³, the leaf proved, Code (1) no longer a GAP); in the release texts, Document 12's N1 to N4 and N6, Document 9's NR-1 and NR-3 to NR-6, Document 5's NR-2, NR-4, NR-5, NR-7, NR-8, NR-10, NR-11 and NR-12 (published lines weaker than the files, each brought up to them at the next edition).
- **C14-3, said in so many words.** The question that stood in Document 12's SPEC asked the author's yes by name to the round still setting carrying the title's exclusion until a6 is derived; it is not asked, by the project manager's decision (03:25), and the line now tells it and points to a6. The author's msg_1408 is quoted exactly from the archive (both copies are the same file byte for byte): its word is "unnecesary", where the queue writes "unnecessary"; the archive's spelling is placed. msg_1408 answered the session's question 2 on msg_182 ("Does falling freely ... a net force?"), not B-1; the told line says so, and quotes his next sentence, "She should apply the general answer here." Nothing rested on the question; no result of Document 12 changes; the title stands as published, with its subtitle naming the round still Sun.


## 1. Every change, with its file, its line and the exact old and new text

Line numbers are those of the files as written at 03:49. A state sentence is appended to the file's state line; HANDOFF's three lines are appended at its end, under the heading "### Next-release list (SERIES-ALIGN-11)".

### 1. `TR\docs\gr-doc12-real-systems\SPEC.md`, line 47, C14-3, T.1, the row of 3.5 (iv′): B-1 no longer a question

Old:

````text
flagged by RULERS_ALL 12.3 and CHECK-RALL 9.4: question B-1)
````

New:

````text
flagged by RULERS_ALL 12.3 and CHECK-RALL 9.4: B-1, told, not asked; a6 makes the setting an instance) *[SERIES-ALIGN-14 (queue C14-3): this was "question B-1"; see "For the author".]*
````

### 2. `TR\docs\gr-doc12-real-systems\SPEC.md`, line 155, C14-3, list (b): 0

Old:

````text
**(b) Not solvable without a hint (1).** B-1, in full under "For the author".
````

New:

````text
**(b) Not solvable without a hint (0).** B-1 is told, not asked, under "For the author": a6 closes it. *[SERIES-ALIGN-14 (queue C14-3, the project manager's decision of 6 December 2026, 03:25 PST): before this pass this list held one item, B-1, a question for the author, given in full under "For the author"; it is told there now, and this list holds none.]*
````

### 3. `TR\docs\gr-doc12-real-systems\SPEC.md`, line 276, C14-3, for the controlling session, item 1: what the plan program reads

Old:

````text
its list (b) declares 1 (B-1, a question for the author; it blocks no derivation: every item of (a) runs without it)
````

New:

````text
its list (b) declares 0 (B-1 is told, not asked, and points to a6: SERIES-ALIGN-14, queue C14-3; before that pass it declared 1, B-1 as a question for the author, which blocked no derivation)
````

### 4. `TR\docs\gr-doc12-real-systems\SPEC.md`, line 280, C14-3, for the controlling session, item 2

Old:

````text
2. **For FOR_CHRIS (Part 9.6, beside Document 7's item 4):** B-1 below;
````

New:

````text
2. **For FOR_CHRIS (Part 9.6, beside Document 7's item 4):** B-1 below, now told, not asked (SERIES-ALIGN-14, queue C14-3), with nothing to answer;
````

### 5. `TR\docs\gr-doc12-real-systems\SPEC.md`, line 287, C14-3, for the author: the head

Old:

````text
**One question (B-1).**
````

New:

````text
**Told, not asked (B-1).**
````

### 6. `TR\docs\gr-doc12-real-systems\SPEC.md`, line 287, C14-3, for the author: the told line in place of the question

Old:

````text
Do you say yes, by name, to the round still setting carrying Document 12's exclusion until that general statement is derived, as you said yes by name to Worked Example II (msg_1429)? With your yes, the title stands as published. Without it, the exclusion stands as a statement about a round still Sun with the source's other rows kept, and the title's claim waits on a6.
````

New:

````text
*[SERIES-ALIGN-14 (queue C14-3): the question that stood here, your yes by name to the round still setting carrying Document 12's exclusion until the general statement is derived, is not asked.]* Not asked, by the project manager's decision of 6 December 2026, 03:25 PST: the proof gate asks for the general case, and a6 (G12.1 to G12.3 for an arrangement that is not round and not still, so that the round still setting becomes an instance) closes this specific case whatever the answer would be. Your words, given to another question of the same kind (the session's question 2 on msg_182, on falling freely and a net force): The author (5 December 2026, msg_1408): "I think this is an unnecesary question to answer. I think the math has already answered it. She should apply the general answer here." Until a6 is derived, the setting stays what this file names it: a HYPOTHESIS of the reading, SPECIFIC in the arrangement, flagged (P21, O6, T.5), and stated on the published page (3.5 (iv′), (v)); nothing published changes here.
````

### 7. `TR\docs\gr-doc12-real-systems\SPEC.md`, line 3, state sentence

Old: none.

New:

````text
**Changed Sun 6 Dec 2026, 03:49 PST (by `date`)** by SERIES-ALIGN-14 (`reviews\SERIES-ALIGN-14.md`): C14-3 (B-1 told, not asked, pointing to a6, with the author's msg_1408 quoted exactly from the archive; list (b) now declares 0, where the lists above and the last paragraph give 1, as this file was written; the four other places that called B-1 a question changed with it; nothing else changed). The state before this pass is `SPEC.before_align14.md` beside this file. Nothing derived; no build.
````

### 8. `TR\docs\gr-doc10-causal-boundary\SPEC.md`, line 189, C14-1, physics item 8, 6: the head

Old:

````text
6. **The observations that could decide** (none made; none on file).
````

New:

````text
6. **The observations that could decide** (for form (b), held with the clock step and the free paths: made, and on file, (a); for the rest: none made, none on file). *[SERIES-ALIGN-14 (queue C14-1): this was "(none made; none on file)". Document 12 (`gr-doc12-real-systems`), published in the same release as this page, carries the decision of form (b) that (a) now cites.]*
````

### 9. `TR\docs\gr-doc10-causal-boundary\SPEC.md`, line 190, C14-1, physics item 8, 6 (a): Document 12 cited as the decider of form (b)

Old:

````text
This tests (7a)'s number, not (14), whose observers on platforms hold 𝓜/f (E1, part 5 (a)).
````

New:

````text
This tests (7a)'s number, not (14), whose observers on platforms hold 𝓜/f (E1, part 5 (a)). *[SERIES-ALIGN-14 (queue C14-1; SPEC gr-doc12-real-systems, physics item 8, its last row, and "For the controlling session", item 3; the carriers read: Document 12 as published, 3.3 (iii), (iv) and 3.5 (iv′) to (vi), and `Proofs/Instances/RealSystems.lean` at tag `gr-site-v2.24.0`; this page's 3.2 (i) to (vii)): **Decided, for form (b) held together with the clock step and the free paths.** Document 12 (v2.24.0, 3.5 (v), with (iv′)) excludes it by Mercury's orbit and the Cassini light time. The object is this page's form (b): Document 12's 3.5 (v) holds "Einstein's one fixed number (his object (2)), held in the law each observer on a platform writes, g·s² = G𝓜", the law of this page's 3.2 (i) with α_i = β_i = 1, the area radius keeping the bridge's factor 1, which 3.3 locates in (7a). Its carriers: G12.1 to G12.3 (`Proofs/General/RulersAll.lean`, GENERAL in the rulers, REV-16) and their instance `mercury_cassini_every_bounded_rulers` (REV-16), with the fixed-number clock rates and the step from the free paths to the turns and the light time in Document 12's physics proof 7.1 (no Lean statement of their own). Every condition of the carrier goes with it: the clock step (A3.1, A3.2, DERIVED) and the free paths (with R, HINT); every rulers of the family, R4's line, and every rulers Y = 1 − γ_P·u + u²·k(u) that tends to 1 at infinite distance with |k| ≤ K: at least 3591 standard uncertainties for K ≤ 20.4 and at least 5 for K ≤ 2.25 × 10⁵ with Cassini read at its rays, which pass the Sun at 1.6 R_S or more (R-b, HYPOTHESIS, IMPORT of the source's analysis; for γ_P > −1 only within its class of slopes, every slope below 753780.3 at these K, seven significant digits shown, and for every γ_P ≤ −1: Document 12's 3.5 (iv′) and its N5, with its a3 running), and the same for K ≤ 227 and K ≤ 2.20 × 10⁶ across Mercury's orbit with Cassini's γ_P read as the light time's pure coefficient (R-a, IMPORT, comparison side), each K rounded down, three significant digits shown, as the page and the Lean state them; Mercury a probe about the Sun alone, round and still, with the source's other rows kept (IMPORT); the round still setting of G12.1 to G12.3 (Document 12's P21: a HYPOTHESIS of the reading, SPECIFIC in the arrangement, flagged; the general arrangement is its a6); the instance's four NUMERICAL hypotheses, certified outside Lean (REV-16 MC2; Document 12's c1); and Mercury and Cassini as one of Document 12's nine worked examples, with the author for his yes by name (FOR_CHRIS 9.2, item 1). What it does not decide: which surface is an observer's causal boundary, its own surface or one surface for all ((c) below; Document 12 places no causal boundary); form (a) ((b) below); the registration edge, the second surface ((d) below); form (b) without the clock step and the free paths, which the direct test above, ā·R² read on platforms at places of different clock rate, decides alone, and which stays as it is; and neither (14) nor Einstein's 1915 calculation, whose observers on platforms hold 𝓜/f (Document 12, 3.5 (vi)).]*
````

### 10. `TR\docs\gr-doc10-causal-boundary\SPEC.md`, line 98, C14-1, the holder table: Document 12's decision

Old:

````text
| MERGE (M1) to (M7); the return F10.4 | **this row** (F10.1 to F10.4) | held; cited by `unify-gravity` U3.6, `particle-photon` 3.6, `cosmology-list`, the `cosmo-*` rows, `object-collapse`, `collapse-velocity` |
````

New:

````text
| MERGE (M1) to (M7); the return F10.4 | **this row** (F10.1 to F10.4) | held; cited by `unify-gravity` U3.6, `particle-photon` 3.6, `cosmology-list`, the `cosmo-*` rows, `object-collapse`, `collapse-velocity` |
| Form (b), the one fixed number in every observer's law, held with the clock step and the free paths: excluded by Mercury's orbit and the Cassini light time (3.5 (v), with (iv′); G12.1 to G12.3, I12.3) | `gr-doc12-real-systems` (Document 12) | physics item 8, 6 (a) cites it, with every condition of its carrier and what it does not decide *[SERIES-ALIGN-14 (queue C14-1): row added.]* |
````

### 11. `TR\docs\gr-doc10-causal-boundary\SPEC.md`, line 3, state sentence

Old: none.

New:

````text
**Changed Sun 6 Dec 2026, 03:49 PST (by `date`)** by SERIES-ALIGN-14 (`reviews\SERIES-ALIGN-14.md`): C14-1 (physics item 8, 6: the observation that decides form (b) held with the clock step and the free paths is on file, Document 12's 3.5 (v) with (iv′), cited in (a) with every condition of its carrier and what it does not decide; a row in the holder table; nothing else changed). The state before this pass is `SPEC.before_align14.md` beside this file. Nothing derived; no build.
````

### 12. `TR\docs\space-spin\SPEC.md`, line 49, C14-4, card S1, replacement 1 of FIX-SPIN-BRIDGE section 5

Old:

````text
is joined to it by C2 of CHECK-DRAFT-SPACE-SPIN
````

New:

````text
is proved equal to minus it at every point of S³ on that carrier, −Δ_K(F ∘ toLp) = negRoundLap F (`SpaceSpin.roundLaplacian_eq_negRoundLap`; C2 of CHECK-DRAFT-SPACE-SPIN; FIX-DRAFT-SPACE-SPIN; checked by CHECK-SPIN-BRIDGE)
````

### 13. `TR\docs\space-spin\SPEC.md`, line 49, C14-4, card S1, replacement 2 of FIX-SPIN-BRIDGE section 5

Old:

````text
with the open leaf `round_carrier_closed`
````

New:

````text
with the leaf `round_carrier_closed` (proved, B5d of CHECK-SPIN-BRIDGE, carried into the draft)
````

### 14. `TR\docs\space-spin\SPEC.md`, line 49, C14-4, card S1, replacement 3 of FIX-SPIN-BRIDGE section 5

Old:

````text
Code: (1) GAP: Δ_K
````

New:

````text
Code: (1) Δ_K: `SpaceSpin.roundLaplacian`, with −Δ_K = `negRoundLap` on S³ (`roundLaplacian_eq_negRoundLap`)
````

### 15. `TR\docs\space-spin\SPEC.md`, line 3, state sentence

Old: none.

New:

````text
**Changed Sun 6 Dec 2026, 03:49 PST (by `date`)** by SERIES-ALIGN-14 (`reviews\SERIES-ALIGN-14.md`): C14-4 (card S1's Δ_K: the three replacements of FIX-SPIN-BRIDGE's hand-back, section 5 (CB7), in the checker's words: the draft's great-circle Δ_K proved equal to minus the Pilot's operator at every point of S³ on that carrier; the leaf `round_carrier_closed` proved; Code (1) no longer a GAP; nothing else changed). The state before this pass is `SPEC.before_align14.md` beside this file. Nothing derived; no build.
````

### 16. `TR\docs\cosmo-closure\derive\EDGE_CLOCK.md`, line 182, C14-9, section 2's premise table, P10 (line 182 of the queue)

Old:

````text
| P10 | γf = e for every member of one free family | DERIVED for still arrangements (BRIDGE C2; Document 10, 3.3 (vi)) | Q3 |
````

New:

````text
| P10 | γf = e for every member of one free family | DERIVED for still arrangements (BRIDGE C2; Document 6, 3.3 (vi)) *[SERIES-ALIGN-14 (queue C14-9; as SERIES-ALIGN-13 corrected the same citation in the cosmology SPECs, queue C13-6, from SPEC gr-doc10-causal-boundary, "For the controlling session", item 3: the folder `GR\doc10` is Document 11): this was "Document 10, 3.3 (vi)". The energy factors e = γ·f of any observers are Document 6's 3.3 (vi) (F6.18); that e = γ·f is the same at every point of every free path, for an arrangement every part of which is still, is Document 6's 3.3 (iv) (F6.8).]* | Q3 |
````

### 17. `TR\docs\cosmo-closure\derive\EDGE_CLOCK.md`, line 56, C14-9, section 2, "A free family": the same citation (found by this pass)

Old:

````text
one energy factor γ·f = e for every member (BRIDGE C2; Document 10, 3.3 (vi))
````

New:

````text
one energy factor γ·f = e for every member (BRIDGE C2; Document 6, 3.3 (vi)) *[SERIES-ALIGN-14 (queue C14-9; as SERIES-ALIGN-13 corrected the same citation in the cosmology SPECs, queue C13-6, from SPEC gr-doc10-causal-boundary, "For the controlling session", item 3: the folder `GR\doc10` is Document 11): this was "Document 10, 3.3 (vi)". The energy factors e = γ·f of any observers are Document 6's 3.3 (vi) (F6.18); that e = γ·f is the same at every point of every free path, for an arrangement every part of which is still, is Document 6's 3.3 (iv) (F6.8).]*
````

### 18. `TR\docs\cosmo-closure\derive\EDGE_CLOCK.md`, line 1, state sentence

Old: none.

New:

````text
**Changed Sun 6 Dec 2026, 03:49 PST (by `date`)** by SERIES-ALIGN-14 (`reviews\SERIES-ALIGN-14.md`): C14-9 (the citation "Document 10, 3.3 (vi)" corrected to Document 6's 3.3 (vi), as SERIES-ALIGN-13 corrected it in the cosmology SPECs: at P10 of the premise table and at the same citation in section 2's "A free family", a note beside each; nothing else changed). The state before this pass is `EDGE_CLOCK.md.before_align14` beside this file. Nothing derived; no build.
````

### 19. `GR\HANDOFF.md`, line 1418, C14-2, the next-release line

Old: none.

New:

````text
03:49 PST (6 Dec, by date), SERIES-ALIGN-14, queue C14-2 (Document 12, "None of Nine Real Systems Meets the Two Requirements, and with Every Rulers Computed, Mercury and Cassini Exclude the One Fixed Number in Every Observer's Law", v2.24.0; nothing published changes here; each entry needs the author's yes; from SPEC-gr-doc12-real-systems's next-release list, each word for word; FOR_CHRIS 12.4 item 16 carries the same texts): **N1 (K) The status words.** "built, not yet public" in 78 places (RELEASE-PREP-V2240 D2: 78) and "not yet public" in 19 more (97 in all: the key 343, "Proves here" 355 to 360, 3.1 to 3.5, Section 4 (437 to 479), Section 5 (481 to 512), P19 of 7.4, B.1); the key's "Lean proof to come" and "Lean instance to come" (343); the main page's card, its status paragraph, at both addresses (line 449): every file is public at `gr-site-v2.24.0`. Change: each pill to PROVED with its review; the key's two entries out. · **N2 (K) The review state.** "PROVED, REVIEW PENDING" with "its (their) corrections to its (their) Lean not yet applied" (9 places on 8 lines: 343, 362, 825, 1016, 1063, 1098, 1099, 1337; the pills of the rows G12.1 to I12.3, 356 to 360, say REVIEW PENDING with them): LEAN-FIX-16-17 applied 22 of REV-16's 24 (FOR_CHRIS, v2.24.0 entry). Change: PROVED (REV-16), its corrections applied but R16-32 (his yes, msg_1387; held, msg_1389). · **N4 (M) Appendix C** lacks the cards of the public `RulersAll.lean` (14 named statements), `RealSystems.lean` (4) and `path_constant_of_symmetry` (Section 4: "a statement not yet public has no card until it is public"). Change: add them (as Document 10's NR-1 does). · **N3 (K) A stale holder.** 3.3 (iii), "Why" (743): "the comparison document of this series (folder doc11, its 5.2) … that document and its independent check are in progress". Change: Document 7, 5.2 (published, v2.24.0, checked). · A PUBLISHED WATERING DOWN (item 9 of the physics instructions): **N6 (K, against msg_1228)** NU-1 (1212), NU-2 (1213: "the lengths between places of an arrangement that is not round are not yet understood"), NU-3 (1214) and their B.2 rows. The author (3 December 2026): "We already showed this, it's just f dot dr." Change: the change of the rulers between observers is on file (the bridge); what is to derive, by his method, is the platforms' own rods for a body that turns or is flattened and for bodies of comparable amounts (`gr-field-equations` CU1). (the text the SPEC sets there, its a4 **(page, cite) The rulers of an arrangement that is not round** (O4; N6): NU-1 to NU-3 and their B.2 rows say what is on file: the bridge fixes the change of the rulers between every two observers; the platforms' own rods for a body that turns or is flattened, or for bodies of comparable amounts, are a derivation by the author's method (msg_1228, msg_1244), held by `gr-field-equations` CU1.) · PENDING a3 (DERIVE-RB-SLOPE, running) AND a9, NOT NARROWINGS (each would narrow a published sentence only if its derivation does not carry it, and only with the author's yes): **N5 (W) R-b's class of slopes.** The claim box (iii) (329), Exports (363), E1 part 3 (374), the introduction's "Every rulers computed" (578), 2.5 (654), 3.5 (v) "with every condition of its carrier" (809), A.4 (1303) state the every-rulers result for every rulers tending to 1 at infinite distance with \|k\| ≤ K; the carrier (3.5 (iv′), its R-b paragraph, and the Lean instance) holds it for γ_P > −1 only with 1 − \|γ_P\|·u_* − K·u_*² > u_* (every slope below 753780.3 at these K, seven significant digits shown), and for every γ_P ≤ −1. Exports also omits G12.2's and G12.3's conditions (1 + γ_P > K·u_*, 1 − (1 + γ_P)u_* − K·u_*² > 0; γ_P > −1 and four positivity conditions). Change: a3 first; then the sentences stand with a carrier, or each writes the class. Not held by d1 (physics). · **N7 (the proof gate, msg_1196 item 5) Approximations in displayed numbers.** The grid figures d/C: the claim box (ii), 2.2's prose, 3.2 (ii), Figure 1's right panel, the table of the systems' (ii) columns, and E2 or E3 of eight blocks of 3w. The author (3 December 2026): "We need to remove them because I can't think of a valid reason to use an approximation." and "They need to be replaced with the general calculation." Change: a9; where no exact calculation is on file, the share is "not yet computed" and the grid figure leaves the displayed numbers. **Said in so many words:** this removes no result (requirement (ii) fails in all nine on motion alone); it narrows "by how much" for requirement (ii) to the systems with an exact light time until a9 is done. Not held by d1 (physics); waits on his yes. · not entered (not in the queue): N8, N9, N10, N11.
````

### 20. `GR\HANDOFF.md`, line 1419, C14-6, the next-release line

Old: none.

New:

````text
03:49 PST (6 Dec, by date), SERIES-ALIGN-14, queue C14-6 (Document 9, "The Conservation Laws Give the Clock Rate, the Rulers and the Light Paths of a Round Star That Does Not Turn", v2.24.0; nothing published changes here; each entry needs the author's yes; from SPEC-gr-doc9-round-star's next-release list, each word for word; FOR_CHRIS 12.4 item 17 carries the same texts): **NR-1 (K)** "Lean proof built, not yet public" (49 places), "Lean instance built, not yet public" (30), and the other "not yet public" lines (95 in all, with Section 5's heading "Built in the library, not yet public, by file", the header's "Already proved" line and E1, part 5 for `still_solution_amount_over_clock`): every file named is public since v2.24.0 (N3). Change each pill to PROVED with its review (PathConstant: REV-14, REV-15; RoundStar: REV-15, the seventh REV-16; StillSolutions: REV-13); move the rows into Section 5's table; add the cards of `PathConstant.lean`, `RoundStar.lean` and `StillSolutions.lean` to Appendix C (its "30 cards" changes with them: "a statement not yet public has no card until it is public"). · **NR-3 (K)** `roundStar_own_lengths_along_path` "PROVED, REVIEW PENDING ... its review under way" (3.2 (iii), 3.2 (iv), Section 4's list, Section 5, B.2): reviewed, REV-16 AGREE, no correction to its file (N2). Change to PROVED with REV-16; and, as REV-16's P25 reads the Lean, "with m = 𝓜/f, the case's definition, from which the general theorem's hypothesis f·m = 𝓜 (A3.3) is discharged". · **NR-4 (K)** "premise 6, proof to come with "Conservation Requires That Changes Are Instantaneous"" (3.3 (ii)'s line of laws; 7.1, "The order of building"), "premise 6, proof to come" (3.3 (ii)'s table; the premise table's Q9), and 7.3 item 5's "the proof of premise 6 ... which comes with" Document 5: Document 5 is published and carries it (N4). Change to Document 5's Corollary A3 with its hypotheses; what stays to come is named there and is not this case's (its NU-15). · **NR-5 (K)** E1, part 5 ("for every rulers of the family computed there (rulers outside that family are not computed)") and A.6 ("for every rulers of the family computed there"): Document 12, published in the same release, computes every rulers tending to 1 at infinite distance with a bounded second coefficient (N5). Change to its class and thresholds, with its labels (P20). · **NR-6 (M)** 7.3, item 8 and its B.2 row ("On whose clock the Sun's G𝓜 was read"): add the value on file with its source, its printed uncertainty and its time scale (V4, [TDB]; P18 of Document 12 as HYPOTHESIS), the exact relation of each of the repository's values to it (N1), and a5's output once read. The sentence "For the example's synthetic star the value is a definition, so no result here changes." stays. · **NR-7 (W, in one reading)** The title's "The Conservation Laws Give" (F.2 (i)): the proposed subtitle (block 13) names R, L10 and the import; add H-P (HINT) with the law at infinite distance (OBSERVED) for law (T), and premise 4 (HINT) for the rulers, as the claim box and the header already do. For his review of the final titles (d4). · not entered (not in the queue): NR-2, NR-8, NR-9.
````

### 21. `GR\HANDOFF.md`, line 1420, C14-7, the next-release line

Old: none.

New:

````text
03:49 PST (6 Dec, by date), SERIES-ALIGN-14, queue C14-7 (Document 5, "Conservation Requires That Changes Are Instantaneous", v2.24.0; nothing published changes here; each entry needs the author's yes; from SPEC-gr-doc5-at-once's next-release list, all thirteen, each word for word; FOR_CHRIS 12.4 item 18 carries the same texts): **NR-1 (W)** The title (F.2): two readings wider than the carrier; the author's decision; the final proposal is with him (block 9). Not changed here. · **NR-2 (K)** "Lean proof built, not yet public", "Lean instance built, not yet public" and "Lean file built, not yet public" (128 occurrences of "not yet public" in the visible text), "REVIEW PENDING" (54 occurrences) and "reviewed by REV-17, its corrections to their Lean not yet applied" (8 occurrences of "not yet applied"): `AtOnceCycles.lean` and `Instances/Machine.lean` are public since v2.24.0 (lean-proofs 9d988ef, tag `gr-site-v2.24.0`), and REV-17's R17-01 to R17-07 are applied there (LEAN-FIX-16-17). Change each pill to PROVED with its review, name R17-08 as held for the author and `responseMatrix_own_zero_of_instant` as added with no second reader (until a8); refresh Section 5's line numbers (17 of its 26 rows point to lines of an earlier build of the files) and Appendix C's cards from the public files (`extract_cards.py`). The public README cells that `plan\PROOFS.json` reads say the same stale words ("For the controlling session"). · **NR-3 (W)** H_T as one time: "the time that the observers in free motion share, A's time carried inward" (3.1 (vi); likewise the claim box, 2.4, 3.1 (v)'s last paragraph, 3.4 (iv), the introduction's "The time", E3 part 2, A.2, 7.5 D5-1, Section 6's row "T; the named time"). Carrier: N5 (corr. 7) and N2 (F-3). Change: the words are the author's HINT (msg_611, conditional; msg_1397) for the family whose moments are the moment; they name one member only once the family's velocity at every place is named (the family falling from rest at infinite distance and the family rising to rest there both meet them, with moments tilting opposite ways wherever the integral of f · dr from infinite distance is not zero); for N bodies of any form the falling family has in general no shared time; which family, if any, is for the observations of N9. Told, item 9: this narrows the published sentence to its carrier; the theorems themselves are unchanged (NR-4). · **NR-4 (K)** "the amount of energy is not the same at every moment of the time the observers in free motion share" (the sentence under the title) and "Every statement of this page is in that time" (3.1 (vi)): Theorems A, B, B2 and B′ hold in every time in which their hypotheses hold, T_C included (N6 (ii); CHECK-ATONCE section 5), with τ the least light time read in that time and a nonempty window on CB-T's strict form. Change: state them so; H_T then names the family and carries no theorem. · **NR-5 (K, M)** The moment: "So a proof of the moment from them is not to come" (7.5 D5-1), "which time is the world's is not yet understood" (2.4), NU-6 ("no observation on file decides it"; "The times of observers in uniform motion across a region where the clock rates differ are not written"), E3 part 5 ("None is named"), 3.4 (iv)'s last sentence. Carrier: N1 to N5, N9 (TC-1 to TC-4, scratch; to be frozen). Change: the conservation laws alone still name no member (T3, DT-5), and the moment of a change and its compensation is now defined: T_C, fixed by the pairing on ISO and CONN, by no body or observer at rest; the deciding observations are named (N9), none made; each family's own moments are written (DT-2), T1 across places of different clock rate for exchanges by forces still not (a5). Add point 2.8 (F.5) and its picture (F.6). The Lean pills read "to come" until c1 to c4 are proved. · **NR-6 (W in one reading; K)** The rates and the theorems at N clock rates: 3.2 (ii) "The rates, exact, for every law, every history and every N", Theorem A's "(A3.1, with H1 and H2)" and Theorem B′'s "(A3.4's conservation clause with HOLD-P, A4, H5)", read with every entry in one observer's units where the clock rates at the parts' places change in time: the energy rate gains Σ_a X_a, X_a = γ_aμ_aC²∂_T f(T, x_a) (N6 (iii)). Change: name the clock reading of the class; add that Theorem B holds at N clock rates under 𝔇 read for the clocks, with no moving work step (stronger, corr. 16); Theorem A as stated where X does not change at the change, beyond that not yet understood (DERIVE-T NU-5; a3); B′ where the conversion of l's momenta does not change along the paths of l's parts on its window (corr. 17; a4). Told, item 9: this narrows two readings of published sentences to their carriers; the Lean statements are unchanged and general in N. · **NR-7 (K)** 7.5 D5-8: "That what is registered comes with the light is not carried: only what light brings comes with the light". Carrier: N8 (DT-9). Change: "What is registered through light comes with the light (DT-9; the author's msg_434); what acts changes at the moment of the change and is registered at once where R2's condition holds (3.6 (ii))." · **NR-8 (K)** 3.2 (i) defines 𝔇 with C τ_ab = |x_a(T) − x_b(T − τ_ab)|, the light time of A's description where the clock rate is A's along the way; the Lean takes any law that meets `hdelay` and `hothers` on a nonempty window, and DT-8 (iv) reads τ as the least light time read in the time, at N clock rates. Change: define the window by the light times D_ab read in the time, with the flat form as its instance where the integral of f · dr between the places is zero. · **NR-9 (W)** 3.4 (i): "It generalizes the earlier result written for a pair and its rest times, which carries nothing here: every N, exact, an open set of times in place of every time." Carrier: N7 (corr. 13, the one statement of DERIVE-T that did not agree). Change: "It does not contain the earlier result written for a pair and its rest times, which carries nothing here: that result concludes for two times, T for an open set of them; no general statement for two times is written." Told, item 9: narrowed to the carrier. · **NR-10 (K)** 3.3 (iv) and F5.5: Theorem S asks (CL) of every two distinct parts; `circumstance_one_partner_no_motion` (GENERAL, public, REV-11's R11-01) needs one partner for each part, and `circumstance_implies_no_motion` is its instance. Change: state the stronger form with its card. · **NR-11 (K)** 3.2 (ii): "The rigid-turning line has no Lean statement of its own": `rigid_turning_energy_rate_eq_turning_rate` (GENERAL: every space of places, every law, every point, every skew map; REV-13) carries it, with `rigid_turning_line_three` for three distance coordinates. Change: cite both (the claim's holder is Document 3, 3.3 (iii)). · **NR-12 (M)** 3.1 (v), (vi): the author's later word is not quoted. Add: The author (5 December 2026, msg_1397): "1. Yes, because it seems like this is what I previously said.", with ALARM 1 (N10) beside it. · **NR-13 (words)** Three places carry a word the word list of 3 December retires in our own sentences (3.3 (ii)'s last paragraph, A.1's answer, 7.4 item 2's last sentence): replace with "observation" and with "does not go against". The author's approved sentences (msg_1267, msg_1271) are not touched. · Nothing on this list weakens a result. NR-3, NR-6 and NR-9 narrow published sentences to their carriers and are told above; NR-4, NR-5, NR-10 and NR-11 bring sentences up to stronger carriers; NR-6 also adds Theorem B at N clock rates.
````

### 22. `GR\FOR_CHRIS_WHEN_HE_RETURNS.md`, line 752, C14-2, C14-6, C14-7, 12.4 items 16 to 18

Old:

````text
   - **The public Lean, docstrings** (lean-proofs, tag `gr-site-v2.26.0`, `general-relativity/Proofs/General/`; they change with the next Lean writer): `AtOnce.lean` line 142, "The time: ‘at every moment’ is the time that the observers with no force between them share (HINT, msg_611, conditional), a hypothesis of every statement."; `PastZero2.lean` line 1249, "HINT — msg_611/1397 select T (T is msg_611's 'A's time carried inward' at fixed places for the family with e_C = 1; …", which also gives "A's time carried inward", the session's words in point (3), as msg_611's; `PastZero3.lean` line 1289, "Family identification in msg_611/1397 is HINT."
````

New:

````text
   - **The public Lean, docstrings** (lean-proofs, tag `gr-site-v2.26.0`, `general-relativity/Proofs/General/`; they change with the next Lean writer): `AtOnce.lean` line 142, "The time: ‘at every moment’ is the time that the observers with no force between them share (HINT, msg_611, conditional), a hypothesis of every statement."; `PastZero2.lean` line 1249, "HINT — msg_611/1397 select T (T is msg_611's 'A's time carried inward' at fixed places for the family with e_C = 1; …", which also gives "A's time carried inward", the session's words in point (3), as msg_611's; `PastZero3.lean` line 1289, "Family identification in msg_611/1397 is HINT."
16. **Document 12, "None of Nine Real Systems Meets the Two Requirements, and with Every Rulers Computed, Mercury and Cassini Exclude the One Fixed Number in Every Observer's Law" (v2.24.0): published lines weaker than their carriers, one of them a published watering down, and two lines that wait on their derivations** (each needs your yes; from the next-release list of its SPEC, `TR\docs\gr-doc12-real-systems\SPEC.md`, word for word; *added by SERIES-ALIGN-14 at 03:49*):
   - **N1 (K) The status words.** "built, not yet public" in 78 places (RELEASE-PREP-V2240 D2: 78) and "not yet public" in 19 more (97 in all: the key 343, "Proves here" 355 to 360, 3.1 to 3.5, Section 4 (437 to 479), Section 5 (481 to 512), P19 of 7.4, B.1); the key's "Lean proof to come" and "Lean instance to come" (343); the main page's card, its status paragraph, at both addresses (line 449): every file is public at `gr-site-v2.24.0`. Change: each pill to PROVED with its review; the key's two entries out.
   - **N2 (K) The review state.** "PROVED, REVIEW PENDING" with "its (their) corrections to its (their) Lean not yet applied" (9 places on 8 lines: 343, 362, 825, 1016, 1063, 1098, 1099, 1337; the pills of the rows G12.1 to I12.3, 356 to 360, say REVIEW PENDING with them): LEAN-FIX-16-17 applied 22 of REV-16's 24 (FOR_CHRIS, v2.24.0 entry). Change: PROVED (REV-16), its corrections applied but R16-32 (his yes, msg_1387; held, msg_1389).
   - **N4 (M) Appendix C** lacks the cards of the public `RulersAll.lean` (14 named statements), `RealSystems.lean` (4) and `path_constant_of_symmetry` (Section 4: "a statement not yet public has no card until it is public"). Change: add them (as Document 10's NR-1 does).
   - **N3 (K) A stale holder.** 3.3 (iii), "Why" (743): "the comparison document of this series (folder doc11, its 5.2) … that document and its independent check are in progress". Change: Document 7, 5.2 (published, v2.24.0, checked).
   - **A published WATERING DOWN, in so many words (item 9 of the physics instructions):** NU-1 to NU-3 and their B.2 rows say "not yet understood" of the rulers, where the change of the rulers between every two observers is on file (the bridge); that is weaker than the file and than your msg_1228, which the SPEC's text quotes. The SPEC's text: **N6 (K, against msg_1228)** NU-1 (1212), NU-2 (1213: "the lengths between places of an arrangement that is not round are not yet understood"), NU-3 (1214) and their B.2 rows. The author (3 December 2026): "We already showed this, it's just f dot dr." Change: the change of the rulers between observers is on file (the bridge); what is to derive, by his method, is the platforms' own rods for a body that turns or is flattened and for bodies of comparable amounts (`gr-field-equations` CU1). The text the SPEC sets there, its a4 **(page, cite) The rulers of an arrangement that is not round** (O4; N6): NU-1 to NU-3 and their B.2 rows say what is on file: the bridge fixes the change of the rulers between every two observers; the platforms' own rods for a body that turns or is flattened, or for bodies of comparable amounts, are a derivation by the author's method (msg_1228, msg_1244), held by `gr-field-equations` CU1.
   - **Pending a3 and a9, not narrowings** (each would narrow a published sentence only if its derivation does not carry it, and only with your yes: N5 waits on a3, which DERIVE-RB-SLOPE is deriving now, and N7 on a9; until then each is listed as pending, not as a narrowing. The SPEC's texts, word for word:) **N5 (W) R-b's class of slopes.** The claim box (iii) (329), Exports (363), E1 part 3 (374), the introduction's "Every rulers computed" (578), 2.5 (654), 3.5 (v) "with every condition of its carrier" (809), A.4 (1303) state the every-rulers result for every rulers tending to 1 at infinite distance with \|k\| ≤ K; the carrier (3.5 (iv′), its R-b paragraph, and the Lean instance) holds it for γ_P > −1 only with 1 − \|γ_P\|·u_* − K·u_*² > u_* (every slope below 753780.3 at these K, seven significant digits shown), and for every γ_P ≤ −1. Exports also omits G12.2's and G12.3's conditions (1 + γ_P > K·u_*, 1 − (1 + γ_P)u_* − K·u_*² > 0; γ_P > −1 and four positivity conditions). Change: a3 first; then the sentences stand with a carrier, or each writes the class. Not held by d1 (physics). **N7 (the proof gate, msg_1196 item 5) Approximations in displayed numbers.** The grid figures d/C: the claim box (ii), 2.2's prose, 3.2 (ii), Figure 1's right panel, the table of the systems' (ii) columns, and E2 or E3 of eight blocks of 3w. The author (3 December 2026): "We need to remove them because I can't think of a valid reason to use an approximation." and "They need to be replaced with the general calculation." Change: a9; where no exact calculation is on file, the share is "not yet computed" and the grid figure leaves the displayed numbers. **Said in so many words:** this removes no result (requirement (ii) fails in all nine on motion alone); it narrows "by how much" for requirement (ii) to the systems with an exact light time until a9 is done. Not held by d1 (physics); waits on his yes.
   - Not entered here (not in this pass's queue): N8 (the title, with you: FOR_CHRIS 9.6, item 2), N9 (words), N10 (Lean docstrings) and N11 (for the neighbours' rows, not this page).
17. **Document 9, "The Conservation Laws Give the Clock Rate, the Rulers and the Light Paths of a Round Star That Does Not Turn" (v2.24.0): six published lines weaker (K), missing (M) or wider in one reading (W) than their carriers** (each needs your yes; from the next-release list of its SPEC, `TR\docs\gr-doc9-round-star\SPEC.md`, word for word; *added by SERIES-ALIGN-14 at 03:49*):
   - **NR-1 (K)** "Lean proof built, not yet public" (49 places), "Lean instance built, not yet public" (30), and the other "not yet public" lines (95 in all, with Section 5's heading "Built in the library, not yet public, by file", the header's "Already proved" line and E1, part 5 for `still_solution_amount_over_clock`): every file named is public since v2.24.0 (N3). Change each pill to PROVED with its review (PathConstant: REV-14, REV-15; RoundStar: REV-15, the seventh REV-16; StillSolutions: REV-13); move the rows into Section 5's table; add the cards of `PathConstant.lean`, `RoundStar.lean` and `StillSolutions.lean` to Appendix C (its "30 cards" changes with them: "a statement not yet public has no card until it is public").
   - **NR-3 (K)** `roundStar_own_lengths_along_path` "PROVED, REVIEW PENDING ... its review under way" (3.2 (iii), 3.2 (iv), Section 4's list, Section 5, B.2): reviewed, REV-16 AGREE, no correction to its file (N2). Change to PROVED with REV-16; and, as REV-16's P25 reads the Lean, "with m = 𝓜/f, the case's definition, from which the general theorem's hypothesis f·m = 𝓜 (A3.3) is discharged".
   - **NR-4 (K)** "premise 6, proof to come with "Conservation Requires That Changes Are Instantaneous"" (3.3 (ii)'s line of laws; 7.1, "The order of building"), "premise 6, proof to come" (3.3 (ii)'s table; the premise table's Q9), and 7.3 item 5's "the proof of premise 6 ... which comes with" Document 5: Document 5 is published and carries it (N4). Change to Document 5's Corollary A3 with its hypotheses; what stays to come is named there and is not this case's (its NU-15).
   - **NR-5 (K)** E1, part 5 ("for every rulers of the family computed there (rulers outside that family are not computed)") and A.6 ("for every rulers of the family computed there"): Document 12, published in the same release, computes every rulers tending to 1 at infinite distance with a bounded second coefficient (N5). Change to its class and thresholds, with its labels (P20).
   - **NR-6 (M)** 7.3, item 8 and its B.2 row ("On whose clock the Sun's G𝓜 was read"): add the value on file with its source, its printed uncertainty and its time scale (V4, [TDB]; P18 of Document 12 as HYPOTHESIS), the exact relation of each of the repository's values to it (N1), and a5's output once read. The sentence "For the example's synthetic star the value is a definition, so no result here changes." stays. (The source of the Sun's GM is also item 7 above.)
   - **NR-7 (W, in one reading)** The title's "The Conservation Laws Give" (F.2 (i)): the proposed subtitle (block 13) names R, L10 and the import; add H-P (HINT) with the law at infinite distance (OBSERVED) for law (T), and premise 4 (HINT) for the rulers, as the claim box and the header already do. For his review of the final titles (d4).
   - Not entered here (not in this pass's queue): NR-2 (the physics proof `General/PathConstant.md`, public, still named "to come"), NR-8 (optional: MOVED-AUDIT's lines) and NR-9 (the functions page's RoundStar row, held by `lib-functions`).
18. **Document 5, "Conservation Requires That Changes Are Instantaneous" (v2.24.0): the thirteen items of its SPEC's next-release list** (each needs your yes; `TR\docs\gr-doc5-at-once\SPEC.md`, word for word; *added by SERIES-ALIGN-14 at 03:49*):
   - **NR-1 (W)** The title (F.2): two readings wider than the carrier; the author's decision; the final proposal is with him (block 9). Not changed here.
   - **NR-2 (K)** "Lean proof built, not yet public", "Lean instance built, not yet public" and "Lean file built, not yet public" (128 occurrences of "not yet public" in the visible text), "REVIEW PENDING" (54 occurrences) and "reviewed by REV-17, its corrections to their Lean not yet applied" (8 occurrences of "not yet applied"): `AtOnceCycles.lean` and `Instances/Machine.lean` are public since v2.24.0 (lean-proofs 9d988ef, tag `gr-site-v2.24.0`), and REV-17's R17-01 to R17-07 are applied there (LEAN-FIX-16-17). Change each pill to PROVED with its review, name R17-08 as held for the author and `responseMatrix_own_zero_of_instant` as added with no second reader (until a8); refresh Section 5's line numbers (17 of its 26 rows point to lines of an earlier build of the files) and Appendix C's cards from the public files (`extract_cards.py`). The public README cells that `plan\PROOFS.json` reads say the same stale words ("For the controlling session").
   - **NR-3 (W)** H_T as one time: "the time that the observers in free motion share, A's time carried inward" (3.1 (vi); likewise the claim box, 2.4, 3.1 (v)'s last paragraph, 3.4 (iv), the introduction's "The time", E3 part 2, A.2, 7.5 D5-1, Section 6's row "T; the named time"). Carrier: N5 (corr. 7) and N2 (F-3). Change: the words are the author's HINT (msg_611, conditional; msg_1397) for the family whose moments are the moment; they name one member only once the family's velocity at every place is named (the family falling from rest at infinite distance and the family rising to rest there both meet them, with moments tilting opposite ways wherever the integral of f · dr from infinite distance is not zero); for N bodies of any form the falling family has in general no shared time; which family, if any, is for the observations of N9. Told, item 9: this narrows the published sentence to its carrier; the theorems themselves are unchanged (NR-4).
   - **NR-4 (K)** "the amount of energy is not the same at every moment of the time the observers in free motion share" (the sentence under the title) and "Every statement of this page is in that time" (3.1 (vi)): Theorems A, B, B2 and B′ hold in every time in which their hypotheses hold, T_C included (N6 (ii); CHECK-ATONCE section 5), with τ the least light time read in that time and a nonempty window on CB-T's strict form. Change: state them so; H_T then names the family and carries no theorem.
   - **NR-5 (K, M)** The moment: "So a proof of the moment from them is not to come" (7.5 D5-1), "which time is the world's is not yet understood" (2.4), NU-6 ("no observation on file decides it"; "The times of observers in uniform motion across a region where the clock rates differ are not written"), E3 part 5 ("None is named"), 3.4 (iv)'s last sentence. Carrier: N1 to N5, N9 (TC-1 to TC-4, scratch; to be frozen). Change: the conservation laws alone still name no member (T3, DT-5), and the moment of a change and its compensation is now defined: T_C, fixed by the pairing on ISO and CONN, by no body or observer at rest; the deciding observations are named (N9), none made; each family's own moments are written (DT-2), T1 across places of different clock rate for exchanges by forces still not (a5). Add point 2.8 (F.5) and its picture (F.6). The Lean pills read "to come" until c1 to c4 are proved.
   - **NR-6 (W in one reading; K)** The rates and the theorems at N clock rates: 3.2 (ii) "The rates, exact, for every law, every history and every N", Theorem A's "(A3.1, with H1 and H2)" and Theorem B′'s "(A3.4's conservation clause with HOLD-P, A4, H5)", read with every entry in one observer's units where the clock rates at the parts' places change in time: the energy rate gains Σ_a X_a, X_a = γ_aμ_aC²∂_T f(T, x_a) (N6 (iii)). Change: name the clock reading of the class; add that Theorem B holds at N clock rates under 𝔇 read for the clocks, with no moving work step (stronger, corr. 16); Theorem A as stated where X does not change at the change, beyond that not yet understood (DERIVE-T NU-5; a3); B′ where the conversion of l's momenta does not change along the paths of l's parts on its window (corr. 17; a4). Told, item 9: this narrows two readings of published sentences to their carriers; the Lean statements are unchanged and general in N.
   - **NR-7 (K)** 7.5 D5-8: "That what is registered comes with the light is not carried: only what light brings comes with the light". Carrier: N8 (DT-9). Change: "What is registered through light comes with the light (DT-9; the author's msg_434); what acts changes at the moment of the change and is registered at once where R2's condition holds (3.6 (ii))."
   - **NR-8 (K)** 3.2 (i) defines 𝔇 with C τ_ab = |x_a(T) − x_b(T − τ_ab)|, the light time of A's description where the clock rate is A's along the way; the Lean takes any law that meets `hdelay` and `hothers` on a nonempty window, and DT-8 (iv) reads τ as the least light time read in the time, at N clock rates. Change: define the window by the light times D_ab read in the time, with the flat form as its instance where the integral of f · dr between the places is zero.
   - **NR-9 (W)** 3.4 (i): "It generalizes the earlier result written for a pair and its rest times, which carries nothing here: every N, exact, an open set of times in place of every time." Carrier: N7 (corr. 13, the one statement of DERIVE-T that did not agree). Change: "It does not contain the earlier result written for a pair and its rest times, which carries nothing here: that result concludes for two times, T for an open set of them; no general statement for two times is written." Told, item 9: narrowed to the carrier.
   - **NR-10 (K)** 3.3 (iv) and F5.5: Theorem S asks (CL) of every two distinct parts; `circumstance_one_partner_no_motion` (GENERAL, public, REV-11's R11-01) needs one partner for each part, and `circumstance_implies_no_motion` is its instance. Change: state the stronger form with its card.
   - **NR-11 (K)** 3.2 (ii): "The rigid-turning line has no Lean statement of its own": `rigid_turning_energy_rate_eq_turning_rate` (GENERAL: every space of places, every law, every point, every skew map; REV-13) carries it, with `rigid_turning_line_three` for three distance coordinates. Change: cite both (the claim's holder is Document 3, 3.3 (iii)).
   - **NR-12 (M)** 3.1 (v), (vi): the author's later word is not quoted. Add: The author (5 December 2026, msg_1397): "1. Yes, because it seems like this is what I previously said.", with ALARM 1 (N10) beside it.
   - **NR-13 (words)** Three places carry a word the word list of 3 December retires in our own sentences (3.3 (ii)'s last paragraph, A.1's answer, 7.4 item 2's last sentence): replace with "observation" and with "does not go against". The author's approved sentences (msg_1267, msg_1271) are not touched.
   - *Said in so many words, the SPEC's own line under its list:* Nothing on this list weakens a result. NR-3, NR-6 and NR-9 narrow published sentences to their carriers and are told above; NR-4, NR-5, NR-10 and NR-11 bring sentences up to stronger carriers; NR-6 also adds Theorem B at N clock rates.
````


## 2. Each item's state

| Item | State | Where |
|---|---|---|
| C14-1 | **Applied** (the carriers support it: section 3) | `docs\gr-doc10-causal-boundary\SPEC.md`: physics item 8, 6, its head and (a) (Document 12's 3.5 (v) with (iv′) cited as the decider of form (b) held with the clock step and the free paths, with every condition of its carrier and what it does not decide: which surface is a causal boundary, form (a), the registration edge, form (b) alone, (14) and the 1915 calculation); a row in the holder table; the state sentence |
| C14-2 | **Entered** | HANDOFF (line 1 of 3) and FOR_CHRIS 12.4 item 16: N1, N2, N4, N3 word for word; N6 as a published WATERING DOWN, with a4's text as the replacement; N5 and N7 as pending a3 and a9, not narrowings. Not entered, not in the queue: N8, N9, N10, N11 |
| C14-3 | **Applied** | `docs\gr-doc12-real-systems\SPEC.md`: "For the author" (B-1 told, not asked, pointing to a6; msg_1408 exact from the archive); list (b) declares 0 (the plan program's own reading of the line gives 0); the four other places that called B-1 a question (T.1's row of 3.5 (iv′), list (b), "For the controlling session" items 1 and 2); the state sentence |
| C14-4 | **Applied** | `docs\space-spin\SPEC.md`, card S1: FIX-SPIN-BRIDGE section 5's three replacements, in the checker's words; the parenthesis reads whole as the hand-back gives it; the state sentence |
| C14-5 | Not this pass's | done by the project manager (03:36) |
| C14-6 | **Entered** | HANDOFF (line 2 of 3) and FOR_CHRIS 12.4 item 17: NR-1, NR-3, NR-4, NR-5, NR-6, NR-7 word for word. Not entered, not in the queue: NR-2, NR-8, NR-9 |
| C14-7 | **Entered** | HANDOFF (line 3 of 3) and FOR_CHRIS 12.4 item 18: all thirteen, NR-1 to NR-13, word for word, with the SPEC's closing line |
| C14-8 | **Listed, no edit** | for freeze round 3 (section 4, item 1) |
| C14-9 | **Applied** | `docs\cosmo-closure\derive\EDGE_CLOCK.md` (a live working derivation, not a log or a review: section 3's note): P10 of the premise table (the queue's line 182) and the same citation in section 2's "A free family" (line 56), each "Document 6, 3.3 (vi)" with SERIES-ALIGN-13's note; the state sentence |


## 3. C14-1: the carriers, read, and the judgment

**What the item asks.** Document 12's SPEC (physics item 8, its last row) says its 3.5 (v) decides the merge's printed form (b), held with the clock step and the free paths; Document 10's SPEC (physics item 8, 6) said "none made; none on file". Apply only if the carriers support it.

**The object is the same.** Document 10, published, 3.2 (i): "In form (b) the length keeps the bridge's factor 1, as the area radius of the comparison side does, and A's unit is laid over the amount, α_i = β_i = 1: the one fixed number 𝓜_inside in every observer's law."; 3.3: "a·r² = G𝓜 at every r: form (b) located in (7a)". Document 12, published, 3.5 (v): "Einstein's one fixed number (his object (2)), held in the law each observer on a platform writes, g·s² = G𝓜, together with the clock step (A3.1, A3.2) and the free paths (with R), with Mercury a probe about the Sun alone, round and still, and the source's other rows kept". The law each observer on a platform writes with the one fixed number and the area radius (Document 12's P7: radii as area radii) is the law of form (b), α_i = β_i = 1, which Document 10 locates in (7a). The public Lean at `gr-site-v2.24.0` says the same of its instance: "Which of Einstein's objects it tests: object (2), his one number fixed at infinite distance held in the law of every observer on a platform about the Sun, with the clock step and the free paths."

**The decision is carried, with conditions.** G12.1 to G12.3 (`RulersAll.lean`) are GENERAL in the rulers and reviewed (REV-16); `mercury_cassini_every_bounded_rulers` applies them to the sources' printed digits, with R-a and R-b as named hypotheses, the class of the rulers in its statement ("|g| * rallUs C + K * rallUs C ^ 2 + rallUs C < 1 → RallReadingB g k (rallUs C) γP →") and four NUMERICAL hypotheses certified outside Lean (REV-16 MC2); the fixed-number clock rates and the step from the free paths to the turns and the light time are physics proof 7.1 ("No Lean statement of its own: the fixed-number clock rates of 3.3 (iii) (the comparison side, a physics proof in 7.1); the step from the free paths to the integrals of the light time and of the turns"), independently checked (CHECK-RALL). The page states the exclusion "with every condition of its carrier" (3.5 (v)), less R-b's class of slopes, which its (iv′) states ("every γ_P below 753780.3 at these K; seven significant digits shown") and which Document 12's N5 enters for the next release. So the carriers support exactly this: form (b), held with the clock step and the free paths, is excluded by Mercury's orbit and the Cassini light time, for the rulers of 3.5 (iv′) with R-b's class, in the round still setting, with the source's other rows kept. Every one of these conditions is written in the citation.

**What it does not decide, written in the citation:** which surface is an observer's causal boundary (Document 12's SPEC: "Nothing here says which surface is a causal boundary"); form (a); the registration edge; form (b) without the clock step and the free paths (Document 10's direct test, ā·R² read on platforms at places of different clock rate, stays as it is); (14) and Einstein's 1915 calculation (Document 12, 3.5 (vi): "The object excluded is the one fixed number held in every observer's law. It is not Einstein's own calculation of Mercury's perihelion (18 November 1915)").

**Two points a check may want to look at, each named in the citation, neither a reason to hold it.** (i) The public Lean calls the instance "A SPECIFIC case (one round still arrangement; the derivation's worked example W = 1, "Mercury's orbit and the grazing light", for the author's yes by name)." Under the proof gate (point 5) a worked example carries no result; here the result is the general statement G12.1 to G12.3 with the observation, and the instance is its substitution; the author's yes by name on the nine worked examples is with him (FOR_CHRIS 9.2, item 1). If the project manager reads point 5 as holding the word "Decided" until that yes, the citation's first sentence waits on it and the rest stands. (ii) The setting is SPECIFIC in the arrangement (Document 12's P21); a6 is its general case (C14-3).


## 4. For the project manager

1. **C14-8, listed, no edit** (the queue's words): (for freeze round 3). TC-1 to TC-4 (TC-2, TC-3 with the check's companions) and `swapped_pairs_enough_at_most_two_sites` with TC-4 (SPEC-gr-doc5-at-once's recommendation; the check did not list it: it goes to the round's audit as an addition).
2. **EDGE_CLOCK.md, one addition and four lines left.** The same citation "(BRIDGE C2; Document 10, 3.3 (vi))" stood twice: at P10 (line 182, the queue's line) and at line 56 (section 2, "A free family"); both are corrected, since the item names the slip and a file corrected at one of its two places would be left half done. Left, not in the queue: "Document 10, T6.1" (lines 74, 163, 188) and "Document 10, T2.3" (line 93), the same kind of slip (the folder `GR\doc10` is Document 11; T6.1 and T2.3 are in `GR\doc10\derive\BEYOND_GENERAL.md`), which C13-6 corrected in the cosmology SPECs to "Document 11's derivation, BEYOND T6.1".
3. **Document 12's SPEC, now stale on C14-1:** physics item 8, its last row ("Document 10's physics item 8, 6 (a), names "none on file" for form (b)") and N11 say what this pass changed. Not in the queue; not changed.
4. **Not entered, not in the queue:** Document 12's N8 (the title, with him), N9, N10, N11; Document 9's NR-2 (a status line of NR-1's kind: the physics proof `General/PathConstant.md` is public and still named "to come"), NR-8 (optional) and NR-9 (the functions page, held by `lib-functions`).
5. **msg_1408's spelling.** The queue quotes "unnecessary"; the archive has "unnecesary" (both archives, the same file). The archive's is placed. The project manager's own log line at HANDOFF line 1401 carries the queue's spelling; not changed (a log line).
6. **The plan files.** Document 12's list (b) now declares 0; `tools\plan_status.py` reads it so (its own pattern, repeated in the check); the generated files pick it up when their programs next run (not run here). The catalog reads every `docs/*/SPEC.md` and `docs/*/derive/*.md`: three SPECs and EDGE_CLOCK changed here.
7. **The backups:** `SPEC.before_align14.md` beside each of the three SPECs; `EDGE_CLOCK.md.before_align14`; in GR, `HANDOFF.before_align14.md` and `FOR_CHRIS_WHEN_HE_RETURNS.before_align14.md`.


## 5. The check script, the word check, and the files

`check_align14.py` (run `python -I -B -X utf8 check_align14.py` in `SERIES-ALIGN-14_work\`), its output:

```
1. 22 rows in 6 files: each new text once, each replaced text gone; backups equal the pre-pass files: PASS
2. listed words in the added texts (quotations set apart): 0; in the quoted texts themselves: [('field', '**N6 (K, against msg_1228)** NU-1 (1212), NU-2 (12'), ('field', 'a4 **(page, cite) The rulers of an arrangement tha')]: PASS
3. every quoted text stands in its source (69); the author's words placed, each from the archive: ['MSG1196_A', 'MSG1196_B', 'MSG1228', 'MSG1397_1', 'MSG1408']; msg_1408 in the archive's spelling ("unnecesary"), the queue's spelling in no text this pass wrote (True): PASS
4. C14-1: Document 10's SPEC: the decision cited (1), what it does not decide (1), the holder row (1); "(none made; none on file)" outside this pass's note: 0: PASS
5. C14-3: list (b) declares 0 by its line (one (b) line: True), 0 by the plan program's reading; the told line with msg_1408 and a6 (True); the question's places changed (True): PASS
6. C14-4: card S1's parenthesis whole (1); the three old texts gone (True): PASS
7. C14-9: "Document 10, 3.3 (vi)" only inside this pass's notes and its state sentence (elsewhere: []); "Document 6, 3.3 (vi)" at P10 and in "A free family" (2): PASS
8. HANDOFF three lines at the end under the heading (True); FOR_CHRIS items 16 to 18 after item 15 in 12.4 (True); reading copy rebuilt after the file and holding the new entries (True): PASS
9. files written: 6, none in a forbidden place: PASS
ALL PASS
```

The project's `check_words.py` on each changed file and on its backup (`compare_cw.py`; outputs in `cw\`), the hits in our own sentences, before and after:

```
D12       hits before    0, after    0; new: none
D10       hits before    0, after    0; new: none
SPIN      hits before    3, after    3; new: none
EC        hits before    0, after    0; new: none
HANDOFF   hits before  211, after  211; new: none
FORCHRIS  hits before   26, after   26; new: none
NEW HITS IN ALL FILES: 0
```

Files in `TR\reviews\SERIES-ALIGN-14_work\`: `build_edits.py` and `edits.json`; `apply_align14.py` and `rows.json`; `check_align14.py` and `check_align14_output.txt`; `compare_cw.py`, `cw_compare_output.txt` and `cw\`; `FOR_CHRIS_WHEN_HE_RETURNS.before_align14.html`, `html_time.txt` and `html_kicker.txt`; `compose_report.py` (this report).
