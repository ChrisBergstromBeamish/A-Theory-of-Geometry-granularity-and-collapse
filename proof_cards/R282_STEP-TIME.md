# R282 STEP-TIME: the function card

Written by PRE-PROOF-GATE-W1, Sun Dec  6 16:54:34 PST 2026 (by `date`; the 2026 Laptop), from `reviews/MIN-CHAIN-BATCH-B.json` (verdict WRITE) and the gate `specs/PRE_PROOF_GATE.md`. One card per statement: a later run updates this file in place and says what changed. The prover and the Lean writer start FROM this card: its pseudo code goes, word for word, into the theorem's docstring above the statement, and the proof follows its steps; a step that cannot be followed is reported against the card (msg_1463).

**Updated in place by HOLD-DERIVE-G, Sun Dec 6 2026, between 20:39 and 20:55 PST (by `date` at both ends; the 2026 Laptop),** from the derivation `docs/granularity-the-grain/derive/DERIVE-STEP-TIME.md` (unchecked; its independent check is next). **What changed:** the gate's test said "Either outcome is a result: the bound, or a general class of passing steps with a displacement whose time part is below τ_O"; the derivation gives the second, stronger than asked: on SUCC-OPT and NEAREST, every step of every packet whose modes share one frequency (in the frame that moves with the particle, registry 2.2 v0.10) has time part exactly zero. So the proposed `step_time_floor` (t_k ≥ τ_O for every step) is false on a whole class and is withdrawn; this card now carries the general counterexample and the exact bound that does hold. Both are compiled in scratch (`LEAN\patterns_codex2\hold_derive_g\StepTime.lean`; standard axioms only). Checks 1, 6 and 7 move from HOLD to PASS; check 2 records the REWRITE.

**Updated in place by FIX-HOLD-G, Sun Dec 6 2026, from 21:43 PST (by `date`; the 2026 Laptop),** from the independent check `reviews/CHECK-HOLD-G.md` (its sections 3, 6 and 7). **What changed:** (a) is now the general theorem `nearest_of_time_invariant_options` with `nearest_common_frequency_no_time_part` as its call ([Fix C4]); hSucc's label ([Fix C3], msg_1489); the member at q > 0, `standing_facts_pos` ([Fix C1]); the checker's compiled statements are below (a), verbatim, and were compiled again by FIX-HOLD-G (`LEAN\patterns_codex2\fix_hold_g\StepTimeCheck.lean`, the same sha256 `767a499013abc2ce443808411047c6f052095ad9f98339f8414628de747b5c1c`, from `LEAN\patterns` with `lake env lean`: no error, no `sorry`, each theorem on `propext`, `Classical.choice`, `Quot.sound` only); the gate line below carries the check's re-gate. (b) unchanged. Copy before the fix: `R282_STEP-TIME.before_fix.md`.

