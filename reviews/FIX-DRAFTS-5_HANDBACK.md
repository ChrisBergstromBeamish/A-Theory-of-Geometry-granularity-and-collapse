**State, Sat 5 Dec 2026, 23:14 PST (by `date`): DONE.** FIX-DRAFTS-5.

Read first:
- `docs\general-batch-2\reviews\CHECK-DRAFT-GENERAL-BATCH-2.md` (whole);
- the draft and the reply (whole);
- the model hand-back `reviews\FIX-DRAFTS-4_HANDBACK.md`;
- the checker's `GeneralBatch2Check.lean` (K1 to K6, read only);
- `docs\object-geometry\SPEC.md` c1;
- `project\WORDS.md`;
- in the `patterns` root: `Roster.partner_floors`, `three_harmonics`, `k_harmonics`, `k_line_wave` and `TripsWholeTurn`'s labels.

**The draft compiles.** Exit 0, no other diagnostic. 37 declarations, every one on `propext`, `Classical.choice`, `Quot.sound` only. No `sorry`.

**Nothing is weaker.** Two statements are stronger (D4, D10), and the scratch file proves that each new statement implies its earlier form. Every other change is in a docstring, a local variable name or one proof. No STOP was needed.

# FIX-DRAFTS-5: the corrections of CHECK-DRAFT-GENERAL-BATCH-2 applied to the draft

