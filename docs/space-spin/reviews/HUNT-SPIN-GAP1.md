**State, Sun 6 Dec 2026, 03:46 PST (by `date`): DONE. GAP 1 is CLOSED in Lean, on the three standard axioms, and the frozen goal `round_character_spectrum_goal` follows on the Pilot's carrier through the checker's iff.** HUNT-SPIN-GAP1, brief of the project manager (the 2026 Laptop), 03:22 PST.

Read first: `RULES\PROOF_GATE.md` (whole); template T-GAP of `specs\THEORY_STEP_BRIEFS.md`; the draft `docs\space-spin\codex_draft\SpinS1.lean` as it stood when the hunt started (sha256 `3f4e2681…081adac`, the file CHECK-SPIN-BRIDGE read) and its `DRAFT_REPLY.md` (whole); `reviews\FIX-DRAFT-SPACE-SPIN_HANDBACK.md` (its GAP passages) and `reviews\FIX-SPIN-BRIDGE_HANDBACK.md` (headline and section 0, written while this hunt ran); `docs\space-spin\reviews\CHECK-SPIN-BRIDGE.md` (whole) with `CHECK-SPIN-BRIDGE_work\check_tail.lean` (whole); the GAP 1 passages of `CHECK-DRAFT-SPACE-SPIN.md`; `Patterns\Finite\Targets.lean` lines 30 to 60 and `Pilot\MF\Splits.lean` lines 100 to 200 (read only). The draft and its folder were not touched. Nothing here uses conservation, a clock rate or a causal boundary, so `GR_PROMPT.md` was not reread.

**Headline.**
- **GAP 1 is proved:** `SpaceSpin.Gap1.smoothExhaustion_proved : SmoothExhaustion`. By B0 of CHECK-SPIN-BRIDGE, `SmoothExhaustion` is the type of the draft's `sorry` theorem `round_character_spectrum_smooth_exhaustion`, word for word; `round_character_spectrum_smooth_exhaustion_closed` states it by `type_of%` and is proved.
- **Stronger than asked, nothing weaker:** `smoothExhaustion_complex` proves the exhaustion for every **complex** λ. The draft's polynomial theorem `round_character_exhaustion_poly` is now an instance of it (`round_character_exhaustion_poly_of_smooth`).
- **The frozen goal on the Pilot's carrier as a type:** `round_character_spectrum_goal_pilot : Patterns.Finite.Targets.round_character_spectrum_goal PCar PL := B6d_goal_iff_draft_gap.2 smoothExhaustion_proved`. Also `pilotSmoothExhaustion_proved` and the Pilot leaf `rcs_exhaustion_pilot : Pilot.Leaf.rcs_exhaustion PCar PL`.
- **Axioms:** all 63 of this hunt's printed declarations (61 theorems and lemmas, with the definitions `rotL` and `polyAlg`) print `[propext, Classical.choice, Quot.sound]`. In the whole compiled file the only `sorryAx` is the draft's own GAP theorem, which nothing of this hunt uses.
- **No new axiom, no `sorry`, no `admit`, no `native_decide`** in the hunt's Lean (`audit_output.txt`).
- **Size:** 781 lines (61 theorems and lemmas, 11 definitions, 1 instance). The Pilot's estimate for the leaf was "about 800-1500 lines" with Peter–Weyl; neither Peter–Weyl, nor spherical harmonics, nor a Laplace–Beltrami operator is used.

# HUNT-SPIN-GAP1: GAP 1 of `space-spin`, the exhaustion on smooth functions

