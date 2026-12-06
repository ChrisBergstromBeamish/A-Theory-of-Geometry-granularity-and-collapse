# BUILD-attr-amount-of-energy · hand-back

**State:** DONE (first pass, a rebuild in the new form), Sunday 6 December 2026, started 12:07 PST, written 12:44 PST (by `date`). THEORY_COMMON read; GR_PROMPT.md read (the page uses A3, the clock rate, the fall and the source of the curvature); PROOF_GATE read; BUILD_WAVE_1_MESSAGE and BUILD_COMMON_v2 read whole. The page `docs\attr-amount-of-energy\attr-amount-of-energy.html` is built from `parts\` by `tools\build.py`, in the article template's order (claim box C1 to C9; header; the block on established physics E1 to E3; Sections 1 to 7; Appendices A to D; five pictures, one animated). It derives nothing new and proves nothing new; every result is cited from its carrier at the carrier's strength. `OPEN_PROOFS.json` (27 rows) and `OBJECT_PROPERTIES.json` (20 rows) written by `tools\make_open_proofs.py`. All checks clean or every hit read (below); rendered in light and dark and looked at. No sub-agent; no file outside `docs\attr-amount-of-energy\` changed (the SPEC, the derivation and the checks are read only); no `lake`; no push; no proof written (the author's hold, msg_1449). NEXT: the independent review of the page (T8); in the batch after every wave: the minimum-chain audit of C3's scratch parts, C3-T and A3M-X, then the freeze of C1, C2, C3; placement of `c3x_invariant_kept_iff`; a3 and a4.

Paths below are under `TR\docs\attr-amount-of-energy\` unless they start with a drive letter.

## The title, and why it is that strong

- H1: the author's index line, **What the amount of energy of a particle is made of: its attributes, with the photon as the example**.
- Working title: *Each Reading Bundled Under One Word Is Carried by the Complete Amount of Energy, by the Clocks and Rulers of M3,1, or by a Store on an Existing Internal Space; Every Carrier of Energy, of Any Rest Amount or Light, Is Acted On Alike at a Place in Every Arrangement That Does Not Change in Time; a Whole Obeys Special Relativity at a Velocity Exactly When Its Entries' Clocks Meet One Condition; and Light, With No Rest Energy, Carries Momentum H/C.* Why that strong: the carriers are `complete_amount` (PROVED, REV-9), Document 6's `force_on_every_carrier` (PROVED, REV-13) with `free_path`, `light_path` (REV-10), `pair_iff` (frozen, placed, not public), `photon_momentum` (PROVED, review pending), and for "none needs a space of its own" the decision test (C5 of `attr-standing-waves`, a checked draft) with the November check of the earlier page (cited). The SPEC's last clause, "Light ... Carries No Store on Any of the Seven Spaces When No Entry Among Its Stores Is Negative", is left out of the title because no carrier holds it today: `photon_empty` (PROVED) rests on its key inequality as a hypothesis, which C1 (a checked draft) supplies; C2 as one statement is to come, and its step on the spin Form is a gap. The hint box under the title says so.

## Each claim with its carriers

| Claim | Statement (short) | Carriers, with status |
|---|---|---|
| C1 | the eight readings, each named by its instrument | DEF I-1, G-1 part 4 (DEFINITION, a DECISION); EXPLANATION |
| C2 | the complete amount for every division; E₀ = Σe + B, B signed; one b for every D; the budget with b ≥ 0; 𝓜/f on a platform, γ𝓜/f in motion | `complete_amount` (PROVED, REV-9); `signed_binding`, `budget_iff` (PROVED, review pending); `moving_observer_reads` (PROVED, review pending); the ownership map UNTRACED |
| C3 | the store on its own clock (E/C²; ∂P/∂V at every speed); P = −dK, H = K − dK(V); SA-5's pair ⟺ K = E₀q, dK = E₀dq; the two clocks reading by reading; the N-clock dichotomies; the signed dichotomy on each store's invariant; the general counterexample class; A3-M not given by A3's balances at a meeting | E3 `own_clock_deriv`, `carried_stores_deriv`, `carried_centre_momentum`, `finite_speed_tensor`, `mixed_response` (PROVED, review pending, case file); `pair_iff`, `invariant_signed_dichotomy`, `both_sides_class`, `nonempty_any_two_nonzero`, `identity_8f`, `carriage_unseen_by_the_whole_g`, `c3x_f_sharp`, `c3x_f_fails_below`, `bound_needed` (PROVED, NOT PUBLIC: frozen, verified, placed); `c3x_invariant_kept_iff` (FROZEN, proved in the round-3 check's scratch); `centre_momentum_every_clock`, `whole_energy`, `two_clock_readings`, `inertia_reading_iff`, `two_clock_positive`, `positive_first_order`, `merge_balances_without_A3M`, `off_part_every_frame`, `inertia_clause_iff` (DERIVE-ENERGY-C3's scratch); `ratio_dichotomy`, `signed_one_sided` (CHECK-DERIVE-ENERGY-C3's scratch); `edge_7c`, `zero_store_keeps` (CHECK-C3-8F's scratch); SR-1 `energy_function`, `work_identity` |
| C4 | Document 6, 3.5 (ii): the force's parts along and even in v, the force at rest, the odd part open; with R, DP/dτ = −(H/C²)a; the straightest path, null for light; "the rest amount does not enter" | `force_on_every_carrier` (PROVED, REV-13), `free_amount_constant_from_conservation`, `free_path`, `light_path` (PROVED, REV-10) |
| C5 | LAW-1 on H-P (HINT); LAW-2 region by region; G as CODATA 2022 prints it; how the rest energy is encoded: not yet understood | `law_from_point_amount`, `conserved_iff_clock_curvature_totals` (PROVED, REV-10) |
| C6 | E = κA²n²ν²/2, J = E/(nν), rates in ratio k at equal energy; the centre's phase rate only under an IMPORT | `standing_energy`, `standing_action` (PROVED, review pending; held by `space-inertia`) |
| C7 | Σ f(x_s)U_s exactly; λ_G a residual, unmeasured | A3.2 on `complete_amount`'s pieces (substitution); GP2 UNTRACED |
| C8 | |P| = H/C; C1; every co-moving store's rest energy zero (C2 to come); empty where the Form's frequencies are positive; held light adds U/C² | `photon_momentum` (PROVED, review pending); `rest_invariant_superadditive` (CHECKED DRAFT, AGREE); `photon_empty`, `photon_excludes_internal_spin`, `inertia_zero_iff`, `zero_of_energy_zero`, `signed_binding` (PROVED, review pending); `light_box_momentum`, `light_box_inertia` (instances); C2 TO COME |
| C9 | Y carried by R on the realized readings ⟺ constant on the fibres; no reading gives a separating pair | `existing_readings_carry_iff` (CHECKED DRAFT), `factors_on_fibres` (PROVED, review pending); the November check (cited) |
| E1 to E3 | GR1 equal fall; GR3 one clock for every store; the source of the curvature | as C4; as C3; as C5 |

## Where the page says less than a carrier, or differs from the SPEC (rule 9: in so many words)

No place where the page writes a result weaker than its carrier. Differences from the SPEC, each with its reason:

1. **The working title** drops the SPEC's clause on light's stores (above): no carrier holds it today; C2 is to come. Not a weakening of a carrier.
2. **C3** is stated at the corrected derivation's strength, wider than the SPEC's card: N clocks, entries of any sign, the exact scope of the invariant test (`invariant_signed_dichotomy`), the ratio form without GR3-REST, both sides in (f), the counterexample class with its exact range −2 ≤ δ ≤ 1 and the frozen exact class.
3. **C1** at the checked draft's strength ((iii) an equivalence, the empty family included), stronger than the card; the card's first test ("members pointing one way give 0") is quoted as false and corrected (SERIES-ALIGN-4 B1).
4. **The toy calculation** the SPEC set (T = 1, on the author's yes) is left out: no yes is on file. Page G8: N = 5 (C1, C2, C3, C3-X, A3M-X; the derivation added C3-X and A3M-X to the SPEC's three), S = 0, W = 0, T = 0.
5. **3.4** quotes Document 6's present text: R is now "the reversal of free paths" in the reversible class (the SPEC wrote "with R").
6. **The light–hadron numbers** of the earlier page (a share near 1/330, a spread under 3%) are not carried: they are rounded or recalled until read at their sources (rule 11, list a3). The page states the encounters in words only, as the SPEC's 2.8 does.
7. **Not cited** (proof gate 9): `monopole_release`, `centre_momentum_force` (SPECIFIC, replaced by `force_on_every_carrier`), and `inertia_two_carriage_value` (named in 5.3's gaps without its numbers, as an instance). The older page's claim that a positive centre invariant of a spin-zero pattern establishes an occupied inertia circle is listed in 7.6, not carried (its Forms are retired).
8. **`force_on_every_carrier`'s status**: PROVED with REV-13 (AGREE AFTER CORRECTION; `GR-Dec 3\reviews\REV-13.md`); the local copy of Document 6 still says "not yet public", the public clone (a58d2f8) has it at `FieldEquations.lean:1655`. For the project manager.

## Owed items, with holders

- C1: the freeze (pure mathematics), then placement — the batch; the patterns root's Lean writer.
- C2: statement frozen; step (4) the spin Form (candidate `space-spin` 3.4, S2 (iv)) — `space-spin`'s selector, then T1 here.
- C3 (a), (b), (c), (e), (f), (g), C3-T, A3M-X: the minimum-chain audit, then the freeze (this document holds them); (b′), (g′) in no scratch; A3M-X (b)'s every-direction form to write.
- `c3x_invariant_kept_iff`: placement (R156); its existence clause A63-EXIST (R261): NOT NEEDED candidate.
- The nine placed statements: publication and one review (with `space-inertia`).
- a2 physics derivations for C1, C2, C3, LI-1; a3 observations at full precision; a4 the six other zero-energy kernels; a5 docstrings "Instance of" (LI-2, LI-3, `photon_excludes_internal_spin`, `inertia_two_carriage_value`, `CoupledAction.centre_derivatives`) and E3's move to a general module (`pattern-inertia` a2); a6 the two holders of E₀ (v0.6 "E₀ = Σ_s E_s" against A3.1 with DEF row 1) — the controller.
- Reviews: SR-1, the light-inertia module, `moving_observer_reads`, the particle-reconstruction statements cited.
- Not yet understood (7.3, n1 to n13): the ownership map, store-by-store clocks where both signs ride off, γ-STORE, A3-M, NONNEG-BIND, stores of zero energy, extended wholes, the fall where entries move (Part I), λ_G (AN-9), the rest energy's encoding (set aside), light's own Geometry and E = hν (`particle-photon`), light's hadronic channels (Part II), the pairing between spaces (R107).

## The Lean audit (statements this document holds, or cites as its own; by reading, no build)

| Statement | Verdict | Note |
|---|---|---|
| `pair_iff`, `invariant_signed_dichotomy`, `both_sides_class`, `nonempty_any_two_nonzero`, `carriage_unseen_by_the_whole_g`, `bound_needed` (placed) | ON CHAIN (6) | C3 (d), (h); C3-X; the range of (g) |
| `c3x_invariant_kept_iff` (frozen) | ON CHAIN | C3-X (f″), the exact class |
| `c3x_f_sharp`, `c3x_f_fails_below` (placed) | DUPLICATE (2) | each is `c3x_invariant_kept_iff` with the algebra of its own proof (|k| < q on −2 ≤ δ < 0; |k| ≥ q where q ≤ 1 + 2/δ); once kept_iff is placed they are corollaries |
| `identity_8f` (placed) | STEP | used inside `carriage_unseen_by_the_whole_g` and `bound_needed`; frozen as a row, could be private |
| scratch: `centre_momentum_every_clock`, `whole_energy`, `two_clock_readings`, `inertia_reading_iff`, `two_clock_positive`, `ratio_dichotomy`, `positive_first_order`, `signed_one_sided`, `zero_store_keeps`, `edge_7c`, `merge_balances_without_A3M`, `off_part_every_frame`, `inertia_clause_iff` | ON CHAIN (13) | C3 (a), (b); C3-T; C3 (e), (f), (g); 3.3 (f); A3M-X (L1). C3-T's three are an instance of C3 with its algebra: ONE-LINE candidates for the minimum-chain audit |
| scratch: `internal_legendre`, `cq_hasFDerivAt`, `positive_one_sided`, `positive_one_sided'`, `same_derivative_at_touch`, `same_derivative_at_touch'`, `invariant_one_side`, `store_invariant_iff`, `slow_store_off_invariant`, `abs_slow_store_off_invariant`, `c3x_g_sharp`, `kx_hasFDerivAt`, `bracket_pos`, `store_8f`, `c3x_g_sign` | STEP (15) | each used inside one proof |
| scratch: `positive_dichotomy`, `signed_negatives_on`, `both_sides_nonempty`, `invariant_store_C3`, `c3x_f`, `c3x_g` | DUPLICATE (6) | instances of `ratio_dichotomy`, `signed_one_sided`, `nonempty_any_two_nonzero`, `invariant_signed_dichotomy`, `c3x_f_sharp`, `carriage_unseen_by_the_whole_g` |
| `f_needs_lower_bound` | SPECIFIC | δ = −5; general form `c3x_invariant_kept_iff` |
| `signed_split`, `inertia_clause_two_speeds` | UNUSED (2) | no claim of the page needs them |
| C1 draft: `rest_invariant_superadditive` | ON CHAIN | 3.8 (b) |
| C1 draft: `aligned_counterclass` | DUPLICATE | C1 (iii) by substitution (aligned, not like light ⟹ positive invariant) |
| C1 draft: `balanced_test`, `aligned_test` | UNUSED (2) | the card's tests |
| `photon_momentum`, `photon_empty` | ON CHAIN (2) | 3.8 (a), (c) |
| `photon_excludes_internal_spin` | DUPLICATE (once C2 exists) | C2 at a store of energy Qω |
| `light_box_momentum`, `light_box_inertia`, `inertia_two_carriage_value`, `CoupledAction.centre_derivatives` | SPECIFIC (4), instances | general forms: SA-5's relations with C1 and `complete_amount`; `mixed_response_separates` (C3-T (d)); `own_clock_deriv` with `carried_centre_momentum` |
| `monopole_release`, `centre_momentum_force` | SPECIFIC (2) | one ruler direction, the older route; replaced by `force_on_every_carrier`; not cited (gate 9) |
| C2, C3 (b′), (g′) | to come | |

Numbers: ON CHAIN 23, STEP 15, DUPLICATE 10, SPECIFIC 7, UNUSED 4; to come 3.

## Every premise the page uses, labelled, and whether Granularity or the Collapse could carry it

| Premise | Label | Granularity or the Collapse? |
|---|---|---|
| A3.1 to A3.4 | JUST IS (axiom A3; registry 2.1) | **the Collapse obeys conservation** (registry 2.1): every collapse keeps the complete amount |
| SA-5 (special relativity at each place) | DERIVABLE (FOLLOWS, SR-1) on A3 with A3-M | through A3-M (below) |
| A3-M, P = χHV for every body | DERIVABLE candidate (UNTRACED, gap D-2) | **both**: the Collapse's route (the centre of the complete amount moving uniformly between collapses) and Granularity's filter (momentum, central insight 4; the author: "we can derive momentum from what we already have") |
| INV-STORE (each store's own invariant) | DERIVABLE candidate (A3-M per store) | as A3-M |
| γ-STORE (a store's action in its own time) | DERIVABLE candidate (UNTRACED) | **Granularity**: the standing-wave axiom counts a store's trips on its own cycle; whether that fixes its time is not on file |
| CARRIED (one state compared at several velocities) | HYPOTHESIS; DERIVABLE candidate | **Granularity**: between collapses a complete reading is constant (`turning_const_of_whole`), so a store's own state could be the same at every velocity |
| VAR (the variation as physics) | IMPORT | not on file |
| NONNEG-BIND | DERIVABLE (the whole pattern) or OBSERVATION | **the Collapse** (whether a preparation is one whole) and **Granularity** (whether a binding entry is admitted in a light preparation) |
| BIND-ENTRY | DEFINITION | — |
| The ownership map | DERIVABLE (the whole pattern's Geometry) | **Granularity** (which joint waves are admitted) |
| Special relativity at a place in Document 6 | IMPORT, reduced (SR-1) | through A3-M |
| L10 | UNTRACED (Document 6) | not on file |
| R, the reversal of free paths | HINT; JUST IS candidate (the author: "They just are. Time symmetry I suppose.") | not on file |
| H-P | HINT; DERIVABLE (R005, from the waves on M3,1) | the overlap (Part II); not on file |
| G | OBSERVATION (anchor, CODATA 2022 as printed) | — |
| The curvature from the rest-energy equivalent (the author, 3 December) | HINT | set aside |
| Each space's Form | DERIVABLE (selectors; R102) | **Granularity** (admissible standing waves) in part |
| Phase = action/ħ; E = hν | IMPORT | **Granularity**: TRIP-PHASE (each trip adds its action over s as phase) could carry the first if the centre's action is a trip's |
| GP2 (K_G's receiver, λ_G) | UNTRACED (selector) | not on file |
| Light's H = C‖P‖ | OBSERVATION (through IMPORT conversions) | — |
| Light's encounters with matter | OBSERVATION | **the Collapse and Granularity** for the outgoing channels |
| A2, the seven spaces; the approved table | JUST IS (registry 1.0 to 1.7); DECISION | — |
| The readings' kinds | DEFINITION / EXPLANATION | — |

Unreviewed laws or imports a result rests on: A3-M, NONNEG-BIND, γ-STORE, VAR, INV-STORE, L10 and R, special relativity at a place (reduced), H-P, the phase identification (comparison only). Law list on the page (7.5).

## Candidate insights

1. **A3-M is the one step missing under SA-5 in many places** (3.3, 3.8 (c) through INV-STORE, SR-1, `space-inertia` (α), `collapse-velocity`'s SPEED-C, `momentum`). A derivation from the Collapse (the centre of the complete amount moving uniformly between collapses) or from Granularity's filter (central insight 4) would settle the A3-M and INV-STORE rows here and C2's per-store premise. Status: candidate (HINT, the author's words on momentum, 2 December 2026). Rows: A3-M, INV-STORE, C2.
2. **CARRIED may follow from Granularity**: a complete reading is constant between collapses (`turning_const_of_whole`, placed for `space-charge`; `attr-standing-waves` C6), so a standing-wave store keeps its own state in its own time at every velocity. Status: candidate. Rows: C3, C3-T.
3. **The frozen exact class makes two placed statements corollaries**: `c3x_invariant_kept_iff` gives `c3x_f_sharp` and `c3x_f_fails_below` with one algebra step each. Status: DERIVED by reading (their own proofs hold the algebra). Rows: R156; the placed rows (for the audit).
4. **NONNEG-BIND and the ownership map are one missing Geometry** (the whole pattern's entries): n1 and n5 here, `space-inertia`'s NONNEG-BIND row, the particle documents' stores. One derivation would settle C2's premise and C3's positive clauses. Status: candidate. Rows: NONNEG-BIND, ownership map.
5. **C1 is the general form behind every "light carries no store" statement** (`particle-photon`, `particle-gluon` name C1 and C2): one freeze serves all. Status: DERIVED (checked draft). Rows: C1, C2.
6. **The phase identification of 3.6 may be Granularity's TRIP-PHASE** read on the centre's action. Status: candidate. Rows: none (an IMPORT used only for comparison).

## Rebuilds: the earlier page against today's carriers (for the next-release list)

The table is on the page, 7.6. In short: **more** on the earlier page than today's carriers: every store moving with an isolated photon empty on all seven spaces (today: zero rest energy on `photon_empty` with C1; C2 to come; the spin step a gap; the other kernels owed); a spin-zero centre invariant establishing an occupied inertia circle (not carried); dτ = 0 on the ray as an argument (not carried); the light–hadron numbers as rounded (not carried until a3). **Less** on the earlier page: the carriage (today the exact condition on N clocks and the counterexample class); the fall (today every carrier, light included, on A3, not the store's own clock); held light (today every speed). **Retired**: the expansion "+ ⋯" and the estimate at a chosen radius, the bending with a remainder term, the one-body clock outside a radius (gates G3, G4), the 28 November Forms, the second paper as a carrier, the Higgs preparation (to `particle-higgs`), the retired words. Nothing published changes here.

## Checks

- `tools\check.py`: **PROBLEMS 0** (167 public Lean links to 28 declarations checked against the clones; 105 working-copy links to 14 files; 0 placeholders; 162 ids unique, all required present; E1 to E3 with their five parts; a hypotheses table in each of 3.1 to 3.9; 0 message numbers; the brief's words: 0 in our own sentences; the author's quoted words and Appendix C set apart). `reviews\CHECKS_check.txt`.
- `tools\check_quotes.py`: 13 quotations of the author found in his archives; 11 file quotations found on the page and in their files; the approved table's two rows, cell by cell and as whole lines, identical to ATTRIBUTES_BY_SPACE §2; NOT FOUND 0. `reviews\CHECKS_quotes.txt`.
- `check_words.py`: 0 in our own sentences, 0 in Lean names, 0 in the author's quoted words (exit 0). `reviews\CHECKS_words.txt`.
- `check_numbers.py`: APPROX 2 (both negated: "no approximation"); CHOICE 14, each read: "two clocks" ×5 (the specification's class TWO-CLOCK, named as an instance of N clocks); "one metric", "one proper clock", "one place", "one amount" ×8 (general relativity's premises as it holds them, in the E-blocks' first parts and titles and in L10); "three objects" (a name); VALUE 3: "v0.6" (a file version), "e = 0" (`photon_empty`'s conclusion, in Appendix C), "k = 0" (a branch of `space-spin`'s candidate statement in card C2). None load bearing. `reviews\CHECKS_numbers.txt`.
- `check_local_links.py`: 149 local links, 171 web links, 0 problems. `reviews\CHECKS_links.txt`.
- `check_L.py`: REGION 3, each beside "there is no difference between inside and outside L"; FORMULA 23 and OTHER 15 are Lean's L (linear maps, L₀). `reviews\CHECKS_L.md`.
- Build: 53 declarations (PROVED 7, PROVED REVIEW PENDING 21, PROVED NOT PUBLIC 9, FROZEN 1, CHECKED DRAFT 2, SCRATCH CHECKED 13); every public statement equals the patterns root's. `reviews\CHECKS_build.txt`.
- Render: 15 blocks in light and 15 in dark with headless Edge (`renders\`). Looked at: the top and claim box (light), Section 5 (dark), pictures 1 (light), 2 (dark, then light after moving three overlapping labels and the observer's cut-off text), 3 (light), 4 (dark), 5 (dark). Picture 2's animation is CSS; the screenshot shows its first moment; with reduced motion it stands at mid-fall.
- Every statement against its carrier: read for C1 to C9 and E1 to E3 against the Lean statements printed in Appendix C, Document 6's 3.5 (ii) text, the derivation's sections 0, 1, 7 to 9 and FROZEN.json's rows; differences listed above.

## For Codex (THEORY_COMMON 8; not done here)

- C1's freeze and placement: pure mathematics, its draft `docs\general-batch-1\codex_draft\GeneralBatch1.lean` checked AGREE.
- a3: the earlier page's observation rows and `OBSERVATIONS_photon_nuclear_forces.md` (A1 to B5) read at their sources with every digit and printed uncertainty.
- a4: the zero-energy kernel of each space as an instance of `inertia_zero_iff`, once each Form is frozen.
- a5: the docstrings "Instance of" listed above (no proof change).
- A3M-X (b) in every direction: `variable_every_direction` plus the off total.

## For the author

The page on what the amount of energy of a particle is made of is up as a first pass. It takes the one word apart into eight readings, each with what carries it: the energy held at rest is the complete amount; the push a body resists comes from the clocks (every energy riding the centre's clock adds its energy over C², and the whole behaves as special relativity says exactly when its stores' clocks meet one condition: your hint that every part runs on one clock is now mathematics, with the exact cases where it can fail); the fall and the holding force come from the clocks and rulers of M3,1, alike for every carrier, light included; what a body does to others' clocks is the complete amount inside each region. For your photon: light has momentum H/C and no rest energy; that every store moving with it is empty is carried today in two pieces (a checked draft and a proved lemma), and the one statement waits on the spin space's Form. No question: the steps not yet carried are tasks on file, and no proof is written while you hold them.

## Tokens

About 480 000 tokens in all, as best I can tell (most of it reading: the two briefs, THEORY_COMMON, the step briefs, PROOF_GATE, GR_PROMPT, the SPEC, the derivation's sections 0, 1, 7 to 9, the placed Round 2 file, FROZEN.json's rows, the sibling `space-inertia` page's tools and parts as the model, the definitions and secondary-axiom entries used, the earlier page's sections 1, 8, 10, 11 and 17, 18, Document 6's 3.5, and the renders).
