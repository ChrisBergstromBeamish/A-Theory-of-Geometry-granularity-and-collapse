# Check of Codex's findings on the Geometry file, version 0.4

18 December 2026. Written by a Claude helper for the lead. Codex's reply: `codex_check_v0.4/REPLY_check_math.md`, read whole (2931 lines). The file checked is `GEOMETRY_MATH_UNDER_EACH_SENTENCE_v0.4.md` on disk; it is identical to version 0.3 with the 45 pairs of `PAIRS_v0.3_to_v0.4.json` applied (checked by program). Each finding was checked by the helper's own working, by hand and, where a matrix or a number could be computed, by a small Python program. The corrections are the 26 pairs of `PAIRS_v0.4_to_v0.5.json`, each marked "(v0.5)"; they are not applied here. No item's name changes.

**Tally.** 150 findings: 143 CONFIRMED, 7 PARTLY, 0 WRONG. Of the confirmed findings, 45 led to a correction and 98 need none (they agree with what version 0.4 already says, or they only report that Codex could not see a source); none of the partly confirmed needed a correction.

**Does anything change a result the document states?** One result was false and is corrected: N13a′ said that 2 tr(T²) = 1 gives T = 1/√2; it gives T = ±1/√2, and the two eigenvalues it computes, n²/R_E² and n²/(2R_E²), stand for either sign. Three DIFFERENCE lines claimed more than their mathematics, and are corrected: under S11, "only if" (now "when"); under S17, that one set of values cannot carry a one-form (it can, with a condition at each point); under S24, that continuous and finite-step paths "cannot be the same" (true only of nonconstant paths). Every other result stands, among them all results on H (order 9; every return other than the identity needs at least two of the three factors; none needs one). Five results are made stronger or completed: N13b(iv) (a curve of least length exists, by Hopf and Rinow), N9h(b) (an equivariant one-to-one map into the product would be onto anyway), N17c (a map twisted by two different characters is zero), N26b (a fixed tangent vector turns the inverse way), N27c(iii) (for unitary M the coefficient list changes by Mᵀ).

---

## 1. The findings in Codex's tally

- **F1 · N13a′, FALSE: "2 tr(T²) = 1 gives T = 1/√2".** CONFIRMED. 2T² = 1 holds for T = 1/√2 and T = −1/√2; the normalization fixes the size and leaves the sign; for either sign the squared length is 2R_E²dθ² and the value n²/(2R_E²), as now stated and proved.
- **G1 · N13b(iv), TRUE BUT THE PROOF HAS A GAP: a least-length curve.** CONFIRMED. G/H and G are compact and connected (N9g), hence complete Riemannian manifolds, and by Hopf and Rinow any two points are joined by a curve whose length is their distance; the step is added.
- **R1 · N21c(ii), the version 0.4 repair is valid.** CONFIRMED. No change.

## 2. Codex's preliminary audit and section 0

- **P1 · The tallies of the earlier versions add up.** CONFIRMED. No change.
- **P2 · 75 items: 17 DEFINITION, 42 MATHEMATICS, 6 MODEL PREMISE, 4 NOT FIXED, 6 NOT STATED ON FILE.** CONFIRMED. No change.
- **P3 · G/H is used before N9b.** CONFIRMED. Section 0 points to N9b since version 0.4; no change.
- **P4 · Paths in E rest on the chart premise.** CONFIRMED. Stated; no change.
- **P5 · s names both the fourth coordinate and the arclength of N13a′.** CONFIRMED. N13a′ now writes the Laplacian in θ and uses no s.
- **P6 · 𝔤's factors are written in two orders.** CONFIRMED. The canonical reordering; no change.
- **P7 · Sixteen dimensions do not fix H, a product, a metric, a wave or a copy basis.** CONFIRMED. S3's DIFFERENCE says so; no change.

## 3. Item-by-item findings and DIFFERENCE lines

