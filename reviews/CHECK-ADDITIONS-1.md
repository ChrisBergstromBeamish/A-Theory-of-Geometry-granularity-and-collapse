# CHECK-ADDITIONS-1 · the independent check of the additions five fix rounds made beyond their checks' words

**State:** DONE, Sunday 6 December 2026, started 05:17 PST, written 05:36 PST (by `date`). Checker: a Claude agent (Opus), on the project manager's brief of about 05:19 PST and its added item 5 (FIX-DERIVE-GC). Read first: `PHYSICS_RULES.md` items 7 to 14, `PROOF_GATE.md`, template T2 of `specs\THEORY_STEP_BRIEFS.md` (with the series' T1, its eight points), the standing additions of `specs\SERIES_WAVE_1_MESSAGES.md` (where to search; no sub-agents). No sub-agent; no `lake build`; nothing written in `patterns`, `patterns_codex` or `gemini`; no derivation edited; no Downloads folder opened.

TR = `TR\`. L = `LEAN\patterns_codex2\check_additions_1\`.

**Verdicts in one line each.**
1. FIX-DERIVE-C2-FDR, "A3.1 itself keeps the amount Lemma RO needs": **AGREE AFTER CORRECTION** (true on its class; one premise it uses, DMU, is unnamed, and two labels lag).
2. FIX-DERIVE-TICK: TK-8 **AGREE**; the almost-everywhere TK-2 and TK-3 **AGREE** (one equivalence, and strictly wider than before); the blanket sentence that every hypothesis is almost everywhere **AGREE AFTER CORRECTION** (TK-5's Lean keeps `∀ j`).
3. FIX-DERIVE-SHARE-M: INTEG from POS with CB-INSIDE **AGREE** (now in Lean); the 26 notes "another place": **AGREE AFTER CORRECTION** (22 say exactly what the check carried; 4 do not).
4. FIX-DERIVE-RAINBOW-EDGE, the marks of L11 (A1 to A35): **AGREE AFTER CORRECTION** (11 of 18 places exact; 4 marks sit on mathematics that holds without L11, 1 sentence runs the mark past its reading clause, 2 results that rest on L11 carry no mark).
5. FIX-DERIVE-GC: "floor" in 6.1's first bullet **AGREE** (stronger, and carried); the by-hand sentence generalising the A8 witness **AGREE** (now in Lean).

Corrections: **23**, numbered in section 7, each with file, old words (24 old texts, correction 16 having two, each found exactly once: `CHECK-ADDITIONS-1_work\find_old_texts.py`, ALL FOUND ONCE) and new words.

---

## 0. What I computed (my own Lean and script; the fixers' files used only to compare)

- **Lean, L `CheckAdditions1.lean`** (sha256 `645b01e1…a73d`), `lake -d LEAN\patterns env lean CheckAdditions1.lean`, exit 0, `compile_1.log`. `#print axioms`: 16 statements, each `[propext, Classical.choice, Quot.sound]`, no `sorry`:
  - Part A (item 1): `amount_kept_of_total`, `total_of_placing`, `shift_total_keeps_amount` (with its converse), `fourier_shift_across`, `fourier_change_across`.
  - Part C (item 3): `integ_of_pos_inside`, `packet_k_measurable`.
  - Part D, E (item 5): `a8_class_breaks`, `one_point_norm_one`, `one_point_pass_empty`, `no_floor_no_least`, `floor_without_least`.
  - Part F (item 4): `strictly_inside_on_A_surface`.
  - Members, so that no statement is empty (WITNESS; none carries a result): `w_shift_member`, `w_integ_member`, `w_one_point_member` (with `onePointPacket`).
- **Lean, L `TickCopy.lean`** (sha256 `532ae781…e4e6`): an unchanged copy of the fixed `DeriveTick.lean` (sha256 `9a68a4f9…67d4`; identical up to line endings, checked) with my statements appended in their own namespace; same command, exit 0, `compile_tick.log`: 20 statements, each on the three standard axioms, no `sorry`. Mine: `tk2_tk3_iff`, `w_least_step_strict`, `w_null_middle` (with `twoPoint`, `nullMiddlePacket`), `step_top_ae`.
- **Script, TR `reviews\CHECK-ADDITIONS-1_work\check_additions_1.py`** (exact fractions; mpmath at 50 digits): 16 lines, ALL TRUE (`check_additions_1_output.txt`).
- **Text audits:** `diff_share_m_another.py` (word-level difference before and after the fix at every "another place" note; `diff_share_m_another.txt`); `find_old_texts.py` with `old_texts.json`.
- Every statement above is GENERAL (G3): over every number of waves or modes, every mode measure, every measure that is right-invariant, every Form, every sequence. The members use symbols, not chosen numbers, except the indicator of [0, 1] in `w_shift_member` (a member only, listed under G8: W = 0, T = 0, witnesses 4).

