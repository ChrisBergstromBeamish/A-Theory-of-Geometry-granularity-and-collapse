# SERIES-ALIGN-18: the eighteenth consistency pass (the queue `specs\SERIES_ALIGN_18_QUEUE.md`)

State: DONE. Started Sun 6 December 2026, 06:31 PST (by `date`). Backups taken at 06:37:16; FOR_CHRIS edited 06:37 to 06:38; HANDOFF's C17-2 line edited 06:38 to 06:39 and this pass's line appended at 06:40; the SPEC edited 06:39 to 06:40; the reading copy rebuilt at 06:42; `check_align18.py` passed at 06:42 and again after its last addition (section 4); this report written from 06:45 PST with the Write tool (all times by `date`).

Read: `PHYSICS_RULES.md` (7 to 14, as handed); the standing additions of `specs\SERIES_WAVE_1_MESSAGES.md` (01:15 and 03:51: no sub-agents; none spawned); the queue (C18-1 to C18-5); `reviews\SERIES-ALIGN-17.md` whole (the model); `reviews\FIX-ADDITIONS-1_HANDBACK.md` whole; `docs\gr-doc10-causal-boundary\reviews\FIX-DERIVE-OWN-SURFACE-GENERAL_HANDBACK.md` whole; `CHECK-DERIVE-OWN-SURFACE-GENERAL.md`, sections 4 to 9; `DERIVE-OWN-SURFACE-GENERAL.md`, lines 50 and 338 to 346 only; `reviews\FIX-DERIVE-RAINBOW-EDGE_HANDBACK.md`, its lines on C28, C31 and section 8; `docs\gr-doc11-beyond\derive\DERIVE-RAINBOW-EDGE.md`, lines 29, 56, 102, 311, 314, 361, 369 to 386 and 505 (read only); `docs\gr-doc11-beyond\reviews\CHECK-DERIVE-RAINBOW-EDGE.md`, V21 and C31; `GR\FOR_CHRIS_WHEN_HE_RETURNS.md` 12.4 (items 21 and 22) and its headings; `GR\HANDOFF.md` from line 1440 to its end; the 13 SPEC lines the fix names; `GR\project\tools\check_words.py` (its head); `GR\FOR_CHRIS_UPDATE_tools\make_for_chris_html.py` (its head).

- **Applied:** C18-4, C18-1 (with C18-5 (i)), C18-2 and C18-3 in al-7's two entries (HANDOFF line 1454, FOR_CHRIS 12.4 item 21), in one pass; C18-5 (ii) at 13 places of `TR\docs\gr-doc10-causal-boundary\SPEC.md`. **Entered:** C18-5 (iii) in the next-release lists (HANDOFF, a new line at the end, line 1474; FOR_CHRIS 12.4, a new item 23).
- **3 files changed**, each backed up first beside itself (`.before_align18` before the extension), at 06:37:16, before any edit: `GR\HANDOFF.md` (backup `HANDOFF.before_align18.md`), `GR\FOR_CHRIS_WHEN_HE_RETURNS.md` (backup `FOR_CHRIS_WHEN_HE_RETURNS.before_align18.md`), `TR\docs\gr-doc10-causal-boundary\SPEC.md` (backup `SPEC.before_align18.md`).
- **The reading copy** `READING-COPIES\FOR_CHRIS_WHEN_HE_RETURNS.html`, rebuilt at 06:42 with `make_for_chris_html.py <in.md> <out.html> "<kicker>"`. Before the rebuild the tool was run on the backup with SERIES-ALIGN-17's kicker: its output was the old copy byte for byte. The old copy is kept as `SERIES-ALIGN-18_work\FOR_CHRIS_WHEN_HE_RETURNS.before_align18.html`; the new kicker is in `html_kicker.txt`. 17 parts in the contents, no duplicate ids.
- **How.** Edit tool only, each old text found once before its edit; HANDOFF re-read just before each edit (others appended lines at 06:37 and 06:42; nothing of theirs was touched).
- **Not touched:** any derivation, hand-back, check, page, Lean file, FROZEN file, instruction or config file; nothing published; no Downloads folder opened or listed; no search from the home folder or a drive root. No sub-agent.


