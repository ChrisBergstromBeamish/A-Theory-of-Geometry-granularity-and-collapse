# FIX-DERIVE-FREE-FAMILY · hand-back: the one round of fixes after CHECK-DERIVE-FREE-FAMILY

**State: DONE.** Sunday 6 December 2026, from 06:46 PST (by `date`): the check read 06:46; the derivation copied to `DERIVE-FREE-FAMILY.before_fix.md` and its 24 old texts confirmed once each 06:47; edits 06:47 to 06:55; Lean compiled 06:52; scripts rerun 06:48 to 07:22; the derivation's state line set to **CHECKED AND FIXED** 07:23; this hand-back finished about 07:25 PST. **All 20 corrections applied in the checker's words; none not applied.** Lean unchanged and compiled again (exit 0, three standard axioms); the derivation's script 21 of 21 True and the checker's 42 checks 42 True, every output identical to the stored one. One narrowing of words (FF-A, with its echoes), told in section 3; nothing derived is weakened. PHYSICS_RULES items 7 to 14, PROOF_GATE.md and the standing additions of `specs\SERIES_WAVE_1_MESSAGES.md` read; no sub-agent spawned.

---

## 1. The corrections (CHECK-DERIVE-FREE-FAMILY section 6), each in the checker's words

Before the fix: `check_old_texts.py` (the checker's) on the derivation, 24 of 24 old texts found exactly once. After: the same script on the fixed file finds 21 of the 24 old texts gone and 3 still present, each inside its own new text (corrections 5, 10a, 18 keep the old words and add to them); `FIX-DERIVE-FREE-FAMILY_work\verify_new_texts.py` finds every new text of section 6 (26) and the six objections 18 to 23 of the check's section 5, each exactly once, with the markers removed: 32 of 32 True (`verify_new_texts_output.txt`).

| Fix | Place in `derive\DERIVE-FREE-FAMILY.md` | What changed | Applied |
|---|---|---|---|
| 1 | section 1, row FF-A | words narrowed to section 2's class; the family let go at rest at one moment named outside it (A2 to A5); A6 on SYM | yes, once |
| 2 | section 5.1, "What it gives" (two sentences) | "for a family of section 2's class"; the family outside FF-0's hypothesis, with FF-I's condition d_x e + ∂_Tβ = 0 | yes, two places |
| 3 | section 12, item 6 | the answer for section 2's class only; A6 | yes, once |
| 4 | section 2, B2's criterion | "a function of the place alone (with T_fam = e·T_A − w, by w/e in A's time)" | yes, once |
| 5 | section 5.3 (iii) | the form that must not be closed: (e/(C²f²))·h(t, ·) on S | yes, once |
| 6 | premise table, row FPT | Lean for three distance coordinates; the same theorem of analysis for four or more (IMPORT, mathematics) | yes, once |
| 7 | premise table, row EIK | w of class C^k; source (Evans, ch. 3, §3.2); what it needs (C^k, k ≥ 2; f(z) < e strictly; ker p not characteristic) | yes, once |
| 8 | section 5.4 | w′ = ±n√h₁₁; exactly two families on every interval about z where f < e | yes, once |
| 9 | section 5.7 and section 1, row FF-G | "on a connected open set exactly when"; not tangent where v₁ ≠ v₂; different e: same moments on no open set (G2) | yes, two places |
| 10 | section 5.9; premise row M-2; section 1, row FF-I | M-2's form has no term for rulers that change in time; HP-t's rate γ∂_T f − γ∂_T h(v, v)/(2C²f); a member keeps its e where ∂_T h(v, v) = 2C²f∂_T f | yes, three places |
| 11 | section 6, (C-iv) | "no one energy factor": f_A/√F not one constant near the zero, without bound toward it | yes, once |
| 12 | section 9, item 2 | "no one e (FF-4 (i))" | yes, once |
| 13 | section 9, item 1 | the account not kept at each change whose jump and compensation that family's moments put at different moments (DT-3a); such pairs at every event of the region | yes, once |
| 14 | section 7 (c) | lead_ij − lead_ji = (L_ij − L_ji) + 2(k_j − k_i); L_ij − L_ji computed from f and h after each change and subtracted (R1, R4) | yes, once |
| 15 | section 9, item 1; section 13 (4) | "once the difference of the light times after each run's change is subtracted" | yes, two places |
| 16 | section 9, the bridge | section 2's class; the family let go at rest at one moment outside it; general relativity's synchronous charts include such families; A6 | yes, once |
| 17 | section 13, For the author (1) | "whose velocity at each place is the same at every moment" | yes, once |
| 18 | premise table, after row "claim C" | three rows added: DT-3, DT-4, DT-5, DT-10 (TC-2 to TC-4); `family_time`, f² = e_C²F; the clock rate from the integral of f · dr | yes, three rows |
| 19 | section 12, after item 17 | items 18 to 23 of the check's section 5, word for word | yes, six items |
| 20 | section 12, item 12 | L_ij = L_ji for light paths in one still arrangement; L_ij − L_ji computed and subtracted where the runs leave different arrangements | yes, once |

