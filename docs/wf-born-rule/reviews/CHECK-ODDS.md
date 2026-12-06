# CHECK-ODDS · `wf-born-rule`: the independent check of `derive\ODDS_GENERAL.md`

**State:** DONE, Friday 4 December 2026, 13:09 PST (by `date`). THEORY_COMMON read; GR_PROMPT.md read. Checked: `derive\ODDS_GENERAL.md` as written at 12:42:30 PST (unchanged since). Verdict: every theorem AGREES in mathematics (17 scratch statements compile and replay in the kernel checker; my own scripts and six Lean probes agree); 22 corrections of labels, wording and conditions (none weakens a result); the toy calculation's digits DO NOT AGREE for the plateau from the second or third significant digit (relative errors up to 6.43 × 10⁻³). Next: the deriver's one edit round on the list in section 7, then FREEZE. No file changed outside `reviews\`.

**Brief:** WAVE3 "CHECK-ODDS"; template T2 of `specs\THEORY_STEP_BRIEFS.md`, which points to T1 of `...\GR-Dec 3\specs\SERIES_STAGE_BRIEFS_2026-12-04.md` (its eight points, in order, are sections 1 to 6 below). **Read** (about 2 000 lines; large files by headings, grep and the parts named): THEORY_COMMON whole and its read-first list (PREMISE_RULE, PROOF_GATE, the Iron Man protocol, WORDS, COMMON_RULES, the article template, GR_PROMPT; SERIES_COMMON for its section 3); the SPEC whole; the derivation whole (407 lines); the scratch Lean and its log; `OddsJoin.lean`, `Chances.lean` whole; `DefinedOptions.lean`, `Basic.lean`, `Targets.lean`, `Bridge.lean`, `CurvedOdds.lean` by statements; `ODDS_CurvedOdds.md` D.1 to D.5; B24 v0.2 sections 2 and 6, B24 v0.1 line 17; the object files v0.1 at GRN-OPT, GRN-26, GEO 0.4, 0.8, GEO-X-20, COL item 4 (and GRN-OPT in the v0.3 candidate); registry 2.1; II-P lines 534 to 537; `CHECK-OBJ.md`'s verdict; the author's archive for every quotation.

**Scripts and logs** (`reviews\check_odds_scripts\`): `check_odds_algebra.py` (exact rationals and sympy), `check_sq_numerics.py` (sympy; mpmath at 30 digits), `check_plateau_refine.py` (double precision, Gauss–Legendre panels), each with its `_output.txt`; `CheckOddsProbes.lean`; `run_lean_checks.ps1` and `lean_checks.log`; `compile_deriver_scratch.log`. All Python as `python -I -B -X utf8`.

---

## 0. Verdicts, statement by statement

| # | Statement (derivation's section) | Verdict | Carried by (this check) |
|---|---|---|---|
| V1 | C1-G `share_lt_share_iff` (2.3) | AGREE · GENERAL | Lean replayed; 8 669 random members, 0 mismatches |
| V2 | C1 on the odds `odds_lt_odds_iff`; `flat_instance` = `odds_gt_flat_iff`; `odds_strictMono_general` as an equivalence (2.3) | AGREE · INSTANCES of C1-G | 4 255, 7 488 and 17 536 members (5 464 with R = 0), 0 mismatches |
| V3 | The instances table of 2.3 | AGREE AFTER CORRECTION (K11) | `curved_odds_sub_flat` is not an instance of C1 |
| V4 | VOL-SPLIT `vol_split`, every d; `iso_instance` (2.2) | AGREE · GENERAL / INSTANCE | 300 random pairs, d = 1 to 5, 154 with det γ < 0, 0 mismatches; λ^d for d = 1 to 6 |
| V5 | "the product of the own and local volume factors ... is closed as mathematics" (2.2) | AGREE AFTER CORRECTION (K1) | the physical content moved into OWN-ON-RULERS, as 8 item 3 says |
| V6 | C2 `odds_from_local_rulers` (2.2) | AGREE (mathematics) · GENERAL; its premise labels AGREE AFTER CORRECTION (K2, K22) | OWN-ON-RULERS as written is P-WAVE-KEPT's equation |
| V7 | "both enter the odds" (2.4) | AGREE AFTER CORRECTION (K3) | true on P-WAVE-KEPT; under MEASURE-KEPT w cancels (2.5) |
| V8 | P-WAVE-KEPT and MEASURE-KEPT in readings (2.5) | AGREE AFTER CORRECTION (K5, K6) | MEASURE-KEPT has no label; the alarm of PREMISE_RULE 8 |
| V9 | C5: SUM-ONE gives ChanceMerge, ChanceCertain, h = id (3.3) | AGREE · GENERAL; summary AGREE AFTER CORRECTION (K7, K8) | Lean replayed; P1 proves the converse: SUM-ONE ⟺ ChanceMerge ∧ ChanceCertain |
| V10 | C3 `odds_join_iff_filtered` (4.1, 9) | AGREE · GENERAL | Lean replayed; 14 291 members (6 613 with both sides true), 0 mismatches |
| V11 | C6 (a), (b), C6-G `regionAction_of_oneReading` (4.1, 4.2) | AGREE · GENERAL; 4.2's last paragraph AGREE AFTER CORRECTION (K4); gate note G7 (section 6) | 5 000 members; P2: with `a` free, ONE-READING ⟺ REGION-ACTION |
| V12 | 4.3: an action read at a place is the same number for every observer on a platform | AGREE; AFTER CORRECTION for G2 (K9) | sympy: E·dt and E/ω invariant; GRN-26 holds it for one frequency |
| V13 | 4.4: ACTION-AT-PLACE does not follow from the object files | AGREE | GRN-OPT "to define (DA T-10)" in v0.1 and in the v0.3 candidate; CHECK-OBJ (12:15) "Does not pass", so v0.1 stays the source; K21 on GEO-X-20's wording |
| V14 | SQ-D (C7), steps 1 to 5 (5.4) | AGREE · GENERAL | each step checked; cubic's leading coefficient (4π/3)G(b) by sympy |
| V15 | DISP-B24 (5.5) | AGREE · GENERAL in ω, three distance coordinates (allowed) | inversion constant, ω″ = C²ω₀²/ω³, J(0, t) = 0, the van der Corput step (|φ″| ≥ 1) checked |
| V16 | 5.3 (i) to (iv); section 1 row 4 | AGREE AFTER CORRECTION (K12) | a toy calculation cited as a reason; "not available" stronger than 5.3 (iii) |
| V17 | Without REG0: c₋b ≤ G(b) ≤ c₊b; the power family (5.6) | AGREE; and sharp on the class as written (K16) | P4 `total_kept_by_dilation`: LT-P17 holds for a G that is not V·n |
| V18 | The toy calculation's numbers (5.8) | DOES NOT AGREE in digits (K13); its qualitative statements AGREE | section 2.3 |
| V19 | Premise table, law list (6, 7) | AGREE AFTER CORRECTION (K2, K5, K7, K14, K15) | section 1 |
| V20 | Established physics (8) | AGREE AFTER CORRECTION (K18) | item 2 names no computation |
| V21 | For the author (12) | AGREE AFTER CORRECTION (K6) | "No alarm" |
| V22 | The 17 scratch statements | AGREE | compile exit 0, 17 × [propext, Classical.choice, Quot.sound]; replayed by `leanchecker`, exit 0 |

No step derives which option the Collapse draws or how: SUM-ONE uses only that the collapse occurs (registry 2.1: "this entry keeps that the collapse occurs, and that how it works is out of scope"), CHANCE-LOCAL is left as not yet understood, and 4.4 asks only what an option and its part are. REG0 is labelled UNTRACED, sits on the law list with what the mathematics gives with it (5.4) and without it (5.6), and is not put to the author to confirm or deny.

---

## 1. The premises, audited before any recomputation (T1 point 1)

Searched for what comes in silently: one number for the amount of energy carried between observers (none; 4.3 converts by A3.2); zero divergence as conservation (none); general relativity's description of a region (none); straightest paths (none); a delay in our own description (none: "spreads", "focuses" describe a motion, not a change that arrives); a place singled out (L is not used; the observer at infinite distance appears only in an instance, and P3 removes it, K10); an older document used as a source (B24, K14).

Findings:

1. **P-WAVE-KEPT is inside C2.** 2.2 writes OWN-ON-RULERS as own_i · v0_i = V p_i "with P-WAVE-KEPT for which ψ"; 2.5 writes P-WAVE-KEPT (readings) as the same equation, own_i · v0_i = V p_i. So the hypothesis `hown` of `odds_from_local_rulers` is P-WAVE-KEPT in readings. Under MEASURE-KEPT, own_i · v0_i = V p_i/w_i, `hown` fails, and the odds are p's share (2.5). Section 1's row C2 and section 6's "Where used" for P-WAVE-KEPT leave C2 out (K2). C2-G (the share of √det γ_i · v0_i) does not need it.
2. **MEASURE-KEPT has no label** (K5). Its form, |ψ_h|²dV_h = |ψ_0|²dV_0, is the second paper's II-P line 536 (read: "For a source fraction given on held rulers, the conversion for the *same measure* is ..."), HINT until rebuilt, and the form of quantum mechanics on a curved space that section 8 item 2 names, IMPORT.
3. **The sum Σ_j vol_j adds readings of different observers** (GR_PROMPT section 4: name the observer of every amount used by another). Each vol_j is read by the observer on a platform at option j; the sum takes no conversion. That is part of P-AA-SAMPLE's content; under ONE-READING the sum is a sum of actions, which 4.3 shows are the same number for every observer on a platform (K22).
4. **C5's summary omits a leaf.** Section 6 lists "Exclusive and exhaustive outcomes ... (FIBRE-DATA MISSING, JOINT, TAGS, TAG-KEPT UNTRACED) | C5 (SUM-ONE)", but section 1 says "Of the three chance premises only CHANCE-LOCAL is left" and its "Rests on" column names CHANCE-LOCAL, registry 2.1 and two definitions only (K7).
5. **B24 is an older working file.** 5.2 calls B24 v0.2 "load bearing on its domain" (its own header reads "**load bearing**"). B24 is of 9 November, older than the v0.6 axioms: by THEORY_COMMON 2a ("Not sources") its results D1, D2 are HINT until rebuilt here; what it derives is for one body alone on continuous space, on G1 to G6 (K14).
6. **Three labels outside the six.** G4 is labelled OBSERVED, but B24 says "from memory; still to be read at the source": PREMISE_RULE 4 asks a primary source for OBSERVED. G6 carries "required by observations", which is not one of the six labels; on file it is the Lorentz form of special relativity (IMPORT) with an anchoring sentence of the Introduction. G5's first half ("Chris's law", in B24) has no label: HINT, and as a law it goes on the law list (K15).
7. **Conservation:** every use is named (A3.2 in 4.3; A3.4 only inside B24's G3). LT-P17b's constant total is correctly kept apart from A3. Correct.

The law list is complete once K2, K5 and K15 are applied; no law is used that it does not list.

---

## 2. Every result recomputed (T1 point 2)

### 2.1 Items 1 to 3 (exact arithmetic; `check_odds_algebra_output.txt`)

Random members drawn with a fixed seed, entries of any sign where the statement allows it, hypotheses checked exactly in rationals: C1-G 8 669 members; C1 on the odds 4 255; the SPEC's C1 as an equivalence 17 536 (5 464 with Σ_{j≠i} p_j w_j = 0, where the odds do not rise, as the equivalence says); `odds_gt_flat_iff` = `flat_instance` 7 488; a region as two options (Σ_{j∈S} odds = the two-option odds with p_S, w_S) 16 741; P3 5 000; VOL-SPLIT 300 (d = 1 to 5; when det γ < 0, det(h⁻¹γ) < 0 too, so both square roots are 0 in Lean's `Real.sqrt` and the identity holds); `iso_instance` d = 1 to 6; C3 14 291; C6 5 000. **Mismatches: 0 in every block.** C5: SUM-ONE and (ChanceMerge ∧ ChanceCertain) agree on five candidate chance functions (h = id, x², 2x − x², x + sin(2πx)/(2π), x/2 + 1/2). 4.3: (fE)(dτ/f) = E dτ and (fE)/(fω) = E/ω, by sympy.

### 2.2 DERIVE-SQ (`check_sq_numerics_output.txt`)

- Symbolic, exact: ω″(k) = C²ω₀²/ω³ for ω = √(C²k² + ω₀²); the inversion ψ(r) = J/(4π² i r) returns (2π)^(−3/2)e^(−r²/2) from F = e^(−k²/2) (so the constant of 5.5 step 1 is right); a Gaussian intensity has ⟨r⁴⟩/⟨r²⟩² = (d + 2)/d in d coordinates (5/3 at d = 3); SQ-D step 4's total is a cubic in R with leading coefficient (4π/3)G(b).
- Every step of SQ-D read against its hypotheses: step 1 needs d ≥ 1 (at d = 0 the hypotheses NORM and DISP contradict each other for an admitted wave, so the statement is empty there, K17); step 2 uses G(0) = 0 for the bound at y = 0, as written; the shell integrals in step 4 are finite because 4πR²∫₀¹G(bσ²)du ≤ ∫G(m_R) < ∞, as written.
- DISP-B24, step by step: the radial reduction and its constant; a odd and ω even give J(0, t) = 0; the mean-value bound; the truncation error (2π)^(−3)∫|ψ̂_0||1 − χ| d³k, uniform in t; van der Corput with φ = (kρ − ω(k)t)/(t m_K), |φ″| = ω″/m_K ≥ 1 on [−2K, 2K], uniform in ρ, g = i k a_K zero at ±2K. All correct. The lemma's statement (Stein, 1993, Chapter VIII, Proposition 2 and Corollary) agrees with my reading of it; neither of us read it at the source in this task.

### 2.3 The toy calculation, by a second method (TOY CALCULATION, not load bearing)

This is a toy calculation to help explain the general statements of the derivation's 5.3 to 5.5. It is not load bearing and is not required for any proof. Units C = 1, ω₀ = 1, as in the deriver's check. Gaussian: moments by Plancherel in k-space with mpmath at 30 digits (independent of the deriver's r-space quadrature); largest intensity by 30-digit quadrature with a golden-section refinement. Plateau: Gauss–Legendre panels, k cut at 120 and at 200, largest intensity refined on a local grid.

| Quantity | This check (digits shown) | Deriver | Deriver minus this check, relative (3 digits shown) |
|---|---|---|---|
| Gaussian ⟨r⁴⟩/⟨r²⟩², t = 2, 5, 10, 20 | 1.71963186190887, 1.3367026649887, 1.201595534001, 1.16119867297532 (13 to 15 significant digits shown) | 1.719631862, 1.336702665, 1.201595534, 1.161198673 | agree at every one of the 10 digits shown |
| Gaussian largest intensity, t = 0 | 1/π^(3/2) = 0.179587122125167 | 0.1795871045 | −9.81 × 10⁻⁸ |
| t = 2 | 0.0550637271046 (at r = 0) | 0.05506372684 | −4.81 × 10⁻⁹ |
| t = 5 | 0.00268767706118 (r = 2.5589342) | 0.002687676572 | −1.82 × 10⁻⁷ |
| t = 10 | 0.000358837873779 (r = 6.8577608) | 0.0003588376711 | −5.65 × 10⁻⁷ |
| t = 20 | 4.79679326202 × 10⁻⁵ (r = 14.949774) | 4.796793251 × 10⁻⁵ | −2.3 × 10⁻⁹ |
| Plateau largest intensity, t = 0 | 1/58.8678784764722 = 0.0169871927761024 (exact to the digits shown) | 0.01709649089 | +6.43 × 10⁻³ |
| t = 2 | 0.09215818 (8 digits stable between the two k cuts; at r = 0.39901) | 0.09243245823 | +2.98 × 10⁻³ |
| t = 5 | 0.007517877 (7 digits; r = 2.20494) | 0.007499999754 | −2.38 × 10⁻³ |
| t = 10 | 0.00052844890 (8 digits; r = 6.2143) | 0.0005287643153 | +5.97 × 10⁻⁴ |
| t = 20 | 5.6593965 × 10⁻⁵ (8 digits; r = 12.6989) | 5.660591494 × 10⁻⁵ | +2.11 × 10⁻⁴ |
| Plateau norm lost by a k cut at 24 | 1 − 0.999998761583 = 1.238417 × 10⁻⁶ | total 0.9999987596, "a quadrature error of the grid" | the loss is the k cut |

So the deriver's script prints ten digits that its grids do not carry: the plateau values are right to one to three significant digits (relative errors 2 × 10⁻⁴ to 6 × 10⁻³: its k grid stops at 24 and its r grid starts at 10⁻⁶ with a division by r), the Gaussian peaks to six to eight (relative errors 2 × 10⁻⁹ to 6 × 10⁻⁷: its r grid's maximum lies below the true maximum). Rule 11 forbids padding digits. The qualitative statements stand: the norm is kept, the Gaussian's ratio leaves 5/3, the plateau's peak rises near the centre at t = 2 (at r ≈ 0.399, not at r = 0) and falls by t = 20, and the totals of n^(1/2), n^(3/2), n² change.

### 2.4 The scratch Lean, compiled and replayed

`lake env lean` from `LEAN\patterns` on the deriver's file: exit 0, 14.9 s, the 17 `#print axioms` lines each `[propext, Classical.choice, Quot.sound]` (`compile_deriver_scratch.log`). For the kernel replay, the file was compiled again with `lake env lean --root=... -o` into an olean in a scratch folder outside every Lean root (no `lake build`), and `lake env leanchecker OddsGeneralScratch` ran: exit 0, 38.2 s. A missing module gives exit 1 ("Could not find any oleans"), so the replay found and checked the module. My probes `CheckOddsProbes.lean` (importing the deriver's module) compile, six theorems on the three standard axioms, and replay: exit 0 (`lean_checks.log`):

