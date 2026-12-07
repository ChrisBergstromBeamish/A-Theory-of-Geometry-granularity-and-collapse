**State, Sun 6 Dec 2026, 00:33 PST (by `date`): DONE.** FIX-DRAFTS-7.

Read first:
- `docs\general-batch-4\reviews\CHECK-DRAFT-GENERAL-BATCH-4.md` (whole);
- the draft and the reply (whole);
- the model hand-back `reviews\FIX-DRAFTS-5_HANDBACK.md`;
- the checker's `K_part.lean` (K1 to K10, read only), and that `GeneralBatch4Check.lean` is the checked draft followed by `K_part.lean` (`cmp`);
- `docs\general-batch-2\codex_draft\GeneralBatch2.lean` (sha256 `bafecbde…8854`, as FIX-DRAFTS-5 left it): its fixed `clock_change_canonical` equals K8's statement;
- in the `patterns` root: `Spectra.profile_overlap`, `flavour_modes_orthonormal`, `sine_orthogonality`, `profiles_orthogonal`; the up file's `force_split_goal`, `no_centre_force_goal`, `neutral_goal`, `signs_goal`; `Receivers.receiver_power`, `receiver_centre_fixed_controls`; `TripsWholeTurn`'s labels in both roots.

**The draft compiles.** Exit 0, no other diagnostic. 52 declarations, every one on `propext`, `Classical.choice`, `Quot.sound` only. No `sorry`.

**Nothing is weaker.** Five theorem statements are stronger, one definition is generalized, and the scratch file proves that each new statement implies its earlier form. Nine declarations are added, each one of the checker's statements (K2 to K10) at its own strength or more. Every other change is in a docstring or a comment. No STOP was needed.

# FIX-DRAFTS-7: the corrections of CHECK-DRAFT-GENERAL-BATCH-4 applied to the draft

