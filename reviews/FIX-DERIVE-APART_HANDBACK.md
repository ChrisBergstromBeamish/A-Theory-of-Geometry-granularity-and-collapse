# FIX-DERIVE-APART · hand-back

**State:** DONE, Sunday 6 December 2026, 02:22 to 02:46 PST (by `date`). The one fix round of `docs\geometry-where-when-what\derive\DERIVE-APART.md` after its independent check `docs\geometry-where-when-what\reviews\CHECK-DERIVE-APART.md` (25 corrections; section 11 there lists the narrowings). Read first: `PHYSICS_RULES.md` (items 7 to 14), `PROOF_GATE.md`, `GR_PROMPT.md`; the derivation and its `scripts\`; the check and `CHECK-DERIVE-APART_work\`; `object-geometry\derive\FREEZE-GEO-DEFS.md` sections 3.1, 3.2 and 5, with its Lean (`FreezeGeoDefs.lean`, SHA-256 `5b0a0a059cfdeabd5a7f3eb979a3ca1e4b1b641fc3319ce419b95f79c2ff079f`, lines 625 to 645 and 705 to 715); the archive messages msg_685, msg_697, msg_968 whole, and the sources of every other quotation of the author in the derivation; PRINCIPLES v0.6 lines 72 and 145; CHECK-DERIVE-TICK line 186; BRIDGE_PROOF.md (the C7 sentence).

**Backups:** `derive\DERIVE-APART.md.before_fix` (SHA-256 `f5a920cc57b2c41def2d0a36a0530ef901ea32d36340b92894238e844e046f86`) and `derive\scripts\DeriveApart.lean.before_fix` (SHA-256 `c7759ed38b5b76831cdec8aa45aa3ff6e03c749bde0acb341a322a1b81b455ba`). The corrected derivation: `derive\DERIVE-APART.md`, 508 lines, SHA-256 `36ee3e33ed8d81804f3ff73480134bf7f1de53220770d7e27dc42a97c6c26f09`.

**What was done.** All 25 corrections applied in the checker's words, each with a note headed **[Fix N]** at its place (43 notes); every narrowing note says what was claimed, what stands and why, marked "NARROWED, physics item 9". The checker's 17 Lean declarations carried into the scratch Lean and cited by name where they carry a correction or a strengthening. Cards AP-1 and AP-2 and the freeze restated. The check's unfounded objections (its 1 to 13) are the derivation's section 10; its not-yet-understood items are in section 7 (items 1 to 3 restated, 9 to 12 added). A new section 13 lists the 25 corrections with their places and the narrowings together. No other file was changed: not the SPEC, not FREEZE-GEO-DEFS, not the check, not any object file.

## 1. Each correction and its place

| | Place(s) in `DERIVE-APART.md` | What the correction does there |
|---|---|---|
| 1 | 0.8; section 8 (the words by source, each quoted in full); section 1's note on the setup; section 11 | "far enough apart" is the session's sentence (msg_697), answered "Correct."; his words are "far enough away" (msg_685) and "sufficiently apart" (msg_968) |
| 2 | section 1, second quotation | "Both sentences are the session's; he quoted them and answered "Correct."", with the archive's note |
| 3 | section 2 DENS; the premise table's DENS row; 0's unreviewed laws; 3.9's last paragraph; section 7 item 2; section 11 item 1 | `dens` is c5's slot `density : Ext → Place n → ℝ` (FREEZE-GEO-DEFS 3.1 item 8, 3.2; D1 closed by C4); which density NOT FIXED |
| 4 | title; 0.7; 3.9; section 4's c3 card; section 11 item 1; objection 6 | WITHIN-OWN freezes, with `apart` an argument; equality with (iv) is not yet shown |
| 5 | section 2 WITHIN-OWN; 3.3 (d); 3.9; AP-1 (d); 0's gate line | WITHIN-OWN read on wholes, `CheckApart.WithinOwnW` |
| 6 | 0.3; 3.1 (5); 3.4; 3.7's table; section 4's "Not proposed" | the exclusion of (i) calls `CheckApart.one_only_of_apart_empty_on_wholes`, `CheckApart.split_zero_of_apart_empty_on_wholes` |
| 7 | 0.3; the premise table; 3.4 routes 1 and 2; the law list | DENS-WAVE named, UNTRACED |
| 8 | 0.3; the DECAY-READ row; 3.4 "Against the observations"; section 9's line for 3.4 | the word DEFINITION; the identification UNTRACED |
| 9 | 0.3; the DECAYS-OCCUR and SCATTER-OCCURS rows; 3.4; 3.8; section 1's note | OBSERVED: OC-41 [AN14]; OC-37 and the NN row; the "parent at rest" sentence is AUDIT_B B-4's, quoted in X-12 (NOT FIXED) |
| 10 | title; 0.2; 3.3 (three places); 3.7's D-2 line; 0.6; section 11 item 3 | "each of the four candidates SPEC a2 lists" for "every candidate on file" |
| 11 | 3.3's classes; 0's gate line; section 5 G3; section 11 | the general counterexample classes for every measure, factor and map; (α), (γ), (δ) instances |
| 12 | 0.2; 3.3; 3.8 "Where they differ" | classes of densities, not shown to be complete wholes |
| 13 | 0.2; 3.3 (new paragraph, the fifth reading); section 7 item 11; objection 5 | a pairing at most η does not imply (iv) with the complex pairing |
| 14 | 0.4; 3.5 statement 1; section 7 items 3 and 12; objection 3 | after the grain derivation's fix: the reason that remains; CANDIDATE added |
| 15 | 0.4; section 2 (iii); the GRN-20 row; 3.5's heading and opening; 3.8; objection 3 | the floor, strict, and NEAREST's least passing step of each packet; none of O's class on file |
| 16 | 3.5 "What is on file" | NEAREST quoted exactly (PRINCIPLES v0.6 line 72) |
| 17 | 0.5; the premise table's note on BRIDGE; 3.6 (second bullet; the premise paragraph); section 6 items 1 and 4; the law list's IMPORT row; section 7 item 9 | general relativity's premise is one metric; the premise this mathematics bears on is the conversion of an energy density |
| 18 | 3.6 "The observation that could decide"; section 6 item 1 | the observation cannot be made as written; what to compute first |
| 19 | 0.5; 3.6; 3.9; AP-2's card; section 7 item 10 | one relation for every observer whose factor is real and not zero |
| 20 | 0.5; 3.6 first bullet | the normalised densities agree only where the volume factors also differ by a constant on the slice |
| 21 | 0.3; 0.7; the premise table (REG-PLACE); 3.4 (when (iv) is empty); 3.8; 3.9 (D-c); section 6 item 2; the law list; objection 9 | REG-PLACE named; (iii)^∃ narrowed; (iv)'s emptiness and the condition under which it is not empty |
| 22 | section 2 ONE-SUPPORT; 3.9 `OneSupport` and (D-b) | read at every event, or almost everywhere: not fixed; with the general class of pairs that differ on a set of measure zero |
| 23 | 0.2; 3.3 (a); AP-1 (a) | (i) ⇒ (iv) unless both densities are zero at every event |
| 24 | the state line ("Corrected"); section 12 | the check's and the fix round's files |
| 25 | objection 8 | the answer in the checker's words |

Also from the check, applied where they stand: statement 7's conditions (D-a) to (D-d) on `dens` (3.9); statement 8's addition (WITHIN-OWN takes neither reading of the alarm; freezing (iv) itself takes the second: 0.8, section 8); the check's section 6 fact on a per-observer length factor (3.6).

**One strengthening added at correction 22's place, shown by hand, no Lean:** for every measure ν, every density ρ not zero on a set of positive ν-measure and every ρ′ equal to ρ ν-almost everywhere and different from it at some event, OWN(ρ, ρ′) holds (if ρ′ = cρ with c > 0, at an event where ρ ≠ 0 and ρ′ = ρ, which exists since those events have positive outer measure, c = 1; then ρ′ = ρ everywhere, false). `CheckApart.own_but_ae_equal` is one member of this class. Why: the proof gate's 5a (a counterexample is general).

## 2. The list for physics item 9 (no watering down)

Each narrowing is a claim of the derivation that said more than its carrier. None narrows a result on file, and every result the derivation derives keeps its strength: AP-1, AP-2, the order of the candidates, (i)'s exclusion on either premise set, the D-2 row, (iii)'s threshold not carried.

1. **The form carried and the freeze** (title, 0.7, 3.9; correction 4). Claimed: the comparison is (iv), frozen as `apart := OwnHistories dens`. Stands: the comparison lies within (iv) under each of the four (WITHIN-OWN on wholes), and that freezes. Why: the converse was the derivation's own "Not yet shown". The premise of general relativity the wider wording would carry: none; this is the derivation's own boundary.
2. **Scope** (title, 0.2, 3.3; corrections 10, 13). Claimed: "every candidate on file". Stands: each of the four SPEC a2 lists. Why: a fifth reading on file, a pairing at most η, does not imply (iv) with the complex pairing (computed by the check, scripts E1, E2).
3. **Complete wholes** (0.2, 3.3, 3.8; correction 12). Claimed: the counterexample classes are of complete wholes. Stands: classes of densities. Why: no file shows the partner densities to be densities of complete wholes.
4. **(i)'s exclusion** (0.3, 3.4; corrections 7, 8). Claimed: on C2, or on K-X.13 and CB-INSIDE, with DECAY-READ a DEFINITION. Stands: the exclusion, unchanged, with two premises named: DENS-WAVE (UNTRACED) and DECAY-READ's identification (UNTRACED).
5. **General relativity's premise, and AP-2's reach** (0.5, 3.6, section 6; corrections 17, 19). Claimed: general relativity's "one distance for every observer" stops holding wherever the integral of f · dr changes along the places or between the observers; and (i), (iv) are one relation for every observer. Stands: general relativity's premise is one metric for every observer, and this derivation places no stop of it (that two observers on platforms read one curve's length differently is a computation not done here, section 7 item 9); the premise its mathematics bears on is the conversion of an energy density by the matter's own velocity, which, by A3.2 and MOVING, stops holding at every event where two wholes move differently relative to the observer; the burden is on that premise; (i), (iv) are one relation for every observer whose factor is real and not zero. Why: the cited carrier, BRIDGE (iii), is an observer in free motion along the relative motion, where general relativity also gives a factor (agreement, never a result); and AP-2's hypothesis.
6. **The registered decays** (3.8, section 6 item 2; correction 21). Claimed: every registered decay meets (ii)^∃ and (iv), and (iii)^∃. Stands: on REG-PLACE (UNTRACED), (ii)^∃ and (iv); (iii)^∃ for decays whose daughters are registered farther apart than ħC/E, a reading not done. Why: REG-PLACE is not on file.
7. **Granularity's step** (0.4, 3.5; corrections 14, 15). Claimed: "Granularity's least step (GRN-20, MS 26; NEAREST)" holds only for an old and a new configuration. Stands: nothing on file derives a least distance between two daughters. Why: MS 26 is a floor no passing step reaches; NEAREST's least passing step belongs to each packet; after the grain derivation's fix the bound covers every two configurations of one pattern, so the reason that remains is that two daughters are in general not placements of one pattern and are not asked to be distinguishable at η.

Widened: corrections 5, 6, 11, 23.

## 3. The freeze and the cards, as corrected

**The freeze (for T3), DERIVE-APART 3.9.** What freezes now is WITHIN-OWN, with `apart` an argument; `ownBoundary dens succ` is the widest comparison that meets it (`CheckApart.ownBoundary_withinOwn`). `apart := OwnHistories dens` would add the converse; it takes the second reading of the alarm and is listed with it. On c3's types, with `dens` c5's density slot read along each history, dens_z(T, x) = G.density (z none T) x (which density NOT FIXED):
- `def OneSupport (dens : History W F → X → ℝ) (y y' : History W F) : Prop := ∃ c : ℝ, 0 < c ∧ dens y' = fun e => c * dens y e` (read at every event);
- `def OwnHistories (dens) (y y') : Prop := ¬ OneSupport dens y y'`;
- `def ownBoundary (dens) (successor) : Boundary W F := ⟨fun y y' => OwnHistories dens y y', successor⟩`: defined, not frozen as `apart`;
- `def WithinOwnW (g : Granularity W) (test : DomainTest) (b : Boundary W F) (dens) : Prop := ∀ y y', Complete g test y → Complete g test y' → b.apart y y' → OwnHistories dens y y'`: the frozen property, held by each of the four candidates SPEC a2 lists;
- `Between` keeps `apart` an argument (FREEZE-GEO-DEFS 4.1), with the hypothesis `WithinOwnW g test b dens` on the comparison.

**Not yet shown:** that the comparison equals (iv) (every pair of complete wholes with their own histories apart). What would decide it: a derivation of `apart` from the three objects, none on file; an observation excludes each added condition named on file one at a time (an outcome at positive odds whose two complete daughters have their own histories and keep one centre at every moment of a named observer's clock, against (ii); or whose centres stay closer than the floor of that observer's class, against (iii)), none on file; no set of registrations shows the converse for every pair. What (iv) needs of `dens`, none fixed on file: (D-a) nonnegative and not the zero function; (D-b) a pointwise representative, or ONE-SUPPORT read almost everywhere; (D-c) REG-PLACE (without it (iv) can be empty: (iv) holds of some pair of complete wholes exactly when the density map does not give all of them one density up to a positive factor); (D-d) a conversion between observers by one factor common to every whole at an event (MOVING).

**AP-1 `separation_candidates_within_own`** (ROOT-L, beside c3; GENERAL; Codex after the freeze). (a) ((∃ e, dens y e ≠ 0) ∨ (∃ e, dens y′ e ≠ 0)) → DisjointSupports dens y y′ → OwnHistories dens y y′; (b) DistinctCentres ν dens u ψ y y′ → OwnHistories dens y y′; (c) FarCentres ν dens u ψ ℓ y y′ → DistinctCentres ν dens u ψ y y′; (d) WithinOwnW g test b dens → Candidate g test b z y → Candidate g test (ownBoundary dens b.successor) z y, and WithinOwnW g test b dens → i ≠ j → OneSupport dens (y.daughter i) (y.daughter j) → ¬ Candidate g test b z y; each of the four is WithinOwnW ((i) under ∀ y, Complete g test y → ∃ e, dens y e ≠ 0). Scratch carriers: `disjoint_own`, `CheckApart.disjoint_own_either`, `distinct_own`, `far_distinct`, `far_own`, `CheckApart.candidate_own_of_withinW`, `CheckApart.not_candidate_of_one_supportW`, `CheckApart.disjoint_withinW`, `distinct_within`, `far_within`, `CheckApart.withinOwnW_of_withinOwn`; not empty: `CheckApart.ownBoundary_withinOwn`; negative controls: `CheckApart.disjoint_not_own_of_both_zero`, `CheckApart.not_withinOwn_disjoint_of_zero`, and the general classes of 3.3.

**AP-2 `own_histories_every_observer`** (ROOT-L; GENERAL; Codex). For k : X → ℝ with k e ≠ 0 at every e and φ : X ≃ X: OneSupport (k·dens) ↔ OneSupport dens; OneSupport (dens ∘ φ) ↔ OneSupport dens; the same two for DisjointSupports. Scratch: `oneSupport_factor`, `oneSupport_equiv`, `disjoint_factor`, `disjoint_equiv`. Physics reading (Claude's): a change of observer is such a factor and such a bijection for every observer whose factor at every event of the two histories is a real number other than zero; where it is zero or not real (c5 types f complex, C6), AP-2 as typed does not apply and what the relation is there is not yet understood.

**c1 widened** (unchanged, with one note): with a factor and a map of places; `centre_smul` takes c ≠ 0, wider than the card's c > 0. **c3 `Between`**: `apart` an argument with `WithinOwnW` on it.

## 4. The Lean result

- **File:** `LEAN\patterns_codex2\fix_derive_apart\DeriveApart.lean` (627 lines, SHA-256 `a8d95e766ed864f38e142723b24b8967f8bd0e48cec0d629beab0a88a61828c5`), copied byte for byte to `derive\scripts\DeriveApart.lean`. It is the checker's `CheckDeriveApart.lean` (SHA-256 `5431ba61b244d365ba3ab96d5813b9777767e915eca00e0af82d4d1b80032de4`) with docstrings only changed in the deriver's part (`u` named a factor; correction 10's scope; correction 11's instances; correction 5's form on wholes) and one comment added above the checker's section; no statement and no proof changed.
- **Compile:** `lake -d LEAN\patterns env lean DeriveApart.lean`, run in `fix_derive_apart\`: exit 0, no error, no warning, no `sorry` (6.8 s).
- **`#print axioms`:** all 41 declarations (the deriver's 24 and the checker's 17: `oneSupport_symm`, `oneSupport_refl`, `ownHistories_empty_of_const`, `disjoint_own_either`, `disjoint_not_own_of_both_zero`, `withinOwnW_of_withinOwn`, `candidate_own_of_withinW`, `not_candidate_of_one_supportW`, `disjoint_withinW`, `not_withinOwn_disjoint_of_zero`, `ownBoundary_withinOwn`, `one_only_of_apart_empty_on_wholes`, `split_zero_of_apart_empty_on_wholes`, `own_one_only_of_const`, `own_but_ae_equal`, `own_without_distinct_member`, `gaussian_meets_hypotheses`) rest on `propext`, `Classical.choice`, `Quot.sound` only. Output: `fix_derive_apart\compile_output.txt` = `derive\scripts\fix_run_output.txt`.
- No `lake build`; nothing written in `patterns`, `patterns_codex` or `gemini`. The deriver's `derive_apart\` folder and the checker's `check_derive_apart\` folder are unchanged.
- The deriver's exact script `apart_checks.py`, rerun: 7097 checks, 0 failed, output byte-identical to its saved one (`fix_derive_apart\apart_checks_rerun_output.txt`).

## 5. The checks on the text (step 7)

`derive\scripts\fix_apart_text_checks.py` (SHA-256 `1205ae3c160e4a5e3d6dfb2b71c4d1427c1e02d1600ba3091fd45f6add5cd4b1`), output `fix_apart_text_checks_output.txt`: **ALL PASS, 0 failed.**
- A. 61 new texts, each exactly once in each section that is its place; all 25 corrections have a checked new text and a fix note.
- B. 46 replaced texts: none outside the fix notes and section 13's list of narrowings.
- C. Listed words: 0 in our own sentences of the derivation and of the Lean's comments (exempt and reported: the Lean name `count` in code; one listed word inside the author's verified words of 13 November, and one inside the session's verified sentence of msg_697). Run again with this hand-back as its sixth argument: 0 in our own sentences here too (exempt: the Lean name `count` in code); `check_words.py` on this hand-back: 0 in our own sentences.
- D. 17 quotations of the author (and the session's words beside them), each found word for word in its named archive file; all 11 lines naming "The author (" carry a checked quotation; the alarm's three words found in their own messages, "far enough apart" only in the session's paragraph of msg_697, above his "Correct."; none of the three in `GR-Dec 3\chris_words\`.
- E. NEAREST and "The bound is strict: no passing step meets the floor" word for word in PRINCIPLES v0.6.
- The project's tools on the corrected text: `check_words.py` 0 in our own sentences; `check_L.py` REGION 3, each beside the no-difference result; `check_numbers.py` APPROX 0, VALUE only section and version labels, CHOICE 56, each read (listed in the derivation's "Corrected" line).

## 6. Flags

- **SPECIFIC (proof gate G3, point 6):** the Lean class (γ) (`disjoint_without_distinct`, symmetric densities) is an instance by its symmetric shapes; (α), (δ) are instances on invariant measures with the factor 1 and the identity map. They are scratch checks, carry nothing alone, are not proposed, and are listed for the author in the derivation's section 11. The general classes are carried by the exact scripts (the deriver's 3a′; the check's B1, C1, D1); none has a Lean statement.
- **For the SPEC's alignment pass, not changed here:** SPEC a2 calls "far enough apart" a HINT of the author's (it is the session's sentence, msg_697), and cites X-12 (NOT FIXED) as OBSERVED for "a parent at rest decays into daughters that move apart" (the observation is OC-41 [AN14]).

## For the author

"Apart" now means, at full strength: under each of the four readings on file, two daughters whose densities on M3,1 are one pattern up to a positive factor are never two particles of one outcome, the same for every observer whose conversion factor is real and not zero; that is what freezes, and whether every pair with its own pattern is apart is not yet shown. The alarm, by whose words: "far enough apart" is the session's sentence of 27 November (msg_697), and your typed answer to it was "Correct."; your own words are "far enough away" (27 November, msg_685) and "sufficiently apart" (1 December, msg_968). Read as a least distance between daughters, no derivation on file carries them; read as which outcomes Granularity passes, there is no conflict, and nothing here asks you to choose.
