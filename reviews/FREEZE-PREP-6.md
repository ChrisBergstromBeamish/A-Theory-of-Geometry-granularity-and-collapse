# FREEZE-PREP-6: the proposed freeze of stage 2 of the proof batch, the restatements and the next-freeze items, for the project manager's decision

**State:** DONE, Sunday 6 December 2026, 20:17 to 20:44 PST (by `date`), on the 2026 Laptop. Model opus. THEORY_COMMON read, with its read-first list (PREMISE_RULE, PROOF_GATE, the Iron Man protocol, WORDS and the Words of COMMON_RULES, the article template); GR_PROMPT.md read (R263's matrix is the rulers' bridge factor in the gr root); PHYSICS_RULES.md (rules 7 to 14, handed at the start) and PROOF_GATE.md whole; `specs\PRE_PROOF_GATE.md` whole. NEXT: the independent check (CHECK-FREEZE-6) of the 9 new texts in `plan\FROZEN_PROPOSED_ROUND6.json`, then the project manager's merge. Model followed: FREEZE-PREP-5 (method, row form), CHECK-FREEZE-5 (what it corrected: no `ContDiff ℝ ⊤`; unused hypotheses named; the two DO NOT FREEZE rows), FREEZE-MERGE-5's hand-back (row fields, the plan's order). **Nothing edited** outside my two folders: `plan\FROZEN.json`, every card, every derivation, every SPEC, the register and every Lean root file are unchanged. No `lake build`; nothing written in `LEAN\patterns\` or `LEAN\gemini\`; each scratch run waited until no other `lean.exe` or `lake.exe` ran (a writer was building in the patterns root: my runs waited for it four times); no sub-agents; no Codex; nothing pushed; no Downloads folder; no recursive search from the home folder or a drive root; Python as `python -I -B -X utf8`. Read: about 450 kB (the brief's files, the gate reports, the five cards of stage 2, the draft definitions named, by headings and by script where large).

## 0. In brief

