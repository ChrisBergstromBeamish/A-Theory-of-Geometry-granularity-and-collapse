# BUILD-attr-exclusion · hand-back

**State:** DONE (first pass of the rebuild), Sunday 6 December 2026, started 12:07 PST, written 12:42 PST (by `date`). THEORY_COMMON read; GR_PROMPT.md read (the page's block on established physics names general relativity's reduction of stellar data and the bridge); PROOF_GATE read whole; BUILD_WAVE_1_MESSAGE and BUILD_COMMON_v2 read whole. The page `docs\attr-exclusion\attr-exclusion.html` is built from `parts\` by `tools\build.py`, in the article template's order (claim box C1 to C9; header; the block on established physics, E1 to E3; Sections 1 to 7; Appendices A to D; four pictures, one animated). It derives nothing new and proves nothing new; every result is cited from its carrier at the carrier's strength; no Lean was written (the author holds every proof). `OPEN_PROOFS.json` (29 rows) and `OBJECT_PROPERTIES.json` (21 rows) written. All checks clean (below); rendered in light and dark and looked at. No sub-agent spawned; no file outside `docs\attr-exclusion\` changed; no `lake`, no push. NEXT: the independent review of the page (T8); the batch freeze of C1 to C11 after every first pass; the pure mathematics of 7.10.

Paths below are under `TR\docs\attr-exclusion\` unless they start with a drive letter.

## The title, and why it is that strong

- H1: the index line, **Exclusion and the complete state of two electrons** (it names two electrons, a case by the number test; kept, and said so on the page; it changes only on the author's word).
- Working title, the SPEC's Part F word for word: *Exclusion Needs No Internal Space: Wherever One Sign Holds for All Pairs of a Kind and a Pair With No Direction Is Admissible, Exchange Is a Turn of One Pattern Through 2π, the Sign Is (−1)^{2j}, and No Two Patterns of Half-Integer Spin Share One Complete State.* Why that strong: "wherever one sign holds for all pairs of a kind and a pair with no direction is admissible" is EX-P06 and EX-P07 as hypotheses; under them `kind_character` with `invariant_pair_sign` gives exchange = the 2π turn = (−1)^{2j} on every wave of the kind; `antisymmetric_repeated_zero` gives exclusion; E5 (`existing_readings_carry_iff`) with that sign gives "no new space". All proved in scratch (the corrected draft), none frozen. Nothing stronger is carried: EX-P05 to EX-P07 are UNTRACED and named in every species-wide result.

## Each claim with its carriers

| Claim | Statement (short) | Carriers, with status |
|---|---|---|
| C1 | the wave of N patterns on H^{⊗N}; the sector a character of S_N; Ch1 to Ch4 (DECISION); the test for a new space with R = j, Y = the sign: no new space under EX-P06, EX-P07; one free sign per kind without EX-P07 | E5 `existing_readings_carry_iff` (proved in scratch, attr-standing-waves; register R424, verdict ALREADY through `factors_on_fibres`, public, no review on file); C4 |
| C2 | both signs pass every slot-symmetric equation, the whole-unit test, the M3,1 pairing wherever integrable, and every label-blind class; sectors never mix | `slot_symmetric_commutes`, `class_volumes_add` (scratch); E1 `pair_exchange` (patterns root, not public; reviewed in FORCES-1); E2 `wholeTurn_iff` (public, review pending) |
| C3 | on every direction-free isolated pair: 2j + 1 families, TA = (−1)^{2j}A = R₁(2π)A, none opposite, the same at zero separation, both signs with copy labels | `invariant_pair_sign` (scratch; the SU(2) data as hypotheses); S0 with M1 (GEO-S-5, UNTRACED) |
| C4 | χ = sgn^{2j} from one transposition on a nonzero vector; wholes: (−1)^{N_odd} = (−1)^{2J} | `kind_character`, `block_exchange_sign` (scratch) |
| C5 | exclusion for every N in every basis; the pair norm; the n-th whole-unit lift | `antisymmetric_repeated_zero`, `repeated_state_lift` (scratch); E2 `transition`, `transition_circuit`, `wholeTurn_pos_ge`, `sphere_period`, `complete_action_return` (public, review pending) |
| C6 | winding k: degree |k|, |k| + 1 modes, eigenvalue |k|(|k| + 2), j = |k|/2: carried in part | GRN-40 (odd degrees' eigenvalues; DERIVED there on UNTRACED premises; Lean only `Mode.factor`, a definition); goals `round_character_spectrum_goal`, `round_character_multiplicity_goal` (frozen, not proved; R275) |
| C7 | exterior dimensions, det = 1, (2ℓ + 1)(2j + 1), the sectors, η(−1)^ℓ; the filling lemma; the channel's E₋, its derivative > 0, E₊ = N s ω₀ | `filled_family` (scratch, on the SU(2) character fact as a hypothesis); `channel_filling` (scratch; one distance coordinate, SPECIFIC) |
| C8 | (i) invariant free wave constant, zero action; (ii) zero-mean waves in both sectors; (iii) no map from a half-integer source; (ii′) J-clause: GAP | `release_route_stops` (scratch, one GAP: the lemma `coupling`) |
| C9 | p_LR = (1 − η|⟨a, b⟩|²)/2; at full overlap 1, 0, w | `two_port_share` (scratch, on EX-P11) |
| E1 to E3 | spin–statistics; symmetrization; general relativity (no claim on the largest amount of energy) | as C3, C4; C2; `channel_filling`, `bridge_between_two_places` (public, reviewed) |

## Where the page says less than a carrier, or differs from the SPEC (rule 9: in so many words)

No place where the page writes a result weaker than its carrier. Differences from the SPEC, each with its reason:

1. **3.6 (C6), less than the SPEC's sentence, at the carrier's strength.** The SPEC wrote "for odd k, GRN-40 (ℓ = 1, 3, 5, …; a call)". GRN-40 holds the eigenvalues ℓ(ℓ + 2) of the odd degrees (the band of winding 1); it does not hold the number of lowest modes of each odd winding, nor j = |k|/2 as a multiplicity. The page says "carried in part" and names the goals that would carry every k. The SPEC's sentence said more than its carrier; the general premise of general relativity is not involved. For the author: listed below.
2. **3.8 (ii′), the total-J clause.** The SPEC states it as part of 3.8 (ii); the draft's statement is a GAP (true where recomputed, not proved). The page states it, labels it the GAP and says it is not proved; (ii) without the J-clause (the kept mean) is proved. The earlier page's case (J = 1, the doublet) is a published derivation, not a Lean carrier.
3. **3.5, the antisymmetric occupation "1 on each of N distinct states"** rests on the one-body determinant identity (the check's D9), not proved; the page says so.
4. **3.3's third-centre boundary class** is not drafted (D8); the page says so and illustrates it with a toy calculation (T2).
5. **3.7's channel**: the SPEC states it for every D and every lattice (after SERIES-ALIGN-3); the draft proves D = 1. The page states the general form with status "owed" and flags the drafted channel SPECIFIC (5.3).
6. **The prose points are numbered in step with 3.k** (the template's reading 1): the SPEC's 2.6 and 2.7 are the page's 2.7; its 2.8 is 2.9; its 2.9 is 2.8 with 7.2; 2.6 is new prose for 3.6.
7. **E3** (the SPEC's item 3 on general relativity) is written as a five-part entry; its part 3 cites `bridge_between_two_places` (public, reviewed) as the carrier through which each observer's reading would be taken: an addition, carrying no claim here.
8. **`complete_action_return`** is cited only beside GRN-42 (one wave of action n·s); the proof register marks its gate INSTANCE; nothing rests on it alone.
9. **Added, not in the SPEC:** the six toy calculations recomputed (a6; exact arithmetic, and 60 digits for the channel; every digit the earlier page printed is a display rounding of these); the author's 27 November words on observations (constraints or anchors) in 7.5; the ledger rows G18, G19, C18, C19 and the register rows R424, R426, R431, R474, R275, R476 in the JSON files.

## Owed items, with holders

- The batch (freeze, kernel replay, review, placement) of C1 to C11: this document; the patterns root's Lean writer. The author holds every proof until all waves are built.
- Pure mathematics (for Codex when its usage returns, or the Lean writer): the lemma `coupling` (C8's GAP); the one-body determinant identity (D9); the SU(2) character fact (D3); the third-centre boundary of 3.3 (D8); C10 widened to D coordinates (S3); the spectrum for every winding (`space-spin` S1, R275).
- EX-P05 (R431), EX-P06, EX-P07: the Geometry and the Granularity of the joint pattern (derivation tasks, not questions); 3.9 tests EX-P06 kind by kind.
- One pattern becoming two: the Geometry and the Collapse of parent and daughters, with `collapse-decay` 3.1; ledger Collapse C19 (R474).
- C-LIFT from the Geometry (R426, held by `attr-standing-waves` C6).
- a3: one physics derivation per card (after the batch). a5: the copper values at source and the twelve links re-resolved (sources).
- E5's one name (R424: a call of `factors_on_fibres`, or cite it): the controller.
- Reviews: E1's review is FORCES-1 (not public); E2, E3, E4, `factors_on_fibres`, `literal_separation`: public, no independent review on file.

## The Lean audit (the statements this document holds; by reading, no build)

| Statement | Verdict | Note |
|---|---|---|
| `slot_symmetric_commutes` (C1) | ON CHAIN | claim C2 (i) to (iii); its last conjunct is a call of E1 `pair_exchange` (DUPLICATE in part, by design) |
| `class_volumes_add` (C2) | ON CHAIN | C2 (iv) |
| `invariant_pair_sign` (C3) | ON CHAIN | C3, and C4's vector |
| `kind_character` (C4) | ON CHAIN | C4, C1 (the verdict); the batch may test whether Mathlib's sign-uniqueness results shorten it |
| `block_exchange_sign` (C5) | ON CHAIN | C4 (wholes); its third conjunct is in part `space-spin` S7 `turn_signs_agree` (to come, R474): one home owed |
| `antisymmetric_repeated_zero` (C6) | ON CHAIN | C5; the pair-norm conjunct is the N = 2 case of det/N! (flagged S4; no claim needs the N form) |
| `repeated_state_lift` (C7) | ON CHAIN | C5 |
| `filled_family` (C9) | ON CHAIN | C7 |
| `release_route_stops` (C8) | ON CHAIN | C8 (G7: needed for the stop); (iii) in part S7 again; (ii′) the GAP |
| `two_port_share` (C11) | ON CHAIN | C9 |
| `channel_filling` (C10) | SPECIFIC | one distance coordinate; general form 3.7 (b), every D and lattice (OPEN_PROOFS EXC16); its filling lemma is general and on chain |
| the 19 definitions (`antisymmetricProjection`, `antisymmetricPair`, `slotSum`, `productBra`, `occupation`, `Weights`, `PairCoeffs`, `DirectionFree`, `pairExchangeSector`, `symmetricCoordinates`, `SpinWeights`, `raiseEntry`, `spinMatrix`, `spinGenerator`, `coupledSpinOccurs`, `rotationDerivative`, `ChannelMode`, `channelSlot`, `channelFrequency`) | STEP | each used inside the statements above (`symmetricCoordinates` only inside `filled_family`'s proof; three are private); none unused |

Numbers: ON CHAIN 10, SPECIFIC 1, STEP 19 (definitions), DUPLICATE 0 as whole statements (3 conjuncts in part: one by design, two with S7), UNUSED 0; 1 GAP inside an on-chain statement.

## Every premise the page uses, labelled, and whether the Granularity or the Collapse could carry it

| Premise | Label | Granularity or the Collapse? |
|---|---|---|
| EX-P05: the wave of several patterns | DERIVABLE candidate (the Geometry of the joint pattern) | **Granularity**: its admission (ledger G18, R431); **the Collapse**: the daughters' joint wave if one pattern becomes two |
| EX-P06: one sector per kind | DERIVABLE candidate; OBSERVATION decides kind by kind (3.9) | **Granularity**: the origin (which joint waves are admitted); **the Collapse**: the persistence (a label-blind class never fills an empty sector: DERIVED, C2) |
| EX-P07: one admissible direction-free pair per kind | DERIVABLE candidate | **Granularity** (admission); **the Collapse** through a source, if a transition commutes with every turn (C19, NOT YET UNDERSTOOD) |
| EX-P01: the spin Form S0 with M1 | DERIVABLE (space-spin's selector); UNTRACED, selected | the Geometry; Granularity only for the unit |
| C-LIFT | JUST IS today as the axiom's words; DERIVABLE by the author's word (DT-2, R426) | **Granularity** (insight 5) |
| C-DOMAIN | JUST IS candidate, or OBSERVATION decides (TRIP-DOMAIN, insight 9) | **Granularity and the Collapse** |
| COL-16 (d): the class update | UNTRACED form; its keeping JUST IS (registry 2.1) | **the Collapse** |
| COL-33: the kept S + L | UNTRACED, outside A3's list (ALERT C-B); nothing rests on it | **the Collapse** with Granularity (momentum, DT-17; ledger C18) |
| EX-P13: identical patterns | DEFINITION | — |
| EX-P11: the mixer and the detector | IMPORT-like apparatus, UNTRACED | **the Collapse**'s odds as squared shares (insight 4; E4) could carry the detector's square |
| EX-P14: the channel | DERIVABLE candidate (FC05 to FC10's Geometry) | **Granularity** (s per mode) with the Geometry |
| EX-P15: a named atom's family | IMPORT for a named atom | the Geometry (bound states) |
| Spin A1 to A3, S-POS (under GRN-40) | DERIVABLE candidate; S-POS NOT YET UNDERSTOOD (ledger G19, R476) | **Granularity** (S-POS as a property of admission) |
| EX-P08 | OBSERVATION | — |
| EX-P09, EX-P12 | IMPORT (EX-P12 comparison only) | — |
| Registry 2.1 | JUST IS | **the Collapse** |
| s = ħ (AN-1) | JUST IS (registry 3.1), OBSERVATION used as the anchor | **Granularity**'s unit |
| The SU(2) data and character fact | mathematics | — |

Unreviewed laws or imports a result rests on: EX-P05, EX-P06, EX-P07, the spin Form S0 with M1, EX-P14 (C10), EX-P11 (C11). No premise of general relativity; paper 1 nowhere.

## Candidate insights

1. **EX-P05 and the premise JOINT of `CollapseFromObservation/Joint.lean` are one kind of premise** (Joint.lean says so: "the premise JOINT (UNTRACED, of the kind of EX-P05's pair amplitude)"). One construction of the wave of several patterns on copies of their arguments would carry both the exchange results here and the observation's joint wave behind insight 8; it is also R431 JOINT-COPIES (lasers, condensation, superfluid helium). Status: candidate. Rows: EXC19; R431.
2. **The central-turn sign argument appears three times:** C5's total-J clause, C8 (iii), and `space-spin` S7 `turn_signs_agree` (to come). One general statement (S7's) carries the other two by substitution. Status: candidate (mathematics; DUPLICATE in part). Rows: EXC05, EXC08; R474.
3. **EX-P06 splits between the two objects:** C2 shows that every class a collapse keeps leaves an empty sector empty, so the Collapse carries its persistence (DERIVED); what is missing is only its origin, which is Granularity's admission of joint waves (the same filter as insight 6's "the Collapse draws only among the options Granularity passes"). If the admission of joint waves is stated as a filter, EX-P06 becomes "Granularity passes no option in the other sector". Status: candidate. Rows: EXC20, EXC21.
4. **The spectrum for every winding** (R275, `space-spin` S1) closes 3.6's even k here, the integer-spin packets of `pattern-spin`, and GRN-40's band for every degree: one Mathlib gap (the round Laplacian) blocks three documents. Status: candidate (to write). Rows: EXC18.
5. **One pattern becoming two needs a transition that commutes with every turn** (ledger Collapse C19); the same property is used by the decay and the Higgs particle through S7, and here by the route through one source. One derivation (C19 from the angular momentum kept at a collapse) serves all three; the author's hint (27 November 2026: the Collapse and the Granularity operating in each internal space separately) says where to look. Status: candidate / HINT. Rows: EXC22.
6. **The Gram formula and the one-body determinant identity** (pure mathematics) together carry exclusion's readings for every N: the norm det[⟨a_i, a_k⟩]/N! and the occupation 1 on each of N states. Only the identity is needed by a claim today. Status: candidate. Rows: EXC06, EXC13.

## Rebuilds: the earlier page against today's carriers (for the next-release list)

On the page in 7.9, row by row. In short: the same (EX-E9, EX-E10, block exchange, the verdict "No." under P05 to P07 by name, the square law as E4); more today (exclusion for every N; the half-integer source for every j); less on today's carriers than the earlier page said (§13's every-winding spectrum: even k and multiplicities uncarried; §10's J = 1 case is a derivation for the doublet while today's every-J statement is a GAP); a different carrier (§10's pairing "at first order in G" retired, E1 exact on its domain, conclusion unchanged); not carried (§12's terminal allocations, set aside until N5; §9's reduced slot matrices, no card); instances held (helium, rubidium, block widths, line ratios, the electron); retired words (the retired name of the causal boundary in §1, "shape" four times, "held receiver", c for C, the detector-reading word, §7's and §12's verdict words). Approved prose: none on file (the standing word of 27 November approves no wording).

## Checks

- `tools\check.py`: **PROBLEMS 0** (84 public Lean links to 16 declarations checked against the public clones; 208 working-copy links to 12 files; 0 placeholders; 145 ids unique, all required present; E1 to E3 with their five parts; a hypotheses table in each of 3.1 to 3.9; 0 message numbers; the brief's words: 0 in our own sentences). Two adaptations of the model check, both said in its header: a dotted declaration name (`Mode.factor`) is compared by its last part, and a private definition counts as declared. `reviews\CHECKS_check.txt`.
- `tools\check_quotes.py`: 19 quotations of the author found in his archives; 6 file quotations found on the page and in their files; NOT FOUND 0. `reviews\CHECKS_quotes.txt`.
- `check_words.py`: 0 in our own sentences; 3 in Lean names ("rule" inside `wf-born-rule` written as code), 2 in the author's quoted words. `reviews\CHECKS_words.txt`.
- `check_numbers.py`: exit 1 by design of the tool; every hit read. APPROX 3, all negations ("nothing is approximated", "no approximation"). CHOICE 10: established physics' "one metric for every observer" and "one value for every observer" as general relativity holds it (E3, parts 1 and 4), "one exterior solution" (the same), the pictures' "two patterns trade places" and "six places" (twice; chosen cases drawn), "the two orders" of K1 (the two orderings of a transposition), "one value" (χ on the conjugate transpositions), "the two swap sectors" (there are two), "four places" (the retired-word list). VALUE 14: the picture labels m = 1, 0, −1 and n = 0; the copper interval 7.564 to 7.894 keV and line 7.729 keV (observations as printed); Lean text in Appendix C (m = 0, ε = ±1); "n = 2" (the SPEC's test of card C7). None load bearing. 108 lines in toy boxes set apart; 1 TRANSITIVE. `reviews\CHECKS_numbers.txt`.
- `check_local_links.py`: 263 local links, 102 web links, 0 problems. `reviews\CHECKS_links.txt`.
- `check_L.py`: REGION 6, all referenced except one in Appendix C's Lean text (`Fin L`, the draft's orbital degree); FORMULA 45, OTHER 13 (the channel's length, Lean's L). `reviews\CHECKS_L.md`.
- `tools\toy_recompute.py`: the six toy calculations, 0 differences from the page. `reviews\TOY_RECOMPUTE.txt`.
- Render: 17 blocks in light and 17 in dark with headless Edge (`renders\`, `reviews\CHECKS_render.txt`). Looked at: figure 1 (light), figure 2 (dark, then light after moving a label that overlapped the side text), figure 3 (light), figure 4 (dark, then light after splitting a caption line that was cut at the left), the top and the claim box (light), the block on established physics (dark), Section 5 (dark), Section 7 (light). Figure 1's arrow is caught mid-turn in the still; with reduced motion it stands still.
- Every statement against its carrier: read for C1 to C9 and E1 to E3 against the draft's statements (printed in Appendix C), E5's statement, GRN-40, GRN-42, COL-16, COL-33, GEO-S-5 and the check of the draft; differences listed above.

## For Codex (THEORY_COMMON 8; not done here; Codex is out of usage until 10 December)

The pure mathematics of the page's 7.10, each frozen first: the lemma `coupling` (C8); the one-body determinant identity (C7); the SU(2) character fact (C9); the third-centre boundary (C3); C10 in D coordinates and every lattice. Sources: `docs\attr-exclusion\SPEC.md`, the draft, `reviews\CHECK-DRAFT-ATTR-EXCLUSION.md` §§3b, 8, 9.

## For the author

The page on exclusion is up as a first pass, rebuilt from the earlier page. It says what the files carry: exclusion needs no internal space of its own; nothing one particle does decides whether a kind's pairs take the plus or the minus sign; on a pair with no direction, swapping the two is the same as turning one of them once around, which ties the sign to the spin; so if every kind keeps one sign and has one such pair, no sign is chosen kind by kind, and no two half-integer-spin particles share a complete state. The three things not yet derived (the wave of several particles, one sign per kind, one direction-free pair per kind) are named everywhere they are used. Things to know, no question: one sentence of the specification said more than its carrier (which windings the spin band covers), and the page says less there, to match it; the channel result is proved with one distance coordinate only (a specific case, flagged); six toy calculations are on the page in marked boxes; the electron, helium, rubidium and periodic-table cases are held for your yes by name.

## Tokens

About 550 000 tokens in all, as best I can tell (most of it reading: the SPEC, the brief files, PROOF_GATE, GR_PROMPT, THEORY_COMMON, the check of the draft whole, the earlier page at §§1 to 16 and 18 to 19, the draft's statements, the object entries, the model build's tools and parts, the register and ledgers by search, and the renders; the page's parts about 120 KB written).
