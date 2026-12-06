# BUILD-quark-up · hand-back

**State:** DONE (first pass), Sunday 6 December 2026, started 12:45 PST, written 13:15 PST (by `date`). THEORY_COMMON read; PROOF_GATE read; GR_PROMPT.md read (the page touches general relativity in E4, the fall, and E5, a change at once). The page `docs\quark-up\quark-up.html` is built from `parts\` by `tools\build.py`, in the article template's order (claim box C1 to C6; header; the block on established physics, E1 to E7; Sections 1 to 7; Appendices A to C). It derives nothing new and proves nothing new; every result is cited from its carrier at the carrier's strength; the up is written as an instance of `build_particle` and the series' shared statements are cited at `quark-attributes`. `OPEN_PROOFS.json` (34 rows) and `OBJECT_PROPERTIES.json` (28 rows) written. Every check run and read (below); rendered in light and dark (28 screenshots in `renders\`) and looked at. No sub-agents. NEXT: the independent review (T8); the wave pass (merge of the two JSON files; the candidate insights below).

Paths are under `TR\docs\quark-up\` unless they start with a drive letter.

## The title, and why it is that strong

- H1: the index's title, **The up quark**, kept.
- Working title, the SPEC's word for word: *The Up Quark as a Share of One Whole Standing Wave on the Seven Internal Spaces, and the Anti-Up.* Why that strong: UP-V1 (`Quarks.Up.Export.Closed.up_verdict`, PROVED, not public) constructs the up as a Fourier component of an admitted whole carrying +2/3 s* on the electric interval, its physical reading on the named Forms. "Particle", "derived value" or "observed share" would claim more: 2/3 is fixed on whole charges (SA-8), not derived; no registration reads a share inside a tagged whole (III-up D2; correction 11).

## Each claim with its carriers (claim box C1 to C6)

| Claim | Statement (short) | Carriers, with status |
|---|---|---|
| C1 | The transform reads every mode's circulation, ⟨J[w_k]⟩ = −J_k/2; modes add without cross terms; each persists in free evolution; for every finite S, every datum, every k | `signed_cosine_readout_closed`, `signed_cosine_readout_finite_energy_closed`, `modal_additivity_closed`, `modal_persistence_closed` (PROVED, PUBLIC v1.2.0); library `signed_cosine_readout` |
| C2 | Σ n\|J_n\| ≥ 1 for every nonzero whole total, equality only for one unit circle in mode 1; E_n ≥ ω_n\|J_n\|; 2/3, −1/3 fixed on whole charges by SA-8's two routes, not derived | `least_energy_whole_closed`, `mode_energy_bound_closed` (PUBLIC); `two_and_one`, `charge_at_position` (NOT PUBLIC; held at quark-attributes 3.4); SA-8 with QMC-1 |
| C3 | WholeTurn s Q ⟺ Q ∈ sℤ; wave exists ⟺ test passes; for every m, the closing in threes ⟺ 3 ∤ m; lone share ⟺ 3 ∣ m; D-SPACE and D-JOINT each stated; which m and which domain not yet understood | `wholeTurn_iff`, `wave_exists_iff_wholeTurn` (PUBLIC); `unit_ratio_turns`, `separated_electric`, `joint_support` (CONFINE-1, NOT PUBLIC); `lone_share_iff` (NOT PUBLIC, held at quark-attributes) |
| C4 | Colour band spectrum and bound; flavour transition energy (n_u − n_d)ω₁Q_F/3; no function of the whole's spin wave reads a part's spin over every subdivision; N coherent parts sum to 1/N | `twisted_return_closed`, `directional_bound_closed`, `transition_energy_closed`, `whole_wave_no_separate_up_spin`, `coherent_thirds` (PUBLIC); draft `noPartReading`, `coherent` (proved in scratch, checked AGREE) |
| C5 | One centre reading fixes one sum; the fall from Document 6 for every carrier; δa = −C²λ_G s_G ∇𝒯_ee not excluded; F_z^(n) = (J_n/J_Q)F_z, neutral 0, shares persist | `one_sum_closed` (PUBLIC); Document 6, 3.5 (ii) and (iv) (`force_on_every_carrier`, `free_path`); `tidal_release_closed`, `force_split`, `neutral`, `share_persistence` (NOT PUBLIC) |
| C6 | 𝒞² = 1; D reverses every circulation and keeps every energy; six readings, the physical one not yet understood | `involution`, `reversal_readings` (NOT PUBLIC), `reflection_closed` (PUBLIC); draft `reversals` (scratch, AGREE AFTER CORRECTION C3); result 9 |

Points 2.1 to 2.10 map to 3.1 to 3.10; each 3.k has a hypotheses table (Hypothesis, Label, With it, Without it).

## Where the page says less than a carrier, or differs from the SPEC (rule 9, in so many words)

Nothing proved is left out, and no result is written weaker than its carrier. Differences from the SPEC, each at the carrier's exact strength:

1. **The lone share (SPEC 2.4).** The SPEC says "A lone up share fails its own whole-turn test on the electric space". The carrier (`unit_ratio_turns`, `lone_share_iff`) holds it on D-SPACE exactly when 3 ∤ m; the page states every m, with Q-READ (m = 1) labelled UNTRACED (SA-8's F2: "this weakens nothing"). Same strength as the carrier.
2. **Spin (SPEC 2.5; the check's S1).** The public `whole_wave_no_separate_up_spin` is over every subdivision into **three** parts; the draft's `noPartReading` over every subdivision into any finite set of at least two labels. The page states each with its own class (neither narrowed nor widened).
3. **G8.** The SPEC's N = 0, S = 0, W = 27, T = 0 kept for this page (nothing written here); the check of the draft counted N = 26 general statements proved in scratch and W = 31; the page reports both and says that the batch's audit decides.
4. **The fall (SPEC 3.6).** Cited from Document 6 in place of the own-clock route, as the SPEC directs; the frozen `monopole_release_closed` and `own_clock_motion_closed` are stated on their own premises (IP3, a supplied N and h), not removed.
5. **Statements proved in scratch** (the checked draft) are cited as PROVED IN SCRATCH, CHECKED, not frozen, never as PROVED.

## The owed items, each with its holder (34 rows of OPEN_PROOFS.json)

This page: c1 to c9 (c4, c5, c6, c9 to state; c6 is proved in scratch); the pulse's validated trajectory (an open leaf); the freeze and placement of the draft's statements after the audit. Holders elsewhere: `build_particle` and X-g (`build-particle-overview` c1, R441; `particle-standing-waves`, R436); `modal_spectrum_realizable` (`space-charge` c6, R463); the colour Form and the admission on five spaces (`space-colour` c6; `object-granularity` c6); A5 (`pattern-spin`); the physical reversal reading (`attr-antiparticle`, R460); λ_G and MICROSCOPE (`space-gravitational-coupling` c4, R519, R520); the register (`lib-anchors` c1); H-ADD, DELTA-EXHAUST, ROLE-EXTENSION (R455); the general Δ inverse (R447, `quark-down` c2); OPL-0102; MOMENTUM-1 for IP3's P; R-PROBE (R456); D-SPACE or D-JOINT (R053). Register ids are in the rows.

## Every premise the page uses, labelled (the author's question of 6 December)

| Premise | Page label | Kind | Could Granularity or the Collapse carry it? |
|---|---|---|---|
| A2, one space per attribute | AXIOM (assumption) | JUST IS (registry 1.0 to 1.7) | the Collapse: registry 2.2 ("no finer than an internal space") makes the basis physics |
| The standing-wave axiom; CU-P11's clause; C-LIFT | AXIOM | JUST IS candidate | Granularity is this test (central insight 5) |
| A3.1 to A3.4; A3 item 5 | AXIOM | JUST IS candidates; item 5 carried by `collapse_keeps_of_conservation` | the Collapse obeys them (registry 2.1); A3.4's momentum: the Collapse and Granularity |
| OC-1 tags, AN-8 charges | OBSERVED | OBSERVATION | no |
| Electric P1 to P6 | UNTRACED | DERIVABLE candidate (the selector) | Granularity (the least return) with the Geometry's Form |
| Contents uud, udd; DELTA-Q | IMPORT | IMPORT; OBSERVATION for DELTA-Q's +1 | no |
| H-ADD, DELTA-EXHAUST, ROLE-EXTENSION | UNTRACED | DERIVABLE candidate | Granularity (admissible fillings): candidate |
| Q-READ (m = 1) | UNTRACED | DERIVABLE candidate | Granularity's least return on the electric Form |
| TRIP-PHASE | UNTRACED | DERIVABLE candidate | Granularity (the trips' phase) |
| D-SPACE or D-JOINT | not chosen | JUST IS candidate or OBSERVATION decides | the Collapse (registry 2.2) |
| CC-P01 to P05; flavour P1 to P6; UP-N1; spin A1 to A3, M1 | UNTRACED | DERIVABLE candidates; UP-N1 a choice | Granularity (each Form's closing): candidate |
| IP3 (P = E₀V/(C²k)) | IMPORT | IMPORT until MOMENTUM-1 | the Collapse and Granularity (momentum, MOMENTUM-1) |
| R (the path at every velocity) | HINT | DERIVABLE candidate | no route on file |
| Special relativity at a place | IMPORT, reduced | IMPORT | no |
| GP2 to GP6; the second paper's premises 2, 3, 5 | UNTRACED; HINT | DERIVABLE candidates | no route on file |
| EQP1 to EQP6; EC-canonical rate; F = −∂U | UNTRACED; IMPORT; IMPORT | DERIVABLE; IMPORT; DERIVABLE through the offset of the centre of the density | the Collapse's odds (central insight 4) for the force |
| Roster classifications; BN-E15 | IMPORT | IMPORT (comparison) | no |
| BN-P05; OPL-0102 | OBSERVED; UNTRACED | OBSERVATION; DERIVABLE candidate | the Collapse: A3 item 5 (candidate insight 1) |
| ROLLS-OCCUR at the input; OPL-0007 | JUST IS candidate; UNTRACED | JUST IS candidates | the Collapse (C03, C21) |
| G (CODATA 2022); s = ħ; CU-P02/P13 | OBSERVED; JUST IS; IMPORT | OBSERVATION; JUST IS; IMPORT | Granularity holds s = ħ (registry 3.1) |
| AS-P03 to P09; AS-P11 | UNTRACED | OBSERVATION decides | no route on file |
| Search reductions; evaluated rest energies | IMPORT | IMPORT | no |

Unreviewed laws and imports the page rests on: contents uud, udd; DELTA-Q; IP3; F = −∂U; EC-canonical; roster classifications and BN-E15; special relativity at a place (reduced); the search reductions (IMPORT); H-ADD, DELTA-EXHAUST, ROLE-EXTENSION, Q-READ, TRIP-PHASE, the Forms' premises, GP2 to GP6, EQP1 to EQP6, OPL-0102, OPL-0007, AS-P03 to P11 (UNTRACED). Law list on the page (7.5): E1 to E7's premises, F = −∇U, H-ADD, the residual relation as a check.

## The audit of the page's own Lean (by reading; no build)

Held here: the frozen up closures the page cites (81) and the checked draft's statements it cites (30). Statements held elsewhere and called (15) are not audited here.

| Verdict | Statements |
|---|---|
| ON CHAIN (46) | frozen: `modal_additivity`, `modal_persistence`, `circle_readings`, `share_family` (its first conjunct an instance), `mode_energy_bound`, `least_energy_whole`, `twisted_return`, `directional_bound`, `free_separation`, `transition_energy`, `port_transfer`, `complete_packet`, `whole_wave_no_separate_up_spin`, `standing_wave`, `own_clock`, `centre` (on IP3), `one_sum`, `tidal_reading`, `actuator_work`, `tidal_release`, `force_split`, `share_persistence`, `neutral`, `no_centre_force`, `signs`, `pulse_work`, `ce_spectator`, `baseline`, `involution`, `reversal_readings`, `spin_factor`, both `reflection_closed` (33); draft: `sameMode`, `redistribution`, `spaceTest`, `freeColour`, `noPartReading`, `coherent`, `capacity`, `countBound`, `branchTotals`, `anchorCoordinates`, `constants`, `smallest`, `calibration` (13) |
| STEP (3) | draft: `disjointMinimum` (only the deuteron instance), `freeSearch` (only inside `leeThirds`), `reverseShift` (only inside `reversed_family`) |
| DUPLICATE (19) | frozen: `signed_cosine_readout_closed` and `..._finite_energy_closed` (the library's `signed_cosine_readout` and its finite-energy goal), `monopole_release_closed` and `own_clock_motion_closed` (the fall: Document 6's `force_on_every_carrier`, `free_path`), `roster_residual` (`Roster.classified_residual`), `triality` (`net_count_integrality`), `proton_endpoint` and `antiproton_endpoint` (`Wholes.Lemma.signed_endpoint`, every sign), `full_rank` (`lib-anchors` c1) (9); draft: `placement` (`mode_floor_le_energy`), `admission` (`wave_exists_iff_wholeTurn` + CU-P11), `unitRatio` (**`unit_ratio_turns`, the same statement for every m**: the check's "widens electric_thirds" misses that `unit_ratio_turns` is already general), `jointSupport` (`joint_support`'s first clause), `flavour` (`transition_energy`), `spin` (`complete_packet`), `response` (`force_split`), `endpoint` (`signed_endpoint`), `residual` (`classified_residual`), `reversals` (`AntiParityDecide`'s four statements, K3) (10) |
| SPECIFIC (43) | frozen instances: `thirds_proton`, `proton_spectra`, `wholes_spectra`, `same_mode` (general: `sameMode`), `least_energies`, `separated_return`, `fractional_product_excluded`, `three_line`, `occupied_zero`, `example_shares`, `port_example`, `bijection_count`, `doublet`, `coherent_shares`, `turn`, `degree_three`, `coherent_thirds` (general: `coherent`), `positive_subdivisions` (general: `noPartReading`), `frequency_ratio`, `tidal_stroke`, `pulse_endpoint`, `decisive_predictions`, `line_assignment`, `self_conjugacy`, `reversed_family`, `colour_choice`; constraint checks: `multiplet`, `encounter_counts`, `capture_balances`, `branch_residual`, `comparison_residual`; widened: `capacity`, `annihilation_count` (general: draft `capacity`, `countBound`); set aside: `ce_event`, `owner_totals`; history: `torsion`, `electric_action`; verdicts `up_verdict`, `anti_up_verdict` (general: `build_particle`) (39); draft: `deltaInverse` (data fixed at the quartet; general R447), `contentInverse` (two by two; general an invertible k-by-k matrix), `registry` (central G), `upAnti` (2/3) (4) |
| UNUSED (0) | the draft's citation bundles `electric`, `minimum`, `colour`, `receiver` are not cited by the page (each repeats statements cited at their holders: DUPLICATE if audited) |

Numbers: 111 statements; ON CHAIN 46, STEP 3, DUPLICATE 19, SPECIFIC 43, UNUSED 0.

## Candidate insights

1. **OPL-0102 may be A3 item 5** (candidate). A3 item 5 (AXIOM): "Charge and the signed baryon count. The totals of the readings are kept in every collapse (C4; `collapse_keeps_of_conservation`)." OPL-0102 (UNTRACED) is BN-P05's ΔB = 0 on every admitted outcome. With ROLLS-OCCUR at the input, the first gives the second for every outcome of a collapse; what stays IMPORT is the reading of B for a whole (SIGNED-B). If so, the proton's empty endpoint set (`proton_endpoint`) rests on an AXIOM and an IMPORT reading, not on an UNTRACED extension. Would settle the OPL-0102 row; touches E7. A property of the Collapse (C02).
2. **The own-clock fall is a duplicate of Document 6** (DERIVED by reading: `monopole_release_goal` is −E₀∇ln N/(E₀/C²) = −C²∇ln N, algebra; Document 6, 3.5 (ii), carries the physics for every carrier). Card c4 shrinks to the centre response and the clock inputs (k, N, h, R-C-CLOCK); the fall needs a citation only (ONE-LINE). Would settle part of the c4 row.
3. **Two draft statements repeat library ones exactly** (DERIVED by comparing the statements): `unitRatio` = `unit_ratio_turns`; `jointSupport` = `joint_support`'s first clause. Settles the duplicates row (ALREADY).
4. **A rounded number in a frozen statement** (rule 11, a finding): `annihilation_count_goal` carries E_p = 938.2724 MeV ("implied"); the census holds 938.27208943(29) MeV and π± 139.57039(18) MeV. Recomputed in exact fractions at every corner of both uncertainties: ⌊2E_p/m_π⌋ = 13 and the even bound 12 are unchanged. With `countBound` (general, every budget) the frozen statement becomes its instance at the census values (correction C7). Settles the c6 (countBound) row's instance.
5. **Already on file, cited, not new:** central insight 10 (what a share is; X-g: sits under R-PROBE, H-ADD and the D-JOINT test here), 11 (every internal wave keeps the whole's clock: 3.1), 12 (the attribute sets a floor: `least_energy_whole` is its K_Q case), 5 (whole turns), S4 and S6.

## Object properties (OBJECT_PROPERTIES.json, 28 rows)

Collapse 12 (workings out of scope, JUST IS; keeps every total, DERIVED; ROLLS-OCCUR, JUST IS candidate; at once, AXIOM and DERIVED on H1; each space separately, JUST IS; the domain of its filter, NOT YET UNDERSTOOD; spectator identity, JUST IS candidate; a reading changes only at a collapse, DERIVED; what a tagging registers, NOT YET UNDERSTOOD; rest-amount allocation, NOT YET UNDERSTOOD; zero odds for a lone third, DERIVED on D-SPACE; signed B on every outcome, DERIVABLE candidate). Granularity 7 (whole turns, DERIVED on the axiom; s = ħ, JUST IS; the floor, DERIVED; a share closes only with its whole, DERIVED; how returns combine, NOT YET UNDERSTOOD; admission on five spaces, NOT YET UNDERSTOOD; the coefficients, NOT YET UNDERSTOOD). Geometry 9 (seven spaces, JUST IS; ρ_a, DEFINITION; the whole's clock, DERIVED; the electric Form, DERIVED on an UNTRACED selection; m and the sizes, NOT YET UNDERSTOOD; colour and flavour Forms, NOT YET UNDERSTOOD; the fall, DERIVED; the constants, DERIVED free; the reversal, DERIVED per decoder). Ledger ids are in each row.

## Rebuilds

No published page of this document. The draft page `LEAN\patterns\quarks\pages\up\` (1 December 2026, never published) is a source of hints only and holds no approved prose. Where it says more or less than today's carriers (for the next edition; nothing published changes): the fall from the own-clock route (today Document 6, for every carrier); G fixed on the torsion inverse (today CODATA 2022; history only); two words of the list of 3 December, each twice ("mass", "fit"); the antiparticle section framed as a choice among operations (today: which reading is physical is not yet understood, and not ours to choose).

## The checks (outputs in `reviews\`)

- `tools\check.py`: **PROBLEMS 0** (`CHECKS_check.txt`): 294 public Lean links (94 lines), each opening its declaration in the public clone at v1.2.0 (its HEAD); 81 index-repository links, 9 files, all present; 221 ids, unique; every required id present; E1 to E7 with five parts, part 1 IMPORT; eight worked-example blocks in form; a hypotheses table in each of 3.1 to 3.10; 0 message numbers; the brief's words: 0 in our own sentences (reported: 8 "agree"/"confirm", each a check's verdict, a route's agreement or a search's non-confirmation; 3 "constituent", all on the comparison side).
- `tools\check_quotes.py`: 9 quotations of the author, all found in his archives; 8 quotations of files, all found (`CHECKS_quotes.txt`).
- `tools\build.py`: 126 declarations resolved; every public statement and every frozen goal identical in the public clone and the patterns root (no drift).
- `project\tools\check_words.py`: 0 hits.
- `project\tools\check_numbers.py`: APPROX 0, CHOICE 38, VALUE 73; every hit read. CHOICE: "one place" of a whole (its place, not a chosen case), "the three objects" (a name), "one proton charge" (the unit of m), "four charges" and "three anchor values" (data), "one metric" (general relativity's side), "two points" (inside a ∀ statement); no chosen case in a general statement. VALUE: values the mathematics produces (J_k = 0, the equality case n = 1, |J| = 1); Q-READ's m = 1 (stated as one case of every m); OC-6's window; SA-8's anchors and H-ADD's u − d = 1; the anchors at full precision (G, h, Millikan's percentage from K-Q.6); the numbers inside the marked worked examples W1 to W5; and Appendix C (the Lean's own text, incl. the historical torsion and Millikan values of `torsion`, `electric_action`, history only).
- `project\tools\check_local_links.py`: 186 local links, 302 web links, 0 problems.
- Rendered with headless Edge, light and dark, 14 blocks each, looked at: top, the block on established physics, the five pictures, 3.3, 3.4, 3.6, Sections 4, 5, 7.2, Appendix C. Fixed after looking: Figure 3's mode labels overlapped and its caption line overflowed; Figure 4's route-B lines overflowed the box. Figure 3 is animated (SMIL); headless renders show its first frame.

## For the author

This page builds the up quark the way you set it: from the observed whole first, reading the up afterwards in the transform of the whole's wave on each internal space. On the electric space the up is a mode carrying 2/3 of the proton's charge; the same whole charge also allows halves or a single circle, and the least-energy whole is the single circle. The value 2/3 is fixed on whole charges by two routes that test each other, not derived. A lone up fails its own whole-turn test when each space is tested on its own and 3 does not divide m; which m holds, and which domain, are not yet understood. Spin belongs to the whole, the fall is Document 6's for every carrier of energy, and the anti-up has six readings, the physical one not yet understood. Eight worked-example blocks (27 instances and the two verdicts) wait for your yes by name. Your two questions stand as already asked: A7 (what small is) and A5 (the spin sixths, at `pattern-spin`).

## For Codex (the division of `CODEX_CLAUDE_DIVISION.md`)

After the freeze: the open leaf `Pilot.Leaf.MA.pulse_approx` (a validated trajectory, pure mathematics); `capacity_goal` and `annihilation_count_goal` written as instances of the draft's `capacity` and `countBound`, the latter at the census values (938.27208943(29) MeV, 139.57039(18) MeV); none touches general relativity or goes against textbook physics.

## Tokens

Roughly 290 000 tokens of context at the end of the run (the brief and its additions, THEORY_COMMON, PROOF_GATE, GR_PROMPT, the template, the SPEC, the model build's tools and hand-back, the up's eleven target files whole and its closures in part, the draft's register and check, SA-8, III-up's setup, §III-33 and Appendices C and D, the ledgers' indexes, central insights 10 to 12, the register rows found by search, the renders looked at), and about 100 000 written (twelve parts, five pictures, four adapted programs, the two JSON files, this file). No sub-agents.
