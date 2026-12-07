**State, Sun 6 Dec 2026, 00:12 PST (by `date`): DONE.** FIX-DRAFTS-6.

Read first:
- `docs\general-batch-3\reviews\CHECK-DRAFT-GENERAL-BATCH-3.md` (whole);
- the draft and the reply (whole);
- the model hand-back `reviews\FIX-DRAFTS-5_HANDBACK.md`;
- the checker's `k_block.lean` (K1 to K4b, read only);
- `docs\attr-handedness\SPEC.md` at C9 (its In, Out and Code).

**The draft compiles.** Exit 0. 113 theorems and lemmas: 112 on `propext`, `Classical.choice`, `Quot.sound` only; one, the named GAP `wu_abstract_multiplet`, on those and `sorryAx`. The only other line of output is that GAP's `declaration uses 'sorry'` warning. No theorem uses the GAP.

**Nothing is weaker.** One statement changed only in a binder's name (`hP6det`, D3's label), and six declarations were added. The scratch file proves that each changed or added statement implies its earlier form. No STOP was needed.

**The one thing to know first:** the file now holds a `sorry`, by the brief's design. C9's unformalized step (D8) is a true statement Mathlib lacks, so it is now a named GAP instead of a sentence in a docstring (section 4, N2).

# FIX-DRAFTS-6: the corrections of CHECK-DRAFT-GENERAL-BATCH-3 applied to the draft

T = `TR\`. My working folder is `LEAN\patterns_codex2\fix_drafts_6\` (new).
- Nothing was written in `patterns`, `patterns_codex`, `gemini` or any `Drafts\` folder.
- No `lake build`. One Lean process of mine at a time. Another agent's `lean.exe` was running before my first run; 15.8 GB was free.
- No specification and no review was edited. No Downloads folder was opened or listed.
- The diffs, run outputs, scratch statements, GAP test and scripts are in `T\reviews\FIX-DRAFTS-6_work\`.

## 0. Backups and hashes

| File | sha256 |
|---|---|
| `docs\general-batch-3\codex_draft\GeneralBatch3.lean.before_fix6` | `59e1055c3f46e6a05983edce82ec977f30d8cdf8e525d2a0c98676f46b715345` (the checked draft, as the check's section 0 gives it) |
| `docs\general-batch-3\codex_draft\DRAFT_REPLY.md.before_fix6` | `613d1271a7526920ae6c5f118e4ca772b83b6fafd0c436e06bc9e5b0309e138e` (the reply as the check read it) |
| `GeneralBatch3.lean` (corrected; 2,774 lines, 113 theorems and lemmas) | `aaaa95e0072687d5dd6fcbb503336aa870ee83da2cc804b122c7694abb0b596c` |
| `DRAFT_REPLY.md` (corrected) | `97cd5b9101a30f773fe2d1192be68dda852edb36ba9daa45c3aa555f3a153228` |

- The T `.lean` file is byte-identical to the compiled copy `fix_drafts_6\GeneralBatch3.lean` (`cmp`).
- **The reply's code block is byte-identical to the file.** `splice_reply.py` checked this after it wrote the reply: both sha256 `aaaa95e0…b596c`. See N1: the reply had no such block before.
- The reply's output section holds my run of the corrected file first. The drafter's run on the first draft follows it, labelled as such, and is byte-identical to the block in the backup (checked by script).
- Both files keep their CRLF line endings throughout (checked).

## 1. The draft: what changed

Full diff: `FIX-DRAFTS-6_work\GeneralBatch3.lean.diff`. Line numbers are those of the corrected file.

| Line | Declaration | Correction | Change |
|---|---|---|---|
| 12 to 31 | header | D10, own | D10's "and INERTIA c3 (written only if a1 finds no substitution)" (N7). One line naming this edition. "No GAP" becomes "One named GAP … which no theorem uses". One sentence on the EQP4 test being checked directly. |
| 440 to 444 | `one_phase_on_any_clock` | D11 | D11's class in words, word for word. |
| 646 to 671 | `two_boost_actions` | D3 | D3's two sentences, word for word. **The hypothesis `det P = 1` is named `hP6det`**, so the label stands at the hypothesis (N8). |
| 956 to 963 | `boosted_shares` | D1 | D1's class "with a unit eigenvector of each sign (every `N = p̂·σ` has both, C1)" and its parenthetical on clause (i), word for word (N3). A pointer to `boosted_norm_eigen`. |
| 1045 to 1051 | `boosted_norm_false_at_zero` | D2 | D2's sentence, word for word, and the names of K1c and K1b in this file. |
| 1062 to 1122 | **new:** `eigen_exp`, `boosted_norm_eigen`, `boosted_norm_first_form_iff_unit` | C5 (i), D1, D2 | The checker's K1, K1b, K1c. **Statements word for word.** The proofs are the checker's, except that they call this file's names, and K1's proof uses Mathlib's current `mul_apply_eq_comp` and `smul_apply` (N9). `boosted_norm_eigen` is **C5 (i) at its whole class**: every bounded `N`, every real λ, every vector of the eigenspace. A strengthening. |
| 1150 to 1152 | `mirror_form_general` | D10 | "two-sign weight" → "two-sign function" |
| 1250 to 1269 | `wu_from_polarization` | D8 | D8's class in words, word for word. D8's EMPTY DERIVATION text, word for word, in place of the drafter's sentence "standard mathematics, used and not formalized here" (N5). A pointer to the GAP. |
| 1321 to 1364 | **new:** `wu_abstract_multiplet` | C9, D8 | **Named GAP**, `sorry`. HAND C9 on the abstract J multiplet: the card's In and Out, in the card's Code's form (N2). |
| 1511 to 1530 | `separable_motion_keeps_each_circulation` | D12, D5 | D12's text and D5's sentence, word for word. |
| 1888 to 1892 | `oscillator_and_lambdaJ_instance` | D6 | D6's text, word for word and contiguous, with the names in this file. The old "; each keeps its canonical `J_n`" becomes a sentence of its own (N13). |
| 1911 to 1947 | **new:** `Modes.eqp4_rate_zero`, `Modes.eqp4_circulation_kept` | D6, c1's EQP4 test | The checker's K4, K4b. **Statements word for word**, the card's own form. K4's proof uses Mathlib's current `add_apply` (N9); K4b's calls this file's name. |
| 2157 to 2179 | `partner_and_exchange_table` | D7 | D7's text, word for word. The premise paragraph is reordered so that "each UNTRACED" does not cover the clauses D7 relabels (N4). |
| 2623 to 2634 | `circle_profiles_any_phase` | D13 | D13's sentence, word for word. |
| end | `#print axioms` | own | Six lines for the new declarations. |

