# FREEZE-PREP-2: the proposed freeze of round 2, for the project manager's decision

**State:** DONE, Sunday 6 December 2026, 02:35 to 03:01 PST (by `date`). Model opus. Read first: `PHYSICS_RULES.md` (items 7 to 14, handed at start), `PROOF_GATE.md`, `specs\THEORY_STEP_BRIEFS.md` (T3, T4), `plan\FROZEN.json` (its `_how_to_read` and 32 rows), `tools\freeze_hash.py`, `tools\verify_codex_lean.py`, the two existing core files; then each derivation's cards, its check's verdicts on them, and its fix hand-backs; after the coordinator's message (C10-7), `docs\granularity-the-grain\SPEC.md` (cards g1, g2), the check's `CheckGrain.lean` (L1 to L3) and `reviews\SERIES-ALIGN-10.md`. `plan\FROZEN.json` is not edited. No `lake build`; nothing written in `patterns`, `patterns_codex` or `gemini`; one Lean process at a time (each run waited until no `lean.exe` or `lake.exe` ran). No Downloads folder opened. The harness refused the direct write of this report; it is written by `reviews\FREEZE-PREP-2_work\compose_report.py`, beside `rows.json` (a copy of `plan\FROZEN_PROPOSED_ROUND2.json`).

## 0. In brief

- **45 rows proposed**, state `proposed`: 44 statements (eight derivations and the two cards g1, g2 of `granularity-the-grain` added at the project manager's C10-7) and one row of definitions (the Geometry definitions file).
- **Proved already: 42 of the 44 statements.** 40 are proved, as written, by the derivations' or the checks' own Lean (the text the same, or the same with another name). Two are proved by FREEZE-PREP-2's tests (tests, not checks): C3-X (g) as corrected, two lines from the checker's lemmas; g2 `packet_scaling`, with its three instances. Two are not proved as written: `change_of_frame_every_direction` with correction 10's strengthened (iv) (its weaker form is proved) and GP-3 `distinguishable_waves_finite` (no Lean statement on file).
- **Three statements are written by FREEZE-PREP-2 and are to be checked before the freeze:** g2 `packet_scaling` (written nowhere before; marked so in its row), GP-3 `distinguishable_waves_finite` (the card's words only on file), and C3-X (g) `carriage_unseen_by_the_whole_g` (the corrected card's words; proved).
- **Every statement row is GENERAL** by PROOF_GATE.md; `addVel_line` is an INSTANCE (one line) of C4 (iv), general over every line; `c4_hypotheses_jointly_met` is general on κ > 0, narrower than its theorem's class. No row is SPECIFIC.
- **Two rows are frozen at the check's strength, narrower than the corrected card** (the brief's hard limit): TK-3 `attains_only_band` and TK-4 `time_part_band`.
- DERIVE-INERTIA-A1 has no card (G8: N = 0; c3 is not needed): no row.

## 1. The files

