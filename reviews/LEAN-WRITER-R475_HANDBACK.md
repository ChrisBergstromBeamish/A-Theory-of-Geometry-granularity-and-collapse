**State: DONE, PROVED, Sun 6 December 2026, 21:50 to 22:59 PST (by `date`), on the 2026 Laptop.** LEAN-WRITER-R475, the one Lean writer of `LEAN\patterns` for R475 `roundLaplacian_eq_hopf_operator` (FROZEN.json index 341; card `proof_cards/R475_LAPLACE-BELTRAMI.md`). THEORY_COMMON read; PHYSICS_RULES (handed at start), PROOF_GATE, PRE_PROOF_GATE (whole; its last section applied), template T4 of THEORY_STEP_BRIEFS with the model LEAN-W3_MESSAGE, WORDS.md and COMMON_RULES' Words read; part 4's hand-back read (section 2 in full). GR_PROMPT.md not needed (pure mathematics: no conservation, clock rate, gravity or causal boundary). **The statement is proved exactly as frozen**, in the new module `Patterns/Spaces/Spin/HopfCoordinates.lean`: hashes equal, one `lake build` of that module only (exit 0), `leanchecker` exit 0, axioms `propext`, `Classical.choice`, `Quot.sound` only. FROZEN.json not edited (rows in section 5). State file: `reviews\LEAN-WRITER-R475_STATE.md`; work: `reviews\LEAN-WRITER-R475_work\`; scratch: `LEAN\patterns_codex2\lean_writer_r475\`.

# LEAN-WRITER-R475 · hand-back

## 0. In brief

- **Statement:** the frozen text, character for character. `tools\freeze_hash.py`'s own functions on the root file: `sha256_full` equal (`d4a6a8af…373f`) and `sha256` (v1) equal; the definition block `hopfLaplacian` recomputes equal to the row's (`ae04cd20…d01d3`) and is byte-equal to its text (`check_hash.py`, `check_hash_root.json`). The only theorem `freeze_hash.py` sees in the file is the row's (every other declaration is `private`).
- **Build:** `lake build --no-build` on the imports first: "All targets up-to-date". Then one `lake build Patterns.Spaces.Spin.HopfCoordinates --log-level=error`: exit 0, 21 s, only this module built (`build_run.txt`). Scratch elaboration of the same text: 0 errors, 0 warnings.
- **Kernel checker:** `lake env leanchecker Patterns.Spaces.Spin.HopfCoordinates`: exit 0, no message, 29 s (`leanchecker_run.txt`).
- **Axioms:** `#print axioms` (scratch `Axioms.lean` importing the built module; `axioms_output.txt`): `[propext, Classical.choice, Quot.sound]` for the theorem and for `hopfLaplacian`. No `sorryAx`.
- **Forbidden tokens:** none of `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `implemented_by`, `set_option` in the file (every declaration fits the default heartbeats).
- **Pseudo code (msg_1463):** the card's six steps stand word for word in the theorem's docstring (cut from the card by `compose.py`), above the statement; the proof's comments name the steps.
- **Other checks:** `project\tools\check_L.py`: REGION 0 (two FORMULA hits are the label "ROOT-L"; `check_L.md`). `project\tools\check_words.py`: one hit, "the chain rule", inside the card's pseudo code, which is copied word for word (`check_words.txt`); my own sentences were reworded to avoid it.
- **Tokens:** about 170,000 of context (an estimate; the harness's own count is not visible to me).

## 1. The file (new; no existing file of the root changed)

| Module (root path) | Row | Lines | sha256 | Namespace |
|---|---|---|---|---|
| `Patterns/Spaces/Spin/HopfCoordinates.lean` | R475 (WRITE) | 931 | `4a9de1848d158b310ad2c2ddc0adbf3863d12b8ca96ae9f2c4e9ad4fdb284249` | `Patterns.Spaces.Spin.HopfCoordinates` (with `open FreezeGeoDefs`, as `Squashed.lean` of the same folder) |

Imports: `Mathlib`, `Patterns.Stage1.FreezeGeoDefs` (the frozen `hopf`, `sphereBox`, `sphereMeasure`, `sphereAdmitted`, `dEta`, `dAlpha`, `dBeta`, `sphereDensity`, `sphereGrad`; byte-equal to the freeze scratch's lines, checked by `diff`), `Patterns.Spaces.Spin.Bridge` (`SpaceSpin.roundLaplacian_eq_ambient`, `SpaceSpin.E4`, `inner_toLp`, `finrank_E4`; and through it `Laplacian.lean`'s `roundLaplacian`, `hopfChart_S3`). Lakefile and root import files: no change (the module lies under `Patterns`). The file was composed by `compose.py` (in the work folder) from the scratch proof, FROZEN.json's statement and definition text, and the card; elaborated in scratch; copied to the root with no-clobber and checked equal byte for byte (`cmp`).

Full Lean name: `Patterns.Spaces.Spin.HopfCoordinates.roundLaplacian_eq_hopf_operator` (line 905); the frozen definition `Patterns.Spaces.Spin.HopfCoordinates.hopfLaplacian` (line 47).

## 2. The proof

**Conjunct (1)**, `Δ_K F = L_g (F ∘ hopf)` at every point with 0 < η < π/2. In any complex normed space with two vectors u₁, u₂, the chart hc = cos η·w1 + sin η·w2 (w1 = e^{iα}u₁, w2 = e^{iβ}u₂) has ∂_η hc = hη, ∂_η hη = −hc, ∂_α hc = cos η·eA, ∂_α eA = −w1, ∂_β hc = sin η·eB, ∂_β eB = −w2 (eA = i·w1, eB = i·w2). With the derivatives of a composition along a curve, once and twice, `hopfLaplacian_comp` gives L_g(F ∘ hc) = D²F(hη, hη) + D²F(eA, eA) + D²F(eB, eB) − 3 DF(hc)(hc) at every interior point (the hη coefficients cancel: `match_scalars`, `field_simp`, sin²η + cos²η = 1). In `E4 = ℂ² ≅ ℝ⁴`, {hc, hη, eA, eB} is an orthonormal basis (`hopfFrame_orthonormal`), so Mathlib's `InnerProductSpace.laplacian_eq_iteratedFDeriv_orthonormalBasis` gives Δ_{ℝ⁴}F − D²F(z, z) = the three Hessian terms, and `SpaceSpin.roundLaplacian_eq_ambient` (Bridge.lean) closes it. F is carried to E4 as F ∘ ofLp (C² at every point of S³ by `hF`, `hU`, `hSU` and the continuous linear equivalence `PiLp.continuousLinearEquiv`).

**Conjunct (2)**, Green's identity 𝔮(G ∘ hopf, Ψ) = −∫⟨L_g(G ∘ hopf), Ψ⟩ dμ_S for every G of class C² and every admitted Ψ = K ∘ hopf (K of class C¹). **The singular faces (the card gives no approach for them; the one taken keeps the statement as frozen, with no limit):** the faces η = 0 and η = π/2 of the frozen box have Lebesgue measure zero (`Measure.restrict_congr_set Ioo_ae_eq_Icc` through `Measure.prod_restrict`), so both integrals are taken over the open box (0, π/2) × (0, 2π] × (0, 2π] with the density sin η cos η/(2π²) (`integral_withDensity_eq_integral_toReal_smul`). There every singular factor cancels: ∂_α(G ∘ hc) = cos η·DG(eA) and ∂_β = sin η·DG(eB) cancel cos⁻²η and sin⁻²η; the density cancels (sin η cos η)⁻¹. Both integrands are then continuous on all of ℝ³, hence integrable on the bounded box, and their sum is (2π²)⁻¹(∂_η⟨sin η cos η DG(hη), Ψ⟩ + sin η ∂_α⟨DG(eA), Ψ⟩ + cos η ∂_β⟨DG(eB), Ψ⟩) at every point (`pair_sum`). Fubini (`integral_prod`, `integral_prod_symm`) and the fundamental theorem of calculus (`intervalIntegral.integral_eq_sub_of_hasDerivAt`) give zero for each part: sin η cos η vanishes at η = 0 and π/2, and the α, β end values agree (e^{2πi} = 1).

**The lemmas written** (all `private`, each with a docstring; the brief's "general lemma in the same module"; general in the space `E`, its two vectors, the value space `V`, the functions):
- The chart and its derivatives: `w1`, `w2`, `hc`, `hη`, `eA`, `eB`; `hasDerivAt_exp_smul`, `hasDerivAt_hc_eta`, `hasDerivAt_hη_eta`, `hasDerivAt_w1_alpha`, `hasDerivAt_w2_beta`, `hasDerivAt_hc_alpha`, `hasDerivAt_hc_beta`, `hasDerivAt_eA_alpha`, `hasDerivAt_eB_beta`.
- Calculus: `hasDerivAt_fderiv_apply` (the derivative of s ↦ DF(γ s)(v s) along a curve, from Mathlib's `HasFDerivAt.comp_hasDerivAt` and `HasDerivAt.clm_apply`), `hasDerivAt_comp_curve`; `dEta_comp`, `dAlpha_comp`, `dBeta_comp`; `hasDerivAt_etaTerm`, `hasDerivAt_alphaTerm`, `hasDerivAt_betaTerm`.
- **Mathlib gap filled (no Laplace–Beltrami operator in Mathlib, the audit's gap):** `hopfLaplacian_eq`, `hopfLaplacian_comp` (the coordinate operator as the trace of the Hessian on the chart, every complex normed space, every complex inner product space of values), `hopfFrame_orthonormal` (the orthonormal frame of ℝ⁴ at every point of the chart), `round_eq_hopf_interior` (conjunct (1)); and **Green's identity on the round three-sphere in Hopf coordinates** `green_hopf` (conjunct (2), every C² G and C¹ K, values in every complex inner product space), with its parts `openBox`, `restrict_sphereBox`, `integral_sphereMeasure`, `integrableOn_openBox`, `integrableOn_square`, the three Fubini slice lemmas `integral_openBox_eq_zero_eta/alpha/beta`, `integral_Ioo_eq_zero`, `integral_Ioc_eq_zero`, the integrand definitions `gradPair`, `etaD`, `alphaD`, `betaD`, `lapPair`, `etaJ`, `alphaJ`, `betaJ`, `scalar_S1` to `scalar_S3`, `sphereGrad_eq_openBox`, `integral_lap_eq_openBox`, `pair_sum`, the continuity lemmas, `integral_etaJ/alphaJ/betaJ`, the periodicity lemmas.
- E4 and the frozen `hopf`: `v₁`, `v₂`, `ofLp_hc`, `ofLp_hη`, `ofLp_eA`, `ofLp_eB`, `inner_E4`, `hopf_norm`, `hopfLaplacian_comp_E4`, `hopfBasis_span`, `hopf_eq_hc`, `inner_rsmul_left/right`.
- Reused from the root: `SpaceSpin.roundLaplacian_eq_ambient`, `SpaceSpin.inner_toLp`, `SpaceSpin.finrank_E4`, `SpaceSpin.hopfChart_S3`.

## 3. Against the card (msg_1463: a step not followed is reported against its card)

- Steps 1, 2, 3 followed (step 2 by the call of `roundLaplacian_eq_ambient`; step 3 with `HasFDerivAt.comp_hasDerivAt` and the derivatives of cos, sin, exp).
- Step 4 followed; the orthogonality is proved for the frame {z, ∂η, (cos η)⁻¹∂α, (sin η)⁻¹∂β} directly (`hopfFrame_orthonormal`); the three velocities' part alone is on file as `SpaceSpin.hopf_chart_metric` (it lacks the normal z and the normalisation, so it is cited in the docstring, not called). The algebra uses `match_scalars`, `field_simp`, `linear_combination` with `Real.sin_sq_add_cos_sq`.
- Step 5 done another way in its lemma: in place of `intervalIntegral.integral_mul_deriv_eq_deriv_mul` (a product of scalars), the fundamental theorem of calculus `intervalIntegral.integral_eq_sub_of_hasDerivAt` on the inner product, with `HasDerivAt.inner` (the values are in a complex inner product space `V`); `MeasureTheory.integral_prod` as named, with `integral_prod_symm`. The singular faces: as section 2.
- Step 6 (R275's eigen relation, R473's step 2 use it): uses, not done here (they would change other files; R473 is already proved without R475, part 4's hand-back section 4).
- The card's Output (2) reads "Φ, Ψ admitted"; the frozen statement is the narrower form CHECK-FREEZE-5 recorded (Φ = G ∘ hopf with G of class C²); proved as frozen.
- The character conditions on G and on Ψ (the frozen hypotheses) are not used by the proof: Green's identity holds for every C² G and C¹ K. They stay in the statement (rule 9: no hypothesis dropped).

## 4. Members of the class (T4)

In words (no `example` added): conjunct (1) with U = the whole space and F = 0 (both sides 0), or any polynomial in z, z̄; conjunct (2) with V = ℂ, k = 0, G = 0, Ψ = 0. The card's test case (f = cos η e^{iα}, both sides −3f) is an instance of conjunct (1) at F(z) = z₁; it is not written as a Lean `example`. Gate G8: N = 1 general (the row), S = 0, W = 0, T = 0; every other declaration is a private step.

## 5. Row for the project manager (FROZEN.json: state `frozen` → `proved`)

FROZEN.json was not edited. Row index 341 (R475) can be set to `proved`, `file_placed` `LEAN/patterns/Patterns/Spaces/Spin/HopfCoordinates.lean:905`; the machine-readable entry, in the fields of `LEAN-WRITER-5L-4_work\rows.json`, is `reviews\LEAN-WRITER-R475_work\rows.json` (`module_differs: false`; `definitions_equal: {hopfLaplacian: true}`). With it, every row of stage 1's ROOT-L parts is proved or placed.

## 6. For the project manager to decide

1. The row's state in FROZEN.json (section 5).
2. `check_words.py`'s one hit is "the chain rule" in the card's pseudo code, copied word for word as the gate requires; changing it would mean updating the card first.
3. An independent review of the new module (T5), and its physics derivation (T6), are still to come; the status is PROVED, REVIEW PENDING.

**For the author:** nothing.

## 7. Rules

- **No statement changed:** the frozen text and the frozen definition block, by hash and byte for byte. No hypothesis added or dropped; the proof is at the frozen strength (rule 9: nothing weakened).
- **Rule 7 (premises and labels):** mathematics only. Premise table: the hypotheses of the statement (F of class C² on an open set containing S³; G of class C²; the character conditions; Ψ admitted), each MATH, carried in the statement; the frozen definitions `hopf`, `sphereMeasure`, `sphereAdmitted`, `sphereGrad`, `hopfLaplacian` (DEFINITION, frozen) and `SpaceSpin.roundLaplacian` (DEFINITION, the root's). Law list: none. Imports of established physics: none.
- **Rule 8:** no clock rate, no causal boundary, no place singled out; general relativity's premises are not touched by this mathematics.
- **Rule 10:** no rule offered. **Rule 11:** no number computed.
- **Rule 12 (PROOF_GATE):** every quantifier of the statement is general (every C² F, every interior point of the chart, every k, V, G, Ψ); no `L` as a region (check_L: REGION 0).
- **Never list:** no whole-root `lake build`; no existing module, card, page, register or FROZEN.json edited; nothing written in `patterns_codex`, in `gemini`, or in `patterns_codex2` outside `lean_writer_r475\`; the reviewer REV-LEAN-5L-4's folder not touched; nothing pushed; no sub-agent; no Codex; no Downloads folder; no recursive search from the home folder or a drive root. Read: the brief's files (THEORY_COMMON, PROOF_GATE, PRE_PROOF_GATE, LEAN-W3, the T4 section, WORDS, COMMON_RULES' Words) in full; the card; part 4's hand-back; the frozen scratch's definitions and statement; the needed parts of `Laplacian.lean`, `Bridge.lean`, `Squashed.lean`, `Members.lean`, `FreezeGeoDefs.lean`; Mathlib by name.
