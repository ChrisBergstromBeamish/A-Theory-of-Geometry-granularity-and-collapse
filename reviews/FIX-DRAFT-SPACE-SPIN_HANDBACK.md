**State, Sun 6 Dec 2026, 02:35 PST (by `date`): DONE.** FIX-DRAFT-SPACE-SPIN.

**Corrected by FIX-SPIN-BRIDGE, Sun 6 Dec 2026, 03:26 PST (by `date`),** with CB1, CB2, CB3, CB4, CB5, CB8 and CB9 of `docs\space-spin\reviews\CHECK-SPIN-BRIDGE.md`, in the checker's words: the headline, §2, §4, §5 item 6, §6, §8 and §9. The text before these corrections is `FIX-DRAFT-SPACE-SPIN_HANDBACK.md.before_bridgefix`. See `FIX-SPIN-BRIDGE_HANDBACK.md`.

Read first:
- `RULES\PHYSICS_RULES.md` (rules 7 to 14, as handed to this agent) and `PROOF_GATE.md` (whole);
- the check `docs\space-spin\reviews\CHECK-DRAFT-SPACE-SPIN.md` (whole) and its `K_statements.lean` (K1 to K4);
- the draft `docs\space-spin\codex_draft\SpinS1.lean` (whole) and `DRAFT_REPLY.md` (whole), against `docs\space-spin\SPEC.md` (cards S1, S2, rows 3.2 to 3.6);
- the model `reviews\FIX-DRAFTS-7_HANDBACK.md`;
- in `patterns_codex2`: `Pilot\MF\Splits.lean` (the carrier, the leaves, the splits), `Patterns\Finite\Targets.lean` (the frozen goals); Mathlib's `Analysis\InnerProductSpace\Laplacian.lean`;
- T-GAP of `specs\THEORY_STEP_BRIEFS.md`.

