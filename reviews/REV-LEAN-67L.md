STATE (Mon 7 Dec 2026, 05:24 PST by `date`): DONE. THEORY_COMMON read, with its read-first list (PREMISE_RULE, PROOF_GATE, the Iron Man protocol, WORDS and the Words of COMMON_RULES, the article template; the long ones by heading). GR_PROMPT.md read for R585's comparison of readings. PHYSICS_RULES.md (items 7 to 14) and PROOF_GATE.md read. All 64 entries reviewed: REVIEWED 19, REVIEWED AFTER CORRECTION 45, NOT REVIEWED 0. Every correction is COMMENT ONLY and tested on scratch copies; none weakens a statement. Next: the next fix writer's corrections (section 6) and the project manager's items (section 9).

# REV-LEAN-67L: the independent review of LEAN-WRITER-67L's rounds 6 and 7 (64 entries, 13 modules of the patterns root)

*One independent Claude reviewer, on the 2026 Laptop, Monday 7 December 2026, from 04:57 PST (by `date`). Template T5 of `specs\THEORY_STEP_BRIEFS.md`, which is T3 of `GR\specs\SERIES_STAGE_BRIEFS_2026-12-04.md`. Model `GR\specs\REV-14_MESSAGE.md`; form of `reviews\REV-LEAN-5L-4.md`. I did not write the Lean. No sub-agents, no Codex, no `lake build`. I edited no file of the root, no FROZEN.json, no card and no page. TR = `TR\`; GR its parent. Every script, copy, log and member is in `LEAN\patterns_codex2\rev_67l\`. About 400 kB read: the hand-back, the two round plans, CHECK-FREEZE-7 sections 3 and 4, the 64 statements and their docstrings, the six WRITE cards at their Inputs, Output and pseudo code, the documents' blocks on established physics and the derivations' sections on it, `turn_law`'s proof whole, DERIVE-REST-AXES TA-5 and DERIVE-FORM-KEPT's FK-1 to FK-5; the other proofs by script against their sources.*

## 0. Verdict

**All 64 entries stand exactly as frozen.**
- The frozen hash matches on every row, sha256_full and v1, each once in its planned module at the line FROZEN.json gives; the OV-DEF definitions row by its joined blocks; every definition block a row lists is equal. The 13 files equal the writer's `SHA256_AFTER.txt`.
- Every other FROZEN row placed in the 13 files keeps its hashes: 99 of 99 (98 theorem rows and the WITHIN-OWN definitions row). Row 326 is `replaced`; its text stands nowhere.
- Diffed against the history copies, the 10 edited files change only by the planned placements, header paragraphs, imports the plans name, the closing `#print axioms` lines and the four planned edits (section 1, item 2).
- 54 placed proofs equal their sources character for character, and R238's written proof equals FREEZE-PREP-6's, as its plan says. The instance proofs of rows 133, 395 and 402 equal their rows' `instance_proof`; `colour_J_power`'s proof is the plan's call; rows 123 and 134 are unchanged since FIX-LEAN-5L.
- Each of the 62 theorem rows is true as written and compiles on Lean's three standard axioms: 61 print all three, `mirror_lift_group` prints propext alone and `winding_kept` prints none (item (d)). No `sorry` anywhere: `turn_law`'s is closed.
- Each row has a compiled member that I wrote without reading the writer's, and each is general in its class.
- The 6 WRITE docstrings carry their cards' pseudo code word for word.