T = `TR\`. Lean folder: `LEAN\patterns_codex2\hunt_spin_gap1\`.
- Compiled with `lake env lean hunt_spin_gap1/<file>` from `LEAN\patterns_codex2\`, one Lean run of mine at a time. Never `lake build`. Nothing written in `patterns`, `patterns_codex`, `gemini` or the draft's folder.
- No Downloads folder opened or listed; searches only in the Mathlib package folder and the project folders.

## 0. The statement (unchanged, quoted from the draft)

`SmoothExhaustion` (draft line 1632; = the type of `round_character_spectrum_smooth_exhaustion`, line 1144, by B0):

```lean
∀ (k : ℤ) (lam : ℝ) (F : (Fin 2 → ℂ) → ℂ), ContDiff ℝ (⊤ : ℕ∞) F →
  (∀ (ξ : ℝ) (z : Fin 2 → ℂ), F (rightTurn ξ z) = Complex.exp (-((k : ℂ) * ξ) * Complex.I) * F z) →
  (∃ z, S3 z ∧ F z ≠ 0) → (∀ z, S3 z → -roundLaplacian F z = (lam : ℂ) * F z) →
  ∃ h : ℕ, lam = ((k.natAbs + 2 * h : ℕ) : ℝ) * (((k.natAbs + 2 * h : ℕ) : ℝ) + 2)
