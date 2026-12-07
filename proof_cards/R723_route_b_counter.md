# Proof card R723 `route_b_counter`

Written Sun Dec  6 16:43:05 PST 2026 by PRE-PROOF-GATE-W2 (the gate of `specs/PRE_PROOF_GATE.md`; the card stays with the proof: its pseudo code goes word for word into the theorem's docstring, and the proof follows its steps). Key ROUTE-B-COUNTER; source B #57. **Updated in place Sun Dec  6 20:35 PST 2026 (by `date`) by HOLD-DERIVE-P**, from the derivation the gate found owed: `docs/quark-down/derive/DERIVE-ROUTE-B-COUNTER.md` (checks `docs/quark-down/derive/scripts/route_b_counter.py`: ALL CHECKS PASS).

- **Name:** `route_b_counter` (six statements; the first four GENERAL, the last two the instance's)
- **Root and file:** patterns root (ROOT-L); the module `quarks/Quarks/Down/` beside `Electric.lean`; imports `Quarks.Core.Premises` and Mathlib only
- **Inputs (hypotheses, labelled):**
  - N, k₀ ∈ ℕ with 0 < N (the class: every number of shares, every position); r, P ∈ ℝ (every reading, every proton reading)
  - `H_ADD N qu qd Q` (UNTRACED: shares one unit apart, readings additive)
  - `Q k₀ = r` with k₀ ≤ N (the run's first reading; the run's other readings follow)
  - NUCLEON-ADD as the equation 2qu + qd = P (UNTRACED), for statements 4 and 6
  - the instance's inputs: r = 2 and a run of four (the Δ readings 2, 1, 0, −1, BNC-E01, OBSERVED as reported), P = 1 (AN-8, OBSERVED)
- **Output (Lean-like):**
  1. `hadd_run_shares`: qu = (r + k₀)/N ∧ qd = (r + k₀ − N)/N
  2. `hadd_run_readings`: ∀ i, k₀ + i ≤ N → Q (k₀ + i) = r − i
  3. `hadd_run_exists`: ∀ N > 0, ∀ k₀ r, H_ADD N ((r + k₀)/N) ((r + k₀ − N)/N) (fun k => r + k₀ − k)
  4. `nucleon_keeps_iff`: 2qu + qd = P ↔ (N : ℝ)(P + 1) = 3(r + k₀)
  5. `delta_class_qd_set` (x : ℚ): (−1 < x ∧ x < 0) ↔ ∃ N k₀ : ℕ, 3 ≤ N ∧ k₀ + 3 ≤ N ∧ x = (2 + k₀ − N)/N
  5′. [Fix C723-5] `delta_class_qd_set_hadd`, as compiled (`LEAN\patterns_codex2\check_hold_p\CheckR723.lean`, compiled again in `LEAN\patterns_codex2\fix_hold_p\FixR723.lean`): `theorem delta_class_qd_set_hadd (x : ℝ) : (∃ (N k₀ : ℕ) (qu : ℝ) (Q : ℕ → ℝ), H_ADD N qu x Q ∧ k₀ + 3 ≤ N ∧ Q k₀ = 2) ↔ ∃ y : ℚ, (y : ℝ) = x ∧ -1 < y ∧ y < 0` (the claim "the four Δ readings on H-ADD allow exactly the rational q_d in (−1, 0)" as one Lean statement)
  6. `delta_nucleon_keeps_iff`: with Q k₀ = 2: 2qu + qd = 1 ↔ 2N = 6 + 3k₀ (so 3 ∣ N and k₀ = 2N/3 − 2; shares (2/3, −1/3)); [Fix C723-6] the parenthesis carried by `kept_iff` (`omega`), as compiled: `theorem kept_iff (N k₀ : ℕ) : 2 * N = 6 + 3 * k₀ ↔ 3 ∣ N ∧ 3 ≤ N ∧ k₀ = 2 * (N / 3) - 2`
- **Anchor:** mathematics on H-ADD and NUCLEON-ADD (carried as hypotheses); the instance's inputs OBSERVED (BNC-E01, AN-8)
- **Pseudo code:**
  1. include Quarks.Core.Premises (`H_ADD`, `DN_exhaust`)
  2. (1) from `H_ADD`: Q k₀ = (N − k₀)qu + k₀qd and qu = qd + 1, so N·qu = r + k₀; divide by N ≠ 0 (`field_simp`; `linarith`) [the content of `family_law`, Down/Electric.lean]
  3. (2) subtract the readings at k₀ and k₀ + i: Q(k₀ + i) − Q(k₀) = −i (`push_cast`; `linarith`)
  4. (3) the shares of (1) and Q k = r + k₀ − k meet both clauses of `H_ADD` (`field_simp`; `ring`)
  5. (4) substitute (1) into 2qu + qd = P; clear the denominator N (`field_simp`; `linarith`)
  6. (5) (→) x = num/den with num < 0 (`Rat.num_neg`), p := −num, q := den, p < q from −1 < x; take N = 2q, k₀ = 2q − 2 − 2p (`omega`, `Nat.cast_sub`, `field_simp`); (←) 1 ≤ N − 2 − k₀ ≤ N − 2 gives −1 < x < 0 (`lt_div_iff₀`, `div_lt_iff₀`, `linarith`)
  6′. [Fix C723-5] (5′) (→) `hadd_run_shares`, then (5); (←) (5), then `hadd_run_exists` at r = 2
  7. (6) call (4) at r = 2, P = 1; cast 2N = 3(2 + k₀) between ℝ and ℕ (`exact_mod_cast`); [Fix C723-6] `kept_iff` by `omega`
  8. instances: `five_member_upper` = (N, k₀) = (4, 1); `five_member_lower` = (4, 0); `five_member_keeps_rows` = (2) on both; `extensions_against_nucleon` = (6) at N = 4 (false) and N = 3 (true); `delta_inverse` = (1) at N = 3, k₀ = 0 (DN_exhaust: N + 1 = 4); each docstring begins "Instance of"
- **Mathlib lemmas (found):** `field_simp`, `linarith`, `linear_combination`, `omega`, `push_cast`, `exact_mod_cast`, `Rat.num_div_den`, `Rat.num_neg`, `Rat.den_pos`, `lt_div_iff₀`, `div_lt_iff₀`, `Nat.cast_sub`. Gap: none. All six compiled in scratch with `lake env lean` (`LEAN\patterns_codex2\hold_derive_p\RouteBCounter.lean`; axioms `propext`, `Classical.choice`, `Quot.sound`).
- **Test case:** Possible: yes (compiled in scratch). Worked when: the four witnesses on file come out as substitutions (pseudo code 8), and (5) holds at x = −1/3 (N = 3, k₀ = 0), x = −1/4 (N = 4, k₀ = 1), x = −1/2 (N = 4, k₀ = 0), x = −2/3 (N = 6, k₀ = 0: q − p = 1 so the least N is 2q = 6).
- **Chance: LIKELY.**
- **Gate verdict:** W2 HOLD (POSSIBLE), waiting on "the derivation T1 of the whole class and of which members NUCLEON-ADD keeps". That derivation is now on file; the card is ready to be gated again (check 6 now has a full card; check 7: LIKELY by the scratch build). **re-gate: GO (CHECK-HOLD-P)**, with C723-5, C723-6 in the card (`reviews/CHECK-HOLD-P.md` 4.11 and 8; applied by FIX-HOLD-P).
- **Claim carried:** quark-down C2 / 3.3 DN-COVER over the whole class
- **Changes:** (20:35 PST, HOLD-DERIVE-P) the output stated (it was "to be stated by T1"); inputs widened from "N ≥ 3; readings 2, 1, 0, −1" to every N, k₀, r, P with the Δ readings as the instance; the pseudo code's GAP replaced by steps 2 to 8; Mathlib named; the test made concrete; the chance raised from POSSIBLE to LIKELY by the scratch build. (21:40 PST, by `date`, FIX-HOLD-P) CHECK-HOLD-P's C723-5 and C723-6 applied in its words: Output 5′ `delta_class_qd_set_hadd` and, in 6, `kept_iff`, each in the checker's compiled text (`check_hold_p\CheckR723.lean`, compiled again in `fix_hold_p\FixR723.lean`, standard axioms only); pseudo code 6′ and the end of 7 added; the gate line marked "re-gate: GO (CHECK-HOLD-P)". Copy before the fix: `R723_route_b_counter.before_fix.md`. Not changed (not named by the check; listed in the derivation's section 12): the Name line's number of statements ("six statements"), the Mathlib line, the test case.