**Gate verdict: REWRITE (the row's statement is false: ST-1) → GO for the rewrite** (LIKELY: compiled in scratch). **Re-gate (CHECK-HOLD-G, section 7):** (a) **REWRITE of the row confirmed → GO**: the general theorem `nearest_of_time_invariant_options` (every set of options closed under setting the time part to zero; every step an option and of least combined length among them ⟹ every time part zero) with `nearest_common_frequency_no_time_part` as its call; both compiled with proofs, standard axioms only. (b) `time_part_bound` **GO**, ONE-LINE (written only if a page states it), as the card; compiled with proof.

## (a) [Fix C4] `nearest_of_time_invariant_options` (the general theorem), with `nearest_common_frequency_no_time_part` as its call (the general counterexample; replaces `step_time_floor`)

- **Name:** [Fix C4] nearest_of_time_invariant_options (the general theorem); nearest_common_frequency_no_time_part (its call), with its steps `pairing_common_frequency`, `pairing_norm_common_frequency`, `pass_common_frequency`, and `nearest_common_frequency_length`
- **Root and file:** ROOT-L; `minimum-scale/MinimumScale/` beside `LeastStep.lean` (a new file importing `MinimumScale.LeastStep`).
- **Inputs (hypotheses, labelled):**
  - cfg : ℕ → Space × ℝ, the collapse's successive configurations; Pk : ℕ → Packet μ, the packet before each step (MATH; any mode measure)
  - Ω : ℕ → ℝ with ∀ k j, (Pk k).ω j = Ω k: each packet's modes share one frequency, read in the frame of registry 2.2 v0.10 (MATH; the class)
  - 0 < c (the comparison speed, C)
  - hSucc: ∀ k, cfg (k+1) − cfg k ∈ Pass (Pk k) η ([Fix C3] SUCC-OPT: its comparison, the wave with itself shifted in space and time, is the author's reading (a) of entry 2.7 (msg_1489, HINT; not yet in the registry); that the options are exactly the passing translates of the packet before the step stays UNTRACED, since "(b) is also true" adds a comparison with the configuration before the collapse, which can be a different wave. ST-1 holds for every set of options closed under setting the time part to zero (`nearest_of_time_invariant_options`), so also with a comparison of form (b) added whenever each packet has one frequency (`nearest_with_both_comparisons`, on the checker's form `crossPairing`, UNTRACED, on FLAT-STEP); Pass is A4, UNTRACED, at η = 0 the literal reading of registry 2.7)
  - hNear: Nearest c η cfg Pk (NEAREST, registry 2.2, the author's axiom)
  - [Fix C4] For the general theorem: Opt : ℕ → Set (Space × ℝ), the options at each step; hinv: with a step, Opt k holds the step with the same space part and time part zero; hSucc: every step an option; hNear: every step of least combined length among the options; 0 < c. (In the call, Opt k = Pass (Pk k) η, and hinv is `pass_iff_time_zero` for one common frequency.)
- **Output:** ∀ k, (cfg (k+1) − cfg k).2 = 0, and d c (cfg (k+1) − cfg k) = ‖(cfg (k+1) − cfg k).1‖. [Fix C4] Of the general theorem: ∀ k, (cfg (k + 1) − cfg k).2 = 0.
- **The checker's compiled statements, verbatim** ([Fix C4], [Fix C1]; `reviews/CHECK-HOLD-G_work/lean/StepTimeCheck.lean`, namespace `CheckHoldG.StepTime`, `import MinimumScale.LeastStep`, `open MeasureTheory`, `open MinimumScale.MS MinimumScale.MS.LeastStep`, `variable {ι : Type*} [MeasurableSpace ι] {μ : Measure ι}`; proofs in that file):

```lean
/-- **ST-1 in its general form (the checker's).** For every set of options at each step that,
with a step, holds the step with the same space part and time part zero, a history whose every step
is an option and of least combined length among the options has every time part zero. -/
theorem nearest_of_time_invariant_options (cfg : ℕ → Space × ℝ) (Opt : ℕ → Set (Space × ℝ))
    {c : ℝ} (hc : 0 < c) (hinv : ∀ k, ∀ s ∈ Opt k, ((s.1, (0 : ℝ)) : Space × ℝ) ∈ Opt k)
    (hSucc : ∀ k, cfg (k + 1) - cfg k ∈ Opt k)
    (hNear : ∀ k, ∀ s ∈ Opt k, d c (cfg (k + 1) - cfg k) ≤ d c s) :
    ∀ k, (cfg (k + 1) - cfg k).2 = 0 := by
```

```lean
/-- **Card R282 (a), `nearest_common_frequency_no_time_part`**, as the card states it. -/
theorem nearest_common_frequency_no_time_part (cfg : ℕ → Space × ℝ) (Pk : ℕ → Packet μ)
    {c η : ℝ} (hc : 0 < c) (Ω : ℕ → ℝ) (hΩ : ∀ k j, (Pk k).ω j = Ω k)
    (hSucc : ∀ k, cfg (k + 1) - cfg k ∈ Pass (Pk k) η) (hNear : Nearest c η cfg Pk) :
    ∀ k, (cfg (k + 1) - cfg k).2 = 0 ∧ d c (cfg (k + 1) - cfg k) = ‖(cfg (k + 1) - cfg k).1‖ := by
```

```lean
/-- The member at a positive action (the checker's restatement): Q = q > 0, so the pairing's zero
at the step comes from the phases, not from Lean's 0/0 = 0. -/
theorem standing_facts_pos {q Ω κ c : ℝ} (hq : 0 < q) (hΩ : 0 ≤ Ω) (hκ : κ ≠ 0) (hc : 0 < c)
    (hin : c * |κ| ≤ Ω) :
    0 < (standing q Ω κ hΩ).Q ∧ (standing q Ω κ hΩ).E = q * Ω ∧
    (standing q Ω κ hΩ).ReadInside c ∧
    (((Real.pi / (2 * κ)) • (EuclideanSpace.single 0 1 : Space), (0 : ℝ)) ∈
      Pass (standing q Ω κ hΩ) 0) := by
```
- **Anchor:** registry 2.2 (NEAREST and its frame); registry 2.7 (η = 0); A3.1, A3.4 (the translate keeps the packet's energy and momentum).

### Pseudo code (numbered steps: include / call / step / GAP)

1. include `MinimumScale.LeastStep` (`Pass`, `d`, `Nearest`; `Packet.pairing`, `Packet.phasor`, `Packet.phasor_norm`).
2. step `pairing_common_frequency`: with ω j = Ω, P.pairing x t = phasor(−Ωt)·P.pairing x 0 (unfold `pairing`, `phase`; pull the constant phasor out of the integral by `integral_const_mul`; `Complex.exp_add`).
3. step `pairing_norm_common_frequency`: ‖P.pairing x t‖ = ‖P.pairing x 0‖ (`norm_mul`, `phasor_norm`).
4. step `pass_common_frequency`: s ∈ Pass P η ↔ (s.1, 0) ∈ Pass P η.
5. [Fix C4] call `nearest_of_time_invariant_options` (the general theorem) with Opt k = Pass (Pk k) η and its hinv from step 4; its own step: for the step s taken at k, (s.1, 0) passes (hSucc, step 4); hNear gives ‖s.1‖ + c|s.2| ≤ ‖s.1‖; so c|s.2| ≤ 0 and, with c > 0, s.2 = 0.
6. step `nearest_common_frequency_length`: d c s = ‖s.1‖.
7. call `standing_facts` (in the same file) for nonemptiness, [Fix C1] for every q > 0 (`standing_facts_pos`): the two-mode packet with wave vectors ±κe₀, frequency Ω, coefficients √(q/2) has Q = q, E = qΩ, CB-INSIDE for c|κ| ≤ Ω, and ((π/(2κ))e₀, 0) ∈ Pass P 0.

**Mathlib lemmas:** `MeasureTheory.integral_const_mul`, `Complex.exp_add`, `norm_mul`, `mul_eq_zero`, `abs_eq_zero`; for `standing_facts`: `MeasureTheory.integral_count`, `Fin.sum_univ_two`, `PiLp.norm_single`, `inner_smul_left`, `inner_smul_right`, `Complex.exp_mul_I`, `Real.cos_pi_div_two`, `Real.sin_pi_div_two`. All found and used: the scratch file compiles.

**Test case (is it possible to do; how to tell that it worked):** done in scratch: `lake -d LEAN\patterns env lean StepTime.lean` prints only the axioms lines (`propext`, `Classical.choice`, `Quot.sound`). Negative control: packets whose frequencies spread wider than 2Cκ take pure-time steps (DERIVE-STEP-TIME step 6; script (b)), where `pure_time` gives the time floor.

## (b) `time_part_bound` (what does bound the time part of every passing step)

- **Inputs:** a packet P; a step (x, t); 0 < c, 0 < P.Q, 0 < P.E, η < 1; ‖P.pairing x t‖ ≤ η (A4); P.ReadInside c (CB-INSIDE, UNTRACED).
- **Output:** (1 − η)·P.Q/P.E − ‖x‖/c < |t|.
- **Pseudo code:** 1 call `ms25_strict` (LeastStep.lean:71); 2 divide by c (field arithmetic).
- **Chance and verdict:** ONE-LINE from `ms25_strict` (compiled in scratch); written only if a page states it.

**The floor itself** stays `least_step_bound` (LeastStep.lean:356, on file; the combined length above ℓ_O) and `pure_time` (Pairing.lean:265, a step with no displacement): called, not rewritten.

**SPEC card:** No SPEC card (`granularity-the-grain` 3.6 (iii), Appendix B item 6).

## The eight checks (after the derivation)

| Check | Result | Reason |
|---|---|---|
| 1 Questions answered | PASS | The derivation is written (DERIVE-STEP-TIME); premises: NEAREST and its frame (registry 2.2 v0.10, the author's), A4 at η (UNTRACED; at 0 registry 2.7's literal reading), SUCC-OPT (UNTRACED), carried as hypotheses in the statement. |
| 2 General | FAIL for the row's statement (REWRITE); PASS for (a) | The row's "every collapse step takes at least τ_O" is false on the class of one frequency (ST-1, every observer at rest relative to the packet; ST-4). (a) holds for every history of such packets, every c, every η; (b) for every packet. |
| 3 On the chain | PASS | granularity-the-grain 3.6 (iii), Appendix B item 6. |
| 4 Not already proved | PASS | `common_frequency` (Pairing.lean:246) gives the pure-time half (‖pairing 0 t‖ = 1); nothing gives ST-1. |
| 5 Anchor | PASS | Registry 2.2, 2.7; A3.1, A3.4. |
| 6 Function card | PASS | Above, compiled. |
| 7 A good chance it works | PASS | LIKELY: done in scratch. |
| 8 Not weaker, not one objection | PASS | The rewrite states the counterexample at full strength and keeps the true floors on file. |
