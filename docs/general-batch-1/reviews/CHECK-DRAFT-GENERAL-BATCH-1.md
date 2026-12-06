**State, Sat 5 Dec 2026, 22:44 PST (by `date`): DONE.** THEORY_COMMON read (its read-first list as far as the draft needs: the physics instructions handed to me, `PREMISE_RULE.md` and the proof gate as `MESSAGE.md` carries them word for word, the words list through `check_words.py`); GR_PROMPT.md not read: no declaration of the draft uses conservation, a clock rate, gravity or a causal boundary (ANTI C2 states a zero weighted sum; reading it as A3 item 5 is `attr-antiparticle` 3.7's, not the card's). Read: the brief (section "Added 21:36 PST" of `specs\SERIES_WAVE_1_MESSAGES.md` with its COMMON block), the model brief `specs\CHECK-DRAFTS_2026-12-04_MESSAGES.md`, the model report `docs\quark-up\reviews\CHECK-DRAFT-QUARK-UP.md`, the deriver's task `codex_tasks\DRAFT_GENERAL_BATCH_1.md`, `codex\draft_general_batch_1\MESSAGE.md` (its headings, the proof gate, and the seven SPEC texts by a line diff against today's files), the draft `GeneralBatch1.lean` whole, `CODEX_REPLY.md` (its prose and output block; its code block is byte-identical to the draft), the seven SPECs at their Part T, cards, lists and premise tables, `specs\SERIES_ALIGN_3_QUEUE.md`, and in the Lean roots the library statements named below (about 400 KB in all). No question for the author. Next: the project manager.

