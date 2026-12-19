# Check of Codex's findings on the Geometry file, version 0.3

18 December 2026. Written by a Claude helper for the lead. Codex's reply: `codex_check_v0.3/REPLY_check_math.md`, read whole (3497 lines). The file checked is `GEOMETRY_MATH_UNDER_EACH_SENTENCE_v0.3.md` on disk; it is identical to version 0.2 with the 35 pairs of `PAIRS_v0.2_to_v0.3.json` applied (checked by program). Each finding was checked by the helper's own working, by hand and, where a matrix, a determinant or a function could be computed, by a small Python program. The corrections are the 45 pairs of `PAIRS_v0.3_to_v0.4.json`, each marked "(v0.4)"; the pairs are not applied here.

**Tally.** 205 findings: 197 CONFIRMED, 8 PARTLY, 0 WRONG. Of the confirmed findings, 75 led to a correction and 122 need none (they agree with what version 0.3 already says, or they only report that Codex could not see a source); of the partly confirmed, 4 led to a correction.

**The results on H are unchanged.** |H| = 9, H ≅ ℤ/3 × ℤ/3; every return other than the identity needs at least two of the three factors; none needs only one. Codex found N9c, N9d, N11c and N11d TRUE and recomputed all nine elements.

**Names.** No item's name changed. Six items that held a proved statement under DEFINITION are split; the proved part is a new MATHEMATICS item with the same name and a prime: N9a′, N13a′, N16c′, N23a′, N24a′, N27b′. N1b and N4a are reworded so that they assert nothing, and keep their names. Two cross-references move to the new items: S2's DIFFERENCE (3) now points to N27b′, S16's DIFFERENCE (1) to N16c′.

---

## 1. The one item Codex found TRUE BUT THE PROOF HAS A GAP

- **G1 · N21c(ii), "other closed curves can leave π(g) in any direction" without proof.** CONFIRMED. Codex's curve c_Y(t) = π(g·exp((sin(2πt)/(2π))·Y)) closes (sin 0 = sin 2π = 0) and has velocity dπ_g(gY) at t = 0 (the factor has derivative 1 there), and by N25b these are all tangent vectors at π(g); the proof is added.

## 2. Codex's preliminary checks and section 0

- **P1 · Arithmetic of the earlier tallies (35, 113, 31, 57, 125, 69).** CONFIRMED. All sums agree; no change.
- **P2 · The two event tuples differ by a permutation.** CONFIRMED. Section 0 already says so; no change.
- **P3 · Replacing t by s = ct needs c ≠ 0.** CONFIRMED. Stated in N4b; no change.
- **P4 · H is named before h₁, h₂ ∈ G is proved.** CONFIRMED. A pointer to N9b is added in section 0.
- **P5 · Topology and smooth structure come from N9f and the chart premise.** CONFIRMED. Already said; no change.
- **P6 · The tangent identification rests on N6a.** CONFIRMED. Already cited; no change.
- **P7 · The letter e has three uses.** CONFIRMED. A note on the identity, the exponential and the quoted charge unit is added.

## 3. Item-by-item findings and DIFFERENCE lines

### Section 1 (S1, S2)

