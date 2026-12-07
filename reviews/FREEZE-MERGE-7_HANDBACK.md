# FREEZE-MERGE-7: the round-7 merge into `plan\FROZEN.json`, and the round-7 writing plan

**State:** DONE, Monday 7 December 2026, 03:39 to 03:52 PST (by `date`), on the 2026 Laptop. Model opus. THEORY_COMMON read, with its read-first list (PREMISE_RULE, PROOF_GATE, the Iron Man protocol, WORDS and the Words of COMMON_RULES, the article template; physics rules 7 to 14 handed at the start). The model I followed: FREEZE-MERGE-6's hand-back and its `merge6.py`. I applied CHECK-FREEZE-7's verdicts and the brief's decisions mechanically. No physics was written or judged here. NEXT: FIX-LEAN-5L may update states in FROZEN.json; it starts from sha256 `cf8b5f0a7757e1ee16761d19d783cc44d16388c35bea6336e3cb4545f1dbd6fc` (442 rows).

**In brief.**
- FROZEN.json had **390 rows before and has 442 after**. It was written once, at 03:50 PST, and the JSON parses.
- **52 rows were added** at indices 390 to 441, all with state `frozen`: 49 FREEZE AS PROPOSED and 3 FREEZE AFTER CORRECTION. The proposal's 60th row, the HOLDER, is a decision with no statement. Its decision is recorded on rows 1, 2 and 3 as added fields only.
- **The three corrections are in.** They change labels only, and no statement text or hash changed:
  - `turn_law`'s docstring;
  - the `premises` of rows 44, 45 and 46;
  - the `gate` clause D of rows 44 and 45;
  - `compat_p` of row 46.
- The corrected docstring was compiled in scratch.
- **7 rows are held out**, with their reasons in section 3. They are not in FROZEN.json.
- The writing plan is `plan\ROUND7_WRITING_PLAN.md` and `.json`.

## 1. What I read and what I wrote

**What I read** (about 230 kB; I read large files by script or only the lines used):
- the brief; THEORY_COMMON and its list;
- FREEZE-MERGE-6's hand-back and `merge6.py`;
- CHECK-FREEZE-7.md whole, and its JSON by script;
- FREEZE-PREP-7.md whole, with the proposal and `not_proposed.json` by script;
- `tools\freeze_hash.py` (its functions);
- the check's `turn_law_docstring_corrected.txt`, and the call proofs in `CF7_R488.lean` and `CF7_R524.lean`;
- `FP7_R585.lean` around `turn_law`, `FP7_R266.lean` whole, and the outlines of `FP7_R488` and `FP7_R524`;
- FROZEN.json's `_how_to_read` and rows 1 to 3, 382, 386 and 388;
- the draft card `FREEZE-PREP-7_work\cards\R585_turn_law_addition.md`, its premises line only;
- in the roots, read only: `def bloch` (AttrHandedness.lean) and `theorem colour_J_power` (Variation.lean), by grep, and which target modules exist.