- **P1** `sumOneWaves_iff`: `SumOneWaves h ↔ ChanceMerge h ∧ ChanceCertain h` (with `merge_family`, `sumOneWaves_of_merge_certain`).
- **P2** `oneReading_iff_regionAction`: (∃ V > 0, ∃ a, action(b_i) = a_i ∧ vol_i = V a_i for every i) ⟺ ∃ c, `RegionAction c b vol`.
- **P3** `volumeOdds_const_mul`: odds p (c·w) = odds p w for every c ≠ 0.
- **P4** `total_kept_by_dilation`: for every d, every a > 1, every g with period d·ln a, every intensity n0 and every k, the total of G(n) = n·g(ln n) over n_k(x) = (a^k)^(−d) n0((a^k)⁻¹x) equals its total over n0. Numerically (a = 2, d = 3, g = 2 + sin(2π ln n/(3 ln 2)), n0 the normalized Gaussian): 1.8759010690346725087 at k = 0, 1, 2, 3 (20 digits shown); G(n)/n takes 1.37569258781 and 2.62430741219 (12 digits) along two sequences to zero.

---

## 3. The instance requirement, line by line (T1 point 3)

| Case | General statement named | Hypotheses met because | Physics proved in the case? |
|---|---|---|---|
| `odds_gt_flat_iff` | C1 (`odds_lt_odds_iff`, w = 1) | w = 1 > 0; totals positive by its own hypotheses | no |
| SPEC card C1, `curved_odds_strictMono`, `curved_odds_gt_flat`, `slower_clock_*`, `held_rulers_favour_slower_clock` | C1 with w′ = w off i | R ≥ 0 from p ≥ 0, w > 0; w = 1/f on SA-4's form | no |
| `curved_odds_sub_flat` | none: an exact formula, not an order | — | no; fails the "instance of C1" line (K11) |
| `curved_region_odds_gt_flat` | C1 on two options | the coarse-graining identity (mathematics; 16 741 members) | no |
| `odds_from_held_geometry`, `iso_on_local_rulers` | C2 with `iso_instance` | γ = λ²h, λ > 0, det h > 0 | no |
| `held_volume_factor` (instance (I) of 2.2) | C2; the bridge `bridge_between_two_places` (general) | det `heldMetric` = 1/F (`CurvatureForm.lean`, not on the never-cite list) | no |
| `c3_odds_eq_f1_odds_iff`, `filtered_odds` | C3 | passes = every option; one direction | no |
| SPEC card C6 | C6-G with a = p w | `PhysVolOfOption` | no |
| Schrödinger's motion in SQ-D | SQ-D | NORM: modulus-one multiplier; DISP: |ψ_t| ≤ (2πκt)^(−d/2)∫|ψ_0| | no |
| B24's motion in SQ-D | SQ-D | NORM by D1; DISP by DISP-B24 (d = 3) | no (the motion's premises are B24's, K14, K15) |

