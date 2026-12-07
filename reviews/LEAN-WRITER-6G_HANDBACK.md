# LEAN-WRITER-6G: the hand-back (ROOT-G round 6, `Proofs/General/ScaleRods.lean`)

**State:** DONE, Sunday 6 December 2026, 21:40 to 21:53 PST (by `date`), on the 2026 Laptop. Model opus. THEORY_COMMON read, with its read-first list (PREMISE_RULE, PROOF_GATE, the Iron Man protocol, WORDS and the Words of COMMON_RULES, the article template); PHYSICS_RULES.md read; physics rules 7 to 14 handed at the start. I was the one Lean writer of `LEAN\gemini\` for this part. No sub-agents, no Codex. Both rows are done: each is placed as frozen, built, kernel-checked, and rests on the three standard axioms. FROZEN.json was not edited.

## 1. What I read

About 120 kB in all. Large files were read by script or by the lines used:
- the brief; THEORY_COMMON and its list; PHYSICS_RULES; PROOF_GATE;
- THEORY_STEP_BRIEFS T4, and the model LEAN-W3_MESSAGE;
- ROUND6_WRITING_PLAN `.md` (whole) and `.json` (the two entries);
- FREEZE-MERGE-6's hand-back (whole);
- CHECK-FREEZE-6, at its lines on R263, points 4 and 5, and sections 6 and 7;
- REV-LEAN-5G sections 2 (R263), 3 to 9, with N1 and N2;
- FIX-LEAN-5G's hand-back, at the ScaleRods lines;
- FROZEN.json rows 373, 374, 386 and 387 (by script);
- `tools\freeze_hash.py`; card R263;
- LEAN-WRITER-5L-3's `rows.json` and `make_rows.py`, for the form.

## 2. The two rows

| # | FROZEN row | Statement | Where it stands now | sha256_full = sha256 (v1), recomputed on the root file | Text equal to the row's `statement` |
|---|---|---|---|---|---|
| 1 | 386 (R263) | `Proofs.General.ScaleRods.joinedRods_toMatrix` | `LEAN/gemini/Proofs/General/ScaleRods.lean:62`, `theorem` (public) | `aa8a463b446b455feaacf29dd89d95cf8ef49daddb84d41f749d474f76684c81` (equal) | yes, character for character |
| 2 | 387 (R263; replaces 374) | `Proofs.General.ScaleRods.joinedRods_heldMetric` | `...ScaleRods.lean:171`, `theorem` | `5dcec17863790b810aeabd3deb733225a1a953138eaf77c6ae69db23a261182b` (equal) | yes |

**Every other theorem of the module keeps its frozen hash.** The module has three theorems in all. The third, `joinedRods_det` (row 373, `reviewed`), recomputes `d2fe9a9d3129cf1044bf2c153a9105b211b200c047a4b24f331cdcd765e8a6cd`, full and v1, with its text equal. Its statement and proof are unchanged; it now stands at line 104 (it was at 75). Row 374's text (`0caaa180…`) is no longer in the file, as the replacement intends.

All three were checked by `tools\freeze_hash.py` run as a program (default and `--v1`), through `LEAN-WRITER-6G_work\check_hashes.py`. The output is in `check_hashes_root.json` and `check_hashes_out.txt`, and ends "theorems in file: 3 | ALL EQUAL".

The proposed states for the project manager are in `LEAN-WRITER-6G_work\rows.json`, in the fields of LEAN-WRITER-5L-3's file: both rows go from `frozen` to `proved`, with `file_placed` as in the table. The file was written by `make_rows.py`.

## 3. The changes, exactly

### `LEAN\gemini\Proofs\General\ScaleRods.lean`

The sha256 before was `4af35312…5f7` (the copy is in `GR\project\history\lean_before_LEAN-WRITER-6G_2026-12-06\`, with `Proofs.lean` and `SHA256_BEFORE.txt`). After: `e6aa843893a5b48e77b8f23d177d91f33e777152975821a29ec8c2e6f974616b`.

**The code changes** are exactly those that FREEZE-MERGE-6 compiled in `gemini_scratch\freeze_merge_6\FM6_ScaleRods.lean`, plus one `#print axioms` line:
1. `private theorem joinedRods_toMatrix` became `theorem joinedRods_toMatrix`. The proof is unchanged.
2. In `joinedRods_heldMetric`:
   - the binders `(hn : ‖n‖ = 1)` and `(hΓ : Γ ≠ 0)` were removed;
   - `by field_simp` became `by rw [one_div_one_div]`.
