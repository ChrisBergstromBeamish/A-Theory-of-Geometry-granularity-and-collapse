**State, Sun 6 Dec 2026, 03:15 PST (by `date`): DONE.** PHYSICS_RULES (7 to 14) and PROOF_GATE (whole) read; THEORY_COMMON read; T5 of `specs\THEORY_STEP_BRIEFS.md` with T3 and T1 of `...\GR-Dec 3\specs\SERIES_STAGE_BRIEFS_2026-12-04.md`, the CHECK-DRAFT model ("Added 21:36") of `specs\SERIES_WAVE_1_MESSAGES.md`, `specs\CHECK-DRAFTS_2026-12-04_MESSAGES.md`, and the standing additions at the end of both files. Read: `reviews\FIX-DRAFT-SPACE-SPIN_HANDBACK.md` (whole); `docs\space-spin\reviews\CHECK-DRAFT-SPACE-SPIN.md` (whole) and its `K_statements.lean`; the corrected `SpinS1.lean` (header, lines 680 to 770, 1100 to 1770 whole, the GAP comments 2400 to 2470) and `DRAFT_REPLY.md` (sections 1 to 4 and "Narrowed"); `reviews\SERIES-ALIGN-11.md` (state, section 0, sections 7 and 10, the C11-5 row); `docs\space-spin\SPEC.md` line 49; `Pilot\MF\Splits.lean` lines 100 to 190 and `Patterns\Finite\Targets.lean` lines 37 to 49 (in `patterns`; byte-identical in `patterns_codex2`). Nothing here uses conservation, a clock rate or a causal boundary, so GR_PROMPT.md was not reread.

**Headline.** The fix's file compiles in my own copy exactly as reported: exit 0; 139 theorems and lemmas; 138 on `propext`, `Classical.choice`, `Quot.sound` only; one on `sorryAx`, the GAP `round_character_spectrum_smooth_exhaustion`, on which nothing else depends. All 37 new theorems and lemmas are on the three standard axioms. **The bridge is right as Lean, and it AGREES:** at every point of S³ and for every member of the Pilot's carrier, Δ_K(F ∘ toLp) = −negRoundLap F. The sign is consistent with the eigenvalue ℓ(ℓ + 2) ≥ 0. The ambient identity agrees at 50 digits on six non-polynomial functions at 24 points of S³ (my own script). GAP 1 is one statement on both carriers, in both directions. **Verdicts on the 47 new or changed declarations: 43 AGREE, 4 AGREE AFTER CORRECTION, 0 DOES NOT AGREE.** **One claim DOES NOT AGREE: GAP 6 is not open.** My own Lean (30 theorems and lemmas, with 7 definitions and 2 instances, compiled on the three standard axioms) proves three things:
- the Pilot's open leaf `round_carrier_closed` (B5d);
- existence on the Pilot's carrier as a type (B6a);
- the frozen goal on the Pilot's carrier, as a type, holds exactly when GAP 1 holds (B6c, B6d).

So the origin is no obstacle and no change of carrier is needed. The C11-5 clause is carried after one correction: the sign and the place. 9 corrections. Nothing is weakened.

# CHECK-SPIN-BRIDGE: the independent check of the new Lean in `space-spin`'s draft

T = `TR\`. Work folder: `T\docs\space-spin\reviews\CHECK-SPIN-BRIDGE_work\`. Lean copy: `LEAN\patterns_codex2\check_spin_bridge\`.

## 0. What was checked, and how

- **The file.** `T\docs\space-spin\codex_draft\SpinS1.lean`, sha256 `3f4e26813f98ae20d2a88d0925890de36f4a71a43fbde3e5ebed8ed52081adac` (= the hand-back's and = `fix_space-spin\SpinS1.lean`). The checked draft, `SpinS1.lean.before_fix`, has sha256 `b44f372b…090ec` (= CHECK-DRAFT-SPACE-SPIN's).
- **Compiled.** A copy, `check_spin_bridge\SpinS1.lean`, was compiled with `lake env lean check_spin_bridge/SpinS1.lean` from `LEAN\patterns_codex2\`. Run 02:59:49 to 03:00:01 PST. Exit 0. The one diagnostic is `1144:8: warning: declaration uses 'sorry'` (`run1_output.txt`).
  - Before each run: no other Lean run alive (`tasklist`), and 17.0 GB free.
  - Never `lake build`. Nothing was written in `patterns`, `patterns_codex` or `gemini`.
- **My own Lean.** `check_tail.lean` (30 theorems and lemmas, B0 to B6 with their helpers, and 7 definitions and 2 instances) was appended to the copy as `check_spin_bridge\SpinS1Check.lean`, sha256 `d7ed7f97…76c79`, and compiled the same way. Exit 0. Every one of my statements prints `[propext, Classical.choice, Quot.sound]` (`check_run_final.txt`: 179 axiom lines, 139 of the draft and 40 of mine, one `sorryAx`, the GAP's).
- **My scripts** (in the work folder; run as `python -I -B -X utf8`):
  - `audit_axioms.py` (`audit_output.txt`): the axioms of every declaration, and a scan of the code.
  - `statement_diff.py` (`statement_diff_output.txt`): my own comparison of the statements before and after the fix.
  - `compare_k1_k3.py` (`compare_k1_k3_output.txt`): K1 and K3 against the draft.
  - `recompute_bridge.py` (`recompute_output.txt`): sympy for the derivatives, mpmath at 60 working digits, comparisons at 50.
  - `hunt_output.txt`: the T-GAP hunt.
- **The statement comparison**, mine (comments and docstrings removed):
  - 0 removed;
  - 46 named declarations added: 37 theorems and lemmas, 9 definitions;
  - 1 changed, `constant_test`;
  - every other statement unchanged.

  This agrees with the fix's `sig_diff.txt`.

## 1. `roundLaplacian_eq_negRoundLap` (item 1)

**The Pilot's definitions** (`LEAN\patterns\Pilot\MF\Splits.lean`; the same bytes in `patterns_codex2`, sha256 `b7c31c6d…e66b87`):

```lean
def SmoothRightChar (k : ℤ) (F : EuclideanSpace ℂ (Fin 2) → ℂ) : Prop :=      -- line 116
  ContDiffOn ℝ (⊤ : ℕ∞) F {x | x ≠ 0} ∧ (∀ (t : ℝ) x, 0 < t → F ((t : ℂ) • x) = F x) ∧
    ∀ (ξ : ℝ) x, F (Complex.exp (ξ * Complex.I) • x) = Complex.exp (-(k * ξ) * Complex.I) * F x

