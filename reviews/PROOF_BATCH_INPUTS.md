# PROOF_BATCH_INPUTS: the proof batch sized from the register after wave 8

**State:** written by WAVE-PASS-8, Sun Dec  6 15:47:45 PST 2026 (by `date`; the 2026 Laptop), by `TR\reviews\WAVE-PASS-8_work\batch_inputs.py` from `TR\plan\OPEN_PROOFS_REGISTER.json` (after wave 8's merge), `TR\plan\FROZEN.json`, `TR\library\LEDGER_*.json` (version 6), the Collapse list after wave 8, `TR\specs\PROOF_BATCH_NOTES.md` and `TR\specs\FIRST_PASS_PAGE_FIXES.md`. Numbers only. It writes and launches no proof (the author's hold, msg_1449, lifts when this pass returns), and it recommends nothing beyond the order those files already give (quoted in section 6). The minimum-chain audit it sizes is the standing addition of msg_1441 in `specs\THEORY_STEP_BRIEFS.md` (WRITE / ONE-LINE / ALREADY / NOT NEEDED; only WRITE goes on), with `GR-Dec 3\reviews\MIN-CHAIN-DOC5.md` as its model.

## 1. The register's numbers

Distinct statements: **872**. By verdict: OPEN 698, ALREADY 106, REDUNDANT 29, SPECIFIC 25, NOT NEEDED 14.

OPEN by group (25 groups):

| Group | OPEN rows | Kind of wait |
|---|---|---|
| W | 216 | placement only (proved in scratch, or frozen) |
| MATH | 109 | mathematics |
| SOURCES | 76 | a source or an observation to read |
| OUTCOME | 38 | a missing step |
| OVERLAP | 31 | a missing step |
| ADMISSION | 28 | a missing step |
| FORMS | 28 | a missing step |
| WHOLE | 18 | a missing step |
| STEP | 17 | a missing step |
| MOMENT | 17 | a missing step |
| OFFSET-ACC | 15 | a missing step |
| RULERS | 15 | a missing step |
| FORWARD | 14 | a missing step |
| ODDS-FORM | 13 | a missing step |
| STORES | 13 | a missing step |
| BETWEEN | 10 | a missing step |
| READING | 10 | a missing step |
| BOUNDARY | 7 | a missing step |
| PHYS-DERIV | 6 | a physics proof beside a Lean proof |
| IMPORT-SR | 4 | a missing step |
| REACH | 3 | a missing step |
| GRAVITY-ENTRY | 3 | a missing step |
| COMPARISON | 3 | a missing step |
| H1 | 2 | a missing step |
| TRIP-PHASE | 2 | a missing step |

Of the 698 OPEN rows: 291 wait on a missing step (the groups other than W, MATH, SOURCES and PHYS-DERIV); W 216, MATH 109, SOURCES 76, PHYS-DERIV 6. Owed items that are not proofs, registered apart (`owed_not_proofs`, never in these numbers): 35.

## 2. The OPEN rows that are mathematics or placement only (what the minimum-chain audit would read)

325 rows: group W 216 (of them 69 are FROZEN.json statements keyed FRZ:) and group MATH 109. The root each would live in is read by one rule, stated here so it can be checked: a row whose text (statement, state, note, missing step, Lean names, sources) names only ROOT-G's marks (ROOT-G, gemini, General/, Proofs/, Gemini/, lean-proofs, a gr-site tag) is ROOT-G; one that names only ROOT-L's marks (ROOT-L, patterns, Patterns/, Pilot., Quarks, ParticlePatterns, CollapseFromObservation, particle-reconstruction, GeneralBatch, CensusEd, MinimumScale.) is ROOT-L; otherwise its holder document decides (gr-*, cosmo-*, cosmology-list and unify-gravity to ROOT-G, every other to ROOT-L). It is a reading, not a placement decision.

| Root | Sub-kind | Rows |
|---|---|---|
| ROOT-G | MATH, pure mathematics to state or prove | 5 |
| ROOT-G | W, frozen statement (FRZ) | 18 |
| ROOT-G | W, proved in scratch or a call chain | 17 |
| ROOT-L | MATH, pure mathematics to state or prove | 104 |
| ROOT-L | W, frozen statement (FRZ) | 51 |
| ROOT-L | W, proved in scratch or a call chain | 130 |

Per root: ROOT-G 40, ROOT-L 285. How the root was read: ROOT-G by its holder document 35; ROOT-G named in the row 5; ROOT-L both roots named; by its holder document 1; ROOT-L by its holder document 231; ROOT-L named in the row 53.

## 3. The rows the batch cannot close

**On the author's Collapse answers** (the Collapse list after wave 8, its questions by number; a row waits on a question when the list names it under that question). OPEN rows waiting on at least one question: **51** distinct.

