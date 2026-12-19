# READING: lhcb_2609_21921

LHCb collaboration, "Observation of the doubly charmed baryon Ωcc⁺", arXiv:2609.21921 (submitted to Phys. Rev. Lett.; no journal DOI on the arXiv page when fetched; arXiv DOI 10.48550/arXiv.2609.21921).

18 December 2026. One reader (Claude), under `fixing\BRIEF_source_reading.md`. For the site's page 5.5 (`yang-mass-gap\docs\from-quarks-to-new-particles\Doubly-Charmed-Baryons.html`, HEAD 0e90ef7), item "5.5" of `fixing\TO_FIX_v0.1.md` section 2.12 (l.393). The fixing map has no block naming this source; `OBSERVATIONS_ON_FILE_v0.1.md` has no row for it.

What the arXiv number is: the abstract page gives the title above, one version (v1, Fri 18 Sep 2026 15:43:04 UTC), report numbers CERN-EP-2026-245, LHCb-PAPER-2026-022. It is what the page says it is: the page's row "2026 · ccs | Ωcc⁺ | 3725.9 ± 1.0 ± 0.2 ± 0.4 ± 0.6" (l.265) links to arxiv.org/abs/2609.21921.

---

## 0. The Particle Data Group's 2026 entry for this state (Ωcc⁺)

The Group's 2026 database has no node for Ωcc⁺: a search of `pdgid.description` for "Omega_cc", "Omega_ccc" and "doubly" found no baryon node (the Ω_c nodes run from "Omega_c()0" to "Omega_c(3327)0"). A search of `pdgmeasurement_values.value_text` for "3725.9" and "104.3" returned nothing. So there is no Group value and no list of measurements for this state.

This value takes the Ξcc⁺⁺ mass as an input; that state's entry (node S068M: 3621.6 ± 0.4 MeV, one measurement used, doi 10.1007/JHEP02(2020)049) is copied in `READING_lhcb_xicc_mass_2019.md`.

## 1. The source

- **Authors:** LHCb collaboration (R. Aaij et al.; `tex\Authorship_LHCb-PAPER-2026-022.tex`, not copied).
- **Title:** "Observation of the doubly charmed baryon $\varOmega^+_{cc}$" (`tex\main.tex`).
- **Status:** title page: "Submitted to Phys. Rev. Lett.", dated "September 18, 2026". Licence CC BY 4.0.
- **Preprint:** arXiv:2609.21921 [hep-ex], v1 read.

## 2. How read

