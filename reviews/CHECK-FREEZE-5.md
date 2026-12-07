# CHECK-FREEZE-5: the independent check of the proposed round-5 freeze (179 new rows, and the two general forms added by msg_1465)

**State:** DONE, Sunday 6 December 2026, 17:45 to 18:07 PST (by `date`), the 2026 Laptop. Model opus. Template T3 of `specs\THEORY_STEP_BRIEFS.md`; method of `reviews\CHECK-FREEZE-ROUND3-A.md`. Composed by `reviews\CHECK-FREEZE-5_work\compose_report.py` from `rows.json` (the harness refused the checker's direct write of report files). Read first: `PROOF_GATE.md` (rule 12, G1 to G10), `specs\PRE_PROOF_GATE.md`, `plan\FROZEN.json`'s `_how_to_read`, `tools\freeze_hash.py`, the gate reports `PRE-PROOF-GATE-W1.md`, `-W2.md` (their REWRITE forms and findings), `-P.md` and `-P.json` (the PLACE verdicts, the cut-downs, the section 5 flags). Then the proposal (`plan\FROZEN_PROPOSED_ROUND5.json`, `reviews\FREEZE-PREP-5.md`), the 40 cards of `proof_cards\` behind the 44 new statements, the two general-form cards and `reviews\GENERAL-FORMS-R545-R549.md`, and the scratch files. I did not write the proposal. **Nothing edited** outside my two folders: FROZEN.json, the proposal, every card, every root and `gemini` are unchanged. No `lake build`; nothing written in a root; one Lean process at a time (each run waited until no `lean.exe` or `lake.exe` ran); no sub-agents; no Downloads folder; no recursive search from the home folder or a drive root; Python as `python -I -B -X utf8`. Work: `reviews\CHECK-FREEZE-5_work\` (`check_place.py`, `check_place_out.json` and `.txt`, `compose_report.py`, `rows.json`, `place_statements.txt`, `write_statements.txt`). Lean copies, tests and logs: `LEAN\patterns_codex2\check_freeze_5\` (`run_all.sh`; `lake -d LEAN/<root> env lean <file>`). Physics rules 7 to 14 held: every statement checked here is mathematics with its physical premises carried as hypotheses, labelled on its card; no law is introduced; nothing here says the internal spaces are orthogonal or that they are not.

## 0. In brief

- **Verdicts on 181 rows** (the 179 new rows and the two general forms of msg_1465): DO NOT FREEZE 2, FREEZE 177, FREEZE AFTER CORRECTION 2.
- **FREEZE AFTER CORRECTION (2): `charge_action_euler_lagrange` (R469) and `squashed_character_dispersion` (R473).** Both write `ContDiff ℝ ⊤`. In this Mathlib the order of `ContDiff` is `WithTop ℕ∞` and `⊤` is `ω`: **analytic**, not smooth (`((⊤ : WithTop ℕ∞)) = ω := rfl` elaborates; the elaborator unfolds `ContDiff ℝ ⊤ h` to a Taylor series with analytic terms). **R469 as proposed is false:** its variations h are analytic on ℝ × ℝ with compact support, hence zero (proved here in Lean, `check_analytic_compact_support_zero`, on `propext`, `Classical.choice`, `Quot.sound`), so the left side of (i) holds for every u, and the iff asserts the Euler–Lagrange equation for every C² u with fixed ends; u(t, ξ) = (t − t_m)²·sin(πξ/L)·e with t_m = (t₀ + t₁)/2 fails it (ü = 2 sin(πξ/L) e ≠ 0 inside, while v²u″ − Ω₀²u vanishes at t = t_m). The card says "variations h of class C^∞": corrected to `ContDiff ℝ ∞ h`. **R473 as proposed is narrower than its card** (F analytic; the card: F smooth): corrected to `ContDiff ℝ ∞ F`. Both corrected texts elaborate in the patterns root (exit 0, 0 errors); texts and hashes in section 4. No other row uses `⊤` as a `ContDiff` order (all 265 rows scanned; R124 and R125 write `∞`).
- **DO NOT FREEZE (2): R220 `modal_energy_sum`, R238 `overlap_factorizes`**, as the brief directs: the gate asks a restatement of each and none is on file; what each needs is in section 7.
- **Hashes:** `sha256_full` and `sha256` (v1) recompute from the statement text for all 179 rows (22 rows hold a depth-0 `let` or `have`, where the two cuts differ; both match).
- **The 135 placements:** each found by name in its proving file (one declaration of the name, no modifier), the whole statement equal to the row's character for character (file and line in section 6). The three cut-downs are as the gate says: R130 is conjunct (i) exactly; R671 is OE-3's conjunct (iii) exactly; R547 is all but (ii′), and the GAP `coupling` is a `have` inside the (ii′) bullet only, so the kept conjuncts are proved without it. G3, G4 re-read on all 135: no special place; three number flags for the PM, none changing a verdict (R606 two modes, R211's two-mode witness, R772's fixed block 2 • 1; section 6).
- **Elaboration (step 3), re-run here on byte copies (sha256 equal to FREEZE-PREP-5's files):** all 11 scratch files and the general-forms file, exit 0, 0 errors, `sorry` counts as reported (Geo 8, Math 21, MinScale 3, Flavour 6, Gemini 3, Quarks 1, Charge 1, Excl 1, R130_i 1, R671_iii 1, R547 1; general forms 4).
- **The two narrowings (section 3): both REQUIRED.** R475 (2) needs G of class C²: with Φ only admitted (C¹) the identity fails (Φ = h(cos²η), h′ continuous and nowhere differentiable: the frozen `hopfLaplacian` is 0 on the chart while `sphereGrad Φ Φ` > 0). R496 (2) needs C symmetric for a general C: computed failure without it (a non-symmetric C, an explicit solution, the rate is 1/2 where the statement says 0); and it does not narrow the card, whose C is the profile matrix, symmetric by (1) (the card's step 3).
- **Hypotheses on a card that the mathematics does not use** (findings; each statement is at its card's strength, so the verdict stays FREEZE; a STRONGER text is available for the PM): R473 hF (after the correction) and λ > 0; R440 2 ≤ |T|; R495 ε = ±1; R497 κ > 0, ω > 0; R516 F continuous; R493 g C¹ (continuity suffices); R262 T₀ > 0; R469 v > 0, Ω₀ > 0 (after the correction).
- **The seven cards not written:** six reasons confirmed (a definition has to be decided first); R644 needs no definition decision, only the writing (section 8).
- **The two additions (msg_1465):** `antisymmetric_norm_gram` and `two_port_share_lossless`: each the same as its card, true, general, elaborates; R545 (iii) and R549 are their instances by substitution: **FREEZE** (hashes in section 5.1).

## 1. How the check was made

- `check_place.py`: for each of the 179 new rows, the statement's whole cut and v1 cut by `freeze_hash.py`'s own functions (imported by path, unchanged), both hashes against the row; the statement found in the row's proving file (`proof_on_file`, else `file_frozen`; for WRITE rows the FREEZE-PREP-5 scratch file) by name, any `private`/`protected` modifier or attribute allowed before the keyword, cut with the same function, and compared character for character (`statement_as_proved` for the three restricted rows, whose `sha256_full_as_proved` also recomputes). Output: 179 of 179 EXACT, every hash recomputed; no name declared twice in its file.
- Every placement statement read for G3, G4 (`place_statements.txt`), with a scan of every number, every `Fin n` and every `L`: each `L` is a linear map or the length of a carrier interval, never the special place of PROOF_GATE point 4.
- Each of the 44 new statements read against its card (inputs, output, pseudo code, the gate's REWRITE form where there is one) and checked as mathematics: is it true, is each hypothesis needed, is it at the card's strength (section 5). Definitions read where a statement's truth rests on them (`QuadraticForm`, `IsSpectral`, `ModesComplete`, `sphereAdmitted`, `sphereGrad`, `hopfLaplacian`, `roundLaplacian` (Laplacian.lean:113), `Packet`, `pairing`, `Pass`, `d`, `portAmplitude`, `portIntensity`, `evolveF`, `FlavourFEModes`, `joinedRods`, `heldMetric`, `chargeAction`, `restSpectrum`, `variable_every_direction`, the R552 definitions), by reading only.
- Lean: byte copies of the 12 files run here; `TopOrder.lean` (the meaning of `⊤`); `FP5_Charge_fix.lean` (R469 corrected, and the lemma that an analytic function on ℝ × ℝ with compact support is zero); `FP5_Geo_fix.lean` (R473 corrected); `FP5_Charge_fix_axioms.lean` (`#print axioms` of that lemma). `narrow_r496.py` (sympy): the R496 computation.

| Lean run (here) | Root | Exit | Errors | `sorry` |
|---|---|---|---|---|
| FP5_Math | patterns_codex2 | 0 | 0 | 21 |
| FP5_Excl | patterns_codex2 | 0 | 0 | 1 |
| FP5_R130_i | patterns_codex2 | 0 | 0 | 1 |
| FP5_R671_iii | patterns_codex2 | 0 | 0 | 1 |
| GeneralForms545549 | patterns_codex2 | 0 | 0 | 4 |
| FP5_MinScale | patterns | 0 | 0 | 3 |
| FP5_Flavour | patterns | 0 | 0 | 6 |
| FP5_Quarks | patterns | 0 | 0 | 1 |
| FP5_Charge | patterns | 0 | 0 | 1 |
| FP5_R547 | patterns | 0 | 0 | 1 |
| FP5_Geo | patterns | 0 | 0 | 8 |
| FP5_Gemini | gemini (file in this folder) | 0 | 0 | 3 |
| TopOrder (this check) | patterns_codex2 | 0 | 0 | 0 |
| FP5_Charge_fix (this check) | patterns | 0 | 0 | 1 (R469 only; the lemma is proved) |
| FP5_Charge_fix_axioms | patterns | 0 | 0 | 1; the lemma on [propext, Classical.choice, Quot.sound] |
| FP5_Geo_fix (this check) | patterns | 0 | 0 | 8 |

## 2. Hashes

All 179: `sha256_full` is the sha256 of the statement (the whole cut reproduces the statement exactly); `sha256` is the v1 cut's hash. 157 rows have the two equal; 22 differ (14 placements, 8 new statements: a depth-0 `let` or `have`), and both recompute. The two added rows: hashes computed here from the scratch file (`freeze_hash.py` and `--v1`); their text equals the review's (GENERAL-FORMS-R545-R549 sections 2.2 and 3.2) character for character.

## 3. The two narrowings

### 3.1 R475 (2): Φ = G ∘ hopf with G of class C². REQUIRED.

The card: "for Φ, Ψ admitted (sphereAdmitted), sphereGrad Φ Ψ = −∫ ⟨L_g Φ, Ψ⟩ dμ_S". `sphereAdmitted` asks G of class C¹ only, and L_g Φ (the frozen `hopfLaplacian`) takes a derivative of ∂_ηΦ. **The case that fails without C²:** k = 0, G(z) = h(|z₁|²) with h(s) = ∫₀ˢ W, W continuous and nowhere differentiable (G is C¹ and of character 0, so Φ = G ∘ hopf = h(cos²η) is admitted). Then sin η cos η · ∂_ηΦ = −2 sin²η cos²η · W(cos²η) is nowhere differentiable on (0, π/2), so Lean's `deriv` gives 0 there; Φ does not depend on α, β; so `hopfLaplacian Φ` is 0 on the open chart and the right side is 0 for Ψ = Φ, while `sphereGrad Φ Φ` = ∫ 4 sin²η cos²η W(cos²η)² dμ_S > 0. (With h′ the Cantor function instead, L_g Φ exists almost everywhere and the identity still fails at Ψ = 1: the singular part of ∂_η(sin η cos η ∂_ηΦ) is lost.) Classically L_g Φ is not defined for such Φ. So the narrowing is the one the mathematics requires; FREEZE-PREP-5 told it (rule 9). C² on all of ℂ² is no narrower than C² near S³ (Φ depends on G on S³ only; G̃(z) = ρ(|z|)G(z/|z|) with ρ smooth, 1 near |z| = 1, 0 near 0, is C² on ℂ², of the same character, equal to G on S³). Ψ stays admitted (C¹), as the card says.

### 3.2 R496 (2): C symmetric. REQUIRED for a general C; no narrowing of the card.

d/dτ(E_F + H_int) = Iε̇ xᵀCx/2 + Iε ẋᵀ(Cᵀ − C)x/2 for every C (computed; FREEZE-PREP-5's prose writes the extra term with C − Cᵀ, a sign slip in the prose only; the term is nonzero either way). **The case that fails without symmetry:** S = Fin 2, C = [[0, 1], [0, 0]], I = 1, ε ≡ 1 (so the stated rate is 0), ω = (1, 1); x₂ = sin τ, x₁ = cos τ − (sin τ)/2 + (τ cos τ)/2 solve the driven equations (residuals 0), and d/dτ(E_F + H_int) = 1/2 + τ/4 − sin(2τ)/8, which is 1/2 at τ = 0 (`narrow_r496.py`). The card's C is the profile matrix C_jk = ⟨φ_j, p φ_k⟩, symmetric by (1) (its step 3: "C is symmetric (from (1))"), so the statement, over every symmetric C, covers the card's (2) and is wider in I and ω (not asked positive).

## 4. The corrections

**`charge_action_euler_lagrange`**, corrected (`FP5_Charge_fix.lean`, elaborated in the patterns root: exit 0, 0 errors), sha256_full `aeaa2ba0914cf81cc1600e208d0ef3d6678e0e9511ae094ad8bdab1ea0736eb9`, sha256 (v1) `aeaa2ba0914cf81cc1600e208d0ef3d6678e0e9511ae094ad8bdab1ea0736eb9`:

```lean
theorem charge_action_euler_lagrange (α v Ω₀ L t₀ t₁ : ℝ) (hα : 0 < α) (hv : 0 < v)
    (hΩ : 0 < Ω₀) (hL : 0 < L) (ht : t₀ < t₁)
    {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V] [FiniteDimensional ℝ V]
    (u : ℝ × ℝ → V) (hu : ContDiffOn ℝ 2 u (Set.Icc t₀ t₁ ×ˢ Set.Icc 0 L))
    (hb0 : ∀ t ∈ Set.Icc t₀ t₁, u (t, 0) = 0) (hbL : ∀ t ∈ Set.Icc t₀ t₁, u (t, L) = 0) :
    ((∀ h : ℝ × ℝ → V, ContDiff ℝ ∞ h → HasCompactSupport h →
        tsupport h ⊆ Set.Ioo t₀ t₁ ×ˢ Set.Ioo 0 L →
        HasDerivAt (fun s : ℝ => chargeAction α v Ω₀ t₀ t₁ L (u + s • h)) 0 0) ↔
      ∀ p ∈ Set.Ioo t₀ t₁ ×ˢ Set.Ioo 0 L,
        fderiv ℝ (fun q => fderiv ℝ u q (1, 0)) p (1, 0) =
          v ^ 2 • fderiv ℝ (fun q => fderiv ℝ u q (0, 1)) p (0, 1) - Ω₀ ^ 2 • u p) ∧
    (∀ (n : ℕ+) (e : V) (A A' A'' : ℝ → ℝ), e ≠ 0 → (∀ t, HasDerivAt A (A' t) t) →
      (∀ t, HasDerivAt A' (A'' t) t) →
      ((∀ p : ℝ × ℝ,
          fderiv ℝ (fun q => fderiv ℝ (fun r : ℝ × ℝ => (A r.1 * Real.sin (n * π * r.2 / L)) • e) q
            (1, 0)) p (1, 0) =
          v ^ 2 • fderiv ℝ (fun q => fderiv ℝ (fun r : ℝ × ℝ =>
            (A r.1 * Real.sin (n * π * r.2 / L)) • e) q (0, 1)) p (0, 1) -
          Ω₀ ^ 2 • (A p.1 * Real.sin (n * π * p.2 / L)) • e) ↔
        ∀ t, A'' t = -((v ^ 2 * (n * π / L) ^ 2 + Ω₀ ^ 2) * A t)) ∧
      v ^ 2 * (n * π / L) ^ 2 + Ω₀ ^ 2 = restSpectrum v L Ω₀ n ^ 2)
```

**`squashed_character_dispersion`**, corrected (`FP5_Geo_fix.lean`, elaborated in the patterns root: exit 0, 0 errors), sha256_full `cfd8dfed26fbab387daa272eb87c7956cbdfba5e30def7609c9e4ceb9a74d3ee`, sha256 (v1) `cfd8dfed26fbab387daa272eb87c7956cbdfba5e30def7609c9e4ceb9a74d3ee`:

```lean
theorem squashed_character_dispersion (k : ℤ) (lam : ℝ) (hlam : 0 < lam)
    (F : (Fin 2 → ℂ) → ℂ) (hF : ContDiff ℝ ∞ F)
    (hk : ∀ (ξ : ℝ) (z : Fin 2 → ℂ),
      F (Complex.exp (ξ * Complex.I) • z) = Complex.exp (-((k : ℝ) * ξ) * Complex.I) * F z)
    (μ : ℂ) :
    ((∀ z : Fin 2 → ℂ, ‖z 0‖ ^ 2 + ‖z 1‖ ^ 2 = 1 → -squashedLaplacian lam F z = μ * F z) ↔
      (∀ z : Fin 2 → ℂ, ‖z 0‖ ^ 2 + ‖z 1‖ ^ 2 = 1 →
        -SpaceSpin.roundLaplacian F z = (μ - ((lam⁻¹ ^ 2 - 1 : ℝ) : ℂ) * (k : ℂ) ^ 2) * F z)) ∧
    (∀ l : ℕ, (∀ z : Fin 2 → ℂ, ‖z 0‖ ^ 2 + ‖z 1‖ ^ 2 = 1 →
        -SpaceSpin.roundLaplacian F z = ((l : ℂ) * ((l : ℂ) + 2)) * F z) →
      ∀ z : Fin 2 → ℂ, ‖z 0‖ ^ 2 + ‖z 1‖ ^ 2 = 1 →
        -squashedLaplacian lam F z =
          ((l : ℂ) * ((l : ℂ) + 2) + ((lam⁻¹ ^ 2 - 1 : ℝ) : ℂ) * (k : ℂ) ^ 2) * F z)
```

The only change in each is the order of `ContDiff`: `⊤` (= `ω`, analytic) becomes `∞` (smooth), as each card says. `∞` is Mathlib's scoped notation (`open scoped ContDiff`, as the modules of R124 and R125 need too); the Lean writer opens it in the module (an `open` is not part of the statement). Rule 9: neither correction weakens anything; each widens the proposed text back to its card's class, and R469's makes a false text true.

## 5. The 44 new statements, each against its card

| Row | Statement | Against the card (strength) | Hypotheses (named and needed) | G3, G4 | Text at | Verdict | Note |
|---|---|---|---|---|---|---|---|
| R271 | `modesComplete_of_parseval` | SAME as the card's GEN-PARSEVAL (the gate's REWRITE): D linear on Q.admitted, hD, (a), (b) as listed | all needed; (a) is ModesComplete.l2 itself, (b) gives .energy since grad(e_j, φ) = λ_j·coord_j φ (checked: the term is λ_j‖coord_j φ‖², 0 at λ_j = 0) | GENERAL (every 𝕜, K, V, every Q with IsSpectral) | FP5_Geo.lean:1235 | **FREEZE** |  |
| R271 | `interval_modes_complete` | SAME (the instance on the frozen intervalForm, the admitted C¹ core; part (b) HOLD as the card says) | the Form's constants only | GENERAL in the Form's class (every m, coeff, speed, size, V, b) | FP5_Geo.lean:1250 | **FREEZE** | The HOLD of part (b) is the card's split, not a weakening. |
| R274 | `interval_isMember` | SAME | the Form's constants only | GENERAL in the Form's class | FP5_Geo.lean:1258 | **FREEZE** |  |
| R265 | `circle_modes_complete` | SAME (circleForm, twisted = false, the C¹ core; part (b) HOLD) | the Form's constants only (the card: not used by the proof) | GENERAL in the Form's class (every θ₀) | FP5_Geo.lean:1266 | **FREEZE** |  |
| R273 | `circle_isMember` | SAME | the Form's constants only | GENERAL in the Form's class | FP5_Geo.lean:1274 | **FREEZE** |  |
| R276 | `twisted_isMember` | SAME (circleForm, twisted = true) | the Form's constants only | GENERAL in the Form's class | FP5_Geo.lean:1282 | **FREEZE** |  |
| R475 | `roundLaplacian_eq_hopf_operator` | (1) SAME; (2) NARROWER than the card's words ('Φ, Ψ admitted'), told by FREEZE-PREP-5: Φ = G ∘ hopf with G of class C² and character k | (2)'s C² is REQUIRED (section 3.1: the case that fails); C² on ℂ² is no narrower than C² near S³ (radial extension keeps the character); Ψ admitted only, as the card | GENERAL (every C² F near S³, every interior point of the chart; every k, V) | FP5_Geo.lean:1299 | **FREEZE** | The narrowing is the one the mathematics requires: L_g Φ needs second derivatives. |
| R473 | `squashed_character_dispersion` | NARROWER than the card: `ContDiff ℝ ⊤ F` is analytic in this Mathlib (⊤ = ω), the card says smooth | hF is not used by the mathematics at all (the character relation alone gives X_ξ²F = −k²F); hlam (λ > 0) is the class of squashings, not used either | GENERAL in k, λ, F | FP5_Geo.lean:1322 | **FREEZE AFTER CORRECTION** | Corrected to `ContDiff ℝ ∞ F` (the card's class). STRONGER available: drop hF (and hlam); for the PM. |
| R268 | `odds_centre_offset_every_wave` | SAME ((i) the covariance written out, checked by algebra; (ii), (iii), (iv) as the card) | all needed (w ≥ 0 for (iv) and E_p w > 0) | GENERAL (every finite ι, every real vector space E) | FP5_Math.lean:12 | **FREEZE** | Root: the card names two (SPEC F-2: gr root; audit: ROOT-L); the controller decides. The text does not depend on it. |
| R284 | `tilted_mean_strict` | SAME ((3) 'any nonempty open set' is the card's 'any nonempty open interval': equivalent) | htwo needed for (1) and (3) | GENERAL | FP5_Math.lean:27 | **FREEZE** |  |
| R270 | `separated_card_le` | SAME as the card's general bound; its instance (N_a) not written: N_a has no Lean definition (told by FREEZE-PREP-5) | hr needed; hR needed (R < 0 can make the right side negative) | GENERAL (every finite-dimensional normed E) | FP5_Math.lean:38 | **FREEZE** | The instance is a substitution at its place of use once N_a is defined; not a weakening of this text. |
| R428 | `spin_turn_cos_sin` | SAME (N continuous linear, N∘N = id, NormedSpace.exp, no completeness: the series lies in span{1, N}, finite-dimensional, so it is summable) | all needed | GENERAL | FP5_Math.lean:46 | **FREEZE** |  |
| R428 | `spin_turn_isometry` | WIDER than the card (N linear, not asked continuous) | hN, hsym needed (the cross terms cancel because ⟨x, Nx⟩ is real; ‖Nx‖ = ‖x‖) | GENERAL | FP5_Math.lean:53 | **FREEZE** |  |
| R440 | `parity_joint_strict` | SAME | hab needed (a singleton X_s forces J = univ); hT (2 ≤ |T|) is on the card but not used: the parity set works for every finite T | GENERAL | FP5_Math.lean:63 | **FREEZE** | STRONGER available: drop hT. |
| R474 | `turn_signs_agree` | NARROWER in the scalars (a field, the card: a division ring: the tensor products need a commutative ring; told), WIDER in ε and z (not asked ±1, z not asked central) | hin, horb, hk, hT, hT0 needed | GENERAL | FP5_Math.lean:74 | **FREEZE** | The field narrowing is required by the definition of the tensor product used. |
| R553 | `su2_characters_trivial` | SAME | none | GENERAL (every character; SU(2) is the claim's group) | FP5_Math.lean:89 | **FREEZE** |  |
| R773 | `se_sum_bound` | SAME | MemLp 2 needed | GENERAL (every probability space, every finite family) | FP5_Math.lean:94 | **FREEZE** |  |
| R815 | `store_pairing_bound_and_freedom` | SAME ((iii) under E_H > 0 and every E_f > 0, as the card) | hr needed for c_f ∈ [0, 1] | GENERAL | FP5_Math.lean:101 | **FREEZE** |  |
| R735 | `sign_inversion_all` | SAME as the gate's REWRITE form | hL needed | GENERAL (every finite Rates, Bins, every K) | FP5_Math.lean:112 | **FREEZE** |  |
| R732 | `widen_coding` | SAME as the gate's REWRITE (every share i; the family's dimension as the finrank of the column-sum kernel, N(N − 1) for every N, 0 at N = 0) | the column sums 1/2 are the coding's definition (2Q = Σr) | GENERAL (every N) | FP5_Math.lean:122 | **FREEZE** |  |
| R565 | `one_phase_on_any_clock` | SAME | hq needed (FTC and uniqueness) | GENERAL (every index type) | FP5_Math.lean:133 | **FREEZE** |  |
| R630 | `c3_b_prime` | SAME as the gate's form ((b′) at y = k·w; the gate allows it as one line in C3's freeze) | hk needed (k = 0 makes the map constant) | GENERAL | FP5_Math.lean:140 | **FREEZE** | G2 note: one HasFDerivAt.comp step; the gate's REWRITE ('no new proof': one line) is met; the PM may keep it at its place of use instead. |
| R630 | `c3_g_prime` | SAME as the gate's form ((g′) := signed_one_sided at kv′ = 2q0 − kv: each hypothesis and the conclusion map exactly, checked) | all needed | GENERAL | FP5_Math.lean:146 | **FREEZE** | G2 note: a one-line instance of signed_one_sided (R629, placed this round); the gate's form. |
| R516 | `receiver_circle_modes_general_vi` | SAME | hu, hper, hwave needed; hF (F continuous) is on the card but not used (hwave holds pointwise) | GENERAL (every ν, F, every C² periodic solution, every n) | FP5_Math.lean:152 | **FREEZE** | STRONGER available: drop hF. |
| R517 | `receiver_circle_modes_general_vii` | SAME as the card's general mean; the instance clause is at its place of use (told) | hmodes needed (n = m = 0 gives cos²δ), hω needed | GENERAL (every finite mode set, every c, δ) | FP5_Math.lean:164 | **FREEZE** |  |
| R525 | `stationary_branch_exists` | SAME (exactly stationary_receiver's hd, h0, hbranch; the implicit function theorem at ∂_z = κω² ≠ 0) | hκω needed | GENERAL | FP5_Math.lean:173 | **FREEZE** |  |
| R748 | `off_image_no_signal` | SAME | hR, hq needed | GENERAL | FP5_Math.lean:180 | **FREEZE** |  |
| R272 | `killing_integration_step` | SAME (the carrier's orthonormal derivatives as data; real V) | hc, hint needed | GENERAL (every measure space, every finite A) | FP5_Math.lean:189 | **FREEZE** |  |
| R496 | `profile_matrix_general` | (1) SAME; (2) WITH C symmetric (C.IsSymm), which the card's list does not name but its step 3 uses ('C is symmetric (from (1))'): the card's C is the profile matrix, symmetric by (1), so (2) covers it; WIDER in I and ω (not asked positive) | C.IsSymm REQUIRED for a general C (section 3.2: computed failure without it); 1 ≤ m, n in (1) are the modes' range (the identity holds for every m, n) | GENERAL (every integrable p, every m, n; every finite S) | FP5_Math.lean:198 | **FREEZE** | The added hypothesis is required and does not narrow the card's class. |
| R262 | `almost_periodic_return` | SAME | hQ, hε needed; hT₀ (0 < T₀) not needed (T₀ ≤ 0 follows from T₀ = 1) | GENERAL (countable discrete spectrum, every measure) | FP5_MinScale.lean:14 | **FREEZE** |  |
| R190 | `pairing_shift_across_occupied` | SAME | hy needed | GENERAL | FP5_MinScale.lean:20 | **FREEZE** |  |
| R217 | `least_step_in_closed_family` | SAME | hc, hS, hne needed | GENERAL (every closed S) | FP5_MinScale.lean:26 | **FREEZE** |  |
| R492 | `phase_safe_reading` | SAME | hI, hω, hsum needed (without hsum the tsum is 0 and (iii) fails) | GENERAL | FP5_Flavour.lean:11 | **FREEZE** |  |
| R493 | `carried_action_substitution` | SAME | hgC (C¹) is on the card; continuity of g on |V| < c is all the substitution uses | GENERAL | FP5_Flavour.lean:21 | **FREEZE** | STRONGER available: ContinuousOn for hgC. |
| R494 | `tag_share_general` | SAME (Ω ≠ 0 as the card; the sum is real, so the frequencies k ≥ 1 decide) | hΩ needed | GENERAL | FP5_Flavour.lean:31 | **FREEZE** |  |
| R495 | `flavour_timing_invariant` | SAME | hε (ε_k = ±1) on the card, not used: (b) holds for every real ε, (c) carries its own hypothesis | GENERAL (every m, n, x, Ω) | FP5_Flavour.lean:41 | **FREEZE** | STRONGER available: drop hε. |
| R497 | `free_quadrature_evolution` | SAME (two conjuncts: every ω, and the family ω_n = nω₁ giving evolveF) | hκ and 0 < ω are on the card, not used (z′ = −iωz for every κ, ω) | GENERAL | FP5_Flavour.lean:53 | **FREEZE** |  |
| R499 | `flight_own_time_limit` | SAME (for V ≥ C the iff rests on Lean's sqrt convention, as the card marks; the load-bearing direction 0 < τ_F → V² < C² holds in either reading) | hC, hl, hH needed | GENERAL | FP5_Flavour.lean:66 | **FREEZE** |  |
| R263 | `joinedRods_det` | SAME (every finite dimension) | hn needed | GENERAL (every dimension of E) | FP5_Gemini.lean:17 | **FREEZE** |  |
| R263 | `joinedRods_heldMetric` | SAME (three coordinates: heldMetric is on Fin 3, the allowed one time and three distance coordinates; the general fact is joinedRods_det) | hΓ needed (at Γ = 0 Lean's 1/0 = 0 breaks the identity) | GENERAL in its allowed case | FP5_Gemini.lean:23 | **FREEZE** |  |
| R631 | `inertia_clause_every_direction` | SAME as the gate's REWRITE (variable_every_direction's hypotheses with the off totals); the card's line 'χ = κ' at κ = 0 (χ = 0) falls outside hχ, where the claim is trivial (gam 0 = 1, the momentum reading 0) | all needed (χ ≠ 0 lets hP give the unweighted balance at κ > 0) | GENERAL (every direction, every κ ≥ 0, every χ ≠ 0) | FP5_Gemini.lean:42 | **FREEZE** | G2 note: one line from variable_every_direction, the gate's form. Rule 8: no one-clock premise. |
| R447 | `delta_inverse_general` | SAME (0 < N added as the card says) | hN, add, exhaust needed (H_ADD and DN_exhaust UNTRACED, carried) | GENERAL (every N) | FP5_Quarks.lean:12 | **FREEZE** |  |
| R469 | `charge_action_euler_lagrange` | FALSE AS PROPOSED: `ContDiff ℝ ⊤ h` is analytic (⊤ = ω); an analytic h on ℝ × ℝ with compact support is 0 (proved here); so (i)'s left side holds for every u and the iff asserts the Euler–Lagrange equation for every C² u with fixed ends | after correction: hα needed (α = 0 makes S ≡ 0), hL needed for (ii), ht needed; hv, hΩ not used | GENERAL (every n, every V, every C² u) | FP5_Charge.lean:19 | **FREEZE AFTER CORRECTION** | Corrected to `ContDiff ℝ ∞ h` (the card: 'variations h of class C^∞'); the module opens `ContDiff` for `∞`. |
| R552 | `one_body_det` | SAME (checked: only σ = id survives in ⟨σP, A_i P⟩ for orthonormal v) | hv needed | GENERAL (every N, every ι) | FP5_Excl.lean:28 | **FREEZE** |  |

### 5.1 The two statements added by the coordinator (msg_1465)

| Row | Statement | Against the card | Hypotheses | G3, G4 | sha256_full | Verdict |
|---|---|---|---|---|---|---|
| R545 (iii) general form | `antisymmetric_norm_gram` | SAME as the card; true (the double sum over σ, τ reindexes to n!·Σ_ρ sign ρ Π_j ⟨x_j, x_ρj⟩ = n!·det gram); R545 (iii) is its instance n = 2, P v = v 0 ⊗ v 1 (TensorProduct.inner_tmul gives hprod), unit a, b | hprod needed; P's multilinearity is not used (hprod alone fixes the norm): the card's class | GENERAL (every n, V, H, family x, no norm fixed) | `9d5a259564a51842413ebbff9a0663d41516fcd16e614f4bac72159635f5ed5b` | **FREEZE** |
| R549 general form | `two_port_share_lossless` | SAME as the card; true (for every 2 × 2 unitary, conj(U00U11)·U01U10 = −|U00|²|U01|² = −T(1 − T)); R549 is its instance U = c[[1, 1], [1, −1]], T = 1/2, unit a, b | hU needed (a lossy mixer misses the key product); w ∈ [0, 1] is the share's class (the mixture identity holds for every real w) | GENERAL (every lossless two-port mixer, every a, b; two ports by the author's 'agreed.' to no N-port form) | `315f8a8838d5812efa1e09e4e6ccd13fc1553d98f9023f0e918764d831cddffe` | **FREEZE** |

## 6. The 135 placements

Each found by name in its file (one declaration of that name, no modifier), its whole statement equal to the row's character for character (the three restricted rows: the text as proved equal to the file, then the restriction read against the gate); both hashes recomputed.

| Row | Statement | File:line | Text | Hashes | Verdict | Note |
|---|---|---|---|---|---|---|
| R121 | `at_once_at_N_clock_rates` | `derive_theorem_a_n\DeriveTheoremAN.lean`:114 | EXACT | full + v1 recompute | **FREEZE** |  |
| R122 | `energy_part_iff_affine` | `derive_momentum_units\MomentumUnits.lean`:175 | EXACT | full + v1 recompute | **FREEZE** |  |
| R123 | `free_iff_lamb` | `derive_free_family\DeriveFreeFamily.lean`:90 | EXACT | full + v1 recompute | **FREEZE** |  |
| R124 | `kept_along_every_event_direction_iff` | `derive_theorem_t_families\TheoremTFamilies.lean`:290 | EXACT | full + v1 recompute | **FREEZE** |  |
| R125 | `kept_along_every_place_direction_iff` | `derive_theorem_t_families\TheoremTFamilies.lean`:243 | EXACT | full + v1 recompute | **FREEZE** |  |
| R126 | `member_leaves_compact` | `derive_free_family\DeriveFreeFamily.lean`:181 | EXACT | full + v1 recompute | **FREEZE** |  |
| R127 | `momentum_map_from_push` | `derive_momentum_units\MomentumUnits.lean`:272 | EXACT | full + v1 recompute | **FREEZE** |  |
| R128 | `no_energy_factor_at_crossing` | `derive_free_family\DeriveFreeFamily.lean`:214 | EXACT | full + v1 recompute | **FREEZE** |  |
| R129 | `reading_as_covector` | `derive_momentum_units\MomentumUnits.lean`:45 | EXACT | full + v1 recompute | **FREEZE** |  |
| R130 | `regridding_keeps_balance_iff` | `derive_momentum_units\MomentumUnits.lean`:82 | EXACT | full + v1 recompute | **FREEZE** | RESTRICTED as the gate says: conjunct (i) of the text as proved, exactly ((ii) a duplicate of delayed_law_breaks_momentum (c)); its hash as proved recomputes. |
| R131 | `shared_time_one_energy_factor` | `derive_free_family\DeriveFreeFamily.lean`:25 | EXACT | full + v1 recompute | **FREEZE** |  |
| R236 | `decomposition_on_stretch` | `derive_own_surface_general\OwnSurfaceGeneral.lean`:47 | EXACT | full + v1 recompute | **FREEZE** |  |
| R671 | `boundary_from_total_overlap` | `overlap_edge\OverlapEdge.lean`:241 | EXACT | full + v1 recompute | **FREEZE** | RESTRICTED as the gate says: conjunct (iii) of OE-3 exactly ((i) rfl, (ii) a duplicate); the four unused binders and hypotheses of (i), (ii) leave with them. |
| R672 | `clock_map` | `edge_clock\EdgeClock.lean`:160 | EXACT | full + v1 recompute | **FREEZE** |  |
| R185/R186 (general form) | `crossing_of_negative_derivative` | `check_freeze_round3_b\fix_DeriveMeetingClass_fix_copy.lean`:177 | EXACT | full + v1 recompute | **FREEZE** |  |
| R463 | `modal_spectrum_realizable` | `fix_drafts_5\GeneralBatch2.lean`:779 | EXACT | full + v1 recompute | **FREEZE** |  |
| R599 | `separable_motion_keeps_each_circulation` | `fix_drafts_6\GeneralBatch3.lean`:1531 | EXACT | full + v1 recompute | **FREEZE** |  |
| R600 | `fixed_energy_path_to_partner` | `fix_drafts_6\GeneralBatch3.lean`:1596 | EXACT | full + v1 recompute | **FREEZE** |  |
| R601 | `neutral_at_every_time_iff` | `fix_drafts_6\GeneralBatch3.lean`:1720 | EXACT | full + v1 recompute | **FREEZE** |  |
| R602 | `uniform_coupling_keeps_total` | `fix_drafts_6\GeneralBatch3.lean`:1850 | EXACT | full + v1 recompute | **FREEZE** |  |
| R603 | `odd_phase_difference` | `fix_drafts_6\GeneralBatch3.lean`:2087 | EXACT | full + v1 recompute | **FREEZE** |  |
| R604 | `partner_and_exchange_table` | `fix_drafts_6\GeneralBatch3.lean`:2180 | EXACT | full + v1 recompute | **FREEZE** |  |
| R606 | `reverse_difference_identity` | `fix_drafts_6\GeneralBatch3.lean`:2252 | EXACT | full + v1 recompute | **FREEZE** |  |
| R606 | `reverse_difference_two_modes` | `fix_drafts_6\GeneralBatch3.lean`:2271 | EXACT | full + v1 recompute | **FREEZE** | G3 flag (not a verdict change): the class is two modes (Fin 2), the threshold the mathematics produces beside reverse_difference_fourier's N ≥ 3; the general identity is reverse_difference_identity. |
| R606 | `reverse_difference_fourier` | `fix_drafts_6\GeneralBatch3.lean`:2418 | EXACT | full + v1 recompute | **FREEZE** | The gate's listed note: general in N; the table is one chosen table per N (a witness for an existential claim). |
| R763 | `placements_agree_without_index_reading` | `fix_drafts_2\PatternMath.lean`:67 | EXACT | full + v1 recompute | **FREEZE** |  |
| R763 | `matched_placement_count` | `fix_drafts_2\PatternMath.lean`:122 | EXACT | full + v1 recompute | **FREEZE** |  |
| R764 | `rate_windows_fix_no_spacing` | `fix_drafts_2\PatternMath.lean`:212 | EXACT | full + v1 recompute | **FREEZE** |  |
| R764 | `rate_window_set` | `fix_drafts_2\PatternMath.lean`:153 | EXACT | full + v1 recompute | **FREEZE** |  |
| R772 | `nuisance_rank_any` | `fix_drafts_2\PatternMath.lean`:262 | EXACT | full + v1 recompute | **FREEZE** | G3 flag for the PM: the nuisance block is fixed at 2 • 1 (the draft: 'the specified input, one independent amplitude per row', Form IP1/IP2/IP4, UNTRACED); the conclusion holds for every invertible block, so a wider text is available (B with IsUnit B). The gate's check B passed it. |
| R143 | `pass_translate` | `fix_gc\DeriveGC_fix_copy.lean`:664 | EXACT | full + v1 recompute | **FREEZE** | Private step (the gate P places it inside its caller; CHECK-FREEZE-ROUND3-A had DO NOT FREEZE, G2: one line from translate_pairing). Frozen as a private step: the text is fixed, no public claim. |
| R171 | `least_under_comparison` | `fix_derive_step_obs\CheckStepObs_fix.lean`:488 | EXACT | full + v1 recompute | **FREEZE** | Private step (as above; ROUND3-A: G7, a step inside least_step_motion). |
| R211 | `bounded_form_no_floor` | `fix_gc\DeriveGC_fix_copy.lean`:979 | EXACT | full + v1 recompute | **FREEZE** | The two modes (Fin 2) are the witness inside an existence, for every unbounded S, every Q, c, η, ℓ: a general counterexample class. |
| R211 | `form_floor_iff` | `fix_gc\DeriveGC_fix_copy.lean`:1029 | EXACT | full + v1 recompute | **FREEZE** |  |
| R211 | `form_cap_iff` | `fix_gc\DeriveGC_fix_copy.lean`:1082 | EXACT | full + v1 recompute | **FREEZE** |  |
| R211 | `form_energy_bound` | `fix_gc\DeriveGC_fix_copy.lean`:1068 | EXACT | full + v1 recompute | **FREEZE** | Private step. |
| R216 | `keep_iff_unique` | `fix_drafts_3\CollapseFusion.lean`:104 | EXACT | full + v1 recompute | **FREEZE** |  |
| R224 | `no_outcome_without_totals` | `fix_drafts_3\Drafts\CollapseDecay.lean`:175 | EXACT | full + v1 recompute | **FREEZE** |  |
| R224 | `face_support` | `fix_rolls_at\CollapseFusion.lean`:232 | EXACT | full + v1 recompute | **FREEZE** | Private step. |
| R239 | `phase_sources` | `fix_drafts_3\CollapseFusion.lean`:124 | EXACT | full + v1 recompute | **FREEZE** |  |
| R252 | `split_share_curved` | `fix_drafts_3\Drafts\CollapseDecay.lean`:254 | EXACT | full + v1 recompute | **FREEZE** |  |
| R255 | `survival_product` | `fix_drafts_3\Drafts\CollapseDecay.lean`:33 | EXACT | full + v1 recompute | **FREEZE** |  |
| R255 | `channel_shares` | `fix_drafts_3\Drafts\CollapseDecay.lean`:300 | EXACT | full + v1 recompute | **FREEZE** |  |
| R422 | `AttrStandingWaves.turn_action_general` | `theory_repo\docs\attr-standing-waves\codex_draft\AttrStandingWaves.lean`:101 | EXACT | full + v1 recompute | **FREEZE** |  |
| R423 | `AttrStandingWaves.tripPhase_not_implied_general` | `theory_repo\docs\attr-standing-waves\codex_draft\AttrStandingWaves.lean`:86 | EXACT | full + v1 recompute | **FREEZE** |  |
| R425 | `change_requires_collapse` | `theory_repo\docs\attr-standing-waves\codex_draft\AttrStandingWaves.lean`:182 | EXACT | full + v1 recompute | **FREEZE** |  |
| R540 | `AttrExclusion.slot_symmetric_commutes` | `fix_drafts_2\AttrExclusion.lean`:124 | EXACT | full + v1 recompute | **FREEZE** |  |
| R541 | `AttrExclusion.class_volumes_add` | `fix_drafts_2\AttrExclusion.lean`:82 | EXACT | full + v1 recompute | **FREEZE** |  |
| R542 | `AttrExclusion.invariant_pair_sign` | `fix_drafts_2\AttrExclusion.lean`:376 | EXACT | full + v1 recompute | **FREEZE** |  |
| R543 | `AttrExclusion.kind_character` | `fix_drafts_2\AttrExclusion.lean`:296 | EXACT | full + v1 recompute | **FREEZE** |  |
| R544 | `AttrExclusion.block_exchange_sign` | `fix_drafts_2\AttrExclusion.lean`:320 | EXACT | full + v1 recompute | **FREEZE** |  |
| R546 | `AttrExclusion.repeated_state_lift` | `fix_drafts_2\AttrExclusion.lean`:178 | EXACT | full + v1 recompute | **FREEZE** |  |
| R547 | `AttrExclusion.release_route_stops` | `fix_drafts_2\AttrExclusion.lean`:716 | EXACT | full + v1 recompute | **FREEZE** | RESTRICTED as the gate says: all but (ii′); the GAP `coupling` is a `have` inside the (ii′) bullet only (AttrExclusion.lean:793 to 803; its uses 808 to 823), so the kept conjuncts are proved without it. |
| R548 | `AttrExclusion.filled_family` | `fix_drafts_2\AttrExclusion.lean`:551 | EXACT | full + v1 recompute | **FREEZE** |  |
| R563 | `exp_involution` | `fix_drafts_6\GeneralBatch3.lean`:273 | EXACT | full + v1 recompute | **FREEZE** |  |
| R564 | `handed_reading` | `fix_drafts_6\GeneralBatch3.lean`:405 | EXACT | full + v1 recompute | **FREEZE** |  |
| R566 | `two_boost_actions` | `fix_drafts_6\GeneralBatch3.lean`:665 | EXACT | full + v1 recompute | **FREEZE** |  |
| R567 | `K2_overtake_reverses` | `check_general_batch_3\GeneralBatch3Check.lean`:2658 | EXACT | full + v1 recompute | **FREEZE** | Its home as conjunct (iii) of two_boost_actions waits on H2 (the gate); the text is fixed now. |
| R568 | `boosted_norm_eigen` | `fix_drafts_6\GeneralBatch3.lean`:1097 | EXACT | full + v1 recompute | **FREEZE** |  |
| R568 | `family_rigidity` | `fix_drafts_6\GeneralBatch3.lean`:939 | EXACT | full + v1 recompute | **FREEZE** |  |
| R568 | `boosted_shares` | `fix_drafts_6\GeneralBatch3.lean`:978 | EXACT | full + v1 recompute | **FREEZE** |  |
| R569 | `time_lifts_general` | `fix_drafts_6\GeneralBatch3.lean`:1132 | EXACT | full + v1 recompute | **FREEZE** |  |
| R570 | `mirror_form_general` | `fix_drafts_6\GeneralBatch3.lean`:1156 | EXACT | full + v1 recompute | **FREEZE** |  |
| R571 | `wu_from_polarization` | `fix_drafts_6\GeneralBatch3.lean`:1270 | EXACT | full + v1 recompute | **FREEZE** |  |
| R574 | `turn_angle_every_direction` | `prove_row50\Row50Angle.lean`:1139 | EXACT | full + v1 recompute | **FREEZE** | CHECK-PROVE-ROW-50 PASS; frozen with row 50. |
| R582 | `path_comparison_centre_force` | `fix_drafts_4\AttrMagnetism.lean`:113 | EXACT | full + v1 recompute | **FREEZE** |  |
| R582 | `calibrated_momentum_rate` | `fix_drafts_4\AttrMagnetism.lean`:197 | EXACT | full + v1 recompute | **FREEZE** |  |
| R582 | `m1_gauge` | `fix_drafts_4\AttrMagnetism.lean`:138 | EXACT | full + v1 recompute | **FREEZE** |  |
| R582 | `uniform_drive_impulse` | `fix_drafts_4\AttrMagnetism.lean`:218 | EXACT | full + v1 recompute | **FREEZE** |  |
| R582 | `path_angle_loop` | `fix_drafts_4\AttrMagnetism.lean`:268 | EXACT | full + v1 recompute | **FREEZE** |  |
| R587 | `independently_preparable_joint_readings` | `fix_drafts_4\AttrMagnetism.lean`:511 | EXACT | full + v1 recompute | **FREEZE** |  |
| R588 | `sampled_readout_general` | `fix_drafts_4\AttrMagnetism.lean`:750 | EXACT | full + v1 recompute | **FREEZE** |  |
| R588 | `sampled_pair_moments` | `fix_drafts_4\AttrMagnetism.lean`:943 | EXACT | full + v1 recompute | **FREEZE** |  |
| R590 | `susceptibility_identity` | `fix_drafts_4\AttrMagnetism.lean`:832 | EXACT | full + v1 recompute | **FREEZE** |  |
| R590 | `susceptibility_signs` | `fix_drafts_4\AttrMagnetism.lean`:971 | EXACT | full + v1 recompute | **FREEZE** |  |
| R591 | `curl_has_no_source` | `fix_drafts_4\AttrMagnetism.lean`:857 | EXACT | full + v1 recompute | **FREEZE** |  |
| R613 | `Anti.continued_readings_general` | `fix_drafts_4\GeneralBatch1.lean`:203 | EXACT | full + v1 recompute | **FREEZE** |  |
| R614 | `Anti.modal_room_general` | `fix_drafts_4\GeneralBatch1.lean`:261 | EXACT | full + v1 recompute | **FREEZE** |  |
| R627 | `rest_invariant_superadditive` | `fix_drafts_4\GeneralBatch1.lean`:634 | EXACT | full + v1 recompute | **FREEZE** |  |
| R629 | `centre_momentum_every_clock` | `fix_c3_8f\DeriveEnergyC3Scratch.lean`:61 | EXACT | full + v1 recompute | **FREEZE** |  |
| R629 | `whole_energy` | `fix_c3_8f\DeriveEnergyC3Scratch.lean`:93 | EXACT | full + v1 recompute | **FREEZE** |  |
| R629 | `ratio_dichotomy` | `check_derive_energy_c3\CheckEnergyC3.lean`:264 | EXACT | full + v1 recompute | **FREEZE** |  |
| R629 | `positive_first_order` | `fix_c3_8f\DeriveEnergyC3Scratch.lean`:389 | EXACT | full + v1 recompute | **FREEZE** |  |
| R629 | `signed_one_sided` | `check_derive_energy_c3\CheckEnergyC3.lean`:213 | EXACT | full + v1 recompute | **FREEZE** |  |
| R629 | `internal_legendre` | `fix_c3_8f\DeriveEnergyC3Scratch.lean`:84 | EXACT | full + v1 recompute | **FREEZE** | Private step. |
| R629 | `cq_hasFDerivAt` | `fix_c3_8f\DeriveEnergyC3Scratch.lean`:118 | EXACT | full + v1 recompute | **FREEZE** | Private step. |
| R629 | `positive_one_sided` | `fix_c3_8f\DeriveEnergyC3Scratch.lean`:332 | EXACT | full + v1 recompute | **FREEZE** | Private step. |
| R629 | `same_derivative_at_touch` | `fix_c3_8f\DeriveEnergyC3Scratch.lean`:367 | EXACT | full + v1 recompute | **FREEZE** | Private step. |
| R639 | `space_floor_needs_inside` | `fix_gc\DeriveGC_fix_copy.lean`:792 | EXACT | full + v1 recompute | **FREEZE** | One placement for two register rows (R639 and R269). |
| R639 | `space_floor_needs_inside_class` | `fix_gc\DeriveGC_fix_copy.lean`:846 | EXACT | full + v1 recompute | **FREEZE** |  |
| R640 | `least_step_motion_on_db` | `fix_share_m\ShareM_fix.lean`:1106 | EXACT | full + v1 recompute | **FREEZE** |  |
| R640 | `shares_of_actions` | `fix_share_m\ShareM_fix.lean`:1093 | EXACT | full + v1 recompute | **FREEZE** | Private step. |
| R641 | `db_iff_rest_momentum_zero` | `fix_share_m\ShareM_fix.lean`:988 | EXACT | full + v1 recompute | **FREEZE** |  |
| R100 | `Charge.registered_angle_not_charge` | `fix_drafts_4\GeneralBatch1.lean`:132 | EXACT | full + v1 recompute | **FREEZE** |  |
| R115 | `fin_part_satisfiable` | `fix_derive_opt\DeriveOpt.lean`:781 | EXACT | full + v1 recompute | **FREEZE** |  |
| R115 | `bin_of_action` | `fix_derive_opt\DeriveOpt.lean`:767 | EXACT | full + v1 recompute | **FREEZE** | Private step. |
| R116 | `centre_smul` | `check_freeze_round3_b\fix_DeriveApart.lean`:128 | EXACT | full + v1 recompute | **FREEZE** |  |
| R119 | `circle_modes_general_spectrum` | `fix_drafts_7\GeneralBatch4.lean`:530 | EXACT | full + v1 recompute | **FREEZE** |  |
| R119 | `circle_profiles_any_phase` | `fix_drafts_6\GeneralBatch3.lean`:2635 | EXACT | full + v1 recompute | **FREEZE** |  |
| R119 | `circle_profile_zeros` | `fix_drafts_7\GeneralBatch4.lean`:648 | EXACT | full + v1 recompute | **FREEZE** |  |
| R119 | `circle_form_pairing` | `fix_drafts_7\GeneralBatch4.lean`:709 | EXACT | full + v1 recompute | **FREEZE** |  |
| R119 | `circle_scaling` | `fix_drafts_7\GeneralBatch4.lean`:754 | EXACT | full + v1 recompute | **FREEZE** |  |
| R213 | `distinguishable_times` | `derive_grain\GrainPremise.lean`:64 | EXACT | full + v1 recompute | **FREEZE** | Root pending (SPEC H4); the text does not depend on the root. |
| R213 | `distinguishable_placements` | `derive_grain\GrainPremise.lean`:92 | EXACT | full + v1 recompute | **FREEZE** | Root pending (SPEC H4). |
| R213 | `d_le_dist` | `derive_grain\GrainPremise.lean`:77 | EXACT | full + v1 recompute | **FREEZE** | Root pending (SPEC H4). |
| R214 | `history_total_kept_iff` | `fix_drafts_5\GeneralBatch2.lean`:888 | EXACT | full + v1 recompute | **FREEZE** |  |
| R214 | `history_total_kept` | `fix_drafts_5\GeneralBatch2.lean`:921 | EXACT | full + v1 recompute | **FREEZE** |  |
| R215 | `fixed_end_interval_spectrum` | `fix_drafts_7\GeneralBatch4.lean`:338 | EXACT | full + v1 recompute | **FREEZE** |  |
| R215 | `fixed_end_interval_fields` | `fix_drafts_7\GeneralBatch4.lean`:409 | EXACT | full + v1 recompute | **FREEZE** |  |
| R217 | `pure_time_top_strict` | `fix_derive_tick\DeriveTick.lean`:455 | EXACT | full + v1 recompute | **FREEZE** |  |
| R220 | `modal_energy_sum` | `fix_drafts_7\GeneralBatch4.lean`:252 | EXACT | full + v1 recompute | **DO NOT FREEZE** | DO NOT FREEZE in this round (the brief): the gate asks a restatement on c2's class; section 7. |
| R221 | `modal_totals_kept` | `fix_drafts_7\GeneralBatch4.lean`:67 | EXACT | full + v1 recompute | **FREEZE** |  |
| R226 | `odds_join_iff_filtered` | `theory_repo\docs\wf-born-rule\derive\scripts\lean\OddsGeneralScratch.lean`:171 | EXACT | full + v1 recompute | **FREEZE** | Root pending (the author's B10). |
| R238 | `overlap_factorizes` | `fix_drafts_4\GeneralBatch1.lean`:561 | EXACT | full + v1 recompute | **DO NOT FREEZE** | DO NOT FREEZE in this round (the brief): the gate asks a restatement as PairingData's FACTOR instance; section 7. |
| R259 | `granularity_two_form_period` | `fix_drafts_7\GeneralBatch4.lean`:871 | EXACT | full + v1 recompute | **FREEZE** |  |
| R259 | `granularity_two_form_on_leaf` | `fix_drafts_7\GeneralBatch4.lean`:1132 | EXACT | full + v1 recompute | **FREEZE** |  |
| R259 | `every_line_has_a_chart` | `fix_drafts_7\GeneralBatch4.lean`:1210 | EXACT | full + v1 recompute | **FREEZE** |  |
| R259 | `lineChart_injective` | `fix_drafts_7\GeneralBatch4.lean`:982 | EXACT | full + v1 recompute | **FREEZE** |  |
| R264 | `domain_tests_general` | `theory_repo\docs\attr-standing-waves\codex_draft\AttrStandingWaves.lean`:198 | EXACT | full + v1 recompute | **FREEZE** |  |
| R446 | `whole_charge_range` | `fix_drafts_4\GeneralBatch1.lean`:405 | EXACT | full + v1 recompute | **FREEZE** |  |
| R481 | `colour_wave_cone` | `fix_drafts_5\GeneralBatch2.lean`:317 | EXACT | full + v1 recompute | **FREEZE** |  |
| R482 | `line_count_iff` | `fix_drafts_5\GeneralBatch2.lean`:513 | EXACT | full + v1 recompute | **FREEZE** |  |
| R483 | `colour_forward_rows` | `fix_drafts_5\GeneralBatch2.lean`:583 | EXACT | full + v1 recompute | **FREEZE** |  |
| R483 | `colour_wave_scale_invariance` | `fix_drafts_5\GeneralBatch2.lean`:612 | EXACT | full + v1 recompute | **FREEZE** |  |
| R484 | `trip_readings` | `check_colour_c6\CheckColourC6.lean`:70 | EXACT | full + v1 recompute | **FREEZE** |  |
| R532 | `Charge.closed_height` | `fix_drafts_4\GeneralBatch1.lean`:107 | EXACT | full + v1 recompute | **FREEZE** |  |
| R652 | `separate_readings_match` | `fix_drafts_4\GeneralBatch1.lean`:745 | EXACT | full + v1 recompute | **FREEZE** |  |
| R707 | `QuarkUp.capacity` | `fix_drafts_3\QuarkUp.lean`:252 | EXACT | full + v1 recompute | **FREEZE** |  |
| R708 | `countBound` | `fix_drafts_3\QuarkUp.lean`:289 | EXACT | full + v1 recompute | **FREEZE** |  |
| R714 | `QuarkUp.noPartReading` | `fix_drafts_3\QuarkUp.lean`:488 | EXACT | full + v1 recompute | **FREEZE** |  |
| R745 | `unrouted_no_reading_of_empty` | `fix_drafts_2\PatternMath.lean`:29 | EXACT | full + v1 recompute | **FREEZE** |  |
| R777 | `sum_fixes_no_part` | `fix_drafts_4\GeneralBatch1.lean`:371 | EXACT | full + v1 recompute | **FREEZE** |  |
| R787 | `stable_iff_no_separating_option` | `fix_drafts_3\Drafts\CollapseDecay.lean`:237 | EXACT | full + v1 recompute | **FREEZE** |  |
| R791 | `constants_procedure` | `theory_repo\docs\build-particle-overview\codex_draft\BuildParticleOverview.lean`:208 | EXACT | full + v1 recompute | **FREEZE** |  |
| R797 | `energy_closed` | `fix_drafts_3\Drafts\CollapseDecay.lean`:696 | EXACT | full + v1 recompute | **FREEZE** |  |

## 7. R220 and R238: DO NOT FREEZE in this round, and what each needs

- **R220 `modal_energy_sum`** (text as proved: `fix_drafts_7\GeneralBatch4.lean`; a Hilbert basis e of H, a closed, nonnegative, symmetric form B on a subspace D, the eigen relation). The gate (P, check C): "Restated on c2's class (QuadraticForm with IsMember as a hypothesis) before its freeze." It needs: (1) the restated text: Q : QuadraticForm 𝕜 K V with hQ : Q.IsMember; K, d, r := Q.coeff, Q.speed, Q.size; λ_j := Q.eig j; x_j := Q.coord j; (i) E = Σ E_j and (ii) the b_j clauses; (2) one point settled before writing (rule 9): the text as proved takes φ̇ in all of H, while ModesComplete.l2 holds on Q.admitted only; a restatement with φ̇ ∈ Q.admitted is narrower in φ̇ unless it reaches the L² closure of 𝒜 (ModesComplete's docstring says "in L² on the closure of 𝒜"; its Lean field does not); the restated text says which, and tells it if narrower; (3) a G2 re-check: on c2's class, (i) is close to ModesComplete.l2 (on φ̇) with ModesComplete.energy (on φ) and `energy_eq`, possibly ONE-LINE, leaving (ii) as the new content; (4) the restated proof (the proof on file is for the Hilbert-basis form) and its check; then hash and freeze.
- **R238 `overlap_factorizes`** (text as proved: `fix_drafts_4\GeneralBatch1.lean`; every σ-finite X, Y, 𝕜, every L² a, b, u, v with A = a·u, B = b·v). The gate: "Restated as PairingData's FACTOR instance (after_overlap, Fix 32) before its freeze." It needs: (1) `PairingData` (DERIVE-OVERLAP's OV-DEF, `docs\geometry-where-when-what\derive\scripts_overlap\DeriveOverlap.lean:45`, after Fix 32) frozen first as a definitions row (it is neither in FROZEN.json nor in this proposal); (2) the restated text, FACTOR (GEO-X-11, UNTRACED) as the instance's field in place of hA, hB, the conclusion on PairingData's pairing; (3) its proof (one substitution of the proved text) and its check; then hash and freeze. If the PM decides instead to freeze the text as proved (FREEZE-PREP-5 section 6), its hashes recompute, it is found in its file character for character, and it is general; this check finds no defect in it.

## 8. The seven cards not written (FREEZE-PREP-5 section 5)

- **R267 E4-STRUCT:** confirmed. Members (ii) the charge dependence, (iii) the inverse square at laboratory separations and (v) α fixing a coefficient are observations in words; each needs a mathematical form (a definitions decision, SPEC E-4) before the structure can be written.
- **R279 RATIO-CIRCLE:** confirmed. 18b needs the pairing A_P(α, τ) on a circle Form, 19 the turn T about an axis at angle θ acting on functions of S³; neither is a Lean definition on file.
- **R501 INERTIA-ADMITTED:** confirmed. (i) to (iii) need K_I's energy over modal data and TRIP-DOMAIN's D-SPACE reading as definitions (which domain is physical is not yet understood, R053); (iv) is HOLD (T1).
- **R523 uniform_turning_receiver:** confirmed. The card's class is countable and the card itself leaves the summable families "to be fixed in the freeze": the tsum forms of J_Q and the total are a decision first (the finite form is on file, GeneralBatch4.lean:1426).
- **R555 channel_filling:** confirmed. E_minus is the least distinct-slot energy over the configurations of a rank-D lattice; the configuration set needs a definition first.
- **R589 joint_turn_axial_balance:** confirmed. The bilinear bracket on observables ({S_a, S_b} = ε_abc S_c, dF/dt = {F, H}) and IS-JM need their forms; the `bracket` of AttrHandedness is a matrix commutator on M, not this bracket.
- **R644 whole_kept_not_each_mode:** not a definition decision. Every input has a Mathlib form now (ψ smooth with compact support in the open ball, D its rotated derivative components, a : (Fin n → ℝ) → ℝ with ∫ a = nħ and |a(V)V + C²D(V)| ≤ C·a(V)); its reason is the round's budget only, and it can be written next round as its card states.

## 9. Premises, laws, and the working rules

- **Premise table:** every statement checked here is mathematics; its physical premises enter as hypotheses, labelled on its card: H_ADD and DN_exhaust UNTRACED (R447); MX-P05 IMPORT and MX-P06 UNTRACED behind R493 and R499's clock; the receiver's equation as space-gravitational-coupling 2.3 labels it (R516); EX-P11 UNTRACED as the named hypothesis `mixer` (R549's general form, which carries less of EX-P11 than the special one); FACTOR GEO-X-11 UNTRACED (R238); the Collapse-list premises carried as hypotheses in R224, R787, R797, R226 (as the gate lists). **Laws introduced by this check: none. Unreviewed laws or imports a verdict here rests on: none** (each verdict rests on the mathematics and the Lean runs).
- **Rule 8:** R631 and R263 sit in the gr root; neither assumes one clock rate for every observer, and nothing here narrows a statement toward general relativity's premise. R499's iff for V ≥ C rests on Lean's sqrt convention, as its card marks; its load-bearing direction (a positive own time gives V² < C²) holds in either reading.
- **Rule 9:** this check weakens nothing. The two corrections widen a proposed text back to its card (R473) or make a false text true at its card's class (R469). The two DO NOT FREEZE rows are the brief's; their proofs on file stay at full strength. The required narrowings (R475 (2), R496 (2)) are named with the case that fails. Unused hypotheses are listed as STRONGER available, not removed.
- **Rule 12:** G3, G4 read on all 181; the number flags (R606 two modes, R211's witness, R772's block 2 • 1) go to the PM; R263's three coordinates are the allowed one-time-and-three-distance case, its general fact `joinedRods_det` holding in every dimension; R630 and R631 are one-line forms the gate wrote (G2 noted, the gate's form kept).
- **Context:** as in rounds 2 and 3, several texts use names bound by their file's `variable` lines (E, μ, ι, V, H: e.g. R121, R190, R217, R262, R263, R631 and the two added rows); the Lean writer copies those lines with the statement.

## 10. Tokens

About 270,000 tokens (estimated from the session; the harness's own count is not visible to this agent), within the brief's budget of about 450,000.
