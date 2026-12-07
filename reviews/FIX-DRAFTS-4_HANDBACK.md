**State, Sat 5 Dec 2026, 23:02 PST (by `date`): DONE.** FIX-DRAFTS-4. Read first: `docs\attr-magnetism\reviews\CHECK-DRAFT-ATTR-MAGNETISM.md` (whole), `docs\general-batch-1\reviews\CHECK-DRAFT-GENERAL-BATCH-1.md` (whole), the two drafts and the two replies (whole), the model hand-back `reviews\FIX-DRAFTS-2_HANDBACK.md`, `docs\attr-magnetism\SPEC.md` (Parts F and T, for 2.5, 2.9 and 3.3), `docs\attr-antiparticle\SPEC.md` at G4, `project\WORDS.md`. **Both drafts compile, exit 0.** Magnetism: 29 theorems, 26 on `propext`, `Classical.choice`, `Quot.sound` only; `m1_spatial_stokes` and `vector_reading_is_spin_multiple` (the two named GAPs, both true) and `twelve_real_coefficients_one_scale` (which inherits the second) also on `sorryAx`; two `sorry`, as before. First batch: 40 theorems (the 39 and the bridge KB1), every one on the three standard axioms, no `sorry`, no warning. **Nothing is weaker.** Two magnetism statements are stronger (D10). **D5: G4's label was "HINT" and is now the SPEC's "a central principle", quoted word for word.** No STOP was needed.

# FIX-DRAFTS-4: the corrections of CHECK-DRAFT-ATTR-MAGNETISM and CHECK-DRAFT-GENERAL-BATCH-1 applied to the two drafts

