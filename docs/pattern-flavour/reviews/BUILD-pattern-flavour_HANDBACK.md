# BUILD-pattern-flavour: hand-back

**State, Sunday 6 December 2026, 14:01 PST (by `date`; work from 13:27 PST): DONE, first pass (wave 6, Part VII).** THEORY_COMMON read; GR_PROMPT.md read (the page reads each meson rate on the clock of the whole that carries it, MX-P05/MX-P06, and cites Part I's `moving_observer_reads`). The page `docs\pattern-flavour\pattern-flavour.html` is built from `parts\` by `tools\build.py` (with `tools\figs.py` for the four pictures); `tools\check.py` PROBLEMS 0; the word, number, L and link checks read hit by hit (below); rendered in light and dark with headless Edge and looked at. `OPEN_PROOFS.json` (20 rows) and `OBJECT_PROPERTIES.json` (19 rows) written. Nothing derived; no proof of any kind written (msg_1449); no Lean built or edited; no file outside `docs\pattern-flavour\` changed; no sub-agent. The weak mechanism stays set aside (n5, d4). The neutral-kaon alarm is held as an alarm on the identification, with its premises and labels (3.8). The page says nothing about the angle between spaces. Next: the project manager (publication; the wave pass; the review of this page, T8).

## The title, and why it is that strong

*The Pattern in the Flavour Space (K_F): No Row of the Particle Census Reads a Flavour Index (1,196 NO-READING, No Alarm); the Four Neutral-Meson Rate Windows, Read as Whole-Number Gaps of One Spacing on the Whole's Own Clock, Pass Exactly on Ω_F ∈ [5.284, 5087/960] ∪ ⋃_{k≥2}[5.284/k, 5.302/k] rad ns⁻¹ and Fix No Constant of K_F; No Observation on File Places a Tag on a Mode*

The SPEC's working title, kept; the index title ("The pattern in the flavour space (K_F).") is shown beside it, and every condition stands under the title on the page. "No row reads": `CensusRow.readings` routes no column to flavour (by definition, for every row), so every cell is NO-READING and none an alarm (`alarm_iff`); the numbers (0, 0, 1196) are `counts_flavour` in editions 1 to 3 (patterns root, not public); editions 4 and 5 relabel J and P only (the SPEC's reading). "Pass exactly": `four_window_set` (VERIFIED, public v1.2.0), on the evaluated windows (IMPORT), with H-FWD named with its labels (P1, P2, MX-P06 UNTRACED; MX-P05 IMPORT). "Fix no constant": `dilation_preserves_rates`, `translation_preserves_gap`, and `space-flavour`'s ranks (`f_successive_ranks`: rank 0). "Places no tag": 3.1 with card c1 (to come); the page says under the title that only the six-name instances are on file. No clause is stronger or weaker than its carrier.

## Each claim with its carriers

