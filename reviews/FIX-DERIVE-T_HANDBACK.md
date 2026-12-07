# FIX-DERIVE-T · hand-back: the check's corrections applied to DERIVE-T

**State: DONE.** Sunday 6 December 2026, 02:48 to 03:05 PST (by `date`). One round, by a Claude agent that wrote neither the derivation nor the check. Brief: the project manager's message FIX-DERIVE-T (6 December 2026, about 02:50 PST). Read: PHYSICS_RULES (7 to 14), PROOF_GATE, GR_PROMPT; DERIVE-T whole, its Lean copy; CHECK-DERIVE-T whole, its scripts and Lean; DECISIONS.md row RL-1408; the archive files of msg_611, msg_1162, msg_1397.

**Result.** All 27 corrections of CHECK-DERIVE-T applied in the check's words, each marked *[corr. N]* at its place (`docs\objects-framework\derive\DERIVE-T.md`, now 312 lines, sha256 `170362bb…79a1`; before the fix `DERIVE-T.md.before_fix`, sha256 `368b4978…831c`, the checked text). The check's four Lean statements are carried in word for word and compile. `check_fix.py`: 234 of 234 True. No statement weakened beyond the check's narrowings, each told at its place.

## 1. Method (so that no text of the check was typed by hand)

- `reviews\FIX-DERIVE-T_work\corrections.py` reads every old, new, anchor and added text of the check's section 7 straight from `CHECK-DERIVE-T.md`.
- `apply_fix.py` starts from `DERIVE-T.md.before_fix` every time, applies corrections 1 to 25 from those texts, carries in the check's own lines (objections 14 to 18, its not-yet-understood list, its list of narrowings) by reading them from the check, then adds the notes and the places that must say the same. Every anchor is asserted to occur exactly once before it is used. The file keeps its CRLF line ends.
- `build_lean.py` builds the corrected Lean copy from the deriver's file and the checker's file, by line ranges, and asserts that the carried lines are word for word.
- `check_fix.py` (output `check_fix_output.txt`) checks the result (section 6 below).

## 2. Each correction and its place (section numbers are DERIVE-T's)

| Corr. | Kind | Place |
|---|---|---|
| 1 | narrowed | §1 row DT-1 (offsets free in an open set; q per unit of T); §5 ‘What it gives’ |
| 2 | narrowed | §1 row DT-3 (the ‘so’ sentence on ISO); §7 DT-3 (‘derived on ISO’); §3 row ISO (stated free of the time) |
| 3 | added | §3 new row EXIST-T after A3.4; §4 law list row |
| 4 | label | §2 ‘Jumps and the pairing’ (~ a DEFINITION; not X-20, not GEO-X-17) |
| 5 | carried by Lean | §7 ‘With and without the hypotheses’ |
| 6 | stronger | §1 row DT-2; §6 (iv) (the tilt member by member; ‘along a path’) |
| 7 | narrowed | §1 row DT-6; §8 DT-6, (R-c) (‘(R-c) is (R-b)’ withdrawn) |
| 8 | added | §6 (v) (the rulers allowed to change) |
| 9 | quotation | §0, the condition (RL-1408 quoted whole) |
| 10 | added | §11 ALARM 1 |
| 11 | quotation | §0, the three questions (the bracket) |
| 12 | dating | §0, the session's line of 25 November |
| 13 | DOES NOT AGREE, corrected; narrowed | §13 the bullet on AT_ONCE v0.4 part 8 |
| 14 | narrowed | §0 ‘On file’, the bullet on part 8 |
| 15 | added | §9 (i) (two theorems of one name) |
| 16 | stronger | §9 (iii) Theorem B; §1 row DT-8, ‘Rests on’ |
| 17 | narrowed | §9 (iii) Theorem B′ |
| 18 | stronger | §3 row CB-T |
| 19 | premise named | §14 ‘The burden’ |
| 20 | narrowed (twice) | §14 Extension (1) and (2) |
| 21 | added | §14 ‘The observations that could decide’ |
| 22 | sentence corrected | §11 ALARM 2 |
| 23 | gate G4 | §13 the bullet on the falling family |
| 24 | narrowed | §10 DT-10 (f) |
| 25 | cited | §15 NU-3 |
| 26 | added | §16 objections 14 to 18, in the check's words |
| 27 | recommendation | §12, ‘For the freeze (T3)’, in the check's words |