```

Its class: every winding k, every λ, every C^∞ function on ℂ² ≅ ℝ⁴ of character k that is nonzero somewhere on S³. Every smooth character-k function on S³ extends to this class (CHECK-DRAFT-SPACE-SPIN, K2), and the class is the frozen goal's (B6d).

## 1. The route, in the general case

Mathlib has no round measure on S³ as a manifold, no Green's identity on a manifold and no Laplace–Beltrami operator. It has Lebesgue measure of ℝ⁴ with its invariance under every linear isometry, differentiation under the integral sign, and Stone–Weierstrass. The route uses only these. It is route (a) of the brief in the form the brief names as the shortest: Δ_K as a sum of squares of three fields whose flows are rotations of ℝ⁴, so each field is skew and no Green's identity is needed.

1. **Δ_K is a sum of three squares, for every function.** For each a, `R_t(z) = cos t·z + sin t·V_a(z)` is the flow of the real-linear field V_a: V_a(V_a(z)) = −z, so R_s ∘ R_t = R_{s+t}. Hence, at every point of ℂ² and for every function F (no smoothness), Δ_K F(z) = Σ_a X_a(X_a F)(z), with X_a F(z) = (d/dt) F(R_t z) at t = 0 (`roundLaplacian_eq_vd`).
2. **The pairing.** ⟨F, G⟩ = ∫_{0<‖x‖<1} F(x/‖x‖)·G(x/‖x‖) dx, with Lebesgue measure of ℝ⁴.
   - It reads F and G only on S³.
   - Each R_t and each x ↦ e^{iξ}x is a real linear isometry of ℝ⁴. Lebesgue measure is invariant under every linear isometry (Mathlib `LinearIsometryEquiv.measurePreserving`), and x ↦ x/‖x‖ commutes with each of them. So ⟨F∘R, G∘R⟩ = ⟨F, G⟩ (`setIntegral_PBall_comp`).
3. **Each field is skew; Δ_K is symmetric.**
   - t ↦ ∫ H(R_t(x/‖x‖)) dx is constant (step 2). Its derivative at 0 is ∫ X_a H, by Mathlib's `hasDerivAt_integral_of_dominated_loc_of_deriv_le`; the bound is a bound of |X_a H| on the closed unit ball, which is compact, and the flow keeps that ball. So ∫ X_a H = 0 for every smooth H (`integral_vd_eq_zero`).
   - With H = F·G: ⟨X_a F, G⟩ = −⟨F, X_a G⟩ (`integral_vd_mul`).
   - Twice, summed over a, with step 1: ⟨Δ_K F, G⟩ = ⟨F, Δ_K G⟩ for every smooth F, G (`integral_roundLaplacian_symm`).
4. **Different characters are orthogonal.** F of character k and G of character j with k + j ≠ 0: turning by e^{iξ} multiplies ⟨F, G⟩ by e^{−i(k+j)ξ}, which is −1 at ξ = π/(k + j). So ⟨F, G⟩ = 0 (`integral_char_orth`). The pairing is bilinear, so the partner winding of k is −k.
5. **If λ is no ℓ(ℓ + 2) with ℓ = |k| + 2h, then F is orthogonal to every polynomial in z, z̄.**
   - For every polynomial P: ⟨F, T P⟩ = λ⟨F, P⟩, where T = `lapT` is −Δ_K on S³ (the draft's `neg_roundLaplacian_eq_lapT`, with step 3 and the eigen-equation) (`integral_lapT`).
   - Induction on the degree N within winding −k, the induction of the draft's `round_character_exhaustion_poly`:
     - if λ ≠ N(N + 2): T P − N(N + 2)P has lower degree (`lapT_degree_drop`), so (λ − N(N + 2))⟨F, P⟩ = 0;
     - if λ = N(N + 2): the top component of P is zero, because on winding −k only the degrees |k| + 2h occur (`winding_degree_allowed`), so P has lower degree (`integral_poly_winding`).
   - Every other winding is orthogonal by step 4. Every polynomial is a finite sum of monomials, each of one winding, so ⟨F, P⟩ = 0 for every P (`integral_poly`).
6. **Density.** The polynomials in z, z̄ on the sphere are a star subalgebra of C(S³, ℂ): conjugation sends a polynomial to the polynomial with conjugate coefficients and z ↔ z̄ (`star_polyFun`). It separates points. Mathlib's Stone–Weierstrass (`ContinuousMap.starSubalgebra_topologicalClosure_eq_top_of_separatesPoints`) gives, for every ε > 0, a polynomial P with |F̄ − P| < ε on S³ (`exists_poly_near`). Then |⟨F, F̄⟩| = |⟨F, F̄ − P⟩| ≤ M·ε·vol for every ε > 0, so ∫_{0<‖x‖<1} |F(x/‖x‖)|² dx = 0. This is an exact ε-argument; the integral is exactly zero, and no approximation enters any statement.
7. **Conclusion.** |F(x/‖x‖)|² is continuous on the open punctured ball and zero almost everywhere there, so it is zero everywhere there (Mathlib `Measure.eqOn_open_of_ae_eq`). At x = z/2, with z on S³ and F(z) ≠ 0, it is not zero. So λ = ℓ(ℓ + 2) for some h (`smoothExhaustion_complex`).

**Against the draft's list of three missing pieces** (draft lines 1150 to 1163):
- (1) "μ with Green's identity" is replaced by the pairing of step 2 with steps 1 and 3. No measure on S³ is built, and none is needed.
- (2) "density in L²(S³, μ)" is replaced by uniform density on S³ (step 6), which is stronger and needs no L² space.
- (3) "every polynomial a finite sum of eigenfunctions" is not needed in that form: the triangular induction of step 5 does the same work through the pairing.

**Then the frozen goal.** `B6d_goal_iff_draft_gap : round_character_spectrum_goal PCar PL ↔ SmoothExhaustion` (CHECK-SPIN-BRIDGE; now in the draft by FIX-SPIN-BRIDGE) with `smoothExhaustion_proved` gives `round_character_spectrum_goal_pilot`. PCar is the Pilot's carrier `SmoothRightChar` as a type and PL is the Pilot's `negRoundLap`: the geometric carrier the goal's docstring asks for, not the polynomial span.

## 2. Each lemma, with its status

Gate column: G = a general statement; I = an instance of a general statement, with no chosen number; H = a step inside a proof (pure mathematics); Def = a definition. Status of every row: **PROVED**, axioms `[propext, Classical.choice, Quot.sound]`. Line = line in `gap1_tail.lean` (add 3107 for `SpinS1Gap1.lean`).

### The headline results

| Line | Declaration | Statement (class) | Gate |
|---|---|---|---|
| 601 | `smoothExhaustion_complex` | every k ∈ ℤ, every λ ∈ ℂ, every C^∞ F of character k nonzero on S³ with −Δ_K F = λF on S³: λ = ℓ(ℓ + 2), ℓ = \|k\| + 2h | G |
| 681 | `smoothExhaustion_proved` | `SmoothExhaustion` (GAP 1 word for word) | I (real λ) |
| 696 | `round_character_spectrum_smooth_exhaustion_closed` | `type_of% @round_character_spectrum_smooth_exhaustion` | I |
| 688 | `round_character_exhaustion_poly_of_smooth` | the statement of the draft's `round_character_exhaustion_poly`, word for word | I (polynomial functions) |
| 702 | `pilotSmoothExhaustion_proved` | `PilotSmoothExhaustion` (by `smoothExhaustion_iff_pilot`) | I |
| 707 | `round_character_spectrum_goal_pilot` | `round_character_spectrum_goal PCar PL` (by `B6d_goal_iff_draft_gap`) | I |
| 712 | `rcs_exhaustion_pilot` | `Pilot.Leaf.rcs_exhaustion PCar PL` (by `B6b_exhaustion`) | I |

### The general statements the proof rests on

| Line | Declaration | Statement (class) | Gate |
|---|---|---|---|
| 157 | `roundLaplacian_eq_vd` | Δ_K F(z) = Σ_a X_a(X_a F)(z), every function F, every z ∈ ℂ² (no smoothness) | G |
| 299 | `integral_vd_eq_zero` | ∫_{0<‖x‖<1} (X_a H)(x/‖x‖) dx = 0, every a, every C^∞ H | G |
| 332 | `integral_vd_mul` | ⟨X_a F, G⟩ = −⟨F, X_a G⟩, every a, every C^∞ F, G | G |
| 347 | `integral_roundLaplacian_symm` | ⟨Δ_K F, G⟩ = ⟨F, Δ_K G⟩, every C^∞ F, G | G |
| 365 | `integral_char_orth` | ⟨F, G⟩ = 0 for F of character k, G of character j, k + j ≠ 0 (no smoothness) | G |
| 402 | `integral_lapT` | ⟨F, T P⟩ = λ⟨F, P⟩, every C^∞ eigenfunction F (λ ∈ ℂ), every polynomial P | G |
| 480 | `integral_poly` | under "λ is no ℓ(ℓ + 2) of winding k": ⟨F, P⟩ = 0 for every polynomial P | G |
| 572 | `exists_poly_near` | every continuous g on ℂ², every ε > 0: a polynomial P with \|g − P\| < ε on S³ | G |

### The steps inside the proofs (H), all PROVED

- **The flows (section 1):** `turnFrame_add`, `turnFrame_smul`, `turnFrame_turnFrame` (V_a(V_a z) = −z), `realInner_turnFrame` (V_a(z) ⟂ z, \|V_a z\| = \|z\|, every z), `rotFun_zero`, `rotFun_add`, `rotFun_smul`, `turnFrame_rotFun`, `rotFun_rotFun` (the group law), `realInner_rotFun`, `norm_toLp_rotFun`, `ofLp_rotL`, `rotFun_eq`, `contDiff_turnFrame`, `contDiff_rotFun`.
- **The field derivatives (section 2):** `deriv_flow` (for every function), `hasDerivAt_rotFun`, `hasDerivAt_flow`, `vd_eq_fderiv`, `hasDerivAt_flow_vd`, `vd_mul`, `vd_contDiff`.
- **The pairing (section 3):** `measurableSet_PBall`, `isOpen_PBall`, `ne_zero_of_mem_PBall`, `volume_PBall_lt_top`, `S3_toS3`, `norm_unitE_le`, `norm_toLp_toS3_le`, `measurable_toS3`, `continuousAt_toS3`, `exists_bound_ball`, `integrableOn_comp`, `integrableOn_mul`, `preimage_PBall`, `setIntegral_PBall_comp` (invariance under every linear isometry), `unitE_map`, `toS3_rotL`, `toS3_rotE`.
- **The polynomial induction (section 6):** `integral_polyFun_sub_smul`, `integral_polyFun_zero`, `integral_poly_winding`.
- **Density (section 7):** `continuous_coordFun`, `polyC_apply`, `star_polyFun`, `polyAlg_separatesPoints`.

### Definitions (11) and one instance

`rotFun` (the flow of the a-th frame field), `rotL` (the same as a linear isometry of ℝ⁴), `frameLin` (V_a as a real linear map), `vd` (X_a, for every function), `PBall` (the punctured open unit ball), `toS3` (x ↦ x/‖x‖), `Sph` (the unit sphere of ℝ⁴, compact), `coordFun`, `polyC` (polynomials as continuous functions on the sphere), `conjP` (conjugate coefficients, z ↔ z̄), `polyAlg` (the star subalgebra); the instance `IsFiniteMeasure (volume.restrict PBall)`.

### On file, called rather than redone (G2)

- From the draft: `roundLaplacian`, `lapT`, `neg_roundLaplacian_eq_lapT`, `lapT_degree_drop`, `lapT_mem`, `lapT_C`, `winding_degree_allowed`, `winding_character`, `windingSubmodule`, `totalDegree_le_of_top_zero`, `polyFun_contDiff`, `realInner_comm`, `norm_toLp_sq`, `S3_iff_norm`, `S3_ofLp_unitE`, `unitE_eq_real_smul`, `norm_unitE`, `unitE_of_norm_one`, `unitE_smul_pos`, `contDiffAt_unitE`, `ofLp_exp_smul`, `toLp_ne_zero`, `SmoothExhaustion`, `PilotSmoothExhaustion`, `smoothExhaustion_iff_pilot`.
- From the checker (now in the draft by FIX-SPIN-BRIDGE): `rotE`, `rotE_apply`, `PCar`, `PL`, `B6b_exhaustion`, `B6d_goal_iff_draft_gap`.
- From Mathlib: `LinearIsometryEquiv.measurePreserving`, `MeasurePreserving.setIntegral_preimage_emb`, `hasDerivAt_integral_of_dominated_loc_of_deriv_le`, `ContinuousMap.starSubalgebra_topologicalClosure_eq_top_of_separatesPoints`, `ContinuousMap.dist_apply_le_dist`, `integral_eq_zero_iff_of_nonneg`, `Measure.eqOn_open_of_ae_eq`, `norm_setIntegral_le_of_norm_le_const`, `integral_complex_ofReal`, `Integrable.of_bound`, `IsCompact.exists_bound_of_continuousOn`.

## 3. Axioms

From `run_final.txt` (run 03:42:13 to 03:42:29 PST, exit 0), checked by `audit_axioms.py` (`audit_output.txt`):
- 241 axiom lines in the whole file: 148 for the draft, 30 for the checker, 63 for this hunt.
- **This hunt: 63 of 63 print `[propext, Classical.choice, Quot.sound]`.** The checker's 30: the same.
- The draft: 147 of 148 the same. `SpaceSpin.round_character_spectrum_smooth_exhaustion` prints `[propext, sorryAx, Classical.choice, Quot.sound]`; it is the draft's own `sorry`, still in the copy, and nothing of this hunt depends on it (`#print axioms` is transitive).
- The one diagnostic is the draft's `1144:8: warning: declaration uses 'sorry'`.

