# READING: lhcb_xicc_mass_2019

LHCb collaboration, "Precision measurement of the Ξcc⁺⁺ mass", JHEP 02 (2020) 049, doi:10.1007/JHEP02(2020)049; arXiv:1911.08594.

18 December 2026. One reader (Claude), under `fixing\BRIEF_source_reading.md`. For the site's page 5.5 (`yang-mass-gap\docs\from-quarks-to-new-particles\Doubly-Charmed-Baryons.html`, HEAD 0e90ef7), item "5.5" of `fixing\TO_FIX_v0.1.md` section 2.12 (l.393). The fixing map (`fixing\FIXING_MAP_v0.1.md`) has no block that names this source; `OBSERVATIONS_ON_FILE_v0.1.md` has no row for it (the nearest, O-085 and O-087, are PDG listings).

The page's use of this source (page l.248): "Use LHCb's precision measurement M<sub>u</sub> = M(ccu) = 3621.55 ± 0.23 ± 0.30 MeV. The errors are statistical and systematic." The link goes to arxiv.org/abs/1911.08594.

---

## 0. The Particle Data Group's 2026 entry for this state (Ξcc⁺⁺ mass, node S068M)

From `tools\pdg_sources.py node S068M`, run 18 December 2026, copied whole:

```
S068M  Xi_cc++ MASS
  the Group's 2026 value: 3621.6+-0.4 MeV   [OUR AVERAGE: from weighted average of selected data]
  measurements: 3; used in the Group's average: 1; used in its fit: 1
    [average] 3621.55 +-0.23 +-0.30 MeV | JHEP 2002 049 (2020) | doi 10.1007/JHEP02(2020)049 | not read here
    [not used] 3620.6 +-1.5 +-0.4 +-0.3 MeV | PRL 121 162002 (2018) | doi 10.1103/PhysRevLett.121.162002 | not read here
    [not used] 3621.40 +-0.72 +-0.27 +-0.14 MeV | PRL 119 112001 (2017) | doi 10.1103/PhysRevLett.119.112001 | not read here
```

The one measurement the Group used is this paper's (doi 10.1007/JHEP02(2020)049), read here at full text. The Group's 2026 value has one measurement behind it.

## 1. The source

- **Authors:** LHCb collaboration (R. Aaij et al.; list in `tex\LHCb_Authorship_09-Oct-2019.tex`, not copied).
- **Title:** "Precision measurement of the $\Xiccpp$ mass" (`tex\main.tex` l.33).
- **Journal:** JHEP 02 (2020) 049 (title page: "Published in JHEP 02 (2020) 049"). Report numbers CERN-EP-2019-258, LHCb-PAPER-2019-037; title page dated "February 11, 2020". Licence CC-BY-4.0.
- **Preprint:** arXiv:1911.08594 [hep-ex]; v1 19 Nov 2019, v2 11 Feb 2020 (abstract page). Read: v2 (the source archive is dated 12 Feb 2020).

## 2. How read