- **S1-a · Carrying a topology to a set is a choice.** CONFIRMED. N1c and N3b say so; no change.
- **S1-b · The sign of the time term does not fix an orientation.** CONFIRMED. Not claimed; no change.
- **S2-1 · The three copies need the stated representation.** CONFIRMED. DIFFERENCE (3) says "for the scalar waves of N18b"; no change.
- **S2-2 · Factor names give no measured numbers.** CONFIRMED. Not claimed; no change.
- **S2-3 · Reading numbers from the wave needs representation data.** CONFIRMED. DIFFERENCE (5) says so; no change.
- **S2-4 · No factor-by-factor quotient, yet the tangent directions split by factor.** CONFIRMED. Added to DIFFERENCE (2) with N26b.
- **S2-5 · A family of metrics selects none.** CONFIRMED. DIFFERENCE (4) says so; no change.
- **S3 · A chart gives the dimension; a dimension gives no chart.** PARTLY. N3b already says that without the chart premise E has no dimension; no change.
- **N4a · Units of t and c not derived.** CONFIRMED. Attributed to the site; no change.
- **S4 · Two coordinate orders do not choose an orientation.** PARTLY. The line already says "each taken as positive", and section 11 item 1 that no file chooses one; no change.
- **S5 · A function on E × G/H has two arguments in one presentation and sixteen dimensions.** CONFIRMED. DIFFERENCE (1) already gives four numbers and one point; no change.
- **N6a · The map is real-linear, not complex-linear.** CONFIRMED. Corrected.
- **S7 · Isomorphic spaces over each event against one global identification.** CONFIRMED. DIFFERENCE (2) takes the product as a premise; no change.
- **N9h(b) · An equivariant map into the product is onto anyway.** CONFIRMED. Its image is an orbit and the action on the product is transitive; added.
- **S9 · Omitted further results (N9d isomorphism, free action against normal subgroup, N9h(b), the covering).** CONFIRMED. Added.
- **S10 · The covering and N9h are further results.** CONFIRMED. Listed under S9, whose mathematics S10 shares; no change.
- **N11e · Negative repetitions are not defined.** CONFIRMED. "m = 0, 1, 2, …" added.
- **S11-1 · "Only if" is not proved.** CONFIRMED. Now "when".
- **S11-2 · Return e gives no period and no equal intermediate points.** PARTLY. The line claims neither; no change.
- **S12 · "None" is right.** CONFIRMED. No change.
- **N13a · S14's uniform normalization is not used for U(1).** CONFIRMED. Already DIFFERENCE (4); no change.
- **N13a′-W1 · e^{inθ} needs n a whole number.** CONFIRMED. Added.
- **N13a′-W2 · Arclength on a circle is local or lifted.** CONFIRMED. The Laplacian is now written in θ, taken on the line or near a point.
- **S13–15-1 · DIFFERENCE (4) gives one sign.** CONFIRMED. Now ±1/√2, either sign giving n²/(2R_E²).
- **S13–15-2 · Arclength and whole n.** CONFIRMED. As N13a′-W1, W2.
- **S13–15-3 · A positive matrix has inequalities on its entries.** CONFIRMED. N15a speaks of inner products, which carry them; no change.
- **S13–15-4 · Infimum against attained length.** CONFIRMED. As G1.
- **S13–15-5 · The fit claim is not supported here.** CONFIRMED. N15c quotes it as the site's; no change.
- **N16a · An empty V gives no map.** CONFIRMED. Trivial; no change.
- **S16 · The zero map satisfies every twist; nonzero maps with two characters cannot.** CONFIRMED. Added to N17c (a map twisted by χ and by χ′ ≠ χ is zero).
- **S17-1 · A return condition asks no continuity.** CONFIRMED. DIFFERENCE (4) already says so; no change.
- **S17-2 · One set of values (the cotangent bundle) with a condition at each point can carry a one-form.** CONFIRMED. Corrected.
- **S18–19 · Four further points (bases, three copies not universal, m = E_rest/C², passive change).** CONFIRMED. All already in the file; no change.
- **S20 · The product goes beyond S20.** CONFIRMED. No change.
- **N21b · Constancy alone gives the endpoints.** CONFIRMED. The item already says compactness is not used; no change.
- **S21-1 · Compactness alone does not close a one-parameter path.** CONFIRMED. Added.
- **S21-2 · A closed curve with a given direction may run back along its route.** CONFIRMED. Added.
- **S23-1 · One-factor closed paths with return e exist.** CONFIRMED. Added (N11d).
- **S23-2 · The rides as independent circles is a reading.** CONFIRMED. "As N23a reads it" added.
- **S23-3 · The Lean claim is conditional on the quoted code.** CONFIRMED. No change.
- **N24a · "It may go up, go down, rest or turn" is a consequence.** CONFIRMED. Reworded (C4.5).
- **N24c · Not self-contained.** PARTLY. Its substance is in the premise-2 file; no change.
- **S24-1 · "Cannot be the same paths" is too broad.** CONFIRMED. Now: no nonconstant continuous path lies in a finite set.
- **S24-2 · Samples of a continuous path.** CONFIRMED. A sentence added: this file defines no such reading.
- **S25 · No twelve named directions the same at every representative.** CONFIRMED. Added.
- **N26b · A fixed tangent vector turns the inverse way.** CONFIRMED. Checked numerically (ζ^{−2a} for a = 0, 1, 2); added.
- **S26 · The same distinction.** CONFIRMED. Added.
- **N27c · Overlap matrix against coefficient matrix.** CONFIRMED. For unitary M, (conj(M))⁻¹ = Mᵀ (checked); added to (iii).
- **S27-1 · A winding does not select the sector.** CONFIRMED. Pointer to N27b′(ii) added.
- **S27-2 · Three is derived; flavour is the site's.** CONFIRMED. Already in N18b; no change.
- **S27-3 · The transpose.** CONFIRMED. Added.
- **S27-4 · The number of one-form copies lacks a derivation here.** CONFIRMED. N27e already says "The site finds three"; no change.
- **S27-5 · The replies do not print the wording.** CONFIRMED. Section 12's opening says so; no change.

