# READING: chitwood_2007

Reader: Claude, one reader, one source, 18 December 2026. Brief: `fixing\BRIEF_source_reading.md`. Map blocks served: COL-015 (its held-out test), COL-016, COL-017 (`fixing\FIXING_MAP_v0.1.md`). The measurement this one would test: `fixing\readings\READING_mulan_2013.md`, τ_μ(MuLan) = 2 196 980.3 ± 2.1 (stat) ± 0.7 (syst) ps, "overall uncertainty ... of 2.2 ps".

Places are given as the line in the saved `MuLan2004_PRL_ReSubmit_NoFig3.tex` (written "l.N"), with the equation's TeX label where it has one. Equation numbers: the TeX has two numbered equations, Eq. 1 (`eq:Gftog`), Eq. 2 (`eq:muondecay`), then the unlabelled ℑ(t') equation (Eq. 3 by order) and Eq. 4 (`eq:fitfunc`); the journal's typeset numbering was not seen.

---

## 1. The source

- Authors: D.B. Chitwood, T.I. Banks, M.J. Barnes, S. Battu, R.M. Carey, S. Cheekatmalla, S.M. Clayton, J. Crnkovic, K.M. Crowe, P.T. Debevec, S. Dhamija, W. Earle, A. Gafarov, K. Giovanetti, T.P. Gorringe, F.E. Gray, M. Hance, D.W. Hertzog, M.F. Hare, P. Kammel, B. Kiburg, J. Kunkle, B. Lauss, I. Logashenko, K.R. Lynch, R. McNabb, J.P. Miller, F. Mulhauser, C.J.G. Onderwater, C.S. Özben, Q. Peng, C.C. Polly, S. Rath, B.L. Roberts, V. Tishchenko, G.D. Wait, J. Wasserman, D.M. Webber, P. Winter, P.A. Żołnierczuk (MuLan Collaboration) (l.32 to l.112).
- Title: "Improved Measurement of the Positive Muon Lifetime and Determination of the Fermi Constant" (l.29).
- Journal (as the arXiv page gives it): Phys. Rev. Lett. 99, 032001 (2007); DOI 10.1103/PhysRevLett.99.032001. This is the DOI the Particle Data Group's 2026 database gives for the line "CHITWOOD 2007", "(2.197013 +-0.000021 +-0.000011) E-6" s.
- arXiv: 0704.1981, v1 Mon, 16 Apr 2007 17:07:24 UTC (84 KB); v2 Fri, 8 Feb 2008 16:02:11 UTC (85 KB), the version served; arXiv comment on it: "As published version (PRL, July 2007)".

Whether this is the paper of that DOI: arXiv v2 is, by its own comment, the "As published version" of that Letter. The journal's typeset text was not read. The value read, "2.197 013(21)(11) μs" (l.457), has the same digits and uncertainties as the Group's line for this DOI. The TeX file is named "...NoFig3"; a third figure (`consistency.eps`) stands in the TeX only as commented-out lines (l.432 to l.441), so the arXiv text has two figures. Whether the journal page has a third is not known to this reader.

## 2. How read

