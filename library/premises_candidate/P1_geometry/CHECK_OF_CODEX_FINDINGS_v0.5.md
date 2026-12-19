# Check of Codex's findings on the Geometry file, version 0.5

18 December 2026. Written by a Claude helper for the lead. Codex's reply: `codex_check_v0.5/REPLY_check_math.md`, read whole (2834 lines). The file checked is `GEOMETRY_MATH_UNDER_EACH_SENTENCE_v0.5.md` on disk; it is identical to version 0.4 with the 26 pairs of `PAIRS_v0.4_to_v0.5.json` applied (checked by program). Each finding was checked by the helper's own working, by hand and, where a matrix could be computed, by a small Python program. The corrections are the 8 pairs of `PAIRS_v0.5_to_v0.6.json`, each marked "(v0.6)"; they are not applied here. No item's name changes. A line "v0.6 line N" is a line of version 0.5 with the 8 pairs applied (computed by program); the header pair adds two lines, so every line after line 3 moves down by 2.

**Tally.** 236 findings: 234 CONFIRMED, 2 PARTLY (S3, S16), 0 WRONG. Seven of the confirmed findings led to a correction (F1, F2, F3, G1, S23, S27-4, 11-L), one pair each after the header pair; 18 more repeat one of these elsewhere in Codex's reply (marked "As F1" and so on, and S6); the other 209 confirmed findings need no change: they agree with what version 0.5 already says, report that Codex could not see a source, or are incomplete points left for a later round (section 9). Neither partly confirmed finding needed a correction.