- **S1-a · E alone does not give the chart premise.** CONFIRMED. N1c and N3b already say so; no change.
- **S1-b · (t, x, y, z) → (x, y, z, ct) has determinant −c, so the two orders give opposite orientations for c > 0.** CONFIRMED. The matrix with rows (0,1,0,0), (0,0,1,0), (0,0,0,1), (c,0,0,0) has determinant −c (checked); added to S4's DIFFERENCE and section 11 item 1.
- **S1-c · The signs of the site's free equation rest on the page.** CONFIRMED. Codex could not see the page; the file quotes it; no change.
- **S1-d · No metric follows from the number of coordinates.** CONFIRMED. Already kept apart; no change.
- **N2a · A name for a space is not an encoding.** CONFIRMED. Version 0.2 already says N2a says nothing of encoding; no change.
- **S2-1 · "Claims no product" does not exclude a product.** CONFIRMED. A clause "to claim none is not to exclude any" is added to DIFFERENCE (4).
- **S2-2 · The three-way distinction in (2) is correct.** CONFIRMED. No change.
- **S2-3 · W has dimension 3, the functions 18; the linear coefficient space is W̄.** CONFIRMED. Added to DIFFERENCE (3).
- **S2-4 · Flavour for W is an added reading.** CONFIRMED. Added to DIFFERENCE (3).
- **S2-5 · Naming the factors for charge, spin and colour is a premise.** CONFIRMED. Already in DIFFERENCE (2) ("which the site names") and S26 (4); no change.
- **S2-6 · The signs u^n and u^{−n} agree through g⁻¹.** CONFIRMED. No change.
- **S2-7 · N27b does not give all allowed spin and colour labels at every winding.** CONFIRMED. The file does not claim it; no change.

### Section 2 (S3)

- **S3-1 · The option does not give the covering group, the product with E, a smooth structure or the identification of directions.** CONFIRMED. Added to S3's DIFFERENCE.
- **S3-2 · A Lean abbreviation names a type, not all structures used with it.** CONFIRMED. N3b's sentence is reworded as a note on the files: in Mathlib that type carries the product topology, the topology of the chart premise; the page shows no smooth structure.
- **S3-3 · Sixteen dimensions fix no metric, wave or atlas.** CONFIRMED. S3's DIFFERENCE already says the metric and the kind of wave are NOT FIXED; no change.
- **N3b · The d = 4 proof now holds.** CONFIRMED. No change.

### Section 3 (S4 to S6)

- **N4a · "A length" is a statement about units.** CONFIRMED. Removed from the DEFINITION; the site's "in metres" is cited instead (also C2).
- **N4b · Stronger: a linear diffeomorphism for c ≠ 0; at c = 0 not onto.** CONFIRMED. Added (determinant c; image the hyperplane s = 0).
- **N4c · No value or nonzero condition for C in the item.** PARTLY. True of the item; the register's A6 lists C among "The fixed values" (line 34), and a pointer saying N4b needs only c ≠ 0 is added.
- **S4 · The full order change has determinant −c.** CONFIRMED. Added (S1-b).
- **S5 · Four precision points (16 is a dimension, two meanings of 13, a discontinuous labelling, the supersession).** CONFIRMED. All four already in the file; no change.
- **N6a · The second check gives a diffeomorphism with S³.** CONFIRMED. Added (both maps are restrictions of linear maps).
- **S6 · Amplitude column.** CONFIRMED. No change.

### Section 4 (S7 to S10)

- **S7 · Isomorphic fibres do not by themselves give a global product.** CONFIRMED. N7 takes the product as a premise, as its DIFFERENCE (2) says; no change.
- **S8 · Dimension from the finite free action.** CONFIRMED. No change.
- **N9e · Reaching the nine endpoints needs N9g and N11c.** CONFIRMED. A pointer is added.
- **N9h(b) · Stronger: an equivariant one-to-one map into the product is already excluded.** CONFIRMED. The proof uses only that f is one to one; "onto" becomes "into".
- **N9h(c) · The cube map has nonzero derivative.** CONFIRMED. No change.
- **S9-1 · The representatives give exponents only mod 3, not numbers of turns.** CONFIRMED. Added.
- **S9-2 · An endpoint depends on the chosen start; the return does not.** CONFIRMED. N11b(ii) says so; no change.
- **S10 · Path-connected, transitive, H not normal.** CONFIRMED. Already in version 0.3; no change.

### Section 5 (S11, S12)

