STATE (Sun 6 Dec 2026, 21:18 PST by `date`): DONE. THEORY_COMMON read, with its read-first list (PREMISE_RULE, PROOF_GATE, the Iron Man protocol, WORDS and the Words of COMMON_RULES, the article template). GR_PROMPT.md read. PHYSICS_RULES.md (rules 7 to 14) and PROOF_GATE.md read. All 61 statements reviewed. I compiled the twelve modules, a member of every statement and every correction in scratch. Next: the project manager's decisions (section 9) and the next writer's corrections (section 6).

# REV-LEAN-5L-3: the independent review of LEAN-WRITER-5L-3's twelve new modules (ROOT-L part 3, 61 frozen statements)

*One independent Claude reviewer, on the 2026 Laptop, Sunday 6 December 2026, from 20:44 PST (by `date`). Template T5 of `specs\THEORY_STEP_BRIEFS.md`, which is T3 of `GR\specs\SERIES_STAGE_BRIEFS_2026-12-04.md`. Model `GR\specs\REV-14_MESSAGE.md`; form of `reviews\REV-LEAN-5L-2.md`. I did not write the Lean. No sub-agents, no Codex, no `lake build`. I edited no file of the root, no FROZEN.json, no card and no page, and pushed nothing; I did not touch LEAN-WRITER-5L-4's files. TR = `TR\`. Every script, copy, log and member is in `LEAN\patterns_codex2\rev_5l_3\`. About 350 kB read in all; the long proofs were read only where a question needed them.*

## 0. Verdict

**All 61 statements stand exactly as frozen.**
- The frozen hash matches on all 61, both sha256_full and v1, each in its planned module at the line FROZEN.json gives.
- Each is true as written and compiles on Lean's three standard axioms: 152 of 152 theorems of the twelve modules, private steps included.
- Each has a compiled member that meets every hypothesis (written without reading the writer's), and each is general in its class.
- 48 of 49 placed proofs are their source's proof, character for character; the 49th (R547) is its source's less the bullet the freeze cut out.
- The 12 WRITE docstrings carry their cards' pseudo code word for word.
- None is weaker than its derivation or card, and no correction changes a statement.

Every correction is COMMENT ONLY. R5L3-20 (item (c)) is in an existing file, `Patterns/Spaces/Charge.lean`.

**The finding across the whole batch** (as in REV-LEAN-5L-2): no module header names the premise of established physics that its document's block "Exactly where this goes against established physics" names (rule 8). The fix is one paragraph per module header: R5L3-01 to R5L3-12.

**Four more findings:**
- The placement dropped the source's STOP comments of attr-exclusion. These name the UNTRACED premises (EX-P05, EX-P06, EX-P07) where each statement's physical reading stops, and `kind_character`'s docstring still points to its "STOP below". R5L3-19 restores the ten, word for word.
- Two placed docstrings are now false in the module: R546 says the one-body identity "is not proved in this file", but R552 proves it there (R5L3-15); R571 points to a GAP `wu_abstract_multiplet` "below" that the module does not hold (R5L3-16).
- Two `example`s are instances of a general theorem but do not open with "Instance of" (R5L3-17, R5L3-18).
- **For the project manager:** R545's conjuncts (i) and (ii), the general core of exclusion, have no FROZEN row and no placement (section 9, item 1).

**Totals:**
- REVIEWED 0; REVIEWED AFTER CORRECTION 61; NOT REVIEWED 0.
- Weakening corrections: none.
- Every statement is GENERAL in its class (G3, G4); none is SPECIFIC. R564, R566 and R567 use three distance coordinates, the case the author allows. R606's two-mode statement uses the threshold the mathematics produces (FROZEN's G3 flag), and its Fourier statement gives one table per N ≥ 3 as the witness of an existential claim.
- Proposed state: `proved` → `reviewed` once each statement's corrections are applied.

## 1. Method

