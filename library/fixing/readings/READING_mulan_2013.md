# READING: mulan_2013

Reader: Claude, one reader, one source, 18 December 2026. Brief: `fixing\BRIEF_source_reading.md`. Map blocks served: COL-015, COL-016, COL-017 (`fixing\FIXING_MAP_v0.1.md`); reference entries COL-015, COL-016, COL-017, OBS-075, OBS-076 (`theory_repo\library\THREE_OBJECTS_NUMERICALLY_DEFINED.md`); inventory rows O-075, O-076 (`fixing\OBSERVATIONS_ON_FILE_v0.1.md`).

Places are given as the section title, the equation's or table's number in the arXiv TeX (with its TeX label), and the line in the saved `mulan.tex` (written "l.N"). Equation numbers are the reader's own numbering of the TeX's numbered equations, in order; the journal's typeset numbering was not seen.

---

## 1. The source

- Authors: V. Tishchenko, S. Battu, R.M. Carey, D.B. Chitwood, J. Crnkovic, P.T. Debevec, S. Dhamija, W. Earle, A. Gafarov, K. Giovanetti, T.P. Gorringe, F.E. Gray, Z. Hartwig, D.W. Hertzog, B. Johnson, P. Kammel, B. Kiburg, S. Kizilgul, J. Kunkle, B. Lauss, I. Logashenko, K.R. Lynch, R. McNabb, J.P. Miller, F. Mulhauser, C.J.G. Onderwater, Q. Peng, J. Phillips, S. Rath, B.L. Roberts, D.M. Webber, P. Winter, B. Wolfe (MuLan Collaboration) (l.90 to l.162).
- Title: "Detailed Report of the MuLan Measurement of the Positive Muon Lifetime and Determination of the Fermi Constant" (l.84).
- Journal: Phys. Rev. D 87, 052003 (2013); DOI 10.1103/PhysRevD.87.052003 (as the arXiv page links it).
- arXiv: 1211.0960 [hep-ex], v1 only, submitted Mon, 5 Nov 2012 18:12:19 UTC; arXiv comment: "Submitted for publication in Phys. Rev. D (32 pages, 28 figures, 5 tables)".

## 2. How read