- **15 rows proposed** in `plan\FROZEN_PROPOSED_ROUND6.json` (FROZEN.json's row form, as round 5; a copy is `reviews\FREEZE-PREP-6_work\rows.json`): **9 new texts** (4 WRITE, 1 definitions row, 4 PLACE of statements proved in scratch) and **6 FROZEN rows** whose placement or root is set (2 public placements, 4 roots decided). By root: ROOT-L 13 (WRITE 4, PLACE 9), ROOT-G 2 (PLACE 2).
- **Stage 2 written: 2 of its 5 GO rows not yet frozen.** `uniform_turning_receiver` (R523, M) in its card's class (every countable family of modes, an open interval of time), and `channel_filling` (R555, S) for every D and every lattice of rank D. **Left out: R267, R501, R589** (each needs a definition or a mathematical form of an observation decided by its derivation first), **9 M and 4 S rows on HOLD, R866** (not written, as the gate says), **R279 and R644** (size L: stage 3). Every other M and S row of list B was frozen in round 5 (section 2).
- **The gate's REWRITE rows R271, R630, R631, R732, R735 are already frozen** in the gate's forms (round 5; FROZEN row indices 335, 336, 356, 357, 375, 354, 353): no new row. **R754 re-gated: HOLD** (T1 first), not proposed.
- **R220 and R238 restated** so that each meets CHECK-FREEZE-5 section 7: R220 on c2's class with φ̇ in the L² closure of the admitted profiles (as strong as the proved text); R238 as PairingData's FACTOR instance, with the OV-DEF definitions as a row of their own, keeping the proved text whole. R238's restated text is **proved** in scratch.
- **Next-freeze notes:** four rows proved in scratch (`joinedRods_toMatrix` public, `joinedRods_heldMetric` without `hn`, `hΓ`, `zero_interval_passing_flat`, `separate_readings_match` without `[Fintype K]`) and two public placements (`share_split_identity`, `read_step_motion`, hashes unchanged).
- **Roots decided:** R213 ×3 and R226 in ROOT-L (section 8). R266, R281 to ROOT-G when written; R574 is already there.
- **Every new text elaborates** (section 4): 6 scratch files, exit 0, 0 errors; 5 texts proved there, 4 with `sorry`.

## 1. The files

- `plan\FROZEN_PROPOSED_ROUND6.json`: the 15 rows under a `_how_to_read`. Each row has `name`, `kind` (PLACE or WRITE), `proposal` (which item of the brief), `register_row`, `statement`, `sha256` (v1) and `sha256_full`, `root`, `module`, `module_path`, `card`, `card_file`, `doc`, `cited_by`, `state`, `kept_from_FROZEN_json`, `file_frozen`, `parse_check`, `general_or_specific`, `gate`, and where they apply `definitions` (each block's text and hash), `context` (the `variable` and `open` lines the writer copies), `replaces_row_index` with `old_row_fate`, `frozen_row_index` (0-based, the reviews' "row index") and `frozen_row_1_based`, `proved_already`, `root_reason`, `fixed_in_this_freeze`, `told_rule9`.
- `reviews\FREEZE-PREP-6_work\`: `step1_candidates.py` (list B's WRITE rows with size, gate verdict and stage-1 membership: `candidates.json`); `step2_rows.py` (the rows; hashes by `tools\freeze_hash.py`'s own functions, imported by path; `--write` writes the proposal, `rows.json`, `checks.json`); `not_proposed.json` (every row left out, with its reason, and R754's eight checks); `cards\R220_modal_energy_sum.md` and `cards\R238_overlap_factorizes.md` (draft cards for the two restated texts: name, root and file, inputs labelled, output, anchor, pseudo code, Mathlib lemmas, test case, gate; to move into `proof_cards\` on the project manager's word, since no card is edited here).
- Scratch, `LEAN\patterns_codex2\freeze_prep_6\`: `FP6_R523.lean`, `FP6_R555.lean`, `FP6_ModalEnergy.lean`, `FP6_Overlap.lean`, `FP6_CMS.lean`, `FP6_Gemini.lean` with their `.log` files; `assemble_r523.py` and `assemble_overlap.py` (byte copies of the draft definitions and of the OV-DEF block, then a tail from `src\`); `run_one.sh` (waits for no lean/lake, then `lake -d <root> env lean <file>`). The gr root's file was compiled from this folder with `lake -d LEAN/gemini`, so nothing was written in the gr root.

## 2. Stage 2: the scope and what is proposed

Stage 2 of `reviews\PROOF_BATCH_PLAN.md` is the 22 M rows of list B and the S rows not in stage 1's plan. `step1_candidates.py` reads `MIN-CHAIN-BATCH-B.json`'s 65 WRITE rows (M 22, S 28, L 15) against the gate (W1, W2) and `plan\STAGE1_WRITING_PLAN.json`.

| Size | In stage 1 (frozen round 5) | GO, not yet frozen | HOLD | REWRITE not written |
|---|---|---|---|---|
| M (22) | 11: R262, R268, R270, R271, R469, R473, R494, R516, R525, R552, R732 | **R523 (proposed)**, R501 (left out) | 9: R281, R282, R286, R488, R554, R585, R592, R723, R807 | 0 |
| S (28) | 20: R265, R273, R274, R276, R284, R428, R440, R447, R474, R492, R493, R495, R496, R497, R517, R630, R631, R735, R773, R815 | **R555 (proposed)**, R267, R589 (left out) | 4: R524, R526, R581, R771 | R866 |

**The two written:**

| Row | Statement | Root, module | Card | sha256_full (v1 if it differs) | Class | Gate |
|---|---|---|---|---|---|---|
| R523 | `uniform_turning_receiver` | ROOT-L, `Patterns/Stage1/SpaceChargeCoupling.lean` (new, namespace SpaceChargeCoupling) | `proof_cards\R523_uniform_turning_receiver.md` | `1c4fe8ab56e98c23…` | GENERAL: every countable family of modes, every C¹ Ω(z, λ), every C¹ setting, every open preconnected interval I of time and t₀ ∈ I | W2: GO (POSSIBLE) |
| R555 | `channel_filling` | ROOT-L, `Patterns/Stage1/AttrExclusion.lean` (placed module) | `proof_cards\R555_channel_filling.md` | `05268f5eee049628…` (v1 `51de7011f01238c6…`, a depth-0 `let`) | GENERAL: every number D of distance coordinates, every infinite discrete subgroup K of wave vectors (the dual of every lattice of rank D ≥ 1 is one; lower ranks too), every 2j + 1, N, ω₀, C, s, L > 0 | W2: GO (POSSIBLE) |

What each fixes, as its card or CHECK-FREEZE-5 left to the freeze (told, rule 9):
- **R523.** The card's "summable families (to be fixed in the freeze)": J_Q is the sum over the modes, `JQ X₁ X₂ P₁ P₂ t = ∑' m, circulation …` (a definition frozen with the row; the draft's finite `JQ` is its instance by `tsum_fintype`, an `example` in the scratch file), and the class asks `Summable` of the circulations and of the modes' energies at t₀ (`hJsum`, `hHsum`). The proof does not need either for truth (each J_m and H_m is constant on I, so `tsum_congr` carries both sums); they make the class the states of finite J_Q and finite energy. STRONGER available: drop them (then an infinite sum is Lean's 0). The rotation clause takes the data at t₀ and the free solution at t − t₀, with Φ(t) = ∫_{t₀}^t Ω. (iv) adds Ḣ_E = 0 to U = 0 and F_z = 0 (the card's "no response to any setting"; every λ is quantified). The eight draft definitions (`modeH`, `receiverH`, `freeX`, `freeP`, `dz`, `dl`, `U`, `Fz`) are byte copies of `GeneralBatch4.lean` (checked: SAME TEXT); the draft's `uniform_turning_receiver` (finite, every time) is the instance ι finite, I = ℝ, t₀ = 0.
- **R555.** The configuration set CHECK-FREEZE-5 asked for: distinct-slot configurations are the embeddings `Fin N ↪ K × Fin (2j + 1)` (the draft's own form, ℤ replaced by K), E− is the `sInf` of their energies, and the slots are read in any enumeration whose wave vectors' lengths never decrease: one exists (conjunct 2), and conjuncts 3 hold for every such enumeration, so ties in |κ| need no choice. The draft's filling lemma for every monotone spectrum is kept as conjunct 1 (so the draft's D = 1 form is an instance and nothing it shows is lost). `latticeFrequency ω₀ C κ L = √(ω₀² + C²(2π‖κ‖/L)²)` is a definition frozen with the row. The name is the card's (`channel_filling`); the draft's D = 1 theorem is in the draft only, so no name is declared twice.

**Left out (each in `not_proposed.json`):**
- **R267 E4-STRUCT (S, GO):** targets (ii) the dependence on the charges, (iii) the inverse square beyond the spread at laboratory separations and (v) α fixing an unfixed coefficient are observations in words; their mathematical form (how each observation constrains a candidate) is SPEC force-electrostatic-overlap E-4's, which W1 found out of date. Choosing it here would be the freeze writing the derivation.
- **R501 INERTIA-ADMITTED (M, GO for (i) to (iii)):** K_I's energy over modal data and TRIP-DOMAIN's D-SPACE reading must be Lean definitions first (which domain is physical is not yet understood, R053); (iv) is HOLD (T1, a3).
- **R589 joint_turn_axial_balance (S, GO):** the bracket algebra with the motion dF/dt = {F, H}, and IS-JM, need their Lean forms first (AttrHandedness's `bracket` is a matrix commutator). A form is sketched in section 7 for the next round.
- **HOLD (13):** M: R281, R282, R286, R488, R554, R585, R592, R723, R807; S: R524, R526, R581, R771 (what each waits on: `not_proposed.json`, as W1 and W2 say). R524, R526 and R585 have clauses their SPECs mark ready ("Freeze: (i) to (iii) yes" and the like), but the rows' verdict is HOLD and the brief takes GO rows only.
- **R866 (S, REWRITE):** not written, as the gate says.
- **R279, R644 (L, GO):** stage 3. R644 needs only its writing (CHECK-FREEZE-5 section 8).
- Cards on file from other runs (COP04 to COP07, FD1, FD2, R031, R081 ×3, R082, R661 ×2, R675) are not list B and not gated by W1 or W2: not read for this round.

## 3. All 15 rows

| # | Row | Statement | Kind | Item | Root, module | sha256_full | State in the proposal |
|---|---|---|---|---|---|---|---|
| 1 | R523 | `uniform_turning_receiver` | WRITE | stage 2 | ROOT-L, `Patterns/Stage1/SpaceChargeCoupling.lean` (new) | `1c4fe8ab…` | proposed (sorry) |
| 2 | R555 | `channel_filling` | WRITE | stage 2 | ROOT-L, `Patterns/Stage1/AttrExclusion.lean` | `05268f5e…` | proposed (sorry) |
| 3 | R220 | `modal_energy_sum` | WRITE | restated | ROOT-L, `Patterns/Stage1/ObjectGeometry.lean` | `da5fd20d…` | proposed (sorry) |
| 4 | R238 | OV-DEF (`PairingData`, `density`, `onRegion`, `pairing`) | PLACE (definitions) | restated (its definitions) | ROOT-L, `Patterns/Stage1/GeometryWhereWhenWhat.lean` | `3c58697d…` (joined blocks) | proposed (byte copy, compiles) |
| 5 | R238 | `overlap_factorizes` (with `factorData`) | WRITE | restated | ROOT-L, the same module, after OV-DEF | `803fc556…` | proposed (PROVED in scratch) |
| 6 | R263 | `joinedRods_toMatrix` | PLACE | next freeze (REV-LEAN-5G N2) | ROOT-G, `Proofs/General/ScaleRods.lean` (public where it stands) | `aa8a463b…` | proposed (PROVED) |
| 7 | R263 | `joinedRods_heldMetric` (no `hn`, `hΓ`) | PLACE | next freeze (N1), replaces row index 374 | ROOT-G, the same | `5dcec178…` | proposed (PROVED) |
| 8 | R210 | `zero_interval_passing_flat` | PLACE | next freeze (REV-LEAN-5L-2 N1) | ROOT-L, `Patterns/Stage1/CollapseMinimumStep.lean` | `a62bede4…` | proposed (PROVED) |
| 9 | R652 | `separate_readings_match` (no `[Fintype K]`) | PLACE | next freeze (N2), replaces row index 326 | ROOT-L, `Patterns/Finite/SeparateReadings.lean` | `144acc11…` | proposed (PROVED) |
| 10 | R376 | `share_split_identity` | PLACE | item (a): public where it stands | ROOT-L, CMS line 1349 | `9b4a0590…` (row index 134's) | frozen (kept) |
| 11 | R192 | `read_step_motion` | PLACE | item (a): public where it stands | ROOT-L, CMS line 1191 | `9b5f6041…` (row index 123's) | frozen (kept) |
| 12 | R213 | `d_le_dist` | PLACE | root decided | ROOT-L, `Patterns/Stage1/GranularityTheGrainChains.lean` (new) | `129bd10a…` (row index 306's) | frozen (kept) |
| 13 | R213 | `distinguishable_times` | PLACE | root decided | ROOT-L, the same | `22f8d592…` (row index 304's) | frozen (kept) |
| 14 | R213 | `distinguishable_placements` | PLACE | root decided | ROOT-L, the same, after `d_le_dist` | `274fe1b3…` (row index 305's) | frozen (kept) |
| 15 | R226 | `odds_join_iff_filtered` | PLACE | root decided | ROOT-L, `Patterns/Stage1/WfBornRule.lean` | `58fbb5f8…` (row index 313's) | frozen (kept) |

Every new row is GENERAL in the proof gate's sense (G3, G4): no hypothesis fixes one case, no place is singled out, and the only numbers are those the mathematics produces (2π, the pair (φ, φ̇) of `Fin 2` in R220's amplitude) or the allowed one-time-and-three-distance case (`Fin 3` in `joinedRods_heldMetric`, whose every-dimension form is row 6). The hashes: `sha256_full` and v1 by `freeze_hash.py`'s functions in `step2_rows.py`, and again by `tools\freeze_hash.py` run as a program on each scratch file (`--json` and `--v1`): equal for all 9 new texts. Each definition block's hash is in its row; each copied block is checked SAME TEXT against its source (`checks.json`: 8 draft definitions of R523, 4 OV-DEF blocks).

## 4. Elaboration (scratch only)

| File | Root (`lake -d`) | What | Run (PST) | Exit | Errors | `sorry` | Axioms printed |
|---|---|---|---|---|---|---|---|
| `FP6_R523.lean` | patterns | the 8 draft definitions (byte copies), `JQ` (countable), R523 | 20:33:43 | 0 | 0 | 1 | — |
| `FP6_R555.lean` | patterns_codex2 (Mathlib only) | `latticeFrequency`, R555; check that ℤ ⊂ ℝ is an infinite discrete subgroup (proved) | 20:36:02 | 0 | 0 | 1 | — |
| `FP6_ModalEnergy.lean` | patterns (imports `Patterns.Stage1.FreezeGeoDefs`) | R220 restated; the admitted φ̇ meets `hclose` (proved) | 20:31:03 | 0 | 0 | 1 | — |
| `FP6_Overlap.lean` | patterns_codex2 (Mathlib only) | OV-DEF block (byte copy of DeriveOverlap.lean, sha256 `de0e4076…`, after Fix 32), `factorData`, R238 restated, **proved** | 20:30:33 | 0 | 0 | 0 | propext, Classical.choice, Quot.sound |
| `FP6_CMS.lean` | patterns | `zero_interval_passing_flat` (R210 is its instance: an `example`, proved) and `separate_readings_match` without the instance (the frozen text follows: an `example`, proved), both **proved** | 20:30:56 | 0 | 0 | 0 | the same three, each |
| `FP6_Gemini.lean` | gemini (file in this folder) | `joinedRods_toMatrix` and `joinedRods_heldMetric` without `hn`, `hΓ`, both **proved** | 20:24:47 | 0 | 0 | 0 | the same three, each |

`FP6_R555.lean` was run twice: the first run (20:33:25) had the working name `channel_filling_lattice`; it was renamed to the card's name and re-run (the table's run). No `ContDiff ℝ ⊤` stands in any text (the round-5 correction; scanned: 0). The placed CMS file's private texts of rows 10 and 11, read after the keyword `private`, recompute both hashes equal to their FROZEN rows.

## 5. The restatements of R220 and R238 (why CHECK-FREEZE-5 did not freeze them, and how each now meets it)

**Why not frozen.** CHECK-FREEZE-5 section 7 (and the brief to it): the gate (PRE-PROOF-GATE-P, check C) asked each to be restated before its freeze, and no restated text was on file; the texts as proved had no defect.

**R220 `modal_energy_sum`** (sha256_full `da5fd20da7fd877268f2bf8ec03ee45e93e6493c9e5a41ff7e31c367062bd379`; card `reviews\FREEZE-PREP-6_work\cards\R220_modal_energy_sum.md`). CHECK-FREEZE-5 asked four things; each, met:
1. On c2's class: `Q : QuadraticForm 𝕜 K V` with `hQ : Q.IsMember`; 𝖪, d, r are `Q.coeff`, `Q.speed`, `Q.size`; λ_j, x_j, ω_j are `Q.eig j`, `Q.coord j`, `Q.omega j`; (i) E = Σ E_j on `Q.energy` and (ii) the b_j clauses.
2. φ̇'s domain, settled and told: φ̇ is any L² profile in the L² closure of the admitted profiles (`hφdot`, `hclose`). Under IsMember that closure is the closure of the modes' span, which is the proved text's H, so the restatement is **not narrower** in φ̇; an admitted φ̇ is the instance ψ = φ̇ (proved in scratch).
3. G2 re-checked: at an admitted φ̇, (i) is ModesComplete.l2 with ModesComplete.energy and `energy_eq`, a few lines; on the closure it adds one step (Bessel, `Orthonormal.tsum_inner_products_le`, and continuity); (ii) is per-mode algebra. No statement on file gives it whole, and four pages cite the name, so it stays one named statement (the project manager may decide that the pages cite the composition instead: then no row).
4. The proof is the writer's, from the draft card (7 steps, size S to M, no Mathlib gap named).

Told (rule 9): **b_j changes type.** In the proved text b_j = √(𝖪/(2ω_j))(ω_j x_j(φ) + i x_j(φ̇)) ∈ ℂ, with real coordinates. Over ℂ that complex form no longer has |b_j|² = E_j/ω_j (the cross term 2ω_j Im(x_j(φ) conj x_j(φ̇))). The restated b_j is the pair √(𝖪/(2ω_j))·(ω_j x_j(φ), x_j(φ̇)) in `EuclideanSpace 𝕜 (Fin 2)`: the same squared norm over ℝ (ℂ ≅ ℝ² isometrically, ω x + i y ↦ (ω x, y)), and the clause holds over ℂ. The proved text's `0 ≤ K →` is the field `coeff_pos`. The text:

```lean
theorem modal_energy_sum (Q : QuadraticForm 𝕜 K V) (hQ : Q.IsMember)
    (φ φdot : K → V) (hφ : φ ∈ Q.admitted) (hφdot : MemLp φdot 2 Q.μ)
    (hclose : ∀ ε : ℝ, 0 < ε → ∃ ψ ∈ Q.admitted, eLpNorm (φdot - ψ) 2 Q.μ < ENNReal.ofReal ε) :
    HasSum (fun j => Q.coeff / 2 * (‖Q.coord j φdot‖ ^ 2 + Q.omega j ^ 2 * ‖Q.coord j φ‖ ^ 2))
      (Q.energy φ φdot) ∧
    ((∀ j, 0 < Q.omega j) →
      (∀ j, ‖((Real.sqrt (Q.coeff / (2 * Q.omega j)) : ℝ) : 𝕜) •
          !₂[(Q.omega j : 𝕜) * Q.coord j φ, Q.coord j φdot]‖ ^ 2 =
        Q.coeff / 2 * (‖Q.coord j φdot‖ ^ 2 + Q.omega j ^ 2 * ‖Q.coord j φ‖ ^ 2) / Q.omega j) ∧
      HasSum (fun j => Q.omega j * ‖((Real.sqrt (Q.coeff / (2 * Q.omega j)) : ℝ) : 𝕜) •
          !₂[(Q.omega j : 𝕜) * Q.coord j φ, Q.coord j φdot]‖ ^ 2) (Q.energy φ φdot) ∧
      (∀ w, 0 < w → (∀ j, w ≤ Q.omega j) →
        Summable (fun j => ‖((Real.sqrt (Q.coeff / (2 * Q.omega j)) : ℝ) : 𝕜) •
          !₂[(Q.omega j : 𝕜) * Q.coord j φ, Q.coord j φdot]‖ ^ 2)))
```
(context: `variable {𝕜 K V : Type} [RCLike 𝕜] [MeasurableSpace K] [NormedAddCommGroup V] [InnerProductSpace 𝕜 V] [FiniteDimensional 𝕜 V]`; `open MeasureTheory`, `open scoped ENNReal`.)

**R238 `overlap_factorizes`** (sha256_full `803fc556a81d49e9972fbb180f26e0fb977210a1ed8d7c11c5a1c3546e4e1e65`; card `reviews\FREEZE-PREP-6_work\cards\R238_overlap_factorizes.md`). CHECK-FREEZE-5 asked: (1) `PairingData` frozen first as a definitions row: **row 4**, the OV-DEF block byte for byte from `DeriveOverlap.lean` after Fix 32 (each of the four blocks SAME TEXT); (2) the restated text on PairingData's pairing: **row 5**, with `factorData` (the FACTOR instance: domain X × Y over its places by `Prod.fst`, form the real part of the inner product, volume ν × μ) frozen with it; FACTOR (GEO-X-11, UNTRACED) stays the named hypotheses `hA`, `hB`, as in the proved text (PairingData has no field for it: FACTOR is a property of the readings, not of the pairing's data); (3) its proof, one substitution of the proved text: **proved in scratch** (the proved text's proof for conjuncts 1 and 2, unchanged; then the pairing is ∫ re⟪A, B⟫ and `integral_re`). Nothing of the proved text is dropped: the complex identity stays conjunct 2, since OV-DEF's pairing is real and holds only its real part. The class needs `[Module ℝ V] [IsScalarTower ℝ 𝕜 V]` for the pairing's real form (Mathlib supplies both for 𝕜 = ℝ and 𝕜 = ℂ). The text:

```lean
theorem overlap_factorizes [Module ℝ V] [IsScalarTower ℝ 𝕜 V]
    (a b : Lp 𝕜 2 ν) (u v : Lp V 2 μ) (A B : X × Y → V)
    (hA : ∀ z, A z = a z.1 • u z.2) (hB : ∀ z, B z = b z.1 • v z.2) :
    Integrable (fun z => inner 𝕜 (A z) (B z)) (ν.prod μ) ∧
    (∫ z, inner 𝕜 (A z) (B z) ∂ν.prod μ) =
      (∫ x, conj (a x) * b x ∂ν) * ∫ y, inner 𝕜 (u y) (v y) ∂μ ∧
    (factorData 𝕜 ν μ).pairing A B =
      RCLike.re ((∫ x, conj (a x) * b x ∂ν) * ∫ y, inner 𝕜 (u y) (v y) ∂μ)
```
(context: the proved text's `variable` line with `open scoped ComplexConjugate`.) `overlap_factorizes` in REV-LEAN-5L-1 (c): the unfrozen twin `DraftCopy.WhereWhenWhat.overlap_factorizes` stays inside R212's frozen file (`Patterns/Stage1/FreezeGeoDefs.lean`:134; editing it would break R212's hash); it is now a weaker twin of row 5 (it lacks conjunct 3), in another namespace, cited as frozen nowhere.

## 6. The gate's REWRITE rows, R866 and R754

- **R271** (GEN-PARSEVAL: `modesComplete_of_parseval`, `interval_modes_complete`, row indices 335, 336, state proved), **R630** (one line each: `c3_b_prime`, `c3_g_prime`, 356, 357, frozen), **R631** (`inertia_clause_every_direction`, 375, reviewed, gr root), **R732** (`widen_coding`, every share i, 354, frozen), **R735** (`sign_inversion_all`, injective response, det K′ ≠ 0 the square instance, 353, frozen): each was written in the gate's form by FREEZE-PREP-5, found SAME as the gate's REWRITE by CHECK-FREEZE-5 section 5, and frozen by FREEZE-MERGE-5. A second row would be a duplicate (G2): **no row proposed**.
- **R866** `modes_decidable`: not written, as the gate says (its registered form is weaker than the 290 declarations it would replace).
- **R754** `pair_share_even`, re-gated with the eight checks (the author's hold has lifted, register `after_answers1`): 1 HOLD (the pair block B_{l,μ}(θ) of the degree-l harmonics has no statement yet: SPEC pattern-spin c1 says "Freeze after T1" and "its exact degree is T1's", and no derivation of pattern-spin is on file); 2 PASS; 3 PASS (pattern-spin 3.8 (iii)); 4 PASS (on file only at l = 1, 3, 5; catalog searched three ways: "pair block of the degree l harmonics under the meridian turn is even in cos theta", "share of a projection pair under a turn is an even polynomial", "pair_share_even block_norm cubic_weights quintic_weights"; nearest `SPEC:pair_share_even`, state "to state"); 5 PASS; 6 HOLD (card step 1 is a GAP); 7 BLOCKED as carded (R275, the harmonic decomposition on S³, a Mathlib gap of size L), POSSIBLE if T1 states the block on homogeneous polynomials of degree l in (z, w), the method of `Harmonics` and `Quintic`, which needs no completeness; 8 PASS. **Verdict HOLD; not proposed** (and size L: stage 3).

## 7. The next-freeze items, and each old row's fate

| Row | Proposed | Old row's fate | What the writer does |
|---|---|---|---|
| 6 `joinedRods_toMatrix` (R263, N2 in row index 374's note) | new row: the general matrix (every orthonormal basis, every dimension), public where it stands | none; `joinedRods_heldMetric` becomes its instance at `Fin 3` (docstring "Instance of") | removes `private` in ScaleRods (text and hash otherwise as placed: SAME TEXT) |
| 7 `joinedRods_heldMetric` (R263, N1) | replacing row: without `hn`, `hΓ` | row index 374 superseded at the merge | drops the two binders; `field_simp` → `rw [one_div_one_div]` (compiled here); the `example` at ScaleRods.lean:150 drops two arguments |
| 8 `zero_interval_passing_flat` (R210, N1) | new row: R210's conclusion for almost every occupied wave vector across some u ≠ 0 (K-c's class), no use of the three coordinates | R210 (row index 133, proved, placed) kept as its instance on P∥ (docstring "Instance of"; proved in scratch as an `example`) | places it in CMS after R5L2-10's `import MinimumScale.PairingShift` (R190 is placed); text as Notes5L2.lean (SAME TEXT) |
| 9 `separate_readings_match` (R652, N2) | replacing row: without `[Fintype K]` | row index 326 superseded at the merge | drops ` [Fintype K]`; the proof is unchanged |
| 10 `share_split_identity` (R376), 11 `read_step_motion` (R192) | placement rows: public where they stand (the project manager's decision on REV-LEAN-5L-2 item (a)) | rows 134 and 123 keep text and hashes; `placed` records the public placement | removes `private` in CMS (lines 1349 and 1191); one holder each (no part places either elsewhere) |

Rows 8 and 9 are PLACE rows whose proofs are the reviewer's own (REV-LEAN-5L-2's `Notes5L2.lean`) and compiled here; row 8's 25-line proof has had no independent check yet (PRE_PROOF_GATE check A: CHECK-FREEZE-6 can be it); row 9's proof is the placed, reviewed proof.

**R589, sketched for the next round (not a row):** observables as functions on a phase space X; a bracket `br : (X → ℝ) → (X → ℝ) → (X → ℝ)` with antisymmetry as a hypothesis; the spins' relations {S_a, S_b} = ε_abc S_c as hypotheses on `br`; the motion as `∀ F t, HasDerivAt (fun s => F (x s)) (br F H (x t)) t`; then G constant from {H, θ·G} = 0 (card steps 1, 2), the axial torque from the triple product (step 3), and IS-JM as the named hypotheses ΔJ_rod = −(1 − b)ΔS and Δμ = γ_s ΔS (step 4). Whether that is IS-JM's form is the derivation's to say.

## 8. The roots decided

- **R213 ×3** (`d_le_dist`, `distinguishable_times`, `distinguishable_placements`): **ROOT-L, `Patterns/Stage1/GranularityTheGrainChains.lean`** (new), SPEC granularity-the-grain H4's second option, with `separated_finite` (`derive_grain\GrainPremise.lean`:39, a 10-line copy of grain_sites (ii), Mathlib only) as a private step. Why: neither Lean root requires the other (each `lakefile.toml` requires Mathlib only), so H4's first option, one file over both roots, needs a dependency between the roots, which is the author's B10 ("One Lean library?", unanswered; default "no move until you answer"). Two of the three callees (`pure_time`, `ms25_strict`) are ROOT-L, and the proof on file already compiles in the patterns root. G2 note: `separated_finite` repeats a ROOT-G conjunct; it is private, carries no claim, and goes if B10 joins the roots.
- **R226** `odds_join_iff_filtered`: **ROOT-L, `Patterns/Stage1/WfBornRule.lean`** (placed module, beside `bin_of_action`). Why: its text is stated on `CollapseFromObservation.OddsJoin` (`ChanceMerge`, `odds`, `volumeOdds`, `PhysVolOfOption`, `survivingAction`), which exists in the patterns root only; a ROOT-G `Proofs/Odds` file could not state it. B10's default keeps Parts II to VIII's Lean in the patterns root; an answer of "one library" would move it with everything else. Nothing here waits on B10.
- **R266, R281** (HOLD; list B): ROOT-G when written (PROOF_BATCH_PLAN, "Also from the audit"); no statement to freeze yet. **R574** `turn_angle_every_direction`: already ROOT-G (row index 266, reviewed, `Proofs/General/ChangeOfFrame.lean`): nothing to do.

## 9. For the project manager (nothing changed here)

1. **Stage 2 is small.** Round 5 froze 11 of the 22 M rows and 20 of the 28 S rows; of the rest, 2 are proposed here, 3 GO rows wait on definitions their derivations owe (R267, R501, R589), 13 are HOLD, R866 is not written. A stage-2 writer has R523 and R555 (and, from this round, R220 and R238) to prove.
2. **R220:** freeze the restated text (b_j's new type told, section 5), or decide that the pages cite the composition (no row). **R238:** freeze OV-DEF and the restated text together; the DraftCopy twin in FreezeGeoDefs stays (R212's hash) and should not be cited.
3. **R523's `hJsum`, `hHsum`** fix the class; truth does not need them (STRONGER available).
4. **The two draft cards** (R220, R238) are in my work folder; `proof_cards\` gets them on your word (PRE_PROOF_GATE: one card per statement).
5. **CMS edits wait for a writer turn:** R5L2-10's import, row 8, the two public placements; ScaleRods: rows 6 and 7 together.
6. **R213's private copy** of grain_sites (ii) is a G2 cost of two roots; B10 is the author's.
7. **R644** is ready for stage 3's first freeze (no definition owed).

## 10. For Codex (the division's test, THEORY_COMMON section 8)

After the freeze, the proofs of R523, R555 and R220 are pure mathematics on frozen statements, with every physical premise carried as a hypothesis or definition, none of it general relativity: each passes the division's test (frozen first). Their cards: `proof_cards\R523_uniform_turning_receiver.md`, `proof_cards\R555_channel_filling.md`, `reviews\FREEZE-PREP-6_work\cards\R220_modal_energy_sum.md`. Sources: `docs\general-batch-4\codex_draft\GeneralBatch4.lean`:1426 (R523's finite proof), `docs\attr-exclusion\codex_draft\AttrExclusion.lean`:855 (R555's D = 1 proof), `Patterns/Stage1/FreezeGeoDefs.lean` (R220's class).

## 11. Premises, laws, rule 8, no watering down

- **Premise table** (each carried as a hypothesis or a definition, with its source's label): R523: EQP2, EQP3, EQP4 (UNTRACED), the electric Form H_m (UNTRACED), Hamilton's equations as the evolution (IMPORT), J_m = det(X_m, P_m) (DEFINITION, DEF Q-1), A3.1 for the total (AXIOM), λ an external setting (UNTRACED). R555: EX-P14 (UNTRACED, the named hypothesis `EX_P14`). R220: QUAD (UNTRACED, the class), IsMember (a hypothesis). R238: FACTOR (GEO-X-11, UNTRACED, `hA`, `hB`). R210's widening: A3, A4 inside `Pass` (UNTRACED), as R210. The rest: mathematics. **Laws introduced: none. Unreviewed laws or imports a proposal here rests on: none** (each rests on the mathematics and the scratch runs; the premises above are the statements' hypotheses, not mine).
- **Rule 8.** `zero_interval_passing_flat` widens SO-INTERVAL's general counterexample to P-INT (the interval, one number read the same by every reading, as the carrier of the least step; DERIVE-STEP-OBS section 7): a passing step of zero interval exists for every packet whose occupied wave vectors lie across one direction, in any number of distance coordinates; the burden is on P-INT. R263's two rows sit in the gr root: the matrix of the joined rods, whose factor Γ is the bridge `bridge_between_two_places` derives from A3.1 and A3.2; neither assumes one clock rate or one amount of energy for every observer, and dropping `hn`, `hΓ` widens it. R523 rests on Hamilton's equations (IMPORT, named) and on no premise of general relativity. Nothing here places a causal boundary, carries one number for the amount of energy between observers, or uses an approximation.
- **Rule 9 (told).** Weakened: nothing. Changed in form: R220's b_j (a pair in place of a complex number, the same squared norm over ℝ, section 5). Wider than the earlier texts: rows 6, 7, 8, 9 (fewer hypotheses or a wider class), R555 (any infinite discrete subgroup), R523 (countable modes, an interval of time), R220 (both scalars, every member of c2's class). Kept whole: R238's proved text (conjuncts 1 and 2). Hypotheses kept that truth does not need, named: R523's `hJsum`, `hHsum`.
- **Words.** WORDS.md held; no statement here says the internal spaces are orthogonal or that they are not.

## 12. For the author

Nothing is asked. B10 stays his; no root decision here waits on it (section 8).

## 13. Tokens

About 330,000 tokens (estimated from the session; the harness's own figure is not visible to this agent).
