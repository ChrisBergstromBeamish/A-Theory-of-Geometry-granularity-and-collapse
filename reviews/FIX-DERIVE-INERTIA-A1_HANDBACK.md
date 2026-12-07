# FIX-DERIVE-INERTIA-A1 · Hand-back: the check of DERIVE-INERTIA-A1 applied

**State (Sunday 6 December 2026, 02:04 to 02:20 PST, by `date`).** DONE. Model opus. Read first: `PHYSICS_RULES.md` (rules 7 to 14), `PROOF_GATE.md`, `GR_PROMPT.md` (rule 13); the derivation; `reviews\CHECK-DERIVE-INERTIA-A1.md` (all 344 lines); the checker's `CheckInertiaA1.lean`, `LEAN_PATH.txt` and `compile.log`; `DERIVE-ENERGY-C3.md` (state line, section 0 item 8, the INV-STORE rows) and `CHECK-C3-8F.md` (verdicts, section 2, C8F-4, C8F-5); `CHECK-DERIVE-ENERGY-C3.md`, section 4, line 107 (for CI-12). Changed: `docs\space-inertia\derive\DERIVE-INERTIA-A1.md`; two docstring lines of the working scratch Lean (both copies); besides these, only this hand-back, my work folder and my Lean folder. `SPEC.md` is not edited (SHA-256 `10316fa65f84ad2f8a01e631c4be5032f1cfabeb6bfb55ec069e9cf4e69fcff3`, c3 still on its list (c)). No `lake`, no `lake build`; nothing written in `patterns`, `patterns_codex` or `gemini`.

## Files

