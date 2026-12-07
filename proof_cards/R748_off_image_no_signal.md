# Proof card R748 `off_image_no_signal`

Written Sun Dec  6 16:43:05 PST 2026 by PRE-PROOF-GATE-W2 (the gate of `specs/PRE_PROOF_GATE.md`; the card stays with the proof: its pseudo code goes word for word into the theorem's docstring, and the proof follows its steps). Key FRACTIONAL-SIGNAL; source D (general form).

- **Name:** `off_image_no_signal`
- **Root and file:** patterns root, Patterns/Analysis/Receivers.lean (beside empty_signal :459)
- **Inputs (hypotheses, labelled):**
  - Omega (preparations), measurable; R : Omega -> A; I : Set A; hR : forall w, R w in I
  - q : A, q not in I
  - ks : Finset iota; production : iota -> Y -> Measure Omega; mu : iota -> Measure Y; X : iota -> R; acc eff : iota -> Y -> R
- **Output (Lean-like):** (forall k y, production k y {w | R w = q} = 0) /\ sum_{k in ks} X k * integral y, (production k y {w | R w = q}).toReal * acc k y * eff k y d(mu k) = 0
- **Anchor:** mathematics
- **Pseudo code:**
  1. {w | R w = q} = empty (Set.eq_empty_iff_forall_notMem, Data/Set/Basic.lean:460; hR w and q not in I)
  2. rewrite; measure_empty (MeasureTheory/OuterMeasure/Basic.lean:46)
  3. the sum: Finset.sum_eq_zero; each term by simp, or call empty_signal (Receivers.lean:459)
  4. instance fractionalSignal: R = Q, I = Delta Z, hR from whole_turn_charge (Electric.lean:387) as its step 'he'
- **Mathlib lemmas:** found: measure_empty (OuterMeasure/Basic.lean:46); Set.eq_empty_iff_forall_notMem (Set/Basic.lean:460). Gap: none
- **Test case:** Possible: yes. Worked: fractionalSignal follows by substitution; each bsm-new-particles Form's image gives (v) to (vii)
- **Gate verdict:** GO (LIKELY)
- **Claim carried:** pattern-charge 2.8, 3.8; bsm-new-particles (i), the empty support
- **Changes:** first card (no earlier card on file for this row).
