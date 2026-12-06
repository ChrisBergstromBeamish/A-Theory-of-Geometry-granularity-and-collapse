# FIX-DERIVE-THEOREM-A-N · hand-back (the one round of fixes after CHECK-DERIVE-THEOREM-A-N)

**State: DONE.** Sunday 6 December 2026 (by `date`): started 06:28 PST, edits 06:29 to 06:31, scripts and Lean 06:30 to 06:31, checks 06:31 to 06:33, hand-back written from 06:33, finished 06:36 PST. Read: PHYSICS_RULES items 7 to 14 (handed by the harness), `PROOF_GATE.md`, the standing additions of `specs\SERIES_WAVE_1_MESSAGES.md` (no sub-agents: none spawned; searches only inside named folders), `reviews\CHECK-DERIVE-THEOREM-A-N.md` whole, the derivation whole. Fixed file: `derive\DERIVE-THEOREM-A-N.md`, now **CHECKED AND FIXED** (state line, line 3). All 21 replacements applied in the checker's words, each old text found exactly once; none refused. No SPEC, page, FROZEN file, HANDOFF, FOR_CHRIS or Lean root changed; no `lake build`; nothing written in `patterns`, `patterns_codex` or `gemini`.

## 1. The line ends, restored first

- Backup before any change: `derive\DERIVE-THEOREM-A-N.before_fix.md`, a byte copy of the file as checked (sha256 `737a879d…1af68`, the hash the check names; CRLF line ends, as checked).
- `FIX-DERIVE-THEOREM-A-N_work\restore_lf.py` (output `restore_lf_output.txt`) changed only line ends: 313 CRLF to 313 LF, no lone CR; 313 bytes fewer; the text with line ends normalised is identical to the backup (True). Done before the first edit.
- The Edit tool kept LF: the fixed file has 314 LF, 0 CR (one line more: Fix 6a's new row). sha256 after the fix, final: `a279f2572cc5b2bfb33aa8198a79638d530734b68f6280173fd93758da0cd5c1`.

## 2. The 21 replacements

Each marked in the text "(Fix N)", N the check's correction number (6a, 6b; 15a, 15b, 15c for the parts). The marker stands right after the new text, as in DERIVE-ONSET's fixes.

| # | Check's correction | Place in the derivation | Old text found | Line after the fix |
|---|---|---|---|---|
| 1 | 1 | §13 item 3, the V0 finding | once | 300 |
| 2 | 2 | §13 item 4, TA-6 to the author | once | 301 |
| 3 | 3 | §7, TA-6 step 4 (PC named) | once | 175 |
| 4 | 4 | §7, after step 6 ("A per-part X term (PC) never enters") | once | 179 |
| 5 | 5 | results table, TA-6 row, "Rests on" | once | 58 |
| 6 | 6 (a) | premise table: the new row PC after M-2 | once | 90 |
| 7 | 6 (b) | §4, the line of unreviewed laws (PC added) | once | 124 |
| 8 | 7 | §7, A3 (i), last sentence | once | 182 |
| 9 | 8 | §8, NU-T2 | once | 204 |
| 10 | 9 | §7, TA-6's conclusion at its full strength | once | 179 |
| 11 | 10 | §7, R2 ("Elsewhere the clock rates … differ") | once | 196 |
| 12 | 11 | results table, R2 row ("it holds where") | once | 62 |
| 13 | 12 | §9, decider (a) | once | 230 |
| 14 | 13 | §9, the premise as general relativity holds it | once | 215 |
| 15 | 14 | results table, A3 row (ii) | once | 59 |
| 16 | 15 (a) | §7, A3 (ii) | once | 183 |
| 17 | 15 (b) | §11, "Shown" | once | 271 |
| 18 | 15 (c) | §13, "Stronger than the source" | once | 304 |
| 19 | 16 | §9, "Changes are at once" | once | 227 |
| 20 | 17 | §14, the slip | once | 314 |
| 21 | 18 | §10, Card 2's freeze | once | 265 |

Applied with the Edit tool only, one call per replacement, in the order of the check. Each new text is the check's word for word.

**Also applied, outside the 21, and flagged for the project manager:** the brief's item 3 names "R3 and R4 read at N clock rates as the check gives them". The check gives them in section 5, test 5 ("I add R3 and R4 to the derivation's list"), with no old and new text. I added them to the derivation's list of published statements read narrower at N clock rates (§13, "Weaker or narrower than a source", line 304), in the check's words and the page's quotations (page lines 1126 and 1134, found word for word in `GR\doc5\page_visible.txt`), marked "(Fix: CHECK-DERIVE-THEOREM-A-N §5, test 5, adds R3 and R4 to this list)". If the project manager wants the derivation to hold only the 21, this one clause is the single place to take out.

## 3. Lean and scripts

- **Lean.** The checker's Lean (`LEAN\patterns_codex2\check_theorem_a_n\`) carries no strengthened TA-6 and no other form the derivation now cites: `DeriveTheoremAN_copy.lean` is identical to the scratch (sha256 `051dad61…0b927`), and `CheckTheoremAN.lean` adds only the non-emptiness witnesses `card1_witness_beyond`, `card1_witness_class`, `card2_witness`, `card2d_witness`, which the derivation does not cite. So nothing was brought in and the scratch Lean is unchanged. The strengthened TA-6 (Fix 9) rests on Lean on file: `coupling_eq_mixed_deriv`'s second conjunct holds for every τ > 0 (`LEAN\gemini\Proofs\General\AtOnce.lean` line 688, read, not changed). Recompiled: `lake env lean derive_theorem_a_n/DeriveTheoremAN.lean` from `LEAN\patterns_codex2`, exit 0, no error, no warning; `#print axioms`: `at_once_at_N_clock_rates` and `clock_term_absorbed` both `[propext, Classical.choice, Quot.sound]` (`FIX-DERIVE-THEOREM-A-N_work\recompile.log`). Card 2's conjunct (c) becomes an `example` at the freeze (T3), as Fix 18 says, not in this round.
- **Scripts.** No fix touches a script, so none was changed. Rerun with `python -I -B -X utf8`, both seeded:
  - the deriver's `derive\scripts_theorem_a_n\check_theorem_a_n.py`: 13 of 13 True, output byte-identical to `check_theorem_a_n_output.txt` on file (`FIX-DERIVE-THEOREM-A-N_work\rerun_check_theorem_a_n_output.txt`);
  - the checker's `reviews\CHECK-DERIVE-THEOREM-A-N_work\check_ta_n.py`: 21 of 21 True, output byte-identical to `check_ta_n_output.txt` on file (`FIX-DERIVE-THEOREM-A-N_work\rerun_check_ta_n_output.txt`).

## 4. The narrowings and the strengthening (physics item 9, told in so many words)

Each brings a sentence to its carrier's strength as the check gives it; nothing beyond the check's narrowings is weakened, and no result the derivation carries is lost.

- **A3 (i), narrowed (Fix 7, with Fix 8 on NU-T2):** the claim that READ-AO reproduces itself is replaced by: with the clock step, f(T, ·) is set by the places and the amounts at T, which is READ-AO's form only where the probe's ψ per unit amount is set by the places alone; elsewhere the clocks would also depend on the parts' amounts, not yet understood (NU-T2). Carrier: the sympy line of `check_ta_n.py` (the derivative of the probe's ψ per unit amount in m_c is ∂_{x_P}Φ(x_c; x)/m_P).
- **R2, narrowed (Fix 10, Fix 11):** "elsewhere the per-part maps differ" becomes "elsewhere the clock rates at the instrument's parts differ, and whether the per-part maps are one map, and what they are, needs NU-4", and the f · dr condition reads as sufficient ("it holds where"). Carrier: `same_clock_iff_fdr_integral_zero`; NU-4 (a4) open.
- **The V0 finding, its condition restored (Fix 1):** on the closed class it now carries C1 (ii)'s own condition, S1 = 0 at every change with some change altering ψ, and it gains the route at a single change (TA-1 (ii) with 𝒰′ + Ψ_m), both resting on READ-AO and on M-2 (UNTRACED). Carrier: C1 (ii) through TA-3 (d), (e) and CONT; TA-1 (ii) in Lean; `check_ta_n.py` (386 sets with a V0 law and 214 without, the jump kept).
- **A3 (ii), narrowed (Fixes 14, 15a, 15b, 15c, with Fixes 3 to 6 naming PC):** "no condition on X" holds only for a clock term built part by part (PC, now a HYPOTHESIS row of the premise table and in the line of unreviewed laws), on TA-6's hypotheses, W-A3 (UNTRACED at N clock rates) and the clock step's STUB-AT-ONCE among them. Carrier: `check_ta_n.py` line TA-6b (a clock term whose probe difference depends on l's state fails to cancel on 580 of 600 members).
- **TA-6, strengthened (Fix 9; told to the author by Fix 2; Fix 15c):** the conclusion now reaches every part at a positive distance from l's parts, 𝒰_ab = 0 for every part b of l, with the onset of the clock rates about every coupled part at T₀ itself. Carrier: just after T₀ the light from l's change has reached no part at a positive distance, and `coupling_eq_mixed_deriv` needs the vanishing only on some window (T₀, T₀ + τ′), τ′ > 0 (AtOnce.lean line 688: every τ > 0).
- **R3 and R4, read at N clock rates (added to §13's list):** R3's "at once (ŵ ≡ 0) … the amount of energy … the same at every moment" needs X = 0 at N clock rates, and in R4 the parts' entries also gain X_a. Carrier: TA-3 (b) (F = −∇𝒰 leaves Ψ_m(v); the check, 796 of 800 members) and DT-8 (iii).

The other fixes change no strength: decider (a) names the instrument through the clock step (Fix 12); TA-6's reading of the premise in the hypotheses' time is said (Fix 13); section 9's at-once sentence no longer takes A3.4's clause as a source (Fix 16); the slip is told whole (Fix 17); Card 2's (c) goes to an `example` at the freeze (Fix 18).

## 5. For the next-release list: the published places (copied from the check's section 5, test 5; no page changed)

**The published places that rest on V0** (Document 5 v2.24.0, `page_visible.txt` lines; for the next-release list, no page changed here):
- line 33, Section 1 step 3.2;
- line 68, F5.1;
- line 78, F5.3 ("with V0, nothing acts between bodies");
- line 128, item 4;
- lines 646 to 650: Theorem A, Corollaries A1 and A2;
- line 656, Corollary A3 (through A1);
- line 664, C1;
- line 692, the table's row H3;
- line 735, "It shows";
- lines 754 to 760, Theorem B2 (its words for what acts; its step (2) gets V0 from R);
- lines 1105, 1110, 1118, 1152, 1168 and 1201: 3.6 R1, R2 and (vi), the table and "It shows";
- line 1224, 3.7 step 1, and line 2023, 7.4 item 6 (through R1);
- line 1849, Theorem A's physics proof;
- line 1988, 7.4 item 1;
- lines 2069, 2074 and 2079: D5-6, D5-7 and D5-8;
- line 2239, the law list;
- line 2316, B.1;
- line 2346 (NU-2) and line 2367 (NU-5);
- line 3350, Appendix C.

**Published statements wider than the carrier at N clock rates.** They are read so because the page's scope is "an arbitrary distribution of energy" (line 48) and its 3.1 has f·m = 𝓜 at every place. Each is true on its own hypotheses, A4 included, which in one observer's units at N clock rates is DT-8 (iii)'s F·v + X:
- 3.2 (ii), line 640: "Under the at-once law … the amount of energy … the same at every moment". Under READ-AO, F = −∇𝒰 leaves Ψ_m(v) (796 of 800 members); the statement is carried where X = 0.
- line 735's "Under that law every conservation law of A3 holds at every moment, and the clock rate at a moment is set by the arrangement at that moment".
- 3.2 (iii), F_a = −∇𝒰 (TA-1 (iii), (iv)).
- Corollary A3's formula (A3 (i)).
- C1's "exactly when it is the at-once law with F = −∇𝒰" (C1 (i), (ii)).
- R1's and R2's formulas.
- **R3, line 1126, which the derivation does not name**: "at once (ŵ ≡ 0) … the amount of energy … the same at every moment" needs X = 0 at N clock rates.
- **R4, line 1134, also not named**: "the energy the instrument's parts gain is exactly the work of −∇𝒰 … plus the energy of the light and of the bodies". The parts' entries also gain X_a.
- D5-7 and D5-8, and B.1.

(The check gives quotations for 3.2 (ii), line 735, R3 and R4; for the other places it gives the line and the label, copied as given. R3's and R4's quotations were found word for word on page lines 1126 and 1134.)

## 6. Checks on the fixed derivation (run from `GR\project\tools\`, after the last edit)

- `check_words.py`: 0 in our own sentences; 2 in Lean names (two listed words inside the archive search pattern of section 8, a code span quoted as run; the same 2 as before the fix). Exit 0. A scan of mine for the brief's longer list of words, with the three verbs it forbids for a change in time, finds only those same 2, as in the backup.
- `check_numbers.py`: APPROX 0, CHOICE 14, VALUE 0 (before the fix: 0, 12, 0). Each CHOICE read. Twelve stand as the deriver read them (quantifiers "every two places", "one clock rate" naming the published case, DT-10 (e)'s "one clock", "his three objects"). The two new ones are the check's own words: line 230, "and one clock for both" (Fix 12: DT-10 (e)'s single-clock observable, the instrument and the light detector read on one clock), and line 314, "four phrase forms at seven places" (Fix 17: places in the file's text, a label). None is a chosen case carrying a result. Outputs: `FIX-DERIVE-THEOREM-A-N_work\check_words_after_fix.txt`, `check_numbers_after_fix.txt`, `check_numbers_before_fix.txt`.

## 7. Seen, not changed

1. Fix 17's line numbers (56, 62, 163, 195, 205, 286, 289, 313) are the check's, for the file as checked (the backup). In the fixed file, after Fix 6a's new row, the ones past line 89 are one higher (164, 196, 206, 287, 290, 314).
2. §12 objection 6 (line 284) still answers with "the at-once reading's self-consistency is labelled as a consistency, not a derivation"; after Fix 7, A3 (i) states no such self-consistency.
3. §12 objection 1 (line 279), "A3 (ii), TA-6: the clocks do not wait for the light, with no condition", reads wider than A3 (ii) after Fixes 14 and 15 (no condition on a per-part clock term).
4. §9, "Where it stops holding", TA-6 bullet (line 224): "it holds at N clock rates with no condition" and "the X term does not enter", without "per-part"; the results table's TA-6 row (line 58) also says "The X term does not enter", and both state the reach as the places the light has not reached, not at Fix 9's full strength (positive distance, onset at T₀).
5. §9, "The extension" (line 225): "every change acts at once", the same form as the sentence Fix 16 replaced, but citing no A3.4.
6. §13, "Weaker or narrower than a source" (line 304) lists the derivation's narrowings of the page, not the check's narrowings of the derivation's own sentences (section 4 above tells them).
7. The check's section 8 names two new items not yet understood (a reading of the clocks set by the places and the amounts; whether whole classes of changes meet S1 = 0 while some change alters ψ). They are not added to the derivation's section 8; the first is carried through NU-T2 by Fixes 7 and 8.
8. The check's objections 15 to 18 (its section 6) are not added to the derivation's §12.
9. NU-T5 (line 207) writes "the integral of f · dr between the exchanging parts" without "along a path" (the wording of msg_1162); not among the check's places.
10. Line 3's first-written part still ends "Next: the independent check (T2), then the freeze (T3) of the two cards."; the new state sentence before it says the next step is the freeze.
11. The deriver's line 313 (now 314) still reports `check_numbers.py` CHOICE 12; after the fix it is 14 (section 6 above).

## 8. Files

- Fixed: `docs\gr-doc5-at-once\derive\DERIVE-THEOREM-A-N.md`; backup `derive\DERIVE-THEOREM-A-N.before_fix.md`.
- Work: `docs\gr-doc5-at-once\reviews\FIX-DERIVE-THEOREM-A-N_work\`: `restore_lf.py` → `restore_lf_output.txt`; `recompile.log`; `rerun_check_theorem_a_n_output.txt`; `rerun_check_ta_n_output.txt`; `check_words_after_fix.txt`; `check_numbers_after_fix.txt`; `check_numbers_before_fix.txt`.
- Unchanged: the scratch Lean (`LEAN\patterns_codex2\derive_theorem_a_n\DeriveTheoremAN.lean` and its copy in `scripts_theorem_a_n\`), both scripts, the check and its work folder.
