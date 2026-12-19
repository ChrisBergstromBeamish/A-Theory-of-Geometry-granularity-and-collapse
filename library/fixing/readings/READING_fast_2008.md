# READING: fast_2008

Reader: Claude, one reader, one source, 18 December 2026. Brief: `fixing\BRIEF_source_reading.md`. Map blocks served: COL-015 (its held-out test), COL-016, COL-017 (`fixing\FIXING_MAP_v0.1.md`). The measurement this one would test: `fixing\readings\READING_mulan_2013.md`, τ_μ(MuLan) = 2 196 980.3 ± 2.1 (stat) ± 0.7 (syst) ps, "overall uncertainty ... of 2.2 ps".

Places are given as the section title, and the line in the saved `mulife06.tex` (written "l.N"). The source's displayed equations carry no numbers except Eq. 1 (label `eq_gf`); the two fit functions are unnumbered (`eqnarray*`).

---

## 1. The source

- Authors: A. Barczyk, J. Kirkby, L. Malgeri (CERN); J. Berdugo, J. Casaus, C. Maña, J. Marin, G. Martinez, E. Sánchez, C. Willmott (CIEMAT, Madrid); C. Casella, M. Pohl (Université de Genève); K. Deiters, P. Dick, C. Petitjean (Paul Scherrer Institute). FAST Collaboration (l.114 to l.127).
- Title: "Measurement of the Fermi Constant by FAST" (l.109).
- Preprint number and date on the title page: "CERN-PH-EP/2007-xxx", "July 21, 2007", "Submitted to Physics Letters B" (l.107 to l.129).
- Journal (as the arXiv page gives it): Phys. Lett. B 663, 172-180 (2008); DOI 10.1016/j.physletb.2008.04.006. This is the DOI the Particle Data Group's 2026 database gives for the line "BARCZYK 2008", "(2.197083 +-0.000032 +-0.000015) E-6" s.
- arXiv: 0707.3904, v1 Thu, 26 Jul 2007 11:49:33 UTC (970 KB); v2 Tue, 31 Jul 2007 12:51:41 UTC (971 KB), the version served; arXiv comment "15 pages, 6 figures".

Whether this is the paper of that DOI: it is the arXiv preprint of it (arXiv v2, the submitted text). The journal's typeset text was not read. The preprint's value, "2.197 083 (32) (15) μs" (l.405), has the same digits and uncertainties as the Group's line for this DOI. Whether the journal text differs anywhere else is not known to this reader.

## 2. How read

