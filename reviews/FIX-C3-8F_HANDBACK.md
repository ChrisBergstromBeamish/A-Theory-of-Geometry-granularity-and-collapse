# FIX-C3-8F · Hand-back: the check of (8f) applied to DERIVE-ENERGY-C3

**State (Sunday 6 December 2026, 01:51 to 02:03 PST, by `date`).** DONE. Model opus. Read first: `PHYSICS_RULES.md` (rules 7 to 14), `PROOF_GATE.md`, `GR_PROMPT.md` (rule 13); the derivation as fixed (393 lines); `reviews\CHECK-C3-8F.md`; the checker's `CheckC38f.lean`, its `check_c3_8f_output.txt` and `compile.log`. Changed: `docs\attr-amount-of-energy\derive\DERIVE-ENERGY-C3.md` only, besides this hand-back, my work folder and my Lean folder. No other file is edited. No `lake build`; nothing written in `patterns`, `patterns_codex` or `gemini`.

## Files

- **The derivation:** `TR\docs\attr-amount-of-energy\derive\DERIVE-ENERGY-C3.md`.
- **Backups:** `derive\DERIVE-ENERGY-C3.md.before_fix8f`; `derive\scripts\DeriveEnergyC3Scratch.lean.before_fix8f` and `derive\scripts\InertiaClauseScratch.lean.before_fix8f` (identical to the current files: no scratch statement changes).
- **Text checks:** `theory_repo\reviews\FIX-C3-8F_work\fix_c3_8f_checks.py`, output `fix_c3_8f_checks_output.txt`, ALL CHECKS PASS (run `python -I -B -X utf8 fix_c3_8f_checks.py`).
- **Lean:** `LEAN\patterns_codex2\fix_c3_8f\` (`FixC38f.lean`, `DeriveEnergyC3Scratch.lean`, two compile logs); copies of `FixC38f.lean` and both logs in `theory_repo\reviews\FIX-C3-8F_work\`.

## 1. Each correction and its place

Every new text is the checker's, word for word, with one amendment (C8F-4, below). Each carries a note at its place: *[Fix C8F-n (FIX-C3-8F): what was claimed, what stands, why]*.

| Id | Place in the derivation | What changed | Wider or narrower |
|---|---|---|---|
| C8F-1 | Step 8, (8f), the bold heading | eᵢ ≠ 0 added; the identity's range −2 ≤ δᵢ ≤ 1 stated, exact | eᵢ ≠ 0 narrower (rule 9); the range wider (`c3x_g_sharp`, `store_8f`, `bound_needed`) |
| C8F-2 | (8f), the paragraph after the identity | eᵢ ≠ 0; a store of zero energy keeps 0 = 0; the bracket at δᵢ = 1 and −2; the exact range; the two witnesses; the Lean names | as C8F-1 |
| C8F-3 | Section 0 item 6; the state line | eᵢ ≠ 0 (item 6's class is already −1 ≤ δᵢ ≤ 1); in the state line, the bound and eᵢ ≠ 0 | narrower (rule 9) |
| C8F-4 | Section 0 item 8, two changes | the exact scope (`invariant_signed_dichotomy`); "on C3-X" bounded; the negative claim narrowed to "a positive entry and a negative entry both ride off" | scope wider; bound and negative claim narrower |
| C8F-5 | Section 6, "Exactly where GR3 can fail store by store", three changes | the same three, with the equal-size remark (K6c) | as C8F-4 |
| C8F-6 | Section 6, "What could decide" | the exact scope; the bound; a store's own momentum decides on N clocks wherever its invariant holds; a store's own pair decides in every case with eᵢ ≠ 0 | scope and momentum wider; bound narrower |
| C8F-7 | Section 9, n1 | the exact scope; for a store of zero energy only its laboratory phase rate decides | positive claim wider; negative claim narrower |
| C8F-8 | Section 9, n9 | eᵢ ≠ 0 and −2 ≤ δᵢ ≤ 1; the one-speed edge outside it; proved in the check's Lean | bound narrower; exact algebra to Lean, wider |
| C8F-9 | Section 10 item 6, two changes, and the optional widening of its first sentence (applied, since the brief asks for the exact form in "For the author") | the bound and eᵢ ≠ 0; the negative claim; the first sentence's condition becomes "unless a positive entry and a negative entry both ride off the centre's clock" | as C8F-4 |
| C8F-10 | Section 7, card C3-X: (g), the new (g′), the pseudo code, the "Scratch" line | (g) on −2 ≤ δᵢ ≤ 1 with HasFDerivAt part of the statement; (g′) where the range stops; `identity_8f` carried into the card ("both rest on step 8 (8f) ... (`identity_8f`)") | wider (G6) |
| C8F-11 | Section 7, card C3-X: (f) kept as printed (named `c3x_f`); (f′) added; the reason in (f)'s fix note replaced | the exact bound −2 ≤ δᵢ; the edge is \|kᵢ\| < q, not kᵢ > 0 | wider |
| C8F-12 | Step 8, (8c) | eᵢ ≠ 0, "(and runs forward)" | narrower (rule 9) |

**The amendment.** C8F-4's new text said "So GR3 can fail store by store only where a store's own invariant breaks, unless ...". For a store of zero energy that is false as written: it keeps 0 = 0 on every clock and adds nothing to K, so GR3 can fail for it while every invariant holds (`zero_store_keeps`). I used the check's own words from C8F-5, "GR3 can fail for a store of nonzero energy". The note at item 8 says so, and the script checks the amended form.

**Beyond the twelve** (each marked *[Fix FIX-C3-8F ...]* at its place):
- **Step 8, after (8e′).** The sentence "Its stores off the centre's clock break their own invariants (8f), so it is not a counterexample to C3 under INV-STORE (6d)" carried the same unbounded claim. The check's list does not name it. Its first clause now has eᵢ ≠ 0 and −2 ≤ δᵢ ≤ 1. Its conclusion stands for every member, whatever δ, on (6d) and (7b), which hold on every family. With these, the unbounded wording is corrected in every place it stood: the state line, item 8, the two places in section 6, n9, item 6 of section 10, and this sentence.
- **(7c)'s earlier fix note** called (7c) "its exact edge". (7c) is an instance of the edge (the second branch of `invariant_signed_dichotomy`), not the whole of it.
- **The exact scope, everywhere the brief names.** It now stands in section 6, "Where it stops holding", widened. It stands in the INV-STORE premise row, the INV-STORE law row and the paragraph of unreviewed laws. Those rows also note that NONNEG-BIND is not load bearing for the exact scope.
- **Card C3 (h) (the brief's item 3).** `invariant_signed_dichotomy` is on the card, in its signed form, with entries of any sign. The printed (h) is its instance with every entry positive (`c3h_instance`), so the general statement replaces the instance rather than adding to it, as CC-9 and CC-10 did. Its pseudo code and test line are updated. N stays 3.
- **Section 7 and section 8.**
  - The opening sentence of section 7 now names two lines "in no scratch" (C3 (b′), C3 (g′)), not three.
  - The C3-X freeze line reads "(f′), (g) and (g′) after the writer proves them".
  - G8 and G10 report this check and fix.
- **Elsewhere.** A new n10 (from the check's section 6), the rule 9 paragraph of section 10, section 11 and the state line.

**Cited by name and file.** `identity_8f` and `invariant_signed_dichotomy`, in CHECK-C3-8F's `CheckC38f.lean` (`LEAN\patterns_codex2\check_c3_8f\`, copy in `reviews\check_c3_8f_scripts\`).
- `identity_8f`: (8f) heading note, C8F-2, n9, C3-X (g).
- `invariant_signed_dichotomy`: section 0 item 8, section 6 (three places), n1, section 10 item 6, the premise and law rows, C3 (h).

## 2. The rule 9 list

**Narrowed.** Each is a sentence false as written, corrected to its true scope. None assumes a premise of general relativity: each follows from the mathematics of (8f) and of the dichotomy, and the burden on GR3 is unchanged.
1. **eᵢ ≠ 0** is added wherever every store off the centre's clock was said to break its own invariant.
   - Where: C8F-1, C8F-2, C8F-3, C8F-8, C8F-9, C8F-12, and step 8 after (8e′).
   - Why: a store of zero energy keeps 0 = 0 on every clock (`zero_store_keeps`, K4).
2. **The bound −2 ≤ δᵢ ≤ 1** is added where "on C3-X" stood with no bound.
   - Where: the state line, C8F-4, C8F-5, C8F-6, C8F-8, C8F-9, and step 8 after (8e′).
   - Why: for every δᵢ > 1 and every δᵢ < −2, a store off the centre's clock keeps its invariant at exactly one speed (`bound_needed`).
3. **"Where a negative entry rides off the centre's clock, the invariants can all hold / do not decide"** is narrowed to "where a positive entry and a negative entry both ride off it".
   - Where: C8F-4 to C8F-7, C8F-9.
   - Why: with every positive entry on the clock and a negative entry off it, the invariants cannot all hold.
4. **"(7c) is the exact edge"** is narrowed to "an instance of the edge".
5. **"GR3 can fail store by store"** in item 8 reads "for a store of nonzero energy". Why: stores of zero energy (the amendment above).

**Strengthened.**
- (8f)'s range, to −2 ≤ δᵢ ≤ 1, exact (`c3x_g_sharp`, `bound_needed`).
- (f)'s bound, to −2 ≤ δᵢ, exact ((f′), `c3x_f_sharp`).
- The scope in which the stores' own invariants decide: every whole, unless a positive entry and a negative entry both ride off the centre's clock (`invariant_signed_dichotomy`). This covers every one-signed whole and every whole whose entries of one sign all ride the centre's clock. It is in section 0 item 8, section 6, n1, section 10 item 6, the premise and law rows, and C3 (h).
- The reach of a store's own momentum, to N clocks wherever its invariant holds (`invariant_one_side`).
- (8f), from exact algebra to Lean (`identity_8f`, with `kx_hasFDerivAt`).

Nothing is left out.

**Numbers, flagged to the author under G3 (proof gate, point 6).** The check's words carry three exact witnesses.
- **δᵢ = 250/119 at ‖X‖ = 3C/5, and δᵢ = −2197/451 at ‖X‖ = 12C/13** (in C8F-2). These are instances of the general `bound_needed` and are not load bearing.
- **δᵢ = −5** (in C3-X (f′) and in (f)'s fix note). It is one witness in Lean (`f_needs_lower_bound`). The failure of (f) for every δᵢ < −2 is in words only (the check's section 2).
- **What would carry the δᵢ < −2 failure in the general case** (not written: no new proof without the gate).
  - Take c = sX/‖X‖. Then (k − s‖X‖)² − C²s² = 1 is a quadratic in s with discriminant 4C²(k² − q²).
  - So some c keeps the invariant exactly when \|k\| ≥ q.
  - For δᵢ < −2 this holds at every speed with q ≤ 1 + 2/δᵢ.
  - My script checks both in exact arithmetic (T5).

## 3. The Lean result

- **The deriver's scratch is unchanged.** No correction changes one of its statements.
  - `both_sides_class` (c) keeps −1 ≤ δᵢ ≤ 1 for 0 < kᵢ ≤ 1. That range is exact there: for −2 ≤ δᵢ < −1, kᵢ < 0 near the speed C.
  - C3-X (f) and (g) were never in the deriver's scratch.
- **What I compiled.** Run from `LEAN\patterns_codex2\fix_c3_8f\`, with `lake -d LEAN\patterns_codex2 env lean FixC38f.lean` and `lake -d LEAN\patterns_codex2 env lean DeriveEnergyC3Scratch.lean`.
  - `FixC38f.lean` holds the checker's 15 statements, verbatim, and two instance checks:
    - `c3h_instance`: the printed C3 (h) follows from `invariant_signed_dichotomy` with every entry positive.
    - `negatives_on_instance`: the same with every negative entry on the centre's clock.
  - These two confirm the instance sentences I wrote. They are not offered as new proofs (G2, G7; N stays 3).
  - `DeriveEnergyC3Scratch.lean` is a byte-identical copy of the deriver's file.
- **Result.** Both exit 0, with no error and no `sorry`; there are warnings only (deprecated names, unused section variables).
  - `FixC38f.lean`: 17 statements. `DeriveEnergyC3Scratch.lean`: 18.
  - `#print axioms`: every statement depends on `propext`, `Classical.choice` and `Quot.sound` only.
