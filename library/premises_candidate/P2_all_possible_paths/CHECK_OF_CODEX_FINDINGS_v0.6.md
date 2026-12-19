# Check of Codex's findings on premise 2, version 0.6

18 December 2026. Written by a Claude helper for the lead. Codex's reply: `codex_check_v0.6/REPLY_check_math.md`, read whole (1161 lines); the file checked is `PREMISE_2_MATH_UNDER_EACH_SENTENCE_v0.6.md`, read whole. Each finding was checked by the helper's own working, by hand and, where a number or a matrix could be computed, by a small Python program (exact fractions, sympy, mpmath at 60 digits, numpy). The corrections are the 57 pairs of `PAIRS_v0.6_to_v0.7.json`, numbered P1 to P57 below in the order of the file and of the document; they are not applied. A program checked that every old text occurs exactly once in version 0.6, that no two overlap, that they apply in order, that no sentence S changes, that the key line for DEFINITION is unchanged, that the mark of the helper's additions occurs seven times (and once in the version line), and that every item name of version 0.6 is still there.

This is the second issue of this file and of the pairs, after the lead's four changes of 18 December 2026 (section 0 below).

Line numbers "l." are those of Codex's reply. Verdicts: CONFIRMED (the finding holds as Codex states it), PARTLY (it holds in part; the reason says which part), WRONG (it does not hold).

**Tally.** 279 findings: 267 CONFIRMED, 12 PARTLY, 0 WRONG (C2-1 to C2-8 are eight findings on one line). Of these, 134 lead to a correction (many findings share a pair) and 145 need none (version 0.6 already says it, or the finding reports a limit of what Codex could see, or it confirms what the file states). The 12 PARTLY: M3f-c, M6-f, M9a-b, S12-D6, M13b-b, S13-D3, S16-D2, M19b-b, A14, D3, C3-2, C3-6 (C3-2 repeats M3f-c). In the first issue of this file C3-1 was PARTLY; on the lead's word that a DEFINITION claims nothing it is CONFIRMED.

**Does a result of the document change?** No result labelled MATHEMATICS was false, and none is weakened. What changes:

