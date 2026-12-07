STATE (Mon 7 Dec 2026, 05:19 PST by `date`): DONE. THEORY_COMMON read (with its read-first list: PREMISE_RULE, PROOF_GATE, the Iron Man protocol, WORDS and the Words of COMMON_RULES, the article template); GR_PROMPT.md read; PHYSICS_RULES.md (rules 7 to 14) and PROOF_GATE.md read whole. Every check below was run by me; every scratch compile exits 0. Next: the project manager applies R7G-01 to R7G-06 (comment only), decides R7G-07 (card text) and, with it, R7G-08; notes N7G-1 and N7G-2 go to the next freeze.

# REV-LEAN-7G: the independent review of LEAN-WRITER-7G (`ClockExists.lean`: row 434; `Span.lean`: rows 435, 436; R6G-01, R6G-02; `Proofs.lean`)

*One independent Claude reviewer, the 2026 Laptop, Monday 7 December 2026, 04:58 to 05:19 PST (by `date`). Template T5 of `specs\THEORY_STEP_BRIEFS.md` (series T3); model `GR-Dec 3\specs\REV-14_MESSAGE.md`; form `reviews\REV-LEAN-6G.md`. I did not write the Lean, the cards or the derivations. No sub-agents, no Codex, no `lake build`, no push. No root file, no FROZEN.json, no card and no page edited (root sha256 equal at start and end). TR = `TR\`. Scratch: `LEAN\gemini_scratch\rev_7g\` (Lean run with `lake env lean` from `LEAN\gemini`).*

*Read (about 330 kB; large files by headings and the lines used): the brief; THEORY_COMMON and its list; PHYSICS_RULES; PROOF_GATE; GR_PROMPT; PREMISE_RULE; T5 of THEORY_STEP_BRIEFS and T3 of SERIES_STAGE_BRIEFS; REV-14_MESSAGE; REV-LEAN-6G (whole); the writer's hand-back; ClockExists.lean and Span.lean whole; the ScaleRods and Proofs.lean diffs; cards R266 and R281 whole; DERIVE-CLOCK-EXIST sections 0, 2, 3, 4.5, 5 to 11; DERIVE-SPAN sections 2 to 9; CHECK-HOLD-G 1.3 to 1.8, 2.1 to 2.3; CHECK-FREEZE-7 and FREEZE-MERGE-7 (the R266, R281 lines); FROZEN.json rows 373, 386, 387, 434 to 436 (by script); `lapBeltrami`, `pd3` (CurvatureForm.lean:495, 511); `at_once_from_energy` (AtOnce.lean:484); `exists_across` (Scale.lean:954); PHYSICS_KNOWN_FALSE.md (its two entries).*

## 0. Verdict

**All three statements stand exactly as frozen, are true as written, compile on Lean's three standard axioms, and have members (mine) that meet every hypothesis. The proofs are whole. R6G-01 and R6G-02 are in exactly; `Proofs.lean` gains exactly the two imports. Six comment-only corrections (tested; no hash moves), one card text for the project manager with its paired docstring correction, and two stronger statements for the next freeze (compiled).**

| # | FROZEN row | Statement | Line | Verdict | Corrections |
|---|---|---|---|---|---|
| 1 | 434 (R266 (b)) | `Proofs.General.ClockExists.clock_class_needs_continuous_density` | 160 | **REVIEWED AFTER CORRECTION** | R7G-01 to R7G-04 |
| 2 | 435 (R281 (a)) | `Proofs.General.Span.span_every_direction` | 1334 | **REVIEWED AFTER CORRECTION** | R7G-05, R7G-06; R7G-07 (card) with R7G-08 |
| 3 | 436 (R281 (b)) | `Proofs.General.Span.span_confined_two_parts` | 1459 | **REVIEWED AFTER CORRECTION** | R7G-05 (the shared module header) |
| 4 | 386, 387 (R263) | R6G-02, R6G-01 in `ScaleRods.lean` | 7, 142 | **REVIEWED** | none |
| 5 | — | `Proofs.lean`, two new imports | 86, 87 | **REVIEWED** | none |

Totals: REVIEWED 2; REVIEWED AFTER CORRECTION 3; NOT REVIEWED 0. Weakening corrections: none. Gates: 434 GENERAL in its allowed case (three distance coordinates); 435 GENERAL; 436 GENERAL for its class. Proposed states: 434, 435, 436 `proved` → `reviewed` once their comment corrections are applied (no hash moves); 373, 386, 387 stay `reviewed`.

**(a) Unused hypotheses, settled.** Confirmed by reading and by compiling the proofs without them:
- Row 434 never uses `hC` (its one mention is `have _ := hC`). **N7G-1**, for the next freeze: the statement without `hC` and with `hG : G ≠ 0`. Two things make it so:
  - `G ≠ 0` is card (b)'s own input ("C ≠ 0, G ≠ 0").
  - `G ≠ 0` is needed: with `G = 0`, law (P) does not constrain `ρ`.

  Compiled as `Rev7G.clock_class_needs_continuous_density_strong`. The frozen text follows from it, and the form with no `hC` follows from the frozen text by a case split on `C`. A member outside the frozen class: `C = 0`, `G = −1`.
- Row 435 never uses `hOut` or `hpb`. **N7G-2**: the statement without both, compiled as `Rev7G.span_every_direction_strong`. That is the writer's proof with the two `have _ :=` lines removed. The frozen text follows from it. A member outside the frozen class: `Out = univ` and `pb = 0`, which is not in the conserved set.
- Exact texts: section 4.

**(b) The card corrections, R281 (a).** R7G-07 has seven parts (a to g):
- steps 1 and 3 to 6;
- the Mathlib lemmas line;
- a "Change, round 7" line.

They bring the card to the proof, each new step in the proof's own terms:
- the identity along circles in polynomial form, in place of analyticity;
- `exists_good_pair` inside the open part, in place of `p*`;
- `fwd`, `inv_boost`, the comparisons at σ = 0 and 3/5, and `pair_zero`;
- the polynomial in τ read at its two poles.

R7G-08 then puts the new steps word for word into the docstring (msg_1463). Apply it only together with R7G-07. The inputs, the output and part (b) do not change.

**(c) Rule 8 for R266 (b): no, the docstring was not at full strength.** It said: "It touches no premise of general relativity beyond the class of the clock rate: law (P) is a hypothesis here." DERIVE-CLOCK-EXIST point (c), checked in CHECK-HOLD-G 1.6 and fixed, carries more:
- it names **E1** (his one fixed number) and **E3** (clocks and rulers fixed only by a metric from field equations);
- within law (P), on rulers of the class, a zero clock rate occurs exactly when the amount is placed in A's units outside the image of A3.2's conversion;
- with A3.2 at every place, there is none (CE-1);
- his (70) reaches g₄₄ = 0 only past "in erster Näherung";
- the textbook zero surface needs rulers outside the class (E3, with E1 for α);
- the burden is on E1 and E3;
- the observation that could decide is named.

The sentence named none of this, so under rule 9 it left a result out. R7G-02 puts point (c) in full, in the derivation's words, into the module header. R7G-03 replaces the sentence. Together they say two further things:
- the theorem carries CE-2 (iii) only, and point (c) rests on CE-1, CE-3 and CE-4, none of them in Lean yet;
- nothing places a causal boundary.

## 1. Method

1. **Hash.** `tools\freeze_hash.py` was run as a program (`--json`, full and `--v1`) and also imported by path (`check_7g.py`, output `check_7g_out.json`). It was read against FROZEN.json (sha256 `b7a6a335…120c` when read; unchanged at the end).
   - Rows 434, 435, 436, 373, 386 and 387: `sha256_full` and `sha256` (v1) are equal. Each row's `statement` field stands in the file once, character for character, at the line the row places it (160, 1334, 1459, 104, 62, 173), and recomputes its own hash.
   - The definition blocks of `eps`, `vel` and `shell` (rows 435 and 436) each stand once and recompute.
   - The freeze source `FP7_R266.lean:63` holds the text exactly, and so do `FP7_R281.lean:30` and `:41`.
2. **Byte copies compiled** (`copies\`): exit 0, 0 errors and 0 warnings for each.
   - ClockExists: 09 s. Span: 32 s. ScaleRods: 09 s.
   - `Proofs.lean` (copy): exit 0, no output.
   - Each olean is newer than its source (ClockExists 04:51:30 against 04:51:07; Span 04:53:35 against 04:53:01; ScaleRods 04:54:05 against 04:05:06). So my witnesses use the placed declarations.
3. **Forbidden tokens in code** (comments stripped): no `sorry`, `admit`, `native_decide`, `axiom` declaration, `unsafe`, `implemented_by` or `private`. One `set_option linter.unusedSectionVars false` stands in Span.lean:45, with its reason in a comment: the frozen `variable` line carries `[FiniteDimensional ℝ E]`, which some lemmas do not use. It is a linter switch and touches no proof. FROZEN's module field does not name it; I list it for the record, and no correction follows.
4. **R6G-01, R6G-02.** `check_7g.py` applied REV-LEAN-6G's exact texts (`rev_6g\corrections_6g.json`) to the history copy (`GR\project\history\lean_before_LEAN-WRITER-7G_2026-12-07\ScaleRods.lean`, sha256 `e6aa8438…616b`, equal to its `SHA256_BEFORE.txt`).
   - Each old text was found once.
   - The result equals the root file byte for byte.
   - The hashes of 373, 386 and 387 are unchanged.
5. **`Proofs.lean`.** The root file equals its history copy plus `import Proofs.General.ClockExists` and `import Proofs.General.Span` (sha256 `261bd67d…` → `c546e553…`).
6. **Cards in docstrings.** Checked by script:
   - card R266 (b)'s four steps, card R281 (a)'s seven and card R281 (b)'s one line stand word for word, as one block in order, in their docstrings;
   - the departures from the card are stated in each docstring: (a) in "How this proof follows the card", (b) in "This proof follows the three steps", R266 (b) in "This proof follows the four steps".
7. **Members and stronger statements:** `Witness7G_clock.lean`, `Witness7G_span.lean`, exit 0 (section 2, section 4).
8. **Checks:** `check_words` 0 / 0 / 0 on the three root files. `check_numbers` FAILED 0 on ClockExists and Span; on ScaleRods, VALUE 1 is the false reading of `L = 1 + …` that REV-LEAN-6G settled. `check_L` REGION 0 (`checks_root_out.txt`).

## 2. Each statement

| Row | Against derivation and card | Proof | Gate (G3, G4, number test) | Member (mine, compiled) | Rule 8 |
|---|---|---|---|---|---|
| 434 | CE-2 (iii) (DERIVE-CLOCK-EXIST 4.5 step 15; section 8) in its every-place form, in three coordinates. The step is dimension-free; three is the allowed case. Against card (b): the same, except **G**: the card reads "C ≠ 0, G ≠ 0" and the frozen text reads `0 < G`, which is narrower. This entered with the checker's compiled card text (CHECK-HOLD-G `R266Card.lean`, the row's `check_in_sources`). FROZEN's "SAME as card (b)" missed it; R7G-04 states it. The derivation's a.e. wording ("not equal almost everywhere to a continuous function") follows by applying the theorem to the quotient. | Whole and sound; follows the card's four steps. Step 2: `hS`, `hI`, `hp`, `hg`. Step 3: `hL1`, `hL2`, and `hL`, which is exactly `lapBeltrami`'s definition (`(√det h)⁻¹ · Σᵢ pd3 (…) x i`). Step 4: the quotient and `linear_combination`. `hC` is unused. | GENERAL in its allowed case: every open `U`, every `f` of the class, every rulers, every `ρ`. `Fin 3` is the allowed case; 4π is the law's own constant; 1 and 2 are the derivatives the statement needs. No L. | (i) `U` = the open ball of radius 1, `f x = 1 + x₀²`, `h = 2·1`, `C = 3`, `G = 1/2`, `ρ` the quotient of law (P): a clock rate that is not constant, rulers that are not A's, a `U` that is not the whole grid. (ii) The writer's `U = univ`, `f = 1`, `h = 1`, `ρ = 0`, `C = G = 1`. | Not at full strength (point (c)); R7G-02 and R7G-03 |
| 435 | SPAN-G (a): the same. The Lean also admits `n = 0, 1`, where `hopen` and `hE` cannot both hold; that is vacuous and harmless. Card (a): the same statement. Steps 1 and 3 to 6 are proved another way, and stated so. | Whole and sound. `hOut` and `hpb` are unused. Every other hypothesis is used: `hd`, `hC`, `hμ`, `hE` (`exists_vel_ne`), `hopen`, `hcase` (`exists_good_pair`). | GENERAL: every `E` with finrank ≥ 2 and every `n` with 3 ≤ n or P ≠ 0. These thresholds come from the mathematics: (b) gives n = 2 with P = 0, and SPAN-G (c) gives d = 1. 3/5 is a value inside the argument. No L. | (i) The row's own case: `E = ℝ³`, `n = 2`, `C = 1`, `μ = (3/4, 3/4)`, `P = x1 ≠ 0`, `Etot = 2 > √(13/4)`, `Out` = the ball of radius 1 about the state, cut by the conserved set (an `Out` smaller than the conserved set). (ii) The writer's member (`n = 3`, `P = 0`, `Etot = 13/4`). | The theorem names the premise. The module header has no paragraph, and no observation is named: R7G-05 |
| 436 | SPAN-G (b), for d ≥ 2: the same. Card (b): the same. Step 3 uses an open part of the sphere (`sphere_patch_span`), as COL-OPEN gives, where the card says "the unit sphere spans E". The docstring states this. | Whole and sound. Every hypothesis is used: `hOut` and `hpb` in the first direction, `hE` for `ps 0 ≠ 0`, `hopen` in the second. | GENERAL for its class (n = 2 and P = 0 are the mathematics' exception) | `E = ℝ³`, unequal rest amounts `3/4`, `12/5`, state `(x1, −x1)`, `Etot = 77/20 > 63/20`, `Out` = the ball of radius 1/2 cut by the conserved set. `e₁ = 5/4` and `e₂ = 13/5` are read off. | As 435: R7G-05 |

**`#print axioms`** (byte copies, corrected copies, witnesses):
- Every declaration of ClockExists (7) and Span (36) and the three theorems of ScaleRods depend on `[propext, Classical.choice, Quot.sound]`, exactly. No `sorryAx`.
- Each of my 15 witness declarations depends on the same three.