Word for word, the lines that carry the result:

```text
'SpaceSpin.Gap1.smoothExhaustion_complex' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.smoothExhaustion_proved' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.round_character_exhaustion_poly_of_smooth' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.round_character_spectrum_smooth_exhaustion_closed' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'SpaceSpin.Gap1.pilotSmoothExhaustion_proved' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.round_character_spectrum_goal_pilot' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceSpin.Gap1.rcs_exhaustion_pilot' depends on axioms: [propext, Classical.choice, Quot.sound]
```

**Against the bridge-fixed draft as well.** FIX-SPIN-BRIDGE returned while this hunt ran: the draft now carries the checker's B3 to B6 in namespace `SpaceSpin` (sha256 `87859825…1604d`). The same `gap1_tail.lean`, with one line changed (`open SpaceSpin SpaceSpin.CheckBridge …` becomes `open SpaceSpin …`), compiles appended to that draft: exit 0, 63 of 63 of this hunt's declarations on the three standard axioms, the only `sorryAx` the draft's GAP theorem (`assemble_bridgefix.py`, `run_bridgefix.txt`, 03:43:10 to 03:43:25 PST).

## 4. The remaining gap

**Closed.** GAP 1 holds, and with it the frozen goal `round_character_spectrum_goal` on the Pilot's carrier as a type. No lemma is missing.