T = `TR\`. My working folder is `LEAN\patterns_codex2\fix_drafts_7\` (new).
- Nothing was written in `patterns`, `patterns_codex`, `gemini` or any `Drafts\` folder; `batch4_claude\` and `check_general_batch_4\` were not touched.
- No `lake build`. One Lean process at a time: each of my runs ended before the next began. No other Lean process was running when I checked, before the first run, the first scratch run and the two final runs (16.6 GB free before the first).
- No specification and no review was edited. No Downloads folder was opened or listed.
- Diffs, run outputs, the statement comparison and the scratch statements are in `T\reviews\FIX-DRAFTS-7_work\`.

## 0. Backups and hashes

| File | sha256 |
|---|---|
| `docs\general-batch-4\codex_draft\GeneralBatch4.lean.before_fix7` | `fe993fd273d1c617d562ad71a5b7d8208860a93622c9d4f891f91965c02779e1` (= the checked draft, as the check's section 0 gives it) |
| `docs\general-batch-4\codex_draft\DRAFT_REPLY.md.before_fix7` | `e70657a793a47eea1f8db6daedb615fb7db3258572a36249db8c9922a9477cc8` (= the reply as the check read it) |
| `GeneralBatch4.lean` (corrected; 2008 lines, 52 declarations) | `436e1c2d774805ce1faf889c3d7b7ed6b5571c7e599eb333ca3ecfe718a107ed` |
| `DRAFT_REPLY.md` (corrected; 2173 lines) | `9ba259d50c8b00faf012e275d9ac36113db6f000da20e61c6e083f9b9b19284c` |

- The T `.lean` file is byte-identical to the compiled copy `fix_drafts_7\GeneralBatch4.lean` (`cmp`).
- The reply's code block is byte-identical to the file: `splice_reply.py` checked it after writing the reply (both sha256 `436e1c2d…07ed`). It also checked that the backup's code block was the backup's file.
- The reply's "Lean output" holds my run of the corrected file first. The first draft's run follows it, labelled, byte-identical to the block in the backup (checked by script).

## 1. The draft: what changed

Full diff: `FIX-DRAFTS-7_work\GeneralBatch4.lean.diff`. Line numbers are those of the corrected file.

| Line | Declaration | Correction | Change |
|---|---|---|---|
| 11 to 44 | header | D15 | The three cards drafted ahead of their freezes are named (c3 after c2; granularity c1 (i) after T1's chart; e1 after T1). The edition line. The kinds of case ("Instance of", "Corollary of", a named test). The GAP paragraph gets OG3's split (N10). |
| 117 to 144 | `clock_change_canonical_batch2` | D1 | **Statement:** K8's, which is batch 2's `InternalModes.clock_change_canonical` as fixed by FIX-DRAFTS-5 (each series clause on its own `HasSum`), word for word. **Proof:** K8's. Docstring: "as fixed by FIX-DRAFTS-5 …, word for word". **Stronger:** the energy clause needs only the energy sum. |
| 143 to 148 | `weightedTotal_phaseMap_instance` | D2 | D2's text added, word for word. |
| 167 to 177, 229 to 235, 236 to 251 | `form_modal_sum`, the c2 note, `modal_energy_sum` | D3 | Each change uses D3's text, word for word: "lower semicontinuous on D (every closed form is; this is closability, weaker than closedness, so the statement covers c2's class and more)"; "a Hilbert basis makes H complete; nothing else about H is used"; the label "DEFINITION to write (c2); each instance's Form UNTRACED"; and "the energy E = (K/2)(‖φ̇‖² + (d/r)²𝔮(φ)) is read as c2's energy field (OG1)". |
| 396 to 408 | `fixed_end_interval_fields` | D4 | D4's parenthesis, word for word. `Spectra.sine_orthogonality` is cited (the proof's), beside `flavour_modes_orthonormal` as the first clause at V = ℝ. The header's "the content that membership in c2's class needs, field by field" becomes D4's reply text (N9). |
| 453 to 459 | `degree_one_least_energy` | D5 | "Corollary of `InternalWaveSpeed.modal_minimum` (general; no number): w = w₁, ω_i = deg_i·w₁, and ω_i = w₁ ⟺ deg_i = 1". |
| 484 to 494, 809 to 823 | the two GAP comments | (section 4, OG3) | Each GAP is still a comment, with no Lean statement and no `sorry`. "What blocks it" is split as OG3 splits it: (a) L² completeness, pure mathematics that does not wait on T1; (b) the energy domain, T1's (N10). |
| 588 to 596 | `circle_profiles_any_phase` | D6 | Cites `Spectra.profile_overlap` at a = b = θ₀ as the V = ℝ cosine clause. |
| 700 to 732 | `circle_form_pairing` (new) | D6 | K9 plus the cosine profiles (N3). |
| 857 to 873 | `granularity_two_form_period` | D7 | (d) reads "the integral of 𝖦_Q over the line, taken in the chart, which is one-to-one off the poles (`lineChart_injective`) and covers the line (e)". |
| 976 to 1016 | `lineChart_injective` (new) | D7 | K4, word for word, with its proof. |
| 1018 to 1062 | `canonical_form_exterior_derivative`, `…_R2` (new) | D8 | **Statement:** K2's (every real normed space F of coordinates, b C² at p only). **Proof:** K2's. The drafted form is kept as `canonical_form_exterior_derivative_R2`, an instance, with D8's class words (N2). |
| 1117 to 1121 | `leafLift` | D8 | Generalized from ℝ × ℝ to every F. At F = ℝ × ℝ it is the first draft's definition (`rfl`, scratch). Docstring: "a chart `u` of unit vectors" (D8, line 985 of the check). |
| 1122 to 1206 | `granularity_two_form_on_leaf`, `…_R2` (new) | D8 | **Statement:** K3's (any coordinates, u C² at p and of unit norm near p, χ C² at p). **Proof:** K3's. The drafted form is kept as `granularity_two_form_on_leaf_R2`, an instance. |
| 1236 to 1245 | `admitted_readings_differ_by_unit` | D9 | D9's two texts, word for word. TRIP-PHASE's labels in both roots were read again: `patterns` (2 Dec 19:21) says AXIOM, `patterns_codex2` (30 Nov 06:38) says UNTRACED. |
| 1255 to 1271 | `return_routes_test` | D10 | **Statement:** K10's (TRIP-PHASE at J = s and 2s, the wave exists, then the two arithmetic clauses). **Proof:** K10's. The docstring labels the last two clauses as arithmetic only (N1). |
| 1403 to 1425 | `uniform_turning_receiver` | D11 (a), (c) | D11 (a)'s class words, word for word: "along every solution defined at every t ∈ ℝ (…)". D11 (c)'s two premises, word for word. A pointer to `uniform_turning_receiver_rates`. **The statement is unchanged.** |
| 1525 to 1582 | `uniform_turning_receiver_rates` (new) | D11 (b) | K7, word for word, with its proof. |
| 1584 to 1601 | `uniform_turning_receiver_readings` | D14 (pointer) | (vi′) points to `joint_reversal_family_iff` and `joint_reversal_fails_in_family`. **The statement is unchanged.** |
| 1686 to 1735 | `eqp4_member` | D12 | Three conjuncts are added, the stronger way: `force_split`'s fifth clause (the share clause, from readings (vi)); `no_centre_force` in the up file's own form (from readings (v) at Xs = ℝ); `signs`' interaction clause (Ω_E odd in z). The docstring is exact: the fourth and fifth clauses, and `signs`' source clauses are EQP4's coefficient's, not drafted (N6). |
| 1737 to 1741 | `two_members_test` | D13 | D13's text, word for word. |
| 1757 to 1761 | `receiver_power_instance` | D11 (b) | D11's sentence, word for word, with K7b's Lean name. **The statement is unchanged.** |
| 1816 to 1874 | `receiver_power_full` (new) | D11 (b) | K7b, with its proof, calling `uniform_turning_receiver_rates`. |
| 1876 to 1935 | `dz_even_iff_odd`, `joint_reversal_family_iff`, `joint_reversal_fails_in_family` (new) | D14 | K5, K5b and K6, before the toy. K6 gets its own proof (N4). |
| 1937 to 1942 | `joint_reversal_toy` | D14 | "It illustrates `joint_reversal_fails_in_family` and `uniform_turning_receiver_readings` (vi′)". |
| end | `#print axioms` | — | Nine lines added, in declaration order. |