- **The derivation:** `TR\docs\space-inertia\derive\DERIVE-INERTIA-A1.md`.
- **Backups:** `derive\DERIVE-INERTIA-A1.md.before_fix`; `derive\scripts\DeriveInertiaA1Scratch.lean.before_fix`; `LEAN\patterns_codex2\derive_inertia_a1\DeriveInertiaA1Scratch.lean.before_fix` (both SHA-256 `67f3c92f932a01074b083a1e700272e135915ebe4151ab2f60e2ac122547fec4`, the hash the derivation and the check give).
- **Text checks:** `theory_repo\reviews\FIX-DERIVE-INERTIA-A1_work\fix_inertia_a1_checks.py`, output `fix_inertia_a1_checks_output.txt`, ALL CHECKS PASS (run `python -I -B -X utf8 fix_inertia_a1_checks.py`).
- **Lean:** `LEAN\patterns_codex2\fix_derive_inertia_a1\` (`FixInertiaA1.lean`, `DeriveInertiaA1Scratch.lean`, `LEAN_PATH.txt`, `compile.log`, `compile_DeriveInertiaA1Scratch.log`); copies in `theory_repo\reviews\FIX-DERIVE-INERTIA-A1_work\`.

## 1. Each correction and its place

Every new text is the checker's, word for word (the script's T0 finds each one in the check). Each carries a note at its place: *[Fix CI-n (FIX-DERIVE-INERTIA-A1): what was claimed, what stands, why]*; the edits they make necessary elsewhere are marked "consequential".

| Id | Place in the derivation | What changed |
|---|---|---|
| Main finding | Section 0 item 5; G-3's note | "The substitution k = f/γ(V/f) is exact. Every hypothesis of `moving_observer_reads` is met at every place the derivation claims, and both directions hold. Card c3 is not needed, and removing it drops no result", citing the check (verdict 1, tests 1, 2, 4) and `clock_iff_speed` |
| CI-1 | Section 0 item 3; step 4, (R2, R3) and the third bullet; section 4 (iii); G-1's new text; G-2; section 8 G6. A note at the library's quotation (section 0, the setup), which stays word for word; a note at step 4's "Scratch Lean" line; the docstring of `readings_at_rate_f` (iv) | H_A = fγ(u)E₀ for every sign; the root form f√(E₀² + C²‖p‖²) for E₀ ≥ 0, and −f√(…) for E₀ < 0 |
| CI-2 | Section 0 item 7; section 6, motion half and "What could decide"; G-6; section 10's rule 9 paragraph. Consequential: item 7's deciders; step 5 (the dichotomy at rate f); section 4 (iv) | The exact scope, `invariant_signed_dichotomy` (CHECK-C3-8F): the stores' own invariants decide for every store of nonzero energy unless a positive entry and a negative entry both ride off the centre's clock; "where a negative entry rides off" is false as a universal; the deciders widened to a store's own pair |
| CI-3 | Step 3, the `ClockOnPlatform` sentence; section 4 (i) | (N) at V = 0 gives the rate that `ClockOnPlatform` names as a3's target; that a whole's own clock keeps it is n3 |
| CI-4 | Premise rows K-CLASS and M-4; step 7 (b), two places; n2. Consequential: section 0 item 6; step 3 at the `ClockOnPlatform` sentence (the brief's item); section 6, GR-MET's decider; section 10 (5) | K-CLASS is also the class of M-4's own reading; outside it M-4's number with the platform's own speed reading is k_J/(1 − β/(C²f²)), not the whole's dτ/dt = k_J; the class outside is a description with a joining term, whether or not it changes in time |
| CI-5 | Premise rows M-4 (SR-1's anchors in full) and SA-5 (S-I); the line of unreviewed laws; n4; G-4. Consequential: a law-list bullet for S-H and S-I | SR-1's anchors as `Circumstances.lean` prints them |
| CI-6 | Premise table, a new row S1 after SA-4 | u = f⁻¹V: DERIVED from SA-4 and the definition of a velocity reading, on K-CLASS |
| CI-7 | Step 5's conversion sentence. Consequential: section 0 item 4 | Energies carry f, momenta none, velocities f, inertia 1/f; mixed statements carry the matching powers |
| CI-8 | Step 5, the C3-X bullet; section 6, the motion half | (8f) with eᵢ ≠ 0 and −2 ≤ δᵢ ≤ 1; `bound_needed` outside |
| CI-9 | Step 7 (a). Consequential: section 0 item 6; step 2; n1 | For real f < 0 the substitution gives −k; for complex f the sign depends on the branch; none of it is a reading |
| CI-10 | Section 6, a new bullet after GR-MET. Consequential: section 0 item 7 | One clock rate per event: where it stops holding, and what would decide |
| CI-11 | Step 3; G8's note | The check's second form: "whose computation is an instance of (W)"; T stays 0 |
| CI-12 | Section 6, the rest half; the rule 9 list | "excluded" became "touched", the C3 check's own word |
| CI-13 | Section 7, a paragraph for a Lean writer; the docstring of `clock_substitution` | The docstring line, not the hypothesis (see section 3) |
| CI-14 | Section 4 (ii); section 10 (7) | The label FOLLOWS on M-4's labels; what the joint check leaves |
| CI-15 | Section 10 (9) | For the controller; nothing changes in the derivation |

**Choices and adaptations, each said at its place.**
- **CI-11:** of the check's two forms I took the second (the number leaves the text). Reason: the author's words "My expectation is we will ONLY include specific toy calculations of worked examples once the thoery is completed." (msg_1184; PROOF_GATE.md; the SPEC's d2 cites them too). The first form would have put a toy calculation in the text and needed his notice. The line carried nothing. The recomputation stays a test in the script.
- **CI-8 in section 6:** CI-2's new text there already carries the bound; CI-8's words are added as one more sentence right after it, word for word, so neither text is altered.
- **CI-13:** the docstring line only. The hypothesis `hV` would stop the checker's `substitution_beyond_C` from using `clock_substitution` past C.
- **Objections 8 to 13:** in the check's words, with "this check" written as its name.
- **The brief's item on CI-4:** the sentence "Outside K-CLASS ... the number f/γ in `moving_observer_reads` is not the whole's clock" stands at the `ClockOnPlatform` sentence (step 3), as the brief asks. CI-4's own places are the rows, step 7 (b) and n2.

**The checker's six Lean statements, carried in** (CHECK-DERIVE-INERTIA-A1's `CheckInertiaA1.lean`, `LEAN\patterns_codex2\check_derive_inertia_a1\`), cited by name and file in section 7:
- `clock_iff_speed`: step 2 and section 0 item 5 (both directions);
- `clock_sign_neg_f`: step 7 (a), n1 (CI-9);
- `root_form_negative`: section 0 item 3, step 4 (CI-1);
- `substitution_beyond_C`: section 7 (CI-13);
- `members_exist`: section 7 (emptiness);
- `div_energyFactor_eq`: section 7 (a step).

**The check's lists, added.**
- The unfounded objections 8 to 13 are in section 10, with the check's added answering places for 1, 3, 6 and 7.
- What is not yet understood (the check's section 16, items (1) to (4)) is merged into n1 to n4.

## 2. The rule 9 list

No result is narrowed below what the mathematics carries. Each correction restates a sentence at its true scope.

**Narrowed** (each was false as written, or stronger than its source):
1. **CI-1, the root form of H_A.**
   - Claimed: H_A = f√(E₀² + C²‖p‖²) for every rest energy.
   - What stands: the root form for E₀ ≥ 0, and −f√(…) for E₀ < 0. H_A = fγE₀ and its square hold for every sign.
   - Why: K6g, `root_form_negative`.
2. **CI-2, the GR3 clause.**
   - Claimed: "where a negative entry rides off the centre's clock, it can fail with every store's invariant kept", as a universal.
   - What stands: the clause holds where a positive entry and a negative entry both ride off the centre's clock.
   - Why: with every positive entry on the centre's clock and a negative entry off it, the invariants cannot all hold (`invariant_signed_dichotomy`, second branch empty; K8c).
3. **CI-2 and CI-8, "on C3-X every store off the centre's clock breaks it".**
   - What stands: every store of nonzero energy, with −2 ≤ δᵢ ≤ 1.
   - Why: `bound_needed`, `zero_store_keeps` (CHECK-C3-8F).
4. **CI-3, "`ClockOnPlatform` is the case V = 0 of (N)".**
   - What stands: (N) at V = 0 gives the rate that `ClockOnPlatform` names. That a whole's own clock keeps that rate is n3.
5. **CI-4, the class outside K-CLASS, "an arrangement that changes in time".**
   - What stands: a description with a term joining the time and a place, whether or not it changes in time.
   - Why: K4c, K4d. The GR-MET decider is brought to the same class.
6. **CI-12, "excluded" became "touched".**
   - What was claimed: the constant-ratio family is excluded by SA-4's row "GR3; OWN-1" wherever a store's own clock is a clock at that place.
   - What stands: it is touched by that row, which is the cited C3 check's own word.
   - Why: the exclusion would need the step from A3.2's one factor f for energies to a store's clock rate at rest. That step is derived neither in this derivation nor in the C3 check.
   - This one is weaker in wording than the sentence it replaces, because the stronger word is not derived on file. If it is derived later, the stronger word returns.

**Widened.**
- The GR3 scope (the dichotomy). It covers every whole whose nonzero entries all have one sign, and every whole whose entries of one sign all ride the centre's clock.
- The deciders: a store's own pair, in every case with eᵢ ≠ 0.
- Step 2, to both directions (`clock_iff_speed`).
- The sign for f < 0, now stated.
- One clock rate per event, now named in section 6.
- Section 4 (iv), now given the exact scope.

**Made exact, content unchanged.**
- CI-5: SR-1's anchors in full.
- CI-6: the row S1.
- CI-7: the powers of f.
- CI-14: the label FOLLOWS, and what the joint check leaves.

**Left the text, nothing lost.** CI-11: the computation at two chosen speeds; (W) stands for every pair of speeds.

Nothing is called "not shown" that the derivation derives. No premise of general relativity is assumed by any narrowing.

## 3. The Lean result

- **The working scratch:** two docstring lines changed, and no statement.
  - `clock_substitution`: CI-13's line.
  - `readings_at_rate_f` (iv): the sign of E₀ (CI-1).
  - New SHA-256 `7358b0892a9a2b4470e57b1519befe658bc5b19fd8ab9dee84036d7a26e75ed7`. `scripts\` and `derive_inertia_a1\` hold the same bytes.
- **The fix copy:** `fix_derive_inertia_a1\FixInertiaA1.lean`, SHA-256 `6dd16522c3d3801ccf941a38660c1d86673785045bd52ee5e64c7438f981de2f`.
  - It holds the corrected scratch's twelve statements, followed by the checker's block `CheckInertiaA1` byte for byte, and the checker's 18 `#print axioms` lines.
  - It differs from the checker's compiled `CheckInertiaA1.lean` in the two docstrings only (the script's T7).
