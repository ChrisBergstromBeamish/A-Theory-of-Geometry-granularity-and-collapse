**State: DONE (Mon Dec  7 12:17:34 PST 2026, by `date`; read from 11:54 PST).** The independent check, one review round, of `docs\object-geometry\derive\DERIVE-RULERS-FDR.md` (DONE, UNCHECKED, 345 lines) and its scripts `rfdr1_general.py`, `rfdr2_worked_two_point_amounts.py`. Written by Claude alone: no sub-agent, no Codex. Read first: `PHYSICS_RULES.md` (instructions 7 to 14), `PREMISE_RULE.md`, `PROOF_GATE.md`, `GR_PROMPT.md`, `PHYSICS_IRON_MAN_PROTOCOL.md` with its additions A to E of 7 December, `WATERING_EXAMPLES.md`, `PHYSICS_KNOWN_FALSE.md`, `GR-Dec 3\project\WORDS.md`. Then the derivation whole, its two scripts (re-run: 28 of 28 and 14 of 14 True, outputs identical to the stored ones line by line), and its sources at the places named: the author's messages msg_1213, msg_1219, msg_1228/1229, msg_1244, msg_1559, msg_1560 in `GR-Dec 3\chris_words`; Document 6's NU-1 and NU-2 (`doc6\parts\p09_s7.html`); `doc6\derive\LAW_DERIVATION.md` (H-P, D0-S, D0-R), `RULERS_DERIVATION.md` (steps 7 and 8), `RULERS_BY_POINT_AMOUNTS.md` (whole), `BRIDGE_PROOF.md` (statement, line 115); `rulers_two_bodies\R7\DERIVE_R7.md` (R7-1 to R7-6) and `check_R7\CHECK_R7.md` (F-1, F-4); `force-gravity-overlap\SPEC.md` (W7); Lean `FieldEquations\CurvatureForm.lean` lines 30 to 44 and 410 to 534 (read only, no build: `heldMetric`, `held_vector` at 458, `heldRulers` at 504, `held_lapBeltrami` at 525, each with the hypothesis that the force is not zero, as the derivation says) and `General\Scale.lean` (`bridge_between_two_places`, line 432); the differences list `theory_repo\docs\textbook-differences\textbook-differences.html`.

# CHECK-RULERS-FDR · the independent check of the lengths between places by the author's method

