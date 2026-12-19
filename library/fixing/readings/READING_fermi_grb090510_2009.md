# READING: fermi_grb090510_2009

Reader: Claude, one reader, one source, 18 December 2026 (local). Brief: `fixing\BRIEF_source_reading.md`. Inventory row served: O-155 (`fixing\OBSERVATIONS_ON_FILE_v0.1.md`, section 1H; OBS:198, OC-34: "GRB 090510 (Fermi, 2009): arrival times in different energy channels."; "THROUGH A MODEL: The limits through source distance and emission lag ... (IMPORT)."; "Departures from the ideal light model."). The fixing map names this source only through O-155.

Places: "l.N" is a line of `derived_pdftotext_layout_utf8.txt` (arXiv v1 text layer); "SI l.N" is a line of `derived_SI_pdftotext_layout_utf8.txt` (the journal's Supplementary Information); "p. N" is the page number printed on the page.

---

## 1. The source

- Authors: A. A. Abdo, M. Ackermann, M. Ajello, ... M. Ziegler (the Fermi LAT and Fermi GBM collaborations; about 200 names, p. 1 to p. 2, l.6 to l.46). Corresponding authors: J. Granot, S. Guiriec, M. Ohno, V. Pelassa (l.48).
- Title as published: "A limit on the variation of the speed of light arising from quantum gravity effects" (the journal page's title element).
- Title of the arXiv version read: "Testing Einstein's special relativity with Fermi's short hard γ-ray burst GRB090510" (p. 1, l.3 to l.4).
- Journal: Nature 462, 331-334 (2009), online 28 October 2009, issue November 2009; DOI 10.1038/nature08574.
- arXiv: 0908.1832 [astro-ph.HE], v1 only, "Thu, 13 Aug 2009 18:14:12 UTC"; DOI 10.48550/arXiv.0908.1832. arXiv comment: "Supplementary Material is available at http://gammaray.nsstc.nasa.gov/gbm/grb/GRB090510/supporting_material.pdf".
- Supplementary Information as published with the journal paper: "doi: 10.1038/nature08574 SUPPLEMENTARY INFORMATION", 19 pages; the journal page describes it: "This file contains Supplementary Notes and Data, Supplementary Figures S1-S3, Supplementary Table S1 and Supplementary References. (PDF 378 kb)".

## 2. How read

All files are in `fixing\readings\source_fermi_grb090510_2009_untrusted\`. Client: curl with a generic user agent. Local time of the fetches: 2026-12-18 19:53 to 20:00 (UTC-8).

| File | Fetched from | When (UTC) | sha256 |
|---|---|---|---|
| `abs_0908.1832.html` | https://arxiv.org/abs/0908.1832 | 2026-12-19T03:53:44Z | 4e3f11f6983c2cbbebacf88dae20014d122187de89116c79b1795b6f0fbe869b |
| `eprint_0908.1832.bin` (arXiv serves a PDF, "arXiv-0908.1832v1.pdf"; there is no TeX source) | https://arxiv.org/e-print/0908.1832 (redirected to https://arxiv.org/src/0908.1832) | 2026-12-19T03:53:45Z | e0deddce43ba3faa18a48dc4abaaf3fa27a1ab5474fb2ac3ed4ede7b4f467db0 |
| `arxiv_0908.1832v1.pdf` (a copy of the e-print, 20 pages) | (copy) | same | e0deddce43ba3faa18a48dc4abaaf3fa27a1ab5474fb2ac3ed4ede7b4f467db0 |
| `eprint_headers.txt` | (response headers) | same | 33d9e0818f9797f410e274bc519537719aebec12c6f1930a7b2a6a3a9d34bead |
| `derived_pdftotext_layout.txt`, `derived_pdftotext_raw.txt` (Latin-1; symbols lost) | pdftotext | 2026-12-19 | b18cf3a7d4853a778e7dbaa5d52dc74deab6e5673792e35603c40c0395ec3a4b; 757364c4dba2512d3bb4564485a7763b130448ce1f3001cff7702b2b60e3ca6e |
| `derived_pdftotext_layout_utf8.txt`, `derived_pdftotext_raw_utf8.txt` (the text read) | pdftotext -enc UTF-8 | 2026-12-19 | fa6444a73f5b98ca7674152f768c650541e2b3488cdbd719296d59b5e0084ed6; 7fbcf0fdde3bb7be2e70d98708ed1b1411879644505f6514a5894d7a2a89918a |
| `REFUSED_si_nsstc_supporting_material_http404.html` | the arXiv comment's address (redirected to https), HTTP 404 | 2026-12-19T04:00:19Z | 80c3fe2ae1062abf56456f52518bd670f9ec3917b7f85e152b347ac6b6faf880 |
| `si_nsstc_headers.txt` | (response headers) | same | fa4ac629ecabec9f589d22f51021f9aa202a983c23adbd3842200994f41d3968 |
| `nature_article_nature08574.html` (the page marks the article `"isAccessibleForFree":false`) | https://www.nature.com/articles/nature08574 | 2026-12-19T04:00:21Z | 36a98d6dabfcb2de914b9ab4e67802cc25896947dab0e689344bbd72dca05f6e |
| `nature_headers.txt` | (response headers) | same | 3a4abd0832acd9e1f9a2c10ffbcfde23dac3dbfade2b6d3655393e3d2b3f2e6d |
| `nature08574_SI_MOESM57_ESM.pdf` (19 pages) | https://static-content.springer.com/esm/art%3A10.1038%2Fnature08574/MediaObjects/41586_2009_BFnature08574_MOESM57_ESM.pdf | 2026-12-19T04:00:46Z | 0faac32efbd5786d494b28ff5f2bc96395a302db3d0d52cf7e41822bd6cc8e15 |
| `si_nature_headers.txt` | (response headers) | same | 782117a04f2cc35f3e46507ab1c6e216c64196d3c247ef2d2d4c4b988a3f80fb |
| `derived_SI_pdftotext_layout_utf8.txt`, `derived_SI_pdftotext_raw_utf8.txt` | pdftotext -enc UTF-8 | 2026-12-19 | 7fb4675a47cbccac3db543cf070edeed7bb6034ea8e85d697232f51f42a75716; a5ef544b4e8fdd474baeb14a780c013b0c3f3605cd25d7c4afb659eb1c34630f |

What was read:
- arXiv v1: the whole text layer of all 20 pages (abstract, main text, references, Tables 1 and 2 with their notes, the captions of Figs. 1 and 2).
- The journal's Supplementary Information: the whole text layer of all 19 pages, sections (1) to (4), Table S1, the captions of Figs. S1 to S3.
- The journal page: the published abstract, the dates, the list of supplementary files. The published main text is not free and was not read.

Limits of the text layers (a PDF's text layer only; pages cannot be seen here):
- Figs. 1 and 2 of arXiv v1 are raster images (2380 by 3368 and 2858 by 2100 pixels); not seen. Figs. S1 to S3: only the strings in the text layer ("Counts/Bin", "Time since (263607781.97) (s)", SI l.127 to l.135).
- Table 1 of arXiv v1: the fitted parameters in its cells are not in the text layer. The page's content stream draws the row and column labels, the entry "< −5.0", "(fixed)", the C-stat column and two small images; the parameter values were not read.
- Table 2 of arXiv v1: the layout pass misplaces its right-hand columns. Its cells were read from the page's content stream in drawing order, with the font of each glyph and the fonts' Unicode maps. I used two small helper scripts in the session scratchpad (`pdf_streams.py`, `pdf_fonts.py`), run as `python -I -B -X utf8` from outside the untrusted folder. Marks found that way: a dingbat (font MonotypeSorts, Unicode map U+F076) after rows (a) to (d), which also opens the note "The different choices of tstart in limits (a)–(d) ..."; "♦" after (e) and (f); "♠" after (g); a horizontal-line glyph (font Symbol, Unicode map U+F8E7) in the tstart cell of (e) and (f) and the El cell of (g), where no number stands. The tstart "648" of row (c) is drawn in an italic font, the other cells upright.
- Equations of the Supplementary Information: the text layer splits each fraction over several lines. Eqs. (6) to (11) below are put together from those pieces (SI l.263 to l.310, l.427 to l.431, l.534 to l.537; raw file l.384 to l.402). The typeset equations were not seen.

**Versions.** arXiv v1 is the submitted version, and it differs from what the journal published. Its title differs. Its text cites Supplementary Information sections "1", "2-A", "2-B", "2-B-2", "3", "3-A-3", "4", "5", "6" and "6-A", which the journal's Supplementary Information does not have: that file has sections (1) to (4), with (4) A and B. The supplement at the arXiv comment's address returned HTTP 404. Row (c) of the limits also differs between arXiv v1's Table 2 and the journal's Table S1 (section 6).

## 3. What was done

- Instruments: the Fermi Gamma-ray Space Telescope's Gamma-ray Burst Monitor (GBM) and Large Area Telescope (LAT). "On May 10th, 2009, T0 = 00:22:59.97 UT, the Gamma-ray Burst Monitor (GBM)5 and the Large Area Telescope (LAT)6 on-board Fermi triggered on the very bright short GRB 090510, which was also detected and located with multiple satellites (Swift7, Konus-Wind8, Agile9, Suzaku10 and INTEGRAL-ACS)." (p. 8, l.183 to l.186).
- GBM light curves: "background subtracted lightcurves for GBM NaI in the 8–260 keV band and a GBM BGO in the 0.260–5 MeV band"; "Using the combined high-energy resolution Time-Tagged Events from the three brightest GBM detectors" (Fig. 1 caption, l.527 to l.529; l.198 to l.199).
- LAT events: "energy vs. arrival time w.r.t the GBM trigger time for the 160 LAT photons that passed the transient off-line event selection (red) and the 161 photons that passed the onboard γ-ray filter (cyan), and are consistent with the direction of GRB 090510" (Fig. 1 caption, l.509 to l.514). "In all lightcurves, the time-bin width is 10 ms." (l.531).
- The redshift, measured by another instrument on the ground: "Ground-based optical spectroscopy data, taken 3.5 days later11, exhibited prominent emission lines at a common redshift of z = 0.903±0.003" (l.186 to l.188). Ref. 11: "Rau, A. et al. GRB090510: VLT/FORS2 spectroscopic redshift. GCN Circ. 9353 (2009)." (l.340). The source names no lines and prints no wavelengths.
- Why the 31 GeV event is taken as a photon from the burst (SI (1), SI l.16 to l.50). The event "crossed the LAT without firing any Anti-Coincidence Detector tiles and the first tracker silicon strip detectors were left with no signal"; it made "A compact and symmetric cluster" in the calorimeter. Its angular separation from the Swift-UVOT position ("R.A. = 333.55208, Dec. = −26.58311 with a 90% confidence error radius of 1.5 arcsecond") is "5.8 arcmin", against a "95% PSF containment radius at ∼ 30 GeV is ∼ 16 arcmin". Expected background "9 × 10−6" ("4.4 σ"); for the "diffuse" class "1.7 × 10−8" ("5.6 σ"); "a significance of above 5 σ".
- The steps from the readings to the limit are in section 5.

## 4. What an instrument registered

Each number is quoted as printed, with its place.

- The trigger time: "T0 = 00:22:59.97 UT", 10 May 2009 (l.183). Fig. S1's axis: "Time since (263607781.97) (s)" (SI l.135).
- The highest-energy photon: "a reconstructed energy of ∼ 31 GeV and was observed ∼ 0.829 s after the GBM trigger" (SI l.9). "we find the best estimate for its energy to be 30.53 GeV with 1-σ and 2-σ confidence intervals of 27.97 – 36.32 GeV and 25.86 - 42.94 GeV, respectively." (SI l.53 to l.55). "Eh = 30.53 +5.79 −2.56 GeV" (SI l.320 to l.322). "which was observed at th = 0.829 s" (SI l.377). It "coincides with the last GBM pulse at T0+0.829 s" (l.197 to l.198). It "arrives near the peak of a very bright and narrow spike in the soft gamma-ray light curve, which has a width of ∼ 10 − 20 ms" (SI l.471 to l.472). The energy is the instrument's reconstruction; the source gives no details of that reconstruction.
- A second photon: "the ≈ 750 MeV photon that is observed during the first soft gamma-ray spike near the trigger time"; "a chance probability of ∼ 1.2 × 10−6 corresponding to ∼ 4.6 σ"; "the 1-σ confidence interval for its energy is 693.6 – 854.4 MeV" (SI l.494 to l.497). Its arrival time is not printed as a number; Fig. 1 shades "a 750 MeV photon (during the first GBM pulse) ±20 ms" (l.525 to l.526).
- A third: "The spectra at the time intervals 0.6 s – 0.8 s and 0.8 s – 0.9 s include a 3.4 GeV and a 31 GeV photon, respectively." (l.254).
- Above 100 MeV: "The main LAT emission above 100 MeV starts at T0+0.65 s and lasts ~200 s" (l.195 to l.196); "the arrival time of the first event above 100 MeV, which is 0.6507 s" (SI l.151 to l.152).
- The onsets used as tstart, as Fig. 1's caption gives them: "tstart −T0 = −30 ms (black; first small GBM pulse onset), 530 ms (red; main <MeV emission onset), 648 ms (green; >100 MeV emission onset), 730 ms (blue; >GeV emission onset)" (l.517 to l.519). The journal's SI uses 630 ms for the > 100 MeV onset (SI l.461; Table S1). How the −30, 530 and 730 ms onsets were read off the light curves is not described in the texts read.
- Duration: "the T90 (T50) duration of the event – the time within which 90% (50%) of the 50–300 keV event counts are collected – to be 2.1 s (0.2 s)" (l.200 to l.201).
- The time intervals used: spectral fits "from T0 − 0.1 s to T0 + 2.0 s"; time-integrated spectrum "T0+0.5 s to T0+1.0 s"; time-resolved "0.5 – 0.6", "0.6 – 0.8", "0.8 – 0.9", "0.9 – 1.0" s (l.210 to l.218; Table 1). Lag analysis: "in the interval T = 0.50 − 1.45 s" (SI l.158). Onset fits: "binned in time with a bin width of 50 ms" (SI l.100 to l.102).
- Table 1 (arXiv v1), the part in the text layer, in drawing order (row: model, C-stat/dof): 0.5 – 1.0 s Band 1016/970; Band+PL 979/968; Band+Comp 976/967; 0.5 – 0.6 s Band ("< −5.0" in a parameter cell) 840/971; 0.6 – 0.8 s Band+PL 991/968; 0.8 – 0.9 s Band 886/970; Band+PL ("(fixed)") 890/969; 0.9 – 1.0 s "PL (LAT only)" 43/118. The fitted parameters are not in the text layer.

## 5. What came through a model

### 5.1 The model whose parameter is limited

Main text (p. 11 to p. 12, l.268 to l.276): "Some quantum-gravity theories24 predict LIV, where the photon-propagation speed vph depends on its energy Eph and is expected to significantly differ from the (low-energy) speed of light, c ≡ vph(Eph→0) only near the Planck scale (Eph ~ MPlanckc2 ≈ 1.22×10^19 GeV)24. For Eph [≪] MPlanckc2 the leading LIV term is expected to be |vph/c − 1| ~ (Eph/MQG,nc2)^n where n = 1 or 2 is usually assumed. For linear LIV (n = 1), this induces a difference Δt = (ΔE/MQG,1c2)D/c in the arrival time of photons emitted simultaneously at a distance D from us, and differing by ΔE = Ehigh − Elow (at cosmological distances this simple expression is somewhat modified; see Supplementary Information 6-A)." (The "≪" is missing from the text layer at l.272; it is supplied in brackets from SI l.278.)

Supplementary Information (4) A:
- Eq. (6) (SI l.263 to l.273): p_ph² c² / E_ph² − 1 = Σ_{k=1}^∞ s_k (E_ph / (ξ_k M_Planck c²))^k = Σ_{k=1}^∞ s_k (E_ph / (M_QG,k c²))^k, with "M_QG,k c² = ξ_k M_Planck c²", "MPlanck = (ħc/G)^1/2 ≈ 1.22 × 10^19 GeV/c²", "sk ∈ {−1, 0, 1}". Footnote: "Here, and throughout this work, c ≡ lim_{Eph→0} vph(Eph)." (SI l.283).
- Eq. (7) (SI l.293 to l.297): "The photon propagation speed is given by the corresponding group velocity," v_ph = ∂E_ph/∂p_ph ≈ c [1 − s_n ((n + 1)/2) (E_ph / (M_QG,n c²))^n]. "sn = 1 corresponds to the sub-luminal case (positive time delay), while sn = −1 corresponds to the super-luminal case (negative time delay)." (SI l.299 to l.300).

### 5.2 The cosmological step (every place it enters)

1. Main text (l.188 to l.189): "corresponding to a luminosity distance of dL = 1.8×10^28 cm (for a standard cosmology, [ΩΛ, ΩM, h] = [0.73, 0.27, 0.71])".
2. Main text (l.246 to l.248): the total fluence "(5.02±0.26)×10−5 ergs/cm2" is turned into "a total apparent isotropic energy release of ≈ (1.08±0.06)×10^53 erg", which uses the distance (the source does not print the formula).
3. SI eq. (8) (SI l.300 to l.310): "Taking into account cosmological effects,29 this induces a time delay (or lag) in the arrival of a high-energy photon of energy Eh, compared to a low-energy photon of energy El (emitted simultaneously at the same location), of"
   Δt = s_n ((1 + n) / (2 H0)) ((E_h^n − E_l^n) / (M_QG,n c²)^n) ∫_0^z (1 + z′)^n / √(Ω_m (1 + z′)³ + Ω_Λ) dz′.
   Ref. 29: "Jacob, U., & Piran, T. “Lorentz-violation-induced arrival delays of cosmological particles”, J. Cosmol. Astropart. Phys., 01, 031 (2008)." (SI l.650).
4. SI l.312: "We adopt a standard ΩM = 0.27, ΩΛ = 0.73, h = 0.71 cosmology, throughout this work."
5. SI eq. (11), for n = 1 (SI l.530 to l.539): Δt = (ΔE / (H0 M_QG,n c²)) ∫_0^z (1 + z′) / √(Ω_m (1 + z′)³ + Ω_Λ) dz′, "where ∆E = Eh − El".
6. SI eqs. (9), (10) (SI l.427 to l.431), the scaling of the limits: M_QG,1 > 4.16 × 10^19 (E_h / 28.0 GeV) (Δt / 0.30 s)^−1 GeV/c²; M_QG,2 > 5.05 × 10^10 (E_h / 28.0 GeV) (Δt / 0.30 s)^−1/2 GeV/c². "we have used the approximation E_h^n − E_l^n ≈ E_h^n in eq. (8) ... The accurate expression is used to evaluate the numerical coefficient, and for calculating all of the numbers in Table S1" (SI l.433 to l.443).
7. Every M_QG limit of Table 2 and Table S1, and the published abstract's "1.2EPlanck" and "lPlanck/1.2", pass through eq. (8) with these parameters.
8. The bulk Lorentz factors "Γmin, are 950±40 and 1220±60" (l.258 to l.260) are referred to "Supplementary Information 5", which is not in the journal's SI. That section was not read, so whether it uses the distance is not known to this reader.

The source does not print H0 in physical units, the value of the integral, or a light-travel distance or time.

### 5.3 The assumption on the emission time

Main text (l.280 to l.288): "When allowing for LIV-induced time-delays, the measured arrival time, th, of the high-energy photons might not directly reflect their emission time, tem (i.e. their arrival time if vph = c). Therefore, we make reasonably conservative assumptions on tem, based on the observed lower-energy emission (for which LIV-induced time-delays are relatively negligible). To constrain a positive time-delay (vph < c implying th > tem) we assume that tem > tstart, where tstart (see Fig. 1) corresponds to the onsets of the various lower-energy emission episodes at different photon-energies ... This implies Δt < th − tstart and thus sets a lower-limit on MQG."

SI l.358 to l.373: "we simply assume that it was emitted sometime during the relevant emission episode, i.e. after its starting time tstart ... This implies an upper limit on a possible LIV induced (positive) time lag, of ∆t < th − tstart". For the negative sign (SI l.486 to l.489): "we assume that the high-energy photon was emitted before the end of the low-energy spike, tend, i.e. 0 > ∆t > th−tend or −∆t = |∆t| < tend −th. In our case the 31 GeV photon arrives approximately at the middle of the spike, tend − th ≈ th − tstart ≈ 10 ms".

Inputs taken at the low end of their intervals: "We conservatively use the 1-σ lower-limits on the GRB redshift (z = 0.900) and photon energy (28.0 GeV; Table 2)." (l.291 to l.292). SI l.312 to l.320: "we conservatively use the value at the low end of the 1 σ confidence interval, i.e. we use z = 0.900 given the measured value of z = 0.903 ± 0.003 and Eh = 28.0 GeV".

On intrinsic lags (SI l.340 to l.346): "Such intrinsic lags have never been measured at much higher energies, but may also be present there ... such intrinsic lags are thus far seen only on timescales of up to the width of individual spikes in a lightcurve, which for GRB 090510 are typically between a few milliseconds and a few tens of milliseconds."

### 5.4 Other numbers obtained by a model

- The > 100 MeV onset, SI (2), from two "phenomenological models (not based on any physical assumptions)" fitted to the LAT light curve above 100 MeV. Eq. (1) gives "C0 = 0.29 ± 0.06, p0 = 22 ± 3, t0 = 0.6250 ± 0.0001, s = 0.26 ± 0.03". Eq. (2) gives "C0 = 0.10 ± 0.05, p0 = 9 ± 1, t1 = 0.73 ± 0.01, σr = 0.03 ± 0.01, σd = 0.8 ± 0.1", with eq. (3) "tx = t1 + σr ln(x)", "t05 = 0.63 ± 0.03 s and t01 = 0.58 ± 0.05 s" (SI l.84 to l.149).
- The dispersion slope, SI (3), with the trial transformation eq. (4), "ti′ = tobs − θEi^obs", and the cost function eq. (5), "I(Shannon) = Σ_i pi log(pi)". The text layer gives "θmin = +2 ... 0−18 ... ms" (SI l.213 to l.215; read as 0 with +2 and −18). "For these 100 realizations θmin lies within the range ±0.03 s/GeV. Thus, at the 99% confidence level, the absolute value of the energy-dependent lag for the intense portion of GRB 090510 is < 30 ms/GeV. The 90% confidence limit is about ±10 ms/GeV." (SI l.227 to l.233). "Variation of ending times for this interval (± 0.25 s), and of energy upper limits (1, 3 & 100 GeV) did not significantly change the results described here." (SI l.158 to l.174). This step uses no distance.
- The spectral lag: "We find no lags below 1 MeV (in agreement with the thus far known short GRB lags in that energy range), and above 30 MeV; however, we find that the bulk of the photons above 30 MeV arrive 258±34 ms later than those below 1 MeV." (l.204 to l.207), by "two independent methods (described in Supplementary Information 2-B)" (not in the journal's SI; not read). This step uses no distance.
- The spectra: "a photon-index of −1.62±0.03"; "Epeak = 3.9±0.3 MeV" (l.214 to l.216); Table 1 (C-stat values in section 4).
- "the attenuation of the highest-energy photons by the extragalactic background light has a negligible (≤ 1%) effect on the fluence" (l.250 to l.252). The source's "fluence" is the energy registered per unit area over the interval.

## 6. The numbers the map asks about, and Table 2 and Table S1 whole

Row O-155 gives "no number on file". The numbers of this source on arrival times in different energy channels:

| Number | As printed, with place | Mark |
|---|---|---|
| Highest photon energy | 30.53 GeV, 1-σ 27.97 – 36.32 GeV, 2-σ 25.86 - 42.94 GeV (SI l.53 to l.55); "∼ 31 GeV" (SI l.9) | RAW (the LAT's reconstructed energy) |
| Its arrival time | "∼ 0.829 s after the GBM trigger" (SI l.9); "th = 0.829 s" (SI l.377); "T0+0.829 s" (l.198) | RAW |
| Onsets of lower-energy emission | −30, 530, 648 (journal SI: 630), 730 ms (l.517 to l.519; SI Table S1) | RAW as read from light curves; the 630 ms is THROUGH A MODEL (pulse fits, SI (2)) |
| Bounds on the time difference | Table 2 / Table S1, column "limit on \|∆t\| (ms)": th − tstart | RAW (differences of an arrival time and an onset; no distance) |
| Lag of > 30 MeV photons behind < 1 MeV photons | "258±34 ms" (l.207) | THROUGH A MODEL (lag methods; no distance) |
| Dispersion slope | "\|∆t/∆E\| < 30 ms/GeV (at 99% confidence)" (SI l.500; l.506) | THROUGH A MODEL (linear trial transformation, cost function, randomization; no distance) |
| Redshift | "z = 0.903±0.003" (l.188); used: z = 0.900 | RAW as reported (from emission lines, VLT/FORS2, GCN 9353; lines not given) |
| Luminosity distance | "dL = 1.8×10^28 cm" (l.188 to l.189) | THROUGH A MODEL (standard cosmology, [ΩΛ, ΩM, h] = [0.73, 0.27, 0.71]) |
| Lower limits on MQG,1/MPlanck and MQG,2 | Table 2, Table S1 | THROUGH A MODEL (eqs. (6) to (8), the cosmology, the emission-time assumption, z = 0.900, Eh = 28.0 GeV) |
| Published abstract | "a lower limit of 1.2EPlanck on the scale of a linear energy dependence", "an upper limit of lPlanck/1.2 on the length scale of the effect" | THROUGH A MODEL (as above) |

**Table 2 of arXiv v1, copied whole** (p. 16; cells from the content stream in drawing order; columns: #, tstart − T0 (ms), limit on |Δt| (ms) or limit on Δt or |Δt/ΔE|, reasoning for choice of tstart, El (MeV) †, valid for sn *, lower limit on MQG,1/MPlanck):

| # | tstart − T0 (ms) | limit | reasoning | El (MeV) | valid for sn | MQG,1/MPlanck |
|---|---|---|---|---|---|---|
| (a) | −30 | < 859 | start of any < 1 MeV emission | 0.1 | 1 | > 1.19 |
| (b) | 530 | < 299 | start of main < 1 MeV emission | 0.1 | 1 | > 3.42 |
| (c) | 648 | < 181 | start of main > 0.1 GeV emission | 100 | 1 | > 5.63 |
| (d) | 730 | < 99 | start of > 1 GeV emission | 1000 | 1 | > 10.0 |
| (e) ♦ | (line glyph) | < 10 | association with < 1 MeV spike | 0.1 | ± 1 | > 102 |
| (f) ♦ | (line glyph) | < 19 | If 0.75 GeV‡ γ-ray from 1st spike | 0.1 | − 1 | > 1.33 |
| (g) ♠ | \|Δt/ΔE\| < 30 ms/GeV | | lag analysis of > 1 GeV spikes | (line glyph) | ± 1 | > 1.22 |

Notes, as printed (l.485 to l.506): "Details for the derivations of these limits are given in the Supplementary Information. Limits (a) through (e) rely on the 31 GeV photon, and use the 1-σ lower limit on its energy (28.0 GeV). The 1-σ lower limit on the redshift (z = 0.900) is used for all our limits." "†The typical energy of the low-energy photons that were used for reference." "*sn = 1 and -1 stand for a positive (vph < c) and negative (vph > c) time-delay, respectively." "‡We conservatively used the 1-σ lower limit on this photon’s energy (0.694 GeV)." "The different choices of tstart in limits (a)–(d) are ordered from the most conservative, (a), to the somewhat less conservative but still very reasonable, (d)". "♦We constrain time-delays of either sign ... (e)–(f) by associating two high-energy photons with contemporaneous spikes in the low-energy lightcurve". "♠(g) by testing for an energy-dispersion in the high-energy lightcurves (that might smear the sharp observed spikes) we find an upper limit for a linear dispersion of photons above 100 MeV of |Δt/ΔE| < 30 ms/GeV (at 99% confidence; see Supplementary information 2-B-2)."

**Table S1 of the journal's Supplementary Information, copied whole** (SI p. 12; columns as printed: tstart (ms), limit on |∆t| (ms), Reason for choice of tstart or limit on ∆t, El (MeV), valid for sn, lower limit on MQG,1/MPlanck, limit on MQG,2 in 10^10 GeV/c²; the column order was checked in the raw extraction, raw l.470 to l.516):

| tstart (ms) | limit on \|∆t\| (ms) | reason | El (MeV) | valid for sn | MQG,1/MPlanck | MQG,2 (10^10 GeV/c²) |
|---|---|---|---|---|---|---|
| −30 | < 859 | start of any observed emission | 0.1 | 1 | > 1.19 | > 2.99 |
| 530 | < 299 | start of main < 1 MeV emission | 0.1 | 1 | > 3.42 | > 5.06 |
| 630 | < 199 | start of > 100 MeV emission | 100 | 1 | > 5.12 | > 6.20 |
| 730 | < 99 | start of > 1 GeV emission | 1000 | 1 | > 10.0 | > 8.79 |
| — | < 10 | association with < 1 MeV spike | 0.1 | ±1 | > 102 | > 27.7 |
| — | < 19 | if 0.75 GeV γ is from 1st spike | 0.1 | −1 | > 1.33 | > 0.54 |
| \|∆t/∆E\| < 30 ms/GeV | | lag analysis of all LAT events | — | ±1 | > 1.22 | — |

Caption: "Lower limits on the Quantum Gravity (QG) mass scale associated with possible Lorentz Invariance Violation (LIV), that we can place from the lack of time delay in the arrival of high-energy photons relative to low energy photons, from our observations of GRB 090510."

## 7. What is independent of what

- Limits (a) to (e) all use one photon (the 31 GeV photon at 0.829 s), one energy (28.0 GeV) and one redshift (0.900). They differ only in the assumed tstart, so none of them tests another.
- Limit (f) uses a different photon (the ≈ 750 MeV photon, 0.694 GeV) and the first spike, so it does not rest on the 31 GeV photon.
- Limit (g) uses the timing of all LAT photons in 0.50 to 1.45 s. The source says that lowering the energy upper limit to 3 GeV or 1 GeV "did not significantly change the results" (SI l.173 to l.174, l.217 to l.223). With the 1 GeV upper limit the 31 GeV photon is outside the set.
- The redshift comes from another instrument (ground-based optical spectroscopy, 3.5 days later), apart from the Fermi readings.
- Every M_QG limit, the luminosity distance and the isotropic energy share one cosmology (ΩM = 0.27, ΩΛ = 0.73, h = 0.71) and one z. The bounds on Δt in ms, and on |Δt/ΔE| in ms/GeV, use no distance and no cosmology.
- The 258 ± 34 ms lag and the delayed onset above 100 MeV come from the same LAT and GBM data as the Δt bounds.

## 8. What the source does not say

- The emission lines behind z = 0.903 ± 0.003, and their wavelengths: not given (only a GCN circular is cited).
- The travel distance or travel time behind the limits, H0 in physical units, and the value of the integral in eq. (8): not printed.
- No bound on |vph/c − 1| is printed as a number; the source states its result as limits on MQG,n. Reader's arithmetic, not the source's: with the source's eq. (7) for n = 1 (|vph/c − 1| ≈ Eph/(MQG,1 c²)), Eph = 28.0 GeV and MQG,1 > 1.19 × 1.22 × 10^19 GeV/c², the bound is |vph/c − 1| < 28.0 / (1.4518 × 10^19) = 1.92864030858... × 10^−18. It carries every model step of section 5.
- The SI's text and its own Table S1 disagree for the > 100 MeV onset. The text says "tstart = 0.630 s, ∆t < 0.178 s and ξ1 > 5.12" (SI l.461 to l.462); Table S1 says 630 and "< 199". Reader's arithmetic: 0.829 − 0.630 = 0.199, and 0.829 − 0.648 = 0.181 (arXiv v1's row (c)). The source does not say why its text gives 0.178.
- arXiv v1 (648 ms, < 181 ms, > 5.63) and the journal's SI (630 ms, < 199 ms, > 5.12) differ for row (c). The journal's SI does not say why the onset changed; it gives the fits behind 0.63 s (section 5.4).
- The energy used, "Eh = 28.0 GeV", is called "the value at the low end of the 1 σ confidence interval", which is printed as "27.97" (SI l.54; 30.53 − 2.56 = 27.97). The source does not say why 28.0 and not 27.97 was used.
- The arrival time of the ≈ 750 MeV photon, and tend of the 31 GeV photon's spike, are not printed as numbers.
- The list of LAT photons (energy and arrival time of each) is not printed; it is only plotted in Fig. 1 (a raster image, not seen).
- How the onsets −30, 530 and 730 ms were read off the light curves is not described in the texts read.

## 9. Answers to the questions in the task

**1. What did the instruments register?** Fermi's GBM (NaI 8–260 keV; BGO 0.260–5 MeV) and LAT registered the burst, with trigger T0 = 00:22:59.97 UT on 10 May 2009. The LAT registered 160 photons that passed the transient selection (161 passed the onboard filter), each with an energy and an arrival time (l.183, l.509 to l.514, l.527 to l.529). The highest-energy photon is 30.53 GeV (1-σ 27.97 – 36.32 GeV) and arrived 0.829 s after T0, near the peak of a soft gamma-ray spike 10 to 20 ms wide. The first event above 100 MeV came at 0.6507 s; the lower-energy onsets were at −30, 530 and 730 ms, and 648 ms (arXiv) or 630 ms (journal SI) above 100 MeV. The time intervals were 10 ms light-curve bins, 0.5 to 1.0 s for the spectra, and 0.50 to 1.45 s for the dispersion test (sections 4 and 5.4). The redshift z = 0.903 ± 0.003 was measured separately, from optical emission lines observed from the ground 3.5 days later (VLT/FORS2, GCN Circ. 9353); the lines are not given (l.186 to l.188).

**2. What does the paper conclude, and by which steps?** In the published abstract's words: "We find no evidence for the violation of Lorentz invariance, and place a lower limit of 1.2EPlanck on the scale of a linear energy dependence (or an inverse wavelength dependence), subject to reasonable assumptions about the emission (equivalently we have an upper limit of lPlanck/1.2 on the length scale of the effect)". The limited quantity is MQG,1 (ξ1 = MQG,1/MPlanck), the energy scale of the dispersion model of eqs. (6) and (7). The steps are: (i) assume the high-energy photon was emitted after tstart, so Δt < th − tstart (−30, 530, 648 or 630, 730 ms; or within the ±10 ms spike); (ii) use z = 0.900 and Eh = 28.0 GeV; (iii) apply eq. (8) with "a standard ΩM = 0.27, ΩΛ = 0.73, h = 0.71 cosmology". The resulting limits are ξ1 > 1.19 (the most conservative) up to > 102 (the least conservative), plus > 1.33 from the 750 MeV photon and > 1.22 from the 30 ms/GeV slope (Tables 2 and S1).

**3. What is RAW and what is THROUGH A MODEL?** RAW is the following. A photon of reconstructed energy 30.53 GeV (+5.79, −2.56) arrived at T0 + 0.829 s. That is 0.859 s after the first registered lower-energy emission, 0.299 s after the main < 1 MeV emission began, 0.099 s after the > 1 GeV emission began, and within about 10 ms of the peak of a < 1 MeV spike 10 to 20 ms wide. All this is from a burst whose emission lines show z = 0.903 ± 0.003. The |Δt/ΔE| < 30 ms/GeV slope and the 258 ± 34 ms lag come through timing models but use no distance. THROUGH A MODEL is every limit on MQG, together with dL = 1.8 × 10^28 cm, the isotropic energy and (not read) Γmin. The standard cosmological model enters at exactly these places: the dL sentence (l.188 to l.189); the isotropic energy (l.247 to l.248); SI eq. (8) and its integral ∫_0^z (1+z′)^n/√(Ωm(1+z′)³+ΩΛ) dz′ with prefactor 1/(2H0) (SI l.300 to l.310, citing Jacob and Piran 2008); SI l.312 ("We adopt a standard ... cosmology, throughout this work"); SI eq. (11); the coefficients of SI eqs. (9) and (10); and every M_QG cell of Tables 2 and S1. The main text's simple form Δt = (ΔE/MQG,1c²)D/c also needs a distance D.

## 10. Not read

- The published main text (Nature 462, 331-334): not free; only its abstract (from the journal page) was read. Whether its numbers match arXiv v1 or the journal's SI is not known to this reader.
- The supplement at the arXiv comment's address (HTTP 404), and so the sections cited by arXiv v1 that are not in the journal's SI: "2-A", "2-B", "2-B-2", "3", "3-A-3", "4", "5", "6", "6-A" in that numbering (the spectral fits, the lag methods, the extragalactic background light, Γmin).
- Figures 1 and 2 (raster) and Figures S1 to S3 as pictures; the journal's PowerPoint slide (MOESM56) was not fetched.
- The fitted parameters of Table 1 (not in the text layer).
- The cited works, among them GCN Circ. 9353 (the redshift) and Jacob and Piran 2008 (eq. (8)).
