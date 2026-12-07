# FIX-DERIVE-ROUTE-A · hand-back

**State:** DONE, Sunday 6 December 2026, 04:51 to 05:07 PST (by `date`). This was the one fix round of `docs\force-electrostatic-overlap\derive\DERIVE-ROUTE-A.md` after its independent check, `docs\force-electrostatic-overlap\reviews\CHECK-DERIVE-ROUTE-A.md`. The check gave 16 verdicts (AGREE 6, AGREE AFTER CORRECTION 9, DOES NOT AGREE 1) and 15 corrections in 37 text replacements.

**Read first:** `PHYSICS_RULES.md` (items 7 to 14, handed at the start), `PROOF_GATE.md` whole, `specs\THEORY_COMMON.md` whole; the derivation whole; the check whole, with its `corrections.json`, `verify_corrections.py`, `check_route_a.py` (at X4 and X10) and `check_route_a_output.txt`, `CheckRouteA.lean` and `compile_check.log`; the earlier hand-back `FIX-DERIVE-LOCAL-FACTOR_HANDBACK.md` for the form. About 330 KB in all.

**Backups:**
- `derive\DERIVE-ROUTE-A.md.before_fix` (SHA-256 `02da8de74b177ee737ed7914a01e98297ee4d5b32444ca03e203b0bdfe5e07e6`, the version the check read).
- `derive\scripts_route_a\DeriveRouteA.lean.before_fix` (SHA-256 `5cb50b826c42b4c882ade7f48f64e6649b33526b5706587ec017e6ae6d299892`, the deriver's scratch).

**The fixed derivation:** 517 lines, SHA-256 `6dde3308c5eb5883773d3138d877c89a44a4c25795290bdc5bc185ad9fd57e56`.

**What was done:**
- All 37 replacements were applied by hand with the file tools, in the checker's words and in the given order. Each has a note headed **[Fix …]** at its place; notes on table rows stand below their table, so that each row keeps the checker's words.
- One amendment was made to the checker's words: PAIR-ONLY's row now carries its label, UNTRACED.
- Every narrowing note says what was claimed, what stands and why, and that no premise of general relativity lies behind it.
- Where the check's verdicts reach other places, the correction is carried there with a note marked "carried" (for PAIR-ONLY: sections 3, 8, 11, 14, 15; for the definition: sections 4 and 10, item 5).
- Added: the cards as corrected (section 13); the check's list of what is not yet understood (end of section 11); the check's objections 17 to 23 (section 22); R7 to R9 (section 17); the instruction 9 list (section 16); a table of corrections and places (new section 23).
- No other file was changed: not the SPEC, not the check, no object file. Nothing was written in `patterns`, `patterns_codex` or `gemini`. No `lake build` was run and no sub-agent was used.

## 1. Each correction and its place

| Correction | Kind | Place(s) in `DERIVE-ROUTE-A.md` |
|---|---|---|
| C1a, C1b | NARROWED | section 1, RA-1 row (note below the table); section 5 (iv) |
| C2 | NARROWED | section 17, R1 |
| C3a to C3i | DOES NOT AGREE (V4); NARROWED | section 1, RA-2 row (C3a to C3c); section 5, What it says (C3d, the change form, with its substitution into RA-1 (i) written out); section 6, end of RA-2 (iii) (C3e, the full narrowing note); section 7, conclusion (C3f); section 15 (C3g); section 17, R2 (C3h); section 2, E-4 (i)'s row and the new PAIR-ONLY row (C3i). Carried to section 3 (premises list), section 8 (route-(a) column, answer 3), section 11 (the stop), section 14 (G3 cell, the gate), section 15 |
| C4 | NARROWED | section 8, answer 2 |
| C5 | one convention | section 6, RA-2 (ii) |
| C6a to C6c | WIDENED | section 7, item 3 (second member), new items 6 and 7; section 11 |
| C7a to C7j | THE DEFINITION | section 1, RA-4 and SEP rows; section 2, clock step's row; section 6, RA-2 (iii); section 10, item 4; section 12, items 3 and 5; section 14; section 15; section 22, objection 6. Carried to section 4 (a new bullet: the force is the offset; a_f is the clock-rate gradient, DERIVED, not a force) and section 10, item 5 (Φ_p(\|a_f\|)/τ²) |
| C8 | NARROWED | section 17, R5 |
| C9a, C9b | WIDENED | section 9, R; section 2, LF-6's row. Carried to section 1 (LF-C1 row note), section 3, section 9 (whether 0 < A < R) |
| C10a, C10b | NARROWED | section 9, R and the sizes; section 17, R4 |
| C11 | GR3 as on file | section 12, item 5 heading |
| C12 | WIDENED | section 12, new item 6 (free fall) |
| C13 | the observation | section 15; carried to section 0 |
| C14 | label | section 2, law (T)'s row |
| C15 | class named | section 8, answer 1 |

## 2. The instruction 9 list (no watering down, said in so many words)

**Narrowed** (each to what the mathematics carries, on the computation named; no premise of general relativity lies behind any of them; nothing proved is removed):
1. **RA-2's product clause** (C3; V4, DOES NOT AGREE).
   - Claimed: on every charge-dependent entry on file, f depends on s_a and s_b only through their product, for every N.
   - Stands: RA-2 (iii) as a conditional, for every N. Its hypothesis holds for the entries on file on PAIR-ONLY, now a premise with its label (UNTRACED), with any number of wholes that carry no charge-dependent entry with a or b.
   - Why: with s_c held, a third charged whole's entry with a, product only in its own pair, is odd in s_a alone. The check's X4 is a member with O_oe and O_eo not zero; the fix recomputed its exact fractions in `verify_fix_output.txt`, part 8.
   - With others acting, the condition is RA-1 (ii) on the four values, and the pair's change form is −O_oo > \|O_eo\| (X10). That form is RA-1 (i) by substitution, written out at section 5.
2. **R1** (C2). Claimed: E-4 (i) exactly when the doubly odd part is larger than every other part. Stands: that condition is necessary; the exact condition is RA-1 (ii). Why: X1e.
3. **The offset's reversal with the source's charge** (C4). Claimed: exactly when X_a = 0. Stands: RA-2 (ii)'s algebra for e; for the offset, the exact condition is RA-2 (i) read with the parts of f even and odd in s_b. Why: X3f, X3g, X3h.
4. **"must come through ρ and m"** (C10). Claimed: of the filter in general. Stands: in LF-C1's own form only. Why: X8d; `lfc1_signs_one_size_iff`.
5. **R5 and RA-4's reading** (C7, C8). Claimed: an inverse-square force gives no inverse-square offset, with no hypothesis. Stands: where the clock-rate gradient a_f is one vector across the receiver, an inverse-square gradient never gives an inverse-square offset per collapse. Why: the hypothesis had been dropped (X7g), and the word force had named two quantities.
6. **RA-1 (iv)** (C1). Claimed: the observed signs with one size exactly when O_ee = O_oe = O_eo = 0. Stands: one size in the pattern exactly then; the observed signs besides exactly when also O_oo < 0. Why: X1h.

**Widened** (the check's):
- the second member of the family (C6a);
- the pair's change form with other charged wholes acting (C3d);
- RA-4's reverse direction (X7f);
- RA-4's reading on gravity's route, and general relativity's premise of free fall named (C12);
- OPT-JOINT's two readings on file (C9);
- GR3 as on file (C11).

**Weakened by the fix beyond the check's narrowings:** nothing. Two departures from the checker's words, each said at its place:
- PAIR-ONLY's label is added in its row.
- In objection 18, one listed word (the word for a thing that holds energy) is replaced by "acceleration".

## 3. The cards (as corrected; section 13 of the derivation)

- **RA-1** · `parity_decomposition`, `e4i_iff_parity`, `e4i_parity_necessary`, `e4i_parity_sufficient`, `equal_sizes_iff_parity` (GENERAL).
  - (iv) now reads: one size in the pattern exactly when the three other parts are zero, and the observed signs besides exactly when O_oo < 0.
  - (iii)'s necessary condition is not sufficient: the check's `example`, carried.
  - Instances: LF-1, LF-8, LF-7, LF-C1 widened, F5, F6, and the change form. Freeze: now.
- **RA-2** · `route_a_reversal_iff`, with `offsetAlong_eq`, `S_sub`, `S_add`, `sum_pos_of` and the check's `source_as_receiver_iff` as steps (GENERAL).
  - (i) also gives the source's reversal of the offset.
  - (ii) uses one convention: g = G + s_b X_b, e = X_a + s_b Y.
  - (iii) is applied to the entries on file on PAIR-ONLY.
  - Freeze: now, beside F-2 in its root.
- **RA-3** · `stationary_odd`, `stationary_interaction_even`, `source_reversal_same_equation` (GENERAL; unchanged).
  - The second member is an instance on I = (−π/(4η), π/(4η)).
  - Freeze: now.
- **RA-4** · `tilted_mean_mono` (GENERAL; unchanged).
  - Its reading: where the clock-rate gradient a_f (DERIVED by the clock step; not a force) is one vector across the receiver, the offset, which is the force, is Φ_p(\|a_f\|), linear on no interval. So an inverse-square gradient never gives an inverse-square offset per collapse.
  - Where a_f is not one vector across the receiver, RA-4 says nothing.
  - Freeze: now.
- **LF-C1 widened** · the check's `lfc1_signs_one_size_iff`: an instance of RA-1, carried. 0 < A < R stays not derived.
- **G8:** N = 4, S = 0, W = 0, T = 0, unchanged.

## 4. The Lean

**The file.**
- `derive\scripts_route_a\DeriveRouteA.lean` is now the checker's `CheckRouteA.lean`, carried whole (the deriver's scratch byte for byte, with the check's additions).
- Two docstrings are corrected: the header's RA-1 line and RA-1 (iv), correction C1. A note on the fix is added to the header.
- No statement is changed. Part 10.3 of the check script confirms that, apart from docstrings and comments, the file equals the checker's.
- It holds 458 lines, SHA-256 `136bcb5d3ab16f11c2617af2771df4542dd1600e3b8352fd401e9fd950766e27`.

**The compile.**
- A copy, `LEAN\patterns_codex2\fix_route_a\DeriveRouteA.lean`, was compiled with `lake -d LEAN\patterns env lean DeriveRouteA.lean`.
- Result: **exit 0**, no error, no warning, no `sorry`.
- `#print axioms` for all **16** statements: `propext`, `Classical.choice`, `Quot.sound` only. These are the 14 of the derivation, with `CheckRouteA.source_as_receiver_iff` and `CheckRouteA.lfc1_signs_one_size_iff`.
- The log is `compile_fix.log` (SHA-256 `d18e5d5e183329f215b46614123ace160f06c8e5d9d34b5ec5ab6068b65f121e`), with a copy in `derive\scripts_route_a\`.

**X4 and X10.** They are cited by name and file: `reviews\CHECK-DERIVE-ROUTE-A_work\check_route_a.py` and its output.

**For the gate.** The members carried or cited carry no result: the Lean `example`s, and X1e, X3f, X3g, X4, X7g, X8d, X10b. Each is a test that a class or its complement is not empty.
- The narrowing of RA-2's product clause rests on the algebra: with s_c held, an (a, c) entry is odd in s_a alone. X4 shows only that the class where O_oe and O_eo are not zero is not empty.
- X4 uses a positive stand-in kernel, chosen by the checker. The derivation shows its two values to 7 significant digits and says so.

## 5. The text checks

**The fix's own check.** `reviews\FIX-DERIVE-ROUTE-A_work\verify_fix.py`, run as `python -I -B -X utf8 verify_fix.py`, writes `verify_fix_output.txt`. Result: **163 checks, ALL CHECKS PASS.** It confirms:
- every new text appears once, the one amendment included;
- no replaced text remains;
- each of the 37 replacements has a note, and the six narrowing notes each say what was claimed, what stands and why;
- the fix's key texts each appear once;
- the check's 4 not-yet-understood items and 7 objections are carried exactly, with the one word noted;
- no listed word stands on the 119 added or changed lines;
- the 30 quoted stretches on those lines are exact against their sources, and the msg_925 and msg_926 quotations are exact against the archive;
- X4 recomputes exactly (fractions printed), X10 is RA-1 (i) by substitution, and the Lean copies and log agree.

**The project's tools, run on the fixed file** (outputs in the same folder):
- `check_words.py`: 1 hit in our own sentences, the document id `wf-born-rule`, as in the first version.
- `check_quotations.py`: 14 stretches not found, against 9 before. Each of the 5 new ones is text between two quotations on an added line, not a quotation.
- `check_L.py`: its one mention stands beside the no-difference sentence.
- `check_numbers.py`: APPROX 0. The new CHOICE and VALUE hits were read one by one: quantifiers such as "four values" and "at one place", X4's two values shown to 7 digits, and R = 0 on the per-whole reading.

**Unchanged words of the first version that hold a listed word** (not touched, for the controller):
- line 19: the author's own words in msg_925;
- lines 19 and 20: the controller's headers quoting the session's lines;
- line 278: a document id;
- line 299: the textbook's own word for its carrier of energy, in quotation marks, on the comparison side, which the check passed.

**Listed for the controller, nothing asked.** The author's name for the bridge, f · dr, is kept. In the bridge its integrand is the clock-rate gradient a_f, which is not a force by msg_925. Section 4 of the derivation says so.

## 6. For the author

- Like charges repelling and opposite charges attracting is exactly the statement that the part of a charge's offset that flips when either charge flips beats each of four sums of the other parts. With other charged bodies around, the pair's observation reads: reversing b's charge moves a toward b exactly when the pair turns from like to opposite.
- The word force now means only the offset of the centre of the density, as you define it. The clock-rate gradient that holds an observer on a platform is derived here from conservation and is not a force, and wherever it is the same across a charge, an inverse-square gradient never gives an inverse-square offset per collapse.
- Opposite charges attract and like charges repel, as observed. What makes the sign table come out that way is not yet understood, since the electric entries on file fix neither row on route (a), and that is never a conflict with the observation.