**The findings:**
- **Item 8 of the physics instructions:** nine module headers do not name a premise of established physics that their new rows touch. These are QuarkDown (none at all), ObjectGeometry (none at all), GranularityTheGrainChains (R282), GeometryWhereWhenWhat (R238), Variation (R524 (iv-1)), SpaceChargeCoupling (R524, R526, R900 (vi)), SpaceColour (R488), AttrHandedness (R581) and AttrExclusion (R554). Each correction adds one paragraph in the words of the block or derivation: R67L-03 to R67L-11.
- **Card paths:** the R238 and R220 docstrings cite the draft cards in `reviews\FREEZE-PREP-6_work\cards\`. The cards are now filed in `proof_cards\`, byte-identical (sha256 e3a44f36…, b04b3aa6…). R67L-01 and R67L-02 fix this.
- **ObjectGeometry's header** gained no round-6 paragraph, although the hand-back says every changed module's did. R67L-04 adds it.
- **QuarkDown's four docstrings** name "the instance's inputs" of instance rows that were not frozen and are not placed. R67L-12 fixes this.

**Totals:**
- REVIEWED 19; REVIEWED AFTER CORRECTION 45; NOT REVIEWED 0.
- Weakening corrections: none.
- Every statement is GENERAL in its class or an INSTANCE proved by calling its general result (rows 133, 394, 395, 401, 402, `colour_J_power`, 438; 403 by Mathlib's chain rule). None is SPECIFIC. `orbital_slope`, `rot`, `bloch` and the R581 rows use three distance coordinates, the allowed case. No statement places L as a region.
- Proposed state: `proved` (and OV-DEF's `placed`) → `reviewed`. The 19 REVIEWED rows move now; the 45 move once their corrections are applied. Row 133 stays `reviewed`.

## 1. Method

1. **Hash** (`recompute.py`, importing `tools\freeze_hash.py`): rows by the index `rows.json` gives, checked by name; both cuts; my own block reader for definitions; every FROZEN row whose `file_placed` is one of the 13 files.
2. **Diff against history** (`diff_files.py`):
   - Each of the 10 edited files against `GR\project\history\lean_before_LEAN-WRITER-67L_2026-12-07\`. No statement of a history copy changed its hash, and no definition block changed.
   - The non-insert hunks are exactly these:
     - CollapseMinimumStep: the header bullet on R210, R210's docstring and proof (row 133's `instance_proof`).
     - SeparateReadings: the docstring header, ` [Fintype K]` and the `intro` (row 389).
     - AttrExclusion line 29: the note on `antisymmetric_repeated_zero`.
     - Variation: `loop_J_power` with `dx_scaled` and `dt_scaled` placed before `colour_J_power`, and `colour_J_power`'s proof becoming the call. The statement of `colour_J_power` is unchanged (sha256_full 8d175d5c2b96b361 before and after).
   - Every insert is a planned placement, a header paragraph, a planned import, or the closing `#print axioms` lines.
3. **Proofs and docstrings against the source** (`compare_bodies.py`):
   - Each declaration is cut from `theorem` to the next top-level item and compared with the plan's source and with the freeze merge's compiled copy.
   - Each placed docstring is the writer's header paragraph followed by the source's docstring, character for character, where the source has one.
4. **Compile and axioms** (`make_copies.py`, `run_copies.sh`):
   - Byte copies of the 13 modules were compiled with `lake env lean` from the root, each followed by a command that prints the axioms of every theorem constant the file declares, and by `#print axioms` for each row theorem.
   - 13 of 13 exit 0, 0 errors, no `sorry`.
   - 1062 theorem constants, every set within propext, Classical.choice, Quot.sound.
5. **Forbidden tokens** (`scan_modules.py`, on the added text): none. Every public theorem added is a row or `colour_J_power`; 130 declarations added in all, the private steps as the hand-back's section 3 lists them.
6. **Members** (`Members67L.lean`, 61 examples, and `MembersChannel67L.lean`, 1 example):
   - Both compile: exit 0, no `sorry`.
   - Each example applies the row's theorem to one choice of every argument.
   - Built along the way: a one-mode `Packet` on the Dirac measure (Q = E = 1, computed); the zero `Field`; the interval Form with its `interval_isMember`; ℤ ⊂ ℝ as an infinite discrete subgroup; trivial representations on ℂ and ℂ × ℂ with u = 1 ⊗ 1.
   - Each module's `.olean` is newer than its source.
7. **Pseudo code** (`check_pseudo.py`): section 4.
8. **Pages** (`page_names.py`): section 8.
9. **Corrections tested** (`corrections_data.py`, `make_corrections.py`):
   - The 17 replacements (12 ids) were applied in order to scratch copies of 9 files; each old text was found exactly once.
   - No statement hash (full or v1, every theorem) and no definition block changed; the text with every comment removed is unchanged in all 9.
   - The 9 corrected copies compile: exit 0, 0 errors, no `sorry`; 732 theorem constants, all within the three standard axioms; last run 05:20 PST.
   - `GR\project\tools\check_words.py` on every added text: 0, 0, 0.

