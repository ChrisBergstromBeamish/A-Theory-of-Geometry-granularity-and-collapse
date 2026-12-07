# Card R081 · `extra_site_needs_room` (SH-1 of DERIVE-SHARED-TICK)

Written 6 December 2026 by DERIVE-SHARED-TICK (`docs\objects-framework\derive\DERIVE-SHARED-TICK.md`, ST-3 and section 10; register row R081 COL10, the Collapse list's question 8). Form: `specs\PRE_PROOF_GATE.md`, last section. Not written in Lean; waits on CHECK-SHARED-TICK, the pre-proof gate run and the author's go.

- **Name:** `extra_site_needs_room` (DERIVE-SHARED-TICK ST-3 (i) to (iii), the time form with no displacement; UNCHECKED).
- **Root and file:** ROOT-L (`LEAN\patterns\`), a file of mathematics only; pure mathematics, for Codex by the division.
- **Inputs (hypotheses, labelled):** `n : ℕ`; `a : Fin (n + 2) → ℝ`; `ha : StrictMono a` (the own collapses of one body, in their order on its own clock: DEFINITION); `μ : ℝ`; `hμ : 0 < μ` (the least passing pure-time step, positive by `class_floor_strict`: carried as a hypothesis here, mathematics only).
- **Output:** `(∃ k : Fin (n + 1), ∃ s : ℝ, a k.castSucc < s ∧ s < a k.succ ∧ μ ≤ s - a k.castSucc ∧ μ ≤ a k.succ - s) ↔ ∃ k : Fin (n + 1), 2 * μ ≤ a k.succ - a k.castSucc`.
- **Anchor:** mathematics. Its reading (DERIVE-SHARED-TICK ST-3): another body's collapse can sit strictly inside a gap of one body's own collapses, at least the least step from both ends, exactly when that gap is at least twice the least step. So where every gap is below twice it (the author's case, msg_1466, every gap equal to it, is one member), the minimum forces every collapse that meets the body in the window to be one of its own collapses; the physics rests on ONE-SEQ (UNTRACED) and MEET, never inside this card.
- **Pseudo code:**
  1. (⟹) intro ⟨k, s, h1, h2, h3, h4⟩; use k; `linarith` from h3 and h4: 2μ ≤ (s − a k.castSucc) + (a k.succ − s) = a k.succ − a k.castSucc.
  2. (⟸) intro ⟨k, hk⟩; use k, a k.castSucc + μ.
  3. a k.castSucc < a k.castSucc + μ by hμ (`lt_add_of_pos_right`).
  4. a k.castSucc + μ < a k.succ: from hk and hμ, a k.succ − a k.castSucc ≥ 2μ > μ (`linarith`).
  5. μ ≤ (a k.castSucc + μ) − a k.castSucc by `le_of_eq` (`ring` / `simp`).
  6. μ ≤ a k.succ − (a k.castSucc + μ): from hk (`linarith`).
- **Mathlib lemmas:** `Fin.castSucc`, `Fin.succ` (found, `Mathlib/Data/Fin/Basic.lean`); `lt_add_of_pos_right` (found); `linarith` (tactic). `ha` is not needed by the proof; it stays as the reading's hypothesis (the writer may drop it and say so, or keep it). No gap.
- **Test case:** possible; worked when it compiles; `docs\objects-framework\derive\scripts\shared_tick_checks.py` line C2 holds the exhaustive members (1 110 sequences of up to three gaps, grid 1/16, μ = 1) and the witness lines.
- **Gate (this deriver's reading):** 1 PASS (mathematics; no question waits); 2 PASS (every n, every sequence, every μ > 0; the 2 is a number the mathematics produces); 3 PASS (ST-3's "exactly when", which carries question 8's answer and R082's route through the chains; taking it away leaves ST-3 (ii) and (iii) unproved); 4 PASS (searched: DERIVE-T's TC-1 to TC-4 and the check's companions, `LeastStep.lean`; nothing states it; not by name in `plan\FROZEN.json` at this writing); 5 PASS (mathematics); 6 PASS; 7 LIKELY; 8 PASS. **Verdict: GO**, pending CHECK-SHARED-TICK and the author's go.