- **S11-1 · "Checking the generators" needs a stated property.** CONFIRMED. DIFFERENCE (1) already says so; no change.
- **S11-2 · Return e does not make a loop constant or contractible.** CONFIRMED. Not claimed anywhere; no change.
- **S11-3 · The path parameter is not a clock.** CONFIRMED. DIFFERENCE (4) already says no time period is part of this; no change.
- **S11-4 · Repetition keeps the dimension because the space is unchanged.** CONFIRMED. DIFFERENCE (3) says so; no change.
- **S11-5 · Three repetitions concern returns, not paths.** CONFIRMED. No change.
- **S12 · "None" is right; the mathematics also covers the empty product and why the order is essential.** CONFIRMED. Both are already in N12; no change.

### Section 6 (S13 to S15)

- **N13a-1 · The electric harmonic's coefficient needs a stated Laplacian.** CONFIRMED. N13a′(ii) now states it: on the circle with squared length R_E²dθ², −d²/ds² sends e^{inθ} to (n²/R_E²)e^{inθ}, and with i/√2 the value is n²/(2R_E²) (checked).
- **N13a-2 · S14's literal normalization is not applied to U(1).** CONFIRMED. Already in S13–S15's DIFFERENCE (4); now with the Laplacian named.
- **N13b-1 · The one-parameter paths need not be shortest.** CONFIRMED. Not claimed; no change.
- **N13b-2 · The distance proof lifts open paths, but N11b(i) is worded for closed ones.** CONFIRMED. The citation now names path lifting for every path (Hatcher, Proposition 1.30).
- **N13b-3 · "Least length" is an infimum; a shortest curve exists here anyway.** CONFIRMED. The proof uses the infimum; no change.
- **S13–15-1 · The sign of 1/√2 is not fixed by the normalization.** CONFIRMED. Both signs give one metric; no change.
- **S13–15-2 · Harmonic values need the Laplacian.** CONFIRMED. As N13a-1.
- **S13–15-3 · The 56 are positive left-invariant metrics.** CONFIRMED. Already stated; no change.
- **S13–15-4 · Left invariance on G/H does not make the metric the same at every event.** CONFIRMED. Section 11 item 4 already says it is not stated; no change.
- **S13–15-5 · Squared length in N15a.** CONFIRMED. Corrected in version 0.3; no change.

### Section 7 (S16, S17)

- **N16a-1 · "The set of its values" may read as the image.** CONFIRMED. Now "a set that holds its values, its codomain".
- **N16a-2 · N16a does not cover the twisted kinds.** CONFIRMED. A sentence is added: N16a is the ordinary kind (C1.3).
- **N16c-1 · "The label is the element" is too strong.** CONFIRMED. Now "names the element"; several labels name one element (C1.4).
- **N16c-2 · The labels are infinitely many, as many as the whole numbers.** CONFIRMED. N16c′ now says so.
- **S16 · Four further distinctions.** CONFIRMED. All four already in DIFFERENCE (2) and N16c′; no change.
- **N17e-1 · Two different representations are called ρ_n.** CONFIRMED. A note says this ρ_n acts on ℂ², N18b's on ℂ² ⊗ ℂ³.
- **N17e-2 · Stronger: the obstruction holds for every n; with the twist of (c), ξ ∈ ℂ·e₁ and 3 | n.** CONFIRMED. Proved and checked numerically for n = −3, 0, 1 and ξ = e₁, e₂; added.
- **S17-1 · No construction of the "flat complex line".** CONFIRMED. Added as DIFFERENCE (4).
- **S17-2 · N17a asks no continuity or derivative.** CONFIRMED. Added.
- **S17-3 · One set V of values does not give a one-form.** CONFIRMED. Added.
- **S17-4 · Every winding (as N17e-2).** CONFIRMED. As N17e-2.
- **S17-5 · Keep the two ρ_n apart (as N17e-1).** CONFIRMED. As N17e-1.
- **S17-6 · The family and the measure of (a) are unproved.** CONFIRMED. Already said; no change.
- **S17-7 · The numbering (1), (3), (2).** CONFIRMED. The order is restored.

