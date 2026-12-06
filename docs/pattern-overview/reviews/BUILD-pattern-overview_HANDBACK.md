# BUILD-pattern-overview · hand-back

**State (Sunday 6 December 2026, 13:58 PST, by `date`; the 2026 Laptop).** THEORY_COMMON read; GR_PROMPT.md read (the page touches equal fall and changes at once, in its block on established physics only). DONE: the first-pass page `TR\docs\pattern-overview\pattern-overview.html` (built from `parts\` by `tools\build.py`), `OPEN_PROOFS.json` (20 rows), `OBJECT_PROPERTIES.json` (22 rows), the tools (`build.py`, `check.py`, `render.py`, `pagetext.py`, `readme.txt`), the checks and renders in `reviews\BUILD-pattern-overview_work\`. Nothing derived; no proof written or launched (msg_1449); no Lean built; no other file changed; no sub-agent. NEXT: the project manager's pass (merge the rows, the candidate insights and the object properties); after the hold, the freeze of card c1.

## The title, and why it is that strong

"The Pattern We Observed in Each Space: On All Seven Internal Spaces at Once, Every Reading of the Particle Census Passes Its Space's Test (3,209 Cells, No Alarm, in Every Edition with Lean); Four Spaces Have No Reading on Any Row; Most Passing Cells Rest on the Listing's Assignments, and 412 on an Observation on the Row's Own Tag; the Seven Readings of One History, Each from an Allowed Wave of Its Space, Lie in the Product of the Seven Images, So Passing on Every Space Is Necessary for One Whole, and That It Is Not Sufficient Is a General Statement Still to Come; and on the Forms on File the Census Fixes No Constant"

- "Passes its space's test": what the census certificates prove (8,372 per edition, `Certifies`, three foundations only). It does not say "has its own standing wave with its energy": on spin that waits on the round three-sphere's spectrum (BLOCKED; central insight 16), exactly as the SPEC's title note says.
- "Most ... assignments; 412 on an observation": 1,768 of 3,209 (edition 3) are assignments; 412 are observations on the tag. Said in the title so that agreement on assignments is not read as a result.
- "Each from an Allowed Wave of Its Space": the hypothesis `H_local_domains` of `whole_in_product`, kept in the title (a title is part of the result).
- "That It Is Not Sufficient Is a General Statement Still to Come": card c1 is stated, not frozen, not written (R440). The SPEC's working title stated strictness as a result ("Which Can Be Strictly Larger Than the Whole's"). The fixtures on file (`three_space_fixture`, `seven_sign_fixture`) are proved instances of a chosen size; by the proof gate (5a, "One chosen case never carries it") they carry nothing, so the title names c1's state instead. See "Where the page says less".
- "On the Forms on File": the zero rows of 3.9 rest on the Forms' forward equations (UNTRACED); the condition stays in the title.

## Each claim with its carriers

| Claim (page point) | Carrier |
|---|---|
| 3.1 routing R(r, σ); [ ] on K_C, K_F, K_G, K_E | `ParticlePatterns.CensusRow.readings` (Reconciliation.lean L214, DEFINITION, not public); OC-1 labels |
| 3.2 the census statement, GENERAL over r and σ | `Certifies` (L236), `admitted_every_value` (L247), `alarm_iff` (L228), `admitted_every_observed` (L267), `observed_alarm_iff` (L270); each space's test as its pattern document's |
| 3.3 3,209 / 0 / 5,163; per space; bases (edition 3) | CensusEd3/Coverage.lean `population_size` (L56), `counts_*` (L60 to L88), `family_*` (L92 to L120); the census README (bases table; editions 1 to 3 identical; 9,639 theorems per edition on three axioms); A3 item 5 (AXIOM) for the 247 named-premise cells |
| 3.4 (i), (ii) inclusion in the product | `product_image` (public v1.2.0, Algebra.lean L903, GENERAL); instances `common_history_subset` (L915), `whole_in_product` (ManualLeaves.lean L337); hypothesis `H_local_domains` |
| 3.4 (iii) converse | not yet understood: n2, held by `particle-standing-waves` 3.1, 3.3 (R436) |
| 3.4 (iv) not sufficient | c1 `parity_joint_strict`, TO COME (R440); physical reading `fixed_total_reading` (Joint.lean L26) with the UNTRACED term U₀·x·y |
| 3.5 associations are constraints (Forms on file) | `zero_mixed_derivative` (Receivers.lean L451, held by `objects-framework`), `factors_on_fibres` (Algebra.lean L462, held by `attr-standing-waves`); read-backs `fractional_spin` (Census.lean L1536), `double_charge_spin` (L1542); sector table 961/0/235 (`counts_sector_BN`) |
| 3.6 classes | `equality_classes` (L1650), `tie_count_formula` (L1656), frozen list |
| 3.7 candidates | `Candidate` (Reconciliation.lean L297); `whole_candidates`, `spin_candidates` (Coverage.lean L144, L148); the README's candidate list |
| 3.8 reach | `empty_signal` (L459, held by `pattern-charge`), `no_uniform_exposure` (L466, GENERAL), (iii) one line of Mathlib; `exposure_excludes`, `no_finite_exposure` instances at ln 10, to leave citations (msg_1198) |
| 3.9 no constant fixed | `dot_add_of_qdot_zero` (Lemmas.lean L43), `exists_fit` (L112); forward equations UNTRACED; the README's "No constant is fixed."; anchors from `lib-anchors` (AN-1, AN-2, CODATA 2022 G) |
| 3.10 NO-READING form | the routing's definition; C1 `unrouted_no_reading` (`pattern-colour`'s card, to come) |
| 3.11 n1 to n5 | owed, each with its holder (R053, R436, Part VIII, the four pattern documents, R443) |
| E1 to E6 (block on established physics) | the SPEC's block; E3 cites `pattern-gravitational-coupling` 3.3, 3.6 and Document 6, 3.5 (ii), (iv); E4 A3.4; E5 U-1, U-2 (Part I) |

Numbers checked against their sources by program: every tally of 3.3 against the Coverage file (check.py (i)); the bases add up (build.py selfcheck: 412 + 247 + 761 + 1,768 + 3 + 18 = 3,209; per space 1,195, 980, 1,034); 15 + 12 + 19 = 46. G is carried as CODATA 2022 prints it, 6.674 30(15) × 10⁻¹¹ m³ kg⁻¹ s⁻²; C is not printed (msg_1224).

## Where the page says less than a carrier, or differs from the SPEC (rule 9, in so many words)

1. **Strictness (title, claim, 2.4, 3.4).** The SPEC's title and 2.8 state "can be strictly larger" as a result; the page states it as card c1, to come. Reason: the only carriers on file are the fixtures, proved for chosen sizes (4 of 8, 64 of 128). As mathematics an existential "can be" is witnessed by one instance; the proof gate (5a, msg_1189, msg_1199) says a counterexample is carried only by the general class, so the page does not let the fixtures carry it. Nothing on file is weakened: no general carrier exists. The premise of general relativity this touches is E2's (independent draws on a product); the burden stays on it.
2. **3.5 conditioned.** The SPEC writes "associations are constraints, not consequences" without condition. Since msg_1446 the Geometry may hold a pairing between spaces; the page writes the condition the carrier has (`zero_mixed_derivative`: a reading that factors through one coordinate) and lists the cross-block question as owed. This is the carrier's own strength, not less.
3. **Summary point 1 of the published page** ("each measured reading ... has an explicit standing wave ... with its energy") is said less: on spin the spectrum is BLOCKED today. The published page said more than today's carriers.
4. **The 247 named-premise cells** are said stronger than the census labels them: the census calls OPL-0240 IMPORT; A3 item 5 (AXIOM, A3_AND_P0_v0.6 line 10) carries it.
5. **Not carried (set aside, d1):** the published page's I03-TIME, I03-SPACE, (T), (S), the CE example and its 3/8 share (the Collapse's workings, registry 2.1). Not a weakening: out of scope by the author's word.
6. **Numbering.** 3.1 to 3.9 are the SPEC's Part T rows unchanged (other pages cite 3.2 and 3.4); the SPEC's prose points are merged to match (map on the page, 7.2); 3.10 and 3.11 added.
7. **Edition.** The bases and tallies are edition 3's (Lean exists for 1 to 3); edition 5 is a2's (Codex). The SPEC says the same.

## The owed items, with holders (all in `OPEN_PROOFS.json`)

c1 `parity_joint_strict` (this page; R440; Codex after the hold) · the term joining two spaces' readings (c1's physical reading; candidate: the overlap's cross pairing) · `H_local_domains` as a substitution into GEO-X-11 · n1 TRIP-DOMAIN (`attr-standing-waves` 3.7; R053) · n2 X-g (`particle-standing-waves`; R436) · n3 production map and lower bound (Part VIII, `bsm-new-particles`) · n4 R-colour (`pattern-colour`; related R486), R-flavour (`pattern-flavour`), R-gravity (`pattern-gravitational-coupling`), R-receiver (`pattern-charge-coupling`; related R530) · n5 (R443) · 3.9's zero rows per Form (each `space-*`) · the cross-block question of 3.5 · C1 `unrouted_no_reading` (`pattern-colour`) · the spin spectrum (`space-spin`; related R275) · a2, a3 (Codex) · a6 physics derivations · I-store (related R442). Also a1 (docstrings) and a4 (the register to `lib-anchors`), housekeeping, listed on the page (7.8).

## Every premise the page uses, labelled (the author's request of 6 December)

| Premise | Label | Granularity or the Collapse? |
|---|---|---|
| Census values at their labels (OC-1) | OBSERVATION; attribution, assignment, search hypothesis IMPORT | Neither (inputs); an observation is a collapse (msg_714), so the Collapse says what an observation is, not what it reads |
| Routing of the listing's columns | OBSERVATION (a definition on it) | Neither |
| Electric test: whole lattice of one unit | JUST IS (the standing-wave axiom; registry 3.1 for ħ); primitive identification UNTRACED, DERIVABLE | Granularity carries it |
| Spin test: degree on k = 1 (UNTRACED) or the k = 2 return (conditional) | DERIVABLE, or OBSERVATION decides (a registered winding) | Granularity (READ-TURN, G10) |
| Inertia test: rest energy as one store | DERIVABLE (the ownership map, R442) | The Collapse (which stores a whole holds through a decay, C30); the Geometry (Y49) |
| Census rows are constraints | HINT (msg_950), a method | n/a |
| Total charge kept through a decay | JUST IS (axiom A3 item 5); DERIVED for every collapse (`collapse_keeps_of_conservation`) | The Collapse carries it |
| Attribution (particle–antiparticle; charge states) | IMPORT (DERIVABLE in part: the reversal, `attr-antiparticle`) | Neither directly; the Geometry's reversal |
| Listing's assignments and reductions of rest energies | IMPORT | Neither |
| `H_local_domains` | DERIVABLE (GEO-X-11) | Granularity, if A_σ is the admitted set (n1) |
| A3.1 total kept | JUST IS (axiom) | The Collapse keeps it |
| The term U₀·x·y joining two readings | DERIVABLE candidate (OV-0 cross pairing) | The Geometry (pairing); the Collapse keeps the total |
| The Forms and their forward equations | DERIVABLE (selectors), or OBSERVATION decides | The Geometry; Granularity filters |
| A pairing between spaces may exist | HINT (msg_1446) | The Geometry |
| Search exposure and response; Poisson construction | IMPORT | The Collapse's odds could carry production (candidate) |
| s = ħ on every space | JUST IS (registry 3.1; AN-1) | Granularity (the unit of the axiom) |
| C | JUST IS (registry 3.2; AN-2), exact by SI | Neither |
| G (CODATA 2022) | OBSERVATION | Neither |
| A3.4 at once | JUST IS (axiom; derived in Document 5 on H1) | The Collapse |
| Equal fall (Document 6) | DERIVABLE (DERIVED there, cited); special relativity at a place IMPORT | Neither (clocks and rulers) |
| Quark row is a share (family flag) | IMPORT | Granularity (which whole a share belongs to) |
| How the Collapse works | JUST IS (out of scope, registry 2.1) | The Collapse, out of scope |

## The audit of the page's own Lean (BUILD_COMMON_v2, item 1; by reading, nothing built)

Full table on the page, Appendix C. Totals over 49 statements held here: **ON CHAIN 11** (`CensusRow.readings`, `Certifies`, `admitted_every_value`, `alarm_iff`, `observed_alarm_iff`, `Candidate`, `product_image`, `no_uniform_exposure`, `dot_add_of_qdot_zero`, `exists_fit`, and c1 to write); **STEP 2** (`fixed_total_reading`, `tie_count_formula`); **DUPLICATE 4** (`admitted_every_observed` of `admitted_every_value`; `common_history_subset` and `whole_in_product` of `product_image`; `multiplier_family_preserves` of `dot_add_of_qdot_zero`); **SPECIFIC 29** (19 edition-3 Coverage read-backs, 3 frozen-list read-backs, 5 toy fixtures with `twenty_one_pairs`, 2 instances at ln 10; general forms named: c1, `no_uniform_exposure` with 3.8 (iii); read-backs are observations, no general form owed); **UNUSED 3** (`poisson_x90`; `coord_fixed_of_combination`, `row_needed`, which serve `lib-anchors`' register). Edition 1 and 2 Coverage files repeat the read-backs (not counted).

## Candidate insights (BUILD_COMMON_v2, item 2)

1. **c1's physical premise is a cross pairing between spaces.** The toy's "preparation's term" U₀·x·y (UNTRACED) joins two spaces' readings; DERIVE-OVERLAP's OV-0 (checked and fixed) gives exactly such a joining a type (cross blocks between spaces, D3/D4), and msg_1446 allows it. If a nonzero cross pairing at a fixed total (A3.1) is that term, c1's physical reading rests on the Geometry's pairing, not on an untraced preparation. Status: candidate. Rows: the second row of OPEN_PROOFS.json; R440; related R012, R013.
2. **The same pairing reopens 3.5.** "Associations are constraints, not consequences" holds where every cross block is zero (the hypothesis of `zero_mixed_derivative`). With cross blocks allowed, whether any listed association (fractional charge with j = ½; (−1)^{2J} = (−1)^B) is a consequence of a pairing is a question for the mathematics, and it is the same question as Granularity's G16 (R-BN, what ties the number of shares to the parity of the degree). Status: candidate. Rows: the cross-block row of OPEN_PROOFS.json; R457. This likely touches `pattern-spin` 3.7 and `pattern-charge` 3.7 too (each states its association as a constraint).
3. **The 247 "named premise" cells rest on an axiom, not an import.** OPL-0240 (IMPORT in the census) is A3 item 5 applied to a decay (a decay is a collapse; `decay_totals_kept`). The same as quark-up's candidate 1 (OPL-0102); one relabelling sweep of the census (a2 at edition 5) would mark these cells OBSERVED on an AXIOM. Status: DERIVED by reading (A3_AND_P0_v0.6, item 5; `collapse_keeps_of_conservation`). Rows: the a2 row.
4. **Two of the four census-wide general statements are one line from the other two.** `admitted_every_observed` is `admitted_every_value` with an extra hypothesis dropped (its proof is `fun v hv _ => h.2 v hv`); `observed_alarm_iff` is `alarm_iff`'s equivalence on the observed sub-list. For the minimum-chain audit: ONE-LINE candidates; the pattern documents that list them as their own (S1) need cite only `admitted_every_value` and `alarm_iff`. Status: DERIVED by reading the proofs. Rows: none (no open row; a1's docstrings).
5. **"The census fixes no constant" narrows to one space.** With s = ħ on every space (AN-1), a whole charge q/Δ = m and a spin label carry no constant by construction (rows zero exactly); only a rest energy could, through K_I's Form, and there the unmeasured amplitude is rescaled. So 3.9's owed per-space derivation is, in substance, K_I's forward equation (with `pattern-inertia`). Status: candidate (by reading the census's quantities). Rows: the 3.9 (iii) row; R443 (n5) unchanged.
6. **n3's production map may be ODDS-1 on the joint set.** The odds of a collapse are settled (the share of physical volume); a production map from a prepared whole is those odds over the outcomes of the collapse whose input is the whole, which needs the whole's joint set (X-g). So n3 (a) would reduce to ODDS-1 plus n2. Status: candidate. Rows: n3 (a), n3 (b); R436.
7. **Already on file, cited, not new:** central insight 10 (n2 is X-g; v0.3 already lists "pattern-overview n2" as the same step), 9 (n1), 13 (n4: no forward map but K_Q's), 16 (the spin spectrum), 5 and S3 (one unit; the fixed values).

## Object properties (BUILD_COMMON_v2, item 3)

22 rows in `OBJECT_PROPERTIES.json`: Collapse 8 (keeps the total; keeps the readings' totals; the history set of a whole; separately on each space; at once; production from a prepared whole; workings out of scope; which stores through a decay), Granularity 5 (the whole-turn test with one unit; trip domain; READ-TURN; shares and degree parity; the occupied spin winding), Geometry 9 (seven spaces with "+"; a pairing between spaces; the restriction of one history; each Form; readings factor through their space; forward equations keep census readings; forward maps of four spaces; a whole's stores; the spin spectrum). Each names its ledger row.

## Rebuilds (BUILD_COMMON_v2, item 4)

The published page (The Seven Spaces, Manuscript.md at v2.18.0) is the source of 22 passages of approved prose (checked word for word by program, check.py (j)) and of hints. Where it said more or less than today's carriers, the page's table 7.7 lists: L1 to L12, and five more: summary 1 (said more on spin), summary 2 (three unread spaces; today four: stronger), summary 3 and §3.1 (an example, now a toy; c1 to come), summary 5 and §3.4 (spin from 5/2 up open on the frozen list; on the census open from 17/2), summary 6 (equal fall: stronger today), §3.4's ln 10 (general now), §3.5 and §3.6 (to their holders), §4 (to `lib-lean`). Nothing published changes here.

## The checks (outputs in `reviews\BUILD-pattern-overview_work\`)

- `tools\check.py`: **PROBLEMS 0** (23 public Lean links at v1.2.0, each a declaration at its line named in its row; 115 ids, every in-page link resolves; no message number; words: 0 failed, 2 quoted words of the author ("fit", "record") reported apart; one toy box, headed and opened as the proof gate says, no worked example; 14 quotations of the author found in his archives; 13 local Lean names at their lines and 9 read-back values equal to the page's; 22 approved passages found word for word in the published page at its tag; 7 quotations of files found). `CHECKS_check.txt`.
- `check_words.py`: 0 in our own sentences. `CHECKS_words.txt`.
- `check_local_links.py`: 106 local links, 0 problems (after this hand-back and the two json files were written). `CHECKS_links.txt`.
- `check_numbers.py`: FAILED groups APPROX 0, CHOICE 10, VALUE 19, each read. After rewording six (one metric, one place, one fixed amount, two observers, one value, every two points), what stays: CHOICE "two particles" and "three dimensions" (the published page's approved prose; three distance coordinates are the allowed specific case), "three objects" ×5 (the theory's three objects, a label), "two values" ×2 (c1's hypothesis "two marked values on each coordinate of T", the least the parity needs, general over every family), "one chosen case" (the proof gate's own sentence, saying a case does not carry); VALUE "k = 1", "k = 2" (the names of the spin windings on file, premises with their labels, not a case chosen here), "n = 7" ×3 (the Geometry's number of internal spaces, with every statement general in n, and twice in the audit naming instances), "t = 0" (a derivative equal to zero, read as a value by the tool), "6.674" ×3 (G as CODATA 2022 prints it, an observation), "6.73858" (the published page's historical value, listed as L3). `CHECKS_numbers.txt`.
- `check_L.py`: 0 mentions of L on the page. `CHECKS_L.md`.
- Renders, light and dark, of eleven blocks (`renders\`), looked at: the four pictures, the claim box and header, the established-physics block, 3.3, 3.4, Section 5, the toy box, Appendix C. Changed after looking: Picture D's unread spaces drawn as visible dashed lines, and the inertia line's open mark at 0 replaced by a tick (it read as a candidate).

## For the author

This page puts every particle row of the listing on all seven internal spaces at once. Nothing fails its space's test, but most passing values are the listing's own assignments, which could not fail, and four spaces are read by no row at all. One history's seven readings lie in the product of the seven images, so passing everywhere is necessary for a particle; the general statement that it is not sufficient (card c1) is written down and waits, with every proof, until all waves are built. One thing for you to know, nothing to answer: since your word of 6 December that the Geometry may hold a pairing between spaces, the page's statement that the listed associations (fractional charge with spin ½, and the like) are constraints holds where no pairing joins two spaces; whether a pairing carries any of them is now a question for the mathematics, and the toy's joining term may be exactly such a pairing (candidate insights 1 and 2). The toy calculation in the box (4 of 8, 64 of 128 lists) is listed to you by the proof gate.

## For Codex (the division of `CODEX_CLAUDE_DIVISION.md`)

c1 (pure mathematics; its card on the page, Appendix C, and in the SPEC); a2 (the tallies and bases at census edition 5 from `LEAN\patterns\quarks\evidence\census-ed5\`); a3 (the associations and the classes of equal readings on the 1,196 rows). Sources: the SPEC and the files its rows name.

## Tokens

About 230,000 tokens of context in this run, as best I can tell (about 420 KB read: the brief and its read-first files, the SPEC, the three hand-backs' candidate sections, the central insights' relevant entries, the register's rows by program, the ledgers' row lists, the published page §1, §3 and the appendices, the census README's first 196 lines, the Lean statements cited; then the page, about 153 KB, written in parts).

## Files

- `TR\docs\pattern-overview\pattern-overview.html` (built) and `parts\p00_head.html` to `p12_tail.html`
- `TR\docs\pattern-overview\OPEN_PROOFS.json`, `OBJECT_PROPERTIES.json`
- `TR\docs\pattern-overview\tools\` (`build.py`, `check.py`, `render.py`, `pagetext.py`, `readme.txt`)
- `TR\docs\pattern-overview\reviews\BUILD-pattern-overview_work\` (`CHECKS_check.txt`, `CHECKS_words.txt`, `CHECKS_numbers.txt`, `CHECKS_links.txt`, `CHECKS_L.md`, `renders\`)
