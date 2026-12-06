# BUILD-object-geometry: hand-back

**State, Sunday 6 December 2026, 07:55 PST (by `date`; work from 07:24 PST): DONE, first pass.** THEORY_COMMON read; GR_PROMPT.md read (the page uses the clock rates, the bridge, the curvature of M3,1, the observers in motion and the causal boundary). The page `docs\object-geometry\object-geometry.html` is built from `parts\` by `tools\build.py`; `tools\check.py` PROBLEMS 0; the word, number, L and link checks read hit by hit (below); rendered in light and dark with headless Edge and looked at. `OPEN_PROOFS.json` written (23 rows). Nothing derived; no Lean built; no file outside `docs\object-geometry\` changed (the SPEC, the derivations, the frozen file and every other document untouched); no sub-agent. Next: the project manager (publication; the review of this page, T8).

## The title, and why it is that strong

*The Geometry Is M³ + M¹ + K_Q + K_S + K_C + K_F + K_I + K_G + K_E, Each Term Its Own Space: Where and When Are Read on Each Observer's Clocks and Rulers, Which the Integral of f · dr Relates Between Any Places, and Curvature Is the Mathematical Definition of Curvature on M3,1; What Is One Standing Wave on Each Attribute's Own Space, Each Space an Instance of One General Form; and for Every Form of the Quadratic Class the Spectrum, the Energy as the Sum of the Modes' Energies, the Least Energy at a Given Action, Free Evolution Between Collapses and the Clock Change Are Stated Once*

It is the SPEC's working title (F.1) brought to the carriers written after the SPEC. (1) "Each Space an Instance of One General Form": c2 is now a frozen definition (FREEZE-GEO-DEFS, 04:01 PST). (2) "for Every Form of the Quadratic Class" in place of F.1's "for Every Internal Space": the frozen c2 (correction C1) makes the action a slot, and every result that needs modes "states over 𝔔 and so rests on QUAD by name"; every Form on file is written in 𝔔. This is the frozen carrier's exact class, not a narrowing of a result: no result on file holds the modal statements outside 𝔔. (3) "the Energy as the Sum of the Modes' Energies": c3 is drafted and checked (CHECK-DRAFT-GENERAL-BATCH-4). The conditions stand under the title on the page: result 12 at every moment for every distribution; results 13 and 14 for arrangements that do not change in time (REV-9); the stub "at-once" beyond; the Forms UNTRACED; c1 and c3 drafted, not yet in a Lean root; dτ_a = f dT a3's; the angle between two spaces not yet defined. The index title stays the author's ("The complete Geometry."), shown under the title.

## Each claim with its carriers

| Page | Claim | Carrier | State |
|---|---|---|---|
| 3.1 | the approved line and "+"; c5, the one object; the ten library lines as they stand; the approved line an instance of c5 | msg_1067 (approved); FREEZE-GEO-DEFS 3, `FreezeGeoDefs.Geometry`, `approvedLine`, `selectionsOnFile` | DEFINITION, frozen 6 Dec 04:01 PST |
| 3.2 | the clock rates between any places at every moment; the bridge (Γ, amounts read, rulers) on arrangements that do not change in time; observers in motion f/γ; each observer's own causal boundary; one body a listed case | central results 12, 13; `clockStep_from_conservation`, `clock_paths_from_conservation` (REV-10), `bridge_between_two_places`, `_at_rest` (REV-9), `_derived` (REV-10), `moving_observer_reads` (REV-12), `own_length_surface_of_every_observer` | PROVED, reviewed, public (gr-site-v2.26.0) |
| 3.3 | the definition of curvature for every metric; its form on the still class; the signature there; κ = 1/C² at one event; M³'s topology a HIDDEN CHOICE | central result 14; `christoffel`, `riemann`, `still_metric_curvature`, `clock_curv` (REV-9), `clock_along_straightest_path` (REV-10) | PROVED, reviewed, public |
| 3.4 | the approved table of the seven spaces, word for word; each space's document and Form; how a choice of spaces would be decided | ATTRIBUTES_BY_SPACE §2 (msg_1057); the library's v15 section (method only); `attr-standing-waves` C5 | approved; cited |
| 3.5 | c2, its quadratic class, its obligations, the constructors and the seven instances; what c2 leaves open | FREEZE-GEO-DEFS 1, 2 | DEFINITION, frozen |
| 3.6 | G-b to G-i, stated once | `Dispersion`, `frequency`, `factor_nonneg`, `lowest_le_factor`, `form_symmetry`, `amplitude_symmetry`, `modal_minimum`, `whole_action_minimum`, `translation_minimum`, `time_return_energy`, `wave_exists_iff_wholeTurn`, `R_closing`, `local_on_complete` (public, v1.2.0); c1, c3, c4 (i)(ii), c6 (i)–(iv) (GeneralBatch4.lean) | PROVED, public; DRAFTED, CHECKED (corrections applied by FIX-DRAFTS-7) |
| 3.7 | the clock belongs to each whole; `ClockOnPlatform` the target; GEO-T-2 defined twice; GEO-X-14 closed; `internal_change_preserves_clock` held here | FREEZE-GEO-DEFS C3; `moving_observer_reads`; Ownership.lean (ROOT-L, not public) | DEFINITION; PROVED; a3 owed |
| 3.8 | fibres, Dπ_a = 0; separate laws (G4 decided); a comparison only with its data | GEO-X-3, X-9, X-10; `zero_mixed_derivative` (public) | MATHEMATICS; PROVED |
| 3.9 | the pairing's type, scope and how it would be decided; not yet defined | GEO-X-17; `objects-framework` 3.4 (ii); I-orth verdict 1 | MISSING; set aside (d1) |
| 3.10 | the constants of M³, M¹ and across the spaces; S-b FREE BY RESULT; X-j a pointer to AN-4 (G = 6.674 30(15) × 10⁻¹¹ m³ kg⁻¹ s⁻²); tally 90 · 35 · 49 · 6 | the library's Layer 3 (read by `tools\make_constants_rows.py`); `amplitude_symmetry`; THEORY_COMMON 2a | applied as the SPEC decides |
| 3.11 | the 26-dimension version: hints only; what it carries that this does not; where it differs from the axioms | the library's v15 section; msg_1086 | cited |
| 3.12 | the seven items not yet understood | SPEC 3.8 | — |
| E1–E5 | the block on established physics | SPEC's items 1 to 3; FREEZE-GEO-DEFS §7 items 2 and 4 | IMPORT premises, none used in the mathematics |

## Where the page says less than a carrier, or frames it differently

None weakens a result. Listed for the reviewer:
1. **FREEZE-GEO-DEFS §7 item 5** writes "one clock rate per event" as general relativity's premise. The page does not place it as a premise of general relativity: general relativity gives each worldline its own proper time (f/γ in its terms too), so writing it as its premise would be a straw figure (the brief's item 8). The correction itself (C3: no clock in the Form; the clock is each whole's) is carried at full strength (3.7, Appendix A O4).
2. **`moving_observer_reads`** is stated PROVED, reviewed (REV-12: GENERAL, AGREE AFTER R12-40, a label). The SPEC, GR_PROMPT §2 and `geometry-where-when-what`'s page say "review pending"; REV-12 (4 December, 08:46 PST) is later. Stronger, from the later carrier.
3. **c2 on the page is the frozen c2**, wider than the SPEC's card (C1 the action a slot, C2 the scalars ℝ or ℂ, C3 no clock). Stronger, from the later carrier.
4. **c3 as drafted** is over every real inner-product space with a Hilbert basis; the page says so and lists its statement on 𝔔 (scalars ℝ or ℂ) as owed (FREEZE-GEO-DEFS For Codex 1).
5. **Picture 5** gives each tile its row and state in a tooltip; the deciding observations are in 3.10 (M³, M¹, across the spaces) and in each space document, not on the tiles (the SPEC's F.5 asked for them on the tiles; a picture carries no claim).
6. **The approved table's Status column** is carried as approved (2 December) and listed; the row-by-row listing against today's seven specifications is owed (7.6 item 10), not done in this build.

## The owed items, with holders (also `OPEN_PROOFS.json`, 23 rows)

1. a1 DERIVE-GEO (Claude; this document): the signature beyond the still class; M³'s topology, smooth structure, orientation (HIDDEN CHOICE). 2. a2 DERIVE-FORM (Claude; this document): `IsMember` for the four constructors (interval; circle σ = ±1; sphere, with `space-spin` S1); then Codex. 3. a3 DERIVE-CLOCK (Claude; with `space-flavour` a2): the whole's clock; GEO-T-2 by `pathRate` on ĝ. 4. a4: the rulers and w for every arrangement by the integral of f · dr (THEORY_COMMON 2a). 5. a5: 3.10's rows to the holder round; each space's instance of `amplitude_symmetry`; tallies by program. 6. a6: stubs for the one-body Lean (SPECIFIC). 7. a7: the minimum-chain audit of c1, c3, c4, c6 (project manager), then freeze rows, ROOT-L (the patterns root's Lean writer), one review, one physics derivation each; c3 on 𝔔 (Codex). 8. The GAPs c4 (ii′)(iii), c6 (iii′)(v): part (a) pure mathematics now (Codex), part (b) T1 with a2. 9. a8: the library's next edition (the author's B2). 10. The Status column listing (this document). 11. Queue L2 (the Lean writer). 12. A4, the wave's motion in M3,1 between collapses: with the author (b1). Held elsewhere and cited: GEO-X-11, X-g (`particle-standing-waves`); the overlap's data and the separation comparison (`geometry-where-when-what`); COL-10 (`object-collapse`); G_a (`object-granularity`); AN-3 (`lib-anchors`, A7). GEO-X-17 (the pairing) is held here; its decision is set aside (d1).

## Every premise the page uses, labelled (the author's request of 6 December: no premise leaves out the Granularity and the Collapse)

The page's table is 7.4; in short:

| Premise | Label | Could Granularity or the Collapse carry it? |
|---|---|---|
| A1, events of M3,1 | JUST IS (registry 1.0) | No: both act on it (msg_885: Granularity supplies values for every dimension, the Collapse acts on every dimension) |
| A2, the seven attributes; one space per attribute | JUST IS (registry 1.1–1.7); the one space each a HINT (msg_966) | The Collapse acts no finer than an internal space (registry 2.2): a DERIVABLE candidate for "one space per attribute" |
| A3.1–A3.3 | the axioms; JUST IS candidates | The Collapse obeys conservation (registry 2.1); A3.2's conversion is carried by neither on file |
| "At the moment T"; A3.4 | STUB-AT-ONCE; DERIVABLE (`gr-doc5-at-once`) | The at-once moment is the Collapse's (COL-10 with TM-3) |
| SA-4, SA-7; (L), κ = 1/C²; special relativity at a place | DEFINITION; core axiom, DERIVED, O-MOTION OBSERVED; IMPORT reduced to anchors (SA-5), DERIVABLE from (L) | Not needed |
| GEO-P01, FIBRE-MODEL | UNTRACED; DERIVABLE candidates | The Collapse at all times (2.3) and on every internal space (2.2): a candidate for "over every event" |
| GEO-X-4's schema, ACTION, LIN-B; QUAD and each Form's selection | DEFINITION / UNTRACED; UNTRACED (SEL-01 only for K_Q) | Granularity's whole-turn condition is among the selectors' constraints; not shown for the six; OBSERVATION decides the rest (constraint-based selection) |
| The energy from the action (the variation as physics) | IMPORT | The author's hint that all actions flow from the Collapse (msg_122; msg_1101: "everything that happens") makes the Collapse the holder of what happens; the Forms' S_a stays the Geometry's |
| DT-5; EXT-CLOCK; CURV-M31 | UNTRACED until a3, DERIVABLE; UNTRACED; HINT carried by result 14's definition | Not needed |
| GEO-X-20 (free evolution) | DERIVED on each Form (Forms UNTRACED) | The Collapse bounds the interval it holds on (COL-18) |
| GRN-U, K-X.13; G_a; the standing-wave axiom, s = ħ, TRIP-PHASE, ROUTE-TURN, EXIST-READING, the trip domain | NOT FIXED; Granularity's; AXIOM, AN-1 OBSERVED, UNTRACED, NOT FIXED | Granularity (an energy cap gives a top frequency; the whole-turn test); the trip domain an OBSERVATION may decide |
| G | OBSERVED (CODATA 2022 through AN-4) | — |
| SPEED-C; the pairing X-e; X-m | HINT, OBSERVATION decides; MISSING, OBSERVATION decides; NOT FIXED | No candidate on file |
| M³'s topology, smooth structure, orientation | HIDDEN CHOICE; JUST IS candidate or DERIVABLE | Granularity (the grain) bears on the smooth structure; not shown |
| The external block's content | slots, NOT FIXED; DERIVABLE candidate | Through `momentum`'s centre of energy, derived from the Collapse and Granularity |
| The premises of E1–E5; P-T8 | IMPORT (comparison side) | — |

Unreviewed laws and imports the page rests on: the variation of an action as physics (IMPORT), special relativity at a place (IMPORT reduced to its anchors), each Form's wave law (UNTRACED); DT-5 and EXT-CLOCK (UNTRACED) where 3.7 says so.

## The checks

- `tools\check.py`: **PROBLEMS 0** (`BUILD-object-geometry_work\CHECKS_check.txt`): 34 links to public Lean at release tags (gr-site-v2.26.0, v1.2.0), each declaration at its line and named in its row; ids unique, every in-page link resolves, every required id present; no placeholder; no message number; the brief's word list in our own sentences: 0 failures, 4 NOTES, each inside the author's approved text carried word for word ("Count" in the dimension table, "the baryon count" in SP4, "Counts are items" and "a count of dimensions" in the expansions), each listed for him in 7.8; no worked-example or toy box; 20 quotations of the author found word for word in his archives; "orthogonal" nowhere in the page, in any form (the one Lean entry of that name in `IsSpectral` is given in words); 45 Lean names at the lines the page gives (41 in the working copies and the patterns root, 4 public one-body names given without links); the approved texts word for word against their sources (10 of 10 expansion blocks, their prose lines, the "+" text, every cell of the seven-spaces table and of the dimension table).
- `check_words.py` (`CHECKS_words.txt`): 5 "in our own sentences", all in the approved text (the four above, and "counts f·E" inside M¹'s approved expansion block), each listed in 7.8; 3 in Lean names (`rulers`, `rulers_symm`, read as the word list's "rule").
- `check_numbers.py` (`CHECKS_numbers.txt`): APPROX 0; CHOICE and VALUE hits each read: the library's line labels 0.1 to 0.10; "n = 3" (the allowed case); G at its printed digits; "n = 1" (a number the mathematics produces, `update_power_forces_one`); "k = 1" (S-g's item text in a tile tooltip, an on-file label); "= 0" in K_G's equation; "one body", "one listed case" (the listed case: one point amount that represents N); "two places", "two clock rates" (the pair a statement compares, every two); "one object" (GEO-0's term); "one metric", "one internal metric" (general relativity's premise named on the comparison side); "one law between observers" ((L)'s term); "one supplied external metric" (GEO-T-2 (b)'s term); "three objects" (the theory's name); approved text ("two bodies", "one charge", "two values", "one clock tied to a frame").
- `check_L.py` (`CHECKS_L.md`): REGION 12, of which 9 beside "there is no difference between inside and outside L" and 3 inside the approved expansions' pre blocks of Appendix D, whose head carries the reference; OTHER: "0 < L" in c4's card is the interval's length, not the one-body L.
- `check_local_links.py` (`CHECKS_local_links.txt`): 157 local links, 34 web links, 0 problems.
- Render: `tools\render.py`, headless Edge, 24 screenshots (`..._work\renders\`): the top and claim box, the block on established physics, the five pictures, the approved line, 3.6, 3.10, Section 5 and Appendix D, light and dark. Looked at: the top (dark), Pictures 1 (light, dark), 2 (light, dark), 3 (light, dark), 4 (light), 5 (dark), 3.6 (light), Appendix D (dark). After two fixes (Picture 1's labels overlapped; Picture 2's ruler bar was drawn on a different scale from the clock bars, and Picture 3's labels overlapped) all are readable in both themes with no overlap. Picture 2 and Picture 4 start drawn by the build, so they show with scripts off.

## For the author

This page is the Geometry in one place: the line you approved, where and when read on each observer's clocks and rulers through the integral of f · dr, curvature by its mathematical definition on M3,1, and one general recipe for the internal spaces with everything the seven share proved once. Your approved line, dimension table, seven-spaces table and expansions are carried word for word; the few words in them that today's word list retires (the word for a total, "held place", the one-body lines) are listed in 7.8, not changed. Nothing waits on you except your earlier question A4 (the wave's motion in M3,1 between collapses), and the decision on a tilt between spaces stays set aside, as you said.

## For Codex

Nothing new from this build. The items already named: c3's statement on the quadratic class (FREEZE-GEO-DEFS For Codex 1); part (a) of the GAPs of c4 and c6 (Hilbert bases of L², pure mathematics); the proofs of `IsMember` after a2.

## Tokens

As best I can tell: about 0.3 million tokens read into context (the brief and its read-first files, the SPEC whole, FREEZE-GEO-DEFS sections 0 to 3 and 6 to 11, the library file's Layer 1, How the spaces sit together, Layer 3 tables, the author's words and the v15 section, the terms page and the attributes file whole, central results 12 to 14, CHECK-DRAFT-GENERAL-BATCH-4 section 1, the Lean statements at their lines, `geometry-where-when-what`'s hand-back, tools and parts as models, twelve renders) and about 0.12 million written (the page's parts, six tools, the open-proofs list, this report). No sub-agent.

## Files

- The page: `docs\object-geometry\object-geometry.html` (built from `parts\p00_head.html` to `p12_tail.html`; `p01_style.html` and `p02a_style.html` are Document 3's, unchanged).
- `docs\object-geometry\OPEN_PROOFS.json` (by `tools\make_open_proofs.py`; Lean text from GeneralBatch4.lean and FreezeGeoDefs.lean, character for character).
- `tools\`: `build.py`, `check.py`, `render.py`, `pagetext.py` (Document 3's), `make_constants_rows.py` with its output `constants_rows.json` (Picture 5 and 3.10's tally, from the library's Layer 3, read only), `make_open_proofs.py`, and `from_doc3\` (Document 3's tools, copied unchanged for reference).
- `reviews\BUILD-object-geometry_work\`: `CHECKS_check.txt`, `CHECKS_words.txt`, `CHECKS_numbers.txt`, `CHECKS_L.md`, `CHECKS_local_links.txt`, `renders\`.