### Section 8 (S18, S19)

- **N18a · The allocation is a premise.** CONFIRMED. Labelled MODEL PREMISE; no change.
- **N18b-1 · The W̄ ⊗ V correction holds.** CONFIRMED. No change.
- **N18b-2 · Stronger: for w ∉ W no v ≠ 0 gives a map on G/H.** CONFIRMED. Added, by the span argument with A = (ρ_n(h)w − w)·v†.
- **S18-1 · The coefficient space is exact only in a fixed sector.** CONFIRMED. Already said; no change.
- **S18-2 · The coefficients enter through W̄.** CONFIRMED. Added to DIFFERENCE (3).
- **S18-3 · Copies as flavours is external.** CONFIRMED. Already said; no change.
- **S18-4 · A passive change of basis is not "can mix".** CONFIRMED. Added to DIFFERENCE (3).
- **S18-5 · No criteria for an oscillator, binding, calibration, polarizing.** CONFIRMED. DIFFERENCE (4) already says so; no change.
- **S18-6 · m = E_rest/C² is quoted, not derived.** CONFIRMED. Already said; no change.

### Section 9 (S20 to S23)

- **S20 · The definition adds the wave's dependence.** CONFIRMED. N20 states it; no change.
- **N21b · Compactness and a constant event are separate.** CONFIRMED. Already said; no change.
- **N21c-1 · The T_k are periods of the unscaled paths; the paths on [0, 1] come back at t = 1.** CONFIRMED. Clarified.
- **N21c-2 · Directions as vectors or as lines.** CONFIRMED. Infinitely many either way; no change.
- **N21c-3 · Least periods are right (no element of H other than e has one factor).** CONFIRMED. No change.
- **S21-1 · "Not every direction does" needs "one-parameter".** CONFIRMED. Qualified, with the closed-curve result of G1.
- **S21-2 · Infinitely many periodic directions; more than the whole numbers.** CONFIRMED. Now "one for each s in [0, 2π)".
- **S21-3 · Compactness gives no period.** CONFIRMED. N21b already says so; no change.
- **S22 · Correct.** CONFIRMED. No change.
- **N23a · The torus reading is an added choice.** CONFIRMED. Already marked this file's; the proved parts moved to N23a′.
- **N23b · Correct.** CONFIRMED. No change.
- **S23-1 · "But not of a space for each of the three factors of G" is false for the bare manifold.** CONFIRMED. N9h(c) gives (SU(2)/⟨Δ⟩) × SU(3) × U(1); the clause is corrected to what N9h(a), (b) exclude.
- **S23-2 · The Lean circles need positive lengths.** PARTLY. The page shows `(m j).length_pos` (line 722); a pointer is added; the rest of the Lean was not read.
- **S23-3 · Other omissions (Ride 1 only, the torus reading, no multiplication).** CONFIRMED. Already said; no change.

### Section 10 (S24)

- **N24a · Continuity theorem inside a DEFINITION.** CONFIRMED. Moved to N24a′ (C2).
- **N24b · Correct.** CONFIRMED. No change.
- **N24c · The referenced definitions are not in the file.** PARTLY. They are in the premise-2 file (its M3a, M3b), which Codex did not have; no change.
- **N24d · Correct.** CONFIRMED. No change.
- **S24-1 · A finite set carries only constant continuous paths.** CONFIRMED. Added with proof (Hausdorff, discrete, connected interval).
- **S24-2 · No formula, extension, factor per path or measure.** CONFIRMED. Already said; no change.

## 4. Section 11: Codex's check of the eleven entries