**What I wrote:**
- `plan\FROZEN.before_merge7.json`: the file before the merge, byte for byte (sha256 `2a49f8ca262f8a8665e78505678169ae616ba0fc7f9184861120dd92b2ce4d86`).
- `plan\FROZEN.json`, written once. Its sha256 after the merge is `cf8b5f0a7757e1ee16761d19d783cc44d16388c35bea6336e3cb4545f1dbd6fc`.
- `plan\ROUND7_WRITING_PLAN.json` and `.md`.
- `reviews\FREEZE-MERGE-7_work\`:
  - `survey.py`, `survey2.py` and `survey3.py`: read only;
  - `assemble7.py`, which builds the scratch files; every edit is an exact replacement that must match once;
  - `merge7.py`, which builds the rows and the plan and checks everything. It writes only with `--write`, and only after asserting that FROZEN.json had not changed since it read it;
  - `check_frozen_7.py`, which re-reads what was written;
  - the outputs `assemble_out.json`, `merge_stdout.txt`, `merge_out.txt`, `rows_new.json`, `rows_changed.json` (rows 1 to 3, before and after), `summary.json`, `plan.json`, `plan.md`, `check_frozen_7_out.txt`, `roots_before.txt` and `roots_after_lean.txt`.
- Scratch:
  - `LEAN\patterns_codex2\freeze_merge_7\`: `FM7_R585.lean`, `FM7_R488.lean` and `FM7_R524.lean`, with their `.log` files, and `run_one.sh`;
  - `LEAN\gemini_scratch\freeze_merge_7\`: `FM7_R266.lean` and its log.
  - Lean ran from the scratch folder, never from a root.

**What I did not touch:** no card, page, derivation, register, proposal, check file or root file; no `lake build`; no Downloads folder; no search from the home folder or a drive root. No sub-agents and no Codex were used.

`check_frozen_7.py` confirmed after the write:
- the top level and `.lake` of both Lean roots are unchanged since before my runs;
- no FM7 file stands in either root.

## 2. The rows

### 2.1 Added: 52 rows, all `frozen` (indices 390 to 441)

| Indices | Register | Statements | Kind | Root, module | Verdict |
|---|---|---|---|---|---|
| 390 to 395 | R488 | `joint_admits_iff`, `constant_admits_all_iff`, `constant_excluded`, `one_space_differs_excluded`, `parity_excludes_constant` (instance), `unit_rest_admits_one` (instance) | PLACE | ROOT-L, `Patterns/Stage1/SpaceColour.lean` | AS PROPOSED |
| 396 | R524 | `loop_J_power` | PLACE | ROOT-L, `Patterns/Analysis/Variation.lean` (before line 1050) | AS PROPOSED |
| 397 to 404 | R524 | `one_profile_reading_zero`, `registered_effort_identity`, `efforts_balance_general`, `forced_pair_turn_rate`, `free_pair_turn_rate` (instance), `eqp4_efforts_balance` (instance), `eqp4_tau_a_is_derivative` (instance); `registered_sector` (WRITE) | PLACE ×7, WRITE ×1 | ROOT-L, `Patterns/Stage1/SpaceChargeCoupling.lean` (new with R523) | AS PROPOSED |
| 405 to 416 | R526 | `forward_monomial` … `source_envelope_change` (11), `forward_inverse` | PLACE | the same | AS PROPOSED |
| 417 to 420 | R723 | `hadd_run_shares`, `hadd_run_readings`, `hadd_run_exists`, `nucleon_keeps_iff` | PLACE | ROOT-L, `Patterns/Stage1/QuarkDown.lean` (new) | AS PROPOSED |
| 421 | R554 | `exc_third_centre` | PLACE | ROOT-L, `Patterns/Stage1/AttrExclusion.lean` | AS PROPOSED |
| 422 to 429 | R581 | `mirror_lift_group` … `mirror_reading_O3` (8) | PLACE | ROOT-L, `Patterns/Stage1/AttrHandedness.lean` | AS PROPOSED |
| 430, 431 | R585 | `rest_axes_transport`, `spin_transport_kept` | PLACE | ROOT-L, `Patterns/Stage1/AttrMagnetism.lean` | **AFTER CORRECTION** (fields) |
| 432 | R585 | `turn_law` | WRITE | the same | **AFTER CORRECTION** (docstring, fields) |
| 433 | R592 | `orbital_slope` | PLACE | the same | AS PROPOSED |
| 434 | R266 (b) | `clock_class_needs_continuous_density` | WRITE | ROOT-G, `Proofs/General/ClockExists.lean` (new) | AS PROPOSED |
| 435, 436 | R281 | `span_every_direction`, `span_confined_two_parts` | WRITE | ROOT-G, `Proofs/General/Span.lean` (new) | AS PROPOSED |
| 437, 438 | R282 | `nearest_of_time_invariant_options`, `nearest_common_frequency_no_time_part` (instance) | PLACE | ROOT-L, `Patterns/Stage1/GranularityTheGrainChains.lean` (new in round 6) | AS PROPOSED |
| 439 | R286 | `excludes_iff_oneSupport` (with `WithinOwnWhole`) | PLACE | ROOT-L, `Patterns/Stage1/GeometryWhereWhenWhat.lean` | AS PROPOSED |
| 440 | R900 | `uniform_turning_receiver_readings` | PLACE | ROOT-L, `SpaceChargeCoupling.lean` | AS PROPOSED |
| 441 | R545 | `antisymmetric_repeated_zero` | PLACE | ROOT-L, `AttrExclusion.lean` section C6 | AS PROPOSED |

The full list, with every hash, is in `FREEZE-MERGE-7_work\rows_new.json` and in the writing plan.

**The fields of each row.** They follow FREEZE-MERGE-6's form:
- name, doc, `cited_by`, card, `card_file`, `file_frozen`, statement, sha256 (v1) and sha256_full;
- `general_or_specific` (the check's words), with the proposal's words in `general_or_specific_proposed`;
- division, state, `proposed_at`, kind, `register_row`, root, module, `module_path`, calls and check (the CHECK-FREEZE-7 verdict, file and line);
- `check_of_card` (the card's re-gate check) and `proposal_row_index`;
- the source proof:
  - for each PLACE row, `proved_already`: the proof's scratch file and line, with FREEZE-PREP-7's and CHECK-FREEZE-7's compile records, and every source the check found EXACT;
  - for each WRITE row, `proof`: a new proof from the card;
- every proposal field (gate, `parse_check`, definitions, context, premises, …);
- the check's findings: `check_against_card`, `check_member`, `check_note`, `check_in_sources`, `check_definitions` and `check_context`;
- `compiled_merge7`: this merge's run where the text stands in an FM7 file, otherwise "not recompiled here", with both earlier logs;
- `frozen_from` and `frozen_at` = `2026-12-07 03:50 PST`, by `date`.

`_how_to_read` gained one sentence defining the new fields `docstring`, `instance_proof` and `holder_round7`.

### 2.2 The corrections applied (CHECK-FREEZE-7 section 4, labels only)

1. **Rows 430 and 431** (`rest_axes_transport`, `spin_transport_kept`):
   - `premises` is now the check's corrected text, word for word. COMPAT-P is DERIVED on FORM's premises for comparisons through own units. FORM's premises are row 50 (ii) on SR-1's line and (L); S-I with E-R, A3-M, A-1e and L-1e, all UNTRACED; SA-2's linearity; and msg_609, a HINT.
   - `gate` clause D now reads: "COMPAT carried as `hcomp`; the a2 reading names COMPAT-P (DERIVED on FORM's premises, DERIVE-FORM-KEPT FK-1 (a))".
   - The old texts are kept in `premises_proposed` and `gate_proposed`.
2. **Row 432** (`turn_law`):
   - `premises` and `compat_p` are now the check's corrected texts. The old ones are in `premises_proposed` and `compat_p_proposed`.
   - The new field `docstring` holds the corrected docstring (sha256 `docstring_sha256`). It is byte for byte the check's `turn_law_docstring_corrected.txt` and its section 4.1. The old docstring is in `docstring_proposed`.
   - `file_frozen` is now `FM7_R585.lean`, where the corrected docstring stands directly above the unchanged statement. `file_proposed` keeps the proposal's file.
   - The docstring is not part of either hash.
3. The script checked every corrected text word for word against CHECK-FREEZE-7.md and the check's JSON.

### 2.3 The writer's notes (the brief)

- **`unit_rest_admits_one` (395)** is proved by calling its general results:
  - `instance_proof` holds the call proof: `constant_admits_all_iff` at c = 1 and `joint_admits_iff` at M = {c}.
  - `writer_note` says so, with the docstring "Instance of …".
  - I compiled it under the frozen text in `FM7_R488.lean`: exit 0, standard axioms.
- **`eqp4_efforts_balance` (402)** is proved by calling its general result:
  - `instance_proof` holds the call proof: `efforts_balance_general` at N = M = 1.
  - I compiled it under the frozen text in `FM7_R524.lean`: exit 0, standard axioms.
- **`loop_J_power` (396):**
  - The lemma and its steps `dx_scaled` and `dt_scaled` are placed before Variation.lean:1050. That line is where `colour_J_power` stands (grep, 03:42).
  - `colour_J_power`'s proof then becomes the call at σ = −1. The check compiled that call.
- **R581 (422 to 429):** `bloch` is at AttrHandedness.lean:96 (grep, 03:42). The rows' `module` text says 77, the line when FREEZE-PREP-7 read the file. The writer declares only `su2` and `rot`.
- **Also recorded as notes:**
  - the check's section 6 item 5 contexts, in `check_context`;
  - the told items, in `check_told_rule9`: `registered_sector` and `forward_inverse`;
  - the check's point on row 13's `instance_of`, in `instance_of_check` (section 8 item 2).

### 2.4 The HOLDER decision (space-charge c5): rows 1, 2, 3 in place

- Rows 1 (`coord_eq_of_sum_rows`), 2 (`exists_agree_ne_of_dual`) and 3 (`coord_fixed_iff_mem_span`) gained these fields:
  - `holder_round7`: the decision and the check's words;
  - `holder_round7_proposal`;
  - `round7_merged_at`;
  - `root`, `module` and `module_path`, which they lacked.
- Their text, hashes, state and `frozen_at` are unchanged, and `check_frozen_7.py` asserts this.
- No Lean changes.

### 2.5 `WithinOwnWhole`

The proposal gives `WithinOwnWhole` no row of its own. It is a definition block in row 55's `definitions`, and FREEZE-PREP-7 section 4 says it is "frozen with the iff's row". So, by the brief ("if the proposal gives it one"), **no definition row is added**. It stands in row 439's `definitions`, with its own sha256 (`0bb55d5c…`). Row 439's `definition_note` says so, and says that the `premises` field's "see its row" means row 439 itself.

## 3. Held out: the 7 DO NOT FREEZE rows (not in FROZEN.json)

| Proposal row | Register | Statement | Reason (CHECK-FREEZE-7) |
|---|---|---|---|
| 31 | R723 | `delta_class_qd_set` | Decision (b): a measured input is substituted (BNC-E01's r = 2 and run of four; AN-8's P = 1); fewest proofs. The check found the decision's reason wrong for this row. The general rows give each family's q_d and which NUCLEON-ADD keeps, but not "exactly the rationals strictly between −1 and 0". No page or SPEC line states that today, so no claim is lost. If one does, its carrier is the general form `hadd_run_qd_set_general` (every r ≥ 1, every run of m ≥ r + 2 readings; elaborated by the check with `sorry`, true by hand). |
| 32 | R723 | `delta_class_qd_set_hadd` | The same as row 31; it is the instance of `hadd_run_qd_set_general` at r = 2, m = 4 (compiled by the check). |
| 33 | R723 | `delta_nucleon_keeps_iff` | Decision (b). Carried by `nucleon_keeps_iff` (row 420) at r = 2, P = 1, by substitution and a cast. |
| 34 | R723 | `kept_iff` | Decision (b). Carried in effect: the arithmetic of the substituted equation 2N = 6 + 3k₀ (`omega`). |
| 49 | R266 (a) | `clock_rate_exists` | Held, as proposed (`do_not_freeze`): a Mathlib gap of size L (D^{1,2} with weak gradients, truncation, De Giorgi–Nash–Moser, Harnack). Its three definitions (`HasWeakGrad`, `InD12`, `WeakSol`) go with it. No kept row names them; `FM7_R266.lean` compiles R266 (b) alone. |
| 54 | R282 (b) | `time_part_bound` | Decision (c): no page or SPEC line states this bound (searched by the check). It follows in one line from `ms25_strict` (G7). |
| 56 | R286 W2 | `definitions_alone_do_not_exclude_general` | Decision (c): the page's "and not otherwise" is the "only if" of `excludes_iff_oneSupport` (row 439) in the page's setting. W2's definitions-alone statement is stated by no page or SPEC (G7). |

The script checked that no kept row's statement, proof (in its `file_frozen`) or definitions names any of the seven, or the three definitions only row 49 carries.

## 4. The hashes, verified three ways

1. **`freeze_hash.py`'s own functions** were run on all 52 texts, both cuts: every hash equals the row's.
2. **The texts in their files:**
   - Each text stands once, character for character, in its `file_frozen`, at `file_line`.
   - **`tools\freeze_hash.py` run as a program** (`--json`, `--json --v1`) on `file_frozen` and on this merge's compile file: 70 of 70 equal.
   - `check_frozen_7.py` ran the program again on the written FROZEN.json (15 files, all 52 rows).
3. **The definitions and the proposal:**
   - Every definition block's own hash recomputes and stands once in `file_frozen`: 21 names, one text each.
   - Every statement and both its hashes equal the proposal's, which the check recomputed (59 of 59).
   - `eqp4_efforts_balance` keeps two different hashes (v1 `aaccc128…`, full `863464c0…`: depth-0 `let`s), as proposed.

## 5. The scratch compiles (`lake -d <root> env lean`, one at a time, never `lake build`)

| File | Root | What | Run (PST) | Exit | Errors | sorry | Axioms |
|---|---|---|---|---|---|---|---|
| `FM7_R585.lean` | patterns | FP7_R585 with `turn_law`'s corrected docstring; rows 44 and 45 with their proofs | 03:44:58 to 03:45:04 | 0 | 0 | 1 (`turn_law`, WRITE) | standard for `rest_axes_transport`, `spin_transport_kept` |
| `FM7_R488.lean` | patterns | FP7_R488 with `unit_rest_admits_one`'s proof as the call | 03:45:04 to 03:45:09 | 0 | 0 | 0 | standard, all six |
| `FM7_R524.lean` | patterns | FP7_R524 with `eqp4_efforts_balance`'s proof as the call | 03:45:09 to 03:45:15 | 0 | 0 | 1 (`registered_sector`, WRITE) | standard for the other eight |
| `FM7_R266.lean` | gemini | FP7_R266 without R266 (a) and its three definitions: (b) alone | 03:45:15 to 03:45:20 | 0 | 0 | 1 (the WRITE text) | — |

"Standard" means propext, Classical.choice and Quot.sound only. The namespace in each file is renamed FreezeMerge7, and each file carries one header comment.

No ROOT-G text was corrected. The gemini run checks only that the new module holds R266 (b) without the held-out (a).

## 6. The writing plan (`plan\ROUND7_WRITING_PLAN.md` and `.json`)

It has round 6's form: parts by root, then modules, then statements in order. Each entry gives:
- the FROZEN row index;
- the kind and the action;
- how: the proof's file and line, or the card;
- the card, the state, `sha256_full`, the calls and notes (context once per module, the check's context, and the definitions declared there).

| Part | Lean root | Entries | PLACE | WRITE | New rows | Modules |
|---|---|---|---|---|---|---|
| ROOT-L round 7 | `LEAN\patterns` | 50 | 48 | 2 | 49 | 9: SpaceColour, Variation (`loop_J_power`, then `colour_J_power`'s proof edit, which has no FROZEN row), SpaceChargeCoupling (R524, R526, R900), AttrExclusion (R554, R545), AttrHandedness (R581), AttrMagnetism (R585, R592), GranularityTheGrainChains (R282), GeometryWhereWhenWhat (R286), QuarkDown (R723) |
| ROOT-G round 7 | `LEAN\gemini` | 3 | 0 | 3 | 3 | ClockExists (R266 (b)), Span (R281 ×2) |

- **Order check:** no call is placed at or after its caller, no call crosses the two roots, and each module's entries stand together.
- **Depends on round 6:** two modules are new in round 6 and not yet written. R523 (row 381) comes first in SpaceChargeCoupling, and R213 ×3 (rows 304 to 306) first in GranularityTheGrainChains.
- **"Not in this plan"** lists:
  - the 7 held-out rows;
  - R675 (held by FREEZE-PREP-7);
  - every `not_proposed.json` entry;
  - SO1 and SO2.

## 7. The tally of states

| State | Before (390 rows) | After (442 rows) |
|---|---|---|
| frozen | 53 | 105 (+52) |
| proved | 232 | 232 |
| reviewed | 32 | 32 |
| placed | 43 | 43 |
| verified | 28 | 28 |
| replaced | 2 | 2 |

## 8. For the project manager (no change made for these)

1. **Row 432 (`turn_law`), the `gate` field's item 1** still says "COMPAT-P UNTRACED only in the reading". It is the same stale label the check corrected elsewhere, but the check's section 4 does not name this field, so I left it, said so in the row's `merge_note`, and tell it here (rule 9). Correcting it is your word.
   - The same old label stands in FREEZE-PREP-7's draft card text `reviews\FREEZE-PREP-7_work\cards\R585_turn_law_addition.md` (its premises line). If that text goes into the card, the corrected docstring (row 432's `docstring`) should go with it.
2. **Row 403 (`eqp4_tau_a_is_derivative`), `instance_of`:** the check says it names a definition and should name the chain rule. I kept the proposal's text and recorded the check's words in `instance_of_check`. The brief's three corrections do not include it.
3. **Stronger texts available, as told (rule 9):**
   - `forward_inverse`: hp entries 2 and 3 are unused; `forward_inverse_three` was compiled by the check.
   - R900: the three `Summable` hypotheses are unused (choice A).
   - Both stay as frozen, on the card's class and on your R523 decision.
4. **`registered_sector`, told:** SPEC e2 asks finite-energy data; the frozen class is `Field`. Either the page states (i) to (iii) on `Field`, or a finite-energy form is still to be written (check section 6 item 3).
5. **R723 rows 31 and 32:** if a page ever states "exactly the rationals strictly between −1 and 0", its carrier is `hadd_run_qd_set_general`, which is not frozen.
6. **Space-charge c5:** SPEC c5's citation (F4) and register row R888's note change on your word.
7. **The R286 page:** the page's sentence names "every whole's parts share one support", while the iff's condition is pairwise (check 3 (c)). This is the page's to settle.
8. **FIX-LEAN-5L** starts from sha256 `cf8b5f0a…` (442 rows):
   - the round-7 rows are at indices 390 to 441;
   - rows 1 to 3 gained fields only.

## 9. Physics rules 7 to 9

- **Rule 7.** This merge changed, added or dropped no premise. The labels are the check's (its section 7):
  - The one label corrected is COMPAT-P: DERIVED on FORM's premises (A-1e, L-1e, S-I and A3-M UNTRACED; msg_609 HINT), for comparisons through own units.
  - The others stand as proposed:
    - R488: D-JOINT (DEFINITION), PRODUCT-RETURN and T1/T2/T3 (UNTRACED), B (IMPORT);
    - R524 and R526: EQP2 to EQP5 (UNTRACED), the canonical evolution (IMPORT, as `heq`);
    - R723: H-ADD and NUCLEON-ADD (UNTRACED);
    - R581: P13 and P4 (UNTRACED);
    - R585: P8 and T1 (UNTRACED);
    - R592: P7, IP3 and BIND (UNTRACED), ACTION (IMPORT);
    - R266: law (P) (DERIVED in Document 6 on H-P);
    - R281: SA-5 (IMPORT reduced), COL-OPEN (hypothesis);
    - R282: SUCC-OPT and CB-INSIDE (UNTRACED);
    - R286: ONE-SUPPORT (UNTRACED).

  **Laws introduced: none. Unreviewed laws or imports a merge step rests on: none.**
- **Rule 8.**
  - R585: the premise of general relativity touched is the Levi-Civita premise. Its compatibility half is now labelled at the files' strength: derived for comparisons through own units. It stops for the conversion through one observer's units wherever the clock rate, the tilt or the rulers change along the path (FK-2).
  - R266 (b): the general counterexample to "a clock rate of two continuous derivatives for every arrangement" wherever the density read jumps.
  - No row places a causal boundary or uses an approximation.
- **Rule 9.** Nothing is frozen weaker than the check passed it:
  - the corrections restore COMPAT-P's label to the files' strength;
  - the one stale label the check did not name (section 8 item 1) is told;
  - the stronger texts available are named;
  - the held-out rows carry no claim a page states (the check's reasons).

## 10. For the author

Nothing is asked.

## 11. Tokens

About 140,000 tokens, an estimate from the session. The harness's own count is not visible to me.
