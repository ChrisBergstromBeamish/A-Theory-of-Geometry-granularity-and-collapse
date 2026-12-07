**State: DONE (64 of 65; one row not done), Sun 6 December 2026, 20:44 to 21:50 PST (by `date`), on the 2026 Laptop.** LEAN-WRITER-5L-4, the one Lean writer of `LEAN\patterns` for ROOT-L part 4 of `plan\STAGE1_WRITING_PLAN.md`, the last part of stage 1 (template T4; series T2; model LEAN-W3; PRE_PROOF_GATE's last section, msg_1463). THEORY_COMMON read (and its read-first list: PREMISE_RULE, PROOF_GATE, IRON MAN protocol, WORDS, COMMON_RULES' Words, the article template); GR_PROMPT.md read; PHYSICS_RULES read; parts 1 to 3's hand-backs and work folders read. **64 of 65 statements done: 45 PLACE placed, 19 WRITE proved from their cards. One WRITE row not done: R475 `roundLaplacian_eq_hopf_operator` (section 2: what it needs; the statement is not at fault).** 24 new modules (the plan's 25 less R475's `HopfCoordinates.lean`; `ReceiversGeneral.lean` replaced by the sibling `ReceiversGeneralB.lean`, the project manager's decision), built, kernel-checked, hash-confirmed. FROZEN.json not edited (section 6 has the rows). Work: `reviews\LEAN-WRITER-5L-4_work\`; state file `reviews\LEAN-WRITER-5L-4_STATE.md`; scratch `LEAN\patterns_codex2\lean_writer_5l_4\`.

# LEAN-WRITER-5L-4 · hand-back

## 0. In brief

- **Statements:** 64 of 64 done rows are the frozen text character for character: `tools\freeze_hash.py`'s own functions recompute `sha256_full` and `sha256` (v1) equal to the row's on the placed root files (`check_hashes.py --root`, `check_hashes_root.json`: EQUAL 64 of 65; R475 FILE MISSING, not done). Every definition block a row lists recomputes equal too: R218/R219/R117 `Jn`, `En`, `Kc`, `Qc`; R137/R140 `Oee`, `Ooe`, `Oeo`, `Ooo`; R250 `S`, `offsetAlong`; R258 `tiltedMean`; R229 `oddsCentre`, `ownCentre`; R473 `rightCircleSq`, `squashedLaplacian`. No statement of the part was already in the root by hash (`find_in_root.py`: none; the name `capacity` exists in `quarks/Quarks/Up/Wholes.lean`, another statement).
- **Build:** one `lake build` naming the 24 new modules only, `--log-level=error`: exit 0, 87 s, only those 24 built (`build_run.txt`). Before it, `lake build --no-build` on every import of the 24: "All targets up-to-date (18605 jobs)". No other build in the root.
- **Kernel checker:** `lake env leanchecker <Module>` on each of the 24: exit 0, no message (`leanchecker_run.txt`).
- **Axioms:** the 64 rows (`Axioms.lean` in the scratch folder, importing the 24 built modules; `axioms_output.txt`): `[propext, Classical.choice, Quot.sound]`, 64 of 64, no `sorryAx`. No row of this part is private.
- **Forbidden tokens:** no `sorry`, `admit`, axiom declaration, `native_decide`, `unsafe`, `implemented_by`, `set_option` in any new file.
- **Pseudo code (msg_1463):** each of the 19 WRITE theorems carries its card's pseudo code word for word in its docstring (cut from the card file by `compose_lib.card_pseudo`), above the statement; the proof's comments name the card's steps; section 4 lists every step done another way or not done. The 45 PLACE rows have no card file; their docstrings keep the source's text under a header line with the row, its hash, its class and premises (parts 1 to 3's form).
- **Other checks:** `project\tools\check_L.py` (`check_L.md`): REGION 0 in all 24 files (L here is a length of an interval or an exposure). `project\tools\check_words.py` (`check_words.txt`): the hits are Lean code (`count` binders, `ev.count`, `Census.inventoryCounts`), the sources' docstrings and notes quoted word for word ("All counts, rates, window endpoints and ranks…", "the chain rule"), and two module titles of mine, "the matched count" (PatternFlavour) and "the line count" (SpaceColour), which follow the Lean names `matched_placement_count`, `line_count_iff` (a number of placements, of lines; not the amount of energy). Section 7, item 3.
- **Tokens:** about 520,000 of context (an estimate; the harness's own count is not visible to me).

## 1. The files (all new; no existing file of the root changed)

| Module (root path) | Rows | Lines | sha256 (first 16) | Namespace |
|---|---|---|---|---|
| `Patterns/Stage1/AttrMagnetism.lean` | R582 ×5, R587, R588 ×2, R590 ×2, R591 | 741 | `0e4af142d2d59199` | `Stage1.AttrMagnetism` |
| `Patterns/Stage1/AttrAntiparticle.lean` | R613, R614 | 148 | `7365ca9efc1728c3` | `Stage1.AttrAntiparticle` (inner `Anti` kept) |
| `Patterns/Stage1/ForceElectrostaticOverlap.lean` | R100, R218, R219, R117, R137, R140, R250, R254 ×2, R258 | 521 | `a217a16c22d942d4` | `Stage1.ForceElectrostaticOverlap` (inner `Charge` kept) |
| `Patterns/Stage1/ForceGravityOverlap.lean` | R229 | 142 | `b514f269dcce277a` | `Stage1.ForceGravityOverlap` |
| `forces/Forces/Shared/OddsOffset.lean` | R268, R284 (WRITE) | 308 | `33f80ebcf74f9228` | `Forces.Shared.OddsOffset` |
| `Patterns/Stage1/ForceStrongOverlap.lean` | R264 | 64 | `7ebb6f200d9a0e01` | `Stage1.ForceStrongOverlap` |
| `Patterns/Stage1/UnitElectricCharge.lean` | R532 | 72 | `e34a62a7b7540821` | `Stage1.UnitElectricCharge` (inner `Charge` kept) |
| `Patterns/Stage1/SpaceColour.lean` | R484, R481, R482, R483 ×2 | 684 | `3b533a64c8f8a43a` | `Stage1.SpaceColour` (inner `WaveCone` kept) |
| `Patterns/Analysis/FlavourGeneral.lean` | R492, R493, R494, R495, R499, R496 (WRITE) | 483 | `299cb0a868b5ffef` | `Patterns.Analysis.FlavourGeneral` |
| `Patterns/Geometry/ModalEvolution.lean` | R497 (WRITE) | 87 | `6fe93c7aae2a9d98` | `Patterns.Geometry.ModalEvolution` |
| `Patterns/Spaces/Spin/Signs.lean` | R474 (WRITE) | 78 | `fcef6dbef8ff7341` | `Patterns.Spaces.Spin.Signs` |
| `Patterns/Spaces/Spin/Squashed.lean` | R473 (WRITE) | 99 | `f9b3ad5ad099e049` | `Patterns.Spaces.Spin.Squashed` |
| `Patterns/Analysis/ReceiversGeneralB.lean` (planned: `ReceiversGeneral.lean`) | R516, R517, R748 (WRITE) | 300 | `9120342b5864f5a5` | `Patterns.Analysis.ReceiversGeneralB` |
| `Patterns/Stage1/QuarkAttributes.lean` | R446 | 84 | `ec2eed62d3987484` | `Stage1.QuarkAttributes` |
| `quarks/Quarks/Down/ElectricGeneral.lean` | R447 (WRITE) | 56 | `9e441bc2f101af06` | `Quarks.Down.ElectricGeneral` |
| `Patterns/Stage1/QuarkUp.lean` | R707, R708, R714 | 127 | `efc23656c3b813af` | `Stage1.QuarkUp` |
| `quarks/Quarks/Top/WholesGeneral.lean` | R735 (WRITE) | 58 | `c712d5cf5ebae380` | `Quarks.Top.WholesGeneral` |
| `Patterns/Finite/RanksGeneral.lean` | R732 (WRITE) | 81 | `672de69a76bb1350` | `Patterns.Finite.RanksGeneral` |
| `particle-patterns/ParticlePatterns/Unrouted.lean` | R745 | 61 | `04f23e88f6982f01` | `ParticlePatterns.Unrouted` |
| `Patterns/Stage1/PatternFlavour.lean` | R763 ×2, R764 ×2 | 217 | `0ff1b9b4c4140ec1` | `Stage1.PatternFlavour` |
| `Patterns/Stage1/PatternInertia.lean` | R772, R777; R773 (WRITE) | 176 | `679ef0a6246ccbc6` | `Stage1.PatternInertia` |
| `Patterns/Stage1/ParticleElectron.lean` | R787, R791 | 110 | `adee30315564aa9c` | `Stage1.ParticleElectron` |
| `Patterns/Stage1/ParticleTau.lean` | R797 | 63 | `3947cb0af22bed08` | `Stage1.ParticleTau` |
| `Patterns/Stage1/ParticleHiggs.lean` | R815 (WRITE) | 75 | `bea02397e0352d4c` | `Stage1.ParticleHiggs` |

Full sha256 of each file: `reviews\LEAN-WRITER-5L-4_work\sha256_files.txt`.

- **Lakefile and roots: no change.** Every module lies under a library's source folder (`Patterns`, `Forces` = `forces/`, `Quarks` = `quarks/`, `ParticlePatterns` = `particle-patterns/`), so `lake build <Module>` finds it. No root import file edited.
- **Composed by script, scratch first** (parts 1 to 3's method and form): `compose_modules.py` with `compose_lib.py` (part 3's, this part's rows and header) and `leandecls.py`; `slice_region` copies a region of a proving file with only what its rows need, in the file's own order and sections, non-row theorems made private, comments and `#print` lines dropped. The WRITE proofs were developed in `lean_writer_5l_4\test\` (`wtest.py`: the frozen statement read from FROZEN.json itself, joined to the proof under development in `proof_src\`). Every module was elaborated in scratch with `lake env lean` from the root (exit 0, 0 errors, no `sorry`; `logs\place_round1.txt`, `logs\write_round1.txt`), then copied to the root with no-clobber and checked equal byte for byte (`cmp`). Each module note quotes its sources' own notes (premises and labels) word for word, with their comment markers taken off (`src_note`); a note that quotes the author with a message number is not copied (QuarkUp's: its premise register is named instead).