- **Not compiled:** `InertiaClauseScratch.lean`. Its root is the `gemini` folder, and no correction touches it. It is backed up only.

## 4. For the author (nothing to answer)

**The exact GR3 sentence, in plain words, at full strength.** GR3's motion half says that every store of a moving body runs on the one clock of its centre. Nothing the whole body shows decides it: every reading of the whole (energy, momentum, inertia, invariant) sees the stores' clocks only through the one sum Σᵢ eᵢkᵢ. The stores themselves decide it.

If every store of nonzero energy, read alone, keeps special relativity's invariant on a clock that runs forward, and the whole has special relativity's energy, then one of two things holds:
- either every store of nonzero energy runs on the centre's clock, in its rate and in its change with speed;
- or a positive entry and a negative entry (a binding) both run faster than the centre's clock.

So, while the whole looks exactly like special relativity's body, GR3 can fail for a store of nonzero energy only where that store's own invariant breaks, or where a positive entry and a negative entry both ride off the centre's clock. The second case happens, with special relativity's full pair at every speed ((7c)). A store of zero energy is seen by no reading of energy and momentum at all.

On the counterexample class C3-X:
- for −2 ≤ δᵢ ≤ 1, every store of nonzero energy off the centre's clock breaks its own invariant at every nonzero speed;
- outside that range, such a store keeps its invariant at exactly one speed.

