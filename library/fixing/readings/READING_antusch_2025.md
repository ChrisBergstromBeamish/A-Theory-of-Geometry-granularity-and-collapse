# Reading: Antusch, Hinze and Saad 2025, "Updated Running Quark and Lepton Parameters at Various Scales"

18 December 2026. A Claude reader, one source, under `fixing\BRIEF_source_reading.md`. It reports what the source says and where. It judges no theory.

## The source

- Authors: Stefan Antusch, Kevin Hinze (University of Basel), Shaikh Saad (Jožef Stefan Institute).
- Title: "Updated Running Quark and Lepton Parameters at Various Scales".
- Identifier: arXiv:2510.01312 (hep-ph), DOI 10.48550/arXiv.2510.01312 (arXiv-issued). Version 1: 1 October 2025. Version 2: 23 March 2026. The abstract page lists no later version. Its comment for version 2: "19 pages, 8 tables; typos are corrected; version accepted for publication in PRD". The abstract page gives no journal reference.
- Version read: 2, the one the site cites.

## How read

| File (under `readings\source_antusch_2025_untrusted\`) | Fetched from | Time (UTC) | sha256 |
|---|---|---|---|
| `abs_2510.01312.html` | https://arxiv.org/abs/2510.01312 | 2026-12-19T03:55:37Z | 45d8ab9b2d3d91b12b37957f7eaf419e603ddd380a00943c3f9154da6c926ec1 |
| `abs_2510.01312v2.html` | https://arxiv.org/abs/2510.01312v2 | 2026-12-19T03:55:38Z | ee447fde046f594f607070fb34728d7aad7d328cc8295bb1d321d36c8d2ebb90 |
| `eprint_2510.01312v2.bin` (gzip of a tar) | https://arxiv.org/e-print/2510.01312v2 (served from /src/2510.01312v2) | 2026-12-19T03:55:56Z | 9115cca96a3b0042e8ec6e2b2401eaea6c9899b7ca3b7f6f3d4e6e8b37b8c1c7 |
| `tex_v2/main.tex` (unpacked from it) | same | same | 8dfba104a1f2f26e4ff665a25877752cab8213e2ca11adb84837b2f71626f98e |
| `tex_v2/main.bbl` | same | same | debc224d2091d7112c81ecfdba99b2d4a4fb15be224de84763e77030907e0760 |
| `arxiv_2510.01312v2.pdf` | https://arxiv.org/pdf/2510.01312v2 | 2026-12-19T03:55:58Z | 64e1d141cdfb2bcd3f45efe0b16e3ebdfa6130fd27f361d14353ecbb96d2aabd |
| `arxiv_2510.01312v2_layout.txt` (made with `pdftotext -layout` from the PDF) | made here | 2026-12-19 | 02e4a0096cce80ffc914ca8827fd985d81962a51087915546f2f00503ac69a54 |
| `eprint_2510.01312v1.bin` | https://arxiv.org/e-print/2510.01312v1 (served from /src/2510.01312v1) | 2026-12-19T03:59:55Z | 08892e92c7cbd5610e4701586926136e9afb0a5d1240a7e81b864525bc4541e0 |
| `tex_v1/main.tex` (unpacked from it) | same | same | df1ced12ddd5da64eb69b8ad1ea45dbef9537a43598789773ef258112ebfec0c |

- Read in full: `tex_v2/main.tex` (736 lines: abstract, sections 1 to 5, Tables 1 to 8), and the `main.bbl` entries of the references named below.
- The PDF's text layer: used only to find which page holds which table, and to check Table 2 digit by digit against the TeX. Every digit of Table 2 agrees. Table 2 is on PDF page 14, and the printed page number at its foot is "- 13 -". So the site's "Table 2, p. 13" (4.1) and "#page=14" (`Inputs.json`) name the same page (TO_FIX D-21).
- Version 1: compared with version 2 by a line diff of the two `main.tex` files (see "Version 1 and version 2" below).
- The TeX holds no figures. Every number below comes from the TeX source, not from a scan.
- References to "line" are lines of `tex_v2/main.tex`.

## What was done

The source runs no instrument. It takes values compiled by other groups and computes running parameters from them. In its own words:

1. Inputs. Section 2, l.94: "Let us first discuss the 15 low-scale input parameters. These are the top quark pole mass $M_t$, the Higgs boson pole mass $M_h$, three charged lepton pole masses $M_\tau$, $M_\mu$, $M_e$, and the $Z$ boson Breit-Wigner mass $M_Z^\text{BW}$. Additionally, there are five light quark running masses $m_b(m_b)$, $m_c(m_c)$, $m_s(2\,\text{GeV})$, $m_d(2\,\text{GeV})$, $m_u(2\,\text{GeV})$, the Fermi constant $G_F$, the 5-quark QCD coupling $\alpha_s^{(5)}(M_Z)$ ..., the fine structure constant $\alpha_0$ and the hadronic correction parameter $\Delta\alpha_\text{had}^{(5)}(M_Z)$." The values for Table 2 are "the **2024 PDG** data" (l.128 to 160; the reference is Particle Data Group, S. Navas et al., Phys. Rev. D 110, 030001 (2024)), with the footnote (l.128): "For all quark masses except that of the top quark pole mass, which are reported at 90\% confidence level, the corresponding errors are rescaled to their $1\sigma$ values."
2. From the inputs to the Z mass. l.167 to 169: "To compute the RG running of these input parameters up to the $M_Z$-scale and to convert them into the parameters of the SM ($y_u$, ..., $g_1$, $g_2$, $g_3$, $\lambda$, and $v$) in the $\overline{\text{MS}}$ renormalization scheme ..., we use \texttt{SMDR} [Martin and Robertson, Phys. Rev. D 100, 073004 (2019)], a software library written in C. In addition to the QCD contributions to the RG running and matching, which are implemented in the \texttt{Mathematica} code \texttt{RunDec} ... (and C code \texttt{CRunDec} ...) and were used in Ref. [Antusch and Maurer 2013], \texttt{SMDR} also handles the 2-loop pure electroweak (EW) and mixed QCD/EW contributions to the running and matching." The footnote to l.167: "we use the GUT normalization for the gauge coupling $g_1$, i.e. $g_1^2=5/3g^{\prime 2}$."
3. The uncertainty method. l.171: "using the low-scale PDG inputs and sampling over 100,000 points with assumed Gaussian errors, we obtain the following SM parameters along with their $1\sigma$ uncertainties, namely, the highest posterior density (HPD) intervals, at the $M_Z$-scale in the $\overline{\text{MS}}$ renormalization scheme."
4. The mixing. l.209 to 230: "For the Cabibbo–Kobayashi–Maskawa (CKM) mixing parameters we use the updated UTfit 2023 results [UTfit Collaboration, M. Bona et al., Rend. Lincei Sci. Fis. Nat. 34 (2023) 37, arXiv:2212.03894] as input" ... "We use these input values of the quark mixing parameters at the $M_Z$-scale."
5. From the Z mass upward. l.233 to 241: "we consider the following parameterization of the SM Yukawa coupling matrices: $Y_u=\textrm{diag}(y_u,y_c,y_t)$, $Y_d=V_\textrm{CKM}^\dagger(\theta_{12},\theta_{13},\theta_{23},\delta)\,\textrm{diag}(y_d,y_s,y_b)$, $Y_e=\textrm{diag}(y_e,y_\mu,y_\tau)$. To incorporate the two-loop renormalization group equation (RGE) running from $M_Z$ up to higher scales, we use the \texttt{Mathematica} package \texttt{REAP} [Antusch et al., JHEP 03 (2005) 024]. As before, by sampling over 100,000 points and assuming Gaussian errors, the results for the SM running parameters in the $\overline{\text{MS}}$ renormalization scheme are presented in Tables 1 and 2, corresponding to the 2022 and 2024 PDG data, respectively."
6. The authors' choices, as written: the 2024 PDG edition (and the 2022 edition for Table 1); UTfit 2023 for the mixing, taken as the values at M_Z; the errors of the quark masses other than the top pole mass divided down from 90 per cent to 1σ; Gaussian sampling of 100,000 points; HPD intervals; the GUT normalization of g_1; the benchmark scales. l.241: "For the convenience of model builders, we provide the running parameters at several benchmark scales". The paper does not single out 1 TeV.

## What an instrument registered

Nothing in the source. It reports no reading of any instrument. Its 15 inputs and the mixing inputs are values compiled by the Particle Data Group and by UTfit (see "Where the trail leaves the paper" below).

## What came through a model

Every number of Table 2. The chain, in the source's words: 2024 PDG inputs (l.128 to 160) → SMDR with RunDec/CRunDec ("RG running and matching", QCD plus "2-loop pure electroweak (EW) and mixed QCD/EW contributions") to MS-bar parameters at M_Z, sampled at 100,000 points (l.167 to 206) → UTfit 2023 mixing values taken at M_Z (l.209 to 230) → "two-loop renormalization group equation (RGE) running from $M_Z$ up to higher scales" with REAP, sampled at 100,000 points (l.241) → Table 2.

The inputs for Table 2 (2024 PDG; l.130 to 159), as printed:

| Input | Value as printed |
|---|---|
| M_t (top quark pole mass) | 172.4 ± 0.7 GeV |
| M_h | 125.20 ± 0.11 GeV |
| M_Z^BW | 91.1880 ± 0.0020 GeV |
| m_b(m_b) | 4.183 ± 0.004 GeV |
| m_c(m_c) | 1.2730 ± 0.0028 GeV |
| m_s(2 GeV) | 93.5 ± 0.5 MeV |
| m_d(2 GeV) | 4.70 ± 0.04 MeV |
| m_u(2 GeV) | 2.16 ± 0.04 MeV |
| M_τ | 1776.93 ± 0.09 MeV |
| M_μ | 105.6583755 ± 0.0000023 MeV |
| M_e | 0.51099895000 ± 0.00000000015 MeV |
| G_F | (1.1663788 ± 0.0000006) × 10⁻⁵, unit printed "GeV^2" |
| α_0⁻¹ | 137.035999178 ± 0.000000008 |
| α_s^(5)(M_Z) | 0.1180 ± 0.0009 |
| Δα_had^(5)(M_Z) | 0.02783 ± 0.00006 |

The mixing inputs (UTfit 2023; l.211 to 228): sin θ12 = 0.2251 ± 0.0008, sin θ23 = 0.04193 ± 0.00041, sin θ13 = 0.00370 ± 0.00008, δ = 1.139 ± 0.023; "They correspond to" θ12 = 0.2270 ± 0.0008, θ23 = (4.194 ± 0.041) × 10⁻², θ13 = (3.70 ± 0.08) × 10⁻³; "the Jarlskog invariant ... is reported to be" J = (3.09 ± 0.07) × 10⁻⁵.

The intermediate values at M_Z, 2024 inputs (eq. MZ2024, l.191 to 207): g_1 = 0.461228 ± 0.000026, g_2 = 0.65096 ± 0.00004, g_3 = 1.2123 ± 0.0046; y_u = (7.04 ± 0.15) × 10⁻⁶, y_d = (1.54 ± 0.02) × 10⁻⁵, y_s = (3.06 ± 0.04) × 10⁻⁴, y_c = (3.56 ± 0.06) × 10⁻³, y_b = (1.630 ± 0.009) × 10⁻², y_t = 0.967 ± 0.004; y_e = (2.77713 ± 0.00036) × 10⁻⁶, y_μ = (5.85042 ± 0.00075) × 10⁻⁴, y_τ = (0.99378 ± 0.00014) × 10⁻²; λ = 0.55853 ± 0.00157; v = 248.401 ± 0.032 GeV; "The Higgs vacuum expectation value at $\mu = M_t$ is now given by $v=246.604$ GeV."

What the source does not state about the model: the QCD loop order of the running and matching below M_Z (only "the QCD contributions ... implemented in ... RunDec"); the quark thresholds and their scales below M_Z; how the top quark is treated in the running between M_Z and M_t; the size of any correction. The particle content above M_Z is the Standard Model's: section 2 is "SM running parameters", and the running is "within the SM framework" (l.84). On uncertainties beyond the inputs' (section 4.6, l.506): "beyond the purely parametric uncertainties -- arising directly from uncertainties in input values such as the PDG parameters -- additional theoretical uncertainties exist that are are inherently model-dependent. Examples are corrections at higher loop orders, effects from unconsidered higher-dimensional operators [SOURCE TERM], or from a more refined treatment of threshold corrections. Since the size of such uncertainties depends on the details of the underlying model, and the analysis of specific flavour models lies outside the scope of this study, we cannot provide estimates for them here."

## Table 2, whole

Caption (l.592): "Running SM parameters and 1$\sigma$ HPD intervals in the $\overline{\text{MS}}$ renormalization scheme using the **2024 PDG** data as input." Every entry is "central ± half-width of the 1σ HPD interval". Pure numbers. The source prints no unit for the angles or δ.

Upper half (l.566 to 575):

| SM Quantity | μ = 1 TeV | μ = 3 TeV | μ = 10 TeV | μ = 100 TeV |
|---|---|---|---|---|
| y_u/10⁻⁶ | 6.15 ± 0.14 | 5.84 ± 0.13 | 5.54 ± 0.13 | 5.07 ± 0.12 |
| y_d/10⁻⁵ | 1.35 ± 0.02 | 1.28 ± 0.02 | 1.22 ± 0.02 | 1.12 ± 0.02 |
| y_s/10⁻⁴ | 2.68 ± 0.03 | 2.54 ± 0.03 | 2.42 ± 0.03 | 2.22 ± 0.03 |
| y_c/10⁻³ | 3.11 ± 0.05 | 2.95 ± 0.05 | 2.80 ± 0.05 | 2.57 ± 0.05 |
| y_b/10⁻² | 1.401 ± 0.009 | 1.321 ± 0.009 | 1.246 ± 0.009 | 1.130 ± 0.008 |
| y_t | 0.8616 ± 0.0043 | 0.8242 ± 0.0043 | 0.7880 ± 0.0044 | 0.7309 ± 0.0046 |
| θ12 | 0.22704 ± 0.00082 | 0.22705 ± 0.00082 | 0.22705 ± 0.00082 | 0.22705 ± 0.00082 |
| θ23/10⁻² | 4.275 ± 0.042 | 4.307 ± 0.042 | 4.339 ± 0.042 | 4.394 ± 0.043 |
| θ13/10⁻³ | 3.77 ± 0.08 | 3.80 ± 0.08 | 3.83 ± 0.08 | 3.88 ± 0.08 |
| δ | 1.139 ± 0.023 | 1.139 ± 0.023 | 1.139 ± 0.023 | 1.139 ± 0.023 |
| J/10⁻⁵ | 3.23 ± 0.08 | 3.28 ± 0.08 | 3.33 ± 0.09 | 3.41 ± 0.09 |
| y_e/10⁻⁶ | 2.8227 ± 0.0006 | 2.8402 ± 0.0014 | 2.8492 ± 0.0015 | 2.8637 ± 0.0024 |
| y_μ/10⁻⁴ | 5.9465 ± 0.0013 | 5.9833 ± 0.0030 | 6.0022 ± 0.0032 | 6.0327 ± 0.0050 |
| y_τ/10⁻² | 1.0101 ± 0.0002 | 1.0163 ± 0.0005 | 1.0196 ± 0.0005 | 1.0248 ± 0.0008 |
| g_3 | 1.0583 ± 0.0030 | 1.0049 ± 0.0026 | 0.9547 ± 0.0022 | 0.8767 ± 0.0017 |
| g_2 | 0.63811 ± 0.00003 | 0.63246 ± 0.00003 | 0.62644 ± 0.00003 | 0.61539 ± 0.00003 |
| g_1 | 0.467453 ± 0.000027 | 0.470394 ± 0.000027 | 0.473681 ± 0.000028 | 0.480166 ± 0.000029 |

Lower half (l.581 to 590):

| SM Quantity | μ = 10⁷ GeV | μ = 10⁹ GeV | μ = 10¹² GeV | μ = 10¹⁶ GeV |
|---|---|---|---|---|
| y_u/10⁻⁶ | 4.39 ± 0.10 | 3.90 ± 0.09 | 3.37 ± 0.08 | 2.87 ± 0.07 |
| y_d/10⁻⁵ | 0.97 ± 0.01 | 0.87 ± 0.01 | 0.75 ± 0.01 | 0.65 ± 0.01 |
| y_s/10⁻⁴ | 1.93 ± 0.03 | 1.72 ± 0.02 | 1.50 ± 0.02 | 1.29 ± 0.02 |
| y_c/10⁻³ | 2.22 ± 0.04 | 1.98 ± 0.04 | 1.71 ± 0.03 | 1.45 ± 0.03 |
| y_b/10⁻² | 0.961 ± 0.008 | 0.844 ± 0.007 | 0.719 ± 0.006 | 0.606 ± 0.006 |
| y_t | 0.6462 ± 0.0047 | 0.5838 ± 0.0048 | 0.5138 ± 0.0048 | 0.4454 ± 0.0048 |
| θ12 | 0.22706 ± 0.00082 | 0.22706 ± 0.00082 | 0.22707 ± 0.00082 | 0.22708 ± 0.00082 |
| θ23/10⁻² | 4.486 ± 0.044 | 4.560 ± 0.045 | 4.650 ± 0.046 | 4.743 ± 0.047 |
| θ13/10⁻³ | 3.96 ± 0.09 | 4.03 ± 0.09 | 4.11 ± 0.09 | 4.19 ± 0.09 |
| δ | 1.139 ± 0.023 | 1.139 ± 0.023 | 1.139 ± 0.023 | 1.139 ± 0.023 |
| J/10⁻⁵ | 3.56 ± 0.09 | 3.68 ± 0.10 | 3.83 ± 0.10 | 3.98 ± 0.10 |
| y_e/10⁻⁶ | 2.8681 ± 0.0039 | 2.8508 ± 0.0054 | 2.7978 ± 0.0072 | 2.6935 ± 0.0091 |
| y_μ/10⁻⁴ | 6.0421 ± 0.0083 | 6.0056 ± 0.0113 | 5.8939 ± 0.0152 | 5.6745 ± 0.0192 |
| y_τ/10⁻² | 1.0264 ± 0.0014 | 1.0201 ± 0.0019 | 1.0012 ± 0.0026 | 0.9639 ± 0.0033 |
| g_3 | 0.7649 ± 0.0011 | 0.6872 ± 0.0008 | 0.6052 ± 0.0006 | 0.5310 ± 0.0004 |
| g_2 | 0.59493 ± 0.00003 | 0.57639 ± 0.00002 | 0.55157 ± 0.00002 | 0.52296 ± 0.00002 |
| g_1 | 0.493977 ± 0.000032 | 0.509051 ± 0.000035 | 0.534498 ± 0.000040 | 0.575240 ± 0.000050 |

One printed fact the source does not discuss: Table 1 (the 2022 inputs, l.534 and 535) prints the same 1 TeV angles (θ12 0.22704, θ23/10⁻² 4.275, θ13/10⁻³ 3.77, δ 1.139) with J/10⁻⁵ = "3.09" at 1 TeV, while Table 2 prints "3.23" at 1 TeV. Both tables print 3.28 at 3 TeV. The M_Z input is J = (3.09 ± 0.07) × 10⁻⁵ (l.228). The source does not say how J is computed at each scale. My arithmetic, using the site's formula c12c23c13²s12s23s13 sin δ (the source prints no such formula): the Table 2 central angles at 1 TeV give 3.206298095038247 × 10⁻⁵; the M_Z UTfit sines give 3.087532321581627 × 10⁻⁵.

## Version 1 and version 2

There is no version later than 2. Version 2 changes Table 2 only in the 3 TeV column of the charged leptons. Version 1 printed y_e/10⁻⁶ "12.4685 ± 0.1753", y_μ/10⁻⁴ "2.4778 ± 0.0296" and y_τ/10⁻² "1.3200 ± 0.0086". Version 2 prints 2.8402 ± 0.0014, 5.9833 ± 0.0030 and 1.0163 ± 0.0005. Table 1 has the matching correction at 3 TeV. The 1 TeV column that the site uses is identical, digit for digit, in both versions. Version 2 also corrects the units of m_d and m_u in the 2024 inputs from "GeV" to "MeV", and the M_Z angle θ12 from "0.2251" to "0.2270". It adds the paragraph on the 2022 and 2024 inputs (l.162 and 163) and section 4.6 on theoretical uncertainties, and adds a "±" missing in Table 8.

## The numbers the map asks about

All are from Table 2, first column (μ = 1 TeV, 2024 PDG inputs, MS-bar). All are THROUGH A MODEL: SMDR/RunDec running and matching to M_Z, then two-loop Standard Model RGE running with REAP to 1 TeV, with Gaussian sampling and HPD intervals.

| Map item | Table 2, as printed | Site (O-072 and pages) | Difference |
|---|---|---|---|
| u | y_u/10⁻⁶ 6.15 ± 0.14 | X 6.15 ± 0.14 (4.1, 4.4); 6.15 (4.6, 4.2 none, Inputs.json 6.15e-06) | none in 4.1/4.4; ± dropped in 4.6 and Inputs.json |
| c | y_c/10⁻³ 3.11 ± 0.05 | 3,110 ± 50; 3110 (4.6); 0.00311 (Inputs.json) | the same; ± dropped in 4.2, 4.6, Inputs.json |
| t | y_t 0.8616 ± 0.0043 | 861,600 ± 4,300; 861600 (4.6); 0.8616 | the same; ± dropped in 4.2, 4.6, Inputs.json |
| d | y_d/10⁻⁵ 1.35 ± 0.02 | 13.5 ± 0.2; 13.5; 1.35e-05 | the same; ± dropped in 4.6, Inputs.json |
| s | y_s/10⁻⁴ 2.68 ± 0.03 | 268 ± 3; 268; 0.000268 | the same; ± dropped in 4.2, 4.6, Inputs.json |
| b | y_b/10⁻² 1.401 ± 0.009 | 14,010 ± 90; 14010; 0.01401 | the same; ± dropped in 4.2, 4.6, Inputs.json |
| e | y_e/10⁻⁶ 2.8227 ± 0.0006 | 10⁶Y_e entry 2.8227; 2.8227e-06 | ± 0.0006 dropped everywhere; O-072 says "not stated on file" |
| μ | y_μ/10⁻⁴ 5.9465 ± 0.0013 | 594.65; 0.00059465 | ± 0.0013 (that is ± 0.13 in 10⁶ units) dropped |
| τ | y_τ/10⁻² 1.0101 ± 0.0002 | 10101; 0.010101 | ± 0.0002 (± 2 in 10⁶ units) dropped |
| θ12 | 0.22704 ± 0.00082 | 0.22704 ± 0.00082 (4.4); 0.22704 | the same; ± dropped in Inputs.json |
| θ23 | θ23/10⁻² 4.275 ± 0.042 | 0.04275 ± 0.00042 | the same; ± dropped in Inputs.json |
| θ13 | θ13/10⁻³ 3.77 ± 0.08 | 0.00377 ± 0.00008 | the same; ± dropped in Inputs.json |
| δ | 1.139 ± 0.023 | 1.139 ± 0.023 | the same; ± dropped in Inputs.json |
| J | J/10⁻⁵ 3.23 ± 0.08 | "(3.23 ± 0.08) × 10 −5" (4.4) | the same; not in Inputs.json |
| g_3 | 1.0583 ± 0.0030 | "g ₛ = 1.0583"; g3 1.0583 | ± dropped; the site renames g_3 as gₛ |
| g_2 | 0.63811 ± 0.00003 | "g = 0.63811"; g2 0.63811 | ± dropped; renamed g |
| g_1 | 0.467453 ± 0.000027 | "g ′ = √(3/5) × 0.467453"; g1_GUT 0.467453; g_Y 0.36208753682693917 | ± dropped. √(3/5) agrees with the source's "g_1^2=5/3g'^2" (l.167 footnote). My arithmetic: √(3/5) × 0.467453 = 0.3620875368269391290…, so Inputs.json's g_Y agrees to its printed digits |
| Y_d form | "$Y_d=V_\textrm{CKM}^\dagger(\theta_{12},\theta_{13},\theta_{23},\delta)\,\textrm{diag}(y_d,y_s,y_b)$" (l.237) | 4.6: "10⁶ Y d = V CKM diag(13.5, 268, 14010)" | the source has V_CKM^†, the site V_CKM. The source does not print the Lagrangian term that says which side of Y_d acts on the left-handed quarks, so this reading cannot say whether the two name the same matrix |
| page | Table 2 on PDF page 14, printed "- 13 -" | "p. 13" (4.1), "#page=14" (Inputs.json, 4.2, 4.4, 4.6) | none: the same page |

No central value the site prints differs from Table 2. The site rescales by 10⁶ exactly and does not round any central value. The differences are the dropped uncertainties (Inputs.json drops all of them; 4.2 and 4.6 print central values only; the lepton and coupling uncertainties are dropped everywhere), the renaming of g_3 and g_2, and V_CKM against V_CKM^†. Rounding enters only after the table: 4.1 rounds the ratios 505.6910569… and 140,097.5609756… to 506 and 140,098 (my arithmetic: 3110/6.15 = 505.6910569105691…, 861600/6.15 = 140097.5609756097…).

## Where the trail leaves the paper (two rows)

**The up quark.** Table 2's y_u/10⁻⁶ = 6.15 ± 0.14 at 1 TeV comes by REAP two-loop running (l.241) from y_u = (7.04 ± 0.15) × 10⁻⁶ at M_Z (l.195). That comes by SMDR/RunDec (l.167 to 171) from m_u(2 GeV) = 2.16 ± 0.04 MeV, together with the other 14 inputs, among them α_s^(5)(M_Z) = 0.1180 ± 0.0009. The trail leaves the paper at its citation of the 2024 Particle Data Group. The paper says only that the 2024 determinations "feature significantly smaller uncertainties, resulting from a reduced estimate of systematic errors compared to the more conservative treatment in the 2022 analysis" (abstract, l.67).

What stands there, from the Particle Data Group's 2026 database on disk (read only; it holds the values of every edition, but only the 2026 list of single entries):
- Node Q123UM "u-QUARK MASS". Edition 2024: "2.16+-0.07" MeV, value type V ("not from direct measurement, but evaluated from measurements of related quantities"), confidence level 90. Also an average of type AC, "2.16+-0.04" (value 2.155880967974502, error 0.04049610475745949, scale factor 1.15706). The AC value is identical at every digit the database holds in 2024, 2025 and 2026, and no entry in the list carries a change bar.
- Entries used in the average (all marked "MSbar MASS"): BAZAVOV 2018 (lattice) "2.130 +-0.041"; FODOR 2016 (lattice) "2.27 +-0.06 +-0.06"; CARRASCO 2014 (lattice) "2.36 +-0.24"; BLUM 2010 (lattice) "2.24 +-0.10 +-0.34"; MCNEILE 2010 (lattice) "2.01 +-0.14"; DOMINGUEZ 2019 (technique THEO, "QCD finite energy sum rule") "2.6 +-0.4" MeV. Nine further entries are listed but not used.
- The Group's note: "The ratios mass(u)/mass(d) and mass(s)/mass(d) are extracted from pion and kaon masses using chiral symmetry."
- So the thing at that point is an evaluation over lattice QCD computations and one sum-rule calculation. Their inputs are hadron rest energies. No reading of an instrument registers an up quark.
- The paper's ± 0.04 equals both the AC row and the 90 per cent value divided down. My arithmetic: 0.07/1.6448536269514722 = 0.042556978233823844. The digits cannot tell which route was taken; the paper's footnote says "rescaled".

**The top quark.** Table 2's y_t = 0.8616 ± 0.0043 comes by REAP from y_t = 0.967 ± 0.004 at M_Z (l.200). That comes by SMDR from "the top quark pole mass" M_t = 172.4 ± 0.7 GeV (l.130), not rescaled (footnote, l.128). The trail leaves the paper at the same PDG citation. The paper does not say which of the Group's top-mass rows it took.

From the database:
- The 2024 row whose digits match is Q007TP4 "t-Quark Pole Mass from Cross-Section Measurements": "172.4+-0.7" GeV, type AC (value 172.3523553288312, +0.6752618288606228, −0.6432013333753764). It is not Q007TP "t-Quark Mass (Direct Measurements)", which is "172.57+-0.29" in 2024. The match is mine, by digits; the 2022 inputs match the same row ("172.5+-0.7").
- The 2026 list behind Q007TP4 (2026 value "172.1+-0.6") has eight entries used. AAD 2025BI carries a change bar (new since 2025-09-01), so it was not behind the 2024 value. The other seven are AAD 2023AY, TUMASYAN 2023R, AAD 2020Q, AAD 2019G, SIRUNYAN 2017W, ABAZOV 2016F and AAD 2015BW. The database does not hold the 2024 list separately.
- Each entry is a collider measurement of a top-pair production cross section (ATLAS or CMS at 7, 8 and 13 TeV; D0 at 1.96 TeV), compared with a QCD prediction. Footnotes: "The pole mass is obtained from the inclusive cross section measurement and the NNLO prediction." (SIRUNYAN 2017W); "The result is obtained from the combined inclusive cross section measurements and the NNLO+NNLL predictions fixing alpha(s)(mass(Z)) = 0.118." (AAD 2023AY); "The unfolded parton-level distribution is compared with the NLO QCD prediction." (TUMASYAN 2023R).
- So the thing at that point is a mass parameter obtained by comparing a measured cross section with a QCD calculation. Instruments registered collision events and their products; the mass itself comes through the calculation.

## What is independent of what

- All entries of Table 2 come from one calculation: the same 15 inputs, sampled together ("sampling over 100,000 points with assumed Gaussian errors", l.171 and l.241), the same codes and the same two-loop running. Up-type and down-type entries share α_s^(5)(M_Z), M_Z, G_F, α_0, Δα_had, M_h and M_t (y_t enters the running of every Yukawa value; the source does not print the equations). Each entry's ± is its own marginal HPD interval. The source prints no correlation between entries.
- Their separate inputs are separate rows of the Group (m_u, m_c, M_t against m_d, m_s, m_b). In the 2026 database, however, the six entries used for m_u (Q123UM) are exactly the six used for m_d (Q123DM): BAZAVOV 2018, BLUM 2010, CARRASCO 2014, DOMINGUEZ 2019, FODOR 2016, MCNEILE 2010. BAZAVOV 2018 ("Up-, down-, strange-, charm-, and bottom-quark masses from four-flavor lattice QCD") is also used for m_s, m_c and m_b, and CARRASCO 2014 for m_s and m_c.
- The source says that the running acts nearly alike on ratios. On the double ratio (y_μ/y_s)(y_d/y_e) (l.398): "It is highly stable under RG running and threshold corrections". On arctan(√(y_d/y_s)) (l.429): "which is again highly stable under RG running".
- The CKM angles of Table 2 come from UTfit, not from the Group's masses. J at 1 TeV is printed by the source beside the angles; the source does not say whether it is computed from them.

## What the source does not say

Each item below is something the map's blocks or the site need that the source does not give:
- Any reading of an instrument for any entry.
- The QCD loop order below M_Z, the thresholds and the scales at which they are crossed, or how the top quark is treated between M_Z and M_t.
- Correlations between the entries, which a test of one sector against the other would need.
- Any estimate of the theoretical uncertainty: "we cannot provide estimates for them here" (l.506).
- A unit for the angles. The source's M_Z pair "sin θ12 = 0.2251" ↔ "θ12 = 0.2270" fits radians (my arithmetic: arcsin 0.2251 = 0.22704566899606143), but the source does not say radians.
- Which PDG row the top mass was taken from.
- How J is obtained at each scale, or why Table 1 and Table 2 differ at 1 TeV with the same angles.
- Any physical meaning for the ratios 506 and 140,098, or any reason to prefer 1 TeV over the other seven scales.
- A rest energy obtained from a Yukawa value.
- The relation between its g_3(M_Z) = 1.2123 ± 0.0046 (MS-bar) and its input α_s^(5)(M_Z) = 0.1180. Site 4.5's "g s = √(4πα s) ≈ 1.218" comes from the same α_s; the source prints no such formula.
- Agreement with the site's G_F: the source's G_F is "1.1663788 ± 0.0000006" × 10⁻⁵ (2024), while site 4.5 uses "1.1663785(6) × 10⁻⁵ GeV⁻²" (PDG 2026).

## Answers to the five questions

1. **Table 2 and the site.** Table 2 (l.562 to 593; PDF p. 14, printed p. 13) gives 17 MS-bar quantities at 8 scales, each with a 1σ HPD half-width, from the 2024 PDG inputs; it is copied whole above. Every central value the site prints from it matches at every digit. The site drops the uncertainties: all of them in Inputs.json, all of them in 4.2 and 4.6, and those of the leptons and couplings everywhere. The site also renames g_3 and g_2, writes V_CKM where the source writes V_CKM^†, and rounds the up ratios to 506 and 140,098.
2. **How Table 2 is obtained.** The inputs are 15 values from the 2024 PDG (l.128 to 160), with the quark errors other than the top's divided down from 90 per cent to 1σ, and the mixing from UTfit 2023 taken at M_Z (l.209 to 230). SMDR with RunDec/CRunDec converts them to MS-bar parameters at M_Z: QCD running and matching, plus "2-loop pure electroweak (EW) and mixed QCD/EW contributions" (l.167 to 169). REAP then runs them with "two-loop" Standard Model RGEs from M_Z up (l.241). Both steps sample 100,000 Gaussian points and quote HPD intervals. The QCD loop order and the thresholds below M_Z are not stated.
3. **What in Table 2 is an instrument reading.** None of it. The up value leaves the paper at the PDG's m_u(2 GeV) = 2.16 MeV, which in the PDG database is an evaluation of lattice QCD computations and a sum-rule calculation that take hadron masses as inputs. The top value leaves at M_t = 172.4 ± 0.7 GeV, whose digits match the PDG's "t-Quark Pole Mass from Cross-Section Measurements": measured collider cross sections compared with NLO or NNLO QCD predictions. The paper names neither route.
4. **Are up and down separate.** They are not separate. They come out of one sampled calculation with shared inputs (α_s^(5)(M_Z) = 0.1180 ± 0.0009, M_t, M_Z, G_F and others; l.94, l.171, l.241) and the same running. The source gives no correlations, and it calls within-sector ratios "highly stable under RG running" (l.398, l.429). In the PDG database, m_u and m_d rest on the same six determinations. The down values are held out of the site's fit, but they are not independent of the up values.
5. **What the paper does not say that the site says or implies.** See the side-by-side list below.

### Question 5, side by side

| Site or inventory | The source |
|---|---|
| O-072, column "What was measured (quoted)": "Running Yukawa parameters in the modified minimal subtraction scheme at 1 TeV" | "Running SM parameters and 1σ HPD intervals in the $\overline{\text{MS}}$ renormalization scheme using the **2024 PDG** data as input" (l.592); "The evolved values" (l.67). It never calls them measured or observed. |
| O-072 Kind: "two-loop Standard Model evolution above the Z scale" (Six-Quarks) | It is right about the part above M_Z (l.241), but leaves out the step below M_Z: "we use \texttt{SMDR} ..." with RunDec QCD running and matching (l.167 to 169). |
| O-072 Uncertainty: "not stated on file for the lepton values and the gauge couplings" | Stated: y_e ± 0.0006, y_μ ± 0.0013, y_τ ± 0.0002 (scaled units), g_3 ± 0.0030, g_2 ± 0.00003, g_1 ± 0.000027 (l.573 and 574). |
| O-072 Unit: "the angles in radians" | No unit printed. |
| 4.6: "10⁶ Y d = V CKM diag(13.5, 268, 14010)" | "$Y_d=V_\textrm{CKM}^\dagger(\ldots)\,\textrm{diag}(y_d,y_s,y_b)$" (l.237). |
| 4.6: "g ₛ = 1.0583, g = 0.63811 and g ′ = √(3/5) × 0.467453" | g_3, g_2, g_1 with "$g_1^2=5/3g^{\prime 2}$" (l.167 footnote); g′ itself is not printed. |
| 4.4: "the six positive singular values y q of the two Standard Model quark Yukawa matrices" | It parameterizes Y_u = diag(...) and Y_d = V_CKM^† diag(...) (l.235 to 237); the words "singular values" do not appear. |
| 4.4: "The familiar rounded values 1, 506 and 140,098 come from the running couplings at the chosen scale." | No ratios are printed, and 1 TeV is one of eight "benchmark scales" chosen "For the convenience of model builders" (l.241). At 10¹⁶ GeV it prints y_t 0.4454 and y_u/10⁻⁶ 2.87. |
| 4.4: "Table 2 separately reports J = (3.23 ± 0.08) × 10 −5. ... This is a check on the fitted parameters and conventions." | It prints J at each scale with no method given. Table 1 prints 3.09 at 1 TeV with the same angles. |
| 4.4: "Their 1σ ranges are highest posterior density intervals." | Agrees (l.171). |
| 4.1: "There is no measurement of a freely oscillating, isolated quark in this comparison." | It says nothing about isolated quarks. Its quark inputs are "running masses" at 2 GeV or at their own mass, plus the top "pole mass" (l.94). |
| 4.1 and the fixing map: fit on the up-type values, "The down values enter only after the fit." | Up and down come from one calculation with shared inputs and no printed correlations (see answer 4). |

## Not read

- The cited works: the PDG 2024 review (including its quark-mass review), UTfit 2023, SMDR (Martin and Robertson 2019), RunDec and CRunDec, REAP (Antusch et al. 2005), and Antusch and Maurer 2013 (the analysis this one updates).
- The arXiv HTML form.
- Version 1 was read only as a diff against version 2.
- Sections 3 and 4 (the MSSM and GUT tables and their implications) were read, but none of their numbers is used here.
- The single lattice, sum-rule and collider papers in the PDG lists were not opened. They are named only, from the database.