## 4. Section 11

- **11.1 · Orientation.** CONFIRMED. No change.
- **11.2 · Restricted metric.** CONFIRMED. No change.
- **11.3 · Φ(X, ξ) alone does not establish a product.** PARTLY. The item names it as one place where the product is read, with two others; no change.
- **11.4 · Same set, metric open.** CONFIRMED. No change.
- **11.5 · Separate questions.** CONFIRMED. No change.
- **11.6 · W is not an attribute space.** CONFIRMED. No change.
- **11.7 · Returns of paths against return conditions on a wave.** CONFIRMED. No change.
- **11.8 · No metric on E × G/H.** CONFIRMED. No change.
- **11.9 · No definition of "encoded".** CONFIRMED. No change.
- **11.10 · No response mathematics.** CONFIRMED. No change.
- **11.11 · No finite set and step table.** CONFIRMED. No change.
- **11-L · Four NOT FIXED items in all.** CONFIRMED. No change.

## 5. List A (hidden premises and dependencies)

- **N3b.** CONFIRMED. Explicit; no change.
- **N4b.** CONFIRMED. Explicit; no change.
- **N5b.** CONFIRMED. Usual convention; no change.
- **N5c.** CONFIRMED. Supplied by N9f, N9g; no change.
- **N6a, real linearity.** CONFIRMED. Corrected.
- **N9d.** CONFIRMED. From N9c; no change.
- **N9f.** CONFIRMED. No change.
- **N9h(c).** CONFIRMED. No change.
- **N11b.** CONFIRMED. No change.
- **N11e, whole repetitions.** CONFIRMED. Added.
- **N13a′, whole n.** CONFIRMED. Added.
- **N13a′, the positive sign.** CONFIRMED. Corrected (F1).
- **N13b, class of curves.** CONFIRMED. Standard; no change.
- **N13b(iv), existence.** CONFIRMED. Added (G1).
- **N15a.** CONFIRMED. No change.
- **N15b.** CONFIRMED. No change.
- **N17b.** CONFIRMED. No change.
- **N17c.** CONFIRMED. No change.
- **N17e.** CONFIRMED. No change.
- **N18b.** CONFIRMED. No change.
- **N21c.** CONFIRMED. No change.
- **N22.** CONFIRMED. No change.
- **N23a′.** CONFIRMED. No change.
- **N24b.** CONFIRMED. No change.
- **N25b to N26b.** CONFIRMED. No change.
- **N27b′.** CONFIRMED. No change.
- **N27c.** CONFIRMED. No change.
- **External 1 · Register, ledger and the files of the decisions.** CONFIRMED. Cited with lines; no change.
- **External 2 · Earlier checks.** CONFIRMED. No change.
- **External 3 · Lean beyond the excerpts.** CONFIRMED. No change.
- **External 4 · The site's eigenvalue and fit calculations.** CONFIRMED. No change.
- **External 5 · The two rounded lengths.** CONFIRMED. NOT FIXED in N15d; no change.
- **External 6 · The three one-form copies.** CONFIRMED. N27e; no change.
- **External 7 · The finite-step definitions.** CONFIRMED. N24c, N24d; no change.
- **External 8 · The trip domain.** CONFIRMED. Section 11 item 7; no change.
- **External 9 · The provenance of the approved wording.** CONFIRMED. Section 12's opening; no change.
- **External 10 · Earlier numerical runs.** CONFIRMED. Marked as notes; no change.

