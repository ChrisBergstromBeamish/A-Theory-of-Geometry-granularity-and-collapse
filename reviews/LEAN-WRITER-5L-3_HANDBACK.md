**State: DONE, Sun 6 December 2026, 19:36 to 20:42 PST (by `date`), on the 2026 Laptop.** LEAN-WRITER-5L-3, the one Lean writer of `LEAN\patterns` for ROOT-L part 3 of `plan\STAGE1_WRITING_PLAN.md` (template T4; series T2; model LEAN-W3; PRE_PROOF_GATE's last section, msg_1463). THEORY_COMMON read (and its read-first list: PREMISE_RULE, PROOF_GATE, IRON MAN protocol, WORDS, COMMON_RULES' Words, the article template; GR_PROMPT.md read; PHYSICS_RULES read). **61 of 61 statements done: 49 PLACE placed, 12 WRITE proved from their cards. None blocked.** 12 new modules (the plan's 12), built, kernel-checked, hash-confirmed. FROZEN.json not edited (section 6 has the rows). Work: `reviews\LEAN-WRITER-5L-3_work\`; state file `reviews\LEAN-WRITER-5L-3_STATE.md`; scratch `LEAN\patterns_codex2\lean_writer_5l_3\`.

# LEAN-WRITER-5L-3 · hand-back

## 0. In brief

- **Statements:** 61 of 61, each the frozen text character for character: `tools\freeze_hash.py`'s own functions recompute `sha256_full` and `sha256` (v1) equal to the row's on the placed root files, 61 of 61 (`check_hashes.py --root`, `check_hashes_root.json`). The statement is found by the name the source writes after `theorem` (FROZEN.json's `source_name`), since ten rows carry their source namespace in `name` (`AttrStandingWaves.…`, `AttrExclusion.…`). Every definition block a row lists recomputes equal too: R469 `chargeAction`, R552 `antisym`, `productState`, `slotOp`, `pairN` (in their modules), and R156 `cq`, `kx` (in the root's `Patterns/Round2/AttrAmountOfEnergy.lean`, imported, not copied again: section 3).
- **Build:** one `lake build` naming the 12 new modules only, `--log-level=error`: exit 0, 46 s, only those 12 built (`build_run.txt`). Before it, `lake build --no-build` on every import: "All targets up-to-date (18541 jobs)". No module of mine imports `MinimumScale.InsideSource` (part 2's out-of-date module), so nothing else was rebuilt. No other build in the root.
- **Kernel checker:** `lake env leanchecker <Module>` on each of the 12: exit 0, no message (`leanchecker_run.txt`).
- **Axioms:** the 56 public rows (`Axioms.lean` in the scratch folder, importing the built modules; `axioms_output.txt`): `[propext, Classical.choice, Quot.sound]`, 56 of 56, no `sorryAx`. The 5 private rows print inside their modules: the same three (`axioms_private_rows.txt`).
- **Forbidden tokens:** no `sorry`, `admit`, axiom declaration, `native_decide`, `unsafe`, `implemented_by`, `set_option` in any new file; no message number in any docstring.
- **Pseudo code (msg_1463):** each of the 12 WRITE theorems carries its card's pseudo code word for word in its docstring (cut from the card file by `compose_lib.card_pseudo`), above the statement; the proof's comments name the card's steps; section 4 lists every step done another way. The 49 PLACE rows have no card file; their docstrings keep the source's text under a header line with the row, its hash, its class and premises (parts 1 and 2's form).
- **Other checks:** `project\tools\check_L.py` (`check_L.md`): REGION 0 in all 12 files. `project\tools\check_words.py` (`check_words.txt`): 0 in my own sentences; the hits are Lean code (`count`, the field `ev.count` and binder `{count : Fin k → ℕ}` of the decay source, 5 in CollapseFusion; one Lean name holding "rule" in AttrMixing) and one sentence of a placed source docstring (`filled_family`, AttrExclusion line 665, "the shell's two mode counts", a number of modes, copied unchanged).
- **Tokens:** about 450,000 of context (an estimate; the harness's own count is not visible to me).

## 1. The files (all new; no existing file of the root changed)

| Module (root path) | Rows | Lines | sha256 (first 16) | Namespace |
|---|---|---|---|---|
| `Patterns/Stage1/CollapseFusion.lean` | R216, R239, R255 ×2, R252, R224 ×2 | 370 | `f9cb4170419aa81d` | `Stage1.CollapseDecay` and `Stage1.CollapseFusion` (section 3) |
| `Patterns/Round2/AttrAmountOfEnergyC3.lean` | R630 ×2 (WRITE) | 70 | `34610789cb83e942` | `Round2.AttrAmountOfEnergyC3` |
| `Patterns/Stage1/AttrAmountOfEnergy.lean` | R629 ×9, R627, R156 | 469 | `5f949241854d9763` | `Stage1.AttrAmountOfEnergy` |
| `Patterns/Spaces/Spin/Turn.lean` | R428 ×2 (WRITE) | 137 | `4563d7b772d9a426` | `Patterns.Spaces.Spin.Turn` |
| `Patterns/Stage1/AttrStandingWaves.lean` | R423, R422, R425 | 133 | `509359ad6210b8e3` | `Stage1.AttrStandingWaves` |
| `Patterns/Finite/JointGeneral.lean` | R440 (WRITE) | 88 | `e69e7c18c94c7c0c` | `Patterns.Finite.JointGeneral` |
| `Patterns/Stage1/AttrHandedness.lean` | R563, R567, R564, R566, R568 ×3, R569, R570, R571; R565 (WRITE) | 1166 | `64c3ab064cfe3afd` | `Stage1.AttrHandedness` (inner `HandBoost`, `HandResponse`, `Wu` kept) |
| `Patterns/Stage1/AttrMixing.lean` | R599, R600, R601, R602, R603, R604, R606 ×3 | 1114 | `4a0453d156259713` | `Stage1.AttrMixing` (inner `Modes`, `Peano` kept) |
| `Patterns/Spaces/ChargeAction.lean` | R469 (WRITE) | 426 | `0b51750a8e22e8e3` | `Patterns.Spaces.ChargeAction` |
| `Patterns/Stage1/SpaceCharge.lean` | R463 | 80 | `826c2b247fc3d912` | `Stage1.SpaceCharge` |
| `Patterns/Analysis/ReceiversGeneral.lean` | R525 (WRITE) | 94 | `0212a37f0d224748` | `Patterns.Analysis.ReceiversGeneral` |
| `Patterns/Stage1/AttrExclusion.lean` | R541, R540, R546, R543, R544, R542, R548, R547; R545, R549, R552, R553 (WRITE) | 1336 | `4cc443f9b37e322a` | `Stage1.AttrExclusion` |

Full sha256: CollapseFusion `f9cb4170419aa81d7a1dccf729a89bdc125d9c45620815bc7bf74732ee69d748`; AttrAmountOfEnergyC3 `34610789cb83e9426a7494e815f1b9b7973c691087868c09958ee78a6783b218`; AttrAmountOfEnergy `5f949241854d9763552cfb95fc20545822e63729e18f59c4069e0ea6b0f3e723`; Turn `4563d7b772d9a42616beff7f155506f56dd493204f4dc81dc92e44c3fd64a187`; AttrStandingWaves `509359ad6210b8e3706595fef0e2b287e7ec060a6f2ca70c5fa6409c783f17a2`; JointGeneral `e69e7c18c94c7c0cfb9ec1f85b394850960fd37abee1068a4cb641ac8a93ac5d`; AttrHandedness `64c3ab064cfe3afd06ab0105c40fe754d6fb083b14fce31b7952859a33ec328a`; AttrMixing `4a0453d15625971397271a542a50567fbadab2aca394bd2c8c125602adb6390f`; ChargeAction `0b51750a8e22e8e38903fc436f11bf7476007e32e035af5500d469d22ecc443b`; SpaceCharge `826c2b247fc3d912db5b58bced81545577d8c14c6d7e56d543c36536e1ecfec2`; ReceiversGeneral `0212a37f0d2247481c925f33b948b11dd7b466987df9498c33ff73523bbe5828`; AttrExclusion `4cc443f9b37e322af3c89d53b33082bbaf25e4fb571595ecfd0015f01e31611b`.

- **Lakefile and roots: no change.** Every module lies under the `Patterns` library's root folder, so `lake build <Module>` finds it (parts 1 and 2's precedent). No root import file edited; no history copy needed.
- **Composed by script, scratch first** (parts 1 and 2's method and form): `compose_modules.py` with `compose_lib.py` (part 2's, this part's rows and header, plus `slice_region`: a region of a proving file with only what its rows need, in the file's own order, sections, `variable` and `open` lines; non-row theorems made private; comments, `#print` and option lines dropped) and `leandecls.py`. Every module was elaborated in scratch with `lake -d LEAN/patterns env lean` (exit 0, 0 errors, no `sorry`; `logs\final_scratch_round.txt`), then copied to the root and checked equal byte for byte (`cmp`). The C3 module imports the new AttrAmountOfEnergy module, so before the build it was elaborated as a joined scratch file (`test/C3_joined.lean`, `make_joined_test.py`); the one build then built both. The WRITE proofs were developed in `lean_writer_5l_3\test\` and cut into `proof_src\`; the composer joins the frozen statement (from FROZEN.json itself) to that proof.

## 2. Per statement (all done; hash equal: yes for all 61)

`file_placed` (path:line) and the full Lean name of each are in `rows.json`; section 6 repeats the rows.

| # | Row | Kind | Name | Source (PLACE) or card (WRITE) |
|---|---|---|---|---|
| 106, 107 | R216, R239 | PLACE | `keep_iff_unique`, `phase_sources` | fix_drafts_3/CollapseFusion.lean |
| 108 to 110, 112 | R255, R252, R255, R224 | PLACE | `survival_product`, `split_share_curved`, `channel_shares`, `no_outcome_without_totals` | fix_drafts_3/Drafts/CollapseDecay.lean |
| 111 | R224 | PLACE (private) | `face_support` | fix_rolls_at/CollapseFusion.lean (section 3) |
| 113, 115 | R630 | WRITE | `c3_b_prime`, `c3_g_prime` | card R630, steps 1, 2 |
| 114, 116 | R629 | PLACE | `signed_one_sided`, `ratio_dichotomy` | check_derive_energy_c3/CheckEnergyC3.lean |
| 117 to 123 | R629 | PLACE (4 private) | `centre_momentum_every_clock`, `internal_legendre` (private), `whole_energy`, `cq_hasFDerivAt` (private), `positive_one_sided` (private), `same_derivative_at_touch` (private), `positive_first_order` | fix_c3_8f/DeriveEnergyC3Scratch.lean |
| 124 | R627 | PLACE | `rest_invariant_superadditive` | fix_drafts_4/GeneralBatch1.lean |
| 125 | R156 | PLACE | `c3x_invariant_kept_iff` | check_freeze_round3_a/TestEnergyA.lean |
| 126, 127 | R428 | WRITE | `spin_turn_cos_sin`, `spin_turn_isometry` | card R428, steps 1 to 5 |
| 128 to 130 | R423, R422, R425 | PLACE | `tripPhase_not_implied_general`, `turn_action_general`, `change_requires_collapse` | docs/attr-standing-waves/codex_draft/AttrStandingWaves.lean |
| 131 | R440 | WRITE | `parity_joint_strict` | card R440, steps 1 to 5 |
| 132, 134 to 141 | R563, R564, R566, R568 ×3, R569, R570, R571 | PLACE | `exp_involution`, `handed_reading`, `HandBoost.two_boost_actions`, `HandResponse.family_rigidity`, `boosted_shares`, `boosted_norm_eigen`, `time_lifts_general`, `mirror_form_general`, `wu_from_polarization` | fix_drafts_6/GeneralBatch3.lean |
| 133 | R567 | PLACE | `K2_overtake_reverses` | check_general_batch_3/GeneralBatch3Check.lean (section 3: placed after `two_boost_actions`) |
| 142 | R565 | WRITE | `one_phase_on_any_clock` | card R565, steps 1 to 4 |
| 143 to 151 | R599 to R604, R606 ×3 | PLACE | `Modes.separable_motion_keeps_each_circulation`, `Modes.fixed_energy_path_to_partner`, `Modes.neutral_at_every_time_iff`, `Modes.uniform_coupling_keeps_total`, `odd_phase_difference`, `partner_and_exchange_table`, `reverse_difference_identity`, `reverse_difference_two_modes`, `reverse_difference_fourier` | fix_drafts_6/GeneralBatch3.lean |
| 152 | R469 | WRITE | `charge_action_euler_lagrange` (CORRECTED text, `ContDiff ℝ ∞`; `open scoped ContDiff`) | card R469, steps 1 to 5 |
| 153 | R463 | PLACE | `modal_spectrum_realizable` | fix_drafts_5/GeneralBatch2.lean |
| 154 | R525 | WRITE | `stationary_branch_exists` | card R525, steps 1 to 7 (8 as an `example`) |
| 155 | R545 | WRITE | `antisymmetric_norm_gram` | card R545 (general form), steps 1 to 9 |
| 156 to 158, 160 to 163 | R541, R540, R546, R543, R544, R542, R548 | PLACE | `class_volumes_add`, `slot_symmetric_commutes`, `repeated_state_lift`, `kind_character`, `block_exchange_sign`, `invariant_pair_sign`, `filled_family` | fix_drafts_2/AttrExclusion.lean |
| 159 | R549 | WRITE | `two_port_share_lossless` | card R549 (general form), steps 1 to 8 |
| 164 | R547 | PLACE (restricted) | `release_route_stops`, all but (ii′) | fix_drafts_2/AttrExclusion.lean, the (ii′) bullet cut |
| 165 | R552 | WRITE | `one_body_det` | card R552, steps 1 to 6 |
| 166 | R553 | WRITE | `su2_characters_trivial` | card R553, steps 1 to 6 |

The five private rows are placed as the plan says ("private step of its caller"), with `private` on its own line before `theorem`, so that `freeze_hash.py` finds the statement (parts 1 and 2's form).

## 3. Names, modules and proofs that differ from the plan, a source or a card

- **Theorem and definition names:** every row's name is the frozen name. No rename. The full Lean names add the module's namespace (`rows.json`, field `lean_name`); two keep an inner namespace of their source: `Stage1.AttrHandedness.HandBoost.two_boost_actions`, `Stage1.AttrHandedness.HandResponse.family_rigidity`; four `Stage1.AttrMixing.Modes.…` (R599 to R602).
- **Names against the cards:** R630's card names one statement `c3_b_prime_g_prime` in C3's module (`Patterns/Round2/AttrAmountOfEnergy.lean`); the frozen rows are two, `c3_b_prime` and `c3_g_prime`, in the plan's new module `Patterns/Round2/AttrAmountOfEnergyC3.lean` (C3's module is not changed). R525's card proposes `Receivers.lean` beside `stationary_receiver`; the plan's new `ReceiversGeneral.lean` is used. R440's card names `Patterns.Finite.JointGeneral.parity_joint_strict`: the same. Every other card's name is the theorem's name.
- **Namespaces:** one per module as in parts 1 and 2, with two kinds of exception, each forced by frozen text: (a) CollapseFusion holds the two sources' namespaces under `Stage1` (`Stage1.CollapseDecay` for the decay rows, `Stage1.CollapseFusion` for R216, R239), because the frozen `face_support` names `CollapseDecay.incompatible`; (b) inner namespaces of a source are kept (`HandBoost`, `HandResponse`, `Wu`, `Modes`, `Peano`), so no proof text changes.
- **R224's face step:** the frozen `face_support` is fix_rolls_at's text (its section `Faces`, with that section's `variable` and `include` lines), placed privately in `Stage1.CollapseDecay`, where its caller `no_outcome_without_totals` (the decay file's text) calls it unchanged (`face_support ev passes b B h Conserved ax occurs merge nn certain live support`: the included variables are its explicit arguments in that order). The decay file's own `face_support` (another statement, its hypotheses explicit) is not placed.
- **R567 `K2_overtake_reverses`:** the check's statement, placed in section `Check` of `Stage1.AttrHandedness` with that check file's `open` lines, after `HandBoost.two_boost_actions`, because its proof calls it (and `HandBoost`'s steps); the plan puts it at #133, before #135, its call list names only `exp_involution`. The check's copy of `two_boost_actions` differs from the frozen one only in the name of one hypothesis (`hP6det`); K2's proof is unchanged.
- **R547 restricted:** the frozen statement (all but (ii′)); its proof is the source's with the third bullet cut (the bullet that held the GAP `coupling` and (ii′)) and `refine ⟨?_, ?_, ?_, ?_⟩` made `refine ⟨?_, ?_, ?_⟩`; the other bullets unchanged. The source docstring, which still describes (ii′), stands under a header that says so.
- **Not copied again (the brief):** `cq` and `kx` (R156's definitions, and the `cq` of the C3 rows) are the root's public definitions of `Patterns.Round2.AttrAmountOfEnergy` (LEAN-WRITER-2's), byte for byte the frozen blocks (hashes equal there), imported and opened; the sources' copies are not placed. No statement of the plan was already in the root by hash (`find_in_root.py`: none).
- **Imports dropped or added:** SpaceCharge opens `Patterns.Finite` so that the proof's `Algebra.single_mode_realizable` names `Patterns.Finite.Algebra`'s as it did from inside `Patterns.Finite` (no proof change). AttrMixing places only what Peano's `peano_exists` needs (as private steps) from the source's `GeneralBatch3.Peano`. The sources' `set_option linter…` lines are not taken.
- **No placed proof changed** except R547's cut (above). Every placed statement is the source's text.
- **New public definitions** (named by statements or by definitions they name): CollapseFusion `familyReading`, `outcomeChance`, `incompatible`, `Fus`, `Sep`, `Keep`, `source`; AttrStandingWaves `InLattice`; AttrHandedness `M`, `spin`, `sigma`, `bloch`, `len`, `unitDir`, `HandBoost.J`, `bracket`, `epsilonAction`, `push`, `W`, `axisExp`, `momentumMatrix`, `strength`, `gain`, `overlap`, `intensity`, `Ppar`, `response`, `Cfg`, `slotOp`, `expect`, `relabel`; AttrMixing `trunc`, `V`, `State`, `det`, `J`, `rate`, `canonical`, `reflected`, `circular`, `mixed`, `energy`, `Axis`, `force`, `generator`, `Motion`, `modeJ`, `torque`, `cis`, `overlap`, `closedProduct`, `transition`, `fourierRoot`, `fourierCoeff`, `fourierAmp`, `fourierMatrix`; ChargeAction `chargeAction`; AttrExclusion `slotSum`, `productBra`, `occupation`, `Weights`, `PairCoeffs`, `DirectionFree`, `pairExchangeSector`, `SpinWeights`, `spinGenerator`, `rotationDerivative`, `antisym`, `productState`, `slotOp`, `pairN`. All in their module's namespace; no clash (the build passed).
- **Private steps (not rows), per module:** CollapseFusion `supported_family_total`; AttrAmountOfEnergy `rad_pos`, `cq_pos`, `kept_imp_q_le_abs_k`; AttrStandingWaves `turning_const_of_whole`; AttrHandedness 32 (the source's lemmas of HAND C2 to C5, listed by `grep '^private'`); AttrMixing 27 (Peano's four, `peano_exists` among them, and the modes' and the Fourier table's lemmas); ChargeAction `iter_eq_set`, `cont_of_support`, `part_one`, `sep_fderiv`, `separated`; AttrExclusion `norm_sq_smul_add_smul` (R549), `antisym_productState`, `slotOp_productState`, `slotOp_sum`, `pairN_sum_right`, `pairN_sum_left`, `pairN_sum_right'`, `pairN_bilin`, `pairN_productState`, `perm_eq_of_agree` (R552), `dM`, `rM`, `jM`, `kM`, `exp_conj_tI`, `exp_tI_mul`, `star_fin_two`, `su_of`, `dM_mem`, `rM_mem`, `jM_mem`, `kM_mem`, `exp_mul_exp`, `dM_comm`, `rM_comm`, `euler` (R553), and the source's private `symmetricCoordinates`, `raiseEntry`, `spinMatrix`.

## 4. Against the cards (msg_1463: a step not followed is reported against its card)

Every card's pseudo code stands word for word in its theorem's docstring. Steps done another way (none is a weakening; each statement is the frozen text, proved at its frozen strength):

- **R630:** (b′) step 1: `HasFDerivAt.comp` with `y ↦ (1/k) • y`, then `k · D((1/k) • h) = D h` by `map_smul`; the derivative is identified with `HasFDerivAt.congr_fderiv`. (g′) step 2 as written. The card's gate line ("REWRITE … no new proof … one line") stands; the frozen rows are two short proofs, as written.
- **R428:** step 3 is `NormedSpace.exp_eq_tsum` closed by `HasSum.tsum_eq` (no completeness of V used, as the card says); step 4's "move each sub-series onto ℕ … add" is Mathlib's `HasSum.even_add_odd`, which joins the even and the odd sub-series.
- **R440:** followed; the filter split uses `Finset.card_insert_of_notMem` (the card's `Finset.card_insert_of_not_mem`, renamed in this Mathlib).
- **R565:** followed (the draft's proof with `ι` for `Fin 2`).
- **R469:** step 2 as written (pointwise on the open rectangle, S(u + sh) = (α/2)(∫J + s∫B + s²∫C)); Fubini enters once, to turn the iterated interval integral into the integral over the open rectangle (`MeasureTheory.setIntegral_prod`). Step 3's integration by parts is done on the whole plane with Mathlib's `integral_bilinear_hasFDerivAt_right_eq_neg_left_of_integrable` (in t and in ξ; every integrand vanishes near each point off the support of h), not with `intervalIntegral.integral_mul_deriv_eq_deriv_mul` under Fubini. Step 4 as written, with "everywhere by continuity" by `Measure.eqOn_open_of_ae_eq` on the open rectangle. Step 5 at ξ = L/(2n), where sin(nπξ/L) = 1. **Step 6 (rewrite `restSpectrum`'s docstring) is not done:** it would change the existing file `Patterns/Spaces/Charge.lean` (section 7). The proof does not use the hypotheses `hv`, `hb0`, `hbL` (the frozen statement carries them; nothing is weakened).
- **R525:** steps 1 to 7 as written; step 3's invertibility by `ContinuousLinearMap.IsInvertible.of_inverse` with the inverse (κω²)⁻¹ • id. Step 8 (the use) is checked as an `example`: `stationary_receiver` applied to the branch gives zs′(0) = −B₁η/(κω²).
- **R545:** followed; step 6's sign identity uses `Int.units_eq_one_or` (each sign squares to 1) in place of `Int.units_mul_self`.
- **R549:** followed; step 5's expansion is a private step for every complex inner-product space (`norm_sq_smul_add_smul`, the card's lemmas), then applied to `H ⊗[ℂ] H`: on the tensor product, `inner_smul_left` does not rewrite (the scalar action found there is the tensor product's, not syntactically the inner-product space's).
- **R552:** followed in substance, through private steps: Π₋ of a product state is (1/N!) Σ_τ sign τ · (v ∘ τ)'s product; slot_i(A) on a product state; the pairing's bilinearity; the pairing of products is the product of one-slot pairings (`Fintype.prod_sum`); two permutations agreeing on all slots but one agree (step 4); the reindexing by σ i (`Equiv.sum_comp`).
- **R553:** followed: g = D(α) R(β) D(γ) with β = arccos|a|, α = (arg a − arg b)/2, γ = (arg a + arg b)/2; step 4's commutator identities in multiplied-out form, D(2t)·J·D(t) = D(t)·J and R(2t)·K·R(t) = R(t)·K (each the card's [D(t), J] = D(2t), [R(t), K] = R(2t) times D(t)J, R(t)K). The card's use (`filled_family`'s hypothesis `_unitaryCharactersTrivial` discharged) is checked as an `example`.

## 5. Members of each new general theorem's class (T4)

- Checked as `example`s (no new theorem): R428 (the identity meets `hN`; it is an involution and symmetric), R440 (two coordinates of `Bool`), R525 (every κ, ω with κω² ≠ 0, through `stationary_receiver`), R553 (its use by `filled_family`).
- In words: R630 (b′) every L0 with a derivative and k ≠ 0 (L0 = 0, D = 0); (g′) e = 0; R565 q = 0; R469 u = 0 (C² on the rectangle, zero on both ends) and A = 0 in (ii); R545 n = 0, and the card's pair instance (n = 2, H = V ⊗ V, `TensorProduct.inner_tmul` gives `hprod`); R549 U = 1 with T = 1; R552 N = 0, and every orthonormal family; R553 has no hypothesis.
- Gate: G8 new proofs N = 12 general, S = 0 specific, W = 0 worked examples, T = 0 toy calculations.

## 6. Rows for the project manager (FROZEN.json: state `frozen` → `proved`)

FROZEN.json was not edited. All 61 rows are `frozen` now; each can be set to `proved` with its `file_placed` and a `placed` note. The machine-readable list is `reviews\LEAN-WRITER-5L-3_work\rows.json` (part 2's fields, plus `lean_name` and `definitions_where`). FROZEN.json row indices (0-based, `rows`), plan order: 238, 241, 243, 242, 244, 240, 239, 356, 285, 357, 283, 281, 286, 282, 287, 288, 289, 284, 280, 201, 346, 347, 246, 245, 247, 348, 256, 259, 257, 258, 261, 262, 260, 263, 264, 265, 355, 218, 219, 220, 221, 222, 223, 224, 225, 226, 377, 217, 360, 379, 249, 248, 253, 380, 251, 252, 250, 255, 254, 378, 350. `file_placed` for the five private rows points at the `theorem` line under `private`. `module_differs` is false for all 61.

## 7. For the project manager to decide

1. **`Patterns/Analysis/ReceiversGeneral.lean` now exists.** Part 4's plan places R516, R517, R748 in the same module; under "new modules only" its writer cannot add to it. A sibling module for part 4, or leave to extend this new file.
2. **R469 card step 6:** the docstring of `restSpectrum` (`Patterns/Spaces/Charge.lean:559`) could now say it is derived by `charge_action_euler_lagrange` (ii); not done (existing file).
3. **R567's place:** after `HandBoost.two_boost_actions` (its proof calls it); the plan's order check missed the dotted call `HandBoost.two_boost_actions`.
4. **Placed source text:** `filled_family`'s docstring (AttrExclusion line 665) has "mode counts" (a number of modes), which `check_words.py` flags; it is the source's docstring, unchanged.

**For the author:** nothing.

## 8. Rules

- **No statement changed:** every statement is the frozen text, by hash; every definition block a row lists is the frozen text, by hash. One placed proof cut as its row says (R547).
- **Rule 9:** nothing weakened; no hypothesis added or dropped; R547 placed at its frozen (restricted) text, the cut clause's GAP not claimed.
- **Rule 7:** no law and no premise added. The placed theorems keep their source docstrings (premises labelled there: UNTRACED EX-P05 to EX-P11, the P6 IMPORT of `two_boost_actions`, the chance premises of R224, …) under a header line giving the row's class and premises as FROZEN.json states them. The WRITE theorems are mathematics; R549 carries EX-P11 (without its chosen value) as the named hypothesis `mixer`, as its card says.
- **Rule 8:** the placed boost statements carry the change of observer as their sources label it (P6, IMPORT, as hypotheses), never as proved steps; R565 holds for every continuous clock rate q (no one rate for every observer). Nothing here touches the causal boundary or a clock rate at a place.
- **Rule 10:** no rule offered. **Rule 11:** no number computed.
- **Rule 12 (PROOF_GATE):** the only public theorems added are the 56 rows' (5 rows private by the plan); every other theorem is a private step; the `example`s add no theorem. No `L` as a region (check_L: REGION 0; L here is a length of an interval).
- **Never list:** no whole-root `lake build`; no existing module or theorem edited; nothing written in `patterns_codex`, `gemini`, a card, a page, the register or FROZEN.json; nothing written in `patterns_codex2` outside `lean_writer_5l_3\`; the reviewers' scratch folders not touched (one of my scratch `lake env lean` runs stalled beside a reviewer's for about 5 minutes at 19:53; I stopped my own process only; the reviewer's run then ended on its own); nothing pushed; no sub-agent; no Codex; no Downloads folder; no recursive search from the home folder or a drive root. Read: the brief's files in full where short; the plan's part 3 section; the gate files' rows for part 3; the cards in full; the source files' relevant parts.
