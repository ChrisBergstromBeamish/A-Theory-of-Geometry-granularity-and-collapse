# BUILD-bsm-pattern · hand-back

**State (Sunday 6 December 2026, 15:16 PST, by `date`; the 2026 Laptop).** THEORY_COMMON read; GR_PROMPT.md read (the page touches equal fall and changes at once, in its block on established physics only). DONE: the first-pass page `TR\docs\bsm-pattern\bsm-pattern.html` (built from `parts\` by `tools\build.py`), `OPEN_PROOFS.json` (26 rows), `OBJECT_PROPERTIES.json` (30 rows), the tools (`build.py`, `check.py`, `render.py`, `pagetext.py`), the checks and renders in `reviews\BUILD-bsm-pattern_work\`. Nothing derived; no proof written, frozen or launched (msg_1449); no Lean built; no other file changed; no sub-agent. NEXT: the project manager's pass (merge the rows, the candidate insights and the object properties); after the hold, c1's minimum-chain audit, freeze and placement.

## The title, and why it is that strong

"The Pattern and the Particles We Have Observed: On the 1,164 Composite and Candidate Rows of the Particle Census, Every Reading the Census Routes Passes Its Space's Test (3,134 Cells, No Alarm, in Every Edition with Lean), Most of Them on the Listing's Assignments; on the Thirds, a Collection of Any Number of Shares Closes on the Electric Space Exactly When Its Signed Baryon Number Is Whole, and No Whole of at Most Four Parts Carries a Charge Beyond ±2; and a Total of Two or More Parts Fixes None of Them"

- "Every reading the census routes passes": the census certificates on Π (instances of `Certifies`; read-backs `family_*`, editions 1 to 3 identical). Only charge, spin and rest energy are routed; colour, flavour and the couplings read nothing, so nothing is said of them.
- "Most ... on the Listing's Assignments": 1,741 of 3,134 (edition 3), said in the title so that agreement on assignments is not read as a result.
- "On the Thirds ... Closes ... Exactly When Its Signed Baryon Number Is Whole": `triality` (every collection, PROVED) with `net_count_integrality` and `electric_thirds` (an instance of `wholeTurn_iff`). "On the Thirds" names SA-8's observed values (not derived). Which domain is physical stays n1.
- "No Whole of at Most Four Parts Carries a Charge Beyond ±2": c2 `whole_charge_range` (held by `quark-attributes` c8), proved in scratch and checked AGREE (general batch 1, row 20), with the check's K7a, K7b; on H-ADD (UNTRACED). The title does not say why the listed charges stop at ±2 for five parts or more (n4).
- "A Total of Two or More Parts Fixes None of Them": c1 `sum_fixes_no_part`, proved in scratch, checked AGREE (row 18); "two or more" is the card's own hypothesis (with one part the total is the part, `sole_part`; S8 of the check).
- Stronger than the SPEC's working title in two places, both carried today: c1 and c2 are proved in scratch (the SPEC had them "to write"), so c2's consequence enters the title. The SPEC's "a Total Fixes None of the Parts" was false at one part (S8); corrected, which weakens nothing.

## Each claim with its carriers

| Claim (page point) | Carrier |
|---|---|
| 3.1 Π and the routing | `CensusRow.readings` (Reconciliation.lean L214, DEFINITION, not public); the census's family table (1,164 rows); `roster_size` (Roster.lean L218, public v1.2.0) |
| 3.2 3,134 / 0 / 5,014 of 8,148 on Π | `Certifies` (L236), `admitted_every_value` (L247), `alarm_iff` (L228), GENERAL (held by `pattern-overview`); read-backs `family_light_meson`, `family_exotic_or_candidate`, `family_heavy_meson`, `family_baryon` (CensusEd3/Coverage.lean L108 to L120); `unrouted_no_reading` (proved in scratch, `pattern-colour`) |
| 3.3 the bases on Π (391, 242, 756, 1,741, 4) | the census's report, family-by-basis table, edition 3 (each row checked by program); A3 item 5 (AXIOM) for the 242 named-premise cells |
| 3.4 (i) two domains | `domain_tests_general` (attr-standing-waves C3, proved in scratch, AttrStandingWaves.lean L198) |
| 3.4 (ii) closing in thirds | `triality` (quarks/Quarks/Up/Wholes.lean L108, PROVED, not public); `net_count_integrality` (Composition.lean L82); `wholeTurn_iff` (public v1.2.0, Admission.lean L53); `electric_thirds` (Confinement.lean L59, INSTANCE); `separated_electric` (L94, SPECIFIC; its general form (i)); `charge_at_position` (Composition.lean L57) |
| 3.4 (iii) c2 | `whole_charge_range` (GeneralBatch1.lean L405, proved in scratch, AGREE; held by `quark-attributes` c8); instances `signed_images` (Composition.lean L107); `whole_sectors` (Coverage L136, read-back); CONFINE-1's 1,181 of 1,182 (the census report, quoted) |
| 3.5 associations | `zero_mixed_derivative` (public, Receivers.lean L451); `factors_on_fibres` (public, Algebra.lean L462); read-backs `classified_residual` (L222), `roster_spin_parity` (L377); `attr-antiparticle` 2.10, 2.11; the Attributes page (quoted); condition from msg_1446 (central insight 45) |
| 3.6 c1 | `sum_fixes_no_part` (GeneralBatch1.lean L371), `sole_part` (L391), proved in scratch; instances `total_fixes_no_component` (public L332, K6a), `allocation_freedom` (public, Quarks/Up/Inertia.lean L846, K6b), `blind_daughters` (public L284); textbook case `shear_roster` (public L323) |
| 3.7 classes | `pattern-overview` 3.6; `equality_classes` (public, Census.lean L1650); `roster_distinct` (public L225) |
| 3.8 one construction | `build_particle` (BuildParticleOverview.lean L438, TO COME, four gaps) |
| 3.9 odds; stability | `odds_eq_share_of_physical_volume` (public, gr-site-v2.26.0, CurvedOdds.lean L119); `no_outcome_without_totals` (CollapseDecay.lean L175), `stable_iff_no_separating_option` (L237), proved in scratch |
| 3.10 n1 to n7, the export | owed, each with its holder (R053, R436, R738, n4 with R455, R512, none for n6, R608) |
| E1 to E6 | the SPEC's block; E4 cites `pattern-gravitational-coupling` E1, 3.5, 3.6, 3.9 and Document 6, 3.5 (ii); E2 OC-6 (quoted) |

Numbers checked by program against their sources: the family tallies against Coverage.lean; every family's bases against the census report's rows, and the totals 391 + 242 + 756 + 1,741 + 4 = 3,134 (build.py selfcheck); the roster read from the public file at its tag against `roster_size` (41, 27), `classified_residual` (2Q = sum on all 41), `roster_distinct` (33) and `shear_roster` (15 moved, 14 distinct); c2 at the thirds against K7a and K7b (no size ≥ 3 at p + q ≤ 4; size 3 at whole B first at (4, 1), (1, 4)).

## Where the page says less than a carrier, or differs from the SPEC (rule 9, in so many words)

1. **3.5 conditioned.** The SPEC writes "associations are constraints, not consequences" without condition. Since msg_1446 the Geometry may hold a pairing between spaces; the page writes the condition its carrier has (`zero_mixed_derivative`: a reading that factors through one coordinate) and lists the cross-block question (R744). The carrier's own strength, not less; the same as `pattern-overview` 3.5.
2. **2.7 / 3.7.** The SPEC's 2.7 says "Each class has a reading named that would separate it." For the census's classes the separating readings are named at `pattern-overview` 2.6 (cited). For the roster's classes of equal five-tuples (an electric-only equivalence), the page says only that a reading off the five columns separates them; it does not name one reading per class, because none is named on file class by class. Listed, not a weakening of any carrier.
3. **Stronger than the SPEC:** c1 and c2 are "proved in scratch" (SPEC: to write); the law list gains OPL-0105 (the daughters' S, C, B′ in `blind_daughters` rest on it; the SPEC's list omitted it); E4 carries the condition `pattern-gravitational-coupling`'s E1 gives (a carrier whose rest amount changes along its path is outside the derived class), which is that carrier's own strength.
4. **Numbering.** 3.1 to 3.9 are the SPEC's Part T rows; 3.10 is added (the export and n1 to n7) so that 2.k and 3.k agree (map on the page, 7.2). The SPEC's section "How the decision on a space of its own would be made" is 3.5 (iii).
5. **Edition.** Tallies and bases are edition 3's (Lean exists for 1 to 3); edition 5 is a1.
6. **Pictures A to D** (the SPEC's a7, for Codex) are drawn here as first-pass pictures by `build.py`, each from its read-back or c2's formula, no claim added.

Nothing on file is weakened.

## The owed items, with holders (all in `OPEN_PROOFS.json`)

c1 `sum_fixes_no_part` and `sole_part` (this page; R777; freeze after the hold) · c2 (`quark-attributes` c8; R446) · `domain_tests_general` (R264) · `build_particle` (R441, its four gaps) · n1 TRIP-DOMAIN (R053) · n2 X-g (R436) · n3 production map (R738) · n4 five-part wholes with |Q| = 3 (observation; related R455) · n5 rest energy and binding (R512) · n6 identification of an exotic line (no row) · n7 neutral-meson partner (R608) · stability (collapse-decay; R224, R787, R099) · H-ADD (R455) · AS-P11 (R623) · OPL-0107 (no row; related R713) · cross-block associations (R744) · the hadron identity as law or regularity (R459) · R-BN (R457) · OPL-0105 (no row) · a1 census at edition 5 (related R746) · a2 docstrings (related R450) · a4 physics derivations of c1, c2 (no row) · a5 roster traced (related R659) · the quadratures reading (related R710, R724) · the census classes on 1,196 rows (`pattern-overview` a3).

## Every premise the page uses, labelled (the author's request of 6 December)

| Premise | Label | Granularity or the Collapse? |
|---|---|---|
| Census values at their labels (OC-1) | OBSERVATION; attribution and assignment IMPORT | Neither (inputs); an observation is a collapse (C63), so the Collapse says what an observation is, not what it reads |
| Family label | IMPORT | Neither |
| Routing of the listing's columns | OBSERVATION (a definition on it) | Neither |
| Each space's test | DERIVABLE (DERIVED at its pattern document on the standing-wave axiom) | Granularity carries it |
| Standing-wave axiom; s = ħ on every space | JUST IS (registry 3.1; the unit OBSERVED as anchor) | Granularity |
| A3 item 5: charge and signed B kept in every collapse | JUST IS (axiom); DERIVED for every collapse (`collapse_keeps_of_conservation`) | The Collapse carries it |
| A3.4 at once | JUST IS (axiom; derived in Document 5 on H1) | The Collapse |
| Census rows as constraints | HINT (msg_950), a method | n/a |
| H-ADD (two kinds of share one unit apart) | DERIVABLE (UNTRACED today) | Granularity (which fillings K_Q admits, G46), with the Geometry's modes |
| The thirds' values (SA-8) | OBSERVATION (whole charges); contents IMPORT | Granularity could carry the sizes through m (Y28, the least electric return), with the Geometry |
| OPL-0107 with BN-E15 | IMPORT (DERIVABLE candidate: candidate insight 5) | The Collapse keeps B (A3 item 5); which reading carries B is the Geometry's (Y53) |
| TYPE-EXTENSION (heavy shares' values) | IMPORT | The Geometry (the flavour sector, Y66) |
| Which domain (D-SPACE or D-JOINT) | JUST IS candidate, or OBSERVATION decides (EP-12) | Granularity (TRIP-DOMAIN) with the Collapse (on each space separately, registry 2.2) |
| The Forms | DERIVABLE (selectors), or OBSERVATION decides | The Geometry; Granularity filters |
| A pairing between spaces may exist | HINT (msg_1446) | The Geometry |
| AS-P11 | IMPORT values; OBSERVATION decides (a tagged mode reading) | The Geometry (Y60) |
| The 41 roster rows | OBSERVATION once traced (a5) | Neither |
| OPL-0105 (flavour kept in a strong or EM channel) | DERIVABLE or IMPORT | The Collapse could carry it (C41: which signed readings a collapse changes) |
| Printed columns | IMPORT | Neither |
| Whole first, parts afterwards | HINT (msg_112, msg_884) | n/a |
| ODDS-1's premises (P-AA-SAMPLE, P-WAVE-KEPT, chance premises) | DERIVABLE candidates (UNTRACED) | The Collapse |
| ROLLS-OCCUR | JUST IS candidate | The Collapse (registry 2.1) |
| OCCUPY | JUST IS candidate, or DERIVABLE with C2 | The Collapse |
| Rest energies as laboratories' reductions | IMPORT | Neither |
| Equal fall for carriers of constant rest amount | DERIVABLE (DERIVED in Document 6, cited) | Neither (clocks and rulers); Granularity could carry the one clock factor (central insight 49) |
| CPT pairing behind attributions | IMPORT (DERIVABLE in part: the reversal) | The Geometry's reversal (Y38) |
| How the Collapse works | JUST IS (out of scope, registry 2.1) | The Collapse, out of scope |

## The audit of the page's own Lean (BUILD_COMMON_v2, item 1; by reading, nothing built)

Full table on the page, Appendix C ("audit"). Over the 14 statements held here: **ON CHAIN 2** (`sum_fixes_no_part`; `sole_part`, a one-line candidate); **STEP 0**; **DUPLICATE 3** (`total_fixes_no_component`, library and draft copies, of c1; the draft's `allocation_freedom` of the library's; the draft's `signed_images` of the library's); **SPECIFIC 7** (`roster_size`, `classified_residual`, `roster_distinct`, `roster_spin_parity`: read-backs, no general form owed; `blind_daughters`: general form `factors_on_fibres`; `shear_roster`: the textbook case, general form c1; `charge_shear`: general form c1's transfer step); **UNUSED 2** (`roster_spin_counts`, `two_key_cells`). Held elsewhere and cited: `whole_charge_range` and `signed_choice_range` (`quark-attributes`). Moving out (not audited): the six Roster search statements, the yield statements and the census candidate read-backs (to `bsm-new-particles`).

## Candidate insights (BUILD_COMMON_v2, item 2)

1. **c2 is already proved in scratch.** `whole_charge_range` stands in the checked draft of general batch 1 (CHECK-DRAFT-GENERAL-BATCH-1 row 20: AGREE, recomputed by brute force), yet register row R446 and `quark-attributes`' page list it TO COME. Status: DERIVED with carrier. Rows: R446 (state to "proved in scratch"); this page's c2 row; QAT03.
2. **n4 is answered by c2 for small wholes; for larger ones it is an observation.** For every whole of at most four parts, the stop at ±2 is what composition allows (c2, on H-ADD; K7a); at five parts composition allows ±3 (K7b), so the question narrows to whether a five-or-more-part whole with |Q| = 3 exists, with Granularity's admission of fillings (central insight 26, G46) beside it. Status: DERIVED with carrier (the mathematics); the remainder OBSERVATION. Rows: the n4 row; R455.
3. **One reading of a share inside a tagged whole decides three items.** Both quadratures of each mode at a common epoch (the published page §3.6) would fix which decomposition of a whole's charge is physical (c1 leaves it free: the shear), and it is the same reading as R-PROBE (R710, insight 25) and the allocation's reading of one store (R724, insight 40). Status: candidate (extends insights 25 and 40). Rows: the quadratures row; R710; R724.
4. **OPL-0105 is a premise not on the SPEC's law list.** `blind_daughters`, and every daughter-sum identification of a parent's flavour, rests on a strong or electromagnetic channel keeping signed flavour; it is the flavour half of the Collapse's C41 (which signed readings a collapse changes) and touches insight 24. Status: candidate. Rows: the OPL-0105 row (new); C41.
5. **OPL-0107 may be BN-E15 itself.** The per-share baryon number ±1/3 is what makes B = (u + d)/3 for net share numbers, which is BN-E15's reading of a whole's B (`net_counts` inverts it); so OPL-0107 (UNTRACED) and BN-E15 (IMPORT) may be one IMPORT, not two premises. Status: candidate (by reading `net_counts`, `net_count_integrality` and the draft's D9 label). Rows: the OPL-0107 row; related R713.
6. **n7 is narrowed on file.** `attr-mixing`'s c2 and c3 (`fixed_energy_path_to_partner`, `neutral_at_every_time_iff`, proved in scratch, CHECK-DRAFT-GENERAL-BATCH-3: AGREE) give a path to the partner at fixed energy keeping a total of zero at every angle, and the neutrality test; what drives a pattern along the path, at a rate of its own, is the one missing step (R608), a property of the Collapse (C41) or of the Geometry's free evolution. Status: DERIVED with carrier (the path); candidate (the rest). Rows: the n7 row; R608.
7. **Already on file, cited, not new:** central insights 9 (n1), 10 (n2), 26 (n4's admission half), 28 item 6 (`electric_thirds`, `triality` as instances), 37 (`build_particle`), 38 (OPL-0102 as A3 item 5 with ROLLS-OCCUR), 40 (`allocation_freedom` from c1), 43 (the certificates as instances), 45 (the cross pairing), 46 (production), 49 (equal fall through Granularity).

## Object properties (BUILD_COMMON_v2, item 3)

30 rows in `OBJECT_PROPERTIES.json`: Collapse 12 (keeps charge and signed B; keeps flavour in a strong channel; workings out of scope; the odds; the options an encounter offers; the history set of a whole; stability; rest energy shared among stores; what a registration reads of a share; grouping into outgoing wholes; zero odds for a lone third; each census reading an observation), Granularity 7 (whole-turn test; one unit; TRIP-DOMAIN; a share closes only with its whole; admissible fillings; parity of wholes; admitted wholes and rest energy), Geometry 11 (seven spaces with "+"; pairing between spaces; readings factor through their space; restriction of one history; share values; room on the charge space; which reading carries each hadron number; AS-P11; a whole's stores; forward map to a tag; partner operation). Each names its ledger row (C01, C02, C11, C25, C29, C30, C32, C33, C41, C54, C62, C63; G01, G03, G09, G14, G16, G34, G46; Y02, Y07, Y21, Y26, Y28, Y38, Y42, Y49, Y53, Y60, Y61).

## Rebuilds (BUILD_COMMON_v2, item 4)

The earlier page is The Seven Spaces (Manuscript.md at v2.18.0), §3.2 to §3.6 and Appendix C. Carried word for word (checked by program, check.py (j)): §3.2's "The hadron roster." bullet, §3.4's daughter-sums sentence, §3.6's 205-components bullet, and Appendix C's row on Standard Model representations (in E1). Listed for the word check: L1 (§3.2's lead, "counts", not carried), L2 (Appendix C's "harmonic count", "counted index", carried). Where it said more or less than today's carriers (the page's 7.8): R1 the shear's "identify zero" (stronger today: c1, general); R2 "an explicit electric wave realizes each tuple" (stronger today: `modal_room_general`, every finite family, held by `attr-antiparticle` C3); R3 the hadron identity (same result; now IMPORT, on the law list, rows UNTRACED until traced); R4 daughter sums (same result; its flavour premise OPL-0105 named today); R5 "a total alone identifies none" (stronger today); R6 §3.4's search paragraph, partners and §3.5 moved (`bsm-new-particles`, `lib-anchors`). Nothing published changes here.

## The checks (outputs in `reviews\BUILD-bsm-pattern_work\`)

- `tools\check.py`: **PROBLEMS 0** (14 public Lean links at their release tags and 8 working-copy links into the index repository, each a declaration at its line named in its row; 90 ids, 88 in-page links, all resolve; no message number; words: 0 failed, reported apart: the author's quoted "fit", the approved prose's "count" and "counted" (aq5, L2) and the listed file quotations (L1, L2); no worked example, no toy box, one textbook box headed with the proof gate's sentence and the general case named; 10 quotations of the author found in his archives; 22 local Lean names at their lines; 5 read-backs equal to the page; 8 rows of the census report found; 5 approved passages word for word at the tag; 11 file quotations found). `CHECKS_check.txt`.
- `check_words.py`: 5 hits in "our own sentences", all of them the approved prose (aq5) and the listed quotations L1, L2 of the published page (a number of harmonics, an index and rows, not an amount of energy); 5 in Lean names (code). `CHECKS_words.txt`.
- `check_numbers.py`: APPROX 0, CHOICE 16, VALUE 7, each read: "one textbook case" ×2 (the proof gate's tally); "one metric", "One fixed amount", "one surface" (general relativity's premises as it holds them, comparison side); "one point" (the template's label); "one unit of charge" and "u − d = 1" ×4 (H-ADD's step, the hypothesis c2 needs; the check found the formula fails at a step of 2); "one value" (a function's value, mathematics); "one agreeing point" (`build_particle`'s export, its holder's words); "two values" and "d = −1/3" (the thirds, SA-8's observed anchors, an instance); "one observed particle", "one place" (the definition of a whole); "three objects" ×3 (the theory's objects, a label); "single particles" (an objection's words); "0.15", "0.85" (OC-6, quoted). `CHECKS_numbers.txt`.
- `check_L.py`: 0 mentions of L. `CHECKS_L.md`.
- `check_local_links.py`: 119 local links, 22 web links, 0 problems (run after this hand-back and the two json files were written). `CHECKS_links.txt`.
- Renders, light and dark, of ten blocks (`renders\`), looked at: the top with the claim box and header, the block on established physics, Pictures A to D, 3.4, Section 5, the textbook box, Appendix C. Changed after looking: Picture C's legend and its band label overlapped the plot and a bar label; moved, frame enlarged.

## For the author

This page sets every composite particle in the listing (1,164 rows: mesons, baryons and the exotic lines) against the seven internal spaces. Nothing fails, but most of what passes is the listing's own assignment, which could not fail. What the pattern does give: with the pieces' charges in thirds, a particle has a whole charge exactly when its baryon number is whole, for any number of pieces, and no particle of four pieces or fewer can reach a charge of 3; at five pieces it could, so whether one exists is for observation. And a total never fixes its pieces, so the textbook's quark content of each particle is one way of splitting it among many (the one specific case shown, the rearrangement of the roster, is listed to you as the proof gate's textbook case). Nothing to answer; both general statements are already proved in scratch and wait, with every proof, until all waves are built.

## For Codex (the division of `CODEX_CLAUDE_DIVISION.md`)

a1 (the census on Π at edition 5 by program: family × space × basis, and Π's part of the whole charges; sources `LEAN\patterns\quarks\evidence\census-ed5\`); a5 (each of the 41 roster entries traced to its census row with its label, from `Patterns\Finite\Roster.lean` and the census files); a2's docstrings in draft; final code of Pictures A to D if wanted (first-pass versions are in `tools\build.py`). After the hold: c1's freeze and placement as `Patterns/Finite/Totals.lean` (pure mathematics; its card in the SPEC and on the page, Appendix C).

## Tokens

About 220,000 tokens of context in this run, as best I can tell (about 450 KB read: the brief and its read-first files, the SPEC, the four hand-backs' candidate sections, the central insights' relevant entries, the register's rows by program, the ledgers' row lists, the general-batch-1 draft and check at the bsm-pattern section, the census README's family, bases and CONFINE-1 parts, the published page's passages, the Lean statements cited; then the page, about 159 KB, written in parts).

## Files

- `TR\docs\bsm-pattern\bsm-pattern.html` (built) and `parts\p00_head.html` to `p12_tail.html`
- `TR\docs\bsm-pattern\OPEN_PROOFS.json`, `OBJECT_PROPERTIES.json`
- `TR\docs\bsm-pattern\tools\` (`build.py`, `check.py`, `render.py`, `pagetext.py`)
- `TR\docs\bsm-pattern\reviews\BUILD-bsm-pattern_work\` (`CHECKS_check.txt`, `CHECKS_words.txt`, `CHECKS_numbers.txt`, `CHECKS_links.txt`, `CHECKS_L.md`, `renders\`)
