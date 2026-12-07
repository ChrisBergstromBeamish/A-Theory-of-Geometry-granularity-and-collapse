# Proof card R217 `least_step_in_closed_family`

Written Sun Dec  6 16:43:05 PST 2026 by PRE-PROOF-GATE-W2 (the gate of `specs/PRE_PROOF_GATE.md`; the card stays with the proof: its pseudo code goes word for word into the theorem's docstring, and the proof follows its steps). Key LEAST-ATTAINED; source D (general form).

- **Name:** `least_step_in_closed_family`
- **Root and file:** patterns root, minimum-scale/MinimumScale/LeastStep.lean (beside least_step_exists :166)
- **Inputs (hypotheses, labelled):**
  - P : Packet mu; c eta : R; hc : 0 < c
  - S : Set (Space x R), IsClosed S (the class)
  - hne : (Pass P eta inter S).Nonempty
- **Output (Lean-like):** exists s in Pass P eta inter S, forall s' in Pass P eta inter S, d c s <= d c s'
- **Anchor:** mathematics; the claim's A8 (UNTRACED) enters as hne
- **Pseudo code:**
  1. include MinimumScale.LeastStep (least_step_exists :166, d :49, Pass :54)
  2. extract least_step_exists's continuity block (LeastStep.lean:168 to 186) as a private lemma: the pairing is continuous in the step
  3. IsClosed (Pass P eta inter S inter {d c s <= d c s0}) (isClosed_le, IsClosed.inter)
  4. bounded: least_step_exists's closedBall argument
  5. compact: Metric.isCompact_of_isClosed_isBounded (Topology/MetricSpace/Bounded.lean:325)
  6. call IsCompact.exists_isMinOn (Topology/Order/Compact.lean:255); extend minimality past the sublevel set
  7. instances: S = univ returns least_step_exists; S = {0} x R (isClosed_singleton.prod isClosed_univ), c = 1 returns least_step_attained (d 1 (0, t) = |t|)
- **Mathlib lemmas:** found: IsCompact.exists_isMinOn (Order/Compact.lean:255); Metric.isCompact_of_isClosed_isBounded (Bounded.lean:325). Gap: none
- **Test case:** Possible: yes. Worked: the two members follow by substitution
- **Gate verdict:** GO (LIKELY)
- **Claim carried:** object-granularity: the least pure-time step exists (and, with pure_time_top_strict, lies strictly above)
- **Changes:** first card (no earlier card on file for this row).
