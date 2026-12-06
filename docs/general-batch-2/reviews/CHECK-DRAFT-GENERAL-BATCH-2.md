**State, Sat 5 Dec 2026, 23:01 PST (by `TZ=PST8PDT date`): DONE.** THEORY_COMMON read (with the proof gate as the message carries it, whole, and the framing block); GR_PROMPT.md read (section 4, A3.1 to A3.4: C1 and X-1 use conservation; the draft states no clock-rate or gravity result, and c5's physical reading waits on DT-5 and is not drafted). Read: the brief (SERIES_WAVE_1 COMMON and "Added 21:36"), the model brief `specs\CHECK-DRAFTS_2026-12-04_MESSAGES.md`, the model report `docs\quark-up\reviews\CHECK-DRAFT-QUARK-UP.md`, the deriver's brief `codex_tasks\DRAFT_GENERAL_BATCH_2.md`, the message's headings, its proof gate and its four specification texts (compared line by line with the files on disk), the four SPECs' Part T and cards, `docs\object-geometry\SPEC.md` (header, cards, "For the controller"), `docs\space-charge\SPEC.md` (c1, c6), the draft whole, `CODEX_REPLY.md` (all its prose and its output block), and in the Lean root the definitions and library statements named below (about 260 KB). **Headline.** My copy compiles: exit 0, 37 declarations, every one on `propext`, `Classical.choice`, `Quot.sound` only, no other diagnostic; the axiom lines match the reply's line for line, up to the file path inside the names of private declarations. **Verdicts: 23 AGREE, 14 AGREE AFTER CORRECTION, 0 DOES NOT AGREE. "Zero GAPs and zero STOPs" holds:** every card is drafted at its specification's full strength or stronger, no hypothesis is empty (a member is built for each class; for C1 and X-1 members with a NONZERO conserved total, K1 and K2), C1 uses the repaired `RollsOccurAt` at the input only and the universal `RollsOccur` nowhere, and nothing needed a STOP. **Findings:** the drafted c5 is an INSTANCE of `object-geometry` c1 (ii), not its general statement (K5); one IMPORT is unnamed (c1's free equation read as physics, D1); six general corollaries are labelled "Instance of" (D2); two "instances" carry the library's arithmetic beside the instance rather than derive it (D3); X-1's docstring credits the FCE SPEC with labels that are the library's (D6); and `space-colour` 3.6's row is false at the tip of the cone (S1, K6). Next: the project manager.

# CHECK-DRAFT-GENERAL-BATCH-2: the independent check of Codex's draft of seven general cards of four specifications

## 0. What was checked, and how

- **The draft:** `docs\general-batch-2\codex_draft\GeneralBatch2.lean` (sha256 `ee37fb13…85d9ad`), identical byte for byte to the code block of `CODEX_REPLY.md` and to Codex's `LEAN\patterns_codex\Drafts\GeneralBatch2.lean` (read for its hash only).
- **Compiled:** a copy in `LEAN\patterns_codex2\check_general_batch_2\`, with `lake -d LEAN\patterns env lean <copy>` run from `LEAN\patterns_codex2\` (the draft imports the repaired `CollapseFromObservation.ConservationAxiom`, built only in `patterns`; Codex did the same and says so). 15 s, exit 0, output `run1_output.txt`. Free memory 15.3 GB before the run; one Lean process at a time; no `lake build`. The reply's reason holds: `patterns_codex`'s `ConservationAxiom.lean` (1 Dec, 06:41) has no `RollsOccurAt`.
- **The checker's statements:** `GeneralBatch2Check.lean` (the draft plus K1 to K6 at its end), compiled the same way: exit 0, all six on the three standard axioms (`check_run2.txt`; only unused-simp-argument warnings in my own lines).
- **Recomputation:** `recompute.py` (exact fractions; 21 checks, 0 FAIL; `recompute_output.txt`).
- **The specifications against the message (one line):** three differences, none touching a card of this batch: `space-colour` line 77 and `geometry-baryon-constraints` 3.5 now place `factors_on_fibres` at `attr-standing-waves` 3.8 (the message said `pattern-colour`), and the `bsm-new-particles` and `force-carrying-excitation` source lines now print the local paths the message masked as `<>`. Outside the message, written after it was sent: `object-geometry` (22:31) now holds `clock_change_canonical` as its c1 (ii), and `space-charge` now holds `modal_spectrum_realizable` as its c6 and calls `clockChange_modal` its c1, the K_Q instance of `object-geometry` c1 (ii).
- **Files the reply cites:** only `LEAN/patterns_codex/Drafts/GeneralBatch2.lean` (Codex's working root) and `LEAN\patterns` (the Lean root). No Downloads folder, and no file outside the message and the Lean roots.

Gate column below: G = a new general statement (card or corollary), St = a private step inside a card's proof, I = an instance by space (a general statement put into one internal space, no number), W = a worked example or test (fixed numbers; the SPEC's own tests; each waits for the author's yes by name before it enters a document, d2).

## 1. `space-colour`: c1 `colour_wave_cone`, c3 `lines_free_at_reading`, c4 `colour_forward_rows`, c5 `clock_change_canonical`

### 1a. Verdicts, with the class each is shown for

| Declaration | Card | The class, in words | Gate | Verdict |
|---|---|---|---|---|
| `deriv_twist`, `direction_nonneg`, `direction_empty`, `split_readings`, `slice_laws` | c1 (i), (ii) | every M > 0, ν > 0, every C¹ w and continuous p, both reversed after 2π | St | AGREE |
| `wave_smooth`, `line_square_mean`, `pair_direction_readings`, `realize` | c1 (iii) | every ν, finite band set and coefficients; every M, ν > 0 and every (E, J) with ν\|J\| ≤ E | St | AGREE |
| `colour_wave_cone` | c1 | every M > 0, ν > 0: (i) and (ii) for every admissible slice (E = E₊ + E₋, νJ = E₊ − E₋, 0 ≤ E±, ν\|J\| ≤ E, equality ⟺ E₊ = 0 ∨ E₋ = 0, E₊ = 0 ⟺ p = νw′, E₋ = 0 ⟺ p = −νw′, E = 0 ⟺ w = p = 0); (iii) for every cone point a C^∞ reversed free solution on bands 0 and −1 with those readings at every clock reading | G | AGREE AFTER CORRECTION (D1) |
| `colour_wave_two_occupied_iff` | c1 (iii) | every M, ν > 0, e, j: both lines occupied ⟺ ν\|j\| < e | G (a corollary, labelled "Instance of") | AGREE AFTER CORRECTION (D2) |
| `colour_wave_inside`, `colour_wave_outside` | c1 test | M = 1, ν = 2; (1, 1/4) gives E± = 3/4, 1/4 at every time (recomputed); (1, 3/4) has no admissible slice | W | AGREE |
| `directional_unit`, `lines_from_directional_counts` | c3 | every nonnegative energy, every finite support compatible with it; every ν, M > 0, directional energies and counts vanishing together | St | AGREE |
| `lines_free_at_reading` | c3 | every ν, M > 0, e > 0, ν\|j\| ≤ e, every k ≥ k₀ (1 on the boundary, 2 inside): a finite-energy family with exactly k occupied indices | G | AGREE (word: D5) |
| `zero_energy_no_lines`, `zero_wave_no_lines` | c3 at the origin | every ν, M > 0 (resp. every ν, M) | G | AGREE (word: D5) |
| `line_count_iff` | c3 and its converse | every ν, M > 0, e, j, k: (e, j, k) is reached ⟺ (0, 0, 0) or (e > 0, ν\|j\| ≤ e, k ≥ k₀) | G, stronger than the card | AGREE; it carries S1 |
| `three_harmonics_at_reading`, `k_harmonics_at_reading` | c3 test | M = 1, ν = 2, e = 1/2, j = 1/4 (a boundary point: ν\|j\| = e, recomputed), k = 3 and every k > 0 | W | AGREE AFTER CORRECTION (D3) |
| `colour_forward_rows` | c4 | every a, ν, M, A > 0, every half-integer h = k + ½, every coefficient of modulus A: ℓ = 2πa, ω_h = ν\|h\|, E_ref = Mν²h²A², their logarithms give the rows (1,0,0), (0,1,0), (0,2,1) = `cProspective` = `Pilot.P.Constants.row`, zero off the colour block | G | AGREE (word: D5) |
| `colour_wave_scale_invariance` | c4 (3.10's two invariances) | every a, v, M > 0, λ > 0, σ ≠ 0 and every data | G | AGREE (word: D5) |
| `clock_change_canonical` | c5 | every index type, rates ω ≥ 0, coefficients m, f > 0, b′ = b: every finite sum, and every family with all three sums | G under the `space-colour` card; an INSTANCE of `object-geometry` c1 (ii) (1c) | AGREE AFTER CORRECTION (D4) |
| `clock_registration_finite` | c5 test (colour) | every M, ν, f > 0, finite band set, coefficients | I (K_C) | AGREE AFTER CORRECTION (D5, D7) |
| `clockChange_modal` | c5 test (electric; `space-charge` c1) | every μ, v, L, f > 0, every finite-energy modal state, every κ | I (K_Q) | AGREE AFTER CORRECTION (D5, D7) |

**Each card at full strength?** c1: yes ("differentiable with continuous w′" is `ContDiff ℝ 1`; dμ = dθ/2π as 3.3 has it; (iii) quantifies over the whole closed cone). c3: yes, and `line_count_iff` adds the converse. c4: yes; the card's "register's general monomial-row lemma" was not written (the rows are derived by the logarithm identity directly); its holder stays the controller's. c5: yes against the `space-colour` card; see 1c for `object-geometry`. The pair of bands 0, −1 in c1 (iii) is a witness of an existence statement, not a restriction of the class (G3 passes).

**Members of each class:** obvious for every card (w = p = 0; any cone point; a = ν = M = A = 1; any finite family); nonzero members by `colour_wave_inside` (energy 1 at every time).

### 1b. Premise table and law list

| Premise | Where used | Draft's label | Audit |
|---|---|---|---|
| CC-P01, CC-P02 (the selected colour Form) | every colour declaration | UNTRACED | right |
| The free equation p_τ = ν²w_θθ read as the colour wave's evolution | `Realization.free` in c1 (iii) | not named | **IMPORT for the physical reading** (SPEC 3.1: "the variation as physics IMPORT"); mathematics as proved. D1 |
| DEF C-1 (the reading's name) | c1, c3 | not named | DEFINITION (SPEC 3.3); D1 |
| CC-P05's J_* | `clock_registration_finite` | UNTRACED, "trial unit" | a preparation's normalization, not a unit (SPEC a2); D5 |
| DT-5 (dτ_C = f dt) | c5, `clock_registration_finite` | UNTRACED | right |
| CU-E1 (dτ_Q = f dt); the electric Form; DEF Q-1 | `clockChange_modal` | UNTRACED; UNTRACED; DEF | right |
| The forward equations from the Form | c4 | UNTRACED | right |

**Law list.** None beyond the selected Form (UNTRACED) and the variation as physics (IMPORT, unnamed: D1). No premise of general relativity is used; c5 touches general relativity's premise of one proper time for every clock of a body only through its physical reading (DT-5), which the draft leaves out, as the deriver's brief says.

### 1c. c5 against `object-geometry` c1 (`modal_totals_kept`)

The drafted `clock_change_canonical` is **an instance, not the general statement**. `object-geometry` c1 takes any countable index, b, b′ with ‖b′_j‖ = ‖b_j‖ (any phases), one q with q\|b\|² summable and any real c, and gives (i) Σq\|b′\|² = Σq\|b\|² and (ii) Σ(cq)\|b′\|² = cΣq\|b\|². The draft fixes b′ = b, c = f > 0, adds ω ≥ 0 (used only for its third clause), states three q at once (ω with c = f; m and 1 with c = 1), and asks for all three sums together. K5 states `object-geometry` c1 in one formal reading and proves it; K5b derives the drafted energy clause from it at b′ = b, c = f. The `object-geometry` SPEC was written at 22:31, after the message (22:21), so the draft could not cite it.

## 2. `bsm-new-particles`: c1 `Patterns.Finite.Modal.modal_spectrum_realizable`

| Declaration | The class, in words | Gate | Verdict |
|---|---|---|---|
| `modal_spectrum_realizable` | every index type with decidable equality, every finite nonempty S, μ > 0, ω > 0, J, E: (i) the signed list J is realized on S with energy E ⟺ Σ_S ω\|J\| ≤ E; (ii) for every finite index type, every finite set of integer lists misses one with an even total | G, the card word for word (its `[Nonempty ι]` comes from S nonempty) | AGREE |
| `modal_floor_circular` | the same class, at the floor: every mode circular | G (corollary; labelled "Instance of") | AGREE AFTER CORRECTION (D2) |
| `signature_energy_ray` | every S, μ, ω₁, J_* > 0, positive multiples n, integer r: floor (ω₁J_*)Σn\|r\| | G (corollary; labelled "Instance of") | AGREE AFTER CORRECTION (D2) |
| `partner_floor_substitutions` | five modes, n_i = i + 1, r = (−1,1,0,2,0) and (−1,1,0,0,0): floors 11E_* and 3E_* (recomputed), E_* = ω₁J_* free | W (the card's test) | AGREE (D10) |

Premises: the electric modal Form (UNTRACED, right); AS-P11 (UNTRACED, in the instances only, right); J_* = e/(2κ) with P5's κ (UNTRACED in SPEC 3.5) is not named, but J_* stays a free positive variable, so nothing rests on it. Law list: none. Members: obvious (S = {a}, μ = ω = 1, J = 0, E = 0). Recomputed: the per-mode bound ω\|J\| ≤ E on 2000 exact samples and (ii)'s construction on 2000 random finite sets, 0 failures.

## 3. `geometry-baryon-constraints`: C1 `history_total_kept`

| Declaration | The class, in words | Gate | Verdict |
|---|---|---|---|
| `history_total_kept_iff` | every n, q and relation `Occurs`: kept on every finite history ⟺ kept on every phase step and every occurring step | G (the card's converse, for every N) | AGREE |
| `history_total_kept` | every n, q, `Occurs`, `Conserved` with A3 item 5 (`Conservation Occurs Conserved`) and `Conserved q`, every N and every history of phase steps and occurring steps | G, the card word for word | AGREE AFTER CORRECTION (D5, D9) |
| `history_one_roll` | every passes, `Occurs`, `Conserved`, input x with ROLLS-OCCUR **at x** (`RollsOccurAt`), every roll from x: the total kept and the face condition | G (the card's N = 1 test; labelled "Instance of") | AGREE AFTER CORRECTION (D2) |
| `history_mixed_control` | every occurring step from a normalized input on two faces to whole shares: that face's indicator is not conserved | G (the card's negative control; labelled "Instance of") | AGREE AFTER CORRECTION (D2) |

**The repaired reading.** `history_total_kept` is stated on `Occurs` alone (the card: "no outcome form used"); `history_one_roll` takes `RollsOccurAt passes Occurs x` at the input that collapses, and calls the per-input `face_condition_of_conservation`. The universal `RollsOccur` appears nowhere in the draft. **A member with a nonzero conserved total (K1):** three faces, q = (3, 3, 5), input (3/5, 4/5, 0), `Occurs` the rolls from that input, `Conserved` = {q}: the axiom, `Conserved q`, ROLLS-OCCUR at the input, an occurring collapse from the mixed input to face 0, then a free phase step, and the total 3 (nonzero) kept over the history, with q differing between options (3 ≠ 5). The history theorem is not vacuous.

| Premise | Where used | Draft's label | Audit |
|---|---|---|---|
| A3 item 5 | `hax`, `hq` | AXIOM | right |
| Its per-roll formal reading | `hax` | UNTRACED, "per-process" | right; word D5 |
| Free evolution, each coefficient turns its phase (GEO-X-20; each Form selected) | `Step`'s first branch | UNTRACED | right; the same map `phaseMap` is the library's centre-shift form (AlwaysCollapse: "MS A3's form, UNTRACED as a general law"): the statement holds for every θ, so it covers both readings; say so (D9) |
| ROLLS-OCCUR at the input | `history_one_roll` | UNTRACED | right |
| HAPPENS, WHOLE-OPTIONS, SUPPORT (`SharesSumOne`, `WholeShares`, `Roll`) | `history_one_roll`, `history_mixed_control` | not named | UNTRACED as formalizations (CollapseAxiom); D9 |
| ATTR-READ (B as such a total) | named | UNTRACED | right (n1, Claude's a1) |

Law list: A3 item 5 (AXIOM); nothing else. No premise of general relativity.

## 4. `force-carrying-excitation`: X-1 `emission_outcome_admitted`

| Declaration | The class, in words | Gate | Verdict |
|---|---|---|---|
| `emission_outcome_admitted` | every finite option set, every per-option family of spaces (possibly empty), P₀ ≥ 0, s > 0, g the pass indicator, Σ P₀g > 0, P₁ the renormalized odds: g = 0 ⟹ P₁ = 0; P₁ > 0 ⟺ P₀ > 0 and every space passes; P₁ > 0 and J > 0 ⟹ J ≥ s; on TRIP-PHASE, the wave exists ⟺ WholeTurn | G, stronger than the card (the second clause adds the converse) | AGREE AFTER CORRECTION (D5, D6) |
| `emission_filtered_odds` | every finite option set, filter, parts, chance function on the three chance premises, REGION-ACTION, the volume form, positive totals: the collapse library's odds are the renormalized ODDS-1 odds | G (a corollary of `OddsJoin.filtered_odds`; labelled "Instance of") | AGREE AFTER CORRECTION (D2) |
| `emission_two_options` | two options, every s > 0 and positive preweights: actions s and s/2 give odds 1 and 0 | W (the card's test: one failing and one passing option) | AGREE |

**Members.** `emission_two_options` is the card's member. K2 builds a stronger one: two options with the collapse library's own odds (`Defined.odds` with h = id, which meets the three chance premises), REGION-ACTION and the volume form met, every hypothesis of `emission_outcome_admitted` met with P₁ the library's odds, odds 1 and 0 (recomputed); and the same input (3/5, 4/5), whose failing option is occupied, carries a NONZERO conserved total (7) under A3 item 5 with ROLLS-OCCUR at it. The draft's X-1 itself takes no conserved total and uses neither `RollsOccur` nor `RollsOccurAt`; nothing in its call chain (`filtered_odds`, `wholeTurn_pos_ge`, `wave_exists_iff_wholeTurn`) uses either.

**Two facts about the class, for the statement of X-2 (Claude's a1), not corrections:** K4: on the card's definition of g, an option whose emitted whole has no internal wave passes vacuously (SPEC n5: what makes such an amount whole is not stated by 3.1). K3 (general in n, q and the filter): with A3 item 5 and ROLLS-OCCUR at a normalized input, every passing occupied face j has Σ_i (q_i − q_j)\|b_i\|² = 0 over ALL occupied faces, those that fail the filter included; with one passing face and one occupied failing face, every conserved reading takes the same value on both.

| Premise | Where used | Draft's label | Audit |
|---|---|---|---|
| ODDS-1 (settled) | P₀ | settled | right (THEORY_COMMON 2a); the draft allows every P₀ ≥ 0 |
| FILTER-ODDS | `hg`, `hfilter` | UNTRACED | right |
| AN-1 (s > 0) | `hs` | AN-1 | right; s stays free (s = ħ not used) |
| ChanceMerge, ChanceNonneg, ChanceCertain; REGION-ACTION; `PhysVolOfOption` | `emission_filtered_odds` | UNTRACED | right (OddsJoin's labels) |
| TRIP-PHASE, ROUTE-TURN, EXIST-READING | the fourth clause | AXIOM | right |
| ANCHOR-EXT | the fourth clause (`TripRoutes`) | OBSERVED | right by the library ("OBSERVED, provisional"); the FCE SPEC does not name it, though the docstring says "The SPEC assigns": D6, F1 |
| "An emitted whole's waves" | `A`, `J` | DEFINITION | right; the empty case: K4 |

Law list: the standing-wave axiom (AXIOM); FILTER-ODDS, REGION-ACTION and the chance premises (UNTRACED, on the law list already). No premise of general relativity.

## 5. The reply's claims

| Claim | Verdict |
|---|---|
| "All seven frozen cards are proved. Lean checked all 37 theorem and lemma declarations. There are zero sorry, GAP, or STOP entries." | AGREE (my compile) |
| "The first run produced no diagnostics. The second reported only propext, Classical.choice, and Quot.sound for every declaration." | AGREE |
| "I used the built modules in LEAN\patterns because the working copy lacked the repaired conservation module." | AGREE (checked, read only) |
| "No card uses an IMPORT." | AGREE AFTER CORRECTION (D1) |
| Note 1 (c1) | AGREE AFTER CORRECTION (D1) |
| Note 2 (c3): "the exact correction at the origin" | AGREE: the correction is to SPEC 3.6's row, not to card c3, which has e > 0 (S1); "check the specified library preparations, including their exact per-line shares": AGREE AFTER CORRECTION (D3) |
| Note 3 (c4) | AGREE |
| Note 4 (c5) | AGREE AFTER CORRECTION (D4, D7) |
| Note 5 (BSMNEW c1) | AGREE |
| Note 6 (BARYON C1) | AGREE (word: D5) |
| Note 7 (FCE X-1): "uses the standing-wave AXIOM and its OBSERVED ANCHOR-EXT input as specified" | AGREE AFTER CORRECTION (D6: as the library labels them) |

## 6. The proof gate, strength, reframing, words

- **G1:** every public declaration names its card. **G2:** no drafted statement repeats a library one; `colour_wave_scale_invariance` is related to `Pilot.Closed.C_LIFT_scale` (λ² at fixed M, 0 < λ < 1) but is the different statement 3.10 asks for; `clockChange_modal`'s per-mode clause carries A.131 (SPECIFIC there, now replaced); c5 is the instance of `object-geometry` c1 (1c). **G3:** no approximation; fixed numbers only in the W tests; `2π` is the circle's own turn; the bands 0, −1 are an existence witness. **G4:** no place singled out; `L` occurs only as the electric interval's length in `ModalState`, not the place L. **G5:** none. **G6:** `line_count_iff`, `history_total_kept_iff` and X-1's second clause exceed their cards. **G7:** each corollary carries a card's test or a SPEC correction (S1, S2). **G8 (the reply gives no tally; mine):** N = 8 card statements (7 cards, c4 in two) and 10 general corollaries; I = 2; W = 6; 11 private steps; S = 0, T = 0. The SPECs said W = 0; each W waits for the author's yes by name (d2). **G9, G10:** no physics proof written; this check carries G1 to G9.
- **Nothing weakened; nothing reframed.** No statement is weaker than its card, no UNTRACED premise is relabelled DERIVED, no result is moved behind an added condition. The one unnamed premise is D1's IMPORT. Nothing concludes against a statement of the theory.
- **Rule 14:** none of "wrong", "refutes", "contradicts", "disproves" in the prose; "fails" only for an option failing the whole-turn test, as the SPEC words it.
- **Full precision:** every number exact; no physical constant enters (s, J_*, G unused).
- **Words:** "mass" (lines 450, 484, 501, 601, 696, and the variable `mass`, 667 to 676), "parameters" (571), "per-process" (899; reply note 6), "weight" (943; reply note 7). "Count" is used only for numbers of lines: allowed.

## 7. Corrections

### To the draft (id, place, old words, new words, why)

- **D1.** Lines 310 to 312 (`colour_wave_cone`). Add: "The `free` clause is the stationary equation of the selected action; reading it as how a colour wave evolves rests on the Form (CC-P01, CC-P02, UNTRACED) and the variation as physics (IMPORT, SPEC 3.1). E and J carry their names by DEF C-1." Reply, opening: "No card uses an IMPORT." → "c1 (iii)'s free solution, read as physics, rests on the variation (IMPORT, SPEC 3.1); no other card uses an IMPORT." Why: a premise used without its label (T2).
- **D2.** Lines 320, 811, 826, 909, 920, 968: "Instance of `X`" → "Corollary of `X` (general; no number)" for `colour_wave_two_occupied_iff`, `modal_floor_circular`, `signature_energy_ray`, `history_one_roll`, `history_mixed_control`, `emission_filtered_odds`. Why: G8 and the instance requirement; "Instance of" is kept for substitutions.
- **D3.** Lines 545 to 547 and 554 to 556. Old: "Instance of `lines_free_at_reading`. DERIVED for the three positive bands of `three_harmonics` …" New: "Its first clause is the instance of `lines_free_at_reading` at M = 1, ν = 2, e = 1/2, j = 1/4 (a boundary point), k = 3 (resp. every k > 0). The other clauses are the library's `three_harmonics` (`k_harmonics`, `k_line_wave`), cited: an existence statement gives no particular coefficients, so they are witnesses of the fibre, not substitutions." Reply note 2 likewise. Why: the docstring claims a derivation the proof does not make.
- **D4.** Lines 632 to 635 (`clock_change_canonical`). Add: "An instance of `object-geometry` c1 (ii) `modal_totals_kept` at b′ = b, c = f > 0, for q = ω (c = f) and q = m, 1 (c = 1)." In the next edition, make it a call of `modal_totals_kept` once that card is drafted (G2, G7: one proof where three stood); until then, state each infinite clause on its own `HasSum` (the energy clause needs only the energy sum; K5b). Why: 1c.
- **D5.** Words: "positive mass" / "every mass" (450, 484, 501) → "positive inertia coefficient M" / "every M"; "the mass coefficient" (601) → "the coefficient M"; "The registered mass" (696) → "The registered inertia μ/f"; the variable `mass` (667 to 676) → `coef`; "the positive parameters" (571) → "the positive constants"; "per-process formal reading" (899; reply note 6) → "per-roll formal reading" (the library's words); "surviving weight `hZ`" (943) → "positive surviving total `hZ`"; reply note 7 "positive input weights" → "positive input odds"; "the trial unit" (659, 660) → "the trial normalization (CC-P05; a preparation's normalization, not a unit: SPEC a2)". Why: WORDS (no "mass", "weight", "process", "parameters").
- **D6.** Lines 945 and 946. Old: "The SPEC assigns it, ROUTE-TURN and EXIST-READING to the standing-wave axiom, with ANCHOR-EXT labelled OBSERVED." New: "TripsWholeTurn labels TRIP-PHASE, ROUTE-TURN and EXIST-READING AXIOM (the standing-wave axiom, msg_1047) and ANCHOR-EXT OBSERVED, provisional. An option whose emitted whole has no internal wave passes by the definition of g; what makes its amount whole is not stated here (SPEC n5)." Reply note 7: "as specified" → "as the library labels them". Why: the FCE SPEC 3.1 does not name ANCHOR-EXT (F1); K4.
- **D7.** Lines 657 and 695. "Instance of `InternalModes.clock_change_canonical`" → "Instance of `object-geometry` c1 (ii), through `clock_change_canonical` until that card is drafted"; line 696: add "(`space-charge` c1)". Why: the holders of 5 December.
- **D8.** Reply: add the G8 line of section 6. Why: G8.
- **D9.** Lines 898 to 901 (`history_total_kept`). Add: "The free step is every phase map: it contains GEO-X-20's free evolution and the library's centre-shift reading of the same map (AlwaysCollapse, UNTRACED as a general law). `history_one_roll` and `history_mixed_control` also use HAPPENS, WHOLE-OPTIONS and SUPPORT (UNTRACED as formalizations). Each conserved reading is read by one named observer (A3.2); with q the amount of energy the history form is A3.1's, with q a momentum component A3.4's; nothing about how the Collapse works is used." Why: every premise named; GR_PROMPT section 4 (which of A3.1 to A3.4 a use of conservation is).
- **D10.** After `partner_floor_substitutions`: cite `Roster.partner_floors`' first and fifth clauses (`cost` = 11, 3) as its instances, the floor being E_*·`cost r` (G6). Optional.

### To `space-colour` SPEC

- **S1.** 3.6. Old: "so ∀(e, j) in the cone, ∀k ≥ k₀ (1 if e = ν\|j\| > 0, else 2), a wave with exactly k occupied lines". New: "so ∀(e, j) in the cone with e > 0, ∀k ≥ k₀ (1 if e = ν\|j\|, else 2), a wave with exactly k occupied lines, and no other k; at (0, 0) only the zero wave (k = 0) (`line_count_iff`)". Why: false at the tip (K6).
- **S2.** c1 (iii). Old: "a two-line smooth twisted free solution". New: "a smooth twisted free solution on the two lines of bands 0 and −1, both occupied exactly when ν\|j\| < e (`colour_wave_two_occupied_iff`)". Why: on the boundary only one line can be occupied.
- **S3.** c3 Test. Old: "`three_harmonics`, `k_harmonics` and the up's `k_line_wave` follow by substitution." New: "are witnesses of the fibre c3 says is nonempty, at M = 1, ν = 2, e = 1/2, j = 1/4 (a boundary point)". Why: D3.
- **S4.** c5 and H2: `object-geometry` c1 (ii) now holds `clock_change_canonical`; c5 becomes a citation, with `clock_registration_finite` the K_C instance. Why: one holder.
- **S5.** 3.1 against 3.2 and c1: 3.1 labels the variation as physics IMPORT; 3.2 and c1 carry the free solution on CC-P01, CC-P02 only. Name the IMPORT wherever a "free solution" is read as physics. Why: D1.

### To `bsm-new-particles` SPEC

- **B1.** c1, G8 (N = 1) and R4 ("c1 has no holder yet"): `space-charge` c6 now holds `modal_spectrum_realizable` (SERIES-ALIGN-3, queue N1); this SPEC still lists it as its own. It becomes a citation. Why: one holder.

### To `geometry-baryon-constraints` SPEC

- **G1.** C1, "free evolution (b_{i+1} = phaseMap θ b_i)": add that `phaseMap` is also the library's centre-shift form (UNTRACED as a general law) and that C1 holds for every θ, so both readings are covered. Why: D9. Nothing else: the card is met at full strength.

### To `force-carrying-excitation` SPEC

- **F1.** 3.1, hypotheses: add "ANCHOR-EXT (OBSERVED, provisional; `TripRoutes`)" beside the axiom's TRIP-PHASE, ROUTE-TURN and EXIST-READING (AXIOM), as `wave_exists_iff_wholeTurn` takes them.
- **F2.** X-1, "the trip action J_a(o)" → "the trip reading J_a(o) (one trip's action is 2πJ_a(o); WholeTurn(s, J) tests J/s ∈ ℤ)". Why: the library's convention, `TripPhase s (2πJ)`.
- **F3.** n5: add "on X-1's indicator, an option with no internal wave passes vacuously (K4)".
- **F4.** For a1 and X-2 (Claude), a note, not a change: K3.

### To `object-geometry` SPEC

- None. The drafted c5 is an instance of its c1 (ii) (1c); K5 is one formal reading of c1 the deriver may compare with.

## 8. Not yet understood (exact statements)

1. Why a physical colour wave obeys the stationary equation of the selected action (CC-P01, CC-P02 UNTRACED; the variation as physics IMPORT; `space-colour` n2, c6).
2. What makes the emitted amount whole for an option with no internal wave (`force-carrying-excitation` n5); X-1's filter is silent there (K4).
3. Which reading of the Geometry is baryon number (ATTR-READ; `geometry-baryon-constraints` n1): C1 holds for every q.

## 9. For the project manager

- **Holders, not the draft:** c5 (`object-geometry` c1), BSMNEW c1 (`space-charge` c6) and `clockChange_modal` (`space-charge` c1) moved after the message; the next edition places the drafted proofs at those holders (D4, D7, B1, S4).
- **Not done here:** a kernel replay (the reply claims none).
- **For Codex:** `object-geometry` c1 (its general form; K5 may serve as a cross-check); D10.
- **For Claude:** S1 to S5, B1, G1, F1 to F4 (SPEC text); X-2's statement with K3 and K4 in view (a1).

## 10. For the author

Nothing to ask. Things to know: all seven general cards are proved on the standard axioms with no gap; the history form of A3 item 5 holds with a nonzero conserved total on the repaired reading of ROLLS-OCCUR; one specification row (`space-colour` 3.6) was wrong at the tip of the cone and the draft proves the corrected statement; six worked examples or tests are in the Lean, none of which goes into a document without your yes by name.
