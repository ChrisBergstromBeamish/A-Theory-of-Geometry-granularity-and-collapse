# FIX-DERIVE-TICK · Hand-back

**State:** DONE, Sunday 6 December 2026, 01:43 to 02:03 PST (by `date`). The 13 corrections of `docs\object-granularity\reviews\CHECK-DERIVE-TICK.md` (section 10) are applied to `docs\object-granularity\derive\DERIVE-TICK.md` in the checker's words, each with a note at its place. Backups first, beside each file: `derive\DERIVE-TICK.md.before_fix` (sha256 `f77ff321…357af`, identical to the file before the fix), `derive\scripts\DeriveTick.lean.before_fix` and `scripts\DeriveTick_compile.log.before_fix`, and in `LEAN\patterns_codex2\derive_tick\` `DeriveTick.lean.before_fix` (sha256 `19c1b7df…2187`) and `compile.log.before_fix`. Fixed derivation: sha256 `77c9a5033ec8b3107871310218b5235e2b96c1c6cf027b6780431885471edd36`, 330 lines (105 lines changed or added, 59 replaced). Not touched: `DERIVE-GRAIN-PREMISE.md` (its fix goes through SERIES-ALIGN-10), any SPEC, any review, any Lean root. No `lake build`; nothing written in `patterns`, `patterns_codex` or `gemini`.

## Checks run before this hand-back