**Statements compared** (`sig_diff.py`; every declaration's statement with comments and docstrings dropped; output `sig_diff_output.txt`):
- 159 declarations before, 165 after;
- 158 statements unchanged;
- one changed, `two_boost_actions`: only the binder `hP6det`, which makes the statement alpha-equivalent to the old one;
- six added, as above.

## 2. The reply: what changed

Full diff: `FIX-DRAFTS-6_work\DRAFT_REPLY.md.diff`.

- **The head.**
  - An edition paragraph: "carries the corrections of CHECK-DRAFT-GENERAL-BATCH-3 (D1 to D13), in the checker's words", the one binder, and the six additions with the GAP.
  - The backups.
  - The file's new lines, count and SHA-256.
  - One added sentence on how this edition was compiled, and with what output. The drafter's sentences are kept.
- **Section 1.**
  - "GAP: one, named".
  - D2's sentence, word for word, after "gives 0", with the names in the file.
  - Item 1: D7's text, word for word; the claim "Neither the message nor the Lean roots define Z_C … not in this message" is gone.
  - Item 2: D8's EMPTY DERIVATION text, word for word, and a paragraph on the GAP: its statement, its numerical test, and the two routes that close it.
  - Item 3: D4's text, word for word, citing the checker's K2 by name and path (N10). The drafter's duplicate opening sentence is removed (N12).
  - D10's "diagonal entries".
  - One strengthening added: C5 (i) at its whole class.
- **Section 2, the register.**
  - C2: D11's class.
  - C3: D3's text, and `hP6det`.
  - C5: D1's class.
  - New rows: `boosted_norm_eigen`, `boosted_norm_first_form_iff_unit`, and `wu_abstract_multiplet` (GAP).
  - C9: D8's text.
  - c1: D5's text.
  - c6: D7's labels.
  - c1's tests: D6, and a new row for the EQP4 test.
  - INERTIA c2: D13's sentence.
  - `eigen_exp` among C5's lemmas.
  - The law list: C3's `det P = 1` under AS-L.
- **G8: D9's text, word for word: W = 6, each named:** `wu_five`, `neutral_meson_paths`, `neutral_meson_rates`, `two_mode_circulation_instance`, `fourier_n3_pair`, `closed_product_unit_test`, "each waiting for the author's yes by name before it enters a document, HAND d4, MIX d2". Then:
  - a line on what this edition adds: I = 16 (N6), GAP = 1;
  - **"The six worked examples (W) are fine in a draft. None of them goes into a published page without the author's yes by name."**
- **Section 3.**
  - C5 (i)'s note says the form holds for every bounded N.
  - C9's note names the GAP.
  - D10: "at rest" → "with zero velocity".
- **Section 4.** D10: "diagonal entries".
- **Section 5.** My run first, then the drafter's run, labelled.
- **Section 6 (new): "Complete file"**, the file byte for byte (N1).

**The register matches the file** (`register_check.py`, output `register_check_output.txt`):
- all 113 theorems and lemmas are named in sections 1 to 4;
- no name in the register is missing from the file (the one hit is a path fragment);
- `wu_abstract_multiplet` is the only declaration proved by `sorry`.

## 3. Compile

**The draft.**
- Command: `lake env lean fix_drafts_6/GeneralBatch3.lean`, run from `LEAN\patterns_codex2\`, the check's way. It ran Sun 6 Dec 2026, 00:07:36 to 00:08:01 PST.
- **Exit 0.**
- 113 axiom lines (`run_output.txt`; `parse_run.py` joins wrapped lines and counts):
  - 112 are `[propext, Classical.choice, Quot.sound]`;
  - one is `'GeneralBatch3.wu_abstract_multiplet' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]`.
- One warning, ``fix_drafts_6/GeneralBatch3.lean:1342:8: warning: declaration uses `sorry` ``. Nothing else: no deprecation warning (N9) and no error.
- No `axiom`, `admit`, `native_decide`, `implemented_by` or `set_option` in the file. The one `sorry` is at line 1364, the GAP's.

**Scratch: each changed statement implies its earlier form.**
- File: `fix_drafts_6\GeneralBatch3Scratch.lean`, the corrected file plus `scratch_tail.lean`, also in the work folder. It ran 00:08:01 to 00:08:27 PST, the same way.
- **Exit 0.** 120 axiom lines: 119 standard, and the GAP as above (`scratch_run.txt`).
- The earlier forms are copied word for word from the backup. `check_old_forms.py` finds all four in the scratch, whitespace collapsed.
- Each implication takes the new statement as a hypothesis, pointwise, and does not use the new proof:
  - `two_boost_actions_new_implies_old`: `fun h => h`;
  - `boosted_norm_eigen_implies_boost_norm`, and `boosted_norm_eigen_implies_shares_i`, for `boosted_shares`' clause (i);
  - `first_form_iff_unit_implies_false_at_zero`: K1c gives the false case `boosted_norm_false_at_zero`;
  - `Modes.eqp4_new_implies_old_instance`: c1's EQP4 test in the card's form gives the earlier instance `oscillator_and_lambdaJ_instance` for both its modes. The free mode is λ = 0; the λ(t)J mode is μ = 0, where the energy term vanishes.
- `old_forms_hold` applies the implications to the proved theorems.
- `c5i_beyond_involutions` shows the strengthening at `N = 3·1`, λ = 3.
- The linter gives 13 "not explicitly referenced" warnings in the scratch. Most are the strengthening made visible: the new forms never use `hN` (`N² = 1`), `hl` (`λ = ±1`, or λ being C¹) or `hs` (`s = ±1`). The rest are binder names inside the hypotheses (`hEig`, `hw`).
- **The GAP has no earlier form.** It is a new statement, and nothing in the first draft stated it.

**The GAP's statement, tested before it was written** (`gap_check.py`, output `gap_check_output.txt`; numpy, exact spin matrices, double precision):
- the hypotheses and the conclusion exactly as in the Lean;
- J = 1 to 6 in halves; one and two copies of spin J − 1; Hermitian triples, and triples conjugated by a random invertible matrix (not Hermitian); 220 random non-Hermitian ρ supported on the J multiplet;
- **worst residual 6.540522001676591 × 10⁻¹³**, over the hypotheses and the conclusion;
- the control fails, as it must: on the J′ = 2 multiplet of 2 ⊗ 1, which is not the stretched one, the residuals of `2⟨T_a⟩ − ⟨J_a⟩` are 1.62, 3.75 and 2.40, and the coefficient there is 1/6 (residuals about 4 × 10⁻¹⁵);
- **also derived by hand, in general.** On ρ with J²ρ = ρJ² = κρ, the trace of ρ against every commutator with J² is zero. The double-commutator identity for a vector operator then gives κ⟨T_a⟩ = ⟨J_a(J·T)⟩, and J·T = (J² − F² + T²)/2 = J + 1 on that eigenspace. So ⟨T_a⟩ = ⟨J_a⟩/J, with no Hermiticity and any number of copies.

## 4. Deviations and choices (none weakens anything)

- **N1 (the reply's code block).** The brief asks that "the reply's code block … equal the file byte for byte". The first reply had no copy of the file: it named the file by path and SHA-256, and its one code block was the run output. The project's other replies carry the file in a "Complete file" block (general-batch-2's `CODEX_REPLY.md`, general-batch-4's `DRAFT_REPLY.md`).
  - I added section 6, "Complete file", byte for byte, and kept the SHA-256 at the top.
  - The section numbers 1 to 5 are unchanged.
- **N2 (the form of C9's GAP).** The step not proved in Lean is the identification (D8). A literal Lean form of it needs two things Mathlib does not have:
  - (a) every spin-j multiplet is the symmetric states of 2j doublets;
  - (b) the stretched multiplet of Sym^{2J−2} ⊗ Sym² is Sym^{2J}.

  Each needs an abstract notion of a spin multiplet and an isomorphism of representations. The check's section 8, item 2, lists "the Lean form of the identification" as not yet understood. So the GAP states what rests on the identification, the card's statement on the abstract multiplet, in the operator form the card's Code names:
  - every real J ≥ 1;
  - every finite-dimensional complex triple F with the brackets and F·F = (J − 1)J, and every T with the brackets and T·T = 2;
  - every matrix ρ with J²ρ = ρJ² = J(J + 1)ρ;
  - then ⟨T_a⟩ = ⟨J_a⟩/J.

  The statement is wider than the card (any number of copies of J_f; no Hermiticity), true (section 3), and used by nothing. It does not decide the Lean form of the identification; that item stays open. It can be closed without the identification, by the projection theorem (section 3's derivation; in Lean, a noncommutative computation over the three components, which I have not tried). The brief asked for a GAP, so I did not prove it.
- **N3 (D1, where the parenthetical goes).** D1's "New" ends "… (clause (i) alone holds … K1b)". I put the parenthetical at the end of clause (i), which it is about.
- **N4 (D7).** D7's "Old" spans the premise paragraph with elisions.
  - I kept the descriptions of `hP09` and `hAS`, which are what the hypotheses say, and replaced the claim sentence with D7's text, word for word.
  - "(named hypotheses, each UNTRACED)" became "Each is UNTRACED, with one exception.", followed by D7's text, so that the label no longer covers the Z_C clauses.
  - P09's label stays on the colour pairing.
- **N5 (D8).** D8 says "Add". The drafter's sentence "The realization … is standard mathematics, used and not formalized here" says the same thing less exactly, so D8's text replaces it rather than standing beside it. In the reply's item 2, D8's text likewise replaces "It is used here and not formalized; the docstring says so."
- **N6 (D9, I).** D9's text is kept word for word, "I = 14". The next line says that with this edition's two EQP4 tests I = 16. W = 6 is unchanged.
- **N7 (D10, line 21).** The header's "(Claude's, by the division)" also covered HAND C4, C7 and MIX c6 (iii), which the check calls Claude's. I kept it for those three and put D10's text on INERTIA c3: "Not drafted here: HAND C4 and C7 and MIX c6 (iii) (Claude's, by the division), and INERTIA c3 (written only if a1 finds no substitution)".
- **N8 (D3, a named hypothesis).** The file's own rule is that "each physical premise enters as a named hypothesis whose docstring carries its label". So the brief's "LABELLED" is done twice:
  - in the docstring, with D3's text;
  - at the hypothesis, by naming the binder `hP6det`.

  This changes no proposition. `collinear_test` and every other caller pass it by position.
- **N9 (deprecated names).** The checker's proofs of K1 and K4 call `ContinuousLinearMap.mul_apply`, `.smul_apply` and `.add_apply`, which Mathlib has deprecated. My first run showed three deprecation warnings, as the check's run 2 did. I replaced them with `mul_apply_eq_comp`, `smul_apply` and `add_apply`, the names the draft's own `boost_norm` already uses.
  - This is a proof-only change. The statements are the checker's, word for word.
  - The docstrings say so; they do not claim "proof word for word".
  - Run 1 is in `fix_drafts_6\run1.txt`.
- **N10 (D4, K2).** The reply cites the checker's proof `K2_overtake_reverses`, in the checker's `k_block.lean`, by name and path, as the brief asks, not C4. K2 is not added to the Lean: the check's section 9 says "add K2 to C3 once H2 is in the SPEC", and H2 is the SPEC's to apply.
- **N11 (next-edition items not done here).** These are left for the next edition (Codex):
  - D7's replacement of `hP09`'s and `hAS`'s Z_C clauses by the definition and K3. This changes the statement, and the named-input form is the more general one;
  - D11's optional form on every interval of times containing 0;
  - D13's "prove c6 (ii) once and make c2 its call" (`object-geometry`'s card);
  - section 9's formalization of C9's identification, which is now the GAP.
- **N12 (reply item 3).** D4's text says "It is not in C3's Out, so it is not drafted", so the drafter's opening sentence "This is not in C3's Out." is removed as a duplicate.
- **N13 (D6).** D6's text is kept contiguous. The old trailing clause "each keeps its canonical `J_n`" is now its own sentence: "Each of the two modes here keeps its canonical `J_n`."
- **Words.** My added text was checked for weight, mass, process, parameter, field, horizon, cone, pull, bookkeeping, stage, record, fit, tune, shape, mapping, count, "at rest" and frame: no hit. D4's text removed "change of frame".

## 5. Nothing is weaker (rule 9)

- **No proved statement is weaker.**
  - One statement changed, only by a binder's name.
  - Six were added: three general (C5 (i) at its whole class is stronger than both of its earlier forms) and two tests in the card's own form (stronger than the earlier instance; no C¹ condition).
  - The scratch file proves each implication.
- **The GAP weakens nothing.** It names a step that was already unproved and stated only in prose ("used and not formalized"). It says so in the file, the reply, the register and the G8 line. "Zero GAPs" no longer holds for the file, because the step is now counted instead of hidden. No proved result moved behind it.
- **No label is lowered.**
  - D3 and D5 name IMPORT and UNTRACED premises that were in use without their labels.
  - D7 raises the Z_C clauses from UNTRACED to DEFINITION, as the check derives (K3), and keeps MX's own premise UNTRACED.
  - D8 names an empty derivation.
- **No result is moved behind an added condition.** D1's added class words describe the hypotheses `boosted_shares` already had, and (i) now also stands alone at its whole class.

## 6. Premises and laws

- **No premise is added to any proved theorem.** These labels are named, as the check directs:
  - C3's `det P = 1` (H² = C²|p|² + E_rest²), the energy–momentum relation of local special relativity: part of P6's IMPORT (AS-L, until C4), named `hP6det`;
  - the definition of `W` carrying P ↦ APA† (P6, IMPORT) in every clause of (ii);
  - c1: a motion as a solution near each time (mathematics); its reading as how the charge modes move (P07 with EQP4, UNTRACED);
  - c6: the Z_C clauses as consequences of MX's definition (DEFINITION), and their use as a transition quadrature (UNTRACED, MX's own);
  - C9: the EMPTY DERIVATION, and the GAP's `hP14b` (P14(b), UNTRACED) with its nuclear spins (IMPORT).
- **Law list:** none new. It is the check's own: local special relativity in every direction (AS-L, IMPORT until C4), which now also lists C3's `det P = 1`. Nothing else.
- **The premise of general relativity touched:** its local clause A2, through P6, as the SPEC's block on established physics states. The step by which general relativity merges the observers' values into one boundary is not touched by this batch.
- No other premise of general relativity is used. The first paper appears nowhere. No measured number enters. Every number in the GAP test is exact (spin matrices) or a random input; its residuals are given in full.

## 7. For the project manager (not changed here)

- **The GAP.**
  - `wu_abstract_multiplet` is the one `sorry` in the file.
  - A Lean writer can close it by the projection theorem (section 3's derivation, no identification needed; not tried in Lean) or by formalizing the identification (the check's section 8, item 2).
  - If it is closed by the projection theorem, D8's EMPTY DERIVATION sentence ("The card's statement on the abstract multiplet rests on it") needs rewording.
- **SPEC findings, not mine to apply:**
  - `attr-handedness` H1 to H6 (H4 names C9's identification; H2 brings K2 into C3);
  - `attr-mixing` M1 to M4;
  - `object-geometry` O1.
- **Next edition (Codex, pure mathematics):** N11's items, and K2 once H2 is in the SPEC.
- **Codex's copy.** `GeneralBatch3.partial_codex.lean` is untouched. No `Drafts\` folder was touched.
- **Files.**
  - `LEAN\patterns_codex2\fix_drafts_6\` holds:
    - `GeneralBatch3.lean`, the compiled copy, and `GeneralBatch3.lean.orig`, the first draft;
    - `GeneralBatch3Scratch.lean` and `scratch_tail.lean`;
    - `run1.txt`, `run2.txt` and `run_output.txt` (the final run), and `scratch_run.txt`;
    - `gap_check.py` with its output;
    - `sig_diff.py`, `parse_run.py`, `check_old_forms.py`, `register_check.py` and `splice_reply.py`.
  - `T\reviews\FIX-DRAFTS-6_work\` holds the two diffs, the final run output, the scratch run and tail, the GAP test and its output, and the scripts with their outputs.