3. In the card's test-case `example`, the call became `joinedRods_heldMetric b n Γ L hL`. The example keeps its own `hn` and `hΓ`, because `joinedRods_det` and `held_volume_factor` need them.
4. `#print axioms Proofs.General.ScaleRods.joinedRods_toMatrix` was added, so the module now prints all three theorems.

**The docstrings** were all kept. Only what the change made false was corrected, and the rest was added to:
- **Module header:**
  - the bullet on `joinedRods_toMatrix` reads "private until round 6, public since";
  - a "Round 6" paragraph gives the two rows, row 374 replaced, STRONGER, the instance at `Fin 3`, and the freeze file.
- **`joinedRods_toMatrix`:**
  - the old first sentence is kept;
  - added: the statement in words (every orthonormal basis over every finite `ι`, every `n`, every `Γ`);
  - the inputs labelled, Class GENERAL (CHECK-FREEZE-6);
  - a member of the class (T4), with no new code: `stdOrthonormalBasis ℝ E` with `joinedRods_det`'s own `L`, which `joinedRods_det`'s proof already applies with every hypothesis met;
  - its round-6 placement.
- **`joinedRods_det`:**
  - pseudo-code step 6 now reads `(rw [one_div_one_div])`, word for word with the changed card;
  - "the private step `joinedRods_toMatrix` below" is now "the step `joinedRods_toMatrix` above (public since round 6, FROZEN row index 386)". It stands above, so "below" had been wrong too;
  - one sentence says step 6 read `field_simp` before.
- **`joinedRods_heldMetric`:**
  - the docstring now opens "Instance of `joinedRods_toMatrix` (`Proofs/General/ScaleRods.lean`), at `ι = Fin 3`, with `heldMetric` unfolded", and names what it discharges (`ι := Fin 3` with `Fintype` and `DecidableEq`);
  - "every unit `n`, every `Γ ≠ 0`" is now "every `n` and every `Γ`";
  - the Inputs line has lost `|n| = 1` and `Γ ≠ 0`;
  - added, in CHECK-FREEZE-6's words: at `Γ = 0` both sides use Lean's `1/0 = 0`, "a convention point, with no reading of `1/Γ²` there";
  - step 6 reads `rw [one_div_one_div]`;
  - a "Placement, round 6" paragraph names row 387, row 374 replaced and REV-LEAN-5G N1.

**The rule-8 header:** ScaleRods has none, and none was added. REV-LEAN-5G section 2 found no premise of general relativity in R263's statements ("linear algebra on the theory's own joined rods"). FIX-LEAN-5G's corrections did not touch the file.

### `TR\proof_cards\R263_joinedRods_det.md`