Every case but one names its general statement, meets its hypotheses as shown, and proves no physics. Every general statement exists as scratch Lean or as an obligation with its derivation in the file (C7).

## 4. Strength against the carrier (T1 point 4)

- Stronger than the carrier: section 1 row 4, "E1 to E9's own steps ... are not available under B24's motion", against 5.3 (iii), "not established for B24's kernel here" (K12). Section 2.4, "both enter the odds", without P-WAVE-KEPT (K3). Section 2.2, "is closed as mathematics", against 8 item 3, "Not yet shown" (K1). Section 1 C5, "only CHANCE-LOCAL is left", without the exclusivity leaf (K7).
- Weaker than the mathematics allows (each a strengthening to add): C5 is an equivalence (P1), so `ChanceRule_goal` ⟺ SUM-ONE ∧ ChanceNonneg exactly (K8); only the ratios of the local factors enter the odds (P3), so the observer at infinite distance drops out (K10); REG0 is not only sufficient but needed on SQ-D's class as written (P4, K16).
- A condition dropped: Card C7 lacks 1 ≤ d (empty at d = 0, K17). No Lean hypothesis is unnamed.

## 5. The author's words (T1 point 5)

Each quotation compared with the archive (`git grep -F` in both archive folders): msg_55, msg_697, msg_933, msg_962, msg_991, msg_994, msg_955, msg_1058, msg_1331 are exact (msg_962 has a double space after "higher" in the archive; the derivation has one, as THEORY_COMMON 2a does). "I think the wave functions expand, but let's check the math." is in neither archive folder; it stands in B24 v0.1 line 17 as his quoted reply (K19). Each is used as a HINT, never as a carrier.

