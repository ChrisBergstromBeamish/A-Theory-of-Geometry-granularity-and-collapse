# CHECK-SOURCE-EXCHANGE-SIGN · independent check of SOURCE-EXCHANGE-SIGN at the sources

**State:** DONE. Sunday 6 December 2026, 18:18 PST (by `date`). Written by the agent CHECK-SOURCE-EXCHANGE-SIGN, which did not write the reading. Checked: `SOURCE-EXCHANGE-SIGN.md` and `SOURCE-EXCHANGE-SIGN.json` beside it. The author's word it serves (msg_1467): "I really feel like we just need to see, and accept what the observations are. These observations are anchors, and constraints on the physics and math." This file is the only file written outside the check's own download folders; no other file edited. No sub-agents.

**How each source was opened.** Every source was fetched again by this check into its own folder under `sources/downloads_check/` (untrusted; nothing there was run). Quotations were checked on the text layer and, where glyphs matter, on pages rendered with the Windows built-in PDF renderer (scratchpad scripts `render_pdf.ps1`, `crop.ps1`; text by `pdftotext`; context by `ctx.py`). Bibliographic data were checked at Crossref for all seven DOIs.

| # | Source | Opened here | Same bytes as the reading's copy |
|---|---|---|---|
| S1 | Hong, Ou, Mandel, PRL 59, 2044–2046 (2 Nov 1987) | painterlab.caltech.edu scan, `downloads_check/hom1987/hom1987_painterlab.pdf`; all three pages rendered and read as images, Fig. 2 enlarged | yes |
| S2 | Liang, Pittman, JOSA B 27(2), 350–353 (2010) | arXiv:0907.3887v1, `downloads_check/liang2010/`; p. 1 rendered; Optica abstract page | yes |
| S3 | Lopes et al., Nature 520(7545), 66–68 (2 Apr 2015) | arXiv:1501.03065v2, `downloads_check/lopes2015/`; pp. 4–5 rendered | yes |
| S4 | Kaufman et al., Science 345(6194), 306–309 (18 Jul 2014) | arXiv:1312.7182v2, `downloads_check/kaufman2014/` (text layer, main text and supplement with Table S1) | yes |
| S5 | Bocquillon et al., Science 339(6123), 1054–1057 (Mar 2013) | arXiv:1301.7093v1, `downloads_check/bocquillon2013/`; pp. 5 and 7 rendered | yes |
| S6 | Liu, Odom, Yamamoto, Tarucha, Nature 391(6664), 263–265 (15 Jan 1998) | nature.com article page, `downloads_check/liu1998/liu1998_landing.html` (dc.description, citation metadata) | not compared (page HTML differs by fetch) |
| S7 | Preiss et al., PRL 122(14), 143602 (12 Apr 2019) | arXiv:1811.12939v2, `downloads_check/preiss2019/` | yes |

The publishers' full texts of S2 to S5 and S7 were not reached (nature.com redirects to a sign-in; the published PDFs are behind subscriptions), as the reading also says. Crossref confirms every reference line except the byline of S2 (correction 7).

---

## 1. Verdicts

| # | Source | Verdict | Corrections |
|---|---|---|---|
| S1 | Hong, Ou, Mandel 1987 | **AGREE AFTER CORRECTION** | 1, 2, 3 |
| S2 | Liang, Pittman 2010 | **AGREE AFTER CORRECTION** | 4, 5, 6, 7 |
| S3 | Lopes et al. 2015 | **AGREE AFTER CORRECTION** | 8, 9 |
| S4 | Kaufman et al. 2014 | **AGREE AFTER CORRECTION** | 10, 11, 12, 13 |
| S5 | Bocquillon et al. 2013 | **AGREE AFTER CORRECTION** | 14 |
| S6 | Liu et al. 1998 (abstract only) | **AGREE** | none |
| S7 | Preiss et al. 2019 | **AGREE AFTER CORRECTION** | 15, 16 |
| all | sections 8 to 11 and the JSON `anchors` / `ex_p11_status` | cross-cutting | 17, 18, 19, 20 |

