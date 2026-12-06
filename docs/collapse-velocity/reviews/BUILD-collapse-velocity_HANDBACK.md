# BUILD-collapse-velocity · hand-back

**State:** DONE (first pass), Sunday 6 December 2026, started 07:24 PST, written 07:52 PST (by `date`). THEORY_COMMON read; GR_PROMPT.md read; PROOF_GATE read. The page `docs\collapse-velocity\collapse-velocity.html` is built from `parts\` by `tools\build.py`, in the article template's order (claim box C1 to C7; header; the block on established physics, E1 to E3; Sections 1 to 7; Appendices A to D; five pictures, three animated). It derives nothing new and proves nothing new; every result is cited from its carrier at the carrier's strength. `OPEN_PROOFS.json` written (18 rows). All checks clean (below); rendered in light and dark and looked at. No sub-agent was spawned; no file outside `docs\collapse-velocity\` was changed. NEXT: the independent review of the page (T8); then a1 (DERIVE-VEL, which is DT-16) and a2 (DERIVE-VEL-READ).

Paths below are under `TR\docs\collapse-velocity\` unless they start with a drive letter.

## The title, and why it is that strong

- H1: the author's index title, **Velocity**, with his index line word for word (4 December 2026): "Velocity is encoded when collapse happens over every space and time inside the causual boundary."
- Working title, the SPEC's F.1 word for word: *Velocity: the Collapse Acts on Every Body's Whole History at Once, Past and Future, Inside the Causal Boundary of the Frame of the Calculation; the Drawn History Carries Each Body's Velocity; Granularity's Filter Moves Every Body's Expected Velocity at Every Moment by Exactly −k(v_R − v̄); and Every Speed Is Read in the Unit C, Below C for Every Body with Rest Energy.* Why that strong: "at once, past and future" is COL-11's definition (`Event`, `shiftHistory`, registry 2.3) with the domain held by `object-collapse` 3.7; "carries" is the meaning of a whole-history option (DERIVE-MOM 3.5 (d)), not the stronger "carries from one collapse to the next, changed exactly by the rate of the move", which waits on V-1; "exactly −k(v_R − v̄)" is the verified M-2 core by substitution; "below C" is SR-1 with SpeedUnit. The conditions the title does not carry (FILTER-ODDS-G, HIST-OPTIONS, HIST-DIFF, ONE-T for C3; SR-1's premises and finite energy for "below C") are in claims C3 and C5 and in the state box.

## Each claim with its carriers

| Claim | Statement (short) | Carriers, with status |
|---|---|---|
| C1 | one event at T acts on every block and every moment of each history, one label; the accepted slice at t + d is a centre shift; domain 𝒟_P | `Event`, `shiftHistory` (DEFINITION, patterns root, not public); `accepted_successor` (PROVED, not public, no review); registry 2.3 (just is); `object-collapse` 3.7 for 𝒟_P; `own_length_surface_of_every_observer` (PROVED, REV-9/REV-10) for "inside" |
| C2 | v_a(o, t) = ∂_t x_a(o, t); the carried velocity is v_a(o*, t) | DEFINITION; DERIVE-MOM 3.5 (d) |
| C3 | E₁v_a(t) − E₀v_a(t) = −k(v_{a,R}(t) − v̄_a(t)) at every t, one k; any pass share: Cov₀(v_a(t), g)/E₀[g] | `mean_after_zero_one_reweight` (M-2 core, VERIFIED, not reviewed) with X = v_a(·, t); `filtered_mean` (PROVED, not public); `deriv_mean_after_zero_one_reweight` (M-5 core, VERIFIED); DERIVE-MOM 3.2, 3.5 checked by CHECK-MOM; on HIST-OPTIONS, FILTER-ODDS-G (UNTRACED), HIST-DIFF, ONE-T |
| C4 | the telescoping identity (Lean to come); with CENTRED the expected change per event (to come); the condition for −a not yet understood | SPEC 3.4; V-1 to come; Document 6 3.5 (ii) and `force_on_every_carrier` (PROVED, REV-13) for the target |
| C5 | b = V/C; finite H ⟺ |V/C| < 1; C the least upper bound; H unbounded at the edge, on SR-1's premises | `speed_coordinate`, `zero_in_frame`, `finite_energy_domain`, `finite_speed_supremum`, `energy_tendsto_at_edge` (PROVED, public in particle-reconstruction-lean-proofs, no review); SR-1's `coeff_eq_gam`, `no_negative_kappa_line`, `galilean_excluded`, `compose_inside`, `gam_compose`, `moving_clock`, `energy_function` (PROVED, public, no review on file); the join a substitution (V-2: a2) |
| C6 | f/γ, amounts γ times, rulers γ along u; from rest |v_Q|² = C²(1 − Γ⁻²) on the work step with SR-1's energy factor; f/γ = 1/γ where the integral of f · dr is zero | `moving_observer_reads` (PROVED, review pending; CS-P11 IMPORT, reduced); `bridge_between_two_places`, `bridge_between_two_places_at_rest` (PROVED, REV-9/REV-10); BRIDGE_PROOF C1, C6 |
| C7 | each observer's own boundary; A's time without bound at Z; energy the same through Z on HC, HP; imaginary against A's scales past Z, real for the free observers; sum with signs on HC, HP, HZ | `own_length_surface_of_every_observer`; Document 11 / BEYOND_GENERAL T1.3, T3.1 to T3.5; `time_without_bound_before`, `signed_crossings`, `rate_sign` (PROVED, REV-14), `energy_factor_constant_straightest` (PROVED, REV-15) |

## Where the page says less than a carrier, or differs from the SPEC (rule 9: said here in so many words)

There is no place where the page writes a result weaker than its carrier. Differences from the SPEC's wording, each with its reason:

1. **The passage (SPEC 2.7, 3.7: "B passes A's boundary at no finite moment of A").** The page writes "B reaches Z, the set where the clock rate is zero, at a finite time of its own while A's time along its path has no bound", which is BEYOND_GENERAL T1.3 exactly (its carrier is about Z), and states separately that each observer's causal boundary is its own surface. Reason: the standing words never place the causal boundary where a clock rate reaches zero; the carrier says that for A at infinite distance, in the round class, A's own surface lies only where f² ≤ 0, on Z exactly when no amount lies outside it (SPECIFIC there). Same strength as the carrier; the SPEC's shorter sentence would have merged two surfaces.
2. **T3.4's hypotheses.** The SPEC lists HC and HP; the carrier (BEYOND_GENERAL T3.4) has HC, HP and HZ. The page names all three.
3. **Light (SPEC a4: "no observer moves with light, OWN_BOUNDARY item 6").** Item 6 of `doc8\derive\OWN_BOUNDARY.md`, as read, is "Light and the chain" (readings multiply link by link); the page states that, not the SPEC's summary, which I did not find in item 6's text.
4. **Document 11's Lean is public now.** The SPEC calls Beyond's T3.1 to T3.4 "not public"; `Proofs/General/Beyond.lean` is in the public clone (lean-proofs a58d2f8) with REV-14 and REV-15. Linked as PROVED.
5. **SpeedUnit links.** `SpeedUnit.lean` is linked to the public repository particle-reconstruction-lean-proofs (0de9212); the build checks it is the same file as the patterns root's. The brief's link rule names lean-proofs; this is another public repository of the author's. For the project manager: keep, or print these as code.
6. **3.4 (i).** The SPEC marks it "to derive"; the page writes the identity as mathematics (a telescoping sum and the derivative of a finite sum, both by the definition of δ) with its Lean to come. No claim beyond the SPEC's own statement.
7. **Added, not in the SPEC:** HIST-DIFF read against the grain (premise table and OPEN_PROOFS row 11), a listed question, no claim; and the author's hint of 4 December 2026 (archive msg_1370: "One final hint. It talks about how velocity is encoded ...") in 7.8 item 7, no calculation.

## Owed items, with holders

- a1 DERIVE-VEL (= DT-16 = `force-gravity-overlap` b2): 3.4 (ii) and (iii); then CHECK-VEL. Holder: this document (one derivation with DT-16).
- a2 DERIVE-VEL-READ: whether V-2 and V-3 are substitutions; whether SR-1 replaces CS-P11 inside `moving_observer_reads`. Holder: this document.
- V-1 (i): freeze now; patterns root's Lean writer, after its current writer.
- Momentum's physics statements M-2 and M-5: `momentum`'s Lean writer.
- Reviews (a6): `moving_observer_reads`, `filtered_mean` (with `momentum` a4), `accepted_successor`; also SR-1, SpeedCeiling, SpeedUnit have no review on file.
- M-12 (what a collapse sets for the next event), M-6 (offset to acceleration), COL-10/TM-3 (whose time t): `object-collapse`.
- The least step per internal space: `units-distance-velocity` a3 (queue U1); `collapse-minimum-step` (no SPEC yet) for the phase bound and `readInside_motion`.
- The domain's edge (d2): the cosmology documents; held by `object-collapse` 3.7.
- HC, HP past Z (NU-8): `gr-doc11-beyond`.
- a7: CB-5, CB-6 not cited; listed for the Part I edition.

## Every premise the page uses, labelled (the brief's open-proofs labels), and whether the Granularity or the Collapse could carry it

| Premise | Label | Granularity or the Collapse? |
|---|---|---|
| Registry 2.3: the Collapse happens at all times, carries motion | JUST IS (registry 2.3) | the Collapse itself |
| ALL-TIMES / HIST-OPTIONS (the formal reading of 2.3) | DERIVABLE (a formal reading owed) | the Collapse (options from Granularity, GRN-OPT) |
| PAP1-21, the centre shift form | DERIVABLE candidate (UNTRACED) | the Collapse |
| 𝒟_P and its edge | DERIVABLE (edge with cosmology OBSERVATION anchors) | the Collapse (COL-3) with the Geometry's f · dr |
| FILTER-ODDS-G | DERIVABLE (partly on file) | Granularity (pass share) and the Collapse (odds) |
| REGION-ACTION, three chance premises (under the filtered odds) | JUST IS candidate if the Geometry does not give it | the Collapse's odds with the Geometry's volume |
| CENTRED (M-12) | DERIVABLE candidate, else JUST IS candidate | the Collapse (what an event sets for the next) |
| ONE-T (COL-10, TM-3) | OBSERVATION decides (clocked onsets at separated sites) | the Collapse (the at-once moment) |
| HIST-DIFF | DERIVABLE candidate | **Granularity could carry it**: every quantity is resolved only to the grain and each Collapse step has a least length (registry 2.2); velocity as a derivative or as a ratio over the least step is not on file |
| A3.2 (readings belong to the observer) | JUST IS (axiom A3) | neither (the Geometry's clock rate) |
| A3-M, Π = Σ𝓔v/C² | DERIVABLE candidate (gap D-2) | the Collapse and Granularity (momentum is derived from them; this definition is not yet traced) |
| SR-1: A3-E, A3-P at one place | JUST IS (axiom A3) | the Collapse obeys conservation (registry 2.1) |
| SR-1: the anchor (every uniformly moving frame is valid) | JUST IS candidate (the author's anchor; its split UNTRACED) | not on file |
| SR-1: S-H, S-I | JUST IS (readings of registry 1.0, unconfirmed) | the Geometry (M3,1) |
| SR-1: REG, O-MERGE, O-MOTION | OBSERVATION | — |
| κ = 1/C² | JUST IS (registry 3.2) | an anchor |
| CS-P11, special relativity at a place (`moving_observer_reads`, BRIDGE C1, `read_speed`) | IMPORT, reduced by SR-1 | not on file (a2) |
| The work step | DERIVABLE (derived for every part still; at every moment STUB-AT-ONCE) | the Geometry's f · dr |
| Premise 4 / own units for the bridge's rulers | HINT / DEFINITION | the Geometry |
| HC, HP, HZ | DERIVABLE candidate, else OBSERVATION | not on file (the Geometry past Z) |
| A3.4 | JUST IS (axiom A3) | the Collapse acts at once (Document 5) |
| A body let go on a platform accelerates | OBSERVATION | the constraint on the Collapse's odds |
| Which history is drawn | out of scope (registry 2.1) | the Collapse's own workings |

Unreviewed laws or imports a result rests on: CS-P11 (IMPORT, reduced) in 3.6 and in the instances of 3.5. Everything else is an axiom, a registry entry, an observation or a named UNTRACED hypothesis.

## Checks

- `tools\check.py`: **PROBLEMS 0** (155 public Lean links to 25 declarations checked against the public clones; 28 working-copy links; 0 placeholders; 141 ids unique; E1 to E3 with their five parts; a hypotheses table in each of 3.1 to 3.7; no message number). `reviews\CHECKS_check.txt`.
- `tools\check_quotes.py`: 23 quotations of the author found in his archives, 6 file quotations found; NOT FOUND 0. `reviews\CHECKS_quotes.txt`.
- `check_words.py`: 0 in our own sentences (one Lean name holds a listed word). `reviews\CHECKS_words.txt`.
- `check_numbers.py`: APPROX 2, both negated ("no approximation"); CHOICE 34, each read: "one named observer's units" (allowed), "at one place" (SR-1's meeting at one place, any place), "between two observers" (any two), "one free body" (B24 as on file), "two bodies" (CHECK-MOM's failure already at N = 2), picture captions of chosen cases, titles; VALUE 8: the index n = 1, …, N, ΣP_n = 1, and the author's numbers inside the THOUGHT EXPERIMENT box of 7.3 (the tool does not recognise the box's class). None load bearing. `reviews\CHECKS_numbers.txt`.
- `check_local_links.py`: 82 local links, 171 web links, 0 problems. `reviews\CHECKS_links.txt`.
- `check_L.py`: 3 mentions of L as a region, each beside "there is no difference between inside and outside L"; the rest are Lean's →L. `reviews\CHECKS_L.md`.
- Render: 14 blocks in light and 14 in dark with headless Edge (`renders\`, `reviews\CHECKS_render.txt`); looked at the top and Section 5 (light), 3.4 (dark), and each figure in at least one theme, figures 1, 4 and 5 again after their label overlaps were fixed (figure 1 dark, 4 light, 5 dark). The animations' first frame shows the drawn histories; with reduced motion both states show.
- Every statement against its carrier: read for C1 to C7 against the Lean statements printed in Appendix C and the derivations named; differences listed above.

## For Codex (THEORY_COMMON 8; not done here)

- V-1 (i)'s pure-mathematics core: for x : ι → Ω → ℝ → V differentiable at t and any sequence of drawn options, deriv of x a (o N) at t = deriv of x a (o 0) at t + Σ_{n<N} deriv of (x a (o (n+1)) − x a (o n)) at t. Inputs and test as in Appendix D. Freeze first.
- The observations of E1 and E2, each read at its source with every printed digit and its uncertainty (rule 11): trapped-ion centre velocities before and after overlap events; speed and clock-rate ratio of a body on platforms at two heights.

## For the author

The velocity page is up as a first pass. It says what the files already carry: one collapse acts on every moment of a body's whole history at once; the velocity is part of that history; Granularity's filter changes every body's expected velocity at every moment by an exact amount with no force; every speed is a number between stopped and C; and every velocity is one observer's reading. The one open step is how a collapse moves the history it hands to the next collapse, and whether that gives the fall of a body let go on a platform: it is stated exactly as a target (3.4), with your example of 13 November kept as a roadmap and neither of its two readings chosen. One new candidate insight for the batch of open proofs: the velocity is written as a derivative in time, but Granularity resolves every quantity only to the grain, so velocity may be the least step in place over the least step in time (OPEN_PROOFS row 11). No new question.

## Tokens

About 380 000 tokens in all, as best I can tell (most of it reading: the SPEC, the momentum derivation, the Collapse object, the registry, SR-1, SpeedUnit, Document 11's derivation, the model build's tools, and the renders).
