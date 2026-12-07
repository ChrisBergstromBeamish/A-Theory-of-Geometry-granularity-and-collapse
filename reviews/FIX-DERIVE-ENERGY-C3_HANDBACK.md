# FIX-DERIVE-ENERGY-C3 · hand-back

**State:** DONE, Sunday 6 December 2026, 01:15 to 01:28 PST (by `date`). Model opus, effort xhigh.

**Files.**
- Derivation, corrected: `T\docs\attr-amount-of-energy\derive\DERIVE-ENERGY-C3.md` (332 lines before, 392 after).
- Backup, made first: `T\docs\attr-amount-of-energy\derive\DERIVE-ENERGY-C3.md.before_fix` (byte-identical copy, checked with `cmp`).
- Check applied: `T\docs\attr-amount-of-energy\reviews\CHECK-DERIVE-ENERGY-C3.md` (not edited); the checker's Lean `LEAN\patterns_codex2\check_derive_energy_c3\CheckEnergyC3.lean` read, not edited.
- The fixer's checks of what the fix adds beyond the check: `T\reviews\FIX-DERIVE-ENERGY-C3_work\fix_c3_checks.py` with `fix_c3_checks_output.txt`: F1 to F7, ALL CHECKS PASS (sympy exact; mpmath at 60 digits; `python -I -B -X utf8`).
- Nothing else edited: no spec, no Lean in any root, no review, no page.

## 1. The 18 corrections, each applied in the checker's words

Every place carries a note *[Fix CC-n: what changed. Why: ...]* (rule 9).