---

## 1. FIX-DERIVE-C2-FDR: "for one wave's shift under P13, A3.1 itself keeps the amount Lemma RO needs"

**The addition** (`docs\object-collapse\derive\DERIVE-C2-FDR.md`, section 5, the F4 paragraph, "Where the amounts kept is not an extra premise"; echoed in the F2 paragraph): for S = {A}, every other wave's amount and share kept, under P13 the amounts are the 𝓜̃_X in A's units, whose sum ∫ρ̃ is 𝓜, so A3.1 keeps 𝓜̃_A and Lemma RO applies with no further hypothesis; the check's V36 "λ" is the factor on 𝓜̃_A.

**Premises, audited first.** P13 (UNTRACED); every other wave's amount 𝓜̃_X and share kept (an outcome hypothesis, UNTRACED, d2); A3.1 (AXIOM); law (T)'s totals, ∫ρ̃ = 𝓜 (DERIVED in Document 6 on H-P, HINT); each share p_X = |Ψ_X|²/Q_X of total 1 (DEFINITION, DERIVE-C2 section 2); and, used but not named in DERIVE-C2-FDR, **DMU**: the shares are densities in the grid measure d^d y (DERIVE-C2 section 11, UNTRACED), in which A's share carried by D keeps its total 1. No premise of general relativity enters: the totals are A's, in A's units, and nothing is carried between observers.

**Recomputed.** `shift_total_keeps_amount`: for every finite family of waves, every share family of total 1, every carried D and every right-invariant measure, with every other amount and share kept, the totals agree **if and only if** A's amount is kept, and then the change of the read density is A's shifted part alone, 𝓜̃_A(p_A(· − D) − p_A). `fourier_shift_across` and `fourier_change_across`: for every additive character and every bilinear pairing, that change has transform zero at every frequency w with ⟨D, w⟩ = 0. Script (a1) to (a4): 2000 exact trials; Gaussian shares in two and three distance coordinates, |Δ̂| < 10⁻⁴⁵ on the hyperplane with the amount kept, not zero with it changed, and Δ̂(0) = the change of the total. So under P13 the amount-kept hypothesis of Lemma RO is, for one shifted wave, exactly A3.1: the addition is true, and in fact an equivalence.

**The check's V36.** Its displayed formula carries 𝓜̃_A on both sides, so its "λ = 1" is the factor on 𝓜̃_A, as the fixer reads it; section 4's λ on the rest amount m_A is another quantity, and A3.1 moves it off 1 in general. No conflict.

**Class and labels.** Every number of waves, S = {A}, every D, every d, every share of total 1, under P13 and DMU, with every other wave's amount and share kept. Labels: P13 UNTRACED; the others kept UNTRACED (d2); DMU UNTRACED; A3.1 AXIOM; law (T)'s totals DERIVED on H-P (HINT); the step itself DERIVED (mathematics, Lean Part A). The general lemma (several shifted waves, or the place-by-place reading) keeps its UNTRACED row, as the derivation says.

**Verdict: AGREE AFTER CORRECTION.** Corrections 1 to 3: name DMU and the share totals at the step; update the premise table row and Lemma RO's row in section 1, which still list the amounts kept as UNTRACED with no word of the one-wave case (physics item 9: a derived case left labelled as a hypothesis reads weaker than the mathematics).

---

## 2. FIX-DERIVE-TICK: TK-8 and the almost-everywhere TK-2, TK-3

**TK-8** (`continuous_pure_pairing`, `least_step_attained`, `least_step_strict` in the fixed scratch). The statements compile in my copy on the three standard axioms. `least_step_attained`: for every packet with Q > 0 and every η, a passing delay t₀ gives a passing delay of least |s|: the passing set is closed (the pairing is continuous in the delay, by dominated convergence with the shares as bound) and its part in [−|t₀|, |t₀|] is compact. `least_step_strict`: with (almost) every occupied frequency positive and at most ω_max, and η < 1, that least delay lies strictly above 2·arccos(η)/ω_max. Not empty: `w_least_step_strict` gives a member for every action Q > 0 and every band 0 < ω_lo < ω_hi. Script (b1): random packets with positive frequencies, the least passing delay found by a fine scan lies strictly above the floor; (b2) the band member attains 2·arccos(η)/(ω_hi − ω_lo) to 10⁻⁴⁵. **AGREE.** Class: every packet of `MinimumScale.MS` (every mode type, every mode measure), every η (strict form η < 1), with a passing delay. Labels: mathematics (DERIVED) on A2 (the structure), A3 and A4 (UNTRACED); positivity and the top frequency are hypotheses of the class (GRN-1 for the internal spaces).

