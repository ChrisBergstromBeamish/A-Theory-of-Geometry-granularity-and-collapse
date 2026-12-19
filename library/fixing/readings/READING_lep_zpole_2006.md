# Reading: LEP and SLD, Precision electroweak measurements on the Z resonance (short name lep_zpole_2006)

Written by Claude (a reader for the lead), 18 December 2026. Every quotation is the source's. Every number is copied at the digits printed. Page numbers are the report's own; they equal the PDF page numbers of the arXiv v3 file.

## The source

- The ALEPH, DELPHI, L3, OPAL and SLD Collaborations, the LEP Electroweak Working Group, and the SLD Electroweak and Heavy Flavour Groups, "Precision Electroweak Measurements on the Z Resonance", Phys. Rept. 427, 257 (2006).
- Identifiers: arXiv:hep-ex/0509008 (v3, 27 Feb 2006; "Updated: 20 February 2006"); CERN-PH-EP/2005-041; SLAC-R-774.
- DOI: 10.1016/j.physrep.2005.12.006 (from the PDG 2026 database, which lists this report as "PRPL 427 257").

## How read

- PDF: `LEAN\patterns\quarks\evidence\census-ed3\raw\S044_lep_zpole_hep-ex0509008.pdf` (arXiv v3, fetched by earlier work). Copied on 2026-12-19T03:53:58Z (UTC; 18 December local) to `fixing\readings\source_lep_zpole_2006_untrusted\`. sha256 13101b57ed7fd1b0b3f9fdfaa151cab2196a2257cee13dda446a9a05ab93fd12 (the same as the original).
- Text layers, made with pdftotext:
  - `lep_zpole_2006_layout.txt`: sha256 ed707669f64819e65030092b2a65de440eb3640c590b2dc9bc6e304e3d3ea05f.
  - `lep_zpole_2006_plain.txt`: 699,025 characters, sha256 f65110759dd1dbb7552adff091fa290b45dbdf0dcab6b5d1178f5dc4a54912d4.
  - The text layer drops Greek letters (Γ, σ, θ print as blanks).
- TeX source, for the symbols the text layer drops:
  - Fetched from https://arxiv.org/e-print/hep-ex/0509008 on 2026-12-19T03:57:01Z (a 301 redirect, then 200; served as "arXiv-hep-ex0509008v3.tar.gz", the same version as the PDF). Saved as `hep-ex0509008_eprint.bin`, sha256 3da299b6e9e24e28307af2d0101a36e398f803dd04ec4784ac317e30995cd27a.
  - Only the .tex files were extracted, to `tex\`:
    - physrep_title.tex eebe4cf9f6528ef72bd28900188a6a6bf6f2505316ac5d89f1ada856196e2f75
    - physrep_intro.tex 8c53fba653aa7519b0947366b11496fba7f3e05d1bdf22cd79feba47ff10fddb
    - physrep_lineshape.tex 50bd1bfca432bfeb03e9583bcfacdcddfd54bd507579593e3eba649609898dc5
    - physrep_coupling.tex a3e349c3a62f0a4558dd7186aa26623b9845e8a8fc8087360c4597d346c97a40
    - physrep_summary.tex 3dd395aaeb307c2c86dd6af1a63456da6ffad3dc29c0eb10c9a81ec956a560f2
  - Every digit quoted below was checked in the PDF text layer as well.
- Parts read:
  - the Abstract (p. 2);
  - Chapter 1, "Introduction", in full (pp. 14-44);
  - Chapter 2, "The Z Lineshape and the Leptonic Forward-Backward Asymmetries", in full (pp. 45-76);
  - Chapter 7, its opening and Sections 7.1 and 7.2 ("Summary of Z-Pole Results"; "Z-Boson Decay Widths and Branching Fractions", including 7.2.2 "Invisible Width and Number of Light Neutrino Species"), pp. 170-175;
  - Chapter 9, "Summary and Conclusions" (p. 224).
- The whole TeX source was also searched for "spin", "1+cos²θ" and the digits our site prints.

## What was done

- **The reaction:** e⁺e⁻ → f f̄ at LEP (1990-1995) and SLC (1992-1998).
- **Data:** "The data consist of 17 million Z decays accumulated by the ALEPH, DELPHI, L3 and OPAL experiments at LEP, and 600 thousand Z decays by the SLD experiment using a polarised beam at SLC." (Abstract, p. 2). The Summary (p. 224) says "about 18 million Z decays".
- **Energies:** the LEP data were taken at "seven centre-of-mass energy points within plus or minus 3 GeV of the Z pole" (p. 15).
  - Table 1.1 (p. 17): 1990 88.2-94.2 GeV; 1991 88.5-93.7; 1992 91.3; 1993 89.4, 91.2, 93.0; 1994 91.2; 1995 89.4, 91.3, 93.0 GeV.
  - Delivered integrated luminosity per experiment: 8.6, 18.9, 28.6, 40.0, 64.5, 39.8 pb⁻¹ for 1990-1995. The 1989 data (1.7 pb⁻¹) were not used.
- **Beam energy:** from resonant depolarisation plus an energy model. "A precision of about 2 MeV in the centre-of-mass energy was achieved" (p. 16); Section 2.2.5, Table 2.3.
- **Cross-sections** (Section 2.2.2, eq. 1.32): "σ = (N_sel − N_bg)/(ε_sel ℒ)", with efficiencies and backgrounds from Monte Carlo and detector simulation. Luminosity from small-angle Bhabha scattering, with the accepted cross-section computed by BHLUMI 4.04 (Section 2.4.3).
- **Forward-backward asymmetries** (Section 2.2.3, p. 52): "For μ⁺μ⁻ and τ⁺τ⁻ final states, A_FB is actually determined from un-binned maximum-likelihood fits to the differential cross-section distributions of the form dσ/dcosθ ∝ 1+cos²θ+8/3·A_FB cosθ." For e⁺e⁻, from the efficiency-corrected numbers of forward and backward events, after the t-channel is taken into account.
- **Each LEP experiment fitted its own measurements:** "each experiment has independently extracted the agreed-upon set of nine pseudo-observables discussed above in single multi-parameter fits to all their measurements of cross-sections and forward-backward asymmetries." (p. 46). The four sets were then combined by a χ² minimisation with the full 36 × 36 covariance matrix, including common errors (Section 2.5, eq. 2.4).

## What an instrument registered

- **The measured cross-sections and asymmetries:** "about 200 measurements from each experiment of hadronic and leptonic cross-sections and of leptonic forward-backward asymmetries at different centre-of-mass energies" (p. 46). They are not tabulated in this report; they are shown only in figures (Fig. 1.7, Fig. 1.8 hadronic cross-section and A_FB^μ versus √s, Fig. 2.3 hadronic cross-sections, Fig. 2.5 angular distributions). The report points to the four experiments' own publications for them.
- **Event statistics, Table 1.2 (p. 18), in units of 10³:**

| Year | q q̄: A | D | L | O | LEP | ℓ⁺ℓ⁻: A | D | L | O | LEP |
|---|---|---|---|---|---|---|---|---|---|---|
| 1990/91 | 433 | 357 | 416 | 454 | 1660 | 53 | 36 | 39 | 58 | 186 |
| 1992 | 633 | 697 | 678 | 733 | 2741 | 77 | 70 | 59 | 88 | 294 |
| 1993 | 630 | 682 | 646 | 649 | 2607 | 78 | 75 | 64 | 79 | 296 |
| 1994 | 1640 | 1310 | 1359 | 1601 | 5910 | 202 | 137 | 127 | 191 | 657 |
| 1995 | 735 | 659 | 526 | 659 | 2579 | 90 | 66 | 54 | 81 | 291 |
| Total | 4071 | 3705 | 3625 | 4096 | 15497 | 500 | 384 | 343 | 497 | 1724 |

- These are numbers of selected events (after selection, before efficiency and background corrections).
- Table 2.1 (p. 51) gives the selection efficiencies and backgrounds at the peak in 1994. They come from Monte Carlo and data checks, so they are not readings. The lepton efficiencies were corrected to the fiducial cuts "assuming a shape of the differential cross-section according to (1+cos²θ)".

## What came through a model

- **The "lineshape" model** ("lineshape" is the report's own word for the cross-section around the peak):
  - The kernel, eq. (1.34), p. 30, is a Born-type sum of s-channel γ exchange, γ/Z interference and Z exchange in the effective couplings 𝒢_Vf, 𝒢_Af, with terms in (1+cos²θ) and cosθ.
  - The Z propagator, eq. (1.35): χ(s) = G_F M_Z²/(8π√2) · s/(s − M_Z² + isΓ_Z/M_Z), "a Breit-Wigner denominator with an s-dependent width".
  - This kernel is convoluted with a QED radiator, eq. (1.36), σ(s) = ∫ dz H_QED^tot(z,s) σ_ew(zs), "calculated to third order".
  - The Z term in widths, eqs. (1.40)-(1.42): σ_ff^Z = σ_ff^peak sΓ_Z²/((s−M_Z²)² + s²Γ_Z²/M_Z²), with σ_ff^0 = (12π/M_Z²) Γ_ee Γ_ff/Γ_Z².
  - Programs: "All fits are based on versions 6.23 of ZFITTER and 4.4 of TOPAZ0." (p. 61).
  - The report's statement of the premises (p. 30): "Essentially the only assumptions imposed by Equation 1.34 are that the Z possesses vector and axial-vector couplings to fermions, has spin 1, and interferes with the photon."
- **The fitted parameters** (p. 45, eqs. 1.45-1.47): the nine "pseudo-observables" M_Z, Γ_Z, σ⁰_had, R⁰_e, R⁰_μ, R⁰_τ, A⁰,e_FB, A⁰,μ_FB, A⁰,τ_FB, where:
  - σ⁰_had ≡ (12π/M_Z²)(Γ_ee Γ_had/Γ_Z²);
  - R⁰_ℓ ≡ Γ_had/Γ_ℓℓ.
  - With lepton universality there are five: M_Z, Γ_Z, σ⁰_had, R⁰_ℓ, A⁰,ℓ_FB.
- **Standard Model inputs fixed in the fits:**
  - "SM remnants": "M_Z = 91.187 GeV", "G_F = 1.16637·10⁻⁵ GeV⁻²", "α(M_Z²) = 1/128.886", "α_s(M_Z²) = 0.119", "M_t = 175 GeV", "M_H = 150 GeV" (p. 61).
  - The hadronic γ/Z interference "must be fixed to the SM value" (p. 73); in the S-matrix form its SM value is "0.21±0.01", with "dM_Z/dj_tot^had = −1.6 MeV/0.1".
  - The t-channel for e⁺e⁻ comes from ALIBABA and TOPAZ0 (Section 2.4.2).
- **Corrections and their sizes:**
  - QED deconvolution: "At the peak the QED deconvoluted cross-section is 36% larger than the measured one, and the peak position is shifted downwards by about 100 MeV." The leptonic A_FB are "offset by an amount about equal to their deconvoluted value of 0.017" (p. 33).
  - Beam energy spread: "an increase of the cross-section at the peak of the Z resonance by 0.16% and a decrease of the width by about 5 MeV" (p. 59).
  - Luminosity theory error: "0.061%" (OPAL 0.054%) (p. 66).
  - Common errors on the combined results (p. 76): "± 1.7 MeV" on M_Z from energy calibration; "± 0.025 nb" on σ⁰_had from the small-angle Bhabha theory and "± 0.028 nb" from all common errors; "± 1.2 MeV" on Γ_Z; "± 0.007" on R⁰_ℓ; "± 0.0003" on A⁰,ℓ_FB.
  - Higgs-mass dependence: "The value of M_Z changes by +0.23 MeV per unit change in log₁₀(M_H/GeV)".
- **Combined results, Table 2.13 (p. 75).** All rows are THROUGH A MODEL (the model above).

Without lepton universality (χ²/df = 32.6/27):

| Parameter | Value |
|---|---|
| M_Z [GeV] | 91.1876 ± 0.0021 |
| Γ_Z [GeV] | 2.4952 ± 0.0023 |
| σ⁰_had [nb] | 41.541 ± 0.037 |
| R⁰_e | 20.804 ± 0.050 |
| R⁰_μ | 20.785 ± 0.033 |
| R⁰_τ | 20.764 ± 0.045 |
| A⁰,e_FB | 0.0145 ± 0.0025 |
| A⁰,μ_FB | 0.0169 ± 0.0013 |
| A⁰,τ_FB | 0.0188 ± 0.0017 |

With lepton universality (χ²/df = 36.5/31):

| Parameter | Value | Correlations (M_Z, Γ_Z, σ⁰_had, R⁰_ℓ) |
|---|---|---|
| M_Z [GeV] | 91.1875 ± 0.0021 | 1.000 |
| Γ_Z [GeV] | 2.4952 ± 0.0023 | −0.023, 1.000 |
| σ⁰_had [nb] | 41.540 ± 0.037 | −0.045, −0.297, 1.000 |
| R⁰_ℓ | 20.767 ± 0.025 | 0.033, 0.004, 0.183, 1.000 |
| A⁰,ℓ_FB | 0.0171 ± 0.0010 | 0.055, 0.003, 0.006, −0.056 |

- **Widths, Table 7.1 (p. 173), "derived from the results of Tables 2.13, 5.10 and 5.11", in MeV.** THROUGH A MODEL: "simple parameter transformations" (p. 172) of the fit results.

Without lepton universality:

| Width | Value [MeV] |
|---|---|
| Γ_had | 1745.8 ± 2.7 |
| Γ_ee | 83.92 ± 0.12 |
| Γ_μμ | 83.99 ± 0.18 |
| Γ_ττ | 84.08 ± 0.22 |
| Γ_bb | 377.6 ± 1.3 |
| Γ_cc | 300.5 ± 5.3 |
| Γ_inv | 497.4 ± 2.5 |

The correlations of Γ_inv in this case: with Γ_had −0.67, Γ_ee 0.78, Γ_μμ −0.45, Γ_ττ −0.40.

With lepton universality:

| Width | Value [MeV] |
|---|---|
| Γ_had | 1744.4 ± 2.0 |
| Γ_ℓℓ | 83.985 ± 0.086 |
| Γ_bb | 377.3 ± 1.2 |
| Γ_cc | 300.2 ± 5.2 |
| Γ_inv | 499.0 ± 1.5 |

The correlations of Γ_inv in this case: with Γ_had −0.29 and with Γ_ℓℓ 0.49. Caption: "The width denoted as ℓ⁺ℓ⁻ is that of a single charged massless lepton species. The width to invisible particles is calculated as the difference of total and all other partial widths."

- **Other derived numbers:**
  - σ⁰_lep ≡ σ⁰_had/R⁰_ℓ = 2.0003 ± 0.0027 nb (p. 172).
  - B(Z→inv) = 19.934 ± 0.098 % without and 20.000 ± 0.055 % with lepton universality (Table 7.2, p. 174), "fully correlated with the sum of the branching fractions of leptonic and inclusive hadronic decays".

## The numbers the map asks about

| Number | As printed | Place | Kind |
|---|---|---|---|
| Γ_inv (lepton universality) | 499.0 ± 1.5 MeV | Table 7.1, p. 173 | THROUGH A MODEL: Γ_Z − (Γ_had + 3Γ_ℓℓ with the τ mass correction), from the five-parameter fit |
| Γ_inv (no lepton universality) | 497.4 ± 2.5 MeV | Table 7.1, p. 173 | THROUGH A MODEL: "Γ_inv = Γ_Z − (Γ_had + Γ_ee + Γ_μμ + Γ_ττ)" (p. 172) |
| "499.3 ± 1.5 MeV" (site) | NOT IN THE REPORT | searched: TeX source, both text layers | see the PDG note below |
| "500.5 ± 1.5 MeV" (site) | NOT IN THE REPORT | same search | n/a |
| Γ_ℓℓ | 83.985 ± 0.086 MeV | Table 7.1, p. 173 | THROUGH A MODEL |
| "83.984 ± 0.086 MeV" (site) | NOT IN THE REPORT; the report prints 83.985 ± 0.086 | same search | n/a |
| Γ_Z | 2.4952 ± 0.0023 GeV | Table 2.13, p. 75; Abstract | THROUGH A MODEL: fit parameter of eq. 1.34-1.36 |
| σ⁰_had | 41.540 ± 0.037 nb (lepton universality); 41.541 ± 0.037 nb (none) | Table 2.13 | THROUGH A MODEL: fit parameter; QED-deconvoluted, a pole quantity |
| R_inv = Γ_inv/Γ_ℓℓ | 5.943 ± 0.016 | eq. 7.7, p. 173 | THROUGH A MODEL |
| (Γ_νν/Γ_ℓℓ)_SM | 1.99125 ± 0.00083 | p. 173 | THROUGH A MODEL: Standard Model calculation; the uncertainty is from "M_t = 178.0±4.3 GeV" and "100 GeV < M_H < 1000 GeV" |
| N_ν | 2.9840 ± 0.0082 | eq. 7.8, p. 173; Abstract p. 2; Summary p. 224 | THROUGH A MODEL: R_inv divided by the Standard Model ratio |
| "2.9963 ± 0.0074" (site) | NOT IN THE REPORT | same search | n/a |
| (Γ_inv)_SM | 501.7 ± 0.2 +0.1 −0.9 MeV | p. 172 | THROUGH A MODEL (Standard Model) |
| Γ_inv^x (non-standard part) | −2.7 +1.8 −1.5 MeV; "< 2.0 MeV at 95% CL" | p. 172 | THROUGH A MODEL |
| Event numbers | Table 1.2 above | p. 18 | RAW (selected events) |

**PDG note** (PDG 2026 database, read-only; node S044W6 "G(Z --> invisible)"):
- The Group's 2026 value is "499.3+-1.5" MeV, held in the database as 499.3473020590738 ± 1.474354172649956, of type AC (an average).
- Measurements used in the average and fit (used_in_average = 1, used_in_fit = 1):
  - this report, "PRPL 427 257", 499.0 ± 1.5;
  - ATLAS 2024 (PL B854 138705), 506 ± 2 ± 12;
  - CMS 2023 (PL B842 137563), 523 ± 3 ± 16;
  - L3 1998 (PL B431 199), 498 ± 12 ± 12;
  - OPAL 1995 (ZPHY C65 47), 539 ± 26 ± 17;
  - ALEPH 1993 (PL B313 520), 450 ± 34 ± 34;
  - L3 1992 (PL B275 209), 540 ± 80 ± 40.
- Not used: the four single-experiment LEP results of 2000-2001 (498.1 ± 2.6, 498.1 ± 3.2, 499.1 ± 2.9, 499.1 ± 2.5).
- So the site's "499.3 ± 1.5" is the Group's average, with this report's 499.0 ± 1.5 as its dominant input. It is not a number this report prints.

## What is independent of what

- **Γ_inv is computed from the other Z quantities; it is not a separate reading.**
  - The report: "Although Z⁰ decays to neutrinos escape direct detection ... the corresponding Z decay width can be derived from the other parameters, according to the relation described in Equation 1.49." (p. 46).
  - Eq. (1.49), p. 35: R_inv = (12π R⁰_ℓ/(σ⁰_had M_Z²))^½ − R⁰_ℓ − (3 + δ_τ), with δ_τ = −0.23% (p. 34). Then Γ_inv = R_inv Γ_ℓℓ.
  - On the branching fraction (p. 172): "does not constitute an independent result".
  - So Γ_inv is fixed once M_Z, Γ_Z, σ⁰_had and R⁰_ℓ are fixed. Equivalently, it is fixed once Γ_Z, σ⁰_had, Γ_ℓℓ and M_Z are fixed, because Γ_had = σ⁰_had M_Z² Γ_Z²/(12π Γ_ℓℓ) by eq. (1.45) and Γ_inv = Γ_Z − Γ_had − (3 + δ_τ)Γ_ℓℓ.
- **Reader's arithmetic, not printed in the source** (mpmath, 30 digits; the conversion 0.3893793721 GeV² mb is the reader's, not the report's). From the printed M_Z = 91.1875 GeV, Γ_Z = 2.4952 GeV, σ⁰_had = 41.540 nb, R⁰_ℓ = 20.767 and δ_τ = −0.0023, eq. (1.49) gives:
  - R_inv = 5.94309…; printed 5.943 ± 0.016;
  - Γ_ℓℓ = 83.9914… MeV; printed 83.985 ± 0.086;
  - Γ_inv = 499.169… MeV; printed 499.0 ± 1.5;
  - N_ν = 2.98460…; printed 2.9840 ± 0.0082.
  - The small differences come from the rounded inputs. The printed Γ_inv follows from the printed Γ_Z, σ⁰_had, R⁰_ℓ and M_Z.
- **What this means for a held-out test.** A page that takes Γ_Z, σ⁰_had and Γ_ℓℓ (with M_Z) from this report or from the Group has thereby already taken Γ_inv; Γ_inv cannot test it. Whether the site's page takes those three is for the lead to check: the site's words are "We used the Z mass and left out its decay width."
- **Shared samples.** All nine parameters come from the same cross-section and asymmetry measurements. Γ_Z and σ⁰_had are correlated (−0.297). σ⁰_had and the error on N_ν share the luminosity scale: "δN_ν ≃ 10.5 δn_had/n_had ⊕ 3.0 δn_lep/n_lep ⊕ 7.5 δℒ/ℒ"; "The luminosity theory error of 0.061% ... causing an error of 0.0046 on N_ν" (p. 173).
- **The asymmetries and the angular distribution are not independent.** The A⁰_FB come from the same angular distributions that are fitted under the 1+cos²θ form.

## What the source does not say

- **No fitted coefficient of cos²θ, and no test of the 1+cos²θ form against another angular form or another spin, in the parts read.** The angular distributions are shown only as Fig. 2.5 (L3 e⁺e⁻, DELPHI μ⁺μ⁻), whose caption reads: "The curves show the SM prediction from ALIBABA for e⁺e⁻ and a fit to the data for μ⁺μ⁻ assuming the parabolic form of the differential cross-section given in the text."
- **No step-by-step argument from the angular distribution to spin 1** beyond the one sentence quoted under question 4.
- **No table of the individual cross-sections and asymmetries.** They are in the experiments' own papers.
- **Not in the report at those digits:** "499.3 ± 1.5", "500.5 ± 1.5", "83.984 ± 0.086", "2.9963 ± 0.0074". (The site names the PDG 2026 summary table and the PDG electroweak review Table 10.4 for these; those were not read here.)

## Answers to the questions in the task

1. **Registered readings and the fit.**
   - Registered: hadronic and leptonic cross-sections and leptonic forward-backward asymmetries, "about 200 measurements from each experiment" (p. 46), at seven energy points within ±3 GeV of the peak (Table 1.1). These rest on 15,497 × 10³ hadronic and 1,724 × 10³ leptonic selected events at LEP (Table 1.2).
   - Fit parameters: the nine pseudo-observables M_Z, Γ_Z, σ⁰_had, R⁰_e,μ,τ, A⁰,e,μ,τ_FB (five with lepton universality), Table 2.13.
   - The model: the Born-type kernel of eq. (1.34), with an s-dependent Breit-Wigner propagator, eq. (1.35), convoluted with a third-order QED radiator, eq. (1.36), computed by ZFITTER 6.23 and TOPAZ0 4.4. Standard Model "remnants" are fixed at the listed parameters, and the hadronic γ/Z interference is fixed to its Standard Model value.
2. **The invisible width.**
   - Value: 499.0 ± 1.5 MeV with lepton universality, 497.4 ± 2.5 MeV without (Table 7.1, p. 173).
   - How obtained: "Γ_inv = Γ_Z − (Γ_had + Γ_ee + Γ_μμ + Γ_ττ)" (p. 172), from the fitted Table 2.13 parameters, equivalently eq. (1.49).
   - "499.3 ± 1.5 MeV" is not in the report. It is the PDG 2026 average of this report's 499.0 ± 1.5 with ATLAS, CMS and older LEP results.
   - It is computed from Γ_Z, σ⁰_had and Γ_ℓℓ (with M_Z); it is not a separate reading.
3. **The number of light neutrino kinds.** N_ν = 2.9840 ± 0.0082 (eq. 7.8, p. 173). It comes from R_inv = Γ_inv/Γ_ℓℓ = 5.943 ± 0.016 divided by the Standard Model ratio (Γ_νν/Γ_ℓℓ)_SM = 1.99125 ± 0.00083, "Assuming only SM particles as Z decay products" (p. 173).
4. **The Z's spin.**
   - The report's sentence: "The spin-1 nature of the Z is well substantiated by the observed 1+cos²θ angular distribution of its decay products." (Section 2.1, p. 46).
   - Spin 1 is also a premise of the fit formula: "Essentially the only assumptions imposed by Equation 1.34 are that the Z possesses vector and axial-vector couplings to fermions, has spin 1, and interferes with the photon." (p. 30).
   - The A_FB fits assume the form 1+cos²θ + 8/3·A_FB cosθ (p. 52). The helicity cross-sections (1±cosθ)², eqs. (1.51)-(1.54), rest on: "Due to the point-like nature of the couplings and the negligible masses of the fermions involved, the helicity of the anti-fermion is opposite that of the fermion at each vertex." (p. 36).
   - No quantitative spin test is printed in the parts read.

## Not read

- Chapters 3 (SLC asymmetries), 4 (τ polarisation), 5 (b and c quarks) and 6 (hadronic charge asymmetry).
- Sections 7.3-7.4, Chapter 8, the appendices, the author list and the references.
- Figures: only their captions, since no image rendering was possible.
- The four experiments' own lineshape papers, which hold the individual cross-sections.
- The PDG 2026 Z tables and electroweak review (named in the fixing map's block INT-029). Only the PDG database entries above were consulted.
