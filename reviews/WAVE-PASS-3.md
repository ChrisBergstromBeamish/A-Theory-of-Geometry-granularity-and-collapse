# WAVE-PASS-3 · the first wave pass: wave 3 (Part III, the internal spaces), with the ledgers seeded from the fifteen earlier pages

**State:** DONE. Sunday 6 December 2026, 12:07 to 12:32 PST (times by `date`; the 2026 Laptop). Brief: `TR\specs\WAVE_PASS_BRIEF.md`, whole. Report only, except the files named below. No page, derivation, SPEC, FROZEN or Lean file was edited; no `lake build`; no proof of any kind written or launched (the author, msg_1449: "Let's hold off on any proofs until all waves are built."); no sub-agents. Written:
- `TR\plan\OPEN_PROOFS_REGISTER.json` and `.md` (wave 3 merged; six new columns), after copying each beside itself as `OPEN_PROOFS_REGISTER.before_wave3.json` and `.before_wave3.md`.
- `TR\library\LEDGER_COLLAPSE.md`, `LEDGER_GRANULARITY.md`, `LEDGER_GEOMETRY.md`, each with its `.json` (new).
- `TR\library\CENTRAL_INSIGHTS_v0.2.md` (v0.1 copied whole, with the additions).
- `READING-COPIES\WAVE_3_INSIGHTS.html` (the author's page, light and dark).
- This file, and in `TR\reviews\WAVE-PASS-3_work\`: `load.py`, `load_props.py`, `sections.py`, `triage_w3.py` (every merge and verdict, and the script that wrote the register), `ledgers.py`, `insights_parts.md` and `insights_v02.py`, `page.py`, `wordcheck.py`; data `inputs.json`, `props.json`, `rows.json` (each of wave 3's 207 rows: where it went), `new_rows.json`, `numbers.json`, `insights_numbers.json`, `touched.json`.

Verified by script: every one of wave 3's 207 rows sits in exactly one register row; the 421 earlier rows keep their content except the 31 rows wave 3 joined (members, waits, serves, lean names, a note, the method) and four rows whose insights list gained "9" (R046, R051, R052, R054); R264's group moved from MATH to W (proved in scratch at attr-standing-waves C3). The 12 input names that sit in two rows (FEO29, FWO07, FWO15, OFW12, OFW14, OGR22, OGR24, OGR31, OGR33, OGR34, OGR43, WFB22) predate this pass (REGISTER-TRIAGE-1).

## 1. The register

| | Before | After |
|---|---|---|
| Rows in | 567 | 774 (wave 3's ten `OPEN_PROOFS.json`: 207) |
| Distinct statements | 421 | 531 |
| OPEN | 295 | 384 |
| of which waiting on a missing step (an insight) | 113 | 153 |
| of which W (proved in scratch: prover, placement, review) | 147 | 155 |
| of which MATH | 26 | 57 |
| of which SOURCES | 9 | 18 |
| of which PHYS-DERIV (new) | 0 | 1 |
| ALREADY | 78 | 94 |
| REDUNDANT | 29 | 29 |
| NOT NEEDED | 12 | 12 |
| SPECIFIC | 7 | 12 |

**Wave 3's 207 rows.** 80 are the same statement as a row already in the register and joined 31 of them (one row, the strongest wording, every waiting document listed): for example the clock each internal wave keeps (R097, now one row for K_Q, K_S, K_C, K_F, K_G and K_E), each Form's selection (R102, eight rows), TRIP-DOMAIN (R053, seven), the admission on five spaces (R045, six), `modal_totals_kept` (R221, seven), the pairing (R107, five); and space-inertia's A3-M is R022 MOMENTUM-DEF. The other 127 made 110 new rows (R422 to R531): OPEN 89, ALREADY 16, SPECIFIC 5. So 96 of the 207 made no row of their own.

**The new rows by verdict and group.** OPEN 89: MATH 32, SOURCES 9, WHOLE 8, W 7, STORES 6, ADMISSION 5, FORMS 4, READING 3, RULERS 3, FORWARD 3, GRAVITY-ENTRY 2, OUTCOME 2, TRIP-PHASE 1, OVERLAP 1, REACH 1, MOMENT 1, PHYS-DERIV 1 (OPEN sub-kinds: placement only = W, mathematics = MATH, source = SOURCES, missing step = the insight groups). ALREADY 16 (reviews, moves, kernel replays and one-line calls: R424 EXISTING-READINGS, R430 GF-RESTATE, R434 RESTRICTION-RATE, R448, R449, R452, R465, R471, R489, R490, R506, R508, R509, R514, R522, R527). SPECIFIC 5, each with its general form named (R438 two stores, R450 roster constraint checks, R461 the quark table, R507 C3-T, R512 a named whole's ownership map). No new row is REDUNDANT or NOT NEEDED: same statements were merged instead, and four rows are conditional (R451 THIRD-ROOT on the author's A5, R485 HOLONOMY-BRIDGE on R064, R472 PHASE-LIFT on C6's route, R501 INERTIA-ADMITTED on D-SPACE), kept OPEN with the condition named.

**New groups** (the brief allows them): TRIP-PHASE (the Geometry's multiplier of one trip, DT-2), WHOLE (one whole read on every space: X-g, SHARES, build_particle), STORES (a body's stores: ownership, each store's clock and momentum, NONNEG-BIND), FORWARD (a forward map from an internal wave to what an instrument registers), GRAVITY-ENTRY (each space's energy as an entry of the complete amount, DT-7), PHYS-DERIV (one physics derivation per proof of a minimum set, after the minimum-chain audit; waits on no insight).

## 2. The ledgers

| Ledger | Rows | DERIVED | JUST IS (registry) | JUST IS candidate | NOT YET UNDERSTOOD | HINT / DEFINITION |
|---|---|---|---|---|---|---|
| Collapse | 44 | 10 | 4 | 6 | 23 | 1 |
| Granularity | 30 | 11 | 2 | 2 | 14 | 1 |
| Geometry | 37 | 21 | 1 | 0 | 12 | 3 |

(Status by its first word; mixed rows say each part's status in the row.) All 190 rows of wave 3's `OBJECT_PROPERTIES.json` are merged into these 111 rows; the fifteen earlier pages' properties come from their premise tables and from their register rows whose objects name an object. CHANCE-LOCAL (R028) is Collapse C12, as a property of the Collapse (msg_1447). Shared properties are kept in one ledger and cross-referenced (for example TRIP-DOMAIN: Granularity G09 with Collapse C09).

## 3. The insights (CENTRAL_INSIGHTS v0.2)

Six new central insights and two supporting entries; 29 lines added under entries 1 to 8 and S1 where a candidate is the same insight.

| No. | Insight | Status | Rows SETTLED | NARROWED | ADDED WORK |
|---|---|---|---|---|---|
| 9 | Granularity's domain on every space (TRIP-DOMAIN, READ-TURN) | candidate; the test DERIVED (scratch); EP-12 decides | 0 | 7: R045, R046, R051, R052, R054, R055, R479 | 0 |
| 10 | One whole, one preparation read on every space; what a share is | candidate | 0 | 5: R077, R437, R441, R455, R456 | 0 |
| 11 | The clock belongs to the body | DERIVED in parts (C3 frozen; DERIVE-INERTIA-A1 (W); `modal_totals_kept`; DERIVE-ENERGY-C3); a3 owed | 0 | 6: R097, R433, R468, R500, R502, R503 | 0 |
| 12 | The attribute sets a floor, not the energy | DERIVED on K_Q, K_C, K_F, K_I; one statement: candidate | 0 | 1: R467 | 2: R463, R481 |
| 13 | The targets select no Form alone; forward maps | DERIVED on K_Q (`formTargets_of_spectrum`); candidate on six | 0 | 2: R102, R458 | 0 |
| 14 | A3-M under every store and body | candidate (NOT YET UNDERSTOOD) | 0 | 3: R113, R500, R504 | 0 |
| S8 | Velocity as a ratio of least steps (collapse-velocity) | candidate | bears on R058 only (no column) | | |
| S9 | SOUND from the Collapse and Granularity (collapse-fusion) | candidate; `positive_odds_iff` to compare | bears on R027 only (no column) | | |

25 distinct OPEN rows changed verdict in the six columns; none SETTLED, because each new insight is a candidate, or its derived parts do not carry a whole row's statement (SETTLED only where the carrier holds the full statement). Every other OPEN row reads UNCHANGED; rows not OPEN read "not OPEN: not re-triaged". The column `after_overlap` was also filled for the 110 new rows (2 NARROWED: R427 OVERLAP-ROWS, R528 NEUTRAL-RESPONSE).

**The finding for general relativity (insight 12, physics rule 8).** On the electric space the charge sets only a floor for the electric energy, and every energy above it occurs with the same charge (space-charge A.43, A.48): Einstein–Maxwell's premise that the charge sets the electric energy carries the burden; DO-8 would decide. The same floor-not-energy holds by each space's own carrier on colour, flavour and inertia.

## 4. The Lean audits of wave 3 (the author's question: did we make more proofs than needed?)

The builders' verdicts, by reading (BUILD_COMMON_v2, addition 1), summed over the ten documents: **ON CHAIN 269, STEP 95, DUPLICATE 55, SPECIFIC 136, UNUSED 25: 580 verdicts**; with space-charge's 37 read-back and arithmetic cards (SPECIFIC by the number test), SPECIFIC 173 of 617. So 46.4% are on a claim's chain, 16.4% are steps used inside one proof (could be private), and 37.2% (41.0% with the read-back cards) are duplicates, specific instances or unused. Per document (ON CHAIN / STEP / DUPLICATE / SPECIFIC / UNUSED): attr-standing-waves 19 / 7 / 4 / 19 / 4 (and 3 open GAP statements); particle-standing-waves 1 / 0 / 2 / 0 / 0; quark-attributes 14 / 4 / 8 / 14 / 1; space-charge 18 / 8 / 4 / 2 / 4 (and 37 read-back cards, 1 to state); space-spin 59 / 35 / 5 / 13 / 5; space-colour 43 / 16 / 6 / 23 / 0 (and 1 goal on the chain, 9 cited, held elsewhere); space-flavour 45 / 6 / 7 / 16 / 0; space-inertia 21 / 5 / 7 / 10 / 3; space-gravitational-coupling 22 / 2 / 3 / 16 / 1 (and one family of helpers); space-charge-coupling 27 / 12 / 9 / 23 / 7. The answer, at the builders' strength: yes, about two in five of the statements these pages hold are not needed as results of their own. Nothing was removed; they go to the minimum-chain audit after the hold.

## 5. For the author (on his page, each as a full question)

Seven "just is" candidates from the ledgers: ROLLS-OCCUR (C03); no drive between collapses (C04); CHANCE-LOCAL (C12); which reading each internal space's collapse keeps (C20); spectator identity (C21); C2, every wave nonzero everywhere (C26); NONNEG-BIND (row R505). Not asked again: TRIP-DOMAIN (his 30 November words, "The science can tell us") and the top frequency (he asked for its premise and proof on 2 December). Nothing waits on these before wave 5 (the plan sends the Collapse's ledger then).

## 6. For the project manager

- Merges by judgment worth a second look: SIN09 (A3-M) into R022 MOMENTUM-DEF (the same statement, Π = Σ E_a v_a/C²); SCH09 (a composite's electric wave, b4) into R010 OPT-JOINT on the builder's register_id (space-charge itself calls their identity a candidate); SCH06 (Parseval on K_Q's energy domain) into R271 as its K_Q instance; SCC01 to SCC03 (e1 and its two widenings) as one row R523 E1 with the widest wording, which carries R371 EQP; SCH14 into R423 (it is the general statement attr-standing-waves already proved in scratch).
- ONE-LINE candidates kept OPEN MATH with the flag, for the minimum-chain audit: R444 HADD-ALGEBRA, R498 CARRIED-CONVERSE, R515 GC-RATIO, R525 STATIONARY-BRANCH.
- R027 CFU-SOUND: insight 6 of v0.1 calls "it draws among the options Granularity leaves" DERIVED (`positive_odds_iff`); collapse-fusion says the step to SOUND is not written. The comparison is one reading for the Collapse's audit (S9).
- No watering down (physics rule 9): no row was weakened; no candidate settled a row; every DERIVED part names its carrier.

**Premises and laws.** The pass rests on none of its own: it reports A3 (an axiom), H1 (a hypothesis) and the UNTRACED premises its rows name. Every sentence of this file, the ledgers, the new insight entries and the page is the pass's own restatement (IMPORT until checked); the author's words are quoted with their message numbers or dates. Nothing here says whether any two spaces pair to zero.

## 7. Token use

About 270,000 tokens of the 350,000 budget (an estimate from the context in use at the end of the run).
