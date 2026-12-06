# BUILD-particle-standing-waves: hand-back

**State, Sunday 6 December 2026, 11:55 PST (by `date`; work from 11:27 PST): DONE, first pass.** THEORY_COMMON read; GR_PROMPT.md read (the page uses the clock rate at a place, f/γ in motion and the integral of f · dr). The page `docs\particle-standing-waves\particle-standing-waves.html` is built from `parts\` by `tools\build.py`; `tools\check.py` PROBLEMS 0; the word, number, L and link checks read hit by hit (below); rendered in light and dark with headless Edge and looked at. `OPEN_PROOFS.json` (22 rows, 10 with a register id) and `OBJECT_PROPERTIES.json` (20 rows) written. Nothing derived; no Lean built or compiled; no file outside `docs\particle-standing-waves\` changed (the SPEC untouched); no sub-agent. Next: the project manager (the wave's pass; publication).

## The title, and why it is that strong

*A Particle Is One Whole on the Geometry: One History on M³ + M¹ and, on Each Internal Space, the Wave That History Restricts To, Each Keeping Time on the Whole's Own Clock at Its Place, the Whole Passing the Whole-Turn Test at Every Moment of Its History; No Measured Attribute Is Shown to Need a Space Beyond These, and Which Restriction a Named Particle Realizes Is Not Yet Understood*

It is the SPEC's working title (F.1) with one change, from a carrier written after the SPEC: "Read on the Clock at the Whole's Place" became "Each Keeping Time on the Whole's Own Clock at Its Place". The frozen c2 (FREEZE-GEO-DEFS, correction C3, 04:01 PST) holds no clock in a Form: the clock of a wave is the clock of the whole that carries it, so a whole in motion keeps f/γ, not the platform's f at its place; "the whole's own clock" is the frozen statement, "at its place" keeps the SPEC's place (a3's target on a platform). "Completely" stays out of the title, as F.1 decided: the files carry one direction of the test (no measured attribute is shown to need a further space); the other direction waits on X-g. The index title stays the author's and is shown under the title, with his words of 4 December.

**Numbering.** Section 3 follows the SPEC's Part T numbering exactly (3.1 (i) to (viii), 3.2 to 3.5), because other files already cite it ("`particle-standing-waves` 3.1 (iv)" in the frozen c5's docstring; "3.1 and 3.3" in `geometry-where-when-what` 3.4 and `pattern-overview` n2). To keep the template's 2.k ↔ 3.k, the SPEC's seven prose points (F.4) are regrouped into five: F.4 2.1, 2.2 and 2.6 → page 2.1; 2.3 → 2.2; 2.4 → 2.3; 2.5 → 2.4; 2.7 → 2.5. No prose point was dropped. (A first draft used seven Section 3 points; `tools\renumber_parts.py` moved every cross-reference once.)

## Each claim with its carriers

| Page | Claim | Carrier | State |
|---|---|---|---|
| 3.1 (i) | one history over every block; a particle is a whole | FREEZE-GEO-DEFS c5 `Geometry`, `Block`; c3 `Whole`, `GranularityOver`; `decay_complete_iff`; `Decay.Complete` | DEFINITION, frozen 6 Dec 04:01 PST |
| 3.1 (ii) | GEO-X-11's restriction (held here); the clock is the whole's; on a platform `ClockOnPlatform`; in motion f/γ; one clock exactly when ∫ f · dr = 0 | GEO-X-11 (DEFINITION, OPL-0022; physics UNTRACED); C3; `moving_observer_reads` (REV-12); `same_clock_iff_fdr_integral_zero` | DEFINITION; PROVED, reviewed, public (gr-site-v2.26.0); a3 to derive |
| 3.1 (iii) | the rate of the restriction | Mathlib's derivative of a composition (c2) | a call, to come |
| 3.1 (iv) | the external block nonzero everywhere (both labels cited); the place; P(T) over the domain | PR6 C2 / gww a2; c5 `place`; `collapse-velocity` 3.1, 3.2 | HINT; DEFINITION |
| 3.1 (v) | R_W; every particle an instance of `build_particle`; its `joint` GAP is X-g | A11 (the proof gate); queue P1; CHECK-DRAFT-BUILD-OVERVIEW C9 | decided; drafted, checked |
| 3.1 (vi) | no component joins two Forms | the approved line; c2, c5 | DEFINITION |
| 3.1 (vii) | GEO-X-11's two-store clause SPECIFIC; general form named | `attr-amount-of-energy` C3; `object-geometry` G-e | flagged |
| 3.1 (viii) | T-04 reads as one definition | `Decay.Turns` (Decay.lean lines 59 to 66); c3 `TurnsOver` | by reading; wording a1's |
| 3.2 | the whole-turn test at every frame; the two domains; which is physical not yet understood; the admission | `Decay.Complete`; `wave_exists_iff_wholeTurn` (public v1.2.0); `attr-standing-waves` C3 (to state), `dSpace_imp_dJoint` (SPECIFIC); `local_on_complete` | PROVED; to state |
| 3.3 | product of the images; strictness (to state at its holder); Y_W (held here); X-g not yet understood | `product_image` (GENERAL, public), `common_history_subset`, `whole_in_product` (INSTANCES); `pattern-overview` c1 | PROVED; to come |
| 3.4 | what "completely" means; carried: no space shown needed; not yet shown: every attribute factors | `factors_on_fibres` (public, line 462; [Nonempty 𝓨] kept in the sentence); the series' verdict (Attributes page v2.10.0, §2); `attr-standing-waves` 3.8 | PROVED; a2 owed |
| 3.5 | seven items not yet understood | each holder | — |
| E1 to E3 | the block on established physics (SPEC items 1 to 3) | as cited | IMPORT premises, none used in the mathematics |

## Where the page says less, or other, than a carrier

None weakens a result. Listed for the reviewer:
1. **The Attributes page's second clause** ("for most of them the documents show that none is needed: they exhibit the existing reading that carries the attribute", v2.10.0, §2) is carried as a HINT until a2 re-reads it row by row. Today's carriers (`attr-standing-waves` PORT) hold the first clause at its strength; pages before 3 December are hints (THEORY_COMMON 2a). This is less than an earlier published page says; the reason is that every result is carried at its carrier's strength, and a2 is the item that would carry it. Listed for the author (7.10).
2. **The clock entry of c1.** The SPEC's c1 put τ_a in "the slot of `object-geometry` c2, filled by its a3"; the frozen c2 has no clock slot (C3). The page puts the clock in c1 as the whole's, from the frozen carrier, and lists two choices open at the freeze (one clock or one per space; ℝ or ℂ valued, since `ClockOnPlatform` takes τ : ℝ → ℂ). Wider, from the later carrier.
3. **`moving_observer_reads`** is stated PROVED, reviewed (REV-12: GENERAL, agree after R12-40, a label), as `object-geometry`'s build found; `geometry-where-when-what`'s page and GR_PROMPT §2 say "review pending". Stronger, from the later carrier. REV-12 notes that "reads every amount at γ times" is stronger than the Lean; the page uses only the clock rate f/γ (0 < f/γ ≤ f, equal exactly when the velocity is zero), which the Lean states.
4. **c1's `whole`** is the frozen c3 `Whole` over any finite set of attributes (the SPEC wrote `Complete g test z`); on the seven they agree both ways (`decay_complete_iff`). Wider.
5. **U-III's sentence** ("The second relation follows by differentiating the first.") is quoted as the SPEC quotes it: U-III's own file was not found in the folders searched (the theory repository, the patterns reports, the published clones). Labelled UNTRACED, a HINT; nothing rests on it.
6. **SPEC 3.5 (3)** names `object-geometry` 3.8 (6) for A4; on the built `object-geometry` page it is 3.12, item 6; the page cites both.

## The owed items, with holders (also `OPEN_PROOFS.json`, 22 rows)

1. a1 DERIVE-WHOLE (this document; Claude, then its check), with its part on ONE-SUPPORT and FACTOR (R077) and the two-store clause (SPECIFIC). 2. X-g and 𝓗_W (this document; mathematics or an observation). 3. a2 COMPLETE (this document; after X-g). 4. c1, c2, c3: the minimum-chain audit of the batch (WRITE, ONE-LINE, ONE-LINE expected), freeze, the patterns root's Lean writer, one review, a7 physics derivations. 5. a3 the gate audit of the 52 file-level declarations (this document lists; holders give the verdicts; 7.9). 6. a3 DERIVE-CLOCK (`object-geometry`; R097). 7. SR at a place inside `moving_observer_reads` (`collapse-velocity`; R113). 8. Which density (gww; R067). 9. TRIP-DOMAIN (R053). 10. C3 `domain_tests_general` (`attr-standing-waves`; R264). 11. The admission G_a (`object-granularity`; R045). 12. A4 (the author; R037). 13. OCCUPY (`collapse-decay`; R099). 14. C2 in mathematics (no register row found). 15. `parity_joint_strict` (`pattern-overview` c1) and its a1 docstrings. 16. `build_particle` (`build-particle-overview` c1). 17. The ownership map (`attr-amount-of-energy` 3.2). 18. The Forms' selection (R102). 19. The constants the anchors leave (`pattern-overview` n5). 20. The library's next edition (B2, the author's yes): GEO-X-11's clock line, its two-store line, T-04 as one definition. Items a4 (Sections 1, 2, 6 from on-file text) and a5 (Pictures 1 and 2) of the SPEC are done in this first pass; a6 (the cross-reference lines) was applied by SERIES-ALIGN-6, as the SPEC records.

## Every premise the page uses, labelled (the author's request of 6 December: no premise leaves out the Granularity and the Collapse)

| Premise | Label | Could Granularity or the Collapse carry it? |
|---|---|---|
| A1, events of M3,1 | JUST IS (registry 1.0) | No: both act on it; Granularity supplies values for every dimension, the external coordinates included |
| A2, the attributes; one space each | JUST IS (registry 1.1 to 1.7); one space each DERIVABLE candidate | The Collapse acts no finer than an internal space (registry 2.2) |
| A3.1 to A3.4 | JUST IS candidates (the axioms; not registry entries) | The Collapse obeys conservation (2.1) and carries A3.1's "never removes"; A3.2's conversion: neither on file |
| The standing-wave axiom (ROUTE-TURN, TRIP-PHASE, EXIST-READING) | JUST IS candidate (AXIOM by the author's yes; his "which we can prove with geometry" makes it DERIVABLE in hope) | Granularity: it is Granularity's test |
| s = ħ | OBSERVATION (registry 3.1, the anchor) | Granularity's unit |
| `Complete` / `Whole` | DERIVABLE (a definition) | Granularity |
| TRIP-DOMAIN (D-SPACE or D-JOINT) | JUST IS candidate, or OBSERVATION decides (EP-12) | Granularity |
| GEO-X-11's restriction | DERIVABLE (a definition; its physics UNTRACED) | The Collapse, as a candidate: its event acts on whole histories with one label at all history times (2.3), which gives "one history", not yet a map from the external block to each internal block |
| X-g, 𝓗_W | OBSERVATION decides (X-g's row; D2); DERIVABLE candidate for 𝓗_W | The Collapse (the histories it leaves; R025's formal reading of 2.3) |
| The clock is the whole's (C3) | DERIVABLE (a frozen definition) | Not needed |
| `ClockOnPlatform` (a3's target) | DERIVABLE (a3) | Not needed (Part I's clock) |
| f/γ in motion | DERIVABLE (derived, reviewed) with an IMPORT inside (special relativity at a place, reduced; R113) | Not needed |
| One clock exactly when ∫ f · dr = 0 | DERIVABLE (derived from A3.1, A3.2) | Not needed |
| G2; IP3 (only the unused two-store clause) | UNTRACED; IMPORT | Not needed |
| C2, every wave nonzero everywhere | JUST IS candidate (PR6 "settled"; gww HINT, PROSE ONLY) | The Collapse (COL-13: how one collapse reaches every particle); Granularity's top frequency is the other route |
| Which density gives the place | DERIVABLE (c5 slot NOT FIXED) | Both, through `momentum`'s centre of energy |
| The Forms | OBSERVATION decides (the selectors; UNTRACED) | Granularity's whole-turn condition is one of the constraints |
| The admission G_a on five spaces | DERIVABLE (MISSING) | Granularity |
| FACTOR, ONE-SUPPORT | DERIVABLE, or OBSERVATION decides | Both (Granularity: a share failing alone; the Collapse: collapses that set spaces apart) |
| The ownership map | DERIVABLE (UNTRACED) | The Collapse (registry 2.4, "probably": the collapse that changes one part's energy alone) |
| The 23-row sort; the series' verdict | DERIVABLE (a first sort; published checks; the verdict's second clause a HINT) | Row 22 is the Collapse's |
| A11, queue P1 | DERIVABLE (decided by the proof gate and SERIES-ALIGN-4) | Not needed |
| U-III's sentence | IMPORT (an assistant's text, UNTRACED) | — |
| The author's words | HINT | — |
| The standard model's labels; general relativity's one metric | IMPORT (comparison only) | — |

## The audit of this page's own Lean (BUILD_COMMON_v2, item 1; by reading)

| Card | Verdict | Note |
|---|---|---|
| c1 `WholeAcrossSpaces` | ON CHAIN | 3.1 and 3.3 need it; a definition; minimum-chain WRITE expected |
| c2 `restriction_rate` | DUPLICATE (Mathlib `HasFDerivAt.comp_hasDerivAt`, `HasDerivAt.scomp`, `HasDerivAt.unique`) | ONE-LINE expected; 3.1 (iii) then cites Mathlib |
| c3 `whole_description_complete_iff` | DUPLICATE (`factors_on_fibres`, same strength) | ONE-LINE expected; 3.4 then cites it |

Numbers: 3 cards held; ON CHAIN 1, DUPLICATE 2, STEP 0, SPECIFIC 0, UNUSED 0. The page holds no existing declaration. Of the Lean it cites from other holders, SPECIFIC by the number test: `dSpace_imp_dJoint` and its neighbours on the seven (general form `attr-standing-waves` C3); `common_history_subset`, `whole_in_product` are INSTANCES (n = 7) of `product_image`. The 52 file-level declarations (7.9) go to their holders; `Gemini/B/Reconstruction` (15) is one-body and SPECIFIC, Part I's.

## Candidate insights (BUILD_COMMON_v2, item 2)

1. **One step missing in five places: one common preparation read on every space.** It is X-g here, `build_particle`'s `joint` GAP, `pattern-overview` n2, The Seven Spaces' D2 ("one whole") and `attr-standing-waves` 3.8 ("no whole particle has yet been given its state on all seven spaces"); gww's SHARE-HISTORY (R077) is its form for shares. Status: candidate (a step missing in more than one place). Would settle the rows X-g, COMPLETE, `build_particle`, R077.
2. **𝓗_W may be the Collapse's whole-history options.** Registry 2.3 read formally (R025, REG23-HIST, a JUST IS candidate: the options of one Collapse event are whole histories, one label selecting the outcome at every moment and every block) would give the history set of a whole as the options a Collapse event's label selects among; ρ_a would stay open. Status: candidate. Would settle the 𝓗_W half of the X-g row.
3. **The clock belongs to the whole** (C3, frozen) already settles whose clock each internal wave keeps; with a3's derivation of `ClockOnPlatform` it settles GEO-X-11's clock line and the open choice in c1 (one rate for every space of one whole, the P = Q case of `same_clock_iff_fdr_integral_zero`, the author's word of 30 November a HINT). Status: DERIVED (definition) + a3 owed. Rows: a3 (R097), c1.
4. **C2 (every wave nonzero everywhere) is missing its mathematics in at least three places**: OCCUPY (R099), gww's exclusion of disjoint supports, and 3.1 (iv) here. A property of the Collapse. Status: HINT (prose) / JUST IS candidate. Rows: C2, OCCUPY.
5. **T-04 is one definition, read in the Lean** (`Decay.Turns` is `DSpace` or `DJoint` by the `DomainTest`; c3 `TurnsOver` the same over any finite set). Status: DERIVED by reading. Would settle the library's DEFINED TWICE for T-04 (wording only; a1 (viii)).
6. **Two of three cards are one line** (c2, c3). Status: DERIVED by reading. For the minimum-chain audit.

## Object properties (BUILD_COMMON_v2, item 3)

`OBJECT_PROPERTIES.json`: 20 rows, Collapse 7, Granularity 4, Geometry 9. What the page needs of the Collapse: it acts on the one history at all times (DEFINITION on file; 2.3 JUST IS); the history set 𝓗_W of a whole (NOT YET UNDERSTOOD); one or several (DERIVED); it keeps every total (DERIVED); no finer than a space (JUST IS 2.2); every wave nonzero everywhere (JUST IS candidate); the motion between collapses (NOT YET UNDERSTOOD, A4). None derives the Collapse's workings.

## Rebuilds (BUILD_COMMON_v2, item 4)

No earlier page of this id exists. Approved prose carried word for word: The Seven Spaces §3.1, sentences 1, 2, 4 and 5 (v2.18.0; checked against the published file at its tag). Where the earlier sources said more or less than today's carriers (7.10 of the page; for the next release's list, nothing published changes): §3.1 sentence 6 (strictness by an example; general counterexample owed); §3.1's second paragraph and D2's status (the Collapse's workings, d1); "(proved in Lean for every history)" (today wider: every finite index); GEO-X-11's clock "conditional on G2 and IP3" (today the whole's clock) and its two-store clause (SPECIFIC); the Attributes page's second clause (HINT until a2); the decay test (history only).

## The checks

- `tools\check.py`: **PROBLEMS 0** (`reviews\BUILD-particle-standing-waves_work\CHECKS_check.txt`): 9 links to public Lean at release tags, each declaration at its line and named in its row; 83 ids unique, 57 in-page links resolve, every required id present; no placeholder; no message number; the brief's word list in our own sentences: 0 failures, 3 NOTES (the word "field" in E1 and E2, the premise of quantum field theory in its own term, with "here no field is a thing"); no worked-example or toy box; 20 quotations of the author found word for word in his archives; 15 local Lean names at the lines the page gives, and the `joint` GAP at line 446 of the draft; (j) the two approved passages found word for word in The Seven Spaces at v2.18.0; (k) 16 quotations of files found in their files (one, U-III's, only in the SPEC, item 5 above).
- `check_words.py` (`CHECKS_words.txt`): 0 in our own sentences, 0 in Lean names, 0 in quoted words.
- `check_numbers.py` (`CHECKS_numbers.txt`): APPROX 0; VALUE 2, both "n = 7" naming an instance as an instance; CHOICE 33, each read: "one named observer" (a conversion to one observer's units); "three the case" (the allowed case); "one clock" (the term of the general statement: the same clock, every pair of parts); "one particle", "one whole's" (the term of the definition of Y_W); "two particles with the same labels", "one metric", "two frames" (the premises of established physics named, and item 8's phrase); "one place" (its one place, P = Q named as an instance; an observer held at one place; "from one place and time to another"); "Two stores on one clock" and "one body" (flagged SPECIFIC where they stand); "one object" (c5's term); "two places" (the pair a comparison compares); "three objects" (the theory's name). None picks a case for a general statement.
- `check_L.py` (`CHECKS_L.md`): REGION 2, both beside "there is no difference between inside and outside L"; FORMULA 0; OTHER 2.
- `check_local_links.py` (`CHECKS_local_links.txt`): 76 local links, 9 web links; the one problem before this file existed was the link to this hand-back.
- Render: `tools\render.py`, headless Edge, 16 screenshots (`..._work\renders\`): the top and claim box, the block on established physics, Pictures 1 and 2, 3.1, Section 5, the premise table and Appendix C, light and dark. Looked at: the top (light), Picture 1 (light, then dark after moving its caption and drawing the restrictions as one spine with a branch to each space), Picture 2 (dark), Section 5 (dark): readable in both themes, no overlap of labels. Picture 1's hands turn (a script; still under reduced motion), drawn at their starting angles by the build for readers without scripts.

## For the author

This page says what the description of a particle is, once for all particles: one thing with one path through space and time, and on each of its internal spaces the wave that path carries, all keeping the particle's own clock, and passing Granularity's test at every moment. Your index title asks for "completely". What the files carry is one half: for all 31 measured attributes, nobody has found one that needs a further space. The other half, that every attribute is read from this one description, needs a particle given its state on all seven spaces at once, and that step (one common preparation read on every space) is the same step missing in five places across the documents. Your question A4 (the motion between collapses) is still open; only one line of this page waits on it.

## Tokens

As best I can tell: about 0.25 million tokens read into context (the brief and its additions, the read-first files in part, the SPEC whole, `attr-standing-waves`' SPEC whole, the carriers at the places named, the register and frozen rows by search, the Lean statements at their lines) and about 75 thousand written (the page's parts, five tools, two JSON files, this report). No sub-agent.

## Files

- The page: `docs\particle-standing-waves\particle-standing-waves.html` (built from `parts\p00_head.html` to `p12_tail.html`; `p01_style.html` and `p02a_style.html` are Document 3's, unchanged).
- `docs\particle-standing-waves\OPEN_PROOFS.json`; `docs\particle-standing-waves\OBJECT_PROPERTIES.json`.
- `tools\`: `build.py`, `check.py`, `render.py`, `pagetext.py` (Document 3's), `renumber_parts.py` (a one-time edit of the parts), and `from_doc3\` (Document 3's tools, copied unchanged for reference).
- `reviews\BUILD-particle-standing-waves_work\`: `CHECKS_check.txt`, `CHECKS_words.txt`, `CHECKS_numbers.txt`, `CHECKS_L.md`, `CHECKS_local_links.txt`, `renders\`.
