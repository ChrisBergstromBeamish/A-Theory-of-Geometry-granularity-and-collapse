# BUILD-unify-strong · hand-back

**State:** DONE (first pass), Sunday 6 December 2026, 13:17 PST (by `date`; work from 12:45 PST). Wave 5, Part V. THEORY_COMMON read; PROOF_GATE read; PHYSICS_FRAMING read; GR_PROMPT.md: its headings and opening read only (the page states no step of general relativity; its E4 cites `force-strong-overlap` E4 for the one premise of general relativity it touches). The page `TR\docs\unify-strong\unify-strong.html` (210 KB, self-contained, light and dark) is built from `parts\` (p00 to p11 and four figures) by `tools\build.py`; `OPEN_PROOFS.json` (19 rows) and `OBJECT_PROPERTIES.json` (24 rows) written; checks run and read (section 4); rendered in light and dark (24 shots in `renders\`) and looked at. Nothing derived, nothing proved; no SPEC, derivation, other document, FROZEN file, Lean root, HANDOFF or FOR_CHRIS edited; no `lake`; no push; no sub-agents. Next: the wave pass (merge the two JSON files and the candidate insights); the page's one review (T8) and one edit round.

Files: `unify-strong.html`; `parts\` (p00_head, p01_top, p02_against, p03_s1, p04_s2, p05_s3, p06_s4, p07_s5, p08_s6, p09_s7, p10_appx, p11_tail; fig_wave, fig_lattice, fig_collide, fig_branches); `tools\` (build.py, check.py, check_quotes.py, render.py, pagetext.py, readme.txt; adapted from `docs\geometry-baryon-constraints\tools\`, whose own lineage is doc3's); `reviews\` (this file; CHECKS_check.txt, CHECKS_quotes.txt, CHECKS_words.txt, CHECKS_numbers.txt, CHECKS_local_links.txt, CHECKS_L.md); `renders\`.

## 1. The title, and why it is that strong

H1: the index entry, the author's words: **The complete quantum theory of the strong nuclear force.** Working title (under it):

*The Quantum Theory of the Strong Force from Geometry, Granularity and Collapse. Read as One Standing Wave Whose Quarks Are Shares, With Share Charges in Thirds, a Whole's Electric Reading Is Whole Exactly When Its Net Number of Shares Is a Multiple of Three; a Separated Share Whose Electric Reading Is Not Whole Is Not Among Granularity's Options on D-SPACE; on One Support No Offset Acts Between the Shares; No Observation on File Selects the Colour Form; and Which Colour Combinations Stand Alone, the Levels, the Collisions, the Range and the Number of Colour Exchanges Are Not Yet Understood*

- "Read as One Standing Wave Whose Quarks Are Shares": the hadron as one wave is the author's word adopted on file (QVET_1 SC-b4, msg_660), the shares are SHARES (UNTRACED, R456); "Read as" keeps that condition in the title.
- "With Share Charges in Thirds, … Whole Exactly When Its Net Number of Shares Is a Multiple of Three": `electric_thirds` (∀ u d, WholeTurn 1 ((2u − d)/3) ⟺ 3 ∣ u + d) with `net_count_integrality`; the thirds are SA-8's observed inputs, kept in the title.
- "a Separated Share Whose Electric Reading Is Not Whole Is Not Among Granularity's Options on D-SPACE": `separated_electric`; "on D-SPACE" kept (on D-JOINT `joint_support` allows a third whose opposite phase another space carries). Its odds form, zero odds, is card S-1 (to state; SPECIFIC, R298).
- "on One Support No Offset Acts Between the Shares": `centre_smul` (checked AGREE), frozen as `distinct_own`; ONE-SUPPORT (UNTRACED) is the title's own condition.
- "No Observation on File Selects the Colour Form": `select_form_colour` (placed, not public) with DERIVE-COLOUR-C6 Step 1 (checked), at `space-colour`.
- The not-yet-understood list: 3.3 (vi), 3.4, 3.5 (viii), 3.6, 3.7 (ii).

**Against the SPEC's Part B title (F.1), told under rule 9 (no result weakened):** (a) "Each Hadron Is One Standing Wave Whose Quarks Are Shares" became "Read as One Standing Wave Whose Quarks Are Shares": the SPEC's wording stated a HINT and an UNTRACED premise as a result; the reading is kept, its status named. (b) "Whole Charges Close Only in Threes" became the carrier's exact statement with its input. (c) "a Lone Share Has No Option to Stand Alone" became "a Separated Share Whose Electric Reading Is Not Whole Is Not Among Granularity's Options on D-SPACE": the SPEC's phrase was wider than its carrier (D-JOINT allows a separated third); `force-strong-overlap` made the same change. (d) Two clauses added from carriers newer than the SPEC (one support; the colour selector), and the stops named. The SPEC's own condition is kept: the title gains "and Its Levels, Collisions and Breakup Follow from the Collapse" only when B-3 and B-4 are derived.

## 2. Each claim with its carriers

| Claim (page) | Statement, at the carrier's strength | Carriers | Status |
|---|---|---|---|
| (a) / 3.1, cited | the offset formula; one support gives every share the whole's centre; zero odds outside the options; a separated fractional share fails on D-SPACE; zero free separation work of colour wholes prepared apart; the local factor not yet understood | F-2 (to state; `force-gravity-overlap`); `centre_smul` (scratch, checked), `distinct_own` (frozen); `positive_odds_iff`, `surviving_odds_sum_one`, `separated_electric` (not public); `free_separation_work`, `free_separation_closed` (public), `free_colour` (not public); S-1, S-5 at `force-strong-overlap` | held by `force-strong-overlap`, cited |
| (b) / 3.2 | the whole's reading = shares' readings + cross terms, every finite family; N equal shares; spin shares keep the whole's sectors; the 41-name residual as a check only | S-3 = Mathlib `QuadraticMap.map_sum` with `polar_toQuadraticMap` (register R403, ALREADY); `eps_add`, `complete_cancellation` (public), `spin_third` (not public) as instances; `spin_sectors` (not public); `wave_exists_iff_wholeTurn` (public); `classified_residual` (public, a check) | proved (S-3 by Mathlib) |
| (c) / 3.3 | electric whole ⟺ 3 ∣ u + d; the domain test for every finite set of spaces; each space's own test for a share r (r² times the whole's reading on the lattice); the colour closings; the colour Form sufficient, not unique; B-2's test as worded cannot select | `wholeTurn_iff` (public), `electric_thirds`, `net_count_integrality`, `lone_share_iff` (not public); `domain_tests_general` (scratch, `attr-standing-waves` C3); `seven_returns`, `joint_support` (not public), `electric_colour_joint_only`, `colour_line_sign` (public); `spin_action`, `scalar_branch`, `scaled_cycle`, `circle_candidates`, `flavour_candidate`, `colour_candidates`, `search_yield` (not public); `colour_closings`, `neutral_pair_closings`, `colour_J_power` (public); `select_form_colour` (placed); `space-colour` 3.13 Step 8 | proved; NYC-2 not yet understood |
| (d) / 3.5 | one particle or several apart; totals kept on A3 and ROLLS-OCCUR; stability ⟺ no separating option carries the totals (on OCCUPY); survival product; fusion as `collapse-fusion` carries it; a decay not a force | `one_or_several`, `collapse_keeps_of_conservation` (not public); `decay_totals_of_conservation`, `stable_iff_no_separating_option`, `survival_product` (scratch, `collapse-decay`); `collapse-fusion` 3.1 to 3.7 | proved; the size of each chance not yet understood |
| (e) / 3.7 | a symmetric wave under a uniform factor has no offset; no carrier needed; on C0 the three written exchange definitions never give eight | `no_overlap_no_force` (not public; SPECIFIC, general form R229 in scratch); F-9; `space-colour` 3.13 (DERIVE-COLOUR-C6 Steps 6, 7, checked) | proved; NYC-8 not yet understood |
| (f) / 3.4, 3.6, 3.8 | levels, range and strength: targets, stubs B-3, B-5; with no distance, no range (from 3.1 (ii)); the nucleus held by `force-weak-overlap` 7.3 | `centre_smul`; `distinct_own`; `force-weak-overlap` 7.3 | stubs; cited |

**Where the page says less than its carrier: none.** Differences from the SPEC, each at the carrier's strength today (for the next alignment pass): (1) B-2: the SPEC says "to derive"; today its selector is placed and `space-colour` found that B-2's test as worded cannot select a Form; the page states both. (2) S-3: the SPEC has it "to Codex, freeze now"; the register's verdict is ALREADY (Mathlib), and the page cites it so. (3) S-1 is SPECIFIC by the register (R298); the page says so and names its general form. (4) B-6: the SPEC says "stopped"; today, on C0, never eight under the three written definitions (stronger, carried at `space-colour`). (5) The SPEC's block E4 ("what a derivation of B.4 to B.6 must meet") is folded into 3.5 (viii), 3.7 (ii) and E3 part 5; the page's E4 is the premise of general relativity it touches (rule 8). **Told under rule 9 (not a weakening of any result):** DELTA-1's values (the SPEC's c/a = 3.05 ± 0.09 and 2.95 ± 0.12) are named but not printed: they were not read at their source in this build (rule 11: a value is read at its source). OC-6's and OC-39's numbers are printed as `OBSERVATIONS_v0.1.md` prints them; their primary sources were not read. II-sF's numbers are set aside by the author's word (d2) and not printed.

## 3. Owed items, each with its holder (all in `OPEN_PROOFS.json`, US01 to US19)

US01 B-2, the colour Form and NYC-2 (`space-colour` c6; FORWARD R486); US02 B-3 levels (this document; after A2); US03 B-4, each outcome's chance (this document, after `collapse-fusion`'s R046, R010, R033); US04 B-5, range and strength (this document; A2, A7, F-4, NYC-11); US05 B-6, the number of colour exchanges (this document; the definition, R491); US06 DT-4 and US07 DT-13 (this document, a6; X-g R436); US08 SHARES (R456, `quark-attributes`); US09 TRIP-DOMAIN (R053; EP-12); US10 C3 (R264, `attr-standing-waves`); US11 S-1 (R298, `force-strong-overlap`); US12 S-3 (R403, ALREADY); US13 S-5 / F-6 (R004); US14 D-1, D-2, D-6 (R132, `collapse-decay`); US15 R488; US16 R-BN (R457); US17 the constraints read at their sources (a8, this document); US18 R229 (`force-gravity-overlap`); US19 COLOUR-D7 (R017, `force-strong-overlap`). Rows: 4 to come (the stubs B-3 to B-6), 3 to come at other holders (S-1, S-3, S-5/F-6), 3 proved in scratch (C3, D-1/D-2/D-6, R229), 9 owed derivations or readings (B-2 among them). Not rows: the reviews of called Lean with none on file (each file's holder); this page's review and edit round.

## 4. Checks

- `tools\check.py`: **PROBLEMS 0** (87 public Lean links to 12 lines, each opening the named declaration in the v1.2.0 clone; 85 index-repository links to 21 files, all present; 130 ids unique, 46 in-page links resolve, every required id present; 101 local links; E1 to E4 with the five bridge-first parts, part 1 IMPORT, part 3 naming a carrier; a hypotheses table in each of 3.1 to 3.8; no message number on the page or in the two JSON files; the words of the brief: none in our own sentences (left out: Appendix C's Lean text, code, the author's quoted words); the JSON files carry every field). Reported, read: "GeV/c" (a unit at its source); "AGREE" twice (a check's verdict); "constituents" (the premise of E2, comparison side).
- `check_quotes.py`: the author's quotations, **30 of 30 found** in his archives; 7 file phrases found on the page and in their files (the index title in `register.json`; central result 10's sentence and "can't stand alone" in the principles v0.6; "None needed" in `FIELDS.md`; the "common colour response" in `space-colour.html`; two phrases of the SPEC).
- `check_words.py`: 3 hits, all inside Appendix C's copied Lean text (`y.count`, `ev.count`) and 1 Lean name (`wf-born-rule`, code); none in our own sentences.
- `check_numbers.py`: APPROX 0, CHOICE 45, VALUE 14, read one by one: "one particle" is the author's unit "inside one particle" (every particle) or one half of the exhaustive "one particle or several apart"; "every two observers" a universal quantifier; "three objects", "nine internal dimensions", "one real value" the theory's definitions and the approved Form; "two shares' centres" a pairwise statement for every two; "one pair of charges read at two encounter energies" NYC-11's test, an observation; VALUE hits are observation values as printed (0.15 e, 0.85 e, 0.1432 mb), the common specific case r = 1/3, and Lean text. None picks a case for a result.
- `check_local_links.py`: 147 local, 87 web (not fetched), 0 problems. `check_L.py`: 0 REGION, 5 OTHER, all the variable L of the flavour statement in Appendix C (not the region L).
- Renders: 24 shots (light and dark: top, the block, four figures, 3.3, 3.5, Sections 4 and 5, 7.4, Appendix C), looked at. Fixes after looking: Picture 1's whole wave was redrawn as the exact sum of the three drawn shares; Picture 3's boxes no longer fade with the animation (only the overlap lens and the two wholes move); Picture 4's label moved off the ellipse; 3.3 (iv)'s five links "its statement" now name the target.
- Every statement against its carrier: line by line while writing (section 2); the Lean statements printed in Appendix C are copied from their files by the build, which also checked that each public statement is the same in the patterns root (no drift).

## 5. The Lean audit (BUILD_COMMON_v2, addition 1), by reading

This document holds no Lean statement (its cards: B-2 held at `space-colour` c6; B-3 to B-6 stubs). The 40 theorems it cites, each read for its use on this page: **ON CHAIN 24, SPECIFIC 11, DUPLICATE 4, STEP 1, UNUSED 0** (and 14 target definitions printed beside the CONFINE-1 theorems). The table is on the page (5.3); in short:

| Point | Lean | Where | Status | Verdict |
|---|---|---|---|---|
| 3.1 | `positive_odds_iff` | CFO/DefinedOptions.lean:216 | PROVED, NOT PUBLIC | ON CHAIN |
| 3.1 | `surviving_odds_sum_one` | CFO/DefinedOptions.lean:221 | PROVED, NOT PUBLIC | ON CHAIN |
| 3.1 | `separated_electric` | Confinement.lean:94 | PROVED, NOT PUBLIC | SPECIFIC (Fin 7, thirds, s = 1); general: `domain_tests_general` |
| 3.1 | `centre_smul` | GWW derive DeriveApart.lean:128 | PROVED IN SCRATCH | ON CHAIN |
| 3.1 | `distinct_own` | freeze_cores/Round3_ApartCore.lean:91 | FROZEN | ON CHAIN (distance branch) |
| 3.1 | `free_colour` | forces/ElectricDistance.lean:470 | PROVED, NOT PUBLIC | DUPLICATE (`free_separation_work`) |
| 3.1 | `free_separation_work` | Up/Colour.lean:438 | PUBLIC | ON CHAIN |
| 3.1 | `free_separation_closed` | Up/Colour.lean:1435 | PUBLIC | DUPLICATE (`free_separation_work`) |
| 3.2 | `wave_exists_iff_wholeTurn` | TripsWholeTurn.lean:219 | PUBLIC | ON CHAIN |
| 3.2 | `eps_add` | Algebra.lean:240 | PUBLIC | SPECIFIC (K_Q; instance of S-3) |
| 3.2 | `complete_cancellation` | Up/Colour.lean:1139 | PUBLIC | SPECIFIC (K_C; instance of S-3) |
| 3.2 | `spin_sectors` | Confinement.lean:139 | NOT PUBLIC | ON CHAIN |
| 3.2 | `spin_third` | Confinement.lean:150 | NOT PUBLIC | SPECIFIC (r = 1/3; `spin_action` and S-3) |
| 3.2 | `classified_residual` | Roster.lean:222 | PUBLIC | SPECIFIC (a constraint check) |
| 3.3 | `wholeTurn_iff` | Admission.lean:53 | PUBLIC | ON CHAIN |
| 3.3 | `electric_thirds` | Confinement.lean:59 | NOT PUBLIC | SPECIFIC (one line from `wholeTurn_iff` with `net_count_integrality`) |
| 3.3 | `net_count_integrality` | Composition.lean:82 | NOT PUBLIC | ON CHAIN |
| 3.3 | `lone_share_iff` | QuarkReading.lean:79 | NOT PUBLIC | DUPLICATE (`electric_thirds` at n = 2m) |
| 3.3 | `domain_tests_general` | attr-standing-waves draft:198 | PROVED IN SCRATCH | ON CHAIN |
| 3.3 | `seven_returns`, `joint_support` | Confinement.lean:235, 250 | NOT PUBLIC | SPECIFIC (Fin 7); general: `domain_tests_general` |
| 3.3 | `colour_line_sign` | DomainWaves.lean:176 | PUBLIC | ON CHAIN |
| 3.3 | `electric_colour_joint_only` | DomainWaves.lean:190 | PUBLIC | SPECIFIC (instance of C3) |
| 3.3 | `spin_action`, `scalar_branch`, `scaled_cycle`, `circle_candidates`, `flavour_candidate` | Confinement.lean | NOT PUBLIC | ON CHAIN |
| 3.3 | `colour_candidates` | Confinement.lean:209 | NOT PUBLIC | DUPLICATE candidate (its first part is `colour_closings` with the cycle actions; to confirm in the minimum-chain audit) |
| 3.3 | `colour_closings` | TripsColour.lean:218 | PUBLIC | ON CHAIN |
| 3.3 | `neutral_pair_closings` | TripsColour.lean:294 | PUBLIC | SPECIFIC (one neutral pair, a control) |
| 3.3 | `select_form_colour` | Round2/SpaceColour.lean:160 | PLACED | ON CHAIN (via B-2) |
| 3.3 | `colour_J_power` | Variation.lean:1050 | PUBLIC | STEP (space-colour's chain) |
| 3.3 | `search_yield` | Confinement.lean:261 | NOT PUBLIC | ON CHAIN (reading OC-6) |
| 3.5 | `one_or_several`, `collapse_keeps_of_conservation` | Decay.lean:178; ConservationAxiom.lean:90 | NOT PUBLIC | ON CHAIN |
| 3.5 | `decay_totals_of_conservation`, `stable_iff_no_separating_option`, `survival_product` | collapse-decay draft:99, 237, 33 | PROVED IN SCRATCH | ON CHAIN |
| 3.7 | `no_overlap_no_force` | forces/Shared/CollapseOffset.lean:86 | NOT PUBLIC | SPECIFIC (a symmetric wave); general form R229 |

## 6. Every premise the page uses, labelled as the coordinator asked (DERIVABLE / JUST IS / OBSERVATION / IMPORT), and whether Granularity or the Collapse could carry it

| Premise | Kind | Could Granularity or the Collapse carry it? |
|---|---|---|
| The standing-wave axiom (whole turns) | JUST IS candidate (an axiom; the author: "which we can prove with geometry") | Granularity is this test |
| TRIP-PHASE, ROUTE-TURN, EXIST-READING; TRIP-SIGN; READ-TURN | DERIVABLE candidates (UNTRACED) | Granularity (what a trip and a turn are) |
| A3 item 5; A3.4 | JUST IS (the conservation axiom); A3.4 DERIVABLE (Document 5 on H1) | the Collapse obeys conservation (registry 2.1); at once: the Collapse acts on the arrangement of the moment |
| s = ħ | OBSERVATION (registry 3.1) | Granularity's unit |
| A hadron is one wave over every internal space | DERIVABLE candidate (HINT adopted on file; DT-13 owed) | Granularity (what passes as one whole) |
| SHARES | JUST IS candidate or DERIVABLE (R456) | the Collapse (what a tagged part is) or Granularity (admitted decompositions) |
| SA-8, the thirds | OBSERVATION | Granularity carries the thirds' failure of the whole turn |
| The Forms (quadratic readings); C0 | OBSERVATION decides (selected; sufficient, not unique) | Granularity (half-integer harmonics as its whole values with a sign) |
| PRODUCT-RETURN | DERIVABLE candidate | Granularity (the joint return) |
| D-SPACE or D-JOINT (TRIP-DOMAIN) | OBSERVATION decides (EP-12), or JUST IS candidate | Granularity (which test); the Collapse (what it acts on) |
| The three chance premises; a positive surviving action | DERIVABLE candidates (UNTRACED) | the Collapse |
| A force is the offset of the odds' centre | none of the four: the author's definition | the Collapse (a property of its odds) |
| The overlap = the cross terms | DERIVABLE once the definition is written (`geometry-where-when-what`) | the Geometry |
| ONE-SUPPORT | OBSERVATION decides (A2; form factors) or DERIVABLE (one history per whole) | the Collapse (one place per whole) and Granularity |
| The C-loop premise | DERIVABLE candidate | the Collapse (what separation does) |
| ROLLS-OCCUR; DAUGHTER-PARTITION, DAUGHTER-READ; OCCUPY; TOTALS-ADD | JUST IS candidates (ROLLS-OCCUR) and DERIVABLE candidates | the Collapse, each for its audit |
| ONE-MODE, PHASE-DENSITY | DERIVABLE candidates | the Collapse (the odds of the phases) |
| The three definitions of a colour exchange | OBSERVATION decides (CB2) | neither |
| H1 | IMPORT until derived | the Collapse |
| What small is (registry 3.3) | JUST IS candidate | Granularity (the author: "the wavelengh in an internal dimension") |
| OC-6, OC-10, OC-11, OC-37, OC-38, OC-39, DELTA-1 | OBSERVATION | — |
| The classifications B, S, C, B′; the Gell-Mann–Nishijima relation | IMPORT (a check; law list) | — |
| Quantum chromodynamics (the colour group, eight carriers, a pair energy, a changing strength) | IMPORT, comparison only | — |

## 7. Candidate insights

1. **One answer decides three stubs.** With ONE-SUPPORT, `centre_smul` already gives every share the whole's centre, so the "no range" of B-5, the "levels are the whole's other standing waves" of B-3, and the absence of an offset between shares in S-5's inside instance are one statement; all three wait on ONE-SUPPORT as a statement about waves (A2; R077 SHARE-HISTORY). Status: DERIVED for the offset part (`centre_smul`, checked); candidate for the levels part. Rows: US02, US04, US13; R077.
2. **Which colour combinations stand alone is a FORWARD question, not a strong-force derivation.** The electric thirds come out for every colour Form (`space-colour` 3.13 Step 8), so NYC-2 and B-2 wait on a forward map from a colour wave to an observation (central insight 13), or on R488's computation. Status: DERIVED (Step 8, checked). Rows: US01, US15; R486, R488, R458.
3. **The five per-space share tests of CONFINE-1 are one statement.** `spin_action`, `flavour_candidate`, `circle_candidates`, `scaled_cycle` and the colour rows all say: a share r of a whole passes its space's test exactly when r² times the whole's reading lies on that space's lattice; with S-3's Q(r·u) = r²Q(u) and `wholeTurn_iff` this is one general statement over a quadratic reading and a lattice. Status: candidate, by reading (for the minimum-chain audit). Rows: R045, R055.
4. **B-4 may be held at `collapse-fusion`.** Breakup (one incoming particle) and collisions (two or more) are the same Collapse statements (`one_or_several`, D-6, D-2), and the odds of each outcome are FU-2's with the admission on each space; B-4 would then be a citation here. Status: candidate (central insight 6 carries the parts). Rows: US03; R046.
5. **ROLLS-OCCUR carries both the decay totals (3.5) and the kept colour reading (3.3 (v)).** Already in central insight 6 (space-charge 4, space-colour 3); confirmed on one more page. Rows: R487, R132.

## 8. Object properties (`OBJECT_PROPERTIES.json`, 24 rows)

Collapse 11 (draws only among Granularity's options, DERIVED; acts on every internal space, JUST IS; keeps every total, DERIVED; one particle or several apart, DERIVED; decay as separation, DERIVED in scratch; the size of each collision outcome's chance, NOT YET UNDERSTOOD; ROLLS-OCCUR, JUST IS candidate; the offset of its odds, DERIVED as mathematics; what it acts on (each space or the joint wave), NOT YET UNDERSTOOD; one place per whole, NOT YET UNDERSTOOD; at once and carrying motion, DERIVED on H1 and JUST IS). Granularity 7. Geometry 6.

## 9. Rebuilds

The index entry was "to be written": no earlier page, nothing published changes. The older forms (page 7.7): the principles' older level-2 line that a lone share cannot exist said more than its carrier (now central result 8's wording; an earlier version said "can't stand alone"); II-sF keeps its curvature line, its numbers set aside, its pair energies IMPORT; II-unification Part B's residual is the same check today; UNI-37 to UNI-44 placed (UNI-40 held, UNI-41 with the author, UNI-42 and 43 at `force-weak-overlap`, UNI-44 this page). The older forms said less than today's carriers on S-3 for every family, the domain test for every finite set of spaces, one support, and the colour selector.

## 10. The questions with the author (already on his list; restated in full on the page, 7.6)

**A2.** Is there a distance in M3,1 between the quarks inside one particle? (Asked 1 December 2026; not answered.)
Searched: the archive (`wp10_gr\chris_words_2026-11-12\`) for "distance between the quarks", "same location", "overlap in a particle", "internal dimensions", "internal spaces", "curvature that overlaps", "further apart", and every message from msg_1380 to msg_1449 for "distance between", "between the quarks", "inside one particle", "A2"; found msg_886, msg_962, msg_1326, msg_88, msg_1377, msg_1378 (all on the page), none saying whether the shares sit apart in M3,1.
Catalog: searched "is there a distance between the quarks inside one particle"; nearest: Q04:A2 (question_to_author, TR\plan\04_QUESTIONS_FOR_CHRIS.md:15); QVET1:GH-B (vetted_question, TR\plan\QVET_1.md:77); MSG:962 (author_message).

**A7.** Should one vibration be registered now as "what small is" (registry 3.3), or should every length stay a ratio for now?
Searched: "what small is", "anchor", "wavelengh", "distance needs", "fundamental ruler", "floor for distance" in the archive; found msg_864, msg_1089 and, new since the SPEC, msg_1384 ("I think it was wavelength.") and msg_1385 ("We have a fundamental ruler for distance. I'm not sure if we have a fundametal unit or floor for distance."), both quoted on the page; none registers a vibration.
Catalog: searched "register one vibration as what small is, the anchor of length"; nearest: MSG:1089, MSG:864, MSG:872 (author_message).

## 11. For the author

This page builds the strong force's full theory on the overlap document. A hadron is read as one standing wave on every internal space, its quarks as shares of it; on every quadratic reading the whole is its shares plus their cross terms. With quark charges in thirds, a whole has a whole charge exactly when its net number of quarks is a multiple of three, and a quark taken alone is not among Granularity's options on D-SPACE, so nothing has to hold it in. Collisions and breakups are the Collapse choosing among Granularity's options on every space, with every total kept. What is not yet understood is named: which colour combinations stand alone (no observation on file selects the colour loop), the levels, the chance of each collision outcome, the range and the number of colour exchanges. Your two questions, A2 and A7, are restated on the page; with no distance between the quarks, the page already shows there is no force between them and no range.

## 12. Tokens

As best I can tell: about 200 thousand tokens of context at the end (read: the brief, BUILD_COMMON_v2, the SPEC whole, PROOF_GATE, the template, PHYSICS_FRAMING, THEORY_COMMON, parts of THEORY_STEP_BRIEFS and SERIES_WAVE_1_MESSAGES, CENTRAL_INSIGHTS v0.2 by sections, the register by script, three hand-backs whole and four by search, `force-strong-overlap`'s parts 01, 03, 04 in part, `space-colour`'s 2.1, 2.9, 2.13, 3.13, about 40 Lean statements at their lines, the author's archive by search: roughly 350 KB); about 70 thousand tokens written (parts, figures, tools, two JSON files, this file). No sub-agents.
