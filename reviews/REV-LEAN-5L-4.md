STATE (Sun 6 Dec 2026, 22:55 PST by `date`): DONE. THEORY_COMMON read, with its read-first list (PREMISE_RULE, PROOF_GATE, the Iron Man protocol, WORDS and the Words of COMMON_RULES, the article template). GR_PROMPT.md read. PHYSICS_RULES.md (items 7 to 14) and PROOF_GATE.md read. All 64 statements reviewed; R475 is not in scope (blocked). I compiled the 24 modules, a member of every statement, every correction (in the 24 modules and in nine existing root files) and the instance checks of item (d) in scratch. Next: the project manager's decisions (section 9) and the next fix writer's corrections (section 6).

# REV-LEAN-5L-4: the independent review of LEAN-WRITER-5L-4's 24 new modules (ROOT-L part 4, 64 frozen statements)

*One independent Claude reviewer, on the 2026 Laptop, Sunday 6 December 2026, from 21:50 PST (by `date`). Template T5 of `specs\THEORY_STEP_BRIEFS.md`, which is T3 of `GR\specs\SERIES_STAGE_BRIEFS_2026-12-04.md`. Model `GR\specs\REV-14_MESSAGE.md`; form of `reviews\REV-LEAN-5L-3.md`. I did not write the Lean. No sub-agents, no Codex, no `lake build`. I edited no file of the root, no FROZEN.json, no card and no page, and pushed nothing; I did not touch LEAN-WRITER-R475's `HopfCoordinates.lean` (it did not exist when I looked). TR = `TR\`. Every script, copy, log and member is in `LEAN\patterns_codex2\rev_5l_4\`. About 450 kB read in all: the 24 module headers, the 64 statements and their docstrings, the 19 cards, the 22 documents' blocks on established physics, and the existing declarations item (d) names; the long proofs only where a question needed them.*

## 0. Verdict

**All 64 statements stand exactly as frozen.**
- The frozen hash matches on all 64, both sha256_full and v1, each once in its planned module (ReceiversGeneralB for R516, R517, R748) at the line FROZEN.json gives. The 24 files equal the writer's sha256 list.
- Each is true as written and compiles on Lean's three standard axioms: 94 of 94 theorems of the 24 modules, the 30 private steps included.
- Each has a compiled member that meets every hypothesis (written without reading the writer's members), and each is general in its class.
- 45 of 45 placed proofs are their source's proof, character for character; 45 of 45 placed docstrings are the writer's header paragraph followed by the source's docstring, character for character.
- The 19 WRITE docstrings carry their cards' pseudo code word for word.
- None is weaker than its card or its derivation, and no correction changes a statement.

Every correction is COMMENT ONLY. R5L4-29 to R5L4-35 (item (d)) are in nine existing files of the root.

**The finding across the whole batch** (as in REV-LEAN-5L-2 and -3): no module header names the premise of established physics that its document's block names (item 8 of the physics instructions). The fix is one paragraph per module header: R5L4-01 to R5L4-24.

**Further findings:**
- The premise sentence "Premises: as the source's docstring and the card list them." stands in 19 WRITE docstrings (a WRITE row has no source docstring) and 35 PLACE docstrings (a placement has no card file): R5L4-25, R5L4-26.
- R787 `stable_iff_no_separating_option` is R224 `no_outcome_without_totals` at one set (its proof is that call), and its docstring does not open with "Instance of": R5L4-27.
- Item (b): two titles of the writer use the word `count`: R5L4-28.
- Item (d): the cards' steps in existing files were not done (correctly: an existing file was outside the writer's brief). R5L4-29 to R5L4-35 give their comment-only form. Several of those steps claim more than the mathematics gives (section 5 (d)).
- For the project manager: four register rows have declarations with no FROZEN row (R532, R587, R591, R791; section 9, item 1).

**Totals:**
- REVIEWED 0; REVIEWED AFTER CORRECTION 64; NOT REVIEWED 0 (R475 is not in this review).
- Weakening corrections: none.
- Every statement is GENERAL in its class (G3, G4); none is SPECIFIC. `curl_has_no_source`, `path_comparison_centre_force` and the other attr-magnetism rows use three distance coordinates, the case the author allows. No statement places L as a region (the writer's `check_L`: REGION 0; `offset_zero_on_region_iff_factor_const`'s region is every set V).
- Proposed state: `proved` → `reviewed` once each statement's corrections are applied.

## 1. Method

1. **Hash** (`recompute.py`, importing `tools\freeze_hash.py`).
   - The plan's 65 rows found in FROZEN.json by `sha256_full`, each once; the 64 done are `proved`, R475 `frozen`.
   - 64 of 64 equal, full and v1; each once, in its module, at FROZEN's `file_placed` line.
   - The definition blocks the rows name are equal: `Jn`, `En`, `Kc`, `Qc`, `Oee`, `Ooe`, `Oeo`, `Ooo`, `S`, `offsetAlong`, `tiltedMean`, `oddsCentre`, `ownCentre`, `rightCircleSq`, `squashedLaplacian`. `InLattice` (R264), `incompatible` (R787) and `familyReading` (R797) are imported from part 3's modules, their one holders.
   - The 24 files' sha256 equal the writer's `sha256_files.txt` (nothing changed since the hand-back).
