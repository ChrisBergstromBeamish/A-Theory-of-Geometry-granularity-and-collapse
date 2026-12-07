**State: DONE, PROVED, Sun 6 December 2026 22:59 PST (by `date`), on the 2026 Laptop.** LEAN-WRITER-R475, the one Lean writer of `LEAN\patterns` for R475 `roundLaplacian_eq_hopf_operator` (FROZEN.json index 341; card `proof_cards/R475_LAPLACE-BELTRAMI.md`). THEORY_COMMON read. The new module `Patterns/Spaces/Spin/HopfCoordinates.lean` is in the root: hashes equal, `lake build` of that module exit 0, `leanchecker` exit 0, axioms the three standard ones. Hand-back: `reviews\LEAN-WRITER-R475_HANDBACK.md`. Nothing left to do in this run.

# LEAN-WRITER-R475 · state file

## Where things are

- Scratch: `LEAN\patterns_codex2\lean_writer_r475\`.
- Work: `reviews\LEAN-WRITER-R475_work\` (rows.json at the end).
- Target module (new): `LEAN\patterns\Patterns\Spaces\Spin\HopfCoordinates.lean`.
- Frozen statement: FROZEN.json row 341; frozen scratch `LEAN\patterns_codex2\freeze_prep_5\FP5_Geo.lean:1299` (context: `namespace FreezeGeoDefs`, `open MeasureTheory`, `open scoped ComplexConjugate`); its definition block `hopfLaplacian` (FP5_Geo.lean:1291) is frozen with the row.
- The frozen Geometry definitions in the root: `Patterns/Stage1/FreezeGeoDefs.lean` (namespace `FreezeGeoDefs`; `hopf`, `sphereBox`, `sphereMeasure`, `sphereAdmitted`, `dEta`, `dAlpha`, `dBeta`, `sphereDensity`, `sphereGrad`: byte-equal to FP5_Geo.lean lines 430 to 533, checked by diff).
- `SpaceSpin.roundLaplacian`: `Patterns/Spaces/Spin/Laplacian.lean:113`; `SpaceSpin.roundLaplacian_eq_ambient`: `Patterns/Spaces/Spin/Bridge.lean:175`.

## The plan (mathematics, checked by hand before Lean)

Generic setting: `E` a complex normed space (with its real structure and `IsScalarTower ℝ ℂ E`), two vectors u₁, u₂; w1 = e^{iα}u₁, w2 = e^{iβ}u₂; the chart hc = cos η·w1 + sin η·w2; ∂_η hc = hη = −sin η·w1 + cos η·w2, ∂_η hη = −hc; ∂_α hc = cos η·eA, eA = i·w1, ∂_α eA = −w1; ∂_β hc = sin η·eB, eB = i·w2, ∂_β eB = −w2. Both `hopf` (in ℂ × ℂ, u = (1,0), (0,1)) and the point of `E4` (u = toLp ![1,0], toLp ![0,1]) are this chart.

- Conjunct (1): L_g(F∘hc) = D²F(hη,hη) + D²F(eA,eA) + D²F(eB,eB) − 3 DF(hc)(hc) at 0 < η < π/2 (the E_η coefficients cancel: checked by `match_scalars`, `field_simp`, sin² + cos² = 1). `{hc, hη, eA, eB}` is an orthonormal basis of E4, so Mathlib's `laplacian_eq_iteratedFDeriv_orthonormalBasis` gives Δ_{ℝ⁴}F − D²F(z,z) = the three Hessian terms, and `SpaceSpin.roundLaplacian_eq_ambient` (Bridge.lean) closes it.
- Conjunct (2): integration by parts on the box with the singular faces handled by WRITING THE INTEGRANDS WITHOUT THE SINGULAR FACTORS: on the open box (0 < η < π/2; the faces η = 0, π/2 have measure zero, and the box's Icc in η is replaced by Ioo, `Measure.restrict_congr_set Ioo_ae_eq_Icc` through `Measure.prod_restrict`), w·sphereDensity = E1 and w·⟨L_gΦ, Ψ⟩ = E2 with E1, E2 continuous on all of ℝ³ (dα Φ = cos η·DG(eA), dβ Φ = sin η·DG(eB) cancel the cos⁻², sin⁻²; the density sin η cos η cancels (sin η cos η)⁻¹). E1 + E2 = (2π²)⁻¹(∂_η⟨sin η cos η DG(hη), Ψ⟩ + sin η ∂_α⟨DG(eA), Ψ⟩ + cos η ∂_β⟨DG(eB), Ψ⟩) everywhere; each of the three integrates to 0 by Fubini (`integral_prod`, `integral_prod_symm`) and the fundamental theorem of calculus (`intervalIntegral.integral_eq_sub_of_hasDerivAt`): the η end values vanish (sin 0 = 0, cos(π/2) = 0), the α, β end values agree (e^{2πi} = 1). The approach for the singular faces: the card gives none for the faces; this one keeps the statement as frozen (no limit is needed: the integrands are continuous after the cancellation).

## Lemmas written (scratch `H1.lean`, each elaborated with `lake env lean`)

- Generic chart: `w1`, `w2`, `hc`, `hη`, `eA`, `eB`; `hasDerivAt_exp_smul`, `hasDerivAt_hc_eta`, `hasDerivAt_hη_eta`, `hasDerivAt_w1_alpha`, `hasDerivAt_w2_beta`, `hasDerivAt_hc_alpha`, `hasDerivAt_hc_beta`, `hasDerivAt_eA_alpha`, `hasDerivAt_eB_beta`: DONE.
- Chain rule: `hasDerivAt_fderiv_apply` (second-order chain rule along a curve, any real normed spaces), `hasDerivAt_comp_curve`: DONE.
- `dEta_comp`, `dAlpha_comp`, `dBeta_comp`: DONE.
- `hopfLaplacian_comp` (conjunct (1)'s core, any complex inner product target): DONE.
- E4: `v₁`, `v₂`, `ofLp_hc`, `ofLp_hη`, `ofLp_eA`, `ofLp_eB`, `inner_E4`, `hopfFrame_orthonormal`: DONE.
- Conjunct (1) assembled (`conj1`): DONE.
- Conjunct (2): measure lemmas (`openBox`, `restrict_sphereBox`, `integral_sphereMeasure`, `integrableOn_openBox`, the three Fubini slice lemmas, the two FTC lemmas), the integrand definitions (`gradPair`, `etaD`, `alphaD`, `betaD`, `lapPair`, `etaJ`, `alphaJ`, `betaJ`), `scalar_S1..S3`, `sphereGrad_eq_openBox`, `integral_lap_eq_openBox`, `pair_sum`, continuity, `integral_etaJ/alphaJ/betaJ`, `conj2_general`: DONE.
- The frozen statement (text from FROZEN.json) proved in scratch `H1.lean` (namespace FreezeGeoDefs): 0 errors; `#print axioms`: propext, Classical.choice, Quot.sound.
- Next: compose the module (namespace `Patterns.Spaces.Spin.HopfCoordinates`, `open FreezeGeoDefs`, helpers private, card pseudo code in the docstring), check hashes, copy to the root, one `lake build`, leanchecker, axioms, rows.json, hand-back.

## Log

- 21:55 state file written.
- 22:36 the generic chart, the chain rule, `hopfLaplacian_comp` and the orthonormal frame of E4 elaborate (0 errors, no sorry).
- 22:48 both conjuncts and the frozen theorem elaborate in scratch (`H1.lean`; backups `H1_backup1..8.lean`); axioms the three standard ones.
- 22:56 module composed (`compose.py`), 0 errors and 0 warnings in scratch, hashes equal (`check_hash.py`), copied to the root (no-clobber, `cmp` equal); `lake build Patterns.Spaces.Spin.HopfCoordinates` exit 0 (21 s); `leanchecker` exit 0; axioms checked from the built module; rows.json and the hand-back written.
