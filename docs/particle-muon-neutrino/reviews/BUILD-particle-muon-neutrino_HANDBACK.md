# BUILD-particle-muon-neutrino · hand-back (build wave 7, Part VII)

**State:** DONE (first pass), Sunday 6 December 2026, started 14:06 PST, written 14:38 to 14:45 PST (by `date`). THEORY_COMMON read; PROOF_GATE read; GR_PROMPT.md read (the page touches general relativity in E2, the clock of the phase along a path, Part I's f/γ against one metric's proper time; and in E5, equal fall, cited from Document 6). BUILD_WAVE_1_MESSAGE and BUILD_COMMON_v2 read whole. The page `docs\particle-muon-neutrino\particle-muon-neutrino.html` is built from `parts\` by `tools\build.py`, in the article template's order (claim box C0 to C12; header; the block on established physics, E1 to E5; Sections 1 to 7, Section 7 in eleven parts; Appendices A to C; six pictures, one animated). It derives nothing new and proves nothing new; every result is cited from its carrier at the carrier's strength; the muon neutrino is written as an instance of `build_particle` and of the series' statements (`particle-electron-neutrino`'s SPEC, "For the series"), proving nothing twice. No proof of any kind was written (msg_1449). `OPEN_PROOFS.json` (31 rows, 19 with a register id) and `OBJECT_PROPERTIES.json` (32 rows) written by `tools\make_json.py`. Every check run and every hit read (below); rendered in light and dark with headless Edge (30 shots) and looked at. No sub-agent; no file outside `docs\particle-muon-neutrino\` changed (SPEC untouched); no `lake`, no push. NEXT: the wave pass (merge of the two JSON files; the candidate insights below); the independent review (T8).

Paths are under `TR\docs\particle-muon-neutrino\` unless they start with a drive letter.

## The title, and why it is that strong

- H1: the index's title, **The muon neutrino**, kept.
- Working title (the SPEC's Part F, with "EN's Statements" written out as "the Neutrino Series' Shared Statements" and "EN 3.4 (ii)'s Premises" as "the Own-Clock Branch's Premises"; same claims): *The Muon Neutrino as One Observed Tag on the Seven Internal Spaces: the Neutrino Series' Shared Statements at the ν_μ Tag; a Whole Prepared Through This Tag Is Read to Change Its Reading in Flight (Disappearance, Electron and Tau Appearance), So on the Own-Clock Branch's Premises It Has Positive Rest Energy; Its One Rest-Energy Bound, a Missing-Energy Reading of the Pion at Rest, Is One Joint Constraint with the Pion's Rest Energy; No Channel on File Reads Its Charge Without Taking It; What Tells It from ν_e, ν_τ and ν̄_μ Is Not Yet Understood.*
- Why that strong: "read to change" = OBSERVED event numbers each read as a change through its expectation model (3.6); "positive rest energy" = `space-flavour` 3.11 (iii) on MX-P05 and MX-P06 (conditions of the claim), its step derived on the earlier Attributes page §3.18 (a hint until rebuilt) and owed in Lean (F.CLOCK.timelike, R499), stated on the page at exactly that strength; "a missing-energy reading" = III-53's form with the listing's evaluation (V) and definition (IMPORT); "one joint constraint" = the pion listing's own notes (Solution B chosen for a positive ν_μ square; DAUM 2019's assumed ν_μ value; ASSAMAGAN 1996's note 5); "no channel reads its charge without taking it" = 3.2 on the census inputs (S008.1, S004.1). No value of its rest energy is in the title: none is read. Nothing stronger is carried.

## Each claim with its carriers

| Claim | Statement (short) | Carriers, with status |
|---|---|---|
| C0 | the tag = W substituted into `build_particle` | `build_particle` (checked draft, GAPs; R441); card c1 to come |
| C1 | census cells: 2 admitted, 5 + sector NO-READING, editions 1 to 3 | `Certifies` (DEF), `admitted_every_value`, `admitted_every_observed`, `alarm_iff` (patterns root, not public); 16 certificates ed. 3 (checked identical in eds 1, 2); `SpinCompositionEd3.r0017/r0018`, `PairsEd3.pair_0017_0018`, `CompositionEd3.row0017/row0018` |
| C2 | 0 passes; m = 0 alone under every bound u ≤ 1; each bound through its condition/model; no channel reads ν_μ's 0 without taking it | `lattice_iff`, `electric_return`, `neutral_window`, `only_zero_under_one_step` (not public); `wave_exists_iff_wholeTurn` (PUBLIC v1.2.0); A3 item 5 (AXIOM); census CEN-0011, CEN-0033 labels |
| C3 | ½ on k = 1, an IMPORT assignment | `spin_projection` (not public) |
| C4 | E_* > 0 on the branch's premises; III-53's missing square; S066MNM a constraint; joint constraint (D_π±, d_νμ), held here | `flight_phase`, `carried_flavour_clock` (VERIFIED, PUBLIC v1.2.0); F.CLOCK.timelike owed (R499); III-53 (agreed appendix, conditionally constructed); `space-inertia` 3.6 (IP3 labelled there) |
| C5 | five NO-READING cells | census routing (DEF); `pattern-colour` C1 (to write there) |
| C6 | a changing share needs two shared lines; event numbers through models | `flavour_period_iff` (PUBLIC), `single_line_constant` (VERIFIED, PUBLIC); f1 to come (R494); `pattern-flavour` 3.9 |
| C7 | phase = dω₁∫f/γ dt on every path; ℓ/p exactly where ∫f·dr to infinity is zero at constant speed | card c2 (held by `space-flavour` c5; R468); `moving_observer_reads` (PUBLIC, lean-proofs gr-site-v2.26.0, reviewed REV-12) |
| C8 | opposite share exactly (1 − √(1 − ε²))/2 > 0; no ν_μ helicity reading; μ⁺ polarization through the transition | `attr-handedness` 3.8 (P15(c) UNTRACED); `helicity_bins`, `mirror_contrast` (not public); card c3 (C10, R579) |
| C9 | 𝒞 and six readings; sign-separated readings as constraints | AS-E02 (`attr-antiparticle` C1); `reversal_readings` (scratch, checked) |
| C10 | stability on OCCUPY; every history keeps totals; threshold (6); fall | `stable_iff_no_separating_option`, `history_total_kept` (scratch, checked); `collapse_keeps_of_conservation` (not public); III-52 (6); Document 6 3.5 (ii), (iv); card c5 (D-5, R690) |
| C11 | no Form constant fixed | `constants_procedure` (scratch, checked) |
| C12 | the tag in `charged_family`'s class at m = 0; nothing fixes or tests it there | card c4 (`pattern-flavour` c3, widened by NE1) |
| E1 to E5 | three separate lines; one metric's proper time (GR); CPT; the pion at rest; universal free fall (GR) | as C6/C4; C7; C9; C4; C10 with Document 6 |

## Where the page says less than a carrier, or differs from the SPEC (rule 9, in so many words)

No place where the page writes a result weaker than its carrier. Differences from the SPEC, each at the carrier's present strength:

1. **E_* > 0.** The SPEC writes "on EN 3.4 (ii)'s premises E_* > 0" with no state for the step; `space-flavour`'s built page (later carrier) says the step "derived in the older Attributes §3.18 (HINT until rebuilt), with no Lean statement (the claims page's F.CLOCK.timelike, BLOCKED): owed". The page states E_* > 0 on MX-P05, MX-P06 with exactly that state. Same claim, its carrier's state named; not weaker than the carrier (the register row R499 says the same).
2. **`moving_observer_reads`**: the series' SPEC says "REVIEW PENDING"; the page says reviewed (REV-12), as `attr-mixing`'s page carries it. Stronger, from the later carrier.
3. **Approved prose.** The SPEC's PORT 1 says none (it searched the author's two archives). The published Inertia patterns page (III-pat-in) carries one approved sentence on S066MNM, copied word for word by `pattern-inertia` 7.7; the page copies it (and that page's closing sentence) in Section 1, marked as approved prose. Wider, from a source the SPEC did not search.
4. **Readings added, at source:** ANDERHUB 1982 (S066MNM's row whose kinematics does not take the pion's rest energy, < 0.50 MeV, not used by the listing); MINOS's atmospheric up/down ratio 0.71 ± 0.06 (S067UDM's second row); S067DM1's normal-ordering scale factor 1.005552 (database). Wider.
5. **The pion's rest energy.** The SPEC cites D_π± "at its label" via `particle-tau` 3.9. The page prints both values on file: the listing's average 139.57039 ± 0.00017 MeV (scale factor 1.6), which S066MNM's evaluation uses, and the census cell S008M's constrained value 139.57039 ± 0.00018 MeV as printed (database 139.5703909836813 ± 0.0001820071604082601 MeV, scale factor 1.76094), which `particle-tau` 3.9 carries. A finding (candidate 3), no conflict.
6. **"Read to change."** The page follows this SPEC: OBSERVED event numbers, each read as a change through its expectation model (IMPORT). The series' shorthand "(OBSERVED for the tags)" (EN c3, `pattern-gravitational-coupling` 2.6) is not repeated; candidate 4 lists it for the pass. Not weaker than this SPEC; the carriers' conclusions (E_* > 0 on the premises) are unchanged.
7. **Pictures.** The SPEC's P1 to P5 are the page's Pictures 1, 3, 4, 5, 6 (numbered in reading order); Picture 2, the joint constraint (no numbers), is added for 3.4.
8. **Words.** The SPEC's "EN" is written "the series"; III-53's "propagation" stays only inside its quotation; the listing's node names are cited by code; "MeV/c" stays as the listing prints it (the check reports it, not fails).
9. **Message numbers** of the SPEC are not on the page (the check forbids them); the author's quotations carry their dates. The hint of 30 November ("We don't get to make this decision...") is described with its true context (a choice between two readings of the particle–partner relation) and as the series' use of it.

## The owed items, each with its holder (`OPEN_PROOFS.json`, 31 rows)

This page: PMN01 c1 `muon_neutrino_instance` (after `build_particle`; a worked example: the author's yes by name); PMN20 a1 (data); PMN21 a2 (sources); PMN22 the joint constraint (held here, a constraint; no Lean proposed). Held elsewhere: `build_particle` R441, `december` R695, X-g R436 (`build-particle-overview`, `particle-standing-waves`); F.CLOCK.timelike R499, the converse of `carried_flavour_clock` R498, c2 R468, f1 R494 (`space-flavour`); a2 joint check R500 (`attr-mixing`); WHOLE-CLOCK R097 (`object-geometry`); c3 R579 (`attr-handedness`); c4 `charged_family` (`pattern-flavour`, no register row); c5 R690 and OCCUPY R099 (`collapse-decay`); `history_total_kept` R214 (`geometry-baryon-constraints`); ν/ν̄ R580; R-PROBE R710; SR-1 for CS-P11 R113; A7 R668 (the author; `lib-anchors`); ODD-SHARE R693 (set aside); INV-STORE R504. Rows without a register id: III-53's missing square (PMN23) and III-52's threshold (PMN24) in the general case; matter along the path (PMN25); a neutral whole's magnetic response (PMN26); P15(c) (PMN27); the census correction NU1 (PMN29); MX-P03/P04 (PMN30).

## Every premise the page uses, labelled (none leaves out the Granularity and the Collapse)

| Premise | Kind | Could Granularity or the Collapse carry it? |
|---|---|---|
| A2, one space per attribute | JUST IS (registry 1.0 to 1.7) | The Collapse: registry 2.2 ("no finer than an internal space") |
| The standing-wave axiom, whole-turn clause; C-LIFT | JUST IS candidate (AXIOM) | Granularity: it is Granularity's test |
| TRIP-PHASE | DERIVABLE (UNTRACED, R426) | Granularity with the Geometry's turn |
| A3.1, A3.2, A3.4, A3 item 5 | JUST IS candidates (AXIOM) | The Collapse obeys them (registry 2.1) |
| s = ħ (AN-1); unit of charge (AN-8) | OBSERVATION (anchors) | Granularity holds s = ħ (registry 3.1) |
| C (AN-2) | JUST IS (registry 3.2) | No |
| Census rows; Q = 0 and J = ½ labels | OBSERVATION; the labels IMPORT | No |
| The tag as a pair of selections (III-47) | DEFINITION | The Collapse (what a source and a detector register), out of scope (d1) |
| Each charge bound's condition or model | IMPORT | No |
| Electric P1 to P6; spin A1 to A3, M1 | DERIVABLE (UNTRACED) | Granularity (the least return; the closing on the spin Form) |
| MX-P05 (energy half CS-P11) | IMPORT, clock half DERIVED (Part I) | No route through Granularity or the Collapse on file; SR-1 (R113) |
| MX-P06 | DERIVABLE (UNTRACED; WHOLE-CLOCK) | The Geometry (one place per whole, msg_886 a hint); the Collapse acts on the whole (C59 ONE-SUPPORT) |
| F.CLOCK.timelike | DERIVABLE (earlier page; Lean owed) | The Geometry only (the branch's clock) |
| IP3 / INV-STORE | DERIVABLE (R504) | The Collapse and Granularity (momentum, MOMENTUM-1; A3-M) |
| WHOLE-CLOCK (a3) | DERIVABLE (R097) | The Geometry |
| MX-P03, MX-P04 | DERIVABLE or JUST IS candidate (C40) | The Collapse (its odds, against the settled odds) |
| The expectation models; the three-state model; d_eff²; FELDMAN 1998 | IMPORT | No |
| μ⁺ momentum, D_μ, D_π± (Solution B a selection) | OBSERVATION (through reductions, IMPORT) | No |
| P15(c) | DERIVABLE (UNTRACED) | Granularity: what turns a moving packet's axes (G36) |
| Angular momentum kept (MOMENTUM-1) | DERIVABLE (at its holder) | The Collapse and Granularity (C16) |
| The pion's J = 0 | OBSERVATION (conditional on detailed balance) | No |
| AS-P03 to P09, AS-P14; the partner as 𝒞-image | DERIVABLE (UNTRACED); OBSERVATION decides | The Geometry of each space; no route through the Collapse |
| ROLLS-OCCUR | JUST IS candidate (registry 2.1) | The Collapse (C03) |
| OCCUPY | DERIVABLE or JUST IS candidate (UNTRACED) | The Collapse (C26, its C2) |
| III-52's free target, OP-02, RP premise 2 | conditionally constructed (agreed appendix); IMPORT beyond the clock half | The Collapse keeps the totals (C02) |
| Moment reduction; channel fractions' convention | IMPORT | No |
| Flavour modes assigned to tags | IMPORT | No |
| The premises of E1 to E5 | IMPORT (comparison only) | — |

Unreviewed laws and imports the page rests on: none carries a result; named as IMPORT on the page: the three-state mixing model and its table, d_eff² and FELDMAN's construction (inside S066MNM), the experiments' expectations (inside every "change"), special relativity at a place (inside `moving_observer_reads`, CS-P11, R113), the scattering reductions (charge, moment), the channel-fraction convention, lepton family numbers (not used), the CPT reading (comparison). UNTRACED: TRIP-PHASE, P1 to P6, spin A1 to A3 and M1, MX-P06, MX-P03/P04, P15(c), OCCUPY, AS-P03 to P09, AS-P14, the partner's identification. Law list on the page (7.5).

## The audit of this page's own Lean (BUILD_COMMON_v2 item 1; by reading, no build)

| Statement held for the tag | Verdict |
|---|---|
| `r0017_*`, `r0018_*` of edition 3 (16) | ON CHAIN (C1's instance; SPECIFIC in form, general form on file: `Certifies` with `admitted_every_value`, `alarm_iff`; none owed) |
| the same 16 in editions 1 and 2 (32) | DUPLICATE (same statements at the same lines, checked by the build) |
| `SpinCompositionEd3.r0017`, `r0018` | ON CHAIN (3.3's label in Lean; their spin and sector conjuncts call the certificates) |
| `PairsEd3.pair_0017_0018` | ON CHAIN (3.1: particle and partner, admitted, with labels) |
| `CompositionEd3.row0017`, `row0018` | ON CHAIN (3.1: a whole with no pieces; electric and sector conjuncts repeat the certificates) |

Numbers: 53 statements; ON CHAIN 21, STEP 0, DUPLICATE 32, SPECIFIC 0, UNUSED 0. Held elsewhere and called (the census statement, the images, the flavour and handedness statements, the checked drafts', Part I's) are audited by their holders; the S067 read-backs (`Pilot.R.Data`) and `F_PREP_neutrino` are `pattern-flavour`'s. Nothing removed: all to the minimum-chain audit after the hold.

## Candidate insights (BUILD_COMMON_v2 item 2)

1. **Card c1 adds no statement, for each of the three neutrino tags.** Every point is a call of a general statement held elsewhere or of the series' statements; c1 is a substitution (a worked example). ONE-LINE or the worked-example list only, as the electron's candidate 1. Status: candidate. Rows: PMN01 (and the series' c1s).
2. **A ν_μ bound free of the joint constraint is on file.** ANDERHUB 1982 (< 0.50 MeV at 90 %; the listing: its kinematics is insensitive to the pion's rest energy) bounds d_νμ with no Solution-B selection and no assumed ν_μ value; and the pionic-atom readings (LENZ 1998, which the listing says avoids the K-shell question) read D_π± with no ν_μ input. Together they would separate the joint constraint's two sides, weaker in d but not circular. Status: candidate (observations on file, through their models). Rows: PMN22, PMN20 (a1 to read ANDERHUB's units and LENZ's value on the page).
3. **Which pion value a joint constraint uses (rule 11).** S066MNM's evaluation uses the listing's average for D_π± (± 0.00017 MeV, scale factor 1.6); the census cell and `particle-tau` 3.9 carry the constrained value (± 0.00018 as printed; database ± 0.0001820071604082601, scale factor 1.76094). One decision for the series at `lib-anchors` on which evaluated value enters a constraint (extends the electron's candidate 3). Status: candidate. Rows: PMN22; `lib-anchors` c1.
4. **One label for "a reading that changes in flight".** EN's c3, `attr-handedness` C10's input, `pattern-gravitational-coupling` 2.6 write "OBSERVED for the tags"; this SPEC writes "OBSERVED event numbers, each read as a change only through its expectation model (IMPORT)". Every E_* > 0 conclusion keeps "on the branch's premises" either way; the label of the input should be one. Status: candidate (a label finding; nothing weakened). Rows: R579 (PMN11), PMN05; NE4.
5. **F.CLOCK.timelike is one owed step under E_* > 0 for all six tags** (`space-flavour` 3.11 (iii), `attr-mixing` 3.2, `attr-handedness` C10, the three neutrino pages, `pattern-gravitational-coupling` 2.6, Document-6 fall of the tags). Its content is short on file's definitions (`RegisteredTimelikeFlight.ownTime` = √(1 − V²/c²)ℓ/V → 0 as V → c), but `RegisteredTimelikeFlight` has 0 < restEnergy and V < c as fields, so E_* = 0 lies outside the structure: the step needs a class that admits V = C (or E_* = 0) to state its contrapositive. One statement closes it for every tag. Status: candidate. Rows: PMN05 (R499), PMN11 (R579).
6. **III-53's missing square and III-52's threshold are one closure statement.** Both are A3.1 and A3.4 in one observer's units with every store on its invariant (INV-STORE, R504): an encounter's energy-momentum closure, of which the decay channels' closure (`collapse-decay` D-6 with energy) is a third instance. Status: candidate (likely ONE-LINE after R504). Rows: PMN23, PMN24, PMN31.
7. **NU1 generalizes to every "OBSERVED via daughters" charge label.** Each such census label reads a relation among the channel's members and takes the others' charges at their labels; a census-wide note naming the members each label takes would make every such circularity visible at once (the ν_μ's case is the first found). Status: candidate (data). Rows: PMN29.
8. **Already on file, cited, not new:** central insights 1 (f · dr: the own time on a path), 11 (the body's clock: c2, R097), 20 (kept on every history: detection), 24 (free motion keeps every flavour circulation: the change at detection is the Collapse's or Granularity's), 25 (R-PROBE: n1), 5 (whole turns: 3.2, 3.3), 37 (build_particle's closure).

## Object properties (BUILD_COMMON_v2 item 3)

`OBJECT_PROPERTIES.json`, 32 rows: Collapse 12 (workings out of scope, JUST IS, C01; keeps every total, DERIVED, C02; ROLLS-OCCUR, JUST IS candidate, C03; kept on every history, DERIVED in scratch; stability by totals, DERIVED in scratch; OCCUPY, NOT YET UNDERSTOOD; event numbers as shares, C40; which flavour readings a collapse changes, C41; what a tagging registers, C29; ODD-SHARE, set aside, C55; angular momentum kept, C16; rest-energy allocation, C30), Granularity 7, Geometry 13, each with its ledger row where one stands (the field named `ledger` as in the model, for the merge). None derives the Collapse's workings.

## Rebuilds (BUILD_COMMON_v2 item 4)

No published page of this id. Approved prose: the published Inertia patterns page's S066MNM sentence and its closing sentence, copied word for word (Section 1), from `pattern-inertia` 7.7. Listed for the next edition (nothing published changes): Electric-Charge Patterns rows 17 and 18 (the π⁺ → μ⁺ν_μ and W balances read as the tag's charge: circular, 3.2); Gravitational-Coupling row 17's retired word; the published pattern pages' ν_μ rows stay hints or imports until derived; III-leptons' words rewritten (flight; registration), its III-47, III-52 (6), III-53 cited at their "conditionally constructed" verdicts. The SPEC itself is behind three later carriers (items 1 to 3 above).

## The checks (outputs in `reviews\BUILD-particle-muon-neutrino_work\`)

- `tools\check.py`: **PROBLEMS 0** (`CHECKS_check.txt`): 41 public Lean links (6 lines; one into lean-proofs at gr-site-v2.26.0, read by `git show`), each at a declaration of the linked name; 86 index-repository links, all present; 135 ids unique, every required id present; E1 to E5 with five parts, part 1 IMPORT, part 3 naming a carrier; a hypotheses table in each of 3.1 to 3.12; 0 message numbers; the brief's words: 0 in our own sentences (reported: "MeV/c" twice, the listing's unit).
- `tools\check_quotes.py`: 10 quotations of the author, all found in his archives; 28 quotations of files and approved prose, all found (`CHECKS_quotes.txt`).
- `tools\build.py`: 44 declarations resolved at their lines; the 16 certificates of edition 3 identical, line for line, in editions 1 and 2; drift between the public clone and the patterns root: none.
- `project\tools\check_words.py`: page 0 in our own sentences (2 in Lean names); `OPEN_PROOFS.json` 1 (the document id `wf-born-rule`); `OBJECT_PROPERTIES.json`: only the field name `ledger` (the model's schema) and its description.
- `project\tools\check_numbers.py`: APPROX 0, CHOICE 26, VALUE 193; every CHOICE read: "one place"/"one standing wave" (the whole's place), "one clock"/"one whole energy" (`pattern-flavour` 3.9's hypothesis), "one metric", "one set of values" (premises on the comparison side), "nine internal dimensions" (the approved line), "two (equally probable) solutions", "both central values", "two rows" (the listing's and census's data), "three paths" (a picture), "one point" (numbering), "three carry this point", "one listed charge state" (a definition), "one place" in a premise's name. None picks a case for a general statement. VALUE: source values at full precision and the instance readings (m = 0, k = 1).
- `project\tools\check_L.py`: REGION 1, OTHER 4, all beside the no-difference text (Section 6's entry for Mathlib's "→L[ℝ]" in `moving_observer_reads`).
- `project\tools\check_local_links.py`: 151 local links, 47 web links, 0 problems.
- Render: `tools\render.py`, headless Edge, 15 blocks in light and dark (`renders\`). Looked at: the top (light), Pictures 1 to 6 (light and dark), the others listed. Fixed after looking: Picture 2's labels overlapped its band (moved); Picture 5's formula and its open-point label crossed the curve (moved); two small label shifts in Pictures 3 and 4. Picture 3 is animated (SMIL); headless renders show its first frame. Readable in both themes.

## For Codex (THEORY_COMMON 8; not done here)

(1) a2's sources at their sources with every printed digit (ASSAMAGAN 1996, DAUM 2019's assumed ν_μ value, JECKELMANN 1994, MICHAEL 2006, AHN 2006A, ASHIE 2005, ABE 2023D, ADAMSON 2012B, AUERBACH 2001, RAFFELT 1999; ANDERHUB 1982's squared value with its unit; LENZ 1998's pion value) (sources). (2) a1's re-reading of every S066, S067, S008 value on its PDF page (data). (3) After the hold, if the audit keeps it: III-53's missing square at a parent at rest as algebra on A3.1, A3.4 and INV-STORE (pure mathematics). None touches general relativity.

## For the author

This page builds the muon neutrino the way the electron neutrino is built, and proves nothing twice: what the three neutrinos share is written once for the series. What is new at the muon tag: its charge 0 is never read without first being assumed, because every channel that reads a charge has the muon neutrino in it; wholes made with this tag are read to lose it and to turn up as electron and tau tags, so on the own-clock premises it has a positive rest energy, of no known value; and its one bound on that energy, from a pion at rest, is tied to the pion's own rest energy, which is itself read with an assumption about the muon neutrino, so the two are one joint constraint, held on this page. Its phase runs on its own clock along every path, including the paths through the Earth. Nothing new to ask you; your question A7 (what small is) stands as already asked. Three worked examples (the tag's numbers in the general construction, the pion bound's evaluation, the detection threshold on a named target) wait for your yes by name and are not shown.

## Tokens

As best I can tell: about 290 000 tokens read into context (the brief and its additions, THEORY_COMMON, the step briefs' T7 and standing additions, PROOF_GATE, GR_PROMPT, PHYSICS_RULES, the template, BUILD-DOC11, this SPEC and the series' SPEC whole, the electron's hand-back whole and seven of its parts and two tools, the candidate-insight sections of the three named hand-backs, the attr-mixing and overview hand-backs' claim tables, the census rows by script, the frozen extraction's entries and the pion listing's text by excerpt, III-47, III-52, III-53, the register, the ledgers and the central insights by script and excerpt, the Lean at its lines, the renders looked at), and about 110 000 written (eleven parts and six pictures, four adapted programs and one new one, the two JSON files, this report). No sub-agent.

## Files

- The page: `particle-muon-neutrino.html` (built from `parts\p00_head.html` to `p11_tail.html` and `parts\fig_*.html`).
- `OPEN_PROOFS.json`; `OBJECT_PROPERTIES.json`.
- `tools\`: `build.py`, `check.py`, `check_quotes.py`, `render.py`, `pagetext.py` (unchanged), `make_json.py`.
- `reviews\BUILD-particle-muon-neutrino_work\`: `CHECKS_check.txt`, `CHECKS_quotes.txt`, `CHECKS_words.txt`, `CHECKS_words_open_proofs.txt`, `CHECKS_words_object_properties.txt`, `CHECKS_numbers.txt`, `CHECKS_L.md`, `CHECKS_local_links.txt`, `CHECKS_render.txt`, `renders\`.