"The derivation" is DERIVE-RULERS-FDR; its sections are written §n. Scripts of this check, in `CHECK-RULERS-FDR_scripts\`: `crf1_general.py` (general, exact, sympy: 23 of 23 True), `crf2_independent_worked.py` (WORKED EXAMPLE, not load bearing: the derivation's §11 recomputed with code written afresh, 60-digit mpmath, other formulas and other quadrature: 9 of 9 True), `crf3_corrections_check.py` (each "Old:" text of section 10 found exactly once in the derivation; the derivation with every correction applied, run through `check_words.py` and `check_hedges.py`). Each output beside its script. The scripts carry nothing; each statement below carries its own argument.

---

## 1. Verdicts

**Per result.**

| Result | Verdict | In one line |
|---|---|---|
| FDR-1 (the step's point amount in A's units; "exactly when") | **AGREE** | Recomputed; the statement, its uniqueness, the limit and the Lean form LC-1 hold as written, for every C, G, f, g. Its "none where the forces cancel" is a statement in A's units (P12, section 2). |
| FDR-1b (places where the forces cancel exist) | **AGREE AFTER CORRECTION, NARROWING** (K-5) | (i) and (ii) hold. "The centre of every body with spread content is such a place" is not carried: the argument gives one place, the least clock rate. |
| FDR-2 (δr → 0: W, the clock, the amounts, the bridge) | **AGREE AFTER CORRECTION, NARROWING** (K-6) | Holds at full strength for every arrangement, place and path. "The observer let go at rest at P passes Q" needs f_P ≥ f_Q, as the bridge itself states (BRIDGE_PROOF line 115). |
| FDR-3 (item 1's rods in one grid; law (T) as the superposition; the lengths) | **AGREE** on its premises, with the labels corrected (K-25, K-26) | Recomputed. It rests on P12 and P7, both readings by assistants (UNTRACED), not HINT. |
| FDR-4 S1 | **AGREE AFTER CORRECTION** (K-2, K-3, K-8, K-9) | The no-limit statement holds (R7-1). The sentence "no rods at x₀ give these [the own distances from x₀] for every u" fails exactly where H is a multiple of the identity (crf1 (f1) to (f4)); the conclusion, no rods at x₀, stands there through the circumference (a cone, ratio 2πf₀). Its premise list omits the one premise it turns on, P12. |
| FDR-4 S2, S3 | **AGREE** (called, on file) | S2 is item 1 against R4, on R4's labelled premises. On file and not cited: R7-4 finds the same beside each of two bodies (a pointer only: it is kept to the first power of the amounts, an approximation that drops every higher power). |
| FDR-5 (the units of the matching; R4 by the same method) | **AGREE AFTER CORRECTION** (K-10, K-20 to K-23) | (i) omits the case f = N, g = 0 (the empty point amount), which is the case that removes S1. (ii) is on file in substance (RULERS_BY_POINT_AMOUNTS T8.5 with T1.3): LC-4 is not new. (iii) holds. |
| §10 (NU-1's readings) | **AGREE AFTER CORRECTION** (K-11) | Its closing sentence says item 1 "does not give the lengths" at the places where the forces cancel; its own FDR-4 gives the own lengths of paths through them. |
| §11 worked example | **AGREE** | Every printed number recomputed independently to the digits shown (crf2). |
| §12 (for the author) | **AGREE AFTER CORRECTION** (K-12) | Rewritten: the stop where the forces cancel belongs to A's units, not to the method; D0-S is the second calculation on file that does his steps. |
| §13 alarm A-1 | **CORRECTION** (K-13, K-14) | S1 rests on P12, an assistant's reading (UNTRACED). It is not a finding of mathematics against the author's words, and his own temporary observer (msg_1219) removes it. A-2: **AGREE**. |
| §14 premise table, law list | **AGREE AFTER CORRECTION** (K-15 to K-18) | P12 missing; P7 labelled HINT. |
| §15 (the premise of general relativity) | **AGREE AFTER CORRECTION** (K-19) | Fails the takeaway test by one clause (section 7). |
| §16, §17 (gate, Lean cards) | **AGREE AFTER CORRECTION** (K-20 to K-23) | G2 for FDR-5 (ii) and LC-4; G8 becomes N = 1 new (LC-2), LC-1 and LC-4 as parts of R3-1. |
| §0, §3 | **AGREE AFTER CORRECTION** (K-1, K-4, K-24) | "The calculation the author remembers" names one of two calculations on file; D0-S does his steps for the clock. |

**Per reading of his words** (section 4 gives each with its premises and sources).

| Reading | Verdict |
|---|---|
| R1. The point amount matched to the clock rate and the holding acceleration at the step's place, in A's units (item 1; CS-P15, D0-R, C3, reading (α)) | A reading his words allow. Gives W and the bridge (every place), law (T) as the superposition, and the lengths between every two places wherever the places with no force and f < 1 are isolated. Gives no rods at those places and none on an open region of them; inside round content its rods are not R4's. **Does not close NU-1.** |
| R2a. The whole distribution's total amount at one fixed centre | **Fails his step**: its steps are the arrangement's on a connected region only where f is a constant times its clock; for an arrangement that is not round its sum of steps is not W. It is also not set "for the new position". |
| R2b. The whole distribution's total amount, as the observer at the step's place reads it (𝓜_tot/f), at the distance where its step is the arrangement's | New here. A value and continuous rods at every place, the places where the forces cancel included; W and the bridge; path independent. **Not R4 inside round content** (crf1 (d)); rods not differentiable where the forces cancel (crf1 (c4)). |
| R2c. The total in the step point amount's own units, the same number at every step | One number carried between observers: the textbooks' fixed number (`PHYSICS_KNOWN_FALSE.md` U-2; GR_PROMPT section 3). **Not used.** |
| R2d. The total placed where its own clock rate is f | **Fails his step**: its step is not the arrangement's, and its sum of steps depends on the path wherever \|∇F\| changes along a surface of equal clock rate (crf1 (e3)); its rods are R1's. |
| R3. A cluster of point amounts, re-set at each step (msg_1244; the compositions C1 to C5 on file) | C3 is R1, C5 is R4's own (R4 below); C1 fails law (T), C2 gives different rods for different divisions of one content, C4 depends on the order (RULERS_BY_POINT_AMOUNTS T7.3, checked). **Does not close NU-1.** |
| R4. The content inside the surface of equal clock rate through the place, at its area radius (D0-S's point amount; C5; the member s = r(c)) | Gives R4 exactly for every round arrangement, rods with a value at every place, W and the bridge. For an arrangement with a nondegenerate mountain-pass place of the clock rate its rods jump across the surface of equal clock rate through it. **Does not close NU-1.** Its clock form, D0-S, does his steps literally. |
| R5. His temporary observer at a place where the mathematics has no value, as a scale factor (msg_1219) | At a place where the forces cancel the step's point amount exists in that observer's units (the empty one) and the rods are δ there (crf1 (a)). **Removes S1's non-existence**; by itself it fixes the units at that place only. |
| R6. The setup carried from step to step | Depends on the path wherever dg ∧ df ≠ 0 (5.1, on file); not "for the new position". |
| R7. The integral between observers P and Q (T8) | The bridge, every place, every rods; **fixes no length** (the β-family). |
| R8. δr as a step on the platforms' own rods | Lengths are then an input; the method gives W only (§7 (ii)). |

No reading on file or found here gives, for every arrangement, rods that have a value and are continuous at every place, meet law (T) and give R4 on every round arrangement. NU-1 stands as the one function of place (§9 (iii)); S1 does not stand as a stop of the method.

---

## 2. The premise table and the law list, audited first (PREMISE_RULE, "A check audits the premise table and the law list first")

1. **A premise is missing: item 1 itself.** Every result from FDR-3 on rests on the choice of the step's point amount as the one matched in A's units (N ≡ 1, the member s_A). The derivation states it as "the brief's item 1" and "the coordinator's reading of his words" (§2, last paragraph) and FDR-5 names it as the input the method leaves, yet the premise table (§14) has no row for it and A-1's premise list (§13) leaves it out. It is an assistant's reading of the author's words: UNTRACED (PREMISE_RULE points 2 and 5: "An assistant's restatement of a hint is the assistant's"). Added as **P12** (K-16). On file the same was found on 3 December: "Reading A is a statement about one family, the free observers at rest at infinite distance; read in another observer's units it is a different statement. The failures of step 7 are its consequences." (`RULERS_DERIVATION.md` step 8).
2. **P7 is labelled HINT; it is an assistant's reading.** The label HINT is for "Chris's own typed words, quoted exactly" (PREMISE_RULE point 4). P7 (his δr read as a step of one grid of labels, the step's point amount's area radius laid along the force) is not in his words; it is written in the derivation's own words "in this reading". Label: UNTRACED until the author says yes to it (K-15, K-17, K-25, K-26). The same practice stands on file for H-P ("HINT ..., in my reading", LAW_DERIVATION Step 3) and for P7 in RULERS_BY_POINT_AMOUNTS; this check corrects only the derivation under check and reports the practice.
3. **A-1 says "No UNTRACED premise ... is the reason for S1".** With P12 and P7 labelled as they are, that sentence is false (section 6; K-14).
4. **The law list** names H-P, premise 4, special relativity at a place (IMPORT, reduced by SR-L18, SR-L19), P7 and R4's premises: complete once P12 is added. No law of general relativity, no expansion in G, no fixed amount carried between observers, nothing of paper 1: confirmed by reading the whole file. No entry of `PHYSICS_KNOWN_FALSE.md` is stated or set out to be proved.
5. **Labels of results.** FDR-1 (mathematics on P2, P3, P5), FDR-1b (mathematics), FDR-2 (DERIVED by substitution; Lean), FDR-5 (ii) (identities on R4's premises): right. FDR-3 and FDR-4 S1: DERIVED on P12 and P7 (UNTRACED readings) with H-P and premise 4 (HINT), not "on HINT premises" (K-2, K-25).

---

## 3. The author's setup in his words, and the readings his words allow

**His words** (HINT; each from `GR-Dec 3\chris_words`).

The author (7 December 2026, msg_1560): "It follows directly from f dot dr. We already did this. Basically, you can always model a mass distribution as a point mass. So, you do that, and then take f dot dr for the delta r. Then, you model a mass distribution as a point mass for the new position and do the delta r. Keep doing that, and make delta r go to zero. Basically, we already know how to integrate f dot dr for an arbitratry mass distribution. As before, this might have been done as a calculation and not a lean proof. Then, we forgot the calculation because we're expecting a lean proof."

The author (7 December 2026, msg_1559), on "Whether one set of rulers can stand in for h is not yet understood.": "yes, except I think this is understood by us"

The author (3 December 2026, msg_1244): "Our idea is that we can always model the arrangement as a clusted of point masses while we do the integral. We'd need to change the setup of the point masses for each step of the integral, but this is the general idea. We already know how to do the integral of f dot dr. So, we can borrow that math here."

The author (3 December 2026, msg_1228): "We already showed this, it's just f dot dr."

The author (3 December 2026, msg_1213): "I think the way to solve it is to show how for any point in space, this can be modelled with a point mass when we do the integral of f dot dr."

The author (3 December 2026, msg_1219): "As a caveat, there is a place at the causal boundary where the math might be undefined. We should be able to use a temporary frame of reference where it is defined at that point. Then, we can use the frame of reference as a scale factor to infer the math."

**His setup, stated in his words before any calculation:** model the distribution as a point amount; take f · dr for δr; model it again as a point amount "for the new position"; repeat; δr → 0; the integral of f · dr for an arbitrary distribution is already known; where the mathematics has no value at a place, use a temporary observer there as a scale factor. Nothing in this check changes it.

**What his words fix, by mathematics.** "Take f dot dr for the delta r" fixes the step: the point amount of the step lies on the line of the force through the step's place (T1.2) and, at each distance s, has the amount read there m_s = g s²/G (T1.3); its own clock there is Y_s, Y_s² + 2sgY_s/C² = 1. "For the new position" fixes that it is set afresh at each place (5.1). What is left is one number at each place: the distance s, or equally its own clock Y_s, or equally the units N = f/Y_s in which it is matched (T1.5; FDR-5). **Every reading of his words on what each step is modelled as is a choice of that number**, or it is not the arrangement's step. The readings below are the choices his words allow, and two that the questions exclude.

**Two calculations on file do "integrate f dot dr for an arbitrary distribution" by point amounts.** (a) SB-4 and D0-R: 1 − f² = (2G/C²)∫ρ̃/\|x − y\| in one grid, each element a point amount at its place; on item 1's rods this is law (T) (FDR-3 (iii)). (b) D0-S (LAW_DERIVATION, DERIVED, the form Document 6 adopted, "D0-R is not made Q1's answer; D0-S, D0-A and D0-K are"): "For every place x with f(x) < 1, the whole distribution, in the integral of f · dr from x out to infinite distance, is a sequence of point amounts, exactly: at each clock surface crossed on the way out, the complete amount inside it ..., at the area radius of that surface; this holds at the places where the forces cancel too." Read for the clock, (b) is his msg_1560 step for step: a point amount, f · dr over the step, a point amount again for the new position, the step to zero. Which of the two the author remembers is his to say; the derivation names (a) only, as "The calculation the author remembers" (§3), an assistant's statement about his memory (K-1, K-24).

---

## 4. Item 1: each reading tested against the same questions

The questions, for each: (Q1) has it a value at every place with f > 0, the places where the forces cancel included; (Q2) does δr → 0 give the lengths between places for an arrangement that is not round; (Q3) is the result the same for every path; (Q4) does it meet law (T) and the bridge. Added, because R4's line is the author's approved line (msg_712) and every reading has to give it on round arrangements: (Q5) R4. Premises are listed per reading; P2 = law (T) with H-P (HINT reading), P3 = the point amount's clock and rods (premise 4, HINT; special relativity at a place, IMPORT reduced), P7 = the grid reading (UNTRACED), P12 = A's units at every step (UNTRACED).

**R1, item 1** (premises P12, P7, P2, P3; sources FDR-1 to FDR-4, R7-1, RULERS_BY_POINT_AMOUNTS 5.4 row 1, T5 item 2).
- Q1: no at every place where the forces cancel with f < 1 (FDR-1); there the rods of the neighbouring steps have no limit where the second derivatives are invertible (R7-1, CHECK_R7 F-1, recomputed in rfdr1 (i1) and worked example (6)), and on an open region of such places (inside every empty round shell) it gives no rods at all.
- Q2: yes on P7, and more than the derivation's §10 and §12 say: the rods are bounded between δ and δ/f² (rfdr1 (j1), (j2)), so the own length of every path, and the length between every two places, exists for every arrangement whose places with no force and f < 1 have no interior. What has no value is the rods at those places and the curvature there.
- Q3: yes (the rods are a function of place; §7 (iv)). Q4: law (T) exactly where the force is not zero (CF-12, CF-13); the bridge at every place (FDR-2).
- Q5: outside all round content yes; inside round content and in every empty gap inside a round shell no (S2; `cr3_round.py` (e)); at the centre of a round body the ratio of a small circle's circumference to its own radius is 2πf(0). On file and not cited by the derivation: beside each of two bodies its rods form a cone, against the rods that premise 4 gives there (R7-4, CHECK_R7 F-4; kept to the first power of the amounts, an approximation that drops every higher power, so a pointer only).
- Verdict: does not close NU-1. Its failure that matters is Q5 (S2); its failure at Q1 belongs to P12 (section 6).

**R2a, the whole total at one fixed centre** (premises P3 for that point amount; mathematics).
- On a connected region, d ln f = d ln f_c along every step exactly when f/f_c is constant there (mathematics). For an arrangement that is not round, f is not one point amount's clock up to a factor, so the steps are not the arrangement's and the sum of steps is not W: it fails "take f dot dr for the delta r" and Q4 (the bridge). It also keeps one point amount for every step, against "for the new position". Q1: no value at its own centre. Excluded.

**R2b, the whole total as read at the step's place, at the distance where its step is the arrangement's** (premises P2, P3, P7, A3.3 for the amount read, 𝓜_tot/f; new here; crf1 (c), (d)).
- It is the member of T1.5 with m_s = 𝓜_tot/f: s = √(G𝓜_tot/(fg)) (crf1 (c1)).
- Q1: yes. As g → 0, q = sg/C² = √(G𝓜_tot g/f)/C² → 0, so Y → 1 and the rods tend to δ, whatever the direction of the force does (crf1 (b2), (b3), (c3)); at such a place its point amount is at infinite distance (q = 0) and the rods there are that limit, δ. The rods are continuous at the places where the forces cancel and not differentiable there: (1/Y² − 1)/√g → 2√(G𝓜_tot/f)/C² ≠ 0 (crf1 (c4)), so the curvature has no bound around them.
- Q2: yes, rods bounded on every bounded region. Q3: yes. Q4: the bridge yes (its step is the arrangement's, T1.3); law (T) becomes div(Y∇f) = 4π(G/C²)ρ̃ with Y a function of f and \|∇f\|, the equation for f; that it has a positive solution for every distribution is the form of NU-7 here.
- Q5: outside all round content yes (s = r, Y = f; crf1 (d2), (d3)); inside round content no: s = r√(𝓜_tot/𝓜_in) > r, and Y decreases in s (crf1 (d1), (d4), (b4)), so its rods are not R4's. Inside an empty round shell with nothing inside it, g = 0 and Y = 1: flat, as R4's D1.
- Verdict: removes S1, fails Q5. Does not close NU-1.

**R2c, the total fixed in the point amount's own units at every step.** One number for the amount of energy carried from observer to observer: GR_PROMPT section 3 ("Never carry one number for the amount of energy from one observer to another"), Test 1, `PHYSICS_KNOWN_FALSE.md` U-2. Named so that no later reading takes it; not used.

**R2d, the total placed where its own clock rate is f** (premises P3, P7; crf1 (e)).
- Its distance L_tot/(1 − f²) and its holding acceleration C²(1 − f²)²/(2fL_tot) (crf1 (e1), (e2)) are not the arrangement's g in general: fails the step. In the grid its step is the 1-form ψ(F)∇F/\|∇F\| · dx, and curl(ψ(F)∇F/\|∇F\|) = ψ(F)∇(1/\|∇F\|) × ∇F (crf1 (e3)), zero exactly where \|∇F\| is the same along each surface of equal clock rate: its sum of steps depends on the path wherever it is not (the derivation's worked example (7) is such a surface). Its rods are R1's (Y = f), with R1's S1. Excluded.

**R3, the cluster re-set at each step** (msg_1244; RULERS_BY_POINT_AMOUNTS T7, checked by CHECK-RULERS-3). Nothing is free once the elements' lendings are combined; the combination is the open item. C1 (lendings added in the inverse form) fails law (T) for every pair of separated elements (r3_9 (a)); C2 (direct form) gives different rods for different divisions of one content (requirement (M) on file); C3 is R1; C4 depends on the order of the elements; C5 is R4 below. Does not close NU-1.

**R4, the content inside the surface of equal clock rate through the place, at its area radius** (premises P2, P3, P7, D0-S; RULERS_BY_POINT_AMOUNTS 5.4 row 2, 5.5, T5, T8.5).
- Q1: yes (Y = 1 where g = 0; 5.5). Q2: yes, the rods are bounded on every bounded region (Y in (0, 1], bounded away from 0 where sg is bounded). Q3: yes. Q4: the bridge yes; law (T) as the equation for f.
- Q5: yes, exactly, inside the amount, in every gap and at the centre (T5, T8.5; FDR-5 (ii) writes it in units N = f/Y).
- For an arrangement whose clock rate has a nondegenerate mountain-pass place (every arrangement with two or more separated least clock rates below 1 has one), the component of the surface of equal clock rate through a place changes there, its area radius jumps, and the rods jump across that whole surface wherever g ≠ 0 on it (5.4 row 2; Morse theory). The lengths between places still exist (bounded rods); the rods are not continuous there, against the class (K).
- Verdict: does not close NU-1; it is the reading whose clock form (D0-S) is his msg_1560 step for step.

**R5, his temporary observer as a scale factor** (msg_1219; premises P2, P3; crf1 (a)). In the units of a reference with clock value N, the step's point amount exists exactly when (f < N and g > 0) or (f = N and g = 0) (FDR-1 with f/N for f; crf1 (a1) to (a3)). At a place where the forces cancel it exists exactly when N = f there, the observer at that place, and it is the empty one: the rods there are δ. This is Document 6's NU-2 ("from the observer at the centre, whose clock is the unit there, they have a value") for every place where the forces cancel. Continuity at that place needs the units of the neighbouring steps to tend to it: every member of T1.5 whose distance stays bounded near the place has rods tending to δ there (crf1 (b3)). R5 alone fixes the units at that place only.

**R6, R7, R8.** On file (5.1; T8; §7 (ii)), as in section 1.

**The curvature readings** (s = (R₁ + R₂)/2, 1/√(κ₁κ₂), 2/(κ₁ + κ₂); NU-1's "the radii from its curvatures"): on file, each with no value at a whole class of places (5.4 rows 3 to 5). Not readings of his words; named because NU-1 lists them.

---

## 5. Item 2: FDR-1 to FDR-5 and the worked example, recomputed

**FDR-1.** Recomputed by hand and in rfdr1 (a) to (c): with law (T) on the balls, 𝓜 = fgs²/G; the clock becomes f² = 1 − 2fgs/C², linear in s with the one root s_A = C²(1 − f²)/(2fg), and 𝓜_A = C⁴(1 − f²)²/(4Gfg). g = 0 forces 𝓜 = 0 and f = 1; f = 1 with g > 0 forces 𝓜 = 0 and then gs² = 0, none. The Lean form of LC-1 checked by hand in both directions under 0 < f ≤ 1, 0 ≤ g. Class every C, G, f, g: GENERAL. Quantifiers exact. Its "there is none" is a statement about a point amount whose own clock is read in A's units (P5 with P12); in the units N = f of the observer at the place the empty one meets both equations (crf1 (a)). FDR-1 says nothing false about this; the uses of it in FDR-4 and A-1 drop the qualifier (K-7, K-9, K-13).

**FDR-1b.** (i) holds for every continuous f with f → 1 at infinite distance and f < 1 somewhere (extreme values; Fermat needs f differentiable, which the class gives). The sentence "The centre of every body with spread content is such a place" is not carried by the argument, which gives one place, the least clock rate (the same sentence stands on file in RULERS_DERIVATION step 7 (i)). In item 1's own clock the forces add (FDR-3 (iii)), and inside a body on which the force of the rest of the content is larger at every place than its own, the forces cancel nowhere. Narrowed (K-5). (ii): the mountain-pass theorem needs two strict local minima and the Palais–Smale condition, which f → 1 at infinite distance gives below the level 1: holds. (iii) holds.

**FDR-2.** A Riemann–Stieltjes sum of d ln f along a rectifiable path on which f is continuously differentiable and positive tends to ln f(Q) − ln f(P): holds for every path; the chain is `clock_eq_exp_neg_fdr_integral_path` and `bridge_between_two_places` by substitution (Scale.lean line 432 read: its conjuncts carry Γ, the ratios, the chain, and the factor of the rods for an observer whose energy factor obeys the step). The words "the observer let go at rest at P passes Q with γ = Γ(P, Q)" need f_P ≥ f_Q (BRIDGE_PROOF line 115: "Take f_P ≥ f_Q, so Γ ≥ 1 (otherwise exchange P and Q and use 1/Γ, A4)"); in the worked example f_P < f_Q. Narrowed to the bridge's own statement (K-6). Labels right.

**FDR-3.** (ii): det h = 1/f², h⁻¹, √(det h)h⁻¹∇f = f∇f, g = C²\|∇f\| (rfdr1 (d1) to (d4)), and by hand. (iii): ½ΔF = 4π(G/C²)ρ̃ with F → 1 gives 1 − F = (2G/C²)∫ρ̃/\|x − y\| (Δ(1/\|x\|) = −4πδ); law (T) is stated where the force is not zero (CF-13), and with F twice continuously differentiable the equation extends to the isolated places where the forces cancel by continuity, and on an open region of them both sides are zero: the superposition holds at every place. s_A = (1 − F)/\|∇F\|, L_A = (1 − F)²/\|∇F\| (rfdr1 (d5), (d6)); one point amount gives itself (rfdr1 (e)). (iv): the bounds and the path statements hold. GENERAL on P12 and P7. The Lean citations are right: `heldMetric` (:416), `held_vector` (CF-12, :458) and `held_lapBeltrami` (CF-13, :525) carry the hypothesis that the force is not zero; `heldRulers` (:504) is the definition (CS-P15).

**FDR-4.** S1: R7-1's statement and proof read (DERIVE_R7 2.1): for H invertible, n → Hu/\|Hu\| along the ray u, every direction is reached, and h has no limit. The second sentence of the S1 bullet is narrower than written: the limit of (own distance/grid distance)² along u is q(u) = 1 + κ(u·Hu)²/(u·H²u), κ = 1/f₀² − 1; in an eigenbasis q(e₁) + q(e₂) − q((e₁ + e₂)/√2) − q((e₁ − e₂)/√2) = κ(h₁ − h₂)²/(h₁² + h₂²) (crf1 (f1)), which every quadratic form makes zero, so q is a quadratic form exactly when every eigenvalue of H is the same. Then q = 1 + κ in every direction (crf1 (f3)): the rods δ/f₀² give every own distance from x₀, and the derivation's sentence fails there. That case is the least clock rate of every round body (H a multiple of the identity). The conclusion holds there through the circumference: the rods across n = u are δ, so a small grid circle about x₀ has the own circumference 2πε against the own radius ε/f₀, ratio 2πf₀ ≠ 2π (crf1 (f4), the last line of the argument), and no rods at x₀ give both. The worked example's (9/5)(1/F₀ − 1) is the case h₁ = −2λ, h₂ = λ (crf1 (f2)). Corrected (K-8). S2, S3: called, on file, AGREE.

**FDR-5.** (i) recomputed (rfdr1 (g1), (g2)); missing the second case (f = N, g = 0) of FDR-1 in units N, the one that answers A-1 (K-10). (ii): rfdr1 (h1) to (h3) are identities; the content is on file as RULERS_BY_POINT_AMOUNTS T8.5 ("R4's inside-out ruler is the step's line with s = r, and the step's point amount is then exactly the content read there, m_s = 𝓜_in/f") with T1.3 ("its own complete amount is M_s = Y_s m_s"): M_s = Y𝓜_in/f = 𝓜_in/N with N := f/Y (crf1 (g1)). The derivation's G2 "not on file" is wrong (K-20, K-23); the reading in units of R4's reference is its own contribution, and it is right. (iii) holds, called.

**Worked example (§11).** Re-run: identical output. Recomputed with code written afresh (crf2): F_P, F_Q exact; f_P, f_Q, Γ, ln Γ to 40 digits; s_A, L_A at P and Q and g(P) to 30; the two own lengths by Gauss–Legendre to 30; the area of the surface through P and its area radius, profile by `findroot` and an end substitution, to the 25 digits shown; x₀, F₀, λ to 40; the two own lengths through x₀ and the two values of \|∇F\| to 30. Every printed digit matches. Instruction 11: digits shown are stated on every line; nothing rounded is carried. The arrangement of the example is two point amounts, outside the class f > 0 near each of them; every place it uses has F ≥ 13/16 or lies near x₀ (F₀ = 0.854…): no statement of the example uses a place outside the class. It is marked WORKED EXAMPLE and is reported to the author (G8, W = 1).

---

## 6. Item 3: alarm A-1, its premises and labels, and whether it reads against his words

**The result A-1 reports.** Item 1 gives no rods at the places where the forces cancel with f < 1, which every arrangement with content has (S1), and inside round content its rods are not R4's (S2). It reads against msg_1560, msg_1559 and msg_1228 if those are read as saying that item 1 gives the lengths for every arrangement.

**Premises of S1, with labels, exactly.**

| Premise | Label | What it carries in S1 |
|---|---|---|
| P12: the step's point amount matched in A's units at every step (N ≡ 1; member s_A) | UNTRACED (the brief's item 1, an assistant's reading of msg_1560) | the non-existence (FDR-1 in A's units) and the no-limit (the factor 1/f₀² − 1 ≠ 0) |
| P2: law (T) on the balls around a point amount, fgs² = G𝓜 | DERIVED from H-P (HINT reading, on the law list) and D12 (OBSERVED) | the non-existence |
| P3: the point amount's clock f² = 1 − 2G𝓜/(C²s) and its rods | DERIVED in its class, with premise 4 (HINT) and special relativity at a place (IMPORT, reduced) | the non-existence ("no amount, clock rate 1"); the rods 1/f along the force |
| P7: the common grid | UNTRACED (an assistant's reading of his δr) | the rods as a field on one grid, hence the no-limit statement |
| The class: rods with a value and two continuous derivatives at every place with f > 0 | the class, as written on file by assistants | that "no limit" is a failure |
| Mathematics: extreme values, Fermat, the mountain-pass theorem, the ray argument of R7-1 | mathematics | that such places exist, and the no-limit |

**Finding.** The non-existence in S1 rests on P12 with P2 and P3; take P12 away and it is gone: in the units of the observer at the place (N = f there) the step's point amount exists and is the empty one (crf1 (a); R5), and every member of T1.5 with a finite distance at the place has rods there (RULERS_BY_POINT_AMOUNTS 5.5). The no-limit rests on P12 and P7: every member with sg → 0 at the place has rods tending to δ there (crf1 (b3)), every member whose distance stays bounded near it among them (R4), and R2b too, whose distance grows only as 1/√g (crf1 (c3)). RULERS_DERIVATION step 8 (3 December) and Document 6's NU-2 say the same on file. So:

- **A-1 is not a finding of mathematics against the author's words.** It rests on P12, an assistant's reading, which runs against two of his own hints: msg_543 (The author (24 November 2026, msg_543): "If they don't, we might be making the same mistake as schwarzchild, not updating the rules/scale/clock so it matches the frame of reference we're doing the calculation in.") and msg_1219 (the temporary observer as a scale factor where the mathematics has no value). Under instruction 7 it is no reason to tell him that his idea fails, and his msg_1219 is the reading that removes it.
- **Another reading removes the stop: yes.** R5 at each such place; R2b and R4 at every place.
- **What does stand, with its premises.** No reading on file or found here meets Q1 to Q5 and continuity for every arrangement: R1 fails Q5 inside round content (S2; premises: R4's own, P8: premise 4 for a rigid body and for the outside at each step of R4's build-up, HINT; premise 6, STUB-AT-ONCE; special relativity at a place, IMPORT reduced; RULERS_FROM_CYCLES Step 5, HINT; the line approved by the author, msg_712); R2b fails Q5 (the same premises); R4 fails continuity across the surface through every mountain-pass place (the class (K)); C1 fails law (T) (H-P). None of these rests on an unreduced IMPORT or on paper 1. This is NU-1, the one function of place of FDR-5 (iii), and it is a gap in what is derived, not a failure of his words: his words leave the number open, and the derivation has not found the choice that meets every requirement.
- **The derivation's own A-1 text** says rightly "it does not say that the author's idea fails" and "What stops is one reading"; it says wrongly "No UNTRACED premise ... is the reason for S1" and leaves out 5.5, step 8 and NU-2 (K-13, K-14).

**A-2** (the brief asked for "defined for every arrangement with f > 0"): reported as derived, not forced: AGREE. With P12 it is not defined at those places; without P12 the brief's phrase holds for R2b, R4 and R5.

---

## 7. Item 4: the takeaway test (PHYSICS_IRON_MAN_PROTOCOL.md, addition A)

Every sentence of the derivation that touches general relativity or textbook physics, with the line "a reader of this sentence concludes ___ about the textbooks' statement", against the differences list.

| Place | A reader concludes | Against the list | Result |
|---|---|---|---|
| Header: "No sentence here sets anything beside Einstein's equations ... nothing is compared (the author's msg_1190)" | nothing about the textbooks' statement | nothing to weaken | passes |
| §3 row "The work of 27 November": "kept to the first power of the amounts (an approximation: it drops every higher power; it fails the number test)" | that the first-power treatment of two bodies drops every higher power and is not used | PROOF_GATE G3: such a treatment never passes the number test | passes |
| P3, P4, P8: "special relativity at a place (IMPORT, reduced ...)" | that one textbook relation enters at a place, labelled | labelled, not defended | passes |
| §14 law list: "No law of general relativity, no expansion in G, no fixed amount carried between observers, and nothing of paper 1 is used." | the textbook objects are not premises here | as the list asks | passes |
| §15: "for an arrangement that is not round, the method leaves one function of place, N(x). The burden is on that premise." | that for an arrangement that is not round the textbook premise (lengths only from field equations solved for the whole arrangement) still offers a source of the lengths | the list: "Every textbook result built on his definition holds only inside those circumstances. Such results include: his field equations applied to arbitrary arrangements"; and with his one fixed number "not even his time–time equation for empty space holds around a nonzero amount, for every arrangement and every rulers (Document 7, (3)), and ... with the clock step kept no rulers give a solution (Document 8, (2))" (WATERING_EXAMPLES item 1) | **fails** by one clause: K-19 adds it, naming only what fails (no comparison is computed, msg_1190) |

The list's own line for this item, "One metric for every observer, for lengths: the computation by the integral of f · dr is owed." (Part II), stands with NU-1 as corrected here.

---

## 8. Item 5: words and hedges

- `check_words.py` on the derivation: 0 in our own sentences, 0 in Lean names, 17 inside the author's quoted words (each on a line led by "The author ("). Read by hand for the words of `WORDS.md` the checker does not list: no "field" as a thing, no "process", no "pull", no "shape", no "weight", no "fit" or "tune"; "rods" and "rulers" for h, as on file.
- `check_hedges.py`: 1 hit, §3 line 69 ("an approximation"): the sentence names the approximation and what it drops, and no result uses it; accounted, as the derivation says.
- The derivation with every correction of section 10 applied (crf3, in the scratch copy only): `check_words.py` 0 in our own sentences; `check_hedges.py` the same one accounted hit.
- This file: `check_words.py` 0 in our own sentences (the author's words only on lines led by "The author ("). `check_hedges.py`: every hit is the word "approximation", each accounted: R7-4 named as kept to the first power of the amounts with what it drops, every higher power (sections 1 and 4), so it is cited as a pointer and carries nothing; the derivation's own §3 sentence quoted in section 7; this bullet's report of the scanner's hit on the derivation. No statement of this check rests on an approximation.

---

## 9. Accounting under instruction 9 (no watering down)

**Where the derivation is weaker than its mathematics, or leaves a result out.**
1. §10 and §12 say item 1 "does not give the lengths" at the places where the forces cancel and "stops" there; its own FDR-4 gives the own length of every path through isolated such places and the own distance from such a place to each neighbour. The weaker wording assumes, without saying so, that lengths between places need rods at every point: general relativity's premise of one smooth metric for the lengths. Restored (K-11, K-12).
2. A-1 leaves out three results on file that answer it: RULERS_BY_POINT_AMOUNTS 5.5 (every member with a finite distance has rods where the forces cancel), RULERS_DERIVATION step 8 (the failures of step 7 are the consequences of one family's units) and Document 6's NU-2. Left out, they let a reader take S1 for a failure of the author's method. Restored (K-13, K-14).
3. §15 leaves the textbooks' field equations standing as a possible source of the lengths for an arrangement that is not round (section 7; K-19).

**Where this check makes a statement narrower, and why** (each told here in so many words).
1. FDR-1b: "The centre of every body with spread content is such a place" becomes the place of least clock rate. The sentence was not carried by the argument; in item 1's own clock it is false for a body on which the rest of the content acts more strongly than its own content at every place inside it (K-5).
2. FDR-2: "the observer let go at rest at P passes Q" gets the bridge's own hypothesis f_P ≥ f_Q (K-6). Nothing of the bridge is weakened: with P and Q exchanged it holds for every pair.
3. FDR-4 S1: "no rods at x₀ give these [distances from x₀] for every u" holds where H is not a multiple of the identity; where it is, the distances from x₀ are those of δ/f₀². The conclusion "no rods at x₀" is kept at full strength, carried there by the circumference (K-8).
4. FDR-5 (ii) and LC-4: called from file instead of new (K-20 to K-23). The result is unchanged; one proof fewer (G2).

**Where this check makes the derivation stronger.** S1 is shown to be a property of P12, not of the method (K-2, K-4, K-9, K-10, K-13, K-14); the round class is closed by D0-S's reading as well as by FDR-5 (ii) (K-1); the lengths through the places where the forces cancel are stated (K-11, K-12); §15's takeaway (K-19).

**Labels changed.** P7 from HINT to UNTRACED (an assistant's reading); P12 added, UNTRACED. A label is not a result: no result is weakened by it, and the results that rest on P7 and P12 say so.

---

## 10. Corrections

Each "Old:" text occurs exactly once in `DERIVE-RULERS-FDR.md` (checked by `crf3_corrections_check.py`); applied in the order given.

**K-1** (§0 item 1: two calculations on file).

Old:
```text
1. **The calculation already done is on file** (section 3). Read as the brief's item 1 (at each step, the point amount whose clock rate and holding acceleration at the step's place are the arrangement's), the author's method is the calculation of the second paper's draft
```
New:
```text
1. **Two calculations already done are on file** (section 3), one for each of two choices of the step's point amount. D0-S (LAW_DERIVATION): the integral of f · dr from a place out to infinite distance, at each surface of equal clock rate crossed the content inside it as one point amount at its area radius, set afresh at each step, exact for every distribution and with a value where the forces cancel; it is for the clock, and read for the rods it is the member s = r(c), which gives R4 for every round arrangement (RULERS_BY_POINT_AMOUNTS 5.4 row 2, T8.5). And, read as the brief's item 1 (at each step, the point amount whose clock rate and holding acceleration at the step's place are the arrangement's, in A's units: P12), the calculation of the second paper's draft
```

**K-2** (§0 item 5: what FDR-4 rests on).

Old:
```text
**FDR-4, where this reading stops (GENERAL, DERIVED; mathematics with HINT premises, no IMPORT in the core).**
```
New:
```text
**FDR-4, where this reading stops (GENERAL, DERIVED; mathematics on this reading's choice of A's units at every step, P12, and on the grid reading P7, both assistants' readings, UNTRACED, with H-P and premise 4, HINT; no unreduced IMPORT). Every other choice of the step's point amount with a finite distance at those places has rods there (RULERS_BY_POINT_AMOUNTS 5.5; FDR-5 (i)).**
```

**K-3** (§0 item 5).

Old:
```text
no rods at that place give the own distances to its neighbours.
```
New:
```text
no rods at that place give the own distances between the places near it.
```

**K-4** (§0 item 7).

Old:
```text
It does not answer NU-1 for every arrangement: it stops at S1.
```
New:
```text
It does not answer NU-1 for every arrangement: inside round content its rods are not R4's (S2), and where the forces cancel with f < 1 it gives no rods (S1), a property of matching in A's units that every other choice with a finite distance at those places does not have (FDR-5 (i); RULERS_BY_POINT_AMOUNTS 5.5; Document 6, NU-2).
```

**K-5** (FDR-1b (i)).

Old:
```text
The centre of every body with spread content is such a place.
```
New:
```text
The place of least clock rate is such a place; which bodies hold such a place inside them this argument does not fix.
```

**K-6** (FDR-2, the statement).

Old:
```text
the observer let go at rest at P passes Q with γ = Γ(P, Q) and reads Q's rods
```
New:
```text
the observer let go at rest at P passes Q with γ = Γ(P, Q), P the place of the higher clock rate (otherwise P and Q exchange, BRIDGE A4), and reads Q's rods
```

**K-7** (FDR-1, its laws and imports).

Old:
```text
the non-existence in steps 2 and 3 uses law (T) on balls and "no amount, clock rate 1" only.
```
New:
```text
the non-existence in steps 2 and 3 uses law (T) on balls and "no amount, clock rate 1" only, with the clock rate read in A's units (P12): in the units of the observer at the place, N = f there, the empty point amount meets both (FDR-5 (i)).
```

**K-8** (FDR-4 S1, the own distances from x₀).

Old:
```text
, and no rods at x₀ give these for every u.
```
New:
```text
. Where H is not a multiple of the identity, no rods at x₀ give these for every u: a quadratic form q has q(e₁) + q(e₂) = q((e₁ + e₂)/√2) + q((e₁ − e₂)/√2), and here, for eigenvectors e₁, e₂ of H with eigenvalues h₁ ≠ h₂, the two sides differ by (1/f₀² − 1)(h₁ − h₂)²/(h₁² + h₂²). Where H is a multiple of the identity, these are the distances of the rods δ/f₀², and a small circle about x₀ has the own circumference 2πε against the own radius ε/f₀, the ratio 2πf₀. Either way no rods at x₀ give the own distances between the places near x₀ (CHECK-RULERS-FDR, crf1 (f1) to (f4)).
```

**K-9** (FDR-4, its laws and imports).

Old:
```text
S1: H-P, premise 4, P7 (HINT), special relativity at a place (IMPORT, reduced) through P3's rods; the non-existence itself: H-P only.
```
New:
```text
S1: P12 (A's units at every step, UNTRACED), P7 (an assistant's reading of the author's words, UNTRACED until he says yes to it), H-P and premise 4 (HINT), special relativity at a place (IMPORT, reduced) through P3's rods; the non-existence itself: H-P with P12 (FDR-5 (i)).
```

**K-10** (FDR-5 (i)).

Old:
```text
the matched point amount exists with s > 0 exactly where f < N with g > 0 (rfdr1 (g2))
```
New:
```text
the matched point amount exists with s > 0 exactly where f < N with g > 0 (rfdr1 (g2)), and is the empty one exactly where f = N with g = 0 (FDR-1 with f/N for f; CHECK-RULERS-FDR crf1 (a)): at a place where the forces cancel it exists exactly in the units of the observer at that place, the author's temporary observer of msg_1219
```

**K-11** (§10, closing paragraph).

Old:
```text
and the lengths at every place where the force is not zero (FDR-3); it does not give the lengths at the places where the forces cancel with f < 1, which every arrangement with content has (FDR-4, S1).
```
New:
```text
and the lengths at every place where the force is not zero (FDR-3), with the own length of every path that meets the places where the forces cancel with f < 1 only at isolated places; at those places, which every arrangement with content has, it gives no rods and no curvature (FDR-4, S1), a property of its choice of A's units (P12), and inside round content its rods are not R4's (S2).
```

**K-12** (§12, the paragraph for the author: replaced by section 11 of this check).

Old:
```text
Your method, read the way the files give it (at each step, the point amount that has the arrangement's own clock rate and holding acceleration at that place), is the calculation we did: the second paper's "Curved Space from f · dr", with the clock 1 − f² = Σ 2G𝓜/(C²r) in one grid and the rulers along the force at f and across it unchanged, and with Lean statements on file for every place where the force is not zero. Taken step by step with δr → 0, it gives for every arrangement and every path the integral of f · dr, the clock rates, the amounts each observer reads and the change of the rulers between every two observers: that is the bridge, proved in Lean, and it is shown at full strength. It also gives the platforms' own lengths at every place where the force is not zero, and there law (T) is exactly your superposition of point amounts. It stops at the places where the forces cancel and the clock rate is below 1 (the centre of every body, and every place between bodies where the forces cancel): no point amount has a clock rate below 1 with no force, so that step gives no rulers there, and inside a round body the rulers it gives are not R4's. The same method, with the point amount of each step matched in the units of R4's reference for that sphere, gives R4 exactly: every round arrangement is closed this way, inside the amount and at the centre, where the step's point amount is empty. For an arrangement that is not round, what is not yet understood is the one input your words leave open: in whose units the point amount of each step is matched at a place whose surface of equal clock rate is not round. Everything else in the method is shown.
```
New:
```text
Your method, taken step by step with δr → 0, gives for every arrangement, every place and every path the integral of f · dr, the clock rates, the amounts each observer reads and the change of the rulers between every two observers: that is the bridge, proved in Lean, shown at full strength, the places where the forces cancel included. For the lengths between places, taking f · dr for each δr fixes the point amount of each step up to one number at each place: its distance along the line of the force, or, the same thing, the units in which it is matched. Two calculations on file do your integral of f · dr for an arbitrary distribution by point amounts, and they are two choices of that number. Matched in A's units at every step (the second paper's "Curved Space from f · dr", 1 − f² = Σ 2G𝓜/(C²r) in one grid), the method gives the platforms' own lengths between every two places of every arrangement whose places with no force and a clock rate below 1 are isolated, and there law (T) is exactly your superposition of point amounts; it gives no rulers at those places themselves, and inside a round body its rulers are not R4's. With the content inside the surface of equal clock rate through each place as the point amount, at that surface's area radius (D0-S, the integral of f · dr out to infinite distance that Document 6 uses for the clock), the method gives R4 exactly for every round arrangement, inside the amount and at the centre, and rulers with a value at every place; for an arrangement that is not round its rulers jump across the surface of equal clock rate through every place between two least clock rates where the forces cancel. The places where the forces cancel are not where your method stops: matched in the units of the observer at such a place, as your temporary observer of 3 December does, the point amount there is the empty one and the rulers have a value; only matching in A's units has none there, and that choice is an assistant's reading of your words, not yours. What is not yet understood is that one number at a place whose surface of equal clock rate is not round: the choice that gives R4 on every round arrangement and rulers with a value and continuous at every place, with law (T), for every arrangement; in the terms of the physics, how the rulers inside a region change when the content outside it changes the integral of f · dr inside unequally from place to place. Each choice tested fails one of these requirements; the requirements rest on R4 (your approved line, on its labelled premises), on law (T) (H-P, your hint as we read it) and on continuity of the rulers (the class), and none of the failures rests on an unreduced import. Everything else in the method is shown.
```

**K-13** (§13, A-1, its premise list).

Old:
```text
- Premises of S1, with labels: law (T) on the balls around a point amount
```
New:
```text
- Premises of S1, with labels: P12, matching in A's units at every step (the brief's item 1; UNTRACED, an assistant's reading of the author's words); law (T) on the balls around a point amount
```

Old:
```text
the common grid (P7, HINT, the reading of his δr that makes lengths an output)
```
New:
```text
the common grid (P7, an assistant's reading of his δr that makes lengths an output; UNTRACED until he says yes to it)
```

Old:
```text
The non-existence itself (FDR-1 steps 2 and 3) uses law (T) on balls and "no amount, clock rate 1" only.
```
New:
```text
The non-existence itself (FDR-1 steps 2 and 3) uses law (T) on balls and "no amount, clock rate 1" only, with the clock rate read in A's units (P12); in the units of the observer at the place the empty point amount meets both (FDR-5 (i)).
```

**K-14** (§13, A-1, its finding).

Old:
```text
- No UNTRACED premise and no unreduced IMPORT is the reason for S1. The premises are the author's own hints (H-P, premise 4, P7) and mathematics.
```
New:
```text
- The reason for S1 is P12, matching in A's units at every step, an assistant's reading of the author's words (UNTRACED), with P7, also an assistant's reading (UNTRACED); no unreduced IMPORT enters. On file, RULERS_DERIVATION step 8: "Reading A is a statement about one family, the free observers at rest at infinite distance; read in another observer's units it is a different statement. The failures of step 7 are its consequences." Every other choice of the step's point amount with a finite distance at those places has rods there (RULERS_BY_POINT_AMOUNTS 5.5); in the units of the observer at the place the step's point amount is the empty one (FDR-5 (i)), the author's temporary observer of msg_1219; Document 6's NU-2 states it for the place of least clock rate: "from the observer at the centre, whose clock is the unit there, they have a value". So S1 is not a finding of mathematics against the author's words: it is a property of P12, which runs against two of his hints (msg_543, msg_1219), and under instruction 7 it is no reason to tell him that his idea fails. What stands is NU-1 itself: no choice on file meets R4 on round arrangements, a value and continuous rods at every place, and law (T), for every arrangement.
```

**K-15** (§14, the premise table: P7's label).

Old:
```text
| HINT (msg_1560, msg_1244, in this reading), with P3 |
```
New:
```text
| An assistant's reading of the author's words (msg_1560, msg_1244): UNTRACED until he says yes to it (PREMISE_RULE points 2 and 5), with P3 |
```

**K-16** (§14, the premise table: P12 added).

Old:
```text
| P11 | A length takes no factor between observers' units | DERIVED (Document 6 3.3 (i), with the bridge) | FDR-5 (i) |
```
New:
```text
| P11 | A length takes no factor between observers' units | DERIVED (Document 6 3.3 (i), with the bridge) | FDR-5 (i) |
| P12 | Item 1: the step's point amount is the one whose clock rate and holding acceleration at the step's place are the arrangement's, the clock rate read in A's units at every step (N ≡ 1; the member s_A of T1.5) | UNTRACED: the brief's reading of the author's words (msg_1560), which fix the step and leave the units (FDR-5); against his msg_543 and msg_1219 | FDR-3, FDR-4 (S1, S2), section 10, section 13 |
```

**K-17** (§14, the law list).

Old:
```text
**New premises: none beyond P7, which is the author's hint written out.**
```
New:
```text
**New premises: P12 (A's units at every step: the brief's item 1, UNTRACED) and P7 (an assistant's reading of the author's δr, UNTRACED until he says yes to it).**
```

**K-18** (§14, laws and imports per result).

Old:
```text
FDR-3: H-P, premise 4, P7, special relativity at a place.
```
New:
```text
FDR-3: P12 and P7 (UNTRACED readings), H-P, premise 4, special relativity at a place.
```

**K-19** (§15, the takeaway).

Old:
```text
for an arrangement that is not round, the method leaves one function of place, N(x). The burden is on that premise.
```
New:
```text
for an arrangement that is not round, the method leaves one function of place, N(x), and the textbooks' field equations do not supply those lengths: applied to arbitrary arrangements they hold only where the integral of f · dr between all objects is zero (the differences list, Part I), and with his one fixed number in every observer's law not even his time–time equation for empty space holds around a nonzero amount, for every arrangement and every rulers (Document 7, (3)). The burden is on that premise.
```

**K-20** (§16, gate, FDR-5's G2).

Old:
```text
the identity "R4 is item 1 in R4's units" is not on file (searched R4, RULERS_FROM_CYCLES, RULERS_BY_POINT_AMOUNTS)
```
New:
```text
the identity "R4 is item 1 in R4's units" is on file in substance: RULERS_BY_POINT_AMOUNTS T8.5 (R4's ruler is the step's line with s = r, m_s = 𝓜_in/f) with T1.3 (M_s = Y_s m_s), by substitution N := f/Y_s (CHECK-RULERS-FDR crf1 (g1)); RULERS_DERIVATION step 8 carries the change of units
```

**K-21** (§16, gate, FDR-5's G8).

Old:
```text
| new general N = 1 (LC-4), if Document 6 states it |
```
New:
```text
| none new: LC-4 is T1.3 (R3-1) with T8.5, written as a part of R3-1 if Document 6 states it |
```

**K-22** (§16, G8 for the derivation).

Old:
```text
new general proofs proposed N = 3 (LC-1, LC-2, LC-4; each only if Document 6 states its claim)
```
New:
```text
new general proofs proposed N = 1 (LC-2), with LC-1 and LC-4 written as parts of R3-1 (proposed 3 December, not built), each only if Document 6 states its claim
```

**K-23** (§17, LC-4's G2).

Old:
```text
G2: not on file (searched R4, RULERS_FROM_CYCLES, RULERS_BY_POINT_AMOUNTS).
```
New:
```text
G2: by substitution from RULERS_BY_POINT_AMOUNTS T1.3 (M_s = Y_s m_s) and T8.5 (m_s = 𝓜_in/f at s = r), N := f/Y_s; as a Lean statement it is one line of R3-1 (proposed 3 December, not built), written with it.
```

**K-24** (§3, the first row of the table).

Old:
```text
| **The calculation the author remembers.** The second paper's draft
```
New:
```text
| **A calculation on file that is item 1** (which calculation the author remembers is his to say; D0-S, four rows below, does his steps for the clock). The second paper's draft
```

**K-25** (FDR-3, class, premises, labels).

Old:
```text
**Class**: GENERAL at every place where the force is not zero, on P7. **Premises**: P2, P3, P7, mathematics. **Label**: DERIVED on P7 (HINT) and P3 (premise 4, HINT). **Unreviewed laws and imports**: H-P, premise 4, P7 (HINT); special relativity at a place (IMPORT, reduced) through P3.
```
New:
```text
**Class**: GENERAL at every place where the force is not zero, on P12 and P7. **Premises**: P2, P3, P7, P12, mathematics. **Label**: DERIVED on P12 and P7 (assistants' readings, UNTRACED) and P3 (premise 4, HINT). **Unreviewed laws and imports**: P12, P7 (UNTRACED); H-P, premise 4 (HINT); special relativity at a place (IMPORT, reduced) through P3.
```

**K-26** (§4, the definition of the grid).

Old:
```text
- **The common grid (P7, HINT reading)**:
```
New:
```text
- **The common grid (P7, an assistant's reading of the author's words, UNTRACED)**:
```

---

## 11. The answer to the author, as the mathematics carries it

Your method, taken step by step with δr → 0, gives for every arrangement, every place and every path the integral of f · dr, the clock rates, the amounts each observer reads and the change of the rulers between every two observers: that is the bridge, proved in Lean, shown at full strength, the places where the forces cancel included. For the lengths between places, taking f · dr for each δr fixes the point amount of each step up to one number at each place: its distance along the line of the force, or, the same thing, the units in which it is matched. Two calculations on file do your integral of f · dr for an arbitrary distribution by point amounts, and they are two choices of that number. Matched in A's units at every step (the second paper's "Curved Space from f · dr", 1 − f² = Σ 2G𝓜/(C²r) in one grid), the method gives the platforms' own lengths between every two places of every arrangement whose places with no force and a clock rate below 1 are isolated, and there law (T) is exactly your superposition of point amounts; it gives no rulers at those places themselves, and inside a round body its rulers are not R4's. With the content inside the surface of equal clock rate through each place as the point amount, at that surface's area radius (D0-S, the integral of f · dr out to infinite distance that Document 6 uses for the clock), the method gives R4 exactly for every round arrangement, inside the amount and at the centre, and rulers with a value at every place; for an arrangement that is not round its rulers jump across the surface of equal clock rate through every place between two least clock rates where the forces cancel. The places where the forces cancel are not where your method stops: matched in the units of the observer at such a place, as your temporary observer of 3 December does, the point amount there is the empty one and the rulers have a value; only matching in A's units has none there, and that choice is an assistant's reading of your words, not yours. What is not yet understood is that one number at a place whose surface of equal clock rate is not round: the choice that gives R4 on every round arrangement and rulers with a value and continuous at every place, with law (T), for every arrangement; in the terms of the physics, how the rulers inside a region change when the content outside it changes the integral of f · dr inside unequally from place to place. Each choice tested fails one of these requirements; the requirements rest on R4 (your approved line, on its labelled premises), on law (T) (H-P, your hint as we read it) and on continuity of the rulers (the class), and none of the failures rests on an unreduced import. Everything else in the method is shown.

**The alarm, with its premises.** A-1 (the method stopping where the forces cancel) rests on P12, matching in A's units at every step (UNTRACED, an assistant's reading), with P7 (UNTRACED), law (T) on balls (H-P, HINT reading), the point amount's clock (premise 4, HINT; special relativity at a place, IMPORT reduced) and the class; it is removed by his msg_1219 and by every other choice with a finite distance at those places. It is not a finding against his words. Unreviewed laws and imports under the answer: H-P, premise 4, special relativity at a place (reduced), R4's own premises, P7 and P12.

---

## 12. Token estimate, checks on this file, and files

**Token estimate.** About 0.33 million tokens for this check: about 0.28 million read (the derivation and its scripts about 45 thousand; the instructions, the words and the author's messages about 30 thousand; RULERS_BY_POINT_AMOUNTS about 40 thousand; the other sources at the lines named about 35 thousand; tool output and re-reads the rest) and about 50 thousand written (this file, three scripts, reasoning).

**Checks on this file.** `check_words.py` and `check_hedges.py` run on this file and on the derivation with every correction applied, by `crf3_corrections_check.py`; results in its output. Every quotation of the author is on a line led by "The author (" or inside section 3's quoted block of his words.

**Files.** In `TR\docs\object-geometry\reviews\`:
- `CHECK-RULERS-FDR.md` (this file).
- `CHECK-RULERS-FDR_scripts\crf1_general.py` and `crf1_general_output.txt`: (a) FDR-1 in units N, the empty case; (b) the family of T1.5 and the limit of its rods where g → 0; (c), (d) reading R2b; (e) reading R2d and its curl; (f) the own distances from x₀, every H; (g) LC-4 from T1.3 and T8.5. 23 of 23 True.
- `CHECK-RULERS-FDR_scripts\crf2_independent_worked.py` and `crf2_independent_worked_output.txt`: WORKED EXAMPLE, not load bearing; the derivation's §11 recomputed afresh. 9 of 9 True.
- `CHECK-RULERS-FDR_scripts\crf3_corrections_check.py` and `crf3_corrections_check_output.txt`: every "Old:" text found exactly once; the corrected text in the scratch copy run through `check_words.py` and `check_hedges.py`.

No other file was changed.
