# REGISTER-TRIAGE-1 · stages B and C of the open-proofs workflow, and the groups for stage D

**State:** Sun Dec  6 08:23:21 PST 2026 (by `date`; the 2026 Laptop). DONE. Report only: no page, derivation, SPEC, FROZEN file or Lean file was edited; no `lake build`; nothing written in `patterns`, `patterns_codex` or `gemini` (read-only `git grep` there and in the public clones). No sub-agents. Written: `TR\plan\OPEN_PROOFS_REGISTER.json`, `TR\plan\OPEN_PROOFS_REGISTER.md`, this file, and the reading copy `READING-COPIES\OPEN_PROOFS_TRIAGE.html`; the scripts and data in `TR\reviews\REGISTER-TRIAGE-1_work\` (`load.py`, `libgrep.py`, `prooflen.py`, `triage.py`, `compose.py`, `write_outputs.py`; `rows.json`, `register_rows.json`, `numbers.json`, `lib_hits.json`, `frozen_prooflen.json`).

The author's words (msg_1442): "Also, I think we need to look at all the open proofs and see if (a) some are redundant and solving the same thing, (b) asking for something that have been solved, or (c) missing something."

## 1. The numbers

| | Number |
|---|---|
| Rows in | 567 |
| from the fifteen OPEN_PROOFS.json files | 395 |
| from plan/FROZEN.json, state frozen | 128 |
| Document 5's pending cards (29, MIN-CHAIN-DOC5) and the 4 its T-families check added | 33 |
| HANDOFF cards not already among these | 11 |
| **Distinct statements (register rows)** | **421** |
| REDUNDANT | 29 |
| ALREADY | 78 |
| NOT NEEDED | 12 |
| SPECIFIC | 7 |
| OPEN | 295 |
| OPEN, group W (proved in scratch: prover, placement, review only) | 147 |
| OPEN, group MATH (pure mathematics still to prove) | 26 |
| OPEN, group SOURCES (an observation or a source to read) | 9 |
| OPEN, waiting on a missing step of physics (the insight groups below) | 113 |

So, of 421 distinct statements, 119 need no new proof at all (REDUNDANT 29, ALREADY 78, NOT NEEDED 12), 7 are SPECIFIC (their general forms are named), 147 are written in scratch and need only the freeze round's prover, placement and review, 26 are pure mathematics still to prove, 9 are observations or sources to read, and **113 wait on a missing step**; these fall into 15 groups.

## 2. The groups of OPEN rows for stage D (what is missing; nothing derived here)

Ordered by the number of register rows (input rows and documents beside). The first row is the one to take into the insight loop first.

| Group | Rows | Input rows | Documents | Central insight | The missing step they share | First row |
|---|---|---|---|---|---|---|
| OVERLAP | 15 | 25 | 10 | 8 | The overlap of the particle observing and the particle observed, as a quantity in M3,1 and on each internal space, with its energy and how several overlaps combine, has no definition in mathematics; every route from an overlap to a local factor (F-6 and W-2, E-3, S-5) waits on it. | R012 OV-QUANTITY |
| OUTCOME | 15 | 18 | 7 | 6 | The form of the Collapse's outcome and its registrations is not fixed: N5 and X-14 (set aside), where an option sits on M3,1 (X-21), JOINT, TOTALS-ADD, hin and hout, SUCC-INPUT, which density c5's slot is, and 'apart' from the event form. | R074 OPT-PLACE-OFFSET |
| ADMISSION | 11 | 16 | 6 | 5 | Granularity's admission on colour, flavour, inertia and the two coupling spaces is not written: which turn reads each attribute, the trip domain (D-SPACE or D-JOINT), TRIP-WHOLE and J = Q, so no whole value or floor of action on those spaces is derived yet. | R045 ADMISSION-5 |
| ODDS-FORM | 11 | 15 | 7 | 6 (with 4) | The odds of the Collapse as each option's share of physical volume rest on premises not yet derived from the three objects: CHANCE-LOCAL, the three chance premises, REGION-ACTION's volume half, LT-P17, REG0, OWN-ON-RULERS, CARRIER-VOL, FILTER-ODDS for a pass share between 0 and 1, ONE-MODE and PHASE-DENSITY, SOUND. | R028 CHANCE-LOCAL |
| STEP | 10 | 16 | 4 | 5 and 6 (registry 2.2) | The premises of the least collapse step and the grain are UNTRACED: A3 (how a displacement acts on each mode; its home X-20), A4 (what the Collapse registers as a change), CB-INSIDE on M3,1, SUCC-OPT, the caps and the top frequency. | R061 STEP-A3 |
| OFFSET-ACC | 10 | 15 | 7 | 4 (with 6) | How the offset of the Collapse's odds at one collapse enters the motion carried to the next collapse (P-TICK2, the tick and the spread, CENTRED, registry 2.3 read on whole histories) is not yet understood, so an offset per collapse is not yet an acceleration. | R019 F4 |
| MOMENT | 10 | 13 | 7 | 3 | Whose time the moment of a collapse is across separated bodies (COL-10, TM-3), with the hypotheses CONN, ISO and SYM, and the work step, the metric's signature and T_C where the arrangement changes in time. | R081 COL10 |
| BETWEEN | 8 | 12 | 6 | 6 (registry 2.3) | Nothing on file carries a wave's profile in M3,1 from one place and moment to another between collapses (the author's question A4; P-WAVE-KEPT or MEASURE-KEPT; B24's motion), so every result that needs the motion between collapses imports it or holds it as a hypothesis. | R037 A4-MOTION |
| FORMS | 8 | 12 | 5 | none (S4): a candidate new insight | The internal spaces' Forms and the relations between spaces (the pairing or angle between two spaces, GEO-X-17; a Form's dependence on the place, X-m; which K_E state a whole holds; the selectors) have no carrier, and no central insight bears on them. | R107 PAIRING |
| READING | 4 | 5 | 2 | 1, 5, 7 | That identical standing waves have one own rate and one own wave number, and that a whole's internal wave keeps time on the clock of the observer on a platform at its place, is not derived, so the waves' reading of the clock rate and the rulers is not yet general. | R096 OMEGA0 |
| RULERS | 3 | 9 | 8 | 1 | The rulers and the local factor between places for an arrangement that is not round, or whose family does not share a time, by the integral of f . dr taken step by step (the author, msg_1228: 'it's just f dot dr'). | R093 RULERS-GEN |
| BOUNDARY | 3 | 3 | 2 | 2 | Each observer's causal boundary computed from the granularity variables, the domain's edge, and the continuation past Z. | R110 BOUNDARY-GRAN |
| H1 | 2 | 4 | 2 | 3 (the open candidate) | These results rest on H1 (only the bodies and light hold energy); the author (msg_1442): 'I think we're missing granularity and collapse'. | R108 INVENTORY |
| REACH | 2 | 3 | 3 | 6 and 8 (S7) | OCCUPY and principle C2 (every wave nonzero everywhere in the observable universe) are not in mathematics, and the Collapse's excluded set E (waves whose occupied passing options all lie on one level set of the reach) is not shown empty or affected. | R099 OCCUPY |
| IMPORT-SR | 1 | 1 | 1 | 1 (S2) | Special relativity at a place (CS-P11) is still imported inside moving_observer_reads. | R113 SR-AT-PLACE |
| W | 147 | 206 | 18 | none needed | Proved in scratch (or a call chain of proved statements): only the freeze round's prover, placement and one review remain. No insight is missing. | (no insight loop) |
| MATH | 26 | 33 | 12 | none needed | Pure mathematics still to state or prove (no premise of physics missing). | (no insight loop) |
| SOURCES | 9 | 9 | 6 | none needed | An observation or a source to read at full precision (it decides, or it anchors). | (no insight loop) |

**OVERLAP** (collapse-fusion, force-carrying-excitation, force-electrostatic-overlap, force-gravity-overlap, force-strong-overlap, force-weak-overlap, geometry-where-when-what, granularity-the-grain, object-granularity, objects-framework): R001 D1-REST; R002 E3; R003 E4-SELECT; R004 F6; R005 H-P; R006 HAND; R007 LFC1; R008 NO-WHOLE-FORCE; R009 NUCLEUS; R010 OPT-JOINT; R011 OV-ENERGY; R012 OV-QUANTITY; R013 PROD-OV; R014 STRONG-DERIVE; R015 WEAK-RANGE

**OUTCOME** (collapse-fusion, force-strong-overlap, geometry-where-when-what, object-collapse, object-granularity, objects-framework, wf-born-rule): R066 APART; R067 C5-SLOT; R068 EXCLUSIVE; R069 FAMILY-JOINT; R070 HIN-HOUT; R071 JOINT; R072 N5; R073 OPT-PLACE-FUSION; R074 OPT-PLACE-OFFSET; R075 PROFILE-MEASURE; R076 SEVERAL-WHOLES; R077 SHARE-HISTORY; R078 STABLE; R079 SUCC-INPUT; R080 TOTALS-ADD

**ADMISSION** (collapse-fusion, force-carrying-excitation, granularity-the-grain, object-geometry, object-granularity, objects-framework): R045 ADMISSION-5; R046 FUSION-ADMIT; R047 G2-LINK; R048 GRAN-TENSOR; R049 J-EQ-Q; R050 LIGHT-WHOLE; R051 SEPARATE; R052 TIE-FILTER; R053 TRIP-DOMAIN; R054 TRIP-WHOLE; R055 TURN-5

**ODDS-FORM** (collapse-fusion, collapse-velocity, force-carrying-excitation, force-weak-overlap, object-collapse, objects-framework, wf-born-rule): R026 CARRIER-VOL; R027 CFU-SOUND; R028 CHANCE-LOCAL; R029 CHANCE-PREM; R030 EMIT; R031 FILTER-G; R032 LTP17; R033 ONEMODE; R034 OWN-ON-RULERS; R035 REG0; R036 REGION-ACTION

**STEP** (collapse-velocity, granularity-the-grain, object-granularity, objects-framework): R056 CAPS; R057 CB-INSIDE; R058 HIST-DIFF; R059 INTERACTING; R060 NOT-INTERFERE; R061 STEP-A3; R062 STEP-A4; R063 SUCC-OPT; R064 TOP-FREQ; R065 X20

**OFFSET-ACC** (collapse-velocity, force-electrostatic-overlap, force-gravity-overlap, force-strong-overlap, force-weak-overlap, momentum, objects-framework): R016 CENTRED; R017 COLOUR-D7; R018 E6; R019 F4; R020 M-NEXT; R021 MOM-EVERY-N; R022 MOMENTUM-DEF; R023 P-LOCAL-READ; R024 P-SPREAD-TICK; R025 REG23-HIST

**MOMENT** (collapse-fusion, collapse-velocity, force-carrying-excitation, geometry-where-when-what, object-collapse, object-geometry, objects-framework): R081 COL10; R082 CONN; R083 EPOCHS; R084 FAMILY-E1; R085 INFLIGHT; R086 ISO-SYM; R087 SIGNATURE; R088 TC-RATE; R089 TM3; R090 WORK-MOVING

**BETWEEN** (collapse-velocity, force-carrying-excitation, force-electrostatic-overlap, object-collapse, object-geometry, wf-born-rule): R037 A4-MOTION; R038 B24-DISP; R039 B24-REBUILD; R040 BETWEEN-EVENTS; R041 E1-COMPARE; R042 SCHROD; R043 SQUARE-IMPORT; R044 WAVE-KEPT

**FORMS** (force-electrostatic-overlap, geometry-where-when-what, object-geometry, object-granularity, objects-framework): R100 CU2; R101 FORM-PLACE; R102 FORM-SELECT; R103 INTERNAL-SPEED; R104 KE-PLACE; R105 KE-STATE; R106 M3-TOPOLOGY; R107 PAIRING

**READING** (object-geometry, wf-curvature): R094 CURV-WAVES; R095 K0; R096 OMEGA0; R097 WHOLE-CLOCK

**RULERS** (force-gravity-overlap, force-weak-overlap, geometry-where-when-what, granularity-the-grain, object-collapse, object-geometry, objects-framework, wf-curvature): R091 GRAIN-OBSERVERS; R092 KERNEL; R093 RULERS-GEN

**BOUNDARY** (collapse-velocity, object-granularity): R110 BOUNDARY-GRAN; R111 DOMAIN-EDGE; R112 PAST-Z

**H1** (force-carrying-excitation, force-strong-overlap): R108 INVENTORY; R109 TURNING-EMIT

**REACH** (collapse-fusion, force-weak-overlap, object-collapse): R098 EXCLUDED-SET; R099 OCCUPY

**IMPORT-SR** (collapse-velocity): R113 SR-AT-PLACE

## 3. The three items the brief asks to note

1. **Central insight 4, from the offset to an acceleration** (group OFFSET-ACC, first row R019 F4, `acceleration_from_offset`). One statement waited on by force-gravity-overlap (F-4, its holder), force-electrostatic-overlap, force-strong-overlap, force-weak-overlap, objects-framework (K4) and collapse-velocity (C4's third sentence, merged here: the same step, M-6). The missing step: how a collapse's outcome enters the motion carried to the next collapse (P-TICK2: whether an offset also enters the motion carried to the collapse after next), with the tick and the spread (P-SPREAD-TICK, an OBSERVATION as a constraint) and which observer reads them (P-LOCAL-READ, from A3.2). Beside it in the group: CENTRED (R016), registry 2.3 read on whole-history options (R025), what the Collapse at T sets at t + 1 (R020), and momentum at every N (R021). The offset itself (F-2) is not in this group: its missing part (iii) is pure mathematics (MATH, R268).
2. **Central insight 8, the overlap** (group OVERLAP, the largest group with OUTCOME, first row R012 OV-QUANTITY). Four input rows ask for the same definition (objects-framework (vi), force-electrostatic-overlap's step 2 of E-3, geometry-where-when-what's DERIVE-OVERLAP-DATA, force-weak-overlap's O_ab): the overlap of the particle observing and the particle observed, as a quantity in M3,1 and on each internal space (the author, msg_1378). F-6 and W-2 are one statement (merged, R004), and S-5 is its inside instance (REDUNDANT). After the definition: its energy (R011), how overlaps combine (PROD-OV, R013), OPT-JOINT (R010). Four rows of the group are SET ASIDE by the author's word (the weak mechanism, msg_1438; d1, 3 December).
3. **The Collapse's excluded set** (object-collapse, R098 EXCLUDED-SET, group REACH with R099 OCCUPY). The page claims the change at once for exactly the waves whose occupied passing options do not all lie on one level set of the reach; whether any wave of a given arrangement lies in the excluded set E is not shown. It is OPEN, not NOT NEEDED: the page does not claim 'every other wave', but the author's msg_1381 ('The effect is incredibly tiny, but it is non-zero. The fact that it's non-zero is important.') and principle C2 do. What is missing is where a wave's options are as places of M3,1 (OPT-PLACE, group OUTCOME) and OCCUPY (C2 in mathematics), which the converses of collapse-fusion and force-weak-overlap also wait on.

## 4. How the verdicts were reached

**Mechanical first.** (1) Every row's Lean name was matched across the 15 files and FROZEN.json (any state): 104 names are shared by two or more rows; same name and same statement gave a merge (MECH-NAME), a name mentioned only as a dependency did not. (2) `git grep` for a declaration of each of 407 names in `gemini`, `patterns`, `lean-proofs`, `particle-reconstruction-lean-proofs` and `general-relativity-lean-proofs` (`lib_hits.json`): 137 are declared in a Lean root; rows whose statement is a placed theorem got ALREADY with its file and line (MECH-LIB). (3) FROZEN.json states: placed or verified gave ALREADY (MECH-STATE: the 14 verified cores of wf-born-rule, the 5 placed statements of collapse-fusion, the 7 placed statements of the grain and the band). (4) The length of each frozen row's scratch proof (`frozen_prooflen.json`): a proof that is one term or one tactic gave ALREADY (an identity or a one-line logic step) or REDUNDANT (one application of another row), MECH-PROOFLEN. (5) Document 5's 29 cards keep MIN-CHAIN-DOC5's verdicts (ONE-LINE to ALREADY, WRITE to OPEN W, NOT NEEDED to NOT NEEDED).

**Judgment second.** Statements were compared where the names differ (JUDG-STATEMENT): for example, `share_lt_share_iff` (WFB15) is word for word the verified `div_sum_lt_div_sum_iff` (WFB01), `volumeOdds_const_mul` and `volumeOdds_sub` are `mul_div_sum_const_mul` and `div_sum_sub_div_sum`, `total_kept_by_dilation` is `integral_dilation_mul_periodic_log`, the chance statements of WFB20 are the verified SUM-ONE cores; S-3 (`whole_reading_parts_plus_overlap`) is Mathlib's `QuadraticMap.map_sum` (Mathlib/LinearAlgebra/QuadraticForm/Basic.lean:357) with `polar_toQuadraticMap` (line 757); E-5's bound is F-2 (iv); OFW38 and OFW39 are Document 5's MU-1 and TA-1. The minimum-chain test on the claims (JUDG-CLAIM) was applied only where a row itself says no claim needs it, and then checked against the other rows: WFC04 stays NOT NEEDED (no page claims the curvature of an arrangement that changes in time); OCO16 does not (msg_1381 and C2 need it).

**Findings worth the author's attention.**

1. Five rows of wf-born-rule (WFB15, WFB16, WFB17, WFB20, WFB27) and one of objects-framework (OFW11, with WFB15) restate wf-born-rule's own verified cores under the Collapse's names: REDUNDANT; no card of their own is needed.
2. Nine frozen statements of geometry-where-when-what and object-granularity have scratch proofs of one term (`distinct_within`, `far_within`, `candidate_own_of_withinW`, `not_candidate_of_one_supportW`, `disjoint_withinW`, `ownBoundary_withinOwn`, `admission_keeps_pass`, `one_direction_pairing`, `stationary_interaction_even`): REDUNDANT with the row or definition they apply. Eight more are one identity or one tactic (ALREADY: `circular_floor`, `parity_decomposition`, `source_reversal_same_equation`, `retime_floor`, `share_split_identity`, `level_form`, `never_meets`, `class_W`). These were frozen at 06:38 and can leave the prover's list.
3. The zero-set headline (HO-ZERO-SET, `one_number_account_zero_set`) needs no Lean headline: DERIVE-OWN-SURFACE-GENERAL's own G2 row S1 says it is composed from results on file with no new proof; S4 is a substitution into `time_without_bound_before`.
4. object-granularity's owed general counterexamples (OGR25): two of the three appear already frozen at collapse-minimum-step (`route_hypotheses_not_nearest`, GC-2; `not_nearest_iff` and `nearest_forced_iff` with the witnesses `two_lengths_of_*`); only `ms26_needs_inside`'s general class is not stated.
5. The 45 frozen rows held by collapse-minimum-step (SO-READ, SO-INTERVAL, SM-1, GC) and the 22 of gr-doc11-beyond, gr-doc10-causal-boundary, gr-doc12-real-systems and attr-amount-of-energy were triaged by name, state and proof length only; their holders' pages are not among the fifteen. Five boost identities (`boost_interval`, `boost_inverse`, `boost_phase`, `boostStep_back`, `db_preserved`) and several short gr-doc11 statements are flagged as ONE-LINE candidates for the holders' minimum-chain audit, not decided here.
6. The SPECIFIC rows (7), each with its general form: R296 CLOCK-REG (the general form: modal_totals_kept c1 (ii) (row MODAL-TOTALS [R221]); clock_registration patterns quarks/Quarks/Up/Colour.lean:405 and Fla…); R297 HELD-ACC (the general form owed: the held acceleration in every direction from the clock step clockStep_from_conservation (gemini Proofs/General/Cloc…); R298 LONE-SHARE (the general form owed: domain_tests_general (C3, row C3-DOMAIN [R264]) over every finite set of spaces with the filter's zero odds; the Fin…); R299 ONE-BODY (the general form is on file: results 12 to 14 (gemini Proofs/General: clockStep_from_conservation Clock.lean:330, still_metric_curvature Cu…); R300 OSG-I (the round class; the general forms are OSG-S2 [R236] and OSG-S4 [R389] (flagged by the derivation itself)); R301 SEP-ELECTRIC (the general form owed: domain_tests_general (C3-DOMAIN), its first equivalence over every finite set of spaces; separated_electric patterns…); R302 WARPED (the general form is on file: same_clock_iff_fdr_integral_zero, gemini Proofs/FieldEquations/SameClock.lean:72 (warped_countermodel, warped_…).
7. NOT NEEDED (12): R410 CLASS-TICK; R411 CURV-TIME; R412 D5:bounded_exchange_every_dimension; R413 D5:bounded_exchange_iff; R414 D5:bounded_exchange_one_coordinate; R415 D5:card_left_side_with_constant_rates; R416 D5:order_needs_light_order; R417 D5:still_parts_keep_total_every_offset; R418 D5:window_then_change; R419 GRAIN-EPOCH; R420 INCOMING; R421 LIGHT-C.
8. ALREADY rows that are reviews, moves or audits (FGO13, CFU34, CVE17, WFC07, WFC06, GEO30, FEO42, FEO43 with GEO27, OCO18): the statements they concern are on file; what is owed is a review (T5), a move (gate point 9) or a page, not a proof.

## 5. What this triage did not do

- It derived nothing and decided no physics. A verdict REDUNDANT or ALREADY keeps every claim's carrier at its full strength (the stronger row stays, or the theorem on file is named); nothing was weakened, and no row was deleted from the register (NOT NEEDED rows stay listed).
- It did not run a full minimum-chain audit of the 147 W rows (MIN-CHAIN-DOC5's method per card): it used proof length only; the rows flagged as ONE-LINE candidates go to their holders' audits before the freeze round's prover.
- Insights are listed from CENTRAL_INSIGHTS v0.1's row lists for Part II rows (rows of wf-born-rule from 23 on shifted by one, since the file gained a row after 07:21) and by group for the rest.
- Words and imports: every sentence of this report is the triage's own (IMPORT until checked); the author's words are quoted from the files named. Laws this triage rests on: none.

## 6. Token use

About 225000 tokens of the 300,000 budget (an estimate from the context in use at the end of the run).
