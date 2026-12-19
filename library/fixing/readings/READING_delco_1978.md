# READING: delco_1978

Reader: Claude, one reader, one source, 18 to 19 December 2026. Brief: `fixing\BRIEF_source_reading.md`. Rows served: inventory row O-031 (`fixing\OBSERVATIONS_ON_FILE_v0.1.md`, section 1B); census edition 5 rows CEN-0013 (τ−) and CEN-0014 (τ+); and, at the lead's request, the PDG 2026 line under node S035M ("tau MASS") that cites this paper. The fixing map does not name this source: a search of `FIXING_MAP_v0.1.md` for "DELCO", "Bacino", "O-031" and "Tsai" finds nothing. The inventory says rows O-023 to O-033 serve "The spin sector; correction 6's candidate (ii); SPIN-COMPOSITION." (OBS:159).

Places are given as the preprint's typed page number (p. 1 to p. 8) and the figure (Figs. 1, 2, 3 stand on PDF pages 9, 10 and 11).

---

## 1. The source

- Authors (p. 1): W. Bacino, T. Ferguson, L. Nodulman, W. Slater, H.K. Ticho (University of California, Los Angeles); A. Diamant-Berger, M. Faessler, A. Hall, G. Irwin, J. Kirkby, F. Merritt, S. Wojcicki (Stanford Linear Accelerator Center and Physics Department, Stanford University); R. Burns, P. Condon, P. Cowell (University of California, Irvine); J. Kirz (State University of New York, Stony Brook).
- Title (p. 1): "Measurement of the Threshold Behaviour of τ+τ− Production in e+e− Annihilation".
- What is on disk: the preprint SLAC-PUB-2113, "April 1978", "(T/E)", "Submitted to Phys. Rev. Letters" (p. 1).
- Journal: Phys. Rev. Lett. 41, 13 (1978), DOI 10.1103/PhysRevLett.41.13, INSPIRE 129733. These identifiers come from the census row and the PDG 2026 database. The preprint prints no journal reference. **The journal version was not read.**

## 2. How read

