# BUILD-gr-compared-our-definition · hand-back (build wave 8, Part I)

**State:** DONE (first pass), Sunday 6 December 2026, started 14:45 PST, written 15:19 PST (by `date`). THEORY_COMMON read; PROOF_GATE read; GR_PROMPT.md read (the definition used everywhere: A3.1 to A3.4; Einstein's: his test, which passes for every metric, and his one number, which is every observer's amount exactly where the integral of f · dr between them is zero); PHYSICS_FRAMING.md read (bridge, then extension). BUILD_WAVE_1_MESSAGE and BUILD_COMMON_v2 read whole. The page `docs\gr-compared-our-definition\gr-compared-our-definition.html` is built from `parts\` by `tools\build.py`, in the article template's order: kicker, title, working title, state box, claim box C1 to C7 (words, then mathematics), header (requires · already proved · proves here · exports), the block on established physics (the bridge, the extension, "where no reduction exists", then E1 to E5, E3 marked as the part in focus), Sections 1 to 7, Appendices A to C; three pictures, copied from Documents 7 and 8 (the SPEC: "the pages'; none new"). It derives nothing new and proves nothing new; every result is cited from its published carrier at that carrier's strength. No proof of any kind was written (the author's hold, msg_1449). `OPEN_PROOFS.json` (15 rows, 4 with a register id) and `OBJECT_PROPERTIES.json` (17 rows) written by `tools\make_json.py`. Every check run and every hit read; rendered in light and dark with headless Edge (24 shots) and looked at. No sub-agent; no file outside `docs\gr-compared-our-definition\` changed (SPEC untouched); no `lake`, no push. NEXT: the wave pass (merge of the two JSON files; the candidate insights below); the independent review (T8).

Paths are under `TR\docs\gr-compared-our-definition\` unless they start with a drive letter.

## The title, and why it is that strong

- H1: **Einstein's field equations beside ours, with the conservation laws' definition of conservation on both sides** (the SPEC's working title, bold part).
- Working title, the SPEC's F.2 word for word: *in every still arrangement his time–time equation with the complete amount of energy as its source is ours and his time–place equations agree with ours; outside the content of a round body every part of which is still, none of Schwarzschild's equations changes and his solution is ours; his six space–space equations come from neither definition.* Each clause has its carrier: `conserved_iff_ricci_totals` with `ricci_00` (every still arrangement, the class its own hypothesis); `still_metric_curvature` with `einstein_still_components`; Document 8's D1 (round, still, outside the content: the only class in which his solution is printed); `still_source_fails_only_space_space`, `printed_source_fails_only_space_space` with Document 6's F6.12.
- Against the index's title: narrower than its two class-free readings ("his time–time equation … is ours", "Schwarzschild's solution is ours"), each the reading its carrier holds; adds the time–place agreement and the space–space difference, each with its carrier. The index's "and its test" names A3.3 region by region (a condition a metric meets or not); the page states it in 3.1. No result is weaker. Nothing stronger is carried.

## Each claim with its carriers (all Lean public in `lean-proofs` at gr-site-v2.26.0, statement compared with the gemini build root: no drift)

| Claim | Statement (short) | Carriers, with status |
|---|---|---|
| C1 | A3.3 on every region ⟺ (1/4πG)∫_V (R₀₀/f) dV_h = 𝓜_inside(V); his printed source is that term exactly when (λ_E/C²)∫_V f(ε + tr_h S) dV_h = 𝓜_inside(V) on every region (not stated by him; not computed); the split in entries | `conserved_iff_ricci_totals` (REV-12), `conserved_iff_clock_curvature_totals` (REV-10), `ricci_00`, `clock_curv_sum` (REV-9), `complete_amount`; Document 7, 3.3 (i) to (iv) (identity and split DERIVED, checked, no Lean of their own) |
| C2 | his (2a) is Ric = κ(T − ½gT); every component in the still class; time–place the same in the class; no comparison beyond it yet | `einstein_convention_minus_ricci`, `einstein_still_components` (REV-14), `still_metric_curvature` (REV-9); Document 7, 3.2 (i) to (v) |
| C3 | the six from neither definition (both forms of his ten); along every own direction Ĝ(u,u) = C_a + C_b − K(a,b); round: κr²T^r_r, his test keeps p | `every_divergence_free_source` (REV-12), `conservation_and_bianchi_do_not_give_einstein` (REV-8), `gr_test_passes_every_metric` (REV-7), `still_source_fails_only_space_space` (REV-14), `printed_source_fails_only_space_space`, `c_source_in_printed_form` (REV-15), `einstein_along_direction` (REV-14); Document 7, 3.4 (round statements flagged, instances of F7.2) |
| C4 | every still solution of his equation for empty space, read with its own clock, gives each observer 𝓜/f around the whole source | Document 3, 3.5 (iv) (DERIVED, checked, every closed surface); `still_solution_amount_over_clock`, `readings_same_around_source` (REV-13; boxes, (N) a hypothesis); `conservedOn_iff_law_holds_amountRead` (REV-7) |
| C5 | Schwarzschild's equations unchanged with A3.3; c) is R₀₀ = 0; c″) is law (T) with α = 2G𝓜/C², g·R² = G𝓜/f(R) on the sphere's clocks; a), b) give Y = f | Document 8, D1 (worked example, instances in `Instances/Schwarzschild.lean`, REV-15: `schwarzschild_exterior_empty`, `_totals_converge`, `_amount_over_clock`, `round_variable_conserved`; Document 7's `round_variable_empty`); general: `ricci_00`, `law_from_point_amount`, `joined_rods_from_bridge`, `laplacian_divergence_form` |
| C6 | what α says: 𝓜/f(R), α/f(R), the bridge's factor, own surface R = α/f(R_P); in general one own surface exactly when the integral of f · dr is zero | Document 8, D2; `length_between_observers`, `bridge_between_two_places`, `own_length_surface_of_every_observer`, `merge_of_own_surfaces`, `own_surfaces_one_iff_fdr_zero` (REV-14), `same_clock_iff_fdr_integral_zero`; Document 10, 3.2 |
| C7 | the author's hypothesis carried in this direction for time–time, time–place and the round exterior; not for the six, nor inside round content with his fluid; one number is every observer's amount exactly where ∫f·dr between every two is zero | `fixed_amount_conserved_iff_fdr_zero` (REV-11B), `conservedOn_fixed_iff` (REV-8); Documents 7 (3.6 (iii)) and 8 (3.8) |
| E1 to E5 | the source placed; a tensor of the geometry set equal to the source; one boundary for every observer (in focus); one description beyond the zero of his clock rate; one constant as every observer's amount | Document 7, E2, E3; Document 8, E1 to E3; Document 10, 3.2; Document 6, E4, NU-8; Document 12, claim (iii) (named, a worked example) |

## Where the page says less than a carrier, or differs from the SPEC (rule 9, in so many words)

No place where the page writes a result weaker than its carrier. Differences, each at the carrier's present strength:

1. **Lean status is stronger than the published pages.** Documents 7 and 8 (v2.24.0) say "Lean proof built, not yet public" for `FieldEquationsCompared.lean`, `StillSolutions.lean` and both instance files; Document 3, 3.5 (iv) says StillSolutions "is public with the next release"; Document 10 says its merge statements are "not yet public". All four files and their physics proofs are public at gr-site-v2.24.0 and v2.26.0 (read with `git cat-file` at each tag). The page links them at v2.26.0 as PROVED, PUBLIC and names the stale words for the next version (held by `gr-compared-einsteins-definition` a1).
2. **E2, part 1 quotes Einstein's p. 808 sentence whole** (Document 7's E3 quotes only its first clause): his reasons, that gravitational energy gravitate like any other and that his equations give conservation equations for the total energy, are the premise as he held it (rule 8: no straw figure). Part 4 adds, carried by `gr_test_passes_every_metric` and C3, that the statement of conservation he prints as his test does not give the six. E1, part 1 likewise quotes his p. 807 reason (total energy, t + T in (52)).
3. **The rulers outside the round class** are written as an owed computation by the author's method (msg_1228), never "not yet understood" (THEORY_COMMON 2a): Document 7's 7.3 item 3 calls them not yet understood; the page follows the standing word and names register R093.
4. **The SPEC's E-table row for E5** (α the amount for every observer) is held by `gr-compared-einsteins-definition`; the page carries it as E5 with that holder named, since the SPEC's own table lists it.
5. **Worked examples:** none shown (W = 0). Document 8's round exterior and Document 7's round exterior are cited as instances in marked blocks (`we-schw`, `we-alpha`), each waiting for the author's yes by name; no number of a chosen body is printed (the NICER value, the 1 + z table, Document 12's standard uncertainties are left out).
6. **`delayed_law_breaks_energy`** is added to the cited Lean (Appendix A.8, the row on change in time), as Document 7 cites it.

## The owed items, each with its holder (`OPEN_PROOFS.json`, 15 rows)

This page: GCO01 card c1, placed stresses against potential energies (T.2.1; waits on NU-10/R092 and a solution of his); GCO02 card c2, the amount inside a ball inside a round body (T.2.2; R001, set aside by the author's word); GCO03 card c3, the inside against a printed inside solution (T.2.3; an exhibit first); GCO04 card c4, `Setting` in a general file (T.2.4; LO-17's block, D-H2). Held elsewhere: GCO05 GO-3 (`gr-definition`, with the divergence theorem on a curved region from `gr-compared-einsteins-definition` c1); GCO06 the rulers for every arrangement (R093, `gr-field-equations`); GCO07 change in time and steady motion (`gr-field-equations`); GCO08 his t on a solution through a change (`gr-definition`); GCO09 NU-8 (`gr-field-equations`; R112 related); GCO10 existence of a positive clock rate (R266); GCO11 H-P (R005); GCO12 W7's instance `round_radial_identity` and GCO13 the general statements over the round class, GCO14 N-1 (`gr-compared-einsteins-definition` c2, c4, c5); GCO15 the NICER value's clock (`gr-benchmark`; no result rests on it). The register had no row for any Part I row's page; R001, R005, R093, R266 are the four reused ids.

## Every premise the page uses, labelled (none leaves out the Granularity and the Collapse)

| Premise | Kind | Could Granularity or the Collapse carry it? |
|---|---|---|
| A3.1 to A3.4 | JUST IS candidates (axioms; the conservation laws anchored on observation, central insight 1) | The Collapse obeys them and keeps every total (C02, DERIVED); A3.4 DERIVED on H1, without H1 central insight 3's open candidate (C06); A3.2's one factor f for every energy: Granularity (G24, candidate) |
| f → 1, A's units | DEFINITION | No |
| The curvature on M3,1 | DEFINITION (mathematics; central insight 7) | No |
| H-P | HINT; DERIVABLE candidate (R005) | Through the matter's waves (Y34); no route on file through Granularity or the Collapse |
| The law of gravity at infinite distance; (N) | OBSERVATION | No |
| Special relativity at a place | IMPORT, reduced (SR-1 from A3) | its momentum step A3-M: the Collapse and Granularity (C17, NOT YET UNDERSTOOD; central insight 14) |
| Premise 4 and R4's reference | HINT; the rulers DERIVABLE by f · dr (R093) | No route on file (Y33 is the Geometry's) |
| Einstein's and Schwarzschild's printed lines; P11, P12, Q11, Q12; the textbook reading Q13 | IMPORT (comparison side; never premises of ours) | — |
| Document 3, 3.5 (iv) | DERIVED (its own imports on the comparison side) | — |
| The round case | DEFINITION of a worked example | No |
| NU-10, the entries' values (c1 only) | DERIVABLE (R092) | yes in Document 6's words: "the entries from the Geometry, Granularity and Collapse" |
| NU-3, where a rest-energy equivalent sits (c2 only) | DERIVABLE in the author's word; set aside (R001) | Y48; how the rest energy is encoded: nothing on file |
| H1 (only in the change-in-time row) | HYPOTHESIS | Granularity, if only wholes hold an amount (G26); the Collapse (C38) |
| L11 (own surface read as causal boundary) | HINT, not used | No |
| The author's hypothesis of 4 December | HINT, tested | — |

Unreviewed laws and imports the results rest on: H-P (HINT) and the law at infinite distance through law (T) (3.1's reading, 3.5); premise 4 and special relativity at a place for our rulers (3.3, 3.5); P11 (3.1 (iii)), P12 and Q11, Q12 (3.2 to 3.6) on the comparison side. Law list on the page (7.5): none new.

## The audit of this page's own Lean (BUILD_COMMON_v2 item 1; by reading, no build)

The page holds, with `gr-compared-einsteins-definition`, the statements of Documents 7 and 8 that serve this direction; the his-definition statements (F7.5, F7.5S, SI-1, SI-3, the two forms at every place, `round_fixed_number_not_empty`) are that page's.

| Statement | Verdict |
|---|---|
| `einstein_convention_minus_ricci` | ON CHAIN (3.2 (i)) |
| `einstein_still_components` | ON CHAIN (3.2 (ii), (iii)) |
| `einstein_along_direction` | ON CHAIN (3.3 (iii); the round difference its instance) |
| `still_source_fails_only_space_space` | ON CHAIN (its general part `every_divergence_free_source`; it carries more: which components fail) |
| `printed_source_fails_only_space_space` | ON CHAIN |
| `c_source_in_printed_form` | STEP (could be private) |
| `schwarzschild_exterior_empty` | SPECIFIC (instance; general form `ricci_00` with `laplacian_divergence_form`) |
| `schwarzschild_exterior_totals_converge` | SPECIFIC (instance of `readings_same_around_source`) |
| `schwarzschild_exterior_amount_over_clock` | SPECIFIC (instance of `still_solution_amount_over_clock`) |
| `round_variable_conserved` | SPECIFIC (instance of `conservedOn_iff_law_holds_amountRead`) |
| `round_variable_empty` | SPECIFIC (instance; Document 7's W6) |

Numbers: 11 statements; ON CHAIN 5, STEP 1, DUPLICATE 0, SPECIFIC 5 (each in instance form, its general form named and public; each serves a worked example waiting for the author's yes by name), UNUSED 0. Nothing removed; no Lean edited.

## Candidate insights (BUILD_COMMON_v2 item 2)

1. **Einstein's own reason for E2 is a statement of conservation.** His p. 808 sentence goes on: the source was introduced so that gravitational energy gravitates like any other, and "Der stärkste Grund für die Wahl der vorstehenden Gleichungen" is that they give conservation equations for the total energy (with t). So the premise behind the six space–space equations is, in his own printed words, a definition of conservation (his (56) with t), and what is on file about his printed test (it passes for every metric; with Bianchi it does not give the six) bears on it directly. And p. 810 prints that for matter alone conservation "im eigentlichen Sinne" holds only where the g^μν are constant, beside `static_conserved_only_without_gravity` on our side (no comparison computed: the two statements are about different objects). Status: candidate (quotation on file, Document 7 Appendix D). Rows: none; for the next release of Documents 6 and 7 (E3 part 1 at full length).
2. **Part I's "not yet public" lines are stale in four published documents** (3, 7, 8, 10) at gr-site-v2.24.0 and later: the same finding as particle-photon's candidate 4, now for `FieldEquationsCompared`, `StillSolutions` and both instance files. Status: DERIVED by reading (git at the tags). Rows: none open (the next-release list; `gr-compared-einsteins-definition` a1).
3. **One datum under c1, c3 and R092:** the values of the potential-energy entries of N bodies (NU-10). It decides the time–time identity for a given arrangement (c1), the inside comparison (c3) and the response kernel R092; Document 6 names their route through the Geometry, Granularity and Collapse. With it, the author's hint "This is just potential energy" (3 December) becomes a test: Einstein's placed stresses equal our potential energies exactly when the identity holds. Status: candidate. Rows: GCO01, GCO03, R092.
4. **The Part I rows will duplicate across the GR pages.** GO-3, N-1, W7 and the round-class general statements each appear in two or three GR SPECs; this page records them as held elsewhere (GCO05, GCO12 to GCO14) so that the pass can merge them under one holder each when `gr-definition` and `gr-compared-einsteins-definition` are built. Status: by reading. Rows: GCO05, GCO12, GCO13, GCO14.
5. **Already on file, cited, not new:** central insight 1 (conservation as each observer reads it; the bridge), 2 (each observer's own boundary: E3, 3.6), 3 (at once on H1; Einstein's t is H1's denial), 7 (curvature on M3,1), 31 (every route to a boundary is the f · dr route).

## Object properties (BUILD_COMMON_v2 item 3)

`OBJECT_PROPERTIES.json`, 17 rows: Collapse 4 (workings out of scope, JUST IS, C01; keeps every total, DERIVED, C02; every change at once, DERIVED on H1, C06; what holds energy after a change, H1, NOT YET UNDERSTOOD, C38); Granularity 3 (one clock factor for every energy, G24, candidate; only wholes hold an amount, G26, candidate; the values of the potential-energy entries, NOT YET UNDERSTOOD, R092); Geometry 10 (the still class, DEFINITION; curvature on M3,1, Y30; one clock iff ∫f·dr = 0, Y17; rulers for every arrangement, Y33/R093; H-P, Y34/R005; own surfaces, Y37; where each entry sits, Y48/R001; clocks where time and place join, Y20; places with no platform, NU-8; existence of a positive clock rate, R266). None derives the Collapse's workings.

## Rebuilds (BUILD_COMMON_v2 item 4)

The earlier pages of this row are its carriers, Documents 7 and 8 (v2.24.0). The author's approved prose used: his template of 4 December (msg_1267, in the wording he quoted in msg_1271), word for word in a marked block; his yes to the titles (msg_1325) stands. The second paper's derivations are history (HINT). Where the published pages say less than today's carriers: the "not yet public" words (item 1 above); Document 8's REV-16 line (22 of 24 corrections carried; to be read again, a1). Where they say more: none found. Nothing published changes here.

## The checks (outputs in `reviews\BUILD-gr-compared-our-definition_work\`)

- `tools\build.py` (`CHECKS_build.txt`): 38 declarations resolved at their lines in the public clone at gr-site-v2.26.0 (36 theorems, 2 definitions), every one compared with the gemini build root: no drift; every link to Documents 3, 6, 7, 8, 10, 12 checked against an id on the published clone (Document 12 read through the long-path prefix); every physics-proof link checked in the `physics-proofs` clone.
- `tools\check.py`: **PROBLEMS 0** (`CHECKS_check.txt`): 346 public Lean links at 38 lines, each a declaration of the named name; ids unique, every required id present; E1 to E5 each with five parts, part 1 IMPORT, part 3 naming a carrier; a hypotheses table in each of 3.1 to 3.7; two marked worked-example blocks; 0 message numbers; the brief's words 0 in our own sentences (reported apart: "incorrect" once inside the author's approved template; 37 "agree/confirms" uses, each an agreement stated as such and marked "confirms neither", or "clock rates agree" in a theorem).
- `tools\check_quotes.py`: 9 quotations of the author, all found in his archive; 17 quotations of files (the approved template against msg_1271; Einstein's and Schwarzschild's lines and Documents 3, 6, 7, 8 sentences against the published clone), all found (`CHECKS_quotes.txt`).
- `project\tools\check_words.py`: page 0, `OPEN_PROOFS.json` 0; `OBJECT_PROPERTIES.json` 18, all the field name `ledger` and its description (the model's schema, kept for the merge).
- `project\tools\check_numbers.py`: APPROX 0, CHOICE 24, VALUE 5 on the page (JSON files 0, 0, 0); every hit read. CHOICE: "between every two observers" and "two observers have one own surface" inside ∀ statements (the carriers' own quantifiers); "one (own) surface" as the merge's subject; "one condition per region" (the number of equations F6.12 gives, the mathematics' own); "three objects" (labels: Einstein's objects (1) to (3); the theory's three objects); "in one arrangement" (Document 10's conjunct, stated for every arrangement); "never one chosen arrangement" (says the opposite). VALUE: T^r_r = 0 and Σ C_n = 0 (equations), r = 0 (his printed origin, comparison side). None picks a case for a general statement.
- `project\tools\check_L.py` (`CHECKS_L.md`): REGION 11, all beside the no-difference text; FORMULA 43; OTHER 20 (Lean's `→L[ℝ]`, the instance statements' L, the class line).
- `project\tools\check_local_links.py`: 83 local links, 465 web links, 0 problems.
- Render: `tools\render.py`, headless Edge, 12 blocks in light and dark (`renders\`, 24 shots). Looked at: the top (light), Picture 2 (light), Pictures 1 and 3 (dark), the block on established physics (dark), Section 5 (dark). Readable in both themes; the copied pictures keep their colours through the page's variables. Nothing to fix.

## For Codex (THEORY_COMMON 8)

None: the page is general relativity (Claude only). Card c4 (a move of `Setting`) is housekeeping, not physics, and waits on the author's D-H2.

## For the author

This page puts our definition of conservation into both sides and reports what comes out, using only results already published in Documents 7 and 8. With our definition, Einstein's time–time equation (with the complete amount of energy as its source) is exactly our field equation in every still arrangement, his time–place equations agree, and Schwarzschild's equations need no change at all; what changes is what his constant α means: it is the amount of the observer at infinite distance, written as a length, and every other observer holds its own amount, has its own length and its own surface. His six space–space equations come from neither definition; Einstein's own printed reason for that step was conservation of total energy, which the page now quotes in full. Your hypothesis of 4 December holds in this direction except for those six. Nothing new to ask you: the titles, your msg_1287 hypotheses, the worked examples by name (Documents 7 and 8) and D-H2 are already with you.

## Tokens

As best I can tell: about 300 000 tokens read into context (the brief and its additions, GR_PROMPT, PHYSICS_FRAMING, PROOF_GATE, THEORY_COMMON, the step briefs' T7 and additions, the template, BUILD-DOC11, both SPECs, the photon's hand-back and tools as the model, Documents 7 and 8 as text in large parts, Document 3's 3.5, Document 10's 3.2, Document 6's E4 and NU list, FOR_CHRIS Part 9, central insights v0.5 in part, the register and ledgers by search, the author's messages 1266 to 1326, the renders), and about 110 000 written (twelve parts and three copied pictures, four adapted programs and one new JSON writer, the two JSON files, this report). No sub-agent.

## Files

- The page: `gr-compared-our-definition.html` (from `parts\p00_head.html` to `p11_tail.html`, `parts\fig_rows.html`, `fig_source.html`, `fig_surfaces.html`).
- `OPEN_PROOFS.json`; `OBJECT_PROPERTIES.json`.
- `tools\`: `build.py`, `check.py`, `check_quotes.py`, `render.py`, `make_json.py`, `pagetext.py` (the photon's, unchanged).
- `reviews\BUILD-gr-compared-our-definition_work\`: `CHECKS_build.txt`, `CHECKS_check.txt`, `CHECKS_quotes.txt`, `CHECKS_words.txt`, `CHECKS_numbers.txt`, `CHECKS_L.md`, `CHECKS_local_links.txt`, `CHECKS_render.txt`, `renders\`.