## 2. Each entry

Module names: GWW = Stage1.GeometryWhereWhenWhat; CMS = Stage1.CollapseMinimumStep; SR = Patterns.Finite.SeparateReadings; GTG = Stage1.GranularityTheGrainChains; WBR = Stage1.WfBornRule; OG = Stage1.ObjectGeometry; EXC = Stage1.AttrExclusion; SCC = Stage1.SpaceChargeCoupling; COL = Stage1.SpaceColour; VAR = Patterns.Analysis.Variation; HAND = Stage1.AttrHandedness; MAG = Stage1.AttrMagnetism; QD = Stage1.QuarkDown. Hashes are the recomputed sha256_full (first 16), equal to the frozen ones. RAC = REVIEWED AFTER CORRECTION. Corrections are R67L-nn.

| Rd/# | Row | Reg | Kind | Statement | Hash | Verdict | Corr. | Member |
|---|---|---|---|---|---|---|---|---|
| 6/1 | 384 | R238 | PLACE | GWW OV-DEF (definitions) | 392fe606b4859441 | REVIEWED | – | factorData is a PairingData (inside 385's member) |
| 6/2 | 385 | R238 | WRITE | GWW.overlap_factorizes | 803fc556a81d49e9 | RAC | 01, 06 | X = Y = Unit (Dirac), 𝕜 = V = ℂ, the zero data |
| 6/3 | 388 | R210 | PLACE | CMS.zero_interval_passing_flat | a62bede4b4a7fd92 | REVIEWED | – | one-mode packet, u = e₀, c = 1, t₀ = 0 |
| 6/4 | 133 | R210 | PLACE (proof edit) | CMS.zero_interval_passing | 01799f25de796b1a | REVIEWED | – | the same packet, n = e₀ |
| 6/5 | 123 | R192 | PLACE (done before) | CMS.read_step_motion | 9b5f60415ba85a06 | REVIEWED | – | n = e₀, γ = 1, β = 0, c = 1 |
| 6/6 | 134 | R376 | PLACE (done before) | CMS.share_split_identity | 9b4a0590c5556ed6 | REVIEWED | – | E = ℝ, e = a w |
| 6/7 | 389 | R652 | PLACE (replaces 326) | SR.separate_readings_match | 144acc11f192d62b | REVIEWED | – | x = 1/2, i = 0, β = 1, h = 0, d = 1 |
| 6/8 | 306 | R213 | PLACE | GTG.d_le_dist | 129bd10a7168b3cb | REVIEWED | – | c = 1 |
| 6/9 | 304 | R213 | PLACE | GTG.distinguishable_times | 22f8d5928aefb003 | REVIEWED | – | one-mode packet, η = 0, S = {0} |
| 6/10 | 305 | R213 | PLACE | GTG.distinguishable_placements | 274fe1b3f4690966 | REVIEWED | – | the same, read inside, c = 1 |
| 6/11 | 313 | R226 | PLACE | WBR.odds_join_iff_filtered | 58fbb5f805c872fd | REVIEWED | – | one passing option, h = id, V = p = w = vol = 1 |
| 6/12 | 383 | R220 | WRITE | OG.modal_energy_sum | da5fd20da7fd8772 | RAC | 02, 04 | the interval Form (a member), φ = φ̇ = 0 |
| 6/13 | 382 | R555 | WRITE | EXC.channel_filling | 05268f5eee049628 | REVIEWED | – | E = ℝ, K = ℤ, 2J + 1 = 1, N = 2, constants 1 |
| 6/14 | 381 | R523 | WRITE | SCC.uniform_turning_receiver | b043f954e4cab235 | REVIEWED | – | one mode, Ω = λ = 0, I = ℝ, every amount 0 |
| 7/1–6 | 390–395 | R488 | PLACE | COL.joint_admits_iff … unit_rest_admits_one | 625aaf11…, eb68e34f…, 6619acb7…, 6e028a27…, 9d44d69a…, 54c1dea9… | RAC | 09 | ι = Fin 2, C = 0; rest returns 1 and 2; u₁ S = 2 or −1 |
| 7/7 | 396 | R524 | PLACE | VAR.loop_J_power | 9b0ab29109757f47 | RAC | 07 | σ = 1, f = 0, the zero Field |
| 7/8 | – | (C524-9) | PLACE (proof edit) | VAR.colour_J_power | statement unchanged | REVIEWED | – | (its general row's member) |
| 7/9–16 | 397–404 | R524 | PLACE ×7, WRITE `registered_sector` | SCC.one_profile_reading_zero … registered_sector | 428c4328…, e971600c…, 68503e7f…, 2e557367…, 35af39cc…, 863464c0…, d5b50d5b…, 5482ed87… | RAC | 08 | h = sin, v = cos; N = M = 1; the zero Field, n = 1 |
| 7/17–28 | 405–416 | R526 | PLACE | SCC.forward_monomial … forward_inverse | a689215f…, 7fcf6a8e…, e748768c…, f23d2a67…, 5025bf6e…, c01b7990…, 769ae8d5…, 39b10d61…, 0a2a797b…, 3bf2ba09…, b75aae84…, 7867aad8… | RAC | 08 | p = 1; η = 2; no hypotheses for the ranks |
| 7/29 | 440 | R900 | PLACE | SCC.uniform_turning_receiver_readings | 5ce02525afcc07bf | RAC | 08 | ι = Unit, Ω = 0, Xs = ℝ |
| 7/30 | 421 | R554 | PLACE | EXC.exc_third_centre | ef72199692c08cdf | RAC | 11 | trivial group, E = ℂ, W = ℂ × ℂ, u = 1 ⊗ 1 |
| 7/31 | 441 | R545 | PLACE | EXC.antisymmetric_repeated_zero | fa12da178af89e40 | REVIEWED | – | V = H = ℂ |
| 7/32–39 | 422–429 | R581 | PLACE | HAND.mirror_lift_group … mirror_reading_O3 | 34f8a149…, edb212d9…, c9e178dc…, ac2a58b6…, 019e75ac…, 2b28b317…, 979e91a7…, f7eb0e8b… | RAC | 10 | Multiplicative ℤ; w = 1; α = 1, β = 0; R = 1 (rot 1 0 = 1) |
| 7/40 | 430 | R585 | PLACE | MAG.rest_axes_transport | b55d554dd73550f4 | REVIEWED | – | n = 2, m = 1, g = diag(−1, 1), U = (1, 0), e = (0, 1) |
| 7/41 | 431 | R585 | PLACE | MAG.spin_transport_kept | d8829125f3329113 | REVIEWED | – | the same, s = (0, 1) |
| 7/42 | 432 | R585 | WRITE | MAG.turn_law | 70e71d3edb5daaa5 | REVIEWED | – | n = 1, g = η, Λ = 1, σ = (1) |
| 7/43 | 433 | R592 | PLACE | MAG.orbital_slope | 71c8793c84ddd959 | REVIEWED | – | C = E* = q = 1, δ = (1, 0, 0) |
| 7/44–45 | 437–438 | R282 | PLACE | GTG.nearest_of_time_invariant_options, nearest_common_frequency_no_time_part | 1234e49856e940c8, 3e7e611628746d10 | RAC | 05 | Opt k = {0}; the one-mode packet at every step |
| 7/46 | 439 | R286 | PLACE | GWW.excludes_iff_oneSupport | 02ccbb9d91a1d3e7 | REVIEWED | – | W = ℝ, K = Fin 2, both parts 0 |
| 7/47–50 | 417–420 | R723 | PLACE | QD.hadd_run_shares … nucleon_keeps_iff | 8aaca6a7…, 43d59e5f…, 544694cf…, d8771ab3… | RAC | 03, 12 | N = 1, q_u = 1, q_d = 0, Q k = 1 − k |

**Statements against derivations and cards.** CHECK-FREEZE-6 and -7 found each frozen text exact. I re-read each WRITE statement against its card's Output, and none is weaker:
- R238: (1) to (3) as the card gives them.
- R220: (i) and (ii) of the card, on c2's class.
- R555: wider than the card's full-rank lattice (every infinite discrete subgroup); E₊ = N s ω₀; −dE₋/dL exact and positive once a slot has κ ≠ 0.
- R523: (i) to (iv), with `hJsum`, `hHsum` kept by decision.
- R524: (i) to (iii).
- R585 `turn_law`: TA-5 (item (a)).

**Instances.** Each instance's proof calls its general result, and its docstring opens "Instance of `<general>` (`<file>`)": rows 133, 394, 395, 401, 402, 438 and `colour_J_power`; row 403 calls Mathlib's chain rule, as its corrected `instance_of` says.

**Hypotheses the proofs do not use** (told, kept as frozen; no correction): R523 `hJsum`, `hHsum`; R900's `Summable`; `forward_inverse`'s `hp` at entries 2 and 3.

## 3. The build record

The writer built only by name: the 8 round-6 modules, then the 9 round-7 modules with Variation's six importers, then 4 rebuilt modules, all exit 0; `leanchecker` 26 of 26 exit 0. I did not rebuild.

The modules that import an edited module all import Variation: SpaceChargeCoupling and SpaceColour, both edited and built in round 7, and Pilot.R.ModeEq, Pilot.R.Rect and the E1 pages, which the writer built. No Lean file calls `separate_readings_match`, and none names `SpaceChargeCoupling` outside its own file. The library root `Patterns.lean` imports Variation and was not built (as before).

## 4. The WRITE cards and their pseudo code (msg_1463)

In all 6 WRITE docstrings, the card steps that belong to the statement stand word for word, in order: 36 steps in all (`check_pseudo.py`).
- R238: 6 of 6.
- R220: 7 of 7.
- R555: 7 of 7.
- R523: 8 of 8.
- R524 `registered_sector`: steps 1 to 6. Steps 7 to 12 are clause (iv)'s, carried by the placed rows `loop_J_power` to `eqp4_tau_a_is_derivative` from their files, and the docstring says so.
- R585 `turn_law`: steps 6 and 7. Steps 1 to 5 belong to `rest_axes_transport` and `spin_transport_kept`, placed from file. This split is CHECK-FREEZE-7's own, in the corrected docstring.

**Steps done another way** (the hand-back's section 4): I checked each one against the proof. None changes a statement; the hashes are equal, so none weakens one.
- R220 step 3: a Hilbert-basis extension of the modes.
- R555 steps 1 and 2: a private `filling_least` and the enumeration.
- R523 step 1: `free_on` on the interval I; and step 5.
- R524 step 3: `profile_normalization`; and step 4: integration by parts on the period.

**Steps not done:** R523 step 8 (instances) and R585 step 7 (the planar instance). No frozen statement carries them, and a writer cannot add one (N5).

## 5. The five items

**(a) `turn_law` (R585): the `sorry` is closed, the proof is sound, and the COMPAT-P label stands as CHECK-FREEZE-7 corrected it. REVIEWED.**

I read the proof whole (AttrMagnetism.lean:1252 to 1393). Its steps:
1. The product rule gives the derivative of Λᵀ g s.
2. Λ is invertible, because det(Λᵀ g Λ) = det η = −1.
3. `hcomp` is the array identity g′ = Pᵀ G + G P, and `hF` at the unit vectors is G F = −Fᵀ G.
4. The derivative of Λᵀ g Λ = η is zero on the open I (`HasDerivAt.unique` against the constant, which is eventually equal on I).
5. With L M = L′ + P L, step 4 is Mᵀη + ηM = 0. Likewise ηN + Nᵀη = Lᵀ(GF + FᵀG)L = 0.
6. The space blocks of M and N are skew, because η is 1 there.
7. σ_i = (Λᵀ g s)_{i+1} on I. Its derivative is the space component of (Mᵀη)w + (α + κβ)ηu₀ + κ(ηN)w. With Mᵀη = −ηM and u₀ = (C, 0, …), the multiples of U fall out.

This is DERIVE-REST-AXES TA-5 (section 4) step for step, and CHECK-FREEZE-7 3 (f) by hand. The statement is wider than TA-5 in the three told ways (no symmetry of g, no C ≠ 0, every n); none is a weakening, and g's symmetry follows from `hframe` with Λ invertible.

**The docstring** is the row's corrected `docstring` field, byte for byte (sha256 43456dab9d926a14; equal to `CHECK-FREEZE-7_work\turn_law_docstring_corrected.txt` but for its final newline). Its COMPAT-P label is CHECK-FREEZE-7 4.1's:
- DERIVED: DERIVE-FORM-KEPT FK-1 (a), with `form_kept_iff` and `own_frames_compatible` proved in scratch and not placed.
- On FORM's premises: row 50 (ii) on SR-1's line, (L); S-I with E-R, A3-M, A-1e and L-1e UNTRACED; SA-2's linearity; msg_609 HINT.
- For comparisons through own units, and only those (FK-1 (c)).
- The conversion through one observer's units lies outside the class exactly where FK-2 says.
- Which comparison a free spin follows is not yet understood (FK-5 (c), n(n − 1)(n − 2)/6 components).

DERIVE-FORM-KEPT says each of these at the places named. `rest_axes_transport` and `spin_transport_kept` carry the corrected premises (4.2). The module header names the Levi-Civita premise with both halves (CHECK-FREEZE-7 3 (f)). Axioms: the three. Member: n = 1, g = η, Λ = 1, σ = (1).

**(b) Row 389 replaces row 326's text in place: right. REVIEWED.**
- The diff is three lines: the docstring header, ` [Fintype K]` dropped from the fourth clause, and `intro K _ X I M b f hd hr step j k` becoming `intro K X I M b f hd hr step j k` (FREEZE-MERGE-6's `proof_change`).
- The body equals `FM6_Sep.lean`; both hashes are equal; row 326's text stands nowhere.
- The new statement is stronger: every type K, finite or not. No Lean file calls it. Axioms: the three.

**(c) Row 133 (R210) should stay `reviewed`.**
- Its statement and both hashes are unchanged.
- Its proof is character for character the row's `instance_proof`: the one call of row 388, with `exists_unit_across`, compiled by CHECK-FREEZE-6. It supersedes R5L2-10's step 3, as the row says.
- It compiles here on the three axioms, and its docstring opens "Instance of `zero_interval_passing_flat` (`Patterns/Stage1/CollapseMinimumStep.lean`)".
- This review reviews the edit: REVIEWED. The row's `reviewed` field gains this review's line; nothing else changes.
- The same holds for `colour_J_power` (no row), `unit_rest_admits_one` and `eqp4_efforts_balance`.

**(d) `mirror_lift_group` prints propext alone and `winding_kept` none: right.**
- `mirror_lift_group` is group algebra closed by `simpa` and `rw`. Simp's rewriting of propositions uses propext; nothing uses choice or quotients.
- `winding_kept` is four rewrites with equalities of group elements (`mul_assoc`, `htw`, `hΦ`), which need no axiom.
- Both sets lie within the three standard axioms, which is what "done" requires (THEORY_COMMON section 7, item 2). My byte copy of AttrHandedness.lean confirms both, by `#print axioms` and by `Lean.collectAxioms`.

**(e) The namespace `Stage1.SpaceChargeCoupling`: nothing that cites it breaks.**
- No Lean file of the root names it outside its own file or imports the module.
- No page, SPEC, register line or plan JSON names `SpaceChargeCoupling.<name>`. The bare namespace appears only in the codex draft `docs\general-batch-4\codex_draft\DRAFT_REPLY.md` and its check, which are history.
- No hash depends on a namespace.
- In FROZEN.json, row 381's `module` text says "namespace SpaceChargeCoupling" and twenty rows say "namespace as R523's row". This is text only (section 9).
- A page that links one of these rows should use the full name `Stage1.SpaceChargeCoupling.<name>` (rows.json `lean_name`).

## 6. Corrections (for the next writer)

All 17 replacements under 12 ids are in the JSON with their exact old and new text. Each old text is found once where it is applied, in the order given, and each is tested (section 1, item 9). All are COMMENT ONLY.
- **R67L-01** (GWW, two replacements) and **R67L-02** (OG, two replacements): R238's and R220's docstrings name the filed cards `proof_cards/R238_overlap_factorizes.md` and `proof_cards/R220_modal_energy_sum.md` in place of the draft path.
- **R67L-03** (QD header): a paragraph on item 8, in the words of the quark-down block and DERIVE-ROUTE-B-COUNTER section 6.
  - The premise is "exactly three shares".
  - On H-ADD, a run fixes the shares only together with N, and a family exists for every N, k₀ and r.
  - On NUCLEON-ADD, a family is kept exactly when N(P + 1) = 3(r + k₀), so the Δ readings and the proton's 1 do not fix N.
  - Deciding: a fifth Δ member.
- **R67L-04** (OG header): the missing round-6 paragraph, and item 8 for R220: block item 2 (a universal internal speed and a common internal metric). `modal_energy_sum` holds for every member with its own speed and size; deciding: SPEED-3.
- **R67L-05** (GTG round-7 paragraph): item 8 for R282, from DERIVE-STEP-TIME section 7. Special and general relativity's premise that a body's successive states are each later on its own clock. The steps with no time part go against it, and the burden is on the premise.
- **R67L-06** (GWW round-6 paragraph): item 8 for R238 (block item 1, one product of attributes with a common symmetry). FACTOR is a hypothesis; no common symmetry and no shared metric is used.
- **R67L-07** (VAR round-7 paragraph): item 8 for `loop_J_power`, from DERIVE-REGISTERED-SECTOR section 6 (Noether's theorem): the rate of the turn's reading is derived without it.
- **R67L-08** (SCC header): item 8 for round 7, in three parts:
  - (1) Noether's theorem and external constraint reactions, for R524's balance.
  - (2) "A constant is fixed once its forward equations are written", for R526's three combinations of the five constants.
  - (3) QED's one response per charge, for R900 (vi).
- **R67L-09** (COL round-7 paragraph): item 8 for R488, from DERIVE-COLOUR-OC-COMPUTE section 6: colour plays no part in which whole spins occur.
- **R67L-10** (HAND round-7 paragraph): item 8 for R581, from DERIVE-MIRROR-LIFT section 8: intrinsic parity, with the spin an axial vector.
- **R67L-11** (EXC round-7 paragraph): item 8 for R554, from DERIVE-EXC-THIRD-CENTRE section 10: the symmetrization premise, not used. Where a total occurs twice, both sectors stay open.
- **R67L-12** (QD, four docstrings): "the instance's inputs: …" becomes a sentence saying that the measured inputs of the proposal's instance rows enter no statement here, because those rows are not frozen and not placed (CHECK-FREEZE-7 3 (b)).

Corrections that would weaken a statement: **none.**

## 7. Notes for the next freeze (no change to a statement now)

- **N1.** R523's `hJsum` and `hHsum`, and R900's `Summable`, are not used by the proofs (told; decision B).
- **N2.** `forward_inverse` does not use `hp` at entries 2 and 3 (told).
- **N3.** `registered_sector` is on the class `Field`, while SPEC e2 asks for finite-energy data (told).
- **N4.** `turn_law` is wider than TA-5 in three named ways (told).
- **N5.** R523 step 8 and R585 step 7 (the planar instance of TA-5, card M3 (iii)) have no frozen statement. A page that states the planar rates needs that instance frozen first.

## 8. The pages' names against the Lean's (for the controller)

`page_names.py` checked every page that a row's FROZEN `cited_by` names.

**Names.** Every row name a page cites is the Lean's name and stands public in its placed module. No page links a round-6 or round-7 row by its placed file.

**Pages that link scratch or draft files:**
- granularity-the-grain: R213's three rows link `docs/object-granularity/derive/scripts/GrainPremise.lean`, marked "PROVED IN SCRATCH".
- wf-born-rule and objects-framework: `odds_join_iff_filtered` links `OddsGeneralScratch.lean`.
- attr-exclusion: `channel_filling` and `antisymmetric_repeated_zero` link the codex draft `AttrExclusion.lean`.
- pattern-charge-coupling: `uniform_turning_receiver_readings` links `GeneralBatch4.lean` line 1602, marked "proved in scratch, checked, not frozen".

**"To come" on the pages:**
- attr-magnetism: card M3 `rest_axes_transport` is "TO COME".
- space-charge-coupling and pattern-charge-coupling: `registered_sector` is "to come" (OPEN_PROOFS.json).
- force-weak-overlap: `overlap_factorizes` is "to come".
- space-spin: OPEN_PROOFS.json says "ObjectGeometry.modal_energy_sum (c3, proved in scratch)".

**Rows that no citing page names yet:** R488 (6), the R524 rows other than `registered_sector`, R526 (12), R554, R581 (8), `spin_transport_kept`, `turn_law`, `orbital_slope`, R282 (2), R286, R723 (4) and `zero_interval_passing_flat`.

**`colour_J_power`** is named in many docs. Its five citing places move to `loop_J_power`, with the instance named (C524-9), on the pages' own round.

## 9. For the project manager

1. **FROZEN.json fields.**
   - Rows 383 and 385: `card_file` names the draft path; the cards are filed in `proof_cards\`.
   - Row 381: `module` names `namespace SpaceChargeCoupling`, and 20 rows say "as R523's row". The placed namespace is `Stage1.SpaceChargeCoupling`.
   - The rows carry no `lean_name`; rows.json has it.
2. **The R220 card:** CHECK-FREEZE-6's two changes to it (gate line 8, its context) are not made. This is a card edit.
3. **States.**
   - The 19 REVIEWED rows move to `reviewed` now; the 45 others once R67L-01 to R67L-12 are applied.
   - Row 133 stays `reviewed`, and its `reviewed` field gains this review.
   - Rows 123 and 134 (`proved`, public since FIX-LEAN-5L, unchanged here) move to `reviewed`.
4. **The hand-back's section 1** says every changed module's header gained a round paragraph. ObjectGeometry's did not; R67L-04 adds it.
5. **R67L-01 to R67L-12 change 9 root files,** comments only. The fix writer rebuilds those modules by name; for Variation, also its importers.

**For the author:** nothing.

## 10. Premises, laws, item 8; unfounded objections

- **Premises:** I added no premise and relabelled nothing. The corrections write in the labels that the blocks and derivations already give (IMPORT on the comparison side; FACTOR, H-ADD, NUCLEON-ADD, DN_exhaust, EQP5, SUCC-OPT, CB-INSIDE, P13 UNTRACED; COMPAT-P DERIVED on FORM's premises). This review rests on no unreviewed law and no import.
- **Item 8:** R67L-03 to R67L-11 state, in each block's or derivation's own words, the premise each new row touches; AttrMagnetism's header already names the Levi-Civita premise. No statement places a causal boundary, carries one number for the amount of energy between observers, uses an approximation, or places L as a region.
- **Unfounded objections** (the standing addition of 6 December). Each document's page has its own list in Appendix A, attached by reference. The objections these statements answer in their general form, each with its statement, are in the JSON (`unfounded_objections`, 14 entries). Some examples:
  - "a step always has a time part": R282.
  - "the carried axes need the Levi-Civita comparison": R585.
  - "the Δ readings fix three shares": R723.
  - "colour plays no part in which whole spins occur": R488.

## 11. Files

- The review JSON: `TR\reviews\REV-LEAN-67L.json`. It holds:
  - the 64 statements with their hashes, members, axioms, sources and verdicts;
  - the 17 corrections with exact old and new text, and their checks;
  - the checks, the five items, the notes, the pages, the objections and the project manager's list.
- Everything else is in `LEAN\patterns_codex2\rev_67l\`:
  - checks: `recompute.py` (`recompute_out.json`), `diff_files.py` (`diff_report.txt`, `.json`), `compare_bodies.py`, `make_copies.py` with the `copy_*.lean` and `log_copy_*.txt` files, `run_copies.sh`, `run_status.txt`, `row_axioms.json`, `axioms_result.json`, `scan_modules.py`, `check_pseudo.py`, `page_names.py`, `statements.txt`;
  - members: `Members67L.lean`, `MembersChannel67L.lean` and their logs;
  - corrections: `corrections_data.py`, `make_corrections.py`, `corrections.json`, the `corrected_*.lean` files and their logs, `new_texts.md`;
  - the JSON: `compose_json.py`, `finish_json.py`, `rev_lean_67l_core.json`.
- **Tokens:** about 0.27 M tokens of context (an estimate; the harness has the exact figure).
