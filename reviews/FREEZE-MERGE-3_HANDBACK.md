# FREEZE-MERGE-3: the round-3 merge into `plan\FROZEN.json` (the project manager's decisions)

**State:** DONE, Sunday 6 December 2026, 06:29 to 06:41 PST (by `date`), on the 2026 Laptop. I applied the project manager's decisions in the FREEZE-MERGE-3 brief to `reviews\CHECK-FREEZE-ROUND3-A.md` and `reviews\CHECK-FREEZE-ROUND3-B.md`, mechanically.

**Rows merged: 127. FROZEN.json now holds 75 + 127 = 202 rows.**
- Part A: 57 rows.
  - 55 rows as proposed.
  - A02 in the stronger form.
  - A63 as the exact class.
- Part B: 70 rows.
  - 67 rows as proposed.
  - c7's three general carriers.
- Every new row has state `frozen`, `frozen_at` 2026-12-06 06:38 PST, and both hashes recomputed and equal to the check's. Rows 1 to 75 are unchanged. The check script passes with 0 failures (section 5).

The brief says it was written about 06:52; `date` read 06:29 when I started. Both checks give their end times as 06:23 and 06:28, which agrees with `date`. Every time in this file is the time `date` gave.

**What I read:**
- FROZEN.json's `_how_to_read` and rows 50, 74 and 75.
- FREEZE-MERGE-2's hand-back, `merge.py` and `check_frozen.py`.
- The 136 proposed rows (read by script) and the cores.
- Check A: sections 0, 2 (in part), 3 to 6 and 9 to 11, `rows.json`, `replacements.json`, `lean_runs.json`, `check_defs_out.txt`, `lean\TestEnergyA_tail.lean` and the two statement files.
- Check B: sections 0, 1, 3 to 5 and 7 to 12, `rows.json`, `run_lean_out.json` and `c7_carriers_out.txt`.
- The standing additions of `specs\SERIES_WAVE_1_MESSAGES.md`. I spawned no sub-agents.

**What I wrote:**
- `plan\FROZEN.json`: 127 rows appended. sha256 before `d33d128a…5e04`; after `ed2a8b46…bccb`.
- The backup `plan\FROZEN.json.before_merge3`, byte for byte the file before the merge.
- A new core `freeze_cores\Round3_RbSlopeCarriersCore.lean` (sha256 `5ea11d06…e37f`).
- The work folder `reviews\FREEZE-MERGE-3_work\`:
  - `make_core.py`, `merge.py` and `check_frozen_3.py`;
  - `rows.json`, the 127 rows;
  - `merge_out.txt` and `merge_stdout.txt`;
  - `check_frozen_3_out.txt`.
- Lean copies and logs in my own folder `LEAN\patterns_codex2\freeze_merge_3\`.

**What I did not touch:**
- No existing row, and not the proposal, the checks, the existing cores or the tools (check 8 confirms it from their modification times).
- No `lake build`, and nothing written in `patterns`, `patterns_codex` or `gemini`.
- No Downloads folder, and no search from the home folder or a drive root.

## 1. The decisions applied

**1. As proposed.**
- Check A section 10 item 1: 56 rows. A02 is among them but enters in the form of decision 2, so 55 enter as written.
- Check B section 11 item 1: 67 rows, including row 14 `WITHIN-OWN (the definitions of DERIVE-APART 3.9)`.
  - Row 14's nine definition blocks recompute, and their joined hash is `73a6cb8b…`.
  - Check B asks for nothing to be added to its list, so it enters as proposed.

**2. A02 `reach_levelset_continuation`, the stronger proved form (check A 3.2), without `IsClosed Z`.**
- `file_frozen` is check A's statement file, `reviews\CHECK-FREEZE-ROUND3-A_work\lean\Replacements_A_C2Fdr.lean`. sha256 (v1) = sha256_full = `95d08870…7ee8d`.
- It is proved by `CheckFreezeRound3A.reach_levelset_continuation_full` in `check_freeze_round3_a\TestC2FdrA.lean`.
  - The statements are the same text; only the name differs.
  - Check A's run: exit 0, standard axioms.
  - The compiled file is the work copy with `#print axioms` lines appended, and its log is newer than the file.
- The proposed text, with `hZc : IsClosed Z`, is kept in `statement_proposed` and `sha256_proposed`. The fixer's proof of it is kept in `proved_already_proposed`.
- `general_or_specific` carries check A section 4's words ("every Z with empty interior, closed or not"). The proposal's words are kept in `general_or_specific_proposed`.

