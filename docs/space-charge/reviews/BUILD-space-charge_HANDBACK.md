# BUILD-space-charge · hand-back (wave 3, Part III)

**State (Sun 6 Dec 2026, 11:59 PST, by `date`).** DONE: the first-pass page `TR\docs\space-charge\space-charge.html` (216,815 bytes; sha256 78967c85…f364), its tools (`tools\build.py`, `check.py`, `render.py`, `make_open_proofs.py`, `pagetext.py`, `readme.txt`), `OPEN_PROOFS.json` (17 rows), `OBJECT_PROPERTIES.json` (16 rows), the renders and check outputs in `reviews\BUILD-space-charge_work\`. `check.py` PROBLEMS 0. Rendered in light and dark with headless Edge and looked at (13 blocks each). Nothing derived new; no Lean changed; no SPEC, derivation, FROZEN file, other document, HANDOFF or FOR_CHRIS edited; no build; no push. GR_PROMPT.md read; PROOF_GATE.md read; THEORY_COMMON read. NEXT (not mine): the wave's pass (merge into the register and ledgers), the review of this page, the author's answers.

Brief: `specs\BUILD_WAVE_1_MESSAGE.md` with `specs\BUILD_COMMON_v2.md`; the instruction on the angle between spaces (the author, msg_1446). Read: those two, PROOF_GATE, GR_PROMPT, THEORY_COMMON, T7 and the standing additions, the article template, the SPEC whole, FROZEN.json rows of this document, the LEAN-P1 hand-back and REV-LEAN-P1 verdict section, LEAN-P1-FIX's state, the electric article v0.2's parts (intro, Sections 2, 3, 6, 7 as text) and its notes sections 1 to 3, the placed Lean's declaration lists, the public statements I cite (by line), DERIVE-OVERLAP sections 1 and 4, CENTRAL_INSIGHTS v0.1 entries 5 to 8, the register's rows found by search, A3's note, the author's archive entries quoted. No sub-agents.

## 1. The title, and why it is that strong

"The Electric Charge Space (K_Q): On Its Selected Form, Charge Is a Kept Turning Whose Energy Has a Floor and Is Not Set by the Charge; on the Standing-Wave Axiom, a Wave That Makes Its Own Trips Carries Only Whole Steps κ_Qħ, Every Step Realized"

- "On Its Selected Form": P1 to P4, P6 are UNTRACED, selected; c2 proves sufficient and not unique.
- "Charge Is a Kept Turning": q = κ_Q J_Q is a DEFINITION; J_Q kept in free evolution (`free_evolution_conserves`, reviewed, GENERAL) and in every collapse (A3 item 5, AXIOM, with `collapse_keeps_of_conservation` on ROLLS-OCCUR).
- "Whose Energy Has a Floor and Is Not Set by the Charge": `electric_energy_bound`, `electric_equality_case` (reviewed) and `single_mode_realizable` (reviewed, GENERAL). **Stronger than the SPEC's working title**, which leaves this out: it is the result that bears on general relativity's premise (E1), carried at full strength by public reviewed Lean; rule 8 asks for it. The title is the author's to change.
- "on the Standing-Wave Axiom, a Wave That Makes Its Own Trips Carries Only Whole Steps κ_Qħ": `wave_exists_iff_wholeTurn`, `whole_turn_charge`; s = ħ (AN-1).
- "Every Step Realized": `turnImage_proof` (root, proved, review pending) and `electric_realization` (public, GENERAL).

## 2. Each claim with its carriers

| Point | Claim | Carriers (state) |
|---|---|---|
| 3.1 | The Form meets T1–T9; every spectrum with 0 < ω₁ ≤ ω_n does; candidate 5's ratios differ for every n ≠ 1 | c2 `select_form_electric`, `electric_form_not_unique`, `formTargets_of_spectrum` (placed, reviewed, corrected, kernel-checked; not public) |
| 3.2 | Wave law, Dirichlet spectrum, orthogonality, energy identity on C¹ data | `electric_euler`, `dirichlet_spectrum`, `sine_orthogonality` (reviewed); `electric_modal_identification_goal_closed` (proved) |
| 3.3 | Kept in free evolution; kept in every collapse | `free_evolution_conserves` (reviewed, GENERAL), `electricJ_hasDerivAt_zero` (reviewed); `collapse_keeps_of_conservation` (root, proved) on A3 item 5 and ROLLS-OCCUR |
| 3.4 | q = κ_Q J_Q, DEFINITION; closing residual | DEF Q-1; `closingResidual_proof` (root, proved) |
| 3.5 | Three senses at equal energy; every orientation-reversing length-keeping map reverses J and keeps E | `three_senses`, `circular_witness`, `reflection_reverses` (reviewed); c3 `mirror_modal` (placed, reviewed) |
| 3.6 | Floor, equality case, every pair above realized, zero energy only for the zero wave | `electric_energy_bound`, `electric_equality_case`, `mode_bound`, `mode_bound_eq_iff`, `single_mode_realizable` (reviewed); `photonZeroWave_proof` (root, proved) |
| 3.7 | ∮Θ = 2πJ_Q; the turn returns every wave | `signed_turn_integral` (reviewed); `turnReturn_proof` (root, proved) |
| 3.8 | On the axiom: J_Q ∈ sℤ ⟺ q ∈ Δℤ; every step realized; s = ħ; Q1d | `wave_exists_iff_wholeTurn` (proved), `signed_return_iff`, `whole_turn_charge` (reviewed), `turnImage_proof` (root), `electric_realization` (proved, GENERAL); c4 `turning_const_of_whole` (placed, reviewed) |
| 3.9 | Not whole cancels on D-SPACE; a whole passes ⟺ total whole; D-JOINT differs; thirds listed | `signed_return_iff`; `joint_support` (root, no register row); `third_phase_multipliers` (reviewed) |
| 3.10 | Action budget; share range, every share realized; cross terms | `actionBudget_proof` (root); `signed_shares`, `share_realization`, `eps_add` (reviewed) |
| 3.11 | κ_Q fixed; s_Q = ħ tested; L_Q, v_Q, α_Q not fixed; three measurements needed; full digits | `Pilot/P/Constants.lean` (nonempty, Unfixed, Fixes, Needed: proved, review pending); `q_scaling_family`, `oil_voltage_inverse` (reviewed); c5 = `Pilot.Lin.coord_fixed_of_combination`, `row_needed` (citation) |
| 3.12 | On a clock of rate f: E′ = fE, J′ = J, q′ = q, every modal wave | c1 `clockChange_modal` (placed, reviewed) on CU-E1 (UNTRACED); physical reading waits on b5 |
| 3.14 | E_Q an entry of 𝓜 not set by q; converted by f if τ_Q is the platform clock | A3 items 1, 2 (AXIOM) with 3.6 and 3.12; `complete_amount` (Part I) |
| E1 | The burden is on the Einstein–Maxwell premise that the electric part of the source is set by q; DO-8 decides | 3.6's carriers; the premise IMPORT, comparison side |

Every number in 3.11 was recomputed here at 50 digits (ħ = h/2π in erg s; the two routes' percentages below ħ; the differences; the ratio 1.5304749377035900110; the routes times 2π; Millikan's printed h values' percentages): all agree with the page to every digit shown. "0.23%" (lithium above sodium) is the mean of the two lithium slopes against the sodium slope, 0.2301…%, shown at two digits.

**Where the page says less than its carrier:** none found. Where the page is weaker than the SPEC's or v0.2's wording, it is because the carrier is (each said on the page): the intro's v0.2 changes (Appendix D, column 4); Figure A without the three-mode mark (gate point 5).

## 3. Departures from the SPEC, each for the controller or the author

1. **The intro.** The SPEC's PORT row says: the published summary word for word with the author's three changes, the other changed sentences LISTED (D2). THEORY_COMMON §3 says the electric charge intro IS brought up to today's files (the author's msg_1105 "yes", msg_1107). I used v0.2's brought-up intro (copied by program) and list every changed sentence beside the published one in Appendix D, because the published wording says more than its carriers in some sentences and less in others (rule 9 forbids both). D2 stays the author's. Count: v0.2's notes table has 20 rows (5 of them the orthogonality rows) plus the date line; the SPEC's "17 other changed sentences" does not match my reading (15 non-orthogonality rows, 20 in all).
2. **The title** is stronger than the SPEC's working title (section 1).
3. **Figure A** leaves out the three-mode example's marks (gate point 5: a worked example awaits the author's yes by name; SPEC: "W = 1 only on the author's yes to A.66").
4. **The intro's two cross-references** "3.12" now point to 3.11 (this page's numbering, which follows the SPEC); the same in Appendix D's column 3. A change of a link only.
5. **The SPEC's list (c) is out of date:** c1 to c5 are written, placed, reviewed (REV-LEAN-P1: 23 declarations, 14 AGREE, 9 AGREE AFTER CORRECTION, 0 DOES NOT), corrected (LEAN-P1-FIX), built and kernel-checked (4 Dec, 23:28 PST). Only c6 is to state. `plan\PROOFS.json` still lists c1 to c5 as "to state" and has no rows for `Patterns.Math.SpaceChargeMath`, `Patterns.Spaces.Common`, `Patterns.Spaces.Charge` (for the register's next run).
6. **`tripPhase_not_implied` is SPECIFIC** (PROOFS.json's gate; J = 1/2, s = 1); the page cites `turnReturn_proof` as the general carrier of "the turn selects no value" and lists the general form as owed.

## 4. The audit of this document's Lean (by reading; nothing edited)

| Statement | Verdict | Reason |
|---|---|---|
| `turning_const_of_whole` (c4) | ON CHAIN | 2.8, 3.8 (Q1d); also `attr-standing-waves`' C4 |
| `mirror_modal` (c3) | ON CHAIN | 2.5, 3.5 |
| `clockChange_modal` (c1) | ON CHAIN | 2.12, 3.12, 3.14; becomes a one-line call of `object-geometry` c1 (ii) (R221) once that is placed |
| `select_form_electric`, `electric_form_not_unique` (c2) | ON CHAIN | 2.1, 3.1 |
| `formTargets_of_spectrum` | ON CHAIN | 3.1 (iii) (the targets select nothing beyond a positive least lowest frequency) |
| `evolveMode_clock`, `firstMode_readings` | STEP | used only inside c1, c2 |
| `energy_controls_modes` (RLP1-S1) | UNUSED | no claim needs it |
| `fixed_of_rowspan` (c5) | UNUSED | A.116 to A.120 call `Pilot.Lin.coord_fixed_of_combination`, its narrower instance (rational rows); either the cards re-point to it (then Pilot.Lin's is the DUPLICATE) or it leaves |
| `needed_of_dual` (c5) | UNUSED | A.113 to A.115 go through `fits_shift`; A.121 to A.123 use `row_needed` (another form) |
| `PureMath.eq_of_isPreconnected_of_mem_zmultiples` | STEP | inside c4 |
| `PureMath.coord_eq_of_sum_rows`, `exists_agree_ne_of_dual` | STEP | inside the two UNUSED c5 theorems |
| `PureMath.coord_fixed_iff_mem_span` | UNUSED | no card applies it (REV-LEAN-P1, G7) |
| Electric.lean: `free_evolution_conserves`, `electric_energy_bound`, `electric_equality_case`, `signed_turn_integral`, `signed_return_iff`, `whole_turn_charge`, `third_phase_multipliers` | ON CHAIN | 3.3, 3.6, 3.7, 3.8, 3.9 |
| Electric.lean: `mode_bound`, `mode_bound_eq_iff`, `evolveMode_invariants` | STEP | inside A.43, A.46, A.17 |
| Page proofs: `turnImage_proof`, `turnReturn_proof`, `actionBudget_proof`, `photonZeroWave_proof`, `closingResidual_proof` | ON CHAIN | 3.8, 3.7, 3.10, 3.6, 3.4 (proved, review pending) |
| `clockChange_proof` (A.131, one mode) | DUPLICATE | an instance of c1 (gate point 9: scrub once c1 is public) |
| `electric_whole` | DUPLICATE | A.43 with A.46 at J = ms (one substitution) |
| `electric_realization` | DUPLICATE | the ← half of `single_mode_realizable`, carried to modeE |
| `trip_electric_minimum` | DUPLICATE | `electric_whole_turn` with its bound passed through as a hypothesis |
| `ordinary_action_counterexample` | SPECIFIC | one pair (2s/3, s/3); general class (every pair with a + b ∈ sℤ, a − b ∉ sℤ) owed, held here |
| `three_mode_example` | SPECIFIC | a worked example; awaits the author's yes (D3) |
| The 37 read-back and arithmetic cards | SPECIFIC | by the number test; to `pattern-charge`, `quark-attributes`, `pattern-colour`, the anchors file (D3) |
| `modal_spectrum_realizable` (c6) | to state | WRITE under the minimum-chain test: `bsm-new-particles` 2.5 needs it and nothing on file carries the joint statement |

Numbers: ON CHAIN 18 (c1; c2's three theorems; c3; c4; seven of Electric.lean; five page proofs), STEP 8, UNUSED 4, DUPLICATE 4, SPECIFIC 2 statements plus the 37 read-back cards, to state 1.

## 5. Owed items, with holders (all in `OPEN_PROOFS.json`)

c6 (here; Codex); b1 the Form (here and the selector; R102); b2 the axiom from the Geometry (the axiom's file); TRIP-DOMAIN (the axiom's file; R053); C3-DOMAIN general (force-strong-overlap; R264); b3 identification W.TRACE.QCFIGE (pure mathematics, Codex) and what granular fixes (Granularity; R064); candidate 5's equation (Codex); b4 composite (here; R010); b5 τ_Q (here); the moving observer (here); c1 as a call of R221 (object-geometry); the general classes of the two SPECIFIC statements (here); the reviews of list (a) (47 cards, three re-audits); the step relation (observation); b7 (the author).

## 6. Every premise, labelled, with Granularity and the Collapse

| Premise | Kind | Granularity or Collapse? |
|---|---|---|
| A2 (K_Q electric charge's own space) | JUST IS (registry 1.1) | no: the Geometry's |
| P1–P4, P6 (the Form) | DERIVABLE (b1) or OBSERVATION decides | P6's finiteness could be the Granularity's (b3); the rest: no carrier on file |
| The variation as physics | IMPORT | no carrier on file |
| P5, q = κ_Q J_Q | DEFINITION (none needed) | no |
| QD1, QD2 | DECISION (none needed) | no |
| The standing-wave axiom | DERIVABLE (b2); until then AXIOM | the Granularity: its admissible waves are this test |
| ANCHOR-EXT | OBSERVATION | no |
| TURN-Q | DERIVABLE | no |
| TRIP-DOMAIN | JUST IS candidate / OBSERVATION | the Granularity's admission |
| PRODUCT-RETURN | DERIVABLE | the Granularity |
| s = ħ for every space | JUST IS (registry 3.1) | the Granularity's unit |
| The SI value of h | IMPORT | no |
| The step relation Δ = κ_Q s_Q | OBSERVATION with the derivation on the axiom | the Granularity (whole steps) |
| Millikan's readings | OBSERVATION | no |
| L5, L6, L8, the anchors' rows | IMPORT | no |
| A3 items 1, 2, 5 | AXIOM (JUST IS candidate for the Collapse's part, registry 2.1) | the Collapse keeps every declared total (DERIVED from A3) |
| ROLLS-OCCUR at the input that collapses | JUST IS candidate | the Collapse |
| CU-E1 (dτ_Q = f dt) | DERIVABLE (with b5) | no; the clocks of M3,1 |
| AS-P11 (not used) | DERIVABLE at attr-antiparticle | the Collapse (annihilation) |
| SPEED-C (nothing rests on it) | OBSERVATION | no |
| Einstein–Maxwell source (E1 only) | IMPORT | no |

Unreviewed laws and imports results rest on: the selected Form (UNTRACED), the variation as physics (IMPORT, 3.2), CU-E1 (UNTRACED, 3.12, 3.14 (ii)), the step relation and L5, L6, L8 (3.11 only). No result rests on a formula of general relativity, Coulomb's form or the pair energy.

## 7. Candidate insights

1. **b4 and OPT-JOINT are one question.** How a composite's electric wave is formed (one assembled wave, or each part its own) is the register's R010 (whether overlapped wholes are tested one by one or as one assembled wave). Status: candidate. Settles: OPEN_PROOFS b4 row with R010 together.
2. **The selector cannot pick the spectrum.** `formTargets_of_spectrum` proves T1–T9 hold for every inertia and every spectrum with a positive least lowest frequency. So no Form of the modal kind is selected by these targets alone; only an observation of frequency ratios, or a constraint outside the list, can. Status: DERIVED for K_Q (placed, reviewed); candidate for the six other spaces (R102 FORM-SELECT). Settles: narrows b1 to OBSERVATION or the author's constraint.
3. **The energy is not set by the attribute, on every space with the same modal algebra.** The floor-and-realization pair (A.43, A.48) uses only J_n = μ ε(X_n, V_n) and quadratic E_n; any space whose reading has that form has an energy entry its attribute does not set. Status: candidate (to check space by space). Settles: E1-type blocks of the other internal spaces; the gravity sentence b7 and its analogues.
4. **ROLLS-OCCUR is needed in more than one place** (3.3 here; R132 at collapse-fusion). Status: JUST IS candidate, for the Collapse's audit. Settles: OPEN_PROOFS/OBJECT_PROPERTIES rows on it.
5. **TOP-FREQ (R064) is the one premise behind gaps 32 to 34 for all seven spaces.** The identification is pure mathematics; what "granular" fixes is one premise. Status: candidate. Settles: b3 rows here and their analogues.
6. **c1 retires the one-mode clock statements.** `clockChange_modal` (placed, general on K_Q) has A.131 and the register's R296 CLOCK-REG (SPECIFIC) as instances; with R221 placed, all become calls. Status: DERIVED (c1). Settles: R296, the A.131 row.
7. **`mirror_modal` gives OV-3 its reversal on K_Q.** For every reflection of the value plane (an involution with the two conditions), J_Q is odd and E_Q even on every modal wave: the reversal ℛ that DERIVE-OVERLAP's parity test uses for a receiver's charge. Status: candidate (OV-3 asks every involution; c3 covers the orientation-reversing isometries). Settles: part of FEO's route F6a "reading J_Q".

## 8. Object properties

16 rows in `OBJECT_PROPERTIES.json`: Collapse 4 (keeps every declared total: DERIVED on ROLLS-OCCUR; ROLLS-OCCUR: JUST IS candidate; a whole's charge changes only in a collapse: DERIVED; how overlapped wholes are tested: NOT YET UNDERSTOOD), Granularity 6, Geometry 6.

## 9. Checks

- `tools\check.py`: PROBLEMS 0 (88 public Lean links verified at release v1.2.0 by `git show`; 8 working-copy links; 36 Lean-root references by line; 4 frozen statements equal FROZEN.json; 11 root statements equal their files; no message number; 14 points each with 2.k, 3.k, 4.k, 5.k; 5 figures; 20 quotations of the author found word for word in his archives). Every word hit read: the excluded ones are the summary's own words ("Count the nodes"), quotations of files (GEO, SEL, the construction page) marked as such, the Lean's text, and Appendix D's copied sentences.
- `check_words.py`: 1 hit, "Count the nodes and time one harmonic" in the approved summary (Section 1): copied word for word, for the author's next-release list.
- `check_numbers.py`: APPROX 0; CHOICE 44 (the Form's own "two values", "one point", labels such as "three objects", "two charges" of the force's dependence: none a chosen case of a general claim); VALUE 65 (Millikan's and SI values at full digits, ħ, version labels v0.2, v0.6, v1.2.0, "n = 0" inside statements, the intro's display values with digits stated).
- `check_local_links.py`: 56 local links, 96 web links, 0 problems.
- `check_L.py`: REGION 0; FORMULA 55, OTHER 39: every L is L_Q, the line's length; the page says so (3, opening note; 6).
- Render: `render.py`, 13 blocks × light and dark, all written; looked at: top, s1b (gallery and animation drawn), Figures A and B, E1, Section 5, Appendix D. Readable in both themes.

## For the author

This page is the electric charge space, built from what is on file. Its strongest result for general relativity: on the electric line, the charge sets only a floor for the electric energy, and every energy above it occurs with the same charge, so the charge does not set the electric energy; Einstein–Maxwell's premise that it does carries the burden, and DO-8 would decide. The intro is the summary as brought up to the files of 2 December, with the published wording of every changed sentence beside it (your D2). Figure A no longer marks the three-mode example until you say yes to it (D3). The questions b1 to b5 and b7 and the decisions D1 to D5 are the specification's, unchanged; one new observation: whether the composite's charge (b4) is the same question as OPT-JOINT.

## Tokens

As best I can tell: about 0.35 million tokens read into context over the run (files, Lean listings, renders) and about 90 thousand written; with the context re-read on every step, several million processed in all. No sub-agents.