Every number the reading prints from a source was found at the source with the same digits, uncertainty and unit, except the two "∼" markers of corrections 5 and 16. Every DERIVED number of the reading was recomputed exactly and agrees to every digit shown (section 3). No quotation differs in substance; three differ in wording or omit text silently (corrections 4, 13, and the placement in 1).

---

## 2. Per source

### S1 · Hong, Ou and Mandel 1987

Checked on the rendered pages, word for word: the arrangement (351.1-nm line, 8-cm crystal, "of order 5×10¹² Hz", "of order 100 fs"); Eq. (2) and the sentence after it; Eq. (9) and "It follows from this relation that N<sub>c</sub> = C(R − T)² when δτ = 0 …"; Eq. (11); the 7.5-ns window, the 35 to 80 ns accidentals and the factor 7.5/45; "falls to a few percent of its value in the wings"; "about 16 µm at half height … about 50 fs, which should really be doubled"; "R/T ≈ 0.95 … 2RT/(R² + T²) ≈ 0.999"; the solid and dashed curves (R/T = 0.95, Δω = 3 × 10¹³ rad/s ≈ 5 × 10¹² Hz, (x − 302.5), factor 0.9); the Fig. 2 caption and both axis labels; the closing sentence. All agree. Received 10 July 1987; Rochester; Crossref confirms 59(18), 2044–2046, 2 November 1987.

