STATE (Sun 6 Dec 2026, 22:07 PST by `date`): DONE. THEORY_COMMON read (with its read-first list: PREMISE_RULE, PROOF_GATE, the Iron Man protocol, WORDS and the Words of COMMON_RULES, the article template); GR_PROMPT.md read; PHYSICS_RULES.md (rules 7 to 14) and PROOF_GATE.md read whole. Every check below was run by me; all scratch compiles exit 0. Next: the project manager applies R6G-01 and R6G-02 (comment only) and decides R6G-03 (card text).

# REV-LEAN-6G: the independent review of LEAN-WRITER-6G (`Proofs/General/ScaleRods.lean`: rows 386, 387, 373; card R263)

*One independent Claude reviewer, the 2026 Laptop, Sunday 6 December 2026, 21:54 to 22:07 PST (by `date`). Template T5 of `specs\THEORY_STEP_BRIEFS.md` (series T3); model `GR-Dec 3\specs\REV-14_MESSAGE.md`; form `reviews\REV-LEAN-5G.md`. I did not write the Lean or the card. No sub-agents, no Codex, no `lake build`, no push. No root file, no FROZEN.json, no card and no page edited. TR = `TR\`. Scratch: `LEAN\gemini_scratch\rev_6g\` (Lean run with `lake env lean` from `LEAN\gemini`, logs with absolute paths; nothing written into the root, checked).*

*Read (about 110 kB; large files by script or the lines used): the brief; THEORY_COMMON and its list; PHYSICS_RULES; PROOF_GATE; GR_PROMPT; T5 and T4 of THEORY_STEP_BRIEFS and T3 of SERIES_STAGE_BRIEFS; REV-14_MESSAGE; REV-LEAN-5G (whole); `specs\PRE_PROOF_GATE.md` (whole); LEAN-WRITER-6G's hand-back; CHECK-FREEZE-6 (state line, section 0, points 4 and 5, its rows 6 and 7) and its `hashes_out.json`, `check_rows_out.json`; FREEZE-MERGE-6's hand-back (the R263 lines) and `rows_new.json`; ROUND6_WRITING_PLAN (ROOT-G); FROZEN.json rows 373, 374, 386, 387 (by script); card R263 and its copy before; `tools\freeze_hash.py`; `project\tools\check_numbers.py`; ScaleRods (whole, after and before); in the root: `heldMetric` (CurvatureForm.lean:416), `joinedRods` (Scale.lean:660), `held_volume_factor` (CurvedOdds.lean:139).*

## 0. Verdict

**All three statements stand exactly as frozen, are true as written, compile on Lean's three standard axioms, and have members (mine) that meet every hypothesis. The code changes are exactly the plan's; nothing else in the code changed. Two docstring corrections (comment only, no statement hash changes, tested) and one card text for the project manager.**

| # | FROZEN row | Statement (`Proofs.General.ScaleRods.…`) | Line | Verdict | Corrections |
|---|---|---|---|---|---|
| 1 | 386 (R263) | `joinedRods_toMatrix` | 62 | **REVIEWED AFTER CORRECTION** | R6G-02 (the module's title) |
| 2 | 387 (R263; replaces 374) | `joinedRods_heldMetric` | 171 | **REVIEWED AFTER CORRECTION** | R6G-01 (docstring); R6G-03 (card, the project manager's) |
| 3 | 373 (R263) | `joinedRods_det` | 104 | **REVIEWED** | none |

Totals: REVIEWED 1; REVIEWED AFTER CORRECTION 2; NOT REVIEWED 0. Weakening corrections: none. Gates: row 386 GENERAL; row 387 GENERAL in the author's allowed case (one time and three distance coordinates), the instance of row 386; row 373 GENERAL. Proposed states: rows 386 and 387 `proved` → `reviewed` once R6G-01 and R6G-02 are applied (their hashes do not move); row 373 stays `reviewed` (its `file_placed` `:104` is already right in FROZEN.json). Per statement: `REV-LEAN-6G.json`.

**The two notes, settled:**
- **The card's Output "(Gamma != 0)": no, it should not say that.** The card's Output is the conclusion (PRE_PROOF_GATE: "output (the conclusion, in Lean-like notation)"). Row 387, which carries that clause, holds for every `n` and every `Γ`. Keeping "(Gamma != 0)" makes the card narrower than its carrier (THEORY_COMMON 5: "Never weaker than the carrier"). R6G-03 gives the exact text; it widens the card to the frozen statement and weakens nothing.
- **`check_numbers`' VALUE `[L = 1]` at line 62: confirmed, a false reading.** The matched text is a cut of `LinearMap.toMatrix b.toBasis b.toBasis L = 1 + Matrix.replicateCol …`:
  - `L` is the bound linear map `(L : E →ₗ[ℝ] E)`, the last argument of `LinearMap.toMatrix`. It is not the length L and names no region (`check_L`, run by me: REGION 0; every mention is the linear map).
  - The left side of the `=` is the matrix `LinearMap.toMatrix … L`, not `L`.
  - The right side is not the numeral 1 but `1 + col·row`. Its `1` is the identity matrix of `Matrix ι ι ℝ`.
  - No variable is given a number. The class is every basis, every `n`, every `Γ`, every `L` that is the joined rods.
  - The flag is new only because `check_numbers.lean_statements` reads `^(?:theorem|lemma)`, and the text was `private theorem` before. I reproduced the flag on a byte copy and on the history copy: VALUE 1 after, 0 before.
  - The text is frozen (row 386), so it stays. The tool's own comment already says that a variable that is a function's argument is not a VALUE. Its look-behinds only know single-letter function names (`f g B N F γ v`) and a closing parenthesis. Teaching it a variable that follows an identifier is for the project manager (a tool change, not a correction here).

## 1. Method

1. **Hash.** I ran `tools\freeze_hash.py` as a program (default and `--v1`), and also imported it (not copied), through my `check_6g.py`, on the root file (sha256 `e6aa8438…616b`, as the hand-back gives). I compared it against FROZEN.json (sha256 `9a1336b3…1c3d` when read), with rows located by index and name:
   - **386** `aa8a463b446b455f…`, **387** `5dcec17863790b81…` and **373** `d2fe9a9d3129cf10…`: `sha256_full` and `sha256` (v1) equal, by the program and by the import. Each row's `statement` field is equal to the file's text, character for character, and recomputes its own hash.
   - The file has exactly three theorems.
   - Row 374's text (`0caaa180…`, state `replaced`) is no longer in the file.
2. **Against the freeze texts.**
   - CHECK-FREEZE-6's source is `patterns_codex2\freeze_prep_6\FP6_Gemini.lean`, at lines 24 and 37 as its rows say. Both texts there are equal to the root's, with the same hashes. Its `hashes_out.json` (`CF6_ScaleRods_placed`) gives the same two hashes.
   - FREEZE-MERGE-6's `rows_new.json` statements for 386 and 387 are equal to the root's. Its compiled `FM6_ScaleRods.lean` holds all three texts, equal.
3. **Diff against the history copy.** The history copy is `GR\project\history\lean_before_LEAN-WRITER-6G_2026-12-06\Proofs\General\ScaleRods.lean`. Its sha256 `4af35312…5817` equals its `SHA256_BEFORE.txt`. The full diff is `diff_ScaleRods.txt`; section 3 has it with comments stripped.
4. **Compile** (`lake env lean`, from the gemini root):
   - a byte copy of the root file (`copy_ScaleRods.lean`, whose own last section prints the axioms of all three theorems): exit 0, 0 errors, 0 warnings, no `sorry`;
   - my members, `Witness6G.lean` and `Witness6G_det.lean`, which import the built module: exit 0. The olean is from 21:48:40, newer than the source from 21:45:13, so the names used are the placed, public declarations;
   - the corrected copy (section 5): exit 0, 0 errors, 0 warnings.
5. **Forbidden tokens in code** (comments stripped): `sorry`, `admit`, `native_decide`, `axiom`, `set_option`, `unsafe`, `implemented_by`, `private`: none. The only hits are in comments (header line 13; "private until round 6").
6. **Card.** `check_pseudo_6g.py` checked that the card's seven steps stand word for word, as one block in order, in the docstrings of `joinedRods_det` and `joinedRods_heldMetric`. No `(field_simp)` is left in the pseudo code. The card differs from its copy before (`R263_joinedRods_det.before_fix.md`, equal to the history copy) by exactly step 6 and the added "Change, round 6" line.

## 2. Each statement

| Row | Hash (full = v1) | Against the freeze (CHECK-FREEZE-6, FREEZE-MERGE-6) | Proof | Gate (G3, G4, number test) | Member (mine, compiled) | Rule 8 |
|---|---|---|---|---|---|---|
| 386 `joinedRods_toMatrix` | aa8a463b… equal | text equal to FP6:24 and rows_new; CHECK-FREEZE-6 row 6: "FREEZE AS PROPOSED", GENERAL | sound: unchanged from the history copy except the removed keyword `private` (bodies compared); `ext`, the orthonormal-basis coordinates, `hL`, `joinedRods`, `orthonormal_iff_ite`, `ring` | GENERAL: every real inner-product space, every orthonormal basis over every finite index type, every `n` (no unit condition), every `Γ`, every `L` that is the joined rods. Numbers: `Fin 1` is the inner index of a column times a row, and `1` is the identity matrix (both the mathematics' own); `2` is an exponent. No L of a place | (a) every finite-dimensional `E`, `stdOrthonormalBasis`, every `n`, `Γ`; (b) `Fin 5`, `n = 2e₀` (not a unit), `Γ = 0`. Both with my own `rodsMap`, built from `joinedRods` directly, not `joinedRods_det`'s `L` | none in the statement (section 7) |
| 387 `joinedRods_heldMetric` | 5dcec178… equal | text equal to FP6:37 and rows_new; CHECK-FREEZE-6 row 7: "FREEZE AS PROPOSED", STRONGER than row 374 | sound: `rw [joinedRods_toMatrix b n Γ L hL]` (the general theorem at `ι = Fin 3`), then `heldMetric` unfolded, `one_div_one_div` (true for every real `Γ`, `1/(1/0) = 0`), `ext`, `simp only`, `ring`: matrix algebra only, no physical step inside. `hn` and `hΓ` are gone, and no step needed them | GENERAL in its allowed case (PROOF_GATE G3: one time and three distance coordinates; `heldMetric` is defined on `Fin 3` only); the instance of row 386 | (a) `‖n‖ = 3` and `Γ = 0`, both dropped hypotheses false; (b) `Γ = 2`, `n = (3, 0, 4)`; (c) row 374's text proved from row 387 (so the replaced row follows) | none in the statement |
| 373 `joinedRods_det` | d2fe9a9d… equal | not in round 6's freeze; unchanged (FROZEN `reviewed`; FM6 holds the same text) | identical to the history copy, character for character; its call `joinedRods_toMatrix b n Γ L hL` now names the public theorem | GENERAL: every finite dimension (CHECK-FREEZE-5) | `Fin 4`, `n = e₀`, `Γ = 3` | none in the statement |

**`#print axioms`** (byte copy, corrected copy and witness, each separately): `joinedRods_toMatrix`, `joinedRods_det` and `joinedRods_heldMetric` each depend on `[propext, Classical.choice, Quot.sound]`, exactly. No `sorryAx`. My `rodsMap` and `rodsMap_spec` use the same three.

