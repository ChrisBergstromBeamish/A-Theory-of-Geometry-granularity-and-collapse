# CHECK-FREEZE-6: the independent check of the proposed round-6 freeze (15 rows of plan\FROZEN_PROPOSED_ROUND6.json)

**State:** DONE, Sunday 6 December 2026, 20:45 to 21:22 PST (by `date`), the 2026 Laptop. Model opus. THEORY_COMMON read, with its read-first list (PREMISE_RULE, PROOF_GATE, the Iron Man protocol, WORDS and the Words of COMMON_RULES, the article template); PHYSICS_RULES.md (rules 7 to 14, handed at the start) and PROOF_GATE.md whole; `specs\PRE_PROOF_GATE.md` whole. Model: CHECK-FREEZE-5 (its form, its scripts). I did not write the proposal. Read: the proposal and its `_how_to_read`; FREEZE-PREP-6.md and its work folder (rows, checks, not_proposed, the two draft cards, the step scripts); the six FP6 scratch files and logs; the cards R523, R555, R263, R267, R279, R501, R589, R644, R754; SPEC space-charge-coupling e1 and 3.5 to 3.9, SPEC pattern-charge-coupling c1; DERIVE-OVERLAP sections 4 and 13 with CHECK-DERIVE-OVERLAP C33; REV-LEAN-5L-1 (c), REV-LEAN-5L-2 sections 5 and 7, FROZEN row 374's note (REV-LEAN-5G N1, N2); the proved texts (GeneralBatch4.lean c3 and e1, GeneralBatch1.lean c2 as copied in FreezeGeoDefs.lean); the placed modules ScaleRods, CollapseMinimumStep (CMS), SeparateReadings, ObjectGeometry, GeometryWhereWhenWhat, AttrExclusion, WfBornRule (headers and the lines used); GrainPremise.lean, OddsGeneralScratch.lean; MIN-CHAIN-BATCH-B and -C rows; PROOF_BATCH_PLAN. About 500 kB, large files by headings and the lines used. **Nothing edited** outside my two folders: FROZEN.json, the proposal, every card, every root file and every Lean source of `patterns` and `gemini` are unchanged. One slip, told: my first gemini-root run wrote its log file `CF6_ScaleRods_placed.log` into `LEAN\gemini\` (the script changed directory to the root to find the toolchain); the file was moved to `gemini_scratch\check_freeze_6\` once the run ended (section 1). No `lake build`; no sub-agents; no Codex; no Downloads folder; no recursive search from the home folder or a drive root; Python as `python -I -B -X utf8`. Work: `reviews\CHECK-FREEZE-6_work\` (`check_rows.py`, `hashes.py`, `assemble_overlap.py`, `assemble_placed.py`, `assemble_roots.py`, `compose_json.py` and their outputs). Lean: `LEAN\patterns_codex2\check_freeze_6\` (patterns root) and `LEAN\gemini_scratch\check_freeze_6\` (gemini root), each run by `run_one.sh` (`lake -d <root> env lean <file>`, waiting until no other `lean.exe` or `lake.exe` ran; other agents' Lean runs went on all evening, so "one at a time" held for my own runs only).

## 0. In brief

- **Verdicts on the 15 rows:** FREEZE AS PROPOSED 12, FREEZE AFTER CORRECTION 3, DO NOT FREEZE 0.
- **FREEZE AFTER CORRECTION (3):**
  1. **R523 `uniform_turning_receiver`: narrower than its card in (iv).** The card's (iv) is "J_Q = 0 gives U = 0, F_z = 0 and no response to any setting", its step 7 "HasDerivAt.comp for every differentiable lam(eps)", its step 8 "(iv) at Omega_E returns neutral_setting_response_zero"; SPEC e1 (iv): "ε ↦ U(z, λ(ε)) is constant for every differentiable λ(ε) and every z" (the clause `pattern-charge-coupling` c1 is the instance of). The proposed (iv) has U = 0 and F_z = 0 along the solution and Ḣ_E = 0, which is true but is not that clause. Corrected: the clause added, `∀ (ζ : ℝ) (lamε : ℝ → ℝ) (ε : ℝ), HasDerivAt (fun ε => U Ω (JQ X₁ X₂ P₁ P₂ t) (ζ, lamε ε)) 0 ε`, the preparer's Ḣ_E = 0 kept. Text and hashes in section 4.1 (with `hJsum`, `hHsum` kept, my recommendation; the text without them beside it, point 3).
  2. **OV-DEF (the definitions row of R238): its card has a structure field the row lacks.** Card OV-DEF after Fix 33 (DERIVE-OVERLAP section 13, from CHECK-DERIVE-OVERLAP's C33; FIX-DERIVE-OVERLAP's hand-back: "`form_symm` is named") lists `form_symm : ∀ y, (form y).IsSymm`, "(D4)'s symmetry, which OV-1 (4) uses; the scratch structure lacks it". The proposed block is that scratch structure, byte for byte. Corrected: the field added between `form` and `vol`; `density`, `onRegion`, `pairing` unchanged (section 4.2).
  3. **R238 `overlap_factorizes`: its definition `factorData` only.** With the field, `factorData` must prove its form symmetric (one line, `inner_re_symm`). The statement text and both its hashes are unchanged (`803fc556…`); proved in scratch in both forms (section 4.3).
- **Hashes:** all 15 recompute (`sha256_full` and v1) by `tools\freeze_hash.py`'s own functions; the OV-DEF row's by its `sha256_method` (the four blocks joined by one blank line), each block's own hash too.
- **Texts in files:** all 15 found by name in their `file_frozen`, one declaration each, character for character. The placed private texts of `joinedRods_toMatrix` (ScaleRods.lean:35), `read_step_motion` (CMS:1191) and `share_split_identity` (CMS:1349) recompute the rows' hashes after the keyword; Notes5L2's `zero_interval_passing_flat` is row 8's text; REV-LEAN-5G's `heldMetric_no_hyp` is row 7's text after its name.
- **Not empty:** a member meeting every hypothesis was compiled for every row (section 5).
- **The writer's edits, tested on copies of the placed modules:** CMS with the `PairingShift` import, both rows public, `zero_interval_passing_flat` inserted and R210's proof made its instance call: exit 0, its 46 statement hashes unchanged; ScaleRods with `joinedRods_toMatrix` public and `joinedRods_heldMetric` without `hn`, `hΓ`: exit 0 (gemini root), axioms standard; SeparateReadings without `[Fintype K]`: **fails as the proposal describes the edit** ("the placed proof is unchanged"): its `intro K _ X I M b f hd hr step j k` must lose the `_` (with that one change: exit 0).
- **Points 1 to 7** are settled in section 3.