- **11.1 · Orientation from an ordered chart.** CONFIRMED. The site's order gives the opposite orientation for c > 0; added.
- **11.2 · The restricted metric needs C·f ≠ 0; f > 0 is more than needed.** CONFIRMED. The file says C·f ≠ 0; no change.
- **11.3 · The product is this file's premise.** CONFIRMED. Already said ("in the source files"); no change.
- **11.4 · Same set, metric not stated.** CONFIRMED. No change.
- **11.5 · No distance between spaces.** CONFIRMED. No change.
- **11.6 · W is not an attribute space.** CONFIRMED. No change.
- **11.7 · Transformations given per kind of wave; none chosen.** CONFIRMED. No change.
- **11.8 · No metric on E × G/H.** CONFIRMED. No change.
- **11.9 · No definition of "encoded".** CONFIRMED. No change.
- **11.10 · No response mathematics.** CONFIRMED. No change.
- **11.11 · No finite set and step table.** CONFIRMED. No change.
- **11-F1 · An ordered chart gives one of two orientations.** CONFIRMED. As 11.1.
- **11-F2 · Φ(X, ξ) alone does not prove a product.** PARTLY. Item 3 cites Φ(X, ξ) as where the product is found, together with two other places, not as a proof; no change.
- **11-F3 · Transformations exist conditionally.** CONFIRMED. Item 7 says only that none is chosen; no change.
- **11-F4 · The NOT FIXED list grows to four with N27d.** CONFIRMED. Section 12's "Added to the lists" says so; no change.

## 5. Section 12 (S25 to S27)

- **N25a · No link from names to directions.** CONFIRMED. N26c states the absence; no change.
- **S25 · Correct.** CONFIRMED. No change.
- **N26a · The names are not derived.** CONFIRMED. S26's DIFFERENCE (4) says so; no change.
- **N26b · Colour and electric directions are the same at every representative; 10 fixed dimensions.** CONFIRMED. Added.
- **S26 · Four details (colour and electric fixed, the spin plane invariant as a whole, 12 alone does not give the subspaces, 16 needs the chart premise).** CONFIRMED. The first is added; the others are already in N26b, N26a and DIFFERENCE (3); no change for them.
- **N27a · The allocation is a premise.** CONFIRMED. Corrected in version 0.3; no change.
- **N27b · Uniqueness and two constructions inside a DEFINITION.** CONFIRMED. Moved to N27b′ (C2), with Codex's exact test (t = 0, π/2, π/3 gives 1/8 = 1/2) added.
- **N27c-1 · The site's matrix is of the kind of (i) only if the two bases are bases of one space.** CONFIRMED. The condition is stated and proved (M = U_u†U_d; checked numerically); T is not defined in this file.
- **N27c-2 · A passive change, not a transition.** CONFIRMED. Already in S27 (3); no change.
- **S27 · Five further points.** CONFIRMED. All five already in the file; no change.

## 6. List A (hidden premises)

