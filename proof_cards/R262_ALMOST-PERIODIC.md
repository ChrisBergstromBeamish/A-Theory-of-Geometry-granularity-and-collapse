# R262 ALMOST-PERIODIC: the function card

Written by PRE-PROOF-GATE-W1, Sun Dec  6 16:54:34 PST 2026 (by `date`; the 2026 Laptop), from `reviews/MIN-CHAIN-BATCH-B.json` (verdict WRITE) and the gate `specs/PRE_PROOF_GATE.md`. One card per statement: a later run updates this file in place and says what changed. The prover and the Lean writer start FROM this card: its pseudo code goes, word for word, into the theorem's docstring above the statement, and the proof follows its steps; a step that cannot be followed is reported against the card (msg_1463).

**Gate verdict: GO** (LIKELY). The audit's Mathlib gap is not a gap: Mathlib holds the simultaneous Dirichlet theorem (exists_pi_nat_abs_mul_sub_lt).

- **Name:** almost_periodic_return (proposed)
- **Root and file:** ROOT-L; minimum-scale/MinimumScale/Return.lean (proposed), beside Pairing.lean and DERIVE-ISPEED's c5-3 commensurate_return
- **Inputs (hypotheses, labelled):**
  - ι countable with measurable singletons: the spectrum is discrete (MATH, hypothesis of the statement)
  - μ any measure on ι: the Packet's mode measure (DEFINITION, Pairing.lean)
  - P : Packet μ with 0 < P.Q (MATH)
  - ε > 0 and T₀ > 0 (MATH)
- **Output:** ∃ T, T₀ ≤ T ∧ 1 − ε < ‖P.pairing 0 T‖
- **Anchor:** Mathematics (Mathlib) with the statement's hypotheses; its objects are the Forms' waves (A2, registry 1.1 to 1.7) through the Packet. Its use in object-granularity 3.8 (v) is under the reading with every past and future configuration, one of the three readings of DERIVE-ISPEED 6.1, named there as a hypothesis of the claim, not of this statement.

## Pseudo code (numbered steps: include / call / step / GAP)

1. include MinimumScale.MS (minimum-scale/MinimumScale/Pairing.lean: Packet, share, phase, phasor, pairing, shares_one, share_nonneg).
2. call MeasureTheory.integral_countable (Mathlib, MeasureTheory/Integral/Bochner/SumMeasure.lean:179): write P.pairing 0 T and ∫ share = 1 as sums over ι.
3. step: the tail. The shares are summable with sum 1, so there is a finite set F ⊂ ι whose complement carries less than ε/4 (NNReal.tendsto_tsum_compl_atTop_zero, Mathlib, Topology/Instances/NNReal/Lemmas.lean:229, on the nonnegative shares).
4. call Real.exists_pi_nat_abs_mul_sub_lt (Mathlib, NumberTheory/DiophantineApproximation/Basic.lean:166, the simultaneous Dirichlet theorem) with d = card F, ξ_i = ω_(j_i)·T₀/(2π) and n = K, a whole number above 8π/ε: a whole k with 0 < k and integers m_i with |k ξ_i − m_i| < 1/K.
5. step: T := k·T₀, so T₀ ≤ T (1 ≤ k). For j in F: phasor(−ω_j T) = exp(−i(ω_j T − 2π m_j)) (Complex.exp_int_mul_two_pi_mul_I), and ‖phasor(−ω_j T) − 1‖ ≤ |ω_j T − 2π m_j| < 2π/K (call Complex.norm_exp_I_mul_ofReal_sub_one_le, Mathlib, Analysis/SpecialFunctions/Trigonometric/Bounds.lean:286).
6. step: ‖1 − P.pairing 0 T‖ ≤ Σ_(j∈F) share_j·(2π/K) + 2·(ε/4) < ε/4 + ε/2 < ε (norm_sum_le, the shares sum to at most 1, ‖phasor‖ = 1 on the tail); then ‖P.pairing 0 T‖ ≥ 1 − ‖1 − P.pairing 0 T‖ > 1 − ε (norm_sub_norm_le).

**Mathlib lemmas:** Found: Real.exists_pi_nat_abs_mul_sub_lt (the simultaneous form IS in Mathlib: the gap the audit named, 'only the one-number form', is closed), Complex.norm_exp_I_mul_ofReal_sub_one_le, MeasureTheory.integral_countable, NNReal.tendsto_tsum_compl_atTop_zero. Gap: none.

**Test case (is it possible to do; how to tell that it worked):** Possible: every step is a call or an inequality. It has worked when it elaborates with only the three standard axioms and no sorry, and when a packet whose frequencies are whole multiples of one g (DERIVE-ISPEED c5-3 commensurate_return, scratch) is an instance with T a multiple of 2π/g.

**SPEC card:** No SPEC card. DERIVE-ISPEED section 6 holds the hand proof (Dirichlet for the first N modes, the tail below ε/4); this card follows it.

## The eight checks

| Check | Result | Reason |
|---|---|---|
| 1 Questions answered | PASS | Pure mathematics; every hypothesis is carried in the statement; no open question of the Collapse list touches it. |
| 2 General | PASS | Every countable spectrum, every mode measure, every ε, every T₀; ε/4 and 8π/ε are numbers the proof produces. |
| 3 On the chain | PASS | object-granularity 3.8 (v): 'under the reading with every past and future configuration, no wave on file meets the non-interference' (audit; OPEN_PROOFS row 35). Without it 3.8 (v) rests on the hand proof only. |
| 4 Not already proved | PASS | No statement on file gives it: searched by name in the patterns and gemini roots (find_frag.py, find_decls.py in this run's work folder) and plan/FROZEN.json; the audit's ONE-LINE / ALREADY search re-confirmed. commensurate_return (scratch) covers commensurate frequencies only; Mathlib has the Diophantine step, not the return. |
| 5 Anchor | PASS | Mathematics with hypotheses carried; objects A2. |
| 6 Function card | PASS | Written here. |
| 7 A good chance it works | PASS | LIKELY; size M to S: the named Mathlib gap is closed. |
| 8 Not weaker, not one objection | PASS | It carries what DERIVE-ISPEED's hand proof shows (every discrete spectrum, the sphere included); it answers no objection. |