**Places brought into line with a correction** (each marked with the correction it follows): §1 the carriers of rows DT-1, DT-2, DT-3, DT-4, DT-10, the ‘Rests on’ of DT-3, the B′ clause of DT-8 (corr. 17), the lag-difference clause of DT-10 (corr. 24), the G8 line; §3 a note under the table on the rows ISO, EXIST-T, CB-T; §4 the rows of the moving work step, of ISO to CB-T, of EXIST-T, and the line of unreviewed laws (in the check's section 2 words); §11 ‘ALARM 1 stands’ and ‘ALARM 2 stands’; §12 heading, opening paragraph and the four cards; §15 ‘Shown’, NU-6 to NU-9 (the check's section 9, in its words), ‘For the author’ (5) and (6), the list of narrowings; §17 Files; the state line.

## 3. Item 9 list (no watering down): what was narrowed, what was made stronger

Narrowed, each forced by the mathematics the check gives, and told at its place as claimed, stands, why:

- **Corr. 1.** Claimed: N − 1 offsets free at every value. Stands: free in an open set, each difference below the light time between the two places, in each direction. Why: otherwise T + k does not increase along every worldline and is not a time.
- **Corr. 2.** Claimed: a jump and its compensation are at one moment of every time that keeps the account. Stands: the same, on ISO. Why: `compensation_apart_without_iso`.
- **Corr. 7.** Claimed: (R-c) is (R-b) where e = 1. Stands: (R-c) names one member only once the family is named. Why: the falling and the rising families both have e = 1 and their moments tilt opposite ways.
- **Corr. 13, 14.** Claimed: AT_ONCE v0.4 part 8 is an instance of Theorem T. Stands: it is outside T's class. Why: T concludes for an open set of linear times, and two times are not an open set.
- **Corr. 17.** Claimed: B′ holds where the clock rates at l's parts do not change in time. Stands: where the conversion does not change along the paths of l's parts. Why: the converted rate is c·F + (∂_T c + ∇c·v)·p.
- **Corr. 20.** Claimed: at every change of the Collapse's kind; no open set of linear times. Stands: at every change whose jump and compensation are at separated places (under CONN, every change), on ISO and EXIST-T; linear times of A's description. Why: corr. 2, 3; T1 is not written across places of different clock rates for exchanges by forces.
- **Corr. 24.** Claimed: for every two sites. Stands: at the sites measured. Why: m_ij − m_ji is zero exactly when c − k is the same at those two sites.

Made stronger, each with the check's carrier: **corr. 6** (the tilt holds member by member, with no shared time; `check_algebra.py`), **corr. 16** (Theorem B at N clock rates needs no M-2; `check_discrete.py`, 1 500 members, and its failure without 𝔇 read for the clocks, 297 of 300), **corr. 18** (CB-T's non-strict form is derived from section 2's definition of a time; for T_A + k also from two lines of `check_algebra.py`). I reran both of the check's scripts: 27 of 27 and 12 of 12 True, output identical to the check's.

Nothing else is narrowed. Document 5's theorems are unchanged and general in N.

## 4. The cards as corrected (§12)

- **TC-1 `rate_fixes_no_offset`.** The Lean is unchanged. It carries rates only. The open-set bound on the offsets comes from section 2's definition of a time (`check_algebra.py`); it is not a conjunct and the Lean does not need it. The Lean's q is per unit of the path's own variable, so the factor of DT-1 is 1 + q/r.
- **TC-2 `account_kept_iff_each_moment_balances`.** Unchanged. Its companion is `compensation_apart_without_iso` (a general counterexample): without ISO, the account is kept while a jump and its compensation sit at two moments. DT-3's second sentence is TC-2 with ISO.
- **TC-3 `moments_fixed_by_pairing`.** Unchanged. Its hypotheses are weaker than its words, so it is stronger. Its companions: `moments_agree_where_pairing_reaches` (no CONN; the times agree wherever the class of e meets the worldline of e′) and `offsets_free_between_unreached_groups` (a general counterexample to uniqueness without CONN).
- **TC-4 `onset_lags_decide`, `swapped_pairs_not_enough`.** Unchanged. (f) holds at the sites measured. Its companion is `swapped_pairs_enough_at_most_two_sites`, so three is the least number of sites, a number the mathematics produces.
- **For the freeze (T3), corr. 27, in the check's words:** freeze TC-2 with `compensation_apart_without_iso`, and TC-3 with `moments_agree_where_pairing_reaches` and `offsets_free_between_unreached_groups`, so that the sentences of corrections 2 and 5 are carried by Lean. The check does not list `swapped_pairs_enough_at_most_two_sites` for the freeze.
- **G8.** S = 0, W = 0, T = 0. The four companions are general and are listed to the author. The check's members (in `Fin 2`, `Fin 3`, `Fin 4`) stay in its file and are not carried in.

