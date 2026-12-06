# BUILD-pattern-colour: hand-back

**State:** DONE, Sunday 6 December 2026, 14:00 PST (by `date`; started 13:27). THEORY_COMMON read; GR_PROMPT.md read (the page touches general relativity in one entry, E5: a change acts at once; the colour clock); PROOF_GATE.md read. First-pass page built: `TR\docs\pattern-colour\pattern-colour.html`, with `parts\`, `tools\`, `OPEN_PROOFS.json` (14 rows, PCO01 to PCO14), `OBJECT_PROPERTIES.json` (17 rows), renders in light and dark (`renders\`, 20 blocks each). Nothing derived, nothing proved, no proof launched (the author's hold of 6 December 2026). Every result is cited from its carrier: the SPEC's Part T, card C1 as drafted and checked (`codex_draft\PatternMath.lean`, CHECK-DRAFT-PATTERN-MATH), `space-colour`'s page and its carriers, the patterns root. Next: the review of the page (T8); the freeze of C1 when the author lifts the hold. No file outside `docs\pattern-colour\` changed; no sub-agents; no `lake`; no push.

## 1. The title, and why it is that strong

Heading: *The Pattern in the Colour Space (K_C)* (the index entry). Working title:

*No Particle on File Has a Colour Reading, So Every Census Cell on K_C Has No Reading and None Can Raise an Alarm, and Every Reading the Space Allows Is Left; the Three Colours Are Assignments That No Observation on File Reads, and No Search on File Reads Colour; at Every Colour Reading With Positive Energy the Number of the Wave's Lines Is Free From the Fewest Up; and No Observation on File Fixes a Constant of the Space*

- The SPEC's F title, brought to today's carriers. Two additions, each carried: "Every Reading the Space Allows Is Left" (3.10: P = ∅ ⟹ R ∖ P = R, a set identity, with C1 and the inventory); "No Search on File Reads Colour" (3.8: the inventory of the search predicates, OBSERVED, with `empty_signal`).
- One correction of the SPEC title, as `space-colour` made it: "One Whole Colour Reading Leaves the Number of Its Lines Free" is now "at Every Colour Reading With Positive Energy the Number of the Wave's Lines Is Free From the Fewest Up" (`line_count_iff`, checked: at the tip only the zero wave lies). This narrows the title to what is true and states the stronger form (every number from k₀ up); it weakens no result.
- The census sentence is at C1's strength: for every space with empty routing and every population, not only the 1,196 rows.

## 2. Each claim with its carriers

| Claim | Statement (at the carrier's strength) | Carriers | Status |
|---|---|---|---|
| C1 (3.1, 3.3) | R_C(r) = [] for every row (DEFINITION on the OBSERVED inventory); for every space with empty routing: every row NO-READING and no alarm, every population (0, 0, \|rs\|), in the three editions with Lean; at σ = colour (0, 0, 1196) | `CensusRow.readings`; C1 `unrouted_no_reading_of_empty`, card form `unrouted_no_reading`, instance `colour_no_reading`; `alarm_iff`, `Certifies`; `counts_colour` ×3, `population_size` | C1 PROVED IN SCRATCH (drafted, checked, not frozen); census Lean PROVED, NOT PUBLIC |
| C2 (3.2) | the census's test = the cone ν\|j\| ≤ e = the image of C0; the closings of the four cycles on the axiom; the closed cycles a rank-three lattice; on READ-TURN 2J ∈ ħℤ on every reading of one trip | `Reading.Admitted`; `colour_cone`, `colour_wave_cone`, `colour_closings`, `circuit_closing_excludes_zero`, `chart_return_iff`, `leaf_reading_range`, `closed_cycle_lattice_loop`, `trip_readings`; `ColourTurn_goal` | public (v1.2.0), placed, or in scratch at `space-colour`; READ-TURN, TRIP-SIGN UNTRACED |
| C3 (3.4) | Placement(D) and D_whole = D_share = ∅: placement on the empty domain, no alarm, every image; three colours, eight exchanges, neutral wholes IMPORT | logic; the inventory (OBSERVED; the published page's V and P); read-backs `row_counts`, `row_25_is_Q123` | DERIVED (logic) on OBSERVED |
| C4 (3.5, 3.8) | Y_b = ∫A_b dN_out; dN_out = 0 ⟹ Y_b = 0 for every exposure and response; constraint only through F_k, none on file; no colour-sensitive search predicate; a lone third fails its electric whole turn on D-SPACE | `empty_signal`; `electric_thirds`, `separated_electric`; read-backs `colour_census_goal_closed`, `colour_peak_points` | PROVED (public v1.2.0 / not public); the folding DERIVED; F_k owed (n3) |
| C5 (3.6, 3.7) | the fibre; lines free from k₀ at every reading with positive energy; occupied zero ≠ empty wave; N signed readings brought to zero by one more band; a value is a function of the reading exactly when constant on its fibres | `colour_fibre`, `line_count_iff`, `colour_wave_cone`, `band_signed_action`, Mathlib `add_neg_cancel`; `factors_on_fibres` | public (v1.2.0) or in scratch at `space-colour`; `factors_on_fibres` held by `attr-standing-waves` |
| C6 (3.9) | a_C, ν_C, M_C each not fixed, each fixed by its named observation, none removable; s = ħ | Pilot `Unfixed`/`Fixes`/`Needed` (nine), `fits_shift`, `rank_no_rows`, `c_ranks`; `colour_forward_rows` | public (v1.2.0); c4 in scratch at `space-colour` |
| C7 (3.10) | P = ∅ ⟹ R ∖ P = R for every image | a set identity, with C1 and the inventory | DERIVED |

Marked on the page, outside the claims: the toy calculation of 3.6 (`three_harmonics`, `k_harmonics`, with the animated Picture 3), and the instance of 3.7 (`common_neutral_no_function`, the n, π⁰, n̄ assignment), which awaits the author's yes by name.

**Where the page says less than its carrier:** none in substance. Not carried, with the reason: (i) the published page's yield coefficients for CMS, DAMPE and Lee 2002 (its L paragraph): the author's decision B14 (c), default, the same as `pattern-charge`'s; (ii) the published page's 45-series table and the "See the math" blocks of the ratio and the pion (they hold L7, L8's rounded constants and the comparison's arithmetic): left with the published page, a secondary document; the comparison numbers are restated at full precision in 7.8; (iii) its paragraph on the joint image of the seven spaces: `pattern-overview`'s.

**Where the SPEC said less than today's carriers, and the page follows the carriers:** 2.2's "five candidate multipliers" (today the closed cycles are a lattice of rank three, `closed_cycle_lattice_loop`, placed, and on READ-TURN 2J ∈ ħℤ); 2.6's "at one whole reading (E, J) the number of lines is free" (today every reading with positive energy, from k₀ up; only the zero wave at the tip).

## 3. Owed items, each with its holder (all in `OPEN_PROOFS.json`)

1. PCO01, C1 `unrouted_no_reading_of_empty` with its card form: the freeze and placement (`ParticlePatterns/Unrouted.lean`); the Lean writer, when the author lifts the hold. No register row exists: new.
2. PCO02 (R055), which cycle is colour's turn: `space-colour` c6 (iii) after `object-geometry` a2; `ColourTurn_goal` restated (the project manager).
3. PCO03 (R484) `trip_readings`, PCO04 (R481) `colour_wave_cone`, PCO05 (R482) `line_count_iff`, PCO06 (R483) `colour_forward_rows`: freezes at `space-colour`.
4. PCO07 (R486), the forward map F_k (the production equation): this document with the Collapse and Granularity constructions.
5. PCO08, a signed colour reading of a tagged whole (CB1); PCO10, occupied zero or empty wave in a neutral whole: observations.
6. PCO09 (R053) TRIP-DOMAIN; PCO12 (R045) the admission G_C: the audits of Granularity.
7. PCO11 (R097) the colour clock (DT-5 on K_C): `object-geometry` a3.
8. PCO13, the physics derivations of C1 and 3.7 (a6): T6, after the freeze.
9. PCO14, a4: every number recomputed at full precision against its source (For Codex, below).
10. Not rows (housekeeping): a1, the census's generated colour docstrings to "Instance of `unrouted_no_reading` (σ = colour)" (the Lean writer); a2, labels to the edition, and a3, the population statement, are done on the page (census edition 5, Lean editions 1 to 3; the 110 and 1,170 lists kept with the published page); a5 (the word check of the carried prose) is done: 7.6 lists L1 to L13; a7 (the five pictures and the block on established physics) and a8 (the toy box) are done.

## 4. The checks

- `tools\check.py`: **PROBLEMS 0** (`CHECKS_check.txt`): 126 public links to the particle-reconstruction repository at tag v1.2.0, each declaring its name at its line in the tagged file (read with git from the local clone); 55 working-copy links to 16 files, each Lean name declared there; 158 ids unique, every in-page link resolves, every required id present; E1 to E5 with five parts each, part 1 IMPORT; a hypotheses table in each of 3.1 to 3.10; no message number; no forbidden word in our own sentences; the two JSON files have every field. Reported, not failed: "agrees" 10 (the constants' agreement with every row on file; "match table", "reduces to" in a pseudo-code step).
- `check_quotes.py`: the author's quotations, 8, all found in his archives; the carried prose: 18 boxes, 290 pieces, all found in the published page's markdown; 1 replacement (L10); the census's words found in the census README.
- `check_words.py`: 20 hits, read each: 17 in the carried approved prose ("count", "counted", "rule-7 label", in the published page's own sentences), 3 in 7.6's list of words named as words (L5, L6). None in our own sentences. `check_numbers.py`: APPROX 1 (7.6's L7, naming the published page's approximation), CHOICE 8, VALUE 63, read each: observations with their uncertainties (the pion's lines, the ratio's values, the search windows), exact constants (h, e, N_A), labels, the toy box's units, Lean text in Appendix C, and the CHOICE hits are a description of general relativity's premise and of Document 5 ("one place", "one body", "one fixed amount"), "one point" (the template), "one value" (of a function), "one real value" (the Form). None picks a case for a general result. `check_local_links.py`: 115 local links, 0 problems.
- Rendered with headless Edge, light and dark (`renders\`). Looked at: the top and claim box (light), E1 to E5 (light), Pictures 1, 2 and 4 (light and dark), Picture 5, the toy box with Picture 3, 2.5 with its carried boxes (dark), Section 5 with its links and statuses (light). Picture 2's second line overflowed and Picture 4's first row was cut at the right; the subscripts after K_C in the SVG text sat low; all three were fixed and rendered again. Picture 3 is animated; a still shows it part-way, as expected.

## 5. The Lean audit (BUILD_COMMON_v2, addition 1)

By reading, no build. 56 declarations cited (`reviews\BUILD-pattern-colour_work\lean_audit.md`, the full table): ON CHAIN 2, STEP 1, DUPLICATE 1, SPECIFIC 11, DEFINITION 7, CITED 34 (held by other documents). What this document holds:

| Lean | Where | Status | Verdict |
|---|---|---|---|
| `unrouted_no_reading_of_empty` | codex_draft/PatternMath.lean:29 | PROVED IN SCRATCH | ON CHAIN (2.3; general: every space with empty routing, every population, three editions) |
| `unrouted_no_reading` | codex_draft/PatternMath.lean:47 | PROVED IN SCRATCH | ON CHAIN (the card's form at the four spaces the routing leaves empty; cited by three documents) |
| `UnroutedVerdict` | codex_draft/PatternMath.lean:20 | DEFINITION | STEP |
| `colour_no_reading` | codex_draft/PatternMath.lean:283 | PROVED IN SCRATCH | SPECIFIC (σ = colour; a call at the use site would do) |
| `Census/CensusEd2/CensusEd3.counts_colour` | Coverage.lean:68 (×3) | PROVED, NOT PUBLIC | SPECIFIC (C1 at σ = colour on each edition; a1) |
| `CensusEd3.population_size` | Coverage.lean:56 | PROVED, NOT PUBLIC | SPECIFIC (read-back) |
| `row_counts`, `row_25_is_Q123` | Patterns/Finite/Census.lean:1413, 1418 | PUBLIC (v1.2.0) | SPECIFIC (read-backs; stay with the published page) |
| `colour_census_goal_closed`, `colour_peak_points` | Pilot/MF/DataClosures.lean:2166, 2173 | PUBLIC (v1.2.0) | SPECIFIC (read-backs of the evidence) |
| `common_neutral_no_function` | Patterns/Finite/Algebra.lean:480 | PUBLIC (v1.2.0) | SPECIFIC (the n, π⁰, n̄ assignment; general form `factors_on_fibres`) |
| `colour_candidates` | ParticlePatterns/Confinement.lean:209 | PROVED, NOT PUBLIC | DUPLICATE (part 1 is `colour_closings` at the four cycles; part 2 is `neutral_pair_closings`) |
| `neutral_pair_closings` | TripsColour.lean:294 | PUBLIC (v1.2.0) | SPECIFIC (the occupied pair at s = 1) |

## 6. Premises, labelled, and whether Granularity or the Collapse could carry each

| Premise | Label | Granularity / Collapse |
|---|---|---|
| The census population and its values (OC-1) | OBSERVATION (some labels IMPORT) | neither |
| The census routing, R_C(r) = [] | DEFINITION resting on OBSERVATION (the inventory) | it would change only when Granularity and the Collapse give a forward map (then a routed reading) |
| Census rows as constraints | HINT (a method) | — |
| CC-P01, CC-P02, the Form C0 | DERIVABLE (the selector; sufficient, not unique) | Granularity could: an occupied zero standing alone on TRIP-SIGN separates C0 from C+; the Collapse through a colour decay rate (CL3) |
| The standing-wave axiom | JUST IS (an axiom; "which we can prove with geometry") | Granularity is it |
| s = ħ | OBSERVATION (the anchor, registry 3.1) | Granularity (its unit) |
| Which cycle is colour's turn; READ-TURN | DERIVABLE candidate | Granularity (what a turn is) |
| TRIP-SIGN, TRIP-CLOSED | OBSERVATION or DERIVABLE | Granularity |
| D-SPACE or D-JOINT | JUST IS candidate, or OBSERVATION | Granularity; the Collapse could bear on it (a decay acts on each space on its own) |
| DEF C-1 | DEFINITION | the Collapse (rates of CL1 to CL3) and Granularity (G_C, CL5) would supply its functions |
| The folding Y_b = ∫A_b dN_out | DERIVABLE (derived) | the Collapse supplies dN_out |
| Responses, limits, templates, compiled ratios, S009T's average | IMPORT | neither |
| Tracks, energies, angles, event and candidate numbers | OBSERVATION | — |
| CC-P05, the common-neutral assignment | IMPORT (UNTRACED; the instance only) | Granularity (which wave a whole admits) with one preparation read on every space |
| CC-P08, the classified baryon numbers | IMPORT | the Collapse keeps their total (A3 item 5) |
| A3 item 5 | JUST IS candidate (the conservation laws; AXIOM) | the Collapse obeys conservation (registry 2.1) |
| The electric Form behind CONFINE-1 | DERIVABLE (its selector) | Granularity (the whole turn) |
| The forward equations of the constants | DERIVABLE (from the Form) | neither |
| The eligible anchor set is empty | OBSERVATION | — |
| A3 item 4, changes at once | DERIVABLE (Document 5, on H1) | the Collapse (it acts at once) |
| The comparison theory (SU(3), QCD, equal copies, the pion's trace, antisymmetry, quantization, retarded response) | IMPORT | — |

## 7. Candidate insights

1. **Every NO-READING space waits on the same missing construction: a forward map from the space's wave to an instrument.** Colour (R486), flavour, the gravitational coupling and the charge coupling are the four spaces C1 serves; on each the routing is empty because no instrument on file reads the space's wave through an equation of the theory, which is also why each selector returns "sufficient, not unique" (central insight 13). One statement would tie C1 to insight 13: where no forward map is on file, the census routes nothing and the selector selects nothing. Status: candidate. Rows: PCO01, PCO07; R486, R102.
2. **Thirty of the patterns root's statements cited by the colour pages are public.** The particle-reconstruction repository at tag v1.2.0 holds 32 of this page's patterns-root declarations outside `ParticlePatterns`, each the same statement, character for character, at the same line (compared by this build with `git show`; the two not there are `closed_cycle_lattice_loop` and `collapse_keeps_of_conservation`). `space-colour` lists the same statements as "PROVED, NOT PUBLIC" and does not link them; this page links them at the tag. Status: DERIVED by comparison (the build's `public_copy`, re-checked by `check.py` (a)). Rows: none (a status question for every page of Parts III and VII).
3. **`colour_candidates` is routed by this SPEC to `space-colour`, whose page does not cite it; its part 1 repeats `colour_closings`.** Candidate DUPLICATE for the minimum-chain audit (MECH-STATE); its part 2 is `neutral_pair_closings`, SPECIFIC at s = 1. Rows: none.
4. **One observation would settle two items: an occupied colour zero standing alone.** n5 (does a neutral whole carry an occupied zero or an empty wave) and the choice between C0 and C+ on TRIP-SIGN (`space-colour` 3.1 (iv): the one target that separates them) are read by the same wave-energy or resolved-profile observation. Status: DERIVED with carrier (`select_form_colour` (ii) at ε = ½ and 0, placed). Rows: PCO10, PCO02.
5. **The Collapse's produced distribution is the one Collapse property behind every search yield and every rate of CL1 to CL3.** The same property (which wholes leave a collapse, given the waves and the apparatus) is what `pattern-charge`'s search yields and the flavour rates need. Status: candidate; ledger C32 and C15 are its nearest rows. Rows: PCO07; R486.

## 8. Object properties (`OBJECT_PROPERTIES.json`)

17 rows: Collapse 6 (keeps the totals, DERIVED; the production map, NOT YET UNDERSTOOD; a colour decay rate, NOT YET UNDERSTOOD; zero odds for a lone third on D-SPACE, DERIVED; acts at once, DERIVED on H1; the odds, DERIVED on UNTRACED premises), Granularity 6, Geometry 5.

## 9. The rebuild: the earlier page against today's carriers (nothing published changes here)

The published page (v2.11.0) is carried word for word in 18 boxes (the abstract, "The pattern of this space", the three summaries, the inventory, the three predicates, the evidence of P, the match table, "What the pattern leaves", the codes, the scope and obligations, the method, the completion tests). It said less than today's carriers: the admission (L1, now found in five places: the SPEC listed three, this build found col-O2's and the completion test's); the unit (L2); the reading's identification (L3: now DEF C-1); the number of lines (now every number from k₀ at every reading with positive energy); the population (now the census, 1,196 rows, five editions, one general statement); the unique zero datum (BLOCKED on its claims page; now carried by `colour_wave_cone`). It said the same on no measured value, no constant fixed, the predicates and the searches. More than today's carriers: none found. New listings: L12 (the word "curvature" for a chart's two-form on K_C, in the theoretical physicist's summary) and L13 (the Z-peak values shown rounded; read back as 3455.58 and 3540.10). Nothing in the carried prose calls the spaces orthogonal; the colour summary's caption is not carried.

## 10. For Codex

- a4 (PCO14): recompute at full precision against the sources every number the page keeps: the 16 Z-peak points and their quotients by 20.785 (the page gives 691116/4157 and 708020/4157 from the read-back values); 3R/2 at BAI 01 (3.570, 0.090, 0.22491); the pion's width-to-lifetime conversion with ħ exact from the SI's h and e; DAMPE's 0.01426; Lee 2002's window (0.18e to 0.82e on the published page, 0.15e to 0.85e in OC-6) against the paper. Sources: the published page's `evidence\III-pat\` files (not in the local clone of the published repository; the patterns root's `Pilot.Instance.ColourCensus` holds the read-backs).
- a1: the census generator's docstrings, "Instance of `unrouted_no_reading` (σ = colour)", when the Lean writer places C1.

## 11. For the author

This page asks of colour the four questions every pattern page asks. No particle on file has a colour reading, so nothing can be placed and nothing can fail, and every reading the colour space allows is left; the census's colour verdict is now one general statement, drafted and checked, held with your other proofs until the waves are built. What the instruments read on hadrons (rates, a lifetime, spins, tracks, empty searches) constrains an equation from a colour wave to those instruments that is not yet written, and each "three" comes from the standard theory's own premises. Your Fourier hint holds exactly: one colour reading can be carried by any number of lines. The published page's words are carried word for word; thirteen sentences that today's files make out of date are listed, not changed. One instance (the neutron, neutral pion and antineutron on one wave) awaits your yes by name, and one toy calculation is listed for you. Nothing to answer unless you disagree.

## 12. Tokens

About 330 000 tokens in all, by my estimate: the briefs, rules, SPEC, the earlier check and draft, the published page (most of its 104 KB), the space-colour hand-back, parts and tools, the central insights' relevant entries, the ledgers by search, about 60 Lean statements (roughly 420 KB read); writing about 110 KB of parts, tools and JSON; the checks and two render passes with seven looks added about 40 000. No sub-agents.
