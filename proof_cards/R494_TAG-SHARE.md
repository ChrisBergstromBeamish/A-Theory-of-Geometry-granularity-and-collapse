# R494 TAG-SHARE: the function card

Written by PRE-PROOF-GATE-W1, Sun Dec  6 16:54:34 PST 2026 (by `date`; the 2026 Laptop), from `reviews/MIN-CHAIN-BATCH-B.json` (verdict WRITE) and the gate `specs/PRE_PROOF_GATE.md`. One card per statement: a later run updates this file in place and says what changed. The prover and the Lean writer start FROM this card: its pseudo code goes, word for word, into the theorem's docstring above the statement, and the proof follows its steps; a step that cannot be followed is reported against the card (msg_1463).

**Gate verdict: GO** (LIKELY). Adds the hypothesis Ω ≠ 0 (without it the 'only if' direction fails).

- **Name:** tag_share_general (space-flavour SPEC f1)
- **Root and file:** ROOT-L; Patterns/Analysis/Flavour.lean
- **Inputs (hypotheses, labelled):**
  - Ω real with Ω ≠ 0 (MATH; on the Form Ω_F = πv_F/L_F > 0; needed, since at Ω = 0 every sum is constant)
  - S : Finset ℕ of positive lines; s b : ℕ → ℂ (MATH)
- **Output:** (1) portIntensity Ω S s b τ = Σ_(m∈S) Σ_(n∈S) conj(b m)·s m·b n·conj(s n)·e^(−i(m−n)Ωτ) (the sum is real); (2) (∀ τ, portIntensity Ω S s b τ = portIntensity Ω S s b 0) ↔ ∀ k ≥ 1, Σ over m, n ∈ S with n − m = k of conj(b m)·s m·b n·conj(s n) = 0
- **Anchor:** Mathematics; K_F (A2, registry 1.3); FL2 (OBSERVED) at the use.

## Pseudo code (numbered steps: include / call / step / GAP)

1. include Patterns/Analysis/Flavour.lean (portAmplitude:210, portIntensity:214).
2. (1): normSq z = z·conj z (Complex.mul_conj), Finset.sum_mul_sum, map_sum, and the exponential algebra.
3. (2) ⟸: group the double sum by the gap n − m = k ∈ ℤ: the k = 0 terms are constant; for k ≠ 0 the coefficient of e^(ikΩτ) is the gap sum (k > 0) or its conjugate (k < 0); all vanish.
4. (2) ⟹: the function τ ↦ Σ_(|k|≤K) c_k e^(ikΩτ) is constant; multiply by e^(−ikΩτ) and integrate over one period 2π/|Ω|: call integral_exp_mul_complex (Mathlib, Analysis/SpecialFunctions/Integrals/Basic.lean:242), the integral of e^(ijΩτ) over a period is 0 for j ≠ 0; so c_k = 0 for k ≠ 0.
5. instances: two_line_fringe (Patterns/Analysis/Flavour.lean:252, SPECIFIC) at S = {1, 1 + d}; single_line_constant (Patterns/Analysis/Flavour.lean:278) the one-line case.

**Mathlib lemmas:** Found: integral_exp_mul_complex, Finset.sum_mul_sum, Complex.mul_conj. Gap: none.

**Test case (is it possible to do; how to tell that it worked):** S = {1, 1 + d} with the balanced rows returns sin²(dΩτ/2) (two_line_fringe), not constant; its gap sum at k = d is (½)·(−½) = −¼ ≠ 0 (balanced_products).

**SPEC card:** space-flavour SPEC f1 cited; checked: agrees (both directions); this card adds Ω ≠ 0.

## The eight checks

| Check | Result | Reason |
|---|---|---|
| 1 Questions answered | PASS | MX-P03/P04 (UNTRACED: the squared comparison read as event numbers) are premises of the use, not of this algebra. |
| 2 General | PASS | Every finite line set and every rows; Ω ≠ 0 added (the Form's Ω_F > 0). |
| 3 On the chain | PASS | space-flavour 2.7, 3.4; attr-mixing 2.2, 3.8; pattern-flavour 2.9; the three neutrino pages C6 (audit). |
| 4 Not already proved | PASS | Only one line and the lines 1, 1 + d are on file. |
| 5 Anchor | PASS | Mathematics; A2. |
| 6 Function card | PASS | SPEC f1 cited. |
| 7 A good chance it works | PASS | LIKELY; size M. |
| 8 Not weaker, not one objection | PASS | Covers two_line_fringe, two_line_witness, balanced_products, single_line_constant. |