**3. A63, the stronger proved form (check A 3.3): the exact class, `c3x_invariant_kept_iff`.**
- It holds for every δ: (∃ c keeping the invariant) ↔ q(X) ≤ |k(X)|.
- `definitions` lists `cq` and `kx`.
  - Their block hashes are computed on `file_frozen`.
  - They equal the blocks of the round-2 and round-3 cores, and the `kx` hash equals the proposal's.
- `file_frozen` is `reviews\CHECK-FREEZE-ROUND3-A_work\lean\Replacements_A_Energy.lean`. sha256 (v1) = sha256_full = `88971b5b…bc639`.
- It is proved by `CheckFreezeRound3A.c3x_invariant_kept_iff` in `TestEnergyA.lean`, with the same text. Check A's run: exit 0, standard axioms.
- The row has `name_proposed` = `c3x_f_fails_every_below`, and `statement_proposed`, `card_proposed`, `check_proposed` and `proved_already_proposed`.
- Its `merge_note` names the instances in check A 3.3's words:
  - the frozen first half `c3x_f_fails_below` (row 75; placed; unchanged) is its instance (one direction, δ < −2);
  - `c3x_f_sharp` follows from it;
  - "A63 follows with 3.1's X".

**4. Not merged:** the twelve rows of section 2 below.

**5. c7's three general carriers.**
- They were in no core file, so `make_core.py` cut each docstring and statement, character for character, from `fix_rb_slope\RbSlopeFix.lean`. It wrote them into the NEW core `freeze_cores\Round3_RbSlopeCarriersCore.lean`, with `sorry` bodies and the source's `import` and `open` lines.
- I compiled it in `patterns_codex2\freeze_merge_3\` with `lake -d LEAN/gemini env lean`:
  - the byte copy: exit 0, the three `sorry` warnings only;
  - with `#print axioms` appended: `[propext, sorryAx, Classical.choice, Quot.sound]` for each.
- The hashes from the new core are equal to check B section 3's:

  | Carrier | sha256 (v1) = sha256_full |
  |---|---|
  | `slope_lt_of_rulers_pos` | `14f455bf…651e` |
  | `family_turn_ge_linear` | `929d6bb7…06cd` |
  | `orbit_turn_ge_linear_sub_RM` | `29ed27b0…478f34` |

- `proved_already`: the fixed scratch's theorems, with the same text. Check B's byte copy `fix_RbSlopeFix.lean` equals the scratch on disk; check B's run gave exit 0, standard axioms.
- They stand where c7 stood in the proposal's order.

**6. Definitions.**
- A27 `read_step_motion` and A29 `boostStep_back` gain `bx` and `bu`. Their block hashes, computed on the StepObs core, equal those listed in `pairing_boost` (A28).
- A63's new row has `cq` and `kx` (decision 3).
- B row 14 enters as proposed (decision 1).
- Every one of the 142 `definitions` entries of the new rows recomputes.

**7. Premises notes.** These are a new field, `premises_note`, carrying the check's words. Nothing hashed changes.
- A01 `reach_reciprocity`: the reading under P13 with DMU (UNTRACED), `shift_total_keeps_amount`.
- A50 `whole_kept_per_read_velocity`: INTEG is now DERIVED on POS with CB-INSIDE.
- `class_W`: add P18 (HYPOTHESIS).
- LF-2 `offset_zero_on_region_iff_factor_const`: GR3 (IMPORT, comparison side), beside ONE-RATE (UNTRACED).
- RA-4 `tilted_mean_mono`: free fall (comparison side) and P-TICK2 (UNTRACED).

**8. Gap notes** (`gap_note`), in the check's words, so that no weaker strength is silent:
- `internal_readInside`: KILL-CS's integration is by hand, a GAP that enters as the hypothesis `hkill`.
- `commensurate_return`: the return for every discrete spectrum is by hand (Dirichlet), a GAP.
- `tilted_mean_mono`: the row is nondecreasing; the strict form is in prose and script only and is not yet in Lean.

**10. Fields on every new row.**
- `state` frozen, `frozen_at` (by `date`), and `frozen_from`, which names the check, its section and the decision number.
- `proved_already`: the proposal's list, which both checks confirm, or the check's proving test for A02, A63 and the carriers.
- `proved_already_check`: the check's own words for the row.
- Both hashes, recomputed by `tools\freeze_hash.py` as a program (`--json --v1` and `--json`) on `file_frozen`. A definitions row uses its `sha256_method`.