| # | Place in DERIVE-ENERGY-C3 | Applied |
|---|---|---|
| CC-1 | section 1 (new row CARRIED); section 2 "The one function"; 2a; "Unreviewed laws"; step 9 table | the premise named; 2a reads "H, P, and their derivatives in V along CARRIED" |
| CC-2 | section 1 (new row M-4); section 2 "No place singled out" | M-4 labelled; CS-P11 IMPORT, carrying A3-M through SR-L19; common factor only |
| CC-3 | step 5 after (5a) to (5d); 5.3 | χ = 1/C² from VAR's normalization (U-MOM); one speed decides nothing for free χ; two speeds give S_off = 0 (`inertia_clause_two_speeds`) |
| CC-4 | section 0 item 5; (7b); (7e); section 10 item 4 | the signed sentence stated on the two clocks and the one-sided class (`signed_one_sided`), with the N-clock counterexample (binding's δ = 0, two positive stores off) |
| CC-5 | step 8 heading, new (8e′), the paragraph after it; section 0 item 6; G3 | any two nonzero entries of any signs (`nonempty_any_two_nonzero`); one positive store and a binding suffice, on one side |
| CC-6 | new (6d); (8c); section 0 items 4 and 6; new row and law INV-STORE | `invariant_store_C3` with `invariant_one_side`, `store_invariant_iff`, `slow_store_off_invariant`; "C3-X is a counterexample to SA-5 for the whole ⟹ C3, not to SA-5 for the whole and for each store ⟹ C3" |
| CC-7 | section 0 item 7; 5.2 heading and paragraph; 5.6; law list A3-M; section 6; G7; section 10 item 1 | "A3" scoped to A3-E, A3-P with (L) (A-1 to A-3, S-H, S-I, REG), A-2, O-MERGE, O-MOTION, O-GLANCE; A3M-X fails A3.3's clause for an observer in motion, which rests on A3-M through CS-P11; A3-M stays UNTRACED |
| CC-8 | C3 (f) | both sides of the centre's clock |
| CC-9 | C3 (e) | the ratio form (`ratio_dichotomy`), which drops "every clock reads the laboratory's rate at rest" (GR3-REST); the printed (e) is its instance k0 = 1 |
| CC-10 | C3 new (g); C3-T (h) | `signed_one_sided` frozen in C3; C3-T (h) its instance |
| CC-11 | C3-X (e), new (f) | `nonempty_any_two_nonzero`; `slow_store_off_invariant` |
| CC-12 | A3M-X | premises met and the one not met named, as CC-7 |
| CC-13 | C3 (b), new (b′) | (b) named as the algebra after ∂L/∂ẏᵢ = Dᵢ; that step offered as (b′) |
| CC-14 | section 6, GR3 bullet; section 0 item 8 | "Which half" (motion half; the half at rest inside A3.2 by SA-4's row); the exact claim and its premises (γ-STORE, VAR, CARRIED only); stores off their invariants on C3-X; the deciding observation |
| CC-15 | law list | CS-P11 |
| CC-16 | section 7, "Words" | χᵢ is "the index χᵢ" or "coefficient" in the frozen statements; the scratch docstrings are not edited (no Lean edits allowed) |
| CC-17 | section 10, "For the alignment pass" | listed in the checker's words; `space-inertia` SPEC not edited |
| CC-18 | section 10 and (7f) | listed; C2's card not edited |

Also from the check: its section 5 table (every place that rests on NONNEG-BIND, and what holds there) is copied into the new (7f); n7 to n9 into section 9; its "For the author" items 1 to 3 into section 10 items 5 to 7; G7, G8, G10 updated; its unfounded-objections list is referenced from section 10.

## 2. The brief's named items

- **`invariant_store_C3`:** added as (6d), section 0 item 4, C3 (h).
- **The rule-8 claim on GR3:** sharpened in section 6 and section 0 item 8. The deciding observation: reading single stores of a moving whole and their invariants (DO-7).
- **C3-X widened** to any two nonzero entries, of any signs.
- **The false sentence** ("if the binding rides the clock, every positive store does too"): stated on the two clocks and the one-sided class, with the N-clock counterexample.
- **A3M-X:** the scope of "A3" is named; A3-M stays UNTRACED.
- **NONNEG-BIND:** the checker's list of places is in (7f).
- **The freeze:** C3 (f) has both sides; C3 (e) is in the ratio form without GR3-REST.

## 3. Where the fixer went past or corrected the words it was given (each marked "the fixer's" in the text; not yet independently checked)

1. **The brief's sentence "GR3 can fail store by store only where a store's own invariant breaks" is true only at a stated scope.** It holds with every entry positive, or with every negative entry on the centre's clock (`invariant_store_C3`; `invariant_one_side` with `signed_one_sided`). It is false in (7c). In (7c), on the two clocks, a positive store and the binding of equal size sit on the laboratory's clock. Each keeps its own invariant, because both q and the laboratory's clock keep it (F4). GR3 fails for both at every V ≠ 0, and the whole still obeys SA-5 at every velocity (F5). In that case the invariant does not decide, but a single store's own momentum does (Pᵢ = 0 against γeᵢV/C²), and so does its laboratory phase rate. The text states the sentence at its true scope and names this edge.
2. **The same condition is added to the check's "For the author" item 2.** The check wrote "a whole that obeys it has every positive store on its centre's clock". Without "every entry positive, or every negative entry on the clock" that sentence is false, by the same (7c) case.
3. **The brief's "every store in C3-X breaks that invariant" is now proved exactly (new (8f)).** The checker had proved the slower half and only sampled the faster half (its n9). The new identity, with q = q(X), is: (kᵢ − dkᵢ(X)(X))² − C²‖dkᵢ‖² − 1 = δᵢ(1 − q)[2 + δᵢ(1 − q − q² − q³)]. For |δᵢ| ≤ 1 the bracket is positive. So at every X ≠ 0 below C, a store keeps its own invariant exactly when δᵢ = 0. Checks: F1 to F3, sympy exact, plus 400 members in three components at 60 digits. It is offered for the freeze as C3-X (g). No Lean is written for it.
4. **C3-X (f) needs one more hypothesis than CC-11 printed:** −1 ≤ δᵢ. `slow_store_off_invariant` needs the clock to run forward (k > 0), and (c) gives that only for δᵢ ≥ −1.
5. **C3 (g′) is offered:** the "no faster" side of `signed_one_sided`, so that (g) is not weaker than (f) in its sides. It has the same proof with the inequalities reversed, and is in no scratch file.
6. **One phrase changed in (b′):** "the chain rule" became "the derivative of the composition" (`check_words.py` flags "rule").

## 4. Checks run

- `fix_c3_checks.py`: F1 to F7 PASS. F1 is the (8f) identity. F2 is the bracket's sign. F3 tests 400 members in three components, with the gradient checked by a central difference. F4 shows that both of the SPEC's clocks keep the per-store invariant. F5 is the (7c) case. F6 is CC-4's N-clock counterexample. F7 is CC-5's one-sided case.
- `project\tools\check_words.py` on the fixed file: 22 hits, every one a name of a working rule ("rule 8", "rule 9", "rule 11", "rule-8 item"). The file had 5 such names before the fix; the new ones are in the rule-9 notes.
- `check_numbers.py`: CHOICE hits name the SPEC's two-clock family, "three objects" and "one observer". VALUE hits are file versions (v0.6, v0.1), the card test and 0.9C. None is new in kind.

## 5. Rule 9

Nothing is weakened. Two sentences that were false as written are corrected to their true scope:
- CC-4: the signed sentence.
- CC-5: "a single store cannot balance itself".

One statement is corrected upward: CC-5. One result is added: CC-6. The freeze is strengthened: CC-8 to CC-11. Unlabelled premises are now named: CC-1, CC-2, CC-7, CC-15. Of the fixer's items in section 3, items 1 and 2 correct sentences to their true scope, and item 3 turns a sampled statement into one proved exactly.

Unreviewed laws and imports that the added results rest on:
- INV-STORE: SA-5 for each store, which carries A3-M for each store; UNTRACED.
- γ-STORE: UNTRACED.
- VAR: IMPORT.
- CARRIED: HYPOTHESIS.

**Not done (outside the brief):**
- No Lean is written.
- C3 (b′), C3 (g′) and C3-X (g) wait for the writer.
- CC-17 and CC-18 wait for the alignment pass.
