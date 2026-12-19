# READING: h1_2012

H1 Collaboration, "Inclusive deep inelastic scattering at high Q² with longitudinally polarised lepton beams at HERA", JHEP 09 (2012) 061; arXiv:1206.7007.

18 December 2026. One reader (Claude), one source, under `fixing\BRIEF_source_reading.md`. For the fixing map's block INT-023 (`fixing\FIXING_MAP_v0.1.md`, l.409 to 416), the reference entries INT-023 and OBS-045 (`theory_repo\library\THREE_OBJECTS_NUMERICALLY_DEFINED.md`), and the inventory row O-045 (`fixing\OBSERVATIONS_ON_FILE_v0.1.md`, l.83).

The site's reading that the map names (O-045): "The H1 measurement, Table 12 , gives electron–proton cross sections of 66.5 and 33.7 picobarns at polarizations −0.258 and +0.360 with the same cuts."

---

## 1. The source

- **Authors:** H1 Collaboration (F.D. Aaron et al.; the full list is on the JHEP title page and is not copied here).
- **Title:** JHEP: "Inclusive deep inelastic scattering at high Q² with longitudinally polarised lepton beams at HERA". arXiv: "Inclusive Deep Inelastic Scattering at High Q2 with Longitudinally Polarised Lepton Beams at HERA".
- **Journal:** JHEP 09 (2012) 061, doi:10.1007/JHEP09(2012)061. Title page: "RECEIVED: June 29, 2012", "ACCEPTED: August 21, 2012", "PUBLISHED: September 17, 2012"; marked "OPEN ACCESS".
- **Preprint:** arXiv:1206.7007 [hep-ex], one version only (v1, "Submitted on 29 Jun 2012"); report number DESY 12-107 ("June 2012"); arXiv comment: "123 pages, 29 figures, 52 tables submitted to JHEP".

## 2. How read

### Files saved

