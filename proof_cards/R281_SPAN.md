# R281 SPAN: the function card

Written by PRE-PROOF-GATE-W1, Sun Dec  6 16:54:34 PST 2026 (by `date`; the 2026 Laptop), from `reviews/MIN-CHAIN-BATCH-B.json` (verdict WRITE) and the gate `specs/PRE_PROOF_GATE.md`. One card per statement: a later run updates this file in place and says what changed. The prover and the Lean writer start FROM this card: its pseudo code goes, word for word, into the theorem's docstring above the statement, and the proof follows its steps; a step that cannot be followed is reported against the card (msg_1463).

**Updated in place by HOLD-DERIVE-G, Sun Dec 6 2026, between 20:39 and 20:55 PST (by `date` at both ends; the 2026 Laptop),** from the derivation `docs/gr-doc5-at-once/derive/DERIVE-SPAN.md` (unchecked; its independent check is next). **What changed:** the derivation owed is written (SPAN-G); the statement is widened, not narrowed: every body whose momentum in the named time is not zero (the row) and every body of three or more parts at any momentum, in every d ≥ 2 distance coordinates, on special relativity at a place and COL-OPEN (the possible outcomes hold an open part of the conserved set; named, labelled); a companion (b) carries the confined span exactly; the output is stated in the form `at_once_from_energy`'s `hspan` takes; the pseudo code has no derivation GAP left; the Mathlib lemmas are named. Checks 1, 6 and 7 move from HOLD to PASS (7: POSSIBLE).