**Statements compared** (`fix_drafts_7\sig_diff.py`, every declaration's statement with comments and docstrings dropped; output `FIX-DRAFTS-7_work\sig_diff.txt`):
- 62 declarations before (43 theorems and lemmas, 19 definitions); 71 after; none removed;
- 9 added, all listed above;
- 56 unchanged;
- 6 changed: `clock_change_canonical_batch2`, `canonical_form_exterior_derivative`, `leafLift`, `granularity_two_form_on_leaf`, `return_routes_test`, `eqp4_member`.

## 2. The reply: what changed

Full diff: `FIX-DRAFTS-7_work\DRAFT_REPLY.md.diff`. The prose (lines 1 to 55) was rewritten where the check corrects it or where the file changed, and kept elsewhere.

- **Opening paragraph.**
  - The edition line.
  - 52 declarations.
  - The GAPs, with OG3's split.
  - The named step, now proved (`lineChart_injective`).
  - D15's three cards ahead of their freezes.
  - 3.7's family form and false case.
  - This edition's compile, and where the first draft's run now stands.
- **G8 line (D16).** D16's text, word for word, for the checked draft. Then this edition's nine additions: 22 general theorems, 1 general corollary, 11 substitutions, 2 tests the specifications name, 10 private steps, 5 lemmas on the two members, S = 0, W = 0, T = 1.
- **Table.**
  - c1: D1 ("the statement as fixed by FIX-DRAFTS-5"), the (iv) count (N7), D2's premises.
  - c3: D3.
  - c4: D4's reply text, word for word; D5's "corollary".
  - c6: D6.
  - granularity c1: D7, D8.
  - c2: D9 word for word; D10.
  - e1: D11 (a) to (c), D12, D13, D14.
- **GAPs section.** OG3's split. "Named, not drafted" becomes "The step named, now proved" (D7).
- **3.7 section.** The family form (K5b) and the general false case (K6). The toy now illustrates K6 and (vi′).
- **Findings.**
  - 1: D3's words.
  - 3: K7, K7b.
  - 4: D8 (K2, K3).
  - 6: D12's list. Of the items it names, `no_centre_force`, the share clause and `signs`' interaction clause are now drafted. `signs`' source clauses and `profiles_orthogonal` are listed as not drafted.
- **Notes.**
  - c3: D3's word (section 4).
  - c6: the pairing.
  - Granularity c1: the one-to-one step, and the pointwise class.
  - c2: the admission.
  - e1: what the rate clauses do not use, and K5b.
- **Lean output.** My run, then the first draft's, labelled (section 0).

**Register.** The reply's labels, names, numbers and class words are the file's. A words scan finds no "mass", "weight" (only the library name `weightedTotal`), "count" (only "countable", the index), "process", "parameters", "far away", "pull" (only a local proof name in the first draft's code, unchanged), "fit", "wrong", "refutes", "contradicts", "event horizon" or "light cone".

## 3. Compile

**The draft.**
- Command: `lake -d LEAN\patterns env lean fix_drafts_7/GeneralBatch4.lean`, run from `LEAN\patterns_codex2\`, the check's way. The final run was 00:31:47 to 00:31:57 PST.
- **Exit 0.** No warning, no error, no message other than the axiom lines. The first run's one warning, the deprecated name `ContinuousLinearMap.zero_apply`, was removed by using `zero_apply`.
- 52 axiom lines (`FIX-DRAFTS-7_work\run_final.txt`), all `[propext, Classical.choice, Quot.sound]`. `parse_run.py` joins wrapped lines and checks each one.
- No `sorry`, `admit`, `axiom` or `native_decide` in the file. ("sorry" appears once, in the header's sentence "No `sorry` in the file".)

**Scratch: each changed statement implies its earlier form.**
- File: `fix_drafts_7\GeneralBatch4Scratch.lean`, the corrected file followed by `scratch_tail.lean` (also in the work folder). It ran 00:32:01 to 00:32:12 PST, the same way.
- **Exit 0.** 72 axiom lines, all standard (`scratch_run.txt`).
- **Part A.** The earlier forms are copied word for word from the backup. Each implication takes the new statement as a hypothesis, a proposition in every argument, and does not use the new proof:
  - `clock_change_canonical_batch2_new_implies_old`, and `clock_change_batch2_energy_alone`, which shows the strengthening;
  - `canonical_form_exterior_derivative_new_implies_old`;
  - `granularity_two_form_on_leaf_new_implies_old`, stated with the first draft's `leafLift` copied as `leafLiftOld`, with `leafLift_at_R2_is_old` (`rfl`);
  - `return_routes_test_new_implies_old`;
  - `eqp4_member_new_implies_old`.

  `old_forms_hold` applies all five implications to the proved theorems.
- **Part B.** K2 to K10 are copied word for word from `K_part.lean` (`K2_carried` … `K10_carried`), each proved by one call of the draft's theorem. So the draft carries the checker's statements at their strength. For K3, `leafLiftAt` is the draft's `leafLift` by `rfl`. For K9, the first conjunct of `circle_form_pairing` is used. `receiver_power_full_has_library_type` checks that `receiver_power_full` has exactly the type of `Patterns.Analysis.Receivers.receiver_power` (`type_of%`).

## 4. Deviations and choices (none weakens anything)

- **N1 (D10 and the brief's "labelled as arithmetic only").** I applied D10: K10's statement replaces the arithmetic one. The docstring labels the last two clauses "arithmetic only, true for every s > 0 with no route in them" and says they were the whole of the first draft's statement. Keeping the old statement under an "arithmetic only" label, in place of K10, would be weaker than a statement the check proved (rule 9), so I did not do it. The old form follows from the new one (Part A). If the caller meant something else here, this is the one place to look.
- **N2 (D8, the choice it offers).** I took "replace …, keeping the drafted forms as instances".
  - The general statements take the existing names, which the reply and the specifications' notes cite.
  - The drafted forms are kept as `_R2` instances.
  - `leafLift` is generalized to every coordinate space F, rather than adding a second definition. At ℝ × ℝ it is the old one (`rfl`).
- **N3 (D6, "likewise the cosine profiles").** K9 states the sine profiles only. `circle_form_pairing` adds the cosine profiles as a second conjunct: their turn derivatives −√2 n sin n(θ − θ₀) ⊗ v pair to n²δ⟨v, w⟩, by the second clause of `circle_profiles_any_phase`. K9's docstring cites the first clause for the cosine case, but the first clause carries the sine profiles' derivatives, so my docstring cites the clauses as the proof uses them. The first conjunct is K9 word for word (`K9_carried`).
- **N4 (D14, K6 before the toy).** The check's K6 is proved by calling `joint_reversal_toy`. Placed before the toy, as D14 says, it cannot call it. So it computes ∂_z(z²/2) itself, at λ = 0, and the toy stays not load bearing. K5 is added as `dz_even_iff_odd`, because K5b's proof uses it.
- **N5 (D11, placement).** `uniform_turning_receiver_rates` (K7) follows `uniform_turning_receiver`. `receiver_power_full` (K7b) follows `receiver_power_instance`, because it needs Ω_E's lemmas. `uniform_turning_receiver`'s own proof still computes the rates itself; it was not rewritten to call K7, so one computation stands twice (gate G7, next edition).
- **N6 (D12, the stronger option).** The check offers to add the clauses or to list them as not drafted. I added them:
  - the share clause;
  - `no_centre_force` in the up file's own form (one real X), proved from readings (v) at Xs = ℝ through X ↦ (X, 0);
  - `signs`' interaction clause, proved by a direct computation that Ω_E is odd in z.

  `signs`' source clauses (K ↦ −K) and `profiles_orthogonal` are listed in finding 6 as not drafted.
- **N7 (D1, a miscount).** The docstring and the reply said c1 (iv) is called "twice"; both proofs call it three times (E, J and I). Corrected to "three times". The check does not mention this.
- **N8 (D3, one phrase).** "For every Form's data as c2 lists them" became "as c3 needs them from c2". c2 lists neither the eigenmode field nor the energy (the check's OG1).
- **N9 (D4, the header phrase).** `fixed_end_interval_fields`' header said "the content that membership in c2's class needs, field by field", the same claim as the reply's c4 row. It now carries D4's reply text, so the file and the reply match. These are the two sentences that claimed more than is proved about the GAPs (the check's 1b): the docstring's "each mode an eigenmode of the form" and the reply's "(ii) proves its content field by field". Both are corrected, word for word.
- **N10 (the GAPs, OG3).** The check's section 4 corrects the reply's GAP reason ("AGREE AFTER CORRECTION (OG3)"). The file's two GAP comments and its header made the same claim ("What blocks it: T1's choice of domain"), so they now split it as OG3 does. The GAPs stay GAPs, as comments: no Lean statement, no `sorry`.
- **N11 (`readings`).** The draft's copy is `noncomputable def`; batch 2's is `def`. The body is word for word. This is not in the check and was not changed.
- **N12 (K1).** It is not added. The check uses it for OG1 (c2's freeze), and no D asks for it in the draft.

## 5. Nothing is weaker (rule 9)

- Five statements change and all are stronger; the scratch file proves each implies its earlier form:
  - `clock_change_canonical_batch2` needs fewer sums;
  - `canonical_form_exterior_derivative` and `granularity_two_form_on_leaf` hold on any coordinates and need C² only at the point;
  - `return_routes_test` adds the admission;
  - `eqp4_member` adds three conjuncts.
- `leafLift` is generalized; at ℝ × ℝ it is unchanged.
- The nine added declarations carry the checker's statements at their strength, and `circle_form_pairing` goes past it (Part B).
- No label is lowered. D3 relabels c2's fields from "UNTRACED until Claude freezes c2" to "DEFINITION to write (c2); each instance's Form UNTRACED", as the check directs. D9 corrects a library label to what the built module says (AXIOM). D11 names two premises that were in use (A3.1, AXIOM; λ as an external setting, UNTRACED).
- No result is moved behind an added condition. "Defined at every t ∈ ℝ" names the class the drafted hypotheses already had (D11 (a)); it does not add a hypothesis.

## 6. Premises and laws

- **No premise is added to any theorem's mathematics.** These labels are named, as the check directs:
  - c2's fields: DEFINITION to write (c2), each instance's Form UNTRACED (D3);
  - the energy read as c2's energy field (OG1);
  - `phaseMap` as COLLAPSE-FORM, UNTRACED as a general law, and `weightedTotal` as ATTR-READ, UNTRACED. Neither is used, because the identity holds for every θ and q; no ROLLS-OCCUR premise is used (D2);
  - TRIP-PHASE: AXIOM in the built module; `s = ħ`: AXIOM with AN-1; CAL OBSERVED, as anchor (D9);
  - e1 (iii) read as the amount of energy: A3.1 (AXIOM); the derivation: Hamilton's equations only (IMPORT); λ as an external setting: UNTRACED, made by no document (D11).
- **Law list:** none new. It is the check's: the selected Forms (UNTRACED), DT-5 (UNTRACED, its physical reading only), canonical evolution (IMPORT), the family's form (UNTRACED), the standing-wave axiom (AXIOM) and A3.1 (AXIOM).
- **Unreviewed laws and imports the corrected draft rests on:** canonical evolution (IMPORT); the Forms and the family's form (UNTRACED); DT-5 (UNTRACED, reading only).
- **General relativity:** no premise of it is used. As the check says, e1 (iii) bears on the premise that an external field holds the interaction energy (GR6, IMPORT, comparison side). The draft compares nothing, as the task says. The first paper appears nowhere. No measured number enters; every value is exact.

## 7. For the project manager (not changed here)

- **Copies.** `batch4_claude\GeneralBatch4.lean` (the drafter's working copy) still holds the first draft; it was not touched.
- **The compile root.** The corrected draft still needs `lake -d LEAN\patterns env lean`.
- **For Codex, the next edition:**
  - rewrite `uniform_turning_receiver`'s rate part to call `uniform_turning_receiver_rates` (N5);
  - e1 on an interval of time (SC3);
  - OG3 (a), the L² completeness of the interval and circle modes ⊗ a basis of V;
  - the c6 (v) vector case for C¹ data.
- **SPEC findings, not mine to apply:** OG1 to OG7, GN1 to GN3, SC1 to SC6. The task file calls c3, granularity c1 (i) and e1 frozen; they are not (the check's section 0; D15 now names them in the draft and the reply).
- **Library sync item:** the TripsWholeTurn labels still differ between roots. `patterns` says AXIOM; `patterns_codex2` says UNTRACED.
- **Files:**
  - `LEAN\patterns_codex2\fix_drafts_7\` holds:
    - `GeneralBatch4.lean`, the compiled copy, and `DRAFT_REPLY.md`, the built reply (both equal to T's);
    - `GeneralBatch4Scratch.lean` and `scratch_tail.lean`;
    - `run1.txt` (the first run, with the deprecation warning), `run2.txt`, `run_final.txt` and `scratch_run.txt`;
    - `parse_run.py`, `sig_diff.py`, `splice_lines.py`, `splice_reply.py` and `add_prints.py`;
    - `reply_prose.md` and `block_leaf.lean.txt`, the inputs of the splices.
  - `T\reviews\FIX-DRAFTS-7_work\` holds the two diffs, `run_final.txt`, `scratch_run.txt`, `scratch_tail.lean` and `sig_diff.txt`.
