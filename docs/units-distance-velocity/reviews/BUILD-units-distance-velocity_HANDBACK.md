# BUILD-units-distance-velocity · hand-back

**State:** DONE (first pass, a rebuild in the new form), Sunday 6 December 2026, started 12:07 PST, written 12:41 PST (by `date`). THEORY_COMMON read; GR_PROMPT.md read (the document uses clock rates, the rulers between observers, A3.2 and general relativity's GR3); PROOF_GATE read. The page `docs\units-distance-velocity\units-distance-velocity.html` is built from `parts\` by `tools\build.py`, in the article template's order (claim box C1 to C8; header; the block on established physics, E1 to E5; Sections 1 to 7; Appendices A to D; five pictures, figure 4 cited from `collapse-velocity`, figures 1, 3 and 5 animated). It derives nothing new and proves nothing new: every result is cited from its carrier at the carrier's strength. `OPEN_PROOFS.json` (16 rows) and `OBJECT_PROPERTIES.json` (18 rows) written. All checks clean (below); rendered in light and dark and looked at. No sub-agent was spawned; no file outside `docs\units-distance-velocity\` was changed (in it: `parts\`, `tools\`, `renders\`, `reviews\` (this file and `CHECKS_*`), the page and the two JSON files); no Lean written, no `lake build`, no push. NEXT: the independent review of the page (T8); then the batch of open proofs (U-1R's review; U-3; a9).