## 1. How the check was made

- `check_rows.py`: for each row, the whole cut and the v1 cut of the statement by `freeze_hash.py`'s functions (imported by path, unchanged), both hashes against the row; the statement found in the row's `file_frozen` by name (any `private`/`protected` before the keyword allowed) and compared character for character; kept rows against FROZEN.json's row at `frozen_row_index` (name, text, both hashes); replacing rows against `replaces_row_index` (name, hash) with the exact line difference; the definition blocks (each block's hash; where each block stands in its source); the placed texts in the roots. Output `check_rows_out.json`, `.txt`.
- `hashes.py`: every statement of every scratch file hashed and matched to the proposal's rows; the placement copies' statements against the root files they copy.
- `assemble_overlap.py`, `assemble_placed.py`, `assemble_roots.py`: the scratch files built from byte copies (each edit an exact replacement that must match once; outputs `assemble_*_out.json`).
- Every statement read against its card, its derivation and the proved text it restates or replaces, as mathematics (section 5).

| Lean run (scratch) | Root | What | Exit | Errors | `sorry` |
|---|---|---|---|---|---|
| CF6_R523 | patterns | R523 proposed, corrected (keep), corrected (drop); the setting clause at J = 0, proved; a member, the corrected text applied, under the new module's imports | 0 | 0 | 3 (the three texts) |
| CF6_R555 | patterns | R555 as proposed, under AttrExclusion's imports and namespace; a member (E = ℝ, K = ℤ) | 0 | 0 | 1 |
| CF6_ModalEnergy | patterns | R220 in `FreezeGeoDefs.QuadraticForm` and in `Stage1.ObjectGeometry` with `open FreezeGeoDefs` (an `rfl` check that both are the frozen class's); a one-mode member of c2's class, IsMember proved; a datum | 0 | 0 | 2 (the two copies) |
| CF6_Overlap | patterns | OV-DEF, `factorData`, R238 with its proof as proposed (byte copy), then corrected (`form_symm`), R238 proved again; a member; under GeometryWhereWhenWhat's import and namespace | 0 | 0 | 0 |
| CF6_CMS | patterns | FP6_CMS.lean byte copy (both texts proved) and members | 0 | 0 | 0; axioms propext, Classical.choice, Quot.sound |
| CF6_CMS_placed | patterns | the placed CMS with the proposal's edits (above) | 0 | 0 | 0 |
| CF6_Sep_only | patterns | the placed SeparateReadings with only ` [Fintype K]` removed | 1 | 1 (`introN` at the `_`) | 0 |
| CF6_Sep_fixed | patterns | the same with `intro K X …` | 0 | 0 | 0 |
| CF6_ScaleRods_placed | gemini | the placed ScaleRods with the proposal's edits | 0 | 0 | 0; axioms standard for `joinedRods_det`, `joinedRods_heldMetric` |
| CF6_Grain | patterns | the planned module `Patterns/Stage1/GranularityTheGrainChains.lean`: `separated_finite` private, the three R213 rows with their proofs; members | 0 | 0 | 0 |
| CF6_Odds | patterns | R226 with its proof in WfBornRule's context (its imports plus `OddsJoin`, its namespace and opens); a member | 0 | 0 | 0 |

The slip: `run_one.sh` in the gemini scratch changes directory to the root so that `lake` finds the toolchain, and its log name was relative, so the log of the ScaleRods run was written as `LEAN\gemini\CF6_ScaleRods_placed.log` (a 0-byte file during the run, three lines after). I moved it to `gemini_scratch\check_freeze_6\` at 21:18 PST; no other file of either root was written (checked: no `CF6*` file in either root).

## 2. Hashes

All 15: `sha256_full` is the sha256 of the statement and the whole cut reproduces the statement exactly; `sha256` is the v1 cut's hash. 13 rows have the two equal; R555 differs (a depth-0 `let`), both recompute; the OV-DEF row's statement field is a description, and its hash is the joined blocks' (recomputed equal, as R260's row). Every definition block's own hash recomputes (R523's nine, R555's one, OV-DEF's four, `factorData`); R523's eight copied blocks are in both copies of GeneralBatch4.lean, byte for byte; the OV-DEF blocks are byte copies of `scripts_overlap\DeriveOverlap.lean` (sha256 `de0e4076…`, after the fix). The six kept rows equal FROZEN.json's rows 134, 123, 306, 304, 305, 313 in name, text and both hashes. The two replacing rows name rows 374 and 326 with their hashes (`0caaa180…`, `8c5d0084…`), and differ from them by exactly the two binders `(hn : ‖n‖ = 1)`, `(hΓ : Γ ≠ 0)` and by exactly ` [Fintype K]`.

## 3. The seven points

**1. R220's restatement.** Its statement is true (the card's steps: ModesComplete.energy at φ; Parseval at φ̇ extended from 𝒜 to its L² closure by Bessel and continuity, which `hφdot` (measurability) and `hclose` give; ω_j² = (d/r)²λ_j; then per-mode algebra), and a member exists (the one-mode Form, compiled).
- *No narrower than the proved text?* **On c2's class, yes, as the preparer says.** Under IsMember the L² closure of 𝒜 is the closed span of the modes (each admitted φ meets Parseval, and the modes are admitted), which is the proved text's H when that text is applied to a Form with its modes as the Hilbert basis; so φ̇ reaches exactly what it reached. The proved text's other hypotheses (a Hilbert basis containing 𝒜, the form lower semicontinuous with each mode an eigenmode) are, on c2's class with IsSpectral, equivalent to ModesComplete (lower semicontinuity gives the energy Parseval, as `form_modal_sum` proves; the energy Parseval gives lower semicontinuity, a sum of nonnegative continuous terms). It is wider in the scalars (ℂ). **Told (rule 9), not in the proposal's told list:** the proved text's literal class is wider than c2's in three ways the restatement does not keep: a Hilbert basis of any cardinality (c2's `Mode` is countable), any real 𝖪, d, r (c2 asks each positive), and any abstract real Hilbert space (c2's is L²(K, μ; V) with V finite-dimensional; every space with a countable basis is one, as ℓ²(J) = L²(J, counting; ℝ)). None is a Form, and the gate asked the restatement on c2's class; so this is the gate's narrowing, not a weakening of any claim, but the proposal's "wider in 𝕜 and in the class" should read "wider in 𝕜; equal on c2's class".
- *The pair for b_j.* Over ℝ, (ω x, y) ↦ ω x + i y is an isometry ℝ² → ℂ, so the pair has the proved text's |b_j|² for every mode; over ℂ the complex form would carry the cross term 𝖪·Im(x_j conj ẋ_j) and the pair does not. Correct, and the scalars in `!₂[…]` are 𝕜, so the norm is √(|ωx|² + |y|²) in both cases.
- *Does it carry what the pages cite R220 for?* Yes: `object-geometry` G-c (E = ΣE_j; |b_j|² = E_j/ω_j; E = Σω_j|b_j|²; Σ|b_j|² finite when the ω_j have a positive lower bound); `space-spin` 3.3 (ii) (Q = Σ|b_j|², E = Σω_j|b_j|² on S-POS with b_j = √(I_Sω_j)a_j: on a positive-frequency mode the pair's norm is I_Sω_j|a_j|², the page's |b_j|²; and K_S is complex, which the proved text did not cover at all); `space-flavour` c1 (the energy sum); `space-inertia` C2 (v) (the zero kernel follows from (i)). No page cites the phase of b_j. **For the project manager (pages, not this freeze):** (a) `object-geometry` 3.6 and Appendix C print b_j = √(𝖪/(2ω_j))(ω_jx_j + iẋ_j); after the freeze they must print the pair (over ℂ the printed complex form is not the frozen one, and its |b_j|² is not E_j/ω_j); (b) G-c says Σ|b_j|² "is finite for every finite-energy datum **exactly when** the ω_j have a positive lower bound": neither the proved text nor the restatement carries "only if" (both carry "if"). The converse holds on c2's class with the closure (φ = 0 and φ̇ = Σc_je_j with |c_j|² = ω_j/n along modes with ω_j < 1/n² give finite energy and an infinite Σ|b_j|²), so a STRONGER text is available if the page keeps "exactly when"; otherwise the page should say "when".
- *The draft card* (`FREEZE-PREP-6_work\cards\R220_modal_energy_sum.md`): its inputs, output and seven steps match the text; step 3 is right (Bessel, `Orthonormal.tsum_inner_products_le`, then continuity in L²: the gap between ‖f‖² and Σ|x_j f|² is continuous and zero on 𝒜); the anchor and labels are right (QUAD UNTRACED, IsMember a hypothesis). Two changes before it moves to `proof_cards\`: its gate line 8 should say "equal on c2's class, wider in 𝕜" (above), and its "Root and file" should name the context the module needs (below).
- *Module:* `Patterns/Stage1/ObjectGeometry.lean` is right for the holder, but its namespace is `Stage1.ObjectGeometry`, where `QuadraticForm 𝕜 K V` is Mathlib's unless `FreezeGeoDefs` is opened; compiled there with `open FreezeGeoDefs` (and an `rfl` check that it is the frozen class's). The row has no `context` field: it should carry `variable {𝕜 K V : Type} [RCLike 𝕜] [MeasurableSpace K] [NormedAddCommGroup V] [InnerProductSpace 𝕜 V] [FiniteDimensional 𝕜 V]`, `open MeasureTheory`, `open scoped ENNReal`, `open FreezeGeoDefs`. (Round 5 placed c2-class statements in `namespace FreezeGeoDefs.QuadraticForm` of `Patterns/Geometry/Members.lean`; either home holds the text.)
- Verdict: **FREEZE AS PROPOSED** (with the told item and the context above).

**2. R238 as PairingData's FACTOR instance, with OV-DEF as its own row.**
- *Against `overlap_factorizes` in FreezeGeoDefs.lean* (`FreezeGeoDefs.DraftCopy.WhereWhenWhat.overlap_factorizes`, line 134, unfrozen, inside R212's frozen byte copy): the restated text's conjuncts 1 and 2 are that text word for word (the same binders, the same `hA`, `hB`, the same two conclusions), and its conjunct 3 is the twin's corollary `real_overlap` read as OV-DEF's pairing (`pairing` unfolds to ∫ re⟪A, B⟫ over `univ`). The restated text adds the instance binders `[Module ℝ V] [IsScalarTower ℝ 𝕜 V]`, which the real form needs for its type; every V has them (restriction of scalars), and for 𝕜 = ℝ, ℂ Mathlib supplies them, so this is no mathematical narrowing. So the restated text is at least as strong as the twin and its corollary together.
- *FACTOR as hypotheses:* right. FACTOR (GEO-X-11, UNTRACED) says each whole's wave is ψ(x)·u(y): a property of the readings, not of the pairing's data, and PairingData (proj, form, vol) has no slot for it. "The FACTOR instance" is the data `factorData` (the product domain over its places by `Prod.fst`, the real part of the inner product, the product measure), as DERIVE-OVERLAP OV-1 (3) uses it. CHECK-FREEZE-5 section 7's wording "FACTOR as the instance's field in place of hA, hB" was mine and does not fit PairingData's fields; the preparer's reading is the right one.
- *OV-DEF:* the definitions row must be the card's definition, and the card after Fix 33 has `form_symm`. Correction 2 (section 4.2). With it, `factorData` proves the symmetry (section 4.3).
- *One holder:* after the freeze the frozen holder is row 5 only; the twin stays in R212's file because editing it would change R212's hash (the project manager's standing decision), is cited as frozen nowhere, and is used inside FreezeGeoDefs.lean itself (line 1126). A later re-freeze of R212 should drop it or point it at row 5 (REV-LEAN-5L-1 N3 already asks to keep its `centre`).
- Verdicts: OV-DEF **FREEZE AFTER CORRECTION**; R238 **FREEZE AFTER CORRECTION** (its definition only; the statement as proposed).

**3. R523's `hJsum`, `hHsum`.** Neither is needed for truth: each J_m and H_m has derivative 0 on the open preconnected I, so is constant there, and both tsums are then constant on I whether the families are summable or not (`tsum_congr`). **My recommendation: keep them** (choice B). Without them the class adds only families whose Σ_m J_m or Σ_m H_m does not exist; for those Lean's `tsum` is 0, so the hypothesis `hp` would describe a receiver driven by 0 in place of the charge, and (iv)'s antecedent `JQ … t₀ = 0` would be met by a state whose charge has no value. The extra generality is generality over Lean's convention, not over any state the pages speak of; the class the card and MIN-CHAIN-B name is "infinitely many modes with summable" families, the states of finite J_Q and finite energy, and the kept text covers all of it (G3). This differs from `joinedRods_heldMetric` (point 4), where no hypothesis of the remaining text is re-read through a convention. If the project manager prefers the strongest text in Lean, choice A is exact and true. Both texts (with correction 1) are in section 4.1, with their hashes; both elaborate.

**4. The replacements; one holder per statement.**
- `joinedRods_heldMetric` without `hn`, `hΓ`: **row index 374 is replaced** (superseded): the same name, one declaration in ScaleRods, so it cannot be kept beside it; the old text follows from the new one. The identity holds for every n (genuine: the matrix of ξ ↦ ξ + (Γ² − 1)⟨n, ξ⟩n is 1 + (Γ² − 1)nnᵀ for every n) and every Γ (at Γ = 0 both sides use Lean's 1/0 = 0: a convention point with no reading of 1/Γ² there; harmless, and REV-LEAN-5G N1's finding stands). It is the instance at `Fin 3` of `joinedRods_toMatrix` with `heldMetric` unfolded. Tested on the placed module: binders removed, `field_simp` → `rw [one_div_one_div]`, the `example`'s call without the two arguments: exit 0. For the writer: the docstring ("every unit `n`, every `Γ ≠ 0`"; "Inputs: … `n` with `|n| = 1`; `Γ ≠ 0`") and card R263 step 6 ("(field_simp)") change with it (the card's pseudo code is the docstring's, PRE_PROOF_GATE).
- R652 without `[Fintype K]`: **row index 326 is replaced** (superseded): the same name; the old text follows (FP6's `example`). Correction to the proposal's note: the proof is **not** unchanged; `intro K _ X I M b f hd hr step j k` becomes `intro K X I M b f hd hr step j k` (tested both ways).
- `zero_interval_passing_flat`: **a new row; R210 (row index 133) is kept as its instance**: one holder for the general statement (row 8), and R210 holds the P∥ case by substitution with no proof of its own: tested in the placed CMS, R210's proof becomes `obtain ⟨e, he, he1⟩ := exists_unit_across n` and the call of row 8 (exit 0; R210's statement and hash unchanged). This supersedes step 3 of REV-LEAN-5L-2's R5L2-10 (R210's call of R190), which the writer then skips; R5L2-10's other steps (the import, R205's step, the removals) stand. The pages may cite row 8 for the counterexample (PROOF_GATE 5a: the wider class).

**5. Public where they stand.** All three are right: each is one holder (no part places any of them elsewhere; no other declaration of the name in either root), each text recomputes its row's hashes after `private`, and each compiles public in a copy of its module (CMS: all 46 other statement hashes unchanged; ScaleRods: exit 0). `share_split_identity` (R376): three public callers (R199, R200, R640) and the page's 3.3 (iii); general in every real inner-product space. `read_step_motion` (R192): the claim box names it as the carrier of "d/k ≤ d′ ≤ k·d for every step"; G2 note kept for the record: MIN-CHAIN-C carries that claim by `boost_d_le` with `boost_d_ge` at E := Space, and the proof on file is exactly that one-line application, so making it public adds no proof; it is in the allowed case (Space, three distance coordinates). `joinedRods_toMatrix` (R263): the general matrix for every orthonormal basis of every finite index type; FROZEN row 374's note N2 names it as the one to hold publicly; `joinedRods_heldMetric` becomes its instance.

**6. Roots.**
- R213 ×3 in a new `Patterns/Stage1/GranularityTheGrainChains.lean` (ROOT-L): **right.** The three statements are stated on `MinimumScale.MS.Packet`, `Space` and the packet's `pairing`, `Q`, `E`, `ReadInside`, which exist only in the patterns root, so no ROOT-G file could state them without a dependency between the roots (neither `lakefile.toml` requires the other; that is the author's B10, unanswered). Two of the three callees (`pure_time`, `ms25_strict`) are ROOT-L; the third, `grain_sites` (ii), is pure mathematics, copied as the private `separated_finite`. The module name is SPEC H4's own second option. Compiled as that module (section 1). G2 note: the private copy repeats a ROOT-G conjunct, carries no claim, and goes if B10 joins the roots.
- R226 in `Patterns/Stage1/WfBornRule.lean` (ROOT-L): **right.** Its statement is on `CollapseFromObservation.OddsJoin`'s and `DefinedOptions`'s definitions (`ChanceMerge`, `ChanceNonneg`, `ChanceCertain`, `PhysVolOfOption`, `survivingAction`, `odds`, `volumeOdds`, `action`), all ROOT-L; compiled in the module's context with its proof (section 1). The writer adds `import CollapseFromObservation.OddsJoin` and the opens of the proof file.

**7. What was left out, and whether each reason is true.**
- **R267 E4-STRUCT: true.** The card makes a structure of one Prop per target "on the candidate's offsets" and fixes (ii) as "the product of the charges" (DO-11), but gives no mathematical form for (iii) "the inverse square beyond the spread at laboratory separations" or (v) "α fixes an unfixed coefficient", and even (ii) needs a form (how the offsets depend on the product). Writing them would choose how an observation constrains a candidate, which SPEC E-4's derivation owes; W1 itself found that SPEC card out of date.
- **R501 INERTIA-ADMITTED: true.** Patterns/Analysis/Inertia.lean has no definition of K_I's energy over modal data or of the two readings (the action of a trip on the common phase and on the time return) that (i) to (iii) are stated on, nor the link from K_I's wave to `TripRoutes` that `wave_exists_iff_int` needs; (iv) is the card's own GAP for T1. (The card carries TRIP-DOMAIN's reading as a hypothesis, so "which domain is physical is not yet understood" is not itself the block; the missing definitions are.)
- **R589 joint_turn_axial_balance: true.** The card names a bilinear bracket with {S_a, S_b} = ε_abc S_c, the motion dF/dt = {F, H} and IS-JM as hypotheses, but neither the carrier of the observables nor IS-JM's mathematical form is on the card; `AttrHandedness`'s `bracket` is a matrix commutator, not this bracket. The bracket could be carried as hypotheses on an abstract bilinear map (the preparer's sketch); IS-JM's form is what blocks.
- **R279 RATIO-CIRCLE and R644 whole_kept_not_each_mode: true.** Both are size L (MIN-CHAIN-B), and PROOF_BATCH_PLAN puts the L proofs in stage 3. R279 also needs the pairing A_P(α, τ) on a circle Form and the turn T on functions of S³ as definitions; R644 needs only its writing (every input has a Mathlib form).
- **R754 pair_share_even: true.** HOLD whatever the author's hold: its card step 1 is a GAP (the degree-l harmonics and their completeness, R475 and R275; R275 is a Mathlib gap of size L), the block B_{l,μ}(θ) has no statement until T1 (SPEC pattern-spin c1 "Freeze after T1"), and it is size L.
- **The gate's REWRITE rows: true.** R271 (`modesComplete_of_parseval`, `interval_modes_complete`), R630 (`c3_b_prime`, `c3_g_prime`), R631 (`inertia_clause_every_direction`), R732 (`widen_coding`), R735 (`sign_inversion_all`) stand in FROZEN.json at row indices 335, 336, 356, 357, 375, 354, 353 with those names (checked), in the gates' forms (CHECK-FREEZE-5 section 5); a second row would duplicate them. R866 is not written, as the gate says (its registered form is weaker than the 290 statements it would replace).
- **Also confirmed:** the 13 HOLD rows of list B wait on derivations or statements, as W1 and W2 say (not re-gated here).
- **Found, not in the proposal's list:** the SPEC's e1 clauses (v) to (vii) (no derivative in the centre; F_z linear in J_Q, split over shares, reversed with J; U through Σ_mJ_m only), which `space-charge-coupling` claim items 2 to 5 also cite, are in the draft's `uniform_turning_receiver_readings` (GeneralBatch4.lean:1602, finite ι), which no FROZEN row and no proposed row holds, and the R523 card covers (i) to (iv) only. For the project manager: freeze that statement (its countable form) as its own row, or name where those clauses are held.

## 4. The corrections

### 4.1 R523 `uniform_turning_receiver`, corrected

**Choice B, recommended (with `hJsum`, `hHsum`)**: sha256_full `b043f954e4cab235ad0059ac10c688fedbe6e26a9f93d55ec78a8a583843ae5f`, sha256 (v1) the same. Elaborated (CF6_R523.lean, namespace `CorrectedKeep`); a member meets every hypothesis (compiled).

```lean
theorem uniform_turning_receiver {ι : Type*} [Countable ι]
    (μ ωQ : ι → ℝ) (hμ : ∀ m, 0 < μ m) (hωQ : ∀ m, 0 < ωQ m)
    {κ ω : ℝ} (hκ : 0 < κ)
    (Ω : ℝ × ℝ → ℝ) (hΩ : ContDiff ℝ 1 Ω)
    (lam lam' : ℝ → ℝ) (hlam : ∀ t, HasDerivAt lam (lam' t) t) (hlam' : Continuous lam')
    (I : Set ℝ) (hI : IsOpen I) (hIc : IsPreconnected I) (t₀ : ℝ) (ht₀ : t₀ ∈ I)
    (X₁ X₂ P₁ P₂ : ι → ℝ → ℝ) (z p : ℝ → ℝ)
    (hX₁ : ∀ m, ∀ t ∈ I, HasDerivAt (X₁ m) (P₁ m t / μ m - Ω (z t, lam t) * X₂ m t) t)
    (hX₂ : ∀ m, ∀ t ∈ I, HasDerivAt (X₂ m) (P₂ m t / μ m + Ω (z t, lam t) * X₁ m t) t)
    (hP₁ : ∀ m, ∀ t ∈ I,
      HasDerivAt (P₁ m) (-(μ m * ωQ m ^ 2) * X₁ m t - Ω (z t, lam t) * P₂ m t) t)
    (hP₂ : ∀ m, ∀ t ∈ I,
      HasDerivAt (P₂ m) (-(μ m * ωQ m ^ 2) * X₂ m t + Ω (z t, lam t) * P₁ m t) t)
    (hz : ∀ t ∈ I, HasDerivAt z (p t / κ) t)
    (hp : ∀ t ∈ I,
      HasDerivAt p (-(κ * ω ^ 2) * z t - JQ X₁ X₂ P₁ P₂ t * dz Ω (z t, lam t)) t)
    (hJsum : Summable fun m => circulation (X₁ m t₀, X₂ m t₀) (P₁ m t₀, P₂ m t₀))
    (hHsum : Summable fun m => modeH (μ m) (ωQ m) (X₁ m t₀) (X₂ m t₀) (P₁ m t₀) (P₂ m t₀)) :
    -- (i)
    (∀ m, ∀ t ∈ I, circulation (X₁ m t, X₂ m t) (P₁ m t, P₂ m t) =
        circulation (X₁ m t₀, X₂ m t₀) (P₁ m t₀, P₂ m t₀) ∧
      modeH (μ m) (ωQ m) (X₁ m t) (X₂ m t) (P₁ m t) (P₂ m t) =
        modeH (μ m) (ωQ m) (X₁ m t₀) (X₂ m t₀) (P₁ m t₀) (P₂ m t₀) ∧
      (X₁ m t, X₂ m t) = rotate (∫ s in t₀..t, Ω (z s, lam s))
        (freeX (μ m) (ωQ m) (X₁ m t₀) (P₁ m t₀) (t - t₀),
          freeX (μ m) (ωQ m) (X₂ m t₀) (P₂ m t₀) (t - t₀)) ∧
      (P₁ m t, P₂ m t) = rotate (∫ s in t₀..t, Ω (z s, lam s))
        (freeP (μ m) (ωQ m) (X₁ m t₀) (P₁ m t₀) (t - t₀),
          freeP (μ m) (ωQ m) (X₂ m t₀) (P₂ m t₀) (t - t₀))) ∧
    (∀ t ∈ I, JQ X₁ X₂ P₁ P₂ t = JQ X₁ X₂ P₁ P₂ t₀) ∧
    -- (ii)
    (∀ t ∈ I, HasDerivAt (fun ζ => U Ω (JQ X₁ X₂ P₁ P₂ t) (ζ, lam t))
        (JQ X₁ X₂ P₁ P₂ t * dz Ω (z t, lam t)) (z t) ∧
      HasDerivAt (fun s => receiverH κ ω (z s) (p s))
        (Fz Ω (JQ X₁ X₂ P₁ P₂ t) (z t, lam t) * (p t / κ)) t) ∧
    -- (iii)
    (∀ t ∈ I, HasDerivAt (fun s => ∑' m, modeH (μ m) (ωQ m) (X₁ m s) (X₂ m s) (P₁ m s) (P₂ m s) +
        receiverH κ ω (z s) (p s) + U Ω (JQ X₁ X₂ P₁ P₂ s) (z s, lam s))
        (JQ X₁ X₂ P₁ P₂ t * dl Ω (z t, lam t) * lam' t) t) ∧
    (∀ a ∈ I, ∀ b ∈ I, ∫ t in a..b, JQ X₁ X₂ P₁ P₂ t * dl Ω (z t, lam t) * lam' t =
      (∑' m, modeH (μ m) (ωQ m) (X₁ m b) (X₂ m b) (P₁ m b) (P₂ m b) +
        receiverH κ ω (z b) (p b) + U Ω (JQ X₁ X₂ P₁ P₂ b) (z b, lam b)) -
      (∑' m, modeH (μ m) (ωQ m) (X₁ m a) (X₂ m a) (P₁ m a) (P₂ m a) +
        receiverH κ ω (z a) (p a) + U Ω (JQ X₁ X₂ P₁ P₂ a) (z a, lam a))) ∧
    -- (iv)
    (JQ X₁ X₂ P₁ P₂ t₀ = 0 → ∀ t ∈ I, U Ω (JQ X₁ X₂ P₁ P₂ t) (z t, lam t) = 0 ∧
      Fz Ω (JQ X₁ X₂ P₁ P₂ t) (z t, lam t) = 0 ∧
      HasDerivAt (fun s => receiverH κ ω (z s) (p s)) 0 t ∧
      ∀ (ζ : ℝ) (lamε : ℝ → ℝ) (ε : ℝ), HasDerivAt (fun ε => U Ω (JQ X₁ X₂ P₁ P₂ t) (ζ, lamε ε)) 0 ε)
```

**Choice A (without `hJsum`, `hHsum`)**: sha256_full `4d8dc8b5d481143becacea5eea7ac95be1834e5eb6db40d840eff452372cf8c0`, sha256 (v1) the same. Elaborated (namespace `CorrectedDrop`).

```lean
theorem uniform_turning_receiver {ι : Type*} [Countable ι]
    (μ ωQ : ι → ℝ) (hμ : ∀ m, 0 < μ m) (hωQ : ∀ m, 0 < ωQ m)
    {κ ω : ℝ} (hκ : 0 < κ)
    (Ω : ℝ × ℝ → ℝ) (hΩ : ContDiff ℝ 1 Ω)
    (lam lam' : ℝ → ℝ) (hlam : ∀ t, HasDerivAt lam (lam' t) t) (hlam' : Continuous lam')
    (I : Set ℝ) (hI : IsOpen I) (hIc : IsPreconnected I) (t₀ : ℝ) (ht₀ : t₀ ∈ I)
    (X₁ X₂ P₁ P₂ : ι → ℝ → ℝ) (z p : ℝ → ℝ)
    (hX₁ : ∀ m, ∀ t ∈ I, HasDerivAt (X₁ m) (P₁ m t / μ m - Ω (z t, lam t) * X₂ m t) t)
    (hX₂ : ∀ m, ∀ t ∈ I, HasDerivAt (X₂ m) (P₂ m t / μ m + Ω (z t, lam t) * X₁ m t) t)
    (hP₁ : ∀ m, ∀ t ∈ I,
      HasDerivAt (P₁ m) (-(μ m * ωQ m ^ 2) * X₁ m t - Ω (z t, lam t) * P₂ m t) t)
    (hP₂ : ∀ m, ∀ t ∈ I,
      HasDerivAt (P₂ m) (-(μ m * ωQ m ^ 2) * X₂ m t + Ω (z t, lam t) * P₁ m t) t)
    (hz : ∀ t ∈ I, HasDerivAt z (p t / κ) t)
    (hp : ∀ t ∈ I,
      HasDerivAt p (-(κ * ω ^ 2) * z t - JQ X₁ X₂ P₁ P₂ t * dz Ω (z t, lam t)) t) :
    -- (i)
    (∀ m, ∀ t ∈ I, circulation (X₁ m t, X₂ m t) (P₁ m t, P₂ m t) =
        circulation (X₁ m t₀, X₂ m t₀) (P₁ m t₀, P₂ m t₀) ∧
      modeH (μ m) (ωQ m) (X₁ m t) (X₂ m t) (P₁ m t) (P₂ m t) =
        modeH (μ m) (ωQ m) (X₁ m t₀) (X₂ m t₀) (P₁ m t₀) (P₂ m t₀) ∧
      (X₁ m t, X₂ m t) = rotate (∫ s in t₀..t, Ω (z s, lam s))
        (freeX (μ m) (ωQ m) (X₁ m t₀) (P₁ m t₀) (t - t₀),
          freeX (μ m) (ωQ m) (X₂ m t₀) (P₂ m t₀) (t - t₀)) ∧
      (P₁ m t, P₂ m t) = rotate (∫ s in t₀..t, Ω (z s, lam s))
        (freeP (μ m) (ωQ m) (X₁ m t₀) (P₁ m t₀) (t - t₀),
          freeP (μ m) (ωQ m) (X₂ m t₀) (P₂ m t₀) (t - t₀))) ∧
    (∀ t ∈ I, JQ X₁ X₂ P₁ P₂ t = JQ X₁ X₂ P₁ P₂ t₀) ∧
    -- (ii)
    (∀ t ∈ I, HasDerivAt (fun ζ => U Ω (JQ X₁ X₂ P₁ P₂ t) (ζ, lam t))
        (JQ X₁ X₂ P₁ P₂ t * dz Ω (z t, lam t)) (z t) ∧
      HasDerivAt (fun s => receiverH κ ω (z s) (p s))
        (Fz Ω (JQ X₁ X₂ P₁ P₂ t) (z t, lam t) * (p t / κ)) t) ∧
    -- (iii)
    (∀ t ∈ I, HasDerivAt (fun s => ∑' m, modeH (μ m) (ωQ m) (X₁ m s) (X₂ m s) (P₁ m s) (P₂ m s) +
        receiverH κ ω (z s) (p s) + U Ω (JQ X₁ X₂ P₁ P₂ s) (z s, lam s))
        (JQ X₁ X₂ P₁ P₂ t * dl Ω (z t, lam t) * lam' t) t) ∧
    (∀ a ∈ I, ∀ b ∈ I, ∫ t in a..b, JQ X₁ X₂ P₁ P₂ t * dl Ω (z t, lam t) * lam' t =
      (∑' m, modeH (μ m) (ωQ m) (X₁ m b) (X₂ m b) (P₁ m b) (P₂ m b) +
        receiverH κ ω (z b) (p b) + U Ω (JQ X₁ X₂ P₁ P₂ b) (z b, lam b)) -
      (∑' m, modeH (μ m) (ωQ m) (X₁ m a) (X₂ m a) (P₁ m a) (P₂ m a) +
        receiverH κ ω (z a) (p a) + U Ω (JQ X₁ X₂ P₁ P₂ a) (z a, lam a))) ∧
    -- (iv)
    (JQ X₁ X₂ P₁ P₂ t₀ = 0 → ∀ t ∈ I, U Ω (JQ X₁ X₂ P₁ P₂ t) (z t, lam t) = 0 ∧
      Fz Ω (JQ X₁ X₂ P₁ P₂ t) (z t, lam t) = 0 ∧
      HasDerivAt (fun s => receiverH κ ω (z s) (p s)) 0 t ∧
      ∀ (ζ : ℝ) (lamε : ℝ → ℝ) (ε : ℝ), HasDerivAt (fun ε => U Ω (JQ X₁ X₂ P₁ P₂ t) (ζ, lamε ε)) 0 ε)
```

The only change from the proposed text in each is (iv)'s last line (the setting clause), and in choice A the two binder lines. The clause holds at J_Q(t) = 0 because U is J·Ω (proved in scratch for every ζ, setting map and ε: `check_setting_clause`, no `sorry`). The definitions (`modeH` to `Fz`, `JQ`) are unchanged. Rule 9: the correction adds a clause the card asks; nothing is weakened.

### 4.2 OV-DEF, corrected

The `PairingData` block becomes (sha256 `04fc82fdd5d5ef65cafa41fb9bf069ee3623d1d09cd178ce1a591e51bb24852b`):

```lean
structure PairingData (D E : Type*) [MeasurableSpace D] (W : D → Type*)
    [∀ y, AddCommGroup (W y)] [∀ y, Module ℝ (W y)] where
  proj : D → E
  form : ∀ y, LinearMap.BilinForm ℝ (W y)
  form_symm : ∀ y, (form y).IsSymm
  vol : Measure D
```

`PairingData.density`, `PairingData.onRegion`, `PairingData.pairing`: unchanged (their hashes as the row's). The row's joined hash (its `sha256_method`) becomes `392fe606b48594410e457ccb12c53e8a40ca7096bf8c2debaf6cd81d9281d445` (both `sha256_full` and `sha256`). Rule 9: the type is now the card's (every form symmetric, (D4)); the proposed type admitted non-symmetric forms the card excludes. No statement on file or proposed uses a non-symmetric PairingData.

### 4.3 R238 `overlap_factorizes`: `factorData`, corrected

The statement text is unchanged (sha256_full and sha256 `803fc556a81d49e9972fbb180f26e0fb977210a1ed8d7c11c5a1c3546e4e1e65`). Its definition `factorData` gains the field's proof (sha256 `0aba90e43ab177fa278b1e4d3683680b8be95508fde612d3116102d68c856883`; the proposed block is this one without the three `form_symm` lines, checked):

```lean
noncomputable def factorData (𝕜 : Type*) {X Y V : Type*} [RCLike 𝕜] [MeasurableSpace X]
    [MeasurableSpace Y] [NormedAddCommGroup V] [InnerProductSpace 𝕜 V] [Module ℝ V]
    [IsScalarTower ℝ 𝕜 V] (ν : Measure X) (μ : Measure Y) :
    PairingData (X × Y) X (fun _ => V) where
  proj := Prod.fst
  form := fun _ => LinearMap.mk₂ ℝ (fun v w => RCLike.re (inner 𝕜 v w))
    (fun v₁ v₂ w => by simp only [inner_add_left, map_add])
    (fun c v w => by
      simp only [RCLike.real_smul_eq_coe_smul (K := 𝕜) c v, inner_smul_left, RCLike.conj_ofReal,
        RCLike.re_ofReal_mul, smul_eq_mul])
    (fun v w₁ w₂ => by simp only [inner_add_right, map_add])
    (fun c v w => by
      simp only [RCLike.real_smul_eq_coe_smul (K := 𝕜) c w, inner_smul_right,
        RCLike.re_ofReal_mul, smul_eq_mul])
  form_symm := fun _ => LinearMap.BilinForm.isSymm_def.mpr fun v w => by
    simp only [LinearMap.mk₂_apply]
    exact inner_re_symm (𝕜 := 𝕜) v w
  vol := ν.prod μ
```

Proved in scratch on the corrected OV-DEF with the proof as proposed, unchanged (CF6_Overlap.lean, under GeometryWhereWhenWhat's import and namespace).

## 5. The 15 rows

| # | Row | Statement | Against card, derivation, proved text | G3, G4 | Member (compiled) | Root, module | Verdict |
|---|---|---|---|---|---|---|---|
| 1 | R523 | `uniform_turning_receiver` | NARROWER than the card in (iv) (section 0); otherwise SAME: countable modes, open preconnected I with t₀, C¹ Ω, C¹ setting, the summable class; the draft's finite global text is the instance ι finite, I = ℝ, t₀ = 0; `hJsum`, `hHsum` not needed for truth (point 3); `ω` any (the SPEC's SC2) | GENERAL | one mode, all data 0, Ω ≡ 0, λ ≡ 0, I = ℝ | ROOT-L, new `Patterns/Stage1/SpaceChargeCoupling.lean`; its imports (Quarks.Core.Types, Quarks.Up.ChargeCoupling, Patterns.Analysis.Receivers) compile the text. The Stage1 modules use `namespace Stage1.<Module>`; the proposal's `SpaceChargeCoupling` departs from that (no effect on the hash) | **FREEZE AFTER CORRECTION** |
| 2 | R555 | `channel_filling` | SAME as the card, WIDER in the class (every infinite discrete subgroup K of every finite-dimensional E; the dual of every lattice of rank D ≥ 1 is one); every card output a conjunct; the draft's D = 1 text the instance E = ℝ, K = ℤ (its enumeration monotone in \|n\|, its frequency the same) | GENERAL (2π from the mathematics) | E = ℝ, K = ℤ, 2j + 1 = 1, N = 2, constants 1 | ROOT-L, AttrExclusion.lean (`Stage1.AttrExclusion`): compiled under its imports; no name clash | **FREEZE AS PROPOSED** |
| 3 | R220 | `modal_energy_sum` | point 1 | GENERAL on c2's class | one-mode Form, IsMember proved, φ = 1, φ̇ = 2 | ROOT-L, ObjectGeometry.lean with `open FreezeGeoDefs` (point 1) | **FREEZE AS PROPOSED** |
| 4 | R238 | OV-DEF (definitions) | lacks the card's `form_symm` (point 2) | DEFINITIONS, GENERAL | `factorData` | ROOT-L, GeometryWhereWhenWhat.lean, before R238: compiled under its import | **FREEZE AFTER CORRECTION** |
| 5 | R238 | `overlap_factorizes` | point 2; statement SAME as its draft card, proved | GENERAL | one-point X, Y, 𝕜 = V = ℂ, any L² data | the same module, after OV-DEF | **FREEZE AFTER CORRECTION** (definition `factorData` only) |
| 6 | R263 | `joinedRods_toMatrix` | card R263 steps 2, 3, every orthonormal basis | GENERAL (every finite dimension) | every orthonormal basis with L the joined rods (joinedRods_det's own L) | ROOT-G, ScaleRods.lean, public where it stands | **FREEZE AS PROPOSED** |
| 7 | R263 | `joinedRods_heldMetric` | STRONGER than row index 374 (point 4) | GENERAL in its allowed case (Fin 3); instance of row 6 | the module's `example` (three coordinates) | the same | **FREEZE AS PROPOSED**; row index 374 replaced |
| 8 | R210 | `zero_interval_passing_flat` | REV-LEAN-5L-2 N1: R210's conclusion on K-c's class; check A done here (point 4; proof read: the shift by (c\|t₀\|/‖u‖)·u across u keeps the pairing by R190, its norm is c\|t₀\|, so the interval is 0 and d = 2c\|t₀\|; axioms standard) | GENERAL (a general counterexample, PROOF_GATE 5a); Space is the allowed three coordinates, unused by the proof | one-mode packet (k = 0), u = e₀, c = 1, t₀ = 0, η = ‖pairing 0 0‖ | ROOT-L, CMS (with the PairingShift import) | **FREEZE AS PROPOSED**; R210 kept as its instance |
| 9 | R652 | `separate_readings_match` | STRONGER than row index 326 (card C2 without the unused instance) | GENERAL (every K) | zeros; the fourth clause at K = ℕ | ROOT-L, SeparateReadings.lean (the proof's `intro` changes, point 4) | **FREEZE AS PROPOSED**; row index 326 replaced |
| 10 | R376 | `share_split_identity` | FROZEN row 134, unchanged | GENERAL | e := a·w | CMS, public where it stands | **FREEZE AS PROPOSED** |
| 11 | R192 | `read_step_motion` | FROZEN row 123, unchanged; G2 note (point 5) | GENERAL in the allowed case | n unit, γ = 1, β = 0, c = 1 | CMS, public where it stands | **FREEZE AS PROPOSED** |
| 12 | R213 | `d_le_dist` | FROZEN row 306, unchanged | GENERAL | c = 1, any two points | ROOT-L, new GranularityTheGrainChains.lean (point 6) | **FREEZE AS PROPOSED** |
| 13 | R213 | `distinguishable_times` | FROZEN row 304, unchanged | GENERAL | one-mode packet, η = 0, S = {0} | the same | **FREEZE AS PROPOSED** |
| 14 | R213 | `distinguishable_placements` | FROZEN row 305, unchanged | GENERAL | the same, c = 1 (ReadInside holds: k = 0) | the same, after `d_le_dist` | **FREEZE AS PROPOSED** |
| 15 | R226 | `odds_join_iff_filtered` | FROZEN row 313, unchanged | GENERAL | k = n = 1, h = id (meets the three chance premises), V = p = w = vol = 1 | ROOT-L, WfBornRule.lean (point 6) | **FREEZE AS PROPOSED** |

Rows 1 to 4 of the proposal's table number from 1 here; the proposal's `index_in_proposal` is this number minus 1 (in the JSON).

## 6. For the project manager (nothing changed here)

1. Apply the three corrections (section 4): R523's (iv) clause, with choice B or A on `hJsum`, `hHsum`; OV-DEF's `form_symm`; `factorData`'s proof of it.
2. R220: add the row's `context` (point 1); before its card moves to `proof_cards\`, its gate line 8 reads "equal on c2's class, wider in 𝕜". The pages' b_j formula and G-c's "exactly when" (point 1) are page items.
3. The writer's notes: R652's `intro` (point 4); ScaleRods' docstring and card R263 step 6 (point 4); R210's proof as the instance call in place of R5L2-10's step 3 (point 4); R226's import and opens (point 6); R220's `open FreezeGeoDefs`.
4. SPEC e1 (v) to (vii) (`uniform_turning_receiver_readings`): no row holds them (point 7).
5. R238's twin in FreezeGeoDefs.lean: cited as frozen nowhere; drop or re-point it at R212's next re-freeze (point 2).

## 7. Premises, laws, and the working rules

- **Premise table:** every statement checked here is mathematics; its physical premises enter as hypotheses or definitions with their sources' labels, as the proposal's `premises` fields give them: R523: EQP2, EQP3, EQP4 (UNTRACED), the electric Form H_m (UNTRACED), Hamilton's equations as the evolution (IMPORT), J_m = det(X_m, P_m) (DEFINITION, DEF Q-1), A3.1 for the total (AXIOM), λ an external setting (UNTRACED); R555: EX-P14 (UNTRACED, the hypothesis `EX_P14`); R220: QUAD (UNTRACED, the class), IsMember (a hypothesis); R238: FACTOR (GEO-X-11, UNTRACED, `hA`, `hB`); R210's widening: A3, A4 inside `Pass` (UNTRACED); R213: A3's time part, A4's test, CB-INSIDE (UNTRACED); R226: the three chance premises (UNTRACED) and PhysVolOfOption. Labels checked against the cards and source docstrings: unchanged. **Laws introduced by this check: none. Unreviewed laws or imports a verdict here rests on: none** (each verdict rests on the mathematics and the Lean runs; Hamilton's equations are R523's own hypothesis, IMPORT, named).
- **Rule 8:** R263's two rows are in the gr root: the matrix of the joined rods, whose factor Γ is the bridge `bridge_between_two_places` derives; neither assumes one clock rate or one amount of energy for every observer, and dropping `hn`, `hΓ` only widens it. `zero_interval_passing_flat` widens the general counterexample to P-INT (one interval read the same by every reading as the carrier of the least step): the burden is on that premise, on a wider class now. Nothing here places a causal boundary, carries one number for the amount of energy between observers, or uses an approximation.
- **Rule 9:** this check weakens nothing. Correction 1 adds the clause the card asks; correction 2 makes the definition the card's; correction 3 follows from 2. The narrowing of R220 to c2's class is the gate's, told in point 1 with each respect named. Unused hypotheses: `hJsum`, `hHsum` (point 3, kept on a stated reason, the stronger text given); R555's `hC` is used only by its last conjunct (needed there).
- **Rule 12:** G3, G4 read on all 15: no special place; the numbers are those the mathematics produces (2π; the pair `Fin 2` of a mode's position and velocity) or the allowed one-time-and-three-distance case (`Fin 3`, `Space`). Members are not worked examples: they show the hypotheses can be met, carry no result and appear in no document.
- **Words:** WORDS.md held; nothing here says the internal spaces are orthogonal or that they are not.

## 8. For the author

Nothing is asked. B10 stays his; the two root decisions do not wait on it (point 6).

## 9. Tokens

About 230,000 tokens (estimated from the session; the harness's own count is not visible to this agent).
