**State, Sun 6 Dec 2026, 04:06 PST (by `date`): DONE.** CHECK-SPIN-GAP1, the independent review (template T5, REV-LEAN) of HUNT-SPIN-GAP1's Lean, brief of the project manager (the 2026 Laptop), 03:52 PST. Read: `PROOF_GATE.md` (whole); T5 of `specs\THEORY_STEP_BRIEFS.md`; `docs\space-spin\reviews\HUNT-SPIN-GAP1.md` (whole) with its `gap1_tail.lean` (whole), `run_final.txt`, `audit_output.txt`, `assemble_bridgefix.py`, `audit_axioms.py`; the current draft `docs\space-spin\codex_draft\SpinS1.lean` (module note, lines 1060 to 1310, 1725 to 2200, 2860 to 3103); `reviews\FIX-SPIN-BRIDGE_HANDBACK.md` (whole); `docs\space-spin\reviews\CHECK-SPIN-BRIDGE.md` (whole); `Patterns\Finite\Targets.lean` lines 1 to 70 and `Pilot\MF\Splits.lean` lines 100 to 290 (read only); the frozen goal's row of `plan\PROOFS.json`. Nothing here uses conservation, a clock rate or a causal boundary, so `GR_PROMPT.md` was not reread. The draft, its folder and the hunt's folder were not touched.

**Headline.**
- **Every claim holds.** Verdicts: 4 AGREE, 1 AGREE AFTER CORRECTION (words only: "word for word"), 0 DOES NOT AGREE. One correction is to the hunt's merge note: its two options, as worded, do not compile. The tested edit is in section 6.
- **GAP 1 is closed in Lean, at full strength.** `SpaceSpin.Gap1.smoothExhaustion_proved : SmoothExhaustion`. Its type is the constant `SpaceSpin.SmoothExhaustion`. That constant's body and the draft's `sorry` statement are the same proposition: `rfl`, and as elaborated terms they are identical except for one proof of `Nat.AtLeastTwo (1 + 1)`, equal by proof irrelevance. The draft's statement, copied character for character (`K0b_copy`), is proved by `smoothExhaustion_proved` with no added hypothesis.
- **The frozen goal is discharged as frozen,** on the carrier and operator the Pilot builds for it. The type of `round_character_spectrum_goal_pilot` is the frozen definition `Patterns.Finite.Targets.round_character_spectrum_goal`, unchanged (sha256 `ca550a07…` in both roots), applied to `PCar`, its `Zero` and `SMul ℝ` instances, and `PL`. Unfolded, it is the frozen text with that carrier put in (one proof-irrelevant difference, as above).
- **Axioms:** all 104 constants under `SpaceSpin.Gap1` rest on `propext`, `Classical.choice` and `Quot.sound`, or on a subset of them:
  - the 61 theorems and lemmas, the 11 definitions and the instance;
  - 31 constants that Lean generates (6 rest on `propext` alone).

  `leanchecker` (in the toolchain) replays the whole compiled file: exit 0. In the compiled copy, the only constant that names `sorryAx` is the draft's own GAP theorem. In the merged copy, none does.
- **The pairing is nondegenerate** on every continuous function: ⟨F, F̄⟩ = 0 forces F = 0 on all of S³ (K2b). "Orthogonal to every polynomial ⇒ zero on S³" holds as one general statement (K2c).

# CHECK-SPIN-GAP1: the independent check of the Lean that closes GAP 1 of `space-spin`

T = `TR\`. Lean folder: `LEAN\patterns_codex2\check_spin_gap1\` (L below).
- Each Lean file was compiled with `lake env lean` from `LEAN\patterns_codex2\`. Never `lake build`.
- Nothing was written in `patterns`, `patterns_codex`, `gemini`, the draft's folder or the hunt's folder.
- No Downloads folder was opened or listed, and no search ran from `HOME` or a drive root.

## 0. What was checked, and how

| File | sha256 |
|---|---|
| the draft `T\docs\space-spin\codex_draft\SpinS1.lean`, current (after FIX-SPIN-BRIDGE), at the start and at the end of this check | `87859825b53a0c8697fdacc08f362049d12e3465dc2072bea1544e6711e1604d` |
| the hunt's `hunt_spin_gap1\gap1_tail.lean` (781 lines), at the start and at the end | `a13575264add892c9ff5ce8c7756bb4831a1fa3589a6572a21878b5e40e4659d` |
| `Patterns\Finite\Targets.lean` (the frozen goal), identical in `patterns` and `patterns_codex2` | `ca550a071bfbadb1c45ada6282c69c4488630ce20c31d7b64a8619dff3ed443b` |
| `Pilot\MF\Splits.lean` (the Pilot's carrier and leaves), identical in both roots | `b7c31c6d9bb204ce77720bc5d6eb76a0aa918c95b4b335472422021ef6e66b87` |

The compiled oleans of the last two (29 Nov 14:27 and 15:38) are newer than their sources (13:52 and 15:38). The compile prints the frozen goal exactly as its source has it (`run_check.txt`).

**The four Lean runs** (all exit 0):

1. **`L\CheckGap1.lean`** (4,142 lines).
   - Built by `assemble.py` from three pieces:
     - a copy of the current draft;
     - the hunt's file, with the one `open` line it names (`open SpaceSpin SpaceSpin.CheckBridge …` → `open SpaceSpin …`);
     - my own Lean, `check_tail.lean` (250 lines; section 4 below).
   - Command: `lake env lean -o check_spin_gap1/olean/check_spin_gap1/CheckGap1.olean check_spin_gap1/CheckGap1.lean`.
   - Run 03:58:16 to 03:58:33 PST, exit 0.
   - The one diagnostic is `1169:8: warning: declaration uses 'sorry'`, the draft's GAP theorem (`run_check.txt`).
2. **`leanchecker -v check_spin_gap1.CheckGap1`**, 03:59:57 to 04:00:16, exit 0 (`run_leanchecker.txt`).
3. **`L\MergeGap1.lean`** (3,919 lines): the draft with the edit of section 6 applied, and some test lines after it. Run 04:00:44 to 04:01:00, exit 0, with no `sorry` warning (`run_merge.txt`). It was then compiled again to an olean (same output), and `leanchecker -v check_spin_gap1.MergeGap1` gave exit 0 (`run_leanchecker_merge.txt`).
4. **`L\diag.lean` and `L\names_check.lean`.** Each imports the check's olean. They locate the differences between the elaborated statements (`run_diag.txt`) and look up every Lean name in the hunt's report (`run_names.txt`).

## 1. The statements (test 1)

**The draft's `sorry` theorem** (current draft, lines 1169 to 1174):

```lean
theorem round_character_spectrum_smooth_exhaustion (k : ℤ) (lam : ℝ) (F : (Fin 2 → ℂ) → ℂ)
    (hF : ContDiff ℝ (⊤ : ℕ∞) F)
    (hchar : ∀ (ξ : ℝ) (z : Fin 2 → ℂ),
      F (rightTurn ξ z) = Complex.exp (-((k : ℂ) * ξ) * Complex.I) * F z)
    (hne : ∃ z, S3 z ∧ F z ≠ 0) (heig : ∀ z, S3 z → -roundLaplacian F z = lam * F z) :
    ∃ h : ℕ, lam = ((k.natAbs + 2 * h : ℕ) : ℝ) * (((k.natAbs + 2 * h : ℕ) : ℝ) + 2) := by