- **N3b, chart premise.** CONFIRMED. Stated; no change.
- **N4b, c ≠ 0.** PARTLY. Stated; that C ≠ 0 comes from A6, now pointed to in N4c.
- **N5b, fixed-dimensional manifolds.** CONFIRMED. The usual convention; no change.
- **N5c, its hypotheses.** CONFIRMED. All hold; no change.
- **N6a, closed-subgroup theorem.** CONFIRMED. Cited; no change.
- **N9d, commutativity of H.** CONFIRMED. From N9c; no change.
- **N9e, reaching the endpoints.** CONFIRMED. Pointer added.
- **N9f, Hausdorff and the quotient theorem.** CONFIRMED. Cited; no change.
- **N9h(c), smooth local choices.** CONFIRMED. Stated; no change.
- **N11b(ii), H commutative.** CONFIRMED. Stated; no change.
- **N11d, based loops and constant factors.** CONFIRMED. Stated in version 0.3; no change.
- **N11e, the identity for every g.** CONFIRMED. Stated; no change.
- **N12, right displacements.** CONFIRMED. Stated; no change.
- **N13b, Riemannian conventions.** CONFIRMED. Standard; no change.
- **N13b, open-path lifting.** CONFIRMED. Citation corrected.
- **N15a, invariance under left G.** CONFIRMED. Stated; no change.
- **N15a, positive symmetric forms.** CONFIRMED. Stated; no change.
- **N15b, normalized basis.** CONFIRMED. Stated in version 0.3; no change.
- **N16b, V as codomain.** CONFIRMED. N16a now says codomain.
- **N17c, metric and covector norm.** CONFIRMED. Stated; no change.
- **N17e, the two-dimensional representation.** CONFIRMED. Note added (N17e-1).
- **N18b, the six-dimensional representation.** CONFIRMED. Stated; no change.
- **N18b, copies as flavour.** CONFIRMED. Marked as the site's; no change.
- **N21c, arbitrary initial directions.** CONFIRMED. Proof added (G1).
- **N21c, generator period against path parameter.** CONFIRMED. Clarified (N21c-1).
- **N22, SU(3) simply connected.** CONFIRMED. Cited; no change.
- **N23b, the torus reading.** CONFIRMED. Stated; no change.
- **N24b, product topology.** CONFIRMED. Now N24a′.
- **N26b, same generator at different representatives.** CONFIRMED. Stated; no change.
- **N27c, one inner-product space.** CONFIRMED. Condition added (N27c-1).
- **Interpretation 1 · The factors as charge, spin and colour.** CONFIRMED. Marked as the site's naming (S2 (2), S26 (4)); no change.
- **Interpretation 2 · W as flavour.** CONFIRMED. Marked as the site's statement (N18b); no change.
- **Interpretation 3 · Inertia as a response of the whole.** CONFIRMED. NOT STATED ON FILE (N27f); no change.
- **Interpretation 4 · One metric or one kind of wave.** CONFIRMED. NOT FIXED (N15c, N17d); no change.
- **Interpretation 5 · The same metric at every event.** CONFIRMED. NOT STATED ON FILE (section 11 item 4); no change.
- **Interpretation 6 · Physical meaning of periods and harmonic formulas.** CONFIRMED. Not taken up (S11 (4), S13–S15 (3)); no change.
- **Interpretation 7 · Path contributions, finite steps, a sum or a measure.** CONFIRMED. N24c, N24d, S24 (3); no change.
- **Interpretation 8 · A mixing operation.** CONFIRMED. NOT FIXED (N27d) and S27 (3); no change.
- **Interpretation 9 · Derivatives or a flat line from a twist.** CONFIRMED. Now said in S17 (4).
- **Interpretation 10 · The contents of other files.** CONFIRMED. Codex could not see them; the file cites them with lines; no change.

## 7. List B (generality)

- **B1 · The sixteen numbers and their origins.** CONFIRMED. No change.
- **B2.1 · N5b, manifolds without boundary.** CONFIRMED. No change.
- **B2.2 · N5c, positive dimension.** CONFIRMED. No change.
- **B2.3 · N9h(c) is particular to this H.** CONFIRMED. Not claimed general; no change.
- **B2.4 · N11b needs H commutative.** CONFIRMED. No change.
- **B2.5 · N11d classifies needed movement only.** CONFIRMED. No change.
- **B2.6 · N11e concerns its stated test.** CONFIRMED. No change.
- **B2.7 · N13b's right invariance under all of G is for the orthogonal metric only.** CONFIRMED. N17c already asks only invariance under H; no change.
- **B2.8 · N15a exhausts left-invariant metrics only.** CONFIRMED. No change.
- **B2.9 · N15b selects no metric.** CONFIRMED. No change.
- **B2.10 · N17e holds for every n.** CONFIRMED. Added (N17e-2).
- **B2.11 · N18b, one sector.** CONFIRMED. No change.
- **B2.12 · N21c, one-parameter paths.** CONFIRMED. Qualified (S21-1).
- **B2.13 · N23, the torus reading.** CONFIRMED. No change.
- **B2.14 · N24b, continuous paths only.** CONFIRMED. S24's DIFFERENCE now proves the finite-set fact.
- **B2.15 · N26b, subspaces against single directions.** CONFIRMED. Already in version 0.3; no change.
- **B2.16 · N27c, passive change.** CONFIRMED. No change.
- **B2.17 · N27e, the number of one-form copies is quoted.** PARTLY. N27e already says "The site finds three"; no change.
- **B3 · Approximations.** CONFIRMED. All exact; the rounded radii of N15d are marked so; the note in N15b now gives 10¹⁰ < YᵀY < 10¹¹ from the exact bounds.

