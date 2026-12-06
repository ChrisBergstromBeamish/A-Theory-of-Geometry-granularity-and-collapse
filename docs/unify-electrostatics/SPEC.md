# SPEC · unify-electrostatics, taking in force-electrostatic-overlap: "The complete Quantum Theory of Electrostatics", built on "the forces document that shows how electrostatic forces naturally flows from this"

**State:** DONE, Friday 4 December 2026, 22:51 PST (by `TZ=PST8PDT date`). THEORY_COMMON read; GR_PROMPT.md read; 2020 rules read. Template T0, two documents in one file as SPEC-FORCES asks (WAVE_2230): the first part is `force-electrostatic-overlap` (PORT variant, from DIST-1, PROJ-1, `CollapseOffset.lean`, FORCES_MECHANISM's electric row and F-1 v0.1); the second is `unify-electrostatics`. Nothing derived; no file changed but this one; no build. Length: about six pages, over T0's four, because the file carries two documents and cites the K_Q results by name instead of restating them. Next: list (a) items a3 and a4 of the first part (Codex: E-5 and the targets of E-4), then a5 (Claude: DERIVE-LOCAL-FACTOR). List (b) holds no new question: its two items are already with the author. **Changed Sat 5 Dec 2026, 22:04 PST (by `date`)** by SERIES-ALIGN-2 (`reviews\SERIES-ALIGN-2.md`), item 14 only: Q3.6 and Q-6 cite `force-carrying-excitation` X-2, the one holder of the accounting across emission, flight and taking up (its H-1). Nothing derived. **Changed Sun 6 Dec 2026, 00:28 PST (by `date`)** by SERIES-ALIGN-7 (`reviews\SERIES-ALIGN-7.md`): FW5; FE1. Nothing derived; no build.

**Sources** (bodies only where a statement was needed): the read-first lists of THEORY_COMMON and ON_THE_2020_LAPTOP; WAVE_2230 (common part, SPEC-FORCES, this subsection); T0; the model `docs\force-gravity-overlap\SPEC.md` and QVET_2; `plan\DOCUMENTS.json` (both ids), `02_MAP.md`, `02a_MISSING_AND_SECONDARY.md` (questions 23 and 27), `04_QUESTIONS_FOR_CHRIS.md`, `LISTS.md`, `BUILD_ORDER.md`; the catalog (`--entry` for both ids, and the searches quoted below); SURVEY_E (§1, Parts II and V, §4.5) and SURVEY_C (Part II 3 and 4, Part III 11); `docs\space-charge\SPEC.md` with REV-LEAN-P1, MATH_FOR_CODEX_2 (MATH-LIB-2) and QVET_1; `docs\pattern-charge\SPEC.md` with CHECK-DRAFT-PATTERN-CHARGE; `docs\wf-born-rule\SPEC.md`; `docs\momentum\SPEC.md`; the forces Lean (`CollapseOffset.lean`, `ElectricDistance.lean`, `Projection.lean`, `Targets.lean`: statement names) and `forces\README.md` (Appendices C and D); FORCES_MECHANISM v0.1, AUDIT_C, SEQ_AUDIT_electric_gravity, the UNI plan v2 Part C (cards 15 to 24; UNI-22's prompt); the library v0.6 (PRINCIPLES F1 and C5; SECONDARY_AXIOMS) with DEFINITIONS_ATTRIBUTES, OBJECT_GEOMETRY, OBSERVATIONS and AXIOMS_AND_PREMISES (N9, N19); both archives by search.

**Where the line between the two parts falls.** The first part, `force-electrostatic-overlap`, shows one thing: that the electric force between charges flows from the Collapse's odds, as the offset of the centre of the odds made by the local factor that the overlap of the charges' waves sets. It carries the sign, the dependence on the two charges, the inverse square beyond the waves' spread and the bound where waves coincide, for N charges and every wave. It contains nothing that needs a wave carried between collapses. Everything else is the second part, `unify-electrostatics`:
- the charge's whole steps and the one strength, as the theory's inputs;
- bound levels, which need the wave's motion between collapses (A4);
- moving charges and magnetism;
- light: emission, flight and capture;
- the bridge to quantum electrodynamics.

The first part exports exactly one result to the second: the static offset, O2.4 to O2.7. **The first part is held by `force-electrostatic-overlap`** (SERIES-ALIGN-7, queue FE1, the project manager's decision, build row 28 before row 60): its own SPEC holds E-1, E-3 to E-6, the separation statements and Ω₀ (Q3), with the changes P-1 to P-9 (where they differ, that SPEC leads); the first part below stays as written, cited; Q-1 to Q-7 stay here.

---

## First part · `force-electrostatic-overlap` (held by `docs\force-electrostatic-overlap\SPEC.md`: SERIES-ALIGN-7, queue FE1; written here as it stood, cited)

### Part F · functional

**F.1 Working title** (the strongest statement the carriers hold, nothing more): *The Electric Force as the Offset of the Collapse's Odds: For Every Wave the Centre of the Odds Lies Cov(x, w)/E[w] From the Wave's Own Centre; Like Charges Repelling and the Null Inside a Charged Shell Fix the Sign and the Inverse Square That the Overlap's Local Factor Must Give.* The index title stays the author's (msg_1326, item 4: "Build the forces document that shows how electrostatic forces naturally flows from this"). The local factor itself is a target, not a result, until card E-3 is proved.

**F.2 What the document builds.**
1. The Collapse acts on M3,1 (msg_66), and its odds at each place are the wave's share times a local factor. So a force is the offset of the centre of the odds from the wave's own centre, for every wave (called from `force-gravity-overlap`, 2.2).
2. For the electric force, the local factor is the one that the overlap of the charges' waves in the electric space sets, read on M3,1 through the charge coupling (the author's route: msg_88, msg_962, msg_1378). Its form is the one derivation this part owes (E-3). Two observations fix what it must give: like charges repel and opposite charges attract; and the null inside a charged shell at laboratory radii forces the inverse square there.
3. Beyond the waves' spread, the offset is to give Coulomb's force. Where the waves coincide it stays bounded, because the centre of the odds never leaves the wave's own places.

**F.3 Header.**
- *Requires:*
  - `wf-born-rule` (one odds; THEORY_COMMON 2a, settled);
  - `force-gravity-overlap` (the offset 2.2, card F-2, exported to this id; the acceleration step F-4, which is DT-16 in QVET_2);
  - `momentum` (momentum from the Collapse and Granularity; `filtered_mean`);
  - `space-charge` and `pattern-charge` (the charge each wave carries, and which charges occur).
- *Already proved (called, never restated):*
  - the odds: `odds_eq_share_of_physical_volume`, `odds_gt_flat_iff`;
  - the offset: `filtered_mean`, `offset_eq`;
  - K_Q (REV-LEAN-P1): `turning_const_of_whole`, `mirror_modal`, `clockChange_modal`, `select_form_electric`, `electric_form_not_unique`;
  - the census (the pattern-charge draft, checked): `lattice_iff`, `charge_window`, `admitted_every_value`, `Reversal.fixed_charge`;
  - DIST-1: `interior_null_forces_inverse`; PROJ-1: `bounded_overlap_excludes_inverse`. Neither has been gate-checked (a6).
- *Proves here:* the targets of E-4 and card E-5 (freeze now); E-3, the selection of E-4, and E-6 (not yet).
- *Exports:* the static electric offset (O2.4 to O2.7) to the second part.

**F.4 The points** (prose, not load bearing; O3.k carries O2.k).
- **O2.1 One odds, on M3,1** (called).
  - The Collapse's odds at each place are the wave's share times the local factor, over their total (`wf-born-rule`).
  - The Collapse acts on M3,1, not on the internal spaces. The author, 13 November 2026: "I don't think the collapse effects the internal dimensions, just m3,1."
  - So an internal space reaches the force only through the local factor it sets on M3,1.
- **O2.2 The offset, for every wave** (called).
  - The centre of the odds lies off the wave's own centre by the covariance of place and local factor under the wave's share, divided by the mean factor.
  - The same factor everywhere gives no offset, and the centre never leaves the wave's places.
  - A force is this offset, never energy released or stored. The author, 30 November 2026: "Energy is always conserved. It can't be released. Forces are just the center of mass of a probability density function not in the same place as the center of mass."
- **O2.3 The charge each wave carries** (called).
  - Each wave's charge is q = κ_Q J_Q, where J_Q is the wave's trip action on the electric space, in whole steps of ħ and of either sign.
  - The charge is the same on every clock: q′ = q for every positive clock rate.
  - The census says which charges occur.
  - These are `space-charge`'s and `pattern-charge`'s results, cited by name in O3.3.
- **O2.4 The electric local factor** (owed: card E-3). This is the local factor that the overlap of two charges' waves sets on M3,1. The author's route, in his words:
  - "their waves overlap in the internal spaces Gravity is overlap in m3,1." (14 November 2026);
  - "The electrostatic force is similar. I remember that we have a "gravity coupling internal space? Is this right, if so, then we can apply it to the electrostatic internal space." (1 December 2026);
  - the overlap, as a quantity, is "the overlap of the particle observing, and the particle being observed in m3,1." (4 December 2026);
  - the coupling comes from the tilt: "Show how the tilt between the two spaces provides gravitational and charge coupling." (26 November 2026).

  He handed the derivation over: "Please use my ideas to work thru this and put a workabout approach in the card which you have verified will work." (1 December 2026). The factor is to be stated for N charges.
- **O2.5 The sign and the two charges** (constraints on E-3; card E-4).
  - Like charges repel and opposite charges attract (OBSERVED). The author: "Treat the force as a constraint." (1 December 2026).
  - So the factor must lean each wave's odds away from a like charge and toward an opposite one.
  - On file, opposite charges in one electric space cancel: "We showed that the two charges cancel, and it's incredibly elegant how they cancel." (30 November 2026). Why the cancelling raises the factor ("why cancelling raises the weight", FORCES_MECHANISM) is for the derivation.
  - How the force depends on the two charges is decided by an observation that is not yet on file: the force between ions of charge e and 2e (DO-11; AUDIT_C I-6). The two candidates are the product q_A q_B of Coulomb's law and the √|q_A q_B| of an overlap's cross term.
- **O2.6 The inverse square beyond the spread; bounded where waves coincide.**
  - At laboratory separations the inverse square is OBSERVED: Coulomb's balance, and the null inside a charged shell (Williams, Faller and Hill 1971). DIST-1's `interior_null_forces_inverse` turns that null into the inverse-distance kernel.
  - The centre of the odds never leaves the wave's places, so the force is bounded at every separation, coincidence included.
  - So the inverse square holds beyond the waves' spread, not at every d > 0 (EP-14). Cards E-5, E-6.
- **O2.7 From the offset to an acceleration** (called).
  - How an offset per collapse becomes an acceleration is `force-gravity-overlap`'s card F-4, now derivation task DT-16 (QVET_2). This part calls it.
  - Each offset acts at once (A3.4; Document 5).
  - Momentum comes from `momentum`, never as a law.

**F.5 Pictures** (each adds no claim).
- P1 (animated): the electric circle at one place; a charge's circling wave, its reversal, and their joint standing pattern with its dark nodes (msg_926).
- P2: two charges' waves in M3, a local factor marked "set by the overlap: E-3 owed", the odds, the two centres and the offset, for like and for opposite charges.
- P3: a charged shell, with the null inside and the inverse square outside, and the bounded offset inside the spread.
- P4: the chain from the overlap in the electric space, through the charge coupling, to the local factor on M3,1, the odds, the offset and the acceleration (DT-16), dashed where a step is owed.

### Part T · technical

Labels: DERIVED, OBSERVED, EXPLANATION, HINT, IMPORT, UNTRACED, with DEFINITION and mathematics as the Lean files have them. The class of every statement: N charged waves of arbitrary arrangement (two waves are an instance), every finite wave, every observer. No number of charges is fixed, and no place is singled out.

**O3.1 (G)** As `force-gravity-overlap` 3.1: odds_i = p_i w_i/Σ_j p_j w_j on every finite set of places.
- Its hypotheses and labels are as stated there: P-AA-SAMPLE and P-WAVE-KEPT, UNTRACED. These are `wf-born-rule`'s derivation tasks (library v0.6 C3, F1).
- Added here: the Collapse acts on M3,1 only (msg_66, HINT).
- Carried: `odds_eq_share_of_physical_volume`, `odds_gt_flat_iff`.

**O3.2 (G)** `force-gravity-overlap` 3.2 (i) to (iv), by reference:
- (i) centre(p, w) − c = Cov_p(x, w)/E_p[w];
- (ii) if w is constant on {p > 0}, the offset is 0;
- (iii) if w is monotone along n, then n·offset ≥ 0;
- (iv) the centre lies in the convex hull of {x_i : p_i > 0}.

Labels: mathematics. Carried: (i) by `filtered_mean` and `offset_eq`; (ii) to (iv) by card F-2 there (freeze now). (I): `two_point_offset`, `favours_higher_weight` and `no_overlap_no_force` (CollapseOffset) are instances.

**O3.3 (G), cited, not restated.** For each wave a:
- J_Q,a ∈ ħℤ: `turning_const_of_whole`, on the standing-wave axiom with the label `space-charge` gives it.
- q_a = κ_Q J_Q,a: DEFINITION. κ_Q is fixed by Millikan 1916 (OBSERVED), and s_Q = ħ.
- Either sign: `mirror_modal`.
- E′ = fE, J′ = J and q′ = q for every positive clock rate f: `clockChange_modal` (space-charge 2.12; QB1). It assumes no answer to b5.
- The admitted charges and their window: `lattice_iff`, `charge_window`, `admitted_every_value`, `only_zero_under_one_step`, `share_admitted` (pattern-charge). In the census, 1,195 cells pass with 0 alarms; the thirds pass only as parts.

Review state:
- LEAN-P1: 23 declarations; 14 AGREE and 9 AGREE AFTER CORRECTION; every one GENERAL; three standard axioms (REV-LEAN-P1).
- The pattern-charge draft: 28 theorems; 25 AGREE and 3 AGREE AFTER CORRECTION (CHECK-DRAFT-PATTERN-CHARGE).
- MATH-LIB-2: 17 lemmas and 5 definitions, including the wave law on K_Q, ü = v²u″ − Ω₀²u. Not yet reviewed or frozen.

**O3.4 (G), target and stop.**

*Target:* for N waves, each with an M3,1 share p_a and an electric-space wave χ_a, a factor w_a(x) > 0 on M3,1 for each wave a. It is set by the overlaps of wave a with every wave b ≠ a, so that O3.2 gives wave a's offset.

*Inputs on file, each with its label:*
- The overlap is in the internal space: msg_88, HINT; and msg_697 item 4, HINT ("a consequence from the internal space for each").
- Where the overlap sits: in M3,1. For gravity, QVET_2 FG-b1 gives the overlap (i) at every distance; its mathematics is DT-15. msg_1378 ("the overlap of the particle observing, and the particle being observed in m3,1"; his answer for observation, in the COLLAPSE-DOMAIN work) agrees with FG-b1 on "in m3,1" and chooses no form among (i), (ii) and amplitudes, which COLLAPSE-DOMAIN carries side by side (the project manager, 4 December, 23:03 PST): HINT.
- Every particle is one complex standing wave: msg_660, HINT. Whether the overlap factorizes over M3,1 and the electric space is the GAP "the five overlap factorizations" in the attr-standing-waves draft (being checked tonight in CHECK-DRAFT-ATTR-STANDING-WAVES).
- The charge coupling: Form E0 = EQP1-5, UNTRACED; its constants R_E, c_E, κ_E, g and η are NOT FIXED (OBJECT_GEOMETRY, K_E Layer 2; registry 1.7).
- The angle between two spaces is not yet defined (the Geometry). The author, 2 December 2026, on that sentence: "This one is correct..". His instruction of 28 November 2026: "Determine if the internal spaces are orthoganal."
- The routes AUDIT_C question 4 names: (a) through M3,1; (b) the waves add; (c) the receiver's charge-coupling space.

*Stop on file:* "What local factor the overlap of two electric waves makes on the grid, and with what sign, is not yet understood; it is the input that D1 and D2 need." (forces README, Appendix D; also AUDIT_C G-3, NYC-5, X-2). The SITE's EQP4, U = g q q_s λ_C sin(ηz), is UNTRACED and gives no force on a centre (AUDIT_C I-7).

Card E-3.

**O3.5 (G), constraints on E-3.** For every two waves a ≠ b separated beyond both spreads, with n = (c_b − c_a)/|c_b − c_a|:
- the sign: sign(n·offset_a) = −sign(q_a q_b). This is OBSERVED; FORCES_MECHANISM: "the observation that like charges repel fixes it as a constraint".
- the magnitude: linear in each charge. Coulomb's product is OBSERVED in the textbook, but on file only "from memory" (QB2 NOT YET SHOWN; DO-11 not yet on file). Against it stands √|q_a q_b| for an overlap's cross term with no charge coupling (AUDIT_C I-6).

Card E-4 checks every candidate factor against these two constraints and O3.6. It takes the form of `FormTargets` and `select_form_electric` in `space-charge`. "the exact data will be provided with the output of lean proof select_local_factor_electric."

**O3.6 (G)**
- (i) `interior_null_forces_inverse` (DIST-1; mathematics; PROVED, not gate-checked): under its stated hypotheses, a response that is null at every interior place of a charged shell forces the inverse-distance kernel. With OC-34, the inverse square holds at laboratory separations. OC-34 is Williams, Faller and Hill 1971, the interior null at laboratory radii (OBSERVED). Its reading as ε = (2.7 ± 3.1) × 10⁻¹⁶ goes through the textbook form of a departure from the inverse square (IMPORT, forces README).
- (ii) With O3.2 (iv), |offset_a| ≤ max over wave a's places of |x_i − c_a|, at every separation. `bounded_overlap_excludes_inverse` (PROJ-1) is a general counter-statement: no finite-norm wave's overlap with its translate equals k/r + b, k ≠ 0, on all r > 0. So the inverse square holds beyond the spread, not at every d > 0 (PRINCIPLES v0.6 F1, the electric line; EP-14).

Cards E-5 and E-6. Retired from the chain:
- `inverse_square_from_inverse_distance` (two halves; kernel 1 + s/d; 0 < a < d);
- `gaussian_overlap` and `electric_gaussian_pair` (the direct Gaussian pairing, which observation excludes; forces README, PROJ-1).

**O3.7 (G)** The target is `force-gravity-overlap` 3.4's step from an offset per collapse to an acceleration (card F-4; DT-16). This part adds no premise to it. "the exact data will be provided with the output of lean proof acceleration_from_offset." Each offset acts at once (A3.4, Document 5). Momentum: `momentum` (M-1 to M-6).

**Function cards** (list (c) gives the order). Each card names its inputs with their labels and the library entries it cites, so that a Codex deriver can start from the card alone. Cards marked Claude stay with Claude.

- **E-1 `electric_offset_every_wave`** (call chain; Codex).
  - *Inputs:* F-2's inputs (ι finite; p ≥ 0 with Σp > 0; w > 0; x : ι → E), with w := w_a, E-3's factor, as a parameter.
  - *Output:* O3.2 for the electric factor, for each of N waves.
  - *Pseudo code:* 1 include F-2 (`force-gravity-overlap`). 2 call `odds_centre_offset_every_wave` with w := w_a.
  - *Test:* the statement elaborates with w abstract and uses only the three standard axioms; no new proof is needed (G2).
  - *Freeze:* with F-2.
- **E-3 `electric_local_factor`** (Claude). This step goes against textbook physics: the force is the offset of the odds, with no pair energy and nothing stored between the charges. It also needs the Geometry's angle between spaces. Codex may draft the mathematics once Claude has fixed the statement.
  - *Inputs:* the list in O3.4, each with its label.
  - *Output:* w_a(x) for N waves, with O3.5 and O3.6 read for it.
  - *Pseudo code:* 1 include E-1 and the K_Q definitions (`Patterns.Spaces.Charge`). 2 GAP: the overlap as a quantity on M3,1 and the electric space (msg_1378 with msg_88; the factorization GAP in attr-standing-waves). 3 GAP: the Form of the charge coupling (K_E Layer 2, UNTRACED) or the angle between the spaces (not yet defined). 4 call E-4's selection on each candidate.
  - *Test:* possible only as far as steps 2 and 3 go. It has worked when exactly one candidate meets every target of E-4 and the others are shown not to. If more than one passes, use the form of `electric_form_not_unique`.
  - *Freeze:* cannot be frozen. "the exact data will be provided with the output of lean proof electric_local_factor."
- **E-4 `ElectricForceTargets` and `select_local_factor_electric`** (Codex writes the structure; Claude reads the selection).
  - *Inputs*, each target with its label:
    - the sign −q_a q_b (OBSERVED);
    - linear in each charge (DO-11, not yet on file: a GAP line until it is);
    - the inverse square beyond the spread (OC-34, OBSERVED; `interior_null_forces_inverse`);
    - bounded at every separation (E-5).
  - *Output:* a candidate factor meets the targets ⟺ its offsets satisfy all four.
  - *Pseudo code:* 1 include E-1 and E-5. 2 define the structure, following `FormTargets` and `formTargets_of_spectrum`. 3 prove the iff by unfolding.
  - *Test:* the structure elaborates, and a factor that is the same everywhere does not meet the sign target (O3.2 (ii): no offset).
  - *Freeze:* the structure now; the selection after E-3.
- **E-5 `offset_bounded_every_separation`** (Codex; pure mathematics).
  - *Inputs:* the wave's shares p on a finite set of places in ℝ³; a factor w > 0; any separation d ≥ 0 between the two waves' centres.
  - *Output:* |offset| ≤ max over the wave's places of |x_i − c|, for every d ≥ 0.
  - *Pseudo code:* 1 call F-2 (iv). 2 `Finset.centerMass_mem_convexHull`. 3 the norm bound on the convex hull.
  - *Test:* the two halves of `inverse_square_from_inverse_distance` come out as an instance, with no condition 0 < a < d; only the three standard axioms.
  - *Freeze:* now.
- **E-6 `electric_results_in_offset_frame`** (Codex drafts and stops a line wherever a result must be reframed, per CODEX_CLAUDE_DIVISION §4a; Claude checks).
  - *Inputs:* the eleven DIST-1 and PROJ-1 results that `DOCUMENTS.json` lists for rederivation; E-1; E-3's factor as a parameter.
  - *Output:* each result restated with the force as the offset and no pair-energy gradient (AUDIT_C I-1; EP-15).
  - *Pseudo code:* for each result: 1 include. 2 the restated statement. 3 call the old proof's mathematics where it survives; otherwise GAP.
  - *Test:* none of `port_pair_energy`, `separation_work`, `doubling_work` or `carried_increment` appears in any new chain of dependencies.
  - *Freeze:* after the gate audit (a6).

**What the electric space already carries, and what needs the overlap**

| Point | Carried on file (cited) | Needs the overlap or the odds |
|---|---|---|
| O2.1 | `wf-born-rule` | nothing new |
| O2.2 | (i), by `filtered_mean` | (ii) to (iv), by F-2 in `force-gravity-overlap` |
| O2.3 | all of it: space-charge, REV-LEAN-P1, pattern-charge | nothing |
| O2.4 | the K_Q waves and their cancellation (`mirror_modal`; msg_926) | E-3 |
| O2.5 | the targets (OBSERVED) | E-3 meeting E-4; DO-11 |
| O2.6 | `interior_null_forces_inverse`, `bounded_overlap_excludes_inverse` (not gate-checked) | E-5, E-6 |
| O2.7 | nothing | F-4 / DT-16 |

So the electric space already gives the charge in full. "From the overlap" adds the force, and the force's one owed input is E-3.

### The four lists (first part; held by `force-electrostatic-overlap` with it: queue FE1)

**(a) Solvable now (8).**
- a1 Sections 1 to 3 and 6 for O2.1 to O2.3, from the called results.
- a2 E-1, once F-2 is frozen (Codex).
- a3 E-5 (Codex: T1, then T2).
- a4 The structure of E-4 (Codex).
- a5 DERIVE-LOCAL-FACTOR (Claude). Carry E-3 as far as the mathematics goes, on the route the author handed over (msg_962), and put every candidate on file to E-4: AUDIT_C question 4 (a) to (c); SEQ_AUDIT's W-F options; and the cancellation of msg_926. BUILD_ORDER classes it as "a derivation, not a hint". If it stops, the stop is named, and only then does it go to list (b).
- a6 The gate audit of the forces Lean, then E-6. The forces Lean has 77 theorems on the three standard axioms, one review, and no kernel replay or guard audit. The gate audit is the plan's wait #2.
- a7 Bring in Coulomb's memoir of 1785 and the measurements DO-11 asks for, as primary sources (For Codex: sources only).
- a8 The block on established physics (Claude), and stubs wherever SPECIFIC Lean leaves the document (gate point 9).

**(b) Not solvable without a hint (0).** Each candidate was searched and found answered or already classed:
- The local factor was put to the author as question 1 on 1 December, and he handed it back as a derivation (msg_962; it is a5).
- Where the overlap sits has his answer: in M3,1 (QVET_2 FG-b1; msg_1378 agrees on "in m3,1"). Which form it takes for the electric force is not chosen on file: it is card E-3's GAP.
- The step from offset to acceleration is DT-16.
- The factorization is a GAP of the attr-standing-waves draft, which is being checked.

**(c) Lean to write, in order (5 + 1 call chain).**
1. E-5 (freeze now).
2. The structure of E-4 (freeze now).
3. E-1 (call chain; freeze with F-2).
4. E-3 (after a5; Claude writes the statement).
5. The selection of E-4 (after E-3).
6. E-6 (after a6).

These go in the root the board names, after LEAN-P1-FIX; the K_Q definitions are in the patterns root.

**(d) Set aside by the author's word (5).**
- d1 Where a separated pair's energy keeps its rest-energy equivalent (msg_114, and the first idea of msg_116): "For now, we don't know how the universe encodes the rest energy." (3 December 2026).
- d2 Worked examples with numbers: "My expectation is we will ONLY include specific toy calculations of worked examples once the thoery is completed." (3 December 2026).
- d3 How the collapse works: "We might want to put a note saying "How collapse works is out of scope of this document"." (msg_955, 1 December 2026).
- d4 Why gravity is weaker than the electric force: "I basically was just saying "don't worry about Why gravity is so much weaker than the electric force". Once you figure out who all the forces work, the answer will be obvious (and impossible before)." (msg_60, 13 November 2026).
- d5 The first paper: never opened or cited.

### What exists and what must change (PORT, first part)

**What exists.**
- DIST-1 (`ElectricDistance.lean`; premises M, E, R, P, K, D, O and C-loop) and PROJ-1 (`Projection.lean`). DIST-1 was queued on the author's "yes" (msg_907, 30 November 2026) to deriving the distance law from the overlap of the two charges' waves in M3,1.
- `CollapseOffset.lean`, and `Targets.lean` D1 to D8.
- FORCES_MECHANISM's electric row.
- APP II-forces §II-eF: "Its external separation map is undetermined".
- F-1 v0.1, taken down on 3 December with five other pages (see the model's PORT).
- The SITE pages EQP4 (UNTRACED) and Attributes/Magnetism (mm1): "what is not yet built is the force of a charge on a centre at all".
- D05 (HINT).
- From LISTS.md: three proofs at statement level; the `ForceFromOdds` stub (stubs.json → `Proofs/General/ForceFromOdds.lean`, not present; held by `force-gravity-overlap`, F-2 with F-4: SERIES-ALIGN-7, queue FW5); `inverse_square_iff` and `electric_strength`, neither gate-checked.

**What must change.**
1. The force as minus a pair-energy gradient (AUDIT_C I-1; EP-15). `port_pair_energy`, `reciprocal_pair`, `separation_work`, `doubling_work`, `carried_increment` and `projected_increment` leave the force chain. They stay as comparisons (IMPORT).
2. Point sources with 1/d at every d (I-2): replaced by E-5's bound.
3. Coulomb's product (I-6): no longer assumed. It is a target of E-4, decided by DO-11.
4. F = ma (I-8): not used.
5. The energy the textbook stores between charges, and a change moving at C (forces README, Appendix C; both IMPORT): not in the chain. The onset reading goes to the second part (Q-7).
6. "First order" and the two-halves kernel: retired (O3.6).
7. The receipts: gate check, review receipts, kernel replay and physics derivations (a6).

**Section by section** (the article template).
- *Section 1:* rebuilt. No prose of the author's is approved for this document (F-1 v0.1 carried none).
- *Sections 2 and 3:* O2.1 to O2.3 called; O2.4 to O2.6 rebuilt in the general case; O2.7 called.
- *Section 4:* E-1 and E-3 to E-6.
- *Section 5:* statuses as on file (the forces Lean has had one review).
- *Section 6:* odds, centre, offset, local factor, charge (from K_Q), and the overlap (msg_1378's words; no mathematics yet).
- *Section 7:* the candidates for E-3.
- *Retired:* "weight" (say local factor), "field" as a thing, Coulomb's product as an input, PROJ-1's kernel, and links to taken-down pages.

**The Lean against the gate.** This classification is by statement and the README; the gate audit (a6) confirms it.
- GENERAL: `offset_eq`, `centre`, `twice_sum`, `bounded_overlap_excludes_inverse`; `strength_inverse`, `coefficient_units`, `alpha_inverse` and `electric_strength` (identities of units); `interior_null_forces_inverse` (general within its class).
- INSTANCE of O3.2: `two_point_offset`, `favours_higher_weight`, `no_overlap_no_force`.
- SPECIFIC, each leaving the document with a stub:
  - `inverse_square_from_inverse_distance` (two halves);
  - `gaussian_overlap`, `electric_gaussian_pair` and `point_pair` (one profile);
  - `round_pair`, `radialOverlap`, `radial_shell_average` and `round_overlap_slope` (round bodies, first order);
  - `annular_minimum` and `annular_response` (D05's annular functional, a comparison).
- Results that overlap K_Q: `internal_cancellation`, `modal_reversals`, `coincident_cancel`, `joint_charge`, `destructive_pair`, `reflected_pair`. Where LEAN-P1 carries the general form (`mirror_modal`), call it and retire the duplicate. Where it does not, they are inputs to E-3.
- The rest: read at the gate audit.

### Where the first part meets established physics (bridge, then extension)

- **E1. Coulomb's law.**
  - *As printed* (Coulomb 1785; the file carries it from memory, a7): the force between two charges held still lies along the line between them, is proportional to the product of the charges, and falls as the inverse square of the separation: F = q_A q_B/(4πε₀d²).
  - *Domain:* its premises hold for charges held still at separations large against their spreads. At laboratory radii, the inverse square is checked to ε = (2.7 ± 3.1) × 10⁻¹⁶ (Williams, Faller and Hill 1971; OC-34).
  - *Bridge:* the first part reduces to Coulomb's law there exactly when E-3's factor meets E-4's four targets. That reduction is an owed card, not yet a carrier.
  - *Extension:* where the waves overlap, the offset stays inside each wave's places (O3.2 (iv); `bounded_overlap_excludes_inverse`). The premise that limits Coulomb's law to its domain is the point source continued to d = 0 (EP-14). No observation at coincidence is named yet; the burden is on the premise.
- **E2. The force as minus the gradient of a stored energy** (EP-15; the textbook's stored energy, IMPORT).
  - *Domain:* it holds as the textbook's account of work.
  - *Our force:* the offset. No energy enters O3.2.
  - *Bridge:* where both are defined (static charges beyond the spread), they are to agree in direction and magnitude through E-4.
  - No observation that separates the two is named yet.
- **E3. The product q_A q_B.**
  - *Textbook:* Coulomb's law carries the product for every pair of charges.
  - *Our route:* an overlap's cross term goes as √|q_A q_B|, unless the receiver's coupling is linear in its charge (AUDIT_C I-6).
  - *The deciding observation:* the force between ions of charge e and 2e (DO-11, not yet on file).

---

## Second part · `unify-electrostatics`

**The line, from this side.** This part takes the first part's static offset as given. It builds what needs more than the odds at one collapse: the strength as an input, levels, moving charges, light, and the bridge to quantum electrodynamics. It adds no premise to the first part. Magnetism and light are included on the default of question B11 ("one document that includes both, with the title brought to what it carries"). Under the other reading, that they get their own documents, Q2.5 and Q2.6 move there with their cards unchanged.

### Part F · functional

**F.1 Working title:** *Toward the Complete Quantum Theory of Electrostatics: Whole-Step Charges on the Electric Space, the Static Force From the Collapse's Odds, One Measured Strength, and the Routes to Bound Levels, Moving Charges and Light.* The index title stays the author's: "25. The complete Quantum Theory of Electrostatics" (msg_1326). No page claims a complete theory until Q-3 to Q-6 are proved (`DOCUMENTS.json`, must change).

**F.2 What the document builds.**
1. The charge is carried in whole steps on the electric space and is the same on every clock (cited). The static force is the first part's offset. The strength is one measured anchor, α, through the identity k = αħC/e².
2. On these inputs, the document builds the bound levels of opposite charges, the force between moving charges with the magnetic moment, and the passage of energy into and out of light. Each one has its stop named.
3. Every value that quantum electrodynamics computes enters as "OBSERVED through a QED model" (the author, 30 November 2026), a constraint that the theory is checked against.

**F.3 Header.**
- *Requires:* the first part; `space-charge` and `pattern-charge`; `momentum`; `wf-born-rule`; Document 5 (each change acts at once, A3.4); the answer to A4, for Q2.4 and for light's wave law.
- *Already proved (called):* `turning_const_of_whole`, `clockChange_modal` (REV-LEAN-P1); `electric_strength`, `alpha_inverse`, `coefficient_units` (not gate-checked).
- *Proves here:* Q-1, Q-2 and the targets of Q-6 (the instance for light of `force-carrying-excitation` X-2) and Q-7 (freeze now); Q-3 to Q-5 and the rest of Q-6 (not yet).
- *Exports:* none yet.

**F.4 The points** (prose, not load bearing; Q3.k carries Q2.k).
- **Q2.1 Charge in whole steps, the same on every clock** (called). Every free charge is a whole multiple of κ_Q ħ, which Millikan's measurement of 1916 fixes once. Thirds occur only as parts of a whole. The charge is the same on every clock.
- **Q2.2 The static force for N charges** (the first part).
- **Q2.3 One strength.**
  - k = αħC/e² is an identity of units (`electric_strength`).
  - α is a measured anchor: α⁻¹ = 137.035 999 177(21) (CODATA 2022).
  - That one strength holds for every pair of charges is CC3, OBSERVED through reductions (von Klitzing, Dorda and Pepper 1980). The relation from the coupling g to the measured strength is D-18, with DO-18.
  - How the strength changes with energy (NYC-11) is OBSERVED through a QED model.
- **Q2.4 Bound levels.**
  - Two opposite charges held together have levels: the standing waves of the bound pair in M3,1, under the first part's offset.
  - These have never been attempted (SURVEY_E). They need the wave's motion in M3,1 between collapses (A4), and E-3.
- **Q2.5 Moving charges and magnetism.**
  - The force between moving charges comes from the overlap over the whole history of the two waves. The author, 16 November 2026: "Let's make sure we do the overlap using the integral of the overlap of the two particles from t=-infinite to + infinity. As it speeds up, the overlap between the two at t-1, t-2 etc or t+1, t+2, t+3 etc. will be greater."
  - On file: "The velocity dependence of a moving pair's energy is not yet understood" (forces README, D8).
  - The spin's magnetic moment is read as spin (K_S) with the charge coupling. That is the session's reading of msg_682, not his words; the Geometry has no space for magnetism.
  - The measured moments are constraints or anchors, never a law. The author, 27 November 2026: "We can never have a rule. A rule means we don't understand something." and "The observations above can be one of two things. 1. Constraints used to help us choose geomery, or 2. observations that can be used as anchors to fully numerically define the geometry."
- **Q2.6 Light.**
  - Emission, flight and capture, with the energy and momentum of each carried across every boundary (UNI-22, trimmed; the accounting is `force-carrying-excitation` X-2's, Q-6 its instance for light).
  - Light carries no amplitude in any internal space and travels one way with positive energy (N9, UNTRACED). Its dispersion, ω = C|k|, is gap 33 (SECONDARY_AXIOMS v0.6). How a pair's content passes into light stops at registry 2.1.
  - The change of the electric force at another charge acts at once (A3.4; the author, RL-586, HINT: "Collapse happens everywhere isntantaneously."), while light moves at C (msg_1371: "I know light moves at C."). The two readings are carried separately.
- **Q2.7 The bridge to quantum electrodynamics.**
  - QED is IMPORT, and each value it computes is "OBSERVED through a QED model" (msg_913).
  - The author: "We can check the QED model, and see if it agrees with out physics. If it is does, then it's proven and it's a constraint." (msg_1021, 1 December 2026).

**F.5 Pictures** (each adds no claim).
- P5: the levels of a bound pair as standing waves, marked "after A4".
- P6 (animated): two charges in relative motion, with their waves' overlap summed over the history (msg_116).
- P7: emission, flight and capture, with the at-once offset and the light at C on two separate time lines.
- P8: the bridge: QED's values beside the constraints they become.

### Part T · technical

**Q3.1 (G)** O3.3, by reference.
- From J_Q ∈ ħℤ and J_Q ≠ 0: |q| ≥ κ_Q ħ. From `clockChange_modal`: q′ = q for every positive clock rate, f/γ included (REV-LEAN-P1's note).
- Card Q-1 (call chain).

**Q3.2 (G)** O3.2 to O3.7, by reference.

**Q3.3 (G)** k = αħC/e².
- Labels: mathematics, an identity of units (`electric_strength`, not gate-checked). α is OBSERVED (CC3; D-18).
- The single strength is not derived here. The coefficient of E-3's factor is anchored on α.
- Card Q-2.

**Q3.4 (G), target.** The levels of the bound pair are the standing waves of its wave in M3,1 under E-3's offset.
- *Comparison* (IMPORT): Schrödinger's and Dirac's levels with Coulomb's potential. The Lamb shift is OBSERVED through a QED model.
- *Stops:* A4; E-3.
- Card Q-3. "the exact data will be provided with the output of lean proof bound_levels_electric."

**Q3.5 (G), target.** The offset of a moving charge's odds, from the whole-history overlap (msg_116, HINT).
- *Inputs:* the clocks of moving charges, `clockChange_modal` (E′ = fE, q′ = q).
- *Comparison* (IMPORT): the textbook's magnetic force between moving charges (Lorentz; Biot and Savart).
- *Stops:* D8; E-3.
- Card Q-4.
- The moment: card Q-5, anchored on one species' measured moment and checked on a second species (msg_913, msg_1021, msg_695). The measured values are written at full precision from their primary sources (a4); the truncated "1.00116" on the Magnetism page is not carried.

**Q3.6 (G), target.** The inventory of energy and momentum across emission, flight and capture: the instance for light of `force-carrying-excitation` 3.2 and its card X-2 `holders_inventory_across_collapses`, the one holder of that accounting (that SPEC's H-1); cited, not held here.
- *Inputs:* momentum from `momentum` (derived from the Collapse and Granularity; not UNI-22's premise "Conservation of energy, momentum and charge is the premise"); C5 (observation is a collapse made definite by an overlap); N9, N19 (UNTRACED).
- *Stops:* registry 2.1; gap 33; light's wave law (the ph1 check: "THE WAVE LAW IS AN IMPORT UNDER ANOTHER NAME"); A4.
- Cards Q-6 and Q-7.

**Q3.7 (G)** QED is IMPORT. The QED-reduced values on the SITE pages are relabelled "OBSERVED through a QED model" (msg_913), each written at full precision (a4).

**Function cards.**
- **Q-1 `charge_least_step_every_clock`** (call chain; Codex).
  - *Inputs:* `turning_const_of_whole` (the standing-wave axiom, with `space-charge`'s label); `clockChange_modal` (every positive clock rate); q = κ_Q J (DEFINITION).
  - *Output:* every nonzero charge has |q| ≥ κ_Q ħ, and q′ = q under every clock change.
  - *Pseudo code:* 1 include `Patterns.Spaces.Charge` and `Patterns.Spaces.Common`. 2 call both results. 3 `Int` arithmetic.
  - *Test:* three standard axioms, and no new lemma beyond arithmetic (G2).
  - *Freeze:* now.
- **Q-2 `electric_strength` under the gate** (Codex).
  - *Inputs:* the existing statement; α (OBSERVED; CODATA 2022).
  - *Output:* the same identity, gate-checked against G1 to G10.
  - *Pseudo code:* 1 include. 2 kernel replay. 3 guard audit.
  - *Freeze:* now.
- **Q-3 `bound_levels_electric`** (Codex drafts the spectral mathematics once A4 and E-3 are fixed; Claude supplies the force input).
  - *Freeze:* cannot be frozen. "the exact data will be provided with the output of lean proof bound_levels_electric."
- **Q-4 `moving_pair_whole_history_overlap`** (Claude). The clocks of moving charges are general relativity's ground, and the step replaces the textbook's magnetic account.
  - *Freeze:* cannot be frozen (E-3; B11). "the exact data will be provided with the output of lean proof moving_pair_whole_history_overlap."
- **Q-5 `spin_moment_from_charge_coupling`** (Codex drafts; Claude checks the anchor).
  - *Freeze:* cannot be frozen (Q-4; the angle between spaces is not yet defined). "the exact data will be provided with the output of lean proof spin_moment_from_charge_coupling."
- **Q-6 `light_inventory_emission_flight_capture`** (Codex drafts, as UNI-22's dispatch has it; Claude reads the two time readings).
  - *Output:* the inventory as the instance for light of `force-carrying-excitation` X-2 (the one holder of the accounting of energy and momentum across emission, flight and taking up; its H-1), trimmed to stop at registry 2.1 (SEQ_AUDIT: RUN-TRIMMED, with II-X and Millikan 1916); no accounting of its own.
  - *Freeze:* the trimmed statement now; the rest after registry 2.1 and gap 33. "the exact data will be provided with the output of lean proof light_inventory_emission_flight_capture."
- **Q-7 `onset_timing_target`** (Claude). The at-once action goes against the textbook's retarded action.
  - *Inputs:* A3.4 (Document 5); RL-586 (HINT); DO-4 ONSET (NOT YET MADE).
  - *Output:* for a charge moved at a named instant, the onset time at another charge under the at-once reading and under the reading at C, as functions of the separation, carried separately.
  - *Freeze:* the target now.

### The four lists (second part)

**(a) Solvable now (7).**
- a1 Sections 1 to 3 and 6 for Q2.1 to Q2.3, from the cited results.
- a2 Q-1 (Codex).
- a3 Q-2 (Codex; with the first part's a6).
- a4 Relabel the QED-reduced values on the SITE pages "OBSERVED through a QED model", and write each at full precision from its primary source (For Codex: sources).
- a5 Q-6, trimmed to registry 2.1.
- a6 Q-7's target and the design of DO-4 (Claude).
- a7 The block on established physics (Claude).

**(b) Not solvable without a hint (2; both already with the author; no new question).**
- b1 B11 (question 23, E3): the scope. Where it stops on file: `DOCUMENTS.json`, can start "no", waits on "E3 (does it include magnetism and light)".
- b2 A4: the wave's motion between collapses. Where it stops on file: SURVEY_E ("The hydrogen levels, magnetism and light from the offset (never attempted)"); the ph1 check.

Both questions are given in full under "For the author".

**(c) Lean to write, in order (7).**
1. Q-1 (freeze now).
2. Q-2 (freeze now).
3. Q-7's target (freeze now).
4. Q-6, trimmed (freeze now; the rest after registry 2.1 and gap 33).
5. Q-3 (after A4 and E-3).
6. Q-4 (after E-3 and B11).
7. Q-5 (after Q-4).

**(d) Set aside by the author's word.** The first part's d1 to d5 hold here too; they are listed once.

### What exists and what must change (PORT, second part)

**What exists.**
- The UNI plan v2 Part C: UNI-15 OVL to UNI-24 EM-DOC, none run.
- SEQ_AUDIT's verdicts on those cards:
  - UNI-16, ASK-FIRST: asked, and handed back by msg_962;
  - UNI-17, MERGE; UNI-18, DROP-FOR-NOW;
  - UNI-19, HOLD; UNI-23, MERGE into 19;
  - UNI-20 and UNI-21, HOLD;
  - UNI-22, RUN-TRIMMED; UNI-24, CLAUDE-AGENT.
- The SITE's Attributes/Magnetism page (mm1), and APP II-forces.

**Card map.**

| UNI card | This SPEC's card |
|---|---|
| UNI-15 and 16 | E-3 |
| UNI-17 | Q-2 |
| UNI-18, 19 and 23 | Q-3 (held under A4) |
| UNI-20 | Q-4 |
| UNI-21 | Q-5 |
| UNI-22 | Q-6 and Q-7 |
| UNI-24 | this document (Claude) |

**What must change.**
- No page claims a complete theory.
- The retired wording goes: −dU/dd, and the retired name for a causal boundary.
- UNI-22's premise line gives way to the `momentum` document's derived momentum.
- msg_911's scope is stated as B11's default, with both readings.

**Section by section.**
- *Section 1:* new.
- *Sections 2 and 3:* Q2.1 to Q2.3 cited; Q2.4 to Q2.6 as targets with their stops; Q2.7 as the bridge.
- *Section 4:* Q-1 to Q-7.
- *Section 6:* charge, strength, level, moment, the light inventory.
- *Section 7:* the comparisons (IMPORT).
- The approved prose of the Magnetism page is listed for the author, never reworded.

### Where the second part meets established physics (bridge, then extension)

- **E4. Maxwell's retarded action.**
  - *As printed:* a change in one charge's motion reaches another charge after the separation divided by C (Liénard and Wiechert).
  - *Domain:* radiation and the timing of light.
  - *Bridge:* in every arrangement held still, the retarded and the at-once readings give the same force. The carrier is the first part's static case, through E-4 (owed).
  - *Extension:* here the force's change acts at once (A3.4), while light moves at C. The premise that limits the textbook reading to its domain is that a disturbance moving at C carries the force.
  - *Deciding observation:* onset timing, DO-4 (NOT YET MADE).
- **E5. Quantum electrodynamics.**
  - *As printed:* the quantized interaction of charges and light, with α as its coupling. It computes the electron's moment, the Lamb shift and the running of α.
  - *Domain:* its premises hold wherever those values have been checked.
  - *Bridge:* each value it computes is "OBSERVED through a QED model", a constraint on Q-3 and Q-5 (msg_913, msg_1021). No reduction is carried yet.
  - *Extension:* the force is the offset at once; the charge comes in whole steps from the electric space's standing waves; the force is bounded at coincidence.
  - No observation beyond DO-4 is named yet.
- **E6. The Einstein–Maxwell premise** (charge enters gravity's source only through an energy set by q): `space-charge`'s block, with DO-8; cited, not restated.
- **E7. F = ma** (AUDIT_C I-8): not used.

## Secondary documents

- S1 FORCES_MECHANISM's table, with "weight" read as the local factor: the Part II introduction, shared with the other force SPECs.
- S2 DIST-1 and PROJ-1 as older Lean (HINT for routes), with README Appendix D.
- S3 The UNI plan's Part C with SEQ_AUDIT's verdicts, as the card map above.
- S4 The photon's Form (N9, N19; SECONDARY_AXIOMS gap 33): a short secondary document for Q2.6.
- S5 F-1 v0.1, as a moved older page, with its retired words listed.
- S6 The SITE pages EQP4 and Attributes/Magnetism: their approved prose listed for the author, never changed.

**Gate report (G8):** new proofs N = 9, plus 2 call chains (E-1, Q-1), 1 re-gate (Q-2) and 1 instance (Q-6, of `force-carrying-excitation` X-2: its H-1).
- The nine new proofs: E-3, E-4's structure, E-4's selection, E-5, E-6, Q-3, Q-4, Q-5 and Q-7.
- S = 0; worked examples W = 0; toy calculations T = 0.
- Since SERIES-ALIGN-7 (queue FE1): E-1, E-3, E-4's structure, E-4's selection, E-5 and E-6 stand in the G8 of their holder, `force-electrostatic-overlap`; this document's own, Q-1 to Q-7: new proofs N = 4 (Q-3, Q-4, Q-5, Q-7), plus 1 call chain (Q-1), 1 re-gate (Q-2) and 1 instance (Q-6).

**List counts:**

| List | First part | Second part | Total |
|---|---|---|---|
| (a) | 8 | 7 | 15 |
| (b) | 0 | 2 | 2 (both already asked; no new question) |
| (c) | 5 + 1 call chain | 7 | 13 |
| (d) | 5 | shared | 5 |

## For the author

Both questions are already in `plan\04_QUESTIONS_FOR_CHRIS.md`. They are not asked again; they are repeated here only because they block this document.

**b1 (B11; question 23, E3).** Does the document "The complete quantum theory of electrostatics" include magnetism (moving charges, the spin's magnetic moment) and light (emission and absorption), as your answer "Q1:B" of 30 November set for the Lean electrostatics document (msg_911)? Or do magnetism and light get documents of their own? (Default on file: one document that includes both, with the title brought to what it carries.)

Searched: "magnetism", "magnetic", "Q1:B", "electrostat", "coulomb", "emit|emission|absorb|photon" in both archives. Found: msg_909, msg_910, msg_911, msg_912, msg_682, msg_691 ("magnetic moments" as a standalone proof in the Attributes folder), msg_694 and msg_695, msg_1326 (item 25), msg_1359. None says whether the index's electrostatics document holds magnetism and light.

Catalog: searched "does the electrostatics document include magnetism and light"; nearest: MSG:911 (author_message, ARC\msg_911_2026-11-30_q1b_q2b_unified_prompt_sequence.txt:1); Q04:B11 (question_to_author, TR\plan\04_QUESTIONS_FOR_CHRIS.md:85); SUR:THREE:h27db1973 (survey_statement, TR\surveys\SURVEY_THREE.md:523).

**b2 (A4).** Is the wave's motion in M3,1 between collapses to be derived, or anchored on observations? The derivation of the exponent two uses Schrödinger's equation for a freely spreading wave, which is imported from quantum mechanics. Nothing on file carries the wave in M3,1 from one place and time to another. Of particles taking all possible paths you said: "It's not going to be derived. Instead, it will be anchored on observations and it can be used to help contruct Geometry, Granularity and Collapse." Should the wave's free spreading be treated the same way (an anchor on observations), or is it something the Geometry must supply? (Here it blocks the bound levels, Q-3, and light's wave law, Q-6.)

Searched: "schrödinger", "between collapses", "freely spread", "all possible paths", "anchored" in both archives. Found: msg_71, msg_72, msg_75, msg_87, msg_846 ("I think we can anchor it on observations, such as that particles take all possible paths."), msg_935, msg_66. None answers A4.

Catalog: searched "the wave's motion in M3,1 between collapses derived or anchored on observations"; nearest: Q04:A4 (question_to_author, TR\plan\04_QUESTIONS_FOR_CHRIS.md:22); MSG:75 (author_message, ARC\msg_75_2026-11-13_all_paths_is_anchored_not_derived_and_every_derivation_ends_at_an_anchor.txt:1); MSG:66 (author_message, ARC\msg_66_2026-11-13_collapse_acts_on_m31_only_not_the_internal_dimensions.txt:1).

**Listed, not questions.**
1. Question 27 (E4: decay, antimatter, momentum and hadrons have no index item) blocks `unify-*` in the plan, but it does not block this document's content.
2. A7 (what small is) and A2 (distance inside a particle) are not needed here: the electric force acts between separate particles, and their spreads enter only as each wave's own reach.
3. B10 and B14 are unchanged.
4. PRINCIPLES v0.6 F1's electric line cites `electric_strength` and EP-14. Listed, not changed.
5. The R4 alarm of 30 November: on the electric space as built, a charge's circling wave and its reversal have zero interference energy. It does not bear on the force here, which uses no energy. It does bear on E-3's candidates (a5).

**For Codex** (separate items):
1. E-5 and the structure of E-4 (first part, a3 and a4).
2. Q-1 and Q-2.
3. Primary sources only: Coulomb 1785, DO-11, and the full-precision values behind the SITE's QED-reduced numbers.
