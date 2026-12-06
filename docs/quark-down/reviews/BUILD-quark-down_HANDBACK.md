# BUILD-quark-down · hand-back

**State:** DONE (first pass), Sunday 6 December 2026, started 12:45 PST, written 13:20 PST (by `date`). Brief: `specs\BUILD_WAVE_1_MESSAGE.md` whole with `specs\BUILD_COMMON_v2.md`. THEORY_COMMON and the T7 brief read in the parts named; PROOF_GATE read (headings and items 0 to 9); GR_PROMPT.md read (sections 1 and 2; the page touches general relativity only through the up's rows, E6). The page `docs\quark-down\quark-down.html` is built from `parts\` by `tools\build.py`, in the article template's order (claim box C1 to C5; header; the block on established physics, E1 to E6; Sections 1 to 7; Appendices A to C). It derives nothing new and proves nothing new; no Lean opened for writing, no build, no `lake`; every result is cited from its carrier at the carrier's strength. `OPEN_PROOFS.json` (23 rows) and `OBJECT_PROPERTIES.json` (22 rows) written. All checks run and every hit read (below); rendered in light and dark (26 screenshots in `renders\`) and looked at. No sub-agents. NEXT: the independent review (T8); the wave pass (merge of the two JSON files; the candidate insights below).

Paths are under `TR\docs\quark-down\` unless they start with a drive letter.

## The title, and why it is that strong

- H1: the index's title, **The down quark**, kept.
- Working title (subtitle), the SPEC's word for word: *The Down Quark as a Share of One Whole Standing Wave on the Seven Internal Spaces, and the Antidown.* Why that strong: DN-V1 (`Quarks.Down.Export.Closed.down`, PROVED ON electric P1 to P6 and DN-P18, not public) reads −1/3 s* through the registered decoder on the mode-two component of the neutron's prepared wave; DN-V2 (`Closed.antidown`) reads +1/3 s* under S4; the other six spaces carry the up's propositions. "Particle", "derived value" or "observed share" would claim more: −1/3 is fixed on whole charges by two routes (SA-8), not derived; no registration reads a share inside a tagged whole (state box of the page).

## Each claim with its carriers (claim box C1 to C5)

| Claim | Statement (short) | Carriers, with status |
|---|---|---|
| C1 | Every finite superposition: the sine integrals return each mode's data; every circle of mode n reads its J with energy n·\|J\|; instances: thirds, halves, line read −1/3, +1/2, 0 at mode two with whole charge 0; DN-V1 | `sine_coeff` (PROVED, PUBLIC, the up's `Electric.lean` L264); `circle`, `circle_reading`, `decoder_reading`, `project_component` (PROVED, NOT PUBLIC, `Down/Electric.lean`, `Down/Export.lean`); `neutron_discriminator`, `same_whole_charge`, `share_reading`, `down` (instances, worked example W1); the up's `signed_cosine_readout`, `modal_persistence_closed` (PUBLIC) |
| C2 | Route A for all real p, n, u, d; route B at every position for all N, k, u = d + 1; the inverse only at four members (SPECIFIC); without DN_exhaust the four Δ readings do not fix q_d (two witnesses), the proton excludes both | `two_and_one`, `family_law` (PROVED, NOT PUBLIC); `delta_inverse` (SPECIFIC, PROVED ON H-ADD and DN_exhaust; beside it `Composition.real_delta_inverse`); `five_member_upper/lower/keeps_rows`, `incomplete_family`, `extensions_against_nucleon` (SPECIFIC witnesses); the general inverse: card c2 (to come); series holder `charge_at_position`; least energy: the up's `least_energy_whole_closed` (PUBLIC) |
| C3 | Every j: e^{2πij} = 1 ⟺ j ∈ ℤ; every U, D ∈ ℤ: e^{2πi(2U − D)/3} = 1 ⟺ 3 ∣ U + D; the lone down fails with the up's multiplier | `integral_turn` (= `wholeTurn_iff` at s = 1, PUBLIC), `net_turn` (NOT PUBLIC; on Q-READ, the case m = 1 of `unit_ratio_turns`); `signed_turns`, `conjugate_multiplier` (instances) |
| C4 | Every K, η, J, e: the receiver's response changes by −Keη; with H-ADD one whole unit separates down from up; no other reading on file does | `unit_step` (NOT PUBLIC; EC-canonical IMPORT); `family_law`; the up's propositions word for word |
| C5 | The reversal at every θ on all seven columns; the continued readings on complex data; DN-8; DN-V2 under S4; which reading is physical not yet understood | `signed_pair`, `both_columns`, `real_clock`, `joint_clock`, `hermitian_clock`, `reading_*`, `paired_circles`, `extra_direction`, `inverse_return` (NOT PUBLIC); `antidown` and the `antidown_reading_*` instances (W6) |

Points 2.1 to 2.10 map to 3.1 to 3.10; each 3.k has a hypotheses table (Hypothesis, Label, With it, Without it).

## Where the page says less than a carrier, or differs from the SPEC (rule 9, in so many words)

Nothing proved is left out, and no result is written weaker than its carrier. Differences from the SPEC, each at the carrier's strength:

1. **`integral_turn` and the audit.** The SPEC's 3.4 lists `integral_turn` as general; it is, and the page says so, and also that `wholeTurn_iff` (public) carries the same content for every s ≠ 0 (DUPLICATE in the Lean audit). A finding, not a weakening.
2. **DN-COVER.** The page states the result at full strength (the four Δ readings alone do not fix q_d; the two witnesses carry that as a counterexample) and says that the general counterexample over the whole class is owed with c2. Nothing is claimed for the class.
3. **E4's complete negative.** The SPEC's sentence ("the complete negative, which cancels the energy, carries the same charge") has no Lean statement on file; the page gives it from the decoder's definition (bilinear: unchanged when X and V both change sign) and says no Lean statement of it is on file. Same strength as the SPEC; the carrier named.
4. **E6.** The SPEC's row says only "four contacts, comparison only". The page states Document 5's Theorem B with its hypothesis, as GR_PROMPT.md section 2 requires, and adds one observation on file of DN-T10's kind, MICROSCOPE 2022, η(Ti, Pt) = [−1.5 ± 2.3 (stat) ± 1.5 (syst)] × 10⁻¹⁵ (OC-25, every printed digit), with "what it bounds on λ_G is not yet computed" (R520, held by `space-gravitational-coupling`). The burden stays on λ_G = 0 and on a delay.
5. **3.2.** The Lean docstring's own limit is carried: the mode-two probe separates these three spectra; separating every spectrum needs every mode (which `sine_coeff` gives).
6. **A5.** The SPEC counts A5 in its own list (b); the page asks it as "already asked, held by `pattern-spin`", as the series alignment has it.

## The owed items, each with its holder (23 rows of OPEN_PROOFS.json)

c2 the inverse for every complete family (this document; R447); c2's general counterexample (this document, derivation first); c1 GENERAL-MOVE (this document, after the up's c1); `net_turn` re-pointed (R449; `quark-attributes` c2); c3 kernel replay (held); c4 anchors (after the up's c5 and `lib-anchors` c1); c5 relabel; c6 the instance (waits on `build_particle`, R441); c7 the down's row (R461); c8 the thirds and m (R453, R454; the up's c9); H-ADD, DN_exhaust, NUCLEON-ADD from the objects (R455); the physical antidown (R460; `attr-antiparticle`); R-PROBE (named once in the up's SPEC); DN-G10 the share's rest amount; ATTACH and PERSISTENCE's last step (the Collapse); D-JOINT (`attr-standing-waves` C3); DN-7 as a force (R371); DN-G12 the flavour pairing; MICROSCOPE's bound (R520); A7; A5 (`pattern-spin`); the a9 data extracts (DN-G14).

## Every premise the page uses, labelled (the author's question of 6 December)

| Premise | Page label | Kind | Could Granularity or the Collapse carry it? |
|---|---|---|---|
| The standing-wave axiom (CU-P11's whole-turn clause); C-LIFT | AXIOM | JUST IS candidate | Granularity is this test (central insight 5) |
| A2, one space per attribute | AXIOM (an assumption) | JUST IS (registry 1.1 to 1.7) | the Collapse: registry 2.2 (no finer than a space) is where the basis becomes physics |
| A3 item 5 (charge kept); A3.1, A3.2, A3.4 | AXIOM | DERIVABLE form on file (`collapse_keeps_of_conservation`) | the Collapse obeys it (registry 2.1) |
| Registry 2.1 (odds add to one), 2.3 (action at all times) | JUST IS | JUST IS (entries 2.1, 2.3) | the Collapse |
| Census whole charges, AN-8, the Δ charges (BNC-E01) | OBSERVED | OBSERVATION | no |
| Contents uud, udd; DELTA-Q; classifications; H-DICT; the channel Δ⁻ → nπ⁻; the d/A dictionary | IMPORT | IMPORT | no |
| Electric P1 to P6 (the Form and its decoder) | UNTRACED | DERIVABLE candidate (`select_form`) | Granularity (which Forms close) with the Geometry |
| DN-P18 (the thirds preparation) | UNTRACED | OBSERVATION decides (R-PROBE) | the Collapse (what a registration reads) |
| H-ADD; DN_exhaust | UNTRACED | DERIVABLE candidate (DN_exhaust's coverage: OBSERVATION) | Granularity (the admissible fillings): candidate |
| NUCLEON-ADD | UNTRACED | DERIVABLE candidate | Granularity (admissible compositions): candidate |
| Q-READ (m = 1) | UNTRACED | DERIVABLE candidate (the electric Form's least return) | Granularity (least return) |
| Colour CC-P01 to P05; flavour P1 to P6; spin A1 to A3, M1 | UNTRACED | DERIVABLE candidates | Granularity (each space's closing) |
| GP2 to GP6; L10 | UNTRACED | DERIVABLE candidates | no route on file |
| Special relativity at a place; IP3 (display only) | IMPORT | IMPORT | no |
| EQP1 to EQP6; EC-canonical | UNTRACED; IMPORT | DERIVABLE candidate (central insight 4) | the Collapse (the offset of its odds' centre) |
| DN-P26; AS-P03 to P09, AS-P11; SIGNED-ATTRIBUTES with QUADRATIC-READOUT | UNTRACED | OBSERVATION decides among the readings | no route on file |
| x ↦ ix (the change in one distance) | HINT | the author's hint | no |
| NORM-CHARGE, EXCL, NOLOSS (proved on premises); PERSISTENCE (partly derived); ATTACH | as labelled | JUST IS candidate / DERIVABLE | the Collapse (ATTACH, PERSISTENCE's last step) |
| G as CODATA 2022; s_Q = ħ; h exact by the SI definition | OBSERVED; AXIOM | OBSERVATION; JUST IS (registry 3.1) | no |
| The historical reductions of the constants | IMPORT | IMPORT (superseded by c4) | no |

Unreviewed laws and imports the page rests on: contents uud, udd, DELTA-Q, classifications, H-DICT, EC-canonical, IP3 (display), the d/A dictionary (IMPORT); H-ADD, DN_exhaust, NUCLEON-ADD, Q-READ, electric P1 to P6, EQP1 to EQP6, DN-P26 (UNTRACED). Law list on the page (7.7): H-ADD, NUCLEON-ADD, DN_exhaust, EC-canonical, the residual (check only), CPT pairing, confinement, universality of free fall, a delayed change (comparison only), LT-J (not used). Nothing rests on the first paper.

## The audit of the page's own Lean (by reading; no build)

All 88 theorems of `LEAN\patterns\quarks\Quarks\Down\*.lean` (step modules), each with one verdict; the full table with reasons is `reviews\BUILD-quark-down_work\lean_audit.txt` (from `tools\lean_audit.py`, which checks that every theorem has exactly one verdict).

| Verdict | n | Theorems |
|---|---|---|
| ON CHAIN | 22 | family_law, circle, net_turn, two_and_one, controls_from_spacing, carried_balance, both_columns, paired_circles, signed_pair, commutes, extra_direction, real_clock, joint_clock, hermitian_clock, reading_S4, reading_real_clock, reading_joint_clock, reading_hermitian, inverse_return, neutron_fractions, allocation, unit_step |
| STEP | 16 | turn_form, exclusive_slot, project_component, circle_reading, reflected_reading, share_projection, conjugate_projection, decoder_reading, conjugate_share, share_reading, mirror_twice, column_twice, norm_mirror, imaginary_twice, reflected_index, reflected_band |
| DUPLICATE | 21 | modal_bound, sector_bound, finite_energy_bound (the up's least-energy bound); integral_turn (`wholeTurn_iff` at s = 1); persistence, reflection, pure_energy, whole_turn, energy_range, tide, receiver_signs (the up's closures word for word); coherent_thirds (the up's); nucleon_inverse (`Algebra.nucleon_inverse`, `real_nucleon_inverse`); classified (`Roster.classified_residual`); reflected_decoder (`signed_pair` at θ = 0); continuations, hermitian (the closed clock statements); edition_one, identified, freedom, necessary_row (calls of the up's constants; holder `lib-anchors` c1) |
| SPECIFIC | 25 | four_positions, family_realized, incomplete_family, five_member_upper, five_member_lower, five_member_keeps_rows, delta_inverse, extensions_against_nucleon (general form: c2); conjugate_multiplier (every j: c1); all_down_energy, signed_turns, neutron_discriminator, same_whole_charge, third_is_family_share, marked_line, degree_three, three_wholes, antidown_reading_S4, antidown_reading_real_clock, antidown_reading_joint (instances, worked examples); whole_charges, whole_charges_nucleon, all_down_channel (constraint checks); down, antidown (verdicts; general form `build_particle`, c6) |
| UNUSED | 4 | common_history, regroup (definitional identities, mentioned on the page, needed by no claim); joint_control, signed_option_control (numerical controls of DECAY-C's reading) |

## Candidate insights

1. **One observation could settle two rows** (candidate). The three neutron spectra share their whole charge but not their electric energy (by `circle`, E = n·|J| per mode: thirds 7/3, halves 3/2, the line A²/2 in ω₁s*, as the QS-13 draft's table gives them). So a reading of the electric store of a tagged whole apart from its other stores, which the SPEC names as the decider of the share's rest amount (DN-G10), would also tell which spectrum a whole holds, the reading E1 says is "none named yet". Rows: R-PROBE, DN-G10 (OPEN_PROOFS rows 14 and 15); E1's decider.
2. **OC-8 could decide η once the allocation is known** (candidate; result 9 is on file). The reversal readings split by the energy factor η: +1 for S4, Hermitian and the joint clock, −1 for x ↦ ix on the real clock with bilinear readouts. OC-8 (|q(p̄)|/E(p̄) against q(p)/E(p), 1.000000000003 ± 0.000000000016) and IN3 read the whole's rest amount; what is missing is the map from a share's electric energy to the whole's rest amount, the Collapse's allocation (C30). Rows: R460, DN-G10.
3. **H-ADD, DN_exhaust and NUCLEON-ADD are one question about Granularity** (candidate): which compositions of shares the electric space admits as wholes. A derivation of the admissible fillings would settle R455, c2's counterexample class (which extensions are admitted, not only which the proton excludes), and the coverage of a fifth Δ state. Related, on file: `quark-attributes`' candidate 1 (what a share is).
4. **Two definitions of one turn** (DERIVED by reading): `returnMultiplier J s` and `WholeTurn s Q` are the same exponential written twice; `integral_turn` repeats `wholeTurn_iff` at s = 1. One definition would remove a duplicate in every flavour that uses `returnMultiplier` (c1). Row: the c1 row.
5. **ATTACH recurs** (candidate, a property of the Collapse): the down's branch balance, the up's CE totals and the decay pages all stop at the attachment of signed pieces; one entry in the Collapse's list (C10) would serve all. Row: the ATTACH row.
6. **Already on file, cited, not new:** the proved-again closures across the flavours (the up's SPEC: down 7, strange 7, charm 8, bottom 6, top 6); central insights 3 (changes at once), 4 (force as offset), 5 (Granularity's whole turns); supporting S3, S4, S6.

## Object properties (OBJECT_PROPERTIES.json, 22 rows)

Geometry 9: the electric Form (JUST IS candidate; Y07); m and the size of the thirds (NOT YET UNDERSTOOD; Y28); the share values fixed, not derived (DERIVED as mathematics on UNTRACED premises; Y28); the marked colour line (NOT YET UNDERSTOOD; Y07); the flavour index (NOT YET UNDERSTOOD); the reversal and an extra direction (NOT YET UNDERSTOOD); the fall from the clocks (DERIVED, Document 6; Y25); λ_G (NOT YET UNDERSTOOD; Y14); a floor of distance (NOT YET UNDERSTOOD, A7). Granularity 4: closing in threes (DERIVED on the axiom and Q-READ; G14); whole turns (DERIVED; G01); the admissible fillings (NOT YET UNDERSTOOD); the least-energy whole (DERIVED). Collapse 9: keeps the charge on every branch (DERIVED on premises; C02); ATTACH and PERSISTENCE (NOT YET UNDERSTOOD; C10); odds add to one and action at all times (JUST IS 2.1, 2.3); its domain (NOT YET UNDERSTOOD; C09); what a tagging registers (C29); rest-amount allocation (C30); changes only at a collapse / the flavour pairing (C20); branch selection (out of scope by the author's word); zero odds for a lone third (DERIVED on D-SPACE; C33). The ledger ids are given as `register_id`.

## Rebuilds

No published page of this id exists (the index README: "*To be written.*"); no approved prose is on file for it (SPEC PORT 1), so nothing is copied as approved. The unpublished QS-13 draft (`LEAN\patterns\quarks\pages\down\index.html`) was read as a source of hints. Where it says more or less than today's carriers (page 7.9; for the next-version list; nothing published changes): G as 6.739e-11 ± 0.041e-11 m³/(kg s²) from the torsion reduction and s_Q from Millikan (today CODATA 2022 and s_Q = ħ); DN-T12 offered as an identification (today not an anchor, correction 11); the retired words `record`, `count`, `event horizon`, and the author's quoted words with a word for a law; a comparison of the antidown readings with general relativity's one proper-clock rate that today's SPEC does not carry. It does not state the general statements behind its instances.

## The checks (outputs in `reviews\`)

- `tools\check.py`: **PROBLEMS 0** (`CHECKS_check.txt`): public Lean links each open their declaration at v1.2.0 in the local clone; index-repository links present; 228 ids, unique; every required id present; E1 to E6 with their five parts, part 1 IMPORT; six worked-example blocks; a hypotheses table in each of 3.1 to 3.10; 0 message numbers; the brief's words: 0 in our own sentences (reported: "c²" in a² + b² = c² + d², a variable; "constituent" 4 times, all in E1 on the comparison side).
- `tools\check_quotes.py`: 11 quotations of the author, all found in his archives; 13 quotations of files, all found (`CHECKS_quotes.txt`).
- `tools\build.py`: 131 declarations (109 theorems, 22 definitions) resolved and copied; the public statements and their patterns-root copies are identical (no drift); every declaration is cited in the text.
- `project\tools\check_words.py`: 9 hits, all the Lean variable `count` inside Appendix C's copied statements of the up's `one_slot` and the down's `carried_balance` (the Lean's own text; read; nothing in our sentences).
- `project\tools\check_numbers.py`: APPROX 0, CHOICE 0, VALUE 31, every hit read: 10 inside Appendix C's Lean statements; conditions with an expression side (2u + d = 1, 5/4, 1/2 in Picture 4 and 3.3; u − d = 1); instances inside worked examples, figure captions and the readings table (m = 3/2, m = −3/2, d = −1/3, e = 1, n = 0, k = 0 to 3); Q-READ's m = 1 (a named UNTRACED premise, stated as such); h = 6.626 070 15 × 10⁻³⁴ J s (exact by definition); the draft's G value quoted in 7.9.
- `project\tools\check_local_links.py`: 147 local links, 119 web links, 0 problems.
- Rendered with headless Edge, light and dark, 13 blocks each, looked at: the top and claim box, E1 to E6, the five pictures, 3.3, 3.10, Sections 4, 5, 7.2, Appendix C. Fixed after looking: Picture 3's labels ran into each other (split into two lines); Picture 5's labels ran under the boxes and a box's text was clipped (plane moved, boxes widened). Appendix C's entry for `preparedWave` prints the three definitions that follow it in the file (`conjugate`, `downMode`, `antidownMode`), since the copy runs to the first blank line; they are the file's own text and are used on the page. Picture 3 moves (CSS rotation) and stands still under reduced motion.

## For the author

This page reads the down quark as a share of one observed whole, as the up's page does for the up. On the electric space the neutron's prepared wave of thirds reads −1/3 at mode two, while two other spectra with the same zero charge read +1/2 and 0 there. The value −1/3 is fixed on whole charges by two routes that test each other, not derived; the Δ family alone does not fix it unless its four members are the whole family, and the page shows exactly why. The down differs from the up by one whole electric unit and by nothing else on file; a lone down fails its whole turn; the antidown is given reading by reading, and which reading is physical is still open. Your two questions already asked (what small is, A7; the spin sixths, A5) are restated in 7.10. Six worked examples are marked and wait for your yes by name.

## For Codex (if the division allows it)

The a9 data item: the search coverage for a fifth Δ state, and the Δ⁻ charge, channel and spin observations at their sources, every printed digit with its uncertainty (DN-G14). Pure mathematics after the hold on proofs lifts: c2 (the inverse and, after its derivation, the counterexample). None touches general relativity or goes against textbook physics.

## Tokens

Roughly 240 000 tokens of context at the end of the run (the brief and its additions, the SPEC and the up's and the overview's SPECs, the rules and the gate's headings, the model build's tools, parts and hand-back, the 22 down Lean files read whole, the cited statements of the up and the library, QS-13's reports in part, the draft page's text, the anchors and observations rows, the register and ledger rows searched, the renders looked at), and about 80 000 written (twelve parts, five pictures, six programs, the two JSON files, this file). No sub-agents.
