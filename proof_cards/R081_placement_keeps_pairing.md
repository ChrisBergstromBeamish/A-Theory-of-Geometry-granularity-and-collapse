# Card R081 · `placement_keeps_pairing` (JT-1 of DERIVE-SHARED-TICK-2)

Written 6 December 2026 by DERIVE-SHARED-TICK-2 (`docs\objects-framework\derive\DERIVE-SHARED-TICK-2.md`, SE-2 and section 11; register row R081 COL10, the Collapse list's question 8). Form: `specs\PRE_PROOF_GATE.md`, last section. Not written in Lean; waits on the independent check of DERIVE-SHARED-TICK-2, the pre-proof gate run and the author's go.

- **Name:** `placement_keeps_pairing` (DERIVE-SHARED-TICK-2 SE-2: where a wave sits enters no step of it; UNCHECKED).
- **Root and file:** ROOT-L (`LEAN\patterns\`), a new file beside `minimum-scale\MinimumScale\Pairing.lean` that imports it; pure mathematics, for Codex by the division.
- **Inputs (hypotheses, labelled):** `P : Packet μ` (any packet of `Pairing.lean`: DEFINITION); `a : Space` (the placement: DEFINITION); the placed packet `P.place a`, a new definition in the form of `rescale`: coefficients `fun j => P.b j * phasor (-⟪P.k j, a⟫)`, the same `k` and `ω` (DEFINITION: a wave moved by `a` in space, each mode multiplied by its phase).
- **Output:** `(P.place a).Q = P.Q ∧ (P.place a).E = P.E ∧ (∀ j, (P.place a).share j = P.share j) ∧ ∀ x t, (P.place a).pairing x t = P.pairing x t`; and, as a corollary in the same file, `∀ η, LeastStep.Pass (P.place a) η = LeastStep.Pass P η`.
- **Anchor:** mathematics on the definitions of `Pairing.lean` (A3's canonical pairing; A4's `Pass`, UNTRACED, used only as a definition). Its reading (SE-2): the step of registry 2.2 and of `Pass` is the move of the configuration (the A3 translate, `canonical_pairing`); where the configuration's parts sit enters only the phases of the coefficients, which no share and no pairing reads; so the distance between two members of a joint configuration enters no passing set of the forms J+ and J× (SE-3). The physics rests on OE-2 (UNTRACED), never inside this card.
- **Pseudo code:**
  1. def `place` as `rescale` is defined: `measurable_b` from `P.measurable_b.mul` and the measurability of `fun j => phasor (-⟪P.k j, a⟫)` (`P.measurable_projection a`, then `Complex.continuous_exp.measurable.comp`, as in `integrable_phases`); `action_finite`, `energy_finite` from step 2 (the integrands are equal).
  2. call `phasor_norm` (on file): `‖P.b j * phasor θ‖ = ‖P.b j‖` by `norm_mul`.
  3. `Q` and `E`: `integral_congr_ae` (pointwise equal integrands, step 2).
  4. `share`: unfold; steps 2 and 3.
  5. `pairing`: unfold; `integral_congr_ae` with step 4 (the phasor of the phase is unchanged: `phase` reads `k` and `ω` only).
  6. corollary: `Set.ext` with step 5.
- **Mathlib lemmas:** `norm_mul`, `MeasureTheory.integral_congr_ae`, `Set.ext`, `Measurable.mul`, `Complex.continuous_exp` (found); `phasor_norm`, `integrable_phases`'s measurability chain (on file, `Pairing.lean`). No gap.
- **Test case:** possible; worked when it compiles; `docs\objects-framework\derive\scripts\shared_tick_2_checks.py` lines K1 (three modes in three dimensions, every placement, every x and t: symbolic).
- **Gate (this deriver's reading):** 1 PASS (mathematics; no question waits); 2 PASS (every packet, every mode measure, every placement); 3 PASS (it carries SE-2's "the separation enters no step", the answer to the author's msg_1480; taking it away leaves only the bound of JT-2, not the equality of the passing sets); 4 PASS (searched: `Pairing.lean` (`rescaled_comparison` scales by one real number, not by a phase per mode), `LeastStep.lean`, `Geometric.lean` (`translate` acts on L² profiles, not on `Packet`); nothing states it); 5 PASS (mathematics); 6 PASS; 7 LIKELY; 8 PASS. **Verdict: GO**, pending the check and the author's go.
- **Minimum-chain verdict (the deriver's):** WRITE (small: one definition and a five-line proof). A claim needs it (SE-2, step 2's answer) and no statement on file gives it by substitution.