1. **Placement.** The reading lists "The vanishing of the photon coincidence rate is a purely quantum-mechanical feature of the fourth-order interference, as has been shown." under "Their conclusion, word for word". The line is on p. 2045, right column, in the theory paragraph after Eq. (9) (with references 6 and 8), not in the closing paragraph. The words are exact; only the heading should change ("and, p. 2045:").
2. **The dip floor, at the strength the source prints.** The reading carries the words "a few percent of its value in the wings" as the S1 floor and gives the bound formula w ≤ (1 − 761(1 − f)/760)/2 for a floor fraction f. The same page prints the paper's own fit of that floor: the dashed curve multiplies 2RT/(R² + T²) by 0.9, whose floor is 1 − 0.9 × 760/761 = **77/761 = 0.10118265440210249671…** of the wings (DERIVED). Read off Fig. 2 (plotted points, not printed digits): wings near 850, lowest points near 80, 110 and 120, that is about 9 to 14 % of the wings. So "a few percent" is the authors' wording beside a fit floor near 10 %; inserting f = "a few percent" into the reading's formula gives a tighter bound than the paper's own fit carries. If the whole factor 0.9 were placed in (1 − 2w), the S1 bound is **w ≤ 1/20** (DERIVED, on the paper's fit factor, an IMPORT). The S1 row of section 8 should carry 77/761 and 1/20 beside the words.
3. **Lossless row (section 9).** "accidentals subtracted (S1)" is listed as the S1 treatment of losses. Subtracting accidentals is a reduction of the detector signal (it belongs in the detector row, where the reading also lists it); S1 prints no loss figure. S1 should leave the lossless row.

Recomputed: T = 20/39, R = 19/39 at R/T = 19/20 exactly; 2RT/(R² + T²) = 760/761 = 0.998685939553219448094612…; share-limited floor 1/761 = 0.001314060446780551905387…; Eq. (11) is the general form with η = +1 and |⟨a, b⟩|² = e<sup>−(Δωδτ)²</sup> (the Gaussian of Eq. (10) put into Eq. (9)). All agree with the reading.

### S2 · Liang and Pittman 2010

Checked: abstract (22 % and 99 %); "V = 2RT/(R² + T²), where R ≡ |r|² and T ≡ |t|²" (the ≡ glyphs are intact on the rendered page, so the reading's [r] marks are not needed); "falls to only 22% for an asymmetric 10/90 beamsplitter"; 814 nm, the single-mode fiber-coupler "with a 10/90 beamsplitter ratio"; "(21.7 ± 0.4)%. This agrees with the predicted value of 22% [4]"; the Fig. 3 caption; "(98.6 ± 0.7)%"; 0.7 mm BBO, 407 nm, 10 nm FWHM. The Fig. 4 caption prints the theory curve "for the beamsplitter with R = 0.1 and T = 0.9": the share is the nominal one, as the reading says. The published abstract (Optica page) carries the same 22 % and 99 %.

4. **Quotation.** The source prints "(denoted by |ψ<sub>A</sub>⟩ and |ψ<sub>B</sub>⟩)"; the reading (md and JSON) has "(denoted by |A⟩ and |B⟩)". Seen on the rendered p. 1.
5. **Rule 11.** The pump is printed "∼10 mW at 407 nm". The md's "Pump 10 mW at 407 nm" drops "∼"; the JSON stores `"printed": "10 mW at 407", "uncertainty": "none", "unit": "nm"`, which drops "∼" and puts the power under a length unit. Read: "∼10" mW (approximate as printed); 407 nm.
6. **"Places the coupler's share near 0.1" is stronger than the mathematics carries.** Under the general form with the mixture reading, the observed fractional fall is D = k(T)(1 − 2w)|⟨a, b⟩|² ≤ k(T), k(T) = 2T(1 − T)/(T² + (1 − T)²). The observation therefore gives only a lower bound on the share (for T < 1/2): k(T) ≥ 0.213 gives **T ≥ 0.0972579558039269510558…**; at the central 0.217, T ≥ 0.0989434659956988821106…. No upper bound on T follows unless full overlap and w = 0 are assumed; only then is T between 0.09725795580… and 0.10062497636… (V from 0.213 to 0.221). With it, the S2 bound on w holds for T = 1/10 exactly: at T = 0.11 it is w ≤ 106443/1958000 = **0.05436312563840653728…**, ten times the 0.0057222… the reading gives, and at V = 0.221 (one printed uncertainty high) the form at T = 1/10 cannot produce the observation at all (w ≤ −61/18000). The reading says "depends on the nominal share"; the size of that dependence should be printed beside 0.0057222….
7. **Reference line.** The published byline (Crossref, Optica) is "J. Liang and T. B. Pittman", pp. 350–353; the arXiv byline is "J.L. Liang". The reading's "J. L. Liang … 350" should say which.

Recomputed: 9/41 = 0.219512195121951219512195…; observed − 9/41 = −0.002512195121951219512195…; in printed uncertainties −0.628048780487804878048780…; 819/4181 = 0.195886151638364027744558…; 979/4021 = 0.243471773190748570007460…; w ≤ 103/18000 = 0.005722222… and 89/6000 = 0.014833333…. All agree.

### S3 · Lopes et al. 2015

Checked (text layer, pp. 4–5 rendered): the BEC of metastable helium 4 in 2 ³S₁, m = 1, "5 to 6 × 10⁴ atoms"; transfer to "the magnetically insensitive m = 0 internal state"; "0.95(2) and 0.49(2)"; Eq. (2) and "= 0.65(7) … 68 % confidence interval"; Fig. 3 caption "550(50) µs … 150(40) µs … V = 0.65(7) … two standard deviations beyond the classical-to-quantum threshold"; "cannot exceed 0.5"; G<sub>aa</sub> = 0.016(5), G<sub>bb</sub> = 0.047(9), G<sub>ab</sub> = 0.048(7), V<sub>max</sub> = 0.60(10); 0.5(1), 0.8(2), 0.25(5), 0.40(10); Δv<sub>z</sub> = 0.3 cm s⁻¹, Δv<sub>⊥</sub> = 0.5 cm s⁻¹; Methods Eq. (5) to (7) and "strictly zero"; the fictitious beam-splitter for losses; the closing lines. All agree ("non-zero" is split across a line on p. 5; "Bose–Einstein" is printed with an en dash).

8. **Full overlap, in S3's own words.** p. 4: "We observe a marked reduction of the correlation when τ is equal to the duration of propagation from the source to the mirror (t₃ − t₂ ≃ t₂ − t₁) and for small enough integration volumes, corresponding to a full overlap of the atomic wave-packets on the beam-splitter." p. 5: the atom number distribution "entirely accounts for the visibility of the HOM dip". So S3 reports full overlap and places its whole residual in more than one atom per input. The reading puts S3 among the experiments that do not reach full overlap (section 8 "At what visibility", section 9 overlap row "S3 V<sub>max</sub> from number correlations", JSON `"full_overlap_reached": false`). The correct statement: S3 does not reach one atom per input; by its own reduction (IMPORT) the overlap is full. See correction 18.
9. **Detector efficiency.** Section 9 gives "efficiency 25(5) %". The source prints, in Methods, "the lower limit of 25(5) %" and, in the main text, "η ∼ 25 %". Carry "lower limit" and "∼".

Recomputed: k(0.49) = k(0.51) = 2499/2501 = 0.999200319872051179528188…; k(0.47) = 2491/2509 = 0.992825827022718214428058…; w ≤ (1 − V)/2: 7/40 at 0.65, 21/100 at 0.58. All agree.

### S4 · Kaufman et al. 2014

Checked (text layer, main text and supplement): "realizes a beamsplitter for single ⁸⁷Rb atoms"; J/2π = 262(4) Hz, 348(4) Hz; P<sub>loss</sub> "ranges from 0.03 to 0.05 and is known precisely for each experiment"; the |S⟩ evolution; the P₁₁ paragraph with t<sub>HOM</sub> = 2π/8J and "does not attain a value below 0.5"; the imaging lines; P<sub>dist</sub> = P<sub>L</sub>¹P<sub>R</sub>² + P<sub>R</sub>¹P<sub>L</sub>²; "differ by 6σ [25]: A<sub>Pdist</sub> = 0.282(12) and A<sub>P11</sub> = 0.46(2)"; U = 0.44(4)J; U = 0.22(2)J with 0.48(2) and 0.306(18); 0.314(14), 0.15(2), 0.130(13), 32.6(6) and 32.05(18) kHz; 65.5 ± 1.2 kHz, 32.3(3) kHz, 0.296(10), 0.085(15), 0.90(3), 0.069(6); (1 − P<sub>loss</sub>)²/2 = 0.4660(14), 0.28(2), "85%", 0.12. All agree.

10. **"Across every share in [0, 1]" is stronger than the source prints.** Section 8 labels it OBSERVED ("with rubidium-87 atoms across every share in [0, 1]"); the JSON `carries` and `share_dependence_observed` say "over every share in [0, 1]". The source prints, for the single-atom oscillations behind Fig. 2E and 2F, the contrasts A₁ = 0.722(15), A₂ = 0.765(16) and A₁ = 0.77(2), A₂ = 0.83(2) (Table S1; ρ<sub>LL</sub> = 1/2 ± (A/2)cos(2Jt − φ), Eq. S17–S18), and: "We also observe damping of the tunneling oscillations and finite initial contrast that is not accounted for by particle loss (τ ≈ 10 ms for J/2π = 262 Hz)". The observed single-atom probability therefore swings over about [0.139, 0.861], [0.1175, 0.8825], [0.115, 0.885] and [0.085, 0.915] (DERIVED, (1 ∓ A)/2), not over [0, 1]. T(t) = cos²(Jt) sweeping [0, 1] is the ideal tunnelling model (DERIVED on an IMPORT), as section 5 itself says. Read instead: OBSERVED, P₁₁ oscillates against tunnelling time with an amplitude above the distinguishable one (ratios 230/141 and 80/51), on single-atom oscillations of contrast 0.72 to 0.83.
11. **"Divided out" (section 9, lossless row).** The source does not divide the loss out: "To accurately interpret P11 we take into account signal depletion due to the single-particle loss described earlier (Ploss). This effect reduces the maximum value that can be achieved by the measured P11 to (1−Ploss)2." The comparison is against the loss-reduced expectation (1 − P<sub>loss</sub>)²/2, with the loss region drawn grey. Read "included in the expectation", not "divided out".
12. **6σ.** The source prints "6σ" for the Fig. 2E pair (0.46(2) against 0.282(12)) only. For the Fig. 2F pair (0.48(2) against 0.306(18)) no separation is printed. Section 5's "both above 1 (the paper: 6σ apart)" should attach 6σ to 2E alone.
13. **Quotation and the angular-momentum label.** The source prints "the atom is in the 3D motional ground state and the |F = 2, m<sub>F</sub> = 2⟩ ≡ |↑⟩ spin state, where F and m<sub>F</sub> are the total angular momentum quantum number and its projection along a quantization axis, respectively." The reading's quotation drops "≡ |↑⟩" without an ellipsis and stops before the definition. With the definition, S4 prints an angular-momentum label for its prepared state (F = 2), and S3 prints the term 2 ³S₁ with m = 0. Neither is measured by the HOM reading (the reading's "j never measured" stands for the readings), but for S4 the label is printed at the source as a preparation label, not taken from outside it; the label table's "each kind's j · IMPORT · S1 to S7" should say so for S3 and S4.

Recomputed: the general form with T(t) = cos²(Jt) gives 3/4 − η|⟨a, b⟩|²/4 + ¼(1 + η|⟨a, b⟩|²)cos(4Jt) (expanded and checked: T² + (1 − T)² = 3/4 + ¼cos 4Jt, 2T(1 − T) = ¼(1 − cos 4Jt)); its three cases are the paper's |S⟩, distinguishable and |A⟩ readings. Ratios 230/141 = 1.631205673758865248226950… and 80/51 = 1.568627450980392156862745…; w ≤ 26/141 = 0.184397163120567375886524… and 11/51 = 0.215686274509803921568627…; w ≤ 70/233 = 0.300429184549356223175965… at 0.28 and 75/233 = 0.321888412017167381974248… at 0.30; (1 − 0.0346)²/2 = 0.46599858. All agree. Not in the reading, from Table S1 (OBSERVED as printed): P<sub>loss</sub> = 0.049(2) (Fig. 2B/E), 0.034(2) (2C/F), 0.032(2), 0.0337(17), 0.0346(15) (Fig. 3A, 3B, 3C); plateaus 0.4689(19), 0.4669(16), 0.4660(14); the spin-study minima give w ≤ 1570/4689 = 0.334826188952868415440392… and 1480/4669 = 0.316984364960376954379952… (DERIVED, same step as the reading's; looser than 70/233).

