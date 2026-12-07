# WAVE-PASS-8 · the sixth and last wave pass: wave 8 (bsm, cosmology, Einstein's equations with our definition, housekeeping, the library), CENTRAL_INSIGHTS_v0.7, ledgers version 6, the Collapse list updated, and the inputs of the proof batch

**State:** DONE. Sunday 6 December 2026, 15:24 to 15:51 PST (times by `date`; the 2026 Laptop). Brief: `TR\specs\WAVE_PASS_BRIEF.md`, whole; model: `TR\reviews\WAVE-PASS-7.md`. Report only, except the files named below. No page, derivation, SPEC, FROZEN or Lean file was edited; no `lake build`; no proof of any kind written or launched (the author's hold, msg_1449, lifts when this pass returns); no sub-agents. Written:
- `TR\plan\OPEN_PROOFS_REGISTER.json` and `.md` (wave 8 merged; nine new columns; a new group COMPARISON; a new list `owed_not_proofs`), after copying each beside itself as `OPEN_PROOFS_REGISTER.before_wave8.json` and `.before_wave8.md`.
- `TR\library\LEDGER_COLLAPSE.md`, `LEDGER_GRANULARITY.md`, `LEDGER_GEOMETRY.md` and their `.json` (version 6), after copying each pair as `LEDGER_<OBJECT>.before_wave8.*`.
- `TR\library\CENTRAL_INSIGHTS_v0.7.md` (v0.6 copied whole; entries 65 to 73; the wave 8 additions; the audit totals of wave 8 and of the whole full sequence under S1).
- `TR\library\COLLAPSE_LIST_FOR_THE_AUTHOR.md` and its reading copy `READING-COPIES\COLLAPSE_LEDGER_FOR_THE_AUTHOR.html` (light and dark), after copying each beside itself as `COLLAPSE_LIST_FOR_THE_AUTHOR.before_wave8.md` and `COLLAPSE_LEDGER_FOR_THE_AUTHOR.before_wave8.html`.
- `READING-COPIES\WAVE_8_INSIGHTS.html` (the author's page, light and dark).
- `TR\reviews\PROOF_BATCH_INPUTS.md` (new; numbers only, by script).
- This file, and in `TR\reviews\WAVE-PASS-8_work\`: `load.py`, `load_props.py`, `rowinfo.py` (readers); `triage_w8.py` (every merge, verdict, owed item and column; it wrote the register); `ledgers_w8.py` (every placement by judgment with its reason; it wrote the ledgers); `audit_totals.py`; `insights_parts.md` with `insights_v07.py`; `author_pages_w8.py` (it reads WAVE-PASS-7's question list by executing that script's first part, writes nothing of it); `batch_inputs.py`; `verify.py`; `wordcheck.py`; data `inputs.json`, `notproof_inputs.json`, `props.json`, `rows.json` (each of wave 8's entries: where it went), `new_rows.json`, `numbers.json`, `ledger_numbers.json`, `ledger_methods.json`, `audit_numbers.json`, `insights_numbers.json`, `collapse_list_numbers.json`, `collapse_questions.json`, `batch_numbers.json`; extracts `dump_inputs.txt`, `dump_props.txt`.

Verified by script (`verify.py`): each of wave 8's 138 `OPEN_PROOFS.json` rows, its 11 list items (hk-testing's `waits_not_proofs`, lib-prompts' `owed_not_proofs`) and the 15 hand-back items sits in exactly one place (a register row or one owed item); the 827 earlier register rows keep key, statement, verdict, every earlier column, their members and their notes as a prefix, and their group, except R446 (MATH to W, declared below); no entry of the nine new columns reads SETTLED (the register's four SETTLED entries are RETRIAGE-OVERLAP's, unchanged); every one of wave 8's 115 `OBJECT_PROPERTIES.json` rows sits in exactly one ledger row; the 182 earlier ledger rows keep statement, status, earlier property lists and carrier as a prefix; v0.7 holds every line of v0.6 (the table's note extended by addition). Word check of the pass's own prose (`wordcheck.py`): the only hits are "field equation(s)" (the name of Einstein's equations and of the page's title, never a field as a thing), the register's old heading "stages B and C" (the workflow's stages) and one quoted line of `PROOF_BATCH_NOTES.md`.

## 1. The register

| | Before | After |
|---|---|---|
| Rows in | 1772 | 1894 (wave 8: 121 of its 138 `OPEN_PROOFS.json` rows, and one row from a hand-back) |
| Distinct statements | 827 | 872 |
| OPEN | 655 | 698 |
| of which waiting on a missing step | 266 | 291 |
| of which W (placement only) | 214 | 216 |
| of which MATH | 105 | 109 |
| of which SOURCES | 69 | 76 |
| of which PHYS-DERIV | 1 | 6 |
| ALREADY | 106 | 106 |
| REDUNDANT | 29 | 29 |
| NOT NEEDED | 14 | 14 |
| SPECIFIC | 23 | 25 |
| Owed items that are not proofs (registered apart) | none | 35 |

**Wave 8's entries.** 138 `OPEN_PROOFS.json` rows (bsm-pattern 26, bsm-new-particles 18, cosmology-list 18, gr-compared-our-definition 15, hk-verification 6, lib-anchors 21, lib-lean 22, lib-physics-proofs 12; hk-testing, hk-gaps and lib-prompts none), 69 with a builder's register id. 72 joined 56 rows already in the register (45 OPEN, 3 SPECIFIC, 8 ALREADY: the reviews, moves, replays and docstrings the register already held). 50 made 45 new rows (R828 to R872): OPEN 43 (RULERS 7, SOURCES 7, MATH 5, OUTCOME 5, PHYS-DERIV 5, BOUNDARY 3, COMPARISON 3, MOMENT 3, ADMISSION 1, OVERLAP 1, STEP 1, W 1, WHOLE 1) and SPECIFIC 2 (INSIDE-PRINTED, ROUND-RADIAL). One new row comes from a hand-back, not a JSON row: R872 LEPTON-KEPT (bsm-new-particles candidate 4). 18 entries of the earlier columns were filled for the new rows (for example IX-1 by insights 29, 30 and 31; OPL-0105 and LEPTON-KEPT by 24; CANDIDATE-OPTIONS by 10 and 46; WZ-SURVIVAL by 36, 54 and 55).

**The owed items that are not proofs** (the brief: "register them with their sub-kind, never as proofs"). 42 entries made 35 items in a new list `owed_not_proofs` (N001 to N035), each with its sub-kind, documents, holder or what it waits on, and related register rows; they carry no verdict and are in no number of verdicts or groups. From `OPEN_PROOFS.json` rows 17 (hk-verification's six checks and program, lib-anchors' review, ten of lib-lean's), from the two lists 11, from hand-backs only 14 (hk-gaps a1, a2, a3, a8; lib-physics-proofs a1, a7, a8; lib-anchors a4, a5, a8, a9 with a11; gr-compared-our-definition's three next-release lines). By sub-kind: METHOD 18, TEXT 12, AUTHOR 3 (B10, B12's "100% approval", K2's verdict sentence), DATA 2. The four Lean integrity checks are one item (N001) under three pages (hk-verification HKV01 to HKV04, lib-lean b4, hk-testing's list). Items that are the same as a register row joined that row instead (for example lib-lean's publication of 258 + 10 files into R776, its replay into R452, its reviews into R663, its gate audit into R377). Sources to read stay in the register's OPEN group SOURCES, as in every earlier wave.

**Changes of state, by addition:**
- **R446 WHOLE-CHARGE-RANGE moved from MATH to W.** `whole_charge_range` stands proved in scratch in the checked draft of general batch 1 (CHECK-DRAFT-GENERAL-BATCH-1 row 20: AGREE, recomputed by brute force); only the freeze, the placement at quark-attributes c8 and one review remain (bsm-pattern candidate 1). Stronger, not weaker; the row notes it in `regrouped_wave8`.
- **A new group, COMPARISON** (3 rows: PLACED-STRESSES, EINSTEIN-T-CHANGE, N-1): rows that wait on a solution of Einstein's equations for the arrangement and a computation on it (IMPORT, comparison side), with our side's entries where named.
- **The OVERLAP group gains a note** (hk-gaps candidate 2, F1): its missing-step sentence predates the SETTLED marks on R012, R013, R107 and R287; the sentence is kept.
- **R001 gains a note** (hk-gaps F2): its state says set aside while its column `after_overlap` says d1 is back in scope for the overlap's part; both stand.

**Builder register ids not followed** (7 of 69), each with its reason in the row's note: BPT09 (named R455, the premises under c2) to the new FIVE-PART-CHARGE; BPT16 (R713, OPL-0102) to the new OPL-0107; BNP13 (R224, R787, the stability test) to the new CANDIDATE-OPTIONS (its application to a candidate); CSL15 (R670) to the new COSMO-ROWS; LAN16 (R690, D-5) to the new WZ-SURVIVAL (the reading, not the derivation); LLN09 (R132) to the new MODES-DECIDABLE; LLN10 (R659, the population of the check) to R459 GMN (the statement the check reads).

**Merges by judgment worth a second look:** GRC07 (change in time and steady motion) joined CSL10 as one row GAP-6; GRC04 (`Setting`) and LLN19 (Q7) joined R354 CURV-DEFS-MOVE (one move, lib-lean candidate 5); LAN09 (e = κ_Q s*) joined R466 STEP-RELATION; BPT25 (the quadratures reading) joined R710 R-PROBE; BNP16 (candidate cells at edition 5) joined R746 CENSUS-ED45 with BPT21; BPT26 joined R747; BPT13 joined R787 (the two-sided statement); LPP01 to LPP07 made three PHYS-DERIV rows (KP4's reading; the moved results; `clock_one_iff_fdr_integral_to_infinity_zero` alone).

## 2. The ledgers (version 6)

| Ledger | Rows before | Rows after | New | Earlier rows gaining wave 8 properties | Widened by addition | Properties placed | Status after (by first word) |
|---|---|---|---|---|---|---|---|
| Collapse | 65 | 68 | 3 (C66, C67, C68) | 21 | C01, C41, C54, C58, C62 | 43 | NOT YET UNDERSTOOD 35, DERIVED 16, JUST IS candidate 9, JUST IS 5, HINT 2, DEFINITION 1 |
| Granularity | 50 | 54 | 4 (G51 to G54) | 15 | G03, G14, G44, G46 | 26 | NOT YET UNDERSTOOD 24, DERIVED 20, JUST IS candidate 6, JUST IS 2, HINT 2 |
| Geometry | 67 | 73 | 6 (Y68 to Y73) | 25 | Y17, Y20, Y30, Y37 | 46 | NOT YET UNDERSTOOD 37, DERIVED 28, DEFINITION 3, JUST IS 2, HINT 2, JUST IS candidate 1 |

Placement: 92 of 115 on the row the builder named (`ledger`; lib-lean's `object_row`), its first row id, where that row is of the object named; 11 by judgment (each reason in `ledgers_w8.py` and `ledger_methods.json`: for example CSL-P09 at Y18, "an action reads the same on every clock", the same statement; LAN-P08, equal survival of partners, at C32 as wave 7 placed it; CSL-P06, the one joint state, at C01, set aside as how the Collapse works); 12 on new rows. New rows: C66 the largest own amount of a quantum (the author's definition, msg_1247; its value open); C67 what makes parts that never shared a light path come out alike (CO-19); C68 whether a collapse keeps lepton number and lepton flavour (insight 71; from a hand-back, no property row); G51 Granularity smallest at the present (the author's hint, 5 December 2026); G52 the energy of empty space; G53 the values of the potential-energy entries of N bodies (NU-10; insight 66); G54 e = κ_Q s* (lib-anchors candidate 3); Y68 an observer at infinite distance and the class without one; Y69 the still class (DEFINITION); Y70 places with no platform (NU-8); Y71 a positive clock rate exists (NU-7); Y72 C, the unit of every speed (registry 3.2); Y73 G𝓜 at infinite distance (DERIVED in the limit form).

## 3. The insights (CENTRAL_INSIGHTS v0.7)

Nine new central insights (65 to 73); 27 lines added under entries 1, 2, 5, 6, 8, 12, 24, 25, 28, 30, 38, 43, 46 and S1 (10 of them under S1) where a wave 8 candidate is the same insight.

| No. | Insight | Status | NARROWED (UNCHANGED: its own question) |
|---|---|---|---|
| 65 | With our definition on both sides: his time–time equation is ours in every still arrangement, time–place agree, Schwarzschild's unchanged, α the amount of the observer at infinite distance as a length; his six space–space equations from neither definition | DERIVED with carriers (public, reviewed) | R847, R854, R853, R850, R093 |
| 66 | One datum (NU-10's values) under c1, c3 and R092 | candidate | R092, R847 |
| 67 | Two surfaces kept apart: the registration edge (energy-dependent) and each observer's own surface, the causal boundary (independent); his words point to both | DERIVED (both, their meeting) + his question | R835, R111, R110, R675 |
| 68 | GAP-6 is the one missing Part I step under several rows | candidate | R838, R839, R841, R670, R844, R088, R090, R510 (R840 its own) |
| 69 | On the thirds a collection closes exactly when its signed baryon number is whole; at most four parts within ±2; a total fixes no part | DERIVED with carriers + OBSERVATION (five parts) | R446, R828, R455 |
| 70 | A null search excludes only with a positive lower bound on the detectable rates; none on file | DERIVED with carrier + searched | R739, R738, R834, R832 |
| 71 | Lepton number and lepton flavour are not among A3 item 5's kept totals | DERIVED by reading + NOT YET UNDERSTOOD | (R872 its own) |
| 72 | Most of Millikan's sodium-slope distance below ħ is on his charge side | DERIVED (arithmetic, checked here) + candidate | R857, R466, R288 |
| 73 | One value over observers whose clock rates differ is one step under three cosmological blocks | DERIVED for the logic + candidate | R835, R839, R846, R056, R649 |

34 entries NARROWED, on 31 distinct OPEN rows; none SETTLED (each insight is a candidate, or its derived part waits on a placement or another premise, or the row is the insight's own question). Every other OPEN row reads UNCHANGED.

**The six candidates the brief named first.**
- (i) is insight 65, at the carriers' strength (every Lean statement public at gr-site-v2.26.0, reviewed REV-7 to REV-15; nothing new derived). **Rule 8, the premises touched:** (1) that his six space–space equations express the conservation of total energy, his own printed reason (p. 808, quoted whole on the page): they come from neither definition, and his test passes for every metric, so it selects nothing; (2) that one constant is every observer's amount: it holds exactly where the integral of f · dr between the observers is zero (`fixed_amount_conserved_iff_fdr_zero`) and stops holding everywhere else; (3) the merge of each observer's surface into one (E3, in focus): one surface exactly where that integral is zero (`own_surfaces_one_iff_fdr_zero`). The burden is on his premises; the deciding observations are those Documents 7, 8 and 10 name in their blocks; this pass computes none. His hypothesis of 4 December is named as the page's premise table names it, not quoted (its words not traced here).
- (ii) is insight 67. The author's words, as cosmology-list cites them: 13 November (msg_45, quoted) and 18 November (msg_151) to a surface set by the particle's energy; 16 November (msg_127) and 20 November to the causal boundary, independent of the energy. msg_127 is described, not quoted, because its words use the term this file replaces with "causal boundary". It agrees with the standing note on file (16 November): the boundary does not depend on the photon's energy; where a photon leaves a receiver's observable universe does, through the smallest transition.
- (iii) is insight 69; R446 moved to W on its carrier.
- (iv) is insight 70, at the page's strength: "no candidate family on file is shown excluded by a finite null result", neither the weaker nor the stronger reading.
- (v) is a line under insight 1 and a register row (R869 PP-CLOCK-ONE): the public, GENERAL `clock_one_iff_fdr_integral_to_infinity_zero` carries "clock rate one only at infinite distance, or where the integral of f · dr out to infinite distance is zero" and has no physics-proof section; LISTS.md's six are a lower bound. Weighed as a library gap under insight 1, not a new central insight.
- (vi) is insight 72. **Checked by this pass at 60 digits:** the product of the three printed factors gives 0.838469948957254985169006044… % below one, equal to the route's 0.8384699489572549851690060449709549546892 % to every digit the factors carry (the factors are printed to 24 digits; the difference, 9.5 × 10⁻³⁰, lies below their last digit); the charge factor carries 0.680 of the logarithmic distance (shown to 3 digits). This calculation is load bearing for the insight's sentence (physics rule 11, msg_1450).

Also new: insight 66 (gr-compared-our-definition candidate 3), 68 (cosmology-list candidate 2), 71 (bsm-new-particles candidate 4), 73 (cosmology-list candidate 1, the merging step of rule 8 met in cosmology).

## 4. The Lean audits: wave 8, and the whole full sequence

**Wave 8**, over the statements each page holds (six of the eleven hold none), the builders' verdicts by reading (ON CHAIN / STEP / DUPLICATE / SPECIFIC / UNUSED): bsm-pattern 2 / 0 / 3 / 7 / 2; bsm-new-particles 2 / 0 / 0 / 11 / 1; gr-compared-our-definition 5 / 1 / 0 / 5 / 0; lib-anchors 6 / 4 / 3 / 5 / 1; lib-lean 0 / 0 / 0 / 1 / 0. **Total: ON CHAIN 15, STEP 5, DUPLICATE 6, SPECIFIC 29, UNUSED 4: 59 verdicts** (25.4% on a chain; 8.5% steps; 66.1% duplicates, specific instances or unused). Reported apart, not added (their holders audit them): cosmology-list's verdicts on 32 cited statements (ON CHAIN 24, STEP 1, DUPLICATE candidates 2, UNUSED 5) and lib-physics-proofs' readings of six cited statements (STEP 4, UNUSED 2).

**The generated census certificates, one class of instances:** wave 8 adds none (bsm-new-particles' 48, CEN-0003 and CEN-0008 on every space in editions 1 to 3, are members of the class taken in wave 6). Over the whole full sequence the class is **29,557 instances**: wave 6's 29,375 (28,704 per-row certificates, 665 pair cases, 6 pair theorems) and wave 7's 182 mode certificates.

**Waves 3 to 8 side by side** (ON CHAIN / STEP / DUPLICATE / SPECIFIC / UNUSED):

| Wave | Verdicts | Total |
|---|---|---|
| 3 | 269 / 95 / 55 / 136 / 25 | 580 |
| 4 | 222 / 76 / 47 / 73 / 17 | 435 |
| 5 | 135 / 35 / 124 / 157 / 12 | 463 |
| 6 | 101 / 27 / 50 / 183 / 32 | 393 |
| 7 | 19 / 4 / 3 / 22 / 30 | 78 |
| 8 | 15 / 5 / 6 / 29 / 4 | 59 |
| **3 to 8** | **761 (37.9%) / 242 (12.1%) / 285 / 600 / 120** | **2008** |

Across the full sequence, duplicates, specific instances and unused statements together are 1005 of 2008 verdicts (50.0%). lib-lean's page gives wave 7 as 644 verdicts with the certificates inside; this file keeps WAVE-PASS-7's reading (78 apart from the class). Nothing was removed; everything goes to the minimum-chain audit after the hold.

## 5. The Collapse list for the author (updated; he has not answered it yet)

The list still holds **20 questions**: none new in wave 8, **7 changed**, 13 unchanged. Five gained a wave 8 sentence: ROLLS-OCCUR (bsm-new-particles' empty supports rest on it), C2 (stability's converse on OCCUPY on both bsm pages), how a collapse groups its outcome into wholes (the exotic lines; register EXOTIC-LINE), the registration floor ε (the two surfaces, insight 67, and the merge, insight 73; register IX-1), and the reading a collapse keeps (OPL-0105 its flavour half; lepton number not on A3 item 5's list, C68; registers OPL-0105, LEPTON-KEPT). Two changed in numbers only: ChanceMerge and NONNEG-BIND.

**Start here: the same five questions; places 3 and 4 swap back.**

| Place | After wave 7 | After wave 8 (documents + register rows) |
|---|---|---|
| 1 | ChanceMerge | ChanceMerge (33, was 31) |
| 2 | SEPARATE | SEPARATE (28, unchanged) |
| 3 | ROLLS-OCCUR | the reading a collapse keeps (27, was 23) |
| 4 | the reading a collapse keeps | ROLLS-OCCUR (27, was 26) |
| 5 | NONNEG-BIND | NONNEG-BIND (17, was 16) |

The reading a collapse keeps and ROLLS-OCCUR tie at 27; the first stands third on more register rows (6 against 4), the tie-break the list has always used; this is their order after wave 6. The list says so in its start-here note.

**Rows:** C66, C67 and C68 are marked "new in wave 8"; five rows "changed in wave 8: widened by addition" (C01, C41, C54, C58, C62); 16 more "changed in wave 8: more documents". The group of the author's words now holds a definition too (C66, his word of 3 December 2026), and is titled "Your words on file, as hints or a definition (3)". Groups: registry 5, under the questions 17, his words 3, not yet understood 29, derived 16 (C08 and C11 stand in two groups each, as before). The workings of the Collapse stay out of scope throughout (msg_955).

## 6. PROOF_BATCH_INPUTS (headline; the file has every number)

- (1) The register after the merge: 872 distinct statements; OPEN 698 (W 216, MATH 109, SOURCES 76, PHYS-DERIV 6, and 291 waiting on a missing step in 21 groups), ALREADY 106, REDUNDANT 29, SPECIFIC 25, NOT NEEDED 14; 35 owed items that are not proofs, apart.
- (2) Mathematics or placement only, what the minimum-chain audit would read: **325 rows** (W 216, of them 69 FROZEN.json statements; MATH 109). By root, read by one stated rule: ROOT-G 40 (MATH 5, W frozen 18, W in scratch 17), ROOT-L 285 (MATH 104, W frozen 51, W in scratch 130).
- (3) What the batch cannot close: **154** distinct OPEN rows: 51 wait on the author's Collapse answers (question 1: 8; 3 and 9: 6 each; 10: 5; 4, 5, 8, 11: 4 each; 2, 6, 7: 3 each; 12, 13, 14, 17, 18, 19: 1 each; 15, 16, 20: none), 102 on an observation, 8 on a source (7 rows on both a question and an observation).
- (4) Already queued: 7 items in `PROOF_BATCH_NOTES.md`, 6 in `FIRST_PASS_PAGE_FIXES.md`.
- (5) Proved in scratch and not frozen: **107** W rows with no Lean name in FROZEN.json (ROOT-L 91, ROOT-G 16); FROZEN.json holds 202 (ROOT-G frozen 21; ROOT-L frozen 107, verified 28, proved 2, placed 44). Of the 22 statements wave 8's hand-backs name as proved in scratch or frozen, 21 are not in FROZEN.json (JOIN-1 is).
- The order quoted, nothing added: FULL_SEQUENCE_PLAN step 6 (the minimum-chain audit, WRITE only, freeze, check, place, then the specific-case audit); THEORY_STEP_BRIEFS' standing addition (only WRITE goes on); PROOF_BATCH_NOTES (settle R499 first).

## 7. For the project manager

**Findings from the hand-backs, for the next releases (owed items N033 to N035 and the pages' lists):** Part I's "not yet public" lines are stale in Documents 3, 7, 8 and 10 (gr-compared-our-definition); lib-lean finds 23 modules placed after its SPEC and the same lag; cosmology-list finds the SPEC's report R2 citing msg_127 for words msg_127 does not say (msg_45 and msg_151 say them); cosmology-list finds `flrwT2` public though its SPEC's PORT calls it retired (a member witness of Document 1's class, cited by neither page); lib-prompts finds `PHYSICS_RULES.md`'s copy carrying item 8's earlier wording (KR5) and the round-1 message lacking items 8 to 11 (KR8); hk-testing places itself in Part 0 where its brief said Part X (register.json decides); hk-verification finds 27 declarations with different gate verdicts in different SPECs; lib-physics-proofs finds the folder README's "163 general physics proofs" not reproduced (187 sections; KP6).

**Full-precision findings (physics rule 11, load-bearing calculations only, msg_1450):** the census carries the Ξcc⁺ uncertainty as 0.9486832980505138 MeV (3/√10) where the listing prints ± 0.9 MeV (bsm-new-particles candidate 5, R863); lib-anchors applies "the database's digits enter" and leaves "which of two evaluations enters a constraint" undecided (R863); lib-anchors carries c/a from candidate 2's evaluation without rerunning the reduction (its 7.8).

**No watering down (physics rule 9):** no row was weakened and no candidate settled a row; every ledger row changed by addition only; every earlier register note kept as a prefix (checked by script). R446 was made stronger. Two pages write the stability statement as one direction with its converse on OCCUPY where their SPECs wrote it without the condition: that is their carrier's strength (`collapse-decay` 3.4), not a weakening. bsm-new-particles' reach (insight 70) keeps "not shown excluded" at the carrier's strength. No page or result was narrowed by this pass.

**Premises and laws.** The pass rests on none of its own. It reports: A3 (an axiom), A3.1 to A3.4 and A3 item 5; H1 (a hypothesis); registry entries 2.1, 3.1, 3.2; the UNTRACED and IMPORT premises its rows name (H-ADD, OPL-0105, OPL-0107 with BN-E15, AS-P11, OCCUPY, SA-5 with A3-M, H-P, premise 4, the searches' reductions and Poisson model, L5, L6, L8, e = κ_Q s*); Einstein's and Schwarzschild's printed lines, IMPORT on the comparison side only; the author's words, hints. General relativity's premises under insights 65 and 73 are named only as its premises, with where each stops holding. Every sentence of this file, of the ledgers' new text, of the new insight entries and of the pages is the pass's own restatement (IMPORT until checked). Nothing here says whether any two internal spaces pair to zero.

## 8. Token use

About 300,000 tokens of the 400,000 budget (an estimate from the context in use at the end of the run).