## 2. Not merged (decision 4), with the checks' reasons

| Row | Name | Reason (the check's) |
|---|---|---|
| A08 | `regionAction_of_option_regions` | G2: given in one line by A11 (`option_regions_iff_volume_half`) |
| A59 | `pass_translate` | G2: given in one line by A58 (`translate_pairing`) |
| A48 | `whole_action_same` | G2: one substitution into the placed frozen `eq_of_isPreconnected_of_mem_zmultiples` (space-charge); proved so in TestPartA.lean |
| A49 | `whole_action_same_ball` | G2: the same, for the ball |
| A33 | `least_under_comparison` | G7: a step inside a frozen proof |
| A38 | `exists_unit_across` | G7: a step inside a frozen proof |
| B 53 | `mercury_cassini_rb_outside_class` (c7 part 1) | SPECIFIC by the number test (one round still arrangement; Mercury about the Sun alone; the sources' measured values). It waits on the author's yes by name to the worked example (FOR_CHRIS 9.2 item 1) |
| B 54 | `mercury_cassini_every_bounded_rulers_every_slope` (c7 part 2) | SPECIFIC, and it also carries c1's four NUMERICAL hypotheses. It waits on the same yes |
| B 36 | `phase_keeps` | G2: `like_pair` at a = 0, b = 1 (g2_LocalFactor.lean, exit 0) |
| B 37 | `mirror_reverses` | G2: `mirror_pair` at a = 0, b = 1, φ = 0 (the same file) |
| B 28 | `one_direction_space_time` | G2: `one_direction_pairing` at s := 0, t := −s/d (g2_Ispeed.lean) |
| B 67 | `receding_chain_iff_lower_bound` | G2: conjunct (E) of `own_surface_along_quantum_path`, word for word (g2_Rainbow.lean) |

Each is true and proved, and each conclusion stays carried by the row that gives it. When c7 is frozen, its premises need check B's corrections: P3 and P15 added, P13 changed from IMPORT to HYPOTHESIS, and P10 as OBSERVED with a HYPOTHESIS reading.

## 3. The next round (decision 9)

1. **`reach_no_interior_of_change` and `reach_levelset_no_interior_placewise`** (check A section 10 item 5). DERIVE-C2-FDR section 17 item 1 names both for the freeze.
   - The first is the check's statement, and it has been checked.
   - The second is the fixer's, and no second party has checked it.
2. **Check A item 4, flags only:**
   - `retime` is `scale P 1 Γ⁻¹ 1` up to an identification that is not on file (A13, A15, A16).
   - There are two definitions of A3's translate: OPT's, a function of the modes, and GC's, a packet. One would serve A05, A06, A58 and A62 (G2).
   - OPT's `translate` and `reading` could join the definitions row.
3. **Check B item 5:** LF-2 and RA-2 are to be "restated on F-2's definitions". That changes their text and hash, so it is a later re-freeze.
4. **Check B item 6 (optional):** one statement with `ε' * F' < 0` would carry MC-4's two sign cases in one row. Both rows are frozen now, so nothing is owed.
5. **From decision 3, for the project manager to decide:**
   - Check A 3.1's text is not frozen. It is `c3x_f_fails_every_below` with the card's words "such X exist" (sha256 `bebf75c4…`).
   - 3.3's second text `c3x_f_exact_below` (δ < −2; sha256 `1eed8a40…`) is not frozen either.
   - Both are proved in TestEnergyA.lean and both stand in A63's `file_frozen`.
   - The exact class carries A63 only "with 3.1's X": the choice X = s·u with q(X) = 1 + 2/δ, which is in the check's proof `c3x_f_fails_every_below_such`. So the existence of such an X, the card's words "such X exist for every δᵢ < −2", is in no frozen statement by itself. The row's `merge_note` says so.
   - If the existence should be frozen in words, 3.1's text is ready: proved, hashed, and in `file_frozen`.
6. **G-RB1 (ii) `slope_lt_of_rulers_gt`** is not added (check B: the derivation's G7 note). It joins only if a page sentence states "from γ_c no ray reaches 1.6 R_S".

## 4. Where this differs from the checks' letter

- **A02:** check A said "as proposed", with the stronger form as the project manager's choice. Decision 2 takes the stronger form.
- **A63:** check A said "with this text (3.1)". Decision 3 takes 3.3's exact class instead (see section 3 item 5).
- **Premises notes:** check A says "premises lines updated" for A01 and A50. I put the check's words in a new field `premises_note` and left the preparer's `premises` text as it was, so the addition stays traceable. Nothing hashed changes either way.
- **The carriers' `division` and `proposed_at`:** check B names neither, so I wrote them by analogy with c7's rows ("Claude: the Part I root's Lean writer (T4), for Proofs/General/RulersAll.lean"). Every other carrier field quotes check B section 3.
- **Fields on the changed rows written for the proposed text:** on A02 and A63, `notes`, `card_text_in_derivation`, `holder_note`, `premises`, `division`, `derivation` and `fix` are FREEZE-PREP-3's, as they were. Each row's `merge_note` says so, as FREEZE-MERGE-2 did.

## 5. The checks

- **The round trip:** I loaded and re-dumped the unchanged FROZEN.json (`indent=1`, `ensure_ascii=False`, final newline), and it reproduced the file byte for byte before I wrote anything. `merge.py --write` asserts the same, and that the file still equals its backup.
- **`merge.py`:** each new row asserts its hashes against the check's values (check A `rows.json`, `replacements.json`, check B `rows.json`, check B section 3).
- **`check_frozen_3.py`:** my own equivalent of FREEZE-MERGE-2's `check_frozen.py`. That script hard-codes the 32 to 75 merge, so I did not run it. Output:

```
ok   1. FROZEN.json parses (202 rows)
ok   1. load-and-dump reproduces the file byte for byte (indent=1, ensure_ascii=False, final newline)
ok   2. FROZEN.json.before_merge3 is the file before the merge (sha256 d33d128a31438203...)
ok   2. _how_to_read and the top-level keys unchanged
ok   2. rows 1 to 75 unchanged, field for field and in order (75 of 75)
ok   2. rows 1 to 75 dump to the same text as before
ok   3. every new row's sha256 (--v1) and sha256_full recompute by freeze_hash.py on file_frozen (127 of 127; 16 files)
ok   3. every definitions entry's block hash recomputes on file_frozen (142 of 142)
ok   4. every new row's two hashes equal the checks' (127 of 127)
ok   5. no name twice (none)
ok   5. no (file_frozen, name) twice
ok   5. no sha256_full twice (none)
ok   6. totals: 75 + 127 = 202 rows; part A 57, part B 67 + 3 carriers
ok   6. every new row's state is frozen ({'frozen': 127})
ok   6. every new row has frozen_at, frozen_from, proved_already, proved_already_check, sha256, sha256_full, file_frozen
ok   6. one frozen_at for the merge (2026-12-06 06:38 PST)
ok   7. the 12 rows not merged are absent
ok   7. A02 is check A 3.2's form (no IsClosed Z), the proposed text kept as statement_proposed
ok   7. A63 is check A 3.3's exact class, with cq, kx; the proposed name absent
ok   7. the three carriers hash from the new core
ok   7. A27, A29 list boostStep, bx, bu
ok   7. premises notes on A01, A50, class_W, LF-2, RA-4 only
ok   7. gap notes on internal_readInside, commensurate_return, tilted_mean_mono only
ok   7. row 75 c3x_f_fails_below (the frozen first half) unchanged
ok   8. 37 protected files (proposal, both checks, freeze_hash.py, the existing cores, check A's statement files) not written since 06:29 (none)
RESULT: PASS (0 failures)
```

## 6. Physics items 7 to 9

- **Item 7.** No premise was changed, added or dropped. The labels added are the checks' (section 1, decision 7). The unreviewed laws and imports the merged rows' readings rest on are the ones the two checks list (check A section 11, check B section 12): H-P and L11 (HINT); L2 and M-4's reading (IMPORT, reduced); GR3 and free fall on the comparison side; P3 for the carriers (IMPORT, comparison side, the premise under test); and the UNTRACED and HYPOTHESIS labels named there. None is added by this merge.
- **Item 8.** No merged row assumes a premise of general relativity. The ones they touch are on the comparison side and named: GR3 for LF-2, free fall for RA-4, P3 for the carriers.
- **Item 9.** Nothing is frozen weaker than what is proved: A02 and A63 enter at the strongest proved strength. The three rows that say less than their prose carry a `gap_note`. The one content not frozen by itself is the existence of A63's X (section 3 item 5), and that is told here and in the row.
