# BUILD-attr-antiparticle · hand-back (wave 4, a rebuild in the new form)

**State:** DONE (first pass), Sunday 6 December 2026, started 12:07 PST, written 12:38 PST (by `date`). THEORY_COMMON read; GR_PROMPT.md read (the page touches the clock rate, A3.1, A3.2, the causal boundary of each observer and equal fall); PROOF_GATE read; BUILD_WAVE_1_MESSAGE and BUILD_COMMON_v2 read whole. The page `docs\attr-antiparticle\attr-antiparticle.html` is built from `parts\` by `tools\build.py`, in the article template's order (claim box C1 to C11; header; the block on established physics, E1 to E7; Sections 1 to 7; Appendices A to D; five pictures, one animated). It derives nothing new and proves nothing new: every result is cited from its carrier at the carrier's strength. `OPEN_PROOFS.json` (20 rows) and `OBJECT_PROPERTIES.json` (26 rows) written. All checks clean (below); rendered in light and dark and looked at. No sub-agent spawned; no file outside `docs\attr-antiparticle\` changed; no Lean written (the author holds every proof until all waves are built), no `lake`, no push. NEXT: the independent review of the page (T8); the batch freeze of C1 and C3 (C2 at `object-collapse`); the project manager's publication of the antiparticle Lean.

Paths below are under `TR\docs\attr-antiparticle\` unless they start with a drive letter.

## The title, and why it is that strong

- H1: the author's index line, **What tells a particle from its antiparticle: baryon number, isospin and signed flavour**.
- Working title, the SPEC's Part F word for word: *What Tells a Particle from Its Antiparticle: Every Whole on the Seven Internal Spaces Has an Exact Reversal of Its Charge at Equal Energy, Existing Exactly When the Whole Does; With G4's Imaginary Distance the Antiparticle Has Six Readings, of Which Annihilation Keeps Only Those with Opposite Charge and Equal Energy; the Charge Space Has Room for Baryon Number, Isospin and Signed Flavour.*
- Why that strong: "every whole ... exact reversal ... equal energy" is E1 (`twice`, `charge_odd`, `stores_even`, every whole, every c, f; reviewed, not public); "existing exactly when the whole does" is `conjugate_trip` (every two families of routes); "six readings" is `reversal_readings` (readings 1 to 5, general in μ, ω, κ, X, V, y) with reading 6 stopped at its readout; "annihilation keeps only those with opposite charge and equal energy" is `signed_content` (every index, general, no untraced premise in the equivalence itself); "room" is C3 `modal_room_general` (every family W, every k). Nothing stronger is carried today: which reading is physical is not yet understood (result 9); the room is not carrying (CHECK_ap1 D1); annihilation is not generated (ANTI-P2 R8).

## Each claim with its carriers

| Claim | Statement (short) | Carriers, with status |
|---|---|---|
| C1 (3.1) | 𝒞 involution, Q reversed, every store and the rest amount kept; the conjugate partner's readings; equal energy does not select 𝒞 | `reverse`, `twice`, `charge_odd`, `stores_even`, `rest_even`, `rest_with_interaction_even`, `electric_family_sum` (S4 / ANTI-P, reviewed, not public); `anti_twice`, `anti_charge`, `anti_colour`, `anti_flavour`, `anti_rest` (ANTI-P, reviewed, not public); AS-E02 of the earlier page (derived there, CHECK_ap1 D4, RECHECK; no Lean) |
| C2 (3.2) | partner exists iff the whole does; conjugation keeps the domains; one factor iff real; an added return z | `conjugate_trip`, `one_changed_joint_factor`, `conjugate_domains`, `extra_turn`, `extra_space_tests` (ANTI-P2, reviewed, not public); `domain_tests_general` (attr-standing-waves draft, AGREE; scratch) |
| C3 (3.3) | continuation of any set of coordinates: bilinear readings flip, sizes kept; trips | C1 `continued_readings_general` (GeneralBatch1 fix 4, AGREE AFTER CORRECTION D5 applied; scratch); `continued_cycle`, `continued_length_trip`, `added_direction`, `spectator_readout`, `two_squares`, `partial_rotation` (ANTI-P2); instances `plane_test`, `diagonal_test` |
| C4 (3.4) | the six readings | `reversal_readings` (build-particle-overview draft, AGREE, GENERAL; scratch) with `continued_real_clock`, `continued_joint_clock`, `hermitian_real_clock`, `one_coordinate` (ANTI-P2); result 9 quoted from PRINCIPLES_DRAFT_v0.6 |
| C5 (3.5) | the annihilation test; neither (−q, −E) nor (iq, E) | `signed_content`, `neither_meets_both` (ANTI-P2); OC-32 (OBSERVED); A3.1 |
| C6 (3.6) | a = incoming − B − e; a = e, ωk = e/J; ωk fixes (ω, k) only up to z; the real-clock factor | `creation_and_annihilation`, `clocks_from_e6`, `equivalent_clocks`, `joint_rate_real` (ANTI-P2), `real_clock_factor` (ANTI-P); A3.1, A3.2 |
| C7 (3.7) | kept totals; absence allowed; light-only condition at every frame; −1 against ±i; the stop | `collapse_keeps_of_conservation` (reviewed, CHECK-LIB-ROLLS-OCCUR-AT; not public), `separate_totals_kept` (not public, no review), C2 `kept_totals_allow_absence` (held by object-collapse OC-2; scratch, R332 ALREADY), `empty_output_requires_empty_input`, `light_label_every_frame`, `creation_sum`, `squares_or_amplitudes`, `odd_partner_sum`, `control_half` (ANTI-P2); the stop quoted from the particle-patterns README (R8) |
| C8 (3.8) | pair product by placement; orbital readings; M² = (−1)^l; two QED pieces without QED | `readings`, `odd_pair_orbital`, `odd_ground_verdict`, `phase_on_wave` (ANTI-P2), `mirror_square`, `s4_reversal_on_mturn` (ANTI-P), `ratio_and_no_preference_give_odd` (TPP-1, no review on file); PQC-1 quoted |
| C9 (3.9) | a co-located pair is on one side of every observer's own surface | `common_base_side` (ANTI-P2), `own_length_surface_of_every_observer` (Document 10, public, REV-9/REV-10) |
| C10 (3.10) | room for every additive sign; zero mixing as built; baryon number kept by axiom | C3 `modal_room_general` (GeneralBatch1 fix 4, AGREE AFTER CORRECTION D7 applied; scratch) on `circular_witness` (public, reviewed); `oscillator_invariants` (public, reviewed); `Pilot.Closed.E_VAR_phase` (public, no review); A3 item 5 quoted; instance `roster_room` |
| C11 (3.11) | the separating-pair test; applied to n, n̄ | `existing_readings_carry_iff`, `separating_pair_iff` (attr-standing-waves draft, AGREE; scratch; R424 ALREADY as a call of `factors_on_fibres`); Cork et al. 1956 (OBSERVED); RECHECK_ap1 (the receiver reads the total alone); CHECK_ap1 quoted |
| E1 to E7 | CPT pairing; pair parity −1; C as an operation; baryon number accidental; neutral oscillation; GR-UNIVERSAL; GR1 | as the SPEC's block, each with its five parts; E7 on Document 6, 3.5 (ii), (iv) |

## Where the page says less than a carrier, or differs from the SPEC (rule 9: in so many words)

No place where the page writes a result weaker than its carrier. Differences from the SPEC, each with its reason:

1. **C1 and C3 are proved in scratch, not "to write".** The SPEC (5 December) lists them in list (c) as Lean to write; on file they are drafted in `general-batch-1\codex_draft\GeneralBatch1.lean`, section ANTI, checked (CHECK-DRAFT-GENERAL-BATCH-1: declarations 11 and 13, AGREE AFTER CORRECTION) with the corrections D5 to D8 applied in fix 4 (the draft compiles in the patterns root, exit 0, standard axioms). The page cites them PROVED IN SCRATCH. C3 is over every type W, wider than the card's finite W (said on the page). Not re-checked after fix 4: listed.
2. **E_VAR_phase is stated at the Lean's strength.** The SPEC's card note says "one mode under the coupling"; the proved statement `Pilot.Faithful.E_VAR_phase` (Pilot/R/Charge.lean, line 103) carries every modal circulation J_n constant under EQP4. The page states every mode. For the reviewer: check this reading.
3. **3.2 (ii), conjugation on every finite index.** The SPEC states it as (G) with Lean E2; the Lean on file is the seven-space instance. The page states the general form as a one-line substitution into `domain_tests_general` (J ↦ −J), not yet a Lean line, and lists it (OPEN_PROOFS AAP04, R264). Same content, honestly labelled.
4. **3.7 (i) "on each space separately".** The page states it as `collapse_keeps_of_conservation` applied to a reading on one space alone (a substitution) and `separate_totals_kept` at its own strength (phase maps). Same content as the SPEC.
5. **R6's sentence not quoted.** The SPEC quotes "An extra occupied direction needs an identified attribute" (R6); I did not find it in the README's R6 by reading, so the page paraphrases the README's own R6 line (its attribute, unit, returns and signature not yet understood). No content lost.
6. **Message numbers.** The SPEC's "(msg_1408: a general result on file decides)" is written without the number (the page's check forbids message numbers); the author's quotes carry their dates.
7. **ALPHA-g 2023** is cited as AN-9 has it ("to about 20 per cent", named, not on disk); the particle-patterns README's printed value is not used (its reduction is IMPORT and the file is not on disk).
8. **Added, not in the SPEC:** a note in 3.8 that L there is the orbital degree, not the length L (the proof gate's L audit); the observed pion channel of proton–antiproton pairs in 3.7 (from the README's R7); 2.11's point is given a 3.11 so the numbering runs in step.

## Owed items, with holders

- C1, C3: freeze, independent review of the corrected draft, placement (the batch after every first pass; the patterns root's Lean writer). C2: the same at `object-collapse` (OC-2; R332).
- The one-line conjugation corollary on every finite index: `attr-standing-waves` (C3), when `domain_tests_general` is placed (R264).
- Publication of `ParticlePatterns` (Reversal, AntiParity, AntiParityDecide, TwoPhotonParity) and of `ConservationAxiom`, `TotalsKept`: the project manager (R514).
- Physics derivations (a9): C1, C3, the headlines of E1, E5, E6, E7 (after the freeze).
- Not yet understood, tasks or observations (OPEN_PROOFS AAP06 to AAP19): the decoders on continued coordinates; which reading is physical (R460); which placement of i (DO-17); ENERGY-CLOCK; G-EVENT, PIECE-ROUTES, PERSISTENCE at G-CUT, JOINT-HISTORY; LINEAR-ASSEMBLY, LIGHT-EMPTY; ACTION-FREQUENCY; equation (1) and AS-P11 (the proton's halves against thirds); which wave belongs to each tagged hadron and what moves a neutral sign (`attr-mixing`); an added direction's attribute; M-TURN, PAIR-PHYS, ODD-LINE; EL-P5's one home (the controller).
- Reviews on file missing: `separate_totals_kept` (TotalsKept, no review); `ratio_and_no_preference_give_odd` (TPP-1, no review on file); `Pilot.Closed.E_VAR_phase` (public, no review).

## The Lean audit (the statements this document holds; by reading, no build)

Held here: the antiparticle unit's statements of `ParticlePatterns` (Reversal's reversal theorems with S4, AntiParity, AntiParityDecide, TwoPhotonParity) that the page cites, and the drafts' C1, C3 with their tests. Held elsewhere and not audited here: `collapse_keeps_of_conservation`, `separate_totals_kept`, `weightedTotal`, `Conservation`, C2 (`object-collapse`); `domain_tests_general`, `existing_readings_carry_iff`, `separating_pair_iff` (`attr-standing-waves`); `reversal_readings` (`build-particle-overview`); `own_length_surface_of_every_observer` (Document 10); `oscillator_invariants`, `circular_witness`, `E_VAR_phase` (the charge documents).

| Statement | Verdict | Note |
|---|---|---|
| `continued_readings_general` (C1), `modal_room_general` (C3) | ON CHAIN (2) | C3, C4; C10, C11 |
| `twice`, `charge_odd`, `stores_even`, `rest_even`, `rest_with_interaction_even`, `electric_family_sum` | ON CHAIN (6) | C1 (3.1 (i) to (iv)) |
| `anti_twice`, `anti_charge`, `anti_colour`, `anti_flavour`, `anti_rest` | ON CHAIN (5) | 3.1 (v): a second exact reversal at equal energy, so energy does not select 𝒞 (E3) |
| `conjugate_trip`, `one_changed_joint_factor` | ON CHAIN (2) | C2 |
| `continued_cycle`, `continued_length_trip`, `added_direction`, `spectator_readout` | ON CHAIN (4) | 3.3 (ii), (iii); reading 5; C11 |
| `one_coordinate`, `continued_real_clock`, `hermitian_real_clock`, `continued_joint_clock` | ON CHAIN (4) | readings 2 to 4 through `reversal_readings`; their circulation clauses are instances of C1 (K5a, K5b), their energy clauses are not |
| `signed_content`, `neither_meets_both` | ON CHAIN (2) | C5 |
| `creation_and_annihilation`, `clocks_from_e6`, `equivalent_clocks`, `real_clock_factor` | ON CHAIN (4) | C6; `real_clock_factor` answers objection A2 |
| `empty_output_requires_empty_input`, `light_label_every_frame`, `creation_sum`, `squares_or_amplitudes`, `odd_partner_sum`, `control_half` | ON CHAIN (6) | C7 |
| `readings`, `odd_pair_orbital`, `mirror_square`, `s4_reversal_on_mturn`, `phase_on_wave`, `ratio_and_no_preference_give_odd` | ON CHAIN (6) | C8 |
| `common_base_side` | ON CHAIN (1) | C9 (one line: a substitution; kept as the named step) |
| `joint_rate_real` | DUPLICATE | `equivalent_clocks` at z = i with the energy unfolded |
| `two_squares` | DUPLICATE | C1 at one real coordinate; for complex z one line of algebra |
| `partial_rotation` | DUPLICATE (pending) | C1's diagonal case (`diagonal_test`) on a subtype, not yet shown (the check's S3, S5) |
| `pair_absence_test` | DUPLICATE | the same proposition as the library's `signed_total_allows_pair_absence` (KB3); both replaced by C2 |
| `conjugate_domains`, `extra_turn`, `extra_space_tests` | SPECIFIC (3) | seven spaces; general form `domain_tests_general` with the corollary J ↦ −J (and ι ⊕ one added space for the last two), owed |
| `odd_ground_verdict` | SPECIFIC | L = 0; general form `odd_pair_orbital` |
| `plane_test`, `diagonal_test` | SPECIFIC (2) | instances of C1 (the check's W and I) |
| `roster_room` | SPECIFIC | the 41 listed rows; general form C3; a constraint check |
| `boundary_example` | UNUSED | SPECIFIC too (−44 from the older pages); replaced by Document 11's general statements; carries nothing |

Numbers: ON CHAIN 42, STEP 0, DUPLICATE 4, SPECIFIC 7, UNUSED 1 (54 statements audited).

## Every premise the page uses, labelled, and whether the Granularity or the Collapse could carry it

| Premise | Label | Granularity or the Collapse? |
|---|---|---|
| A2, seven internal spaces | JUST IS (registry 1.1 to 1.7, the fundamental attributes) | — |
| A3.1, A3.2 (conservation as each observer reads it) | JUST IS (axiom A3; insight 1) | **the Collapse obeys conservation** (registry 2.1) |
| A3 item 5 (charge and the signed baryon total kept in every collapse) | JUST IS (axiom); its consequence DERIVED (`collapse_keeps_of_conservation`) | **the Collapse**: it is a property of the Collapse (insight 6) |
| G1, only standing waves exist | JUST IS as an axiom today; DERIVABLE by the author's word | **Granularity** (insight 5) |
| G4, one distance imaginary | HINT behind a central principle; DERIVABLE candidate (which distance: OBSERVATION decides) | the Geometry; **Granularity** (which continued waves are admissible) |
| The Forms AS-P03 to AS-P09 | DERIVABLE (each space's selector) | the Geometry |
| AS-P11 (the antiparticle is 𝒞w; label modes are hadron numbers) | OBSERVATION decides (a mode-resolved reading on a tagged proton) | **Granularity** (the sharp spectra) and **the Collapse** (the preparation of a tagged whole) |
| EL-P5 | DERIVABLE (a definition, two holders) | the Geometry |
| Equation (1) | OBSERVATION decides | **Granularity** of the charge space |
| QUADRATIC-READOUT, SIGNED-ATTRIBUTES | DERIVABLE candidate from the Geometry; OBSERVATION decides between equal-|q|, equal-E readings | the Geometry |
| ACTION-FREQUENCY | DERIVABLE candidate | **Granularity** (the action of a whole turn) with the Geometry's clock |
| R-ANTI, PRODUCT-RETURN | DERIVABLE candidates | the Geometry; **Granularity** (PRODUCT-RETURN is the joint admission) |
| COLLAPSE-FORM, ATTR-READ | DERIVABLE candidates | **the Collapse** (its object) |
| LINEAR-ASSEMBLY, LIGHT-EMPTY | DERIVABLE candidates | the Geometry (superposition, light's Form); **the Collapse**'s incoming history |
| JOINT-HISTORY, G-EVENT, PIECE-ROUTES | DERIVABLE candidates | **Granularity** (the joint options) and **the Collapse** (its object); the draw out of scope |
| PERSISTENCE | JUST IS candidate (the author's premise) | **Granularity** to **the Collapse** (G-CUT) |
| COLLAPSE-DEF's definitions | DEFINITION | **the Collapse** |
| M-TURN, PAIR-PHYS, ODD-LINE | DERIVABLE candidates; OBSERVATION decides (DO-17) | the Geometry (spin mirror); **the Collapse** (the transition) |
| The classifications B, I₃, S, C, B′; L10; L12; QED-PARITY; P2 | IMPORT (comparison side, except P2, which carries TPP-1's two-photon step as a definition) | — |
| OC-8, OC-32, Cork et al. 1956, CPLEAR, KTeV, BABAR, CDF | OBSERVATION (through their reductions) | — |

Unreviewed laws or imports a result rests on: G4's wording (a central principle, not derived from the objects); P2 for the two-photon step of 3.8 (IMPORT, stated as a definition). Law list on the page (7.4).

## Candidate insights

1. **One missing step serves many places: the decoders on continued coordinates** (QUADRATIC-READOUT, SIGNED-ATTRIBUTES). It decides readings 2 to 4, the exclusions of 3.5, result 9, the anti-up's reading in `quark-up` 3.10 and the register's ANTI-REVERSAL (R460, waited on by `quark-attributes`, `space-inertia`). Status: candidate. Rows: AAP06, AAP07.
2. **ACTION-FREQUENCY may follow from the standing-wave axiom.** One trip's action is 2πJ on every isometric turn (`attr-standing-waves` C3, `turn_action_general`, scratch); with the trip's phase rate it would give E = Jωk and leave ENERGY-CLOCK as the one open item. Status: candidate. Rows: AAP14, AAP09.
3. **JOINT-HISTORY and LINEAR-ASSEMBLY may be the overlap.** The overlap's data for two waves on M3,1 and on each internal space is SETTLED in the register (R012, OV-0 and OV-1); a pair at one place is the fullest overlap, and its joint incoming history may be a value of that pairing. Status: candidate, not checked. Rows: AAP12, AAP13.
4. **Baryon number over whole histories is on file.** HISTORY-TOTAL (R214, held by `geometry-baryon-constraints`, proved in scratch) extends A3 item 5 to every history of N steps; it would carry 3.10 (iv) over histories as well as each collapse. Status: DERIVED in scratch (R214). Rows: none of this page's open rows; strengthens 3.10 (iv) when placed.
5. **TRIP-DOMAIN bears here too** (R053): whether an added direction needs z = 1 by itself (D-SPACE) or only in the product (D-JOINT) is the same open domain question as in `attr-standing-waves`; one observation (EP-12) would settle both. Status: JUST IS candidate (R053). Rows: AAP04, AAP17.
6. **3.11's test is already a call of a public theorem.** R424 reads `existing_readings_carry_iff` as ALREADY: a call of `factors_on_fibres` (public, particle-reconstruction-lean-proofs v1.2.0). The page could cite the public theorem once one name is chosen. Status: DERIVED (R424). Rows: none.

## Rebuilds: the earlier page against today's carriers (for the next published version)

The earlier page: Particle-and-Antiparticle (version 2.6.0) on the relativity site. Its prose went out under a version's standing go, not the author's approval of its wording (the SPEC's search), so nothing is copied as approved prose.

1. **Less:** it predates G4 (30 November 2026): no continued readings, no annihilation test, no clock from conservation, no parity placements, no boundary between matter and antimatter.
2. **Less:** baryon preservation on every outcome is IMPORT P10 there and its keeping at events "not yet understood"; today it is axiom A3 item 5 with `collapse_keeps_of_conservation`.
3. **Narrower:** the room on 41 rows with five modes; today every family of wholes and every number of labels (C3); the 41 rows are a constraint check.
4. **The same:** exactly zero neutral mixing (now with Lean); the antiparticle operation not selected by energy (AS-E02, no Lean); no new space shown to be needed (now with the general test).
5. **Retired from it** (none used on this page): its comparison with general relativity in the word for a boundary this page does not use, and "a common" one in its scope line; "count" for signed numbers; "flux"; C₀; "process"; "at rest" for observers on a platform; "pull"; "conserved" in formulas first; the gravity paper as a carrier; ANTI-P2 R6's −44 (`boundary_example`, SPECIFIC).

## Checks

- `tools\check.py`: **PROBLEMS 0** (30 public Lean links to 4 declarations, checked against the public clones; 105 working-copy links to 13 files; 0 placeholders; 174 ids unique, all required ids present; E1 to E7 with their five parts; a hypotheses table in each of 3.1 to 3.11; 0 message numbers; the brief's words: 0 in our own sentences, the author's words, the objectors' words, file quotations and Lean names set apart and counted). `reviews\CHECKS_check.txt`.
- `tools\check_quotes.py`: 18 quotations of the author found in his archives; 10 file quotations found on the page and in their files; every `span.fq` on the page is one of them; NOT FOUND 0. `reviews\CHECKS_quotes.txt`.
- `check_words.py`: 1 hit in our own sentences, "count" inside the quotation of A3 item 5 ("Charge and the signed baryon count."), the axiom's own words, marked as a file quotation; 2 in Lean names. `reviews\CHECKS_words.txt`.
- `check_numbers.py`: APPROX 1 (negated: "no step uses ... an approximation"); CHOICE 43, each read: "read by one observer" (a conversion to one observer's units, allowed), "one place" / "at one place" (the co-location hypothesis of 3.9 for every place; established physics' premise as it holds it), "two observers" (a picture and a negation), "three objects" (a name), "three charge modes" and "five charge modes" (equation (1)'s labels, UNTRACED, and the comparison); VALUE 16: observations (S016CMR, BABAR, CDF), L = 0 (the observed ground state and the flagged instance), k = 1 (the ordinary clock in a comparison), the tests n = 2 and k = 4 (instances, listed). None load bearing as a chosen case. `reviews\CHECKS_numbers.txt`.
- `check_local_links.py`: 144 local links, 42 web links, 0 problems. `reviews\CHECKS_links.txt`.
- `check_L.py`: REGION 5 (two in "the singlet at L = 0", where L is the orbital degree; 3.8 now says so beside the no-difference text); FORMULA 14 and OTHER 6, all the orbital L or Lean's L. `reviews\CHECKS_L.md`.
- Render: 17 blocks in light and 17 in dark with headless Edge (`renders\`, `reviews\CHECKS_render.txt`), after the last edit. Looked at: the top and claim box (light), the block on established physics (dark), Figures 1 (light; the animation caught mid-turn), 2 (dark), 3 (dark), 4 (light), 5 (dark, then light after moving a label off a surface line), Section 5's table (dark), 3.7 (dark).
- Every statement against its carrier: read for C1 to C11 and E1 to E7 against the Lean statements printed in Appendix C (dumped by `build.py --dump` and read one by one), the particle-patterns README's ANTI-P and ANTI-P2 sections, CHECK-DRAFT-GENERAL-BATCH-1 section 2, PQC-1's verdict, A3_AND_P0 v0.6 and PRINCIPLES_DRAFT v0.6 (G1, G4, result 9); differences listed above.

## For Codex (THEORY_COMMON 8; not done here)

- None new. C1 (pure mathematics) and C3 (mathematics on the electric Form) are already drafted by Codex and checked; their physics derivations (a9) pass the division test once frozen.

## For the author

The page on what tells a particle from its antiparticle is up as a first pass. It says what the files carry: every particle has an exact mirror on the charge space that reverses its charge and keeps all its energy; with your idea of one distance made imaginary there are six readings of the antiparticle, and your annihilation clue sorts them: the ones with opposite charge and the same energy pass, the others fail only on how the readings are decoded, never on your idea. Conservation fixes the antiparticle's energy and clock rate in a pair, up to where the i sits. Run through Granularity and the Collapse, the totals allow the pair to vanish, and the run stops at named steps before generating annihilation. A boundary between matter and antimatter cannot be one in space and time for a pair at one place; your imaginary internal space is where it could be. The charge space has room for baryon number, isospin and signed flavour, and no new space is shown to be needed. No question.

## Tokens

About 350 000 tokens in all, as best I can tell (most of it reading: the brief files, GR_PROMPT, PROOF_GATE, THEORY_COMMON, the SPEC, the model page's tools and hand-back, the particle-patterns README's ANTI-P and ANTI-P2 sections, the earlier page's sections 1, 3, 14 to 18, the cited Lean statements, the check of GeneralBatch1, the register and the insights at the parts used; and the renders).
