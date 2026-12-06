# BUILD-bsm-new-particles · hand-back (wave 8, Part VIII)

**State (Sunday 6 December 2026, 15:13 PST, by `date`; started 14:45 PST; the 2026 Laptop).** THEORY_COMMON read; PROOF_GATE read; GR_PROMPT.md read (the page touches equal fall, changes at once and amounts read by one observer, in its block on established physics only). DONE: the first-pass page `TR\docs\bsm-new-particles\bsm-new-particles.html` (about 152 KB, built from `parts\p00_head.html` to `p12_tail.html` by `tools\build.py`), `OPEN_PROOFS.json` (18 rows), `OBJECT_PROPERTIES.json` (32 rows), the tools (`build.py`, `check.py`, `render.py`, `pagetext.py`, `readme.txt`), the checks, the census tallies and the renders in `reviews\BUILD-bsm-new-particles_work\`. `check.py` PROBLEMS 0. Nothing derived; no proof written or launched (msg_1449); no Lean built or edited; no SPEC, derivation, FROZEN file, other document, HANDOFF or FOR_CHRIS edited; no push; no sub-agents. NEXT (not mine): the wave pass (merge the rows, the candidate insights and the object properties); the author's yes or no on R2.

Brief: `specs\BUILD_WAVE_1_MESSAGE.md` with `specs\BUILD_COMMON_v2.md`, and the caller's message (read the candidate insights of `pattern-overview`, `pattern-charge`, `particle-gluon`; never "mass"; nothing on whether the internal spaces are orthogonal, msg_1446; hold every proof, msg_1449).

## The title, and why it is that strong

"New Particles as Instances: A Particle Not Yet Observed Enters Only as a Candidate Cell (a Reading a Space Allows That No Listed Row Carries), and Once Observed as a Census Row; on the Electric Space Every Whole Step Beyond ±2 Has a Returning Wave, So the Candidates Have No Finite Number, and Every Signed List of Modal Readings Has Its Wave at Every Energy From Its Floor Up (Proved Mode by Mode; the Joint Statement Still to Write); Outcomes That Change the Charge or the Signed Baryon Number Have No Support, So Zero True Signal at Every Exposure; and a Null Search Excludes a Candidate Family Only With a Positive Lower Bound on Its Detectable Rates, Which No Calculation on File Supplies"

- "Enters only as a candidate cell ... once observed as a census row": `Candidate` (DEFINITION), the census statement (`admitted_every_value`, `alarm_iff`, PROVED, GENERAL) and `build_particle` (TO COME); that nothing in between is a statement of its own is A11, decided by the proof gate.
- "Every whole step beyond ±2 has a returning wave, so the candidates have no finite number": `pattern-charge` 3.6 (`turnImage_proof`, PROVED, review pending; `whole_turn_charge`, public). The SPEC rested "no finite number" on its card c1 (ii), still to state; the page rests it on the proved whole-step image, which is on file. Stronger carrier, same claim.
- "Every signed list of modal readings has its wave at every energy from its floor up (proved mode by mode; the joint statement still to write)": the floor for every finite set of modes is `mode_floor_le_energy` (PROVED, public, in the up quark's file); the existence is `single_mode_realizable` per mode (PROVED, public); the joint statement is `space-charge`'s card c6 `modal_spectrum_realizable`, TO STATE. **Rule 9, in so many words:** the parenthesis is a qualifier the SPEC's title did not carry. It says the state of the carrier, not less than the carrier: no joint statement is on file. The premise of general relativity a weaker wording would assume: none (this is a statement about the electric Form).
- "Outcomes that change the charge or the signed baryon number have no support": A3 item 5 (AXIOM), `collapse_keeps_of_conservation` (PROVED, reviewed, not public), `no_outcome_without_totals` (PROVED IN SCRATCH), `empty_signal` (PROVED, public).
- "A null search excludes ... only with a positive lower bound ..., which no calculation on file supplies": `no_uniform_exposure` (PROVED, public, GENERAL) and one line of Mathlib (`pattern-overview` 3.8); "no calculation on file supplies" is n1, searched (below).
- The title names no new particle and does not say that any candidate is one whole, is produced or is stable (n2, n1, n5). The title is the author's to change.

## Each claim with its carriers

| Point | Claim | Carriers (state) |
|---|---|---|
| 3.1 | P_σ, the occupied sets; "new" is relative to the listing | `CensusRow.readings` (DEFINITION, Reconciliation.lean L214, not public); census edition 5 tallied by `build.py` (families 708 · 234 · 166 · 56 = 1,164 and 12 · 12 · 6 · 2 = 32; whole charges 26 · 282 · 567 · 282 · 26; definite spin degrees {0, …, 13, 15}); lithium +3 (`pattern-charge` 3.6) |
| 3.2 | before observation a candidate; after, a row and an instance of the construction | `Candidate` (L297); `product_image` (public L903); `admitted_every_value`, `alarm_iff` (L247, L228); `build_particle` TO COME; n2 |
| 3.3 | the candidate cells of every space with their deciding observations | the pattern pages' points (`pattern-charge` 3.6, `pattern-spin` 3.6, `pattern-colour` 3.10, `pattern-flavour` 3.10, `pattern-inertia` 3.10, `pattern-gravitational-coupling` 3.10, `pattern-charge-coupling` 3.9); the census report's "Candidate cells (edition 3)"; read-backs `whole_candidates`, `spin_candidates` |
| 3.4 | every whole step beyond ±2 has its wave; parts that reach it; no part fixed by the total | `turnImage_proof`, `whole_turn_charge`; `whole_charge_range` (`quark-attributes` c8, TO COME); `sum_fixes_no_part` (`bsm-pattern` c1, PROVED IN SCRATCH, GeneralBatch1.lean L371) |
| 3.5 | the modal spectrum | `mode_bound`, `mode_bound_eq_iff`, `electric_energy_bound`, `mode_floor_le_energy`, `wave_energy_eq_modes`, `single_mode_realizable` (all PROVED, public); c6 `modal_spectrum_realizable` (TO STATE, `space-charge`) |
| 3.6 | the partners are instances | by substitution into 3.5 and 3.1; `factors_on_fibres` (public, review pending); CEN-1117 read from the census file |
| 3.7 | seven empty supports, zero signal | `empty_signal` (public); (i) `fractionalSignal` (in scratch, checked); (ii) A3 item 5, `collapse_keeps_of_conservation`, `no_outcome_without_totals`; (iii), (iv) C1 `rest_invariant_superadditive` (in scratch, checked, not frozen) with A3.1, A3.4 and SA-5; (v) `mode_floor_le_energy`; (vi) `colour_cone` (public); (vii) `OnWinding` (DEFINITION) |
| 3.8 | the reach, applied | `no_uniform_exposure` (public); `odds_eq_share_of_physical_volume` (public, lean-proofs at its gr-site tag); `R_production_map`, `R_lower_bound` (DEFINITION, public); instances `exposure_excludes`, `no_finite_exposure` retired |
| 3.9 | step 0: the K_E reading {0}; the equal fall | `ec_zero_coupling` (public) with e1 (iv) (`pattern-charge-coupling` 3.4); Document 6, 3.5 (ii), (iv) via `pattern-gravitational-coupling` 3.3, 3.6; CEN-0003, CEN-0008 read from the census file |
| 3.10 | missing; stable; a space of its own | n1; `collapse-decay` 3.4 D-2 (i) (to derive; `no_outcome_without_totals` in scratch) and D-2 (ii) on OCCUPY (`stable_iff_no_separating_option`, in scratch); `factors_on_fibres` |
| 3.11 | n1 to n5 | owed, each with its holder |
| E1 to E8 | the block on established physics | the SPEC's block, at the built pages' strengths |

Every line number above was checked by `check.py` (public links at their tags; local files and drafts at their lines).

## Where the page says less than a carrier, or differs from the SPEC (rule 9)

**Where the page says less than a carrier: none found.** Every statement was set against its carrier. Where it differs from the SPEC, the SPEC said more than its carrier:

1. **Stability (3.10 (b)).** SPEC: "stable ⟺ no separating passing option carries the parent's totals". Carrier `collapse-decay` 3.4: D-2 (i) one direction (to derive; in scratch), the converse only on OCCUPY (D-2 (ii), UNTRACED premise). The page writes ⟹ with the converse on OCCUPY. Not a weakening: nothing on file carries the ⟺ without OCCUPY.
2. **The reach (3.8, 2.8).** SPEC: "no candidate family on file is excluded at a finite exposure". The mathematics: exclusion ⟺ a positive lower bound; none is supplied, and no candidate family's rates are computed to come arbitrarily close to zero. So the page says "no candidate family on file is shown excluded by a finite null result". Saying "is not excluded" would need the rates to have infimum zero, which nothing on file computes. No premise of general relativity is touched.
3. **Step 0 (3.9).** SPEC: "zero charge-coupling force" with `receiver_force_image`. The built `pattern-charge-coupling` page carries "the set of K_E readings is {0}" (its 3.4, `ec_zero_coupling`), and its 3.8 shows that reading the K_E interaction as the whole's centre force does not hold (an UNTRACED identification). The page writes the reading set, at the carrier's strength.
4. **"No finite number"** rests on the proved whole-step image rather than on c1 (ii) (above): stronger carrier.
5. **Point numbers.** The SPEC's `pattern-colour` 3.2, `pattern-inertia` 3.7, `pattern-charge-coupling` 2.9 and 3.8 are, on the built pages, `pattern-colour` 3.10, `pattern-inertia` 3.10, `pattern-charge-coupling` 3.4 and 3.9; the page cites the built numbers.
6. **Picture A** is not shaded by basis value by value: that is a2 (census edition 5, by program); the caption points to `pattern-overview`'s Picture B for the bases by space.
7. **The SPEC's "3 cells on search hypotheses, 1 with no test"** for the two search entries is not carried: I did not verify it in this pass; the page gives each entry's labels as the census file prints them.
8. **The SPEC's quotation "The physical identification is UNTRACED"** was not found word for word in the files searched (the nearest: III-search's sister appendix I-index, "Equation (1) as a physical identification is UNTRACED in AS (entry OPL-0201 ...)"); the page states the label without the quotation.
9. **The Ξcc⁺ uncertainty.** The census file itself carries 0.9486832980505138 MeV (3/√10) in both directions, while the listing prints ± 0.9 MeV; the page gives both and leaves the choice to `lib-anchors` (R3).

## The owed items, with holders (all in `OPEN_PROOFS.json`, 18 rows)

c6 `modal_spectrum_realizable` (`space-charge`; R463) · c8 `whole_charge_range` (`quark-attributes`; R446) · c1 `sum_fixes_no_part` (`bsm-pattern`; R777) · `build_particle` (`build-particle-overview`; R441) · X-g (`particle-standing-waves`; R436) · n1 (a) production map (the Collapse; R738) · n1 (b) lower bound (R739) · TRIP-DOMAIN (`attr-standing-waves`; R053) · `fractionalSignal` (`pattern-charge`; R748) · D-2 for any set (`collapse-decay`; R224) · C1 (`attr-amount-of-energy`; R627) · D-2 (ii) with OCCUPY (`collapse-decay`; R787, R099) · n5 (after n1, n2) · n4 (the overlap's data with light; `geometry-where-when-what`; no register row found) · AS-P11 (no register row found) · a2 the cells at edition 5 · a4 the search register · a1 docstrings (related R753).

Searched before writing n1, n4, n5 (THEORY_COMMON §2a): Catalog: searched "which wholes leave a collapse given the input whole production rate of a new particle"; nearest MSG:1351, MSG:871 (hints, nothing supplies it). Catalog: searched "positive lower bound on detectable rates of a family of candidates"; nearest `Pilot.ForAll.P4.exposure_excludes` (the relationship named, none supplied), SPEC bsm-new-particles. Catalog: searched "does a neutral whole of charge zero couple to light overlap with light"; nearest MSG:700, MSG:1328 (none carries it). Catalog: searched "stability of a whole not yet observed separating options of a candidate"; nearest MSG:112 (hint), OBJ:COLLAPSE:COL-22 (IMPORT, UNTRACED). The SPEC's archive searches (list (b)) stand.

## Every premise the page uses, labelled (the author's request of 6 December)

| Premise | Label | Granularity or the Collapse? |
|---|---|---|
| Census values at their labels (OC-1) | OBSERVATION (on the tag, through a named premise); attribution, assignment, search hypothesis IMPORT | Neither (inputs); an observation is a collapse (HINT), so the Collapse says what an observation is, not what it reads |
| The split Π, E by family flag | IMPORT | Neither |
| Census rows as constraints; A11 by the proof gate | HINT | n/a |
| Standing-wave axiom; s = ħ on every space | JUST IS (AXIOM; registry 3.1; AN-1) | Granularity carries it |
| D-SPACE or D-JOINT | JUST IS candidate, or OBSERVATION decides (R053) | Granularity (its domain) and the Collapse (the domain its filter acts on) |
| H-ADD (two share values one step apart) | DERIVABLE candidate (G46, insight 26), UNTRACED today | Granularity (which compositions are wholes) |
| The thirds | charges OBSERVATION, contents IMPORT | Neither |
| The electric Form's modal coordinates | DERIVABLE or OBSERVATION decides (selected, UNTRACED) | The Geometry; Granularity filters |
| AS-P11; κ of P5 | OBSERVATION decides (a mode-sensitive tagged reading), or DERIVABLE | The Geometry (Y60); a forward map of the Collapse's registration |
| Classification doublets | IMPORT | Neither |
| A3 item 5 | JUST IS (AXIOM; the Collapse's part of registry 2.1) | The Collapse keeps every declared total (DERIVED, `collapse_keeps_of_conservation`) |
| ROLLS-OCCUR | JUST IS candidate | The Collapse (C03) |
| A3.1, A3.2, A3.4 | JUST IS (AXIOM) | The Collapse keeps energy and momentum totals; at once |
| SA-5 for each daughter (A3-M) | DERIVABLE (a theorem on A3 with A3-M); A3-M NOT YET UNDERSTOOD | The Collapse and Granularity (momentum from them: insight 14) |
| Daughters free and complete | JUST IS candidate (C54) | The Collapse groups its outcome into wholes |
| Each space's Form; the spin winding | DERIVABLE or OBSERVATION decides | The Geometry; Granularity (which winding, G50) |
| Each search's exposure, response, confidence construction; the zero-event Poisson model | IMPORT | The Collapse's odds could carry production (insight 46, candidate) |
| ODDS-1 | DERIVABLE (DERIVED on UNTRACED premises) | The Collapse (C11) |
| The options of an encounter | DERIVABLE candidate (n1) | The Collapse (C62), with Granularity's filter |
| The charge-coupling family | DERIVABLE or OBSERVATION decides (selected) | The Geometry (Y29) |
| Special relativity at a place (equal fall) | IMPORT, reduced in Document 6 | Neither (clocks and rulers) |
| λ_G | OBSERVATION decides (AN-9) | Neither |
| OCCUPY | JUST IS candidate (with C26, the author's prose hint C2) or DERIVABLE | The Collapse (the wave nonzero on the options) |
| The 26-dimension direction | HINT | n/a |
| How the Collapse works | JUST IS (out of scope, registry 2.1) | The Collapse, out of scope |

Unreviewed laws and imports the results rest on: AS-P11 (3.5's reading, 3.6), SA-5 with A3-M (3.7 (iii), (iv)), H-ADD (3.4 (ii)) UNTRACED; the listing's assignments and the searches' reductions IMPORT. None for 3.1 to 3.3 or 3.8. No formula of general relativity; nothing from the first paper.

## The audit of the page's own Lean (BUILD_COMMON_v2, item 1; by reading, nothing built)

Full table on the page, Appendix C. The page holds no general statement of its own. Over the statements held here: **ON CHAIN 2** (`R_production_map`, `R_lower_bound`: the definitions n1 names); **STEP 0**; **DUPLICATE 0**; **SPECIFIC 11** named statements (`five_mode_counts`, `dictionaries_in_box`, `extended_composition`, `partner_floors`, `xi_cc_squeeze`, `partner_thresholds`, `s065_combination`, `Split.P4.yield`, `P4Yield.fits_shift`, `k_X_orth`, `wc_X_ok`; general forms named: c6, C1, `Pilot.Lin`, `Candidate`) plus one generated class (the two search entries' certificates, instances of `Certifies`); **UNUSED 1** (`nearest_distances`). Cited and not held: `exposure_excludes`, `no_finite_exposure` (SPECIFIC, retired), `poisson_x90` (UNUSED), `pattern-overview`'s verdicts. First verdicts for the cards the page waits on (minimum-chain audit): c6 WRITE (short; ⟹ is `mode_floor_le_energy`, ⟸ composes `single_mode_realizable`); c8 WRITE at its holder; `sum_fixes_no_part` in scratch (freeze and place); `build_particle` WRITE at its holder.

## Candidate insights (BUILD_COMMON_v2, item 2)

1. **The seven empty supports sort by object, and two general statements cover them.** (ii) is the Collapse alone (kept totals: A3 item 5 with ROLLS-OCCUR, `no_outcome_without_totals`); (i), (v), (vi), (vii) are Granularity's admission and each Form's floor, cone or winding (a support outside the admitted image); (iii), (iv) are the kept energy and momentum totals with SA-5 (C1). `fractionalSignal`'s form ("off the admitted image, production measure zero") stated for every space would carry (i), (v) to (vii) at once, and `no_outcome_without_totals` with `empty_signal` carries (ii). Status: candidate (by reading the carriers). Rows: R748, R224, R627.
2. **The author's two reasons why the known particles are the ones we know (msg_44, item 5) are one property of the Collapse plus X-g.** (a) "easy to get to at low energies" is the production map with an encounter as the input (C62, insight 46); (b) "stable" is D-2 with the candidate itself as the input: its separating options are the same map's outcomes; the converse of (b) adds OCCUPY. So n1 and n5 close together once C62 and X-g close. Status: candidate (extends insight 46 to stability). Rows: R738, R739, R224, R787, R099, R436.
3. **R463 (MODAL-REALIZABLE) and R729 (FLOOR-EVERY-SET) may be one statement.** The charm page's "least attainable electric energy with given circulations is Σ ω_n |a r_n|" is c6 (i) read as an attained infimum. And c6's ⟸ is a composition of `single_mode_realizable` over the modes with one excess put into one mode. Status: DERIVED by reading the two statements. Rows: R463, R729.
4. **Lepton number is not among A3 item 5's kept totals** (the axiom lists charge and the signed baryon number). So no statement on file empties a channel that changes only the lepton number or the lepton flavour; whether a collapse keeps them is not yet understood, and the μ⁺ → e⁺γ and neutrinoless double-beta searches are the observations that bear on it. Status: DERIVED by reading A3 item 5 (the list); the question a candidate. No law is proposed. Rows: none (a new owed question for the axioms' holder).
5. **The census already chose the Ξcc⁺ uncertainty.** `census.csv` carries 0.9486832980505138 MeV (3/√10, the listing's own combination) in both directions where the listing prints ± 0.9 MeV; R3's question to `lib-anchors` is partly answered by the census build. Status: DERIVED by reading the census file. Rows: none.
6. **Already on file, cited, not new:** central insights 46 (n1), 10 (n2), 9 (n3), 12 (the floor), 41 (the forward map behind every deciding observation), 6 (the Collapse keeps every total; workings out of scope); `pattern-charge` candidate 1 (separated fractions excluded by Granularity alone: E4 here); `pattern-overview` candidate 6 (n3 (a) = ODDS-1 + X-g).

## Object properties (BUILD_COMMON_v2, item 3)

32 rows in `OBJECT_PROPERTIES.json`: the Collapse 15 (out of scope; keeps charge and signed baryon number; ROLLS-OCCUR; zero chance for options with other totals; keeps energy and momentum totals; groups its outcome into wholes; odds as share of physical volume; production given the input whole; stability; OCCUPY; the history set; zero odds for a separated fraction on D-SPACE; a kept total does not keep each piece; an observation is a collapse; at once), Granularity 7 (every whole step; s = ħ; TRIP-DOMAIN; the energy floor; admission on five spaces; admissible fillings; the spin winding), the Geometry 10 (seven spaces with "+"; the electric modal coordinates; energy as a sum over modes; AS-P11; the restriction of one history; the fall from the clocks; the charge-coupling family; the overlap's data with light; the forward map to a tag; where separating options sit). Each names its ledger row.

## Rebuilds (BUILD_COMMON_v2, item 4)

No earlier page of this id exists. The sources: The Seven Spaces §3.4 (its second paragraph is the author's approved prose; it is a worked example and is not carried here until his yes, R2); the agreed appendix III-search (III-SEARCH, III-PRED, Appendices C and D: an assistant's text, HINT or IMPORT until rebuilt). The page's 7.6 maps every part to where it went. Where the earlier pages said more or less than today's carriers: L1 (two thresholds shown to six and eight digits without saying so; exact sums 8186.85208943 MeV and 4036.4654219 MeV on the paragraph's own inputs, R3), L2 (a reserved word used of wholes, in the approved paragraph: for the word check), L3 (III-PRED's "no finite exposure ... excludes the full surviving family" says more than today's carriers: no family's rates are computed), L4 (the Ξcc⁺ "absent from the table": true of the 41-name roster only), L5 (ln 10 printed to nine digits; exact, and the instance is retired). Stronger than the appendix, not weaker: the empty regions for charge and baryon number now rest on A3 item 5 (AXIOM) instead of UNTRACED and IMPORT laws, the threshold on C1 instead of RP premise 2. Nothing published changes here.

## The checks (outputs in `reviews\BUILD-bsm-new-particles_work\`)

- `tools\check.py`: **PROBLEMS 0** (19 public Lean links at their release tags, each a declaration at its line named in its row; 88 ids, every in-page link resolves; no message number; words: 0 failed; no worked-example block, no toy box; 18 quotations of the author found in his archives; 17 local Lean names and checked-draft names at their lines; the three held cards named in their holders' specifications; no approved prose carried; 7 quotations of files found). `CHECKS_check.txt`.
- `build.py` self-check: every census number on the page tallied from census edition 5 and equal (`census_numbers.txt`).
- `check_words.py`: 0 in our own sentences; 4 places in Lean names (the id `wf-born-rule` in links, not a word of ours). `CHECKS_words.txt`.
- `check_numbers.py`: FAILED groups APPROX 0, CHOICE 4, VALUE 16, each read. After rewording four (one place, one fixed amount, one observer, one surface), what stays: CHOICE "two values" ×2 (the hypothesis of c8, u − d = 1, general over every u, d), "three objects" ×2 (the theory's three objects, a label); VALUE "k = 1", "k = 2" (names of the spin windings on file), "−0.0" (the census's printing), "u − d = 1" ×2 (c8's hypothesis), "0.9" ×3 and "0.9486832980505138" ×2 (observations, the listing's and the census's), "q_r = 0", "m = 0" ×2 (step 0 is the class's definition), "n = 1, 2, …" (mode labels). `CHECKS_numbers.txt`.
- `check_L.py`: one mention of L, beside the sentence that there is no difference between inside and outside L (the electric Form's cycle length, written L in its carrier, is named in words on this page). `CHECKS_L.md`.
- `check_local_links.py`: 95 local links, 19 web links, 0 problems (run after this hand-back and the two json files were written). `CHECKS_links.txt`.
- Renders, light and dark, of ten blocks (`renders\`), looked at: the top, the established-physics block, Pictures A to D, 3.3, 3.7, Section 5, Appendix C. Changed after looking: Picture A's lithium label moved below its axis (it ran off the right edge) and the rows spaced; Picture B's closing line moved below the axis (the floor lines crossed it); Picture D's search column narrowed into two lines (it ran off the right edge).

## For the author

This page says what a new particle is in your theory before anyone sees one: a value one of the seven spaces allows that no particle on the list uses. There are endlessly many such places (on the electric space alone, every whole charge beyond ±2 has its wave), and the page lists, space by space, the observation that would fill each. It also says exactly which outcomes can never happen, because a collapse keeps what it keeps: no change of charge, no change of the signed baryon number, no daughters heavier in rest energy than what is available. What the theory cannot say yet is how often a collision lands in an unused place, so a search that finds nothing excludes no family yet; your two reasons why we see the particles we see (easy to reach, stable) both wait on that one property of the Collapse. One thing for you to know, nothing to answer: lepton number is not on the list of totals your axiom keeps, so nothing on file forbids μ⁺ → e⁺γ; the searches that found none are constraints. The one decision that is yours (R2): the five-mode electric search with its two partners, carried in your approved paragraph of §3.4, is a worked example; it is out of the page until you say yes to it by name.

## For Codex (the division of `CODEX_CLAUDE_DIVISION.md`)

c6 `modal_spectrum_realizable` (pure mathematics; at its holder `space-charge`, after the hold); a2 (the candidate cells at census edition 5 with bases, from `LEAN\patterns\quarks\evidence\census-ed5\`); a4 (the search register, every digit at its source); a1's docstrings in draft; the final code of Pictures A to D. Sources: the SPEC and the files its rows name.

## Tokens

About 300,000 tokens of context in this run, as best I can tell (about 450 KB read: the brief, BUILD_COMMON_v2, PROOF_GATE, GR_PROMPT, THEORY_COMMON, T7 and the standing additions, the template, BUILD-DOC11; the SPEC whole; `pattern-overview`'s hand-back and the two other hand-backs' candidate sections; the built pages' points cited, by program; the register's and ledgers' rows by program; the central insights' list and entries 12, 41, 46; III-search's III-PRED and Appendix D; the census README's candidate section; the census rows by program; the Lean declarations by search; then the page, about 152 KB, written in parts).

## Files

- `TR\docs\bsm-new-particles\bsm-new-particles.html` (built) and `parts\p00_head.html` to `p12_tail.html`
- `TR\docs\bsm-new-particles\OPEN_PROOFS.json`, `OBJECT_PROPERTIES.json`
- `TR\docs\bsm-new-particles\tools\` (`build.py`, `check.py`, `render.py`, `pagetext.py`, `readme.txt`)
- `TR\docs\bsm-new-particles\reviews\BUILD-bsm-new-particles_work\` (`CHECKS_check.txt`, `CHECKS_words.txt`, `CHECKS_numbers.txt`, `CHECKS_links.txt`, `CHECKS_L.md`, `census_numbers.txt`, `renders\`)