All files in `fixing\readings\source_lhcb_xicc_mass_2019_untrusted\`. Fetched 19 December 2026 UTC (local clock 18 December 2026, about 19:55 to 20:00 PST), plain requests with a generic client name. Nothing in the folder was run; the archive's names were listed before unpacking (none absolute, none with ".."); the PDF text layer was made with `pdftotext -layout`.

| File | From | Time (UTC) | sha256 |
|---|---|---|---|
| `abs_1911.08594.html` | https://arxiv.org/abs/1911.08594 | 03:55:29 | e2f5bfce2010678c8b49e791b7631c06739549ffc17b66e1bb87ab843913f703 |
| `e-print_1911.08594` (gzip tar, 305 554 bytes) | https://arxiv.org/e-print/1911.08594 (served from /src/) | 04:00:10 | 432d77d679140fb843451d3074d05dc2dde66bb3a4e3c45d8cc95651366cc18b |
| `arxiv_1911.08594.pdf` (507 425 bytes) | https://arxiv.org/pdf/1911.08594 | 04:00:11 | 6005b13c2f12d13965965e86366f04edcc694b3be068970643df2c65115834c4 |
| `arxiv_1911.08594_pdftotext_layout.txt` | made here from the PDF | 04:00 | 66be3196227139b3c7a0aac4dae1ca939ed23ffadb1e566e6f8ec81f1cd87b96 |
| `tex\` | unpacked from the archive | 04:00 | covered by the archive's sha256 |

TeX files read in full: `tex\mass-paper-body.tex` (88e40778e0a0d6b46a5e1f9cb2605a06ad68567ddfffc6437cee88144df9daa3), the whole body, Sections 1 to 5, Eqs. (1), (2), Table 1, Figs. 1 and 2 captions; `tex\mass-result-macros.tex` (2560217a814c5e54f204367ff38bb548e09636ed9448df40acc0ba93e29d2ec8), which holds the printed result; `tex\main.tex` (c37c0a6b…); `tex\title-LHCb-PAPER.tex` (7dfde812…). From `tex\main.bbl` (e19d539e…) only the entries named below. The text printed inside the three figure PDFs (`tex\figs\`) was read through `pdftotext`: axis labels and legends only, no numbers of candidates per bin. Page numbers below are those printed in the arXiv PDF, found in its text layer.

## 3. What was done

- Data: "data collected by the LHCb experiment between 2016 and 2018 in pp collisions at a centre-of-mass energy of 13 TeV, corresponding to an integrated luminosity of 5.6 fb⁻¹" (abstract; body l.16 to 18).
- Decay chains: "Ξcc⁺⁺→Λc⁺(→pK⁻π⁺)K⁻π⁺π⁺ and Ξcc⁺⁺→Ξc⁺(→pK⁻π⁺)π⁺" (body l.16). Charge-conjugate modes included (footnote, l.8).
- Apparatus: "a single-arm forward spectrometer covering the pseudorapidity range 2<η<5" (l.22); momentum "relative uncertainty that varies from 0.5% at low momentum to 1.0% at 200 GeV/c" (l.24); "The momentum scale is calibrated using samples of B⁺→J/ψK⁺ and J/ψ→μ⁺μ⁻ decays collected concurrently with the data sample ... The relative accuracy of this procedure is estimated to be 3×10⁻⁴ using samples of other fully reconstructed b-hadron, Υ and K⁰_S decays." (l.24 to 31).
- Selection (Section 3, l.59 to 111): three tracks identified as p, K⁻, π⁺ form the Λc⁺ or Ξc⁺ candidate, combined with three or one further tracks; Ξcc⁺⁺ "pt>2 GeV/c"; a BDT (Λc⁺ mode) or MLP (Ξc⁺ mode) classifier, trained on simulation as signal and "wrong-sign Λc⁺K⁻π⁺π⁻ combinations (3525–3725 MeV/c²) in data" as background (l.83); threshold by maximising S/√(S+B) with B from "the upper sideband of data (3800–3900 MeV/c²) extrapolated to the signal region (3607–3635 MeV/c²)" (l.94 to 96).
- Simulation: Pythia 8, GENXICC2.0 for production, EvtGen, PHOTOS, Geant4 (l.50 to 53).

## 4. What an instrument registered

- The detector registered charged tracks (silicon vertex and strip detectors, straw tubes, RICH identification). The paper prints no number of selected candidates. The readings are the two histograms of Fig. 1 ("Candidates / (5 MeV/c2)" and "Candidates / (10 MeV/c2)", mass ranges "3470–3770 MeV/c²" and "3350–3800 MeV/c²", caption l.172). Their bin contents are not printed and cannot be read here (only the figure's axis text was readable).
- The number of signal candidates is printed only as a fitted yield (Section 6 below).
- Multiple candidates: "Other kinds of multiple candidates, which account for 8% (<1%) of the ... signal events, are not removed" (l.109 to 111).

## 5. What came through a model

**The mass variable (Eq. (1), l.115 to 125; arXiv PDF p.3):**

m_cand(Ξcc⁺⁺) = m(Λc⁺K⁻π⁺π⁺) − m(Λc⁺) + M_PDG(Λc⁺),
m_cand(Ξcc⁺⁺) = m(Ξc⁺π⁺) − m(Ξc⁺) + M_LHCb(Ξc⁺).

Inputs, as printed (l.126 to 129): "The known value of the Λc⁺ mass is 2286.46 ± 0.14 MeV/c² [Aubert:2005gt, PDG2019], and that of the Ξc⁺ mass is determined to be 2467.97 ± 0.22 MeV/c² using M_PDG(Λc⁺) and the difference between m(Ξc⁺) and m(Λc⁺) of 181.51 ± 0.14 ± 0.10 MeV/c² measured by the LHCb collaboration [LHCb-PAPER-2014-021]." References (main.bbl): Aubert:2005gt = BaBar, "A precision measurement of the Λc⁺ baryon mass", Phys. Rev. D72 (2005) 052006, arXiv:hep-ex/0507009; PDG2019 = Tanabashi et al., Phys. Rev. D98 (2018) 030001 and 2019 update; LHCb-PAPER-2014-021 = "Precision measurement of the mass and lifetime of the Ξb⁰ baryon", PRL 113 (2014) 032001, arXiv:1405.7223. Exact check (mine): 2286.46 + 181.51 = 2467.97; √(0.14² + 0.14² + 0.10²) = 0.22181… .

**The fit (l.131 to 142):** "unbinned extended maximum-likelihood fits to the two m_cand(Ξcc⁺⁺) mass distributions." Signal: "a modified Gaussian function with a power-law tail on the left-hand side" (Eq. (2), the Crystal Ball form):
f(x; α, N, x̄, σ) = exp(−½((x−x̄)/σ)²) for (x−x̄)/σ > −α; (N/|α|)^N exp(−|α|²/2) (N/|α| − |α| − (x−x̄)/σ)^(−N) for (x−x̄)/σ ≤ −α.
"The peak position, x̄, and width, σ, of the function are allowed to vary in the fit. The power-law tail parameters, N and α, are fixed from simulation." Background: "an exponential function"; in the Ξc⁺π⁺ mode also partially reconstructed Ξcc⁺⁺→Ξc′⁺(→Ξc⁺γ)π⁺ and Ξc⁺ρ⁺(→π⁺π⁰), with "mass line shapes ... determined from simulation".

**Fitted numbers (l.144 to 156; arXiv PDF p.4):**

| | Λc⁺K⁻π⁺π⁺ | Ξc⁺π⁺ |
|---|---|---|
| Signal yield | 1598 ± 64 | 616 ± 47 |
| Peak position (stat. only) | 3622.08 ± 0.24 MeV/c² | 3622.37 ± 0.60 MeV/c² |
| Selection-induced bias correction (l.160) | −0.61 ± 0.09 MeV/c² | −0.45 ± 0.09 MeV/c² |
| Final-state radiation correction (l.182 to 183) | 0.06 ± 0.05 MeV/c² | 0.03 ± 0.16 MeV/c² |
| Result (l.244 to 248; p.5) | 3621.53 ± 0.24 ± 0.29 MeV/c² | 3621.95 ± 0.60 ± 0.49 MeV/c² |

Exact check (mine): 3622.08 − 0.61 + 0.06 = 3621.53; 3622.37 − 0.45 + 0.03 = 3621.95.

- Selection bias: "Due to multiple scattering, the opening angle between the Ξcc⁺⁺ decay products can be increased or decreased. This can bias both the resulting Ξcc⁺⁺ mass and the measured decay length." (l.158). "This effect was studied with charmed hadrons, D⁺, D⁰, D_s⁺, Λc⁺, and was found to be well reproduced by simulation [LHCb-PAPER-2017-018]" (l.159). Corrections "determined using simulated candidates by comparing the fitted mass with signal candidates before and after applying the event selection" (l.160 to 161).
- Final-state radiation: "the mass of the Ξcc⁺⁺ candidates calculated with the true momenta of the final-state particles is smeared with different resolution values ... the difference corresponding to the mass resolution in data is taken as a correction" (l.178 to 182).

**Systematic uncertainties (Table 1, l.221 to 240; p.5), MeV/c²:**

| Source | Λc⁺K⁻π⁺π⁺ | Ξc⁺π⁺ |
|---|---|---|
| Momentum-scale calibration | 0.21 | 0.34 |
| Energy-loss correction | 0.05 | 0.03 |
| Simulation/data agreement | 0.09 | 0.05 |
| Selection-induced bias on the Ξcc⁺⁺ mass | 0.09 | 0.09 |
| Final-state radiation | 0.05 | 0.16 |
| Background model | 0.01 | 0.04 |
| Λc⁺, Ξc⁺ mass | 0.14 | 0.22 |
| Total | 0.29 | 0.49 |

Caption: totals by quadrature "except for the uncertainty on the momentum-scale calibration of the Ξc⁺ mass [LHCb-PAPER-2014-021], that is added linearly to that of the Ξcc⁺⁺ mass." Exact check (mine): quadrature of the Λc⁺ column gives 0.29154…; plain quadrature of the Ξc⁺ column gives 0.45022…, against the printed 0.49 (the linear addition named in the caption is not given at more detail). The energy-loss figure is "scaled from that of the D⁰ decay [0.03 MeV/c² for D⁰→K⁺K⁻π⁺π⁻] by the number of final-state particles" (l.193).

**Combination (l.250 to 258; p.6):** "performed using the Best Linear Unbiased Estimator (BLUE)"; "the correlation between the Λc⁺ and Ξc⁺ masses ... is taken into account. Uncertainties arising from the momentum-scale calibration, energy-loss corrections, and final-state radiation are assumed to be 100% correlated while other sources of systematic uncertainty are assumed to be uncorrelated." Result (macro `\XiccppMassB`, `mass-result-macros.tex` l.16 to 17):

**3621.55 ± 0.23 (stat) ± 0.30 (syst) MeV/c².**

The BLUE coefficients are not printed, so 3621.55 cannot be rebuilt from the printed numbers. "The averaged mass is dominated by the result for the Λc⁺K⁻π⁺π⁺ mode" (l.267).

## 6. The numbers the page takes from this source

| Page (l.) | Page prints | Paper prints, place | RAW or THROUGH A MODEL |
|---|---|---|---|
| l.248 | "M<sub>u</sub> = M(ccu) = 3621.55 ± 0.23 ± 0.30 MeV. The errors are statistical and systematic." | "3621.55 ± 0.23 (stat) ± 0.30 (syst) MeV/c²" (abstract; l.254; p.6) | THROUGH A MODEL: fitted peak positions of m_cand (Eq. (1)), each corrected by simulation for selection bias and final-state radiation, combined by BLUE; the value carries M_PDG(Λc⁺) = 2286.46 and M_LHCb(Ξc⁺) = 2467.97 as inputs. |
| l.249 | "M<sub>d</sub> = 3621.55 ± 0.38 MeV from the input errors alone" | not in this paper. Exact (mine): √(0.23² + 0.30²) = 0.37802…; differences 3621.55 − 3621.55 = 0 | page's own step (isospin equality), not a measurement |

The digits 3621.55, 0.23, 0.30 are in the paper as printed.

## 7. What is independent of what

- The two decay modes use separate candidates but share the momentum-scale calibration, the energy-loss correction and the final-state radiation method (treated as "100% correlated", l.257 to 258), and share M_PDG(Λc⁺): the Ξc⁺ input is built from it (l.128 to 129).
- The value is not independent of the Λc⁺ mass of BaBar 2005 (through both modes) nor of LHCb's Ξc⁺ − Λc⁺ difference of 2014 (Ξc⁺π⁺ mode).
- No D⁰ or D_s⁺ mass is printed as an input of the value. D⁺, D⁰, D_s⁺ and Λc⁺ decays appear only as the samples that checked the simulation of the selection bias (l.159, citing LHCb-PAPER-2017-018), and a D⁰ decay only to set the energy-loss uncertainty (l.193). The momentum scale is calibrated with J/ψ→μ⁺μ⁻ and B⁺→J/ψK⁺ decays (l.24); which known masses that calibration uses is not printed here (it cites LHCb-PAPER-2012-048 and LHCb-PAPER-2013-011, not read).
- The 2026 Ωcc⁺ mass (arXiv:2609.21921) takes this value as its "external input" (see `READING_lhcb_2609_21921.md`): this paper's 3621.55 ± 0.23 ± 0.30 enters both the page's estimate (l.257) and that measured value.

## 8. What the source does not say

- No number of selected candidates and no bin contents; only fitted yields.
- No mass value at more digits than 3621.55, and no BLUE coefficients.
- Nothing on the spin or parity of the state (the page says so itself, l.236).
- Nothing on a ccd or ccs state; no isospin estimate; the "0.38" of page l.249 is not in this paper (it is in arXiv:2603.28456, l.63 of its body: "3621.55 ± 0.38 MeV/c² [LHCb-PAPER-2019-037]").
- On what the BaBar Λc⁺ mass itself rests: not said.

## 9. Answers to the task's questions

1. **Registered:** charged tracks of Ξcc⁺⁺→Λc⁺(→pK⁻π⁺)K⁻π⁺π⁺ and Ξcc⁺⁺→Ξc⁺(→pK⁻π⁺)π⁺ in 13 TeV pp data of 2016 to 2018, 5.6 fb⁻¹ (l.16 to 18). No raw number of candidates is printed; the signal sizes are fitted yields 1598 ± 64 and 616 ± 47 (l.144 to 151, p.4); the histograms of Fig. 1 are the readings.
2. **How the mass is obtained:** the peak x̄ of a Crystal Ball signal plus exponential background (plus simulated partially reconstructed backgrounds for Ξc⁺π⁺) fitted to m_cand = m(Ξcc⁺⁺ candidate) − m(Λc⁺ or Ξc⁺ candidate) + known Λc⁺ (2286.46 ± 0.14) or Ξc⁺ (2467.97 ± 0.22) mass; momentum scale from J/ψ and B⁺ samples, accuracy 3×10⁻⁴; corrections −0.61/−0.45 (selection, by simulation) and +0.06/+0.03 (radiation); combined by BLUE to 3621.55 ± 0.23 (statistical) ± 0.30 (systematic: momentum scale, energy loss, simulation/data, selection bias, radiation, background, Λc⁺ and Ξc⁺ masses) MeV/c².
3. **THROUGH A MODEL** (fit, simulation corrections, BLUE). Other particles' masses entering: Λc⁺ (BaBar 2005 via PDG2019) and Ξc⁺ (from Λc⁺ plus LHCb 2014's 181.51). No D⁰ or D_s⁺ mass enters as printed.
4. **Page against paper:** 3621.55, ± 0.23, ± 0.30 stand at these digits (abstract; l.254). 3621.55 − 3621.55 = 0. The page's 0.38 is not in this paper.
5. **Not said:** the paper says nothing on ccd or ccs states, isospin, the meson-based estimate or the spin of the state.

## 10. Not read

The author list; the acknowledgements in detail; `main.bbl` beyond the entries named; the cited papers (BaBar 2005, LHCb 2014, LHCb-PAPER-2017-018, 2018-026, 2012-048, 2013-011); the JHEP published version (the arXiv v2 says "Published in JHEP 02 (2020) 049"; the two were not compared); the bin contents of Figs. 1 and 2 (not readable here).