**Headline.** The draft compiles in my copy: exit 0, no warning, 39 theorems and 9 definitions, every one on `propext`, `Classical.choice`, `Quot.sound` only (no `sorryAx`, no other axiom); the 39 axiom lines are identical, line for line, to the reply's. **The claim "12 cards, 0 GAPs, 0 STOPs" holds after a hard test:** every card is drafted at its SPEC's full strength or stronger, every hypothesis is met by a member of its class (K2b, K9, K10 and the draft's own tests), no STOP was owed, and the two places where a SPEC line is false as printed (C-U1 (c) at 𝓘 = 0; the amount-of-energy C1 test "members pointing one way give 0") were proved false and replaced by the exact corrected statements, as the task asked. **Verdicts on the 39 declarations: 26 AGREE, 13 AGREE AFTER CORRECTION, 0 DOES NOT AGREE.** The corrections are labels and docstrings, not mathematics: one hypothesis carries a closing the SPEC calls not yet understood without saying so (`closed_height`, D2); the 41 roster rows are labelled IMPORT where `bsm-pattern` a5 has them UNTRACED until traced (D8); G4 is shown as a HINT where its SPEC calls it a central principle (D5); OPL-0107 and the SA-8 thirds are unnamed in the signed images (D9); three general corollaries carry "Instance of", which marks a worked example (D1). **N2:** the drafted c2 gives no charge of size 3 or more for any whole of at most four parts (K7a, all p + q ≤ 4), and ±3 first at five parts, (p, q) = (4, 1) and (1, 4) (K7b): `bsm-pattern`'s "p + q ≥ 4" reads "p + q ≥ 5" (S7). The reply cites no file outside the message and the Lean roots (no Downloads folder).

# CHECK-DRAFT-GENERAL-BATCH-1: the independent check of Codex's draft of the twelve general cards of seven specifications

## 0. What was checked, and how

- **The draft:** `docs\general-batch-1\codex_draft\GeneralBatch1.lean` (sha256 `11cd7b68…87e3`), identical to the code block of `CODEX_REPLY.md` (compared as text) and to Codex's working file (the same hash; one read-only listing and hash of `patterns_codex2\Drafts\`, made before I applied the brief's "never touch any Drafts\ folder" to reading; nothing written there).
- **Compiled:** a copy, `LEAN\patterns_codex2\check_general_batch_1\GeneralBatch1.lean` (the draft plus one `#print axioms` line for each of its 9 definitions), with `lake env lean check_general_batch_1/GeneralBatch1.lean` from `LEAN\patterns_codex2\` (every import is built there): exit 0, 11 s, 48 axiom lines, all three standard axioms only (`run1_output.txt`). Free memory 14.1 GB before the run; two Lean processes of Codex were running; one of mine at a time. No `lake build`.
- **The checker's statements:** `GeneralBatch1Check.lean` (the draft, four more imports of built modules, statements K1 to K10 at its end), compiled the same way: exit 0, linter warnings only, every K on the three standard axioms (`check_run2.txt`). `TotalsKeptBridge.lean` (KB1 to KB3), which needs `CollapseFromObservation.TotalsKept`, built only in the `patterns` root: compiled with `lake -d LEAN\patterns env lean check_general_batch_1/TotalsKeptBridge.lean` (the file stays in my folder; nothing written in `patterns`): exit 0, standard axioms (`check_run3_patterns_root.txt`).
- **Recomputation:** `recompute.py` (exact fractions; mpmath at 60 digits): 21 checks, 0 FAIL (`recompute_output.txt`). One check first failed by a defect of my script (a saturated member's radicand rounds to 10⁻⁶⁰, whose root is 10⁻³⁰); the tolerance is now the root of the working precision, said in the script.
- **What Codex saw against today's files** (`spec_diff.py`, `spec_diff.txt`; MESSAGE.md written 22:03, three SPECs changed at 22:04 to 22:08 by SERIES-ALIGN-2). **No card of this batch changed.** One line each:
  - `unit-electric-charge`: path placeholders `<>` filled; the public repository named; 3.6's ROLLS-OCCUR clause and a8's "done" (SERIES-ALIGN-2): C-U1, C-U2 unchanged.
  - `attr-antiparticle`: path placeholders; the repository; list (b) note (4) on SC-b6: C1 to C3 unchanged.
  - `bsm-pattern`: path placeholders only.
  - `geometry-where-when-what`: identical.
  - `units-distance-velocity`: identical.
  - `attr-amount-of-energy`: path placeholders only.
  - `geometry-baryon-constraints`: state line; the triality statement cited at `quark-attributes`' `net_count_integrality`; C1's home beside `collapse-decay` D-6: C2 unchanged.
- **Files outside the message:** the reply cites only `LEAN/patterns_codex2/Drafts/GeneralBatch1.lean` (its own file) and the draft cites `TotalsKept.lean, line 154` (a Lean root file; KB1 confirms the claim). No Downloads folder; none opened by me.

Gate column in the tables: G = GENERAL (new), R = a restatement of a library result, I = an instance in a general class (no number), W = a worked example (a number or data), C = a constraint check on observed rows.

---

## 1. `unit-electric-charge` (C-U1, C-U2)

**State line:** 10 declarations: 6 AGREE, 4 AGREE AFTER CORRECTION; both cards at full strength; C-U1 (c) as printed is false at 𝓘 = 0 and the draft proves the corrected statement (K1); C-U1's main clause is already in the library (G2, S1).

| # | Declaration | SPEC | The class it is shown for, in words | Gate | Verdict |
|---|---|---|---|---|---|
| 1 | `fixed_action_every_circulation` | C-U1, 3.4 | every μ, ω > 0, every 𝓘 ≥ 0, every j with \|j\| ≤ 𝓘 | R: it is `Patterns.Finite.Algebra.single_mode_realizable` (←), E = ω𝓘 written for E/ω = 𝓘 | AGREE AFTER CORRECTION (D3) |
| 2 | `different_turns` | C-U1 (a) | every μ, ω, s > 0, every n ∈ ℕ, every j off sℤ with \|j\| ≤ ns | G (a general clause of the card, not a worked example) | AGREE AFTER CORRECTION (D1) |
| 3 | `lattice` | C-U1 (b), 3.6 (iii) | every μ, ω, s > 0, every n ∈ ℕ (0 included), every m ∈ ℤ with \|m\| ≤ n | G (as 2) | AGREE AFTER CORRECTION (D1) |
| 4 | `normalized` | C-U1 (c) | every μ, ω > 0, every 𝓘 ≥ 0, every c: at 𝓘 > 0 the quotient fills [−1, 1]; at 𝓘 = 0 only 0 (Lean's division by zero) | G; the SPEC's line corrected (S2, K1) | AGREE |
| 5 | `zero_action` | C-U1, the endpoint 𝓘 = 0 | every μ, ω > 0, every state of zero energy: J = 0 | I of `single_mode_realizable` (labelled so) | AGREE |
| 6 | `closed_height` | C-U1 (c), "m/n on both closings" | every s, 𝓘 > 0, every J with \|J\| ≤ 𝓘 on both closings | G; one hypothesis carries a closing the SPEC calls not yet understood, unnamed | AGREE AFTER CORRECTION (D2) |
| 7 | `registered_angle_not_charge` | C-U2, 3.7 | every μ > 0, every unit direction d; the scaling clause for every t > 0 (the SPEC's pseudo code had λ = 2) | G; its first clause holds for every reading of X alone (K2); its scaling clause repeats `Forces.Projection.scaled_mode` (G2 note in D4) | AGREE (D4 is a docstring note) |
| 8 | `thirds_test` | C-U1 Test | μ, ω > 0 at s = n = 1, j = 1/3 | W; the library's `electric_cycles_differ` is its instance only in its whole-turn conjuncts (K3; S3) | AGREE |
| 9 | `three_senses_test` | C-U1 Test | every μ, ω, s > 0 at n = 1, m ∈ {−1, 0, 1} | W; the library's `three_senses` computes three given amplitude pairs, so it is a witness of this class, not a call of it (S3) | AGREE |
| 10 | `fourfold` | C-U2 Test | every μ > 0, every unit d, every X, V, at factor 2 | W | AGREE |

**Premise table.**

| Premise | Where used | Draft's label | Audit |
|---|---|---|---|
| The electric Form P1 to P4, P6 (SEL-01: selected, sufficient, not unique), with its readings `modeE`, `modeJ` (the ellipse family of `Patterns.Finite.Algebra`) and `Electric.modeJ` = μ ε(X, V) | 1 to 10 | "DERIVED on the electric Form (SEL-01)" | right |
| The turn's closing, J ∈ sℤ: the standing-wave axiom (AXW, AXIOM, msg_1047) on TRIP-DOMAIN (not yet understood) | `closed_height` (`signed`); in 2, 3 the whole turns are conclusions about numbers | "named closings" | **missing** (D2) |
| The common oscillator phase's closing, 𝓘 ∈ sℤ: TURN-Q (UNTRACED, selector); SPEC 2.4: "Whether the common phase closes too is not yet understood" (n3) | `closed_height` (`ordinary`) | not named | **missing** (D2) |
| A registered direction: CU-P09 (EQP4's r(z), UNTRACED), one instance of d | 7, 10 | UNTRACED | right |
| s > 0 a unit; s = 1 in the tests (a unit choice) | 2, 3, 6, 8, 9 | in binders | right |

**Law list.** None introduced. Met: the whole-turn closing (AXIOM, the author's), TURN-Q (UNTRACED, selector), which enters only `closed_height`'s `ordinary`. No premise of general relativity; no textbook law.

**Hypotheses met by a member.** C-U1: μ = ω = 1, 𝓘 = 1, j = 0; (a) by `thirds_test`; `closed_height` by 𝓘 = s, J = 0. C-U2: d = (1, 0) (K2b). **Empty derivations.** `fixed_action_every_circulation` is the library's realizability restated (two lines). C-U2's first clause is carried by the velocity alone: β(X, d) depends on X only and J on V, so the stronger statement "no function of X alone gives J" holds (K2); the scaling and sign clauses are the content that ties the angle to the charge.

---

## 2. `attr-antiparticle` (C1, C2, C3)

**State line:** 7 declarations: 3 AGREE, 4 AGREE AFTER CORRECTION; all three cards at full strength (C3 over every type W, wider than the card's finite W); the library's `continued_real_clock`, `one_coordinate` (circulation clauses, K5a, K5b) and `signed_total_allows_pair_absence` (KB3) are now shown to be instances; C3's reversal is the library's D (K4).

| # | Declaration | SPEC | The class it is shown for, in words | Gate | Verdict |
|---|---|---|---|---|---|
| 11 | `continued_readings_general` | C1, 3.3 | every finite index, every continued subset, every real matrix (no symmetry), every two real vectors; the bilinear and the conjugate-first readings | G | AGREE AFTER CORRECTION (D5, label) |
| 12 | `kept_totals_allow_absence` | C2, 3.7 (i) | every n, every weights q, every amplitudes b with Σ q_j\|b_j\|² = 0 | G (stated on `CollapseAxiom.wtotal`, one definition with `TotalsKept.weightedTotal`: KB1) | AGREE AFTER CORRECTION (D6) |
| 13 | `modal_room_general` | C3, 3.10 | every type W of wholes, every k, every integer labels c and charges Q, every μ > 0, every positive ω_i, every J_* > 0 and κ, e on equation (1) | G | AGREE AFTER CORRECTION (D7) |
| 14 | `plane_test` | C1 Test | Fin 2 with ε, every coordinate and velocity vector | W; the library's statements follow from C1 (K5a, K5b) | AGREE |
| 15 | `diagonal_test` | C1 Test | β = δ, every finite index, every continued subset, every real vector | I; the library's `partial_rotation` sums over a sub-Finset of any type: it is this on the subtype (not shown here) | AGREE |
| 16 | `pair_absence_test` | C2 Test | n = 2, q = (1, −1), b = (1, 1), with the zero vector for absence | W; the library's own statement (with ![0, 0]) is KB3 | AGREE |
| 17 | `roster_room` | C3 Test | the 41 roster rows, k = 4 labels (B, S, C, B′), every positive ω on Fin 5, every μ, J_*, κ, e on (1) | C | AGREE AFTER CORRECTION (D8) |

**Premise table.**

| Premise | Where used | Draft's label | Audit |
|---|---|---|---|
| G4, antimatter as matter with one distance imaginary | C1's docstring (no hypothesis) | "HINT, msg_903, msg_941" | **understated**: SPEC 3.3 has "G4 (a central principle; HINT msg_903, msg_941 behind it)" (D5) |
| QUADRATIC-READOUT, SIGNED-ATTRIBUTES (the decoders read on continued coordinates) | the physical reading of C1 | UNTRACED | right |
| ATTR-READ (a total read as Σ q_j\|b_j\|²) | the physical reading of C2 | UNTRACED | right |
| Equation (1), κJ_* = e/2 | C3 (`cal`), 17 | UNTRACED | right |
| q = κJ (reading κΣJ as the charge) | C3's conclusion κΣJ = eQ | not named | the SPECs hold it at two labels: `attr-antiparticle` 3.4 "EL-P5, UNTRACED"; `unit-electric-charge`'s premise table "CU-P05 … now DEFINITION (QD1)". Cited both, chosen neither (For the project manager) |
| AS-P11, the label modes as hadron numbers | the reading of C3 and of 17 | not named | **missing**: card C3 asks for it, with the constituent reading as IMPORT, comparison only (D7) |
| The 41 roster entries (`Patterns.Finite.Roster`: AS-P11 vectors (2I₃, B, S, C, B′), generated from an assistant's table) | 17 | "IMPORT assignments" | **relabelled upward**: `bsm-pattern` a5, "until traced, UNTRACED" (D8) |
| D, the reflection of each electric mode | C3 (B ↦ −B) | "reflection in the second coordinate" | right: K4 shows it is `Electric.reflect` on displacement and velocity, i.e. `Reversal.electricD` |

**Law list.** None introduced. Met: equation (1), AS-P11, ATTR-READ, QUADRATIC-READOUT, SIGNED-ATTRIBUTES (UNTRACED); AS-E03's table (IMPORT, a listing). No premise of general relativity.

**Hypotheses met.** C1, C2 have none beyond data (C2 by b = 0, and non-trivially by 16); C3: κ = 1, J_* = 1, e = 2 (K10). **Empty derivations.** C2's hypothesis is its conclusion unfolded (the zero vector's total is 0). C3's charge sum holds by the construction (the first mode carries 2Q_w − Σc_w), then (1); on the roster the first mode carries 2I₃ on all 41 rows (recomputed), and the proton reads (1, 1, 0, 0, 0)J_*, (1/2, 1/2, 0, 0, 0) e under (1), as 3.10 says.

---

## 3. `bsm-pattern` (c1, c2, with its instances)

**State line:** 7 declarations: 4 AGREE, 3 AGREE AFTER CORRECTION; c1, c2 at full strength; the three named instances compiled without editing any other file, and each library statement follows (K6a, K6b, K6c); N2 recomputed (section 9).

| # | Declaration | SPEC | The class it is shown for, in words | Gate | Verdict |
|---|---|---|---|---|---|
| 18 | `sum_fixes_no_part` | c1, 3.6 | every finite index with two distinct members, every additive commutative group with a nonzero element, every list r, every part k | G | AGREE |
| 19 | `sole_part` | 2.6, the boundary | every index with at most one member, every additive commutative monoid | G; it is needed only as c1's boundary, which SPEC 2.6's wording omits (S8) | AGREE AFTER CORRECTION (D12, docstring) |
| 20 | `whole_charge_range` | c2, 3.4 (iii) | every two rational share values one step apart, every p, q ∈ ℕ (both zero included) | G (recomputed by brute force at four share pairs, p, q ≤ 6; the step-one hypothesis is needed: at a step of 2 the formula fails) | AGREE |
| 21 | `total_fixes_no_component` | c1 Test | Fin 5, ℤ, transfer 1 | W; the same proposition as the library's `Roster.total_fixes_no_component` (K6a) | AGREE AFTER CORRECTION (D8 label, D11 name) |
| 22 | `allocation_freedom` | c1 Test | every n ≥ 2, every real allocation | I; the library's whole `Quarks.Up.Inertia.Lemma.allocation_freedom`, centre clause included, follows (K6b) | AGREE (D11 name) |
| 23 | `signed_choice_range` | c2 Test | the thirds, every p, q, with the per-share baryon number | I (the thirds are SA-8's anchors) | AGREE AFTER CORRECTION (D9) |
| 24 | `signed_images` | c2 Test | (3, 0), (0, 3), (1, 1) | W; the same proposition as the library's `Composition.signed_images` (K6c; recomputed) | AGREE |

**Premise table.**

| Premise | Where used | Draft's label | Audit |
|---|---|---|---|
| H-ADD, u − d = 1 as the step of two shares of one whole | c2 | UNTRACED | right |
| The thirds u = 2/3, d = −1/3 (SA-8's two routes: charges OBSERVED, contents IMPORT) | 23, 24 | not named | **missing** (D9) |
| BN-E15, per-share baryon number | `signedChoices` | IMPORT | right |
| OPL-0107, one third of baryon number per forward part, minus one third per reversed part | `signedChoices`' second coordinate | not named | **missing** (D9) |
| AS-P11 signed assignments; the roster's five columns | 21 | none | UNTRACED at source, IMPORT values; the rows UNTRACED until traced (a5) (D8) |
| The inertia stores as any reals | 22 | none | right: c1 is mathematics over ℝ; the stores' ownership (DEF IN1b, UNTRACED) is the library theorem's reading |

**Law list.** None introduced. Met: H-ADD, OPL-0107, AS-P11 (UNTRACED); BN-E15 (IMPORT). Unreviewed premises a result here rests on: H-ADD (c2), and for 23, 24 OPL-0107 with BN-E15.

**Hypotheses met.** c1 by 21; c2 at the thirds (u − d = 1). **Empty derivations.** 24 is `decide` on the three finite sets after c2; 19 is the one-part sum.

---

## 4. `geometry-where-when-what` (c1, c2)

**State line:** 6 declarations: 5 AGREE, 1 AGREE AFTER CORRECTION; both cards at full strength; c1 holds on a wider class (any measurable structure on E), with the exact condition under which the Bochner centre is the first moment over the total (its third conjunct).

| # | Declaration | SPEC | The class it is shown for, in words | Gate | Verdict |
|---|---|---|---|---|---|
| 25 | `share_centre_eq_whole_centre` | c1, 3.6 (i) | every real Banach space E with any measurable structure, every measure, every nonnegative measurable ρ of positive finite total and finite first moment, every finite index, every factor c_k ≥ 0 on ONE-SUPPORT | G | AGREE |
| 26 | `two_bump_centre` | c1 Test | every density written as a sum of two profiles, one positive factor | I | AGREE |
| 27 | `independent_centres` | c1 negative control | every two distinct points of ℝ, the sum of their point measures | I (a witness family for the card's "exist") | AGREE |
| 28 | `overlap_factorizes` | c2, 3.5 | every σ-finite (X, ν), (Y, μ), 𝕜 ∈ {ℝ, ℂ}, every inner-product space V over 𝕜, every L² profiles and internal waves, on FACTOR | G | AGREE |
| 29 | `overlap_one_profile` | c2 Test | one profile of unit squared norm, every internal waves | I | AGREE |
| 30 | `real_overlap` | c2, "its real part" | every L² data as in 28 | G (the card's second clause) | AGREE AFTER CORRECTION (D1: "Instance of" on a clause of the card) |

**Premise table.**

| Premise | Where used | Draft's label | Audit |
|---|---|---|---|
| ONE-SUPPORT, ρ_k = c_kρ (GEO-X-11) | 25 (`hShare`) | UNTRACED | right |
| FACTOR, φ = ψ(x)u(y) with μ not depending on x (GEO-X-11) | 28 (`hA`, `hB`, the product measure) | UNTRACED | right |
| The place of a part: the centre of its density (3.6; `momentum`'s centre of energy) | `centre` | a definition in the file | right |

**Law list.** None. **Hypotheses met.** c1: a point measure, a constant density, factor 3 (K9); c2: any probability measure with the constant profile 1. **Note on 25.** In Lean the centre is the Bochner centre; when x ↦ ρ(x)x is not Bochner integrable both sides take the value 0 and the equality still holds; the third conjunct names the exact condition (integrable ⟺ almost-everywhere strongly measurable, under the moment hypothesis), which a Borel structure on a finite-dimensional E (M3,1's block) meets. Nothing is narrowed.

---

## 5. `units-distance-velocity` (U-3)

**State line:** 2 declarations, 2 AGREE; U-3 at full strength; the draft's `ZeroEquation` is definitionally the equation conjunct of the library's `WholeWaveEquation` at the zero wave (K8a), and the library's SPECIFIC `pde_conjunct_idle` proves the draft's instance word for word (K8b), so it becomes "Instance of U-3" (S9).

| # | Declaration | SPEC | The class it is shown for, in words | Gate | Verdict |
|---|---|---|---|---|---|
| 31 | `equation_part_forces_no_speed` | U-3, 3.7 (ii) | every C > 0, every positive assignment of internal speeds with one v_s ≠ C, every supplied internal operator that sends zero to zero | G | AGREE |
| 32 | `electric_double_test` | U-3 Test | v = `electricDouble C` | W; one proposition with `pde_conjunct_idle` (K8b) | AGREE |

**Premise table.** PRODUCT-ISO (`OneSpeedProduct`), UNTRACED: right. The symbol's external block τ² − C²\|k\|² enters `OneSpeedProduct`'s definition; the library labels it PRODUCT-EXT (IMPORT), and SPEC a1 relabels it SA-5 with SA-6: not named in the draft (a note for a1's relabel, D13). Each internal operator `lap` "supplied by its Geometry": in binders, right. **Law list.** None introduced. **Empty derivation.** The zero wave solves every linear homogeneous equation; "the equation part forces no speed" is exactly that, and the second clause is `one_speed_product_iff`.

---

## 6. `attr-amount-of-energy` (C1)

**State line:** 4 declarations, 4 AGREE; C1 drafted stronger than its card ((iii) as an equivalence, which 3.8's "exactly when" says); the card's Test "members pointing one way give 0" is false as printed and the draft proves the corrected statement and a general counterexample class (S10; recomputed: two aligned members with P = 1, H = 2, C = 1 give invariant² = 12).

| # | Declaration | SPEC | The class it is shown for, in words | Gate | Verdict |
|---|---|---|---|---|---|
| 33 | `rest_invariant_superadditive` | C1, 3.8 | every real inner-product space, every C > 0, every finite family (the empty one included) with C‖P_k‖ ≤ H_k | G (recomputed on 400 random families at 60 digits) | AGREE |
| 34 | `balanced_test` | C1 Test | every family with zero total momentum (the card's opposite pair is one) | I | AGREE |
| 35 | `aligned_test` | C1 Test, corrected | every family whose members point one way | I | AGREE |
| 36 | `aligned_counterclass` | C1 Test, corrected | every nonempty family of identical momenta with a common H > C‖p‖ | G (a general counterexample class) | AGREE |

**Premise table.** None: C1 is mathematics with no physical word (the draft: "No physical identification is used"); the physical readings of 3.8 (light's H = C‖P‖ OBSERVED through IMPORT conversions, SA-5, A3-M and NONNEG-BIND UNTRACED) are C2's and C3's, not drafted here. **Law list.** None.

---

## 7. `geometry-baryon-constraints` (C2)

**State line:** 3 declarations: 2 AGREE, 1 AGREE AFTER CORRECTION; C2's four clauses at full strength; C1 was not Codex's (it waits on the library repair) and is not drafted.

| # | Declaration | SPEC | The class it is shown for, in words | Gate | Verdict |
|---|---|---|---|---|---|
| 37 | `separate_readings_match` | C2, 3.4 | every real x, i, β, h, d; for (3) every integer b, f, m with 2i = m on a match; for (4) every finite family with fixed b, f and doubled i readings differing by even integers | G (recomputed, 500 exact cases) | AGREE |
| 38 | `reach_residual` | C2 Test | every real x, i, β, h and every target residual | I | AGREE |
| 39 | `roster_parity` | C2 Test (3.4 (I)) | each of the 41 roster rows | C (recomputed: 2Q = 2I₃ + B + S + C + B′ and the sum even on all 41) | AGREE AFTER CORRECTION (D8) |

**Premise table.** The residual of the exported readings (charge, I₃, baryon, H_f), real numbers: "no classification enters the algebra": right. In 39: the roster rows (AS-P11 vectors, UNTRACED until traced; values IMPORT) labelled "IMPORT classification entries" (D8); `classified_residual` is the hadron identity on the 41 names (Gell-Mann–Nishijima, IMPORT; held as a constraint at 3.2): not named (D8); each row's charge is a whole number by the data type (C-1, OBSERVED): not named. **Law list.** The hadron identity (IMPORT) enters only 39, as a read-back. **Empty derivation.** 39 says 2Q is even.

---

## 8. The reply's claims

| Claim | Verdict |
|---|---|
| "All 12 frozen cards are proved. The draft contains 39 theorem declarations … zero warnings … only `propext`, `Classical.choice`, and `Quot.sound`. GAPs: 0. STOPs: 0." | AGREE (my compile, section 0; the zero GAPs and STOPs tested in section 10) |
| "The only file changed was Drafts/GeneralBatch1.lean." | NOT RECHECKED beyond the file's identity (the brief excludes the Drafts folder) |
| The table of theorems and premises | AGREE AFTER CORRECTION: ANTI C1's G4 (D5); ANTI C3 and BARYON C2's roster "IMPORT" (D8); BSM c2's missing OPL-0107 and SA-8 (D9); UEC C-U1's closings (D2) |
| Note UEC C-U1 ("At I = 0 … Ordinary normalization is undefined there") | AGREE; it is the correction S2 |
| Note UEC C-U2 ("This excludes every angle-only function") | AGREE; it excludes every function of X alone (K2) |
| Note ANTI C2 ("I separately checked by `rfl` that it equals `TotalsKept.weightedTotal` definitionally") | AGREE (KB1); the check was not in the file and is now in mine |
| Note ANTI C3 ("This construction works for every label list, including the empty list") | AGREE (K10 is the empty list) |
| Note BSM c1, c2; WWW c1, c2; UNITS U-3; BARYON C2 | AGREE |
| Note ENERGY C1 ("This corrects the alignment-only test") | AGREE (S10; recomputed) |

## 9. N2: what the drafted c2 gives

c2 at the thirds: a whole of p forward and q reversed parts carries exactly the charges −p/3 − 2q/3 + m, 0 ≤ m ≤ p + q, and its baryon number is (p − q)/3 (OPL-0107 with BN-E15). A charge is whole exactly when the baryon number is (recomputed for p, q ≤ 8; it is 3 ∣ p + 2q ⟺ 3 ∣ p − q). So:
- **at most four parts:** every charge has size below 3, for every p + q ≤ 4 and every baryon number (K7a; the largest size is 8/3, at (4, 0) and (0, 4), where B is not whole);
- **five parts:** +3 at (p, q) = (4, 1), B = +1 (four up shares and one reversed down share), and −3 at (1, 4), B = −1 (K7b);
- in general the largest size of a whole charge at whole baryon number with N = p + q ≥ 2 parts is ⌊2N/3⌋ (from the formula: (N + p)/3 at the largest p ≤ N with p ≡ 2N mod 3; recomputed for N ≤ 8: 1, 2, 2, 3, 4, 4, 5).

`bsm-pattern`'s "c2 at p + q ≥ 4" (Meeting points, and n4) reads "p + q ≥ 5" (S7). For n4 this gives: the listed stop at ±2 is what composition allows for every whole of at most four parts; at five parts composition admits ±3, so whether a listed whole of five parts with |Q| = 3 exists is an observation, not a consequence of c2. The `bsm-new-particles` finding quoted in the queue item ((4, 1), p + q = 5) agrees with c2's own formula.

## 10. Zero GAPs and zero STOPs, tested

- **Full strength.** Each of the 12 cards was compared clause by clause with its SPEC line (sections 1 to 7): none is weaker; five are stronger (C-U2's scaling for every t > 0; ANTI C3 for every W; WWW c1 on any measurable structure; ENERGY C1 (iii) as an equivalence; BSM c1 (i) for every r at once). No result is moved behind an added condition: the added hypotheses are `hI : 0 ≤ I` (implied by \|j\| ≤ I) and the integrability hypotheses of WWW c1, all the card's own.
- **Where a card is false as printed** the draft proved the false case and the corrected statement (task's last paragraph): C-U1 (c) at 𝓘 = 0 (`normalized`, `zero_action`; K1) and the ENERGY Test (`aligned_test`, `aligned_counterclass`). A third place, SPEC `bsm-pattern` 2.6's "for every number of parts", is false at one part (`sole_part`); the card itself has the two-member hypothesis.
- **Hypotheses met** by a member of each class: sections 1 to 7 (K2b, K9, K10 built where not obvious).
- **Physics in a hypothesis without its label:** `closed_height`'s common-phase closing (D2) is the one hypothesis of a theorem that carries a premise the SPEC calls not yet understood without saying so; the other omissions are in readings and instances (D7, D8, D9), not in a general theorem's hypotheses. No hypothesis carries a textbook law, a premise of general relativity, or a point the SPECs give to Claude (C-U1's reading of 3.4, WWW c3, U-1, U-2, ENERGY C2, C3, BARYON C1 and every comparison with general relativity were left out, as the task says).
- **A STOP owed?** None: no line needed a textbook law in place of a premise, a change of a definition, a conclusion against the theory, a caveat the mathematics does not carry, or agreement with standard physics as a result. The two corrected test lines are mathematics.

## 11. The proof gate (G1 to G10)

- **G1:** every declaration names its card or point. Passes.
- **G2:** C-U1's main clause is `single_mode_realizable` (S1, D3); C-U2's scaling clause is `scaled_mode` (on `Quarks.Core.Types.Electric.modeJ`, the same formula as the draft's `Patterns.Analysis.Electric.modeJ`; D4). The three named BSM instances and `electric_double_test` restate library statements word for word (K6a, K6c, K8b): at the merge the library's become the calls, and the draft's copies are not kept (D11).
- **G3 (the number test):** the numbers are in tests only (W: 8 declarations; C: 2), each a substitution into a named general result; Fin 3 and Store in U-3 are the library's three distance coordinates (allowed) and the seven spaces; the thirds are SA-8's anchors. No approximation.
- **G4:** no L, no region. Passes.
- **G5:** no objection answered.
- **G6:** the general statements replace `signed_total_allows_pair_absence` (KB3), `pde_conjunct_idle` (K8b), `total_fixes_no_component`, `allocation_freedom`, `signed_images` (K6) and the circulation clauses of `continued_real_clock`, `one_coordinate` (K5) with nothing lost; `partial_rotation` (a sub-Finset of any type) and `electric_cycles_differ` (readings computed on `thirdsMode`) are not fully replaced (S3, S5).
- **G7:** `sole_part` is needed only as c1's boundary (S8); every other general declaration carries a card clause.
- **G8:** the SPECs say N = 12 new cards, S = W = T = 0. My tally of the 39 declarations: 18 G, 1 R, 10 I, 8 W, 2 C, S = 0, T = 0. The 8 W are the cards' own tests (each "Instance of" a named general statement); four of them (`pair_absence_test`, `total_fixes_no_component`, `signed_images`, `electric_double_test`) are library statements now shown as instances (gate 9: relabel and scrub), and none enters a document without the author's yes by name. The draft reports no G8 line; the next edition carries this one.
- **G9, G10:** no physics proof is written; this check carries G1 to G9.

## 12. Strength, reframing, rule 14, words

- **Nothing of the theory weakened**, with one label exception: G4 shown as a HINT where its SPEC calls it a central principle (D5). One premise is shown stronger than the files hold it: the roster rows as IMPORT where they are UNTRACED until traced (D8).
- **Reframing or refuting:** none. The draft concludes nothing against a statement of the theory; its "not" results (no function of the total gives a part; no angle-only reading gives the charge; the equation part forces no speed; the alignment-only test) are mathematics on their stated hypotheses.
- **Rule 14:** the reply and the docstrings say nothing about established physics; no comparison is drawn and none is owed by these cards. No word of the forbidden list ("wrong", "refutes", "contradicts", "disproves").
- **Full precision:** every number is exact (2/3, −1/3, 1/2, integers); no rounded value enters.
- **Words** (`check_words.py` on the reply's prose: 0; on the draft's docstrings: 2, "signed-count" at lines 413 and 420): "signed-count dictionary" → "the per-share baryon number" (`attr-antiparticle`'s PORT retires "count" for signed numbers); "mass" (lines 465, 491; the reply's notes WWW c1 and its table) → "total"; "ellipse parameter B" (line 237) → "ellipse amplitude B" (D10).

## 13. Corrections

### 13a. To the draft (`GeneralBatch1.lean` and `CODEX_REPLY.md`)

- **D1.** Lines 35, 47, 547. Old: "Instance of `fixed_action_every_circulation`. C-U1(a), …" / "Instance of `fixed_action_every_circulation`. C-U1(b), …" / "Instance of `overlap_factorizes`. DERIVED real overlap of the same L² factors." New: "C-U1 (a), for every s > 0, n ∈ ℕ and j off sℤ with \|j\| ≤ ns: a corollary of `fixed_action_every_circulation`." / "C-U1 (b), for every s > 0, n ∈ ℕ and \|m\| ≤ n: a corollary of `fixed_action_every_circulation`." / "c2, its real part, for all L² data: a corollary of `overlap_factorizes`." Why: "Instance of" marks a worked example (THEORY_COMMON 4); these are general clauses of the cards (G8).
- **D2.** Line 97. Old: "C-U1(c). DERIVED from both named closings, the budget and positive I,s." New: "C-U1 (c). DERIVED on two closings taken as hypotheses: `signed`, the turn's closing (the standing-wave axiom, AXIOM, on TRIP-DOMAIN, not yet understood), and `ordinary`, the closing of the common oscillator phase, which is not yet understood (TURN-Q, UNTRACED, selector; SPEC 2.4, n3); with the budget and positive I, s." The reply's table row for UEC C-U1 takes the same words. Why: a hypothesis carrying physics the SPEC marks not yet understood, unnamed (T2: a premise without its label).
- **D3.** Line 26, add: "It is `single_mode_realizable` (←) with E = ω𝓘 in place of E/ω = 𝓘; the new content of C-U1 is (a) to (c)." Why: G2.
- **D4.** Line 117, add: "The first clause holds for every reading computed from X alone (β(X, d) is one; K2): it is carried by the velocity. The scaling clause is `Forces.Projection.scaled_mode` for t > 0 (its `modeJ` is `Quarks.Core.Types.Electric.modeJ`, the same formula); cite it at the merge." Why: G2; the class said exactly.
- **D5.** Line 188. Old: "G4 (HINT, msg_903, msg_941) motivates the substitution." New: "G4 (a central principle, PR6 G4; the author's msg_903 and msg_941, HINT, behind it) motivates the substitution." Why: the SPEC's label (3.3); a central principle shown as a HINT is weaker (no watering down).
- **D6.** Lines 222 to 231 and 310 to 314. State C2 on `CollapseFromObservation.TotalsKept.weightedTotal` (built in the `patterns` root), drop the local abbrev `Anti.weightedTotal` (it shadows the library's short name), keep KB1 as the one-line bridge to `wtotal`, and make `pair_absence_test` the library's `signed_total_allows_pair_absence` with ![0, 0] (KB3). Why: the SPEC's Out names `weightedTotal`; one statement at its home.
- **D7.** Line 235, add: "B ↦ −B is the library's `Reversal.electricD` (`Electric.reflect` on displacement and velocity; K4). The identification of the k label modes with hadron numbers is AS-P11 with equation (1), UNTRACED; it differs from the constituent reading (IMPORT, comparison only): under (1) a proton's first three modes read (1/2, 1/2, 0) e against (2/3, 2/3, −1/3) e." Why: card C3 asks for this sentence; K4.
- **D8.** Lines 316, 402, 742 (and the reply's ANTI C3 and BARYON C2 rows). Old: "AS-E03's four labels on each of the 41 roster rows are IMPORT assignments." / "DERIVED for the five integer components of the roster." / "conditional on the IMPORT classification entries." New, in each: "The 41 rows of `Patterns.Finite.Roster` (AS-P11 vectors (2I₃, B, S, C, B′), generated from an assistant's table): UNTRACED until each is traced to its census row (`bsm-pattern` a5); their values are the listing's classifications (IMPORT)." For line 742 add: "Its content is that each row's charge is a whole number (C-1, OBSERVED) with `classified_residual`, the hadron identity on the 41 names (IMPORT; held at 3.2)." Why: a premise relabelled upward (T2).
- **D9.** Lines 413 to 414 and 420 to 421. Old: "The second coordinate is the supplied signed-count dictionary (BN-E15, IMPORT)." / "DERIVED at the thirds for all p,q, with the constant second coordinate of the signed-count dictionary." New: "The second coordinate is the per-share baryon number, +1/3 for each forward and −1/3 for each reversed part (OPL-0107, UNTRACED, with BN-E15, IMPORT)." / "Instance of `whole_charge_range` at SA-8's thirds (charges OBSERVED, contents IMPORT), for all p, q, with the per-share baryon number." Why: `bsm-pattern` 3.4's hypotheses; words.
- **D10.** Words: line 465 "positive finite mass" → "positive finite total"; line 491 "the card's mass and moment conditions" → "the card's total and moment conditions"; line 237 "the ellipse parameter B" → "the ellipse amplitude B"; the reply's WWW c1 row and note, "mass" → "total".
- **D11.** At the merge (for the Lean writer): the library's `Roster.total_fixes_no_component`, `Quarks.Up.Inertia.Lemma.allocation_freedom` and `Composition.signed_images` become calls of c1 and c2 (K6a to K6c), and the draft's same-named copies in `Patterns.Finite.Totals` are not kept; if kept, the draft's `allocation_freedom` (two conjuncts only) takes another name. `Patterns.Finite.residual` takes a name that says what it is (it sits in a shared namespace). Why: one statement, proved once (G2, G7).
- **D12.** Line 357, add: "The boundary of c1: with one part the total is the part, so c1's two distinct members are needed." Why: G7, and S8.
- **D13.** Line 569, add (at `units-distance-velocity` a1's relabel): "`OneSpeedProduct`'s external block τ² − C²\|k\|² is PRODUCT-EXT in the library (IMPORT), relabelled SA-5 with SA-6 by SPEC a1." Why: a premise inside a definition the theorem negates, unnamed.

### 13b. To the specifications (none edited here)

`unit-electric-charge`
- **S1.** The C-U1 card and E3. C-U1's main output is already `Patterns.Finite.Algebra.single_mode_realizable` (its ← direction, with E/ω = 𝓘). Add it to E3, and say C-U1's new content is (a) to (c). Why: G2 (the SPEC's search missed it, though E3 cites four statements of the same file).
- **S2.** C-U1 (c). Old: "(c) J/𝓘 takes every value of [−1, 1], and m/n on both closings." New: "(c) at 𝓘 > 0, J/𝓘 takes every value of [−1, 1], and m/n on both closings; at 𝓘 = 0 every state has J = 0 and the quotient is not defined." Why: false as printed at 𝓘 = 0 (K1; `normalized`, `zero_action`).
- **S3.** c3 and the C-U1 Test. Old: "`electric_cycles_differ` "Instance of C-U1"". New: "`electric_cycles_differ`: its whole-turn conjuncts are C-U1 (a) at s = n = 1, j = 1/3 (K3); its two readings are computed on `thirdsMode`." And the Test's "`three_senses`' three waves": `three_senses` computes three given amplitude pairs; the instance of C-U1 (b) at n = 1 is the draft's `three_senses_test`. Why: G6 (what the relabel can claim).

`attr-antiparticle`
- **S4.** None to the cards. Two labels of q = κJ on file: 3.4 "EL-P5, UNTRACED" against `unit-electric-charge`'s premise table "DEFINITION (QD1)": cited both, chosen neither (for the alignment pass).
- **S5.** C1 Test and the Lean against the gate: `continued_real_clock` and `one_coordinate` (their circulation clauses) are instances of C1 (K5a, K5b); `partial_rotation` sums over a sub-Finset of any type and is `diagonal_test` on that subtype (to write); `signed_total_allows_pair_absence` is C2's instance (KB3), as the PORT table says.

`bsm-pattern`
- **S6.** (Placement, from the queue) SERIES-ALIGN-3 B3 holds c2 in `quark-attributes`; the drafted theorem moves unchanged.
- **S7.** N2. Meeting points, old: "c2 at p + q ≥ 4 gives the composition side of their electric sectors \|m\| ≥ 3." New: "c2 at p + q ≥ 5 gives the composition side of their electric sectors \|m\| ≥ 3: at the thirds a whole of N ≥ 2 parts with whole baryon number carries \|Q\| ≤ ⌊2N/3⌋, so no whole of at most four parts carries \|Q\| ≥ 3, and ±3 first occurs at (p, q) = (4, 1), Q = +3, B = +1, and (1, 4), Q = −3, B = −1." n4, old: "read off c2 at p + q ≥ 4 once c2 stands"; new: "read off c2 at p + q ≥ 5 (no whole of at most four parts carries \|Q\| ≥ 3)". Why: c2's own formula (K7a, K7b; section 9).
- **S8.** 2.6. Old: "for every number of parts, another set of parts has the same total and a different value at any chosen part (c1)". New: "for every number of parts of at least two, … (c1); with one part the total is the part (`sole_part`)". Why: false at one part; the card has the hypothesis, the point drops it.

`geometry-where-when-what`
- None.

`units-distance-velocity`
- **S9.** The Lean against the gate. Old: "SPECIFIC, its general statement owed: `pde_conjunct_idle` (U-3)." New: "INSTANCE of U-3 (`electric_double_test` states it word for word, K8b), once U-3 is in the library." Why: G6, gate 9.

`attr-amount-of-energy`
- **S10.** C1 Test. Old: "members pointing one way give 0." New: "members pointing one way give 0 exactly when every member has H_k = C‖P_k‖; a nonempty family of identical momenta with a common H > C‖P‖ gives a positive invariant (`aligned_test`, `aligned_counterclass`)." And C1's (iii) may read "↔" (the draft proves both directions; 3.8 already says "exactly when"). Why: false as printed (recomputed: P = 1, H = 2, C = 1, two members: invariant² = 12).

`geometry-baryon-constraints`
- None to C2.

## 14. Not yet understood (exact statements)

1. Whether the common oscillator phase is a closed turn on which the standing-wave axiom acts (TURN-Q; `unit-electric-charge` n3); `closed_height` holds on it as a hypothesis.
2. Which reading of the continued coordinates is physical (QUADRATIC-READOUT, SIGNED-ATTRIBUTES; `attr-antiparticle` result 9); C1 is the algebra under every one.
3. Whether a listed whole of five or more parts carries \|Q\| = 3: c2 admits it from five parts; it is an observation.

## 15. For the project manager

- **Findings on the SPECs, not the draft:** S1 to S3, S5, S7, S8, S9, S10 above; S4 (two labels of q = κJ) and S6 (c2's holder) for the alignment pass.
- **Library duplications met** (for the Lean writer, with SERIES-ALIGN-3's L-tasks): the electric mode readings are defined three times (`Patterns.Finite.Algebra.modeJ` on the ellipse amplitudes, `Patterns.Analysis.Electric.modeJ` and `Quarks.Core.Types.Electric.modeJ`, the last two the same formula μ ε(X, V)); `CollapseAxiom.wtotal` and `TotalsKept.weightedTotal` are one sum under two names (KB1).
- **Builds:** `CollapseFromObservation.TotalsKept` and `Forces.Projection` are not built in `patterns_codex2`, which is why the draft uses `wtotal` and re-proves the scaling clause; D4 and D6 need a root where both are built.
- **Not done here:** a kernel replay; `partial_rotation` as an instance (S5).
- **For Claude:** C-U1's reading of 3.4, WWW c3, U-1, U-2, ENERGY C2, C3, BARYON C1, and every block on established physics, as the task said.

## 16. For the author

Nothing to ask. Things to know: the twelve general cards of seven documents are proved on the three standard axioms, no statement weaker than its specification; one label in a docstring understates your G4 (shown as a HINT where the specification calls it a central principle) and is corrected (D5); two lines of the specifications were false as printed at a boundary case and are corrected by the mathematics (S2, S10); and on the thirds no whole of at most four parts can carry an electric charge of size three, which first becomes possible at five parts (four up shares and one reversed down share give +3).

## Files

In `LEAN\patterns_codex2\check_general_batch_1\`: `GeneralBatch1.lean` (the copy, sha256 `934540…adec`), `run1_output.txt`; `GeneralBatch1Check.lean` (sha256 `e8a2a3…7a3b`), `k_block.lean`, `check_run2.txt`; `TotalsKeptBridge.lean` (sha256 `b53596…ca54`), `check_run3_patterns_root.txt`; `recompute.py` (sha256 `9dd17a…2d5e`), `recompute_output.txt`; `spec_diff.py`, `spec_diff.txt`; `reply_prose.md`, `draft_docstrings.md` (the texts given to `check_words.py`).