| File (in `fixing\readings\source_delco_1978_untrusted\`) | From | When (UTC) | sha256 |
|---|---|---|---|
| `S035_delco_bacino1978_SLAC-PUB-2113.pdf` (612435 bytes) | copied from `LEAN\patterns\quarks\evidence\census-ed3\raw\`, fetched there by earlier work; the census gives its address as https://inspirehep.net/files/8eeb0062fa2cdab5bc43cf748409ade4 | copied 2026-12-19T03:54Z | 944bd10f8d5c1b5ddcc51d5e7788a1e039053a7ace4e2d031f7e30d4ec9ebe63 (the same as the on-disk original) |
| `derived_pdftotext_layout.txt` (`pdftotext -layout`) | from the PDF | same | 661f899d19587fad644ce50f2aaa4bc5bd39a90fabfe26854a0bd84a828f8b88 |
| `derived_pdftotext_raw.txt` (`pdftotext`) | from the PDF | same | 763c7711372971421def1a7990a2484f65cd2e450bae9d22452147496d90d169 |
| `derived_page_images\page01_small.png` to `page11_small.png` (half scale) and six full-scale crops `crop_p1_abstract.png`, `crop_p4_feed.png`, `crop_p4_charm.png`, `crop_p5_mass.png`, `crop_p6_thr.png`, `crop_p8_chi.png` | made from the PDF's own scan strips | 2026-12-19 | listed in section 11 |

**What kind of file it is.** The PDF is a scan of the typed preprint. It has 11 pages, each built from CCITT Group 4 image strips (363 strips, 2550 or 2576 pixels wide), with an OCR text layer on top. The text layer misreads several numbers. It reads "(1782::)" for the mass, "17:3/15" for a χ², "< 2f.5%" for the two-photon feed-down and "3564-14" for the threshold, and it drops every superscript and subscript.

**So every page was also read as a picture.** A script kept outside the untrusted folder (`python -I -B -X utf8`, reading bytes only) wrapped each strip as a TIFF file. Windows' own image library (System.Drawing, called from PowerShell) then stitched the strips into page images. Every digit quoted below was read from those page images. The places where the text layer and the picture disagree were read a second time from full-scale crops. The scripts are in `fixing\readings\scripts_atlas_delco\`, and nothing in the untrusted folder was run.

**What was read.** All 11 pages: the text (pp. 1 to 6), the references (p. 7), the figure captions (p. 8), and Figs. 1, 2 and 3 as pictures. No plotted point was turned into a number.

## 3. What was done

Apparatus (p. 2): "The data were obtained at SPEAR using the DELCO detector. The apparatus, described previously5), consists of a set of cylindrical multi-wire proportional chambers (MWPC) and a threshold Cerenkov counter, sensitive only to electrons, followed by spark chambers and shower counters. The latter consist of 3 layers of Pb (6rl total) and 3 layers of scintillator viewed by individual phototubes. These components subtend 60% of the full solid angle. Charged particles are tagged over 95% of the solid angle by means of the MWPC and pie-shaped (P) counters covering the region between 15° and 35° relative to the beam axis. A magnet provides 3.5 kG over the MWPC volume and allows a momentum measurement accuracy ΔP/P = 8 P (GeV)%."

Selection (p. 3):
- "The accepted eX events were required to have two and only two tracks of opposite charge, both with an associated shower counter pulse exceeding 0.3 minimum ionizing particles (mips) and deviating from collinearity by at least 20° when viewed along the beam axis."
- "In addition one particle had to be identified as an electron by an in-time Cerenkov pulse in the appropriate cell and the other as not an electron by the absence of such a pulse."
- "The efficiency of the Cerenkov counter as a function of electron momentum reaches its asymptotic value of about 94% at 300 MeV/c and drops to zero at about 100 MeV/c. We therefore allowed a minimum momentum of 0.2 GeV/c for the electron and of 0.3 GeV/c for the X particle. Finally, events were rejected if they had an in-time P counter tag."
- Photons: "The presence of a photon was indicated by a pulse in a shower counter unassociated with any charged track, whose total pulse height exceeded 3 mips." Events "consistent with the process e+e− → e+e−γ (presumably remaining in the sample due to a missed Cerenkov tag)" were rejected.
- Then (p. 4): "Accordingly a requirement of less than 3.3 mips is made on the X particle."

Normalization (p. 4): "The production cross-section ratios, R^2P_eX [σ(e+e−→eX)/σ(e+e−→μ+μ−)], for eX events with no detected photons are shown in Fig. 2a) and for all eX events in Fig. 2b). The normalization is made to wide-angle Bhabha pairs (e+e−) except at the ψ and ψ′ where we use μ+μ− pairs (in order to account for the vacuum polarization enhancement of the single photon propagator). The data were corrected for the detection efficiency which varies by less than 2% up to E_CM=4.5 GeV."

## 4. What an instrument registered

The tallies after selection, every digit as printed:
- Abstract (p. 1): "We have observed 692 events of the type e+e− → e± X∓ (X≠e) in the center of mass energy range 3.1 < E_CM < 7.4 GeV."
- Before the X pulse-height cut (p. 3): "The number of events satisfying these requirements is 840 of which 535 have no photons."
- After it (p. 4): "This results in a loss of 12% of real events and a final data sample of 692 events of which 459 have no photons."
- Misidentification (p. 4): "From Fig. 1 we estimate the background from particle misidentification to be less than 28 events. This estimate has been confirmed by selecting either e+e− or X+X− events which satisfy all the other cuts except for the pulse height cut."
- Two-photon feed-down (p. 4): "The feed down from the two photon interaction, e+e− → e+e− μ+μ− has been measured as < 2±.5% by counting the events with same-sign tracks in agreement with an independent calculation.6)" The text layer reads "< 2f.5%". The crop shows "< 2±.5%". Ref. 6 is "Jack Smith, private communication."
- "An upper limit both on this background and on that due to particle misidentification has been obtained from data at E_CM = 3.10(ψ), 3.50 and 3.52 GeV." (p. 4) The limit itself is not printed.
- Below charm threshold (pp. 4 to 5): "A comparison of the 70 events observed in the range 3.57 ≤ E_CM ≤ 3.72 GeV7) with those at higher energies in terms of rate, angular and momentum distributions and associated photons shows both sets of data to be consistant with the hypothesis of a common origin. For example the fraction of low energy events containing photons is (34±7)% as compared with (34±2)% for all eX events (and (90±1)% for XX events at the ψ′)." And: "the final sample of 70 events contains less than 5 misidentified events."
- Fig. 1 (p. 9; caption p. 8): "a) Shower counter pulse height distribution for electrons in the eX events. b) Pulse height distribution for the X particle. The dots indicate the pulse heights expected from a sample of 33% μ's and 66% π's. The dashed histograms were obtained at center of mass energies below charm threshold." The axes read "EVENTS" (ticks 0, 100, 200) and "MINIMUM IONIZING PARTICLES" (2, 6, 10, 14, "O/F"). Bin contents are not printed.
- Figs. 2 and 3 plot the cross-section ratio against E_c.m.; see section 5. The numbers of eX events, Bhabha pairs and μ pairs at each energy are not printed. Neither is the luminosity, nor any table of values.

## 5. What came through a model

**The plotted ratio.** R^2P_eX is the number of eX events divided by the normalization (Bhabha pairs, or μ pairs at the ψ and ψ′), expressed as σ(e+e−→eX)/σ(e+e−→μ+μ−) and corrected for detection efficiency (p. 4). The source does not write how the Bhabha number is turned into σ(e+e−→μ+μ−), nor how the efficiency was obtained.
- Fig. 2 (p. 10) plots R^2P_ex(0γ) in (a) and R^2P_ex(all) in (b) against "E_c.m. (GeV)" from 3 to about 7.4. Panel (a) has ticks 0, 0.04, 0.08, 0.12, 0.16 and panel (b) has ticks 0, 0.10, 0.20. The points carry vertical and horizontal bars, and each panel has one solid fitted curve.
- Fig. 3 (p. 11) plots R^2P_ex(all) for 3.50 ≤ E_CM ≤ 4.40, with ticks 0, 0.05, 0.10, 0.15 and 3.6, 3.8, 4.0, 4.2, 4.4. Its three curves are labelled "Spin 0" (dashed), "Spin 1/2" (solid) and "Spin 1" (dash-dot), and an arrow marks "Charm Threshold".

**The fit with the spin-1/2 form.**
- p. 5: "The data of Fig. 2 are well fitted by the theoretical cross section for pair production of a spin 1/2 τ lepton and give a value for the τ mass of (1782+2−7) MeV." This sentence carries no reference number. The formula is not written anywhere in the paper.
- Abstract (p. 1): "The data are well fitted by a pointlike spin 1/2 τ lepton with mass (1782+2−7) MeV, electronic branching ratio (0.160±0.013), and branching ratio to ≥ 3 prongs (0.32±0.05)." The mass is printed as 1782 with +2 above and −7 below. This was read from the scan on p. 1 and again on p. 5. The text layer has "(1782::)".
- Fig. 2 caption (p. 8): "a) The production cross section ratio, R^2P_ex, for eX events with no detected photons. The fit (χ²/dof = 17.3/15) indicates the cross section expected from a spin 1/2 τ lepton. b) R^2P_eX for all eX events (χ²/dof = 17.1/15). Both fits have excluded the ψ″ point (3.75< E_CM < 3.80 GeV) because of possible charm contamination." In the scan a small mark stands just above the decimal point of "17.3" (the text layer reads "17:3/15"). The crop reads 17.3.

**The branching products** (p. 5): "The fit in Fig. 2b) determines 2 b_e (1 − b_e − b_MP) = 0.168 ± 0.008, where b_e is the branching ratio for τ → ν_τ e ν_e and b_MP is the branching ratio for τ → ν_τ + ≥ 3 charged particles. The fit in Fig. 2a) yields 2 b_e b_X,0γ = 0.105 ± 0.007, where b_X,0γ is the branching ratio for τ → ν_τ + 1 charged particle (≠e)+ no detected photons." So the height of each fitted curve is set by these products, and the fit returns them.

**b_e and b_MP** (pp. 5 to 6): "Theoretically, the value of b_X,0γ is expected to be dominated by three decay modes (μ−νν, π−ν and π−π0ν) and have the approximate value (0.98 + 0.54 + 0.36 x 1.09) b_e=1.9 b_e.3) The factor 0.36 indicates the probability that both photons in the π0 decay escape detection. A detailed determination of the ratio b_X,0γ/b_e, based on the relative τ decay rates of Ref.3, combined with the data of Fig.2a yields b_e=0.160±0.013.10) Applying this value to the result of the fit to Fig. 2b) gives b_MP= 0.32±0.05. The values for b_e and b_MP are in agreement with earlier measurements.2)4)"
- Ref. 3 is "Y. S. Tsai, Phys. Rev. D4, 2821 (1974), H. B. Thacker and J. J. Sakurai, Phys. Lett. 36B, 103 (1971), F. J. Gilman and D. H. Miller, SLAC-PUB-2046 (1977) (Submitted to Phys. Rev.)".
- Note 10: "If the πν decay mode of the τ is absent then we measure b_e = 0.187 ± 0.015."

**The threshold** (p. 6): "In conclusion, we have observed a distinct threshold at E_CM = 3564+4−14 MeV for production of events containing one electron and one oppositely charged particle of a different type." The scan shows +4 above and −14 below. The paper does not say how this number was obtained. Reader's arithmetic, not the source's: 2 × 1782 = 3564, 2 × 2 = 4 and 2 × 7 = 14. The printed threshold is therefore, digit for digit, twice the fitted mass and its uncertainties.

**The spin comparison** (p. 5): "The abrupt threshold observed between E_CM=3.52 and 3.57 GeV (Fig. 3) argues against the assignment of integer spin for the τ which would result in a much more gradual threshold dependence.9)"
- Ref. 9: "Y. S. Tsai, SLAC-PUB-2105 (Submitted to Phys. Rev. Lett.)".
- Fig. 3 caption (p. 8): "R^2P_eX for all eX events with 3.50 ≤ E_CM ≤ 4.40. The three fitted curves indicate the threshold behaviour for different τ spins."
- For the "Spin 0" and "Spin 1" curves no χ², fitted mass, normalization or free parameter is printed.
- As drawn (described from the picture; no values read off): the Spin 0 and Spin 1 curves are already above zero at the left edge of the plot (3.50 GeV), above the two lowest points. The Spin 1/2 curve is flat near zero, then rises steeply just below 3.6 GeV.

**The conclusion** (p. 6): "The energy dependence near threshold and the absolute magnitude of the cross section for these events are consistent with a spin 1/2 heavy lepton. These data, combined with previous measurements in e+e− annihilation, provide overwhelming positive evidence for the existence of the third charged lepton, τ."

**Charm** (pp. 4 to 5):
- "below charm threshold (3726.±1.8 MeV)". This sentence carries no reference.
- On multiprong electron events MP_e: "we find5)8) sharp dips in the MP_e cross sections at E_CM = 3.85 and 4.25 GeV in clear disagreement with the eX data. Finally we expect the largest charmed contribution at the ψ″(3770) and the data (Figs 2 and 3) show this to be small."

## 6. The numbers the rows ask about

| Number | What the source prints, with place | Mark |
|---|---|---|
| O-031's "τ± J = 1/2" | No value of J is measured or printed as a result. The paper's words are "well fitted by a pointlike spin 1/2 τ lepton" (abstract), "consistent with a spin 1/2 heavy lepton" (p. 6) and "argues against the assignment of integer spin" (p. 5). | THROUGH A MODEL: "the theoretical cross section for pair production of a spin 1/2 τ lepton" (p. 5, no reference); the integer-spin forms are tied to Tsai, SLAC-PUB-2105 (ref. 9) |
| "692 events" | abstract; p. 4 | RAW: a tally after the cuts of section 3 |
| "3.1 < E_CM < 7.4 GeV" | abstract | RAW: the beam energies (how E_CM is known is not stated) |
| the rise "between E_CM=3.52 and 3.57 GeV" | p. 5; Fig. 3 | RAW for the two energies, which are the settings on either side of the rise. The rise itself is seen in R^2P_eX, which is efficiency-corrected and normalized (THROUGH A MODEL in that sense) |
| threshold "3564+4−14 MeV" | p. 6 | THROUGH A MODEL: the digits are twice the fitted mass. The paper writes "we have observed" |
| τ mass "(1782+2−7) MeV" | abstract; p. 5 | THROUGH A MODEL: the spin-1/2 fit to Fig. 2 |
| χ²/dof "17.3/15", "17.1/15" | Fig. 2 caption, p. 8 | THROUGH A MODEL: the spin-1/2 fit, with the ψ″ point excluded |
| 2b_e(1 − b_e − b_MP) = 0.168 ± 0.008; 2b_e b_X,0γ = 0.105 ± 0.007 | p. 5 | THROUGH A MODEL: the same fits |
| b_e = 0.160 ± 0.013; b_MP = 0.32 ± 0.05; b_e = 0.187 ± 0.015 if the πν mode is absent | pp. 5 to 6; note 10 | THROUGH A MODEL: the fits plus "the relative τ decay rates of Ref.3" |
| PDG 2026 S035M: "1783 +3-4" MeV, cited to "PRL 41 13" (1978), DOI 10.1103/PhysRevLett.41.13; event_count "692"; comment "e+ e- Ecm= 3.1-7.4 GeV"; technique "DLCO"; used_in_average 1, used_in_fit 1 (PDG database, measurement id 4361) | **Not printed in the preprint.** The preprint prints "(1782+2−7) MeV", twice (p. 1 and p. 5). The two differ in the central value (1782 against 1783) and in both uncertainties (+2 −7 against +3 −4). | THROUGH A MODEL, if it is the same kind of fit. The paper on disk does not show how 1783 +3 −4 was obtained |

**On the preprint against the journal version (the lead's question 1).** The preprint says nothing that shows the journal version to differ. It says only "April 1978" and "Submitted to Phys. Rev. Letters" (p. 1). It carries no note of a revision, an erratum or a later value. The difference between its "(1782+2−7) MeV" and the PDG's "1783 +3-4" cited to PRL 41, 13 is a fact of the two documents. Whether the journal printed 1783 +3 −4, or the Group's line differs from the journal for another reason, this reader cannot say, because the journal version was not read. The PDG's number of events (692) and energy range (3.1 to 7.4 GeV) are the preprint's.

## 7. What is independent of what

- The mass, the threshold, the two branching products and the two χ² values all come from the fits to the same 692 events (Fig. 2). The threshold's digits are twice the mass's, so the threshold cannot test the mass.
- Fig. 3's spin comparison uses R^2P_eX(all) for 3.50 to 4.40 GeV, the same points as part of Fig. 2b. So the spin-1/2 fit quality and the comparison of spins rest on one set of readings.
- b_e uses the Fig. 2a fit with a theoretical ratio (ref. 3). b_MP uses b_e with the Fig. 2b fit. Neither is independent of the fits.
- The misidentification and two-photon checks (same-sign tracks; e+e− and X+X− events; the 3.10, 3.50 and 3.52 GeV data) use the same runs.
- The "earlier measurements" (refs. 2 and 4: Perl's 1977 review; PLUTO, Burmester et al., Phys. Lett. 68B, 297 (1977); DASP, Brandelik et al., Phys. Lett. 73B, 109 (1978)) are other experiments. Ref. 5 (Bacino et al., Phys. Rev. Lett. 40, 671 (1978)) is the same detector's earlier paper.

## 8. What the source does not say

- No cross-section formula, for any spin. The spin-1/2 form is "the theoretical cross section for pair production of a spin 1/2 τ lepton" (p. 5), with no reference attached. The integer-spin forms enter only through "which would result in a much more gradual threshold dependence.9)".
- The words "QED", "electrodynamics", "S wave", "P wave", "Dirac", "form factor" and "3/2" do not appear, nor any phrase naming one photon as the way the pair is produced. "pointlike" appears in the abstract ("a pointlike spin 1/2 τ lepton") and on p. 2 ("a cross section consistent with point-like production"). "single photon propagator" appears once, in the normalization sentence on the ψ and ψ′ (p. 4).
- No spin other than 0, 1/2 and 1 is shown or discussed. Spin 3/2 is not mentioned.
- For the Spin 0 and Spin 1 curves: no fit result, no χ², no fitted mass, and no statement of which parameters were free.
- For the spin-1/2 fits, the paper names the mass and the branching products as the results. It does not say whether any other parameter was free.
- No table of R^2P_eX values, of events per energy, or of luminosities. The number of energy points is not stated.
- How the efficiency correction was made (only that it "varies by less than 2% up to E_CM=4.5 GeV"); above 4.5 GeV, nothing.
- Where "3726.±1.8 MeV" comes from.
- The τ+ and τ− are not told apart. The events are e± X∓, and the pair is the paper's interpretation. X is not identified event by event; Fig. 1's dots assume "33% μ's and 66% π's".

## 9. Answers to the questions in the task

**1. What did the detector register?** Two-prong events in DELCO at SPEAR, for 3.1 < E_CM < 7.4 GeV. Each has one electron (an in-time Cerenkov pulse) and one opposite-charge non-electron, at least 20° from collinear, with shower-counter pulse heights. There were 840 events, then 692 after the X pulse-height cut (459 with no photons) (pp. 3 to 4). Wide-angle Bhabha pairs (μ pairs at the ψ and ψ′) served for normalization (p. 4). The printed readings are these tallies, the photon fractions (34±7)%, (34±2)% and (90±1)%, and the Fig. 1 histograms. The cross section is shown only as the efficiency-corrected ratio R^2P_eX = σ(e+e−→eX)/σ(e+e−→μ+μ−), plotted against E_CM in Figs. 2 and 3. It is never printed as numbers.

**2. What does the paper conclude about the spin, and by which steps?** Its words: "The energy dependence near threshold and the absolute magnitude of the cross section for these events are consistent with a spin 1/2 heavy lepton" (p. 6). The steps are:
- Fit Fig. 2 with "the theoretical cross section for pair production of a spin 1/2 τ lepton" (χ²/dof = 17.3/15 for no photons and 17.1/15 for all; mass (1782+2−7) MeV).
- Fig. 3 draws "three fitted curves" for spin 0, 1/2 and 1.
- "The abrupt threshold observed between E_CM=3.52 and 3.57 GeV (Fig. 3) argues against the assignment of integer spin" (p. 5).

Only the spin-1/2 fit results are printed. None are printed for spin 0 or 1, and spin 3/2 is not considered. The "absolute magnitude" enters through the fitted products 2b_e(1 − b_e − b_MP) and 2b_e b_X,0γ. With ref. 3's theoretical decay ratio these give b_e and b_MP, which are "in agreement with earlier measurements" (p. 6).

**3. Which premises carry each step?**
- The spin-1/2 pair cross section: "the theoretical cross section for pair production of a spin 1/2 τ lepton", "pointlike" (abstract). It is not measured, and no reference is attached.
- The integer-spin threshold forms: Tsai, SLAC-PUB-2105 (ref. 9).
- b_e: "the relative τ decay rates of Ref.3" (Tsai 1974; Thacker and Sakurai 1971; Gilman and Miller 1977).
- The efficiency correction (method not stated) and the normalization to Bhabha or μ pairs.

The paper names no theory: "QED" is not in it.

**4. Raw or through a model?** THROUGH A MODEL. The spin statement is a comparison of the efficiency-corrected threshold rise with theoretical pair cross sections for each spin: spin 1/2 by "the theoretical cross section", integer spin by Tsai (ref. 9). The paper offers no route to the spin that avoids these forms. Its only spin evidence is that comparison, together with the agreement of the fitted magnitude through the theoretical decay ratios.

**5. What the paper does not show that the row says or implies.**

| Inventory row O-031 / census CEN-0013, CEN-0014 | The paper |
|---|---|
| "692 events e+e- -> e X ... were counted at total collision energies 3.1 to 7.4 GeV at SPEAR; the cross section rose abruptly between 3.52 and ..." | Matches: "692 events of the type e+e− → e± X∓ (X≠e) in the center of mass energy range 3.1 < E_CM < 7.4 GeV" (p. 1); "The abrupt threshold observed between E_CM=3.52 and 3.57 GeV" (p. 5). The "cross section" is the ratio R^2P_eX, efficiency-corrected and only plotted |
| "τ± J = 1/2" | No J is measured: "consistent with a spin 1/2 heavy lepton" (p. 6); "argues against the assignment of integer spin" (p. 5). Spin 3/2 is not considered. τ+ and τ− are not separated: the events are e± X∓ |
| "THROUGH A MODEL: 'QED cross section for e+ e- -> tau+ tau- through one photon for a pointlike spin-1/2 lepton (Tsai)'" | The paper does not say "QED" and does not say "through one photon". It does not attach Tsai to the spin-1/2 cross section: that sentence (p. 5) has no reference. Tsai's SLAC-PUB-2105 (ref. 9) is attached to the integer-spin statement, and Tsai 1974 (ref. 3) to the τ decay rates. The paper does say "pointlike" (abstract) |
| census J_source_premises: "integer-spin pairs are produced in a P wave and rise slowly at threshold, half-integer-spin pairs in an S wave and rise abruptly (conservation of J and P in e+e- -> one photon -> pair; law)" | Not in the paper. The paper says only that integer spin "would result in a much more gradual threshold dependence.9)" |
| census: "tau decay branching ratios used to relate e X counts to the pair cross section (IMPORT)" | In the paper the branching products are returned by the fits (p. 5). The theoretical decay ratios of ref. 3 are used only to split b_e from b_X,0γ (pp. 5 to 6) |
| census J_status_quote (the PDG listing header: "BRANDELIK 78 ruled out pointlike spin-0 or spin-1 particle. FELDMAN 78 ruled out J = 3/2. KIRKBY 79 also ruled out J=integer, J = 3/2.") | Those are other papers. This paper rules out nothing in so many words: it "argues against" integer spin |

## 10. Not read

- The journal version, Phys. Rev. Lett. 41, 13 (1978). Every quotation above is from the preprint SLAC-PUB-2113.
- The cited papers: Tsai, SLAC-PUB-2105; Tsai, Phys. Rev. D4, 2821; Thacker and Sakurai; Gilman and Miller; Bacino et al., PRL 40, 671; PLUTO; DASP; Perl; Kirkby.
- The plotted points of Figs. 1 to 3 were not turned into numbers.

## 11. Derived images (sha256), in `source_delco_1978_untrusted\derived_page_images\`

page01_small 57a75f03a3a81f67130ac61d0a6839e7b61e781ba40a426c54b59c53c4017c63; page02_small 7f4b3f9d827a07218e2b4a6d5e53e3313db8196e4568eff33492ebd91727b136; page03_small c6cff6d3aa01f693ddab670a55e50667938031daed1e469def2889de78cb479f; page04_small fc5c5c0f7663239474fd16fdb8dbc1ef94da1a739f7e2f8998939880bd0512a3; page05_small 12ccf4ae60c54382de8c115b4599d8730076bd4abd9a475f808fc586318e2f91; page06_small 1e4f42692ae86bd539ec4b352170ceadd981abde346737a5c3e58c5ed79f41f8; page07_small 68e0f55d2298ef6e675d4a95a8f2c30dc81aa9d939016e53a0f03793ba662788; page08_small cdeb21ef392fb72f5c7f44b494f3177d67f06a74b7094f5537ba8bb8437c17ab; page09_small 85a12406e372aea5cd11da2f650bcd47221fdc9eaa32edcc80ffb7135cbcbb9c; page10_small 2c0ceab1b679e361e53bb5f997cb5c07f9512c351305b3771c45d18802cd0bbf; page11_small 06b317f14b4945c7a52a5778344ee1b38fa29ed002ef02229fd8906fd8ff0fb9; crop_p1_abstract 1ab4db1ff7919eeee4116409f0e1fedfda716c305ffb23304a78e59b903541c5; crop_p4_charm 357f3e0face8f98019b24bdea1a16c69a278ea1dd701dfd7b30c8eb8065ce63a; crop_p4_feed 70ae96b5e2e651e3d58ddb2e02261c948a1a785effe48944a6bd869a0805f903; crop_p5_mass cd068147ef7e6725403783e755c38278716826032b413f741c6d9a8c2e4a50db; crop_p6_thr 2920e4d88e891e574f5d6fe5ca5ac31b8e906916580d15276045f033dd213ee8; crop_p8_chi f8d6fa1f9eb15bd5935776eba4d4a373bacb15c89c83f491a7f7384f08a40077.