## 8. List C (consistency)

- **C1.1 · N9h(c) against S23's last clause.** CONFIRMED. Corrected (S23-1).
- **C1.2 · N13a against S14's literal normalization.** CONFIRMED. The difference is in S13–S15's DIFFERENCE (4) and now in N13a′(ii).
- **C1.3 · N16a against N17.** CONFIRMED. N16a now says it is the ordinary kind.
- **C1.4 · N16c's opening against its own labels.** CONFIRMED. Corrected (N16c-1).
- **C1.5 · N18b and N27b.** CONFIRMED. Consistent; no change.
- **C1.6 · N21c against S21's "not every direction".** CONFIRMED. Qualified (S21-1).
- **C1.7 · N21c's two parameters.** CONFIRMED. Clarified (N21c-1).
- **C1.8 · N2a against the chosen premises.** CONFIRMED. The supersession is a note; no change.
- **C1.9 · N3b against section 11 item 1.** CONFIRMED. Consistent; no change.
- **C1.10 · Section 11 item 3 against N2b, N3a, N7.** CONFIRMED. The source-file qualification is there; no change.
- **C1.11 · Section 11 item 7 against N17.** CONFIRMED. Consistent; no change.
- **C1.12 · N27a against N26a's arithmetic.** CONFIRMED. Already separated; no change.
- **C2 · N1b holds the condition for s replacing t.** CONFIRMED. Reworded: the condition is left to N4b; name kept.
- **C2 · N4a holds a unit statement.** CONFIRMED. Reworded; name kept.
- **C2 · N9a holds a proof.** CONFIRMED. Split: N9a′.
- **C2 · N13a holds the basis statement and the harmonic claim.** CONFIRMED. Split: N13a′ (i), (ii).
- **C2 · N16c holds the classification of labels.** CONFIRMED. Split: N16c′.
- **C2 · N23a holds the dimension and the torus statement.** CONFIRMED. Split: N23a′ (i), (ii).
- **C2 · N24a holds the continuity theorem.** CONFIRMED. Split: N24a′.
- **C2 · N27b holds uniqueness and two constructions.** CONFIRMED. Split: N27b′ (i) to (iii).
- **C2 · N24c's substance is elsewhere.** PARTLY. As N24c in section 3; no change.
- **C2 · N3b, N9h and N15b hold source and check notes inside MATHEMATICS.** PARTLY. Each is now marked "a note on the files" or "a note on the checks, not mathematics"; the notes are kept.
- **C3 · Fourteen statuses (N3b, N11d, N15a, N18b, N26b corrected; N13b, N15b, N16c, N17e, N21c periods, N27a, N27b, N27c correct; N21c(ii) gap).** CONFIRMED. The gap is G1; no other change.

---

## Quotations in version 0.3 that hold a refused word or phrase

