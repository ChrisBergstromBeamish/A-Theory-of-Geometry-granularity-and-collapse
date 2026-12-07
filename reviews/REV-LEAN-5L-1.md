STATE (Sun 6 Dec 2026, 19:41 PST by `date`): DONE. THEORY_COMMON read; GR_PROMPT.md read; PROOF_GATE.md read; PREMISE_RULE, the physics rules 7 to 14 (handed by the harness and `PHYSICS_RULES.md`), the Iron Man protocol, WORDS, COMMON_RULES' Words and the article template read. Every section written; the 16 modules compiled by the reviewer from byte copies, the members compiled, the corrections program checked on scratch copies (section 6). Next: the project manager (the corrections for the next writer; sections 5 and 7 for the freeze).

# REV-LEAN-5L-1: the independent review of LEAN-WRITER-5L-1's 16 new modules (ROOT-L part 1, 51 frozen statements)

*One independent Claude reviewer, on the 2026 Laptop, Sunday 6 December 2026, from 19:12 PST (by `date`). Template T5 of `specs\THEORY_STEP_BRIEFS.md` (template T3 of `GR\specs\SERIES_STAGE_BRIEFS_2026-12-04.md`); model `GR\specs\REV-14_MESSAGE.md`; form matched to `reviews\REV-LEAN-5G.md` and `.json`. I did not write the Lean. No sub-agents; no Codex; no `lake build`; no file of the root edited; no file of LEAN-WRITER-5L-2 opened or reviewed. TR = `TR\`; the root = `LEAN\patterns\`. Scratch: `LEAN\patterns_codex2\rev_5l_1\` (copies of the scripts and results in `TR\reviews\REV-LEAN-5L-1_work\`).*

*Read: the brief; THEORY_COMMON and its read-first list; `PROOF_GATE.md`; `GR_PROMPT.md`; `PHYSICS_RULES.md`; T5 and the series T3; `REV-14_MESSAGE.md`; `REV-LEAN-5G.md` whole and the head of its `.json`; `specs\PRE_PROOF_GATE.md` (the card rule, msg_1463); the hand-back `reviews\LEAN-WRITER-5L-1_HANDBACK.md` whole and `LEAN-WRITER-5L-1_work\rows.json`; `plan\STAGE1_WRITING_PLAN.md` (head and ROOT-L part 1); the 51 rows of `plan\FROZEN.json` and rows 27, 91, 116 (R116), 157; the nine cards of the 10 WRITE rows; the rule-8 sections of DERIVE-T (14), DERIVE-C2-FDR (12), DERIVE-OPT (12), DERIVE-TICK (16), DERIVE-ISPEED (11), DERIVE-STEP-OBS (7), FREEZE-GEO-DEFS (7); the law lists of CHECK-DRAFT-GENERAL-BATCH-2 (section 3), -3 (section 3), -4 (sections 1d, 2c); CHECK-FREEZE-5 section 7 (R220, R238); in the root: the 16 modules (every statement and docstring; the WRITE proofs of Members, Killing, Packing, Return, LeastStepClosed whole; ObjectCollapse whole; the other proofs at the steps named below), the head and checks of FreezeGeoDefs (lines 1 to 300, 900 to 1220), `MinimumScale/Pairing.lean` (Packet), `LeastStep.lean` (its rule-8 lines, `ms41`, `route_not_least`), the Pilot's `ProofsParseval.lean` namespaces. About 420 KB read in all.*

## 0. Verdict

**All 51 statements stand exactly as frozen (hash recomputed equal, 51 of 51), compile on Lean's three standard axioms, and have members that meet every hypothesis. None is weaker than its derivation or card; no statement change is needed. Every correction is to a docstring or a module header (comment only; no statement hash changes; checked).** As in REV-LEAN-5G, the finding that runs across the batch: **no module header names the premise of general relativity (or of other established physics) that its derivation names** (rule 8; GR_PROMPT; REV-14's standard). Six modules get one paragraph each (R5L1-01, 02, 07, 08, 10, 11); the geometry and two-form modules touch none (their source checks say so), Killing, Return and Packing are mathematics, and BINS has no source naming one (N10).

| # | Rows | Statements (module) | Verdict | Corrections |
|---|---|---|---|---|
| 1 | R212 | the definitions c2, c3, c5 (`Patterns/Stage1/FreezeGeoDefs.lean`, byte copy) | **REVIEWED** | — (section 7 (c)) |
| 2, 3, 4, 7 | R271, R265, R273, R274 | `FreezeGeoDefs.QuadraticForm.modesComplete_of_parseval`, `circle_modes_complete`, `circle_isMember`, `interval_isMember` | **REVIEWED** | — |
| 5 | R276 | `FreezeGeoDefs.twisted_isMember` | REVIEWED AFTER CORRECTION | R5L1-15 |
| 6 | R271 | `FreezeGeoDefs.interval_modes_complete` | REVIEWED AFTER CORRECTION | R5L1-14 |
| 8, 13 | R119 | `Stage1.ObjectGeometry.circle_profiles_any_phase`, `circle_form_pairing` | REVIEWED AFTER CORRECTION | R5L1-06; R5L1-05 |
| 9 to 12, 14 | R215 ×2, R119 ×3 | `fixed_end_interval_spectrum`, `_fields`, `circle_modes_general_spectrum`, `circle_profile_zeros`, `circle_scaling` | **REVIEWED** | — |
| 15 | R221 | `CollapseFromObservation.ModalTotalsKept.modal_totals_kept` | REVIEWED AFTER CORRECTION | R5L1-07 |
| 16 to 23 | R240, R114, R232, R256, R120, R223, R228, R257 | `Stage1.ObjectsFramework.…` (eight) | REVIEWED AFTER CORRECTION | R5L1-01 (R120 also R5L1-16) |
| 24, 25 | R214 ×2 | `Stage1.ObjectCollapse.history_total_kept_iff`, `history_total_kept` | **REVIEWED** | — |
| 26 to 28 | R244, R241, R242 | `reach_reciprocity`, `reach_levelset_continuation`, `reach_levelset_no_interior` | REVIEWED AFTER CORRECTION | R5L1-02 (R241 also 04; R242 also 03) |
| 29 | R233 | D-1 to D-10, 13 definitions (`CollapseFromObservation.DefinedOptionsD`) | REVIEWED AFTER CORRECTION | R5L1-10 |
| 30 to 41 | R217, R167, R225, R182, R181, R189, R202, R248, R234, R247, R249, R251 | `Stage1.ObjectGranularity.…` (twelve; R225 private) | REVIEWED AFTER CORRECTION | R5L1-08 (R167 also R5L1-09) |
| 42 to 45 | R259 ×4 | `CollapseFromObservation.AdmissionLeaves.…` (four) | **REVIEWED** | — |
| 46 | R272 | `MinimumScale.Killing.killing_integration_step` | REVIEWED AFTER CORRECTION | R5L1-12 |
| 47 | R217 | `MinimumScale.MS.LeastStep.least_step_in_closed_family` | REVIEWED AFTER CORRECTION | R5L1-11 |
| 48 | R262 | `MinimumScale.MS.Return.almost_periodic_return` | REVIEWED AFTER CORRECTION | R5L1-13 |
| 49 | R270 | `Patterns.Math.Packing.separated_card_le` | **REVIEWED** | — |
| 50, 51 | R115 ×2 | `Stage1.WfBornRule.bin_of_action` (private), `fin_part_satisfiable` | **REVIEWED** | — |

**Totals (the 51):** REVIEWED 19; REVIEWED AFTER CORRECTION 32; NOT REVIEWED 0. Weakening corrections: **none**. Gates: every statement GENERAL in its class; R212 and R233 DEFINITIONS (general); the packet rows (R217 ×2, R167, R225, R182, R181, R189, R262) carry `MinimumScale.MS.Space = EuclideanSpace ℝ (Fin 3)`, the author's allowed case (three distance coordinates); none SPECIFIC. State change proposed: `frozen` → `reviewed` for the 19 now; `frozen` → `proved` now and `reviewed` once the comment-only corrections are applied for the 32. Per statement: `REV-LEAN-5L-1.json`.

## 1. Method

1. **Hash.** `TR\tools\freeze_hash.py`, imported (not copied), by my own script `recompute.py`, on the placed root files; each row found in FROZEN.json by the writer's `frozen_index` and its name checked equal; each declaration found in its module by name (not by the writer's line). **51 of 51 equal**: 49 theorems on `sha256_full` and `sha256` (v1) both; R212 by its method (the whole file: text and bytes, `5b0a0a05…`, equal to the source file's bytes too); R233 by its method (the 13 blocks joined, and each block's own hash: 13 of 13 equal). Every name is found exactly once in its module.
2. **Proof against the source** (`compare_bodies.py`; for every PLACE row the whole declaration in the placed module against the file the plan names): **37 of the 39 PLACE theorems identical character for character** (36 by the script; circle_scaling's one reported line is a blank line after the proof, and its 54 lines hash equal in both files); the two that differ are the writer's two changes, item (a) of section 7. The private `circle_profiles_any_phase_vector` is GeneralBatch4's `circle_profiles_any_phase`, statement and proof, but for its name and `private` (46 lines, checked).
3. **Elaboration.** Equal text can elaborate to a different statement (section variables, `open`, a name resolving elsewhere). Checked: (i) `#check` of every WRITE row and of the R119 and R234 rows in `Witness5L1.lean`: no section variable is added (the `variable` lines of MembersCircle and MembersInterval are shadowed by each statement's own binders; Lean's "automatically included section variable" warnings fall on 8 private steps only); (ii) R233's definitions rest on c3 (`GranularityOver`, `DSpaceOver`, `TurnsOver`, `Whole`): their code in FreezeGeoDefs is equal, block for block, to the frozen core's section `Frozen` (`compare_c3.py`).
4. **Compile** (`make_copies.py`, `compile_copies.sh`): a byte copy of each of the 16 modules with `#print axioms` appended for EVERY `theorem`/`lemma` it declares (143 names, private steps and FreezeGeoDefs' 7 included, full names computed from the namespace lines), compiled with `lake env lean` in the root: **16 of 16 exit 0, 0 errors, no `sorry`**. **143 of 143 answer `[propext, Classical.choice, Quot.sound]` exactly.** The writer's oleans (19:04 to 19:05) are newer than the sources (19:04; FreezeGeoDefs, DefinedOptionsD, Members earlier, each olean after its source). Warnings only: deprecations (MembersCircle 35, MembersInterval 4, `push_neg` 1), unused simp arguments (ObjectsFramework 3), unused section instances on 8 private steps, two "Try this" (Packing).
5. **Forbidden tokens:** no `sorry`, `admit`, `native_decide`, axiom declaration, `unsafe`, `implemented_by` in code; `set_option` other than a linter only in R212's byte copy (`synthInstance.checkSynthOrder false in`, twice: frozen text).
6. **Members** (`Witness5L1.lean`, mine, written without reading the writer's members; `wcopy_09.lean`, `wcopy_15.lean` for the two private rows, appended to scratch copies of their modules): every theorem with hypotheses applied to a member that meets all of them; all compiled exit 0. Members with content where I could: MS (41)'s packet on file (two modes, frequencies 1 and 3, Q = 1) with a passing step (0, π/2) from `route_not_least`; a one-direction packet built here; ℂ² with its orthonormal pair; two points 2 apart; a jump and its compensation; a filter that removes an occupied option.
7. **Cards** (`check_pseudo.py`): the 10 WRITE docstrings against their nine cards (section 4).
8. **Pages** (`page_names.py`, `page_names_check.py`): every built page, part, `OPEN_PROOFS.json`, stub file and SPEC of `TR\docs\` that cites a name of the batch, with the qualified forms it cites (section 3).

## 2. Each statement: hash, claim, general, member, rule 8

"Hash" = recomputed `sha256_full`, first 8 characters (equal to FROZEN.json's for every row). "Against" = the statement against its derivation and card. Every PLACE statement is the text its freeze check found EXACT (CHECK-FREEZE-5, CHECK-FREEZE-ROUND3-A for R241, R233), placed identical; none drops a condition of its derivation. Members: `Witness5L1.lean` unless said.

| # | Row | Statement | Hash | Against | Gate | Member | Rule 8 premise touched |
|---|---|---|---|---|---|---|---|
| 1 | R212 | FreezeGeoDefs (c2, c3, c5) | 5b0a0a05 (file) | definitions as frozen | DEFINITIONS | the file's own K1 to K13 | named in the file (one clock rate per event) |
| 2 | R271 | `modesComplete_of_parseval` | dd3951f9 | the card's GEN-PARSEVAL exactly (D linear on 𝒜, hD, (a), (b)); (b) needed (card's test case) | GENERAL: every 𝕜, K, V, Q with IsSpectral | the interval and both circle Forms: the instance proofs apply it and discharge hD, ha, hb | none |
| 3 | R265 | `circle_modes_complete` | c11c743c | card output; on the admitted C¹ core; the row's part (b) is the card's named GAP (step 7), not dropped | GENERAL in the Form's class | V = ℝ¹, its basis, constants 1, θ₀ = 0 | none |
| 4 | R273 | `circle_isMember` | 0e204d72 | card output | GENERAL | constants 1, 2, 3, θ₀ = 1 | none |
| 5 | R276 | `twisted_isMember` | 0f388fe9 | card output | GENERAL | constants 1 | none |
| 6 | R271 | `interval_modes_complete` | 91c9b33f | card output; "Instance of" opens it; the proof applies the general step | GENERAL | m = 1 | none |
| 7 | R274 | `interval_isMember` | a43c841d | card output | GENERAL | m = 2 | none |
| 8 | R119 | `circle_profiles_any_phase` | 56641b69 | INERTIA c2 whole, stronger (zeros on the line, distinctness: CHECK-DRAFT-GENERAL-BATCH-3) | GENERAL (scalar profiles; N1) | n = 1, m = 2, a = 0 | none |
| 9 | R215 | `fixed_end_interval_spectrum` | e7e157ee | c4 (i) | GENERAL: every V, L | V = ℝ, L = 2; inner hypotheses met by its own converse | none (GB-4 1d) |
| 10 | R215 | `fixed_end_interval_fields` | 0e364ea1 | c4 (ii) | GENERAL | L = 2, n = 1, m = 2 | none |
| 11 | R119 | `circle_modes_general_spectrum` | 5e7ce1b8 | c6 (i) | GENERAL: every complete V | V = ℝ; inner hypotheses met by its converse | none |
| 12 | R119 | `circle_profile_zeros` | 093bdc90 | c6 (ii), the still points | GENERAL | θ₀ = 0, n = 3 | none |
| 13 | R119 | `circle_form_pairing` | e4622276 | c6 (iii) | GENERAL | θ₀ = 1, n = m = 1 | none |
| 14 | R119 | `circle_scaling` | 4c740a3b | c6 (iv) | GENERAL: every index, κ, ν, F, ω | ι = Fin 2, ω = (1, 2); third conjunct's hypotheses met | none |
| 15 | R221 | `modal_totals_kept` | 3e0c687f | c1 (i) to (iv) | GENERAL: every index type | J = ℕ, b′ = b·e^{ij}, c = 2 | one proper time for every clock of a body, through DT-5's reading only (GB-4 1d) |
| 16 | R240 | `rate_fixes_no_offset` | 960aac3c | TC-1 | GENERAL | E = ℝ, T = t + x, k = x² | RS (DERIVE-T 14) |
| 17 | R114 | `account_kept_iff_each_moment_balances` | b5519c08 | TC-2 | GENERAL | jumps ±1 at one moment | RS |
| 18 | R232 | `onset_lags_decide` | a67da0f7 | TC-4 (a) to (e) | GENERAL | three sites, m i j = j − i | RS |
| 19 | R256 | `swapped_pairs_not_enough` | b157258d | TC-4 (a′) | GENERAL; three, the least number (the mathematics') | Fin 3 | RS |
| 20 | R120 | `compensation_apart_without_iso` | 6974a19f | DT-3's companion (corr. 27) | GENERAL counterexample (5a); four, the least number (R5L1-16) | Fin 4, V = ℝ, d = 1 | RS |
| 21 | R223 | `moments_agree_where_pairing_reaches` | 18061688 | TC-3's companion | GENERAL | two events of one part, R = ⊤ | RS |
| 22 | R228 | `offsets_free_between_unreached_groups` | 8e61452d | TC-3's companion | GENERAL counterexample (5a) | Bool, R = ⊥, two offsets | RS |
| 23 | R257 | `swapped_pairs_enough_at_most_two_sites` | 83c733a0 | TC-4's companion | GENERAL; at most two (the mathematics') | ι = Bool | RS |
| 24 | R214 | `history_total_kept_iff` | 7563b87a | BARYON C1 converse | GENERAL | n = 2, q = 1 | none (GB-2 3) |
| 25 | R214 | `history_total_kept` | 91e4077b | BARYON C1, the card word for word | GENERAL | Conserved = True, three phase steps | none |
| 26 | R244 | `reach_reciprocity` | ef9014fa | OC-1e | GENERAL: every normed space, every C² M | M = x³ | one shared geometry; an empty region (DERIVE-C2-FDR 12) |
| 27 | R241 | `reach_levelset_continuation` | 95d08870 | OC-1d (i), the stronger form (no closedness of Z) | GENERAL | Z = ∅, κ = 2, ρ⁺ = 1/2, K = 2 | the same |
| 28 | R242 | `reach_levelset_no_interior` | 323099ef | OC-1d (ii), with the totals; `hZc` kept and used | GENERAL | μ = Dirac at 0, Z = ∅ | the same |
| 29 | R233 | D-1 to D-10 | 13 blocks | definitions as frozen; c3 equal to the core's | DEFINITIONS | (no hypotheses; used by the members of 37 to 40, 38, 51) | P4 not touched; D-8 is P2's extension (DERIVE-OPT 12) |
| 30 | R217 | `pure_time_top_strict` | 209fad0d | LEAST-ATTAINED (DERIVE-TICK) | GENERAL | MS (41)'s packet, ω_max = 3, t = π/2 passing | continuum of clock readings; a merged value (DERIVE-TICK 16) |
| 31 | R167 | `internal_readInside` | bbf6b13d | c5-1; `hkill` carried (KILL-CS) | GENERAL | MS (41)'s packet, n = 0, λ = ω² | one C in every dimension (Kaluza–Klein; DERIVE-ISPEED 11) |
| 32 | R225 | `one_direction_phase` (private) | 4c58ce3a | c5-2 | GENERAL | `wcopy_09.lean`: a one-direction packet | the same |
| 33 | R182 | `one_direction_least` | 2c71b7ee | IS-4 (iii) | GENERAL | the one-direction packet | the same |
| 34 | R181 | `one_direction_attained` | 69a635fd | IS-4 (iv) | GENERAL | the same | the same |
| 35 | R189 | `pairing_norm_one_of_phases` | 6c25dbf4 | c5-3 | GENERAL | MS (41)'s packet at (0, 0) | the same |
| 36 | R202 | `sphere_secant_gt` | b58706da | c5-4 | GENERAL | a = 0, b = 1 | the same |
| 37 | R248 | `region_filtered_odds` | 2a6744e9 | OPT-1 | GENERAL | Fin 2, the filter keeps 0 | P1, P2 (DERIVE-OPT 12) |
| 38 | R234 | `action_of_restriction` | 6e42082c | OPT-3's core | GENERAL | Dirac measure, ψ = 1, a Hilbert basis | the same |
| 39 | R247 | `region_odds_agree_iff` | 99a2c28f | OPT-1's second statement | GENERAL | as 37 | the same |
| 40 | R249 | `removed_yet_agree` | 1f86d9e1 | OPT-1's member class | GENERAL member class (5a) | one region, option 1 removed, g = 1/2 | the same |
| 41 | R251 | `step_one_number_iff` | 7ee203dc | SO-MERGE | GENERAL | two observers, φ = (1, 2) | P-INT, GR-MERGE (DERIVE-STEP-OBS 7) |
| 42 | R259 | `granularity_two_form_period` | 48b756a1 | c1 (ii) | GENERAL: every complex E | ℂ², e₀, e₁, Q = 2 | none (GB-4 2c) |
| 43 | R259 | `lineChart_injective` | bf2cdf62 | c1 (ii), the chart one-to-one | GENERAL | θ = θ′ = π/2 | none |
| 44 | R259 | `granularity_two_form_on_leaf` | 521f1702 | c1 (i) | GENERAL: every E, F, chart | F = ℝ, u = e₀, χ = id | none |
| 45 | R259 | `every_line_has_a_chart` | 4d303a89 | c1 | GENERAL | W = ⊤ in ℂ² | none |
| 46 | R272 | `killing_integration_step` | 74382c44 | card output; D any maps (the card's orthonormal derivatives an instance: wider) | GENERAL | Dirac, A = Fin 2, c = 1/2, M = 1 | none (mathematics) |
| 47 | R217 | `least_step_in_closed_family` | 3193bfea | card output | GENERAL: every closed S | MS (41)'s packet, S = {0} × ℝ | the continuum (LeastStep.lean's), through its claim |
| 48 | R262 | `almost_periodic_return` | 5db1f94d | card output | GENERAL: every countable spectrum | MS (41)'s packet, ε = 1/2 | none (mathematics) |
| 49 | R270 | `separated_card_le` | fcf87c14 | card output; no measure in the statement (the proof takes the Haar measure itself) | GENERAL: every finite-dimensional E | E = ℝ, S = {−1, 1} | none (mathematics) |
| 50 | R115 | `bin_of_action` (private) | 5ec26535 | BINS | GENERAL | `wcopy_15.lean`: n = 3, x = 2 | none named on file (N10) |
| 51 | R115 | `fin_part_satisfiable` | 8cf3fdb4 | BINS | GENERAL | Dirac measure, two regions, n = 3 | none named on file |

No statement singles out a place (G4: no hypothesis or conclusion names L). Numbers in statements are the mathematics' own (√2, 2π, 2n, π/(2n), 2·arccos η, 1 + 2R/r, Q/2, 2πQ), least numbers of a counterexample (three and four sites, at most two), or the allowed three coordinates (the packets' `Space`).

## 3. The build record and the pages

**Build.** Section 1, points 1 to 5. No file of the root other than the 16 is new or changed by the writer as far as the hand-back and the timestamps say (I did not audit the root's other files). The 16 modules are imported by no library root file (`Patterns.lean` and the others): a default `lake build` does not build them (N4).

**The pages' names against the Lean's** (for the controller; no page edited). Unqualified names match. Every qualified form a page cites that is not the Lean's:
- `objects-framework` (`OPEN_PROOFS.json`, `objects-framework.html`, `parts\p11_appx.html`): `DeriveT.` for `rate_fixes_no_offset`, `account_kept_iff_each_moment_balances`, `onset_lags_decide`, `swapped_pairs_not_enough`; `CheckDeriveT.` for `compensation_apart_without_iso`, `moments_agree_where_pairing_reaches`, `offsets_free_between_unreached_groups`, `swapped_pairs_enough_at_most_two_sites`. The Lean: `Stage1.ObjectsFramework.…`.
- `geometry-baryon-constraints\OPEN_PROOFS.json`, `hk-gaps.html`, `particle-tau\OPEN_PROOFS.json`: `History.` and `GeneralBatch2.` for `history_total_kept(_iff)`. The Lean: `Stage1.ObjectCollapse.…`.
- `hk-gaps.html`, `space-spin\OPEN_PROOFS.json`: `ObjectGeometry.modal_totals_kept`. The Lean: `CollapseFromObservation.ModalTotalsKept.modal_totals_kept`.
- **A statement difference under one name:** `object-geometry` (`OPEN_PROOFS.json`, `object-geometry.html`, `parts\p08_s5.html`, `parts\p11_appx.html`, "(ii) circle_profiles_any_phase (597)") and `space-charge-coupling\OPEN_PROOFS.json` ("in any complete real inner-product space") cite `circle_profiles_any_phase` as c6 (ii)'s form for every V (GeneralBatch4, line 597). In the root that name is row R119's statement, GeneralBatch3's scalar form; GeneralBatch4's is the private `circle_profiles_any_phase_vector` (N1). The `space-inertia` pages cite the scalar form ("with values in ℝ") and match.
- The ten WRITE names are cited by no page yet.

## 4. The ten WRITE rows against their cards (msg_1463)

- **Pseudo code word for word:** `check_pseudo.py`: each of the 10 docstrings carries its card's numbered steps verbatim and as one block in the card's order (R271 7 steps, twice; R265 7; R273 8; R276 5; R274 8; R272 5; R217 7; R262 6; R270 6). **PASS.**
- **"Instance of" opens every instance:** the two instances, `interval_modes_complete` and `circle_modes_complete`, open "Instance of `FreezeGeoDefs.QuadraticForm.modesComplete_of_parseval` (`Patterns/Geometry/Members.lean`)."; their modules import Mathlib, the general module and the root's general mathematics (`Pilot.MA.*`, `Patterns.Analysis.Spectra`) only; each proof applies the general theorem and discharges its hypotheses (read). **PASS.** `twisted_isMember`'s completeness half is the same instance at σ = true through a private step, and its docstring does not say so: R5L1-15. The IsMember rows pair their own IsSpectral proof with the instance and are not instances themselves.
- **The proofs follow the steps:** section 7 (b).

## 5. Notes (no correction to a statement now)

- **N1. R119's general form for every V is private.** `circle_profiles_any_phase` (frozen R119, GeneralBatch3) is the scalar profiles; its first three clauses are the private `circle_profiles_any_phase_vector` (GeneralBatch4's, every V) at V = ℝ, v = w = 1, and its other four clauses (current, zeros, the 2n zeros, distinctness) are its own. By G2 and G3 the every-V form is the one to hold publicly, under its own name, and `object-geometry` c6 (ii) cites it (section 3). For the next freeze round (project manager): a row for the vector form, or the pages re-pointed. Its docstring sentence "Instance of c6 (ii)" is corrected to say this (R5L1-06).
- **N2. Two frozen rows outside the plan are held as private steps** in `Stage1.ObjectGranularity`, statement hashes equal to FROZEN.json's (checked here): `one_direction_pairing` (row index 157, frozen, `357fcfc6…`) and `tsum_sq_norm_repr` (row index 27, verified, `8441c70c…`). Their `placed` can record this; a later public placement elsewhere would be a second holder.
- **N3. R212's `DraftCopy` holds a definition a frozen definition rests on.** `Geometry.place` (c5, frozen) is `centre ν (G.density e)` with `DraftCopy.WhereWhenWhat.centre` (line 708). A later re-freeze that drops the `DraftCopy` theorems (section 7 (c)) must keep `centre` or re-point `place`; WITHIN-OWN's `centre ν u ψ ρ` (row index 91, frozen, not placed) at u ≡ 1, ψ = id is the same function, so the root will hold two `centre` definitions once that row is placed.
- **N4. The new modules are in no library root file.** As with LEAN-WRITER-2's `Patterns.Round2.*`. For the project manager when the edition is cut: one `import` line each.
- **N5. `freeze_hash.py` reads a header line that starts with the word "lemma" as a declaration** (`LeastStepClosed.lean` line 13, "lemma `pairing_continuous` is …"; its "statement" runs into the code). No frozen row is affected (every row is found by its own name, once); a check that compares a file's hashes before and after an edit sees this phantom change (my `apply_check.py` leaves names with a backtick out, and says so). For the tools.
- **N6. KILL-CS reaches `internal_readInside` only by hand.** R272 proves the integrated bound; card R272 step 4 (the S³ instance) and step 5's `killing_bound` (from the bound to `hkill`) are in no root file, so `hkill` stays a hypothesis of R167 whose discharge from R272 is not in Lean here. R167's docstring still calls KILL-CS a GAP in Lean (R5L1-09).
- **N7. Not written, as the plan and the hand-back say:** R270's instance `grain_number_bound` (N_a has no Lean definition); R217's second instance (`least_step_attained`, a scratch statement).
- **N8. FreezeGeoDefs' own header** says it was compiled with `lake -d … env lean` and "No `lake build`"; it is now built in the root. Frozen text: changes only at a re-freeze.
- **N9. Warnings** (section 1, point 4) change no statement: the elaborated signatures of the WRITE rows carry no section variable (`#check` in `Witness5L1.lean`).
- **N10. BINS (R115) has no derivation or premise field on file** (FROZEN.json rows 296, 297: `premises` and `derivation` empty). Mathematics; I name no premise of established physics for it; for the freeze controller, the two fields.

## 6. Corrections (for the next writer; all COMMENT ONLY)

The program, with exact old and new text: `TR\reviews\REV-LEAN-5L-1_work\corrections.json` (16 corrections, 18 replacements; source `corrections_src.py`). Checked by `apply_check.py` on scratch copies (never the root): every old text found exactly once, all 18 applied, **no statement hash changed** in any of the 11 files (`sha256_full` and v1 of every theorem; R233's 13 blocks and joined hash equal after R5L1-10); the corrected copies compiled with `lake env lean` in the root: **11 of 11 exit 0, 0 errors** (19:37 PST; R5L1-13's file again at 19:39 after a wording change; `compile_corrected_summary.txt`).

- **R5L1-01** ObjectsFramework, module header: rule 8, RS (the relativity of simultaneity), where it holds (TC-1) and where it stops holding (TC-2 on ISO and EXIST-T; TC-4's observations), in DERIVE-T section 14's words.
- **R5L1-02** ObjectCollapse, module header: rule 8: the history totals touch none (CHECK-DRAFT-GENERAL-BATCH-2); the reach touches one geometry shared by every observer (not rested on) and an empty region outside a body (stops holding on the real-analytic hypothesis), in DERIVE-C2-FDR section 12's words.
- **R5L1-03** ObjectCollapse, R242: the header line "statement and proof copied unchanged" → "statement copied unchanged, proof copied with the one change named at the end of this paragraph"; the stale "(`CheckC2Fdr.lean`, carried in above; checked equal below)" → "(`CheckC2Fdr.lean`, beside the proof on file; not carried into this module)".
- **R5L1-04** ObjectCollapse, R241: the header line names the source's own name, `reach_levelset_continuation_full`.
- **R5L1-05** ObjectGeometry, `circle_form_pairing`: the header line as R5L1-03; "the first and second clauses of `circle_profiles_any_phase`" → "… of `circle_profiles_any_phase_vector`, GeneralBatch4's vector form, a private step here; the row `circle_profiles_any_phase` above is GeneralBatch3's form at V = ℝ".
- **R5L1-06** ObjectGeometry, `circle_profiles_any_phase`: one sentence after "Instance of c6 (ii)": its every-V form is the private vector step; clauses 1 to 3 are it at V = ℝ, v = w = 1; clauses 4 to 7 are its own; so it is placed as a row, not as an instance.
- **R5L1-07** ModalTotalsKept, docstring: rule 8, one proper time read the same by every clock of a body, touched through DT-5's reading only (CHECK-DRAFT-GENERAL-BATCH-4 section 1d).
- **R5L1-08** ObjectGranularity, module header: rule 8 for its four groups: the tick (DERIVE-TICK 16: the continuum of a clock's readings; a value merged across observers), the internal speed (DERIVE-ISPEED 11: one C in every dimension, the Kaluza–Klein premise, not general relativity's), the odds (DERIVE-OPT 12: P1, P2), the merged step (DERIVE-STEP-OBS 7: P-INT, GR-MERGE).
- **R5L1-09** ObjectGranularity, R167: "GAP: KILL-CS in Lean; its integration step by hand" → its integration step is now `MinimumScale.Killing.killing_integration_step` (R272, this batch); `killing_bound` (card R272 step 5) is in a scratch file, not in this root.
- **R5L1-10** DefinedOptionsD, module header: rule 8 (DERIVE-OPT 12): P4 not touched (no clock rate read); D-8 reads a place on each observer's own measure, where P2 would read one metric.
- **R5L1-11** LeastStepClosed, module header: rule 8: the claim it carries bears on `LeastStep.lean`'s premise (the continuum); the statement is mathematics.
- **R5L1-12** Killing, module header: card step 3's calls replaced (`integral_mono_of_nonneg`, because the left side's integrability is not a hypothesis; `integral_const_mul`).
- **R5L1-13** Return, module header: card step 3's call replaced (F from the HasSum of the shares w_j = μ{j}·share_j, in place of `NNReal.tendsto_tsum_compl_atTop_zero`).
- **R5L1-14** MembersInterval, module header: card R271 steps 4 and 5 name `Pilot.MA.AuxP.sine_parseval` and `cosine_parseval`; the theorems at the lines the card gives are `Pilot.Proof.MA.…`, which the proof calls.
- **R5L1-15** MembersCircle, `twisted_isMember`: its completeness half is an instance of `modesComplete_of_parseval` at σ = true, through the private `circle_modesComplete` that R265's instance uses at σ = false.
- **R5L1-16** ObjectsFramework, R120: why four sites (the number test): for d ≠ 0 each of the two moments must hold at least two jumps that add to zero.

**Corrections that would weaken a statement: none.**

## 7. The points to settle

**(a) The writer's two proof changes: both right; the statements are proved at their frozen strength.**
- **R242 leaves `hZc` out of its call of R241.** The frozen R241 is CHECK-FREEZE-ROUND3-A's stronger form, `interior Z = ∅` alone; it takes no `IsClosed Z`, so the call cannot pass one. R242's own statement keeps `hZc` exactly as frozen and still uses it (the set `interior {f⁻ = c f⁺} ∩ Zᶜ` is open, as `hScale` asks, because Z is closed). The rest of the proof is the proof on file character for character (`compare_bodies.json`: one line differs, by that argument). Nothing weakened. Its docstring says "statement and proof copied unchanged" and then names the change, and it keeps a sentence about the source file's layout ("carried in above; checked equal below") that is false in this module: R5L1-03. R241 itself is the check's `reach_levelset_continuation_full`, identical but for its name (R5L1-04 names it).
- **`circle_form_pairing` calls the renamed private step.** Two drafts hold a `circle_profiles_any_phase`; the frozen R119 hashes GeneralBatch3's (scalar profiles), and the writer placed that one under the name. GeneralBatch4's (the vector form at any phase, every V), which `circle_form_pairing`'s proof calls, is placed as `private circle_profiles_any_phase_vector`, statement and proof identical to GeneralBatch4's but for the name (checked). The call is the one changed line. Right, and nothing weakened; but the docstring's last sentence still points at `circle_profiles_any_phase` (now the scalar row): R5L1-05. The pages' side of the same name is section 3; the freeze side is N1.

**(b) Every step a WRITE proof skipped or replaced** (the hand-back's section 4, each checked against the proof; three it does not report are marked NEW). None is a weakening: each statement is the frozen text, proved at its frozen strength. For the gate's card updates (PRE_PROOF_GATE: "the card is updated"):
- R272: step 1 (include the class's definitions) not needed: the module imports Mathlib only and the statement takes D as data (checked). Steps 4 (the S³ instance) and 5 (the use by `internal_readInside`) are not steps of this proof, and neither is in the root (N6). NEW: step 3's named calls `integral_mono` and `integral_mul_left` are `integral_mono_of_nonneg` and `integral_const_mul` (R5L1-12).
- R217: steps 1 to 6 followed (read); step 7's first instance is an `example` in the module (S = univ); its second (`least_step_attained`) not written (N7).
- R262: steps 2, 4 followed (`integral_countable`, `Real.exists_pi_nat_abs_mul_sub_lt`); step 5 through `Packet.chord_bound`; step 6 on ‖∫ share·(1 − phasor)‖ ≤ ∫ share·‖1 − phasor‖ (both said in the header). NEW: step 3's `NNReal.tendsto_tsum_compl_atTop_zero` is replaced by the HasSum of the shares (R5L1-13).
- R270: steps 1 to 5 followed; step 4 `Measure.addHaar_ball_of_pos`, so step 5's case d = 0 needs nothing apart (said); step 6, the instance, not written (N7).
- R271 (GEN-PARSEVAL and the interval): steps 2, 3 are `modesComplete_of_parseval` (read); step 5's integration by parts is not used in (b), whose hypothesis is in the derivative's own coefficients (said; the same integration by parts is R274's `eigen`). NEW: steps 4 and 5 name `Pilot.MA.AuxP.sine_parseval` / `cosine_parseval`; the theorems at `ProofsParseval.lean:127` and `:219` are `Pilot.Proof.MA.sine_parseval` / `cosine_parseval` (namespace `Pilot.Proof.MA`; `Pilot.MA.AuxP` ends at line 120), and the proof calls those (R5L1-14). The card's names are wrong, not the proof.
- R274: step 5 `sine_orthogonality` alone; step 6's `dirichlet_spectrum_interval_goal_closed` not needed, the frozen `IsSpectral.eigen` being the weak form (said; read at the calls).
- R265: step 3 through `Pilot.MA.Shared.parseval_cont` (Mathlib's `hasSum_sq_fourierCoeffOn`) and `HasSum.nat_add_neg` in place of `parseval_transfer`; step 4's `fourierCoeffOn_of_hasDerivAt` not needed (said; read at the calls).
- R273: steps 5, 6's `profile_normalization`, `profiles_orthogonal`, `periodic_spectrum` not used; the pairings proved here (`T_pair`), `eigen` by `circle_ibp` (said).
- R276: step 3 multiplies by e^{−iθ/2} where the card writes e^{iθ/2} (`HasSum.nat_add_neg_add_one`; the coefficients are those against e^{∓i(n+½)θ} either way); step 4 not needed; `twisted_spectrum`, `twisted_reconstruction` and step 1's include of `Patterns/Analysis/Colour.lean` not used (said, the include implicitly).

**(c) R212's byte copy and its public draft theorems.** The project manager's decision stands (editing the file would break R212's hash). The file declares 7 public theorems that no row freezes, all compiled here on the three standard axioms (so none is false as written):

| Theorem (`FreezeGeoDefs.…`) | What it is | Twin of a frozen statement? |
|---|---|---|
| `DraftCopy.WhereWhenWhat.share_centre_eq_whole_centre` | WWW c1: shares proportional to the density have its centre; for ρ ≥ 0 of positive total and finite first moment | conjunct (i): a **weaker twin** of frozen R116 `centre_smul` (row index 298: every c ≠ 0, every ρ, no hypothesis), in mathematics, at u ≡ 1, ψ = id; in Lean R116 is on WITHIN-OWN's `centre ν u ψ ρ`, a different constant, so this is not its Lean instance. Conjuncts (ii), (iii): no frozen twin |
| `DraftCopy.WhereWhenWhat.two_bump_centre` | instance of the above (one share, c·(p + q)) | the same weaker twin of R116 |
| `DraftCopy.WhereWhenWhat.independent_centres` | negative control: two Dirac measures at any two distinct places have different centres and are not multiples | none |
| `DraftCopy.WhereWhenWhat.overlap_factorizes` | WWW c2, FACTOR as `hA`, `hB` | **identical text to R238's proposed statement** (`sha256_full` 9165597d…, the hash CHECK-FREEZE-5 recomputed for R238), which is NOT frozen (DO NOT FREEZE: to be restated as PairingData's FACTOR instance, CHECK-FREEZE-5 section 7, which finds no defect in the text). Neither weaker nor stronger: the same text, unfrozen |
| `DraftCopy.WhereWhenWhat.overlap_one_profile` | instance of `overlap_factorizes` (one profile of unit norm) | none |
| `DraftCopy.WhereWhenWhat.real_overlap` | its real part | none |
| `WhereWhenWhat.decay_complete_iff` | the instance check of C5 (`Decay.Complete` is `Whole` at `ofDecay`) | none |

The file also carries the definitions `decayEquiv`, `toDecay`, `ofDecay` (part of the row's definitions), 13 `example`s (K1 to K13 and check 6), 15 `#print axioms` lines, two `set_option synthInstance.checkSynthOrder false in`, and two message numbers in docstrings (msg_1198, msg_1070). **Nothing in the root cites any of them as frozen or as proved by the batch:** a search of every file of the root (`.lake` excluded) finds the seven names only in `FreezeGeoDefs.lean` itself (its header and its examples K5 to K8); `rows.json` and the hand-back place R212 as "the whole file (byte copy)" and say these theorems are not part of the row (FROZEN.json's `notes` says the same). For the project manager: a later re-freeze that drops them must keep `DraftCopy.WhereWhenWhat.centre`, which the frozen `Geometry.place` uses (N3).

## 8. Premises, laws, rule 8, and the unfounded objections

- **Premises and laws:** the statements are mathematics on their classes; their physical premises enter as named hypotheses with their sources' labels (e.g. R241, R242: K-X.13 NOT FIXED, A5 UNTRACED, SCALE, law (T); R167: `hkill`; R214: A3 item 5, its per-roll reading UNTRACED). I added no premise and relabelled nothing. Unreviewed laws or imports this review rests on: **none**.
- **Rule 8:** the premise each statement touches is in section 2's last column, as each derivation or source check names it; the docstrings will carry it after R5L1-01, 02, 07, 08, 10, 11. No statement places a causal boundary where a clock rate reaches zero; none carries one number for the amount of energy between observers; none uses Einstein's first approximation; agreement with general relativity is cited as a result nowhere.
- **Known false** (`PHYSICS_KNOWN_FALSE.md`): not opened; no statement here sets out to prove an entry as far as the derivations' rule-8 sections show.
- **Unfounded objections** (the standing addition of 6 December, 00:13; written here from the statements' own premises, each with where it is answered):
  1. "R241 is weaker: it drops `IsClosed Z`." It is stronger (fewer hypotheses): CHECK-FREEZE-ROUND3-A section 4; section 7 (a).
  2. "`modesComplete_of_parseval` assumes what it proves (hypothesis (a) is `ModesComplete.l2`)." By design (card R271 step 2): the content is (b) ⟹ the energy Parseval; every instance discharges (a) by a Parseval theorem (`sine_parseval`, `parseval_cont`).
  3. "IsMember is shown on the C¹ core only." The frozen `IsMember` is on the admitted set the frozen definitions give; 'every finite-energy datum' is the row's part (b), a named GAP (card step 7), not part of any statement.
  4. "`circle_scaling` shows the theory has no least action." It shows the circle Form alone has none (the positive actions are exactly (0, ∞)); the floor is Granularity's (A6, registry 3.1), which no statement here contradicts.
  5. "Three sites and four sites fail the number test." Least numbers the mathematics produces, in general counterexamples over every index type and every group (PROOF_GATE 5a); R5L1-16 says why four.
  6. "`step_one_number_iff` only agrees with general relativity's interval." Agreement is never a result; the statement says exactly where one number holds, and DERIVE-STEP-OBS section 7 says where P-INT stops holding as the carrier of the least step.
  7. "The reach rests on an idealization (real-analytic shares)." It is a named hypothesis with its label in the statement; the result is conditional on it and says so.
  8. "`internal_readInside` never uses C, against relativity." One C in internal dimensions is the Kaluza–Klein premise (IMPORT), not general relativity's (DERIVE-ISPEED section 11); the burden is on that premise.
  9. "`pure_time_top_strict` contradicts the continuum of time." That continuum is the premise it touches; the burden is on the premise (DERIVE-TICK section 16).
  10. "The public draft theorems in FreezeGeoDefs are unchecked." They compile on the three axioms here; `overlap_factorizes` is R238's text exactly; none is cited as frozen (section 7 (c)).

## 9. Files

- Report `TR\reviews\REV-LEAN-5L-1.md` (this file) and `TR\reviews\REV-LEAN-5L-1.json` (per statement: verdict, corrections, frozen and recomputed hash, proof against source, member, axioms, gate, rule 8).
- `TR\reviews\REV-LEAN-5L-1_work\`: `corrections.json` (+ `corrections_src.py`, `apply_check.py`, `apply_check_out.json`, `compile_corrected.sh`, `compile_corrected_summary.txt`), `recompute.py` (+ `recompute_out.json`), `make_copies.py`, `compile_copies.sh` (+ `compile_copies_summary.txt`), `check_axioms.py`, `compare_bodies.py` (+ `.json`), `compare_c3.py`, `check_pseudo.py` (+ `_out.json`), `page_names.py`, `page_names_check.py` (+ `.json`), `show_rows.py`, `compose_json.py`, `Witness5L1.lean` (+ `witness_log.txt`), `witness_private_09.txt`, `witness_private_15.txt`.
- Scratch `LEAN\patterns_codex2\rev_5l_1\`: the copies with axioms lines (`copy_*.lean`, `log_copy_*.txt`), `decls.json`, `axioms_result.json`, `page_names.json`, `wcopy_09.lean`, `wcopy_15.lean` and their logs, `corrected\` (the corrected copies and their logs).

Tokens: about 260,000 (estimated from the session; the harness's own figure is not visible to me).
