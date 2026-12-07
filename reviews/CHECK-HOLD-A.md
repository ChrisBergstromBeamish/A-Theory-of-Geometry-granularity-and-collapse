STATE (Sun 6 Dec 2026, 21:52 PST by `date`; work from 21:09): DONE. CHECK-HOLD-A, the independent check (template T2 of `specs\THEORY_STEP_BRIEFS.md`, which is T1 of `GR-Dec 3\specs\SERIES_STAGE_BRIEFS_2026-12-04.md`, its eight points in order) of the four derivations HOLD-DERIVE-A wrote for R554, R581, R585, R592. THEORY_COMMON read; GR_PROMPT.md read. Verdicts: R554 AGREE AFTER CORRECTION; R581 AGREE AFTER CORRECTION (minor); R585 AGREE AFTER CORRECTION (one premise came in unlabelled: the comparison keeps the form; its two `sorry` statements are now proved in my scratch, no `sorry`); R592 AGREE AFTER CORRECTION (the name of the amount E; the block on established physics). Re-gate: GO for all four cards. NEXT: the controller applies the corrections (section 6) and runs the gate again on the four rows; the narrowings (section 7) go to the author. Nothing changed but this file and `reviews\CHECK-HOLD-A_work\`; Lean scratch only in `LEAN\patterns_codex2\check_hold_a\` with `lake env lean`; no `lake build`; no sub-agents; no Codex.

# CHECK-HOLD-A: the independent check of DERIVE-EXC-THIRD-CENTRE (R554), DERIVE-MIRROR-LIFT (R581), DERIVE-REST-AXES (R585), DERIVE-ORBITAL-SLOPE (R592)

**Read.** `specs\THEORY_COMMON.md` (whole) and its read-first files that bind a check: `PREMISE_RULE.md`, `PROOF_GATE.md`, `PHYSICS_RULES.md` items 7 to 14, `GR_PROMPT.md` (whole), `specs\PRE_PROOF_GATE.md` (whole); T2 of `THEORY_STEP_BRIEFS.md` with its standing additions; T1 of the series briefs. The four derivations whole; `reviews\HOLD-DERIVE-A_HANDBACK.md` whole; the gate's rows in `reviews\PRE-PROOF-GATE-W2.md` (sections 1 to 6); the four cards in `proof_cards\`; the deriver's four scratch Lean files; `docs\attr-exclusion\sources\SOURCE-EXCHANGE-SIGN.md` (sections 1, 8 to 14); `GeneralBatch3.lean` (`handed_reading`, `bloch`, `sigma`), `AttrExclusion.lean` (`invariant_pair_sign` and its docstrings); the author's msg_694 in his archive; the deriver's script outputs (to compare only). About 0.45 MB. Paper 1 is not used. The deriver's scripts were not run and not copied: every number below comes from the checker's own scripts.

**Method.** Point 1 (premises) first for each derivation, then point 2 with my own scripts (exact rational or symbolic arithmetic; mpmath at 40 to 60 digits only where an integration or a finite difference illustrates), then points 3 to 8. Scripts and outputs: `reviews\CHECK-HOLD-A_work\r554_third_centre_check.py`, `r581_mirror_lift_check.py`, `r585_rest_axes_check.py`, `r592_orbital_slope_check.py`, each with its `_output.txt`. Lean: every card's statement compiled by me with `lake env lean` from `LEAN\patterns\` (section 8).

## 0. Verdicts at a glance

| Row | Statement | Verdict | Corrections | Re-gate |
|---|---|---|---|---|
| R554 | TC-1 (every group: two independent equivariant copies of one representation and one invariant pair wave give invariant pair waves of both exchange signs) | AGREE | — | **GO** |
| R554 | TC-2 (the numbers N₊, N₋ for every W = ⊕ m_J V_J) | AGREE | — | |
| R554 | TC-3 (both sectors open exactly when two families' degrees differ by at most 2j; otherwise the sign (−1)^{2j}) | AGREE AFTER CORRECTION | R554-1, R554-2 | |
| R554 | "The register's wording is false as written" | AGREE AFTER CORRECTION (false on the reading "for every second family"; on the reading "for some second family" it is true and weaker than TC-3) | R554-3, R554-4 | |
| R554 | Section 8, the anchor's place in the chain | AGREE AFTER CORRECTION | R554-5 (a narrowing, N1) | |
| R581 | ML-1, ML-2 (lifts commuting with the turns are U ↦ Uw; involutive exactly when w² = 1) | AGREE | — | **GO** |
| R581 | ML-3 (w² = 1, det w = 1 ⟺ w = ±1) | AGREE | — | |
| R581 | ML-4 (the right circle keeps every winding; the half-turn reverses it) and the correction of "a lift keeps the winding" | AGREE (the half-turn counterexample also proved in Lean by the checker) | — | |
| R581 | ML-5 (S′ = (det R) R S for every lift in the right circle; every R given `hcov`), and the step to `handed_reading` | AGREE; the step to the claim AFTER CORRECTION (completeness) | R581-1 | |
| R581 | COVER is absent from Mathlib | AGREE AFTER CORRECTION (absent as a theorem; a route through Mathlib's `LinearIsometryEquiv.reflections_generate_dim` exists) | R581-2, R581-3 | |
| R585 | TA-0 (product property exactly when g′ = Γᵀg + gΓ) | AGREE | — | **GO** |
| R585 | TA-1, TA-2 (relations kept exactly when Ω is skew, every g, every compatible Γ) | AGREE as mathematics; AGREE AFTER CORRECTION as the a2 clause | R585-1, R585-2, R585-3 (narrowing N3) | |
| R585 | TA-3 (s·U and s·s kept) | AGREE (proved in scratch by the checker, no `sorry`) | — | |
| R585 | TA-4 (the clock factor dτ/dt = f/γ) | AGREE AFTER CORRECTION | R585-4 | |
| R585 | TA-5 (the turn law; Thomas's turn as its instance; the planar rates as its instance) | AGREE | — | |
| R585 | the two `sorry` statements | both proved in scratch by the checker; what they needed: section 3.9 | — | |
| R592 | OS-0 (ONE-LINE) | AGREE | — | **GO** |
| R592 | OS-1: −∇_B H = (q/2)(X − O) × V = q C² L_O/(2E) = q C² L_O/(2γE*) at every speed, every B, X, O | AGREE | — | |
| R592 | the factor: 1 against E/C², 1/γ against the rest amount; the low-speed form only its limit | AGREE AFTER CORRECTION (E is the centre's own amount γE*, not the complete amount H of A3.1) | R592-1 | |
| R592 | instances (a) to (c); closed orbits | AGREE | — | |
| R592 | section 8 (established physics; PHYSICS_RULES.md item 8) | AGREE AFTER CORRECTION | R592-2 (narrowing N2) | |

No statement DOES NOT AGREE. Every correction is listed in section 6 (id, place, old words, new words, why); the narrowings are listed apart in section 7.

---

## 1. R554 `exc_third_centre` (DERIVE-EXC-THIRD-CENTRE)

### 1.1 Point 1: the premises, before any recomputation

| Id | The derivation's label | Audit |
|---|---|---|
| TC-H1 (W = O ⊗ V_j) | DEFINITION of the class | Right. It is the class the gate asked to be defined; it does not carry physics beyond EX-P05 and M1 below. |
| TC-H2 (pair wave on W ⊗ W; exchange = swap) | EX-P05, UNTRACED | Right, and named on the law list. TC-1 to TC-3 are mathematics on W ⊗ W; their reading as pair waves is conditional on EX-P05, by name. |
| TC-H3 (joint turn of place and spin) | M1, UNTRACED | Right; named. |
| TC-H4 (orbital families turn as V_ℓ, ℓ ∈ ℕ) | mathematics once TC-H1 is granted | Right. |
| TC-H5 (independent copies) | DEFINITION | Right. |
| TC-H6 (swap sign of the invariant of V_J ⊗ V_J is (−1)^{2J}) | DERIVED (C3 (d)) | Right; recomputed (1.2). |
| TC-M (complete reducibility, the Clebsch–Gordan ladder, Schur) | mathematics, not in Mathlib | Right; confirmed absent (1.3). |
| SIGN-OBS, EX-P06, EX-P07, EX-P11, MIX | as the anchor labels them | Right in the table; one sentence of section 8 says more than these labels carry (R554-5). |

Nothing came in silently: no amount of energy, no clock rate, no special place (the third centre is a point of the class's definition; TC-1 has no place at all), no older document used as a source (the page's toy T2 and the earlier wording are quoted as the statements on file, not as carriers). Conservation: none of A3.1 to A3.4 is used, as the derivation says.

### 1.2 Point 2: recomputed with my own script

`r554_third_centre_check.py`, exact rational arithmetic, a method chosen to differ from the deriver's: V_J in the basis with the lowering operator normalised (F f_m = f_{m−1}, E f_m = (J − m)(J + m + 1) f_{m+1}; the relations [E, F] = H, [H, E] = 2E, [H, F] = −2F checked for 2J = 0 to 10); W = (⊕_a V_{ℓ_a}) ⊗ V_j; an invariant is a vector of W ⊗ W killed by H, E and F (the joint kernel of E and F on the part of each exchange sector where H = 0, exact rank). No theorem of representation theory is used for the numbers. Results:

- The invariant of V_J ⊗ V_J has the swap sign (−1)^{2J}, for 2J = 0 to 10.
- **The 260-case grid** (2j = 0 to 5; one or two families of degrees 0 to 4 with repeats; three families for 2j ≤ 3), by brute force over the whole W ⊗ W: the exact numbers equal TC-2's formula in all 260; "both sectors open" equals TC-3's criterion (two families a ≠ b with |ℓ_a − ℓ_b| ≤ 2j) in all 260; where one sector only is open it is the sign (−1)^{2j} in all 260. 0 disagreements.
- **Extended grid** (2j = 0 to 7; one to four families of degrees 0 to 7 with repeats: 3952 cases), by a reduction by families that uses only linear algebra (G and the swap both keep the blocks W_a ⊗ W_a and W_a ⊗ W_b ⊕ W_b ⊗ W_a; in the second the swap exchanges the two halves, so each sign gets dim(W_a ⊗ W_b)^G), checked against the brute force on all 260: 0 disagreements with TC-2 and with TC-3.
- The toy T2 (j = ½, ℓ = (0, 1)): N₊ = 1, N₋ = 4, as the page prints. The nine grid lines the derivation prints: all nine equal.
- Every one-family block holds 2 min(ℓ, j) + 1 invariants, all of sign (−1)^{2j} (64 blocks); every two-family block holds none exactly when |ℓ_a − ℓ_b| > 2j, and otherwise as many as the two ladders share (288 blocks).

### 1.3 The "exactly": a proof, and where its load rests

The derivation's section 6 is a proof of the "exactly", resting on TC-M and TC-H6; I checked each step and it holds (step 3 has a gap of completeness only: R554-2). I give a second route, to show what the load is:

1. **Off-diagonal blocks (elementary).** An invariant of W_a ⊗ W_b is a G-map from W_a* ≅ W_a to W_b. With W_a = V_{ℓ_a} ⊗ V_j, it is a G-map V_{ℓ_a} → V_{ℓ_b} ⊗ V_j ⊗ V_j; V_{ℓ_a} is spanned by its top vector under F, so the map is fixed by the image of the top vector, a vector with J_z = ℓ_a killed by E. If ℓ_a > ℓ_b + 2j, no vector of V_{ℓ_b} ⊗ V_j ⊗ V_j has J_z = ℓ_a, so the map is zero; the case ℓ_b > ℓ_a + 2j is the same with a and b exchanged. So |ℓ_a − ℓ_b| > 2j leaves no invariant in the block, with no decomposition theorem used.
2. **Diagonal blocks.** With the invariant form B on W_a (symmetric on the orbital factor, of symmetry (−1)^{2j} on the spin factor), every invariant of W_a ⊗ W_a is (A ⊗ 1)c_B for one G-map A of W_a, and its swap sign is (−1)^{2j} times +1 or −1 as A is B-self-adjoint or B-skew. So the opposite sector of the block is empty exactly when every G-map of V_ℓ ⊗ V_j is B-self-adjoint. That holds because V_ℓ ⊗ V_j holds each J at most once (the Clebsch–Gordan ladder), so its G-maps are combinations of the projections on its J parts, which are B-self-adjoint. This is the one place where the classical decomposition carries load.
3. **The "if".** For |ℓ_a − ℓ_b| ≤ 2j the ladders share a J; a top vector (J_z = J, killed by E) exists in each family's part (the J_z eigenspaces of V_ℓ ⊗ V_j grow in dimension by exactly one at each step down from ℓ + j to |ℓ − j|, so E from J_z = J to J_z = J + 1 has a kernel: elementary), and TC-1 places the shared V_J. For equal degrees nothing is needed at all: TC-1 applies with E = V_ℓ ⊗ V_j itself (my Lean instance `CheckHoldA.exc_equal_degree`, section 8).

So the "exactly" is proved in mathematics; its "only if" rests on the multiplicity-freeness of V_ℓ ⊗ V_j (Clebsch–Gordan), and on nothing else beyond elementary facts about J_z eigenspaces. Mathlib: I searched its source (git grep in `.lake\packages\mathlib`, commit 31ce06ea, 19 Nov 2026): `Mathlib/Algebra/Lie/Sl2.lean` has sl2 triples and primitive vectors (`IsSl2Triple`, `HasPrimitiveVectorWith`, `exists_hasPrimitiveVectorWith`), and nothing on complete reducibility of Lie modules, on Clebsch–Gordan or on Schur for SU(2). The derivation's "BLOCKED as Lean, not needed by the claim" stands; route 1 above (off-diagonal) could be written with the primitive-vector lemmas if the "only if" is ever wanted.

### 1.4 Point 3: the instance requirement, line by line

- The page's toy T2 is an instance of TC-2 and TC-3 by substitution (j = ½, ℓ = (0, 1)): it names the general statement; nothing is proved inside the case. TC-2 and TC-3 are mathematics with no Lean (TC-M); the toy rests on them, and the derivation says so.
- "The two boundary classes of 3.3 are both instances of TC-1": for the third centre, the substitution E = V_J, ι_a, ι_b the embeddings, needs those embeddings to exist; for equal degrees they are the two summands (compiled, section 8); for unequal degrees within 2j they are the top-vector copies of 1.3 item 3 (mathematics, not Lean). For C3 (f) the derivation itself says the substitution is not claimed: right.
- The held worked example (two electrons about a nucleus) is not computed and carries nothing: right, and listed for the author.

### 1.5 Point 4: strength against the carrier

- TC-1's sentence and its Lean (the card's output) agree clause for clause; the Lean does not need π_b ∘ ι_a = 0 and the card says so. Not weaker, not stronger.
- **The register's wording.** "With a second orbital family about a third centre, rotation-invariant pair waves occur with both full-exchange signs, for every j." Read as "for every second family" it is false: j = ½ with an s and a d family gives (N₊, N₋) = (0, 3); j = 0 with ℓ = (0, 1) gives (2, 0) (my script). Read as "for some second family" it is true for every j (two families of equal degree) and weaker than TC-3. So "false as written" holds on the first reading; the corrected form TC-3 is true on both and stronger than either. The page's 2.3 ("With a third centre … both signs occur") is false for one family (n = 1: (0, 2) at j = ½, ℓ = 1).
- The corrected register text of section 7 says "whose degree differs from the first by at most 2j"; with three or more families "the first" is not defined: R554-1.
- The same false wording stands in places section 7 does not list: R554-3.

### 1.6 Point 5: the author's words

The derivation quotes no words of the author; its quotations are of the SPEC, the register and the page (statements on file, not hints). It cites the SPEC's own archive search ("nothing in the author's words after 27 November on exclusion"); not redone here.

### 1.7 Point 6: PHYSICS_RULES.md item 8

No premise of general relativity is touched: no clock rate, no amount of energy carried between observers, no causal boundary. The derivation says so. The premise of established physics it names (the symmetrization of identical particles, one sector per kind, IMPORT not used) is stated as a premise, and the mathematics is shown to bear on it: without it, rotation about a third centre leaves both sectors open exactly when two families are within 2j. The observation that could decide is named (levels of two equal patterns bound about a centre where two families share a J), held as a worked example for the author. Right.

### 1.8 Point 7: the pull, in both directions

- Toward the textbook: the derivation does not fill the open sector with the symmetrization premise; it says rotation leaves both open and that which sector a kind's bound pairs occupy is not yet understood (section 9). Right.
- Toward the new: one sentence of section 8 says the sector "comes from the kind's exchange sign, which is EX-P06 (UNTRACED) as a hypothesis and the anchor's OBSERVED sign of the change". The anchor (checked and fixed) carries less: the sign of the change of the one-in-each-port reading for free pairs at a two-port mixer, kind by kind; under the mixture reading (UNTRACED) it bounds the share w on one side of ½ and does not read a pure sector ([Fix 17]); it reads no pair bound about a centre. The derivation's own section 9 says the selection is not yet understood. The sentence states where the sector comes from, which nothing on file derives: R554-5, listed as narrowing N1.
- The anchor check asked by the brief: everything else the derivation says of SOURCE-EXCHANGE-SIGN agrees with it at source: the electron sign through S5's own reduction (IMPORT, [Fix 14]); η per kind DERIVED on EX-P11 and the mixture reading; "a pure sector (w = 0 or w = 1) is bounded, not observed"; R549's reading is not a reading of bound pairs.

### 1.9 Point 8: both directions of the tested hypothesis

Both directions of "both sectors ⟺ two families within 2j" were computed (TC-1's construction for the "if"; the zero of the opposite sector for the "only if"), and I tried to break the equivalence on 3952 members of the class (up to four families, degrees to 7, 2j to 7): none breaks it.

### 1.10 Unfounded objections (written from the derivation's premise table and law list; each with the place that answers it)

1. "Rotation invariance always fixes the exchange sign of a pair." Answered by TC-1 and TC-3 (sections 4, 6): about a third centre with two families within 2j it does not; C3 (the isolated pair) is where it does.
2. "Two families of one degree are one family." Answered by TC-H5 and section 2 (two different radial waves).
3. "260 cases are a sample, not a proof." Answered by section 6 (proof on TC-M) and TC-1 in Lean; this check's section 1.3 gives a second route.
4. "The result needs the symmetrization premise of identical particles." Answered by section 10: it is an IMPORT, not used; without it the sector is not fixed by rotation.

---

## 2. R581 `mirror_lift` (DERIVE-MIRROR-LIFT)

### 2.1 Point 1: the premises

P4, P13 (a) to (d), P7 are labelled UNTRACED and named as the hypotheses they are; COVER is mathematics carried as `hcov`; no IMPORT is load bearing (the intrinsic-parity premise of established physics is comparison only). P13 (b) (inversion acts on the points as an involution) is the premise that carries "keeps the winding": the derivation says so (section 6). Nothing came in silently. Conservation: none used.

### 2.2 Point 2: recomputed (`r581_mirror_lift_check.py`, sympy exact; an exhaustive check on a finite group)

- ML-1, ML-2 on the non-abelian group S3, all 6⁶ = 46656 maps: exactly 6 commute with every left translation, each U ↦ U w with w = φ(1); exactly 4 are involutions, the same 4 as those with w² = 1.
- ML-3: the solutions of w² = 1, det w = 1 over 2 × 2 complex matrices are exactly ±1 (sympy `solve`); Cayley and Hamilton identically.
- The windings: Φ_u(U t_χ) = e^{−iχ} Φ_u(U) (k = 1) and Φ′_u(U t_χ) = e^{iχ} Φ′_u(U) (k = −1); Φ_u(U w) = conj(α) Φ_u(U) + conj(β) Φ′_u(U) for every U, w, u; the half-turn [[0, −1], [1, 0]] = su2(0, 1), det 1, square −1, sends Φ_u to Φ′_u; w t − t w = 0 for every χ exactly when β = 0; the right circle acts on the doublet by u ↦ e^{−iθ}u (so diag(i, −i), w² = −1, gives u ↦ −iu: the derivation's "∓i").
- ML-5: R(g)ᵢⱼ = ½ tr(σⱼ g†σᵢ g) equals the Lean `rot` entry by entry; real; bloch(g u) = R(g) bloch(u) with no normalisation; det R(g) = (|α|² + |β|²)³; R Rᵀ = (|α|² + |β|²)² 1; diag(e^{−iθ/2}, e^{iθ/2}) gives the turn by +θ about the third axis; S′ = (det R) R S for R = ±R(g₀), every phase s, on SU(2).
- The step to `handed_reading`: its `bloch` and `sigma` (GeneralBatch3.lean lines 289 to 299) are the same as MirrorLift's, so `mirror_reading_O3`'s conclusion is `hP13` by substitution with S = (Q/2) bloch u (`hS` in `handed_reading`'s proof).

### 2.3 Point 4: strength

- "a lift keeps the winding" (register, HAN23, SPEC 3.2, the page's 3.2): false for every lift outside the right circle; the half-turn reverses it. I proved the counterexample in Lean (`CheckHoldA.Mirror.half_turn_reverses`, with `half_turn_lift`, `doublet_right`, `doublet'_right`, `half_turn_sq_det`: the half-turn has determinant 1 and square −1, and lifts the winding-1 doublet to a wave that takes the factor c where the doublet takes c̄). The derivation's correction is right, and it is not a weakening: P13 (b) makes the mirror's lift an involution, and the involutive lifts are ±1, inside the right circle.
- The card's removed step ("homotopic to the identity … the winding is kept") is rightly removed: every U ↦ Uw is homotopic to the identity, the half-turn included.
- One clause is missing from "the step to the claim": after the mirror the doublet is also turned by g₀ (a left translation), and the winding must survive that too. It does, because left and right translations commute: R581-1 (completeness, not a narrowing).

