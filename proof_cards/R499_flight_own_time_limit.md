# Proof card R499 `flight_own_time_limit`

Written Sun Dec  6 16:43:05 PST 2026 by PRE-PROOF-GATE-W2 (the gate of `specs/PRE_PROOF_GATE.md`; the card stays with the proof: its pseudo code goes word for word into the theorem's docstring, and the proof follows its steps). Key TIMELIKE (F.CLOCK); source R499 (ONE-LINE by the limit).

- **Name:** `flight_own_time_limit`
- **Root and file:** patterns root, Patterns/Analysis/Flavour.lean (beside flight_phase :611)
- **Inputs (hypotheses, labelled):**
  - C > 0; l > 0 (baseline); V > 0
  - tau_F(V) := sqrt(1 - V^2/C^2) * l / V (RegisteredTimelikeFlight.ownTime, Flavour.lean:598; carried_flavour_clock's g)
  - H > 0; E_*(V) := H * sqrt(1 - V^2/C^2) (flight_high_speed's step E_*^2/H^2 = 1 - V^2/c^2)
- **Output (Lean-like):** (a) 0 < tau_F V <-> V^2 < C^2, and 0 < E_* V <-> V^2 < C^2 (for V >= C by Lean's sqrt convention: marked); (b) Tendsto tau_F (nhdsWithin C (Iio C)) (nhds 0), so d * Omega * tau_F -> 0 at every d, Omega, l; (c) Tendsto E_* (nhdsWithin C (Iio C)) (nhds 0); hence a flavour reading that changes in flight (beat phase != 0) has V^2 < C^2 and E_* > 0
- **Anchor:** mathematics; the claim carries MX-P05 (IMPORT) and MX-P06 (UNTRACED)
- **Pseudo code:**
  1. include Patterns/Analysis/Flavour.lean (carried_flavour_clock :430, RegisteredTimelikeFlight :581, ownTime :598, flight_phase :611, flight_high_speed :642)
  2. (a) call Real.sqrt_pos (Analysis/Real/Sqrt.lean:285) at x = 1 - V^2/C^2; 0 < 1 - V^2/C^2 <-> V^2 < C^2 (div_lt_one); multiply by l/V > 0 (mul_pos_iff_of_pos_right) and by H > 0
  3. (b) the map V -> sqrt(1 - V^2/C^2) * l / V is continuous at C (Real.continuous_sqrt, Analysis/Real/Sqrt.lean:125; continuity of the rest at V = C > 0); its value at C is sqrt 0 * l/C = 0 (Real.sqrt_zero, :191); ContinuousAt.tendsto then mono to nhdsWithin; multiply by d * Omega (Tendsto.const_mul)
  4. (c) the same for H * sqrt(1 - V^2/C^2)
  5. the claim: beat phase = d Omega tau_F != 0 gives tau_F != 0, tau_F >= 0 (Real.sqrt_nonneg), so tau_F > 0; (a) gives V^2 < C^2 and E_* > 0
- **Mathlib lemmas:** found: Real.sqrt_pos (Sqrt.lean:285); Real.continuous_sqrt (:125); Real.sqrt_zero (:191). Gap: none
- **Test case:** Possible: yes. Worked: at V -> C the beat phase d Omega tau_F goes to 0 at every d, Omega, l; flight_phase's value agrees at every V < C
- **Gate verdict:** GO (LIKELY). Then restore 'has' on particle-electron-neutrino, space-flavour 3.11 (iii), attr-mixing 2.3 and every page naming R499; R579 then waits only on P15(c) (MIN-CHAIN-BATCH-B section 1).
- **Claim carried:** space-flavour 2.11, 2.13 (iii); attr-mixing 2.3; particle-electron-neutrino C4, C8, C10, C12; particle-muon-neutrino C4, C8, E5; particle-tau-neutrino C4, C8, C10
- **Changes:** first card (no earlier card on file for this row).
