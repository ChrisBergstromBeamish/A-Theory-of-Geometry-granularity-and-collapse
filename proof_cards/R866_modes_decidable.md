# Proof card R866 `modes_decidable`

Written Sun Dec  6 16:43:05 PST 2026 by PRE-PROOF-GATE-W2 (the gate of `specs/PRE_PROOF_GATE.md`; the card stays with the proof: its pseudo code goes word for word into the theorem's docstring, and the proof follows its steps). Key MODES-DECIDABLE; source B #65.

- **Name:** `modes_decidable`
- **Root and file:** patterns root; particle-patterns/ParticlePatterns/CompositionEd3 (beside Modes03 to Modes17)
- **Inputs (hypotheses, labelled):**
  - modes : List (Term list x Term list x Verdict x transfers), emitted by gen_composition.py from the frozen census (OBSERVED)
- **Output (Lean-like):** forall m in modes, assess true m.inc m.dst = m.verdict /\ transfer ... = m.transfers /\ no entry of m.verdict is an alarm
- **Anchor:** the census (OBSERVED); mathematics
- **Pseudo code:**
  1. the generator emits the list as data (one file per group)
  2. per group: decide (kernel) that every member's assess and transfers equal its listed values and no entry is an alarm
  3. join the groups with List.forall_append
  4. each of the 290 declarations is the list's member by List.forall_mem
- **Mathlib lemmas:** none beyond decide and List lemmas
- **Test case:** Possible: yes. Worked: mode_M032_8 (Modes03.lean) follows as a member
- **Gate verdict:** REWRITE (POSSIBLE). Form to write: One decidable statement over the listed modes carrying each mode's exact verdict tuple and transfers (assess and transfer equal the listed values) and, as a second conjunct, that no entry is an alarm; then the 290 declarations are its members.
- **Claim carried:** lib-lean C4 (3.4): groups L3 to L27 close as instances, with no merge
- **Changes:** first card (no earlier card on file for this row).
