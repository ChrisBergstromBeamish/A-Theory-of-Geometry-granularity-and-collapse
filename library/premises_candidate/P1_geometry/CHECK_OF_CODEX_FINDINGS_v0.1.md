# Check of Codex's findings on the Geometry draft, version 0.1

18 December 2026. Written by a Claude helper for the lead. Each finding was checked by the helper's own working: by hand, and where a number or a matrix could be computed, by a small Python program (exact rational arithmetic where double precision fails). The corrections are the pairs in `PAIRS_v0.1_to_v0.2.json` (69 pairs, each marked "(v0.2)"); the draft itself is not changed.

Read: `codex_check_v0.1/REPLY_check_math.md` whole; `codex_check_v0.1/REPLY_textbook.md`, its three DISAGREES blocks (N9h, N11c, N21c), its part A and its part C. The draft read is the one on disk, with the lead's three changes of 18 December (lines 67, 312, 406).

**Tally.** 125 findings: 114 CONFIRMED, 11 PARTLY, 0 WRONG. Codex was right on every point of mathematics it made. The PARTLY verdicts are places where the draft already said the thing, or where the site page (which Codex did not have) settles it.

**The results on the group H survive unchanged.** |H| = 9, H ≅ ℤ/3 × ℤ/3; every return other than e needs at least two of the three factors; none needs only one; two returns need exactly each pair of factors and two need all three. Codex found these TRUE (N9c, N9d, N11d) and recomputed the table. What changes around them: (1) N9h's closing sentence was false: as a bare manifold G/H is diffeomorphic to (SU(2)/⟨Δ⟩) × SU(3) × U(1), Δ = diag(ζ, ζ⁻¹), by a map that mixes the factors; what stays true is that H is not a product of subgroups of the factors, that the quotient is not formed factor by factor, and (new, proved in the pairs) that no one-to-one map commuting with left multiplication by G carries G/H onto a product of quotients of the three factors. (2) "Needs" is a lower bound: a particular lift can move in more factors (N11d, N24b). (3) N11c's proof had a false step (the electric factor's determinant), the result stands.

---

## 1. Findings of `REPLY_check_math.md`, one line each

### Codex's audit of the setting (section 0 of its reply)

- **Z1 · The set E has no stated structure.** CONFIRMED. N1c and section 11 leave topology and smooth structure unstated, yet N3b, N5b, N21b and N24a use them; the pairs name the structure used ("the chart premise").
- **Z2 · (t, x) and (x, y, z, s) are different orders.** CONFIRMED. They differ by a permutation and by s = ct; one sentence added to section 0.
- **Z3 · H is not normal in G.** CONFIRMED. With k = (iσ₂, I₃, 1), k·h₁·k⁻¹ = (Δ⁻¹, ζI₃, 1), which is not in H (checked by hand and numerically); added to N9i.
- **Z4 · "whole numbers" must include negatives.** CONFIRMED. ζ^k = 1 ⟺ 3 | k holds for every integer; the wording now says so in section 0 and N9c.
- **Z5 · Paths are on [0, 1], N21c uses other intervals.** CONFIRMED. N21c(i) now scales each path by its period T_k.
- **Z6 · The letters c and π each have two meanings.** CONFIRMED. No calculation is affected; section 0 now says which is which.

### Items called FALSE

- **F1 · N3b.** CONFIRMED. Four coordinate functions on a bare set do not fix a dimension (a bijection ℝ⁴ → ℝ^d carries any d ≥ 1 over); the item now states the chart premise it needs, under which 4 + 12 = 16 is exact.
- **F2 · N5b.** CONFIRMED. Same missing premise for E, and "the charts of A × B are products of charts" overstates: products of charts form an atlas, but (x, y) ↦ (x + y, y) is a chart of ℝ × ℝ that is not a product.
- **F3 · N9h.** CONFIRMED. Codex's map f(π(S, U, u)) = (S⟨Δ⟩, U·Λ(S)⁻¹·Θ(u), u³), Λ(S) = diag(S, 1)·diag(1, S⁻¹), Θ(u) = diag(u⁻¹, u⁻¹, u²), is well defined on G/H and has the inverse stated (checked by hand and on 20 random points); so the closing sentence was false, and the pairs replace it with the three statements that hold.
- **F4 · N15b.** PARTLY. The draft did omit α > 0, but Article 4.1 line 287 / 100 fixes α = 12/73, so with the page's numbers the item is true; the pairs add α, p, q and print the positive-definiteness and inverse proofs.
- **F5 · N17c.** CONFIRMED. The zero map is both twisted and unchanged, F in passage (d) is unchanged and so is a function on G/H, and β is a one-form that the scalar proof does not cover; the pairs restate the item and add a proved statement for β under an explicit reading of "multiplied by ζ⁻¹ on h₁".
- **F6 · N21c.** CONFIRMED. On [0, 1] the printed paths do not close (exp(Y_k) ∉ H for all twelve); they close at t·T_k with T_k = 4π, 4√3·π, 2π, now written so.
- **F7 · N23b.** CONFIRMED. A constant loop is closed and moves in no ride; "nonconstant" added.
- **F8 · N24b.** CONFIRMED. A return fixes the factors every lift must move in, not all the factors a given lift moves in (an electric loop e^{2πit} can be inserted without changing the return).

### Items called TRUE BUT THE PROOF HAS A GAP

- **G1 · N11c.** CONFIRMED. The electric factor e^{2πi·r_U·t/3} has size 1 but determinant ζ^{r_U·t}, not 1; membership in U(1) needs only the size, and the proof now says so.
- **G2 · N18b.** CONFIRMED. dim W = 3 was proved, but not that the three give three independent copies of functions; the pairs add the proof (the span of ρ_n(G) is all 6 × 6 matrices, so W ⊗ V → functions is one to one, 18 dimensions), checked numerically (rank 18).

### DIFFERENCE lines called wrong or incomplete

- **D1 · S2, N2a names spaces but no encoding.** PARTLY. S2's DIFFERENCE (5) already said "encoded" has no definition; a sentence on N2a was added.
- **D2 · S2 (2), "no three separate internal spaces".** CONFIRMED. True only for spaces formed from the factors of G, false for G/H as a bare manifold (F3); restated.
- **D3 · S2 (3), copies only in one sector.** CONFIRMED. W has dimension 3 only for ρ_n with n ≡ 2 (mod 3); for other n it is 0 (checked for n = −4 to 5).
- **D4 · S2 (4), "one metric".** CONFIRMED. The premise chooses no metric (N15c); now "metrics", with the pointer to N15c.
- **D5 · S2 (5), the reading of charge, spin and colour rests on the wave.** CONFIRMED. N2b alone does not give it; now said.
- **D6 · S3, the option's words do not fix H.** CONFIRMED. The option names dimensions 1, 3, 8; H and G/H come from the site's pages it names.
- **D7 · S3/N3b, missing structure on E.** CONFIRMED. As F1.
- **D8 · S4/N4b, more general scale.** CONFIRMED. The map is a bijection for every real c ≠ 0, not only c > 0; stated.
- **D9 · S5, premise and atlas.** CONFIRMED. As F1 and F2.
- **D10 · N5c, labels versus charts; stronger result.** CONFIRMED. By invariance of domain no continuous one-to-one map from G/H into ℝ¹² exists at all, while a discontinuous labelling by twelve numbers does; both added.
- **D11 · S7, the "profile" and the product.** PARTLY. The profile is indeed absent from N7 (now said), but N7 takes the product as a premise and never claims to prove it from fibres.
- **D12 · S9, "No other difference".** CONFIRMED. The mathematics says more (path-connected, transitive action, H not normal, product as a bare manifold); now said.
- **D13 · S10, "No difference".** CONFIRMED. Path-connected, not only connected; transitive action.
- **D14 · S11 (1), "checking the generators".** CONFIRMED. N11e gave only the product of returns; the pairs add and prove what the generators do settle (a test F(gh) = χ(h)F(g) holding for h₁ and h₂ holds for all of H).
- **D15 · N11c, the DIFFERENCE misses the determinant slip.** CONFIRMED. The slip was in the proof, corrected there (G1).
- **D16 · N11d, required versus actual factors.** PARTLY. The draft's statements were already lower bounds ("at least two", "every trip ... moves in"); the explicit sentence that a lift can move in more factors was missing and N24b needs it, so it was added.
- **D17 · N13a, the electric generator's normalization.** CONFIRMED. 2 tr(TT) = 1 applied to the 1 × 1 generator would give a different length; the draft's i with θ in radians matches the site (Article 4.1 line 279 / 92; Article 4.3's n²/R_E²), now said.
- **D18 · N13b, signed angles.** PARTLY. "0 ≤ t ≤ θ" already implied θ ≥ 0; R·|θ| for a signed angle added.
- **D19 · N15a, which group "invariant" refers to.** CONFIRMED. The 56 are the metrics kept by left multiplication by G; other metrics exist; now said, with the site's "Extend it by left translation".
- **D20 · N15b, α > 0 omitted.** PARTLY. As F4.
- **D21 · S16, twisted kinds need more than a map on E × G/H.** CONFIRMED. They are maps on E × G with a twist; now said.
- **D22 · N16c, nine representatives versus infinitely many labels.** CONFIRMED. With θ real, each point has labels (θ + 2πk, S, U) for every integer k; ξ's two uses separated.
- **D23 · N17a, the one-form of (d) is another kind.** CONFIRMED. N17a defines twisted functions only; the one-form is now treated in N17c.
- **D24 · S17 (1), the twisted waves of (c) and (d).** CONFIRMED. As F5.
- **D25 · S18 (2), no coordinates is not no space at all.** CONFIRMED. Flavour has the coefficient space W; now said.
- **D26 · S18 (3), basis change equated with the site's mixing.** CONFIRMED. A basis change of W exists in the mathematics; which bases and matrix the site means is not stated; restated.
- **D27 · S19, its other statements left out.** CONFIRMED. Binding, oscillator, tidal response, free fall, current, calibration and polarizing have no mathematics here; now listed, with the quoted "laws" marked as gaps.
- **D28 · S20, W only in one sector; the historical clause.** CONFIRMED. Both now said.
- **D29 · N21b, compactness and the constant event are independent.** CONFIRMED. The second statement uses no compactness and says nothing of closing; now said.
- **D30 · S21 (1), the period and the number of closed directions.** CONFIRMED. Twelve is the size of a basis; Ad(k)Y gives infinitely many closed directions (Ad(exp(s·iσ₁/2))(iσ₃/2) = cos(s)·iσ₃/2 + sin(s)·iσ₂/2, checked).
- **D31 · S22, "None".** CONFIRMED. N22 proves more than the sentence says.
- **D32 · N23a, "Ride n" and the torus reading.** CONFIRMED. Ride 3 has dimension 8; and independent closed directions do not make a torus (SU(3) has a basis of eight); both now said.
- **D33 · S23, three points missed.** CONFIRMED. Torus reading, constant loop, and the product diffeomorphism; all three now in the text.
- **D34 · S24 (2) and (3).** CONFIRMED. (2) was too strong by F3; (3) now says that no sum or measure over the paths is written.

### Codex's cross-check of section 11

- **X2 · Item 2, conditions for one time direction.** PARTLY. "Positive definite h" was already quoted; the object file's "wherever f > 0" (C·f ≠ 0) added.
- **X3 · Item 3 against N2b, N3a, N7.** CONFIRMED. The item meant the source files; now said, and that this file takes the product as a MODEL PREMISE.
- **X5 · Item 5 mixes three questions.** CONFIRMED. Angle between directions, metric on a product, distance between separate spaces: now kept apart.
- **X7 · Item 7, necessary versus actual movement and the trip domain.** CONFIRMED. Covered by the N11d and N24b corrections; the trip domain stays NOT FIXED in the standing-wave file.

### List A (hidden premises)

- **A1 · N3b, conventional structure on E.** CONFIRMED. Now the stated chart premise.
- **A2 · N5b, the same for E.** CONFIRMED. As A1.
- **A3 · N5b, every chart a product chart.** CONFIRMED. Corrected to "the products of charts form an atlas".
- **A4 · N5c, "coordinates" means a chart.** CONFIRMED. Now said, with the discontinuous labelling.
- **A5 · N9h, the false implication.** CONFIRMED. As F3.
- **A6 · N11c, determinant 1 in U(1).** CONFIRMED. As G1.
- **A7 · N11e, the property checked must be kept under products.** CONFIRMED. Now stated and proved for twisted return tests.
- **A8 · N12, zero legs.** CONFIRMED. For m = 0 the product is e and h = e; added.
- **A9 · N13b, θ ≥ 0.** CONFIRMED. Added.
- **A10 · N15b, α > 0.** PARTLY. The page gives α = 12/73; the premise is on file, now cited.
- **A11 · N15b, the page's m, D and generator column.** CONFIRMED. Now cited with lines 287, 288, 290 to 292 (linked copy 100, 101, 103 to 105).
- **A12 · N17c, F nonzero.** CONFIRMED. Added.
- **A13 · N17c, a one-form is not a scalar.** CONFIRMED. Separate statement and proof added.
- **A14 · N18b, independent coefficients give independent copies.** CONFIRMED. As G2.
- **A15 · N18b, the copies are the flavours.** CONFIRMED. That is the site's statement, not mathematics; now said.
- **A16 · N21b, a topology on the product.** CONFIRMED. The chart premise supplies it; section 0 says so.
- **A17 · N21c, periods outside [0, 1].** CONFIRMED. As F6.
- **A18 · N23b, a closed loop is nonconstant.** CONFIRMED. As F7.
- **A19 · N24b, a topology on E.** CONFIRMED. The covering holds for any topology on E; continuity uses the chart premise.
- **A20 · N24b, necessary factors taken as all factors.** CONFIRMED. As F8.

### List B (generality)

- **B1 · Results that hold more generally (N4b, N5b, N5c, N6a, N9e, N9f, N11b, N11e, N12, N15a, N16b, N17c, N24b).** CONFIRMED. All true as Codex states; the general form is added where the draft stated a narrower one (N4b, c ≠ 0; N16b, any set and any quotient).
- **B2 · N3b, N5b: four functions on a set do not force dimension four.** CONFIRMED. As F1.
- **B2 · N5c, N16c: other labels; nine representatives versus real-angle labels.** CONFIRMED. As D10, D22.
- **B2 · N9h: a joint identification does not exclude a product diffeomorphism.** CONFIRMED. As F3.
- **B2 · N11c to N11d: required movement is a lower bound.** CONFIRMED. As D16, F8.
- **B2 · N11e: generators settle only properties kept under products.** CONFIRMED. As A7.
- **B2 · N13b: length is proportional to |θ|.** CONFIRMED. As D18.
- **B2 · N15a: the 56 classify left-invariant metrics only.** CONFIRMED. As D19.
- **B2 · N15b: the matrix is in the family only when positive definite.** PARTLY. True in general; the page's α = 12/73 puts it there.
- **B2 · N17c: the scalar proof does not cover one-forms.** CONFIRMED. As A13.
- **B2 · N18b: other residues give W = 0.** CONFIRMED. ρ_n(h₂) = ζ^{n+1}·I ≠ I for n ≢ 2 (mod 3); added.
- **B2 · N21b: no compactness needed; internal part need not close.** CONFIRMED. As D29.
- **B2 · N21c: a basis, all closed directions, and a commuting family are three different numbers.** CONFIRMED. 12, infinitely many, 4; now said.
- **B2 · N23a: closed directions do not make a torus.** CONFIRMED. As D32.
- **B2 · N23b: constant paths.** CONFIRMED. As F7.
- **B2 · N24a to N24c: path space, finite set and sum over paths are different constructions.** CONFIRMED. N24c and N24d already said the last two are elsewhere or not stated; S24's DIFFERENCE now adds that no sum is written.
- **B3 · Approximation: N15d's values are rounded and hypothetical.** CONFIRMED. The draft already says the page prints them rounded and that they rest on a hypothetical partner; no change.

### List C1 (contradictions inside the draft)

- **C1.1 · N1c against N3b, N5b.** CONFIRMED. As F1.
- **C1.2 · N9h against the quotient.** CONFIRMED. As F3.
- **C1.3 · N11c against U(1)'s definition.** CONFIRMED. As G1.
- **C1.4 · ξ as point (N16a) and as label (N16c).** CONFIRMED. Separated.
- **C1.5 · N16a against twisted kinds in N17d.** CONFIRMED. As D21.
- **C1.6 · N17c against the unchanged F of (d).** CONFIRMED. As F5.
- **C1.7 · N17c against its own theorem (zero map).** CONFIRMED. As F5.
- **C1.8 · N21c against section 0's [0, 1].** CONFIRMED. As F6.
- **C1.9 · "Ride n" against the ride numbering.** CONFIRMED. As D32.
- **C1.10 · N23b against N11a's "moves".** CONFIRMED. As F7.
- **C1.11 · N24b against N11c to N11d.** CONFIRMED. As F8.
- **C1.12 · Section 11 item 3 against N2b, N3a, N7.** PARTLY. No contradiction once "on file" is read as the source files, which the item meant; clarified.

### List C2 (items inconsistent with their labels)

- **N2a · a note on supersession inside a DEFINITION.** CONFIRMED. Marked as a note.
- **N3b · unconditional dimension.** CONFIRMED. As F1.
- **N5b · general theorem applied without its premise.** CONFIRMED. As F2.
- **N9a · an assertion inside a DEFINITION.** CONFIRMED. It is true; its one-line proof is added.
- **N9h · false conclusion.** CONFIRMED. As F3.
- **N11c · false step.** CONFIRMED. As G1.
- **N13a · basis claim inside a DEFINITION.** CONFIRMED. Proof added (orthonormal under 2 tr(AB), 3 and 8 of them).
- **N15b · positivity missing.** PARTLY. As F4.
- **N16c · representative number inside a DEFINITION.** CONFIRMED. As D22.
- **N17c · application beyond the theorem.** CONFIRMED. As F5.
- **N18b · copies without the independence proof.** CONFIRMED. As G2.
- **N21c · paths failing section 0's definition.** CONFIRMED. As F6.
- **N23a · dimension and reading inside a DEFINITION.** CONFIRMED. The dimension now points to N5b; the reading is marked as this file's.
- **N23b · universal wording.** CONFIRMED. As F7.
- **N24b · overstated return.** CONFIRMED. As F8.
- **N24c · "pointer" is not one of the file's labels.** CONFIRMED. Relabelled DEFINITION, by reference.

### List C3 (apparent conflicts that the mathematics resolves)

- **Nine representatives and twelve dimensions.** CONFIRMED. A fibre of nine points and a local dimension of 12; no change.
- **Three lengths and 56 parameters.** CONFIRMED. A 3-parameter subfamily; no change.
- **Twelve closed directions and four commuting ones.** CONFIRMED. Independence does not need commuting; no change.
- **Three complex coefficient dimensions and no flavour coordinate.** CONFIRMED. A coefficient space is not a domain; no change.
- **The joint identification and a product diffeomorphism.** CONFIRMED. As F3.
- **13 at a fixed place and 16 with the place.** CONFIRMED. Both under the chart premise; the object file's 4 + 9 = 13 is another allocation; no change.

---

## 2. The three textbook disagreements (`REPLY_textbook.md`)

- **N9h, "whether the quotient is a product".** CONFIRMED. Same as F3: H ≠ H_S × H_C × H_U, and yet G/H ≅ (SU(2)/⟨Δ⟩) × SU(3) × U(1) as manifolds (the textbook reply writes U(1) where the mathematics reply writes U(1)/⟨ζ⟩; the two are the same manifold through u ↦ u³). An error of the draft's mathematics, not a place where our physics leaves the textbook's.
- **N11c, "which factors must move".** CONFIRMED. Same as G1: det of the electric factor is e^{2πi·r_U·t/3}, which is ζ at r_U = 1, t = 1; membership in U(1) needs only |u| = 1.
- **N21c, "twelve periodic directions".** CONFIRMED. Same as F6: exp(Y_k) ∉ H for all twelve, exp(T_k·Y_k) = e for T_k = 4π, 4√3·π, 2π.

All three are errors of the draft's mathematics, corrected in the pairs. None is a boundary between our physics and the textbook's.

---

## 3. The boundaries with textbook physics, from the reply's part C

| | Ours (version 0.1) | The textbook's | The exact difference |
|---|---|---|---|
| C1 | N9h's closing sentence: G/H is not (SU(2)/H_S) × (SU(3)/H_C) × (U(1)/H_U) for any subgroups | the fibres of the factorwise quotient map are the cosets of H_S × H_C × H_U; a smooth bijection with smooth inverse is a diffeomorphism whether or not it keeps the factors | H ≠ H_S × H_C × H_U holds, and G/H ≅ (SU(2)/⟨Δ⟩) × SU(3) × U(1) holds too; the draft's sentence was false as a statement about the manifold (corrected) |
| C2 | N11c's proof: each factor of the path has determinant 1 | U(1) = {u : \|u\| = 1}, and det(u) = u for a 1 × 1 matrix | the electric factor's determinant is e^{2πi·r_U·t/3}, equal to ζ at r_U = 1, t = 1 (corrected) |
| C3 | N21c(i): t ↦ π(g·exp(tY_k)) on [0, 1] is closed | a one-parameter path closes at T when exp(TY) = e, or ∈ H on G/H | exp(Y_k) ∉ H for all twelve; exp(T_k·Y_k) = e at T_k = 4π, 4√3·π, 2π (corrected) |
| C4 | (none) | (none) | no physical contradiction: no two exclusive predictions for one identified observation. Codex lists differences that are not contradictions by themselves: another internal space, 16 arguments, a subgroup H that is not normal, one geometry for spin, colour and charge together, paths whose time coordinate is not monotone, three copies from H, metric and wave kind left open |

C1 to C3 are errors of mathematics inside the draft, not places where our physics leaves textbook physics. The places where it does are in the reply's part A, below.

**Part A in short (mathematics with no textbook counterpart).** The seven-space account of the earlier A2 (A1); the internal point in G/H over every event (A2); the identification (S, U, u) ~ (SΔ^a, ζ^{a+b}U, ζ^b u) that joins spin, colour and charge (A3); the 16 arguments with these roles (A4); the eight returns and their pairs of factors (A5); a metric chosen from the 56-parameter family (A6); Article 4.1's metric that joins colour and charge (A7); the site's statement that every invariant metric fails the joint quark fit (A8); the radii R_S ≈ 17.1 μm and R_E ≈ 1.16 pm under a hypothetical partner (A9); the wave as a map on the whole of E × G/H (A10); the character χ(h₁) = ζ⁻¹, χ(h₂) = 1 (A11); three copies from H (A12; Codex: textbook particle physics does not derive the number of generations from two generators); the three tori of the article (A13); paths with no restriction on the direction of t in all 16 arguments (A14). Codex's sources for the textbook side are named "from memory" in many places; none was read at a source.

---

## 4. Not read

`REPLY_textbook.md` parts B and D, its appendix D, and its item blocks other than the three DISAGREES (seen only in passing: N9g, N11b, N21b); the two MESSAGE files and the two USAGE files; the site's §8.16, Article 2.6 and article 8.13 (as in version 0.1). Codex's references to textbooks were not checked at a source.
