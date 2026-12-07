# Proof card R525 `stationary_branch_exists`

Written Sun Dec  6 16:43:05 PST 2026 by PRE-PROOF-GATE-W2 (the gate of `specs/PRE_PROOF_GATE.md`; the card stays with the proof: its pseudo code goes word for word into the theorem's docstring, and the proof follows its steps). Key STATIONARY-BRANCH; source B #38.

- **Name:** `stationary_branch_exists`
- **Root and file:** patterns root; Patterns/Analysis/Receivers.lean beside stationary_receiver (:357)
- **Inputs (hypotheses, labelled):**
  - kappa omega B1 eta : R
  - hkw : kappa * omega^2 != 0 (the class)
- **Output (Lean-like):** exists eps > 0, exists zs zs' : R -> R, (forall l in ball 0 eps, HasDerivAt zs (zs' l) l) /\ zs 0 = 0 /\ forall l in ball 0 eps, kappa*omega^2*zs l + B1*l*eta*cos(eta*zs l) = 0  (exactly stationary_receiver's hypotheses hd, h0, hbranch)
- **Anchor:** mathematics
- **Pseudo code:**
  1. include Mathlib Analysis.Calculus.ImplicitContDiff
  2. define G (p : R x R) := kappa*omega^2*p.2 + B1*p.1*eta*cos(eta*p.2); ContDiff R top G (contDiff_fst, contDiff_snd, Real.contDiff_cos)
  3. show (fderiv R G (0,0) comp inr).IsInvertible: it is multiplication by kappa*omega^2 != 0
  4. call ContDiffAt.implicitFunction (ImplicitContDiff.lean:55) at u = (0,0): zs := that function
  5. call ContDiffAt.implicitFunction_apply_self: zs 0 = 0; call ContDiffAt.eventually_apply_implicitFunction: G(l, zs l) = G(0,0) = 0 eventually
  6. call ContDiffAt.contDiffAt_implicitFunction (ImplicitContDiff.lean:91) and ContDiffAt.eventually (ContDiff/Defs.lean:1035): zs differentiable near 0; HasDerivAt zs (deriv zs l) l
  7. call Metric.eventually_nhds_iff_ball (Pseudo/Defs.lean:786) to take one eps for both eventualities
  8. then call stationary_receiver (Receivers.lean:357) with (zs, deriv zs, eps): its conclusions with no branch given as data
- **Mathlib lemmas:** found: ContDiffAt.implicitFunction, ContDiffAt.implicitFunction_apply_self, ContDiffAt.eventually_apply_implicitFunction, ContDiffAt.contDiffAt_implicitFunction (Analysis/Calculus/ImplicitContDiff.lean:55 to 91); ContDiffAt.eventually (Analysis/Calculus/ContDiff/Defs.lean:1035); Metric.eventually_nhds_iff_ball (Topology/MetricSpace/Pseudo/Defs.lean:786). Gap: none
- **Test case:** Possible: yes. Worked: B1 = 0 gives zs = 0 near 0 (SPEC e3's test); stationary_receiver then gives zs'(0) = -B1 eta/(kappa omega^2) with no branch hypothesis
- **Gate verdict:** GO (LIKELY)
- **Claim carried:** space-charge-coupling claim item 4; pattern-charge-coupling 3.7
- **Changes:** first card (no earlier card on file for this row).