| File saved (in `fixing\readings\source_mulan_2013_untrusted\`) | Fetched from | When (UTC) | sha256 |
|---|---|---|---|
| `abs_1211.0960.html` (the arXiv abstract page) | https://arxiv.org/abs/1211.0960 | 2026-12-19T02:51:32Z | 2a829f6f5fb6ceafcdf5fb7e260678dd6e9e67178f8966af415a3aeae6c8910a |
| `eprint_1211.0960.bin` (gzip tar of the TeX source, 973257 bytes) | https://arxiv.org/e-print/1211.0960 (redirected to https://arxiv.org/src/1211.0960) | 2026-12-19T02:51:33Z | 1b828f8c559843d752f99e7563fbf9ea708b2cf4f97381ced09bb1e9e06b91ac |
| `extracted\mulan.tex` (3364 lines), unpacked from the tar | (from the tar) | same | 81cde656e4c9e138e61ecf796f814cc3427c4918d1b329bec2dab4797101aa5f |
| `extracted\mulan.bbl` (608 lines), unpacked from the tar | (from the tar) | same | 6445e026059673e69f0a77a7de693f05b241ac9e34ac01ffcd99d20f51188ab9 |
| `extracted\figs\fig_*.pdf` (37 figure files), unpacked from the tar | (from the tar) | same | listed in section 11 |

Local time of the fetch: 2026-12-18 18:51 (UTC−8). Client: curl with a generic user agent.

What was read:
- `mulan.tex`: all 3364 lines, every section, every table, every footnote.
- `mulan.bbl`: the entries of the cited lifetime measurements and of the 1998 PDG review (l.131 to l.215, l.489 to l.510).
- The 37 figure files: not seen as pictures (this machine cannot view PDF pages). For each, a plain text extraction of its text strings (axis titles, tick labels, legends, and numbers printed inside the figure) was made with a small Python script kept outside the untrusted folder (`python -I -B -X utf8`, zlib inflation of the content streams, the strings drawn by the PDF text commands Tj and TJ). For Figs. 16a, 16b and 22 the number of drawn circle markers was also tallied from the drawing streams. No coordinates were turned into values.

The version read is arXiv v1, the submitted version. The journal's typeset version (PRD 87, 052003) was not read; whether its text, numbers or equation numbering differ from v1 is not known to this reader.

## 3. What was done

Apparatus (Section III "Experimental setup", l.572 to l.1210):
- Beam: the πE3 beamline at PSI's 590 MeV proton cyclotron (1.4 to 1.8 mA protons); "surface" μ⁺ from π⁺ decay at rest in the production target, "nearly 100% longitudinally polarized" (l.574 to l.627). Central momentum 28.8 MeV/c, momentum bite "∼2.6% (σ)" (l.750 to l.751).
- Time structure: an electrostatic kicker imposed a "fill cycle" of "a 5 μs-long, beam-on accumulation period followed by 22 μs-long, beam-off measurement period" (l.584 to l.586); kicker cycle frequency "about 37 kHz", transition time between ground and ±12.5 kV "67 ns" (l.689 to l.693). Fig. 6 caption: "T_A = 5 μs beam-on accumulation period and the T_M = 22 μs beam-off measurement period" (l.745 to l.746).
- The time origin, in the source's words: "The time structure was important in avoiding the need to associate decay positron with parent muons, a requirement that limited earlier experiments using continuous muon beams. Rather, the time of the decay positrons are associated with the beam-off transition." (l.587 to l.592).
- Rates: "the instantaneous flux [SOURCE TERM] of surface muons at the stopping target was about 8 MHz" during accumulation; "This rate yielded about 40 stopped muons per accumulation period and 15 detected positrons per measurement period." (l.752 to l.756). During the measurement period the muon rate was reduced by an "extinction" factor "ε ∼ 900" (l.762 to l.764).
- Targets (l.786 to l.870): 2006 run (R06): Arnokrome-III (AK-3) ferromagnetic alloy disk, 200 mm diameter, 0.5 mm thick, magnetized in its plane, internal B "approximately 0.4 T", μ⁺ precession "∼50 MHz"; SRIM mean range 0.17 mm. 2007 run (R07): single-crystal quartz (SiO₂) disk, 130 mm diameter, 2.0 mm thick, in a "130-G transverse B field" [SOURCE TERM] from a Halbach ring of 24 neodymium magnets; muonium precession "roughly 180 MHz", μ⁺ "roughly 1.8 MHz"; SRIM mean range 0.53 mm; an AK-3 annulus covered the region outside the quartz disk. The beam pipe was lined 67 cm upstream with 0.3 mm AK-3 foil.
- Detector (l.887 to l.1000): 170 triangular pairs of plastic scintillator tiles (inner and outer, 3 mm BC-404), "truncated icosahedral (soccer ball) geometry", inner radius "approximately 40.5 cm", "approximately 70% of 4π steradians"; geometrically opposite tile pairs at (θ, φ) and (180° − θ, φ + 180°); 29 mm PMTs (296 tiles Photonis XP 2982, 44 tiles Electron Tube 9143).
- Digitizers (l.1021 to l.1102): 340 channels, "450 MHz sampling-rate, 8-bit resolution" waveform digitizers (WFDs); above a threshold, "a time stamp, fill cycle number, and contiguous block of 24 ADC samples were written to memory" (l.1053 to l.1054).
- Clock (l.1104 to l.1134): an Agilent E4400 with a temperature-controlled crystal oscillator, "stability better than 0.1 ppm"; digitizer sampling and kicker timing "derived from completely independent, free running, clock systems" (l.1122 to l.1125); the collaboration was blinded to the clock frequency, known to be "451.0 ± 0.2 MHz" until unblinding (l.1127 to l.1131).
- Data acquisition (l.1144 to l.1210): "data segments" of 5000 consecutive fill cycles, each "a complete, deadtime-free" set of every over-threshold pulse, with "roughly 2-4 ms" deadtime between segments (l.1154 to l.1161).

Procedure (Section IV "Data preparation", l.1212 to l.1802; Section V "Lifetime Analysis", l.1804 to l.2925):
1. Pulse fitting: each digitized waveform is fitted with a per-tile pulse template (0.022 ns sampling) by least squares, Eq. (9) (label `e:pulsefitting`, l.1343), D = Σ[S_i − P − Σ A_j f_i(t_j)]²; pulses with amplitude below 35 "ADC counts" are rejected (l.1377).
2. Hit definition: a per-tile amplitude threshold A_thr at the valley between noise and the positron peak, from a fit of "the convolution of a Landau function and a Gaussian peak plus a linear background term" (l.1407 to l.1410); an "artificial deadtime" (ADT) after each hit; inner-outer coincidences within ±1 ADT; "The coincidence time is defined as the time corresponding to the later hit of the inner-outer pair." (l.1463 to l.1464).
3. Histograms: "per-run, per tile-pair, histograms of inner singles, outer singles and inner-outer coincidence times" (l.1486 to l.1487).
4. Histogram corrections: pileup (shadow windows), gain variation, hit multiplicity (section 5 below).
5. Fits (section 5 below), consistency checks, systematic studies, the ADT → 0 extrapolation, and the combination of R06 and R07.

## 4. What an instrument registered

The instruments registered, for each over-threshold pulse in each of 340 tile channels: a time stamp, a fill cycle number, and a block of 24 (or more) 8-bit ADC samples at about 450 MHz (l.1051 to l.1054, l.1069 to l.1076). From these the times of positron hits are obtained by the template fit of step 1 (a model of the pulse; see section 5). The source prints none of the waveforms or hit lists as numbers.

Numbers the source prints that are tallies of registered coincidences (after the pulse fit and the cuts):

- "Approximately 1.6 × 10^{12} positrons were accumulated" (abstract, l.178).
- "The data obtained from the 2006 production run (R06) using the AK-3 target has 1.1×10^{12} decay positrons and the data obtained from the 2007 production run (R07) using the quartz target has 5.4×10^{11} decay positrons." (l.1223 to l.1226). "The R06(R07) data were recorded in runs of duration 2(10) minutes and size 2(10) GBytes, each containing about 4×10^{7}(2×10^{8}) positrons. In total they yielded about 130 terabytes of raw data." (l.1227 to l.1230). "About 1.2% of runs were rejected by integrity checks." (l.1289).
- Table I (label `tbl:R07:DS`, l.1257 to l.1283), copied whole:

| data subset | detector position x [cm] | y [cm] | z [cm] | magnet orientation | detected positrons |
|---|---|---|---|---|---|
| R06-A | 0 | 0 | 0 | L | 6.1 × 10^11 |
| R06-B | 0 | 0 | 0 | R | 5.0 × 10^11 |
| R07-A | 0 | 0 | 0 | L | 2.1 × 10^11 |
| R07-B | 0 | 0 | 0 | R | 2.4 × 10^11 |
| R07-C | 1.0 | -1 | 0 | L | 3.2 × 10^10 |
| R07-D | 0.5 | -1 | 0 | L | 1.4 × 10^10 |
| R07-E | 0.5 | 0 | 0 | L | 3.0 × 10^10 |
| R07-F | 0.5 | -0.5 | 0 | R | 1.8 × 10^10 |

  Caption: "The magnetic field [SOURCE TERM] orientation is denoted L for beam-left and R for beam-right. The detector position represents the different coordinates of the geometrical center of the detector relative to the surveyed intersection of the beam axis with the target disk."

- The time histogram itself: plotted, not printed as numbers. Fig. 16 (labels `fig:AK3fit`, l.1864 to l.1872), caption: "Three-parameter fit to the entire AK-3 dataset. The upper panel shows both the measured data and the fit function and the lower panel shows the normalized residuals between the data points and the fit function." Text extracted from `fig_16a.pdf`: horizontal axis "time (μs)", ticks 0 to 22; vertical axis "counts per 17.7 ns", logarithmic ticks 10^7, 10^8, 10^9, 10^10. From `fig_16b.pdf`: horizontal "time (μs)", 0 to 22; vertical "standard deviations", −6 to 6. The drawing stream of `fig_16a.pdf` holds 1203 filled circle markers; that of `fig_16b.pdf` holds 1189. These are drawn points; their values were not read off.
- The bin width: the text does not state it. It stands only on Fig. 16a's vertical axis: "counts per 17.7 ns". (The text uses "8 c.t. (17.7 ns)" for the multiplicity interval, l.1780 to l.1781.)
- Other registered quantities the source prints (each a tally, a time difference or an amplitude from the pulse fit):
  - inner-outer time difference resolution "0.55 ns (1 σ)" (l.1445 to l.1446);
  - "Overall about 27% of inner hits are singles and about 3% of outer hits are singles." (l.1587 to l.1588);
  - digitized "islands": two-pulse fraction "roughly 1×10^{-2}", zero-pulse "roughly 7×10^{-4}" (l.1383 to l.1384);
  - detector gain (Landau most probable value) versus measurement time: "a gain variation of roughly 5×10^{-4} over the measurement period" (l.1687); Photonis PMTs "duration ∼25 ns and fractional gain change ∼1%", Electron Tube PMTs "duration ∼250 ns and fractional gain change ∼1%" after a preceding pulse (l.1741 to l.1744);
  - time pick-off from the laser system: "the average time pick-off was found to change by less than 0.25 ps over the measurement period" (l.2654 to l.2655);
  - upstream stops: "(0.5 ± 0.1)%" stopping fraction at the pipe constriction (l.2838 to l.2839), "(0.10 ± 0.05)%" in the 20.2 cm pipe (l.2846 to l.2847), "less than a 1.0% upstream stopping fraction" combined (l.2849 to l.2850); a dedicated upstream-stop dataset of "∼2×10^{10} stops" (l.2853);
  - kicker voltage drift limits "ΔV < 300 mV (R06) and ΔV < 150 mV (R07)" (l.2881);
  - master clock against "a calibrated rubidium frequency standard": "The observed deviations were less than 0.03 ppm over the duration of the experiment." (l.2919 to l.2923).

## 5. What came through a model

### 5.1 From waveforms to hit times
- Pulse times and amplitudes: least-squares fit of templates, Eq. (9) (`e:pulsefitting`, l.1343); "it assumes the pulse shape is independent of pulse amplitude" (l.1299 to l.1300). Templates built using "the independence of the positron arrival times and the digitizer clock phase" (l.1311 to l.1314), Eq. (8) for the sub-sample pseudo-time (l.1326).
- Thresholds A_thr from a Landau-and-Gaussian fit (l.1407 to l.1410), re-calculated "every 100(10) runs in R06(R07)" (l.1412).
- Inner-outer time offsets from Gaussian fits (l.1447 to l.1451).

### 5.2 Corrections to the histograms, before the fit (Section IV.C "Histogram corrections", l.1489 to l.1802)
- Pileup. The source writes the measured distribution for "a parent time distribution N(t) ∝ e^{−t/τ_μ}" as Eq. (10) (`eq:muprime`, l.1508): N′(t) ∝ e^{−t/τ_μ} − r e^{−2t/τ} + ..., "where the second term represents the leading-order pileup losses having a magnitude r that depends on the beam rate and the ADT." (The source's r here is its pileup magnitude.) The lost hits are restored with "shadow windows": measured hits at the same times in neighbouring fills (l.1514 to l.1526). Sizes, for ADT = 6 c.t. (13.3 ns), as printed:
  - leading-order: "ranges from roughly 10^{-3} at the start of the measurement period to roughly 10^{-7} at the end" (l.1529 to l.1531);
  - second-order: "roughly 10^{-6} at the start ... completely negligible by the end"; time dependence e^{−3t/τ} "For a parent time distribution e^{−t/τ}" (l.1557 to l.1563);
  - "extended" pileup (timing jitter): "roughly 10^{-5} at the start ... completely negligible by the end"; e^{−2t/τ} (l.1574 to l.1579);
  - accidental coincidences: "roughly 10^{-5} at the start ... negligible by the end"; e^{−2t/τ} (l.1596 to l.1602).
  - Check by Monte Carlo: lifetimes for ADT 5 to 68 c.t. (11 to 151 ns) "are in agreement to a precision ±0.1 ppm" (l.1623 to l.1625; Fig. 13, vertical axis "τ_fit − τ_input (ps)", −1 to 1).
- Gain variation: Eq. (11) (`eqn:gainchange`, l.1698): ΔN = 2 N_thr ΔA_MPV (A_thr / A_MPV), with the measured MPV versus measurement time (in 220 ns windows, cosmic-ray amplitude distribution from the last 220 ns window subtracted, l.1657 to l.1667). Two variants: direct conversion of the measured ΔA_MPV, or a fit of the MPV to "an empirical function" (l.1711 to l.1720). Size: "For the normal amplitude threshold A_thr, the lifetime shifts resulting from gain variations are 0.50 ± 0.25 ppm (R06) and 0.53 ± 0.25 ppm (R07)." (l.2660 to l.2661); per PMT type "+5.0 and −0.2 ppm for the R06 dataset and +5.3 and −0.1 ppm for the R07 dataset" (Electron Tube, 22 tile pairs; Photonis, 148 tile pairs) (l.2664 to l.2666).
- Hit multiplicity: Eq. (12) (l.1792): R = [(N_1 + N_2) e^{−t/τ_μ} + (C_1 + C_2)] / [(N_1 + 2N_2) e^{−t/τ_μ} + (C_1 + 2C_2)]; "The ratio R decreases from 0.97 at early times ... to 0.96 at late times"; the Poisson uncertainties of the bins "are inflated by 1/√R"; "this correction only affects the uncertainty on the lifetime and the χ² of the fit---not the value of the lifetime." (l.1795 to l.1802).
- Below-threshold "pile-on" and "pile-down": "estimated by Monte Carlo simulation to be less than 0.2 ppm" and "compensated by the application of the gain correction" (l.2606 to l.2615).

### 5.3 The fit functions (Section V.A "Fitting procedures in AK-3 and quartz", l.1816 to l.2094)

The elementary function, Eq. (13) (`eq:fitfunction`, l.1821 to l.1826):

N(t) = N e^{−t/τ_μ} + C

"where τ_μ is the muon lifetime, N is a normalization constant and C represents the flat background."

Common settings: "In all cases the benchmark fits use histograms prepared with an artificial deadtime 6 c.t. (13.3 ns) and the aforementioned correction procedures for pulse-pileup, gain changes and hit-multiplicities. The nominal fit start and stop times are t_start = 0.22 μs and t_stop = 21.12 μs, a range which begins and ends at a safe interval from the beam (kicker) transitions." (l.1833 to l.1840).

AK-3 (R06): "The summed tile-pair time histogram is fit to Eqn. [13], the lifetime result thereby relying on sufficient cancellation of μSR effects by spin dephasing, target choice and detector geometry." (l.1848 to l.1852). Three free parameters (N, τ_μ, C). Result of the benchmark fit (R06-A + R06-B): "τ_μ = 2 196 980.1 ± 2.5 ps", "χ²/dof of 1224/1185" (l.1856 to l.1857). R06-A: "2 196 979.2 ± 3.4 ps"; R06-B: "2 196 981.3 ± 3.8 ps" (l.1876 to l.1877).

Quartz (R07), two steps:
- Step one, Eq. (14) (`eq:Lambda:d`, l.1897), for each of the 170 tile-pair histograms:
  N(t) = N e^{−t/τ_eff} [1 + f(t)] + C,
  with Eq. (15) (`eq:Lambda:d2`, l.1905): f(t) = A sin θ_B P_2 e^{−t/T_2} sin(ωt + φ).
  Free: τ_eff, N, P_2, φ, C. Fixed: T_2 and ω, "to the weighted averages of their best-fit values from an initial 7-parameter fit to a sub-set of tile-pairs having large TF signals"; "The asymmetry parameter is always set at A = +1/3." (l.1917 to l.1924). Table II caption: "T_2 = 4.7 μs is fixed" (l.2024).
- Step two, Eq. (16) (`eq:fitfunction:sophisticated`, l.1933): τ_eff(θ_B, φ_B) = τ_μ (1 + δ(θ_B, φ_B)), with Eq. (17) (`eq:fitfunction:sophisticated2`, l.1945): δ(θ_B, φ_B) = τ_μ (P_1 / T_1) A cos θ_B, which the source says "holds when T_1 / P_1 ≫ τ_μ" (l.1938 to l.1939). Free: τ_μ and P_1. Fixed: "T_1 = 28 μs" ("a choice that influences the "best-fit" value for the polarization P_1 but not τ_μ", l.1960 to l.1963); A(θ_B, φ_B) "obtained from a GEANT simulation", "The asymmetries range from +0.30 to +0.40." (l.1969 to l.1971); the difference from using A = 1/3 is "0.11 ppm" (l.1972 to l.1973). Tile coordinates are taken relative to the stopping distribution's centre, offsets known "to a precision of ±2 mm" (l.1975 to l.1980).

Sizes of the μSR terms, as printed: TF relative amplitude in production quartz data "only ∼10^{-3}" (l.2218 to l.2219); LF relative amplitude "only 10^{-4}" (l.2268 to l.2269); "the longitudinal polarization is P_1 ≤ 0.01 and longitudinal relaxation constant is T_1 = 28 ± 8 μs" (footnote, l.1940 to l.1941); in AK-3 "The LF μSR effect on the fitted lifetime versus detector coordinate θ is roughly 10 ppm" and is expected to "cancel in sums of opposite tile pairs" (l.2159 to l.2183).

Table II (label `tbl:R07:fitsummary`, l.2017 to l.2083), copied whole:

| parameter | R07-A | R07-B | R07-C | R07-D | R07-E | R07-F |
|---|---|---|---|---|---|---|
| P_2 × 1000 | 2.54±0.02 | 2.45±0.02 | 2.35±0.05 | 2.51±0.07 | 2.28±0.05 | 2.54±0.06 |
| ω (Rad/μs) | 11.4440 ± 0.0061 | 11.5342 ± 0.0066 | 11.570 ± 0.016 | 11.489 ± 0.019 | 11.579 ± 0.016 | 11.498 ± 0.018 |
| P_1 × 1000 | 1.3±0.2 | 1.6±0.2 | 1.3±0.4 | 1.2±0.7 | 0.7±0.5 | 1.5±0.6 |
| τ_μ (ps) | 2196981.93 ± 5.86 | 2196980.94 ± 5.51 | 2196975.43 ± 15.11 | 2196967.24 ± 22.79 | 2196985.33 ± 15.66 | 2196991.11 ± 20.40 |
| χ²/dof | 200.9/168 | 174.2/168 | 154.9/168 | 153.0/168 | 167.1/168 | 172.1/168 |
| beam x (cm) | -0.3 | -0.4 | -1.4 | -0.7 | -0.9 | -1.0 |
| beam y (cm) | -0.3 | 0.1 | 0.9 | 0.75 | -0.1 | 0.6 |
| beam z (cm) | 0.07 | 0.06 | 0.06 | 0.06 | 0.06 | -0.1 |

The χ²/dof of the 170 time fits for R07-A "has an average 1.0" (l.2005 to l.2006; Fig. 18, axis 0.6 to 1.4).

### 5.4 After the fit (Sections V.D and VI)
- ADT → 0 extrapolation: before the pileup correction the lifetime rises by "10.5 ppm/ns (R06) and 10.6 ppm/ns (R07)", after it by "0.008 ppm/ns (R06) and 0.007 ppm/ns (R07)" (l.2488 to l.2490). "Although no conclusive explanation for the ADT-dependence of the fitted lifetime is identified, the observed variation of τ_μ versus ADT is clearly linear." The extrapolation "yields a decrease in τ_μ of 0.11 ppm for the AK-3 data and 0.10 ppm for the quartz data"; uncertainty "±0.2 ppm" (l.2535 to l.2547).
- Upstream stops: "When the upstream stop data and the production data are added in proportions of 1:100 the lifetime decreases by 0.1 ppm." (l.2858 to l.2860).
- Beam extinction: a simulation that generates "an exponential decay curve with a time-dependent background due to extinction variation" and fits it "to an exponential decay curve with a time-independent background" (l.2899 to l.2903); limits "0.20 ppm (R06) and 0.07 ppm (R07)" (l.2908 to l.2909).
- Table III (label `tbl:syst:muSR`, l.2759 to l.2783), quartz μSR systematic contributions, copied whole: ω 0.003; T_2 0.021; (θ_B, φ_B) 0.004; δx 0.19; δy 0.001; δz 0.001; A 0.05; Total uncertainty 0.20 (all δτ_μ in ppm).
- Table IV (label `tbl:ErrorTable`, l.2952 to l.2982), copied whole:

| Uncertainty | R06 (ppm) | R07 (ppm) |
|---|---|---|
| Kicker stability | 0.20 | 0.07 |
| μSR distortions | 0.10 | 0.20 |
| Pulse pileup | 0.20 (common) | |
| Gain variations | 0.25 (common) | |
| Upstream stops | 0.10 (common) | |
| Timing pick-off stability | 0.12 (common) | |
| Master clock calibration | 0.03 (common) | |
| Combined systematic uncertainty | 0.42 | 0.42 |
| Statistical uncertainty | 1.14 | 1.68 |

  Caption: "The uncertainties listed in single-column format are common uncertainties and those listed in two-column format are uncorrelated uncertainties."
- Results, Eqs. (20) to (22) (l.2986 to l.3005), "after the −0.11 ppm (R06) and −0.10 ppm (R07) adjustments for the ADT = 0 extrapolation":
  - τ_μ(R06) = 2 196 979.9 ± 2.5 (stat) ± 0.9 (syst) ps
  - τ_μ(R07) = 2 196 981.2 ± 3.7 (stat) ± 0.9 (syst) ps
  - τ_μ(MuLan) = 2 196 980.3 ± 2.1 (stat) ± 0.7 (syst) ps, "obtained from the weighted average of the individual R06/R07 values with the appropriate accounting for the correlated uncertainties. The result corresponds to an overall uncertainty in the muon lifetime of 2.2 ps or 1.0 ppm." (label `finalresult`).
- The Fermi constant, Eq. (23) (`eq:gf_inversion`, l.3095): G_F = √[(192π³ / (τ_μ m_μ⁵)) · 1/(1 + Δq^(0) + Δq^(1) + Δq^(2))], "derived using the V-A current-current Fermi interaction with QED corrections evaluated to 2-loop order" (l.3091 to l.3093). Inputs as printed: ħ = 6.582 119 28(15) × 10^{-25} GeV·s; m_μ = 105.658 371 5(35) MeV; m_e/m_μ = 4.836 331 66(12) × 10^{-3}; α(m_μ) = 1.0/135.902 660 087(44); α(0) = 1.0/137.035 999 074(44); Δq^(0) = −187.1 ppm; Δq^(1) = −4233.7 ppm; Δq^(2) = +36.3 ppm; an added "−0.4 ppm" (Pak and Czarnecki) (l.3108 to l.3156). Result, Eq. (24): "G_F(MuLan) = 1.166 378 7(6) × 10^{-5} GeV^{-2} (0.5 ppm)" (l.3163 to l.3164). F(ρ) = 0.99981295 (l.3214). "The above extraction of G_F from τ_μ is based on the assumption of the V−A chiral structure of the charged-current interaction." (l.3222 to l.3223).
- Free μ⁺ against muonium: "the resulting difference between their lifetimes to be only ∼0.6 parts-per-billion" (a calculation by Czarnecki, LePage and Marciano, cited, l.3258 to l.3264); the annihilation μ⁺e⁻ → ν̄_μ ν_e "is only 10^{-13} of the muon decay rate" (an SM prediction, cited, l.3275 to l.3278). Both are calculations cited by the source, not readings of this experiment.

## 6. The numbers the map asks about

| Map's number | What the source prints, with place | Mark |
|---|---|---|
| O-075 / OBS-075: "2.1969803(22) μs"; "2196980.3(2.2) ps" | "τ_μ(MuLan) = 2 196 980.3(2.2) ps (1.0 ppm)" (abstract, l.180); "τ_μ(MuLan) = 2 196 980.3 ± 2.1 (stat) ± 0.7 (syst) ps" (Eq. (22), l.2999); "2.196 9803 ± 0.000 0022" μs, "R06+R07" (Table V, l.3041) | THROUGH A MODEL: Eq. (13) on R06; Eqs. (14) to (17) on R07; after the histogram corrections of 5.2, the ADT → 0 extrapolation (−0.11 ppm, −0.10 ppm) and the "weighted average" with correlated uncertainties |
| The "(22)" uncertainty | "2.1 (stat) ± 0.7 (syst)"; "overall uncertainty ... of 2.2 ps or 1.0 ppm" (l.2999 to l.3005) | THROUGH A MODEL (statistical part from the fits, with bin uncertainties inflated by 1/√R; systematic part from Table IV) |
| COL-015's λ_μ = 455170.22(46) s⁻¹ (and 10000000000000/21969803 s⁻¹) | Not printed. The source names the rate only as "Λ_o = 1/τ_{μ+}" (l.3289) and states its precision: "a precision of 1 ppm or 0.5 s^{-1} in Λ_o" (l.3300 to l.3302) | The value on file is the file's own inverse of the source's τ_μ, not a printed number of the source |
| R06 and R07 apart | 2 196 979.9 ± 2.5 ± 0.9 ps; 2 196 981.2 ± 3.7 ± 0.9 ps (Eqs. (20), (21)); Table V: "2.196 9799 ± 0.000 0027" (R06), "2.196 9812 ± 0.000 0038" (R07) | THROUGH A MODEL |
| COL-016 / COL-017's "primary positron time histograms, exposure and corrections" | Histograms plotted only (Fig. 16a: "counts per 17.7 ns", 0 to 22 μs, log scale; 1203 drawn markers in the file); bin contents not printed; exposure given only as the numbers of positrons (l.1223 to l.1230; Table I) and "about 40 stopped muons per accumulation period" (l.755); corrections described with sizes (5.2) but not tabulated bin by bin | The histograms are tallies of fitted pulse times (RAW after the pulse-template fit and the cuts); the corrected histograms are THROUGH A MODEL (shadow windows, Eq. (11)) |
| The fitted form (COL-017) | Eq. (13): N(t) = N e^{−t/τ_μ} + C (l.1822) | The model itself |
| O-076 / OBS-076: PDG 2026 "(2.1969811+-0.0000022)E-6" s | Not in this source (2012). The source prints its own "weighted average of all results in Table V": "τ_μ = 2 196 981.1 ± 2.2 ps with a chi-squared χ²/dof = 2.7" (l.3079 to l.3081) | THROUGH A MODEL (an average that includes MuLan's own entries) |

## 7. What is independent of what

- R06 and R07 are separate data (different years, targets, B settings), but share the detector, the clock, the analysis and five common systematic contributions (pulse pileup 0.20, gain variations 0.25, upstream stops 0.10, timing pick-off 0.12, master clock 0.03 ppm; Table IV). The final τ_μ(MuLan) uses both.
- Every consistency check in the source (start-time scan, run-by-run deviations, θ distributions of opposite-pair sums, the quartz configurations of Fig. 25, the ADT scan) refits the same MuLan histograms. They test the internal consistency of one data set; none is a reading independent of MuLan's data.
- G_F(MuLan) is obtained from τ_μ(MuLan) through Eq. (23); it carries no information independent of τ_μ.
- The time dependences of the pileup corrections are written "For a parent time distribution e^{−t/τ}" (l.1560, l.1576, l.1600); the shadow-window correction itself uses measured hits from neighbouring fills (l.1514 to l.1517). The beam-extinction limit comes from a simulation that generates and fits an exponential (l.2899 to l.2903).
- Webber et al. 2011 (Phys. Rev. Lett. 106, 041803; arXiv:1010.0991), cited at l.379 as the letter on the "2006-2007 production measurements", reports the same data; it is not independent.
- Chitwood et al. 2007 (Phys. Rev. Lett. 99, 032001; arXiv:0704.1981) is MuLan's "2004 commissioning measurement" (l.377 to l.379): a different data set from the same collaboration and beam line, with an earlier target arrangement (l.771 to l.775).
- Barczyk et al. 2008 (FAST Collaboration, Phys. Lett. B663, 172; arXiv:0707.3904) is a different experiment at PSI, with "a finely-segmented active target" and "somewhat higher continuous beam rates" (l.369 to l.373).
- Bardin et al. 1984 (Phys. Lett. B137, 135), Giovanetti et al. 1984 (Phys. Rev. D29, 343), Balandin et al. 1974/1975 (Sov. Phys. JETP 40, 811, and a 1974 Zh. Eksp. Teor. Fiz. entry with no volume in the bibliography), Duclos et al. 1973 (Phys. Lett. B47, 491) are earlier experiments. The bibliography lists J. Duclos and A. Magnon among the authors of both Bardin 1984 and Duclos 1973 (mulan.bbl l.153 to l.165, l.489 to l.498).
- The source's "weighted average of all results in Table V", 2 196 981.1 ± 2.2 ps (l.3079 to l.3081), includes MuLan's own entries and is "dominated by our final R06+R07 result". Its digits are the same as O-076's PDG 2026 value, "(2.1969811+-0.0000022)E-6" s. This reading does not say how the PDG formed its value; the source predates it.

## 8. What the source does not say

- No bin contents of any time histogram, in numbers. No data archive, supplementary file, or address for the histograms is named anywhere in the text (a search of the TeX for "http", "archive", "available", "supplementa", "EPAPS", "repository" found none for data; the source's "Supplemental" refers to its own Section V.B and to supplemental runs).
- The histogram bin width is not stated in the text; only Fig. 16a's axis prints "counts per 17.7 ns". The number of bins is not stated. Reader's arithmetic on printed numbers, not the source's: 1185 degrees of freedom for a three-parameter fit gives 1188 fitted bins; the printed range 21.12 − 0.22 = 20.90 μs divided by 17.7 ns gives 1180.790960451977... bins. The printed numbers do not close exactly; the source does not say why.
- The fitted values of N and C (for any fit) are not printed, nor the ratio C/N.
- The fit's N is not compared with any number of stopped muons; the number of stopped muons is given only as "about 40 stopped muons per accumulation period" (l.755). The number of fills, or the total number of stopped muons, is not printed.
- A fraction of stopped muons that never decays is not discussed. The fitted form has no such term (section 9, answer 3).
- The time of each individual muon's stop is not registered; the times are taken from the beam-off transition (l.587 to l.592). The exact offset of t = 0 from the kicker transition is not printed; the transition itself takes "67 ns" (l.693), and the fit starts at 0.22 μs.
- The stop-time scan: "No evidence is seen for either a start-time dependence or a stop-time dependence of the lifetime." (l.2305 to l.2307). The stop times scanned and their results are not printed and no figure shows them.
- The start-time scan's individual values are not printed in the text; they stand only as plotted points in Fig. 22.
- The benchmark start time is printed twice with different digits: "t_start = 0.22 μs" (l.1838) and "the benchmark fit with a start time t_start = 0.2 μs" (l.2300 to l.2301; also the Fig. 22 caption, l.2324).
- The clock frequency after unblinding is not printed ("451.0 ± 0.2 MHz" is what was known while blinded, l.1131).
- The χ² of the quartz fits is printed only as an average ("1.0") of the 170 time fits and as the step-two fits of Table II.
- Fig. 25 (text extracted from `fig_25.pdf`, in file order): R07-A −0.13, 2.51; R07-B 0.32, 2.67; θ = 20° 9.59, 25.00; θ = 12° 3.59, 23.00; θ = 3° 15.59, 22.00; θ = −3° −9.41, 21.00; θ = −9° 3.59, 20.00; R07-C −2.64, 6.88; R07-D −6.37, 10.38; R07-E 1.87, 7.13; R07-F 4.50, 9.29; "z=2cm" 1.70, 3.40, under axis pieces reading Δτ_μ (ppm) and σ. The reference value of Δτ_μ is not stated. Reader's arithmetic: Table II's uncertainties in ppm are 5.86 ps / 2196981.93 ps = 2.667 ppm (R07-A) and 5.51 ps / 2196980.94 ps = 2.508 ppm (R07-B), the reverse of the figure's file order; whether the file order is the drawn order was not checked.
- What the map's COL-017 calls "a survival curve resolved at the opportunity spacing" is not a term of the source. The source's printed time resolutions are: the inner-outer jitter "0.55 ns (1 σ)" (l.1446), the ADC sampling "2.2 ns sampling-interval" (l.1298), the pulse-pair resolution "3 c.t. (6.7 ns)" (l.1429 to l.1431), and the plotted bin "17.7 ns" (Fig. 16a).

## 9. Answers to the questions in the task

**1. What did the instruments register?** Positron hits in a 170-pair, two-layer plastic scintillator array ("approximately 70% of 4π") around a stopping target, digitized at about 450 MHz; each hit's time comes from a template fit, and an inner-outer coincidence's time is "the later hit of the inner-outer pair" (Sections III.C to III.D, IV.A to IV.B). The times are measured from the beam-off transition, over a 22 μs measurement period after a 5 μs accumulation period, and fitted from 0.22 to 21.12 μs, in bins of 17.7 ns (Fig. 16a's axis; not stated in the text). The decays registered are 1.1×10^{12} positrons (R06, AK-3 target) and 5.4×10^{11} (R07, quartz target), about 1.6×10^{12} in all. These tallies and the plotted histograms are the readings. Everything else the source prints (τ_μ, τ_eff, P_1, P_2, ω, G_F) is obtained from them.

**2. By which function?** R06 (AK-3): the summed histogram of all tile pairs is fitted with Eq. (13), N(t) = N e^{−t/τ_μ} + C, with three free parameters. R07 (quartz): Eq. (14), N(t) = N e^{−t/τ_eff}[1 + f(t)] + C with f(t) = A sin θ_B P_2 e^{−t/T_2} sin(ωt + φ), is fitted per tile pair; then Eq. (16), τ_eff = τ_μ(1 + δ), with δ = τ_μ (P_1/T_1) A cos θ_B. The f(t) and δ terms are the μSR corrections (relative amplitudes "∼10^{-3}" and "10^{-4}"). Before the fit come the pileup corrections (10^{-3} falling to 10^{-7}, and 10^{-5}, 10^{-5}, 10^{-6} at the start), the gain correction (0.50 ± 0.25 ppm in R06, 0.53 ± 0.25 ppm in R07) and the multiplicity correction (uncertainties only). After the fit come the ADT → 0 extrapolation (−0.11 ppm in R06, −0.10 ppm in R07) and the average of R06 and R07 (Sections IV.C, V.A, V.D.1, VI.B).

**3. Room for a never-decaying fraction, or a rate that changes with time since the stop?** The fitted form has one exponential with one constant τ_μ, a free normalization N, and a time-independent C ("the flat background"). There is no term for a fraction that never decays, and the source does not discuss one. A muon that never decays emits no positron, so it would add nothing to the histogram. The fit does not compare N with the number of stopped muons (reader's note on the source's Eq. (13) and its definitions). The registered time runs from the beam-off transition, not from each muon's stop ("Rather, the time of the decay positrons are associated with the beam-off transition", l.591 to l.592), so the readings do not carry each muon's time since its stop. On the form of the curve, the source tested these things:
- the start time, from 0.1 to 5.0 μs: "No evidence is seen for either a start-time dependence or a stop-time dependence", with no numbers printed; Fig. 22's axes run −8 to 4 ppm (R06) and −8 to 8 ppm (R07), and its file holds 553 drawn markers;
- the R06 residuals and χ²/dof 1224/1185;
- run-by-run deviations forming "a Gaussian distribution of mean zero and standard deviation 1.0";
- agreement between R06-A and R06-B (2 196 979.2 ± 3.4 ps against 2 196 981.3 ± 3.8 ps), and among the six quartz subsets of Table II;
- the ADT scan (Sections V.A.1, V.C, V.D.1).

**4. Histogram printed?** No bin contents are printed. The histogram is only plotted, in Fig. 16a: "counts per 17.7 ns", logarithmic, 0 to 22 μs, with its residuals in Fig. 16b. The source names no data archive or supplementary file for it. The arXiv source's figure files are vector drawings, with 1203 markers in Fig. 16a and 1189 in Fig. 16b; this reader did not digitize them.

**5. Earlier measurements listed?** Table V (label `tab:mulife`, l.3023 to l.3057) prints, in μs: Barczyk (FAST) 2008, 2.197 083 ± 0.000 035; Chitwood (MuLan commissioning) 2007, 2.197 013 ± 0.000 024; Bardin 1984, 2.197 078 ± 0.000 073; Giovanetti 1984, 2.196 95 ± 0.000 06; Balandin 1974, 2.197 11 ± 0.000 08; Duclos 1973, 2.197 3 ± 0.000 3. The text adds the 1998 PDG average "τ_μ = 2.19703 ± 0.00004 μs", which was "largely determined" by Giovanetti, Bardin and Balandin (l.339 to l.346). The source calls the difference from Chitwood "1.3 σ" and from Barczyk "2.9 σ" ("marginal disagreement") (l.3075 to l.3078). The candidates for a reading that does not use MuLan's data are Barczyk 2008 (a different experiment) and the four pre-1985 measurements. Chitwood 2007 is a separate data set from the same collaboration.

Table V, copied whole: R06+R07 2.196 9803 ± 0.000 0022; R06 2.196 9799 ± 0.000 0027; R07 2.196 9812 ± 0.000 0038; Barczyk 2.197 083 ± 0.000 035 (2008); Chitwood 2.197 013 ± 0.000 024 (2007); Bardin 2.197 078 ± 0.000 073 (1984); Giovanetti 2.196 95 ± 0.000 06 (1984); Balandin 2.197 11 ± 0.000 08 (1974); Duclos 2.197 3 ± 0.000 3 (1973). Caption: "In column one the uncertainty represents the combined statistical and systematic errors." Fig. 28 (file text) plots Balandin 1974, Giovanetti 1984, Bardin 1984, Chitwood 2007, Barczyk 2008, MuLan R06 and MuLan R07; "The result of Duclos et al. is not shown in the figure."

## 10. Not read

- The journal's typeset version (PRD 87, 052003); only arXiv v1 (submitted) was read.
- The figures as pictures. Only their text strings were extracted, and the circle markers of Figs. 16a, 16b and 22 were tallied. No plotted point was turned into a value.
- The cited papers: Barczyk 2008, Chitwood 2007, Webber 2011, Bardin 1984, Giovanetti 1984, Balandin 1974/1975, Duclos 1973, the 1998 PDG review, van Ritbergen and Stuart, Pak and Czarnecki, Czarnecki, LePage and Marciano.
- PDG 2026 (O-076) and the on-disk file `S004_pdg2026_rev_muon_decay_params.pdf` named in the map.
- `fig_7.pdf` (the cutaway drawing) yielded no text strings.

## 11. Figure files saved (sha256), unpacked from `eprint_1211.0960.bin`

fig_1 82b013105e042214f92a82fba914a96263c4755c434d0efb598d2110d403c186; fig_2 59bb6e8f1f3dc53c0e40bbda3a22d3c3c91f6581a3b8457d671584028532934e; fig_3 3a1f78ac41c559c5c4595cf4331c8ff76187156db64ee765e4e0310c2c9d7df6; fig_4 382002bfc4b2c4573c4801581bb4fa3a8412ba599ac6104a47187a14b68f1c11; fig_5 abb29e348ef13ce9e15bb066ff9d294da69a3e5d6d82647ea414da675109f41c; fig_6 70f2369df3444fbb8601f620c17fe38753f579cd29e871e40cb7b1adad1dd2ea; fig_7 842d7e453378884919718fe7fd7d758a0f7f2f9de0d09fba73202abfe6f1d8d5; fig_8a c23713fc5c3255a9452e047394221a374bf5aa6394b703ee3152805a259a354d; fig_8b b446214282dd2ddcf41439141a9d88610899e09927c5dc8566c7179be617d01c; fig_9 71b653693ff81ec45e3ec13868cdccc83e3f6e0035289a72c44d08cea8eda06d; fig_10 313ebcfea9f7c491228a9539eee75a907d1a20af4499ec85fc639861415a4cdc; fig_11 12bcf3dcde56383a842c079f961bac81f10e62191ab5263938d37134a14b2077; fig_12 90c82b3c050f74591adf8085eb48b79776ce4d61d4bd7b600b1bd9704be5c644; fig_13 e4709c3108ff0b799101a7dbea605a186986d708fb3d6bde88058773264721ab; fig_14 34965c0d8abe681053e6e9445544f126759132303ab51080f04cc52bd7fd2a59; fig_15a 1dccaf92c2070cfe8e034a08be78b1052acfbcb5c40876f5ea9965d331883b36; fig_15b fa8578753e25c0d53280ef812fa07e475d18a109fc8d306df9c4b82d979eee89; fig_16a c79f347380940630baba2bbaec1ff6ba46ccf8991febb4c13822e6f8c3156726; fig_16b 617e3d1fe2cd6f5e76d5a69a23065705bcbdce58cd2d7cee879c55ae3babc769; fig_17 7c2bc292cbb2b7cc092715fafc34394b8df263b994a747bb74630f55fbb4f092; fig_18 fe310554fc882a814891f52f802b15f0340761f61d7e7bf3c0c0bd9ed0f747b1; fig_19a f9c0f80bf20c4435ebf25a4e4a050131fcfc0ff0c74514dc6ca088fb97e05a86; fig_19b ebbe4b6b6e6a2db3aa21e53de17594678f2df39d258843cdfe758355029e420e; fig_20a a684877b63fe4b6a0564fec72f035bf00b697c2a7656e1111f6126e8d060eda0; fig_20b 26137dc90793a36444843d4ece1fee447a62cfb20ec0749585fc44fdedc672bc; fig_21a c732768bc0f6f871e4f8a4a0d5b2eb4f96f7c369156e8ec8d0d7c13bb5521430; fig_21b fe746b116fda89b192a74155a58bdee4102156f170c1cd3e67803839b5fecff4; fig_22 ccd88002f6ee91b9f526aad8817c84edfa7e22952ae2e3cbc9f75d6556f14061; fig_23a 10ef29d79ec7bbec2e0f308880e00b85549573dfdb3a668580cb021e369f80ff; fig_23b 6fa58ee419415d342a0de34a3c02b3166383f487cb6f22ba2b8b57363da1efb5; fig_24a 1ed68bb4bf8cbf78680fc124d0b17ad8f5a1c6d53b74e66823ac5352bd0b812e; fig_24b 799f420549b651a5b38779c3ca284ce4439b60e95bdc0ae626f8dc02cde75265; fig_25 aa96a7d07e08be6150a7f4a736592d1509222800f0cb92f3db477f79c00ae9c9; fig_26 816c66d84df6bd3e277885af4f48edb3fb8d55e997708927cd7cb3e0429667b7; fig_27a 82bcf36ffc2f1c5aad1bbf0cb386794ff073851bc699a2ac1d1b8cc3959d7a0f; fig_27b 04156426c3a91422b3c32b195704ef52e3ce90a53b45552074e8d92d777d01b7; fig_28 8cf837f2bbafa7d71056fe6af9e3cbccbed4d53de9c1478eba83747a98a42ec7.

The two helper scripts (text extraction and marker tallies) are in the session scratchpad, outside the untrusted folder; nothing in the untrusted folder was run.
