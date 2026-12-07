# R266 CLOCK-EXIST: the function card

Written by PRE-PROOF-GATE-W1, Sun Dec  6 16:54:34 PST 2026 (by `date`; the 2026 Laptop), from `reviews/MIN-CHAIN-BATCH-B.json` (verdict WRITE) and the gate `specs/PRE_PROOF_GATE.md`. One card per statement: a later run updates this file in place and says what changed. The prover and the Lean writer start FROM this card: its pseudo code goes, word for word, into the theorem's docstring above the statement, and the proof follows its steps; a step that cannot be followed is reported against the card (msg_1463).

**Updated in place by HOLD-DERIVE-G, Sun Dec 6 2026, between 20:39 and 20:55 PST (by `date` at both ends; the 2026 Laptop),** from the derivation `docs/gr-field-equations/derive/DERIVE-CLOCK-EXIST.md` (unchecked; its independent check is next). **What changed:** the derivation owed is written; the equation and its condition at infinity are named (law (P) in divergence form with f → 1); the row's class clause "f > 0 with two continuous derivatives" is shown false on every distribution whose density read jumps (CE-2 (iii)), so the statement is REWRITTEN with the regularity the mathematics gives (the class clause kept where the density read is Hölder continuous); a second, small statement (part (b)) carries the general counterexample; the pseudo code has no derivation GAP left; the Mathlib gap is named piece by piece (some pieces are now in Mathlib). Checks 1 and 6 move from HOLD to PASS; check 2 from PASS to FAIL for the row's wording (REWRITE); check 7 stays HOLD for part (a).

**Updated in place by FIX-HOLD-G, Sun Dec 6 2026, from 21:43 PST (by `date`; the 2026 Laptop),** from the independent check `reviews/CHECK-HOLD-G.md` (its sections 6 and 7). **What changed:** part (a)'s output, in the check's re-gate words and the checker's compiled Lean text ([Fix C8]: "∃! v ∈ D^{1,2}" over functions is false in Lean as written, since a change on a null set is a second v); the gate line below carries the check's re-gate. Part (b) unchanged (GO, as the card). Copy before the fix: `R266_CLOCK-EXIST.before_fix.md`.

**Gate verdict: REWRITE (the class clause) and HOLD** (part (a) BLOCKED on a Mathlib gap of size L; part (b) POSSIBLE). **Re-gate (CHECK-HOLD-G, section 7):** (a) `clock_rate_exists` **HOLD** (Mathlib gap, size L: D^{1,2} with weak gradients, truncation, De Giorgi–Nash–Moser, Harnack; as the card says), with the output **rewritten** as correction 8 (its "∃!" restated: existence of a continuous solution, uniqueness at almost every place); (b) `clock_class_needs_continuous_density` **GO** (POSSIBLE), as the card (three distance coordinates, the allowed case), compiled as a statement; the row: **REWRITE** confirmed, to card (a) as rewritten.

**HOLD, waits on:** Mathlib: the homogeneous energy space D^{1,2}(ℝⁿ) with weak derivatives, truncation, De Giorgi–Nash–Moser (local bound, Harnack); the derivation itself is written.

## Part (a): `clock_rate_exists`