## 5. The Lean result

- **Corrected copy.** `docs\objects-framework\derive\scripts_T\DeriveT.lean` (sha256 `5bb386ca…ecef`). It holds the deriver's declarations word for word, then the checker's sections C-1 to C-3 word for word (92 lines, namespace `CheckDeriveT`, names unchanged). The backup is `DeriveT.lean.before_fix` (sha256 `8ce1642c…b466`).
- **Compile.** The copy `LEAN\patterns_codex2\fix_derive_t\DeriveT.lean` was compiled with `lake env lean` run from `LEAN\patterns_codex2` (38 s). Exit 0, no error. Three linter notes on unused `simp` arguments in the proof of `compensation_apart_without_iso`, the same as in the check's own compile.
- **`#print axioms`.** All nine statements rest on `propext`, `Classical.choice` and `Quot.sound` only. No `sorry`, `admit`, `native_decide` or `axiom`.
- **Log.** `fix_derive_t\compile.log`, copied to `scripts_T\DeriveT_fix_compile.log`.
- **Not done.** No `lake build`. Nothing written in `patterns`, `patterns_codex` or `gemini`. `patterns_codex2\derive_t\DeriveT.lean` is unchanged.

## 6. The checks of the corrected text (`check_fix.py`, 234 of 234 True)

- **The corrections.** All 32 new or added texts of corrections 1 to 25 appear exactly once. All 25 replaced texts are gone, and all 6 anchors stay once.
- **The carried-in text.** The 5 objections, 4 not-yet-understood items and the list of narrowings, all in the check's words, each appear once. Every note and every edit appears once, at its place. Each of corrections 1 to 27 is marked in the text.
- **Listed words.** None in any sentence the fix brought in, outside quotations. One listed phrase sits inside a new quotation of the author, msg_724, in his words. The project tool `check_words.py` finds the same 2 hits in our own sentences as before the fix. Both are the deriver's: the heading of section 14 and its mention in the state line, where the word is the brief's name for that section, not a law of physics. I left them unchanged.
- **Quotations.** 17 quotations of the author match the archive word for word (straight quotes; only runs of whitespace read as one space). The three quotations of RL-1408 match its row in DECISIONS.md. The project tool `check_quotations.py`: 18 checked, 0 missing.
- **The Lean.** The card statements are the Lean file's own. The log shows exit 0 and nine statements on the standard axioms.

## 7. For the author

The moment is the one time, T_C, whose moments put every jump of the Collapse and its compensation at one moment wherever the two are. Conservation of the amount and of momentum at every moment (A3.1, A3.4) keeps the account only in such a time. Where the pairing reaches every part (ISO, CONN), that time is unique up to relabelling, fixed by the pairing and by no body or observer at rest.

What is not yet understood is which family's moments, if any, are the moments of T_C. ‘The time the observers in free motion share’ names more than one time: the observers that fall freely from rest at infinite distance and those that rise freely and come to rest there both keep the clock of infinite distance, and their moments tilt opposite ways wherever the integral of f · dr along a path from infinite distance is not zero. The size of the onset at a separated site is also not yet computed.

The observation that decides is the triangle test of the onset lags at three or more sites, together with the one-clock lead of the light over the onset; the lag differences then name the family at the sites measured.

Alarm 1 stands. The author (25 November 2026, msg_611): "(3) follows naturally from (1) and (2). If that is correct, then the answer to all three of them is yes."

Questions (1) and (2) give only that one time must be named, not which, so his condition is met for ‘one named time exists’ and not for which time. RL-1408 shows the session's own check added ‘point 2 of the basic premise’.

The author (5 December 2026, msg_1397): "1. Yes, because it seems like this is what I previously said." This stands as the hint that names the free observers' time.

Alarm 2 stands: both earlier documents name the moment by something at rest, and T_C does not.

## 8. Files

- Corrected derivation: `docs\objects-framework\derive\DERIVE-T.md`. Backups: `DERIVE-T.md.before_fix`, `scripts_T\DeriveT.lean.before_fix`.
- Lean: `scripts_T\DeriveT.lean`, `scripts_T\DeriveT_fix_compile.log`; compiled copy `LEAN\patterns_codex2\fix_derive_t\DeriveT.lean` with `compile.log`.
- Scripts: `reviews\FIX-DERIVE-T_work\` in the theory repository: `corrections.py`, `apply_fix.py`, `build_lean.py`, `check_fix.py` with `check_fix_output.txt`, and the reruns of the check's scripts, `rerun_check_algebra.txt` and `rerun_check_discrete.txt`.