T = `TR\`. My working folder is `LEAN\patterns_codex2\fix_drafts_5\` (new).
- Nothing was written in `patterns`, `patterns_codex`, `gemini` or any `Drafts\` folder.
- No `lake build`. One Lean process of mine at a time, and no other Lean process was running before my first run (16.1 GB free).
- No specification and no review was edited. No Downloads folder was opened or listed.
- Diffs, run outputs and the scratch statements are in `T\reviews\FIX-DRAFTS-5_work\`.

## 0. Backups and hashes

| File | sha256 |
|---|---|
| `docs\general-batch-2\codex_draft\GeneralBatch2.lean.before_fix5` | `ee37fb13…85d9ad` (= the checked draft, as the check's section 0 gives it) |
| `docs\general-batch-2\codex_draft\CODEX_REPLY.md.before_fix5` | `1802f9f4819c6c252543549228f3f41f34a9449c1337ba884868532c9a4f5cbf` (= the reply as the check read it) |
| `GeneralBatch2.lean` (corrected; 1077 lines, 37 declarations) | `bafecbde0b7d32242bfb51e9126751dc8b32acb26bf769ff199deee88b378854` |
| `CODEX_REPLY.md` (corrected) | `82f2f4fc1110d673e3bd41ddaca3f1445f30671a6ecf41ae4192fa9d4f7e59f5` |

- The T `.lean` file is byte-identical to the compiled copy `fix_drafts_5\GeneralBatch2.lean` (`cmp`).
- The reply's code block is byte-identical to the file. `splice_reply.py` checked this after it wrote the reply: both sha256 `bafecbde…8854`.
- The reply's "Last `lake env lean` output" holds my run of the corrected file first. Codex's run on the first draft follows it, labelled as such, and is byte-identical to the block in the backup (checked by script).

## 1. The draft: what changed

Full diff: `FIX-DRAFTS-5_work\GeneralBatch2.lean.diff`. Line numbers are those of the corrected file.

| Line | Declaration | Correction | Change |
|---|---|---|---|
| 3 | imports | D10 | `import Patterns.Finite.Roster` (built in `patterns`) |
| 311 to 316 | `colour_wave_cone` | D1 | D1's text added, word for word: the `free` clause, read as how a colour wave evolves, rests on CC-P01, CC-P02 (UNTRACED) and the variation as physics (**IMPORT**, SPEC 3.1). E and J carry their names by DEF C-1. |
| 324, 821, 836, 928, 939, 989 | `colour_wave_two_occupied_iff`, `modal_floor_circular`, `signature_energy_ray`, `history_one_roll`, `history_mixed_control`, `emission_filtered_odds` | D2 | "Instance of `X`" → "Corollary of `X` (general; no number)" |
| 549 to 553, 560 to 565 | `three_harmonics_at_reading`, `k_harmonics_at_reading` | D3 | The checker's text, split at its "resp." (see N2). The claim "DERIVED for the three positive bands" is gone: the library clauses are now "cited", and called witnesses of the fibre, not substitutions. |
| 641 to 662 | `clock_change_canonical` | D4 | D4's sentence: an instance of `object-geometry` c1 (ii) `modal_totals_kept` at b′ = b, c = f > 0, for q = ω (c = f) and q = m, 1 (c = 1). **Statement: each series clause now takes its own `HasSum`** (D4's "until then"). `modal_totals_kept` is not drafted anywhere: grep of `LEAN` finds it only in the checker's K5. **Stronger:** the energy clause needs only the energy sum. |
| 669 to 674, 709 to 711 | `clock_registration_finite`, `clockChange_modal` | D7 | "Instance of `InternalModes.clock_change_canonical`" → "Instance of `object-geometry` c1 (ii), through `clock_change_canonical` until that card is drafted". At 711 the label reads "(`space-charge` c1, §3.12)" (N3). |
| 671 to 674, 681 to 690 | `clock_registration_finite` | D5 | "the trial unit" → "the trial normalization (CC-P05; a preparation's normalization, not a unit: SPEC a2)" (N4). The local variable `mass` → `coef`. |
| 711 | `clockChange_modal` | D5 | "The registered mass" → "The registered inertia μ/f" |
| 749 to 762 | `clockChange_modal`, proof | D4 (consequence) | The proof calls the split clauses: `gen.2.1 sumE` and `(gen.2.2.1 sumJ).tsum_eq`. The old `sumI` (summability of ‖b‖²) was needed only for the old combined hypothesis, so it is removed. **The statement is unchanged.** |
| 454, 488, 505, 580, 610 | `lines_free_at_reading`, `zero_energy_no_lines`, `zero_wave_no_lines`, `colour_forward_rows`, `colour_wave_scale_invariance` | D5 | "positive mass" → "positive inertia coefficient M" (twice); "every mass" → "every M"; "the positive parameters" → "the positive constants"; "the mass coefficient" → "the coefficient M" |
| 852 to 874 | `partner_floor_substitutions` | D10 | A third clause: `Roster.cost [-1,1,0,2,0] = 11 ∧ Roster.cost [-1,1,0,0,0] = 3`, proved by `Roster.partner_floors.1` and `.2.2.2.2.1`, the library's first and fifth clauses. The docstring cites them "as its instances, the floor being E_*·`cost r`, E_* = ω₁J_*". **Stronger** (a conjunct added). |
| 911 to 920 | `history_total_kept` | D5, D9 | "per-process" → "per-roll". D9's text added, word for word. |
| 960 to 967 | `emission_outcome_admitted` | D5, D6 | "surviving weight `hZ`" → "positive surviving total `hZ`". D6's text replaces "The SPEC assigns it, …", word for word (N5). "reweighting" → "renormalization" (N6). |
| 990, 1017 | `emission_filtered_odds`, `emission_two_options` | D5 (N6) | "reweighting" → "renormalization"; "positive preweights" → "positive input odds" |

**Not added, as the brief says:** K1 to K6. The check marks none of them for the draft.
- K6, the corrected `space-colour` 3.6 row, is the SPEC's S1. The check says the draft already proves the corrected statement (`line_count_iff`, "it carries S1").
- D4 cites K5b only as the reason for the split.

**Statements compared** (`fix_drafts_5\sig_diff.py`, every declaration's statement with comments and docstrings dropped):
- 52 declarations, the same names, before and after;
- 50 statements unchanged;
- two changed, `clock_change_canonical` and `partner_floor_substitutions`.

## 2. The reply: what changed

Full diff: `FIX-DRAFTS-5_work\GeneralBatch2_CODEX_REPLY.md.diff`.

- **Paragraph 1.**
  - "This edition carries the corrections of CHECK-DRAFT-GENERAL-BATCH-2 (D1 to D10)."
  - The compile, the two stronger statements and the other kinds of change.
  - **D8's G8 line, word for word.**
  - The link to Codex's file, kept and named as the first draft.
- **Paragraph 2.** Codex's sentences are kept; one sentence on how the corrected file was compiled is added.
- **The opening of the notes.**
  - D1's replacement, word for word: "c1 (iii)'s free solution, read as physics, rests on the variation (IMPORT, SPEC 3.1); no other card uses an IMPORT."
  - "Premises keep their specification labels, or the library's where the specification does not name them (note 7)."
  - "Instance of" against "Corollary of".
- **Notes.** They now carry the file's labels.
  - Note 1: D1 and D2.
  - Note 2: D3, the checker's text with "resp." as given.
  - Note 4: D4 and D7, with K_C and K_Q as "colour" and "electric, `space-charge` c1", and D5's trial normalization.
  - Note 5: D2 and D10.
  - Note 6: D2, "per-roll" (D5), "weighted sum" → "the sum Σ_i q_i|b_i|²" (N6), and D9 word for word.
  - Note 7: D2, "positive input odds" (D5), "as the library labels them" (D6), and D6's two sentences.
- **"Complete file" and "Last `lake env lean` output":** as in section 0.

## 3. Compile

**The draft.**
- Command: `lake -d LEAN\patterns env lean fix_drafts_5/GeneralBatch2.lean`, run from `LEAN\patterns_codex2\`, the check's way. It ran 23:10:51 to 23:11:03 PST.
- **Exit 0.** No warning, no error, no message other than the axiom lines.
- 37 axiom lines (`FIX-DRAFTS-5_work\general_batch_2_run.txt`), all `[propext, Classical.choice, Quot.sound]`. `parse_run.py` joins wrapped lines and counts them.
- No `sorry`, `admit`, `axiom` or `native_decide` in the file. `Roster.partner_floors` is proved by `decide +kernel`, which adds no axiom; the axiom line of `partner_floor_substitutions` shows only the three standard ones.

**Scratch, each changed statement implies its earlier form.**
- File: `fix_drafts_5\GeneralBatch2Scratch.lean`, the corrected file plus `scratch_tail.lean`, also in the work folder. It ran 23:12:19 to 23:12:31 PST, the same way.
- **Exit 0.** 41 axiom lines, all standard (`scratch_run.txt`).
- The earlier forms are copied word for word from the backup. Each implication takes the new statement as a proposition, pointwise in every argument, and does not use the new proof:
  - `clock_change_canonical_new_implies_old`;
  - `partner_floor_substitutions_new_implies_old`.
- `old_forms_hold` applies both implications to the proved theorems.
- `clock_change_energy_alone` shows the strengthening: the energy clause with no other sum assumed.

## 4. Deviations and choices (none weakens anything)

- **N1 (D10, optional).** It is applied, as FIX-DRAFTS-4 applied its optional corrections (M6). "Cite" is done in Lean as a conjunct proved by the library's clauses, so the citation is checked by the kernel. It needs the new import of `Patterns.Finite.Roster`. That module imports only Mathlib, its names are in `Patterns.Finite.Roster`, and nothing clashed.
- **N2 (D3).** The checker gives one text for both theorems with "(resp. …)". In the file it is split:
  - `three_harmonics_at_reading` gets "k = 3" and "the library's `three_harmonics`";
  - `k_harmonics_at_reading` gets "every k > 0" and "the library's `k_harmonics` and `k_line_wave`".

  The values the old docstrings gave for the cited lemmas are kept, in my words, as facts of those lemmas: 1/6, 1/12 and 1/3; 1/(2k), 1/(4k) and 1/k. "Trial-unit share" became "share … of J_* = Mν/8 (CC-P05's trial normalization)". The reply keeps the checker's "resp." form as given.
- **N3 (D7, line 696 of the check).** The draft already had "(space-charge c1, §3.12)". I put it in the checker's form, "(`space-charge` c1, §3.12)", rather than add it a second time. D7's new words are placed before "on the finite colour wave" and "on the positive-frequency electric modal state", with commas.
- **N4 (D5, "the trial unit" at two places).** The first place has D5's full text. The second, "CC-P05 for the trial unit", became "CC-P05 for the trial normalization", so that the parenthesis is not repeated. CC-P05 stays UNTRACED, as the check's premise table has it.
- **N5 (D6).** TripsWholeTurn's labels were checked in the root the draft compiles against (`patterns`, 2 Dec 19:21). It labels TRIP-PHASE, ROUTE-TURN and EXIST-READING "AXIOM (the standing-wave axiom, msg_1047)" and ANCHOR-EXT "OBSERVED, provisional", so D6's text is true there. `patterns_codex2`'s copy (30 Nov) still says UNTRACED for the three. FIX-DRAFTS-4's section 5 named the two roots the other way round; this is the library sync item it lists.
- **N6 (D5 extended: "weight").** WORDS.md never uses "weight". D5 names only "surviving weight" (line 943) and the reply's "input weights". The same word also stood in "reweighting" (two docstrings), "preweights" (one docstring) and the reply's "weighted sum". These became "renormalization" (the check's own word, "P₁ the renormalized odds"), "input odds" (D5's word for the same P₀) and "the sum Σ_i q_i|b_i|²". The Lean name `weightedTotal` is code and stays.
- **N7.** In D5's "The registered inertia μ/f", the sentence still ends "are `μ/f, fv, L, X, fV`", so μ/f appears twice. I kept the checker's exact text.
- **The word "count".** The words check finds the same 6 hits in the file and 9 in the reply as before, all for numbers of lines. The check allows these ("'Count' is used only for numbers of lines: allowed"). After the edits there is no "mass", "weight", "process" or "parameters" in our own sentences.

## 5. Nothing is weaker (rule 9)

- Only two statements change, and both are stronger. The scratch file proves that each implies its earlier form.
- Every other change is in a docstring, a local name or the proof of `clockChange_modal`, whose statement is unchanged.
- No label is lowered. D1 adds an IMPORT that was in use but not named, as the check directs; it names a premise and weakens no result. D3 removes a claim of derivation that the proof did not make and calls the library clauses cited, which is a correction of the label.
- No result is moved behind an added condition. The split of D4 removes conditions.

## 6. Premises and laws

- **No premise is added to any theorem.** These labels are named, as the check directs:
  - c1's free equation read as physics: IMPORT (D1);
  - DEF C-1 for E and J;
  - HAPPENS, WHOLE-OPTIONS and SUPPORT: UNTRACED as formalizations (D9);
  - `phaseMap` as GEO-X-20's free evolution and as the library's centre-shift reading: UNTRACED as a general law (D9);
  - A3.1 and A3.4 for q the amount of energy and q a momentum component; A3.2's one named observer (D9);
  - TripsWholeTurn's AXIOM and OBSERVED labels, credited to the library (D6);
  - CC-P05's J_* as a preparation's normalization, not a unit (D5).
- **Law list:** none new. It is the check's own: the selected Forms (UNTRACED), the variation as physics (IMPORT, now named), A3 item 5 (AXIOM), the standing-wave axiom (AXIOM), and FILTER-ODDS, REGION-ACTION and the chance premises (UNTRACED).
- No premise of general relativity is used. The first paper appears nowhere. No measured number enters.

## 7. For the project manager (not changed here)

- **Codex's copy.** `patterns_codex\Drafts\GeneralBatch2.lean` still holds the first draft; it was not touched.
- **The compile root.** The corrected draft still needs `lake -d LEAN\patterns env lean`, and now also `Patterns.Finite.Roster`, which that root has built.
- **For Codex.** Draft `object-geometry` c1 `modal_totals_kept`. Then `clock_change_canonical` becomes a call of it (D4's next step), and `clock_registration_finite` and `clockChange_modal` cite it directly (D7).
- **Holders, as in the check's section 9:**
  - c5 → `object-geometry` c1;
  - BSMNEW c1 → `space-charge` c6;
  - `clockChange_modal` → `space-charge` c1.
- **SPEC findings, not mine to apply:**
  - `space-colour` S1 to S5;
  - `bsm-new-particles` B1;
  - `geometry-baryon-constraints` G1;
  - `force-carrying-excitation` F1 to F4.
- **Library sync item:** the TripsWholeTurn labels differ between roots (N5).
- **Files:**
  - `LEAN\patterns_codex2\fix_drafts_5\` holds:
    - `GeneralBatch2.lean`, the compiled copy;
    - `GeneralBatch2Scratch.lean` and `scratch_tail.lean`;
    - `run1.txt`, `run_output.txt` and `scratch_run.txt`;
    - `parse_run.py`, `sig_diff.py`, `splice_reply.py` and `tmpl_output.md`.
  - `T\reviews\FIX-DRAFTS-5_work\` holds the two diffs, the two run outputs and `scratch_tail.lean`.