### 2.4 COVER and Mathlib (the brief's question)

Searched Mathlib's source by git grep only, under `LEAN\patterns\.lake\packages\mathlib\` (commit 31ce06ea): `specialUnitaryGroup` and `specialOrthogonalGroup` occur only in `Mathlib/LinearAlgebra/UnitaryGroup.lean` (definitions and membership lemmas; no map between them); `Mathlib/LinearAlgebra/CliffordAlgebra/SpinGroup.lean` defines `pinGroup`, `spinGroup` and shows that conjugation keeps vectors, with no statement onto the orthogonal group; the quaternion files (`Algebra/Quaternion.lean`, `Analysis/Quaternion.lean`, `Analysis/Normed/Algebra/QuaternionExponential.lean`, `Algebra/DualQuaternion.lean`) hold no rotation of three coordinates; no "double cover", "Cartan–Dieudonné" or SO(3) onto statement. So **COVER is absent from Mathlib as a theorem**: the derivation is right.

But one Mathlib theorem gives a short route to it: `LinearIsometryEquiv.reflections_generate_dim` (`Mathlib/Analysis/InnerProductSpace/Projection/FiniteDimensional.lean` line 228; compiled with `#check` in my scratch): every linear isometry of a finite-dimensional real inner product space is a product of at most dim reflections. With my exact checks: R(i n·σ) = 2nnᵀ − |n|² 1, minus the reflection in the plane normal to a unit n; R(g h) = R(g) R(h) for all g, h of the turns; so for R a product of k reflections, (det R) R = (−1)^k R = R(g) with g the product of the k half-turns i nₘ·σ, an element of SU(2) (checked on random products of one, two and three reflections). The bridge from matrices with RᵀR = 1 to `≃ₗᵢ` exists in part (`LinearIsometryEquiv.toMatrix_mem_unitaryGroup`, `Analysis/InnerProductSpace/PiL2.lean` line 960). This route replaces "the four cases of the largest diagonal entry": R581-2, R581-3. The verdict on the card is unchanged: `hcov` is carried openly, which gate check 7 allows.

