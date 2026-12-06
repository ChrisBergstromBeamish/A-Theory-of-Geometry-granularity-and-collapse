STATE (OBJ-FIX-2, Friday 4 December 2026, 12:36 PST by `date`): DONE. THEORY_COMMON read (sections 0, 2, 2a, 5, 6, as the brief asks); the section OBJ-FIX-2 of `specs\WAVE3_MESSAGES.md` read, no other section. Three v0.3 candidates written beside the v0.2 candidates, which are unchanged; nothing in the axioms folder or anywhere else changed. Corrections 1 to 8 and 10 applied (7 and 10 in part, 6 with its reach); correction 9 recorded here as errata, because `FIX_LOG.md` is not edited. Counts recomputed by program: every block agrees with its count line and with the check's figures. One-holder pass: six of the check's seven doubles closed, the seventh (D-g) left as the check says; the pass finds doubles the check did not list (section 6). Next: the controller's decision on section 6's candidates and on the reach of correction 6; the author's answer to the one question of section 8.

# FIX_LOG_2: the second candidate round of the three object files (OBJ-FIX-2, 4 December 2026)

Written by the agent OBJ-FIX-2 on the brief "OBJ-FIX-2: the three object files, second candidate (the check's ten corrections)" (`specs\WAVE3_MESSAGES.md`). Paths: **AX** = `LEAN\patterns\reports\unified\axioms_premises\`; **WHW** = `AX\WHO_HOLDS_WHAT_v0.1.md`; the check = `CHECK-OBJ.md` beside this file; the first log = `FIX_LOG.md` beside this file.

**Files written** (all in `library\objects_candidate\`):
- `OBJECT_GEOMETRY_v0.3_candidate.md` (from `OBJECT_GEOMETRY_v0.2_candidate.md`)
- `OBJECT_GRANULARITY_v0.3_candidate.md` (from `OBJECT_GRANULARITY_v0.2_candidate.md`)
- `OBJECT_COLLAPSE_v0.3_candidate.md` (from `OBJECT_COLLAPSE_v0.2_candidate.md`)
- this file.

**How.** One script (`apply.py`, in the session's scratchpad) made every edit from the v0.2 texts. Each edit names a line and asserts that the text it replaces occurs exactly once on that line; all 84 did. No line was added or removed above each file's new final section, "Changes, 4 December 2026, the second candidate round (OBJ-FIX-2)", so **every line number of the v0.2 candidates (the check's "C-L") is the v0.3 candidate's too**; for the Collapse file it is also v0.1's. A program diff of v0.2 against v0.3 (`diffcheck.py`) finds 13 changed lines in the Geometry file, 38 in the Granularity file and 14 in the Collapse file, each one a line the edit log names, and no other. Every old and new text, word for word, is in appendix A.

What this round does not do: it changes no mathematics, closes no "to define", adds no definition and changes no label. The check's word "pointer" is applied as the first round applied it: the row or entry keeps one line saying what the item is and where it is held, the home's state is the state, and what the home does not hold stays beside the pointer, marked "Kept here, because … does not hold" (the check, section 9: "what a home lacks stays beside the pointer").

---

## 0. In short

| CHECK-OBJ correction | Applied | Where (v0.3 line = v0.2 line) |
|---|---|---|
| 1. The Geometry's D-3 | **exactly as given** | G L688 |
| 2. K-M3.4: G2's conditions | **as given, one phrase changed** (section 1, item 2) | R L267 |
| 3. GRN-28 a pointer; Layer 2's count | **exactly as given** | R L124, L256 |
| 4. Stability, the grain's size, the domain | **as given** (its GEO-X-8 part has no exact old text; done as section 1 says) | C L44, L593; G L369, L687 |
| 5. X-10 and TM-9 pointers; counts | **exactly as given** | C L477, L335, L342, L496, L498 |
| 6. The one unit | **as given, with its reach** (the reach the check left to the controller: section 1, item 6) | G L624, L634, L636, L178, L187; R L442, L459, L461, L309, L355, L372, L391, L408, L426, L21, L226; C L486 |
| 7. K-Q.9 a pointer; K-S.12 | **K-Q.9 exactly; K-S.12 in part** (the row holds a second zero that S-h does not hold) | R L312, L338, L319 |
| 8. NEAREST beside pointers | **exactly as given** | R L100, L448, L449, L519, L520 |
| 9. `FIX_LOG.md`'s own text | **recorded as errata here** (section 5); `FIX_LOG.md` is not edited | — |
| 10. The momentum citations | **at 4 of the 7 places**; the other 3 do not hold the old text | G L714; R L793; C L42, L608 |

Counts after the round (section 3), each recomputed by program from the State column of every row: the Geometry **90 items · 34 FIXED · 51 NOT FIXED · 5 FREE BY RESULT** (7 pointer rows); the Granularity file **76 · 38 · 36 · 2** (19 pointer rows); the Collapse file **75 · 35 · 38 · 2** (15 pointer rows); all three **241 · 107 · 125 · 9**, 41 pointer rows (before the round: 252 · 118 · 125 · 9, 30 pointer rows). Every figure the check gives is met.

The first log's seven questions (section 4): 1, 3, 4, 5 and 6 withdrawn, each with the check's evidence; 2 written as a derivation task, T-2; 7 kept for the author (section 8).

The one-holder pass (section 6): of the check's seven doubles, D-a to D-f are closed and D-g is left as the check says. **Doubles are left:** two certain (Ω, the Geometry's S-a with the Granularity file's K-S.8; λ_G, G-d with K-G.5), five groups that are probable and need their sources read before a pointer is made, one item counted twice inside the Geometry file (AN-3), and M-10, which is the author's question.

---

## 1. The ten corrections, one by one

1. **The Geometry's D-3 (L688). Applied exactly.** Old: "Its state differs inside this file (DEFINED TWICE at GEO-X-7; listed in the Together block's "Not defined here") and between files (Granularity: PROSE ONLY); not resolved in the merge round". New: the check's text, "Until the candidate fix round its state differed inside this file (…) and between files (Granularity: PROSE ONLY, GRN-9), and both entries now point to ADMISSIBLE; not resolved in the merge round".

2. **The Granularity file's K-M3.4 (L267). Applied, with one phrase changed.** The three statements of CB-INSIDE now carry G2's conditions: "for c > 0 and every ω_j > 0, a real clock factor q_j for every mode, q_j² = 1 − V_j²/c² at its read speed V_j = c²‖k_j‖/ω_j (`readInside_iff_real_clocks`; IP3 clock, IMPORT; its speed taken equal to c, RP premise 2, IMPORT); for every real c, a real rest frequency w_j, ω_j² = c²\|k_j\|² + w_j² (`readInside_iff_rest_frequency`)". The marker of question 3 became the check's "(N1 of `CONSISTENCY_COLLAPSE_v0.3.md`: G2's conditions, missing since CO-8b, restored.)". **The phrase changed:** the check's new text ends "(G2, `PRINCIPLES_DRAFT_v0.6.md` line 144, word for word)". G2 at line 144 reads "for c > 0 and every ω_j > 0, every mode has a real clock factor q_j, …(…; the clock is the IP3 clock, IMPORT, with its speed taken equal to c, RP premise 2, IMPORT); and, for every real c, every mode has a real rest frequency w_j, …": the conditions, equations and Lean names are G2's, but the order of words is the row's, so "word for word" would be the same kind of claim the check corrected in the first log ("character for character", its 3-ii). Written instead: "(G2, `PRINCIPLES_DRAFT_v0.6.md` line 144: its conditions, its equations and its Lean names as G2 states them)". Checked by program: both of G2's clauses stand at v0.6 line 144 (and v0.5), with the conditions as the row now gives them.

3. **GRN-28 (L124) and Layer 2's count (L256). Applied exactly.** GRN-28's "State: PROSE ONLY. The tick belongs to the Collapse by RL-622's wording ("as part of Chris's Collapse"). **[Candidate fix round, TH-7 … question 1.]**" became the check's pointer text: "A pointer; not counted here: the tick is held by the Collapse, TM-5 with COL-20 (WHW row 17; RL-617, 8 November 2026: "Yes, it's part of my Collapse"; RL-622, …); the home's state is the state (COL-20: MISSING). Kept here, because the home does not hold them: RL-622's text and GC-INT's P-TICK, as quoted above. Until CHECK-OBJ this entry was counted PROSE ONLY in Layer 2." L256: "36 entries: 32 counted" → "31 counted"; "4 pointers" → "5 pointers", GRN-28 named; "PROSE ONLY 3 (GRN-7, 28, 46)" → "PROSE ONLY 2 (GRN-7, 46)". Added, as the line does for each earlier round: "(CHECK-OBJ, 4 December 2026, correction 3: GRN-28 made a pointer. Before it: 32 counted and 4 pointers; PROSE ONLY 3, GRN-28 in.)". Recount by program: DEFINED 20, wave domain DEFINED with the admission MISSING 5, MISSING 1, DEFINED TWICE 2, HIDDEN CHOICE 1, PROSE ONLY 2; 31 counted, 5 pointers (GRN-4, 8, 9, 11, 28). Agrees.

4. **Stability, the grain's size, the domain. Applied.** The Collapse file's L44 and L593: exactly the check's old and new texts. The Geometry's GEO-X-8 (L369): the check gives the new text of sense (a), not its old text; sense (a) is the whole clause from "(a) The author: does not decay;" to "("the stability theorem is to write")." It became "(a) The author's sense, a chance of the collapse (msg_36): held by the Collapse, COL-22 (stability MISSING there)", and the words COL-22 does not hold (COL-22 cites msg_36 and result 10 but quotes neither, and does not have "so stable ⟺ that chance is 0") stay beside it, marked "Kept here, because COL-22 does not hold them". Sense (b) (GEO-E04) stays. "· **DEFINED TWICE.**" → "· (a) held by the Collapse, COL-22; (b) **DEFINED**." D-2 (L687) names COL-22. One line more, as a stale reference: "What this object does not define", item 7 (L763), now says the author's sense of "stable" is held by the Collapse, COL-22.

5. **X-10 and TM-9 (the Collapse file). Applied exactly.** X-10's state "FIXED" → "held by A3, `A3_AND_P0_v0.6.md`, A3's row (a pointer; not counted here; msg_963)"; TM-9's → "held by A3, item 4 (`PRINCIPLES_DRAFT_v0.5.md`; v0.6 states it for N bodies at every moment) (a pointer; not counted here)". The value columns stay; their homes hold them (A3's row: "the complete count, …; momentum at every moment; charge and the signed baryon count"; v0.5 item 4: "The forces at one moment add to zero (`forces_at_one_moment_add_to_zero`)"). Counts as the check gives them: time 11 · 6 · 5 · 0 → 10 · 5 · 5 · 0 (L342); no single space 21 · 8 · 12 · 1 → 20 · 7 · 12 · 1 (L496); all 77 · 37 · 38 · 2 → 75 · 35 · 38 · 2 (L498). Each count line's list of pointers and of FIXED rows is brought into line with it, and keeps the count before this round. The Layer 2 summary of the time constants (L139) says TM-9 is a pointer.

6. **The one unit (D-a). Applied, with its reach.** The check's definite part: the Geometry's X-h (L624) and the Granularity file's K-X.2 (L442) are pointers to AN-1 with the standing-wave axiom, in the check's words; counts as it gives them (the Geometry: no single space 12 · 4 · 8 · 0 → 11 · 3 · 8 · 0, all 91 · 35 · 51 · 5 → 90 · 34 · 51 · 5; the Granularity file: no single space 11 · 5 · 5 · 1 → 10 · 4 · 5 · 1). The sentences after the Geometry's total (L636) that the change made false are brought into line ("Of the 35 fixed" → "Of the 34 fixed"; "and X-h is fixed by the standing-wave axiom (one unit)" → X-h "was counted FIXED here until CHECK-OBJ and is held by AN-1 since"; "S-c, X-i and Q-e point there" → "S-c, X-i, Q-e and X-h point there"), and the Layer 2 summary at L423.
   **The reach, which the check gives to the controller ("Reach, the controller's"), is applied too.** Why: (i) the brief hands over the check's ten corrections and reserves none; (ii) the home already says these rows point to it: AN-1 reads "the Geometry file's S-c and X-i, the Granularity file's K-Q.6 and K-S.6 and the Collapse file's X-19 point here", so K-Q.6 counted FIXED contradicted its own home; (iii) WHW row 12, "the equation stays the axiom's (AX line 18), and all three point to it", and msg_1095's "2: yes" (one holder) settle it, as the check's D-a says ("Settled on file, no question needed"); (iv) after K-X.2 became a pointer, the six rows "FIXED: s = ħ (one unit, by the axiom, K-X.2)" would have counted the one unit six times, through a pointer. So K-Q.6, K-C.4, K-F.4, K-I.4, K-G.3 and K-E.3 (L309, L355, L372, L391, L408, L426) take the same pointer state as K-X.2; their value columns stay. Counts: the check's figure for this reach, 77 · 39 · 36 · 2, is met before correction 7; with correction 7 the file stands at 76 · 38 · 36 · 2. The formula written out beside pointers became "one unit, by the axiom (AN-1)", as at GEO-X-6, at the five places the check names: the Geometry's L178 (GEO-Q-8) and L187 (GEO.Q.whole), the Collapse file's X-19 (L486), the Granularity file's ten lines, line 9 (L21), and GRN-5 (L226, its sentence "s_Q = s_* = s = ħ (one unit, by the axiom)"; GRN-5's statement of the choice, "(a) one s = s* = ħ", stays, as it states an option, not the unit). AN-1 holds "One unit for every space: s_Q = s_* = s = ħ" word for word (checked by program). **To undo the reach:** the six rows, the five places and their count lines are in the v0.2 candidates as they were; appendix A lists each edit with the tag "6r".

7. **K-Q.9 and K-S.12 (the Granularity file). K-Q.9 applied exactly; K-S.12 in part.** K-Q.9 (L312): "FIXED: zero" → "a pointer; not counted here; held by Q-i, `OBJECT_GEOMETRY_v0.1.md` (`sine_orthogonality`)"; electric charge 11 · 9 → 10 · 8 as the check gives it (9 · 7 with the reach's K-Q.6). **K-S.12** (L338): the check's condition is met: II-gran line 56 reads "\phi_+=\sqrt2\,\bar z_1,\qquad \phi_-=\sqrt2\,\bar z_2", and IIG line 146 reads "The two lowest profiles are \(\phi_i=\sqrt2\,\bar z_i\). The phases make their cross integral zero". But the row holds two zeros: φ₊, φ₋ ("Their mixed integral vanishes by phase integration") and the higher mode ("the higher mode by "Orthogonality by degree""; II-gran line 194, χ₃ = √12 z₂z̄₁² against φ₊). S-h holds only the first, and no Geometry row holds the second (searched: "by degree", "χ₃", "√12", "higher mode": none). Making the whole row a pointer would leave the higher mode's zero counted nowhere. So the state reads "FIXED: zero (the higher mode's, "Orthogonality by degree", counted here); the zero of φ₊, φ₋ is held by S-h, `OBJECT_GEOMETRY_v0.1.md` (φ₊ = √2z̄₁, φ₋ = √2z̄₂, II-gran line 56; S-h's √2z̄₁, √2z̄₂, IIG line 146), a pointer for that part, not counted here": the row stays one counted item, FIXED, and the spin count is unchanged (13 · 10 · 3 · 0). The Layer 2 summaries (L148, L172) say so.

8. **NEAREST beside pointers (D-f). Applied exactly.** GRN-20, new results, item 5 (L100): the check's old text matched once, with "c|t|" (the check writes "c\|t\|", the escape it uses everywhere; L100 is not a table row, so the bar stands plain); new: "its statement, its label (the author's, msg_1102, adopted msg_1107) and `least_step` stand there". The same one line at K-X.8 (L448), K-X.9 (L449) and GRN-U's rows (d) and (e) (L519, two places; L520), each naming its home (the registry, entry 2.2; the note to A5), as COL-12 does. The state words "DEFINED as NEAREST" beside these pointers went with the written-out text, as the first round dropped home states beside pointers. The homes hold every piece, checked by program: the note to A5 (`PRINCIPLES_DRAFT_v0.6.md`) holds the statement, "d(s_k) ≤ d(s) for every s ∈ S_η(P_k)", "d(s_k) = inf{d(s) : s ∈ S_η(P_k)}", `least_step`, `Nearest` and the label; the registry, entry 2.2, holds the statement, the Lean form "d c (cfg (k + 1) − cfg k) = sInf (d c '' Pass (Pk k) η)" (the line L100 wrote as "d(step k) = sInf (d '' Pass (P_k) η)") and the label.

9. **`FIX_LOG.md`'s own text. Recorded here as errata (section 5), not edited.** The brief allows four outputs and "change nothing else", and THEORY_COMMON section 2 says a file is never edited in place. Part (e), the questions, is section 4 of this file.

10. **The momentum citations. Applied at four places; three do not hold the old text.** "the note to A3 and central result 11" → "the note to A3, item 4, its MOMENTUM-1 sentence, and central result 11" at the Geometry's L714, the Granularity file's L793 and the Collapse file's L42 and L608 (once on each line). Not applied, old text not found: the Granularity file's **L737** reads "A3 (`PRINCIPLES_DRAFT_v0.6.md`, A3 and its note, item 4, "Momentum, at every moment")" and goes on to quote MOMENTUM-1's sentence word for word, so it already names item 4 and the sentence; **L801** is a row of the symbols table, listing where the letter "A3" is used ("A3 (`PRINCIPLES_DRAFT_v0.6.md`, A3 and its note"), not a citation of momentum; the Collapse file's **L165** reads "the note to A3, item 4, and central result 11, `PRINCIPLES_DRAFT_v0.6.md` ("Linear and angular by one condition"; MOMENTUM-1, `one_condition`", so it names item 4 and quotes the sentence. The check's purpose, that the cited text be exact, is met at all seven.

---

## 2. Changes beyond the ten (each a line that the ten made false or stale)

| Tag | File, line | Change | Why |
|---|---|---|---|
| H | all three, the title and the candidate note | "v0.3 candidate"; a note on this round put before the v0.2 note | the file's own identity |
| 3c | R L256 | the count before this round, in the line's own form | the line keeps every earlier round's count |
| 4c | G L763 | "What this object does not define", item 7: the author's sense of "stable" held by the Collapse, COL-22 | stale after correction 4 |
| 5c | C L139, L342, L496, L498 | the Layer 2 summary of the time constants; each count line's lists of pointers and FIXED rows; the counts before this round | false after correction 5 |
| 6c | G L423, L636; R L148, L180, L188, L196, L204, L212 | the Layer 2 summaries of the constants; the sentences after the Geometry's total | false after correction 6 |
| 7c | R L148, L172 | the Layer 2 summaries of K-Q.9 and K-S.12 | false after correction 7 |
| Q2 | R L292 (K-1.7), C L331 (TM-5) | "For the author: `FIX_LOG.md`, question 2." → "Not a question for the author since CHECK-OBJ (its section 6): a derivation task, `FIX_LOG_2.md`, task T-2." Both texts stay, as the check says, until the task is done | the check withdraws question 2 from the author |

Nothing else changed: the program diff finds no changed line outside appendix A.

---

## 3. The counts, recomputed by program and compared with the check's figures

`onehold.py` reads every Layer 3 row's State column (a row whose state begins "held by" or "a pointer" is a pointer and is not counted; the first words FIXED, NOT FIXED, FREE BY RESULT otherwise), recounts every block and the total, and compares each with the count line the file states. Every block and every total **agrees**, in all three files. One row needed care: the Granularity file's K-Q.8 has unescaped bars in its item, "E_q ≥ ω₁|m|s_q", which split the table row (it was so in v0.2); the program reads its state, NOT FIXED, from the cell after them. Layer 3 IDs used twice in one file: none.

| File, block | Before (v0.2, recounted) | After (v0.3, recounted = stated) | The check's figure | Met |
|---|---|---|---|---|
| Geometry, no single space | 12 · 4 · 8 · 0 | 11 · 3 · 8 · 0 | 11 · 3 · 8 · 0 | yes |
| Geometry, all appendices | 91 · 35 · 51 · 5, 6 pointers | 90 · 34 · 51 · 5, 7 pointers | 90 · 34 · 51 · 5 | yes |
| Granularity, electric charge | 11 · 9 · 2 · 0 | 9 · 7 · 2 · 0 | 10 · 8 (correction 7 alone); 9 · 7 with the reach's K-Q.6 | yes |
| Granularity, spin | 13 · 10 · 3 · 0 | 13 · 10 · 3 · 0 | (K-S.12 conditional) | see correction 7 |
| Granularity, colour; flavour; inertia; gravitational coupling; charge coupling | 8 · 5; 8 · 5; 7 · 4; 7 · 3; 6 · 3 | 7 · 4 · 3 · 0; 7 · 4 · 3 · 0; 6 · 3 · 3 · 0; 6 · 2 · 4 · 0; 5 · 2 · 3 · 0 | each one fewer item and FIXED under the reach | yes |
| Granularity, no single space | 11 · 5 · 5 · 1 | 10 · 4 · 5 · 1 | 10 · 4 · 5 · 1 | yes |
| Granularity, all appendices | 84 · 46 · 36 · 2, 11 pointers | 76 · 38 · 36 · 2, 19 pointers | 83 · 45 (core); 77 · 39 · 36 · 2 (with the reach); one fewer item and FIXED for K-Q.9 | yes (77 − 1 = 76, 39 − 1 = 38) |
| Granularity, Layer 2 | 36 entries, 32 counted, PROSE ONLY 3 | 36 entries, 31 counted, 5 pointers, PROSE ONLY 2 | 31 counted; 5 pointers; PROSE ONLY 2 | yes |
| Collapse, time (1) | 11 · 6 · 5 · 0 | 10 · 5 · 5 · 0 | 10 · 5 · 5 · 0 | yes |
| Collapse, no single space | 21 · 8 · 12 · 1 | 20 · 7 · 12 · 1 | 20 · 7 · 12 · 1 | yes |
| Collapse, all appendices | 77 · 37 · 38 · 2, 13 pointers | 75 · 35 · 38 · 2, 15 pointers | 75 · 35 · 38 · 2 | yes |
| Collapse, Layer 2 | 38 entries, 34 counted | unchanged | — | yes |
| **All three** | 252 · 118 · 125 · 9, 30 pointers | **241 · 107 · 125 · 9, 41 pointers** | — | — |

Every other block is unchanged and agrees with its count line (the program's full output is in appendix B's source, `onehold_v0.3.txt` in the scratchpad; its figures are in appendix B).

---

## 4. The seven questions of `FIX_LOG.md` section 9

The check searched the author's archive for each (its section 6, with its "Searched:" lines); its findings are quoted here word for word. His words are HINTs; they settle only how he divides the work among the objects, which is his to divide.

**Question 1, the tick: one quantity or two? WITHDRAWN (answered on file).** The check: "Found: RL-617 (8 November 2026), to "a collapse happens only at a tick": "Yes, it's part of my Collapse". RL-622 (8 November 2026), "Adopt it as my premise (Recommended)", to the text "time comes in ticks … as part of Chris's Collapse beside "a collapse happens only at a tick" (RL-617). An object's wave changes only at its ticks … The tick's size is a constant". RL-250 (28 October; Granularity holds the tick, the Collapse the counted tick) is earlier; the later words lead." And: "GRN-28's tick (RL-622 and P-TICK) is, in his adopted words, part of his Collapse, so GRN-28 points to the Collapse whichever reading of τ holds; and his words name one tick with one size, the tick at which a collapse happens, which is COL-20's "collapse tick"." Applied: correction 3. What stays is mathematics, task T-1 below.

**Question 3, the conditions on CB-INSIDE at K-M3.4. WITHDRAWN (answered by the mathematics on file).** The check: "axiom G2 (`PRINCIPLES_DRAFT_v0.6.md` L144) and the Lean theorems state the conditions, "for c > 0 and every ω_j > 0" (`readInside_iff_real_clocks`) and "for every real c" (`readInside_iff_rest_frequency`); without the first, V_j = c²‖k_j‖/ω_j has no value at ω_j = 0. THEORY_COMMON section 5: "Never weaker than the carrier, never stronger. Every condition of the Lean statement stays in the sentence." The row's text came from M-8's copy before CO-8b's row 86 (CC3 N1): a slip in a move, not a reading to choose." With the author's standing words it cites: msg_824 (29 November 2026), "We don't get to decide. The math, and conservation laws decide"; msg_993 (1 December 2026), the mathematics is load bearing. Applied: correction 2.

**Question 4, "stable" and the grain's size. WITHDRAWN (answered on file).** The check: "msg_36 (archive of 12 November 2026): "You'll calculate stability from granularity and collapse. It's just the chance that it will collapse to another admissable (stable) state."; msg_112 (16 November 2026): "The stability comes from the small amount of admissable possibilities that are passed from granularity to collapse."; msg_921 (30 November 2026): "The collapse has to pick a stable solution."; central result 10 (principles v0.6 L268): "Decays are the collapse separating a particle's internal spaces … A particle is stable exactly when no separated option carries its conserved totals". W-0086 (17 October 2026): "Granularity picks the size of the grain."; msg_996 (1 December 2026): "We previously proved a minimum distance, and time is a distance."" And: "his sense of "stable" is a chance of the collapse (the odds, held by the Collapse, WHW row 5, msg_962) over the options Granularity passes, and a decay is the collapse; so the Collapse holds it, in COL-22, where it already stands MISSING (result 10's "math: to define" stays). The Geometry's GEO-X-8 sense (a) and D-2 point there; GEO-X-8 sense (b) (energy-norm stability, GEO-E04) is a different question and stays the Geometry's … The grain's size: the later word makes the grain the proved minimum step, held by Granularity (GRN-20; WHW Q7, msg_1101), agreeing with W-0086". Applied: correction 4. What stays: the mathematics of stability, "to define" at COL-22 (result 10's stability clause), a task of the Collapse file, not a question.

**Question 5, the collapse's domain. WITHDRAWN (answered on file).** The check: "msg_992 (1 December 2026): "We've already defined collapse. Don't use my restatement here. It was loosely defined as acting on every internal space and also m3,1 on particle in the causual boundary (past, present and future)." and "I think the cosmology work will be required in order for us to get the complete definition."" And: "the domain is part of his definition of the collapse, so it is the Collapse's own item, held where it already stands (COL-3, PROSE ONLY; X-6, NOT FIXED) … Its complete definition stays to define (the cosmology work)." Applied: correction 4.

**Question 6, the conserved totals as a constant of the Collapse. WITHDRAWN (answered on file).** The check: "msg_963 (1 December 2026): "Let's put a list of laws (such as F=MA) and conservation laws that we are using under axioms in the premise document. If conservation laws are an AXIOM, then we can prove the premise that collapse keeps everything by using the AXIOM of conservation laws. This is how I'd like to structure it."; msg_976 (1 December 2026): "In or AXIOM, we'll define conservation laws properly"; msg_1095 (2 December 2026): "2: yes."" And: "the conserved totals are axiom A3's; that the collapse keeps them is to be proved from the axiom. X-10 points to A3, not counted … The same words reach TM-9 (A3 item 4's "The forces at one moment add to zero" and its Lean), which the question did not name." Applied: correction 5. What stays: that the collapse keeps the totals, proved from A3 (COL-14), a task, not a question.

**Question 2, the tick's scale. NOT A QUESTION FOR THE AUTHOR: written as a derivation task, T-2.** The check: "his later words put the smallest step in time on the proved minimum step (time as a distance: GRN-20, GRN-25) and the anchors (registry 3.3 with ħ); none of his words uses ω_max. Whether π/ω_max, for a packet whose top frequency is ω_max, is that step is a derivation". His words it found (HINT): msg_864 (30 November 2026), "We needed a minimum distance in space and time so that the internal spaces of the particle didn't interfere with themselves." and "we need an anchor to say "what small is, which is what everything is based off of." Whatever the vibrations is our "minimum size". Everything else is based on that. It's also based on the planks constant."; msg_996 (1 December 2026), "We previously proved a minimum distance, and time is a distance."

**Task T-2. What is not yet understood:** whether the scale that RL-622's adopted text gives the tick, π/ω_max ("The tick's size is a constant, with natural scale pi/omega_max"; "its scale needs omega_max, from the vacuum's energy, A7", kept at the Granularity file's K-1.7, L292), is the smallest step in time that the files derive, and how either stands to the scale reference of the Collapse file's TM-5 (L331), which "stops at registry entry 3.3 (just is) and awaits registration" (COLLAPSE-DEF D7). What is on file to start from, each at its label: the pure-time step, (1 − η)Q/E ≤ |t| (MS (32); GRN-25; `pure_time`, DERIVED on A4); GRN-20, new results, item 3: at η = 0 "every zero of A(0, t) has |t| ≥ (π/2)Q/E, with equality for equal shares at frequencies 0 and ω (at t = π/ω)" (LS section 4, mathematics by hand; not in Lean); the top frequency's home, GRN-U with K-X.13 (NOT FIXED; WHW section 7, Q2); registry entry 3.3, "One registered vibration: the size, "what small is"" (msg_864), with ħ (registry 3.1), whose anchor AN-3 is not yet registered. The task: for packets whose top frequency is ω_max, say whether π/ω_max is a lower bound, an upper bound, or neither, of the least pure-time step; for which packets the two are equal; and what registry entry 3.3 gives once AN-3 is registered. Whose: the mathematics (msg_824). Both texts stay at K-1.7 and TM-5 until it is done.

**Task T-1 (what the check says stays of question 1).** Not yet understood: whether P-TICK2's acc = offset/τ², "the offset per collapse tick is an acceleration times the tick squared" (COL-20; UNTRACED), holds; ODDS-5's report: "Nothing on file derives that successive collapses add offsets as second differences". A derivation, not a question.

**Question 7, the zero pairing of the photon's outcomes (M-10). KEPT for the author:** section 8, in full.

---

## 5. Errata to `FIX_LOG.md` (correction 9; `FIX_LOG.md` itself is unchanged)

Read `FIX_LOG.md` with these corrections:

- **(a) Its header (line 15) and section 1.** For "text kept beside a pointer was copied by the script from the v0.1 line, character for character (every digit unchanged)", read: "word for word and digit for digit; five kept texts are reworded without change of content (GEO-X-7, S-c, X-i, Q-e, K-M3.3)".
- **(b) Section 6, the row "§2, not carried".** For "Pending item 19's "required to be unique" lists: not checked by any v0.3 read and not by this round", read: "carried: the Granularity file's "What … needs to be unique", every space (C-L276 to C-L431)".
- **(c) Section 7, its paragraph "What v0.6 changed".** For "(EP-11 gains the REGION-ACTION block; its cited line is unchanged)", read: "(EP-11 and REGION-ACTION are unchanged)".
- **(d) Sections 0, 7a and 12.** The Granularity file's L232 carries two moved citations, not three (the pointer merged them), so: section 0, "74 moved from v0.5 to v0.6" → 73; section 7a, the heading "Moved, v0.5 → v0.6 (74)" → (73), its row "L232 (three, in the pointer)" → "(two, in the pointer)", and its count line "Granularity 31" → "Granularity 30"; section 12, "moved v0.5 → v0.6: **74** (… the Granularity 31; …)" → **73**, the Granularity 30.
- **(e) Section 9.** Questions 1, 3, 4, 5 and 6 are withdrawn, question 2 is task T-2 and question 7 stays: section 4 of this file.

---

## 6. The one-holder pass, by program, over the three v0.3 candidates

**Method** (`onehold.py`, `byspace.py`, `homecheck.py`): every Layer 3 row (282 rows: the Geometry 97, the Granularity file 95, the Collapse file 90) with its file, block, line and state; every Layer 2 entry (142: 68, 36, 38) with its state; every pointer (41 rows and 9 entries) with its home; every pair of counted items in different files whose item words overlap (Jaccard ≥ 0.30: 125 pairs, each read) or whose leading symbol is the same; and every place in the body where a formula, quotation or Lean name whose home is elsewhere is written out. Appendix B lists every item ID and where it stands.

**Pointers.** Every pointer names a home that exists, and no home is itself a pointer. Homes inside the object files: COL-10 (from 1-l), X-20 (K-M3.3), TM-5 (K-1.7, GRN-28), Q-i (K-Q.9), GEO-X-19 (M-3, M-4), GRN-OPT (M-5, COL-6), K-M3.4 (M-8), GRN-25 (TM-6), Q-l, C-i, F-h (Q-6, C-6, F-6), K-M3.5, K-M3.6 (X-17, X-18), GEO-X-20 (COL-18), GRN-20 (COL-19, COL-27); outside them: AN-1, AN-2, A3, TRIP-DOMAIN, ADMISSIBLE, NEAREST, the registry's entry 2.2, COL.placements (an export of the Collapse file).

**The check's seven doubles:**

| Double | State in v0.3 |
|---|---|
| D-a, the one unit | **closed**: X-h, K-X.2 and the six per-space rows point to AN-1; the formula beside pointers cut at the five places named. Left, because the check names no correction for them; none holds or counts an item: lines that still write the unit's value out, "s = ħ" or "s_q = s = ħ", beside a reference to GRN-5 or to a row (the Granularity file's GRN-31, L136; the electric block's "Not defined here", L146; the "What … needs to be unique" lines L317, L361, L378, L396, L414, L431; GRN-T, L663; the gaps, item 8, L752), GRN-5's statement of option (a), and the Geometry's L636, which says that AN-1 holds it. The same kind of text the reach cut; a next round can cut them the same way |
| D-b, the electric sine-mode zeros | **closed**: K-Q.9 points to Q-i |
| D-c, the spin zeros | **closed for φ₊, φ₋** (K-S.12 points that part to S-h); the higher mode's zero is held once, at K-S.12 |
| D-d, A3's statements as Collapse constants | **closed**: X-10 and TM-9 point to A3. The export COL.at-once (L65) still lists `forces_at_one_moment_add_to_zero` among the Lean it exports; an export, not a counted item |
| D-e, the tick | **closed**: GRN-28 points to TM-5 with COL-20 |
| D-f, NEAREST beside pointers | **closed** at the five places. Left by design: the premise table's law list names NEAREST with its label (Granularity L835), as every law list must |
| D-g, CB-INSIDE's inequality written out (Collapse L549, L660) | **left**, as the first log and the check leave it ("kept by the template") |

**Doubles the check did not list, found by this pass** (each counted in two files, or in one file twice; none changed here, because the brief applies the check's ten; each is for the controller):

1. **Ω, the spin Form's constant: a double.** The Geometry's S-a (L500), "Ω, angular distance/time (number) | NOT FIXED | ω₀ = √3Ω", and the Granularity file's K-S.8 (L334), "Ω (number) | NOT FIXED | paired E₀ and ω₀ = √3Ω …". The same constant, the same relation, NOT FIXED in both. The Granularity file's own Layer 1 gives "the waves, spectra and constants" to the Geometry (L46).
2. **λ_G: a double.** The Geometry's G-d (L581), "λ_G, time² (number) | NOT FIXED | registry 3.5; `Unfixed.Constants.lamG`", and the Granularity file's K-G.5 (L410), "λ_G (number) | NOT FIXED | "ω_n²(H)/ω_n²(0) = 1 + λ_G H …"". The same symbol on the same space, NOT FIXED in both.
3. **I and I_s: probably a double.** The Geometry's S-b (L501), "I = Q/(ω₀|A|²)", and the Granularity file's K-S.9 (L335), "I_s = s*/(ω₀|A|²) in fixed amplitude units", both NOT FIXED. The two letters are to be read in IIG and II-gran before a pointer is made.
4. **The ratios of a space's radius (or length) and speed: probably doubles.** The Granularity file counts NOT FIXED: K-Q.8 (ω₁ = πv_q/L_q), K-C.7 (ν_C = v_C/a_C), K-F.7 (v_F/L_F), K-I.6 (ν_I = v_I/a_I), K-G.6 (v_G/a_G), K-E.5 (c_E/R_E). The Geometry counts each space's two constants NOT FIXED (Q-a, Q-b; C-a, C-b; F-a, F-b; I-a, I-b; G-a, G-b; E-a, E-b) and, on five spaces, their common scale FREE BY RESULT (Q-j, C-h, I-g, G-h, E-i). One unknown per space, counted in both files in two forms.
5. **The spectral cutoff of a class: possibly a double.** The Collapse file's F-5 (L407), "The spectral cutoff ω_max of an admitted flavour class", and I-6 (L425), both NOT FIXED, against the Granularity file's K-X.13 (L453), "a finite admitted census, or a top frequency ω_max", the home of the top frequency (WHW section 7, Q2; msg_1101), to which the Collapse file's Layer 1 points. Whether a class's cutoff is K-X.13 on one space or another quantity is to be read in II-M Interface 5.
6. **The time floor's form on a space: possibly a double.** The Collapse file's Q-4 (L353), "|Δu_q| ≥ (1 − η)|m| s_q/E_q on the nonzero sector", FIXED, has the form of GRN-25's pure-time step (1 − η)Q/E ≤ |t| with Q = |m|s_q, and GRN-20 with GRN-25 is the minimum step's home (WHW section 7, Q7). C-5 (L390), "|Δu_C| + |δ|/ν_C ≥ B_C", has another form. To be read in II-M Interface 5.
7. **The standing-wave axiom written out in two object files (Layer 2).** The Geometry's GEO-X-6 (L365) and the Granularity file's GRN-3 (L222) each state the axiom with its mathematics, "exists ⟺ e^{2πiJ/s} = 1 ⟺ J = n·s", and each is given the state DEFINED (GRN-3 is counted in the Granularity file's Layer 2). WHW row 12: "the equation stays the axiom's (AX line 18), and all three point to it". Its home is `AXIOM_STANDING_WAVES_v0.5.md`.
8. **AN-3 counted in two rows of the Geometry file**, M3-e (L439) and X-k (L627), both NOT FIXED; the file says so itself (L636, "One item is counted in two rows: AN-3 (M3-e and X-k)").
9. **M-10 against the Geometry's overlap (D-13)**: the author's question (section 8).

Pairs read and found not to be doubles: the check's (Q-h against E-4; 1-f against TM-1 and TM-3; the other spaces' cross-integral rows, which have no Granularity counterpart); "dimension (choice)" (M3-a, 1-a) against "Per space or per dimension" (X-4), two different choices; K-S.10 (E_min as a number) and K-S.11 (the surds), held once each; the Collapse's per-space "reading the collapse keeps" rows against the Geometry's readings, different items; and the 100-odd pairs that share only the words "number" or "choice".

**Verdict: doubles are left.** Of the check's seven, six are closed and D-g is left as decided. The pass finds two certain doubles (items 1 and 2), five groups that are probable or possible and need their sources read before a pointer is made (items 3 to 7), one item counted twice inside one file (item 8), and M-10, which is the author's.

---

## 7. Premises, laws, general relativity, watering down

- **Premises.** This round adds no premise and changes no label. The author's words quoted in section 4 are HINTs, used only for who holds what, as the check used them. Labels quoted are the files' own.
- **Laws met**, labels unchanged: CB-INSIDE (MS A5; UNTRACED); NEAREST (AXIOM, the author's label, msg_1102, msg_1107); P-TICK (HINT, adopted) and P-TICK2 (UNTRACED); A3 (axiom); the IP3 clock (IMPORT) and RP premise 2 (IMPORT), both kept in K-M3.4's new text; REGION-ACTION (UNTRACED), untouched. No law is added, and none is offered in place of a derivation (rule 10): T-1 and T-2 are written as what is not yet understood.
- **General relativity (rule 8).** Correction 2 bears on it: K-M3.4 no longer states a real clock factor where the read speed has no value (ω_j = 0), a statement neither G2 nor the Lean makes; the row's sentence that general relativity's universal form GR2′ is not used, with the burden on it, stands unchanged. K-G.5 keeps "General relativity's premise λ_G = 0 (GR1) carries the burden." No mathematics of general relativity is used.
- **Watering down (rule 9).** Nothing is weakened. Every pointer moves only what its home holds, checked by program (`homecheck.py`: the one-unit formula at AN-1; NEAREST's statement, its inequality, its least, its Lean names and its label at the note to A5 and the registry, entry 2.2; A3's row; v0.5 item 4's sentence and Lean; Q-i; S-h; COL-22; TM-5; COL-20; G2's two clauses at line 144). What a home lacks stays beside its pointer (GEO-X-8's quotations; GRN-28's RL-622 and P-TICK; X-h's and the per-space rows' value columns; K-S.12's higher-mode zero, which stays counted). GRN-28 no longer carries its own state, PROSE ONLY: its prose stays beside the pointer, and its home's state, COL-20's MISSING, is the state. Correction 2 removes a statement stronger than its carrier, which keeps the result at the strength the Lean proves.

---

## 8. For the author

**The zero pairing of the photon's outcomes.** The Collapse file's row M-10 counts "The zero pairing ⟨φ_μ, φ_λ⟩ = 0 of the photon's distinguished outcomes" as a constant of the Collapse, NOT FIXED, which the "separate" step of principle C5 needs. On 2 December 2026 (msg_1110) you answered "sure." to "Who holds the overlap as a quantity? I recommend the Geometry." Is ⟨φ_μ, φ_λ⟩ a value of that overlap, and so the Geometry's, or a condition of the Collapse's "separate" step, and so the Collapse's? (The Geometry's overlap has no mathematics on file yet, so the files cannot show whether the two are one quantity.)
Searched (the check): "overlap" (68 files), "pairing|distinguished|zero pairing|inner product|⟨φ", "orthogonal|zero overlap|no overlap|separate step" in both archive folders; "overlap", "pairing" in the report folders by name. Found msg_1110 only; nothing on the photon's outcomes.
Searched (this round, more wordings): "photon.{0,60}(outcome|polari[sz]|channel)" and its reverse, "phi_mu|φ_μ|φμ|C5|separate step|separat(e|ion) (the|of) outcome", "overlap.{0,40}(geometry|quantity)", by `git grep -n -i --no-index -E` in both archive folders. Found: nothing on the photon's outcomes; msg_32 ("C5: "Everything is probably connected through overlap in M3,1, and the internal spaces are separate.""), which is root idea C5 of 12 November, not principle C5's step, and does not name the outcomes' pairing.

---

## 9. For the controller

1. **The reach of correction 6 is applied** (section 1, item 6, with the reasons). The check left it to you; undo by taking the "6r" edits of appendix A back from the v0.2 candidates.
2. **K-S.12 is applied in part** (correction 7): the row keeps the higher mode's zero, which no Geometry row holds.
3. **Correction 2's "word for word" is written as "its conditions, its equations and its Lean names as G2 states them"**, because G2's own word order differs.
4. **Correction 9 is in section 5 as errata**; `FIX_LOG.md` is unchanged.
5. **Correction 10** holds at four places; the other three already name item 4 and the sentence, or are not momentum citations.
6. **Section 6's doubles 1 to 8** are a next round's work, by the same method: read the two texts, point the non-holder to the holder (by WHW, or by the Granularity file's own Layer 1 for the waves' constants), keep what the home lacks. Items 1 and 2 need no further reading; items 3 to 6 need their sources (IIG, II-gran, II-M Interface 5); item 7 is WHW row 12 applied to Layer 2; item 8 is inside the Geometry file.
7. **K-Q.8's unescaped bars** ("E_q ≥ ω₁|m|s_q", in a table row) split the row when it is rendered; a wording fix (escape the two bars), not done here.
8. **Links** in the candidates are relative to AX, where adopted files would stand (as the first log says); from `library\objects_candidate\` they do not resolve. Adoption is a new file beside v0.1 in AX, never an edit in place.
9. **GR_PROMPT.md** was not read: the brief limits the reading, and nothing here derives or uses conservation, a clock rate, gravity or a causal boundary; the rows that point to A3 quote it.

---

## 10. What was read

THEORY_COMMON (returned whole by the reader; sections 0, 2, 2a, 5 and 6 used); the section OBJ-FIX-2 of `specs\WAVE3_MESSAGES.md`; one status line of `plan\03_BUILD_PLAN_AND_MASTER.md` (line 92, for a decision on the reach of correction 6: none there); `CHECK-OBJ.md` whole; `FIX_LOG.md`, its header and sections 0 to 2 and 6 to 12; the three v0.2 candidates by program, with about 70 of their lines in full (every line an edit touches and its neighbours); in AX, `ANCHORS_v0.2.md` line 85 (AN-1), `PRINCIPLES_DRAFT_v0.6.md` lines 52, 68 to 80 and 144 to 149, `PRINCIPLES_DRAFT_v0.5.md` line 50 (by search), `A3_AND_P0_v0.6.md` lines 1 to 6; the registry, entry 2.2 (line 50); IIG lines 140 to 150; II-gran lines 56, 58 and 194 (by search); the author's archive by `git grep` for question 7 (section 8). About 250 KB, most of it by script. No Lean opened, no `lake`, no web, no build, no commit.

Scripts (the session's scratchpad, run with `python -I -B -X utf8`): `apply.py` (the edits, with the exactly-once assertion; it writes `edits_log.json`, from which appendix A is made), `residual.py` (where a replaced text still stands: only in the files' change histories, or inside its own new text), `diffcheck.py` (v0.2 against v0.3, line by line), `homecheck.py` (each moved formula, quotation and Lean name at its home), `onehold.py` (the recounts and the one-holder pass), `byspace.py` (every Layer 3 item by space and file), `gen_fixlog2.py` (this file's appendices).

---

## Appendix A. Every edit, old and new, as the script applied it

In the order applied. Each old text occurred exactly once on its line (the script asserts it). Line numbers are the v0.2 candidate's and the v0.3 candidate's alike. G = the Geometry file, R = the Granularity file, C = the Collapse file.

**A-1.** header of the candidate; G L3.

Old:
```text
v0.2 candidate (4 December 2026; made from v0.1 of 2 December 2026)
```
New:
```text
v0.3 candidate (4 December 2026; made from the v0.2 candidate of the same day, which was made from v0.1 of 2 December 2026)
```

**A-2.** header of the candidate; G L5.

Old:
```text
**Candidate v0.2 (4 December 2026, the fix round OBJ-FIX).**
```
New:
```text
**Candidate v0.3 (4 December 2026, the second candidate round OBJ-FIX-2).** A new file beside `OBJECT_GEOMETRY_v0.2_candidate.md`, which is unchanged. It applies the corrections of the independent check of the three candidates, `CHECK-OBJ.md` (its section 7), as `FIX_LOG_2.md` beside this file lists them, each with its old and its new text, and as the section "Changes, 4 December 2026, the second candidate round (OBJ-FIX-2)" at the end lists them. No definition is added, no mathematics is changed, and every "to define" stands as it was. No line is added or removed above that section, so the line numbers of the v0.2 candidate (CHECK-OBJ's "C-L") are this file's too. **Candidate v0.2 (4 December 2026, the fix round OBJ-FIX).**
```

**A-3.** header of the candidate; R L1.

Old:
```text
v0.2 candidate (4 December 2026; made from v0.1 of 2 December 2026)
```
New:
```text
v0.3 candidate (4 December 2026; made from the v0.2 candidate of the same day, which was made from v0.1 of 2 December 2026)
```

**A-4.** header of the candidate; R L3.

Old:
```text
**Candidate v0.2 (4 December 2026, the fix round OBJ-FIX).**
```
New:
```text
**Candidate v0.3 (4 December 2026, the second candidate round OBJ-FIX-2).** A new file beside `OBJECT_GRANULARITY_v0.2_candidate.md`, which is unchanged. It applies the corrections of the independent check of the three candidates, `CHECK-OBJ.md` (its section 7), as `FIX_LOG_2.md` beside this file lists them, each with its old and its new text, and as the section "Changes, 4 December 2026, the second candidate round (OBJ-FIX-2)" at the end lists them. No definition is added, no mathematics is changed, and every "to define" stands as it was. No line is added or removed above that section, so the line numbers of the v0.2 candidate (CHECK-OBJ's "C-L") are this file's too. **Candidate v0.2 (4 December 2026, the fix round OBJ-FIX).**
```

**A-5.** header of the candidate; C L3.

Old:
```text
v0.2 candidate (4 December 2026; made from v0.1 of 2 December 2026)
```
New:
```text
v0.3 candidate (4 December 2026; made from the v0.2 candidate of the same day, which was made from v0.1 of 2 December 2026)
```

**A-6.** header of the candidate; C L5.

Old:
```text
**Candidate v0.2 (4 December 2026, the fix round OBJ-FIX).**
```
New:
```text
**Candidate v0.3 (4 December 2026, the second candidate round OBJ-FIX-2).** A new file beside `OBJECT_COLLAPSE_v0.2_candidate.md`, which is unchanged. It applies the corrections of the independent check of the three candidates, `CHECK-OBJ.md` (its section 7), as `FIX_LOG_2.md` beside this file lists them, each with its old and its new text, and as the section "Changes, 4 December 2026, the second candidate round (OBJ-FIX-2)" at the end lists them. No definition is added, no mathematics is changed, and every "to define" stands as it was. No line is added or removed above that section, so the line numbers of the v0.2 candidate (CHECK-OBJ's "C-L") are this file's too. **Candidate v0.2 (4 December 2026, the fix round OBJ-FIX).**
```

**A-7.** correction 1; G L688.

Old:
```text
Its state differs inside this file (DEFINED TWICE at GEO-X-7; listed in the Together block's "Not defined here") and between files (Granularity: PROSE ONLY); not resolved in the merge round
```
New:
```text
Until the candidate fix round its state differed inside this file (DEFINED TWICE at GEO-X-7; listed in the Together block's "Not defined here") and between files (Granularity: PROSE ONLY, GRN-9), and both entries now point to ADMISSIBLE; not resolved in the merge round
```

**A-8.** correction 2; R L267.

Old:
```text
a real clock factor for every mode (IP3 clock, IMPORT; its speed taken equal to c, RP premise 2, IMPORT); a real rest frequency w_j, ω_j² = c²\|k_j\|² + w_j².
```
New:
```text
for c > 0 and every ω_j > 0, a real clock factor q_j for every mode, q_j² = 1 − V_j²/c² at its read speed V_j = c²‖k_j‖/ω_j (`readInside_iff_real_clocks`; IP3 clock, IMPORT; its speed taken equal to c, RP premise 2, IMPORT); for every real c, a real rest frequency w_j, ω_j² = c²\|k_j\|² + w_j² (`readInside_iff_rest_frequency`) (G2, `PRINCIPLES_DRAFT_v0.6.md` line 144: its conditions, its equations and its Lean names as G2 states them).
```

**A-9.** correction 2; R L267.

Old:
```text
**[Candidate fix round, N1 of `CONSISTENCY_COLLAPSE_v0.3.md`; both texts stay: the three statements above stand here without the conditions with which axiom G2 (`PRINCIPLES_DRAFT_v0.6.md`) and GRN-20 state them and the Lean proves them: "for c > 0 and every ω_j > 0" (the real clock factor, `readInside_iff_real_clocks`) and "for every real c" (the real rest frequency, `readInside_iff_rest_frequency`). For the author: `FIX_LOG.md`, question 3.]**
```
New:
```text
(N1 of `CONSISTENCY_COLLAPSE_v0.3.md`: G2's conditions, missing since CO-8b, restored.)
```

**A-10.** correction 3; R L124.

Old:
```text
State: PROSE ONLY. The tick belongs to the Collapse by RL-622's wording ("as part of Chris's Collapse"). **[Candidate fix round, TH-7 of `CONSISTENCY_GRANULARITY_v0.3.md`; left as written, both texts stay: if P-TICK's tick here and P-TICK2's τ (the Collapse file's COL-20, state MISSING; TM-5 there is the home of the tick) are one quantity, this entry is a second holder of the tick, and its state, PROSE ONLY, differs from COL-20's MISSING; if they are two, the sentence "The tick belongs to the Collapse" does not say which tick it means. For the author: `FIX_LOG.md`, question 1.]**
```
New:
```text
A pointer; not counted here: the tick is held by the Collapse, TM-5 with COL-20 (WHW row 17; RL-617, 8 November 2026: "Yes, it's part of my Collapse"; RL-622, 8 November 2026, his "Adopt it as my premise (Recommended)" to "time comes in ticks … as part of Chris's Collapse beside "a collapse happens only at a tick""); the home's state is the state (COL-20: MISSING). Kept here, because the home does not hold them: RL-622's text and GC-INT's P-TICK, as quoted above. Until CHECK-OBJ this entry was counted PROSE ONLY in Layer 2.
```

**A-11.** correction 3; R L256.

Old:
```text
36 entries: 32 counted
```
New:
```text
36 entries: 31 counted
```

**A-12.** correction 3; R L256.

Old:
```text
4 pointers not counted:
```
New:
```text
5 pointers not counted:
```

**A-13.** correction 3; R L256.

Old:
```text
GRN-9, held by ADMISSIBLE, `AXIOM_STANDING_WAVES_v0.5.md`):
```
New:
```text
GRN-9, held by ADMISSIBLE, `AXIOM_STANDING_WAVES_v0.5.md`; GRN-28, held by the Collapse, TM-5 with COL-20):
```

**A-14.** correction 3; R L256.

Old:
```text
PROSE ONLY 3 (GRN-7, 28, 46)
```
New:
```text
PROSE ONLY 2 (GRN-7, 46)
```

**A-15.** correction 3, the count line's history; R L256.

Old:
```text
(Candidate fix round, 4 December 2026: GRN-8 and GRN-9 made pointers
```
New:
```text
(CHECK-OBJ, 4 December 2026, correction 3: GRN-28 made a pointer. Before it: 32 counted and 4 pointers; PROSE ONLY 3, GRN-28 in.) (Candidate fix round, 4 December 2026: GRN-8 and GRN-9 made pointers
```

**A-16.** correction 4; C L44.

Old:
```text
stability; the grain's size; the domain (none).
```
New:
```text
none since CHECK-OBJ: stability is held here (COL-22; msg_36, msg_112, msg_921; result 10), the grain's size by Granularity (GRN-20; W-0086; msg_996), and the collapse's domain here (COL-3 with X-6; msg_992; its complete definition waits on the cosmology work).
```

**A-17.** correction 4; C L593.

Old:
```text
stability (msg_36, msg_112, msg_693)
```
New:
```text
stability (held here, COL-22: msg_36, msg_112, msg_693)
```

**A-18.** correction 4; C L593.

Old:
```text
the grain's size (W-0086)
```
New:
```text
the grain's size (held by Granularity, GRN-20: W-0086, msg_996)
```

**A-19.** correction 4; C L593.

Old:
```text
the domain (none)
```
New:
```text
the collapse's domain (held here, COL-3 with X-6: msg_992)
```

**A-20.** correction 4; G L369.

Old:
```text
(a) The author: does not decay; "the chance that it will collapse to another admissable (stable) state" (msg_36), so stable ⟺ that chance is 0; central result 10: "A particle is stable exactly when no separated option carries its conserved totals" ("the stability theorem is to write").
```
New:
```text
(a) The author's sense, a chance of the collapse (msg_36): held by the Collapse, COL-22 (stability MISSING there). Kept here, because COL-22 does not hold them: the author: does not decay; "the chance that it will collapse to another admissable (stable) state" (msg_36), so stable ⟺ that chance is 0; central result 10: "A particle is stable exactly when no separated option carries its conserved totals" ("the stability theorem is to write").
```

**A-21.** correction 4; G L369.

Old:
```text
· **DEFINED TWICE.** (b) answers
```
New:
```text
· (a) held by the Collapse, COL-22; (b) **DEFINED**. (b) answers
```

**A-22.** correction 4; G L687.

Old:
```text
GEO-X-8. No result uses both.
```
New:
```text
GEO-X-8; the author's sense ("does not decay") is held by the Collapse, COL-22, since CHECK-OBJ (stability MISSING there). No result uses both.
```

**A-23.** correction 4, a stale reference; G L763.

Old:
```text
stable as a zero chance of collapse to another admissible state (needs the odds)
```
New:
```text
stable as a zero chance of collapse to another admissible state (needs the odds; the author's sense is held by the Collapse, COL-22, since CHECK-OBJ)
```

**A-24.** correction 5; C L477.

Old:
```text
| X-10 | The conserved totals (list) | FIXED |
```
New:
```text
| X-10 | The conserved totals (list) | held by A3, `A3_AND_P0_v0.6.md`, A3's row (a pointer; not counted here; msg_963) |
```

**A-25.** correction 5; C L335.

Old:
```text
| TM-9 | The forces at one moment add to zero (zero) | FIXED |
```
New:
```text
| TM-9 | The forces at one moment add to zero (zero) | held by A3, item 4 (`PRINCIPLES_DRAFT_v0.5.md`; v0.6 states it for N bodies at every moment) (a pointer; not counted here) |
```

**A-26.** correction 5; C L342.

Old:
```text
**Counts: 11 items; FIXED 6; NOT FIXED 5; FREE BY RESULT 0.** One row is a pointer, not counted here: TM-6 (GRN-25).
```
New:
```text
**Counts: 10 items; FIXED 5; NOT FIXED 5; FREE BY RESULT 0.** Two rows are pointers, not counted here: TM-6 (GRN-25) and TM-9 (A3, item 4; CHECK-OBJ, correction 5).
```

**A-27.** correction 5, a line it made false; C L342.

Old:
```text
(CO-8b): FIXED TM-1, TM-2, TM-7, TM-8, TM-9, TM-10;
```
New:
```text
(CO-8b; again after CHECK-OBJ): FIXED TM-1, TM-2, TM-7, TM-8, TM-10;
```

**A-28.** correction 5, a line it made false; C L342.

Old:
```text
Until CO-8b: 12 items; FIXED 7; NOT FIXED 5.
```
New:
```text
Before CHECK-OBJ: 11 items; FIXED 6; NOT FIXED 5 (TM-9 counted FIXED). Until CO-8b: 12 items; FIXED 7; NOT FIXED 5.
```

**A-29.** correction 5; C L496.

Old:
```text
**Counts: 21 items; FIXED 8; NOT FIXED 12; FREE BY RESULT 1.** Four rows are pointers, not counted here: X-8 (TRIP-DOMAIN), X-17 (K-M3.5),
```
New:
```text
**Counts: 20 items; FIXED 7; NOT FIXED 12; FREE BY RESULT 1.** Five rows are pointers, not counted here: X-8 (TRIP-DOMAIN), X-10 (A3; CHECK-OBJ, correction 5), X-17 (K-M3.5),
```

**A-30.** correction 5, a line it made false; C L496.

Old:
```text
(CO-8b): FIXED X-1, X-2, X-3, X-5, X-7, X-9, X-10, X-13;
```
New:
```text
(CO-8b; again after CHECK-OBJ): FIXED X-1, X-2, X-3, X-5, X-7, X-9, X-13;
```

**A-31.** correction 5, a line it made false; C L496.

Old:
```text
FREE BY RESULT X-4. Until CO-8b:
```
New:
```text
FREE BY RESULT X-4. Before CHECK-OBJ: 21 items; FIXED 8; NOT FIXED 12; FREE BY RESULT 1 (X-10 counted FIXED). Until CO-8b:
```

**A-32.** correction 5; C L498.

Old:
```text
**All appendices together: 77 items; FIXED 37; NOT FIXED 38; FREE BY RESULT 2.** Thirteen rows are pointers, not counted (M-3, M-4, M-5, M-8, M-11; TM-6; Q-6; C-6; F-6; X-8, X-17, X-18, X-19); until CO-8b seven of them read FIXED and six NOT FIXED.
```
New:
```text
**All appendices together: 75 items; FIXED 35; NOT FIXED 38; FREE BY RESULT 2.** Fifteen rows are pointers, not counted (M-3, M-4, M-5, M-8, M-11; TM-6, TM-9; Q-6; C-6; F-6; X-8, X-10, X-17, X-18, X-19); of the thirteen before CHECK-OBJ, until CO-8b seven read FIXED and six NOT FIXED; TM-9 and X-10 read FIXED until CHECK-OBJ (correction 5).
```

**A-33.** correction 5; C L498.

Old:
```text
items 7 + 11 + 5 + 8 + 5 + 5 + 6 + 4 + 5 + 21 = 77; FIXED 3 + 6 + 3 + 5 + 3 + 2 + 2 + 2 + 3 + 8 = 37;
```
New:
```text
items 7 + 10 + 5 + 8 + 5 + 5 + 6 + 4 + 5 + 20 = 75; FIXED 3 + 5 + 3 + 5 + 3 + 2 + 2 + 2 + 3 + 7 = 35;
```

**A-34.** correction 5, a line it made false; C L498.

Old:
```text
= 2. Until CO-8b: 90 items
```
New:
```text
= 2. Before CHECK-OBJ: 77 items; FIXED 37; NOT FIXED 38; FREE BY RESULT 2. Until CO-8b: 90 items
```

**A-35.** correction 5, a line it made false; C L139.

Old:
```text
forces at one moment sum to zero, FIXED (TM-9)
```
New:
```text
forces at one moment sum to zero, held by A3, item 4, a pointer, not counted here (TM-9)
```

**A-36.** correction 6; G L624.

Old:
```text
| DEFINED (one unit; AXIOM; AN-1), counted FIXED |
```
New:
```text
| held by AN-1, `ANCHORS_v0.2.md`, with the standing-wave axiom (one unit, msg_1090) (a pointer; not counted here) |
```

**A-37.** correction 6; G L634.

Old:
```text
**Counts: 12 items · 4 FIXED · 8 NOT FIXED · 0 FREE BY RESULT** (since the correction round of 2 December:
```
New:
```text
**Counts: 11 items · 3 FIXED · 8 NOT FIXED · 0 FREE BY RESULT** (since CHECK-OBJ, 4 December, correction 6: row X-h, held by AN-1 with the standing-wave axiom, is a pointer and is not counted; before it, 12 items · 4 FIXED · 8 NOT FIXED. Since the correction round of 2 December:
```

**A-38.** correction 6; G L636.

Old:
```text
**All appendices together: 91 items · 35 FIXED · 51 NOT FIXED · 5 FREE BY RESULT** (since the fix round after the second check, 2 December:
```
New:
```text
**All appendices together: 90 items · 34 FIXED · 51 NOT FIXED · 5 FREE BY RESULT** (since CHECK-OBJ, 4 December, correction 6: row X-h, held by AN-1, is a seventh pointer row and is not counted; before it, 91 items · 35 FIXED · 51 NOT FIXED · 5 FREE BY RESULT. Since the fix round after the second check, 2 December:
```

**A-39.** correction 6, a line it made false; G L636.

Old:
```text
Of the 35 fixed, 8 are fixed only
```
New:
```text
Of the 34 fixed, 8 are fixed only
```

**A-40.** correction 6, a line it made false; G L636.

Old:
```text
(P1 to P4; the colour selections; F.WAVE); and X-h is fixed by the standing-wave axiom (one unit).
```
New:
```text
(P1 to P4; the colour selections; F.WAVE). X-h, the one unit by the standing-wave axiom, was counted FIXED here until CHECK-OBJ and is held by AN-1 since.
```

**A-41.** correction 6, a line it made false; G L636.

Old:
```text
and S-c, X-i and Q-e point there
```
New:
```text
and S-c, X-i, Q-e and X-h point there
```

**A-42.** correction 6, a line it made false; G L423.

Old:
```text
one unit s for every space, DEFINED by the axiom (one unit; AXIOM; AN-1), counted FIXED (X-h)
```
New:
```text
one unit s for every space, held by AN-1 with the standing-wave axiom since CHECK-OBJ (X-h, a pointer)
```

**A-43.** correction 6; R L442.

Old:
```text
| FIXED: one unit, s = s* = ħ, by the axiom (AXIOM; AN-1; GRN-5) |
```
New:
```text
| a pointer; not counted here; held by AN-1, `ANCHORS_v0.2.md`, with the standing-wave axiom (one unit, msg_1090) |
```

**A-44.** correction 6; R L459.

Old:
```text
Counts: items 11, fixed 5, not fixed 5, free by result 1; not counted, 4 pointers: K-X.8 and K-X.9 (CO-8b, D-2, D-3), K-X.11 (CO-8b, D-10) and K-X.1 (TRIP-DOMAIN; the candidate fix round, TH-1).
```
New:
```text
Counts: items 10, fixed 4, not fixed 5, free by result 1; not counted, 5 pointers: K-X.8 and K-X.9 (CO-8b, D-2, D-3), K-X.11 (CO-8b, D-10), K-X.1 (TRIP-DOMAIN; the candidate fix round, TH-1) and K-X.2 (AN-1; CHECK-OBJ, correction 6). Before CHECK-OBJ: items 11, fixed 5, not fixed 5, free by result 1.
```

**A-45.** correction 6, its reach; R L309.

Old:
```text
| FIXED: s_q = s = ħ (one unit, by the axiom; AXIOM; AN-1; GRN-5) |
```
New:
```text
| a pointer; not counted here; held by AN-1, `ANCHORS_v0.2.md`, with the standing-wave axiom (one unit, msg_1090) |
```

**A-46.** correction 6, its reach; R L355.

Old:
```text
| FIXED: s = ħ (one unit, by the axiom, K-X.2) |
```
New:
```text
| a pointer; not counted here; held by AN-1, `ANCHORS_v0.2.md`, with the standing-wave axiom (one unit, msg_1090) |
```

**A-47.** correction 6, its reach; R L372.

Old:
```text
| FIXED: s = ħ (one unit, by the axiom, K-X.2) |
```
New:
```text
| a pointer; not counted here; held by AN-1, `ANCHORS_v0.2.md`, with the standing-wave axiom (one unit, msg_1090) |
```

**A-48.** correction 6, its reach; R L391.

Old:
```text
| FIXED: s = ħ (one unit, by the axiom, K-X.2) |
```
New:
```text
| a pointer; not counted here; held by AN-1, `ANCHORS_v0.2.md`, with the standing-wave axiom (one unit, msg_1090) |
```

**A-49.** correction 6, its reach; R L408.

Old:
```text
| FIXED: s = ħ (one unit, by the axiom, K-X.2) |
```
New:
```text
| a pointer; not counted here; held by AN-1, `ANCHORS_v0.2.md`, with the standing-wave axiom (one unit, msg_1090) |
```

**A-50.** correction 6, its reach; R L426.

Old:
```text
| FIXED: s = ħ (one unit, by the axiom, K-X.2) |
```
New:
```text
| a pointer; not counted here; held by AN-1, `ANCHORS_v0.2.md`, with the standing-wave axiom (one unit, msg_1090) |
```

**A-51.** correction 6, its reach; R L361.

Old:
```text
Counts: items 8, fixed 5, not fixed 3, free by result 0 (K-C.4 FIXED by the merge round
```
New:
```text
Counts: items 7, fixed 4, not fixed 3, free by result 0; not counted, 1 pointer: K-C.4 (AN-1) (CHECK-OBJ, correction 6). Before CHECK-OBJ: items 8, fixed 5, not fixed 3, free by result 0 (K-C.4 FIXED by the merge round
```

**A-52.** correction 6, its reach; R L380.

Old:
```text
Counts: items 8, fixed 5, not fixed 3, free by result 0 (K-F.4 FIXED by the merge round
```
New:
```text
Counts: items 7, fixed 4, not fixed 3, free by result 0; not counted, 1 pointer: K-F.4 (AN-1) (CHECK-OBJ, correction 6). Before CHECK-OBJ: items 8, fixed 5, not fixed 3, free by result 0 (K-F.4 FIXED by the merge round
```

**A-53.** correction 6, its reach; R L398.

Old:
```text
Counts: items 7, fixed 4, not fixed 3, free by result 0 (K-I.4 FIXED by the merge round
```
New:
```text
Counts: items 6, fixed 3, not fixed 3, free by result 0; not counted, 1 pointer: K-I.4 (AN-1) (CHECK-OBJ, correction 6). Before CHECK-OBJ: items 7, fixed 4, not fixed 3, free by result 0 (K-I.4 FIXED by the merge round
```

**A-54.** correction 6, its reach; R L416.

Old:
```text
Counts: items 7, fixed 3, not fixed 4, free by result 0 (K-G.3 FIXED by the merge round
```
New:
```text
Counts: items 6, fixed 2, not fixed 4, free by result 0; not counted, 1 pointer: K-G.3 (AN-1) (CHECK-OBJ, correction 6). Before CHECK-OBJ: items 7, fixed 3, not fixed 4, free by result 0 (K-G.3 FIXED by the merge round
```

**A-55.** correction 6, its reach; R L433.

Old:
```text
Counts: items 6, fixed 3, not fixed 3, free by result 0 (K-E.3 FIXED by the merge round
```
New:
```text
Counts: items 5, fixed 2, not fixed 3, free by result 0; not counted, 1 pointer: K-E.3 (AN-1) (CHECK-OBJ, correction 6). Before CHECK-OBJ: items 6, fixed 3, not fixed 3, free by result 0 (K-E.3 FIXED by the merge round
```

**A-56.** correction 6, a line it made false; R L148.

Old:
```text
s_q = s = ħ (FIXED, one unit by the axiom, K-Q.6)
```
New:
```text
s_q, one unit by the axiom (a pointer to AN-1, K-Q.6)
```

**A-57.** correction 6, a line it made false; R L180.

Old:
```text
the unit, s = ħ by the axiom (FIXED, K-C.4)
```
New:
```text
the unit, one unit by the axiom (a pointer to AN-1, K-C.4)
```

**A-58.** correction 6, a line it made false; R L188.

Old:
```text
the unit, s = ħ by the axiom (FIXED, K-F.4)
```
New:
```text
the unit, one unit by the axiom (a pointer to AN-1, K-F.4)
```

**A-59.** correction 6, a line it made false; R L196.

Old:
```text
the unit, s = ħ by the axiom (FIXED, K-I.4)
```
New:
```text
the unit, one unit by the axiom (a pointer to AN-1, K-I.4)
```

**A-60.** correction 6, a line it made false; R L204.

Old:
```text
the unit, s = ħ by the axiom (FIXED, K-G.3)
```
New:
```text
the unit, one unit by the axiom (a pointer to AN-1, K-G.3)
```

**A-61.** correction 6, a line it made false; R L212.

Old:
```text
the unit, s = ħ by the axiom (FIXED, K-E.3)
```
New:
```text
the unit, one unit by the axiom (a pointer to AN-1, K-E.3)
```

**A-62.** correction 6, its reach; G L178.

Old:
```text
are one unit, s_Q = s_* = s = ħ (one unit, by the axiom: GEO-X-6, X-h)
```
New:
```text
are one unit, by the axiom (AN-1)
```

**A-63.** correction 6, its reach; G L187.

Old:
```text
s_Q = ħ, the one unit (by the axiom: X-h)
```
New:
```text
s_Q: one unit, by the axiom (AN-1)
```

**A-64.** correction 6, its reach; C L486.

Old:
```text
| s_Q = s_* = s = ħ, one unit, by the standing-wave axiom (
```
New:
```text
| one unit, by the axiom (AN-1): the standing-wave axiom (
```

**A-65.** correction 6, its reach; R L21.

Old:
```text
one unit for every space, by the axiom: s_q = s* = s = ħ (GRN-5).
```
New:
```text
one unit for every space, by the axiom (AN-1; GRN-5).
```

**A-66.** correction 6, its reach; R L226.

Old:
```text
s_Q = s_* = s = ħ (one unit, by the axiom); the equations of this file
```
New:
```text
One unit, by the axiom (AN-1); the equations of this file
```

**A-67.** correction 7; R L312.

Old:
```text
| K-Q.9 | the cross terms between modes (zero) | FIXED: zero |
```
New:
```text
| K-Q.9 | the cross terms between modes (zero) | a pointer; not counted here; held by Q-i, `OBJECT_GEOMETRY_v0.1.md` (`sine_orthogonality`) |
```

**A-68.** correction 7; R L338.

Old:
```text
| K-S.12 | the vanishing mixed integrals (zeros) | FIXED: zero |
```
New:
```text
| K-S.12 | the vanishing mixed integrals (zeros) | FIXED: zero (the higher mode's, "Orthogonality by degree", counted here); the zero of φ₊, φ₋ is held by S-h, `OBJECT_GEOMETRY_v0.1.md` (φ₊ = √2z̄₁, φ₋ = √2z̄₂, II-gran line 56; S-h's √2z̄₁, √2z̄₂, IIG line 146), a pointer for that part, not counted here |
```

**A-69.** correction 7; R L319.

Old:
```text
Counts: items 11, fixed 9, not fixed 2, free by result 0; not counted, 1 pointer: K-Q.5 (TRIP-DOMAIN) (CO-8b, H-3).
```
New:
```text
Counts: items 9, fixed 7, not fixed 2, free by result 0; not counted, 3 pointers: K-Q.5 (TRIP-DOMAIN) (CO-8b, H-3), K-Q.6 (AN-1) and K-Q.9 (Q-i, the Geometry file) (CHECK-OBJ, corrections 6 and 7). Before CHECK-OBJ: items 11, fixed 9, not fixed 2, free by result 0.
```

**A-70.** correction 7, a line it made false; R L148.

Old:
```text
the modal cross terms, zero (FIXED, K-Q.9)
```
New:
```text
the modal cross terms, zero (a pointer to the Geometry's Q-i, K-Q.9)
```

**A-71.** correction 7, a line it made false; R L172.

Old:
```text
the vanishing mixed integrals (FIXED, K-S.12)
```
New:
```text
the vanishing mixed integrals (FIXED for the higher mode; the zero of φ₊, φ₋ held by the Geometry's S-h, K-S.12)
```

**A-72.** corrections 6 and 7, the total; R L461.

Old:
```text
**All appendices together:** items 84, fixed 46, not fixed 36, free by result 2; not counted, 11 pointers: K-M3.1, K-M3.2, K-1.1, K-Q.5, K-S.6, K-X.8, K-X.9, K-X.11 (CO-8b), K-M3.3, K-1.7, K-X.1 (the candidate fix round, TH-1 to TH-3). How counted: the sum of the ten Counts lines above (fixed 0 + 2 + 9 + 10 + 5 + 5 + 4 + 3 + 3 + 5 = 46; not fixed 7 + 3 + 2 + 3 + 3 + 3 + 3 + 4 + 3 + 5 = 36; free 1 + 1 = 2), each row read from its State column (recounted by script in the candidate fix round). Of the 11 pointers, 5 were counted FIXED before (K-M3.1, K-M3.2, K-1.1, K-S.6, K-X.11) and 6 NOT FIXED (K-Q.5, K-X.8, K-X.9, K-M3.3, K-1.7, K-X.1).
```
New:
```text
**All appendices together:** items 76, fixed 38, not fixed 36, free by result 2; not counted, 19 pointers: K-M3.1, K-M3.2, K-1.1, K-Q.5, K-S.6, K-X.8, K-X.9, K-X.11 (CO-8b), K-M3.3, K-1.7, K-X.1 (the candidate fix round, TH-1 to TH-3), K-X.2, K-Q.6, K-C.4, K-F.4, K-I.4, K-G.3, K-E.3 (CHECK-OBJ, correction 6: the one unit, held by AN-1), K-Q.9 (CHECK-OBJ, correction 7: held by Q-i, the Geometry file). How counted: the sum of the ten Counts lines above (fixed 0 + 2 + 7 + 10 + 4 + 4 + 3 + 2 + 2 + 4 = 38; not fixed 7 + 3 + 2 + 3 + 3 + 3 + 3 + 4 + 3 + 5 = 36; free 1 + 1 = 2), each row read from its State column (recounted by script in the second candidate round, `FIX_LOG_2.md`). Of the 19 pointers, 13 were counted FIXED before (K-M3.1, K-M3.2, K-1.1, K-S.6, K-X.11; K-X.2, K-Q.6, K-C.4, K-F.4, K-I.4, K-G.3, K-E.3, K-Q.9) and 6 NOT FIXED (K-Q.5, K-X.8, K-X.9, K-M3.3, K-1.7, K-X.1). Before CHECK-OBJ: items 84, fixed 46, not fixed 36, free by result 2; 11 pointers.
```

**A-73.** correction 8; R L100.

Old:
```text
of all the next configurations Granularity allows, the collapse takes one at the least d = ‖x‖ + c|t|. On NEAREST each step has exactly the least passing length, d(step k) = sInf (d '' Pass (P_k) η) (`least_step`). The author's label (msg_1102), adopted (msg_1107): "An AXIOM that cannot be proven true or false. It is something that just is".
```
New:
```text
its statement, its label (the author's, msg_1102, adopted msg_1107) and `least_step` stand there.
```

**A-74.** correction 8; R L448.

Old:
```text
DEFINED as NEAREST (registry 2.2, v0.7: "**Its mathematics, NEAREST**"; the note to A5, `PRINCIPLES_DRAFT_v0.6.md`; K-X.9), label AXIOM in the author's words, "An AXIOM that cannot be proven true or false. It is something that just is" (msg_1102, adopted msg_1107).
```
New:
```text
NEAREST (registry 2.2, v0.7: "**Its mathematics, NEAREST**"; the note to A5, `PRINCIPLES_DRAFT_v0.6.md`; K-X.9): its statement, its label (the author's, msg_1102, adopted msg_1107) and `least_step` stand there.
```

**A-75.** correction 8; R L449.

Old:
```text
DEFINED as NEAREST: of all the next configurations Granularity allows, the collapse takes one at the least d = ‖x‖ + c\|t\| (Lean `MinimumScale.MS.LeastStep.Nearest`, `least_step`; GRN-20, new results, item 5; STOP 1, msg_1107); label AXIOM in the author's words, "An AXIOM that cannot be proven true or false. It is something that just is" (msg_1102, adopted msg_1107).
```
New:
```text
NEAREST, the note to A5 (Lean `MinimumScale.MS.LeastStep.Nearest`; GRN-20, new results, item 5; STOP 1, msg_1107): its statement, its label (the author's, msg_1102, adopted msg_1107) and `least_step` stand there.
```

**A-76.** correction 8; R L519.

Old:
```text
NEAREST, of all the next configurations Granularity allows the collapse takes one at the least distance d = ‖x‖ + c\|t\| (d(s_k) ≤ d(s) for every s ∈ S_η(P_k)).
```
New:
```text
NEAREST, held by the registry, entry 2.2, and the note to A5: its statement, its label (the author's, msg_1102, adopted msg_1107) and `least_step` stand there.
```

**A-77.** correction 8; R L519.

Old:
```text
first clause: DEFINED as NEAREST, label AXIOM in the author's words, "An AXIOM that cannot be proven true or false. It is something that just is" (msg_1102, adopted msg_1107).
```
New:
```text
first clause: NEAREST, held by the registry, entry 2.2, and the note to A5: its statement, its label (the author's, msg_1102, adopted msg_1107) and `least_step` stand there.
```

**A-78.** correction 8; R L520.

Old:
```text
| DEFINED as NEAREST, label AXIOM in the author's words, "An AXIOM that cannot be proven true or false. It is something that just is" (msg_1102, adopted msg_1107) |
```
New:
```text
| NEAREST, held by the note to A5: its statement, its label (the author's, msg_1102, adopted msg_1107) and `least_step` stand there |
```

**A-79.** correction 10; G L714.

Old:
```text
the note to A3 and central result 11
```
New:
```text
the note to A3, item 4, its MOMENTUM-1 sentence, and central result 11
```

**A-80.** correction 10; R L793.

Old:
```text
the note to A3 and central result 11
```
New:
```text
the note to A3, item 4, its MOMENTUM-1 sentence, and central result 11
```

**A-81.** correction 10; C L42.

Old:
```text
the note to A3 and central result 11
```
New:
```text
the note to A3, item 4, its MOMENTUM-1 sentence, and central result 11
```

**A-82.** correction 10; C L608.

Old:
```text
the note to A3 and central result 11
```
New:
```text
the note to A3, item 4, its MOMENTUM-1 sentence, and central result 11
```

**A-83.** CHECK-OBJ section 6: question 2 is a task; R L292.

Old:
```text
For the author: `FIX_LOG.md`, question 2.]**
```
New:
```text
Not a question for the author since CHECK-OBJ (its section 6): a derivation task, `FIX_LOG_2.md`, task T-2.]**
```

**A-84.** CHECK-OBJ section 6: question 2 is a task; C L331.

Old:
```text
For the author: `FIX_LOG.md`, question 2.]**
```
New:
```text
Not a question for the author since CHECK-OBJ (its section 6): a derivation task, `FIX_LOG_2.md`, task T-2.]**
```

---

## Appendix B. Every item ID and where it stands (the one-holder pass, by program, over the three v0.3 candidates)

Layer 3: each block's rows by state; a pointer row is followed by its home. Layer 2: each entry by its state as the file gives it (the Geometry file counts no Layer 2 states; its entries are listed by the state word each carries). Line numbers in parentheses.

### The Geometry (`OBJECT_GEOMETRY_v0.3_candidate.md`)

- **Constants of M3.** FIXED 2: M3-a (435), M3-f (440) · NOT FIXED 6: M3-b (436), M3-c (437), M3-d (438), M3-e (439), M3-g (441), M3-h (442).
- **Constants of time (1).** FIXED 6: 1-a (454), 1-c (456), 1-g (460), 1-h (461), 1-i (462), 1-j (463) · NOT FIXED 4: 1-b (455), 1-e (458), 1-f (459), 1-k (464) · pointers 2: 1-d (457) → AN-2; 1-l (465) → the Collapse, COL-10 with TM-3.
- **Constants of electric charge.** FIXED 6: Q-d (480), Q-f (482), Q-h (484), Q-i (485), Q-k (487), Q-l (488) · NOT FIXED 4: Q-a (477), Q-b (478), Q-c (479), Q-g (483) · FREE BY RESULT 1: Q-j (486) · pointers 1: Q-e (481) → AN-1.
- **Constants of spin.** FIXED 4: S-f (505), S-g (506), S-h (507), S-i (508) · NOT FIXED 4: S-a (500), S-b (501), S-d (503), S-e (504) · pointers 1: S-c (502) → AN-1.
- **Constants of colour.** FIXED 3: C-d (523), C-g (526), C-i (528) · NOT FIXED 5: C-a (520), C-b (521), C-c (522), C-e (524), C-f (525) · FREE BY RESULT 1: C-h (527).
- **Constants of flavour.** FIXED 3: F-e (544), F-f (545), F-h (547) · NOT FIXED 5: F-a (540), F-b (541), F-c (542), F-d (543), F-g (546).
- **Constants of inertia.** FIXED 3: I-e (563), I-f (564), I-h (566) · NOT FIXED 4: I-a (559), I-b (560), I-c (561), I-d (562) · FREE BY RESULT 1: I-g (565).
- **Constants of gravitational coupling.** FIXED 2: G-f (583), G-g (584) · NOT FIXED 5: G-a (578), G-b (579), G-c (580), G-d (581), G-e (582) · FREE BY RESULT 1: G-h (585).
- **Constants of charge coupling.** FIXED 2: E-g (603), E-h (604) · NOT FIXED 6: E-a (597), E-b (598), E-c (599), E-d (600), E-e (601), E-f (602) · FREE BY RESULT 1: E-i (605).
- **Constants of no single space.** FIXED 3: X-a (617), X-b (618), X-f (622) · NOT FIXED 8: X-c (619), X-d (620), X-e (621), X-g (623), X-j (626), X-k (627), X-l (628), X-m (629) · pointers 3: X-h (624) → AN-1; X-i (625) → AN-1; X-n (630) → TRIP-DOMAIN.
- **Layer 2 (68 entries).** DEFINED 55: GEO-M3-1 (102), GEO-M3-2 (104), GEO-M3-3 (106), GEO-T-1 (129), GEO-T-3 (133), GEO-T-4 (135), GEO-T-5 (137), GEO-T-6 (139), GEO-Q-1 (164), GEO-Q-2 (166), GEO-Q-3 (168), GEO-Q-4 (170), GEO-Q-6 (174), GEO-Q-7 (176), GEO-Q-8 (178), GEO-S-1 (202), GEO-S-2 (204), GEO-S-3 (206), GEO-S-4 (208), GEO-S-5 (210), GEO-S-6 (212), GEO-C-1 (231), GEO-C-2 (233), GEO-C-3 (235), GEO-C-4 (237), GEO-F-1 (258), GEO-F-2 (260), GEO-F-3 (262), GEO-F-4 (264), GEO-F-5 (266), GEO-I-1 (286), GEO-I-2 (288), GEO-I-3 (290), GEO-I-4 (292), GEO-G-1 (312), GEO-G-2 (314), GEO-G-3 (316), GEO-G-4 (318), GEO-E-1 (337), GEO-E-2 (339), GEO-E-3 (341), GEO-E-4 (343), GEO-X-1 (355), GEO-X-2 (357), GEO-X-3 (359), GEO-X-4 (361), GEO-X-8 (369), GEO-X-9 (371), GEO-X-10 (373), GEO-X-11 (375), GEO-X-13 (379), GEO-X-16 (385), GEO-X-18 (389), GEO-X-19 (391), GEO-X-20 (397) · MISSING 6: GEO-M3-4 (108), GEO-M3-5 (110), GEO-Q-5 (172), GEO-C-5 (239), GEO-F-6 (268), GEO-X-17 (387) · DEFINED TWICE 3: GEO-T-2 (131), GEO-X-12 (377), GEO-X-14 (381) · PROSE ONLY 2: GEO-X-5 (363), GEO-X-15 (383) · AXIOM 1: GEO-X-6 (365) · no single state word (GEO-X-7: for the word "admissible" a pointer to ADMISSIBLE; the file keeps its own sense, the admissible standing waves) 1: GEO-X-7 (367).

### Granularity (`OBJECT_GRANULARITY_v0.3_candidate.md`)

- **Constants of M3.** NOT FIXED 7: K-M3.4 (267), K-M3.5 (268), K-M3.6 (269), K-M3.7 (270), K-M3.8 (271), K-M3.9 (272), K-M3.10 (273) · FREE BY RESULT 1: K-M3.11 (274) · pointers 3: K-M3.1 (264) → AN-2; K-M3.2 (265) → AN-1; K-M3.3 (266) → X-20.
- **Constants of time (1).** FIXED 2: K-1.2 (287), K-1.6 (291) · NOT FIXED 3: K-1.3 (288), K-1.4 (289), K-1.5 (290) · pointers 2: K-1.1 (286) → AN-1; K-1.7 (292) → TM-5.
- **Constants of electric charge.** FIXED 7: K-Q.1 (304), K-Q.2 (305), K-Q.3 (306), K-Q.4 (307), K-Q.10 (313), K-Q.11 (314), K-Q.12 (315) · NOT FIXED 2: K-Q.7 (310), K-Q.8 (311) · pointers 3: K-Q.5 (308) → TRIP-DOMAIN; K-Q.6 (309) → AN-1; K-Q.9 (312) → Q-i.
- **Constants of spin.** FIXED 10: K-S.1 (327), K-S.2 (328), K-S.3 (329), K-S.4 (330), K-S.5 (331), K-S.7 (333), K-S.11 (337), K-S.12 (338), K-S.13 (339), K-S.14 (340) · NOT FIXED 3: K-S.8 (334), K-S.9 (335), K-S.10 (336) · pointers 1: K-S.6 (332) → AN-1.
- **Constants of colour.** FIXED 4: K-C.2 (353), K-C.5 (356), K-C.6 (357), K-C.8 (359) · NOT FIXED 3: K-C.1 (352), K-C.3 (354), K-C.7 (358) · pointers 1: K-C.4 (355) → AN-1.
- **Constants of flavour.** FIXED 4: K-F.2 (370), K-F.5 (373), K-F.6 (374), K-F.8 (376) · NOT FIXED 3: K-F.1 (369), K-F.3 (371), K-F.7 (375) · pointers 1: K-F.4 (372) → AN-1.
- **Constants of inertia.** FIXED 3: K-I.2 (389), K-I.5 (392), K-I.7 (394) · NOT FIXED 3: K-I.1 (388), K-I.3 (390), K-I.6 (393) · pointers 1: K-I.4 (391) → AN-1.
- **Constants of gravitational coupling.** FIXED 2: K-G.4 (409), K-G.7 (412) · NOT FIXED 4: K-G.1 (406), K-G.2 (407), K-G.5 (410), K-G.6 (411) · pointers 1: K-G.3 (408) → AN-1.
- **Constants of charge coupling.** FIXED 2: K-E.4 (427), K-E.6 (429) · NOT FIXED 3: K-E.1 (424), K-E.2 (425), K-E.5 (428) · pointers 1: K-E.3 (426) → AN-1.
- **Constants of no single space.** FIXED 4: K-X.3 (443), K-X.4 (444), K-X.5 (445), K-X.6 (446) · NOT FIXED 5: K-X.7 (447), K-X.10 (450), K-X.13 (453), K-X.14 (454), K-X.15 (455) · FREE BY RESULT 1: K-X.12 (452) · pointers 5: K-X.1 (441) → TRIP-DOMAIN; K-X.2 (442) → AN-1; K-X.8 (448) → the registry, entry 2.2; K-X.9 (449) → NEAREST, the note to A5 in `PRINCIPLES_DRAFT_v0.6.md`; K-X.11 (451) → AN-1.
- **Layer 2 (36 entries).** DEFINED 20: GRN-20 (87), GRN-21 (104), GRN-22 (106), GRN-25 (118), GRN-26 (120), GRN-27 (122), GRN-30 (134), GRN-31 (136), GRN-32 (138), GRN-33 (140), GRN-40 (154), GRN-41 (156), GRN-42 (158), GRN-43 (160), GRN-44 (162), GRN-45 (164), GRN-1 (218), GRN-3 (222), GRN-5 (226), GRN-10 (236) · pointers 5: GRN-28 (124) → TM-5 with COL-20; GRN-4 (224) → TRIP-DOMAIN; GRN-8 (232) → the registry, entry 2.2, and NEAREST, the note to A5; GRN-9 (234) → ADMISSIBLE; GRN-11 (238) → COL.placements · MISSING 1: GRN-34 (142) · PROSE ONLY 2: GRN-46 (166), GRN-7 (230) · WAVE-DOMAIN DEFINED, admission MISSING 5: GRN-50 (178), GRN-55 (186), GRN-60 (194), GRN-65 (202), GRN-70 (210) · DEFINED TWICE 2: GRN-2 (220), GRN-OPT (240) · HIDDEN CHOICE 1: GRN-6 (228).

### The Collapse (`OBJECT_COLLAPSE_v0.3_candidate.md`)

- **Constants of M3.** FIXED 3: M-1 (304), M-2 (305), M-9 (312) · NOT FIXED 4: M-6 (309), M-7 (310), M-10 (313), M-12 (315) · pointers 5: M-3 (306) → GEO-X-19, row M3-f; M-4 (307) → GEO-X-19, row M3-g; M-5 (308) → GRN-OPT; M-8 (311) → K-M3.4; M-11 (314) → AN-2.
- **Constants of time (1).** FIXED 5: TM-1 (327), TM-2 (328), TM-7 (333), TM-8 (334), TM-10 (336) · NOT FIXED 5: TM-3 (329), TM-4 (330), TM-5 (331), TM-11 (337), TM-12 (338) · pointers 2: TM-6 (332) → GRN-25; TM-9 (335) → A3, item 4.
- **Constants of electric charge.** FIXED 3: Q-1 (350), Q-2 (351), Q-4 (353) · NOT FIXED 2: Q-3 (352), Q-5 (354) · pointers 1: Q-6 (355) → Q-l and GEO-X-20.
- **Constants of spin.** FIXED 5: S-1 (367), S-2 (368), S-3 (369), S-5 (371), S-6 (372) · NOT FIXED 3: S-4 (370), S-7 (373), S-8 (374).
- **Constants of colour.** FIXED 3: C-2 (387), C-3 (388), C-5 (390) · NOT FIXED 2: C-1 (386), C-4 (389) · pointers 1: C-6 (391) → C-i and GEO-X-20.
- **Constants of flavour.** FIXED 2: F-2 (404), F-3 (405) · NOT FIXED 3: F-1 (403), F-4 (406), F-5 (407) · pointers 1: F-6 (408) → F-h and GEO-X-20.
- **Constants of inertia.** FIXED 2: I-2 (421), I-4 (423) · NOT FIXED 3: I-1 (420), I-5 (424), I-6 (425) · FREE BY RESULT 1: I-3 (422).
- **Constants of gravitational coupling.** FIXED 2: G-2 (438), G-3 (439) · NOT FIXED 2: G-1 (437), G-4 (440).
- **Constants of charge coupling.** FIXED 3: E-2 (453), E-3 (454), E-4 (455) · NOT FIXED 2: E-1 (452), E-5 (456).
- **Constants of no single space.** FIXED 7: X-1 (468), X-2 (469), X-3 (470), X-5 (472), X-7 (474), X-9 (476), X-13 (480) · NOT FIXED 12: X-6 (473), X-11 (478), X-12 (479), X-14 (481), X-15 (482), X-16 (483), X-20 (487), X-21 (488), X-22 (489), X-23 (490), X-24 (491), X-25 (492) · FREE BY RESULT 1: X-4 (471) · pointers 5: X-8 (475) → TRIP-DOMAIN; X-10 (477) → A3; X-17 (484) → K-M3.5; X-18 (485) → K-M3.6; X-19 (486) → AN-1.
- **Layer 2 (38 entries).** PROSE ONLY 5: COL-13 (93), COL-17 (95), COL-3 (239), COL-15 (260), COL-23 (277) · DEFINED 25: COL-24 (97), COL-26 (99), COL-28 (103), COL-9 (121), COL-11 (125), COL-30 (131), COL-31 (147), COL-32 (149), COL-33 (165), COL-34 (167), COL-35 (183), COL-36 (195), COL-37 (207), COL-38 (217), COL-39 (227), COL-1 (235), COL-2 (237), COL-4 (241), COL-5 (243), COL-7 (247), COL-8 (254), COL-12 (256), COL-14 (258), COL-21 (273), COL-22 (275) · pointers 4: COL-27 (101) → GRN-20; COL-19 (127) → GRN-20; COL-6 (245) → GRN-OPT; COL-18 (271) → GEO-X-20 · MISSING 2: COL-10 (123), COL-20 (129) · DEFINED TWICE 1: COL-16 (262) · OUT OF SCOPE 1: COL-25 (279).