noncomputable def negRoundLap (F : EuclideanSpace ℂ (Fin 2) → ℂ) : EuclideanSpace ℂ (Fin 2) → ℂ :=  -- line 121
  fun x => -(InnerProductSpace.laplacianWithin F {y | y ≠ 0} ((‖x‖⁻¹ : ℂ) • x))
```

The leaf is `def round_carrier_closed : Prop := ∀ (k : ℤ) (F : EuclideanSpace ℂ (Fin 2) → ℂ), SmoothRightChar k F → SmoothRightChar k (negRoundLap F)` (line 149). The Pilot's report marks it "open" (`reports\pilot\MF\REPORT.md` line 59).

**The statement** (`SpinS1.lean` line 1469): for every `k`, every `F` with `SmoothRightChar k F`, and every `z` with `S3 z`,

`roundLaplacian (fun w => F (WithLp.toLp 2 w)) z = -Pilot.MF.Carrier.negRoundLap F (WithLp.toLp 2 z)`.

**Sign convention.** It is consistent with "eigenvalue ℓ(ℓ + 2)".
- negRoundLap is minus Mathlib's Laplacian, read at x/‖x‖.
- On a degree-zero function, Mathlib's Laplacian at a point of S³ is the sphere's Laplacian, which has nonpositive eigenvalues.
- So negRoundLap carries ℓ(ℓ + 2) ≥ 0. The frozen goal asks `negRoundLaplacian k u = lam • u` with `lam = ℓ(ℓ + 2)`, and the draft's `round_harmonic_eigen` gives −Δ_K Y = ℓ(ℓ + 2)Y.
- The bridge's −Δ_K = negRoundLap joins the two with the same sign.
- R3 of my script checks it at 50 digits on four harmonics: (p, q) = (2, 3), (1, 1), (2, 1) and (4, 0), that is ℓ = 5, 2, 3, 4 and k = 1, 0, −1, −4. At points of S³ and at |x| = 3, both negRoundLap(Y(x/|x|)) = ℓ(ℓ + 2)Y(x/|x|) and −Δ_K Y = ℓ(ℓ + 2)Y hold. The largest difference is 1.49 × 10⁻⁵⁹ (3 digits shown).

**Strength.**
- **The Lean statement is right, and its proof uses only C² at z and degree zero along the ray through z.** The character is not used, as the docstring says.
- **The words in five places are stronger than the Lean**:
  - the docstring title (line 1465): "on the frozen goal's carrier the draft's `Δ_K` is the Pilot's operator";
  - the module note (lines 45 to 46);
  - the `roundLaplacian` docstring (line 191);
  - the section note (lines 1288 to 1289 and 1294 to 1295, "proved equal where both are read");
  - the reply (line 17, "proved equal wherever both are read"; line 53; line 139, G2);
  - the hand-back's headline ("the draft's Δ_K is the Pilot's `negRoundLap`").

  Each drops the sign, and the last three also drop the place. What is proved is **−Δ_K = negRoundLap at every point of S³**. Correction CB1.
- **What the mathematics gives beyond the statement** (observation, no correction). A degree-zero F is constant along rays, and the frame z ↦ V_a(z) is real-linear. So the same identity holds at every x ≠ 0: R2 of my script agrees at |x| = 2 and 1/5, largest difference 4.39 × 10⁻⁶⁰. No result reads Δ_K off S³, so the statement's class, the points of S³, is the class of its claim.

**R2 (the bridge itself, my script).** For F(x) = G(x/|x|), I took three non-polynomial G. Two are complex-valued:
- exp(x₁ + 3y₂/10)cos(x₂y₁);
- 1/(3 + x₁ + 2y₁x₂);
- exp(ix₁y₂)(x₁ + iy₁)³√(5 + x₂ + y₁²).

At three points of S³ each, Δ_K F (by the draft's definition: the three great circles of `turnFrame`) and ΔF(z) (= −negRoundLap F(z)) agree. The largest relative difference is 4.75 × 10⁻⁶⁰ (3 digits shown).

## 2. `roundLaplacian_eq_ambient` (item 2)

**Statement** (line 1417): for every F on E4 with `ContDiffAt ℝ 2 F (toLp z)` and every z on S³, Δ_K(F ∘ toLp)(z) = ΔF(z) − D²F(z)(z, z) − 3 DF(z)z.

**My recomputation (R1)** used six non-polynomial functions, three of them complex-valued and none taken from the check's R1 set except the first:
- f1 = exp(x₁ + 3y₂/10)cos(x₂y₁);
- f2 = 1/(3 + x₁ + 2y₁x₂);
- f3 = sin(x₁x₂ + y₁) + x₂⁵y₂ + i log(2 + x₁² + y₂);
- f4 = exp(ix₁y₂)(x₁ + iy₁)³√(5 + x₂ + y₁²);
- f5 = |x|^{14/3} f1;
- f6 = atan(x₁ + y₂x₂) + i cosh(y₁).

The left side is computed from the draft's definition: second t-derivatives along cos t·z + sin t·V_a(z), with V₁ = iJz, V₂ = −Jz, V₃ = iz and Jz = (−z̄₂, z̄₁), taken from `turnFrame` and `jPartner`. The right side is computed from the ambient partial derivatives.
- At 4 random points of S³ each (24 cases), **the two sides agree at every one of 50 digits**. The largest relative difference is 7.69 × 10⁻⁵⁹. Sample, f1, 30 digits shown: 1.35507343201991007109956507671 on both sides.
- **Off S³** (|w| = 3/2 and 1/3), the stated form fails: the differences are 0.6275529658 and 0.7721442846 (10 digits shown). The general form r²ΔF − D²F(w)(w, w) − 3DF(w)w holds to 7.8 × 10⁻⁶¹.
- So the hypothesis `S3 z` is needed, and the statement is exact for its class. The 3 is produced by the mathematics: it is the number of frame vectors of S³ ⊂ ℝ⁴ (G3).

Verdict: AGREE.

## 3. `smoothExhaustion_iff_pilot` (item 3)

**The draft's form** (`SmoothExhaustion`, line 1632) **is the GAP's statement**: B0, `SmoothExhaustion = type_of% @round_character_spectrum_smooth_exhaustion := rfl`, compiles. **The Pilot's form** (`PilotSmoothExhaustion`, line 1641) reads the exhaustion leaf on the Pilot's carrier off the origin, with a real λ.

**Pilot ⇒ draft** (`smoothExhaustion_of_pilot`, line 1648). Take a smooth G on ℂ² of character k.
- `rayExt G` = G(x/‖x‖) is a member of the carrier (`rayExt_smoothRightChar`). Smoothness off the origin holds because x ↦ x/‖x‖ is smooth there. Degree zero holds because unitE(tx) = unitE x for t > 0. The character holds because unitE(e^{iξ}x) = e^{iξ}unitE x.
- It equals G on S³ (`rayExt_S3`).
- It is nonzero at the S³ point where G is nonzero.
- The S³ eigen-equation passes to the off-origin one by `negRoundLap_eigen_iff`.

Read line by line: AGREE.

**Draft ⇒ Pilot** (`pilotExhaustion_of_smooth`, line 1707). Take F in the carrier.
- `cutExt F` = ψ(|w|)F(w), with ψ = 0 on [0, 1/2] and ψ = 1 on [1, ∞), is smooth on all of ℂ². It is 0 near the origin, and a product of smooth functions elsewhere (`cutExt_contDiff`).
- It has character k, since |e^{iξ}w| = |w| (`cutExt_char`).
- It equals F on S³.
- A point x ≠ 0 with F x ≠ 0 gives x/‖x‖ on S³ with the same value, by degree zero.
- The off-origin eigen-equation gives the S³ one, by `negRoundLap_eigen_iff`.

Read line by line: AGREE.

GAP 1 is one statement on both carriers. My B6d adds that the frozen goal on the Pilot's carrier, **as a type**, is also this one statement (section 5).

## 4. K1 and `constant_test` (item 4)

- **`full_turn_sign_character`** (line 709) is K1 of the check, statement and proof, line for line (21 lines; names set aside; `compare_k1_k3.py`). B1 states K1 word for word and proves it by one call. AGREE. Its class: every axis n, every k ∈ ℤ, every function of character k (no polynomial, no smoothness, no degree), every point.
- **`full_turn_sign_harmonicPiece`** (line 763) is K1 at k = q − p with `full_turn_sign_winding`, on every harmonic piece. Its docstring begins "Instance of `full_turn_sign_character` (this file)". AGREE.
- **`constant_test`** (line 1752). Its proof is K3's: the same `hmem` steps in order, then `harmonicPiece_eigen hmem`. It does not use `neg_roundLaplacian_eq_lapT` or `lapT_C`. The new statement is stronger than the old: it adds the conjunct "character 0", for every ξ and z, and takes no point argument. B2 derives K3 (= the old statement) from it by one call. AGREE. It is a worked example, W, at ℓ = 0, waiting for the author's yes by name.

## 5. The carried results, and GAP 6 (item 5)

**The class of each carried result.**

| Result | Exact class (from the statement) | Is "off the origin" the exact class? |
|---|---|---|
| `negRoundLap_eigen_iff` (1529) | every member F, every λ ∈ ℂ: the S³ eigen-equation of Δ_K ⟺ negRoundLap F = λF at every x ≠ 0 | yes |
| `pilot_round_character_existence` (1591) | every k, h: a member F of the carrier (membership holds everywhere, the origin included), nonzero at some x ≠ 0, with negRoundLap F = ℓ(ℓ + 2)F at every x ≠ 0 | yes for the eigen-equation; the member's membership is full |
| `pilot_exhaustion_poly` (1605) | every member equal on S³ to a polynomial of winding k, nonzero at some x ≠ 0, with the eigen-equation at every x ≠ 0, λ ∈ ℂ | yes, among the members polynomial on S³ |
| `pilot_leftTurn_eigen` (1623) | hypothesis: the Pilot's eigen-equation off the origin; **conclusion: −Δ_K(T_g(F ∘ toLp)) = λT_g(F ∘ toLp) at every point of S³** | **no**: the conclusion is the draft's eigen-equation on S³. It does not say that T_g F is a member of the Pilot's carrier, nor that negRoundLap(T_g F) = λT_g F. |

The stronger form of the last holds. My B3a proves that T_g F is a member of the Pilot's carrier for every g ∈ SU(2). My B3b proves negRoundLap(T_g F) = λT_g F at every x ≠ 0. Correction CB2.

**GAP 6** (the frozen goal as a type on the Pilot's carrier; hand-back §4 item 6; reply §3 item 6; Lean lines 2450 to 2467).

*Full strength?* Yes. The fix names every piece:
- the leaf `round_carrier_closed`, with its three clauses;
- the eigen-equation at the origin for existence;
- the member nonzero only at the origin for exhaustion;
- GAP 1 for the rest.

The only thing left out is the two instances `Zero` and `SMul ℝ` on the carrier type. They are trivial, and my B6 builds them.

*Really open?* **No. DOES NOT AGREE, at these steps:**
1. **Hand-back and Lean line 2457.** The text says character k off the origin "needs the invariance of Mathlib's Laplacian under x ↦ e^{iξ}x, not in Mathlib (nearest: `ContinuousLinearMap.iteratedFDeriv_comp_right` … line 455, which needs F smooth on all of ℝ⁴)". But Mathlib has `ContinuousLinearEquiv.iteratedFDerivWithin_comp_right` (`Mathlib/Analysis/Calculus/ContDiff/Basic.lean` line 430). It needs **no smoothness** and works within any set on which derivatives are unique. With the Laplacian's formula in any orthonormal basis (`laplacianWithin_eq_iteratedFDerivWithin_orthonormalBasis`, `Laplacian.lean` line 161), it gives B4a: Δ[{y≠0}](F ∘ e^{iξ}) x = Δ[{y≠0}]F(e^{iξ}x) for every F and every x ≠ 0. The fix's search pattern `iteratedFDeriv_comp_right` does not match `iteratedFDerivWithin_comp_right` (its `hunt_output.txt` lines 200 to 203).
2. **The origin.** The text says "Lean's conventional value … not proved here". It is proved here:
   - B5a: Mathlib's Laplacian within {y ≠ 0} **is** Mathlib's Laplacian of ℝ⁴ at every point, the origin included. Near the origin, away from it, the two sets agree: `fderivWithin_congr_set'`, `Mathlib/Analysis/Calculus/FDeriv/Congr.lean` line 88.
   - B5b: for every function constant along rays (no smoothness), Mathlib's second derivative at the origin is 0. The proof is by scaling: F ∘ 2 = F, so D²F(0) = 4D²F(0).
   - B5c: hence negRoundLap F 0 = 0 for every member of the carrier.

