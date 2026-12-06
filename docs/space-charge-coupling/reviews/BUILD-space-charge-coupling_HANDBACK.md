# BUILD-space-charge-coupling · hand-back (wave 3, Part III)

**State: DONE, first pass.** Sunday 6 December 2026, 11:27 to 12:02 PST (times by `date`; the 2026 Laptop). Brief: `specs\BUILD_WAVE_1_MESSAGE.md` whole with `specs\BUILD_COMMON_v2.md`. GR_PROMPT.md read (section 4: A3.1 to A3.4; the page touches A3.1, A3.2, A3.4, law (T) through totals and Part I's account of gravity). THEORY_COMMON read; PROOF_GATE's tests read; THEORY_STEP_BRIEFS T7 and its standing additions; SERIES_WAVE_1's standing additions (no sub-agents: none spawned). Written, all in `docs\space-charge-coupling\`: the page `space-charge-coupling.html`; `parts\` (p00 to p12, five drawn SVG figures); `tools\` (make_figs.py, make_open_proofs.py, build.py, check.py, render.py, pagetext.py, readme.txt); `OPEN_PROOFS.json` (25 rows); `OBJECT_PROPERTIES.json` (18 rows); this file and `reviews\BUILD-space-charge-coupling_work\` (CHECKS_*.txt, renders). No SPEC, derivation, other document, FROZEN file, Lean root, HANDOFF or FOR_CHRIS edited; no `lake`; nothing in `patterns`, `patterns_codex` or `gemini` written; no push. NEXT: the wave pass (merge the open proofs, the object properties and the candidate insights); then the review of this page (T8).

## The title, and why it is that strong

"The Charge-Coupling Space (K_E): For Every Interaction of Its Family U = J_QΩ the Receiver Turns the Electric Wave Without Changing Its Charge, Every Energy Is Added In Once and Only the Controller's Work Changes the Amount, and Zero Charge Meets No Force and No Setting; on the Selected Member Each Nonzero Charge Meets Every Receiver Force in [−|B|η, |B|η]; With No Derivative in the Centre, the Space Alone Carries Neither the Bending of Charged Tracks Nor a Neutral Whole's Polarizability; One Unit s = ħ by the Axiom; Its Closing and Its Five Constants Are Not Yet Fixed"

- **Stronger than the SPEC's working title** ("On Its Selected Form ..."): card e1 is already drafted in Lean and checked (`docs\general-batch-4\codex_draft\GeneralBatch4.lean`: `uniform_turning_receiver`, `uniform_turning_receiver_rates`, `uniform_turning_receiver_readings`; CHECK-DRAFT-GENERAL-BATCH-4 AGREE or AGREE AFTER CORRECTION; FIX-DRAFTS-7 applied, statements unchanged). So the family clauses are carried at "proved in scratch, not frozen", and the page says that status at every place it uses them. The SPEC (3.5 to 3.9, G6, SC1 to SC6) already names the draft; nothing new is derived.
- "turns ... without changing its charge": e1 (i); "added in once ... only the controller's work": e1 (iii) with A3.1; "zero charge meets no force and no setting": readings (iv); "each nonzero charge meets every force in [−|B|η, |B|η]": `receiver_force_image` (selected member); "no derivative in the centre": readings (v) / `receiver_centre_fixed_controls`; "carries neither": those zeros against OC-32 and α_n, the identification being UNTRACED and made by no document; s = ħ: K-E.3 on the axiom with AN-1; "not yet fixed": K-E.1 and the Pilot's partner theorems.
- "Each Nonzero Charge" replaces the SPEC's "One Nonzero Charge" (the number check flagged it; the statement is for every fixed charge).

## Each claim with its carriers (the claim box's ten items)

| Item | Carrier(s) | Status |
|---|---|---|
| 1 Form, wave law, spectrum, profiles (3.1, 3.2) | `ec_receiver_euler` (instance of `euler_periodic`), `periodic_spectrum`, `profile_overlap`, `profile_normalization`, `profiles_orthogonal`; the still points at `object-geometry` c6 | PROVED (patterns root); c6 proved in scratch |
| 2 Kept, power, work (3.5, 3.6) | `uniform_turning_receiver` (i) to (iii), `uniform_turning_receiver_rates`; `receiver_power` (one mode each, EQP4); `canonical_mode_rate`, `share_persistence` | scratch, checked; PROVED for the selected member |
| 3 Force interval, linearity, shares, joint reversal (3.7) | `receiver_force_image`; readings (vi), (vi′); `joint_reversal_family_iff`, `joint_reversal_fails_in_family` | PROVED; scratch |
| 4 Zero charge; stationary second derivative (3.8) | readings (iv); `uniform_turning_receiver` (iv); `neutral_controller_zero`; `stationary_receiver` (branch as data); RA-3 `stationary_odd`, `stationary_interaction_even` | scratch; PROVED; frozen at force-electrostatic-overlap |
| 5 No centre derivative; supplied Ω₀ (3.9) | `receiver_centre_fixed_controls`; readings (v); `separation_reciprocal` | PROVED as mathematics; its physics EQP4 UNTRACED |
| 6 CC1 to CC4; the alarm; route F6a (3.4, 3.15) | DEF E-1; OC-32; α_n (S017EPL through pattern-charge-coupling, IMPORT); DERIVE-OVERLAP OV-0, OV-3, OV-6, OV-7 and LF-7, LF-8 (checked and fixed) | DEFINITION; OBSERVED; DERIVED (checked) |
| 7 s = ħ; every action; no least action (3.11) | AXW, AN-1, K-E.3, K-E.6; `chart_return_iff`; `local_on_complete` | AXIOM with anchor; PROVED |
| 8 Clock (3.12) | `object-geometry` c1 (ii) `modal_totals_kept` | proved in scratch at its holder |
| 9 Constants (3.13) | `Pilot.Unfixed.Constants.*`, `Pilot.Fixes.Constants.*_by_candidates`, `Pilot.Needed.Constants.cE_*`, `ec_regraduation`, `ec_design_det`/`rank` | PROVED (matrix printed, e4 owed) |
| 10 Owed | e2, e3, e4, e5; e1's freeze | to come |

Gravity (3.14) carries A3.1 (`complete_amount`, public), A3.2, the family's zero, `separate_ledgers`, `conserved_iff_clock_curvature_totals` (public) and DERIVE-OVERLAP OV-5 (3), (5), (6). Public links verified at gr-site-v2.26.0: `complete_amount`, `conserved_iff_clock_curvature_totals`, `delayed_law_breaks_energy`.

## Where the page says less than its carrier

One place: the SPEC's 3.5 lists "spectator A_E = 1" (from the COL block); I did not read its source line in this run, so the page does not carry it. Everything else is at the carrier's strength (DO-11's ratios are displayed at 4 significant digits as SOURCE-DO11 displays them, with the 20-digit exponents from its rows.json and a sentence saying so). Two places say more than the SPEC, each at its carrier: the family clauses (scratch), and the joint reversal at its corrected exact form.

## Owed items, each with its holder

e1 freeze, placement, review (this document; T1/T2 first); e1 on an interval of time (SC3) and e1 with summable modes (new, see insights); e2, e3, e4 (this document; Codex's per the division); e5 (after `build-particle-overview` c2); a2 (the gate review of the patterns-root Lean and the re-audit of the five repair-round statements); a7 (physics derivations); the K_E instance of `inertia_modal_identification_goal_closed`; `object-geometry` c6 and c1 (their freezes); E-3 (`force-electrostatic-overlap`); route F6a's datum, R104/R101 (`geometry-where-when-what` and the Geometry); R105; CC3/CC4/CC2 (n6, n5, n3); the admission (R045, `object-granularity` c6); R001 (d1's part); OV-DEF (R107); DO-10 (an observation).

## Checks

- `tools\check.py`: **PROBLEMS 0** (26 working-copy links, 3 public links, 37 Appendix D statements equal to their files, 24 quotations of the author found in his archives, the approved summary word for word with only L1's sentence left out, 144 patterns-root citations at their lines in 17 files; public copies in particle-reconstruction-lean-proofs v1.2.0: 12 files byte-identical, Receivers.lean and Variation.lean differ, the up file and HistTest.lean absent; reported).
- `check_words.py`: 5 hits, each read: all inside the approved prose of 1.1 ("counted once") or the listed quotations of 7.6 (L5, L8). None in our own sentences.
- `check_numbers.py`: APPROX 0, CHOICE 20, VALUE 19, each read: CHOICE are the Form's structure words (one real value per point, the three objects, one receiver amount, one clock for all readings, the three charge signs drawn); VALUE are DO-11's observed values (from the source, full digits where the source carries them) and the figure's n = 2 and the variation's t = 0. Five "one nonzero charge / at one place" hits were rephrased to "each".
- `check_local_links.py`: 92 local, 6 web, 0 problems. `check_L.py`: 2 REGION mentions, both the no-difference sentence; 0 not near it.
- Rendered in light and dark (headless Edge, 28 screenshots in `renders\`) and looked at: the five figures, the claim box, E1 to E4, Section 5's tables, 3.15. Two layout faults found and fixed (Figure 1's text overlap; Figure 3's title in capitals turned η into H).

## The audit of the page's own Lean (by reading; no build)

Held here (SPEC's list), one verdict each:

| Verdict | Statements |
|---|---|
| ON CHAIN (12 names + 15 partner theorems = 27) | `receiver_force_image`, `receiver_centre_fixed_controls`, `stationary_receiver`, `ec_force_derivative`, `ec_regraduation`, `canonical_mode_rate`, `share_persistence`; scratch: `uniform_turning_receiver`, `uniform_turning_receiver_rates`, `uniform_turning_receiver_readings`, `joint_reversal_family_iff`, `joint_reversal_fails_in_family`; the Pilot's `Unfixed.*` (5), `Fixes.*_by_candidates` (5), `Needed.cE_*` (5), each an instance of the register's `fits_shift`, `coord_fixed_of_combination`, `row_needed` |
| STEP (4 + 8 scratch helpers = 12) | `charge_derivative`, `phase_gradient`, `ec_joint_unit_circle` (the dial; no claim needs it alone), `ecReceiverAction` (def); scratch: `free_solution`, `hasDerivAt_along`, `mode_turning`, `dz_eq`, `dl_eq`, `dz_ΩE`, `dz_Ω2`, `dz_even_iff_odd` |
| DUPLICATE (4 + 5 copies = 9) | `ec_receiver_euler` (one call of `euler_periodic`: keep as "Instance of"); `ec_zero_coupling` (= the up file's `neutral` and readings (iv)); `anti_share_force` (= `force_per_unit` at −J, and readings (vi)); `receiver_power_instance` (scratch; `receiver_power_full` carries it at the wider class); `Pilot.P.HistTest`'s RE, cE, κE, g, η (= `Pilot.P.Constants`', H7) |
| SPECIFIC (23) | `receiver_power` → e1 rates (`receiver_power_full`, K7b); `neutral_controller_zero` → e1 (iv); up `force_per_unit`, `force_split`, `signs`, `neutral`, `neutral_impulse`, `no_centre_force`, `centre_state_free`, `impulse_per_unit`, `impulse_split` → e1 (iv) to (vi) (the impulses: e1 (vi) integrated, not yet stated); `ec_three_phases` → `receiver_force_image`; `ecDesign`, `ec_design_det`, `ec_design_rank` → e4 (i); `E_VAR_phase`, `E_VAR_power` → e1 with summable modes (owed); `E_VAR_modeeq` → e2 (i); `E_EXT_witness` → the preimage of each force value for every member (not stated); `E_IMAGE_energies` → `receiver_force_image` with `standing_energy`; scratch `eqp4_member`, `two_members_test`, `receiver_power_full` (named tests/instances) |
| UNUSED (7) | the pulse: `ec_pulse_exists`, `ec_pulse_unique`, `ec_pulse_work`, `ec_pulse_work_identity`, up `pulse_work`, `pulse_endpoint`; scratch `joint_reversal_toy`; (toys, d2) |

Not audited (not cited by the page; in the up file): `rotate_norm_sq`, `force_range`, `prepared_totals`, `equal_total_response`, `matched_reversals`, `source_coefficient`, `reflected_pulse`, `neutral_prepared_phase`, `unit_profile_energy`, `pulse_balance`, `neutral_from_rest`, `profile_receipt`, `thirds_impulse` (quark-up's). Note (N5 of FIX-DRAFTS-7): `uniform_turning_receiver`'s rate part repeats `uniform_turning_receiver_rates`' computation; one proof stands twice (G7).

## Candidate insights

1. **e1 should take countable, summable families of modes.** `E_VAR_phase` and `E_VAR_power` (repair round) carry the selected member with every electric mode and every summable receiver harmonic; e1 takes finitely many modes and one receiver amount, so e1 does not contain them (G6). Status: candidate (DERIVABLE). Settles OPEN_PROOFS row 3, and makes the two repair-round statements instances.
2. **One missing datum stands behind four items:** CC1b (n4), CC4 (n5, through parts' Ω_i), the gravity step 3.14 (vi) and n9 all wait on how a J_Q-reading coefficient changes with the other charges' places (the pairing's law of change, Ω₀, or a place-dependent K_E Form). Status: DERIVED as the stop (DERIVE-OVERLAP section 11 item 1; RETRIAGE-OVERLAP section 5). Settles rows 12, 13, 16, 20 (R104, R101) if derived.
3. **The receiver side of DO-11 is already met by every K_E route.** For every member F_z is first power in J_Q (readings (vi)), so any centre force built through K_E reading J_Q is first power in the receiver's charge, as DO-11 observes; only the source side waits on the law of change. Status: DERIVED (scratch) + OBSERVED. Bears on R003 E4-SELECT.
4. **A neutral whole's response may be a property of how the Collapse treats overlapped parts.** n5's route (parts with their own Ω_i give Σ J_iΩ_i ≠ 0 at zero total charge) needs the parts to keep separate turnings; whether overlapped wholes are tested one by one or as one assembled wave is R010 OPT-JOINT (FIBRE-ASSEMBLY). Status: candidate. Would bear on row 16 (CC4).
5. **Hamilton's equations (IMPORT) under every internal-space card.** e1 (and every receiver statement) rests on canonical evolution; central insight 4 derives momentum from the Collapse and Granularity's filter. Whether the evolution between collapses follows from them would move the IMPORT under every K_E row. Status: candidate (a premise that seems to come from the Collapse and Granularity).
6. **One parity class appears twice.** The members with Ω(·, λ) − Ω(0, λ) odd in z are exactly where the joint reversal holds (3.7) and are RA-3's hypothesis Ω(−z) = 2Ω(0) − Ω(z) (`stationary_odd`). Status: DERIVED (both carriers). One named class would serve both (R254 and e1 (vi′)).

## Premises, labelled as the brief asks (with Granularity and the Collapse)

| Premise | Label | Granularity or the Collapse? |
|---|---|---|
| A2, one space per attribute | JUST IS as the axiom has it (the author's assumption); the decision by OBSERVATION (3.15) | a pairing of the Geometry is the alternative |
| A3.1, A3.2, A3.4, A3 item 5 | JUST IS (axioms; registry 2.1 for the Collapse's totals) | the Collapse keeps the totals and acts at once |
| Standing-wave axiom; AN-1 (s = ħ) | JUST IS (registry) with OBSERVATION as anchor | Granularity's |
| EQP1 (clock), EQP2 (Form), EQP3 (profiles, dial), EQP4 (family), EQP5 (register) | DERIVABLE (owed: e5, the selector); which member OBSERVATION (DO-10) | Granularity's admission may select the Form |
| q = κ_QJ_Q; CC1 to CC4 | DEFINITION; the characteristics OBSERVATION | J_Q's whole steps are Granularity's |
| Hamilton's equations; stationary action | IMPORT | candidate: the Collapse and Granularity (insight 5) |
| λ as an external setting; the zeros as the whole's response | UNTRACED, made by no document | the force on a centre passes through the Collapse's offset |
| F1 (force = offset); EP-15 | DERIVABLE as mathematics (F-2 frozen); F1 HINT | the Collapse's odds |
| H-P (law (T)) | HINT | no |
| The Geometry may hold a pairing | HINT (the author's decision, 6 December) | the Geometry's |
| DERIVE-OVERLAP's REV, QUAD, LOCAL, CIRC, ONE-RATE, the odds' form | UNTRACED there | the odds' form is the Collapse's |
| M-3; F-3 (r⁻²) | UNTRACED; IMPORT | M-3: Granularity (consistent, not checked) |
| OC-32, OC-30, OC-8, AN-6, α_n, DO-11 | OBSERVATION (some through IMPORT reductions) | — |

## Rebuilds (addition 4)

The published summary (29 November) is the source of the approved prose: its opening copied word for word, L1's sentence left out by the standing exception (THEORY_COMMON §3; the author 6 December: "Agreed. We haven't determined the answer."). Where it says less than today's carriers: the conservation, power, zero-charge and centre statements are for the selected interaction only (today: the family, scratch); "the separation comparison Ω₀" as the one missing piece (today: one of three data of route F6a; and DO-11 observed); "no physical unit ... is supplied" (today s = ħ). Where it says more: none found. New listed sentence L9 (§2, "the two are linked only through the interaction energy U": the author has since allowed a pairing between spaces). All listed in the page's 7.6 for the next release; nothing published changes here.

## For the author

The charge-coupling space is now written up for every interaction of its kind, not just the one picked: the charge never changes, the energy adds up once, only the hand that sets the source changes the total, and a whole with no charge feels nothing. On its own the space still cannot bend a charged track or polarize a neutron. The one thing that would let it do both is a link between this space and another that reads the charge and changes with where the other charges are, which you have said the Geometry may hold; how that link changes with place is the one datum the mathematics now waits on. Nothing is asked.

## For Codex (division 4a; not general relativity, nothing against textbook physics)

e2 (i) to (iii), e3, e4 (i), (ii) from their cards after freeze; e1 on an interval of time (SC3); e1 with countable summable modes (insight 1).

## Tokens

About 230,000 tokens of context at the end (an estimate); about 700 KB read, most of it at the lines used (the SPEC whole; DERIVE-OVERLAP sections 0, 1, 9 to 11; NOTES-OVERLAP sections 1 to 4; RETRIAGE-OVERLAP and SOURCE-DO11 whole; the Lean statements cited; the check of the e1 draft by search).
