# BUILD-particle-electron · hand-back (build wave 6, Part VII)

**State:** DONE (first pass), Sunday 6 December 2026, started 13:27 PST, written 13:55 PST (by `date`). THEORY_COMMON read; PROOF_GATE read; GR_PROMPT.md read (the page touches general relativity in E5, equal fall, cited from Document 6; and in the change of frame at one place, cited from `attr-magnetism` and `attr-handedness`). BUILD_WAVE_1_MESSAGE and BUILD_COMMON_v2 read whole. The page `docs\particle-electron\particle-electron.html` is built from `parts\` by `tools\build.py`, in the article template's order (claim box C0 to C11; header; the block on established physics, E1 to E5; Sections 1 to 7, Section 7 in ten parts; Appendices A to C; five pictures, one animated). It derives nothing new and proves nothing new; every result is cited from its carrier at the carrier's strength; the electron is written as an instance of `build_particle`. No proof of any kind was written (the author's hold, msg_1449). `OPEN_PROOFS.json` (31 rows, 16 with a register id) and `OBJECT_PROPERTIES.json` (34 rows) written by `tools\make_json.py`. Every check run and every hit read (below); rendered in light and dark with headless Edge (28 shots) and looked at. No sub-agent; no file outside `docs\particle-electron\` changed (SPEC untouched); no `lake`, no push. NEXT: the wave pass (merge of the two JSON files; the candidate insights below); the independent review (T8).

Paths are under `TR\docs\particle-electron\` unless they start with a drive letter.

## The title, and why it is that strong

- H1: the index's title, **The electron**, kept (the author's outline of 4 December 2026 reads "42: Reconstruction of the electron"; a HINT).
- Working title, the SPEC's Part F word for word: *The Electron as One Observed Whole on the Seven Internal Spaces: On the Standing-Wave Axiom Its Listed Charge −1 Has a Wave, Its Rest Energy Read as One Store Has a Wave at Every Degree, Its Spin ½ Lies on the Occupied Winding, Four Spaces Give It No Reading, It Fixes No Constant of a Form, and the Positron Reading by Reading.* Each clause is an instance of a general statement on file: −1 by `electric_return` with `wave_exists_iff_wholeTurn`; one store at every degree by `pattern-inertia` 2.2 (I-store UNTRACED); ½ on k = 1 by `spin_projection`; four NO-READING cells by the census routing and the certificates; no Form constant by `pattern-charge` 2.9, `pattern-spin` 2.10, `pattern-inertia` 2.10; the positron by AS-E02 and the six readings. "Reconstructed" would claim more: `build_particle` is drafted with named gaps, and no observation reads the electron's wave on each Form. Nothing stronger is carried.

## Each claim with its carriers

| Claim | Statement (short) | Carriers, with status |
|---|---|---|
| C0 | the electron = the substitution W = its observed preparations into `build_particle` | `build_particle` (checked draft of `build-particle-overview`, line 438, GAPs; R441); card c1 to come |
| C1 | every census row and space: admitted ⟹ every value admitted; NO-READING ⟺ no routed reading; instance CEN-0009, CEN-0010: 3 admitted, 4 + sector NO-READING, editions 1 to 3 | `Certifies` (DEFINITION), `admitted_every_value`, `admitted_every_observed`, `alarm_iff` (patterns root, not public; held at `pattern-overview` 3.2); 16 certificates of edition 3 (the build checks the same 16 at the same lines in editions 1 and 2) |
| C2 | whole q admitted ⟺ q ∈ ℤ ⟺ return multiplier 1; wave ⟺ J/s ∈ ℤ; ω₁\|J_Q\| ≤ E_Q; least energy one unit circle in mode 1 | `lattice_iff`, `electric_return` (not public); `wave_exists_iff_wholeTurn`, `wave_exists_iff_int`, `electric_energy_bound`, `least_energy_whole_closed` with its frozen goal (PUBLIC v1.2.0) |
| C3 | magnitude j admitted ⟺ 2j ∈ ℕ on a winding; exclusion for every kind on EX-P05 to P07 | `spin_projection` (Images, not public); `attr-exclusion` C3 to C5, C7 (proved in scratch) |
| C4 | one binding per store list; E ≤ D ⟺ remainder ≥ 0; π s C/D ≤ L_Q; band test; floors | `signed_binding`, `cap_iff_remainder`, `unit_charge_size`, `rest_size`, `doublet_rest_size` (PUBLIC); `pattern-inertia` 2.2, 2.5 |
| C5 | R_C = R_F = R_G = R_E = [] for every row | the census routing (DEFINITION); `pattern-colour` 3.1, 3.3, its card C1 (to write there) |
| C6 | moment along the spin on one doublet; one k; r_B = 1 + γ(k − 1), r_E = 1 − γ + kγβ²; 2 does not follow | `attr-magnetism` C4 (earlier page, recomputed; M3 to come), C5 (`doublet_vector_square` etc. PROVED review pending; every multiplet a GAP, true); card c2 |
| C7 | h in one doublet; h′ = (det R)h; two boost actions; shares (1 ∓ v/C)/2 from one sign | `attr-handedness` C1, C3, C5 (proved in scratch); HAND-1 `spin_projection` (not public) |
| C8 | stable ⟺ no passing separating option carries the totals, on OCCUPY | `stable_iff_no_separating_option` (`collapse-decay` checked draft, line 237, AGREE AFTER CORRECTION C1); `collapse_keeps_of_conservation` (reviewed, not public) |
| C9 | each constant fixed or strongly free; a least fixing set; the electron fixes no Form constant | `constants_procedure` (`build-particle-overview` checked draft, line 208); pattern SPECs 2.9/2.10 |
| C10 | 𝒞² = 1, Q reversed, every store kept; six readings; annihilation constraint; one clock product; kept totals allow the pair to cease | AS-E02 (DERIVED on AS-P03 to P09, AS-P14; `attr-antiparticle` C1, reviewed, not public); `reversal_readings` (scratch); `signed_content` (attr-antiparticle C5); `clocks_from_e6` (not public); `kept_totals_allow_absence` (`general-batch-1` checked draft, line 245); `signed_total_allows_pair_absence` (not public, SPECIFIC) |
| C11 | e, μ, τ share Q, J; what separates them not yet understood | card c3 (held by `pattern-flavour`); III-40 (hint); `lepton_ratio` (PUBLIC; arithmetic, relation IMPORT) |
| E1 to E5 | Dirac's g = 2; three species with fixed properties; spin–statistics; CPT; universal free fall | as C6, C2/C11, C3, C10; E5 on Document 6, 3.5 (ii), (iv) via `pattern-gravitational-coupling` 3.3 |

## Where the page says less than a carrier, or differs from the SPEC (rule 9, in so many words)

No place where the page writes a result weaker than its carrier. Differences from the SPEC, each at the carrier's present strength:

1. **Numbering.** The SPEC's 2.9 (positron) is the page's 2.10, its 2.10 (family) is 2.11, its 2.11 (what is not yet understood) is 7.3; the SPEC's 3.9 (constants) gets its prose point 2.9. So 2.k, 3.k, 4.k, 5.k are one point, as the template asks.
2. **Colour's Form.** The SPEC's header says "No Form is selected" for six spaces; the page says sufficient, not unique, on K_Q and K_C (`select_form_colour`, frozen, placed; `build-particle-overview` 3.4). Stronger, from a later carrier.
3. **Stability.** The SPEC writes D-2 as "to derive"; the page cites `stable_iff_no_separating_option`, drafted and checked in `collapse-decay`'s draft (proved in scratch). Stronger.
4. **Card c4.** The SPEC's OC-2 is a card; on file it is drafted and checked (`kept_totals_allow_absence`, proved in scratch, R332 ALREADY). Stronger.
5. **Handedness.** The SPEC's 3.7 (I) says "conditional on the single χ₋ readout (Handedness §11)"; the page cites `attr-handedness` today: exactly two boost actions, one giving the shares at every speed from one sign (proved in scratch), and which action a decay's Collapse reads not yet understood (ODD-SHARE, set aside). Stronger, at the current carrier.
6. **Exclusion.** The SPEC cites "EX-E9, EX-E11" of the earlier page; the page cites `attr-exclusion`'s C3 to C5 and C7 (proved in scratch) with EX-P05 to P07 named.
7. **Magnetism.** The SPEC cites "Magnetism §§10, 14"; the page cites `attr-magnetism` C4 and C5 at their states (doublet statements proved, review pending, public; every multiplet a GAP, true by its check; r_B and r_E derived on the earlier page and recomputed, M3 to come). k_e is carried at the digits on file, 1.00115965218059(13) (CA2b T09, line 202), not rounded.
8. **3.4 adds** the instance of `doublet_rest_size` (r ≥ √3 s C/D_e, on SPEED-C, CAP, the spin Form and SIZE-S), a statement the SPEC lists among the InternalWaveSpeed statements; no number is printed.
9. **The November verdicts** (mm1, wh1, ex1, cu1, ap1) are stated in words, without the capitals and quotation marks of the SPEC (I did not open the check files to verify the exact strings); same content.
10. **The family's table (a8)** prints, for the tau's rest energy and for both finite lifetimes, the listing's printed value and the census's stored database value with every digit (for example 1776.93 ± 0.09 MeV as printed, 1776.93246513409, +0.08491495391323055, −0.08758019173411406 MeV stored). k_μ is quoted as `attr-magnetism` prints the listing ((g − 2)/2 = (11659207.15 ± 1.45) × 10⁻¹⁰); k_τ: none on file.
11. **`lepton_ratio` drift:** the patterns root's statement now differs from the public v1.2.0 statement (the root uses the database's tau value and a bracket 0.6666646025718945 to …955; the public uses the printed 1776.93 and 0.66666446335 to …345). Recomputed here at 50 digits on the printed values: K = 0.66666446340263670…, inside the public bracket. The page links the public statement and calls the relation IMPORT; nothing rests on it.
12. **Block on established physics:** E3's and E4's premises are written without the word the list forbids for a theory of quantised fields ("relativistic quantum theory (its premises: locality, Lorentz covariance, an energy bounded below)"); E5 says "a geodesic of the one metric" for A6. Same premises.
13. **Message numbers** of the SPEC are not on the page (the check forbids them); the author's quotations carry their dates.
14. **SPEED-3's numbers** (the electric floor at D_e, the residual) are not printed: worked examples (d2), waiting for the author's yes by name.

## The owed items, each with its holder (`OPEN_PROOFS.json`, 31 rows)

This page: PEL01 c1 `electron_instance` (after `build_particle`; worked example: the author's yes by name); PEL10 c2 `electron_spin_coefficient` (after `attr-magnetism`'s P8); PEL31 its physics derivation. Held elsewhere: `build_particle` and its gaps (R441, `build-particle-overview`); X-g (R436, `particle-standing-waves`); select_form on five spaces (R102); the admission on five spaces (R045, `object-granularity` c6); the move to general files (`quark-up` c1); EX-P05 to P07 (R431, R556, `attr-exclusion`); P8 (R107, `attr-magnetism`); D-2's freeze, OCCUPY (R099), the electron's complete geometry (`collapse-decay`); R-PROBE (R456); the allocation of D_e, I-store and CAP; c3 `charged_family` (`pattern-flavour`); OC-2's freeze (R332, `object-collapse`); the physical reversal reading (R460) and equal survival (`attr-antiparticle`); AS-P03 to P09, P14; A7 (R668, the author; `lib-anchors`); the anchors' rows; TRIP-PHASE and C-LIFT from the Geometry (R426); `pattern-colour`'s C1; the electric P1 to P6 (R102); a second electron reading of k.

## Every premise the page uses, labelled (the author's request of 6 December: none leaves out the Granularity and the Collapse)

| Premise | Kind | Could Granularity or the Collapse carry it? |
|---|---|---|
| A2, one space per attribute | JUST IS (registry 1.0 to 1.7) | The Collapse: registry 2.2 ("no finer than an internal space") makes the basis physics |
| The standing-wave axiom, its whole-turn clause; C-LIFT | JUST IS candidate (AXIOM) | Granularity: it is Granularity's test (central insight 5) |
| TRIP-PHASE | DERIVABLE (UNTRACED today, R426) | Granularity (the trips' phase) with the Geometry's turn |
| A3.1, A3.4, A3 item 5 | JUST IS candidates (AXIOM); item 5 carried by `collapse_keeps_of_conservation` | The Collapse obeys them (registry 2.1) |
| s = ħ (AN-1), the unit of charge (AN-8) | OBSERVATION (anchors) | Granularity holds s = ħ (registry 3.1) |
| C (AN-2) | JUST IS (registry 3.2) | No |
| Census rows (OC-1), their labels | OBSERVATION; classifications IMPORT | No |
| Correction 11: rows are constraints | decided on file (the author's yes) | No |
| Electric P1 to P6; P5 (q = κJ) | DERIVABLE candidate (UNTRACED) | Granularity (the least return) with the Geometry's Form |
| Spin A1 to A3, M1 | DERIVABLE candidate (UNTRACED) | Granularity (the closing on the spin Form) |
| EX-P05, EX-P07 | DERIVABLE (UNTRACED) | Granularity: the admission of joint waves of copies (G18) |
| EX-P06 | DERIVABLE (UNTRACED) | The Collapse: pairs made by different sources share one sign only if every collapse keeps the kind's character; candidate |
| EX-P09, the positron's J, the positron's rest energy on the electron's node | IMPORT | No |
| I-store, CAP, SIZE-S | DERIVABLE (UNTRACED) | Granularity (the floor of each store); the Collapse (which modes a whole holds, C30) |
| SPEED-C | HINT (the author, 30 November) | No route on file |
| D_e's two labels | OBSERVATION (edition 5); IMPORT (SPEED-3) | No |
| P7, P8 | DERIVABLE candidates (UNTRACED) | Granularity: what turns a packet's axes (G36) |
| The change of frame at one place (MG-P3; SR-1; A-1e, L-1e) | IMPORT reduced along one line; converse UNTRACED | No route on file |
| The trap's identities | IMPORT | No |
| ROLLS-OCCUR | JUST IS candidate (registry 2.1) | The Collapse (C03) |
| OCCUPY; the chance premises | DERIVABLE or JUST IS candidate (UNTRACED) | The Collapse and Granularity (C32, C10) |
| AS-P03 to AS-P09, AS-P14 | DERIVABLE (UNTRACED) | The Geometry of each space; no route through the Collapse |
| G4 | HINT | The Geometry (one distance imaginary) |
| The observed positron is the 𝒞-image | OBSERVATION decides (UNTRACED) | No |
| An assignment of flavour modes to species; the lepton-ratio relation | IMPORT | No |
| The premises of E1 to E5 | IMPORT (comparison only) | — |

Unreviewed laws and imports the page rests on: none carries a result; the page names as IMPORT the trap identities (inside the reading of k_e), space quantisation into 2J + 1 beams (inside J's label), special relativity at one place (reduced by SR-1), the positron's rest energy on the electron's node, the assignment of modes to species, and the lepton-ratio relation (nothing rests on it). UNTRACED: TRIP-PHASE, P1 to P6, spin A1 to A3 and M1, EX-P05 to P07, I-store, CAP, SIZE-S, P7, P8, A-1e, L-1e, OCCUPY, the chance premises, AS-P03 to P09, AS-P14, the positron's identification. Law list on the page (7.5).

## The audit of this page's own Lean (BUILD_COMMON_v2 item 1; by reading, no build)

| Statement held for the electron | Verdict |
|---|---|
| `r0009_*`, `r0010_*` of edition 3 (16) | ON CHAIN (C1's instance: constraints); SPECIFIC in form, general form on file (`Certifies` with `admitted_every_value`, `alarm_iff`); no general form owed |
| the same 16 in editions 1 and 2 (32) | DUPLICATE (same statements at the same lines, each in its own edition's run) |
| `row_counts` | UNUSED (a check of listed data; SPECIFIC) |
| `lepton_ratio` | UNUSED (arithmetic; relation IMPORT; nothing rests on it) |
| `signed_binding`, `cap_iff_remainder`, `unit_charge_size`, `doublet_rest_size` | ON CHAIN (3.4) |
| `rest_size` | STEP (inside `doublet_rest_size`) |
| `clocks_from_e6` | ON CHAIN (3.10) |
| `signed_total_allows_pair_absence` | SPECIFIC (two modes ±1); general form OC-2 `kept_totals_allow_absence` on file in scratch; DUPLICATE once OC-2 is placed |

Numbers: 57 statements; ON CHAIN 21, STEP 1, DUPLICATE 32, SPECIFIC 1, UNUSED 2. Held elsewhere and called (the census statement, the electric and spin images, the public analysis statements, the checked drafts' statements) are audited by their holders. Nothing removed: all to the minimum-chain audit after the hold.

## Candidate insights (BUILD_COMMON_v2 item 2)

1. **Card c1 adds no statement.** Every point of the electron is a call of a general statement held elsewhere; c1 is a substitution with the electron's numbers, i.e. a worked example. Under msg_1441's audit it is a candidate for ONE-LINE (or for the worked-example list only), not WRITE, unless the author wants per-particle instance files. The same holds for every lepton and boson page modelled on this one. Status: candidate. Rows: PEL01, PEL31.
2. **One general carry-over statement would replace the census duplicates.** For every edition pair and every row whose routed readings are unchanged, the certificate of one edition is the certificate of the other; that would make the 32 copies for the electron, and their analogues for every unchanged row of the 1,196, instances. Status: candidate (pure mathematics). Rows: the minimum-chain audit; `pattern-overview` 3.2.
3. **Printed value or stored value (rule 11).** The census stores, for the tau's rest energy and for the finite lifetimes, more digits than the listing prints; the patterns root's `lepton_ratio` already moved to the stored tau value, the public statement uses the printed one. One decision for the series, at `lib-anchors`, on which carries an anchor (the page prints both, cuts neither). Status: candidate (a rule-11 finding). Rows: PEL24; `lib-anchors` c1.
4. **One missing step under four items:** what a registration reads of an internal mode: R-PROBE (n1), the trap's identities behind k_e (n3's anchor), ODD-SHARE (the action a decay's Collapse reads, 3.7), and the χ₋ readout of the earlier Handedness page. It is central insight 18 (what the Collapse compares, and when it registers a change) seen from the electron; extends `unify-weak`'s candidate 3. Status: candidate. Rows: PEL15, PEL10, PEL30; R456.
5. **A route to the electron's stability through the totals.** `unify-weak`'s candidate 2 (D-2 (i): if every separating option carries some conserved total other than the parent's, the split chance is zero) would carry the electron's stability from A3 alone, with charge (−1 kept, A3 item 5) and the amount of energy as the totals, once the Geometry lists the admitted wholes and their rest energies; without that list the step would rest on an IMPORT list of particles and is not taken. Status: candidate (D-2 (i) DERIVED in scratch; the list not on file). Rows: PEL14, R224.
6. **Already on file, cited, not new:** central insights 5 (whole turns: C2, C3), 10 (one whole read on every space: X-g under C0, C1), 11 (the body's clock), 12 (the attribute sets a floor: `least_energy_whole_closed` at K_Q), 13 (no Form selected by targets alone), 20 (kept on every history: C10's totals), 21 (the decoders: the six readings), 22 (the wave of several patterns: EX-P05).

## Object properties (BUILD_COMMON_v2 item 3)

`OBJECT_PROPERTIES.json`, 34 rows: Collapse 12 (workings out of scope, JUST IS; keeps every total, DERIVED; ROLLS-OCCUR at the parent, JUST IS candidate; a kept total does not keep each piece, DERIVED in scratch; draws among Granularity's options and acts per space, JUST IS; stability by totals, DERIVED in scratch; OCCUPY, NOT YET UNDERSTOOD; what a registration reads, NOT YET UNDERSTOOD; rest-energy allocation, NOT YET UNDERSTOOD; equal survival of partners, NOT YET UNDERSTOOD; the action read in a decay, NOT YET UNDERSTOOD, set aside). Granularity 9; Geometry 13; each with its ledger row (the field is named `ledger` as in the model's JSON, for the merge). None derives the Collapse's workings.

## Rebuilds (BUILD_COMMON_v2 item 4)

No published page of this id; no approved prose (the SPEC's search: none). Where the earlier sources said more or less than today's carriers (for the next edition; nothing published changes): the Attributes pages' November verdicts cited, not redone; the earlier Magnetism page's rounded electron values not carried; III-leptons' words rewritten (observer on a platform; the amount of energy; collapse; fix; observation; the causal boundary of a named frame; the angle between spaces not yet defined), its IP3 UNTRACED and routed to `moving_observer_reads` via `quark-up` c4; CA2b's ten reference spaces, two proposed laws and its E = hf chain to D_e: hints only; the offer of 27 November to impose g = 2: set aside. The SPEC itself is behind four later carriers (items 2 to 5 above).

## The checks (outputs in `reviews\BUILD-particle-electron_work\`)

- `tools\check.py`: **PROBLEMS 0** (`CHECKS_check.txt`): public Lean links each at a declaration line at v1.2.0; index-repository links (pages, SPECs, the three checked drafts) all present; 126 ids unique, every required id present (claim, header, against, contents, s1 to s7, Appendices A to C, fig1 to fig5, p2-1 to p2-11, p3-1 to p3-11, E1 to E5, card-c1 to c4, s7-1 to s7-10); E1 to E5 each with five parts, part 1 IMPORT, part 3 naming a carrier; a hypotheses table in each of 3.1 to 3.11; 0 message numbers; the brief's words: 0 in our own sentences (reported apart: one "agree" inside the citation of a check's verdict, "agree after correction C1"; "count" once inside Appendix C's Lean text).
- `tools\check_quotes.py`: 11 quotations of the author, all found in his archives; 7 quotations of files, all found (`CHECKS_quotes.txt`).
- `tools\build.py`: 43 declarations resolved at their lines; the 16 certificates of edition 3 identical, line for line, in editions 1 and 2; drift between the public clone and the patterns root: `lepton_ratio` only (item 11 above).
- `project\tools\check_words.py` on the page and the two JSON files: page 0 in our own sentences (1 in Lean names: `ev.count`, Appendix C); `OPEN_PROOFS.json` 0; `OBJECT_PROPERTIES.json`: 35 hits, all the field name `ledger` (the model's schema, kept for the merge) and its one description; the wave pass may rename the field across all documents.
- `project\tools\check_numbers.py`: APPROX 0, CHOICE 31, VALUE 48; every hit read. CHOICE: "one place" (the whole's place; the change of frame at one place, every place), "one clock product" (produced by the mathematics), "factor two" and "one metric" (the premises named on the comparison side), "two bodies let go side by side" (an observation's form), "nine internal dimensions" (the approved line), "two values" (the electric Form's value plane), "one point" (pictures, numbering), "one observer" (inside a ∀ statement), "two members" (the pair account, general in J, e, a), drawing labels, the objectors' words. VALUE: values the mathematics produces (n = 1, k = 1 as the occupied winding, m = −1 as the instance), the anchors and observations at full precision, Appendix C's Lean text, an axis tick. None picks a case for a general statement.
- `project\tools\check_L.py` (final run): REGION 2, both in Section 6's sentence beside the no-difference text (0 not near it); FORMULA 9 and OTHER 6: the electric interval's length L_Q in two Lean statements (`electric_energy_bound`, `unit_charge_size`), the premise names A-1e and L-1e, and Section 6's definition, which says that this L is L_Q, not the L of the relativity documents, and that there is no difference between inside and outside L.
- `project\tools\check_local_links.py`: 135 local links, 64 web links, 0 problems.
- Render: `tools\render.py`, headless Edge, 14 blocks in light and dark (`renders\`). Looked at: the top (light), Pictures 1 to 5 (light and dark), Section 5 (dark). Fixed after looking: Picture 2's arrowheads were hidden under the moving dots in the first frame (moved to the side of each circle); Picture 4's shared band overflowed its box (widened). Picture 2 is animated (SMIL); headless renders show its first frame. Readable in both themes.

## For Codex (THEORY_COMMON 8; not done here)

(1) MG-D03 (Fan et al. 2023) read at its primary source with every printed digit, the trap's identities labelled IMPORT (sources). (2) After the author's yes by name: SPEED-3's electric floor and the spin-doublet floor at D_e recomputed in exact or arbitrary precision (computation). (3) If the audit chooses it: the carry-over statement of candidate insight 2 (pure mathematics). None touches general relativity or goes against textbook physics.

## For the author

This page builds the electron the way the other particles are built: from the electron as it is seen, one standing wave read on each of the seven internal spaces, with nothing proved here that a general statement already proves. Its charge −1 and its spin ½ are whole turns, so both have waves; its rest energy passes as one total and says nothing about how it divides inside; four spaces give it no reading. The magnetic moment points along the spin with one number the trap fixes, and the factor two does not follow; stability, handedness and the positron are instances of the general pages. What separates the electron from the muon and the tau is not yet understood. Nothing new to ask you; your question A7 (what small is) stands as already asked. One worked example (the electron's numbers put into the general construction) waits for your yes by name and is not shown.

## Tokens

As best I can tell: about 300 000 tokens read into context (the brief and its additions, THEORY_COMMON, the step briefs and standing additions, PROOF_GATE, GR_PROMPT, the template, BUILD-DOC11, the SPEC whole, the three hand-backs' candidate insights, the overview's hand-back whole and its opening part, the quark-up hand-back whole and four of its parts and tools, the four attribute hand-backs' claim tables, the central insights' list, the register and ledgers by search and script, III-40 and Appendices C and D of III-leptons, the census rows by script, the Lean at its lines, the renders looked at), and about 110 000 written (twelve parts and five pictures, four adapted programs and one new one, the two JSON files, this report). No sub-agent.

## Files

- The page: `particle-electron.html` (built from `parts\p00_head.html` to `p11_tail.html` and `parts\fig_*.html`).
- `OPEN_PROOFS.json`; `OBJECT_PROPERTIES.json`.
- `tools\`: `build.py`, `check.py`, `check_quotes.py`, `render.py`, `pagetext.py` (quark-up's, unchanged), `make_json.py`.
- `reviews\BUILD-particle-electron_work\`: `CHECKS_check.txt`, `CHECKS_quotes.txt`, `CHECKS_words.txt`, `CHECKS_numbers.txt`, `CHECKS_L.md`, `CHECKS_local_links.txt`, `renders\`.
