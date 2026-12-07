# Proof card R190 `pairing_shift_across_occupied`

Written Sun Dec  6 16:43:05 PST 2026 by PRE-PROOF-GATE-W2 (the gate of `specs/PRE_PROOF_GATE.md`; the card stays with the proof: its pseudo code goes word for word into the theorem's docstring, and the proof follows its steps). Key FRZ:parallel_pairing_shift; source C (general form).

- **Name:** `pairing_shift_across_occupied`
- **Root and file:** patterns root, beside Packet.pairing (minimum-scale/MinimumScale/Pairing.lean:54) or the collapse-minimum-step module that holds parallel_pairing_shift
- **Inputs (hypotheses, labelled):**
  - P : Packet mu
  - x y : Space; t : R
  - hy : forall^a j d mu, P.b j != 0 -> <P.k j, y> = 0 (the class)
- **Output (Lean-like):** P.pairing (x + y) t = P.pairing x t
- **Anchor:** mathematics (the Packet definition)
- **Pseudo code:**
  1. include MinimumScale.Pairing (Packet.phase :52, Packet.pairing :54)
  2. unfold Packet.pairing; apply integral_congr_ae (MeasureTheory/Integral/Bochner/Basic.lean:298)
  3. filter_upwards [hy] with j hj; case P.b j = 0: P.share j = 0 (share_eq_zero_of_b, DeriveGC.lean:47; placed with this statement), simp
  4. case P.b j != 0: simp only [Packet.phase, inner_add_right, hj, add_zero]
  5. instance parallel_pairing_shift: hy from hk (k j = kappa . n) and <n, y> = 0 by real_inner_smul_left (Filter.Eventually.of_forall)
  6. instance two_lengths_of_flat's hshift: y = r . u with hflat (inner_smul_right)
- **Mathlib lemmas:** found: integral_congr_ae (Bochner/Basic.lean:298); real_inner_smul_left (InnerProductSpace/Basic.lean:109). Gap: none
- **Test case:** Possible: yes (the step compiles inline today). Worked: both instances follow in one line each
- **Gate verdict:** GO (LIKELY)
- **Claim carried:** collapse-minimum-step 3.4 (iv) (zero_interval_passing); object-granularity OGR24; two_lengths_of_flat (R205)
- **Changes:** first card (no earlier card on file for this row).
