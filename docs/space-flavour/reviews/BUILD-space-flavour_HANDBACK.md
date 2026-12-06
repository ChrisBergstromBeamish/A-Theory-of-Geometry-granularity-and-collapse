# BUILD-space-flavour: hand-back

**State, Sunday 6 December 2026, 12:01 PST (by `date`; work from 11:27 PST): DONE, first pass.** THEORY_COMMON read; GR_PROMPT.md read (the page uses a clock rate, the clock of a moving whole and the curvature step of Part I). The page `docs\space-flavour\space-flavour.html` is built from `parts\` by `tools\build.py`; `tools\check.py` PROBLEMS 0; the word, number, L and link checks read hit by hit (below); rendered in light and dark with headless Edge and looked at. `OPEN_PROOFS.json` (17 rows) and `OBJECT_PROPERTIES.json` (19 rows) written. Nothing derived; no Lean built or edited; no file outside `docs\space-flavour\` changed (the SPEC, the derivations, FROZEN, the Lean roots, every other document untouched); no sub-agent. The weak mechanism stays set aside; the angle between spaces is written as not yet determined throughout. Next: the project manager (publication; the review of this page, T8).

## The title, and why it is that strong

*The Flavour Space (K_F): On Its Selected Form, Every Positive Index Is a Standing Wave at Every Energy, Every Modal Energy Is Kept Between Collapses and Every Blend Returns After 2π/(gω₁); the Free Wave Has No Least Positive Action, So Whole Units Come Only From the Standing-Wave Axiom on a Comparison Cycle Not Yet Identified; No Observation on File Fixes L_F, v_F or 𝓘_F*

It is the SPEC's working title, kept: each clause has a carrier at that strength. "Every index at every energy": `every_index_every_reading` (every n ≥ 1, every U > 0, every action c ≥ 0). "Kept": `Pilot.Closed.F_WAVE_modalE` (each mode, every smooth solution with both ends held; repair round, re-audit pending). "Returns": `flavour_period_iff` on the quadratures; the bridge from every solution is c1 (iii), owed, and the page says so under the title. "No least positive action": `amplitude_scaling`, `no_least_action`. "Whole units only from the axiom": the free wave supplies none (the two results above); the cycle is K-F.1, NOT FIXED. "No observation fixes": `Pilot.Unfixed.Constants.{LF,vF,IF}`. The conditions stand under the title on the page (the Form selected, the repair-round status, the bridge owed, the angle not yet determined). The index title ("The flavour space (K_F).") is shown beside it.

## Each claim with its carriers

| Page | Claim | Carrier | State |
|---|---|---|---|
| 3.1 | the Form; stationarity gives ẅ = v_F²w_ξξ on the closed rectangle; other Forms on file (I-fl G1, HINT; ratio at 40 digits) | `Pilot.Closed.F_WAVE_var`; `flavour_variation`, `flavour_euler` | repair round; P1–P3 UNTRACED |
| 3.2 | spectrum, orthonormal modes, finite superpositions solve, energy sum, projection | `dirichlet_spectrum_interval_goal_closed`, `flavour_modes_orthonormal`, `free_equation`, `wave_ends`, `wave_energy_modal`, `transform`; general: `object-geometry` c4, c3 | PROVED, public v1.2.0 (review a5); c4/c3 drafted, checked; energy domain GAP |
| 3.3 | each E_n kept, pure kept; return on the quadratures and its shortest time; collapse keeps the amount; reading kept NOT FIXED | `F_WAVE_modalE`, `flavour_energy_const`, `flavour_period_iff`, `shortest_return`; A3.1; COL F-1 | repair round / PROVED; bridge c1 (iii) owed |
| 3.4 | flavour = FL1 to FL4; the reading; FL1a, FL2a, FL2b, FL1b, FL3, FL4 states | DEF F-1; `pure_wave_energy`; `single_line_constant`; 3.11 | DEFINITION; three shown, three not yet |
| 3.5 | the reading at every phase | c2 (to come); `port_readout_inverse` beside it | to come |
| 3.6 | every index at every energy and action; FL1a; the floor; scaling, no least positive action | `every_index_every_reading`, `least_energy`, `amplitude_scaling`, `no_least_action`; general `interval_least_energy` | PROVED; drafted |
| 3.7 | shared lines (f1) | `single_line_constant` (GENERAL); f1 to come | two-line rows SPECIFIC |
| 3.8 | the signed witness (f2); the alarm on FL3 | `reflection_sign`; `F_PORT_reflect` (coefficient transport); f2 to come | SPECIFIC rows → f2 |
| 3.9 | whole units by the axiom on a cycle; the two cycles; the ceiling | `closing_form`, `candidate_cycles`, `Leaf.flavour_closing`, `f_matched_ceiling`; AXIOM; AN-1 | PROVED; K-F.1 NOT FIXED |
| 3.10 | free; drive (f3); exact two-port works; Collapse rows F-1 to F-5 | `F_WAVE_modalE`; `port_transfer`, `port_work`, `port_energy_account`, `unaddressed_mode`, `port_readout_inverse`; f3 to come | PROVED; one-cosine rows SPECIFIC |
| 3.11 | clock of rate f; τ_F at the wave's place (a3); the carried store (⟹ direction); exact phase; c4, c5 | `clock_change_canonical` (drafted) with `clock_registration` (one mode); `momentum_hamiltonian`, `carried_flavour_clock`, `F_CLOCK_phase`, `flight_*`; `moving_observer_reads` | VERIFIED / repair round / PROVED reviewed (REV-12) |
| 3.12 | constants not fixed; three measurements fix and are needed; ranks; windows bound; SPEED-C bound | `Pilot.Unfixed`, `Pilot.Fixes`, `Pilot.Needed` (instances of `fits_shift`, `coord_fixed_of_combination`, `row_needed`); `f_successive_ranks`, `f_frequency_row_same`; `flavour_window_size`; `pattern-flavour` 3.5 | PROVED; windows IMPORT |
| 3.13 | what K_F gives Part I (DT-7, a4): (i)–(iv) | 3.2, 3.6, 3.11; the author's words of 3 Dec and 29 Nov (HINT); insights 1, 7 | first form written here |
| 3.14 | how the decision would be made | `attr-standing-waves` C5; `registered_neutral_copy`, `F_PORT_copy`; 3.6 (ii); GEO-X-17; the author's words of 2 Dec and 6 Dec | cited |
| E1–E4 | the block on established physics | SPEC's block; GR_PROMPT | IMPORT premises, none used in the mathematics |

## Where the page says less than a carrier, or differs from the SPEC

None says less than a carrier. Listed for the reviewer:
1. **3.11 (iii), "⟺"**: the SPEC writes both directions; `carried_flavour_clock` carries ⟹ only (with `hocc`, H = γE, p(0) = 0). The page states ⟹ and lists the converse as owed (one line on `momentum_hamiltonian`; OPEN_PROOFS row). Exactly the carrier.
2. **"A reading that changes in flight needs E_* > 0"**: no Lean statement (claims page F.CLOCK.timelike BLOCKED); derived in the older Attributes §3.18 (HINT until rebuilt). The page says so and lists it owed; it does not write "not derived".
3. **`drive_projection`, `interaction_energy_integral`, `drive_force`**: the SPEC lists them GENERAL; each fixes the source profile cos(πξ/L_F), so the page (7.8) reads them SPECIFIC → f3. A gate reading, not a weakening: 2.10's general claim was f3's in the SPEC too.
4. **`moving_observer_reads`**: SPEC "REVIEW PENDING"; the page "PROVED, reviewed" from REV-12 (4 December, later): stronger, from the later carrier. Only f/γ is used (REV-12's caution on "every amount at γ times" respected).
5. **COL F-3's two-mode value 8/(3π)**: cited as SPECIFIC and used by no claim (the SPEC put it in 3.10's statement).
6. **The summary's footer links** to the Lean repository's main branch are re-pointed to tag v1.2.0 (words unchanged).

## The owed items, with holders (also `OPEN_PROOFS.json`, 17 rows)

Cards to come (this document): c2, c4, f1, f2, f3 (Codex after T1), c5 (Claude; may be ONE-LINE after DERIVE-NU-CLOCK); c3 to state (after `build-particle-overview` c2; register R102). Owed derivations: c1 (iii) the bridge; c1 (iv) the energy domain (= `object-geometry` c4 (iii), R271); the converse of `carried_flavour_clock`; F.CLOCK.timelike; a3 (R097); a2 (joint check); n1, which cycle and G_F (R045, `object-granularity` c6). Drafted at `object-geometry` (freeze and placement there): c4 (i), (ii) (R215), c1 with `clock_change_canonical` (R221), c3 (R220). Also: a5 (reviews; the five repair-round re-audits), a6 (re-pointing), a7 (labels), a8 (physics derivations), a9 (words; figures and the established-physics block are built here). Held elsewhere and cited: `pattern-flavour` (windows, census, n2, n3, n4, n6), `attr-mixing` (c1, c4; n3, n6), `collapse-decay` (FL4), `lib-anchors` (`fits_shift`).

## Lean audit (BUILD_COMMON_v2 addition 1; by reading, no build)

| Verdict | Number | Statements |
|---|---|---|
| ON CHAIN | 45 | `F_WAVE_var`; `dirichlet_spectrum_interval_goal_closed`; `flavour_modes_orthonormal`; `free_equation`, `wave_ends`, `wave_energy_modal`, `transform`; `F_WAVE_modalE`; `flavour_energy_const`; `flavour_period_iff`, `shortest_return`; `every_index_every_reading`; `least_energy` (DUPLICATE of `interval_least_energy` once that is placed); `amplitude_scaling`, `no_least_action`; `closing_form`, `candidate_cycles`, `Leaf.flavour_closing` (the open leaf); `f_matched_ceiling`; `single_line_constant`; `reflection_sign`; `F_PORT_reflect` (its general coefficient transport); `momentum_hamiltonian`, `carried_flavour_clock`, `F_CLOCK_phase`; `flight_inverse` (no point of Section 2 needs it: an UNUSED candidate), `flight_high_speed`; `Pilot.Unfixed.Constants.{LF,vF,IF}`, `{LF,vF,IF}_by_candidates`, `cF_len`, `cF_mode`, `cF_energy` (9, instances of the general lemmas); `f_successive_ranks`, `f_frequency_row_same`; `flavour_window_size`; `F_PORT_copy`; `port_transfer`, `port_energy_account`, `unaddressed_mode`, `port_readout_inverse`; `full_energy_transform_goal` (the GAP's goal) |
| STEP | 6 | `flavourAction`; `sine_orthogonality`; `pure_wave_energy` (called by name inside `every_index_every_reading`; the claims page cites it for FL1a); the defs `FlavourFEModes`, `evolveF`, `supportGCD`; `flavour_multiplication`; the Pilot witness data `k_*`, `wc_*`, `n_cF_*` with `_orth`, `_ok`, `_ne` |
| DUPLICATE | 7 | `flavour_variation`, `flavour_euler` (`F_WAVE_var` carries the claim on the closed rectangle; its proof does not call them); `fixed_end_spectrum` (the closure at its type); `registered_neutral_copy` (`F_PORT_copy` carries the whole history; not called by it); `flight_phase` (`F_CLOCK_phase` carries both forms with the branch derived; not called by it); `port_work` (the last conjunct of `port_transfer`); `harmonic_classification` (one name in Flavour.lean line 699 and in Spectra.lean line 30; not compared) |
| SPECIFIC | 16 | `two_line_fringe`, `two_line_witness`, `balanced_products` → f1; `phase_witness_constant`, `reflection_reverses_witness`, `Reversal.flavour_phase`, `flavour_signs_phase`, `AntiParityDecide.flavour_pair_alternatives` → f2; `flavour_multiplication_matrix`, `neighbour_overlap` (also a DUPLICATE of it), `constant_source`, `drive_projection`, `interaction_energy_integral`, `drive_force` → f3; `clock_registration` (one mode) → `object-geometry` c1 (ii); `half_action_mode` (toy, d2) |
| UNUSED | 0 | (`flight_inverse` a candidate, above) |

Not held here and not audited: `zero_reversal_rate`, `two_mode_exchange` (SPECIFIC: fixed coefficients), `two_mode_circulation_conserved` (`attr-mixing`'s); `fits_shift`, `coord_fixed_of_combination`, `row_needed` (`lib-anchors`').

## Every premise the page uses, labelled (no premise leaves out the Granularity and the Collapse)

| Premise | Label | Could Granularity or the Collapse carry it? |
|---|---|---|
| A2 (flavour fundamental; one space) | JUST IS (registry 1.3); one space each HINT | Collapse: acts no finer than an internal space (registry 2.2), a DERIVABLE candidate for "one space per attribute" |
| P1–P3, the Form | UNTRACED today; DERIVABLE as far as the constraints go; OBSERVATION decides between the Forms on file | Granularity's whole-turn test is among the selectors' constraints; not shown |
| The variation of an action as physics | IMPORT | Collapse (the holder of what happens, the author's hint): not shown |
| P4 → F-1 | DEFINITION | — |
| FL1–FL4 | OBSERVATION (names IMPORT) | FL4 is a collapse change (COL F-1) |
| A3.1 | JUST IS (registry 2.1; axiom) | Collapse obeys conservation |
| A3.2 | JUST IS candidate (axiom) | neither on file |
| GEO-X-20 free evolution | DERIVABLE (derived on each Form) | Collapse bounds the interval |
| Standing-wave axiom | JUST IS candidate (axiom; "which we can prove with geometry") | Granularity (insight 5) |
| s = ħ | OBSERVATION (anchor, registry 3.1) | Granularity's unit |
| K-F.1, G_F | DERIVABLE (trip domain) or OBSERVATION decides | Granularity |
| P6 drive | DERIVABLE candidate (an overlap, insight 8, HINT) | Collapse/overlap: not shown |
| COL F-1, F-4, F-5 | NOT FIXED | the Collapse's (workings out of scope) |
| MX-P05 | IMPORT; clock half DERIVABLE (a2) | — |
| MX-P06 | DERIVABLE candidate (a3, the whole's clock; the author's hint of 30 Nov) | Collapse: the parts of a whole at one place |
| DT-5 | DERIVABLE (a3) | — |
| MX-P03/P04 | DERIVABLE candidate (the Collapse's odds, `wf-born-rule` C1, C2) | Collapse |
| AS-P11, MX-P07/P08 | UNTRACED assignments (IMPORT candidates: the strangeness and bottomness classification) | not shown |
| Anchors; windows | OBSERVATION; windows IMPORT | — |
| SPEED-C | OBSERVATION decides (HINT) | — |
| C | JUST IS (registry 3.2) | — |
| Curvature by the rest-energy equivalent | HINT (Part I's premise) | — |

Unreviewed laws and imports the page rests on: the variation of an action as physics (IMPORT); MX-P05 (IMPORT); MX-P06 (UNTRACED); P1–P3 (UNTRACED); DT-5 (UNTRACED); MX-P03/P04 (UNTRACED, only for event numbers).

## Candidate insights (BUILD_COMMON_v2 addition 2)

1. **The free evolution of the quadratures of every solution** (z_n(τ) = z_n e^{−iω_nτ}) is missing on K_F (c1 (iii)) and stated nowhere for the quadratic class; one statement at `object-geometry` (beside `phase_evolution_keeps_summable_totals`) would close it for every space. Candidate. Settles: OPEN_PROOFS row c1 (iii).
2. **No least positive action is a property of every quadratic Form**, not of K_F: `object-geometry` 3.6 lists `amplitude_symmetry` (public v1.2.0) as general; `amplitude_scaling` and `no_least_action` may be its instances (not compared). Candidate. Settles: fewer proofs (re-point, a6).
3. **Which cycle the axiom compares is one Granularity premise for five spaces** (K_C, K_F, K_I, K_G, K_E: register ADMISSION-5, TRIP-DOMAIN). Candidate (from one object: Granularity). Settles: OPEN_PROOFS row n1.
4. **The carried store's clock (MX-P06) is one premise for the whole flavour series** (`pattern-flavour`, `attr-mixing`, `quark-up`, the neutrino documents); the author's hint (30 November 2026: every part of a particle's standing wave runs on the same clock, being at the same location in M3,1) points to a Geometry result (a3, WHOLE-CLOCK) with a2. Candidate. Settles: rows a3, a2, and with them c5, the converse, F.CLOCK.timelike.
5. **The converse of `carried_flavour_clock`** is one substitution into `momentum_hamiltonian`. Candidate ONE-LINE. Settles: its row.
6. **f3 on the interval with values in any V** (product-to-sum) would serve K_Q's interval too. Candidate. Settles: f3 for both spaces.
7. **Flavour is not among the totals a collapse keeps** (SPEC R2): a Collapse property (registry 2.1 keeps the conserved totals; FL4 observed). Candidate (Collapse). Settles: none open here; bears on COL F-1.

## Object properties (BUILD_COMMON_v2 addition 3)

`OBJECT_PROPERTIES.json`, 19 rows: Geometry 8 (Form NOT YET UNDERSTOOD; modes, free evolution, every index DERIVED; completeness, the wave's clock, the angle/pairing NOT YET UNDERSTOOD; the constants DERIVED not fixed), Granularity 4 (the axiom and its unit JUST IS candidate; which cycle, the admission, a top frequency NOT YET UNDERSTOOD), Collapse 7 (keeps the amount JUST IS; the reading kept, intrinsic event, cutoff, neutral tag conversion NOT YET UNDERSTOOD; spectator identity and event numbers JUST IS candidates).

## Rebuild (BUILD_COMMON_v2 addition 4)

The index entry is "To be written"; the earlier pages are the published summary (carried in Section 1) and the construction page (a secondary document). Page 7.7 lists L1 to L9 and where the earlier page says more than today's Lean carriers: the reading kept when the line is flat (c2 to come), the beat of every pair m, n (f1 to come), "the wave moves on the space's own local clock" (a3), and "Lean proves … the choice [of G_F] matters" (its carrier not read by this build: for a5). Less than today's carriers: none found. Nothing published changes here.

## The checks

- `tools\check.py`: **PROBLEMS 0** (`BUILD-space-flavour_work\CHECKS_check.txt`): 40 links to public Lean at v1.2.0 and gr-site-v2.26.0, each declaration at its line and named in its row; Appendix D's 35 links at declarations; ids unique, every in-page link resolves, every required id present; no placeholder; no message number; the brief's word list: 0 failures in our sentences, 11 NOTES inside the approved summary (its word for a mode profile, "counts as one", "Count the still points": listed L6); no worked-example or toy box; 21 quotations of the author found word for word in his archives; "orthogonal" nowhere in the page; 38 Lean names at the lines the page gives (working copy, patterns root, public tag); the summary carried word for word (78 of 78 lines, the L1 phrases and the marked changes out); the three 40-digit numbers recomputed with mpmath.
- `check_words.py`: 2 in our sentences, both inside the approved summary (L6); 2 "Lean names" holding "rule", both the document id `wf-born-rule`.
- `check_numbers.py`: APPROX 1 (the summary's "≈ 1.687", listed L4, its exact value beside it); CHOICE 37, read: the Form's "one real value" (the definition of the selected Form), the summary's approved text, general relativity's "one metric" (comparison side), "three objects" (the theory's name), "two points that agree" (the pair a statement compares, every two), "one mode's clock" (naming a SPECIFIC statement); VALUE 34, read: "n = 1, 2, 3" in the summary and the figures, "m = 0"/"n = 0" inside formulas, the three 40-digit displays (an alternative Form's ratio, I-fl G1, HINT; the windows' bound, IMPORT, `pattern-flavour`'s; the SPEED-C bound), "L = 0" inside Lean statements.
- `check_L.py` (`CHECKS_L.md`): REGION 1 (the no-difference sentence itself, Section 6); FORMULA 53 and OTHER 75 are L_F, the interval's length, and the Lean's L; Section 6 says L_F is not the one-body L, with the no-difference sentence.
- `check_local_links.py` (`CHECKS_local_links.txt`, run after this file was written): 54 local links, 81 web links, 0 problems.
- Render: `tools\render.py`, headless Edge, 26 screenshots (`..._work\renders\`), light and dark: the top, the block on established physics, the summary, Figures 1, 2 with 3 (the summary's script draws both; the animation shows), A, B, C, 3.11, Section 5, 7.4, Appendix D. Looked at: top (light), against (light), summary (dark), fig1 (dark), fig2+3 (dark), A (light), B (dark), C (light), Section 5 (light, dark). After one fix (Section 5's table was too narrow to read: fixed column widths and short file names with the full path as a tooltip) all are readable in both themes with no overlap.

## For the author

This page is the flavour space in one place: your summary of 29 November carried word for word, with only the sentences that set the line at right angles to space and to the other spaces changed (you agreed on 6 December that we have not determined that), then every result on file at its exact strength. The short of it: every whole number of half-waves exists at every energy, each mode keeps its energy between collapses, and nothing in the wave's own motion makes energy or turning come in whole steps, so whole units on flavour come only from the standing-wave axiom, and which cycle it compares is the open question (n1). None of the space's three constants is fixed yet; the page names the three measurements that would. Nothing waits on you.

## For Codex

Nothing new from this build. The items already named: the drafts of c2, c4, f1, f2, f3 after T1; part (a) of the energy domain (the modes as a basis of the square-integrable profiles; pure mathematics).

## Tokens

As best I can tell: about 0.3 million tokens read into context (the brief, BUILD_COMMON_v2, PROOF_GATE, GR_PROMPT, THEORY_COMMON, the template, the SPEC whole, the published summary whole and parts of the construction page, parts of I-fl, the Lean statements at their lines in eleven files, the claims page's rows, FROZEN and the register searched, CENTRAL_INSIGHTS' summary and insight 5, `object-geometry`'s hand-back, tools and parts as models, the Collapse file's flavour rows, DEF F-1, twelve renders) and about 0.12 million written (the page's parts, seven tools, the two JSON files, this report). No sub-agent.

## Files

- The page: `docs\space-flavour\space-flavour.html` (built from `parts\p00_head.html` to `p12_tail.html`; `p01_style.html` and `p02a_style.html` are Document 3's, unchanged; `p04b_summary.html` is written by `tools\make_summary_part.py` from the published summary).
- `docs\space-flavour\OPEN_PROOFS.json`, `docs\space-flavour\OBJECT_PROPERTIES.json` (by `tools\make_open_proofs.py`).
- `tools\`: `build.py`, `check.py`, `render.py`, `pagetext.py` (Document 3's), `lean_rows.py` (Section 5's rows and Appendix D's list), `make_summary_part.py`, `make_open_proofs.py`, and `from_doc3\` (Document 3's tools, copied unchanged).
- `reviews\BUILD-space-flavour_work\`: `CHECKS_check.txt`, `CHECKS_words.txt`, `CHECKS_numbers.txt`, `CHECKS_L.md`, `CHECKS_local_links.txt`, `CHECKS_render.txt`, `renders\`.
