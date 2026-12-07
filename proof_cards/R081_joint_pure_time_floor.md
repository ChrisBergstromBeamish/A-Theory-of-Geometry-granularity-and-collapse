# Card R081 · `joint_pure_time_floor` (JT-2 of DERIVE-SHARED-TICK-2)

Written 6 December 2026 by DERIVE-SHARED-TICK-2 (`docs\objects-framework\derive\DERIVE-SHARED-TICK-2.md`, SE-3 and section 11; register row R081 COL10, the Collapse list's question 8). Form: `specs\PRE_PROOF_GATE.md`, last section. Not written in Lean; waits on the independent check of DERIVE-SHARED-TICK-2, the pre-proof gate run and the author's go.

- **Name:** `joint_pure_time_floor` (DERIVE-SHARED-TICK-2 SE-3 (a) to (c): the floor of a step of a joint configuration of N members, each read on its own clock; UNCHECKED).
- **Root and file:** ROOT-L (`LEAN\patterns\`), the same new file as `placement_keeps_pairing`, importing `minimum-scale\MinimumScale\Pairing.lean`; pure mathematics, for Codex by the division.
- **Inputs (hypotheses, labelled):** `L : Type`, `[Fintype L]` (the members: any finite number N); for each `l`, a mode type `ι l` with a measure `μ l` and `P l : Packet (μ l)` with `0 < (P l).Q`, `0 < (P l).E` (each member's own packet, in its own units: DEFINITION); `τ : L → ℝ` (each member's own clock reading of the step: DEFINITION, on OE-1 in the reading); `M : Finset L` (the members the later event displaces) and `z : L → ℂ` with `‖z l‖ ≤ 1` for `l ∈ M` and `z l = (P l).pairing 0 (τ l)` for `l ∉ M` (DEFINITION); `c : L → ℝ`, `0 ≤ c l`, `∑ l, c l = 1` (J+: `c l = Q_l / Q_U`); `η : ℝ`.
- **Output:**
  - (i) J+: `‖∑ l, (c l : ℂ) * z l‖ ≤ η → 1 - η ≤ 2 * ∑ l in M, c l + ∑ l in Mᶜ, c l * ((P l).E / (P l).Q) * |τ l|`;
  - (ii) J×, no member displaced: `‖∏ l, (P l).pairing 0 (τ l)‖ ≤ η → 1 - η ≤ ∑ l, ((P l).E / (P l).Q) * |τ l|`;
  - (iii) J+, no member displaced (`M = ∅`, an instance of (i) by substitution, stated for the callers): `‖∑ l, (c l : ℂ) * (P l).pairing 0 (τ l)‖ ≤ η → 1 - η ≤ ∑ l, c l * ((P l).E / (P l).Q) * |τ l|`.
- **Anchor:** mathematics; on file `phase_estimate` and `pure_time`'s phase bound (`Pairing.lean`). Its reading (SE-3): no term holds the distance between members; each term is one member's share of the action, its mean frequency E/Q, its own clock's reading. The physics rests on OE-2 (UNTRACED) and the composition J+ or J× (`LEDGER_COLLAPSE` row C28, not yet understood), never inside this card.
- **Pseudo code:**
  1. `1 - η ≤ ‖1 - w‖` for the joint value w: `norm_sub_norm_le` with `norm_one` (as `admission_gap`).
  2. (i) `1 - ∑ c l * z l = ∑ c l * (1 - z l)` from `∑ c l = 1` (`Finset.mul_sum`, `Finset.sum_sub_distrib`); `norm_sum_le`, `norm_mul`.
  3. For `l ∈ M`: `‖1 - z l‖ ≤ 2` (`norm_sub_le`, `‖z l‖ ≤ 1`).
  4. For `l ∉ M`: call `phase_estimate 0 (τ l) |τ l|` with the phase bound of `pure_time` (`hθ`: `|phase 0 t j| ≤ ω j * |t|`): `‖1 - (P l).pairing 0 (τ l)‖ ≤ ((P l).E / (P l).Q) * |τ l|`.
  5. (ii) `‖1 - ∏ p‖ ≤ ∑ ‖1 - p l‖` by `Finset.induction_on` with `1 - a * b = (1 - a) + a * (1 - b)` and `‖a‖ ≤ 1`; that needs `‖(P l).pairing x t‖ ≤ 1`: **GAP** `pairing_norm_le_one` (three lines: `norm_integral_le_integral_norm`, `norm_smul`, `phasor_norm`, `shares_one`); then step 4 for every member.
  6. Sum the bounds (`Finset.sum_le_sum`); (iii) by `M = ∅` in (i).
- **Mathlib lemmas:** `norm_sub_norm_le`, `norm_sum_le`, `norm_mul`, `norm_sub_le`, `Finset.sum_le_sum`, `Finset.induction_on`, `Finset.prod_insert`, `MeasureTheory.norm_integral_le_integral_norm` (found). On file: `phase_estimate`, `shares_one`, `phasor_norm`, `share_nonneg`. Gap: `pairing_norm_le_one` (to add in the same file; small).
- **Test case:** possible; worked when it compiles; `shared_tick_2_checks.py` lines K2, K3, K4 (the identities, exact) and K5 (corroboration: 3 000 members at 50 digits, every passing member meets (i) to (iii)).
- **Gate (this deriver's reading):** 1 PASS (mathematics); 2 PASS (every finite set of members, every packet, every reading, every composition of the two forms); 3 PASS (it carries SE-3 and SE-5 (a): the joint floor is positive at every separation; taking it away leaves the forbidden offsets unproved); 4 PASS (searched: `pure_time`, `packet_step`, `ms25_strict`, `least_step_bound` each take one packet; nothing on file takes several members with their own readings); 5 PASS; 6 PASS with one named GAP (step 5); 7 LIKELY; 8 PASS. **Verdict: GO**, pending the check and the author's go.
- **Minimum-chain verdict (the deriver's):** WRITE. A claim needs it (SE-3, SE-5) and no statement on file gives it by substitution: the J+ form with one time part could come from `pure_time` on a packet on the sum of the members' mode measures, but that packet is not defined on file, and the form with each member's own reading is new.