**What my Lean proves** (all compiled, three standard axioms, `check_tail.lean`):
- B4a to B4e: `round_carrier_closed` holds exactly when its character clause holds at the origin. Smoothness off the origin, degree zero and the character off the origin are proved.
- **B5d: `Pilot.Leaf.round_carrier_closed` holds.** The leaf is open in the Pilot's file and was estimated there at about 150 lines.
- **B6a: `Pilot.Leaf.rcs_existence PCar PL` holds.** Here `PCar k` = {F // SmoothRightChar k F} and `PL k u` = negRoundLap u, well defined by B5d. The eigenfunction is `pilot_round_character_existence`'s, set to 0 at the origin. negRoundLap reads only off the origin.
- **B6c: `Patterns.Finite.Targets.round_character_spectrum_goal PCar PL ↔ PilotSmoothExhaustion`. B6d: the same ↔ `SmoothExhaustion`**, the draft's one `sorry`. For the exhaustion direction, a member nonzero only at the origin has k = 0 (its character at the origin) and λ = 0 (B5c), so h = 0.

So **the frozen goal on its own carrier, as a type, is GAP 1 and nothing else.** Corrections CB3 and CB4.

**The T-GAP hunt** (`hunt_output.txt`), short form:
- `catalog_search.py`, seven times:
  - the leaf's statement in other words;
  - the same with `--kind lean_theorem --kind lean_definition --kind lean_goal`;
  - the isometry invariance;
  - the value at the origin;
  - the goal as a type;
  - the smooth exhaustion;
  - once on the author's words, with `--kind author_message --kind settled_point --kind vetted_question` (msg_662, msg_901, msg_902 returned; nothing on these points).
- `--lean-uses negRoundLap` and `--lean-uses SmoothRightChar`: 0 declarations each.
- `--lean-used-by round_carrier_closed`: 0.
- `--decl Pilot.Leaf.round_carrier_closed`: a `def … : Prop`, used by nothing.
- `--gap "round_carrier_closed origin negRoundLap character"`: the goals of Targets.lean, NOT YET JUDGED.
- Grep for `round_carrier_closed` and `negRoundLap` in `patterns_codex2` (without `.lake`), in `patterns\Pilot` and `patterns\reports`, and in T: nothing proves the leaf. The Pilot's reports mark it open.
- `git grep` in Mathlib (commit `31ce06ea`, 19 Nov 2026):
  - every theorem of `Laplacian.lean`: composition on the left, linearity, no composition on the right;
  - `iteratedFDeriv(Within)?_comp_right`: line 430 found;
  - `fderivWithin_congr_set'`, `iteratedFDerivWithin_insert`;
  - "spherical harmonic", "Laplace–Beltrami", "Peter–Weyl": none.

**Verdicts:** GAP 6 is CLOSED, by this check's Lean, which still has to be carried into the draft. GAP 1 is unchanged: NO CANDIDATE, as the check and the fix found. No catalog verdict was written: this is not a HUNT.

## 6. The stronger C11-5 clause (item 6)

**Its exact text**, from FIX-DRAFT-SPACE-SPIN's hand-back §6, as SERIES-ALIGN-11 §0 quotes it. In place of "is joined to it by C2 of CHECK-DRAFT-SPACE-SPIN", in `docs\space-spin\SPEC.md` line 49:

> "… is proved equal to it on that carrier, `SpaceSpin.roundLaplacian_eq_negRoundLap` (C2 of CHECK-DRAFT-SPACE-SPIN; FIX-DRAFT-SPACE-SPIN)"

**Verdict: AGREE AFTER CORRECTION. My check carries it in this form.**
- The name is right: namespace `SpaceSpin`, as the compile prints it.
- The bridge is now independently checked (sections 1 and 2).
- But "proved equal to it" drops the sign and the place. "It" is the operator `negRoundLap`, and the theorem says Δ_K = −negRoundLap at every point of S³.

The corrected clause:

> "… is proved equal to minus it at every point of S³ on that carrier, −Δ_K(F ∘ toLp) = negRoundLap F (`SpaceSpin.roundLaplacian_eq_negRoundLap`; C2 of CHECK-DRAFT-SPACE-SPIN; FIX-DRAFT-SPACE-SPIN; checked by CHECK-SPIN-BRIDGE)"

The same line still says "with the open leaf `round_carrier_closed`" and "Code: (1) GAP: Δ_K". Both are out of date once B5d is carried into the draft and the bridge is placed (CB7).

## 7. Axioms (item 7)

- **`#print axioms` on every theorem and lemma** (`audit_output.txt`). 139 printed. The names printed equal the names declared, in order.
  - 138 print `[propext, Classical.choice, Quot.sound]`. These include all 37 new ones, listed one by one in `audit_output.txt`.
  - `round_character_spectrum_smooth_exhaustion` (line 1144, the GAP) prints `[propext, sorryAx, Classical.choice, Quot.sound]`.
- **The nine new definitions** also print the three standard axioms: `E4`, `sphereFrame`, `sphereBasis`, `unitE`, `rayExt`, `SmoothExhaustion`, `PilotSmoothExhaustion`, `cutoff`, `cutExt` (`check_run_final.txt`).
- **The code** has one `sorry`. It has no `axiom`, `admit`, `native_decide`, `implemented_by`, `opaque` or `unsafe`.
- `#print axioms` is transitive, so no theorem called proved depends on the GAP. **Only the GAP theorem uses `sorryAx`.**

## 8. Verdicts, one per new or changed declaration

Gate: G = a general statement; H = a step inside a proof; I = an instance with no chosen number; D = one direction of the equivalence; W = a worked example; Def = a definition. **43 AGREE, 4 AGREE AFTER CORRECTION, 0 DOES NOT AGREE.**

| # | Declaration (line) | Gate | Class it is shown for | Verdict |
|---|---|---|---|---|
| 1 | `full_turn_sign_character` (709) | G | every axis, every k, every function of character k, every point | AGREE (K1 word for word) |
| 2 | `full_turn_sign_harmonicPiece` (763) | I | every harmonic piece (p, q), every axis, every point | AGREE |
| 3 | `circle_second_deriv_C2` (1306) | G | every real normed space, every F C² at u, every v | AGREE |
| 4 | `toLp_greatCircle` (1343) | H | every z, V, t | AGREE |
| 5 | `realInner_comm` (1349) | H | every u, v | AGREE |
| 6 | `inner_toLp` (1356) | H | every u, v | AGREE |
| 7 | `norm_toLp_sq` (1361) | H | every w | AGREE |
| 8 | `S3_iff_norm` (1365) | H | every w | AGREE |
| 9 | `sphereFrame_orthonormal` (1385) | H | every z on S³ | AGREE |
| 10 | `finrank_E4` (1397) | H | — | AGREE |
| 11 | `laplacian_sphere` (1407) | H | every F, every z on S³ | AGREE |
| 12 | `roundLaplacian_eq_ambient` (1417) | G | every F C² at z, every z on S³ | AGREE (R1, 50 digits; the S³ hypothesis is needed, R1-off) |
| 13 | `radial_derivs_zero` (1433) | G | every real normed space, every F C² at x and constant along the ray through x | AGREE AFTER CORRECTION (CB6: the docstring says "every ray"; the Lean asks only the ray through x) |
| 14 | `roundLaplacian_eq_negRoundLap` (1469) | G | every k, every member F, every z on S³ | AGREE AFTER CORRECTION (CB1: the words drop the sign and the place; the Lean is right) |
| 15 | `unitE_eq_real_smul` (1496) | H | every x | AGREE |
| 16 | `norm_unitE` (1499) | H | every x ≠ 0 | AGREE |
| 17 | `unitE_of_norm_one` (1502) | H | every x with ‖x‖ = 1 | AGREE |
| 18 | `negRoundLap_unitE` (1505) | H | every F, every x ≠ 0 | AGREE |
| 19 | `S3_ofLp_unitE` (1511) | H | every x ≠ 0 | AGREE |
| 20 | `ray_unitE` (1515) | H | every F constant along rays, every x ≠ 0 | AGREE |
| 21 | `toLp_ne_zero` (1520) | H | every z on S³ | AGREE |
| 22 | `negRoundLap_eigen_iff` (1529) | G | every member F, every λ ∈ ℂ | AGREE |
| 23 | `rayExt_S3` (1546) | H | every G, every z on S³ | AGREE |
| 24 | `unitE_smul_pos` (1550) | H | every t > 0, every x | AGREE |
| 25 | `unitE_exp_smul` (1559) | H | every ξ, x | AGREE |
| 26 | `ofLp_exp_smul` (1563) | H | every ξ, y | AGREE |
| 27 | `contDiffAt_unitE` (1568) | H | every x ≠ 0 | AGREE |
| 28 | `rayExt_smoothRightChar` (1575) | G | every k, every smooth G on ℂ² of character k | AGREE |
| 29 | `pilot_round_character_existence` (1591) | G | every k, h; eigen-equation at every x ≠ 0 | AGREE |
| 30 | `pilot_exhaustion_poly` (1605) | G | every member polynomial on S³ of winding k, λ ∈ ℂ, off the origin | AGREE |
| 31 | `pilot_leftTurn_eigen` (1623) | I | every member, λ, g ∈ SU(2); conclusion in Δ_K on S³ | AGREE AFTER CORRECTION (CB2: the docstring form "Instance of …"; the class in the words) |
| 32 | `smoothExhaustion_of_pilot` (1648) | D | — | AGREE |
| 33 | `cutExt_S3` (1664) | H | every F, every z on S³ | AGREE |
| 34 | `cutExt_contDiff` (1668) | H | every member F | AGREE |
| 35 | `cutExt_char` (1698) | H | every member F, ξ, w | AGREE |
| 36 | `pilotExhaustion_of_smooth` (1707) | D | — | AGREE |
| 37 | `smoothExhaustion_iff_pilot` (1721) | G | GAP 1 in its two forms | AGREE |
| 38 | `constant_test` (1752), changed | W | ℓ = 0, every constant c: character 0 and −Δ_K = 0 on S³ | AGREE (stronger; K3's proof; waits for the author's yes by name) |
| 39 to 47 | `E4` (1302), `sphereFrame` (1379), `sphereBasis` (1401), `unitE` (1494), `rayExt` (1544), `SmoothExhaustion` (1632), `PilotSmoothExhaustion` (1641), `cutoff` (1657), `cutExt` (1661) | Def | — | AGREE, except `PilotSmoothExhaustion`: AGREE AFTER CORRECTION. Its docstring, "the leaf `Pilot.Leaf.rcs_exhaustion` read on that carrier", should add that by B6c it is the leaf at the type level, not only off the origin (CB3). `SmoothExhaustion` is the GAP's type (B0). |

The fix's tally for the 37 is right: 10 G, 2 I, 2 D and 23 H (my reading agrees). The fix adds no S, W or T.

## 9. Verdicts on the claims

| Claim (where) | Verdict |
|---|---|
| "139 theorems and lemmas … 138 on the three axioms … one on `sorryAx`, the GAP … on which nothing else depends" (hand-back headline, §3) | AGREE (my compile, section 7) |
| "The bridge of C2 is proved: on the frozen goal's carrier the draft's Δ_K is the Pilot's `negRoundLap`" (headline) | AGREE AFTER CORRECTION (CB1): "at every point of S³ on the frozen goal's carrier, −Δ_K is the Pilot's `negRoundLap`" |
| "from the general identity Δ_K F = Δ_{ℝ⁴}F − D²F(z)(z, z) − 3 DF(z)z" | AGREE, at points of S³ (R1) |
| "Only C² at z and degree zero are used; the character is not" (§2) | AGREE (by reading the proof) |
| "It carries existence, polynomial exhaustion and turn invariance over to the Pilot's carrier" | AGREE for existence and exhaustion; AGREE AFTER CORRECTION for the turns (CB2) |
| "makes GAP 1 one statement on both carriers" | AGREE (both directions, section 3; B0) |
| "K1 is in the draft as proved" | AGREE (word for word; B1) |
| "All 15 draft and reply corrections are applied in the checker's words" | not rechecked here, beyond C3 and C5 (AGREE), C2 (sections 1 to 3) and C15 for the new instances (CB2) |
| "One statement changed, and it is stronger" | AGREE (my statement comparison; B2) |
| "the carried results hold off the origin" (§5 item 6; reply "Narrowed" item 6) | AGREE AFTER CORRECTION: exact for `negRoundLap_eigen_iff`, existence and exhaustion; not for `pilot_leftTurn_eigen`, whose conclusion is on S³ (CB2). The origin is now handled too (B6). |
| "GAP 6 … It needs besides (1) the Pilot's open leaf `round_carrier_closed` … (2) the value at the origin … Not proved here" | full strength: AGREE. Open: **DOES NOT AGREE** (section 5, steps 1 and 2; B5d, B6a, B6c) |
| "Mathlib has no invariance of its Laplacian under a linear isometry; the nearest step is `ContinuousLinearMap.iteratedFDeriv_comp_right` … needs the function smooth on all of ℝ⁴" (reply §3; Lean lines 2457 to 2459) | DOES NOT AGREE: `ContinuousLinearEquiv.iteratedFDerivWithin_comp_right` (line 430) needs no smoothness; B4a |
| "The alternative is a carrier on the punctured space or on S³; that decision is yours" (hand-back §8) | DOES NOT AGREE: no carrier change is needed (B6c) |
| "Nothing is weaker … No STOP" | AGREE |
| "The bridge uses Mathlib and the Pilot's definitions only, so it is pure" (§7) | AGREE |

## 10. Gate, premises, laws, PHYSICS_RULES item 8

- **Proof gate.** Every new statement covers its whole class: every k, every member, every point of S³ or every point other than the origin, every λ, every g ∈ SU(2). The numbers in it (3 = the number of frame vectors of S³, the cut-off's 1/2 and 1) are produced by the mathematics or chosen inside a proof that no statement carries. My statements are general (N) and are steps, with no chosen number in any statement: the 2 of `twoE` and the π/k of `char_zero_of_origin` sit inside proofs. S = W = T = 0. G4: no place is singled out. The origin is the origin of the chart ℂ² ⊃ S³, not a place in M³, and B6 shows that the statement does not depend on it.
- **Premises.** No premise is added. The bridge and my B0 to B6 use Mathlib, the Pilot's definitions and the draft only (pure mathematics, DERIVED). The Form (GEO-S-1, A1) stays UNTRACED, as before. No conservation axiom (A3.1 to A3.4) is used.
- **Law list:** none new. The unreviewed laws and imports of the draft are unchanged: the Form, the spin Form's premise A3, S-POS and M1 (UNTRACED), and the variation (IMPORT).
- **PHYSICS_RULES item 8.** No premise of general relativity is touched, and the first paper appears nowhere. CHECK-DRAFT-SPACE-SPIN §8 stands: agreement of the spectrum with the representation theory of SU(2) is not a result. B6 is pure mathematics and changes nothing in that section.
- **Precision.** Every value of the theory here is exact. The numerical checks ran at 60 digits and are compared at 50. Every number above is shown with its digit stated.

## 11. The list of unfounded objections, each with the place that answers it

1. "Δ_K and the Pilot's operator are two Laplacians." The answer is `roundLaplacian_eq_negRoundLap` (line 1469) and R2.
2. "The bridge is checked only on polynomials." The answer is `roundLaplacian_eq_ambient`, for every F C² at the point, and R1 on six non-polynomial functions.
3. "The sign makes the eigenvalues negative." The answer is −Δ_K = negRoundLap with eigenvalue ℓ(ℓ + 2) ≥ 0 (R3).
4. "The Pilot's carrier reads the origin, so the goal there is another statement." The answer is B5c (negRoundLap F 0 = 0 on every member) and B6c (the goal ⟺ GAP 1).
5. "`round_carrier_closed` needs a Laplacian invariance that Mathlib lacks." The answer is B4a, by `ContinuousLinearEquiv.iteratedFDerivWithin_comp_right`, and B5d.
6. "GAP 1 on the draft's carrier is weaker than the goal's exhaustion." The answer is `smoothExhaustion_iff_pilot` and B6d.
7. "K1 needs smoothness or a degree." The answer is the hypotheses of `full_turn_sign_character`: character k only.
8. "The spectrum is the textbook's, so nothing is new." Agreement is never a result. What the Form adds is in CHECK-DRAFT-SPACE-SPIN §8.

## 12. Corrections (id, place, old words, new words, why)

**CB1. The sign and the place of the bridge, in words only (the Lean statement is right).**
- `SpinS1.lean` line 1465. Old: "on the frozen goal's carrier the draft's `Δ_K` is the Pilot's operator." New: "on the frozen goal's carrier, at every point of the three-sphere, the draft's `Δ_K` is minus the Pilot's operator (`−Δ_K = negRoundLap`)."
- Line 45. Old: "On that carrier the draft's `Δ_K` is the Pilot's operator". New: "On that carrier, at every point of `S³`, `−Δ_K` is the Pilot's operator".
- Line 191. Old: "On the frozen goal's carrier it is the Pilot's operator". New: "On the frozen goal's carrier, at every point of `S³`, it is minus the Pilot's operator".
- Lines 1288 to 1289. Old: "so the draft's `Δ_K` is the Pilot's operator there". New: "so `−Δ_K` is the Pilot's operator there, at every point of the three-sphere".
- Lines 1294 to 1295 and reply line 17. Old: "are proved equal where both are read" (the reply: "wherever both are read"). New: "−Δ_K and negRoundLap are proved equal at every point of `S³`, where the eigen-equations are read".
- Reply line 53. Old: "which the bridge proves equal to the Pilot's on the goal's own carrier". New: "whose negative the bridge proves equal to the Pilot's operator at every point of `S³` on the goal's own carrier".
- Reply line 139. Old: "the draft's `Δ_K` and the Pilot's `negRoundLap` are proved equal on the Pilot's carrier (C2)". New: "`−Δ_K` and the Pilot's `negRoundLap` are proved equal on the Pilot's carrier at every point of `S³` (C2)".
- Hand-back headline and §9. Old: "the draft's Δ_K is the Pilot's `negRoundLap`" and "is proved in Lean to be the same operator the frozen spectrum goal is written on". New: "−Δ_K is the Pilot's `negRoundLap` at every point of S³" and "is proved in Lean to be minus the operator the frozen spectrum goal is written on, at every point of the sphere".

Why: a statement's words never say more than its carrier (T1 point 4).

**CB2. `pilot_leftTurn_eigen`** (line 1619).
- (a) The docstring begins "Instance of `leftTurn_eigen` (this file)." (the instance form, C15).
- (b) The hand-back §2 and the reply line 73 name the class exactly. Old: "every turn carries every eigenfunction of the Pilot's operator". New: "every turn carries every eigenfunction of the Pilot's operator to an eigenfunction of Δ_K on S³ with the same λ".
- (c) Stronger, preferred: add my B3a (`T_g F` is a member of the Pilot's carrier, for every g ∈ SU(2)) and B3b (`negRoundLap (T_g F) = λ T_g F` at every x ≠ 0) from `check_tail.lean`, with `leftTurnE`, `act_contDiff`, `act_smul` and `act_ne_zero`. Then the turn result holds on the Pilot's carrier in the Pilot's form.

Why: the class of a carried result (item 5); G6.

**CB3. GAP 6 is not open.** Replace the GAP 6 text everywhere it stands:
- the Lean comment lines 2450 to 2467;
- the module note lines 99 to 100;
- reply §3 item 6, line 133 and "Narrowed" item 6;
- hand-back §4 item 6 and §5 item 6.

New: "The frozen goal on the Pilot's carrier as a type is GAP 1 and nothing else. `round_carrier_closed` is proved (B5d of CHECK-SPIN-BRIDGE). Existence on that carrier as a type is proved (B6a). `round_character_spectrum_goal PCar PL ↔ PilotSmoothExhaustion ↔ SmoothExhaustion` (B6c, B6d). At the origin, Mathlib's Laplacian within `{y ≠ 0}` is its Laplacian (B5a), and it is 0 there on every degree-zero function (B5b)."

Then move B4a to B4e, B5a to B5d and B6a to B6d, with their helpers (`rotE`, `twoE`, `fderivWithin_punctured`, `PCar` and its instances, `PL`, `zeroAt0`, `zeroAt0_mem`, `negRoundLap_congr_off`, `char_zero_of_origin`), into the draft's section "The bridge" as proved. Update G8:
- 6 general statements: `B4a`, `B4b`, `B5a`, `B5b`, `B5d`, `B6c`;
- their steps and the equivalence `B6d`;
- no S, W or T.

The `PilotSmoothExhaustion` docstring (line 1639) adds: "By `B6c` it is also the leaf `rcs_exhaustion` on the carrier type, the origin included."

Why: T-GAP (a gap that the mathematics on file closes is not reported as open); PHYSICS_RULES item 9 (calling a result "open" when it is derived).

**CB4. The "nearest" sentence.** Lean lines 2457 to 2459 and reply §3, the hunt paragraph. Old: "not in Mathlib (nearest: `ContinuousLinearMap.iteratedFDeriv_comp_right`, `Mathlib/Analysis/Calculus/ContDiff/Basic.lean` line 455, which needs `F` smooth on all of `ℝ⁴`)" (in the reply: "Mathlib has no invariance of its Laplacian under a linear isometry; the nearest step is …"). New: "from Mathlib's `ContinuousLinearEquiv.iteratedFDerivWithin_comp_right` (`Mathlib/Analysis/Calculus/ContDiff/Basic.lean` line 430), which needs no smoothness, with the Laplacian's formula in any orthonormal basis (B4a of CHECK-SPIN-BRIDGE)". Why: the search pattern missed the `Within` form; T-GAP.

**CB5. Hand-back §8.** Old: "This is pure mathematics, for Codex: about 150 lines (the Pilot's estimate) plus the origin's conventional values. The alternative is a carrier on the punctured space or on S³; that decision is yours." New: "Proved by CHECK-SPIN-BRIDGE (B4, B5, about 200 lines with docstrings, three standard axioms); no carrier change is needed (B6c)." The Pilot's own file keeps its `def` until its writer places a proof; the Pilot root is not this round's to change. Why: the project manager's decision list should not carry a decision the mathematics has made.

**CB6. `radial_derivs_zero`'s docstring** (line 1431). Old: "unchanged along every ray from the origin". New: "unchanged along the ray through `x` (`F (t • x) = F x` for every `t > 0`)". Why: the Lean asks less than the words say, so the theorem is stronger than its words.

**CB7. The C11-5 clause, for the aligner** (`docs\space-spin\SPEC.md` line 49). New, in place of "is joined to it by C2 of CHECK-DRAFT-SPACE-SPIN": "is proved equal to minus it at every point of S³ on that carrier, −Δ_K(F ∘ toLp) = negRoundLap F (`SpaceSpin.roundLaplacian_eq_negRoundLap`; C2 of CHECK-DRAFT-SPACE-SPIN; FIX-DRAFT-SPACE-SPIN; checked by CHECK-SPIN-BRIDGE)".
- Once CB3 is carried into the draft, also: Old "with the open leaf `round_carrier_closed`". New "with the leaf `round_carrier_closed` (proved, B5d of CHECK-SPIN-BRIDGE, carried into the draft)".
- And in the same card: Old "Code: (1) GAP: Δ_K". New "Code: (1) Δ_K: `SpaceSpin.roundLaplacian`, with −Δ_K = `negRoundLap` on S³ (`roundLaplacian_eq_negRoundLap`)".

Why: G2 (one holder); a statement's words neither wider nor narrower than its carrier.

**CB8. Reply "Narrowed" item 6 and hand-back §5 item 6.** Old: "the type-level goal is GAP 6". New: "the type-level goal on the Pilot's carrier is GAP 1 (B6c, B6d); the narrowing on that carrier is lifted except for GAP 1 itself". Why: PHYSICS_RULES item 9 (a narrowing that the mathematics lifts is said to be lifted).

**CB9. Hand-back §4, "Hunt … For the GAP written new here (6) … No candidate closes any GAP".** New: "GAP 6 is closed by CHECK-SPIN-BRIDGE (B5d, B6); GAP 1 has no candidate." Why: T-GAP.

## 13. No watering down (PHYSICS_RULES item 9)

**Weakened: nothing.** No correction above narrows a statement. CB1, CB2 (a, b) and CB6 bring words to their Lean statements. CB2 (c), CB3, CB5, CB8 and CB9 make the result stronger: a GAP called open is closed, and a narrowing is lifted. The C11-5 clause is carried with the sign and the place, which the theorem states. No result of the draft is left out.

## 14. For the project manager

- **The next fix round** (one Lean writer, in `patterns_codex2`): CB3 (move B3 to B6 into the draft), then CB1, CB2, CB4 and CB6, then the reply's texts. `check_tail.lean` compiles appended to the draft as it stands. A writer must rename the namespace `SpaceSpin.CheckBridge` and keep the statements word for word.
- **SERIES-ALIGN-12 or later:** CB7, the C11-5 clause as corrected. The "open leaf" words wait for CB3.
- **The Pilot's leaf `round_carrier_closed`:** proved here as mathematics. Whether the Pilot's `def` in `patterns` gets the proof (or a pointer to it) is a decision for the writer of that root. Nothing was written there.
- **What stays open:** GAP 1, and with it the frozen goal on its own carrier (B6d), and GAPs 2 to 5 as before.
- **Worked examples and specific results waiting for the author by name:** unchanged. `doublet_test` and `constant_test` are W; `axial_projection` and `axial_weight_range` are S.

## 15. For the author

Nothing to ask. Things to know:
- The spin space's two round Laplacians are now checked to be the same operator up to the usual sign. The draft's is built from the sphere's great circles; the frozen goal's is built from Mathlib's Laplacian of four-dimensional space.
- The question left open about the frozen goal's own functions at the centre point of ℂ² is settled by the mathematics: it adds nothing.
- So the frozen spectrum goal now waits on one statement only: that a smooth wave of winding k has no eigenvalue other than ℓ(ℓ + 2).