All in `fixing\readings\source_h1_2012_untrusted\`. Untrusted: nothing in the folder was run; no Python read any file in it (the only Python used did arithmetic on numbers typed by hand, run as `python -I -B -X utf8` from the session scratch folder). Times are UTC on 19 December 2026; the local clock showed 18 December 2026, 18:51 to 18:53. Each fetch was a plain request with a generic client name.

| File | Fetched from | Time (UTC) | sha256 |
|---|---|---|---|
| `e-print_1206.7007` (gzip tar of the arXiv source, 1 594 722 bytes) | https://arxiv.org/e-print/1206.7007 (served from https://arxiv.org/src/1206.7007) | 02:51:17 to 02:51:19 | 2da9ba914c14545fa9904de5f36cd71623426205c2facfcde1ae9186482c3b24 |
| `tex\` (174 files unpacked from the archive above with `tar`; the names were listed first, none absolute or with "..") | same archive | 02:51 | the archive's sha256 covers them; files read are listed below |
| `abs_1206.7007.html` | https://arxiv.org/abs/1206.7007 | 02:52:47 | 867f29509cf1a75b0ee4753a120479a42a20d1fe1ee1dde4325dc995b92062d1 |
| `arxiv_1206.7007.pdf` | https://arxiv.org/pdf/1206.7007 | 02:52:48 to 02:52:50 | 18fe07c529e19ee0021e8365f4cc97ffe870a79dc425fc9f12dc3d9fad3634dd |
| `arxiv_1206.7007_pdftotext_layout.txt` | made on this machine from the arXiv PDF with `pdftotext -layout` (Poppler, `/mingw64/bin/pdftotext`) | 02:53 | 3280f5db22cd1a69605ca2967d73deee82becd4e020eda4302cf7f0f2c7047eb |
| `JHEP09_2012_061.pdf` (2 798 175 bytes) | https://link.springer.com/content/pdf/10.1007/JHEP09(2012)061.pdf (the server appended "?error=cookies_not_supported&code=…" and returned the PDF) | 02:53:19 | 1fa5c0aa1409dbefb4c7cb514c570f5c4f7f023ca234bfba61daffe362c2dca2 |
| `JHEP09_2012_061_pdftotext_layout.txt` | made on this machine from the JHEP PDF with `pdftotext -layout` | 02:53 | 74509548476c6c0c362381e14f1834514e7055b81e4ac1cb3507cc24eed26766 |

TeX files read in full, with sha256:

| File | Holds | sha256 |
|---|---|---|
| `tex\hiq2Final.tex` | title page, abstract, order of sections | a884145155584c44c9427723f932df742f3e4cbf22b943091204f96e5a2b32a9 |
| `tex\Introduction.tex` | Section 1 | 4c74effec3a072f8f802f7f807d8cbb3086743678e0a108ffbbde8c74388751c |
| `tex\Theory.tex` | Section 2, Eqs. 1 to 11 | 05c80c6d8b060300956766151e0129df44be6bc13c0c47adfc251e304976aaa3 |
| `tex\Detector.tex` | Section 3, Table 1 | c5b74fdbe11a48229fde0e3fa277ecd24e37bde30693bea5ac9ea239499c6ea7 |
| `tex\Simulation.tex` | Section 4 | 1d0b5396751b0527dc8624eb4ca13740cd87d3f37e831b7be5029828cceadacf |
| `tex\ExpTechnique.tex` | Sections 5.1, 5.2, Eqs. 12 to 15 | 020ae75098718775357f73eff77b7d8ffb7a0de7ef79be8278f46d58e45b5723 |
| `tex\Measurement.tex` | Sections 5.3 to 5.6, Eqs. 16 to 18, Table 2 | fdb332a73996c032a00344b10eeb968da156179a1a9bf77b7c3173d85b9923bb |
| `tex\QCD.tex` | Section 6, Tables 3 to 6, Eqs. 19 to 27 | 2346111cdbf1542d79df4f6bbc7595cb4e61ed917ab1a181ae731724e0a52f06 |
| `tex\Results.tex` | Section 7, Tables 7 to 12 | 69093725441d52a265c3c58e6569fac18107574b5acb04961c9af75dd29e1c38 |
| `tex\Summary.tex` | Section 8 | 0a9ce65dd771ad1ef7b18b7fb7206b58c40c403b5f3a57dcaa25a472696db9e0 |
| `tex\Tables.tex` | order and captions of Tables 13 to 52 | 3bbe99ca23ca87728bf7ea692f0888d73df79946bd98c17935fee512f94db776 |
| `tex\ccDq2e-LH.tex`, `ccDq2e-RH.tex`, `ccDq2e+LH.tex`, `ccDq2e+RH.tex`, `ccDq2e-P0.tex`, `ccDq2e+P0.tex` | Tables 37, 38, 39, 40, 43, 44 | full values in the line below |
| `tex\Figures.tex` | captions of Figures 7, 22, 29 only | db4e6bcab61719fe054bb883bea2fa4a21b60cd6dc1fec6161f20cbfff668f18 |
| `tex\Bibliography.tex` | entries [4], [39], [41], [42], [43], [93], [94] only | 3b938afdfc2e00e231aebdb8fd92cdc912abf22908bf982b8f2b0ab06c0b914b |

Full sha256 of the six CC table files: ccDq2e-LH 70d932c60d561ebb3a8bfb10a3f9eb8d7c124cf0ed2fb8a99b9f7534d31173c1; ccDq2e-RH c0ce031274c162989adf0becc0b4f2032ce47c9dae4700b9452ee214d81d76a2; ccDq2e+LH 10d7f27580c07c34650a53c2935d2851c29771137477bfe1ec4fe75e36db3236; ccDq2e+RH 895d0c7bb8744667223fe27d4c30fd41328b07f4e6287ded552a1bb68f673312; ccDq2e-P0 b5927d9b7cd70cafeefba74033441fb58380d16db82d0a68a88c75203a20ad23; ccDq2e+P0 c7b8e50ccbc3f5db3abeb9ac82b755f427d4c45a5f895dc23617e82836a6e0b0.

### Which parts, and how

- **Full text of the paper body**, from the arXiv v1 TeX source (the collaboration's own files): Sections 1 to 8, Tables 1 to 12, and Tables 37, 38, 39, 40, 43, 44 copied in full.
- **Printed numbering** checked in the arXiv PDF's text layer: "(7)" stands at the CC cross section; "Table 12:" is the total CC table (arXiv PDF p.37; JHEP p.34); the captions "Table 1:" to "Table 52:" stand in the order this reading uses.
- **The published JHEP version**, read through its text layer and compared with the arXiv TeX for: Section 2.2, Section 3 with Table 1, Sections 5.4 and 5.5, the CC, polarisation and luminosity items of Section 5.6, Tables 5, 9, 10, 11, Section 7.2 in part, Section 7.6 with Table 12.
- The text layer of a PDF loses sub- and superscripts and some symbols; every equation below is copied from the TeX source, and the JHEP numbering is taken from the JHEP text layer.

### Differences between arXiv v1 and JHEP, in the parts compared

1. **Equation numbers.** arXiv v1 numbers equations 1, 2, 3, …; JHEP numbers them by section. The CC cross section is "(7)" in arXiv v1 and "(2.7)" in JHEP. The site's "Eq. 7" is the arXiv v1 number. "Table 12" is Table 12 in both.
2. JHEP Section 5.4 adds two equations, (5.5) and (5.6), defining V_p and V_ap. From the JHEP text layer: V_p = Σ_i P_T,h · P_T,i / P_T,h for P_T,h · P_T,i > 0, and V_ap = − Σ_i P_T,h · P_T,i / P_T,h for P_T,h · P_T,i < 0 (vector marks and the magnitude bars are lost in the text layer).
3. JHEP Section 5.5 adds the symbols N^{g+r}, N^r, N^g to the purity and stability definitions and writes "A = N^r/N^g" (superscripts placed from the text layer).
4. Section 7.6: arXiv "results in", JHEP "gives", before the two extrapolated values.

Every number this reading quotes from Tables 1, 5, 9, 10, 11, 12 and from Section 7.6 is the same in both versions.

---

## 3. What was done

**Apparatus and beams.** Abstract: "Inclusive e±p single and double differential cross sections for neutral and charged current deep inelastic scattering processes are measured with the H1 detector at HERA. The data were taken at a centre-of-mass energy of √s = 319 GeV with a total integrated luminosity of 333.7 pb⁻¹ shared between two lepton beam charges and two longitudinal lepton polarisation modes." Section 1: "The data were taken with an incident lepton beam energy E_e of 27.6 GeV, whilst the energy of the unpolarised proton beam, E_p, was 920 GeV. The longitudinal polarisation of the lepton beam was ±35% on average." HERA II ran from 2003 to 2007 (Section 1, footnote 2). Footnote 1: "In this paper "electron" refers generically to both electrons and positrons. Where distinction is required the terms e⁻ and e⁺ are used."

**Polarisation** (Section 3.1): "Spin rotators installed in the beam-line on either side of the H1 detector allow transversely polarised leptons to be rotated into longitudinally polarised states and back again. The degree of polarisation is constant around the HERA ring and is continuously measured using two independent polarimeters LPOL [41] and TPOL [42]." … "Both measurements rely on an asymmetry in the energy spectrum of left and right handed circularly polarised photons undergoing Compton scattering with the lepton beam. The TPOL measurement uses in addition a spatial asymmetry. The LPOL and TPOL measurements are averaged when both measurements are available, otherwise only one polarimeter measurement is used [43]."

**Definition of P_e** (Section 3.3): "polarisation P_e=(N_R−N_L)/(N_R+N_L), where N_R (N_L) is the number of right (left) handed leptons in the beam. The corresponding data sets are termed the R and L data sets respectively."

**Luminosity** (Section 3.1): "The ep luminosity is determined online by measuring the event rate for the Bethe-Heitler process of QED bremsstrahlung ep → epγ." … "The overall normalisation is determined using a precision measurement of the QED Compton process [39]."

**CC selection** (Section 5.4): "The selection of charged current events requires a large missing transverse momentum, P_T^miss ≡ P_T,h ≥ 12 GeV, assumed to be carried by an undetected neutrino. The event must also have a well defined reconstructed vertex. The kinematic variables y and Q² are determined using the h-method." The h-method (arXiv Eq. 15, JHEP (5.4)): Q²_h = P²_T,h/(1 − y_h), y_h = Σ/(2E_e). Cuts: "y_h < 0.85" and "y_h > 0.03". Photoproduction suppression with V_ap/V_p: "For P_T,h > 25 GeV, V_ap/V_p < 0.25 is required. For smaller transverse momenta the maximum allowed ratio is reduced as a parabolic function of P_T,h such that at 12 GeV values down to V_ap/V_p = 0.10−0.12 are accepted depending on the different data sets". Non-ep background removed by topology and timing.

**Cross section** (Section 5.5, arXiv Eq. 16, JHEP (5.7)):

σ(x,Q²) = (N − B)/(𝓛 · 𝒜) · 𝒞 · (1 + Δ^QED),

"where N and B are the selected number of data events and the estimated number of background events respectively, 𝓛 is the integrated luminosity, 𝒞 is the bin centre correction, and (1+Δ^QED) are the QED radiative corrections." "The single differential cross sections are obtained using the obvious extensions to the formulae given above." "In order to retain sensitivity to higher order EW effects in the measured cross sections, no Δ^weak corrections are applied to the measurements."

**Total CC cross section** (Section 7.6): "The total CC cross sections for Q² > 400 GeV² and y < 0.9 are listed in table 12 for the e⁻ and e⁺ data and for the different longitudinal lepton beam polarisations. Corrections (k^±_cor) from the analysis phase space Q² > 400 GeV², p_T,h > 12 GeV and 0.03 < y < 0.85 are applied using the SM expectation based on H1PDF2012 and are found to be k⁻_cor = 1.070 for e⁻p and k⁺_cor = 1.063 for e⁺p scattering. The corresponding cross sections [4] using the unpolarised HERA I data and the same kinematic corrections are also shown in table 12."

Then a straight-line fit in P_e, extrapolated to P_e = +1 (e⁻p) and P_e = −1 (e⁺p) (Section 7.6; quoted in full in Section 7 below).

---

## 4. Eq. 7 and Table 12, copied

### Eq. 7 (arXiv v1 "(7)"; JHEP "(2.7)"), Section 2.2 "Charged Currents"

Lead-in: "The differential CC cross section for e±p scattering of polarised leptons with unpolarised protons, corrected for QED radiative effects, can be expressed as"

TeX as in the source file `Theory.tex`, l.95 to 100:

```
\frac{{\rm d}^2\sigma^{\pm}_{\rm CC}}{{\rm d}x {\rm d}\QQ} = (1\pm P_e)
 \frac{G_F^2}{4\pi x } \left[\frac{M_W^2}{M_W^2+Q^2} \right]^2