| Page | Claim | Carrier | State |
|---|---|---|---|
| 3.1 | R_F(r) = ∅ for every row; NO-READING, no alarm; (0, 0, 1196) | `CensusRow.readings`, `Certifies`, `Alarm`, `alarm_iff`, `admitted_every_value` (`pattern-overview` 3.2's); C1 `unrouted_no_reading` (`pattern-colour`); `counts_flavour` ×3 | proved, patterns root, not public; C1 to come |
| 3.2 | index admitted ⟺ n ≥ 1, gap ⟺ d ≥ 1; each has its wave | `Reading.Admitted`; `flavour_image` (← `every_index_every_reading`), `flavour_gap_wave` (← `two_line_fringe`) | proved; complete packet: n1 |
| 3.3 | the listing as constraints; four windows with their AC and no-CPT lines; disjoint | read-backs `row_counts`, `frozen_join`, `isospin_histograms`, `timing_measurement_lines`, `window_endpoints`, `window_ac_endpoints`, `kaon_no_cpt_endpoints`; `windows_disjoint` | VERIFIED; V.F.types, V.F.isolabels BLOCKED (a4) |
| 3.4 | windows on one spacing in general: set form, small spacings, dilation, shift | `mul_mem_Icc_iff`, `small_spacing` (every m), `dilation_preserves_rates`, `translation_preserves_gap`, `exists_mult_in_window`; c2 for the set level | VERIFIED; c2 to come |
| 3.5 | the exact set; max 5087/960; v_F/L_F ≤ 5087/(960π); d_Bs ≥ 3352; no common bottom gap; kaon branch; no-CPT and AC sets | `four_window_set`, `passes_iff_general`, `exact_maximum`, `flavour_scale_bound`, `speed_bound_digits`, `flavour_index_floor`, `no_common_bottom_gap`, `kaon_one_bound`, `kaon_one_branch`, `kaon_one_branch_attained`, `no_cpt_window_set`, `ac_window_set` | VERIFIED; the index ≥ 3353 is one line (F.GAPS.index, BLOCKED) |
| 3.6 | rank 0; partners in every constant; the windows bound and fix nothing | `f_successive_ranks`, `f_frequency_row_same`, `Pilot.Unfixed.Constants`, `Pilot.Proof.P5.exact_flavour_set` (cited: `space-flavour`, joint register) | VERIFIED / PROVED |
| 3.7 | no observation places a tag | c1 (to come); SPECIFIC `f_prep_counts`, `bijections_six`, `bijections_within_signs`, `bijection_count_closed`, `Pilot.Closed.F_PREP_bij` | to come |
| 3.8 | FL3 and the alarm | cited: `zero_reversal_rate`, `two_mode_circulation_conserved` (`attr-mixing`); `phase_witness_constant`, `reflection_reverses_witness` (`space-flavour`, f2); K-MAP owed (`quark-strange` c7) | alarm, UNTRACED premises |
| 3.9 | two shared lines; three consecutive lines excluded | `single_line_constant` (cited); `Pilot.Closed.F_PREP_neutrino` (windows from the data; repair round); `f_neutrino_witness` (copied windows) | VERIFIED / repair round |
| 3.10 | every index and gap unplaced; no search reads one | 3.2; D.RATE.F NON-FORMAL | — |
| 3.11 | n1 to n6; c3 held here | 7.3; card c3 | to state |
| E1–E5 | the block on established physics | SPEC's block; GR_PROMPT §§3, 4 | IMPORT premises, none used in the mathematics |

## Where the page says less than a carrier, or differs from the SPEC

None says less than a carrier. Listed for the reviewer:
1. **The points are realigned so that 2.k, 3.k, 4.k are one point** (the SPEC's 2.1 and 2.3 are joined as 2.1 ↔ 3.1; its 2.4 is 2.3 ↔ 3.3; a prose point 2.4 is added for 3.4, from the SPEC's "What it builds (3)"). Nothing dropped.
2. **3.9's instance cites `Pilot.Closed.F_PREP_neutrino`** (public v1.2.0, repair round) beside the SPEC's `f_neutrino_witness`: the former computes the windows from the listed values (`Pilot.R.Data`, each value parsed from its verbatim text), so the SPEC's a3 is mostly on file (re-audit owed). Stronger, from a carrier the SPEC did not list.
3. **The exact neutrino windows** are given (7.11): [3460/111, 24680/743] and [24800/777, 25600/743]. Finding for a3: the earlier page's [31.92, 34.45] lies inside the exact inverted-ordering window at both ends (not an outward rounding); no conclusion changes (1 and 2 lie far below).
4. **The alarm (3.8) holds both representations on file**: the electric modal circulation (AS-P11, MX-P07/P08; `zero_reversal_rate`, `attr-mixing` c1) and the flavour space's relative-phase witness (`phase_witness_constant`, `space-flavour` f2), as the brief describes; the SPEC's 3.8 named the first and cited the second. Each is held as an alarm on the identification; FL3 is quoted word for word from the definitions file's approved table.
5. **The SPEC's a5 (observation rows) keeps its letter**; the reviews owed of the public Lean, which the SPEC does not letter, are a10 here.
6. **"Every solution needs an occupied index of at least 3353"** (the earlier page, M) is carried as one line not in Lean (F.GAPS.index, BLOCKED), not as proved.

## The owed items, with holders (also `OPEN_PROOFS.json`, 20 rows)

This page: c1, c2 (to come; Codex after T1), c3 (to state; Claude); a1 (after C1), a3 (re-audit), a4, a5 (Codex), a8, a10, F.GAPS.index (one line), n2 (TAG-PREP), n6 (OCCUPIED). Held elsewhere and waited on: C1 (`pattern-colour`); a6 (= `space-flavour` a2, register R500); WHOLE-CLOCK (`object-geometry` a3, R097); f1 (R494), f2 (R495) (`space-flavour`); `attr-mixing` c1 (R599); K-MAP (`quark-strange` c7; R608; Collapse row C41); the admission G_F (`object-granularity` c6; R045). No register row named `pattern-flavour` existed (searched `plan\OPEN_PROOFS_REGISTER.md` for the id, "charged_family", "placement", "window", "unrouted"); register ids used: R045, R097, R436, R456, R487, R494, R495, R500, R599, R608, R064, R102.

## Lean audit (BUILD_COMMON_v2 addition 1; by reading, no build)

Statements this document holds (the SPEC's classes: `Patterns/Finite/Flavour.lean` whole; the up file's bijection and alias statements; `Algebra.f_prep_counts`, `f_neutrino_witness`; the Pilot FlavourAlias statements and `F_PREP_bij`, `F_PREP_neutrino`; the census flavour verdicts; `Images.flavour_image`, `flavour_gap_wave`):

| Verdict | Number | Statements |
|---|---|---|
| ON CHAIN | 21 | `windows_disjoint`, `mul_mem_Icc_iff`, `small_spacing`, `dilation_preserves_rates`, `translation_preserves_gap` (a `ring` identity: ONE-LINE), `four_window_set`, `exact_maximum`, `flavour_scale_bound`, `speed_bound_digits` (the display of 3.5), `flavour_index_floor`, `no_common_bottom_gap`, `kaon_one_branch`, `kaon_one_branch_attained`, `no_cpt_window_set`, `ac_window_set`; `counts_flavour` ×3 (instances of C1 once it stands); `flavour_image`, `flavour_gap_wave` (one-line calls); `Pilot.Closed.F_PREP_neutrino` (3.9's instance) |
| STEP | 13 | `exists_mult_in_window`, `passes_iff_general`, `kaon_one_bound`, `window_zero` to `window_three` (4), `window_as_fun`; `ManualFlavour.gap_pos`, `gap_dilate2`, `gap_translate1`, `rate_dilate2`, `zero_not_mem_window` (and 12 definitions: the data `lamV` … `measurementLines`, `witnessGap`, and `win`, `passesW`, `window`, `passes`, the last four on the chain of 3.4 and 3.5) |
| DUPLICATE | 7 | `four_gap_witness`, `witness_residuals`, `witness_interval`, `witness_interval_display` (the worked example, set aside d2; content in `four_window_set`); `exact_timing_set`, `timing_set_maximum` (restate `four_window_set`, `exact_maximum`); `f_neutrino_witness` (carried with exact windows by `F_PREP_neutrino`) |
| SPECIFIC | 31 | read-backs `window_endpoints`, `window_ac_endpoints`, `kaon_no_cpt_endpoints`, `timing_measurement_lines`, `no_cpt_windows_are_data`, `ac_windows_are_data`, and the census's `row_counts`, `frozen_join`, `isospin_histograms` (9; observations); checks of the earlier page's printed digits `flavour_display_endpoint`, `literal_set_omits`, `endpoint_rounding`, `literal_speed_bound_fails`, `gap_ratio_windows`, `bottom_ratios` (6; serve 7.11 only); → c1: `f_prep_counts`, `bijections_six`, `bijections_within_signs`, `bijection_count_closed`, `Pilot.Closed.F_PREP_bij` (5); → c2: `Pilot.Unfixed.FlavourAlias.{spacing, gap, mode_m, mode_n}`, `Pilot.Fixes.FlavourAlias.{gaps, spacing}`, `ManualFlavour.{fits_dilate2, fits_translate1, alias_nonempty}`, `Pilot.Proof.P2.alias_nonempty`, `alias_moves` (11). Also the generated per-row flavour certificates, 1,196 per edition in editions 1 to 3 (instances of C1; a1) |
| UNUSED | 0 | candidates: the 6 display checks once the earlier page's displays are corrected; the 4 witness statements (set aside) |

Not held here and not audited: `alarm_iff`, `admitted_every_value` (`pattern-overview`'s); the flavour wave statements, ranks and Pilot constants (`space-flavour`'s); `zero_reversal_rate`, `two_mode_*` (`attr-mixing`'s); `Pilot.Proof.P5.exact_flavour_set` and `ManualFlavour.partner_keeps_constraints`, `spacing_kept`, `exact_set_kept` (the joint register's); `classified_residual`, `roster_distinct`, `blind_daughters`, `five_mode_counts` (moving out).

## Every premise the page uses, labelled (no premise leaves out the Granularity and the Collapse)

| Premise | Label | Could Granularity or the Collapse carry it? |
|---|---|---|
| The census at its edition-5 labels (OC-1) | OBSERVATION (population); identifications IMPORT | Collapse: each listed event is a collapse (HINT, 28 Nov) |
| Census rows read as constraints | HINT (msg_950) | not needed |
| Classification columns S, C, B′, I, lepton family, quark content | IMPORT | Collapse: which reading a collapse keeps on K_F (C20, R487) would decide; NOT YET UNDERSTOOD |
| No column reads an index (V.F.noindex) | OBSERVATION (schema) | not needed |
| The Form P1–P3 | IMPORT today (UNTRACED); DERIVABLE as far as the selectors go | Granularity's whole-turn test among the selector's constraints: not shown |
| P4 → F-1 | DEFINITION | — |
| MX-P01 events, tracks, vertices, times | OBSERVATION | Collapse: each an observation |
| I1 tag identifications | IMPORT | Collapse: what a detector registers of a mode (C29): not shown |
| The evaluated meson lines, S067, S007 | OBSERVATION as anchors/constraints (evaluations IMPORT) | not needed |
| A3.1, A3.4 | JUST IS (axiom; registry 2.1 for the Collapse) | Collapse keeps every conserved total (C02) |
| H-FWD's P1, P2 (one Ω_F per whole) | DERIVABLE once the Form is selected | Geometry (constants of the space) |
| MX-P05 kinematics | IMPORT; clock half DERIVABLE (a6) | neither on file |
| MX-P06 carried store's clock | DERIVABLE candidate (R097; HINT msg_886) | Geometry (a whole's clock); Collapse (parts of a whole at one place): not shown |
| MX-P03, MX-P04 | DERIVABLE candidate (the odds) | Collapse's odds (`wf-born-rule` C1, C2) |
| AS-P03, AS-P11, MX-P07/P08, EQP1–5 | IMPORT candidates (UNTRACED assignments) | the Geometry of the sign-holding space, or the Collapse on it (C41): not shown |
| Standing-wave axiom; s = ħ | JUST IS (axiom; registry 3.1 anchor) | Granularity |
| K-F.1, G_F | DERIVABLE or OBSERVATION decides | Granularity (R045) |
| Searches' exposure and response models | IMPORT | not needed |
| Lepton family / total lepton number laws (listing notes) | IMPORT (law list) | Collapse keeps every conserved total; whether these are among them: not shown |
| SPEED-C | OBSERVATION decides (HINT) | — |
| C | JUST IS (registry 3.2) | — |

Unreviewed laws and imports the page rests on: H-FWD (P1, P2, MX-P06 UNTRACED; MX-P05 IMPORT) for 3.4's reading and 3.5; the listing's evaluated lines (IMPORT); the Form P1–P3 (UNTRACED) for 3.2; MX-P03/P04 (UNTRACED) for 3.9's event numbers; the alarm's premises (UNTRACED) for 3.8; the tag identifications (IMPORT).

## Candidate insights (BUILD_COMMON_v2 addition 2)

1. **The alarm is about the reading, not the dynamics.** Both representations on file of the neutral tags as signs (the electric circulation; the flavour relative-phase witness) are kept by free motion, each by a general statement; so any representation of the tag as a sign that free motion keeps meets the same alarm, and what is missing in four places (here 3.8, `space-flavour` 3.8, `quark-strange` c7 K-MAP, `attr-mixing` n3; Collapse C41) is which reading the tag is, or a change of it by the Collapse. Candidate (Collapse or Geometry); extends version 0.3's line under R608. Rows: K-MAP, f2, `attr-mixing` c1.
2. **a3 is mostly on file.** `Pilot.Closed.F_PREP_neutrino` (public v1.2.0) already computes the neutrino windows from `Pilot.R.Data` (values parsed from their verbatim text); the claims page's "copied windows" applies to `f_neutrino_witness` only, which becomes a DUPLICATE. DERIVED by reading (carrier named). Rows: a3 (narrowed to the re-audit, a10).
3. **c2 may be ONE-LINE.** Its four parts are on file in general form (`small_spacing` already for every m; `mul_mem_Icc_iff`, `dilation_preserves_rates`, `translation_preserves_gap`); only the set predicate for every m is missing. Candidate for the minimum-chain audit; re-points 11 SPECIFIC statements. Rows: c2.
4. **c1 is close to `Pilot.Closed.F_PREP_bij`**, which already states the six-name numbers for every two types of card six and the infinite family of six-index sets; the general form for every finite T is one generalization (`Fintype.card_equiv`). Candidate. Rows: c1.
5. **TOP-FREQ has a test here.** A Granularity ceiling on the occupied index (R064, a JUST IS candidate) below 3353 would exclude the common-spacing Form on the four windows (E1): the first numerical consequence on file of that Granularity premise. Candidate (Granularity). Rows: F.GAPS.index; bears on R064.
6. **Already on file, cited, not new:** central insight 11 (the whole's clock under H-FWD; R097), 9 (the admission, n1), 13 (no forward map, n2), 12 (every index at every energy: the floor, objection 8), 10 (one whole), S1; `pattern-overview` S1 (C1 for four unrouted spaces).

## Object properties (BUILD_COMMON_v2 addition 3)

`OBJECT_PROPERTIES.json`, 19 rows: Collapse 7 (keeps every conserved total DERIVED; each event a collapse HINT; which flavour reading it keeps, NOT YET UNDERSTOOD/JUST IS candidate; a neutral tag's conversion NOT YET UNDERSTOOD (C41); event numbers JUST IS candidate or DERIVABLE; what a detector registers NOT YET UNDERSTOOD; flavour change in decays, set aside), Granularity 3 (the admission on K_F NOT YET UNDERSTOOD; s = ħ JUST IS; a ceiling on the occupied index JUST IS candidate), Geometry 9 (every index and gap has its wave DERIVED; one spacing per whole DERIVED on the Form; the whole's clock, a forward map, where the neutral sign is held, what separates wholes of equal charge and spin, how many indices are occupied, one whole one preparation: NOT YET UNDERSTOOD; the constants not fixed DERIVED).

## Rebuild (BUILD_COMMON_v2 addition 4)

The earlier page (`general-relativity` v2.26.0, Internal-Spaces/Flavor/Patterns.md, "III-pat-fl", 29 November 2026) is carried in Section 1 in the SPEC's parts, word for word (the abstract, the table "The pattern of this space", the three §8 summaries with their "See the math" lines; the mathematics set in Unicode; check (j): 19 of 19 pieces). Page 7.7 lists L1 to L13. **More than today's carriers:** the occupied index ≥ 3353 (one line, not in Lean); the general placement statements (c1 to come); the neutrino windows in `f_neutrino_witness` (copied); "Persistence … recurrence … are consequences" leans on `space-flavour`'s c1 (iii) bridge, owed. **Less than today's carriers:** the passing set was computed by an enumeration k = 1 to 295 with a tail step; `four_window_set` proves it for every k. Nothing published changes here.

## The checks

- `tools\check.py`: **PROBLEMS 0** (`BUILD-pattern-flavour_work\CHECKS_check.txt`): 35 links to public Lean at v1.2.0, each declaration at its line and named in its row; 25 Appendix D links at declarations (and 5 patterns-root statements carried); ids unique, every in-page link resolves, every required id present; no placeholder; no message number; the brief's word list: 0 failures in our sentences, 4 NOTES inside the approved prose (its word for adding up, L9); no worked-example or toy box; 9 quotations of the author found word for word in his archives; "orthogonal" nowhere; every Lean name at the line given (public tag or patterns root); the approved prose word for word (19 of 19); ten numbers at 40 and 30 significant digits recomputed with mpmath.
- `check_words.py`: 4 in our sentences, all inside the approved prose (L9); 1 Lean name holding a listed word.
- `check_numbers.py`: APPROX 2, both the approved table's "≈" (L11, the exact values beside them); CHOICE 14, read: general relativity's "one spacetime metric"/"one metric" (comparison side), "three objects" (the theory's name), the Form's "one real value", FL1's approved "distinct types at one charge", the hint's "one place", the coupling's "both value directions" (a SPECIFIC statement named), labels of the earlier page ("three values", "three places"), the earlier HINT's "one space with one clock"; VALUE 116, read: the evaluated observation values with their uncertainties (IMPORT), the exact displays at 30 and 40 digits, figure labels and axis values (n = 1 to 4, d = 1, 2, k = 1 to 12, the axes of Figure A), the cards' tests (m = 4, the instance) and class (m = 0 included), Lean statements in Appendix D. None picks a case in a general statement.
- `check_L.py` (`CHECKS_L.md`): REGION 1 (the no-difference sentence itself, Section 6); FORMULA 7 and OTHER 11 are the interval's length in the earlier page's prose, L_F and the Lean's L.
- `check_local_links.py` (`CHECKS_local_links.txt`, run after this file was written).
- Render: `tools\render.py`, headless Edge, 24 screenshots (`..._work\renders\`), light and dark: the top, the block on established physics, the approved prose, Figures D, B, A, C, 3.5, 3.8 (the alarm box), Section 5, 7.4, Appendix D. Looked at: top (light), earlier (dark), figures A to D (both), 3.8 (dark), Section 5 (dark, and its first rows in light at full width). Fixed after the first look: three figures printed "%s" (a missing format argument in `figs.py`); Figure A's labels overlapped a stripe; Figure C's labels overlapped its ladders; the code in Section 5's last column now wraps. All readable in both themes after the fixes. Figure D's dot is animated (SMIL; hidden where reduced motion is asked).

## For the author

This page sets the flavour space's allowed patterns beside the known particles, as you asked on 29 November. The list of particles never measures a flavour pattern, so it neither confirms nor excludes any; four measured meson rhythms can all be made from one basic beat with whole-number steps, but in endless ways, so they fix nothing about the flavour string except an upper bound on its beat; and nothing measured says which pattern the electron, muon or tau is. One alarm stands, held with its premises: wherever a neutral kaon's two tags are read as signs that free motion keeps, free motion never turns one into the other, while your approved characteristic FL3 says they turn in flight. It is an alarm on that reading, not on FL3. Nothing waits on you.

## For Codex

a1 (after C1), a3's remaining check, a4 and a5 (sources and read-backs; every digit and uncertainty as printed); after T1 and T2, the drafts of c1 and c2 from their cards (pure mathematics; c2 stops on any reframing of H-FWD). Claude keeps c3 and a6.

## Tokens

As best I can tell: about 0.4 million tokens read into context (the brief and BUILD_COMMON_v2, PROOF_GATE, GR_PROMPT, THEORY_COMMON, the step briefs, the template, the SPEC whole, the hand-backs of `space-flavour` and `attr-mixing` whole and the candidate insights of four wave-5 hand-backs, parts of `space-flavour`'s page text and tools, the earlier page's §§V (parts), P, M (parts), L, C, D, 1 to 8, the Lean statements at their lines in eleven files, the claims page's rows, CENTRAL_INSIGHTS v0.3's table and entries 9 to 13 and the wave-4 additions, the three lists of the objects' properties and the register searched, eighteen renders) and about 0.13 million written (fourteen parts, six tools, the two JSON files, this report). No sub-agent.

## Files

- The page: `docs\pattern-flavour\pattern-flavour.html` (built from `parts\p00_head.html` to `p12_tail.html`; `p01_style.html` and `p02a_style.html` are Document 3's, unchanged; `p04b_figs.html` is written by `tools\figs.py`).
- `docs\pattern-flavour\OPEN_PROOFS.json`, `docs\pattern-flavour\OBJECT_PROPERTIES.json` (by `tools\make_open_proofs.py`).
- `tools\`: `build.py`, `check.py`, `render.py`, `figs.py`, `lean_rows.py`, `make_open_proofs.py`, `pagetext.py` (Document 3's), and `from_doc3\` (Document 3's tools, copied unchanged from `GR\doc3\tools\`).
- `reviews\BUILD-pattern-flavour_work\`: `CHECKS_check.txt`, `CHECKS_words.txt`, `CHECKS_numbers.txt`, `CHECKS_L.md`, `CHECKS_L_run.txt`, `CHECKS_local_links.txt`, `CHECKS_render.txt`, `renders\`.
