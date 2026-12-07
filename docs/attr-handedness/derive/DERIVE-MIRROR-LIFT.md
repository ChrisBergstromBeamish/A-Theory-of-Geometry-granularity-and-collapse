**State: CHECKED AND FIXED, Sunday 6 December 2026, fixed 21:55 to 22:04 PST (by `date`; FIX-HOLD-A).** THEORY_COMMON read. Checked by CHECK-HOLD-A (`reviews\CHECK-HOLD-A.md`, section 2): ML-1 to ML-5 agree, the half-turn counterexample also proved in Lean by the checker; the step to `handed_reading` and "COVER is absent from Mathlib" agree after correction; none does not agree. Its three corrections R581-1 to R581-3 applied in its words, each marked [Fix R581-n] where it places it (R581-2, R581-3 also in the card's Gap line); no narrowing for R581 (the check's section 7), and none added. Section 10 lists each change, the places left as written and the candidates for the next check. The unreviewed laws and imports the results rest on are unchanged: P13 (a) to (c), P4 (UNTRACED); no IMPORT. Scripts after the fix: `mirror_lift_checks.py` and the check's `r581_mirror_lift_check.py` exit 0, all True, each output byte-identical to the stored one. The card's statements compiled again (`LEAN\patterns_codex2\fix_hold_a\FixR581.lean`, no `sorry`; `mirror_lift_group` on `propext`, `winding_kept` on none, the rest on the three standard axioms). The card's gate line: re-gate: GO (CHECK-HOLD-A). `GR\project\tools\check_words.py` after the fix: 0 in our own sentences, 0 in Lean names, 0 in the author's quoted words, on this file and on the card. NEXT: the gate run again on the card.

STATE as first written (HOLD-DERIVE-A), kept as the record: (Sun 6 Dec 2026, 21:06 PST by `date`; work from 20:17): DONE, first version, not yet checked (T2 owed). THEORY_COMMON read; GR_PROMPT.md read (nothing here uses conservation, a clock rate or a causal boundary). Every clause of the statement is PROVED IN SCRATCH (`LEAN\patterns_codex2\hold_derive_a\MirrorLift.lean`, `lake env lean` exit 0, no `sorry`, standard axioms), except the onto property of the cover SU(2) → SO(3), which Mathlib lacks and the statement carries as the named hypothesis `hcov`. The statement on file is CORRECTED in one clause (section 6). Checks: `scripts_mirror_lift\mirror_lift_checks.py` (sympy, exact), all True. Card: `TR\proof_cards\R581_mirror_lift.md` (updated in place). NEXT: the independent check (T2), then the gate again. No page, SPEC, register, registry or FROZEN file changed; no `lake build`.

# DERIVE-MIRROR-LIFT: a mirror's lift that commutes with the spin space's turns is a right translation; the involutive ones are ±1, keep the winding, and give S′ = (det R) R S

Row R581 (`MIRROR-LIFT`, `docs\attr-handedness\OPEN_PROOFS.json` row HAN23), claim C2 of `attr-handedness` (SPEC 3.2: "both projections in the kept winding; P13's content"). Template T1 of `specs\THEORY_STEP_BRIEFS.md`, in the form of `GR-Dec 3\specs\DERIVE-RALL_MESSAGE.md`. Written by HOLD-DERIVE-A (Claude), 6 December 2026.

**Read, with the version.** `THEORY_COMMON.md` and its read-first list; `PHYSICS_RULES.md` items 7 to 14; `GR_PROMPT.md` v0.1; `specs\PRE_PROOF_GATE.md`; T1; `docs\attr-handedness\SPEC.md` (state 6 Dec 00:08), sections 3.1 to 3.3, the cards, the premise list; the page `attr-handedness.html`, its C2 box, 3.2 and the premise table; `docs\general-batch-3\codex_draft\GeneralBatch3.lean` lines 285 to 410 (`handed_reading`); the earlier page `Attributes\Handedness\Handedness.md` (site clone; HINT until rebuilt), sections 3 (WH-P4, WH-P13 and the law list), 5 (WH-A4, WH-A13) and 10; the gate's entry for R581; the register row R581. About 0.25 MB. The first paper is not used.