**Instance check (T3; THEORY_COMMON 4).**
- Row 387's docstring begins "Instance of `joinedRods_toMatrix` (`Proofs/General/ScaleRods.lean`), at `ι = Fin 3`, with `heldMetric` unfolded".
- Its proof applies that general theorem and then does matrix algebra only.
- It stands in the general file beside its general theorem, where the freeze placed it (`module_path`; "where it stands"). It is not in a separate instance file, and the freeze asked for none.

**Docstrings kept.** Every docstring of the history copy is still there. The writer's edits correct only what the change made false and add the round-6 facts. I checked each against the code:
- the header bullet and its Round 6 paragraph;
- the `joinedRods_toMatrix` statement in words, its labelled inputs, its member and its placement;
- the `joinedRods_det` step 6 line, "above (public since round 6, FROZEN row index 386)" (it does stand above: line 62 against 104), and the sentence "it read `field_simp` before";
- the `joinedRods_heldMetric` opening "Instance of", "every `n` and every `Γ`", the Inputs, the step 6 sentence and the placement paragraph.

Each is true, except two points:
- one sentence, "At `Γ = 0` both sides use Lean's `1/0 = 0`", is not so (R6G-01);
- the module title now names only the instance (R6G-02).

**Rule-8 header:** ScaleRods has none, before or after. None is needed (section 7, in agreement with REV-LEAN-5G section 0: "ScaleRods needs none").

