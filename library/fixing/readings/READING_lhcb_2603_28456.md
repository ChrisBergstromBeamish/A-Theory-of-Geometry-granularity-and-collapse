# READING: lhcb_2603_28456

LHCb collaboration, "Observation of the doubly charmed baryon Ξcc⁺ with the LHCb Run 3 detector", Phys. Rev. Lett. 137 (2026) 021902, doi:10.1103/dmv6-7gdv; arXiv:2603.28456.

18 December 2026. One reader (Claude), under `fixing\BRIEF_source_reading.md`. For the site's page 5.5 (`yang-mass-gap\docs\from-quarks-to-new-particles\Doubly-Charmed-Baryons.html`, HEAD 0e90ef7), item "5.5" of `fixing\TO_FIX_v0.1.md` section 2.12 (l.393, l.397). The fixing map has no block naming this source; `OBSERVATIONS_ON_FILE_v0.1.md` has no row for it.

What the arXiv number is: the abstract page gives the title above, submitted 30 Mar 2026 (v1) and 8 Jul 2026 (v2), report numbers LHCb-PAPER-2026-009, CERN-EP-2026-085, journal reference "Phys. Rev. Lett. 137 (2026) 021902". It is what the page says it is: the page's table row "2026 · ccd" (l.264) and its links to "#page=3", "#page=6" and "#page=8" (l.249, l.271, l.273, l.278) go to it.

---

## 0. The Particle Data Group's 2026 entry for this state (Ξcc⁺ mass, node S065M)

From `tools\pdg_sources.py node S065M`, run 18 December 2026, copied whole:

```
S065M  Xi_cc+ MASS
  the Group's 2026 value: 3518.9+-0.9 MeV   [OUR AVERAGE: from weighted average of selected data]
  measurements: 3; used in the Group's average: 2; used in its fit: 2
    [average] 3518 +-3 MeV | PL B628 18 (2005) | doi 10.1016/j.physletb.2005.09.043 | not read here
    [average] 3519 +-1 MeV | PRL 89 112001 (2002) | doi 10.1103/PhysRevLett.89.112001 | not read here
    [not used] 3623.0 +-1.4 MeV | JHEP 2112 107 (2021) | doi 10.1007/JHEP12(2021)107 | not read here
```

This paper's value (3619.97) is not in the Group's 2026 database: a search of `pdgmeasurement_values.value_text` for "3619.97", "3620.8" and "3621.74" returned nothing. The Group's 2026 value for this state rests on the two entries the Group used, doi 10.1103/PhysRevLett.89.112001 and doi 10.1016/j.physletb.2005.09.043: this paper's bibliography names them as SELEX, Mattson et al. 2002 and Ocherashvili et al. 2005 (`main.bbl`, Mattson:2002vu and Ocherashvili:2004hi), and the paper concludes "the interpretation of the SELEX state as the Ξcc⁺ baryon is not supported" (body l.523 to 524).

The control state's entry, Ξcc⁺⁺ (node S068M), is copied in `READING_lhcb_xicc_mass_2019.md`: 3621.6 ± 0.4 MeV, one measurement used (doi 10.1007/JHEP02(2020)049).

## 1. The source

- **Authors:** LHCb collaboration (R. Aaij et al.; `tex\Authorship_LHCb-PAPER-2026-009.tex`, not copied).
- **Title:** "Observation of the doubly charmed baryon $\Xiccp$ with the LHCb Run~3 detector" (`tex\main.tex`).
- **Journal:** Phys. Rev. Lett. 137 (2026) 021902, doi:10.1103/dmv6-7gdv (title page: "Published in Phys. Rev. Lett. 137 (2026) 021902"; dated "July 8, 2026"). Licence CC BY 4.0.
- **Preprint:** arXiv:2603.28456 [hep-ex], v2 read.

## 2. How read