T = `TR\`. My working folder is `LEAN\patterns_codex2\fix_drafts_4\` (new).
- Nothing was written in `patterns`, `patterns_codex`, `gemini` or any `Drafts\` folder.
- No `lake build`. One Lean process of mine at a time. Another `lake`/`lean` pair was running at 22:52 (13.2 GB free); none was running before my later runs (13.5 GB and 14.6 GB free).
- No specification and no review was edited. No Downloads folder was opened or listed.
- Diffs and run outputs are in `T\reviews\FIX-DRAFTS-4_work\`.

## 0. Backups (made beside each file before any change; sha256 equal to the checked files)

| Backup | sha256 |
|---|---|
| `docs\attr-magnetism\codex_draft\AttrMagnetism.lean.before_fix4` | `00c5a909…aff5` (= the checked draft) |
| `docs\attr-magnetism\codex_draft\CODEX_REPLY.md.before_fix4` | `2dc630e9…92e0` |
| `docs\general-batch-1\codex_draft\GeneralBatch1.lean.before_fix4` | `11cd7b68…87e3` (= the checked draft) |
| `docs\general-batch-1\codex_draft\CODEX_REPLY.md.before_fix4` | `a3c9f947…5b7b` |

After the corrections:

| File | sha256 | Size |
|---|---|---|
| `AttrMagnetism.lean` | `0a5304bf…3e12` | 1070 lines, 29 theorems |
| magnetism `CODEX_REPLY.md` | `dd39085a…4ce9` | |
| `GeneralBatch1.lean` | `17d9be02…c6` | 847 lines, 40 theorems |
| batch `CODEX_REPLY.md` | `c69cdab4…ec69c` | |

Each T `.lean` file is byte-identical to the copy that was compiled (`cmp`). Each reply's code block is byte-identical to its file (checked by script after the last edit). Each reply's "Lean output" holds my run of the corrected file first. Codex's run on the first draft follows it, labelled as such, and is byte-identical to the block in the backup.

## 1. The magnetism draft (`docs\attr-magnetism\codex_draft\AttrMagnetism.lean`)

Full diff: `FIX-DRAFTS-4_work\AttrMagnetism.lean.diff`. Line numbers are those of the corrected file.

| Line | Declaration | Correction | Change |
|---|---|---|---|
| 17 to 34 | header | D1, D7 | "IMPORT centre variation as force is the Euler–Lagrange action prescription (§3.3), for review." replaced by D1's text: the standing words (F1, COL-24), the pair-energy gradient (IMPORT), and the laboratory's single-clock domain (`same_clock_iff_fdr_integral_zero`, a2). "Five general cards have six applications below. The only numerical toy is the requested two-line M5 test." replaced by D7's G8 line, word for word. |
| 104 to 112 | `path_comparison_centre_force` | D1 (D8's line-98 item is inside it) | the docstring is D1's text, word for word: the pair-energy gradient (IMPORT), the single-clock domain, and the n-coordinate form Σ_j V_j(∂_i a_j − ∂_j a_i) |
| 193 to 196 | `calibrated_momentum_rate` | D2 | D2's text, word for word (`hq` DEFINITION, DEF Q-1; E and B DEFINITION, SPEC 3.1; γ any function of time) |
| 292 to 294 | STOP after `path_angle_loop` | D9 | D9's text, word for word |
| 301 | `M1EdgeRelation` | D8 | "Reparametrizations that keep an oriented boundary chain." |
| 338 to 347 | `m1_spatial_stokes`, GAP comment | D3 | D3's text (one word changed: see M3 below). **The GAP and its statement are unchanged:** the check confirmed the statement is true and is exactly the missing theorem. |
| 378, 434, 897 | `VectorReadingCovariant`, `vector_reading_is_spin_multiple`, `twelve_real_coefficients_one_scale` | D8 | "M1, A1–A4" / "M1 and A1–A4" → "the spin construction's M1 (a turn lifts to the multiplet, OPL-0177) and A1–A4" (line 897: see M2) |
| 444 to 455 | `vector_reading_is_spin_multiple`, GAP comment | D4 | D4's text is placed before the existing text. It names the missing first step: the representation must be shown differentiable along its axis turns (a continuous one-parameter subgroup of U(n+1) is t ↦ exp(tA)). **The GAP stays:** its statement is true. |
| 749 | `sampled_readout_general` | D8 | "MG-P9" → "P9" |
| 765 | `sampled_readout_general`, statement | D10 | onto clause `0 < α →` → `α ≠ 0 →` (stronger; the proof is unchanged) |
| 831 to 834 | `susceptibility_identity`, statement | D10 | the unused `_hnorm` dropped (stronger); "`hE`, `hp`, `hnorm`" → "`hE`, `hp`"; the call in `susceptibility_signs` loses its `(fun _ => hn)` |
| 919 to 923 | `sampled_readout_two_line` | D5 | D5's TOY CALCULATION text, word for word |
| 938, 967 | `sampled_pair_moments`, `susceptibility_signs` | D6 | D6's two texts, word for word, in place of "Instance of …" |
| 990 to 1037 | Appendix D | D11, D3, D4 | Each gap gets the four items of Iron Man point 6: the exact gap, why it matters, its current status and what closes it. M1 matters for M1's surface-integral form of the loop clause. M4 matters for M4's moment along the spin, which 2.5 and 2.9 rest on (checked against the SPEC). What closes M1 is D3's text; what closes M4 is D4's text. The old M4 ladder sentence is kept after D4's text. The n-coordinate sketch of M8 is added. |

**The checker's K1 to K3 are not added** (they are statements about the specification). D9's STOP cites "K1 of the check", which is CHECK-DRAFT-ATTR-MAGNETISM's K1.

**The reply** (full diff: `FIX-DRAFTS-4_work\AttrMagnetism_CODEX_REPLY.md.diff`):
- **Paragraph 1.** The link to Codex's file is kept and named as the first draft. The paragraph says the edition carries D1 to D11, names the two stronger statements, and says where the compile is.
- **Paragraph 2.**
  - D3: the Stokes gap, and what Mathlib has and lacks.
  - D4: first, the differentiability along the axis turns.
  - Both gaps are marked true.
  - D7's G8 line is added, word for word.
- **Register.** The rows now match the file:
  - D1 in `path_comparison_centre_force`;
  - D2 in `calibrated_momentum_rate`;
  - D3 in `m1_spatial_stokes`, marked "**GAP** (true)";
  - D4 and D8 in `vector_reading_is_spin_multiple`;
  - D10 (α ≠ 0) in `sampled_readout_general`;
  - D5 in `sampled_readout_two_line`;
  - D6 in `sampled_pair_moments`;
  - D6 and D10 in the M7 row.
- **STOP paragraph:** D9's words.
- **Notes.**
  - M4: D4's text placed before the existing text, as D4 asks.
  - M1: the marked gap is called true.
  - M8: the n-coordinate sketch.
- **"Lean output" and "Complete file":** as in section 0.

**Compile (magnetism), the check's way.**
- Command: `lake env lean fix_drafts_4/AttrMagnetism.lean`, run from `LEAN\patterns_codex2\`. It ran first at 22:52:57 to 22:53:11 PST. The word change (M3) changed the file, so it ran again at 23:00:24 to 23:00:37 PST. The second run is the one recorded.
- **Exit 0.** Two warnings, "declaration uses `sorry`", at lines 329 (`m1_spatial_stokes`) and 438 (`vector_reading_is_spin_multiple`).
- 29 axiom lines (`FIX-DRAFTS-4_work\attr_magnetism_run.txt`): 26 are `[propext, Classical.choice, Quot.sound]`. Three are `[propext, sorryAx, Classical.choice, Quot.sound]`: `m1_spatial_stokes`, `vector_reading_is_spin_multiple` and `twelve_real_coefficients_one_scale`.
- There are still two tactic `sorry`, one at each GAP; no new `sorry`.

**Deviations and choices (none weakens anything):**
- **M1.** In the header, D1's "Reading this Euler–Lagrange term" reads "Reading the Euler–Lagrange term", because the header has no "this" to point to.
- **M2 (D8).** D8 names lines 352 and 407. The same collision of the two M1s is at line 897 (`twelve_real_coefficients_one_scale`), so the same replacement is made there. "spin M1" at lines 26 and 510 already names the spin construction and stays.
- **M3 ("flux", D3 and D11).** `project\tools\check_words.py` flags "flux" ("flux, as ours" in WORDS.md). Chris also said, on 28 Nov 2026, that flux does not exist in our framework. So in D3's text I wrote "Stokes with the surface-integral term" for "Stokes with the flux term", in the GAP comment, in Appendix D and in the reply. In Appendix D, "M1's flux form of the loop clause" became "M1's surface-integral form". The mathematics is unchanged: the term is ∫∫(∇ × a)·dS. The Lean name `m1PatchFlux` (Codex's) stays as code; renaming it is for the Lean writer. After this, the words check finds in both magnetism files only the two hits that were there before: "chain rule" and "counts", the number of outcomes, which the check allowed.
- **M4.** The M4 GAP comment begins "GAP (true; pure mathematics):", like D3's. This follows the check's section 2: GAP 2, "TRUE"; "Pure mathematics, for Codex."
- **M5 (D6).** In `sampled_pair_moments` the old start, "Instance of `sampled_readout_general`. §3.6.", is replaced whole, so that "§3.6." does not appear twice.
- **M6 (D10).** The check marks D10 "Optional strengthenings (G6, never weaker)". The brief says every draft correction, so both are applied. Both statements are stronger, and their proofs needed no change beyond the dropped argument.
- **M7 (D11).** The exact-gap and current-status items are in my words, taken from the check's section 2. Two of my words were changed so that the words check passes: "integer-weighted" became "with integer multiplicities", and "fluxes" became "surface integrals".

## 2. The first batch draft (`docs\general-batch-1\codex_draft\GeneralBatch1.lean`)

Full diff: `FIX-DRAFTS-4_work\GeneralBatch1.lean.diff`. Line numbers are those of the corrected file. The 13 AGREE AFTER CORRECTION items (#1, 2, 3, 6, 11, 12, 13, 17, 19, 21, 23, 30, 39) are all applied.

| Line | Declaration (check #) | Correction | Change |
|---|---|---|---|
| 27 to 31 | `fixed_action_every_circulation` (#1) | D3 | D3's sentence added, word for word |
| 38, 51 | `different_turns`, `lattice` (#2, #3) | D1 | "Instance of `fixed_action_every_circulation`. C-U1(a)/(b)," → D1's sentences, word for word; the "DERIVED …" sentence after them is kept |
| 102 to 106 | `closed_height` (#6) | D2 | D2's text, word for word. **`closed_height` now says that one of its assumed closings, `ordinary` (the common phase, TURN-Q), is not yet understood.** The other, `signed`, is the standing-wave axiom on TRIP-DOMAIN, also not yet understood. |
| 125 to 132 | `registered_angle_not_charge` (#7, AGREE) | D4 | D4's two sentences added |
| 199 to 200 | `continued_readings_general` (#11) | D5 | see "D5" below |
| 6, 235 to 249, 333 to 343, 819 | C2 (#12), `pair_absence_test` | D6 | see "D6" below |
| 253 to 260 | `modal_room_general` (#13) | D7, D10 | D7's text added; "ellipse parameter B" → "ellipse amplitude B" |
| 345 to 348, 434 to 437, 781 to 787 | `roster_room` (#17), `total_fixes_no_component` (#21), `roster_parity` (#39) | D8 | **The roster rows are UNTRACED, as `bsm-pattern` a5 has them**, in D8's text. At 781 D8's added sentence is included (C-1 OBSERVED, `classified_residual` IMPORT, held at 3.2). The comma before "conditional on" became a full stop. |
| 388 to 390 | `sole_part` (#19) | D12 | D12's sentence added |
| 448 to 450, 456 to 457 | `signedChoices`, `signed_choice_range` (#23) | D9 | **OPL-0107 (UNTRACED, with BN-E15 IMPORT) and SA-8's thirds (charges OBSERVED, contents IMPORT) are named**, in D9's two texts, word for word. "signed-count" is gone. |
| 501, 527 | `share_centre_eq_whole_centre`, `two_bump_centre` | D10 | "mass" → "total" |
| 583 to 584 | `real_overlap` (#30) | D1 | D1's sentence; the "DERIVED real overlap …" sentence is kept |
| 606 to 609 | `equation_part_forces_no_speed` | D13 | D13's sentence added |

**D5 (rule 9: the label was weaker than the source).**
- **Was:** "G4 (HINT, msg_903, msg_941) motivates the substitution." The reply's row read "G4's motivating words are **HINT**, msg_903 and msg_941."
- **Is now** (file and reply): `G4 ("a central principle; HINT msg_903, msg_941 behind it", SPEC 3.3; PR6 G4) motivates the substitution.`
- **Source.** The quotation is `attr-antiparticle` SPEC 3.3, word for word. The brief asks for the specification's words exactly.
- **Difference from the check.** The check's D5 text, "G4 (a central principle, PR6 G4; the author's msg_903 and msg_941, HINT, behind it)", has the same label in other words. From it I kept only the pointer "PR6 G4", which is also in the SPEC's line of sources.
- **What this does.** The first draft had watered the label down, and this restores it. Nothing is weakened now. G4 is not a hypothesis of any theorem: it is in the docstring only.

**D6 (#12): one statement change, not weaker.**
- C2 (`kept_totals_allow_absence`) and its test are now stated on the SPEC's `CollapseFromObservation.TotalsKept.weightedTotal`. The draft adds `import CollapseFromObservation.TotalsKept`.
- The local `abbrev Anti.weightedTotal` is dropped, because it shadowed the library's name.
- KB1 is kept as the one-line bridge `Anti.weightedTotal_eq_wtotal`: `TotalsKept.weightedTotal q b = CollapseAxiom.wtotal q b := rfl`. This adds one theorem and its `#print axioms` line, which makes 40 theorems.
- `pair_absence_test` is now KB3's statement: the library's `signed_total_allows_pair_absence`, with `![0, 0]`. Its proof is KB3's. The check verified with `type_of%` that this statement is the library's.
- The proposition is the same, because the two definitions are one by `rfl`.