A note on the mixture reading (no correction): S4 writes the distinguishable two-atom state as equal weights of the symmetric and antisymmetric spatial states and its P₁₁ as their average ("the average of the time-independent P11(t) = 1 from |A⟩ and unity contrast oscillations of P11(t) from |S⟩"). That is the mixture form at w = 1/2 on the spatial part, with the spin label carried; it gives the same numbers as one sector with |⟨a, b⟩|² = 0. So S4 does not separate the mixture reading from the overlap, and the reading's UNTRACED label for the mixture reading stands.

### S5 · Bocquillon et al. 2013

Checked (text layer; pp. 5 and 7 rendered): the abstract lines quoted; P(1, 1) = ½[1 + |⟨φ₁|φ₂⟩|²] and the opposite sign for the same output; "These signs are related to the exchange phase of π for fermions, they would be opposite for bosons."; "single shot detection of ballistic electrons in condensed matter is not available"; Eq. (1) S₃₃ = S₄₄ = e²f × [1 − |⟨φ₁|φ₂⟩|²] (rendered p. 5); q = 1 − e<sup>−|τ|/τ<sub>e</sub></sup>; the excess-noise sentence ending "for moderate temperatures k<sub>B</sub>T ≪ Δ"; 2.1 GHz, 58 ± 7 ps, 0.45 ± 0.05; "We observe a dip …"; the Pauli dip lines; the main-text fit Δq = 1 − γe<sup>−(τ−τ₀)/τ<sub>e</sub></sup> (rendered p. 7, no absolute value) and the caption's |t − τ₀|; τ<sub>e</sub> = 62 ± 10 ps, γ = 0.45 ± 0.05, τ₀ = 13 ± 6 ps; Floquet γ = 0.5, D = 0.4, Δ = 1.4 K, T = 100 mK; τ ≈ 240 ps; n<sub>s</sub> = 1.9 × 10¹⁵ m⁻², µ = 2.4 × 10⁶ cm²V⁻¹s⁻¹, B = 2.68 T, ν = 3, 3 µm. All agree. The source calls γ "a non unit overlap γ".