## 3. The diff against the history copy (code, comments stripped)

```
-private theorem joinedRods_toMatrix {ι : Type*} [Fintype ι] [DecidableEq ι]
+theorem joinedRods_toMatrix {ι : Type*} [Fintype ι] [DecidableEq ι]
-theorem joinedRods_heldMetric (b : OrthonormalBasis (Fin 3) ℝ E) (n : E) (hn : ‖n‖ = 1)
-    (Γ : ℝ) (hΓ : Γ ≠ 0) (L : E →ₗ[ℝ] E) (hL : ∀ ξ, L ξ = joinedRods Γ n ξ) :
+theorem joinedRods_heldMetric (b : OrthonormalBasis (Fin 3) ℝ E) (n : E)
+    (Γ : ℝ) (L : E →ₗ[ℝ] E) (hL : ∀ ξ, L ξ = joinedRods Γ n ξ) :
-  have hk : 1 / (1 / Γ ^ 2) - 1 = Γ ^ 2 - 1 := by field_simp
+  have hk : 1 / (1 / Γ ^ 2) - 1 = Γ ^ 2 - 1 := by rw [one_div_one_div]
-  have hM := joinedRods_heldMetric b n hn Γ hΓ L hL
+  have hM := joinedRods_heldMetric b n Γ L hL
+#print axioms Proofs.General.ScaleRods.joinedRods_toMatrix
```

