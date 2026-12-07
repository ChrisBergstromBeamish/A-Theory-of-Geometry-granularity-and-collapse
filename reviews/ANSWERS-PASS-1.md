# ANSWERS-PASS-1 · the pass on the author's answers of 6 December 2026 and the afternoon's results: the register, ledgers version 7, CENTRAL_INSIGHTS_v0.8, the Collapse list, the author's page

**State:** DONE. Sunday 6 December 2026, 17:19 to 17:42 PST (times by `date`; the 2026 Laptop). Brief: `TR\specs\WAVE_PASS_BRIEF.md` whole, with the author's answers and the afternoon's results in place of a wave's documents; model: `TR\reviews\WAVE-PASS-8.md`. The author's ask (msg_1464): "make sure all our docs are updated with the status of the new proofs and (b) if we obtain new insights, let's add the insights and make sure the results flow and/or inform into the other proofs." No page, derivation, SPEC, FROZEN or Lean file was edited; no `lake build`; no sub-agents. Written:
- `TR\plan\OPEN_PROOFS_REGISTER.json` and `.md`, after copying each beside itself as `OPEN_PROOFS_REGISTER.before_answers1.json` and `.before_answers1.md`.
- `TR\library\LEDGER_COLLAPSE.md`, `LEDGER_GRANULARITY.md`, `LEDGER_GEOMETRY.md` and their `.json` (version 7), after copying each pair as `LEDGER_<OBJECT>.before_answers1.*`.
- `TR\library\CENTRAL_INSIGHTS_v0.8.md` (v0.7 copied whole; entries 74 to 83; the additions; the version and words paragraphs).
- `TR\library\COLLAPSE_LIST_FOR_THE_AUTHOR.md` and its reading copy `READING-COPIES\COLLAPSE_LEDGER_FOR_THE_AUTHOR.html` (light and dark), after copying each as `.before_answers1.md` / `.before_answers1.html`.
- `READING-COPIES\ANSWERS_1_INSIGHTS.html` (the author's page, light and dark).
- This file, and in `TR\reviews\ANSWERS-PASS-1_work\`: `register_a1.py` (every merge, column entry and judgment, with its source; it wrote the register), `ledgers_a1.py` (every placement with its reason; it wrote the ledgers), `insights_parts_a1.md` with `insights_a1.py`, `collapse_list_a1.py`, `author_page_a1.py`, `verify_a1.py`; readers `rowinfo.py`, `kw.py`; data `register_numbers.json`, `ledger_numbers.json`, `insights_numbers.json`, `collapse_list_numbers.json`; previews `collapse_list_preview.md`, `author_page_preview.html`.

Verified by script (`verify_a1.py`): the 872 earlier register rows keep key, statement, verdict, group, kind, state, missing and every earlier column, with members, waits and note as prefixes; each of collapse-odds-paths' 18 `OPEN_PROOFS.json` rows and card KR-3 sits in exactly one register row; no entry of the eleven new columns reads SETTLED; every earlier ledger row keeps statement, status and carrier as a prefix, and each of the page's 19 `OBJECT_PROPERTIES.json` rows sits on exactly one ledger row; v0.8 holds every line of v0.7 except the title and the table's note (both extended by addition); the Collapse list keeps every earlier line except the old start-here section (replaced; kept in `.before_answers1.md`), the group heading of part 1 and three "What waits on it" lines whose numbers grew (Q6, Q12, Q15). Word check of the pass's own prose: three hits, each "rule" inside a name (the document id `wf-born-rule`, twice, and "physics rule 8"); one word found in a ledger line was replaced before the final write.

## 1. The register

| | Before | After |
|---|---|---|
| Rows in | 1894 | 1913 (collapse-odds-paths 18; DERIVE-KEPT-READINGS card KR-3 1) |
| Distinct statements | 872 | 882 |
| OPEN | 698 | 708 |
| of which W / MATH / SOURCES / PHYS-DERIV | 216 / 109 / 76 / 6 | 216 / 114 / 76 / 6 |
| in groups waiting on a missing step | 291 | 296 |
| ALREADY / REDUNDANT / SPECIFIC / NOT NEEDED | 106 / 29 / 25 / 14 | unchanged |

**Merged:** COP01 into R028, COP02 R029, COP08 R031, COP10 R037, COP11 R044, COP12 R036, COP14 R026, COP15 R439, COP16 R328 (share_lt_share_iff; R328 keeps REDUNDANT). **New rows (10):** R873 AMOUNT-LOCAL (ODDS-FORM), R874 SUM-ONE-LEAVES-FREE, R875 SUBSET-SUMS-CONST, R876 PARTIAL-NO-RESCALE, R877 TRIP-ODDS-LIMIT (MATH; cards PO-2, PO-3, PO-6, PO-7), R878 PATH-SIZE (ODDS-FORM), R879 POINT4-READINGS (BETWEEN), R880 OPT-PLACE (OUTCOME), R881 TRIP-READING (TRIP-PHASE), R882 COHERENT-CARRIAGE (MATH; card KR-3, from the derivation, so the batch sees it).

**New columns.** `batch` (333 rows: the minimum-chain audit's verdict per list A to D, R499's ONE-LINE, the derivations' cards), `gate` (257 rows: W1, W2, P, CHECK-PROVE-ROW-50, R754's lifted hold), `after_answers1` (what these inputs did), `kind_after_answers1` (7 rows whose kind changed: R505, R692, R051, R439, R487, R608, R028), and the ten insight columns `after_common_factor` to `after_c2_word`. The verdict column does not follow the batch: its NOT NEEDED, DUPLICATE and SPECIFIC verdicts stand in `batch` for the project manager.

**`after_answers1`:** SETTLED 0, NARROWED 37, ADDED WORK 15, the rest UNCHANGED.
- By the answers and the derivations (25 NARROWED, 5 ADDED WORK): Q1/Q13 R028, R029, R030, R031, R033, R699 (+ R037); Q2 R051; Q3 R487, R105, R608, R460, R831, R872, R055 (+ R053, R803); Q4 R692, R132, R797, R787, R713; Q5 R505, R442, R628, R809 (+ R724, R102); Q7 R439, R099 (the step from his word to OCCUPY is this pass's reading, a candidate).
- By the batch's findings (12 NARROWED, 10 ADDED WORK): R262 (Mathlib has simultaneous Dirichlet), R272, R279 (the frozen Hopf-coordinate definitions), R276 (not on DT-3), R265, R501 (split), R428 (wider), R499 (ONE-LINE by V → C, GO), R572 (may be NOT NEEDED), R754 (hold lifted; re-gate), R573, R574 (PASS); R271 (GEN-PARSEVAL), R494, R447 (a hypothesis added), R545, R549 (general forms for the author, msg_1464), R190, R565, R217, R748, R263 (general forms, GO).
- Notes by addition: the 19 stale notes on collapse-minimum-step rows (R142 to R209, as MIN-CHAIN-BATCH-C lists them); R266, R281, R574 belong in ROOT-G (in `batch`).

## 2. The ledgers (version 7)

| Ledger | Rows | New | Widened by addition | Status after (by first word) |
|---|---|---|---|---|
| Collapse | 68 → 68 | none | 17: C01, C03, C04, C08, C10, C11, C12, C20, C21, C26, C27, C30, C31, C40, C41, C54, C68 | NOT YET UNDERSTOOD 35, DERIVED 16, JUST IS candidate 8, JUST IS 5, HINT 2, OBSERVED 1, DEFINITION 1 |
| Granularity | 54 → 57 | G55 (removes whole options), G56 (its self-interference), G57 (OPT-PLACE) | G10, G19 | NOT YET UNDERSTOOD 25, DERIVED 22, JUST IS candidate 6, JUST IS 2, HINT 2 |
| Geometry | 73 → 77 | Y74 (the local factor), Y75 (a clock along each path), Y76 (the size each path carries), Y77 (more space, more time along a crossing) | Y07, Y49 | NOT YET UNDERSTOOD 38, DERIVED 31, DEFINITION 3, JUST IS 2, HINT 2, JUST IS candidate 1 |

Status changes: C03 JUST IS candidate → OBSERVED (msg_1457; SOURCE-ROLLS-OCCUR); C08 both clauses JUST IS (registry 2.5); Y49 NOT YET UNDERSTOOD → DERIVED on named premises (msg_1458; DERIVE-NONNEG-STORES). C26 keeps its status word with the author's scoped word; C11, C12, C20, C41, C68 widened from the derivations; C21 gains R487, R831, R872; C40 gains R608; C54 gains R442. Placement of the 19 properties: 12 on Collapse rows by the same statement (C01, C03, C10, C12, C08, C26 ×2, C27, C11 ×4), 7 on new rows; reasons in `ledgers_a1.py`.

## 3. The insights (CENTRAL_INSIGHTS v0.8)

| No. | Insight | Status | NARROWED / ADDED WORK |
|---|---|---|---|
| 74 | Common factor after Granularity's removal exactly when the kept ratios are kept; whole options always (B1) | DERIVED | R031, R028, R878 |
| 75 | One step under Q1 and Q13: h = id (entry 2.1 on every cut, or FAMILY-RICH) with the per-event clause; the share is of the summed part | DERIVED on named premises + JUST IS candidate + NOT YET UNDERSTOOD | R028, R029, R030, R699, R033 |
| 76 | Point 4 along a crossing (D2) points at A4; curvature sets the factor's size, never its commonness; ALARM 1 | DERIVED + alarm | + R037 |
| 77 | D degrees of freedom, D whole readings; no fewer tell the waves apart | DERIVED (on ALL-TURNS, the Forms) | R487, R055; + R053 |
| 78 | What a collapse keeps in three senses; motion doubles the readings; V3; ħ spaces the whole readings | DERIVED | R487, R608; + R803 |
| 79 | Neutral tag turns exactly at Q = 0, B = 0; alarm moves to the tag's identification; L1 | DERIVED + NOT YET UNDERSTOOD | R608, R460, R831, R872, R105 |
| 80 | SEPARATE just is (2.5); it does not give the spectator identity | JUST IS + DERIVED | R051, R831, R872, R487 |
| 81 | No store negative; every binding a pair term; flipped antiparticle reading excluded; C-NN | DERIVED on named premises | R505, R442, R628, R809; + R724, R102 |
| 82 | Energy and momentum kept per single event: ROLLS-OCCUR anchored | OBSERVED (first-pass source) | R692, R132, R797, R787, R713, R699, R487 |
| 83 | C2 in the author's word, scoped; W1, W2 | his word + SPECIFIC + worked example | R439, R099 |

Lines added under insights 4, 6, 9, 13, 24, 28 with S1 (the batch's and the gate's totals, the page's Lean audit, the derivations' cards), 38, 50, 51 and 71. None SETTLED: each carrier holds its statement on named premises not yet traced, or the row waits on placement.

## 4. The Collapse list

Questions 1, 2, 3, 4, 5, 7 and 13 marked ANSWERED with his words (checked against the archive by script) and what each now rests on; 6, 12, 15 and 19 marked "changed after your answers". **Start here (the open ones, documents + register rows):** 1. Q6 outgoing wholes (16; R442 joins); 2. Q8 ISO, SYM and CONN (12); 3. Q9 the registration floor ε (9); 4. Q10 what the Collapse compares (9); 5. Q11 ATTACH and PERSISTENCE (7). Q15, the spectator identity, ties at 7 (3 register rows now, from 0) and stands sixth.

## 5. For the project manager

- SOURCE-ROLLS-OCCUR is a first pass with no independent check on file; everything here carries it as such.
- The page collapse-odds-paths has four PENDING links (its hand-back) and its four WRITE cards are not yet gated; KR-3 likewise.
- ONE-LINE cards held by their pages or derivations, not registered as rows: PO-1, PO-4, PO-5, PO-8, CF-1, CF-1v (collapse-odds-paths), KR-1, KR-2, NN-1 (⇐), NN-5 (on R628), NN-6.
- The ten new rows carry UNCHANGED in the 73 earlier insight columns (rows added by this pass; marked so in each cell).
- R099's narrowing rests on the pass's own reading (C2 with a region-valued option gives OCCUPY), called a candidate everywhere it appears.

## 6. No watering down; rule 8; premises

No result was written weaker than its carrier. Where a check narrowed a derivation's sentence, the narrowed sentence is carried and the correction named (CHECK-PATHS-ODDS C12, C15; CHECK-KEPT-READINGS C1, C5, C7, C8, C9; CHECK-NONNEG-STORES C4, C5, C14); every strengthening the checks give is carried too. ROLLS-OCCUR moved from an UNTRACED premise to an anchor (stronger); the per-event charge and baryon-number limits are the source's own statement of its reach. Rule 8: insight 81 names general relativity's premise that its source's energy is given its sign from outside the Geometry, with where it stops holding (DERIVE-NONNEG-STORES section 9); the other insights touch no premise of general relativity this pass could name. Premises reported, none of the pass's own: A3, A3.1, A3 item 5, registry 2.1, 2.2, 2.5, and the UNTRACED and IMPORT premises each entry names. Nothing here says whether any two internal spaces pair to zero.

## 7. Token use

About 210,000 tokens of the 400,000 budget (an estimate from the context in use at the end of the run).