**What would decide.** Reading single stores of a moving whole (DO-7; none on file):
- a store's own energy and momentum together, which give its clock exactly: kᵢ(V) = (Hᵢ − Pᵢ(V))/eᵢ and dkᵢ(V) = −Pᵢ/eᵢ, for eᵢ ≠ 0;
- where its invariant holds, its momentum alone: Pᵢ = γeᵢV/C² exactly when it rides the centre's clock;
- in every case, a store of zero energy included, its laboratory phase rate kᵢ(V)ωᵢ against q(V).

**The burden.** General relativity writes GR3 for every body as a premise, and the burden is on that premise. Where GR3's motion half is derived here, it rests on:
- INV-STORE (SA-5 for each store: A3-M for each store, UNTRACED);
- H-SA5 (A3-M, UNTRACED);
- γ-STORE (UNTRACED);
- VAR (IMPORT).

This fix adds no law and no import.

**Not yet understood** (exact; nothing offered to close it):
- whether the store model has stores of zero own energy (n10);
- the equal size of the two entries off the clock, which has its proof in words and K6c, and no Lean;
- the failure of (f) for every δᵢ < −2, which is in words only.

**For the alignment pass, not touched.**
- CC-16 still stands: the scratch Lean's docstrings use a listed word for χᵢ. That file is not edited, because no correction of this check changes a scratch statement.
- Listed words already in the derivation before this fix, unchanged:
  - three in the author's own words (msg_1008) and one in a quoted v0.6 entry name;
  - one in (7f), "not ... by A3.1";
  - one in G2's catalog search phrase.