All files in `fixing\readings\source_lhcb_2603_28456_untrusted\`, fetched 19 December 2026 UTC (local 18 December, about 19:55 to 20:00 PST), plain requests, generic client name. Nothing in it was run; archive names listed before unpacking (none absolute, none with "..").

| File | From | Time (UTC) | sha256 |
|---|---|---|---|
| `abs_2603.28456.html` | https://arxiv.org/abs/2603.28456 | 03:55:28 | 39141c6fefad3b21defb9da5e2ad25d79bc0dd46bd07af4f61797cb3e141026c |
| `e-print_2603.28456` (gzip tar, 230 905 bytes) | https://arxiv.org/e-print/2603.28456 (served from /src/) | 04:00:11 | ae991cf71669d5dce12788425fdcaaceeee95d81abfbadb56c297549d200a9c2 |
| `arxiv_2603.28456.pdf` (594 097 bytes) | https://arxiv.org/pdf/2603.28456 | 04:00:13 | be911975070c55accd87f6e503e905ddf0568907cf79a3b11cfb8acfdf1ab4b6 |
| `arxiv_2603.28456_pdftotext_layout.txt` | made here, `pdftotext -layout` | 04:00 | 41144f7ad6e86c09d61f3969b6948e648c3211b02fe299e33e3e0e49231c95f2 |
| `tex\` | unpacked from the archive | 04:00 | covered by the archive's sha256 |

Read in full: `tex\body.tex` (d7e5b4c973510f6732ae41b12e0f86f126e9d98847479e99d8176103eaa1ec33), the whole Letter with Table 1 and Figs. 1 to 4 captions; `tex\endmatter.tex` (9253bb4fdf8909c7fc8e6f03e88ec6890b3487bb3cfcaa8576c35dee7ca88774), the "End matter" with Fig. 5; `tex\main.tex` (352f234e…), which holds the macros `\Xiccmass` and `\DeltaMass`; `tex\title-LHCb-PAPER.tex` (82d245b2…). From `tex\main.bbl` (7656f09b…) only the entries named below. The text inside the figure PDFs `tex\figs\Fig2.pdf` to `Fig5.pdf` was read through `pdftotext`: axes and legends only. "l." below is a line of `body.tex`; "p." the page index of the arXiv PDF numbered from its first page (as the site's "#page=" links number pages), found in its text layer. The page's links "#page=3", "#page=6", "#page=8" land on the passages quoted below at p.3, p.6 and p.8.

## 3. What was done

- Data: "proton-proton (pp) collision data recorded with the LHCb Run 3 detector in 2024 at a center-of-mass energy √s = 13.6 TeV, corresponding to an integrated luminosity of 6.9 fb⁻¹" (l.122 to 125).
- Signal chain: "Ξcc⁺→Λc⁺K⁻π⁺, where the Λc⁺ baryon is reconstructed in the final state pK⁻π⁺" (l.117 to 119). Control: "Ξcc⁺⁺→Λc⁺K⁻π⁺π⁺ ... used as a control mode to develop the event-selection strategy and to help calibrate a precision mass measurement" (l.129).
- "To avoid experimenter bias, the results of the analysis were not examined until the full procedure had been finalized." (l.127 to 128).
- Momentum scale: "calibrated using samples of J/ψ→μ⁺μ⁻ and B⁺→J/ψK⁺ decays collected concurrently with the data sample ... The relative accuracy of this procedure is estimated to be 2×10⁻⁴ using samples of other fully reconstructed heavy-flavor hadrons including Υ and ψ(2S) mesons." (l.202 to 209).
- Simulation: Ξcc⁺ (Ξcc⁺⁺) "samples are generated with a mass of 3621.4 MeV/c² and a lifetime of 45 fs (256 fs), and samples with different lifetime hypotheses are obtained using a weighting technique" (l.221 to 224; p.4). The 45 fs is "The first theoretical prediction accounting for higher-order contributions ... [Cheng:2018mwu]" (l.83 to 85); the assumed range "36–138 fs" (l.81 to 82) comes "After considering the measured Ξcc⁺⁺ lifetime to be 256 ± 27 fs [LHCb-PAPER-2018-019]" (l.79 to 80).
- Selection (l.227 to 303): Λc⁺ mass window "from 2270 to 2306 MeV/c²" (l.234); Ξcc candidate "pt>3 GeV/c" (l.241); two BDT classifiers, the second trained on simulation against "wrong-sign (WS) Λc⁺K⁻π⁻ combinations in the mass range 3600–3640 MeV/c² in data" (l.255); threshold by the figure of merit ε/(5/2 + √B) (l.277); "σ_m = 5.36 MeV/c² is the mass resolution, obtained from simulation and corrected for a 3% data-simulation difference measured with the Ξcc⁺⁺ control sample" (l.280).

## 4. What an instrument registered

- Charged tracks in the Run 3 detector (silicon-pixel vertex detector, tracking system, two RICH detectors, l.183 to 190). The paper prints no number of selected candidates; the readings are the histograms of Figs. 2 to 5 ("Candidates / (2 MeV/c2)" for the control, "Candidates / (4 MeV/c2)" for Ξcc⁺), whose bin contents are not printed and cannot be read here.
- "A structure is visible in the signal mode at a mass of approximately 3620 MeV/c². No significant structure is visible in the WS control sample." (l.375 to 376).
- Multiple candidates "account for 2% (7%) of the selected Ξcc⁺ (Ξcc⁺⁺) candidates in the mass fit window" (l.301 to 302).

## 5. What came through a model

**Mass variable (Eq. (1), l.306 to 314; p.6):** m_cand(Ξcc⁺⁽⁺⁾) = m(Λc⁺K⁻π⁺(π⁺)) − m([pK⁻π⁺]_Λc⁺) + M_PDG(Λc⁺), with "M_PDG(Λc⁺) is the known Λc⁺ mass, 2286.46 ± 0.14 MeV/c² [BaBar:2005wur]" (BaBar, Phys. Rev. D72 (2005) 052006, arXiv:hep-ex/0507009).

**Control fit (l.316 to 331; p.6):** "performed as in Ref. [LHCb-PAPER-2019-037], with the signal described by a Crystal Ball function, and the background parameterized by an exponential function. The fitted signal yield is 8712 ± 160, while the fitted mass is 3621.93 ± 0.10 MeV/c², where the uncertainties are statistical only."

**Signal fit (l.377 to 386; p.6):** window "3500–3700 MeV/c²"; "a Crystal Ball function with all parameters fixed from simulation with the exception of the peak position and the yield. The mass resolution is fixed to 5.36 MeV/c² ... The background is described by a second-order polynomial function with parameters free to vary in the fit. The signal yield is measured to be 915 ± 120, corresponding to a local statistical significance in excess of seven standard deviations (σ) when evaluated with a likelihood-ratio test". The fitted peak position of Ξcc⁺ before corrections is not printed.

**Corrections (l.333 to 355; p.6):**
- Selection bias from multiple scattering: "corrections of −0.26 ± 0.03 MeV/c² for the Ξcc⁺⁺ mass and −2.0 ± 0.1 MeV/c² for the Ξcc⁺ mass (assuming a lifetime of 45 fs) are determined using simulated samples by comparing the fitted mass of signal candidates before and after applying the selection."
- Final-state radiation: "determined with the simulation to be −0.07 ± 0.10 MeV/c² and −0.14 ± 0.10 MeV/c² for the Ξcc⁺⁺ [LHCb-PAPER-2019-037] and Ξcc⁺ baryons, respectively." (The 2019 paper prints, for its Λc⁺K⁻π⁺π⁺ mode, a radiation correction "0.06 ± 0.05" MeV/c²; the two texts are set side by side here, not judged.)
- "After correcting ... the Ξcc⁺⁺ mass is determined to be 3621.74 ± 0.10 MeV/c², where the uncertainty is statistical only." Exact check (mine): 3621.93 − 0.26 + 0.07 = 3621.74, so the −0.07 enters as a bias whose correction is +0.07; 3621.93 − 0.26 − 0.07 = 3621.60 does not give the printed value.

**Lifetime dependence (l.451 to 461; p.8):** "The bias is estimated to be +3.3 ± 0.2 MeV/c² for 15 fs and +0.1 ± 0.1 MeV/c² for 160 fs, respectively. These correspond to an additional correction of −1.3 MeV/c² for 15 fs and +1.9 MeV/c² for 160 fs, and are listed separately." The range 15 to 160 fs is "adding approximately 20 fs on both sides of the predicted range 36–138 fs" (l.456).

**Systematic uncertainties (Table 1, l.475 to 494; pp.8 to 9), MeV/c²:**

| Source | M(Ξcc⁺) | ΔM |
|---|---|---|
| Momentum-scale calibration | 0.14 | 0.03 |
| Energy loss | 0.10 | 0.05 |
| Selection bias correction | 0.10 | 0.10 |
| Mass fit model | 0.10 | 0.10 |
| Λc⁺ mass uncertainty | 0.14 | -- |
| Sum in quadrature | 0.26 | 0.15 |
| Ξcc⁺ lifetime | +1.90 −1.30 | +1.90 −1.30 |

Exact check (mine): quadrature 0.26305… and 0.15297… .

**Results (l.503 to 514; abstract; p.8 to 9):**
- M(Ξcc⁺) = **3619.97 ± 0.83 ± 0.26 ^{+1.90}_{−1.30} MeV/c²**, "where the first uncertainty is statistical, the second is systematic, and the third is due to the unknown Ξcc⁺ lifetime, which is assumed to lie in the range 15–160 fs with a baseline value of 45 fs."
- ΔM ≡ M(Ξcc⁺) − M(Ξcc⁺⁺) = **−1.77 ± 0.84 ± 0.15 ^{+1.90}_{−1.30} MeV/c²**. Exact check (mine): 3619.97 − 3621.74 = −1.77, i.e. ΔM uses the same-run control value, not 3621.55.
- "greater than that of the Ξcc⁺ state claimed by the SELEX collaboration by 101 ± 2 MeV/c²" (l.520 to 522). SELEX's value is quoted as "3518.7 ± 1.7 MeV/c²" (l.93; p.3).
- "End matter" (p.17): Run 2 data (2016 to 2018, 13 TeV) reanalysed: "The signal yield is measured to be 304 ± 80, and corresponds to a statistical significance of 4σ. The Ξcc⁺ mass is determined to be 3620.8 ± 2.2 MeV/c², where the uncertainty is statistical only." Resolution there "fixed to 6.28 MeV/c²". (Fig. 5 legend reads "5.6 fb-1".)

## 6. The numbers the page takes from this source

| Page (l.) | Page prints | Paper prints, place | Exact arithmetic (mine) | RAW or THROUGH A MODEL |
|---|---|---|---|---|
| l.264 | "3619.97 ± 0.83 ± 0.26 (+1.90, −1.30)" | "3619.97 ± 0.83 ± 0.26 ^{+1.90}_{−1.30} MeV/c²" (abstract; main.tex macro; p.8) | same digits | THROUGH A MODEL (fit with simulation-fixed form and resolution, simulation corrections, lifetime assumed) |
| l.267 | "The third comes ... from assumed lifetimes in 2026" | "due to the unknown Ξcc⁺ lifetime, which is assumed to lie in the range 15–160 fs" | — | — |
| l.271 | "915 ± 120 signal events, exceeding seven standard deviations locally" | "915 ± 120, corresponding to a local statistical significance in excess of seven standard deviations" (l.385 to 386; p.6) | — | THROUGH A MODEL (fitted yield) |
| l.271 | "The opposite pion charge gave no comparable peak." | "No significant structure is visible in the WS control sample." (l.376) | — | RAW in kind (a histogram), printed as a sentence |
| l.271 | "LHCb's own ccu control from the same run, 3621.74 MeV" | "3621.74 ± 0.10 MeV/c², where the uncertainty is statistical only" (l.355; p.6) | 3621.93 − 0.26 + 0.07 = 3621.74 | THROUGH A MODEL |
| l.272 | "M<sub>d</sub> − M<sub>u</sub> = −1.77 ± 0.84 ± 0.15 (+1.90, −1.30) MeV" | same digits (abstract; l.513; p.9) | 3619.97 − 3621.74 = −1.77 | THROUGH A MODEL |
| l.273 | "correction for several lifetimes, using 45 femtoseconds as the reference" | 15 fs: bias "+3.3 ± 0.2", correction "−1.3"; 160 fs: bias "+0.1 ± 0.1", correction "+1.9"; baseline 45 fs (l.457 to 461; p.8) | — | THROUGH A MODEL (simulation) |
| l.276 to 278 | "−3.07", "0.13"; "Mass of ccd" 3618.67 and 3621.87 in the figure's code | not printed | −1.77 − 1.30 = −3.07; −1.77 + 1.90 = 0.13; 3619.97 − 1.30 = 3618.67; 3619.97 + 1.90 = 3621.87 | page's arithmetic on printed numbers |
| l.277 | "Lines combine ±0.84 MeV statistical and ±0.15 MeV systematic errors in quadrature at fixed lifetime." | not printed | √(0.84² + 0.15²) = 0.85328… | page's construction |
| l.278 | "SELEX claim at 3518.7 ± 1.7 MeV lies about 101 MeV below the new peak" | "3518.7 ± 1.7 MeV/c²" (l.93); "by 101 ± 2 MeV/c²" (l.522) | 3619.97 − 3518.7 = 101.27 | SELEX value quoted, not measured here |
| l.249 | "In nature two small competing effects can shift this result. The d quark is heavier, while replacing u with d changes electric repulsion with both charms into attraction." | "expected to have a smaller mass than the Ξcc⁺⁺ baryon by a few MeV/c², due to the competition between electromagnetic and isospin-breaking effects" (l.18 to 20; p.3) | — | the paper's words are a quoted expectation with references, not a measurement |
| l.249 | "M<sub>d</sub> = 3621.55 ± 0.38 MeV" | "the Ξcc⁺⁺ mass has been measured to be 3621.55 ± 0.38 MeV/c² [LHCb-PAPER-2019-037]" (l.62 to 63; p.3) | √(0.23² + 0.30²) = 0.37802…; 3619.97 − 3621.55 = −1.58 | the 0.38 is this paper's quotation of the 2019 value |

The paper also quotes the 2019 value as "3621.6 ± 0.4 MeV/c²" (l.358) and draws it at "3621.6 MeV/c²" in Fig. 3 (l.404).

## 7. What is independent of what

- M(Ξcc⁺) and the control value 3621.74 come from the same 2024 sample, the same calibration, the same M_PDG(Λc⁺) = 2286.46 and the same selection strategy; ΔM is built to let the shared ones cancel (Table 1: momentum scale 0.14 → 0.03; Λc⁺ mass 0.14 → none).
- ΔM uses 3621.74 (this paper), not 3621.55 (2019). The page's isospin step (l.249) uses 3621.55; its difference column (l.272) uses this paper's ΔM.
- The lifetime term (+1.90, −1.30) is one assumed range applied to one sample: the 15, 45 and 160 fs values are alternatives on the same candidates.
- The Run 2 cross-check (304 ± 80; 3620.8 ± 2.2) uses a separate data sample (the paper's "End matter").
- No D⁰ or D_s⁺ mass is an input of the value as printed; the only other particle's mass in the value is Λc⁺ (BaBar 2005). The calibration samples (J/ψ, B⁺, Υ, ψ(2S)) are named but the masses used are not printed (cites LHCb-PAPER-2012-048, 2013-011, LHCb-DP-2023-003, not read).

## 8. What the source does not say

- No number of selected candidates; no bin contents; no fitted peak position of Ξcc⁺ before corrections.
- No mass of Ξcc⁺ at 15 fs or 160 fs (only the corrections −1.3 and +1.9); no "−3.07" or "0.13".
- No measured lifetime of Ξcc⁺ (it is assumed); no spin or parity.
- Nothing about the d quark being heavier or electric repulsion becoming attraction: the paper says only "competition between electromagnetic and isospin-breaking effects", with references.
- Nothing about a strong decay Ξcc⁺⁺ → Ξcc⁺π⁺ (page l.279).
- The page calls the masses "the invariant masses reported in the observation papers" (l.261); the paper's value is the corrected peak position of m_cand, not an invariant mass of a single candidate.

## 9. Answers to the task's questions

1. **Registered:** charged tracks of Ξcc⁺→Λc⁺(→pK⁻π⁺)K⁻π⁺ in 2024 pp data at 13.6 TeV, 6.9 fb⁻¹ (l.117 to 125); signal size printed only as the fitted yield 915 ± 120 (l.385, p.6), control yield 8712 ± 160 (l.324). The histograms of Figs. 3 and 4 are the readings; their bin contents are not printed.
2. **How:** Crystal Ball peak (all parameters but peak and yield fixed from simulation; resolution fixed at 5.36 MeV/c²) plus second-order polynomial, fitted to m_cand with M_PDG(Λc⁺) = 2286.46 ± 0.14; momentum scale from J/ψ→μ⁺μ⁻ and B⁺→J/ψK⁺, accuracy 2×10⁻⁴; corrections −2.0 ± 0.1 (selection, at 45 fs) and from a −0.14 ± 0.10 radiation bias. Result 3619.97 ± 0.83 (statistical) ± 0.26 (systematic: momentum scale, energy loss, selection, fit model, Λc⁺ mass) +1.90 −1.30 (unknown lifetime, 15 to 160 fs) MeV/c².
3. **THROUGH A MODEL.** Other masses as inputs: Λc⁺ (BaBar 2005); for ΔM the same-run Ξcc⁺⁺ value 3621.74. No meson mass is printed as an input.
4. **Page against paper:** 3619.97, 0.83, 0.26, +1.90, −1.30, −1.77, 0.84, 0.15, 915 ± 120, 3621.74 and 3518.7 ± 1.7 stand at the page's digits. Differences: 3619.97 − 3621.74 = −1.77; 3619.97 − 3621.55 = −1.58; 3619.97 − 3518.7 = 101.27.
5. **Not said:** the page's account of the two competing effects (d heavier; repulsion to attraction), the per-lifetime masses and differences, the quadrature lines of the figure, the strong-decay remark.

## 10. Not read

The author list; acknowledgements; `main.bbl` beyond the entries named; the cited papers (BaBar 2005, Cheng and Shi 2018, LHCb 2018 lifetime, Chu et al. 2025 on energy loss, the momentum-calibration papers, SELEX); v1 of the preprint (only v2 was fetched); the PRL published text (not compared); the bin contents of Figs. 2 to 5.
