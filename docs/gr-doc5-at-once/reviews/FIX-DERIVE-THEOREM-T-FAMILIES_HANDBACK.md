# FIX-DERIVE-THEOREM-T-FAMILIES · hand-back (the one round of fixes after CHECK-DERIVE-THEOREM-T-FAMILIES)

**State: DONE.** Sunday 6 December 2026 (by `date`): started 07:19 PST, line ends and edits 07:20 to 07:21, Lean and scripts 07:21 to 07:22, word and number checks 07:22 to 07:23, state line 07:23, hand-back written from 07:23, finished 07:24 PST (hand-back's own `check_words.py`: 0). Read: PHYSICS_RULES items 7 to 14, the standing additions at the end of `specs\SERIES_WAVE_1_MESSAGES.md` (no sub-agents: none spawned; searches only inside named folders) and of `specs\THEORY_STEP_BRIEFS.md` (objections; the minimum-chain audit), `reviews\CHECK-DERIVE-THEOREM-T-FAMILIES.md` whole, its work folder by listing and the files used, and the derivation at every place the check names. Fixed file: `derive\DERIVE-THEOREM-T-FAMILIES.md`, now **CHECKED AND FIXED** (state line, line 3). All 6 corrections (10 replacements) applied in the checker's words, each old text found exactly once; none refused. Nothing added beyond the check. No SPEC, page, FROZEN file, HANDOFF, FOR_CHRIS or Lean root changed; no `lake build`; nothing written in `patterns`, `patterns_codex` or `gemini`.

## 1. The line ends, restored first

- Backup before any change: `derive\DERIVE-THEOREM-T-FAMILIES.before_fix.md`, a byte copy of the file as checked (sha256 `04a688ee…5b42696`, the hash the check names; CRLF line ends, as checked).
- `FIX-DERIVE-THEOREM-T-FAMILIES_work\restore_lf.py` (output `restore_lf_output.txt`) changed only line ends: 325 CRLF to 325 LF, no lone CR; 325 bytes fewer; the text with line ends normalised is identical to the backup (True). Done before the first edit; the checker's `verify_old_strings.py` then found each of the 10 old texts exactly once.
- The Edit tool kept LF: the fixed file has 325 LF, 0 CR. sha256 after the fix, final: `13111053c7d325e3169ff3f8d7d5012750f9dbef5d2c9a26b3dc90446f81d1e3`.

## 2. The corrections

Each marked "(Fix N)", N the check's correction number; the marker stands right after the new text, before its closing punctuation, as in the earlier fixes. Edit tool only, one call per replacement; each new text is the check's word for word (its escaped quotation marks written as plain ones).

| # | Check's correction | Place in the derivation | Old text found | Line after the fix |
|---|---|---|---|---|
| 1 | 1 | results table, row TF-3: the energy and the momentum **rate** the same at every moment, the rates of the parts that stay adding to zero | once | 46 |
| 2 | 2 | 5.6 (c): the entry that keeps reading (A) (the opposite of each part's energy and momentum at each event) | once | 192 |
| 3 | 3 (a) | section 7, point 1: his T^λ_σ of (8) beside t^λ_σ | once | 228 |
| 4 | 3 (b) | section 7, point 3, (F′): two entries beside the parts; both readings; 4 (c) decides | once | 240 |
| 5 | 4 (a) | 5.1, the statement: T twice continuously differentiable | once | 120 |
| 6 | 4 (b) | results table, row TF-1: the same | once | 43 |
| 7 | 5 (a) | premise table, row MU: CHECKED AND FIXED (06:57 PST) | once | 80 |
| 8 | 5 (b) | law list, row MU-1 | once | 97 |
| 9 | 5 (c) | section 9, the MU-1 bullet | once | 272 |
| 10 | 6 | premise table, row HOLD-P: the form used (the N parts, at distinct places, hold all the momentum) | once | 76 |

State line (line 3) changed to CHECKED AND FIXED with the times; the first state line is kept after it ("First written: …").

## 3. Lean and scripts

- **Lean brought in as written.** The checker's compiled files are byte-equal to the scratch files followed by its additions (`cmp`: `TheoremTFamilies.lean` + `additions_tf3.lean.part` = `CheckTF3.lean`; `BoundedEveryDimension.lean` + `additions_tf2b.lean.part` = `CheckTF2b.lean`). So the scratch files in `LEAN\patterns_codex2\derive_theorem_t_families\` now carry `card_left_side_with_constant_rates`, `still_parts_keep_total_every_offset` (in `TheoremTFamilies.lean`, sha256 `f7db5bfb…a2fc`) and `bounded_exchange_iff` (TF-2b as an equivalence), `bounded_exchange_one_coordinate` (in `BoundedEveryDimension.lean`, sha256 `c19b1863…57e0`), in namespace `CheckTFamilies` as written. `TheoremTFamilies.lean` keeps its CRLF lines with the LF lines of the addition, exactly as the checker compiled it.
- **Compiled as the derivation did,** from `LEAN\patterns_codex2`: `lake env lean derive_theorem_t_families/TheoremTFamilies.lean` exit 0 (6 warnings, deprecation and an unused section variable, as before; no error, no `sorry`); `lake -d LEAN\gemini env lean derive_theorem_t_families/BoundedEveryDimension.lean` exit 0 (no warning). `#print axioms`: all eleven statements and witnesses (`exists_test_function`, `kept_along_every_place_direction_iff`, `kept_along_every_event_direction_iff`, `member_place`, `member_event`, `bounded_exchange_every_dimension`, `member_bounded`, and the checker's four) on `[propext, Classical.choice, Quot.sound]` only. Logs: `FIX-DERIVE-THEOREM-T-FAMILIES_work\TheoremTFamilies_fix.log`, `BoundedEveryDimension_fix.log`, `exits.txt`; copies as `compile_fix.log`, `compile_bounded_fix.log` in the scratch folder and beside the script, with the two Lean files.
- **Minimum-chain audit** (standing addition of 06:56 PST), for the freeze, told, not applied: `bounded_exchange_iff` WRITE (it carries TF-2b's converse, cited by the check); `still_parts_keep_total_every_offset` WRITE (it carries correction 1's member); `bounded_exchange_one_coordinate` ONE-LINE (`bounded_exchange_every_dimension` at E = ℝ, a term); `card_left_side_with_constant_rates` ONE-LINE (`rfl`).
- **Scripts.** No correction touches a script, so none was changed. Rerun with `python -I -B -X utf8`: the deriver's `derive\scripts_theorem_t_families\tf_checks.py` 13 of 13 True, output byte-identical to `tf_checks_output.txt` (`rerun_tf_checks_output.txt`); the check's 13 checks, `reviews\CHECK-DERIVE-THEOREM-T-FAMILIES_work\check_tf.py`, 13 of 13 True, ALL TRUE, output byte-identical to `check_tf_output.txt` (`rerun_check_tf_output.txt`).
- **Word and number checks** (`GR\project\tools\`, on the fixed file, after the state line): `check_words.py` 0 in our own sentences, 0 in Lean names, 2 in the author's quoted words (msg_611, msg_724, as before). `check_numbers.py` APPROX 0, CHOICE 22, VALUE 21: the same hits as before the fix (diff of the hit lists empty; each read in section 12 of the derivation); only the number of numerals set apart grew (843 to 897: page numbers 846, 847, line 52, the times and hashes of the new text). Outputs `check_words_before_fix.txt`, `check_words_after_fix.txt`, `check_numbers_before_fix.txt`, `check_numbers_after_fix.txt`.

## 4. The narrowings and the strengthening (physics item 9, told)

- **Narrowed (Fix 1):** TF-3's row for any T₀ now gives each held part's energy and momentum rate, not its momentum, the same at every moment, because parts held at distinct places with constant rates adding to zero keep the total in every time of the class while their momenta change (the still-arrangement conclusion, nothing that holds energy moves and nothing is exchanged, is unchanged).
- **Narrowed (Fix 4):** TF-1 now names that T is twice continuously differentiable, since R_a uses the derivatives of σ_T.
- **Strengthened (TF-2b):** compiled as the equivalence `bounded_exchange_iff`, for exchanges of bounded duration (E_w) on a nonempty open set of w holds exactly when no part's momentum or energy changes, in every number of distance coordinates, one included, with no use of special relativity at a place: stronger than the published 3.4, line 37 ("with two or more distance coordinates").
- Not weakened: Fix 3 states general relativity's premise as he holds it (his T^λ_σ beside t^λ_σ); the burden stays on that premise, and 4 (c) decides both entries.

## 5. Published places stated narrower than the derivation (for the next-release list; the check's section 8, `GR\doc5\page_visible.txt`)

1. Line 37 (3.4): "meet only with no exchange" with two or more distance coordinates: for bounded exchanges, every number of distance coordinates (TF-2b; `bounded_exchange_iff`).
2. Lines 956 to 959 (premise row "Two or more distance coordinates; distinct places") and line 2212 (the classes of Theorem T): right for T (b) at any duration; T1 for bounded exchanges does not need it.
3. Line 37 and 3.4 (i) as a whole: Theorem T and T1 for the linear times of A's description; now carried for the uniform-tilt families at N clock rates (TF-2, C-16), for the families that do not change in time (TF-3: any duration, every number of distance coordinates, both readings) and for all families (TF-4).
4. Line 150 (E3, point 4), "over a bounded interval": TF-3 carries it for any duration in its class.
5. Line 1959, **NU-6's second sentence** ("The times of observers in uniform motion across a region where the clock rates differ are not written."): now written (TF-0 (iv): a time exactly where d(Bᵀu₀/f) = 0; TF-2 for the uniform-tilt families).
6. Line 119, E2, and line 150's "that entry is the premise of E2": general relativity's entry named as the clocks and rulers' alone; his (8) also has the carrier's entry of T^λ_σ for every force but gravity (Fix 3).

## 6. Files

- `TR\docs\gr-doc5-at-once\derive\DERIVE-THEOREM-T-FAMILIES.md` (fixed), `…\derive\DERIVE-THEOREM-T-FAMILIES.before_fix.md` (backup, as checked).
- `TR\docs\gr-doc5-at-once\derive\scripts_theorem_t_families\`: the two Lean files (as now), `compile_fix.log`, `compile_bounded_fix.log`; the script and its output unchanged.
- `LEAN\patterns_codex2\derive_theorem_t_families\`: the two scratch Lean files with the checker's additions, `compile_fix.log`, `compile_bounded_fix.log`.
- `TR\docs\gr-doc5-at-once\reviews\FIX-DERIVE-THEOREM-T-FAMILIES_work\`: `restore_lf.py`, `restore_lf_output.txt`, the two compile logs, `exits.txt`, the two rerun outputs, the four word and number check outputs.