Every place carries "(Fix N)": 32 markers (Fix 2, 9, 15 at two places, Fix 10 and 18 at three, Fix 19 at six). **Not applied: none.** Edit tool only; every old text was found exactly once before its edit.

**From the brief (item 3), not a numbered correction of the check:** DERIVE-ONSET is now CHECKED AND FIXED (its state line: CHECK-DERIVE-ONSET, FIX-DERIVE-ONSET, 6 December 2026). It is cited as such at the three places the check names (section 1 of the check: the derivation's lines 28, 205 and 306 before the fix): section 0's "On file" list, section 7's last paragraph and section 13's "For the controlling session", each marked "(Fix, brief item 3: DERIVE-ONSET's state)". DO-5 is still a row of the fixed DERIVE-ONSET. Nothing in the derivation rests on it, as before.

The file before the fix: `derive\DERIVE-FREE-FAMILY.before_fix.md` (sha256 `59907575bc14c38a489199632e6e64a3160e2c5412c25dadef99bd43fa96087e`, the same as the derivation's before any edit).

## 2. Lean and scripts

| What | Result |
|---|---|
| Scratch Lean `LEAN\patterns_codex2\derive_free_family\DeriveFreeFamily.lean` | unchanged (sha256 `1612a452f1957843b09561e505c802ddfc366a313c503838c1190b0f032f54ac`, the check's verbatim copy); `lake env lean derive_free_family/DeriveFreeFamily.lean` from `LEAN\patterns_codex2`: exit 0, no error, no warning; `#print axioms` for FF-0 to FF-4: `propext`, `Classical.choice`, `Quot.sound` only (`compile_rerun.log`) |
| The checker's witness copy `check_free_family\CheckFreeFamilyWitness.lean` | compiled again, not changed (sha256 `2f25a7c1…9fa75`): exit 0, five axiom lines, each the three standard axioms (`compile_witness_rerun.log`) |
| The derivation's script `scripts_free_family\ff_checks.py` (sha256 `b571fa69…843e7f`, unchanged) | 21 of 21 True; output identical to `ff_checks_output.txt` (that file carries one more line, "exit 0") |
| The checker's `cdff_checks.py` (A to H) | 28 of 28 True, and its summary line; identical to `cdff_checks_output.txt` (that file carries the timing lines of the checker's run besides) |
| The checker's `cdff_checks_part2.py` (I, P, R) | 14 of 14 True, and its summary line; identical to `cdff_checks_part2_output.txt` (timing lines aside) |
| `verify_new_texts.py` (this fix) | 32 of 32 True: every new text of section 6 and the objections 18 to 23 once each |
| `check_words.py` on the fixed derivation | 0 in our own sentences, 0 in Lean names, 1 in the author's quoted words (msg_611's own word, as before) |
| `check_numbers.py` on the fixed derivation | APPROX 0, CHOICE 8, VALUE 38 (before the fix, run now: CHOICE 6, VALUE 37). The new ones, each read: CHOICE "two places" (Fix 13: the two places of the jump and the compensation of DT-3a, every such pair) and "one still arrangement" (Fix 20: the arrangement a run leaves, every such arrangement); VALUE "e = 1" (Fix 18's row: the instance with A as reference). None is a chosen case that carries a result. |

The derivation's scripts and Lean needed no change: the check gives none, and its witnesses stay in its own file (section 4).

## 3. The narrowings, each in one sentence with its carrier (PHYSICS_RULES item 9: told)

1. **FF-A (Fixes 1, 2, 3, 16, 17).** "Every family that shares a time has one e" and "observers let go at rest at places of different clock rate never share a time" now hold for families whose velocity at each place does not change in A's time, which is exactly FF-0's hypothesis (e and β functions of the place); outside that class the observers let go at rest at one moment at every place share the unit-lapse time with e = f at release, different wherever df ≠ 0 (carrier: CHECK-DERIVE-FREE-FAMILY A2 to A5), and on SYM only one-e families can carry T_C's moments (A6), so FF-B to FF-H, section 7 and section 9's extension are unchanged and the Lean FF-0 is unchanged.
2. **(C-iv) and section 9 item 2 (Fixes 11, 12).** "No energy factor at all" and "no e at all" become "no one energy factor" and "no one e", because what FF-4 (i) carries is that no constant e serves near the zero, while the pointwise reading γ_rel·f_A = f_A/√F exists wherever F > 0 (carrier: FF-4 (i); the check's P4, P7).
3. **Section 9 item 1 (Fix 13).** "In every other family's time the account is not kept at such a change" becomes "at each such change whose jump and compensation that family's moments put at different moments", and such separated pairs exist at every event of a region where the velocities differ, so the premise of general relativity still stops holding there (carrier: DT-3a; FF-G).
4. **The one-clock lead (Fixes 14, 15, 20).** lead_ij − lead_ji = 2(k_j − k_i) holds once L_ij − L_ji, computed from f and h after each run's own change, is subtracted, since R-light gives L_ij = L_ji only for light paths in one still arrangement (carrier: TC-4's lead conjunct, R-light; the check's R1, R4); the lag differences (b) do not need it.
5. **FF-I (Fix 10): a premise named, the statement kept.** FF-I stands on M-2, labelled UNTRACED at every use; M-2's form has no term for rulers that change in time, and on HP-t the rate is γ∂_T f − γ∂_T h(v, v)/(2C²f), so with the rulers allowed to change a member can keep its e where ∂_T h(v, v) = 2C²f∂_T f (carrier: the check's I1 to I3, on HP-t, which is not on file, NU-15).

Fixes 4 to 9 are precisions (the criterion's offset in A's time; the form on S; the FPT and EIK rows' needs and sources; w′ = ±n√h₁₁; "on a connected open set"), and 18, 19 add premise rows and objections; none weakens a result.

## 4. Seen, not changed

- FF-1's docstring of `betaRate`: the check gives its wording to the freeze ("say 'of the velocity along `y`'"), not as a correction of the derivation; the Lean is unchanged.
- FF-4 (ii): keep or drop at the freeze (G7), as the check says; unchanged.
- The checker's witness copy (`patterns_codex2\check_free_family\CheckFreeFamilyWitness.lean`, one witness per card) was compiled again but not copied into the derivation's scratch Lean: the check's section 6 gives no Lean correction, and the derivation's cards are unchanged (sha256 the same as the check's verbatim copy). The freeze may take the witnesses.
- The check's section 7 ("What is not yet understood": a free family with more than one e carrying T_C's moments where SYM does not hold; M-2's `hwork` or HP-t's rate in an arrangement whose rulers change in time; the size of L_ij − L_ji for a decider's changes in the general case) is not a correction; the derivation's NS-1 to NS-6 are not extended by it.
- Section 13's "Weaker or narrower than a source: none." still reads so: no result on file is weakened; the narrowing of FF-A's own words is told here (section 3) and in the state line.
- Section 0's "Brief" paragraph still records DERIVE-ONSET as UNCHECKED "read at 05:24 PST": what was read then, left as written. The "Checks of this file" paragraph (section 13's last) is the state as first written; the checkers' results after the fix are in the state line.
- `check_numbers.py` on the file before the fix now gives VALUE 37, where the first writing's line says 34; the difference is not in the derivation's text (the file before the fix is byte for byte the one the check read); it was not looked into further.
- Section 0's "What this file is" says "every family of observers": not corrected by the check; the class of each result is now stated at FF-A and in section 2.

## 5. Files

- The fixed derivation: `docs\gr-doc5-at-once\derive\DERIVE-FREE-FAMILY.md`; before the fix: `derive\DERIVE-FREE-FAMILY.before_fix.md`.
- Work folder `reviews\FIX-DERIVE-FREE-FAMILY_work\`: `verify_new_texts.py` → `verify_new_texts_output.txt`; `ff_checks_rerun.txt`, `cdff_checks_rerun.txt`, `cdff_checks_part2_rerun.txt`; `compile_rerun.log`, `compile_witness_rerun.log`; `check_words_output.txt`, `check_numbers_output.txt`, `check_numbers_before_fix.txt`.
- No sub-agent spawned. No SPEC, page, FROZEN file, HANDOFF, FOR_CHRIS or Lean root edited; no `lake build`; nothing written in `patterns`, `patterns_codex` or `gemini`; the derivation's scripts and scratch Lean unchanged.