2. **Proof and docstring against the source** (`compare_bodies.py`, `compare_docs.py`): 45 of 45 declarations identical from `theorem` to the end of the proof; 45 of 45 docstrings are the header paragraph and then the source's docstring, character for character.
3. **Compile** (`make_copies.py`, `check_axioms.py`): byte copies of the 24 modules with `#print axioms` appended for every theorem, compiled with `lake env lean` from the root: 24 of 24 exit 0, no error. 94 of 94 theorems print `[propext, Classical.choice, Quot.sound]`; no `sorryAx`. Warnings: deprecations, one unused `simp` argument, and seven unused hypotheses of frozen statements (R284 `hP`, R495 `hε`, R496 `hL`, R497 `hκ`, R516 `hF`, R473 `hlam` and `hF`; notes N1 to N6).
4. **Forbidden tokens and words** (`scan_modules.py`): none of `sorry`, `admit`, `native_decide`, `axiom`, `set_option`, `unsafe`, `implemented_by` in code. The only public theorems are the 64 rows; no row is private; no definition stands twice. No module holds an `example`.
5. **Members** (`Members5L4.lean`, 64 `example`s, exit 0, no `sorry`): each applies the row's theorem to one choice of every argument. Members with content where the hypotheses allow it: R176's moment is −π/8 ≠ 0 (its hypothesis `hj`, proved from R588's own clause (iii)); R254 at the stationary point −J of z²/2 + Jz; R268 with a factor that varies; R264 at readings (1/2, −1/2), which pass jointly and fail space by space; R474 with a nonzero intertwiner into ℚ ⊗ (the empty tensor product).
6. **The WRITE cards** (`check_pseudo.py`): section 4.
7. **Every correction tested** (`make_corrections.py`, `corrections_data.py`).
   - The 96 replacements (35 ids) applied in order to scratch copies of the 24 modules and of 9 existing root files: each old text found exactly once.
   - No statement hash (full or v1, every theorem) and no definition block changed; the text with every comment removed is unchanged in all 33 files.
   - The 33 corrected copies compile: exit 0, no error, no `sorryAx`; every `#print axioms` output (482 lines, covering all 332 theorems of the 33 files) is exactly the three standard axioms (22:47 PST).
   - `check_words.py` on every added text: 0 hits in our own sentences.
8. **Item (d)'s instance claims** (`InstanceChecks5L4.lean`, exit 0): each existing statement that a correction calls an instance is derived from the general theorem by substitution where noted in section 5 (d).
9. **Stronger forms** (`notes_*.lean`, exit 0, standard axioms): section 7.

## 2. Each statement

Hashes are the recomputed sha256_full (first 16 characters), equal to the frozen ones. CHECK-FREEZE-5 found each frozen text EXACT; I re-read each WRITE statement against its card's inputs and output, and each PLACE statement against its register row's words. Correction numbers are R5L4-nn.

Module names: MAG = Stage1.AttrMagnetism; ANT = Stage1.AttrAntiparticle; FEO = Stage1.ForceElectrostaticOverlap; FGO = Stage1.ForceGravityOverlap; OO = Forces.Shared.OddsOffset; FSO = Stage1.ForceStrongOverlap; UEC = Stage1.UnitElectricCharge; COL = Stage1.SpaceColour; FG = Patterns.Analysis.FlavourGeneral; ME = Patterns.Geometry.ModalEvolution; SG = Patterns.Spaces.Spin.Signs; SQ = Patterns.Spaces.Spin.Squashed; RGB = Patterns.Analysis.ReceiversGeneralB; QA = Stage1.QuarkAttributes; EG = Quarks.Down.ElectricGeneral; QU = Stage1.QuarkUp; WG = Quarks.Top.WholesGeneral; RKG = Patterns.Finite.RanksGeneral; UNR = ParticlePatterns.Unrouted; PF = Stage1.PatternFlavour; PI = Stage1.PatternInertia; PE = Stage1.ParticleElectron; PT = Stage1.ParticleTau; PH = Stage1.ParticleHiggs.

| # | Row | Kind | Statement | Hash | Corrections | Member |
|---|---|---|---|---|---|---|
| 167 | R582 | PLACE | MAG.path_comparison_centre_force | c7059e2183ff557a | 01, 26 | J = 1, Ω the time coordinate, a = 0, the path s·e₁, t = 0 |
| 168 | R582 | PLACE | MAG.m1_gauge | e8d0efc7081a0813 | 01, 26 | the same data, χ = 0 |
| 169 | R582 | PLACE | MAG.calibrated_momentum_rate | 4eedb245a55594b2 | 01, 26 | J = 0, κ = 1, q = 0, E₀ = 0, C = 1, γ = 1, Ω = a = 0, x = P = 0 |
| 170 | R582 | PLACE | MAG.uniform_drive_impulse | 6ff20f2bcf8023f4 | 01, 26 | J = 0, Ω = a = 0, x = P = 0, from 0 to 1 |
| 171 | R582 | PLACE | MAG.path_angle_loop | 67af3a397109fb02 | 01, 26 | Ω = a = 0, both paths at rest, Φ the lifted phase |
| 172 | R587 | PLACE | MAG.independently_preparable_joint_readings | b923ffa2f58e0be8 | 01, 26 | E = ℂ, one value each, both readings the identity |
| 173 | R588 | PLACE | MAG.sampled_readout_general | 25d70e17ae2900fb | 01, 26 | L = v = α = 1, the line {1}, a = d = 1, b = c = 0 |
| 174 | R590 | PLACE | MAG.susceptibility_identity | 8d40bd8d4f52dc51 | 01, 26 | one preparation, E = x², p = 1, μ = −E′ |
| 175 | R591 | PLACE | MAG.curl_has_no_source | acfbdacbf903186b | 01, 26 | a = 0, scale 1 |
| 176 | R588 | PLACE | MAG.sampled_pair_moments | e2bf2b8d6fb77d54 | 01, 26 | one preparation on the line {1} (a = d = 1, b = c = 0), w the cosine of index 2, Λ = 1, B = 0; its moment −π/8 ≠ 0 |
| 177 | R590 | PLACE | MAG.susceptibility_signs | 099a8fb83c133198 | 01, 26 | one preparation of weight 1, vol = c = 1, B = 0 |
| 178 | R613 | PLACE | ANT.Anti.continued_readings_general | 66a72d0fb7355476 | 02, 26 | two coordinates, the first continued, β the identity |
| 179 | R614 | PLACE | ANT.Anti.modal_room_general | b5ec46f3e5ae72a6 | 02, 26 | one whole, two modes, c = Q = 1, every ω = 1, μ = J* = κ = 1, e = 2 |
| 180 | R100 | PLACE | FEO.Charge.registered_angle_not_charge | 44a9e716e4badd7e | 03, 26 | μ = 1, d = (1, 0) |
| 181 | R218 | PLACE | FEO.like_pair | df0a098c23975125 | 03 | u = (1, 0), B = (0, 1), a = b = 1, φ = π/3 |
| 182 | R219 | PLACE | FEO.mirror_pair | 11f6eb2770421a26 | 03 | the same |
| 183 | R117 | PLACE | FEO.circular_iff_no_mirror_cross | 0f594be3da602b93 | 03 | u = (1, 0), B = (0, 1) |
| 184 | R137 | PLACE | FEO.e4i_iff_parity | ac2aa16d975b613d | 03 | L = (−1, −1), P = (1, 1) |
| 185 | R140 | PLACE | FEO.equal_sizes_iff_parity | f42d6770ac378931 | 03 | L = (1, 1), P = (−1, −1) |
| 186 | R250 | PLACE | FEO.route_a_reversal_iff | 02b950fd0534f202 | 03 | one option, p = 1, u = 0, g = 2, e = 1 |
| 187 | R254 | PLACE | FEO.stationary_odd | a3461d42e96bfbfe | 03 | k = 1, Ω = id, dΩ = 1, I = ℝ, the stationary point −J, J = 2 |
| 188 | R254 | PLACE | FEO.stationary_interaction_even | 72aff7f44611c2f3 | 03 | the same |
| 189 | R258 | PLACE | FEO.tilted_mean_mono | 4267672713a199d8 | 03 | two options, p = 1, u = (0, 1), a = 0 ≤ b = 1 |
| 190 | R229 | PLACE | FGO.offset_zero_on_region_iff_factor_const | 7a50a91a9324a583 | 04 | places ℝ, the region ℝ, the factor 1 |
| 191 | R268 | WRITE | OO.odds_centre_offset_every_wave | e856c6e301a39289 | 05, 25 | two options in ℝ at 0 and 1, p = 1, w = (1, 2) |
| 192 | R284 | WRITE | OO.tilted_mean_strict | 9fa51d374b90f4fe | 05, 25 | two options, p = 1, u = (0, 1) |
| 193 | R264 | PLACE | FSO.domain_tests_general | 92d53d4282738228 | 06, 26 | two spaces, s = 1, readings (1/2, −1/2) |
| 194 | R532 | PLACE | UEC.Charge.closed_height | 104cb1c5310d4f9d | 07, 26 | s = 1, I = 1, J = 0 |
| 195 | R484 | PLACE | COL.trip_readings | ed653d7664334906 | 08, 26 | s = 1 |
| 196 | R481 | PLACE | COL.colour_wave_cone | 79949409b25fa0a5 | 08, 26 | M = ν = 1 |
| 197 | R482 | PLACE | COL.line_count_iff | ffdeab7ffee01d45 | 08, 26, 28 | ν = M = 1, e = 2, j = 1, k = 2 |
| 198 | R483 | PLACE | COL.colour_forward_rows | ed3fd175ce39cc39 | 08, 26 | a = ν = M = A = 1, k = 1, z = 1 |
| 199 | R483 | PLACE | COL.colour_wave_scale_invariance | 6b263a4e77b1ae44 | 08, 26 | a = v = M = 1, λ = 2, σ = 3, w = p = 1 |
| 200 | R492 | WRITE | FG.phase_safe_reading | 36bf829bcd0f1b06 | 09, 25 | I = 1, every ω = 1, q = 0, r = 1 on mode 1 and 0 elsewhere |
| 201 | R493 | WRITE | FG.carried_action_substitution | bbca723958f07892 | 09, 25 | c = 1, g = 1, V = 0, the wave's data 0 |
| 202 | R494 | WRITE | FG.tag_share_general | f9256320d01b715f | 09, 25 | Ω = 1, the line {1}, s = b = 1 |
| 203 | R495 | WRITE | FG.flavour_timing_invariant | a874e9d62a2d0c50 | 09, 25 | m = 1, n = 2, the zero state, Ω = 1, ε = 1 |
| 204 | R499 | WRITE | FG.flight_own_time_limit | 4ff07993aadb7cd9 | 09, 25 | C = l = H = 1 |
| 205 | R496 | WRITE | FG.profile_matrix_general | 2e514b4b36867c2d | 09, 25 | L = 1, the profile 1 |
| 206 | R497 | WRITE | ME.free_quadrature_evolution | 7a2ee6c8e5d9a729 | 10, 25 | κ = 1 |
| 207 | R475 | WRITE | `roundLaplacian_eq_hopf_operator` | — | — | not in this review (blocked; the writer's section 2) |
| 208 | R474 | WRITE | SG.turn_signs_agree | 9425b3c5586ad695 | 11, 25 | ℚ, the trivial group, trivial representations, no outgoing factors, εin = 1, T = v ↦ v ⊗ (the empty product) |
| 209 | R473 | WRITE | SQ.squashed_character_dispersion | cfd8dfed26fbab38 | 12, 25 | F = 0, k = 0, λ = 1, μ = 0 |
| 210 | R516 | WRITE | RGB.receiver_circle_modes_general_vi | 27119624f8f3f854 | 13, 25 | ν = 1, F = 1, u = 0, n = 1 |
| 211 | R517 | WRITE | RGB.receiver_circle_modes_general_vii | d77925fc8eac6ae3 | 13, 25 | modes {1, 2}, ω₁ = 1, c = 1, δ = 0 |
| 212 | R446 | PLACE | QA.whole_charge_range | 726fa243fad6afd0 | 14, 26 | u = 2/3, d = −1/3, p = 2, q = 1 |
| 213 | R447 | WRITE | EG.delta_inverse_general | 28e0d92cbf9ac4d5 | 15, 25 | N = 3, members = 4, u = 2/3, d = −1/3, Q k = (3 − k)u + k·d |
| 214 | R707 | PLACE | QU.capacity | a91353c3a526578b | 16, 26 | s = {1, 1, −1}, q = 1, C = 3 |
| 215 | R708 | PLACE | QU.countBound | 0fa51c26754a205c | 16, 26 | q = 1, m = 3, E = 3, ε = 1 |
| 216 | R714 | PLACE | QU.noPartReading | 21cc71bd0f980864 | 16, 26 | two parts in ℤ, the identity wave and reading, b = 0 |
| 217 | R735 | WRITE | WG.sign_inversion_all | 666684968729baf8 | 17, 25 | two rates, three bins, K = 0, L = 1 |
| 218 | R732 | WRITE | RKG.widen_coding | 18e1a8fbff22c198 | 18, 25 | N = 3 |
| 219 | R748 | WRITE | RGB.off_image_no_signal | 676b258b8bfd9075 | 13, 25 | Bool readings with image {true}, q = false, one channel, production the point mass at true |
| 220 | R745 | PLACE | UNR.unrouted_no_reading_of_empty | 2baab1f84548328a | 19, 26 | the colour space |
| 221 | R763 | PLACE | PF.placements_agree_without_index_reading | 20c2b424a5f03c14 | 20, 26 | T = Fin 2, the constant reading, the placement i ↦ i + 1 |
| 222 | R763 | PLACE | PF.matched_placement_count | e55879bed4332cd4 | 20, 26, 28 | T = S = Fin 2, one group, the constant reading |
| 223 | R764 | PLACE | PF.rate_window_set | be54fe89abf5d151 | 20, 26 | two windows, c = 2, δ = 1 |
| 224 | R764 | PLACE | PF.rate_windows_fix_no_spacing | e5c7ae1b89991501 | 20, 26 | one window ℝ, rate 1, ω = 1, a = 2, b = 1 |
| 225 | R772 | PLACE | PI.nuisance_rank_any | 410db2f2917e52c0 | 21, 26 | M = 0 in ℚ^(2 × 3) |
| 226 | R777 | PLACE | PI.sum_fixes_no_part | 4c6b4046d563726d | 21, 26 | two parts in ℤ, a = 1, k = 0 |
| 227 | R773 | WRITE | PI.se_sum_bound | 058c91789a3d7ebf | 21, 25 | the point mass on Unit, two readings constant 1, g = (1, −2) |
| 228 | R787 | PLACE | PE.stable_iff_no_separating_option | 7b9731447a12bbc1 | 22, 26, 27 | one option, coefficient 1, the chance map the identity, every option passing |
| 229 | R791 | PLACE | PE.constants_procedure | 02d99533ab70d61c | 22, 26 | one allowed value, one observation, the eligible set {()} |
| 230 | R797 | PLACE | PT.energy_closed | 99db4483014b30a4 | 23, 26 | one option of one daughter reading 1, the zero wave (no roll from it), Occurs keeping every total |
| 231 | R815 | WRITE | PH.store_pairing_bound_and_freedom | fdf07e04af790a1b | 24, 25 | Z = ℝ, two stores Z_f = (1, 2), Z_H = 1, rates (1, 0) |

**Points against the cards and derivations:**
- **WRITE rows against their cards:** each is the card's output with the card's inputs as hypotheses, as CHECK-FREEZE-5 found. R496 carries `C.IsSymm` (required; the card's step 3 uses it) and is wider than the card in `I` and `ω`. R474 is over a field (the tensor products need a commutative ring) and wider in ε and z. R473 is the corrected text (`ContDiff ℝ ∞`); its second conjunct carries the round spectrum as a hypothesis, as frozen. R735 and R732 are their gate's REWRITE forms. None is weaker than its card.
- **PLACE rows against their register rows:** each states its row's general clause. Four register rows hold more declarations than the gate placed ("PLACE 1 (of 1 statement)"), listed for the project manager (section 9, item 1). R264's register words add a witness (a at i, −a at j), which the frozen iff gives by substitution.
- **Hypotheses the proofs do not use** (no correction now; notes N1 to N6): R284 `hP`, R495 `hε`, R496 `hL`, R497 `hκ`, R516 `hF`, R473 `hlam` and `hF`. The writer kept every one (no statement changed), as item 9 asks.

## 3. The build record

The writer ran one `lake build` naming the 24 new modules (exit 0, 87 s) and `leanchecker` on each (exit 0). I did not rebuild. I compiled byte copies with `lake env lean` from the root, importing the built modules. No root import file imports the 24 modules, and no existing file imports them. LEAN-WRITER-R475 works in the same root on `Patterns/Spaces/Spin/HopfCoordinates.lean`; I read and touched nothing of it.

## 4. The 19 WRITE cards (msg_1463) and "Instance of"

- **The pseudo code stands word for word in each docstring:** every step of each card, in order, as one block. 19 of 19 PASS (`check_pseudo.py`).
- **Steps done another way** (the hand-back's section 4): I checked each against the proof. None changes a statement or weakens one. R284's step 4 uses the analytic function's equality on the whole line and a bound by Σ|u_i| (the card's lemma in its whole-line form). R473 does not include R475 (item (e)). R815 uses g := max 1 (Σ_f r_f/(E_H E_f)), which needs no nonempty family.
- **Steps in existing files, not done:** item (d), section 5.
- **"Instance of":** the 24 modules hold no `example`. One row is an instance of a general theorem already placed: R787's statement is R224 `no_outcome_without_totals` at the set of separating options, and its proof is that one call. Its docstring opens with the writer's header line, and the source's sentence "Instance of `no_outcome_without_totals` with A the separating options" stands in its second paragraph. FAIL, fixed by R5L4-27.

## 5. The five items

**(a) The module names that differ from the cards: nothing that cites them breaks.**
- `FlavourGeneral`, `ElectricGeneral`, `WholesGeneral` (and `RanksGeneral`) are the plan's and FROZEN.json's modules: `file_placed` and `module` agree.
- `ReceiversGeneralB` differs from the plan. FROZEN's `file_placed` names it, but the `module` and `module_path` fields of R516, R517 and R748 still name `Patterns/Analysis/ReceiversGeneral.lean` (`module_differs_from_plan`: true). Section 9.
- No Lean file of the root names any of the 19 WRITE theorems outside its new module, and no existing file imports the new modules.
- No page links a part-4 row by file (no `data-file` link). The pages' mentions of `Patterns/Analysis/Flavour.lean`, `Receivers.lean`, `quarks/Quarks/Down/Electric.lean` and `quarks/Quarks/Top/Wholes.lean` are for the existing theorems there. The register names none of the new modules, and no docs JSON gives a file for the new names.
- The cards' Name and Root-and-file lines keep the proposed files, as their history.
- Full Lean names carry the new namespaces: `Patterns.Analysis.FlavourGeneral.`, `Patterns.Analysis.ReceiversGeneralB.`, `Quarks.Down.ElectricGeneral.`, `Quarks.Top.WholesGeneral.`, `Patterns.Finite.RanksGeneral.`.

**(b) The word `count` in our own prose: R5L4-28, comment only, two titles.**
- SpaceColour line 16: `the line count` becomes "the number of lines".
- PatternFlavour line 8: `the matched count` becomes "the number of matched placements".
- No other comment of the writer's own uses the word. The header lines name `countBound`, `line_count_iff` and `matched_placement_count` as code, and they stay as frozen.
- The sources' docstrings, quoted word for word, keep the word: AttrMagnetism line 307; SpaceColour 66, 470, 471, 515; QuarkUp 76, 78; PatternFlavour 34, 86; PatternInertia 45; Unrouted 30. Each means a number (of lines, labels, charges, placements), never the amount of energy, and a placement keeps its source's text.

**(c) The two docstrings with message numbers: both quotes are exact.**
- R613 (AttrAntiparticle line 60): "G4 ("a central principle; HINT msg_903, msg_941 behind it", SPEC 3.3; PR6 G4)". The docstring is the source's character for character, and the quoted words stand in `docs\attr-antiparticle\SPEC.md` line 40, row 3.3. Both messages are in the author's archive (msg_903, antiparticles and an imaginary distance; msg_941, the same idea tried on antimatter).
- R582 (AttrMagnetism line 126): "Three distance coordinates (allowed, msg_1198)". The source's text, character for character; msg_1198 is the author's answer that allows one time coordinate and three distance coordinates.

**(d) The card steps that would edit existing files.** For the next fix writer, every correction COMMENT ONLY and tested (section 1, item 7). Where I compiled the substitution, it is in `InstanceChecks5L4.lean`.
- **R447 step 6** ("delta_inverse ... rewritten as 'Instance of' this statement; the five Delta statements likewise"): R5L4-29, `quarks/Quarks/Down/Electric.lean`.
  - `delta_inverse` (line 230): its docstring opens "Instance of `Quarks.Down.ElectricGeneral.delta_inverse_general` ... at `members = 4` (so `N = 3` by `DN_exhaust`) and `Q = familyReadings other`". Compiled.
  - `five_member_upper` and `five_member_lower` (lines 57 to 62): instances at N = 4, members = 5, Q k = 3 − k and 2 − k (their H-ADD is `five_member_keeps_rows`). Compiled.
  - The card does not name its "five Delta statements"; these two are the instances the file holds.
- **R493 step 6** ("rewrite CarriedAction.lagrangian's docstring"): R5L4-30, `Patterns/Analysis/Flavour.lean` line 394. The docstring adds that the Lagrangian's time integral along a motion is the action on the flavour clock, by `carried_action_substitution`, and that at g = 1 it is S_F.
- **R494 step 5** (instances `two_line_fringe`, `single_line_constant`): R5L4-31, `Patterns/Analysis/Flavour.lean`.
  - `single_line_constant` (line 277) is conjunct (1) at S = {j}, for Ω ≠ 0. Compiled.
  - `two_line_fringe` (line 250) is conjunct (1) at S = {1, 1 + d} with the balanced vectors, its double sum evaluated by its own proof, a SPECIFIC case (its card). Not compiled as a substitution.
  - R494 carries Ω ≠ 0 for both conjuncts, so these are instances at Ω ≠ 0 only (note N7).
- **R496 step 4** (six instances): R5L4-32 for three.
  - `flavour_multiplication_matrix` (`Patterns/Analysis/Spectra.lean` line 670) and `neighbour_overlap` (`quarks/Quarks/Up/Flavour.lean` line 631) are conjunct (1) at p = cos(πξ/L), with the cosine coefficients p̂₀ = 0, p̂₁ = 1/2 and p̂_k = 0 for k ≥ 2.
  - `constant_source` (line 799) is conjunct (1) at p = 1 (p̂₀ = 1, p̂_k = 0 for k ≥ 1).
  - These are substitutions followed by integrals the existing proofs compute; not compiled as substitutions.
  - `drive_projection`, `interaction_energy_integral` and `drive_force` are NOT instances of R496's two conjuncts: they are the linearity of the overlap and a partial derivative of H_int (the driven equations R496 (2) takes as a hypothesis). No "Instance of" is written for them; the card's step overclaims (section 9).
- **R735 step 4** ("instances: signed_inverse, unresolved_signs, unsigned_total at 2 x 2"): R5L4-33, `quarks/Quarks/Top/Wholes.lean`. None of the three is an instance by substitution.
  - `signed_inverse` (line 216) is the 2 × 2 case of (iii) with the inverse written out (the determinant of `signRows rp rm` is 1 − rp − rm). A docstring says so.
  - `unresolved_signs` (line 222) names two rate pairs with the same readings where that determinant is zero, a witness of (ii). A docstring says so.
  - `unsigned_total` (line 226), the sum of the two readings, is outside R735's statement. No correction.
- **R748 step 4** (instance `fractionalSignal`): no root file holds `fractionalSignal`. It stands only in `docs\pattern-charge\codex_draft\CODEX_REPLY.md` line 331. Nothing to correct now. When it is placed, its docstring opens "Instance of `Patterns.Analysis.ReceiversGeneralB.off_image_no_signal` (`Patterns/Analysis/ReceiversGeneralB.lean`, row R748), at R = Q, I = ΔZ".
- **R516:** its card's step 6 is "combine", done in the proof. No step of R516 edits an existing file.
- **R517 step 6** (instances `cycle_mean`, `tide_cycle_mean`): R5L4-34.
  - `cycle_mean` (`Patterns/Analysis/Receivers.lean` line 171): its second conjunct, the cycle mean, is (vii) at one mode (modes = {1}, ω₁ = ω_n, c 1 1 = λE_n/F). Compiled.
  - `tide_cycle_mean` (`Patterns/Finite/Numerics.lean` line 238) carries no mean: only ∂_h ω_n and J_n ∂_h ω_n = λE_n/(2F). So it is not an instance. Its docstring now says where the mean of cos² is proved.
- **R473 step 5** ("at |k| = 1 rewrite into smf_dispersion; spin_metric_family_goal by algebra"): R5L4-35.
  - `smf_dispersion` (`Pilot/MF/Splits.lean` line 219) is an open goal (a `def … : Prop`): its docstring adds R473's shift on character k (at |k| = 1, ℓ(ℓ + 2) − 1 + λ⁻²). The step from eigenvalues to `omegaSq` (a squared frequency D times the eigenvalue) is not in R473, so the goal stays open.
  - `spin_metric_family_goal` (`Patterns/Finite/Targets.lean` line 153): its three identities follow from `smf_dispersion` by algebra. Compiled.
- **R497 steps 5 and 6** (the modal equations of every smooth fixed-end solution; `flavour_period_iff` for every solution): new statements, not edits of an existing file. Each needs its own frozen statement first.

**(e) R473 does not call R475: confirmed.**
- `Patterns/Spaces/Spin/Squashed.lean` imports `Mathlib` and `Patterns.Spaces.Spin.Laplacian` only.
- No root file holds `roundLaplacian_eq_hopf_operator` or `hopfLaplacian` (`HopfCoordinates.lean` does not exist yet), and R473's frozen statement names neither. The module compiles.
- The plan's call comes from FROZEN.json's `calls` field of R473 (`["roundLaplacian_eq_hopf_operator"]`), which copies the card's step 1 ("include ... R475"), not the statement or the proof. The call can be dropped from the order check.

## 6. Corrections (for the next writer)

All are in the JSON with exact old and new text: 96 replacements under 35 ids. Each old text is found once where it is applied, in the order given, and each is tested (section 1, item 7). All are COMMENT ONLY.
- **01 to 24 (the 24 module headers):** one paragraph each for item 8, inserted before the header's closing line and headed "Item 8 of the physics instructions". Each paragraph is in the words of its document's block on established physics. It names the premise, says what the statements here carry, names the observation that could decide, says that the burden is on the premise, and says that the step by which general relativity merges the observers' different values into one boundary is not touched.
  - 01 AttrMagnetism: Lorentz's force with Maxwell's energy and momentum; the factor two; no magnetic sources; changes carried at C; the comparison of clocks and rulers between observers in relative motion at one place.
  - 02 AttrAntiparticle: CPT pairing; one proper clock for every internal oscillation (GR-UNIVERSAL); baryon number as an accidental symmetry.
  - 03 ForceElectrostaticOverlap: Coulomb's point source (EP-14); the gradient of a pair energy (EP-15); the product q_A q_B; timing; free fall on one metric and F = ma.
  - 04 ForceGravityOverlap and 05 OddsOffset: E1, E3 and E4 of force-gravity-overlap; 05 adds the strict, bounded rise of the offset with the clock-rate gradient.
  - 06 ForceStrongOverlap: quantum chromodynamics (E1); E4 not touched.
  - 07 UnitElectricCharge: whole charge from assignments (E1); E4 not touched.
  - 08 SpaceColour: SU(3) colour in three values; a conventional quantization; one proper time for every clock of a body.
  - 09 FlavourGeneral and 10 ModalEvolution: Planck's E = nħω; flavour as a fixed label; the clock of a carried store; the rest energy set by the label.
  - 11 Signs and 12 Squashed: spin as a label with no internal dynamics; Landau–Yang (particle-higgs); the spin–statistics theorem not used.
  - 13 ReceiversGeneralB: λ_G = 0 (GR1); GR3; whole charge from assignments (pattern-charge).
  - 14 QuarkAttributes, 15 ElectricGeneral, 16 QuarkUp, 17 WholesGeneral, 18 RanksGeneral: a fixed fractional charge per species; three quarks per baryon (M3); constituent quarks and additive spins; the charge read through t → bW; the bottom's −e/3.
  - 19 Unrouted, 20 PatternFlavour, 21 PatternInertia: species labels assigned family by family; free splittings and a unitary mixing matrix; rest energies as inputs, and GR3.
  - 22 ParticleElectron, 23 ParticleTau, 24 ParticleHiggs: Dirac's g = 2 and CPT; kept lepton family numbers and one constant chance of decay; the scalar whose value gives the rest energies.
- **25 (19 WRITE docstrings):** "Premises: as the source's docstring and the card list them." becomes the card's labelled inputs and its anchor. A WRITE row has no source docstring.
- **26 (35 PLACE docstrings):** the same sentence becomes "Premises: those the source's docstring below labels (where it labels none, the statement is mathematics with its own hypotheses); a placement has no card file (its derivation's card key: `KEY`)." The ten placements whose sentence is already specific (R218, R219, R117, R137, R140, R250, R254 twice, R258, R229) are left as they are.
- **27 (R787):** the docstring opens "Instance of `Stage1.CollapseDecay.no_outcome_without_totals` (`Patterns/Stage1/CollapseFusion.lean`, row R224), at the set of separating options (`2 ≤ ev.count o`), with its converse clause on OCCUPY; the proof is that call."
- **28 (two titles):** item (b).
- **29 to 35 (nine existing files):** item (d).

Corrections that would weaken a statement: **none.**

## 7. Notes for the next freeze (stronger general forms; no change to a statement now)

- **N1. R284 holds without `hP`.** With `hp`, `htwo` gives 0 < Σ p. Compiled in `notes_OddsOffset.lean`: exit 0, standard axioms.
- **N2. R496 holds without `hL`.** Compiled in `notes_FlavourGeneral.lean`.
- **N3. R495 holds without `hε`** (CHECK-FREEZE-5 had said so). Compiled in `notes_FlavourGeneral.lean`.
- **N4. R497 holds without `hκ`** (CHECK-FREEZE-5 had said so; its inner `0 < ω`, not tested). Compiled in `notes_ModalEvolution.lean`.
- **N5. R516 holds without `hF`** (CHECK-FREEZE-5 had said so). Compiled in `notes_ReceiversGeneralB.lean`.
- **N6. R473 holds without `hlam` and `hF`** (CHECK-FREEZE-5 had said so). Compiled in `notes_Squashed.lean`.
- **N7. R494's conjunct (1) needs no Ω ≠ 0.** It is the expansion of the square of a finite sum (not compiled). Frozen as one statement with `hΩ`, its instances `single_line_constant` and `two_line_fringe` are instances at Ω ≠ 0 only.
- **N8. R772:** CHECK-FREEZE-5's G3 flag stands (the block fixed at 2 • 1; every invertible block gives the same conclusion). Not tested here.
- **N9. R258 is R268 (iii)'s non-strict clause** at p·e^(a u), w = e^((b − a) u), n = id (R284's card calls it "the non-strict instance"). It is placed with its own proof.
- **N10. R787 is R224 by substitution** (A = the separating options): the gate's G2 ("no result in the library gives it ... by substitution").

## 8. The pages' names against the Lean's (for the controller)

`page_names.py` checked every page that a part-4 row's FROZEN `cited_by` names.
- **Every part-4 row name a page cites exists, public, in its placed module.** No page links a part-4 row by file. A page that links a row should use its full name (the JSON field `lean_name`), which carries the module's namespace and, for R613, R614, R100, R532, R707 and R714, the inner namespaces `Anti.`, `Charge.` and `QuarkUp.`.
- **Rows that a citing page does not name yet** (the pages predate the placement): R100 (force-electrostatic-overlap); R268 (force-carrying-excitation, unify-electrostatics); R284 (force-electrostatic-overlap); R264 (space-charge); R483 `colour_wave_scale_invariance` (pattern-colour); R494 (pattern-flavour, particle-electron-neutrino, particle-tau-neutrino); R495 (quark-strange, quark-charm, pattern-flavour); R499 (space-flavour, attr-mixing, the three neutrino pages); R497 (space-flavour); R516, R517 (space-gravitational-coupling); R447 (quark-attributes, quark-up, quark-down); R735 (quark-top); R732 (quark-bottom); R748 (pattern-charge, bsm-new-particles); R745 (pattern-overview, pattern-flavour, pattern-gravitational-coupling, particle-electron, particle-muon, particle-tau); R763 `matched_placement_count` and R764 `rate_window_set` (pattern-flavour); R773 (pattern-inertia).
- **Pages cite names that no placed module holds:** `uncoupled_spin_slope` (attr-magnetism); `reversal_readings` and `existing_readings_carry_iff` (many pages; R791's other declarations); `fixed_action_every_circulation`, `different_turns` and `zero_action` (unit-electric-charge; R532's other declarations); `fractionalSignal` (pattern-charge, bsm-new-particles; a draft only).
- The particle-muon-neutrino page still calls `tag_share_general` "to come at `space-flavour`".

## 9. For the project manager

1. **Register rows whose other declarations have no FROZEN row and no placement** (the gate placed "1 (of 1 statement)" for each):
   - R532 C-U1: `fixed_action_every_circulation`, `different_turns`, `lattice`, `normalized`, `zero_action`. The register says its main clause is already public through `single_mode_realizable` and `electric_realization`.
   - R587 JOINT-READINGS: `uncoupled_spin_slope`, the export clause.
   - R591 CURL-NO-SOURCE: the clause in n distance coordinates; the source holds no Lean of it.
   - R791 ELECTRON-FREEZE: `reversal_readings`, `existing_readings_carry_iff`.
2. **R5L4-29 to R5L4-35 change nine existing root files.** They need a writer whose brief allows those files. A change to Flavour.lean, Receivers.lean, Spectra.lean or Targets.lean makes the modules that import them rebuild; no import cycle arises, because a comment imports nothing.
3. **The cards' instance steps claim more than the mathematics gives in places** (item (d)):
   - R496's `drive_projection`, `interaction_energy_integral` and `drive_force` are not instances of R496.
   - R735's three are not substitution instances, and `unsigned_total` lies outside R735's statement.
   - `tide_cycle_mean` carries no mean.
   - `fractionalSignal` is in no root file.
   - R447's "five Delta statements" are not named.
4. **R787 is R224 by substitution.** Keep it as a named instance (R5L4-27), or let the documents cite R224 at the separating options.
5. **`two_line_fringe`** (Patterns/Analysis/Flavour.lean:252) is SPECIFIC by its card. Under the gate, a specific statement is brought to the author.
6. **FROZEN.json:**
   - The `module` and `module_path` fields of R516, R517 and R748 name ReceiversGeneral.lean; `file_placed` names ReceiversGeneralB.lean.
   - The `calls` field of R473 names `roundLaplacian_eq_hopf_operator`, which the proof does not call (item (e)).
   - Set the 64 rows to `reviewed` once their corrections are applied; R475 stays `frozen`.

**For the author:** nothing.

## 10. Premises, laws, item 8; unfounded objections

- **Premises:** I added no premise and relabelled nothing. Corrections 25 and 26 write in the labels that the cards and the sources already give (MATH, DEFINITION, the anchors, UNTRACED H-ADD and DELTA-EXHAUST, MX-P05 IMPORT and MX-P06 UNTRACED at R499's use, INTERTWINE at R474's use). This review rests on no unreviewed law and no import.
- **Item 8:** corrections 01 to 24 state, in each block's own words, the premise each module touches.
- **What no statement does:** none places a causal boundary or compares two frames' boundaries. None carries one number for the amount of energy between observers, none uses an approximation, and none places L as a region.
- **Known false (PHYSICS_KNOWN_FALSE.md):** not opened. Judging by the documents' blocks, no conclusion here is of that kind.
- **Unfounded objections** (the standing addition of 6 December). Each of the 22 documents has its own list: its page's Appendix A ("Objections, each with where it is answered"), attached here by reference. The objections that these 64 statements answer in their general form, written from the blocks, each with the Lean statement that answers it:
  - "The magnetic force needs a field that holds energy": `path_comparison_centre_force`, `calibrated_momentum_rate` give q(E + V × B) with calibrated responses, and no field is a thing (attr-magnetism, item 1).
  - "A change of the potential's convention changes the force": `m1_gauge`, `uniform_drive_impulse`.
  - "Two independently preparable readings fit in fewer dimensions": `independently_preparable_joint_readings` (at least pq).
  - "An antiparticle's readings follow from CPT": `continued_readings_general`, `modal_room_general`, reading by reading.
  - "A registered angle carries the charge": `Charge.registered_angle_not_charge`.
  - "The force is minus the gradient of a pair energy": `odds_centre_offset_every_wave` (a covariance; no energy enters).
  - "The offset could be linear in the clock-rate gradient": `tilted_mean_strict` (linear on no open set).
  - "A share passes its whole turn when the whole does": `domain_tests_general`.
  - "Whole charge needs representations or a monopole": `Charge.closed_height`.
  - "Colour needs exactly three lines": `line_count_iff`.
  - "A free flavour wave changes its index": `free_quadrature_evolution`.
  - "The turn signs need QED": `turn_signs_agree`.
  - "The squashed spectrum is assumed": `squashed_character_dispersion`.
  - "A receiver's modes need a constant tide": `receiver_circle_modes_general_vi` (every F(τ)).
  - "An off-image reading can still give a signal": `off_image_no_signal`.
  - "Three shares per baryon need colour": `delta_inverse_general`.
  - "A quark share has a reading of its own": `QuarkUp.noPartReading`.
  - "The top's sign is recovered whatever the response": `sign_inversion_all`.
  - "The wholes fix the bottom's share": `widen_coding`.
  - "A space with no routed reading is tested by the census": `unrouted_no_reading_of_empty`.
  - "The flavour windows fix one spacing": `rate_windows_fix_no_spacing`.
  - "A whole's energy fixes its parts": `sum_fixes_no_part`.
  - "The electron is stable by a law": `stable_iff_no_separating_option`.
  - "A channel is closed by a lepton-number law": `energy_closed` (the kept totals, A3).
  - "The Higgs rates are fixed by the rest energies": `store_pairing_bound_and_freedom` (c_f free in [0, 1]).
- **Process note:** several scratch scripts in `rev_5l_4` were written through quoted shell heredocs (`cat > file <<'EOF'` and `python - <<'EOF'`) and hold Windows paths with backslashes. Nothing in the root or in TR was written that way; this file and the JSON were written with the file tool and by `finish_json.py` (written with the file tool).

## 11. Files

- The review JSON: `TR\reviews\REV-LEAN-5L-4.json`, with the statements, the 96 corrections with exact old and new text, the checks, the items, the notes, the pages, the objections and the project manager's list.
- Everything else, in `LEAN\patterns_codex2\rev_5l_4\`:
  - checks: `recompute.py`, `compare_bodies.py`, `compare_docs.py`, `make_copies.py` with the `copy_*.lean` and `log_*.txt` files, `check_axioms.py`, `scan_modules.py`, `check_pseudo.py`, `page_names.py`, `pages_not_naming.json`, `blocks.txt`, `headers.txt`, `statements.txt`;
  - members and notes: `Members5L4.lean`, `InstanceChecks5L4.lean`, `make_notes.py` and the `notes_*.lean` files;
  - corrections: `corrections_data.py`, `make_corrections.py`, `corrections.json`, the `corrected_*.lean` files and their logs, `new_texts.md`;
  - the JSON and table: `compose_json.py`, `finish_json.py`, `rev_lean_5l_4.json`, `table.md`.