- **How it was compiled, as the checker did it.**
  - In `LEAN\patterns_codex2\fix_derive_inertia_a1\`, from Git Bash:
    `LEAN_PATH="$(cat LEAN_PATH.txt)" HOME/.elan/toolchains/leanprover--lean4---v4.37.0-rc1/bin/lean.exe FixInertiaA1.lean > compile.log 2>&1`
  - `LEAN_PATH.txt` is the checker's file: gemini's built libraries and its packages' built libraries.
  - This only reads gemini. `Proofs.General.Motion` is built only there.
- **Result:** exit 0, no error, no `sorry`.
  - 18 statements, each printed with `propext`, `Classical.choice`, `Quot.sound` only.
  - 7 warnings: deprecated names and unused section variables, the same kinds as the checker's.
- **The corrected scratch alone,** compiled the same way (`compile_DeriveInertiaA1Scratch.log`): exit 0, its 8 printed statements on the same three axioms.

## 4. The SPEC edit for the queue (SERIES-ALIGN-11; not applied here)

File: `theory_repo\docs\space-inertia\SPEC.md` (SHA-256 above). Three replacements, each found exactly once.

1. The card, line 54.
   - Old: `- **c3 (conditional)** `centre_clock_at_rate_f`: only if a1 finds GEO-I-3's k or GEO.centre's H_A not a substitution into `moving_observer_reads`, A3.2 and SA-5. Claude (clock rates). Not freezable now.`
   - New: `- **c3 (not needed)** `centre_clock_at_rate_f`: its condition is not met. GEO-I-3's k is `moving_observer_reads`' f/γ(u) at u = f⁻¹V by substitution, and GEO.centre's H_A = f·γ(u)E₀ is A3.2 after SA-5 (DERIVE-INERTIA-A1 steps 2 and 4, G-3); removing c3 drops no result (CHECK-DERIVE-INERTIA-A1, test 4). Not written.`
   - If the alignment pass removes cards that are not written instead of keeping a line, the line is deleted; the G8 and list (c) lines below say why.
