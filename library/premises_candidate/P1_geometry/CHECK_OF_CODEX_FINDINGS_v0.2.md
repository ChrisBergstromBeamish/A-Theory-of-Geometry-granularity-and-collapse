# Check of Codex's findings on the Geometry file, version 0.2

18 December 2026. Written by a Claude helper for the lead. Codex's reply: `codex_check_v0.2/REPLY_check_math.md` (run `geometry_v02_check_math`), read whole. The file checked is `GEOMETRY_MATH_UNDER_EACH_SENTENCE_v0.2.md` on disk; it is identical to version 0.1 with the 69 pairs of `PAIRS_v0.1_to_v0.2.json` applied (checked by program). Each finding was checked by the helper's own working: by hand, and by a small Python program where a matrix, an integer bound or a function could be computed. The corrections are the 35 pairs of `PAIRS_v0.2_to_v0.3.json`, each marked "(v0.3)"; the file itself is not changed.

**Tally.** 113 findings: 105 CONFIRMED, 8 PARTLY, 0 WRONG. Codex was right on every point of mathematics. The PARTLY verdicts are places where version 0.2 already said the thing in the item, and only a pointer or a sentence was missing.

**The results on H are unchanged.** |H| = 9 (H ≅ ℤ/3 × ℤ/3); every return other than the identity needs at least two of the three factors; none needs only one. Codex recomputed all nine elements and found N9c, N9d, N11c and the classification in N11d TRUE. The false clause in N11d is the added sentence about multiplying a lift by a loop, not the classification.

---

## 1. The items Codex found FALSE or with a gap

- **F1 · N3b, TRUE BUT THE PROOF HAS A GAP (the case d = 4).** CONFIRMED. For d = 4 the bijection b = κ (the coordinate map) leaves the coordinates a chart; the claim needs a chosen b, and b = σ∘κ with σ exchanging two points works (σ(U) for a small ball U around one point is not open, so κ is not continuous); for d ≠ 4 every b works, by invariance of dimension.
- **F2 · N11d, FALSE (the added loop sentence).** CONFIRMED. A loop L⁻¹ cancels a factor that already moves as L, and a loop based at J = iσ₂ gives the displacement (Δ⁻¹, ζI₃, 1) ∉ H; what is true, and now stated, is: a loop based at the identity keeps start, end and return, and makes a constant factor move.
- **F3 · N15a, FALSE (the opening "lengths").** CONFIRMED. B′(g⁻¹v, g⁻¹v) is a squared length (doubling v multiplies it by 4); the classification and the number 56 are untouched.
- **F4 · N18b, FALSE (the map on W ⊗ V).** CONFIRMED. w ↦ w† is conjugate-linear, so (iw) ⊗ v = w ⊗ (iv) would get −i·w†ρv and i·w†ρv; the map is now stated on V³ for a chosen basis, and on W̄ ⊗ V without one; the three copies and the 18 dimensions stand.
- **F5 · N26b, FALSE (a single spin direction).** CONFIRMED. Ad(h₁^a h₂^b) keeps x and multiplies w by ζ^{2a} (checked numerically for a = 0, 1, 2), so the diagonal direction (w = 0) is the same at all nine representatives and only directions with w ≠ 0 change (three forms, at 0, 4π/3 and 2π/3).

## 2. DIFFERENCE lines and other remarks in Codex's item blocks

