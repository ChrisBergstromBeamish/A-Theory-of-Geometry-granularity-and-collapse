# BUILD-attr-standing-waves · hand-back

**State:** DONE (first pass), Sunday 6 December 2026, started 11:27 PST, written 11:58 PST (by `date`). THEORY_COMMON read; GR_PROMPT.md read (the page touches the fall, the clock rate and A3 through 3.5 and E1); PROOF_GATE read; BUILD_WAVE_1_MESSAGE and BUILD_COMMON_v2 read whole. The page `docs\attr-standing-waves\attr-standing-waves.html` is built from `parts\` by `tools\build.py`, in the article template's order (claim box C1 to C8; header; the block on established physics, E1 to E3; Sections 1 to 7; Appendices A to E, E being the level-3 definitions; five pictures, one animated). It derives nothing new and proves nothing new; every result is cited from its carrier at the carrier's strength. `OPEN_PROOFS.json` (15 rows) and `OBJECT_PROPERTIES.json` (21 rows) written. All checks clean (below); rendered in light and dark and looked at. No sub-agent spawned; no file outside `docs\attr-standing-waves\` changed; no `lake`, no push. NEXT: the independent review of the page (T8); the batch freeze of C1, C2, C3, C5 after every first pass; a3 (the controller).

Paths below are under `TR\docs\attr-standing-waves\` unless they start with a drive letter.

## The title, and why it is that strong

- H1: the author's index line, **How attributes can be explained by standing waves**.
- Working title, the SPEC's F word for word: *Only Standing Waves Exist: On Every Turn Whose Trip Adds Its Action Over ħ, a Wave Exists Exactly When the Turn's Reading Is a Whole Number of ħ, and Each Attribute Is Defined by What It Must Show.* Why that strong: "on every turn whose trip adds its action over ħ" is E1's hypothesis TripPhase at s = ħ, general in s, J and the route family (`wave_exists_iff_wholeTurn`, `wave_exists_iff_int`, PROVED, reviewed); "each attribute is defined by what it must show" is the definitions file's form (DEFINITION). Nothing stronger is carried today: the turn is defined on K_Q and K_S only (the five others prose only, GEO-X-15), C1 (the action on every isometric turn) is proved in scratch, not placed, and the overlap branch of the definition has a type only.

## Each claim with its carriers

| Claim | Statement (short) | Carriers, with status |
|---|---|---|
| C1 | on the axiom, for every s ≠ 0, J, route family: exists ⟺ e^{2πiJ/s} = 1 ⟺ J ∈ sℤ ⟺ unbounded sums; return σ; no wave on loss; s = ħ | E1 `waveExists_iff`, `partialSum_bounded_iff`, `wave_exists_iff_wholeTurn`, `wave_exists_iff_int`, `unbounded_iff_wholeTurn`, `wave_exists_iff_return`, `no_wave_of_lossy` (PROVED, TRIP-1 review, public in particle-reconstruction-lean-proofs); E2 `wholeTurn_iff` and the others (PROVED, public, own review not read); AN-1 |
| C2 | the return alone admits every reading, on every turn: the phase is load bearing | `tripPhase_not_implied_general` (PROVED IN SCRATCH, the draft of 4 December, checked AGREE); electric instance `electric_turn_returns`, `without_tripPhase_every_circulation` (PROVED) |
| C3 | on every complete real inner-product space and isometric turn exp(tD): action of one trip 2πJ, J = Σ⟨P_n, DX_n⟩; with C1, exists ⟺ J ∈ sℤ | `turn_action_general`, `wave_on_isometric_turn` (PROVED IN SCRATCH); K_Q `electric_turn_action`, `electric_whole_turn` (PROVED); K_S: `orbit_generator`, `spin_generator` (scratch), isometry not yet shown; five spaces: goals |
| C4 | an attribute is named by its characteristics; a reading carries it when one function per characteristic shows each | DEFINITION (the definitions file, part 3); `attribute_by_characteristics` restates it (G7) |
| C5 | the approved table, 45 rows 18/7/17/3; the fall rests on M3,1's clocks, so K_G carries G-2 alone | the approved table (DECISION); `clockStep_from_conservation`, `force_on_every_carrier`, `free_path` (PROVED, REV-10, public); Document 6, 3.5 (ii), (iv) |
| C6 | between collapses a complete reading is constant; a change needs a collapse and is whole | `turning_const_of_whole` on `eq_of_isPreconnected_of_mem_zmultiples` (PROVED, placed, not public, no review); the draft's stronger form and `change_requires_collapse` (scratch) |
| C7 | D-SPACE ⟺ every J_a ∈ sℤ; D-JOINT ⟺ ΣJ_a ∈ sℤ; D-SPACE ⟹ D-JOINT; joint only ⟺ …, every finite set of spaces | `domain_tests_general`, `opposite_phase` (scratch); `product_turnFactors` (PROVED), `turnFactor_add`; which domain is physical: not yet understood (EP-12) |
| C8 | Y carried by R on the realized readings ⟺ constant on fibres; total b with 𝓨 holding a value; a new space only by a separating pair; 23 rows sorted | `factors_on_fibres` (PROVED, public, no review on file, with Nonempty target); `existing_readings_carry_iff`, `separating_pair_iff` (scratch); C7 criterion `attribute_by_overlap` (scratch); rows: `combined_rows`, `overlap_rows` (GAP) |
| E1 to E3 | GR1 equal fall; GR1 λ_G = 0; Einstein–Maxwell | as C5; `gc_orientation_ratios`, `ramsey_residual` (PROVED, public, no review on file); `electric_energy_bound`, `single_mode_realizable` (PROVED, reviewed) |

## Where the page says less than a carrier, or differs from the SPEC (rule 9: in so many words)

No place where the page writes a result weaker than its carrier. Differences from the SPEC, each with its reason:

1. **C3 (SPEC 3.3, card C1).** The SPEC states finite-dimensional V; the page states the draft's form, every complete V with bounded D (stronger; the SPEC's V is a case, said so on the page).
2. **C8 (SPEC 3.8, card C5).** The SPEC's unrestricted total-map line has a counterexample with no preparation, an empty 𝓨 and a nonempty 𝓡 (the check's P1). The page states the exact form: on the realized readings with no condition; for a total b, whenever 𝓨 holds a value, which one preparation gives (correction K1). No conclusion about preparations is lost.
3. **C6.** Both forms of C4 are cited (the placed one, s > 0, pairwise equality; the draft's, every s, one integer); one home is the controller's (K5).
4. **TRIP-DOMAIN** is labelled "not yet understood" (its home, the axiom's file) where the SPEC's table says UNTRACED; same content.
5. **The phase of one trip.** The SPEC's list (b) says it is "already asked by space-charge's b2"; the page says, with the check's K8, that it is answered on file as a task (DT-2), not a question.
6. **List a4** (the seven rows of existing readings) is not "solvable now": the criterion is done (C5), the bindings wait on observations not on file (K6; OPEN_PROOFS ASW11).
7. **`tripPhase_not_implied`** (J = 1/2, s = 1) carries nothing on the page; it is listed in 5.3 as SPECIFIC with C2 its replacement (proof gate 9). The same for the seven-space statements of `DomainReadings.lean`, `sevenReturns`, `joint_support`, `separated_electric` (→ C3).
8. **E2's review.** The SPEC says E1, E2 PROVED (TRIP-1) with "E2's own review record not read here"; the page prints E2 as PROVED, REVIEW PENDING with that note.
9. **Public links.** The cited Lean of `CollapseFromObservation` and `Patterns` is public in particle-reconstruction-lean-proofs (0de9212). Its `TripsWholeTurn.lean` differs from the patterns root only in docstrings (the relabelling of 2 December); the build checks every cited statement and line is identical, and the page says so (5.1). As for collapse-velocity: this is the author's other public repository, not lean-proofs; for the project manager: keep, or print as code.
10. **Added, not in the SPEC:** the tests of the unit recomputed (60-digit decimal, π by Machin; every digit agrees with AN-1); `local_on_complete` and `ClosingP1.verdict` cited in 3.1 (b) at their holder's strength; Appendix E is a one-table summary of the definitions file (Part 9 by row), not the whole file (107 kB; it is in the patterns root, not public).

## Owed items, with holders

- a1: freeze, check, place C1, C2, C3, C5 (C5 a call of `factors_on_fibres`), with K1 to K3 where they bear: the batch after every first pass; the patterns root's Lean writer.
- a2: one physics derivation each for E1's headline and C1 to C5 (none on file): after the batch (ASW15).
- a3: the definitions file's G-1 rows restated on Document 6, 3.5 (ii), (iv): the controller (ASW12).
- a4: the seven rows' measured outcomes: observations to bring in (ASW11).
- a5, a6: a new `AXIOM_STANDING_WAVES_v0.6.md` beside v0.5 and a new definitions file on the v0.6 core and `ANCHORS_v0.2.md`: the controller.
- C6 (DT-2): the Geometry's multiplier of one trip; this document with `space-charge` (ASW06).
- C7: the overlap's data, `geometry-where-when-what` 3.5; then the force documents (ASW07).
- C-K_S and the spin turn: pure mathematics, then `space-spin`'s selector (ASW08); the five other turns: the space documents' selectors (ASW09, R055).
- TRIP-DOMAIN: an observation (EP-12) (ASW10, R053).
- C4's one home: the controller (K5).
- Reviews: E2, `turnFactor_add`, `factors_on_fibres`, `gc_orientation_ratios`, `ramsey_residual`, the Pilot's two statements, and the placed `turning_const_of_whole`.

## The Lean audit (the statements this document holds; by reading, no build)

| Statement | Verdict | Note |
|---|---|---|
| `turn_action_general` (C1) | ON CHAIN | C3 |
| `tripPhase_not_implied_general` (C2) | ON CHAIN | C2 |
| `domain_tests_general` (C3) | ON CHAIN | C7; holds `unify-strong` S-2 |
| `existing_readings_carry_iff` (C5) | ON CHAIN | its total-map part DUPLICATES `factors_on_fibres`; its realized-readings part is new |
| `factors_on_fibres` (held here for the series) | ON CHAIN | C8 |
| `change_requires_collapse` | ON CHAIN | C6 |
| `opposite_phase` | ON CHAIN | C7's joint-only reading |
| `overlap` (definition) | ON CHAIN | C7's type |
| `phase_character` | ON CHAIN | C6 step 4 |
| `waveExists_iff`, `partialSum_bounded_iff`, `wave_exists_iff_wholeTurn`, `wave_exists_iff_int`, `unbounded_iff_wholeTurn`, `wave_exists_iff_return`, `no_wave_of_lossy`, `wholeTurn_iff`, `wholeTurn_pos_ge`, `product_turnFactors` | ON CHAIN (10) | C1, C7 |
| `wave_on_isometric_turn`, `shared_action_unit`, `separating_pair_iff` | STEP | each a substitution (one line) |
| `abel_of_eachTrip`, `wholeTurn_iff_nat`, `turnFactor_add`, `orbit_generator` | STEP | used inside one proof, or (orbit_generator) waiting on the spin lift |
| `standing_wave_test`, `signed_and_lossy` | DUPLICATE | bundles of E1 and E2 |
| draft `turning_const_of_whole` | DUPLICATE | of the placed C4, in a stronger form (K5: one home) |
| `attribute_by_overlap` | DUPLICATE | C5 at R = 𝒪 (a call) |
| `tripPhase_not_implied` | SPECIFIC | general form C2 |
| `electric_turn_action`, `electric_whole_turn`, `electric_turn_returns`, `without_tripPhase_every_circulation` | SPECIFIC (K_Q instances) | general forms C1, `wave_on_isometric_turn`, C2; they carry K_Q until C1 and C2 are placed |
| `spin_generator` | SPECIFIC | instance of `orbit_generator` |
| `DSpace`, `ProductReturn`, `dSpace_iff_lattices`, `dJoint_iff_lattice`, `dSpace_imp_dJoint`, `phase_joint_only_iff` (seven spaces) | SPECIFIC (6) | general form C3 |
| the draft's instances `electric_action`, `electric_wave`, `electric_return_only`, `charge_between_events`, `seven_returns`, `named_attribute`, `combined_components` | SPECIFIC (7) | substitutions into the draft's general statements |
| `attribute_by_characteristics`, `edition_inventory`, `transition_circuit`, `sphere_period` | UNUSED (4) | the first restates a definition; the second checks dated numbers; the last two are the Granularity document's G17 to G19, no claim here needs them |
| `phase_from_geometry`, `combined_rows`, `overlap_rows` | open (GAP) | ASW06, ASW11, ASW07 |

Numbers: ON CHAIN 19, STEP 7, DUPLICATE 4, SPECIFIC 19, UNUSED 4; 3 open GAP statements.

## Every premise the page uses, labelled, and whether the Granularity or the Collapse could carry it

| Premise | Label | Granularity or the Collapse? |
|---|---|---|
| The standing-wave axiom (ROUTE-TURN, TRIP-PHASE, EXIST-READING) | JUST IS as an axiom today (AXIOM, the author's "yes"); DERIVABLE by his word ("which we can prove with geometry", C6) | Granularity: its root (insight 5); C-LIFT is the axiom in Granularity's words |
| ANCHOR-EXT | OBSERVATION (provisional) | not on file |
| TRIP-SIGN | DERIVABLE candidate (UNTRACED) | the Geometry's return; not on file |
| AN-1, s = ħ | JUST IS (registry 3.1, anchor); the number IMPORT (SI) | Granularity's unit s* |
| One unit for every space | DERIVABLE by the axiom's reading (AN-1: AXIOM, DEFINED) / HINT (the SPEC): two holders | Granularity (one s*) |
| TURN-a, the Forms | DERIVABLE (each space's selector) | the Geometry |
| TRIP-DOMAIN, completeness at every reading | JUST IS candidate (R053); OBSERVATION decides | **Granularity and the Collapse**: the domain of the admission and of the Collapse's filter |
| PRODUCT-RETURN | DERIVABLE candidate (UNTRACED) | the Geometry (the "+" claims no product) |
| Continuity of J between collapses | DERIVABLE candidate (from the Form) | the Geometry between collapses; **the Collapse** is the only place it can break |
| The readings matched (P5, CC-P04, P4, OPL-0177, GP2, EQP4) | replaced by DECISIONS | — |
| The decisions naming each attribute; the approved table | DECISION | — |
| Registry 1.1 to 1.7 | JUST IS | the end of every chain |
| A3.1, A3.2, A3.4 | JUST IS (axiom A3) | **the Collapse obeys conservation** (registry 2.1) |
| Special relativity at a place (through Document 6) | IMPORT, reduced | not on file |
| L10 | UNTRACED | not on file |
| GP2 to GP4; the electric Form | DERIVABLE (selectors) | the Geometry |
| The overlap's data | DERIVABLE (Part II) | the Geometry; its effect through **the Collapse's odds** (insight 8) |
| The joint wave's existence | DERIVABLE candidate | **Granularity** (admission of joint waves) |
| L5, L6; Lee 2002 through L6 | IMPORT; OBSERVATION through IMPORT | — |
| The author's words | HINT | — |

Unreviewed laws or imports a result rests on: special relativity at a place (IMPORT, reduced), through Document 6, 3.5 (ii), in 3.5 and E1. Law list on the page (7.5).

## Candidate insights

1. **One missing step serves many documents: the Geometry's multiplier of one trip** (C6 here; `space-charge` b2; the Granularity document's C-LIFT; `TripPhase_goal`). One derivation (DT-2) turns every result "proved on TRIP-PHASE" across the space, particle and quark documents into a result on the anchor alone. Status: candidate (HINT: "which we can prove with geometry"). Rows: ASW06.
2. **The return never selects; the phase always does, on every space** (C2 general). Every space document that derives whole units from a turn's return alone is missing TRIP-PHASE, as the electric documents were. Status: DERIVED (C2, scratch). Rows: ASW02; the space documents' whole-unit rows.
3. **TRIP-DOMAIN is one property shared by Granularity and the Collapse, needed in at least six places** (3.6's completeness at every reading, 3.7, Q1d, Q4a, Q4b, SP2, SB1, CL5, the definitions file's D-22, register R298 LONE-SHARE, R301 SEP-ELECTRIC): one observation (EP-12) would settle all of them. Status: JUST IS candidate (R053). Rows: ASW10, ASW05.
4. **Part I's fall result removes the gravitational-coupling space's first reading** (Document 6, 3.5 (ii), (iv)): K_G carries G-2 alone, seven attributes on seven spaces, which answers the author's "more attributes then spaces" for this pair by mathematics. Status: DERIVED (carrier Document 6). Rows: ASW12; `space-gravitational-coupling`, `pattern-gravitational-coupling` a5.
5. **Continuity of each reading between collapses comes from the Form**: it is needed by C4 here and in `space-charge` c4, and is UNTRACED in both; the Geometry's evolution between collapses (each space's wave equation) may carry it once each selector names its Form. Status: candidate. Rows: ASW05.
6. **PRODUCT-RETURN may be the same statement as PROD-OV** (register R013, marked SETTLED by OV-1 (3) with c2): if the whole wave's return is read as the joint configuration's product, C3's D-JOINT premise would be carried. Status: candidate, not checked. Rows: ASW03, ASW10.

## Rebuilds: the earlier page against today's carriers (for the next-release list)

1. Less: the earlier Attributes page's "Why the action phase closes on a whole electric turn" (not yet understood) is today the axiom at full strength, its proof owed as C6.
2. More: "for most of them the documents show that none is needed: they exhibit the existing reading" goes further than today's carriers for the seven rows of existing readings, on which the fibre test is not yet run (no measured outcome per preparation on file). The verdict "for every one of the 31 attributes on the list, no new internal space is shown to be needed" stands.
3. Different carrier, wider class: equal fall, derived there for every store on its centre's clock on G1 (IMPORT) and G2 (UNTRACED), is today carried by the conservation laws for every carrier of energy (Document 6).
4. The same: the test for a new space, DERIVED there, is today PROVED (`factors_on_fibres`), with the nonempty target named.
5. Retired from the earlier pages (none used on the page; the SPEC's PORT lists them): "event horizon"; "orthogonal" of spaces; "count" for the amount of energy; "rule"; "mass" in our own sentences; "pull"; "held at rest"; c for C; "process" (heading 3.17); the gravity paper as a carrier; in What "mass" is made of, f² = 1 − L/r for r > L (fails G4) and O(a²) (fails G3); GF2's comparison "at first order near the Earth".

## Checks

- `tools\check.py`: **PROBLEMS 0** (233 public Lean links to 39 declarations checked against the public clones; 138 working-copy links to 12 files; 0 placeholders; 174 ids unique, all required ids present; E1 to E3 with their five parts; a hypotheses table in each of 3.1 to 3.8; 0 message numbers; the brief's words: 0 in our own sentences, with the approved prose, the author's words and file quotations set apart and counted). `reviews\CHECKS_check.txt`.
- `tools\check_quotes.py`: 37 quotations of the author found in his archives, 17 file quotations found, the approved table's 8 rows (heading and seven spaces) identical to ATTRIBUTES_BY_SPACE §2; NOT FOUND 0. `reviews\CHECKS_quotes.txt`.
- `check_words.py`: 2 hits, both "count" in the author's approved table (SP4 "the baryon count") and its listing in 7.6, his words, listed; 2 in Lean names. `reviews\CHECKS_words.txt`.
- `check_numbers.py`: APPROX 1 (negated: "no approximation"); CHOICE 10, each read: established physics' "one metric" as it holds it, "one place" and "one charge" (any place, any charge), DO-6's "two bodies", the approved table's "two bodies" and "one charge" (his), a picture's description, "the three objects" (a name), "one chosen case" (naming the flagged case); VALUE 16: AN-1's anchor and its tests, qBounce and Lee 2002 (observations), and k = 1/ħ (a slope). None load bearing. `reviews\CHECKS_numbers.txt`.
- `check_local_links.py`: 182 local links, 242 web links, 0 problems. `reviews\CHECKS_links.txt`.
- `check_L.py`: REGION 2, both beside "there is no difference between inside and outside L"; FORMULA 3, OTHER 8 (Lean's L, labels). `reviews\CHECKS_L.md`.
- Render: 17 blocks in light and 17 in dark with headless Edge (`renders\`, `reviews\CHECKS_render.txt`). Looked at: the top and claim box (light), the block on established physics (dark), figures 1 (light), 2 (dark, before and after moving an overlapping label), 3 (light), 4 (dark), 5 (dark), the approved table (dark), 3.1 (light), Section 5 (light, then dark after widening the status column, where a pill overflowed), Appendix E (light). Figure 1's first frame shows the dots; the animation draws the paths, and with reduced motion they show whole.
- Every statement against its carrier: read for C1 to C8 and E1 to E3 against the Lean statements printed in Appendix C, Document 6's 3.5 (ii) and (iv), the definitions file and the check of the draft; differences listed above.

## For Codex (THEORY_COMMON 8; not done here)

- C-K_S (pure mathematics, freeze first): for a complex normed space V, a ℂ-linear N with N ∘ N = id and every real t, cos(t/2)·x + sin(t/2)·(−iNx) = exp(t·(−iN/2))x; for V a complex inner-product space with N self-adjoint, exp(t·(−iN/2)) is an isometry for every t. Sources: GEO-S-5; the draft's `spin_generator`, `turn_action_general`.
- Later, once a pair's overlap data are chosen: the integrability of its pairing on D (the first part of `overlap_rows`).

## For the author

The page on how attributes are explained by standing waves is up as a first pass. It says what the files carry: your axiom, that only standing waves exist, gives whole units of ħ on every turn of every space; coming back to the start is not what selects the whole units, the phase each trip adds is, and that is now shown for every turn, not one case; on every turn that rotates a space's values, one trip's action is 2π times the reading. Each attribute is defined your way ("why is green green"), with your approved table word for word and each row's state. One thing the mathematics settled: the fall of a body comes from the clocks of space and time and the conservation laws, so the gravitational-coupling space carries only its tidal response: seven attributes on seven spaces. Your table's "Two readings" is kept as you approved it and listed. No question: the proof from the Geometry of the trip's phase is a task on file, and whether whole units are needed space by space or only of the whole wave waits on an observation.

## Tokens

About 400 000 tokens in all, as best I can tell (most of it reading: the SPEC, the brief files, GR_PROMPT, the axiom's file, the attributes-by-space and definitions files at the parts used, the check of the draft, the draft's Lean, `TripsWholeTurn.lean` and `Admission.lean` at the lines used, the model build's tools and hand-back, and the renders).