### 2.5 Points 3, 5, 6, 7, 8

- Instance requirement: `handed_reading` (ii) is called with `hP13` := ML-5; the hypotheses meet (2.2). No physics is proved inside a case.
- The author's words: none quoted; the earlier page's words are quoted as HINT and the P13 text as UNTRACED: right.
- PHYSICS_RULES.md item 8: no premise of general relativity is touched: right. The established-physics block names intrinsic parity as a premise (comparison only) and says the lifts outside the circle are excluded by P13 (b), not by rotation: right, and no observation is named that would decide which lift the physical mirror is (the derivation says so, quoting the earlier page).
- The pull: the derivation does not lean on intrinsic parity to choose ±1; it derives ±1 from P13 (b) and says what P13 (b) is. Right.
- Both directions: "keeps the winding" was tested both ways (the right circle keeps, every w with β ≠ 0 does not); I tried S3 exhaustively for ML-1, ML-2.

### 2.6 Unfounded objections

1. "Any lift that commutes with the turns keeps the winding, since the turns are connected." Answered by ML-4 and section 6 (the half-turn).
2. "The sign of a mirror on a spin-½ doublet is an arbitrary phase." Answered by ML-3 with P13 (b): ±1.
3. "COVER is assumed." Answered by section 7 (`hcov`, named) and 2.4 above (a Mathlib route).