**Docstrings read against the code.** Every docstring of the two new modules matches its code, except these places:
- ClockExists's header says "Five steps" and lists six lemmas (R7G-01).
- Row 434's Inputs line misquotes the card's G (R7G-04).
- Row 434's rule-8 sentence (R7G-03, with R7G-02).
- Row 435's "This is `at_once_from_energy`'s `hspan`". The `hspan` of AtOnce.lean:492 is over the global index of parts, with `z a = 0` off `K`. The card's Output keeps that qualifier ("With `Pi.single`-extension to the global index of parts"); the docstring dropped it (R7G-06).
- No rule-8 paragraph in either module header (R7G-02, R7G-05; the root's form: EdgeClock.lean:10, AtOnceGeneral.lean:11; REV-LEAN-5G).

One tally, in the hand-back only, not in the Lean: Span holds 42 declarations, not 39. They are 3 frozen definitions, 3 helper definitions (`circ`, `IsPolyFn`, `fwd`), 34 lemmas and 2 theorems.

## 3. Corrections (exact text: `LEAN\gemini_scratch\rev_7g\corrections_7g.json`; source `corrections_7g.txt`)

**How they were tested.** `apply_check_7g.py` applied them to scratch copies only: `corrected\ClockExists.lean`, `corrected\Span.lean` (R7G-05, R7G-06), `corrected\Span_with08.lean` (with R7G-08) and `corrected\R281_SPAN.md`. On those copies:
- every old text was found exactly once;
- every statement hash in both modules (7 and 36) is unchanged, full and v1;
- the code with comments stripped is unchanged;
- every new line is at most 100 characters, except the card's step lines, which the writer's convention keeps one line each;
- the old card's seven steps stand in order in `Span.lean` (after R7G-05 and R7G-06);
- the new card's seven steps stand in order in `Span_with08.lean`;
- card part (b) is unchanged;
- `check_words` gives 0 on all four files (I wrote "Physics item 8", the derivations' term, since "Rule" is flagged);
- `check_numbers` FAILED 0, and `check_L` finds no mention;
- the three corrected Lean copies compile: exit 0, 0 errors, 0 warnings, standard axioms (`log_corrected_*.txt`).

| Id | File, place | Kind | What and why |
|---|---|---|---|
| R7G-01 | ClockExists, header line 18 | COMMENT ONLY | "Five steps of its card's pseudo code, each a lemma of mathematics:" → "Six lemmas of mathematics, for steps 2 and 3 of its card's pseudo code:" (it lists six). |
| R7G-02 | ClockExists, header, after line 26 | COMMENT ONLY | Adds the physics-item-8 paragraph: point (c) of DERIVE-CLOCK-EXIST in its words. It covers E1 and E3, quoted as Document 6 words them; the "exactly when"; reading B's positivity; (70) past "in erster Näherung"; the still solution of reading B's form; the textbook zero surface outside the class; the burden; the observation that could decide; what the module carries and what it does not; no causal boundary placed. |
| R7G-03 | ClockExists, theorem docstring, lines 137 and 138 | COMMENT ONLY | "It touches no premise of general relativity beyond the class of the clock rate: law (P) is a hypothesis here." becomes a pointer to the header, plus: "it carries CE-2 (iii), not point (c)'s zero clock rate (CE-1, CE-3, CE-4: none in Lean yet), and it places no causal boundary." |
| R7G-04 | ClockExists, Inputs, lines 128 to 130 | COMMENT ONLY | States that card (b) reads "C ≠ 0, G ≠ 0", that the frozen `0 < G` is narrower, and that the proof needs only `G ≠ 0`; points to N7G-1. |
| R7G-05 | Span, header, after line 35 | COMMENT ONLY | The physics-item-8 paragraph in DERIVE-SPAN section 7's words. Premise under test: what acts at a moment is fixed by the other bodies a light-time earlier. Corollary A1 and Theorem B2 rested on H4 in instances; the two theorems carry H4 for every body of (a) and the exception exactly. COL-OPEN is new against Document 5's COL (CHECK-HOLD-G R281-3). It also gives the bridge, the observation that could decide, and the burden. |
| R7G-06 | Span, row 435 docstring, lines 1272 and 1273 | COMMENT ONLY | Restores the card's qualifier: "With each `z` of the body placed at its parts `K` of the global index of parts, zero elsewhere (the card's `Pi.single`-extension, not written in Lean here), this is `at_once_from_energy`'s `hspan` for the body's parts `K`." |
| R7G-07a to g | `TR\proof_cards\R281_SPAN.md` | CARD TEXT (the project manager's) | (a) a "Change, round 7" line; (b) to (f) steps 1, 3, 4, 5, 6 as the proof does them; (g) the Mathlib lemmas line (`Polynomial.eq_zero_of_infinite_isRoot` for steps 3 and 6; "the good pair of step 4"). |
| R7G-08 | Span, row 435 docstring, lines 1294 to 1323 | COMMENT ONLY, **with R7G-07 only** | The pseudo-code block takes the new card steps word for word. The departure list becomes one sentence that says what the steps read before. |

Corrections that would weaken a statement: **none**. Listed apart, though no statement changes: R7G-06 narrows one docstring sentence to its carrier (THEORY_COMMON 5: "never stronger").

## 4. Notes for the next freeze (each compiled; `Witness7G_clock.lean`, `Witness7G_span.lean`)

**N7G-1 (row 434, R266 (b)).** Drop `hC`, and use `hG : G ≠ 0` (the card's input) in place of `hG : 0 < G`:
```lean
theorem clock_class_needs_continuous_density (U : Set E3) (hU : IsOpen U)
    (f : E3 → ℝ) (hf : ContDiffOn ℝ 2 f U) (hfpos : ∀ x ∈ U, 0 < f x)
    (h : E3 → Matrix (Fin 3) (Fin 3) ℝ) (hh : ∀ i j, ContDiffOn ℝ 1 (fun x => h x i j) U)
    (hpd : ∀ x ∈ U, (h x).PosDef)
    (ρ : E3 → ℝ) (C G : ℝ) (hG : G ≠ 0)
    (hP : ∀ x ∈ U, C ^ 2 * lapBeltrami h f x = 4 * Real.pi * G * ρ x * f x) :
    ContinuousOn ρ U
```
- Proved as `Rev7G.clock_class_needs_continuous_density_strong`: the writer's proof, with `positivity` replaced by `mul_ne_zero` where only `G ≠ 0` is known.
- The frozen text follows from it (`frozen_from_strong`).
- Keeping `0 < G` and dropping only `hC` follows from the frozen theorem by a case split on `C` (`noC_from_frozen`).
- A member outside the frozen class: `C = 0`, `G = −1` (`member_strong_C0`).
- `G ≠ 0` cannot be dropped: at `G = 0`, law (P) reads `C²·Δ_h f = 0` and leaves `ρ` free.
- Not proposed, because it would widen the class beyond the rulers and clock rates of Document 6: the proof also uses only `0 < det h` (not `PosDef`) and `f ≠ 0`.

**N7G-2 (row 435, R281 (a)).** Drop `hOut` and `hpb`:
```lean
theorem span_every_direction (hd : 2 ≤ finrank ℝ E) {n : ℕ} (C : ℝ) (hC : 0 < C)
    (μ : Fin n → ℝ) (hμ : ∀ a, 0 < μ a) (P : E) (Etot : ℝ)
    (hE : Real.sqrt (C ^ 2 * ‖P‖ ^ 2 + (∑ a, μ a) ^ 2 * C ^ 4) < Etot)
    (Out : Set (Fin n → E))
    (hopen : ∃ U : Set (Fin n → E), IsOpen U ∧ (U ∩ shell C μ P Etot).Nonempty ∧
      U ∩ shell C μ P Etot ⊆ Out)
    (pb : Fin n → E) (hcase : 3 ≤ n ∨ P ≠ 0) :
    ∀ z : Fin n → E, z ∈ Submodule.span ℝ ((fun p => vel C μ p - vel C μ pb) '' Out)
```
- Proved as `Rev7G.span_every_direction_strong`; the frozen text follows from it (`frozen435_from_strong`).
- A member outside the frozen class: `Out = univ` and `pb = 0` (`member_435_strong`). Neither belongs to the conserved set: `zero_not_mem` and `univ_not_sub` prove it.
- Physically `pb` stays the state just before the change (DEFINITION). The stronger form says the span does not depend on that.
- The other hypotheses cannot be dropped:
  - `hE`: at the least energy, the conserved set is one point;
  - `hcase`: (b) shows this;
  - `hd`: SPAN-G (c) shows this.
- Row 436 uses all of its hypotheses.

## 5. Proof gate (G1 to G10)

- **G1:**
  - 434 carries Document 6 NU-7, force-gravity-overlap C5, and gr-compared-our-definition 3.3 (vi) and A.3;
  - 435 and 436 carry force-carrying-excitation 3.3 (i) and gr-doc5-at-once NU-5, P10.
- **G2:** one holder for each name (FROZEN `g2_by_name`; I added no search).
- **G3, G4:** as in section 2.
- **G5:** none of them answers an objection.
- **G6:**
  - no statement is weaker than its derivation;
  - 434 is narrower than card (b) in `G` only (R7G-04, N7G-1);
  - 435 can be stronger (N7G-2).
- **G7:**
  - 434 is the general counterexample to the row's class clause;
  - 435 is H4 for every body of its class;
  - 436 is the exact exception.
- **G8:** writer's tally N = 3 (general), S = W = T = 0. My witnesses are scratch only.
- **G9:** the physics derivations (T6) are next, as the writer says.
- **G10:** this review.

## 6. Premises, laws, rules 8 and 9

| Item | Label | Where |
|---|---|---|
| Law (P), `C²·Δ_h f = 4πG·ρ·f` | DERIVED in Document 6 3.2 (iii) on H-P (HINT, law list L1) and L5 (OBSERVED); a hypothesis (`hP`) here | row 434 |
| `lapBeltrami`, `pd3`, `E3` | DEFINITION (CurvatureForm.lean:495, 511, 186) | row 434 |
| `eps`, `vel`, `fwd` | SA-5, IMPORT reduced to its anchors (axioms page) | rows 435, 436 |
| `shell` | DERIVED from A3.4 and A3.1 with D7 (registry 2.1; H1 with HOLD-E, NL) | rows 435, 436 |
| COL-OPEN (`hopen`) | HYPOTHESIS, new against Document 5's COL | rows 435, 436 |
| `pb` | DEFINITION | rows 435, 436 |

- **Laws met or used:** law (P), as a hypothesis, on the author's list through H-P; SA-5, on the axioms page's list. No law is added by the Lean or by this review.
- **Unreviewed laws or imports the results rest on:**
  - H-P (HINT), through law (P), for 434;
  - SA-5 (IMPORT reduced), for 435 and 436.

  Both were already listed; nothing is new.

**Rule 8.**
- Row 434: E1 and E3, at point (c), after R7G-02 and R7G-03 (section 0 (c)).
- Rows 435 and 436: the premise of Document 5's comparison side, a change with a front at the speed of light, with the observation that could decide (R7G-05).
- None of the statements places a causal boundary, carries one number for the amount of energy between observers, or uses Einstein's first approximation. Point (c) quotes his (70) only on the comparison side, as past its printed condition.

**Rule 9.** Nothing is weakened:
- R7G-02 and R7G-03 restore a result left out;
- N7G-1 and N7G-2 widen statements;
- R7G-06 makes one sentence exact to its carrier, and no statement changes.

**Known false** (`PHYSICS_KNOWN_FALSE.md`, U-1 and U-2): no statement here states either. R7G-02 names E1 only as the comparison side's premise, with the burden on it.

**Unfounded objections (standing addition of 6 December), each with what answers it:**
1. "`hC` unused makes row 434 defective." It is true as frozen; an unused hypothesis only narrows a statement. N7G-1 is the wider one.
2. "Row 434 shows Document 6's class fails, so the clock rate fails." It shows the clause "two continuous derivatives" leaves out bodies with a sharp surface (CE-2 (iii)). Law (T) holds on the wider class of CE-2 (i), and nothing of Document 6 weakens on the class it states (DERIVE-CLOCK-EXIST 4.5).
3. "The textbook zero clock rate refutes CE-1's positivity." That surface needs rulers outside the class or a source that is not bounded (E3, with E1 for α). The burden is on E3 and E1 (DERIVE-CLOCK-EXIST 6; CHECK-HOLD-G 1.6; R7G-02).
4. "Law (P) is assumed, so the result is circular." Law (P) is DERIVED in Document 6 on H-P and L5, labelled, and carried as the statement's equation.
5. "Three coordinates is a chosen case." It is the allowed case (PROOF_GATE G3, msg_1198), and step 15 of the derivation is dimension-free.
6. "COL-OPEN is too weak; the span needs every outcome." The proof uses only an open part, and not even `Out ⊆ shell` (N7G-2).
7. "COL-OPEN is Document 5's COL." It is new against COL (CHECK-HOLD-G R281-3): a HYPOTHESIS in the statement (R7G-05).
8. "Special relativity is imported, so the span is not ours." SA-5 is IMPORT reduced, listed and labelled. The span is a property of that kinematics on the conserved set; no general relativity enters (DERIVE-SPAN 6, 7).
9. "n = 2 with P = 0 is a chosen case." It is the mathematics' exception (SPAN-G (b)), general for its class.
10. "A polynomial identity along circles cannot replace analyticity." Along each rational circle, the cleared value is a polynomial in t (`isPolyFn_prod_circ`), so vanishing on an interval means vanishing everywhere (`Polynomial.eq_zero_of_infinite_isRoot`). It is compiled.
11. "The proof departs from the card, so it does not carry the card." The statement is the frozen text (equal hashes); the departures are stated, and R7G-07 brings the card to the proof.

## 7. For the author

Nothing is asked.

## 8. Files

- This report, and `TR\reviews\REV-LEAN-7G.json`. It holds, per statement: the verdict, the hashes, the freeze-text checks, the proof, the unused hypotheses, the members, the axioms, rule 8 and the corrections, plus notes N7G-1 and N7G-2 with their Lean text.
- Scratch `LEAN\gemini_scratch\rev_7g\`:
  - scripts: `check_7g.py` (+ `check_7g_out.json`), `apply_check_7g.py` (+ `apply_check_7g_out.json`), `make_json_7g.py`; corrections `corrections_7g.txt` and `corrections_7g.json`;
  - copies: `copies\` (+ `log_copy_*.txt`), `before\` (the history copies), `corrected\` (+ `log_corrected_*.txt`);
  - witnesses: `Witness7G_clock.lean` (+ `log_witness_clock.txt`), `Witness7G_span.lean` (+ `log_witness_span.txt`);
  - other checks: `checks_root_out.txt`, `check_L_7g.md`, `check_L_7g_corrected.md`.