## 0. No watering down (item 9 of the physics instructions)

- **Weakened: nothing.** No result is written weaker than its carrier gives it.
- **Strengthened** (C18-4, FIX-ADDITIONS-1's corrections 16 and 17, after CHECK-ADDITIONS-1): the mark of L11 is **removed** from two pieces of mathematics that hold without it: al-7's second paragraph's first sentence (the quantum is on or inside the own surface of the frame it is with exactly when φ = f/γ is at most Q; the surface depends on the frame through φ alone), which now says "with no reading of any surface as a boundary", and the sentence "such chains exist, with a surface that only recedes, ...", which now begins "With no reading". The mark is **added** on one new sentence, the reading itself: "With his premise read as Document 6's L11 (the reading this derivation takes; his words do not carry it), that surface is the quantum's causal boundary at each moment." Under the earlier entry the mathematics read as resting on L11; it does not.
- **Narrowed, said in so many words at the place** (each in the told bullet of FOR_CHRIS item 21, in HANDOFF line 1454's "CHANGED by SERIES-ALIGN-18" part, in item 23 and line 1474, and in a note at each SPEC place):
  1. **al-7, first paragraph (C18-1, C18-5 (i)):** "in the round class, T1.5" becomes "in the round class with no amount outside the own surface, T1.5; with amount outside, that calculation breaks down further out (Document 11, 7.2)". Carrier: CHECK-DERIVE-OWN-SURFACE-GENERAL, section 4: "T1.5 needs all the amount inside". Not new: published Document 11 (v2.26.0), 3.1 (v) and 7.2.
  2. **al-7, "Without his premise" (C18-2):** "elsewhere one surface for all" becomes "elsewhere one surface for all at a finite value of the integral of f · dr". Carrier: DERIVE-RAINBOW-EDGE, section 0 (its fix A35, narrowed as the check's C28) and 6.2 (C28); CHECK-DERIVE-RAINBOW-EDGE, V21: "elsewhere, one surface for all at a finite value of the integral of f · dr is the merge, (M2) with one common ratio α_i/β_i (with A's number, α_i = β_i): right, and exact".
  3. **SPEC, 13 places (C18-5 (ii)):** each "(β) ... in the round class" now carries T1.5's class, no amount outside the own surface, and what holds with amount outside; the words of FIX-DERIVE-OWN-SURFACE-GENERAL's hand-back, section 4, rows 1 to 13. Not a published sentence.
  4. **Document 10, 3.5 (iii) (C18-5 (iii)):** a published sentence wider than its carrier, entered for the next edition with the check's exact form; nothing published changes.
- **Kept (C18-3):** N12's published clause "which is not a causal boundary on this page" is back in N12's proposed text, said of Z; the two entries no longer say it is dropped.
- **The premise of general relativity at stake** (item 8, from the sources, not restated beyond them): one causal boundary for every observer, made by laying one observer's number over every place, the merge of Document 10, (M2). C18-2 makes al-7 say exactly what the derivation carries about it: at a finite value of the integral of f · dr, one surface for all is that merge; the derivation names two other ways, neither at a finite value, and none of the three moves with the frame. C18-1 and C18-5 touch where an observer's own one-number calculation, which is that merge with its own number, breaks down: on its own surface exactly when no amount lies outside it, further out otherwise.
- **Unreviewed laws and imports the entered texts rest on** (this pass derives nothing): al-7's premises line as before (law (T), H-P HINT, OBSERVED at infinite distance; special relativity at a place, IMPORT, reduced, L2; P12, UNTRACED; HC and HV, HYPOTHESIS; L11, HINT); FIX-ADDITIONS-1, section 5: "P13, d2, DMU, CB-INSIDE, RE-P15 (UNTRACED); MOM-SPLIT (IMPORT, reduced); A3 and A4 (UNTRACED) for TICK and GC; L11 (HINT). None is general relativity's." For C18-1 and C18-5: T1.5 (SPECIFIC, round class), P17 and P22 (UNTRACED, the reading of "A's time"), and the rods of (β) (R4's or 3.3 (viii)'s), as the check's section 4 gives them. Alarm from this pass: none.


## 1. Every change, with its file, its line and the exact old and new text

Line numbers are those at 06:45. ⟨P1⟩ and ⟨P2⟩ (al-7's two paragraphs as they now stand in both files) are in `SERIES-ALIGN-18_work\rows.json` ("al7_P1_new", "al7_P2_new"): ⟨P1⟩ is the derivation's section 9 first paragraph with change A3 below; ⟨P2⟩ is the derivation's section 9 second paragraph as FIX-ADDITIONS-1 left it, with change A4 below. The check script finds each once in each file.

### A. al-7, the same six changes in `GR\FOR_CHRIS_WHEN_HE_RETURNS.md` (12.4 item 21, lines 803, 804, 806, 807) and `GR\HANDOFF.md` (line 1454)

A1. C18-4, FIX-ADDITIONS-1 correction 16 (its hand-back, section 2 (a), word for word). Old: "With his premise read as Document 6's L11 (the reading this derivation takes; his words do not carry it), along a quantum's path, the frame it is with at each moment being an observer at its place, on a platform or in any motion below C (a chain of 3.8): the quantum is on or inside that frame's own surface exactly when the frame's clock rate in A's units, φ = f/γ, is at most Q = 2G·𝓜_inside/(C²R) at the quantum's place, and on it exactly when the two are equal; the surface depends on the frame through φ alone ( `own_surface_along_quantum_path`, Lean proof to come)." New: "Along a quantum's path, the frame it is with at each moment being an observer at its place, on a platform or in any motion below C (a chain of 3.8), with no reading of any surface as a boundary: the quantum is on or inside that frame's own surface exactly when the frame's clock rate in A's units, φ = f/γ, is at most Q = 2G·𝓜_inside/(C²R) at the quantum's place, and on it exactly when the two are equal; the surface depends on the frame through φ alone ( `own_surface_along_quantum_path`, Lean proof to come). With his premise read as Document 6's L11 (the reading this derivation takes; his words do not carry it), that surface is the quantum's causal boundary at each moment."

A2. C18-4, correction 17 (section 2 (b)). Old: "and the whole sentence along those of them whose clock rate keeps changing; such chains exist, with a surface that only recedes," New: "and the whole sentence along those of them whose clock rate keeps changing. With no reading, such chains exist, with a surface that only recedes,"

A3. C18-1 with C18-5 (i). Old: "(that reading of the escape is UNTRACED for an arbitrary distribution; in the round class, T1.5)" New: "(that reading of the escape is UNTRACED for an arbitrary distribution; in the round class with no amount outside the own surface, T1.5; with amount outside, that calculation breaks down further out (Document 11, 7.2))". The words: "in the round class with no amount outside the own surface" (the fix's hand-back, section 4, rows 3, 9, 10, 13) and "with amount outside, that calculation breaks down further out (Document 11, 7.2)" (row 3); "T1.5" stays where it stood.

A4. C18-2. Old: "elsewhere one surface for all is one frame's number laid over every place, the step of E2," New: "elsewhere one surface for all at a finite value of the integral of f · dr is one frame's number laid over every place, the step of E2,". The words: DERIVE-RAINBOW-EDGE, section 0: "Elsewhere one surface for all at a finite value of the integral of f · dr is one frame's number laid over every place".

A5. The pointer of "the other changes against the published al-7", item 3 (follows from A1). FOR_CHRIS old: "3 your msg_631, msg_969 and msg_1121 added, with the paragraph that begins "With his premise"; 4" New: "3 your msg_631, msg_969 and msg_1121 added, with the paragraph that begins "Along a quantum's path" (it began "With his premise" before FIX-ADDITIONS-1's correction 16); 4". HANDOFF the same with "msg_631" for "your msg_631". Source: FIX-ADDITIONS-1, section 4, item 4: "after correction 16 that paragraph begins "Along a quantum's path"".

A6. C18-3, N12's proposed text. Old: "A's own surface with the escape read with A's amount in A's law, and Z; in the round class" New: "A's own surface with the escape read with A's amount in A's law, and Z, which is not a causal boundary on this page; in the round class". The clause is N12's published one, word for word (quoted as published in both entries and in the derivation's N12).

### B. The told texts

B1. FOR_CHRIS item 21, its "Said in so many words" bullet (line 812). Old: "N12's published clause "which is not a causal boundary on this page" (said of Z) is not in its proposed text; al-7 keeps the point: "Z is no frame's own surface" and "His later words (3 December 2026) put the causal boundary at a finite value of the integral of f · dr, where Z is not (3.1 (iii))."" New: "N12's published clause "which is not a causal boundary on this page" (said of Z) is kept in its proposed text: al-7 carries the point ("Z is no frame's own surface"; "His later words (3 December 2026) put the causal boundary at a finite value of the integral of f · dr, where Z is not (3.1 (iii)).") but not in those words (SERIES-ALIGN-18, queue C18-3)."

B2. FOR_CHRIS item 21, a new bullet after it (lines 813 to 818): "**Brought up to date by SERIES-ALIGN-18 (6 December, 06:37 PST) in the texts above; each change told ...**", items 1 (Strengthened, A1, A2), 2 (Narrowed, A3), 3 (Narrowed, A4, with the derivation's section 0 sentence "The file names two other ways to one surface for all, neither at a finite value of the integral (a test by a limiting value, Z; a surface fixed by the arrangement alone), and none of the three moves with the frame (6.2)." word for word, and "al-7 names Z ("with the zero kind it is Z"); it does not name the surface fixed by the arrangement alone."), 4 (Kept, A6).

B3. HANDOFF line 1454, its TOLD part: the same change as B1 (with "(of Z)"), then a new part "· CHANGED by SERIES-ALIGN-18 at 06:38 PST (6 Dec, by date; ...)" with STRENGTHENED, NARROWED (two) and KEPT, the same contents as B2.

### C. C18-5 (iii): Document 10, 3.5 (iii)

C1. `GR\FOR_CHRIS_WHEN_HE_RETURNS.md`, 12.4, a new item 23 (lines 829 to 834), after item 22, before 12.5. C2. `GR\HANDOFF.md`, a new line at the end (line 1474, "06:40 PST (6 Dec, by date), SERIES-ALIGN-18, queue C18-5 (iii) ..."). Both carry, word for word: the published sentence (the check, section 4: "One candidate, stated and not derived as the author's meaning: ... and in a round arrangement its clock law, 1 − 2G·m_P/(C²R), reaches zero exactly there"); the words that change (the fix's hand-back, row 14: "in a round arrangement its clock law, 1 − 2G·m_P/(C²R), reaches zero exactly there"); the check's exact form ("in a round arrangement with no amount outside P's own surface; with amount outside, it reaches zero further out (Document 11, 7.2)"); the narrowing in the check's words (section 4: "T1.5 needs all the amount inside; with content outside P's own surface, (β) stops on the sphere Λ_P/R = Ñ_P < 1 (R4's rods), or Λ_P/R = 1 − D̃_P(0) < 1 (3.3 (viii)'s rods, T1.1's own), and P's own surface has no place where (β) has a value."); not new (Document 11, 3.1 (v), 7.2, NU-9); for the author, the check's section 9 word for word (below); and that row 15 is not entered.

**The sentence for the author.** The queue gives it as "Document 10's sentence on the round arrangement goes on its next-edition list, with your yes; your Document 11 already states the exact form." Those words are not in the check; the check's own (section 9, also in the fix's section 6 in other words) are entered instead: "No question. One item to see: the published Document 10, 3.5 (iii), says of the calculation with an observer's own number that "in a round arrangement its clock law, 1 − 2G·m_P/(C²R), reaches zero exactly there" (on the observer's own surface). Your published Document 11 already says the exact form: on the own surface exactly when no amount of energy lies outside it, and further out otherwise. The Document 10 sentence goes on the list for its next edition (C11), with your yes."

### D. C18-5 (ii): `TR\docs\gr-doc10-causal-boundary\SPEC.md`, 13 places

Each old text found once before its edit; each new text is the fix's hand-back, section 4, word for word (that table gives both); each place gains the note "*[SERIES-ALIGN-18 (queue C18-5 (ii)): narrowed to T1.5's class, as CHECK-DERIVE-OWN-SURFACE-GENERAL finds (section 4 (ii), C11); the words are FIX-DERIVE-OWN-SURFACE-GENERAL's hand-back, section 4, row N. This was "..."]*" (rows 2, 8, 9, 10, 11, 12, 13 at the end of the sentence, item or table cell; row 5 inside its cell; the others right after the new text). Row 12's note adds: "The quoted words for E2 that end "(round class)" are not among the hand-back's texts and stand as they were." The state line (line 3) gains one sentence: "**Changed Sun 6 Dec 2026, 06:39 to 06:40 PST (by `date`)** by SERIES-ALIGN-18 ...", as SERIES-ALIGN-14 did.

| Row | Place (line) | Old (the hand-back's) | New (the hand-back's) |
|---|---|---|---|
| 1 | N4 (60) | "... is zero, in the round class." | "... is zero, in the round class with no amount outside that surface (T1.5); with amount outside, that clock rate is zero further out, on Λ_P/R = Ñ_P < 1 (DERIVE-OWN-SURFACE-GENERAL 6.2; Document 11, 7.2), and for an arbitrary distribution on Z̃_P (S1, S2)." |
| 2 | 2.7 (28) | "in the round class its clock rate is zero exactly on the observer's own surface. So ... is its own surface, in the round class" | "in the round class with no amount outside the observer's own surface its clock rate is zero exactly on that surface, and with amount outside it is zero further out (Document 11, 7.2). So ... is its own surface in the round class with no amount outside that surface" |
| 3 | F.3 subtitle (23) | "... breaks down (round class)." | "... breaks down in the round class with no amount outside the own surface; with amount outside, that calculation breaks down further out (Document 11, 7.2)." |
| 4 | N6 (62) | "in (β), in the round class, nothing ... (N4)." | "in (β), in the round class with no amount outside the own surface, nothing ... (N4); with amount outside, (β) has no value on the own surface (DERIVE-OWN-SURFACE-GENERAL 6.2 (c))." |
| 5 | P18 (167) | "DERIVED in the round class only (T1.5, SPECIFIC)" | "DERIVED in the round class with no amount outside the own surface (T1.5, SPECIFIC); with amount outside, (β) stops further out (Document 11, 7.2; DERIVE-OWN-SURFACE-GENERAL 6.2)" |
| 6 | item 8, point 4 (187) | "and in the round class it breaks down exactly on P's own surface." | "... exactly on P's own surface when no amount lies outside that surface, and further out otherwise (T1.5; Document 11, 7.2; DERIVE-OWN-SURFACE-GENERAL 6.2)." |
| 7 | item 8, point 5 (188) | "Shown in the round class only: (β) stops on the own surface." | "... stops on the own surface exactly when no amount lies outside it, and further out otherwise." |
| 8 | 6 (c) (192) | "which in the round class is the share of (β) (N4)" | "which in the round class with no amount outside the own surface is the share of (β) (N4); for an arbitrary distribution the share of (β) is zero on Z̃_P (S1), the own surface exactly when D̃_P(0) = 0 (S2)" |
| 9 | U7 (212) | "... one-number calculation (round class)" | "... one-number calculation (round class with no amount outside the own surface)" |
| 10 | U10 (215) | "... at a finite time (round class)" | "... at a finite time (round class with no amount outside the own surface; with amount outside, that account has no value on the own surface: DERIVE-OWN-SURFACE-GENERAL 6.2 (c))" |
| 11 | NR-3 (232) | "since 5 December, for the round class, the share ... on P's own surface (T1.5)" | "since 5 December, for the round class with no amount outside P's own surface, the share ... on that surface (T1.5); with amount outside, further out (Document 11, 7.2)" |
| 12 | NR-10 (239) | "the round class flagged, Document 11 cited as the holder of T1.5 and NU-9" | "the round class with no amount outside the own surface flagged, Document 11 cited as the holder of T1.5, 7.2 and NU-9 (with amount outside, (β) stops further out)" |
| 13 | controlling session, item 5 (271) | "(round class; P17 UNTRACED)" | "(round class with no amount outside the own surface; with amount outside, that clock rate is zero further out, Document 11, 7.2; P17 UNTRACED)" |

("..." stands for words that are the same in old and new; the full texts of every row are in `rows.json`, "spec_rows", cut by the script from the hand-back.)


## 2. Each item's state

| Item | State | Where |
|---|---|---|
| C18-4 | **Applied** | A1, A2 (and the pointer A5) in both entries, word for word from FIX-ADDITIONS-1, section 2; told in B2, B3: the L11 mark removed from two pieces of mathematics (a strengthening), added on the new reading sentence |
| C18-1 | **Applied** (the check confirms the condition; C18-5 (i)) | A3 in both entries, the fix's words; told as a narrowing, not new (Document 11, 3.1 (v), 7.2) |
| C18-2 | **Applied: the sentence was wider than the derivation** | A4 in both entries, the derivation's section 0 words; told as a narrowing, with the derivation's sentence on the two other ways quoted beside it |
| C18-5 (ii) | **Applied**, at all 13 places the check names (section 3, item 1) | D: SPEC rows 1 to 13, each with its note naming the check |
| C18-5 (iii) | **Entered** | C1 (FOR_CHRIS 12.4 item 23), C2 (HANDOFF line 1474); with the check's sentence for the author |
| C18-3 | **Not carried in so many words: the clause added back** | A6 in both entries; B1, B3 say so. al-7 says "Z is no frame's own surface" and "His later words (3 December 2026) put the causal boundary at a finite value of the integral of f · dr, where Z is not (3.1 (iii))", and its [Z] block "that this zero is any observer's causal boundary is not derived"; none says that Z is not a causal boundary on the page |


## 3. For the project manager (listed, not changed)

1. **The queue's number of SPEC places.** C18-5 (ii) says "N4, 2.7 and the five other SPEC places the check names"; the check (section 4 (ii)) names eleven others: the six the derivation already listed (P18, points 4, U7, U10, NR-3, NR-10) and the five it added (F.3, N6, point 5, 6 (c), item 5). All 13 carry the same widening and the fix's hand-back gives a text for each, so all 13 are applied; the backup undoes any of them.
2. **Row 1's sphere.** "on Λ_P/R = Ñ_P < 1" is the sphere with R4's rods; with 3.3 (viii)'s rods (T1.1's own) the check gives Λ_P/R = 1 − D̃_P(0) < 1 (section 4). "Further out" holds with both. Entered word for word; the row does not name the rods.
3. **"Not yet understood" beside S1 and S2** (the fix's section 5, item 5, for the consistency pass with the check's V3; not in this queue): N4's last sentence ("For an arbitrary distribution, where (β) stops is not yet understood"), 2.7's "(for an arbitrary distribution not yet understood)", point 5's "Not yet shown: (β)'s stop for an arbitrary distribution (O1)" and NR-3's "for an arbitrary distribution not yet understood (O1)" now stand beside rows 1 and 8, which give Z̃_P for every distribution (S1, S2); only D̃_P(0)'s value for clock surfaces that are not round waits on CU1. Left as they are, they say less than the checked derivation carries (item 9): for the next pass. The same holds for al-7's "UNTRACED for an arbitrary distribution" (A3) and the derivation's RE-P15.
4. **6 (c)** now reads "...(S2), and for an arbitrary distribution is O1.": the old sentence's last clause stays after row 8's text.
5. **N6's next sentence** keeps "(round class, on P19)"; NR-10's quoted words for E2 keep "(round class)". Neither is in the hand-back's rows.
6. **"(Document 11, 7.2)" inside al-7**, a text of Document 11: on the page it would read "(7.2)". Entered word for word.
7. **The third way** to one surface for all, "a surface fixed by the arrangement alone", is named by the derivation (section 0, 6.2) and not by al-7, as the check's C31 left it; told in both entries.
8. **The derivation's own section 9** still has the old A3 and A4 places (`check_align18.py`, check 0); the entries now differ from it there, and its change list item 3 still names the paragraph "With his premise ... without it" (FIX-ADDITIONS-1, section 4, item 4). A derivation is not edited here.
9. **Not entered (not in the queue):** the fix's row 15 (Document 11's "What this page does not say", a wording item); DERIVE-OWN-SURFACE-GENERAL, section 15, item 4 (DERIVE-STEP-OBS R9 and 6.4, "(BEYOND_GENERAL T1.5, round class)").
10. **The backups:** `GR\HANDOFF.before_align18.md`, `GR\FOR_CHRIS_WHEN_HE_RETURNS.before_align18.md`, `TR\docs\gr-doc10-causal-boundary\SPEC.before_align18.md`; the old reading copy in the work folder.


## 4. The check script, the word check, and the files

`check_align18.py` (run `python -I -B -X utf8 check_align18.py` in `SERIES-ALIGN-18_work\`), its checks at its last run (`check_align18_output.txt` has the details):

```
PASS  0. the derivation's section 9 still has al-7's two old places once each (C18-1, C18-2); FIX-ADDITIONS-1's new texts are in it
PASS  1. every piece entered stands word for word in its source (15 checks)
PASS  2a. the fix hand-back's section 4 gives 13 SPEC rows
PASS  2b. SPEC: each row's old text once in the backup and gone now (outside the notes, which quote it), its new text once now, its note once
PASS  2c. SPEC: undoing the 13 rows, their notes and the state line's sentence gives the backup byte for byte
PASS  3a. HANDOFF: each al-7 old text once in the backup, gone now, its new text once now
PASS  3b. HANDOFF: al-7's first paragraph = the derivation's with C18-1; second = the derivation's (after FIX-ADDITIONS-1) with C18-2
PASS  3a. FORCHRIS: (the same)
PASS  3b. FORCHRIS: (the same)
PASS  3c. FOR_CHRIS: every changed line inside 12.4
PASS  3d. FOR_CHRIS: item 23 after item 22, before 12.5
PASS  3e. HANDOFF: only the C17-2 line changed (same line number), this pass's line appended; other writers' lines only appended at the end
PASS  3f. HANDOFF: undoing this pass's edits on the C17-2 line gives the backup's line byte for byte
PASS  4. check_words.py, each file and its backup
PASS  4b. the brief's listed words in the text this pass added (other writers' HANDOFF lines left out): none
PASS  5. the reading copy written after the file and holding this pass's texts
ALL PASS
```

**The word check** (`GR\project\tools\check_words.py`), each file against its backup: HANDOFF 236 → 236 in our own sentences (4 → 4 in Lean names, 5 → 5 in the author's quoted words), the same set of hits; FOR_CHRIS 26 → 26 (0, 5 → 5), the same set; SPEC 0 → 0. **No new hit** in this pass's sentences; check 4b also finds none of the brief's longer list in the text this pass added. Outputs in `SERIES-ALIGN-18_work\cw\`.

Files in `TR\reviews\SERIES-ALIGN-18_work\`: `check_align18.py`, `check_align18_output.txt`; `rows.json` (⟨P1⟩, ⟨P2⟩, the corrections 16 and 17, the three C18 pairs, the 13 SPEC rows); `cw\` (the word check's outputs, before and after); `FOR_CHRIS_WHEN_HE_RETURNS.before_align18.html` (the old reading copy), `html_kicker.txt`, `html_time.txt`.