These are exactly the plan's edits (ROUND6_WRITING_PLAN ROOT-G # 1, # 2; CHECK-FREEZE-6 point 4). The added `#print axioms` line keeps the header's sentence "Its last section prints the axioms of every theorem" true.
- The root file against FREEZE-MERGE-6's compiled `FM6_ScaleRods.lean` differs, in code, by that one line only.
- The `example` keeps its own `hn` and `hΓ`, which `joinedRods_det` and `held_volume_factor` need. Its use of `hΓ` (through `positivity`) is real: the build reports no unused variable.
- The comment changes are the ones the hand-back lists, section 3, and nothing else.
- On the card: only step 6 and the added "Change, round 6" line changed.

## 4. Card R263

- **Step 6** now reads `(rw [one_div_one_div])`, word for word as both docstrings have it.
- **The "Change, round 6" line** is accurate.
- **The Output line** still carries `(Gamma != 0)`; see R6G-03 and section 0.
- **The Inputs** `n : E, |n| = 1` belong to `joinedRods_det`, the card's named statement, and stay.
- One older point, not of this round, for the project manager: the card's "Root and file" names `Proofs/General/Scale.lean (beside joinedRods :660)`, while the statements live in `Proofs/General/ScaleRods.lean`. The module is the one beside it, as FROZEN's `module` field says. Left as it is.

## 5. Corrections (exact text: `LEAN\gemini_scratch\rev_6g\corrections_6g.json`)

