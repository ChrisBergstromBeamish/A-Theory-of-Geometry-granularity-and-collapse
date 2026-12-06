# BUILD-space-inertia · hand-back

**State:** DONE (first pass), Sunday 6 December 2026, started 11:27 PST, written 12:04 PST (by `date`). THEORY_COMMON read; GR_PROMPT.md read (the page uses A3, clock rates, observers in motion and the fall); PROOF_GATE read. The page `docs\space-inertia\space-inertia.html` is built from `parts\` by `tools\build.py`, in the article template's order (claim box C1 to C10; header; the block on established physics, E1 to E5; Sections 1 to 7; Appendices A to D; five pictures, one animated). It derives nothing new and proves nothing new; every result is cited from its carrier at the carrier's strength. `OPEN_PROOFS.json` (29 rows) and `OBJECT_PROPERTIES.json` (19 rows) written by `tools\make_open_proofs.py`. All checks clean or every hit read (below); rendered in light and dark and looked at. No sub-agent spawned; no file outside `docs\space-inertia\` changed (the SPEC, the derivation and its check are untouched). NEXT: the independent review (T8); then a3 (T1 for c1), a2 (DERIVE-I-SHARPEN), a4 (SEL-I).

Paths below are under `TR\docs\space-inertia\` unless they start with a drive letter.

## The title, and why it is that strong

- H1: the author's index entry, **The inertia space (K_I)**, with the index line for the seven spaces ("Each refines its space and says how it sharpens the account of gravity above") stated as his.
- Working title: the SPEC's F.1, with one clause added because a1 is now derived: *... ; at a Place of Clock Rate f the Centre's Clock Is f/γ and the Observer at Infinite Distance Reads fγE; ...* Why that strong: "carried" is the hypothesis of part (γ) (UNTRACED), not the stronger "every store rides its centre's clock" (C3 gives that only under each store's own invariant, and then with the signed exception); "f/γ" and "fγE" are DERIVE-INERTIA-A1's exact substitution on K-CLASS with POS (checked, fixed); "no variable of the space enters a body's fall" is Document 6 3.1 (ii), 3.5 (ii), (iv), in every arrangement that does not change in time; "selected Form" because no selector is written. The conditions the title cannot carry are in the state box and in C5 and C6.

## Each claim with its carriers

| Claim | Statement (short) | Carriers, with status |
|---|---|---|
| C1 | K_I's Form: circle, action S_I, data class; a_I, v_I, κ_I > 0 | DEFINITION (GEO-I-1, GEO-I-2); IP1, IP2, IP4 UNTRACED, selected; VAR IMPORT |
| C2 | wave law; λ = n²; profiles at every θ₀, their 2n zeros; E = κA²n²ν²/2, J = E/(nν); E = Σ modal energies | `inertia_euler`, `euler_periodic`, `periodic_spectrum`, `standing_energy`, `standing_action`, `inertia_modal_identification_goal_closed` (public PRL, no review); c6 (ii) `circle_profiles_any_phase`, `circle_profile_zeros`, c3 `modal_energy_sum` (checked drafts, `general-batch-4`, not frozen) |
| C3 | E_I kept; means persist; E_I = 0 ⟺ u = u̇ = 0; complete amount kept in a collapse | `inertia_energy_const`, `inertia_means_persist`, `inertia_zero_iff`, `zero_of_energy_zero` (public, no review); A3.1; registry 2.1 |
| C4 | every e > 0 at every n; the forced height; equal-energy modes; cross term; E[λu] = λ²E[u] | `inertia_positive_range`, `inertia_positive_amplitude`, `higgs_preparation_combination` (public, no review); substitution; polar identity; c2 |
| C5 | own-clock derivative; P, H, invariant, tensor, E/C² at rest; N stores; K-form iff; signed dichotomy; C3-X; the clock's three parts | E3 (`own_clock_deriv`, `carried_*`, `finite_speed_tensor`; public, case file, no review); C3 (`pair_iff`, `invariant_signed_dichotomy`, `both_sides_class`, `carriage_unseen_by_the_whole_g`: frozen, verified, placed in the patterns root, not public); DERIVE-ENERGY-C3 checked twice and fixed; SR-1 (public, no review); OWN-1 `one_clock` (patterns root) |
| C6 | k = f/γ(V/f) exactly; each body its own k; H_A = fγE₀ (sign of E₀ in the root form); C3 carried to rate f; the fall | `moving_observer_reads` (PROVED, review pending) with DERIVE-INERTIA-A1's scratch (`clock_substitution`, `centre_clock_is_M4`, `n_wholes_n_clocks`, `readings_at_rate_f`, `transport_readings`) and its check's (`clock_iff_speed`, `root_form_negative`, `clock_sign_neg_f`); Document 6 with `clockStep_from_conservation` (REV-10), `force_on_every_carrier` (REV-13), `free_path`, `light_path` (REV-10) |
| C7 | on each named cycle: floor {0} ∪ [ħν_I, ∞) or ladder ħν_Iℕ; difference Σ(n_j − 1)\|b_j\|² | c1 `inertia_admitted_image` TO COME, calling `circle_closings`, `wholeTurn_iff` (public, no review) |
| C8 | every reversal keeps E_I, H_I, the rest amount | `stores_even`, `rest_even` (patterns root, not public); `attr-antiparticle` 3.1 |
| C9 | three constants not fixed; fixed by three named observations together; each needed; s = ħ; C the unit | the Pilot's K_I rows (public; instances of `fits_shift`, `coord_fixed_of_combination`, `row_needed`); `moving_family` |
| C10 | on a clock of rate f: E_I → fE_I, actions unchanged | `modal_totals_kept` (ii), `clock_change_canonical` (checked drafts); `clock_registration` (public, case file) |

## Where the page says less than a carrier, or differs from the SPEC (rule 9, in so many words)

No place writes a result weaker than its carrier. Differences from the SPEC, each with its reason:

1. **C3 is cited as derived, not "to derive".** The SPEC (5 December) says C3 is to derive; DERIVE-ENERGY-C3 is now derived, checked (CHECK-DERIVE-ENERGY-C3, CHECK-C3-8F) and fixed, and four of its statements are placed (FROZEN rows 41, 42, 44, 47). Stronger than the SPEC, at the carrier's strength.
2. **GR3's scope.** The SPEC's block says GR3 "is, for positive stores, the conclusion of C3 (on NONNEG-BIND)". The page states the exact scope of `invariant_signed_dichotomy` (entries of any sign; nonzero energy; each its own invariant on a forward clock; SA-5's value for the whole), which does not need NONNEG-BIND. Wider, as DERIVE-INERTIA-A1 CI-2 and CHECK-C3-8F give it.
3. **3.7 states a1's answer.** The SPEC's "whether each is a substitution is a1's" becomes the substitution, with the sign of E₀ in the root form (CI-1), the class K-CLASS/POS/BELOW-C, and what lies outside (CI-4, CI-9). c3 is "not needed" (the SPEC's line already says so).
4. **DEF IN1's "at low speed P = (D/C²)V"** is written in Section 6 as the exact derivative at V = 0 (the SPEC's a7 and d4). Not a weakening.
5. **Document 6's fall.** The SPEC quotes Document 6 as "the rest amount does not enter"; those words are not in Document 6. The page states 3.1 (ii), 3.5 (ii) and 3.5 (iv) in their own content (the holding force per unit rest amount the same for every body; the even part of the force fixed by H; −a for a free probe at rest), with Document 6's class.
6. **`inertia_positive_amplitude`.** DEF IN2 says it gives "energy e forces |A|"; read in its file, it gives existence with the height explicit; the forcing is `higgs_preparation_combination`. The page cites the three together for C4, which is what they carry jointly.
7. **c2's angular current** (∫φ_nφ_n′dθ = 0) is in the SPEC's c2 but not in c6 (ii)'s printed output; the page says it is a one-line consequence of periodicity and part of c2's statement as the SPEC writes it (OPEN_PROOFS row 2).
8. **L2's census number.** The SPEC writes "the census reads 1,034 cells"; I did not read the census, so the page says only that the census is `pattern-inertia`'s, and gives the listing's full digits from DEF IN2.
9. **Specific Lean is scrubbed from the page** (PROOF_GATE point 9): `doubling`, `inertia_doubling`, `energy_double`, `inertia_coherent_energy`, `profiles_orthogonal`, `CoupledAction.*`, `Receivers.*`, `inertia_two_carriage_value`, `inertia_cycles_differ` (the latter described as c1's test, not named). Each is in the Lean audit below with its general form.
10. **Links to `particle-reconstruction-lean-proofs`** (a public repository of the author's other than lean-proofs), as collapse-velocity did; the build checks each statement against the patterns root (equal for all 51; `TripsCycles.lean` differs in docstring labels only). For the project manager: keep, or print these as code.
11. **Section 1** carries the whole summary (§§1 to 5), not only its opening, with two marked changes: the "orthogonal" sentences (standing exception; the author agreed on 6 December to change the seven pages) and the two toy-number passages (the animation's moving row; the last sentence's two-store numbers: L10, d2), each replaced by a marked box. The animation's caption is mine. Nothing else of his is changed.

## Owed items, with holders

The 29 rows of `OPEN_PROOFS.json`; in short: c1 (this page, a3: T1 then freeze); c2's freeze with c6 (`object-geometry`, R119); the circle Form's completion (R265); c3 and c1 (ii) of `object-geometry` (R220, R221); `clock_registration` to a general file (R296, SPECIFIC); review of `moving_observer_reads` with its K-CLASS docstring line (R402); SR-1 inside it (R113); A3-M (gap D-2); part (γ); EXT-CLOCK; INV-STORE; NONNEG-BIND (listed, not needed by (h)); C3's placement published and reviewed; C3-T frozen; a6 reviews; a5 moves; TRIP-DOMAIN (R053); K-I.1 (R045, R055); SEL-I (R102); the pairing between spaces (R107); `existing_readings_carry_iff` (`attr-standing-waves`); DERIVE-I-SHARPEN (a2); the clock where time and place are joined (M-3, M-5); the clock where f is not a positive real (`object-geometry` a3); the ownership map (`pattern-inertia` n3); the constants' values (observations); the reversal Lean (`attr-antiparticle`); a8 physics derivations.

## Every premise, labelled, and whether the Granularity or the Collapse could carry it

| Premise | Label | Granularity or the Collapse? |
|---|---|---|
| A2 (the internal spaces) | JUST IS (axiom; registry 1.0 to 1.7, 1.5 for inertia) | the Geometry |
| A3.1 to A3.4 | JUST IS (axiom A3) | the Collapse obeys conservation (registry 2.1) carries A3.1 inside a collapse |
| Registry 2.1 (the collapse occurs; how it works out of scope) | JUST IS | the Collapse itself |
| IP1, IP2, IP4 (the Form) | JUST IS candidate (selected); DERIVABLE by SEL-I | the Geometry; Granularity could constrain it (the admissible standing waves) |
| VAR (the variation read as physics) | IMPORT | the Collapse and Granularity could carry it (momentum is derived from them: the author's standing word); not on file |
| DEF I-1 | DEFINITION (a decision) | — |
| SA-4 | DEFINITION | — |
| SA-5 | DERIVABLE (FOLLOWS, SR-1) on A3-M | the Collapse (A3) |
| A3-M (gap D-2) | DERIVABLE candidate | **the Collapse and Granularity could carry it**; DERIVE-ENERGY-C3 5: A3's balances alone do not; the Collapse's route waits on four statements |
| Special relativity at a place inside `moving_observer_reads` (CS-P11), BRIDGE, LOCAL | IMPORT (reduced); BRIDGE HINT; LOCAL UNTRACED | not on file (R113) |
| K-CLASS, POS, BELOW-C | hypotheses of the class | — |
| CoLocation, CURV-M31 | DERIVABLE (formal readings of hints; CURV-M31 is central insight 7) | the Geometry |
| EXT-CLOCK | DERIVABLE candidate | the Geometry |
| γ-STORE (the action in its own time) | DERIVABLE candidate, else JUST IS candidate | **the Collapse could carry it** (what clock a created store gets; the author's hint of 30 November 2026) |
| INV-STORE | DERIVABLE candidate (A3-M per store); OBSERVATION decides (DO-7) | the Collapse and Granularity, through A3-M |
| NONNEG-BIND | JUST IS candidate, listed for review; not needed by C3 (h) | the Collapse (which entries a body carries) |
| The standing-wave axiom | JUST IS (axiom, the author's yes) | Granularity itself |
| s = ħ | OBSERVATION (anchor AN-1; registry 3.1) | Granularity |
| D-SPACE / TRIP-DOMAIN | DERIVABLE | Granularity and the Collapse |
| The cycle (K-I.1) | OBSERVATION decides, or DERIVABLE (the comparison a reference can make) | Granularity |
| AS-E02; AS-P11 or G4 | DERIVED; DERIVABLE candidate | the Geometry |
| The register's rows | DEFINITION | — |
| Document 6's L10, R | UNTRACED; HINT (R: free motion the same forwards and backwards, a JUST IS candidate in the author's words) | not on file |
| C as the unit of speed | JUST IS (registry 3.2) | — |
| The author's words | HINT | — |

Unreviewed laws and imports the results rest on: A3-M (C5, C6); CS-P11 reduced (C6); γ-STORE and EXT-CLOCK (C5); INV-STORE (C5 (iii)); NONNEG-BIND (C3's positive results only); VAR (C5); L10 and R (C6 (v), through Document 6).

## The page's own Lean, audited by reading (BUILD_COMMON_v2 addition 1)

| Lean | Verdict |
|---|---|
| `inertia_zero_iff`, `standing_energy`, `standing_action`, `inertia_positive_amplitude`, `higgs_preparation_combination` (its docstring describes the doubling, not its statement: a5), `inertia_euler`, `inertia_energy_const`, `inertia_means_persist`, `zero_of_energy_zero`, `periodic_spectrum`, `inertia_modal_identification_goal_closed`, `circle_closings` and `wholeTurn_iff` (held in the collapse files), `wave_equation`, `wave_periodic`, `wave_mean_zero` (case file) | ON CHAIN (16) |
| the Pilot's K_I rows `aI`, `vI`, `κI`; `*_by_candidates`; `cI_len`, `cI_mode`, `cI_energy` | ON CHAIN (3 rows; instances by substitution of `fits_shift`, `coord_fixed_of_combination`, `row_needed`) |
| c1 (to come); c2 (a call of c6 (ii)) | ON CHAIN (2) |
| `euler_periodic` (inside `inertia_euler`); `harmonic_classification` (inside `periodic_spectrum`); `waveEnergy_hasDerivAt` (shared by three proofs); the Pilot's generated witnesses; DERIVE-INERTIA-A1's twelve scratch statements and its check's six | STEP (5) |
| `inertia_positive_range` (of `inertia_positive_amplitude`, which gives the height explicitly); `profile_normalization` (of c6 (ii) once frozen); `wave_energy` (of `standing_energy`: its proof is the call); `standing_wave_on_wave` (of `inertia_positive_range` with `wave_energy`); the same rows on `Pilot.P.InertiaHiggs` (of the Constants rows); `Targets.inertia_centre_vector_goal` and its pilot closure (of `finite_speed_tensor`); `full_energy_transform_goal` (candidate, of the Parseval closure or c3: a6) | DUPLICATE (7) |
| `clock_registration` (one mode → `modal_totals_kept` (ii)); `energy_double` (λ = 2 → polar identity); `inertia_coherent_energy` (pointwise → polar identity); `doubling`, `inertia_doubling` (m = 2n → substitution); `profiles_orthogonal` (θ₀ = 0 → c6 (ii)); `CoupledAction.*` (f = 1, one direction → E3); `inertia_two_carriage_value` (3, 2, 0.9C → C3-T (d)); `inertia_cycles_differ` (s = 1 → c1 (iii), a test); `moving_two_speeds` (→ `moving_family`); `Receivers.centre_momentum_force`, `monopole_release` (→ `force_on_every_carrier`, `free_path`) | SPECIFIC (10 rows) |
| `inertia_variation` (no claim or proof calls it: the page cites it beside the wave law, but `inertia_euler` does not use it); `momentum_density` (no claim here); `Algebra.inertia_two_cycle_actions` (retired, MISMATCH) | UNUSED (3) |

Numbers: ON CHAIN 21 (16 single statements, the 3 groups of Pilot rows, c1 and c2), STEP 5, DUPLICATE 7, SPECIFIC 10, UNUSED 3: 46 verdicts. No Lean edited.

## Candidate insights (BUILD_COMMON_v2 addition 2)

1. **A3-M is the one missing step under three owed items** (SA-5's energy; INV-STORE, A3-M per store; the γ of `moving_observer_reads` through SR-L19's `hFE`). Status: candidate; it seems to come from the Collapse and Granularity (momentum derived from them, the author's standing word). Would settle OPEN_PROOFS rows 9, 12, and part of 8 (R113).
2. **The clock belongs to the body, not to the event** (DERIVE-INERTIA-A1 (W)): one clock rate per event fails wherever bodies pass an event at different speeds. Status: DERIVED (DERIVE-INERTIA-A1, checked). Applies register-wide to every row that writes one clock per event or per place for moving bodies (e.g. R387 MOVING-OBS; object-geometry's frozen c5, already corrected by CHECK-FREEZE-GEO-DEFS C3).
3. **One function K = Σe_ik_i carries every reading of a body** (C3 step 1): no reading of the whole's motion decides which store keeps which clock; only single-store readings do. Status: DERIVED (DERIVE-ENERGY-C3). Bears on every "one proper clock for every store" premise in the other space documents (K_F's MX-P06, K_G, K_E). Rows: 10 to 14 here.
4. **Which cycle a complete wave closes** is missing on K_I (K-I.1) and on every other space (K-C.1, K-F.1, K-G.1, K-E.1; K-1.3): one derivation of the comparison a reference can make settles c1's choice and Planck's step for every internal mode at once. Status: candidate (Granularity). Rows: 1, 19; R045, R055.
5. **Part (γ), the store's action in its own time, looks like a property of the Collapse** (what clock a created store gets; the author, 30 November 2026: "From conservation of mass energy, if we get a spontanious pair/anti-par, the clock would be calculated from conservation laws."). Status: HINT. Rows: 10, 11.
6. **The circle Form's completion** (c6 (iii′), (v)) is missing for K_I, K_G and K_E alike: one statement in `object-geometry` closes three documents' gaps. Status: candidate (DERIVABLE). Rows: 3 (R265).
7. **The pairing between spaces** serves both the tilt reading of K_I (3.13) and the overlap documents' electrostatic coupling (the author, msg_1445: the internal spaces "not orthoganal", "the higher dimensional dot product"). Status: HINT; the author (msg_1446) keeps it a possibility. Rows: 21 (R107).

## Object properties (BUILD_COMMON_v2 addition 3)

`OBJECT_PROPERTIES.json`: 19 rows (Collapse 6, Granularity 5, Geometry 8). The Collapse's: keeps the complete amount (DERIVED); moves energy between stores (NOT YET UNDERSTOOD, out of scope); sets a store's clock (NOT YET UNDERSTOOD, part (γ)); A3-M (NOT YET UNDERSTOOD, gap D-2); the carriage of stores (the readings' mathematics DERIVED, as a property of the Collapse NOT YET UNDERSTOOD); changes act at once (DERIVED, Document 5 on H1). None of the Collapse's workings is derived here.

## Rebuilds (BUILD_COMMON_v2 addition 4): the earlier page against today's carriers

The published summary is the source of the approved prose; nothing published changes here. It says **less** than today's carriers on the clock (L5, L11: now FOLLOWS, an exact substitution at rate f, and C3, with only part (γ) not traced), the unit of action (L6: now ħ) and the constants (L4: three, C the unit). It says **more** on "every positive value" (L7: on the axiom, a floor or a ladder), the photon's empty circle (L9: on NONNEG-BIND), and the Higgs (L3: on a branch not traced). It **differs** on the listing (L2: rounded display) and carries toy numbers (L10). The construction page ("An Independent Internal Space for Inertia") uses words this project no longer writes ("record", "flux", "mass", "count", "timelike", "field" for the wave's value, "fit", "rule", "low-speed limit", "nonrelativistic limit") and says "the internal normalization is not fixed by Planck's constant" (the unit is now K-I.4's; κ_I still not fixed); it moves to the secondary documents. Nothing found rests on the first paper.

## Checks

- `tools\check.py`: **PROBLEMS 0** (315 public Lean links to 56 declarations checked against the public clones; 102 working-copy links to 11 files; 0 placeholders; 226 ids unique, every in-page link resolves; E1 to E5 with their five parts; a hypotheses table in each of 3.1 to 3.11; no message number). `reviews\CHECKS_check.txt`.
- `tools\check_quotes.py`: 33 quotations of the author found (his approved prose against the published summary, the rest in his archives), 1 file quotation and 17 quoted published words of 7.7 found; NOT FOUND 0. `reviews\CHECKS_quotes.txt`.
- `check_words.py`: 1 hit, read: "counted degree" in the author's approved constants table (Section 1), word for word, which the page's own check sets apart as approved prose; 2 in his quoted words. `reviews\CHECKS_words.txt`.
- `check_numbers.py`: APPROX 2, both negated ("no approximation"); CHOICE 40, each read: "one clock" (the one clock of a body, the subject of the statement, not a chosen number), "one place", "one metric", "one proper clock" (general relativity's premises as it holds them, or "every clock at one place" for any place), "three objects" (the theory's three objects), "one dimension", "one real value" (the Form's own content), picture descriptions; VALUE 16: "φ_n = 0" read as n = 0, the approved formula's "n = 1, 2, 3, …", picture labels of drawn degrees, G as CODATA 2022 prints it, a file version, the listing's digits and the Higgs combination quoted in 7.7. None load bearing. `reviews\CHECKS_numbers.txt`.
- `check_local_links.py`: 172 local links, 330 web links, 0 problems. `reviews\CHECKS_links.txt`.
- `check_L.py`: 3 mentions of L as a region, each beside "there is no difference between inside and outside L"; the rest are Lean's →L and L₀. `reviews\CHECKS_L.md`.
- Render: 14 blocks in light and 14 in dark with headless Edge (`renders\`). Looked at: the top and the block on established physics (light), Section 5 (dark), and pictures 2, 3, 4, 5 in at least one theme; picture 4's crowded labels and picture 5's long line were fixed and re-rendered, and Section 5's status column widened after the dark render showed the pills overflowing. The animation's first frame is drawn by the build, so it reads with scripts off.
- Every statement against its carrier: C1 to C10 read against the Lean statements printed in Appendix C, DERIVE-INERTIA-A1 (fixed) and DERIVE-ENERGY-C3 (fixed); the differences are listed above.

## For Codex (THEORY_COMMON 8; not done here)

- c2's angular-current clause and c6's freeze (pure mathematics; `object-geometry`).
- c1's draft after its T1, with STOP lines (on the theory's own axiom; not general relativity).
- The physics derivations of c2 and of the general Lean of 3.2 to 3.4 (a8).
- a5's docstrings, including `higgs_preparation_combination`'s, which describes the doubling instead of its statement.

## For the author

The inertia page is up as a first pass. It says what the files carry today: the circle's standing waves keep their energy, every positive energy occurs at every degree, and a wave written on its particle's centre's clock gives the centre exactly its inertia E/C² and its energy and momentum at every speed; at a place where clocks run at f, the centre's clock is f/γ by a plain substitution (checked), so the library's "IMPORT" on that clock is gone. Your summary's prose is copied word for word, with the "orthogonal" sentences replaced as you agreed today and two toy-number passages set aside; twelve sentences are listed where today's files say more or less. What stays open is named: why the wave runs in its own time, which cycle a complete wave closes (a floor or a ladder of ħν_I), and the values of the three constants. No new question.

## Tokens

About 450 000 tokens in all, as best I can tell (most of it reading: the SPEC, DERIVE-INERTIA-A1 in full, DERIVE-ENERGY-C3's answer and cards, the published summary, the model build and its tools, the registers, the Lean statements, and the renders).