\left(Y_+ W^{\pm}_2 \mp Y_{-}xW^{\pm}_3 -y^2W^{\pm}_L \right ) \cdot (1+\Delta_{\rm CC}^{\rm weak})\,,
```

Rendered: d²σ^±_CC/dx dQ² = (1 ± P_e) · G_F²/(4πx) · [M_W²/(M_W² + Q²)]² · (Y₊ W^±₂ ∓ Y₋ xW^±₃ − y² W^±_L) · (1 + Δ^weak_CC).

The text that follows it (Section 2.2): "where G_F is the Fermi constant defined using the weak boson masses [24]. Here W^±₂, xW^±₃ and W^±_L are the structure functions for CC e±p scattering, and Δ^CC_weak represents the weak radiative corrections for CC interactions. From equation 7 it can be seen that the cross section has a linear dependence on the polarisation of the electron beam P_e. For a fully right handed e⁻ beam (P_e=1), or a fully left handed e⁺ beam (P_e=−1) the cross section is identically zero in the Standard Model (SM). In the QPM W^±_L ≡ 0, and the structure functions W^±₂ and xW^±₃ are expressed as the flavour dependent sum and difference of the quark and anti-quark momentum distributions." Y_± = 1 ± (1 − y)² (Section 2.1). M_Z = 91.187 GeV and M_W = 80.410 GeV are the masses used for the weak corrections (Section 2.1).

### Table 12 (whole), Section 7.6

TeX as in `Results.tex`, l.625 to 633:

```
 & $P_e~\rm{(\%)}$ & $\sigma_{\rm CC}^{\rm tot}~\rm{(pb)}$  \\ \hline
