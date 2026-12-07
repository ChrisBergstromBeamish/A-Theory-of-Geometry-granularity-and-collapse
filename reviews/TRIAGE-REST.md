**State: DONE, Monday 7 December 2026, written from 05:00 PST (by `date`; reading from 04:45 PST). THEORY_COMMON read; GR_PROMPT.md read; PHYSICS_RULES.md items 7 to 14 read (handed at start); PREMISE_RULE.md, PROOF_GATE.md, PHYSICS_IRON_MAN_PROTOCOL.md, WORDS.md, COMMON_RULES "Words", the article template read.** Scope: Part I (ten rows), Part III (seventeen rows), Part IX (`cosmology-list`, the four `cosmo-*` SPECs, `cosmo-closure`'s derivation), Part X (no pages: its data are this file and `hk-gaps`), Part XI (seven rows), Part 0 where it carries physics (none of its own). Sorted: 315 open register rows that wait on a row of this scope, 114 owed items that stand only in the SPECs, 35 owed items that are not proofs. Pending, noted where they bear: DERIVE-TH-AND-SMALL (no file yet in `docs\cosmology-list\derive\`); DERIVE-TURNING-BODY (first version on file, written 04:45 PST, its check owed). No sub-agent, no Codex, no Lean; no file changed but this one. Finished 05:04 PST (by `date`); `GR\project\tools\check_words.py`: 0 in our own sentences, 0 in Lean names, 9 in the author's quoted words. NEXT: the controlling session's.

# TRIAGE-REST: the open items of Parts I, III, IX, X, XI (and Part 0 where it carries physics), sorted, with their fundamental gaps

The author (7 December 2026, msg_1496): "I guess our main goal right now is to ensure we're not sweeping under the rug a fundamental lack of understanding about a key peice of the physics. As long as we're not doing that, we can continue running the process and answering questions as they surface." And (msg_1497): "Let's do this for the entire body of physics we're building. So, all the sections (not just the three objects)."

Nothing here is derived. Every sentence that is not a quotation is this triage's (UNTRACED as physics); it sorts what the files say and tallies it.

---

## 0. Sources, method and the numbers

**Read.** `README.md`, `register.json`, `plan\DOCUMENTS.json`; `plan\OPEN_PROOFS_REGISTER.json` (after_answers3, written Mon 7 Dec 03:28 PST: 902 rows, 35 owed items that are not proofs); `library\CENTRAL_INSIGHTS_v1.0.md` (the table at a glance, entries 91 to 100, S5); the SPEC of every row in scope (its "What remains", its four lists, its "not yet understood" section and "For the author"); the state lines and the "stops" sections of today's derivations (section 1); `cosmo-closure\derive\PART_B_CLOSURE.md` and `reviews\CHECK-COSMO-CLOSURE.md` (state and alarms); `plan\04_QUESTIONS_FOR_CHRIS.md` Part A; `plan\QVET_1.md` (SC-b1 to SC-D5); `GR\FOR_CHRIS_WHEN_HE_RETURNS.md` (NU-11, R16-32, R17-08); the author's archive (`GR\chris_words\`, to msg_1497, and the 12 November archive) by keyword; the published pages' visible text of Documents 3 and 5 to 12 (`GR\docN\page_visible.txt`) for the tallies of section 6. Roughly 0.35 M characters read; the large files (the register, the insights, the SPECs) were read through scripts that pull the sections named, never whole.

**How a row's class was set** (script `classify.py` in the scratchpad, then each override read by hand):
- the register's group W (proved in scratch, or a call chain) and PHYS-DERIV: **(D)**;
- group MATH: **(D)** where the state says PROVED, CHECKED AND FIXED, frozen or derived and checked; else **(B)** (pure mathematics, no premise of physics missing);
- group SOURCES: **(B)** (a reading at full precision), except where the row is a physics question or waits on an observation not on file (then **(C)**);
- group RULERS: **(B)**: the method is settled (THEORY_COMMON 2a, the author: "We already showed this, it's just f dot dr."), except rows that wait on another derivation;
- every group whose missing step is a central insight (OVERLAP, ADMISSION, FORMS, OUTCOME, WHOLE, STORES, FORWARD, READING, TRIP-PHASE, REACH, IMPORT-SR, STEP, MOMENT, OFFSET-ACC, BETWEEN, GRAVITY-ENTRY): **(C)**, naming what it waits on and whether that is one of the three objects' items; each row read against its "missing" field, and the rows that can be derived now on inputs on file moved to (B) (listed in section 3).
- A row that serves several parts is placed once, in the first of I, IX, III, XI that it serves.

**The numbers** (each item in exactly one class):

| Part | (A) the author's | (B) derivable now | (C) waiting on another item | (D) a proof to write | total |
|---|---|---|---|---|---|
| I (register rows) | 0 | 6 | 4 | 33 | 43 |
| I (SPEC only) | 5 | 28 | 16 | 23 | 72 |
| III (register rows) | 0 | 49 | 100 | 81 | 230 |
| III (SPEC only) | 2 | 2 | 2 | 0 | 6 |
| IX (register rows) | 0 | 7 | 7 | 2 | 16 |
| IX (SPEC only) | 2 | 9 | 12 | 1 | 24 |
| XI (register rows) | 0 | 9 | 10 | 7 | 26 |
| XI (SPEC only) | 6 | 4 | 2 | 0 | 12 |
| 0 (owed items that are not proofs) | 2 | 0 | 0 | 0 | 2 |
| **All** | **17** | **114** | **153** | **147** | **431** |

By part: Part I 5 / 34 / 20 / 56; Part III 2 / 51 / 102 / 81; Part IX 2 / 16 / 19 / 3; Part XI 6 / 13 / 12 / 7; Part 0 2 / 0 / 0 / 0.

Not in the table: (i) 69 register rows in scope already closed by a verdict (ALREADY 50, SPECIFIC 11, NOT NEEDED 7, REDUNDANT 1: `plan\OPEN_PROOFS_REGISTER.json`, column verdict); (ii) 32 of the 35 owed items that are not proofs (METHOD, TEXT, DATA: checks, programs, readmes, moves, dumps), which carry no physics and can all be done now (the other 3 are AUTHOR items, placed in (A)); (iii) about 40 page and file items in the Part I SPECs (status words "not yet public", stale pointers, the next-edition lists NR-n, the Appendix A objections U-n, the reframed titles), held by the author's word: The author (5 December 2026, msg_1389): "I want to focus on physics, not editing. This is a standing rule until we finish the first pass of all our docs."

Of the 17 (A) items, 4 bear on physics (section 2.1); 13 are scope, release or layout choices (section 2.2).

---

## 1. Today's checked derivations, accounted for before anything is called open

| Derivation | Row (holder) | State | What it moves here |
|---|---|---|---|
| DERIVE-CLOCK-EXIST | R266 (`gr-field-equations`, Document 6's NU-7; `gr-compared-our-definition`) | CHECKED AND FIXED (CHECK-HOLD-G) | Existence of one clock rate, above zero and below one, for every distribution: (B) to (D). Its Lean is BLOCKED by a Mathlib gap (the Green's function; insight 94), with LO-14 and LO-15. |
| DERIVE-SPAN | R281 (held by `gr-doc5-at-once`; member FCE08) | CHECKED AND FIXED | Document 5's H4 derived (insight 97): (D), the card to the freeze. COL-OPEN stays a named hypothesis. |
| DERIVE-WWW | R286 (`geometry-where-when-what`, outside this scope) | CHECKED AND FIXED | R077 here: A2 does not bear on 3.5 (5); ONE-SUPPORT stays UNTRACED. |
| DERIVE-FORM-KEPT | R902 (`attr-magnetism`) | CHECKED AND FIXED (CHECK-FORM-KEPT) | The register still says "to come": moved to (D). FK-1 and FK-3 now rest on A-1e and L-1e (UNTRACED), so R576 carries more (section 4). |
| DERIVE-GYRO-TURN | none in the register (written after it) | CHECKED AND FIXED, 7 Dec 04:10 PST | Owed and placed in (B): the turn about a flattened still Earth with the measured orbit (its section 9 item 4). The rest-space turn K about a turning body: (C), on DERIVE-TURNING-BODY. |
| DERIVE-EXC-THIRD-CENTRE | R554 (`attr-exclusion`) | CHECKED AND FIXED (CHECK-HOLD-A) | (D). R556 narrowed: rotation does not fix a bound pair's sector where two families lie within 2j. |
| DERIVE-MIRROR-LIFT | R581 (`attr-handedness`) | CHECKED AND FIXED | (D); the cover's onto property stays the named hypothesis `hcov` (Mathlib lacks it). |
| DERIVE-REST-AXES | R585 (`attr-magnetism`) | CHECKED AND FIXED | (D); `turn_law` waits on its Lean statement; the a2 reading rests on COMPAT-P, DERIVED by FK-1 on UNTRACED premises. |
| DERIVE-ORBITAL-SLOPE | R592 (`attr-magnetism`) | CHECKED AND FIXED | (D); P7, IP3, BIND UNTRACED; ACTION (IMPORT) for H's Legendre form. |
| DERIVE-COLOUR-OC-COMPUTE | R488 (`space-colour`) | CHECKED AND FIXED (CHECK-HOLD-P) | (D) for what the computation shows; D-JOINT, PRODUCT-RETURN, Q-READ, M1 = OPL-0177, TRIP-SIGN, TRIP-CLOSED stay UNTRACED. |
| DERIVE-REGISTERED-SECTOR | R524 (`space-charge-coupling`) | CHECKED AND FIXED | (D); EQP2 to EQP4, EQP5 UNTRACED; canonical evolution IMPORT. |
| DERIVE-RECEIVER-ROWS | R526 (`space-charge-coupling`) | CHECKED AND FIXED | (D); same premises. |
| DERIVE-TH-AND-SMALL | `cosmology-list` b1 (T_H), b2 (A7, "what small is"): R843, R064, R668 | **PENDING** (running; no file yet) | Those rows stay in (C), named as waiting on it. |
| DERIVE-TURNING-BODY | Document 6's NU-4, NU-5; GP-B's WE rate | **PENDING** (first version, its check T2 owed) | NU-4, NU-5 stay in (C), named as waiting on it. Its verdict, if the check upholds it, bears on gap 3 of section 6 and on question A-1. |

---

## 2. (A) The author's

### 2.1 Bearing on physics (4)

**A-1 (Part I, `gr-field-equations`, Document 6's NU-11; already on his list, `GR\FOR_CHRIS_WHEN_HE_RETURNS.md`, Part 3; not new).** Document 6 derives the free paths (law (F), `free_path`, `light_path`) only with the statement R: in an arrangement that is the same with every velocity of its entries reversed, the reversal of a free path is a free path. A3.1 to A3.4 as used do not give R: for every number k the force −(H/C²)·a + k(H/C³)(a × v) passes them (Document 6, 3.5 (ii)). Asked "Why is free motion the same forwards and backwards", you wrote (3 December 2026, msg_1243): "They just are. Time symmetry I suppose. My gut feeling is that our definition of conservation laws it too narrow and needs to include this case." Your two sentences can be read two ways, and the mathematics cannot tell them apart, because both give R: **(a)** R is something that just is: an entry of the registry of Things That Just Are, beside the Collapse's entries; or **(b)** the definition of the conservation laws, axiom A3, is to gain an item that includes it. Which did you mean? What each changes: with (a), R is labelled JUST IS, and every chain through the free paths ends at that entry; with (b), A3 gains an item, and R becomes part of the axiom every Part I document starts from. Either way, every result through the free paths (Documents 6, 7, 9 to 12; the cosmology's light paths) stops carrying a HINT. Bearing on it, pending its check: DERIVE-TURNING-BODY finds that R\* (the force law has no direction of time) is a member of a conjunction that Gravity Probe B's WE rate excludes at 31/6 σ (its 5.2); if the check upholds that, the observation says that at least one member of the conjunction does not hold about a turning body, so it matters whether R is a separate entry or a part of A3. Searched: `too narrow|time symmetry|forwards and backwards|time revers|reversib` in `GR\chris_words\` and in the 12 November archive: msg_1243 (the answer quoted), msg_1368 (the causal boundary "extends forwards and backwards", another sense), msg_270, msg_272, msg_282, msg_314, msg_671 (by their titles, other subjects). Catalog: searched "the definition of the conservation laws widened to include free motion the same forwards and backwards"; nearest: MSG:1243, DER:doc6/PATHS_DERIVATION:h4583cdfd. Searched "time symmetry of free paths R derived from the collapse or granularity"; nearest: MSG:846, MSG:935 (neither on R). CENTRAL_INSIGHTS S5 lists R as "a JUST IS candidate in his words, for his word".

**A-2 (Part XI, `lib-axioms` b1; your 04 B2, already asked; not new).** May the candidate edition become the axioms' source, version 0.7? It fixes the text in force for G3, SA-6, EP-1, EP-2 and A3's one holder, and carries SA-4's general form (light's speed in A's units, C·f/√(h(u, u)): AXIOMS-B2 changes 2 and 3, no Lean yet). What each answer changes: yes, every document cites one edition; no (the default), v0.6 stays the source and each document cites both where the published page v0.4 is ahead.

**A-3 (Part IX, `cosmo-unregistered-amounts` w7).** UA3.6 computed on the rows CO-20 to CO-24 is a set of worked examples. The proof gate (point 5) needs your yes by name before any goes in. Default on file: computed in scripts, nothing into the document before your yes.

**A-4 (Part III, `space-charge` D3; QVET_1 SC-D3: "A DECISION FOR HIM").** Do the 37 cards that read back listed data move to `pattern-charge`, `quark-attributes`, `pattern-colour` and the anchors file as checks of observations, and does the three-mode example (shares 2/3, 2/3, −1/3 in one whole) stay as a marked worked example? Default on file (B14): out.

### 2.2 Scope, release and layout (13; no physics turns on them)

Part I: D-H2, your question 7 (when the Lean that is not general leaves the public repository, and where `Setting` lives: `gr-compared-our-definition` c4, `lib-lean`'s Q7); the F2 release texts of Document 11 (checked, they wait on your yes for the release); R17-08 (a docstring, yes or no; with R16-32); Document 9's b1 (the NICER repository's own text on its observer at D and on the Sun's G𝓜; default: left as it is until the first pass). Part III: `space-charge` D1 (the electric article as the template for the six others; your B8). Part IX: the list of four cosmology documents (a proposal; its default is applied: built under their ids, each shown at its publication). Part XI: B10 (one Lean library or two; also owed item N012), B4 (where the new documents live), B7 (Part XI's further entries), B12 (the form of the library pages), B16 (whether "How to test" names the AI products). Part 0: N015 ("100% approval" read as three independent readers per step) and N016 (the verdict sentence a reviewing assistant copies).

### 2.3 Questions that looked like (A) and are answered on file (placed in (B) or (C))

- **"Observable universe": which surface?** The author (20 November 2026, msg_310): "The directly observable universe is the same thing as the event horizon or casual boundary. In this paper, we will just call it "the observable universe"." And, answering the session's sentence that the boundary each particle meets is set by its own energy, the author (16 November 2026, msg_127): "I think this is wrong. My memory says that for a photon, the event horizon is independent of photon energy". Both name each observer's own causal boundary (independent of the quantum's energy), not the edge of what it registers. So this is not a question; see section 7, item 2. Searched: `observable universe` in both archives (msg_310, msg_1381, and 27 other files in the older archive); catalog: "the directly observable universe is the causal boundary"; nearest MSG:310, MSG:228.
- `space-charge` b1 to b7: answered on file (QVET_1 SC-b1 to SC-b7); each is a derivation task DT-1 to DT-8 (DT-1 is in task B21 below; DT-2 is R426, (C); DT-3 is the top frequency, (C); DT-4 waits on X-g, (C); DT-5 is a3, (C); DT-6 is ANTI-REVERSAL's carrier, (C); DT-7 is R467, (B); DT-8 is the Forms, (C)).
- The rest-energy question d1: the author (3 December 2026, msg_1214): "For now, we don't know how the universe encodes the rest energy. ... The full proof will require several hundred pages and additional physics."; then (6 December 2026, msg_1446) "2. yes" to bringing it back in scope for the part the overlap needs. So R001 is (C), on the overlap's quantity.
- The weak mechanism (R006, R609, R610): set aside by the author's word until gravity and the strong force are finished: (C).
- `cosmology-list` b1 (T_H) and b2 (A7): with the author since 4 to 5 December ("This is for you to think about, not a yes or no."; "Honestly, I'm not sure.", msg_1385), and now under DERIVE-TH-AND-SMALL: (C), pending.
- A4 (the wave's motion between collapses), A5 (the spin sixths), A2 (a distance between quarks): held outside this scope (`object-geometry`, `pattern-spin`, the forces rows); the rows here that wait on them are (C).

---

## 3. (B) Derivable now: the tasks

Each task: its items, its inputs (all on file), its question. The physics instructions, the proof gate (G1 to G10) and THEORY_COMMON bind every one; every task touching general relativity is Claude's; a comparison runs only in Documents 7 and 8, never inside Document 6 (msg_1190: "Don't even compare. If you do that, you might drift.").

**Part I**

- **B1 RULERS-NONROUND** (the author's method). Items: R093 RULERS-GEN (Document 6's NU-1, CU1); R864 ONE-CENTRE-GENERAL; R865 N-FACTOR-CLOCK; R842 NO-OBSERVER-AT-INFINITY (`gr-field-equations` a5). Inputs: `bridge_between_two_places`, `joined_rods_from_bridge`, `superposition_and_point_amount` (`hrep` named), `GR\doc6\derive\BRIDGE_PROOF.md`, `RULERS_BY_POINT_AMOUNTS.md`, the author's msg_1228, msg_1229, msg_1244 (HINT). Question: the lengths the platforms' rulers read between places of an arrangement that is not round, the clock factor of N bodies, and law (T) restated with the bridge's ratios only; how far the mathematics carries it. Never "not yet understood" of the rulers.
- **B2 EVERY-MOMENT** (CO3). Items: R840 GAP-6; R841 STUB-AT-ONCE-5; Document 6's "Every moment" items (the work step when f changes in time; the form of ∂_T f; the metric and the paths at every moment). Inputs: Document 5's Theorem A, Corollary A3, `at_once_from_energy`, `clockStep_from_conservation`, OE-2 with its exchange term. Question: the law each observer writes at every moment of an arrangement that changes, and the quantum's exchange with the entries that change on its way.
- **B3 DOC5-N-CLOCKS.** Items: `gr-doc5-at-once` a3 (Theorem A at N clock rates, O2), a4 (a momentum reading in one observer's units; Theorem B′ at N clock rates, O3), a5 (Theorem T in the families' times, O4), a6 (the onset at a separated site, O5), a7 (a free family's shared time, O6). Inputs: as that SPEC names them (DT-8 (iii) with CHECK-DERIVE-T 5.4, `moving_observer_reads`, DT-2, B2 `faller_split`, R1, R2, `onSharedTime` UNTRACED). Question: each statement for N bodies of any form and any clock rates; where it stops, the exact statement not yet understood.
- **B4 CAUSAL-BOUNDARY-GENERAL.** Items: `gr-doc10-causal-boundary` a2 (the join, OE-4, at the full class), a3 (P12: the area of a surface read by an observer in motion), a4 (the exponent j); `gr-doc11-beyond` a3 (the general class of 3.7 (ii)'s meeting), a4 (msg_629's premise with msg_631 and msg_969). Inputs: OE-4 `own_length_and_registration`, CHECK-OVERLAP-EDGE C6, C7, `carrier_at_place`, `moving_observer_reads`, Document 6, 3.6 (b) to (d), (I4). Question: as the SPECs state them; the two surfaces kept apart in every sentence.
- **B5 PAST-Z.** Items: R851 NU-8 (what the conservation laws give where no observer can be on a platform); `gr-doc11-beyond` a8 (NU-1, NU-5: R_V = 0 and the regional law past Z), a5 (NU-13 for N bodies), a7 (NU-4, NU-6, NU-7, NU-14 for rulers that are not flat; NU-15), c6 (NU-6, the residue where dF = 0). Inputs: A3.2, `moving_observer_reads`, `isotropic_profile_deformation`, PAST_ZERO PZ-5, PZ-13, GAP-PZ-2, `residue_same_along_zero_set`. Question: A3.3 in its moving form with no platform at the place, and what it gives past Z.
- **B6 COMPARISON** (comparison side, IMPORT, in Documents 7 and 8 only). Items: R854 N-1; R850 Einstein's t^λ_σ on a solution through a change; `gr-definition` N-2 (whether ∇_μT^μν = 0 gives f·m = 𝓜 for a source given by a model of matter), N-3 (an exact statement of the N-body metric first); `gr-compared-our-definition` T.2.3 (an exhibit of a printed inside solution, a source). Inputs: his printed lines (EXHIBIT files), `FieldEquationsCompared.lean`, `StillSolutions`.
- **B7 REAL-SYSTEMS.** Items: `gr-doc12-real-systems` a3 (R-b for every slope), a10 (NU-5: sharper bounds), a9 (NU-3, the part outside the content), a12 (one stored value per threshold, physics instruction 11), a7 (the NICER pulse profiles with the fixed number's clock rate and paths). Inputs: `mercury_cassini_every_bounded_rulers` and its file, REV-16 MC2, `rall4`, CHECK-RALL, the fast pulse-profile repository.
- **B8 PART-I LOOSE ENDS.** Items: `gr-doc9-round-star` a3 (GO-1 across a surface where the clock rate and the rulers have fewer derivatives) and c3 (`reference_from_build_order`, its statement first); `gr-definition` CE3 (the pure placement law, Document 3's NU-8); `gr-compared-einsteins-definition` T.2.2 (the rulers under the fixed number; no result waits on it).
- **B9 PART-I SOURCES.** Items: R855 NICER-CLOCK (`gr-benchmark` a4); Document 2's gap 3 (a published English translation of 18 and 25 November 1915; (70a)'s coefficient in a second copy of page 819); `gr-doc12-real-systems` a8 (the turning of Sirius B, 4U 1820−30, EXO 0748−676; whether the Mercury ranging and Cassini Doppler data are public). Every digit with its uncertainty and unit.

**Part IX**

- **B10 COSMO-EDGE** (DERIVE-COSMO-EDGE). Items: R835 IX-1 (i) to (vi) in the general case; STOP-A tested for one point amount that represents N (msg_43); R836 the G2 search for `registered_edge_in_bridge_ratios`; R846 the depth convention (both stated, each with what it gives); `cosmo-registered-edge` a6 (the deciding observations at their sources). Inputs: EDGE-CLOCK, OVERLAP-EDGE, COLLAPSE-DOMAIN at their checked states with every correction; F6.21. D8 is a HINT: every result here is stated on it, by name.
- **B11 COSMO-SHIFT-AND-START.** Items: `cosmo-shift` a1 (DERIVE-SHIFT) and a2 (the G2 search for c1); `cosmo-earliest-registered` a1 (DERIVE-EARLIEST-FORM), R839 (the G2 search for c6), w4 (the future half, with Document 5's at-once law). Inputs: Documents 6, 10, 11; IX-1's R3.R; OE-2; `moving_observer_reads`; SA-6.
- **B12 COSMO-ROWS.** Items: `cosmology-list` a4 (the 29 observation rows at their primary sources, each labelled raw or with its model named); `cosmo-unregistered-amounts` a1 (DERIVE-UNREGISTERED) and a2 (ROWS-UNREGISTERED); R837 FILTER-NO-LINE (pure mathematics, frozen as `cosmo-shift` c4).

**Part XI**

- **B13 ANCHOR-SOURCES.** Items: R288 E-SOURCES, R862 ANCHOR-SOURCES, R698 INVENTORY-ANCHORS, R706 QUARK-CONSTANTS, R863 PRINTED-OR-HELD (carry the more digits with their source, physics instruction 11). G as CODATA 2022 prints it, "6.674 30(15) x 10-11 m3 kg-1 s-2".
- **B14 ANCHOR-PHYSICS.** Items: R857 MILLIKAN-GAP (which premise carries the distance below ħ; insight 72); R466 STEP-RELATION (Δ = κ_Q s_Q traced); R443 ANCHOR-CONSTANTS (whether a derivation within scope fixes the constants the anchors leave); `lib-anchors` a6 (levels 2 to 4, with DO-1 and IO-1 to IO-3 rebuilt); R529 CC3 (a relation from g to the measured electric strength).
- **B15 AXIOMS-CONSISTENCY.** Items: `lib-axioms` a4 (the consistency rerun of SA-1 to SA-8, FD, (L) and REGION-ACTION against the core: any contradiction is a high-level alert, told at once), a5 (the borrowed-physics procedure written once), a8 (the read-only gate audit of the 86 FIRST VERDICT ONLY rows and the 26 NOT GENERAL); R866 MODES-DECIDABLE.

**Part III**

- **B16 SPIN-SPACE MATHEMATICS.** R470 SPIN-MULTIPLET, R473 SQUASHED, R474 TURN-SIGNS, R475 LAPLACE-BELTRAMI, R586 M4-SPIN-MULTIPLE. Pure mathematics on the three-sphere and SU(2); inputs as each card states.
- **B17 FLAVOUR CARRIED CLOCK.** R492 PHASE-SAFE, R493 CARRIED-ACTION, R497 FREE-QUAD, R498 CARRIED-CONVERSE, R500 CARRIED-STORE (the check: MX-P05's clock half an instance of `moving_observer_reads`; whether anything on file carries H = γE_* for a carried energy).
- **B18 MIXING READINGS.** R494 TAG-SHARE, R495 TIMING-INVARIANT, R496 PROFILE-MATRIX, R607 KAMLAND-CLOCK (a substitution with observation rows).
- **B19 QUARK-ATTRIBUTE ALGEBRA.** R444 HADD-ALGEBRA, R445 HADD-COUNTER (a general counterexample), R447 DELTA-INVERSE, R451 THIRD-ROOT.
- **B20 GRAVITATIONAL COUPLING.** R515 GC-RATIO, R516 GC-MODES-VI, R517 GC-CYCLE-MEAN, R518 TIDE-EACH (step 4: the neighbouring straightest paths read on each observer's clock and rulers), R519 RELEASE-STORE (`free_amount_constant_from_conservation` widened to a carrier whose rest amount changes on its own clock).
- **B21 CHARGE AND ITS UNIT.** R464 EL-ORDINARY-CLASS, R534 COMMON-READING, R535 TWO-CONSTANTS, R105 KE-STATE (which K_E state a whole holds), and `space-charge` DT-1 (which constraint, if any on file, separates SEL-01's electric Form from the common-rest-frequency action, ratio 4 against 5/2; first step: SEL-01's list against the author's selector file, msg_1077 "probably true, but unverified"; if none, name the observation that would).
- **B22 HANDEDNESS AND MAGNETISM MATHEMATICS.** R280 ROW50-F, R572 WU-ABSTRACT, R575 SL2C-CHANGE, R583 M1-STOKES (one `sorry`, true by the check's argument), R593 P7-LAB (the clock step carried along the path).
- **B23 EXCLUSION AND THE AMOUNT.** R555 EXC-CHANNEL-D (every D, every lattice), R261 A63-EXIST, R501 INERTIA-ADMITTED (on D-SPACE, stated as its hypothesis), R580 NU-NUBAR.
- **B24 ONE WHOLE, TYPED; DT-7.** R433 WHOLE-DESC (typing on frozen inputs; the two choices at the freeze, one clock or one per space, stated with what each gives), R435 DERIVE-WHOLE (GEO-X-11's physics stays UNTRACED), R467 DT7-SHARPEN (each space's energy as an entry of the complete amount, through totals only).
- **B25 PART-III SOURCES.** R539 UEC-SOURCES, R561 EXC-SOURCES, R597 AMG-SOURCES, R612 MIX-SOURCES, R635 LIGHT-ENCOUNTERS.
- **B26 PART-III READINGS.** R429 COMBINED-ROWS (the fibre test on the seven rows' actual preparations), R485 HOLONOMY-BRIDGE, and DERIVE-GYRO-TURN's owed turn about a flattened still Earth with the measured orbit.

---

## 4. (C) Waiting on another item

Grouped by what they wait on. "Object item: yes" means the blocker is one of the three objects' items (the TRIAGE-OBJECTS scope).

| Waits on | Object item? | Rows (part) and SPEC items |
|---|---|---|
| The internal spaces' Forms: selectors for six of seven spaces; the pairing between spaces (GEO-X-17); X-m | yes: Geometry | R101, R102, R104, R107, R453, R454, R458, R528, R558, R562, R608, R625, R632, R462, R623, R624 (III); `space-charge` DT-8 |
| Granularity's admission on K_C, K_F, K_I, K_G, K_E: TRIP-DOMAIN (D-SPACE or D-JOINT), the turn that reads each attribute (J_a) | yes: Granularity | R045, R053, R055, R431, R476, R477, R479, R536, R556, R560, R628, R636 (III) |
| The form of the Collapse's outcome (N5, X-14, X-21, JOINT, COLLAPSE-FORM; the author, 6 December: "It's a property of collapse, and we haven't audited collapse yet.") | yes: Collapse | R067, R077, R478, R487, R557, R559, R618, R619, R661 (III); R845 (IX); R789 (XI) |
| X-g: one whole given its state on all seven spaces at once; SHARES | yes: Geometry, with Granularity and the Collapse | R436, R437, R441, R455, R456, R459, R537, R596 (III); `space-charge` DT-4 |
| OV-QUANTITY (R012): the overlap as a quantity in M3,1 and on each internal space | yes: Geometry | R002, R010, R427, R594, R595, R620, R621 (III); R001 (I, for the part msg_1446 brings back) |
| A body's stores: ownership, each store's clock and momentum (A3-M per store), NONNEG-BIND, zero stores | yes: Collapse and Geometry | R442, R502, R503, R504, R505, R637 (III); `gr-definition` CE2 (A3-M with a fixed number, UNTRACED, under M1 only) |
| A forward map from an internal wave to an instrument reading (insight 41) | yes: Collapse or Geometry | R486, R491, R530, R538, R615 (III); R728 (XI) |
| a3: an internal wave keeps the whole's clock (`object-geometry` a3, G-g) | yes: Geometry | R097, R468, R499, R511, R579, R589 (III) |
| S-I and what "3,1" carries (GEO-T-3, "To define"); special relativity at a place still IMPORT | yes: Geometry | R113, R576, R577, R584 (III) |
| DT-2: the Geometry's definition of one trip's multiplier | yes: Geometry | R426, R622 (III) |
| C2 / OCCUPY in mathematics (the author's word, msg_1460: every wave nonzero everywhere in the causal universe) | yes: Collapse | R099, R439 (III) |
| How an offset of the odds per collapse becomes an acceleration; the momentum document | yes: Collapse with Granularity | R022, R578 (III) |
| Whose time a collapse's moment is (COL-10, TM-3; insight 86 on MEET, EXIST-T) | yes: Collapse | R081 (III); R083 (XI) |
| ANTI-REVERSAL's carrier: which reversal reading is physical (G4's imaginary distance, DT-6) | yes: Geometry | R460, R616, R617 (III) |
| Granularity's top frequency, T_H, A7: DERIVE-TH-AND-SMALL (pending) | yes: Granularity | R064, R843 (IX); R668 (XI); `cosmology-list` b2; `cosmo-earliest-registered` w5 (the value); `cosmo-closure`'s candidate E_cap·s(T)·T = ħ (UNTRACED, not adopted) |
| D8 and ε from Granularity and the Collapse (the author, 3 December, msg_1241: "This is held by granularity and collapse. You can reference these object and say that we will be releasing a manuscript abou them in the near future") | yes: Granularity and Collapse | R675 (IX); D8 under every Part IX document; `gr-doc10-causal-boundary` d5 |
| Each internal space's energy as an entry; where rest energy sits (R001's d1) | yes: Geometry | R611 (III); `gr-compared-our-definition` T.2.2 (the amount inside each ball inside a round body; SPECIFIC, set aside with d1) |
| A4: the wave's motion between collapses (with the author since 4 December) | yes: Geometry / Collapse | R037 (III) |
| A5: the spin sixths (held by `pattern-spin`) | no (Part VII; the author's) | R457 (III) |
| The weak mechanism, set aside by the author's word | no (Part II) | R006, R609, R610 (III) |
| The gate audit a6 of the forces Lean | no (Part II) | R018 (III) |
| H-P's placement (b3, the Forces triage's `force-gravity-overlap`) and the curvature computed from the waves | partly: the overlap (Geometry) | R005 (I) |
| NU-10: the values of the potential-energy entries of N bodies, which wait on where rest energy sits | yes: Geometry (via R001) | R847 (I); `gr-field-equations` NU-10 |
| The author's manuscript on the centre (msg_1227: "You can make a note that we have a manuscript in the works to explain this. We'll release the manuscript in the next 10 days.") | no (his manuscript) | `gr-field-equations` NU-2; `gr-doc9-round-star` d3; `gr-doc10-causal-boundary` d4 |
| DERIVE-TURNING-BODY (pending) | no (Part I) | `gr-field-equations` NU-4, NU-5; GYRO-TURN's K about a turning body (III) |
| A-2 (B2, the axioms edition) | no (the author's) | `gr-field-equations` T.2.8 (AXIOMS-B2 changes 2 and 3) |
| R093 (B1) | no (Part I) | R853 (I), R480 (III), R861 (XI); `gr-doc10-causal-boundary` a1; `gr-doc11-beyond` a6; `cosmo-unregistered-amounts` w1 |
| R840, R841 (B2) | no (Part I) | R838 (IX); R510, R633 (III, with NU-4); `gr-definition` CE1; `gr-doc10-causal-boundary` a8; `gr-doc12-real-systems` a5, a6 (with R093); `cosmo-earliest-registered` w2; `cosmo-shift` w4, w5; `cosmo-unregistered-amounts` w3 |
| R835 (B10) | no (Part IX) | R111, R844 (IX); `cosmo-unregistered-amounts` w6, w7 (with A-3) |
| `units-distance-velocity` 3.8 (how a distance is read) | Part IV row | `cosmo-shift` w3; `cosmo-unregistered-amounts` w4 |
| `bsm-new-particles` n4 | no (Part VIII) | `cosmo-unregistered-amounts` w5 |
| Document 6's 6.2-D and 6.3 B4; 6.5's free motion | no (Part I) | R859, R858 (XI); `lib-anchors` AN-5 |
| Other rows' cards | no | R275 (space-spin S1's goals), R520 (`space-gravitational-coupling` c4), R521 (its c3) (III) |
| An observation not on file | no | R513, R531, R634, R638 (III); R784, R798, R860 (XI); `lib-anchors`' observation-anchored constants (AN-6, AN-9, the 22, CA-1, CA-2) |

---

## 5. (D) A proof to write

- **Part I (56):** 31 W rows, proved and reviewed or frozen, needing placement and the freeze round only: Document 5's eleven cards (R121 to R131), Document 11's thirteen (R159, R160, R166, R173 to R176, R179, R184 to R187, R191), Document 12's three (R165, R183, R201), Document 10's four (R168, R169, R236, R237); R266 CLOCK-EXIST (blocked by a Mathlib gap: the Green's function of a uniformly elliptic operator in divergence form) with LO-14 and LO-15 (pure mathematics: the Green's function, Sard's theorem, the co-area formula); R849 GO-3 with the divergence theorem for a bounded region with a C¹ boundary (`gr-compared-einsteins-definition` c1), W7's instance (c2), F7.5S's instance (c3); `gr-definition` N-4 (Document 3's return as one statement); DERIVE-T's TC-1 to TC-4 and GL-1, GL-5, GL-7's missing parts (`gr-doc5-at-once` c1 to c5), the one review of `responseMatrix_own_zero_of_instant` (a8) (R281 SPAN's card is held here too; it is tallied with its register row, which waits only on `force-carrying-excitation`); GO-2 (`point_amount_step`, `rods_in_grid`), `roundStar_rulers_inside`, the optional instances (`gr-doc9-round-star` c1, c2, c5); the join's placement (`gr-doc10-causal-boundary` c4); R17-03, 3.7's carriers, the general statements with no Lean, the physics proofs for `PastZero.lean` to `PastZero5.lean` (`gr-doc11-beyond` c1 to c3, a10); `family_turn_certified` and the worst-case and photosphere rows (`gr-doc12-real-systems` c1, c4); Document 6's owed physics proofs (`clockStep_from_closed_total`, `clock_one_iff_fdr_integral_to_infinity_zero`).
- **Part III (81):** 48 W rows (most in `attr-handedness` 12, `attr-exclusion` 11, `attr-magnetism` 6, `space-colour` 5, `attr-standing-waves` 5); 32 MATH rows derived or proved, among them today's cards R488, R524, R526, R554, R581, R585, R592, R902 and the reviews owed on R551 to R553, R599 to R606, R630, R631, R463, R469, R525; one PHYS-DERIV row.
- **Part IX (3):** R671 and R672 (UG-1, UG-2, proved and reviewed, placed by `unify-gravity`, cited here); `cosmo-shift` c2 (freeze now). (R168 serves this part too; it is tallied in Part I.)
- **Part XI (7):** R719 ANCHOR-COORDS, R856 the register regenerated (c1, after a4); five physics-proof pages (R867 to R871).

---

## 6. Fundamental gaps

Every NOT YET UNDERSTOOD item and every UNTRACED or HINT premise that carries results in this scope, ranked by how much rests on it. **How tallied:** (r) open register rows whose statement, missing step, objects, state or note name it (a regular-expression search by script over all 902 rows; the documents those rows wait on); (p) the times the published pages of Documents 3 and 5 to 12 name it (`GR\docN\page_visible.txt`); each number is a number of places, not of independent results.

1. **H-P: the curvature inside a region is set by the complete amount of energy inside it, by one function for every arrangement; with it, where a potential energy's rest-energy equivalent sits (d1).**
   - PM note (7 Dec 2026, 05:12 PST by date read), on the author's word (msg_1502: "In our physics, "matter" doesn't have a meaning. It refers to several attributes, but it isn't one thing."): the word "matter" is taken out of this entry. It stood for "whatever holds energy inside the region", and it hid the question that is open: whether the curvature follows only the total amount of energy, or also which attributes hold it and how their waves overlap.
   - In one sentence: nothing on file computes the curvature of M3,1 from the waves that hold the energy (each attribute's share); Document 6's law (T) takes the link as the author's premise, labelled HINT, and the author: "For now, we don't know how the universe encodes the rest energy." (msg_1214).
   - What rests on it: law (T) (Document 6, 6.2, `law_from_point_amount`) and through it 6.6 (each observer's own surface), 3.1 (vi) to (viii) (the clock from given totals), and every result of Documents 7 to 12 that cites law (T): (p) "law (T)" 169 times in Documents 6 to 12, "H-P" 63 times; (r) 9 open rows, 10 documents (R005, R521 here); d1 itself: R001 (7 documents), NU-10, R847.
   - Kind: **physics not yet understood** (the link from the amount of energy, held by several attributes, to the curvature; how the universe encodes the rest energy), not a missing step.
   - What stops without it: no Part I result stops (each is proved on H-P, named); what stops is any derivation of gravity from the three objects (Parts II and V), the values of the potential-energy entries (NU-10), the placed-stress comparison of Document 7 (R847), and the per-space "sharpens gravity" sentences past totals.
   - Object: **yes, the Geometry** (the curvature of M3,1 and the overlap, insight 8; the author, 1 December: "Overlaps cause higher curvature."), with the Collapse and Granularity as the source of the waves that hold the energy.

2. **Special relativity at a place (CS-P11, IMPORT "reduced to its anchors") inside `moving_observer_reads`, and S-I (UNTRACED) for velocities in every direction; under them, what "3,1" carries (GEO-T-3, "To define").**
   - In one sentence: every reading by an observer in motion (f/γ; amounts at γ times) rests on an import whose derivation from the Geometry is not written; insight 92 derives it only where the step keeps the clocks and the rulers.
   - What rests on it: (p) "special relativity at a place" 169 times in Documents 3, 5 to 12; (r) 14 open rows, 23 documents; `moving_observer_reads` in 8 open rows, 29 documents; FK-1, FK-3 and R585's a2 reading now rest on A-1e and L-1e (CHECK-FORM-KEPT N-d).
   - Kind: **a missing step** (a definition in the Geometry, then a derivation), not physics not understood.
   - What stops: A3.3 for observers in motion stays on an IMPORT; Part III's moving readings (R468, R499, R500, R579), magnetism's change of frame (R584), handedness's frames (R576, R577).
   - Object: **yes, the Geometry** (GEO-T-3).

3. **R: free motion has no direction of time (Document 6's NU-11), and, sharpened today, R\* in DERIVE-TURNING-BODY.**
   - In one sentence: A3.1 to A3.4 do not give R (a whole family k(H/C³)(a × v) passes them); the author: "They just are. Time symmetry I suppose." (HINT; A-1).
   - What rests on it: the free paths and light paths of Documents 6 to 12 and of the cosmology: (p) `free_path` 92 times in Documents 6 to 12, R named 39 times in Documents 3, 5 to 12; DERIVE-GYRO-TURN's FREE premises; (r) 2 open rows naming it.
   - Kind: **physics not yet understood** (why free motion is reversible), carried as a labelled HINT. Pending: DERIVE-TURNING-BODY (unchecked) reads Gravity Probe B's WE rate, −37.2 ± 7.2 mas/yr, as 5.17σ from the zero that a conjunction holding R\* gives about a turning body.
   - What stops: nothing published stops (R is named beside every use); the part of the force odd in the velocity for moving entries (NU-5) and every disc that turns (Part IX's CO-20 to CO-22) stop.
   - Object: not one of the three by name; the author's pointer: "our definition of conservation laws it too narrow" (A3) or "They just are" (the registry). See A-1.

4. **What carries momentum beyond the parts' own momenta and light: H1 (Document 5's Theorem B: only the bodies and light hold energy, HYPOTHESIS), A3-M per store, and the momentum share Gravity Probe B asks for.**
   - In one sentence: Document 5's at-once results rest on H1, which GR_PROMPT says is "never to be written as settled"; the author: "In the example premise above, I think we're missing granularity and collapse." (msg_1442); DERIVE-TURNING-BODY (pending) finds that, with every change at once and the parts' own momenta the only momenta, a turning body gives a free gyroscope no WE turn, and the observation is 5.17σ from zero: "which, is not yet understood" (its section 7, item 3).
   - What rests on it: (p) H1 named 131 times in Documents 3, 5, 6, 9, 11, 12; (r) insight 3 touches 17 rows; STORES 13 rows with 43 inputs; A3-M in 12 open rows (21 documents); NU-4, NU-5; the momentum document's "What gives the condition is not yet understood" (its 2.6).
   - Kind: **physics not yet understood** (where that momentum is held), pending the check of DERIVE-TURNING-BODY for the GP-B part; H1 itself is a named hypothesis.
   - What stops: Document 5's Theorem B and B2 hold on H1 only; the account of a turning body (Document 6's NU-4, NU-5; `gr-benchmark`'s turning star); each store's momentum in Part III (R502 to R505).
   - Object: **yes, the Collapse and Granularity** (momentum is derived from them: msg_1095, msg_1096).

5. **What the six internal spaces other than K_Q are: no selected Form for K_S, K_C, K_F, K_I, K_G, K_E, and no forward map from any of their waves to an instrument.**
   - In one sentence: the FORMS group has "no carrier, and no central insight bears on them", and on every space the census cannot read the forward map is "the one missing piece" (insight 41), so no observation can yet select or test those Forms.
   - What rests on it: (r) FORMS 28 rows with 106 inputs, FORWARD 14 rows with 27 inputs (whole register); in this scope 16 + 6 rows (section 4) and DT-8; the selectors' rows wait in 41 documents.
   - Kind: **physics not yet understood** (what those spaces are, as mathematics), not only a missing step: the selection needs constraints that nothing on file yet supplies.
   - What stops: every whole value, floor, constant and reading of Part III on six spaces is stated on an unselected Form; Part VI to VIII's particle construction waits on it (`build_particle`'s GAPs).
   - Object: **yes, the Geometry** (the Forms), and the Collapse or the Geometry for the forward map.

6. **TRIP-DOMAIN and the admission on five spaces: which waves make their own trips, and which closed turn the standing-wave axiom compares on K_C, K_F, K_I, K_G, K_E.**
   - In one sentence: the register's own word is "not yet understood (the axiom's home)"; the author (30 November 2026): "The science can tell us, but we need a standing wave in all internal dimensions".
   - What rests on it: (r) ADMISSION 28 rows with 113 inputs; TRIP-DOMAIN, D-SPACE or D-JOINT named in 12 open rows waiting in 51 documents; in this scope 12 rows (section 4); R501 and R488 hold on D-SPACE or D-JOINT as named hypotheses.
   - Kind: **physics not yet understood**; an observation decides (insight 9).
   - What stops: Granularity's whole values and floors on five of seven spaces; the electric space's second turn (R536); every quark's whole steps.
   - Object: **yes, Granularity**.

7. **The overlap as a quantity (insight 8, HINT; FIELDS T-30: "no definition yet").**
   - What rests on it: (r) OVERLAP 31 rows with 74 inputs; named in 29 open rows waiting in 34 documents; here 8 rows, and H-P's derivation (gap 1).
   - Kind: **physics not yet understood** (a definition the forces and gravity's derivation need).
   - What stops: magnetism's whole-history route (R594, R595), the mixing rows (R427), the pair's joint history (R620, R621), d1's part (R001).
   - Object: **yes, the Geometry**.

8. **a3: an internal wave keeps the clock of the observer on a platform at the whole's place (f/γ in motion).**
   - What rests on it: (r) 24 open rows waiting in 42 documents; here 6 rows.
   - Kind: **a missing step**: the author's hints (msg_888, "curvature is a function of m3,1 not m3,m1,<internal spaces>") and insight 11's derived parts are on file; DERIVE-CLOCK is owed.
   - What stops: every internal reading by an observer in motion; F.CLOCK.timelike (R499).
   - Object: **yes, the Geometry** (`object-geometry` a3).

9. **X-g: one whole given its state on all seven spaces at once.**
   - What rests on it: (r) WHOLE 18 rows with 87 inputs; named in 23 rows waiting in 33 documents; here 8 rows and DT-4.
   - Kind: **a missing construction**, downstream of gaps 5 and 6 (it needs the Forms and the admission), with SHARES a JUST IS candidate.
   - What stops: "completely" in `particle-standing-waves`; the 31 attributes read from one description (R437); the composite's charge (DT-4).
   - Object: **yes, the Geometry**, with Granularity and the Collapse.

10. **The form of the Collapse's outcome** (N5, X-14 set aside; COLLAPSE-FORM, KEPT-READING; the author: "It's a property of collapse, and we haven't audited collapse yet.").
    - What rests on it: (r) OUTCOME 39 rows with 76 inputs; here 11 rows.
    - Kind: **not yet understood**, held inside the Collapse audit; how the Collapse works stays out of scope (registry 2.1).
    - What stops: which reading each space keeps; daughters, annihilation, separated wholes in Part III.
    - Object: **yes, the Collapse**.

11. **A4: the wave's motion in M3,1 between collapses.** Nothing on file carries a wave's profile from one place and moment to another; the only route imports Schrödinger's equation. (r) BETWEEN 11 rows with 20 inputs; named in 24 rows waiting in 32 documents; here one row (R037; the Part III space documents say they do not use it). **Not yet understood, or an anchor:** the author's question A4. Object: **yes, the Geometry or the Collapse** (`object-geometry` 3.8 (6)).

12. **D8, ε, T_H and the top frequency (A7).** IX-1's registration statement rests on D8 (HINT); ε's form is derived (insight 84) but its window is not (insight 91); T_H has no definition that does not wait on the observable region; E_cap's value waits on Granularity's top frequency ("Honestly, I'm not sure."). (r) ε named in 17 open rows, T_H, the top frequency or A7 in 19 (28 documents); every Part IX value (the edge's place, the start's depth, UR-1, UR-2) and every length in the theory's own units (AN-3). **Physics not yet understood** for the values; the forms stand. Object: **yes, Granularity and the Collapse.** Pending: DERIVE-TH-AND-SMALL.

13. **GAP-6: the law each observer writes at every moment of an arrangement that changes** (with STUB-AT-ONCE-5). (r) 7 rows naming it, 9 by insight 68; it stops the growth of the shift with distance (`cosmo-shift` c5), the start's depth along changing light paths, PSR B1913+16 (`gr-doc12-real-systems` a5) and G12.1 to G12.3 off the round still setting (a6). **A missing step** (B2 in section 3); Corollary A3 on file gives its start. Object: no (Part I).

14. **NU-1: the rulers of an arrangement that is not round.** (r) 6 rows waiting in 14 documents, and 6 SPEC items (section 4). **A missing step by a settled method** ("We already showed this, it's just f dot dr.", msg_1228): never "not yet understood". Object: no (Part I).

15. **Which reversal reading is the physical antiparticle** (ANTI-REVERSAL, R460; ENERGY-CLOCK, R617; PAIR-PARITY-I, R616; G4's imaginary distance, DT-6). R460 waits in 19 documents; three rows here are "not yet understood" in the register. **Not yet understood**; the author: "We don't get to make this decision. It's what the math and observations tell us." (msg_937), with the annihilation of a pair as the constraint (msg_940, msg_941). Object: **yes, the Geometry** (G4).

16. **NU-8: what the conservation laws give where no observer can be on a platform** (R851, "not yet understood"; past Z). (r) 3 rows, 5 documents, and Document 11's a8. **Not yet understood**, narrow: A3.2 converts the readings of observers on platforms, and none can be on a platform past Z. Object: no (Part I's A3).

17. **The rulers at the centre of a body** (NU-2). Documents 6, 9, 10, 12. Not yet understood on file; the author's manuscript is foreshadowed (msg_1227, 3 December: "in the next 10 days"). Object: not named.

18. **What turns a neutral pattern into its partner** (R608, NEUTRAL-TURN; 6 documents) and **the weak mechanism** (R006, R609, R610: set aside by the author). Not yet understood; set aside by his word for the weak part. Objects: the Geometry (a coupling between modes) or the Collapse.

19. **UNTRACED premises under today's checked derivations** (each carries the derivation it sits under, and no more): EQP2 to EQP4, EQP5 (the charge-coupling receiver: R523, R524, R526, R900; 5 documents); M1 = OPL-0177 (how a turn of a body in M³ acts on K_S; 6 documents; the Geometry's pairing of M³ with K_S); TRIP-SIGN, TRIP-CLOSED (colour; 6 documents); A-1e, L-1e (FK-1, FK-3, R585's a2); ONE-SUPPORT (4 documents); NONNEG-BIND (8 documents; insight 81 derives it on named premises); P7, IP3, BIND (the orbital slope); EX-P05 (exclusion); P13 (a) to (c), P4 (the mirror's lift); ROTOR-SPIN (GYRO-TURN). Each is **a missing step** (a premise to trace), not a known gap in understanding; M1 is the Geometry's (the pairing between spaces, gap 5).

**Said plainly.** Five of these are a fundamental lack of understanding of a key piece of the physics, and none is swept under the rug in the documents that carry them: each is named, labelled and listed where it stands.
- **Gap 1 (H-P with the encoding of rest energy)** is the deepest in this scope: Part I's field equations are derived from the conservation laws *given* that the curvature follows the amount inside; why the curvature of M3,1 follows the complete amount of energy, whichever attributes hold it, is not yet derived from the Geometry. The author takes the link as known ("we just know that the curvature is determined by the potential energy's rest-energy equivalent", msg_1214) and names how the universe encodes the rest energy as not yet known, with a manuscript in progress to show it ("For now, we don't know how the universe encodes the rest energy.", msg_1214). (Wording corrected 7 Dec on msg_1502: "matter" has no meaning in our physics.)
- **Gaps 3 and 4 (time symmetry of free motion; the momentum beyond the parts' own)** are not understood, and DERIVE-TURNING-BODY, if its check upholds it, shows that an observation (Gravity Probe B) already asks for something the present premises do not hold.
- **Gaps 5 and 6 (what the six internal spaces are; what Granularity admits on five of them)** leave most of Part III stated on unselected Forms and an unsettled domain, with nothing on file yet able to decide.
- Gaps 7, 10, 11 (the overlap, the Collapse's outcome, A4) are fundamental too, but are held by the three objects and reach this scope only through a few rows.

**Where a gap is at risk of being swept.** GR_PROMPT.md, read by every agent before any work on general relativity, lists the law each observer writes (`law_from_point_amount`) and the paths (`free_path`) in section 4 as what "follows from" A3 and in section 5 as plain results, without H-P (HINT), R (HINT), the observation at infinite distance (OBSERVED) or special relativity at a place (IMPORT), which Document 6 names beside them. An agent reading only GR_PROMPT would take gaps 1 to 3 as closed. GR_PROMPT is changed only on the author's word (its own header); see section 7, item 1.

---

## 7. For the controlling session

1. **GR_PROMPT.md, sections 4 and 5** (above): `law_from_point_amount` rests on H-P (HINT) and the observation at infinite distance; `free_path` rests on R (HINT) and special relativity at a place (IMPORT, reduced); `moving_observer_reads` on special relativity at a place (IMPORT) and, for every direction, S-I (UNTRACED). Document 6 names all of them; GR_PROMPT names none. A change needs the author's word (the file's header); proposed for his list: name each premise beside its line, with its label.
2. **`cosmology-list` R2 reads msg_127 the other way.** It says that on 16 November "the place where a photon leaves a receiver's observable universe depends on its energy (msg_127)". msg_127's first line is the session's sentence that he quotes, and his answer is: The author (16 November 2026, msg_127): "I think this is wrong. My memory says that for a photon, the event horizon is independent of photon energy". With The author (20 November 2026, msg_310): "The directly observable universe is the same thing as the event horizon or casual boundary. In this paper, we will just call it "the observable universe"." his words name one surface, each observer's own causal boundary; the registration edge is the mathematics' second surface, named in our own words. Insight 67's "a question for the author (which one his words name)" is answered on file.
3. **Register states behind today's files:** R902 (DERIVE-FORM-KEPT checked and fixed; the register says "to come"); DERIVE-GYRO-TURN has no row (its owed flattened-Earth turn is in B26); R281 SPAN (D) waits on no row of this scope's ids but is held by `gr-doc5-at-once`.
4. **Rows filed as SOURCES that are physics questions:** R460, R616, R617, R623, R624, R462 (placed in (C) on their carriers); R513, R634, R638, R784, R798, R860 (observations not on file).
5. **When DERIVE-TURNING-BODY is checked:** its verdict bears on gap 3, gap 4 and question A-1; its section 11 holds its own items for the author.

---

## 8. Labels, words and checks

Premises named here keep the labels their files give them: H-P, R, D8 HINT; H1 HYPOTHESIS; special relativity at a place IMPORT (reduced); S-I, A-1e, L-1e, EQP2 to EQP5, M1 = OPL-0177, TRIP-SIGN, TRIP-CLOSED, ONE-SUPPORT, NONNEG-BIND, P7, IP3, BIND, EX-P05, P13, P4, ROTOR-SPIN, R\* UNTRACED; ACTION and canonical evolution IMPORT. No law is introduced here; nothing is weakened: every result is reported at the strength its carrier states, and every "not yet understood" above is the file's own word or is a statement of what no file carries. No statement here gives the angle between two spaces: it is not yet defined. The first paper is not used.

Scripts (scratchpad, not load bearing): `dump_scope.py`, `extract_spec.py`, `count_premises.py`, `classify.py`. Tokens used for this triage: about 0.3 M (an estimate; no counter available).
