# BUILD-particle-w · hand-back (build wave 7, Part VII)

**State:** DONE (first pass), Sunday 6 December 2026, started 14:06 PST, written 14:40 PST (by `date`). THEORY_COMMON read; PROOF_GATE read; GR_PROMPT.md read (§§1 to 4: the page touches general relativity in E2, the premise of delayed action between separated bodies, through Document 5's Theorems A and B, and in WZ-9, the fall, cited from Document 6). BUILD_WAVE_1_MESSAGE and BUILD_COMMON_v2 read whole. The page `docs\particle-w\particle-w.html` is built from `parts\` by `tools\build.py`, in the article template's order (claim box C0 to C9; header; the block on established physics, E1 to E5; Sections 1 to 7, Section 7 in ten parts; Appendices A to C; five pictures, one animated). It derives nothing new and proves nothing new; every result is cited from its carrier at the carrier's strength; the W is written as an instance of `build_particle`, and the weak mechanism stays set aside (msg_922, msg_1438): what it would say of the W is owed with its holder. No proof of any kind was written (msg_1449). `OPEN_PROOFS.json` (40 rows, 21 with a register id) and `OBJECT_PROPERTIES.json` (36 rows) written by `tools\make_json.py`. Every check run and every hit read (below); rendered in light and dark with headless Edge (28 shots) and looked at. No sub-agent; no file outside `docs\particle-w\` changed (SPEC untouched); no `lake`, no push. NEXT: the wave pass (merge of the two JSON files; the candidate insights below); the independent review (T8).

Paths are under `TR\docs\particle-w\` unless they start with a drive letter.

## The title, and why it is that strong

- H1: the index's title, **The W boson**, kept (the author's outline of 4 December 2026, "44 - xxx reconstruction of the remaining particles in the Standard model.", a HINT).
- Working title, the SPEC's Part F word for word: *The W, Observed in Two Signs, as One Instance of the One Construction: Its Listed Charges +1 and −1 Lie on the Electric Whole-Turn Lattice and Its Spin One Has Room on the Spin Space; Every Separating Option of It Keeps the Parent's Totals; Every Reading of It on File Passes Through a Named Model, and Each Sign's Rest Energy and Width Through the Pairing of the Two Signs; on Separate Free Actions No Other Pattern Gives It Its Rest Energy, and How That Rest Energy and Its Ratio to the Z's Come From Its Own Stores Is Not Yet Understood.* Each clause is an instance of a general statement on file: ±1 by `lattice_iff`, `electric_return`; spin one by `spin_projection`; the totals by `decay_totals_of_conservation` (D-6, proved in scratch, on A3 with ROLLS-OCCUR at the parent's own wave and DAUGHTER-PARTITION, both named in 3.5); "through a named model" by the census labels and the author's msg_916; "through the pairing" by the shared nodes (SERIES-ALIGN-4 U3); "no other pattern" by `zero_mixed_derivative` (public) on GEO-X-9's separate laws, a condition the title keeps; "not yet understood" by NYC-6. Still right today: no later carrier makes a clause stronger. "Reconstructed" would claim more: `build_particle` is drafted with named gaps and the W's stores are not built.

## Each claim with its carriers

| Claim | Statement (short) | Carriers, with status |
|---|---|---|
| C0 | the W = the substitution W = its observed preparations in each sign into `build_particle` | `build_particle` (checked draft of `build-particle-overview`, line 438, GAPs; R441); card c1 to come |
| C1 | census cells: admitted ⟹ every value admitted; NO-READING ⟺ []; unrouted spaces NO-READING, never alarm; instance CEN-0004, CEN-0005: 3 admitted, 4 + sector NO-READING, editions 1 to 3 | `Certifies` (DEFINITION), `admitted_every_value`, `admitted_every_observed`, `alarm_iff` (patterns root, not public); `unrouted_no_reading_of_empty`, `unrouted_no_reading` (`pattern-colour` C1, proved in scratch); 16 certificates of edition 3 (the build checks the same 16 at the same lines in editions 1 and 2) |
| C2 | q ∈ ℤ ⟺ admitted ⟺ return 1; wave ⟺ J/s ∈ ℤ; ω₁\|J_Q\| ≤ E_Q; the reflection reverses J_Q at equal E_Q; W⁺'s +1 read through A3 item 5, no test of it; W⁻'s −1 an assignment | `lattice_iff`, `electric_return` (not public); `wave_exists_iff_wholeTurn`, `wave_exists_iff_int`, `electric_energy_bound` (PUBLIC v1.2.0); `space-charge` 3.5, 3.6 |
| C3 | magnitude j admitted ⟺ 2j = l with OnWinding k l; j = 1 on k = 0 or \|k\| = 2; which sector not yet understood | `spin_projection` (not public); `pattern-spin` 2.2; `space-spin` 3.4 |
| C4 | band as one store; one binding; SA-5; zero mixed derivative on separate free actions; S_n = Π(1 − p_k); a lifetime fixes r p only; D_W at its label; r p NOT FIXED | `pattern-inertia` 2.2 (I-store UNTRACED); `signed_binding`, `zero_mixed_derivative` (PUBLIC); `survival_product`, `rate_anchor` (`collapse-decay` checked draft, proved in scratch; `rate_anchor` the Poisson instance) |
| C5 | daughters' totals = parent's in every outcome the roll allows from the parent's wave; channels closed by rest energies; channel shares' form; seven mode certificates: charge NO-READING 7, baryon admitted 3, NO-READING 4, no alarm | `collapse_keeps_of_conservation` (reviewed, not public); `decay_totals_of_conservation`, `energy_closed`, `channel_shares` (checked draft, corrections C1, C4, C8 applied); `attr-amount-of-energy` C1 (ii); `mode_S043_{1,2,5,7,8,10,12}` (tallied by the build) |
| C6 | 𝒞² = 1, Q reversed, every store kept; W⁻ as image on AS-P11 (UNTRACED); pooled nodes; m_W⁺ − m_W⁻ = −0.029 ± 0.028 GeV a constraint | `reverse` (DEFINITION), `twice`, `charge_odd`, `stores_even` (patterns root; `attr-antiparticle` C1); `pair_0004_0005` |
| C7 | reading (i) excluded where Theorem B's condition holds, on H1 (HYPOTHESIS) and U; Theorem A; X-1 met where the W has readings; on file the W carries neither the weak nuclear force nor decay | `delayed_law_breaks_energy`, `at_once_from_energy` (PUBLIC, lean-proofs gr-site-v2.26.0, reviewed REV-11); `force-carrying-excitation` 3.1 to 3.3, 3.6 (X-1, X-2 to come) |
| C8 | each constant fixed or strongly free; a reading needs a new space only where two preparations agree on every existing reading and differ in it; no W constant, no new space | `constants_procedure` (checked draft); `existing_readings_carry_iff` (`attr-standing-waves` C5, checked draft) |
| C9 | WZ-1 to WZ-9, held here | the carriers of 3.3 to 3.8; NYC-6; the census relabel table; Handedness §13 (HINT) |
| E1 to E5 | electroweak scalar; W exchange after its flight (touches GR's delayed action); V−A in the J reading; CPT pairing; the corrected combination | as C4, C7, C3, C6, C8; E2 names H1 and Einstein's entry for the clocks and rulers (GR_PROMPT §2) |

## Where the page says less than a carrier, or differs from the SPEC (rule 9, in so many words)

No place where the page writes a result weaker than its carrier. Differences from the SPEC, each at the carrier's present strength:

1. **Numbering.** The SPEC's 2.10 (what is not yet understood) is the page's 7.3; 2.1 to 2.9 and 3.1 to 3.9 are one point each, as the template asks.
2. **Momentum (the one place the page is narrower than the SPEC's words).** The SPEC (3.3, queue W4) writes the conservation of J as "a citation of the derivation on file, momentum, linear and angular, DERIVED from the Collapse and Granularity, held by `momentum` (… MOMENTUM-1's `one_condition`: the centre of energy kept ⟺ the moment about every origin zero)". The carrier, `momentum`'s SPEC, holds the linear part as derived (MOMENTUM-1) and the angular statement about every origin as its 3.4, "to derive", by the same logic (msg_1095, msg_1096); `one_condition` is listed there among the instances (every shift pointing to one place), and whether the spin part is kept at a collapse is DT-17. The page states exactly that. The reason: rule 9's "never weaker, never stronger than the carrier". No premise of general relativity is assumed by this wording; nothing of the page rests on the census's J formula.
3. **D-6 and 3.7.** The SPEC cites D-6 "drafted and checked" and 3.7 as D-6 with C1 (ii); the page cites `decay_totals_of_conservation` and `energy_closed` with the check's correction C1 applied in the draft (ROLLS-OCCUR at the parent's own wave), the form under which the totals are not forced to zero. Same strength, named carriers.
4. **`pattern-colour` C1.** The SPEC names its holder; the page cites `unrouted_no_reading_of_empty` and `unrouted_no_reading`, proved in scratch there. Stronger, from the later carrier.
5. **a3, in part.** The census's own note (`measured_sources.csv`) traces the exclusion of spins 0 and 2: "this is our step from the paper's formula, not the paper's statement". The page carries that trace and keeps the step UNTRACED as physics (H-4).
6. **Spin room.** The SPEC writes "k = 2"; `spin_projection`'s OnWinding reads |k|, so the page writes |k| = 2 (the carrier's class).
7. **The Lean band** of the W's rest energy, [401774/5, 401851/5] MeV in editions 1 to 3, is printed (checked by the build); the SPEC does not print it. (A first draft of the page wrote GeV; corrected before hand-back by exact arithmetic: 80354.8 to 80370.2 MeV.)
8. **The listing's rare, charm and invisible lines and the mode certificates' listing names** are not printed: the text layer shifts the table, and a1 reads the PDF. The certificates are described by their daughters as the Lean holds them.
9. **E2** carries GR_PROMPT §2's hypothesis H1 in full, with Einstein's entry for the clocks and rulers, where the SPEC's block names Theorem B "on its hypotheses". Same strength; the hypothesis spelled out.
10. **Message numbers** of the SPEC are not on the page (the check forbids them); the author's quotations carry their dates.
11. **The line model's profile** is written Λ, not L, so that no L of the page stands for anything but L_Q (the L audit).

## The owed items, each with its holder (`OPEN_PROOFS.json`, 40 rows)

This page: PW01 c1 `w_instance` (after `build_particle`; a worked example: the author's yes by name); PW02 c2 `wz_rest_energies` (held here for the W and the Z; a stub, SPECIFIC: its general form, the rest energy of every whole from its stores, is owed); PW03 a1 (the listing on the PDF; the sign-resolved candidate data); PW40 the physics derivation beside c1 if in the minimum set. Held elsewhere: `build_particle` R441, `december` R695, X-g R436 (`particle-standing-waves`); select_form R102; the admission R045 (`object-granularity` c6); TRIP-PHASE and C-LIFT R426; electric P1 to P6; spin A1 to A3, M1; which spin sector (w2) and a J reading free of V−A; I-store; A3-M R022; D-1 R255, D-5, `rate_anchor` R691, RATE R083 (`collapse-decay`); D-6 R132, `energy_closed`, D-8 R255; ROLLS-OCCUR's formal reading R692; DAUGHTER-PARTITION R661; ODD-SHARE R693 (set aside); AS-P03 to P09; AS-P11; which reversal reading R460 (`attr-antiparticle`); equal survival of the signs; X-1 R030, X-2 R108 (`force-carrying-excitation`); weak wholes R694 (set aside); w8 (Fermi's constant: nothing on file); w4 (the production map's totals and odds); H-2 and H-4 (census tasks); `pattern-colour` C1's freeze; the freezes of `constants_procedure` and `existing_readings_carry_iff`; R-PROBE R710.

## Every premise the page uses, labelled (the author's request of 6 December: none leaves out the Granularity and the Collapse)

| Premise | Kind | Could Granularity or the Collapse carry it? |
|---|---|---|
| A2, one space per attribute | JUST IS (registry 1.0 to 1.7) | The Collapse: registry 2.2 ("no finer than an internal space") makes the basis physics |
| The standing-wave axiom, its whole-turn clause; C-LIFT | JUST IS candidate (AXIOM) | Granularity: it is Granularity's test |
| TRIP-PHASE | DERIVABLE (UNTRACED, R426) | Granularity (the trip's phase) with the Geometry's turn |
| A3.1, A3.4, A3 item 5 | JUST IS candidates (AXIOM) | The Collapse obeys them (registry 2.1); item 5 carried by `collapse_keeps_of_conservation` |
| s = ħ (AN-1) | OBSERVATION (anchor) | Granularity holds s = ħ (registry 3.1) |
| C (AN-2) | JUST IS (registry 3.2) | No |
| The census rows (OC-1), their labels | OBSERVATION; classifications IMPORT | No |
| Correction 11 (rows are constraints) | decided on file | No |
| One unseen neutral daughter; the lepton dictionary; the line model; the theory corrections; lepton universality; structure functions; the V−A polarisation; the choice of one solution | IMPORT (inside the observations' models) | No |
| The W⁻'s −1 by charge conjugation | IMPORT | The Collapse could, if the W⁻'s own daughters were read through A3 item 5 (H-2) |
| Electric P1 to P6; P5 | DERIVABLE candidate (UNTRACED) | Granularity (the least return) with the Geometry's Form |
| Spin A1 to A3, M1 | DERIVABLE candidate (UNTRACED) | Granularity (the closing on the spin Form) |
| I-store | DERIVABLE candidate (UNTRACED) | Granularity (each store's floor); the Collapse (which modes a whole holds) |
| SA-5 with A3-M | DERIVABLE (A3-M UNTRACED, R022) | The Collapse and Granularity (momentum from the filter, insight 14) |
| GEO-X-9's separate laws | as labelled at `object-geometry` 3.5 | The Geometry; no route through the Collapse on file |
| One share at every collapse; a Poisson number of collapses | DERIVABLE candidate (UNTRACED) | The Collapse (its opportunities), Granularity (the least step) |
| LT-P15, the width as survival | IMPORT | The Collapse, if the line shape were derived from D-1 with D-5 (candidate 5) |
| ROLLS-OCCUR at the parent's own wave | JUST IS candidate (registry 2.1) | The Collapse |
| DAUGHTER-PARTITION, DAUGHTER-READ | DERIVABLE or JUST IS candidate (UNTRACED) | The Collapse (its grouping of the outcome, C54) |
| AS-P03 to AS-P09 | DERIVABLE (UNTRACED) | The Geometry of each space; no route through the Collapse |
| AS-P11 | OBSERVATION decides (UNTRACED) | No |
| The pooled nodes (CPT pairing) | IMPORT | No |
| H1 (Document 5) | HYPOTHESIS | The Collapse and Granularity could say which entries hold energy (C38) |
| HOLD | HYPOTHESIS | The Collapse (the holders at each collapse) |
| U; H3 | DEFINITION; UNTRACED | No |
| C5's realized readings | DEFINITION | No |
| The premises of E1 to E5 | IMPORT (comparison only) | — |

Unreviewed laws and imports the results rest on: A3-M (3.4); ROLLS-OCCUR's formal reading and DAUGHTER-PARTITION (3.5); AS-P11 (3.6); H1 and HOLD (3.7); each Form (3.2, 3.3); the imports inside every W reading (3.1 to 3.6), named at each. Law list on the page (7.5): SA-5, A3 item 5, the electroweak theory with its scalar, the exchange premise (EP-9), Fermi's theory, the census's "conservation of J", V−A, the CPT pairing, lepton universality, the Breit–Wigner line with LT-P15. No formula of general relativity is a premise; nothing from the first paper.

## The audit of this page's own Lean (BUILD_COMMON_v2 item 1; by reading, no build)

| Statement held for the W | Verdict |
|---|---|
| `r0004_*`, `r0005_*` of edition 3 (16) | ON CHAIN (C1's instance; general form on file: `Certifies` with `admitted_every_value`, `alarm_iff`, `unrouted_no_reading`) |
| the same 16 in editions 1 and 2 (32) | DUPLICATE (same statements at the same lines) |
| `mode_S043_{1,2,5,7,8,10,12}` (7) | ON CHAIN (C5's instance: constraint checks of D-6; general form `decay_totals_of_conservation`) |
| `pair_0004_0005` | ON CHAIN (C6's instance: the pair comparison) |
| `SpinCompositionEd3.r0004`, `r0005` | UNUSED (SPECIFIC read-backs; the certificates they contain are cited directly; they assert edition 3's spin labels "OBSERVED", "source-measured", which edition 5 relabels: for the census's Lean regeneration) |
| `CompositionEd3.row0004`, `row0005` | UNUSED (SPECIFIC read-backs; their electric and sector parts repeat the certificates, their composition tests read no reading) |
| `Values.w0004`, `w0005` | STEP (definitions used inside the read-backs and the mode certificates) |

Numbers: 62 statements; ON CHAIN 24, STEP 2, DUPLICATE 32, SPECIFIC 0 (beyond the four read-backs, counted UNUSED), UNUSED 4. Held elsewhere and called are audited by their holders. Nothing removed.

## Candidate insights (BUILD_COMMON_v2 item 2)

1. **A charge read through daughters never tests A3 item 5.** The W⁺'s +1 is read through its daughters on the axiom, and the census's own charge balance reads no reading on all seven of its mode certificates; the same holds for every cell labelled "OBSERVED via daughters, on charge conservation" (247 cells, `pattern-charge`'s tally). So the axiom's tests are the directly read cells and the limit searches only, and the 247 cells are its consequences, not its tests. Status: DERIVED by reading (the census labels and the certificates) + candidate (the series-wide list). Extends `pattern-charge`'s candidate 3. Rows: PW35; R132, R661.
2. **Pooled nodes put the pairing into each sign's value.** For every particle–antiparticle pair whose two rows share one node (the W's rest energy and width; the positron on the electron's node), the pooled value cannot test the pairing; only sign-resolved nodes can (here m_W⁺ − m_W⁻; the electron's charge comparison). One census list, "pairs with a sign-resolved node", would give `attr-antiparticle` its tests in one place. Status: candidate (SERIES-ALIGN-4 U3 already decided pooled means are never anchors). Rows: PW27, PW29; R460.
3. **Card c2 is the W–Z instance of one missing general statement:** a whole's rest energy from the Granularity of its stores. It sits under w1 here, the electron's n2, the Higgs's n2, `pattern-spin`'s candidate 4 and `quark-down`'s DN-G10 (allocation, R724). If stated once in general (at `build_particle`'s export or `pattern-inertia`), c2 becomes a ONE-LINE substitution. Status: candidate. Rows: PW02, PW14; R724.
4. **Which spin sector carries a whole J is one question for every boson.** The W's and Z's J = 1 (|k| = 2 or k = 0), the gluon's, and the forward map from a spin wave to a reading free of a coupling premise are one statement about whole J on the spin space: central insight 13's forward map for spin (`pattern-spin`'s candidate 5). Status: candidate. Rows: PW12, PW13.
5. **A width is a survival reading only through LT-P15.** With central insight 36 (a lifetime fixes r p only), no resonance width on file fixes any Collapse constant unless the line shape is derived from survival: D-1 with D-5 for a parent read through its daughters' energies. One such derivation would turn the W's and Z's widths into readings of r p. Status: candidate. Rows: PW18, PW19; R083, R691.
6. **Already on file, cited, not new:** central insights 3 (at once: 3.7), 5 (whole turns: 3.2, 3.3), 6 (the Collapse: 3.5), 10 (one whole: X-g), 12 (the floor: 3.2), 13 (the Forms), 36 (r p only: 3.4), 37 (`build_particle`'s gaps: 7.1).

## Object properties (BUILD_COMMON_v2 item 3)

`OBJECT_PROPERTIES.json`, 36 rows: Collapse 16 (workings out of scope, JUST IS; keeps every total, DERIVED; ROLLS-OCCUR at the parent, JUST IS candidate; daughters sum to the parent, DERIVED in scratch; DAUGHTER-PARTITION, NOT YET UNDERSTOOD; channels closed by rest energies, DERIVED in scratch; each space separately, JUST IS; draws among Granularity's options; every change at once, DERIVED on H1; survival and r p, DERIVED in scratch; the opportunity rate per space, channel shares, equal survival of the signs, whether it emits a whole, what a registration reads, rest-energy allocation: NOT YET UNDERSTOOD), Granularity 8, Geometry 12; each with its ledger row (the field named `ledger` as in the model's JSON, for the merge). None derives the Collapse's workings.

## Rebuilds (BUILD_COMMON_v2 item 4)

No published page of this id; no approved prose (the SPEC's search: msg_916 approves a label, msg_790 a correction, msg_890 a source pass; none a page). Where the earlier sources said more or less than today's carriers (for the next edition; nothing published changes): III-68's witnesses cited as `space-charge` 3.5; III-69's two-member inequality carried by nothing; III-70's tilts retired as a force route; III-71 as `attr-mixing` f3; III-72's charge balance "OPL-0240, IMPORT" now A3 item 5, AXIOM; III-73, III-74, III-84's figures worked examples on rounded inputs, not carried; III-36 and Handedness §1 print 80.370 ± 0.019 and 2.028 ± 0.072 GeV, older single extractions, where the census prints 80.3625 ± 0.0077 and 2.14 ± 0.05 GeV (H-5, for the pages' next edition); Handedness §§13, 16, 19 carried as hints; v15's W formulas hints only (d3).

## The checks (outputs in `reviews\BUILD-particle-w_work\`)

- `tools\check.py`: **PROBLEMS 0** (`CHECKS_check.txt`): 46 public Lean links on 7 declaration lines (v1.2.0 and gr-site-v2.26.0), each at its line; 111 index-repository links to 25 files, all present; 150 ids unique, every required id present (claim, header, against, contents, s1 to s7, Appendices A to C, fig1 to fig5, p2-1 to p2-9, p3-1 to p3-9, E1 to E5, card-c1 to c3, s7-1 to s7-10, WZ-1 to WZ-9); E1 to E5 each with five parts, part 1 IMPORT, part 3 naming a carrier; a hypotheses table in each of 3.1 to 3.9; 0 message numbers; the brief's words: 0 in our own sentences. Left out and reported: the Lean's own text (Appendix C: "count" twice in `Census` names), quotations of files (q.qs: "process" in Handedness §16's "Constraint on a charged process.", "weighted" and "OUR FIT" in the listing's labels, "agent's" in the census's decision), the author's quoted words ("fields", "impossible", "late", "might"). Reported only: "agree/match/confirms" 7 (C5's "agree on every existing reading"; "match four numbers"; Appendix A's objection "confirms").
- `tools\check_quotes.py`: 22 quotations of the author, all found in his archives; 47 quotations of files (III-bosons, Handedness, the listing's text layer, census edition 5, `measured_sources.csv`, `ew_relabel.csv`, OBJECT_GEOMETRY, this SPEC), all found (`CHECKS_quotes.txt`).
- `tools\build.py` (`CHECKS_build.txt`, `census_numbers.txt`): 59 declarations resolved at their lines; the 16 certificates of edition 3 identical, line for line, in editions 1 and 2, and the band in all three; the mode tally (charge NO-READING 7; baryon admitted 3, NO-READING 4; no alarm) read from the statements; 29 census values and 19 listing values printed on the page found in the census row and the text layer; no drift between the public clone and the patterns root.
- `project\tools\check_words.py`: page 0 in our own sentences (2 in Lean names: `count`); `OPEN_PROOFS.json` 0; `OBJECT_PROPERTIES.json` 37, all the field name `ledger` and its one description (the model's schema, kept for the merge, as `particle-electron`'s).
- `project\tools\check_numbers.py`: APPROX 1, CHOICE 16, VALUE 117; every hit read. APPROX: "negligible" inside the census's quoted J premise (q.qs, IMPORT; the page's own sentence was reworded to "taken to have zero rest energy"). CHOICE: "one place" (the whole's place), "one body" (inside Theorem B's ∀-statement and the unseen-daughter hypothesis), "nine internal dimensions" (the approved line), "two centres" (the line model's constants), "one at its centre" (L = 1, produced by the mathematics), "one point" (numbering), "one of two solutions" / "one solution" (the census's premise), "one listed charge state" (a definition), "one observer" (a reading belongs to its observer), "both charges" (the source's Q). VALUE: the W's observations at full precision (instances as constraints), j = 1 and the windings as the instance, S_n = 1 and p_k = 0 (produced by the mathematics), picture ticks, Appendix C's Lean. None picks a case for a general statement.
- `project\tools\check_L.py`: REGION 1, referenced (Section 6's sentence beside the no-difference text); FORMULA 4 and OTHER 6: `electric_energy_bound`'s L = L_Q and Part I's Lean notation `→L[ℝ]`.
- `project\tools\check_local_links.py`: 171 local links, 48 web links, 0 problems.
- Render: `tools\render.py`, headless Edge, 14 blocks in light and dark (`renders\`). Looked at: the top (light), Pictures 1 to 5, 3.9 (dark), Section 5 (dark). Fixed after looking: Picture 2's labels overlapped its circles and its imbalance arrow pointed the wrong way for a lepton read against its recoil (redrawn: labels under the panels, the imbalance opposite the visible sum); Picture 4's totals row labelled Q and B. Picture 5 is animated (SMIL); headless renders show its first frame. Readable in both themes.

## For Codex (THEORY_COMMON 8; not done here)

(1) a1: the PDG 2026 W listing read on the PDF itself, every printed digit with its uncertainty and confidence level (the 28 and 15 measurements, the 13 modes, the coupling section labelled IMPORT, any sign-resolved width or W⁻ mode); the sign-resolved candidate data of UA1 and UA2 with their responses (sources and data; passes the division's test: no general relativity, nothing against textbook physics). (2) The census's next edition for H-2 and H-4 (a census task, labels only). Nothing else on this page passes the test (3.4, 3.7 and WZ-3 to WZ-5 go against textbook physics).

## For the author

This page builds the W the way the electron was built: from what is seen, collision events with one charged lepton of known sign and missing momentum, read as one standing wave with a part on each of the seven internal spaces, with nothing proved here that a general statement already proves. Its charges +1 and −1 are whole steps and pass; its spin one has room on the spin space, and which part carries it is not yet understood; its rest energy passes as one total; four spaces give it no reading. Every reading of it passes through a model, and the page says which. On file the W carries neither your weak nuclear force (the overlap that holds a nucleus) nor decay (the Collapse on each space): it is an observed whole of its own, and what the weak mechanism would say of it waits, as you asked. Nothing new to ask you; your question A1 (which phenomenon "the weak nuclear force" names) stands as already asked, and this page stands under every answer. The worked examples (the W's numbers put into the general construction) wait for your yes by name and are not shown.

## Tokens

As best I can tell: about 260 000 tokens read into context (the brief and its additions, THEORY_COMMON, the step briefs and standing additions, PROOF_GATE, GR_PROMPT §§1 to 4, the template, BUILD-DOC11, the SPEC whole, the four hand-backs' candidate insights, the electron's hand-back, parts and tools as the model, the census rows and the Lean by script, the listing's text by search, III-bosons and Handedness by search, the carriers' statements on their pages, the register and ledgers by script, the central insights' list, the renders looked at), and about 95 000 written (twelve parts and five pictures, four adapted programs and one new one, the two JSON files, this report). No sub-agent.

## Files

- The page: `particle-w.html` (built from `parts\p00_head.html` to `p11_tail.html` and `parts\fig_*.html`).
- `OPEN_PROOFS.json`; `OBJECT_PROPERTIES.json`.
- `tools\`: `build.py`, `check.py`, `check_quotes.py`, `render.py`, `pagetext.py` (the electron's, unchanged), `make_json.py`.
- `reviews\BUILD-particle-w_work\`: `CHECKS_build.txt`, `CHECKS_check.txt`, `CHECKS_quotes.txt`, `CHECKS_words.txt`, `CHECKS_numbers.txt`, `CHECKS_L.md`, `CHECKS_local_links.txt`, `census_numbers.txt`, `renders\`.