\multirow{3}{*}{$e^-p$}
& $-25.8\pm 0.7$ & $66.5\pm 1.0_{\rm stat}\pm 1.8_{\rm syst}\pm 1.8_{\rm lumi}$ \\
& $0$            & $57.0\pm 2.2_{\rm stat}\pm 0.9_{\rm syst}\pm 1.0_{\rm lumi}$ \\
& $+36.0\pm 1.0$ & $33.7\pm 1.1_{\rm stat}\pm 0.9_{\rm syst}\pm 0.9_{\rm lumi}$ \\ \hline
\multirow{3}{*}{$e^+p$}
& $-37.0\pm 0.7$ & $17.3\pm 0.6_{\rm stat}\pm 0.6_{\rm syst}\pm 0.5_{\rm lumi}$ \\
& $0$            & $28.4\pm 0.8_{\rm stat}\pm 0.8_{\rm syst}\pm 0.4_{\rm lumi}$ \\
& $+32.5\pm 0.7$ & $36.6\pm 0.8_{\rm stat}\pm 1.2_{\rm syst}\pm 1.0_{\rm lumi}$ \\ \hline
```

| Beam | P_e (%) | σ^tot_CC (pb) | ± stat | ± syst | ± lumi | Data |
|---|---|---|---|---|---|---|
| e⁻p | −25.8 ± 0.7 | 66.5 | 1.0 | 1.8 | 1.8 | HERA II, L set |
| e⁻p | 0 | 57.0 | 2.2 | 0.9 | 1.0 | HERA I, unpolarised, from ref. [4] |
| e⁻p | +36.0 ± 1.0 | 33.7 | 1.1 | 0.9 | 0.9 | HERA II, R set |
| e⁺p | −37.0 ± 0.7 | 17.3 | 0.6 | 0.6 | 0.5 | HERA II, L set |
| e⁺p | 0 | 28.4 | 0.8 | 0.8 | 0.4 | HERA I, unpolarised, from ref. [4] |
| e⁺p | +32.5 ± 0.7 | 36.6 | 0.8 | 1.2 | 1.0 | HERA II, R set |

Caption: "The total CC cross section σ^tot_CC for Q² > 400 GeV² and y < 0.9. The uncertainties correspond to the statistical, experimental systematic and luminosity uncertainties." The "Data" column is the reader's: the HERA I attribution of the P_e = 0 rows is from the text of Section 7.6 ("The corresponding cross sections [4] using the unpolarised HERA I data …") and from the legend of Figure 29 ("H1 HERA I", "H1 HERA II"); the L and R attribution is from Table 1. Ref. [4]: A. Aktas et al. [H1 Collaboration], Phys. Lett. B634 (2006) 173 [hep-ex/0512060].

---

## 5. What an instrument registered

The paper prints few readings that come straight from an instrument. No number of selected events and no number of background events is printed, for the totals or for any bin.

| Reading | Value as printed | Place | Mark |
|---|---|---|---|
| Integrated luminosity, e⁻p R | 47.3 pb⁻¹ | Table 1 | THROUGH A MODEL (QED Compton normalisation; see Section 6) |
| Integrated luminosity, e⁻p L | 104.4 pb⁻¹ | Table 1 | same |
| Integrated luminosity, e⁺p R | 101.3 pb⁻¹ | Table 1 | same |
| Integrated luminosity, e⁺p L | 80.7 pb⁻¹ | Table 1 | same |
| Total integrated luminosity | 333.7 pb⁻¹ | abstract, Section 1 | same |
| Polarisation, e⁻p R | P_e = (+36.0 ± 1.0)% | Table 1 | THROUGH A MODEL (polarimeter analysis, ref. [43]; "luminosity weighted") |
| Polarisation, e⁻p L | P_e = (−25.8 ± 0.7)% | Table 1 | same |
| Polarisation, e⁺p R | P_e = (+32.5 ± 0.7)% | Table 1 | same |
| Polarisation, e⁺p L | P_e = (−37.0 ± 0.7)% | Table 1 | same |
| Residual polarisation of the L and R sets taken together | "+1.7% in e⁺p and −6.6% in e⁻p data" | Section 5.5 | same |
| Polarimeter relative uncertainties | "δP/P=1.9% and 2.0%" (TPOL and LPOL) | Section 5.6 | as printed |
| Agreement of the two polarimeters | "In general the polarimeter measurements agree to within 1.5% although variations with time are observed … In three run periods the disagreement rises to 5−10% affecting approximately 16 pb⁻¹ of the luminosity. In these periods the uncertainty is enlarged [43]." | Section 5.6 | RAW comparison of two instruments |
| Polarisation uncertainty per period, relative (%): uncorrelated δ_unc, correlated γ_LPOL, γ_TPOL | e⁺ L: 1.7, 0.34, 0.36; e⁺ R: 2.0, 0.48, 0.37; e⁻ L: 2.6, 0.59, 0.53; e⁻ R: 2.7, 0.55, 0.58 | Table 5 | as printed |
| CC trigger efficiency against P_T^miss | "At 12 GeV, the minimum P_T^miss considered in this analysis, the efficiency is 60%, rising to 90% for P_T^miss of 25 GeV." | Section 3.2 | from the pseudo CC data (NC events with the lepton removed), which are "reweighted to the CC cross section employing the original eΣ kinematic quantities using H1PDF 2012" (Section 5.4): partly THROUGH A MODEL |
| CC trigger efficiency against Q² | "79% at Q²= 300 GeV² and reaches 98% at Q² ≥ 3 000 GeV²" | Section 5.4 | same |
| CC background finder | "The pseudo CC data yield a lower efficiency than the simulation by ≈ 2−3%" | Section 5.6 | same |
| Photoproduction background in the CC sample | "negligible for most of the measured kinematic domain, though it reaches 15% at the lowest Q² and the highest y" | Section 5.4 | THROUGH A MODEL (estimated from simulation) |
| Calorimeter and tracker resolutions | LAr electromagnetic "δE/E ≃ 0.11/√(E/GeV) ⊕ 0.01"; LAr hadronic "δE/E ≃ 0.46/√(E/GeV) ⊕ 0.03" (test beam); CTD "σ(p_T)/p_T ≃ 0.2% p_T/GeV ⊕ 1.5%" | Section 3.1 | RAW (test beam and tracker), context only |
| Distributions of P_T^miss and E − P_z, data and simulation, e⁻p and e⁺p CC | plotted only | Figure 7 | the plotted values cannot be read from the text layer |

Reader's arithmetic, not printed in the paper (exact decimal arithmetic, display rounded to the digits shown): the ± of each Table 1 polarisation equals the quadrature sum of the three Table 5 components times |P_e|, at the digit printed: e⁻ L √(2.6² + 0.59² + 0.53²) % = 2.71827…%, × 25.8 = 0.7013…; e⁻ R 2.81583…%, × 36.0 = 1.0137…; e⁺ L 1.77065…%, × 37.0 = 0.6551…; e⁺ R 2.08981…%, × 32.5 = 0.6792…. The paper does not state this relation.

---

## 6. What came through a model

**Every cross section in Table 12 comes through a model.** The chain, in the source's words, with sizes where printed:

1. **Acceptance 𝒜, from simulation** (Section 4, Section 5.5). "In order to determine acceptance corrections, DIS processes are generated at leading order (LO) QCD using the Djangoh 1.4 [44] Monte Carlo (MC) simulation program which is based on Heracles 4.6 [45] for the electroweak interaction and on Lepto 6.5.1 [46] for the hard matrix element calculation." Colour dipole model (Ariadne), Jetset 7.410; PDFs HERAPDF1.0, then "the simulated cross sections are reweighted using the PDF set determined in this analysis, H1PDF 2012". Detector response: "a program based on Geant3"; "The simulation includes detailed time dependent modelling of detector noise conditions, beam optics, polarisation and inefficient channel maps". Bins kept only where purity and stability exceed "30%". "The detector acceptance, 𝒜, is obtained from the ratio of stability divided by purity". Size of the correction: not printed. Uncertainty from changing the PDF (Section 5.6, Table 2): CC e⁻p "0.2%" for Q² < 5 000 GeV², "1.0%" above; CC e⁺p "0.5%" and "3.0%".
2. **Background B, from simulation** (Sections 4, 5.4, 5.6). Photoproduction from Pythia 6.224, "subtracted statistically", up to 15% (above), uncertainty "30%". NC events in the CC sample: "well simulated and subtracted using simulation. A 10% uncertainty on the amount subtracted is considered." (Table 2: "CC: NC (others) 10% (20%) corr.")
3. **Efficiencies, simulation adjusted to pseudo CC data** (Section 5.6). Trigger: "the CC simulation is corrected in each x, Q² measurement bin"; uncertainty "15%·(1−ε) ⊕ 0.2%". Vertex: "Small adjustment factors are applied to the CC simulation" (size not printed); uncertainty "1.5% for y_h ≥ 0.15 and 3% for y_h < 0.15". Background finder: simulation adjusted by ≈ 2−3% (above); uncertainty "1% for y_h ≥ 0.08 and 2% for y_h < 0.08". V_ap/V_p cut: varied "by ±0.02 in the simulation", "a maximum error at low P_T,h of up to 6% in the single differential cross section dσ_CC/dxdQ²".
4. **QED radiative corrections** (Section 5.5): "calculated to first order in α using the program Heracles [45] as implemented in Djangoh [44] and verified with the numerical analysis programs Hector [24] and Eprc [73]." CC uncertainty "~1.0−2.0%" (Table 2). Two-photon exchange that varies with beam polarity: "expected to be small compared to the quoted errors and is neglected".
5. **Weak corrections:** "no Δ^weak corrections are applied to the measurements" (Section 5.5).
6. **Energy scales and noise** (Table 2): hadronic energy scale "1.0% unc. ⊕ 0.3% corr." (LAr and tracks); CC noise "20% corr.".
7. **Extrapolation to Q² > 400 GeV², y < 0.9** (Section 7.6): k⁻_cor = 1.070 (e⁻p), k⁺_cor = 1.063 (e⁺p), "using the SM expectation based on H1PDF2012", from the analysis phase space "Q² > 400 GeV², p_T,h > 12 GeV and 0.03 < y < 0.85". One value per beam charge is printed; no uncertainty of k_cor is printed. The cross sections before this correction are not printed. In the differential tables the same k_cor stands at both polarisations of one charge: e⁻p, Tables 37 and 38, at Q² = 300, 500, 1000, 2000, 3000, 5000, 8000, 15000, 30000 GeV²: 1.493, 1.246, 1.071, 1.024, 1.027, 1.033, 1.049, 1.082, 1.195 in both; e⁺p, Tables 39 and 40, at Q² = 300 to 15000 GeV²: 1.408, 1.181, 1.043, 1.026, 1.030, 1.035, 1.049, 1.077 in both.
8. **Luminosity** (Section 5.6): "The luminosity is measured using elastic QED Compton events [39] with an uncertainty of 2.3%, of which 1.1% is from the uncertainty in the theoretical calculation of the elastic QED Compton process. In addition, there is a 1.5% normalisation uncertainty on each data taking period, originating from time-dependent corrections when extrapolating the QED Compton analysis to smaller datasets." Reader's arithmetic: √(2.3² + 1.5²) = 2.74590…%; times 66.5, 33.7, 17.3, 36.6 pb gives 1.826…, 0.925…, 0.475…, 1.005… pb, the printed lumi errors 1.8, 0.9, 0.5, 1.0 at the digit printed.
9. **H1PDF 2012**, used for items 1, 3, 7 and for the bin-centre corrections. An NLO QCD fit (Section 6: HERAFitter, QCDNUM v17.04, DGLAP in the MS-bar scheme, RT heavy-flavour scheme, "α_s(M²_Z)=0.1176"). Its inputs include the HERA II CC data of this paper at both polarisations (Table 10: "e⁻ CC L" 29 points, χ² 27; "e⁻ CC R" 28 points, χ² 16; "e⁺ CC L" 28 points, χ² 46; "e⁺ CC R" 29 points, χ² 40). In that fit the polarisations float: arXiv Eq. 20, JHEP (6.2): P_e^i = P_e^i·(1 ± δ^{Pi}) with δ^{Pi} = δ^i_unc·b^i_unc ⊕ γ^i_TPOL·b_TPOL ⊕ γ^i_LPOL·b_LPOL; fitted shifts (Table 9): b^{1(e⁺pL)}_unc 0.16, b^{2(e⁺pR)}_unc 0.19, b^{3(e⁻pL)}_unc −0.32, b^{4(e⁻pR)}_unc 0.50, b_TPOL 0.11, b_LPOL 0.11. The fit also sets normalisation factors (Table 11, "Total Normalisation"): HERA II e⁺ L 1.020, e⁺ R 1.042, e⁻ L 1.039, e⁻ R 1.043 (global 1.029 for all HERA II).

**Eq. 7 is a model expression, not a reading.** The paper calls the vanishing at P_e = +1 (e⁻) and P_e = −1 (e⁺) a statement "in the Standard Model (SM)" (Section 2.2).

**Results of Section 7.6 drawn from Table 12** (all THROUGH A MODEL): the straight-line fit; the two extrapolated values; the 95% CL limits "as derived according to [93]" (G.J. Feldman and R.D. Cousins, Phys. Rev. D 57 (1998) 3873); and "This result excludes the existence of charged currents involving right handed fermions mediated by a boson of mass M_W^R below 214 and 194 GeV at 95% CL respectively, assuming SM couplings and a light right handed ν_e."

**Comparison with the Standard Model expectation** (Section 7.6): "They agree within one standard deviation if the normalisation factors as determined from the QCD fit are applied."

---

## 7. The numbers the map asks about

| Number | As printed | Place | Mark |
|---|---|---|---|
| 66.5 pb | "66.5 ± 1.0_stat ± 1.8_syst ± 1.8_lumi", e⁻p, P_e = −25.8 ± 0.7 %, Q² > 400 GeV², y < 0.9 | Table 12 (arXiv PDF p.37, JHEP p.34) | THROUGH A MODEL (Section 6, items 1 to 9) |
| 33.7 pb | "33.7 ± 1.1_stat ± 0.9_syst ± 0.9_lumi", e⁻p, P_e = +36.0 ± 1.0 %, same range | Table 12 | THROUGH A MODEL |
| −0.258 | printed as "−25.8 ± 0.7" in percent | Table 1, Table 12 | THROUGH A MODEL (polarimeters, ref. [43], "luminosity weighted") |
| +0.360 | printed as "+36.0 ± 1.0" in percent | Table 1, Table 12 | THROUGH A MODEL |
| "Measured ratio ≈ 1.97" (the site's) | NOT PRINTED in the paper. Reader's arithmetic on the printed central values: 66.5/33.7 = 665/337 = 1.973293768545994065281899109792… The paper prints no correlation between the systematic errors of the two rows, so no uncertainty of this ratio can be formed from the paper alone. | none | not a reading of the paper |
| Eq. 7 | (1 ± P_e) · G_F²/(4πx) · [M_W²/(M_W²+Q²)]² · (Y₊W^±₂ ∓ Y₋xW^±₃ − y²W^±_L) · (1+Δ^weak_CC) | arXiv Eq. 7, JHEP Eq. (2.7), Section 2.2 | MODEL ("in the Standard Model (SM)") |
| Line fit, extrapolated, e⁻p | "σ^tot_CC(P_e=+1, e⁻p) = −1.3 ± 2.4_exp ± 1.5_lumi ± 1.2_pol pb" | Section 7.6 | THROUGH A MODEL |
| Line fit, extrapolated, e⁺p | "σ^tot_CC(P_e=−1, e⁺p) = −0.5 ± 1.3_exp ± 0.7_lumi ± 0.4_pol pb" | Section 7.6 | THROUGH A MODEL |

The site's formula "σ(P)/σ(0) = 1 − sP" and its premise "Neglecting electron mass" (map, INT-023, item 1) are not in the paper. The paper writes the factor (1 ± P_e) in Eq. 7 and says nothing of the electron mass there. The site's definition "P = (NR − NL)/(NR + NL)" has the same form as the paper's P_e (Section 3.3, quoted in Section 3 above).

Section 7.6, the fit, word for word: "A linear fit to the polarisation dependence of the measured cross sections is performed taking into account the correlated systematic uncertainties between the measurements and is also shown in figure 29. The fit is performed simultaneously to e⁻p and e⁺p data and yields a χ²=2.0 for two degrees of freedom. The result of the fit extrapolated to the point P_e=+1 for e⁻p and P_e=−1 for e⁺p scattering results in [the two values above], where the quoted errors correspond to the experimental, luminosity and polarisation related uncertainties. These extrapolated cross sections are consistent with the SM prediction of a vanishing cross section and correspond to an upper limit on σ^tot_CC(P_e=+1,e⁻p) and σ^tot_CC(P_e=−1,e⁺p) of 4.8 pb and 2.6 pb at 95% confidence level (CL), respectively, as derived according to [93]."

Figure 29 caption: "Dependence of the e±p CC cross sections on the longitudinal lepton beam polarisation P_e. The inner and outer error bars represent the statistical and total errors respectively. The uncertainties on the polarisation measurement are shown with horizontal error bars which are mostly smaller than the symbol size. The data are compared to the Standard Model expectation based on the H1PDF 2012 parametrisation (dark shaded band). The light shaded band corresponds to the resulting one standard deviation contour of a linear fit to the data shown as the central line." Legend (text layer): "H1 HERA I", "H1 HERA II" for each of e⁻p and e⁺p; "Linear Fit"; "Q² > 400 GeV²", "y < 0.9".

Section 8: "The polarisation dependence of the CC total cross section for Q² > 400 GeV² and y<0.9 is measured and compared to the unpolarised HERA I measurements. The data exhibit a linear scaling of the cross sections with P_e which is positive for e⁺p and negative for e⁻p scattering. The data are consistent with the absence of right handed weak currents."

---

## 8. What is independent of what

**The same events as Table 12 (cannot test it):**
- e⁻p, P_e = −25.8%: Table 17 (d²σ/dxdQ²) and Table 37 (dσ/dQ²). e⁻p, +36.0%: Tables 18, 38. e⁺p, −37.0%: Tables 19, 39. e⁺p, +32.5%: Tables 20, 40.
- HERA II at P_e = 0 (Tables 27, 28, 43, 44): the L and R sets taken together, "correcting for the residual polarisation effects" with H1PDF 2012 (Sections 5.5, 7.1.1).
- Combined HERA I+II CC (Tables 31, 32, 47, 48): contain the HERA II events.
- The line fit, its two extrapolated values, the limits 4.8 pb and 2.6 pb, and the M_W^R limits 214 and 194 GeV: all from the Table 12 rows.
- The polarised NC data (Tables 13 to 16, 33 to 36): different events (neutral current), but the same beams and the same polarisation values of Table 1.

**The two e⁻p rows the site uses (66.5 and 33.7 pb):** different events (two data sets, 104.4 and 47.3 pb⁻¹). Shared between them: the global luminosity normalisation, 2.3% (δ^{𝓛5}, Table 4); the correlated sources δ^{h2}, δ^{N3}, δ^{B1}, δ^{V3} (Table 4, rows "e⁻ CC L" and "e⁻ CC R"); the correlated polarimeter parts γ_LPOL and γ_TPOL (Table 5); one k⁻_cor = 1.070; one simulation; and H1PDF 2012, fitted to both. Separate: the 1.5% per-period normalisation (δ^{𝓛8} for e⁻ L, δ^{𝓛9} for e⁻ R), the uncorrelated polarisation part (δ^{P3}, δ^{P4}), the statistical errors.

**Readings in the paper with events independent of the two the site uses:**
1. e⁺p, P_e = (−37.0 ± 0.7)%: 17.3 ± 0.6_stat ± 0.6_syst ± 0.5_lumi pb (Table 12); 80.7 pb⁻¹.
2. e⁺p, P_e = (+32.5 ± 0.7)%: 36.6 ± 0.8_stat ± 1.2_syst ± 1.0_lumi pb (Table 12); 101.3 pb⁻¹.
   Opposite beam charge, other running periods, own k⁺_cor = 1.063. Still shared with the e⁻p rows: δ^{𝓛5} (2.3%), δ^{h2}, δ^{N3}, δ^{B1}, δ^{V3} (Table 4), γ_LPOL and γ_TPOL (Table 5), the simulation and H1PDF 2012.
3. e⁻p, P_e = 0, HERA I: 57.0 ± 2.2_stat ± 0.9_syst ± 1.0_lumi pb (Table 12; from ref. [4]).
4. e⁺p, P_e = 0, HERA I: 28.4 ± 0.8_stat ± 0.8_syst ± 0.4_lumi pb (Table 12; from ref. [4]).
   Other years (HERA I, "which ran from 1992 to 2000", footnote 2), unpolarised beams, a separate luminosity determination (Table 7 caption: "the luminosity measurements of HERA I (BH Theory) and HERA II (QEDC)"). Shared: "the same kinematic corrections" (k_cor from H1PDF 2012, which also fits HERA I data). The paper does not say which HERA I running periods give these two values.

The paper itself uses readings 1 to 4 in the same line fit as the two e⁻p HERA II rows (Section 7.6; see Section 9, item 4).

---

## 9. What the source does not say

1. **No ratio** of the two e⁻p totals, and **no correlation** between the systematic errors of the Table 12 rows. The site's "Measured ratio ≈ 1.97" is not in the paper, and its uncertainty cannot be formed from the paper alone.
2. **No numbers of events.** N and B are not printed for the totals or for any bin; only the statistical errors are.
3. **No cross section before k_cor** in the analysis phase space, and no uncertainty of k_cor.
4. **No parameters of the line fit.** Slopes, values at P_e = 0 and their uncertainties are not printed; only χ² = 2.0 "for two degrees of freedom" and the two extrapolated values. The paper does not list which Table 12 rows enter the fit. Reader's arithmetic only: six rows less four parameters (two straight lines) gives two; four rows less four gives zero. The fitted lines are drawn in Figure 29, whose values cannot be read from the text layer.
5. **No electron-mass statement** at Eq. 7, and no relation of the form σ(P)/σ(0) = 1 − sP; these are the site's.
6. **No HERA II unpolarised total.** The P_e = 0 rows of Table 12 are HERA I (ref. [4]).
7. **The size of the vertex-efficiency "adjustment factors"** and the size of the acceptance correction itself are not printed.
8. **The polarimeter analysis** is in ref. [43] (B. Sobloher et al., DESY 11-259, arXiv:1201.2894), not in this paper; this paper prints only its results and uncertainties.
9. **Whether Table 12 carries the QCD fit's normalisation factors** (Table 11) is not stated; the paper says the agreement with the SM expectation holds "if the normalisation factors as determined from the QCD fit are applied".
10. **Nothing on the lepton numbers r₋, r₊ or any anomaly condition** (map, INT-023, item 1); they are outside the paper's subject.
11. **No second pair from another experiment.** ZEUS is cited (ref. [94], H. Abramowicz et al., Eur. Phys. J. C70 (2010) 945) for comparable limits; no ZEUS numbers are printed.
12. **Which HERA II running periods are L and which R** is not stated; Table 2 names the periods "e⁺p 2003-2004", "e⁻p 2004-2005", "e⁻p 2006", "e⁺p 2006-2007" only for the NC trigger efficiency.

---

## 10. Answers to the questions in the task

1. **Eq. 7 and Table 12.** Eq. 7 (JHEP Eq. (2.7)) is d²σ^±_CC/dx dQ² = (1 ± P_e) G_F²/(4πx) [M_W²/(M_W²+Q²)]² (Y₊W^±₂ ∓ Y₋xW^±₃ − y²W^±_L)(1+Δ^weak_CC), the Standard Model form, linear in P_e and zero at P_e = +1 for e⁻ and −1 for e⁺ (Section 2.2). Table 12 (Section 7.6, copied whole in Section 4 above): e⁻p 66.5 ± 1.0_stat ± 1.8_syst ± 1.8_lumi pb at P_e = (−25.8 ± 0.7)%, 57.0 ± 2.2 ± 0.9 ± 1.0 pb at 0, 33.7 ± 1.1 ± 0.9 ± 0.9 pb at (+36.0 ± 1.0)%; e⁺p 17.3 ± 0.6 ± 0.6 ± 0.5 pb at (−37.0 ± 0.7)%, 28.4 ± 0.8 ± 0.8 ± 0.4 pb at 0, 36.6 ± 0.8 ± 1.2 ± 1.0 pb at (+32.5 ± 0.7)%; all for Q² > 400 GeV² and y < 0.9.
2. **The site's two numbers.** Yes: 66.5 pb and 33.7 pb are in Table 12 at those digits, for the e⁻ beam (HERA II, L and R sets), at P_e = −25.8% and +36.0% (the site's −0.258 and +0.360), both for Q² > 400 GeV² and y < 0.9. The site leaves out every uncertainty: ±1.0 stat ±1.8 syst ±1.8 lumi and ±1.1 stat ±0.9 syst ±0.9 lumi on the cross sections, ±0.7 and ±1.0 (percent) on the polarisations.
3. **Instrument and model.** The paper prints the luminosities (47.3, 104.4, 101.3, 80.7 pb⁻¹; QED Compton normalisation with 2.3% ⊕ 1.5%) and the polarisations (Table 1; LPOL and TPOL Compton polarimeters, δP/P = 2.0% and 1.9%, per-period parts in Table 5), but no event numbers (Section 5, Table 1, Table 2). Acceptance, background, efficiencies and QED corrections come from simulation (Djangoh, Pythia, Geant3, Heracles) "reweighted" with H1PDF 2012, whose sizes are printed only as uncertainties (Table 2); the extrapolation from the analysis phase space to Q² > 400 GeV², y < 0.9 is k⁻_cor = 1.070 and k⁺_cor = 1.063 from the SM expectation (Section 7.6).
4. **The line fit.** A straight-line fit in P_e, "performed simultaneously to e⁻p and e⁺p data", "taking into account the correlated systematic uncertainties", χ² = 2.0 for two degrees of freedom; extrapolated: σ^tot_CC(P_e=+1, e⁻p) = −1.3 ± 2.4_exp ± 1.5_lumi ± 1.2_pol pb and σ^tot_CC(P_e=−1, e⁺p) = −0.5 ± 1.3_exp ± 0.7_lumi ± 0.4_pol pb; 95% CL upper limits 4.8 pb and 2.6 pb (Section 7.6). It comes from "the measured cross sections" of Table 12; the paper does not list the rows or print the slopes; Figure 29 draws HERA I and HERA II points with the fit.
5. **Held-out candidates.** Independent events: the two e⁺p HERA II rows (17.3 pb at −37.0%, 36.6 pb at +32.5%) and the two HERA I unpolarised rows (57.0 pb e⁻p, 28.4 pb e⁺p), all in Table 12. All four share with the site's two rows the k_cor and simulation built on H1PDF 2012 (fitted to the CC L and R data themselves, Table 10); the e⁺p rows also share the 2.3% luminosity normalisation, four correlated systematic sources and the correlated polarimeter parts (Tables 4, 5). Tables 17, 18, 37, 38, 27, 43, 31, 47 and the line fit reuse the same e⁻p events and cannot serve.

---

## 11. Not read

- Tables 13 to 36, 41, 42, 45 to 52: only their captions and places (from `Tables.tex` and the PDF text layer); their rows were not read.
- The figures as images: this machine cannot view PDF pages as images. Of Figures 1 to 29, only the captions of Figures 7, 22 and 29 and the text-layer labels of Figures 7 and 29 were read. The plotted values of Figure 29 (the fit lines and the SM band) were not read.
- The JHEP version outside the parts listed in Section 2; the JHEP Table 2 (its text layer is out of order; Table 2 was read from the arXiv TeX).
- The author list and affiliations; the bibliography except entries [4], [39], [41], [42], [43], [93], [94].
- `tex\Appendix.tex`: in the archive but not part of the paper (its `\input` is commented out in `hiq2Final.tex`); not read.
- The cited papers themselves: ref. [4] (the HERA I values in Table 12), ref. [39] (luminosity), ref. [43] (polarimeter analysis), ref. [93] (limits).