---

## 3. R585 `rest_axes_transport` (DERIVE-REST-AXES)

### 3.1 Point 1: the premises, before any recomputation

| Id | The derivation's label | Audit |
|---|---|---|
| U (g(U, U) = −C², τ own time) | DEFINITION | Right. |
| FORM (η in each platform observer's own units) | DERIVED on row 50's premises (S-I UNTRACED, A3-M UNTRACED, msg_609 HINT) | Right as labelled. |
| CONV (g = D⁻ᵀηD⁻¹ in another observer's units) | DERIVED (algebra) | Right (my A2b). |
| COMPAT (g′ = Γᵀg + gΓ) | "HYPOTHESIS of the class … not a law of the theory" | **As a hypothesis of the Lean statements, right. As the a2 clause, a premise came in without a label**: section 2 says "In the platform observers' own units g = η at every event and Γ = ω, the generator of the change between neighbouring platform frames, which keeps η (ωᵀη + ηω = 0)". That the comparison of readings between neighbouring events, where the clock rates and rulers differ, keeps the form is not derived on file. A3.2 converts readings by the clock rate f; comparing the components directly in one observer's units (Γ = 0 there) is not compatible wherever the conversion varies along the path (my A2c, A2d: its defect is g′ in that observer's units, and D⁻¹D′ is not η-skew in platform units). R585-1. |
| M-4 (`moving_observer_reads`) | PROVED, REVIEW PENDING | Right as labelled; it owes its review (gate check A for placement): R585-4. |
| T1, P8, P7 | UNTRACED | Right; named. |
| k (msg_694) | HINT | The derivation's words "a constant of a species, fixed by an anchor" are the SPEC's restatement, not the author's words (archive file `msg_694_to_695_2026-11-27_we_can_never_have_a_rule.txt`). The author (msg_694, 27 November 2026): "We can fix as long as there are parameters to fix. We can never have a rule. A rule means we don't understand something." Not load bearing; R585-5. |

Looked for what comes in silently (T1 point 1): general relativity's own description of a region taken as given: yes, in part: COMPAT is the metric-compatibility half of general relativity's premise that directions are compared by the Levi-Civita connection (∇g = 0); the other half (no torsion) is not used. A straightest path as a postulate: no (the transport is not a path law; T1 is named). A delay: no. A special place: no. One number carried between observers: no.

### 3.2 Point 2: recomputed (`r585_rest_axes_check.py`)

Part A, exact (sympy, symbolic where small, otherwise exact rational points):
- A1: d/dτ g(X, Y) = g(DX, Y) + g(X, DY) + Xᵀ(g′ − Γᵀg − gΓ)Y identically (4 × 4, every entry a function of τ): the product property holds exactly when g′ = Γᵀg + gΓ, the derivation's sign.
- A2: the derivation's two descriptions are one class: in another observer's units, g = D⁻ᵀηD⁻¹ with Γ = DωD⁻¹ − D′D⁻¹ (ω keeping η) is compatible (True). The comparison "components compared directly in one observer's units" (Γ = 0 there) is not (False), nor its reading in platform units, Γ_P = D⁻¹D′ (False).
- A3: h′ = a + a g(U, U)/C² + Ωh (so Ωh when g(U, U) = −C²) and G′ = (ahᵀ + haᵀ)/C² + Ω(G + 1) + (G + 1)Ωᵀ, at a generic exact point (True, True).
- A4: TA-3's two derivatives at a generic exact point, with every g-skew F written F = g⁻¹K (True, True; g(Fs, s) = 0).
- A5: every compatible Γ is ½g⁻¹g′ + g⁻¹K; M = Λ⁻¹DΛ and Λ⁻¹FΛ keep η; their space blocks are skew; two compatible comparisons differ by a part skew for g (all True).
- A6: at four exact points (γ = 5/4, 13/12, 17/15, 25/24, V in general directions, dV/dτ in other general directions): B(V) keeps η; the space block of B⁻¹dB/dτ is skew; its turn vector (W X = w × X) is +(γ²/(γ + 1))(V × dV/dτ)/C², not the negative (True ×4; False ×4). So the axes carried by changes alone turn relative to the platform's axes changed along V at −(γ²/(γ + 1))(V × dV/dτ)/C² per own time, as the derivation says.
- A7: the planar bends from TA-5 with the derivation's F: pure B: dφ/dτ = −qB_z/M_I and dφ_s/dφ = 1 + γ(k − 1); pure E normal to V: dφ/dτ = qE_n/(M_I V) and dφ_s/dφ = 1 − γ + kγβ² (both True; the speed stays fixed).

Part B, mpmath at 40 digits, classical Runge–Kutta with 800 steps on [0, 0.8], on a path of my own (a frame Λ₀(τ) with entries in polynomials and sines; g = Λ₀⁻ᵀηΛ₀⁻¹; Γ = ½g⁻¹g′ + g⁻¹K(τ); F = g⁻¹K_F(τ); A = (2/5)FU so that g(U, U) stays −C²; derivatives of g exact). Residuals at τ = 0.8, in the order |g(U,U) + C²|, max|g(U, eᵢ)|, max|g(eᵢ, eⱼ) − δᵢⱼ|, |g(s, U)|, |g(s, s) − 1| (rounded for display):
- B0 at τ = 0: 0, 0, 0, 0, 2.3 × 10⁻⁴¹.
- B1, compatible Γ, skew Ω: 7.3 × 10⁻¹⁷, 6.7 × 10⁻¹⁵, 8.3 × 10⁻¹⁵, 4.5 × 10⁻¹⁵, 1.9 × 10⁻¹⁵ (the integration error): kept.
- B2, compatible Γ, Ω with one diagonal entry 1/10: the triad's relations break by 0.167; g(U, U), g(U, eᵢ), g(s, U), g(s, s) stay kept (as TA-1 and TA-3 say: h does not depend on the diagonal of Ω).
- B3, the same form g but the comparison "components compared directly" (Γ = 0, not compatible), skew Ω: 1.72, 0.252, 0.314, 0.175, 0.189: nothing is kept, g(U, U) included.
- B4 (TA-5), with the frame Λ = [U/C, the carried triad] (so Λ(C, 0, 0, 0) = U, as TA-5 asks): W skew along the path to 1.8 × 10⁻¹⁵; the space part of Λ⁻¹s against σ from σ′ = Wσ: 6.9 × 10⁻¹⁵ at τ = 0.8; the time part of Λ⁻¹s: 3.3 × 10⁻¹⁵.

### 3.3 Point 3: the instance requirement

The flat laboratory (g = η, Γ = 0) meets COMPAT (0 = 0) and gives card M3 (i), (ii) by substitution; the planar bends are TA-5 by substitution (A7); Thomas's turn is TA-5 with Λ = B(V) (A6). Each names the general statement; no physics is proved inside a case. Right.

### 3.4 Point 4: strength

- TA-1 to TA-3 as mathematics: the Lean statements carry every condition of the sentences (every n, every m, every open preconnected interval, every symmetric g, every compatible Γ, every Ω, F, κ). The Lean does not ask g to be invertible; the sentence says "symmetric, invertible": the Lean is wider, and that is allowed (nothing uses invertibility).
- TA-1 to TA-4 as the a2 clause: stronger than the carrier. The a2 clause ("with clock rates that differ over the laboratory") is carried only if the comparison of readings between neighbouring events keeps the form there, which nothing on file derives: R585-1, R585-2.
- TA-4 says TA-1 to TA-3 hold "with any increasing C¹ clock in place of τ": true with U kept as dX/dτ (the four-velocity per another clock t is (dτ/dt)U, with g = −C²(dτ/dt)²); the sentence should say which U it keeps: part of R585-4.

### 3.5 Point 5: the author's words

The one citation is msg_694 (R585-5 above).

### 3.6 Point 6: PHYSICS_RULES.md item 8

The derivation names the premise "one metric … with directions compared between events by its Levi-Civita connection" and writes "nothing in TA-1 to TA-5 rests on it". The mathematics shows more precisely: the Levi-Civita premise is two premises, (i) the comparison keeps the form (∇g = 0) and (ii) it has no torsion. TA-1 to TA-3 rest on (i), carried as COMPAT; nothing rests on (ii) or on which compatible comparison is chosen. Where (i) stops holding is not derived: it fails for the comparison by conversion through one observer's units wherever the clock rate or the rulers vary along the path (A2c, B3), and nothing on file says which comparison the readings of the theory use there. The one comparison between places on file, the bridge (`bridge_between_two_places`; GR_PROMPT.md section 4: Γ = exp(−W/C²) "is the ratio of the clock rates and of the amounts read, and the factor of the rulers along the relative motion"), is a conversion of readings by a scale; read as the comparison of a carried vector between neighbouring platforms, a scale that is not 1 does not keep η in own units (A2d is its general form). So (i) is not derived from the bridge either; it is a premise of the a2 reading. The observation that could decide is the one the derivation names (the turn of a gyroscope's axes carried on a path about a body, against a reference at infinite distance); no value is read. R585-3, narrowing N3.

