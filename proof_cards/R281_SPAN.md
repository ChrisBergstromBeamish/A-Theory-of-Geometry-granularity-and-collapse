# R281 SPAN: the function card

Written by PRE-PROOF-GATE-W1, Sun Dec  6 16:54:34 PST 2026 (by `date`; the 2026 Laptop), from `reviews/MIN-CHAIN-BATCH-B.json` (verdict WRITE) and the gate `specs/PRE_PROOF_GATE.md`. One card per statement: a later run updates this file in place and says what changed. The prover and the Lean writer start FROM this card: its pseudo code goes, word for word, into the theorem's docstring above the statement, and the proof follows its steps; a step that cannot be followed is reported against the card (msg_1463).

**Updated in place by HOLD-DERIVE-G, Sun Dec 6 2026, between 20:39 and 20:55 PST (by `date` at both ends; the 2026 Laptop),** from the derivation `docs/gr-doc5-at-once/derive/DERIVE-SPAN.md` (unchecked; its independent check is next). **What changed:** the derivation owed is written (SPAN-G); the statement is widened, not narrowed: every body whose momentum in the named time is not zero (the row) and every body of three or more parts at any momentum, in every d ≥ 2 distance coordinates, on special relativity at a place and COL-OPEN (the possible outcomes hold an open part of the conserved set; named, labelled); a companion (b) carries the confined span exactly; the output is stated in the form `at_once_from_energy`'s `hspan` takes; the pseudo code has no derivation GAP left; the Mathlib lemmas are named. Checks 1, 6 and 7 move from HOLD to PASS (7: POSSIBLE).

**Updated in place by FIX-HOLD-G, Sun Dec 6 2026, from 21:43 PST (by `date`; the 2026 Laptop),** from the independent check `reviews/CHECK-HOLD-G.md` (its sections 2, 6 and 7). **What changed:** the gate line below carries the check's re-gate. The statements do not change: the check compiled (a) and (b) as the card writes them (`reviews/CHECK-HOLD-G_work/lean/R281Card.lean`, sha256 `e7e2515598319a9e14216c18af35c04b19257f9efd232807e0529a45a68686c4`, `sorry` warnings only). The derivation's corrections (d = 1 with n = 2; the common outcomes of Theorem B2; COL-OPEN new against Document 5's COL) are in `docs/gr-doc5-at-once/derive/DERIVE-SPAN.md`, section 13. Copy before the fix: `R281_SPAN.before_fix.md`.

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

1. include Mathlib and gemini `Proofs/General/AtOnce.lean` (the `hspan` form of `at_once_from_energy`), `Proofs/General/Scale.lean` (`exists_across`).
2. step: suppose the span S ≠ ⊤; call `Submodule.exists_dual_map_eq_bot_of_lt_top` (Mathlib/LinearAlgebra/Dual/Lemmas.lean:359): a nonzero functional Λ on Fin n → E vanishing on S; write Λ(z) = Σ_a ⟨λ_a, z a⟩. So F(p) = Σ_a ⟨λ_a, vel(μ a, p a)⟩ is constant on Out (and equal to F(p_b)).
3. step (analyticity; DERIVE-SPAN 4.2): F constant on the open part U ∩ shell is constant on all of the shell. In the parametrization of step 5 this is the one-variable identity theorem (call `AnalyticOnNhd.eqOn_of_preconnected_of_frequently_eq`) along s ↦ F at the outcome with parameter s. (The first Lean statement may take Out = shell, every outcome of the conserved set possible, and skip this step.)
4. step (n ≥ 3, DERIVE-SPAN 4.5): for each pair a ≠ b, construct p* in the shell with p*_a + p*_b ≠ 0 and vel(p*_a) ≠ vel(p*_b) explicitly (in the frame of zero total momentum: every other part moving with the cluster's velocity, the pair given a small momentum Q* ≠ 0 with the energy left over; then the change of readings along the total velocity); keep the others fixed; F restricted to the pair's conserved set is constant; go to step 5 with that pair.
5. step (Lemma S2, two parts, P ≠ 0, DERIVE-SPAN 4.3): define the outcome out2(V, q, u) by the change of readings along V of (q·u, −q·u); prove it lies on the shell (algebra with `Real.sqrt`: `Real.sq_sqrt`, `Real.sqrt_eq_iff_mul_self_eq`); take m with ⟨V, m⟩ = 0, m ≠ 0 (call `exists_across`, Scale.lean:954); compare u = sV̂ + √(1 − s²)m̂ and u = sV̂ − √(1 − s²)m̂: ⟨λ₁, m⟩ε₂(s) = ⟨λ₂, m⟩ε₁(s) for every s ∈ (−1, 1); affine in s: evaluate at two values, so ⟨λ₁, m⟩ = ⟨λ₂, m⟩ = 0 for every m across V.
6. step: along V̂: l₁f₁(s) + l₂f₂(s) = k on [−1, 1]; clear the denominators (e*₁ + q|V|s)(e*₂ − q|V|s) > 0 there: a polynomial of degree ≤ 2 in s vanishing on an infinite set; call `Polynomial.eq_zero_of_infinite_isRoot` (Mathlib/Algebra/Polynomial/Roots.lean:170) or evaluate at three points; the linear system in (l₁, l₂, k) has only the zero solution, because each fᵢ is a ratio of affine functions with nonzero determinant q·e*ᵢ·(C² − |V|²)/C² and the two poles, −e*₁/(q|V|) < −1 and e*₂/(q|V|) > 1, differ (DERIVE-SPAN 4.3 step 7; script (A4), (A5)); so l₁ = l₂ = k = 0.
7. step: every λ_a = 0, so Λ = 0, a contradiction; S = ⊤.

**Mathlib lemmas:** `Submodule.exists_dual_map_eq_bot_of_lt_top` (LinearAlgebra/Dual/Lemmas.lean:359); `Polynomial.eq_zero_of_infinite_isRoot` (Algebra/Polynomial/Roots.lean:170); `Real.sq_sqrt`, `Real.sqrt_pos`; inner-product algebra (`inner_add_left`, `inner_smul_left`, `real_inner_self_eq_norm_sq`); for step 3 `AnalyticOnNhd.eqOn_of_preconnected_of_frequently_eq` and the analyticity of `Real.sqrt` away from 0. Gemini: `exists_across` (Proofs/General/Scale.lean:954). No gap named in Mathlib; the size is in the algebra of the change of readings and the construction of step 4 (L).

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
