STATE (OBJ-FIX, Friday 4 December 2026, 11:48 PST by `date`): DONE. THEORY_COMMON read; GR_PROMPT.md read. Three candidates written beside this file; nothing in the axioms folder or anywhere else changed. Next: the independent consistency read of the three candidates; the author's answers to questions 1 to 7 (section 9).

# FIX_LOG: the candidate fix round of the three object files (OBJ-FIX, 4 December 2026)

Written by the agent OBJ-FIX on the brief "OBJ-FIX: the fix round of the three object files" (`specs\WAVE1_MESSAGES.md`). Paths: **AX** = `LEAN\patterns\reports\unified\axioms_premises\`; **WHW** = `AX\WHO_HOLDS_WHAT_v0.1.md`; the four consistency files read are `AX\CONSISTENCY_GEOMETRY_v0.3.md` (**CG3**), `AX\CONSISTENCY_GRANULARITY_v0.3.md` (**CR3**), `AX\CONSISTENCY_COLLAPSE_v0.3.md` (**CC3**) and `AX\CONSISTENCY_THREE_OBJECTS_v0.1.md` (**C3O**). The author's archive is `RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12\` (each file is named by its message number); `GR-Dec 3\chris_words\` was searched too.

**Line numbers.** Every line number in this log is the line of the v0.1 file in AX (the numbering the four consistency files use). In the candidates: the Collapse candidate keeps every line where it was; the Geometry candidate has two rows added after line 742 (lines after it stand two later); the Granularity candidate has three rows added after line 811 (lines after it stand three later). Each candidate ends with a section "Changes, 4 December 2026, the candidate fix round (OBJ-FIX)".

**Files written:**
- `OBJECT_GEOMETRY_v0.2_candidate.md` (from `AX\OBJECT_GEOMETRY_v0.1.md`)
- `OBJECT_GRANULARITY_v0.2_candidate.md` (from `AX\OBJECT_GRANULARITY_v0.1.md`)
- `OBJECT_COLLAPSE_v0.2_candidate.md` (from `AX\OBJECT_COLLAPSE_v0.1.md`)
- this file.

The edits were made by one script from the v0.1 texts, each edit asserting that the text it replaces occurs exactly once on the line named; text kept beside a pointer was copied by the script from the v0.1 line, character for character (every digit unchanged).

---

## 0. In short

- **The 24 places where one item stood in two files** (CG3 15, CR3 7, CC3 2): 23 are closed by pointing; 1 (CR3 TH-7, the tick) cannot be closed without the author and stays with both texts, marked (question 1).
- **The 4 new differences** (CG3: the symbols u and b, and the overlap's holder; CC3: N1): the symbols get rows in the Geometry file's symbols table; the overlap's holder is the Geometry (msg_1110) in every line of the Geometry file; N1 (the conditions of CB-INSIDE dropped at the Granularity file's K-M3.4) stays with both texts, marked (question 3).
- **Beyond them:** CC3's fourteen pointers that kept a formula, a value or a state (its part 3 d) and ħ's digits at the Collapse file's line 565 (its part 3 b) are closed by pointing; one more difference of content came to light inside a pointer (CR3 TH-2: two scale references for the tick), and both texts stay (question 2).
- **Citations of the axioms:** 74 moved from v0.5 to v0.6 (14 of them through the Geometry file's short name PR), 7 moved from v0.4 to v0.6, 17 left (with what v0.6 changed), 2 removed with the text of a pointer.
- **Constants (Layer 3, recounted from the candidates):** 252 items, 118 FIXED, 125 NOT FIXED, 9 FREE BY RESULT; 30 pointer rows not counted (section 12).
- No definition is added, no mathematics is changed, no "to define" is closed. Findings that are not about a holder or a citation are left as written and listed, each with what would settle it and whose it is (sections 3 to 6, 10).

---

## 1. How each finding was treated

**The author's word on one holder.** The author, msg_1095 (2 December 2026), to the session's question 2, "In the table of who holds what, should each item have exactly one object that holds it, with the other two files pointing to it?" (the question as WHW line 3 gives it): "2: yes." And msg_1052 (2 December 2026): "in the readme.txt file for the folder, we should include what each is responsilbe for. Tha info should probably also go in each object's library file."

**Who holds each item** is taken from WHW (section 2, the twelve rows settled by his words or by the mathematics; section 7, his answers of msg_1101 and msg_1110). Section 2 below gives, for every item this round touches, the holder and the words that settled it.

**When the two texts say the same thing** (the same equation, value, sign, domain, condition and label): the holder keeps the text; the other file keeps one line saying what the item is and where it is held. Text that the home does not hold stays beside the pointer, marked "Kept here, because … does not hold" (the earlier round's decision 2, `TASK_FIX_ROUND_CO-8b.md`, as CR3 quotes it: a row whose item is held by another file is a pointer and is not counted; "The home's state is the state"). Where the non-holder kept a state word of its own for an item it no longer counts (FIXED, NOT FIXED, DEFINED, DEFINED TWICE, PROSE ONLY), the word is dropped beside the pointer and listed below with the home's own words.

**When the two texts differ in content** (an equation, a condition, a value, a scale, a label, or a claim on whether mathematics exists, that the home states otherwise): nothing is chosen. Both texts stay, each marked in bold square brackets "[Candidate fix round … both texts stay … For the author: `FIX_LOG.md`, question n.]", and the difference is a question in section 9.

**Citations.** A citation of `PRINCIPLES_DRAFT_v0.5.md`, `SECONDARY_AXIOMS_v0.5.md` or `A3_AND_P0_v0.5.md` is brought to v0.6 where the cited text is the same in both: either the quoted words stand word for word in v0.6, or the cited entry lies in a part of v0.6 that is equal, line for line, to v0.5 (a line diff of the two versions, section 7). Where v0.6 changed the cited text, the citation stays at v0.5 and the change is listed. The v0.4 citations that CR3 names (O-2) were treated the same way, and the three other v0.4 citations of the same kind with them.

**Findings that are not about a holder or a citation** (the wording of a statement, a label, a derivation, a list's completeness) are left as written: the brief asks this round to point and to move citations, not to reword. Two kinds were applied because they change no statement and close blocking findings: rows of the symbols tables that list a file's own uses of a letter, and pointer references made stale by earlier moves (for example a line still calling a row NOT FIXED after that row became a pointer).

---

## 2. The holders used, with the author's words

His words are quoted from his archive (file named by message number) unless another source is named; the session's notes beside his words are not his words.

| Item | Holder | WHW | The author's words that settled it |
|---|---|---|---|
| One holder for each item | (the principle) | line 3 | msg_1095, 2 December 2026: "2: yes." |
| What an option is; the options; the filter `passes` | Granularity, GRN-OPT | rows 1, 21 | msg_919, 30 November 2026: "I think codex forgot that collapse can only choose between options that granularity provides"; msg_55, 13 November 2026: "I suppose you could say that collapse pushes against geometry and granularity provides filters that stop the collapse from ending up at certain points." |
| Registry 2.2 | the registry, entry 2.2 | row 2 | msg_920, 30 November 2026: "yes to all your questions above. Let's use your reommendations" (to entering msg_917's wording in the registry, as WHW row 2 records) |
| s* = ħ, the unit's number | anchor AN-1, `AX\ANCHORS_v0.2.md` | row 3 | msg_874, 30 November 2026: he chose, by quoting it, "(a) "OBSERVED, used as the anchor."" (the archive file records the choice); msg_1089, 2 December 2026: "Distance needs a fundamental anchor."; msg_1090, 2 December 2026: "merge" (to the correction list's item "one unit, by the axiom") |
| C, the unit of every speed | anchor AN-2 | row 16 | msg_872, 30 November 2026: "C can be the units that all speed is expressed as." |
| The at-once moment between separated bodies | the Collapse, COL-10 with TM-3 | section 7, Q1 | msg_1101, 2 December 2026, 17:31 PST: "yes to all four recommendations and your interpretation as everything that happens." |
| The odds | the Collapse, COL-7 with X-7 | row 5 | msg_962, 1 December 2026: "Here's the top level premise: It's just the probabilities from collapse."; msg_55: "Collapse rolls the dice." |
| The odds' factors p_i, w_i | the Geometry, GEO-X-19 (rows M3-f, M3-g) | row 6 | msg_55, 13 November 2026: "Geometry weights the dice" |
| The trip domain | the standing-wave axiom's file, TRIP-DOMAIN | section 7, Q4 | put to him "applied unless you say no" in the report msg_1101 answers; the archive's note (the session's words): "He did not say no to any of them in this message." His words on the domain itself, msg_865, 30 November 2026: "The science can tell us, but we need a standing wave in all internal dimensions …" |
| The pairing of an old and a new configuration | the Collapse, X-20 | section 7, Q5 | msg_1101 (above) |
| The minimum step | Granularity, GRN-20 (the pure-time step GRN-25) | section 7, Q7 | as Q4 (not said no, msg_1101's report); his words on the step, msg_996, 1 December 2026: "We previously proved a minimum distance, and time is a distance." |
| Free evolution between collapses | the Geometry, GEO-X-20 (rows Q-l, C-i, F-h) | row 14 | settled by the mathematics (`free_evolution_conserves` is written on the electric Form's modes, WHW row 14), under msg_1095's "2: yes." |
| The tick | the Collapse, TM-5 | row 17 | RL-617, 8 November 2026 (`RULES\DECISIONS.md` line 1062; not in the two archive folders): "Yes, it's part of my Collapse" |
| "Admissible" | the standing-wave axiom's file, ADMISSIBLE | section 7, Q8 | as Q4 (not said no, msg_1101's report); his words on the word, msg_30 (12 November 2026), to "should the math use two words: "admissible" for a standing wave that can exist, even if it later decays, and "stable" for one that does not decay?": "yes, this is good." |
| The placements of N ≥ 2 whole units | not moved: the Collapse's COL.placements | section 7, Q9 | msg_992, 1 December 2026: "mark anything related to N5 as not solvable until de have fully defined N5." |
| The overlap as a quantity | the Geometry, D-13 | section 7, the twenty-second item | msg_1110, 2 December 2026, 20:53 PST, to "4. Who holds the overlap as a quantity? I recommend the Geometry.": "sure." |
| "All actions" | the Collapse, as everything that happens; the three action integrals where their mathematics is written | section 7, Q6 | msg_1101 (above); msg_122, 16 November 2026: "Correct me if I'm wrong, but I think all actions flow from collapse, not granularity." |
| Momentum, linear and angular | the axioms document (the note to A3, central result 11) | row 19 | msg_1095: "We need to show how momentum is conserved. Personally, it think it is a natural consequence of collapse and granularity."; msg_1096, 2 December 2026: "I forgot that there are two types of momentum. Both using the same logic." |
| The values of observations used as anchors (AN-5's SURF outcomes, AN-10's c/a) | the anchors file | not tabled | No words of his name a holder. The anchors file is the home of each anchor's values; WHW section 1, item 8 (the compilation's principle under msg_1095): "Where an item belongs to no object …, its file holds it and all three objects point to it." The values stood word for word in both files, so pointing removed nothing. |

---

## 3. CONSISTENCY_GEOMETRY_v0.3.md

### 3a. Part 3: the fifteen places that held an item twice (3b and 3d)

Verdict POINTED: the home keeps the text; the Geometry file keeps one line and the home's name. Every piece cut was found at the home (the check's column "Home holds it", re-read where the check said "not checked").

| # | Place | Kept beside the pointer in v0.1 | Holder | In the candidate | Verdict |
|---|---|---|---|---|---|
| 1 | S-f, L505 (3b) | "3.05 ± 0.09 (LH2) and 2.95 ± 0.12 (CH2) at 193.15 MeV; c > 0 in all 18 sets", with the Bethe–Bloch and GEANT corrections (IMPORT) | AN-10 (anchors file; section 2, last row) | S-f stays counted FIXED, "FIXED by AN-10", the values left to AN-10 (its line 94 holds them word for word, with the corrections' label). Kept, AN-10 lacking them: the source file's path and "the source gives three digits" | POINTED |
| 2 | 1-i, L462, and the premise line L925 (3b) | SURF's computed outcomes, "at L/R = 0.3445 … 20.8% for n = 0 and 23.5% for n = 1" | AN-5, its column of the observation that decides (line 89: "At L/R = 0.3445 it is 20.8% for n = 0 against 23.5% for n = 1 … Not yet made.") | Both places name SURF and point to AN-5 for its values | POINTED |
| 3 | Q-e, L481 | "s_Q = s_* = s = ħ by the standing-wave axiom"; the DA quotation "under (a), s_Q = ħ follows …"; "Millikan's value is a test of the unit, not a second definition"; the spin–electric comparison "not on file" | AN-1 (row 3) | One line: what s_Q is, held by AN-1, and what AN-1 holds of it. Kept, AN-1 lacking them: the test s_Q = Δ·S_V/(2π) (main line 59, step relation UNTRACED); Millikan 1913's e, e^(2/3) and b at their four digits, through L6 (IMPORT); "Held out: drop 58" | POINTED |
| 4 | X-h, L624 | "One unit: s = s* = s_Q = ħ"; "Millikan's s_Q is a test of the unit, with its numbers at Q-e" (also STALE, 5e); the spin–electric comparison | the one unit: the standing-wave axiom ("s is the unit fixed by Planck's action"; msg_1090); its number: AN-1 (row 3) | The check's first way: X-h keeps its row and its state (DEFINED by the axiom, counted FIXED: a constant fixed by an axiom, as 1-i is fixed by A3), and its text says "one unit for every space, by the standing-wave axiom", with its number, ħ, and the equation written out for every space at AN-1. Its last column points to AN-1 for the routes and the comparison; Millikan 1913's values "stay at Q-e". Counts unchanged | POINTED |
| 5 | S-c, L502 | CAL's label; "One unit for every space"; the route s_S "not on file" | AN-1 | One line and the pointer. Kept, AN-1 lacking it: "pending item 2's A6 text leads over IIG line 682's UNTRACED" (AN-1 does not cite IIG line 682) | POINTED |
| 6 | X-i, L625 | CAL's label; the reductions L5, L6 (IMPORT); "the lithium value is not one of the two routes"; "by the one unit (X-h) the unit is ħ through AN-1 and both routes test it" | AN-1 | One line listing what AN-1 holds. Checked string by string, where the check had not: AN-1 holds the reductions ("through the reductions L5 … and L6 …, IMPORT"), the lithium sentence ("The lithium value is not one of the two routes.") and "Millikan's two routes test it". Kept, AN-1 lacking it: the earlier sentence "Which route fixes and which tests is the author's call", marked as overtaken by the one unit | POINTED |
| 7 | 1-d, L457 | O-LIGHT "named from memory, sources not read in" | AN-2 (row 16) | AN-2's state column holds it ("OBSERVED, named from memory, sources not read in (gap D-5 …, as the Geometry file's 1-d gives it)"); the row says so in one line | POINTED |
| 8 | 1-l, L465 | "MISSING (DA T-18; SR-1 gap D-7); NOT FIXED"; "Not yet understood whose time it is"; clocked onsets at separated sites (central result 5); "Rests: A3 item 4, C1, central result 5" | COL-10 with TM-3 (Q1, msg_1101) | One line: held by COL-10 with TM-3, which hold its state, what is not yet understood of it, the observation and what rests on it. Checked in the Collapse file: COL-10 (L123) has MISSING, T-18, gap D-7, "What T reads across separated bodies stays to define" and the clocked onsets (central result 5); TM-3 (L329) has NOT FIXED and rests "A3 item 4; C1; result 5; EP-9" | POINTED |
| 9 | X-n, L630 | "D-SPACE or D-JOINT …; NOT FIXED"; msg_865; "Which domain is physical is not yet understood"; "Rests: G1, G2, CONFINE-1, central result 8" | TRIP-DOMAIN (Q4) | One line and the pointer, with the provenance of the text handed to the home in CO-8b. The home holds each piece (`AXIOM_STANDING_WAVES_v0.5.md` lines 59 and 63) | POINTED |
| 10 | Layer 2, L154 | "C, FIXED as the unit"; "the at-once moment, NOT FIXED" | AN-2; COL-10 with TM-3 | Both state words dropped beside their pointers (1-d and 1-l are not counted here). AN-2's own words for its state: "the author's anchor (the unit)"; the at-once moment's state is TM-3's, NOT FIXED | POINTED |
| 11 | Layer 2, L194 | "s_Q = ħ, DEFINED (one unit; AXIOM; AN-1), Millikan's value a test of the unit" | AN-1 | "s_Q, held by AN-1 …" | POINTED |
| 12 | Layer 2, L223 | "s_* = ħ, FIXED through CAL, OBSERVED, used as the anchor" | AN-1 | "s_*, held by AN-1 …"; "FIXED through CAL" was this file's word (the check); AN-1's state: "OBSERVED, used as the anchor (msg_874)" | POINTED |
| 13 | Layer 2, L423 | "s = ħ, FIXED through AN-1"; "the trip domain, NOT FIXED" | AN-1; TRIP-DOMAIN | Both state words dropped beside their pointers. The X-h part of the line is unchanged (X-h stays counted, row 4) | POINTED |
| 14 | GEO-X-6, L365 | "One unit for every space: s_Q = s_* = s = ħ" with the axiom's sentence and msg_1090 | AN-1 for the number; X-h for the one unit | "One unit for every space, by the axiom: row X-h (the unit's number: AN-1)". The axiom's sentence and msg_1090 stand at X-h | POINTED |
| 15 | GEO-X-7, L367 | the state DEFINED TWICE and the senses (a), (b), (c) of "admissible" | ADMISSIBLE (Q8) | The word points to ADMISSIBLE, which holds msg_30's sense, its mathematics (`WaveExists`) and the three senses, "each kept under its own name". This file keeps its own sense, the admissible standing waves themselves, as the home says ("the standing waves themselves stay the Geometry's"), with the ORTH I-OD and GEO-E06 quotations. Kept, the home lacking them: `CollapseAxiom.Admissible` at `CollapseAxiom.lean` line 130; DA T-42's PROSE ONLY. The state DEFINED TWICE is dropped: it named two definitions in mathematics, (a) and (b), and the home keeps both, with a third, each under its own name; nothing of either definition is dropped | POINTED |

Not a second holder by the check's own test, and kept: Q-e's second row in CG3 3d (Millikan 1913's values, the test formula), which AN-1 does not hold.

### 3b. Part 5: new findings since the second run

| Finding | What | Done | Verdict |
|---|---|---|---|
| 5a | the premise table's RP premise 2, two uses with two labels: AGREES; a wording proposal, "(G2 uses it at clock rate 1: q_j² = 1 − V_j²/c²)" | not applied: wording of a premise row, not a holder | LEFT (controller) |
| 5b | NEW DIFFERS: the symbol u (the electric wave; the value on inertia and charge coupling; g_ext's argument; the argument of b_j(u)) | a row u in the symbols table (after L742), listing each use by its entry and saying that the file does not say what the u of b_j(u) is; L718 names the row. No meaning is added | CLOSED (symbols) |
| 5c | NEW DIFFERS: the symbol b (the modal coefficients b_j; the common scale b; Millikan's b; the spin's b; the mark b) | a row b (after L742) | CLOSED (symbols) |
| 5d | NEW DIFFERS (the holder): L76 said overlap and force "stays as written", L89 took "C2's overlap" from the Collapse, against D-13 (the Geometry holds it, msg_1110) | L76's last sentence: the overlap as a quantity is held here since 2 December 2026 (D-13; msg_1110 quoted); the force built on it stays the Collapse's offset. L89: "C2 (its overlap, as a quantity, is held here: D-13, msg_1110)" | CLOSED (one holder) |
| 5e STALE X-h | "with its numbers at Q-e" | with X-h (3a, row 4) | UPDATED |
| 5e STALE L936 | the watering-down paragraph says "neither the label nor the derivation was changed" where CO-8b's rows 71 and 73 changed the premise table's label, and names s_Q's change though Q-e is a pointer | not applied: a record of the file's earlier rounds | LEFT (controller) |
| 5e WORDING | D-18 (L706) and the premise table (L920) list the pointers to AN-1 without Q-e | D-18: "S-c, X-i and Q-e point there …"; L920: "Q-e, X-i and 1-d point there" | UPDATED |
| 5e rule 9 | GEO-T-6 (L139) carries the escape speed c(1 − e²)/(1 + e²), labelled DERIVED, without naming `W6_6_3` and its velocity composition, IMPORT (P-CS-A1), which the axioms draft's central result 1 names | not applied: a label and a source, not a holder. Stronger than the axioms draft | LEFT (controller; section 10) |
| 5e, for the Collapse reader | ten lines 9 keeps the phase law | done in the Collapse candidate (section 5) | (see CC3 3d) |
| 5f | E = nħω: no place in the file states it | nothing | — |

### 3c. Part 6: the first run's findings still open (sixteen)

| # | Finding | Verdict |
|---|---|---|
| 1 | 1-01, "admissible" | CLOSED by pointing (3a, row 15) |
| 2 | 1-03, A-7, RP premise 2 | CLOSED by the check ("Can be marked CLOSED"); nothing to change |
| 3 | 1-05, ten lines 0.9 against GEO-T-6 | LEFT: the proposed words add "⟺ every body read there moves below C" to line 0.9, a statement, not a holder (controller) |
| 4 | 1-13, the causal boundary DEFINED TWICE, a proposed D-27 | LEFT: a new entry of differences, not a holder (controller) |
| 5 | 1-15, AN-3 in two rows | CLOSED on file (L636) |
| 6 | 1-16, GEO-X-12's state wording | LEFT (controller) |
| 7 | S-1 to S-17 | settled on file |
| 8 | 3d notes: flavour's FREE BY RESULT (settled by the source); the tide, 𝒯_ij = c²∂_i∂_j ln f, which differs from GEO-X-14 (b)'s c²D²f/f by −c²D_ifD_jf/f² | LEFT: a question of mathematics (whether GEO-G-1 compares observers on platforms or bodies in free fall), not a holder (controller) |
| 9 | A4's wording at GEO-M3-2 and GEO-T-4 | LEFT. Note: v0.6 changed A4's words ("special relativity at each place", "Newton's law at infinite distance"); any rewording would take v0.6's (controller) |
| 10 | V05 item 10 and D-6: the frame's "connected" | LEFT: it closes in the secondary axioms or in the Lean, not here |
| 11 | V05 item 21: an uncertainty below ten digits (RL-151's floor) | LEFT. Note for the controller: rule 11 as it is handed to every agent states the floor ("A number whose anchor cannot give about 10 significant digits needs an explicit decision on its uncertainty"); the axioms draft's own sentence of rule 11 does not. The question CG3 puts is answered by rule 11's text as handed out; the draft's sentence is the controller's to align |
| 12 | R-1 to R-8, the law list | LEFT: each stays at its label (IMPORT, UNTRACED, a paper's premise, or "FOLLOW … PROSE ONLY") until a derivation is on file; what rests on each stays conditional on it |
| 13 | C-1: who holds "stable" | FOR THE AUTHOR (question 4) |
| 14 | C-6: the causal boundary for a moving frame | LEFT: mathematics to define (gap 10) |
| 15 | C-9: the Collapse file's product of histories | LEFT: the wording of a formula in the Collapse file's ten lines, not a holder (controller) |
| 16 | D-13 and the Lean definitions named overlap (`overlap f a`, `overlapShare`, the flavour and colour overlaps) | LEFT: whether one of them is the overlap of F1 and C2 is not said on file; if one is, D-13's PROSE ONLY is weaker than what is on file (rule 9) (controller) |

---

## 4. CONSISTENCY_GRANULARITY_v0.3.md

### 4a. The seven entries that held an item twice

| # | Place | Holder | In the candidate | Verdict |
|---|---|---|---|---|
| TH-1 | K-X.1, L441 (TRIP-DOMAIN, counted NOT FIXED) | TRIP-DOMAIN (Q4) | A pointer, not counted. Kept, the home lacking them: "which cycles count (including S-BAND, GRN-U)"; II-gran App. C row 1's quotation on per-component rounding; the rests "every whole value; GRN-U". The EP-12 citation goes with the text the home holds (EP-12's deciding observation stands at the home). R-13 (L786) and L304 say K-X.1 points there | POINTED |
| TH-2 | K-1.7, L292 (the tick's size, counted NOT FIXED) | TM-5 (row 17; RL-617) | A pointer, not counted (WHW line 115 names it). Kept, TM-5 lacking them: RL-622's natural scale π/ω_max, "its scale needs omega_max, from the vacuum's energy, A7"; B53 OPEN; the rests P-TICK; B29. L128 says K-1.7 points to TM-5. **One difference of content stays:** TM-5 gives the tick's scale reference as "stops at registry entry 3.3 (just is) and awaits registration" (D7). Neither side has an equation of the tick, so the two cannot be compared by algebra; both texts stay, marked at K-1.7 and at TM-5 (the Collapse candidate, L331) | POINTED; BOTH TEXTS (question 2) |
| TH-3 | K-M3.3, L266 (the pairing, counted NOT FIXED (UNTRACED)) | X-20 (Q5, msg_1101) | A pointer, not counted. Kept, X-20 lacking them: II-gran App. D's last row; the label this row gave the item, UNTRACED (X-20 gives none: an addition, not a contradiction; section 10); the rests. L112 and R-14 (L787) say K-M3.3 points there | POINTED |
| TH-4 | GRN-9, L234 ("admissible", counted PROSE ONLY in Layer 2) | ADMISSIBLE (Q8) | A pointer, not counted. The home holds msg_30's sense with its mathematics (`WaveExists` ⟺ e^(2πiJ/s) = 1 ⟺ J = n·s), `CollapseAxiom.Admissible` under its own name and "Still to write: G2's link theorem". GRN-9 kept nothing the home lacks (CR3). Its state, PROSE ONLY (DA T-42's), is dropped beside the pointer: it was this file's state for an item it no longer counts, and weaker than the home (rule 9, CR3). L792 updated | POINTED |
| TH-5 | GRN-8, L232 (registry 2.2 and A5, counted DEFINED by its first clause) | the registry, entry 2.2 (row 2, msg_920); NEAREST, the note to A5 in the principles | A pointer, not counted. The quotations of registry 2.2 and A5 stay as the line saying what the item is. The homes hold NEAREST's mathematics (the principles v0.6, line 72: "Of all the next configurations Granularity allows, the collapse takes one at the least distance d = ‖x‖ + c\|t\| …"), its label (line 73) and the second clause's lack of mathematics (the registry; G2). Kept, the homes lacking it: the paragraph "To define, for the second clause: …" with the Geometry v15 quotation (UNTRACED, not checked) | POINTED |
| TH-6 | K-S.6, L332 (a pointer keeping the spin test) | AN-1 | The spin test "Test 2\|S_n\| = E₀/ω₀", which AN-1 holds word for word, is cut: "The spin test of it: AN-1" | POINTED |
| TH-7 | GRN-28, L124 ("Time in ticks", counted PROSE ONLY) | conditional: TM-5, if P-TICK's tick and P-TICK2's τ are one quantity | Left as written; a marker at its end says what differs (PROSE ONLY here; MISSING at COL-20; or, if two ticks, the sentence "The tick belongs to the Collapse" does not say which) | BOTH TEXTS (question 1) |

Counts that follow (Layer 3 recounted by script from the candidate): M3 8 items, 0 FIXED, 7 NOT FIXED, 1 FREE BY RESULT, 3 pointers; time (1) 5, 2, 3, 0, 2 pointers; no single space 11, 5, 5, 1, 4 pointers; all appendices 84, 46, 36, 2, 11 pointers (before: 87, 46, 39, 2, 8 pointers; CR3's own figure for TH-1 to TH-3, "from 87 to 84 counted", agrees). Layer 2: 36 entries, 32 counted, 4 pointers; DEFINED 20, wave domain DEFINED with the admission MISSING 5, MISSING 1, DEFINED TWICE 2, HIDDEN CHOICE 1, PROSE ONLY 3 (GRN-7, 28, 46) (CR3's figure for TH-4 and TH-5 without TH-7: DEFINED 20; agrees).

### 4b. The other findings of CR3

| Finding | What | Done | Verdict |
|---|---|---|---|
| L-1 to L-4 | pointers that keep what their homes lack (GRN-11, K-1.1, K-M3.2, K-M3.1): not second holders by CR3's test | nothing | as on file |
| N-1 | STALE: lines 102, 250 (GRN-OPT) and 831 give the Collapse file's M-5 as NOT FIXED; M-5 points to GRN-OPT since CO-8b | the three lines now say what an option is is GRN-OPT's, to define, the Collapse file's M-5 pointing there; X-20's NOT FIXED kept | UPDATED |
| N-2 | the Collapse file's M-5 quoted its home's state as DEFINED TWICE for "what an option is", where GRN-OPT says "to define" for it and DEFINED TWICE for the options | M-5 (Collapse candidate, L308) quotes its home clause by clause: "what an option is, to define (DA T-10); the options, DEFINED TWICE (part of ALARM 1)" | UPDATED (the pointer quotes its home) |
| N-3 | symbols A, I, C2, A6 with more than one meaning, not in the table | rows A, I and C2 after L811; A6 in the row "A1 to A8" (L801); L797 names them. Each lists the file's own uses and says where the file does not identify a letter (II-C's A; "throughout I"; C2; A6) | CLOSED (symbols) |
| N-3, E_cap | one quantity spelled E_cap, E_D^cap and cap | not applied: wording | LEFT (controller) |
| O-1 | K-M3.1 reads MIN-1's c as C, while GRN-20 and K-M3.4 say that what fixes MIN-1's c against C beyond RP premise 2 (IMPORT) is not yet understood; K-M3.1 is stronger than GRN-20 (rule 9) | nothing: not a holder | LEFT: not yet understood (GRN-20); the strength difference inside the file is the controller's to align (section 10) |
| O-2 | old versions cited, the words unchanged: GRN-46 (L166, principles v0.4 line 41), general relativity item 2 (L855, secondary axioms v0.4 lines 247–248, 260), L505, L572 | moved to v0.6, with v0.6's line numbers, each word checked (section 7b); L166's secondary-axioms citation moved with it | UPDATED (citations) |
| O-3 | the body names no holder of the overlap as a quantity | Layer 1, "Not responsible" (L46): the Geometry, D-13, msg_1110 quoted; and that whether this file's `overlap f a` (GRN-21) and the step's A(a) (GRN-20) are that quantity is not said on file | UPDATED (pointer); the question of reach: section 10 |

### 4c. CR3 Part 6, the first run's open findings

| Finding | Verdict |
|---|---|
| 1.2 and 2.13, the domain of E = n s* ω | LEFT (the DOMAIN reader's) |
| 1.17, values in every dimension (msg_885) under "no finer than an internal space" (msg_917, registry 2.2) | with the author already (section 9, last list) |
| 1.18, the tick given to two or none | CLOSED earlier (CO-8b row 112) |
| 2.6, P-TICK beside A5's "at all times" (msg_871) | with the author, tied to question 1 |
| 2.16, GRN-26's "conditional on RP premise 5" against G3's f² = 1 − L/r | LEFT: whether RP premise 5 is among G3's premises is to be read; v0.6 kept G3 as v0.5 wrote it ("Not applied: (b); G3 stays as v0.5 wrote it") (controller) |
| 2.25, "of one pattern" against "of one particle"; the cap's spellings | LEFT: wording (controller) |
| 2.36 and A-8, G38's spin balance | with the author already (the spin part of angular momentum) |
| 3.22 and B-4 | CLOSED by TH-4 |
| 3.34, form C: GC-T (5.1) read as two tensors (GRN-T T-2; the Collapse file's COL-23) | LEFT: who holds GC-T (5.1) is the controller's question (CR3); both are on hold |
| 3.36, the tick's data | TH-2 |
| the Collapse file's "the domain (none)" | section 5 (CC3 1.3a) |
| D-13, note for the Geometry reader | section 3c, row 16 |

---

## 5. CONSISTENCY_COLLAPSE_v0.3.md

### 5a. New findings N1 to N10, and part 3 b

| Finding | What | Done | Verdict |
|---|---|---|---|
| N1 | NEW DIFFERS (domain): the Granularity file's K-M3.4 (L267) states the three forms of CB-INSIDE without "for c > 0 and every ω_j > 0" and "for every real c", which axiom G2 (principles v0.5 line 142, v0.6 line 144) and GRN-20 carry and the Lean proves | both texts stay; a marker in K-M3.4 quotes G2's conditions and the Lean names (`readInside_iff_real_clocks`, `readInside_iff_rest_frequency`) | BOTH TEXTS (question 3) |
| N2 | TWO HOLDERS: COL-35 (L183) and COL-36 (L195) state free evolution on colour and flavour with their Lean, which GEO-X-20 with rows C-i and F-h hold (row 14) | each sentence becomes a pointer to GEO-X-20 and its row; the rest of each entry is unchanged | POINTED |
| N3 | STALE L597: "s* = ħ: counted here (X-19)" | "counted here (X-19) and in the Granularity file before the correction rounds; X-19 is a pointer since CO-8b, not counted here" | UPDATED |
| N4 | X-20 (L487) cites "the data of X-17", a pointer since CO-8b | "the data named at K-M3.5 of the Granularity file, to which X-17 points"; the II-M Interface 1 quotation, X-20's own, kept | UPDATED |
| N5 | symbols L618 (q) reads as if an entry used the clock factor q_j since CO-8b | L618 says that no entry uses this meaning since row 87 replaced row 86's text, the statement standing at G2 and GRN-20; L615 (w) said it right and only its citation moved | UPDATED |
| N6 | stale lists naming rows that are pointers since CO-8b: L91, L119, L145 ("Kinds of event defined here"), L494, L579 item 6, L642, L649, L310 | each names the pointer and its home; nothing is taken out of a list of what is open without saying where it is held | UPDATED |
| N7 | the header links `V05_CHANGES_PENDING.md`, superseded | not applied (not a stopping kind) | LEFT (controller) |
| N8 | TM-6 and M-5 point to Layer 2 entries (GRN-25, GRN-OPT) that no Layer 3 table counts | nothing | LEFT (controller) |
| N9 | the standing-wave axiom file's "whole and unchanged" (its lines 60, 64) | outside the object files | LEFT (controller) |
| N10 | COL-37 / I-2 and COL-39: free evolution on inertia and charge coupling (then GEO-X-20 holds them), or the event's spectator identity? | the files do not say; nothing moved | LEFT (controller; section 10) |
| 3 b | ħ's digits at L565 (II-M's 17 digits; a 25-digit evaluation), which AN-1 holds | the sentence keeps its result and names AN-1 for both values. AN-1 holds them: "ħ = h/(2π) = 1.0545718176461563912624280033 × 10⁻³⁴ J s … II-M gives 1.0545718176461564" | POINTED |

### 5b. Part 3 d: the fourteen pointers that kept a formula, a value or a state

Each formula is left at its home and the pointer keeps a line of words. CC3: "in none does the kept text differ from its home in an equation, sign, domain or value"; the one difference it names (GRN-20 also names 0 < s and 0 < c, which AN-1 and AN-2 give) is the home's, and stays there.

| Place | Home | Cut | Kept |
|---|---|---|---|
| ten lines 9, L29 | GEO-X-20 | the phase law b_j(u) = b_j(u*) e^{−iω_j(u−u*)} | "Free evolution between collapses, every space: held by the Geometry …" |
| ten lines 10, L30 | GRN-20, GRN-25 | (MS 26) and (MS 32) written out; CB-INSIDE's inequality | the names of the bounds, their hypotheses, the rest on MS A5 (CB-INSIDE), and GR2′ not used, the burden on it, all as words |
| COL.min-step, L68 | GRN-20 (export GRN.min_step) | the bound and its hypotheses written out | an export that points; `ms26` |
| COL.pure-time, L69 | GRN-25 | \|Δt\| ≥ (1 − η)Q/E and its hypotheses | an export that points; `pure_time` |
| COL-19, L127 | GRN-20 | (MS 26), (MS 32) written out with MS A1 to A7 | "(MS 26), and its pure-time case, (MS 32): held by Granularity …" |
| COL-27, L101 | GRN-20 | (MS 33) written out, with CB-INSIDE's inequality | "(MS 33), at Δt = 0, on MS A5 (CB-INSIDE): held by Granularity …"; the Lean line kept |
| kinds table, L294 | GRN-20 | the state "DEFINED (conditional; …)" | "see the home (GRN-20)" |
| TM-6, L332 | GRN-25 | \|Δt\| ≥ (1 − η)Q/E; "the home's state: DEFINED" | "the pure-time bound (MS 32): held by Granularity, GRN-25 …" |
| M-8, L311, item column | K-M3.4 | ω_j² − c²\|k_j\|² ≥ 0 and its form for c > 0 | "A5, CB-INSIDE, on external rulers (relation)" |
| COL-18, L271 | GEO-X-20 | b⁺_j(u) = b⁺_j(u*) e^{−iω_j(u−u*)} | "Free evolution between collapses, on every space: held by the Geometry …" |
| kinds table, L285 | GEO-X-20 | the phase law | "free evolution between collapses (held by the Geometry, GEO-X-20)"; "identity jump on regular drives" and the state "DEFINED per space" kept: GEO-X-20 does not hold the identity jump (searched), and the state is the row's for it |
| M-3, L306 | GEO-X-19, row M3-f | w = 1/f on the held rulers | "the local factor for gravity, one body: held by the Geometry …" |
| COL-6, L245 | GRN-OPT | the two definitions written out | "What an option is, with the two definitions on file as what its definition must settle, is held by Granularity …"; its state line kept (it quotes the home's state for the options) |
| COL-12, L256 | NEAREST, the note to A5 (principles v0.6, lines 72 to 76); registry 2.2; GRN-20 (new results) | NEAREST's statement, the passing successors, the Lean's results (1) to (3), what a step is, what is not yet understood | one sentence naming each, held at NEAREST, and that GRN-20 carries the same Lean results; COL-12's own filter, its sources, labels, Lean names and state are unchanged. Checked at the homes: the note to A5 holds the statement (line 72), the label (line 73), the route's bound and `route_not_least` with the factor three (line 74), what a step is (line 75) and "Not yet understood: whether NEAREST follows once …" (line 76) |

### 5c. CC3 part 6, the first run's open findings

| Finding | Verdict |
|---|---|
| 1.3a, "the domain (none)" (L44, L593), against COL-3 and X-6 | FOR THE AUTHOR (question 5) |
| 1.3b, X-10 counts A3's list as a FIXED constant while L42 gives the conservation laws to A3 | FOR THE AUTHOR (question 6); X-10's citation moved to v0.6 (A3's row is the same in both) |
| 1.19, ten lines 5's sum (L25 against L235) | LEFT: the wording of a formula (controller) |
| 1.20, L592 against L296 | LEFT: wording (controller) |
| 1.22, stale lists of what is open (L317, L376, L393, L494) | the part on pointer rows applied: L317 (M-5, M-4) and L494 (X-8, X-17, X-18) name each pointer and its home. The part on rows missing from the lists (S-7 at L376, C-4 at L393; X-15, X-16, X-24, X-25 at L494) LEFT (controller) |
| 1.18, ten lines 3, "Options" | LEFT: on file (L585); the home's state settles it |
| 1.25, ALARM 1 and ALARM 2, and the tick against "at all times" | on file; the tick with question 1 |
| ALERT C-A (C1-2D §1.3 against A3 item 4) | with the author already. Note: A3 item 4's words changed in v0.6 (section 7c, the Collapse file's L121) |
| ALERT C-B, the spin part | with the author already |
| COL-5's HIDDEN CHOICE, the basis of the spaces | with the author already |
| A4, the IP3 clock's label (COL-28, M-9, L644): IMPORT, or FOLLOWS via SA-5? | LEFT (controller): whether IP3's clock factor is SA-5's q is a question of the Lean statements. Note: v0.6 renamed SA-5 "Special relativity at each place" and widened its statement to every event and any two frames in uniform relative motion there |
| the standing-wave statement's wording (L42, L165); FR-6's wording (COL-10) | LEFT: wording (controller) |
| G.1, the blocks W_i and the Geometry's V_a | LEFT (controller) |
| G.16 | settled on file |
| G.15, who holds stability and the grain's size | FOR THE AUTHOR (question 4) |
| the tick's and the pairing's texts | TH-2, TH-3 |
| D-13: M-10 counts "The zero pairing ⟨φ_μ, φ_λ⟩ = 0 of the photon's distinguished outcomes" as a Collapse constant | FOR THE AUTHOR (question 7). The Collapse file now names the Geometry as the holder of the overlap as a quantity (Layer 1, "Not responsible for", L42; msg_1110) |

---

## 6. CONSISTENCY_THREE_OBJECTS_v0.1.md

C3O's own section 10: "The findings of sections 2 and 3 were corrected in the three object files on the author's word (msg_1090) … Not resolved, by intention: who holds what (section 5), B-4 and A-8. A-4 leaves a task of mathematics". The three v0.3 reads re-read every file after two more rounds; what each still lists open is in sections 3 to 5 above. State today:

| Finding | State |
|---|---|
| A-1, one unit s | settled by the author (msg_1090, "merge", to "one unit, by the axiom"); AN-1: "DEFINED: one unit (msg_1090)". This round: X-h keeps the one unit, by the axiom, and points to AN-1 for the number |
| A-2, CAL's label | closed earlier: "OBSERVED, used as the anchor (msg_874)" in the three files (S-c, K-S.6, the Collapse file's premise table, as CC3 section 8 quotes it) |
| A-3, the conversion E ↦ f·E | closed earlier ("stated in A3 as defined …; DERIVED in the Geometry file (GEO-E01); "IMPORT into II-C" is the appendix's history"). The A3 item 2 text these places quote changed in v0.6; the citations stay at v0.5 (section 7c) |
| A-4, the minimum step on the spectral condition | restated in CO-1 as CB-INSIDE, UNTRACED, "at the same strength" (`readInside_iff`), with GR2′ not used and the burden on it (GRN-20). CB-INSIDE itself is not derived: a task of mathematics, LEFT |
| A-5, the odds' join | closed earlier: ten lines 4 carries "with every option passing" and vol_i = V · p_i · w_i |
| A-6, greater odds | closed earlier: COL.curved-odds (L58) carries "where the wave has a share at option i and a share elsewhere, w_i > 1 and w_j = 1 at every other option" |
| A-7 | the Geometry's side CLOSED (CG3 Part 6, item 2); the Collapse's side, the IP3 clock's label: LEFT (section 5c, A4) |
| A-8, angular momentum | momentum, both kinds, held by the axioms document (msg_1095, msg_1096); central result 11: "the spin part of angular momentum is not covered". The spin part stays with the author (ALERT G-A, C-B) |
| B-1, Millikan's values beside the wrong route | closed earlier (the values at AN-1, whose text separates the routes from the printed values); this round X-i keeps none |
| B-2, the electric unit with two symbols | closed by A-1 (one unit) |
| B-3, the state of s_Q | closed: Q-e is a pointer to AN-1 (CO-8b), and this round cuts its restatements |
| B-4, "admissible" | CLOSED this round: GEO-X-7 and GRN-9 point to ADMISSIBLE (3a row 15; TH-4) |
| B-5, CU-P11's whole-turn clause | closed earlier (the Collapse file's COL-32 quotes the standing-wave axiom; CC3 row 69) |
| §2, not carried | G4: closed earlier (GEO-X-18). The Collapse file's A2 footnote: carried (COL-5). The Granularity file's G1 level-2 line "spin comes in sixths" (GRN-46, PROSE ONLY) and `card_placements` (GRN-11, a pointer to COL.placements): carried. Pending item 19's "required to be unique" lists: not checked by any v0.3 read and not by this round |
| §4, inside each file | the items named there are gone from v0.1 today (searched: "SEL-01, running", `GRN.e_equality`, "draft A7": no hit; GRN-26 keeps "for a passing monochromatic packet" only as the source's own words in quotation marks; ten lines 4 carries the join's condition; K-S.6's ħ is at AN-1); COL.pure-time's two lists of premises: COL.pure-time is a pointer since this round |
| §5, who holds what | WHW gives every item one holder (sections 2 and 7); the second holders that the v0.3 reads still found are closed by this round, except TH-7 (question 1) |

---

## 7. Citations of the axioms

How the cited text was compared: a line-by-line diff of `PRINCIPLES_DRAFT_v0.5.md` against v0.6, `SECONDARY_AXIOMS_v0.5.md` against v0.6 and `A3_AND_P0_v0.5.md` against v0.6, and a search of each quoted string in both versions.

**What v0.6 changed** (msg_1236 "4,5,6,8: yes", items 5 (a), (c), (d)). The principles: A4's line ("special relativity at one place" → "at each place"; "Newton's law far away" → "Newton's law at infinite distance"); A3's note, items 1 to 4 (item 1 gains its mathematics; item 2: "An energy E that the frame at a place reads counts f·E in the units of the far frame A, where f is the clock rate there" → "An energy E that the observer on a platform at the place x reads at the moment T comes to f(T, x)·E in the units of the observer A at infinite distance, where f(T, x) is the clock rate there at that moment"; item 3 rewritten; item 4: "The forces at one moment add to zero" → "At every moment, the forces taken at that moment add to zero: for N bodies …"; its MOMENTUM-1 sentence unchanged); the line "against 3"; the note to A4 (its two bullets); P0's Lean lines; central result 4 (title and Lean); a mathematics line added to central result 5; central results 12, 13, 14 added. The secondary axioms: FD's lines ("one event" → "an event", "that event alone"; "every clock of one make runs at one rate" → "N clocks of the same make, at N places of it, run at the same rate"; "one frame" → "a frame"), two lines of (L), SA-5's heading and statement, and EP-4, EP-5, EP-6, EP-7, EP-9, EP-10 (EP-11 gains the REGION-ACTION block; its cited line is unchanged). A3_AND_P0: the same A3 items, the line "against 3", P0's Lean. Everything else is equal line for line, shifted.

### 7a. Moved, v0.5 → v0.6 (74)

| File | Lines | Cited | Why the same |
|---|---|---|---|
| Geometry | L1 | the principles, A1, A2, G1 to G4 | lines equal |
| Geometry | L9 | the short name PR, carrying 14 short citations: L67 (G2), L104 (§5, step 3), L135 (§5, steps 1 to 8), L150 (§5, steps 1 to 10), L355 (A2), L357 (A2's footnote), L367 (G2), L389 (four: G4, its level-2 line, central result 9 twice), L441 (§4, item 4), L756 (G2), L934 (§3) | each entry lies in a part equal line for line; the note at L9 says so and names the exception (where v0.6 changed an entry, the file name v0.5 is written out) |
| Geometry | L139 | central result 1 and its audit, item 7 | quotations found in v0.6 (lines 221, 226) |
| Geometry | L377, L691 | the note to A1 | quotation found (v0.6 line 32) |
| Geometry | L389 | G4 | lines equal (v0.6 line 163); the Lean line quoted found (line 164) |
| Geometry | L391 | C3's join; REGION-ACTION (secondary axioms) | quotation found (v0.6 line 188); REGION-ACTION at v0.6 lines 860 to 865 |
| Geometry | L708 | REGION-ACTION | as above |
| Geometry | L714 | the note to A3 and central result 11, for momentum | the MOMENTUM-1 sentence stands word for word in v0.6's item 4 (line 52); result 11 equal |
| Geometry | L746 | the principles, A1, A2, G1 to G4, the note to A1 | lines equal |
| Geometry | L747 | the secondary axioms, Part 6 (GR2′) | lines equal (v0.6 line 998) |
| Geometry | L908 | G2, "with its speed taken equal to c, RP premise 2, IMPORT" | found (v0.6 line 144) |
| Granularity | L100 (two), L232 (three, in the pointer), L448 (two), L449, L457, L519 (two), L520, L753 (two), L775 (two), L776, L847 | the note to A5 (NEAREST) and G2 | the note to A5 is equal (v0.6 lines 72 to 78); the quotations of G2 found (v0.6 lines 141, 143, 146, 151) |
| Granularity | L120, L238, L522 (two), L602, L765, L863 | G2, level 2 | quotations found ("on every clock E/ω = Q …", line 141; "**At its proved strength**", line 143; "the placements of whole units (`card_placements`)", line 146) |
| Granularity | L737, L793, L801 | A3's note, item 4 (momentum), central result 11 | the quoted sentence and "Momentum, at every moment" stand in v0.6 (line 52) |
| Granularity | L777, L785 | REGION-ACTION | as above |
| Granularity | L830 | Part 6 (GR2′) | equal |
| Collapse | L42 (two) | REGION-ACTION; the note to A3 and result 11 | as above |
| Collapse | L165 | item 4's "Linear and angular by one condition"; result 11's "the spin part of angular momentum is not covered" | found (v0.6 lines 52, 275) |
| Collapse | L252, L474, L574, L601 | REGION-ACTION | as above |
| Collapse | L256 (two) | the note to A5 | equal |
| Collapse | L309 | central result 11's hypotheses | found (v0.6 line 274) |
| Collapse | L311, L615 | G2 | found (v0.6 line 144) |
| Collapse | L477 | `A3_AND_P0`, A3's row (the list of conserved totals) | the row is equal (v0.5 line 3 = v0.6 line 5) |
| Collapse | L596, L608 | the note to A5; the note to A3 and result 11 | as above |
| Collapse | L660 | Part 6 (GR2′) | equal |

Count: Geometry 13 written-out citations (L1, L9, L139, L377, L389, L391 two, L691, L708, L714, L746, L747, L908) and the 14 short ones; Granularity 31; Collapse 16. One more short citation (Geometry L465, "PR central result 5") left the file with the text of its pointer (section 3a, row 8), and the Granularity file's L441 citation of EP-12 left with K-X.1's text, which the home holds.

### 7b. Moved, v0.4 → v0.6 (7)

| File | Line | v0.4 | v0.6 | Check |
|---|---|---|---|---|
| Granularity | L166 | principles line 41 ("spin comes in sixths in threes and halves in twos …") | line 126 | the quotation found word for word |
| Granularity | L166 | secondary axioms line 436 ("The same divisibility") | line 468 | the line is identical |
| Granularity | L505 | secondary axioms EP-14, EP-15 | EP-14, EP-15 | the two blocks are identical (v0.4 lines 881 to 948, v0.6 lines 921 to 988) |
| Granularity | L572 | secondary axioms lines 247–251, 260, 261 | lines 279–283, 292, 293 | each line identical |
| Granularity | L855 | lines 247–248, 260 | lines 279–280, 292 | identical |
| Collapse | L243 | principles line 27 (A2's footnote, "What the mathematics says") | line 38 | the quotation found word for word |
| Collapse | L658 | secondary axioms line 822 (EP-11) | line 855 | the line is identical |

### 7c. Left, because v0.6 changed the cited text (17)

| File | Line | Cited | What v0.6 changed |
|---|---|---|---|
| Geometry | L1 | the secondary axioms for FD, (L), SA-2, SA-4 to SA-7 | FD's lines, two lines of (L), SA-5's heading and statement (SA-2, SA-4, SA-6, SA-7 unchanged) |
| Geometry | L9 | the short name SEC | as L1; L9 also keeps its note that line numbers given with SEC are v0.4's |
| Geometry | L131 | `A3_AND_P0_v0.5.md` item 2 | item 2's wording (above) |
| Geometry | L746 | `A3_AND_P0_v0.5` | A3 items 1 to 4, "against 3", P0's Lean |
| Geometry | L746 | the secondary axioms, FD, (L), SA-4 to SA-7, Parts 3, 5, 6 | FD, (L), SA-5, Part 5 (EP-4 to EP-7, EP-9, EP-10) |
| Geometry | L908 | SA-5, "now a theorem", Part 2 | SA-5's heading ("Special relativity at each place (now a theorem)") and its statement (every event, any two frames) |
| Geometry | L908 | the note to A4 ("FOLLOWS via SA-5") | the bullet now reads "Special relativity at each place"; "FOLLOWS via SA-5" is unchanged |
| Geometry | L773 | `PRINCIPLES_DRAFT_v0.4.md` in the v15 section's list of sources | the v15 section is not measured against the axioms (msg_1086); not moved |
| Granularity | L120, L834 | `A3_AND_P0_v0.5.md` item 2 | item 2's wording |
| Granularity | L508 (two) | "the principles draft v0.4 …, the secondary axioms v0.4" | a record of what was searched, not a citation; not moved |
| Collapse | L1 | the principles for A3, A5, C1 to C5, F1 | A3's note, items 1 to 4 (A3's row, A5, C1 to C5 and F1 unchanged) |
| Collapse | L1 | the secondary axioms | FD, (L), SA-5, Part 5 |
| Collapse | L121 | A3 item 4 "(v0.5)", quoted: "Momentum, at every moment. Changes are at once. The forces at one moment add to zero." | v0.6: "Changes are at once. At every moment, the forces taken at that moment add to zero: for N bodies, … Σ_i F_i(T) = 0 at every moment T …" |
| Collapse | L131, L333 | `A3_AND_P0_v0.5.md` item 2 | item 2's wording |

Not citations of the axioms, left: the Collapse header's link to `V05_CHANGES_PENDING.md` (CC3 N7); "registry 2.1 (v0.4)" at the Collapse file's L260 and L279 (the registry's own version).

---

## 8. Premises, laws, general relativity, watering down

- **Premises.** This round adds no premise and changes no label. Labels that stand beside a pointer are kept where the home lacks them (K-M3.3's UNTRACED). Labels quoted are the files' own.
- **Laws met** in the edited places, each with its label unchanged: CB-INSIDE (MS A5; UNTRACED); NEAREST (AXIOM, the author's label, msg_1102, msg_1107); REGION-ACTION (UNTRACED; a named premise in the secondary axioms); P-TICK (HINT, an adopted premise) and P-TICK2 (UNTRACED); RL-622's scale π/ω_max (the restatement of a premise he adopted); the IP3 clock (IMPORT, or FOLLOWS via SA-5: open, section 5c). No law is added.
- **General relativity (rule 8).** The round carries, unchanged, the files' sentence that general relativity's universal form GR2′ is not used and the burden is on it. N1 touches it: without "for c > 0 and every ω_j > 0", K-M3.4 states a real clock factor where the read speed V_j = c²‖k_j‖/ω_j has no value (ω_j = 0), a statement neither the axioms nor the Lean make (question 3). No mathematics of general relativity is used here.
- **Watering down (rule 9).** Nothing is weakened. What left a non-holder stands at its home, each listed in sections 3 to 5 with the home. State words dropped beside pointers: FIXED (Geometry L154, L223, L423), NOT FIXED (L154, L423), DEFINED TWICE (GEO-X-7), DEFINED (GRN-8, whose first clause the home defines), PROSE ONLY (GRN-9, weaker than its home), and the counted states of K-X.1, K-1.7 and K-M3.3 (their homes keep NOT FIXED). Places where a file stays stronger than its source, left and listed: K-M3.4 (N1, question 3); GEO-T-6 without `W6_6_3`'s IMPORT (CG3 5e); K-M3.1's c read as C (CR3 O-1). Places that may be weaker than what is on file, left and listed: D-13's PROSE ONLY, if a Lean `overlap` is the quantity (CG3 Part 6, 16); the IP3 clock's IMPORT, if it is SA-5's q (CC3 A4); GRN-9's PROSE ONLY is gone with the pointer.

---

## 9. For the author

**Questions from this round: two texts differ in content, and both stay until you say.**

1. **The tick: one quantity or two?** The Granularity file's GRN-28 holds "Time in ticks": RL-622's "An object's wave changes only at its ticks, which follow one another with a smallest step. The tick's size is a constant, with natural scale pi/omega_max", and GC-INT's P-TICK, "A wave changes only at its ticks; every collapse changes every wave", with the state PROSE ONLY. The Collapse file's COL-20 holds "The collapse tick" of P-TICK2, "the offset per collapse tick is an acceleration times the tick squared", τ a free symbol, with the state MISSING; its TM-5 is the home of the tick, by your RL-617 (8 November 2026): "Yes, it's part of my Collapse". Are P-TICK's tick and P-TICK2's τ the same quantity? If they are, GRN-28 becomes a pointer to the Collapse's tick and its state and COL-20's become one; if they are two, GRN-28 stays Granularity's own entry, and its sentence "The tick belongs to the Collapse" needs to say which tick it means.
2. **The tick's scale: one scale or two?** For the scale of the tick, the Granularity file keeps (row K-1.7, now a pointer to TM-5) RL-622's "natural scale π/ω_max", "its scale needs omega_max, from the vacuum's energy, A7"; the Collapse file's TM-5, the home of the tick, says that its scale reference "stops at registry entry 3.3 (just is) and awaits registration" (COLLAPSE-DEF D7). Neither file has an equation of the tick, so the mathematics cannot compare the two. Do π/ω_max and the reference that stops at registry entry 3.3 name one scale?
3. **The conditions on CB-INSIDE at the Granularity file's row K-M3.4.** The row (the minimum step's premise MS A5, CB-INSIDE, moved there from the Collapse file's M-8) states three forms of one condition: every mode read inside or on the observer's causal boundary; a real clock factor for every mode; a real rest frequency for every mode. It states them without the conditions with which axiom G2 (the axioms draft, v0.5 and v0.6) and the same file's GRN-20 state them, and with which the Lean proves them: "for c > 0 and every ω_j > 0", the clock factor q_j, q_j² = 1 − V_j²/c², at the read speed V_j = c²‖k_j‖/ω_j (`readInside_iff_real_clocks`); "for every real c", the rest frequency w_j, ω_j² = c²‖k_j‖² + w_j² (`readInside_iff_rest_frequency`). Without the first condition the read speed has no value at ω_j = 0. Should K-M3.4 carry G2's conditions, as G2 and GRN-20 do, or is the row's text without them the one meant?

**Questions on holders that the consistency reads leave, and no word of yours on file settles** (WHW section 5, "Not tabled"):

4. **"Stable" and the grain's size.** Which object file holds the word "stable" (your msg_30, 12 November 2026, "yes, this is good." to "admissible" for a standing wave that can exist, even if it later decays, and "stable" for one that does not decay)? No file defines it: the Geometry file uses it (D-2, GEO-X-8), the Collapse file has stability MISSING (COL-22), and the axioms draft's central result 10 has "The stability clause: math: to define." And which file holds the grain's size (your W-0086, which the Collapse file lists as "given to two objects or to none")?
5. **The collapse's domain.** Is the domain of the collapse, "the particles within the causal boundary, past, present and future" (from your msg_992, 1 December 2026: "It was loosely defined as acting on every internal space and also m3,1 on particle in the causual boundary (past, present and future)", and "I think the cosmology work will be required in order for us to get the complete definition."), the Collapse's own item? The Collapse file holds it in its entries COL-3 (PROSE ONLY) and X-6 (NOT FIXED), while its Layer 1 lists "the domain (none)" as given to no object.
6. **The conserved totals as a constant of the Collapse.** The Collapse file's Layer 1 gives the conservation laws to axiom A3 ("Not responsible for: … the conservation laws (axiom A3)"), yet its row X-10 counts A3's list of conserved totals as a FIXED constant of the Collapse. Should X-10 be a pointer to A3, not counted there? (Its no-single-space table would then have 20 items, 7 FIXED, and all its appendices 76 items, 36 FIXED.)
7. **The zero pairing of the photon's outcomes.** The Collapse file's row M-10 counts "The zero pairing ⟨φ_μ, φ_λ⟩ = 0 of the photon's distinguished outcomes" as a Collapse constant (NOT FIXED), needed by C5's "separate" step. Since msg_1110 (2 December 2026, "sure.") the Geometry holds the overlap as a quantity. Is M-10 a value of that overlap, and so the Geometry's, or what C5's step needs, and so the Collapse's?

**Already with you, from earlier checks (not asked again here):** whether the spin part of angular momentum is kept at a collapse event (central result 11: "the spin part of angular momentum is not covered"; ALERT G-A and C-B); ALERT C-A (C1-2D §1.3 against A3 item 4, whose words changed in v0.6); whether values set per dimension (your msg_885) stand under "no finer than an internal space" (msg_917, registry 2.2); which basis the internal spaces have (A2's footnote; COL-5); whether P-TICK's "A wave changes only at its ticks" and A5's "at all times" (your msg_871: "remember that it happens in all times as well.") are one statement (with question 1).

---

## 10. For the controller

- **The citations left at v0.5** (section 7c): the object files cite A3's items, FD, (L) and SA-5 in the words of v0.5. Moving them needs the files read against v0.6 as a whole, not a citation swap.
- **Left, each with the check's words for what would settle it:** CG3 5a (the premise table's wording), 5e L936 (the watering-down record), 5e GEO-T-6 (`W6_6_3` and its IMPORT); CG3 Part 6 items 3, 4, 6, 8, 9, 10, 11, 12, 14, 15, 16; CR3 O-1 (K-M3.1 stronger than GRN-20), the cap's spellings, 2.16, 2.25, 3.34; CC3 N7, N8, N9, N10, 1.19, 1.20, the rest of 1.22, A4 (the IP3 clock), the standing-wave statement's and FR-6's wording, G.1.
- **The same kind of place, named by no finding, left:** the Granularity file's K-X.8 and K-X.9 keep NEAREST's mathematics and their homes' states beside their pointers (CR3 passed them; CG3's test would not); the Collapse file's pointers that name "the home's state" (M-4, M-11, X-8, X-17, X-18, X-19 and others; CC3 passed them); the Granularity file's ten lines 9 and GRN-5 write the one unit out (s_q = s* = s = ħ), which AN-1 holds; the Geometry's X-h and the Granularity file's K-X.2 (with K-Q.6, K-C.4, K-F.4, K-I.4, K-G.3, K-E.3) each count "one unit, by the axiom" FIXED: one item counted in two files, not tabled in WHW; the Collapse file's "Using this file", item 6 (L549), and its general relativity list, item 6 (L660), write CB-INSIDE's inequality (CC3: kept by the template).
- **Labels a home lacks:** X-20 (the pairing's home) gives no label; K-M3.3 labelled the item UNTRACED. X-20 could take the label.
- **Rule 11's floor:** as handed to agents, rule 11 carries the floor of about 10 significant digits (RL-151); the axioms draft's sentence of rule 11 does not (CG3 Part 6, item 11).
- **The candidates' links** to the axioms and the sister files are relative to AX, where the files would stand if adopted; from `library\objects_candidate\` they do not resolve.
- **Adoption** of a candidate as v0.2 is a new file beside v0.1 in AX (never an edit in place); the controller's and, where it says so above, the author's.

---

## 11. What was read

THEORY_COMMON and its read-first list (PREMISE_RULE, PROOF_GATE, the Iron Man protocol, WORDS and the words of COMMON_RULES, the article template, GR_PROMPT); the brief's section of WAVE1_MESSAGES; SURVEY_B (sections 1 and 2 on the objects, sections 3 to 7); CG3, CR3, CC3 and C3O whole; WHW whole; ANCHORS_v0.2 rows AN-1, AN-2, AN-4, AN-5, AN-9, AN-10; the standing-wave axiom's file, lines 59 to 77; the principles v0.6, lines 69 to 76 and 144, and A3_AND_P0 v0.6, lines 3 to 5; the author's archive files msg_30, 55, 122, 865, 872, 874, 919, 920, 962, 992, 996, 1048, 1052, 1089, 1095, 1096, 1101, 1110, and RL-617 in DECISIONS.md. The three object files were not read whole: about 130 of their lines were read in full (every line an edit touches, and the lines the findings cite), the rest by script (headings, citations, counts). The v0.4, v0.5 and v0.6 core files were compared by script (a line diff and string searches). Roughly 400 KB read in all. Not read: `MERGE_ROUND_2026-12-02.md` (C3O section 10 and the three v0.3 reads were relied on for the earlier rounds), the object files' change-log sections, the v15 section. No Lean opened, nothing built, no web, no Codex.

---

## 12. Counts

**Findings of the four consistency files:**

| | Geometry (CG3) | Granularity (CR3) | Collapse (CC3) | Three objects (C3O) | All |
|---|---:|---:|---:|---:|---:|
| Closed by pointing | 16 (the 15 places of Part 3, and 5d) | 6 (TH-1 to TH-6) | 16 (N2, 3 b, and the 14 places of 3 d) | 1 (B-4, the same places as GEO-X-7 and TH-4) | **38** (and B-4) |
| Left with both texts, for the author | 0 | 2 (TH-7; TH-2's scale, after its pointer) | 1 (N1, at the Granularity file's K-M3.4) | 0 | **3** (questions 1 to 3) |
| Pointer references brought up to date | 2 (5e X-h, 5e D-18 and L920) | 3 (N-1, N-2, O-3) | 5 (N3, N4, N5, N6, the pointer part of 1.22) and the overlap's holder named (D-13 row) | — | 11 |
| Symbols rows added | 2 (5b, 5c) | 1 (N-3) | — | — | 3 |
| Citation findings | — | 1 (O-2) | — | — | 1 |
| Holder questions for the author | 1 (Part 6, 13) | — | 4 (1.3a, 1.3b, G.15 with 13, D-13's M-10) | — | questions 4 to 7 |
| Closed earlier or settled on file | 3 (Part 6: 2, 5, 7) | 1 (1.18) | 1 (G.16) | 11 (A-1 to A-3, A-5, A-6, A-7's Geometry side, B-1, B-2, B-3, B-5, §4) | |
| Left, not a holder or citation finding | 14 (5a, 5e L936, 5e GEO-T-6; Part 6: 3, 4, 6, 8, 9, 10, 11, 12, 14, 15, 16) | 11 (L-1 to L-4 as on file; O-1; the cap's spellings; 1.2/2.13; 2.16; 2.25; 3.34; D-13 note) | 13 (N7 to N10; 1.18; 1.19; 1.20; the rest of 1.22; 1.25; A4; the two wordings; G.1) | 3 (A-4, A-7's Collapse side, A-8) | 41 |
| With the author already (not asked again) | — | 3 (1.17; 2.6, with question 1; 2.36 with A-8) | 3 (ALERT C-A; ALERT C-B; COL-5's basis) | — | 6 |

Of the brief's 24 places where one item stood in two files: 23 closed by pointing, 1 left with both texts (TH-7). Of its 4 new differences: 3 closed (the symbols u and b; the overlap's holder), 1 left with both texts (N1).

**Citations of the axioms:** moved v0.5 → v0.6: **74** (the Geometry 13 written out and 14 through PR; the Granularity 31; the Collapse 16). Moved v0.4 → v0.6: **7**. Left: **17** (14 because v0.6 changed the cited text, 3 records or the v15 section's list); removed with the text of a pointer: 2.

**Constants, from the candidates' own Layer 3 tables** (recounted by script from each row's State column; pointer rows not counted):

| Object | Items | FIXED | NOT FIXED | FREE BY RESULT | Pointer rows |
|---|---:|---:|---:|---:|---:|
| Geometry | 91 | 35 | 51 | 5 | 6 |
| Granularity | 84 | 46 | 36 | 2 | 11 |
| Collapse | 77 | 37 | 38 | 2 | 13 |
| **All three** | **252** | **118** | **125** | **9** | **30** |

Before this round (v0.1): 255 items, 118 FIXED, 128 NOT FIXED, 9 FREE BY RESULT, 27 pointer rows; the three not-fixed rows that became pointers (K-X.1, K-1.7, K-M3.3) are counted at their homes (TRIP-DOMAIN, TM-5, X-20). Of the Geometry's 35 FIXED, 8 are fixed only by a Form's selection (UNTRACED) or by an UNTRACED reference, and 3 rest on UNTRACED premises (its own totals line, L636).
