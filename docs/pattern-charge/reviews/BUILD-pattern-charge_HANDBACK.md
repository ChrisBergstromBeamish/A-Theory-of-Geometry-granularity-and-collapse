# BUILD-pattern-charge · hand-back (wave 6, Part VII)

**State (Sun 6 Dec 2026, 13:57 PST, by `date`; started 13:27 PST).** DONE: the first-pass page `TR\docs\pattern-charge\pattern-charge.html` (about 159 KB), its parts (`parts\p00_head` to `p12_tail`), its tools (`tools\build.py`, `check.py`, `render.py`, `make_open_proofs.py`, `pagetext.py`, `readme.txt`), `OPEN_PROOFS.json` (16 rows), `OBJECT_PROPERTIES.json` (23 rows), the check outputs, the census tallies and the renders in `reviews\BUILD-pattern-charge_work\`. `check.py` PROBLEMS 0. Rendered in light and dark with headless Edge (16 blocks each) and looked at. Nothing derived new; no proof written (msg_1449); no Lean changed; no SPEC, derivation, FROZEN file, other document, HANDOFF or FOR_CHRIS edited; no build; no push; no sub-agents. THEORY_COMMON read; PROOF_GATE read; GR_PROMPT.md read (the page's block E3 touches the Einstein–Maxwell premise); PHYSICS_FRAMING read. NEXT (not mine): the wave's pass (register, ledgers, insights), the review of this page, the author's answer to P1.

Brief: `specs\BUILD_WAVE_1_MESSAGE.md` with `specs\BUILD_COMMON_v2.md`, and the message for this document (cite the hand-backs of `unify-electrostatics`, `quark-up`, `quark-down`, `quark-bottom`; never "mass"; nothing on the angle between internal spaces, msg_1446). Read: those two, THEORY_COMMON, T7 and the standing additions, the series' standing additions, the article template, BUILD-DOC11, PROOF_GATE (logic and gate), GR_PROMPT §1 to §4, PHYSICS_FRAMING; the SPEC whole; `pattern-overview`'s SPEC whole; `space-charge`'s hand-back and the text of its points 2.8 to 2.14 and 3.5, 3.8 to 3.11; the claim boxes of `attr-antiparticle` and `quark-attributes`; the Codex draft's register table and the statements of 12 of its theorems; CHECK-DRAFT-PATTERN-CHARGE sections 1, 2, 8 to 10 and its two addressed sections; CENTRAL_INSIGHTS v0.3 (the list and entries 9 to 13); the four named hand-backs' Candidate insights; the register's rows found by search; the three ledgers' entry lines; the census README (bases, electric, pairs); the published page's parts carried (about 40 KB of its 114 KB); the Lean heads cited (Images, Reconciliation, Reversal, E1 Targets, the public files at v1.2.0). FROZEN.json has no row of this document.

## 1. The title, and why it is that strong

"The Pattern in the Electric Charge Space (K_Q): Every Charge Reading of the 2026 Particle Census Passes the Space's Test, With No Alarm, and on the Standing-Wave Axiom Each Has a Wave; Most Passing Cells Rest on the Listing's Assignments; the Listed Wholes Sit Only at the Steps −2 to +2, Every Larger Step Having a Wave and No Listed Particle; the Listed Thirds Fail the Whole Test and Pass Only as Parts of a Whole; and the Census Fixes No Constant"

- "Every Charge Reading ... Passes the Space's Test, With No Alarm": the generated certificates (editions 1 to 3, 1,196 each: 1,195 admitted, 0 alarms, 1 no reading), read through `admitted_every_value` (`pattern-overview` 3.2); editions 4 and 5 carry edition 3's 22 electric columns unchanged (the check's comparison, and the census README).
- "on the Standing-Wave Axiom Each Has a Wave": a whole step has a returning wave (`electric_trips`; `turnImage_proof` with `whole_turn_charge`), a window holds a step, a share is a part of a whole's wave (`share_realization`). On the electric space the Lean is on file, so the title says it (unlike `pattern-overview`'s title, which covers spin too).
- "Most Passing Cells Rest on the Listing's Assignments": 901 of 1,195, counted from the census labels. Added to the SPEC's working title: it is what the census rests on, and leaving it out would let the title read as 1,195 measurements.
- "the Listed Wholes Sit Only at the Steps −2 to +2, Every Larger Step Having a Wave and No Listed Particle": the census tallied by program (no whole outside K); `turnImage_proof` (every step), `sectorsLeft_proof` (P = K).
- "the Listed Thirds Fail the Whole Test and Pass Only as Parts of a Whole": `fractional_roles`, unconditional on the test. The physical reading (a lone third has no wave) needs D-SPACE and stands in the claim box with that condition. An earlier draft of the title carried the D-SPACE condition on this clause; that was narrower than the carrier, and it was removed.
- "the Census Fixes No Constant": `q_ratio_rank` (public). Added to the SPEC's working title.
- The title is the author's to change.

## 2. Each claim with its carriers

| Point | Claim | Carriers (state) |
|---|---|---|
| 3.1 | R_Q(r): whole or share by the family flag, with each printed window | `CensusRow.electricReadings` (Lean root, a definition) |
| 3.2 | Admitted(whole q) ⟺ q ∈ ℤ ⟺ return multiplier 1 ⟺ the routes' wave exists; physical reading q ∈ Δℤ | `lattice_iff`, `electric_return`, `electric_trips` (root, reviewed once); `whole_turn_charge` (public, verified under stated premises) via `space-charge` 3.8; `fractional_roles` (listed instance) |
| 3.3 | Bands, limits, the unique step in a narrow band, 0 alone under one step; neutron, photon, neutrino instances | `charge_window`, `neutral_window`, `unique_sector_in_band`, `only_zero_under_one_step` (root) |
| 3.4 | Every share admitted; share bands; every share in [(J − I)/2, (J + I)/2] realized | `share_admitted`, `share_window` (root); `signed_shares`, `share_realization` (public); `share_in_unit_whole` (instance J = 1) |
| 3.5 | The census statement at K_Q (cited); the instances 1,195 · 0 · 1 with bases 8 · 247 · 25 · 901 · 2 · 12; the daughter sum on A3 item 5 | `pattern-overview`'s four theorems (root); the certificates (root, editions 1 to 3); `rowWaves`, `daughterCharge` (draft, checked) |
| 3.6 | The image is Δℤ, every step realized; Δℤ ∖ ΔP = Δ(ℤ ∖ P); P = K gives |m| ≥ 3 | `turnImage_proof` (root, review pending), `whole_turn_charge` (public), `Candidate` (def), `image` (draft); `sectorsLeft_proof`, `observedInImage_proof` (instances, review pending) |
| 3.7 | Pair test; self flag ⟹ q = 0; bounded sum ⟹ 0; reversal −q, fixed ⟹ 0; 663 of 665 | `charge_odd`, `fixed_charge`, `only_zero_under_one_step` (root); `pair`, `pairBound` (draft); `PairsEd3` (root, generated) |
| 3.8 | Zero rate ⟹ zero signal, every finite family; off Δℤ on D-SPACE: zero production and zero signal; charge alone leaves rate and energy free | `empty_signal` (public, verified); `emptySignal`, `fractionalSignal`, `chargeOnly`, `unmeasured` (draft, checked) |
| 3.9 | Every listed charge a ratio; register row zero; separate tests | `q_ratio_rank`, `q_separate_tests` (public, verified); `fits_shift` (`lib-anchors`', cited); `anchorTestDisjoint_proof` (root, review pending) |
| E1 to E3 | Standard Model assignments; CPT pairing; local charge balance in GR with Maxwell: bridge, extension, burden, decider | 3.2, 3.4, 3.6; 3.7; A3 item 5 and A3.4 (`gr-doc5-at-once`) |

Every number on the page was tallied by `build.py` from census edition 5 and `PairsEd3.lean` (written to `census_numbers.txt`): wholes 26 · 282 · 567 · 282 · 26 at −2 to +2 (1,183: 1,156 listed, 25 census-made, 2 search entries); twelve thirds; f₀(2330) with no charge; labels OBSERVED 9, OBSERVED via daughters 247, IMPORT 939, NOT-GIVEN 1; pairs 523 particle–antiparticle (by |q|: 211, 3, 3, 280, 26), 140 self-flagged (138 at 0, 2 at −1), 2 self-flagged with explicit partners; 663 pass, the two others μ⁻ and τ⁻. My recomputation of the pair verdicts from the census charges agrees with the Lean's on all 665.

**Where the page says less than its carrier:** none found. Every statement was set against its carrier: one claim-box line said "for every lo ≤ hi" where `charge_window` holds for all lo, hi (narrower), and one title clause carried D-SPACE where `fractional_roles` needs none; both were corrected before hand-back.

## 3. Departures from the SPEC, each for the controller or the author

1. **2.8's observational clause.** The SPEC's "every search on file found none in its window" does not agree with its sources (CHECK-DRAFT-PATTERN-CHARGE §1 and §2: nine S027 entries print nonzero events; Lee 2002's Table III names LaRue). The page carries the check's corrected text (C9) in 2.8, Figure F's caption, n1 and E1: Lee 2002 none between 0.15 e and 0.85 e among 1.7 × 10⁷ drops; nine nonzero entries, each at its own reduction (IMPORT); a confirmed separated fraction would select D-JOINT. The theory's clause stays at full strength (zero true rate on D-SPACE, `fractionalSignal`). The SPEC and OBSERVATIONS_v0.1's OC-6 ("The searches agree with the closing") still carry the old sentence: for the controller (C9's last two items).
2. **N = 0 kept, with one WRITE candidate named.** The draft adds 14 general statements; under msg_1449 none is placed. The page cites the draft where it is the only statement of a step and names `fractionalSignal` as the one candidate a claim needs and nothing placed carries (Section 5; OPEN_PROOFS row 1).
3. **The introduction is carried word for word, not brought up to today's files.** THEORY_COMMON §3's exception covers the electric charge introduction (`space-charge`'s); for the pattern page I read the SPEC's PORT (the abstract, the table, §8's summaries carried) and list every out-of-date sentence in 7.7 (L1 to L4, L7, L9 to L17; L5, L6, L8 are not carried). Whether the other introductions are brought up to date is the author's B8.
4. **P1 on its default.** The two yields leave the page (the sentences are written to `census_numbers.txt`, "left out of equation (5)'s paragraph"); 7.8 restates the question.
5. **Lee 2002's window.** The published page prints 0.18e to 0.82e; Lee's own text (as the check quotes it) says 0.15 e to 0.85 e. The page uses Lee's words in our sentences and lists the difference (L15) for reading at the source.

## 4. The audit of this document's Lean (by reading; nothing edited)

| Statement | Verdict | Reason |
|---|---|---|
| Images: `lattice_iff`, `electric_return`, `electric_trips`, `charge_window`, `neutral_window`, `unique_sector_in_band`, `only_zero_under_one_step`, `share_admitted`, `share_window` | ON CHAIN | 3.2, 3.3, 3.4, 3.7 |
| `Receivers.empty_signal` (held here for the series) | ON CHAIN | 3.8 |
| `Reversal.fixed_charge` | ON CHAIN | 3.7 (self flag; `charge_odd` cited, `attr-antiparticle` C1's) |
| `CensusRow.electricReadings` | ON CHAIN | 3.1 (a definition) |
| `share_in_unit_whole`, `complementary_circles` | SPECIFIC | J = 1, modes 1 and 2; general: `share_realization` (on file); the second not cited |
| `fractional_roles` | SPECIFIC | the four thirds; general: `lattice_iff` with `share_admitted`; kept as the listed instance |
| `Algebra.sector_rows` | SPECIFIC | m = −2 to 2; not cited |
| E1 `sectorsLeft_proof`, `observedInImage_proof` | SPECIFIC | P = K (census; frozen list); general: 3.6 (`turnImage_proof` + set difference; draft `image`) |
| E1 `extra217_proof` | DUPLICATE | `only_zero_under_one_step` |
| Generated certificates (1,196 × editions 1 to 3); `PairsEd3` (665); the 6 pair theorems | SPECIFIC (instances by observation) | general on file (3.5, 3.7); docstrings "Instance of" owed (a1) |
| Read-backs: PRL `row_counts`, `charges_known`, `charge_histograms`, `fractional_and_whole`, `conjugate_census`, `conjugate_values`, `all_paired_narrow`, `all_paired_wide`, `frozen_lines`, `row_25_is_Q123`; Coverage `counts_*` (×3); E1 `fracIds_proof`, `pairIds_proof` | SPECIFIC | observations, not claims; frozen-list ones stay with the published page |
| Arithmetic: E1 `extra52`, `extra57`, `extra200`, `extra204_215`, `extra227`, `extra414`; `q_separate_tests`; `anchorTestDisjoint_proof` | SPECIFIC | checks of observations (Section 7, 3.9) |
| Toy: `cmsYield_proof`, `leeCount_proof`, `lee_expectation` | SPECIFIC, UNUSED | P1's default; the last two carry rounded inputs (R2) |
| Draft `image`, `pair`, `emptySignal`, `fractionalSignal`, `daughterCharge`, `rowWaves`, `chargeOnly`, `unmeasured` | ON CHAIN | 3.6, 3.7, 3.8, 3.5, 2.10; all but `fractionalSignal` candidates for ONE-LINE (a substitution into placed statements) |
| Draft `routing`, `whole`, `windows`, `partWave`, `shareTests`, `physicalImage`, `certificate`, `pairBound`, `reversal`, `ratios` | DUPLICATE | of `electricReadings`; the Images tests; `share_realization`; `whole_turn_charge` with `turnImage_proof`; `pattern-overview`'s census theorems; `only_zero_under_one_step`; `charge_odd`/`fixed_charge`; `q_ratio_rank` |
| Draft `shares`, `inventory` | UNUSED | no claim needs a finite family of shares completed to a total, or the aggregate-to-row step |
| Draft `editions`, `positions`, `lithium`, `thirdRows`, `neutrals`, `pairedRows`, `precisionPairs`, `separateTests` | SPECIFIC | census instances and read-backs; general forms on file |

Numbers: ON CHAIN 20 (12 held in the Lean root or public, 8 in the draft); STEP 0; DUPLICATE 11 (1 + 10 in the draft); SPECIFIC 40 named statements (32 in the library, 8 in the draft) plus three generated classes (the certificates, the 665 pair cases, the 6 pair theorems); UNUSED 2 (draft), with the 3 toy statements also unused on P1's default.

## 5. Owed items, with holders (all in `OPEN_PROOFS.json`)

`fractionalSignal` (WRITE candidate, in the draft; the batch); `image`, `emptySignal`, `pairBound`, `daughterCharge` (ONE-LINE candidates; the batch's minimum-chain audit); `ratioBound` (C10; scratch not compiled; the batch); a1 docstrings (the Lean writer); a4 reviews of the E1 proofs; a6 three physics derivations; n1 TRIP-DOMAIN (R053; the axiom's file and an observation); n2 the antiparticle's wave (R460; an observation); n3 the admitted compositions (R455; `quark-attributes`, Granularity); n4 the rate of a given step (Part VIII); n5 a part's charge in a whole (R456; an observation through a forward map); the step relation (R466; `space-charge`); the axiom from the Geometry (R426; the axiom's file).

## 6. Every premise, labelled (DERIVABLE / JUST IS / OBSERVATION / IMPORT), with Granularity and the Collapse

| Premise | Kind | Granularity or Collapse? |
|---|---|---|
| The standing-wave axiom | DERIVABLE (R426); until then AXIOM | Granularity: its admissible waves are this test (G01, G02) |
| TURN-Q | DERIVABLE or OBSERVATION (R536) | Granularity with the Geometry (G10, READ-TURN) |
| D-SPACE / TRIP-DOMAIN | JUST IS candidate, or OBSERVATION decides (R053) | Granularity (G09) and the Collapse's domain (C09) |
| P5, q = κ_Q J_Q | DEFINITION (none needed) | no |
| QD2, e = q_p | DECISION (none needed) | no |
| The step relation Δ = κ_Q s | OBSERVATION (R466) | Granularity (whole steps) |
| s = ħ, one unit | JUST IS (registry 3.1); h exact (IMPORT, SI) | Granularity's unit (G03) |
| The Form P1 to P4, P6 | DERIVABLE or OBSERVATION decides (R102) | P6's finiteness could be Granularity's (G12) |
| A3 item 5 | JUST IS candidate (registry 2.1, the Collapse's part); AXIOM | the Collapse keeps every declared total (C02, DERIVED from A3) |
| ROLLS-OCCUR | JUST IS candidate | the Collapse (C03) |
| Daughters are complete wholes whose listed charge is their reading | JUST IS candidate (R661) | the Collapse groups its outcome into wholes (C54) |
| Census values on the own tag (8) and through daughters (247) | OBSERVATION | no |
| Attributions (25), assignments (901), search hypotheses (2) | IMPORT | no |
| Quark rows read as shares (family flag) | IMPORT | what a share is and what a tagging registers: the Collapse (C29), insight 10 |
| The listing's pairing | IMPORT | no |
| AS-P11 (not a hypothesis here) | OBSERVATION decides (R460) | the Geometry's reversal (Y38, Y40); the Collapse (annihilation) |
| The CPT pairing | IMPORT | no |
| Each search's exposure, response, count | IMPORT | the Collapse: what a detector registers (a forward map) |
| Each precision bound's reduction | IMPORT (readings OBSERVED) | no |
| Lithium +3 (AMS) | OBSERVATION; charge identification IMPORT | no |
| Census rows as constraints | HINT (msg_950) | not a premise of the mathematics |

Unreviewed laws and imports the results rest on: the selected Form, TURN-Q, the step relation (UNTRACED); D-SPACE (not yet understood); the listing's assignments, attributions, pairing (IMPORT, at their cells); the experiments' reductions (IMPORT). No formula of general relativity; nothing from the first paper.

## 7. Candidate insights

1. **The exclusion of separated fractions is Granularity's alone.** A kept total of zero allows every separated pair (q, −q) (ledger C45, DERIVED), so A3 item 5 does not exclude a separated pair of thirds; only the admission on D-SPACE does (3.8). So one confirmed separated fraction would decide TRIP-DOMAIN without touching the conservation axiom. Status: DERIVED (C45, `fractionalSignal`) + candidate (the reading). Rows: R053; this page's n1 row.
2. **The listed stop at ±2 is the arithmetic of three shares, on the listing's assignments.** All 52 census cells at |Q| = 2 are in the family "baryon" (tallied here); with shares of magnitude at most 2/3, a whole of at most three shares has |Q| ≤ 2 and a two-share whole |Q| ≤ 1. So n3 reduces to why wholes have two or three shares (R457 R-BN, ledger G16) together with H-ADD (R455), the same question as `quark-down`'s candidate 3. Status: candidate (arithmetic on IMPORT assignments). Rows: n3 (R455), R457.
3. **The daughter reading of 247 cells is DECAY-TOTALS with OUTGOING-WHOLES.** The parent's charge as the daughters' sum needs A3 item 5 with ROLLS-OCCUR (R132, by substitution) and the daughters as complete wholes (R661, C54); one derivation settles `daughterCharge`'s physics for every attribute the census reads through daughters. Status: candidate. Rows: the `daughterCharge` row; R132; R661.
4. **One placement serves the series.** `fractionalSignal` carries this page's 3.8, `pattern-overview` 3.8's zero-support clause (held here, S5) and Part VIII's fractional searches (`bsm-pattern`). Status: DERIVED (draft, checked). Rows: OPEN_PROOFS row 1; `pattern-overview` 3.8.
5. **18 of the draft's 28 statements can be retired by the minimum-chain audit** (10 DUPLICATE, 8 SPECIFIC), and of the 8 ON CHAIN all but `fractionalSignal` are one-line candidates. Status: DERIVED by reading. Rows: the draft rows of OPEN_PROOFS.
6. **A source sentence to correct, not an insight of physics:** OBSERVATIONS_v0.1's OC-6 "The searches agree with the closing" and the SPEC's 2.8 clause (C9). Status: DERIVED by the check's computation. Rows: none.
7. Already on file, cited, not new: central insights 5 (whole turns), 9 (the domain), 10 (what a share is: n5, the quark routing), 13 (a forward map selects: n2, n5); `quark-bottom` candidate 3 (R-PROBE, C29, behind n5).

## 8. Object properties

23 rows in `OBJECT_PROPERTIES.json`: the Collapse 10 (keeps every declared total, DERIVED; ROLLS-OCCUR, JUST IS candidate; groups its outcome into wholes, JUST IS candidate; a whole's charge changes only in a collapse, DERIVED; zero odds for a separated fraction, DERIVED on D-SPACE; SOUND, NOT YET UNDERSTOOD; a kept total does not keep each piece, DERIVED; what a tagging registers of a share, NOT YET UNDERSTOOD; the rate of a given step, NOT YET UNDERSTOOD; its workings out of scope, JUST IS), Granularity 8, the Geometry 5.

## 9. Checks

- `tools\check.py`: PROBLEMS 0. 7 public Lean links verified at release v1.2.0 by `git show`; 24 Lean-root citations at their lines; 9 draft citations at their lines; no placeholder; ids unique, 63 local links resolve; E1 to E3 in five labelled parts; FROZEN.json has no row of this document; no message number; points 3.1 to 3.9 each with its carrier; four figures with title and desc; 8 quotations of the author found word for word in his archives. Every word hit read: the 30 NOTEs are in the published page's carried prose (count, counted, counting, fields, travelling, incorrect: listed in 7.7, L7, L13, L17) or in the author's quoted words (fit; might); the 5 REPORTs are "confirm" of an experiment and "agree" of the check's verdicts, and "what agrees" in the block's framing line.
- `check_words.py`: 20 hits, all in carried prose (10) or in 7.7's quotation of it (10); none in our own sentences.
- `check_numbers.py`: APPROX 0; CHOICE 16 (observations such as "three pairs with charge observed", a negation "more than one frame", and carried prose); VALUE 47 (printed observations at their digits, exact fractions shown with their two-decimal display, m = 0 as the output of a statement).
- `check_local_links.py`: 63 local links, 24 web links, 0 problems.
- `check_L.py`: REGION 2, both the no-difference sentence itself; FORMULA 3 and OTHER 4 are the published page's section L, and L as the electric line's length in a hypothesis list.
- Render: `render.py`, 16 blocks in light and dark, all written; looked at Figures C to F (both themes; Figure D's legend and Figure E's labels redrawn after the first look), the top, the carried opening, 3.7, Section 5 and 7.7.

## For the author

**One short paragraph, plain words.** This page sets every charge in the 2026 particle census against the charge space's test. All 1,195 charges pass, none fails, and the page says plainly that 901 of them are the database's own assignments, so agreement there proves nothing; the real tests are the few measured values, the neutral windows and the particle–antiparticle pairs, and these pass too. Whole particles use only the steps −2 to +2; every larger step is allowed and empty in the list. The quarks' thirds pass only as parts of a whole. One correction to the specification: the searches for fractional charges are not all empty; nine listed entries report events, two of them later doubted on file, and the page now reads each at its own count. If each space's wave must close on its own, none of them can be a real separated fraction; if one were confirmed, it would show the waves close only together, the possibility you asked us to keep open.

**P1 (decision, restated in full).** The published page multiplies a hypothetical 1 fb cross section by the CMS exposure (5⟨aε⟩ events) and Lee's oil by the published limit (about 4.94 before selection), and says itself that this "does not reproduce the experiment's confidence procedure"; no result rests on either, and the second uses 6.022 × 10²³ for Avogadro's number (exact: 6.022 140 76 × 10²³) and carries the rounded 4.22. Under the proof gate these are toy calculations. Do they leave the document (the default, applied on this page), or stay in a box marked "TOY CALCULATION (not load bearing)", recomputed at full precision?
Searched: the SPEC's search ("toy calc|toy example|worked example|yield|expected (count|signal)|cross section", both archives: msg_1184, msg_1189, msg_1284, msg_1116; nothing on these yields). Catalog: searched "toy calculation of a search yield, expected number of events from a cross section times exposure"; nearest MSG:1189 (a toy calculation only to illustrate a general counterexample), the SPEC's own P1, MSG:1184. Nothing answers it.

**Reports (nothing to answer unless you disagree):** R1 to R4 of the SPEC stand as written there (the census as constraints; the rounded Avogadro number; the two self-flag alarms against the listing; "548 pairs" as checks in two lists). New: the search sentence corrected to the record (section 3, item 1); the title adds "Most Passing Cells Rest on the Listing's Assignments" and "the Census Fixes No Constant".

## For Codex (items that pass the division's test; none done here)

- Compile `reviews\check_draft_pattern_charge_scripts\Scratch_PatternCharge.lean` (Mathlib only) for `ratioBound` (C10).
- a1: regenerate the census certificates' docstrings as "Instance of …" (generators `gen_reconcile.py`, `gen_pairs.py`; no proof changes), with C11's wording.
- Read S066CHR's listing for its confidence level and population assumptions (C4), GHOSH 1992's events field against its note 4, and Lee 2002's printed window (0.15 to 0.85 against 0.18 to 0.82).

## Tokens

As best I can tell: about 0.3 million tokens read into context (files, Lean heads, census tallies, renders) and about 0.09 million written (parts, tools, JSON, this file); with the context re-read on every step, a few million processed in all. No sub-agents.
