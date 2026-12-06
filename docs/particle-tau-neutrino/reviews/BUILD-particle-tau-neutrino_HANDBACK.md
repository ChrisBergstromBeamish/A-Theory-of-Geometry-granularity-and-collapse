# BUILD-particle-tau-neutrino · hand-back (build wave 7, Part VII)

**State:** DONE (first pass), Sunday 6 December 2026, started 14:06 PST, written 14:41 PST (by `date`). THEORY_COMMON read; PROOF_GATE read; GR_PROMPT.md read (the page touches general relativity in E2, the clock of a carried store along a path, and in the fall line of 3.10). BUILD_WAVE_1_MESSAGE and BUILD_COMMON_v2 read whole; the SPEC whole; EN (`particle-electron-neutrino`'s SPEC) whole as the general form of the three tags. The page `docs\particle-tau-neutrino\particle-tau-neutrino.html` is built from `parts\` by `tools\build.py`, in the article template's order (claim box C0 to C12; header; the block on established physics, E1 to E4; Sections 1 to 7, Section 7 in eleven parts; Appendices A to C; five pictures, one animated). It derives nothing new and proves nothing new; every result is cited from its carrier at the carrier's strength; the tag is written as an instance of `build_particle` through EN's general form, so no statement shared with the electron and muon neutrinos is proved here. No proof of any kind was written (the author's hold). `OPEN_PROOFS.json` (27 rows, 21 with a register id) and `OBJECT_PROPERTIES.json` (30 rows) written by `tools\make_json.py`. Every check run and every hit read (below); rendered in light and dark with headless Edge (28 shots) and looked at. No sub-agent; no file outside `docs\particle-tau-neutrino\` changed (SPEC untouched); no `lake`, no push. NEXT: the wave pass (merge of the two JSON files; the candidate insights below); the independent review (T8).

Paths are under `TR\docs\particle-tau-neutrino\` unless they start with a drive letter.

## The title, and why it is that strong

- H1: the index's title, **The tau neutrino**, kept.
- Working title, the SPEC's Part F word for word: *The Tau Neutrino as One Observed Tag on the Seven Internal Spaces: EN's Statements at the ν_τ Tag; It Is Read Only at Detection, as Tau Appearance in Beams Prepared Through the Muon-Neutrino Tag, So EN 3.4 (ii)'s Positive Rest Energy Holds for Those Wholes, While No Whole Prepared Through This Tag Is Read to Change; No Channel on File Separates Its Charge from the Tau's, and Two Beam-Dump Bounds Select Its 0 Alone; Its Rest-Energy Bound and the Tau's Endpoint Readings Are One Joint Constraint; What Tells It from ν_e, ν_μ and ν̄_τ Is Not Yet Understood.* "Read only at detection": OPERA's five candidates are the only tagged ν_τ readings of a change (S067DM1). "Holds for those wholes": EN 3.4 (ii) = `space-flavour` 3.11 (iii) on MX-P05 and MX-P06 (conditions named in every sentence). "No channel separates": A3 item 5 on the listed channels. "Select its 0 alone": `only_zero_under_one_step` on DAVIDSON 1991 and BABU 1994 (reductions IMPORT). "One joint constraint": held by `particle-tau` 3.4. No rest-energy value is in the title: none is read. Nothing stronger is carried; nothing weaker is written.

## Each claim with its carriers

| Claim | Statement (short) | Carriers, with status |
|---|---|---|
| C0 | the tag = the substitution W = its preparations into `build_particle` | `build_particle` (checked draft, line 438, GAPs; R441); card c1 to come |
| C1 | census: admitted ⟹ every value admitted; NO-READING ⟺ no routed reading; instance CEN-0019, CEN-0020: 2 admitted, 5 + sector NO-READING, editions 1 to 3; pair admitted, labels IMPORT×3, NOT-GIVEN×2 | `Certifies`, `admitted_every_value`, `admitted_every_observed`, `alarm_iff` (patterns root, not public); 16 certificates (lines 799 to 806, 841 to 848, identical in editions 1 to 3, checked by the build); `PairsEd3.pair_0019_0020`, `SpinCompositionEd3.r0019/r0020`, `CompositionEd3.row0019/row0020` (not public) |
| C2 | q ∈ ℤ ⟺ admitted; window admitted ⟺ holds a step; 0 < u ≤ 1 ⟹ (|z| < u ⟺ z = 0); each channel one charge relation on A3 item 5; instance: two bounds select 0; channels read Q(τ⁻) − Q(ν_τ) only | `lattice_iff`, `electric_return`, `neutral_window`, `only_zero_under_one_step` (Images.lean 20, 28, 47, 63; not public); `collapse_keeps_of_conservation` (not public); `wave_exists_iff_wholeTurn` (PUBLIC v1.2.0) |
| C3 | j admitted ⟺ 2j ∈ ℕ on a winding; ½ an assignment | `spin_projection` (not public) |
| C4 | EN 3.4 (i) to (v); carried branch g = √(1 − V²/C²); ΔΦ_d = dω₁ℓE_*/(C²p) exactly; E_* > 0 for a changing reading (step HINT until rebuilt, Lean owed R499); instance: E_* > 0 for the OPERA wholes only; S066MNT and the endpoint readings a joint constraint | `carried_flavour_clock`, `flight_phase`, `flight_inverse`, `neutrino_effective` (PUBLIC v1.2.0); `space-flavour` 3.11 (iii); `attr-handedness` 3.8 (i); `particle-tau` 3.4 |
| C5 | R_C = R_F = R_G = R_E = [], R_I = [] with no node; five NO-READING cells | census routing (DEFINITION); `pattern-colour` 3.1, 3.3; `pattern-inertia` |
| C6 | every share returns at T_F; one shared line gives a constant share; a changing share needs ≥ 2 shared lines; instance: OPERA | `flavour_period_iff`, `single_line_constant` (PUBLIC); `attr-mixing` 3.1; f1 to come (R494) |
| C7 | f/γ for an observer in any motion; phase through ∫ f/γ dt | `moving_observer_reads` (lean-proofs gr-site-v2.26.0, line 592; reviewed REV-12: GENERAL, agree after R12-40); card c2 (`space-flavour` c5, R468) |
| C8 | for E_* > 0, opposite share (1 − √(1 − ε²))/2 > 0 exactly; c3's chain for changing wholes; instance: tau's ξ read the transition | `boosted_shares` (GeneralBatch3, line 978, proved in scratch, checked; P15(c) UNTRACED); card c3 (`attr-handedness` C10, R579) |
| C9 | 𝒞 reverses Q, keeps every store's energy; six readings; no sign-resolved ν̄_τ reading | AS-E02 (`attr-antiparticle` C1); `reversal_readings` (BPO draft, line 268) |
| C10 | D-2 stability; D-6 daughters keep the parent's totals; totals kept on every history; instance: no decay of the tag; production channels; detection threshold; moment limits; fall shown for OPERA wholes only | `stable_iff_no_separating_option`, `decay_totals_of_conservation` (CollapseDecay draft, lines 237, 99; checked); `history_total_kept` (GeneralBatch2 line 921; checked); card c5 (R690); Document 6, 3.5 (ii), (iv) |
| C11 | each constant fixed or strongly free; the rows fix no Form constant | `constants_procedure` (BPO draft, line 208) |
| C12 | the tag in `charged_family`'s class at m = 0; nothing fixes or tests it there | card c4 (`pattern-flavour` c3, R765) |
| E1 to E4 | EN E1, E2 (general relativity), E5 at this tag; E4 the tau's endpoints ("Result assumes mν = 0") | as C6, C7/C4, C4, C4 |

## Where the page says less than a carrier, or differs from the SPEC (rule 9, in so many words)

No place where the page writes a result weaker than its carrier. Two places where the page's wording is narrower than the SPEC's, each with its reason:

1. **The step "a reading that changes in flight needs E_* > 0".** The SPEC (with EN) cites it as `space-flavour` 3.11 (iii), "held there". The holder's page today states it as derived on the earlier Attributes page (§3.18), a HINT until rebuilt, with its Lean statement `F.CLOCK.timelike` owed (register R499). The page writes the step at exactly that strength, beside the claim; the claim itself (E_* > 0 for the OPERA wholes, on MX-P05 and MX-P06) and the title are unchanged. Premise of general relativity the weaker wording would assume: none; the label is the holder's. Candidate insight 1 below proposes how the step may become one line.
2. **The detection threshold.** The SPEC writes "an instance of `history_total_kept` with A3.1 and A3.4". `history_total_kept`'s class is a total Σ q_j|b_j|² over the modes of a history; that the amount of energy and the momentum on M3,1, with each product's H² − C²|P|² = E² (IP3), form such a total is not shown on file. The page states the threshold as the agreed appendix's (6) on a free target, on A3.1 and A3.4 with IP3, "a statement of kept totals on the encounter's history", and cites `history_total_kept` in the general statement of 3.10 without calling the threshold its instance. Reason: not to claim a class membership no carrier shows.

Differences from the SPEC, each at the carrier's present strength:

3. **Numbering.** The SPEC's points 2.11 (family) and 2.12 (what is not yet understood) against its table's 3.11 (constants) and 3.12 (family): the page has 2.11 constants and 2.12 family, so 2.k, 3.k, 4.k, 5.k are one point; what is not yet understood is 7.3.
4. **`moving_observer_reads`** is cited as reviewed (REV-12: GENERAL, agree after R12-40), where EN and GR_PROMPT.md section 2 still say review pending. Stronger, at the later carrier.
5. **D-6 and the history statement** are cited at their checked drafts (`decay_totals_of_conservation`, `history_total_kept`, proved in scratch).
6. **OPERA's beam** is written "prepared predominantly through the ν_μ tag" (III-35's words), with the tag mixture IMPORT; the SPEC writes "beams prepared through the muon-neutrino tag". Same claim, the source's exact word added.
7. **Quotations from the frozen extraction** whose text carries the extraction's brace escapes (`nu_{{tau}}`, `a_{{1}}`, `theta_{{23}}()`) or a listed word ("mass", "fit", "flux") are paraphrased with the symbols set as symbols, not quoted: BARATE 1998F's note, the definition (h), ANASTASSOV 1997's note, the S067SB8 heading, the S067DU4 note, AGAFONOVA 2018's note, COOPER-SARKAR 1992's note, the second sentence of AGAFONOVA 2015A's note. Same content. FIELDS 1997 is named by its journal reference (the check reads the name as the retired word); its values are unchanged.
8. **The all-flavour charge bounds (3.2)** are given each with its own condition (RAFFELT's lightness, BERNSTEIN's all flavours, ABE 2020E's common charge, CAPRINI's cosmological argument), where the SPEC says "their lightness conditions". Same verdict (none reaches this tag without its condition or model).
9. **The block on established physics** numbers its entries E1 to E4: E1, E2 and E3 are EN's E1, E2 and E5 at this tag (the SPEC's "E1 at this tag", "E2 at this tag", "E5 at this tag"); E4 is the SPEC's "The tau's endpoints". EN's E3, E4, E6, E7 are said to hold as EN writes them.
10. **Pictures.** EN's P1 to P5 are not on file yet (EN's page is being built beside this one); the five pictures here are drawn from the SPEC's descriptions, with no numbers but the axis ends 0, ½, 1 that the mathematics gives in Picture 4.
11. **3.4 (i)** drops EN's "H = E/q" (not used at this tag); nothing rests on it here.

## The owed items, each with its holder (`OPEN_PROOFS.json`, 27 rows)

This page: PTN01 c1 `tau_neutrino_instance` (after `build_particle`; a worked example: the author's yes by name). Held elsewhere: `build_particle` R441, X-g R436, `december` R695, the export on M3 + M1 R702, the anchors' rows R698 (`build-particle-overview`; `particle-standing-waves`); select_form R102; the admission on five spaces R045; `F.CLOCK.timelike` R499 and the joint check of MX-P05/MX-P06 R500 (`space-flavour`, `attr-mixing`); SR-1 for CS-P11 R113; c2 R468 (`space-flavour` c5); c3 R579 (`attr-handedness` C10); f1 R494; c4 R765 (`pattern-flavour` c3); c5 R690 (`collapse-decay` D-5); OCCUPY R099; the tag's complete geometry (EN v8; no register row; the electron's like row is R788); NU-NUBAR R580; R-PROBE R710; A7 R668 (the author's, already asked); TRIP-PHASE R426; DAUGHTER-PARTITION R661; the data task a1/a2 (every S066 and S067 value on the listing's pages; DAVIDSON's and BABU's confidence levels; the tau's threshold and endpoint readings at full digits); the pair (D_τ, d_ντ) member by member; a reading at a second distance of a whole this tag prepares; P15(c).

## Every premise the page uses, labelled (none leaves out the Granularity and the Collapse)

| Premise | Kind | Could Granularity or the Collapse carry it? |
|---|---|---|
| A2, one space per attribute | JUST IS (registry 1.0 to 1.7) | The Collapse: registry 2.2 (no finer than an internal space) |
| The standing-wave axiom, whole-turn clause; C-LIFT | JUST IS candidate (AXIOM) | Granularity: it is Granularity's test (central insight 5) |
| TRIP-PHASE | DERIVABLE (UNTRACED, R426) | Granularity (the trips' phase) with the Geometry's turn |
| A3.1, A3.2, A3.4, A3 item 5 | JUST IS candidates (AXIOM); item 5 carried by `collapse_keeps_of_conservation` | The Collapse obeys them (registry 2.1) |
| ROLLS-OCCUR | JUST IS candidate (registry 2.1) | The Collapse (C03) |
| s = ħ (AN-1); the unit of charge (AN-8) | OBSERVATION (anchors) | Granularity holds s = ħ (registry 3.1) |
| C (AN-2) | JUST IS (registry 3.2) | No |
| Census rows CEN-0019, CEN-0020 and their labels | OBSERVATION; every label IMPORT or NOT-GIVEN | No |
| Rows are constraints (correction 11) | decided on file | No |
| The tag as the selection at its two ends (III-47) | OBSERVATION (the experiments' selections) | The Collapse: what a registration reads (R-PROBE, C29) |
| Electric P1 to P6; P5 | DERIVABLE candidate (UNTRACED) | Granularity (the least return) with the Geometry's Form |
| DAVIDSON 1991's and BABU 1994's reductions | IMPORT | No |
| Spin A1 to A3, M1 | DERIVABLE candidate (UNTRACED) | Granularity (the closing on the spin Form) |
| The tag's J = ½ | IMPORT (an assignment) | No |
| IP3 (H² − C²|P|² = E² for a carried store) | DERIVABLE (three parts labelled at `space-inertia` 3.6) | Granularity (A3-M's momentum step, central insight 14) |
| MX-P05: clock half; energy half CS-P11 | clock half DERIVABLE (`moving_observer_reads`); energy half IMPORT (R113) | No route on file beyond SR-1 |
| MX-P06: the carried store rides the whole's own clock | DERIVABLE or JUST IS candidate (UNTRACED, R500; the author's hint of 30 November 2026 beside it) | The Collapse: which clock a store keeps (C31; central insight 11) |
| "A reading that changes in flight needs E_* > 0" | DERIVABLE (HINT until rebuilt; R499) | Granularity (the flavour store's admission on the branch) |
| S066MNT's endpoint model and effective definition; "Result assumes mν = 0" | IMPORT | No |
| CAP, SPIN-TAG | DERIVABLE (UNTRACED) | Granularity (each store's floor) |
| The flavour Form P02; P03; P04 | DERIVABLE candidates (UNTRACED); P04 through the Collapse's odds (`wf-born-rule`) | P04: the Collapse's odds (C11) |
| The two-state model, maximal mixing, OPERA's background, SNO's separation | IMPORT | No |
| P15(c) | DERIVABLE (UNTRACED) | The Collapse: what a decay's Collapse reads (C55, set aside) |
| MOMENTUM-1; the hadrons' J at their labels | DERIVED where it stands (the Collapse and Granularity); IMPORT | MOMENTUM-1 is the Collapse's and Granularity's |
| AS-P03 to AS-P09, AS-P14; ν̄_τ is the 𝒞-image | DERIVABLE (UNTRACED); OBSERVATION decides | The Geometry of each space; no route through the Collapse |
| OCCUPY; DAUGHTER-PARTITION, DAUGHTER-READ | DERIVABLE or JUST IS candidate (UNTRACED) | The Collapse (C32, C54) |
| The elastic ν–e reduction; COOPER-SARKAR's assumed D_s production | IMPORT | No |
| The cosmological and SN 1987A models | IMPORT | No |
| An assignment of flavour modes to tags; lepton numbers | IMPORT | No |
| The premises of E1 to E4 | IMPORT (comparison only) | — |

Unreviewed laws and imports the page rests on: none carries a result. Named as IMPORT: the beam-dump reductions; the endpoint model and effective definition; "Result assumes mν = 0"; the two-state model with maximal mixing; SNO's separation; the elastic ν–e reduction; the cosmological models; CS-P11 (special relativity at a place, reduced along one line by SR-1); the tau's (V − A) predictions (comparison). UNTRACED: TRIP-PHASE, P1 to P6, spin A1 to A3 and M1, MX-P06, CAP, SPIN-TAG, P02 to P04, P15(c), AS-P03 to P09, AS-P14, OCCUPY, DAUGHTER-PARTITION, DAUGHTER-READ, the partner's identification. Law list on the page (7.5).

## The audit of this page's own Lean (BUILD_COMMON_v2 item 1; by reading, no build)

| Statement held for the tag | Verdict |
|---|---|
| `r0019_*`, `r0020_*` of edition 3 (16) | ON CHAIN (C1's instance); general form on file (`Certifies` with `admitted_every_value`, `alarm_iff`) |
| the same 16 in editions 1 and 2 (32) | DUPLICATE (same statements at the same lines); with edition 3's, instances of one statement once central insight 43 is stated |
| `SpinCompositionEd3.r0019`, `r0020` | ON CHAIN (3.3's label IMPORT, "assignment", in Lean) |
| `PairsEd3.pair_0019_0020` | ON CHAIN (C1's pair statement and labels) |
| `CompositionEd3.row0019`, `row0020` | UNUSED (no pieces for a lepton row; no claim here needs them; held by `pattern-charge` 3.7) |

Numbers: 53 statements; ON CHAIN 19, STEP 0, DUPLICATE 32, SPECIFIC 0, UNUSED 2. Held elsewhere and called (the census statement, the windows, the flavour clock and phase, the observer's clock, the boosted shares, the decay and history drafts) are audited by their holders. Nothing removed.

## Candidate insights (BUILD_COMMON_v2 item 2)

1. **`F.CLOCK.timelike` (R499) may be ONE-LINE from `flight_phase`.** On the branch `flight_phase` gives the own time ℓE_*/(C²p) = g(V)ℓ/V for every flight with E_* > 0 at 0 < V < C; the step "a reading that changes in flight needs E_* > 0" asks only that a flight outside that class (E_* = 0, V = C) has zero own time and so no beat. If the minimum-chain audit finds it a substitution, the HINT label on E_* > 0 leaves this page, EN, `particle-muon-neutrino`, `attr-handedness` C10's first link and `pattern-gravitational-coupling` 2.6 together. Status: candidate (touches Part I's clock: Claude's). Rows: PTN09, PTN13; R499, R579.
2. **One missing observation under three items of this tag.** A reading at a second distance (or a second energy) of a whole prepared through the ν_τ tag at production would decide, for those wholes, E_* > 0 (3.4), the reach of c3's chain (3.8) and whether they are carriers that fall (3.10, `pattern-gravitational-coupling` 2.6) at once. Status: candidate (OBSERVATION decides). Rows: PTN26, PTN13, PTN09.
3. **The joint constraint is one general statement in three places.** A parent's rest energy read through an endpoint that takes a daughter's rest energy at a value, and the daughter's bound read through the same endpoint with the parent's at its label, constrain the pair jointly: (D_τ, d_ντ) here and at `particle-tau` 3.4; (D_π±, d_νμ) at `particle-muon-neutrino` 3.4; the tritium endpoint at EN 3.4. One statement (III-53's missing-energy relation on A3.1, A3.4 and IP3, for every endpoint and every value taken for the daughter) would make all three instances. Status: candidate. Rows: PTN25; NU2's two holders.
4. **The charge circularity is one statement over every channel with one neutral tag.** On A3 item 5 each such channel reads only Q(parent) − Q(tag); so the census labels "OBSERVED via daughters" of τ⁻ (CEN-0013), μ⁻ (CEN-0011) and π⁺ (CEN-0033) rest on taking the tag's 0, and a window below one step on the tag (`only_zero_under_one_step`) then carries the parent's charge. One general sentence at `pattern-charge` 3.3 would serve `particle-tau` 3.2, `particle-muon` 3.2, `particle-muon-neutrino` 3.2 and this page's 3.2 (the census note of NU1). Status: candidate (DERIVED for each instance by reading). Rows: PTN24 (the confidence levels), the census note.
5. **Already on file, cited, not new:** central insights 11 (the clock is the body's: 3.7), 24 (which flavour readings a collapse changes: 7.3), 25 (R-PROBE), 41 (the forward map on the spaces the census cannot read: C5), 42 (a neutral whole's response: EN v9), 43 (the certificate copies: 7.8), 46 (which wholes leave a collapse: the production shares, 3.10), 6 (the Collapse keeps every total).

## Object properties (BUILD_COMMON_v2 item 3)

`OBJECT_PROPERTIES.json`, 30 rows: Collapse 12 (workings out of scope, JUST IS; keeps every total, DERIVED; ROLLS-OCCUR, JUST IS candidate; kept on every history, DERIVED in scratch; daughters keep the parent's readings, DERIVED in scratch on UNTRACED grouping premises; which wholes leave a collapse, NOT YET UNDERSTOOD; stability by totals, DERIVED in scratch with OCCUPY open; which flavour readings it changes, NOT YET UNDERSTOOD; what a registration reads, NOT YET UNDERSTOOD; which clock a store keeps, NOT YET UNDERSTOOD; the transition's action, NOT YET UNDERSTOOD, set aside; what separates the tag from its partner, NOT YET UNDERSTOOD). Granularity 7; Geometry 11. Each with its ledger row (field named `ledger` as in the model's schema, for the merge). None derives the Collapse's workings.

## Rebuilds (BUILD_COMMON_v2 item 4)

No published page of this id; no approved prose (the shared search of `particle-muon-neutrino` PORT 1: none). Listed for the next edition, nothing changed: the Electric-Charge Patterns page row 19 ("Balance, S035.12": circular on A3; its second sentence stands) and row 20 (a sign-tagged conjugate channel gives only Q(τ⁺) − Q(ν̄_τ)); the pattern pages' ν_τ rows (HINT or IMPORT until derived here); III-leptons' words rewritten (flight; observer on a platform; the amount of energy; observation), its "RP premise 2" replaced for the clock half by Part I's f/γ. The SPEC itself is behind three later carriers (items 4, 5 and 1 above).

## The checks (outputs in `reviews\BUILD-particle-tau-neutrino_work\`)

- `tools\check.py`: **PROBLEMS 0** (`CHECKS_check.txt`): 51 public Lean links on 8 lines, each a declaration line (particle-reconstruction-lean-proofs at v1.2.0; lean-proofs at gr-site-v2.26.0 read with `git show`); 81 index-repository links to 25 files, each fragment's id present; 134 ids unique; every required id present (claim, header, against, contents, s1 to s7, Appendices A to C, fig1 to fig5, p2-1 to p2-12, p3-1 to p3-12, E1 to E4, card-c1 to c5, s7-1 to s7-11); E1 to E4 each with five parts, part 1 IMPORT, part 3 naming a carrier; a hypotheses table in each of 3.1 to 3.12; 0 message numbers; the brief's words 0 in our own sentences (reported: "agree" inside REV-12's verdict, twice, and "agrees" in E2's "a fringe that agrees with γ is a constraint, never a result").
- `tools\check_quotes.py`: 12 quotations of the author, all found in his archives; 23 quotations of files, all found (census edition 5, the frozen extraction, the SPECs); the other curly quotations listed (the title's clauses, labels).
- `tools\build.py`: 46 declarations resolved at their lines; the 16 certificates of edition 3 identical, line for line, in editions 1 and 2; no drift between the public clone and the patterns root.
- `project\tools\check_words.py`: page 0 in our own sentences (2 in Lean names: `count`, `rule` inside code); `OPEN_PROOFS.json` 0; `OBJECT_PROPERTIES.json` 31, all the field name `ledger` and its description (the model's schema; the electron's JSON has the same).
- `project\tools\check_numbers.py`: APPROX 0, CHOICE 15, VALUE 71; every hit read. CHOICE: "one place" (the whole's place; special relativity at one place, a premise's name), "one clock / one E_* / one whole's clock" (EN E1's statement of the construction on file), "one metric" (general relativity's premise, comparison side), "nine internal dimensions" (the approved line), "one point" (the template's numbering), "one listed charge state" (the census row's definition), "three tau values", "two charges" (labels and the instance). VALUE: the observations at every printed digit, m = 0 and k = 1 as instances, ε = 0 as the class's boundary. None picks a case for a general statement.
- `project\tools\check_L.py`: REGION 1 (Section 6's sentence beside the no-difference text); FORMULA 1 (the listing's value type L of S066MNT); OTHER 4 (Section 6; `→L[ℝ]`, `→L[ℂ]` in two Lean statements of Appendix C).
- `project\tools\check_local_links.py`: 150 local links, 55 web links, 0 problems.
- Render: `tools\render.py`, headless Edge, 14 blocks in light and dark (`renders\`). Looked at: the top (dark), the block on established physics (light), Pictures 1 to 5, 3.4 (dark), Section 5 (light). Fixed after looking: Picture 2's axis labels overlapped the production box and the dashed line (moved; the y label turned along its axis; the frame enlarged); Picture 4's curve had a corner near ε = 1 (resampled evenly in angle). Picture 2 and 3 are animated (SMIL); headless renders show the first frame. Readable in both themes.

## For Codex (THEORY_COMMON 8; not done here)

(1) a1/a2: every S066 row used here read on the listing PDF page (DAVIDSON 1991 and BABU 1994 with their confidence levels; BARATE 1998F; ANASTASSOV 1997; SCHWIENHORST 2001; COOPER-SARKAR 1992), the S067 rows when the PDF is on file (AGAFONOVA 2015A, 2018; AHARMIM 2005A), and the tau's threshold and endpoint readings at full digits; joined with EN's a1, a2. Data only; no general relativity, nothing against textbook physics.

## For the author

This page builds the tau neutrino the way the electron neutrino's page builds all three neutrinos: as a tag, a selection made when a tau decays and when a tau comes out in a detector, with everything the three share said once on the electron neutrino's page. Three things are its own. Every reading of it runs through the tau, so its charge 0 and the tau's −1 are read together, and two old beam-dump bounds are what single out the 0. The only observed change that names it is OPERA's five tau decays in a muon-neutrino beam, so its positive rest energy is shown for those wholes only, on the named premises; for the neutrinos a tau decay makes, nothing on file says either way. And its one rest-energy bound is tied to the tau's own rest energy. Nothing new to ask you; A7 (what small is) stands as already asked. One worked example (the tag's numbers in the general construction) and two numerical items (the detection threshold for a tau, the joint constraint) wait for your yes by name and are not shown.

## Tokens

As best I can tell: about 250 000 tokens read into context (the brief and its additions, THEORY_COMMON, the step briefs' T7 and standing additions, PROOF_GATE, GR_PROMPT, the template, BUILD-DOC11, this SPEC, EN's SPEC whole, `particle-tau`'s and `particle-muon-neutrino`'s SPECs in part, the electron page's hand-back, parts and tools, three hand-backs' candidate insights, the pages of `space-flavour`, `attr-mixing`, `attr-handedness`, `pattern-charge`, `pattern-gravitational-coupling` at their points, the frozen extraction's S066 and S067 rows, III-leptons' III-47, III-52, III-53, the census rows by script, the register and ledgers by script, the central insights' lists v0.4 and v0.5, the Lean at its lines, the renders looked at), and about 80 000 written (twelve parts and five pictures, four adapted programs, the JSON program, this report). No sub-agent.

## Files

- The page: `particle-tau-neutrino.html` (built from `parts\p00_head.html` to `p11_tail.html` and `parts\fig_*.html`).
- `OPEN_PROOFS.json`; `OBJECT_PROPERTIES.json`.
- `tools\`: `build.py`, `check.py`, `check_quotes.py`, `render.py`, `make_json.py` (adapted), `pagetext.py` (unchanged).
- `reviews\BUILD-particle-tau-neutrino_work\`: `CHECKS_check.txt`, `CHECKS_quotes.txt`, `CHECKS_words.txt`, `CHECKS_numbers.txt`, `CHECKS_L.md`, `CHECKS_local_links.txt`, `renders\`.