| File saved (in `fixing\readings\source_chitwood_2007_untrusted\`) | Fetched from | When (UTC) | sha256 |
|---|---|---|---|
| `abs_0704.1981.html` (arXiv abstract page) | https://arxiv.org/abs/0704.1981 | 2026-12-19T03:54:58Z | 9bb4dba8d2b0535666d2d7cb07fe87e667f904099c7d35b96ee894bf79124d6f |
| `eprint_0704.1981.bin` (gzip tar of the TeX source, 87104 bytes) | https://arxiv.org/e-print/0704.1981 (redirected to https://arxiv.org/src/0704.1981) | 2026-12-19T03:54:59Z | 648cd0ea5246904543f60979cadd6412f1b11856aa26f62b405ff1b736f8506f |
| `extracted\MuLan2004_PRL_ReSubmit_NoFig3.tex` (585 lines) | from the tar | same | 74a97c2bb15d157b6315a135a8f103e3fa98af6ebd6f714edc35775db524db0f |
| `extracted\ExperimentalOverviewTest.eps` (Fig. 1) | from the tar | same | c4dfa04377416aac7e90b9b59d7489e8e50d8937da07589f00d8cfc1843e35d9 |
| `extracted\Detector3DV3.eps` (Fig. 2) | from the tar | same | 1916ad95dc3fd782cfefe33a2c43b4bdff8ed2afe00aab7c9fa629e3a54b43ac |

Local time of the fetch: 2026-12-18 19:54 (UTC−8). Client: curl with a generic user agent.

What was read: the TeX, all 585 lines (abstract, the whole Letter, the commented-out figure, Table I, the bibliography). Fig. 1 was read only through the text strings drawn in its PostScript (axis titles, tick labels, labels); no plotted point was turned into a value. Fig. 2 is a drawing embedded as an image; it was not viewed.

## 3. What was done

- "Longitudinally polarized muons from the πE3 beamline at the Paul Scherrer Institute are stopped in a thin ferromagnetic target. A fast-switching kicker imposes a cycle on the continuous beam, consisting of a 5 μs "beam-on" period of stopped-muon accumulation, T_A, followed by a 22 μs "beam-off" measurement period, T_M. The muon decay positrons are detected in a scintillator array which surrounds the target." (l.184 to l.191).
- Beam: "28.8 MeV/c muons from pions that decay at rest near the surface of the production target"; an E×B separator removes e⁺; the kicker deflects the beam by 36 mrad onto a 1.2 × 6.5 cm aperture (l.208 to l.216). "In 2004, the average unkicked muon rate was limited to 2 MHz; approximately 10 muons were accumulated per cycle, of which 4 remained undecayed when T_M began." (l.216 to l.219).
- Kicker: up to V_K = 25 kV; "In 2004, a partial system achieved an average beam extinction of ε = 260 with a 60 ns switching time"; "During T_M, V_K changed by less than 0.25 V." (l.221 to l.228).
- Entrance muon chamber (EMC), a multiwire chamber "which records the time and position of muons entering the detector"; "Roughly 1 in 10^4 muons stop in the EMC"; "a mean transverse field of 11 mT at the EMC center" [SOURCE TERM]; a helium-filled balloon between EMC and target (l.259 to l.269).
- Target: "a 0.5-mm thick, 50-cm diameter disk of Arnokrome™ III (AK-3), having an internal magnetic field of approximately 0.4 T" [SOURCE TERM], "oriented transverse to the muon spin axis"; direction reversed at regular intervals (l.284 to l.288). From μSR measurements on an AK-3 sample (cited as "private communication", l.571): "an 18-ns oscillation period with a large initial asymmetry that relaxes with a time constant of 14 ns" (l.288 to l.290).
- Detector: "170 detector elements, each consisting of an inner and outer layer of 3-mm-thick, BC-404 plastic scintillator", read by 29-mm PMTs, in "the 20 hexagon and 10 pentagon faces of a truncated icosahedron"; inner scintillator at 40.5 cm; "The total acceptance is 64%, taking into account the reduction in the geometrical coverage of 70% from positron range and annihilation" (l.296 to l.307). Opposite pairs A at (θ, φ) and Ā at (π − θ, φ + π) (l.248 to l.250).
- Electronics: pulses clipped to "a full-width at 20% maximum of 9 ns"; "leading-edge discriminators that have 10 ns output widths"; thresholds 80 mV and 200 mV, about half the data each; "The arrival time of a positron is measured with respect to the kicker transition by a CAEN V767 128-channel, multihit TDC." (l.309 to l.318).
- Clock: "An Agilent E4400B frequency synthesizer, operating at approximately 190.2 MHz, serves as the master clock. Its absolute frequency is accurate to 10^{-8} and its central value did not change at this level over the course of the run." A 23.75 MHz square wave is the input clock of each TDC (l.318 to l.323). Blinding: "a concealed offset within 250 ppm from 190.2 MHz" (l.325 to l.329).
- Time origin and bins: "The raw data consist of individual scintillator hit times for each cycle. The kicker transition defines a common (global) t=0, using the 1.32 ns resolution provided by the 32 subdivisions of the TDC input oscillator period. ... coincidence windows, artificial deadtimes, and decay histogram bin widths were always set at integer multiples of the undivided input clock period (42 ns)." (l.331 to l.338).
- Data: "based on data obtained in 2004, the commissioning run period" (l.180 to l.182). A sulfur-target data set (20 cm disk) was also taken and not used (l.403 to l.430).

## 4. What an instrument registered

The instruments registered "individual scintillator hit times for each cycle" (l.331), from leading-edge discriminators into a CAEN V767 TDC, at 1.32 ns resolution, timed from the kicker transition. No hit list or bin contents are printed.

Printed numbers that are tallies or registered times:
- "the 1.8 × 10^{10} events in the summed AK-3 spectra" (l.454 to l.455).
- "approximately 10 muons were accumulated per cycle, of which 4 remained undecayed when T_M began" (l.218 to l.219). (The source does not say how these two numbers were obtained.)
- "peak rates in individual detectors of 7 kHz" (l.342 to l.343).
- "a small fraction of hits (6 × 10^{-6}) that may be duplicates of earlier hits" (l.444 to l.446).
- "Roughly 1 in 10^4 muons stop in the EMC" (l.263).
- "a throughgoing positron gives a signal of 70 photoelectrons, producing a 400-mV pulse height" (l.313 to l.314).
- V_K "changed by less than 0.25 V" during T_M (l.228).
- The decay time histogram: plotted only. Fig. 1 caption (l.200 to l.205): "Data from a subset of the MuLan detectors, illustrating the accumulation and measurement periods and the background mainly caused by incomplete extinction. The fit region used for the whole data set is indicated as a thick red line. The residuals divided by their uncertainty (i.e, in standard deviations) are shown in the upper inset panel." Strings drawn in the figure file: horizontal "Time Relative to Kicker Transition [ns]", −5000 to 20000; vertical "Counts per 42 ns", logarithmic 10^6, 10^7, 10^8; labels "Kicker Transition", "Background Level", "Measurement Period", "Accumulation Period"; inset horizontal "Time [ct]", 2000 to 16000, vertical "SD", −4 to 4. The figure shows "a subset of the MuLan detectors", not the full fitted sum.

## 5. What came through a model

### 5.1 The fit function

The source first fitted "the function N(t) = N₀ exp(−t/τ_μ) + B", and those preliminary fits "showed a common structure in the residuals at early times, independent of experimental condition or detector. The structure is caused by an intrinsic flaw in the TDC, which does not lose events but can shift them in time by ±25 ps." (l.356 to l.360). The TDC response was characterized "in extensive laboratory tests using white-noise and fixed-frequency sources, together with signals that simulate the kicker transitions" (l.361 to l.363). For a start time of 1 μs it is described by a factor (Eq. 3 by order, unlabelled, l.367 to l.369):

ℑ(t') = 1 + A cos(2π t'/T + δ) exp(−t'/τ_TDC),

"where t' = t − t_start, and with typical values of A = 5×10^{-4}, τ_TDC = 600 ns, and T = 370 ns. A spectrum of 10^{11} white-noise events was fit to a constant function, modified by ℑ(t'), achieving a good χ² and structureless residuals." (l.370 to l.374).

The fit function, Eq. 4 (`eq:fitfunc`, l.377 to l.379):

N(t') = ℑ(t') · [ N₀ exp(−t'/τ_μ) + B ].

"Because the clock frequency was blinded during the analysis, T and τ_TDC in ℑ(t') could not be fixed in the fits. With the clock frequency revealed, these parameters are found to be consistent with the laboratory values." (l.381 to l.384). Which of A, δ, T, τ_TDC were free in the final fit is not listed beyond this.

### 5.2 Corrections

- Pileup: probability "< 3×10^{-4}" for a 42-ns deadtime; "If unaccounted for, this leads to a 67 ppm shift in the fitted τ_μ." Not fitted with an exp(−2t/τ_μ) term ("this doubles the uncertainty"); instead "an artificial pileup spectrum, constructed from secondary hits occurring in a fixed-width time window that is offset from a primary hit, is added back to the raw spectrum, thus restoring, on average, the missing hits"; repeated over "a wide range of artificial deadtime periods and offsets", "the corrected spectra all give consistent lifetimes"; systematic 2 ppm (l.340 to l.354).
- TDC response: the factor ℑ, A "5×10^{-4}" typical; systematic 1 ppm (l.387 to l.388).
- Duplicate hits: "When the duplicates are removed, τ_μ shifts upwards by 2 ppm. Since the status of these hits is uncertain, a correction of +1 ppm is applied to τ_μ with a systematic uncertainty of 1 ppm." (l.446 to l.449). This is the one correction the source states it applied to the central value after the fit.
- Spin: the opposite-pair sum N_{A+Ā} "is independent of the value of P_μ, and therefore also its time variation", to the extent the pairs have the same acceptance and efficiency; and the AK-3 precession period is ≪ τ_μ (l.233 to l.257). "Using the difference spectrum of counts from mirrored detectors versus time; e.g., N_{A−Ā}, the longer-term components are shown to be negligible." (l.291 to l.294; no number printed).
- Errant muon stops: SRIM gives "0.07%" of muons missing the AK-3 target, "≈ 0.11%" stopping in upstream walls; simulated decay spectra for them; "For the AK-3 target, a distortion as large as 1 ppm could be expected"; "We conservatively assign a 2 ppm systematic uncertainty" (l.407 to l.430). No correction to the central value is stated for this.
- Gain: "Subsequent to the 2004 run, waveform digitizers (WFDs) replaced the discriminator and TDC timing system. The WFDs establish the stability of the PMT gain versus time during T_M. ... The analysis of the PMT gain stability over a range of instantaneous rates indicates a systematic effect of less than 1.8 ppm on τ_μ." (l.390 to l.396).
- Extinction: "A time dependence of V_K at this level, together with a voltage dependent extinction, gives rise to a 3.5 ppm systematic error on the muon lifetime." (l.228 to l.231).

Table I (label `tab:systematics`, l.505 to l.523), "Systematic uncertainties.", copied whole:

| Source | Size (ppm) |
|---|---|
| Extinction stability | 3.5 |
| Deadtime correction | 2.0 |
| TDC response | 1.0 |
| Gain stability | 1.8 |
| Errant muon stops | 2.0 |
| Duplicate words (+1 ppm shift) | 1.0 |
| Queuing loss | 0.7 |
| Multiple hit timing shifts | 0.8 |
| Total | 5.2 |

(Reader's arithmetic: the quadrature sum of the eight entries is 5.1594573358057725100221931 ppm; the printed total is 5.2.)

### 5.3 Result, average, G_F

- "The final result is based on a fit using Eq. [4] to the 1.8 × 10^{10} events in the summed AK-3 spectra, giving τ_μ(MuLan) = 2.197 013(21)(11) μs (11.0 ppm) with a χ²/dof = 452.5/484. The first error is statistical and the second is the quadrature sum of the systematic uncertainties in Table I." (l.454 to l.462). Abstract: "τ_μ = 2.197 013(24) μs" (l.121).
- A new world average, "τ_μ(W.A.) = 2.197 019(21) μs (9.6 ppm)", with the previous average "2.197 03(4) μs, which is based on four previous measurements" (l.478 to l.482).
- "Assuming the standard model value of the Michel parameter η = 0, and light neutrinos, determines the Fermi constant G_F = 1.166 371(6) × 10^{-5} GeV^{-2} (5 ppm)" (l.484 to l.488), through Eq. 2 (`eq:muondecay`): 1/τ_μ = (G_F² m_μ⁵ / 192π³)(1 + Δq). This G_F is from the world average, not from this experiment alone. The values of m_μ and Δq used are not printed.

## 6. The numbers the map asks about

| Map's need | What the source prints, with place | Mark |
|---|---|---|
| COL-015's held-out test: a mean life of the stopped positive muon | "τ_μ(MuLan) = 2.197 013(21)(11) μs (11.0 ppm)", "χ²/dof = 452.5/484" (l.457 to l.460); abstract "2.197 013(24) μs" (l.121) | THROUGH A MODEL: Eq. 4, N(t') = ℑ(t')·[N₀ exp(−t'/τ_μ) + B], fitted to the pileup-corrected sum of the AK-3 spectra from t_start ≥ 1.05 μs; then +1 ppm for duplicate hits; systematic from Table I |
| COL-016 / COL-017: the time histograms, exposure, corrections | Histogram plotted only (Fig. 1, a subset of detectors, "Counts per 42 ns"); bin contents not printed; exposure "1.8 × 10^{10} events", "approximately 10 muons ... per cycle, of which 4 remained undecayed when T_M began" | The histogram is a tally of registered hit times (RAW after discriminator thresholds and coincidence); the corrected histogram (pileup spectrum added back) and all fitted numbers are THROUGH A MODEL |
| The fitted form (COL-017) | Eq. 4 with ℑ(t') (l.367 to l.379) | The model itself |

## 7. What is independent of what

- The consistency checks (start time, cos θ grouping, groups of 10 runs, detector, threshold, target and magnet orientation, extinction factor, kicker voltage, run number) all refit the same 2004 AK-3 data. The sulfur data set was taken in the same run and not used.
- The world average 2.197 019(21) μs and G_F include this measurement; they are not independent of it.
- The gain systematic of the 2004 result was set with waveform digitizers installed "Subsequent to the 2004 run" (l.390 to l.396): it rests on the later apparatus, not on 2004 readings alone. The ℑ factor was characterized on laboratory white-noise data (l.361 to l.374).
- SEPARATENESS FROM MuLan 2013 (`READING_mulan_2013.md`; quotes from its `mulan.tex`):
  - Is the 2004 data inside R06/R07? No, by what both print. This source: "based on data obtained in 2004, the commissioning run period" (l.180 to l.182). MuLan 2013: "The data obtained from the 2006 production run (R06) ... and the data obtained from the 2007 production run (R07)" (mulan.tex l.1223 to l.1226); "Letters describing our 2004 commissioning measurement and 2006-2007 production measurements were published in Refs. [Chitwood:2007pa, Webber:2010zf]" (mulan.tex l.377 to l.379).
  - Does MuLan 2013 use it in its final value? No. "The combined result τ_μ(MuLan) = 2 196 980.3 ± 2.1 (stat) ± 0.7 (syst) ps is obtained from the weighted average of the individual R06/R07 values" (mulan.tex l.2997 to l.3003). MuLan 2013 lists this paper as a separate entry, "2.197 013 ± 0.000 024", "Chitwood", "2007", and calls it "the MuLan commissioning measurement" (mulan.tex l.3011, l.3029, l.3046). Its "weighted average of all results in Table [V]", 2 196 981.1 ± 2.2 ps (mulan.tex l.3079 to l.3080), does include it; that is not its final value.
  - Shared with MuLan 2013: the collaboration (many of the same authors), the laboratory and "the πE3 beamline" (here l.185; mulan.tex l.610), the surface μ⁺ beam at 28.8 MeV/c, the kicker cycle (5 μs on, 22 μs off), the 170-element two-layer scintillator ball at 40.5 cm, the AK-3 target material, the time origin at the kicker transition, the pileup method (hits from an offset window added back), and the fit's core, one decaying exponential with a single τ_μ plus a constant B (mulan.tex Eq. (13): N(t) = N e^{−t/τ_μ} + C).
  - Different: the year and the data (2004 against 2006 and 2007); the electronics (leading-edge discriminators and a CAEN V767 TDC here, against waveform digitizers in 2006/07); the master clock (Agilent E4400B near 190.2 MHz here, against an Agilent E4400 near 451.0 MHz in mulan.tex l.1106, l.1131; whether the same unit is not stated); the target disk (50 cm diameter here, against 200 mm in vacuum in mulan.tex l.809, and quartz for R07); the target arrangement ("The in-vacuum target reduced the number of upstream muon stops compared to our 2004 commissioning experiment", mulan.tex l.771 to l.772); the extinction (ε = 260 here, against "ε ∼ 900", mulan.tex l.763); the fit's TDC factor ℑ(t'), which has no match in MuLan 2013.
- The Particle Data Group's 2026 database (node S004T) has this line with `used_in_average` = 1, comment "Surface mu+ at PSI"; the same comment stands on TISHCHENKO 2013 and on WEBBER 2011 (the latter with `used_in_average` = 0).

## 8. What the source does not say

- No bin contents, in numbers, of any histogram; no data archive.
- The fit's end time, the number of bins and the list of free parameters are not printed. The bin width of the fitted histogram is not stated outright: bin widths "were always set at integer multiples of the undivided input clock period (42 ns)" (l.336 to l.338) and Fig. 1's axis reads "Counts per 42 ns".
- The start-time scan is not printed in numbers: "the fitted τ_μ is found to be independent of the fit start time beyond the minimal t_start = 1.05 μs" (l.385 to l.387).
- The fitted N₀, B and the ℑ parameters of the final fit are not printed (only "typical values" and "consistent with the laboratory values").
- The "anomalous lifetime" of "a sub-group of runs at the beginning of the production period" is not given in numbers (l.472 to l.473).
- The number of muons stopped in all, the number of cycles, and how "approximately 10 ... of which 4" were obtained are not printed.
- A fraction of muons that never decays is not discussed. The time since each muon's stop is not registered; times run from the kicker transition.
- The unblinded clock frequency is not printed.
- What the map's COL-017 calls "a survival curve resolved at the opportunity spacing" is not a term of the source. The finest time resolution printed is "1.32 ns" (l.333).

## 9. Answers to the questions in the task

**1. What did the instruments register?** Decay positron hits in a 170-element, two-layer scintillator ball (64% acceptance) around a 0.5 mm, 50 cm AK-3 disk, timed by leading-edge discriminators and a CAEN V767 TDC from the kicker's beam-off transition at 1.32 ns resolution, in a 22 μs measurement period after a 5 μs accumulation period (l.184 to l.338). Histograms are binned at multiples of 42 ns ("Counts per 42 ns", Fig. 1), fitted from 1.05 μs on. The sample is "1.8 × 10^{10} events in the summed AK-3 spectra" (l.455), with about 10 muons accumulated per cycle, 4 left at the start of T_M (l.218). These tallies and the plotted Fig. 1 are the readings.

**2. By which function?** N(t') = ℑ(t')·[N₀ exp(−t'/τ_μ) + B], with ℑ(t') = 1 + A cos(2π t'/T + δ) exp(−t'/τ_TDC), t' = t − t_start (l.367 to l.379). ℑ is the TDC-response correction (typical A = 5×10^{-4}, τ_TDC = 600 ns, T = 370 ns); B is the background, "mainly caused by incomplete extinction" (Fig. 1 caption). Before the fit the pileup spectrum is added back (a 67 ppm shift if left out); after it, +1 ppm for duplicate hits; Table I gives the systematic sizes (3.5, 2.0, 1.0, 1.8, 2.0, 1.0, 0.7, 0.8 ppm; total 5.2).

**3. Room for a never-decaying fraction, or a rate that changes with time since the stop?** The form has one decaying exponential with one constant τ_μ, a constant B, and the TDC factor; no term for a fraction that never decays, and the source does not discuss one (a muon that never decays adds no positron to the histogram; the fit does not compare N₀ with the number of muons; reader's note). Times run from the kicker transition, not from each muon's stop. Tests of the curve's form, as printed: χ²/dof = 452.5/484; the residuals of the simple form N₀ exp(−t/τ_μ) + B showed "a common structure ... at early times", attributed to the TDC and modelled by ℑ; τ_μ "independent of the fit start time beyond ... 1.05 μs" (no numbers); lifetime flat over cos θ, "χ²/dof = 17.9/19" (sulfur: "χ²/dof = 8.0", not flat); runs in groups of 10, "χ²/dof = 108/102"; residuals plotted in Fig. 1's inset, −4 to 4 SD (l.356 to l.476).

**4. Separateness from MuLan 2013.** The 2004 data are not part of R06/R07 and are not used in MuLan 2013's final value, which is "the weighted average of the individual R06/R07 values" (mulan.tex l.3002 to l.3003); MuLan 2013 lists this result as a separate entry, "the MuLan commissioning measurement" (mulan.tex l.3011). The two share the collaboration, the PSI πE3 beam line, the kicker cycle, the detector ball, the AK-3 material, the time origin and the core of the fit form. They differ in the year, the data, the electronics (discriminators and TDC against waveform digitizers), the clock setting (190.2 MHz against 451.0 MHz), the target disk and its placing (outside vacuum here), the extinction (260 against ∼900), and the TDC factor in the fit. The gain systematic of this paper was set with the later waveform digitizers (l.390 to l.396).

**5. The value.** τ_μ = 2.197 013(21)(11) μs, that is 2 197 013 ps ± 21 ps (stat) ± 11 ps (syst), "11.0 ppm" (l.457 to l.458); the abstract prints "2.197 013(24) μs". THROUGH A MODEL (Eq. 4 fit, pileup correction, +1 ppm duplicate-hit correction).

**6. Difference from MuLan 2013** (exact arithmetic on printed values): 2 197 013 ps − 2 196 980.3 ps = +32.7 ps (= 327/10 ps). Beside it: this paper ± 21 ps (stat) ± 11 ps (syst), and √(21² + 11²) = √562 = 23.706539182259396168742989 ps (reader's arithmetic; the abstract prints "(24)"); MuLan 2013 ± 2.2 ps (2.1 stat, 0.7 syst).

## 10. Not read

- The journal's typeset version (PRL 99, 032001); only arXiv v2 ("As published version") was read. arXiv v1 was not read.
- Fig. 2 (`Detector3DV3.eps`, an embedded image) was not viewed. Fig. 1 was read only through its drawn text strings; no point was turned into a value.
- The cited works, among them the kicker papers, the AK-3 μSR measurement (a private communication), SRIM, the four earlier lifetime measurements, van Ritbergen and Stuart, and the MuCap companion Letter.

Nothing in the untrusted folder was run.