```

**`SmoothExhaustion`** (current draft, lines 1738 to 1743): the same, written as one proposition.

```lean
def SmoothExhaustion : Prop :=
  ∀ (k : ℤ) (lam : ℝ) (F : (Fin 2 → ℂ) → ℂ), ContDiff ℝ (⊤ : ℕ∞) F →
    (∀ (ξ : ℝ) (z : Fin 2 → ℂ),
      F (rightTurn ξ z) = Complex.exp (-((k : ℂ) * ξ) * Complex.I) * F z) →
    (∃ z, S3 z ∧ F z ≠ 0) → (∀ z, S3 z → -roundLaplacian F z = (lam : ℂ) * F z) →
    ∃ h : ℕ, lam = ((k.natAbs + 2 * h : ℕ) : ℝ) * (((k.natAbs + 2 * h : ℕ) : ℝ) + 2)
```

**Character for character, whitespace normalised** (`statement_compare.txt`):
- The two texts are not identical characters.
  - The `sorry` theorem names its hypotheses as binders (`hF`, `hchar`, `hne`, `heig`) where `SmoothExhaustion` writes `→`.
  - It writes `lam * F z` where `SmoothExhaustion` writes `(lam : ℂ) * F z`.
  - Every other character is the same. No hypothesis is added, dropped or changed in meaning.
- The hunt report's section-0 quote of `SmoothExhaustion` equals the current draft's text: True.

**As elaborated terms.** The texts above are not identical characters, so I compared the elaborated terms. `diag.lean` walks the two terms leaf by leaf and finds exactly one difference.
- The two terms carry different proof terms of the proposition `Nat.AtLeastTwo (1 + 1)`. This is the witness behind the numeral `2 : ℝ` in `… + 2`. One side has the elaborator's cached `SpaceSpin.midPoint._proof_1`; the other has `Nat.instAtLeastTwoHAddOfNat …`.
- Two proofs of one proposition are equal by proof irrelevance. So the statements are one proposition.
- `K0a_type_eq : SmoothExhaustion = type_of% @round_character_spectrum_smooth_exhaustion := rfl` compiles.
- **`K0b_copy`** is the draft's statement copied character for character by `assemble.py`, only the name changed. It is proved by `Gap1.smoothExhaustion_proved k lam F hF hchar hne heig`. Its elaborated type is alpha-equal to the `sorry` theorem's (EQV-2: true).
- The type of `smoothExhaustion_proved` is the constant `SpaceSpin.SmoothExhaustion` itself (EQV-3: true). It is not a local copy: with `pp.fullNames`, every constant in the headline statements is the draft's (`SpaceSpin.rightTurn`, `SpaceSpin.S3`, `SpaceSpin.roundLaplacian`) or Mathlib's.

**Neither weaker, nor a hypothesis added.** `smoothExhaustion_complex` has the same hypotheses with λ ∈ ℂ. Its conclusion, λ = ℓ(ℓ + 2) in ℂ, is stronger: it also gives that λ is real.

**The polynomial instance.** `round_character_exhaustion_poly_of_smooth` has the statement of the draft's `round_character_exhaustion_poly` (line 1067):
- the texts are identical after whitespace normalisation;
- the elaborated terms show 0 differences (DIFF-5, EQV-5).

It is proved by one call of `smoothExhaustion_complex` at `F = polyFun P`.

**The frozen goal**, `Patterns/Finite/Targets.lean` lines 38 to 49, word for word:

```lean
/-- `S.ROUND`, S242-266, S311-345; contract D3 `round_character_spectrum`. On the smooth
right-character-`k` functions of the round `S³`, the eigenvalues of `-Δ` are exactly
`ℓ(ℓ+2)` with `ℓ = |k| + 2h`.
**Missing step:** the round Laplacian on `S³ ≃ SU(2)` and its identification with the
harmonic-polynomial action, with spectral exhaustion (an explicit polynomial eigenfunction
proves existence only). The eigenspace must be the geometric one, not defined as the
polynomial span. -/
def round_character_spectrum_goal (SmoothRightCharacter : ℤ → Type) [∀ k, Zero (SmoothRightCharacter k)]
    [∀ k, SMul ℝ (SmoothRightCharacter k)]
    (negRoundLaplacian : ∀ k, SmoothRightCharacter k → SmoothRightCharacter k) : Prop :=
  ∀ (k : ℤ) (lam : ℝ), (∃ u : SmoothRightCharacter k, u ≠ 0 ∧ negRoundLaplacian k u = lam • u) ↔
    ∃ h : ℕ, lam = ((k.natAbs + 2*h : ℕ) : ℝ) * (((k.natAbs + 2*h : ℕ) : ℝ) + 2)