14. **The electron sign is read through the noise, not observed in a one-in-each-output reading.** Section 6 states this clearly (the conversion is IMPORT). But section 8's table ("noise falls … so one-in-each-output rises") and its summary line "η = −1 is OBSERVED for: electrons (S5 …)", and the JSON `eta_minus_one_observed_for`, drop it. The source says the one-in-each reading is not available for electrons ("single shot detection of ballistic electrons in condensed matter is not available"). What is OBSERVED is the fall of the excess noise Δq, by γ = 0.45 ± 0.05; the rise of the one-in-each-output reading, and with it the sign of η for electrons, is DERIVED from that fall through S5's own reduction (two particles per collision, one electron and one hole per period, excess noise between sources on and off, normalization by the plateau: IMPORT). S6 is the same kind of reading (noise).

Recomputed: normalized noise 1 + (1 − 2w)|⟨a, b⟩|² at T = 1/2 (the JSON's "1 + (1 - 2w) s2"); fall (2w − 1)|⟨a, b⟩|² = γ; w ≥ 29/40 and positive-sector share ≤ 11/40 = 0.275 at γ = 0.45, 3/10 at 0.40; γ is 9 printed uncertainties from zero. All agree.

### S6 · Liu, Odom, Yamamoto and Tarucha 1998 (abstract only)

The nature.com page's abstract (dc.description) matches the reading's quotation word for word, from "For bosons such as photons" to "after collision."; Nature 391, issue 6664, 263–265, published 15 January 1998 (page metadata and Crossref). The reading uses no digit from it and labels the physicsworld figures as not read at source. **AGREE.**

### S7 · Preiss et al. 2019

Checked: the abstract lines; "initialized with the n = 1 number state with a probability of 97(2)% per tweezer"; a = 1.7 µm; "fermionic analog of the Ghosh-Mandel experiment"; the Fig. 2 caption with 79(2)%; "about 80% of the data"; the atoms "in the same internal state". All agree except:

15. **"Minimum at d = 0" is stronger than the source prints.** The source: "The correlation function in Fig. 2 (b) exhibits close to full-contrast sinusoidal oscillations consistent with a minimum at d = 0, corresponding to strong fermionic antibunching. The greyed out points near d = 0 mark the region of particle separation below 30 µm, where two particles cannot be distinguished reliably and coincidences cannot be detected in our experiment [21]. We exclude these points from all further analysis." The 79(2)% comes from "a damped cosine function [fitted] to the correlations away from d = 0". The reading's "anti-bunching at d = 0" (section 1), "minimum at d = 0, contrast 79(2)%" (sections 8 and 11, labelled OBSERVED) and the JSON `sign_of_change` should read: oscillations consistent with a minimum at d = 0, from a cosine fitted away from d = 0; the points at d ≈ 0 are not observable in this detector.
16. **Rule 11.** The source prints "a contrast of up to ∼95%"; the md and the JSON drop "∼".

---

## 3. The arithmetic, recomputed

Script `check_arith.py` in this session's scratchpad: exact fractions, square roots in 60-digit decimals, display truncated. Every DERIVED number of the reading agrees to every digit it shows. **The bounds on the opposite-sector share (central values): 103/18000 = 0.0057222… (S2, at T = 1/10 exactly) to 70/233 = 0.3004291845493562231759… (S4, P<sub>HOM</sub><sup>min</sup> = 0.28); the reading's "0.0057 to 0.30" agrees.** In between: 7/40 = 0.175 (S3), 26/141 = 0.1843971631… and 11/51 = 0.2156862745… (S4 amplitudes), 11/40 = 0.275 (S5, positive-sector share). At one printed uncertainty toward the weak side: 89/6000, 21/100, 75/233 = 0.3218884120…, 3/10; and, not given by the reading, the S4 amplitudes at one uncertainty, 0.44/0.294 = 220/147, give w ≤ 37/147 = 0.2517006802721088435374…. New figures from this check: 77/761 and 1/20 (S1, correction 2); the share bounds and 106443/1958000 (S2, correction 6); 32/41 (correction 18); 1570/4689 and 1480/4669 (S4).

---

## 4. Cross-cutting corrections (sections 8 to 11 and the JSON)

17. **η per kind: the sign is OBSERVED, η = ±1 is not.** Section 8 says "η = +1 is OBSERVED for: photons (S1, S2), helium-4 atoms (S3), rubidium-87 atoms (S4)" and the JSON `eta_plus_one_observed_for` says the same; the label table (section 11) says "DERIVED from OBSERVED, on the general form (EX-P11 UNTRACED)". Under the mixture reading the observations give w < 1/2 for each boson kind and w ≤ 0.0057222… to 0.3004291… (central values); they do not give w = 0. Read: the sign of the change is OBSERVED kind by kind; the sign of η per kind is DERIVED on EX-P11 and the mixture reading (both UNTRACED); a pure sector (w = 0 or w = 1) is bounded, not observed. For electrons add correction 14.
18. **"No experiment reaches full overlap" is weaker than S2 and S3 print** (sections 8 and 10; JSON `full_overlap_reached`). S2's uncompensated visibility (21.7 ± 0.4)% lies 0.628048… printed uncertainties from 9/41, the general form's value at full overlap with one positive sector at the nominal share: the observed floor 0.783(4) of the wings against (1 − 2T)²/(T² + (1 − T)²) = **32/41 = 0.78048780487804878048…** at T = 1/10. So S2 is consistent, at its nominal share, with the full-overlap value of R549 for η = +1 (the source: "This agrees with the predicted value of 22%"), and its compensated run (98.6 ± 0.7)% speaks for near-full overlap of its photons (a different mixer, with polarizers). S3 states full overlap (correction 8). What no experiment reaches is C9's balanced full-overlap reading with exactly one particle per input and a measured share: S1 (overlap, the paper's words), S3 (atom number), S4 (temperature and "technical fluctuations"), S5 (energy mismatch or decoherence) each leave a residual; S2's share is nominal. This is a rule-9 finding: the reading states the observations as reaching less toward C9 than S2 and S3 print.
19. **The step "every imperfection the experiments name lowers D" is an IMPORT, not arithmetic.** Section 8 derives D ≤ k(T)(1 − 2w) from it and labels the bounds "DERIVED, not load bearing". R549 covers one particle per input on a lossless mixer; that more than one atom per input (S3), loss and temperature (S4), and thermal excitations (S5, handled by the excess-noise reduction) can only lower the fractional fall is each experiment's own model (S3's V<sub>max</sub> formula, S4's loss-reduced expectation). Label: the bounds are DERIVED given that IMPORT, per experiment. The sign argument of section 8 (fall says w < 1/2, rise says w > 1/2) does not need this step and stands on the general form and the mixture reading alone.
20. **Section 9's closing sentence.** "So the mixer of EX-P11 becomes OBSERVED in its share, its two-term form and the sign of its change" is stronger than the table above it. The share is measured in S1 (R/T ≈ 0.95, no uncertainty printed) and S3 (0.49(2)); it is nominal in S2 (a specification, with the theory curve drawn at R = 0.1, T = 0.9), inferred from single-atom fits with contrast 0.72 to 0.83 in S4 (correction 10), and "set at" 1/2 with no uncertainty in S5. The two-term form is "consistent with" the observations (one nominal-share point in S2, fitted amplitudes in S4), as the table row says; it is not observed independently of the fitted overlap. The sign of the change is OBSERVED (for S5 through the noise, correction 14). The JSON `ex_p11_status.mixer_share: "OBSERVED per experiment"` should be split the same way.