1. A DIFFERENCE line was wrong in substance: under S5, "the wave's share over the steps of t does [fix τ_t]". At N = 3 every pair τ, −2 − τ gives the same complete wave, so the wave fixes τ only when τ = −1; at N = 2 the complex values fix τ and the sizes only |τ|. P11 rewrites the line. Its other sentence, "No mathematics in this file carries that, for any coordinate", is replaced by the exact statement (M10a's wave holds no turn factor), since M11c at N = 2 does fix τ_t from the complex values of the two-way wave.
2. One NOT FIXED item lost a clause that no mathematics carried: M5b's "what a turn in a place coordinate adds is inside the measured tables K" is now "a path that turns in a place coordinate adds the product of its single-step entries K and no factor for the turn" (P10). This is the one place where wording becomes narrower; it was an assertion, not a result.
3. DIFFERENCE lines that said more or less than the mathematics: S7, S9, S10 (a misquoted word "Proved"; the number of paths put under observation), S11, S12, S13, S14, S15, S16, S18, S19; new ones under S2 and S17.
4. Domain conditions: M7a/M7b (r ≥ 0), M7e (the empty set), M3e (real θ_j), Level 1 (X nonempty), M10c (G_2's arguments), M10d (M1's paths against sequences of places), M8a (c_i up to a constant), M12a's example (E ≠ 0), M14 (λ > 0).
5. Results made stronger, with proofs, from Codex's reply: M7b (r = 0), M7c (the exact ratio; |z| > 1), M10c (a unitary symmetric instance), M11c (at N = 3, τ and −2 − τ always give the same wave), M12a (H² real suffices for its first claim), M12b (H real and invertible suffices; the recovery returns the very ψ one starts from), M14 (strict inequalities; the exact value 3.33876103938048 × 10⁻¹² m; the exact phase bound; the bound for n steps), M15a (converges exactly for real d > 2), M15b (absolutely for no real d), M17b (the bound for every μ ≠ 1), M18 (the whole stable space of C_A ⊗ C_B).
6. Seven results added by the helper, beyond Codex's reply, each a separate sentence or item with its proof, each marked in the document "(v0.7, added while checking Codex's findings; not in Codex's reply)", all checked numerically too: in M6 (on Ω alone no step table composes the sum when τ ≠ 1 and some two-step sum over turning paths is not zero; P12), in M7c (for |z| < 1 the bounds hold; P16), in M9.0 (every unitary symmetric V is e^{−iHε/ℏ} with H real symmetric; P22), in M10d (the formula for any start; P27), in M12c (S = −sin(Hε/ℏ), so S invertible implies H invertible and not conversely; P35), in M13b (the phase at x depends on φ′ only at the places y with H⁻¹(x, y) ≠ 0; P37), and the new item M16c (M11c's round trip adds τ·4^{−n}·1, so every wave passes when τ = 4^n; P47).
7. New items: M1′, M5a′, M17a′ (claims moved out of DEFINITION items) and M16c (the helper's). No item's name or label changes; the M15a heading's description "equal positive sizes" changes (P43), not its label MATHEMATICS.
8. P28 replaces the word "Proved", which the S10 DIFFERENCE quoted from S10 but S10 does not hold, by S10's own words "By mathematics". No sentence S and no quotation of a source changes; P7 adds one quotation of the source of M3f, checked word for word against the saved full text (`source_wen_2026_pmc13510607_untrusted/fulltext.txt`).

---

## 0. The lead's four changes (18 December 2026), and what each did

1. **The key for DEFINITION is not loosened.** The first issue had a pair changing the key line; it is gone, and the key still reads "DEFINITION: it names an object. Nothing is claimed." Every claim that a DEFINITION item held, in version 0.6 or after the pairs, is moved into a new item labelled MATHEMATICS, with a prime and its proof, directly below the definition, or deleted:
   - M1 → **M1′**: |Path_n| = |Ω|^(n+1), with its proof (P4). It is used: M10d's number 102⁵ of all paths from a start rests on the same free choice.
   - M1's sentence "It is not one of the coordinates in ι" is **deleted** (P4): Codex showed it is not true read as a statement about sets (ι = {1}), and no result uses it. "The number k is the path's own index" stays, as a naming.
   - M5a → **M5a′**: with every τ_i = 1, φ_{U,τ} = φ_U and G_n^τ = G_n, with its proof (P9). It is used by M5b, the S5 and S6 DIFFERENCE lines and M10a's reading.
   - M17a → **M17a′**: "stable exactly when Pψ = ψ" and "the average over R trips tends to Pψ", with their proofs (P49, P51). They are used under S17 and S18.
   - M7a: the first issue added a clause checking that two assignments agree; P14 instead writes the definition so that each index gets one value (λ^r(qm + p) = λ(p) for 0 ≤ p < m, and λ^r(rm) = ω), which also covers r = 0 with no claim.
   - Left as they are, as restatements of what the definition itself says and no claim beyond it: M3a "For n = 0 the product is empty", M3b "None is left out", M10a "The sum is over every m ∈ X", and the glosses in M7d ("what one whole trip adds") and M17a ("one trip leaves the whole wave as it is").
2. **M17a, line 243 of version 0.6:** the refused verb before "as stable" is replaced: the sentence now ends "was taken as stable" (P50; "was" added so that the sentence reads).
3. **The seven additions are marked** with "(v0.7, added while checking Codex's findings; not in Codex's reply)", each a separate sentence with its proof or its own item. Four of them stood in the first issue as clauses of DIFFERENCE lines; they are moved into the mathematics, and the DIFFERENCE lines now point to them: |z| < 1 into M7c (P16; S7 DIFFERENCE P18), S = −sin(Hε/ℏ) into M12c (P35; S12 DIFFERENCE P36), the phase into M13b (P37; S13 DIFFERENCE P38), and τ = 4^n into the new item M16c (P47; S16 DIFFERENCE P48). Where part of an addition is Codex's (the middle start in M10d, the product 4^{−n}·1 in M16c), the item says so after the proof.
4. **Every added or changed clause re-read**, each against every case of its setting (every finite nonempty set, n = 0, ι empty, τ = 0, X empty where section 2 allows it). Found and changed:
   - **Not exact in the first issue, corrected:**
     - S5 DIFFERENCE: "the second holds at N = 2" (of the wave's "share" fixing τ) was too broad: at N = 2 the complex values fix τ, the sizes only |τ|. The historical sentence is taken out; the line states the three cases.
     - S13 DIFFERENCE: "more than the place x unless row x of H⁻¹ is zero off the diagonal" was wrong when H⁻¹(x, x) = 0 with one entry off the diagonal (the places are then other than x, not more). Now in M13b: "these include a place other than x exactly when row x of H⁻¹ has a nonzero entry off the diagonal".
     - S16 DIFFERENCE: "This trip table is unitary only when |τ| = 4^n" is false for X empty and not needed; taken out.
     - S12 DIFFERENCE: "the mathematics asks only that φ be real" left out the second-order equation; now "a real φ need not be the same at −t as at t".
     - S13 DIFFERENCE: the flows "run between every two places with H(a, b) ≠ 0" is now exact: J(a, b) "is not zero for some ψ (ψ(a) = 1, ψ(b) = i)" when H(a, b) ≠ 0.
     - M11c's proof line: "a path whose factor is not zero moves ±1 in t at every step, so it is a sign sequence" now reads that the sum may be taken over the paths whose steps in t are all ±1 (exact also for τ = 0, where some of these have factor 0).
     - S7 (4): "the ones that make up Pψ" (no meaning given) is now "how the paths that close in step are related to Pψ".
     - S19: "between any two positive lengths" is now "between any two different positive lengths".
   - **Removed as not needed:**
     - M7c: "the bound … is reached exactly at the R with |sin(Rθ/2)| = 1". It is true, but such an R need not exist (θ = 2π/3); taken out.
     - S2 DIFFERENCE: "nor that the directions of several coordinates be open together in every combination".
     - M6: "a step that rests in i keeps d as it was".
     - S9: "standing for C = V implies standing in t about step 0, not conversely". It follows from the link with C = V², which stays.
     - Section 2 setting: the parenthetical on the 17-place table's column lengths.
     - M18: "a stable vector need not be a single product".
     - M5b: the gloss of V^j as "the wave the step table V alone gives after j steps (|j| steps back …)", replaced by a shorter exact sentence.
     - The "version 0.6 said …" notes in S5, S7 (1), S9, S11, S12, S15 (2) and (3), M14's number and M17b. The marks "(v0.7)" and this file show the changes.

## 1. Codex's opening list (l.7–13)

- **T1 · l.7 · M11c · the factor ¼ in the heading is right.** CONFIRMED. (½V⁻¹)(½V) = ¼·1. No correction.
- **T2 · l.8 · S5 DIFFERENCE contradicted by M11c.** CONFIRMED. See S5-D4. P11.
- **T3 · l.9 · M7e on the empty set.** CONFIRMED. See M7e-a. P17.
- **T4 · l.10 · M10d sequences of places against M1's paths of points.** CONFIRMED. See M10d-c. P27.
- **T5 · l.11 · M14 exact; its number checks.** CONFIRMED. The full value is now printed. P41.
- **T6 · l.12 · M15's integrals right; neither derived from the finite sum.** CONFIRMED. S15's DIFFERENCE (1) says so already. No correction for this point.
- **T7 · l.13 · closing over several trips against one trip is exact.** CONFIRMED. No correction.

## 2. Section 0 (l.32–41)

- **Z1 · l.32–36 · the criterion for values is right; c_i is fixed only up to a constant.** CONFIRMED. With c = o the identity gives δ_i(b, a) = δ_i(b, o) − δ_i(a, o); two functions with the same differences differ by one number. P20 (in M8a, where a value is spoken of).
- **Z2 · l.37 · ι may be empty; t ∈ ι where t is named.** CONFIRMED. Section 0 says so. No correction.
- **Z3 · l.38 · Level 1 needs X nonempty.** CONFIRMED. Ω = X × {0, …, M} is nonempty only for X nonempty. P3.
- **Z4 · l.39 · "every set is finite" cannot include the real and complex numbers.** CONFIRMED. P2.
- **Z5 · l.40 · paths with zero entries are paths.** CONFIRMED. M3b and M11c say so; P29 makes M11c's proof say it where it is used.
- **Z6 · l.41 · no distance, continuum limit, origin of coordinates or identification of a physical wave in section 0.** CONFIRMED. The file claims none of these; the origin point is P20, the continuum is S15's DIFFERENCE (1). No further correction.

## 3. Item by item

### M1 to M3f

- **M1-a · l.49–52 · Form YES; |Path_n| = |Ω|^(n+1), n = 0 included; M says more than S1.** CONFIRMED. The extra is what "chain of points" says written exactly; no DIFFERENCE line is needed. The number is a claim, so P4 moves it into M1′.
- **M1-b · l.54 · "k is not one of the coordinates in ι" is not true as a statement about sets (ι = {1}).** CONFIRMED. P4 takes the sentence out (section 0, change 1).
- **M2a · l.58–61 · Form YES; a zero step is neither up nor down; the zero table is forward only; M says less; the occurrence is uncarried.** CONFIRMED. The occurrence is M2b's premise. No correction.
- **M2b-a · l.65–68 · agrees only if "may" means some nonzero entries; a stronger reading (from every point; every combination) is uncarried.** CONFIRMED. S2 had no DIFFERENCE line. P5 (the reading "from every point"; the "every combination" reading is not added, section 0, change 4).
- **M2b-b · l.70 · the premise cannot hold where some δ_i ≡ 0 (one point, one coordinate).** CONFIRMED. No step moves in such a coordinate. No correction: a premise may exclude settings, and S2 asks the same.
- **M2c · l.74–79 · TRUE; the conclusion is exact.** CONFIRMED. No correction.
- **M3a · l.83–86 · Form YES; agrees.** CONFIRMED. No correction.
- **M3b · l.90–95 · every path is in the sum, zero products included.** CONFIRMED. "None is left out" says it. No correction.
- **M3c · l.99–108 · TRUE for every finite table.** CONFIRMED. No correction.
- **M3d · l.112–115 · Form YES; S3 does not make these numbers frequencies.** CONFIRMED. A definition claims none. No correction.
- **M3e-a · l.119–124 · TRUE with θ_j real.** CONFIRMED. For complex θ_j, |A·e^{iθ_j}| ≠ A in general and the cosine formula fails. P6.
- **M3e-b · l.128 · the first identity holds for every family; equal sizes only for the cosine.** CONFIRMED. That is the item's order. No correction.
- **M3f-a · l.132 · Form PARTIAL: readings and calculations not available.** CONFIRMED. The item says the figures and supplement were not read. No correction.
- **M3f-b · l.133–138 · 17⁴ = 83,521, 17⁵ = 1,419,857.** CONFIRMED (recomputed). No correction.
- **M3f-c · l.143 · one OBSERVED label over readings, postulates and calculated products.** PARTLY. The item's text separates "What was registered: camera readings" from the calculated products, and the key's "how the source was read" covers the quoted postulates; the label is not wrong. No correction.
- **M3f-d · l.145 · 94.4% and 94.9% are both printed.** CONFIRMED. The item prints both, with their places. No correction.

### M4 to M6

- **M4-a · l.149–152 · Form YES; M says something else (the last moving step).** CONFIRMED. No correction.
- **M4-b · l.154 · the DIFFERENCE is right; smallest instance +, 0, −.** CONFIRMED. No correction.
- **M4-c · l.156 · turns are found per coordinate; one step may turn in several.** CONFIRMED. S4 makes such a step one turn; M4 with M5a gives one factor per coordinate. P8 (which also replaces a refused word in that sentence; see section 8).
- **M5a · l.160–165 · Form YES; 0⁰ = 1; the phase of τ = 0 is any; zero factors and turns in several coordinates at once allowed.** CONFIRMED. No correction for Codex's points (P9 moves M5a's one claim into M5a′; section 0, change 1).
- **M5b-a · l.169 · "nothing on file" cannot be audited from the message.** CONFIRMED as a limit of Codex's view. The label means what the lead's files hold. No correction.
- **M5b-b · l.170 · fixing τ needs the difference between dependence on place and the complex number.** CONFIRMED. P10, P11.
- **M5b-c · l.171–172 · M says something else; no general determination of τ.** CONFIRMED. P11.
- **S5-D1 · l.176 · the measured K with τ = 1: right.** CONFIRMED. Kept.
- **S5-D2 · l.177 · no uniqueness shown: right.** CONFIRMED. Kept.
- **S5-D3 · l.178 · dependence on place does not fix τ_t: right.** CONFIRMED. Kept.
- **S5-D4 · l.179 · "the wave's share over the steps of t does [fix τ_t]" is wrong; N = 3.** CONFIRMED. T_3(±3; τ) = 1 and T_3(±1; τ) = τ² + 2τ (sympy, N = 0 to 5), so τ = 0 and τ = −2, and every pair τ, −2 − τ, give the same complete wave. P11 (and P30).
- **S5-D5 · l.180 · complex value, size and dependence on place not kept apart.** CONFIRMED. At N = 2 the wave back at step 0 is (τ/2)·1: its complex value fixes τ, its size |τ| only, its dependence on place nothing. P11.
- **S5-D6 · l.181 · "inside the measured tables" says more than τ = 1.** CONFIRMED. A turn is a property of two steps; nothing here splits a part off a single-step table as the turn's. P10.
- **M6-a · l.185–188 · Form YES; TRUE (each path has one consistent lift); M says more; "has to" uncarried.** CONFIRMED. P13 for the DIFFERENCE.
- **M6-b · l.192 · the third part is named rightly.** CONFIRMED. No correction.
- **M6-c · l.193 · several coordinates: 3^q values.** CONFIRMED. That is the product the DIFFERENCE names. No correction.
- **M6-d · l.194 · enough, not shown needed or fewest.** CONFIRMED. The helper adds the part of "needed" that holds, marked as its addition: G_1^τ = U forces any table U′ on Ω with (U′)ⁿ = G_n^τ to be U, and G_2^τ − U² = (τ − 1)·(the sum over turning middle points), so no table on Ω alone serves when τ ≠ 1 and that sum is not zero somewhere (checked numerically). Fewest stays open. P12, P13.
- **M6-e · l.195 · d = + keeps its value during a rest.** CONFIRMED. Version 0.6 glossed d = + as "moving up in i". P12.
- **M6-f · l.197 · counterexample to necessity: τ = 1.** PARTLY. True for τ = 1 (M3c composes on Ω, with M5a′); for τ ≠ 1 with a nonzero two-step turning sum, Ω alone does not serve (M6-d). P13 says both.

### M7a to M8a

- **M7a-a · l.201 · r needs its range; λ^0(0) is not assigned.** CONFIRMED. For r = 0 the condition 0 ≤ q < 0 is empty. P14 gives each index one value, r = 0 included.
- **M7a-b · l.203–206 · M says less; cancelling and survival uncarried.** CONFIRMED. S7's DIFFERENCE. P19.
- **M7b · l.210–213 · gap inherited; TRUE, r = 0 included.** CONFIRMED. P15.
- **M7c-a · l.217–224 · TRUE; uncarried items.** CONFIRMED. No correction.
- **M7c-b · l.226–232 · exact ratio |sin(Rθ/2)|/(R·|sin(θ/2)|).** CONFIRMED. |1 − e^{iφ}| = 2|sin(φ/2)|; checked numerically for θ = 0.3, 1.7, 2.9 and R = 1, 5, 12. P16.
- **M7d · l.236–241 · the zero vector is standing.** CONFIRMED. Meant so (S16's DIFFERENCE speaks of the zero wave). No correction.
- **M7e-a · l.245 · no unit vector on the empty set.** CONFIRMED. The fix takes the largest value over ‖ψ‖ ≤ 1, the same number on every nonempty set and 0 on the empty one, and lets "no eigenvalue other than 1" cover the empty set; no set is left out. P17.
- **M7e-b · l.246–254 · TRUE; the computation of ‖E_Rψ‖².** CONFIRMED. No correction.
- **M7e-c · l.256–257 · M says less; uncarried items.** CONFIRMED. P19.
- **S7-D1 · l.261 · the finite criterion, unitarity and turns at the joins are right.** CONFIRMED. Kept.
- **S7-D2 · l.265 · 2/(R|1 − z|) is a bound, not the exact rate.** CONFIRMED. P18 (the exact ratio is in M7c, P16).
- **S7-D3 · l.266 · the division is by R, not a share of a total.** CONFIRMED. P18.
- **S7-D4 · l.267 · M7c needs |z| = 1; for |z| > 1 the ratio grows.** CONFIRMED. |S_R(z)| ≥ (|z|^R − 1)/(1 + |z|). The helper adds, marked, that for |z| < 1 the bounds hold (|1 − z^R| ≤ 2). Checked numerically. Both in M7c (P16); P18 points there.
- **S7-D5 · l.268 · paths that close against vectors with Cψ = ψ: no link proved.** CONFIRMED. P19.
- **S7-D6 · l.269 · Pψ only in the limit.** CONFIRMED. P19.
- **S7-D7 · l.270 · steps 4 and 5 of the article cannot be checked here.** CONFIRMED. The file does not quote them. P19.
- **S7-D8 · l.272 · C = [−1], ψ = 1, R = 1.** CONFIRMED. The average is 1, Pψ = 0, ‖E_1‖ = 1 = 2/(1·2): the bound is reached. P19.
- **M8 · l.276–279 · Form YES; 16 and coordinate values uncarried.** CONFIRMED. M8a says no number such as 16 is used. No correction.
- **M8a-a · l.283–286 · TRUE.** CONFIRMED. No correction.
- **M8a-b · l.283, 288 · a value depends on the chosen c_i.** CONFIRMED. P20.

### M9.0 to M9c

- **M9.0 · l.296–307 · TRUE.** CONFIRMED. No correction.
- **M9a-a · l.311–322 · TRUE, the added necessity included; V = i·1 gives 0.** CONFIRMED. No correction.
- **M9a-b · l.324 · uncarried: equal sizes alone; every forward table of exponential form; reality as standing.** PARTLY. The first and third are already in the file (the v0.2 paragraph; S9's DIFFERENCE). The second can be carried: C and S are real symmetric and commute (M9.0), so one real orthogonal O makes both diagonal and V = e^{−iHε/ℏ} with H = (ℏ/ε)·O·diag(θ_k)·Oᵀ real symmetric (checked numerically for a random V = W·Wᵀ). P22, marked as the helper's.
- **M9a-c · l.326 · a common phase also spoils reality.** CONFIRMED. One more instance of the v0.2 point that equal size alone is not enough. No correction.
- **M9b · l.330–333 · Form YES; M says less.** CONFIRMED. No correction.
- **M9c-a · l.337–340 · TRUE.** CONFIRMED. No correction.
- **M9c-b · l.342–349 · DIFFERENCE substantially right; the class ker(V² − 1); V = [1].** CONFIRMED. The DIFFERENCE names that class. No correction.
- **M9c-c · l.353 · each term is a family of paths, each power many place paths.** CONFIRMED. Version 0.6 said "two paths". P23.
- **M9c-d · l.354 · equal sizes do not fix the relative phase.** CONFIRMED. In M9a's v0.2 paragraph. No correction.
- **M9c-e · l.355 · negative steps by inverse powers; Level 1 has no negative layers.** CONFIRMED. M9c writes n ∈ ℤ in section 2's setting, and S9's e^(−iHt/ħ) continues the same way. No correction.
- **M9c-f · l.356–358 · for C = V² the two meanings agree on the forward family; C = V implies.** CONFIRMED. P24 states the link for C = V²; the case C = V follows from it (Vψ_0 = ψ_0 gives V²ψ_0 = ψ_0) and is not added.

### M10a to M10e

- **M10a · l.362–367 · agrees; a wave alone does not fix the next without its table.** CONFIRMED. M10a gives the tables. No correction.
- **M10b · l.371–380 · TRUE for every finite table; neither symmetry nor unitarity needed.** CONFIRMED. No correction.
- **M10c-a · l.384 · G_2(b, a) written with places.** CONFIRMED. P25.
- **M10c-b · l.385–427 · TRUE; the numbers.** CONFIRMED. h = 97.44/16 μm = 6.09 μm; h²/(λΔz) = 41209/13250000 exactly; recomputed Re G_2 = 13.937408763900554997400015319273252996411076211861…, Im G_2 = 6.9267317198533987820920614038915969844008463352096…, |G_2| = 15.563771245134490866353006920421867228478313182373…, |G_2|⁻² = 0.0041282911835239861389955900866806232279963133471224… (50 digits shown, cut, not rounded), agreeing with Codex's 40 digits and the document's six-decimal displays. No correction.
- **M10c-c · l.429–430 · agreement and uncarried items.** CONFIRMED. No correction.
- **M10c-d · l.432 · the 17-place table is not unitary, so it lies outside section 2's unitary V.** CONFIRMED. Each column has squared length 17. P21.
- **M10c-e · l.434–441 · omitting turn-backs changes the sum also for a unitary symmetric table.** CONFIRMED. X = {0, 1}, both tables the swap: full sum 1, without turn-backs 0 (computed). P26.
- **M10d-a · l.445–462 · TRUE; 1,287 and 2,573; the formula for a middle start.** CONFIRMED. All 1,419,857 sequences listed by program: 2,573 without a turn. The helper's formula for any start, C(α + n, n) + C(β + n, n) − 1 without a turn, was checked by listing on five grids; it is marked as the helper's, with Codex's case α = β named. P27.
- **M10d-b · l.464–465 · the number is mathematics; camera agreement and attribution to observation uncarried.** CONFIRMED. P28.
- **M10d-c · l.467–471 · under M1, 102⁵ = 11,040,808,032 maps.** CONFIRMED. |Ω| = 17·6 = 102; recomputed. P27.
- **M10e · l.475–481 · Form PARTIAL; the numbers check; uncarried items.** CONFIRMED. No correction.
- **S10-D1 · l.485 · M10c's number is a calculation: right.** CONFIRMED. Kept.
- **S10-D2 · l.486 · M10b proves the full expansion: right.** CONFIRMED. Kept.
- **S10-D3 · l.487 · omission changes the result in general: right.** CONFIRMED. Kept.
- **S10-D4 · l.488 · the comparison with the sum of squared sizes is not in M3f.** CONFIRMED for the document. The source holds it: "with Pc(xf) showing significant deviation" (checked in the saved full text). P7 quotes it in M3f; P28 points there.
- **S10-D5 · l.489 · the quoted word "Proved" is not in S10.** CONFIRMED. P28.
- **S10-D6 · l.490 · the number is mathematical, the camera comparison observed.** CONFIRMED. P28.
- **S10-D7 · l.491 · M1's paths are not distinguished.** CONFIRMED. P27, P28.

### M11a to M11c

- **M11a · l.495–498 · TRUE; agrees.** CONFIRMED. No correction.
- **M11b · l.502–505 · agrees; the attribution is not mathematics.** CONFIRMED. No correction.
- **M11c-a · l.509 · Form YES.** CONFIRMED. No correction.
- **M11c-b · l.511–515 · the heading's ¼ is exact.** CONFIRMED. No correction.
- **M11c-c · l.517 · every partial sum stays within −N … N.** CONFIRMED. No correction.
- **M11c-d · l.528 · the proof's first line is too broad under M1; justified later.** CONFIRMED. P29.
- **M11c-e · l.530–562 · N = 3 table; N = 2 gives (τ/2)·1; N = 0.** CONFIRMED (sympy, N = 0 to 5). No correction.
- **M11c-f · l.564–572 · at N = 3 the wave depends on τ only through (τ + 1)² − 1; τ and −2 − τ agree.** CONFIRMED. With X nonempty it follows that the wave fixes τ exactly when τ = −1. P30; used in P11.
- **M11c-g · l.577–579 · further choices: ½ on both steps, one table at every layer, steps ±1 in t, other changes excluded.** CONFIRMED. P31.
- **M11c-h · l.581 · "None with S11" overlooks that S11 does not assert M11c.** CONFIRMED. P31.
- **M11c-i · l.583 · the whole step table on X × {−N, …, N} is not invertible.** CONFIRMED. U carries even layers to odd ones and back, and the two parity classes of −N … N differ in size, so U is singular for X nonempty. The document claims no such invertibility. No correction.

### M12a to M12c

- **M12a-a · l.587 · E real and E ≠ 0 needed for the example.** CONFIRMED. For E = 0, φ ≡ 0. P32.
- **M12a-b · l.588–601 · TRUE; the example checks.** CONFIRMED. No correction.
- **M12a-c · l.603–604 · conjugation is the time mirror only with ψ(0) real; uncarried items.** CONFIRMED. P36.
- **M12a-d · l.606 · symmetry not needed; H² real suffices for the second-order identity.** CONFIRMED. P33.
- **M12b-a · l.611–617 · TRUE.** CONFIRMED. No correction.
- **M12b-b · l.619–626 · the inverse direction: the recovery returns ψ.** CONFIRMED (needs H real and invertible; checked numerically with a real H that is not symmetric). P34.
- **M12b-c · l.627–628 · M says less; uncarried items.** CONFIRMED. P36.
- **M12b-d · l.630 · real and invertible suffices.** CONFIRMED. P34.
- **M12c · l.634–642 · TRUE; all signs agree.** CONFIRMED. No correction.
- **S12-D1 · l.646 · the second-order equation and invertibility: right.** CONFIRMED. Kept.
- **S12-D2 · l.647 · the steps assume V symmetric: right.** CONFIRMED. Kept, now said to be in steps (P36).
- **S12-D3 · l.648 · wrong if read as needing H symmetric in continuous t.** CONFIRMED. P36.
- **S12-D4 · l.649 · the condition ψ(0) real is missing.** CONFIRMED. P36.
- **S12-D5 · l.650 · real against even is missing.** CONFIRMED. P36.
- **S12-D6 · l.651 · the passage from H to V needs V = e^{−iHε/ℏ}.** PARTLY. M9.0 states that form (and, with P22, that every V of section 2 has it); the DIFFERENCE did not name it. There S = −sin(Hε/ℏ), so S invertible implies H invertible and not conversely (the helper's, marked, in M12c: P35). P36 points there.

### M13a to M13c

- **M13a · l.655–660 · TRUE; X nonempty is rightly included.** CONFIRMED. No correction.
- **M13b-a · l.664–666 · TRUE.** CONFIRMED. No correction.
- **M13b-b · l.667–669 · the phase at x is not fixed by data at x alone.** PARTLY. S13 claims nothing about places, but the point holds exactly: the phase of ψ(x) depends on φ′ only at the places y with H⁻¹(x, y) ≠ 0 (the helper's, marked, in M13b: P37). P38 points there.
- **M13c · l.673–698 · TRUE; κ = ℏ²/(2mh) is necessary (values 1 and i at two neighbours).** CONFIRMED. No correction.
- **S13-D1 · l.702 · no definition of momentum: right.** CONFIRMED. Kept.
- **S13-D2 · l.703 · the recovery formulas: right.** CONFIRMED. Kept.
- **S13-D3 · l.704 · the split φ = ψ + conj(ψ) alone does not make a forward half.** PARTLY. The mathematics gives one sense of forward: ψ solves iℏψ′ = Hψ and conj(ψ) the same equation with t reversed (M12a); without those equations φ = ψ + conj(ψ) holds for ψ = ½φ + iv with any real v. Anything further is not mathematics. P38.
- **S13-D4 · l.705 · agreement with the derived flow needs one matrix entry.** CONFIRMED. P38.
- **S13-D5 · l.706 · H may join places that are not neighbours.** CONFIRMED. P38.
- **S13-D6 · l.707 · H⁻¹ and S⁻¹ combine places.** CONFIRMED. P37, P38 (for H⁻¹; the case in steps is not added).

### M14

- **M14-a · l.715 · c and ε enter through the source formula; λ > 0 is needed.** CONFIRMED. P39 (where the formula is printed), P41 (λ > 0).
- **M14-b · l.716–724 · TRUE; strict for Δx ≠ 0, equal at Δx = 0.** CONFIRMED. For u > 0 the denominator 1 + u/2 + √(1 + u) exceeds 2. P40.
- **M14-c · l.726–755 · the number and the exact fractions.** CONFIRMED. (Δx)⁴/(8Δz³) = 5094545043/1525878906250000000000 m; the denominator is 2¹⁰·5²⁶, so the decimal ends: 3.33876103938048 × 10⁻¹² m exactly; over λ, 1698181681/404357910156250; the phase bound 1698181681π/202178955078125. P41 prints the full values.
- **M14-d · l.757–758 · M says less; "pure Geometry" uncarried.** CONFIRMED. The DIFFERENCE calls it the lead's reading. No correction.
- **S14-D1 · l.762 · the comparison is with L − Δz, not L.** CONFIRMED. P42.
- **S14-D2 · l.764–769 · the bound for n steps.** CONFIRMED. P41.
- **S14-D3 · l.771 · the source formula is not printed in M3f.** CONFIRMED. It is in the source's test of postulate II (the reading file quotes it). P39.

### M15a and M15b

- **M15a-a · l.775–800 · TRUE; the values for d = 4, 5.** CONFIRMED. Γ(d/2 − 1)/(4π^(d/2)) gives 1/(4π), 1/(4π²), 1/(8π²) for d = 3, 4, 5 (recomputed). No correction.
- **M15a-b · l.802 · converges exactly for real d > 2.** CONFIRMED. P44.
- **M15a-c · l.804–805 · M says less; uncarried items.** CONFIRMED. S15's DIFFERENCE (1). No correction.
- **M15a-d · l.807 · "equal positive sizes" is not established by the integral.** CONFIRMED. P43, P46.
- **M15b-a · l.811–834 · TRUE; 2 < d < 4.** CONFIRMED. No correction.
- **M15b-b · l.836 · absolutely convergent for no real d.** CONFIRMED. At 0 the size s^(d/2 − 2) needs d > 2, at infinity d < 2. P45.
- **M15b-c · l.838–839 · M says less; uncarried items.** CONFIRMED. No correction.
- **S15-D1 · l.843 · the integrals are exact: right.** CONFIRMED. Kept.
- **S15-D2 · l.844 · not derived from the finite sum: right.** CONFIRMED. Kept.
- **S15-D3 · l.845 · sizes and phases not given: right.** CONFIRMED. Kept, reworded with P46.
- **S15-D4 · l.846 · "not proved here" is wrong for the integral.** CONFIRMED. P46.
- **S15-D5 · l.848–858 · the two-place instance checks.** CONFIRMED. u² + u = 1 and u/(1 − u²) = 1 (sympy). No correction.
- **S15-D6 · l.860 · one distance shows no dependence on distance.** CONFIRMED. P46.

### M16a to M19b

- **M16a · l.868–877 · TRUE; invertibility alone.** CONFIRMED. The item says "every invertible V". No correction.
- **M16b · l.881–889 · TRUE.** CONFIRMED. No correction.
- **S16-D1 · l.891–893 · the two extremes right; between them the eigenvector sums.** CONFIRMED. M16b states it. No correction.
- **S16-D2 · l.895–899 · M11c's steps give 4^{−n}·1; no nonzero wave passes.** PARTLY. True of the product of the step tables. With M11c's turn factor the trip turns once in t and adds τ·4^{−n}·1, so every wave passes when τ = 4^n (sympy: τ/4, τ/16, τ/64 for n = 1, 2, 3). The new item M16c (the helper's, marked: P47); P48 points there.
- **M17a · l.903–908 · Form YES (the empty set via M7e); both consequences right.** CONFIRMED. P17; the two consequences are claims, so P49 and P51 move them into M17a′.
- **M17b-a · l.912–924 · TRUE.** CONFIRMED. No correction.
- **M17b-b · l.926 · the bound holds for every μ ≠ 1.** CONFIRMED. The printed proof already covers it. P52.
- **M17b-c · l.928–929 · necessity of stability uncarried.** CONFIRMED. P53.
- **S17-D · l.931 · a DIFFERENCE is missing under S17.** CONFIRMED. P53.
- **M18-a · l.935–947 · TRUE; μ_Aμ_B = 1 is μ_B = conj(μ_A).** CONFIRMED. No correction.
- **M18-b · l.951–959 · the stable vectors are the sum of E_A(μ) ⊗ E_B(ν) over μν = 1.** CONFIRMED (proof added; checked numerically on a 4 × 5 diagonal case: 5 = 5). P54, P55.
- **M18-c · l.961–967 · the mixed example checks.** CONFIRMED. No correction.
- **M18-d · l.969 · k need not be the least; a given pair of tables need not hold matched factors.** CONFIRMED. The first needs no change ("any number with μ_A^k = 1"); the second is added. P55.
- **M19a · l.973–978 · μ does not fix λ (μ = 1 for every L/j).** CONFIRMED. No statement of the file uses one wavelength per part. No correction.
- **M19b-a · l.982–997 · TRUE; the least number of trips is p.** CONFIRMED. No correction.
- **M19b-b · l.999 · countable, dense, "no nonempty interval".** PARTLY. Right with "no interval of positive length": a one-point interval [q, q] lies in the set. P57.
- **S19-D1 · l.1006 · the second table must have the matching factor.** CONFIRMED. P56.
- **S19-D2 · l.1007 · a countable dense set, not an interval.** CONFIRMED. P57.

## 4. List A: hidden premises (l.1017–1050)

- **A1 · M1, step index as a separate role.** CONFIRMED. P4.
- **A2 · M2c, Level 1 tables and increasing times.** CONFIRMED. No correction.
- **A3 · M3c, partition by endpoint.** CONFIRMED. No correction.
- **A4 · M3d, normalization.** CONFIRMED. No correction.
- **A5 · M3e, real angles.** CONFIRMED. P6.
- **A6 · M3f, readings as reported.** CONFIRMED. No correction.
- **A7 · M6, one coordinate and a constant factor.** CONFIRMED. In its heading. No correction.
- **A8 · M7b, whole numbers of repetitions.** CONFIRMED. P14, P15.
- **A9 · M7c, |z| = 1 and z fixed.** CONFIRMED. P16 states the cases |z| ≠ 1 in M7c; P18 points there.
- **A10 · M7e, nonempty set for the norm.** CONFIRMED. P17.
- **A11 · M7e, orthogonal spectral decomposition.** CONFIRMED. No correction.
- **A12 · M8a, the choice of c_i.** CONFIRMED. P20.
- **A13 · M9.0–M9c, V unitary and symmetric.** CONFIRMED. Section 2's setting. No correction.
- **A14 · M9a, the exponential form is a special case.** PARTLY. Within section 2 it is every case (P22).
- **A15 · M10b, known tables.** CONFIRMED. No correction.
- **A16 · M10c, the place notation.** CONFIRMED. P25.
- **A17 · M10c, entries of size 1.** CONFIRMED. P21.
- **A18 · M10d, one step forward in t at every step.** CONFIRMED. P27.
- **A19 · M11c, its construction.** CONFIRMED. P31.
- **A20 · M12a, uniqueness of solutions.** CONFIRMED. No correction.
- **A21 · M12b, H real and invertible.** CONFIRMED. P34.
- **A22 · M12c, S invertible.** CONFIRMED. No correction.
- **A23 · M13a, any starting vector.** CONFIRMED. No correction.
- **A24 · M13c, the textbook's expression, named.** CONFIRMED. The item calls it the textbook's and takes it as a definition. No correction.
- **A25 · M13c, κ derived.** CONFIRMED. No correction.
- **A26 · M14, the source's formula, quoted.** CONFIRMED. P39.
- **A27 · M14, λ > 0.** CONFIRMED. P41.
- **A28 · M15a, its integrand.** CONFIRMED. P43.
- **A29 · M15b, its integrand.** CONFIRMED. No correction.
- **A30 · M15a–b, the Γ and oscillating integrals.** CONFIRMED. No correction.
- **A31 · M16a–b, the choice of the step back.** CONFIRMED. No correction.
- **A32 · M17a–b, stable as one-trip invariance.** CONFIRMED. No correction.
- **A33 · M18, the product table.** CONFIRMED. No correction.
- **A34 · M19a–b, the relation of wavelength to factor.** CONFIRMED. No correction.
- **D1 · S2, M2b not derived.** CONFIRMED. It is labelled MODEL PREMISE. No correction.
- **D2 · S5, no general fixing of τ.** CONFIRMED. P11.
- **D3 · S6, necessity and fewest values.** PARTLY. Necessity on Ω alone is now shown for τ ≠ 1 (P12, the helper's); fewest values stays open (P13).
- **D4 · S7, closing paths against the fixed space.** CONFIRMED. P19.
- **D5 · S8, the number 16.** CONFIRMED. M8a says so. No correction.
- **D6 · S9, reality against every meaning of standing.** CONFIRMED. S9's DIFFERENCE; P24 adds the link that does hold.
- **D7 · S10, no experimental test of the sum without turn-backs.** CONFIRMED. DIFFERENCE (1). No correction.
- **D8 · S11, the two-way table not derived.** CONFIRMED. P31.
- **D9 · S12–S13, conjugation as time reversal; momentum.** CONFIRMED. P36, P38.
- **D10 · S14, the origin of the phase.** CONFIRMED. The DIFFERENCE calls "pure Geometry" the lead's reading. No correction.
- **D11 · S15, from the finite sum to either integrand.** CONFIRMED. DIFFERENCE (1). No correction.
- **D12 · S17, necessity of stability.** CONFIRMED. P53.
- **D13 · S18, which factor is the carrier.** CONFIRMED. The DIFFERENCE calls it the lead's reading. No correction.
- **D14 · S19, which tables realize the wavelengths.** CONFIRMED. "A given trip table has only its own factors". No correction.
- **A-end · l.1069 · no outside physical premise in the algebraic items.** CONFIRMED. No correction.

## 5. List B: generality and approximation (l.1075–1115)

- **B1 · M1.** CONFIRMED. No correction.
- **B2 · M2b may fail for whole classes (δ_i ≡ 0).** CONFIRMED. As M2b-b. No correction.
- **B3 · M2c, Level 1 only.** CONFIRMED. No correction.
- **B4 · M3a–M3e.** CONFIRMED. No correction.
- **B5 · M3f, one experiment.** CONFIRMED. No correction.
- **B6 · M4, last moving direction.** CONFIRMED. No correction.
- **B7 · M5a, one factor per coordinate.** CONFIRMED. No correction.
- **B8 · M6, one coordinate, then the product.** CONFIRMED. No correction.
- **B9 · M7b, repetitions without turn factors.** CONFIRMED. S7's DIFFERENCE (1) says so. No correction.
- **B10 · M7c, |z| = 1.** CONFIRMED. P16, P18.
- **B11 · M7e, unitary, the empty-set defect.** CONFIRMED. P17.
- **B12 · M8a, any number of coordinates.** CONFIRMED. No correction.
- **B13 · M9a, one combination of inverse powers.** CONFIRMED. No correction.
- **B14 · M9c, reflection about step 0.** CONFIRMED. No correction.
- **B15 · M10b, all finite Level 1 tables.** CONFIRMED. No correction.
- **B16 · M10c, general identity and one calculation.** CONFIRMED. No correction.
- **B17 · M10d, five steps, 17 places, middle start.** CONFIRMED. P27 adds the general formula.
- **B18 · M11c, every N within its construction.** CONFIRMED. No correction.
- **B19 · M12a–M12b, constant real matrices.** CONFIRMED. P33, P34.
- **B20 · M12c, symmetric unitary, S invertible.** CONFIRMED. No correction.
- **B21 · M13c.** CONFIRMED. No correction.
- **B22 · M14, all real Δx, Δz > 0.** CONFIRMED. No correction.
- **B23 · M15a, real d > 2.** CONFIRMED. P44.
- **B24 · M15b, 2 < d < 4.** CONFIRMED. No correction.
- **B25 · M16a.** CONFIRMED. No correction.
- **B26 · M16b.** CONFIRMED. No correction.
- **B27 · M17b, every unitary trip table.** CONFIRMED. No correction.
- **B28 · M18, product tables.** CONFIRMED. No correction.
- **B29 · M19b, all ratios, whether realized or not.** CONFIRMED. No correction.
- **E1 · M10c exact; both six-decimal displays rounded rightly.** CONFIRMED. 15.563771245… shows as 15.563771 and 0.0041282911… as 0.004128. No correction.
- **E2 · M14 exact; the printed digits right.** CONFIRMED. P41 prints the full value.
- **E3 · M7c, M7e bounds, not rates.** CONFIRMED. P16, P18.
- **E4 · M15 exact; no limit from the finite sum.** CONFIRMED. No correction.
- **E5 · M3f percentages at their printed precision.** CONFIRMED. No correction.

## 6. List C: consistency (l.1123–1151)

- **C1-1 · S5 DIFFERENCE against M11c.** CONFIRMED. P11.
- **C1-2 · S9's "can never" against M9c.** CONFIRMED. S9's DIFFERENCE says so. No correction.
- **C1-3 · S12's mirror against M12a's condition.** CONFIRMED. P36.
- **C1-4 · S15's DIFFERENCE against M15b's proof.** CONFIRMED. P46.
- **C1-5 · section 2's unitary setting against M10c's table.** CONFIRMED. P21.
- **C2-1 to C2-8 · M2b/M2c, M3c/M6, M7d/M9b, M10d/M1, M11c/M16a, M16a/M16b, M17b/M18, M17b/M19b are distinctions, not contradictions.** CONFIRMED, each of the eight. P27 for M10d/M1, P24 for M7d/M9b; the others need no correction.
- **C3-1 · M1's DEFINITION holds a number and a statement on k.** CONFIRMED. A DEFINITION claims nothing; P4 moves the number into M1′ and takes the statement on k out.
- **C3-2 · M3f's OBSERVED holds postulates and calculations.** PARTLY. As M3f-c. No correction.
- **C3-3 · M5b's NOT FIXED is right in general; M11c fixes τ in one case.** CONFIRMED. P10, P11.
- **C3-4 · M7a, r = 0.** CONFIRMED. P14.
- **C3-5 · M7e, the empty set.** CONFIRMED. P17.
- **C3-6 · M10e mixes an observation and a calculation.** PARTLY. The number 17⁴ is plain arithmetic printed beside the observation; the label stays. No correction.
- **C3-7 · M13c names its imported definition.** CONFIRMED. No correction.
- **C3-8 · M14, inequality and source formula of different standing.** CONFIRMED. P39.
- **C3-9 · M15a, "equal positive sizes".** CONFIRMED. P43.
- **C3-10 · M17a's DEFINITION holds two consequences.** CONFIRMED. P49, P51 (M17a′).
- **F1 · l.1155 · 30 MATHEMATICS, 14 DEFINITION, 2 MODEL PREMISE, 2 OBSERVED, 1 NOT FIXED.** CONFIRMED (checked against the file: 49 items). No correction.
- **F2 · l.1157–1159 · 30 TRUE, 0 FALSE, 0 with a gap.** CONFIRMED. No item labelled MATHEMATICS was found false by the helper either. No correction.

---

## 7. A note for the lead, not a Codex finding and not in the pairs

At N = 4 in M11c, T_4(±4; τ) = 1, T_4(±2; τ) = 2τ + 2τ² and T_4(0; τ) = 2τ + 2τ² + 2τ³ (sympy). For τ = e^{2πi/3} and τ = e^{−2πi/3} these are 1, −2 and 0 alike, so the whole wave at N = 4 does not fix τ either for that pair. M11c and the S5 DIFFERENCE (P11) state N = 0 to 3 only and say "M11c works out no N ≥ 4"; whether the whole wave fixes τ for a given N ≥ 4 is not yet worked out in the file.

## 8. Refused words in version 0.6

Checked by program over version 0.6 (whole words, any case): two places hold one of the refused words, both outside quotations, and both are changed.

- M4's DIFFERENCE (line 76 of version 0.6): the verb meaning "takes as" in "the mathematics … that as a turn". P8 touches that sentence and puts "takes".
- M17a (line 243 of version 0.6): "… another part … as stable" with the same verb. P50 puts "was taken as stable", on the lead's word.

No new text of the 57 pairs holds a refused word, and none is left in version 0.6 with the pairs applied (checked by program).

## 9. The pairs

P1 version line; P2 section 0 heading; P3 Level 1, X nonempty; P4 M1, and the new M1′; P5 S2, new DIFFERENCE; P6 M3e, real θ_j; P7 M3f, the source's Pc; P8 S4 DIFFERENCE; P9 new M5a′ (moved out of M5a); P10 M5b; P11 S5 DIFFERENCE; P12 M6, the parts, and the helper's addition; P13 S6 DIFFERENCE; P14 M7a; P15 M7b; P16 M7c, the exact ratio, |z| > 1, and the helper's |z| < 1; P17 M7e, the norm; P18 S7 DIFFERENCE (1); P19 S7 DIFFERENCE (3) to (5); P20 M8a; P21 section 2 setting; P22 M9.0, the helper's converse; P23 S9 DIFFERENCE, families; P24 S9 DIFFERENCE, the two meanings linked; P25 M10c, notation; P26 M10c, unitary instance; P27 M10d, and the helper's general start; P28 S10 DIFFERENCE; P29 M11c, proof's first line; P30 M11c, N = 3; P31 S11 DIFFERENCE; P32 M12a, E ≠ 0; P33 M12a, H² real; P34 M12b; P35 M12c, the helper's S = −sin(Hε/ℏ); P36 S12 DIFFERENCE; P37 M13b, the helper's addition on the phase; P38 S13 DIFFERENCE; P39 M14, where its formula is printed; P40 M14, strict; P41 M14, the numbers, λ > 0, n steps; P42 S14 DIFFERENCE; P43 M15a heading; P44 M15a, real d; P45 M15b, absolute convergence; P46 S15 DIFFERENCE; P47 new M16c (the helper's); P48 S16 DIFFERENCE; P49 M17a, its claims out; P50 M17a, "was taken as stable"; P51 new M17a′ (moved out of M17a); P52 M17b, the bound; P53 S17, new DIFFERENCE; P54 M18, the whole stable space; P55 S18 DIFFERENCE; P56 S19 DIFFERENCE, the second table; P57 S19 DIFFERENCE, the set of wavelengths.

## 10. Scripts

Copied as they are into `check_scripts_v0.7/` beside this file, with a README there: `check_numbers.py` (refused words in version 0.6; G_2 to 50 digits; M10d by listing; T_N for N = 0 to 5; M14's fractions; M15; M7c), `check_added.py` (the helper's added results: M9.0's converse, M6's identity, M18's stable space, M12b's inverse direction), `verify_pairs.py` (the pairs: found once, disjoint, applied in order, S lines unchanged, refused words, marks, key line, item names, the DEFINITION items printed for reading), `tally.py` (the verdicts of this file, and refused words in it).
