# BUILD-objects-framework: hand-back (build wave 2, Part IV)

**State:** DONE, Sunday 6 December 2026, built 07:31 to 07:57 PST (by `date`). The first-pass page `docs\objects-framework\objects-framework.html` is built from `SPEC.md`, `derive\DERIVE-T.md` (checked and corrected; its cards frozen) and the holders' files at their states today. Its `check.py` gives PROBLEMS 0; the project's word, number and link checks were run and every hit read (below); light and dark renders were made with headless Edge and looked at. `OPEN_PROOFS.json` written (41 rows). THEORY_COMMON read; GR_PROMPT.md read (the page uses A3.1 to A3.4, the clock rate, the bridge, every change at once, and general relativity's premise RS on the comparison side). No sub-agent; no `lake`; no SPEC, derivation, FROZEN file, Lean root, HANDOFF or FOR_CHRIS changed; nothing written outside `docs\objects-framework\` except scratch files in the session's scratchpad. Next: the project manager's review and publication; the Lean writer for the nine frozen statements.

## 1. The title, and why it is that strong

**Which Object Holds What, and How the Three Work Together: Every Item Tabled Has One Home; Granularity Removes Options, the Geometry Sets Each Remaining Option's Factors and Carries the Waves Between Collapses, and the Collapse Rolls Among What Is Left on Every Space, Each on Its Own, at One Moment for N Bodies at N Places, Keeping Every Conserved Total; the Offset of Its Odds' Centre Is the Force**

It is the SPEC's working title (F.1) with one change the derivation carries: the SPEC wrote "at once" with the condition "the moment shared by separated bodies is still to define (COL-10)"; DERIVE-T (D4, checked and corrected) now carries "at one moment for N bodies at N places": the conservation laws keep the account in a time exactly when the jumps at each moment add to zero (TC-2); on ISO each jump and its compensation share a moment of every such time; on ISO and CONN that time is unique up to relabeling (TC-3). Its conditions stand under it in the claim box, as part of the claim: "every item tabled" (doubles remain, H1 to H13); the odds on REGION-ACTION and the three chance premises (UNTRACED); A3.1 and A3.4 holding in at least one time (EXIST-T), ISO and CONN; which observers' moments these are is not named by the conservation laws, and the onset lags decide it; keeping is A3 applied, the outcome's form waiting on N5; the force's statement for every wave is F-2, to come. Nothing in the title is wider than its carriers; nothing is narrower than DERIVE-T as corrected.

## 2. Each claim, with its carriers

| Point | Claim on the page | Carrier, at its state |
|---|---|---|
| 3.1 | holder : 𝕀 → {GEO, GRN, COL, A3, SWA, AN, REG, SEC} on the items tabled; pointers | DEFINITION; `WHO_HOLDS_WHAT_v0.1.md` §§2, 7 (read), `CHECK-OBJ.md` §6 (read); the author's division (msg_1095, msg_1101, msg_1110, quoted, found in the archive) |
| 3.2 | the three layers; tallies; the approved line and table word for word | the v0.3 candidates' Layer 1 (read); tallies as the SPEC gives them from `FIX_LOG_2.md` §3; the approved text copied from the Geometry candidate's Layer 1 and `GEOMETRY_TERMS_EXPANDED_v0.1.md` |
| 3.3 to 3.6 | each object's items in mathematics; the files beside them | the candidates' Layer 1; c2 and c5 (FreezeGeoDefs, frozen 04:01 PST); DERIVE-OPT D-1 to D-10 and OPT-1 to OPT-3 (frozen 06:38 PST, held by `object-granularity`); `GR_PROMPT.md` §4 for A3; the registry; the bridge, clock step, `same_clock_iff_fdr_integral_zero` (public, reviewed); `moving_observer_reads` (public, review pending) |
| K1 | 𝒜_a ⊆ 𝒲_a; exists ⟺ J ∈ sℤ | `wave_exists_iff_wholeTurn`, `wholeTurn_iff` (public, v1.2.0) |
| K2 | rejected odds zero; positive odds ⟺ passes ∧ occupied; passing odds add to 1 | `zero_odds_of_merge`, `rejected_odds_zero`, `positive_odds_iff`, `surviving_odds_sum_one` (ROOT-L, not public; on the three chance premises) |
| K3 | one odds exactly when REGION-ACTION holds; share of physical volume; rises with w | `filtered_odds`, `c3_odds_eq_f1_odds_iff` (ROOT-L, review pending); `odds_eq_share_of_physical_volume`, `iso_on_local_rulers`, `odds_gt_flat_iff` (public, review pending); `wf-born-rule` C1, C2, C3 (scratch), C6 (frozen at `object-granularity`) |
| K4 | the offset Cov/E; which option: out of scope | `filtered_centre`, `filtered_mean` (ROOT-L); F-2 to come |
| K5 | each space on its own; every map reaches exactly the candidates | `dimension_replace_only`, `some_map_iff_candidate`, `some_block_map_iff_candidate` (ROOT-L) |
| K6 | every roll that occurs keeps every conserved total, from A3 | `collapse_keeps_of_conservation`, `faces_agree_of_conservation` (ROOT-L, on `Roll`); `mixed_every_whole_outcome_changes` (the general counterexample) |
| K7, 3.10 | the moment (DT-1 to DT-10) | DERIVE-T as corrected; CHECK-DERIVE-T; TC-1 to TC-4 with five companions, frozen 06:38 PST, held here (proved in the scratch, exit 0, three standard axioms); `at_once_from_energy`, `delayed_law_breaks_energy`, `delayed_law_breaks_momentum` (public, REV-11); `faller_split`, `free_amount_constant`, Theorem T's Lean (public) |
| K8 | phase turning keeps every share and modal total | `weightedTotal_phaseMap`, `all_totals_iff_shares` (ROOT-L, finite modes); `free_evolution_conserves`, `persistence`, `flavour_energy_const` (public, one space each); FE-1 to come |
| K9 | the minimum step and its pure-time case; NEAREST | `ms26`, `pure_time` (public at v1.2.0; `ms26` there in its earlier form with the spectral condition as hA5, in ROOT-L line 237 with that hypothesis restated as CB-INSIDE); `least_step` (ROOT-L); NEAREST (registry 2.2) |
| K10 | the Collapse at T sets the centre for t + 1 | `shiftHistory` (definition); `momentum` M-1 to M-6 to come |
| E1 to E4 | the premises of established physics, bridge, extension, burden, decides | SPEC's block (E1 to E3); DERIVE-T §14 as corrected (E4, physics item 8: RS, with corrections 19 to 21) |

**Where the page says less than its carrier: none.** DERIVE-T is condensed in 3.10, but every result keeps its class, its conditions and its strength as corrected; three items first left out in the drafting were put back before hand-back (DT-8's window and its hypotheses, DT-9's registration interval, DT-10 (g)). Its narrowings by the check (corrections 1, 2, 7, 13 and 14, 17, 20, 24) are carried at their corrected strength and listed on the page (7.2); they are the derivation's, told there, not this page's.

**Where the page goes beyond the SPEC, and why (not wider than a carrier):** the SPEC (written 4 December) says "Proves here: none" and "no Lean exists for this document"; since then D4 produced nine statements frozen with this document as holder (`plan\FROZEN.json`), so the header lists them (G8: N = 9 in four cards, all GENERAL, three general counterexamples; S = W = T = 0). 3.9 (i), (v), (vii) cite the holders' frozen work done since the SPEC (c5; DERIVE-OPT), each at its state.

## 3. Owed items, with their holders

- **Lean (to place or to come):** the nine frozen statements of TC-1 to TC-4 (this document; Codex, pure mathematics; then one review and a physics derivation each). FE-1 / `modal_totals_kept` (`object-geometry` c1; **not frozen**: the SPEC's "frozen now" is not borne out by `plan\FROZEN.json`, and `plan\PROOFS.json` has it "to state"). `wf-born-rule` C1, C2, C3 (scratch, to freeze). F-2 `odds_centre_offset_every_wave` and F-4 (`force-gravity-overlap`). `momentum` M-1 to M-6. OPT-1 to OPT-3 and D-1 to D-10 (frozen at `object-granularity`). c5 to the Lean root with `DecayOver.lean` (`object-geometry`).
- **Derivations:** REGION-ACTION (its volume half), the three chance premises, P-AA-ISO, P-WAVE-KEPT (SEC, COL-7; work at `wf-born-rule`, `object-granularity`); P-TICK2, P-SPREAD-TICK, P-LOCAL-READ (`force-gravity-overlap`, `object-collapse` D7); G2's link theorem (K1); G_a on five spaces (D3, Granularity through the space documents); GEO-X-17 and how it would be decided (`object-geometry` 3.6); the overlap's data (D-13; `geometry-where-when-what` 3.5 on internal spaces); TRIP-WHOLE's formal reading (REG); the top frequency (GRN-U); X-20's identification (COL); stability's clause D6 (COL-22); D5 the Collapse's compact line (to join A10); D8 the rulers for every arrangement by the integral of f · dr; NU-1 to NU-9 and CONN (`object-collapse` COL-10, TM-3; NU-6 the onset's size before any observation can be planned).
- **Holder tasks H1 to H13** (the doubles in the candidates): as the SPEC lists them, on the page in 7.5.
- **Software:** `check.py` of the SPEC's "For Codex" item 1 (homes, pointers, tallies of the three object files): still to write; the page's own `tools\check.py` checks the page, not the object files. W2 (the readme of the system) and W3 (FIELDS, OPERATORS, BRIDGE_INDEX to v0.6): to write.
- **With the author already:** B9, A10 (and A9, B7, B10 bearing on it). Nothing new is asked.

## 4. The checks

- `tools\check.py`: **PROBLEMS 0** (`BUILD-objects-framework_work\CHECKS_check.txt`): 30 public Lean links, each at a release tag with the named declaration at its line; 94 ids unique, 54 in-page links resolve, every required id present; no message number; word hits failed 0, with NOTEs read: "field(s)" in E1 (the premise in its own term, "here no field is a thing"), 2.8, 3.8, 4.8 (the point that no field is a thing) and Appendix A (an objection's words), and the first cell of the approved table's last row (word for word, listed for the author); no worked example or toy calculation; 30 quotations of the author found word for word in his archives (each quotation has its own "The author (" prefix); 57 local Lean names found at the lines the page prints (ROOT-L, the frozen cores, the working copies); Appendix C's ten texts equal the frozen core character for character, the nine hashes equal `FROZEN.json`'s `sha256_full`, and each row's state is "frozen"; `OPEN_PROOFS.json` 41 rows, every field present.
- `check_words.py`: 1 in our own sentences, the first cell of the approved table's last row (the author's approved text, kept and listed); 15 in Lean names, all the document id `wf-born-rule`; 1 in the author's quoted words.
- `check_numbers.py`: APPROX 0; CHOICE 38 and VALUE 23, each read: "three objects" and "one object" as names; quantifiers over every dimension, every two places, every body ("a change of one body acts on the others"); "one clock" for a reading at one site; SPECIFIC Lean named as SPECIFIC with its stub ("two bodies", "one body", "one arrangement"); version labels (v0.3, v0.6, v0.7) and line labels 0.1 to 0.10; h exact by the SI's definition; e = 1 as DT-2's member with the observer at infinite distance of the statement for every e; m = 1 inside a counterexample's witness. None is a chosen case carrying a result.
- `check_local_links.py`: 81 local and 30 web links, 0 problems (run again after this hand-back was written; the first run's one problem was this file, not yet written).
- Renders (`BUILD-objects-framework_work\renders\`, 32 files): the top, the header, the established-physics block, Pictures 1 to 6 (Picture 3 also held still), 3.1, 3.2, 3.7, 3.10, Section 5 and Appendix C, in light and dark, looked at. Fixed after looking: a stray "0" under a face that has a bar (Picture 1); arrows that crossed the item text (Picture 2, now drawn from each circle's edge); option circles of two sizes that gave away which options Granularity removes before that step (Picture 3, now one size).

## 5. Every premise the page uses, labelled, and whether Granularity or the Collapse could carry it

| Premise | Label | Granularity or the Collapse? |
|---|---|---|
| A3.1 to A3.4 | JUST IS: the core axiom A3 (the author's; registry 2.1 "the collapse obeys conservation") | the Collapse carries its application (K6, 3.10); the axiom itself is not derived from either |
| EXIST-T (A3 holds in at least one time) | JUST IS (A3's wording) | the Collapse: T_C, where its pairing gives one |
| J = n·s (the standing-wave axiom) | JUST IS (axiom); DERIVABLE candidate from the Geometry (G2's link theorem; the author: "which we can prove with geometry") | Granularity carries its use (K1) |
| TRIP-DOMAIN | OBSERVATION decides | Granularity |
| s* = ħ, C | OBSERVATION (anchors; registry 3.1, 3.2) | neither; the anchors |
| Registry 2.1, 2.3 | JUST IS (entries 2.1, 2.3) | the Collapse |
| NEAREST | JUST IS (registry 2.2) | Granularity (what passes) with the Collapse (which is taken) |
| TRIP-WHOLE | JUST IS (registry 2.2; formal reading UNTRACED) | Granularity |
| REGION-ACTION (its volume half) | DERIVABLE (not yet derived) | Granularity's packet action against the Geometry's physical volume; the Collapse's odds |
| ChanceMerge, ChanceNonneg, ChanceCertain | DERIVABLE (work at `wf-born-rule`) | the Collapse's odds with Granularity's whole values |
| P-AA-ISO, P-WAVE-KEPT | DERIVABLE | the Geometry (free evolution keeps the wave), the Collapse |
| P-TICK2, P-SPREAD-TICK, P-LOCAL-READ | DERIVABLE (P-TICK2 from registry 2.3 with A3.4; P-LOCAL-READ from A3.2) | the Collapse's tick; Granularity's tick size |
| SEPARATE; the choice in `Event`'s type | JUST IS candidate (registry 2.2) or DERIVABLE | the Collapse, on Granularity's whole-block test |
| COLLAPSE-FORM; `Roll` | set aside by the author's word (N5) | the Collapse |
| CB-INSIDE, MS A3, MS A4 | DERIVABLE | Granularity (GRN-20) with the Collapse's successive configurations (X-20) |
| Each Form's selection | DERIVABLE (selectors; an electric selector is sufficient, not unique) | the Geometry; Granularity's admission constrains it |
| The bridge; the clock step | DERIVABLE (derived from A3.1, A3.2) | neither needed |
| `faller_split`; `free_amount_constant` | DERIVABLE (derived; the first on special relativity at a place) | neither needed |
| Special relativity at a place | IMPORT (reduced on file to its anchors) | not on file; no statement here derives it from Granularity or the Collapse |
| A4 (dp/dT = F) | IMPORT | the Collapse route is to replace it (the offset, F-4; `momentum` M-5) |
| The moving work step (M-2) | DERIVABLE (UNTRACED for change in time) | the Geometry's clocks |
| H1, HOLD-P | a HYPOTHESIS tested both ways; OBSERVATION decides (clocked onsets; a calibrated absorber) | the Collapse (what holds energy after a change) |
| ISO, SYM | JUST IS candidate (which events the Collapse pairs is how it works, registry 2.1) or DERIVABLE where the pairing is known | the Collapse |
| CONN | JUST IS candidate (registry 2.3) or DERIVABLE (COL-13) | the Collapse |
| CB-T, strict form | DERIVABLE candidate (its non-strict form is derived) | the Collapse's moments |
| 𝔇; RS | IMPORT (general relativity's premises, comparison side; never premises here) | — |
| T-NAME (the free observers' time as the moment) | HINT; OBSERVATION decides (3.10 (viii) (f)) | the Collapse (COL-10) |
| The division into homes | the author's division (HINT); the table a DEFINITION | — |

## 6. Found while building (for the project manager)

1. FE-1 is "frozen now" in the SPEC (3.5's card and list (c)) but has no row in `plan\FROZEN.json`; `plan\PROOFS.json` has `modal_totals_kept` and `phase_evolution_keeps_summable_totals` "to state". The page and `OPEN_PROOFS.json` give it as to come.
2. The catalog's `--decl` lines for `dimension_replace_only` (364), `some_map_iff_candidate` (198) and `some_block_map_iff_candidate` (204) are their docstrings' first lines; the declarations are at 366, 199 and 207, which the page prints and the check verifies.
3. `force-gravity-overlap`'s page links lean-proofs at `blob/main` (25 links); the brief asks for release tags. Not changed here (another document).
4. Picture 2 draws only the main pointers; the full table is 3.1.

## 7. For the author

This page says who holds what among the Geometry, Granularity and the Collapse, and how the three work as one chain: Granularity takes faces off the die, the Geometry sizes the faces that are left by the wave and the curvature, the Collapse rolls, on every space at once, and keeps every total. New since you last saw this document's plan: the moment at which the Collapse acts on separated bodies is now derived as far as conservation reaches. The conservation laws ask that the jumps at each moment add to zero, which puts each change and its compensation at one moment wherever the pairing reaches; they do not say whose clocks show that moment, and three or more clocked sites can decide it without synchronizing anything. Nine Lean statements carry this and are frozen (three are general counterexamples). The first cell of the last row of your approved table of dimensions is kept as you approved it and listed. Nothing new is asked; B9 and A10 are still with you.

## 8. Tokens

As best I can tell: about 270 000 tokens read into context (the brief and its read-first files, the SPEC, DERIVE-T whole, parts of FROZEN.json, the table of homes, the three candidates' Layer 1, parts of FREEZE-GEO-DEFS and DERIVE-OPT, the model build's parts and tools, the renders) and about 75 000 tokens written (the page's parts, the tools, `OPEN_PROOFS.json`, this hand-back). No sub-agent.

## 9. Files

- The page: `docs\objects-framework\objects-framework.html` (built by `tools\build.py` from `parts\p00_head.html` to `p12_tail.html`).
- `docs\objects-framework\OPEN_PROOFS.json` (41 rows).
- `docs\objects-framework\tools\`: `build.py`, `check.py`, `render.py`, `pagetext.py`, `readme.txt`; `from_doc3\` (doc3's tools, copied unchanged).
- `docs\objects-framework\reviews\BUILD-objects-framework_work\`: `CHECKS_check.txt`, `CHECKS_words.txt`, `CHECKS_numbers.txt`, `CHECKS_links.txt`, `renders\`.