**How they were tested.** `apply_check_6g.py` applied them to scratch copies only (`corrected\ScaleRods.lean`, `corrected\R263_joinedRods_det.md`):
- every old text was found exactly once in the original;
- every statement hash is unchanged, full and v1;
- the code is unchanged with comments stripped;
- the card's seven steps are unchanged and still stand word for word in the corrected Lean;
- the new lines are at most 100 characters;
- the corrected Lean copy compiles: exit 0, 0 errors, 0 warnings, standard axioms (`log_corrected_ScaleRods.txt`).

**R6G-01** · ScaleRods.lean · row 387 `joinedRods_heldMetric` · COMMENT ONLY (docstring, lines 142 and 143).
- Why: at `Γ = 0` only the right side divides. `heldMetric (1/Γ²) v = 1 + (1/(1/Γ²) − 1)·v vᵀ` reads Lean's `1/0 = 0` twice. The left side, the matrix of `ξ ↦ ξ + (Γ² − 1)⟪n, ξ⟫ n`, has no division. My witness shows both points: the step `1/(1/0²) − 1 = 0² − 1` by `norm_num`, and the right side's (1,1) entry at `n = (0, 3, 0)`, `Γ = 0`, which is `−8`, the left side's `1 − 9`. The words "both sides" came in from CHECK-FREEZE-6 point 4 and the row's `check_against_card`.
- Old:
  ```
  `n` read in `b`. At `Γ = 0` both sides use Lean's
  `1/0 = 0` (CHECK-FREEZE-6 point 4: a convention point, with no reading of `1/Γ²` there). With
  ```
- New:
  ```
  `n` read in `b`. At `Γ = 0` only the right side
  divides: Lean's `1/0 = 0` makes `1/Γ²` and `1/(1/Γ²)` both `0`, so its coefficient `1/(1/Γ²) − 1`
  is `−1 = Γ² − 1`, the left side's coefficient (the matrix of the joined rods has no division);
  CHECK-FREEZE-6 point 4: a convention point, with no reading of `1/Γ²` there. With
  ```

**R6G-02** · ScaleRods.lean · row 386 (the module title, line 7) · COMMENT ONLY.
- Why: since round 6 the module holds, in public, the matrix of the joined rods in every orthonormal basis (row 386, GENERAL), and the three-coordinate matrix (row 387) is its instance. The title names only the instance. Under PROOF_GATE 1 and THEORY_COMMON 4 the general statement leads, and under THEORY_COMMON 5 a title is part of the result.
- Old: `# General/ScaleRods: the determinant of the joined rods, and their matrix in three coordinates`
- New: `# General/ScaleRods: the determinant of the joined rods, and their matrix in every orthonormal basis`

**R6G-03** · `TR\proof_cards\R263_joinedRods_det.md` · row 387 · CARD TEXT, for the project manager (the writer asked for his word; no Lean, no hash).
- Old: `with three coordinates its matrix is heldMetric (1/Gamma^2) n (Gamma != 0)`
- New: `with three coordinates its matrix is heldMetric (1/Gamma^2) n, for every n and every Gamma (FROZEN.json row index 387; at Gamma = 0 the right side reads Lean's 1/0 = 0)`
- And, in "Change, round 6":
  - Old: `The docstrings of `joinedRods_det` and `joinedRods_heldMetric` carry the same line. Nothing else changed;`
  - New: `The docstrings of `joinedRods_det` and `joinedRods_heldMetric` carry the same line. The Output's `(Gamma != 0)` became "for every n and every Gamma" (REV-LEAN-6G R6G-03). Nothing else changed;`

Corrections that would weaken a statement: **none**. R6G-03 widens the card to its carrier.

## 6. Proof gate (G1 to G10)

- **G1:** card R263, which carries force-gravity-overlap C2 and 2.3, force-electrostatic-overlap route (a), and force-strong-overlap 3.6 R1.
- **G2:** one holder for each name, as CHECK-FREEZE-6 point 5 found. I added no new search.
- **G3, G4:** as in section 2.
- **G5:** not an objection.
- **G6:** row 387 is STRONGER than row 374, which follows from it (proved in my witness); row 386 adds a public general statement.
- **G7:** row 386 is called by both other rows.
- **G8:** no new proof here (two PLACE entries): N = S = W = T = 0.
- **G9:** the physics derivation of each Lean proof is T6's, not this review's.
- **G10:** this review.