## 6. List B (generality and approximation)

- **B1 · Twenty results general in their setting.** CONFIRMED. No change.
- **B2-N1a.** CONFIRMED. No change.
- **B2-N2b, N3a, N7.** CONFIRMED. No change.
- **B2-N5c.** CONFIRMED. No change.
- **B2-N11c to N11d.** CONFIRMED. No change.
- **B2-N11e.** CONFIRMED. As S11-1.
- **B2-N13a.** CONFIRMED. No change.
- **B2-N13a′.** CONFIRMED. As F1.
- **B2-N15a.** CONFIRMED. No change.
- **B2-N15b.** CONFIRMED. No change.
- **B2-N17c.** CONFIRMED. No change.
- **B2-N17e.** CONFIRMED. No change.
- **B2-N18b.** CONFIRMED. No change.
- **B2-N21b.** CONFIRMED. No change.
- **B2-N21c.** CONFIRMED. No change.
- **B2-N22.** CONFIRMED. No change.
- **B2-N23a.** CONFIRMED. No change.
- **B2-N24a to N24b.** CONFIRMED. No change.
- **B2-N26b.** CONFIRMED. No change.
- **B2-N27b′.** CONFIRMED. No change.
- **B2-N27c.** CONFIRMED. No change.
- **B2-N27e.** CONFIRMED. No change.
- **B3 · All exact; N15d rounded and marked.** CONFIRMED. No change.

## 7. List C (consistency and labels)

- **C1 · N13a′ and S13–S15 (4), the sign.** CONFIRMED. As F1, S13–15-1.
- **C2-a · N13b(iv), attainment.** CONFIRMED. As G1.
- **C2-b · N21c(ii), gap closed.** CONFIRMED. No change.
- **C3 · Eighteen pairs of items found consistent.** CONFIRMED. No change.
- **C4.1 · N1b and N4a now assert nothing.** CONFIRMED. No change.
- **C4.2 · The six primed items; N13a′ still had the sign.** CONFIRMED. As F1.
- **C4.3 · N13a's "Every Y is …" is a consequence.** CONFIRMED. Reworded as "Write Y as …", with the claim pointed to N13a′(i).
- **C4.4 · N16a's sentence on twisted waves is a consequence.** CONFIRMED. Reworded as a pointer to N17c.
- **C4.5 · N24a's "up, down, rest or turn" is a consequence.** CONFIRMED. Reworded.
- **C4.6 · N24c is not self-contained.** PARTLY. As N24c in section 3; no change.
- **C4.7 · N27a.** CONFIRMED. No change.
- **C4.8 · Section 11 speaks of the source files.** PARTLY. Each entry already names that scope where it is needed (items 1 and 3); no change.
- **C5.1 · S11's necessity claim.** CONFIRMED. As S11-1.
- **C5.2 · S17's one set of values.** CONFIRMED. As S17-2.
- **C5.3 · S24's "cannot be the same".** CONFIRMED. As S24-1.

---

## Quotations in version 0.5 that hold a refused word or phrase

