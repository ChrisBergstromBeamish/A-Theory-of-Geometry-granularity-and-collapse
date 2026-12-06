# BUILD-pattern-inertia · hand-back

**State:** DONE (first pass), Sunday 6 December 2026, started 13:27 PST, written 13:58 PST (by `date`). THEORY_COMMON read; GR_PROMPT.md read (the page touches special relativity at one place, equal fall and the step that merges the frames' values); PROOF_GATE read; BUILD_WAVE_1_MESSAGE and BUILD_COMMON_v2 read whole; CENTRAL_INSIGHTS v0.3 (entries 9 to 14) and the candidate insights of `unify-gravity` and `build-particle-overview` read. The page `docs\pattern-inertia\pattern-inertia.html` is built from `parts\` by `tools\build.py`, in the article template's order: claim box C1 to C11; header; the block on established physics, E1 to E5; Sections 1 to 7; Appendices A to D; three pictures drawn from the census and the printed comparisons. It derives nothing new and proves nothing new: every result is cited from its carrier at the carrier's strength. `OPEN_PROOFS.json` (25 rows, 13 with a register id) and `OBJECT_PROPERTIES.json` (20 rows) written by `tools\make_open_proofs.py`. All checks clean or every hit read (below); rendered in light and dark and looked at. No sub-agent spawned; nothing written outside `docs\pattern-inertia\` (the SPEC untouched); no Lean built; no push. NEXT: the independent review (T8); then c3 (frozen now), c1 at `space-inertia`, c2 after it.

Paths below are under `TR\docs\pattern-inertia\` unless they start with a drive letter.

## The title, and why it is that strong

- H1: the author's index entry, **The pattern in the inertia space (K_I)**, under his heading "The patterns:" of Part VII.
- Working title: the SPEC's, with one condition added: *The Pattern in the Inertia Space (K_I): On the Selected Form, Every Rest Energy in the Particle Census, Read as One Store, Has a Standing Wave at Every Degree (No Alarm); a Whole's Rest Energy Fixes Only Its Total; the Listing Fixes None of the Circle's Three Constants.* Why that strong: "On the Selected Form" is the condition every wave statement carries (IP1, IP2, IP4, UNTRACED; no selector for K_I), which the SPEC's title left out; "Read as One Store" names I-store, without which no reading could fail (C4); "No Alarm" is `pattern-overview` 3.2 at σ = I over 1,196 certificates per edition; "Fixes Only Its Total" is `allocation_freedom` (N ≥ 2 stores, any real energies; an instance of `sum_fixes_no_part`); "Fixes None of the ... Three Constants" is the rank statement with each row's own amplitude (four columns on file, c3 for every number). What the standing-wave axiom adds waits on K-I.1 and on c1, so the title does not say it.

## Each claim with its carriers

| Claim | Statement (short) | Carriers, with status |
|---|---|---|
| C1 | R_I(r): one reading per row (location, band, upper limit; blank none); edition-5 labels 605 / 419 / 10 / 162 | `CensusRow.inertiaReadings` (DEFINITION; census Lean, patterns root, not public, one review); census ed. 5 |
| C2 | Admitted ⟺ positivity; every admitted value has a wave of that energy at every degree; upper limits never fail | `Reading.Admitted` (DEF); `inertia_image`, `energy_band`, `energy_limit`, `energyUpper_admitted` (not public, one review); `inertia_positive_range`, `standing_energy`, `standing_action` (public, no review); `standing_wave_on_wave`, `wave_equation`, `wave_periodic`, `wave_mean_zero` (public, case file) |
| C3 | 1,034 / 0 / 162 every edition; bases 297 / 725 / 10 / 2; kinds 957 / 75 / 2 | `pattern-overview` 3.2 (`Certifies`, `admitted_every_value`, `alarm_iff`, `admitted_every_observed`, `observed_alarm_iff`); 1,196 certificates per edition (eds 1 to 3); eds 3 and 5 rest-energy columns equal entry by entry (read by script, this build) |
| C4 | a passing cell is a witness; without I-store nothing could fail | one line of algebra (a6); `sum_fixes_no_part` (checked draft, general-batch-1, AGREE, not frozen) |
| C5 | one total; N − 1 free directions; ownership data fix the allocation; SA-5's pair for the whole iff K = E₀q with its derivative; on-or-off clocks: iff S_off = 0 at V ≠ 0 | `allocation_freedom`, `redistributions_rank`, `ownership_data_fixes`, `ownership_map` (public, case file); `pair_iff` (FROZEN row 41, placed, not public); C3-T (R507, scratch) as the substitution written out |
| C6 | closings on each cycle; c1's images; c2's 𝒩 | `circle_closings` (public, no review); c1 TO COME (`space-inertia`); c2 TO COME (here) |
| C7 | reversals keep every store; eleven comparisons as constraints | `stores_even`, `rest_even` (patterns root, review pending, R514); the listing's comparisons (OBSERVED through reductions) |
| C8 | σ ≤ Σ\|g_j\|σ_j; a difference's freedom; relations IMPORT | mathematics (Lean owed); `inertia_difference_freedom` (public); `held_out_roots` (explanation only) |
| C9 | candidates: allowed and not occupied | `Candidate` (DEF) with C2 |
| C10 | rank[M \| 2·Id_m] = m; no constant fixed | `nuisance_amplitude_rank`, `nuisance_marginal_rank` (public; four columns, SPECIFIC in k); c3 TO COME |
| C11 | e + W = √(e² + C²I²) ⟺ 2eW + W² − C²I² = 0 | `impulse_residual` (public, no review) |

## Where the page says less than a carrier, or differs from the SPEC (rule 9, in so many words)

No place writes a result weaker than its carrier. Differences from the SPEC, each with its reason:

1. **The title gains a condition** ("On the Selected Form"): the SPEC's title was wider than its carriers, which hold on IP1, IP2, IP4 only. Not a weakening of any carrier.
2. **3.5 carries the store off the clock by `pair_iff`, not by `mixed_response`/`mixed_response_separates`.** Those two are SPECIFIC (two stores; one the 3, 2, 0.9C fixture's source) and are scrubbed from the page (PROOF_GATE point 9); `pair_iff` gives the condition for every clock family of every number of entries, and the on-or-off family is its instance by substitution (C3-T, R507). What the page does not state: C3-T (d)'s value of the whole's invariant (exactly when S_on·S_off = 0); it is in scratch, SPECIFIC with `pair_iff` as its general form (R507), and is cited by row, not as a claim.
3. **Figure C is not drawn** (the SPEC: "after c1's T1").
4. **Placement of carried prose:** the neutrino-bounds paragraph and the opening sentences of the width register are in 7.7, not Section 2; the register's table stays with the published page (a secondary document) and its survival paragraph moves to `collapse-decay`, as the SPEC's PORT routes DY.
5. **Numbering:** the SPEC's points 2.1 to 2.12 and its rows 3.1 to 3.8 are joined into 13 points, 2.k, 3.k, 4.k, 5.k one point (3.4 SPEC → 3.4 and 3.5 here; 3.5 → 3.7; 3.6 → 3.8 and 3.9; 3.7 → 3.10; 3.8 → 3.11; 2.11 → 3.12).
6. **Editions 4 and 5:** the SPEC says they "relabel J and P only"; the build read the 20 rest-energy columns of editions 3 and 5 and found them equal for all 1,196 rows. Stronger than the SPEC, at an observation's strength.
7. **E5's words:** the SPEC's "its rest amount not entering" is not Document 6's wording; the page states 3.1 (ii) and 3.5 (iv) in their own content, as `space-inertia`'s builder did.
8. **`held_out_roots`** is cited only as explanation of an IMPORT relation; no claim rests on it.
9. **Two worked passages set aside in marked boxes** (the Higgs boson's preparation number in the opening table; the spring example in A), list (d) d2; each named with its general statement in 7.2. No toy calculation stands on the page (T = 0).
10. **Patterns-root links:** the census Lean (`particle-patterns`) is not public, so its declarations print as code with "patterns root, local only, not public"; the public copies in `particle-reconstruction-lean-proofs` are checked by statement against the patterns root (equal for all 17; two files, `TripsCycles.lean` and `Numerics.lean`, differ from the root's copies outside these statements).

## Owed items, with holders (the 25 rows of `OPEN_PROOFS.json`, in short)

c2 `census_on_admitted_image` (this page, after c1 and its own T1); c3 `nuisance_rank_any` (this page, frozen now, pure mathematics); c1 (`space-inertia`, R501); the error-bound statement (I.DIFF.bound; Mathlib first); a6 citations (I.OWNER.binding, I.MODE.image) with R508; a1 docstrings; a2 moves (R509); a3 quark routing (generator); publication of the census Lean (04 B10 = D-H1); `sum_fixes_no_part` freeze (`bsm-pattern` c1); `pair_iff` publication (R506); `stores_even`/`rest_even` (R514); the ownership map (R512, general R442); K-I.1 (R045, R055); TRIP-DOMAIN (R053); the constants' values (R513); the energy–inertia quartet (n5); neutrino absolute energies (n6); A3-M (R022); part (γ) (R502); the Form's selector (R102); the physical partner (R460); physics derivations a8 (R432); a5 full-precision arithmetic; a4 an observations-file row for the census rest-energy column.

## Every premise, labelled, and whether the Granularity or the Collapse could carry it

| Premise | Label | Granularity or the Collapse? |
|---|---|---|
| A2 (K_I among the internal spaces) | JUST IS (registry 1.5) | the Geometry |
| A3.1 to A3.4 | JUST IS (axiom) | the Collapse keeps every total (registry 2.1) carries A3.1 inside a collapse |
| The standing-wave axiom | JUST IS (axiom, the author's yes) | Granularity itself |
| s = ħ (AN-1); C (AN-2) | OBSERVATION (anchor); JUST IS (registry 3.1, 3.2) | Granularity (the unit) |
| IP1, IP2, IP4 (the Form) | JUST IS candidate (selected; UNTRACED); DERIVABLE by a selector | the Geometry; Granularity could constrain it (admissible standing waves) |
| I-store | IMPORT-like choice (UNTRACED); replaced by OBSERVATION (per-store data) | **the Collapse could carry what replaces it**: how a whole's rest energy is allocated (ledger C30) |
| IP3's clock (SA-5) | DERIVABLE (FOLLOWS) on A3-M | the Collapse and Granularity, through A3-M (C17) |
| IP3's coupling, part (γ) | DERIVABLE candidate | **the Collapse** (what clock a created store gets; the author's hint of 30 November 2026; C31) |
| The ownership map (WM ownership, DEF IN1b) | OBSERVATION decides; DERIVABLE as a general map | the Collapse (allocation) and Granularity ("granularity supplies values for every dimension") |
| OP02-E3 (each store entered once) | DERIVED for identified stores | — |
| The census values | OBSERVATION (OBSERVED as evaluated / as a range); 10 IMPORT | the Collapse (each value is read from collapses in an apparatus; registry 2.1) |
| PDG-reduction, PDG-conjugate, PDG-shared-node, I-range-centre, I-pole | IMPORT | PDG-reduction is the forward map from an instrument to an energy (central insight 13's missing kind); not on file from the objects |
| Census rows as constraints | HINT (the author's yes) | — |
| AS-E02; AS-P03 to P09; AS-P14; AS-P11 or G4 | DERIVED; UNTRACED; SA-5 or IMPORT; UNTRACED or OBSERVATION | the Geometry (the reversal); G4 |
| D-SPACE (TRIP-DOMAIN) | JUST IS candidate; OBSERVATION decides (EP-12) | Granularity and the Collapse (whether it acts on each space separately) |
| K-I.1 (the cycle) | DERIVABLE, or OBSERVATION decides | Granularity |
| Each row its own amplitude | JUST IS candidate (ledger G37) | Granularity (anchors) |
| The relation families; groupings | IMPORT (EXPLANATION) | none needed |
| DEF I-1 | DEFINITION | — |
| The author's words | HINT | — |

Unreviewed laws and imports the results rest on: I-store (C2, C3's alarm branch, c2); IP1, IP2, IP4 (C2, C9); PDG-reduction (every reading); the CPT pairing and the shared nodes (C3's 725 attributions); A3-M under SA-5 (C5 (iv)'s reading); IP3's coupling (C11's reading).

## The page's own Lean, audited by reading (BUILD_COMMON_v2 addition 1)

| Lean (held here by the SPEC's routing) | Verdict |
|---|---|
| `inertia_image`, `energy_band`, `energy_limit`, `energyUpper_admitted` (C2); `CensusRow.inertiaReadings` (C1); `Candidate` (C9); `allocation_freedom`, `redistributions_rank`, `ownership_data_fixes`, `ownership_map` (C5); `inertia_difference_freedom` (C8); `impulse_residual` (C11); the 1,196 certificates per edition (C3, as one group of instances) | ON CHAIN (12 declarations and 1 group) |
| `two_store_redistribution` (inside `allocation_freedom`); `two_smul_one_isUnit` (inside the rank statements) | STEP (2) |
| `allocation_freedom` | DUPLICATE at the merge: an instance of `sum_fixes_no_part`, centre clause included (CHECK-DRAFT-GENERAL-BATCH-1 K6b, D11); ON CHAIN until then |
| `nuisance_amplitude_rank`, `nuisance_marginal_rank` (four columns → c3); `nuisance_marginal_rank_39` (m = 39 → `nuisance_amplitude_rank`); `mixed_response`, `mixed_response_separates` (two stores → `pair_iff`, C3-T); `indicator_freedom` (two stores → `sum_fixes_no_part`); `inertia_two_carriage_value` (3, 2, 0.9C → `pair_iff`); `inertia_cycles_differ` (s = 1, two modes → c1 (iii), `space-inertia`); read-backs `energy_kinds`, `point_counts`, `central_matches`, `central_consistent`, `Pilot.Closed.row_join_goal_closed`, `Pilot.Closed.V_I_sign` (observations on the frozen 110 and wider 1,170 → superseded by the census certificates); arithmetic `lepton_ratio`, `held_out_values`, `sigma_spacing`, `octet_centroid`, `pion_reconstruction`, `higgs_coefficient` (rounded input, R4), `sigma_c_spacing_goal_closed`, `coleman_glashow_goal_closed`, `I_TEST_heldout_roots` (checks of observations; IMPORT relations) | SPECIFIC (23 declarations; general form named for each) |
| `held_out_roots` (cited as explanation only; no claim needs it); `Algebra.inertia_two_cycle_actions` (MISMATCH, retired) | UNUSED (2) |

Numbers: ON CHAIN 12 + the certificates' group, STEP 2, DUPLICATE 1 (at the merge, counted also ON CHAIN), SPECIFIC 23, UNUSED 2. Minimum-chain note on c3: the page's claim for the three constants under AN-2 is already carried by the four-column statement with a zero column added (a substitution); c3 is WRITE only because the four-column statement is SPECIFIC and the proof gate's point 9 replaces it by its general form. No Lean edited.

## Candidate insights (BUILD_COMMON_v2 addition 2)

1. **I-store, the ownership map and the allocation of a whole's rest energy are one missing step in at least four places** (this page's alarm branch; `attr-amount-of-energy` 3.2 and `particle-standing-waves`' OWNERSHIP, R442; `pattern-spin` n4; ledger C30, QMC-1 F4). With per-store data the census could test D against e + B and c2 would not need I-store. Status: candidate (the Collapse's allocation; the author, 30 November 2026: "collapse operates on every dimension, not just m3,1"). Rows: 13, and c2's row 1.
2. **c2 should name the clock on which ν_I is read.** On a clock of rate f every energy reads fE and every action is unchanged (`modal_totals_kept` (ii), central insight 11), so the floor ħν_I and each listed energy scale together: c2's 𝒩 is a statement about ν_I read on the same clock as the laboratory's energies, and the same for every observer only as an action threshold. This is `unify-gravity`'s candidate 2 ("any threshold in units of action is a merge") at K_I. Status: the clock part DERIVED (`modal_totals_kept`, scratch, checked); its use in c2 a candidate. Row: 1.
3. **c2 is the K_I instance of one statement over every space with a floor.** Where the admitted image is {0} ∪ [s·ω_min, ∞) (central insight 12, the floor), the set of frequency scales at which every listed reading meets the image is one finite intersection; one general card would serve c2 and any like card of the other pattern documents. Status: candidate. Row: 1.
4. **IP3's clock has two holders in three documents** (SA-5 FOLLOWS against DEF I-1 and the census's `laws.json`, IMPORT): `space-inertia`, `attr-amount-of-energy` and this page each cite both. One library change (DEF I-1 and `laws.json` citing SA-5 with A3-M named) settles all three. Status: DERIVED by reading (the SPEC's R2). Row: 19 (A3-M).
5. **PDG-reduction is the forward map central insight 13 lists as missing**, from an instrument's registration to a rest energy; on K_I it is imported on every one of the 1,034 cells. Status: candidate. Rows: 25 (a4), and the IMPORT on every census cell.

## Object properties (BUILD_COMMON_v2 addition 3)

`OBJECT_PROPERTIES.json`: 20 rows (Collapse 6, Granularity 7, Geometry 7), each with its ledger row. The Collapse's: keeps every conserved total (DERIVED, C02); the listed values are outcomes read from collapses (JUST IS, registry 2.1, reductions IMPORT); the allocation of a whole's rest energy (NOT YET UNDERSTOOD, C30, n3); the clock a store keeps after a collapse (NOT YET UNDERSTOOD, part (γ), C31; the motion's part DERIVED by `pair_iff`); A3-M (NOT YET UNDERSTOOD, C17); whether it acts on each internal space separately (JUST IS candidate, R054). None of the Collapse's workings is derived here.

## Rebuilds (BUILD_COMMON_v2 addition 4): the earlier page against today's carriers

The published page (III-pat-in, v2.14.0) is carried word for word where the SPEC's PORT says so (its opening paragraph, its table "The pattern of this space", its three summaries, P's ordering paragraphs and two tables, the placement equation (4), A's three close cases, the 24 differences, the neutrino bounds, §1's obligations, §2, §6, §7), with twelve marks L1 to L12 and two set-aside boxes. It says **less** than today's carriers on the clock (L2, L6: FOLLOWS), the unit (L3: ħ), C (L1: an anchor; three constants, not four) and admission (two named readings of one axiom). It says **more** on the Higgs preparation combination (an untraced branch; `particle-higgs`) and the photon's empty circle (a nonnegative-store premise; `particle-photon`). It **differs** on the population (L12: 110 and 1,170 rows against 1,196), on rounded displays (R4: the Higgs boson's 125.13(11) GeV against the census node's 125.1309438281615 ± 0.111721447765488 GeV; the top's 172.60 ± 0.27 GeV against 172.6035595874743 (+0.2713750020275726, −0.273047806741856) GeV), on the twelve quark rows (R3) and in its approximation words (L7). Nothing published changes here. Nothing found rests on the first paper.

## Checks

- `tools\check.py`: **PROBLEMS 0** (108 public Lean links to 17 declarations checked against the public clone; 19 working-copy links to 10 files, anchors checked; 155 ids unique, every in-page and local link resolves, all required ids present; E1 to E5 with their five parts; a hypotheses table in each of 3.1 to 3.12; no message number). Reported only: three "may" (the drafting sentences) and three "agree/match" (a Lean `match`, "checked AGREE", "where clocks agree"). `reviews\CHECKS_check.txt`.
- `tools\check_quotes.py`: **NOT FOUND 0**. 10 quotations of the author found in his archives; 281 approved quotations and the "aq" cells of 7.8 found in the published Markdown, with formulas masked to one mark on both sides (the formulas were converted from TeX by hand and compared by eye, not by the program; tested: a changed number fails the match); the Granularity file's K-I.1 sentence and the published "It does not identify that allocation in the particle" found; the L list's published words found. `reviews\CHECKS_quotes.txt`.
- `check_words.py`: 9 hits, each read: all are the published page's own words, carried word for word in approved paragraphs whose "The author (approved prose …)" lead is on another line (the summary "For a theoretical physicist": "Single-count"; 3.7's after-table paragraph: "single-count"; 7.8's "Obligations" paragraph: "count" twice, "rule") or quoted in the L list (L5 "count", L8 "Horizons", "horizon", L10 "counts"). None in our own sentences. `reviews\CHECKS_words.txt`.
- `check_numbers.py`: APPROX 2, both negated ("No approximation"); CHOICE 23, each read: "one prepared particle"/"one particle" (the observation n5 asks for, a measurement on a single tagged store, not a chosen case of a statement), "one place", "one proper clock", "one clock", "one scalar value", "one value" (premises of established physics as it holds them, in E1, E2, E4), "seven point residuals", "three close cases", "one per point" (numbers of observations and of picture rows); VALUE 24: the census's digits (observations at full precision), the published comparisons' printed values (picture 3), picture-axis labels, "ANCHORS v0.2", the Lean appendix (`r = 1 + t` inside `Reading.Admitted`), the card c3's test case "k = 4", "k = 3" (the statement on file and the register). None load bearing. `reviews\CHECKS_numbers.txt`.
- `check_local_links.py`: 92 local links, 113 web links, 0 problems. `reviews\CHECKS_links.txt`.
- `check_L.py`: 1 mention of L as a region, beside "there is no difference between inside and outside L"; 9 others are the listing's "L" (a limit), the published page's section "L" and Lean's →L. `reviews\CHECKS_L.md`.
- Render: 12 blocks in light and 12 in dark with headless Edge (`renders\`). Looked at: the top (light), Section 5 (dark), picture 1 in both themes, picture 2 (light), picture 3 (dark). Picture 1's caption was corrected after the look (it called 1,032 dots "passing cells"; now "1,032 of the 1,034 passing cells as dots, the other 2, upper limits, at the foot"). The page has no script: nothing in a census moves.
- Every statement against its carrier: C1 to C11 read against the Lean statements printed in Appendix C, the census report's counts (the build stops if they differ from the printed numbers), FROZEN row 41 and the register rows named; the differences are listed above.

## For Codex (THEORY_COMMON 8; not done here)

- c3 `nuisance_rank_any` (pure mathematics; frozen now by the SPEC; card in Appendix D).
- c2 after c1 and its T1 (on the theory's own axiom; not general relativity), with STOP lines.
- a1 (the certificates' docstrings, by the generator) and a5 (the published arithmetic at the database's digits, both carried).
- A Mathlib search, then if needed one statement, for σ ≤ Σ|g_j|σ_j.

## For the author

The inertia pattern page is up as a first pass. It says what the files carry today: on the circle's selected Form, every rest energy the 2026 database lists, read as one store, has a standing wave of that energy at every degree, and in every census edition 1,034 cells pass, none fails and 162 are blank; only 297 of the passing cells rest on an observation on the row's own value, the rest being copied from another row or assigned. It also says plainly what a passing cell is not: a whole's rest energy fixes one total, never how it is shared among its stores, and with a binding of either sign no listed value could fail. Your published prose is carried word for word, with twelve places marked where today's files say more or less (mainly: C is now your anchor, so three constants stay unfixed, and the clock now follows from A3) and two worked numbers set aside. What stays open is named: which cycle a complete wave closes, how a whole shares its rest energy, and the constants' values. No new question.

## Tokens

About 340 000 tokens in all, as best I can tell (most of it reading: the brief and its additions, the SPEC, the published page in parts, the model build and its tools, the census report and Lean heads, the register, insights and ledgers, and the renders).
