# Card COP07 · `trip_odds_limit` (PO-7 of DERIVE-PATHS-ODDS)

Written 6 December 2026 by BUILD-collapse-odds-paths (row COP07 of `docs\collapse-odds-paths\OPEN_PROOFS.json`; no register row yet). Form: `specs\PRE_PROOF_GATE.md`, last section. Not written in Lean; waits on the pre-proof gate run and the author's go.

- **Name:** `trip_odds_limit` (DERIVE-PATHS-ODDS 4.4, C2; checked: CHECK-PATHS-ODDS row 12, C-2, C-2b with the exact error bound P(o)M/(S²ZN²), AGREE).
- **Root and file:** ROOT-L, beside `CollapseFromObservation/TripsMath.lean` (its inputs live there).
- **Inputs (hypotheses, labelled):** `b : Ω → ℂ`, `x : Ω → ℝ` (mathematics); `[DecidablePred (fun o => ∃ m : ℤ, x o = m)]`; `hpass : 0 < ∑ o ∈ univ.filter (whole turn), ‖b o‖ ^ 2` (mathematics: some whole-turn option is occupied). One number of trips N for every option is in the statement's form (EQUAL-TRIPS, UNTRACED as physics); the physical reading of the trips rests on TRIP-PHASE and ROUTE-TURN (UNTRACED).
- **Output:** `Tendsto (fun N => ‖b o * tripSum (x o) N‖ ^ 2 / ∑ j, ‖b j * tripSum (x j) N‖ ^ 2) atTop (𝓝 (if whole o then ‖b o‖ ^ 2 / ∑ over whole j of ‖b j‖ ^ 2 else 0))` (full text: DERIVE-PATHS-ODDS section 12; the page's Appendix D).
- **Anchor:** mathematics; its reading: Granularity's whole-turn test (TRIP-1, `wholeTurn_iff`), the page's 3.4 "Granularity's self-interference construction is a removal of whole options with λ = 1, in the limit".
- **Pseudo code:**
  1. for whole o: `tripSum (x o) N = N` (call `tripAvg_of_int`, TripsMath.lean, with tripAvg = tripSum/N), so ‖b o T‖² = N² ‖b o‖².
  2. for o not whole: ‖tripSum (x o) N‖ ≤ 1/|sin(π x o)| for every N (call `norm_tripSum_le`, TripsMath.lean); so 0 ≤ ‖b o T‖² ≤ ‖b o‖²/sin²(π x o) =: M_o.
  3. divide numerator and denominator by N²: the denominator is S_Π + (∑_{not whole} ‖b j T‖²)/N², with 0 ≤ the second term ≤ M/N² → 0 (`tendsto_inv_atTop_zero`, squeeze `tendsto_of_tendsto_of_tendsto_of_le_of_le`).
  4. the numerator over N² is ‖b o‖² (whole o) or tends to 0 (not whole: ≤ M_o/N²).
  5. `Filter.Tendsto.div` with the limit of the denominator S_Π > 0 (`hpass`).
- **Mathlib lemmas:** `Filter.Tendsto.div` (found, `Mathlib/Topology/Algebra/GroupWithZero.lean`); `tendsto_inv_atTop_zero` (found, `Mathlib/Topology/Algebra/Order/Field.lean`); the squeeze lemma `tendsto_of_tendsto_of_tendsto_of_le_of_le` (standard; the writer confirms its name). No gap expected; the division by N² needs N ≥ 1 eventually (`Filter.eventually_atTop`).
- **Test case:** possible; CHECK-PATHS-ODDS C-2b gives the exact error bound to test against; worked when it compiles on the three standard axioms.
- **Gate (this builder's reading):** 1 PASS for the mathematics (its physical premises TRIP-PHASE, ROUTE-TURN, EQUAL-TRIPS are readings, UNTRACED, named; the claim it serves is stated on them); 2 PASS (every finite Ω, b, x); 3 PASS for 3.4's trips item (GRAN-OUTCOME carries the title's "Granularity removes whole options" without it: so it is on the chain of 3.4's second route only); 4 PASS (its inputs on file; the limit of the shares is not); 5 PASS (mathematics); 6 PASS; 7 POSSIBLE (limits, squeeze); 8 PASS. **Verdict: GO**, pending the author's go; the minimum-chain audit may mark it NOT NEEDED if the page drops the trips route (GRAN-OUTCOME alone carries the title).