The derivation reports "No alarm". One conditional result reads against his words: under MEASURE-KEPT the other bodies' curvature does not enter the odds at the moment of the collapse (2.5), against "if collapse happens on space that has uneven cuvature, there is a higher probability it favours the higher curvature" (1 December 2026) and "The higher the curvature, the more likely the collapse." (4 December 2026). Its premises: MEASURE-KEPT, IMPORT (quantum mechanics on a curved space) and HINT (the second paper's line). By PREMISE_RULE 8 it decides nothing, and the conflict is his hint against that premise. The difference is real in the mathematics (`own_share_differs`), and both readings are listed; the report should say so in so many words (K6).

## 6. Rule 8, the pull, the tested hypotheses, the gate (T1 points 6 to 8; G1 to G10)

**Rule 8.** Section 8 names three premises as premises. Item 1 names what decides (E17) and says that under B24 the deciding comparison is not yet written. Item 3 names an observation. Item 2 names none and does not say what would have to be computed (K18 supplies it: the offset of the odds' centre, `offset_eq`, which P-WAVE-KEPT gives and MEASURE-KEPT sets to zero at the moment of the collapse).

**The pull.** No step concludes "cannot" on general relativity's description. The step where the author's sentence "the higher the curvature, the more likely the collapse" enters is 2.3: C1-G is stated in physical volume, and "curvature" enters through the reading of ln w as the curvature integrated along a path, shown on SA-4's form by `bridge_between_two_places` (W/C²). It is derived there for every two arrangements of physical volume, and the reading is the settled entry's own (THEORY_COMMON 2a: "both enter as the physical volume per unit of grid volume"). With P3, the reading needs only the ratios w_i/w_j, which on SA-4's form are exp((W_i − W_j)/C²), the integral of f · dr between the two places. The standard alternative (MEASURE-KEPT) is carried as an alternative, not adopted: the pull toward it is resisted, and K6 states the alarm.

**Tested hypotheses, both directions.** C1, C3, C6 (a)/(b): both directions proved and tried by random members (section 2.1). C5: the deriver proved one direction; P1 proves the other. C6-G: P2 shows it is an equivalence with REGION-ACTION when the reading a is left free. SQ-D: the converse (G = V·n keeps every total under NORM) is immediate; P4 shows the hypothesis REG0 cannot be removed on the class as written.

**The gate, for each result cited** (G10: GENERAL or SPECIFIC):

| Result | Verdict | Note |
|---|---|---|
| `share_lt_share_iff`, `vol_split`, `odds_from_local_rulers`, `sumOne_of_waves`, `chanceMerge_of_sumOne`, `chanceCertain_of_sumOne`, `chance_eq_share_of_sumOne`, `odds_join_iff_filtered`, `actionAtPlace_of_regionAction`, `regionAction_of_oneReading`, `total_near_of_faint`, SQ-D (C7) | GENERAL | the numbers 1, 2, 3 in C5 sit inside a transitive argument that needs them |
| `odds_lt_odds_iff` (of `share_lt_share_iff`, a = p w; general in p, w, w′), `flat_instance`, `odds_strictMono_general`, `iso_instance`, `regionAction_of_actionAtPlace` | INSTANCES (their docstrings should begin "Instance of `<general theorem>` (`<file>`)."; `iso_instance` and `odds_lt_odds_iff` do not, K23) | |
| `leading_coeff_eq` | SPECIFIC to cubics (d = 3, the allowed case); R = 1, 2, 3, 4 inside a transitive argument | Card C7 for every d needs the degree-d form, as the card says |
| DISP-B24 | GENERAL in ω, three distance coordinates (allowed) | d ≠ 3 cited, not shown, as written |
| `regionAction_of_oneReading` | G7 doubtful: with `a` free it is equivalent to its conclusion (P2); the reduction it stands for (4.4's Parseval step) has no Lean statement | for FREEZE: state the Parseval step as the card (for a Hilbert basis of L²(μ), the action of the coefficients of 1_Bψ is ∫_B|ψ|²dμ), or make C6 a step of C3's physics derivation |
| Cited, on file: `odds_eq_share_of_physical_volume`, `odds_gt_flat_iff`, `chance_eq_share`, `additive_unit_interval_linear`, `filtered_odds`, `bridge_between_two_places` | GENERAL | |
| Cited, on file: `curved_*`, `slower_clock_*`, `held_volume_factor`, `c3_odds_eq_f1_odds_iff` | INSTANCES | |

G8 as reported (N = 7, S = 0, W = 0, T = 1) is right; my own scratch adds no proof to the document (P1 and P3 are offered as additions to cards C5 and C1, P4 as the counterexample for 5.6; the controller decides at FREEZE).

---

## 7. Corrections (id, place, old words, new words, why)

None of these weakens a result. K1, K2, K3 and K4 put beside a claim a condition the derivation itself states in 2.2, 2.5 or 8; K12 makes a statement of failure exact.

| Id | Place | Old words | New words | Why |
|---|---|---|---|---|
| K1 | 2.2, after VOL-SPLIT's proof | "The "product of the own and local volume factors" (SPEC 3.6 (7); CurvedOdds D.3) is closed as mathematics." | "The product form of the physical volume, the own factor times the local factor, is mathematics for every metric (SPEC 3.6 (7) as worded). What CurvedOdds D.3 asks besides, the join of the wave's own ruler with the local rulers, is now the premise OWN-ON-RULERS (UNTRACED), as section 8, item 3 says." | own_i is defined as √det(h_i⁻¹γ_i); the physical content moved into OWN-ON-RULERS; 2.2 and 8 must agree |
| K2 | Section 1, row "1, C2", column "Rests on"; section 6, row P-WAVE-KEPT, column "Where used" | "OWN-ON-RULERS (E9 read on the local rulers) for the split's own factor"; "the comparison with the share without other bodies; ACTION-AT-PLACE's form p w" | "C2-G: P-AA-SAMPLE, or (C3 with C6) REGION-ACTION. C2 (the odds p w): also OWN-ON-RULERS, which as written (own_i · v0_i = V p_i) is P-WAVE-KEPT in readings (2.5) with E9 read on the local rulers"; "C2, through OWN-ON-RULERS (the same equation); the comparison with the share without other bodies; ACTION-AT-PLACE's form p w" | finding 1 of section 1 |
| K3 | 2.4 | "both enter the odds, as THEORY_COMMON 2a states it, and C1-G orders the odds by their product." | "both enter the physical volume for every γ, as THEORY_COMMON 2a states it, and C1-G orders the odds by it. They enter the odds as separate factors on P-WAVE-KEPT (2.5), under which the odds are odds p w; under MEASURE-KEPT the other bodies' factor cancels from the odds at the moment of the collapse (2.5)." | the derivation's own 2.5; every condition stays in the sentence |
| K4 | 4.2, last paragraph | "Under ONE-READING the volume half is the same premise C2 uses (OWN-ON-RULERS, E9 read on the local rulers):" | "Under ONE-READING the volume half is E9 read on the local rulers (vol_i = V a_i); with P-WAVE-KEPT (a_i = p_i w_i) it is C2's OWN-ON-RULERS, and with MEASURE-KEPT (a_i = p_i) MEASURE-KEPT's volume:" | 4.2's own point that REGION-ACTION does not need P-WAVE-KEPT |
| K5 | Section 6, new row after P-WAVE-KEPT | (none) | "\| MEASURE-KEPT \| √det γ_i · v0_i = V p_i: the wave's physical volume of the cell kept (2.5) \| IMPORT (quantum mechanics on a curved space: \|ψ\|²dV_h, ψ normalized on the curved geometry); the second paper's II-P line 536, HINT until rebuilt \| the alternative to P-WAVE-KEPT in 2.5 and 8 item 2; no result rests on it \|" | every premise labelled |
| K6 | Section 12, second paragraph | "No alarm: no result here reads against his words." | "Alarm, reported under PREMISE_RULE 8 (not a question): the conditional result of 2.5, that under MEASURE-KEPT the other bodies' curvature does not enter the odds at the moment of the collapse, reads against the author's words (1 December 2026: "if collapse happens on space that has uneven cuvature, there is a higher probability it favours the higher curvature"; 4 December 2026: "The higher the curvature, the more likely the collapse."). Its premise MEASURE-KEPT is an IMPORT (quantum mechanics on a curved space) and a line of the second paper (HINT until rebuilt), so it decides nothing: the conflict is his hint against that premise. Under P-WAVE-KEPT the result agrees with his words. What decides is the motion beside other bodies, his question A4, already with him." (the rest of the paragraph stays) | PREMISE_RULE 8; THEORY_COMMON 5 |
| K7 | Section 1, row "2, C5", both columns | "Of the three chance premises only CHANCE-LOCAL is left." / "CHANCE-LOCAL (UNTRACED; the form of COL-7 (a)), registry 2.1, two DEFINITIONS" | "Of the three chance premises only CHANCE-LOCAL is left; SUM-ONE also rests on the exclusivity of the outcomes (Part 3, `one_unit_outcome_is_placement`, on FIBRE-DATA and its leaves, UNTRACED). The reduction is exact: SUM-ONE over waves is equivalent to ChanceMerge with ChanceCertain (`sumOneWaves_iff`), so `ChanceRule_goal` is equivalent to SUM-ONE with ChanceNonneg." / add "; exclusivity (Part 3, UNTRACED leaves)" | section 6 already lists the leaf; P1 |
| K8 | Section 9, card C5 | statement ending "∧ ∀ p, 0 ≤ p → p ≤ 1 → h p = p" | add a second statement, `theorem sumOneWaves_iff {h : ℝ → ℝ} : SumOneWaves h ↔ ChanceMerge h ∧ ChanceCertain h` (proved in `reviews\check_odds_scripts\CheckOddsProbes.lean` with `merge_family`) | an equivalence carries more than one direction (G6) |
| K9 | 4.3, last paragraph | "(No Lean statement yet; it is two lines of algebra, a step inside C6's physics proof, not a proof of its own.)" | "(On file: GRN-26 of `OBJECT_GRANULARITY_v0.1.md`, H_t/ω_t = Q on every clock dτ = f dt, DERIVED for a complete packet of one frequency, no Lean. The derivation above extends it to every packet, mode by mode, on the reading that the conversion by f acts on each mode's energy and frequency. It is a step inside C6's physics proof, not a proof of its own.)" | G2: call what is on file |
| K10 | 2.3, after "...the wave's share weighted by the exponential of the integrated curvature." | (none) | "Only the differences K_i − K_j enter: multiplying every local factor by one nonzero number leaves every option's odds unchanged (`volumeOdds_const_mul`, CHECK-ODDS P3). On SA-4's form w_i/w_j = f_j/f_i = exp((W_i − W_j)/C²), with W_i − W_j the integral of f · dr between the two places (`bridge_between_two_places`): the observer at infinite distance drops out of the odds, and no place is singled out." | strength; PROOF_GATE G4 |
| K11 | 2.3, instances table, row 3 | "`curved_odds_gt_flat`, `curved_odds_sub_flat`" | row 3: "`curved_odds_gt_flat`"; new row: "\| `curved_odds_sub_flat` \| w = 1, w′_j = 1 off i, in the exact difference odds p w′ i − odds p w i = p_i(w′_i S − w_i S′)/(S S′), S = Σ_j p_j w_j, S′ = Σ_j p_j w′_j (the first line of C1's cross-multiplication) \| its formula; C1 gives only the sign \|" | not an instance of C1 by substitution (G6 if the specific theorem is scrubbed) |
| K12 | 5.3 (i); section 1, row 4 | "The numerical check (5.8) shows it: for every Gaussian intensity ... (1.719631862 at t = 2, 1.336702665 at t = 5, in the check's units, 10 significant digits shown)." / "E1 to E9's own steps (the Gaussian family, the Abel inversion, the analytic kernel) are not available under B24's motion." | "In general: the Fourier transform of a complex Gaussian wave is a complex Gaussian; multiplied by e^(−iω(k)t), whose exponent is not quadratic in k, it is not one, so the evolved wave is not a complex Gaussian. The toy calculation of 5.8 illustrates that its intensity is not a Gaussian intensity either; it carries nothing." / "E1 to E9's own steps do not run under B24's motion as written: the Gaussian family is not closed, so the Abel inversion has nothing to invert, and the analytic kernel is not established for B24's motion." | PROOF_GATE 5a (no sentence cites a toy calculation as a reason); section 1 matched to 5.3 (iii) |
| K13 | 5.8 | "the largest intensity falls to 5.660591494 × 10⁻⁵ and 4.796793251 × 10⁻⁵ at t = 20 (the plateau's first rises, from 0.01709649089 to 0.09243245823 at t = 2, as its inner edge focuses at the centre," and "The plateau's total is 0.9999987596 rather than one: a quadrature error of the grid, the same at every t." | "the largest intensity falls to 5.6593965 × 10⁻⁵ (plateau, 8 digits) and 4.79679326 × 10⁻⁵ (Gaussian, 9 digits) at t = 20 (the plateau's first rises, from 0.0169871928 (1/norm₀) to 0.09215818 at t = 2, at r ≈ 0.399, as its inner edge focuses near the centre," and "The plateau's total is 0.9999987596 rather than one: the k grid stops at 24 and leaves out 1.2384 × 10⁻⁶ of the norm, the same at every t." Also: the script prints only the digits its grids carry (k grid to at least 120; no division by r near r = 0) | section 2.3: rule 11 (never pad digits) |
| K14 | 5.2, first sentence | "B24 v0.2 (load bearing on its domain): on continuous space and time," | "B24 v0.2 (9 November 2026; a working file older than the v0.6 axioms, so its results D1 and D2 are HINT until rebuilt here, THEORY_COMMON 2a; derived there for one body alone on continuous space, on G1 to G6): on continuous space and time," | THEORY_COMMON 2a, "Not sources" |
| K15 | 5.2 and section 6, B24's row | "G4 (p = ħk; OBSERVED, "from memory; still to be read at the source" in B24)"; "G5 (every frame valid; the phase the same in every frame; the second half a reading, UNTRACED)"; "G6 (the Lorentz form; "required by observations", as B24 gives it)" | "G4 (p = ħk; UNTRACED until read at a primary source: B24 gives it as observed, "from memory; still to be read at the source")"; "G5 (every frame valid: HINT, the author's words as B24 quotes them, a law on the law list; the phase the same in every frame: a reading, UNTRACED)"; "G6 (the Lorentz form of special relativity: IMPORT; B24 anchors it on observations named in the Introduction, not read at a primary source)" | PREMISE_RULE 4: six labels; OBSERVED needs a primary source |
| K16 | 5.6, after "the bounds above are what is shown." | (none) | "On SQ-D's class as written, REG0 cannot be dropped. For every d ≥ 1, every a > 1 and every bounded measurable g with a positive lower bound, periodic with period d · ln a and not constant (for instance g(s) = 2 + sin(2πs/(d ln a))), the motion U_tψ(x) = a^(−⌊t⌋d/2) ψ(a^(−⌊t⌋)x) keeps the norm, spreads every wave to zero largest intensity, sends radial smooth compactly supported waves to such waves, and keeps the total of G(n) = n·g(ln n) for every wave and every t (`total_kept_by_dilation`, CHECK-ODDS P4), while G(n)/n has no limit at zero intensity and G is not V·n. So without REG0 the bounds are all that holds on the class. Not yet understood: whether REG0 can be dropped on the narrower class of norm-keeping one-parameter groups that commute with every shift of place (G1, G2), to which B24's and Schrödinger's motions belong and these dilations do not." | T1 point 8; sharpens 5.6 |
| K17 | Section 9, card C7 | "theorem square_from_dispersion {d : ℕ} ..." and "*Member:* G = V·y with Schrödinger's motion." | add the hypothesis `(hd : 1 ≤ d)` (or a line that at d = 0 the hypotheses are inconsistent, so the statement is empty there); "*Member:* G = V·y with the dilation motion of 5.6 (NORM and DISP by a change of variables, no Fourier analysis); with Schrödinger's motion once its instance file exists." | the edge of the class; a member the Lean writer can build now |
| K18 | Section 8, item 2 | "Observation: none named yet (EP-11 item 4)." | "Observation: none named yet (EP-11 item 4). What would have to be computed: the offset of the odds' centre from the wave's own centre c, Σ_i p_i w_i (x_i − c)/Σ_i p_i w_i (`offset_eq`, `centre_eq_odds_mean`, exact), which P-WAVE-KEPT gives and MEASURE-KEPT sets to zero at the moment of the collapse, set against where the outcomes of one prepared wave fall across a difference of clock rates." | T1 point 6 |
| K19 | Section 0, last bullet of the author's setup | "On the motion between collapses (9 November 2026, B24):" | "On the motion between collapses (9 November 2026, as B24 v0.1 quotes him, `B24_MATH_v0.1.md` line 17; not in the archive folders):" | the quotation's source |
| K20 | Section 0; section 1, the line under the table; 5.4 step 3 | "every curvature counting"; "Proofs counted by the gate (G8)"; "Every admitted shape." | "every curvature entering"; "Proofs reported under the gate (G8)"; "Every admitted profile." | WORDS ("count", "shape"); `check_words.py` flags the first two. ("rule 7", "Rule 9" name working rules: they stay in a working file and leave any page.) |
| K21 | 5.2, note | "the Geometry file states this on each internal space's modes (GEO-X-20), not on M3,1's." | "the Geometry file states it as "Free evolution between collapses, every space" (GEO-X-20), with Lean named only for internal Forms; no object file writes M3's modes (4.4, WAVE-ON-PLACES)." | the entry's title says every space |
| K22 | 2.2, after Theorem C2-G | (none) | "Each vol_j is read by the observer on a platform at option j, and the sum adds these readings with no conversion: that is part of P-AA-SAMPLE's content (UNTRACED). Under ONE-READING the sum is a sum of actions, which 4.3 shows are the same number for every observer on a platform." | GR_PROMPT section 4: name the observer of every amount |
| K23 | Scratch docstrings, for the Lean writer | `iso_instance` "P-AA-ISO is the instance ..."; `odds_lt_odds_iff` "C1 on the odds `p w`: ..." | begin each with "Instance of `vol_split` (`OddsGeneral.lean`)." and "Instance of `share_lt_share_iff` (`OddsGeneral.lean`)." | SERIES_COMMON 3, instance files |

---

## 8. What is not yet understood (exact statements)

1. Whether every measurable G with a constant positive finite total under B24's free motion is V·n without REG0, on the class of norm-keeping one-parameter groups that commute with every shift of place (P4's counterexample lies outside that class).
2. Whether the Gaussian intensity family is closed under B24's motion for some width other than the one of the toy calculation: shown in general only for the complex Gaussian wave (K12); the intensity's departure is computed for width 1.
3. As the derivation states, unchanged by this check: CHANCE-LOCAL from the three objects; OPT-PLACE, PART-RESTRICT, WAVE-ON-PLACES (also undefined in the v0.3 candidates); which of P-WAVE-KEPT and MEASURE-KEPT the motion beside other bodies gives; LT-P17a, b from the three objects; REG0 from them.

## For the author

No question. Searched before deciding so: both archive folders for each quotation (section 5) and for "expand", "check the math"; the report folders `LEAN\gemini\reports\proofs\` (`ODDS_CurvedOdds.md`) and the collapse library's `reports\ODDS-JOIN\REPORT.md`; the object files for "What an option is", GRN-26, GEO-X-20.

- **Alarm, told and not asked** (K6): under MEASURE-KEPT, an IMPORT from quantum mechanics on a curved space and a line of the second paper, the other bodies' curvature would not enter the odds at the moment of the collapse; that reads against your words of 1 December ("there is a higher probability it favours the higher curvature") and 4 December ("The higher the curvature, the more likely the collapse."). It decides nothing; under P-WAVE-KEPT the odds rise with the other bodies' curvature as you wrote. Your question A4 (the wave's motion between collapses), already with you, is what decides between the two.
- **REG0**, on the law list (UNTRACED): with it, a free motion that keeps the norm and spreads gives the square; without it, only bounds, and on the class as written a counterexample (K16).
- **The toy calculation** of the derivation (T = 1), with its digits corrected (K13).
