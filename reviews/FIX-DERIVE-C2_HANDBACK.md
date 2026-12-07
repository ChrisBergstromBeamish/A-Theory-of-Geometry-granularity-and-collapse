# FIX-DERIVE-C2 · hand-back

**State:** DONE, Sunday 6 December 2026, 00:54 to 01:07 PST (by `date`). Model opus, effort xhigh.

**Files.**
- Derivation, corrected: `T\docs\object-collapse\derive\DERIVE-C2.md` (315 lines before, 394 after).
- Backup, made first: `T\docs\object-collapse\derive\DERIVE-C2.md.before_fix` (byte-identical copy of the 00:28 file).
- Check applied: `T\docs\object-collapse\reviews\CHECK-DERIVE-C2.md` (not edited).
- Nothing else edited: no spec, no Lean in any root, no review, no page. My two helper scripts (requoting only) are in the session scratchpad.

## 1. The 22 corrections, each applied in the checker's words

| # | Place in DERIVE-C2 | Applied |
|---|---|---|
| 1 | section 3, null-set paragraph | the minus sign of law (T) with the rods kept |
| 2 | section 3, item 3 | the symmetry needs dμ = dᵈy (premise DMU) |
| 3 | section 3, null-set paragraph | both old/new pairs: the null set "takes both signs, or vanishes, on the cells"; the counterexample sentence restricted to O-iii and O-ii, O-i only where the null set holds a share vector; the topology named |
| 4 | section 5, R3 (ii) | "zero at an occupied o exactly when …, and zero at every option B does not occupy" |
| 5 | section 5, R3 (iii) | COL-13 and Lemma B separated; Lemma B covers cells of positive measure only |
| 6 | section 5, R3 (iv) | w = 1/f on CS-P15's grid, or with no grid on BRIDGE E7 with premise CARRIER-VOL |
| 7 | section 5, R3 (vi) | premise DRAW-AFTER |
| 8 | section 6, Lemma H | heading now "on file: CF-12 `held_vector`, CF-13 `held_lapBeltrami`"; the paragraph on the places without a value (∇f = 0 with f < 1) added |
| 9 | section 11, CS-P15 row; section 12, its row | the label "DERIVED for a body alone outside its content", and the finding against it on file (Document 6) |
| 10 | section 6, after R4's proof | "R4 at full strength" |
| 11 | section 6, R4a (three old/new pairs); section 8, item 2; section 9, "Carried on" | "changes the read density at some place"; Lemma P as the first sufficient condition; LIN-IND sufficient and not needed |
| 12 | section 6, "Not shown here" (1); section 9, item 3 | real-analyticity of r shown under P13; not shown only under the place-by-place reading |
| 13 | section 6, "Not shown here" (2); section 9, item 2 | what is on file for the rulers; R4 on those rods a derivation task |
| 14 | section 11, rows Corollary A3 and law (T) | Corollary A1's hypotheses, HOLD-E among them; STUB-AT-ONCE at T⁻ and T⁺ |
| 15 | section 8, MEASURE-KEPT; section 16, the alarm | all the premises (below, item 4 of section 2) |
| 16 | section 14, OC-1; section 18, item 2 | the paragraph on OC-1's name and on its instance `odds_same_iff_pairwise`, in section 14 and in section 18 |
| 17 | section 14, OC-1c | the card of the check's section 6 (below, section 3) |
| 18 | section 1, row R4 | class column with real-analytic shares; "What is shown" replaced |
| 19 | section 18, item 1 | Lemma H on file; nothing new to place |
| 20 | section 13, E2 | the extension restated on R3, R4b with CS-P15's standing |
| 21 | section 11 | new rows DMU, FILTER-KEPT, DRAW-AFTER, CARRIER-VOL, A's units |
| 22 | new section 21 | the checker's section 7, copied (14 objections, and the list of founded objections) |

The checker's section 9 ("For the author") is copied word for word into section 17, after the derivation's own told items.

**Where I changed the checker's words, and why (each a number-test fix; the meaning is the same):** correction 5, "at a single place" became "at an isolated place"; correction 17, "a normed space E of places with more than one point" became "a nontrivial normed space E of places (`Nontrivial E`)" (the Lean hypothesis), and "at one place" became "at some place y₀". In section 21 and section 17, labels quoted by the checker in straight double quotes are written ‘…’ (as the derivation writes labels), so that only the author's words and the objections stand in double quotes.

## 2. The four changes of the result

