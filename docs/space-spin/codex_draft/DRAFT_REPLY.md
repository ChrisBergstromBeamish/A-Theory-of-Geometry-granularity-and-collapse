# DRAFT_REPLY · `space-spin` · S1 `round_character_harmonics` and S2 `spin_modal_waves`

**Writer.** A Claude agent (DRAFT-S3-LAPLACIAN) in Codex's place while Codex is out (msg_776). Model opus, effort xhigh. Written Sun 6 Dec 2026, about 01:36 PST (by `date`). Task file: `codex_tasks\DRAFT_TEMPLATE.md` read with {ID} = `space-spin`, {WHAT} = "the spin space: standing waves on its Form", {FILE} = `SpinS1`. Common block read: the Iron Man protocol, G.1 and G.2, the physics rules, the premise rule, the proof gate, the framing. Sources read: `docs\space-spin\SPEC.md` (S1, S2 and their Part T rows), `docs\object-geometry\SPEC.md` (c1 to c6), the fourth batch's `GeneralBatch4.lean` (`circle_modes_general`), and in the Lean root `Patterns\Finite\{Targets,Algebra}.lean`, `Patterns\Analysis\{Spin,Inertia}.lean`, `Pilot\MF\Splits.lean`, `internal-wave-speed\...\WholeEnergy.lean`. Nothing else was opened.

**Corrected by FIX-DRAFT-SPACE-SPIN, Sun 6 Dec 2026, 02:32 PST (by `date`),** with C1 to C15 of `docs\space-spin\reviews\CHECK-DRAFT-SPACE-SPIN.md`, in the checker's words. C2's bridge is proved; K1 is added as proved; the five narrowings are written in "Narrowed (rule 9)" below. The first edition's files are `SpinS1.lean.before_fix` and `DRAFT_REPLY.md.before_fix` beside these. The SPEC correction (C16) is not applied here; it is in `reviews\FIX-DRAFT-SPACE-SPIN_HANDBACK.md` for SERIES-ALIGN-11.

**Corrected by FIX-SPIN-BRIDGE, Sun 6 Dec 2026, 03:26 PST (by `date`),** with CB1 to CB9 of `docs\space-spin\reviews\CHECK-SPIN-BRIDGE.md`, in the checker's words. The checker's Lean B3 to B6 (27 theorems and lemmas, 7 definitions, 2 instances, from `CHECK-SPIN-BRIDGE_work\check_tail.lean`) is carried into the section "The bridge" word for word, with its names; only the namespace `SpaceSpin.CheckBridge` is dropped. **GAP 6 is closed:** the Pilot's leaf `round_carrier_closed` is proved (`B5d_round_carrier_closed`), existence on the Pilot's carrier as a type is proved (`B6a_existence`), and the frozen goal on that carrier holds exactly when GAP 1 does (`B6c_goal_iff_gap1`, `B6d_goal_iff_draft_gap`). The C11-5 clause (CB7) is not applied here; it is in `reviews\FIX-SPIN-BRIDGE_HANDBACK.md` for the next consistency pass. The previous edition's files are `SpinS1.lean.before_bridgefix` and `DRAFT_REPLY.md.before_bridgefix` beside these.