```

Its row in `plan\PROOFS.json`:
- key `ROOT-L:Patterns/Finite/Targets.lean:Patterns.Finite.Targets.round_character_spectrum_goal`;
- `"state": "frozen"`;
- the row's `state_basis` says that no freeze manifest is named for it, so no sha256 of the statement is on file. The text above is the one in both roots.

**`round_character_spectrum_goal_pilot`.** Its type is the head constant `Patterns.Finite.Targets.round_character_spectrum_goal` with exactly four arguments (HEAD-6, ARG-6):
1. `SpaceSpin.PCar`;
2. `SpaceSpin.instZeroPCar`;
3. `SpaceSpin.instSMulRealPCar`;
4. `SpaceSpin.PL`.

It is alpha-equal to the left side of `B6d_goal_iff_draft_gap` (EQV-6). `K0c_goal_body` is the goal's body as written (lines 48 to 49), with `PCar` and `PL` put in, and it is proved by the same term. Against the frozen body applied to the four arguments, it shows one difference: the same `Nat.AtLeastTwo (1 + 1)` proof (DIFF-8).

**The carrier.** It is the Pilot's own:
- `PCar k := {F : E4 → ℂ // Pilot.MF.Carrier.SmoothRightChar k F}`: smooth off the origin, degree zero, right character k;
- `PL k u := negRoundLap u.1`, well defined by `B5d_round_carrier_closed`;
- `Zero` is the zero function, and `SMul ℝ` is pointwise real scaling.

`Splits.lean` line 115 names these as the goal's: "The leaf is that this operator maps the character-`k` class into itself, so that the goal's carrier and operator are these." The carrier is the geometric one, not the polynomial span, as the goal's docstring demands.

**So the frozen goal is discharged as frozen.** The frozen definition is unchanged. It is proved at the carrier and operator the Pilot builds for it, for every k ∈ ℤ and every λ ∈ ℝ, in both directions of the iff. It is proved in the compiled copies `CheckGap1.lean` and `MergeGap1.lean`. It enters the draft when the merge of section 6 is applied.

## 2. The pairing: nondegenerate, and the step from orthogonality plus density to zero (test 2)

**The pairing.** ⟨F, G⟩ = ∫_{x ∈ PBall} F(x/‖x‖)·G(x/‖x‖) dx, where:
- `PBall` = ball(0, 1) \ {0} in ℝ⁴ = `EuclideanSpace ℂ (Fin 2)`, with its `volume`;
- `toS3 x` = `WithLp.ofLp (unitE x)`.

The pairing is bilinear, not sesquilinear. So it can vanish on pairs, for example on two different characters (`integral_char_orth`); that is orthogonality, not degeneracy. The argument therefore pairs F with F̄:
- ⟨F, F̄⟩ = ∫ |F(x/‖x‖)|² dx ≥ 0;
- F̄ is in the closure of the polynomials, because the polynomials in z, z̄ are closed under conjugation (`star_polyFun`, so `polyAlg` is a star subalgebra of C(S³, ℂ)).

**Nondegenerate on the class the argument needs (the continuous functions on ℂ², read on S³).** My own Lean, compiled on the three standard axioms:
- **K2b `K2b_nondegenerate`:** for every continuous F on ℂ², if ⟨F, F̄⟩ = 0 then F z = 0 at every z of S³. So no continuous function that is nonzero somewhere on S³ has ⟨F, F̄⟩ = 0.
- **K2a `K2a_pair_conj_zero`:** for every continuous F, if ⟨F, P⟩ = 0 for every polynomial P in z, z̄, then ⟨F, F̄⟩ = 0.
- **K2c `K2c_zero_of_orth_poly`:** for every continuous F, orthogonal to every polynomial ⇒ F = 0 on all of S³. This is the step "orthogonal to every polynomial ⇒ zero" as one general statement.
- **K2d `K2d_reads_S3`:** the pairing reads F only on S³. Functions equal on S³ have equal pairings with every G.

**The step, line by line** (`gap1_tail.lean`, `smoothExhaustion_complex`, lines 601 to 676):
- **607 to 611.** By contradiction: if λ is no ℓ(ℓ + 2), then `integral_poly` gives ⟨F, P⟩ = 0 for every polynomial P.
- **612 to 617.** M bounds |F| on the closed unit ball (compact; `exists_bound_ball`), and M ≥ 0. V = vol(PBall) is finite (`volume_PBall_lt_top`).
- **619 to 647 (Step 1).** For every ε > 0:
  - `exists_poly_near`, applied to F̄ (continuous), gives P with |F̄ − P| < ε/((M + 1)(V + 1)) at every point of norm 1;
  - ⟨F, F̄⟩ = ⟨F, F̄ − P⟩, by `horth P` and `integral_sub`;
  - at every x of PBall, the integrand is at most M·ε/((M + 1)(V + 1)): x/‖x‖ has norm 1 (`norm_unitE`), so the polynomial bound applies there, and ‖toS3 x‖ ≤ 1, so the bound M applies;
  - so ‖⟨F, F̄⟩‖ ≤ ε·MV/((M + 1)(V + 1)) ≤ ε.

  Then ‖⟨F, F̄⟩‖ ≤ 0 + ε for every ε > 0, so ⟨F, F̄⟩ = 0 (`le_of_forall_pos_le_add`). This is an exact ε-argument: no approximation enters any statement.
- **649 to 661 (Step 2).**
  - ∫_{PBall} normSq(F(toS3 x)) dx = 0, as a real integral (`Complex.mul_conj`, `integral_complex_ofReal`).
  - The integrand is nonnegative and integrable, so it is 0 almost everywhere on PBall (`integral_eq_zero_iff_of_nonneg`).
  - It is continuous on the open set PBall (`continuousAt_toS3` off the origin), and Lebesgue measure is positive on open sets. So it is 0 at every point of PBall (`Measure.eqOn_open_of_ae_eq`).
- **663 to 676 (Step 3).** At z on S³ with F z ≠ 0: x₀ = z/2 is in PBall and toS3 x₀ = z, so normSq(F z) = 0, a contradiction.

**The puncture.** The origin is left out of the domain.
- It is one point, of measure 0.
- At it, `unitE 0 = 0` is not on S³.
- Every x of PBall has toS3 x on S³ (`S3_toS3`). So the eigen-equation, which holds only on S³, is used only at points of S³.

Verdict on test 2: **AGREE.** The pairing is nondegenerate on the continuous functions, and the step holds line by line.

## 3. Skewness and symmetry (test 3)

- **The flows are rotations of ℝ⁴, at every point, not only on S³.**
  - `rotFun a t = cos t·I + sin t·V_a`, with V_a real-linear (`turnFrame_add`, `turnFrame_smul`) and V_a(V_a z) = −z (`turnFrame_turnFrame`).
  - V_a z ⟂ z and |V_a z| = |z| at every z (`realInner_turnFrame`, no S³ hypothesis).
  - Hence the group law (`rotFun_rotFun`) and norm preservation (`norm_toLp_rotFun`) at every z. So `rotL a t` is a linear isometry equivalence of ℝ⁴, with inverse `rotL a (−t)`.
- **Δ_K = Σ_a X_a X_a, at every point and for every function** (`roundLaplacian_eq_vd`).
  - The draft's Δ_K differentiates along `greatCircle z (turnFrame z a)`, which is `rotFun a · z` by definition.
  - Because of the group law, the derivative along the curve at time s is X_a F at the moved point, for every function (`deriv_flow`, through Mathlib's `deriv_comp_add_const`, which needs no differentiability).
- **Invariance.**
  - For every linear isometry R of ℝ⁴: R⁻¹(PBall) = PBall (`preimage_PBall`), and ∫_{PBall} g(Rx) dx = ∫_{PBall} g(x) dx for every function g (`setIntegral_PBall_comp`, from Mathlib's `LinearIsometryEquiv.measurePreserving`; no integrability is needed).
  - x/‖x‖ commutes with every R, at every x, the origin included (`unitE_map`).
  - So t ↦ ∫ H(R_t(x/‖x‖)) dx is constant.
- **Skew.**
  - The derivative of that constant at 0 is ∫ X_a H, by differentiation under the integral sign (`hasDerivAt_integral_of_dominated_loc_of_deriv_le`). The bound is a bound C of |X_a H| on the closed unit ball, which the flow keeps, and C is integrable on the finite measure. So ∫ X_a H = 0 for every C^∞ H (`integral_vd_eq_zero`).
  - With H = FG and the Leibniz rule (`vd_mul`): ⟨X_a F, G⟩ = −⟨F, X_a G⟩ (`integral_vd_mul`).
  - Twice, and summed over a: ⟨Δ_K F, G⟩ = ⟨F, Δ_K G⟩ for every C^∞ F, G (`integral_roundLaplacian_symm`).
- **Nothing assumes what is to be proved.**
  - The hypotheses of `integral_vd_eq_zero`, `integral_vd_mul` and `integral_roundLaplacian_symm` are smoothness only: no character, no eigen-equation, no spectrum.
  - The eigen-equation enters first in `integral_lapT`, and only at the points toS3 x of S³.
  - The polynomial facts used (`neg_roundLaplacian_eq_lapT`, `lapT_degree_drop`, `winding_degree_allowed`, `lapT_mem`, `winding_character`) are proved in the draft on the three standard axioms.
  - The hunt's Lean names `round_character_exhaustion_poly` only in docstrings and in the instance `round_character_exhaustion_poly_of_smooth`. So no proof of the smooth result calls the polynomial theorem, and no circle exists.

Verdict on test 3: **AGREE.**

## 4. Axioms and emptiness (test 4)

**`#print axioms` on every declaration.**
- `run_check.txt` has 229 axiom lines: 166 for the draft and 63 for the hunt.
- 228 of them print `[propext, Classical.choice, Quot.sound]`. One prints `[propext, sorryAx, Classical.choice, Quot.sound]`: `SpaceSpin.round_character_spectrum_smooth_exhaustion`, the draft's GAP theorem.

**The environment itself** (an `#eval` in `CheckGap1.lean` runs `collectAxioms` on every constant whose name begins `SpaceSpin.Gap1`, not only on the printed ones):
- **104 constants.** 98 rest on `[propext, Classical.choice, Quot.sound]`. 6 rest on `[propext]` alone: `integral_char_orth._simp_1_1` to `_1_5` and `_1_7`, simp lemmas that Lean generates.
- **What the 104 are:**
  - 61 theorems and lemmas;
  - 11 definitions: `rotFun`, `rotL`, `frameLin`, `vd`, `PBall`, `toS3`, `Sph`, `coordFun`, `polyC`, `conjP`, `polyAlg`;
  - 1 instance: `instIsFiniteMeasureE4RestrictVolumePBall`;
  - 31 that Lean generates: 6 equation lemmas `.eq_1`, 15 `_proof_` constants and 10 `_simp_` lemmas.
- **My 12 constants** (`SpaceSpin.CheckGap1`) rest on the three.

**`sorryAx`.** The same `#eval` looks at every constant declared in the compiled file: 487 of them. Only `SpaceSpin.round_character_spectrum_smooth_exhaustion` names `sorryAx`. `#print axioms` is transitive, so no declaration of the hunt depends on it.

**The merged copy** (`run_merge.txt`):
- 228 axiom lines, all `[propext, Classical.choice, Quot.sound]`: 166 for the draft, the merged theorem among them, and 62 for the hunt;
- 473 constants declared, and none names `sorryAx`;
- the merged `SpaceSpin.round_character_spectrum_smooth_exhaustion` prints `[propext, Classical.choice, Quot.sound]`.

**The hypothesis sets are not empty** (my Lean, three standard axioms):

| Declaration | What it shows |
|---|---|
| K4a `K4a_smoothExhaustion_hyps` | For every k and every h, some real λ (= ℓ(ℓ + 2)) and some F meet every hypothesis of `SmoothExhaustion` and of `smoothExhaustion_complex`. F is nonzero on S³ (the draft's `round_character_spectrum_smooth_existence`). |
| K4b `K4b_integral_poly_hyps` | For every k, the hypotheses of `integral_poly` and `integral_poly_winding`, `hlam` included, hold together (F = 0, λ = −1). |
| K4c `K4c_char_orth_hyps` | For every k and j, functions of characters k and j that are nonzero on S³ exist (the hypotheses of `integral_char_orth`). |
| K4d `K4d_carrier_hyps` | `Pilot.Leaf.rcs_existence PCar PL`: the goal's carrier has a nonzero eigenmember for every k and h (`B6a_existence`). |

The remaining hypothesis sets are trivially nonempty:
- `integral_vd_eq_zero`, `integral_vd_mul` and `integral_roundLaplacian_symm` ask only that F or H be smooth (polynomials qualify, `polyFun_contDiff`);
- `exists_poly_near` asks only that g be continuous and ε > 0.

Verdict on test 4: **AGREE.**

## 5. No loophole (test 5)

**The keyword search in the hunt's file.** I searched `gap1_tail.lean`, comments included, for the eight words of the brief and more: `opaque`, `extern`, `implemented_by`, `axiom`, `sorry`, `admit`, `native_decide`, `unsafe`, `set_option`, `@[`, `attribute`, `macro`, `elab`, `syntax`, `notation`, `run_cmd`, `#eval`, `partial`, `local instance`, `Lean.`, `decide`, `debug`, `skipKernel`, `private`, `export`, `universe`.
- The only hits are the 63 `#print axioms` commands, which contain the word `axiom`.
- No declaration uses any of these words.

**The draft, for completeness:**
- three linter `set_option` lines (127 to 129);
- `local notation "cj" => starRingEnd ℂ` (186);
- the one `sorry` (1189).

**Shadowing.**
- The `#eval` takes every constant under `SpaceSpin.Gap1` and strips that prefix from its name. It then asks whether the rest is also a constant under any of these prefixes: the root, `SpaceSpin`, `MeasureTheory`, `Filter`, `Topology`, `Metric`, `MvPolynomial`, `Real`, `Complex`, `ContinuousMap`, `WithLp`, `PiLp`, `EuclideanSpace`. **None is.**
- The statements of the headline results print with `pp.fullNames` with the draft's and Mathlib's constants only (`run_check.txt`).

**The names in the hunt's report.** I took all 129 backticked identifiers from `HUNT-SPIN-GAP1.md` and looked each up in the compiled environment. Every Lean name resolves. The only ones not found are namespaces, hashes, folder names and the word `date`.

**`leanchecker`: available.** The toolchain `leanprover/lean4:v4.37.0-rc1` ships `leanchecker.exe`. It also ships `leanchecker-paranoid.exe`, `lean4lean.exe` and `nanoda_bin.exe`; those three were not run.
- `leanchecker -v check_spin_gap1.CheckGap1` replays every declaration of the compiled file through the kernel against the imported environment: the draft's, the hunt's and mine. Exit 0, 19 s.
- The same for the merged copy: exit 0.
- The default mode was used. `--fresh` would replay all of Mathlib as well, and was not run.
- One note on my own process. A first probe, `leanchecker --help`, treats the flag as unknown and starts on the manifest's default module (`Patterns`). I stopped it within two minutes. It writes nothing.

Verdict on test 5: **AGREE. No loophole found.**

## 6. The merge plan (test 6): the exact edit, tested in `L\MergeGap1.lean`

I did not edit the draft. `assemble.py` applies the edit to a copy of the current draft, and the copy compiles (exit 0; no `sorry`; every axiom line standard; `leanchecker` exit 0). The exact text is in `L\merge_plan_snippets.txt`. Line numbers below are those of the current draft (sha256 `87859825…`).

**The theorem keeps its name; no alias is needed.**

1. **Remove lines 1161 to 1190.** That is the GAP docstring (1161 to 1168), the `sorry` theorem with its comment block (1169 to 1189), and the blank line after it. Nothing between them and line 2872 uses the theorem as a term; it is named there only in docstrings.
2. **After line 2872 (`end SpaceSpin`)**, before line 2874 (`/-! ## The GAPs that are not Lean statements -/`), insert one blank line and then the hunt's Lean, lines 1 to 717 of `gap1_tail.lean` (through `end SpaceSpin.Gap1`), with three changes:
   - (a) Lines 1 to 5 (the header "appended to a copy") become:
     ```
     /-! ## S1 (ii), exhaustion, on the smooth functions (formerly GAP 1; HUNT-SPIN-GAP1, checked by
     CHECK-SPIN-GAP1)

     `Δ_K` is the sum of the squares of the three frame fields, whose flows are rotations of `ℝ⁴`. The
     pairing `∫_{0<‖x‖<1} F(x/‖x‖)·G(x/‖x‖) dx` is invariant under them, so each field is skew and
     `Δ_K` is symmetric; a degree induction gives orthogonality to every polynomial, and
     Stone–Weierstrass gives density. -/
     ```
   - (b) Line 11: `open SpaceSpin SpaceSpin.CheckBridge MeasureTheory Filter Topology Metric` becomes `open SpaceSpin MeasureTheory Filter Topology Metric`.
   - (c) Lines 694 to 699 are dropped: `round_character_spectrum_smooth_exhaustion_closed`, its docstring and the blank line after it. Its statement is `type_of%` of the removed theorem: it would not compile there, and once step 3 is applied it would repeat the merged theorem (G2, G7).
3. **Directly after `end SpaceSpin.Gap1`, insert:**
   ```lean

   namespace SpaceSpin

   /-- **S1 (ii), exhaustion, on the smooth functions.** For every winding `k`, every real `λ`
   and every smooth `F` on `ℝ⁴` of character `k`, nonzero somewhere on the three-sphere, with
   `−Δ_K F = λF` on the three-sphere: `λ = ℓ(ℓ + 2)`, `ℓ = |k| + 2h`. Full strength: every smooth
   character-`k` function on the three-sphere extends to this class. Instance of
   `Gap1.smoothExhaustion_complex` (this file) at real `λ`. The same statement on the frozen goal's
   carrier is `PilotSmoothExhaustion` (`smoothExhaustion_iff_pilot`); with `B6d_goal_iff_draft_gap`
   it gives the frozen goal `round_character_spectrum_goal` on the Pilot's carrier as a type
   (`Gap1.round_character_spectrum_goal_pilot`). -/
   theorem round_character_spectrum_smooth_exhaustion (k : ℤ) (lam : ℝ) (F : (Fin 2 → ℂ) → ℂ)
       (hF : ContDiff ℝ (⊤ : ℕ∞) F)
       (hchar : ∀ (ξ : ℝ) (z : Fin 2 → ℂ),
         F (rightTurn ξ z) = Complex.exp (-((k : ℂ) * ξ) * Complex.I) * F z)
       (hne : ∃ z, S3 z ∧ F z ≠ 0) (heig : ∀ z, S3 z → -roundLaplacian F z = lam * F z) :
       ∃ h : ℕ, lam = ((k.natAbs + 2 * h : ℕ) : ℝ) * (((k.natAbs + 2 * h : ℕ) : ℝ) + 2) :=
     Gap1.smoothExhaustion_proved k lam F hF hchar hne heig

   end SpaceSpin
   ```
   The statement lines are lines 1169 to 1174 of the draft, character for character; only ` := by` became ` :=`. In the merged copy, the theorem's type is `SmoothExhaustion` by `rfl`, and the leaf comparison finds one difference, the proof-irrelevant `Nat.AtLeastTwo (1 + 1)` (MERGE-DIFF).
4. **At the end of the file** (after line 3103, the end of the "Axiom audit" block), append the hunt's 62 `#print axioms` lines: lines 719 to 781 of `gap1_tail.lean`, without line 778 (`…_closed`). The draft's own line 2999, `#print axioms SpaceSpin.round_character_spectrum_smooth_exhaustion`, stays where it is: it now follows the theorem.

**G2 and G7, for the project manager to choose.** After the merge, `Gap1.round_character_exhaustion_poly_of_smooth` repeats, with 0 differences, the statement of the draft's `round_character_exhaustion_poly`.
- The draft's theorem must stay: lines 1290 and 1649 use it, before the new section.
- If the instance is dropped (with its `#print axioms` line), no claim is left unproved. Nothing references it.
- The tested copy keeps it. Either choice compiles. If it is dropped, the docstring of `round_character_exhaustion_poly` can say "also an instance of `Gap1.smoothExhaustion_complex` (below)".

**G8 for the module note, after the merge.** "Added by the merge of HUNT-SPIN-GAP1 (checked by CHECK-SPIN-GAP1):
- 60 theorems and lemmas, 11 definitions and 1 instance.
- General statements (9): `roundLaplacian_eq_vd`, `integral_vd_eq_zero`, `integral_vd_mul`, `integral_roundLaplacian_symm`, `integral_char_orth`, `integral_lapT`, `integral_poly`, `exists_poly_near`, `smoothExhaustion_complex`.
- Instances with no chosen number (5): `smoothExhaustion_proved`, `round_character_exhaustion_poly_of_smooth`, `pilotSmoothExhaustion_proved`, `round_character_spectrum_goal_pilot`, `rcs_exhaustion_pilot`. Besides these, `round_character_spectrum_smooth_exhaustion` is now an instance of `smoothExhaustion_complex`, no longer a GAP.
- Steps inside proofs: 46.
- S = 0, W = 0, T = 0 added. GAP 1 is closed, and the file has no `sorry`."

The draft's totals become 226 theorems and lemmas (166 + 60).

**The texts that call GAP 1 open, or the frozen goal not discharged.** These change with the merge (item 9: a GAP that the Lean closes is not reported as open). In the current draft:
- the module note: line 51, line 82 ("1 GAP"), lines 89 to 92, lines 105 to 111 (the first item of "## GAPs (`sorry` only in the first)") and lines 118 to 119;
- the docstring of `round_character_spectrum_poly`, lines 1296 to 1303 ("the goal is not discharged until GAP 1 … holds"; "exhaustion `PilotSmoothExhaustion` (GAP 1)");
- the section note, lines 1321 and 1326;
- docstrings at lines 1737, 1745, 1755, 1814, 1825 to 1829 ("the one `sorry`"), 2034, 2135, 2166, 2191 to 2192 ("the one `sorry` of the draft");
- the comments at lines 2888 to 2890 ("the exhaustion GAP above"; "only the smooth carrier waits on GAP 1") and 2923 to 2934 ("is GAP 1 and nothing else").

Line 731 ("it needs neither GAP 1 nor GAP 2") stays true as a statement of independence.

Outside the draft:
- `DRAFT_REPLY.md`: §2 row, §3 item 1, "Narrowed" item 1;
- CHECK-SPIN-BRIDGE §14 and §15;
- FIX-SPIN-BRIDGE_HANDBACK §4 item 1, §7 and §8.

## 7. Verdicts, one per claim

| # | Claim | Verdict |
|---|---|---|
| 1 | `SpaceSpin.Gap1.smoothExhaustion_proved : SmoothExhaustion` is proved, and it is the draft's `sorry` statement word for word | **AGREE AFTER CORRECTION** (CG1). Proved, on the three standard axioms, with nothing weaker and no added hypothesis. "Word for word" is not literally true of the two texts, binder form and arrow form. The statements are one proposition: `rfl`; as elaborated terms they are identical but for one proof of `Nat.AtLeastTwo (1 + 1)`; and the draft's text, copied character for character, is proved by it (K0b). |
| 2 | `smoothExhaustion_complex` proves it for every complex λ, and the draft's polynomial exhaustion is an instance of it | **AGREE.** Every k ∈ ℤ, every λ ∈ ℂ, every C^∞ F of character k nonzero on S³. `round_character_exhaustion_poly_of_smooth` has the polynomial theorem's statement with 0 differences and is one call. |
| 3 | `round_character_spectrum_goal_pilot : round_character_spectrum_goal PCar PL` follows on the Pilot's carrier through `B6d_goal_iff_draft_gap` | **AGREE.** `B6d_goal_iff_draft_gap.2 smoothExhaustion_proved`. Its type is the frozen definition at (`PCar`, `instZeroPCar`, `instSMulRealPCar`, `PL`). **The frozen goal is discharged as frozen** (section 1). |
| 4 | The route: three frame fields whose flows are rotations of ℝ⁴; the invariant pairing on the punctured unit ball through x/‖x‖; skew fields, symmetric Δ_K; degree induction; Stone–Weierstrass | **AGREE**, step by step (sections 2 and 3): `roundLaplacian_eq_vd`, `rotL`, `setIntegral_PBall_comp`, `integral_vd_eq_zero`, `integral_vd_mul`, `integral_roundLaplacian_symm`, `integral_poly_winding`, `integral_char_orth`, `integral_poly`, `exists_poly_near`. |
| 5 | All 63 declarations rest on `propext`, `Classical.choice` and `Quot.sound` only | **AGREE**, and more: all 104 constants under `SpaceSpin.Gap1` do, as section 4 lists (6 generated lemmas on `propext` alone). `leanchecker`: exit 0. |

## 8. Gate (G1 to G10), the GENERAL or SPECIFIC verdict on each result cited

| Result (line in `gap1_tail.lean`) | Class | Verdict |
|---|---|---|
| `smoothExhaustion_complex` (601) | every k ∈ ℤ, λ ∈ ℂ, C^∞ F of character k nonzero on S³ | GENERAL |
| `roundLaplacian_eq_vd` (157) | every function, every point of ℂ² | GENERAL |
| `integral_vd_eq_zero` (299), `integral_vd_mul` (332), `integral_roundLaplacian_symm` (347) | every a, every C^∞ H, F, G | GENERAL |
| `integral_char_orth` (365) | every k, j with k + j ≠ 0, every F, G of those characters | GENERAL |
| `integral_lapT` (402), `integral_poly` (480) | every C^∞ eigenfunction, every λ ∈ ℂ, every polynomial | GENERAL |
| `exists_poly_near` (572) | every continuous g, every ε > 0 | GENERAL |
| `smoothExhaustion_proved` (681), `round_character_exhaustion_poly_of_smooth` (688), `pilotSmoothExhaustion_proved` (702), `round_character_spectrum_goal_pilot` (707), `rcs_exhaustion_pilot` (712) | instances with no chosen number: real λ; the polynomial functions; the Pilot's carrier, the one the goal names | GENERAL (I) |
| `round_character_spectrum_smooth_exhaustion_closed` (696) | the same statement as the draft's theorem | GENERAL (I); dropped in the merge (G7) |
| the 46 steps | as in the hunt's §2 | H, no chosen number in a claim |

**Notes on the gate.**
- **G3 (CG2).** The radius 1 of the ball is in the definition `PBall`. So it is in the statements of the pairing lemmas (lines 217 to 572 that name `PBall`), not only inside proofs, as the hunt's G3 says.
  - It is a tool of the proof. The claim's class, every k, λ and F, is not narrowed by it, and no headline statement carries it.
  - Each of those lemmas would hold with the same proof for every radius r > 0. That is an observation, not a Lean statement.
  - I do not judge this SPECIFIC. It is listed so the gate's words match the Lean.
- **Other numbers.** The 3 of `Fin 3` is the number of frame fields of S³, a number the mathematics produces. The z/2, π/(k + j) and (M + 1)(V + 1) sit inside proofs. No approximation: the ε-argument is exact.
- **G4.** The origin is the origin of the chart ℂ² ⊃ S³, not a place in M³. Every statement holds on all of S³.
- **G8.** N = 9, 6 instances, 46 steps; S = 0, W = 0, T = 0. My recount of the hunt's numbers agrees.
- **G2, G7.** See section 6: `_closed` is dropped, and `_poly_of_smooth` is the project manager's choice.
- **G10.** This check gives a GENERAL or SPECIFIC verdict on each result above. All are GENERAL; none is SPECIFIC.
- **My own Lean** (K0, K2, K4) is for this check only, not for the draft. Its statements are general (every continuous F; every k, h, j), except K4b's λ = −1. That is a witness of nonemptiness, not a claim.

## 9. Corrections (for the next writer; none weakens anything)

- **CG1. The hunt's report, headline and §0 ("word for word").**
  - Old: "`SmoothExhaustion` is the type of the draft's `sorry` theorem `round_character_spectrum_smooth_exhaustion`, word for word".
  - New: "`SmoothExhaustion` and the draft's `sorry` theorem `round_character_spectrum_smooth_exhaustion` state one proposition. They are equal by `rfl`; as elaborated terms they are identical but for one proof of `Nat.AtLeastTwo (1 + 1)`, equal by proof irrelevance; and the draft's statement, copied character for character, is proved by `smoothExhaustion_proved` with no added hypothesis (CHECK-SPIN-GAP1, K0b)."
  - Why: test 1. The texts differ in form (binders against arrows, `lam` against `(lam : ℂ)`), not in meaning.
- **CG2. The hunt's §6, G3.**
  - Old: "The numbers that occur sit inside proofs, and no statement carries them: the radius 1 of the ball, …".
  - New: "The radius 1 of the ball is in the definition `PBall`, a tool of the proof, and so in the statements of the pairing lemmas. No headline statement carries it, and the claim's class is not narrowed by it. The witness z/2, ξ = π/(k + j) and the constant (M + 1)(V + 1) sit inside proofs."
- **CG3. The hunt's §5, the merge.** Old: options (a) and (b) as worded. Neither compiles as worded:
  - (a) Removing the theorem leaves `…_closed` (`type_of% @round_character_spectrum_smooth_exhaustion`) and the draft's `#print axioms` line 2999 naming a constant that no longer exists.
  - (b) Moving the theorem "after the appended section" when the tail is "appended after the draft's last line" puts the draft's line 2999 before the theorem, and `…_closed` before it as well.

  New: the edit of section 6 above, tested in `MergeGap1.lean` (exit 0, no `sorry`, `leanchecker` exit 0).
- **CG4. The hunt's §0 line numbers.** "draft line 1632" and "line 1144" are lines of the edition before FIX-SPIN-BRIDGE. In the current draft they are 1738 (`SmoothExhaustion`) and 1169 (the theorem). §5 already gives 1169.
- **CG5. The hunt's headline, "Axioms".** It is right, and incomplete. Add: "All 104 constants under `SpaceSpin.Gap1` do so, the 11 definitions, the instance and 31 generated constants included (6 generated simp lemmas on `propext` alone); `leanchecker` replays the compiled file, exit 0 (CHECK-SPIN-GAP1)."

## 10. Premises, laws, rule 8, no watering down

| Premise | Label |
|---|---|
| The Form K_S = SU(2) ≃ S³, round (GEO-S-1, A1): the statements are about it | UNTRACED, as in the draft |
| Every step of the hunt's Lean and of mine | DERIVED: pure mathematics from Mathlib, the draft's definitions and the Pilot's definitions |
| A physical premise inside any proof | none |

- **Law list:** none used. **Unreviewed laws or imports this result rests on:** none. Mathlib is mathematics.
- **Rule 8.** No premise of general relativity is touched, and the first paper appears nowhere. That the spectrum agrees with the representation theory of SU(2) is not a result (CHECK-DRAFT-SPACE-SPIN §8 stands).
- **Rule 9. Weakened: nothing.** Every correction brings words to the Lean or makes a merge compile. GAP 1 is reported closed, because the Lean closes it, and the frozen goal is reported discharged as frozen.
- **Rule 10.** Nothing is imposed. **Rule 11.** No number is computed; every value is exact.

## 11. For the project manager

- **The merge** of section 6 is ready as a one-writer step: one Lean file, `MergeGap1.lean`'s edit, and the text list.
  - Choose for `round_character_exhaustion_poly_of_smooth` (keep, or drop under G7).
  - The C11-5 clause of FIX-SPIN-BRIDGE §5, and the SPEC card's "Code: (1) GAP: Δ_K", wait for the next consistency pass as before. After the merge, the card's out-list item (ii) `round_character_spectrum_goal` can cite `SpaceSpin.Gap1.round_character_spectrum_goal_pilot`.
- **The Pilot's own root.** Its leaves `rcs_exhaustion` and `round_carrier_closed` are proved in the draft's file. The Pilot's `def`s in `patterns` are unchanged, and whether they get a pointer is for that root's writer. Nothing was written there.
- **What stays open in `space-spin`:** GAPs 2 to 5 (unchanged). The pairing, its invariance, the skewness and the density built here are pieces those GAPs name. None is claimed for them here.
- **Worked examples and specific results waiting for the author by name:** unchanged. `doublet_test` and `constant_test` are W; `axial_projection` and `axial_weight_range` are S.

## 12. For the author

Nothing to ask. The spin space's frozen spectrum goal, that a smooth wave of winding k on the round three-sphere has the eigenvalues ℓ(ℓ + 2) and no others, is now proved in Lean, on the goal's own carrier and as it was frozen. It is checked by the kernel twice, on the three standard axioms. It enters the draft when the merge is applied.

## 13. Files

In `LEAN\patterns_codex2\check_spin_gap1\`:

| File | What | sha256 |
|---|---|---|
| `SpinS1_current_copy.lean` | the draft, current | `87859825b53a0c8697fdacc08f362049d12e3465dc2072bea1544e6711e1604d` |
| `gap1_tail_copy.lean` | the hunt's Lean | `a13575264add892c9ff5ce8c7756bb4831a1fa3589a6572a21878b5e40e4659d` |
| `check_tail.lean` | my Lean: K0, K2, K4, the audit | `ba055f028172699493d71a864649eda6ebeaa2c80f6adc7b1c939732b2e746d6` |
| `assemble.py` | builds the two scratch files, `statement_compare.txt` and `merge_plan_snippets.txt` | `f70d8edda309e6bcd7b0a41bb8fdf5237fecdd2a6de556d794bfc9830fa74913` |
| `CheckGap1.lean` | draft + hunt + check | `05f08b37527266ab61cda3af9f43cb3b955fd710df968f21449209f201597e9b` |
| `run_check.txt` | its compile output | `eb89746a79f171323236912428b48d7d0ee37ad6a5aac683a4567d93c714f7ce` |
| `MergeGap1.lean` | the merge plan applied to a copy, with test lines | `f735a7c3a129cc189f3f348e7aad623eee32522a09caff41cb28718d11308da5` |
| `run_merge.txt`, `run_merge2.txt` | its compile outputs (the second writes the olean) | `849d6e03498cc87824e00b2f162273ce55550a432c7463773d91ce697809c51a`, `b05594392c0bdf68ca3e19fb36fab389dc2a1f1c34d039e581742f836e9d0d9d` |
| `olean\check_spin_gap1\CheckGap1.olean` | for `leanchecker` | `21a2c5ec255cd55db10ebab4419677f60eb6df706876b55e4c92a3670093e5bf` |
| `olean\check_spin_gap1\MergeGap1.olean` | for `leanchecker` | `54da4c1ee72ca56920d7d68b28b8f3f16bcef928f2267773a6d220117b6e69f4` |
| `run_leanchecker.txt` | the replay of `CheckGap1` | `d44ae7a790e993aaf2eac632fcd490b3821c855bc2e8fd3d9f8d194b0466e613` |
| `run_leanchecker_merge.txt` | the replay of `MergeGap1` | `24a3d2a4078eb6fe5065df8529ed7f78f0656e6ebd19da4b6d5db78373ab4667` |
| `diag.lean`, `run_diag.txt` | the leaf-by-leaf comparison of statements | `8b582f39c05a43024b36c515eee2241413739b14d8ce9d91df41d5a093b9c7c0`, `16759675330f1a52ba933754fae73a63fc55ffb02e098c0c3bbf769904e41b7a` |
| `names_check.lean`, `run_names.txt` | the names of the hunt's report, looked up | `0e269fdead2c036b08436a6978f032a77d4d7bafe4084902df5a6a1ab88451a1`, `73b09233147cdb01d86dcc91a322254939126138e9b2031674280839d78f281b` |
| `statement_compare.txt` | the text comparison | `bfaa5a0d9d924d2b1d54b90e7f1056f0b6b352a7bc746b662c136053e0132a94` |
| `merge_plan_snippets.txt` | the exact merge text | `7021ec6614a577f42645d5fdedceb87951f49945600309bc4baf0f387f65b7c3` |

This report: `T\docs\space-spin\reviews\CHECK-SPIN-GAP1.md`.