---

## 0. The result in brief

For every group and then for the spin space's turns, with P13 written out as its parts (a) to (d):

- **ML-1** (every group G). A map π : G → G commutes with every left translation, π(gU) = g π(U) for all g, U, exactly when π(U) = U w for every U, with w = π(1).
- **ML-2** (every group). Such a π is an involution (π ∘ π = identity) exactly when w² = 1.
- **ML-3** (every 2 × 2 complex matrix of determinant 1, so every element of the spin space's turns). w² = 1 exactly when w = 1 or w = −1.
- **ML-4** (every group, every wave Φ : G → X, every law Φ(U t) = c(Φ(U))). The right translation by any w that commutes with t keeps the law. So the lifts with w in the right circle {diag(e^{iθ}, e^{−iθ})}, the involutive ones w = ±1 among them, keep every winding. A lift outside the circle need not: on the lowest doublet, Φ_u(U w) = conj(α) Φ_u(U) + conj(β) Φ′_u(U) with (α, β) the first column of w and Φ′_u of winding −1; the half-turn w = [[0, −1], [1, 0]] reverses the winding, and every w with αβ ≠ 0 mixes it.
- **ML-5** (every element g₀ of the turns, every ε = ±1, every lift in the right circle). A lift in the right circle acts on the doublet as a phase, u ↦ s u with |s| = 1 (s = ±1 for w = ±1). The left translation by g₀ turns the readings: bloch(g₀u) = R(g₀) bloch(u), with R(g₀)ᵢⱼ = ½ tr(σⱼ g₀† σᵢ g₀) ∈ SO(3) (det R(g₀) = (|α|² + |β|²)³ = 1). So the mirror R = ε R(g₀), lifted as u ↦ s g₀ u, gives S′ = (det R) R S for S = (Q/2) bloch(u): the hypothesis `hP13` of `handed_reading`, now derived on P13 (a) to (c) and the spin Form (P4). For every R with RᵀR = 1 this holds once g₀ with R(g₀) = (det R) R is given (`hcov`; such a g₀ exists for every R, the onto property of the cover: mathematics, not in Mathlib).
- **Then** `handed_reading` (ii) (proved in scratch, general-batch-3) gives h′ = (det R) h, and both eigenvalues ±1 of N = p̂·σ lie in the one doublet of winding 1, before and after the mirror (ML-4): both projections lie in the kept winding.

**The correction** (section 6): the statement on file says "so a lift keeps the winding" of every lift that commutes with the left rotations. That is false for the lifts outside the right circle (ML-4's half-turn). The true statement: every such lift is U ↦ U w; the involutive ones (P13 (b)) are w = ±1 and keep the winding; so do all lifts in the right circle. Nothing the claim needs is lost: P13, as written on the earlier page, describes an action of inversion on the points (an involution).

---

## 1. What the gate says is owed

`reviews\PRE-PROOF-GATE-W2.json`, row R581, check 6: "HOLD: the statement's definitions (the turn of the spin space, its lift, the winding, the readings S) wait on the derivation (state 'owed derivation'); the earlier page is a HINT until rebuilt". Check 7: "LIKELY once stated: equivariance at U = 1 is one line; S' = (det R) R S is algebra on the definitions". This derivation gives the four definitions (section 2), the statement (sections 0, 4) and its scratch Lean.

## 2. The setup in the words on file, before any calculation, and the four definitions

- SPEC 3.2: "For every R ∈ O(3), acting on p by R and on S by a lift commuting with left rotations: the lifts are exactly U ↦ Uw (from π(gU) = gπ(U)); S′ = (det R)RS, p̂′ = Rp̂, so h′ = (det R)h; both projections lie in the kept winding. Hyp: P13, the physical mirror's lift: UNTRACED."
- The register, R581: "The lifts of a turn of the spin space that commute with its left rotations are exactly U -> U w (from pi(gU) = g pi(U)), so a lift keeps the winding, and the physical mirror's lift gives S' = (det R) R S (P13)."
- The earlier page (HINT), WH-P13: "**UNTRACED** physical mirror identification. Equal-time inversion acts on fibre points, commutes with left rotations, acts on waves by pullback and transports the apparatus reference." WH-A13: "Spatial inversion commutes with every proper rotation. If the point lift respects this, π(gU) = gπ(U). Setting U = 1 gives π(g) = gπ(1), the entire class of solutions." Its section 10: "For an involution of the *points* of K, w² = 1. Diagonalizing a unitary determinant-one matrix gives only w = ±1. The winding-exchanging representative … squares to −1."
- WH-P4 (UNTRACED): "Round K = SU(2), normalized Haar measure, left physical rotations, right character k = 1, …". WH-A4: "Write z = U(1,0)ᵀ. The two lowest orthonormal profiles are √2 z̄₁, √2 z̄₂, so Φ_u(U) = √2 z†u. Left pullback gives Φ_u(g⁻¹U) = Φ_{gu}(U). … The positive-action charge is S_i = Q u†σ_i u/2."

**The four definitions the gate asks for.**
1. *The spin space's turns:* the group K = SU(2), the points of the spin space's fibre (P4). A turn by g ∈ K acts on the points by the left translation U ↦ gU (P4: "left physical rotations") and on waves by pullback, Φ ↦ Φ ∘ L_{g⁻¹}. Mathematics: each g gives R(g) ∈ SO(3), R(g)ᵢⱼ = ½ tr(σⱼ g† σᵢ g).
2. *A lift of a mirror:* a map π : K → K of the points. P13 written out: (a) π commutes with every left translation, π(gU) = gπ(U); (b) inversion acts on the points, so π ∘ π is the identity; (c) π acts on waves by pullback, Φ ↦ Φ ∘ π; (d) the apparatus reference is carried the same way. Each part is UNTRACED (the earlier page's P13).
3. *The winding:* the right character. With the right circle t_χ = diag(e^{iχ}, e^{−iχ}), a wave has winding k when Φ(U t_χ) = e^{−ikχ} Φ(U) for all U, χ. The lowest doublet Φ_u(U) = √2 z†u (z the first column of U) has k = 1; Φ′_u(U) = √2 z_⊥†u (z_⊥ the second column) has k = −1 (checked, script 2).
4. *The readings:* S = (Q/2) bloch(u), bloch(u)ᵢ = u†σᵢu (P4; DEF S-1's OPL-0177), the rotation charge of the doublet with coefficient u; the reading h = u†(p̂·σ)u = (2/Q) S·p̂ of `handed_reading`.

The mirror R ∈ O(3) acts on the centre's momentum by p ↦ R p (P7, as in `handed_reading`). Its proper part R₀ = (det R) R ∈ SO(3) acts on the fibre by the left translation by a g₀ with R(g₀) = R₀ (P4), and, if det R = −1, the inversion acts by a lift π of item 2. Nothing of the setup is changed.

## 3. Premises, laws, conservation

| Id | Statement | Label | Used in |
|---|---|---|---|
| P4 | K = SU(2), left physical rotations, the doublet Φ_u, the readings S = (Q/2) bloch(u) | UNTRACED (spin M1, A1 to A4; as SPEC 3.1 labels it) | ML-4, ML-5 |
| P13 (a) | the lift commutes with every left translation | UNTRACED | ML-1 |
| P13 (b) | inversion acts on the points: π ∘ π = identity | UNTRACED | ML-2, ML-3 |
| P13 (c) | the lift acts on waves by pullback | UNTRACED | ML-4, ML-5 |
| P13 (d) | the apparatus reference is carried the same way | UNTRACED | not used by ML-1 to ML-5 (it makes the reading relative to the apparatus the same reading) |
| P7 | the centre's momentum p, p ↦ R p | UNTRACED (as in `handed_reading`) | the step to h′ |
| COVER | for every R with RᵀR = 1 there is g₀ ∈ SU(2) with R(g₀) = (det R) R | mathematics (a theorem); not in Mathlib; carried as `hcov` | ML-5 in the form "every R" |

**Law list.** P13 (the physical mirror's lift; UNTRACED; on the law list as the earlier page has it: "Equivariant lift of physical inversion"); P4 (UNTRACED). No law is introduced. **Unreviewed laws and imports the results rest on:** P13 (a) to (c) and P4, by name; no IMPORT.

**Conservation.** None of A3.1 to A3.4 is used. The readings S are the rotation charge of the doublet as P4 defines it; no balance of angular momentum is used.

## 4. The derivation

**ML-1.** If π(gU) = gπ(U) for all g, U, then π(U) = π(U·1) = Uπ(1). Conversely, if π(U) = U w, then π(gU) = gU w = g π(U). ∎ (`mirror_lift_group`, first conjunct.)

**ML-2.** With π(U) = U w: π(π(U)) = U w². If π ∘ π is the identity, then at U = 1, w² = 1. Conversely, w² = 1 gives π(π(U)) = U. ∎ (`mirror_lift_group`, second conjunct.)

**ML-3.** Every 2 × 2 matrix obeys w² = (tr w) w − (det w) 1 (Cayley and Hamilton; script 1). With det w = 1 and w² = 1: (tr w) w = 2·1, so tr w ≠ 0 and w is a multiple of 1, w = λ 1 with λ² = det w = 1. The converse is clear. ∎ (`sq_eq_one_iff_of_det_one`, proved by the entries: b(a + d) = 0, c(a + d) = 0, and a + d = 0 would give 2 = 0.) On the spin space the involutive lifts are therefore U ↦ U and U ↦ −U.

**ML-4.** If w t = t w, then Φ(U t w) = Φ((U w) t) = c(Φ(U w)). ∎ (`winding_kept`.) The right circle is commutative, so every w in it keeps every winding; w = ±1 are in it. On the doublet the converse holds too: the first column of U w is α z + β z_⊥, so Φ_u(U w) = conj(α) Φ_u(U) + conj(β) Φ′_u(U) (script 2); Φ′_u has winding −1; so the lift keeps the doublet's winding for every u exactly when β = 0, which for w ∈ SU(2) is w in the right circle. The half-turn w = [[0, −1], [1, 0]] (α = 0) sends winding 1 to winding −1 (script 2); every w with αβ ≠ 0 gives a wave of mixed winding. This is the earlier page's own calculation ("If a = 0, the lift exchanges the two windings. … If ab ≠ 0, the result has mixed winding"), rebuilt.

A lift in the right circle, w = diag(e^{iθ}, e^{−iθ}), acts on the doublet as a phase: Φ_u(U w) = Φ_{e^{−iθ}u}(U). So w = 1 gives u ↦ u, w = −1 gives u ↦ −u (script 2).

**ML-5.** (i) The turn by g₀ acts on the doublet by u ↦ g₀u: Φ_u(g₀⁻¹U) = Φ_{g₀u}(U) (P4; script 3). (ii) bloch(g u) = R(g) bloch(u) for every u and every g = [[α, −conj β], [β, conj α]], with R(g) as written out in `rot` (a polynomial identity; it needs no normalization; `bloch_su2`; script 4), and det R(g) = (|α|² + |β|²)³ (`rot_det`), R(g) R(g)ᵀ = (|α|² + |β|²)² 1 (script 4); on SU(2) R(g) ∈ SO(3). The turn about the third axis by g = diag(e^{−iθ/2}, e^{iθ/2}) gives the rotation by θ about that axis (script 4). (iii) A phase leaves the readings: bloch(s u) = bloch(u) for |s| = 1 (`bloch_phase`). (iv) So for R = ε R(g₀), ε = ±1, and the lift u ↦ s g₀ u: S′ = (Q/2) bloch(s g₀ u) = R(g₀) S, and (det R) R S = ε³ ε R(g₀) S = R(g₀) S. So S′ = (det R) R S. ∎ (`mirror_reading`.) With COVER as the hypothesis `hcov` (R(g₀) = (det R) R): for every R with RᵀR = 1, ε := det R = ±1 and R = ε R(g₀); so S′ = (det R) R S (`mirror_reading_O3`).

**The step to the claim.** `handed_reading` (ii) takes `hP13 : S′ = R.det • (R *ᵥ S)` as a hypothesis and gives h′ = (det R) h; ML-5 derives that hypothesis on P13 (a) to (c), P4 and COVER. Both eigenvalues ±1 of N lie in the doublet (`handed_reading` (i)); the doublet keeps winding 1 under every lift in the right circle (ML-4) and under the turn by g₀ (a left translation commutes with every right translation), so both projections lie in the kept winding after the mirror. [Fix R581-1]

**The readings under every lift (a further result; no card).** For every w ∈ K, right translation by w commutes with every left translation and keeps the Haar inner product (the Haar measure of the compact group K is invariant on both sides). So the expectation of each left generator, read on any wave, is the same on Φ and on Φ ∘ R_w: under every lift of ML-1, the rotation charge read as the expectation of the left generators is unchanged by the inversion's part. This is the earlier page's sentence ("Every right translation commutes with the left generators and preserves the Haar inner product. The carried S therefore has unchanged components under inversion."), rebuilt as mathematics. For a lift outside the right circle the wave leaves the doublet (ML-4), so the formula S = (Q/2) bloch(u) no longer reads it; the generator form does. No claim needs this beyond ML-5 (G7); no card.

**Scratch Lean** (`MirrorLift.lean`, sha256 `d592f2fce8f1e34454db332887e4516d1ced8a4392f0bb139d85335dd8b76434`; compiled 20:58:36 PST, exit 0, no `sorry`). `#print axioms`: `mirror_lift_group` [propext]; `winding_kept` none; `sq_eq_one_iff_of_det_one`, `bloch_su2`, `rot_det`, `bloch_phase`, `mirror_reading`, `mirror_reading_O3` [propext, Classical.choice, Quot.sound].

## 5. The checks (not load bearing)

`scripts_mirror_lift\mirror_lift_checks.py`, output beside it, sympy, exact: (1) Cayley and Hamilton for every 2 × 2 matrix; the solutions of w² = 1, det w = 1 are exactly ±1. (2) Φ_u(U w) = conj(α) Φ_u + conj(β) Φ′_u for every U, w, u; the right characters e^{−iχ} and e^{+iχ}; a w in the right circle keeps the winding; the half-turn reverses it; w = ±1 give Φ_{±u}. (3) Φ_u(g^H U) = Φ_{g u}(U). (4) R(g) real; bloch(g u) = R(g) bloch(u); R Rᵀ = N² 1; det R = N³; the turn about the third axis; bloch(−u) = bloch(u). (5) (Q/2) bloch(w g₀ u) = ε³ (ε R(g₀)) S identically, hence S′ = (det R) R S on SU(2). (6) h′ = (det R) h on the same data. All True.

## 6. What changes in the statement on file (a correction, not a weakening)

| Place | On file | True form |
|---|---|---|
| register R581; `OPEN_PROOFS.json` HAN23 | "… are exactly U -> U w (from pi(gU) = g pi(U)), so a lift keeps the winding, and the physical mirror's lift gives S' = (det R) R S (P13)" | "… are exactly U ↦ U w (every group); the involutive ones (P13 (b)) are w = ±1, and every lift with w in the right circle (the involutive ones among them) keeps every winding and acts on the doublet by a phase; on such a lift the physical mirror (P13) gives S′ = (det R) R S" |
| SPEC 3.2; the page's 3.2 sentence "so a lift keeps the winding and both projections lie in the kept winding" | the same words | "so an involutive lift (w = ±1) keeps the winding, and both projections lie in the kept winding" |
| the card's step 3 (gate) | "U -> U w is homotopic to the identity within the lifts: the winding is kept (as the derivation defines the winding)" | removed: every U ↦ U w is homotopic to the identity (SU(2) is connected), the half-turn included, and the half-turn reverses the winding as the documents define it (the right character); the homotopy does not carry the claim. The step is ML-2 to ML-4 |

Why this is a correction (PHYSICS_RULES.md item 9): the universal clause is false (ML-4's half-turn; script 2); the true clause carries what the claim uses, because P13 as written on the earlier page makes inversion act on the points, an involution (P13 (b)). If P13 (b) were dropped, which lift the mirror is would be open between the right circle (winding kept) and the rest (winding reversed or mixed): that is P13's content, UNTRACED, and is stated as such in section 7.

## 7. Where the derivation stops (not yet understood)

- **Which lift the physical mirror is.** ML-1 to ML-5 classify the lifts and their readings; that the physical mirror acts on the points at all, commutes with the turns, and is an involution there (P13 (a) to (c)) is the earlier page's identification, UNTRACED. Its own words: "Distinguishing a physical mirror lift requires an independent internal reference or a construction that predicts its response." Not yet understood; nothing is offered to close it.
- **COVER in Lean.** That every R with RᵀR = 1 has g₀ ∈ SU(2) with R(g₀) = (det R) R is mathematics (true); Mathlib holds no cover of SO(3) by SU(2) (the gap R575 names for the larger group); Mathlib does hold the generation of every orthogonal map by reflections (`LinearIsometryEquiv.reflections_generate_dim`), from which COVER follows (R581-2) [Fix R581-3]. The statement carries it as `hcov`; to prove it: Mathlib's `LinearIsometryEquiv.reflections_generate_dim` writes R as a product of k ≤ 3 reflections; (det R) R = (−1)^k R is the product of the k half-turns R(i nₘ·σ) = 2nₘnₘᵀ − 1, and R is multiplicative, so g₀ = Πₘ i nₘ·σ ∈ SU(2) (checked exactly, CHECK-HOLD-A 2.4); the bridge from RᵀR = 1 to a linear isometry of `EuclideanSpace ℝ (Fin 3)` is the remaining step; size S to M [Fix R581-2].

Searched before writing these items: `catalog_search.py` "a map of the spin space commuting with every left rotation is a right translation" (nearest MSG:662; `SpaceSpin.greatCircle_eq_right_translation`, a statement on great circles, not this; DERIVE-ISPEED premise), "an involutive lift of spatial inversion to SU(2) is plus or minus the identity and keeps the winding" (nearest MSG:662; `DeltaSpin.winding_one`, `quintic_winding_one`: windings of other constructions, not this), "the mirror lift of the rotation charge S goes to det R times R S" (nearest SPEC 3.2; MSG:926; `GeneralBatch3.handed_reading`, which takes it as hypothesis); `--kind lean_theorem` "right translation equivariant map of a group commuting with left multiplication": none carries ML-1.

## 8. Exactly where this goes against established physics

- **The premise of established physics, as a premise.** Parity acts on a spin-½ state by a phase times the identity (intrinsic parity), with the spin an axial vector (IMPORT; comparison only).
- **What the mathematics shows.** On P13 (a) to (c) the lift is ±1, a sign on the doublet (ML-3, ML-4), and the readings transform as S′ = (det R) R S, an axial vector (ML-5). The lifts with w² = −1 in the right circle act by the phases ∓i; the ones outside the circle reverse or mix the winding and are excluded by P13 (b), not by rotation. Bridge: where both apply they agree (a phase; S axial); agreement is no result.
- **The observation that could decide** which lift the physical mirror is: none named yet; the earlier page's words on file ("an independent internal reference or a construction that predicts its response").
- **General relativity (PHYSICS_RULES.md item 8).** No premise of general relativity is touched; the step by which general relativity merges the frames' values into one boundary is not tested here.

## 9. The Lean obligation and the gate lines

The card: `TR\proof_cards\R581_mirror_lift.md` (updated in place): `mirror_lift` as the conjunction of ML-1 to ML-5, every clause PROVED IN SCRATCH, COVER carried as `hcov`. Chance: **LIKELY** (proved in scratch; placement needs the writer's build and one review). Mathlib: `Matrix.det_fin_two`, `Matrix.det_fin_three`, `Matrix.det_smul`, `Matrix.smul_mulVec`, `Matrix.mulVec_smul`, `mul_self_eq_one_iff`, `Complex.normSq_eq_conj_mul_self`, `Complex.normSq_mul`; the gap: COVER (carried).

| Gate | `mirror_lift` |
|---|---|
| G1 claim | attr-handedness C2 ("both projections in the kept winding; P13's content"); it discharges `handed_reading`'s hypothesis `hP13` |
| G2 not already proved | none on file (section 7's searches); `handed_reading` takes the conclusion as hypothesis |
| G3 general | ML-1, ML-2, ML-4: every group; ML-3: every 2 × 2 complex matrix of determinant 1; ML-5: every element of the turns, every ε, every phase, every u, Q, every R with RᵀR = 1 given `hcov`; the 2 and 3 of the doublet and of the three distance coordinates are the spin Form's (P4) and the allowed specific case of three distance coordinates |
| G4 no special place | no place enters |
| G5 not one objection | the general classification of the lifts |
| G6 not weaker | it shows everything the register's statement shows where that statement is true, and corrects the clause that is false (section 6) |
| G7 needed | C2 rests on `hP13`; without ML-5 it is a hypothesis only |
| G8 reported | new proofs N = 1 (the conjunction ML-1 to ML-5, general), S = 0, W = 0, T = 0 |
| G9 physics proof | one, beside `mirror_lift`, when it is placed (T6) |
| G10 reviewed | the checker's brief carries G1 to G9 |

## For the author

1. The clause "so a lift keeps the winding" (register, SPEC 3.2, the page's 3.2) is true for the involutive lifts and for all lifts in the right circle, and false for the others (the half-turn reverses the winding). Corrected to the true clause; P13 as the earlier page writes it makes the lift an involution, so the claim keeps its full strength. Listed for you.

## 10. Corrections applied

FIX-HOLD-A, Sunday 6 December 2026, from 21:55 PST (by `date`). Source: `TR\reviews\CHECK-HOLD-A.md`, its corrections R581-1 to R581-3 (its section 6) and its re-gate (its section 9). The check finds no statement that does not agree: ML-1 to ML-5 AGREE (the half-turn counterexample also proved in Lean by the checker); the step to `handed_reading` and "COVER is absent from Mathlib" AGREE AFTER CORRECTION. Each change stands where the check places it, in the check's words, marked [Fix R581-n]. Copies before the fix, beside each file: `DERIVE-MIRROR-LIFT.before_fix.md` (sha256 `78469342…c5da`), `TR\proof_cards\R581_mirror_lift.before_fix.md` (`5e81227a…7659`); the hashes after the fix are in `TR\reviews\FIX-HOLD-A_HANDBACK.md`.

- **[Fix R581-1]** §4, "The step to the claim", last sentence: replaced by the check's new words (the turn by g₀ added beside the lift; completeness).
- **[Fix R581-2]** §7, "COVER in Lean": "to prove it: an explicit g₀ from R (the four cases of the largest diagonal entry), size M" replaced by the check's route through `LinearIsometryEquiv.reflections_generate_dim`. The card's Gap line: the same words ("to prove it: an explicit g₀ from R by the four cases of the largest diagonal entry, size M") replaced by the same route.
- **[Fix R581-3]** §7, "COVER in Lean": "Mathlib holds no cover of SO(3) by SU(2)" stays; the check's clause is added after it (after its parenthesis "(the gap R575 names for the larger group)", which belongs to it). The card's Gap line: the same clause added after "Mathlib holds no cover of SO(3) by SU(2)", inside the parenthesis that holds it.
- **The card** (`TR\proof_cards\R581_mirror_lift.md`): R581-2 and R581-3 in the Gap line; its gate line marked "re-gate: GO (CHECK-HOLD-A)"; a line "Changes (FIX-HOLD-A)" added. Its statements are unchanged.

**Physics item 9, in so many words.** Nothing is narrowed in this file: the check lists no narrowing for R581 (its section 7 lists N1 to N3, none for R581), and none is added here. R581-1 completes the step to the claim (the winding survives the turn by g₀ too); R581-2 and R581-3 make the named gap smaller (a route through a theorem on file, G2). The premise of general relativity a narrower wording would assume: none (no premise of general relativity is touched).

**Left as written** (a sentence that states a corrected result at a place the check does not name; listed, not changed):
- R581-1: §0, the item "Then" ("both eigenvalues ±1 of N = p̂·σ lie in the one doublet of winding 1, before and after the mirror (ML-4)"), and the card's pseudo code step 6 ("whose winding every lift in the right circle keeps (ML-4)"): each cites the lift and not the turn by g₀.
- R581-2: the hand-back of HOLD-DERIVE-A, "For Codex" item 2 ("an explicit g₀ by the four cases of the largest diagonal entry"); not a file of this fix.
- R581-3: §0 ML-5 ("the onto property of the cover: mathematics, not in Mathlib") and §3's row COVER ("not in Mathlib") stay true (absent as a theorem, the check, 2.4); not listed as wrong.
- Out of date, not named: the state line as first written ("not yet checked (T2 owed)") is kept below the new state line as the record.

**Candidates for the next check** (none applied):
1. From R581-1: §0's item "Then" and the card's pseudo code step 6.
2. From the check's 2.3: §6 cites the half-turn's reversal of the winding by script 2 only; the checker's Lean (`half_turn_reverses`, with `half_turn_lift`, `doublet_right`, `doublet'_right`, `half_turn_sq_det`; compiled again here) now carries it. Not a correction of the check.

**Not corrections, not carried in:** the check's 2.6 objections; its Lean of the half-turn counterexample (scratch, not proposed as a card: the check, section 9).

**The scripts, re-run** (byte-identical copies run in `TR\reviews\FIX-HOLD-A_work\`; outputs and `runs.txt` there). `python -I -B -X utf8 mirror_lift_checks.py` (21:59:19 to 21:59:20 PST): exit 0, all True, output byte-identical to the stored `scripts_mirror_lift\mirror_lift_checks_output.txt` (sha256 `55d03389…a3b6`). The check's `r581_mirror_lift_check.py` (22:00:38 to 22:00:41 PST): exit 0, output byte-identical to the check's `r581_mirror_lift_check_output.txt` (`321688e7…8130`), the reflection route for k = 1, 2, 3 True among its lines.

**Lean compiled again** (21:57:54 to 21:58:02 PST, by `date`): `LEAN\patterns_codex2\fix_hold_a\FixR581.lean`, the checker's `CheckMirrorLift.lean` with only the namespace and one header line changed, `lake env lean` from `LEAN\patterns`: exit 0, no `sorry`, no warning; the card's eight theorems as the card prints them: `mirror_lift_group` on `propext`; `winding_kept` on no axiom; `sq_eq_one_iff_of_det_one`, `bloch_su2`, `rot_det`, `bloch_phase`, `mirror_reading`, `mirror_reading_O3` on `propext`, `Classical.choice`, `Quot.sound`; the checker's `half_turn_reverses` on the same three; `LinearIsometryEquiv.reflections_generate_dim` and `reflections_generate` found by `#check` (output `FixR581_compile_output.txt` beside it).

**`GR\project\tools\check_words.py` after the fixes:** see the state line.