**How this round was done (the lead's four points).** (1) Minimal corrections only. The three false clauses are taken out (N6a, N17c, N27c(iii)), and N9f gets its missing step. (2) Of the other findings, three show a place that said something false or more than its mathematics: S23's DIFFERENCE (a map that commutes with left multiplication by G need not be one to one, and N9h(b) excludes only one-to-one maps), S27's DIFFERENCE (3) (the same false clause as N27c(iii)), and section 11's list "The items labelled NOT FIXED", which named three of the four. Each is corrected by taking out the clause or by adding the one missing word or entry. Every other finding leads to no change; the incomplete ones left for a later round are listed in section 9. (3) Every sentence the pairs add or change was re-read clause by clause (section 10). (4) The quotation list is at the end.

**Sentences added.** Outside the header, the pairs add no sentence. The header pair adds the usual version note (one paragraph of five sentences, with the tally). One sentence is replaced by one sentence (N9f). The other six pairs take out a clause (N6a, N17c, N27c(iii), S27's DIFFERENCE (3)) or add one word (S23's DIFFERENCE: "one-to-one") or one list entry (section 11: N27d).

**Does anything change a result the document states?** No. N6a's result (the three dimensions; SU(2) and S³ diffeomorphic), N9f's (G/H a smooth manifold of dimension 12, π a covering with nine sheets), N17c's (the scalar results; (i) and (ii) for β) and N27c's ((i) to (iii); v′ = Mᵀv for unitary M) all stand. Every result on H stands (order 9; every return other than the identity needs at least two of the three factors; none needs one). Nothing is made stronger: the three further results Codex offers (N18b for any representation whose complex span is all matrices; continuum many periodic tangent vectors, N21c; infinitely many independent invariant functions for each winding, N27b′) are true and are not added.

---

## 1. The four findings in Codex's tally

- **F1 · N6a, FALSE: the inverse map, A ↦ its first column, is complex-linear.** CONFIRMED. P(A) = Ae₁ gives P(zA) = zP(A) for every complex z (checked: P(iI₂) = (i, 0) = i·P(I₂)); only the forward map (a, b) ↦ [[a, −conj(b)], [b, conj(a)]] fails it (L(i, 0) = diag(i, −i) ≠ i·L(1, 0); checked by program). The version 0.5 clause "(v0.5: real-linear, not complex-linear, because of conj)" is taken out. "Restrictions of real-linear maps" is true of both maps, since a complex-linear map is real-linear; the smoothness and the diffeomorphism stand. v0.6 line 125.
- **F2 · N17c, FALSE: "a one-form, not a function".** CONFIRMED. A complex one-form on G is a map from G to the complex covectors whose value at g is a covector at g; in that sense it is a function (Codex's smallest case: dx on ℝ is x ↦ (x, 1)). The clause dates from version 0.2; S17's DIFFERENCE (4), corrected in version 0.5, already states it correctly. The sentence now reads "The β of (d) is a one-form."; its other clause, "and needs a statement of its own", is a remark that (i) and (ii) do not need, and it goes with it (the lead's point 3). (i), (ii), their proofs and the scalar results stand. v0.6 line 314.
- **F3 · N27c(iii), FALSE: "Mᵀ, not M".** CONFIRMED. Mᵀ = M exactly when M is symmetric, and a unitary M can be symmetric: M = I₃, or the matrix that exchanges the first two basis vectors (checked by program: unitary, symmetric, (conj(M))⁻¹ = M); for the cyclic permutation of the three basis vectors Mᵀ ≠ M. ", not M" is taken out; (conj(M))⁻¹ = Mᵀ for unitary M stands (checked by program for a random unitary M). v0.6 line 490.
- **G1 · N9f, TRUE BUT THE PROOF HAS A GAP: two carried-over charts differ by φ₂∘R_h∘φ₁⁻¹, not by R_h.** CONFIRMED. The inverses s₁, s₂ of π on g₁U and g₂U differ, near each point of their overlap, by R_h for one fixed h ∈ H (s₁⁻¹s₂ is continuous with values in the finite set H); the change between the charts φ₁∘s₁ and φ₂∘s₂ is then φ₂∘s₂∘s₁⁻¹∘φ₁⁻¹ = φ₂∘R_h∘φ₁⁻¹, a composite of smooth maps. The faulty sentence is replaced by this step (the first of the lead's two options); the citation of Lee's quotient theorem, which gives the conclusion on its own, is unchanged. v0.6 line 172.

## 2. Codex's preliminary checks and section 0

- **P1 · The tallies of versions 0.1 to 0.4 and 69 + 6 = 75 add up.** CONFIRMED. No change.
- **P2 · 75 items: 17 DEFINITION, 6 MODEL PREMISE, 42 MATHEMATICS, 4 NOT FIXED, 6 NOT STATED ON FILE.** CONFIRMED. The corrections change no label; no change.
- **P3 · ζ = −1/2 + (√3/2)i, ζ³ = 1, ζ⁻¹ = ζ², 1 + ζ + ζ² = 0, and ζ^k = 1 exactly when 3 divides k.** CONFIRMED. No change.
- **P4 · Section 0 points forward (N9b, N6a, the topologies).** CONFIRMED. Section 0 gives the pointers; no change.
- **P5 · SU(n), †, tr and the named matrices have their standard meanings; not all entries are printed.** CONFIRMED. No change.

## 3. Item by item

One line per item, in the order of the file; the four items of section 1 are not repeated.

- **N1a · MODEL PREMISE; M SAYS MORE (the whole set ℝ × ℝ³); no topology, smooth structure, orientation or metric follows.** CONFIRMED. N1c and section 11 say so; no change.
- **N1b · DEFINITION; exchanging t and s rests on N4b.** CONFIRMED. N1b points to N4b; no change.
- **N1c · Absence confirmed with qualification: N3b gives a conditional topology and smooth structure, section 11 a restricted metric.** CONFIRMED. Section 11, items 1 and 2, say so; no change.
- **N2a · A list of named spaces whose sets and structures are not given; the supersession is a claim about the files.** CONFIRMED. No change.
- **N2b · MODEL PREMISE; M SAYS SOMETHING ELSE (one quotient, a product with E).** CONFIRMED. No change.
- **N3a · MODEL PREMISE; M SAYS MORE.** CONFIRMED. No change.
- **N3b · TRUE; the open ball needs 0 < r < |p − q|/2.** CONFIRMED. The proof takes r < |p − q|/2, and a ball has r > 0; no change.
- **N4a · DEFINITION; calling s an interchangeable coordinate needs c ≠ 0.** CONFIRMED. N4a does not call it so; N4b and N4c carry c ≠ 0; no change.
- **N4b · TRUE for every real c, the case c = 0 included.** CONFIRMED. No change.
- **N4c · DEFINITION; the value of C is not available.** CONFIRMED. N4c says it is not used; no change.
- **N5a · TRUE.** CONFIRMED. No change.
- **N5b · TRUE for manifolds without boundary.** CONFIRMED. E and G/H have no boundary; no change.
- **N5c · TRUE, with its further results.** CONFIRMED. No change.
- **N7 · MODEL PREMISE; M SAYS LESS.** CONFIRMED. No change.
- **N9a · DEFINITION; membership by N9b.** CONFIRMED. No change.
- **N9a′ · TRUE for every subgroup of every group.** CONFIRMED. No change.
- **N9b · TRUE (|ζ| = 1; both determinants 1).** CONFIRMED. No change.
- **N9c · TRUE (h₁^a h₂^b = (Δ^a, ζ^{a+b}I₃, ζ^b); both generators of order 3).** CONFIRMED. No change.
- **N9d · TRUE; the nine elements recomputed; "commutative" is said of H, not of G.** CONFIRMED. No change.
- **N9e · TRUE.** CONFIRMED. No change.
- **N9g · TRUE.** CONFIRMED. No change.
- **N9h · TRUE, the v0.5 addition to (b) and the diffeomorphism of (c) included.** CONFIRMED. No change.
- **N9i · TRUE (H not normal; the action transitive).** CONFIRMED. No change.
- **N11a · DEFINITIONS; the return first uses a starting representative.** CONFIRMED. N11b shows that it does not depend on it; no change.
- **N11b · TRUE; the independence of the representative uses that H is commutative.** CONFIRMED. No change.
- **N11c · TRUE; the four printed returns and their residues recomputed.** CONFIRMED. No change.
- **N11d · TRUE (six returns need exactly two factors, two need all three); the letter c names a constant locally.** CONFIRMED. No change.
- **N11e · TRUE, zero repetitions included (v0.5).** CONFIRMED. No change.
- **N12 · TRUE; the order of the legs can change the product.** CONFIRMED. No change.
- **N13a · DEFINITION; AGREES with S13; M SAYS SOMETHING ELSE under S14's literal normalization.** CONFIRMED. S13 to S15's DIFFERENCE (4) says so; no change.
- **N13a′ · TRUE; the v0.5 correction (both signs) holds.** CONFIRMED. No change.
- **N13b · TRUE; the v0.5 step (a curve of least length exists) holds.** CONFIRMED. No change.
- **N15a · TRUE; 1 + 55 = 56 parameters.** CONFIRMED. No change.
- **N15b · TRUE; 26624907266 < YᵀY < 26624907267 by integer arithmetic.** CONFIRMED. The file's bounds 10¹⁰ < YᵀY < 10¹¹ are true and wider; nothing is added (the lead's point 1).
- **N15c · NOT FIXED; the fit claims have no calculation in the file.** CONFIRMED. They are quoted as the site's; no change.
- **N15d · NOT FIXED; the rounded values are the site's.** CONFIRMED. No change.
- **N16a · DEFINITION; a map from a nonempty set needs a nonempty V.** CONFIRMED. No change.
- **N16b · TRUE for any codomain.** CONFIRMED. No change.
- **N16c · DEFINITION.** CONFIRMED. No change.
- **N16c′ · TRUE.** CONFIRMED. No change.
- **N17a · DEFINITION; its sentence on χ = 1 follows from N16b.** CONFIRMED. It is a consequence under a DEFINITION, with its pointer to N16b; not false; left (section 9).
- **N17b · TRUE; nine characters; the one of (c) has χ(h₁) = ζ⁻¹, χ(h₂) = 1.** CONFIRMED. No change.
- **N17d · NOT FIXED; its entry for (d) names the one-form and not the scalar F of (d).** CONFIRMED. Not false; S16's and S17's DIFFERENCE give both F and β of (d); left (section 9).
- **N17e · TRUE for every integer winding.** CONFIRMED. No change.
- **N18a · MODEL PREMISE.** CONFIRMED. No change.
- **N18b · TRUE, with the span calculation and the conjugate-linear correction.** CONFIRMED. Codex's further result (the same proof for any representation whose complex span is all matrices) is true and is not added.
- **N18c · NOT STATED ON FILE; absence confirmed.** CONFIRMED. No change.
- **N20 · DEFINITION; for a twisted wave the dependence needs N17.** CONFIRMED. No change.
- **N21a · DEFINITION.** CONFIRMED. No change.
- **N21b · TRUE; the fixed event comes from the constant event part alone.** CONFIRMED. No change.
- **N21c · TRUE; least periods 4π (ten directions), 4√3π and 2π; the v0.4 closed curve and the v0.5 qualification hold.** CONFIRMED. Codex's further result (continuum many periodic vectors) is not added.
- **N22 · TRUE.** CONFIRMED. No change.
- **N23a · DEFINITION; the torus reading.** CONFIRMED. No change.
- **N23a′ · TRUE under N23a.** CONFIRMED. No change.
- **N23b · TRUE.** CONFIRMED. No change.
- **N24a · DEFINITION; it does not say that every path is taken.** CONFIRMED. No change.
- **N24a′ · TRUE.** CONFIRMED. No change.
- **N24b · TRUE; nine sheets for any E.** CONFIRMED. No change.
- **N24c · A definition by reference whose contents are not in the file.** CONFIRMED. They are in the premise-2 file; no change.
- **N24d · NOT STATED ON FILE; absence confirmed.** CONFIRMED. No change.
- **N25a · DEFINITION.** CONFIRMED. No change.
- **N25b · TRUE; dim T_ξ(G/H) = 12.** CONFIRMED. No change.
- **N26a · TRUE.** CONFIRMED. No change.
- **N26b · TRUE, the v0.5 inverse turn ζ^{−2a} included.** CONFIRMED. No change.
- **N26c · NOT STATED ON FILE; absence confirmed.** CONFIRMED. No change.
- **N27a · MODEL PREMISE; 4 + 1 + 3 + 8 = 16 needs the chart premise.** CONFIRMED. No change.
- **N27b · DEFINITION.** CONFIRMED. No change.
- **N27b′ · TRUE for every integer winding.** CONFIRMED. Codex's further result (infinitely many independent invariant functions for each winding, by powers of |S₁₁|², which right multiplication by H keeps; checked by program) is not added.
- **N27d · NOT FIXED.** CONFIRMED. No change.
- **N27e · NOT STATED ON FILE; the number of copies needs a class of waves.** CONFIRMED. N27e says so; no change.
- **N27f · NOT STATED ON FILE.** CONFIRMED. No change.

## 4. The DIFFERENCE lines

- **S1 · Substantially correct; it does not say that the choice of the whole set ℝ × ℝ³ says more than the number of directions.** CONFIRMED. Incomplete, not false: N1a, a MODEL PREMISE, states the set; left (section 9).
- **S2-a · The dimensions of the three groups do not give the assignment of the three attributes.** CONFIRMED. DIFFERENCE (5) and N26c say so; no change.
- **S2-b · No coordinates for four attributes gives no way of carrying them.** CONFIRMED. DIFFERENCE (3): "Neither is written as mathematics of the Geometry"; no change.
- **S2-c · The three-dimensional multiplicity holds for a stated class of functions.** CONFIRMED. DIFFERENCE (3) says "for the scalar waves of N18b"; no change.
- **S2-d · N9h separates the quotient with the action of G from the bare manifold.** CONFIRMED. DIFFERENCE (2) says so; no change.
- **S2-e · The product over every event is a further premise.** CONFIRMED. N2b is a MODEL PREMISE; no change.
- **S2-f · The last two attributes and their responses have no mathematics here.** CONFIRMED. DIFFERENCE (3) and N18c; no change.
- **S3 · Correct with one omission: the option does not give the product with E as a consequence.** PARTLY. The line already says that the option's words do not name "the product G, the product with E"; no change.
- **S4 · Correct; it could add the case c < 0.** CONFIRMED. Incomplete; the line states its case, c > 0; left (section 9).
- **S5 · Correct; it could separate one point named everywhere from twelve numbers that name it on parts.** CONFIRMED. DIFFERENCE (1) already says that twelve real numbers name the point continuously only on parts of G/H (N5c); no change.
- **S6 · Correct on the two columns; it does not mention N6a's clause on the inverse.** CONFIRMED. The clause is taken out of N6a (F1); S6's line needs no change.
- **S7 · Correct; the same internal space at each event does not alone give a global product.** CONFIRMED. N7 takes the product as a premise; no change.
- **S8 · Correct; the dimension needs the finite free action, not only two generators.** CONFIRMED. The line says so; no change.
- **S9 · Correct with one omission (compactness, N9g); the nine representatives give a and b mod 3 only.** CONFIRMED. The second point is in the line (v0.4); compactness is left (section 9).
- **S10 · Correct.** CONFIRMED. No change.
- **S11 · Correct; the v0.5 "when" holds; the paths stay at one event when a fixed event is assigned to them.** CONFIRMED. No change.
- **S12 · Correct for the identity; N12 also covers the empty product and the order of the legs.** CONFIRMED. Incomplete; left (section 9).
- **S13–S15 · Correct; at n = 0 the two values agree; the 56 needs invariance under every left translation, which the file states.** CONFIRMED. No change.
- **S16 · Substantially correct; "the zero map" needs a zero in the codomain.** PARTLY. The zero map there is of kind (c), whose values are complex numbers (N17a), so it is defined; no change.
- **S17 · Substantially correct; its v0.5 account of a one-form shows that N17c's clause is false.** CONFIRMED. As F2.
- **S18–S19 · Correct with one qualification: N27c's v0.5 distinction between two matrices needs correcting.** CONFIRMED. As F3; the line itself states no such distinction; no change.
- **S20 · Correct; it could say that the dependence of the wave is part of the definition.** CONFIRMED. Incomplete; left (section 9).
- **S21 · Correct.** CONFIRMED. No change.
- **S22 · Correct.** CONFIRMED. No change.
- **S23 · One overstatement: a map that commutes with left multiplication by G need not be one to one, and N9h(b) excludes only one-to-one maps.** CONFIRMED. With K = ⟨Δ⟩ × ⟨ζI₃⟩ × ⟨ζ⟩, |K| = 27 and H ⊂ K (h₁ = (Δ, ζI₃, 1), h₂ = (I₂, ζI₃, ζ)), so gH ↦ gK is well defined, commutes with left multiplication, and maps G/H three to one onto a product of quotients of the three factors. "One-to-one" is added. v0.6 line 396.
- **S24 · Correct; the v0.5 proof holds for every finite set, the empty one included.** CONFIRMED. No change.
- **S25 · Correct; it could say that the dependence on the internal point comes in through N25a and N20.** CONFIRMED. Incomplete; left (section 9).
- **S26 · Correct.** CONFIRMED. No change.
- **S27-1 · The absence of further coordinates is a premise.** CONFIRMED. No change.
- **S27-2 · The copy index is not a direction.** CONFIRMED. No change.
- **S27-3 · A change of basis is not a changed wave.** CONFIRMED. No change.
- **S27-4 · "The overlap matrix of two bases and the matrix acting on the coefficient list are not the same" is false for a symmetric unitary M.** CONFIRMED. As F3. The clause is taken out; "the list" becomes "the coefficient list", the words the removed clause had used. v0.6 line 500.
- **S27-5 · The absence of a response is stated.** CONFIRMED. No change.
- **S27-6 · Leaving out two attribute names derives nothing about them.** CONFIRMED. DIFFERENCE (5) says the mathematics has nothing for them; no change.

## 5. Section 11 of the file

- **11.1 · Qualified absence: N3b gives a conditional topology and smooth structure, the coordinate order an orientation; for c > 0 the reversal holds.** CONFIRMED. The item says so; no change.
- **11.2 · The restricted metric has one negative and three positive directions when h is positive definite and Cf ≠ 0, and is degenerate at Cf = 0.** CONFIRMED. The item says that the one time direction needs C·f ≠ 0; no change.
- **11.3 · Qualified absence: the file takes the product as a premise; its absence from the earlier files cannot be checked from the message.** CONFIRMED. No change.
- **11.4 · Qualified absence: the set is the same at every event; no premise makes the metric the same.** CONFIRMED. No change.
- **11.5 · Confirmed with qualification: N15b gives mixed internal metrics.** CONFIRMED. The item names the orthogonal product metric of N13 only; not false, since the item concerns metrics between different spaces; left (section 9).
- **11.6 · Confirmed under the chosen premise.** CONFIRMED. No change.
- **11.7 · Partial absence correctly identified.** CONFIRMED. No change.
- **11.8 · An absence of a choice; product metrics exist.** CONFIRMED. No change.
- **11.9 · Confirmed.** CONFIRMED. No change.
- **11.10 · Confirmed.** CONFIRMED. No change.
- **11.11 · Confirmed.** CONFIRMED. No change.
- **11-L · The list at the end of section 11 names three NOT FIXED items; with N27d there are four.** CONFIRMED. The list is introduced as "The items labelled NOT FIXED", so it read as complete and was not; N27d is added. The check of version 0.4 left this list unchanged; it is corrected now. v0.6 line 448.

## 6. List A (hidden premises and dependencies)

- **A1-1 · N3b, N5b, N21b, N24a–b and N27a rest on the chart premise.** CONFIRMED. Stated in N3b; no change.
- **A1-2 · N5b and N5c use manifolds without boundary.** CONFIRMED. No change.
- **A1-3 · N6a, N13a, N21c and N22 use the conventional named matrices.** CONFIRMED. No change.
- **A1-4 · N9d: H is commutative, G is not.** CONFIRMED. No change.
- **A1-5 · N9f: a small enough chart neighbourhood, the local constancy of the element relating two lifts, and the missing transition step.** CONFIRMED. As G1.
- **A1-6 · N9h(c): smooth local choices of a representative and of a cube root.** CONFIRMED. No change.
- **A1-7 · N11b: H commutative.** CONFIRMED. No change.
- **A1-8 · N11e: H generated by nonnegative powers, since both generators have order three.** CONFIRMED. No change.
- **A1-9 · N13a′: the real inner product on the Hermitian traceless matrices.** CONFIRMED. No change.
- **A1-10 · N13a′: the sign of the Laplacian is given by the displayed expression.** CONFIRMED. No change.
- **A1-11 · N13b: the distance of a smooth positive metric.** CONFIRMED. No change.
- **A1-12 · N15a: invariance under every left translation.** CONFIRMED. No change.
- **A1-13 · N15b: coefficients in the normalized colour basis.** CONFIRMED. No change.
- **A1-14 · N16a: a nonempty codomain.** CONFIRMED. No change.
- **A1-15 · N17c: the unrestricted statement on functions is false; the norm is the one the metric gives to covectors.** CONFIRMED. As F2.
- **A1-16 · N17e and N18b: the standard complex inner products; the span is proved.** CONFIRMED. No change.
- **A1-17 · N18b and N27c: left multiplication acts by composing with the inverse.** CONFIRMED. No change.
- **A1-18 · N21c: directions are tangent vectors (N25a).** CONFIRMED. No change.
- **A1-19 · N23a′ and N23b: the torus reading is N23a's.** CONFIRMED. No change.
- **A1-20 · N27b′: a zeroth power is the constant 1.** CONFIRMED. No change.
- **A1-21 · N27c: the two outside bases in one coordinate space, as a condition.** CONFIRMED. No change.
- **A2 · Ten theorems used, applied as they should be, N9f's direct proof aside.** CONFIRMED. As G1 for N9f; no change.
- **A3-1 · The decisions and wording of earlier files cannot be checked from the message.** CONFIRMED. Cited with lines; no change.
- **A3-2 · The site's choices of waves, lengths and inputs.** CONFIRMED. No change.
- **A3-3 · The fit claims of N15c.** CONFIRMED. Quoted as the site's; no change.
- **A3-4 · The rounded values of N15d.** CONFIRMED. NOT FIXED; no change.
- **A3-5 · The flat complex line.** CONFIRMED. S17's DIFFERENCE (4) says this file gives no construction; no change.
- **A3-6 · The three one-form patterns.** CONFIRMED. N27e; no change.
- **A3-7 · The common space of the two mass bases.** CONFIRMED. N27c says it is not stated here; no change.
- **A3-8 · The finite-path construction.** CONFIRMED. N24c and N24d; no change.
- **A3-9 · Absence from files outside the message.** CONFIRMED. Section 11 names where it looked; no change.

## 7. List B (generality and approximation)

- **B1-N3b · Sixteen needs the chart premise; carried-over structures give d + 12 for every d ≥ 1.** CONFIRMED. No change.
- **B1-N4b · Bijective for every c ≠ 0; orientation depends on c and on the order.** CONFIRMED. No change.
- **B1-N5b · Products of manifolds.** CONFIRMED. No change.
- **B1-N5c · Every nonempty compact manifold without boundary of positive dimension.** CONFIRMED. No change.
- **B1-N6a · The dimension formula for every n; the sphere for SU(2).** CONFIRMED. No change.
- **B1-N9d · Nine from two independent generators of order three.** CONFIRMED. No change.
- **B1-N9h · The failure concerns the action; the bare product is separate.** CONFIRMED. No change.
- **B1-N11b · Uses that H is commutative.** CONFIRMED. No change.
- **B1-N11c–e · All exponents, all nine returns, every m ≥ 0.** CONFIRMED. No change.
- **B1-N12 · Every finite number of legs, zero included.** CONFIRMED. No change.
- **B1-N13a′ · Both signs; the two values agree at n = 0.** CONFIRMED. No change.
- **B1-N13b · Positive smooth metrics on compact connected spaces.** CONFIRMED. No change.
- **B1-N15a · The 56 only for metrics kept by every left translation.** CONFIRMED. No change.
- **B1-N15b · The inverse for every α > 0; the numbers for the given Y.** CONFIRMED. No change.
- **B1-N16b · Any sets.** CONFIRMED. No change.
- **B1-N17c · Separation of characters in general; the norm needs the metric's invariance.** CONFIRMED. No change.
- **B1-N17e · Every integer winding.** CONFIRMED. No change.
- **B1-N18b · Multiplicity 3 for the stated representation with n ≡ 2 (mod 3).** CONFIRMED. No change.
- **B1-N21c · Twelve periodic directions; infinitely many periodic and nonreturning vectors; at most four commuting.** CONFIRMED. No change.
- **B1-N23a′ · Eleven under the torus reading only.** CONFIRMED. No change.
- **B1-N24b · Any event space.** CONFIRMED. No change.
- **B1-S24 · Every finite subset of a Hausdorff space.** CONFIRMED. No change.
- **B1-N26b · Subspaces of dimensions 1, 3, 8; fixed vectors of dimension 10.** CONFIRMED. No change.
- **B1-N27b′ · Every integer winding; the winding does not give the sector.** CONFIRMED. No change.
- **B1-N27c · (conj(M))⁻¹ for every invertible M; Mᵀ for orthonormal bases; Mᵀ = M exactly for symmetric M.** CONFIRMED. As F3.
- **B2-1 · N15b's inequality is exact (integer arithmetic).** CONFIRMED. No change.
- **B2-2 · N15d's values are rounded outside values; 10 meV is a supposed input.** CONFIRMED. Marked so in N15d; no change.
- **B2-3 · Earlier double-precision runs cannot be reproduced from the message; every other number is exact.** CONFIRMED. No change.

## 8. List C (consistency and labels) and Codex's final table

- **C1-1 · N6a: the clause on complex linearity applied to both maps.** CONFIRMED. As F1.
- **C1-2 · N9f: lifts and charts were not kept apart.** CONFIRMED. As G1.
- **C1-3 · N17c against S17's DIFFERENCE (4).** CONFIRMED. As F2.
- **C1-4 · N27c(iii) and S27's DIFFERENCE (3) exclude Mᵀ = M.** CONFIRMED. As F3 and S27-4.
- **C1-5 · S23's DIFFERENCE against N9h(b): one to one is needed.** CONFIRMED. As S23.
- **C2-N1b · The forward pointer separates the definition from bijectivity.** CONFIRMED. No change.
- **C2-N2a · The supersession remark stands outside the definition.** CONFIRMED. No change.
- **C2-N3b · The chart premise is an explicit hypothesis.** CONFIRMED. No change.
- **C2-N6a · The label MATHEMATICS against the false clause.** CONFIRMED. As F1.
- **C2-N9a and N9a′ · The split holds.** CONFIRMED. No change.
- **C2-N13a and N13a′ · The split holds.** CONFIRMED. No change.
- **C2-N16a · Existence for any codomain would exceed the definition; the wording names a map.** CONFIRMED. No change.
- **C2-N16c and N16c′ · The split holds.** CONFIRMED. No change.
- **C2-N17a · Its sentence on χ = 1 is a consequence under DEFINITION.** CONFIRMED. As N17a; left (section 9).
- **C2-N17c · The label MATHEMATICS against the clause on functions.** CONFIRMED. As F2.
- **C2-N23a and N23a′ · The split holds.** CONFIRMED. No change.
- **C2-N24a and N24a′ · The split holds.** CONFIRMED. No change.
- **C2-N24c · A definition by reference is not self-contained.** CONFIRMED. As N24c; no change.
- **C2-N27b and N27b′ · The split holds.** CONFIRMED. No change.
- **C2-N27c · The label MATHEMATICS against the exclusion of symmetric M.** CONFIRMED. As F3.
- **C3-1 · N2a and N2b.** CONFIRMED. Consistent; no change.
- **C3-2 · N3b and N1c.** CONFIRMED. Consistent; no change.
- **C3-3 · N5b and N5c.** CONFIRMED. Consistent; no change.
- **C3-4 · N9h(a), (b) and (c).** CONFIRMED. Consistent; no change.
- **C3-5 · N11d and N21c.** CONFIRMED. Consistent; no change.
- **C3-6 · N13a and N13a′.** CONFIRMED. Consistent; no change.
- **C3-7 · N13b and N15b.** CONFIRMED. Consistent; no change.
- **C3-8 · N16b and N17c.** CONFIRMED. Consistent; no change.
- **C3-9 · N17e and N18b.** CONFIRMED. Consistent; no change.
- **C3-10 · N18b and N27b′.** CONFIRMED. Consistent; no change.
- **C3-11 · N21c(i) and N21c(ii).** CONFIRMED. Consistent; no change.
- **C3-12 · N21c(ii) and the v0.4 closed curve.** CONFIRMED. Consistent; no change.
- **C3-13 · N26b's two turns.** CONFIRMED. Consistent; no change.
- **C3-14 · N27a and N18b.** CONFIRMED. Consistent; no change.
- **C3-15 · N27c's change of basis and its unchanged wave.** CONFIRMED. Consistent; no change.
- **T-1 · N6a's v0.5 clause is false for the inverse.** CONFIRMED. As F1.
- **T-2 · N9h(b), onto in any case: correct.** CONFIRMED. No change.
- **T-3 · N11e, zero repetitions: correct.** CONFIRMED. No change.
- **T-4 · N13a, the basis pointer: correct.** CONFIRMED. No change.
- **T-5 · N13a′, both signs: correct.** CONFIRMED. No change.
- **T-6 · N13b(iv), the curve of least length: correct.** CONFIRMED. No change.
- **T-7 · N16a, the statement moved out: correct.** CONFIRMED. No change.
- **T-8 · N17c, two different characters: correct.** CONFIRMED. No change.
- **T-9 · S17, maps into a bundle: correct, and it shows N17c's clause false.** CONFIRMED. As F2.
- **T-10 · S21, a curve that runs back along its route: correct.** CONFIRMED. No change.
- **T-11 · S23, the torus reading named as a reading: correct.** CONFIRMED. No change.
- **T-12 · N24a, the consequence taken out of the definition: correct.** CONFIRMED. No change.
- **T-13 · S24, the finite-set argument: correct.** CONFIRMED. No change.
- **T-14 · N26b, the inverse turn: correct.** CONFIRMED. No change.
- **T-15 · N27c, the transpose: correct.** CONFIRMED. No change.
- **T-16 · N27c, the exclusion of M: false for symmetric unitary M.** CONFIRMED. As F3.

## 9. Incomplete findings left for a later round

None of these makes the file say something false, and none is one that a reader would be misled without: in each case the missing point is stated in the item named, or the line states its own case.

1. S1's DIFFERENCE: the choice of the whole set ℝ × ℝ³ says more than the number of directions (stated in N1a).
2. S4's DIFFERENCE: the case c < 0 (the line states c > 0; N4b covers every c ≠ 0).
3. S9's DIFFERENCE: compactness (N9g; S10's sentence names it).
4. S12's DIFFERENCE: the empty product and the order of the legs (N12).
5. S20's DIFFERENCE: the dependence of the wave is part of the definition (N20).
6. S25's DIFFERENCE: the dependence on the internal point comes in through N25a and N20.
7. N17d: its entry for (d) names the one-form and not the scalar F (S16's and S17's DIFFERENCE name both).
8. Section 11, item 5: N15b's mixed internal metrics (N15b).
9. N17a: a consequence under a DEFINITION (the label; its pointer to N16b gives the reason).
10. Three further results offered by Codex (N18b, N21c, N27b′): true, not added (the lead's point 1).

## 10. Every sentence the pairs add or change, re-read clause by clause

1. Header (v0.6 line 3). "38 true, 3 false (N6a, N17c, N27c: in each, one clause was false, and it is taken out) and 1 true with a step missing in the proof (N9f: the change between two charts of G/H; the step is supplied)": each clause matches Codex's reply and the pairs. The tally is this file's.
2. N6a (v0.6 line 125). "The map and its inverse (A ↦ its first column) are restrictions of real-linear maps": true of L (real-linear) and of P(A) = Ae₁ (complex-linear, hence real-linear). "So both are smooth": a linear map is smooth, and so is its restriction to the embedded submanifolds S³ and SU(2), whose images lie in SU(2) and S³. "SU(2) and S³ are diffeomorphic": a smooth bijection with a smooth inverse.
3. N9f (v0.6 line 172). "If φ₁∘s₁ and φ₂∘s₂ are two such charts, with φ₁ a chart of G on g₁U, φ₂ one on g₂U, and s₁, s₂ the inverses of π on g₁U and g₂U": the charts of the preceding sentence, written out. "Near each point of their overlap s₂ = R_h∘s₁ for one fixed h ∈ H": s₂(x) and s₁(x) lie in the same coset s₁(x)H, and s₁(x)⁻¹s₂(x) is continuous with values in the finite set H, so it is constant near each point. "The change between them there is φ₂∘R_h∘φ₁⁻¹": (φ₂∘s₂)∘(φ₁∘s₁)⁻¹ = φ₂∘s₂∘π∘φ₁⁻¹ = φ₂∘R_h∘φ₁⁻¹ there. "Which is smooth": R_h is smooth on G, and φ₁⁻¹, φ₂ are charts of G. Every clause is needed for the step.
4. N17c (v0.6 line 314). "The β of (d) is a one-form": S17(d) says "one complex one-form β". The clause "and needs a statement of its own" is not needed for (i) or (ii) and is taken out.
5. S23's DIFFERENCE (v0.6 line 396). "It is not a quotient formed factor by factor from G" (N9h(a)), "nor matched with such a product by a one-to-one map that commutes with left multiplication by G" (N9h(b), exactly), "but as a bare manifold it is a product of one space made from each of the three groups" (N9h(c)): each true as written.
6. Section 11's list (v0.6 line 448). Four items carry the label NOT FIXED (N15c, N15d, N17d, N27d; Codex's P2 agrees), and N27d is "Which matrix", the matrix on the copy index.
7. N27c(iii) (v0.6 line 490). "If both bases are orthonormal, M is unitary" (proved in (iii)); "(conj(M))⁻¹ = Mᵀ, since conj(M)·Mᵀ = conj(M·M†) = I₃": conj(M·M†) = conj(M)·conj(M†) = conj(M)·Mᵀ, and M·M† = I₃ for a square M with M†M = I₃; "the matrix acting on the coefficient list is Mᵀ": by (i). Each true for every unitary M.
8. S27's DIFFERENCE (3) (v0.6 line 500). "For M = U_u†U_d unitary, the coefficient list changes by Mᵀ": M is N27c's change of copy basis, and for every unitary M it acts on the list by Mᵀ (N27c(iii)). "A winding alone does not give the sector of the copies" (N27b′(ii)): unchanged.

---

## Quotations in version 0.6 that hold a refused word or phrase

The pairs of version 0.6 add no such quotation and remove none. This is the full, current list for version 0.6, with line numbers of version 0.6 (version 0.5 with `PAIRS_v0.5_to_v0.6.json` applied, computed by program; each line is the version 0.5 line plus 2). It holds every place where the file quotes a source holding one of the three refused words, one of the two refused attribute phrases, or the refused word for a fixed principle (singular or plural). Site pages are in `SITES\yang-mass-gap\docs\`, with the HTML line. 18 quotations.

| # | Item | Line (v0.6) | Source | Quoted text |
|---|---|---:|---|---|
| 1 | S1, DIFFERENCE | 63 | bridge index, `yang-mills-bridge\index.html` line 275 (whole sentence: "Take the electrically neutral waves of our free wave law on the fixed symmetric internal geometry.") | "our free wave law" |
| 2 | S1, DIFFERENCE | 63 | Article 4.1, `particle-reconstruction\Particle-Reconstruction.html` line 282 (linked copy line 95) | "a separable free wave law" |
| 3 | S2 (the sentence itself) | 65 | the register, `PRINCIPLES_DRAFT_v0.7_candidate.md` line 30, row A2 | "What: the internal spaces. Each attribute is encoded in its own internal space: electric charge, colour, flavour, spin, inertia, gravitational coupling and charge coupling." |
| 4 | S2, DIFFERENCE (3) | 75 | 9.1, `three-objects\01-objects-framework.html` line 328 | "response laws" |
| 5 | N15c | 275 | Article 4.1, line 227 (linked copy line 41) | "A triangle test proves that every invariant metric on this space fails the joint fit under the scalar Laplacian wave law, however the two sets of eigenvectors are oriented." |
| 6 | S17, passage (d) | 305 | 9.2, `three-objects\02-object-geometry.html` line 345 | "Choose one complex scalar F and one complex one-form β. A scalar gives a value. A one-form gives a linear reading of a small displacement. Under a return we must transform both the coefficient and the direction that β reads. Take F unchanged on both returns. Take β unchanged on h₂ and multiplied by ζ⁻¹ on h₁. This is a twisted field, whose local descriptions differ by a specified phase." |
| 7 | S18 (the sentence itself) | 327 | 9.1 line 328 | "Flavour uses independent copies and their mixing. Inertia concerns the response of the whole. Gravitational and electric coupling require response laws. The model adds no coordinates for these four roles." |
| 8 | S19, row "Gravity K_G" | 333 | 9.2 line 321 | "A tidal response is a possible extra measurement. Free fall and the external source still require their own laws." |
| 9 | N18c | 342 | 9.1 line 328 | "response laws" |
| 10 | N18c | 342 | 9.1 line 328 | "Gravitational and electric coupling require response laws." |
| 11 | N18c | 342 | 9.2 line 321 | "Free fall and the external source still require their own laws" |
| 12 | S18 and S19, DIFFERENCE (1) | 344 | the register, line 30 (as in #3) | "gravitational coupling and charge coupling" |
| 13 | S18 and S19, DIFFERENCE (4) | 344 | 9.2 line 321 | "still require their own laws" |
| 14 | S18 and S19, DIFFERENCE (4) | 344 | 9.1 line 328 | "require response laws" |
| 15 | Section 11, item 3 | 430 | Article 4.1 line 282 (linked copy line 95) | "Assume a separable free wave law on flat M^3,1 times the internal space." |
| 16 | Section 11, item 3 | 430 | Article 4.1 line 282 (as #15) | "Assume a separable free wave law" |
| 17 | Section 11, item 10 | 444 | 9.1 line 328 | "response laws" |
| 18 | S27, DIFFERENCE (5) | 500 | 9.1 line 328 | "require response laws" |

Besides these, the file names the refused word itself, in quotation marks, to say that it marks a gap. These are not quotations of a sentence; each points to quotations above: line 63 (#1, #2), 75 (#4), 275 (#5), 279 (S13–S15's DIFFERENCE (3), pointing to #1, #2), 299 (S16's DIFFERENCE (3), pointing to #1, #2), 342 (twice, #10, #11), 344 (#13, #14), 430 (#16), 444 (#17), 500 (#18).

Of the three refused words, only the first occurs in a quotation (#6); the other two occur nowhere in version 0.6. No refused word occurs in the file's own sentences (checked by program over version 0.6: 31 occurrences of the refused terms, all inside quotation marks, the same 31 as in version 0.5).

---

## Not read

`codex_check_v0.5/MESSAGE_check_math.md`, `MESSAGE_textbook.md` and `USAGE_check_math.json`; no textbook reply for version 0.5 is in the folder. As before, the site's §8.16, Article 2.6 and article 8.13 are unread, and the Lean of his article page was read only in the parts quoted.
