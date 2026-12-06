# BUILD-particle-muon · hand-back (build wave 7, Part VII)

**State:** DONE (first pass), Sunday 6 December 2026, started 14:06 PST, written 14:38 PST (by `date`). THEORY_COMMON read; PROOF_GATE read; GR_PROMPT.md read (the page touches general relativity in E2, the muon's own clock f/γ read by observers in motion, and in E6, equal fall, cited from Document 6). BUILD_WAVE_1_MESSAGE and BUILD_COMMON_v2 read whole; the candidate-insight sections of the wave-6 hand-backs of `particle-electron`, `pattern-flavour`, `pattern-inertia` read. The page `docs\particle-muon\particle-muon.html` is built from `parts\` by `tools\build.py`, in the article template's order (claim box C0 to C12; header; the block on established physics, E1 to E6; Sections 1 to 7, Section 7 in ten parts; Appendices A to C; five pictures, three animated). It derives nothing new and proves nothing new; every result is cited from its carrier at the carrier's strength; the muon is written as an instance of `build_particle`, with `particle-electron` cited for every statement the two share. No proof of any kind was written (the author's hold, msg_1449). `OPEN_PROOFS.json` (31 rows, 19 with a register id) and `OBJECT_PROPERTIES.json` (41 rows) written by `tools\make_json.py`. Every check run and every hit read (below); rendered in light and dark with headless Edge (28 shots) and looked at. No sub-agent; no file outside `docs\particle-muon\` changed (SPEC untouched); no `lake`, no push. NEXT: the wave pass (merge of the two JSON files; the candidate insights below); the independent review (T8).

Paths are under `TR\docs\particle-muon\` unless they start with a drive letter.

## The title, and why it is that strong

- H1: the index's title, **The muon**, kept (the author's outline of 4 December 2026, "44 - xxx reconstruction of the remaining particles in the Standard model.", a HINT).
- Working title: *The Muon as One Observed Whole on the Seven Internal Spaces: the Electron's General Statements at the Muon's Own Readings (Charge −1 and +1 on the Whole-Turn Lattice, Spin ½ on the Occupied Winding, One Rest-Energy Band, Four Spaces with No Reading); It Decays: Its Survival Is the Decay Document's Product on Its Own Clock, Its Stopped Mean, on One Share at Every Collapse and a Poisson Number of Collapses, Fixes Only the Rate of Collapses Times the Share, and Its Own Clock Runs at f/γ for Every Observer, the Storage Ring's Included (the Survival Read Through That Clock Is Owed); Its Spin Coefficient Is Read Through a QED Model; What Separates It from the Electron Is Not Yet Understood.*
- Each clause is an instance of a general statement on file: the electron's clauses as there; the product by `survival_product` (D-1); "fixes only rp" by `rate_anchor`, whose class is the Poisson instance (the check's C3), so its two conditions are in the title; f/γ by `moving_observer_reads` (public, reviewed REV-12). **Changed from the SPEC's Part F title, at the carriers' strength (rule 9, said in so many words):** the SPEC's title said "Every Observer, the Storage Ring's Included, Reads It Through the Integral of f/γ"; that reading is `collapse-decay` D-5, which is owed (the SPEC itself calls it "to derive"), so the title now says that the clock runs at f/γ (carried) and that the survival read through it is owed; and "Its Stopped Mean Fixes Only..." now carries `rate_anchor`'s conditions (THEORY_COMMON 5: a title keeps every condition of its Lean statement). Nothing carried was weakened: f/γ, the product, and rp are all stated at full strength; the change removes a claim no carrier holds yet. "Reconstructed" would claim more: `build_particle` is drafted with named gaps, and no observation reads the muon's wave on each Form.

## Each claim with its carriers

| Claim | Statement (short) | Carriers, with status |
|---|---|---|
| C0 | the muon = W substituted into `build_particle` | `build_particle` (checked draft, `build-particle-overview`, line 438, GAPs; R441); card c1 to come |
| C1 | census cells: CEN-0011, CEN-0012, 3 admitted, 4 + sector NO-READING, editions 1 to 3 | `Certifies`, `admitted_every_value`, `admitted_every_observed`, `alarm_iff` (patterns root; `pattern-overview` 3.2); 16 certificates of edition 3 (48 with the two other editions, checked identical by the build); row results `SpinCompositionEd3.r0011`, `r0012`; `pair_0011_0011` (ALARM on the IMPORT self flag, held by `pattern-charge` 3.7, nothing rests on it) |
| C2 | −1 and +1 pass; least energy ω₁s | `lattice_iff`, `electric_return` (not public); `wave_exists_iff_wholeTurn`, `wave_exists_iff_int`, `electric_energy_bound`, `least_energy_whole_closed` (PUBLIC v1.2.0); A3 item 5 (AXIOM) for μ⁻'s label; S004MEC (bound-state reduction IMPORT) for μ⁺ |
| C3 | ½ on k = 1 on the IMPORT assignment; exclusion | `spin_projection` (not public); `attr-exclusion` C3 to C5 (proved in scratch); census J label IMPORT, sources NOT-FOUND |
| C4 | one total; floors | `signed_binding`, `cap_iff_remainder`, `unit_charge_size`, `doublet_rest_size` (PUBLIC); `pattern-inertia` 2.2, 2.5; D_μ = 105.6583755 ± 0.0000023 MeV (MOHR 25; bound-state reduction IMPORT) |
| C5 | four NO-READING cells; "mu" a label | census routing; `pattern-colour` C1 (to write there); `pattern-flavour` 3.1, 3.3 |
| C6 | moment along the spin; one k; r_B, r_E | `attr-magnetism` C4, C5 (M3 to come; doublet statements proved, review pending); card c2; listing values (AGUILLARD 25 with BENNETT 06 etc.), "OBSERVED through a QED model" |
| C7 | h in one doublet; two boost actions; shares from one sign | `attr-handedness` C1, C3, C5 (proved in scratch); HAND-1 `spin_projection`; `pair_and_muon`, `no_new_anti_separator` (SPECIFIC, audited there); the four decay coefficients as constraints |
| C8 | S_n = Π(1 − p_k); outside the stable class; on the Poisson instance rp fixed by TISHCHENKO 13; totals kept; channel shares | `survival_product` (D-1, AGREE), `poisson_epochs` (instance, AGREE), `rate_anchor` (instance, AGREE AFTER CORRECTION C3), `decay_totals_of_conservation` (D-6, AGREE AFTER CORRECTION C1, C4) with `collapse_keeps_of_conservation` (reviewed), `channel_shares` (D-8, AGREE), `constant_channels` (instance); `lib-anchors` MU (λ_μ = 10¹³/21969803 s⁻¹ exactly, recomputed here at 60 digits); central insight 36 |
| C9 | own clock f/γ for every observer; own time ∫ f/γ; survival read through it owed | `moving_observer_reads` (lean-proofs gr-site-v2.26.0, Motion.lean line 592; PUBLIC; REV-12: AGREE AFTER R12-40); D-5 owed (card c4, `collapse-decay` a2, R690); `split_share_curved` (D-3, proved in scratch) for the direction of m8; `space-inertia` 3.6 (i) for γ from momentum |
| C10 | 𝒞; equal rest energies; six readings; one clock product; equal survival not yet understood | AS-E02 (`attr-antiparticle` C1); `reversal_readings` (scratch); `clocks_from_e6` (not public); the listing's ratios as constraints |
| C11 | no Form constant; TM-10 fixed, r and p free | `constants_procedure` (scratch); `rate_anchor`'s rescaling as the partner of the dichotomy (a substitution; candidate 3) |
| C12 | e, μ, τ share Q, J; separation not yet understood | card c3 (`pattern-flavour`, class now m = 0 included); III-40 (hint); `lepton_ratio`, `held_out_*`, `pion_reconstruction` (arithmetic, IMPORT relations, nothing rests on them) |
| E1 to E6 | constant chance and the weak coupling; the moving clock, the clock hypothesis, sameness; g = 2 and the computed anomaly; lepton family number; CPT; universal fall | as C8, C9, C6, C5/C8/C12, C10; E6 on Document 6, 3.5 (ii), (iv) |

## Where the page says less than a carrier, or differs from the SPEC (rule 9, in so many words)

No place where the page writes a result weaker than its carrier. Differences from the SPEC, each at the carrier's present strength:

1. **Numbering.** The SPEC's 3.11 (constants) gets the prose point 2.11; the SPEC's 2.11 (family) is the page's 2.12, carried by 3.12; the SPEC's 2.12 (what is not yet understood) is 7.3. So 2.k, 3.k, 4.k, 5.k are one point.
2. **The working title** (above): D-5 stated as owed; `rate_anchor`'s conditions in the title.
3. **`moving_observer_reads`.** The SPEC: "PROVED, REVIEW PENDING"; "f/γ is derived from A3". On file now: reviewed (REV-12: AGREE AFTER R12-40), and REV-12 names the premise under f/γ for a body in motion: the change of frame at one place (special relativity at a place, IMPORT CS-P11, reduced along one line by SR-1; register R113). The page states both: stronger in its review state, and with the premise the reviewed carrier names. This is not a weakening of any derived result: the SPEC's wording left out a premise the review found.
4. **H3 is resolved** in the draft: `rate_anchor`'s docstring and its Section 7 register now print TISHCHENKO 13 with both uncertainties (the SPEC said they lagged).
5. **Card c3's class** is now "every electric reading m (m = 0 included)" at its holder (SERIES-ALIGN-5, NE1); the page cites it so (the electron's page still writes m ≠ 0).
6. **3.4** adds `doublet_rest_size`'s instance (r ≥ √3 s C/D_μ, on SPEED-C, CAP, the spin Form, SIZE-S, the spin on its IMPORT assignment), as the electron's page does; no number printed.
7. **3.11** reads `rate_anchor`'s rescaling as the partner branch of `constants_procedure`'s dichotomy, "by substitution" (a reading, no new statement; candidate insight 3).
8. **Words.** Rossi and Hall's "at approximately 5 × 10⁸ eV/c" is written "at momenta near 5 × 10⁸ eV/C" (the approximation word and c); MeV/c → MeV/C; "stored muons" → "circulating in a storage ring"; the listing's "ρ PARAMETER" etc. → "the listing's four decay coefficients"; "mass ratio" paraphrased as the ratio of rest energies. Same content.
9. **3.6, note 2's "127 ppm"**: the page gives the ratio exactly (148/1165920705 = 126.938306666404… × 10⁻⁹, 15 digits shown) and says it is parts in 10⁹, as the database's title of the paper has it; values unaffected (DATA-2 M15).
10. **Message numbers** of the SPEC are not on the page (the check forbids them); the author's quotations carry their dates.
11. **Worked examples** not shown: c1's substitution, the ring comparison (2.1969803 × 29.327), the Decay page's cosmic-ray survival, III-leptons' μ⁺ → e⁺γ targets, SPEED-3's muon size and the two floors at D_μ. λ_μ is printed as an anchor's value (as `lib-anchors` MU holds it), not as a worked example.
12. **Not printed, by the SPEC's own a1:** the lepton-family-labelled limits (the extracted text offsets columns; read at the PDF).

## The owed items, each with its holder (`OPEN_PROOFS.json`, 31 rows, ids PMU01 to PMU31)

This page: PMU01 c1 `muon_instance` (after `build_particle`; a worked example: the author's yes by name); PMU08 c2 `muon_spin_coefficient` (after `attr-magnetism`'s P8; the same statement as the electron's c2); PMU07, PMU18, PMU29, PMU30 the sources and data (a1, a2); PMU31 the physics derivations. Held elsewhere: `build_particle` and its gaps (R441), X-g (R436), select_form and the admission on five spaces (R102, R045), EX-P05 to P07 (R431, R556), P8 (R107), D-1/D-8 (R255), D-6 (R132), the Poisson instance and `rate_anchor` (R691), the share the same at every collapse (ALARM 2, X-14, R072), the epochs (R083), D-5 (R690), SR-1 at a place (R113), m8 (none), R-PROBE (R710), the store allocation (R442), the physical reversal reading (R460), equal survival, AS-P03 to P09 and P14, c3 (`pattern-flavour`), A7 (R668), the freezes of `constants_procedure` and `reversal_readings`, TRIP-PHASE (R426), `pattern-colour`'s C1.

## Every premise the page uses, labelled (the author's request of 6 December: none leaves out the Granularity and the Collapse)

| Premise | Kind | Could Granularity or the Collapse carry it? |
|---|---|---|
| A2, one space per attribute | JUST IS (registry 1.0 to 1.7) | The Collapse: registry 2.2 ("no finer than an internal space") makes the basis physics |
| The standing-wave axiom's whole-turn clause; C-LIFT | JUST IS candidate (AXIOM) | Granularity (its test, central insight 5) |
| TRIP-PHASE | DERIVABLE (UNTRACED, R426) | Granularity with the Geometry's turn |
| A3.1, A3.2, A3.4, A3 item 5 | JUST IS candidates (AXIOM) | The Collapse obeys them (registry 2.1) |
| s = ħ (AN-1); the unit of charge (AN-8) | OBSERVATION (anchors) | Granularity holds s = ħ (registry 3.1) |
| C (AN-2) | JUST IS (registry 3.2) | No |
| Census rows and labels; correction 11 | OBSERVATION; classifications IMPORT; decided on file | No |
| Electric P1 to P6; P5 | DERIVABLE candidate (UNTRACED) | Granularity (the least return) with the Geometry's Form |
| The bound-state reductions (D_μ, λ, S004MEC) and the ring's reduction | IMPORT | No (a QED model on the comparison side) |
| Spin A1 to A3, M1 | DERIVABLE candidate (UNTRACED) | Granularity (the closing on the spin Form) |
| The muon's J = ½ | IMPORT (an assignment) | No; an observation at its source decides |
| EX-P05 to EX-P07 | DERIVABLE (UNTRACED) | Granularity (G18, joint waves of copies); EX-P06 the Collapse (pairs made by different sources) |
| I-store, CAP, SIZE-S | DERIVABLE (UNTRACED) | Granularity (floors); the Collapse (which modes a whole holds, C30) |
| SPEED-C | HINT | No route on file |
| P7, P8 | DERIVABLE candidates (UNTRACED) | Granularity: what turns a packet's axes (G36) |
| The change of frame at one place (inside f/γ's reading, MG-P3) | IMPORT reduced along one line (R113) | No route through either; the Geometry's change of observers (Y44) |
| S₀ = 1, the conditional loss, the own time as an integral, U* | DEFINITION | — |
| One share at every collapse | DERIVABLE or JUST IS candidate (UNTRACED; ALARM 2, X-14 with the author) | The Collapse (the form of its outcome, N5, C35) |
| A Poisson number of collapses | JUST IS candidate (UNTRACED), said why: it is how the Collapse's opportunities fall in own time | The Collapse (C60) |
| The epochs per space (TM-5, TM-12) | DERIVABLE (NOT FIXED) or OBSERVATION | The Collapse with Granularity's least step (registry 2.2; C60) |
| ROLLS-OCCUR at the parent's wave | JUST IS candidate (registry 2.1) | The Collapse (C03) |
| DAUGHTER-PARTITION, DAUGHTER-READ | DERIVABLE (UNTRACED) | The Collapse (C54) |
| The odds: share of physical volume (ODDS-1, its premises) | DERIVED on UNTRACED premises | The Collapse (C11) with the Geometry's curvature |
| The sameness of the share in a ring and a target | not assumed (m8) | The Collapse's odds at the place (C11, Y63) |
| TISHCHENKO 13's mean; the ring's and the cosmic rays' digits | IMPORT (registrations OBSERVED) | No |
| IP3 (γ from momentum) | three parts labelled at `space-inertia` 3.6 | Momentum from the Collapse and Granularity (MOMENTUM-1) |
| AS-P03 to P09, AS-P14 | DERIVABLE (UNTRACED) | The Geometry of each space |
| G4 | HINT | The Geometry |
| μ⁺ is the 𝒞-image of μ⁻; one node for both signs | OBSERVATION decides (UNTRACED); IMPORT | No |
| An assignment of flavour modes; the lepton-ratio relation | IMPORT | No |
| The premises of E1 to E6 | IMPORT (comparison only) | — |

Unreviewed laws and imports the page rests on: none carries a result; named as IMPORT on the page: the bound-state reductions of D_μ, λ and S004MEC; the ring's reduction (g − 2)/2 = R/(λ − R); special relativity at one place (under f/γ, reduced along one line); the one listing node for both signs (CPT pairing); TISHCHENKO 13's evaluated mean; the transcribed ring and cosmic-ray digits; the assignment of J; lepton family number; the (V − A) predictions; the T and P invariance comment. UNTRACED: TRIP-PHASE, P1 to P6, spin A1 to A3, M1, EX-P05 to P07, I-store, CAP, SIZE-S, P7, P8, A-1e, L-1e, one share at every collapse, the Poisson number, ROLLS-OCCUR's formal reading, DAUGHTER-PARTITION, DAUGHTER-READ, the chance premises, AS-P03 to P09, AS-P14, the antimuon's identification. Law list on the page (7.5).

## The audit of this page's own Lean (BUILD_COMMON_v2 item 1; by reading, no build)

| Statement held for the muon (or naming it) | Verdict |
|---|---|
| `r0011_*`, `r0012_*` of edition 3 (16) | ON CHAIN (C1; general form on file) |
| the same 16 in editions 1 and 2 (32) | DUPLICATE |
| `SpinCompositionEd3.r0011`, `r0012` | DUPLICATE (they repeat the spin and sector certificates with the rows' own labels; held by `quark-attributes`) |
| `pair_0011_0011` | SPECIFIC (one row, IMPORT self flag; general form: the pair statement over every row, `pattern-charge` 3.7; nothing rests on it) |
| `pair_and_muon`, `no_new_anti_separator` | SPECIFIC (two named transitions; audited at `attr-handedness`, `unify-weak`; no claim here needs them) |
| `poisson_epochs`, `rate_anchor` | ON CHAIN (C8, C11; INSTANCES of `survival_product` with `poisson_clock` by the check's verdict; held by `collapse-decay`) |
| `constant_channels` | UNUSED (constant-share instance; the channels are constraints) |
| `row_counts` | UNUSED (SPECIFIC check of data) |
| `lepton_ratio`, `held_out_values`, `held_out_roots` | UNUSED (arithmetic/algebra of an IMPORT relation) |
| `pion_reconstruction` | UNUSED (the pion's arithmetic, on D_μ = 105.6583745, not the listing's) |

Numbers: 61 statements; ON CHAIN 18, STEP 0, DUPLICATE 34, SPECIFIC 3, UNUSED 6. Drift found by the build: the patterns root's `lepton_ratio` and `held_out_values` differ from the public v1.2.0 statements (the page links the public ones; nothing rests on either). The general statements called (`survival_product`, `channel_shares`, `decay_totals_of_conservation`, `moving_observer_reads`, the census statement, the images, the rest-energy statements, the overview's cards) are audited by their holders. Nothing removed.

## Candidate insights (BUILD_COMMON_v2 item 2)

1. **D-5 may need no proof of its own (G2).** With the own-clock survival S(u) of D-1 defined on the parent's epochs, and τ(t) = ∫ f/γ defined along the path, "the observer reads S(τ(t))" is S composed with a definition, and f/γ is `moving_observer_reads`; "each share taken at the place of its collapse" is already D-1's history-dependent p_k. So D-5 is likely ONE-LINE (a substitution), as `collapse-decay`'s own SPEC suspects. It is the one card under the muon's ring and cosmic-ray readings, the tau's in-flight means (`lib-anchors` TAU) and every in-flight lifetime. Status: candidate (by reading). Rows PMU15, R690.
2. **D-5 rests on central insight 11's owed a3.** The epochs of the muon's decay are collapses on its internal spaces; converting them with f/γ needs each internal space's clock to be the body's (Y16, DT-5, R097, UNTRACED on six spaces). So a3 is a step missing under D-5 as well as under the clocks of the internal spaces. Status: candidate. Rows PMU15; R097.
3. **"The lifetime fixes only rp" is an instance of `constants_procedure`.** `rate_anchor`'s second conjunct, (rs)(p/s) = rp, is exactly the partner that `constants_procedure`'s dichotomy asks for, so the conjunct may become ONE-LINE in the minimum-chain audit, leaving `rate_anchor` as the integral alone. Status: candidate (pure mathematics, by reading). Rows PMU10; R691.
4. **Equal survival of partners is the one missing step under every pooled lifetime on file.** The muon's census mean, the tau's 19 readings and the W's node pool both signs and so rest on the CPT pairing (`lib-anchors` U3's reading); deriving equal survival (AS §10; C32) would let pooled means anchor, and its absence is why TM-10 uses μ⁺ alone. Status: candidate (a property of the Collapse). Rows PMU22, `particle-electron` PEL20, `lib-anchors` TAU.
5. **Card c1 adds no statement; c2 is one statement for both leptons.** As the electron's candidate 1: the muon's c1 is the electron's substitution with q, j, a band and two calls; the two c2 cards are one general statement (the SPEC says "two instances, one statement"). Both cards are candidates for the worked-example list (c1) and for one card at `attr-magnetism` (c2). Status: candidate. Rows PMU01, PMU08; PEL01, PEL10.
6. **Already on file, cited, not new:** central insights 4 (higher curvature, likelier collapse: the direction of m8), 5 (whole turns), 6 (the Collapse), 10 (one whole: X-g), 11 (the body's clock: f/γ), 13 (no Form selected by targets), 36 (lifetimes fix rp only: TM-10), 37 (`build_particle` closes with insights 9, 10, 13).

## Object properties (BUILD_COMMON_v2 item 3)

`OBJECT_PROPERTIES.json`, 41 rows: Collapse 18 (workings out of scope, JUST IS; keeps every total and the daughters' totals, DERIVED; ROLLS-OCCUR, JUST IS candidate; acts at all times; per space, lifetime needs no space of its own; draws among Granularity's options; odds as share of physical volume, DERIVED on UNTRACED premises; one or several apart; the survival product, DERIVED in scratch; the share the same at every collapse, NOT YET UNDERSTOOD; the opportunity rate per space, NOT YET UNDERSTOOD with the rp part DERIVED; the Poisson number, UNTRACED, a JUST IS candidate said why; the share in motion or setting, NOT YET UNDERSTOOD; equal survival of partners; what a registration reads; rest-energy allocation; the daughters' grouping; the action a decay reads, set aside), Granularity 9, Geometry 14, each with its ledger row where one stands (field `ledger`, the electron's schema). None derives the Collapse's workings.

## Rebuilds (BUILD_COMMON_v2 item 4)

No published page of this id; no approved prose (the SPEC's search found no message naming the muon). Where the earlier pages said more or less than today's carriers (for the next edition; nothing published changes): the Attributes and Magnetism pages' rounded muon values (τ_μ ≃ 2.197 μs; g_μ/2 ≃ 1.00116592, k_μ = 1.00116592 assigned; g_μ = 2.00233184) are not carried, and the ring's value is AGUILLARD 25 combined with BENNETT 06, not the 2021 run; the Decay page's local special relativity for the ring (LT-A10) is replaced by D-5, its sameness of the decay in a ring is E2's premise, not assumed, and its "about 0.2 and 1.0 parts in a thousand" and ring comparison are a worked example to read again at the sources; WEBBER 11 as the stopped anchor is superseded by TISHCHENKO 13; III-leptons' rounded rp = 455170.22 s⁻¹, σ = 0.46 s⁻¹ give way to `lib-anchors` MU's exact value, its flight age "on the carried-clock premise" is D-5's, and its words are rewritten in today's words.

## The checks (outputs in `reviews\BUILD-particle-muon_work\`)

- `tools\build.py`: 54 declarations resolved at their lines (four roots: particle-reconstruction-lean-proofs v1.2.0, lean-proofs gr-site-v2.26.0, the patterns root, the checked drafts); the 16 certificates of edition 3 identical, line for line, in editions 1 and 2; drift: `lepton_ratio`, `held_out_values` (above).
- `tools\check.py`: **PROBLEMS 0** (`CHECKS_check.txt`): public Lean links each at a declaration line (both public repositories); index-repository links all present; 141 ids unique, every required id present (claim, header, against, contents, s1 to s7, Appendices A to C, fig1 to fig5, p2-1 to p2-12, p3-1 to p3-12, E1 to E6, card-c1 to c4, s7-1 to s7-10); E1 to E6 each with five parts, part 1 IMPORT, part 3 naming a carrier; a hypotheses table in each of 3.1 to 3.12; 0 message numbers; the brief's words 0 in our own sentences (reported apart: six "agree" inside citations of checks' verdicts).
- `tools\check_quotes.py`: 11 quotations of the author, all found in his archives; 22 quotations of files (the listing, the census, the decay draft, the handedness page, SPEED-3's README, the Magnetism page, III-leptons, the SPEC), all found (`CHECKS_quotes.txt`).
- `project\tools\check_words.py` on the page and the two JSON files: page 0, `OPEN_PROOFS.json` 0; `OBJECT_PROPERTIES.json` 42, all the field name `ledger` and its description (the electron's schema, kept for the merge).
- `project\tools\check_numbers.py`: APPROX 0, CHOICE 27, VALUE 134; every hit read. CHOICE: "one place" (the change of frame at one place, a premise's name; the whole at one place in M3,1), "one clock product" (produced by the mathematics), "one metric" (general relativity's premise on the comparison side), "nine internal dimensions" (the approved line), "two clock dials", "Three points" (drawings), "one point" (numbering), "two members" (inside a statement general in J, e, a). VALUE: observations and anchors at full precision, numbers the mathematics produces (n = 1, k = 1, p_k = 0), the earlier pages' rounded values named as not carried, Appendix C's Lean text, an axis tick. None picks a case for a general statement.
- `project\tools\check_L.py`: REGION 1 (Section 6's sentence beside the no-difference text); FORMULA 9 and OTHER 9: L_Q in `electric_energy_bound` and `unit_charge_size`, A-1e and L-1e, the initial "L." of Lederman, `E →L[ℝ] ℝ` in `moving_observer_reads`; Section 6 says this L is L_Q, not the L of the relativity documents, and that there is no difference between inside and outside L.
- `project\tools\check_local_links.py`: 169 local links, 78 web links, 0 problems.
- Render: `tools\render.py`, headless Edge, 14 blocks in light and dark (`renders\`). Looked at: the top (light), Pictures 1 to 5, 3.9 (dark), Section 5 (light). Fixed after looking: Picture 3's label overflowed its box (shortened, widened). Pictures 2, 3, 5 are animated (CSS; still where reduced motion is asked); headless renders show the first frame. Readable in both themes.

## For Codex (THEORY_COMMON 8; not done here)

(1) a1, data: the listing's muon rows read at its PDF (`census-ed2\raw\rpp2026-list-muon.pdf`): the family-labelled limits, the comments of the lifetime and anomaly rows. (2) a2, sources: Bailey et al. 1977 (the two ring means, γ and its reduction), Rossi and Hall 1941, the J sources the census did not reach (Garwin et al. 1957; Hughes et al. 1960), AGUILLARD 25's R and its reduction's inputs, each with every printed digit and uncertainty; QED-reduced values labelled "OBSERVED through a QED model". (3) After the author's yes by name: the floors at D_μ recomputed in exact or arbitrary precision. None touches general relativity; c2, c4 (D-5) and E2 stay with Claude.

## For the author

This page builds the muon the way the electron was built: one standing wave read on each of the seven internal spaces, with everything the two share cited from the electron's page. What is new is decay. The muon's survival is the product, collapse after collapse, of the share that keeps it whole; if that share is the same every time and the collapses come in a Poisson number, this is the exponential law, and then the stopped muon's mean life fixes only the rate of collapses times the share, never either alone. Its own clock runs at f/γ for any observer, in a storage ring or in cosmic rays; the survival read through that clock is the decay document's card D-5, still owed, and nothing assumes that the share is the same in a ring as in a stopping target. I changed the working title so that it says D-5 is owed, where the specification's title said every observer reads it: no carried result was weakened. Nothing new to ask you; your question A7 (what small is) stands as already asked. The worked examples (the ring compared with the stopped mean times γ, among others) wait for your yes by name and are not shown.

## Tokens

As best I can tell: about 290 000 tokens read into context (the brief and its additions, THEORY_COMMON, the step briefs' T7 and standing additions, PROOF_GATE, GR_PROMPT, the template, BUILD-DOC11, the SPEC whole, the electron's hand-back and its twelve parts, five pictures and tools, the three hand-backs' candidate insights, the decay SPEC's Part T and its draft at the cited lines and its check's verdict table, `lib-anchors` MU, the census rows by script, the listing's muon text at the cited lines, REV-12's lines on `moving_observer_reads`, the register, ledgers and central insights by search, the renders looked at), and about 95 000 written (twelve parts and five pictures, five adapted programs, the two JSON files, this report). No sub-agent.

## Files

- The page: `particle-muon.html` (built from `parts\p00_head.html` to `p11_tail.html` and `parts\fig_cells.html`, `fig_survival.html`, `fig_clock.html`, `fig_family.html`, `fig_bend.html`).
- `OPEN_PROOFS.json`; `OBJECT_PROPERTIES.json`.
- `tools\`: `build.py`, `check.py`, `check_quotes.py`, `render.py`, `make_json.py` (adapted), `pagetext.py` (unchanged).
- `reviews\BUILD-particle-muon_work\`: `CHECKS_check.txt`, `CHECKS_quotes.txt`, `CHECKS_words.txt`, `CHECKS_numbers.txt`, `CHECKS_L.md`, `CHECKS_local_links.txt`, `renders\`, `renders_log.txt`.