Every place where version 0.3 quotes a source that holds one of the three refused words, one of the two refused attribute phrases, or the refused word for a fixed principle (singular or plural). None is removed or reworded; the pairs add none. Line numbers are those of `GEOMETRY_MATH_UNDER_EACH_SENTENCE_v0.3.md`. Site pages are in `SITES\yang-mass-gap\docs\`, with the HTML line. 18 quotations.

| # | Item | Line | Source | Quoted text |
|---|---|---:|---|---|
| 1 | S1, DIFFERENCE | 57 | bridge index, `yang-mills-bridge\index.html` line 275 (whole sentence: "Take the electrically neutral waves of our free wave law on the fixed symmetric internal geometry.") | "our free wave law" |
| 2 | S1, DIFFERENCE | 57 | Article 4.1, `particle-reconstruction\Particle-Reconstruction.html` line 282 (linked copy line 95) | "a separable free wave law" |
| 3 | S2 (the sentence itself) | 59 | the register, `PRINCIPLES_DRAFT_v0.7_candidate.md` line 30, row A2 | "What: the internal spaces. Each attribute is encoded in its own internal space: electric charge, colour, flavour, spin, inertia, gravitational coupling and charge coupling." |
| 4 | S2, DIFFERENCE (3) | 69 | 9.1, `three-objects\01-objects-framework.html` line 328 | "response laws" |
| 5 | N15c | 263 | Article 4.1, line 227 (linked copy line 41) | "A triangle test proves that every invariant metric on this space fails the joint fit under the scalar Laplacian wave law, however the two sets of eigenvectors are oriented." |
| 6 | S17, passage (d) | 290 | 9.2, `three-objects\02-object-geometry.html` line 345 | "Choose one complex scalar F and one complex one-form β. A scalar gives a value. A one-form gives a linear reading of a small displacement. Under a return we must transform both the coefficient and the direction that β reads. Take F unchanged on both returns. Take β unchanged on h₂ and multiplied by ζ⁻¹ on h₁. This is a twisted field, whose local descriptions differ by a specified phase." |
| 7 | S18 (the sentence itself) | 312 | 9.1 line 328 | "Flavour uses independent copies and their mixing. Inertia concerns the response of the whole. Gravitational and electric coupling require response laws. The model adds no coordinates for these four roles." |
| 8 | S19, row "Gravity K_G" | 318 | 9.2 line 321 | "A tidal response is a possible extra measurement. Free fall and the external source still require their own laws." |
| 9 | N18c | 327 | 9.1 line 328 | "response laws" |
| 10 | N18c | 327 | 9.1 line 328 | "Gravitational and electric coupling require response laws." |
| 11 | N18c | 327 | 9.2 line 321 | "Free fall and the external source still require their own laws" |
| 12 | S18 and S19, DIFFERENCE (1) | 329 | the register, line 30 (as in #3) | "gravitational coupling and charge coupling" |
| 13 | S18 and S19, DIFFERENCE (4) | 329 | 9.2 line 321 | "still require their own laws" |
| 14 | S18 and S19, DIFFERENCE (4) | 329 | 9.1 line 328 | "require response laws" |
| 15 | Section 11, item 3 | 409 | Article 4.1 line 282 (linked copy line 95) | "Assume a separable free wave law on flat M^3,1 times the internal space." |
| 16 | Section 11, item 3 | 409 | Article 4.1 line 282 (as #15) | "Assume a separable free wave law" |
| 17 | Section 11, item 10 | 423 | 9.1 line 328 | "response laws" |
| 18 | S27, DIFFERENCE (5) | 476 | 9.1 line 328 | "require response laws" |

Besides these, the file names the refused word itself, in quotation marks, to say that it marks a gap. These are not quotations of a sentence; each points to quotations above: line 57 (#1, #2), 69 (#4), 263 (#5), 267 (S13–S15's DIFFERENCE (3), pointing to #1, #2), 284 (S16's DIFFERENCE (3), pointing to #1, #2), 327 (twice, #10, #11), 329 (#13, #14), 409 (#16), 423 (#17), 476 (#18).

Of the three refused words, only the first occurs in a quotation (#6); the other two occur nowhere in version 0.3.

---

## Not read

`codex_check_v0.3/MESSAGE_check_math.md`, `MESSAGE_textbook.md` and `USAGE_check_math.json`; no textbook reply for version 0.3 is in the folder. As before, the site's §8.16, Article 2.6 and article 8.13 are unread, and the Lean of his article page was read only in the parts quoted.
