STATE (Sun 6 Dec 2026, 23:14 PST by `date`): DONE. THEORY_COMMON read, with its read-first list (PREMISE_RULE, PROOF_GATE, the Iron Man protocol, WORDS and the Words of COMMON_RULES, the article template's headings). PHYSICS_RULES.md (items 7 to 14) and PROOF_GATE.md read. GR_PROMPT.md not needed: the statement is pure mathematics (no conservation, clock rate, gravity or causal boundary). R475 reviewed: REVIEWED AFTER CORRECTION (two corrections, COMMENT ONLY, tested). Next: the next writer of `HopfCoordinates.lean` applies R475-01 and R475-02; the project manager's items (section 8).

# REV-LEAN-R475: the independent review of R475 `roundLaplacian_eq_hopf_operator`

*One independent Claude reviewer, on the 2026 Laptop, Sunday 6 December 2026, from 23:00 PST (by `date`). Template T5 of `specs\THEORY_STEP_BRIEFS.md` (T3 of `GR\specs\SERIES_STAGE_BRIEFS_2026-12-04.md`); model `GR\specs\REV-14_MESSAGE.md`; form of `reviews\REV-LEAN-5L-4.md`. I did not write the Lean. No sub-agents, no Codex, no `lake build`. I edited no file of the root, no FROZEN.json, no card and no page; I touched nothing of FIX-LEAN-5L's. TR = `TR\`. Every script, copy, log and member is in `LEAN\patterns_codex2\rev_r475\`. Read: the module whole (931 lines), the card, the hand-back and the writer's state file, FROZEN.json row 341, CHECK-FREEZE-5's rows on R475, the frozen definitions in `FreezeGeoDefs.lean`, `roundLaplacian` and `roundLaplacian_eq_ambient`, the space-spin SPEC's S1 card and its block on established physics, the pages' mentions; about 150 kB in all.*

## 0. Verdict

**REVIEWED AFTER CORRECTION.** The statement stands exactly as frozen; two corrections, both COMMENT ONLY, tested.

- **Hash:** sha256_full and v1 recompute to `d4a6a8af…964b373f`, equal to FROZEN.json row 341 (found by its hash, not by its index), at line 905, the one theorem `freeze_hash.py` sees in the file. The statement text equals the row's character for character, and equals the frozen scratch `FP5_Geo.lean:1299`.
- **The frozen block `hopfLaplacian`:** byte-equal to the row's `text`, to its sha256 (`ae04cd20…5cd01d3`) and to `FP5_Geo.lean:1291`. The nine frozen Geometry definitions the statement names are byte-equal between `FreezeGeoDefs.lean` and `FP5_Geo.lean`. The file's sha256 equals the writer's (`4a9de184…fdb284249`); nothing changed since the hand-back.
- **Axioms:** a byte copy with `#print axioms` for every one of the 93 declarations (the theorem, the frozen definition, 2 private theorems, 72 private lemmas, 17 private definitions), compiled with `lake env lean` from the root: exit 0, 0 errors, 0 warnings; 93 of 93 print exactly `[propext, Classical.choice, Quot.sound]`; no `sorryAx`.
- **True, general, non-empty:** true as written (compiled); GENERAL in its class (section 3); three members compiled against the built module (section 4).
- **Against the card:** inputs and Output (1) SAME; Output (2) NARROWER than the card's words, as CHECK-FREEZE-5 required (section 2). Weaker than the card at no class where the card's words hold.
- **Docstring:** the card's six steps stand word for word, in order, as one block (`check_pseudo_r475.py`). **The departures are not stated in the docstring** (only the hand-back says them): R475-02.
- **Item 8:** the module header names no premise of established physics: R475-01.
- **Weakening corrections:** none. **For the author:** nothing.

## 1. Method

1. **Hash** (`recompute_r475.py`, importing `tools\freeze_hash.py`; my own block reader): section 0. Output `recompute_out.json`.
2. **Compile and axioms** (`make_copy.py`, `parse_axioms.py`): `copy_HopfCoordinates.lean` is the module byte for byte (checked with `cmp`) followed by `#print axioms` for every declaration and a print of the constants the theorem's type names: `SpaceSpin.roundLaplacian`, `FreezeGeoDefs.hopf`, `Patterns.Spaces.Spin.HopfCoordinates.hopfLaplacian` (the frozen block), `FreezeGeoDefs.sphereAdmitted`, `FreezeGeoDefs.sphereGrad`, `FreezeGeoDefs.sphereMeasure`. So every name resolves to the frozen definition. Log `log_copy.txt`; parsed `axioms_copy.json`.
3. **Members** (`MembersR475.lean`, importing the built module): section 4.
4. **Point 1 and note N1** (`notes_R475.lean` = the byte copy + `notes_tail.lean`): exit 0, 0 errors, 0 warnings, standard axioms for all six added theorems (`axioms_notes.json`).
5. **Pseudo code and departures** (`check_pseudo_r475.py`): section 5.
6. **Words and L** (`check_words.py`, `check_L.py` of `GR\project\tools\`): section 6, point 4.
7. **Corrections tested** (`corrections_data.py`, `make_corrections.py`, `append_axioms.py`):
   - Applied in order to a scratch copy: each old text found exactly once.
   - sha256_full and v1 unchanged; the `hopfLaplacian` block present once, unchanged.
   - The text with every comment removed is unchanged.
   - The pseudo-code block still stands whole in the docstring.
   - The corrected copy compiles: exit 0, 0 errors, 0 warnings; 93 of 93 declarations on the three standard axioms (`axioms_corrected.json`).
   - `check_words.py` on the added texts: 0 hits.

## 2. The statement against its card and derivation

| | Card `R475_LAPLACE-BELTRAMI` | Frozen statement | Finding |
|---|---|---|---|
| F | `(Fin 2 → ℂ) → ℂ` of class C² near S³ (MATH) | `ContDiffOn ℝ 2 F U`, `U` open, every `z` with `‖z 0‖² + ‖z 1‖² = 1` in `U` | SAME |
| Point | `0 < η < π/2`; `f := F ∘ hopf` | `∀ p, 0 < p.1 → p.1 < π/2`, every α, β; `f = q ↦ F ![(hopf q).1, (hopf q).2]` | SAME (every α, β ∈ ℝ) |
| L_g | `(sin η cos η)⁻¹ ∂η(sin η cos η ∂η f) + (cos η)⁻² ∂α² f + (sin η)⁻² ∂β² f` | the frozen `hopfLaplacian`, term for term | SAME |
| Output (1) | `roundLaplacian F (hopf p) = L_g f (p)` | the same | SAME |
| Output (2) | "for Φ, Ψ admitted (sphereAdmitted), sphereGrad Φ Ψ = −∫ ⟨L_g Φ, Ψ⟩ dμ_S" | every `V`, every `k`; `Φ = G ∘ hopf`, `G` of class C² on ℂ × ℂ of character `k`; `Ψ ∈ sphereAdmitted V k` | NARROWER than the card's words; REQUIRED |

- **Output (2)'s narrowing.** CHECK-FREEZE-5 section 3.1 gives the case that fails with Φ only admitted (C¹): Φ = h(cos²η), h′ continuous and nowhere differentiable. There Lean's `deriv` gives `hopfLaplacian Φ = 0` on the chart, while `sphereGrad Φ Φ > 0`. `L_g Φ` takes second derivatives, so the narrowing is the one the mathematics requires. It is no weakening: the card's words are false at their own class.
- **The derivation it carries.** The card itself (no SPEC card; the register: "a bridge statement like roundLaplacian_eq_negRoundLap"). The claims it serves: space-spin 3.1 (ii) and 3.2 ("the spectrum is that of the Form's Laplace–Beltrami operator"), and pattern-spin 3.4 (i).
- **The chart and measure.** I checked the metric and measure against the frozen definitions.
  - `hopf = (cos η e^{iα}, sin η e^{iβ})` gives |∂η| = 1, |∂α| = cos η, |∂β| = sin η, so g = dη² + cos²η dα² + sin²η dβ².
  - √det g = sin η cos η.
  - The frozen density is sin η cos η/(2π²). It integrates to 1 over the box: ½ · (2π)² / (2π²) = 1.
- **Stronger than needed in places:** `V` is any complex inner product space (the card fixes none). The character hypotheses are not used (point 2).

## 3. General (PROOF_GATE G1 to G9)

- **G1 claim:** space-spin 3.1 (ii) and 3.2; pattern-spin 3.4 (i). **G2 not already proved:** `roundLaplacian_eq_ambient` and `roundLaplacian_eq_negRoundLap` are the ambient bridges, not the coordinate one, and `hopf_chart_metric` is the three velocities' part only. **G7 needed:** yes.
- **G3 general:** the class is every F of class C² near S³, every interior point of the chart, every V, every k, every G of character k and every admitted Ψ.
  - The numbers are produced by the mathematics: the chart's interior 0 < η < π/2 (where (sin η cos η)⁻¹ is defined), the box's 2π, and the 3 of −3 DF(z)z (the number of frame vectors of S³ ⊂ ℝ⁴, as `roundLaplacian_eq_ambient` says).
  - S³ ⊂ ℂ² is the object itself (K_S of the Geometry), not a chosen case.
  - No approximation is used.
- **G4 no special place:** no region named by L (check_L: REGION 0; the two FORMULA hits are the label "ROOT-L"). The chart's interior is the chart's domain, not a special place. The faces are null for μ_S.
- **G8:** N = 1 general (the row), S = 0, W = 0, T = 0. Every other declaration is a private step.
- **Verdict:** GENERAL. A stronger general form exists (note N1).

## 4. Members (written without reading the writer's members; the hand-back gives none in Lean)

`MembersR475.lean` imports the built module. Exit 0, 0 errors. Every hypothesis is proved, none is assumed.
- **M1, conjunct (1):** `F z = z 0` (the card's test function cos η e^{iα} is F ∘ hopf), `U` the whole space, C² by `contDiff_apply`.
- **M2, conjunct (2):** `V = ℂ`, `k = −1`, `G z = z.1`, `Ψ = G ∘ hopf`.
  - G has character −1: `G(e^{iξ}z) = e^{iξ} z.1 = e^{−(−1)ξ i} G z` (`rev_G_char`, proved).
  - Ψ is admitted with `K = G`.
- **M3, conjunct (2):** `V = EuclideanSpace ℂ (Fin 2)`, `k = 0`, `G` and `Ψ` constant (a second value space).

## 5. The docstring

- **Pseudo code:** the card's six steps (card lines 18 to 23) stand word for word, in order, as one block in the theorem's docstring (lines 899 to 904). PASS.
- **Departures:** the hand-back's section 3 lists them, and the proof follows them. Neither the theorem's docstring nor the module header states any of them as a departure from the card:
  - step 5 by the fundamental theorem of calculus on the inner product (`intervalIntegral.integral_eq_sub_of_hasDerivAt` with `HasDerivAt.inner`), in place of the card's `intervalIntegral.integral_mul_deriv_eq_deriv_mul`, with `integral_prod_symm` beside `integral_prod`;
  - the approach for the singular faces, which the card does not give;
  - step 6, not done here;
  - Output (2)'s narrower frozen form;
  - the unused character hypotheses.

  The module header describes the method in prose ("Fubini and the fundamental theorem of calculus", "measure zero") but does not say that it departs from the card. FAIL. Fixed by R475-02.
- **Premises sentence:** "Premises: mathematics only (the card's anchor: Mathematics; K_S, A2, registry 1.4); every hypothesis is in the statement." It is specific and true. No correction (unlike part 4's generic sentence).
- **Short hash in the docstring** (`d4a6a8af4f8d4eb0`): equal to the row.

## 6. The four points to settle

**1. The singular faces: CONFIRMED.**
- **No hypothesis enters.** The faces η = 0 and η = π/2 of the frozen box are Lebesgue-null. `restrict_sphereBox` is an equality of measures (`Measure.restrict_congr_set Ioo_ae_eq_Icc` through `Measure.prod_restrict`).
- **The rewritings need no integrability.** `integral_withDensity_eq_integral_toReal_smul` and `setIntegral_congr_fun` hold for every integrand.
- **Every integral that is split or summed is of an integrable function.** `integral_add` and the Fubini slices take only functions continuous on all of ℝ³, so integrable on the bounded box (`integrableOn_openBox`, `integrableOn_square`). The fundamental theorem of calculus needs only a continuous f′.
- **V needs no completeness.** Every integral is complex-valued.
- **Both integrands are integrable as the frozen definitions write them.** I proved this independently in scratch:
  - `rev_integrable_left`: `sphereDensity (G ∘ hc) (K ∘ hc)` against μ_S;
  - `rev_integrable_right`: ⟨L_g(G ∘ hc), K ∘ hc⟩ against μ_S;
  - `rev_integrable_frozen`: both, in the frozen terms G ∘ hopf, K ∘ hopf, for every V, every C² G and every C¹ K.

  All three rest on the standard axioms. So neither side of Green's identity is a Bochner integral that Lean would read as 0, and the identity is not 0 = 0 by convention.
- **No limit and nothing hidden.** No limit is taken. The statement's only instance arguments are V's. The proof uses `hU`, `hSU`, `hF`, `hG`, and the C¹ of the admitted Ψ.

**2. The frozen character hypotheses are not used: CONFIRMED.**
- The proof introduces G's character as `_` and drops Ψ's (`obtain ⟨K, hK, -, rfl⟩`).
- Note N1 (section 7) is compiled in scratch.

**3. The Mathlib gap filled: GENERAL AND SOUND.** Each lemma is proved on the three standard axioms.
- **`hopfLaplacian_comp`** holds in its full class:
  - every complex normed space E with its real structure;
  - every pair u₁, u₂, with no norm or orthogonality asked;
  - every complex inner product space of values;
  - every F of class C² at every point of the chart, at every interior point.

  I recomputed the identity by hand. It is linear in DF and D²F. The terms in DF(hη) cancel against the bending terms; the coefficients of DF(w1) and DF(w2) come to −2 cos η and −2 sin η; with −DF(hc) they give −3 DF(hc)(hc).
- **`hopfFrame_orthonormal`:** at every point of ℝ³ (the faces included), hc, hη, eA, eB are orthonormal in E4. With `finrank_E4` they form the basis that Mathlib's `laplacian_eq_iteratedFDeriv_orthonormalBasis` takes.
- **`green_hopf`:** every E, every u₁, u₂, every complex inner product space V, every C² G and every C¹ K, with no character.
- **Scope:** they fill the audit's gap in the coordinate form for the statement's chart, as the card says ("the operator on manifolds is not needed"). They are not a Laplace–Beltrami operator on a general manifold, and no claim asks for one.

**4. `check_words` flags "the chain rule": CONFIRMED, a quote.**
- The one hit in the module is line 901. It is character for character the card's step 3 (card line 20), inside the six-step block copied word for word.
- "The chain rule" names a theorem of calculus, not a law of physics. The writer's own sentences carry no hit.
- Clearing it would mean changing the card first. On the card, `check_words` also flags line 41 ("the chain-rule algebra").

## 7. Notes for the next freeze (no change to the statement now)

- **N1. R475 holds without the character hypotheses.** Conjunct (2) holds for every complex inner product space V, every G of class C² and every K of class C¹ on ℂ × ℂ, with Ψ = K ∘ hopf. Conjunct (1) is unchanged. The stronger statement:

  ```lean
  ∀ {V : Type} [NormedAddCommGroup V] [InnerProductSpace ℂ V] (G K : ℂ × ℂ → V),
    ContDiff ℝ 2 G → ContDiff ℝ 1 K →
      sphereGrad (G ∘ hopf) (K ∘ hopf) =
        -∫ p, inner ℂ (hopfLaplacian (G ∘ hopf) p) ((K ∘ hopf) p) ∂sphereMeasure
  ```

  Compiled in `notes_R475.lean`, on the standard axioms:
  - `rev_roundLaplacian_eq_hopf_operator_no_character`: the whole statement with the conjunct above;
  - `rev_frozen_of_no_character`: the frozen statement, derived from it alone;
  - `rev_no_character_member`: G z = z.1 + 1 is C² and has no character k (at ξ = π, z = (1, 0) the left side is 0 and the right side is e^{−ikπ}·2 ≠ 0). So N1's class is strictly wider.
- **N2.** The module proves privately two wider general forms: `green_hopf` and `hopfLaplacian_comp` (every E, every u₁, u₂). No claim of a page or SPEC needs them public now (G7). Listed only.
- **N3.** CHECK-FREEZE-5's remark holds without the character too: C² on ℂ × ℂ is no narrower than C² near S³, by the radial extension ρ(|z|)G(z/|z|). Not compiled.

## 8. Corrections (for the next writer of `Patterns/Spaces/Spin/HopfCoordinates.lean`)

Exact old and new texts are in `REV-LEAN-R475.json` (field `corrections`) and in `rev_r475\corrections_data.py`. Both are COMMENT ONLY and tested (section 1, item 7). Applied, they move the statement from line 905 to line 936; the hash does not change.

- **R475-01 (item 8, module header).** Insert, before the header's closing `-/`, one paragraph headed "Item 8 of the physics instructions", in the words of space-spin's block on established physics. It:
  - names the premise: spin as a representation label with no internal dynamics (quantum mechanics), an IMPORT on the comparison side;
  - says what the statement carries: Δ_K, the operator of Φ_ττ = Ω_S² Δ_K Φ, is the round metric's Laplace–Beltrami operator in its coordinates and obeys Green's identity. So the spectrum from which the document reads Ω_S√(ℓ(ℓ + 2)) is that operator's;
  - names the deciding observation: ω₃/ω₁ = √5, none on file;
  - says that the clock of a carried system is not touched and no clock is compared between places;
  - says that the burden is on the premise;
  - says that general relativity's merging step is not touched.
- **R475-02 (the theorem's docstring).** After step 6, one paragraph "Where the proof departs from the card". It states:
  - step 4's frame;
  - step 5 by the fundamental theorem of calculus on the inner product, in place of `integral_mul_deriv_eq_deriv_mul`;
  - the faces: null, the open box, no limit, no added hypothesis;
  - step 6 not done here;
  - Output (2)'s narrower frozen form (CHECK-FREEZE-5 section 3.1);
  - the unused character hypotheses.

**Corrections that would weaken a statement: none.**

**For the project manager:**
1. FROZEN.json row 341: `proved` → `reviewed` once R475-01 and R475-02 are applied. Its `file_placed` then reads `HopfCoordinates.lean:936`.
2. Pages now out of date, since R475 is proved. No page names `roundLaplacian_eq_hopf_operator` yet; its full name is `Patterns.Spaces.Spin.HopfCoordinates.roundLaplacian_eq_hopf_operator`. The places:
   - `docs\space-spin\parts\p05_s3.html` lines 15 and 42 ("Not formalized ... Mathlib holds no Laplace–Beltrami operator");
   - `p07_s5.html` line 8 (5.1);
   - `p09_s7.html` line 9 ("the Laplace–Beltrami identity not formalized");
   - `p10_appx.html` line 6 (Appendix A2) and line 24;
   - `docs\space-spin\OPEN_PROOFS.json` ref "3.1 (ii)" (`lean_name` null, "to come", `register_id` null);
   - `docs\pattern-spin\OPEN_PROOFS.json` ref "3.4 (i)", R475 (`lean_name` null, "to come (needs Mathlib's operator)").
3. `check_words`' one hit is the card's quoted step 3.
4. N1 for the next freeze.

**For the author:** nothing.

## 9. Premises, laws, item 8; unfounded objections

- **Premises:** each is MATH or DEFINITION. The hypotheses: F of class C² on an open set containing S³; the interior point; V, k, G of class C² with character k; Ψ admitted. The frozen DEFINITIONS: `hopf`, `sphereBox`, `sphereMeasure`, `sphereAdmitted`, `dEta`, `dAlpha`, `dBeta`, `sphereDensity`, `sphereGrad`, `hopfLaplacian`, and the root's `SpaceSpin.roundLaplacian`. Anchor: mathematics, on K_S (A2, registry 1.4). **Laws:** none. **Imports:** none in the Lean; item 8's premise appears in R475-01's text only, on the comparison side. This review rests on no unreviewed law and no import.
- **Item 8:** R475-01 names the premise. The statement places no causal boundary, compares no clocks between places, uses no approximation and places no L as a region.
- **Known false (PHYSICS_KNOWN_FALSE.md):** not opened. The statement is a coordinate identity and Green's identity on S³, neither of that kind.
- **Unfounded objections**, each with what answers it:
  - "The Lean Laplacian is not the Laplace–Beltrami operator of the round metric" (space-spin Appendix A2): conjunct (1), every C² F near S³, every interior point.
  - "Green's identity fails, or needs a limit, at η = 0 and π/2": conjunct (2). The faces are null; the integrands are continuous after the cancellation and integrable (point 1, compiled).
  - "There is no Laplace–Beltrami operator in Mathlib": the card's coordinate form (the frozen `hopfLaplacian`), proved equal to Δ_K.
  - "The integration by parts needs Φ and Ψ of one character": N1, compiled.
  - "Spin's frequencies are a label" (the block's premise): space-spin 3.1 and 3.2 with S1. By this statement the spectrum is the round metric's own operator's.

## 10. Files

- `TR\reviews\REV-LEAN-R475.json`: the verdict, the checks, the four points, the two corrections with exact old and new text, the notes, the pages, the objections.
- In `LEAN\patterns_codex2\rev_r475\`:
  - hash: `recompute_r475.py`, `recompute_out.json`;
  - copy and axioms: `make_copy.py`, `copy_HopfCoordinates.lean`, `log_copy.txt`, `parse_axioms.py`, `axioms_copy.json`, `decls.json`;
  - members: `MembersR475.lean`, `log_members.txt`;
  - point 1 and N1: `notes_tail.lean`, `make_notes.py`, `notes_R475.lean`, `log_notes.txt`, `axioms_notes.json`;
  - docstring: `check_pseudo_r475.py`, `check_pseudo_out.json`;
  - words and L: `check_words_module.txt`, `check_words_card.txt`, `check_words_corrected.txt`, `check_L.md`;
  - corrections: `corrections_data.py`, `make_corrections.py`, `corrections.json`, `corrected_HopfCoordinates.lean`, `append_axioms.py`, `corrected_with_axioms.lean`, `log_corrected.txt`, `axioms_corrected.json`, `new_texts.md`;
  - the JSON: `compose_json.py`.
- Tokens: about 140,000 of context (an estimate; the harness's own figure is not visible to me).
- `check_words.py` on this report: the three hits on "rule" are the flagged phrase itself, quoted in point 4.