**Headline.** The draft compiles: exit 0, **139 theorems and lemmas** (102 checked + 37 added), **138 on `propext`, `Classical.choice`, `Quot.sound` only, and one on `sorryAx`: the GAP `round_character_spectrum_smooth_exhaustion`**, on which nothing else depends. **The bridge of C2 is proved:** on the frozen goal's carrier, −Δ_K is the Pilot's `negRoundLap` at every point of S³ (`roundLaplacian_eq_negRoundLap`), from the general identity Δ_K F = Δ_{ℝ⁴}F − D²F(z)(z, z) − 3 DF(z)z (the check's R1b, now in Lean). It carries existence, polynomial exhaustion and turn invariance over to the Pilot's carrier, and makes GAP 1 one statement on both carriers. K1 is in the draft as proved. All 15 draft and reply corrections are applied in the checker's words. The five narrowings are written into the reply, and the frozen goal is said there, in so many words, to be not discharged. Nothing is weaker. One statement changed, and it is stronger. No STOP.

# FIX-DRAFT-SPACE-SPIN: the corrections of CHECK-DRAFT-SPACE-SPIN applied to the `space-spin` draft

T = `TR\`. Working folder: `LEAN\patterns_codex2\fix_space-spin\` (new).
- Nothing was written in `patterns`, `patterns_codex`, `gemini`, `check_space-spin\` or `draft_s3\`.
- No `lake build`; one Lean run at a time, with no other Lean run alive before each (`tasklist`); 15.7 GB free at the end.
- No SPEC and no review was edited. No Downloads folder was opened or listed. No search ran from `HOME` or a drive root.
- Diffs, run outputs, the statement comparison, the scratch statements, the hunt and the scripts are in `T\reviews\FIX-DRAFT-SPACE-SPIN_work\`.

## 0. Backups and hashes

| File | sha256 |
|---|---|
| `docs\space-spin\codex_draft\SpinS1.lean.before_fix` | `b44f372b540a0f3c50e678f848ba09f75d1d353c7fe898504387ab12450090ec` (= the checked draft, check §0) |
| `docs\space-spin\codex_draft\DRAFT_REPLY.md.before_fix` | `77952429f0ea4e1d247126cc240e66d7351595384ac48bea6e79d024df1f79cf` (= the reply the check read) |
| `SpinS1.lean` (corrected; 2,609 lines) | `3f4e26813f98ae20d2a88d0925890de36f4a71a43fbde3e5ebed8ed52081adac` |
| `DRAFT_REPLY.md` (corrected; 306 lines) | `9893881b16f015e924e78d7858781e50940707ee7d62d7250e89948a8c482f71` |

The T `.lean` file is byte-identical to the compiled copy `fix_space-spin\SpinS1.lean` (`cmp`). The reply's §5 block is the final run's output byte for byte (`splice_reply.py` checks it).

## 1. Each correction and its place

Line numbers are those of the corrected `SpinS1.lean`. Full diffs: `FIX-DRAFT-SPACE-SPIN_work\SpinS1.lean.diff`, `DRAFT_REPLY.md.diff`.

| Id | Place in the draft | Place in the reply | Applied |
|---|---|---|---|
| C1 | `PolyCharFun` docstring (1166 to 1168); `round_character_spectrum_poly` docstring (1268 to 1276) | §2, the row of `round_character_spectrum_poly`; Narrowed item 1 | The checker's new texts, word for word: "NOT THE FROZEN GOAL: …" in the reply's status column; "**Not the frozen goal:** the proposition `round_character_spectrum_goal` at the carrier `PolyCharFun` … holds on its carrier:" in the docstring. |
| C2 | the section "The bridge" (1282 to 1724); module note (31 to 36) | §1 (the checker's sentence after "Mathlib has no Laplace–Beltrami operator.", then the bridge paragraph); §2, the new table "the bridge" | **Proved** (section 2 below). One definition stands by proved equality. The Pilot's carrier was not replaced (the check's other option), because the Pilot's files are not this round's to change. |
| C3 | `full_turn_sign_character` (K1, 704 to 729) placed before `full_turn_sign`; `full_turn_sign` relabelled (731 to 735); `full_turn_sign_harmonicPiece` (760 to 770); GAP (S1 (v)) comment | §2 S1 (v) table: the K1 row; "and T_{2π} = (−1)^k on every function of character k" added to the claim; Narrowed item 2 | K1's statement and proof, word for word. See N1 on "becomes its instance". |
| C4 | section title (772); `axialWeight` (774); `axial_projection` (781 to 785); `axial_weight_range` (842 to 844) | §2 S1 (v) rows; §4 G3; Narrowed item 3 | The checker's text, word for word, with "Not proved here." The statement for every unit axis was not proved (the brief lists it as flagged). |
| C5 | `constant_test` (1749 to 1766) | §2 row | K3's proof (it applies `harmonicPiece_eigen` at (p, q) = (0, 0)); the conjunct "character `0`" added (the stronger option). Earlier form: scratch Part A. |
| C6 | `spin_modal_minimum` docstring (1868 to 1874) | §2 S2 row; §4 premise table | The checker's sentence, word for word. |
| C7 | `spin_energy_zero_winding` docstring (2004 to 2009) | §2 S2 row; Narrowed item 5 | The checker's sentence, word for word. |
| C8 | (a) module note, Labels (53 to 66); (b) `turnMat` docstring (691 to 693) | §2 S2 rows of `spin_modal_minimum`, `spin_energy_zero_iff`, `separated_wave`; §4 premise table | The checker's texts, word for word. |
| C9 | module note (19 to 33); `roundLaplacian` docstring (182 to 190) | §1 (the definition, "What makes it the round Laplacian", "Not formalized"); §2 row of `turnFrame_orthonormal`, `greatCircle_S3` | The three additions, word for word; "unit speed is not a Lean statement" in the reply's row. |
| C10 | GAP (S2 (i), (ii)) comment (2439 to 2448) | §3 item 5 | The checker's text, word for word. |
| C11 | module note, Gate (68 to 86) | §4 G8 | The checker's text, word for word, for the checked draft; then this edition's additions (N6). |
| C12 | docstrings of `spin_energy_zero_iff` (1902 to 1909) and `spin_mode_relations` (1945 to 1949) | §2 S2 rows; §4 G2 | A holder note in each (nothing of K_S is in it; its holder is `object-geometry` 3.4; K_S would cite it). The mathematics stays here: the move is the project manager's decision (section 8). |
| C13 | GAP 1's comment (1160 to 1161); GAP (S1 (iii)) and GAP (S1 (v)) comments (2403 to 2438) | §3 items 1, 2, 4 | The checker's three sentences, word for word. |
| C14 | C14's first word, in prose: 412 to 414, 498, 774, 781 to 785, 842 to 844, 862, and in the GAP comments ("axial index 2m", "highest axial index", "index"); its second phrase: module note and GAP 5 ("for the whole wave Φ"); its third: 1902 to 1909, 2004 to 2009 ("with zero velocity (ȧ_j = 0)") | §2 (`eval_weight_scale`, S1 (v), S2 rows), §3 items 4 and 5 | As the checker lists; Lean and Mathlib names stay (`eval_weight_scale`, `axial_weight_range`, `weight_bweight`, `Finsupp.weight`, `IsWeightedHomogeneous`). A scan of the prose of both files finds none of the task's words except "chain rule" (mathematics), "rule 9" (the working rule) and "left-invariant fields" (C9's own words, vector fields of SU(2)) (`audit_output.txt`). |
| C15 | `round_character_spectrum_poly` (1268), `doublet_test` (1728), `turn_invariant_is_constant` (1826), `spin_modal_minimum` (1868), `spin_inertia_zero_iff` (1890), `spin_energy_zero_winding` (2004) | §2 rows | Each docstring begins "Instance of `<general theorem>` (`<file>`)." |
| C16 | — | — | Not applied (the SPEC). Section 6 below, for SERIES-ALIGN-11. |

**Statements compared** (`sig_diff.py`, comments and docstrings dropped; `sig_diff.txt`): 0 removed; 46 named declarations added (37 theorems and lemmas, 9 definitions); 1 changed, `constant_test`, stronger; every other statement unchanged (the two `PolyCharFun` instances only moved).

## 2. The bridge (C2)

**Statement** (`roundLaplacian_eq_negRoundLap`, line 1469): for every `k : ℤ`, every `F : EuclideanSpace ℂ (Fin 2) → ℂ` with `Pilot.MF.Carrier.SmoothRightChar k F`, and every `z` with `S3 z`:

  `roundLaplacian (fun w => F (WithLp.toLp 2 w)) z = -Pilot.MF.Carrier.negRoundLap F (WithLp.toLp 2 z)`.

**Proof, by the check's route:**
- `roundLaplacian_eq_ambient` (line 1417) is the general identity, for every `F` twice differentiable at a point `z` of S³: Δ_K F(z) = Δ F(z) − D²F(z)(z, z) − 3 DF(z)z, with Δ Mathlib's `InnerProductSpace.laplacian`. Its parts:
  - `circle_second_deriv_C2` (line 1306): (F∘γ)''(0) = D²F(u)(v, v) − DF(u)u along cos t·u + sin t·v, for every real normed space;
  - the orthonormal basis `sphereBasis` (z, V₁, V₂, V₃), built from `turnFrame_orthonormal` and `finrank_E4`;
  - Mathlib's `laplacian_eq_iteratedFDeriv_orthonormalBasis`.
- `radial_derivs_zero` (line 1433) gives DF(z)z = 0 and D²F(z)(z, z) = 0 for a degree-zero F.
- `laplacianWithin_eq_iteratedFDerivWithin_orthonormalBasis` with `iteratedFDerivWithin_of_isOpen` read the Pilot's `laplacianWithin · {y ≠ 0}` at z.
- Only C² at z and degree zero are used; the character is not.

**What the bridge carries over to the Pilot's carrier** (all proved, standard axioms):
- `negRoundLap_eigen_iff` (1528): the two eigen-equations are one, on S³ and at every point other than the origin, for every λ ∈ ℂ.
- `rayExt_smoothRightChar` (1574): every smooth character-k function on ℂ² gives a member of the carrier, equal to it on S³.
- `pilot_round_character_existence` (1590): S1 (ii) existence on the frozen goal's carrier, every k and h.
- `pilot_exhaustion_poly` (1604): S1 (ii) exhaustion there, among the members polynomial on S³.
- `pilot_leftTurn_eigen` (1622): every turn carries every eigenfunction of the Pilot's operator to an eigenfunction of Δ_K on S³ with the same λ. (The form on the Pilot's carrier in the Pilot's operator, B3a and B3b of CHECK-SPIN-BRIDGE, is carried by FIX-SPIN-BRIDGE.)
- `smoothExhaustion_iff_pilot` (1720), with `smoothExhaustion_of_pilot` (1647) and `pilotExhaustion_of_smooth` (1706): GAP 1 in the draft's form (`SmoothExhaustion`, line 1631, definitionally the GAP's statement: scratch Part C) and on the Pilot's carrier (`PilotSmoothExhaustion`, line 1640) imply each other. The extensions are along rays (`rayExt`) and by a smooth cut-off (`cutExt`).
- Needing no bridge: K1 and `character_integer` hold for every function; `separated_wave` holds for every eigenfunction of Δ_K on S³, so through `negRoundLap_eigen_iff` for every eigenfunction of the Pilot's operator.

**The frozen goal as a type on the Pilot's carrier** (formerly GAP 6, section 4; closed by CHECK-SPIN-BRIDGE, carried by FIX-SPIN-BRIDGE): the frozen goal on the Pilot's carrier as a type is GAP 1 and nothing else (B5d, B6a, B6c, B6d of CHECK-SPIN-BRIDGE).

## 3. Theorem numbers and axioms

- **Compile.** `lake env lean fix_space-spin/SpinS1.lean`, run from `LEAN\patterns_codex2\` as the check ran it. The final run was 02:31:17 to 02:31:28 PST. **Exit 0.** The one diagnostic besides the axiom lines is `1144:8: warning: declaration uses 'sorry'` (`run_final.txt`).
- **`#print axioms` on every theorem and lemma.** There are 139 lines. The printed names equal the declared names, in order (`audit_run.py`, `audit_output.txt`).
  - 138 print `[propext, Classical.choice, Quot.sound]`.
  - `round_character_spectrum_smooth_exhaustion` (GAP 1, line 1144) prints `[propext, sorryAx, Classical.choice, Quot.sound]`.
  - `#print axioms` is transitive, so no theorem called proved depends on the GAP.
- **The code.** One `sorry`. No `axiom`, `admit`, `native_decide`, `implemented_by`, `opaque` or `unsafe`.
- **Numbers of declarations.** As checked: 102, which are 42 general statements, 49 steps, 6 instances, W = 2, S = 2 and 1 GAP. Added: 37.
  - **10 general statements:** `full_turn_sign_character`, `circle_second_deriv_C2`, `roundLaplacian_eq_ambient`, `radial_derivs_zero`, `roundLaplacian_eq_negRoundLap`, `negRoundLap_eigen_iff`, `rayExt_smoothRightChar`, `pilot_round_character_existence`, `pilot_exhaustion_poly`, `smoothExhaustion_iff_pilot`.
  - **2 instances with no chosen number:** `full_turn_sign_harmonicPiece` (of K1) and `pilot_leftTurn_eigen` (of `leftTurn_eigen`).
  - **2 directions** of GAP 1's equivalence.
  - **23 steps** inside proofs.
  - S = 0, W = 0 and T = 0 added; no GAP added.
- **Scratch** (`fix_space-spin\SpinS1Scratch.lean` = the corrected file + `scratch_tail.lean`). Exit 0; the 4 added declarations are on the standard axioms (`scratch_run.txt`).
  - **Part A.** `constant_test_new_implies_old`: the first draft's statement, word for word, follows from the corrected one.
  - **Part B.** `K1_carried` and `K3_carried`: the checker's K1 and K3, word for word, each proved by one call of the draft.
  - **Part C.** `smoothExhaustion_is_the_gap : SmoothExhaustion = type_of% @round_character_spectrum_smooth_exhaustion := rfl`.

## 4. The GAPs, each at full strength

**Hunt (T-GAP, short form).** The check's hunt for GAPs 1 to 5 stands: its section 6, with twelve `catalog_search.py` runs and `git grep` in Mathlib.

For the GAP written new here (6), and for any closure of the others, this round searched:
- `catalog_search.py`, eight times: the Pilot leaf's statement in other words, with its symbols, with `--kind lean_theorem --kind lean_definition --kind lean_goal`, and once on the author's words;
- `--lean-uses negRoundLap`, `--lean-used-by round_carrier_closed`, `--decl Pilot.Leaf.round_carrier_closed` and `--gap`;
- `git grep` in Mathlib (commit `31ce06ea`, 19 Nov 2026) for a Laplacian composed with an isometry, `iteratedFDeriv_comp_right`, smoothness of `laplacianWithin`, spherical harmonics, Fischer and Peter–Weyl.

Each search's "Catalog:" line is in `hunt_output.txt`. **GAP 6 is closed by CHECK-SPIN-BRIDGE (B5d, B6); GAP 1 has no candidate.** The invariance of Mathlib's Laplacian under x ↦ e^{iξ}x is from Mathlib's `ContinuousLinearEquiv.iteratedFDerivWithin_comp_right` (`Mathlib/Analysis/Calculus/ContDiff/Basic.lean` line 430), which needs no smoothness, with the Laplacian's formula in any orthonormal basis (B4a of CHECK-SPIN-BRIDGE); this round's search pattern `iteratedFDeriv_comp_right` did not match the `Within` form.

No catalog verdict was written: this round is not a HUNT. What this round closed is the bridge, which was the one GAP-like holder issue.

1. **GAP 1 (S1 (ii), exhaustion on smooth functions).** The statement is, for every k ∈ ℤ, every real λ and every C^∞ F on ℝ⁴ of character k that is nonzero somewhere on S³ with −Δ_K F = λF on S³: λ = ℓ(ℓ + 2), ℓ = |k| + 2h for some h.
   - Its full strength is unchanged (K2: the hypotheses are met).
   - **The same statement on the frozen goal's carrier** is `PilotSmoothExhaustion`, at every point other than the origin; the two are equivalent (`smoothExhaustion_iff_pilot`).
   - Missing: μ with Green's identity; density of the polynomials in L²(S³, μ); and piece (3), every polynomial a finite sum of eigenfunctions. Piece (3) is pure algebra now, from `lapT_degree_drop`.
2. **GAP 2 (S1 (iii), the identification).** The statement is that the degree-ℓ, winding-k eigenspace (smooth, on the Pilot's carrier, or polynomial) is linearly equivalent to `harmonicPiece (bideg k h)`.
   - Missing: (a) restriction to S³ is injective on a piece; (b) the Fischer decomposition.
   - On the polynomial carrier, (a) and (b) are pure algebra now; the smooth carrier waits on GAP 1.
3. **GAP 3 (S1 (iv), completeness).** The statement is that the span of the character-k harmonics is dense in the character-k part of L²(S³, μ). Missing: μ, Stone–Weierstrass on S³, averaging over h_ξ, and the Fischer decomposition.
4. **GAP 4 (S1 (v), the rest).** The statement is that each m = −j, …, j occurs exactly once in each harmonic piece, that the multiplet is irreducible and unitary, and that the projections hold about every unit axis.
   - On the polynomial carrier, once each, irreducibility and unitarity for the Fischer inner product are pure algebra now.
   - Unitarity for μ waits on μ.
   - The axis n = g·e₃ follows by `roundLaplacian_leftTurn`; not proved here.
5. **GAP 5 (S2 (i), (ii) for the whole wave Φ).** The statement is that, on S-POS (OPL-0179, UNTRACED), the integral action and energy of a finite-energy wave of character k are the sums of the modal ones.
   - Without S-POS a mode's action is I_Sω(|A|² − |B|²).
   - CANDIDATE: c3 `ObjectGeometry.modal_energy_sum` (`docs\general-batch-4\codex_draft\GeneralBatch4.lean` line 252), once GAPs 2 and 3 hold and Green's identity on S³ holds.
6. **GAP 6, CLOSED (CB3 of CHECK-SPIN-BRIDGE; carried into the draft by FIX-SPIN-BRIDGE).** The frozen goal on the Pilot's carrier as a type is GAP 1 and nothing else. `round_carrier_closed` is proved (B5d of CHECK-SPIN-BRIDGE). Existence on that carrier as a type is proved (B6a). `round_character_spectrum_goal PCar PL ↔ PilotSmoothExhaustion ↔ SmoothExhaustion` (B6c, B6d). At the origin, Mathlib's Laplacian within `{y ≠ 0}` is its Laplacian (B5a), and it is 0 there on every degree-zero function (B5b). The character clause off the origin is from Mathlib's `ContinuousLinearEquiv.iteratedFDerivWithin_comp_right` (`Mathlib/Analysis/Calculus/ContDiff/Basic.lean` line 430), which needs no smoothness, with the Laplacian's formula in any orthonormal basis (B4a of CHECK-SPIN-BRIDGE). No change of carrier is needed.

## 5. The rule 9 list (in the reply as "Narrowed (rule 9)")

This round narrows nothing; it lifts one narrowing. The draft is narrower than its SPEC lines here:

1. **S1 (ii) exhaustion: the polynomial carrier only.**
   - Shown: the polynomial carrier, and on the Pilot's carrier among the members polynomial on S³.
   - Not shown: smooth functions (GAP 1).
   - **The frozen goal is not discharged.** It is proved on polynomial waves only, which its docstring excludes (Targets.lean lines 43 to 44).
2. **The full-turn sign: polynomial-only in the first draft, now superseded by K1 for every winding.**
   - Shown: T_{2π}F = (−1)^k F on every function of character k, about every axis.
   - Not shown: (−1)^k = (−1)^ℓ on the geometric degree-ℓ eigenspace of smooth functions (it needs ℓ ≡ k mod 2 there: GAP 1). On every harmonic piece it is shown.
3. **The projections: the third axis only, flagged SPECIFIC.**
   - Not shown: every unit axis; once each, irreducible, unitary (GAP 4).
4. **S1 (iii) and (iv): left as GAPs.**
   - Shown: the dimension of the pieces and the reduction.
   - Not shown: the identification (GAP 2); completeness (GAP 3).
5. **S2 (iv): "S = 0" not stated.** S2 (i), (ii) for the whole wave are GAP 5.
   - The reply and the docstring now say that "S = 0" is not stated, and why.
   - GAP 5's text now carries "on S-POS", which the first draft dropped.
6. **(Added for completeness.)** The results carried to the Pilot's carrier hold off the origin: exact for `negRoundLap_eigen_iff`, existence and exhaustion; not for `pilot_leftTurn_eigen`, whose conclusion is on S³ (CB2; its form in the Pilot's operator, B3a and B3b, is now carried). The type-level goal on the Pilot's carrier is GAP 1 (B6c, B6d); the narrowing on that carrier is lifted except for GAP 1 itself. No draft statement was on that carrier before, so nothing is weakened.

## 6. The SPEC correction for the queue (SERIES-ALIGN-11), not applied

**C16.** `docs\space-spin\SPEC.md` line 49, card S1.

- **Old:** "(GAP: its definition in Lean, which mathlib lacks; T1 chooses the Hopf chart or the restriction of ℝ⁴'s Laplacian to homogeneous harmonic polynomials)"
- **New (the checker's words):** "(the frozen goal's carrier and operator are on file: `Pilot.MF.Carrier.SmoothRightChar`, `negRoundLap`, built from Mathlib's Euclidean Laplacian, with the open leaf `round_carrier_closed`; the draft's great-circle Δ_K is joined to it by C2 of CHECK-DRAFT-SPACE-SPIN)"
- **Optional, for the aligner, now that the bridge is proved:** the last clause may read "… is proved equal to it on that carrier, `SpaceSpin.roundLaplacian_eq_negRoundLap` (C2 of CHECK-DRAFT-SPACE-SPIN; FIX-DRAFT-SPACE-SPIN)". **Superseded:** CB7 of CHECK-SPIN-BRIDGE corrects this clause (the sign and the place); the corrected text is in `FIX-SPIN-BRIDGE_HANDBACK.md`.
- **Why:** G2, one holder. The SPEC's sentence omits the carrier on file, and the draft's Δ_K is now joined to that carrier by a proved theorem.

## 7. Premises, laws, rule 8

- **Premises.** No premise is added to any theorem's mathematics. The bridge uses Mathlib and the Pilot's definitions only, so it is pure. These labels are now named, as the check directs:
  - the spin Form's premise A3 (the action S_S, GEO-S-3), UNTRACED. This is not axiom A3 of conservation (A3.1 to A3.4), which the draft does not use (C8a).
  - S-POS (OPL-0179, UNTRACED) enters through `hA` in `spin_modal_minimum` (C6) and through `hSPOS` in `spin_mode_relations`.
  - M1 (OPL-0177, UNTRACED) is the reading of `turnMat` (C8b).
- **Law list:** none new. Unreviewed laws and imports the draft rests on: the Form (UNTRACED), the spin Form's premise A3 and S-POS (UNTRACED, physical reading of S2 only), the variation (IMPORT, used in no proof), and M1 (UNTRACED, reading only).
- **General relativity.** No premise of it is touched or used. The first paper appears nowhere.
- **Rule 8, as the check says (its §8).** K1 gives every wave of one winding one full-turn sign. The textbook takes that as the univalence superselection postulate. On the Form it follows from the winding, with M1 for the reading. The burden is on the postulate.
- **Precision.** Every value is exact; nothing is rounded.

## 8. For the project manager (not changed here)

- **C12 (holder).** `spin_energy_zero_iff` and `spin_mode_relations` contain nothing of K_S.
  - Their holder is `object-geometry` 3.4: the first as a kernel row beside G-d, the second in G-c with c3.
  - The draft's docstrings now say so; the mathematics stays here until you move it.
- **The Pilot's leaf `round_carrier_closed`, and the origin (GAP 6).** As stated, the leaf's character clause reads the origin for k ≠ 0, and so do the type-level leaves `rcs_existence` and `rcs_exhaustion` on that carrier. Proved by CHECK-SPIN-BRIDGE (B4, B5, about 200 lines with docstrings, three standard axioms); no carrier change is needed (B6c).
- **For Codex (pure mathematics), in order:**
  - piece (3) of GAP 1 (pure algebra, from `lapT_degree_drop`);
  - GAPs 2 and 4 on the polynomial carrier (Fischer decomposition);
  - `round_carrier_closed` (now proved by CHECK-SPIN-BRIDGE, B5d; nothing left here);
  - μ, Green's identity and density, for GAPs 1, 3 and 5;
  - the projections about every unit axis (C4).
- **Worked examples, waiting for the author's yes by name:** `doublet_test` and `constant_test` (W = 2).
- **The specific results to bring to the author:** `axial_projection` and `axial_weight_range` (the third axis, S = 2).
- **Choices made** (none weakens anything):
  - **N1 (C3, "becomes its instance on the homogeneous polynomials").** A homogeneous polynomial of degree ℓ may mix characters ℓ − 2p, so it is not of one character k, and `full_turn_sign` cannot be an instance of K1 as stated.
    - It is kept, with its proof, relabelled as superseded for S1 (v)'s sign.
    - The instance on harmonic pieces is `full_turn_sign_harmonicPiece`.
    - Removing `full_turn_sign` would have left its class out (rule 9).
  - **N2 (C5).** The conjunct was added (stronger) rather than the docstring words removed. `constant_test` now takes no point argument; its earlier form follows (scratch Part A).
  - **N3 (C2).** GAP 1's `sorry` stays in the draft's form. The Pilot's form is a definition plus a proved equivalence, so no second `sorry` and no theorem on `sorryAx` was added.
  - **N4.** K2 and K4 of the check are not added to the draft; no correction asks for them. K1 and K3 are carried (scratch Part B).
  - **N5 (C14).** "left-invariant fields" stays: it is C9's own text, and it names vector fields of SU(2), not a thing of physics.
- **Files.**
  - `LEAN\patterns_codex2\fix_space-spin\` holds:
    - `SpinS1.lean` (= T's) and `DRAFT_REPLY.md` (= T's);
    - `SpinS1.orig.lean` (the checked draft);
    - `SpinS1Scratch.lean`;
    - `BridgeScratch.lean`, `Bisect1.lean`, `Bisect2.lean` and `OrdTest.lean` (development files, not load bearing);
    - `run1.txt`, `run2.txt`, `run_final.txt` and `scratch_run.txt`;
    - the scripts.
  - `T\reviews\FIX-DRAFT-SPACE-SPIN_work\` holds:
    - the two diffs;
    - `run_final.txt` and `scratch_run.txt`;
    - `scratch_tail.lean`;
    - `sig_diff.txt` and `audit_output.txt`;
    - `hunt_output.txt`;
    - the three spliced blocks;
    - `patch_lean.py`, `splice_reply.py`, `sig_diff.py` and `audit_run.py`.

## 9. For the author

The spin space now has one round Laplacian: the draft's definition is proved in Lean to be minus the operator the frozen spectrum goal is written on, at every point of the sphere, so the eigenvalues ℓ(ℓ + 2) carry over to the goal's own functions, with existence proved there and one open statement left (no other eigenvalue on smooth waves), which is not yet proved, so the goal is not yet discharged. A full turn multiplies every wave of winding k by (−1)^k, not only the standing ones, and two items wait for you by name: the projection theorem, which fixes one axis and is flagged as specific, and the two card tests (the doublet, the constant).
