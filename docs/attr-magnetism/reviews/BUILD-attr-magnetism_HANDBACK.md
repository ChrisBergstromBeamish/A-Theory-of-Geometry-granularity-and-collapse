# BUILD-attr-magnetism · hand-back

**State:** DONE (first pass, a rebuild in the new form), Sunday 6 December 2026, started 12:07 PST, written 12:35 PST (by `date`). THEORY_COMMON read; GR_PROMPT.md read (the page touches the change of frame between observers in relative motion, A3.4 and the clock criterion); PROOF_GATE read; BUILD_WAVE_1_MESSAGE and BUILD_COMMON_v2 read whole. The page `docs\attr-magnetism\attr-magnetism.html` is built from `parts\` by `tools\build.py`, in the article template's order (claim box C1 to C9; header; the block on established physics, E1 to E4; Sections 1 to 7, Section 7 in ten parts; Appendices A to D; five pictures, one animated). It derives nothing new and proves nothing new; every result is cited from its carrier at the carrier's strength. No proof of any kind was written (the author's hold of 6 December 2026). `OPEN_PROOFS.json` (26 rows) and `OBJECT_PROPERTIES.json` (23 rows) written by `tools\make_open_proofs.py`. All checks clean or every hit read (below); rendered in light and dark (36 shots) and looked at. No sub-agent spawned; no file outside `docs\attr-magnetism\` changed (the SPEC, the draft, its check are untouched); no `lake`, no push. NEXT: the wave pass (merge the two JSON files); the independent review of the page (T8); the batch after every first pass.

Paths below are under `TR\docs\attr-magnetism\` unless they start with a drive letter.

## The title, and why it is that strong

- H1: the author's index line, **Magnetism: what turns when a spinning charge passes moving charges**.
- Working title, the SPEC's Part F word for word: *Magnetism Needs No Internal Space of Its Own: Every Magnetic Distinction on File Is Written on Readings That Exist (the Bend of a Charged Centre, the Turn of a Spin, an Uneven Reading of One Charge Wave, a Balance of Angular Momentum Between Spins and a Body), and on One Spin Multiplet a Moment Has No Direction but the Spin's.* Why that strong: each named distinction is written on existing readings by a carrier (3.3 to 3.8), and the November check of the earlier page agreed ("No new internal space for magnetism: I agree"). Its limits are printed under it on the page: it holds on the named hypotheses (P7, P8, P9, IS-JM, MG-P11 UNTRACED, under test), and the test runs one way (`attr-standing-waves` 3.8). "On One Spin Multiplet": general by M4, true by the check's argument, with one open Lean step; on the doublet derived on the earlier page. Nothing stronger is carried.

## Each claim with its carriers

| Claim | Statement (short) | Carriers, with status |
|---|---|---|
| C1 | B, E are calibrated responses; every energy an entry of a named wave or body | DEFINITION; A3.1 |
| C2 | as built, ∂_X L_int = ∂_V L_int = 0 | E1 `receiver_centre_fixed_controls` (PROVED, REVIEW PENDING, public); EQP4 UNTRACED; register R371 |
| C3 | on P7: centre variation J[−∇Ω − ∂ₜa + V × (∇ × a)], q(E + V × B) at every speed; gauge, impulse (zero scalar gradient), loop (both temporal integrals kept), surface form; uniform source a = Ωu/C² | `path_comparison_centre_force`, `calibrated_momentum_rate`, `m1_gauge`, `gauge_kinetic_impulse`, `uniform_drive_impulse`, `path_angle_loop` (PROVED IN SCRATCH); `m1_spatial_stokes` (GAP, true); uniform source: derived on the earlier page, recomputed in November, M2 to come; change of frame: SR-1 `moving_clock`, `coeff_eq_gam`, `moving_observer_reads` (PROVED, REVIEW PENDING) |
| C4 | the triad's relations exactly for skew Ω; 1 − γ, r_B, r_E on planar transverse bends | the earlier page §10, recomputed in November; M3 to come |
| C5 | M_i = γJ_i on every multiplet; bound pq; zero slopes of the exports | `vector_reading_is_spin_multiple` (GAP, true); `independently_preparable_joint_readings`, `uncoupled_spin_slope` (PROVED IN SCRATCH); doublet: `doublet_allocations`, `bloch_identity`, `doublet_vector_square` (PROVED, REVIEW PENDING) |
| C6 | −J_k/2 per line; every profile; reflection; linear wave; every value on neutral waves; the pair equations on P9 | E2 `signed_cosine_readout` (PROVED, reviewed); `sampled_readout_general`, `sampled_pair_moments` (PROVED IN SCRATCH) |
| C7 | G constant; no axial torque; −γ_s on IS-JM | the earlier page §13; M6 to come (after a3) |
| C8 | dM/dB identity at every B; both signs | `susceptibility_identity`, `susceptibility_signs` (PROVED IN SCRATCH) |
| C9 | the verdict by substitution; div curl = 0 | `existing_readings_carry_iff`, `attribute_by_overlap` (PROVED IN SCRATCH, `attr-standing-waves`' draft); `curl_has_no_source` (PROVED IN SCRATCH) |
| E1 to E4 | Lorentz/Maxwell; the factor two; ∇·B = 0; retarded action | as C3, C4, C5, C9; Document 5 `at_once_from_energy`, `delayed_law_leaves_no_potential_coupling` (PROVED, REV-11) on H1; the overlap derivation OV-5 for where a pair entry sits |

## Where the page says less than a carrier, or differs from the SPEC (rule 9: in so many words)

No place where the page writes a result weaker than its carrier. Differences from the SPEC, each with its reason:

1. **3.5, the bound:** the SPEC says "at least four joint states"; the page states the draft's stronger, proved form, pq for p and q values (check S5), with four as the case.
2. **3.6, onto:** the SPEC says "W̄₂ takes every real value"; the page states every even reading W̄_{2k}, already on two lines, for α ≠ 0 (check S6; FIX-DRAFTS-4's D10).
3. **3.8:** no normalization of the populations is needed (the draft dropped the unused hypothesis: stronger).
4. **3.3, M1:** the SPEC's "C² on an open set" is a case of the draft's "differentiable at the event" (stronger), said on the page.
5. **G8:** the SPEC's line "N = 8, W = 0, T = 0" is replaced on the page by the check's tally: 15 general statements in the draft (13 proved in scratch, 2 GAP) for five cards, three cards to come, S = 0, W = 2 and T = 1 in the draft, none shown (check S4; not yet applied to the SPEC).
6. **E1, part 5:** the SPEC says that for the energy entry "none is named yet"; the page adds what the mathematics names since then: the curvature totals of regions that cut the support decide the placement (DERIVE-OVERLAP OV-5, checked and fixed), and still says no observation of them is named.
7. **A reading, not a claim, added (3.3, 7.4):** P7's comparison has the form of DERIVE-OVERLAP's F6b (a connection on K_Q's value plane over M3,1). Marked not load bearing; whether the Geometry has it is not determined.
8. **Numbers:** only two values are printed, each as on file (the proton's moment from the PDG node on disk; the muon's (g − 2)/2 as the listing prints it). The electron's, the neutron's and the others are owed (a4), not printed from memory.
9. **The undated quotation on "field"** that the earlier page printed is in neither archive; it is named and not carried (7.3). The archived words of 2 December 2026 ("In our system, operators and fields don't exist.") carry the same hint.
10. **SPEC line numbers:** E1 is at line 350 (the SPEC says 348); `ec_evaluated_ratio` at public line 446, patterns-root line 465 (same statement); the build reads the lines.

## Owed items, with holders

- a1: the minimum-chain audit, then freeze, replay and review of M1, M4, M5, M7, M8 (the batch after every first pass; the patterns root's Lean writer). The two open steps (Stokes with the surface term; M4's ladder data): pure mathematics.
- a2 (Claude): M2 and M3 in general form (every path and setting, boosts in different directions, the clock step); the orbital slope at every speed.
- a3: M6's check against `momentum` M-1 to M-5, then M6.
- a4 (For Codex: sources): every MG-D01 to MG-D10 value at its source, every digit and its uncertainty.
- a5: one physics derivation for E2 and M1 to M8.
- E-3 (`force-electrostatic-overlap`, R002); Q-4, Q-5 (`unify-electrostatics`); Ω₀ (R104); the pairing and its law of change (R107, `geometry-where-when-what`); SR-1 inside `moving_observer_reads` (R113); the reviews (R402); the force reading restated as the offset (R018); T-18 (R081); the hadron waves (`build-particle-overview`, `attr-antiparticle`); the rows' outcomes (`attr-standing-waves`' GAPs).
- The SPEC's alignment items S4 to S6 of the check (not applied to the SPEC; the page states the stronger forms).

## The Lean audit (the statements this document holds; by reading, no build)

| Statement | Verdict | Note |
|---|---|---|
| `path_comparison_centre_force`, `calibrated_momentum_rate`, `uniform_drive_impulse`, `path_angle_loop` | ON CHAIN (4) | C3 |
| `m1_gauge` | ON CHAIN | C3's gauge clause |
| `gauge_kinetic_impulse` | ON CHAIN | one line from `m1_gauge` (`integral_congr`): ONE-LINE candidate in the minimum-chain audit |
| `m1_spatial_stokes` | ON CHAIN (GAP) | only the surface form of the loop clause needs it; the audit may find it NOT NEEDED if no claim needs the surface form |
| `vector_reading_is_spin_multiple` | ON CHAIN (GAP) | C5, the working title |
| `independently_preparable_joint_readings` | ON CHAIN | C5 |
| `sampled_readout_general`, `sampled_pair_moments` | ON CHAIN (2) | C6 |
| `susceptibility_identity`, `susceptibility_signs` | ON CHAIN (2) | C8 |
| `curl_has_no_source` | ON CHAIN | C9 |
| `uncoupled_spin_slope` | DUPLICATE | the derivative of a constant after the split (E1's mathematics; Mathlib's `deriv_const`) |
| `m1DotMap_apply`, `m1_decompose`, `m1_gradient_velocity`, `m1_gradient_position`, `axisTurnMatrix_mem`, `coordinatesHermitian`, `samplerPolynomial_coeff`, `profileSampler_expand`, `profileSampler_fourier`, `finiteProfile_mean` | STEP (10) | private, inside one proof each |
| `scalar_comparison_force` | SPECIFIC | a = 0 of `path_comparison_centre_force` (becomes a call) |
| `twelve_real_coefficients_one_scale` | SPECIFIC (W) | n = 1 of M4; inherits its GAP |
| `two_independent_binary_readings_need_four` | SPECIFIC (W) | two outcomes each of the bound |
| `sampled_readout_two_line` | SPECIFIC (T) | a toy calculation of M5 |
| `ec_two_mode_samples` | SPECIFIC | instance of E2 (becomes a call) |
| `ec_moment_ratio`, `ec_evaluated_ratio` | SPECIFIC (2) | measured or rounded values, an amplitude fixed by hand: leave the documents |

Numbers: ON CHAIN 14 (2 of them GAP), STEP 10, DUPLICATE 1, SPECIFIC 7, UNUSED 0 (32 statements: the draft's 29 and three on file). Cards to come: M2, M3, M6.

## Every premise the page uses, labelled, and whether the Granularity or the Collapse could carry it

| Premise | Label | Granularity or the Collapse? |
|---|---|---|
| A3.1, A3.2, A3.4 | JUST IS (axiom A3) | the Collapse obeys conservation (registry 2.1); "at once" also registry 2.3 |
| A2, one space per attribute | JUST IS (axiom); the decision how to change it is the author's process, carried in 7.4 | no |
| EQP4 and the comparison on (z, t) | DERIVABLE (selected Form; `space-charge-coupling` e5) | Granularity's admission may select the Form |
| P1 to P6 (the charge interval) | DERIVABLE (selected Form) | Granularity (whole units of J_Q) |
| P7, the comparison on paths | DERIVABLE candidate (the Geometry: a cross block, F6b) or OBSERVATION decides | the Collapse through the odds over whole histories (Q-4) is the other candidate |
| The force as the centre variation (with the pair-energy gradient) | IMPORT | the Collapse: the offset of the centre of its odds (E-3, R018) would carry it |
| IP3 | DERIVABLE (`space-inertia`) | Granularity (the inertia wave's whole turns) |
| STATIC, COMMON-ANGLE, sources add | DERIVABLE candidate (K_E's Form, R104) | not on file |
| The change of frame at a place | DERIVABLE (SR-1 on A3-M, S-H, S-I, the anchor); S-I and S-H JUST IS candidates (registry 1.0 readings) | not the Collapse |
| The one-clock domain | DERIVABLE (DERIVED: the criterion) | — |
| T1 | DERIVABLE (the rulers; `space-spin`) | — |
| P8 and each species' k | OBSERVATION (k an anchor); what turns the axes not yet understood | Granularity or the Collapse could carry what turns them; not on file |
| M1 lift (OPL-0177), A1 to A4 | DERIVABLE candidate (R107, the pairing) | the Collapse and Granularity through angular momentum kept (DT-17) |
| The exports' split | DERIVABLE (it is what the exports are) | — |
| P9 (the sampling) | DERIVABLE candidate or OBSERVATION | the Collapse (the readout); not on file |
| A5's joint invariance; IS-JM | DERIVABLE candidate (DT-17); IS-JM OBSERVATION | the Collapse keeps angular momentum (DT-17) |
| MG-P11 (a specimen's mean) | DERIVABLE candidate | Granularity (admissible joint occupations) and the Collapse (populations) |
| Exchange antisymmetry | IMPORT | Granularity (the joint wave's admission, `attr-exclusion`) |
| MG-D01 to MG-D10 | OBSERVATION | — |
| The author's words | HINT | — |

Unreviewed laws or imports the results rest on: the force read as the centre variation of an action, with its pair-energy gradient (IMPORT), through 3.3's momentum readings and 3.5's branch forces. Comparison-only imports: Maxwell, Lorentz as printed, Dirac, QED, the constituent moment sums.

## Candidate insights

1. **P7 may be F6b** (candidate): the path comparison A = Ω dt − a·dX has exactly the form of the overlap derivation's cross block between an internal direction and M3,1 (D_μu = ∂_μu − X_μRu on K_Q's value plane), which that derivation found able in form to carry the charge's sign through energy and motion. If so, one law of change (D3) would carry P7, STATIC, COMMON-ANGLE, the electric local factor's route F6b and magnetism together. Status: candidate (not checked). Rows: AMG01, AMG03, AMG13, AMG15, AMG17; R107, R104, R002.
2. **What turns a packet's axes is the same missing object as M1's lift and the pairing between spaces** (candidate; `space-spin`'s insight 6 made the same link for M1). Rows: AMG04, AMG05, AMG16; R107.
3. **One missing step in many places: the force read as a centre variation** (3.3 here, the eleven DIST-1/PROJ-1 results, the colour D7, 3.5's branch forces): the offset of the Collapse's odds with a local factor carries all of them once E-3 is derived. Status: candidate (DERIVED as mathematics: F-2; the factor not yet understood). Rows: AMG20, AMG13; R018, R002.
4. **The induction impulse needs "one moment"**: T-18 (R081) bears on magnetism as well as on the forces and the Collapse. Status: candidate. Rows: AMG25.
5. **The joint-turn balance (M6) is likely a call of `momentum`'s angular statements** (a3), and its premise is the Collapse keeping angular momentum (DT-17, the author's standing word). Status: candidate. Rows: AMG08.

## Rebuilds: the earlier page against today's carriers (for the next-release list; nothing published changes)

As the page's 7.8 lists: more than today's carriers (the verdict without the one-way limit; "Additional unreviewed laws or imports …: none"); less (the change of frame as an IMPORT, now derived in SR-1 on premises; the moment's direction on the doublet only, now general; the narrower domain); numbers rounded or superseded (the 2021 ring value); retired words (the retired name for the causal boundary, "flux", the second paper as a carrier, "mass", "field", "timelike centre", tallies); its examples out (gate 5). No approved prose of the author is on file for it (`unify-electrostatics`' SPEC calls it approved: the difference is reported on the page, nothing chosen in silence).

## Checks

- `tools\check.py`: **PROBLEMS 0** (78 public Lean links to 15 declarations, each line declaring the name shown; 174 working-copy links to 16 files; 0 placeholders; 118 ids unique, all required present; E1 to E4 with their five parts; a hypotheses table in each of 3.1 to 3.9; 0 message numbers; the brief's words: 0 in our own sentences). `reviews\CHECKS_check.txt`.
- `tools\check_quotes.py`: 19 quotations of the author found in his archives; 8 file quotations found (the November check and re-check, the earlier page, the SPEC's placeholder); NOT FOUND 0. `reviews\CHECKS_quotes.txt`.
- `check_words.py`: 0 in our own sentences (4 in the author's quoted words). `check_local_links.py`: 205 local, 79 web, 0 problems.
- `check_numbers.py`: APPROX 0; CHOICE 8, each read: the SPEC's working title ("One Charge Wave": any whole wave), the silver observation ("one of two places", OBSERVED), "three objects" (a name), "both frames"/"two frames" (COMMON-ANGLE's content: a relation between the source's frame and the laboratory), "every pair of values" (a quantifier); VALUE 14, each read: k = 1 (the bridge to the textbook's factor two), t = 0 (the generator's definition), n = 1 (the doublet as M4's instance; worked examples listed), the k = 0 term (an index), the proton's moment (an observation). None load bearing as a chosen case.
- `check_L.py`: REGION 6, every one beside "there is no difference between inside and outside L" (L is the charge interval's length). `reviews\CHECKS_L.md`.
- Render: 18 blocks in light and 18 in dark with headless Edge (`renders\`). Looked at: the top (light), the block on established physics (dark), figures 1 (light, then dark after moving its labels into a legend: a static label beside a moving arrow misled), 2 (dark), 3 (light), 4 (dark), 5 (light), 3.3 (light), Section 5 (dark), Appendix A (light).
- Every statement against its carrier: read while writing, against the draft's statements (printed in Appendix C), the check of the draft, FIX-DRAFTS-4's hand-back, SR-1's statements, DERIVE-OVERLAP's OV-5 and section 10, and the earlier page's §§9 to 14; the differences are listed above.

## For Codex (THEORY_COMMON 8; not done here; held until all waves are built)

- The two GAPs as pure mathematics (check D3, D4): Stokes with the surface term on integer chains of C² patches; the differentiability of a continuous homomorphism ℝ → U(n + 1) and M4's ladder data or Schur route.
- a4: the sources of MG-D01 to MG-D10 at full precision.

## For the author

The magnetism page is rebuilt as a first pass in the new form. It says what the files carry: every magnetic observation on file (the bend of a charged beam, the turn of a spin, the silver atom's two spots, the neutron's moment, the twist of an iron rod, materials drawn in or pushed out) is written on readings the seven spaces already have, so no space of its own is shown needed; a confirmed magnetic charge, or two preparations equal in every existing reading and different in a magnetic one, would show one needed. Nothing is imposed, as you asked: the factor two does not follow from the clocks and rulers, and each species' factor is a constant its observation fixes. One new link is offered as a candidate only: the comparison that gives the magnetic force has the form of a tilt between the charge space and space and time, the possibility you allowed on 6 December. No question; every proof waits for the batch.

## Tokens

About 330 000 tokens in all, as best I can tell (most of it reading: the brief files, the SPEC, THEORY_COMMON, PROOF_GATE, GR_PROMPT, the template, the check of the draft, the draft's statements, the earlier page's §§1 to 14 and 16 to 17, DERIVE-OVERLAP at its results and section 10, the central insights at insights 3, 4, 6 to 8, the register rows, the model build's tools and hand-back, and the renders); about 70 000 written (the parts, the tools, the two JSON files, this file).