- **D1 · N1b, the condition c ≠ 0.** PARTLY. N4b already states it; N1b now points there.
- **D2 · S2 (2), the qualification on "no three separate spaces".** PARTLY. Version 0.2 already said "formed from the three factors of G"; the reference to N9h(a), (b) and (c) is now explicit.
- **D3 · S2 (3), "for other n there are none".** CONFIRMED. True of the sector ρ_n on ℂ² ⊗ ℂ³ only; for every n, u^{−n}·U₁₁^k·S₁₁^j (k ≡ n, j ≡ −n mod 3) is unchanged by H (checked for n = −5 to 5), so functions with any winding exist.
- **D4 · S3/N3b, the case d = 4.** CONFIRMED. As F1.
- **D5 · S4/N4b, the extension to every c ≠ 0.** CONFIRMED. The DIFFERENCE line now says N4b says more.
- **D6 · S5/N5c, continuous naming against any naming.** PARTLY. N5c already stated both; the DIFFERENCE line now says "continuously".
- **D7 · S10, H not normal.** CONFIRMED. Added to S10's DIFFERENCE.
- **D8 · S11, the further results of N11b.** CONFIRMED. Uniqueness of the lift and independence of the representative now listed.
- **D9 · N11d's DIFFERENCE, the conditions on the loop.** CONFIRMED. As F2.
- **D10 · N11e, the values of F.** CONFIRMED. χ(h)F(g) needs F with values in ℂ or a complex vector space; now said.
- **D11 · S13 to S15, the electric normalization in S14.** CONFIRMED. Read literally for U(1), 2 tr(TT) = 1 gives T = 1/√2 and the term n²/(2R_E²), not the site's n²/R_E²; now a DIFFERENCE line.
- **D12 · N13b, lengths against distances.** CONFIRMED. π keeps lengths of vectors and curves; the distance on G/H is the least of the nine distances between a and bh (proof added).
- **D13 · S13 to S15, squared length in N15a.** CONFIRMED. As F3.
- **D14 · S13 to S15, a metric for a calculation against the Geometry's metric.** CONFIRMED. Now a DIFFERENCE line.
- **D15 · N15d, the assumptions behind the two radii.** PARTLY. N15d already names v = c and the hypothetical partner and says the values are rounded; no change.
- **D16 · N16b, uniqueness of the function on the quotient.** PARTLY. "The same as" already meant a bijection; one sentence added.
- **D17 · N16c and S16, the complete set of labels.** CONFIRMED. The labels are exactly (θ + 2πb/3 + 2πk, SΔ^a, ζ^{a+b}U); version 0.2 listed only one representative's.
- **D18 · S16 (2), too broad.** CONFIRMED. The zero map and the F of (d) are maps on E × G/H; restated.
- **D19 · S17, other statements without mathematics.** CONFIRMED. The eigenvalue statement of (c) is now proved (N17e: ρ_n(h₁) = Δ, eigenvalues ζ and ζ⁻¹; ρ_n(h₂) = I₂ for n = −3, 0); the orthonormal family, the measure and "locally we still differentiate" are listed as having no mathematics here.
- **D20 · S18 (2), the conjugate-linearity.** CONFIRMED. As F4.
- **D21 · S27 (3) and N27c, a change of basis against a transition.** CONFIRMED. N27c changes no wave; a map from one copy to another is not stated on file; now said.
- **D22 · N21c, "direction" means the one-parameter path.** CONFIRMED. Other closed curves can start in that direction; now said.
- **D23 · N21c, least periods.** CONFIRMED. A one-factor path closes in G/H only when it closes in G (no element of H other than e differs from the identity in one factor), so 4π, 4√3·π and 2π are the least periods; added.
- **D24 · S24, continuous paths against finite-step paths.** CONFIRMED. Added to S24's DIFFERENCE.
- **D25 · N24c, the definition is not in the file.** PARTLY. It is in the premise-2 file; a pointer to its items M3a and M3b is added.
- **D26 · S25, "has a metric".** CONFIRMED. The mathematics has a family of metrics and selects none (N15c); restated.
- **D27 · S26, the spin exception and the naming of the subspaces.** CONFIRMED. Both now in S26's DIFFERENCE.
- **D28 · N27a, the allocation is a premise, not arithmetic.** CONFIRMED. The "So" is replaced by a statement that it is part of the premise.
- **D29 · N27b, the sector is not fixed by the winding.** CONFIRMED. Codex's f = u^{−n}·S₁₁·conj(U₁₁)·|S₁₁|² is unchanged by H (checked) and gives cos³ t = (3·cos t + cos 3t)/4 on a spin rotation, outside the sector; the sector is now defined exactly.
- **D30 · N17c, the norm of a covector.** CONFIRMED. "The norm that the metric gives to covectors" added.
- **D31 · N15b, the rational check and the size of YᵀY.** CONFIRMED. The check is now described as one with rational test values; the exact value (961757576262 − 46·√5025314059104105)/36 and the bounds 26624907266 < YᵀY < 26624907267 are added, both checked by integer arithmetic.
- **D32 · Section 11 item 1, orientation.** CONFIRMED. The chart gives an orientation that no file chooses; added.
- **D33 · S18 and S19, three copies only in the sector computed.** CONFIRMED. Version 0.2 already says so (N27e and S27 (2)); no change.
- **D34 · N4a, "metres" needs a unit convention.** PARTLY. N4a says only "a length" and claims no unit; no change.