### 3.7 Point 7: the pull

Toward the textbook: COMPAT is the textbook's metric postulate. The derivation states it as a hypothesis and keeps the Levi-Civita connection out, but its section 2 then reads the physical comparison as compatible without a label: this is the pull filling a gap (`PREMISE_RULE.md` point 7, "never fill a gap with a standard law"). Toward the new: nothing: the statements are not called new against the textbook, and the planar rates and Thomas's turn are called agreement, not result. Right.

### 3.8 Point 8: both directions

"Kept exactly when skew": both directions computed (A3: kept relations force G′ = Ω + Ωᵀ = 0; B1 keeps, B2 breaks). I also broke the hypothesis COMPAT itself (B3): a skew Ω does not keep the relations under the direct comparison. So COMPAT is load bearing, which is why its physical reading needs its label.

### 3.9 The two `sorry` statements: what they need, and both now proved in scratch

The derivation's two main statements compile with `sorry` in the deriver's scratch. I compiled them as the card writes them (statements identical, checked by diff) and wrote their proofs, following the card's pseudo code steps 2 to 5: **`rest_axes_transport` (TA-1, TA-2) and `spin_transport_kept` (TA-3) are PROVED in scratch, no `sorry`, standard axioms only** (`LEAN\patterns_codex2\check_hold_a\CheckRestAxes.lean`; section 8). What they needed, all mathematics, no Mathlib gap, about 200 lines:
1. The algebra of the form (`bil_eq`, `app_eq`, `bil_add_left` and the five like it, `bil_sum_left`, `bil_sum_right`, `bil_symm`): `bil` written as `X ⬝ᵥ (Matrix.of g *ᵥ Y)`, then `add_dotProduct`, `Matrix.mulVec_add`, `Matrix.mulVec_sum`, `dotProduct_sum` and the like.
2. The compatibility rewrite `bil_compat`: from `hcomp`, `bil g′ X Y = bil g (Γ X) Y + bil g X (Γ Y)` (`Matrix.of g′ = Γᵀ * g + g * Γ`, then `Matrix.mulVec_mulVec`, `Matrix.dotProduct_mulVec`, `Matrix.vecMul_transpose`). With it, `hasDerivAt_bil` (the deriver's TA-0) becomes the product formula for D.
3. TA-3: the derivative of g(s, U) is 0 on I (`hUU`, `hsym`, C ≠ 0, `field_simp`); `IsOpen.is_const_of_deriv_eq_zero` (`Mathlib/Analysis/Calculus/MeanValue.lean` line 795) with `h0.1`; then the derivative of g(s, s) is 0, using g(U, s) = 0 and g(Fs, s) = 0 (from `hF` at X = Y = s and `hsym`).
4. TA-1, TA-2, forward: hᵢ′ = Σⱼ Ωᵢⱼhⱼ; the derivative of Σᵢ hᵢ² is 2Σᵢⱼ hᵢΩᵢⱼhⱼ = 0 (`skew_sym_zero`: a skew array against a symmetric one sums to 0); constancy on I and `Finset.sum_eq_zero_iff_of_nonneg` give h ≡ 0; then the derivative of Σᵢⱼ (Gᵢⱼ − δᵢⱼ)² is 0 by `flow_zero` (with B symmetric and Ω skew, Σᵢⱼ (Bᵢⱼ − δᵢⱼ)(Σₖ ΩᵢₖBₖⱼ + Σₖ ΩⱼₖBᵢₖ) = 0, reduced to `skew_sym_zero` three times); so G ≡ δ.
5. TA-1, TA-2, converse: the relations hold on the open I, so G is constant near τ (`IsOpen.mem_nhds`, `HasDerivAt.congr_of_eventuallyEq` with `hasDerivAt_const`), its derivative is 0 (`HasDerivAt.unique`), and the derivative formula at h = 0, G = δ gives Ωᵢⱼ + Ωⱼᵢ = 0.
The proofs follow the card's pseudo code; the card's step 3 names `Matrix.trace_mul_comm` for the G step, and the proof uses the sums directly instead (`flow_zero`). For the Lean writer: these proofs may be taken as they stand (scratch; the writer builds, the checker did not).

### 3.10 Unfounded objections

1. "A spin's axes must be carried by the Levi-Civita connection." Answered by section 8 and TA-1 to TA-3: every compatible comparison keeps the relations; the choice among them decides only which turn is called zero.
2. "Where clock rates vary, the triad cannot stay orthonormal." Answered by TA-1, TA-2 (every g, every compatible Γ), with R585-1's label on the reading of a2.
3. "The planar rates are a separate result." Answered by TA-5 and Part A3 (an instance).

---

## 4. R592 `orbital_slope` (DERIVE-ORBITAL-SLOPE)

### 4.1 Point 1: the premises

P7, IP3, BIND UNTRACED and named; ACTION IMPORT (under the standing words), used for the Legendre form and instance (c), named; UNIF, SLOPE, Q-1 definitions; DOMAIN (one clock rate over the laboratory) the class. Conservation: A3.1 (H the complete amount, each entry once), A3.2 (one f over the laboratory), A3.3 (γE* the reading of the laboratory): stated. One number carried between observers: no. Silent arrivals: one. Section 0 and "The factor" call E "the amount of energy the laboratory reads for the moving centre", while section 3 (A3.1) calls H the centre's amount, every entry once. E = H − W0 = γE*, without the setting-independent entries J_QΩ and U_b. Against H/C² the factor is (E + W0)/E, not 1 (my script 5c). The result is right with E = γE*; the name is not: R592-1.

### 4.2 Point 2: recomputed (`r592_orbital_slope_check.py`, sympy exact; mpmath at 60 digits)

- −∇_B H = (q/2)(X − O) × V, all three components, symbolically at every B, X, O, p (True); V = ∂H/∂p = C²π/E (True).
- 1 − V·V/C² = E*²/E²; E = γE*; C² − V·V = C²E*²/E² > 0, so |V| < C at every π; π = (E/C²)V (all True).
- (q/2)(X − O) × V = qC²L_O/(2E) = qL_O/(2γM_I) (True, True).
- The factor against E/C²: 1; against E*/C²: 1/γ (True); against (E + W0)/C²: 1 + W0/E.
- The limit: √(1 − v²/C²) → 1 as v → 0; at v = 0 exactly L = 0 for the moving centre itself, so the low-speed form is a limit, not an instance by substitution.
- The Legendre step for every V with |V| < C: p = γ(E*/C²)V + J_Q a; H = γE* + J_QΩ + U_b; γE* = √(E*² + C²π·π) (True ×3).
- Instance (b), circular orbit: (q/2) r × V = q V r/2 = qL/(2γM_I) (True).
- Instance (c), both signs of q: the orbit X(t) of radius γM_I V/(|q|B) about its centre solves γM_I dV/dt = qV × B at speed V; μ about the orbit's centre = −(γM_I V²/(2B²)) B (True for q > 0 and q < 0).
- Closed orbits: on a closed orbit that is not planar, the mean moment about two origins is the same, (0, 0, 7q/50) (exact integrals).
- Five random points, every component of the setting, finite differences at 60 digits: max |−∂H/∂B_k − ((q/2)(X − O) × V)_k| = 2.49 × 10⁻⁶⁰.

### 4.3 Points 3, 4, 5

- Instance requirement: (a) B = 0, (b) the circular orbit, (c) the bend are substitutions into OS-1; (c) takes the orbit from P7, IP3 and ACTION, named; nothing is proved inside a case. Right.
- Strength: the Lean statement carries every clause of OS-1 (every C > 0, E* > 0, q, W0, X, O, p, B, δ; three distance coordinates, the allowed case); "at every speed below C" is a conclusion (V·V < C²), not a hypothesis: right. OS-0 is ONE-LINE (`HasFDerivAt.comp`): right.
- The author's words: none quoted; the earlier page as HINT.

### 4.4 Point 6 and point 7: established physics and the pull, both ways

- **Toward the textbook.** The derivation does not keep the slow-motion form μ = (q/2M_I)L as a result; it derives the slope at every speed and retires the slow-motion form as an approximation (G3). It states both factors (1 against E/C², 1/γ against the rest amount) and does not choose one to match the textbook's "g_L = 1". Right: no leaning.
- **Toward the new.** Section 8 names as the premise of established physics only the slow-motion statement (g_L = 1 with the rest inertia), and its item on general relativity says the premise "one fixed amount of energy carried from one observer to another" would put E* in the denominator, "wrong by the factor γ at every speed". The comparison side, stated as a labelled comparison (IMPORT, not load bearing): established relativity's own moment of a moving point charge is (q/2) r × v, which for the circular orbit is the loop moment I·A = qVr/2 = qL/(2γm) (my script 8b): the same as OS-1 at every speed. So OS-1 differs from established physics only against its slow-motion statement, which established physics itself labels slow motion. In this class (one clock rate over the laboratory) no premise of general relativity is tested: the γ of the denominator is the reading between observers in relative motion (A3.3, `moving_observer_reads`), which established relativity carries too. The sentence that E* "would be wrong by γ" is true; it does not locate a premise that established physics holds. R592-2, narrowing N2.
- PHYSICS_RULES.md item 8: so the right statement is "no premise of general relativity is touched in this class"; the step by which general relativity merges the frames' values into one boundary is not touched (the derivation says so).

### 4.5 Point 8: both directions

Both factors computed; the identity tested at every B (symbolic) and at random points; the orbit instance for both signs of q; the closed-orbit mean against two origins. Nothing breaks.

### 4.6 Unfounded objections

1. "At high speed the orbital moment needs a correction factor." Answered by OS-1 (exact at every speed; factor 1 against E/C², 1/γ against E*/C²).
2. "The slope was taken at B = 0 only, with a remainder O(B²)." Answered by section 2 and OS-1 (every B; a derivative, nothing truncated).
3. "The moment depends on the origin." Answered by "Closed orbits" (the mean on a closed orbit does not).

---

## 5. PHYSICS_RULES.md items 7 to 11 across the four

- Premise tables and law lists: present in all four; audited above. Unreviewed laws and imports each result rests on: R554: EX-P05, M1 (no IMPORT). R581: P13 (a) to (c), P4 (no IMPORT). R585: P8, T1, P7 (instance), S-I through row 50, **and COMPAT's physical reading (UNTRACED, R585-1)**. R592: P7, IP3, BIND; ACTION (IMPORT).
- No law is offered to close any gap; where each derivation stops it says what is not yet understood (R585 gains one item: which comparison the readings of the theory use between events where the clock rates and rulers differ).
- Full precision (item 11): no result rests on a rounded number; the deriver's and my Part B residuals are illustrations, rounded for display only. Exact arithmetic throughout Parts A.
- Words: checked with `check_words.py` (section Files).

## 6. Corrections (id, place, old words, new words, why)

**R554**
1. R554-1. `DERIVE-EXC-THIRD-CENTRE.md` section 7, row 1, the true form for the register and EXC15. Old: "With a second orbital family about a third centre whose degree differs from the first by at most 2j (equal degrees included)". New: "With orbital families about a third centre of which two have degrees that differ by at most 2j (equal degrees included)". Why: TC-3's condition is on some two families; with three or more, "the first" is not defined. The SPEC row of section 7 the same ("whose degree differs from the first family's" → "two of whose degrees differ").
2. R554-2. Section 6, step 3. Old: "With ℓ_a ≤ ℓ_b this is |ℓ_b − j| ≤ ℓ_a + j, that is ℓ_b − ℓ_a ≤ 2j (the other inequality, j − ℓ_b ≤ ℓ_a + j, always holds)." New: "With ℓ_a ≤ ℓ_b the intervals meet exactly when |ℓ_b − j| ≤ ℓ_a + j and |ℓ_a − j| ≤ ℓ_b + j. The second always holds. The first is ℓ_b − j ≤ ℓ_a + j together with j − ℓ_b ≤ ℓ_a + j, and the latter always holds; so it is ℓ_b − ℓ_a ≤ 2j." Why: the condition |ℓ_a − j| ≤ ℓ_b + j was left out (completeness; the result is unchanged).
3. R554-3. Places with the same false wording that section 7 does not list: `docs\attr-exclusion\parts\p07_s5.html` line 31 ("with a second orbital family about a third centre, invariant pair waves occur in both sectors"); `docs\attr-exclusion\codex_draft\AttrExclusion.lean` docstrings at lines 374 to 375 and 977 to 978 ("a second orbital family about a third centre, with invariants in both sectors"). New, in each: "two orbital families about a third centre whose degrees differ by at most 2j, with invariants in both sectors". Why: the universal reading is false (1.5).
4. R554-4. Section 0 item 4 and section 7, "Why this is a correction". Add after "is false when it is read for every second family": "; read for some second family it is true, and weaker than TC-3". Why: the statement on file has two readings; the correction should say which one is false (1.5).
5. R554-5 (narrowing N1). Section 8, paragraph "What TC-3 says about the anchor's place in the chain". Old: "So for such pairs the sector cannot come from rotation; it comes from the kind's exchange sign, which is EX-P06 (UNTRACED) as a hypothesis and the anchor's OBSERVED sign of the change for the kinds read." New: "So for such pairs rotation does not fix the sector. What fixes it is not yet understood (section 9): the candidate on file is the kind's exchange sign, EX-P06 (UNTRACED); the anchor reads, kind by kind, the sign of the change of the one-in-each-port reading for free pairs at a two-port mixer (OBSERVED), which under the mixture reading (UNTRACED) bounds the sector share on one side of ½ and does not read a pure sector ([Fix 17]) nor a pair bound about a centre." Why: section 7 below.

**R581**
6. R581-1. Section 4, "The step to the claim", last sentence. Old: "the doublet keeps winding 1 under every lift in the right circle (ML-4), so both projections lie in the kept winding after the mirror." New: "the doublet keeps winding 1 under every lift in the right circle (ML-4) and under the turn by g₀ (a left translation commutes with every right translation), so both projections lie in the kept winding after the mirror." Why: the mirror acts by g₀ and by the lift; the sentence covered the lift only (completeness).
7. R581-2. Card `proof_cards\R581_mirror_lift.md`, "Gap" line and section 7 of the derivation, "to prove it: an explicit g₀ from R (the four cases of the largest diagonal entry), size M". New: "to prove it: Mathlib's `LinearIsometryEquiv.reflections_generate_dim` writes R as a product of k ≤ 3 reflections; (det R) R = (−1)^k R is the product of the k half-turns R(i nₘ·σ) = 2nₘnₘᵀ − 1, and R is multiplicative, so g₀ = Πₘ i nₘ·σ ∈ SU(2) (checked exactly, CHECK-HOLD-A 2.4); the bridge from RᵀR = 1 to a linear isometry of `EuclideanSpace ℝ (Fin 3)` is the remaining step; size S to M". Why: a shorter route through a theorem on file (G2: call what is proved).
8. R581-3. Derivation section 7, "COVER in Lean", and the card: "Mathlib holds no cover of SO(3) by SU(2)" stays; add "; Mathlib does hold the generation of every orthogonal map by reflections (`LinearIsometryEquiv.reflections_generate_dim`), from which COVER follows (R581-2)". Why: the same; the gap is smaller than the card says.

**R585**
9. R585-1. Section 2, "What 'clock rates that differ over the laboratory' means here", the sentence "In the platform observers' own units g = η at every event and Γ = ω, the generator of the change between neighbouring platform frames, which keeps η (ωᵀη + ηω = 0)." New: "In the platform observers' own units g = η at every event. If the comparison of readings between neighbouring platform observers keeps the form (COMPAT-P, UNTRACED: not derived on file; it is the metric-compatibility half of general relativity's Levi-Civita premise), it is Γ = ω with ωᵀη + ηω = 0. The comparison by conversion through one observer's units (A3.2: components compared directly in A's units) does not keep the form wherever the clock rate or the rulers vary along the path (CHECK-HOLD-A A2c, A2d, B3)." Premise table: add the row COMPAT-P, UNTRACED, "used in: the reading of TA-1 to TA-4 as the a2 clause". Law list: add COMPAT-P to "Unreviewed laws and imports the results rest on" for the a2 clause. Card R585, input line "this is the a2 clause, 'clock rates that differ over the laboratory'": append "on COMPAT-P (UNTRACED)". Why: 3.1, 3.4.
10. R585-2. Section 7, second item. Old: "So the choice decides which turn is called zero, and no statement here depends on it." New: "So the choice among compatible comparisons decides which turn is called zero, and no statement here depends on it. That the comparison is compatible at all is load bearing (COMPAT-P): with the direct comparison in one observer's units a skew Ω does not keep the relations (CHECK-HOLD-A B3). Which comparison the readings of the theory use between events where the clock rates and rulers differ: not yet understood." Why: 3.8.
11. R585-3 (narrowing N3). Section 8, "What the mathematics shows". Old: "So the premise of general relativity that fixes one comparison (the Levi-Civita one) is a premise about which turn is zero, and nothing in TA-1 to TA-5 rests on it." New: "General relativity's premise is two premises: the comparison keeps the form (∇g = 0) and it has no torsion. TA-1 to TA-3 rest on the first, carried as COMPAT (COMPAT-P for the a2 reading); nothing rests on the second, nor on which compatible comparison is chosen, which decides only which turn is called zero." Why: section 7 below.
12. R585-4. Section 0 TA-4 and section 4 TA-4. Add: "(`moving_observer_reads`: PROVED, review pending: the factor f/γ owes that review before placement)" and "U stays dX/dτ; per another clock t the four-velocity is (dτ/dt)U". Why: 3.1 (M-4's state), 3.4.
13. R585-5. Premise table, row k. Old: "HINT (msg_694)". New: the SPEC's restatement, labelled UNTRACED, beside the author's own words, labelled HINT. The author (msg_694, 27 November 2026): "We can fix as long as there are parameters to fix. We can never have a rule. A rule means we don't understand something." Why: an assistant's restatement of a hint is the assistant's (`PREMISE_RULE.md` point 2); not load bearing.

**R592**
14. R592-1. Title, section 0 (OS-1's line "with E … the amount of energy the laboratory reads for the moving centre"; "The factor"), section 8, "For the author" item 1, and the card's output. Old: "E the amount of energy the laboratory reads for the moving centre". New: "E = γE* = H − W0, the centre's own amount (rest and motion) as the laboratory reads it, without the setting-independent entries J_QΩ and U_b". And under "The factor" add: "Against the complete amount H/C² (A3.1) the factor is (E + W0)/E." Why: 4.1 (A3.1 makes H the complete amount; my script 5c).
15. R592-2 (narrowing N2). Section 8. Old, first bullet: "The orbital factor g_L = 1 with the rest inertia, μ_L = (q/2M) L, a statement of slow motion (IMPORT, comparison only)." New: "Two statements of established physics (IMPORT, comparison only): the slow-motion factor g_L = 1 with the rest inertia, μ_L = (q/2M)L; and the moment of a moving point charge, (q/2) r × v, which for a circular orbit is the loop moment qVr/2 = qL/(2γM) at every speed." Old, second bullet's bridge: "Bridge: as V → 0 both give q/(2M_I); agreement is no result." New: "Bridge: OS-1 agrees with the second at every speed and with the first only in the limit V → 0; agreement is no result." Old, third bullet: "The premise of one fixed amount of energy carried from one observer to another …: the slope's denominator is the amount the laboratory reads, γE*, not the one number E*; writing E* there gives a slope wrong by the factor γ at every speed." New: "No premise of general relativity is tested in this class (one clock rate over the laboratory). The denominator γE* is the reading between observers in relative motion (A3.3, `moving_observer_reads`); established relativity carries the same γ. Writing E* there would give a slope wrong by γ at every speed; established physics writes the rest amount there only in its slow-motion form." Why: section 7 below.

## 7. Narrowings, listed apart (PHYSICS_RULES.md item 9: what, where, why)

- **N1 (R554-5).** What: the sentence that the sector of a pair bound about a centre "comes from the kind's exchange sign … and the anchor's OBSERVED sign of the change". Where: DERIVE-EXC-THIRD-CENTRE.md section 8. Why: the anchor, checked and fixed, carries only the sign of the change of the one-in-each-port reading for free pairs at a two-port mixer; under the mixture reading it bounds the share on one side of ½, it does not read a pure sector ([Fix 17]) and it reads no bound pair; the derivation's own section 9 calls the selection not yet understood. The premise of general relativity the weaker wording assumes: none (no premise of general relativity is touched). TC-1 to TC-3 keep their full strength.
- **N2 (R592-2).** What: where OS-1 goes against established physics, and the item on general relativity. Where: DERIVE-ORBITAL-SLOPE.md section 8. Why: established relativity's own moment of a moving point charge equals OS-1 at every speed (my script 8b, comparison only); the difference is only against the slow-motion statement; in a laboratory with one clock rate no premise of general relativity is tested. The premise of general relativity the weaker wording assumes: none; the burden stays where the derivation put it for the slow-motion statement. OS-1, its factor 1 against γE*/C², its factor 1/γ against the rest amount, and the retirement of the slow-motion form keep their full strength.
- **N3 (R585-3, with R585-1 and R585-2).** What: "nothing in TA-1 to TA-5 rests on" general relativity's Levi-Civita premise; and the a2 clause read as the class "every g, every compatible Γ" without a label on compatibility. Where: DERIVE-REST-AXES.md sections 2, 7, 8; the card's input line. Why: TA-1 to TA-3 rest on compatibility, which is half of that premise; the direct comparison in one observer's units breaks the relations (B3); nothing on file derives that the readings of the theory are compared compatibly where clock rates and rulers vary. The premise of general relativity the narrower wording names: ∇g = 0. TA-0 to TA-5 as mathematics keep their full strength (every g, every compatible Γ, every path, every clock); the flat-laboratory clauses (i), (ii) and the planar rates do not depend on COMPAT-P (Γ = 0, g = η is compatible).

## 8. Lean compiled by the checker (scratch only; `lake env lean` from `LEAN\patterns\`)

Folder `LEAN\patterns_codex2\check_hold_a\` (script `run.sh`, log `runs.txt`; it waits while another Lean or lake program runs):

| File (sha256) | Result | Axioms (`#print axioms`) |
|---|---|---|
| `CheckExcThirdCentre.lean` (`bc26504ad21f3ef80e3fbb27874edf681aecb1927be550a9e18c8e0095b271e3`) | exit 0, no `sorry`. `exc_third_centre`: the card's statement (identical to the deriver's by diff), proved by the card's three steps. `exc_equal_degree`: its instance for two families of one degree (W = E × E, the embeddings `inl`, `inr`, the projections `fst`, `snd`), with no decomposition theorem | `propext`, `Classical.choice`, `Quot.sound` (both) |
| `CheckMirrorLift.lean` (`a51ef17adc9ba30bf506341d3e9611e2890c08d08dd8e7fe45d899b64029cc54`) | exit 0, no `sorry`. The card's eight theorems (copied; the namespace renamed); the checker's `doublet_right`, `doublet'_right`, `half_turn_lift`, `half_turn_sq_det`, `half_turn_reverses` (the counterexample to "a lift keeps the winding"); `#check` of `LinearIsometryEquiv.reflections_generate_dim` and `reflections_generate` (they exist) | `mirror_lift_group`: `propext`; `winding_kept`: none; the rest the three standard |
| `CheckRestAxes.lean` (`7caa040cafe7be6b66db45d10d020f9d5a73e0a07fd73abcf580d8ff75b92ea3`) | exit 0, no `sorry`. `rest_axes_transport` and `spin_transport_kept` (the card's statements, identical by diff) PROVED by the checker; `hasDerivAt_bil` (the deriver's); the lemmas of 3.9 | the three standard (`rest_axes_transport`, `spin_transport_kept`, `bil_compat`, `flow_zero`) |
| `CheckOrbitalSlope.lean` (`df4d83f11740f36ed51ce4f47a932b8bc2a1cd408836baa956a502ab03fb3cbc`) | exit 0, no `sorry`. `orbital_slope` (copied; identical by diff) | the three standard |

The deriver's four scratch files hash to the sha256 values its hand-back prints (checked). The first compile of `CheckRestAxes.lean` failed on a missing `open Matrix` (my error, fixed); every run is in `runs.txt`.

## 9. Proof gate (G1 to G10) and re-gate

GENERAL or SPECIFIC, each result: TC-1, TC-2, TC-3 GENERAL (every group; every finite-dimensional W; every j, every number and list of families); ML-1, ML-2, ML-4 GENERAL (every group), ML-3 GENERAL (every 2 × 2 complex matrix of determinant 1), ML-5 GENERAL with the spin Form's 2 and the allowed three distance coordinates; TA-0 to TA-5 GENERAL (Lean: every n, every m; the four coordinates of the instances are the allowed specific case); OS-0, OS-1 GENERAL with the allowed three distance coordinates. No approximation in any load-bearing step (the slow-motion form of R592 leaves as one). No special place. G8 of this check: N = S = W = T = 0 proposed (my Lean `exc_equal_degree` and the half-turn lemmas are scratch, written to test statements, not proposed as cards).

**Re-gate, per card** (the eight checks of `PRE_PROOF_GATE.md`):
- **R554 `exc_third_centre`: GO.** 1 PASS (EX-P05, M1 are readings, not hypotheses of the statement); 2 PASS; 3 PASS (C3's boundary); 4 PASS (C3 (f) is a related construction on direction-free waves, not a substitution); 5 PASS (mathematics); 6 PASS (the card); 7 LIKELY (proved in scratch by the deriver and again by me); 8 PASS. The claim wording to use is TC-3 with R554-1.
- **R581 `mirror_lift`: GO.** All PASS; 7 LIKELY with `hcov` carried openly (route to remove it: R581-2).
- **R585 `rest_axes_transport`, `spin_transport_kept`: GO; `turn_law`: GO once its Lean statement is written into the card** (the card gives it in words with its pseudo code; Λ⁻¹ exists because Λᵀ g Λ = η). Check 1 PASS because COMPAT is a hypothesis carried in the statement; the page's a2 reading names COMPAT-P (R585-1). 7 LIKELY: both statements are now proved in scratch by the checker (section 3.9); the Lean writer can place them.
- **R592 `orbital_slope`: GO.** All PASS; 7 LIKELY (proved in scratch, compiled again by me).

## 10. What is not yet understood (exact statements; nothing offered to close any)

- R554: which sector the pairs of one kind bound about a centre occupy where rotation leaves both open (the derivation's section 9, unchanged).
- R581: which lift the physical mirror is (unchanged).
- R585: which comparison of readings between neighbouring events the theory's readings use where the clock rates and rulers differ along the path; TA-1 to TA-3 hold for every compatible one and fail for the direct comparison in one observer's units. (New; R585-2.) And, unchanged: what turns a packet's rest axes (P8, k).
- R592: P7 and BIND (unchanged).

## For the author

1. R554: the words on file "with a second orbital family about a third centre, both signs occur" are false when read for every second family and true, but weaker, when read for some second family; the derivation's corrected form ("exactly when two families' degrees differ by at most 2j") is true and stronger than both, recomputed exactly on 3952 cases. Listed for you; nothing asked.
2. Narrowing N1 (R554): one sentence said the sector of pairs bound about a centre comes from the kind's sign and the anchor; the anchor reads only the sign of the change for free pairs at a mixer, so the sentence now says what fixes the sector is not yet understood. Nothing of TC-1 to TC-3 is weakened.
3. Narrowing N2 (R592): the orbital slope at every speed, q C² L/(2γE*), is the same as established relativity's own moment of a moving charge; it differs from established physics only against the slow-motion form g_L = 1 with the rest inertia. The item saying general relativity's one-number premise is touched is narrowed to: no premise of general relativity is tested in this class. The result itself keeps its full strength.
4. Narrowing N3 (R585): the axes' relations are kept for every comparison that keeps the form; that the comparison keeps the form where clock rates and rulers vary is not derived on file, and it is half of general relativity's Levi-Civita premise; with the comparison by conversion through one observer's units the relations are not kept. The a2 clause is therefore carried on that premise, now labelled UNTRACED. The statements as mathematics keep their full strength.

## Files

- This report; `reviews\CHECK-HOLD-A_work\` (four scripts and their outputs).
- Scratch Lean: `LEAN\patterns_codex2\check_hold_a\` (`CheckExcThirdCentre.lean`, `CheckMirrorLift.lean`, `CheckRestAxes.lean`, `CheckOrbitalSlope.lean`, logs, `runs.txt`, `run.sh`).
- `check_words.py` on this file: 0 hits in our own sentences; 4 inside the author's quoted words (msg_694, quoted twice), reported apart by the tool. The internal spaces are not mentioned.