What stands as the reading states it: EX-P11's detector part is IMPORT, one model per experiment (S1 coincidence window and accidentals; S2 single-photon detectors and Gaussian fits; S3 micro-channel plate, integration volumes chosen "to erase the information that could allow tracing back the origin of a detected particle"; S4 images that show zero or one atom per well; S5 low-frequency current noise); the overlap is IMPORT, each experiment's fit (with S3's own reading of full overlap, correction 8); the mixture reading stays UNTRACED (the S4 note above); the balanced value c = 1/√2 is not required; j is measured by no HOM reading (with correction 13 on the labels the sources print); no fermion reading against share was found in these sources; S7 is outside the two-port form.

---

## 5. Premises, laws and the working rules

**Premise table of this check.**

| Premise | Where used | Label |
|---|---|---|
| R549 general two-port form, every lossless mixer, share T | sections 2 to 4 | mathematics from EX-P11's port map (UNTRACED); the form as in `reviews/GENERAL-FORMS-R545-R549.md` |
| The mixture reading w·read(−1) + (1 − w)·read(+1) | corrections 6, 17, 19 | UNTRACED (D7) |
| \|⟨a, b⟩\|² ≤ 1 | the bounds | mathematics |
| Each experiment's reduction (accidentals, loss expectation, number correlations, noise to partition) | every reading | IMPORT, per source |
| S4's tunnelling model T(t) = cos²(Jt) | correction 10 | IMPORT (the ideal model); the observed contrasts are OBSERVED |
| Values read off S1's Fig. 2 | correction 2 | OBSERVED as plotted, not printed digits; not used in any bound |

**Law list.** EX-P11 (mixer port map and quadratic detector), UNTRACED; the mixture reading, UNTRACED; EX-P06 (η = (−1)<sup>2j</sup>), not tested. No other law. **Unreviewed laws and imports the results rest on:** EX-P11's detector part and each experiment's reduction (IMPORT); the step of correction 19 (IMPORT); the mixture reading (UNTRACED).

**Rule 8.** No premise of general relativity is touched by these sources or by this check. **Paper 1:** not used. **Rule 9:** this check weakens nothing; corrections 2, 6, 10, 11, 14, 15, 17 and 20 bring statements down to what the sources print; correction 18 raises a statement the reading made weaker than S2 and S3 print. **Rule 10:** nothing imposed; where the sources stop (the residual at each dip, the detector models, the separation of w from the overlap) the check says so. **Rule 11:** every printed digit was compared with its uncertainty and unit; arithmetic exact, display truncated.

---

## 6. Files

- This file.
- Downloads of this check (untrusted, never run): `sources/downloads_check/hom1987/hom1987_painterlab.pdf`; `liang2010/0907.3887v1.pdf`; `lopes2015/1501.03065v2.pdf`; `kaufman2014/1312.7182v2.pdf`; `bocquillon2013/1301.7093v1.pdf`; `preiss2019/1811.12939v2.pdf`; `liu1998/liu1998_landing.html`.
- Scratchpad (not durable): `check_arith.py`, `ctx.py`, `render_pdf.ps1`, `crop.ps1`, rendered pages under `render/`, text layers under `txt/`.