What stays open in `space-spin` is unchanged by this hunt: GAPs 2 to 5 of the reply (the identification, completeness, "once each" with irreducibility and unitarity, and the whole-wave sums). For the project manager, without a claim:
- the pairing, its invariance, the skewness of each field and the density built here are the pieces those GAPs name (μ, Green's identity, density);
- `integral_vd_mul` gives ⟨−Δ_K F, G⟩ = Σ_a ⟨X_a F, X_a G⟩, the gradient form that GAP 5 (b) reads.

None of these is proved here for those GAPs.

## 5. For the merge (the project manager's)

- Append `gap1_tail.lean` after the draft's last line, and change its one `open` line as in section 3. It compiles so (`SpinS1Gap1_bridgefix.lean`).
- The draft's `sorry` theorem (line 1144 of the checked edition, 1169 of the bridge-fixed one) stands before the machinery it would need. Two ways, the project manager's choice:
  - (a) remove it and let `round_character_spectrum_smooth_exhaustion_closed` (the same statement, by B0) stand in its place;
  - (b) move it after the appended section with the body `smoothExhaustion_proved k lam F hF hchar hne heig`.
- G2, also the project manager's choice: `round_character_exhaustion_poly` is now an instance of `smoothExhaustion_complex` (`round_character_exhaustion_poly_of_smooth`). The smooth proof calls `lapT_degree_drop` and `winding_degree_allowed`, not `round_character_exhaustion_poly`, so replacing the polynomial proof by the instance makes no circle.
- The texts that call GAP 1 open, or the frozen goal not discharged, change once the Lean is merged:
  - the reply's §2 row and §3 item 1, and "Narrowed" item 1;
  - the docstrings at draft lines 1138 to 1164 and 1268 to 1276;
  - the module note's GAP list;
  - CHECK-SPIN-BRIDGE §14 "What stays open".

  Item 9 (no watering down): a GAP that the Lean closes is not to be reported as open.
- The catalog (`catalog\verdicts.jsonl`) was not written: the brief asks for this report only. On file before this hunt, CHECK-SPIN-BRIDGE §5 and FIX-DRAFT-SPACE-SPIN's hunt found NO CANDIDATE for GAP 1; the closure is new Lean, not an answer on file.

## 6. Gate (G1 to G10), premises, laws, item 8

- **G1, the claim.** S1 (ii), exhaustion, on the smooth functions: the frozen goal `round_character_spectrum_goal` (Targets.lean lines 38 to 49), through B6d.
- **G2, not already proved.** NO CANDIDATE on file (above). Mathlib, searched only in its package folder: no Laplace–Beltrami operator, no spherical harmonics, no Peter–Weyl; its pieces are called, not redone (section 2).
- **G3, general.**
  - Every statement covers its class: every k ∈ ℤ, every λ ∈ ℂ (or ℝ, the instance), every C^∞ function, every continuous g, every a, every linear isometry of ℝ⁴, every polynomial, every ε > 0.
  - The 3 of `Fin 3` (the three frame fields) is the dimension of S³, produced by the Form.
  - The numbers that occur sit inside proofs, and no statement carries them: the radius 1 of the ball, the witness z/2, ξ = π/(k + j), and the constant (M + 1)(V + 1).
  - No approximation: step 6 is an exact ε-argument.
- **G4, no special place.** The punctured ball and the origin are the chart ℂ² ⊃ S³ inside proofs; every statement holds on all of S³ (as CHECK-SPIN-BRIDGE §10 says of the origin).
- **G5.** Answers no objection.
- **G6, not weaker.** The GAP's statement word for word (`round_character_spectrum_smooth_exhaustion_closed`), and the stronger complex form; the polynomial theorem is an instance.
- **G7, needed.** Without it the frozen goal is unproved (B6d: the goal holds exactly when GAP 1 does).
- **G8, reported.** This hunt adds 61 theorems and lemmas: 8 general statements of section 2 plus `smoothExhaustion_complex` (N = 9), 6 instances with no chosen number, 46 steps; 11 definitions, 1 instance. S = 0, W = 0, T = 0.
- **G9.** No physics proof is written here (not asked).
- **G10.** The next reviewer's brief carries G1 to G9 and asks for the GENERAL or SPECIFIC verdict on each result above.

**Premise table.**

| Premise | Label |
|---|---|
| The Form K_S = SU(2) ≃ S³, round (GEO-S-1, A1): the statement is about it | UNTRACED, as in the draft |
| Every step | DERIVED: pure mathematics from Mathlib, the draft's definitions and the checker's definitions |
| Physical premise inside any proof | none |

**Law list:** none used. **Unreviewed laws or imports this result rests on:** none.

**Item 8 (general relativity).** No premise of general relativity is touched, and the first paper appears nowhere. That the spectrum agrees with the representation theory of SU(2) is not a result; CHECK-DRAFT-SPACE-SPIN §8 stands.

**Full precision.** No number is computed; every value is exact (ℓ(ℓ + 2), π/(k + j)).

**Nothing is weakened** (item 9). No statement of the draft was changed; the GAP is closed at full strength and one stronger form is added.

## 7. Unfounded objections, each with the place that answers it

1. "Smooth exhaustion needs Peter–Weyl or spherical harmonics, which Mathlib lacks." `smoothExhaustion_complex` uses neither. Symmetry comes from the three flows (`integral_roundLaplacian_symm`), density from Stone–Weierstrass (`exists_poly_near`).
2. "The pairing is not the round measure of S³." No step needs the round measure. The steps need a pairing that reads only values on S³ (`toS3`), is invariant under the flows and under e^{iξ} (`setIntegral_PBall_comp`), and is positive on every continuous function that is nonzero somewhere on S³ (step 7, `Measure.eqOn_open_of_ae_eq`).
3. "Symmetry of Δ_K needs Green's identity on a manifold." It follows from `roundLaplacian_eq_vd` with `integral_vd_eq_zero`.
4. "The density step is an approximation." It is an exact ε-argument; ∫|F(x/‖x‖)|² dx = 0 exactly (step 1 of the proof of `smoothExhaustion_complex`).
5. "Only real λ is covered." `smoothExhaustion_complex` covers every complex λ.
6. "The frozen goal's carrier is not the draft's carrier." `B6d_goal_iff_draft_gap` and `round_character_spectrum_goal_pilot`.
7. "Δ_K is read only on S³, but F is smooth on all of ℂ²." `roundLaplacian_eq_vd` holds at every point and for every function; the pairing reads only S³; every smooth function on S³ extends to the class (CHECK-DRAFT-SPACE-SPIN, K2).

## 8. Files

In `LEAN\patterns_codex2\hunt_spin_gap1\`:

| File | What | sha256 |
|---|---|---|
| `SpinS1_copy.lean` | the draft as it stood at the start (= the checked edition) | `3f4e26813f98ae20d2a88d0925890de36f4a71a43fbde3e5ebed8ed52081adac` |
| `check_tail_copy.lean` | the checker's Lean (CHECK-SPIN-BRIDGE) | `d1beda007119d193766251adcebd0b7a98bdac08d612522db73da91883fc10e0` |
| **`gap1_tail.lean`** | **this hunt's Lean (781 lines)** | `a13575264add892c9ff5ce8c7756bb4831a1fa3589a6572a21878b5e40e4659d` |
| `SpinS1Gap1.lean` | the three above, assembled (3,888 lines; the hunt's Lean from line 3108) | `e84cb76a20d6ce15f7f3e591bb73196571970e4b95795818f4f9e09e0a3d3c34` |
| `run_final.txt` | the compile output of `SpinS1Gap1.lean` | `19fa2cb813f47972e741e455243f34da67f509f1316884968eef42c3e4871709` |
| `audit_axioms.py`, `audit_output.txt` | the axiom audit and the keyword scan | `745a0862…`, `a15ef72f…` |
| `assemble.py` | builds `SpinS1Gap1.lean` | `0bdbc06a…` |
| `SpinS1_bridgefix_copy.lean` | the draft after FIX-SPIN-BRIDGE | `87859825b53a0c8697fdacc08f362049d12e3465dc2072bea1544e6711e1604d` |
| `assemble_bridgefix.py`, `SpinS1Gap1_bridgefix.lean`, `run_bridgefix.txt` | the hunt's Lean against the bridge-fixed draft | `1a0200ff…` (assembled), `4a4c82e8…` (output) |
| `DRAFT_REPLY_copy.md` | the reply as it stood at the start | |
| `run.txt` | the last working compile (same as `run_final.txt`) | |

This report: `T\docs\space-spin\reviews\HUNT-SPIN-GAP1.md`.