The plan's "How" and CHECK-FREEZE-6 point 4 both say "card R263 step 6 … change with it".
- Step 6: `(field_simp)` became `(rw [one_div_one_div])`.
- One line was added: "Change, round 6".
- The copy before is `proof_cards\R263_joinedRods_det.before_fix.md` (the folder's form; also in the history folder). sha256 before `d3da4451…912f`, after `5e79298e75355db3b53403165f8444b9a8a3e875af5813b10580c75d0414fc89`.

Nothing else on the card was changed (see 6.3).

## 4. Builds, kernel checker, axioms, Proofs.lean

Logs are in `TR\reviews\LEAN-WRITER-6G_work\`. The full build output (47 MB, almost all replayed warnings of the imports) was not kept; `build_scalerods_lines.txt` holds every line that names ScaleRods.

- **Imports first:** `lake build --no-build Proofs.General.Scale Proofs.FieldEquations.CurvatureForm Proofs.Odds.CurvedOdds` gave "All targets up-to-date (18335 jobs)", exit 0 (21:45:27 to 21:48:10).
- **Build:** `lake build Proofs.General.ScaleRods` gave "Built Proofs.General.ScaleRods", "Build completed successfully (18337 jobs)", exit 0, in 22 s (21:48:20 to 21:48:42; `build_run.txt`).
  - Errors: 0.
  - "declaration uses 'sorry'": 0.
  - Unused-variable warnings: 0. Before, Lean reported `hn` and `hΓ` unused.
  - Style linter only: the header and 30 lines over 100 characters (27 before; the module's long pseudo-code and placement lines).
- **Modules that import ScaleRods:** none but the root's `Proofs.lean`. I walked all 220 `.lean` files of the root (`.lake` excluded) for `Proofs.General.ScaleRods`, `joinedRods_heldMetric` and `joinedRods_toMatrix`. The only hits were `Proofs.lean:77` and ScaleRods itself. So no other module was built, and the whole root was never built.
- **Kernel checker:** `lake env leanchecker -v Proofs.General.ScaleRods` printed "replaying Proofs.General.ScaleRods", exit 0, in 31 s (`leanchecker_run.txt`).
- **Axioms:** the module's own `#print axioms`, on all three of its theorems, gives `[propext, Classical.choice, Quot.sound]`, exactly, for `joinedRods_toMatrix`, `joinedRods_det` and `joinedRods_heldMetric`. No `sorryAx`. The words `sorry`, `admit` and `native_decide` occur only in the header's comment, line 13. There is no `axiom` declaration and no `private` declaration left (`axioms_output.txt`).
- **Proofs.lean:** `lake env lean Proofs.lean`, run in `LEAN\gemini`, gave exit 0 in 15 s, with no output (`proofs_lean_run.txt`). `Proofs.lean` is unchanged (`261bd67d…bcb2`).
- **Nothing else in the root changed:** the only new files are ScaleRods' own build outputs under `.lake\build`.

## 5. The other checks (LEAN-W3's model)

Output is in `checks_output.txt`, `check_L.md` and `check_L_before.md`.

- **`check_words.py`:** 0, 0, 0, before and after.
- **`check_numbers.py`:** APPROX 0, CHOICE 0, VALUE 1 after (0 before). The VALUE is at line 62, `[L = 1]`, in the frozen statement of `joinedRods_toMatrix`: `LinearMap.toMatrix … L = 1 + Matrix.replicateCol …`.
  - It is a false reading: `L` is the linear map (the joined rods), and `1` is the identity matrix of a matrix identity. No length L and no chosen value is involved.
  - It appears now only because the checker reads `theorem` statements, and this one was `private` before.
  - The text is frozen (row 386), so it is not changed.
- **`check_L.py`:** REGION 0. FORMULA 3 and OTHER 8 (4 before), and every mention is the linear map `L` of the joined rods. None is the length L or a region.

## 6. For the project manager (no change made for these)

1. **States:** rows 386 and 387, `frozen` to `proved`, with `file_placed` as in `rows.json`. A T5 review moves them to `reviewed`.
2. **Row 373 (`joinedRods_det`)** is unchanged in text and hash, but its `file_placed` line is now `ScaleRods.lean:104`; it was `:75`. No page in `TR\docs` cites ScaleRods (a `git grep --no-index` of `docs\` found none).
3. **Card R263, outside step 6.** Its "Output" ends "with three coordinates its matrix is heldMetric (1/Gamma^2) n (Gamma != 0)". That is narrower than row 387, which holds for every `Γ`. Its Inputs `n : E, |n| = 1` belong to `joinedRods_det` and stay. CHECK-FREEZE-6 named only step 6, so I left the Output line. If it should read without `(Gamma != 0)`, that is one change, on your word.
4. **`check_numbers.py`'s VALUE at line 62** (section 5) is a false reading of a frozen text. The checker, or its allowed list, may need to know a linear map named `L`.
5. **FROZEN.json's sha256 is now `a02b69fe…0b`.** FREEZE-MERGE-6 left it at `91570e89…`, so another agent changed it after the merge; I did not edit it. My checks read the current file. Rows 373, 374, 386 and 387 hold the texts and hashes the plan gives.
6. **Proof gate (G1 to G8):** no new proof was written (G8: N = S = W = T = 0); both entries are PLACE.
   - Row 386 is GENERAL: every orthonormal basis over every finite index type, every `n`, every `Γ`, every `L` that is the joined rods.
   - Row 387 is GENERAL in its allowed case (`Fin 3`: one time and three distance coordinates). It is the instance of row 386, and its docstring opens "Instance of".

## 7. Premises, laws, rules 8 and 9

- **Premises:** none changed, added or relabelled. Both statements are mathematics: `joinedRods` is a DEFINITION, and `heldMetric` is CS-P15's definition.
- **Laws introduced:** none.
- **Unreviewed laws or imports this work rests on:** none.
- **Rule 8:** the statements touch no premise of general relativity (REV-LEAN-5G section 2: "linear algebra on the theory's own joined rods"). The factor Γ is the one the bridge `bridge_between_two_places` derives. Nothing here assumes one clock rate for every observer or one amount of energy between observers, and nothing places a causal boundary.
- **Rule 9:** nothing was weakened.
  - Row 387 is STRONGER than row 374: two hypotheses fewer, with row 374's text following from it, and row 374 kept in FROZEN.json as the record.
  - `joinedRods_toMatrix` is now public, at full generality.
  - The docstrings now say "every `n` and every `Γ`", not less.
  - The one sentence on `Γ = 0` states Lean's convention in the check's words. It adds no condition.
- **Rule 12:** see 6.6. **Rule 11:** no number is computed here.

## 8. For the author

Nothing is asked.

## 9. Tokens

About 120,000 tokens, estimated from the session; the harness's own count is not visible to me.