### Codex's internal check of section 11

- **X3 · Item 3, the product is a premise of this file.** CONFIRMED. Already said in version 0.2; no change.
- **X7 · Item 7, no wave-return domain chosen.** CONFIRMED. Already said; no change.

## 3. List A (hidden premises)

- **N3b, a suitable bijection for d = 4.** CONFIRMED. As F1.
- **N4b, c ≠ 0 for interchanging the labels.** CONFIRMED. Stated in N4b; no change.
- **N5b, manifolds of fixed dimension.** CONFIRMED. The usual convention; no change.
- **N5c, invariance of domain, compactness, cardinality.** CONFIRMED. Valid inputs; no change.
- **N6a, closed-subgroup theorem and spectral facts.** CONFIRMED. No change.
- **N9f, Hausdorff and second countable; shrinking to charts.** CONFIRMED. Covered by the cited theorem; no change.
- **N9g, spectral theorem and compactness.** CONFIRMED. No change.
- **N9h, smooth local choices.** CONFIRMED. Stated in N9h(c); no change.
- **N11b, path lifting.** CONFIRMED. Cited; no change.
- **N11d, conditions for the added loop.** CONFIRMED. As F2.
- **N11e, the values of F.** CONFIRMED. As D10.
- **N12, ordered product in G.** CONFIRMED. No change.
- **N13b, length is the square root.** CONFIRMED. No change.
- **N15a, "lengths" for squared lengths.** CONFIRMED. As F3.
- **N15a, matrices of inner products in a fixed basis.** CONFIRMED. As used; no change.
- **N15b, coefficients in N13a's normalized basis.** CONFIRMED. Now stated.
- **N15b, the constants come from the page.** CONFIRMED. Cited with lines; no change.
- **N16b, equality on every class.** CONFIRMED. No change.
- **N17b, conditions for every g.** CONFIRMED. No change.
- **N17c, the pullback reading.** CONFIRMED. Already marked as this file's reading; no change.
- **N17c, a metric norm for the one-form.** CONFIRMED. As D30.
- **N18b, conjugate-linear first argument.** CONFIRMED. As F4.
- **N18b, the span of ρ_n(G) is all matrices.** CONFIRMED. Proved in the file; no change.
- **N21c, one-parameter paths.** CONFIRMED. As D22.
- **N22, invariance of dimension and fundamental groups.** CONFIRMED. No change.
- **N23b, tori and G's factor coordinates.** CONFIRMED. Stated; no change.
- **N24b, product topology and lifting.** CONFIRMED. No change.
- **N25b, the differential of π is invertible.** CONFIRMED. Proved through N9f; no change.
- **N26b, the transverse part must be nonzero.** CONFIRMED. As F5.
- **N27c, the physical identification is conditional.** CONFIRMED. As D21.

## 4. List B (generality)