All files in `fixing\readings\source_lhcb_2609_21921_untrusted\`, fetched 19 December 2026 UTC (local 18 December, about 19:55 to 20:00 PST), plain requests, generic client name. Nothing in it was run; archive names listed before unpacking (none absolute, none with "..").

| File | From | Time (UTC) | sha256 |
|---|---|---|---|
| `abs_2609.21921.html` | https://arxiv.org/abs/2609.21921 | 03:55:29 | 39f882515fe626ce25148cc2923dc1886abfdbff16bbfdc103e96040de04ae96 |
| `e-print_2609.21921` (gzip tar, 306 299 bytes) | https://arxiv.org/e-print/2609.21921 (served from /src/) | 04:00:13 | e9d1bca5d6ea4668db9e5c8f4798c2abc2bd1be1d15e2c8b046c772d89e1d9f7 |
| `arxiv_2609.21921.pdf` (658 726 bytes) | https://arxiv.org/pdf/2609.21921 | 04:00:14 | 055624238806186c1da7b0c305ec3ae65928f05793c43657d9d1c03f56ca65a8 |
| `arxiv_2609.21921_pdftotext_layout.txt` | made here, `pdftotext -layout` | 04:00 | 9a9b3d0e00e877e5a40b52cfa07d72bc946b04116bf009d9f9bcc64d33431c4e |
| `tex\` | unpacked from the archive | 04:00 | covered by the archive's sha256 |

Read in full: `tex\body.tex` (4775f9e805ad79a825f6840cd59bba34e3a90221296f8c3d35f31655a4f899d0), the whole Letter with Table 1 and Figs. 1 to 3 captions; `tex\main.tex` (329772da…); `tex\title-LHCb-PAPER.tex` (a7ecfbab…), which holds the abstract; `tex\user-symbols-def.tex` (27251235…). From `tex\main.bib` (d4445d66…), `standard.bib`, `LHCb-PAPER.bib` only the entries named below. Figure PDFs `tex\figs\Fig1a.pdf` to `Fig3b.pdf` read through `pdftotext`: axes and legends only. "l." below is a line of `body.tex`; "p." the page index of the arXiv PDF numbered from its first page.

Text layer: in the PDF's text layer Table 1's numbers stand one row off their labels ("Selection-induced bias correction 0.4", "Unknown … lifetime 0.5", "Uncertainty on charmed-baryon masses 1.0", with "0.2" above them). The TeX source gives the rows as copied in section 5; the TeX is taken as the printed table.

## 3. What was done

- Data: "pp collision data collected by the upgraded LHCb detector in 2024 at √s = 13.6 TeV, corresponding to an integrated luminosity of 6.3 fb⁻¹" (l.24).
- Signal chain: Ωcc⁺→Ωc⁰π⁺, with "The intermediate Ωc⁰ baryon ... reconstructed in the pK⁻K⁻π⁺ final state" (l.20 to 23). Control: "The known Ξcc⁺⁺→Ξc⁺π⁺ decay is used as a control channel to validate the selection procedure and reduce systematic uncertainties on the mass measurement, with the Ξc⁺ baryon reconstructed in the pK⁻π⁺ final state." (l.25).
- "To avoid experimenter's bias, the results of the analysis were not examined until the full procedure had been finalized." (l.27).
- Momentum scale: "calibrated offline using samples of J/ψ→μ⁺μ⁻ and B⁺→J/ψK⁺ decays collected concurrently with the data sample used for this measurement, following a similar procedure of Ref. [LHCb:2023ood]. The relative accuracy of the calibration is estimated using samples of fully reconstructed Υ and ψ(2S) mesons." (l.42 to 43). No number for that accuracy is printed.
- Simulation: "the Ωcc⁺ mass and lifetime are set to 3738 MeV/c² and 160 fs, respectively, while the corresponding Ξcc⁺⁺ parameters are set to their known values [PDG2024]" (l.47; p.4).
- Selection (l.49 to 79): Ωc⁰ window "[2677,2713] MeV/c²"; Ωcc⁺ search region "[3660, 3780] MeV/c²" (l.62); Ωcc⁺ "pt > 3 GeV/c" (l.56); one BDT with "21 variables" (l.67), trained on simulation against "wrong-charge Ωc⁰π⁻ combinations in data" (l.61); threshold by ε_sig/(n_σ/2 + √N_bkg) with n_σ = 5, the background estimated in "3720 ± 15 MeV/c²" from the wrong-charge sample scaled in the sideband "[3800, 3870] MeV/c²" (l.68); "signal efficiency of approximately 32% and a background retention of approximately 2.4×10⁻⁴" (l.69). Vetoes: "Tighter PID requirements are then applied to candidates whose reassigned masses lie near the known φ, D⁺, or D_s⁺ masses [PDG2024]." (l.78). "About 2.4% of the events still contain more than one Ωcc⁺ candidate, in which case one candidate is selected at random" (l.79).

## 4. What an instrument registered

- Charged tracks in the upgraded detector (silicon-pixel vertex detector, tracking system, two RICH detectors, l.33 to 36). No number of selected candidates is printed. The readings are the histograms of Figs. 1 to 3 ("Candidates per 4 MeV/c2" for Ωcc⁺, "Candidates per 1 MeV/c2" for Ξcc⁺⁺); bin contents are not printed and cannot be read here.
- "A peaking structure is observed in the Ωcc⁺ mass spectrum around 3727 MeV/c², while no significant structure is seen for candidates in the Ωc⁰ mass sideband regions." (l.83; p.6).
- Decay-time test: "The local significance of the structure in the Ωc⁰π⁺ mass spectrum remains above 9σ when candidates are required to have a decay time larger than 170 fs, approximately three times the decay-time resolution." (l.159; p.8).

## 5. What came through a model

**Mass variable (l.81 to 82; p.6):** "m_cand(H_cc) ≡ m(H_cπ⁺) − m(H_c) + M_PDG(H_c). Here, H_c (H_cc) denotes the Ωc⁰ (Ωcc⁺) and Ξc⁺ (Ξcc⁺⁺) baryons for the signal and control channels, respectively ... and M_PDG(H_c) is the known H_c mass [PDG2024]." "Using this mass difference improves the mass resolution and cancels, to leading order, momentum-scale calibration biases associated with the final-state tracks from the intermediate H_c decay." The values of M_PDG(Ωc⁰) and M_PDG(Ξc⁺) used are not printed; only their uncertainties, "0.41 MeV/c² and 0.23 MeV/c² [PDG2024, LHCb-PAPER-2014-021, LHCb-PAPER-2023-011]" (l.132; p.8). References: PDG2024 = Navas et al., Phys. Rev. D110 (2024) 030001; LHCb-PAPER-2014-021 = PRL 113 (2014) 032001, arXiv:1405.7223; LHCb-PAPER-2023-011 = "Observation of Cabibbo-suppressed two-body hadronic decays and precision mass measurement of the Ωc⁰ baryon", PRL 132 (2024) 081802, arXiv:2308.08512.

**Fit (l.101 to 110; p.7):** "An unbinned extended maximum-likelihood fit is performed simultaneously on the Ωcc⁺ and Ξcc⁺⁺ invariant-mass distributions". Signal: "the sum of a Gaussian function and a modified Gaussian function with power-law tails on both sides"; "All shape parameters are fixed to values obtained from simulation, except for the mass peak positions and resolution." The Ξcc⁺⁺ resolution is free; the Ωcc⁺ resolution "is fixed to the simulated value corrected by the difference between data and simulation evaluated with the Ξcc⁺⁺ sample". Background: "a linear function with a slope that is free to vary in the fit."

Fitted numbers:
- "The Ωcc⁺ signal yield is measured to be 184 ± 24, corresponding to a local significance of 9.0σ evaluated with a likelihood-ratio test." "After accounting for the look elsewhere effect in the range 3660–3780 MeV/c², the global significance is 8.7σ." (l.106 to 107).
- "The Ξcc⁺⁺ signal yield is measured to be 2770 ± 110, and the Ξcc⁺⁺ mass resolution is measured to be 6.3 ± 0.3 MeV/c², corresponding to an Ωcc⁺ mass resolution of 6.4 MeV/c²." (l.108 to 109).
- "The difference between the mass peak positions of the Ωcc⁺ and Ξcc⁺⁺ baryons is measured to be 104.6 ± 1.0 MeV/c²." (l.110). The two peak positions themselves are not printed.

**Selection-bias correction (l.120 to 124; p.7):** "the bias on the mass difference, which is subtracted from the fitted value, is parameterized as p₀ + p₁ × τ(Ωcc⁺), where p₀ = 1.3 ± 0.1 MeV/c² and p₁ = (−7.4 ± 0.7)×10⁻³ MeV/c² fs⁻¹. At the midpoint, τ(Ωcc⁺) = 140 fs, the correction is 0.30 MeV/c²." The interval [90, 190] fs is "chosen according to the predicted lifetime ratio τ(Ωcc⁺)/τ(Ξcc⁺⁺) [Dulibic:2023jeu] and the measured lifetime of the Ξcc⁺⁺ baryon [LHCb-PAPER-2018-019]" (l.122). Exact arithmetic (mine) with the printed p₀, p₁: at 90 fs 0.634; at 140 fs 0.264; at 190 fs −0.106 MeV/c². The printed 0.30 at 140 fs differs from 0.264 by 0.036 (the paper does not print p₀, p₁ at more digits). 104.6 − 0.30 = 104.3 exactly. The deviations 0.634 − 0.264 = 0.370 and 0.264 − (−0.106) = 0.370 agree with the printed "0.37".

**Systematic uncertainties (Table 1, l.141 to 156; p.7 to 8, from the TeX), on the mass difference, MeV/c²:**

| Source | Size |
|---|---|
| Selection-induced bias correction | 0.2 |
| Unknown Ωcc⁺ lifetime | 0.4 |
| Uncertainty on charmed-baryon masses | 0.5 |
| Statistical uncertainty | 1.0 |

- Selection bias 0.2: lifetime parametrisation (exponential alternative), the Ξcc⁺⁺ lifetime, simulation sample size, combined (l.127 to 130).
- Lifetime 0.4: "The maximum deviation of the correction from its value at the baseline lifetime of 140 fs over the range [90,190] fs is 0.37 MeV/c²" (l.131).
- Masses 0.5: from M_PDG(Ωc⁰) ± 0.41 and M_PDG(Ξc⁺) ± 0.23 (l.132). Exact check (mine): √(0.41² + 0.23²) = 0.47010… .
- "Other sources of systematic uncertainty are evaluated and found to have effects below 0.1 MeV/c² on the measured mass difference and are considered negligible." (l.134): momentum scale, energy loss (from ψ(2S)→J/ψπ⁺π⁻, [Chu:2025qyv]), fit model (pseudoexperiments with alternatives) (l.135 to 140).

**Results (l.166 to 175; p.9):**

M(Ωcc⁺) − M(Ξcc⁺⁺) = **104.3 ± 1.0 (stat) ± 0.2 (syst) ± 0.4 (lifetime) ± 0.5 (ext) MeV/c²**, "where the third uncertainty arises from the dependence of the selection-induced bias on the unknown Ωcc⁺ lifetime, and the fourth is due to the limited knowledge of masses of the Ωc⁰ and Ξc⁺ baryons."

"Using the known Ξcc⁺⁺ mass [LHCb-PAPER-2019-037] as an external input, the mass of the Ωcc⁺ baryon is then determined to be"

M(Ωcc⁺) = **3725.9 ± 1.0 (stat) ± 0.2 (syst) ± 0.4 (lifetime) ± 0.6 (ext) MeV/c²**.

LHCb-PAPER-2019-037 is arXiv:1911.08594, doi:10.1007/JHEP02(2020)049; the paper quotes it as "3621.55 ± 0.23 (stat) ± 0.30 (syst) MeV/c²" (l.14; p.3). Exact check (mine): 3621.55 + 104.3 = 3725.85; the paper prints 3725.9 and gives neither number at more digits. √(0.41² + 0.23² + 0.37802…²) = 0.60324…, against the printed "0.6" (the paper says only "additionally propagated", l.133).

## 6. The numbers the page takes from this source

| Page (l.) | Page prints | Paper prints, place | Exact arithmetic (mine) | RAW or THROUGH A MODEL |
|---|---|---|---|---|
| l.265 | "3725.9 ± 1.0 ± 0.2 ± 0.4 ± 0.6" | "3725.9 ± 1.0 (stat) ± 0.2 (syst) ± 0.4 (lifetime) ± 0.6 (ext) MeV/c²" (abstract; l.174; p.1, p.9) | 3621.55 + 104.3 = 3725.85 | THROUGH A MODEL: fitted peak difference, minus a simulated bias at an assumed 140 fs, plus the 2019 Ξcc⁺⁺ mass |
| l.267 | "The first two errors are statistical and systematic. The third comes ... from assumed lifetimes in 2026. The last Ω error includes the masses of Ωc⁰, Ξc⁺ and Ξcc⁺⁺." | the four are: (1) statistical; (2) systematic = selection-induced bias correction; (3) "lifetime": "the dependence of the selection-induced bias on the unknown Ωcc⁺ lifetime" over 90 to 190 fs; (4) "ext": "the uncertainties on the masses of the Ωc⁰, Ξc⁺, and Ξcc⁺⁺ baryons" (abstract) | — | — |
| l.268 | "LHCb reconstructed Ωc⁰ from p K⁻ K⁻ π⁺ and combined it with another π⁺." | l.20 to 23, l.55 | — | — |
| l.268 | "The peak reached 8.7 standard deviations after accounting for the search across masses." | "the global significance is 8.7σ" after "the look elsewhere effect in the range 3660–3780 MeV/c²" (l.107) | — | THROUGH A MODEL (likelihood ratio, trial factor) |
| l.268 | "3725.9 − 2834.87 ≈ 891 MeV of kinetic energy" | 2834.87 not in the paper; no Ωc⁰ mass value printed | 3725.9 − 2834.87 = 891.03 | page's arithmetic |
| l.257 vs l.265, l.282 | estimate "M<sub>s</sub> ≈ 3725.51 ± 0.40 MeV"; "exceeds our estimate by just 0.39 MeV, smaller than its statistical uncertainty alone" | 3725.9; statistical "± 1.0" | 3725.9 − 3725.51 = 0.39; 3621.55 + 103.96 = 3725.51 | — |
| l.284 | "The observed 104.35 MeV central difference" | the paper's difference is "104.3" (l.168); its peak difference before correction "104.6 ± 1.0" (l.110) | 3725.9 − 3621.55 = 104.35; 104.3 − 103.96 = 0.34; 104.6 − 0.30 = 104.3 | 104.35 is the page's subtraction of two printed rounded numbers, not a number of the paper |

## 7. What is independent of what

- **The measured Ωcc⁺ mass and the page's estimate share the anchor.** The paper measures the difference M(Ωcc⁺) − M(Ξcc⁺⁺) = 104.3 and adds "the known Ξcc⁺⁺ mass [LHCb-PAPER-2019-037]", that is 3621.55 ± 0.23 ± 0.30 (l.14, l.172). The page's estimate is 3621.55 (the same 2019 value, page l.248) + 103.96. The anchor's ±0.38 sits in the page's ±0.40 and in the paper's "± 0.6 (ext)"; it is one uncertainty that enters both sides, not two independent ones. What the comparison sets against each other is 104.3 (measured difference) and 103.96 (estimate): 104.3 − 103.96 = 0.34, while 3725.9 − 3725.51 = 0.39 (the 0.05 between them is the paper's display of 3725.85 as 3725.9).
- **The meson masses of the page's estimate (D⁰ 1864.84, D_s 1968.35, spin gaps 142.014 and 143.8) do not enter the measured value as printed.** The masses that enter are: M_PDG(Ωc⁰) and M_PDG(Ξc⁺) (PDG2024, values not printed), M(Ξcc⁺⁺) of 2019, and through it M_PDG(Λc⁺) = 2286.46 and LHCb's Ξc⁺ − Λc⁺ difference 181.51 (see the 2019 reading). The D⁺ and D_s⁺ "known" masses appear only in the vetoes of misidentified backgrounds (l.78), not in the mass value. The paper does not say on what the PDG2024 values of the Ωc⁰ and Ξc⁺ masses rest, nor which known masses the J/ψ and B⁺ calibration uses.
- The Ωcc⁺ and Ξcc⁺⁺ peaks come from one simultaneous fit on the same 2024 sample with one resolution transfer; the mass difference is built so that the companion pion's bias and the calibration of the shared tracks cancel "to leading order" (l.82, l.111).
- The lifetime term is one assumed range (90 to 190 fs, around 140 fs) on one sample. The simulation was made at 3738 MeV/c² and 160 fs (l.47).

## 8. What the source does not say

- No number of selected candidates and no bin contents; signal size only as the fitted yield 184 ± 24.
- No peak positions of Ωcc⁺ and Ξcc⁺⁺ separately; no ΔM or M at more digits than 104.3 and 3725.9.
- The values of M_PDG(Ωc⁰) and M_PDG(Ξc⁺) used; the paper prints only their uncertainties.
- No measured lifetime, spin or parity of Ωcc⁺ (the page assumes ½⁺, l.236).
- Nothing on D or D_s meson masses as inputs, on an estimate from mesons, or on a heavy quark–diquark relation.
- The page calls the masses "the invariant masses reported in the observation papers" (l.261); the paper's 3725.9 is a corrected peak difference plus an external Ξcc⁺⁺ mass, not an invariant mass.
- Nothing like "smaller than its statistical uncertainty alone": the paper makes no comparison with any estimate except the range "3660–3780 MeV/c²" of predictions it cites (l.6).
- The arXiv page gives no journal DOI; the paper is "Submitted to Phys. Rev. Lett.".

## 9. Answers to the task's questions

1. **Registered:** charged tracks of Ωcc⁺→Ωc⁰(→pK⁻K⁻π⁺)π⁺ in 2024 pp data at 13.6 TeV, 6.3 fb⁻¹ (l.20 to 24); signal printed only as the fitted yield 184 ± 24 (local 9.0σ, global 8.7σ), control Ξcc⁺⁺→Ξc⁺π⁺ yield 2770 ± 110 (l.106 to 108, p.7). The histograms of Figs. 1 to 3 are the readings; bin contents not printed.
2. **How:** a simultaneous fit (Gaussian plus double-tailed Crystal Ball, form fixed from simulation; linear background) to m_cand = m(H_cπ⁺) − m(H_c) + M_PDG(H_c); peak difference 104.6 ± 1.0, minus a simulated selection bias 0.30 at 140 fs, gives 104.3; plus the 2019 Ξcc⁺⁺ mass gives 3725.9. The four uncertainties: 1.0 statistical; 0.2 systematic (selection-induced bias correction); 0.4 lifetime (bias over 90 to 190 fs); 0.6 external (masses of Ωc⁰, Ξc⁺ and Ξcc⁺⁺).
3. **THROUGH A MODEL.** Masses entering: Ωc⁰ and Ξc⁺ (PDG2024), Ξcc⁺⁺ = 3621.55 (2019), and through it Λc⁺. No D⁰ or D_s⁺ mass enters the value as printed, so the meson inputs of the estimate are not shared; the anchor 3621.55 is shared, so measured and estimate are not separate in their common 3621.55 (section 7).
4. **Page against paper:** 3725.9, 1.0, 0.2, 0.4, 0.6 and 8.7σ stand at the page's digits (abstract, l.174, l.107). 3725.9 − 3725.51 = 0.39; 104.3 − 103.96 = 0.34; 3725.9 − 3621.55 = 104.35 (the paper prints 104.3); 3621.55 + 104.3 = 3725.85.
5. **Not said:** any estimate from mesons, any statement that the anchor is shared with an estimate, the 104.35, the 891 MeV, the spin, and "invariant mass" for the printed value.

## 10. Not read

The author list; acknowledgements; the bibliography beyond the entries named; the cited papers (PDG2024 values of Ωc⁰ and Ξc⁺ masses, LHCb 2014 and 2023 mass papers, the momentum-calibration paper, Dulibic et al. 2023, LHCb 2018 lifetime); any supplementary material on the LHCb public pages (named in the arXiv comment, not fetched); the bin contents of Figs. 1 to 3.