- **Name:** clock_rate_exists
- **Root and file:** ROOT-G (gemini), a new general file, for example `Proofs/General/ClockExists.lean` (Document 6's class; the holder is `gr-field-equations`, NU-7).
- **Inputs (hypotheses, labelled):**
  - n ≥ 3 distance coordinates (MATH; three the allowed case; for n ≤ 2 the statement is false, CE-5)
  - K : ℝⁿ → symmetric n × n matrices, continuous, uniformly elliptic (λ|ξ|² ≤ ξᵀK(x)ξ ≤ Λ|ξ|², 0 < λ ≤ Λ), K → identity at infinity: K = √(det h)·h⁻¹ for rulers h of the class (DEFINITION, Document 6 3.2 (iii); uniform ellipticity DERIVED from the class, DERIVE-CLOCK-EXIST section 2)
  - W : ℝⁿ → ℝ, 0 ≤ W, W ∈ L¹ ∩ L^∞: W = (4πG/C²)·ρ_read·√(det h), the density read at each place (MATH; ρ_read ≥ 0 a hypothesis carried in the statement)
  - the equation: law (P) in divergence form, ∂ᵢ(Kᵢⱼ∂ⱼf) = W·f (DERIVED in Document 6 3.2 (iii) on H-P, HINT, and the law of gravity at infinite distance, OBSERVED; carried here as the statement's equation)
- **Output:** [Fix C8] For every n ≥ 3, every continuous symmetric K with λ\|ξ\|² ≤ ξᵀKξ ≤ Λ\|ξ\|², K → identity at infinity, every W ≥ 0 in L¹ ∩ L^∞: there is a continuous f with 1 − f ∈ D^{1,2}, ∫K∇f·∇φ + ∫Wfφ = 0 for every smooth φ of bounded support, 0 < f ≤ 1, f → 1 at infinity, f < 1 everywhere if W is not zero almost everywhere; and any two such solutions agree at almost every place. (Compiled as a statement: `CheckHoldG.R266.clock_rate_exists`.) The Lean text, the checker's compiled text exactly (`reviews/CHECK-HOLD-G_work/lean/R266Card.lean`, sha256 `097a13946aaf95cadddee7af4ad952a3aed9ae57129aacf04995068d428311f6`, imports `Mathlib` and `Proofs.FieldEquations.CurvatureForm`, namespace `CheckHoldG.R266`, `open MeasureTheory Filter Topology`, `open scoped ContDiff`; compiled again by FIX-HOLD-G from `LEAN\gemini` with `lake env lean`, `LEAN\gemini_scratch\fix_hold_g\R266Card.lean`, the same sha256: the two `sorry` warnings only, exit 0):

```lean
variable {n : ℕ}

local notation "Rn" n => EuclideanSpace ℝ (Fin n)

/-- `g` is a weak gradient of `v` (mathematics). -/
def HasWeakGrad (v : (Rn n) → ℝ) (g : (Rn n) → (Rn n)) : Prop :=
  LocallyIntegrable v volume ∧ LocallyIntegrable g volume ∧
  ∀ φ : (Rn n) → ℝ, ContDiff ℝ ∞ φ → HasCompactSupport φ →
    ∀ w : Rn n, ∫ x, v x * fderiv ℝ φ x w = - ∫ x, inner ℝ (g x) w * φ x

/-- Membership of the energy space D^{1,2} for n ≥ 3: in L^{2n/(n−2)} with a weak gradient in L². -/
def InD12 (v : (Rn n) → ℝ) : Prop :=
  MemLp v (ENNReal.ofReal (2 * n / (n - 2))) volume ∧
    ∃ g : (Rn n) → (Rn n), HasWeakGrad v g ∧ MemLp g 2 volume

/-- `f` is a weak solution of law (P) in divergence form, ∂ᵢ(Kᵢⱼ∂ⱼf) = W·f. -/
def WeakSol (K : (Rn n) → (Rn n) →L[ℝ] (Rn n)) (W : (Rn n) → ℝ) (f : (Rn n) → ℝ) : Prop :=
  ∃ g : (Rn n) → (Rn n), HasWeakGrad f g ∧
    ∀ φ : (Rn n) → ℝ, ContDiff ℝ ∞ φ → HasCompactSupport φ →
      (∫ x, inner ℝ (K x (g x)) (gradient φ x)) + ∫ x, W x * f x * φ x = 0

/-- Card R266 (a), `clock_rate_exists`, as the checker states it: existence of a continuous
solution with 0 < f ≤ 1, f → 1 at infinite distance, f < 1 everywhere when W is not zero almost
everywhere; uniqueness up to almost every place among the solutions with 1 − f in D^{1,2}. -/
theorem clock_rate_exists (hn : 3 ≤ n) (K : (Rn n) → (Rn n) →L[ℝ] (Rn n)) (hKc : Continuous K)
    (hKs : ∀ x, ((K x : (Rn n) →ₗ[ℝ] (Rn n))).IsSymmetric)
    (lam Lam : ℝ) (hlam : 0 < lam)
    (hell : ∀ x ξ, lam * ‖ξ‖ ^ 2 ≤ inner ℝ (K x ξ) ξ ∧ inner ℝ (K x ξ) ξ ≤ Lam * ‖ξ‖ ^ 2)
    (hKinf : Tendsto K (cocompact (Rn n)) (𝓝 (ContinuousLinearMap.id ℝ (Rn n))))
    (W : (Rn n) → ℝ) (hW0 : ∀ x, 0 ≤ W x) (hW1 : Integrable W volume) (hWinf : MemLp W ⊤ volume) :
    (∃ f : (Rn n) → ℝ, Continuous f ∧ InD12 (fun x => 1 - f x) ∧ WeakSol K W f ∧
        (∀ x, 0 < f x ∧ f x ≤ 1) ∧ Tendsto f (cocompact (Rn n)) (𝓝 1) ∧
        (¬ (W =ᵐ[volume] 0) → ∀ x, f x < 1)) ∧
      ∀ f₁ f₂ : (Rn n) → ℝ, InD12 (fun x => 1 - f₁ x) → WeakSol K W f₁ →
        InD12 (fun x => 1 - f₂ x) → WeakSol K W f₂ → f₁ =ᵐ[volume] f₂ := by
  sorry
```
- **Anchor:** A3.1, A3.2 (the axioms page; through law (T) and the conversion ρ̃ = f·ρ_read·√det h); the law of gravity at infinite distance (OBSERVED, AN-5, L5); f → 1 (DEFINITION, A's units).

### Pseudo code (numbered steps: include / call / step / GAP)

1. include Mathlib (`Analysis.InnerProductSpace.LaxMilgram`, `Analysis.FunctionalSpaces.SobolevInequality`) and the gemini root's `Proofs/General/FieldEquations.lean` (`laplacian_divergence_form`, the divergence form of law (P)).
2. GAP (Mathlib): define D^{1,2}(ℝⁿ) as the completion of C_c^∞ under ‖∇φ‖_{L²} with its gradient map into L²(ℝⁿ; ℝⁿ); its Hilbert structure.
3. step: the Sobolev inequality ‖φ‖_{L^{2n/(n−2)}} ≤ S_n‖∇φ‖_{L²} on C_c^∞ (call `MeasureTheory.eLpNorm_le_eLpNorm_fderiv_of_eq`, SobolevInequality.lean:602, with p = 2), extended to D^{1,2} by density.
4. step: a(v, φ) = ∫K∇v·∇φ + ∫Wvφ is bounded (Hölder with W ∈ L^{n/2}, step 3) and coercive (a(v, v) ≥ λ‖∇v‖², W ≥ 0); ℓ(φ) = ∫Wφ is bounded (W ∈ L^{2n/(n+2)}).
5. call `IsCoercive.continuousLinearEquivOfBilin` (LaxMilgram.lean:105) with the Riesz representative of ℓ: ∃! v with a(v, ·) = ℓ.
6. GAP (Mathlib): truncation: for v ∈ D^{1,2}, v⁻ and (v − 1)⁺ lie in D^{1,2} with ∇v⁻ = −1_{v<0}∇v, ∇(v − 1)⁺ = 1_{v>1}∇v (Stampacchia).
7. step: test with v⁻ and (v − 1)⁺: 0 ≤ v ≤ 1 (DERIVE-CLOCK-EXIST 4.2).
8. GAP (Mathlib): De Giorgi–Nash–Moser for divergence-form equations with bounded measurable uniformly elliptic coefficients and a bounded zeroth-order term: Hölder continuity; the local bound sup_{B(y,1)}|v| ≤ c(‖v‖_{L²(B(y,2))} + ‖W‖_{Lᵖ(B(y,2))}); the Harnack and weak Harnack inequalities.
9. step: f → 1 at infinity (the local bound, v ∈ L^{2n/(n−2)}, W ∈ L¹ ∩ L^∞); f > 0 everywhere (Harnack, open–closed, f → 1); f < 1 everywhere when W ≠ 0 a.e. (weak Harnack; v = 0 forces ℓ = 0) (DERIVE-CLOCK-EXIST 4.3).

**Mathlib lemmas:** found: `IsCoercive.continuousLinearEquivOfBilin` (Mathlib/Analysis/InnerProductSpace/LaxMilgram.lean:105); `MeasureTheory.eLpNorm_le_eLpNorm_fderiv_of_eq` (Mathlib/Analysis/FunctionalSpaces/SobolevInequality.lean:602, the Gagliardo–Nirenberg–Sobolev inequality for C¹ functions of compact support); `TemperedDistribution.MemSobolev`, `BesselPotentialSpace` (Mathlib/Analysis/Distribution/Sobolev.lean:152; FunctionalSpaces/BesselPotentialSpace.lean: Sobolev spaces by the Fourier transform, constant coefficients). The gap: the space D^{1,2} with weak gradients and variable-coefficient forms (step 2), truncation (step 6), De Giorgi–Nash–Moser and Harnack (step 8). Size L. It cannot be carried as one hypothesis without carrying the claim; it can be carried as three named hypotheses (a Hilbert space of functions with a gradient map; truncation; the local bound and Harnack inequality), each a theorem of mathematics, if the controller wants the physics part proved first.

**Test case (is it possible to do; how to tell that it worked):** possible once the gap is filled. Worked when the statement compiles for every n ≥ 3, K, W of the class; and negative controls hold: with W of either sign and a large negative part, positivity fails (CE-6); with n = 2 no solution tends to 1 (CE-5). Radial instances are checked numerically in `docs/gr-field-equations/derive/scripts/clock_exist_checks.py` (positive, below 1, law (T) through every sphere).

## Part (b): `clock_class_needs_continuous_density` (the general counterexample to the row's wording)

- **Name:** clock_class_needs_continuous_density
- **Root and file:** ROOT-G, beside `lapBeltrami` (`Proofs/FieldEquations/CurvatureForm.lean:511`) or in the new file of part (a).
- **Inputs (hypotheses, labelled):** an open U ⊆ ℝ³ (MATH); f with two continuous derivatives on U and f > 0 there (MATH: Document 6's class); h with one continuous derivative and positive definite on U (DEFINITION: the rulers of the class); ρ : ℝ³ → ℝ with C²·lapBeltrami h f x = 4πG·ρ x·f x at every x ∈ U (law (P) at every place, DERIVED in Document 6 on H-P); C ≠ 0, G ≠ 0.
- **Output:** ContinuousOn ρ U. (So every distribution whose density read jumps somewhere in U has no clock rate of the class on U.)
- **Anchor:** as part (a).

### Pseudo code

1. include `Proofs/FieldEquations/CurvatureForm.lean` (`lapBeltrami`, `pd3`).
2. step: y ↦ √(det h y)·(h y)⁻¹·∇f(y) has one continuous derivative on U (ContDiff of `Matrix.det`, of the matrix inverse on invertible matrices, of `Real.sqrt` on (0, ∞), and of ∇f).
3. step: so `lapBeltrami h f` is continuous on U (a sum of partial derivatives of a C¹ function, times a continuous factor).
4. step: ρ = C²·lapBeltrami h f/(4πG·f) on U, a quotient of continuous functions with f ≠ 0.

**Mathlib lemmas:** `ContDiff.continuous_fderiv`, `ContDiffOn.continuousOn`, `contDiffAt_ring_inverse` (or the matrix inverse's smoothness through `Matrix.inv` and `Ring.inverse`), `Real.contDiffAt_sqrt`, `ContinuousOn.div`. All on file in Mathlib by name; the work is the chaining of `pd3` with `fderiv`.

**Test case:** possible. Worked when it compiles; the radial instance of the script shows the jump of f'' where the density jumps.

**Chance:** part (a) BLOCKED (Mathlib gap, size L); part (b) POSSIBLE. CE-3 and CE-4 (the amount given in A's units; where the readings meet) are ONE-LINE once the kernel representation stands, as `superposition_and_point_amount` already carries it as a named hypothesis; CE-5 and CE-6 are not proposed (G7).

**SPEC card:** No SPEC card (`gr-field-equations` has only its SPEC; NU-7 is Document 6's).

## The eight checks (after the derivation)

| Check | Result | Reason |
|---|---|---|
| 1 Questions answered | PASS | The derivation is written (DERIVE-CLOCK-EXIST); law (P) is carried as the statement's equation; ρ_read ≥ 0 is a hypothesis carried in the statement; no open question of the author's is used. |
| 2 General | FAIL for the row's wording; PASS for the rewrite | The row's "f > 0 with two continuous derivatives" fails for every distribution whose density read jumps (CE-2 (iii)); the rewrite (part (a)) is for every n ≥ 3, every rulers of the class, every nonnegative bounded density of finite total. |
| 3 On the chain | PASS | Document 6 NU-7; force-gravity-overlap C5; gr-compared-our-definition 3.3 (vi), A.3. |
| 4 Not already proved | PASS | Uniqueness only on file (Document 6 3.1 (vii)); nothing gives existence. |
| 5 Anchor | PASS | A3.1, A3.2; L5 (OBSERVED, AN-5); f → 1 (DEFINITION). |
| 6 Function card | PASS | Above; part (a)'s GAPs are Mathlib's, named. |
| 7 A good chance it works | HOLD | Part (a) BLOCKED (Mathlib gap L, named piece by piece); part (b) POSSIBLE. |
| 8 Not weaker, not one objection | PASS | Not weaker: existence, uniqueness and positivity at full strength; the class clause is widened only where the row's wording is false, and kept where the density read is Hölder continuous. |
