# BUILD-object-granularity · hand-back

**State:** DONE, Sunday 6 December 2026, first pass of the page built and checked (times by `date`: started 07:24 PST, page first built 07:45 PST, last build 07:52 PST, this file written from 07:53 PST). THEORY_COMMON read; GR_PROMPT.md read; PROOF_GATE read; the brief `specs\BUILD_WAVE_1_MESSAGE.md` whole, with "The open-proofs list" (done: `OPEN_PROOFS.json`, 47 rows). The page: `docs\object-granularity\object-granularity.html` (self-contained, light and dark). Checks: `check.py` PROBLEMS 0; `check_words.py` 0 in our own sentences; `check_numbers.py` APPROX 0, CHOICE 0, VALUE 0; `check_local_links.py` 0 problems; `check_quotes.py` 31 quotations of the author, 0 not found. Renders in light and dark looked at (headless Edge). No sub-agents; no `lake` command; nothing written outside `docs\object-granularity\`; no SPEC, derivation, FROZEN file, Lean root, HANDOFF or FOR_CHRIS edited; no push. Next: the project manager publishes; the review (T8) and its one edit round when the wave reaches them.

## What was built, and where

- The page `object-granularity.html`, built by `tools\build.py` from `parts\p00_head.html` to `parts\p11_tail.html`: the claim box, "Requires · already proved · proves here · exports", the block on established physics (E1 to E5), Sections 1 to 7 in the template's order, Appendices A (19 objections, each with the place that answers it), B (shown and not yet shown) and C (27 Lean statements copied from their files). Three figures, inline SVG: the two-form and the leaves the axiom keeps; the ladder of whole values on the nine terms; successive collapse configurations with each observer's own floor (with a Play button: the motion of a history is the idea).
- Tools, adapted from `GR-Dec 3\doc3\tools\` by way of `docs\wf-born-rule\tools\`: `build.py`, `check.py` (checks (a) to (l), listed in its header), `check_quotes.py` (with the decisions file added as a register: the author's words of 7 November 2026 are rows RL-580 and RL-593 there, before the archives begin), `render.py`, `pagetext.py` (unchanged), `readme.txt`.
- `OPEN_PROOFS.json` (47 rows: frozen 22, owed derivation 18, proved in scratch 4, to come 3), written by `reviews\BUILD-object-granularity_work\make_open_proofs.py`.
- Check outputs and renders: `reviews\BUILD-object-granularity_work\` (`CHECKS_check.txt`, `CHECKS_quotes.txt`, `CHECKS_words.txt`, `CHECKS_numbers.txt`, `CHECKS_links.txt`, `page_visible.txt`, `build_log.txt`, `render_log.txt`, `renders\`).

## The title, and why it is that strong

*Granularity: From the Geometry's Admissible Standing Waves, the Values a Wave May Hold in Whole Units of Planck's Action, the Options Left to the Collapse, and the Least Step in Space and in Time Between Successive Collapse Configurations.*

It is the SPEC's F.1 title, unchanged (the title is the author's to change). Each clause has a carrier at that strength, and the conditions stand in the claim box: "admissible standing waves" and "whole units" are the standing-wave axiom on each space's turn (today the electric and spin spaces; on five spaces the admission is card c6, owed); "Planck's action" is AN-1 with CAL; "the options left to the Collapse" is now carried by DERIVE-OPT's frozen definitions (an option is a label with its outcome; `passes` from 𝒜), which closes in form the SPEC's caveat that what an option is was still to define; "the least step in space and in time" is MS (26) for each observer's class, `least_step_bound` and the tick of DERIVE-TICK, on the labelled premises. The title does not state that the universe is fundamentally granular: that premise is held by `granularity-the-grain`.

## Each claim with its carriers

| Point | Claim | Carriers |
|---|---|---|
| 3.1 | The three layers (DEFINITION, notation) | GRN layers 1 to 3; SPEC 3.1 |
| 3.2 | w ∈ 𝒜_a ⟺ J_a(w) ∈ sℤ; s the least value; two admitted readings differ by at least s; s = ħ on every space | `wave_exists_iff_wholeTurn`, `wholeTurn_iff`, `least_sector`, `action_difference`, `trip_least`, `trip_scale` (public, v1.2.0); c2 `admitted_readings_differ_by_unit` (proved in scratch, CHECK-DRAFT-GENERAL-BATCH-4); AN-1 |
| 3.3 | 𝖦_Q = Q da with components 2Q Im[(∂_A u)†∂_B u] at every point of every C² chart, period 2πQ over every projective line, every D ≥ 2; whole leaves with the axiom | c1 `granularity_two_form_on_leaf`, `granularity_two_form_period`, `every_line_has_a_chart`, `lineChart_injective` (proved in scratch, checked); `sphere_period` (instance) |
| 3.4 | What an option is; `passes` from 𝒜; zero odds for removed options; the two definitions joined; NF on TRIP-WHOLE; D-SPACE ⊆ D-JOINT; one verdict for every observer; the filter is not the step; the action of a region's part | DERIVE-OPT as checked (AGREE 5, AAC 13, DNA 2) and fixed; D-1 to D-10, OPT-1 to OPT-3 frozen (Round3_OptCore); `rejected_odds_zero`, `positive_odds_iff`, `surviving_odds_sum_one`, `filtered_odds` (collapse library, not public) |
| 3.5 | The least step on each observer's instruments; pure-time floor with no premise on the modes; NEAREST; literal separation; the least tick (band floor, exactly when met, π/ω_max against the tick, the class tick at η = 0); every other observer's reading; no common least step | MS Lean (public and local); TK-1 to TK-4 (placed), TK-8 (scratch), `class_floor_zero`, `class_tick_attained` (check's scratch); DERIVE-TICK as checked (13 corrections) and fixed; DERIVE-STEP-OBS as checked (15 corrections) and fixed, SO-READ/SO-MERGE/SO-INTERVAL frozen, held by `collapse-minimum-step` |
| 3.6 | E = nħω for a complete spin packet of one frequency on its own clock and every platform's clock | `spin_whole`; A3.2 with `bridge_between_two_places`; `moving_observer_reads` |
| 3.7 | (cited) CONT false; class floor with the axiom; GP-3; c3; c4; DT-10's scales | `granularity-the-grain`; DERIVE-GRAIN-PREMISE as checked and fixed; GP-3, c3, c4, g1 placed; `grain_sites` |
| 3.8 | Killing bound; read inside at d_a; floor s + d_a|τ| > (1 − η)Qd_a/E; ratio d_a of the energy floors exactly; one-direction identity; ratio not a constant and unbounded on circles; returns; no step carries C | DERIVE-ISPEED as checked (AGREE 6, AAC 15, DNA 2) and fixed (24 corrections); c5-1 to c5-4 frozen (Round3_IspeedCore) |
| 3.9 | Still to define; ε and D8 held here | SPEC 3.9; `registration_edge_of_every_observer` |

Proves here, as the page reports it (G8): N = 15, S = 0, W = 0, T = 0 (c1, c2; DERIVE-OPT's N = 4; DERIVE-ISPEED's c5-1 to c5-4; DERIVE-TICK's TK-1 to TK-4 and TK-8). The SPEC's header still says N = 2: the other thirteen are the cards of this document's own derivations, whose FROZEN rows carry `doc: object-granularity`. For the project manager to confirm.

## Where the page says less than a carrier

No stated result is written weaker than its carrier. These parts of the cited derivations are not carried onto the page (the page cites the derivation at the point); each is a candidate for the review and edit round:
1. DERIVE-STEP-OBS R4's time part on the carrier by the sign of W (Γ times where W(P → Q) ≤ 0; exp(|W|/C²) times otherwise): the page gives only the bound k_W on d.
2. DERIVE-STEP-OBS R5 (chains, K = ∏ k), R6 (the floor ℓ_O/K another observer reads), and R9's complex clock rate (where F < 0, the action, C·t and the interval stay real).
3. DERIVE-TICK R6's combined-step floor under the top frequency (TK-5, conditional) and the 5/4 factor of `class_floor_strict`.
4. DERIVE-OPT's place-by-place uses (section 8), `passes_not_empty`, and C3's bins (`bin_of_action`, `fin_part_satisfiable`).
5. Two SPECIFIC values are cited, not printed: the 30-digit ratio of DERIVE-ISPEED's search wave and the 20-digit threshold of the spin pair (1, 3). Both are SPECIFIC and reported to the author; the number test keeps decimals off the page. Rule 11: their full values stay in DERIVE-ISPEED 7.3 and 13.

## The owed items, with their holders

From the page's 7.3 and `OPEN_PROOFS.json`: card c6, the admission on five spaces (here); the tensor at each place (here, after GEO-0 and a2); the tie of the filter's data to 𝒲_a ∩ T_a and J_a, and TRIP-WHOLE (here); TRIP-DOMAIN (the standing-wave axiom); K-X.7 (`attr-standing-waves` C6); A3, A4 and CB-INSIDE on M3,1 (here, with the Collapse); SUCC-OPT and NEAREST from the Collapse's definitions (the Collapse); the tick as one number and F (here, with `units-distance-velocity`; E_cap and η_max by observation); the class tick at η > 0 where the cap binds (here); the general counterexamples that replace `ms26_needs_inside`, `route_not_least`, NEAREST's independence models (`collapse-minimum-step`); the top frequency, S-BAND and the finite sum of modes (`granularity-the-grain`); which reading of 'past and future' (told, not asked); boundedness of finite ratios on K_C and the sphere over every family (here); d_a, r_a and row X-m (the Geometry); PROD-OV (here); the local factor of an option with several wholes and odds over a continuum (`wf-born-rule`, the Collapse); a causal boundary from the granularity variables (here, with `collapse-minimum-step`). Lean to write: the freeze rows of c1 and c2 (SPEC says "Freeze: now", `plan\PROOFS.json` still says "to state", `plan\FROZEN.json` has no row); KILL-CS; the simultaneous Dirichlet return; CHECK-DERIVE-ISPEED's statements 18b and 19. Before any of the frozen round-3 cards is written: the minimum-chain audit of the standing addition of 6 December.

## Every premise the page uses, labelled for the batch review

| Premise | Kind | Could Granularity or the Collapse carry it? |
|---|---|---|
| The standing-wave axiom (ROUTE-TURN, TRIP-PHASE, EXIST-READING; C-LIFT) | JUST IS as it stands (AXIOM, approved 2 December 2026); the author's words say it can be proved from the Geometry, so DERIVABLE candidate | Granularity's root; a derivation from the Geometry is not on file |
| ANCHOR-EXT (routes add) | OBSERVATION | Granularity reads it |
| CAL, s = ħ (AN-1); ε | OBSERVATION (registry 3.1) | Granularity's unit |
| T_a, the trip domain | DERIVABLE candidate, or JUST IS candidate (registry 2.2's clause) | Granularity with the Geometry's Forms and the Collapse's event form |
| K-X.7, J = Q | DERIVABLE candidate | Granularity |
| SEL-01 (electric selector) | DERIVABLE candidate | the Geometry with Granularity's test |
| EVENT-FORM | DERIVABLE (a definition of the Collapse) | the Collapse |
| The three chance premises | DERIVABLE candidate (`wf-born-rule`), CHANCE-LOCAL perhaps JUST IS | the Collapse |
| TRIP-WHOLE | JUST IS (registry 2.2), formal reading owed | Granularity with the Collapse |
| PRODUCT-RETURN; PROD-OV | DERIVABLE candidate | Granularity |
| REFINE | DERIVABLE candidate | the Collapse |
| REGION-ACTION's volume half | DERIVABLE candidate | the Collapse with the Geometry's rulers |
| A1 | DERIVABLE (DERIVED with CAL, through K-X.7) | Granularity |
| A2 | DERIVABLE (DERIVED per free family; open for interacting patterns) | the Geometry |
| A3 | DERIVABLE candidate (home X-20) | the Geometry's free evolution with the Collapse |
| A4 | DERIVABLE candidate, or JUST IS candidate | the Collapse with Granularity |
| A6, A7 (cap, threshold) | OBSERVATION (values NOT FIXED) | each observer's own |
| A8 | DERIVABLE candidate | the Collapse (it occurs) |
| CB-INSIDE on M3,1 | DERIVABLE candidate (derived at d_a on the internal spaces by c5-1) | Granularity |
| SUCC-OPT | DERIVABLE candidate | the Collapse with Granularity |
| NEAREST | JUST IS (registry 2.2; the author's label) | the Collapse |
| c read as C | IMPORT (to be relabelled SA-6) | the anchor of speed (registry 3.2) |
| P1 to P6 (literal separation) | DERIVABLE candidate | Granularity |
| The superposition reading of 'past and future' | JUST IS candidate (a reading his words decide) | the Collapse (registry 2.3) with Granularity |
| 𝔔_iso membership; KILL-CS | DERIVABLE (definition; mathematics) | the Geometry |
| H-FLOOR(a) | DERIVABLE (the axiom where the admission is derived) | Granularity (c6) |
| SPEC-DISC | DERIVABLE candidate, or OBSERVATION | the Geometry's Forms |
| SHARE-M | DERIVABLE candidate | Granularity (actions are whole for every observer) |
| A3.2; the bridge; `moving_observer_reads` | JUST IS for A3.2 (an axiom of conservation); the rest DERIVABLE (proved) | conservation; the Collapse obeys it |
| A gravity-derived f in 3.6 | DERIVABLE (the relativity pages' premise) | the Geometry |
| D8 | JUST IS candidate (a HINT today) | Granularity and the Collapse, by his word |
| The textbook comparisons (Bohr–Sommerfeld form, mode expansion, time to become orthogonal, Kaluza–Klein speed) | IMPORT, comparison only, not load bearing | none needed |

## Checks

- `tools\check.py`: PROBLEMS 0 (366 Lean links, each line read at its tag or in the index clone and declaring the name shown; 68 document links, each file present in its clone; ids unique, in-page links resolve; every block 3.2 to 3.8 has the four-column hypothesis table, every block 3.1 to 3.9 a "Carried by." line with a link; no toy or worked-example box; no message number; no local path; the title; none of the brief's words in our own sentences).
- `project\tools\check_words.py`: 0 in our own sentences; 8 in Lean names (`ruler_floor` and its like), read.
- `project\tools\check_numbers.py`: APPROX 0, CHOICE 0, VALUE 0; quoted 98 and numerals 1221 reported apart (labels, exponents, the author's quotations, the layer tallies).
- `project\tools\check_local_links.py`: 11 local links, 434 web links, 0 problems.
- `tools\check_quotes.py`: 31 quotations of the author, all found word for word (the two of 7 November in the decisions file).
- Renders, light and dark, 26 shots: looked at the top (dark), Figures 1 to 3, Section 5 (dark). Two faults found and fixed: Figure 2's electric labels ran into the spin rungs (moved to the left), and Figure 3's right panel shared classes with the animated history, which stopped the script (given its own classes).

## For the author

This is the first full page of Granularity. It says, in one place, what is now on file: a wave exists only in whole units of Planck's action on each space whose turn is known; an option of the Collapse is now defined, and Granularity passes or removes it by testing what it would leave; between collapses each observer has its own least step and least tick, and no single least step is shared by every observer; and on the internal spaces the least length and the least time step come out in the ratio of each space's own speed, which nothing on file makes equal to C. What it does not yet have: the admission on colour, flavour, inertia and the two coupling spaces, the tensor at each place of the Geometry, and the tick as one number. Two questions are already with you and are restated on the page (7.6): the compact line of Granularity (b1), and whether the published tensor page moves here (b2). Two things are told, not asked: the tick's size is held here, and which reading of "not interfering with its past and future" you meant is left open with the mathematics of each reading stated.

## Tokens

As best I can tell: about 55 thousand tokens written (the parts, the tools, this file and the open-proofs script) and a working context that reached roughly 175 thousand tokens; I read the derivations by their results, cards and not-yet-understood sections, not whole (about 300 KB of files in all).