- **B1 · Results that hold in general (N4b, N5b, N5c, N6a, N9f, N11b, N11c, N11e, N12, N15a, N15b, N16b, N17c, N18b, N21c, N23b, N24b, N27c).** CONFIRMED. True as Codex says; no change.
- **B2 · N3b, a chosen bijection for d = 4.** CONFIRMED. As F1.
- **B2 · N5b, 13 and 16 come from the dimensions given.** CONFIRMED. No change.
- **B2 · N9 to N11, the classification belongs to this H.** CONFIRMED. No change; nothing claims more.
- **B2 · N11d, loop multiplication.** CONFIRMED. As F2.
- **B2 · N13 to N15, the 56 are the left-invariant metrics only.** CONFIRMED. Already in version 0.2; no change.
- **B2 · N15b, positive α and nonzero mixed entries.** CONFIRMED. Already stated; no change.
- **B2 · N17, a twisted function is a map on the quotient when χ = 1 or it is zero.** CONFIRMED. As D18.
- **B2 · N18b, multiplicities 3 and 0 for this representation.** CONFIRMED. As D3.
- **B2 · N21c, one-parameter motion.** CONFIRMED. As D22.
- **B2 · N23a, a basis of closed directions is not a torus.** CONFIRMED. Already in version 0.2; no change.
- **B2 · N24, continuous and finite-step paths differ.** CONFIRMED. As D24.
- **B2 · N26b, transverse directions vary, the diagonal is fixed.** CONFIRMED. As F5.
- **B2 · N27b, the winding does not fix the 18-dimensional space.** CONFIRMED. As D29.
- **B2 · N27c, passive change against a transition.** CONFIRMED. As D21.
- **B3 · Approximations.** CONFIRMED. All exact except N15d's two rounded external values, already marked so; the exact YᵀY added (D31).

## 5. List C (consistency)

- **C1.1 · N13a, N13b against N15a.** CONFIRMED. As F3.
- **C1.2 · N18b's map on W ⊗ V.** CONFIRMED. As F4.
- **C1.3 · N18b against N27c's conjugation.** CONFIRMED. As F4; both now use a basis or W̄.
- **C1.4 · N15a(ii) against N26b.** CONFIRMED. As F5.
- **C1.5 · N11d against its added sentence.** CONFIRMED. As F2.
- **C1.6 · S16 (2) against N17c.** CONFIRMED. As D18.
- **C2 · N9a, N13a, N16c, N23a, N24a: correct assertions inside DEFINITION items.** CONFIRMED. Each assertion is true and proved where it stands; no change.
- **C2 · N24c: definition by reference not in the file.** PARTLY. As D25.
- **C2 · N27b: a uniqueness claim inside a DEFINITION.** CONFIRMED. Its proof is N18b's; the sector is now defined exactly (D29).
- **C2 · N3b against N1c and section 11.** CONFIRMED. Consistent, as Codex says; no change.
- **C2 · N2a against N2b.** CONFIRMED. Consistent through the note on supersession; no change.
- **C2 · N15c against S25's DIFFERENCE.** CONFIRMED. As D26.
- **C2 · N18a, N27a: allocation premises.** CONFIRMED. N18a is labelled MODEL PREMISE; N27a's wording corrected (D28).
- **C3 · Seven apparent conflicts resolved (N9h(a), (b) and (c); N11d and N23b; N16a and N17c; N18a and N18b; N21c(i) to (iii); N26a and N9h; N27b and N27c).** CONFIRMED. No change.

## 6. Appendix D (open gaps)

- **N3b, d = 4.** CONFIRMED. Closed by the pair (F1).
- **N11d, loop conditions.** CONFIRMED. Closed (F2).
- **N15a, length and squared length.** CONFIRMED. Closed (F3).
- **N18b, the tensor product.** CONFIRMED. Closed (F4).
- **N26b, the fixed spin direction.** CONFIRMED. Closed (F5).
- **N15d, the radii.** CONFIRMED. Stays NOT FIXED; no change.
- **N17 and N27e, kind of wave and number of copies.** CONFIRMED. Stay NOT FIXED and NOT STATED ON FILE; no change.
- **N24c and N24d, what a path adds.** CONFIRMED. Stays with the premise-2 file and NOT STATED ON FILE; pointer added (D25).
- **N26c, the meaning of "carried by".** CONFIRMED. Stays NOT STATED ON FILE; no change.
- **N27c and N27d, the mixing matrix.** CONFIRMED. Stays NOT FIXED; no change.
- **N18c and N27f, the response of the whole.** CONFIRMED. Stays NOT STATED ON FILE; no change.

## 7. Codex's opening tables

- **Its table of premises, and its table of statements it marks UNTRACED.** CONFIRMED. They agree with the file's own labels and its marks of gaps; no change.

## Not read

`codex_check_v0.2/MESSAGE_check_math.md`, `MESSAGE_textbook.md` and `USAGE_check_math.json`; no textbook reply for version 0.2 is in the folder. The site's §8.16, Article 2.6 and article 8.13 remain unread, as before.