2. G8, line 57.
   - Old: `and c3 only if a1 needs it;`
   - New: `and c3 not needed (DERIVE-INERTIA-A1);`
   - These are G-3's words, "c3 not needed (DERIVE-INERTIA-A1)".
3. List (c), line 82.
   - Old: `- **(c) Lean to write, in order (2 + 1 conditional):** c2 (calls of `object-geometry` c6: queue R1; freeze with it); c1 (after T1); c3 only if a1 finds no substitution.`
   - New: `- **(c) Lean to write, in order (2):** c2 (calls of `object-geometry` c6: queue R1; freeze with it); c1 (after T1). c3 is not needed (DERIVE-INERTIA-A1, G-3; CHECK-DERIVE-INERTIA-A1, test 4).`

The derivation's G-1, G-2 (with CI-1's sign), G-4 (with CI-5's S-H and S-I) and G-5 also go to the SPEC and to the next library edition, as section 10 (3) of the derivation says.

## 5. For the controller

1. **M-4's pending review (CI-4).** The docstring of `moving_observer_reads` (`LEAN\gemini\Proofs\General\Motion.lean`, docstring lines 553 to 591) does not name K-CLASS.
   - K-CLASS is the class where its reading of fx/γ as P's clock rate in A's units holds.
   - Outside it, that reading misses dτ/dt by the factor (1 − β/(C²f²)) (K4d).
   - No Lean of M-4 is changed here.
2. **The SPEC edit** of section 4, for SERIES-ALIGN-11.
3. **The one joint check** (`space-flavour` a2 and its aliases). Place the answer with its holder, with CI-14's label (FOLLOWS on M-4's labels, not DERIVED on A3 alone) and what it leaves:
   - MX-P06;
   - one store carried by the whole;
   - the own time along a path (`space-flavour` c5);
   - every place outside K-CLASS, POS and BELOW-C.

   `pattern-flavour` a6's line "If so MX-P05 is DERIVED on A3" needs that label when it is aligned.
4. **CI-13,** for a Lean writer if the scratch is ever promoted (section 7 of the derivation).
5. **CI-15.** The phrase "c3 would have frozen to nothing" was in the brief, not in the derivation. Nothing changed.
6. **The text tools on the fixed derivation (`GR-Dec 3\project\tools\`).**
   - `check_words.py`: 14 hits, each the name of a working rule (rule 7, 8 or 9). The backup gives 6 with the same tool today (its own state line says 9).
   - `check_numbers.py`: APPROX 2 (both "No approximation") and VALUE 0. CHOICE 8:
     - general relativity's premises named on the comparison side ("one clock rate per event", "one metric", "one clock for every store");
     - the author's allowed three distance coordinates;
     - "both off the centre's clock", the second branch of the general dichotomy.
   - `theory_repo\tools\check_author_quotes.py` lists 94 passages it does not find (the backup: 58). The tool pairs every double quote in the file, so nested quotation marks shift its pairs. Every passage it lists is the library's, a SPEC's, a check's or a Lean docstring's, or a span between two unrelated quote marks.
   - The author's four quotations are checked directly by the script's T5, word for word against both archives of his messages:
     - msg_886, msg_888 and msg_938 in section 0;
     - msg_1184 in CI-11's note.
   - Every other quotation this fix added is checked against its source file.
7. **One listed word stands in the derivation, unchanged:** it is inside the author's own words in msg_938, quoted word for word in section 0, and it was there before this fix.

## 6. For the author (nothing to answer)

The clock the library wrote for a moving body at a place of clock rate f, √(f² − h(V, V)/C²), is exactly the clock of `moving_observer_reads` for the observer moving with the body. So the extra Lean card is not needed: the independent check agrees, and removing the card loses nothing.

General relativity's premise that every store of a body runs on one clock (GR3) stops holding wherever a positive store and a negative store (a binding) both run off the body's clock. There, every store can keep its own energy–momentum relation while the clocks differ, and only a single store's own momentum, or its laboratory phase rate, would decide. Everywhere else, every store of nonzero energy that keeps its own energy–momentum relation rides the body's clock, so its own readings decide it.

Its premise of one clock rate per event stops holding wherever two bodies pass one event at different speeds. Where the description joins time and place, the platform's reading and a metric give different clocks. Clocks carried at equal speeds along and against the joining term, compared in A's time, would decide. None of these readings is on file, and the burden is on general relativity's premises.