**TK-2 and TK-3 almost everywhere.** `tk2_tk3_iff` closes the two into the one statement R2 makes: for every packet with occupied frequencies a.e. in [ω_lo, ω_hi], every mode measure and every η ∈ [0, 1), a pure-time passing step at |t| = 2·arccos(η)/(ω_hi − ω_lo) exists **if and only if** almost every occupied mode sits at an end and E/Q = (ω_lo + ω_hi)/2. And the new form is strictly wider than the old card: `w_null_middle` gives, for every action density and every band, a packet on a two-point mode measure whose modes off the two points (a null set) sit at the band's middle; it meets the a.e. two-ends hypothesis and fails the old one at every occupied mode. **AGREE.** Class: every packet, every mode measure, every band, every η ∈ [0, 1). Labels as TK-8.

**The blanket sentence.** Section 2 (and the Lean module docstring) say that every hypothesis on the occupied modes, the top frequency included, is meant almost everywhere. TK-5's `step_top` (conditional card) still takes its top frequency and CB-INSIDE at every mode (`htop : ∀ j`, `ReadInside c`). Its a.e. form is true: my `step_top_ae` compiles. **AGREE AFTER CORRECTION** (corrections 4, 5): say which Lean carries the a.e. form, or let the writer take `step_top_ae`.

---

## 3. FIX-DERIVE-SHARE-M

### 3.1 INTEG from POS with CB-INSIDE (the INTEG row)

The step: ‖d_j‖/ω_j ≤ ‖p_j‖/ω_j + a_j‖k_j‖/ω_j ≤ 2a_j/C, and ∫a_j dμ = Q; the same bound ‖p_j‖/ω_j ≤ a_j/C gives REG-A's integrability. **Recomputed:** `integ_of_pos_inside`: for every mode measure, every action density a ≥ 0 of finite total, ω_j > 0, POS (‖p_j‖ ≤ a_jω_j/C) and CB-INSIDE (‖k_j‖ ≤ ω_j/C), each almost everywhere, with p and k a.e. strongly measurable in any real normed space: ‖p_j − a_jk_j‖/ω_j is integrable with total at most (2/C)Q, and ‖p_j‖/ω_j with total at most Q/C. `packet_k_measurable`: for a `Packet`, k is measurable by the structure (its projections on the three distance coordinates), so only p's measurability is added, as the row says. Script (c1), (c2): 5000 modes; (c4) the bound 2a_j/C is attained (p_j = −a_jk_j, ‖k_j‖ = ω_j/C); (c3) POS is load bearing: without it the integral can have no bound on a packet of finite action. Member: `w_integ_member`. **AGREE.** Class: every packet on every mode measure with ω_j > 0, POS and CB-INSIDE a.e., p_j measurable (in a space of places other than the packet's three coordinates, k's measurability is a further condition). Labels: POS as P3 (its form ‖p_j‖ ≤ E_j/C uses MOM-SPLIT, IMPORT reduced); CB-INSIDE UNTRACED for a physical packet; the step DERIVED (mathematics). Corrections 6 and 7 change "not yet checked" to the Lean that carries it.

### 3.2 The 26 notes "(Fix N, another place)"

Compared word by word with the check's corrections (`diff_share_m_another.txt`). 22 say exactly what the check carried: lines 12, 16, 70, 71 (twice), 108, 133, 143, 147, 158, 194 (twice), 211, 214, 221 (twice), 224, 247, 248, 263, 276, 295. (At 214, "only in box coordinates" adds "only" to the check's sentence; I read Mathlib: its divergence theorems are the box forms, their `_of_equiv` form and the rectangle forms, so it stands.) Four do not:

- **Line 13, the short answer item 4 (Fix 8, another place): more than the check carried.** It states DB on every boundary mode of every complete packet of finitely many modes "with no premise on light" and drops POS. The carrier, `boundary_group_db`, takes POS as its hypothesis `hpos`; without POS tangential departures of light modes keep every whole (the check's K7a, its objection 20). Correction 8.
- **Line 281, objection 2 (Fix 13, another place): the label narrowed and (L)'s reach widened.** It says the constant is the same "for every reader by (L) (AXIOM)". (L) is a statement about frames at one event; between platforms the sameness is DERIVED (R2). The check's Fix 13 text at R10 says both. Correction 9.
- **Lines 74 and 267 (Fix 14 and 15, another place): less than the check carried.** The check marks the generator premise and the observations as "named from memory" (and the observations "not read at their sources"); the two lines drop it, so a premise and two observations read firmer than their source. Corrections 10 and 11.

**Verdict: AGREE AFTER CORRECTION.**

---

## 4. FIX-DERIVE-RAINBOW-EDGE: the marks of L11

**What L11 carries.** Document 6's reading L11 says one thing: the causal boundary read by a frame is that frame's own surface. A result rests on L11 exactly when it reads the author's words (or the session's option text) about a boundary, or calls a surface a boundary. The statements about own surfaces themselves, about chains, energy factors and the strictly-inside relation, are mathematics (G1 to G7, K1 to K4, I-2, I-5, I-6) and hold without it; the derivation says so itself (RE-P11: "every equation holds without it"; the check's C1: "Every statement of 6.1 made 'with the premise' rests on this reading; G1 to G7 hold without it"). I recomputed the mathematics behind the marked lines without any reading: `strictly_inside_on_A_surface` (φ = f/γ < 1 = Q on A's own surface wherever 0 < f < 1); script (d1) to (d4): in the round class ∫_R^∞ u/r² dr ≥ u(R)/R = Q exactly, equal exactly with no amount outside R, so Q = 1 has no place with f > 0 (3000 exact shell arrangements).

**Each mark of the fixer, against that test.**