Paths below are under `TR\docs\units-distance-velocity\` unless they start with a drive letter or name another document.

## The title, and why it is that strong

- H1: the author's title, **The fundamental units of distance and velocity**, quoted under it with its date (30 November 2026).
- Working title: *The Fundamental Units of Distance and Velocity: No Comparison of Like Quantities Says What Small Is; Planck's Action, C and One Registered Vibration Are Enough, Needed and Independent to Fix Every Unit of Length, Time and Energy of Every Observer, Read on Its Own Instruments, and the Input That Fixes a Size Is an Observation; a Time Is the Distance Covered at C; Every Speed Is One Number Between Stopped and C, Below C for Every Body with Rest Energy; Every Make of Clock Has a Clock Step of Its Own, and the Conservation Laws with the Standing-Wave Axiom Neither Give Nor Exclude One Rate for Every Make; and No Observation of the Kinds on File Forces Any Internal Speed.*
- Why that strong. The SPEC's F.1, with two changes its own text and today's carriers call for: (1) "of Every Observer, Read on Its Own Instruments": the SPEC says "Every Unit" becomes "Every Unit of Every Observer" only when a2 carries 3.6; DERIVE-UNITS-A2 (checked, CHECK-DERIVE-UNITS-A2, AGREE AFTER CORRECTION, fixed) carries 3.6 (i) to (iv) as substitutions (`unique_units` with each observer's own readings); the identification of each observer's anchor units with its instrument units across places is ONE-RATE, which the title does not claim. (2) "Every Make of Clock Has a Clock Step of Its Own, and the Conservation Laws with the Standing-Wave Axiom Neither Give Nor Exclude One Rate for Every Make": DERIVE-UNITS-A2 steps 6 and 7 (U-1R (b), (c), (d), placed): (B_k) for every make; the general counterexample (every arrangement, every make, every positive ρ with a derivative, A3.1 to A3.4 with A3.4's momentum clause on ρ read relative to the arrangement) and its member ρ ≡ 1. "Below C" is on SR-1's premises (V-2, a substitution; register R404, ALREADY). "No observation of the kinds on file forces any internal speed": SPEED-1, SPEED-3, FUND-1. The conditions the title does not carry are in claims C5, C6 and the state box.

## Each claim with its carriers

| Claim | Statement (short) | Carriers, with status |
|---|---|---|
| C1 | no comparison of like quantities forces a unit; every row reads the same at every unit triple | FUND-1: `ratio_invariant`, `ratios_at_any_units`, `ratio_partner`, `ratios_force_iff_constant`, `no_ratio_forces_unit`, `forms_at_units`; `World.atUnits`, `Ratio.number` (DEFINITION). PROVED, public (particle-reconstruction-lean-proofs, 0de9212, the same files as the patterns root's), one independent review of 30 November 2026, gate review owed (a7) |
| C2 | every derivation ends at underived inputs; the units' three; on SCOPE the input that fixes a size is an observation | FUND-1: `reaches_underived`, `derivation_terminates`, `no_reachable_underived_infinite_chain`, `no_underived_infinite_chain`, `units_underived`, `unit_derivation_ends_at_anchor`, `dimensional_derivation_has_anchor`, `distinguishing_input_is_observation` (as C1); SCOPE a HINT reading |
| C3 | three anchors enough, needed, independent; L0, T0, E0; the anchors s = ħ (AN-1), C (AN-2), one vibration (AN-3, not registered) | FUND-1 `unique_units`, `fundamental_of_rescaling`, `three_fundamental`, `registered_three_fundamental`, `without_*`, `replace_anchor`, `calibrated_units`, `fixed_action_speed_orbit`, `indexed_registration`; MIN-1 `three_anchors`, `classify`, `scale_orbit`, `indexed_vibration` (on SPEEDC, HINT); SPEED-2 `units_from_vibration`; `lib-anchors` AN-1 to AN-3, A7 |
| C4 | a time is a distance, T0 = L0/C; the ratio C·f/√h(u, u) in A's units | `classify`, `calibrated_units` (DEFINITION on file); DERIVE-UNITS-A2 step 3 (a substitution, check F1); the general SA-6 with `light_path` (PROVED, REV-10); the step's lengths `ms26`, `euclidean_step`, `pure_time`, `axis_separation` (MIN-1, `collapse-minimum-step`'s; A3 to A7 UNTRACED); DERIVE-ISPEED R6 (C not load bearing in `axis_separation`'s per-axis bound) |
| C5 | b = V/C; b = 0 in the frame reading V = 0; finite energy exactly below C on SR-1; a speed composition keeps is C | SPEED-2 `speed_coordinate`, `zero_in_frame`, `unit_orbit`, `rescale_reading`, `finite_energy_domain`, `finite_speed_supremum`, `energy_tendsto_at_edge` (called from `collapse-velocity` 3.5); SR-1 `invariant_speed_only` (PROVED, public, no independent review on file); SA-6 with O-LIGHT (OBSERVED) |
| C6 | each observer's units its own; one action unit for every observer (given RATE, ⟺); C at its own place; sizes by the bridge; every make's balance and the make ratio along every path; equal holding force ⟺ constant ratio; the general counterexample; pure modes; d_O | DERIVE-UNITS-A2 steps 1 to 10 (checked, fixed; findings checked again by CHECK-PUBLISHED-F1-F2); U-1R's ten statements (PLACED, NOT PUBLIC, plan/FROZEN.json rows 62 to 71, no independent review); `unique_units`; `moving_observer_reads` (PROVED, REVIEW PENDING); `planck_fixes_scale`, `scale_closed_by_unmarked` (SR-1); `bridge_between_two_places` (REV-9, REV-10), `carrier_at_place` (REV-10; CS-P11 IMPORT, reduced), `clockStep_from_conservation` (REV-10), `log_ratio_eq_integral` (REV-15), `fixed_amount_conserved_iff_fdr_zero` (REV-11B), `warped_countermodel` (OWN-1, patterns root, not public); C3's scope via CHECK-C3-8F |
| C7 | no internal speed forced; a tagged pair fixes one; one wave equation fixes all at C (PRODUCT-ISO); on the superposition reading the least-step floors stand in the ratio d_a and no step carries C | SPEED-1 `speed_not_forced`; SPEED-3 `dispersion_dilate`, `separate_forms_any_speed`, `dilate_onFile`, `dilate_readings`, `onFile_any_tagged_size`, `onFile_no_tagged_pair`, `moving_family` (on IP3 until V-2), `update_keeps_step`, `tagged_pair_iff`, `line_and_circle_inverses`, `pair_bounds`, `one_speed_product_iff`, `whole_equation_forces`; FUND-1 `move_logs_agrees`, `ledger_cannot_force_speed`; DERIVE-ISPEED (checked, fixed; `object-granularity`'s) with its frozen cards `internal_readInside`, `one_direction_least`, `one_direction_attained` (index working copy `freeze_cores\Round3_IspeedCore.lean`) |
| C8 | the length at the source: held, not derived | SPEC 3.8 (SERIES-ALIGN-7, CU2); Document 6, 3.6 (a); a9 owed |

## Where the page says less than a carrier, or differs from the SPEC (rule 9: said here in so many words)

There is no place where the page writes a result weaker than its carrier. Differences from the SPEC, each with its reason:

1. **3.7 (iii), the least length per least time step, is no longer "not yet understood".** The SPEC (written 5 December, aligned to 00:28 PST on 6 December) holds it as a3, to derive. DERIVE-ISPEED (`docs\object-granularity\derive\`, checked by CHECK-DERIVE-ISPEED and fixed by 03:30 PST) derives it: on the isotropic class with a displacement and on the superposition reading (UNTRACED), the energy floors stand in the ratio d_a exactly, one-direction waves have least steps in exactly that ratio, the ratio of a wave's own least steps is not a constant of the space and not bounded on any circle, and no step carries C. The page carries that at its strength (3.7 (iii), claim C7) and moves what is still open to a new 3.7 (iv). A widening, not a narrowing.
2. **U-2 is not written.** The SPEC carded it "only if a3 derives it"; DERIVE-ISPEED section 12 (Fix 18) finds it a call of c5-1 and c5-2 plus a substitution (G2, G7). The page says so (4.7, 5 gap 3, Appendix D).
3. **3.4:** DERIVE-ISPEED R6 added: `axis_separation`'s per-axis bound is the same for every conversion speed in place of C; C enters only where M3,1's axes are combined.
4. **U-1 is not written** (DERIVE-UNITS-A2 K-1: a substitution); its replacement U-1R is placed. The SPEC's 3.6 (I) is stated on ONE-RATE and completed without it (K-3); the SPEC's "between places it is not on file (S-H, gap D-1)" is written as K-4 gives it: the exact condition is the integral of the difference of the work readings.
5. **Point 2.8 added.** The SPEC's F.4 lists 2.1 to 2.7 while 3.8 is held there (SERIES-ALIGN-7); 2.8 says in prose that 3.8 is held and not derived.
6. **E3** carries a2's results (the SPEC's E3 predates a2); E1, E2, E4, E5 as the SPEC gives them.
7. **The called libraries' review state.** The SPEC says "no verdict was on file" for the gate; the page labels MIN-1, FUND-1, SPEED-1 to SPEED-3 PROVED with "one independent review, 30 November 2026, before the proof gate; the gate review owed (a7)", as their READMEs record. For the project manager: `collapse-velocity`'s page labels SpeedUnit "PROVED, REVIEW PENDING ... no independent review on file", while internal-wave-speed's README records one independent review of SPEED-2 (PASS WITH FINDINGS, edits applied). Not changed there.
8. **`Pairing.lean`'s public copy differs from the patterns root's** (MIN-1's A5 written as CB-INSIDE in the patterns root on 2 December, `readInside_iff`, every conclusion unchanged). The page links the public copy and says so (Section 5, gap 6); the build prints a NOTE.
9. **Pictures P1 and P5:** the SPEC asks for a slider; drawn as CSS animations (no script). No claim either way.
10. **Instances not linked one by one:** `ledger_two_speeds`, `frequency_premise_not_forcing` and the 24 `NotForced` theorems are named through their general carriers (7.4).
11. **The Millikan routes** (AN-1's test, held by `lib-anchors`, a8) appear only in 7.5, the list of where the earlier page said more or less, at `lib-anchors`' 40 digits shown; the first value recomputed here at 60 digits (16298900/18931629 = 0.860934893663931402839132332458025666993579897429851387854685…).

## Where the earlier page said more or less than today's carriers (BUILD_COMMON_v2, item 4; for the next version; nothing published changes)

In full in the page's 7.5. Said less: "this rests on an imported clock" (now SR-1 through V-2); "Taking it to be the speed of light timed with lamps and mirrors is an imported premise" (now SR-L17 with O-LIGHT and SA-6); "no step carries them to another observer" (now 3.6); "One free scale remains" (now with each observer's d_O); the anchors (now s = ħ, C by AN-2, G as CODATA 2022 prints it). Said more: "The proofs trace it to Millikan's oil drops" (they test the one unit, AN-1); "0.86% and 0.82%" (rounded; the full values listed). Out of date (QVET_2 L-1, L-2): the three constants "fixed" by the historical readings and "Even C is on the list". Set aside (d1, the author's word of 3 December 2026): the three toy calculations. Moved: the register of 27 constants (to `lib-anchors`). Left out: the second paper's thought experiment, the paper pointers, the retired word for the causal boundary (three times), c in our sentences, Planck's units as ours. No prose of the earlier page is approved prose (msg_877); the author's quotations on it stay word for word as hints.

## Owed items, with holders

- U-1R (ten statements, placed): one independent review (T5); a public copy; one physics derivation (G9). Holder: this document.
- U-3 `equation_part_forces_no_speed`: the minimum-chain audit (likely ONE-LINE), the freeze, the patterns root's writer. Holder: this document. All new proofs wait for the batch (msg_1449).
- a9 DERIVE-SOURCE-LENGTH (3.8). Holder: this document (Claude, general relativity).
- a7: the gate review of MIN-1, FUND-1, SPEED-2, SPEED-3; SpeedFix's kernel replay in the project; reviews of `moving_observer_reads` and SR-1 (register R402 for the first).
- a1: the docstring relabels (IP3 → SR-1 through V-2; PRODUCT-EXT → SA-5 with SA-6; RP premise 2 → SA-6 with O-LIGHT), with the patterns root's next writer.
- V-2 (`collapse-velocity`'s a2; register R404): the placement of one statement across the two roots.
- c5-1, c5-2 (`object-granularity`): placement and review (registers R167, R182, R181).
- The findings on published pages (DERIVE-UNITS-A2 R1, R1b; K-6, K-8 with the checked texts): for the author's next version of Document 6 (3.1 (ii)) and Document 11 (P5 and twenty further printed places).
- Not yet understood, each with its row in `OPEN_PROOFS.json`: ONE-RATE for the anchors (n1); n2 (`space-gravitational-coupling` c4); n8; n9 (with `gr-doc11-beyond`); PRODUCT-ISO; d_a, r_a, X-m, CEILING (R103); the reading of "past and future" (R060); AN-3 and A7; unit or floor (`object-granularity` 3.5 (v), `granularity-the-grain`); λ_G and the K_G Form (`space-gravitational-coupling`).

## Every premise the page uses, labelled, and whether the Granularity or the Collapse could carry it

| Premise | Label | Granularity or the Collapse? |
|---|---|---|
| CHANGE-OF-UNITS; a row (`Ratio`); SA-4 own units; RATE; P3-ONE; P4; CLOCK-PROBE | DERIVABLE (definitions) | neither (mathematics; RATE is the Geometry's clock rate) |
| FORMS (their physical selection) | JUST IS candidate (registry 1.0 to 1.7: the spaces just are; their Forms UNTRACED) | the Geometry; Granularity selects the admissible waves on them, not the Forms |
| SCOPE | JUST IS candidate (a reading of the author's rule that only mathematics and physics are load bearing) | neither |
| AN-1, s = ħ | JUST IS (registry 3.1; Planck's action OBSERVED, used as the anchor) | **Granularity carries the one unit** (the standing-wave axiom) |
| AN-2, C | JUST IS (registry 3.2) | neither; on MIN-1's premises the ratio of Granularity's least-step floors on M3,1 is C (candidate insight 1) |
| AN-3, one registered vibration | OBSERVATION | Granularity (a standing wave of one internal space) |
| The SI's defining values | IMPORT | neither |
| SPEEDC | OBSERVATION decides (DERIVE-ISPEED: no step carries C; the ratio is d_a; d_a = C needs a tagged pair) | Granularity's least steps give d_a, not C |
| A3.1 to A3.4 | JUST IS (axiom A3) | **the Collapse obeys conservation** (registry 2.1); A3.4's "at once" is the Collapse's (Document 5) |
| MOMENT | JUST IS candidate (A3.4; the moment a named time) | the Collapse (its moment; whose time: COL-10, TM-3) |
| AXW (whole action n·s) | JUST IS (the axiom) | Granularity |
| PURE (E = n·s·ω) | DERIVABLE (mathematics on the Forms) | the Geometry with Granularity |
| NO-COLL | JUST IS candidate (a hypothesis on when a collapse falls) | **the Collapse** (its working is out of scope; what is needed is recorded) |
| SA-6 with O-LIGHT | OBSERVATION | neither |
| SR-1's premises | A3: JUST IS; the anchor: JUST IS candidate (split UNTRACED); A3-M: DERIVABLE candidate; S-H, S-I: JUST IS (registry 1.0 readings); REG, O-MERGE, O-MOTION: OBSERVATION | A3-M: the Collapse and Granularity (momentum is derived from them; this definition not yet traced) |
| (L), A-2, L-7 | JUST IS ((L) core; the anchor's split UNTRACED) | neither |
| BRIDGE | DERIVABLE (done) | the Geometry (f · dr) |
| CARRIER and MOVE on CS-P11 | IMPORT, reduced | not on file (SR-1 may carry it: `collapse-velocity` a2) |
| ONE-RATE | OBSERVATION decides, or DERIVABLE from the Geometry if X-m and EXT-CLOCK are carried | **not Granularity**: the axiom fixes E/ω, not E (3.6 (vi)); the Geometry (X-m) |
| OWN-1: CoLocation, CURV-M31; EXT-CLOCK | JUST IS candidates (readings of the author's words); EXT-CLOCK DERIVABLE candidate | the Geometry (the external metric) |
| X-m; the K_G Form; λ_G | DERIVABLE (Geometry); λ_G OBSERVATION | the Geometry |
| C3's scope (stores in a moving whole) | DERIVABLE (done, CHECK-C3-8F) on its own premises (γ-STORE UNTRACED, VAR IMPORT, INV-STORE with A3-M) | the Collapse and Granularity through momentum |
| The data kinds on file | OBSERVATION (charges, spins); IMPORT (the reductions) | neither |
| PRODUCT-ISO | DERIVABLE candidate (Geometry), else JUST IS candidate | the Geometry |
| ALL-TIMES and the common clock | JUST IS (registry 2.3), its reading UNTRACED | **the Collapse** (acts at all times) |
| IP1, IP2, IP4 | DERIVABLE candidate (the inertia Form) | the Geometry with Granularity |
| CEILING | JUST IS candidate (a reading of the author's words) | neither |
| IP3; RP premise 2; PRODUCT-EXT | IMPORT (IP3 retired by V-2; the others relabelled to SA-6, SA-5) | neither |
| MIN-1's A3 to A7 (the step's lengths) | A3, A4: DERIVABLE candidates; A5: IMPORT relabelled SA-6; A6, A7: DERIVABLE candidate (values anchored by AN-3; R056) | **A3, A4: the Collapse** (how a step acts; the successor test); A6, A7: Granularity and the Collapse |
| The superposition reading of "past and future" | JUST IS candidate (the author's reading; R060) | **the Collapse** (registry 2.3) |
| The cosmology rows' models | IMPORT | neither |
| GR3; general relativity's A1 | IMPORT (comparison side only) | — |

Unreviewed laws and imports a result rests on: CS-P11 (IMPORT, reduced) in 3.6 (iv) at every moment and in `moving_observer_reads`; SR-1's anchor split and A3-M for "below C"; FORMS and SCOPE; PRODUCT-ISO, EXT-CLOCK, the K_G Form, IP1, IP2, IP4 and MIN-1's A3 to A7 where named; the reductions of the historical data. Everything else is an axiom, a registry entry, an observation, a definition or a named hypothesis.

## Lean audit (BUILD_COMMON_v2, addition 1; by reading, no build)

This document holds U-1R (plan/FROZEN.json rows 62 to 71) and, as the document of record for the SPEC's gate list, the MIN-1 (`Units.lean`), FUND-1, SPEED-1, SPEED-2 and SPEED-3 statements it cites. `ms26`, `euclidean_step`, `pure_time`, `axis_separation`, `overlap_neg` are `collapse-minimum-step`'s, the Part I and SR-1 statements Part I's, c5-1 and c5-2 `object-granularity`'s: not audited here.

| Statement | Verdict | Note |
|---|---|---|
| `action_same_in_A_units` | ON CHAIN | C6 (ii); one tactic: the minimum-chain audit may make it ONE-LINE (the derivation's G2 already offered it to the physics proof) |
| `energy_factor_from_action` | ON CHAIN | C6 (ii), the converse "exactly when" |
| `log_entry_ratio_hasDerivAt` | STEP | the derivative along a path; no claim needs it alone (the integral and the pointwise any-space forms carry the claims); could be private |
| `log_entry_ratio_eq` | STEP | `Real.log_div` with the common factor cancelled; reads (c′) as a ratio of rest amounts |
| `make_ratio_along_path` | ON CHAIN | C6 (v), the make ratio in every real normed space |
| `one_rate_iff_work_difference_integral_zero` | ON CHAIN | C6 (v) "exactly when"; stated on a path parameter; its any-space form is one line from `make_ratio_along_path` |
| `balance_for_every_ratio_anySpace` | ON CHAIN | C6 (vi), the working title |
| `same_holding_iff_ratio_stationary` | ON CHAIN | C6 (v) at a place; the finding of 7.8 |
| `same_holding_on_connected_iff` | ON CHAIN | C6 (v) on a connected open set |
| `mode_ratio_same_iff` | ON CHAIN | C6 (vii) |
| `ratio_invariant`, `ratios_at_any_units`, `ratio_partner`, `ratios_force_iff_constant`, `no_ratio_forces_unit`; `reaches_underived`, `derivation_terminates`, `no_reachable_underived_infinite_chain`, `units_underived`, `unit_derivation_ends_at_anchor`, `dimensional_derivation_has_anchor`, `distinguishing_input_is_observation`; `unique_units`, `classify`, `scale_orbit`, `fixed_action_speed_orbit`, `fundamental_of_rescaling`, `calibrated_units`, `indexed_vibration`, `indexed_registration`; `speed_coordinate`, `zero_in_frame`, `rescale_reading`, `finite_energy_domain`, `finite_speed_supremum`, `energy_tendsto_at_edge`; `dispersion_dilate`, `separate_forms_any_speed`, `move_logs_agrees`, `dilate_onFile`, `dilate_readings`, `onFile_any_tagged_size`, `speed_not_forced`, `onFile_no_tagged_pair`, `moving_family`, `update_keeps_step`, `tagged_pair_iff`, `one_speed_product_iff`, `whole_equation_forces` (39) | ON CHAIN | each named in a claim C1 to C7 |
| `forms_at_units`, `pair_bounds`, `replace_anchor` (3) | STEP | inside `ratios_at_any_units`, `tagged_pair_iff`'s use with bounds, and `fundamental_of_rescaling`'s Independent part |
| `no_underived_infinite_chain` (of `no_reachable_underived_infinite_chain`); `three_anchors` (of `unique_units`); `three_fundamental`, `registered_three_fundamental`, `without_action`, `without_speed`, `without_vibration` (of `fundamental_of_rescaling` on the classes closed by `ratios_at_any_units` and `registered_at_units`); `units_from_vibration` (of `unique_units`, `calibrated_units`, `speed_coordinate`); `unit_orbit` (of `scale_orbit` with `rescale_reading`); `line_and_circle_inverses` (of `tagged_pair_iff` with each Form's factor); `ledger_cannot_force_speed` (of `speed_not_forced`: its partner breaks the common speed) (11) | DUPLICATE | the general carrier named in brackets; by reading, for the minimum-chain audit to confirm |
| `pde_conjunct_idle` (U-3), `ceiling_excludes_two_not_forces`, `double_speed_partner`, `speed_allowed_not_forced`, `separate_forms_not_forced`, `moving_two_speeds`, `pair_tests`, `all_times_countermodels` (8) | SPECIFIC | each cited only as an instance of the general statement named on the page (7.4); U-3 is the general form owed for the first |
| `millikan_training`, `millikan_action` (`lib-anchors`' AN-1 test), `photon_group_speed`, `photon_endpoint`, `whole_speed_in_units` (SPEED-2's own claims; cited for the relabel only) (5) | UNUSED on this page | |

Numbers: U-1R 10 (ON CHAIN 8, STEP 2); the called libraries 66 (ON CHAIN 39, STEP 3, DUPLICATE 11, SPECIFIC 8, UNUSED 5); definitions not audited (`World.atUnits`, `Ratio.number`, `ClockEnergy`).

## Candidate insights

1. **The ratio of a wave's least step in place to its least step in time is its own speed.** On each internal space, the energy floors stand in the ratio d_a and one-direction waves have least steps in exactly that ratio (DERIVE-ISPEED R4 (i), (ii): DERIVED with carrier); on M3,1, putting t = 0 and then x = 0 into `ms26` gives the floors (1 − η_max)s·C/cap for a pure-space step and (1 − η_max)s/cap for a pure-time step, in the ratio C (a substitution on MIN-1's premises, not written on the page). Status: candidate (its M3,1 half). It bears on wave 2's candidate (register R058, HIST-DIFF: velocity as the least step in place over the least step in time) and on this page's "unit or floor" row: C, the unit of speed, would be the ratio of Granularity's least-step floors on M3,1, and L0/T0 = C the same statement if the unit vibration is the floor. Rows: `OPEN_PROOFS.json` row 14 (unit or floor); R058.
2. **ONE-RATE is a property of the Geometry, not of the conservation laws or of Granularity.** A3 with the standing-wave axiom leaves it open (Granularity fixes E/ω, not E); on OWN-1's premises it comes down to row X-m, which Forms' constants depend on the place. Status: candidate (DERIVE-UNITS-A2 H4 on EXT-CLOCK, UNTRACED). Settling X-m would settle rows 7 and 16 and part of the published findings R1, R1b.
3. **A missing step published in two places.** P3 for every make (Document 6, 3.1 (ii)) and P5 (Document 11, twenty-one printed places) are one premise, ONE-RATE. Status: DERIVED (DERIVE-UNITS-A2 K-6, K-8, checked by CHECK-PUBLISHED-F1-F2). Row 7.
4. **NO-COLL, a property needed of the Collapse.** The clock form of ONE-RATE, and d_O from the energy and period channels, need that no collapse changes the whole numbers of the modes between two readings. Status: candidate (a HYPOTHESIS here; for `LEDGER_COLLAPSE`). Row 2 (its (e)) and row 7.
5. **One answer of the author would settle three rows:** the reading of "past and future" (R060) decides the physics of the least steps (row 6), part of "unit or floor" (row 14), and `object-granularity`'s OGR39. Status: HINT needed; told, not asked (DERIVE-ISPEED 6.1).
6. **U-3 may be ONE-LINE** under the minimum-chain audit (a simplification with the hypothesis on `lap`, then `one_speed_product_iff`). Status: candidate. Row 1.

## Checks

- `tools\build.py`: 98 declarations resolved, every one cited on the page; the particle-reconstruction copies compared with the patterns root (one known difference, `Pairing.lean`, NOTE). `reviews\CHECKS_build.txt`.
- `tools\check.py`: **PROBLEMS 0** (539 public Lean links to 84 declarations checked against the public clones; 52 working-copy links to 18 files; 0 placeholders; ids unique; E1 to E5 with their five parts; a hypotheses table in each of 3.1 to 3.8; no message number; the brief's words). `reviews\CHECKS_check.txt`.
- `tools\check_quotes.py`: 34 quotations of the author found in his archives; 13 file quotations found in their files (the earlier page, Documents 6 and 11, SA-4's source, CHECK-COSMO-CLOSURE, the internal-wave-speed README, THEORY_COMMON); NOT FOUND 0. `reviews\CHECKS_quotes.txt`.
- `check_words.py`: 0 in our own sentences, 0 in Lean names, 0 in the author's quoted words. `reviews\CHECKS_words.txt`.
- `check_numbers.py`: APPROX 2, both negated ("no approximation"); CHOICE 21, each read: "three objects" (a name), "two places", "two makes" (what a ratio needs, inside a statement for every pair), "one place" (a pointwise statement at any place; SR-1's meeting at one place), "one metric" (general relativity's premise, stated as it holds it), "one particle", "one observer's rulers" (MIN-1's statement for any particle on one observer's class: a conversion to one observer's units), "one value of L" (the vibration picks exactly one: a number the mathematics produces), "Two observers" (a figure's chosen case, marked), "one rate" (the name ONE-RATE), "Twenty-one printed places" (a count of places in a finding), "one rest amount" (Document 6's carrier's hypothesis); VALUE 11: h's SI value (DEFINITION), the version label v0.4, and the Millikan route values in 7.5 (`lib-anchors`' values, listed at full precision). None load bearing on a chosen case. `reviews\CHECKS_numbers.txt`.
- `check_local_links.py`: 110 local links, 548 web links, 0 problems. `reviews\CHECKS_links.txt`.
- `check_L.py`: 3 mentions of L as a region, each beside "there is no difference between inside and outside L"; the others are L as the unit of length (the SPEC's symbol) and Lean's →L. `reviews\CHECKS_L.md`.
- Render: 14 blocks in light and 14 in dark with headless Edge (`renders\`, `reviews\CHECKS_render.txt`, 28 of 28 written). Looked at: figures 1 and 3 (light), 2 (both; its time-unit label moved off its line after the first look), 4 and 5 (dark), the top block (light), the block on established physics (light), 3.6 (dark). The animations' first frame shows the unscaled state; with reduced motion they stand still.
- Every statement against its carrier: the claim box and 3.1 to 3.8 read against the Lean statements printed in Appendix C (dumped and read whole) and the derivations named; differences listed above.

## For Codex

None (clock rates and GR3 are Claude's; U-3 is pure mathematics and goes to the batch of open proofs with its card).

## For the author

The units page is rebuilt in the new form as a first pass. It says what the files carry today: no set of comparisons says what small is; Planck's action, C and one registered vibration fix every unit, each needed and none following from the others, and the input that fixes a size is an observation; a time is the distance covered at C; every speed is a number between stopped and C. New since the earlier page: each observer's units are its own and convert by f, γ and the bridge; every make of clock obeys a clock step of its own, and whether two makes keep one rate between two places is decided by the integral of the difference of their holding forces, which the conservation laws with the standing-wave axiom neither give nor exclude (your words of 25 November are set out under both readings on file, with the one alarm under the second). On the internal spaces the ratio of the least steps is each Form's own speed, and nothing on file makes it C. Two published sentences (Document 6, 3.1 (ii); Document 11's P5) carry that one-rate premise and are listed for your next version. No new question; A7 still waits in `lib-anchors`.

## Tokens

About 340 000 tokens in all, as best I can tell (most of it reading: the SPEC, DERIVE-UNITS-A2 whole, the placed Lean, the 98 Lean statements, DERIVE-ISPEED's results and cards, the model build's tools and parts, the earlier page, and the renders).
