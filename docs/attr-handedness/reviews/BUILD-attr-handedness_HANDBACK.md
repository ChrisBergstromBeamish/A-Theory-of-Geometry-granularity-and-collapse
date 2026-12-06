# BUILD-attr-handedness · hand-back

**State:** DONE (first pass, a rebuild in the new form), Sunday 6 December 2026, started 12:07 PST, written 12:36 PST (by `date`). THEORY_COMMON read; GR_PROMPT.md read (the page uses a moving packet's clock rate, the change between observers at one event and A3 through SR-1); PROOF_GATE read; BUILD_WAVE_1_MESSAGE and BUILD_COMMON_v2 read whole. The page `docs\attr-handedness\attr-handedness.html` is built from `parts\` by `tools\build.py`, in the article template's order (claim box C1 to C8; header; the block on established physics, E1 to E4; Sections 1 to 7; Appendices A to D; five pictures, one animated). It derives nothing new and proves nothing new (the author's hold of 6 December 2026 on every proof is kept: no proof was written); every result is cited from its carrier at the carrier's strength. `OPEN_PROOFS.json` (24 rows) and `OBJECT_PROPERTIES.json` (22 rows) written. All checks clean; rendered in light and dark and looked at. No sub-agent spawned; no file outside `docs\attr-handedness\` changed (no SPEC, derivation, FROZEN file, Lean root, HANDOFF or FOR_CHRIS); no `lake`, no push. NEXT: the independent review of the page (T8); the batch freeze of C5a, C1, C2, C3 (with K2 as its (iii)), C5, C6, C8, C9 after every first pass; a second check of row 50's proof; the derivation a3 when the weak mechanism returns.

Paths below are under `TR\docs\attr-handedness\` unless they start with a drive letter or `..`.

## The title, and why it is that strong

- H1: the author's index line, **Handedness in the weak interaction**.
- Working title, the SPEC's F word for word: *Handedness Is the Spin's Projection on the Motion: Both Projections Lie in the One Spin Doublet and Reverse in a Mirror, So No Internal Space of Its Own Is Needed; for a Packet with Rest Energy the Change between Observers at the Same Place Leaves Exactly Two Boost Actions on the Doublet, One of Which Gives the Measured Electron Shares, (1 − v/C)/2 along the Motion and (1 + v/C)/2 against It, at Every Speed from One Sign.* Why that strong: "both projections in one doublet, reversed in a mirror" is C1 `handed_reading` (proved in scratch, AGREE); "no internal space of its own is needed" is that h is a function of existing readings, with the new-space test finding no separating pair (the November verdict, cited); "exactly two boost actions" is C3 (i) `two_boost_actions` (an equivalence), with the brackets FOLLOWING from the change of observer (DERIVE-HAND-C4 (5.5), (7c), checked, given M1); "the shares at every speed from one sign" is C5 `boosted_shares` (i) with `family_rigidity`, β = v/C FOLLOWING ((7g)). Nothing stronger is carried: the cards are proved in scratch, not frozen or placed; the converse of the change of frame rests on A-1e and L-1e; which action a decay's Collapse reads is not yet understood (ODD-SHARE). "The measured electron shares" names the reference curve P∥ = −v/C of beta polarimetry, not a measured value; no number is on the page.

## Each claim with its carriers

| Claim | Statement (short) | Carriers, with status |
|---|---|---|
| C1 | h = u†(p̂·σ)u = (2/Q)S·p̂ ∈ [−1, 1]; ±1 eigenvalues; both in the one doublet | `handed_reading` (PROVED IN SCRATCH, the draft of general-batch-3, AGREE); `doublet_vector_square` (public, review pending); `spin_projection` (HAND-1, not public) |
| C2 | h′ = (det R)h; no separating pair on file | `handed_reading`, `handed_orientations` (scratch); the lifts U ↦ Uw (the earlier page §10, derived there, recomputed by CHECK_wh1; no Lean); the standing-waves document's C8; the November verdict (three file quotations, checked) |
| C3 | one phase on every continuous clock, both directions; q = f/γ; f = 1 by the integral of f · dr | `one_phase_on_any_clock` (scratch, AGREE AFTER CORRECTION D11); `moving_observer_reads` (public, review pending); `clock_one_iff_fdr_integral_to_infinity_zero`, `same_clock_iff_fdr_integral_zero` (public, reviewed) |
| C4 | (a) row 50 in words; (b) every A ∈ SL(2,ℂ) a change (earned), the converse UNTRACED; (c) two boost actions; (d) L(p), W, composition; (e) overtaking; (f) mirror and antilinear exchange; (g) h = −ŝ·d̂ | `change_of_frame_every_direction` (FROZEN row 50, PROVED IN SCRATCH by PROVE-ROW-50, second check owed), `det_alongLine`, `addVel_line` (steps), `c4_hypotheses_met_every_kappa` (PLACED, not public), `row50_witness`, `rest_vel_iff_inside` (C4's check), `turn_angle_every_direction` (PROPOSAL, proved in scratch); DERIVE-HAND-C4 (5.1), (5.5), (7b) to (7g) with CHECK-DERIVE-HAND-C4; `two_boost_actions`, `exp_involution` (scratch); `K2_overtake_reverses` (the checker's, local scratch only); SR-1's `compose_inside`, `gam_compose`, `no_negative_kappa`, `galilean_excluded` (public, review not read) |
| C5 | ‖exp(sηN/2)u‖² = e^{sλη}‖u‖² for every bounded N; shares (1 + sλβ)/2; the family's rigidity; equal strengths force nothing; b_Wu = P∥ for every J ≥ 1 | `boosted_norm_eigen` (the checker's K1b, now in the draft, FIX-DRAFTS-6), `boost_norm`, `boosted_shares`, `family_rigidity`, `wu_from_polarization` (scratch); `boosted_norm_false_at_zero`, `boosted_norm_first_form_iff_unit` (the correction); `wu_abstract_multiplet` (GAP); the earlier page §11 with CHECK_wh1 (every export met); `odds_eq_share_of_physical_volume` (public; settled 2a) |
| C6 | decay = one whole or ≥ 2 apart; W = m + σb; contrast; one bin; odds on one wave; stability; curvature's part; s = −1 is m = ½, b = −β/2; ODD-SHARE not yet understood | `one_or_several` (patterns root); `mirror_form_general` (scratch); HAND-1 T4 `mirror_form`, `mirror_contrast`, `pure_helicity`, `odds_contrast`, `separation_share`, `separation_test` (not public); `split_share_curved` (collapse-decay's draft, AGREE); `odds_gt_flat_iff`, `curved_odds_strictMono` (public) |
| C7 | the characters of every product; the bins; the duplicate branch; the clocks; T-ACTION not yet understood | HAND-1 T1, T2 (not public), `one_clock` (not public); `time_lifts_general` (scratch); the HAND-1 review's verdicts on Ideas A, B, C |
| C8 | empty store: no moving packet; exact opposite share > 0; the neutrino's tag not yet understood | `boosted_shares` (iv) (scratch); the earlier page §12 (derived there); K2 for overtaking; C10 (waiting) |
| E1 to E4 | chirality as a structure of its own; one helicity at zero coupling; the hand put into a coupling; A2 in every direction | as C1, C2; C5 (iv); C5 (iii), C6, C7, DERIVE-HAND-C4 (7f); C4 with `same_clock_iff_fdr_integral_zero` and DERIVE-HAND-C4 Steps 0 and 6 |

## Where the page says less than a carrier, or differs from the SPEC (rule 9: in so many words)

No place where the page writes a result weaker than its carrier. Differences from the SPEC, each with its reason:

1. **P6 (3.4).** The SPEC labels the change of frame in every direction "IMPORT on the page", C4 waiting. Since the SPEC, DERIVE-HAND-C4 was written and checked and row 50 proved in scratch, so the page carries today's strength: FOLLOWS in the earned direction ("every composite is a change of observer", "every A ∈ SL(2,ℂ) is a change"), UNTRACED for the converse with A-1e and L-1e (the check's correction 3). β = v/C and det P = 1 move from IMPORT to FOLLOWS ((7g), (7b)). Stronger than the SPEC, at the carriers' strength.
2. **C5 (i).** Cited from `boosted_norm_eigen`, the checker's K1b added to the draft by FIX-DRAFTS-6 (same statement, linkable), with K1c (`boosted_norm_first_form_iff_unit`).
3. **C9 on the abstract multiplet** is a named GAP (`wu_abstract_multiplet`, `sorry`, used by no theorem) in FIX-DRAFTS-6; the page says so. The realization statement is proved.
4. **The antilinear exchange (3.4 (f))**, found by the C4 check, is on the page: the mirror is not the only exchange of the two actions; no preference either way.
5. **G8.** N = 9 general and 2 call chains, as the SPEC; W = 0 on the page; the draft's `wu_five` (J = 5) is a fixed number that waits for the author's yes by name (the check's H6). T = 0: the SPEC's toy calculation (F = 1/2, a₊ = a₋) is not on the page.
6. **`quarter_conjugation`** stays a step of the C6 instance (the check's H5), not replaced.
7. **Section 6** writes handedness in the definitions' form (the SPEC's a4: H1 to H4, each with its function), labelled as the specification's entry, for the author's yes or fix; the definitions file has no entry (row 14 "not here").
8. **E4** is a fourth entry on established physics (general relativity's A2), from the SPEC's "General relativity's premises" line and DERIVE-HAND-C4's rule-8 lines as narrowed by its check.
9. **Not carried today** (7.6 item 10): the earlier page's conditional pairing of the winding with the boost sign and its rotor asymmetry; no card of today carries them, and the SPEC names none. Listed for the next edition, not dropped in silence.
10. **The observation values** (Greenberg et al. and the rest) are not on the page: every number is a d4 worked example, and the electron's rest energy waits to be re-read at its source with its uncertainty.

## Owed items, with holders

- The batch freeze, placement and one review of C5a, C1, C2, C3 (+ K2 as (iii), the SPEC's H2), C5 (D1: (i) alone), C6, C8, C9 (D8): the project manager, after every first pass (the author's hold).
- Row 50's proof (PROVE-ROW-50): one independent check, then placement in the gemini root.
- The angle (2.4): freeze `turn_angle_every_direction` in the next round. Theorem 2 (f), the other order: a statement for the next round (register R280).
- C4-2 (`change_of_frame_SL2C`): the cover of SO(3) by SU(2) and the determinant of X ↦ AXA† first (mathematics).
- C9's identification (`wu_abstract_multiplet`): mathematics.
- C7: after D-3 is frozen (`collapse-decay`) and the derivation a3 (held here; waits with the weak mechanism, set aside by the author on 30 November and 6 December 2026). ODD-SHARE and T-ACTION: a3.
- C10: after `space-flavour` c5.
- The converse A-1e, L-1e (HAN15); S-I with E-R (GEO-T-3, the Geometry); A3-M (SR-1's D-2).
- The neutrino's tag: `attr-antiparticle` and the neutrino documents.
- Reviews of called Lean: `moving_observer_reads` (register R402), SR-1 and ODDS-1 (records not read here), `doublet_vector_square`, `one_clock`, the placed guard.
- One physics derivation per Lean proof (a7): after placement.
- The SPEC's a6: the established premises read at their sources (E1 to E3 name them, not re-read).

## The Lean audit (the statements this document holds; by reading, no build)

| Statement | Verdict | Note |
|---|---|---|
| `handed_reading` (C1), `one_phase_on_any_clock` (C2), `two_boost_actions` (C3), `exp_involution` (C5a), `boosted_shares` (C5), `boosted_norm_eigen` (C5 (i)), `family_rigidity` (C5 (ii)), `wu_from_polarization` (C9), `time_lifts_general` (C6), `mirror_form_general` (C8) | ON CHAIN (10) | each a claim's carrier |
| `K2_overtake_reverses` | ON CHAIN | C4 (e), C8, H4; to enter C3 as (iii); only in the check's local scratch today |
| `change_of_frame_every_direction` (row 50), `rest_vel_iff_inside`, `turn_angle_every_direction`, `c4_hypotheses_met_every_kappa` (the guard) | ON CHAIN (4) | C4 (a) |
| HAND-1: `spin_projection`, `sign_classification`, `duplicate_branch`, `helicity_bins`, `clock_rephase`, `accepted_rephase`, `accepted_successor`, `mirror_contrast`, `pure_helicity`, `odds_contrast`, `separation_share`, `separation_test` | ON CHAIN (12) | C1, C6, C7 |
| `addVel_line`, `det_alongLine`, `det_turnOf`, `addVel_inside_gam`, `turn_angle_hypotheses_met`, `product_action`, `cpt_test`, `quarter_conjugation`, `eigen_exp`; the draft's lemmas inside the cards (`bloch_eq` … `handed_core`, `generator_pairs` … `momentum_det`, `intensity_formula` … `response_rigidity`, `slotOp_relabel` … `expect_sum`: about 30) | STEP (9 named + about 30) | each used inside one proof; could be private |
| `boost_norm` | DUPLICATE | of `boosted_norm_eigen` (narrower class) |
| `boosted_shares` clauses (i), (ii) | DUPLICATE (parts) | of `boosted_norm_eigen` and `family_rigidity` (the check's D1) |
| `handed_orientations` | DUPLICATE | of `handed_reading` (ii) at det R = ±1 (C1's test) |
| `mirror_form` (HAND-1) | DUPLICATE | of C8 once placed (its Λ = {±1} instance) |
| `projected_event_clock` | DUPLICATE | of `Ownership.one_clock` (index Bool) |
| `c4_hypotheses_jointly_met` | DUPLICATE | the every-κ guard carries the non-emptiness at greater strength |
| `CheckC4.change_of_frame_every_direction` | DUPLICATE | contained in row 50 as frozen |
| `time_lifts`, `continued_step` | SPECIFIC (k = ±i) | general form C6 |
| `sketch_characters` | SPECIFIC | an instance of `sign_classification` |
| HAND-1 T3 (`listed_counts`, `all_counts`, `tag_counts`, `wider_counts`, `wider_tag_counts`, `zTau_tags`, `zTau_same_tags_as_pair`, `no_tag_gate`, `pair_and_muon`, `no_new_anti_separator`, `nonleptonic_controls`) | SPECIFIC (11) | a finite roster of observations; out with stubs (gate point 9); no general form owed |
| `row50_witness`, `turn_angle_witness` | SPECIFIC (2) | three distance coordinates (the allowed case); general forms: the two guards |
| the draft's tests (`exponential_tests`, `constant_clock`, `opposite_generator_test`, `collinear_test`, `negative_branch`, `quarter_lifts`, `continued_step_instance`, `two_bin_form`) | SPECIFIC (8) | substitutions into their cards |
| `wu_five` | SPECIFIC | J = 5; a worked example waiting for the author's yes |
| `boosted_norm_false_at_zero`, `boosted_norm_first_form_iff_unit` | UNUSED (2) | they prove a correction of the SPEC's first wording; no claim of physics needs them |
| `wu_abstract_multiplet` | open (GAP) | C9 on the abstract multiplet |

Numbers: ON CHAIN 27, STEP 9 named (+ about 30 inner lemmas), DUPLICATE 7, SPECIFIC 25, UNUSED 2, 1 open GAP.

## Every premise the page uses, labelled, and whether the Granularity or the Collapse could carry it

| Premise | Label | Granularity or the Collapse? |
|---|---|---|
| P4: the doublet, its rotation charge, its rest axes | DERIVABLE (the spin space's Form; held by `space-spin`) | **Granularity**: the occupied winding k = 1 is an admissible standing wave |
| P7: the centre's momentum | DERIVABLE | **the Collapse and Granularity**: momentum is derived from them by the author's standing word (central insight 4; `momentum` 3.5, on UNTRACED premises) |
| P13: the physical mirror's lift | DERIVABLE (the lifts on the earlier page; the identification UNTRACED) | **Granularity**: the lift must keep the admissible winding |
| The spin space's G2: the centre's proper-time action | DERIVABLE | candidate: **the Collapse at all times** sets the centre for t + 1 (registry 2.3) |
| SR1-LINE | DERIVABLE (FOLLOWS in SR-1 from axiom A3 on the anchor) | **the Collapse obeys conservation** (registry 2.1) at every meeting |
| S-I with E-R | DERIVABLE (the Geometry's GEO-T-3) | neither: the Geometry of M3,1 |
| A-2 | JUST IS (axiom (L), core) | neither |
| A-1e, L-1e | JUST IS candidate (readings of the core's (L)) | candidate: **the Collapse's least step** (registry 2.2) as the source of the ceiling; not checked |
| A3-M (κ > 0) | DERIVABLE (from A3; SR-1's D-2) | **the Collapse obeys conservation** |
| κ = 1/C² | JUST IS (registry 3.2) | — |
| SA-2 linearity | OBSERVATION (one everyday observation) with mathematics | neither |
| M1 | DERIVABLE (`space-spin`) | **Granularity** (the admissible doublet's action) |
| EN | DERIVABLE (FOLLOWS in SR-1 on A3.1, A3.4) | **the Collapse obeys conservation** |
| BRIDGE (the clock hypothesis inside it) | IMPORT-like HINT, on the law list | not on file |
| P15(b): what a transition samples | DERIVABLE candidate | **the Collapse** (what its odds read of the moving doublet) |
| P14(b): the cobalt channel; nuclear spins | DERIVABLE for the channel; IMPORT for the spins | **the Collapse** over every space (the decay's outcome) |
| P15(c): the electron's response used for a neutrino | DERIVABLE candidate | **the Collapse** (one reading for every whole) |
| The odds as shares of physical volume (2a) | DERIVABLE (settled), its chance premises UNTRACED; CHANCE-LOCAL a JUST IS candidate | **the Collapse** (its odds), with the Geometry's curvature |
| CONSERVATION (result 10, `separation_test`) | JUST IS (registry 2.1, axiom A3) | **the Collapse obeys conservation** |
| LEADING-CP, BIN-READ, SHARE | DERIVABLE candidates (UNTRACED) | **the Collapse** (odds), **Granularity** (the options in each bin) |
| EVENT, ARROW, JOINT-CLOCK | JUST IS candidates (registry 2.3: one label, at all times) | **the Collapse at all times** |
| SPECIES | DERIVABLE candidate (G4, HINT) | the Geometry (an imaginary distance) |
| KIN (P and T on spin and momentum) | IMPORT; P's action DERIVABLE (3.2), T's is T-ACTION | the Geometry; T through **the Collapse at all times** |
| Registered events, settings, tracks | OBSERVATION | — |
| Analysing powers, nuclear assignments, extracted values | IMPORT | — |
| The author's words | HINT | — |

Unreviewed laws or imports a result rests on: the converse of the change of frame (A-1e, L-1e) wherever a statement is about every observer at an event; A3-M; S-I with E-R; BRIDGE (DERIVE-HAND-C4 Step 6 only). No IMPORT carries a result. Law list on the page (7.4).

## Candidate insights

1. **One definition would settle three stops: what the Collapse at T sets at t + 1** (registry 2.3, "math: to define"; COL-17, M-12). T-ACTION, the arrow a of Idea A, and JOINT-CLOCK all ask how the internal branch is carried from one collapse to the next. Status: candidate. Rows: HAN20, HAN07 (its reading), HAN19 (ARROW).
2. **ODD-SHARE, P15(b) and W-4 are one missing step**: what a decay's Collapse reads of the moving doublet. One derivation (when the weak mechanism returns) settles C7 here, W-4 at `force-weak-overlap` and the hand and channel strengths at `particle-w`, `particle-z`. Status: candidate (set aside by the author). Rows: HAN18, HAN19; register R006.
3. **The ceiling in L-1e may come from the Collapse's least step** (registry 2.2: d = ‖x‖ + c|t|, in which a speed enters as a property of the step). If it does, half of the converse of the change of frame is carried by the Collapse, not by a reading of the anchor. Status: candidate, not checked. Rows: HAN15, HAN11.
4. **Overtaking needs only SR-1's line** (K2): "the projection does not tell ν from ν̄ for every observer" rests on SR-1 alone, not on C4; the neutrino documents can cite K2. Status: DERIVED (K2, proved in scratch). Rows: HAN05, HAN22.
5. **P7 is on file elsewhere**: the centre's momentum is derived from the Collapse and Granularity (`momentum` 3.5, on its UNTRACED premises; central insight 4), so this page's P7 could cite it instead of standing UNTRACED. Status: candidate (HINT with a DERIVED carrier on UNTRACED premises). Rows: HAN02's premise P7, HOP13.
6. **A3-M is shared by every turn**: SR-1's D-2, κ > 0 here, and every document that uses the composition of changes along different lines; one derivation of A3-M from A3 settles HAN17 and SR-1's gap together. Status: candidate. Rows: HAN17.

## Rebuilds: the earlier page against today's carriers (for the next edition; nothing published changes here)

On the page, 7.6 (13 items). In short: **said more** — §9's ‖B_s u_λ‖² = e^{sλη} without ‖u‖² (false at every non-unit eigenvector). **Said less** — local special relativity as an IMPORT (today FOLLOWS in the earned direction); the turn for perpendicular lines at chosen rapidities (today every two lines, every κ > 0, every number of distance coordinates); the transverse readings at chosen rapidities (today h = −ŝ·d̂ for every observer reached); the clock on one history (today every continuous rate, both directions, q = f/γ); Wu's coefficient for cobalt-60 only (today every J ≥ 1 on the realization). **Same, new carrier** — overtaking (K2). **Different reading** — "remains to be derived" is today ODD-SHARE on the Collapse's odds. **Not carried today** — the conditional pairing of winding and boost sign; the rotor's asymmetry. **Retired** — §12's asymptotic line; the words of the SPEC's PORT list; the gravity paper as P6's carrier; V1, V2. **Withheld** — every worked number (d4), and the electron's rest energy printed without its uncertainty.

## Checks

- `tools\check.py`: **PROBLEMS 0** (public Lean links checked against the clones; working-copy links resolve and declare their names; 0 placeholders; ids unique and every required id present; E1 to E4 with their five parts; a hypotheses table in each of 3.1 to 3.8; 0 message numbers; the brief's words: 0 in our own sentences). `reviews\CHECKS_check.txt`. Before the fix: "record" (×8, in "review record"), "reviewer" (×1), "release" (×1), each rewritten.
- `tools\check_quotes.py`: 20 quotations of the author found in his archives; 4 file quotations found (the earlier page, CHECK_wh1, RECHECK_wh1, msg_922's line); NOT FOUND 0. `reviews\CHECKS_quotes.txt`.
- `check_words.py`: 2 hits, both `y.count` inside the Lean text of `one_or_several` (Appendix C), not our sentences; 1 Lean name holding a listed word. `reviews\CHECKS_words.txt`.
- `check_numbers.py`: APPROX 2 (one negated: "no … approximation"; one is the Lean name `LinearIsometryEquiv`); CHOICE 10, each read: "both charges" (the decider's two signs), "every two of its places", "any two places", "any two observers" (×2), "two frames of one state of motion" (A-1e's pair, for every pair), "the two branches' clock rates" (HAND-1's instance, labelled), "the three objects" (×2, a name), "the one cobalt-60 case" (naming the earlier page's case); VALUE 16: k = 1 (the winding's label), e = ±1 and det R = ±1 (numbers the mathematics gives), 0.9 and 1.2 (naming withheld worked examples), and Lean text; TRANSITIVE 1 (the two signs, the brackets' two solutions). None load bearing. `reviews\CHECKS_numbers.txt`. Two phrases were made general before this run ("changes of observer, any number of them, compose two at a time").
- `check_local_links.py`: 222 local links, 66 web links, 0 problems. `reviews\CHECKS_links.txt`.
- `check_L.py`: REGION 3 (two beside "there is no difference between inside and outside L"; one is the label L-1e), FORMULA 38 and OTHER 6 (L(p), L-1e, (L), Lean). `reviews\CHECKS_L.md`.
- Render: 14 blocks in light and 14 in dark with headless Edge (`renders\`, `reviews\CHECKS_render.txt`). Looked at: the top and claim box (light), the block on established physics (dark), figures 1 (light, then dark after moving the mirror's label off its line), 2 (dark: the first frame, with the static reading below), 3 (light; a subscript simplified), 4 (dark), 5 (light, then dark after setting the space names as subscripts), 3.4 (light), Section 5 (dark: the 54-row table fits).
- Every statement against its carrier: read for C1 to C8 and E1 to E4 against the Lean statements printed in Appendix C, DERIVE-HAND-C4 sections 0, 2, 4 (Steps 4 to 7), 6 to 8 and 12, CHECK-DERIVE-HAND-C4 sections 0, 11 to 14, PROVE-ROW-50 whole, CHECK-DRAFT-GENERAL-BATCH-3 sections 1, 4 to 10, and FIX-DRAFTS-6's reply head; differences listed above.

## For Codex (THEORY_COMMON 8; not done here)

- C4-2's mathematics, frozen first: the cover of SO(3) by SU(2) (every Q ∈ SO(3) is X ↦ UXU† for U ∈ SU(2), unique up to sign) and det(X ↦ AXA†) = |det A|⁴ on the Hermitian two-by-two matrices.
- C9's identification (`wu_abstract_multiplet`): the projection theorem on the J² eigenspace, J(J + 1)⟨T_a⟩ = ⟨J_a(J·T)⟩, J·T = J + 1 there.
- Theorem 2 (f), the other order, as a Lean statement on row 50's definitions.

## For the author

The handedness page is rebuilt in the new form as a first pass. What the files carry: handedness is the spin's projection on the motion; both signs live in the one spin doublet a particle already has, and a mirror flips it, so it needs no internal space of its own. A moving particle's clock turns both spin parts by one phase on any clock. The change between observers in every direction is now derived from the conservation laws on your anchor, not imported, in one direction; that every observer is reached that way still rests on two readings of the anchor's words, named on the page. That change leaves exactly two ways to act on the spin, one of which gives the electrons' polarization −v/C at every speed; nothing in it prefers one way, so the preference is the odd part of the Collapse's odds in a decay, and where that comes from waits with the weak mechanism you set aside. A definition of handedness in your definitions' form is in Section 6 for your yes or fix. No question.

## Tokens

About 420 000 tokens in all, as best I can tell (most of it reading: the brief files, GR_PROMPT, PROOF_GATE, THEORY_COMMON, the SPEC, DERIVE-HAND-C4 at the parts used, its check, PROVE-ROW-50, the batch-3 check and the draft at its statements, HAND-1's Lean, the earlier page at §§1, 8 to 12, 15, 16, 18, 19, the model build's tools and hand-back, and the renders).