1. **Hash** (`recompute.py`).
   - I found the plan's 61 rows in FROZEN.json by `sha256_full`, each once; all are `proved`.
   - I ran `tools\freeze_hash.py` (imported) on the placed files: 61 of 61 equal, full and v1.
   - Each statement stands once, in its planned module, at FROZEN's `file_placed` line.
   - The definition blocks the rows name are equal: `cq`, `kx` (in the root's `Patterns/Round2/AttrAmountOfEnergy.lean`, their one holder), `chargeAction`, `antisym`, `productState`, `slotOp`, `pairN`.
2. **Proof against the source** (`compare_bodies.py`).
   - Each placed declaration, from `theorem` to the end of its proof, compared with the proof on file the plan names: 48 of 49 identical.
   - R547 differs only by the cut bullet and `refine ⟨?_, ?_, ?_, ?_⟩` made three-way (section 5 (b)).
3. **Compile** (`make_copies.py`, `check_axioms.py`).
   - Byte copies of the twelve modules, with `#print axioms` appended for every theorem, compiled with `lake env lean` from the root: 12 of 12 exit 0, no errors.
   - 152 of 152 theorems (56 public rows, 5 private rows, 91 private steps) lie within `[propext, Classical.choice, Quot.sound]`: 151 print the three, `perm_eq_of_agree` prints `[propext, Quot.sound]`. No `sorryAx`.
   - The only warnings are deprecations, linter notes, and three unused hypotheses of R469 (`hv`, `hb0`, `hbL`; note N1).
4. **Forbidden tokens and words** (`scan_modules.py`).
   - None of `sorry`, `admit`, `native_decide`, `axiom`, `set_option`, `unsafe`, `implemented_by` appears in code.
   - The only public theorems are the 56 public rows. The 5 private rows have `private` on its own line.
   - L appears only as the length of an interval (R469), never as a place (the writer's `check_L`: REGION 0).
5. **Members** (`Members5L3.lean`, `members_CollapseFusion.lean`, `members_AttrAmountOfEnergy.lean`, `MemberR599.lean`), all exit 0, no `sorry`.
   - Each `example` applies the row's theorem to one choice of every argument, so it type-checks only if every hypothesis is met there.
   - The private rows' members are appended to byte copies of their modules.
   - The members are listed in section 2. Two rows had only degenerate members at first; I added members with content for them (R543, two slots; R544, one flip). R599's member is one mode with the generator zero.
6. **The WRITE cards** (`check_pseudo.py`): section 4.
7. **Every correction tested** (`make_corrections.py`, `corrections_data.py`).
   - The 86 replacements (20 ids) were applied in order to scratch copies of the twelve modules and of `Charge.lean`. Each old text was found exactly once.
   - No statement hash (full or v1, every theorem) and no definition block changed. The text with every comment removed is unchanged in all 13 files.
   - The 13 corrected copies compile: exit 0, standard axioms (152 of 152, and Charge.lean's 8 of 8), no `sorry` (21:15 PST).
   - `check_words.py` on every new text: 0 hits in our own sentences.

## 2. Each statement

Hashes are the recomputed sha256_full (first 16 characters), equal to the frozen ones. CHECK-FREEZE-5 found each frozen text EXACT, and I re-read each against the card or derivation card the plan names. Every statement has REVIEWED AFTER CORRECTION. Correction numbers are R5L3-nn.

Module names: CF = Stage1 CollapseFusion (it holds the namespaces `Stage1.CollapseDecay` and `Stage1.CollapseFusion`); C3 = Round2.AttrAmountOfEnergyC3; AOE = Stage1.AttrAmountOfEnergy; TU = Patterns.Spaces.Spin.Turn; ASW = Stage1.AttrStandingWaves; JG = Patterns.Finite.JointGeneral; HAN = Stage1.AttrHandedness; MIX = Stage1.AttrMixing; CA = Patterns.Spaces.ChargeAction; SC = Stage1.SpaceCharge; RG = Patterns.Analysis.ReceiversGeneral; EXC = Stage1.AttrExclusion.

| # | Row | Kind | Statement | Hash | Corrections | Member |
|---|---|---|---|---|---|---|
| 106 | R216 | PLACE | CF.keep_iff_unique | ad3800934d2aa952 | 01, 14 | J = K = Unit, σ always true |
| 107 | R239 | PLACE | CF.phase_sources | 2ea4a0b0cbfb775b | 01, 14 | one mode, its own source and owner, b = 1, θ = 0 |
| 108 | R255 | PLACE | CF.survival_product | 696ddd808e728276 | 01, 14 | share 1/2 at every collapse, S n = (1/2)^n |
| 109 | R252 | PLACE | CF.split_share_curved | 7c39026ebf35278d | 01, 14 | one option, a = w = 1 |
| 110 | R255 | PLACE | CF.channel_shares | dd20402615d68b1c | 01, 14 | one channel, share 1/2 at every collapse |
| 111 | R224 | PLACE | CF.face_support (private) | 238c5c960a27917e | 01, 14 | one option, b = B = 1, h = id, Occurs always, the zero reading conserved |
| 112 | R224 | PLACE | CF.no_outcome_without_totals | 86595ae96a84d734 | 01, 14 | the same, A = every option |
| 113 | R630 | WRITE | C3.c3_b_prime | 88242707650cb7f1 | 02, 13 | E = ℝ, L0 = identity, w = 1, k = 2 |
| 114 | R629 | PLACE | AOE.signed_one_sided | 687c5d23659c39a9 | 03, 14 | e = (−1, 2), k = (3, 3), q = 3 |
| 115 | R630 | WRITE | C3.c3_g_prime | 9e5156318de7538b | 02, 13 | e = (−1, 2), kv = (3, 3), q0 = 3 |
| 116 | R629 | PLACE | AOE.ratio_dichotomy | 37429180f409cd8e | 03, 14 | e = (1, 1), k₀ = k = (1, 2), q = 1 |
| 117 | R629 | PLACE | AOE.centre_momentum_every_clock | 7739e1baf6beecc8 | 03, 14 | one store on ℝ, L₀ = 0, every clock 1 |
| 118 | R629 | PLACE | AOE.internal_legendre (private) | d5e7792448aeea9e | 03, 14 | W = ℝ, L₀ = 0, k = 2 |
| 119 | R629 | PLACE | AOE.whole_energy | ced07278c170b05c | 03, 14 | the data of #117 |
| 120 | R629 | PLACE | AOE.cq_hasFDerivAt (private) | f966ea3169c786dc | 03, 14 | C = 2, V = 1 in ℝ |
| 121 | R629 | PLACE | AOE.positive_one_sided (private) | d0265d4f8e5272e0 | 03, 14 | e = (1, 2), k = q = 3 |
| 122 | R629 | PLACE | AOE.same_derivative_at_touch (private) | e78f746a294f6ade | 03, 14 | k = q = 0 on ℝ |
| 123 | R629 | PLACE | AOE.positive_first_order | eee9dcafcdb37390 | 03, 14 | C = 2, V = 1, two stores on the centre's clock |
| 124 | R627 | PLACE | AOE.rest_invariant_superadditive | 2d9b218d0cb6951e | 03, 14 | two pieces in ℝ, H = (2, 3), P = (1, −1), C = 1 |
| 125 | R156 | PLACE | AOE.c3x_invariant_kept_iff | 88971b5b3cd5d8a5 | 03 | C = 2, δ = 1, X = 1 in ℝ |
| 126 | R428 | WRITE | TU.spin_turn_cos_sin | 6493e42975355904 | 04, 13 | V = ℂ, N = −id |
| 127 | R428 | WRITE | TU.spin_turn_isometry | 2c286aa5c9996edb | 04, 13 | V = ℂ, N = −id |
| 128 | R423 | PLACE | ASW.tripPhase_not_implied_general | f567f12ecf1876be | 05, 14 | J = 1/2 off the lattice of s = 1 |
| 129 | R422 | PLACE | ASW.turn_action_general | 2490f5d3adc44d03 | 05, 14 | V = ℝ, D = 0 |
| 130 | R425 | PLACE | ASW.change_requires_collapse | 2e4bf86443c8b206 | 05, 14 | J constant 0, no collapse |
| 131 | R440 | WRITE | JG.parity_joint_strict | 04298f8ae00539bf | 06, 13 | three coordinates of three values, marked 0 and 1 |
| 132 | R563 | PLACE | HAN.exp_involution | d50c4fe61da08150 | 07, 14 | A = ℂ, N = −1, z = i |
| 133 | R567 | PLACE | HAN.K2_overtake_reverses | 700e0b67f2801283 | 07, 14 | axis e₃, H = E = 1, k = 0, r = −1 |
| 134 | R564 | PLACE | HAN.handed_reading | ed69c0dc951f88b6 | 07, 14 | u = (1, 0), Q = 2, S = (0, 0, 1), p = e₃, R = 1 |
| 135 | R566 | PLACE | HAN.HandBoost.two_boost_actions | 38e155accfc069bb | 07, 14 | no hypothesis; clause (ii)'s inner hypotheses met at #133's data |
| 136 | R568 | PLACE | HAN.HandResponse.family_rigidity | d9ba1962890b5f70 | 07, 14 | E = ℂ, u = 1, v = 0 |
| 137 | R568 | PLACE | HAN.boosted_shares | da14ac88bf020e8d | 07, 14 | E = ℂ × ℂ, N = diag(1, −1), up = (1, 0), um = (0, 1); ε = 1 |
| 138 | R568 | PLACE | HAN.boosted_norm_eigen | f240d684a2035df9 | 07, 14 | E = ℂ, N = 0, λ = 0 |
| 139 | R569 | PLACE | HAN.time_lifts_general | 2281d76e1b519f36 | 07, 14 | w = 1, k = 2 |
| 140 | R570 | PLACE | HAN.mirror_form_general | a15fec305bdaa8cf | 07, 14 | Λ = Bool with `not` |
| 141 | R571 | PLACE | HAN.wu_from_polarization | 2c3a85eef039baa6 | 07, 14, 16 | two doublets, ρ = 0, P∥ = 1 |
| 142 | R565 | WRITE | HAN.one_phase_on_any_clock | 2bfdebbbcb96f395 | 07, 13 | three components, q = 1 |
| 143 | R599 | PLACE | MIX.Modes.separable_motion_keeps_each_circulation | 0716fec7dade8b95 | 08, 14 | one mode, generator zero |
| 144 | R600 | PLACE | MIX.Modes.fixed_energy_path_to_partner | 3b1d96ab1c29999f | 08, 14 | one mode, μ = s = 1 |
| 145 | R601 | PLACE | MIX.Modes.neutral_at_every_time_iff | 84a512616dd95105 | 08, 14 | no hypothesis; two modes |
| 146 | R602 | PLACE | MIX.Modes.uniform_coupling_keeps_total | 1dbadfb346b27133 | 08, 14 | two modes, K all ones |
| 147 | R603 | PLACE | MIX.odd_phase_difference | 1c1c2c7c913b5e56 | 08, 14 | no hypothesis; two routes |
| 148 | R604 | PLACE | MIX.partner_and_exchange_table | ee6040360e6a040f | 08, 14 | every carrier zero on Unit |
| 149 | R606 | PLACE | MIX.reverse_difference_identity | 2f6c91f0ec4252cc | 08, 14 | no hypothesis; two modes |
| 150 | R606 | PLACE | MIX.reverse_difference_two_modes | ab82aa752c87e161 | 08, 14 | U = 1, rows 0 and 1 |
| 151 | R606 | PLACE | MIX.reverse_difference_fourier | e5e8cd1c39997889 | 08, 14 | N = 3, Ω = 1 |
| 152 | R469 | WRITE | CA.charge_action_euler_lagrange | aeaa2ba0914cf81c | 09, 13, 20 | α = v = Ω₀ = L = 1, V = ℝ, u = 0 |
| 153 | R463 | PLACE | SC.modal_spectrum_realizable | 2d59606d2b814b8d | 10, 14 | two bands, ω = (1, 2), E = 3 |
| 154 | R525 | WRITE | RG.stationary_branch_exists | 302347f0e5b9ade6 | 11, 13, 17 | κ = ω = B₁ = η = 1 |
| 155 | R545 | WRITE | EXC.antisymmetric_norm_gram | 9d5a259564a51842 | 12, 13, 19 | the pair: n = 2, P v = v 0 · v 1, x = (1, i) |
| 156 | R541 | PLACE | EXC.class_volumes_add | 2e93d1ee4479f4df | 12, 14, 19 | H = ℂ, T = 1, U = ⊤, p = 1, m = 0 |
| 157 | R540 | PLACE | EXC.slot_symmetric_commutes | 3a80c994ba2af1a6 | 12, 14, 19 | no hypothesis; V = ℂ |
| 158 | R546 | PLACE | EXC.repeated_state_lift | aac20611885c3b7b | 12, 14, 15, 19 | H = ℂ, n = 2, u constant 1 |
| 159 | R549 | WRITE | EXC.two_port_share_lossless | 315f8a8838d5812e | 12, 19 | the identity mixer, a = b = 1, w = 0 |
| 160 | R543 | PLACE | EXC.kind_character | ee37d4da1a0a68cc | 12, 14, 19 | two slots, χ = 1, the sample on slots 0 and 1 |
| 161 | R544 | PLACE | EXC.block_exchange_sign | 7c4b0198c65192ca | 12, 14, 19 | one flip, ρ = 1, ψ = 1 |
| 162 | R542 | PLACE | EXC.invariant_pair_sign | 00d83bfa4d797998 | 12, 14, 19 | the trivial group, p = 0, D = 1 |
| 163 | R548 | PLACE | EXC.filled_family | 5cd8da3ee52ec4b5 | 12, 14, 19 | no hypothesis; spaces ℂ, L = twiceSpin = 1 |
| 164 | R547 | PLACE | EXC.release_route_stops | ba680314c68fd7a4 | 12, 14, 19 | no hypothesis; G = X = Unit |
| 165 | R552 | WRITE | EXC.one_body_det | 294f7296e9cc2228 | 12, 13 | one-body states Fin 2, N = 2 |
| 166 | R553 | WRITE | EXC.su2_characters_trivial | eab96952b34f4358 | 12, 13, 18 | χ = 1 |

**Points against the derivations and cards:**
- **WRITE rows against their cards:**
  - R630 (b′) and (g′) are the gate's form (the card's one statement is two rows; item (a)).
  - R428's isometry is wider than the card: `N` linear, not asked continuous.
  - R469 is the corrected text (`ContDiff ℝ ∞`).
  - R525 has exactly `stationary_receiver`'s hypotheses `hd`, `h0`, `hbranch` as its conclusions.
  - R545 and R549 are the general forms the author approved (msg_1465, msg_1468). The pair case of R545 (iii) and the balanced `two_port_share` are their instances.
  - R440, R552, R553 and R565 are the same as their cards.
- **PLACE rows:**
  - R547 is restricted as frozen: all but (ii′), which rests on the GAP `coupling` (R551). Its docstring says so.
  - R571's statement is proved on the realization. The abstract multiplet's reading rests on the named GAP R572 (held), as its docstring says (corrected by R5L3-16).
  - R599's hypothesis `total` uses motions near each time, as its docstring states.
- **Hypotheses the proofs do not use** (no correction now; notes for the next freeze):
  - R469: `hv`, `hb0`, `hbL` (N1).
  - R440: `hT` is used only to give `Nonempty T` (N2).
  - R545: `P`'s multilinearity, as CHECK-FREEZE-5 found (N4).

## 3. The build record

The writer ran one `lake build` naming the twelve modules (exit 0, 46 s) and `leanchecker` on each (exit 0). I did not rebuild. I compiled byte copies with `lake env lean` from the root. No root import file imports the twelve modules. LEAN-WRITER-5L-4 was building part 4 in the same root while I worked; I read the twelve modules' built files only through `import`, and touched nothing of part 4.

## 4. The twelve WRITE cards (msg_1463) and "Instance of"

- **The pseudo code stands word for word in each docstring:** every step of each card, in order, as one block. 12 of 12 PASS (`check_pseudo.py`).
- **Steps done another way:** the hand-back's section 4 lists them. I checked each against the proof. None changes a statement or weakens one:
  - R428's step 4 uses `HasSum.even_add_odd`.
  - R440 uses `Finset.card_insert_of_notMem`, the renamed lemma.
  - R469's step 3 integrates by parts on the whole plane; step 5 uses ξ = L/(2n). Step 6 was not done (item (c)).
  - R525's step 8 is an `example`.
  - R545 uses `Int.units_eq_one_or`.
  - R549's step 5 is a private lemma for every complex inner-product space.
  - R552 and R553 go through private steps.
- **"Instance of":** the twelve modules hold five `example`s.
  - Three are members (T4): R428 twice and R440. They apply no theorem, so they are not instances. Each docstring says it is a member.
  - Two are uses of a general theorem, so they are instances, and neither opens with "Instance of". FAIL, fixed by R5L3-17 (R525's step 8, an instance of `stationary_receiver`) and R5L3-18 (the use of `su2_characters_trivial` that discharges `filled_family`'s hypothesis).

## 5. The three items

**(a) R630's two rows and R525's module: nothing that cites the names breaks.**
- **`c3_b_prime_g_prime`** is named only by its card (its Name line, and a Root-and-file line that says C3's module) and by plan and review records (FREEZE-PREP-5, CHECK-FREEZE-5, PRE-PROOF-GATE-W2, the writer's hand-back, HANDOFF.md).
  - No page, no Lean file and no register row names it.
  - `plan\OPEN_PROOFS_REGISTER.json` already names `c3_b_prime` and `c3_g_prime` at `AttrAmountOfEnergyC3.lean:29` and `:50`.
  - No page names (b′) or (g′) by a Lean name.
  - The frozen hashes contain no namespace. The two rows are the gate's REWRITE form: (g′) calls (g), `signed_one_sided`, placed in AOE (#114), which comes first.
- **R525:** no file names `Receivers.lean` as the holder of `stationary_branch_exists`.
  - The register names `ReceiversGeneral.lean:32`.
  - The space-charge-coupling page names `stationary_branch_exists` with no file link and still calls it "owed" (section 8).
  - `Patterns/Analysis/Targets.lean` holds `stationary_branch_exists_goal`, a `def … : Prop` with `0 < κω²`. It is now an instance of R525 (compiled in `Notes5L3.lean`). Its docstring, "not completed in this run", is out of date (N5).
  - `Receivers.lean` is unchanged.
  - The plan's part 4 places R516, R517 and R748 in the same new module (section 9).

**(b) Confirmed, each.**
- **R567 after `two_boost_actions`:** its proof calls `HandBoost.two_boost_actions.2` (AttrHandedness line 1081), so it must stand after #135. The plan's order check read only the bare call list `exp_involution` and missed the dotted call.
  - The check file's copy of `two_boost_actions` differs from the frozen text only by the binder name `hP6det` (a diff of the two statements). The placed `two_boost_actions` is the frozen one, and K2 compiles against it.
  - K2's own text is the check's, identical.
- **R547's (ii′) bullet removed as frozen:** the frozen statement is the source's statement less the (ii′) conjunct (diff). The placed proof is the source's less the bullet that held the GAP `coupling` and its `sorry`, with `refine` three-way. Nothing else changed. The module holds no `sorry`. The header and the docstring say that the source docstring below still describes (ii′).
- **`cq` and `kx` imported, not copied:** AOE has `import Patterns.Round2.AttrAmountOfEnergy` and `open Round2.AttrAmountOfEnergy (cq kx)`. The two blocks there are byte for byte the frozen blocks (hash equal), and no other module of the root defines them. One holder.

**(c) R469's card step 6: the correction R5L3-20, for the next fix writer.** It is COMMENT ONLY, in the existing file `Patterns/Spaces/Charge.lean`, the docstring of `restSpectrum` (line 557). I tested it on a scratch copy:
- the old text is found once;
- the 8 statement hashes and 9 definition blocks are unchanged, and so is the code without comments;
- the copy compiles, exit 0, with 8 of 8 `#print axioms` standard.

Old text:
```
/-- The spectrum of the selector's candidate 5, the action with a common rest frequency `Ω₀`
(SEL-01, section 1, candidate 5): `ω̃_n = √((nπv/L)² + Ω₀²)`. -/
```
New text:
```
/-- The spectrum of the selector's candidate 5, the action with a common rest frequency `Ω₀`
(SEL-01, section 1, candidate 5): `ω̃_n = √((nπv/L)² + Ω₀²)`. Derived from the action, not only
defined: by `Patterns.Spaces.ChargeAction.charge_action_euler_lagrange` (ii)
(`Patterns/Spaces/ChargeAction.lean`, row R469), under its hypotheses (`α, v, Ω₀, L > 0`), for
every `n`, every nonzero `e` and every twice differentiable `A`, the separated wave
`u(t, ξ) = A(t) sin(nπξ/L) e` solves the Euler–Lagrange equation `ü = v² u″ − Ω₀² u` of the
action `(α/2)∫∫(|u̇|² − v²|u′|² − Ω₀²|u|²)` at every point exactly when
`Ä = −(v²(nπ/L)² + Ω₀²) A`, and `v²(nπ/L)² + Ω₀² = restSpectrum v L Ω₀ n ^ 2`. -/
```
A change to `Charge.lean` makes the modules that import it rebuild, `ChargeAction` among them. No import cycle arises, because a comment imports nothing.

## 6. Corrections (for the next writer)

All are in the JSON with exact old and new text: 86 replacements under 20 ids. Each old text is found once where it is applied, in the order given, and each is tested (section 1, item 7). All are COMMENT ONLY.
- **01 to 12 (the twelve module headers):** one paragraph each for rule 8, inserted before the header's closing line and headed "Item 8 of the physics instructions". Each paragraph is in the words of its document's block "Exactly where this goes against established physics":
  - 01 CollapseFusion: decay E1 to E3, fusion E1 to E3. The exponential law; the decaying parent alike on its own clock wherever it is; decay and fusion carried by a force; baryon number and charge as laws.
  - 02 C3 and 03 AOE: item 2, one clock for every store (GR3). 03 also covers C1's reading with special relativity at a place (IMPORT, reduced) and item 4.
  - 04 Turn and 05 AttrStandingWaves: the block's three premises (GR1; λ_G = 0; Einstein–Maxwell), which these statements do not carry.
  - 06 JointGeneral: one joint state on a product with independent draws (pattern-overview item 2), and a particle completely described by its labels (particle-standing-waves item 1).
  - 07 AttrHandedness: X1 to X3; the frame action P6 as a named hypothesis; the local clause and GR-UNIVERSAL.
  - 08 AttrMixing: three families for CP; neutral-meson splittings; CPT.
  - 09 ChargeAction and 10 SpaceCharge: Einstein–Maxwell's charge in the source, and the comparisons that carry nothing.
  - 11 ReceiversGeneral: the polarizability, and a change spreading at the speed of light (A3.4).
  - 12 AttrExclusion: spin–statistics; symmetrization; general relativity untouched.

  Each paragraph says the burden is on the premise, names the observation that could decide, and says that the step by which general relativity merges the observers' different values into one boundary is not touched.
- **13 (eleven WRITE docstrings):** "Premises: as the source's docstring and the card list them." becomes the card's labelled inputs. A WRITE row has no source docstring. R549's sentence is already specific.
- **14 (48 PLACE docstrings):** the same sentence becomes "Premises: those the source's docstring below labels (where it labels none, the statement is mathematics with its own hypotheses); a placement has no card file (its derivation's card key: `KEY`)." A placement has no card file. R156's sentence is already specific.
- **15 (R546):** "That identity is not proved in this file" becomes "That identity is `one_body_det` (R552), proved in this module".
- **16 (R571):** "the named GAP `wu_abstract_multiplet` below" becomes the GAP's row R572, held at PRE-PROOF-GATE-W2 (Mathlib has no Casimir operator or projection theorem). The GAP stands in the source file, not in this module.
- **17 (RG's `example`):** opens "Instance of `stationary_receiver` (`Patterns/Analysis/Receivers.lean`), at the branch that `stationary_branch_exists` gives".
- **18 (EXC's `example`):** opens "Instance of `su2_characters_trivial` (`Patterns/Stage1/AttrExclusion.lean`)".
- **19 (ten STOP comments):** the source's STOP lines of `patterns_codex2/fix_drafts_2/AttrExclusion.lean` (lines 71, 101, 157, 239, 285, 314, 356, 485, 660, 837) restored word for word after their statements. Each is headed by one line naming its source line. For R545 and R549 that line names the special statement whose general form this is. With 19 applied, `kind_character`'s "(STOP below)" points to its STOP again.
- **20 (Charge.lean):** item (c), section 5.

Corrections that would weaken a statement: **none.**

## 7. Notes for the next freeze (stronger general forms; no change to a statement now)

- **N1. R469 holds without `hv`, `hb0` and `hbL`.** Compiled in `notes_ChargeAction.lean`: exit 0, standard axioms. Neither the boundary values nor `v > 0` are needed for (i) and (ii).
- **N2. R440 holds with `1 ≤ |T|` in place of `2 ≤ |T|`.** Compiled in `notes_JointGeneral.lean`; the proof is unchanged. With T empty, J = ∅ serves, so the statement holds for every finite T (not compiled). CHECK-FREEZE-5 had noted "drop hT"; the placed proof uses `hT` only through `omega`, for `Nonempty T`.
- **N3. R548 holds with no hypothesis on SU(2)'s characters.** With R553 placed, `filled_family`'s sixth clause holds with no hypothesis `_unitaryCharactersTrivial` (compiled in `Notes5L3.lean`).
- **N4. R545 may hold for every map P with `hprod`.** `P`'s multilinearity is not used (CHECK-FREEZE-5). Not tested here.
- **N5. Targets.lean's goal is now an instance of R525.** `stationary_branch_exists_goal` follows from R525 (compiled in `Notes5L3.lean`). Its docstring is out of date.

## 8. The pages' names against the Lean's (for the controller)

`page_names.py` checked every page that a part-3 row's FROZEN `cited_by` names.
- **Every row name a page cites exists, public, in the placed modules.** No page links any part-3 row by file (no `data-file` link for any of them). The pages' links and status lines predate the placement. A page that links a row should use its full name (the JSON field `lean_name`). The full names carry the namespaces `Stage1.CollapseDecay.`, `Stage1.AttrHandedness.HandBoost.`, `Stage1.AttrHandedness.HandResponse.` and `Stage1.AttrMixing.Modes.`.
- **space-charge-coupling** still calls `stationary_branch_exists` "owed" (cards 4.3 and 5).
- **Pages cite names that no placed module holds, or holds privately:**
  - attr-exclusion: `antisymmetric_repeated_zero` (its conjunct (iii) has the general form R545; its (i) and (ii) are unplaced, section 9), `two_port_share` (the instance of R549), `channel_filling`, `coupledSpinOccurs`.
  - attr-handedness: `boost_norm` (private in HAN) and `wu_abstract_multiplet` (the GAP R572, held).
  - attr-standing-waves and space-charge: `turning_const_of_whole` (private in ASW).
- **attr-amount-of-energy** names no Lean name for (b′) or (g′).

## 9. For the project manager

1. **R545's conjuncts (i) and (ii) are unplaced.** These are the conjuncts of `AttrExclusion.antisymmetric_repeated_zero` that state the general core of exclusion:
   - (i): for every N, the antisymmetric part of a product with a repeated state is zero;
   - (ii): an exchange-odd ψ is orthogonal to such a product.

   They have no FROZEN row and no placement in any part, and no module of the root holds them. Yet PRE-PROOF-GATE-P row 99 says "Place conjuncts (i) and (ii) only (every N slots, every space)", and the R545 card says they "are placed as they stand". A placement row is needed: the source's text without (iii), with `antisymmetricProjection`. It is general and needs no new proof.
2. **R5L3-20 changes an existing file** (`Charge.lean`). It needs a writer whose brief allows that file.
3. **`Patterns/Analysis/ReceiversGeneral.lean` is shared with part 4** (R516, R517, R748; the writer's item 1). LEAN-WRITER-5L-4 is building now.
4. **The plan's order check reads bare names only.** It missed R567's dotted call, so dotted calls should be resolved too.
5. **FROZEN.json:** set the 61 rows to `reviewed` once their corrections are applied.
6. **The cards of R630 and R525 name the old statement and file.** Mark them, or leave them as history, as the cards' own header allows.

**For the author:** nothing.

## 10. Premises, laws, rule 8; unfounded objections

- **Premises:** I added no premise and relabelled nothing. Corrections 13 and 14 write in the labels the cards and the sources already give. Correction 19 restores the source's own STOP labels: EX-P05, EX-P06 and EX-P07, UNTRACED. This review rests on no unreviewed law and no import.
- **Rule 8:** corrections 01 to 12 state, in each block's own words, the premise each module touches.
- **What no statement does:** none places a causal boundary or compares two frames' boundaries. None carries one number for the amount of energy between observers, none uses an approximation, and none places L as a region.
- **Known false (PHYSICS_KNOWN_FALSE.md):** not opened. Judging by the documents' blocks, no conclusion here is of that kind.
- **Unfounded objections** (the standing addition of 6 December, 00:13). Only attr-amount-of-energy has its own list (its SPEC, items (i) to (iv); attached by reference). For the others I wrote these from their blocks, each with the place that answers it:
  - "Survival must be exponential in the parent's time": `survival_product` holds for every sequence of shares, and the exponential law is the case of one share (decay E1).
  - "A share of an outcome is the same at every place": `split_share_curved` makes it follow the local factors of the physical volume (decay 3.5, E2).
  - "A decay or a fusion needs a force": no force enters any share here (E3).
  - "A return of the datum gives whole units": `tripPhase_not_implied_general`.
  - "Full readings in every space give the product of the spaces": `parity_joint_strict` (pattern-overview c1).
  - "One helicity has exactly zero share": `boosted_shares` (iv) gives (1 − √(1 − ε²))/2 > 0.
  - "Two modes can show a reversed difference": `reverse_difference_two_modes` gives zero for every two-mode unitary table.
  - "The rest spectrum is only postulated": `charge_action_euler_lagrange` (ii) derives it (item (c)).
  - "Charge fixes the electric energy": `modal_spectrum_realizable`.
  - "The receiver's response needs an assumed branch": `stationary_branch_exists`.
  - "Spin and exchange need relativistic quantum fields": `invariant_pair_sign` (C3), from rotation alone on a direction-free isolated pair.
  - "The pair norm holds only for two unit states": `antisymmetric_norm_gram`, for every N and any norms.
- **Process note:** I changed four of my own scratch files through a shell: `check_axioms.py` and `compose_json.py` through Python reading a quoted heredoc, `check_axioms.py` once by `sed`, and `notes_JointGeneral.lean` by a one-line Python command. No backslashes were in the inserted text. Nothing in the root or in TR was written that way.

## 11. Files

- The review JSON: `TR\reviews\REV-LEAN-5L-3.json`, with the statements, the 86 corrections with exact old and new text, the checks, the items, the notes and the project manager's list.
- Everything else, in `LEAN\patterns_codex2\rev_5l_3\`:
  - checks: `recompute.py`, `compare_bodies.py`, `make_copies.py` with the `copy_*.lean` and `log_*.txt` files, `check_axioms.py`, `scan_modules.py`, `check_pseudo.py`, `stop_comments.py`, `page_names.py`;
  - members and notes: `Members5L3.lean`, `members_CollapseFusion.lean`, `members_AttrAmountOfEnergy.lean`, `MemberR599.lean`, `Notes5L3.lean`, `notes_ChargeAction.lean`, `notes_JointGeneral.lean`;
  - corrections: `corrections_data.py`, `make_corrections.py`, `corrections.json`, the `corrected_*.lean` files and their logs;
  - the JSON and table: `compose_json.py`, `rev_lean_5l_3.json`, `table.md`.
