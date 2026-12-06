# DERIVE-ODDS · `wf-born-rule`: the odds of the Collapse, in the general case

**State:** DONE, Friday 4 December 2026, 12:42 PST (by `date`); its one round of editing DONE, 15:16 PST (by `date`): the corrections K1 to K23 of `reviews\CHECK-ODDS.md` and its strengthenings P1, P3 and P4 applied by `history\edit_odds_2026-12-04\apply.py` (log `apply_log.txt` beside it; the files as they were before the round in its `before\` folder). THEORY_COMMON read; GR_PROMPT.md read. All four items derived in the general case; 17 statements (C1, C2, C3, C5, C6 with instances, two lemmas of C7) compile in scratch on the three standard axioms and replay in the kernel checker (`scripts\lean\compile.log`, rerun in the edit round); the check's probes P1 to P4 likewise (`reviews\check_odds_scripts\CheckOddsProbes.lean`); each card split into its pure-mathematics core and its physics statement, both compiled and replayed (section 9.1). Next: FREEZE of C1, C2, C3, C5, C6, C7, C8. No file outside `docs\wf-born-rule\derive\` and the edit round's folder changed.

**Brief:** WAVE3 "DERIVE-ODDS" (template T1; source `docs\wf-born-rule\SPEC.md`, Part T, cards C1 to C6, list (a) items DERIVE-ODDS and DERIVE-SQ). **Read** (about 3 400 lines; large files by headings and the parts named): THEORY_COMMON and its read-first list (PREMISE_RULE, PROOF_GATE, the Iron Man protocol, WORDS, COMMON_RULES "Words", the article template, GR_PROMPT); T1; the WAVE3 section; the SPEC whole; `CurvedOdds.lean` lines 1 to 677 (ODDS-1 to ODDS-5; the headline by its docstring), `OddsForm.lean`, `OddsJoin.lean`, `Chances.lean`, `DefinedOptions.lean`, `Targets.lean`, `Basic.lean` (the action, by grep); the reports `ODDS_CurvedOdds.md` sections 3 to 8 and Appendix D, `ODDS-JOIN\REPORT.md` sections 3 to 6 and Appendix D, the CFO README Part 4; B24 v0.2 whole; II-P lines 429 to 553 (E1 to E11); the object files v0.1 (Collapse: layer 1, COL-1 to COL-28; Granularity: layer 1, GRN-2, GRN-40, GRN-OPT; Geometry: the ten lines, GEO-X-19, GEO-X-20); SECONDARY v0.6 EP-11; PRINCIPLES v0.6 C3; RETIRED RC-1, RC-3, RC-12; registry 2.1 to 2.4. `library\objects_candidate\CHECK-OBJ.md` does not exist (checked 12:12 PST), so the object files used are AX's v0.1 files, as the brief says.

**What this file is.** A working derivation (not a page), in the general case: every finite set of options, every wave, every filter, every rulers and every metric, every arrangement of bodies (through the rulers it gives each place), every local law of physical volume, every free motion of the class named. Nothing is approximated. No number enters a load-bearing step except inside a transitive argument where it is required (PROOF_GATE G3), each such place marked.

---

## 0. The question, the author's words, what is settled

**The question** (WAVE3, DERIVE-ODDS; the author, 2 December 2026, msg_1058: "Good. Let's settle the math. This is high priority."): settle in mathematics (1) C1 and C2, higher curvature gives higher odds and the odds are the share of physical volume, for every rulers; (2) C5, the three chance premises of the Collapse's own odds reduced to CHANCE-LOCAL with registry entry 2.1; (3) C6, REGION-ACTION reduced to ACTION-AT-PLACE, and ACTION-AT-PLACE tried from the Collapse and Granularity as the object files define them; (4) DERIVE-SQ, whether the free body's motion between collapses (B24) can take the place of the imported Schrödinger equation (LT-P16) in the derivation of the square.

**The author's setup, in his words** (each a HINT; quoted as on file):

- 13 November 2026 (msg_55, as the SPEC quotes it): "Geometry weights the dice, and granularity removes some values from the dice … Collapse rolls the dice."
- 27 November 2026 (msg_697): "Correct. Also, remeber that it's hapenning on curved space which means there's a greater change that it will happen in an area a curved space. This is the reason the probability density function is the square of the wave funtion. This was in our relativity document, but it might have gotton lost."
- 30 November 2026 (msg_933): "The odd some something happenning is 1 by definition."
- 1 December 2026 (msg_962): "if collapse happens on space that has uneven cuvature, there is a higher probability it favours the higher curvature. Overlaps cause higher curvature. So, we NEED an overlap."; (msg_991): "We already calculated the odds, but we can made this more explicit. It's a result of the forces, and how curvature causes this. We need to link to the lean proof."; (msg_994): "The odds are in the forces document on github. It's where we show that the probability is greater in curved space then flat space. ... The lean proof is fundamental to everything in the forces section."
- 4 December 2026 (THEORY_COMMON 2a): "The agents will see this immediately when it starts the work. The higher the curvature, the more likely the collapse. We've already discussed this. We need to refernce the existing work before the agent continues."
- On the Collapse (registry 2.1, msg_955): "Collapse obeys conservation." and "We might want to put a note saying "How collapse works is out of scope of this document"."
- On the motion between collapses (9 November 2026, as B24 v0.1 quotes him, `B24_MATH_v0.1.md` line 17; not in the archive folders): "I think the wave functions expand, but let's check the math."

**Settled, cited, never asked again** (THEORY_COMMON 2a): the odds of the Collapse follow the curvature; the higher the curvature, the more likely the collapse. The existing work this file builds on: `CurvedOdds.lean` (ODDS-1, ODDS-2), `OddsForm.lean`, `OddsJoin.lean`, `Chances.lean`, `DefinedOptions.lean`, and their reports. What 2a lists as tasks inside the settled entry (P-AA-SAMPLE, P-WAVE-KEPT, the three chance premises, the join under REGION-ACTION, every curvature entering) is what sections 2 to 4 do.

**The Collapse's workings stay out of scope** (registry 2.1): nothing below says which option is drawn or how. The odds are a result (msg_991), not the workings.

---

## 1. The results, item by item

| Item | What is shown, in the general case | Carried by | Rests on (labels in section 6) |
|---|---|---|---|
| 1, C2 | The odds of every option are its share of physical volume read on its WHOLE metric γ_i (the wave's own curvature and every other body's together): P_i = √det γ_i · v0_i / Σ_j √det γ_j · v0_j, for every metric, every rulers, every number of distance coordinates. The product "own factor × local factor" is a theorem of the determinant for every γ and every rulers h: √det γ = √det(h⁻¹γ) · √det h. P-AA-ISO is not needed; it is the instance γ = λ²h. | `vol_split`, `odds_from_local_rulers` (scratch, section 9) | C2-G: P-AA-SAMPLE, or (C3 with C6) REGION-ACTION. C2 (the odds p w): also OWN-ON-RULERS, which as written (own_i · v0_i = V p_i) is P-WAVE-KEPT in readings (2.5) with E9 read on the local rulers |
| 1, C1 | For every two arrangements of curvature (any two families of physical volumes on the same options), an option's odds rise exactly when its physical volume grows by a larger ratio than the total: P′_i > P_i ⟺ Σvol′/Σvol < vol′_i/vol_i. With the wave's share kept, in the local factors: ⟺ Σpw′/Σpw < w′_i/w_i. With K = ln w, odds_i = p_i e^{K_i}/Σ_j p_j e^{K_j}, and ln vol_i = ln own_i + K_i + ln v0_i: the own and the local factors add in the logarithm. Only the ratios of the local factors enter: multiplying every w_j by one nonzero number leaves every option's odds unchanged, so on SA-4's form the odds need only the integrals of f · dr between the options' places, and the observer at infinite distance drops out. `odds_gt_flat_iff` (w = 1), the SPEC's C1 (w′ = w off i, as an equivalence: strict ⟺ the other options carry volume), and every `curved_*` result but `curved_odds_sub_flat` (an exact difference, whose general form is `volumeOdds_sub`, 2.3) and every `slower_clock_*` result are instances. | `share_lt_share_iff`, `odds_lt_odds_iff`, `volumeOdds_const_mul` (CHECK-ODDS P3), `volumeOdds_sub` (the exact difference, 9.1), instances `flat_instance`, `odds_strictMono_general` | mathematics; read as the Collapse's odds on item 1's premises; the comparison with the share without other bodies on P-WAVE-KEPT |
| 1, readings | P-WAVE-KEPT restated in readings (RC-1): the ratio of a cell's physical volume with the wave to its volume on the other bodies' rulers, read by the observer on a platform there, is the ratio the wave's own motion gives it with every local factor 1. Its alternative (the wave's physical volume itself kept) makes w cancel. Both readings keep "more physical volume, higher odds" (C1 on vol); they differ only in whether the other bodies' factor enters vol. | section 2.5 | the motion beside other bodies (list (b), A4) decides between them |
| 2, C5 | SUM-ONE (for every wave cut into parts, the chances of the parts' outcomes add to one; registry 2.1 with the additivity of exclusive outcomes, in CHANCE-LOCAL's form) gives ChanceMerge and ChanceCertain as THEOREMS; with ChanceNonneg (the definition of a chance) every chance is its part's share. Of the three chance premises only CHANCE-LOCAL is left; SUM-ONE also rests on the exclusivity of the outcomes (Part 3, `one_unit_outcome_is_placement`, on FIBRE-DATA and its leaves, UNTRACED). The reduction is exact: SUM-ONE over waves is equivalent to ChanceMerge with ChanceCertain (`sumOneWaves_iff`), so `ChanceRule_goal` is equivalent to SUM-ONE with ChanceNonneg. | `sumOne_of_waves`, `chanceMerge_of_sumOne`, `chanceCertain_of_sumOne`, `chance_eq_share_of_sumOne`; the converse `sumOneWaves_iff` (CHECK-ODDS P1); `chanceRule_goal_iff` (9.1) | CHANCE-LOCAL (UNTRACED; the form of COL-7 (a)), registry 2.1, two DEFINITIONS; exclusivity (Part 3, UNTRACED leaves) |
| 3, C6 | ACTION-AT-PLACE ⟹ REGION-ACTION with c = 1/V, and REGION-ACTION ⟹ ACTION-AT-PLACE up to one common factor (the odds do not see it): equivalent for the odds. ACTION-AT-PLACE is two statements: ONE-READING (the part's action and the option's physical volume are one reading, the second V times the first) and P-WAVE-KEPT. REGION-ACTION needs ONE-READING only. An action read at any place is the same number for every observer on a platform (A3.2 with the clock rate's definition). From the object files: Granularity's packet action (GRN-2) with Parseval gives ONE-READING's action half for a part that is a wave's restriction to a region; the files do not define an option as a place, the part at a place, or a wave over the places of M3,1. | `regionAction_of_oneReading`, `regionAction_of_actionAtPlace`, `actionAtPlace_of_regionAction`; section 4 | not yet understood: OPT-PLACE, PART-RESTRICT, WAVE-ON-PLACES (section 4.4) |
| 4, DERIVE-SQ | B24's motion takes LT-P16's place, on one added condition: for every motion that keeps the wave's norm and spreads every admitted wave to zero peak intensity (B24's free motion with rest energy; Schrödinger's free motion too), every measurable local law G of physical volume with a constant positive finite total and a ratio G(n)/n with a limit at zero intensity (REG0) is G(n) = Vn, V > 0. Without REG0, the same motion gives c₋n ≤ G(n) ≤ c₊n (c± the lower and upper limits of G(n)/n at zero), and on SQ-D's class as written REG0 cannot be dropped: a class of dilations keeps the norm, spreads every wave and keeps the total of a G that is not V·n (5.6). E1 to E9's own steps do not run under B24's motion as written: the Gaussian family is not closed, so the Abel inversion has nothing to invert, and the analytic kernel is not established for B24's motion. | `square_from_dispersion` (card C7; its lemmas `total_near_of_faint`, `leading_coeff_eq` in scratch); the decay lemma DISP-B24 (section 5.5); without REG0, the counterexample `total_kept_by_dilation` (CHECK-ODDS P4; card C8) | LT-P17a, LT-P17b (UNTRACED), REG0 (UNTRACED, new), B24's G1 to G6 with O through G3 (labels as B24 gives them) |

Proofs reported under the gate (G8): N = 8 general cards (C1, C2, C3, C5, C6 written in their general form; C4 unchanged; C7 new; C8, the counterexample of 5.6, new in the edit round: CHECK-ODDS P4), S = 0, W = 0, T = 1 (the numerical check of section 5.8, a toy calculation, not load bearing, listed to the author).

---

## 2. Item 1: C1 and C2, for every rulers

### 2.1 The objects

- **Options.** A finite set ι (every finite set). In this item an option i is read as a cell: a set B_i of places labelled by the chart of the observer of the calculation, A. The chart is the domain of an integral, never a reading (RC-1). What an option is in general is Granularity's, GRN-OPT ("to define"); section 4.4 says what this item needs from it.
- **Chart volume** v0_i > 0: the chart measure of B_i (a label of the integral, not a reading).
- **The whole metric at option i**, γ_i: a symmetric positive-definite d × d matrix (d distance coordinates; three is the case the author allows, and every statement below holds for every d). It is what the observer on a platform at option i reads on its rulers when the wave is there: the curvature the wave's own volume gives and the curvature of every other body, together. Which γ an arrangement gives is not used: every statement holds for every γ.
- **The local rulers at option i**, h_i: symmetric positive-definite, the rulers the other bodies give the place, without the wave's own volume. Which h an arrangement has: Document 6 (`bridge_between_two_places`; for an arrangement that is not round, the author's f · dr method, THEORY_COMMON 2a); every statement below holds for every h.
- **Physical volume of option i**: vol_i = √det γ_i · v0_i. **Local factor**: w_i = √det h_i. **The wave's own factor relative to the local rulers**: own_i = √det(h_i⁻¹ γ_i).
- **The odds**: `odds p w i = p_i w_i / Σ_j p_j w_j` (ROOT-G `Proofs.Odds.odds`; ROOT-L `volumeOdds`, the same formula by `rfl`, `OddsForm.lean`).

### 2.2 C2: the odds are the share of physical volume on the whole metric

**Theorem C2-G.** For every finite ι, every family of metrics γ_i and chart volumes v0_i > 0: on P-AA-SAMPLE (P_i = vol_i/Σ_j vol_j), P_i = √det γ_i · v0_i / Σ_j √det γ_j · v0_j. This is P-AA-SAMPLE with vol_i written out; it holds for every metric. On REGION-ACTION and the chance premises (sections 3, 4) P-AA-SAMPLE is a theorem: with every option passing, `sampling_of_region_action`; for every filter, with the share restricted to the passing options, `filtered_odds` and C3. C2-G is then a theorem on those.

Each vol_j is read by the observer on a platform at option j, and the sum adds these readings with no conversion: that is part of P-AA-SAMPLE's content (UNTRACED). Under ONE-READING the sum is a sum of actions, which 4.3 shows are the same number for every observer on a platform.

**Theorem VOL-SPLIT (the product of the volume factors is mathematics).** For every d, every metric γ and every rulers h with det h > 0:

  √det γ = √det(h⁻¹γ) · √det h.

*Proof.* det γ = det(h · h⁻¹γ) = det h · det(h⁻¹γ), with det h > 0; take square roots (√(xy) = √x √y for x ≥ 0). ∎ (Lean: `vol_split`, every d.)

So vol_i = own_i · w_i · v0_i for every metric: the physical volume is the wave's own factor relative to the local rulers times the local factor, with no condition on γ. The product form of the physical volume, the own factor times the local factor, is mathematics for every metric (SPEC 3.6 (7) as worded). What CurvedOdds D.3 asks besides, the join of the wave's own ruler with the local rulers, is now the premise OWN-ON-RULERS (UNTRACED), as section 8, item 3 says. **P-AA-ISO is not needed:** it is the instance γ = λ²h, where own = λ^d (Lean: `iso_instance`, every d; `iso_on_local_rulers` is its d = 3 statement).

**Theorem C2 (the SPEC's card, in its general form).** For every finite ι, every d, every γ_i, h_i with det h_i > 0, every V > 0: on P-AA-SAMPLE, with vol_i = √det γ_i · v0_i and OWN-ON-RULERS (own_i · v0_i = V p_i), every option's chance is P_i = odds p (√det h) i.

*Proof.* VOL-SPLIT gives vol_i = (own_i · v0_i) · w_i = V p_i w_i (`PhysVolOfOption`); then `odds_eq_share_of_physical_volume` (equivalently `volumeOdds_eq_vol_share`). ∎ (Lean: `odds_from_local_rulers`.)

What OWN-ON-RULERS says: the wave's own volume factor, read relative to the local rulers, is E9's V|ψ|² integrated over the cell, p_i = ∫_{B_i}|ψ|² on the chart (with |ψ|² constant on the cell, or as the cell's integral). Its label is that of E9 read on the local rulers (LT-P17 on the local rulers, UNTRACED) with P-WAVE-KEPT for which ψ (section 2.5). The SPEC's input "λ_i³ v0_i = V p_i" is its instance γ = λ²h.

**Instance (I), every rulers of SA-4's form** (along the force dx/f, across unchanged): w = 1/f (`held_volume_factor`); with the bridge, 1/f(P) = exp(W/C²) toward the observer at infinite distance (`bridge_between_two_places`), W/C² the curvature integrated along a path (wf-curvature 3.3). Common specific cases, solved by C2 with no proof of their own: `odds_from_held_geometry` (h = `heldMetric`, γ = λ²h); `held_odds_eq_clock_odds`.

### 2.3 C1: the higher the curvature, the more likely the collapse

**Theorem C1-G (any two arrangements of curvature).** For every finite ι, every two families a, a′ of physical volumes on the options (a_j, a′_j ≥ 0), every option i with a_i > 0, and positive totals:

  a_i/Σ_j a_j < a′_i/Σ_j a′_j ⟺ (Σ_j a′_j)/(Σ_j a_j) < a′_i/a_i.

*Proof.* Cross-multiply by the positive totals and by a_i: both sides are a_i · Σa′ < a′_i · Σa. ∎ (Lean: `share_lt_share_iff`.)

In words: an option becomes more likely exactly when its physical volume grows by a larger ratio than the total physical volume does. With a = vol, this is the settled entry in its general form: every curvature (the wave's own and every other body's) enters through vol_i = √det γ_i · v0_i, and more physical volume at an option, against the rest, is higher odds. It holds for every metric and does not need P-WAVE-KEPT.

**C1 on the odds p w** (the wave's share p kept, the local factor changed from w to w′, p_i > 0, w_i > 0, positive totals):

  odds p w i < odds p w′ i ⟺ (Σ_j p_j w′_j)/(Σ_j p_j w_j) < w′_i/w_i.

(Lean: `odds_lt_odds_iff`; a = p w, a′ = p w′, and p_i cancels.) With K_j = ln w_j: odds p w i = p_i e^{K_i}/Σ_j p_j e^{K_j}. On SA-4's form, K_j = W_j/C², with W_j the integral of f · dr between place j and infinite distance (the SPEC's 3.2 (I); `bridge_between_two_places`): the odds are the wave's share weighted by the exponential of the integrated curvature. Only the differences K_i − K_j enter: multiplying every local factor by one nonzero number leaves every option's odds unchanged (`volumeOdds_const_mul`, CHECK-ODDS P3). On SA-4's form w_i/w_j = f_j/f_i = exp((W_i − W_j)/C²), with W_i − W_j the integral of f · dr between the two places (`bridge_between_two_places`): the observer at infinite distance drops out of the odds, and no place is singled out. The rise is ΔK_i > ln(Σ_j p_j w′_j / Σ_j p_j w_j): the option's integrated curvature must grow by more than the logarithm of the growth of the wave's mean factor.

**Instances (common specific cases; no proof of their own).**

| Case on file | Substitution | Result |
|---|---|---|
| `odds_gt_flat_iff` (ODDS-2, general form) | w = 1 everywhere, w′ = w | odds above the flat share ⟺ w_i above the wave's mean factor Σpw/Σp (`flat_instance`) |
| SPEC card C1, `odds_strictMono_general` | w′ = w off i, w_i < w′_i | strict rise ⟺ Σ_{j≠i} p_j w_j > 0 (an equivalence; the SPEC's card is its "⟸" half) |
| `curved_odds_gt_flat` | w = 1, w′_j = 1 off i, w′_i > 1 | strict rise when the wave has a share elsewhere |
| `curved_odds_sub_flat` | w = 1, w′_j = 1 off i, in the exact difference odds p w′ i − odds p w i = p_i(w′_i S − w_i S′)/(S S′), S = Σ_j p_j w_j, S′ = Σ_j p_j w′_j (the first line of C1's cross-multiplication; its general statement `volumeOdds_sub`, 9.1) | its formula; C1 gives only the sign |
| `curved_odds_strictMono` | w_j = w′_j = 1 off i | as the SPEC's C1 |
| `curved_region_odds_gt_flat` | the region S and its complement as two options, p_S = Σ_S p_j, w_S = Σ_S p_j w_j / Σ_S p_j (the region's odds are the sum of its options' odds, which is its share of Σ_S p w) | the region's odds above its flat share ⟺ w_S above the wave's mean factor |
| `slower_clock_greater_odds`, `slower_clock_odds_rise`, `held_rulers_favour_slower_clock` | w = 1/f on SA-4's form | the slower clock has the greater odds |

### 2.4 Every curvature enters

By VOL-SPLIT, vol_i = own_i · w_i · v0_i for every γ: the curvature the wave's own volume gives (own_i, E9's V|ψ|² read on the local rulers) and the curvature the other bodies make (w_i) both enter the physical volume for every γ, as THEORY_COMMON 2a states it, and C1-G orders the odds by it. They enter the odds as separate factors on P-WAVE-KEPT (2.5), under which the odds are odds p w; under MEASURE-KEPT the other bodies' factor cancels from the odds at the moment of the collapse (2.5). With the logarithms, ln vol_i = ln own_i + K_i + ln v0_i: they add.

### 2.5 P-WAVE-KEPT, restated in readings

RC-1 asks that the "share per grid cell" be restated in readings. In readings:

- **The cell** B_i is a set of places labelled by A's chart: the domain of an integral, not a reading.
- **Reading 1**, by the observer on a platform at option i: the volume of B_i on its rulers without the wave's own volume, w_i · v0_i (the rulers h_i).
- **Reading 2**, by the same observer: the volume of B_i with the wave there, √det γ_i · v0_i.
- **The ratio** own_i = Reading 2 / Reading 1 = √det(h_i⁻¹γ_i), a ratio of two readings of one observer.

**P-WAVE-KEPT (readings):** own_i · v0_i = V p_i, with p_i = ∫_{B_i}|ψ|² d(chart) and ψ the wave as its own motion gives it with every local factor 1: the other bodies multiply the cell's volume by their factor and leave the ratio the wave gives the cell unchanged. Then vol_i = V p_i w_i (C2).

**The alternative on file (MEASURE-KEPT; II-P line 536, "|ψ_h|² dV_h = |ψ_0|² dV_0"):** the wave's physical volume of the cell itself is kept, √det γ_i · v0_i = V p_i. Then vol_i = V p_i, and w cancels from the odds (own_i = V p_i/(w_i v0_i)).

**What each gives.** Under both, C1-G holds on vol: more physical volume, higher odds. Under P-WAVE-KEPT the other bodies' curvature raises the odds where w_i exceeds the wave's mean factor (`odds_gt_flat_iff`); under MEASURE-KEPT it does not enter the odds at the moment of the collapse, and only the wave's own curvature does. Which holds turns on the motion of the wave beside other bodies (list (b) of the SPEC; the author's question A4): nothing on file carries a wave from one place and time to another beside other bodies (B24 §6 gap 3; AP1). Not yet understood: which of the two the motion beside other bodies gives. No law is offered.

---

## 3. Item 2: C5, the chance premises

### 3.1 The objects

The Collapse's odds (COL-7 (a), `DefinedOptions.lean`): odds(o) = h(action(B_o)/Σ_{o′} action(B_{o′})), with action x = Σ_j |x_j|² (GRN-2; GT eq. (1)), B_o the part at option o after the filter. The function h is one function for every wave, every partition and every filter: that is CHANCE-LOCAL's form, built into the definition. The three premises on file (`Chances.lean`, UNTRACED): ChanceMerge (h(p + q) = h p + h q for p, q ≥ 0, p + q ≤ 1), ChanceNonneg (0 ≤ h p on [0, 1]), ChanceCertain (h 1 = 1).

### 3.2 SUM-ONE

**SUM-ONE (waves).** For every k, n and every wave b : Fin k → Fin n → ℂ cut into k parts, with a positive total action: Σ_l h(action(b_l)/Σ_m action(b_m)) = 1.

What it is made of, each at its label:
- **Registry 2.1** (the collapse occurs; the author, 30 November 2026: "The odd some something happenning is 1 by definition."): the chance that some outcome occurs is 1.
- **The outcomes are exclusive and exhaustive**: for one unit, the whole unit lands in exactly one part (Part 3, `one_unit_outcome_is_placement`, on its leaves, FIBRE-DATA among them).
- **The chances of exclusive outcomes add** (DEFINITION of a chance).
- **CHANCE-LOCAL** (UNTRACED): the chance of the outcome in which part l receives the whole is h of the part's share alone, the same h for every wave and partition.

### 3.3 The derivation

**Step 1 (every family of shares is a wave's).** For every k and every s : Fin k → ℝ with s ≥ 0 and Σs = 1, the wave b_l = (√s_l) (one component) has action(b_l) = s_l and total 1. So SUM-ONE (waves) gives SUM-ONE (shares): Σ_l h(s_l) = 1 for every family of shares. Uses: the class of the Lean statement (every wave b), mathematics. (Lean: `sumOne_of_waves`.)

**Step 2 (ChanceCertain is a theorem).** The family with one part, s = (1): h(1) = 1. Uses: Step 1. (Lean: `chanceCertain_of_sumOne`.)

**Step 3 (ChanceMerge is a theorem).** For p, q ≥ 0 with p + q ≤ 1, the families (p, q, 1 − p − q) and (p + q, 1 − p − q) both add to one, so h(p) + h(q) + h(1 − p − q) = 1 = h(p + q) + h(1 − p − q), and h(p + q) = h(p) + h(q). Uses: Step 1 and CHANCE-LOCAL's form (h is one function: the same value h(1 − p − q) for the remainder in both families). The numbers of parts used here (one, two, three) sit inside this transitive argument only, which needs exactly them (PROOF_GATE G3). (Lean: `chanceMerge_of_sumOne`.)

**Step 4 (h(0) = 0).** ChanceMerge at p = q = 0. Uses: Step 3.

**Step 5 (every chance is its part's share).** ChanceMerge, ChanceNonneg and ChanceCertain give h(p) = p on [0, 1] (`additive_unit_interval_linear`, on file: additivity fixes the rational points, nonnegativity makes h monotone, monotonicity fixes the rest). Uses: Steps 2, 3 and ChanceNonneg (DEFINITION: a chance lies in [0, 1]). (Lean: `chance_eq_share_of_sumOne`.)

**Result C5.** On SUM-ONE (registry 2.1 with exclusivity and the additivity of exclusive outcomes, in CHANCE-LOCAL's form) and the definition of a chance, `chance_eq_share` holds; ChanceMerge and ChanceCertain are theorems, not premises. This is stronger than the SPEC's card C5, whose input was ChanceMerge with SUM-ONE: ChanceMerge is no longer an input. The SPEC's card is an instance (it adds a hypothesis that is now proved). The reduction is exact (CHECK-ODDS P1, `sumOneWaves_iff`): SUM-ONE over waves is equivalent to ChanceMerge with ChanceCertain, so `ChanceRule_goal` (ChanceMerge, ChanceNonneg and ChanceCertain, `Targets.lean`) is equivalent to SUM-ONE with ChanceNonneg (`chanceRule_goal_iff`, 9.1). SUM-ONE says exactly what the two premises say, no more and no less.

### 3.4 What is left: CHANCE-LOCAL

CHANCE-LOCAL is the form of the Collapse's odds as COL-7 (a) defines them: odds(o) = h(share of o). The object files define the odds in this form; none derives why the chance of an outcome depends on its part's share alone, and not on its place, its rulers, the other parts or the filter. Equivalent statement: two outcomes whose parts have equal shares have equal chances, in every wave and partition. Not yet understood: CHANCE-LOCAL from the three objects (the goal `ChanceRule_goal`, now reduced to it). Read with section 4: on ONE-READING the share of a part's action is its share of physical volume, so CHANCE-LOCAL is then "equal physical volumes are equally likely to hold the outcome" (the second paper's Section 11, HINT until rebuilt). No law is offered.

---

## 4. Item 3: C6, REGION-ACTION and ACTION-AT-PLACE

### 4.1 The reduction, both ways

- REGION-ACTION (`RegionAction c b vol`): c > 0 and action(b_i) = c · vol_i for every option i.
- ACTION-AT-PLACE (SPEC card C6, UNTRACED): action(b_i) = p_i w_i, the part's action at option i is its squared norm there on the local rulers.
- With vol_i = V p_i w_i (`PhysVolOfOption`, V > 0):

**(a) ACTION-AT-PLACE ⟹ REGION-ACTION with c = 1/V** (Lean: `regionAction_of_actionAtPlace`).
**(b) REGION-ACTION with any c ⟹ action(b_i) = (cV) · p_i w_i**: ACTION-AT-PLACE up to the common factor cV (Lean: `actionAtPlace_of_regionAction`).

The odds are ratios, so the common factor drops out: for the odds the two are the same statement. With C3 (`odds_join_iff_filtered`: for every filter, the Collapse's odds are odds p̃ w exactly when each passing part's action is one positive multiple of its physical volume), on ACTION-AT-PLACE the Collapse's odds are odds p̃ w for every filter, and a region's odds are Σ_B|ψ|²w/Σ|ψ|²w (`region_odds`).

### 4.2 What ACTION-AT-PLACE is made of: ONE-READING and P-WAVE-KEPT

Let a_i be the integral, over option i, of the squared canonical wave on the rulers of the observer on a platform at option i (the wave's canonical form: the one whose squared modulus integrates to Granularity's packet action, GRN-2).

- **ONE-READING:** the part's action at option i is a_i, and the option's physical volume is V · a_i (E9 read on the same rulers, the same wave).
- **P-WAVE-KEPT** (readings, section 2.5): a_i = p_i w_i.

**Theorem C6-G (ONE-READING gives REGION-ACTION, for every rulers and every wave).** If action(b_i) = a_i and vol_i = V a_i, V > 0, then REGION-ACTION holds with c = 1/V. (Lean: `regionAction_of_oneReading`; (a) is its instance a_i = p_i w_i.)

So REGION-ACTION does not need P-WAVE-KEPT: under MEASURE-KEPT as well, the action and the volume read on one rulers from one wave stand in the ratio 1/V. REGION-ACTION's content is ONE-READING; P-WAVE-KEPT only decides whether a_i is p_i w_i (other bodies raise the odds) or p_i (they do not). Under ONE-READING the volume half is E9 read on the local rulers (vol_i = V a_i); with P-WAVE-KEPT (a_i = p_i w_i) it is C2's OWN-ON-RULERS, and with MEASURE-KEPT (a_i = p_i) MEASURE-KEPT's volume: REGION-ACTION then adds nothing to the premises vol already rests on except the action half.

### 4.3 An action read at any place is the same number for every observer on a platform

**Derivation.** A3.2: an energy E read at a place comes to f · E in the units of A, f the clock rate there. A time read there, dτ, is dt = dτ/f of A's time (the clock rate's definition, Geometry ten lines 0.8: dτ = f dt). An action is an energy times a time (Q = Σ_j|b_j|², E = Σ_j ω_j|b_j|², so |b_j|² has the units of E/ω): in A's units it is (f E)(dτ/f) = E dτ, and a frequency read there, ω, is f ω in A's units, so E/ω is unchanged. ∎ Uses: A3.2 (the conversion by f; GR_PROMPT section 4) and the clock rate's definition. Only observers on platforms are used; observers in motion are not treated here.

So the actions of parts read at different places, each by the observer on a platform there, add in one observer's units, and the denominator Σ action of the Collapse's odds is well defined. (On file: GRN-26 of `OBJECT_GRANULARITY_v0.1.md`, H_t/ω_t = Q on every clock dτ = f dt, DERIVED for a complete packet of one frequency, no Lean. The derivation above extends it to every packet, mode by mode, on the reading that the conversion by f acts on each mode's energy and frequency. It is a step inside C6's physics proof, not a proof of its own.)

### 4.4 ACTION-AT-PLACE tried from the Collapse and Granularity as the object files define them

What the files give:

1. **The packet action** (GRN-2, Granularity's: Q = Σ_j |b_j|², b_j = √(Iω_j) a_j; DERIVED on spin A1 to A3, UNTRACED inputs; for spin, GRN-40: Q = −I_s Im∫Φ̄Φ_τ dμ = Σ_j|b_j|²). The Collapse's action of a part is this action of the part's coefficients (`action`, `Basic.lean`).
2. **Parseval (mathematics).** If the b_j are the coefficients of a wave ψ in an orthonormal basis of L²(μ) for a measure μ, then Σ_j |b_j|² = ∫|ψ|² dμ; for the restriction 1_B ψ to a region B, its coefficients b_j^B give Σ_j |b_j^B|² = ∫_B |ψ|² dμ.
3. **A3.2 for the action** (4.3): the action read at the option is the action in A's units.

So: if (OPT-PLACE) option i is a region B_i of the places of M3,1, (PART-RESTRICT) the Collapse's part at option i is the restriction of the wave's canonical form to B_i, and (WAVE-ON-PLACES) there is a wave ψ over the places of M3,1, with its canonical form, whose modes are orthonormal for the physical volume μ read on the local rulers (μ = √det h · d(chart)), then 1 to 3 give action(b_i) = ∫_{B_i}|ψ|² dμ = a_i: ONE-READING's action half is a theorem. With the volume half (E9 read on the local rulers, vol_i = V a_i; with P-WAVE-KEPT it is OWN-ON-RULERS, 4.2), REGION-ACTION follows by C6-G, and with P-WAVE-KEPT, ACTION-AT-PLACE.

What the files do not give (each checked in the file):
- **OPT-PLACE.** GRN-OPT: "What an option is: to define (DA T-10)". On file, two definitions (`Routes.options`: endpoints with no external coordinate; "a cell of the flat reference map", retired as a reading by RC-1). ODDS-JOIN gap 4: "`Routes` has no external coordinate; `PositionSquareLaw` is unused".
- **WAVE-ON-PLACES.** The Geometry's waves are on the fibres: "A space at x: (K_{a,x}, g_a, dμ_a, V_a, 𝓑_a); φ_{a,x} : K_{a,x} → V_a" (ten lines 0.4), each Form's action S_a and measure dμ_a on its internal space (0.5). No object file writes a wave over the places of M3,1, its modes, or the measure of the places on which its action is taken. B24 and II-P use one ("one value at each place (internal values left out)"; "the fixed correspondence to a flat reference map"): readings, not the object files' definitions.
- **PART-RESTRICT.** The Collapse's bins are "disjoint comparisons of one registered wave" over labels (`filteredBin`); no file says that the part at a place is the wave's restriction there, nor whether the restriction is taken of the canonical form or of the Form's φ (they differ: the map φ ↦ √(Iω)φ is not local in the place).

**Verdict for item 3.** ACTION-AT-PLACE does not follow from the object files as they stand. It follows, with REGION-ACTION, from GRN-2, Parseval and A3.2 once OPT-PLACE, PART-RESTRICT and WAVE-ON-PLACES are defined as named, together with the volume half (E9 read on the local rulers; with P-WAVE-KEPT it is OWN-ON-RULERS, and gives the form p_i w_i). **Not yet understood, exactly:** what the Collapse's part at a place of M3,1 is: the option as a region of M3,1 (GRN-OPT), the part there as the restriction of a wave over the places, and that wave with its measure (WAVE-ON-PLACES). Under these, REGION-ACTION is a theorem and adds no premise beyond the volume half (OWN-ON-RULERS with P-WAVE-KEPT). Nothing here derives which option is drawn or how (registry 2.1).

---

## 5. Item 4: DERIVE-SQ, B24's motion in place of LT-P16

### 5.1 What E1 to E9 take from LT-P16

The SPEC's 3.1 (card C4) states E1 to E9: on LT-P17a (J = G(|ψ|²) at every place, moment and preparation of the class), LT-P17b (0 < ∫J < ∞, the same at every moment of each evolution) and LT-P16 (the class holds Schrödinger's free motion ∂_Tψ = (iκ/2)Δψ, κ = ħ/μ, μ = E₀/C², of normalized Gaussians of every width and of smooth compactly supported radial plateaux of every height), G(n) = Vn for every n ≥ 0. From LT-P16 the argument takes exactly:

- (i) **E2:** the Gaussian family is closed under the motion (a Gaussian intensity stays Gaussian and reaches every larger width); with locality, two packets at a common width give one common V;
- (ii) **E3 to E6:** the Gaussian integral identity and its Abel inversion: G(n) = Vn almost everywhere on (0, ∞), for every measurable G;
- (iii) **E8:** the explicit kernel makes the evolved intensity real analytic, so the exceptional set of (ii) has zero volume at t > 0, and the plateau (E7) gives G(b₀) = Vb₀ at every b₀ (E9);
- (iv) the motion keeps the norm (modulus-one multiplier).

### 5.2 B24's motion, at its labels

B24 v0.2 (9 November 2026; a working file older than the v0.6 axioms, so its results D1 and D2 are HINT until rebuilt here, THEORY_COMMON 2a; derived there for one body alone on continuous space, on G1 to G6): on continuous space and time, for a free body (the motion the same at every place and moment, G2), each Fourier component keeps its size and its phase turns at ω(k) = √(C²|k|² + ω₀²) (D1, D2). Its premises as B24 labels them: G1 (the running is linear; a reading, UNTRACED), G2 (the same at every place and moment; a reading, UNTRACED), G3 (a free body keeps its momentum, A3.4 read onto the wave's momentum odds through B24's odds premise O; a reading, UNTRACED), G4 (p = ħk; UNTRACED until read at a primary source: B24 gives it as observed, "from memory; still to be read at the source"), G5 (every frame valid: HINT, the author's words as B24 quotes them, a law on the law list; the phase the same in every frame: a reading, UNTRACED), G6 (the Lorentz form of special relativity: IMPORT; B24 anchors it on observations named in the Introduction, not read at a primary source), O (the author's, HINT, "Sure, as long as this agrees with the math."; read as the momentum odds being the components squared: UNTRACED reading). "The form needs G1 to G6 and D1 and D2 only"; G7 and G8 are not used here. ω₀ > 0 for a body with rest energy (its value E₀/ħ needs G7; only ω₀ > 0 is used below).

Note, exactly: D1's "each component keeps its size" uses G3, which uses O read as a square for the momentum odds. The route below derives the square for the physical volume of places; it uses from B24 only that the norm is kept (iv) and that the wave spreads (5.4). It is not circular in mathematics (the momentum odds are not the position volume), but the route rests, through D1, on a reading that puts a square on the momentum odds. A carrier of (iv) without O: Granularity's packet action kept by the free running for every wave (Σ_k|λ(k, t)|²|b_k|² = Σ_k|b_k|² for every b forces |λ(k, t)| = 1); the Geometry file states it as "Free evolution between collapses, every space" (GEO-X-20), with Lean named only for internal Forms; no object file writes M3's modes (4.4, WAVE-ON-PLACES).

### 5.3 Where E1 to E9 stop under B24's motion

- (i) fails: ω(k)t is not a quadratic function of k, so the motion has no scaling symmetry (ω₀ sets a scale) and a Gaussian does not stay Gaussian. In general: the Fourier transform of a complex Gaussian wave is a complex Gaussian; multiplied by e^(−iω(k)t), whose exponent is not quadratic in k, it is not one, so the evolved wave is not a complex Gaussian. The toy calculation of 5.8 illustrates that its intensity is not a Gaussian intensity either; it carries nothing.
- So (ii) has no integral identity to invert.
- (iii) is not established for B24's kernel here.
- (iv) holds (R1 of B24, by Plancherel).

So E1 to E9, as written, do not run on B24's motion. A different route does, on one added condition.

### 5.4 The theorem SQ-D: the square from any norm-keeping motion that spreads

**The class.** 𝒜: a motion U_t on waves of the d distance coordinates (three is the allowed case), and the admitted initial waves, containing every normalized radial smooth compactly supported wave. Two properties of the motion:
- **NORM:** ∫|U_tψ|² = ∫|ψ|² for every admitted ψ and every t;
- **DISP:** for every admitted ψ, sup_x |U_tψ(x)|² → 0 as t → ∞.

**Theorem SQ-D.** For every measurable G ≥ 0 on [0, ∞), on LT-P17a and LT-P17b over 𝒜 and REG0 (G(n)/n → V as n → 0⁺, V finite): V > 0 and G(n) = Vn for every n ≥ 0.

*Proof.*
1. **G(0) = 0.** An admitted wave of compact support has n = 0 on a set of infinite volume; LT-P17b (∫J < ∞) forces G(0) = 0. (As E7's first line.)
2. **Every admitted wave has total V.** Fix an admitted ψ, n_t = |U_tψ|², ∫n_t = 1 (NORM). Given δ > 0, REG0 and step 1 give ε > 0 with |G(y) − Vy| ≤ δy on [0, ε]. By DISP, sup n_t ≤ ε for t large; then |∫G(n_t) − V| ≤ ∫|G(n_t) − Vn_t| ≤ δ∫n_t = δ (Lean: `total_near_of_faint`, on any measure space). LT-P17b: ∫G(n_t) = ∫G(n_0). So |∫G(n_0) − V| ≤ δ for every δ > 0: ∫G(n_0) = V.
3. **Every admitted profile.** For a radial smooth compactly supported intensity m ≠ 0 (m = |φ|²), put λ^d = ∫m; the wave φ(λx) is admitted and normalized, and its intensity m(λx) has ∫G(m(λx))dx = λ^{−d}∫G(m) (change of variables). By step 2, ∫G(m) = V∫m.
4. **Plateaux of every radius.** For b > 0 and every R > 0, let φ_R(x) = √b · σ(|x| − R), σ smooth, 1 on (−∞, 0], 0 on [1, ∞) (smooth, radial, compactly supported). In three distance coordinates, with m_R = |φ_R|²:
   ∫G(m_R) = (4π/3)R³ G(b) + 4π∫₀¹ G(bσ(u)²)(R + u)² du, and ∫m_R = (4π/3)R³ b + 4πb∫₀¹ σ(u)²(R + u)² du.
   Both are cubics in R (the shell integrals are finite, being parts of the finite totals). Step 3 makes them equal up to the factor V at every R > 0, so their leading coefficients agree: G(b) = Vb (Lean: `leading_coeff_eq`; the four values of R it uses sit inside this transitive argument only). In d coordinates the ball's volume is a multiple of R^d and the shell a polynomial of degree d − 1 in R; the same leading-coefficient step gives G(b) = Vb (Mathlib's `integral_fun_norm_addHaar` writes the radial integrals in every dimension).
5. **V > 0** by LT-P17b's positive total (step 2: the total is V). ∎

**Instances of the class (each discharges NORM and DISP).**
- **Schrödinger's free motion** (LT-P16): NORM by the modulus-one multiplier; DISP from E8's kernel, |ψ_t(x)| ≤ (2πκt)^{−d/2} ∫|ψ_0|. So C4's conclusion holds on REG0 by SQ-D too; C4 needs no REG0 (5.1 (ii) and (iii)), and SQ-D needs no Gaussian family.
- **B24's free motion with ω₀ > 0:** NORM by D1 (R1); DISP by the lemma of 5.5.

### 5.5 The decay lemma DISP-B24

**Lemma.** For every even smooth ω on ℝ with ω″ > 0 everywhere, the motion U_t = e^{−iω(|D|)t} sends every radial wave ψ_0 on ℝ³ whose Fourier transform is smooth and integrable (every smooth compactly supported radial wave) to sup_x |U_tψ_0(x)| → 0 as t → ∞. B24's ω(k) = √(C²k² + ω₀²) has ω″(k) = C²ω₀²/ω(k)³ > 0 for ω₀ > 0.

*Proof.*
1. **Radial reduction.** With ψ̂_0(k) = F(|k|) and F extended to an even function on ℝ (F(s) = ψ̂_0(s e₁), smooth and even for a radial smooth ψ̂_0), the inversion in three distance coordinates gives ψ_t(r) = J(r, t)/(4π² i r), J(r, t) = ∫_ℝ a(k) e^{i(kr − ω(k)t)} dk, a(k) = k F(k) (odd).
2. **The origin.** a is odd and ω even, so J(0, t) = 0, and |J(r, t)| ≤ r · sup_ρ |∂_ρJ(ρ, t)|, with ∂_ρJ = ∫ i k a(k) e^{i(kρ − ω(k)t)} dk. So sup_r |ψ_t(r)| ≤ (1/4π²) sup_ρ |∂_ρJ(ρ, t)|.
3. **Truncation.** Replace F by F_K = F · χ(·/K), χ smooth, even, 1 on [−1, 1], 0 outside [−2, 2]. The change in ψ_t is at most (2π)^{−3}∫|ψ̂_0|·|1 − χ(|k|/K)| d³k at every x and t, which tends to 0 as K → ∞ (ψ̂_0 integrable), uniformly in t.
4. **The van der Corput lemma** (mathematics; Stein, *Harmonic Analysis*, 1993, Chapter VIII, Proposition 2 and its Corollary, cited from memory and not read at the source in this task; its statement in full: if φ is real and smooth on (α, β) with |φ″| ≥ 1 there, then |∫_α^β e^{iλφ(k)} g(k) dk| ≤ c₂ λ^{−1/2} [|g(β)| + ∫_α^β |g′|], with c₂ independent of φ, α, β and λ > 0). On [−2K, 2K], ω″ ≥ m_K := min ω″ > 0. With λ = t m_K and φ(k) = (kρ − ω(k)t)/(t m_K), |φ″| = ω″/m_K ≥ 1, uniformly in ρ. With g(k) = i k a_K(k), smooth and zero at ±2K: sup_ρ |∂_ρJ_K(ρ, t)| ≤ c₂ (t m_K)^{−1/2} ∫|g′| → 0.
5. Steps 2 to 4: sup_x |ψ_t(x)| → 0. ∎

The admitted waves of SQ-D (radial, smooth, compactly supported) have Schwartz, hence integrable, Fourier transforms, so DISP holds on them. For d ≠ 3 the radial reduction involves Bessel functions; the decay is the multivariate stationary-phase bound (Hessian of ω(|k|) nondegenerate for ω₀ > 0: eigenvalues ω′(k)/k = C²/ω and ω″ = C²ω₀²/ω³), cited, not shown here.

### 5.6 Without REG0

Let c₋ and c₊ be the lower and upper limits of G(n)/n as n → 0⁺. Step 2 of 5.4 gives c₋ ≤ ∫G(n_0) ≤ c₊ for every admitted wave (the values of n_t lie in [0, sup n_t], and the total of n_t is one); steps 3 and 4 then give c₋ b ≤ G(b) ≤ c₊ b for every b > 0, with c₋ < ∞ and c₊ > 0 (the total is positive and finite). The power family of AA_2_3 is an instance: G(n) = k n^β (n = |ψ|², so β = α/2 for AA_2_3's power α of |ψ|) has c₋ = c₊ = 0 for β > 1 (then G(b) ≤ 0, a zero total, excluded) and c₋ = c₊ = ∞ for β < 1 (an infinite total, excluded), so β = 1, the power two of |ψ|, without REG0. For a measurable G whose ratio G(n)/n has no limit at zero intensity, whether B24's motion selects G(n) = Vn is not yet understood: at large times the intensities are faint everywhere, and a merely measurable G is not controlled between the values the motion visits; the bounds above are what is shown. On SQ-D's class as written, REG0 cannot be dropped. For every d ≥ 1, every a > 1 and every bounded measurable g with a positive lower bound, periodic with period d · ln a and not constant (for instance g(s) = 2 + sin(2πs/(d ln a))), the motion U_tψ(x) = a^(−kd/2) ψ(a^(−k)x), with k = ⌊t⌋₊ (the whole part of t for t ≥ 0, and 0 for t < 0), keeps the norm, spreads every wave to zero largest intensity, sends radial smooth compactly supported waves to such waves, and keeps the total of G(n) = n·g(ln n) for every wave and every t (`total_kept_by_dilation`, CHECK-ODDS P4, card C8), while G(n)/n has no limit at zero intensity and G is not V·n. So without REG0 the bounds are all that holds on the class. Not yet understood: whether REG0 can be dropped on the narrower class of norm-keeping one-parameter groups that commute with every shift of place (G1, G2), to which B24's and Schrödinger's motions belong and these dilations do not.

### 5.7 What DERIVE-SQ gives, both outcomes of A4 carried

**Shown.** B24's motion can take LT-P16's place in the derivation of the square for a free body, on REG0: LT-P16 (IMPORT) leaves; B24's G1 to G6 with O through G3 (labels above) and REG0 (UNTRACED, new) come in. The class is larger than LT-P16's: every motion with NORM and DISP, Schrödinger's and B24's among them; the Gaussian family, the Abel inversion and the analytic kernel are not used. What is weaker than C4: REG0 is added; C4 needs a measurable G only.

**The author's question A4** (with him; the SPEC's question (b1)): whether the wave's motion between collapses is derived from the Geometry (B24) or anchored on observations. Decided by neither here. If the Geometry supplies it from B24: SQ-D with B24's premises and REG0. If it is anchored on observations: an observed motion that keeps the norm and spreads is in SQ-D's class (on REG0); if the anchored motion is Schrödinger's free motion, C4 carries the square without REG0. Either way the result is J = V|ψ|² for the free motion; the premises differ as listed.

**Exactly where it stops.** (1) REG0 (5.6; on SQ-D's class as written it cannot be dropped, card C8). (2) The motion beside other bodies: B24's domain is the free body (G2); a motion beside bodies that keeps the norm and spreads would be in SQ-D's class, but none is on file (B24 §6 gap 3; list (b)); that motion also decides P-WAVE-KEPT (2.5). (3) B24's readings G1, G2, G3 (with O), G5's phase clause (UNTRACED) and G6 at B24's label. (4) LT-P17a, LT-P17b from the three objects (II-P Appendix D, row 4): not touched here. LT-P17b's constant total of physical volume is not A3's amount of energy; no file joins them.

### 5.8 The numerical check (TOY CALCULATION, not load bearing)

This is a toy calculation to help explain the general statements of 5.3 to 5.5. It is not load bearing and is not required for any proof. `scripts\b24_dispersion_check.py` (output `scripts\b24_dispersion_check_output.txt`): B24's motion, units C = 1, ω₀ = 1 for the check only, double precision, Gauss–Legendre panels in r and in k at two resolutions (the k cut at 120 and at 200), no division by r; each value is shown with only the significant digits on which the two resolutions agree (at most 10). A smooth radial plateau and a Gaussian: the total ∫n is 1 at t = 0, 2, 5, 10, 20 (to the 10 digits shown, both waves); the largest intensity falls to 5.6593965 × 10⁻⁵ (plateau, 8 digits) and 4.796793262 × 10⁻⁵ (Gaussian, 10 digits) at t = 20 (the plateau's first rises, from 0.01698719278 (1/norm₀, 10 digits) to 0.09215818 (7 digits) at t = 2, at r ≈ 0.399, as its inner edge focuses near the centre, then falls: DISP is a limit, not a steady fall); the totals of n^{1/2}, n^{3/2} and n² change; the Gaussian's ⟨r⁴⟩/⟨r²⟩² leaves 5/3 (1.719631862 at t = 2, 1.336702665 at t = 5, 10 digits). In the first run of this script (trapezoid grids, the k grid stopping at 24) the plateau's total was 0.9999987596 rather than one: the k grid stopped at 24 and left out 1.238417 × 10⁻⁶ of the norm (every digit CHECK-ODDS 2.3 gives), the same at every t; that run printed ten digits its grids did not carry, and its values are replaced here by the rerun's.

---

## 6. Premise table

| Premise | Statement | Label | Where used |
|---|---|---|---|
| P-AA-SAMPLE | P_i = vol_i/Σ_j vol_j | UNTRACED; a theorem on REGION-ACTION with the chance premises (`sampling_of_region_action`); with section 3, on REGION-ACTION, CHANCE-LOCAL, registry 2.1 and two definitions | C2-G, C2 |
| OWN-ON-RULERS | own_i · v0_i = V p_i: the wave's own volume factor relative to the local rulers is E9's | E9 (DERIVED on LT-P16 IMPORT, LT-P17a, b UNTRACED; or on SQ-D's premises) read on the local rulers: UNTRACED reading | C2; ONE-READING's volume half with P-WAVE-KEPT (4.2) |
| P-WAVE-KEPT | in readings, section 2.5 | UNTRACED; decided by the motion beside other bodies (A4) | C2, through OWN-ON-RULERS (the same equation); the comparison with the share without other bodies; ACTION-AT-PLACE's form p w |
| MEASURE-KEPT | √det γ_i · v0_i = V p_i: the wave's physical volume of the cell kept (2.5) | IMPORT (quantum mechanics on a curved space: \|ψ\|²dV_h, ψ normalized on the curved geometry); the second paper's II-P line 536, HINT until rebuilt | the alternative to P-WAVE-KEPT in 2.5 and 8 item 2; no result rests on it |
| P-AA-ISO | γ = λ²h | not used: an instance of VOL-SPLIT | — |
| CHANCE-LOCAL | the chance of an outcome is h of its part's share alone, one h for every wave and partition | UNTRACED (the form of COL-7 (a)) | C5 |
| Registry 2.1 | the collapse occurs: the chance that some outcome occurs is 1 | REGISTRY 2.1 (just is); HINT msg_933 | C5 (SUM-ONE) |
| Additivity of the chances of exclusive outcomes; ChanceNonneg | a chance lies in [0, 1]; exclusive chances add | DEFINITION | C5 |
| Exclusive and exhaustive outcomes | one unit lands whole in exactly one part | `one_unit_outcome_is_placement` on its leaves (FIBRE-DATA MISSING, JOINT, TAGS, TAG-KEPT UNTRACED) | C5 (SUM-ONE) |
| GRN-2 | Q = Σ_j|b_j|² (canonical coefficients) | DERIVED on spin A1 to A3 (UNTRACED) | C6 (4.4); the Collapse's `action` |
| A3.2 | E read at a place is f · E in A's units | AXIOM A3.2 (GR_PROMPT section 4) | 4.3 |
| The clock rate's definition | dτ = f dt | DEFINITION (Geometry ten lines 0.8) | 4.3 |
| ONE-READING | action(b_i) = a_i, vol_i = V a_i | UNTRACED; reduced in 4.4 to OPT-PLACE, PART-RESTRICT, WAVE-ON-PLACES and the volume half (E9 read on the local rulers; OWN-ON-RULERS with P-WAVE-KEPT), with GRN-2, Parseval, A3.2 | C6-G |
| OPT-PLACE, PART-RESTRICT, WAVE-ON-PLACES | 4.4 | UNTRACED; definitions the object files do not make (GRN-OPT "to define") | 4.4 |
| LT-P16 | Schrödinger's free motion on the class | IMPORT (quantum mechanics; OPL-0298) | C4 only; not SQ-D |
| LT-P17a, LT-P17b | J = G(|ψ|²) local; 0 < ∫J < ∞ constant | UNTRACED (OPL-0302, 0303) | C4, SQ-D |
| REG0 | G(n)/n has a finite limit as n → 0⁺ | UNTRACED, new (this file) | SQ-D |
| B24's G1 to G6, O | 5.2 | G1, G2, G3 (A3.4 read through O), G5's second half, O's reading UNTRACED; G4 UNTRACED until read at a primary source (B24: "from memory; still to be read at the source"); G5's first half (every frame valid) HINT, the author's words as B24 quotes them, a law on the law list; G6 IMPORT (the Lorentz form of special relativity; B24 anchors it on observations named in its Introduction, not read at a primary source) | DISP-B24, NORM for B24 |
| Mathematics cited | Parseval; the van der Corput lemma; the multivariate decay for d ≠ 3 | mathematics (cited; van der Corput from memory, statement written out) | 4.4, 5.5 |

**Conservation, which part of A3:** A3.2 in 4.3 (the conversion by f). A3.4 enters only inside B24's G3 (a free body keeps its momentum, read onto the momentum odds). LT-P17b's constant total is not A3 (no file joins them). Registry 2.1's occurrence is not A3. Einstein's definition of conservation (GR_PROMPT section 1) is used nowhere.

## 7. Law list

| Law | Label | What rests on it | Criterion |
|---|---|---|---|
| CHANCE-LOCAL | UNTRACED | C5, so every reading of the odds as chances | neither (not derived; load bearing): to the author's review, as on file |
| P-AA-SAMPLE | UNTRACED, or a theorem on REGION-ACTION and C5's premises | C2 | criterion 1 on those premises; otherwise to the author |
| ONE-READING (REGION-ACTION's content) | UNTRACED | C6, the join | reduced (4.4); the definitions it needs are not made: to the author's review, as REGION-ACTION was |
| P-WAVE-KEPT | UNTRACED | the comparison with the share without other bodies (`odds_gt_flat_iff` read as "other bodies raise the odds") | neither: decided by A4 |
| OWN-ON-RULERS (E9 on the local rulers) | UNTRACED reading | C2's split; ONE-READING's volume half with P-WAVE-KEPT (4.2) | neither yet |
| LT-P17a, LT-P17b | UNTRACED | C4, SQ-D | neither (II-P Appendix D, row 4) |
| REG0 | UNTRACED, new | SQ-D | neither: to the author's review (rule 7); what SQ-D gives without it is stated (5.6), and on SQ-D's class as written it cannot be dropped (card C8) |
| LT-P16 | IMPORT | C4 only | replaced by SQ-D's class on REG0 |
| B24's G1, G2, G3 (with O), G4, G5, G6 | G1, G2, G3 (with O), G5's second half UNTRACED; G4 UNTRACED until read at a primary source; G5's first half (every frame valid) HINT, a law; G6 IMPORT (the Lorentz form of special relativity) | DISP-B24, NORM for B24 | neither: to the author's review (B24 §6 gap 2) |
| MEASURE-KEPT | IMPORT; the second paper's II-P line 536, HINT until rebuilt | nothing (the alternative to P-WAVE-KEPT in 2.5 and 8 item 2) | criterion 2: nothing rests on it; its conditional result reads against the author's words: the alarm of section 12 |
| SUM-ONE | registry 2.1 with DEFINITIONS and CHANCE-LOCAL's form | C5 | criterion 1 (each part labelled) except CHANCE-LOCAL |

Unreviewed laws and imports the results rest on: C1-G, VOL-SPLIT, C6-G, the C5 algebra and SQ-D's mathematics rest on none (mathematics). Read as the Collapse's odds: CHANCE-LOCAL; ONE-READING (or REGION-ACTION); OWN-ON-RULERS; P-WAVE-KEPT for the comparison with the share without other bodies. The square: LT-P17a, b with LT-P16 (C4), or with REG0 and B24's readings (SQ-D).

## 8. Exactly where this goes against established physics

1. **Premise: the textbook's position postulate, dP = |ψ|²d³x** (quantum mechanics, IMPORT), with Schrödinger's equation as the free motion. The mathematics: the square is a conclusion. With SQ-D it does not depend on Schrödinger's equation: every free motion that keeps the norm and spreads leaves only J = V|ψ|² (on LT-P17 and REG0), B24's motion ω = √(C²k² + ω₀²) included, whose evolved Gaussians are not Gaussians. The odds are the share of physical volume on the whole metric (C2-G), and the Collapse's own odds equal them on ONE-READING (C6-G). The burden is on the postulate, which names nothing that produces the odds. Decides: the SPEC's E17 (absolute physical volumes of matched cells at two widths; written for Schrödinger's Gaussian scaling, which B24's motion does not have, so under B24 the deciding comparison is not yet written); none new named here.
2. **Premise: the share per unit of flat volume, carried where clocks differ** (EP-11; curved quantum mechanics writes |ψ|²dV_h with ψ normalized on the curved geometry, IMPORT). The mathematics: C1-G orders the odds by physical volume on the whole metric for every metric; on P-WAVE-KEPT the other bodies' factor raises an option's odds exactly where its factor rises by more than the wave's mean factor; on MEASURE-KEPT (the curved form) it does not enter at the moment of the collapse. Which holds is decided by the motion beside other bodies (A4). Observation: none named yet (EP-11 item 4). What would have to be computed: the offset of the odds' centre from the wave's own centre c, Σ_i p_i w_i (x_i − c)/Σ_i p_i w_i (`offset_eq`, `centre_eq_odds_mean`, exact), which P-WAVE-KEPT gives and MEASURE-KEPT sets to zero at the moment of the collapse, set against where the outcomes of one prepared wave fall across a difference of clock rates.
3. **General relativity's premise: the geometry of space is fixed by its field equations from a source, apart from any wave's odds** (SPEC block 3; IMPORT, on the comparison side). The mathematics: VOL-SPLIT holds for every metric, so the physical volume that sets the odds carries the wave's own volume and every other body's curvature at once, in one determinant; nothing in the odds separates a "geometry of the source" from the wave's own volume. Not yet shown: that the wave's own volume and the other bodies' rulers are one metric γ read by one observer (OWN-ON-RULERS). Decides: independent directional rulers and absolute volumes on one prepared wave (II-P Appendix D, last row); not made.

Agreement with established physics is not a result anywhere above, and no step was chosen because it is standard.

## 9. The Lean cards, frozen-ready

Scratch check: `scripts\lean\OddsGeneralScratch.lean`, compiled with `lake env lean` from `LEAN\patterns` (log `scripts\lean\compile.log`). ROOT-G names use `odds` (= `volumeOdds` by `rfl`).

### 9.0 Compile result

`lake env lean` on the scratch file, third run (after two rounds of tactic fixes; no statement changed): exit 0, no error, no warning. 17 `#print axioms` lines, every one `[propext, Classical.choice, Quot.sound]`: `share_lt_share_iff`, `odds_lt_odds_iff`, `flat_instance`, `odds_strictMono_general`, `vol_split`, `iso_instance`, `odds_from_local_rulers`, `sumOne_of_waves`, `chanceCertain_of_sumOne`, `chanceMerge_of_sumOne`, `chance_eq_share_of_sumOne`, `odds_join_iff_filtered`, `regionAction_of_actionAtPlace`, `actionAtPlace_of_regionAction`, `regionAction_of_oneReading`, `total_near_of_faint`, `leading_coeff_eq`. So the statements of C1, C2, C3, C5, C6 (with their instances) and two lemmas of C7 are proved in scratch, on the ROOT-L forms (`volumeOdds`, `PhysVolOfOption`, `UniformPhysVolSampling` of `OddsJoin.lean`). Not a build, not a module, not reviewed; replayed by `leanchecker` in the check (CHECK-ODDS 2.4) and again in the edit round after K23, which changed docstrings only, no statement (`scripts\lean\compile.log`): the Lean writer moves them into the library after FREEZE. C7 itself is a card (its Mathlib needs are named under it).

### Cards

**C1 · `share_lt_share_iff`** (ROOT-G, new general file `Proofs\Odds\OddsGeneral.lean`; mirror in ROOT-L if wanted). *Class:* every finite type ι, every two families of physical volumes. *Statement:* `theorem share_lt_share_iff {ι} [Fintype ι] (a a' : ι → ℝ) (i : ι) (hai : 0 < a i) (hA : 0 < ∑ j, a j) (hA' : 0 < ∑ j, a' j) : a i / ∑ j, a j < a' i / ∑ j, a' j ↔ (∑ j, a' j) / (∑ j, a j) < a' i / a i`. *Hypotheses:* mathematics. *Pseudo code:* 1 `div_lt_div_iff₀` twice; 2 the two cross-multiplied forms are equal. *Instances (each docstring begins "Instance of `share_lt_share_iff` (`OddsGeneral.lean`)."):* `odds_lt_odds_iff` (a = p w; p_i cancels), `odds_strictMono_general` (the SPEC's C1, as an equivalence with Σ_{j≠i} p_j w_j > 0), `odds_gt_flat_iff` (w = 1). *Further statements of the card:* `volumeOdds_const_mul` (CHECK-ODDS P3: `volumeOdds p (fun j => c * w j) i = volumeOdds p w i` for every c ≠ 0; proved in `reviews\check_odds_scripts\CheckOddsProbes.lean`): only the ratios of the local factors enter (2.3); `volumeOdds_sub` (`volumeOdds p w' i - volumeOdds p w i = (p i * w' i * S - p i * w i * S') / (S * S')`, S = Σ_j p_j w_j, S′ = Σ_j p_j w′_j, for nonzero sums): the exact difference, the general statement of which `curved_odds_sub_flat` is an instance (K11). *Member of the class:* any p > 0, w, w′ > 0 on two or more options. *Gate:* G1 2.4; G2 only instances on file; G3 GENERAL (every two arrangements); G6 covers `odds_gt_flat_iff` and the SPEC's C1; G7 2.4 for every arrangement.

**C2 · `odds_from_local_rulers`** (ROOT-G). *Class:* every ι, every d, every metric γ_i, every rulers h_i with det h_i > 0, every V > 0. *Statement:* as in the scratch (`(P vol p v0 : ι → ℝ) (γ h : ι → Matrix (Fin d) (Fin d) ℝ) (V : ℝ) (hV : 0 < V) (hh : ∀ i, 0 < (h i).det) (hsample : UniformPhysVolSampling P vol) (hgeom : ∀ i, vol i = √(γ i).det * v0 i) (hown : ∀ i, √((h i)⁻¹ * γ i).det * v0 i = V * p i) : ∀ i, P i = odds p (fun j => √(h j).det) i`). *Hypotheses:* `hsample` P-AA-SAMPLE (UNTRACED); `hgeom` DEFINITION of the physical volume; `hown` OWN-ON-RULERS (UNTRACED reading). *Pseudo code:* 1 `vol_split` (det multiplicative); 2 `PhysVolOfOption`; 3 `odds_eq_share_of_physical_volume`. *Instance:* `iso_instance` (γ = λ²h gives own = λ^d; its docstring begins "Instance of `vol_split` (`OddsGeneral.lean`)."), so `odds_from_held_geometry` and `iso_on_local_rulers` are instances. *Member:* γ = h for every h (own = 1). *Gate:* G3 GENERAL in γ, h and d; G6 covers `odds_from_held_geometry` and drops P-AA-ISO; G7 2.2.

**C3 · `odds_join_iff_filtered`** (ROOT-L). As the SPEC's card; statement as in the scratch (every `passes`, the three chance premises, `PhysVolOfOption V p w vol`, `0 < survivingAction passes b`, `0 < Σ_j p̃_j w_j`; ⟺ ∃ c > 0, ∀ i, passes i → action (b i) = c · vol i). With C5, the chance premises become SUM-ONE and ChanceNonneg. *Gate:* G3 GENERAL (every filter); `c3_odds_eq_f1_odds_iff` and `filtered_odds` are instances.

**C5 · `chance_eq_share_of_sumOne`** (ROOT-L, new general file). *Class:* every chance function h. *Statement:* `theorem chance_eq_share_of_sumOne {h : ℝ → ℝ} (hw : SumOneWaves h) (hnn : ChanceNonneg h) : ChanceMerge h ∧ ChanceCertain h ∧ h 0 = 0 ∧ ∀ p, 0 ≤ p → p ≤ 1 → h p = p`, with `SumOneWaves h := ∀ k n (b : Fin k → Fin n → ℂ), 0 < ∑ l, action (b l) → ∑ l, h (action (b l) / ∑ m, action (b m)) = 1`. Second statement (the converse, CHECK-ODDS P1): `theorem sumOneWaves_iff {h : ℝ → ℝ} : SumOneWaves h ↔ ChanceMerge h ∧ ChanceCertain h` (proved in `reviews\check_odds_scripts\CheckOddsProbes.lean` with `merge_family`); with it, `theorem chanceRule_goal_iff {h : ℝ → ℝ} : Targets.ChanceRule_goal h ↔ SumOneWaves h ∧ ChanceNonneg h` (9.1). *Hypotheses:* `SumOneWaves`: registry 2.1 with the exclusive outcomes and the additivity of their chances (DEFINITION), in CHANCE-LOCAL's form (UNTRACED); `ChanceNonneg`: DEFINITION. *Pseudo code:* 1 `sumOne_of_waves` (one-component waves √s_l); 2 one part: h 1 = 1; 3 three parts and two parts: ChanceMerge; 4 `additive_unit_interval_linear`. *Member:* h = id. *Gate:* G3 GENERAL; G6 covers the SPEC's `chanceCertain_of_merge_sumOne` (its merge input is now proved) and `ChanceRule_goal`'s first and third conjuncts.

**C6 · `regionAction_of_oneReading`** (across the roots: in ROOT-L beside `RegionAction`, or one library after B10). *Class:* every ι = Fin k, every wave b, every reading a ≥ 0, every V > 0. *Statement:* `(hV : 0 < V) (hact : ∀ i, action (b i) = a i) (hvolr : ∀ i, vol i = V * a i) : RegionAction (1 / V) b vol`. *Hypotheses:* `hact`, `hvolr`: ONE-READING (UNTRACED; reduced in 4.4). *Instances:* `regionAction_of_actionAtPlace` (a = p w: the SPEC's C6), and the converse `actionAtPlace_of_regionAction`. *Pseudo code:* 1 substitute; 2 `field_simp`. *Member:* a = p w with `PhysVolOfOption`. *Gate:* G3 GENERAL in the rulers and the wave; G7 without it REGION-ACTION stands alone. *Gate note (CHECK-ODDS section 6, G7):* with the reading a left free, the statement is equivalent to its conclusion (`oneReading_iff_regionAction`, CHECK-ODDS P2), so as a card of its own it is doubtful under G7; the reduction it stands for is 4.4's Parseval step, which had no Lean statement. For FREEZE, as the check offers: the card's content is the Parseval step (core M6 of 9.1, `tsum_sq_norm_repr`, proved in scratch; the restriction step ‖1_B ψ‖² = ∫_B |ψ|² dμ to be named in Mathlib), and `regionAction_of_oneReading` is a step of C3's physics derivation. The controller decides.

**C4 · `square_from_local_conserved_volume`** (ROOT-G): unchanged from the SPEC.

**C7 (new) · `square_from_dispersion`** (ROOT-G or ROOT-L, a new general file; the writer's choice by B10). *Class:* every measurable G ≥ 0, every motion with NORM and DISP on a class containing the radial smooth compactly supported normalized waves of `EuclideanSpace ℝ (Fin d)`. *Statement (Lean form):*

```
theorem square_from_dispersion {d : ℕ} (hd : 1 ≤ d) (G : ℝ → ℝ) (hGm : Measurable G) (hG0 : ∀ y, 0 ≤ G y)
    (V : ℝ) (hreg : Tendsto (fun y => G y / y) (𝓝[>] 0) (𝓝 V))                        -- REG0
    (U : ℝ → (EuclideanSpace ℝ (Fin d) → ℂ) → (EuclideanSpace ℝ (Fin d) → ℂ))          -- the motion
    (Adm : Set (EuclideanSpace ℝ (Fin d) → ℂ))
    (hAdm : ∀ φ, RadialSmoothCompact φ → ∫ x, ‖φ x‖ ^ 2 = 1 → φ ∈ Adm)
    (hnorm : ∀ φ ∈ Adm, ∀ t, ∫ x, ‖U t φ x‖ ^ 2 = ∫ x, ‖φ x‖ ^ 2)                      -- NORM
    (hdisp : ∀ φ ∈ Adm, ∀ ε > 0, ∀ᶠ t in atTop, ∀ x, ‖U t φ x‖ ^ 2 ≤ ε)                -- DISP
    (hint : ∀ φ ∈ Adm, ∀ t, Integrable (fun x => G (‖U t φ x‖ ^ 2)))                  -- LT-P17b, finite
    (hpos : ∀ φ ∈ Adm, 0 < ∫ x, G (‖φ x‖ ^ 2))                                         -- LT-P17b, positive
    (hcons : ∀ φ ∈ Adm, ∀ t, ∫ x, G (‖U t φ x‖ ^ 2) = ∫ x, G (‖φ x‖ ^ 2)) :            -- LT-P17b, constant
    0 < V ∧ ∀ y, 0 ≤ y → G y = V * y
```

with `RadialSmoothCompact φ := ContDiff ℝ ∞ φ ∧ HasCompactSupport φ ∧ ∃ g : ℝ → ℂ, ∀ x, φ x = g ‖x‖` (∞: every finite order of derivative, not analytic) (LT-P17a is the form `G (‖·‖²)` itself). *Hypotheses:* REG0, LT-P17a, LT-P17b UNTRACED; NORM, DISP properties of the motion (discharged per instance). *Pseudo code:* 1 G 0 = 0 (a compactly supported admitted wave; the complement of a compact set has infinite volume); 2 `total_near_of_faint` with `hdisp`, `hnorm`, `hreg`, then `hcons`: every admitted total is V; 3 scaling (`MeasureTheory.Measure.integral_comp_smul`); 4 the plateau family and the radial integrals (`integral_fun_norm_addHaar`), then the leading coefficient (`leading_coeff_eq` for d = 3; division by R^d and the limit for every d); 5 V > 0 from `hpos`. *Instances (obligations, each its own short file):* `schrodinger_norm_disp` (NORM; DISP from the kernel bound); `b24_norm_disp` (NORM from D1; DISP from DISP-B24, which needs the van der Corput lemma). *GAP risk:* the van der Corput lemma and the radial Fourier inversion may not be in Mathlib; the writer names what is missing and weakens nothing. *Member:* G = V·y with the dilation motion of 5.6 (NORM and DISP by a change of variables, no Fourier analysis); with Schrödinger's motion once its instance file exists. *Gate:* G1 2.1 (on the B24 route); G2 C4 is on another class of motions and needs Gaussians; G3 GENERAL in G and in the motion; G6 at least C4's conclusion on its class, on REG0; G7 needed exactly when the square is to rest on B24's motion or on an anchored motion other than Schrödinger's (A4).

**C8 (new in the edit round) · `total_kept_by_dilation`** (CHECK-ODDS P4; beside C7). *Class:* every d, every a > 1, every g periodic with period d · ln a, every intensity n0, every k in the natural numbers. *Statement:* `theorem total_kept_by_dilation {d : ℕ} (a : ℝ) (ha : 1 < a) (g : ℝ → ℝ) (hg : Function.Periodic g (d * Real.log a)) (n0 : EuclideanSpace ℝ (Fin d) → ℝ) (k : ℕ) : ∫ x, ((a ^ k)⁻¹ ^ d * n0 ((a ^ k)⁻¹ • x)) * g (Real.log ((a ^ k)⁻¹ ^ d * n0 ((a ^ k)⁻¹ • x))) = ∫ x, n0 x * g (Real.log (n0 x))` (proved in `reviews\check_odds_scripts\CheckOddsProbes.lean`; again, through its core M8, in the edit round's scratch). *Hypotheses:* mathematics. *Pseudo code:* 1 ln((a^k)^(−d) y) = ln y − k · d ln a, so g takes the same value (the period); 2 the factor (a^k)^(−d) comes out of the integral; 3 the change of variables x ↦ (a^k)⁻¹x (`Measure.integral_comp_inv_smul`) gives the factor (a^k)^d. *Member:* g(s) = 2 + sin(2πs/(d ln a)) with any n0. *Gate:* G1 5.6 (REG0 cannot be dropped on SQ-D's class as written); G2 none on file; G3 GENERAL (every d, a, g, n0, k); G5 a general counterexample (PROOF_GATE 5a: a whole class), not an answer to one objection; G7 needed: without it 5.6's sentence is unproved.

### 9.1 Each card split: its pure-mathematics core (for Codex) and the physics statement that calls it (for Claude)

The division of `CODEX_CLAUDE_DIVISION.md`, written at the author's request (the author, 4 December 2026: "Let's use Codex as much as possible."). In that file's words, a pure-mathematics lemma "is placed in a file of mathematics, never in a physics file, and the physics proof that calls it stays Claude's". Each core below has no physical word and is frozen first; each physics statement calls its core and adds only the physical reading. Both halves are compiled in the edit round's scratch with `lake env lean` and replayed by `leanchecker`: `history\edit_odds_2026-12-04\lean\CardsMathCore.lean` (imports Mathlib only; namespace `MathCore`) and `CardsPhysics.lean` (imports the cores and the collapse library; every proof there calls its core); log `history\edit_odds_2026-12-04\reruns\lean_checks.log`. The names are proposals for FREEZE.

| Card | Pure-mathematics core (Codex) | State | Physics statement that calls it (Claude) | Its physical hypotheses, at their labels |
|---|---|---|---|---|
| C1 | M1 `div_sum_lt_div_sum_iff`: for finite families a, a′ with a_i > 0 and positive sums, a_i/Σa < a′_i/Σa′ ⟺ Σa′/Σa < a′_i/a_i. M1b `div_sum_sub_div_sum`: a′_i/Σa′ − a_i/Σa = (a′_i Σa − a_i Σa′)/(Σa Σa′) for nonzero sums. M1c `mul_div_sum_const_mul`: for c ≠ 0, x_i(c y_i)/Σ_j x_j(c y_j) = x_i y_i/Σ_j x_j y_j | proved | `share_lt_share_iff` (C1-G: M1 read on physical volumes); `odds_lt_odds_iff` (M1 with a = p w, a′ = p w′); `volumeOdds_const_mul` (M1c; P3); `volumeOdds_sub` (M1b; K11); the instances `flat_instance`, `odds_strictMono_general` (2.3) | none in the statements; read as the Collapse's odds on item 1's premises (section 6) |
| C2 | M2 `sqrt_det_eq_sqrt_det_inv_mul_mul`: for every d, every real d × d matrix γ and every h with det h > 0, √det γ = √det(h⁻¹γ) · √det h. M2b `sqrt_det_inv_mul_sq_smul`: √det(h⁻¹(λ²h)) = λ^d for λ > 0 | proved | `odds_from_local_rulers` (M2, then `volumeOdds_eq_vol_share`) | `hsample` P-AA-SAMPLE (UNTRACED); `hgeom` DEFINITION of the physical volume; `hown` OWN-ON-RULERS, which is P-WAVE-KEPT in readings (UNTRACED) |
| C3 | M3 `div_sum_eq_div_sum_iff`: for finite families A, B with positive sums, (∀ i, A_i/ΣA = B_i/ΣB) ⟺ ∃ c > 0, ∀ i, A_i = c B_i. On file in a physics file as `share_eq_share_iff` (`OddsJoin.lean`): by G2 the core is moved, not proved again | proved | `odds_join_iff_filtered` (M3 with A the filtered parts' actions and B the filtered p w, after the Collapse's `odds_eq_share`) | ChanceMerge, ChanceNonneg, ChanceCertain (UNTRACED; with C5: SUM-ONE and ChanceNonneg); `PhysVolOfOption` |
| C5 | M5 `sumOneOnPartitions_iff`: a function's values over every finite family of nonnegative reals with sum one add to one ⟺ it is additive on [0, 1] (p, q ≥ 0, p + q ≤ 1) and its value at 1 is 1 (one, two and three parts inside the transitive argument only). M5b `addUnit_nonneg_eq_id`: additive and nonnegative on [0, 1] with value 1 at 1 ⟹ the identity on [0, 1]. On file as `additive_unit_interval_linear` (`Chances.lean`): moved, not proved again | proved | `sumOneWaves_iff_partitions` (every family of shares is a wave's); `sumOneWaves_iff` (P1, by M5); `chance_eq_share_of_sumOne` (M5, M5b); `chanceRule_goal_iff` | `SumOneWaves`: registry 2.1, the exclusivity of the outcomes (Part 3, UNTRACED leaves), the additivity of exclusive chances (DEFINITION), CHANCE-LOCAL's form (UNTRACED); ChanceNonneg (DEFINITION) |
| C6 | M6 `tsum_sq_norm_repr`: for every Hilbert basis b of a Hilbert space and every x, Σ_j ‖(b.repr x)_j‖² = ‖x‖² (Parseval). With it, for the restriction 1_B ψ in L²(μ), Σ_j \|b_j^B\|² = ∫_B \|ψ\|² dμ; the step ‖1_B ψ‖² = ∫_B \|ψ\|² dμ is a Mathlib lemma to be named | M6 proved; the restriction step to be named | ONE-READING's action half (4.4): not stated, because OPT-PLACE, PART-RESTRICT and WAVE-ON-PLACES are not defined in the object files (list (b)); `regionAction_of_oneReading` as a step of C3's physics derivation (the gate note of card C6) | ONE-READING (UNTRACED); OPT-PLACE, PART-RESTRICT, WAVE-ON-PLACES (UNTRACED, not defined) |
| C7 | M7 `linear_of_norm_keeping_spreading`: card C7's statement with `hd : 1 ≤ d` (K17) and no physical word; its lemmas M7a `integral_comp_near_of_small` (`total_near_of_faint`) and M7b `cubic_leading_coeff_eq` (`leading_coeff_eq`, for d = 3; the degree-d form for every d is the writer's); the instance obligations `schrodinger_norm_disp` and `b24_norm_disp` (DISP-B24, with the van der Corput lemma) are mathematics too | M7: statement compiled, its proof the Lean writer's task; M7a, M7b proved | `square_from_dispersion` (M7 read as J = V\|ψ\|² for the motion between collapses) | LT-P17a, LT-P17b (UNTRACED); REG0 (UNTRACED, new); NORM and DISP discharged per instance; the instance's motion: B24's G1 to G6 with O (5.2), or LT-P16 (IMPORT) |
| C8 | M8 `integral_dilation_mul_periodic_log`: for every d, every a > 1, every g periodic with period d · ln a, every n0 and every k in the natural numbers, ∫ n_k g(ln n_k) = ∫ n0 g(ln n0), n_k(x) = (a^k)^(−d) n0((a^k)⁻¹x) | proved | `total_kept_by_dilation` (M8 read as the dilation motion keeping LT-P17b's total, 5.6: REG0 cannot be dropped on SQ-D's class as written) | none: a counterexample, on which every hypothesis of SQ-D but REG0 holds |
| C4 | unchanged (the SPEC's card); split at its FREEZE in the same form: the analysis of E1 to E9 (5.1 (ii), (iii)) as the core | not in this scratch | `square_from_local_conserved_volume` | LT-P16 (IMPORT); LT-P17a, LT-P17b (UNTRACED) |

## 10. The gate, G1 to G10, for the new proofs

| Proof | G1 claim | G2 not already proved | G3 general | G4 no special place | G5 not one objection | G6 not weaker | G7 needed | G9 physics proof |
|---|---|---|---|---|---|---|---|---|
| C1 `share_lt_share_iff` | 2.4 | instances only on file (`odds_gt_flat_iff`, `curved_*`) | GENERAL: every two families on every finite set | none named | — | covers every ODDS-2 result and the SPEC's C1 | yes: 2.4 for every two arrangements | one (2.3) |
| C2 `odds_from_local_rulers` | 2.2 | `odds_from_held_geometry` is SA-4's instance | GENERAL in γ, h, d | none | — | covers it and drops P-AA-ISO | yes | one (2.2) |
| C3 `odds_join_iff_filtered` | 2.3 | `c3_odds_eq_f1_odds_iff` (no filter), `filtered_odds` (one direction) | GENERAL (every filter) | none | — | covers both | yes | one |
| C5 `chance_eq_share_of_sumOne` | 2.5 | `chance_eq_share` takes the three premises as inputs | GENERAL (every h) | none | — | stronger than the SPEC's card | yes: 2.5's shorter list | one (3.3) |
| C6 `regionAction_of_oneReading` | 2.6 | none | GENERAL (every reading, rulers, wave) | none | — | covers the SPEC's C6 | yes | one (4.2) |
| C7 `square_from_dispersion` | 2.1 on the B24 route | C4 is on Schrödinger's class | GENERAL (every G, every NORM-DISP motion) | none | — | on REG0, at least C4's conclusion on a larger class | on A4's outcome | one (5.4, 5.5) |
| C8 `total_kept_by_dilation` | 5.6 (REG0 cannot be dropped on SQ-D's class as written) | none on file | GENERAL: every d, every a > 1, every g of period d · ln a, every intensity n0, every k | none | a general counterexample (PROOF_GATE 5a) | — (it carries a sentence that is new) | yes: without it 5.6's sentence is unproved | one (5.6) |

G8: N = 8 (C1, C2, C3, C5, C6, C4, C7, C8; C8 added in the edit round, CHECK-ODDS P4), S = 0, W = 0, T = 1 (5.8). The numbers in the transitive steps (one, two, three parts in C5; four values of R in `leading_coeff_eq`) are marked where they stand. G10: the check that follows (T2) carries G1 to G9 and asks GENERAL or SPECIFIC for each result cited.

## 11. Rule 9: weaker or stronger than the SPEC, and why

- **Stronger:** C1 (an equivalence, for every two arrangements; the SPEC's C1 is its "⟸" half with w′ = w off i); C2 (every metric and every d; P-AA-ISO dropped); C5 (ChanceMerge and ChanceCertain proved; only CHANCE-LOCAL left); C6 (REGION-ACTION from ONE-READING, without P-WAVE-KEPT). Added in the edit round, from the check: C5 as an equivalence (P1: SUM-ONE ⟺ ChanceMerge ∧ ChanceCertain, so `ChanceRule_goal` ⟺ SUM-ONE ∧ ChanceNonneg); C1 with only the ratios of the local factors (P3: the observer at infinite distance drops out of the odds); REG0 needed on SQ-D's class as written (P4, card C8), so 5.6's bounds are all that holds there without it.
- **Weaker, said in so many words:** C7 adds REG0, which C4 does not need; on SQ-D's class as written REG0 is needed (card C8). The reason is in the mathematics (5.3): B24's motion has no scaling symmetry, so E2 to E8's steps do not run; no premise of general relativity is assumed by the weaker wording. C4 stays as written for Schrödinger's class.
- **Not derived and said so:** ACTION-AT-PLACE from the object files (4.4: the definitions OPT-PLACE, PART-RESTRICT, WAVE-ON-PLACES are not in the files); CHANCE-LOCAL (3.4); P-WAVE-KEPT (2.5); the measurable case under B24 without REG0 (5.6). Each is where the files stop; none is called "open" where a document derives it.

## 12. For the author

No new question. Already with him and governing this file: A4 (the SPEC's (b1): the motion between collapses derived from B24 or anchored), B9, B10. Listed to him under the gate: one toy calculation (5.8), not load bearing, its digits corrected in the edit round (K13). New UNTRACED premise for his review (rule 7, law list): REG0 (5.4); what the mathematics gives with it and without it is in 5.4 and 5.6, and on SQ-D's class as written it cannot be dropped (5.6, card C8).

Alarm, reported under PREMISE_RULE 8 (not a question): the conditional result of 2.5, that under MEASURE-KEPT the other bodies' curvature does not enter the odds at the moment of the collapse, reads against the author's words (1 December 2026: "if collapse happens on space that has uneven cuvature, there is a higher probability it favours the higher curvature"; 4 December 2026: "The higher the curvature, the more likely the collapse."). Its premise MEASURE-KEPT is an IMPORT (quantum mechanics on a curved space) and a line of the second paper (HINT until rebuilt), so it decides nothing: the conflict is his hint against that premise. Under P-WAVE-KEPT the result agrees with his words. What decides is the motion beside other bodies, his question A4, already with him. The alarm is told to him, not asked: `plan\04_QUESTIONS_FOR_CHRIS.md`, Part C, item C2. His words (1 December 2026, msg_962; 4 December 2026) point to P-WAVE-KEPT, under which the other bodies' curvature raises the odds; MEASURE-KEPT, under which it does not enter at the moment of the collapse, is a reading on file (II-P line 536), not a result; the mathematics does not yet decide between them (2.5), and under both the odds rise with the physical volume of the whole metric (C1-G).

## 13. Scripts

- `scripts\lean\OddsGeneralScratch.lean` and `scripts\lean\compile.log` (scratch; `lake env lean` from `LEAN\patterns`; no build, no module, nothing written in the Lean roots).
- `scripts\b24_dispersion_check.py`, `scripts\b24_dispersion_check_output.txt` (`python -I -B -X utf8`); replaced in the edit round (K13: Gauss–Legendre panels at two resolutions, only the digits they agree on printed).
- Edit round, `history\edit_odds_2026-12-04\`: `apply.py` and `apply_log.txt`; `run_lean.ps1` (the scratch above, the check's probes, and the split cards `lean\CardsMathCore.lean`, `lean\CardsPhysics.lean`, compiled and replayed; log `reruns\lean_checks.log`); the check's scripts rerun where they test what changed (`reruns\`).