- **A script** (`LEAN\patterns_codex2\fix_derive_tick\verify_fix_tick.py`, output `verify_fix_tick_output.txt` beside it): 85 lines PASS, "ALL PASS". Each correction's new text found exactly once (33 fragments); each replaced text gone (24 checks), except old phrases quoted on purpose inside a note that says what was claimed (correction 3's sentence, 1 in its note and 2 in the summaries; correction 4's sentence, 1; correction 5's "none", 1; "R7 (by hand, with checks)", 1). The check's section 14 found word for word (3 items); its section 13 found item by item (12), with three allowed changes named below.
- **Listed words:** the script's own scan and `project\tools\check_words.py`: 0 in our own sentences; 3 hits, all the Lean name `Measure.count`. One listed word that the deriver had written (the word for an observation, in section 0's list of hints) was replaced: that place now reads "a HINT or a decision row on file".
- **Numbers:** `check_numbers.py` flags the 3 statements over every pair of observers and the 4 version labels that the deriver already reported, and 7 places of the constant κ (y = 1.16556118520721130683391797796, κ = 0.724611353776708475738990453526, 1/κ = 1.38005013968930094800563000321, 30 digits shown, 50 carried in the checker's script; recomputed here at 60 digits, the same digits). κ is max over x > 0 of (1 − cos x)/x, fixed exactly by tan y = 2y: a number the mathematics produces, so it passes the number test (PROOF_GATE G3). No chosen case.
- **The author's words:** every quotation checked byte for byte at its source by the script: msg_137, msg_996, msg_1104, msg_1384 (both archives, `wp10_gr\chris_words_2026-11-12\` and `GR-Dec 3\chris_words\`, including "I think it was wavelength"), RL-617, RL-621, RL-622 (`design-engine-round-loop\DECISIONS.md`). All exact. No new quotation of his was added. The two II-gran sentences quoted (not his words) were read at source, `wp47_four_part_sequence\appendices\II-granularity.md` lines 268 and 467.

## Each correction: place, applied or not, why

| # | Place | Applied | What and why |
|---|---|---|---|
| 1 | Section 1 R1; section 11 card | Yes | "on A3 and A4 only" becomes A2, A3, A4 and the band, as section 4's proof uses. A narrowing of the premise claim, told at both places. |
| 2 | Section 17 TK-2 (and the optional part: TK-1, TK-3, TK-4) | Yes, with the optional part | `htwo`, `hband`, `hk` (and the top, positivity and the window) are now almost everywhere in the scratch Lean and in the cards; TK-2 and TK-3 are one exact equivalence for every mode measure (section 5, new paragraph; R2; section 2). The optional part was taken because it strengthens TK-1, TK-3 and TK-4 and makes the file consistent. |
| 3 | Section 5 first sentence; section 10 item 2; section 11 card | Yes | "Every declared domain" becomes every internal space's declared domain, with the optical comparison domain in the checker's words (every packet strict, no positive least frequency, infimum 2·arccos(η)/ω_max attained by none). R3 and the premise table now name the optical domain as well (consistency). |
| 4 | Section 1 R7; section 8.4 (T5); section 8.5 first item; section 11 card | Yes | T5 is a lower bound for every packet of the class (`class_floor_zero`), and the class's least step exactly when the class admits modes at ω_floor and ω_floor + Δ (`class_tick_attained`); the general counterexample (section 8.4, new paragraph); a new premise-table row and section 10 item 9 for the admitted frequencies. |
| 5 | Section 15, last item | Yes | The law list now names A3 and A4 (and A1's conditions, A6, A7, SUCC-OPT, NEAREST); "none" is gone. Brief item 4, first finding. |
| 6 | Section 1 R3; section 11 card | Yes, second option | The continuity of t ↦ A(0, t) and the least step's attainment are now in the scratch Lean (`continuous_pure_pairing`, `least_step_attained`, `least_step_strict`; card TK-8), so "strictly below the least pure-time step" stands at full strength rather than being reworded per step. Section 2's by-hand continuity now cites them. |
| 7 | Section 16, Premise 1, the observation | Yes | In the checker's words, with one word changed (below). Plus brief item 4's sentence, in bold at the same place: "So the deciding observation decides nothing about A3 and A4 until η_max (K-M3.5, NOT FIXED) is fixed." |
| 8 | Section 9 item 2; premise table row | Yes | ħ is one constant on every platform clock for every packet, from A3.2 and the clock step; 3.6 is its instance for one spin packet. |
| 9 | Section 19 sibling item; section 21 item 3 | Yes | DERIVE-GRAIN-PREMISE's floor is strictly below the class's least step at every η_max < 1 (`class_floor_strict`, factor 5/4; by hand 1.38005013968930094800563000321). The fix of that file itself is left to SERIES-ALIGN-10. |
| 10 | Section 13, G8 | Yes | "TK-4 is TK-1 with one lemma (`pairing_of_k_zero`); it may be frozen as a corollary in TK-1's file." Also in the TK-4 card and section 21 item 2. |
| 11 | The brief's summary of statement 4 | Not applied: not in the derivation | The derivation already says "no pure-time passing successor" (R4, section 6). Nothing to change in this file. |
| 12 | State line; section 23 | Yes | "prints 25 lines" now says 25 lines of checks plus a 26th, "ALL TRUE", which the saved file omits. The script was rerun on a copy: the same 26 lines; the console output is now kept as `scripts\tick_checks_run.log`. |
| 13 | Section 19 alarm check; section 20 item 2 | Yes | F is read, by name, as the class's top angular frequency; his words leave open whether F is that frequency or its unit. "(When the class admits modes at ω_floor and F, correction 4)" was added to the internal-space form, for consistency with correction 4. |
| A-1 | Section 8.5, cap binding (an addition of the check, not a correction) | Yes | The sharper strict lower bound (1 − η)/(κ(E_cap,O/ħ − ω_floor)), by hand, with the checker's Lean at ω_floor = 0 (`pure_time_five_fourths`, `class_floor_strict`); the interval of the least step where the cap binds. It was needed because the check's section 14, item 1, which this file now carries word for word, uses κ. |

**Words changed from the checker's text, because of the list of words not written:** in correction 7, the checker's two verbs from that list now read "decides against the chain" and "decides nothing". In objection 6, the objector's verb from that list now reads "a least step cannot stand with Lorentz invariance". In objections 3 and 12, "this check's section" now reads "CHECK-DERIVE-TICK section". The meaning is unchanged in each case.

## Brief items 3 to 5

- **The checker's proved statements, cited by name and file** (`LEAN\patterns_codex2\check_derive_tick\CheckTick.lean`):
  - the class tick at η = 0 as a lower bound for every packet of the class, `class_floor_zero` (R7, 8.4, the card, TK-7);
  - attainment exactly when the class has modes at ω_floor and ω_floor + Δ, `class_tick_attained` (same places). The "only if" rests on `attains_only_band` where the band binds and on E0's equality case, by hand, where the cap binds; section 8.4 says so.
  - the general counterexample (discrete frequencies, lowest two s₀ and s₁, E_cap,O < ħ(s₀ + s₁)/2: no packet of the class has a pure-time zero), section 8.4, cited to CHECK-DERIVE-TICK section 9.3, by hand with its script F5;
  - TK-2 and TK-3 as an exact equivalence, `family_attains_ae` with `attains_only_band` (section 5, R2, card).
  - "By hand" is replaced where the Lean now carries the statement: T5's heading and proof, section 12's "Carried", the card's TK-6 citation, the TK-6 and TK-7 cards, and section 0's note on LS section 4 (now `zero_energy_floor` at ω_lo = 0). It stays where only hand work carries the statement: the equality cases of 8.1, the upper end of 8.2, the counterexample, the sharper κ form, and TK-5's max form.
- **The two findings:** the law list (correction 5) and the observation (correction 7 plus the bold sentence), both above.
- **Objections and "not yet understood":** the check's section 13 is the derivation's new section 24, each objection with its place, plus a line naming where the founded points are answered. The check's section 14 is in section 12, word for word.

## Consistency edits beyond the 13, same direction, listed for review

- "What this file is": the factor 5/4 and κ named as numbers the mathematics produces.
- Section 2: a sentence saying that every hypothesis on occupied modes is almost everywhere.
- Section 3 (Lemma W) and section 4 (T1's proof): "almost every occupied mode".
- R3: the least-step form, and the optical domain named.
- Section 5's "So on every declared domain on file … attained by none" now cites `least_step_strict` and says "internal and optical"; "over a domain" now reads "over an internal space's domain".
- Section 8.4: a short heading, "The empty and the one-frequency cases", for the deriver's existing last sentences. DT-10's "the larger is the tick" now carries the admission condition.
- Section 10 item 7: the admission condition. Section 12 item 2: "internal space's" and the optical domain.
- Premise table: new rows for the admission hypothesis, the optical domain (IMPORT, PH-P08), the checker's Lean and TK-8. A1's row now names C-LIFT, C-DOMAIN and CAL.
- Section 13 G2 now lists the search for TK-8 (`least_step_exists` minimises ‖x‖ + c|t| over every step and proves the continuity only inside its proof). G7 and G8 now read N = 5.
- Section 17: TK-8 card; TK-6 and TK-7 cards point to the checker's Lean. Section 18: TK-8's physics line. Section 19: the list of what the fix changed. Section 20: item 3, the class tick, told. Sections 21 to 23: the freeze list, Codex's list and the file list.

## Rule 9 list (physics item 9)

- **Strengthened:**
  - TK-1 to TK-4 now take every hypothesis on the occupied modes almost everywhere, so TK-2 and TK-3 are one exact equivalence for every mode measure (correction 2).
  - "Strictly below the least pure-time step" is now carried in Lean, TK-8 (correction 6).
  - T5's lower bound and attainment, the π/2 inequality and E0 from the lower end are now in the checker's Lean, not by hand.
  - Section 8.5 has the sharper floor of A-1.
  - ħ's carrier is widened to every packet (correction 8).
  - DERIVE-GRAIN-PREMISE's floor is shown strictly below the class's least step, with a margin, at every η_max (correction 9).
  - R3's per-packet strictness now reaches the optical domain too (correction 3).
- **Narrowed (each place says what was claimed, what now stands and why):**
  - R1's premise list (correction 1).
  - "Every declared domain on file has a positive least frequency" becomes the internal spaces only (correction 3: sections 5, 10, 11).
  - T5's "exactly … and it is attained" now holds only for classes that admit modes at ω_floor and ω_floor + Δ (correction 4: sections 1, 8.4, 8.5, 11).
  - The deciding observation now decides only once η_max is fixed, or at η = 0 (correction 7, section 16).
  - The law list's "none" (correction 5, section 15).
  - None of these lowers a proved bound: each brings a sentence down to what its carrier proves.
- **False statements corrected:**
  - None of the derivation's mathematical results was false.
  - The sentences corrected as stated wider than their carriers: T5's unqualified "exactly" (the counterexample shows it fails on classes with gaps), "every declared domain on file has a positive least frequency" (the optical domain has none), the law list's "none", and the observation said to decide against A3 and A4 without a fixed η_max.
  - Corrected as inexact: the state line's "prints 25 lines" (correction 12), and the reading of F, now named (correction 13).

## The Lean result

- **Command**, run in `LEAN\patterns_codex2\fix_derive_tick\` on a copy, the way the deriver did: `lake -d LEAN\patterns env lean DeriveTick.lean` (exit 0, no warning, 5.8 s; `compile_fix.log`). The same file, sha256 `9a68a4f972ea4f6b9d456aa777338c8f21f58e7cfc22d5c4fe44c63adb1d67d4` (653 lines), is now in `patterns_codex2\derive_tick\DeriveTick.lean` and `derive\scripts\DeriveTick.lean`, and its log is in `compile.log` and `scripts\DeriveTick_compile.log`. No `sorry` and no `admit` in the file.
- **`#print axioms`, 16 statements, each `[propext, Classical.choice, Quot.sound]`:** `window`, `pure_time_band`, `pure_time_top`, `pure_time_top_zero`, `family_pairing_band`, `family_attains_band`, `attains_only_band`, `family_attains`, `attains_only_family`, `pure_time_top_strict`, `continuous_pure_pairing` (new), `least_step_attained` (new), `least_step_strict` (new), `time_part_band`, `step_top`, `pairPacket_in_family`.
- **The checker's file**, recompiled on an unchanged copy (`CheckTick_copy.lean`, the same command, exit 0, 6.5 s, `compile_checker_copy.log`): 12 statements, each on the same three axioms.
- **Not yet checked by anyone but me:** the three new statements (TK-8) and the almost-everywhere restatements. They compile on the standard axioms. An independent read before the freeze is the controller's call (PROOF_GATE G10).

## For the controller

- The freeze (T3): TK-1 to TK-4 and TK-8 as section 17 now cards them; TK-4 may be a corollary in TK-1's file; TK-6 and TK-7 are conditional, and the checker's `CheckTick.lean` carries TK-7 and the inequality parts of TK-6.
- The card text (section 11) is corrected and ready for SPEC 3.5 (v).
- DERIVE-GRAIN-PREMISE: untouched; CHECK-DERIVE-TICK section 11 goes to it through SERIES-ALIGN-10.

## For the author

At zero overlap, π/ω_max is a floor that no packet beats: every packet whose frequencies lie below ω_max needs at least that long to become distinguishable from its own delayed self, and only a packet with exactly half its action at frequency 0 and half at ω_max reaches it. Every packet whose frequencies are all positive, which covers every space on file, takes strictly longer. For an observer's whole class the tick is at least π/min(ω_max − ω_floor, 2(E_cap/ħ − ω_floor)), now proved in Lean, and equals it exactly when the class has modes at the two frequencies that the attaining packet needs; with gaps in the class's frequencies and a small enough energy cap, no packet has a pure-time step at all.