- Core files (statements with `sorry`; each compiled from a byte copy in `LEAN\patterns_codex2\freeze_prep_2\`, section 7):
  `freeze_cores\Round2_C2Core.lean`, `Round2_FusionCore.lean`, `Round2_EnergyC3Core.lean`, `Round2_HandC4Core.lean`, `Round2_GrainCore.lean`, `Round2_GrainTheGrainCore.lean` (g1, g2), `Round2_TickCore.lean`, `Round2_UnitsCore.lean`, `Round2_ColourCore.lean`. The Geometry definitions are not copied: their row points to `docs\object-geometry\derive\FreezeGeoDefs.lean` itself.
- The proposed rows: `plan\FROZEN_PROPOSED_ROUND2.json` (FROZEN.json's row form; each row adds `general_or_specific`, `premises`, `derivation`, `check`, `fix`, `proved_already` with the comparison of texts, and, where they apply, `definitions`, `cited_by`, `sha256_full_statement`, `notes`). The same file: `reviews\FREEZE-PREP-2_work\rows.json`.
- The composers: `reviews\FREEZE-PREP-2_work\compose_rows.py` (hashes with `freeze_hash.py`'s own function; compares each statement with the Lean that proves it; writes the JSON, `rows.json`, `table.md`, `table_premises.md`; its last output `compose_run.txt`) and `compose_report.py` (this report).
- FREEZE-PREP-2's two tests, in `LEAN\patterns_codex2\freeze_prep_2\`: `TestCardG.lean` (the checker's `CheckC38f.lean` with the corrected C3-X (g) appended and proved) and `TestPacketScaling.lean` (g2 proved, with L2, L3 and `rescaled_comparison` as `l2_instance`, `l3_instance`, `rescaled_instance`); each exit 0, standard axioms only.

## 2. Every proposed row

"Proved already" names the declaration that proves the statement and compares its text with the row's: SAME TEXT; SAME TEXT, OTHER NAME (the row's name differs, nothing else); DIFFERS (explained in the row's `notes`). The sha256 is `freeze_hash.py`'s, on the core file.

| Name | Doc | Card | GENERAL or SPECIFIC | Proved already (statement against the row) | sha256 |
|---|---|---|---|---|---|
| collapse_changes_overlapped_odds | object-collapse | OC-1 collapse_changes_overlapped_odds | GENERAL | DeriveC2.collapse_changes_overlapped_odds (SAME TEXT); CheckC2.collapse_changes_overlapped_odds' (SAME TEXT, OTHER NAME) | `3542be108db052536522e42de2a1c26a056fac3e26f10f6a43049bfeacac7b6c` |
| joint_data_kept_by_pairing_map | object-collapse | OC-1b joint_data_kept_by_pairing_map | GENERAL | DeriveC2.occ_joint_map (SAME TEXT, OTHER NAME); CheckC2.occ_joint_pairing_map (DIFFERS) | `dcea8be0cdb061e7be8ecc0d08e6a39593733f2ea1bec3efbecaec4f5b1e47e1` |
| occ_joint_change | object-collapse | OC-1b, its change formula (the second statement of the card) | GENERAL | DeriveC2.occ_joint_change (SAME TEXT) | `679c5a5e0e1d600f6f78993539809035660e8e2bb3a1528f389d99bfd1dbb282` |
| density_identity_of_ratio_on_open | object-collapse | OC-1c clock_ratio_levelsets_no_interior, output (a) | GENERAL | DeriveC2.density_identity_of_ratio_on_open (SAME TEXT) | `049a24790b70f7032aa8de90dbd8b5e424c97a10860e037a51feba7052dafce2` |
| ratio_on_open_forces_one | object-collapse | OC-1c clock_ratio_levelsets_no_interior, output (b) as corrected (correction 17) | GENERAL | CheckC2.ratio_on_open_forces_one (SAME TEXT) | `b5a657352d2f77a11e1c6d66213e268905ac5eead4624da8210a045d976c290c` |
| outcome_chance_bounds | collapse-fusion | FU-2 outcome_chance_bounds | GENERAL | CollapseFusion.outcome_chance_bounds (SAME TEXT) | `70fb6c8944f09c23b61eabcddd206e5be22f73090d917538a969e9c62792f26a` |
| outcome_chance_positive_iff | collapse-fusion | FU-2 outcome_chance_positive_iff, reading-free | GENERAL | DeriveFusionA1.outcome_chance_positive_iff_of (SAME TEXT, OTHER NAME) | `c0adf738cc51b83b1324088134bc1921173e7e8081c6ca5e278f848d1f5aae07` |
| regroup_of_count | collapse-fusion | FU-3 regroup_of_count (as drafted) | GENERAL | CollapseFusion.regroup_of_count (SAME TEXT) | `505f540bff1b0d8b8243307e66a660c43cfb7f22a3fc987737b7d6181372714b` |
| one_or_several_of_fields | collapse-fusion | FU-1 one_or_several_of_fields (with the definitions CollisionCandidate and CanProduceFrom, frozen with it) | GENERAL | FixFusionA1.one_or_several_of_fields (SAME TEXT) | `e470a87c303e04d88b3e7b378a3bf7f2dfbcd70bffa1dc35deba61de1bafccb5` |
| collision_readings | collapse-fusion | FU-1R collision_readings (with hx, correction 3) | GENERAL | FixFusionA1.collision_readings (SAME TEXT) | `eaca1f2a98defc827cb47b1d17a137d409773dd77778ef71f0fe799d2a479917` |
| pair_iff | attr-amount-of-energy | C3 every_store_on_the_centre_clock, output (d): the K-form iff | GENERAL | DeriveEnergyC3.pair_iff (SAME TEXT) | `0c4494a82dad5fdd554fb37cd5cdef31bfbe8d4fa706b41f10e9c31d360f046c` |
| invariant_signed_dichotomy | attr-amount-of-energy | C3 every_store_on_the_centre_clock, output (h), signed form (the exact scope) | GENERAL | CheckC38f.invariant_signed_dichotomy (SAME TEXT) | `8413d8e859c437c2f784547e8fe8b113c6ed1008a6043a2fa2451e6d4f83eb2d` |
| identity_8f | attr-amount-of-energy | step 8 (8f), on which C3-X (g) and (g′) rest | GENERAL | CheckC38f.identity_8f (SAME TEXT) | `9d1bc2dc897c2f0f4fc72625a497aee0df77cb598df87821c5d7df2750afeee0` |
| both_sides_class | attr-amount-of-energy | C3-X carriage_unseen_by_the_whole, outputs (a) to (d) | GENERAL | DeriveEnergyC3.both_sides_class (SAME TEXT) | `aa40295d29dea1ce0121a4266b283f0346cf1db34f73063c86b04ba18942c513` |
| nonempty_any_two_nonzero | attr-amount-of-energy | C3-X, output (e) (CC-11) | GENERAL | CheckEnergyC3.nonempty_any_two_nonzero (SAME TEXT) | `11789d2fb52e3376894ee8cd86e5bbb16c4beb14f7cd37c1b3142ba0b32955da` |
| c3x_f_sharp | attr-amount-of-energy | C3-X, output (f′) (C8F-11), which widens (f) in place | GENERAL | CheckC38f.c3x_f_sharp (SAME TEXT) | `a64b4aa1acf5c87063e2a12ca4e0981d9699342533ae2fa984cba7866ce2db90` |
| carriage_unseen_by_the_whole_g | attr-amount-of-energy | C3-X, output (g) as corrected (C8F-10) | GENERAL | FREEZE-PREP-2's (SAME TEXT) | `9028c6948b17353457c0283edf8b2e3af37e5aace9d017d293476861dc89686c` |
| bound_needed | attr-amount-of-energy | C3-X, output (g′): where the range of (g) stops | GENERAL | CheckC38f.bound_needed (SAME TEXT) | `dfcf9cf32c59ce222ff2e6c33731efb83b086963dbff1006a063083ba8a5c008` |
| change_of_frame_every_direction | attr-handedness | C4 change_of_frame_every_direction, with (iv) as correction 10 freezes it | GENERAL | CheckC4.change_of_frame_every_direction: (DIFFERS) | `5acca021e7b2d198288aab482dffa6f1fc86357cd8490bbad1f5a04c8222dd25` |
| addVel_line | attr-handedness | C4's test: the composition along one line (an instance of (iv)) | INSTANCE of change_of_frame_every_direction | CheckC4.addVel_line (SAME TEXT) | `66217d74aacc9d99dc33e8333dcccf38ee74425b090a05e04c3cd30698a347b8` |
| c4_hypotheses_met_every_kappa | attr-handedness | C4's guard (correction 11) | GENERAL | CheckC4.c4_hypotheses_met_every_kappa (SAME TEXT) | `c8d63e22b05ea2d2e50320ac87185c52eab832ba82df82698319307141fedd10` |
| c4_hypotheses_jointly_met | attr-handedness | C4's first guard, κ > 0 only (the controller's choice beside correction 11's guard) | GENERAL on κ > 0 | CheckC4.c4_hypotheses_jointly_met (SAME TEXT) | `3ca13e7ce59b916c3b4fe0abc8278f1076f0645268ad4d9c3d6d86d253b79481` |
| whole_value_leaves_modes_unbounded | object-granularity | c3 whole_value_leaves_modes_unbounded, output (i) | GENERAL | DeriveGrain.whole_value_leaves_modes_unbounded (SAME TEXT) | `724bd44c6f9dc68d053a13451dd4a568dd2d7d95092b425a44af6ea72ae52dc3` |
| modes_unbounded_near_one_mode | object-granularity | c3 whole_value_leaves_modes_unbounded, output (ii) | GENERAL | DeriveGrain.modes_unbounded_near_one_mode (SAME TEXT) | `69573e0efa264c4285196785f213f39996777ea03ab8aa1489f23ad401b1be5b` |
| finite_modes_under_band_trips | object-granularity | c4 finite_modes_under_band_trips (its one name, SERIES-ALIGN-10 C10-6) | GENERAL | DeriveGrain.finite_modes_under_floor (SAME TEXT, OTHER NAME) | `8785875361079cb2bc418608d897b455a833f25eab377cf25577f7ab97793cf2` |
| distinguishable_waves_finite | object-granularity | GP-3 distinguishable_waves_finite: (i) without the number, (ii) as correction 9 gives it, (iii) | GENERAL | no | `84ecb14798588a8c0580f033ca13e0279521ecb0232702c5546e7f4e54f46dd5` |
| distinguishable_finite_action | granularity-the-grain | g1 distinguishable_finite_action (L1 in its general form) | GENERAL | CheckGrain.distinguishable_finite_action (SAME TEXT) | `817d7202691a8e4e465b5eee5493701160b3952ada659213737e8b068ffe14f4` |
| packet_scaling | granularity-the-grain | g2 the one scaling statement (L2, L3 and rescaled_comparison are its instances) | GENERAL | FREEZE-PREP-2's (SAME TEXT) | `ade3f5c59896edcc431399098804f34d278622061a3ab8e15d299293976a9113` |
| pure_time_band | object-granularity | TK-1 pure_time_band (the band almost everywhere) | GENERAL | CheckTick.band_floor_ae (SAME TEXT, OTHER NAME); TickScratch.pure_time_band (SAME TEXT) | `3c13eae0290cd53cea915ccfd5e8cbaaaee336aa4a36c81b6c60f0cf486da609` |
| family_attains_band | object-granularity | TK-2 family_attains_band (the two ends almost everywhere, correction 2) | GENERAL | CheckTick.family_attains_ae (SAME TEXT, OTHER NAME); TickScratch.family_attains_band (SAME TEXT) | `9310fa157fc2a126b91b62a6757d01f327c7202a101d59b4ba54a13be5b18200` |
| attains_only_band | object-granularity | TK-3 attains_only_band, AT THE CHECK'S STRENGTH (the band at every occupied mode) | GENERAL | TickScratch.attains_only_band (SAME TEXT) | `c11c6108343572a3fe396375d69dc81889de342100ab1d5c40109ae523c760b0` |
| time_part_band | object-granularity | TK-4 time_part_band, AT THE CHECK'S STRENGTH (hk and the band at every occupied mode) | GENERAL | TickScratch.time_part_band (SAME TEXT) | `d80400ff81086b0dfc7dc669376873b424fc348e97f4a170a36317bf996b47d3` |
| action_same_in_A_units | units-distance-velocity | U-1R, output (f) | GENERAL | DeriveUnitsA2.action_same_in_A_units (SAME TEXT) | `1aeb77283d13b6dee6f3e87e061e6077f67e5ab3483456af43f390de40095dde` |
| energy_factor_from_action | units-distance-velocity | U-1R, output (f), its converse (CU-1: one nonzero action) | GENERAL | DeriveUnitsA2.energy_factor_from_action (SAME TEXT) | `9adef81d353b8e75a47c648c7959c88cccdb6632cf1f28d5ad6e2cdb8c8a4840` |
| log_entry_ratio_hasDerivAt | units-distance-velocity | U-1R, output (a), the derivative | GENERAL | DeriveUnitsA2.log_entry_ratio_hasDerivAt (SAME TEXT) | `841497f31c2defd8f673a59a23f74d511cd77e45e01999f5f9cdb6ef8a5973cc` |
| log_entry_ratio_eq | units-distance-velocity | U-1R, output (a), the identity | GENERAL | DeriveUnitsA2.log_entry_ratio_eq (SAME TEXT) | `38927576d8ffaf1e1ca27c621a7043385e8db47b365278364bce99d8c2d0c6e7` |
| make_ratio_along_path | units-distance-velocity | U-1R, output (b), on a path in a real normed space of places | GENERAL | DeriveUnitsA2.make_ratio_along_path (SAME TEXT) | `1319148ef3e9741565611614415d284d5c0ad6d306a97ba47141a0bf83dd6861` |
| one_rate_iff_work_difference_integral_zero | units-distance-velocity | U-1R, output (c) | GENERAL | DeriveUnitsA2.one_rate_iff_work_difference_integral_zero (SAME TEXT) | `fd473a03cefd108c82a75eaaeac68cf4e1d0d9b347a0c313d8859fb120d3192c` |
| balance_for_every_ratio_anySpace | units-distance-velocity | U-1R, output (d), the general counterexample in every real normed space of places (CU-14) | GENERAL | DeriveUnitsA2.balance_for_every_ratio_anySpace (SAME TEXT) | `a605600ab35882506c37d58d1455f0213d79c505eb7aa8328809bd1a1dc13305` |
| same_holding_iff_ratio_stationary | units-distance-velocity | U-1R, output (a′) (CU-14) | GENERAL | DeriveUnitsA2.same_holding_iff_ratio_stationary (SAME TEXT) | `4a492bd29282b45d6beb20232b7ce5b965c92925083e8fd723d2311383acda3b` |
| same_holding_on_connected_iff | units-distance-velocity | U-1R, output (c′) (CU-14) | GENERAL | DeriveUnitsA2.same_holding_on_connected_iff (SAME TEXT) | `14dfbf4a3553af1fd74fc0e12528153bd604b7a6b2608615fcbd509e4a137782` |
| mode_ratio_same_iff | units-distance-velocity | U-1R, output (e), pure modes | GENERAL | DeriveUnitsA2.mode_ratio_same_iff (SAME TEXT) | `91388639f463746e4a3cb239e8605f3f3f483b65ea678ccccbcacbf2c0102617` |
| select_form_colour | space-colour | c6 (i) select_form_colour (C30's words) | GENERAL | DeriveColourC6.select_form_colour (SAME TEXT) | `c0aa14c898ca99125417b2696434c6785b840f18036350ab1c7bfb6ee53056a4` |
| closed_cycle_lattice | space-colour | c6 (ii) closed_cycle_lattice | GENERAL | DeriveColourC6.closed_cycle_lattice (SAME TEXT) | `d8e6747e4707aed764e4905d22f821be299d0ece39434b2bfa74f6b5b7b92305` |
| FreezeGeoDefs (c2, c3, c5) | object-geometry | definitions | DEFINITIONS | compiled, no sorry | `5b0a0a059cfdeabd5a7f3eb979a3ca1e4b1b641fc3319ce419b95f79c2ff079f` |

Holders: each row is held by its derivation's document; g1 and g2 by `granularity-the-grain`, as the coordinator directs (build order 6). Cited, not held: `invariant_signed_dichotomy` and `bound_needed` (held by `attr-amount-of-energy`, order 45; cited by `space-inertia`, 50, and `units-distance-velocity`, 58). GP-3, c3 and c4 are cited by `granularity-the-grain` (6), which comes before `object-granularity` (22) in the build order; the rows keep `object-granularity` as holder by C10-6, as that SPEC's H2 says ("GP-3, c3, c4 stay with `object-granularity` (C10-6; S1), cited here"): the project manager's to confirm against the build-order holder. No statement is proposed twice, and none repeats a row of `plan\FROZEN.json`.

## 3. Premise labels, card by card (as each derivation's premise table labels them)

| Name | Premise labels (the derivation's table) |
|---|---|
| collapse_changes_overlapped_odds | mathematics (the core); its reading: the odds' form (UNTRACED), P-WAVE-KEPT (UNTRACED), OPT-PLACE (UNTRACED), FILTER-KEPT (UNTRACED); w = 1/f on CS-P15's rulers (DERIVED for a body alone outside its content; UNTRACED for several bodies; found on file not to be the rods inside any round amount, Document 6) or, with no grid, BRIDGE E7 with CARRIER-VOL (UNTRACED) |
| joint_data_kept_by_pairing_map | mathematics; its reading: JOINT (UNTRACED), the outcome forms (UNTRACED; N5 (d2)) |
| occ_joint_change | mathematics; its reading: JOINT (UNTRACED) |
| density_identity_of_ratio_on_open | mathematics (the identity theorem); law (T) enters as hLawm, hLawp (DERIVED, Document 6, D0-K; at T⁻ and T⁺ on Document 6's STUB-AT-ONCE) on CS-P15's rulers (status as in OC-1); P13 (UNTRACED); real-analytic shares from a top frequency (K-X.13 NOT FIXED) with A5 (UNTRACED), Lemma B |
| ratio_on_open_forces_one | mathematics; A's units: f → 1 at infinite distance (DEFINITION); hH = (f⁻)² − c²(f⁺)² real-analytic, which law (T) on CS-P15's rulers with (a) gives through 'harmonic implies real-analytic' (mathematics still to supply); the place-by-place form needs unique continuation (Aronszajn), not in Mathlib |
| outcome_chance_bounds | mathematics; the odds' nonnegativity and normalization: the three chance premises and REGION-ACTION (UNTRACED) |
| outcome_chance_positive_iff | mathematics; SOUND (UNTRACED registration) as the hypothesis sound; the odds: the three chance premises, REGION-ACTION (UNTRACED) |
| regroup_of_count | mathematics (pigeonhole); its physics statement: σ supplied by the outcome's form (X-14, UNTRACED physically), INCOMING-PARTITION (UNTRACED), the index j is the incoming family's |
| one_or_several_of_fields | CAND-OUT and COMPLETE (DEFINITION; COMPLETE with WHOLE-TURN, the standing-wave axiom, AXIOM); the definitions CollisionCandidate, CanProduceFrom (DEFINITION); JOINT (UNTRACED registration) for R2's carrier |
| collision_readings | JOINT (UNTRACED), SOUND (UNTRACED), OCCURS (REGISTRY 2.1; its formal reading UNTRACED); hx, every member Complete, is carried by 3.3's physics derivation on SUCC-INPUT (REGISTRY 2.3; formal reading UNTRACED) and SOUND |
| pair_iff | mathematics; its reading: SA-5's pair for the whole (H-SA5, FOLLOWS on its labels, which carry A3-M, UNTRACED), q (FOLLOWS, SA-5), CARRIED (HYPOTHESIS) |
| invariant_signed_dichotomy | mathematics; its reading: INV-STORE (HYPOTHESIS: SA-5 for each store, carrying A3-M for each store, UNTRACED), γ-STORE (UNTRACED), VAR (IMPORT), CARRIED (HYPOTHESIS), H-SA5 (A3-M, UNTRACED) |
| identity_8f | mathematics on the class C3-X (its clock kᵢ = q(1 + δᵢ(1 − q)), a DEFINITION of the class) |
| both_sides_class | mathematics; the class (DEFINITION); BIND-ENTRY (DEFINITION) for the signed entries |
| nonempty_any_two_nonzero | mathematics |
| c3x_f_sharp | mathematics on the class C3-X |
| carriage_unseen_by_the_whole_g | mathematics on the class C3-X; rests on (8f) (identity_8f) |
| bound_needed | mathematics on the class C3-X |
| change_of_frame_every_direction | SR1-LINE (hSR1, FOLLOWS in SR-1); K0, K+ (FOLLOWS); S-I with E-R (hturn, L-4); A-2 with COMP (hcomp, L-3); A-1e (hrest) and L-1e (hvel): UNTRACED readings of the anchor's words, which carry the converse (rest_vel_iff_inside); SA-2's linearity for (v) |
| addVel_line | mathematics |
| c4_hypotheses_met_every_kappa | mathematics (a non-emptiness guard) |
| c4_hypotheses_jointly_met | mathematics (a non-emptiness guard) |
| whole_value_leaves_modes_unbounded | mathematics |
| modes_unbounded_near_one_mode | mathematics |
| finite_modes_under_band_trips | mathematics; S-BAND (not derived; against the textbook continuum) enters only as its hypothesis, the instance σ = s = ħ |
| distinguishable_waves_finite | mathematics; SPEC-DISC (DERIVED) as hdisc; its instance K = E_cap,O/ħ on each internal space with H-FLOOR(a) (DERIVED), with A6 (UNTRACED) for the cap |
| distinguishable_finite_action | mathematics; its reading: A3 (UNTRACED: how a displacement acts on each mode) and A4 (UNTRACED: a registered change is distinguishable at η < 1); no A2, no CB-INSIDE, no finite energy, no standing-wave axiom |
| packet_scaling | mathematics; its readings: CONT-O true without A1 (L2) and, in space, without CB-INSIDE (L3); A1, CB-INSIDE are the premises whose absence the instances show (A1 DERIVED, CB-INSIDE UNTRACED) |
| pure_time_band | the packet (DERIVED: A2's structure, ω_j ≥ 0, finite action); A3 (UNTRACED: the candidate is the translate, canonical_pairing); A4 (UNTRACED: a successor passes when ‖A‖ ≤ η); the band (HYPOTHESIS of the class) |
| family_attains_band | the packet (DERIVED: A2's structure, ω_j ≥ 0, finite action); A3 (UNTRACED: the candidate is the translate, canonical_pairing); A4 (UNTRACED: a successor passes when ‖A‖ ≤ η); the band (HYPOTHESIS of the class) |
| attains_only_band | the packet (DERIVED: A2's structure, ω_j ≥ 0, finite action); A3 (UNTRACED: the candidate is the translate, canonical_pairing); A4 (UNTRACED: a successor passes when ‖A‖ ≤ η); the band (HYPOTHESIS of the class) |
| time_part_band | the packet (DERIVED: A2's structure, ω_j ≥ 0, finite action); A3 (UNTRACED: the candidate is the translate, canonical_pairing); A4 (UNTRACED: a successor passes when ‖A‖ ≤ η); the band (HYPOTHESIS of the class) |
| action_same_in_A_units | A3.2 (AXIOM); SA-4 (DEFINITION) |
| energy_factor_from_action | A3.2 (AXIOM); RATE (DEFINITION) |
| log_entry_ratio_hasDerivAt | the balance of each make d(f·μ)/ds = f·μ·w/c²: A3.1 with A3.2 (AXIOM) and MOMENT (AXIOM); P4, the work reading (DEFINITION); P3-ONE (DEFINITION) |
| log_entry_ratio_eq | mathematics |
| make_ratio_along_path | the balance of each make d(f·μ)/ds = f·μ·w/c²: A3.1 with A3.2 (AXIOM) and MOMENT (AXIOM); P4, the work reading (DEFINITION); P3-ONE (DEFINITION) |
| one_rate_iff_work_difference_integral_zero | the balance of each make d(f·μ)/ds = f·μ·w/c²: A3.1 with A3.2 (AXIOM) and MOMENT (AXIOM); P4, the work reading (DEFINITION); P3-ONE (DEFINITION); ONE-RATE is its conclusion |
| balance_for_every_ratio_anySpace | the balance of each make d(f·μ)/ds = f·μ·w/c²: A3.1 with A3.2 (AXIOM) and MOMENT (AXIOM); P4, the work reading (DEFINITION); P3-ONE (DEFINITION); AXW (AXIOM) met by every member (step 7) |
| same_holding_iff_ratio_stationary | the balance of each make d(f·μ)/ds = f·μ·w/c²: A3.1 with A3.2 (AXIOM) and MOMENT (AXIOM); P4, the work reading (DEFINITION); P3-ONE (DEFINITION) |
| same_holding_on_connected_iff | the balance of each make d(f·μ)/ds = f·μ·w/c²: A3.1 with A3.2 (AXIOM) and MOMENT (AXIOM); P4, the work reading (DEFINITION); P3-ONE (DEFINITION) |
| mode_ratio_same_iff | AXW, E = n·s·ω (AXIOM); PURE (mathematics) |
| select_form_colour | the standing-wave axiom, TRIP-PHASE (AXIOM); TRIP-SIGN (UNTRACED) when the return is −1 in (ii); SEL-Q.generic's colour row and the energy bound (EXPLANATION) for the targets; C0 = CC-P01, CC-P02 (UNTRACED) for the instance |
| closed_cycle_lattice | mathematics; its reading: READ-TURN (UNTRACED) |
| FreezeGeoDefs (definitions c2, c3, c5) | DEFINITION throughout; the seven Forms' selections UNTRACED (as the file's section says); item 4's words for 𝔮 are being widened by SERIES-ALIGN-11 (the Lean is unchanged) |

## 4. Where the rows differ from the brief's list, and why

1. **`invariant_store_C3` (named in the brief) is not a row of its own.** The corrected derivation (FIX-C3-8F) replaces it in the freeze by its general form, C3 (h) in the signed form `invariant_signed_dichotomy`, of which it is the instance with every entry positive (`c3h_instance`, `FixC38f.lean`); PROOF_GATE G2 and G7: taken away, it leaves no claim unproved. It is named in that row. Nothing is weaker: it follows from the row.
2. **The same for the instances the corrected cards replace in place:** C3-X (f), `c3x_f` (instance of (f′) `c3x_f_sharp`); C3-X (e) as printed, `both_sides_nonempty` (instance of `nonempty_any_two_nonzero`); C3-X (g) on −1 ≤ δᵢ, `c3x_g` (instance of the corrected (g)); L2, L3 and `rescaled_comparison` (instances of g2). Each is named in its row.
3. **C3-X (g) is written by FREEZE-PREP-2** from C8F-10's words (−2 ≤ δᵢ ≤ 1, `HasFDerivAt` part of the statement): no scratch holds that exact text. Its name `carriage_unseen_by_the_whole_g` is FREEZE-PREP-2's. It is proved (the test).
4. **g2 is written by FREEZE-PREP-2** from the SPEC card's words and its three instances at their common generality (the card's inputs λ_x, λ_t, d > 0), with the definition `scale` (it joins the check's `scaleTime` and `scaleSpace`) and the name `packet_scaling`, both FREEZE-PREP-2's. Its row is marked "statement written by FREEZE-PREP-2; to be checked before the freeze". The test proves it and the three instances; its proof uses only d ≠ 0 and λ_t ≥ 0. L2 and L3 as the check states them are on `scaleTime` and `scaleSpace`, which are `scale` at those values up to the definitions' form; frozen on g2, they would be restated on `scale`.
5. **DERIVE-ENERGY-C3's other outputs are not proposed, because the brief's list for it does not name them:** C3 (a), (b), (c), (e), (f), (g) (scratch: `centre_momentum_every_clock`, `whole_energy`, `cq_hasFDerivAt`, `ratio_dichotomy`, `positive_first_order` with `positive_one_sided′` and `same_derivative_at_touch′`, `signed_one_sided`), C3-T (an instance of C3) and A3M-X (a), (c) (`merge_balances_without_A3M`, `inertia_clause_iff`). Each is checked (CHECK-DERIVE-ENERGY-C3, V12 AGREE AFTER CORRECTION) and fixed; they are ready if the project manager adds them. C3 (b′) and C3 (g′) are in no scratch and checked by no one: not this round.
6. **C4's first guard `c4_hypotheses_jointly_met` (κ > 0) is proposed as optional** beside correction 11's guard `c4_hypotheses_met_every_kappa` (the corrected card's guard): the brief names "the three proved statements", and the derivation leaves the first guard to the controller.
7. **U-1R is proposed conjunct by conjunct** (ten rows), each in the scratch text that proves it. The card's own G2 note allows (a) to (c) to be carried by calls of CS-H (ii)'s step instead; the project manager may drop those four rows (`log_entry_ratio_hasDerivAt`, `log_entry_ratio_eq`, `make_ratio_along_path`, `one_rate_iff_work_difference_integral_zero`).
8. **c3 of DERIVE-GRAIN-PREMISE: both outputs are proposed**, as the card lists them; (i) follows from (ii) with n₀ := 0, ε := 1 (G2), so (ii) alone would carry both.
9. **OC-1's name.** Correction 16 offers the core's own name `volumeOdds_eq_iff_pairwise_ratio`; the row keeps the derivation's name `collapse_changes_overlapped_odds`. The project manager's choice; renaming changes the hash.
10. **FU-2's name.** The fusion draft holds a declaration `outcome_chance_positive_iff` with the R1-specific statement; the corrected card gives this name to the reading-free form, and the draft's becomes a one-line instance under another name when it is re-based.

## 5. Not this round, each with why

1. **TK-8** (`least_step_attained`, with `continuous_pure_pairing`; its corollary `least_step_strict`): added by FIX-DERIVE-TICK after correction 6; checked by no one but the fixer.
2. **The tick's almost-everywhere restatements of TK-3 and TK-4** (`hband`, `hk` almost everywhere in `attains_only_band`, `time_part_band`, `pairing_of_k_zero`): the fixer's alone. TK-3 and TK-4 are proposed at the check's strength instead. TK-1's and TK-2's almost-everywhere forms ARE proposed: their texts are, name apart, the checker's own `band_floor_ae` and `family_attains_ae`, proved by the checker, so someone besides the fixer has checked them.
3. **`change_of_frame_SL2C` (C4-2):** a GAP. Only its composition conjunct is proved (`actsAs_comp`); missing from Mathlib and both roots: (a) the determinants of `alongLine` (1) and of `turnOf Q` (det Q); (b) the SU(2) cover of SO(3); (c) the determinant of X ↦ AXA† on the readings, |det A|⁴; (d) the kernel ±1.
4. **C11-6's card, (8f) for every δᵢ < −2:** words only (CHECK-C3-8F section 2; one witness in Lean, `f_needs_lower_bound`, δᵢ = −5); SERIES_ALIGN_11_QUEUE puts it into the C3 rows as `to state`.
5. **DERIVE-C2-FDR, DERIVE-APART, DERIVE-T, DERIVE-OPT, DERIVE-STEP-OBS, DERIVE-ISPEED:** not yet checked and fixed.
6. **TK-5, TK-6, TK-7:** conditional in the derivation itself: frozen only if SPEC 3.5 (v)'s card takes R6 item 3 and R7 (the controller's decision). Their Lean is on file: `step_top` (`DeriveTick.lean`); `ml_ineq`, `zero_energy_floor`, `class_floor_zero`, `class_tick_attained` with `duo` (`CheckTick.lean`); TK-6's equality cases are not drafted.
7. **C4's angle (2.4)** and **c6 (iii) `turns_of_geometry`:** words only (section 6).
8. **GP-3's number** (at most (1 + 2√2/√(1 − η))^{2N(8K/(1 − η))} members): frozen only after the controller decides G7 for it (the derivation's card).
9. **DERIVE-INERTIA-A1:** no card to freeze (N = 0).
10. **`fusion_totals_test`** (the instance A := Fus ∘ σ of `collapse-decay`'s D-2, held there) and **`phase_sources`** (FU-3's physics statement, drafted): not in the brief's list for this derivation; `fusion_totals_test` is an instance.
11. **g3 of `granularity-the-grain`** (call chains, no new proof): not a statement to freeze.

## 6. Cards whose corrected words I could not write as Lean exactly, and why

1. **C4 (iv), the angle (2.4) with its sense.** The derivation freezes it as "a stated obligation" in words, with "no Lean text yet": writing it means choosing how the angle α between u₁ and u₂ and the half-angle θ ∈ [0, π) are expressed (and the sense from u₁ toward u₂), a formalization no derivation or check has given. Not written.
2. **c6 (iii) `turns_of_geometry`.** The derivation says its Lean statement is "to state after a2", over the corrected `FreezeGeoDefs.QuadraticForm` with `IsMember` and over `InternalForm`, once `object-geometry` a2 has shown the constructors members; (c) also needs the continuous flows of the circle's isometries (perhaps not in Mathlib). Not written.
3. **(8f) for every δᵢ < −2 (C11-6).** Words only on file; the derivation and its check give no general statement in Lean.
4. **GP-3 was written, but by me, and needs an independent read before it is frozen.** No Lean statement of GP-3 is on file. The row's statement puts the card's words on `ℓ²(ι) = lp (fun _ : ι => ℂ) 2`: energy `Σ' ω i ‖u i‖²` with its summability, `P_Ω u` as `partOn (hdisc Ω).toFinset u` (a definition I wrote: `Σ_{i ∈ S} lp.single 2 i (u i)`), (i) finiteness without the number, (ii) with correction 9's "every Ω with P_Ω u ≠ 0", (iii) the waves `√(K'/ω i) e_i` with energy exactly K′ and orthogonal. It elaborates; it is not proved; (ii) and (iii) were checked by hand against the card's own steps (`tail_share_le`, `truncated_mean_core`).
5. **g2 was written by me** (section 4, item 4); proved by the test, not yet checked.
6. **C4 with correction 10** is the derivation's own text ("elaborates against gemini's modules"), but is not proved in that form; listed in section 0.

## 7. Compile results

Each core file was copied byte for byte (checked with `cmp`) into `LEAN\patterns_codex2\freeze_prep_2\` and compiled from `LEAN\patterns_codex2\` with `lake -d <root> env lean freeze_prep_2/<file>` (`run_one.sh`, which waits while any `lean.exe` or `lake.exe` runs). Logs beside each copy.

| Core file | Root (`lake -d`) | Exit | `sorry` warnings | Other warnings, errors |
|---|---|---|---|---|
| `Round2_C2Core.lean` | `LEAN\patterns_codex2` (Mathlib only) | 0 | 5 | 0, 0 |
| `Round2_FusionCore.lean` | `LEAN\patterns` (imports `CollapseFromObservation.Decay`) | 0 | 5 | 0, 0 |
| `Round2_EnergyC3Core.lean` | `patterns_codex2` (Mathlib only) | 0 | 8 | 0, 0 |
| `Round2_HandC4Core.lean` | `patterns_codex2` (Mathlib only; `gam` copied from the gemini root) | 0 | 4 | 0, 0 |
| `Round2_GrainCore.lean` | `patterns_codex2` (Mathlib only) | 0 | 4 | 0, 0 |
| `Round2_GrainTheGrainCore.lean` | `patterns` (imports `MinimumScale.Pairing`) | 0 | 2 | 0, 0 |
| `Round2_TickCore.lean` | `patterns` (imports `MinimumScale.Pairing`) | 0 | 4 | 0, 0 |
| `Round2_UnitsCore.lean` | `patterns_codex2` (Mathlib only) | 0 | 10 | 0, 0 |
| `Round2_ColourCore.lean` | `patterns_codex2` (Mathlib only) | 0 | 2 | 0, 0 |
| `FreezeGeoDefs_copy.lean` (byte copy of the definitions file) | `patterns` | 0 | 0 | 0, 0; every `#print axioms`: `propext`, `Classical.choice`, `Quot.sound` |
| `TestCardG.lean` (test of C3-X (g)) | `patterns_codex2` | 0 | 0 | standard axioms only |
| `TestPacketScaling.lean` (test of g2 and its instances) | `patterns` | 0 | 0 | standard axioms only |

Definitions copied into the cores, each named in its docstring: `volumeOdds`, `pair`, `joint`, `occ` (the patterns root's `CollapseFromObservation`); `gam` (gemini); `outcomeChance` (the decay draft; held by `collapse-decay`); `Fus`, `Sep` (the fusion draft); `cq`, `dcq`, `kx`, `dkx` (the energy scratch and check); `formK`, `alongLine`, `turnOf`, `addVel` (the C4 check); `harm`, `readJ`, `readE`, `Wave`, `ColourTargets` (the colour derivation's section 8); `ovl` (the grain check). New definitions, FREEZE-PREP-2's: `partOn` (GP-3) and `scale` (g2).

## 8. Findings for the project manager (nothing changed)

1. **`freeze_hash.py` stops at a `let … :=` inside a statement.** Its statement ends at the first `:=` at depth 0, so for `c4_hypotheses_met_every_kappa` and `c4_hypotheses_jointly_met` the hash covers only the text up to `let 𝒞 : Set (ℝ × E →ₗ[ℝ] ℝ × E)`; `verify_codex_lean.py` would not see a change after it. Each such row also carries `sha256_full_statement` (the whole statement to the proof's `:= by`). Five rows already in `plan\FROZEN.json` have the same cut (`ratio_mean_after_zero_one_reweight`, `weighted_wedge_sum_identity`, `weighted_wedge_sum_zero_every_point_iff`, `cyclic_shift_injective_reweight`, `two_point_split_nonzero_wedge`: their `statement` fields end at `let …`).
2. **`verify_codex_lean.py` compares `def` blocks only,** not `structure`, `abbrev` or `instance` blocks. `CollisionCandidate` and `ColourTargets` are structures; the rows that freeze them carry their own sha256 in `definitions`, and the definitions row of the Geometry file lists every top-level definition, structure, abbreviation and instance with its sha256.
3. **Statements and section variables.** Some statements rest on a section `variable` (`density_identity_of_ratio_on_open`; the energy, C4, tick, Fusion and grain rows), as the scratch states them, so that the text is the scratch's; the hash covers the text, not the context, as for MomCore's rows.
4. **`y.count`** appears only inside the Lean text of FU-1's statement (the library's own name of a family's number of daughters); it is code, not a word of this report.

## 9. No watering down (physics item 9), told

- **Narrowed, at the brief's hard limit:** TK-3 and TK-4 are frozen with `hband` (and `hk`) at every occupied mode, the strength the check verified, while the corrected cards take them almost everywhere. Where: rows `attains_only_band`, `time_part_band`. Why: the almost-everywhere forms are the fixer's alone (the brief: not this round). When they are checked, those two rows are replaced by the corrected statements (same names). No premise of general relativity is assumed by the narrowing.
- **Not a weakening:** the instances listed in section 4 (`invariant_store_C3`, `c3x_f`, `both_sides_nonempty`, `c3x_g`; L2, L3, `rescaled_comparison`) follow from their rows; correction 10's C4 is stronger than the proved C4, and the proved one follows from it.
- Nothing else is narrowed. No statement was changed to make it freeze.

## 10. Unreviewed laws and imports the rows rest on

As the premise column of section 3 names them: CS-P15 for several bodies (UNTRACED; found on file not to be the rods inside any round amount, Document 6), P13, the odds' form, P-WAVE-KEPT, OPT-PLACE, FILTER-KEPT, CARRIER-VOL, JOINT, the outcome forms (UNTRACED); a top frequency (NOT FIXED) with A5 (UNTRACED); SOUND, SUCC-INPUT's and OCCURS' formal readings, INCOMING-PARTITION, the three chance premises and REGION-ACTION (UNTRACED); INV-STORE, CARRIED (HYPOTHESIS), γ-STORE, A3-M (UNTRACED), VAR (IMPORT); A-1e and L-1e (UNTRACED readings that carry the converse); A3, A4 (UNTRACED) for the packets and for g1; CB-INSIDE (UNTRACED) for g2's reading; S-BAND (not derived; a hypothesis of c4 only); TRIP-SIGN, READ-TURN (UNTRACED); K_G (UNTRACED), X-m (NOT FIXED) where the units rows are read on a Form. The rows themselves are mathematics on these as named hypotheses.