## 2. Per statement (hash equal: yes for all 64 done)

`file_placed` (path:line) and the full Lean name of each are in `rows.json`.

| # | Row | Kind | Name | Source (PLACE) or card (WRITE) |
|---|---|---|---|---|
| 167 to 177 | R582 ×5, R587, R588, R590, R591, R588, R590 | PLACE | `path_comparison_centre_force`, `m1_gauge`, `calibrated_momentum_rate`, `uniform_drive_impulse`, `path_angle_loop`, `independently_preparable_joint_readings`, `sampled_readout_general`, `susceptibility_identity`, `curl_has_no_source`, `sampled_pair_moments`, `susceptibility_signs` | fix_drafts_4/AttrMagnetism.lean |
| 178, 179 | R613, R614 | PLACE | `Anti.continued_readings_general`, `Anti.modal_room_general` | fix_drafts_4/GeneralBatch1.lean |
| 180 | R100 | PLACE | `Charge.registered_angle_not_charge` | fix_drafts_4/GeneralBatch1.lean |
| 181 to 183 | R218, R219, R117 | PLACE | `like_pair`, `mirror_pair`, `circular_iff_no_mirror_cross` | fix_local_factor/DeriveLocalFactor.lean |
| 184 to 189 | R137, R140, R250, R254 ×2, R258 | PLACE | `e4i_iff_parity`, `equal_sizes_iff_parity`, `route_a_reversal_iff`, `stationary_odd`, `stationary_interaction_even`, `tilted_mean_mono` | fix_route_a/DeriveRouteA.lean |
| 190 | R229 | PLACE | `offset_zero_on_region_iff_factor_const` | fix_local_factor/DeriveLocalFactor.lean |
| 191, 192 | R268, R284 | WRITE | `odds_centre_offset_every_wave`, `tilted_mean_strict` | cards R268_F2, R284_TILT-STRICT |
| 193 | R264 | PLACE | `domain_tests_general` | docs/attr-standing-waves/codex_draft/AttrStandingWaves.lean |
| 194 | R532 | PLACE | `Charge.closed_height` | fix_drafts_4/GeneralBatch1.lean |
| 195 | R484 | PLACE | `trip_readings` | check_colour_c6/CheckColourC6.lean |
| 196 to 199 | R481, R482, R483 ×2 | PLACE | `colour_wave_cone`, `line_count_iff`, `colour_forward_rows`, `colour_wave_scale_invariance` | fix_drafts_5/GeneralBatch2.lean |
| 200 to 205 | R492, R493, R494, R495, R499, R496 | WRITE | `phase_safe_reading`, `carried_action_substitution`, `tag_share_general`, `flavour_timing_invariant`, `flight_own_time_limit`, `profile_matrix_general` | their cards |
| 206 | R497 | WRITE | `free_quadrature_evolution` | card R497_FREE-QUAD |
| **207** | **R475** | **WRITE, NOT DONE** | `roundLaplacian_eq_hopf_operator` | card R475_LAPLACE-BELTRAMI (below) |
| 208 | R474 | WRITE | `turn_signs_agree` | card R474_TURN-SIGNS |
| 209 | R473 | WRITE | `squashed_character_dispersion` (CORRECTED text, `ContDiff ℝ ∞`; `open scoped ContDiff`) | card R473_SQUASHED |
| 210, 211, 219 | R516, R517, R748 | WRITE | `receiver_circle_modes_general_vi`, `receiver_circle_modes_general_vii`, `off_image_no_signal` | their cards |
| 212 | R446 | PLACE | `whole_charge_range` | fix_drafts_4/GeneralBatch1.lean |
| 213 | R447 | WRITE | `delta_inverse_general` | card R447_DELTA-INVERSE |
| 214 to 216 | R707, R708, R714 | PLACE | `QuarkUp.capacity`, `countBound`, `QuarkUp.noPartReading` | fix_drafts_3/QuarkUp.lean |
| 217, 218 | R735, R732 | WRITE | `sign_inversion_all`, `widen_coding` (both in their gate's general form, as frozen) | their cards |
| 220 | R745 | PLACE | `unrouted_no_reading_of_empty` | fix_drafts_2/PatternMath.lean |
| 221 to 224 | R763 ×2, R764 ×2 | PLACE | `placements_agree_without_index_reading`, `matched_placement_count`, `rate_window_set`, `rate_windows_fix_no_spacing` | fix_drafts_2/PatternMath.lean |
| 225, 226 | R772, R777 | PLACE | `nuisance_rank_any`, `sum_fixes_no_part` | fix_drafts_2/PatternMath.lean; fix_drafts_4/GeneralBatch1.lean |
| 227 | R773 | WRITE | `se_sum_bound` | card R773 |
| 228, 230 | R787, R797 | PLACE | `stable_iff_no_separating_option`, `energy_closed` | fix_drafts_3/Drafts/CollapseDecay.lean |
| 229 | R791 | PLACE | `constants_procedure` | docs/build-particle-overview/codex_draft/BuildParticleOverview.lean |
| 231 | R815 | WRITE | `store_pairing_bound_and_freedom` | card R815 |

**R475 `roundLaplacian_eq_hopf_operator`: not done in this run.** Nothing in the frozen statement blocks it; I read both conjuncts as true (below). What it needs, none of it in the root today, and its size (several hundred lines; the card's gate verdict was POSSIBLE, size not given):
1. Conjunct (1), Δ_K F = L_g(F ∘ hopf) on 0 < η < π/2: (a) carry `F : (Fin 2 → ℂ) → ℂ`, C² on the open `U ⊇ S³`, to `E4` and call `SpaceSpin.roundLaplacian_eq_ambient` (Bridge.lean), giving Δ_{ℝ⁴}F − D²F(z)(z, z) − 3DF(z)z; (b) an orthonormal basis of `E4` from the coordinate frame `z, E_η, E_α, E_β` at `hopf p` (E_η = (−sin η e^{iα}, cos η e^{iβ}), E_α = (i e^{iα}, 0), E_β = (0, i e^{iβ})), so that `InnerProductSpace.laplacian_eq_iteratedFDeriv_orthonormalBasis` gives Δ − D²F(z, z) = Σ D²F(E, E) over the three; (c) the second-order chain rule along the three coordinate lines (the method of `circle_second_deriv_C2`, for the curves η, α, β ↦ hopf), with ∂_η²h = −h, ∂_α²h = −cos²η z + sin η cos η E_η, ∂_β²h = −sin²η z − sin η cos η E_η; (d) the algebra: the first-order terms add to −3DF(z)z (checked by hand: the E_η coefficients (cos²η − sin²η)/(sin η cos η) + tan η − cot η = 0).
2. Conjunct (2), sphereGrad(G ∘ hopf) Ψ = −∫⟨L_g(G ∘ hopf), Ψ⟩ dμ_S: `integral_withDensity` to Lebesgue measure on the box with density sin η cos η/(2π²); Fubini on the product box (`Measure.prod_restrict`, `integral_prod`, a swap of α and β); integrability of integrands whose coefficients (sin η cos η)⁻¹, cos⁻²η, sin⁻²η are singular on two faces of the box, cancelled by the density and by ∂_α h = O(cos η), ∂_β h = O(sin η); three one-dimensional integrations by parts (in η with the density vanishing at both ends; in α and β by periodicity).
**Plan:** a run of its own for R475 (one module, `Patterns/Spaces/Spin/HopfCoordinates.lean`), with conjunct (1) and conjunct (2) as two private steps first; nothing else of the plan waits on it (R473 is proved without it: section 4).

## 3. Names, modules and proofs that differ from the plan, a source or a card

- **Theorem and definition names:** every row's name is the frozen name; no rename. Full Lean names add the module's namespace (`rows.json`, `lean_name`). A source namespace that a frozen name carries is kept as the inner namespace, so the full name ends with the frozen name: `Stage1.AttrAntiparticle.Anti.…`, `Stage1.ForceElectrostaticOverlap.Charge.registered_angle_not_charge`, `Stage1.UnitElectricCharge.Charge.closed_height`, `Stage1.QuarkUp.capacity` / `.noPartReading` / `.countBound` (the source's `QuarkUp`).
- **Modules:** `Patterns/Analysis/ReceiversGeneralB.lean` (R516, R517, R748) in place of the planned `ReceiversGeneral.lean`, which part 3 created: it imports that module; namespace `Patterns.Analysis.ReceiversGeneralB` (`rows.json`: `module_used`, `module_differs: true` for these three). `Patterns/Spaces/Spin/HopfCoordinates.lean` is not created (R475 not done). Every other module is the plan's.
- **Names against the cards (files only; every theorem name is the card's):** R516, R517, R748 cards propose `Patterns/Analysis/Receivers.lean` (here `ReceiversGeneralB.lean`); R492 to R496 and R499 propose `Patterns/Analysis/Flavour.lean` (here the plan's `FlavourGeneral.lean`); R447 proposes `quarks/Quarks/Down/Electric.lean` (here `ElectricGeneral.lean`); R735 proposes `quarks/Quarks/Top/Wholes.lean` (here `WholesGeneral.lean`); R732 proposes a file beside `Patterns/Finite/Ranks.lean` (here `RanksGeneral.lean`). R268, R284, R474, R473, R497, R773, R815: the card's file.
- **Not copied again (the brief):** `InLattice` (R264's statement) is the root's `Stage1.AttrStandingWaves.InLattice` (part 3), imported and opened; `incompatible` and `no_outcome_without_totals` (R787) and `familyReading` (R797) are the root's `Stage1.CollapseDecay` (part 3's `Patterns/Stage1/CollapseFusion.lean`), imported and opened. `supported_family_total`, which R797's proof calls, is private in that root module (not importable): it is copied into `ParticleTau.lean`, private, unchanged.
- **Opens added (no proof text changed):** PatternFlavour opens the root's `Patterns.Finite.Flavour` (its proofs call `small_spacing`, `mul_mem_Icc_iff`, `dilation_preserves_rates`, `translation_preserves_gap` there); SpaceColour's section `AnalysisColour` opens `Patterns.Analysis.Colour`; PatternInertia's section `Ranks` opens `Patterns.Finite.Ranks`; ForceStrongOverlap opens `Stage1.AttrStandingWaves (InLattice)`; ParticleElectron and ParticleTau open the decay source's namespaces and `Stage1.CollapseDecay`. SpaceColour is a `noncomputable section` (its source's file is). The colour region is sliced with its two steps `WaveCone.slice_laws`, `WaveCone.realize` named (the proof calls them by qualified name).
- **No placed proof changed.** Every placed statement and proof is the source's text.
- **New public definitions** (named by statements or by definitions they name): AttrMagnetism `V3`, `SpaceTime`, `m1Basis`, `m1Space`, `m1Clock`, `m1Grad`, `m1Time`, `m1Curl`, `m1Force`, `m1LInt`, `m1EulerLagrange`, `spatialLine`, `profileSampler`, `samplerHarmonic`, `samplerCoeff`, `samplerPolynomial`, `spatialDiv`; AttrAntiparticle `cont`, `form`; ForceElectrostaticOverlap `beta`, `Jn`, `En`, `Kc`, `Qc`, `Oee`, `Ooe`, `Oeo`, `Ooo`, `S`, `offsetAlong`, `tiltedMean`; ForceGravityOverlap `oddsCentre`, `ownCentre`; SpaceColour `T1`, `T2`, `T3`, `mean`, `energy`, `reading`, `direction`, `plus`, `minus`, `SliceLaws`, `pairBands`, `pairWave`, `pairVelocity`, `Realization`, `HasOccupiedLines`; QuarkAttributes `wholeCharges`; Unrouted `UnroutedVerdict`; PatternFlavour `Placement`, `SameReading`, `IndexBlind`, `WindowPass`, `modeGap`, `ForwardFit`; ParticleElectron `FixesOn`; Squashed `rightCircleSq`, `squashedLaplacian`. All in their module's namespace; no clash (the build passed).
- **Private steps (not rows):** the sources' steps of AttrMagnetism (9), ForceElectrostaticOverlap (`offsetAlong_eq`, `sum_pos_of`), ForceGravityOverlap (`oddsCentre_eq_ownCentre_of_const`), SpaceColour (15), ParticleTau (`supported_family_total`); new: PatternInertia `sqrt_variance_eq_eLpNorm` (R773 step 2), ReceiversGeneralB `circle_integral_hasDerivAt` (R516 step 3), `circle_coeff_deriv` (R516 step 5), Signs `piTensor_map_scalar` (R474 step 2).

## 4. Against the cards (msg_1463: a step not followed is reported against its card)

Every card's pseudo code stands word for word in its theorem's docstring. Steps done another way or not done (none is a weakening; each statement is the frozen text, proved at its frozen strength):

- **R268:** steps 1, 2 followed (`filtered_mean` called with P₀ = p/Σp, g = w, P₁ = p·w/Σpw, then the normalisation algebra); step 3 by (i): with w = w₀ where p > 0, E_p w = w₀ and every term of the covariance vanishes; steps 4, 5 followed (the pair identity in the form 2[(Σp)(Σpwn x) − (Σpn x)(Σpw)]; `Finset.centerMass_mem_convexHull` on t = {p·w > 0}).
- **R284:** steps 1 to 3 followed (R268 (iii)'s strict clause with p·e^{au}, w = e^{(b−a)u}, n = id). Step 4 another way after its first half: T is analytic and, equal to an affine map on an open set, equal to it everywhere (`AnalyticOnNhd.eq_of_eventuallyEq`, the card's lemma in its whole-line form); then T ≤ Σ|u_i| at every a forces the slope to be 0, and a constant T contradicts (1) (in place of T′ = 0 ⇒ Var = 0).
- **R492, R495, R499, R474, R773, R735, R732, R517:** followed. R499's step 5 (the claim) is the reading of (a) to (c), not a separate statement. R735 step 4 and R517 step 6 (instances) not done: they would change or call files outside the plan (`Wholes.lean`, `cycle_mean`, `tide_cycle_mean`).
- **R493:** steps 1 to 4 followed; step 5 (g = 1) is a member of the class (section 5); step 6 (rewrite `CarriedAction.lagrangian`'s docstring) not done: an existing file.
- **R494:** steps 1 to 4 followed ((2) ⟹ by integrating against e^{−ikΩτ} over one period 2π/Ω with `integral_exp_mul_complex`; (2) ⟸ by grouping the double sum by the gap, with the conjugate symmetry G(−k) = conj G(k)). Step 5 (instances in `Flavour.lean`) not done: an existing file.
- **R496:** steps 2, 3 followed; step 1's includes are not needed by the proof; step 4 (rewrite six theorems of `Spectra.lean` and the up file as instances) not done: existing files.
- **R497:** steps 1 to 4 followed; the frozen statement's second part (the flavour family) follows from the first at ω = nω₁. Steps 5, 6 (`F_WAVE_modalE`, `flavour_period_iff` for every smooth fixed-end solution) are uses beyond the frozen statement, whose second part carries the modal equations as hypotheses: not done here.
- **R516:** followed; the partial derivatives of the C² function u(τ, θ) are taken through the Fréchet derivative of its uncurried form (C¹ by `ContDiff.fderiv_right`), and the bound of step 3 is the maximum of the continuous derivative on closedBall τ₀ 1 × [0, 2π] (`IsCompact.exists_bound_of_continuousOn`); step 6's instance not done.
- **R748:** steps 1 to 3 followed; step 4 (the instance `fractionalSignal`) not done.
- **R815:** steps 1, 2 followed; step 3 with g := max 1 (Σ_f r_f/(E_H E_f)) in place of the maximum over f (`Finset.sup'`): the sum bounds every term and needs no nonempty family.
- **R447:** steps 1 to 5 followed; step 6 (rewrite `delta_inverse` as an instance) not done: an existing file.
- **R473:** steps 3 and 5 followed. Step 2 is the frozen definition `squashedLaplacian` itself. Step 1 (include R475) and step 4 (`smoothExhaustion_complex`, `round_character_spectrum_smooth_existence`) are not needed: on character k, X_ξ²F = −k²F at every point from the character relation alone, and the statement's second part carries the round spectrum −Δ_K F = l(l + 2)F as its hypothesis. So R473 does not wait on R475. Step 5's rewrites into `smf_dispersion` and `spin_metric_family_goal` (Pilot, Targets) are not done.

## 5. Members of each new general theorem's class (T4)

In words (no `example` added): R268 any nonempty ι, p ≡ 1, w ≡ 1; R284 ι = Bool, p ≡ 1, u = (0, 1); R492 q = r = 0, ω ≡ 1, I = 1; R493 c = 1, g ≡ 1, V ≡ 0, T_τ = G = 0; R494 Ω = 1, S = ∅; R495 the zero mode family, ε ≡ 1; R499 C = l = H = 1; R496 L = 1, p = 0, S = ∅; R497 κ = 1, q = r = 0 (and Q = R = 0, x = 0); R474 trivial representations on 𝕂 with an empty factor family and T the canonical nonzero map (ε_in = 1 = the empty product); R473 F = 0, every k, every λ > 0; R516 u = 0, F = 0; R517 modes = {1}, ω₁ = 1; R748 A = Bool, R ≡ true, I = {true}, q = false; R447 N = 1, u = 1, d = 0, Q k = (1 − k)u + k d, members = 2; R735 K = 1, L = 1; R732 every N (no hypothesis); R773 every probability space with X = 0; R815 Z = ℝ, Z_H = 1, Z_f ≡ 1, r ≡ 0.
Gate: G8 new proofs N = 19 general, S = 0 specific, W = 0 worked examples, T = 0 toy calculations.

## 6. Rows for the project manager (FROZEN.json: state `frozen` → `proved`)

FROZEN.json was not edited. 64 rows can be set to `proved` with their `file_placed` and a `placed` note; R475 (FROZEN.json index 341) stays `frozen`. The machine-readable list is `reviews\LEAN-WRITER-5L-4_work\rows.json` (part 3's fields, plus `module_used`; R475's entry has `state_proposed: frozen` and `not_done`). FROZEN.json row indices (0-based, `rows`), plan order, the 64: 267, 269, 268, 270, 271, 272, 273, 275, 277, 274, 276, 278, 279, 295, 165, 166, 167, 171, 174, 175, 176, 177, 179, 164, 343, 344, 318, 325, 324, 320, 321, 322, 323, 367, 368, 369, 370, 372, 363, 371, 349, 342, 358, 359, 319, 376, 327, 328, 329, 353, 354, 361, 330, 227, 228, 230, 229, 231, 331, 351, 332, 333, 334, 352. `module_differs` is true for R516, R517, R748 only.

## 7. For the project manager to decide

1. **R475 `roundLaplacian_eq_hopf_operator`:** not done (section 2: what it needs, and the plan). It is the only row of stage 1's ROOT-L parts left `frozen`.
2. **Message numbers in two placed source docstrings** (copied unchanged): R613 `continued_readings_general` (AttrAntiparticle line 60: "HINT msg_903, msg_941 behind it") and R582 `path_comparison_centre_force` (AttrMagnetism line 126: "(allowed, msg_1198)"). Removing them would change only those docstrings (no statement).
3. **check_words:** two titles of mine follow the Lean names with "count" (a number of placements, of lines): PatternFlavour "the matched count", SpaceColour "the line count". Rewording them changes those two module notes only (then a rebuild of the two modules).
4. **Card steps that would change existing files, not done:** R447 step 6, R493 step 6, R494 step 5, R496 step 4, R735 step 4, R748 step 4, R516 and R517 step 6, R473 step 5's rewrites.
5. **R473 does not need R475** (section 4); the plan's call R473 → R475 can be dropped from the order check.

**For the author:** nothing.

## 8. Rules

- **No statement changed:** every done row's statement is the frozen text, by hash; every definition block a row lists is the frozen text, by hash. No placed proof changed.
- **Rule 9:** nothing weakened; no hypothesis added or dropped; unused hypotheses of frozen statements (R473 `hlam`, `hF`; R499 none; R474 none) stay. R475 is reported as not done, with the reason, not weakened.
- **Rule 7:** no law and no premise added. The placed theorems keep their source docstrings (premises labelled there: UNTRACED P7, IP3, M1, A1–A4, P1–P6, P9, MG-P11 of attr-magnetism; DAUGHTER-READ, ROLLS-OCCUR, OCCUPY of the decay rows; H-ADD and DELTA-EXHAUST, UNTRACED, carried as hypotheses by R447; …) under a header giving the row's class as FROZEN.json states it. The WRITE theorems are mathematics; their physical premises are hypotheses of their uses, as their cards say (MX-P05 IMPORT and MX-P06 UNTRACED at R499's use).
- **Rule 8:** R499 carries no clock-rate claim of its own (the limits of the flight's own time and energy as V → C); R495 and R497 hold for every mode and frequency. Nothing here places a causal boundary or a clock rate at a place.
- **Rule 10:** no rule offered. **Rule 11:** no number computed.
- **Rule 12 (PROOF_GATE):** the only public theorems added are the 64 rows'; every other theorem is a private step. No `L` as a region (check_L: REGION 0).
- **Never list:** no whole-root `lake build`; no existing module or theorem edited; nothing written in `patterns_codex`, `gemini`, a card, a page, the register or FROZEN.json; nothing written in `patterns_codex2` outside `lean_writer_5l_4\`; the reviewer's scratch folder not touched; nothing pushed; no sub-agent; no Codex; no Downloads folder; no recursive search from the home folder or a drive root. Read: the brief's files in full where short; the plan's part 4 section; the gate files' rows for part 4; the 20 cards; the source files' relevant parts.