**Compile (first batch).**
- `TotalsKept` is built only in the `patterns` root, as the check said ("D4 and D6 need a root where both are built"). So the file was compiled the way the check compiled its KB1 to KB3 bridge: `lake -d LEAN\patterns env lean fix_drafts_4/GeneralBatch1.lean`, run from `LEAN\patterns_codex2\`, 22:57:46 to 22:57:54 PST.
- **Exit 0, no warning.** 40 axiom lines, every one `[propext, Classical.choice, Quot.sound]` (`FIX-DRAFTS-4_work\general_batch_1_run.txt`). No `sorry`.
- Before the run I compared the sources of the file's 45 local modules (transitive) in the two roots (`fix_drafts_4\compare_roots.py`). 42 are the same. Three differ in docstring labels only: `TripsCycles`, `TripsColour` and `TripsWholeTurn`. Where `patterns_codex2` says "AXIOM (the standing-wave axiom, msg_1047)", `patterns` says "UNTRACED". No Lean code differs.

**The reply** (full diff: `FIX-DRAFTS-4_work\GeneralBatch1_CODEX_REPLY.md.diff`):
- **Paragraph 1.** The paragraph names:
  - the corrections applied;
  - the 40 theorems and the bridge;
  - D6 and where the file compiles;
  - "no statement is weaker";
  - the check's G8 tally (section 11: "the next edition carries this one"): 18 G, 1 R, 10 I, 8 W, 2 C, S = T = 0, and the bridge.

  The link to Codex's file is kept and named as the first draft.
- **Table rows** carry the file's new labels:
  - UEC C-U1: D3, D1, D2 (the same words as the docstring, as D2 asks);
  - UEC C-U2: D4;
  - ANTI C1: D5;
  - ANTI C2: D6;
  - ANTI C3: D7, D8;
  - BSM c1: D12, D8;
  - BSM c2: D9;
  - WWW c1: D10;
  - WWW c2: D1;
  - UNITS: D13;
  - BARYON C2: D8.
- **Notes.** ANTI C2 is updated for D6. In WWW c1, "mass" → "total".
- **"Lean output"** (moved to its usual place after the file) and **"Complete file":** as in section 0.

**Deviations and choices:**
- **B1.** D4, D10 and D13 are not among the 13 items, but they are corrections to the draft in the check's 13a. They are applied because they are labels and words and weaken nothing. D10 removes "mass", which is on the words list.
- **B2 (D11, not applied).** D11 is marked "At the merge (for the Lean writer)" and gives no new names. #21's "D11 name" (the draft's same-named copies are not kept at the merge), the rename of the draft's `allocation_freedom` if it is kept, and a new name for `Patterns.Finite.residual` all wait for the merge. No name was invented here.
- **B3 (D1 and D8).** Where the check's old text included a "DERIVED …" sentence that its new text does not repeat (lines 38, 51, 583), I kept the DERIVED sentence after the new one, so no label is lost. At line 434 D8 replaces "DERIVED for the five integer components of the roster." word for word. "Instance of `sum_fixes_no_part`" still says that the statement is DERIVED.
- **B4.** The words check gives 0 hits in the file and in the reply. Before the corrections it gave 2 ("signed-count").

## 3. Nothing is weaker (rule 9)

- **Magnetism.** Only two statements change, `susceptibility_identity` (one hypothesis fewer) and `sampled_readout_general` (α ≠ 0 in place of 0 < α), and both are stronger.
  - Both GAPs stay with their statements unchanged. The check confirmed both statements are true, and the Stokes one is exactly the missing theorem.
  - Every other change is in a docstring, a comment, the STOP line or Appendix D.
  - No label is lowered. The force reading now names more of what it rests on: the pair-energy gradient (IMPORT) and the single-clock domain, which is a hypothesis that carries physics.
- **First batch.**
  - D6 restates C2 and its test on a definition that is the same by `rfl`, and adds the bridge.
  - Every other change is a docstring.
  - D5 corrects a label that was weaker than its source.
  - D8 corrects the roster label, which had been stronger than the files hold it (IMPORT → UNTRACED until traced, as the check directs). This is a correction of the label, not a weakening of a result.
  - D2 says that a closing is not yet understood, as the SPEC already says.

## 4. Premises and laws

- **No premise is added.** These labels changed, as the checks direct:
  - the force reading's IMPORT now names its pair-energy gradient (IMPORT) and the laboratory's single-clock domain;
  - q = κJ and E, B are DEFINITION;
  - `closed_height`'s two closings are named, with "not yet understood";
  - G4 is a central principle (HINT behind it);
  - the roster rows are UNTRACED until traced, with IMPORT values;
  - OPL-0107 is UNTRACED and SA-8's thirds are named;
  - AS-P11 with equation (1) is UNTRACED against the constituent reading (IMPORT, comparison only);
  - PRODUCT-EXT is IMPORT, relabelled SA-5 with SA-6 by a1.
- **Law list:** none new.
- No premise of general relativity is used. The first paper appears nowhere. No measured number enters.

## 5. For the project manager (not changed here)

- **Codex's copies.** `patterns_codex\Drafts\AttrMagnetism.lean` and `patterns_codex2\Drafts\GeneralBatch1.lean` still hold the first drafts; they were not touched.
- **Compile root for the first batch.** The corrected batch draft now needs `lake -d LEAN\patterns env lean` (or a `patterns_codex2` with `TotalsKept` built).
- **Library labels differ between the roots.** `TripsCycles`, `TripsColour` and `TripsWholeTurn` carry different docstring labels in the two roots: `patterns` "UNTRACED", `patterns_codex2` "AXIOM (the standing-wave axiom)". This is a library sync item.
- **Specification findings, not mine to apply:** magnetism S1 to S6; first batch S1 to S10. S4 and S6 are for the alignment pass.
- **For the Lean writer:**
  - batch D11 (the merge);
  - the name `m1PatchFlux` ("flux": M3);
  - magnetism P1 (cite M5's general statements from a general electric module).
- **Not flagged by the check and left as they are:**
  - "geometric" in `m1_spatial_stokes`'s docstring ("geometric domain", "oriented geometric boundary") and in the reply's row ("prescribed geometric boundary");
  - that docstring's "DERIVED target of Stokes", which is on a statement whose proof is a GAP.
- **For Codex (pure mathematics):** GAP 1 (Stokes with the surface-integral term, D3) and GAP 2 (the differentiability, then the ladder or Schur route, D4).
- **Files:**
  - `LEAN\patterns_codex2\fix_drafts_4\`: `AttrMagnetism.lean`, `GeneralBatch1.lean` (the compiled copies), the two run outputs, `splice_reply.py`, `compare_roots.py` and the two output-section templates.
  - `T\reviews\FIX-DRAFTS-4_work\`: four diffs and two run outputs.
