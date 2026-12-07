# BUILD-collapse-odds-paths · hand-back

**State:** DONE, Sunday 6 December 2026, started 16:33 PST, page built and checked by 17:09 PST, this file written from 17:10 PST (by `date`). First pass of a NEW document, on the author's msg_1453. Page: `docs\collapse-odds-paths\collapse-odds-paths.html` (built 6 December 2026, 17:09 PST). Every check is clean: the page's `check.py` PROBLEMS 0; `check_words.py` 0 in our own sentences; `check_numbers.py` APPROX 0, CHOICE 0, VALUE 0; `check_local_links.py` 0 problems; `check_quotes.py` 19 quotations, 0 not found; rendered in light and dark and looked at. Also written: `OPEN_PROOFS.json` (18 rows), `OBJECT_PROPERTIES.json` (19 rows), five cards in `TR\proof_cards\`. No Lean written, no build, no sub-agent, no file outside `docs\collapse-odds-paths\` and `proof_cards\` changed. Next: the PM stages the page and its links (four PENDING links below); the pre-proof gate on the four WRITE cards; the author's go.

**Brief:** BUILD_WAVE_1_MESSAGE (whole) with BUILD_COMMON_v2; the controller's message for this id. **Read** (about 3 000 lines, large files by headings and the parts named): both briefs; the SPEC whole; DERIVE-PATHS-ODDS whole (443 lines); CHECK-PATHS-ODDS whole; THEORY_COMMON whole; THEORY_STEP_BRIEFS T7 and its standing additions; SERIES_WAVE_1_MESSAGES' standing additions; PRE_PROOF_GATE whole; the author's msg_1446, 1450, 1452 to 1454, 1456, 1457, 1460, 1461 in the archive; registry v0.8 (2.1 to 2.5); SOURCE-ROLLS-OCCUR (head, S1, S2); DERIVE-C2 sections 0 to 9; DERIVE-C2-FDR sections 0 to 3; `object-collapse` SPEC (3.8, OC-1, lists); `Round2/ObjectCollapse.lean` (OC-1) and its frozen core; CENTRAL_INSIGHTS v0.7 (the table); the register rows named below; the Collapse ledger rows C02 to C19; the model build's tools and parts (`wf-born-rule`); the constants file (G, h, C).

---

## The title, and why it is that strong

*The Odds of the Collapse Are Each Passing Option's Share: When Granularity Removes Options With Every Path That Ends There, the Odds of Every Option Left Are Multiplied by One Common Factor, the Inverse of the Share Left, Whatever Size and Phase Each Path Carries; Where Removing Some Paths Into an Option That Stays Changes What Is There While Another Option Keeps All Its Paths, No Common Factor Holds; and Where Each Part's Action Is Its Physical Volume, the Share Is of Physical Volume and Rises With the Curvature*

The SPEC's working title gains the paths form because DERIVE-PATHS-ODDS and its check now carry the author's points 1 and 2 in the form of paths: B1 (the common factor for every size, phase, form of the amounts and measure, when whole options go with every path ending there) and B2 (no common factor for the whole class of partial removals, with or without cross terms, correction C1). GRAN-OUTCOME (DEFINITION, DERIVE-OPT 2.2) makes Granularity's filter B1's kind. The title does **not** say "All Possible Paths Gives Each Option Its Share": the step from the paths to each option's part (PART-SUM, the motion between collapses, A4) is not on file. Conditions under the title (in the claim box): the three chance premises; h = id (C5 on SUM-ONE, set aside, or FAMILY-RICH, UNTRACED, new; correction C12); ANCHOR-SUM (IMPORT with OBSERVED rows), ODDS-SHARE and AMOUNT-LOCAL (UNTRACED), GRAN-OUTCOME (DEFINITION); REGION-ACTION and P-WAVE-KEPT (UNTRACED); options at one moment (histories not carried).

## Each claim with its carriers (eight, 3.1 to 3.8)

| Claim | Carriers |
|---|---|
| 3.1 the odds add to one among what passes; a removed option has none | `zero_odds_of_merge`, `normalization_of_merge`, `positive_odds_iff` (held by `object-collapse`) |
| 3.2 one common factor 1/(1 − ρ); it is a kept ratio; adding to one does not give it | `odds_eq_share`, `odds_of_all`, `filteredBin`, `filtered_odds`; Theorem A by `div_sum_eq_div_sum_iff` (PO-1 one line); A2 PO-2 (to come); DERIVE-PATHS-ODDS 4.1; CHECK A-1, A-2 |
| 3.3 "double" exactly when ρ = 1/2; by number exactly when all equally likely | A1 one line; PO-3 (to come); DERIVE-PATHS-ODDS 4.1, 5.3; CHECK A-3 |
| 3.4 the paths: Theorem B, B1, B2, B3, B4; Granularity's filter of B1's kind; the trips | `div_sum_eq_div_sum_iff`; PO-4, PO-5 one line; PO-6, PO-7 (to come); `region_odds_agree_iff`, `anchor_member_not_onePart`, `tripAvg_of_int`, `norm_tripSum_le`, `tendsto_tripAvg`; DERIVE-PATHS-ODDS 4.2 to 4.4; corrections C1, C2, C5, C11, C12, C15 |
| 3.5 "equally": not yet understood; it does not decide the common factor; the deciding observations | S1 by `div_sum_eq_div_sum_iff`; DERIVE-PATHS-ODDS 3; corrections C3, C4, C17 |
| 3.6 curved space: D1 to D4, phases, ALARM 1 | `vol_split`, `odds_eq_share_of_physical_volume`, `share_lt_share_iff`, `odds_gt_flat_iff`, `volumeOdds_const_mul`, `bridge_between_two_places`; PO-8 one line; corrections C6 to C9 |
| 3.7 what the odds rest on: questions 13 and 1 now | `sumOneWaves_iff`, `chance_eq_share_of_sumOne`, `chance_eq_share`, `one_unit_outcome_is_placement`; corrections C10 to C14 |
| 3.8 a collapse changes every overlapping wave's odds unless the change is one common factor | `collapse_changes_overlapped_odds` (frozen row 33, placed), `volumeOdds_sub`, `held_volume_factor`, `bridge_between_two_places`; DERIVE-C2 R3; DERIVE-C2-FDR FDR-1 |

Every result is carried at CHECK-PATHS-ODDS's corrected strength, each correction cited by number on the page. **Places where the page says less than a source, with the reason:** two, both the check's own narrowings, said on the page (Appendix B): C12 (the filter clause follows from the per-event clause only with h = id) and C15 (the dark fringe is an observed drop, not an observed zero). Neither weakens a result of the mathematics; neither assumes a premise of general relativity. Nothing else is said less strongly than its carrier.

## The worked example (approved by name, msg_1461), in a box headed as the brief asks

- **W1:** a free two-route packet on M3,1 (k = 2, units σ and τ = 2πEσ²/(hC²)), computed exactly with sympy: norm exactly 1; |ψ|² > 0 everywhere except exactly the planes x = (n + ½)π/k of the slice t = 0 (isolated points in the x–t plane); |ψ|² at the centre 2e⁴/(π^(3/2)(1 + e⁴)) = 0.3527140608802711. W1b: with one route removed the zero place becomes positive (B3's extreme member). The free motion is IMPORT, for the example only.
- **W2:** A and B Gaussian waves (E = 1 × 10⁻¹³ J each, widths 1 nm, B's centre 10 nm from A's; B's two options at 9 nm and 11 nm, shares 1/2 each; A's centre shift 1 nm toward B), f from Lemma H's decaying solution on CS-P15's rulers in one grid with P13, w = 1/f, 160-digit arithmetic: B's odds at the nearer option change at once by ΔP₁ = 9.91108807792030 × 10⁻⁵² (between 9.91086533348093 and 9.91131082235967 × 10⁻⁵² over G's standard uncertainty); OC-1's cross product 3.96443523116812 × 10⁻⁵¹ ≠ 0. Tiny, positive, not zero. Premises UNTRACED and listed in the box.

## Owed items, each with its holder (`OPEN_PROOFS.json`, 18 rows)

COP01 per-event clause of CHANCE-LOCAL (R028; the Collapse's audit). COP02 h = id (R029; the author's word on SUM-ONE, or FAMILY-RICH). COP03 AMOUNT-LOCAL on the routes (an observation). COP04 PO-2, COP05 PO-3, COP06 PO-6, COP07 PO-7 (to come; cards; the pre-proof gate and the author's go). COP08 PO-H, the history form (R031; on hold). COP09 the size each path carries (an observation or a derived measure). COP10 all paths to each option's part (R037, A4, with the author). COP11 P-WAVE-KEPT or MEASURE-KEPT (R044, A4). COP12 REGION-ACTION's volume half (R036; `wf-born-rule`). COP13 ONE-SPEED, TIME-SAMPLE, EQUAL-DWELL. COP14 which waves a collapse reaches on the rods on file (R026; `object-collapse`'s derivation task). COP15 every wave nonzero everywhere, general (R439; the author). COP16 C1-G placement (`wf-born-rule`). COP17 OPT-PLACE (`object-granularity`). COP18 plain sums or averages for the trips (ALARM 1).

## The checks

`check.py` (adapted; its header says each change from the model): PROBLEMS 0; 94 Lean links to 20 names in 10 files, each opening its declaration at its release tag or in the index clone at origin/main; 64 document links to 14 addresses, four **PENDING** (in the theory repository, not yet in the index clone, to be staged: `docs/wf-born-rule/derive/DERIVE-PATHS-ODDS.md`, `docs/wf-born-rule/reviews/CHECK-PATHS-ODDS.md`, `docs/collapse-odds-paths/SPEC.md`, `docs/object-collapse/sources/SOURCE-ROLLS-OCCUR.md`); 107 ids unique; required ids present; 3.1 to 3.8 each with its hypotheses table and a "Carried by." line; one box only, the approved worked example; one message number (msg_1461, in that box's heading, as the brief asks: the model's check fails every message number, so this one is allowed by name and reported); no local path; the title matches; the worked example's numbers on the page are the program's. `check_words.py`: 0 in our own sentences (12 in Lean names). `check_numbers.py`: APPROX 0, CHOICE 0, VALUE 0 (214 numerals in the box, reported as TOY; 64 quoted). `check_local_links.py`: 0 problems. `check_quotes.py`: 19 quotations, all found in the archives. Renders (`reviews\BUILD-collapse-odds-paths_work\renders\`): the top, the block on established physics, Figures 1 and 2, 3.2, 3.4, 3.6, Sections 4 and 5, the worked example with Figure 3, Appendix C, light and dark; looked at; one overlap found and fixed (Figure 2's two titles).

## The Lean audit (by reading; no build)

Cited from other holders (28): ON CHAIN 20 (`odds_eq_share`, `odds_of_all`, `zero_odds_of_merge`, `normalization_of_merge`, `positive_odds_iff`, `filtered_odds`, `div_sum_eq_div_sum_iff`, `share_lt_share_iff`, `odds_gt_flat_iff`, `tendsto_tripAvg`, `collapse_changes_overlapped_odds`, `held_volume_factor`, `bridge_between_two_places`, `volumeOdds_const_mul`, `vol_split`, `chance_eq_share_of_sumOne`, `sumOneWaves_iff`, `anchor_member_not_onePart`, `odds_eq_share_of_physical_volume`, `volumeOdds_sub`); STEP 5 (`chance_eq_share`, `additive_unit_interval_linear`, `share_eq_share_iff` inside OC-1, `tripAvg_of_int`, `norm_tripSum_le` inside PO-7); DUPLICATE 3 (`rejected_odds_zero` by `zero_odds_of_merge`; `surviving_odds_sum_one` by `normalization_of_merge` with `zero_odds_of_merge`; `region_odds_agree_iff` by Theorem B, which holds every form; the first two are not cited on the page); SPECIFIC 0 cited (the SPECIFIC CurvedOdds statements and the headline are not cited); UNUSED 0. `one_unit_outcome_is_placement` is cited as a premise's carrier (exclusivity, on UNTRACED leaves), held by `object-collapse`: ON CHAIN for 3.7 (4), making 21 ON CHAIN of 29 if counted.
Held here, to come (11): WRITE 4 (PO-2, PO-3, PO-6, PO-7; cards in `TR\proof_cards\COP04_…` to `COP07_…`, gate reading GO each, PO-7 the one the audit may mark NOT NEEDED since GRAN-OUTCOME alone carries the title), ONE-LINE 6 (CF-1, CF-1v, PO-1, PO-4, PO-5, PO-8), HOLD 1 (PO-H; card `TR\proof_cards\R031_filtered_odds_histories.md`).

## Candidate insights (7)

1. **The author's doubling is FILTER-ODDS with a 0/1 pass, and it is CHANCE-LOCAL's filter clause read with h = id** (Theorem A; C10). DERIVED with carriers (3.2; B1). Settles nothing new; rows R028, R031 (0/1 part).
2. **R031's pass-share form is ODDS-SHARE at the event after the filter, with the pass share read as each option's kept fraction of its amount**: on ODDS-SHARE, P_R(o) = g_o q_o / Σ g q with g_o := q^R_o/q_o, which is FILTER-ODDS-G; the check's C11 and E-4 ("the odds as shares of the surviving amounts ... do [hold]") carry it. With cross terms g_o can exceed 1 (B3). Candidate (by reading); rows R031 (FWO12, CVE09).
3. **R031's history part with a 0/1 pass may be B4 with HIST-OPTIONS**: if each history is its own option, every removal of histories is a removal of whole options (B4), so B1 gives the common factor on ODDS-SHARE. Against it: the share the Collapse reads at an option is of the summed part (3.4, the dark fringe), so histories as options need the definition of a history's part. Candidate; row R031 (PO-H).
4. **h = id is the one step under the doubling, ChanceMerge and ChanceCertain** (C12, C13, C14): one premise (entry 2.1 on every cut, or FAMILY-RICH) under questions 1 and 13 together. Candidate; rows R028, R029.
5. **AMOUNT-LOCAL is needed only on the routes' side**: on the Collapse's side `filteredBin` keeps the passing parts by definition (C12). DERIVED (by reading); rows R028, R031.
6. **The author's point 4 points at A4**: "more time" is D2 on ONE-SPEED, which for a wave in general is the motion between collapses; TIME-SAMPLE and EQUAL-DWELL are readings. HINT (msg_1452); rows R037, R044.
7. **ONE-MODE may be ANCHOR-SUM read on a common mode** (the SPEC's insight 5, kept). Candidate; row R033.
Central insights cited, not restated: 3 (at once), 4 (higher curvature, likelier collapse), 6 (the Collapse), 8 (every particle overlaps every other).

## Object properties (`OBJECT_PROPERTIES.json`, 19 rows)

Collapse 10 (occurs; per event at the collapsing wave, now OBSERVED; only what passes; CHANCE-LOCAL per event, JUST IS candidate; h = id, not yet understood; the filter's form, DERIVED for 0/1 at one moment; keeps the passing parts, DEFINITION; changes every overlapped wave's odds, DERIVED as mathematics; the share other bodies leave, not yet understood; separately on each internal space, JUST IS 2.5). Granularity 3 (removes whole options, DERIVED from the types; its self-interference, DERIVED on UNTRACED premises; what an option is as a place, not yet understood). Geometry 6 (the local factor, DERIVED; every wave nonzero everywhere, JUST IS candidate on his word; a clock along each path, UNTRACED; the size each path carries, not yet understood; the motion between collapses, not yet understood; more space, more time along a crossing, DERIVED on ONE-SPEED).

## The proof change

| Row | Today, from what is on file |
|---|---|
| R026 CARRIER-VOL | UNCHANGED (W2 uses CS-P15 in one grid; it decides nothing about which factor the odds read) |
| R028 CHANCE-LOCAL | NARROWED: its filter clause, read as the doubling, follows for Granularity's filter from the per-event clause with h = id and GRAN-OUTCOME (on the routes, AMOUNT-LOCAL too); it now waits on the per-event clause (C12) |
| R029 CHANCE-PREM | NARROWED: ChanceCertain from one event keeping exactly one occupied option (C13); ChanceMerge waits on SUM-ONE (set aside) or FAMILY-RICH, with exclusivity (C14) |
| R031 FILTER-G | NARROWED: the 0/1 part at one moment carried, now with the paths under it for whole options (B1); the pass-share form is ODDS-SHARE after the filter (candidate insight 2); the history part on hold (PO-H) |
| R033 ONEMODE | UNCHANGED (candidate insight 7) |
| R035 REG0 | UNCHANGED |
| R036 REGION-ACTION | UNCHANGED (3.2 (i) does without it; it only reads the shares as physical volume) |
| R044 WAVE-KEPT | UNCHANGED (D1 holds under both; point 4 does not decide it) |
| R227 ODDS-RULERS | UNCHANGED |
| R324 ODDS-UMBRELLA | UNCHANGED (its member FCE02 narrowed as the SPEC said: the form without REGION-ACTION is one line, 3.2 (i)) |
| R439 C2-MATH | UNCHANGED (W1 is one member; the general statement is the author's) |

**In numbers:** SETTLED 0, NARROWED 3 (R028, R029, R031), UNCHANGED 8. The Collapse list: question 13 narrowed to the per-event clause (with h = id, and AMOUNT-LOCAL on the routes); question 1 said exactly (C14); question 7: W1 is the sample calculation the author asked for (an instance); question 4 is OBSERVED (SOURCE-ROLLS-OCCUR), cited at 3.1. The Collapse ledger (for its owner): C11 gains the paths line (B1, GRAN-OUTCOME); C12 reads "per-event clause: JUST IS candidate (msg_1447); filter clause DERIVED on named premises (B1; C12 of CHECK-PATHS-ODDS)".

## The premises the page uses, and whether Granularity or the Collapse could carry each (the author's ask of 6 December)

| Premise | Kind | Could Granularity or the Collapse carry it? |
|---|---|---|
| ChanceNonneg | DEFINITION | — |
| ChanceCertain / entry 2.1 per event | JUST IS (registry 2.1) | the Collapse (it occurs) |
| ChanceMerge | DERIVABLE (C5 on SUM-ONE) | the Collapse, with Granularity if FAMILY-RICH is Granularity's |
| Per-event clause of CHANCE-LOCAL | JUST IS candidate (msg_1447) | the Collapse (how the roll treats a share) |
| FAMILY-RICH | DERIVABLE candidate, new | Granularity (which families of shares are events) |
| ODDS-SHARE (h = id) | DERIVABLE (from the two above) | the Collapse |
| FILTER-LABELS / GRAN-OUTCOME | DEFINITION (DERIVE-OPT 2.2) | Granularity (already: its verdict removes outcomes) |
| ANCHOR-SUM, PAIRS-ONLY | IMPORT with OBSERVATION rows; OBSERVATION | the Geometry (the motion), the Collapse (the summed part) |
| The square (PAP1-13) | IMPORT | the Collapse (its odds read the action, Σ\|b\|², by definition: on the Collapse's side the square is the action's definition) |
| PART-SUM | DERIVABLE (A4) | the Geometry and the Collapse together |
| AMOUNT-LOCAL (ROUTE-INDEP, M20) | OBSERVATION decides (IMPORT parts) | the Collapse (what an option reads) |
| Law 18's second half | IMPORT part | the Collapse (one conversion from amounts to registrations) |
| DarkFringe, ROLLS-OCCUR | OBSERVATION | — |
| TRIP-PHASE, ROUTE-TURN, EXIST-READING, AVG-AMOUNT, EQUAL-TRIPS | DERIVABLE candidates | Granularity (TRIP-1) |
| PAP1-8 | DERIVABLE candidate | the Geometry |
| P-AA-SAMPLE / REGION-ACTION | DERIVABLE | the Collapse with the Geometry |
| P-WAVE-KEPT / MEASURE-KEPT | OBSERVATION decides (A4); MEASURE-KEPT IMPORT | the Geometry (the motion beside other bodies) |
| ONE-SPEED, TIME-SAMPLE, EQUAL-DWELL | DERIVABLE (A4) / candidates | the Geometry; TIME-SAMPLE the Collapse |
| OPT-PLACE | DERIVABLE (a definition owed) | Granularity |
| CS-P15 in one grid, CARRIER-VOL, P13, the centre shift | DERIVABLE (the rods; N5 set aside for the outcome) | the Geometry; the outcome's form the Collapse |
| The textbook's free motion (W1 only) | IMPORT | the Geometry (A4) |
| A3.2 | axiom | — |
| Registry 2.5 | JUST IS | the Collapse |

## Rebuilds

None: a new id, no earlier page, no approved prose of the author for it.

## For the author

You asked for the article on the Collapse's odds and how they come from a particle taking all paths. In plain words: when Granularity removes options, every option left keeps its own size, so its odds grow by one common factor, the inverse of the share left; your "double" is the case where the removed options held half the odds. This holds whatever size each path carries, so your wrinkle (does it take the paths equally?) does not touch it; it only matters if options are removed by their number. Where only some of the paths into an option that stays are removed, there is no common factor, and an option can even rise from zero. What is left to understand is your question 13, now narrowed: whether at every event the odds read only each option's share (and read it as the share itself). The worked example you approved is in the box of 7.2: a particle's wave on M3,1 that is zero only on a set with no interior, and a collapse of one wave changing another's odds at once by about 10⁻⁵¹, tiny and not zero. Nothing is asked here: questions 13, 1, 7 and A4 are already with you.

## Tokens used

About 260 000 (reading about 3 000 lines; writing the page parts, the tools, the JSON files, five cards and this file; two symbolic and one 160-digit computation).