## 7. Premises, laws, rules 8 and 9

**Premise table.**

| Item | Label | Where |
|---|---|---|
| `joinedRods` | DEFINITION | `Proofs/General/Scale.lean:660` |
| `heldMetric` | DEFINITION (CS-P15) | `Proofs/FieldEquations/CurvatureForm.lean:416` |
| `b`, `n`, `Γ`, `L`, `hL` | hypotheses of mathematics | the statements |
| `Γ` read as the bridge's factor (`bridge_between_two_places`) | DERIVED | that theorem; the reading is not used in these statements |

- **Laws met or used:** none.
- **Unreviewed laws or imports these results rest on:** none.

**Rule 8.**
- The premise of general relativity nearest these statements: the spatial rulers of an observer on a platform, `1 + (1/Fv − 1) n nᵀ`, come from a solution of Einstein's field equations.
- Here `heldMetric` is the theory's own definition, and `Γ` is the factor the bridge derives from the integral of f · dr. The statements are linear algebra on the joined rods.
- They neither assume nor test that premise. The reading Γ = f_P/f (card step 7, `local_factor_is_inverse_clock`) is not written in this module.
- Agreement of `heldMetric`'s form with the textbook's is not a result here.
- No statement places a causal boundary, carries one number for the amount of energy between observers, or uses Einstein's first approximation.

**Rule 9.** Nothing is weakened:
- row 387 is stronger than the row it replaces;
- row 386 is public at full generality;
- my corrections narrow nothing.

**Known false** (`PHYSICS_KNOWN_FALSE.md`, not opened): no statement here is a statement of physics that could be an entry; all three are matrix identities.

**Unfounded objections (standing addition of 6 December), each with what answers it:**
1. "Without `hΓ` the statement says something at Γ = 0 that has no meaning." The identity is true for every real `Γ`. At `Γ = 0` the right side takes Lean's `1/0 = 0` and no reading of `1/Γ²` is made (docstring, after R6G-01). The bridge's `Γ = exp(−W/C²)` is positive, so no physical place has `Γ = 0`.
2. "Row 387 uses a number (`Fin 3`), so it is specific." It is the author's allowed case, one time and three distance coordinates (PROOF_GATE G3, msg_1198). Its every-dimension form is row 386, of which it is the instance.
3. "`L = 1` gives a variable a value." `L` is the linear map, and the `1` is the identity matrix (section 0).
4. "The joined rods take general relativity's spatial metric as given." `joinedRods` is a definition, and the bridge derives its `Γ` (section 7, rule 8).
5. "Row 386 needs a unit `n`, as `joinedRods_det` does." No: my member uses `‖n‖ = 2`. Only the determinant uses `|n| = 1` (through Parseval, step 4).

## 8. For the author

Nothing is asked.

## 9. Files

- This report, and `TR\reviews\REV-LEAN-6G.json` (per statement: verdict, hashes, freeze-text checks, proof against the history copy, members, axioms, corrections).
- Scratch `LEAN\gemini_scratch\rev_6g\`:
  - scripts: `check_6g.py` (+ `check_6g_out.json`), `check_pseudo_6g.py` (+ `_out.json`), `apply_check_6g.py` (+ `_out.json`), `corrections_6g.json`;
  - copies and diff: `before_ScaleRods.lean`, `after_ScaleRods.lean`, `diff_ScaleRods.txt`, `copy_ScaleRods.lean` (+ `log_copy_ScaleRods.txt`), `corrected\` (+ `log_corrected_ScaleRods.txt`);
  - members: `Witness6G.lean` (+ `witness_log.txt`), `Witness6G_det.lean` (+ `witness_det_log.txt`);
  - other checks: `checks_out.txt` (check_numbers, check_words), `check_L_6g.md`.