| Amendment, place | The marked statement | Rests on L11? | Verdict |
|---|---|---|---|
| A1, state line and closing line | every statement made "with his premise" | yes (scoped to those statements) | exact |
| A2, section 0's fourth block, "so every statement of this block rests on the reading L11" | the block includes "The surface then changes at once and wholly" (G2 (d), (e)), the K3 clause and "the quantum is strictly inside the own surface of every frame it can be with there" (I-6, `A_surface_inside_frames`) | only the readings of his three sentences and "no boundary of any frame" | **mark too wide** (correction 12) |
| A33, section 0, "The exact class of 'you never reach it'" (line 20) | reads his "it" as the own surface | yes | **mark missing** (correction 13) |
| A14, section 3's imports line | "the word 'boundary' in 6.1, and every statement made 'with his premise'" | yes | exact |
| A14, 6.1's head, "Every statement of 6.1 rests on the reading L11" | 6.1 holds G5 (a), (c), G6 with K1, G7, I-2, I-5, I-6 and `fixed_amount_conserved_iff_fdr_zero` | no, for those; the check's C1 limited it to statements "made with the premise" | **mark too wide** (correction 14) |
| A15, 6.1 (i), "Read with L11, the surface changes with the frame exactly where … I ≠ 0" | the own surface's change (G2 with K3) | no; the reading is that this change is the causal boundary's | **mark on mathematics** (correction 15) |
| A18, 6.2's last line | "keeps changing", read as a change with the frame, holds with his premise | yes | exact |
| A21, al-7's second paragraph, first place ("With his premise read as … L11 …, along a quantum's path …: the quantum is on or inside that frame's own surface exactly when φ ≤ Q") | G1, G3, `own_surface_along_quantum_path` | no | **mark on mathematics** (correction 16) |
| A21, second place ("During the journey …": with his premise (L11) it changes …) | reads his sentence | yes | exact |
| A21, third place ("It keeps moving …": with his premise (L11), "you never reach it" holds …) | the reading clause, yes; the clauses after its semicolon (K1's chains, G5 (a)'s energy factor) are mathematics | partly | **exact on the reading, sentence runs past it** (correction 17) |
| A21, fourth place ("keeps changing", read as a change with the frame, holds with his premise (L11)) | reads his words | yes | exact |
| A22, section 9 change 3 | the premise msg_631 names, read with L11 | yes | exact |
| A23, N12's middle sentence | "that picture matches the own surface" | yes | exact |
| A24, section 12 item 5 | which surface "causal boundary" names | yes | exact |
| A26, R6 | "the picture holds for that class" | yes | exact |
| A26, R16 | the derivation and his picture | yes | exact |
| A26, R17 | the session's "no place on its way" read along G7's chains (the option's boundary read as the own surface, RE-P15 with L11) | yes | **mark missing** (correction 18) |
| A28, section 14, For the author | "(2) and (3) are mathematics and hold without the reading" | yes, and the exemption is exact | exact |

So: 11 exact; 4 marks on mathematics that holds without L11 (A2, A14 at 6.1's head, A15, A21's first place), each a weakening under physics item 9 until corrected; 1 sentence that runs the mark past its reading clause (A21's third place); 2 results that rest on L11 with no mark (A33's line, R17), each a premise left unlabelled under physics item 7.

**The same pattern in the check's own words** (not additions of the fixer; applied as the check gave them, so no one has checked them): C36 (6.1 (iii), last bullet), C38 (N13) and C25 (N14) put "with the premise read as L11" in front of own-surface mathematics (I-5, I-6, K3). Corrections 19 to 21.

The other amendments (A3 to A5, A7 to A13, A16, A17, A19, A20, A25, A27, A29, A30, A32, A34, A35) place no mark of L11; each carries a check's result (C-numbered, or K1 to K4) to another place, and I found none that says more or less than its carrier; their mathematics is the check's Lean, which the fixer compiled (I did not recompile it).

**Verdict: AGREE AFTER CORRECTION** (corrections 12 to 21).

---

## 5. FIX-DERIVE-GC (added to this check by the coordinator)

**(a) "floor" in 6.1's first bullet** ("a bounded region and Q = ħ do not imply a floor"). The carrier is GC-4 (ii), `bounded_form_no_floor` with `form_floor_iff`: on every Form whose frequencies are unbounded above, for every Q > 0, C > 0, η ∈ [0, 1) and ℓ > 0, a packet of the Form with action Q passes a step in time alone shorter than ℓ; so no positive lower bound exists over the class. "No floor" is the stronger negative statement: `no_floor_no_least` (no positive floor gives no positive least step) and `floor_without_least` (the converse fails: a positive floor with no least element). So the word says more than "least step", and GC-4 (ii) carries all of it. **AGREE.** Class: every Form with no top frequency (every registered free Form on file, Fix 5), on any domain, every Q > 0 (ħ among them), every η ∈ [0, 1), every C > 0, in time alone. Labels: A3 (the pairing) and A4 (the passing test) UNTRACED; the rest mathematics (DERIVED). Correction 22 only says at the place that the fixer carried Fix 2 there.

**(b) The by-hand sentence that generalises `w_A8_needed`** (4.2: "The class this one sequence stands for is every sequence with two passing lengths at one k and no passing step at another …; every packet whose occupied modes all sit at one point (k, ω) has |A| = 1 at every step, so at every η < 1 it has no passing step."). Recomputed: `a8_class_breaks`: for every sequence of packets on one mode measure, every c and η, two passing lengths at some k₀ and an empty passing set at some k₁ make the right side of `not_nearest_iff` true and its left side false, and the left side of `nearest_forced_iff` true and its right side false. With A8 at every k both equivalences hold, so this class is exactly where they fail. `one_point_norm_one` and `one_point_pass_empty`: every packet with Q > 0 whose occupied modes sit almost everywhere at one point (k₀, ω₀) has ‖A(x, t)‖ = 1 at every step and no passing step at any η < 1 (member: `onePointPacket`, every point with ω₀ ≥ 0). Script (e1): 500 random one-point packets, |A| = 1 to 10⁻⁴⁵. The sentence's "every packet … at one point" is a sufficient condition for an empty passing set, and it claims no more. **AGREE.** Class: as stated, every mode measure, every c, every η (< 1 for the one-point part). Labels: A8 a hypothesis; A3, A4 UNTRACED; the rest mathematics. Correction 23 names the Lean that now carries it.

---

## 6. Unfounded objections to these additions, each with the place that answers it (the standing addition of 6 December, 00:13)

1. "Under P13 the amount kept is still an extra premise." It is A3.1 with the other waves kept, in both directions: `shift_total_keeps_amount` (section 1).
2. "A3.1 sets λ = 1 for the rest amount, against DERIVE-C2-FDR section 4." V36's λ is on 𝓜̃_A; section 4's λ is on m_A (section 1).
3. "The a.e. TK-2 is the old TK-2 restated." `w_null_middle` meets the new one and fails the old one (section 2).
4. "The least step need not exist, so 'strictly below the least step' is empty." `least_step_attained`, and a member for every band, `w_least_step_strict` (section 2).
5. "INTEG from POS is circular, or needs continuity." `integ_of_pos_inside` uses only the two bounds and measurability (section 3.1).
6. "Marking every statement of 6.1 with L11 is harmless caution." It puts G5, G6 with K1, I-2, I-5 and I-6 under a reading they do not use: a weakening under physics item 9 (section 4).
7. "'floor' weakens 'least step'." It strengthens it: `no_floor_no_least`, `floor_without_least` (section 5).
8. "One witness `pkA8` cannot stand for a class." `a8_class_breaks` proves the whole class (section 5).

---

## 7. Corrections for the next round (file, place, old words → new words; why)

**DERIVE-C2-FDR.md** (TR `docs\object-collapse\derive\`)

1. Section 5, the F4 paragraph. Old: "under P13 the amounts are the 𝓜̃_X in A's units, whose sum ∫ρ̃ is 𝓜 (section 2), so A3.1 itself keeps 𝓜̃_A and the lemma applies with no further hypothesis" → New: "under P13 the amounts are the 𝓜̃_X in A's units, whose sum ∫ρ̃ is 𝓜 (section 2; each share of total 1, and A's share carried by D keeps its total in the grid measure d^d y in which the shares are densities, DMU, DERIVE-C2 section 11, UNTRACED), so A3.1 itself keeps 𝓜̃_A and the lemma applies with no further hypothesis on A's amount (CHECK-ADDITIONS-1, Lean `shift_total_keeps_amount`: with every other amount and share kept, A3.1 holds exactly when 𝓜̃_A is kept)". Why: DMU is used and unnamed (physics item 7); the equivalence is the full strength.
2. Section 10. Old: "| Amounts kept in Lemma RO | the shifted waves' amounts kept by the outcome | UNTRACED (d2) | Lemma RO |" → New: "| Amounts kept in Lemma RO | the shifted waves' amounts kept by the outcome | UNTRACED (d2); for one shifted wave with every other wave's amount and share kept, under P13 with DMU, DERIVED from A3.1 and law (T)'s totals (section 5, the F4 paragraph; CHECK-ADDITIONS-1) | Lemma RO |". Why: a derived case left labelled UNTRACED reads weaker than the mathematics (physics item 9).
3. Section 1, Lemma RO's row. Old: "the amounts kept (UNTRACED, d2) |" → New: "the amounts kept (UNTRACED, d2; for S = {A} under P13 with DMU, from A3.1 with every other wave kept: section 5) |". Why: as 2.

**DERIVE-TICK.md and its scratch Lean**

4. TR `docs\object-granularity\derive\DERIVE-TICK.md`, section 2, "Occupied mode". Old: "is meant almost everywhere: it holds for almost every occupied mode, which for a finite or countable family with `Measure.count` is every occupied mode." → New: "is meant almost everywhere: it holds for almost every occupied mode, which for a finite or countable family with `Measure.count` is every occupied mode. TK-1 to TK-4 and TK-8 carry this in the scratch Lean; TK-5's `step_top` still takes its top frequency at every occupied mode and CB-INSIDE at every mode, and its almost-everywhere form compiles as CHECK-ADDITIONS-1's `step_top_ae`." Why: the sentence was wider than the Lean.
5. `LEAN\patterns_codex2\derive_tick\DeriveTick.lean` (and its copies), module docstring. Old: "(the window, the band, the two ends, the top, positivity, zero wavenumbers) is now almost⏎everywhere" → New: "(the window, the band, the two ends, the top, positivity, zero wavenumbers) is now almost⏎everywhere in TK-1 to TK-4 and TK-8 (`step_top`, TK-5, keeps `∀ j`; its a.e. form is CHECK-ADDITIONS-1's `step_top_ae`)". (⏎ is the file's line break.) Why: as 4.

**DERIVE-SHARE-M.md** (TR `docs\collapse-minimum-step\derive\`)

6. Section 2, the INTEG row. Old: "| INTEG | ∫‖p_j − a_jk_j‖/ω_j dμ finite (every finite packet) | HYPOTHESIS (mathematics) | R6 (the vector measure M), REG-A under MOM-SPLIT *(Fix 4; and the fix's own step, by hand, not yet checked:" → New: "| INTEG | ∫‖p_j − a_jk_j‖/ω_j dμ finite (every finite packet; every packet on POS with CB-INSIDE) | HYPOTHESIS (mathematics); DERIVED on POS with CB-INSIDE | R6 (the vector measure M), REG-A under MOM-SPLIT *(Fix 4; and the fix's own step, checked by CHECK-ADDITIONS-1, Lean `integ_of_pos_inside` with `packet_k_measurable`: every mode measure, ω_j > 0, POS and CB-INSIDE almost everywhere, p_j measurable; ∫‖d_j‖/ω_j dμ ≤ 2Q/C and ∫‖p_j‖/ω_j dμ ≤ Q/C:". Why: the step is checked; the label follows its carrier.
7. The "Fixed" paragraph. Old: "One addition of the fix itself, not from the check, by hand and not yet checked: INTEG, and REG-A's integrability, follow from POS with CB-INSIDE (section 2, INTEG row)." → New: "One addition of the fix itself, not from the check: INTEG, and REG-A's integrability, follow from POS with CB-INSIDE (section 2, INTEG row); checked by CHECK-ADDITIONS-1, in Lean." Why: as 6.
8. The short answer, item 4. Old: "and for every mode on the causal boundary of every complete packet of finitely many modes, shared read velocities included, with no premise on light (the check's `boundary_group_db`;" → New: "and for every mode on the causal boundary of every complete packet of finitely many modes on POS (every reader reads each mode at an energy that is not negative), shared read velocities included, with no premise on light (the check's `boundary_group_db`, whose hypothesis `hpos` is POS;". Why: POS is load bearing (K7a); the note said more than the check carried.
9. Section 13, objection 2. Old: "here the constant is the same for every reader by (L) (AXIOM) and every whole is derived the same" → New: "here the constant is the same for every reader at a place by (L) (AXIOM) and on every platform clock (R2, DERIVED), and every whole is derived the same". Why: as the check's Fix 13 at R10; (L) is about frames at one event, and between platforms the sameness is derived.
10. R10. Old: "carried in established physics from energy and momentum as the generators of translations with one ħ, IMPORT; *Fix 14, another place*" → New: "carried in established physics from energy and momentum as the generators of translations with one ħ, named from memory, IMPORT; *Fix 14, another place*". Why: the check's words carry the provenance.
11. Section 12, For the author. Old: "and such observations exist (de Broglie, Compton), but none is on file. *(Fix 14 and 15, another place.)*" → New: "and such observations exist (de Broglie, Compton; named from memory, not read at their sources), but none is on file. *(Fix 14 and 15, another place.)*". Why: as 10.

**DERIVE-RAINBOW-EDGE.md** (TR `docs\gr-doc11-beyond\derive\`)

12. Section 0, the fourth block's head (A2). Old: "so every statement of this block rests on the reading L11), the mathematics gives:" → New: "so every statement of this block that reads his words, or calls a surface a boundary, rests on the reading L11; the statements about own surfaces it uses, G2 (d), (e), K3 and I-6, are mathematics and hold without it), the mathematics gives:". Why: a mark on mathematics weakens it (physics item 9).
13. Section 0, line 20 (A33). Old: "- **The exact class of \"you never reach it\"** is the chains with φ < Q at every moment;" → New: "- **The exact class of chains along which the quantum is never on the own surface of the frame it is with** is the chains with φ < Q at every moment (mathematics, G7); read with Document 6's L11 (the boundary is the frame's own surface; his words do not carry it), it is the exact class of \"you never reach it\";". Why: the reading of his "it" rests on L11 and carried no mark (physics item 7).
14. 6.1's head (A14). Old: "Every statement of 6.1 rests on the reading L11, Document 6's reading of his words, which this derivation takes; his words (msg_631, msg_1121) do not carry it (section 6, above). G1 to G7 hold without it." → New: "Every statement of 6.1 that reads his words or the session's, or calls a surface a boundary, rests on the reading L11, Document 6's reading of his words, which this derivation takes; his words (msg_631, msg_1121) do not carry it (section 6, above). The statements of 6.1 about own surfaces, chains and energy factors (G2 (d), (e) with K3; G5 (a), (c); G6 with K1; G7; I-2, I-5, I-6; `fixed_amount_conserved_iff_fdr_zero`) are mathematics and hold without it, as G1 to G7 do." Why: as 12; it returns to the check's C1 scope.
15. 6.1 (i), fourth bullet (A15). Old: "Read with L11, the surface changes with the frame exactly where the change of frame has I ≠ 0" → New: "Read with L11, the causal boundary (the frame's own surface) changes with the frame exactly where the change of frame has I ≠ 0 (that the own surface changes exactly there is G2 with K3, mathematics, with no reading)". Why: the mark belongs on the reading.
16. al-7's second paragraph, first place (A21). Old: "> With his premise read as Document 6's L11 (the reading this derivation takes; his words do not carry it), along a quantum's path, the frame it is with at each moment being an observer at its place, on a platform or in any motion below C (a chain of 3.8): the quantum is on or inside" → New: "> Along a quantum's path, the frame it is with at each moment being an observer at its place, on a platform or in any motion below C (a chain of 3.8), with no reading of any surface as a boundary: the quantum is on or inside"; and Old: "the surface depends on the frame through φ alone ( `own_surface_along_quantum_path`, Lean proof to come)." → New: "the surface depends on the frame through φ alone ( `own_surface_along_quantum_path`, Lean proof to come). With his premise read as Document 6's L11 (the reading this derivation takes; his words do not carry it), that surface is the quantum's causal boundary at each moment." Why: G1, G3 hold without L11. (Two old texts, each found once.)
17. al-7's second paragraph, third place. Old: "and the whole sentence along those of them whose clock rate keeps changing; such chains exist, with a surface that only recedes," → New: "and the whole sentence along those of them whose clock rate keeps changing. With no reading, such chains exist, with a surface that only recedes,". Why: K1's chains and G5 (a)'s energy factor do not rest on L11.
18. Section 13a, R17 (A26). Old: "today's mathematics gives the second exactly along the never-reached chains of G7, each frame below C," → New: "today's mathematics gives the second exactly along the never-reached chains of G7 (with the option's boundary read as the own surface: L11 with RE-P15), each frame below C,". Why: the reading of the session's sub-clause rests on L11 and carried no mark.
19. 6.1 (iii), last bullet (the check's C36). Old: "  - So, with the premise read as L11: at every place of that radius with 0 < f < 1 (none in the round class) the own surface of the frame the photon is with lies elsewhere, and near Z every frame holds the photon strictly inside its own surface (I-5)." → New: "  - So, with no reading: at every place of that radius with 0 < f < 1 (none in the round class) the own surface of the frame the photon is with lies elsewhere, and near Z every frame holds the photon strictly inside its own surface (I-5); with the premise read as L11, none of those places is a causal boundary of the photon's frame." Why: as 12; the check's own words.
20. Section 9, N13 (the check's C38). Old: "Proposed, inserted before it: With the premise he named, read as Document 6's L11, at every place of that radius where 0 < f < 1 the quantum is strictly inside the own surface of every frame it is with, so that place is not its frame's boundary" → New: "Proposed, inserted before it: At every place of that radius where 0 < f < 1 the quantum is strictly inside the own surface of every frame it is with; so, with the premise he named read as Document 6's L11, that place is not its frame's boundary". Why: as 19.
21. Section 9, N14 (the check's C25). Old: "It gains: \"with his premise read as Document 6's L11, the own surface of the frame the quantum is with changes exactly where" → New: "It gains: \"with his premise read as Document 6's L11, the causal boundary of the quantum (the own surface of the frame it is with) changes exactly where". Why: as 15.

**DERIVE-GC.md** (TR `docs\collapse-minimum-step\derive\`)

22. 6.1, first bullet. Old: "(a bounded region and Q = ħ do not imply a floor; *Fix 2*)" → New: "(a bounded region and Q = ħ do not imply a floor; *Fix 2, carried here by the fixer beyond the check's three places; "floor" is the stronger statement: no positive floor gives no positive least step, and not conversely, CHECK-ADDITIONS-1 `no_floor_no_least`, `floor_without_least`*)". Why: the note should say whose step it is.
23. 4.2, "A8 at every k cannot be dropped". Old: "so at every η < 1 it has no passing step. `pkA8` is a test that the class is not empty; it carries nothing (G8)." → New: "so at every η < 1 it has no passing step (in Lean: CHECK-ADDITIONS-1's `a8_class_breaks`, `one_point_norm_one`, `one_point_pass_empty`). `pkA8` is a test that the class is not empty; it carries nothing (G8)." Why: the by-hand sentence is now carried.

---

## 8. Not yet understood (exact)

- Lemma RO with amounts moved among several shifted waves, or under the place-by-place reading (DERIVE-C2-FDR section 8 item 9): unchanged by this check.
- Whether the al-7 release text should keep each "with his premise" sentence whole or split its reading from its mathematics is the next consistency pass's choice of form; corrections 16 and 17 give one form that is exact.

## 9. For the author

Nothing is asked. Told: (1) under P13, one wave's centre shift keeps its own amount by conservation alone, so the roundness lemma needs no extra outcome premise there; (2) the least tick step is now proved to exist and to lie strictly above π/ω_max for every packet whose frequencies are all positive; (3) the momentum premise POS with the read-inside premise gives the integrability the mode-by-mode result needs, for every packet; (4) in the rainbow derivation, seven places put the reading L11 (the boundary is the frame's own surface) where it does not belong or leave it out where it does, and 10 corrections place it exactly; nothing in the mathematics changes; (5) "a bounded region and Planck's constant do not imply a floor" is stronger than "no least step", and is carried.

**Unreviewed laws and imports the checked additions rest on:** P13, the outcome hypotheses (d2) and DMU (UNTRACED) for item 1; A3 and A4 (UNTRACED) for items 2 and 5; MOM-SPLIT (IMPORT, reduced) through POS's form, and CB-INSIDE (UNTRACED) for item 3; L11 (HINT on his words, Document 6's reading) and RE-P15 (UNTRACED) for item 4. None is general relativity's.

## 10. Files

- This report: TR `reviews\CHECK-ADDITIONS-1.md`.
- TR `reviews\CHECK-ADDITIONS-1_work\`: `check_additions_1.py`, `check_additions_1_output.txt` (16 lines, ALL TRUE); `diff_share_m_another.py`, `diff_share_m_another.txt`; `find_old_texts.py`, `old_texts.json`, `find_old_texts_output.txt` (24 old texts of the 23 corrections, each found once).
- L: `CheckAdditions1.lean`, `compile_1.log`; `TickCopy.lean` (the fixed `DeriveTick.lean`, unchanged, with my statements appended), `TickCopy_base.lean` (the copy as taken), `compile_tick.log`.