**Updated in place by FIX-HOLD-G, Sun Dec 6 2026, from 21:43 PST (by `date`; the 2026 Laptop),** from the independent check `reviews/CHECK-HOLD-G.md` (its sections 2, 6 and 7). **What changed:** the gate line below carries the check's re-gate. The statements do not change: the check compiled (a) and (b) as the card writes them (`reviews/CHECK-HOLD-G_work/lean/R281Card.lean`, sha256 `e7e2515598319a9e14216c18af35c04b19257f9efd232807e0529a45a68686c4`, `sorry` warnings only). The derivation's corrections (d = 1 with n = 2; the common outcomes of Theorem B2; COL-OPEN new against Document 5's COL) are in `docs/gr-doc5-at-once/derive/DERIVE-SPAN.md`, section 13. Copy before the fix: `R281_SPAN.before_fix.md`.

**Change, round 7 (REV-LEAN-7G R7G-07; applied by the project manager):** part (a)'s steps 1 and 3 to 6 and its Mathlib lemmas line now say what the proof of `span_every_direction` (`Proofs/General/Span.lean`, LEAN-WRITER-7G) does: no `AtOnce.lean` include; the identity along circles in polynomial form in place of analyticity; a good pair found inside the open part (`exists_good_pair`) in place of the construction of p*; the change of readings `fwd` and the comparisons at σ = 0 and σ = 3/5; the polynomial in τ read at its two poles in place of the linear system. The inputs, the output and part (b) do not change; the proof uses neither `Out ⊆ shell` nor `p_b ∈ shell` (REV-LEAN-7G note N7G-2). The theorem's docstring takes the new steps word for word (REV-LEAN-7G R7G-08).

**Gate verdict: GO** (POSSIBLE). **Re-gate (CHECK-HOLD-G, section 7):** (a) `span_every_direction` **GO** (POSSIBLE), as the card; compiled as a statement. (b) `span_confined_two_parts` **GO** (LIKELY), d ≥ 2 as the card has it; compiled as a statement.

## (a) `span_every_direction`

- **Name:** span_every_direction
- **Root and file:** ROOT-G (gemini), a new general file beside `Proofs/General/AtOnce.lean`, for example `Proofs/General/Span.lean` (Document 5's Corollary A1; holder `gr-doc5-at-once`, NU-5, P10).
- **Inputs (hypotheses, labelled):**
  - E a finite-dimensional real inner-product space with 2 ≤ finrank ℝ E (MATH; three distance coordinates the allowed case; d = 1 is SPAN-G (c), not this statement)
  - n parts, C > 0, μ : Fin n → ℝ with 0 < μ a (MATH)
  - the own energy ε(μ, p) = √(C²‖p‖² + μ²C⁴) and the velocity vel(μ, p) = (C²/ε(μ, p))·p (special relativity at a place, SA-5, IMPORT reduced to its anchors)
  - shell C μ P Etot = {p : Fin n → E | Σ_a p a = P ∧ Σ_a ε(μ a, p a) = Etot}: the change keeps the momentum and the amount of energy of the parts (DERIVED from A3.4 and A3.1 with D7 of Document 5: registry 2.1, H1 with HOLD-E, NL)
  - Etot > √(C²‖P‖² + (Σ_a μ a)²C⁴): a change is possible at all (MATH)
  - Out ⊆ shell, and ∃ U open with (U ∩ shell).Nonempty ∧ U ∩ shell ⊆ Out (COL-OPEN: HYPOTHESIS on the options Granularity provides; how the collapse draws among them is out of scope, registry 2.1)
  - p_b ∈ shell: the state just before the change (DEFINITION)
  - 3 ≤ n ∨ P ≠ 0 (MATH; the row's case is P ≠ 0)
- **Output:** ∀ z : Fin n → E, z ∈ Submodule.span ℝ ((fun p => vel μ p − vel μ p_b) '' Out). (With `Pi.single`-extension to the global index of parts, this is `at_once_from_energy`'s `hspan` for the body's parts K.)
- **Anchor:** A3.1, A3.4 (the axioms page); SA-5 (IMPORT reduced, the axioms page); registry 2.1 (the collapse obeys conservation).

### Pseudo code (numbered steps: include / call / step / GAP)

1. include Mathlib and gemini `Proofs/General/Scale.lean` (`exists_across`). `Proofs/General/AtOnce.lean` is not included: neither the statement nor the proof uses it; the conclusion is the span over the body's own parts, and placed at the body's parts K of the global index of parts, zero elsewhere, it is `at_once_from_energy`'s `hspan`.
2. step: suppose the span S ≠ ⊤; call `Submodule.exists_dual_map_eq_bot_of_lt_top` (Mathlib/LinearAlgebra/Dual/Lemmas.lean:359): a nonzero functional Λ on Fin n → E vanishing on S; write Λ(z) = Σ_a ⟨λ_a, z a⟩. So F(p) = Σ_a ⟨λ_a, vel(μ a, p a)⟩ is constant on Out (and equal to F(p_b)).
3. step (the identity along circles: DERIVE-SPAN 4.2 in polynomial form, with no analyticity and no connectedness of the shell): take p0 in the open part U ∩ shell and δ > 0 with the ball of radius δ about p0 inside U; F takes one value on the conserved set within δ/2 of every point p1 within δ/2 of p0. At p1, for a pair a ≠ b with the others kept, the pair's outcomes are the change of readings of (z, −z) with z on a sphere of radius ‖z0‖ (step 5); F there, cleared of its denominators, is R(z), and (1 + t²)²·R(circ zb w t) is a polynomial in t along every circle `circ zb w` of the sphere; R vanishes near z0, so along every circle through z0 at infinitely many parameters, so at every point of the sphere (call `Polynomial.eq_zero_of_infinite_isRoot`; `circle_ext`, and `sphere_ext` for −z0).
4. step (a good pair inside the open part, `exists_good_pair`, in place of DERIVE-SPAN 4.5's dimension argument): with 3 ≤ n or P ≠ 0, within δ/2 of p0 there is p1 in the shell with two parts a ≠ b of different velocities and p1 a + p1 b ≠ 0 (above the least energy not every part moves with one velocity, `exists_vel_ne`; if that pair's momentum is zero, a third part exists, since n = 2 would give P = 0, and one of three turns of the pair on its sphere gives a and the third part both conditions); keep the others fixed; F restricted to the pair's conserved set is constant (`pair_hconst`); step 5 gives λ_a = λ_b = 0; every other part c moves with a velocity different from a's or from b's, and with that part d, step 5 (p1 c + p1 d ≠ 0) or the pair of zero momentum (p1 c + p1 d = 0: ε_d·λ_c = ε_c·λ_d, `pair_zero`, DERIVE-SPAN 4.4) gives λ_c = 0.
5. step (Lemma S2, two parts of momentum Q ≠ 0, DERIVE-SPAN 4.3, `pair_moving`): out2 is `fwd C e es Q z s` = z + (C²⟨Q, z⟩/(es(e + es)) + s/es)·Q, the change of readings from the reading in which the pair's momentum is zero, written without V̂ (so it holds at Q = 0 too), with e the pair's own energy and es = √(e² − C²‖Q‖²); the base state's parameters z0, s1, s2 come from the inverse change (`inv_boost`); prove it keeps each part's rest amount and lies on the pair's conserved set (`fwd_eps`; algebra with `Real.sqrt`: `Real.sq_sqrt`); take m with ⟨Q, m⟩ = 0, ‖m‖ = 1 (call `exists_across`, Scale.lean:954, through `exists_across_norm`); compare z = ‖z0‖(σQ̂ + r·m) and z = ‖z0‖(σQ̂ − r·m), with σ² + r² = 1 and r ≠ 0: ⟨λ₁, m⟩(e·s2 − C²‖z0‖σ‖Q‖) = ⟨λ₂, m⟩(e·s1 + C²‖z0‖σ‖Q‖); evaluate at σ = 0 and σ = 3/5 (the points (0, 1) and (3/5, 4/5) of the circle): ⟨λ₁, m⟩ = ⟨λ₂, m⟩ = 0 for every m across Q.
6. step: along Q̂: by step 5, ⟨λ_a, x⟩ = (⟨Q, x⟩/‖Q‖²)·⟨λ_a, Q⟩; the cleared value at the outcome with τ = ⟨Q, z⟩ is a polynomial of degree ≤ 2 in τ vanishing on [−‖z0‖‖Q‖, ‖z0‖‖Q‖]; call `Polynomial.eq_zero_of_infinite_isRoot` (Mathlib/Algebra/Polynomial/Roots.lean:170): it vanishes for every τ; read it at its two poles, τ = −e·s1/C² and τ = e·s2/C² (where one factor of the cleared denominator vanishes): ⟨λ₁, Q⟩ = ⟨λ₂, Q⟩ = 0, so λ₁ = λ₂ = 0 (in place of the linear system in (l₁, l₂, k); DERIVE-SPAN 4.3 step 7's distinct poles).
7. step: every λ_a = 0, so Λ = 0, a contradiction; S = ⊤.

**Mathlib lemmas:** `Submodule.exists_dual_map_eq_bot_of_lt_top` (LinearAlgebra/Dual/Lemmas.lean:359); `Polynomial.eq_zero_of_infinite_isRoot` (Algebra/Polynomial/Roots.lean:170); `Real.sq_sqrt`, `Real.sqrt_pos`; inner-product algebra (`inner_add_left`, `inner_smul_left`, `real_inner_self_eq_norm_sq`); for steps 3 and 6 `Polynomial.eq_zero_of_infinite_isRoot` (round 7: no analyticity is used). Gemini: `exists_across` (Proofs/General/Scale.lean:954). No gap named in Mathlib; the size is in the algebra of the change of readings and the good pair of step 4 (L).

**Test case (is it possible to do; how to tell that it worked):** possible. Worked when it compiles and supplies `hspan` to `at_once_from_energy` for a body of the class; the exact and 50-digit checks are `docs/gr-doc5-at-once/derive/scripts_span/span_checks.py` ((A1) to (A6) exact; (B) ranks for d = 2 to 4, n = 2 to 4, all as predicted; (C) an open patch alone gives the full span). Negative control: for n = 2 and P = 0 the span is exactly the confined subspace (part (b)).

## (b) `span_confined_two_parts`

- **Inputs:** as (a) with n = 2 and P = 0 (Out ⊆ shell with COL-OPEN for d ≥ 2).
- **Output:** the parts' energies take one value e₁, e₂ on the shell, and Submodule.span ℝ ((fun p => vel μ p − vel μ p_b) '' Out) = {z | e₁ • z 0 + e₂ • z 1 = 0}.
- **Pseudo code:** 1 on the shell with P = 0, p 1 = −p 0 and ‖p 0‖ = q fixed, so ε₁ = e₁, ε₂ = e₂ (algebra); 2 e₁·vel₁ + e₂·vel₂ = C²(p 0 + p 1) = 0, so the span lies in the subspace; 3 the differences (C²q/e₁)(u − u′) for unit u, u′ (with the matching second component) span it (d ≥ 2: the unit sphere spans E).
- **Chance:** LIKELY (short algebra).

**SPEC card:** `force-carrying-excitation` SPEC names Corollary A1's full span; `gr-doc5-at-once` NU-5, P10 (H4). No SPEC card; this card is the first.

## The eight checks (after the derivation)

| Check | Result | Reason |
|---|---|---|
| 1 Questions answered | PASS | The derivation is written (DERIVE-SPAN). Its premises: SA-5 (IMPORT reduced, the axioms page), A3.1 and A3.4 with D7, and COL-OPEN carried as a hypothesis in the statement; no open question of the author's. |
| 2 General | PASS | Every d ≥ 2, every n ≥ 2, every rest amounts, every P, every Etot above the least value, every outcome set holding an open part of the shell; the thresholds are the mathematics' (SPAN-G (b), (c)). |
| 3 On the chain | PASS | force-carrying-excitation 3.3 (i); gr-doc5-at-once NU-5, P10; Document 5's Corollary A1, Theorem B2, Theorem C. |
| 4 Not already proved | PASS | `at_once_from_energy` takes the span as a hypothesis; CHECK-ATONCE k2 holds instances only. |
| 5 Anchor | PASS | A3.1, A3.4; SA-5; registry 2.1. |
| 6 Function card | PASS | Above, with no derivation GAP. |
| 7 A good chance it works | PASS | (a) POSSIBLE (elementary, size L); (b) LIKELY. |
| 8 Not weaker, not one objection | PASS | Stronger than the row: adds every body of three or more parts at zero momentum and the exact confined case. |