1. **R4 is stronger than written (F2, V24).** Section 6, "R4 at full strength": an interior point of a level set of r forces c = 1, and the clock rate and the read density are unchanged at every place, under P13 (H harmonic) and under the place-by-place reading (unique continuation, Aronszajn), in every d. LIN-IND is not needed (R4a); under P13, r is real-analytic and every level set of a nonconstant r has measure zero. The DOES NOT AGREE item (V24, "Not shown (1)") is fixed: under P13 it is shown; only the place-by-place reading keeps it open (Morrey's hypotheses not checked). Physics instruction 9: the earlier version was weaker than the mathematics; this is said at the place.
2. **R4's premise is contradicted on file (F1).** Section 6, new paragraph "R4's premise on file": what was claimed (every wave outside S changes its odds, except one level set of r, on CS-P15's rulers labelled "UNTRACED for several bodies"); what the file shows (laid into one grid, CS-P15's rulers are Document 6's D0-R / s_A: no value where the forces cancel with f < 1, the centre of every body included; inside every round amount, and in every empty gap inside a round shell, not the rods of Document 6's R4 line; the residual −(2G/C²)∫_r^∞ 4πr′ρ̃ dr′, nonzero at every place of a round arrangement under the top frequency with A5 that R4 needs; for arrangements that are not round the rods on file are not yet derived); why it narrows (Document 6's derivations, checked; no premise of general relativity); **what falls** on the rods on file: Theorem R4, R4 at full strength, R4a, R4b and OC-1c's physics reading for every round arrangement, and with them section 8 item 2, section 9's first "Carried on" line, E2's extension, E1's "(R4b)" (each now points there); **what stands**: R1, R2, R3 (i), (ii), (iii), (v), (vi) for every w, R3 (iv) with no grid on BRIDGE E7 with CARRIER-VOL, the overlap/odds difference, R5, at once, the MEASURE-KEPT result, OC-1, OC-1b, OC-1c's mathematics; **the result restated on R3 alone** (also as a new "Carried on" line in section 9). The name clash is marked: "R4's line" is Document 6's rulers result, not this derivation's Theorem R4.
3. **Lemma H is on file (F3).** CF-12 `held_vector`, CF-13 `held_lapBeltrami` cited at Lemma H, in the gate (G2 of OC-1c; G10 list), in OC-1c's card (step 3 on file), in sections 18 and 19. OC-1c's matrix step is not new; the `Fin d` form is needed only beyond three distance coordinates.
4. **The MEASURE-KEPT result and the alarm (F4).** Section 8 and section 16 now carry: the odds' form (UNTRACED); ONLY-S, or JOINT with an outcome that keeps every pairing of A's outcomes (not a placement); FILTER-KEPT; the moment of the collapse only (later moments not shown, B24 §6 gap 3). A placement on JOINT makes a joint wave's odds depend on A's draw under MEASURE-KEPT too (such a wave is in S). A4 alone does not decide the alarm; A4 with N5's part (d2) does.

## 3. The freeze statements

- **OC-1:** the Lean statement is unchanged (V32 AGREE); correction 16's paragraph on its name is added. Its words gain one parenthesis: the f · dr reading holds also with no grid, on BRIDGE E7 with CARRIER-VOL.
- **OC-1c:** changed. Output (b) is now "with f^± → 1 at infinite distance: ∀ c, (interior {y | f⁻ y = c * f⁺ y}).Nonempty → c = 1 ∧ ∀ y, f⁻ y = f⁺ y"; corollary: if ρ̃⁻ y₀ ≠ ρ̃⁺ y₀ at some place y₀, every level set has empty interior. LIN-IND is dropped from the inputs. Its core, as compiled in the checker's scratch, is written into section 14 exactly:

```lean
theorem ratio_on_open_forces_one {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    [Nontrivial E] {fm fp : E → ℝ} (hm : ∀ y, 0 < fm y) (hp : ∀ y, 0 < fp y) {c : ℝ}
    (hc : 0 < c)
    (hH : AnalyticOnNhd ℝ (fun y => fm y ^ 2 - c ^ 2 * fp y ^ 2) univ)
    {V : Set E} (hV : IsOpen V) {y0 : E} (hy0 : y0 ∈ V)
    (hratio : EqOn fm (fun y => c * fp y) V)
    (hm1 : Tendsto fm (cocompact E) (𝓝 1)) (hp1 : Tendsto fp (cocompact E) (𝓝 1)) :
    c = 1 ∧ ∀ y, fm y = fp y
```

  'Harmonic implies real-analytic' (for hH) is the mathematics still to supply; the place-by-place form needs unique continuation (not in Mathlib), named. G8 stays N = 3.

## 4. Edits beyond the 22, made so the file does not contradict itself (each follows from the four changes)

Section 1: R1 and R3 rows' "Rests on" (DMU; FILTER-KEPT, CARRIER-VOL, DRAW-AFTER). Section 2: a pointer from CS-P15's rulers to their standing. Section 6: "Not shown here" (4) (the only common multiple left is 1); "At once" (Corollary A3's hypotheses named). Section 8: item 1 (BRIDGE E7 with CARRIER-VOL), item 3 (DRAW-AFTER). Section 9: item 1 (LIN-IND not needed; measure zero under P13; on CS-P15's rulers); N5's part (ii). Section 10: OC-1c's G2; G10's list. Section 11: LIN-IND row's use; the Mathematics row (harmonic functions, analytic hypoellipticity, Aronszajn). Section 12: the line of unreviewed laws. Section 13: E1's "(R4b)" pointer. Section 15: OC-1c's physics derivation (c = 1). Section 16: the strength paragraph (what was weaker, what is narrowed, the conditions put back), the alarm's last sentence. Section 17: a told item (4) with the result on R3 alone. Section 19: Codex's list. Section 20: the checker's files.

## 5. Checks run on the corrected file (`GR-Dec 3\project\tools`)

- `check_words.py`: 0 in our own sentences (11 in Lean names, as before).
- `check_numbers.py`: APPROX 0, CHOICE 0, VALUE 0 (the six CHOICE hits of my first draft reworded; 33 quoted hits apart, the objections and the author's words).
- `check_quotations.py`: 14 quotations; every quotation of the author is found word for word (all in `wp10_gr\chris_words_2026-11-12\`; msg_1381 and msg_1195 also in `GR-Dec 3\chris_words\`). Two hits are not his words: objections 5 and 6 of section 21, which stand within the tool's 400-character reach of item 4's quotation of him. They are objections, double-quoted as the number test asks.
- No Lean compiled (none written); the checker's `CheckC2_compile.log` (8 statements, three standard axioms) and `check_c2_output.txt` (18 of 18 True) were read, not rerun.

## 6. Physics instruction 9 (no watering down), told

- **Narrowed:** R4, R4a and R4b (and so "every wave outside S changes its odds, except one level set of r") are no longer claimed for the rods on file in any round arrangement, and stay conditional on CS-P15 (UNTRACED) for the rest. Where: section 6, "R4's premise on file", with pointers from sections 1, 8, 9, 13, 14, 16. Why: Document 6's checked derivations (D0-R, T5, P8, RULERS_DERIVATION step 7) contradict CS-P15 laid into one grid inside every round amount; no premise of general relativity is assumed.
- **Strengthened:** R4 (c = 1, no LIN-IND) and the real-analyticity of r under P13; the earlier text was weaker than its own mathematics.
- **Conditions put back** (corrections 3, 5, 7, 15): each names the premise its carrier needs.

Unreviewed laws and imports the corrected results rest on: CS-P15 for several bodies (UNTRACED; contradicted on file inside every round amount), P13, the outcome forms, ONLY-S, OPT-PLACE, the odds' form, JOINT, DMU, FILTER-KEPT, DRAW-AFTER, CARRIER-VOL (UNTRACED); Corollary A3's HOLD-E (HYPOTHESIS); MEASURE-KEPT (IMPORT); a top frequency (NOT FIXED) and A5 (UNTRACED).

## 7. For the author (exact sentences)

Under P-WAVE-KEPT, your idea's derivation now shows that a collapse changes the odds of another wave B, at once, exactly when it changes the integral of f · dr between some two of B's occupied options (with no common grid, on BRIDGE E7, reading the odds' unit of volume as A's carrier's own), and that B's draw then depends on which outcome the collapse drew. It does not yet show which waves this reaches on the rods Document 6 derived: the stronger statement, every other wave except those whose options all lie on one closed set of places with no interior point, rests on rulers (CS-P15 laid into one grid) that Document 6 found are not the rods inside any round amount, so that step is a derivation task with your f · dr method. Under MEASURE-KEPT (an import), a collapse leaves unchanged, at that moment, the odds of every wave whose own shares and filter it does not change.

## 8. For the controller

- Freeze: OC-1 (statement unchanged; decide its name per correction 16), OC-1b (unchanged), OC-1c (corrected card, section 14).
- The step from the collapse to w at B's options on Document 6's rods (section 9, item 2) is the open derivation task that now carries the author's "every other particle" on the rods on file.