| File saved (in `fixing\readings\source_fast_2008_untrusted\`) | Fetched from | When (UTC) | sha256 |
|---|---|---|---|
| `abs_0707.3904.html` (arXiv abstract page) | https://arxiv.org/abs/0707.3904 | 2026-12-19T03:54:56Z | dba02b1a3c7104af94ed347ef5c21e5469ba97630f01529c5d53d331573c151d |
| `eprint_0707.3904.bin` (gzip tar of the TeX source, 993801 bytes) | https://arxiv.org/e-print/0707.3904 (redirected to https://arxiv.org/src/0707.3904) | 2026-12-19T03:54:57Z | a2a0fc049e5f7e47cb5b3348b86eb9092e40a28a4090a8e0c79d7c91c662fc02 |
| `extracted\mulife06.tex` (444 lines) | from the tar | same | 277e39372bf5b3bedd6e0e654bc4b9398f068c07c5dc55ab6d540e279ae5c676 |
| `extracted\cernart.cls`, `extracted\cernart.sty` (style files) | from the tar | same | 104a3b83d57556324610fa69517e2294fc739b406521f9f64226a06f57194c69; d15b6f829a0416dac65c768ee939327f7f6914abf785b9a0b199eded4c7d2824 |
| `extracted\graphics\fast_detector.jpg` (Fig. 1) | from the tar | same | be2b9b2a140527dbb763d8df3bb6c68f9a63ec7bda978a03a5f3e20ab81bc4b1 |
| `extracted\graphics\lifetime.pdf` (Fig. 2) | from the tar | same | 1f4dc451bcd48367999a09c25be0cdd9f8c2a2e326f7a544b7a8d4a197bc85f4 |
| `extracted\graphics\residuals.pdf` (Fig. 3) | from the tar | same | 70e2455f411f9d7f421a71cac55fd6308db34c35ee1eda79dd2baf9fcea2ab67 |
| `extracted\graphics\spline.pdf` (Fig. 4) | from the tar | same | 6eac50f0d97ca71fc1deac7e27cf99d22c3a72bbf60252825d96bb0ad752a750 |
| `extracted\graphics\systematics.pdf` (Fig. 5) | from the tar | same | 550d20ae6b3f00c3621f8341c1c9739555bd776b9a16ca493ee6a9328506c36c |
| `extracted\graphics\systematics_musr.pdf` (Fig. 6) | from the tar | same | 47693d846537d8117031462c78a7f9652bc69d0fc9b3ea1385624555ba2a81c3 |
| `extracted\figtext\*.txt`: text layers of the five figure PDFs, made here with `pdftotext -layout` | made on this machine | 2026-12-19 | lifetime d1dd9bebb25c882b21fad85a02f33cb8efced7b6dc22dbc4f19f1aedb7387572; residuals d03568824d0ed792cb963e7b775b3a907676bc55ba5d4d8087299e037822e41c; spline 24755480bd473207642e00449dd6fd3b549d39e32bacb3d685a80095ded589b4; systematics ea1267647d8db1f179bb5507bf58d7619887f894e96f5bd45c29a32c6f20fec6; systematics_musr 6f251dc83fc85ee537739465c400ef3c9c83ac0002def21ed8596b85cd3705bc |

Local time of the fetch: 2026-12-18 19:54 (UTC−8). Client: curl with a generic user agent.

What was read: `mulife06.tex`, all 444 lines (title page, abstract, all six sections, both figure captions and the table, the bibliography). The five PDF figures were read only through their text layers (axis titles, tick labels, legends); no plotted point was turned into a value. `fast_detector.jpg` (a drawing) was not viewed.

## 3. What was done

Apparatus (Section 2 "The FAST detector", l.169 to l.201):
- Beam: "the πM1 secondary beamline of the 590 MeV proton cyclotron at the Paul Scherrer Institute, which generates a 2 mA DC proton beam (100% duty cycle)" (l.171). "A DC π⁺ beam of momentum 165 MeV/c is stopped in the target and the decay times of each π → μ → e decay chain are registered." (l.172).
- Target and detector in one: "a fast imaging target of 32 × 48 pixels constructed from plastic scintillator bars of dimension 4 × 4 × 200 mm³", read by wavelength-shifting fibres on "Hamamatsu H6568-10 position sensitive photomultipliers (PSPMs)", 96 PSPMs each viewing 4 × 4 pixels (l.172). "A wedge-shaped beam degrader ensures that the pion stopping positions are distributed uniformly through the target."; a copper collimator gives a 160 × 100 mm² aperture; "An array 16 finger counters (Z counters), each 10 × 10 × 200 mm², measures the vertical position of the beam particle as it enters the target." (l.172).
- "an 80 G magnetic field across the target" [SOURCE TERM] (l.187).
- Discriminators: dual threshold; low level (LL) for minimum-ionizing particles, sent to the TDCs; high level (HL) for stopping pions and π → μ decays ("4 MeV muon kinetic energy"), sent to the level-2 trigger (l.189).
- Time measurement: "16 CAEN V767 128-channel multihit TDCs"; two hits per channel within "10 ns", but "a longer deadtime of up to several 100 ns occurs before a third hit" (l.191).
- Clock: "The TDCs are driven by an external 30 MHz Rb atomic clock. This defines a precise so-called coarse TDC tick which is then divided by the delay locked loop of the TDC chip into 32 fine TDC ticks, each of 1.041667 ns." (l.191).
- Time window: "between -8 μs and +22 μs relative to the pion stop time" (l.191).
- Triggers: LV1 is "a coincidence of three beam counters (BC1, BC2 and Z) with the accelerator RF signal"; its leading edge "determined by the machine RF pulse (period ∼19 ns)"; LV1 deadtime 50 ns (l.193). LV2 finds the pion stop pixel and a "delayed second pulse---within a 15--100 ns window---on any of the 3 × 3 pixels centred on the pion stop pixel" (the π → μ decay), then reads the TDCs of a 7 × 7 pixel array around it; the muon stop pixel coordinates go into the TDC data (l.195).
- Online analysis: all data are analysed online; "approximately each hour a set of about 1200 separate muon lifetime histograms" are written; "a pre-scaled fraction of the raw events---of order 1% depending on the rate---are recorded for monitoring purposes" (l.197). Raw events are otherwise not kept ("about 7 TB/day", l.197).
- Positron finding: "512 mask topologies in a so-called 5 × 5 superpixel matrix centred on the muon pixel"; "The absolute positron time is taken as the average of all the positron pixels within the superpixel." (l.199).

Procedure (Sections 3 to 6, l.203 to l.398):
1. Event selection: "one and only one positron candidate" in the −8 to 22 μs window; pion stop position inside "an x range of pixels defined by the associated Z counter" (suppresses beam muons, "their range is 21 pixels further than pions"); "42% of the LV2-triggered events are accepted" (l.205).
2. Beam period from the negative-time region (−7000 to −1000 TDC ticks), by folding and by Fourier transform: "18.960051 TDC ticks, with a precision of better than 1 ppm" (l.229).
3. "RF rebinning" of the histogram at that period, "by dividing fractional TDC ticks into the two adjacent bins according to a linear sharing algorithm" (l.229).
4. Binned maximum-likelihood fit of the positive-time region (Section 4, l.233 to l.242).
5. A second analysis with 1-tick bins and a spline description of the background (Section 5, l.261 to l.288).
6. Systematic studies (Section 6, l.291 to l.398).

## 4. What an instrument registered

The instruments registered, for each triggered event, TDC hit times (fine-tick resolution 1.041667 ns) of the low-level discriminator pulses of the PSPM pixels in a 7 × 7 pixel array around the pion stop, plus the pion and muon stop coordinates (l.191 to l.199). Positron times are averages of pixel times inside a mask (l.199). Raw events were kept only as a pre-scaled ~1% sample; the kept product of the full data is the set of histograms (l.197). No bin contents are printed.

Printed numbers that are tallies or registered times:
- "The data were recorded in December 2006 at an average LV2 trigger rate of 30 kHz." (l.205); trigger rates "between 30 and 42 kHz" (l.343); "3 weeks" of data taking (l.337).
- "The muon lifetime histogram for the full data sample of 1.073 × 10^{10} events" (l.205; Fig. 2 caption, l.215; Fig. 2 text layer "1.073 x 1010 events").
- "42% of the LV2-triggered events are accepted for inclusion in the lifetime histograms" (l.205).
- Fine TDC tick "1.041667 ns" (l.191, l.205).
- Beam period "18.960051 TDC ticks" (l.229), obtained by folding and by Fourier transform of the negative-time region (an analysis of registered times).
- Background components in the folded negative region: "muons (-15 TDC ticks), electrons (-9 ticks) and pions (bump near -6 ticks)" (l.278).
- TDC fine-tick non-linearity "with an amplitude of 1 per mil, introducing periodicities of 16 and 32 ticks" (l.231), measured in beam data and in laboratory data "using random flat data" (l.231).
- μSR period "931 TDC ticks (970 ns)" (l.366).
- Rb clock against accelerator RF: "a relative stability of better than 0.5 ppm over the duration of the data taking period" (l.339).
- The histograms themselves: plotted only. Fig. 2 (l.215): "Muon lifetime distribution for the full sample of 1.073 × 10^{10} events, with the data binned by intervals of a) a fine TDC tick (1.041667 ns), and b) an accelerator RF period (∼19 ns)." Text layer of `lifetime.pdf`: panel a vertical "Events /tick", logarithmic 10^4 to 10^6, horizontal "te (TDC ticks)" −5000 to 20000, inset "−5000 −4900 −4800" with "0 20k 40k"; panel b vertical "Events /bin" 10^5 to 10^8, horizontal "te (TDC ticks)" −5000 to 20000.

## 5. What came through a model

### 5.1 The nominal fit (Section 4 "Muon lifetime fit", l.225 to l.259)

The fit function, as printed (l.234 to l.238, unnumbered):

N(t_e) = f_TDC(t_e) ( A e^{−t_e/τ_μ} + B e^{t_e/τ_μ} + C )

"where t_e is the electron time relative to the RF bucket of the beam pion, f_TDC(t_e) accounts for the TDC non-linearity, and the parameters A, B and C describe the amplitude of each component. The first term represents the muon decay signal, the second term accounts for the small exponential rise of the background at the positive edge of the window, and the final term accounts for the flat, uncorrelated background. The free parameters of the fit are A, B, C and τ_μ." (l.239). The form of f_TDC is not printed; its size is "an amplitude of 1 per mil" (l.231).

- Fit: "A binned maximum likelihood fit to the data is performed over the interval from 600 to 20000 TDC ticks", footnote: "Since the histogram is rebinned, the actual fitting region goes from 593.8 to 20008.9 TDC ticks." (l.241).
- Result: "τ_μ = 2109.200 ± 0.031 TDC ticks [2.197 083 (32) μs], with χ²/n_dof = 1.01 for 1020 degrees of freedom, corresponding to 40.1% probability." (l.241).
- Sizes of the terms: "The fitted signal fraction is 96.82%, while the positive exponential contribution is 0.02% and the flat background accounts for 3.15%." (l.242). (Reader's arithmetic: the three sum to 99.99%.)
- Reader's arithmetic, not the source's: (20008.9 − 593.8)/18.960051 = 1024.0004101254790928568704799 bins; 1024 bins less 4 free parameters is 1020, the printed degrees of freedom.
- Reader's arithmetic on the tick conversion: 2109.200 ticks / 0.96 (ticks per ns, from 30 MHz × 32) = 2197.0833333... ns; 2109.200 × 1.041667 ns (the printed rounded tick) = 2197.0840364 ns. The printed "2.197 083" agrees with the first; the source does not state which tick value it used. 0.031 / 0.96 = 0.0322916666... ns, printed "(32)"; 0.014 / 0.96 = 0.0145833333... ns, printed "(15)".

### 5.2 The fine-binned fit (Section 5, l.261 to l.288)

Background from the negative region: folded into one RF period, "well-described using a spline with 150 knots"; the negative region is fitted by "the sum of an exponential, a flat background and the spline", "χ²/n_dof = 1.12 for 5995 degrees of freedom" (l.278). Then (l.280 to l.284, unnumbered):

N(t_e) = f_TDC(t_e) ( A e^{−t_e/τ_μ} + B e^{t_e/τ_μ} f_π(t_e) + C + Spline )

"f_π describes the shape [of the increasing beam pion background near the positive edge of the window]" (l.286; the bracketed words are the source's sentence continued). Free: A, B, C, τ_μ. Range 600 to 16000 ticks. Result: "5.2 ppm below the nominal value" (l.288). No χ² is printed for this fit.

### 5.3 Systematic errors (Section 6, l.291 to l.398)

Table 1 (label `tab_systematics`, l.376 to l.398), copied whole:

| | Source of systematic error | Δτ_μ (ppm) |
|---|---|---|
| 1. | Fit method | −5.2 |
| 2. | Reference time (π vs. μ) | +1.8 |
| 3. | Detector uniformity | +7.6 |
| 4. | Time stability | < 1 |
| 5. | Beam rate | < 1 |
| 6. | TDC performance | < 1 |
| 7. | Muon spin rotation | < 1 |
| | Total | ±6.5 |

Caption: "The total systematic error is obtained by first summing the same-sign errors in quadrature and then taking the average of the absolute values of the positive and negative errors." (Reader's arithmetic: √(1.8² + 7.6²) = 7.8102496759066543941297227 ppm; (7.8102496759066543941297227 + 5.2)/2 = 6.5051248379533271970648614 ppm.)

How each was found, with printed numbers:
- Fit method: start and end points varied, "stable and no associated systematic error can be discerned" (no numbers, l.297); three rebinning algorithms, difference "below 0.1 ppm" (l.299); two TDC corrections, "No effect is observed" (l.301); background phase over one period, "Δτ_μ < 0.1 ppm"; period varied by ±100 ppm, "Δτ_μ < 0.2 ppm" (l.303); four fit methods (χ², likelihood, Kullback-Leibler, absolute residuals), "no differences are found" (l.305); against the fine-binned fit, "Δτ_μ = −5.2 ppm" (l.308). Fig. 5a: lifetime against bin size 1 to 34 ticks; its text layer gives a vertical axis "(ppm)" −30 to 30 and "Bin size (TDC ticks)" 5 to 35.
- Reference time: "The difference of the fitted lifetime values for the two methods (μ start minus nominal π start) is Δτ_μ = +1.8 ppm" (l.312).
- Detector uniformity: sub-samples by PSPM (96), TDC module (16), TDC chip (48), x (26), y (42); sub-samples ">3σ" from the nominal are removed and the lifetime refitted; "The measured lifetimes in two PSPMs deviate by more than 3σ from the nominal value, and the associated systematic error is Δτ_μ = +7.6 ppm." (l.330 to l.332).
- TDC performance: runs with lost fine-tick lock, collected and fitted: "Δτ_μ = 15 ± 60 ppm" (l.347).
- μSR: amplitude in selected directions "about 1 per mil" (l.372); "The μSR signal is seen to be completely absent in the summed data." (l.374).

### 5.4 Final value and the Fermi constant (Section 7, l.401 to l.414)

- "The measured value of the μ⁺ lifetime is therefore 2109.200 ± 0.031 ± 0.014 TDC ticks, i.e. τ_μ = 2.197 083 (32) (15) μs, where the first error is statistical and the second is systematic." (l.403 to l.407). The systematic part is a total of the Table 1 entries; no correction is applied to the central value for any of them (the table's entries enter only the uncertainty, by the caption's rule).
- G_F: from Eq. 1 (l.160 to l.163), 1/τ_μ = (G_F² m_μ⁵ / 192π³)(1 + Δq), "G_F = 1.166 353 (9) × 10^{-5} GeV^{-2}" (l.410). The values of m_μ and Δq used are not printed; "Δq encapsulates the higher order QED and QCD corrections calculated in the Fermi theory, in which the weak charged current is described by a contact interaction" (l.164).

## 6. The numbers the map asks about

| Map's need | What the source prints, with place | Mark |
|---|---|---|
| COL-015's held-out test: a mean life of the stopped positive muon from another experiment | "τ_μ = 2.197 083 (32) (15) μs, where the first error is statistical and the second is systematic" (l.405 to l.407; abstract l.148); "2109.200 ± 0.031 ± 0.014 TDC ticks" (l.403) | THROUGH A MODEL: the binned maximum-likelihood fit of N(t_e) = f_TDC(t_e)(A e^{−t_e/τ_μ} + B e^{t_e/τ_μ} + C) to the RF-rebinned histogram, 593.8 to 20008.9 ticks; ticks converted to time through the 30 MHz Rb clock divided by 32; systematic total from Table 1 |
| COL-016 / COL-017: the time histogram, exposure, corrections | Histogram plotted only (Fig. 2, 1.073 × 10^{10} events, 1-tick and RF-period bins); bin contents not printed; exposure given as "1.073 × 10^{10} events", "42%" accepted, "30 kHz" LV2 rate, "3 weeks" | The histogram is a tally of registered positron times after the mask selection and cuts (RAW after selection); everything fitted from it is THROUGH A MODEL |
| The fitted form (COL-017) | N(t_e) = f_TDC(t_e)(A e^{−t_e/τ_μ} + B e^{t_e/τ_μ} + C) (l.234 to l.238) | The model itself |
| The fitted fractions | signal "96.82%", positive exponential "0.02%", flat background "3.15%" (l.242) | THROUGH A MODEL |

## 7. What is independent of what

- Every check in the source (four sub-ranges, residuals, Fourier transform, fit-method variants, fine-binned fit, π or μ reference time, detector sub-samples, calendar time, beam rate) refits the same December 2006 data set. None is a reading independent of FAST's data.
- G_F(FAST) comes from τ_μ(FAST) through Eq. 1 and carries nothing independent of it.
- The beam period (18.960051 ticks) and the background spline are taken from the negative-time region of the same histogram and then used in the fits of its positive region.
- The source cites MuLan's 2004 result, Chitwood et al. 2007 (bibitem `mulan07`, l.434), and says of its own value: "This measurement, with 16 ppm overall precision, is in good agreement with both the previous world average (18 ppm precision) [pdg06] and the new result from MuLan (11 ppm precision) [mulan07]." (l.408). It does not cite MuLan 2013 (it predates it).
- Separateness from MuLan 2013 (`READING_mulan_2013.md`), from what each source prints:
  - Same laboratory and the same 590 MeV proton cyclotron at PSI; different beam lines: FAST "the πM1 secondary beamline" (l.171), MuLan 2013 "the πE3 beamline" (mulan.tex l.610).
  - Different beam: FAST a "DC π⁺ beam of momentum 165 MeV/c" (l.172), continuous; MuLan 2013 "surface" μ⁺ at 28.8 MeV/c, chopped by a kicker into 5 μs on, 22 μs off.
  - Different stopping target: FAST's muons come from pions stopped in the active scintillator target itself; MuLan 2013 stopped muons in AK-3 (R06) and quartz (R07).
  - Different detector: FAST a 32 × 48 pixel scintillator-bar target read by PSPMs; MuLan 2013 a 170-pair scintillator ball read by PMTs.
  - Different clock and digitizing: FAST "an external 30 MHz Rb atomic clock" driving "CAEN V767" TDCs (l.191); MuLan 2013 an Agilent E4400 near 451 MHz driving waveform digitizers.
  - Different time origin: FAST's t_e is "relative to the RF bucket of the beam pion" (l.239), one pion and one muon at a time, with the muon's birth registered by the π → μ pulse (l.195); MuLan 2013 times every positron from the kicker's beam-off transition.
  - Different collaboration and analysis. Among people the source thanks for design studies is "P. Kammel" (l.421), an author of MuLan 2013; the source does not say what his part was.
  - What is shared in the method: both obtain τ_μ by fitting a histogram of positron times with one decaying exponential of a single constant τ_μ plus a time-independent constant. FAST adds a rising exponential B e^{t_e/τ_μ} with the same τ_μ and a TDC factor f_TDC; MuLan 2013's R06 fit is N e^{−t/τ_μ} + C (its R07 fit adds μSR terms). Both reduce the mean life through the same kind of single-exponential form.
- The Particle Data Group's 2026 database (node S004T, "mu MEAN LIFE tau", value "(2.1969811+-0.0000022)E-6" s, type AC) lists nine lines; eight have `used_in_average` = 1: TISHCHENKO 2013, BARCZYK 2008, CHITWOOD 2007, BARDIN 1984 (charge "+"), BARDIN 1984 (charge "−", "(2.197025+-0.000155) E-6"), GIOVANETTI 1984, BALANDIN 1974, DUCLOS 1973. WEBBER 2011 ("(2.1969803 +-0.0000022) E-6") has `used_in_average` = 0. The Group's comment on the BARCZYK 2008 line: "Muons from pi+ decay at rest".

## 8. What the source does not say

- No bin contents of any histogram, in numbers; no data archive named. The ~1200 hourly histograms are not published.
- The form of f_TDC(t_e), and of f_π(t_e), is not printed; only "an amplitude of 1 per mil" and periodicities "16 and 32 ticks" for the TDC non-linearity (l.231).
- The fitted values of A, B, C are not printed; only the fractions (l.242).
- The four sub-range lifetimes (600–3000, 3000–6000, 6000–10000, 10000–20000 ticks) are not printed: "Within statistical errors, the fitted lifetime is the same in all four regions, as is the fitted constant background term." (l.259).
- The start-point and end-point scans are not printed in numbers: "The results are stable" (l.297).
- The fit with the muon as reference time: its function and its χ² are not printed; only the difference, +1.8 ppm (l.312).
- The number of events in the fit range, and the number of stopped pions or muons, are not printed. The relation of the fitted A to the number of muons is not discussed.
- No calibration of the Rb clock against an outside standard is printed; only the relative stability against the accelerator RF, "better than 0.5 ppm" (l.339).
- A fraction of muons that never decays is not discussed. A rate that changes with the time since the muon's birth is not discussed as such.
- The values of m_μ and Δq used for G_F are not printed.
- What the map's COL-017 calls "a survival curve resolved at the opportunity spacing" is not a term of the source. The finest time resolution printed is the fine TDC tick, "1.041667 ns" (l.191).

## 9. Answers to the questions in the task

**1. What did the instruments register?** Positron hits in a pixellated active target of plastic scintillator bars (32 × 48 pixels, 4 × 4 × 200 mm³ each, PSPM readout), after a 165 MeV/c π⁺ stopped in the same target and its π → μ decay was seen within 15–100 ns (Section 2, l.171 to l.199). Times are TDC hit times at 1.041667 ns fine ticks, in a window −8 to +22 μs from the pion's RF bucket; the fit uses 593.8 to 20008.9 ticks, about 0.62 to 20.8 μs (reader's conversion), in bins of one RF period, 18.960051 ticks. The sample is "1.073 × 10^{10} events" (l.205), taken in December 2006 over 3 weeks; these tallies and the plotted Fig. 2 are the readings.

**2. By which function?** N(t_e) = f_TDC(t_e)(A e^{−t_e/τ_μ} + B e^{t_e/τ_μ} + C), a binned maximum-likelihood fit with A, B, C, τ_μ free (l.234 to l.241). The corrections: f_TDC, the TDC non-linearity, amplitude "1 per mil" (l.231); B e^{t_e/τ_μ}, the rising background at the window's late edge, "0.02%" of the fit; C, the flat background, "3.15%"; the signal is "96.82%" (l.242). No correction is applied to the central value afterwards; the Table 1 entries (−5.2, +1.8, +7.6 ppm and four "< 1") enter the systematic uncertainty only.

**3. Room for a never-decaying fraction, or a rate that changes with time since the stop?** The fitted form has one decaying exponential with one constant τ_μ, a rising exponential tied to the same τ_μ, and a constant. There is no term for a fraction that never decays, and the source does not discuss one; a muon that never decays gives no positron, so it adds nothing to the histogram, and the fit does not compare A with the number of muons (reader's note). The source tested the curve's form by: χ²/n_dof = 1.01 for 1020 dof (40.1%); residuals "Gaussian distributed", "μ: −0.001 ± 0.031, σ: 1.003 ± 0.022, χ²/n_dof: 68.3/77, probability: 0.75" (Fig. 3 caption, l.253); "no systematic trends versus decay time"; a Fourier transform with "no periodicities"; four statistically independent sub-ranges with "the same" lifetime (no numbers printed); stable start and end points (no numbers printed); the fine-binned fit, −5.2 ppm (l.241 to l.308).

**4. Separateness from MuLan 2013.** Different beam line (πM1 against πE3), beam (continuous 165 MeV/c π⁺ against chopped 28.8 MeV/c surface μ⁺), target (the active scintillator against AK-3 and quartz), detector, clock (30 MHz Rb against Agilent E4400 near 451 MHz), time origin (each pion's RF bucket against the kicker transition), collaboration and analysis. Shared: the laboratory and its 590 MeV cyclotron, and the method of fitting one decaying exponential with a single τ_μ plus a constant background (FAST adds a rising exponential and a TDC factor). MuLan 2013 lists this measurement separately in its Table V ("Barczyk", "2.197 083 ± 0.000 035" μs) and calls it "the FAST commissioning measurement" (mulan.tex l.3012, l.3045).

**5. The value.** τ_μ = 2.197 083 (32) (15) μs, that is 2 197 083 ps ± 32 ps (stat) ± 15 ps (syst); 2109.200 ± 0.031 ± 0.014 TDC ticks (l.403 to l.407). THROUGH A MODEL (the fit of section 5.1 and the tick-to-time conversion).

**6. Difference from MuLan 2013** (exact arithmetic on printed values): 2 197 083 ps − 2 196 980.3 ps = +102.7 ps (= 1027/10 ps). Beside it: this paper ± 32 ps (stat) ± 15 ps (syst), and √(32² + 15²) = √1249 = 35.341194094144583671066650513 ps (reader's arithmetic; the source prints "16 ppm overall precision"); MuLan 2013 ± 2.2 ps (2.1 stat, 0.7 syst).

## 10. Not read

- The journal's typeset version (Phys. Lett. B 663, 172); only arXiv v2 (submitted text) was read. arXiv v1 was not read.
- `fast_detector.jpg` (Fig. 1) was not viewed. The PDF figures were read through their text layers only; no point was turned into a value.
- The cited works: the FAST proposal (PSI R-99-06.1), van Ritbergen and Stuart, PDG 2006, Chitwood 2007 (read separately: `READING_chitwood_2007.md`), the TDC and PVIC manuals.
- `cernart.cls` and `cernart.sty` (style files) were not read.

Nothing in the untrusted folder was run. The PDG query script is in the session scratchpad, outside the untrusted folder.