| Question | Its short name | OPEN register rows waiting | All register rows it names |
|---|---|---|---|
| 1 | ChanceMerge: the chance of merged shares is the sum of their chances | 8 | 8 |
| 2 | SEPARATE: the Collapse acts on each internal space separately | 3 | 3 |
| 3 | Which reading a collapse keeps on each internal space (and, on flavour, which signed readings it changes) | 6 | 6 |
| 4 | ROLLS-OCCUR: a roll occurs at the wave that collapses | 4 | 4 |
| 5 | NONNEG-BIND: no entry of a body is negative | 4 | 4 |
| 6 | How a collapse groups its outcome into outgoing wholes | 3 | 3 |
| 7 | C2: every wave nonzero everywhere | 3 | 3 |
| 8 | ISO, SYM and CONN: the Collapse's pairing across separated bodies | 4 | 4 |
| 9 | The registration floor ε | 6 | 6 |
| 10 | What the Collapse compares, and when it registers a change (A3's comparison, A4, A8) | 5 | 5 |
| 11 | ATTACH and PERSISTENCE: every incoming piece ends attached to the outcome | 4 | 4 |
| 12 | Event numbers from the squared comparison | 1 | 1 |
| 13 | CHANCE-LOCAL: the odds of an option read only what is at that option | 1 | 1 |
| 14 | Carriage: what carries a whole's waves, a receiver's energy among them, from one frame to the next | 1 | 1 |
| 15 | Spectator identity | 0 | 0 |
| 16 | One amplitude per species | 0 | 0 |
| 17 | EXIST-ALL: a wave that exists for one reader exists for every reader | 1 | 1 |
| 18 | FRAME-CONVERSE: every change of observer is a turn after a change along one line | 1 | 1 |
| 19 | No drive between collapses | 1 | 1 |
| 20 | SA-6: light at C for each observer at its own place | 0 | 0 |

**On an observation:** 102 OPEN rows whose kind is OBSERVATION (OBSERVATION decides), by group: SOURCES 68, FORWARD 8, FORMS 5, ADMISSION 4, BETWEEN 3, OUTCOME 3, WHOLE 3, STEP 2, MOMENT 2, STORES 2, OFFSET-ACC 1, ODDS-FORM 1.

**On a source:** 8 OPEN rows of group SOURCES whose kind is not OBSERVATION (a source to read at full precision, or a premise to trace at its source).

Together, distinct: **154** OPEN rows (on a Collapse question and an observation both: 7; on a Collapse question and a source both: 0).

## 4. The items already queued

`specs\PROOF_BATCH_NOTES.md`: **7** items. `specs\FIRST_PASS_PAGE_FIXES.md`: **6** items. Each by its first words:

- PROOF_BATCH_NOTES: The round-3 core files hold statements CHECK-FREEZE-ROUND3-A/B said not to freeze (not in FROZEN.json): e.g. whole_action_same, whole_action_same_ball…
- PROOF_BATCH_NOTES: Each built page's Lean audit (ON CHAIN / STEP / DUPLICATE / SPECIFIC / UNUSED) is the input of the batch's minimum-chain and specific-case audits; wav…
- PROOF_BATCH_NOTES: quark-up (wave 5): the Lean `annihilation_count` carries a ROUNDED proton energy (rule 11: an error to report); its result is unchanged at full precis…
- PROOF_BATCH_NOTES: pattern-spin (wave 6): the PUBLIC read-back `spin_owner_differences` (and the earlier page) uses the neutron's printed 939.5654219 MeV; census edition…
- PROOF_BATCH_NOTES: RULE 11'S SCOPE (msg_1450, 6 Dec: "Only load bearing calculations need full precision."): for the two rounded inputs above (quark-up's `annihilation_c…
- PROOF_BATCH_NOTES: R499 F.CLOCK.timelike (a flavour reading that changes in flight needs E_* > 0): particle-electron-neutrino (wave 7) wrote it WEAKER than its SPEC ("ne…
- PROOF_BATCH_NOTES: Census certificates (pattern-charge-coupling: 3 x 1,196 `rNNNN_receiver` + counts; the same on every unrouted space and edition) are instances of one …
- FIRST_PASS_PAGE_FIXES: space-charge-coupling (wave 3): the SPEC's "spectator A_E = 1" is not on the page (the builder did not read its source line): read the source line and…
- FIRST_PASS_PAGE_FIXES: space-gravitational-coupling (wave 3): Figure A not drawn (listed for a figure pass).
- FIRST_PASS_PAGE_FIXES: unify-electrostatics (wave 5): CC3 (one strength for every pair) is carried as owed because the reduction behind it was never read at its source: read…
- FIRST_PASS_PAGE_FIXES: space-colour (wave 3): about 30 cited statements it marks "not public" are identical in the public particle-reconstruction repository at tag v1.2.0 (f…
- FIRST_PASS_PAGE_FIXES: pattern-inertia (wave 6): Figure C not drawn (waits for c1's T1, after the proof batch).
- FIRST_PASS_PAGE_FIXES: pattern-charge (wave 6): THE AUTHOR'S DECISION ON P1 (msg_1450, 6 Dec): option (b). Put the published page's two toy calculations (the CMS 1 fb cross …

## 5. Statements proved in scratch and not yet frozen

`plan\FROZEN.json`: 202 statements; by root (read from each row's placed path or frozen file, else its holder document) and state: ROOT-G | frozen 21, ROOT-L | frozen 107, ROOT-L | placed 44, ROOT-L | proved 2, ROOT-L | verified 28.

Register rows of group W that are not FROZEN.json statements and none of whose Lean names is in FROZEN.json (proved in scratch, or a call chain of proved statements, not yet frozen): **107**; by root (the rule of section 2): ROOT-G 16, ROOT-L 91. W rows not keyed FRZ: with at least one Lean name in FROZEN.json: 40. (FULL_SEQUENCE_PLAN step 6 names 147 statements proved in scratch; the register's numbers are of rows, and a row may hold several statements.)

The statements wave 8's hand-backs name as proved in scratch (or frozen), each against FROZEN.json and its register row:

| Statement | FROZEN.json | Register row |
|---|---|---|
| `sum_fixes_no_part` | not in FROZEN.json | R777 SUM-FIXES-NO-PART |
| `sole_part` | not in FROZEN.json | R777 SUM-FIXES-NO-PART |
| `whole_charge_range` | not in FROZEN.json | R446 WHOLE-CHARGE-RANGE |
| `domain_tests_general` | not in FROZEN.json | R053 TRIP-DOMAIN; R264 C3-DOMAIN |
| `fractionalSignal` | not in FROZEN.json | R748 FRACTIONAL-SIGNAL |
| `no_outcome_without_totals` | not in FROZEN.json | R132 DECAY-TOTALS; R224 NO-OUTCOME; R787 D2-STABLE-IFF |
| `stable_iff_no_separating_option` | not in FROZEN.json | R132 DECAY-TOTALS; R253 STABLE-PARENT; R787 D2-STABLE-IFF |
| `rest_invariant_superadditive` | not in FROZEN.json | R627 AOE-C1 |
| `anchorCoordinates` | not in FROZEN.json | R719 ANCHOR-COORDS |
| `viewer_depth_along_light_path` | not in FROZEN.json | R671 UG-1 |
| `moment_updated_share` | not in FROZEN.json | R671 UG-1 |
| `boundary_from_total_overlap` | not in FROZEN.json | R671 UG-1 |
| `own_length_and_registration` | not in FROZEN.json | R671 UG-1 |
| `response_overlap_threshold_and_registration` | not in FROZEN.json | R671 UG-1 |
| `clock_map` | not in FROZEN.json | R672 UG-2 |
| `free_family_edges` | not in FROZEN.json | R672 UG-2 |
| `own_depth_reading` | not in FROZEN.json | R672 UG-2 |
| `depth_on_own_clock` | not in FROZEN.json | R672 UG-2 |
| `join_of_own_surface_and_registration_edge` | in FROZEN.json (frozen) | R168 FRZ:join_of_own_surface_and_registration_edge |
| `fixed_energy_path_to_partner` | not in FROZEN.json | R600 MIX-C2 |
| `neutral_at_every_time_iff` | not in FROZEN.json | R601 MIX-C3 |
| `unrouted_no_reading` | not in FROZEN.json | R745 UNROUTED |

## 6. The order the files already give (quoted; nothing added)

- `specs\FULL_SEQUENCE_PLAN.md`, step 6: "Then one batch: the minimum-chain audit, WRITE only, freeze, check, place (the 147 statements proved in scratch included), and the audit that none is a specific use case."
- `specs\THEORY_STEP_BRIEFS.md`, standing addition of 6 December 2026, 06:56 PST (msg_1441): "before any NEW Lean proof is written, frozen, checked or placed ...: a minimum-chain audit of the pending statements against the results they serve. ... Only WRITE goes on."
- `specs\PROOF_BATCH_NOTES.md`, on R499: "Settle it first in the batch, then restore \"has\" on particle-electron-neutrino, space-flavour 3.11 (iii), attr-mixing and every page that names R499 (R579 waits on it)."

Words: every sentence here is the pass's (IMPORT until traced); no premise of physics is used; nothing here says whether any two internal spaces pair to zero.
