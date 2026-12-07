# Card R031 · `filtered_odds_histories` (PO-H of the SPEC of `collapse-odds-paths`; register row R031, its history part)

Written 6 December 2026 by BUILD-collapse-odds-paths (row COP08 of `docs\collapse-odds-paths\OPEN_PROOFS.json`). Form: `specs\PRE_PROOF_GATE.md`, last section. **On hold:** not freezable; no Lean statement is written here.

- **Name:** `filtered_odds_histories` (the SPEC's card PO-H; the history part of R031, FILTER-ODDS-G, which `momentum` (`filt`), `force-weak-overlap` (FWO12) and `collapse-velocity` (CVE09) wait on).
- **Root and file:** ROOT-L, beside `CollapseFromObservation/OddsJoin.lean` (proposed).
- **Inputs (hypotheses, labelled):** options as whole histories (HIST-OPTIONS, `momentum`'s; `Routes`, `shiftHistory`: DEFINITION there); the three chance premises (ChanceNonneg DEFINITION, ChanceCertain REGISTRY 2.1, ChanceMerge UNTRACED); a pass share of 0 or 1 on histories; which kind of removal Granularity's test is on a history (a whole history-option, or some routes into one), named as a hypothesis.
- **Output:** P₁ = P₀ g / Σ P₀ g on histories.
- **Anchor:** none reached yet: the chain stops at a definition that is not written (what a history's part is). HOLD.
- **Pseudo code:**
  1. GAP: what a history's part is (`Routes.ends`), and whether the filter keeps the parts left on histories (DERIVE-PATHS-ODDS does not carry the history form).
  2. If each history is its own option: B4 of DERIVE-PATHS-ODDS (at most one route per option, so every removal is of whole options) with B1 (PO-5, one line), on ODDS-SHARE (UNTRACED) for the history-options (candidate insight 3 of the hand-back; not a result).
  3. then call `odds_eq_share` (ROOT-L, DefinedOptions.lean) and `odds_of_all` (OddsJoin.lean) on the history options; the line CF-1.
- **Mathlib lemmas:** none beyond those of `odds_eq_share`; the gap is not a Mathlib gap.
- **Test case:** "the exact data will be provided with the output of lean proof filtered_odds_histories" (the SPEC's line); not possible to state until step 1 is defined.
- **Gate (this builder's reading):** 1 HOLD (the definition of a history's part, and the observed share at an endpoint is of the summed part, 3.4: a reading by histories one by one would meet the dark fringe); 2 PASS in form; 3 PASS (R031's waiters); 4 PASS (nothing on file gives it); 5 HOLD (no anchor reached); 6 this card; 7 BLOCKED until step 1; 8 —. **Verdict: HOLD**, naming the definition of a history's part.
