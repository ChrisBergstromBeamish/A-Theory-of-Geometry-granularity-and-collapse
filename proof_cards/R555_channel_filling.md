# Proof card R555 `channel_filling`

Written Sun Dec  6 16:43:05 PST 2026 by PRE-PROOF-GATE-W2 (the gate of `specs/PRE_PROOF_GATE.md`; the card stays with the proof: its pseudo code goes word for word into the theorem's docstring, and the proof follows its steps). Key EXC-CHANNEL-D; source B #44.

- **Name:** `channel_filling`
- **Root and file:** patterns root; widens docs/attr-exclusion/codex_draft/AttrExclusion.lean:855
- **Inputs (hypotheses, labelled):**
  - D >= 1; Lambda a lattice of rank D in R^D (the class)
  - omega0, C, s, L > 0; twoJ, N
  - EX_P14 : energy of a configuration = s * sum of the channel frequencies (UNTRACED, carried)
- **Output (Lean-like):** E_minus(L) = s sum_{F_N} omega_kappa(L) is the least distinct-slot energy; -dE_minus/dL = s sum C^2 |2 pi kappa|^2/(L^3 omega_kappa(L)) > 0 once F_N holds kappa != 0; E_plus(L) = N s omega0 for every L; omega_kappa(L) = sqrt(omega0^2 + C^2 |2 pi kappa|^2/L^2)
- **Anchor:** mathematics; the claim carries EX-P14 (UNTRACED)
- **Pseudo code:**
  1. include docs/attr-exclusion/codex_draft/AttrExclusion.lean (channel_filling :855 and its filling lemma, every monotone spectrum)
  2. enumerate the slots Lambda* x (2j+1) by nondecreasing |kappa|: finitely many lattice points in each ball (Metric.finite_isBounded_inter_isClosed, Topology/MetricSpace/Bounded.lean:635, with the lattice discrete)
  3. omega_kappa(L) is increasing in |kappa| at every L (Real.sqrt_le_sqrt): the filling set F_N is the same at every L
  4. call the filling lemma at omega(L): the least distinct-slot energy is the sum over F_N
  5. call HasDerivAt.sum (Analysis/Calculus/Deriv/Add.lean:222) with HasDerivAt.sqrt (Analysis/Real/Sqrt.lean:111) for -dE/dL
  6. positivity once some kappa in F_N is nonzero (Finset.sum_pos')
  7. repeats allowed: all slots at kappa = 0 give N s omega0 (the draft's third conjunct)
- **Mathlib lemmas:** found: Metric.finite_isBounded_inter_isClosed (Bounded.lean:635); HasDerivAt.sum (Deriv/Add.lean:222); HasDerivAt.sqrt (Real/Sqrt.lean:111); Real.sqrt_le_sqrt (Real/Sqrt.lean:208). Gap: none (the enumeration by norm is written in the proof)
- **Test case:** Possible: yes. Worked: D = 1, Lambda = Z returns the draft's channel_filling; the ten published patterns as instances
- **Gate verdict:** GO (POSSIBLE)
- **Claim carried:** attr-exclusion C7, the channel in the general case
- **Changes:** first card (no earlier card on file for this row).
