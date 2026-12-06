# BUILD-pattern-gravitational-coupling · hand-back

**State:** DONE (first pass), Sunday 6 December 2026, started 13:27 PST, written 14:02 PST (by `date`; the 2026 Laptop). GR_PROMPT.md read; THEORY_COMMON read; T7 and the standing additions read; BUILD_WAVE_1_MESSAGE.md whole with BUILD_COMMON_v2.md; PROOF_GATE's tests read by heading. The page `docs\pattern-gravitational-coupling\pattern-gravitational-coupling.html` is built from `parts\` by `tools\build.py`, in the article template's order (claim box C1 to C8; header; the block on established physics, E1 to E4 and "not touched"; Sections 1 to 7; Appendices A, B, C, E). It derives nothing new and proves nothing new; every result is cited from its carrier at the carrier's strength. `OPEN_PROOFS.json` (15 rows) and `OBJECT_PROPERTIES.json` (17 rows) written. All of the page's own checks clean; the project checks read hit by hit; rendered in light and dark and looked at. No sub-agents. NEXT: the independent review (T8); then a1 to a6, after the minimum-chain audit.

Paths are under `TR\docs\pattern-gravitational-coupling\` unless they start with a drive letter.

## The title, and why it is that strong

- H1: the index's entry, **The Pattern in the Gravitational-Coupling Space (K_G)**.
- Working title: *By the Conservation Laws, Every Carrier of Energy Whose Rest Amount Is the Same Along Its Path, Let Go at Rest on a Platform, Falls at −C²∇ln f Whatever Its Amount of Energy, in Every Arrangement That Does Not Change in Time; Of the 34 Distinct Quoted Fall Comparisons, 33 Lie Within Two Widths, and the One Beyond Is a Reduced Number Whose Publication States a Systematic Shift; No Observation on File Reads a Receiver's Tidal Response, and None of K_G's Four Constants Is Fixed.* Why: the fall is Document 6, 3.5 (ii) and (iv) (`force_on_every_carrier` (iii), REV-13; "A probe in free motion at rest relative to the platform has the acceleration −a there with no R."), whose carrier is a probe of a fixed rest amount μ or light; "whatever its amount of energy" is H cancelling; "whatever it is made of" (in the claim) rests on A3.2's one factor; "33 within two" is `fall_width_counts` on the Lean list of 34; "the one beyond" is `width_one_discrepancy` with its publication's sentence; "no observation" is P_tid = ∅ (the blocks read); "none fixed" is `Pilot.Unfixed.Constants.*`.

## Each claim with its carriers

| Claim | Statement (short) | Carriers, with status |
|---|---|---|
| C1 | every K_G census cell NO-READING, none an alarm; (0, 0, 1196) per Lean edition | `CensusRow.readings`, `Certifies`, `Alarm` (defs), `alarm_iff`, `counts_gravity` (PROVED, NOT PUBLIC: patterns root); over every row at once `unrouted_no_reading` (`pattern-colour` C1, TO COME) |
| C2 | k < \|x − r\|/s ⟺ k²s² < (x − r)²; exclusion only where a publication excludes or states a difference | `Gravity.outside_iff` (PROVED, review pending, public v1.2.0); coverage OBSERVED; normal convention IMPORT |
| C3 | the fall −a at rest for every carrier of the class; clock step | `force_on_every_carrier` (REV-13), `free_path`, `light_path`, `clockStep_from_conservation` (REV-10), `balanceOn_iff_clockStepOn` (REV-12), `free_amount_constant_from_conservation` (review pending); census image `release_balance` (NOT PUBLIC) |
| C4 | 34 comparisons: 5, 1, 1; 29, 33; 2.10 at 71/18; N·erfc(k/√2) | `distinct_count`, `fall_width_counts`, `width_one_discrepancy`, `ramsey_residual`, `labelled_ratios`, `block_count`, `blocks_classified` (read-backs, review pending); `gaussian_expectations_goal` with its pilot closure (brackets only; a3) |
| C5 | measured kinds = 3.3 for the whole; awaiting rows; photon, gluon, neutrinos on their own lines | 3.3 by substitution; `Census.row_counts`, `Census.frozen_join`; `counts_inertia` (NOT PUBLIC; a6) |
| C6 | P_tid = ∅; the image unread | the blocks read (non-formal); `tidal_image`, `unit_tidal_ratio_iff` (NOT PUBLIC) |
| C7 | no constant fixed; rank 0; zero derivative; G as CODATA 2022 | `Pilot.Unfixed.Constants.{aG, vG, κG, lamG}`, `lamG_by_candidates`, `cG_tide` (the space document's), `Pilot.P.Constants.nonempty`, `Ranks.rank_no_rows` (`lib-anchors`'), `Ranks.g_eligible_ranks` |
| C8 | the forward equations of λ_G; the searches | the space document's (cited); `gc_orientation_ratios`, `carried_residual` (algebra only); `Receivers.empty_signal` |

## Where the page differs from the SPEC, or says less than a carrier (rule 9, in so many words)

Nothing is said weaker than its carrier. The differences from the SPEC:
1. **The fall's class.** The SPEC's working title and its 3.3 say "every carrier of energy (H ≠ 0)". The carrier, Document 6, 3.5 (ii), is a body of rest amount μ (a probe whose rest amount is the same along its path, 3.3 (iv)) or light; the space document's page (C7, wave 3) and the SPEC's own 3.9 (a release difference where λ_G ≠ 0) put a whole carrying a receiver with λ_G D ≠ 0 in a tide that changes along its path outside that class. The page says the class in the title, C3 and 3.3, and names what lies outside it (card c4, R519). This is the carrier's strength, not a narrowing of it; the SPEC's title was wider than its own 3.9.
2. **"Every quoted fall comparison but one."** The SPEC's title phrase would cover the 40 values (with the six further ones) on the published page's word only; no Lean statement holds the 40. The title says "of the 34 distinct quoted fall comparisons, 33 lie within two widths" (`fall_width_counts`); the 40 and their 5, 1, 1 are stated in 2.4 and 3.4 as the published page's statement, with no Lean yet (a2).
3. **`free_amount_constant_from_conservation`'s status.** The space document's page marks it PROVED; central insights v0.3 (insight 1) says "review pending". This page uses "PROVED, REVIEW PENDING". For the project manager.
4. **Figures B and D** of the SPEC are drawn as one figure (Figure B, two bars). Figure A is drawn from the Lean list itself, not left for a figure pass.

## The owed items, each with its holder (`OPEN_PROOFS.json`, 15 rows)

PGC01 C1 `unrouted_no_reading` (`pattern-colour`); PGC02 a2 the list's distinctness criterion and the six further values (this page); PGC03 a3 certified enclosures of N·erfc(k/√2) (this page); PGC04 a4 the arithmetic of P (this page); PGC05 a5 the fall relabelled where it is still cited on G1 and G2 (R430, ALREADY; a library edit); PGC06 a6 1,032 against 1,034 (with `pattern-inertia`); PGC07 c4 RELEASE-STORE (R519, `space-gravitational-coupling`); PGC08 MICROSCOPE's bound on λ_G (R520); PGC09 the four constants' values (R443; observations); PGC10 the admission on K_G (R045, `object-granularity`); PGC11 2.10 at the detector (sources); PGC12 the route of the difference without −∇U_G (R519, with `force-gravity-overlap`); PGC13 a direct test of A3.2's one factor (R664 its neighbour; observation); PGC14 G and the overlaps (`force-gravity-overlap`); PGC15 the review of the patterns Lean this page holds, and the census Lean is local only.

## Every premise the page uses (the author's question of 6 December: can Granularity or the Collapse carry it?)

| Premise | Label | Kind | Granularity or the Collapse? |
|---|---|---|---|
| A3.1 | AXIOM | JUST IS candidate | the Collapse obeys it (registry 2.1); neither carries it on file |
| A3.2, one factor f for every energy at a place | AXIOM | JUST IS candidate (defines a reading) | Granularity a candidate: whole units E = n s*ω would give one factor on ω (ledger G24, NOT YET UNDERSTOOD); n5 tests it |
| A3.4 | AXIOM | DERIVABLE | yes: momentum from the Collapse and Granularity; at once from energy (Document 5) |
| "At the moment" | Document 5 | DERIVABLE (DERIVED on H1) | the Collapse's at-once (ledger C06) |
| Special relativity at a place | IMPORT, reduced | DERIVABLE candidate (SR-1) | no route on file |
| L10, the force the same whatever else acts | UNTRACED | DERIVABLE candidate | no route on file |
| R, reversal of a free path | HINT | JUST IS candidate ("They just are. Time symmetry I suppose.") | no; not used at rest |
| probe, rigid box; the class of a fixed rest amount | DEFINITION | — | outside the class: the Collapse a candidate carrier of a receiver's energy with its whole (registry 2.3) |
| census routing, the gravity readings | DEFINITION on OBSERVED inventory | — | no |
| census as constraints | HINT | — | no |
| instrument channels; coverage as printed | OBSERVED | OBSERVATION | — |
| publications' reductions; atom contents | IMPORT | IMPORT | — |
| normal convention for a 1σ width | IMPORT | IMPORT (expected numbers only) | — |
| the list of 34 | UNTRACED as a list | DERIVABLE from the evidence (a2) | — |
| a part through its whole | HINT (16 November) | candidate (central insight 10) | the Collapse a candidate (one whole per preparation) |
| NONNEG-BIND; MX-P05, MX-P06 | UNTRACED; IMPORT reduced, UNTRACED | DERIVABLE candidates | no route on file |
| GP2 to GP4, the Forms as forward equations | UNTRACED | DERIVABLE (selector) or OBSERVATION | Granularity could carry the admission (R045) |
| external-moment subtraction; carriage | UNTRACED | DERIVABLE candidates (c4) | the Collapse for the carriage (registry 2.3) |
| force as −∇U_G | IMPORT | IMPORT; cited only | the Collapse's offset is the route that would replace it (insight 4) |
| each search's premises | IMPORT | IMPORT | — |
| G, CODATA 2022 | OBSERVED | OBSERVATION | — |

Unreviewed laws and imports the page rests on: special relativity at a place (IMPORT, reduced), L10 (UNTRACED), R (HINT, nonzero velocity only), the publications' reductions (IMPORT), the normal convention (IMPORT, expected numbers only).

## Audit of the page's own Lean (BUILD_COMMON_v2, addition 1; by reading, at particle-reconstruction-lean-proofs v1.2.0 and the patterns root)

| Lean held by this document | Verdict |
|---|---|
| `Gravity.outside` (def), `Gravity.outside_iff` | ON CHAIN (C2) |
| `fall_width_counts` | ON CHAIN (C4), a read-back of listed data |
| `width_one_discrepancy` | ON CHAIN (C4: which one is beyond two); its third conjunct DUPLICATE of `fall_width_counts` |
| `ramsey_residual` | DUPLICATE: the element named by `width_one_discrepancy` gives 71/18 exactly by arithmetic; the bracket of the printed 3.944 adds only the rounding (a3) |
| `labelled_ratios` | SPECIFIC (brackets of printed rounded ratios); no claim uses the rounded values once the exact ones stand (7.2) |
| `gaussian_expectations_goal` and `Pilot.Closed.gaussian_expectations_goal_closed` | SPECIFIC (brackets of 10.8, 1.5, 0.09); the full-precision enclosure is owed (a3) |
| `block_count`, `blocks_classified`, `distinct_count`, `Census.row_counts`, `Census.frozen_join`, `Ranks.g_eligible_ranks` | SPECIFIC by the number test (read-backs of observations), on chain as data for C4, C5, C7 |
| `Reading`, `Reading.Admitted`, `CensusRow.readings` (defs), `counts_gravity` | ON CHAIN (C1); `counts_gravity` an instance of C1's card once it stands |
| the 1,196 per-edition K_G row certificates | SPECIFIC: instances of `unrouted_no_reading` (a1) |
| `unit_tidal_ratio_iff` | ON CHAIN (C6; E2's bridge) |
| `tidal_image` | SPECIFIC (one-axis tide, through `gc_orientation_ratios`); its general form is the space document's card c1 |
| `release_balance` | DUPLICATE: `force_on_every_carrier` (iii) carries the cancellation at greater strength (every direction, light included); the census image is a consequence of the reading's definition |
| `Receivers.empty_signal` | ON CHAIN (C8), shared with `pattern-charge` 3.8 |
| `Receivers.monopole_release`, `centre_momentum_force`, `proper_time_derivative`, `Pilot.Closed.G_CENTRE_proper` and the `G_CENTRE_vector` pair (`Pilot/R/Centre.lean`) | SPECIFIC (one ruler line, on spin G1 and G2); the general statement is Document 6, 3.5 (`force_on_every_carrier`): they leave (a5) |

Numbers: ON CHAIN 9 declarations (outside, outside_iff, fall_width_counts, width_one_discrepancy, Reading, Reading.Admitted, CensusRow.readings, counts_gravity, unit_tidal_ratio_iff) plus `empty_signal` shared (10); STEP 0; DUPLICATE 2 (`ramsey_residual`, `release_balance`) and one conjunct; SPECIFIC 16 declarations (6 read-backs, `labelled_ratios`, the goal and its closure, `tidal_image`, the 5 G1/G2 statements, and the certificate family counted once); UNUSED 0.

## Candidate insights (BUILD_COMMON_v2, addition 2)

1. **Granularity could carry A3.2's one factor, and with it equal fall's "whatever it is made of".** Ledger G24 (whole units E = n s*ω, one factor on ω converts every energy) is the same statement that makes the fall independent of composition in 3.3, and the same one GR3 assumes for clocks. Status: candidate (G24 NOT YET UNDERSTOOD). Would settle: PGC13 in part (what the test of clocks of different makes would test); bears on R096, R664.
2. **The fall's class boundary is the step already on central insights v0.3, insight 1 ("one energy law for a carrier whose own amount changes in time").** It appears here a third time: the title's class, MICROSCOPE's bound (R520) and the route of the difference (n4). Status: candidate, already listed (cited, not new); this page adds two rows that wait on it. Would settle: PGC07, PGC08, PGC12.
3. **Brackets of rounded printed numbers are not needed in any pattern document's Lean once the exact rationals are read from the Lean lists.** `ramsey_residual`, `labelled_ratios` and the Gaussian goal bracket the published page's rounded displays; the exact z of every comparison follows from `distinct` by arithmetic (7.2). Candidate for the series' a3 items (the same in `pattern-charge`, `pattern-spin`). Would settle: PGC03, PGC04 in part.
4. **A second route to equal fall through the Collapse.** `force-gravity-overlap` 3.4's limit gives the offset route's own equal fall, open at a finite spread (its a5). If it closes, the fall is carried twice: by A3.2's one factor (3.3) and by the Collapse's offset (central insight 4). Candidate. Would bear on: E1's deciding observations; PGC12.

## Object properties (`OBJECT_PROPERTIES.json`, 17 rows)

Collapse 7 (keeps every total: DERIVED; at once: DERIVED on H1; momentum: DERIVED where it stands; carries a whole's waves: JUST IS candidate; the offset: DERIVED, its motion not understood; which K_G reading it keeps: NOT YET UNDERSTOOD; events on K_G: set aside). Granularity 4 (s = ħ: JUST IS; the admission: NOT YET UNDERSTOOD; no least action: DERIVED; one factor from whole units: candidate). Geometry 6 (the fall: DERIVED; the clock step: DERIVED; the selected Form: NOT YET UNDERSTOOD; the four constants: DERIVED not fixed; the receiver's clock: NOT YET UNDERSTOOD; the tide as each observer's reading: NOT YET UNDERSTOOD).

## Rebuilds (BUILD_COMMON_v2, addition 4)

In 7.6 of the page. The published page (III-pat-gc, 29 November 2026) said more than today's carriers on G (Cavendish "fixed"; today CODATA 2022), on its printed numbers (10.8, 1.5, 0.09, 3.944; today exact), and it held the rank-two design and the photon's store (today the space document's and `particle-photon`'s). It said less on the fall ("conditional on spin G1 and G2", "at monopole order", one ruler line; today from A3, every direction, light included), on the unit ("No GC elementary action constant"; today s = ħ) and on the closed totals ("IMPORT in unrestricted scope"; today AXIOM). Carried word for word, flagged L1 to L14 and left as they are: the abstract's first two and last two sentences, rows 1, 2, 4, 6 of its pattern table, its three summaries, "Which rows a composite measurement bounds", M's placement paragraph, "Rows awaiting a fall observation" with the neutrino-gluon and quark distinctions, P's premises, predicate, table and further predicates, M's outcome table, N4 to N6, L's table (columns 1 and 3), the search paragraphs, gc-O1, gc-O4, the obligations not required, §2, §7's tests, and the whole of V (Appendix E). Read: the published page whole except its Perl program (only its output and list read) and N1 to N3 (moving out).

## The checks (outputs in `reviews\`)

- `tools\check.py`: PROBLEMS 0 (`CHECKS_check.txt`): 163 public Lean links to 35 declarations, each at a release tag and opening a line that declares its name; 19 index-repository links; 0 placeholders; 148 ids, unique, every required id present; E1 to E4 with five parts, part 1 IMPORT, part 3 linked; a hypotheses table in each of 3.1 to 3.10; 0 message numbers; "orthogonal" 0; the brief's words 0 in our own sentences; 12 carried blocks, 918 stretches each found in the published page word for word.
- `tools\check_quotes.py`: PROBLEMS 0: 6 quotations of the author found in his archives; 11 quotations of files found.
- `project\tools\check_words.py`: 34 hits, every one read: 31 in the carried approved prose ("count", "counts", "counted", "Counting": counts of instrument readings, of wholes, of comparisons), 3 in the list of 7.5, which names the published words ("horizon" twice, L5; "count", L8). None in our own sentences.
- `project\tools\check_numbers.py`: APPROX 0; CHOICE 28, each read: descriptions of observations or of the premise of general relativity ("one relation of two bodies", "one metric", "clocks of different makes compared at one place", "six further quoted values"), the earlier SPECIFIC statements ("one ruler line"), quantifiers ("every two points"), and one in carried prose ("single value"); none picks a case inside a general statement of ours. VALUE 192: observed values and their full-precision displays, the exact 71/18, the definition "r = 1 + t"; none is a chosen case.
- `project\tools\check_local_links.py`: 122 local links, 174 web links, 0 problems. `check_L.py`: 0 mentions of L as a region; the matches are `→L[ℝ]` and `L₀` in Lean, "L, BEST LIMIT" in a carried search entry, the published section letter L, and L=−E₀q in a carried summary (`CHECKS_L.md`).
- Rendered in light and dark with headless Edge (34 screenshots in `renders\`; `CHECKS_render.txt` says which were looked at and what was fixed after looking).

**Slips to report.** Twice I changed parts with a program instead of the file-writing tools: once a Python heredoc that retitled the head and added style rules (no backslash in the text; checked), once a scratch program (`curlify.py` in the session scratchpad) that turned straight quotation marks in the parts' text into curly ones (every file even; checked by the quotation check). The brief says the file-writing tools; nothing was mangled.

## For the author

This page asks what the particles on file show of the gravitational-coupling space, and the answer is that the fall of things is not this space's reading at all: your conservation laws, through Document 6, give every carrier of energy whose rest amount stays the same the same fall, whatever it is made of, so every particle never dropped is a prediction waiting for its observation. The 34 fall measurements on file sit where honest error bars should put them; the one far out is the neutron Ramsey number whose own authors report a systematic shift. Nothing on file has ever turned a receiver in a tide, so this space's own four numbers are all still free. The one open edge: a body whose internal energy changes with the tide is outside the class the derivation covers, and what it does is still to be worked out.

## For Codex (the division of `CODEX_CLAUDE_DIVISION.md`)

- a2: a generator of the comparison list from `gravity_tests.md` with a stated distinctness criterion; the six further quoted values brought in or their omission stated; `fall_width_counts` regenerated (sources: `gravity_tests.md`, `Patterns\Finite\Gravity.lean`).
- a3: certified enclosures of N·erfc(k/√2), k = 1, 2, 3, N = 34 and 40 (pure mathematics); the seven printed ratios as exact statements (7.2 gives them).
- a4: the arithmetic of P as checks of observations.
- a1 (after `pattern-colour`'s C1 is written): the K_G certificates' docstrings as "Instance of `unrouted_no_reading` (σ = gravity)".
- Not Codex: a5 and every sentence on equal fall (general relativity's premise is touched).

## Tokens

Roughly 320 000 tokens of context by the end (the briefs and rules, the SPEC, GR_PROMPT, the published page whole but its program, Document 6's 3.5, the cited Lean at their tags, the space document's hand-back and parts, the register, ledgers and insights by search) and about 80 000 tokens written (twelve parts, two figures, four programs, the two JSON files, this hand-back). No sub-agents.