**Merged by MERGE-SPIN-GAP1, Sun 6 Dec 2026, 04:17 PST (by `date`),** with the tested edit of CHECK-SPIN-GAP1 §6, applied exactly. **GAP 1 is CLOSED**, by `SpaceSpin.Gap1.smoothExhaustion_proved` (HUNT-SPIN-GAP1; checked: `docs\space-spin\reviews\CHECK-SPIN-GAP1.md`). The draft's theorem `round_character_spectrum_smooth_exhaustion` keeps its name and its statement, character for character, and is now proved by `Gap1.smoothExhaustion_proved`. **The frozen goal `round_character_spectrum_goal` is discharged as frozen** on the Pilot's carrier `PCar` with operator `PL`, by `Gap1.round_character_spectrum_goal_pilot`. The stronger `Gap1.smoothExhaustion_complex` holds for every complex λ. The file has no `sorry`. The edit: the GAP docstring and the `sorry` theorem (former lines 1161 to 1190) removed; the hunt's Lean (`hunt_spin_gap1\gap1_tail.lean` lines 1 to 717, its header reworded, its `open` line fixed, its `…_closed` theorem dropped) and the proved theorem inserted after the former line 2872; the hunt's 62 other `#print axioms` lines appended to the axiom audit. The draft's line endings (CRLF) are kept. The checker's `round_character_exhaustion_poly_of_smooth` is kept, as in the tested copy (G2, G7: the project manager's choice). Not changed in the Lean (only the tested edit was applied): the module note, docstrings and comments that still call GAP 1 open or the frozen goal not discharged; they are listed for the next consistency pass in `reviews\MERGE-SPIN-GAP1_HANDBACK.md`. The previous edition's files are `SpinS1.lean.before_gap1merge` and `DRAFT_REPLY.md.before_gap1merge` beside these.

**Files.** `docs\space-spin\codex_draft\SpinS1.lean` (this edition, 3,869 lines, sha256 `f649f4801d364d55ac9803d2153f74e684d3b89146ee7d56856661c2eae732ca`, byte-identical to the compiled copy `LEAN\patterns_codex2\merge_spin_gap1\SpinS1.lean`); this reply. Checked with `lake env lean merge_spin_gap1/SpinS1.lean` and with `lake env lean` on the draft in place, both run from `patterns_codex2`, and with `leanchecker` on the oleans of both (exit 0). No `lake build`; nothing written in `patterns`, `patterns_codex` or `gemini`. (The previous editions were checked as `fix_spin_bridge/SpinS1.lean` and `fix_space-spin/SpinS1.lean`.)

## 1. The approach, and why

**Defined.** `roundLaplacian F z = Σ_{a=1}^{3} (d²/dt²) F(cos t·z + sin t·V_a(z)) at t = 0`, on `S³ ⊂ ℂ² ≅ ℝ⁴`, where `V_a(z)` is the first column of `U(z)·(iσ_a)`, `U(z) = [[z₁, −z̄₂], [z₂, z̄₁]] ∈ SU(2)`. The definition acts on every function (on a function not twice differentiable along the circles, Lean's `deriv` gives 0 by convention; every theorem that reads Δ_K as the Laplacian has a polynomial or C^∞ function). It names no polynomial, no degree and no eigenvalue.

**What makes it the round Laplacian.** At every point of `S³` the three velocities are orthonormal and tangent (`turnFrame_orthonormal`), and each circle stays on `S³` (`greatCircle_S3`); its speed is 1 and its acceleration −γ(t) is normal to `S³` (not Lean statements: both follow from `turnFrame_orthonormal` and γ'' = −γ), so these are the unit-speed geodesics of the round unit `S³`, and the definition is the trace of the Hessian along an orthonormal frame of geodesics. Each circle is `U(z)·exp(t·iσ_a)` (`greatCircle_eq_right_translation`, with `oneParam_add` the group law), so the same definition is the Casimir `Σ_a X_a²` of the left-invariant fields of `SU(2)` with the generators iσ_a: −Δ_K = 4Σ_a J_a², J_a = σ_a/2, so ℓ(ℓ + 2) = 4j(j + 1). The brief's two routes are one definition. The Hopf chart carries GEO-S-1's metric `dη² + cos²η dα² + sin²η dβ²` (`hopf_chart_metric`, `hopfVel_hasDerivAt`). The derived formula `Δ_K P = |z|²·Δ_{ℝ⁴}P − E(E + 2)P` (`roundLaplacian_polyFun` with `euclidLaplacian_polyFun`, `E` Euler's operator) is the radial split of the Laplacian of `ℝ⁴`.

**Not formalized.** The identity with the Laplace–Beltrami operator of GEO-S-1's metric, `Δ_g f = Σ_a (f ∘ γ_a)''(0)` for geodesics `γ_a` with orthonormal initial velocities, and the Casimir identity. Mathlib has no Laplace–Beltrami operator. Mathlib has the Euclidean Laplacian (`InnerProductSpace.laplacian`), from which the Pilot built the round Laplacian of the frozen goal's carrier (`Pilot.MF.Carrier.negRoundLap`); the bridge is C2 of the check. R1 of the check confirms the equality with the Laplace–Beltrami operator of GEO-S-1's metric at every one of 50 digits on five non-polynomial functions.

**The bridge, proved in this edition (C2).** For every function `F` on `ℝ⁴` twice differentiable at a point `z` of `S³`: `Δ_K F(z) = Δ_{ℝ⁴}F(z) − D²F(z)(z, z) − 3 DF(z)z`, with Mathlib's Laplacian (`roundLaplacian_eq_ambient`; the check's R1b, now in Lean). The hypothesis that `z` is on `S³` is needed: the identity holds on `S³` and fails off it (R1 of CHECK-SPIN-BRIDGE, at 50 digits). On the Pilot's carrier (degree zero, smooth off the origin) the last two terms vanish (`radial_derivs_zero`), so `Δ_K(F ∘ toLp)(z) = −negRoundLap F (z)` at every point of `S³` (`roundLaplacian_eq_negRoundLap`). One definition of the round Laplacian stands: −Δ_K and negRoundLap are proved equal at every point of `S³`, where the eigen-equations are read. The sign agrees with the eigenvalue `ℓ(ℓ + 2) ≥ 0` (R3 of CHECK-SPIN-BRIDGE). Section 2 lists what the bridge carries over, the Pilot's leaf `round_carrier_closed` among it.

**Why this route.** With this definition the eigenvalue `ℓ(ℓ + 2)` is a theorem for every degree and every winding. Its proof needs only one-variable derivatives of polynomials along curves: a chain rule for `MvPolynomial`, proved by induction. The invariance under turns holds for every function, with no smoothness assumed, because `SU(2)` carries the frame along (`act_turnFrame`).

**The analogue of `circle_modes_general`.** Its two clauses, "every nonzero solution has λ = n²" and "every n gives a solution", become `round_character_exhaustion_poly` (with `round_character_spectrum_smooth_exhaustion`, proved: an instance of `Gap1.smoothExhaustion_complex`) and `round_character_existence` (with `round_character_spectrum_smooth_existence`). The circle's profiles and their orthonormality correspond to `harmonicPiece_eigen` and `polynomial_dimension`. The value space is `ℂ`, as the Form fixes (2.1).

## 2. The register, per statement

Labels: DERIVED = a mathematical implication from the named hypotheses. The Form (`K_S = SU(2) ≃ S³`, round; GEO-S-1 to S-3, A1) is UNTRACED: it is selected, and S6 has no selector yet. Every theorem below is a statement about this Form; none uses a physical premise inside its proof. "Pure" = pure mathematics with no premise.

### S1 · the Laplacian and its eigenvalue on every polynomial

| Theorem | Spec point | Status | Premises (labels) |
|---|---|---|---|
| `hasDerivAt_eval_curve`, `deriv_deriv_eval_curve`, `circle_second_deriv`, `pt_greatCircle`, `eulerOp_apply`, `harmOp_apply` | calculus for S1 (ii) | PROVED | pure |
| `frame_moment` (the frame's second moment, every `z`) | S1 Code (1) | PROVED | pure |
| `roundLaplacian_polyFun`: `Δ_K P = 4|z|²·harmOp P − E(E P) − 2E P`, every polynomial, every `z` | S1 Code (1), (ii) | PROVED | pure |
| `S3_iff`, `turnFrame_orthonormal`, `greatCircle_S3`, `roundLaplacian_congr` | the definition is geometric; `Δ_K` reads only `S³` | PROVED (orthonormal, on `S³` and the chart's metric are Lean statements; unit speed is not a Lean statement: it follows from `turnFrame_orthonormal` in one line, not written) | pure |
| `roundLaplacian_homogeneous`: on `S³`, `Δ_K P = 4 harmOp P − ℓ(ℓ + 2)P` for every `P` homogeneous of degree `ℓ` | S1 (ii) | PROVED | pure |
| `round_harmonic_eigen`: every harmonic of degree `ℓ` has `−Δ_K Y = ℓ(ℓ + 2)Y` on `S³` | S1 (ii), every ℓ | PROVED | pure (the Form UNTRACED in use) |
| `euclidLaplacian_polyFun`: `Δ_{ℝ⁴}P = 4 harmOp P` (so the Pilot's `harmOp` is the Euclidean Laplacian over four) | "harmonic" made geometric | PROVED | pure |
| `eval_weight_scale` (every index map, every multiplicative `χ`) | tool for 3.1, 3.6 | PROVED | pure |
| `bidegree_character`, `bidegree_isHomogeneous`, `winding_character`: bidegree `(p, q)` ⇒ character `k = q − p`, degree `p + q` | 3.1, S1 (ii) | PROVED | pure |
| `harmonicPiece_eigen`: every element of `Pilot.MF.Carrier.harmonicPiece p q` has character `q − p` and eigenvalue `(p + q)(p + q + 2)` | S1 (ii) | PROVED | pure |
| `highestHarmonic_mem`: `z₂^p z̄₁^q` is harmonic of bidegree `(p, q)` for every `p, q` | **S1 (vi)** (S.EXTRA.265) | PROVED | pure |
| `round_character_existence`: for every `k ∈ ℤ`, `h ∈ ℕ`, a nonzero eigenfunction on `S³` of character `k` and eigenvalue `ℓ(ℓ + 2)`, `ℓ = |k| + 2h` | **S1 (ii)**, the ⇐ direction | PROVED | pure; calls `Pilot.MF.bideg_sum` |
| `character_integer`: a nonzero `Φ` with `Φ(z h_ξ) = e^{−iκξ}Φ(z)` has `κ ∈ ℤ` (`h_{2π} = 1` proved, no smoothness used) | **S1 (i)** (S.EXTRA.240) | PROVED | pure |
| `polyFun_contDiff` | carrier | PROVED | pure |
| `round_character_spectrum_smooth_existence` | **S1 (ii)**, ⇐, on smooth functions | PROVED | pure |
| `round_character_spectrum_smooth_exhaustion` | **S1 (ii)**, ⇒, on smooth functions | **PROVED** (formerly GAP 1; merged by MERGE-SPIN-GAP1): `Gap1.smoothExhaustion_proved k lam F hF hchar hne heig`, an instance of `Gap1.smoothExhaustion_complex` at real λ (checked: CHECK-SPIN-GAP1). Same name, same statement, character for character. Its form on the frozen goal's carrier is the same statement (`smoothExhaustion_iff_pilot`) | pure |
| `lapT_*`, `eulerOp_mem`, `harmOp_mem`, `harmOp_homogeneous`, `totalDegree_sum_le`, `sum_homogeneousComponent_le`, `homogeneousComponent_mem`, `totalDegree_le_of_top_zero`, `neg_roundLaplacian_eq_lapT` | steps of the exhaustion | PROVED | pure |
| `lapT_degree_drop`: `T − (N + 1)(N + 3)` lowers the degree | the triangular structure | PROVED | pure |
| `winding_degree_allowed`: only degrees `|k| + 2h` occur on winding `k` | S1 Code (2) | PROVED | pure; calls `spin_degree_lattice` |
| `round_character_exhaustion_poly`: on the polynomial functions of winding `k`, every eigenvalue (complex) is `ℓ(ℓ + 2)`, `ℓ = |k| + 2h` | **S1 (ii)**, ⇒, polynomial carrier | PROVED | pure |
| `PolyCharFun`, `negLapOp` (DEFINITIONS: the carrier of polynomial functions of character `k` on `S³`; `−Δ_K` on it) with `PolyCharFun.smul_apply`, `negLapOp_apply`, `negLapOp_apply_off`, `bweight_winding` | carrier | — / PROVED | pure |
| `polyChar_rcs_existence`, `polyChar_rcs_exhaustion`: the Pilot leaves `rcs_existence`, `rcs_exhaustion` on that carrier | S1 Code (3) | PROVED | pure |
| `round_character_spectrum_poly`: the proposition of `round_character_spectrum_goal` at `PolyCharFun`, through `Pilot.Split.round_character_spectrum_goal_split` | **S1 (ii)** (frozen) | NOT THE FROZEN GOAL: the goal's proposition at the carrier `PolyCharFun` (the polynomial span on S³), which the goal's docstring excludes (Targets.lean lines 43 to 44: "The eigenspace must be the geometric one, not defined as the polynomial span"). Proved there: existence, and exhaustion among polynomial eigenfunctions. The frozen goal itself is discharged as frozen on its own carrier, the Pilot's `PCar` with operator `PL`: `Gap1.round_character_spectrum_goal_pilot` (MERGE-SPIN-GAP1; the section "S1 (ii) · exhaustion on the smooth functions" below). | pure. The operator is the geometric `Δ_K`, whose negative the bridge proves equal to the Pilot's operator at every point of `S³` on the goal's own carrier; only the carrier is narrowed. |
| `doublet_test`: `√2 z̄₁`, `√2 z̄₂`, character 1, `−Δ_K Y = 3Y` | S1 Test (GEO-S-4) | PROVED, "Instance of `harmonicPiece_eigen` (this file)"; a worked example (W) at (p, q) = (0, 1), waiting for the author's yes by name | k = 1 is the occupied branch, an instance (G3) |
| `constant_test`: constants, character 0 and `−Δ_K Y = 0` | S1 Test | PROVED, "Instance of `harmonicPiece_eigen` (this file)": the proof is now K3's, which applies `harmonicPiece_eigen` at (p, q) = (0, 0); the conjunct "character 0" is added (C5); a worked example (W) at ℓ = 0 | — |
| `turn_invariant_is_constant`: a function unchanged by every `T_g` is constant on `S³` | S1 Test (`invariant_is_constant`) | PROVED, "Instance of `Patterns.Analysis.Spin.invariant_is_constant` (`Patterns/Analysis/Spin.lean`)" (called) | pure |
| `suMatrix_mem`, `suMatrix_col`, `turnFrame_eq_right_translation`, `pauli_sq`, `oneParam_add`, `greatCircle_eq_right_translation` | 3.1 `K_S = SU(2) ≃ S³`; the Casimir | PROVED | pure |
| `hopfChart_S3`, `hopf_chart_metric`, `hopfVel_hasDerivAt` | GEO-S-1's metric | PROVED | pure |
| `highestMonomial_eq`: the on-file `highestMonomial` is `z₂^p z̄₁^q` in the Hopf chart times its normalization (so `spin_highest_norm` normalizes an eigenfunction) | S1 Code (2) | PROVED | pure |

### S1 · the bridge to the frozen goal's carrier (C2; added in this edition)

| Theorem | What it carries | Status | Premises |
|---|---|---|---|
| `circle_second_deriv_C2`: along `cos t·u + sin t·v`, `(d²/dt²)F = D²F(u)(v, v) − DF(u)u` at `t = 0`, every real normed space, every `F` twice differentiable at `u` | calculus | PROVED | pure |
| `roundLaplacian_eq_ambient`: `Δ_K F(z) = Δ_{ℝ⁴}F(z) − D²F(z)(z, z) − 3 DF(z)z` at every `z` of `S³`, every `F` twice differentiable at `z` (the check's R1b). The hypothesis `S3 z` is needed: the identity holds on `S³` and fails off it (R1 of CHECK-SPIN-BRIDGE) | the Laplacian of `ℝ⁴` | PROVED | pure (Mathlib's `InnerProductSpace.laplacian`) |
| `radial_derivs_zero`: a function unchanged along the ray through `x` (`F(t·x) = F(x)` for every `t > 0`) has `DF(x)x = 0`, `D²F(x)(x, x) = 0` | degree zero | PROVED | pure |
| **`roundLaplacian_eq_negRoundLap`**: for every `k`, every `F` with `SmoothRightChar k F`, every `z` of `S³`: `Δ_K(F ∘ toLp)(z) = −negRoundLap F (z)`, so −Δ_K = negRoundLap at every point of `S³` | **the bridge** | PROVED | pure |
| `negRoundLap_eigen_iff`: on the Pilot's carrier, `−Δ_K(F ∘ toLp) = λ(F ∘ toLp)` on `S³` ⟺ `negRoundLap F = λF` at every point other than the origin, every `λ ∈ ℂ` | the eigen-equations are one | PROVED | pure |
| `rayExt_smoothRightChar`: every smooth function of character `k` on `ℂ²` gives a member of the Pilot's carrier (constant along every ray), equal to it on `S³` | the carrier | PROVED | pure |
| `pilot_round_character_existence`: for every `k`, `h`, a member of the Pilot's carrier, nonzero off the origin, with `negRoundLap F = ℓ(ℓ + 2)F` off the origin | **S1 (ii)**, ⇐, on the frozen goal's carrier (from `round_character_existence`) | PROVED | pure |
| `pilot_exhaustion_poly`: on the Pilot's carrier, every member equal on `S³` to a polynomial of winding `k` with `negRoundLap F = λF` off the origin has `λ = ℓ(ℓ + 2)` | **S1 (ii)**, ⇒, on the frozen goal's carrier among the functions polynomial on `S³` (from `round_character_exhaustion_poly`) | PROVED | pure |
| `pilot_leftTurn_eigen`: every turn carries every eigenfunction of the Pilot's operator to an eigenfunction of Δ_K on S³ with the same λ | S1 (v), first part (from `leftTurn_eigen`) | PROVED, "Instance of `leftTurn_eigen` (this file)" | pure |
| `B3a_turn_in_carrier` (B3a of CHECK-SPIN-BRIDGE): for every `k`, every member `F` of the Pilot's carrier and every `g ∈ SU(2)`, `T_g F` is a member of the Pilot's carrier; `B3b_pilot_turn_eigen` (B3b): `negRoundLap (T_g F) = λ T_g F` at every `x ≠ 0` (with `leftTurnE`, `act_contDiff`, `act_smul`, `act_ne_zero`) | S1 (v), first part, on the Pilot's carrier in the Pilot's form (CB2) | PROVED (carried word for word) | pure |
| `SmoothExhaustion`, `PilotSmoothExhaustion` (DEFINITIONS: GAP 1 in the draft's form and on the frozen goal's carrier, off the origin; by `B6c_goal_iff_gap1` the second is also the leaf `rcs_exhaustion` on the carrier type, the origin included); `smoothExhaustion_of_pilot`, `pilotExhaustion_of_smooth`, `smoothExhaustion_iff_pilot` | **GAP 1 is one statement on the two carriers** | PROVED (the equivalence). GAP 1 itself is now proved in both forms (`Gap1.smoothExhaustion_proved`, `Gap1.pilotSmoothExhaustion_proved`; MERGE-SPIN-GAP1) | pure |
| `B4a_laplacianWithin_rot` (B4a): Mathlib's Laplacian within `{y ≠ 0}` commutes with `x ↦ e^{iξ}x` at every `x ≠ 0`, for every function, no smoothness (from Mathlib's `ContinuousLinearEquiv.iteratedFDerivWithin_comp_right`, `Mathlib/Analysis/Calculus/ContDiff/Basic.lean` line 430, with the Laplacian's formula in any orthonormal basis); `B4b_negRoundLap_char` (B4b): the character clause of `round_carrier_closed` at every `x ≠ 0`; `B4c_negRoundLap_degree_zero`, `B4d_negRoundLap_smooth`: the degree-zero and smoothness clauses; `B4e_round_carrier_closed_iff_origin`: the leaf holds exactly when the character clause holds at the origin | the leaf `round_carrier_closed`, off the origin (CB3) | PROVED (carried word for word) | pure |
| `B5a_laplacianWithin_punctured` (B5a): for every `F`, Mathlib's Laplacian within `{y ≠ 0}` is Mathlib's Laplacian of `ℝ⁴` at every point, the origin included; `B5b_laplacian_zero_of_degree_zero` (B5b): for every function unchanged along every ray (no smoothness), its Laplacian at the origin is 0; `B5c_negRoundLap_zero`: `negRoundLap F 0 = 0` on every member; **`B5d_round_carrier_closed`** (B5d): **the Pilot's leaf `round_carrier_closed` holds** (with `fderivWithin_punctured`, `twoE`) | the origin; the leaf (CB3) | PROVED (carried word for word) | pure |
| `PCar`, `PL` (DEFINITIONS: the Pilot's carrier as a type, and `negRoundLap` on it, well defined by `B5d_round_carrier_closed`; with the instances `Zero`, `SMul ℝ`, `PCar.mk`, `zeroAt0`); **`B6a_existence`** (B6a): the leaf `rcs_existence` on that type; `B6b_exhaustion` (B6b): the leaf `rcs_exhaustion` on that type from GAP 1; **`B6c_goal_iff_gap1`** (B6c): `round_character_spectrum_goal PCar PL ↔ PilotSmoothExhaustion`; **`B6d_goal_iff_draft_gap`** (B6d): the same ↔ `SmoothExhaustion`, the draft's one `sorry` (with `PCar.zero_val`, `PCar.smul_val`, `PCar.mk_val`, `PCar.ext'`, `zeroAt0_mem`, `negRoundLap_congr_off`, `char_zero_of_origin`) | **the frozen goal on its own carrier, as a type, is GAP 1 and nothing else** (CB3; formerly GAP 6) | PROVED (carried word for word). With GAP 1 proved, the goal itself is discharged: `Gap1.round_character_spectrum_goal_pilot`, and the leaf `rcs_exhaustion` on that type: `Gap1.rcs_exhaustion_pilot` (MERGE-SPIN-GAP1, below) | pure |
| the steps: `toLp_greatCircle`, `realInner_comm`, `inner_toLp`, `norm_toLp_sq`, `S3_iff_norm`, `sphereFrame_orthonormal`, `finrank_E4`, `laplacian_sphere`, `unitE_eq_real_smul`, `norm_unitE`, `unitE_of_norm_one`, `negRoundLap_unitE`, `S3_ofLp_unitE`, `ray_unitE`, `toLp_ne_zero`, `rayExt_S3`, `unitE_smul_pos`, `unitE_exp_smul`, `ofLp_exp_smul`, `contDiffAt_unitE`, `cutExt_S3`, `cutExt_contDiff`, `cutExt_char` (definitions `E4`, `sphereFrame`, `sphereBasis`, `unitE`, `rayExt`, `cutoff`, `cutExt`) | steps inside the proofs above | PROVED | pure |

Results that need no bridge on the Pilot's carrier: `full_turn_sign_character` (K1) and `character_integer` hold for every function, so for `F ∘ toLp` of every member `F`; `separated_wave` holds for every eigenfunction of `Δ_K` on `S³`, so, by `negRoundLap_eigen_iff`, for every eigenfunction of the Pilot's operator.

### S1 (ii) · exhaustion on the smooth functions, and the frozen goal (merged by MERGE-SPIN-GAP1)

The section "S1 (ii), exhaustion, on the smooth functions (formerly GAP 1; HUNT-SPIN-GAP1, checked by CHECK-SPIN-GAP1)", namespace `SpaceSpin.Gap1`, carried from the hunt's Lean by the tested edit of CHECK-SPIN-GAP1 §6. The route: Δ_K is the sum of the squares of the three frame fields, whose flows are rotations of ℝ⁴; the pairing ⟨F, G⟩ = ∫_{0<‖x‖<1} F(x/‖x‖)·G(x/‖x‖) dx is invariant under them, so each field is skew and Δ_K is symmetric; a degree induction gives orthogonality to every polynomial, and Stone–Weierstrass gives density. No measure on S³, no Green's identity on a manifold, no Laplace–Beltrami operator and no Peter–Weyl theorem is used.

| Theorem | What it carries | Status | Premises |
|---|---|---|---|
| **`smoothExhaustion_complex`**: for every `k ∈ ℤ`, every **complex** λ and every C^∞ `F` on ℝ⁴ of character `k`, nonzero somewhere on S³, with `−Δ_K F = λF` on S³: `λ = ℓ(ℓ + 2)` in ℂ, `ℓ = |k| + 2h` (so λ is also real) | **S1 (ii)**, ⇒, on smooth functions, stronger than the SPEC line | PROVED | pure |
| **`smoothExhaustion_proved : SmoothExhaustion`**; the draft's **`round_character_spectrum_smooth_exhaustion`** (same name, same statement), proved by it | **GAP 1, closed** | PROVED, instances of `smoothExhaustion_complex` at real λ | pure |
| **`round_character_spectrum_goal_pilot : Patterns.Finite.Targets.round_character_spectrum_goal PCar PL`**, by `B6d_goal_iff_draft_gap.2 smoothExhaustion_proved`. Its type is the frozen definition, unchanged (`Targets.lean`, sha256 `ca550a07…`, the same in both roots), applied to `PCar`, its `Zero` and `SMul ℝ` instances, and `PL` | **the frozen goal, discharged as frozen**, on the carrier and operator the Pilot builds for it, for every `k ∈ ℤ` and every `λ ∈ ℝ`, both directions of the iff | PROVED | pure |
| `pilotSmoothExhaustion_proved : PilotSmoothExhaustion`; `rcs_exhaustion_pilot : Pilot.Leaf.rcs_exhaustion PCar PL` (the Pilot's leaf on that carrier) | GAP 1 on the frozen goal's carrier | PROVED, instances | pure |
| `round_character_exhaustion_poly_of_smooth`: the statement of `round_character_exhaustion_poly`, with 0 differences, by one call of `smoothExhaustion_complex` at `F = polyFun P` | the polynomial exhaustion as an instance | PROVED, instance (kept as in the tested edit; it repeats a draft statement: G2, G7, the project manager's choice) | pure |
| `roundLaplacian_eq_vd`: `Δ_K F = Σ_a X_a(X_a F)` at every point of ℂ², for every function (no smoothness) | Δ_K a sum of three squares | PROVED, general | pure |
| `integral_vd_eq_zero`, `integral_vd_mul`, `integral_roundLaplacian_symm`: ∫ X_a H = 0; ⟨X_a F, G⟩ = −⟨F, X_a G⟩; ⟨Δ_K F, G⟩ = ⟨F, Δ_K G⟩, for every a and every C^∞ `H`, `F`, `G` | each field skew; Δ_K symmetric | PROVED, general | pure |
| `integral_char_orth`: functions of characters `k`, `j` with `k + j ≠ 0` are orthogonal | the windings | PROVED, general | pure |
| `integral_lapT`, `integral_poly`: for every C^∞ eigenfunction and every λ ∈ ℂ, ⟨F, T P⟩ = λ⟨F, P⟩; if λ is no ℓ(ℓ + 2), ⟨F, P⟩ = 0 for every polynomial `P` | orthogonality to every polynomial | PROVED, general | pure |
| `exists_poly_near`: for every continuous `g` and every ε > 0, a polynomial in z, z̄ within ε of `g` on S³ (Stone–Weierstrass) | density, uniform on S³ | PROVED, general | pure |
| the 46 steps: `turnFrame_add`, `turnFrame_smul`, `turnFrame_turnFrame`, `realInner_turnFrame`, `rotFun_zero`, `rotFun_add`, `rotFun_smul`, `turnFrame_rotFun`, `rotFun_rotFun`, `realInner_rotFun`, `norm_toLp_rotFun`, `ofLp_rotL`, `rotFun_eq`, `contDiff_turnFrame`, `contDiff_rotFun`, `deriv_flow`, `hasDerivAt_rotFun`, `hasDerivAt_flow`, `vd_eq_fderiv`, `hasDerivAt_flow_vd`, `vd_mul`, `vd_contDiff`, `measurableSet_PBall`, `isOpen_PBall`, `ne_zero_of_mem_PBall`, `volume_PBall_lt_top`, `S3_toS3`, `norm_unitE_le`, `norm_toLp_toS3_le`, `measurable_toS3`, `continuousAt_toS3`, `exists_bound_ball`, `integrableOn_comp`, `integrableOn_mul`, `preimage_PBall`, `setIntegral_PBall_comp`, `unitE_map`, `toS3_rotL`, `toS3_rotE`, `integral_polyFun_sub_smul`, `integral_polyFun_zero`, `integral_poly_winding`, `continuous_coordFun`, `polyC_apply`, `star_polyFun`, `polyAlg_separatesPoints` (definitions `rotFun`, `rotL`, `frameLin`, `vd`, `PBall`, `toS3`, `Sph`, `coordFun`, `polyC`, `conjP`, `polyAlg`; the instance `IsFiniteMeasure (volume.restrict PBall)`) | steps inside the proofs above | PROVED | pure |

The check's verdicts (CHECK-SPIN-GAP1 §7): 4 AGREE, 1 AGREE AFTER CORRECTION (words only: the hunt's "word for word" is, exactly, one proposition: `rfl`, and as elaborated terms identical but for one proof of `Nat.AtLeastTwo (1 + 1)`, equal by proof irrelevance), 0 DOES NOT AGREE. The pairing is nondegenerate on every continuous function (the check's K2b).

### S1 (iii) · the multiplicity

| Theorem | Status |
|---|---|
| `weight_bweight`, `bmono_apply`, `bidegEquiv` (def), `finrank_bideg_W`: `dim (bidegree (p, q)) = (p + 1)(q + 1)` | PROVED |
| `harmOp_maps`, `harmOp_monomial_lift`, `harmOp_onto`: `harmOp` maps bidegree `(p + 1, q + 1)` onto `(p, q)` | PROVED |
| `pderiv_inl_eq_zero`, `pderiv_inr_eq_zero` | PROVED |
| `polynomial_dimension`: **the Pilot leaf `rcm_polynomial_dimension`**, `dim harmonicPiece (p, q) = p + q + 1` for every `p, q` (rank–nullity; `spin_bidegree_count`'s arithmetic called) | PROVED |
| `harmonic_total_dimension`: the degree-ℓ pieces of all windings add to `(ℓ + 1)²` (the brief's `(k + 1)²`, as a sum over bidegrees; the drafting brief's number, not a line of the SPEC's card) | PROVED (a sum of the pieces' dimensions; that the degree-ℓ harmonics are the direct sum of the pieces is not stated here) |
| `round_character_multiplicity_of_identification`: the frozen `round_character_multiplicity_goal` on every carrier with the identification leaf `rcm_identification` (the Pilot's split, its other leaf now proved) | PROVED as a reduction; the identification is a **GAP** (§3) |

### S1 (v) · the turns

| Theorem | Status |
|---|---|
| `su2_entries`, `su2_star_mem`, `act_apply`, `act_S3`, `act_turnFrame`, `act_greatCircle` | PROVED |
| `roundLaplacian_leftTurn`: `Δ_K(T_g F) = T_g(Δ_K F)` for every `g ∈ SU(2)` and **every function** | PROVED |
| `leftTurn_eigen`: every eigenspace is carried into itself by every turn | PROVED |
| `turnMat_two_pi`, `turnMat_four_pi`: at 2π and 4π the element is −1 and 1 for every axis (reading `turnMat n θ` as a body's turn is M1, UNTRACED) | PROVED |
| **`full_turn_sign_character`** (K1 of the check, added): about every axis `n`, `T_{2π}F = (−1)^k F` and `T_{4π}F = F` on **every function of character `k`** (no polynomial, no smoothness, no degree) | PROVED |
| `full_turn_sign`: about every axis `n`, `T_{2π}Y = (−1)^ℓ Y`, `T_{4π}Y = Y` on every degree-ℓ polynomial, whatever its characters; for S1 (v)'s sign it is superseded by K1; and `T_{2π} = (−1)^k` on every function of character k | PROVED |
| `full_turn_sign_winding`: `(−1)^ℓ = (−1)^k` (calls `spin_character_parity`); `full_turn_sign_harmonicPiece` (added): on every harmonic piece, `T_{2π} = (−1)^{p+q} = (−1)^{q−p}`, the instance of K1 | PROVED |
| `exp_real_I`, `axial_projection`: the turn by every θ about the third axis multiplies axial index `2m` by `e^{−imθ}` | PROVED, about the third axis only: SPECIFIC in the axis by the number test, flagged to the author (C4). Every other unit axis n is g·e₃ for some g ∈ SU(2); with `roundLaplacian_leftTurn` the same holds about n for the turned polynomial. Not proved here. |
| `axial_weight_range`: every projection value about the third axis lies in `−j, …, j`, `2m = 2i − ℓ`, `i ≤ ℓ` | PROVED, about the third axis only (C4) |
| each value exactly once; irreducible; unitary | **GAP** (§3) |

### S2 · the modal waves (drafted: S1's machinery gives (iii), (iv) and the modal (i), (ii) directly)

| Theorem | Spec point | Status | Premises (labels) |
|---|---|---|---|
| `spinFreq` (def `ω_ℓ = Ω_S √(ℓ(ℓ + 2))`), `spinFreq_zero`, `spinFreq_strictMono`, `spinFreq_pos`, `spinFreq_eq_zero_iff` | S2 (i), (iv) | PROVED | pure |
| `spin_modal_minimum`: `E ≥ ω_{|k|}Q` on every winding, with equality ⟺ all action on degree `|k|` | **S2 (iii)** (Instance of `InternalWaveSpeed.modal_minimum`) | PROVED | nonnegative modal actions (hypothesis `hA`); the modal sums are the Form's (the spin Form's premise A3 (the action S_S, GEO-S-3), UNTRACED; not axiom A3 of conservation (A3.1 to A3.4), which this draft does not use). The hypothesis `hA` (every modal action nonnegative) is where S-POS (OPL-0179, UNTRACED) enters: on a mode with a negative-frequency part the action I_Sω(\|A\|² − \|B\|²) can be negative. |
| `spin_inertia_zero_iff`: on every `k ≠ 0`, `Σ(κ/2)(r_j² + ω_j²x_j²) = 0` ⟺ every quadrature vanishes: **the K_S instance of `inertia_zero_iff`** (called) | **S2 (iv)**, `attr-amount-of-energy` C2 step 4 and its a4 | PROVED | — |
| `spin_energy_zero_iff` (every index type, every frequency family): `E = Σ(I_S/2)(|ȧ_j|² + ω_j²|a_j|²) = 0` ⟺ every mode with zero velocity (ȧ_j = 0) and every occupied mode has `ω = 0`; then every modal action is zero | S2 (iv) | PROVED; nothing of K_S is in it, so its holder is `object-geometry` 3.4 (C12, for the project manager) | the energy expression of 3.3 (the spin Form's premise A3 (the action S_S, GEO-S-3), UNTRACED; not axiom A3 of conservation (A3.1 to A3.4), which this draft does not use) |
| `spin_energy_zero_winding`: the same with `ω = ω_{|k|+2h}`: zero energy only for the constant wave (`k = 0, h = 0`), with zero velocity (ȧ_j = 0); on `k ≠ 0` only for the zero wave; then `Q = 0`. The SPEC's S2 (iv) also says S = 0 (the spin vector). That is not stated here: the reading S_a on modal data is defined in 3.5 for the doublet only; on k = 0, h = 0 the multiplet is j = 0. | **S2 (iv)**, both windings | PROVED | same |
| `spin_mode_relations`: for `a(τ) = A e^{−iωτ}`, `ä = −ω²a`, `Q = −I_S Im(āȧ) = |b|²`, `E = (I_S/2)(|ȧ|² + ω²|a|²) = ω|b|²`, `b = √(I_S ω) A`, the same at every τ | **S2 (i), (ii)** at the modal level, relations (4) for every eigenmode (S.EXTRA.274) | PROVED; nothing of K_S is in it, so its holder is `object-geometry` 3.4 with c3 (C12, for the project manager) | **S-POS** (OPL-0179): UNTRACED, the named hypothesis `hSPOS`; 0 < I_S, 0 < ω |
| `roundLaplacian_const_mul`, `separated_wave`: `A e^{−iω_ℓτ}Y(z)` solves `Φ_ττ = Ω_S²Δ_KΦ` on `S³` for every eigenfunction `Y` of eigenvalue `ℓ(ℓ + 2)` | **S2 (i)**, the modal expansion's terms | PROVED | the wave law appears as the conclusion (3.1: the spin Form's premise A3, UNTRACED; variation IMPORT); no premise used |
| the sums for the whole wave Φ, `Q = Σ|b_j|²`, `E = Σω_j|b_j|²`, on S-POS, for every finite-energy wave (K_S instance of `object-geometry` c3) | S2 (i), (ii) | **GAP** (§3) | S-POS (OPL-0179, UNTRACED) stays in the statement |

## 3. GAPs and STOPs

**STOPs: none.** No line replaces a premise with a textbook law, changes the setup, concludes against the theory, adds a caveat, or treats agreement as a result.

**The hunt before writing these GAPs (template T-GAP, short form).** The check's hunt for GAPs 1 to 5 stands (its section 6: twelve `catalog_search.py` runs and `git grep` in Mathlib; no candidate closes GAP 1 or GAP 3; RELATED or CANDIDATE on the polynomial carrier for GAPs 2 and 4; CANDIDATE for GAP 5). For the GAP written new in the previous edition (item 6, now closed) and for closures of the others, FIX-DRAFT-SPACE-SPIN ran `catalog_search.py` eight times (the Pilot leaf's statement in other words, with its symbols, with `--kind lean_theorem --kind lean_definition --kind lean_goal`, once on the author's words), `--lean-uses negRoundLap`, `--lean-used-by round_carrier_closed`, `--decl Pilot.Leaf.round_carrier_closed`, `--gap`, and `git grep` in Mathlib (commit `31ce06ea`, 19 November 2026) for a Laplacian under an isometry, `iteratedFDeriv_comp_right`, smoothness of `laplacianWithin`, spherical harmonics, Fischer, Peter–Weyl. Output: `reviews\FIX-DRAFT-SPACE-SPIN_work\hunt_output.txt`. Before CHECK-SPIN-BRIDGE, nothing on file used `negRoundLap` or `round_carrier_closed`. The invariance of Mathlib's Laplacian under `x ↦ e^{iξ}x` follows from Mathlib's `ContinuousLinearEquiv.iteratedFDerivWithin_comp_right` (`Mathlib/Analysis/Calculus/ContDiff/Basic.lean` line 430), which needs no smoothness, with the Laplacian's formula in any orthonormal basis (B4a of CHECK-SPIN-BRIDGE); that round's search pattern `iteratedFDeriv_comp_right` did not match the `Within` form (CB4). **GAP 6 is closed by CHECK-SPIN-BRIDGE (B5d, B6); GAP 1 has no candidate** (CB9; the check's own hunt, `docs\space-spin\reviews\CHECK-SPIN-BRIDGE_work\hunt_output.txt`, agrees: GAP 1, NO CANDIDATE). No catalog verdict was written (neither fix round is a HUNT). **Afterwards HUNT-SPIN-GAP1 closed GAP 1** (`docs\space-spin\reviews\HUNT-SPIN-GAP1.md`), by a route that needs none of the three pieces the GAP named; CHECK-SPIN-GAP1 checked it, and MERGE-SPIN-GAP1 merged it.

**GAPs (true statements not proved; what blocks each):**

1. **S1 (ii), exhaustion on smooth functions: CLOSED** (MERGE-SPIN-GAP1; see "Closed: GAP 1" below). The number is kept so that GAPs 2 to 5 keep theirs.
2. **S1 (iii), the identification** (leaf `rcm_identification`). Proved: the dimension `ℓ + 1` of the harmonic piece; that the piece lies in the eigenspace (and on the Pilot's carrier through `pilot_round_character_existence`); the reduction. Missing: (a) restriction to `S³` is injective on a piece (`MvPolynomial.funext_set` after `z = x + iy`, `z̄ = x − iy`); (b) every eigenfunction of eigenvalue `ℓ(ℓ + 2)` comes from the piece. That needs the Fischer decomposition `W(p+1, q+1) = ker harmOp ⊕ |z|²W(p, q)`: the dimensions already match by `polynomial_dimension` and `finrank_bideg_W`, and the intersection is zero by the Fischer inner product. On smooth functions it also needs GAP 1. On the polynomial carrier, (a) and (b) are pure algebra now (Fischer decomposition; dimensions already match); only the smooth carrier waits on GAP 1.
3. **S1 (iv), completeness.** The carrier (the `L²` space of character `k` under `μ`) is not built. What is needed: `μ`; Stone–Weierstrass on the compact `S³`; averaging over `h_ξ`; the Fischer decomposition.
4. **S1 (v), the rest.** Each projection value exactly once: an explicit harmonic of each axial index, `Σ_c (−1)^c z₁^{c+s} z₂^{p−c−s} z̄₁^c z̄₂^{q−c}/(c!(c+s)!(p−c−s)!(q−c)!)`, with the decomposition of the piece by axial index. Irreducibility follows from multiplicity one and the raising operator. Unitarity needs the left invariance of `μ`. The projections about every unit axis (n = g·e₃, by `roundLaplacian_leftTurn`) are not proved here. On the polynomial carrier, once each, irreducibility and unitarity for the Fischer inner product (invariant under SU(2), no measure needed) are pure algebra now; unitarity for μ waits on μ.
5. **S2 (i), (ii) for the whole wave Φ.** On S-POS (OPL-0179, UNTRACED), the integral action and energy of a finite-energy wave of character `k` are the sums of the modal ones of `spin_mode_relations` (without S-POS a mode's action is I_Sω(|A|² − |B|²)). Candidate on file: the drafted c3 `ObjectGeometry.modal_energy_sum` (`docs\general-batch-4\codex_draft\GeneralBatch4.lean` line 252), which closes it once (a) the normalized character-`k` harmonics are a Hilbert basis of the character-`k` part of L²(S³, μ) (GAPs 2, 3) and (b) each is an eigenmode of the form, 𝔟(Y, ψ) = ℓ(ℓ + 2)⟨Y, ψ⟩ (Green's identity on S³). It also waits on c2's freeze. The case of highest axial index of (b)'s gradient integral is `Pilot.Closed.spin_axis_witness_goal_closed`.

**GAP 1 in GAPs 2 to 5.** GAPs 2 to 5 stay as they are, at full strength; this merge closes none of them and narrows none. Where GAP 2 says that on smooth functions it also needs GAP 1, and that only the smooth carrier waits on GAP 1, that piece is now proved (`Gap1.smoothExhaustion_proved`); GAP 2's (a) and (b) stay open as written. The pairing, its invariance, the skewness of the frame fields and the uniform density built in `SpaceSpin.Gap1` are pieces these GAPs name (μ, Green's identity, density); none is claimed for them here (CHECK-SPIN-GAP1 §11).

**Closed: GAP 1, S1 (ii), exhaustion on smooth functions** (HUNT-SPIN-GAP1, checked by CHECK-SPIN-GAP1, merged by MERGE-SPIN-GAP1). The draft's `round_character_spectrum_smooth_exhaustion` is proved, under its own name and with its own statement, by `Gap1.smoothExhaustion_proved : SmoothExhaustion`, on `propext`, `Classical.choice` and `Quot.sound` only. Stronger than the SPEC line: `Gap1.smoothExhaustion_complex` holds for every complex λ, and gives that λ is real. On the frozen goal's carrier: `Gap1.pilotSmoothExhaustion_proved`. **The frozen goal `round_character_spectrum_goal` is discharged as frozen**, on the Pilot's carrier `PCar` with operator `PL`, by `Gap1.round_character_spectrum_goal_pilot`; the Pilot's leaf `rcs_exhaustion` on that carrier is `Gap1.rcs_exhaustion_pilot`. The carrier is the geometric one (the Pilot's `SmoothRightChar`: smooth off the origin, degree zero, right character `k`), not the polynomial span, as the goal's docstring demands. Against the three pieces this GAP named: (1) the measure μ with Green's identity is replaced by the invariant pairing on the punctured unit ball, with the skew frame fields; (2) density in `L²(S³, μ)` is replaced by uniform density on S³ (Stone–Weierstrass), which is stronger and needs no L² space; (3) the triangular induction on the degree does the work of "every polynomial is a finite sum of eigenfunctions" through the pairing.

**Closed: GAP 6, the frozen goal on the Pilot's carrier as a type** (CB3 of CHECK-SPIN-BRIDGE, carried by FIX-SPIN-BRIDGE). The frozen goal on the Pilot's carrier as a type is GAP 1 and nothing else (and GAP 1 is now closed, above). `round_carrier_closed` is proved (B5d of CHECK-SPIN-BRIDGE, `B5d_round_carrier_closed`). Existence on that carrier as a type is proved (B6a, `B6a_existence`). `round_character_spectrum_goal PCar PL ↔ PilotSmoothExhaustion ↔ SmoothExhaustion` (B6c, B6d: `B6c_goal_iff_gap1`, `B6d_goal_iff_draft_gap`). At the origin, Mathlib's Laplacian within `{y ≠ 0}` is its Laplacian (B5a), and it is 0 there on every degree-zero function (B5b). No change of carrier is needed.

Gaps 2 to 5 are comments at the end of the file, not Lean statements, because their carriers are not built. The closed GAP 6 keeps a comment there that says so. The closed GAP 1 is now Lean: its `sorry` is gone, and the file has no `sorry`.

## 4. Gate (G1 to G8) and the premise table

- **G3.** Every statement covers its whole class: every `k ∈ ℤ`, `h`, `(p, q)`, polynomial, point of `S³`, `g ∈ SU(2)`, angle, index type, and every `Ω_S, I_S > 0`; every axis, except `axial_projection` and `axial_weight_range`, which fix the third axis `![0, 0, 1]`: SPECIFIC in the axis, flagged to the author (C4). The turn angles 2π and 4π are produced by the mathematics (the period of the full turn). The `√2` and `3` appear only in `doublet_test`, the card's named test, and ℓ = 0 in `constant_test`: worked examples. `midPoint` is a witness inside a proof, not a hypothesis. The bridge's numbers (the frame of four, `3 DF(z)z`, the cut-off's `1/2` and `1`) are produced by the mathematics of `S³ ⊂ ℝ⁴` or are a choice inside a proof that no statement carries. No approximation anywhere.
- **G8.** As checked: two cards drafted: S1, and S2 at the level of the modes. 102 declarations: 42 general statements, 49 steps inside proofs, 6 instances with no chosen number (`turn_invariant_is_constant`, `spin_inertia_zero_iff`, `spin_modal_minimum`, `spin_energy_zero_winding`, `full_turn_sign_winding`, `round_character_spectrum_poly`), W = 2 (`doublet_test` at (p, q) = (0, 1), `constant_test` at ℓ = 0: the card's tests, each waiting for the author's yes by name before it enters a document), S = 2 flagged (`axial_projection`, `axial_weight_range`: the third axis, C4), T = 0, 1 GAP. **This edition adds 37 theorems and lemmas** (139 in all): 10 general statements (`full_turn_sign_character`, `circle_second_deriv_C2`, `roundLaplacian_eq_ambient`, `radial_derivs_zero`, `roundLaplacian_eq_negRoundLap`, `negRoundLap_eigen_iff`, `rayExt_smoothRightChar`, `pilot_round_character_existence`, `pilot_exhaustion_poly`, `smoothExhaustion_iff_pilot`), 2 instances with no chosen number (`full_turn_sign_harmonicPiece`, `pilot_leftTurn_eigen`), the 2 directions of GAP 1's equivalence, and 23 steps inside proofs; S = 0, W = 0, T = 0 added; no GAP added. One statement changed, stronger: `constant_test` (C5). **FIX-SPIN-BRIDGE adds 27 theorems and lemmas** (166 in all), with 7 definitions (`leftTurnE`, `rotE`, `twoE`, `PCar`, `PCar.mk`, `PL`, `zeroAt0`) and 2 instances, all CHECK-SPIN-BRIDGE's B3 to B6 word for word: 7 general statements (`B3a_turn_in_carrier`, `B4a_laplacianWithin_rot`, `B4b_negRoundLap_char`, `B5a_laplacianWithin_punctured`, `B5b_laplacian_zero_of_degree_zero`, `B5d_round_carrier_closed`, `B6c_goal_iff_gap1`); 1 instance with no chosen number (`B3b_pilot_turn_eigen`, of `leftTurn_eigen` in the Pilot's form); the equivalence `B6d_goal_iff_draft_gap`; and 18 steps inside proofs (`act_contDiff`, `act_smul`, `act_ne_zero`, `rotE_apply`, `B4c_negRoundLap_degree_zero`, `B4d_negRoundLap_smooth`, `B4e_round_carrier_closed_iff_origin`, `fderivWithin_punctured`, `B5c_negRoundLap_zero`, `PCar.zero_val`, `PCar.smul_val`, `PCar.mk_val`, `PCar.ext'`, `zeroAt0_mem`, `negRoundLap_congr_off`, `B6a_existence`, `char_zero_of_origin`, `B6b_exhaustion`). S = 0, W = 0, T = 0 added; no GAP added; GAP 6 closed; no statement changed. Numbers in the carried statements: none chosen; the `2` of `twoE` and the `π/k` of `char_zero_of_origin` sit inside proofs (G3). The checker's B0, B1 and B2 are not carried: each restates a draft statement by one call or by `rfl` (G2, G7). **MERGE-SPIN-GAP1 adds 60 theorems and lemmas** (226 in all: 166 − 1 removed + 60 + the draft's theorem under its own name, now proved), with 11 definitions (`rotFun`, `rotL`, `frameLin`, `vd`, `PBall`, `toS3`, `Sph`, `coordFun`, `polyC`, `conjP`, `polyAlg`) and 1 instance, all HUNT-SPIN-GAP1's Lean as checked by CHECK-SPIN-GAP1: 9 general statements (`roundLaplacian_eq_vd`, `integral_vd_eq_zero`, `integral_vd_mul`, `integral_roundLaplacian_symm`, `integral_char_orth`, `integral_lapT`, `integral_poly`, `exists_poly_near`, `smoothExhaustion_complex`); 5 instances with no chosen number (`smoothExhaustion_proved`, `round_character_exhaustion_poly_of_smooth`, `pilotSmoothExhaustion_proved`, `round_character_spectrum_goal_pilot`, `rcs_exhaustion_pilot`); 46 steps inside proofs. Besides these, `round_character_spectrum_smooth_exhaustion` is now an instance of `smoothExhaustion_complex`, no longer a GAP. S = 0, W = 0, T = 0 added; no GAP added; **GAP 1 closed; the file has no `sorry`**; no statement changed. The hunt's `round_character_spectrum_smooth_exhaustion_closed` is not carried: its statement is the merged theorem's (G2, G7). `round_character_exhaustion_poly_of_smooth` repeats the statement of `round_character_exhaustion_poly` with 0 differences; it is kept, as in the tested edit, and dropping it (with its `#print axioms` line) would leave no claim unproved (CHECK-SPIN-GAP1 §6, the project manager's choice). Totals now: two cards drafted; GAPs 2 to 5 (comments, not Lean); W = 2, S = 2 as before.
- **G3, the merged section** (CHECK-SPIN-GAP1 §8, CG2). The radius 1 of the ball is in the definition `PBall`, a tool of the proof, and so in the statements of the pairing lemmas; no headline statement carries it, and the claim's class is not narrowed by it. The witness z/2, ξ = π/(k + j) and the constant (M + 1)(V + 1) sit inside proofs. The 3 of `Fin 3` is the number of frame fields of S³, produced by the mathematics. The ε-argument is exact; no approximation enters any statement.
- **G2.** On-file Lean called rather than redone: `spin_degree_lattice`, `spin_character_parity`, `spin_bidegree_count` (arithmetic), `invariant_is_constant`, `highestMonomial`/`spin_highest_norm` (linked), `modal_minimum`, `inertia_zero_iff`, `Pilot.MF.bideg_sum`, and the Pilot splits `round_character_spectrum_goal_split` and `round_character_multiplicity_goal_split`. One holder for K_S's round Laplacian: `−Δ_K` and the Pilot's `negRoundLap` are proved equal on the Pilot's carrier at every point of `S³` (C2); no second definition stands without its bridge. The Pilot's leaf `round_carrier_closed` is proved here (`B5d_round_carrier_closed`) and the Pilot's own `def` in `patterns` is unchanged: whether it gets the proof or a pointer is for the writer of that root (CB5). `spin_energy_zero_iff` and `spin_mode_relations` contain nothing of K_S; their holder is `object-geometry` 3.4 (C12, for the project manager; the mathematics stays here until it moves). The merged section `SpaceSpin.Gap1` calls the draft's `neg_roundLaplacian_eq_lapT`, `lapT_degree_drop`, `winding_degree_allowed`, `lapT_mem`, `winding_character`, `smoothExhaustion_iff_pilot`, `B6d_goal_iff_draft_gap` and `B6b_exhaustion`, and Mathlib's Stone–Weierstrass (`ContinuousMap.starSubalgebra_topologicalClosure_eq_top_of_separatesPoints`), `LinearIsometryEquiv.measurePreserving`, `hasDerivAt_integral_of_dominated_loc_of_deriv_le` and `Measure.eqOn_open_of_ae_eq`; it redoes none of them. No proof of the smooth result calls `round_character_exhaustion_poly`, so there is no circle (CHECK-SPIN-GAP1 §3).
- **Premise table.** The Form (A1, GEO-S-1 to S-3): UNTRACED. The spin Form's premise A3 (the action S_S, GEO-S-3), UNTRACED; not axiom A3 of conservation (A3.1 to A3.4), which this draft does not use: the action and its modal expressions. The variation: IMPORT. S-POS (OPL-0179): UNTRACED, entering as `hSPOS` in `spin_mode_relations` and through the hypothesis `hA` (every modal action nonnegative) in `spin_modal_minimum`. M1 (OPL-0177, a turn of a body acting by `T_g`): UNTRACED; the Lean states `T_g` and `turnMat n θ` as mathematics, and the docstrings' words "a turn of a body" are M1's reading (C8). The bridge uses Mathlib and the Pilot's definitions only (pure). The merged section (GAP 1) uses Mathlib, the draft's definitions and the Pilot's definitions only (pure); no physical premise enters any of its proofs (CHECK-SPIN-GAP1 §10).
- **Law list.** No law is used as a premise. The wave law is only a conclusion (`separated_wave`).
- **Unreviewed laws or imports a result rests on.** None inside a proof. The physical reading of S2 rests on the spin Form's premise A3 and S-POS (both UNTRACED), as the specification says.
- **Full precision.** Every value is exact (`ℓ(ℓ + 2)`, `√(ℓ(ℓ + 2))`, `2π`, `4π`, `√2`). Nothing is rounded.

## Narrowed (rule 9)

The fix round narrows nothing, and neither does the merge (MERGE-SPIN-GAP1): it lifts item 1 and the rest of item 6. Where the draft is narrower than its SPEC lines, each is said here, with what is shown and what is not:

1. **S1 (ii), exhaustion: lifted (MERGE-SPIN-GAP1).** Shown: on every winding `k`, for every complex λ and every C^∞ function of character `k` nonzero somewhere on S³ with `−Δ_K F = λF` on S³, `λ = ℓ(ℓ + 2)`, `ℓ = |k| + 2h` (`Gap1.smoothExhaustion_complex`); the draft's real-λ statement `round_character_spectrum_smooth_exhaustion`, by `Gap1.smoothExhaustion_proved`; the same on the frozen goal's carrier (`Gap1.pilotSmoothExhaustion_proved`); existence on the smooth functions and on the frozen goal's carrier (`round_character_spectrum_smooth_existence`, `pilot_round_character_existence`, `B6a_existence`). **The frozen goal `round_character_spectrum_goal` is discharged as frozen**, on the Pilot's carrier `PCar` with operator `PL` (`Gap1.round_character_spectrum_goal_pilot`): its type is the frozen definition at Targets.lean lines 38 to 49, unchanged, applied to `PCar`, its `Zero` and `SMul ℝ` instances, and `PL`, for every `k ∈ ℤ` and every `λ ∈ ℝ`, in both directions of the iff. `round_character_spectrum_poly` stays what it was: the goal's proposition at the polynomial carrier `PolyCharFun`, which the goal's docstring excludes (Targets.lean lines 43 to 44); the goal no longer rests on it. Nothing of item 1 stays narrowed.
2. **The full-turn sign: polynomial-only in the first draft, superseded by K1 for every winding.** Shown now: `T_{2π}F = (−1)^k F` and `T_{4π}F = F` on every function of character `k`, about every axis (`full_turn_sign_character`), so the first draft's narrowing is lifted; on every harmonic piece `(−1)^k = (−1)^ℓ` (`full_turn_sign_harmonicPiece`). That `(−1)^k = (−1)^ℓ` on every smooth eigenfunction of character `k` and eigenvalue `ℓ(ℓ + 2)` needs `ℓ ≡ k (mod 2)` there. This now follows from `Gap1.smoothExhaustion_proved` (the eigenvalue is `ℓ'(ℓ' + 2)` with `ℓ' = |k| + 2h`, and `ℓ ↦ ℓ(ℓ + 2)` is injective on ℕ, so `ℓ = ℓ'`). The step is not written as a Lean statement; it is listed for the next writer.
3. **Projections: the third axis only, flagged SPECIFIC.** Shown: about the third axis, the turn by every θ multiplies axial index `2m` by `e^{−imθ}`, and every projection value lies in `−j, …, j` (`axial_projection`, `axial_weight_range`). Not shown: the same about every unit axis (by conjugation with g ∈ SU(2) and `roundLaplacian_leftTurn`); each value exactly once, irreducible, unitary (GAP 4).
4. **S1 (iii) and (iv): GAPs.** Shown for (iii): the dimension `p + q + 1` of every harmonic piece (`polynomial_dimension`) and the reduction (`round_character_multiplicity_of_identification`). Not shown: that the geometric eigenspace is the piece (GAP 2); (iv), completeness (GAP 3).
5. **S2 (iv): "and S = 0" not stated; S2 (i), (ii) for the whole wave: GAP 5, "on S-POS" restored.** Shown: zero energy only for the constant wave, on every winding, and then every modal action is zero, so Q = 0 once the modal sum is the wave's action (GAP 5). Not shown: S = 0 (the reading S_a on modal data is defined in 3.5 for the doublet only). GAP 5's text now carries the condition the first draft dropped: on S-POS (OPL-0179, UNTRACED).
6. **The Pilot's carrier: lifted** (FIX-SPIN-BRIDGE, CB2 and CB8; the rest, GAP 1 itself, by MERGE-SPIN-GAP1: `Gap1.pilotSmoothExhaustion_proved`, `Gap1.rcs_exhaustion_pilot`, `Gap1.round_character_spectrum_goal_pilot`). The carried results are stated at every point other than the origin, and that is their exact class for `negRoundLap_eigen_iff`, existence and exhaustion; `pilot_leftTurn_eigen` has its conclusion on `S³`, and its form on the Pilot's carrier in the Pilot's operator is now proved (`B3a_turn_in_carrier`, `B3b_pilot_turn_eigen`). The origin is now handled too (B5, B6): the type-level goal on the Pilot's carrier is GAP 1 (B6c, B6d); with GAP 1 proved (MERGE-SPIN-GAP1), the narrowing on that carrier is lifted entirely. This is not a weakening of any draft statement: none was stated on that carrier before.

## 5. `#print axioms`

All 226 theorems and lemmas are listed in the file, with the definitions `Gap1.rotL` and `Gap1.polyAlg`: 228 `#print axioms` lines. This edition's `lake env lean` output on the draft in place (run from `patterns_codex2`, Sun 6 Dec 2026, 04:14:08 to 04:14:27 PST; byte-identical to the output on the compiled copy `merge_spin_gap1/SpinS1.lean`, 04:12:02 to 04:12:20 PST), word for word. There is no warning: the file has no `sorry`.

```text
'SpaceSpin.hasDerivAt_eval_curve' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.deriv_deriv_eval_curve' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.eulerOp_apply' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.harmOp_apply' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.pt_greatCircle' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.circle_second_deriv' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.frame_moment' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.roundLaplacian_polyFun' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.S3_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.turnFrame_orthonormal' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.greatCircle_S3' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.roundLaplacian_congr' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.roundLaplacian_homogeneous' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.round_harmonic_eigen' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.euclidLaplacian_polyFun' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.eval_weight_scale' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.bidegree_character' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.bidegree_isHomogeneous' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.harmonicPiece_eigen' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.highestHarmonic_mem' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.polyFun_highestHarmonic' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.midPoint_S3' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.midPoint_ne' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.bideg_diff' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.round_character_existence' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.character_integer' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.su2_entries' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.su2_star_mem' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.act_apply' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.act_S3' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.act_turnFrame' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.act_greatCircle' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.roundLaplacian_leftTurn' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.leftTurn_eigen' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.turnMat_two_pi' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.turnMat_four_pi' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.full_turn_sign_character' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.full_turn_sign' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.full_turn_sign_winding' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.full_turn_sign_harmonicPiece' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.exp_real_I' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.axial_projection' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.axial_weight_range' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.winding_character' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.lapT_apply' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.neg_roundLaplacian_eq_lapT' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.eulerOp_mem' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.harmOp_mem' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.lapT_mem' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.lapT_homogeneous' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.harmOp_homogeneous' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.totalDegree_sum_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.sum_homogeneousComponent_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.lapT_degree_drop' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.homogeneousComponent_mem' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.winding_degree_allowed' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.totalDegree_le_of_top_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.lapT_C' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.round_character_exhaustion_poly' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.polyFun_contDiff' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.round_character_spectrum_smooth_existence' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.round_character_spectrum_smooth_exhaustion' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.PolyCharFun.smul_apply' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.negLapOp_apply' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.negLapOp_apply_off' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.bweight_winding' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.polyChar_rcs_existence' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.polyChar_rcs_exhaustion' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.round_character_spectrum_poly' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.circle_second_deriv_C2' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.toLp_greatCircle' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.realInner_comm' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.inner_toLp' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.norm_toLp_sq' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.S3_iff_norm' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.sphereFrame_orthonormal' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.finrank_E4' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.laplacian_sphere' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.roundLaplacian_eq_ambient' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.radial_derivs_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.roundLaplacian_eq_negRoundLap' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.unitE_eq_real_smul' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.norm_unitE' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.unitE_of_norm_one' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.negRoundLap_unitE' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.S3_ofLp_unitE' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.ray_unitE' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.toLp_ne_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.negRoundLap_eigen_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.rayExt_S3' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.unitE_smul_pos' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.unitE_exp_smul' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.ofLp_exp_smul' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.contDiffAt_unitE' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.rayExt_smoothRightChar' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.pilot_round_character_existence' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.pilot_exhaustion_poly' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.pilot_leftTurn_eigen' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.act_contDiff' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.act_smul' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.act_ne_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.B3a_turn_in_carrier' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.B3b_pilot_turn_eigen' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.smoothExhaustion_of_pilot' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.cutExt_S3' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.cutExt_contDiff' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.cutExt_char' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.pilotExhaustion_of_smooth' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.smoothExhaustion_iff_pilot' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.rotE_apply' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.B4a_laplacianWithin_rot' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.B4b_negRoundLap_char' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.B4c_negRoundLap_degree_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.B4d_negRoundLap_smooth' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.B4e_round_carrier_closed_iff_origin' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.fderivWithin_punctured' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.B5a_laplacianWithin_punctured' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.B5b_laplacian_zero_of_degree_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.B5c_negRoundLap_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.B5d_round_carrier_closed' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.PCar.zero_val' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.PCar.smul_val' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.PCar.mk_val' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.PCar.ext'' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.zeroAt0_mem' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.negRoundLap_congr_off' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.B6a_existence' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.char_zero_of_origin' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.B6b_exhaustion' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.B6c_goal_iff_gap1' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.B6d_goal_iff_draft_gap' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.doublet_test' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.constant_test' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.suMatrix_mem' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.suMatrix_col' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.turnFrame_eq_right_translation' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.pauli_sq' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.oneParam_add' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.greatCircle_eq_right_translation' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.turn_invariant_is_constant' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.spinFreq_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.spinFreq_strictMono' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.spinFreq_pos' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.spin_modal_minimum' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.spin_inertia_zero_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.spin_energy_zero_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.spin_mode_relations' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.spinFreq_eq_zero_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.spin_energy_zero_winding' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.roundLaplacian_const_mul' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.separated_wave' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.weight_bweight' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.bmono_apply' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.finrank_bideg_W' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.harmOp_maps' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.harmOp_monomial_lift' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.harmOp_onto' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.pderiv_inl_eq_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.pderiv_inr_eq_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.polynomial_dimension' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.round_character_multiplicity_of_identification' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.harmonic_total_dimension' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.hopfChart_S3' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.hopf_chart_metric' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.hopfVel_hasDerivAt' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.highestMonomial_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.turnFrame_add' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.turnFrame_smul' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.turnFrame_turnFrame' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.realInner_turnFrame' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.rotFun_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.rotFun_add' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.rotFun_smul' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.turnFrame_rotFun' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.rotFun_rotFun' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.realInner_rotFun' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.norm_toLp_rotFun' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.rotL' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.ofLp_rotL' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.rotFun_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.contDiff_turnFrame' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.contDiff_rotFun' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.deriv_flow' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.roundLaplacian_eq_vd' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.hasDerivAt_rotFun' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.hasDerivAt_flow' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.vd_eq_fderiv' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.hasDerivAt_flow_vd' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.vd_mul' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.vd_contDiff' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.measurableSet_PBall' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.isOpen_PBall' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.ne_zero_of_mem_PBall' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.volume_PBall_lt_top' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.S3_toS3' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.norm_unitE_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.norm_toLp_toS3_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.measurable_toS3' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.continuousAt_toS3' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.exists_bound_ball' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.integrableOn_comp' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.integrableOn_mul' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.preimage_PBall' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.setIntegral_PBall_comp' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.unitE_map' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.toS3_rotL' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.toS3_rotE' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.integral_vd_eq_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.integral_vd_mul' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.integral_roundLaplacian_symm' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.integral_char_orth' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.integral_lapT' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.integral_polyFun_sub_smul' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.integral_polyFun_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.integral_poly_winding' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.integral_poly' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.continuous_coordFun' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.polyC_apply' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.star_polyFun' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.polyAlg' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.polyAlg_separatesPoints' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.exists_poly_near' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.smoothExhaustion_complex' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.smoothExhaustion_proved' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.round_character_exhaustion_poly_of_smooth' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.pilotSmoothExhaustion_proved' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.round_character_spectrum_goal_pilot' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.rcs_exhaustion_pilot' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Summary: all 228 lines print `[propext, Classical.choice, Quot.sound]`: the 226 theorems and lemmas, `round_character_spectrum_smooth_exhaustion` among them (formerly GAP 1, then with `sorryAx`), and the definitions `Gap1.rotL` and `Gap1.polyAlg`. Beyond the printed lines, an audit on a scratch copy (`LEAN\patterns_codex2\merge_spin_gap1\SpinS1_audit.lean`: the file, then `collectAxioms` on every constant it declares) gives 473 constants, none whose axioms include `sorryAx` and none with an axiom outside the three (41 rest on a proper subset of them). `leanchecker` replays the compiled file through the kernel: exit 0, on the copy (`merge_spin_gap1.SpinS1`, 04:12:33 to 04:12:57 PST) and on the draft in place (04:15:00 to 04:15:36 PST). The previous edition's output, with the GAP theorem's `sorryAx`, is in `DRAFT_REPLY.md.before_gap1merge`, section 5; the earlier editions' in `DRAFT_REPLY.md.before_bridgefix` and `DRAFT_REPLY.md.before_fix`, section 5.
