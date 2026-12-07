# FIX-ADDITIONS-1 · hand-back: the one round of fixes after CHECK-ADDITIONS-1

**State:** DONE, Sunday 6 December 2026, 05:40 to 05:50 PST (by `date`). Fixer: a Claude agent (Opus), on the project manager's brief of about 05:43 PST. **22 of the 23 corrections applied**, each in the checker's words, each with a note *(Fix-A1 N)* at its place; **correction 5 not applied** (its file is in a Lean root; section 1). No sub-agent; no `lake build`; nothing written in `patterns`, `patterns_codex`, `gemini` or any Lean root; FROZEN.json, FROZEN_PROPOSED_ROUND3.json, the core files, HANDOFF, FOR_CHRIS, the SPECs and the pages not touched; no Downloads folder opened or listed.

Read first: `PHYSICS_RULES.md` 7 to 14 (as handed by the harness) and `PROOF_GATE.md`; `specs\THEORY_STEP_BRIEFS.md` T1, T2, T9 and its standing addition of 00:13; `specs\SERIES_WAVE_1_MESSAGES.md`, the standing additions of 01:15 and 03:51 (no sub-agents); `reviews\CHECK-ADDITIONS-1.md` whole.

TR = `TR\`.

**How.** Before editing, the checker's own `CHECK-ADDITIONS-1_work\find_old_texts.py` was run again: all 24 old texts found exactly once. Each file was copied beside itself as `<name>.before_fix_additions1`, then edited once, in one pass, with the Edit tool only (each old text unique, or the edit refuses). Where the file's convention puts a fix note inside a table cell (DERIVE-C2-FDR's rows, DERIVE-SHARE-M's INTEG row) the note stands inside the cell; in the al-7 release text the notes stand in the list "Fix notes on the al-7 text above", which the file marks as not part of the release text. Where the checker's Lean carries a statement the derivation now cites, the note names its file: `LEAN\patterns_codex2\check_additions_1\CheckAdditions1.lean` (`shift_total_keeps_amount`, `integ_of_pos_inside`, `packet_k_measurable`, `no_floor_no_least`, `floor_without_least`, `a8_class_breaks`, `one_point_norm_one`, `one_point_pass_empty`) or `...\check_additions_1\TickCopy.lean` (`step_top_ae`); no Lean is copied into a derivation.

**Verified:** `reviews\FIX-ADDITIONS-1_work\verify_fix_additions1.py` reads every old and new text from the check's own section 7 (24 pairs) and, with the *(Fix-A1 N)* notes taken out, finds each new text exactly once and each old text gone (or, where the new text holds it whole, once inside it): 23 pairs APPLIED, correction 5 NOT APPLIED (`verify_fix_additions1_output.txt`). Line endings kept (CRLF throughout, before and after).

---

## 1. The 23 corrections

| # | File (TR `docs\...`) | Place | Applied | Note |
|---|---|---|---|---|
| 1 | `object-collapse\derive\DERIVE-C2-FDR.md` | section 5, the F4 paragraph ("Where the amounts kept is not an extra premise") | yes | DMU and the share totals named at the step; the stronger form went in: under P13 with every other amount and share kept, A3.1 holds **exactly when** 𝓜̃_A is kept (`shift_total_keeps_amount`). |
| 2 | same | section 10, row "Amounts kept in Lemma RO" | yes | the one-wave case DERIVED from A3.1 and law (T)'s totals; the general row stays UNTRACED (d2). Note inside the label cell. |
| 3 | same | section 1, Lemma RO's row, premises cell | yes | note inside the cell. |
| 4 | `object-granularity\derive\DERIVE-TICK.md` | section 2, "Occupied mode" | yes | the blanket almost-everywhere sentence now says which Lean carries it (TK-1 to TK-4, TK-8) and that TK-5's `step_top` keeps `∀ j`, its a.e. form being `step_top_ae`. |
| 5 | `LEAN\patterns_codex2\derive_tick\DeriveTick.lean` "(and its copies)", module docstring | lines 19 to 20 | **no** | see below. |
| 6 | `collapse-minimum-step\derive\DERIVE-SHARE-M.md` | section 2, the INTEG row | yes | label: HYPOTHESIS (mathematics); DERIVED on POS with CB-INSIDE; the step checked in Lean. Note at the end of the cell. |
| 7 | same | the "Fixed" paragraph | yes | "by hand and not yet checked" replaced by "checked by CHECK-ADDITIONS-1, in Lean". |
| 8 | same | the short answer, item 4 | yes | POS named for the boundary class (`boundary_group_db`'s `hpos`). |
| 9 | same | section 13, objection 2 | yes | (L) at a place (AXIOM); on every platform clock R2 (DERIVED). |
| 10 | same | R10 | yes | "named from memory" added to the generator premise. |
| 11 | same | section 12, For the author | yes | "named from memory, not read at their sources" added to the two observations. |
| 12 | `gr-doc11-beyond\derive\DERIVE-RAINBOW-EDGE.md` | section 0, the fourth block's head (A2) | yes | the mark of L11 taken off G2 (d), (e), K3 and I-6. |
| 13 | same | section 0, line 20 (A33) | yes | the mark of L11 added to the reading of his "it"; the class itself labelled mathematics (G7). |
| 14 | same | 6.1's head (A14) | yes | back to the check's C1 scope; the own-surface statements listed as mathematics. |
| 15 | same | 6.1 (i), fourth bullet (A15) | yes | the mark of L11 on the reading only; G2 with K3 named as mathematics with no reading. |
| 16 | same | al-7, second paragraph, first place (two old texts) | yes | see section 2. Note in "Fix notes on the al-7 text above". |
| 17 | same | al-7, second paragraph, third place | yes | see section 2. Same list. |
| 18 | same | section 13a, R17 (A26) | yes | the mark of L11 with RE-P15 added. |
| 19 | same | 6.1 (iii), last bullet (the check's C36) | yes | the mathematics with no reading; the boundary sentence with L11. |
| 20 | same | section 9, N13 (the check's C38) | yes | same split; note on the FIX C38 sub-line. |
| 21 | same | section 9, N14 (the check's C25) | yes | the reading names the causal boundary; note on the FIX C25 sub-line. |
| 22 | `collapse-minimum-step\derive\DERIVE-GC.md` | 6.1, first bullet | yes | whose step it is, and "floor" as the stronger statement (`no_floor_no_least`, `floor_without_least`). |
| 23 | same | 4.2, "A8 at every k cannot be dropped" | yes | the by-hand sentence now cites its Lean. |

**Correction 5, not applied, and why.** Its file, `LEAN\patterns_codex2\derive_tick\DeriveTick.lean`, lies in a Lean root (`patterns_codex2` holds `lakefile.toml`), which this brief forbids editing, and the brief limits the fix to files inside TR. Its one copy inside TR, `docs\object-granularity\derive\scripts\DeriveTick.lean`, is byte-identical to it (sha256 `9a68a4f972ea4f6b…adb1d67d4`, both), and FROZEN.json's "proved" lines for TK's four frozen statements (`pure_time_band`, `family_attains_band`, `attains_only_band`, `time_part_band`) name that sha256 for "the file on disk"; editing one copy alone would split the two copies and that hash while two freeze checkers read. The derivation's own sentence (correction 4) is narrowed, so the markdown no longer says more than the Lean. For whoever applies it to both copies at once (with a note at the next freeze merge): Old: "(the window, the band, the two ends, the top, positivity, zero wavenumbers) is now almost⏎everywhere" → New: "(the window, the band, the two ends, the top, positivity, zero wavenumbers) is now almost⏎everywhere in TK-1 to TK-4 and TK-8 (`step_top`, TK-5, keeps `∀ j`; its a.e. form is CHECK-ADDITIONS-1's `step_top_ae`)" (⏎ the file's line break; the new words stay on line 20, so no line number of the file moves, and `DeriveGC.lean`'s citations of `DeriveTick.lean` line numbers stay true). It is a docstring: no statement and no proof changes.

**Strength.** Strengthened, in the checker's words: 1 (an equivalence), 2 and 3 (a derived case no longer labelled only UNTRACED), 6 and 7 (a by-hand step now checked in Lean, label DERIVED on POS with CB-INSIDE), 12, 14, 15, 16, 17, 19, 20, 21 (marks of L11 taken off mathematics that holds without it), 22, 23. Narrowed, each in the checker's words and for the checker's reason (physics item 9, told here): 4 (the blanket a.e. sentence narrowed to the Lean that carries it), 8 (the boundary class needs POS), 9 ((L) is about readers at a place; between platforms the sameness is R2, DERIVED), 10 and 11 (a premise and two observations marked "named from memory"), 13 and 18 (a reading that rests on L11 now carries its mark). Nothing narrowed beyond the checker's words; nothing added beyond the 23 and their notes.

---

## 2. The al-7 sentences this fix changes (for the next consistency pass)

DERIVE-RAINBOW-EDGE, section 9, the al-7 text, second paragraph. Only these two sentences change; the first paragraph and the [Z] block are unchanged. Each old sentence stands exactly once in `GR\HANDOFF.md` and once in `GR\FOR_CHRIS_WHEN_HE_RETURNS.md` (read, not edited), so each can be replaced there as it stands.

**(a) Correction 16, the paragraph's first sentence.**

Old:
> With his premise read as Document 6's L11 (the reading this derivation takes; his words do not carry it), along a quantum's path, the frame it is with at each moment being an observer at its place, on a platform or in any motion below C (a chain of 3.8): the quantum is on or inside that frame's own surface exactly when the frame's clock rate in A's units, φ = f/γ, is at most Q = 2G·𝓜_inside/(C²R) at the quantum's place, and on it exactly when the two are equal; the surface depends on the frame through φ alone ( `own_surface_along_quantum_path`, Lean proof to come).

New (two sentences):
> Along a quantum's path, the frame it is with at each moment being an observer at its place, on a platform or in any motion below C (a chain of 3.8), with no reading of any surface as a boundary: the quantum is on or inside that frame's own surface exactly when the frame's clock rate in A's units, φ = f/γ, is at most Q = 2G·𝓜_inside/(C²R) at the quantum's place, and on it exactly when the two are equal; the surface depends on the frame through φ alone ( `own_surface_along_quantum_path`, Lean proof to come). With his premise read as Document 6's L11 (the reading this derivation takes; his words do not carry it), that surface is the quantum's causal boundary at each moment.

**(b) Correction 17, the sentence on "It keeps moving and you never reach it."**

Old:
> "It keeps moving and you never reach it.": with his premise (L11), "you never reach it" holds exactly along the chains whose clock rate stays below Q at the quantum's place, and the whole sentence along those of them whose clock rate keeps changing; such chains exist, with a surface that only recedes, exactly on the stretches of the path along which the amount inside and the clock rate stay above a positive number; on a path to infinite distance their energy factor relative to the platforms tends to infinity, and their limit is the motion of light, which no observer has (special relativity at a place, L2).

New (two sentences):
> "It keeps moving and you never reach it.": with his premise (L11), "you never reach it" holds exactly along the chains whose clock rate stays below Q at the quantum's place, and the whole sentence along those of them whose clock rate keeps changing. With no reading, such chains exist, with a surface that only recedes, exactly on the stretches of the path along which the amount inside and the clock rate stay above a positive number; on a path to infinite distance their energy factor relative to the platforms tends to infinity, and their limit is the motion of light, which no observer has (special relativity at a place, L2).

In one line: (a) the reading L11 moves off G1 and G3 onto a new closing sentence ("With his premise read as Document 6's L11 (...), that surface is the quantum's causal boundary at each moment."); (b) the reading ends at its clause, and "With no reading, such chains exist, ..." starts a new sentence. The first paragraph's "every sentence below that begins "with his premise" rests on this reading" stays exact: the new first sentence does not begin so, and the new closing sentence does.

---

## 3. The word and number tools (GR `project\tools\`, run on each changed file, before and after)

| File | `check_words.py` after | new word hits | `check_numbers.py` after (FAILED: APPROX, CHOICE, VALUE) | new number hits |
|---|---|---|---|---|
| DERIVE-C2-FDR | exit 0; 0 own | none | exit 0; 0, 0, 0 | none |
| DERIVE-TICK | exit 0; 0 own (3 in Lean names, as before) | none | exit 1; 0, 3, 11 (as before) | none |
| DERIVE-SHARE-M | exit 0; 0 own | none | exit 1; 2, 19, 16 (as before) | none |
| DERIVE-RAINBOW-EDGE | exit 1; 3 own, all as before: line 306, the author's msg_1120 quoted in a parenthesis the tool does not read as his; line 398 (396 before), the session's question of 25 November quoted (two hits) | none | exit 1; 0, 62, 7 (as before; line numbers after 388 move by 2; the hit at line 288, "one arrangement", is the old K3 clause, now after correction 15's parenthesis) | none |
| DERIVE-GC | exit 0; 0 own (6 in Lean names, as before) | none | exit 1; 0, **7**, 19 (CHOICE 6 before) | **1** |

The one new hit: DERIVE-GC line 204, CHOICE "three places", in correction 22's own words ("carried here by the fixer beyond the check's three places"). Read: it names how many places of CHECK-DERIVE-GC's text the check listed for its Fix 2, a label of a document, not a case of the physics (G3 lets labels pass); kept in the checker's words, for the next check to confirm or reword. Every other difference is in the APART totals of numerals (not failed): section numbers, the notes' "Fix-A1 N", "TK-1 to TK-4", "total 1", "2Q/C" and the like. Outputs: `FIX-ADDITIONS-1_work\tools_before\`, `tools_after\`.

---

## 4. Seen, not changed (for the next check)

1. **Correction 5** (above): the docstring of `DeriveTick.lean`, both copies, still says every hypothesis is almost everywhere.
2. **DERIVE-SHARE-M, lines 262 and 267**: "Every mode on the causal boundary of every complete packet carries DB and SHARE-M, with no premise on light" (4.3's *(Fix 8 (d).)*) and, in For the author, "for every mode of light (on the causal boundary) of every complete packet": the same boundary class that correction 8 narrows to POS, with POS not named at those places (`boundary_group_db` takes `hpos`; line 158 names POS). The check compared only the "another place" notes, so these are unchecked. Also line 13's older note still reads "the boundary class added, strengthened, told", now beside the POS narrowing.
3. **DERIVE-C2-FDR, the F4 paragraph**: its lead-in "(this fix's reading of A3.1, for the next check)" now stands before a step that CHECK-ADDITIONS-1 has checked. The F2 paragraph's echo ("For the centre shift of one wave with every other wave kept, under P13, A3.1 itself keeps the amount the lemma needs (the F4 paragraph above)") names neither DMU nor the equivalence; it points to F4, which now names both.
4. **DERIVE-RAINBOW-EDGE, "Changes against the published al-7", item 3**: it names the added paragraph by its first words, "With his premise ... without it"; after correction 16 that paragraph begins "Along a quantum's path". The fix note *[FIX A21 (second paragraph) ...]* still holds for the places that keep "with his premise".
5. **DERIVE-RAINBOW-EDGE, 6.1 (i), fourth bullet**: after correction 15 two parentheses stand side by side, "(that the own surface changes exactly there is G2 with K3, mathematics, with no reading) (in one arrangement, wherever one of the two surfaces has a place, K3)"; a question of form only.
6. **No state line** was added to the five derivations (the brief: nothing beyond the 23); a reader meets "(Fix-A1 N)" with no key in the file. This hand-back is the key: N is CHECK-ADDITIONS-1's correction number.
7. **DERIVE-GC line 204**: the number tool's CHOICE hit "three places" (section 3).

---

## 5. Premises and labels

The fix adds no premise and no law. The labels it moves are the checker's: DMU (UNTRACED) named at the F4 step; the one-wave case of the amounts kept DERIVED under P13 with DMU (P13 and the other waves kept stay UNTRACED, d2); INTEG DERIVED on POS with CB-INSIDE (POS as P3, its form through MOM-SPLIT, IMPORT reduced; CB-INSIDE UNTRACED); the generator premise and the de Broglie and Compton observations marked named from memory (IMPORT; OBSERVED, not read at their sources); L11 (HINT on his words, Document 6's reading) and RE-P15 (UNTRACED) placed exactly where a sentence reads his words or the session's, or calls a surface a boundary. **Unreviewed laws and imports the fixed passages rest on:** P13, d2, DMU, CB-INSIDE, RE-P15 (UNTRACED); MOM-SPLIT (IMPORT, reduced); A3 and A4 (UNTRACED) for TICK and GC; L11 (HINT). None is general relativity's.

## 6. Files

- Derivations (each with `<name>.before_fix_additions1` beside it): TR `docs\object-collapse\derive\DERIVE-C2-FDR.md` (sha256 after `53863c69…f823`); `docs\object-granularity\derive\DERIVE-TICK.md` (`f24a99b1…bc7d`); `docs\collapse-minimum-step\derive\DERIVE-SHARE-M.md` (`8ab7033c…45a0`); `docs\gr-doc11-beyond\derive\DERIVE-RAINBOW-EDGE.md` (`402be5aa…fb94`); `docs\collapse-minimum-step\derive\DERIVE-GC.md` (`5f51bd89…c238`).
- This hand-back: TR `reviews\FIX-ADDITIONS-1_HANDBACK.md`.
- TR `reviews\FIX-ADDITIONS-1_work\`: `verify_fix_additions1.py`, `verify_fix_additions1_output.txt`; `tools_before\`, `tools_after\` (the word and number tools' outputs, per file).
