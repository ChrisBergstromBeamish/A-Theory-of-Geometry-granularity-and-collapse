# BUILD-unit-electric-charge · hand-back (wave 4, a rebuild in the new form)

**State (Sun 6 Dec 2026, 12:38 PST, by `date`).** DONE: the first-pass page `TR\docs\unit-electric-charge\unit-electric-charge.html` (about 159 KB), its tools (`tools\build.py`, `check.py`, `render.py`, `make_open_proofs.py`, `pagetext.py`, `readme.txt`), its parts (`parts\p00_head.html` to `p13_tail.html`), `OPEN_PROOFS.json` (17 rows), `OBJECT_PROPERTIES.json` (20 rows), the check outputs and the renders in `reviews\BUILD-unit-electric-charge_work\`. `check.py` PROBLEMS 0 (section 9). Rendered in light and dark with headless Edge, 12 blocks each, and looked at. Nothing derived new; no Lean written or changed; no SPEC, derivation, FROZEN file, other document, Lean root, HANDOFF or FOR_CHRIS edited; no build; no push; no sub-agents. GR_PROMPT.md read; PROOF_GATE.md read; THEORY_COMMON read. NEXT (not mine): the wave's pass (register, the three object lists, insights), the review of this page, the author's answers.

Brief: `specs\BUILD_WAVE_1_MESSAGE.md` with `specs\BUILD_COMMON_v2.md` (item 4, rebuilds); the author's hold on proofs (6 December 2026) and on the angle between spaces (6 December 2026: "We assume possibilities exist unless we can prove they can't."; "We haven't determined the answer."). Read: the two briefs, PROOF_GATE, GR_PROMPT, THEORY_COMMON, T7 and the standing additions, the article template, the SPEC whole, FROZEN.json (no row of this document), the register (rows by search), CENTRAL_INSIGHTS v0.1 (the list, entries 5, 6 and the supporting entries), the published page (its Markdown, sections 1 to 14, the verdict, the inventory, "What is not yet understood" and the observations; its verification script not read), the standing-wave axiom's file, A3 v0.6, DEF Q-1's rows, ANCHORS v0.2 (AN-1, AN-7, AN-8), OBSERVATIONS (OC-1, OC-5, OC-6), the November check's two quoted lines, the Lean statements cited (public v1.2.0 and the root, by line), the two drafts (`attr-standing-waves` whole; `general-batch-1`'s Charge section) and CHECK-DRAFT-GENERAL-BATCH-1's UEC section, DERIVE-LOCAL-FACTOR's LF-8, `space-charge`'s hand-back, Section 5 and OPEN_PROOFS, the author's archive files quoted.

## 1. The title, and why it is that strong

"The Unit of Electric Charge: On the Standing-Wave Axiom, Every Wave of the Electric Space That Makes Its Own Trips Carries a Whole Number of One Step Δ = κ_Qħ, the Same for Every Family, Every Value of the Space's Constants and Every Clock Rate; the Observed Whole Charges Select the Value-Plane Turn Over the Common Oscillator Phase; No Internal Space of Its Own Is Shown to Be Needed for the Unit" (the SPEC's working title, kept).

- "On the Standing-Wave Axiom": the whole steps rest on the axiom (AXIOM, the author's "yes" of 2 December 2026); its proof from the Geometry is owed (n1). Not stronger.
- "Every Wave … That Makes Its Own Trips Carries a Whole Number of One Step Δ = κ_Qħ": `electric_whole_turn`, `wave_exists_iff_int` (public), `whole_turn_charge` (public, reviewed), s = ħ (AN-1), q = κ_Q J_Q (DEFINITION). TRIP-DOMAIN ("makes its own trips") is in the title.
- "the Same for Every Family, Every Value of the Space's Constants": `whole_turn_charge` holds for every μ, v, L and its step κs names none of them; one s, one κ_Q (the axiom's wording; the definition).
- "and Every Clock Rate": `clockChange_modal` (placed, reviewed) for every f > 0; its physical reading rests on CU-E1 (UNTRACED) and `space-charge` b5, said in 3.3 and the claim box ("every clock rate f > 0 of the space's clock").
- "the Observed Whole Charges Select the Value-Plane Turn Over the Common Oscillator Phase": the common closing alone admits every turning in [−𝓘, 𝓘] (`single_mode_realizable` (←), public, reviewed; `electric_realization`, public; C-U1 (a) `different_turns`, in scratch, checked) and the observations OC-1, OC-6 as constraints. The join of the amplitudes to the cycles' coefficients (COMMON-READING) is owed as a one-line Lean statement; it is mathematics derived on the published page (CU-E2), so the title is not stronger than its carriers.
- "No Internal Space of Its Own Is Shown to Be Needed": the November check (cited), the separating-pair criterion (draft, checked) with no separating pair on file.

## 2. Each claim with its carriers

| Point | Claim | Carriers (state) |
|---|---|---|
| 3.1 | ∮Θ = 2πJ_Q on every modal wave, mode by mode, part by part; the turn returns every wave; the return selects nothing | `signed_turn_integral` (public, REVIEWED); `electric_turn_action`, `electric_turn_returns`, `cycle_action` (public, PROVED, review pending); `turn_action_general`, `tripPhase_not_implied_general` (draft, checked AGREE); `tripPhase_not_implied` (SPECIFIC) |
| 3.2 | On the axiom J_Q ∈ ħℤ ⟺ q ∈ Δℤ; one unit; every step has a wave; zero occupied | `wave_exists_iff_wholeTurn`, `wave_exists_iff_int`, `no_wave_of_lossy`, `electric_whole_turn`, `wholeTurn_iff` (public); `shared_action_unit` (draft); `whole_turn_charge`, `three_senses` (REVIEWED); `circular_witness`, `electric_realization` (public) |
| 3.3 | One Δ for every finite family; the same at every f > 0; exact opposition under a bound below one step; the two-constants line; the electric entry ≥ ω₁\|m\|ħ read f times | `whole_turn_charge` per whole (substitution); `clockChange_modal` (PLACED, reviewed); `only_zero_under_one_step`, `unique_sector_in_band` (root, proved); algebra (no Lean); `electric_energy_bound`, `electric_equality_case` (REVIEWED) |
| 3.4 | The two cycles and their actions; C-U1 and (a) to (c); the selection | `cycle_action`, `reading_electricTurn`, `closing_of_two_pi`, `cycle_wave_exists_iff` (public); `single_mode_realizable`, `electric_realization`; C-U1 in scratch (`fixed_action_every_circulation`, `different_turns`, `lattice`, `normalized`, `zero_action`, `closed_height`); OC-1, OC-6 |
| 3.5 | Shares; D-SPACE against D-JOINT; no separated fraction on D-SPACE | `signed_shares`, `share_realization` (REVIEWED), `actionBudget_proof` (root); `signed_return_iff`; `domain_tests_general`, `opposite_phase` (draft) |
| 3.6 | Kept in every collapse; constant between collapses; neither gives the other | `collapse_keeps_of_conservation`, `separate_totals_kept` (root); `change_requires_collapse` (draft), `turning_const_of_whole` (placed, reviewed), `free_evolution_conserves`; `lattice`; A3 item 5, A3.4 (AXIOM); ROLLS-OCCUR (UNTRACED) |
| 3.7 | C-U2; continuous whole readings constant; q = κ_Q𝓘 cos θ; the separating-pair criterion | `registered_angle_not_charge` (draft), `scaled_mode` (root); `turning_const_of_whole`; `sphere_period` (public); `existing_readings_carry_iff`, `separating_pair_iff` (draft) |
| E1–E4 | the burden on the premises of whole charge by assignment, opposition by anomalies, conservation by a current, charge set by Einstein–Maxwell | as 3.2 to 3.6; the premises IMPORT, comparison side |

**Where the page says less than its carrier:** none found. Two places say exactly what the carrier says and no more, by the carrier's own domain: 3.1 (i) holds "for every modal wave" (the identification with the data of finite energy is `space-charge` b3, owed), where the SPEC wrote "for every wave of finite energy"; 3.3 (ii)'s "f/γ" is one value of f, while the reading of the wave by an observer in motion is `space-charge`'s owed item. One correction of the SPEC carried from its check: C-U1 (c) at 𝓘 = 0 (false as printed; the draft's corrected statement is used). Numbers on the page recomputed here: ħ at 40 digits and κ_Q = 2πe/h at 60 digits (both agree with AN-1 and the SPEC to every digit shown).

## 3. Departures from the SPEC, for the controller

1. **C-U1 and C-U2 are already proved in scratch** (`docs\general-batch-1\codex_draft\GeneralBatch1.lean`, namespace `Charge`; CHECK-DRAFT-GENERAL-BATCH-1: 6 AGREE, 4 AGREE AFTER CORRECTION, corrections applied). The SPEC still lists them as Codex's T1, T2 to come. The page cites the draft and copies its statements (Appendix C.1).
2. **C-U1's main clause is public twice over:** `Patterns.Finite.Algebra.single_mode_realizable` (←) and `InternalWaveSpeed.electric_realization`. The SPEC's `--lean-uses modeJ modeE` search missed it (the check's S1 says the same).
3. **c3's wording for `electric_cycles_differ`**: the check's S3 replaces "Instance of C-U1" by "its whole-turn conjuncts are C-U1 (a) at s = n = 1, j = 1/3; its two readings are computed on thirdsMode"; the page and OPEN_PROOFS use S3's words.
4. **Three one-line items of mathematics not in the SPEC's lists:** COMMON-READING (the amplitudes A, B joined to the coefficients b±: needed by 3.4 and 3.7), HISTORY-SUM (3.6 (i)'s history statement: no Lean), and 3.3 (iv)'s two-constants line (no Lean). Each is an OPEN_PROOFS row; none is written.
5. **a4's last item is answered on file:** the published page's action-anchor hint is RL-580, 7 November 2026, word for word as `ROOT_IDEAS_v1.0.md` E3 quotes it (central insight 5).
6. **E4** names Einstein–Maxwell's sourcing in its premise and points to `space-charge`'s E1 and DO-8, which the SPEC's E4 leaves to `space-charge`.
7. **Worked examples:** none on the page (W = 0, T = 0); the published page's seven are listed in 7.2 for the author's yes.

## 4. The audit of this document's Lean (by reading; nothing edited)

| Statement | Verdict | Reason |
|---|---|---|
| `Charge.fixed_action_every_circulation` (C-U1) | DUPLICATE | `single_mode_realizable` (←), and `electric_realization`, both public; at the merge a call |
| `Charge.different_turns` (C-U1 (a)) | ON CHAIN | 3.4 (ii) (a), (iii): the selection of the turn (the title) |
| `Charge.lattice` (C-U1 (b)) | ON CHAIN | 3.4 (ii) (b); 3.6 (iii) |
| `Charge.normalized` (C-U1 (c)) | ON CHAIN | 3.4 (ii) (c); one line from the main clause with `zero_action` (ONE-LINE candidate at the batch's audit) |
| `Charge.zero_action` | STEP | the 𝓘 = 0 endpoint inside `normalized`; could be private |
| `Charge.closed_height` | ON CHAIN | 3.4 (ii) (c), 2.4's conditional cos θ = m/n (with the common closing as a named hypothesis) |
| `Charge.registered_angle_not_charge` (C-U2) | ON CHAIN | 3.7 (i); force-electrostatic-overlap's LF-8 (R100); its scaling clause DUPLICATE of `scaled_mode` |
| `Charge.thirds_test` | SPECIFIC | s = n = 1, j = 1/3; general form `different_turns` |
| `Charge.three_senses_test` | SPECIFIC | n = 1, m ∈ {−1, 0, 1}; general form `lattice` |
| `Charge.fourfold` | SPECIFIC | t = 2; general form `registered_angle_not_charge` |
| `electric_cycles_differ` (public; this document's instance by the SPEC) | SPECIFIC | s = 1, 𝓘 = 1, J = 1/3; general form C-U1 (a) |
| `tripPhase_not_implied` (public) | SPECIFIC | J = 1/2, s = 1; general form `tripPhase_not_implied_general` (attr-standing-waves) |
| `third_phase_multipliers` (public) | SPECIFIC | 1/3, 2/3; general form `signed_return_iff` / `whole_turn_charge` |
| c3, the relabel | to come | docstrings only |

Numbers: ON CHAIN 5, STEP 1, DUPLICATE 1, SPECIFIC 6, UNUSED 0, to come 1 (14 rows). `three_senses` is ON CHAIN at `space-charge` and is called here (3.2 (v)).

## 5. Owed items, with holders (all in `OPEN_PROOFS.json`)

C-U1, C-U2 (this document; the batch); c3 (the root's Lean writer); COMMON-READING, HISTORY-SUM, the two-constants line (this document; Codex, if the audit says WRITE); n1 the trip's phase from the Geometry (the axiom's file, DT-2); n2 TRIP-DOMAIN (the axiom's file; R053); n3 the common phase (the selector; `space-charge` DT-1); n4 the tagged steps (the particle documents); n5 a composite (here, with `space-charge` b4; R010); n6 which products are separated wholes (the Collapse's outcomes; out of scope for how); n7 transport near e/3 (the charge-coupling response); a4 the sources (Codex); b5 and the observer in motion (`space-charge`); W.TRACE.QCFIGE (`space-charge` b3); the eight general statements of `attr-standing-waves`' draft (their holder; R264 for `domain_tests_general`).

## 6. Every premise, labelled, with the Granularity and the Collapse

| Premise | Kind | Could the Granularity or the Collapse carry it? |
|---|---|---|
| The standing-wave axiom | DERIVABLE (n1); until then AXIOM | the Granularity (its admissible waves are this test) |
| ANCHOR-EXT | OBSERVATION | no |
| TRIP-DOMAIN | JUST IS candidate, or OBSERVATION | the Granularity (admission); the Collapse (which outcomes leave as wholes) |
| TURN-Q | OBSERVATION decides (selected by OC-1, 3.4 (iv)), or DERIVABLE from the Form | no: the Geometry |
| The Form P1–P4, P6 | DERIVABLE (b1) or OBSERVATION | P6's finiteness: the Granularity (R064) |
| W.TRACE.QCFIGE | DERIVABLE (mathematics) | no |
| q = κ_Q J_Q; one κ_Q | DEFINITION (none needed) | no |
| QD1, QD2 | DECISION | no |
| s = ħ, one unit | JUST IS (registry 3.1) with the axiom's wording | the Granularity (its unit) |
| The SI's h and e | IMPORT (exact by definition) | no |
| AN-7, L5 | OBSERVATION through IMPORT | no |
| A3 item 5 | AXIOM; JUST IS candidate (registry 2.1) | the Collapse (keeps every declared total, DERIVED from A3) |
| ROLLS-OCCUR at the input that collapses | JUST IS candidate | the Collapse |
| A3.2 | AXIOM | no (the clocks of M3,1) |
| A3.4 | AXIOM; JUST IS candidate | the Collapse (acts at once) |
| CU-E1 | DERIVABLE (with b5) | no |
| PRODUCT-RETURN | DERIVABLE or JUST IS candidate | the Granularity |
| OC-1, OC-2, OC-5, OC-6 | OBSERVATION (through IMPORT reductions) | no |
| The additive reduction Q_mol = Zδ + Nq_n | IMPORT | no |
| CU-P09's direction r(z) | DERIVABLE at `space-charge-coupling` (UNTRACED today) | no |
| The angle between two spaces | DERIVABLE from the Geometry, or OBSERVATION | no: the Geometry |
| COMMON-READING | DERIVABLE (mathematics) | no |
| Textbook quantization, continuity, invariance, Einstein–Maxwell | IMPORT (comparison only) | no |

Unreviewed laws and imports results rest on: the selected Form (every point); CU-E1 (3.3 (ii) as physics); the reductions behind OC-5 (3.3 (iii) for the proton and electron); the catalogue's identifications behind OC-1 (3.4 (iv)). No result rests on a formula of general relativity, the Standard Model or Maxwell's theory.

## 7. Candidate insights

1. **C-U1's main clause, `single_mode_realizable` (←) and `electric_realization` are one statement in three copies.** DERIVED (all on file). Settles: the C-U1 row's main clause (ALREADY); `electric_realization`'s DUPLICATE verdict at `space-charge`.
2. **Observed whole readings select the cycle, on every space with two closed cycles.** C-U1 (a)'s form (data that pass one closing and fail the other) is pure mathematics on any two rate vectors whose readings differ; `inertia_cycles_differ` (SPECIFIC) is the same step for inertia. Candidate. Settles: part of R055 (TURN-5: the turns of the five other spaces) as "the observation selects", and the general form of `inertia_cycles_differ`.
3. **COMMON-READING is missing wherever a Form's amplitudes meet `TripsCycles`' coefficients** (here 3.4 and 3.7; every circle space's cycle statements). Candidate (one-line mathematics, per space). Settles: the COMMON-READING row and its analogues.
4. **Granularity's values are read the same on every clock.** `clockChange_modal` (K_Q) and `object-geometry`'s c1 (ii) (R221, every internal space) give it for every space. DERIVED on K_Q; candidate in general. Settles: the "every clock rate" clause of every space's unit; the OBJECT_PROPERTIES row.
5. **The Collapse need not exclude fractions.** Kept totals allow every separated pair (q, −q) (3.6 (iii)); the exclusion is the axiom's, on D-SPACE. DERIVED. Settles: keeps a property off the Collapse's list for its audit; points n6 at TRIP-DOMAIN.
6. **The action-anchor hint is dated on file** (RL-580, 7 November 2026, central insight 5). On file. Settles: a4's last item.
7. **"Charge changes only at collapses, by whole steps, with the total kept" is one statement for every internal space** (`turning_const_of_whole` is general; with HISTORY-SUM and A3 item 5). Candidate. Settles: HISTORY-SUM and the analogous rows of the other spaces.

## 8. Object properties

20 rows in `OBJECT_PROPERTIES.json`: Collapse 7 (keeps every declared total: DERIVED on ROLLS-OCCUR; ROLLS-OCCUR: JUST IS candidate; a whole's charge changes only in a collapse: DERIVED; kept totals alone allow every separated pair: DERIVED; which outcomes leave as separated wholes: NOT YET UNDERSTOOD; every change at once: AXIOM, JUST IS candidate; how overlapped wholes are tested: NOT YET UNDERSTOOD), Granularity 7, Geometry 6.

## 9. Checks

- `tools\check.py`: PROBLEMS 0 (30 public Lean links verified at v1.2.0 by `git show`; 37 draft links; 10 Lean-root references by line; 18 draft statements in Appendix C equal to their files; FROZEN.json: no row of this document; 8 points each with 2.k to 5.k; 4 figures with role and name, the animation honouring reduced motion; E1 to E4 each with five parts; 16 quotations of the author found word for word in his archives; no message number). Every word hit read: the NOTE hits are quotations (the author's, the published page's, the files') and code; the REPORT hits are status words (AGREE), "agree in every existing reading" (mathematics), "did not confirm" (an observation) and "Codex" as the writer of named tasks.
- `check_words.py`: 0 in our sentences, 0 in Lean names, 0 in the author's words.
- `check_numbers.py`: APPROX 0; CHOICE 11 (the Form's own "two values", "one clock reading", "one point" as a label, "both give …" of the two accounts, "one drop's charge" of an observation: none a chosen case of a general claim); VALUE 24 (observations at the files' digits, ħ, the SI values, κ_Q's 39 digits, α⁻¹ (anchors nothing), instances marked SPECIFIC, version labels, Lean's `nsq d = 1`). The published page's two rounded anchors appear only as quotations in 7.8.
- `check_local_links.py`: 0 problems once this hand-back exists (88 local, 32 web links).
- `check_L.py`: REGION 0; FORMULA 1, OTHER 14: every L is L_Q, Lean notation, or the note that says so (Section 3, opening note).
- `check.py`'s four NOTE hits, read: "spread" in OC-6's quoted words; "orthogonal" in the page's sentence that it says nothing about the angle between spaces; a hedge and an agreement word inside quotations (the author's; the November check's).
- Render: 12 blocks × light and dark, all written; looked at: the top, the block against established physics, Figures 1 to 4, Section 5, Appendix C. Two label overlaps in Figures 2 and 3 were moved and re-rendered. Readable in both themes.

## For the author

This page rebuilds "The unit of electric charge" from what is on file. Its result: on the standing-wave axiom, every electric wave that makes its own trips carries a whole number of one step, κ_Q times ħ, the same for every family of particles, every value of the space's constants and every clock rate; the observed whole charges pick the turn of the value plane, because a closing on the other cycle would allow every fraction; and no internal space of its own is shown to be needed. The tilt you asked about is kept open as you said on 6 December: an angle alone cannot read charge, so any reading of a tilt must carry the wave's size and sense. The two proofs this page needs are already proved in a draft and wait for the batch. Nothing here needs your answer now; seven worked examples of the old page wait for your yes by name (7.2), and which route fixes κ_Q (Millikan 1916 or the SI values) is for the anchors file (7.9).

## Tokens

As best I can tell: about 0.4 million tokens read into context (files, Lean listings, the published page, eight rendered images) and about 75 thousand written; with the context re-read at each step, a few million processed in all. No sub-agents.
