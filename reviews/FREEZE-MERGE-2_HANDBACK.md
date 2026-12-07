# FREEZE-MERGE-2: the round-2 merge into `plan\FROZEN.json` (the project manager's T3 decisions)

**State:** DONE, Sunday 6 December 2026, 03:50 to 04:04 PST (by `date`), on the 2026 Laptop. The project manager's decisions of 6 Dec 03:56 on `reviews\CHECK-FREEZE-ROUND2.md`, applied mechanically. Read first: `specs\THEORY_STEP_BRIEFS.md` (T3, T4), `plan\FROZEN.json` (`_how_to_read`, 32 rows), `plan\FROZEN_PROPOSED_ROUND2.json` (45 rows), `reviews\CHECK-FREEZE-ROUND2.md` and its work folder, `tools\freeze_hash.py`, `tools\verify_codex_lean.py`.

Changed: `tools\freeze_hash.py` (the audit's code), `plan\FROZEN.json` (75 rows). New: `tools\freeze_hash_tests.py`, `tools\freeze_hash_fixtures\` (4 files), backups `tools\freeze_hash.py.before_merge2` and `plan\FROZEN.json.before_merge2`, and the work folder `reviews\FREEZE-MERGE-2_work\` (`merge.py`, `check_frozen.py`, `rows.json`, `merge_out.txt`, `verify_runs.txt`, outputs). Nothing else was edited: no statement beyond the audit's texts, no SPEC, derivation, core file or published file. No `lake build`, and no Lean run at all (the compile evidence is the audit's, section 5 and its logs). Nothing written in a Lean root. No Downloads folder opened.

## 0. In brief

- **Hash tool:** the audit's fixed `freeze_hash.py`, byte for byte (sha256 `347375d6…f23f8`). The old cut stays callable as `--v1` / `statements_v1`. Tests: 22 of 22 pass (section 1).
- **Migration:** the 32 old rows keep `sha256` as it was. Each gains `sha256_full`, and `_how_to_read` gains one line naming the two fields (section 2).
- **Rows added: 43.** They are 34 as proposed, 8 with the audit's texts, and the new C3-X (f″). FROZEN.json now holds **32 + 43 = 75 rows**.
  - States of the new rows: **27 verified, 14 proved, 2 frozen** (row 19 by decision 3(b); the definitions row, which has no theorem). None placed (section 3).
- **Not frozen:** rows 3, 22 and 23, each with the result it follows from (section 4).
- **Holders:** c3, c4 and GP-3 go to `granularity-the-grain`, recorded as "PM decision 6 Dec 03:56" (section 5).
- **Check script:** PASS, 0 failures (section 6).

## 1. The hash tool: diff and tests

`tools\freeze_hash.py.before_merge2` is the old tool, byte for byte (sha256 `4249470d…87147`). `tools\freeze_hash.py` is `reviews\CHECK-FREEZE-ROUND2_work\freeze_hash_v2_proposed.py`, byte for byte. That file is equal, character for character, to the code quoted in CHECK-FREEZE-ROUND2 section 6 (checked by script).

What the fix does:
- **The default** hashes the whole statement. It stops at the `:=` that opens the proof, never at the `:=` of a `let`, `have`, `letI` or `haveI` inside the statement.
- **Comments and strings** are skipped while scanning, but stay in the hashed text.
- **The old behaviour** is `--v1` on the command line, or `statements_v1` in code. Every old `sha256` recomputes with it.
- **`verify_codex_lean.py` is unchanged.** It imports `statements`, so it now compares whole statements.

The diff (`diff -u`, saved as `FREEZE-MERGE-2_work\freeze_hash.diff`):

```diff
--- tools/freeze_hash.py.before_merge2	2026-12-04 13:04:09.087870100 -0800
+++ tools/freeze_hash.py	2026-12-06 03:54:29.213551500 -0800
@@ -1,9 +1,18 @@
 """Freeze the statements of a Lean file (step P3 of THEORY_STEP_BRIEFS.md): for every `theorem` or `lemma`,
-the statement text from the keyword to just before its `:=`, exactly as written, and its sha256.
+the statement text from the keyword to just before the `:=` that opens its proof, exactly as written, and its
+sha256.
 
-    python -I -B -X utf8 freeze_hash.py <file.lean> [--json]
+    python -I -B -X utf8 freeze_hash.py <file.lean> [--json] [--v1]
 
-The same program checks a returned proof: run it on the prover's file and compare the hashes."""
+The same program checks a returned proof: run it on the prover's file and compare the hashes.
+
+Two hashes (CHECK-FREEZE-ROUND2, 6 December 2026):
+  * the whole statement (default; FROZEN.json entry `sha256_full`): the statement ends at the first `:=` at
+    bracket depth 0 that is not the `:=` of a `let`, `have`, `letI` or `haveI` opened at depth 0 inside the
+    statement; comments and string literals are skipped while scanning (they stay in the hashed text);
+  * v1 (`--v1`; FROZEN.json entry `sha256`, rows frozen before the change): the statement ends at the first
+    `:=` at depth 0, whatever opened it. For a statement with a `let` this hashes only the text up to the
+    let's type. Kept only so that rows frozen under it can be recomputed."""
 import hashlib
 import io
 import json
@@ -11,30 +20,107 @@
 import sys
 
 DECL = re.compile(r"(?m)^(?:theorem|lemma)\s+(\S+)")
+OPEN, CLOSE = "([{⟨⦃", ")]}⟩⦄"
+BINDERS = ("letI", "haveI", "let", "have")
+IDCH = re.compile(r"[\w'!?₀-₉ₐ-ₜ]")
+
+
+def _end_v1(text, j):
+    depth = 0
+    while j < len(text):
+        c = text[j]
+        if c in "([{":
+            depth += 1
+        elif c in ")]}":
+            depth -= 1
+        elif depth == 0 and text.startswith(":=", j):
+            break
+        j += 1
+    return j
+
+
+def _skip(text, j):
+    """End of the comment or string literal that starts at j, or None."""
+    if text.startswith("--", j):
+        k = text.find("\n", j)
+        return len(text) if k < 0 else k
+    if text.startswith("/-", j):
+        depth, k = 0, j
+        while k < len(text):
+            if text.startswith("/-", k):
+                depth, k = depth + 1, k + 2
+            elif text.startswith("-/", k):
+                depth, k = depth - 1, k + 2
+                if depth == 0:
+                    return k
+            else:
+                k += 1
+        return len(text)
+    if text[j] == '"':
+        k = j + 1
+        while k < len(text) and text[k] != '"':
+            k += 2 if text[k] == "\\" else 1
+        return k + 1
+    return None
+
+
+def _binder_at(text, j):
+    for kw in BINDERS:
+        if text.startswith(kw, j):
+            before = text[j - 1] if j > 0 else " "
+            after = text[j + len(kw)] if j + len(kw) < len(text) else " "
+            if before != "." and not IDCH.match(before) and not IDCH.match(after):
+                return kw
+    return None
+
+
+def _end_full(text, j):
+    depth, pending = 0, 0
+    while j < len(text):
+        k = _skip(text, j)
+        if k is not None:
+            j = k
+            continue
+        c = text[j]
+        if c in OPEN:
+            depth += 1
+        elif c in CLOSE:
+            depth -= 1
+        elif depth == 0 and _binder_at(text, j):
+            kw = _binder_at(text, j)
+            pending += 1
+            j += len(kw)
+            continue
+        elif depth == 0 and text.startswith(":=", j):
+            if pending:
+                pending -= 1
+            else:
+                break
+        j += 1
+    return j
 
 
-def statements(text):
+def _statements(text, end):
     out = []
     for m in DECL.finditer(text):
-        start = m.start()
-        depth, j = 0, m.end()
-        while j < len(text):
-            c = text[j]
-            if c in "([{":
-                depth += 1
-            elif c in ")]}":
-                depth -= 1
-            elif depth == 0 and text.startswith(":=", j):
-                break
-            j += 1
-        stmt = text[start:j].rstrip()
+        stmt = text[m.start():end(text, m.end())].rstrip()
         out.append((m.group(1), stmt, hashlib.sha256(stmt.encode("utf-8")).hexdigest()))
     return out
 
 
+def statements(text):
+    """The whole statement of every theorem (from 6 December 2026 on)."""
+    return _statements(text, _end_full)
+
+
+def statements_v1(text):
+    """The cut used before 6 December 2026 (at the first depth-0 `:=`); for old rows only."""
+    return _statements(text, _end_v1)
+
+
 def main():
     text = io.open(sys.argv[1], encoding="utf-8").read().replace("\r\n", "\n")
-    rows = statements(text)
+    rows = statements_v1(text) if "--v1" in sys.argv else statements(text)
     if "--json" in sys.argv:
         print(json.dumps([{"name": n, "statement": s, "sha256": h} for n, s, h in rows], ensure_ascii=False, indent=1))
     else:
```

**The tests:** `tools\freeze_hash_tests.py`, on the fixtures in `tools\freeze_hash_fixtures\`:
- `let_a.lean` and `let_b.lean`: a `let`; the two files differ only after the let.
- `comment_bracket.lean`: a line comment holding `(` and `:=` inside a statement, and a block comment and a string holding brackets.
- `old_rows_32.json`: the 32 old rows' statements, as frozen. It is written by `FREEZE-MERGE-2_work\make_old_rows_fixture.py`, which asserts each row's `sha256_full` equals the audit's preview.

The test also runs `verify_codex_lean.py` on the three proved files of the old rows. Output:

```
ok   let: the v1 cut gives the two statements one hash (708a4254bb884f4f)
ok   let: the v1 text stops at the let's type
ok   let: the whole statements differ (fa41cfc160e7ed65 / eed40100f6b03fd3)
ok   let: whole text of let_a is the whole statement
ok   let: whole text of let_b is the whole statement
ok   let: the hash is sha256 of the UTF-8 text
ok   comment: line comment with ( and := kept in the text, statement ends before the proof's :=
ok   comment: the v1 cut runs past the proof's := (the defect the fix removes)
ok   comment: block comment and string with brackets skipped while scanning, kept in the text
ok   cli: default prints the whole-statement hash
ok   cli: default on let_b
ok   cli: --v1 prints the old (v1) hash
ok   cli: --v1 on let_b gives let_a's v1 hash
ok   old rows: 32 in the fixture
ok   old rows: --v1 reproduces the stored statement and sha256 (32 of 32)
ok   old rows: the whole-statement hash equals the fixture's sha256_full (32 of 32)
ok   old rows: every whole statement begins with the stored statement (32 of 32)
ok   old rows: the proved file carries the whole frozen statement (32 of 32)
ok   old rows: the v1 text is cut short in exactly 5 rows: cyclic_shift_injective_reweight, ratio_mean_after_zero_one_reweight, two_point_split_nonzero_wedge, weighted_wedge_sum_identity, weighted_wedge_sum_zero_every_point_iff
ok   verify_codex_lean.py on SpaceChargeMath_codex.lean: RESULT: PASS
ok   verify_codex_lean.py on MomCore_codex.lean: RESULT: PASS
ok   verify_codex_lean.py on OddsCore_codex.lean: RESULT: PASS
RESULT: PASS (0 failures)
```

## 2. The migration

- `plan\FROZEN.json.before_merge2` is FROZEN.json before the merge (sha256 `9502b87e…363bd`).
- **On each of the 32 old rows:** `sha256` is kept exactly as frozen, and `sha256_full` is added, computed by the fixed tool on `file_frozen`.
  - All 32 equal the audit's `FROZEN.migrated_preview.json`.
  - For 27 rows, `sha256_full` equals `sha256`.
  - For the 5 `let` rows, it differs: `ratio_mean_after_zero_one_reweight`, `weighted_wedge_sum_identity`, `weighted_wedge_sum_zero_every_point_iff`, `cyclic_shift_injective_reweight`, `two_point_split_nonzero_wedge`.
  - In those 5 rows the proved file carries the whole frozen statement (test 4).
- **The line added to `_how_to_read`:**

  > Two hashes (FREEZE-MERGE-2, 6 December 2026): sha256 is the v1 hash, as frozen (tools/freeze_hash.py --v1: the text from the keyword to the first `:=` at bracket depth 0, so a statement holding a `let` is hashed only up to the let's type); sha256_full is the hash of the whole statement (tools/freeze_hash.py, the default: to the `:=` that opens the proof), the hash a returned proof is checked against.

- **Not done, because the decisions do not include it:** the audit's preview also adds `statement_full` to the 5 `let` rows and to row 21.
  - The decisions add `sha256_full` only, so `statement` stays the v1 text in those 6 rows.
  - The whole text is in `file_frozen`, and `sha256_full` pins it.
- **Round-2 fields:** the rows' `sha256_full_statement` and `hash_note` (rows 21 and 22) are folded into `sha256_full`, as the audit's migration says.

## 3. The rows added, with their states

**How each new row's hashes were set.** The fixed tool computed `sha256` (`--v1`) and `sha256_full` on `file_frozen`. All 43 equal the audit's recomputation:
- the proposal and `FROZEN_PROPOSED_ROUND2.migrated_preview.json` for rows frozen as proposed;
- `replacements.json` for the audit's texts.

The definitions row is a file row. Its `sha256` and `sha256_full` are both the file's hash, `5b0a0a05…079f`. The bytes and the LF text agree, and the tool's statement cut does not apply.

**Where the audit's texts live.** The 7 changed texts and C3-X (f″) take `file_frozen` = `theory_repo/reviews/CHECK-FREEZE-ROUND2_work/lean/Replacements_Mathlib.lean` or `Replacements_Patterns.lean`. These are the audit's copies, byte for byte the files it compiled in `LEAN\patterns_codex2\check_freeze_round2\`. If you want them under `freeze_cores\`, that is a move plus two path edits.

**Fields added to the new rows:**
- `frozen_at` (2026-12-06 04:01 PST);
- `frozen_from`: the audit's verdict and section;
- `merge_note`: the audit's conditions, where it gives any;
- `statement_proposed`, `sha256_proposed` (and `name_proposed` for row 44) on the changed rows;
- `obligation_in_words` (row 19);
- `doc_note` and `doc_before` (the holder rows);
- `file_proved`, `theorem_proved` and `proved` on the proved and verified rows, and `verified` or `verify_codex_lean` on those.

The preparer's fields are kept as they were. On the changed rows, a field written for the proposed text (`notes`, `proved_already`, `card`, `general_or_specific`) is named as such in `merge_note`. It was not rewritten.

**How states were decided (decision 5; `merge.py` docstring):**
- **proved:** the whole statement (fixed tool) equals, character for character, the statement of a declaration in a proving file the audit compiled. The declaration's keyword and name are set apart, nothing else.
  - The audit's run of that file exited 0.
  - The declaration's `#print axioms` is `[propext, Classical.choice, Quot.sound]` in the audit's log.
  - The file on disk is still the bytes the audit compiled: the byte-copy prefix and sha matched, or for its own tests, the file is unchanged since the logged run.
  - 41 rows meet this.
- **verified:** `verify_codex_lean.py` was run on (`file_frozen`, the proving file); 44 runs, all in `verify_runs.txt`. The row is verified when the row's own lines pass:
  - its theorem line (same name, same whole-statement hash);
  - the line of every `def` of `file_frozen` the statement uses;
  - the forbidden-token line.

  The whole-file RESULT also covers the other rows of a multi-row core, which a scratch file does not hold, so it does not decide. Structures, which the tool does not compare, are reported in the row and do not decide.

The new rows, numbered by their place in FROZEN.json (for proved rows: what stopped the tool):

| # | name | doc | state | proving file :: declaration | why not verified |
|---|---|---|---|---|---|
| 33 | `collapse_changes_overlapped_odds` | object-collapse | proved | `DeriveC2Scratch.lean` :: `DeriveC2.collapse_changes_overlapped_odds` | DIFFERS def volumeOdds |
| 34 | `joint_data_kept_by_pairing_map` | object-collapse | proved | `DeriveC2Scratch.lean` :: `DeriveC2.occ_joint_map` | DIFFERS theorem joint_data_kept_by_pairing_map; DIFFERS def pair; DIFFERS def joint; DIFFERS def occ; the proving declaration is named `occ_joint_map`; the tool matches theorems by name |
| 35 | `density_identity_of_ratio_on_open` | object-collapse | verified | `DeriveC2Analytic.lean` :: `DeriveC2.density_identity_of_ratio_on_open` |  |
| 36 | `ratio_on_open_forces_one` | object-collapse | verified | `CheckC2.lean` :: `CheckC2.ratio_on_open_forces_one` |  |
| 37 | `outcome_chance_bounds` | collapse-fusion | proved | `CollapseFusion.lean` :: `CollapseFusion.outcome_chance_bounds` | DIFFERS def outcomeChance |
| 38 | `outcome_chance_positive_iff` | collapse-fusion | proved | `FusionReadings.lean` :: `DeriveFusionA1.outcome_chance_positive_iff_of` | DIFFERS theorem outcome_chance_positive_iff; DIFFERS def outcomeChance; the proving declaration is named `outcome_chance_positive_iff_of`; the tool matches theorems by name |
| 39 | `regroup_of_count` | collapse-fusion | verified | `CollapseFusion.lean` :: `CollapseFusion.regroup_of_count` |  |
| 40 | `one_or_several_of_fields` | collapse-fusion | verified | `OldFromNewA1.lean` :: `FixFusionA1.one_or_several_of_fields` |  |
| 41 | `collision_readings` | collapse-fusion | verified | `OldFromNewA1.lean` :: `FixFusionA1.collision_readings` |  |
| 42 | `pair_iff` | attr-amount-of-energy | verified | `DeriveEnergyC3Scratch.lean` :: `DeriveEnergyC3.pair_iff` |  |
| 43 | `invariant_signed_dichotomy` | attr-amount-of-energy | verified | `CheckC38f.lean` :: `CheckC38f.invariant_signed_dichotomy` |  |
| 44 | `identity_8f` | attr-amount-of-energy | verified | `CheckC38f.lean` :: `CheckC38f.identity_8f` |  |
| 45 | `both_sides_class` | attr-amount-of-energy | verified | `DeriveEnergyC3Scratch.lean` :: `DeriveEnergyC3.both_sides_class` |  |
| 46 | `nonempty_any_two_nonzero` | attr-amount-of-energy | proved | `TestEnergyColour.lean` :: `CheckFreezeRound2.nonempty_any_two_nonzero_support` | DIFFERS theorem nonempty_any_two_nonzero; forbidden tokens: ['sorry']; the proving declaration is named `nonempty_any_two_nonzero_support`; the tool matches theorems by name |
| 47 | `c3x_f_sharp` | attr-amount-of-energy | verified | `CheckC38f.lean` :: `CheckC38f.c3x_f_sharp` |  |
| 48 | `carriage_unseen_by_the_whole_g` | attr-amount-of-energy | verified | `TestCardG.lean` :: `CheckC38f.carriage_unseen_by_the_whole_g` |  |
| 49 | `bound_needed` | attr-amount-of-energy | verified | `CheckC38f.lean` :: `CheckC38f.bound_needed` |  |
| 50 | `change_of_frame_every_direction` | attr-handedness | frozen |  |  |
| 51 | `addVel_line` | attr-handedness | proved | `C4Proofs.lean` :: `CheckC4.addVel_line` | DIFFERS def gam |
| 52 | `c4_hypotheses_met_every_kappa` | attr-handedness | proved | `C4Proofs.lean` :: `CheckC4.c4_hypotheses_met_every_kappa` | DIFFERS def gam |
| 53 | `modes_unbounded_near_one_mode` | granularity-the-grain | proved | `GrainPremise.lean` :: `DeriveGrain.modes_unbounded_near_one_mode` | forbidden tokens: ['sorry'] |
| 54 | `finite_modes_under_band_trips` | granularity-the-grain | proved | `GrainPremise.lean` :: `DeriveGrain.finite_modes_under_floor` | DIFFERS theorem finite_modes_under_band_trips; forbidden tokens: ['sorry']; the proving declaration is named `finite_modes_under_floor`; the tool matches theorems by name |
| 55 | `distinguishable_waves_finite` | granularity-the-grain | proved | `TestGP3.lean` :: `CheckFreezeRound2GP3.distinguishable_waves_finite_infinite` | DIFFERS theorem distinguishable_waves_finite; forbidden tokens: ['sorry']; the proving declaration is named `distinguishable_waves_finite_infinite`; the tool matches theorems by name |
| 56 | `distinguishable_finite_action` | granularity-the-grain | proved | `TestGrainTheGrain.lean` :: `MinimumScale.MS.CheckFreezeRound2.distinguishable_finite_action_uniform` | DIFFERS theorem distinguishable_finite_action; forbidden tokens: ['sorry']; the proving declaration is named `distinguishable_finite_action_uniform`; the tool matches theorems by name |
| 57 | `packet_scaling` | granularity-the-grain | proved | `TestGrainTheGrain.lean` :: `MinimumScale.MS.CheckFreezeRound2.packet_scaling_full` | DIFFERS theorem packet_scaling; forbidden tokens: ['sorry']; the proving declaration is named `packet_scaling_full`; the tool matches theorems by name |
| 58 | `pure_time_band` | object-granularity | verified | `DeriveTick.lean` :: `MinimumScale.MS.TickScratch.pure_time_band` |  |
| 59 | `family_attains_band` | object-granularity | verified | `DeriveTick.lean` :: `MinimumScale.MS.TickScratch.family_attains_band` |  |
| 60 | `attains_only_band` | object-granularity | verified | `DeriveTick.lean` :: `MinimumScale.MS.TickScratch.attains_only_band` |  |
| 61 | `time_part_band` | object-granularity | verified | `DeriveTick.lean` :: `MinimumScale.MS.TickScratch.time_part_band` |  |
| 62 | `action_same_in_A_units` | units-distance-velocity | verified | `DeriveUnitsA2Scratch.lean` :: `DeriveUnitsA2.action_same_in_A_units` |  |
| 63 | `energy_factor_from_action` | units-distance-velocity | verified | `DeriveUnitsA2Scratch.lean` :: `DeriveUnitsA2.energy_factor_from_action` |  |
| 64 | `log_entry_ratio_hasDerivAt` | units-distance-velocity | verified | `DeriveUnitsA2Scratch.lean` :: `DeriveUnitsA2.log_entry_ratio_hasDerivAt` |  |
| 65 | `log_entry_ratio_eq` | units-distance-velocity | verified | `DeriveUnitsA2Scratch.lean` :: `DeriveUnitsA2.log_entry_ratio_eq` |  |
| 66 | `make_ratio_along_path` | units-distance-velocity | verified | `DeriveUnitsA2Scratch.lean` :: `DeriveUnitsA2.make_ratio_along_path` |  |
| 67 | `one_rate_iff_work_difference_integral_zero` | units-distance-velocity | verified | `DeriveUnitsA2Scratch.lean` :: `DeriveUnitsA2.one_rate_iff_work_difference_integral_zero` |  |
| 68 | `balance_for_every_ratio_anySpace` | units-distance-velocity | verified | `DeriveUnitsA2Scratch.lean` :: `DeriveUnitsA2.balance_for_every_ratio_anySpace` |  |
| 69 | `same_holding_iff_ratio_stationary` | units-distance-velocity | verified | `DeriveUnitsA2Scratch.lean` :: `DeriveUnitsA2.same_holding_iff_ratio_stationary` |  |
| 70 | `same_holding_on_connected_iff` | units-distance-velocity | verified | `DeriveUnitsA2Scratch.lean` :: `DeriveUnitsA2.same_holding_on_connected_iff` |  |
| 71 | `mode_ratio_same_iff` | units-distance-velocity | verified | `DeriveUnitsA2Scratch.lean` :: `DeriveUnitsA2.mode_ratio_same_iff` |  |
| 72 | `select_form_colour` | space-colour | verified | `DeriveColourC6.lean` :: `DeriveColourC6.select_form_colour` |  |
| 73 | `closed_cycle_lattice_loop` | space-colour | proved | `TestEnergyColour.lean` :: `CheckFreezeRound2.closed_cycle_lattice_loop` | forbidden tokens: ['sorry'] |
| 74 | `FreezeGeoDefs (definitions c2, c3, c5)` | object-geometry | frozen |  |  |
| 75 | `c3x_f_fails_below` | attr-amount-of-energy | proved | `TestEnergyColour.lean` :: `CheckFreezeRound2.c3x_f_fails_below` | forbidden tokens: ['sorry'] |

**Notes for the project manager on the states:**
- **Three rows fail the tool only on the word `sorry` in a docstring.** Each docstring says "No `sorry`.", and the audit's compile shows `sorry=0` and standard axioms. The tool's regex does not skip comments, so I left the three rows **proved**:
  - row 53 `modes_unbounded_near_one_mode` (`GrainPremise.lean` line 8);
  - row 73 `closed_cycle_lattice_loop` and row 75 `c3x_f_fails_below` (`TestEnergyColour.lean` line 6).

  Promoting them to verified would be your decision, by a rule that skips comments.
- **Seven rows are proved under another declaration name, and the tool matches by name:**
  - rows 34, 38 and 54 (scratch names);
  - rows 46, 55, 56 and 57 (the audit's test names: `…_support`, `…_infinite`, `…_uniform`, `…_full`).
- **Six rows fail the tool because a def the statement uses is imported by the proving file, not defined in it:**
  - `volumeOdds` (row 33);
  - `pair`, `joint`, `occ` (row 34);
  - `outcomeChance` (rows 37, 38);
  - `gam` (rows 51, 52).

  The audit's `check_defs.py` found the cores' copies equal to their sources (24 byte for byte; `joint` and `occ` with the library's `variable` written in).
- **Row 41 `collision_readings`** is verified by the tool's lines, which do not compare structures. Its proving file `OldFromNewA1.lean` imports `CollisionCandidate` from the fusion draft and does not define it (reported ABSENT in the row). The audit found the draft's copy to be section 9's text byte for byte. The tool counts it verified, so it stays verified.
- **Row 50 `change_of_frame_every_direction` is frozen** (decision 3(b)).
  - Its Lean is unchanged (sha256 `5acca021…8222dd25`) and is not proved as written.
  - `obligation_in_words` carries DERIVE-HAND-C4 line 441 word for word, the audit's 3.2 text.
- **Row 74 FreezeGeoDefs** is a definitions row with no theorem to prove, so it is frozen.
- **Row 73 `closed_cycle_lattice_loop` (O1)** replaces proposal row 44. `merge_note` carries the audit's flag for the author: a SPECIFIC row (ε = ½) stood where the general one is on file (PROOF_GATE point 6).
- **Conditions the audit attached are in `merge_note`:**
  - row 33: correction 16's name or docstring choice;
  - row 38: rename the draft's same-named declaration when it is re-based;
  - row 51: enters as an instance file, "Instance of `change_of_frame_every_direction`";
  - row 52: enters with `sha256_full`;
  - row 67: the card's G2 note.

## 4. The three not frozen (decision 3(d))

| Proposal row | Name | Follows from | Gate |
|---|---|---|---|
| 3 | `occ_joint_change` | the library's `occ_joint` (`Joint.lean` line 87), with two rewrites and a subtraction; the derivation's own G2 cell says so (DERIVE-C2 line 215) | PROOF_GATE G2 |
| 22 | `c4_hypotheses_jointly_met` | rows 19 (`change_of_frame_every_direction`) and 21 (`c4_hypotheses_met_every_kappa`); optional in every source; row 21 is the guard the corrected card carries | PROOF_GATE G7 |
| 23 | `whole_value_leaves_modes_unbounded` | row 24 (`modes_unbounded_near_one_mode`) at n₀ := 0, ε := 1, by substitution; the scratch proof of (ii) calls (i) as its first step, so it is a step inside row 24 (PROOF_GATE point 7) | PROOF_GATE G2 |

Each is true and proved (the audit, section 2), so leaving it out weakens nothing.

## 5. The holder decision (decision 4)

Rows `modes_unbounded_near_one_mode` (c3 (ii)), `finite_modes_under_band_trips` (c4) and `distinguishable_waves_finite` (GP-3) now have `doc` = `granularity-the-grain`.

Each row carries:
- `doc_before` = `object-granularity`;
- `cited_by` = `["object-granularity (PM decision 6 Dec 03:56)"]`;
- `doc_note`:

> PM decision 6 Dec 03:56: held by granularity-the-grain, by the holder rule: the earlier document in the build order holds it (granularity-the-grain is 6, object-granularity 22), and granularity-the-grain holds the granular premise (SERIES-ALIGN-4 G1). object-granularity cites it. Before this decision the row named object-granularity (SERIES-ALIGN-10 C10-6, both SPECs); CHECK-FREEZE-ROUND2 section 7 left the choice to the project manager.

Checked: SERIES-ALIGN-4's queue G1 says `granularity-the-grain` holds a4, the premise task (its lines 97 to 99).

Not changed, because the decision does not reach them:
- The SPECs still say `object-granularity` holds these rows: `object-granularity` lines 15, 99, 119, and `granularity-the-grain` H2.
- C10-6 says the same.
- `object-granularity`'s c3 and c4 cards (SPEC lines 95, 96) are still the earlier forms (audit section 7).

Those are SPEC edits for whoever owns them.

## 6. The check script's output

`reviews\FREEZE-MERGE-2_work\check_frozen.py` (read only). It confirms:
- FROZEN.json parses;
- the 32 old rows are unchanged except for `sha256_full`;
- every new row's hashes recompute and equal the audit's;
- no duplicate rows;
- the totals and states;
- each proved row's statement, read again from its file;
- each of the decisions.

```
ok   1. FROZEN.json parses (75 rows)
ok   2. 32 old rows in the backup (32)
ok   2. the 32 old rows are unchanged, field for field and in order, except for sha256_full (32 of 32)
ok   2. each old row's sha256_full is the fixed tool's whole-statement hash and the audit's preview's (32 of 32)
ok   2. _how_to_read keeps its text and adds the line on sha256 (v1) and sha256_full
ok   3. every new row's sha256 (--v1) and sha256_full recompute on file_frozen (43 of 43)
ok   3. every new row's hashes equal the audit's recomputation (43 of 43)
ok   4. no name twice (none)
ok   4. no (file_frozen, name) twice
ok   4. no sha256_full twice
ok   5. totals: 32 old + 43 new = 75 rows (expected 32 + 43 = 75)
ok   5. not frozen, absent: occ_joint_change
ok   5. not frozen, absent: c4_hypotheses_jointly_met
ok   5. not frozen, absent: whole_value_leaves_modes_unbounded
ok   5. new rows' states: {'frozen': 2, 'proved': 14, 'verified': 27} (none placed)
ok   5. no new row is placed
ok   5. every proved or verified row's file_proved carries its whole statement, character for character, the name apart (41 of 41)
ok   6. row 19: Lean unchanged, state frozen, the angle (2.4) in words beside it
ok   6. row 44 is O1, closed_cycle_lattice_loop
ok   6. the missing row C3-X (f″) is in, held by attr-amount-of-energy
ok   6. c3, c4, GP-3 held by granularity-the-grain, 'PM decision 6 Dec 03:56' in each doc note
ok   6. nonempty_any_two_nonzero carries the audit's text exactly
ok   6. distinguishable_waves_finite carries the audit's text exactly
ok   6. distinguishable_finite_action carries the audit's text exactly
ok   6. packet_scaling carries the audit's text exactly
ok   6. attains_only_band carries the audit's text exactly
ok   6. time_part_band carries the audit's text exactly
ok   6. closed_cycle_lattice_loop carries the audit's text exactly
ok   6. c3x_f_fails_below carries the audit's text exactly
ok   6. tools/freeze_hash.py is the audit's fixed code, byte for byte
ok   6. tools/freeze_hash.py.before_merge2 is the old tool
ok   6. plan/FROZEN.json.before_merge2 is FROZEN.json as it was before the merge
states of the new rows: {'frozen': 2, 'proved': 14, 'verified': 27}
RESULT: PASS (0 failures)
```

**Actual total: 75 rows** (32 + 43).

## 7. Physics items 7 to 9

- No premise was changed, added or dropped. Every row keeps the `premises` the preparer wrote.
- Unreviewed laws and imports: as FREEZE-PREP-2 section 10 and CHECK-FREEZE-ROUND2 section 11 list them, unchanged.
- Nothing was weakened. The 8 changed texts are the audit's, each at least as strong as the proposed text, which follows from it. The 3 rows left out each follow from another result.
- The one place still below its source is row 19's angle (2.4). It stands beside the Lean in words only, as decision 3(b) says. No Lean text of it exists.

## 8. For the project manager

1. Whether to promote rows 53, 73 and 75 to verified: the tool fails them only on the word "sorry" in a docstring.
2. Whether to move the two Replacements files under `freeze_cores\`.
3. Whether to add `statement_full` to the 6 `let` rows, as the audit's preview does.
4. Still owed from the audit: G7 for GP-3's number while U-iv states it.