The pairs of version 0.5 add no such quotation and remove none. This is the full, current list for version 0.5, with line numbers of version 0.5 (version 0.4 with `PAIRS_v0.4_to_v0.5.json` applied, computed by program). It holds every place where the file quotes a source holding one of the three refused words, one of the two refused attribute phrases, or the refused word for a fixed principle (singular or plural). Site pages are in `SITES\yang-mass-gap\docs\`, with the HTML line. 18 quotations.

| # | Item | Line (v0.5) | Source | Quoted text |
|---|---|---:|---|---|
| 1 | S1, DIFFERENCE | 61 | bridge index, `yang-mills-bridge\index.html` line 275 (whole sentence: "Take the electrically neutral waves of our free wave law on the fixed symmetric internal geometry.") | "our free wave law" |
| 2 | S1, DIFFERENCE | 61 | Article 4.1, `particle-reconstruction\Particle-Reconstruction.html` line 282 (linked copy line 95) | "a separable free wave law" |
| 3 | S2 (the sentence itself) | 63 | the register, `PRINCIPLES_DRAFT_v0.7_candidate.md` line 30, row A2 | "What: the internal spaces. Each attribute is encoded in its own internal space: electric charge, colour, flavour, spin, inertia, gravitational coupling and charge coupling." |
| 4 | S2, DIFFERENCE (3) | 73 | 9.1, `three-objects\01-objects-framework.html` line 328 | "response laws" |
| 5 | N15c | 273 | Article 4.1, line 227 (linked copy line 41) | "A triangle test proves that every invariant metric on this space fails the joint fit under the scalar Laplacian wave law, however the two sets of eigenvectors are oriented." |
| 6 | S17, passage (d) | 303 | 9.2, `three-objects\02-object-geometry.html` line 345 | "Choose one complex scalar F and one complex one-form β. A scalar gives a value. A one-form gives a linear reading of a small displacement. Under a return we must transform both the coefficient and the direction that β reads. Take F unchanged on both returns. Take β unchanged on h₂ and multiplied by ζ⁻¹ on h₁. This is a twisted field, whose local descriptions differ by a specified phase." |
| 7 | S18 (the sentence itself) | 325 | 9.1 line 328 | "Flavour uses independent copies and their mixing. Inertia concerns the response of the whole. Gravitational and electric coupling require response laws. The model adds no coordinates for these four roles." |
| 8 | S19, row "Gravity K_G" | 331 | 9.2 line 321 | "A tidal response is a possible extra measurement. Free fall and the external source still require their own laws." |
| 9 | N18c | 340 | 9.1 line 328 | "response laws" |
| 10 | N18c | 340 | 9.1 line 328 | "Gravitational and electric coupling require response laws." |
| 11 | N18c | 340 | 9.2 line 321 | "Free fall and the external source still require their own laws" |
| 12 | S18 and S19, DIFFERENCE (1) | 342 | the register, line 30 (as in #3) | "gravitational coupling and charge coupling" |
| 13 | S18 and S19, DIFFERENCE (4) | 342 | 9.2 line 321 | "still require their own laws" |
| 14 | S18 and S19, DIFFERENCE (4) | 342 | 9.1 line 328 | "require response laws" |
| 15 | Section 11, item 3 | 428 | Article 4.1 line 282 (linked copy line 95) | "Assume a separable free wave law on flat M^3,1 times the internal space." |
| 16 | Section 11, item 3 | 428 | Article 4.1 line 282 (as #15) | "Assume a separable free wave law" |
| 17 | Section 11, item 10 | 442 | 9.1 line 328 | "response laws" |
| 18 | S27, DIFFERENCE (5) | 498 | 9.1 line 328 | "require response laws" |

Besides these, the file names the refused word itself, in quotation marks, to say that it marks a gap. These are not quotations of a sentence; each points to quotations above: line 61 (#1, #2), 73 (#4), 273 (#5), 277 (S13–S15's DIFFERENCE (3), pointing to #1, #2), 297 (S16's DIFFERENCE (3), pointing to #1, #2), 340 (twice, #10, #11), 342 (#13, #14), 428 (#16), 442 (#17), 498 (#18).

Of the three refused words, only the first occurs in a quotation (#6); the other two occur nowhere in version 0.5. No refused word occurs in the file's own sentences (checked by program over version 0.5).

---

## Not read

`codex_check_v0.4/MESSAGE_check_math.md`, `MESSAGE_textbook.md` and `USAGE_check_math.json`; no textbook reply for version 0.4 is in the folder. As before, the site's §8.16, Article 2.6 and article 8.13 are unread, and the Lean of his article page was read only in the parts quoted.
