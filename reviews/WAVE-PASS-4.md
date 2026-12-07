# WAVE-PASS-4 · the second wave pass: wave 4 (the ten rebuilds in the new form)

**State:** DONE. Sunday 6 December 2026, 12:45 to 13:12 PST (times by `date`; the 2026 Laptop). Brief: `TR\specs\WAVE_PASS_BRIEF.md`, whole; model: `TR\reviews\WAVE-PASS-3.md`. Report only, except the files named below. No page, derivation, SPEC, FROZEN or Lean file was edited; no `lake build`; no proof of any kind written or launched (the author, msg_1449: "Let's hold off on any proofs until all waves are built."); no sub-agents. Written:
- `TR\plan\OPEN_PROOFS_REGISTER.json` and `.md` (wave 4 merged; nine new columns), after copying each beside itself as `OPEN_PROOFS_REGISTER.before_wave4.json` and `.before_wave4.md`.
- `TR\library\LEDGER_COLLAPSE.md`, `LEDGER_GRANULARITY.md`, `LEDGER_GEOMETRY.md` and their `.json` (version 2), after copying each pair as `LEDGER_<OBJECT>.before_wave4.*`.
- `TR\library\CENTRAL_INSIGHTS_v0.3.md` (v0.2 copied whole, with the additions).
- `READING-COPIES\WAVE_4_INSIGHTS.html` (the author's page, light and dark).
- This file, and in `TR\reviews\WAVE-PASS-4_work\`: `load.py`, `load_props.py`, `sections.py`, `triage_w4.py` (every merge and verdict, and the script that wrote the register), `ledgers_w4.py`, `insights_parts.md` with `insights_v03.py`, `page.py`, `wordcheck.py`; data `inputs.json`, `props.json`, `rows.json` (each of wave 4's 271 rows: where it went), `new_rows.json`, `numbers.json`, `ledger_numbers.json`, `insights_numbers.json`, `touched.json`.

Verified by script: every one of wave 4's 271 `OPEN_PROOFS.json` rows sits in exactly one register row, and every one of its 212 `OBJECT_PROPERTIES.json` rows in exactly one ledger row; the 531 earlier register rows keep their key, statement and verdict, and only two change group (R100 CU2, FORMS to W: proved in scratch as `Charge.registered_angle_not_charge`; R269 GC-GENERAL, MATH to W: the general classes stated and proved, insight 19). Word check of the pass's own prose: the only hits are the names "physics rule 7/8/9", the document name `wf-born-rule` and the register's inherited title "stages B and C".

## 1. The register

| | Before | After |
|---|---|---|
| Rows in | 774 | 1045 (wave 4's ten `OPEN_PROOFS.json`: 271) |
| Distinct statements | 531 | 670 |
| OPEN | 384 | 514 |
| of which waiting on a missing step (an insight) | 153 | 202 |
| of which W (proved in scratch: prover, placement, review) | 155 | 193 |
| of which MATH | 57 | 84 |
| of which SOURCES | 18 | 34 |
| of which PHYS-DERIV | 1 | 1 |
| ALREADY | 94 | 98 |
| REDUNDANT | 29 | 29 |
| NOT NEEDED | 12 | 13 |
| SPECIFIC | 12 | 16 |

**Wave 4's 271 rows.** 128 are the same statement as a row already in the register and joined 108 of them: 55 of collapse-minimum-step's 68 rows were already there (44 of them its frozen statements, R142 to R210, R375, R376, one to one), the rest by the builder's register_id or by statement (for example A3-M R022 now also holds attr-handedness's κ > 0 and attr-amount-of-energy's A3-M; HISTORY-TOTAL R214 holds geometry-baryon-constraints' C1 and its converse and unit-electric-charge's HISTORY-SUM; the trip's phase R426 holds unit-electric-charge's n1 and attr-exclusion's C-LIFT; PHYS-DERIV R432 seven per-document rows; ANTI-REVERSAL R460 holds attr-antiparticle's result 9 and attr-mixing's n2). The other 143 made 139 new rows (R532 to R670): OPEN 130 (W 36, MATH 28, SOURCES 16, FORMS 10, OVERLAP 7, ADMISSION 5, OUTCOME 5, STEP 5, WHOLE 4, IMPORT-SR 3, FORWARD 2, RULERS 2, and one each in OFFSET-ACC, READING, GRAVITY-ENTRY, TRIP-PHASE, MOMENT, STORES, BOUNDARY), ALREADY 4 (UEC-RELABEL, EL-P5-HOME, WHOLE-ACTION-SAME, U-1R-REVIEW: a relabel, a label's home, one substitution into a placed lemma, a review), SPECIFIC 4, each with its general form named (CHANNEL-1D, EC-SCRUB, GBC-RECOMPUTE, GBC-POPULATION), NOT NEEDED 1 (CONVERSE-16: UNUSED by its page, needed only if the next release keeps the clause of (16)). No new group was needed; one conditional row is kept OPEN with its condition named (MIX-C6-III, on n2). The earlier columns (after_overlap and insights 9 to 14) were filled for the new rows: 14 of them NARROWED by the earlier insights (for example TURN-Q-PHASE by insight 9, ATTR-READ-B by insight 10, ENERGY-CLOCK by insight 11, FORMS-CONVEX by insight 13).

## 2. The ledgers (version 2)

| Ledger | Rows before | Rows after | New | Earlier rows gaining wave 4 properties | Properties placed | Status after (by first word) |
|---|---|---|---|---|---|---|
| Collapse | 44 | 56 | 12 (C45 to C56) | 26 | 77 | NOT YET UNDERSTOOD 29, DERIVED 15, JUST IS candidate 7, JUST IS 4, HINT 1 |
| Granularity | 30 | 43 | 13 (G31 to G43) | 18 | 52 | NOT YET UNDERSTOOD 19, DERIVED 17, JUST IS candidate 4, JUST IS 2, HINT 1 |
| Geometry | 37 | 58 | 21 (Y38 to Y58) | 23 | 83 | DERIVED 27, NOT YET UNDERSTOOD 25, DEFINITION 2, HINT 2, JUST IS 1, JUST IS candidate 1 |

All 212 properties placed (a property served by another ledger's row is placed there and the Shared with column names the link). New on the Collapse's list: a kept total does not keep each piece (C45, DERIVED); a light-only outcome needs an empty incoming amplitude in every frame (C46, DERIVED); the odds over a moving charge's whole history (C47); a specimen's preparations (C48); what it compares, A3 (C49); a passing successor exists, A8 (C50, JUST IS candidate); a step is one event, each observer's to read (C51, DERIVED); it keeps each exchange sector (C52, DERIVED); every kept total is kept on every history (C53, DERIVED in scratch); it groups its outcome into outgoing wholes (C54); ODD-SHARE (C55, set aside with the weak mechanism); NO-COLL (C56, a hypothesis). CHANCE-LOCAL stays C12.

## 3. The insights (CENTRAL_INSIGHTS v0.3)

Nine new central insights; about 45 lines added under entries 1, 3 to 6, 8 to 11, 13, 14, S1, S5 and S8 where a wave 4 candidate is the same insight.

| No. | Insight | Status | Rows SETTLED | NARROWED | ADDED WORK |
|---|---|---|---|---|---|
| 15 | P7 and route F6b: one cross block may carry the electric force and magnetism (the candidate to weigh first, (i)) | candidate, not checked | 0 | 3: M2-UNIFORM-SOURCE, MOVING-PAIR-OVERLAP, R104 | 1: R002 |
| 16 | One Mathlib gap: the round three-sphere's spectrum for every winding (the candidate to weigh first, (ii)) | DERIVED in part (odd degrees) + mathematics owed | 0 | 4: R475, R470, R477, INTEGER-SPIN-PACKETS | 0 |
| 17 | CB-INSIDE is the positivity of every reader's frequencies | DERIVED (the equivalence, frozen; DERIVE-SHARE-M) + A2 for interacting patterns owed | 0 | 1: R057 | 1: R059 |
| 18 | What the Collapse compares, and when it registers a change (A3, A4, SUCC-OPT, A8) | candidate (NOT YET UNDERSTOOD) | 0 | 5: R065, R062, R063, R061, R060 | 0 |
| 19 | The least collapse step at today's carriers (corrects entry 5) | DERIVED | 0 | 4: R269 (to W), R091, R050, R058 | 1: UNIT-OR-FLOOR |
| 20 | Kept on every history | DERIVED (scratch) | 0 | 1: R080 | 0 |
| 21 | The decoders on continued coordinates | candidate | 0 | 2: R460, PAIR-PARITY-I | 0 |
| 22 | One construction of the wave of several patterns | candidate + DERIVED parts | 0 | 4: R071, ONE-SECTOR, JOINT-HISTORY, N-PATTERNS | 0 |
| 23 | ONE-RATE rests on the Geometry's row X-m | DERIVED (Granularity's half; the counterexample) + candidate | 0 | 3: R101, R096, R095 | 0 |

30 distinct OPEN rows changed in the nine columns; none SETTLED (each insight is a candidate, or its derived part waits on a placement or on another premise, and SETTLED is used only where the carrier holds the full statement). Every other OPEN row reads UNCHANGED (each insight's own row too, with that said).

**On the two candidates the brief named.** (i) P7 = F6b is entered as insight 15 at candidate strength: the form is the same (the magnetism builder's reading, not checked), and the missing step is one, the cross block's law of change D3, which RETRIAGE-OVERLAP had already named as the one question for F6a and F6b; nothing says the Geometry has the block. (ii) The round-sphere spectrum is insight 16: one Mathlib gap (a Laplace–Beltrami operator on S3, R475) under attr-exclusion 3.6, space-spin S1's every-k form (R275, now holding attr-exclusion's row) and pattern-spin's whole-number spins (R477, INTEGER-SPIN-PACKETS).

**For general relativity (physics rule 8).** Insight 23: general relativity takes every make of clock to keep one ratio with every other at every place (local position invariance). Here that is ONE-RATE, which holds exactly where the integral of (w₁ − w₂) · dr between the places is zero, decided by row X-m; the burden is on general relativity's premise, and a comparison of two makes of clock between places of different f at full precision decides.

## 4. The Lean audits of wave 4, beside wave 3

The builders' verdicts, by reading (BUILD_COMMON_v2, addition 1), summed over the ten documents: **ON CHAIN 222, STEP 76, DUPLICATE 47, SPECIFIC 73, UNUSED 17: 435 verdicts.** So 51.0% are on a claim's chain, 17.5% are steps used inside one proof (could be private), and 31.5% are duplicates, specific instances or unused. Wave 3: 580 (269 / 95 / 55 / 136 / 25; 46.4% on a chain, 37.2% not needed as results of their own). **Waves 3 and 4 together: 1015 verdicts, ON CHAIN 491 (48.4%), STEP 171 (16.8%), DUPLICATE 102, SPECIFIC 209, UNUSED 42 (together 34.8%).** Per document (ON CHAIN / STEP / DUPLICATE / SPECIFIC / UNUSED): unit-electric-charge 5 / 1 / 1 / 6 / 0 (1 relabel to come); attr-exclusion 10 / 19 / 0 / 1 / 0 (the 19 steps are definitions; 1 GAP inside an on-chain statement); attr-handedness 27 / 9 / 7 / 25 / 2 (and about 30 inner lemmas as steps; 1 open GAP); attr-magnetism 14 / 10 / 1 / 7 / 0 (2 of the on-chain are GAPs; M2, M3, M6 to come); attr-mixing 7 / 2 / 1 / 2 / 0 (c1 to c7 to come; c6 (iii) a NOT NEEDED candidate); attr-antiparticle 42 / 0 / 4 / 7 / 1; attr-amount-of-energy 23 / 16 / 10 / 7 / 4 (STEP 16 by its table, 15 in its summary line: the table is used here; 3 to come); collapse-minimum-step 44 / 12 / 10 / 8 / 4; geometry-baryon-constraints 3 / 2 / 2 / 2 / 1; units-distance-velocity 47 / 5 / 11 / 8 / 5 (U-1R 8 / 2 / 0 / 0 / 0 and the called libraries 39 / 3 / 11 / 8 / 5). Nothing was removed; all go to the minimum-chain audit after the hold.

## 5. For the next-release list: where each rebuilt page found its earlier published page saying more or less than today's carriers

Nothing published changes now; each line is the builder's, from its page's comparison section (7.5 to 7.9) and hand-back.

**unit-electric-charge** (published 27 November 2026, v2.6.0; page 7.8).
1. Said less: the whole-turn closing CU-P11 "UNTRACED", "not yet understood on either space"; today the standing-wave axiom (AXIOM), its proof from the Geometry the task n1, TURN-Q and TRIP-DOMAIN named apart.
2. Said less: q = κJ (CU-P05) UNTRACED; today a DEFINITION (DEF Q-1).
3. Said less: the Form (CU-P03, CU-P04) UNTRACED; today selected, sufficient, not unique (`select_form_electric`, `electric_form_not_unique`, placed).
4. Said less: balance in events "to be explained by charge Collapse"; today kept in every collapse on A3 item 5 (`collapse_keeps_of_conservation`).
5. Said less: constancy between events (CU-E5) conditional, no Lean; today `change_requires_collapse` (draft) and `turning_const_of_whole` (placed, reviewed).
6. Said less: "A registered angle alone cannot determine charge" (CU-E6); today C-U2 for every unit direction, and stronger: no function of X alone.
7. Said less (rounded): the anchors (s*, κ, "of order one part in 10²¹", "near 1/137"); today AN-1 at 29 digits, the two routes to κ_Q, the bounds at the sources' digits (a4).
8. Said more: "A general drive through Q-15 can leave" the whole steps; no construction on file supplies a drive (kept as DEF Q1d's boundary).
9. Said more: a measurement of the proton's modal spectrum "would distinguish" its preparations; retired (a tagged modal reading is not an anchor, correction 11).
10. Said more: the abstract's "No free complete pattern can carry a fraction of the step"; today on D-SPACE only, while on D-JOINT a share can pass (TRIP-DOMAIN not yet understood).
11. Said more: §14 read the absence of a construction as the absence of a cross-space tilt; today the angle is not yet defined and the possibility is kept open (the author, 6 December 2026).
12. The same, now in Lean or general: J = 𝓘 sin 2χ (C-U1 and two public statements); the electric turn selected by the charge-step observations (C-U1 (a) for every s, n, j); no additional internal space needed (with the separating-pair test); the action-anchor hint, now dated (RL-580, 7 November 2026). Retired: the obligations table CU-O1 to CU-O6, the thought experiments, the verification script's model units as a carrier.

**attr-exclusion** (page 7.9).
13. Said less: exclusion for every N; the half-integer source for every j (today more).
14. Said more: §13's every-winding spectrum (the even k and the multiplicities are not carried today: insight 16); §10's J = 1 case was a derivation for the doublet, today's every-J statement is a GAP (EXC-COUPLING).
15. A different carrier: §10's pairing by an expansion in G is retired; E1 is exact on its domain; the conclusion is unchanged.
16. Not carried today: §12's terminal allocations (set aside until N5); §9's reduced slot matrices (no card). The same: EX-E9, EX-E10, block exchange, the verdict "No." under P05 to P07, the square law as E4. Instances held: helium, rubidium, block widths, line ratios, the electron. Retired words: the old name of the causal boundary, "shape" four times, "held receiver", c for C, and others named on the page.

**attr-handedness** (page 7.6, 13 items).
17. Said more: §9's ‖B_s u_λ‖² = e^{sλη} without ‖u‖², false at every non-unit eigenvector.
18. Said less: local special relativity as an IMPORT (today it FOLLOWS in the earned direction); the turn for perpendicular lines at chosen rapidities (today every two lines, every κ > 0, every number of distance coordinates); the transverse readings at chosen rapidities (today h = −ŝ·d̂ for every observer reached); the clock on one history (today every continuous rate, both directions, q = f/γ); Wu's coefficient for cobalt-60 only (today every J ≥ 1 on the realization).
19. The same, with a new carrier: overtaking (K2). A different reading: "remains to be derived" is today ODD-SHARE on the Collapse's odds. Not carried today: the conditional pairing of winding and boost sign; the rotor's asymmetry. Retired: §12's asymptotic line; the SPEC's PORT words; the gravity paper as P6's carrier; V1, V2. Withheld: every worked number (d4), and the electron's rest energy printed without its uncertainty.

**attr-magnetism** (page 7.8).
20. Said more: the verdict without the one-way limit; "Additional unreviewed laws or imports …: none".
21. Said less: the change of frame as an IMPORT (now derived in SR-1, on premises); the moment's direction on the doublet only (now general); a narrower domain.
22. Rounded or superseded: the 2021 ring value. Retired: words of the word list (named on the page), the second paper as a carrier, tallies; its examples out (gate 5). No approved prose is on file for it; unify-electrostatics' SPEC calls it approved, and the page reports the difference.

**attr-mixing** (general-relativity v2.6.0, Attributes/Mixing-and-Mirror-Reversal; page 7.8).
23. Said more (eleven items): the verdict on realizations with the general classes owed; c1 with no Lean; "to leading order with ℓ/H" (an expansion, d4); the anchor's expansion; positive rest energy with no Lean; the own-clock identification on MX-P06; "H2 of the gravity paper" as a carrier; the reading table and the reverse identity without general cards; the two-mode coupling; its dimension table carried by a test; its comparison row on general relativity's boundary.
24. Said less: none found. Rounded values with their full forms (a3): 17770/493 = 36.0446247464503042596348884381; 2π/17.77 ps = 0.353583866470432553569233920459 ps; arctan(1/√20) = 12.6043826483791820431607314927°; the §11 displays exactly √101/10, √101, 2/√3, 4/√15.

**attr-antiparticle** (Particle-and-Antiparticle, v2.6.0).
25. Said less: it predates G4 (30 November 2026): no continued readings, no annihilation test, no clock from conservation, no parity placements, no boundary between matter and antimatter.
26. Said less: baryon preservation on every outcome as IMPORT P10, and its keeping at events "not yet understood"; today axiom A3 item 5 with `collapse_keeps_of_conservation` (and on every history, insight 20).
27. Narrower: the room on 41 rows with five modes; today every family of wholes and every number of labels (C3), the 41 rows a constraint check.
28. The same: exactly zero neutral mixing (now with Lean); the antiparticle operation not selected by energy (AS-E02, no Lean); no new space shown to be needed (now with the general test). Retired: its comparison with general relativity in the retired word for a boundary, the retired word for signed numbers and other words of the word list, C₀, "at rest" for observers on a platform, "conserved" in formulas first, the gravity paper as a carrier, ANTI-P2 R6's −44 (`boundary_example`, SPECIFIC).

**attr-amount-of-energy** (page 7.6).
29. Said more: every store moving with an isolated photon empty on all seven spaces (today: zero rest energy on `photon_empty` with C1; C2 to come; the spin step a gap; the other kernels owed); a spin-zero centre invariant establishing an occupied inertia circle (not carried); dτ = 0 on the ray as an argument (not carried); the light–hadron numbers as rounded (not carried until a3).
30. Said less: the carriage (today the exact condition on N clocks and the counterexample class); the fall (today every carrier, light included, on A3, not the store's own clock); held light (today every speed).
31. Retired: the expansion "+ ⋯" and the estimate at a chosen radius, the bending with a remainder term, the one-body clock outside a radius (gates G3, G4), the 28 November Forms, the second paper as a carrier, the Higgs preparation (to particle-higgs), the retired words.

**collapse-minimum-step** (published v1.0; page 7.6).
32. Said less (weaker than today): the Result, (25) to (27) and (29) to (33) (today's carriers are strict); (32) and 7.1 (at least five quarters in time, and the floor is never reached); (41) to (43) and 5.6 (the band floor is sharp and attained); 5.6's last sentence and 6.3's last row (no least step is common to every observer, and the exact condition for a set is derived; how every part of a step converts is derived; epochs unchanged).
33. Said more (wider): "a bounded region and Planck's constant alone give no smallest step" (now carried in general for every Form with no top frequency, and wider if read as "never"); (45)'s "generally ≠".
34. Now carried in general: the converse of (16) (c7, scratch). Out of date: 3.2's register labels and Section 4's list. At strength: ħ in (5) (the 28 November finding that it was cut off does not stand, and the page says so), the chain (8) to (22), 5.5, 6.1, 6.2, 6.4 and Section 2. The author's words in his text are his and none is changed; DERIVE-GC's five release texts wait for his yes.

**geometry-baryon-constraints** (Bridge/Baryon-Number-Constraints, v2.1.0, 27 November; page 7.7).
35. Said less: baryon keeping ("ROOT PREMISE" then; AXIOM A3 item 5 now, with C1 on every history); its 1.3 (the lattice, one unit ħ and one T now carried; the common clock a HINT, GEO-C-5 missing); the charge image (now whole steps on admitted wholes, and the evenness test); the matching (now C2 with parity).
36. Said more: the packet number's event clause (on C-END, set aside, d1); the interval, spin and Granularity premises labelled IMPORTs from other constructions (now SELECTED, UNTRACED or AXIOM at their own labels).
37. Retired: its pair-energy force and its seven steps as a DEFINITION; moved: its thirds, spin and cancellation material to their holders.

**units-distance-velocity** (page 7.5).
38. Said less: "this rests on an imported clock" (now SR-1 through V-2); "Taking it to be the speed of light timed with lamps and mirrors is an imported premise" (now SR-L17 with O-LIGHT and SA-6); "no step carries them to another observer" (now 3.6); "One free scale remains" (now with each observer's d_O); the anchors (now s = ħ, C by AN-2, G as CODATA 2022 prints it).
39. Said more: "The proofs trace it to Millikan's oil drops" (they test the one unit, AN-1); "0.86% and 0.82%" (rounded; the full values listed).
40. Out of date (QVET_2 L-1, L-2): the three constants "fixed" by the historical readings, and "Even C is on the list". Set aside (d1, the author's word of 3 December 2026): the three toy calculations. Moved: the register of 27 constants (to lib-anchors). Left out: the second paper's thought experiment, the paper pointers, the retired word for the causal boundary (three times), c in our sentences, Planck's units as ours.

Two items here bear on this list's insights: 14 (the every-winding spectrum is insight 16) and 32 (the least step is insight 19, which also corrects CENTRAL_INSIGHTS entry 5).

## 6. For the author (on his page, each as a full question)

Seven new "just is" candidates from wave 4: C50 A8 (a passing successor exists); C54 how a collapse groups its outcome into outgoing wholes; G35 PERSISTENCE at the cut; G37 one amplitude per species (an anchor, or predicted?); Y58 light at C for each observer at its own place (SA-6); EXIST-ALL (a wave existing in one reader's reading exists in every reader's); FRAME-CONVERSE (every change of observer is a turn after a change along one line). The seven from wave 3 still wait and are restated word for word (ROLLS-OCCUR, no drive between collapses, CHANCE-LOCAL, which reading each space's collapse keeps, spectator identity, C2, NONNEG-BIND). Told, not asked: one reading of "not interfering with its own past and future" would settle three rows (R060, UNIT-OR-FLOOR, OGR39). Nothing waits on these before wave 5.

## 7. For the project manager

- Builder register_ids not followed, with the reason in each row's method (JUDG-STATEMENT): EXC05, EXC08, EXC22 named R474 for a conjunct, not the statement (each is its own row); MIX23 named R012 (SETTLED by OV-0, OV-1), placed in R427 OVERLAP-ROWS, its own question; AMG17 named R107, made its own row P7-F6B (a cross block with M3,1, insight 15's question); UDV05 named three frozen rows (R167, R181, R182), placed in R167.
- Merges by judgment worth a second look: UEC05 HISTORY-SUM into R214 (the same statement in another wording); UEC12 into GBC20's new row OUTGOING-WHOLES; AAP16 into MIX19's NEUTRAL-TURN; GBC17 into ANTI-C3 (the same card); AOE23 with UDV16 as LAMBDA-G; HAN17 and AOE10 into R022; GBC06 into R477, GBC09 into R476 (the same question from the other side); UDV09 into R519; CMS66 into R112; AOE22 into R001; AOE21 a new row FORCE-MOVING beside R090.
- A builder's number: attr-amount-of-energy's summary says STEP 15 where its own table lists 16 (`identity_8f` with 15 scratch lemmas); this pass uses the table.
- Kept OPEN at the builders' strength, flagged for the minimum-chain audit: ONE-LINE candidates TWO-CONSTANTS, U-3, COMMON-READING; SL2C-CHANGE in three distance coordinates (the author's allowed case) as MATH, not SPECIFIC; M3-REST-AXES drafted SPECIFIC in (iii), kept MATH because the card to write is the general one.
- No watering down (physics rule 9): no row was weakened; no candidate settled a row; two earlier lines weaker than today's carriers are corrected by addition in v0.3 (entry 5's minimum step; v0.2's ONE-RATE line). In the Granularity ledger, G40 (CB-INSIDE) is written DERIVED on A2 with A2 for interacting patterns NOT YET UNDERSTOOD, at the hand-back's strength ("DERIVED equivalence"), not at the property file's shorter "NOT YET UNDERSTOOD (UNTRACED)"; the two say the same thing at different grain, and the condition is printed.

**Premises and laws.** The pass rests on none of its own: it reports A3 (an axiom), H1 (a hypothesis) and the UNTRACED premises its rows name; local position invariance is named only as general relativity's premise (IMPORT on the comparison side). Every sentence of this file, the ledgers, the new insight entries and the page is the pass's own restatement (IMPORT until checked); the author's words are quoted with their message numbers or dates, and where the exact words were not traced that is said. Nothing here says whether any two spaces pair to zero.

## 8. Token use

About 300,000 tokens of the 350,000 budget (an estimate from the context in use at the end of the run).
