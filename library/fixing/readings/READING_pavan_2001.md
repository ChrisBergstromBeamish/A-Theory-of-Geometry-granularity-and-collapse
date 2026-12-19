# Reading of Pavan and others 2001: precision π±p elastic differential cross sections across the Δ (pavan_2001)

Read by a reader (Claude Opus 5.5) on 18 December 2026, 18:53 to 19:07 PST (02:53 to 03:07 UTC on 19 December), for the lead, under `fixing\BRIEF_source_reading.md`. Not the author's words. Quotations are the source's, word for word; everything outside quotation marks is my wording of what the source says. Numbers marked "(computed here)" are my arithmetic on printed values, not numbers printed in the source.

Map blocks read first: UNI-010 in `fixing\FIXING_MAP_v0.1.md` (l.1001 to 1008); UNI-010 and OBS-095 in `theory_repo\library\THREE_OBJECTS_NUMERICALLY_DEFINED.md` (l.1324 and l.2014; the same text as `fixing\reference_parts\PART_B.md` l.478 and l.661, checked line by line); inventory row O-095 and its notes in `fixing\OBSERVATIONS_ON_FILE_v0.1.md` (l.152, l.279, l.312, l.369).

Places: "l.N" without a file name is line N of the authors' TeX source, `source_pavan_2001_untrusted\tex\Paper.tex`. Sections, equations, tables and figures carry the numbers the arXiv PDF prints (checked against its text layer): Eq. (1) the channel momentum calibration, (2) the cross section, (3) the number of beam pions, (4) the "Poisson" multiple-pion factor, (5) the "VETO" multiple-pion factor, (6) the background subtraction; Tables I to IX; Figs. 1 to 22.

## 1. The source

- Authors: M.M. Pavan, J.T. Brack, F. Duncan, A. Feltham, G. Jones, J. Lange, K.J. Raywood, M.E. Sevior (University of British Columbia); R. Adams, D.F. Ottewell, G.R. Smith, B. Wells, R.L. Helmer (TRIUMF); E.L. Mathie, R. Tacik (University of Regina); R.A. Ristinen (University of Colorado); I.I. Strakovsky (Petersburg Nuclear Physics Institute); H-M. Staudenmaier (University of Karlsruhe) (l.19 to 52).
- Title: "Precision Pion--Proton Elastic Differential Cross Sections at Energies Spanning the Δ Resonance" (l.15 to 16).
- Journal: Phys. Rev. C 64, 064611 (2001), doi:10.1103/PhysRevC.64.064611 (as the arXiv abstract page gives it: "Phys.Rev. C64 (2001) 064611").
- arXiv: nucl-ex/0103006, one version only, "[v1]", "Submitted on 15 Mar 2001"; arXiv comment: "39 pages, 22 figures (some with quality reduced to satisfy ArXiv requirements. Contact M.M. Pavan for originals). Submitted to Physical Review C".

## 2. How read

Everything fetched is in `fixing\readings\source_pavan_2001_untrusted\` (untrusted data; nothing in it was run). One plain request per address, generic client name. The archive was listed before it was opened (33 plain file names, no folders).

| File saved | Address | Time (UTC, 19 Dec 2026) | sha256 | What it is |
|---|---|---|---|---|
| `eprint_nucl-ex_0103006.bin` (579,574 bytes) | https://arxiv.org/e-print/nucl-ex/0103006 (301 to /src/nucl-ex/0103006) | 02:53:35 to 02:53:36 | 023b9bb8285839f742f1c849517c56e125ac0a42fb24193f93f3e22f2f04c1bf | The authors' source, served as "arXiv-nucl-ex0103006v1.tar.gz": `Paper.tex`, 26 `.eps` figures, 5 style files |
| `eprint_headers.txt` | the same request | the same | ed47d01f6eeefe5c8f64ba1db97a7babd503db1d53b661254489aa7b2e2e8d5e | HTTP headers of that request |
| `tex\Paper.tex` (2791 lines; the other 32 files of the archive are beside it in `tex\`) | extracted from the archive | 02:53:45 | a6eac5b3a005c04585d4b8eab305c0970b52193c5c919dce2d2b7f3ce11541a9 | The full text, read in full |
| `arxiv_pdf_nucl-ex_0103006.pdf` (983,318 bytes, 39 pages) | https://arxiv.org/pdf/nucl-ex/0103006 | 02:53:45 to 02:53:46 | 2f9f9282bb220217a1f451fd1772b1e8f942dda319e16b1a23f0382b8386581c | The arXiv PDF |
| `arxiv_abs_nucl-ex_0103006.html` | https://arxiv.org/abs/nucl-ex/0103006 | 02:53:46 to 02:53:47 | 05c853f7016421d0130bab5e3a0f955a8282ea50da4aef11a245ba6c3b7ac2cb | The abstract page (versions, comment, journal reference) |
| `derived_pdftotext_layout.txt`, `derived_pdftotext_raw.txt` | made here from the PDF with `pdftotext` (with and without `-layout`) | 02:55 | c4f62a8bd947c59f8f79d47639fbe2000359a23c2f48746a6ee7c6bc1ae2de7f; 5cec24d12bd2ce52c9a6b93983c6c57cb102a3912a187ed2ee5f80d0a9c20731 | The PDF's text layer (derived, not fetched) |

- The PDF's sha256 is the one `DEL\III-delta\sources.md` l.187 gives for the transcriber's download of 30 November 2026 ("dl_pavan/pavan2001.pdf (arXiv nucl-ex/0103006) | 2f9f9282bb220217a1f451fd1772b1e8f942dda319e16b1a23f0382b8386581c"). So the transcription on disk was made from this same file. The 30 November file is no longer on disk (the scratchpad folder `dl_pavan` that sources.md names is empty).
- REFUSED: https://www.hepdata.net/download/submission/ins554203/1/csv, requested once at 02:57:01, returned an HTML challenge page ("Just a moment..."), not the archive. Deleted, not retried. The HEPData cross-check that sources.md l.47 reports ("All 108 pi+ entries agree in angle, value and uncertainty") was not redone here.
- The copy on disk: `LEAN\patterns\evidence\UNI-41\del\III-delta\pavan2001_TRIUMF_piplus_p_dsdo.csv` (sha256 3187a1fd3f7c26d22d54470ff23547f2f5f442ecd7636c3e56aa1c83d6d5cd9d; 108 data rows: the 107 printed π⁺p values and the deleted point as an empty row) with its notes in `...\III-delta\sources.md` section 1 (l.43 to 56; sha256 885305482fb755c627296aaeebf1325b7339975b1562a72e400571799ebcaa8b). The copy on disk is a transcription of Tables III to IX with notes, not the full text. The inventory's "full text" (O-095) means that the transcriber worked from the whole arXiv PDF (sources.md l.46); no full text of the paper was on disk before this reading.
- What I read: `Paper.tex`, every line from 1 to 2791: the abstract, Secs. I to V, Appendix A, the reference list, all 22 figure captions and Tables I to IX (the π⁻p columns read, not copied). The PDF was used through its text layer only: to confirm the numbering of sections, equations, tables and figures, and to check the table values a second time (Q6). The 26 figures were not viewed as images.
- Scripts (mine, outside the untrusted folder, run as `python -I -B -X utf8`): `fixing\readings\scripts_pavan_2001\pavan_compare.py` (sha256 4fabbcd804080630e1a22c1c5df7753c53f3f39b6745c06cf4537fc86165190b), the comparison of Q6; `pavan_ratios.py` (sha256 38b2cbfccd4e504bc5c62e1a11c6b8d5303b221750dcf10fef27c1b9f57dada5), the exact ratios of section 7 and the percentages of section 6.

## 3. What was done

**Aim and coverage.** "A precision measurement of absolute π±p elastic differential cross sections at incident pion laboratory kinetic energies from T_π = 141.15 to 267.3 MeV is described. Data were obtained detecting the scattered pion and recoil proton in coincidence at 12 laboratory pion angles from 55° to 155° for π⁺p, and six angles from 60° to 155° for π⁻p. Single arm measurements were also obtained for π⁺p energies up to 218.1 MeV, with the scattered π⁺ detected at six angles from 20° to 70°. A flat--walled, super-cooled liquid hydrogen target as well as solid CH₂ targets were used." (abstract, l.57 to 66)

**Beam (Sec. II A, l.207 to 373).** "The experiment was conducted on the M11 pion channel at TRIUMF" (l.175). Pions from a beryllium target in the 140 μA proton line BL1A, proton pulses "∼3-4 ns wide occurring with a repetition rate of 23.06 MHz" (l.210 to 212). Three beam scintillators of 1.59 mm NE110: S1, 25.4 mm × 102 mm, 903 mm upstream of the target centre; S2A and S2B, 12.7 mm × 44.5 mm, 410 and 405 mm upstream (l.216 to 228). An incident particle: "BEAM ≡ S1·S2A·S2B·S2BH-bar" (l.264 to 265), where S2BH-bar marks a "no--proton" event (l.258 to 259). Spot at the target "typically 10 x 8 mm² and 1° x 4° at half-maximum" (l.236). A VETO paddle, 201 × 201 × 6.35 mm³, 1230 mm downstream, "intercepted >95% of the incoming pion beam" (l.247 to 249). Particle type by the time between BEAM and "TCAP", "a signal produced by a capacitive pickup in the primary proton beam line" (l.271 to 275). For π⁺, momentum slit 18 mm, "1% FWHM δp/p" (l.295 to 296); "typically 1.5MHz ... target rates" for π⁺ (l.299 to 300). Beam momentum: Eq. (1), from an NMR reading of the first dipole and a calibration by "pion--electron TOF differences" made after the experiment (l.324 to 349); energy loss to the target centre from "the full Bethe--Bloch equation" (l.360 to 364).

**Spectrometer (Sec. II B, l.376 to 527).** Six pion arms, each two 3.2 mm NE102 scintillators: π1, 49 mm × 165 mm at 792 mm; π2 "on average 40.03±0.06 mm wide by 99.90±0.09 mm high ... mounted 1231±3 mm from the target centre"; "angular positions to be known to better than ±0.2°" (l.388 to 398). Six proton arms P1, 90 mm × 400 mm × 3.2 mm, "situated 926±3 mm from the target", angles to "about ±0.1°" (l.404 to 414).
- Two-arm event: "ARM_i ≡ BEAM·Π_i·P_i" with Π_i ≡ π1_i·π2_i (l.420 to 422, l.448 to 451). "The πp scattering yield was obtained from the spectra of TOF differences of particles to the pion counters relative to those to the proton counters." (l.455 to 457)
- Pion lab angles: "{60, 75, 95, 115, 135, 155} ("set A") at all energies with θ_tgt=53.6°, and an additional set at {55, 65, 85, 105, 125, 145} ("set B") for a few π⁺p energies with θ_tgt=50.6°" (l.467 to 471); set B "at 141.2, 168.8, 218.1, and 267.3 MeV" (l.1521 to 1522). The tables do not print "set A" or "set B"; the CSV column `arm_set_identified_by_this_agent` is the transcriber's assignment, and it agrees with the lab-angle order.
- Single arm (π⁺ only, LH₂ only, at 141.15, 168.8 and 218.1 MeV, l.187 to 189): "θ_π ∈ {20, 30, 40, 50, 60, 70} degrees with the proton arms removed from the EVENT coincidence. In this case an ARM_i event was defined by the coincidence BEAM·Π_i" (l.505 to 508); target at −39.4° (l.522).

**Targets (Sec. II C, l.529 to 728).**
- LH₂: a ring "14.99±0.03 mm thick" with two mylar windows (l.580 to 581); target hydrogen "maintained at 18.05±0.05 psia" (l.585 to 586). "The linear thickness of the LH₂ target between the inside surfaces of the mylar windows was 15.04±0.06 mm, comprised of 14.99 mm from the machined depth of the ring, a correction taking into account shrinkage when cooled to 20K, bulging of the windows due to the hydrostatic head, and also a thin layer of epoxy bonding the windows to the ring." (l.610 to 614) Temperatures "inferred from vapour pressure tables [Tapper 1965], were 20.63, 20.58, 20.56, and 20.55±0.02K" (l.630 to 632); densities "inferred from molar volume vs. temperature tables" (l.638 to 639); "The average of the normal- and para--hydrogen densities was used since the exact value of the normal/para ratio was unknown." (l.639 to 641) "This introduces a 0.2% uncertainty to the target density" (l.644). "the target areal density was determined to be 106.2±0.5 mg/cm², or 63.43±0.32 10⁻⁶ mb⁻¹" (l.647 to 649). Target angle 53.6° (set A), 50.6° (set B) (l.657 to 659), −39.4° (single arm).
- LH₂ background: "Target empty data for background measurements were obtained by evacuating the target cell of all the LH₂ and residual gas, and replenishing it with helium from the domes. The helium pressure was adjusted to maintain the same areal thickness as in target full operation: 15.8 psia at a target angle of 53.6° and 16.1 psia at -39.4°." (l.617 to 621)
- CH₂: "127 x 127 mm² square slabs of ρ=0.93 gm/cm³ CH₂, with a slab of 100 x 100 mm² square carbon graphite used for background measurements" (l.543 to 545). "The densities were obtained from measurements of the linear dimensions together with weights measured using a Mettler balance." (l.547 to 548) "The hydrogen and carbon contents of the CH₂ targets were determined to 1% accuracy by chemical analyses provided by a commercial laboratory" (l.551 to 553). "The CH₂ target angle was fixed at 53.0° at all energies except 218.1 MeV, where it was 50.0°." (l.568 to 570) Thicknesses "≈0.5 mm (target "A"), 2.0 mm ("D"), 3.2 mm ("E"), and 5.2 mm ("D"+ "E")" (l.955 to 956). "data runs were followed immediately by the graphite background runs" (l.722 to 723).
- When: "During target emptying (filling), the target would be moved out of the beam, and the time used to conduct measurements with the solid targets." (l.719 to 720)

Table I (l.2418 to 2435), copied whole: "Areal densities of target nuclei for the carbon, LH₂ and CH₂ targets used in the experiment."

| Target | Thickness [mg/cm²] | H Thickness [10⁻⁶ mb⁻¹] |
|---|---|---|
| LH₂ | 106.2 ± 0.5 | 63.43 ± 0.32 |
| CH₂ "A" | 44.0 ± 0.1 | 3.78 ± 0.04 |
| CH₂ "D" | 185.8 ± 0.7 | 16.00 ± 0.16 |
| CH₂ "E" | 294.2 ± 0.3 | 25.30 ± 0.25 |
| graphite | 285.7 | - |

**Data acquisition (Sec. II D, l.731 to 774).** "The pulse height and timing signals from every scintillator in the system were recorded using CAMAC electronics" (l.734 to 735); "the BEAM output was fed into two independent scalers as a consistency check" (l.739 to 740); "The live time (or duty factor) (f_LT) of the data acquisition system was determined from the ratio of LAMs/EVENTs." (l.753 to 755)

## 4. What an instrument registered

The instruments of this experiment registered:
1. Scaler tallies: BEAM coincidences, B, in "two separate CAMAC scaler modules" and visual scalers (l.992 to 997); EVENTs and LAMs (live time); the coincidences of each arm; the VETO rate; BEAM hits in the 2 and 3 beam buckets after an initial one (l.283 to 293).
2. Time and pulse height of every scintillator: the π2 to P1 TOF difference (two-arm), the π2 TOF relative to BEAM (single arm), the BEAM to TCAP time (beam composition), the VETO time (multiple pions) (l.734 to 738, l.1358 to 1363, l.1416 to 1418, l.1465 to 1468).
3. The NMR probe on the first channel dipole, B1 (l.324 to 326); for the calibration, "pion--electron TOF differences between scintillators" (l.333 to 337).
4. Target pressures: "The helium pressure and target--helium pressure differential were digitized and read--out online at regular intervals" (l.608 to 609).
5. Dimensions and positions (transit, machinist's comparator, Mettler balance), the chemical analysis of the CH₂, and the energy loss of beam protons in the LH₂ target in silicon detectors (l.681 to 690).

Which printed numbers are such readings:
- No yield, scaler tally or spectrum content is printed as a number anywhere in the paper. Tables III to IX print cross sections only. Figs. 4 and 5 show example TOF spectra (captions read; figures not viewed).
- The printed numbers that are readings or measured dimensions of this experiment, each with its place:

| Printed | Value as printed | Place | Note |
|---|---|---|---|
| π2 size and distance | "40.03±0.06 mm wide by 99.90±0.09 mm high", "1231±3 mm" | l.395 to 397 | the size is "based on average of several measurements on a single π2 counter made during the course of TRIUMF Experiment E322" (ref. [brack-pc], l.2002 to 2004), an earlier experiment |
| geometric solid angle | "2.646±0.013 msr" | l.830 | from those dimensions |
| P1 distance; arm angles | "926±3 mm"; "better than ±0.2°" (pion); "about ±0.1°" (proton) | l.409, l.394, l.413 to 414 | |
| LH₂ ring; pressures | "14.99±0.03 mm"; "18.05±0.05 psia"; cooling "15.6 to 16.0 psia"; empty-target helium "15.8 psia", "16.1 psia" | l.580, l.585 to 586, l.620 to 621 | |
| window deflection; hydrostatic head | "1.83 mm/psid" (test bench); "140±10 mm", "14±1 mpsid", "0.026±0.002 mm" | l.598 to 599, l.604 to 607 | |
| CH₂ density; CH₂ thicknesses | "ρ=0.93 gm/cm³"; Table I | l.544, l.2430 to 2432 | from dimensions, balance and chemical analysis |
| beam rates of the rate test | "0.34, 0.87, 1.4, 3.1, and 6.7 MHz" | l.1305 | |
| live time | "0.98 or better" | l.1628 to 1629 | a ratio of two scaler tallies |
| π⁺ fraction | "≥98% at all energies" | l.1078 | from "Gaussian fits to the TCAP timing spectra" (l.1042 to 1043) |
| LH₂ thickness by proton energy loss | "X₀= 104.4±0.8 (stat.)±1.7 (norm.) mg/cm², θ₀= 0.7°±0.4°" | l.688 to 690 | a fit of "X=X₀/cos(θ+θ₀)" to readings at four target angles |
| LH₂ target-angle test | "common offset of 0.86±0.36°"; "0.6±0.4°" without one outlier | l.676 to 678 | a fit of "cos(θ_tgt + θ₀)/cos(θ_tgt)" to cross sections at 168.8 MeV |
| LH₂ temperatures | "20.63, 20.58, 20.56, and 20.55±0.02K" | l.631 to 632 | "inferred from vapour pressure tables", so through tables |

- The beam energies T_π, the c.m. angles θ_cms and every value in Tables III to IX come through the steps of section 5.

## 5. What came through a model

### 5.1 The equations, as the source writes them

- Eq. (1) (l.342 to 349): P_M11 [MeV/c] = 326.7·(B1 − 0.00171) ± 0.2%, "where B1 is the magnetic field strength in Tesla" [SOURCE TERM], "and the ±0.2% uncertainty in P_M11 corresponds to the spread in the calibration points from the best fit line".
- Eq. (2) (l.787 to 805): dσ/dΩ(T_π, θ_cm) = Y(T_π, θ_lab)·cos θ_tgt·J(T_π, θ_lab) / [N_π·ΔΩ_eff(T_π, θ_lab)·N_prot·ε], "where Y = number of detected πp events at laboratory angle θ_lab, θ_tgt = target angle, N_π= number of beam pions incident on target, ΔΩ_eff = effective laboratory solid angle for πp detection, N_prot = number of target protons/cm², ε = scintillator efficiencies, and J is the Jacobian transformation from the laboratory to centre-of-mass reference frame."
- The effective solid angle (l.885 to 895): "ΔΩ_eff = (N_H/N_mc)·ΔΩ_mc (± 100/√N_H %) where N_H was the number of π2 counter hits in the simulation."
- Eq. (3) (l.975 to 987): N_π = B·f_LT·f_π·f_D·f_L·f_S, "where B = BEAM coincidences recorded by hardware scalers, f_LT = data acquisition live time fraction (efficiency), f_π = pion fraction to the channel exit, f_D = pion survival fraction (decay) from channel exit to target centre, f_L = pion survival fraction after interaction losses to target centre, and f_S = correction factor accounting for multiple pions traversing the target."
- Eq. (4) (l.1249 to 1253): f^p_S = λ_T(1 − γ e^(−λ_B)) / (1 − e^(−λ_B)), with "ρ = λ_B / λ_T" and "γ = 1− ρ" (l.1242 to 1243).
- Eq. (5) (l.1290 to 1295): f^v_S = (λ_T e^(−λ_T))·ρ / (1 − e^(−λ_B)).
- Eq. (6) (l.1372 to 1383): Y = Y^fg − κ·Y^bg_back, κ = (N^fg_π/N^bg_π)·(ΔΩ^fg/ΔΩ^bg)·(ε^fg/ε^bg)·(cos θ^bg_tgt/cos θ^fg_tgt)·(N^fg_back/N^bg_back).
- The net-yield uncertainty (l.1647 to 1652): ΔY = √((δY^fg)² + (κ·Y^bg_back)²·((δκ/κ)² + (δY^bg_back/Y^bg_back)²)).
- Not written in the paper: the Bethe–Bloch formula and its inputs (only "the full Bethe--Bloch equation [46]", ref. [46] "LOSSPROG, An Energy Loss Program. L.G. Greeniaus, University of Alberta", l.364, l.2000 to 2001); the form of J; how θ_cms is obtained from θ_lab; the hadronic-loss program ("Details, including a sample loss calculation, can be found in Ref. [mythesis]", l.1891 to 1892).

### 5.2 Every correction, its size and uncertainty as printed, and its kind in the source's words

| # | Correction | Enters | Size as printed | Uncertainty as printed | Kind, in the source's words | Place |
|---|---|---|---|---|---|---|
| 1 | Channel momentum calibration | T_π | Eq. (1); the old calibration differs by "≈0.25%" | "±0.2%" | MEASURED in this experiment's channel: "another detailed calibration was performed subsequent to the experiment by measuring pion--electron TOF differences", fitted by "the best fit line" | l.324 to 358 |
| 2 | Energy loss to the target centre | T_π | "ΔT_π typically 2 MeV" | "estimated as 10% of the total loss ... added in quadrature to the ±0.20% momentum uncertainty"; T_π uncertainty 0.6 to 0.9 MeV (table headers); "The variations in the cross sections associated with the resulting momentum uncertainty are less than about 1.7%" | CALCULATED: "determined using the full Bethe--Bloch equation [LOSSPROG]" | l.360 to 373 |
| 3 | Geometric solid angle | ΔΩ_eff | "2.646±0.013 msr" | Table II, angle-dependent: "R_π2±3mm" 0.5%, "π2 Area" 0.3% | MEASURED dimensions (π2 size from Experiment E322) | l.829 to 831, l.2480 to 2481 |
| 4 | Effective solid angle: pion decay, multiple scattering, extended source, rescattering, proton-arm constraint, edges | ΔΩ_eff | interaction loss "about 2% to 5%"; extended source "<0.2%"; rescattering "up to ∼2% effect" in the worst cases; pion decay "a net reduction of ΔΩ_eff by 2--4%"; "The net result of the proton counter constraint was a (typically) 7% reduction in the effective solid angle"; edges "<0.1%"; π1 and/or P1 "no more than ≈9% in the worst case, and more typically by only ≈5%" | "MC statistics" 0.4% (Table II); "a priori ... smaller than about 1% (i.e., 10% uncertainty of the corrections)" | SIMULATED: "determined by Monte Carlo simulations"; "The GEANT detector description and Monte Carlo particle tracking program was used to simulate the πp scattering reaction in the TOF spectrometer for every {target, target angle, pion angle, trigger} configuration" | l.816 to 933, l.2479 |
| 5 | Hadronic inelastic losses of the scattered pion and recoil proton | ΔΩ_eff | "relatively large (up to 7%)" | "The hadronic loss uncertainty was estimated to be 10% of the actual loss suffered by the pions and protons" (Table II: 0.3 to 0.4%) | CALCULATED by a separate program: "A program was developed to calculate these losses, since it was found that the GEANT simulations were unreliable. Consequently, the hadronic losses were determined using the program and then applied post priori to the GEANT solid angle results" | l.1883 to 1892, l.1664 to 1665, l.2482 |
| 6 | Pion rescattering into the arms from the vacuum vessel and target ring | ΔΩ_eff (LH₂ single arm; most forward two-arm arm) | "only up to 1% in the forward angle single arm runs"; without it the single-arm results were "systematically larger than the two--arm results by about 1 to 4%" | "an additional uncertainty of 33% of the additional correction" | SIMULATED (GEANT hadronic elastic and quasi-elastic); tested by MEASURED single- and two-arm yields "obtained simultaneously" and by "another empirical method" (Fig. 22) | l.1846 to 1880 |
| 7 | LH₂ areal density | N_prot | "106.2±0.5 mg/cm², or 63.43±0.32 10⁻⁶ mb⁻¹" | "±0.5%"; density "0.2%" from normal/para; temperature "0.02% (0.01K)" | MEASURED cell thickness and temperatures, with densities "inferred from molar volume vs. temperature tables" and "The average of the normal- and para--hydrogen densities" | l.596 to 649, l.1618 to 1621 |
| 8 | LH₂ thickness check | (test only) | "X₀= 104.4±0.8 (stat.)±1.7 (norm.) mg/cm²" | as printed | MEASURED: "silicon counters to measure the energy loss of beam protons passing through the LH₂ target"; "Although the results from the latter three settings were perfectly consistent with that of the vapour bulb technique ..., the -40.0° point was substantially lower" | l.681 to 697 |
| 9 | CH₂ proton density | N_prot | Table I | "±1% , as measured by chemical analysis by a commercial laboratory"; Fig. 11 caption: "These results confirm the quoted 1.4% relative density uncertainty for these targets." | MEASURED (dimensions, balance, chemical analysis) | l.547 to 553, l.1621 to 1624, l.2227 to 2228 |
| 10 | Target angle | cos θ_tgt | LH₂: "Final compromise values of θ₀=0.6±0.4° with X₀ = 106.2±0.5 mg/cm² (from the vapour bulb result) were adopted and applied to all the data taken with the LH₂ target." | LH₂: "±0.4°(zero offset)±0.2°(reproducibility) ..., corresponding to a ±1.1 (1.0)% uncertainty in cos θ_tgt for θ_tgt = 53.6 (50.6)° in the two-arm setups, and ±0.6% for θ_tgt = -39.4°"; CH₂: "±0.25° corresponding to δcos θ_tgt= 0.6%" | MEASURED tests (angle test at 168.8 MeV, proton energy-loss thickness, single-arm/two-arm overlap), combined into "compromise values" chosen by the authors; "The resulting uncertainty in the LH₂ target angle is the dominant source of normalization uncertainty in all data taken with that target" | l.651 to 710, l.1586 to 1594 |
| 11 | Beam scalers B, live time f_LT | N_π | f_LT "0.98 or better" | "negligible, <0.1%" | MEASURED: "the live time f_LT was measured as the ratio of the CAMAC scalers LAMs/EVENTs" | l.990 to 997, l.1625 to 1629 |
| 12 | Pion fraction f_π | N_π | π⁺ "≥98% at all energies"; proton leak corrections "never large (<0.5%)"; in-channel muons: "the correction f_π → 0.998·f_π" ("about 0.2±0.1%") | π⁺: "±0.3% at 141.1 MeV to ±0.1% at 267.2 MeV"; proton leak "(<0.1%)"; Table II: 0.2% | MEASURED: "it was measured experimentally in the phase-restricted beam runs"; "The π:μ:e ratios were determined from Gaussian fits to the TCAP timing spectra"; π⁺: "These results were used for f_π+ at all energies"; the 0.998 SIMULATED: "a Monte Carlo simulation ... using the REVMOC beam transport program" | l.999 to 1121, l.1160 to 1172, l.1180 to 1183, l.1600 to 1607 |
| 13 | Pion decay f_D | N_π | "varied between 0.961 at 141 MeV and 0.973 at 267 MeV"; to S2B "0.992" | "±0.2% in all cases ... Another 0.1% was added for the uncertainty in the contribution from pion decay within the channel" | SIMULATED: "calculated in a straightforward fashion by Monte Carlo simulation using the GEANT program", "using the beam phase-space parameters measured during the channel tuning phase"; GEANT and REVMOC "agreeing to better than 0.1% at all energies" | l.1123 to 1142, l.1608 to 1612 |
| 14 | Beam pion hadronic losses f_L | N_π | maximum "≈2.0% for the case of 168.8 MeV π⁺ in the LH₂ target oriented at 60°", "∼2±0.3%"; CH₂ "beam pion losses varied from 1.2% for target A to 2.4% for target E+D" | "15% of the calculated loss to the centre of the target, varying from 0.3% for 168.8 MeV π⁺p on the LH₂ targets, to 0.1% for 193.2 MeV π⁻p on the 2 mm CH₂ target" | CALCULATED: "The maximum total hadronic loss correction calculated in this way"; uncertainty from "the uncertainties in the pion--nucleus cross section estimates" and "the assumptions concerning the interaction losses" | l.1175 to 1200, l.959 to 960, l.1613 to 1617 |
| 15 | Multiple pions f_S | N_π (and Y in the VETO scheme) | "for a typical 3% multiple pion correction"; at the rate test "1% at 0.34 MHz, 4% at 1.4 MHz, to 26% at 6.7 MHz"; "the pion rate at the target was 97±0.3% of the VETO rate" | "A conservative estimate of ±10% is ascribed to the value of |1−f_S|"; "a ±5% variation in the target rate corresponded to δf^p_S≈±0.4%"; Table II: 0.4 (0.1)% | MEASURED rates in Eqs. (4) and (5); the target rate from the VETO rate through "our REVMOC beam simulation", "confirmed by test runs using a 15 cm diameter scintillator target"; two-arm: "The average of the Poisson and VETO corrected cross sections were used for the two--arm results"; single arm: "only the Poisson correction scheme was used" | l.1202 to 1353, l.1490 to 1493, l.1595 to 1599 |
| 16 | Backgrounds | Y | two-arm "never exceeded 7% of the foreground" (typical "≈1-3%", Fig. 4 caption); single arm "about 1.5:1 at 20°, to about 7:1 at 70°" foreground to background, "typically 25% (but even up to 50% at 20°)"; single arm "An estimated 0.2±0.2% residual proton background ... was subtracted"; CH₂ foreground/background relative normalization "negligible (<0.1%)"; ΔΩ_eff "differed (<1%) between the foreground and background targets" | Poisson statistics; "δκ arises mainly from the target angle uncertainties"; single arm cut placement "never larger than half of the statistical uncertainties" | MEASURED background runs (helium-filled empty target; graphite), subtracted by Eq. (6), whose solid-angle ratio is SIMULATED: "could be reliably determined by the Monte Carlo simulation" | l.455 to 465, l.510 to 514, l.722 to 728, l.1391 to 1451, l.1653 to 1663, l.2105 to 2107 |
| 17 | Scintillator efficiency ε; edge effect | Eq. (2) | "virtually 100% detection efficiency with negligible edge effects"; edge effect 0.1% (Table II) | as printed | MEASURED: "The pion detection efficiency of the lucite light guides attached to the scintillators was measured to be negligible"; P1 thresholds set to "cut half--way into the (minimum ionizing) electron signal" | l.383 to 387, l.444 to 447, l.2465 |
| 18 | Radiative corrections | none | "no radiative corrections were applied to the data" | — | "No such tails were observed in any of our spectra" | l.1670 to 1683 |
| 19 | Coulomb correction | none described | the word appears once, "(Coulombic and hadronic) rescattering from an experimental structure", inside the solid-angle simulation | — | — | l.847 to 848 |
| 20 | Averaging at 168.8 MeV | Table V two-arm LH₂ (73.9 to 161.0) and CH₂ | "weighted averages of runs taken with three different beam rates, and three different target thicknesses, respectively" | — | the authors' combination of MEASURED runs | l.1567 to 1574 |

Tests of the simulated corrections by measurements of this experiment (all π⁺p at 168.8 MeV): set-ups varied (P1 misaligned by +0.25°, P1 at 855 or 1020 mm, π1 or P1 out of the coincidence, Δp/p 3%): "Although the effective solid angles varied by as much as 5% among the various configurations, it is evident that all the data are consistent at about the 1% level." (l.935 to 946, Fig. 10); CH₂ thicknesses A, D, E, D+E: "The results are completely consistent within the relative normalization uncertainties." (l.948 to 969, Fig. 11); beam rates 0.34 to 6.7 MHz: "no monotonic systematic variation within the statistical uncertainties (≈1.3%) was observed" (l.1316 to 1318, Fig. 17); single and two arm simultaneous (Appendix A, Fig. 22).

Table II (l.2438 to 2487), copied whole, the source's uncertainty budget at 168.8 MeV. Caption: "Normalization (i.e. scattering angle independent) and typical angle--dependent uncertainties (100·σ_X/X) for the 168.8 MeV cross sections. All columns except the first refer to the two-arm configuration. The uncertainties at other energies are similar. The quantities in parentheses indicate final results which were obtained by averaging several runs (see text)."

NORMALIZATION UNCERTAINTIES (%)

| Factor | π⁺p 1 Arm LH₂ | π⁺p LH₂ | π⁺p CH₂ "D" | π⁻p LH₂ | π⁻p CH₂ "D" |
|---|---|---|---|---|---|
| N_prot | 0.5 | 0.5 | 1.0 | 0.5 | 1.0 |
| cos θ_tgt | 0.6 | 1.1 (0.9) | 0.6 | 1.1 | 0.6 |
| B | <0.1 | <0.1 | <0.1 | <0.1 | <0.1 |
| f_π | 0.2 | 0.2 | 0.2 | 0.6 | 0.6 |
| f_D | 0.2 | 0.2 | 0.2 | 0.2 | 0.2 |
| f_L | 0.3 | 0.3 | 0.2 | 0.2 | 0.1 |
| f_S | 0.4 | 0.4 (0.1) | 0.4 | 0.6 | 0.6 |
| f_LT | <0.1 | <0.1 | <0.1 | <0.1 | <0.1 |
| edge effect | 0.1 | 0.1 | 0.1 | 0.1 | 0.1 |
| √Σ(Δ_i)² | 1.1 | 1.3 (1.1) | 1.3 | 1.4 | 1.5 |

ANGLE DEPENDENT UNCERTAINTIES (%)

| Source | π⁺p 1 Arm LH₂ | π⁺p LH₂ | π⁺p CH₂ "D" | π⁻p LH₂ | π⁻p CH₂ "D" |
|---|---|---|---|---|---|
| Yield ("including uncertainty from background subtraction") | 1.6 | 1.0 (0.7) | 1.4 (0.8) | 1.4 | 1.7 |
| Solid Angle: MC statistics | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 |
| Solid Angle: R_π2 ± 3mm | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 |
| Solid Angle: π2 Area | 0.3 | 0.3 | 0.3 | 0.3 | 0.3 |
| Solid Angle: hadronic losses | 0.3 | 0.4 | 0.3 | 0.3 | 0.3 |
| √Σ(δ_i)² | 1.8 | 1.3 (1.0) | 1.6 (1.2) | 1.6 | 1.9 |

## 6. The numbers the map asks about

UNI-010 reads a, b, c from the LH₂ two-arm set at 193.15 MeV through three anchors, 74.8°, 110.9°, 161.3°, and holds out the CH₂ set at the same energy. Both are in Table VI. Table VI π⁺p (l.2629 to 2669), copied whole; the π⁻p column (read) is not used by the map and is not copied.

Caption: "Centre--of--mass absolute differential cross sections at 193.15 MeV. As dicussed in Sec. IV, the normalization uncertainties were increased to 2.5% and 2.0% for π⁺p and π⁻p scattering, respectively, to account for the systematic difference between the CH₂ and LH₂ results at this one energy. To mimic the results at other energies, the linear sum uncertainty (Σ) was arbitrarily set to double the 1σ uncertainty."

T_π = 193.15 ± 0.7 MeV; unit mb/sr; uncertainties 1σ, angle-dependent only.

| Setup | θ_cms (°) | dσ/dΩ(π⁺p) | ± |
|---|---|---|---|
| LH₂ Two Arm [ΔN = 2.5% (Σ = 5.0%)] | 74.8 | 10.03 | 0.12 |
| | 91.0 | 7.52 | 0.09 |
| | 110.9 | 9.29 | 0.11 |
| | 129.0 | 14.82 | 0.16 |
| | 145.7 | 20.43 | 0.21 |
| | 161.3 | 25.04 | 0.25 |
| 2 mm CH₂ Two Arm [ΔN = 2.5% (Σ = 5.0%)] | 74.8 | 10.36 | 0.14 |
| | 91.0 | 7.91 | 0.13 |
| | 110.9 | 9.86 | 0.15 |
| | 129.0 | 15.51 | 0.22 |
| | 145.7 | 21.73 | 0.28 |
| | 161.3 | 26.15 | 0.33 |

The marks, number by number:

| Number | Mark | Why, in the source's words |
|---|---|---|
| each dσ/dΩ above, the anchors 10.03, 9.29, 25.04 (LH₂) and 10.36, 9.86, 26.15 (CH₂) included | THROUGH A MODEL | Eq. (2) with the corrections of section 5.2: GEANT effective solid angles, the hadronic-loss program, GEANT f_D, the calculated f_L, f_S by Eqs. (4) and (5), the adopted target-angle offset, the target densities, the background subtraction of Eq. (6), J |
| each ± above | THROUGH A MODEL | "The final "statistical" uncertainties were obtained by summing in quadrature all these separate components" (l.1666 to 1667): Poisson statistics of yields, MC statistics, the estimated hadronic-loss uncertainty, the π2 distance; Table II adds the π2 area |
| ΔN = 2.5% (both sets) | THROUGH A MODEL, and set by the authors at this energy | "the normalization uncertainties for just these four data sets at 193.2 MeV were increased, to 2% for the two π⁻p runs, and 2.5% for the two π⁺p runs, to bring them into agreement at the limit of their 1σ normalization uncertainties" (l.1549 to 1553) |
| Σ = 5.0% | set by the authors | "arbitrarily set to double the 1σ uncertainty" (Table VI caption) |
| T_π = 193.15 ± 0.7 MeV | THROUGH A MODEL | Eq. (1), a "best fit line", then "the full Bethe--Bloch equation"; the text prints the same energy as "193.2±0.7" (l.178) and "193.2 MeV" (l.1533, l.1537, l.1550) |
| θ_cms 74.8, 91.0, 110.9, 129.0, 145.7, 161.3° | THROUGH A MODEL | lab arm angles set with a transit ("set A", 60, 75, 95, 115, 135, 155°), turned into c.m. angles by a step the paper does not write; "The uncertainty in the scatering angle Δθ_cms = ±0.1°" (Table III caption, l.2497 to 2498) |
| LH₂ target angle 53.6°, CH₂ 53.0° | settings | l.657 to 659, l.568 to 570; the LH₂ angle carries the adopted offset "θ₀=0.6±0.4°" |

The other numbers in the map's blocks and the inventory row:
- "107 values in 18 sets at seven energies" (AN-10): the π⁺p columns of Tables III to IX hold 107 printed values and one deleted point (Table VIII, 130.3°: "The π⁺ point at 130.3° has been deleted since the proton counter for this run was found to be seriously misaligned.", l.2727 to 2729), in 18 blocks each with its own ΔN (Q5). This is my tally of the printed tables; the paper prints neither "107" nor "18".
- "10.03 mb/sr at 74.8°, 7.52 at 91.0° (the lowest), 25.04 at 161.3°": printed, Table VI, LH₂; THROUGH A MODEL. 7.52 is the smallest of the six printed LH₂ values at 193.15 MeV.
- "CH2 26.15 against 25.04 mb/sr at 161.3°": printed, Table VI; THROUGH A MODEL.
- "("3.3 to 6.4 %" above LH2)": not printed in the paper; the paper says "consistently larger" (l.1538). Computed here: the CH₂/LH₂ ratios run from 1.032901296111665004985045 to 1.063631913852178169358786 (25 significant digits shown; section 7).
- "point uncertainties 1.0 to 1.6 %": not printed in the paper, which prints absolute uncertainties; it says "statistical uncertainties of ∼1-1.5% for π⁺p" (l.1575) and, in the abstract, "∼1-2% statistical" (l.67). Computed here for Table VI: LH₂ from 0.9984025559105431309904153% (0.25/25.04) to 1.196808510638297872340426% (0.09/7.52); CH₂ from 1.261950286806883365200765% (0.33/26.15) to 1.643489254108723135271808% (0.13/7.91) (25 significant digits shown).
- "normalization uncertainty 2.5 %": printed, Table VI and Sec. IV; set by the authors (above).
- T = 141.15, 154.6, 168.8, 193.15, 218.1, 240.9, 267.3 MeV: printed, the headers of Tables III to IX, with ± 0.6, 0.7, 0.7, 0.7, 0.8, 0.9, 0.9 MeV; THROUGH A MODEL. The text prints "141.15±0.6, 168.8±0.7, 193.2±0.7, 218.1±0.8, 240.9±0.9, and 267.3±0.9 MeV, and for π⁺p, at 154.6±0.6 MeV as well" (l.177 to 179).
- "25.3 to 162.1 deg": printed; the first single-arm angle of Table III and the last angle of Table IX.
- "Pavan's 193 MeV data start at 74.8°" (inventory l.369): correct as printed; no single-arm data were taken at 193.15 MeV ("single-arm results ... were obtained at near--forward angles at 141.15, 168.8, and 218.1 MeV", l.187 to 189). The word "Raw" in that line is not supported by the paper: these values come THROUGH A MODEL.
- c/a = 3.047653115850069760472466749395722403991 (LH₂) and 2.952600301274255515568436530936736968201 (CH₂) with their σ: not in the paper; the map's reduction of the printed values; not recomputed here.

## 7. What is independent of what

**The LH₂ set and the CH₂ set at 193.15 MeV (the map's fix and its held-out test).**

Separate in the two sets:
- the target: the LH₂ cell against the "2 mm CH₂" slab (target "D": 185.8 ± 0.7 mg/cm², H 16.00 ± 0.16 × 10⁻⁶ mb⁻¹, Table I);
- the target density: LH₂ from the measured cell thickness and vapour-bulb temperatures with tables (±0.5%); CH₂ from dimensions, balance and chemical analysis (±1%);
- the target angle and its uncertainty: LH₂ 53.6° with the adopted offset 0.6 ± 0.4° (1.1% in cos θ_tgt); CH₂ 53.0° (0.6%);
- the background runs: helium-filled empty LH₂ cell against the graphite slab;
- the runs themselves: their yields, scaler tallies and f_S; the GEANT runs, made "for every {target, target angle, pion angle, trigger} configuration" (l.899 to 900); the f_L calculation for each target;
- the beam energy setting: "the pion beam energy was fine-tuned for each different target configuration to give the desired energy at the target centre" (l.367 to 369).

Shared by the two sets:
- the beam line, the calibration Eq. (1), and the energy-loss program (Bethe–Bloch, LOSSPROG);
- the spectrometer and its arm angles (set A): the paper describes one TOF spectrometer, and the CH₂ data were taken while the LH₂ cell was filled or emptied (l.719 to 720). So the angle-dependent entries "R_π2±3mm" (0.5%) and "π2 Area" (0.3%) of Table II belong to the same scintillators in both sets at each angle. This is my reading of the description; the paper states no correlation between the two sets;
- the π⁺ fraction: "These results were used for f_π+ at all energies" (l.1079 to 1080);
- the methods and codes: GEANT for ΔΩ_eff and f_D, REVMOC for the target rate and the in-channel muons, the hadronic-loss program, the Jacobian and the c.m. angles;
- the printed energy, 193.15 ± 0.7 MeV, and the printed c.m. angles.

What the paper says about their agreement, with its numbers (Sec. IV, l.1531 to 1553): "In general, the agreement between the solid and liquid target results is good, within the ascribed normalization uncertainties, except at 193.2 MeV, where the solid target results were consistently larger than the liquid target results for both π⁺p and π⁻p. Neither the beam normalization constants (f^π, f_S, etc.), the foreground and background yields, the effective solid angles, nor the beam energy in these sets appear out of line with respect to the adjacent energies, so the source of the discrepancy is unclear. Possible reasons include erroneous settings of the CH₂ target angles (which were readjusted for each energy) and/or the momentum selecting slits, which if mistakenly adjusted off centre, could cause the central beam energy to shift. Neither of these would have caused any change in our diagnostics or our data and thus would have escaped detection. Since at every other energy the agreement among the various experimental configurations is good, the normalization uncertainties for just these four data sets at 193.2 MeV were increased, to 2% for the two π⁻p runs, and 2.5% for the two π⁺p runs, to bring them into agreement at the limit of their 1σ normalization uncertainties."

So the agreement "within their bands" on file (OBS:116, AN-10) is, at 193.15 MeV, the result of the authors' raising both ΔN to 2.5% for that purpose. The ΔN of these two sets before the raise is not printed; Table II gives 1.3% for both two-arm π⁺p columns at 168.8 MeV, and "The uncertainties at other energies are similar".

Computed here from Table VI (exact rational arithmetic, 25 significant digits shown; the last column is the CH₂ minus LH₂ difference divided by the two printed point uncertainties in quadrature, 4 significant digits shown):

| θ_cms | CH₂/LH₂ | (CH₂ − LH₂)/√(δ_L² + δ_C²) |
|---|---|---|
| 74.8 | 10.36/10.03 = 1.032901296111665004985045 | 1.790 |
| 91.0 | 7.91/7.52 = 1.051861702127659574468085 | 2.467 |
| 110.9 | 9.86/9.29 = 1.061356297093649085037675 | 3.064 |
| 129.0 | 15.51/14.82 = 1.046558704453441295546559 | 2.536 |
| 145.7 | 21.73/20.43 = 1.063631913852178169358786 | 3.714 |
| 161.3 | 26.15/25.04 = 1.044329073482428115015974 | 2.681 |

A factor common to every angle of one set would make the six ratios equal; they run from 1.0329... to 1.0636.... At the map's three anchors the ratios are 1.032901296111665004985045 (74.8°), 1.061356297093649085037675 (110.9°) and 1.044329073482428115015974 (161.3°). For comparison, at the other energies with both targets at the same angles (computed the same way): 141.15 MeV, ratios 0.9893455098934550989345510 to 1.026225279449699054170249, largest |difference/uncertainty| 1.683; 168.8 MeV, 0.9941118743866535819430815 to 1.030127462340672074159907, largest 1.815; 218.1 MeV (3.2 mm CH₂, set B angles), 0.9744779582366589327146172 to 1.015634218289085545722714, largest 1.292.

**"The common normalization cancels in the ratio" (map, UNI-010 item 4).** The paper calls the Table II factors "Normalization (i.e. scattering angle independent)". The beam-energy uncertainty is not among them and its effect varies with angle: at 168.8 MeV "the π⁺ +1σ error band due to the energy uncertainty changes sign near 100° then stays near zero" (Fig. 19 caption, l.2363 to 2365); "at 218.1 MeV and higher energies, the +1σ error band due to the energy uncertainty has changed sign with respect to Fig. 18" (Fig. 20 caption, l.2377 to 2379). Its size at each angle at 193.15 MeV is shown only as a band in Fig. 20 (not viewed) and is not printed; it is in neither the point uncertainties nor ΔN ("Common uncertainties such as those associated with beam energy and normalization are not included in the errors associated with each data point, but are listed separately.", l.1564 to 1566).

**Within one set.** The six values of one set share one ΔN, one T_π, one target and one target angle; the three anchors of UNI-010 and the other three points of the LH₂ set come from the same runs.

**Across sets.** All 18 π⁺p sets share Eq. (1), the spectrometer, the codes and the π⁺ fraction method. The LH₂ target-angle offset applied to all LH₂ data was set in part from the overlap of the single-arm and two-arm data ("Additional evidence for a systematic angle offset was provided by the single--arm results, which overlap better with the two--arm results at their respective energies if an offset of about 0.5-0.7° is assumed.", l.697 to 700; "the test data (along with the overlapping π⁺p single--arm and two--arm data) was essential to help determine the magnitude of the systematic angle offset", l.1511 to 1514). So the single-arm/two-arm agreement at 141.15, 168.8 and 218.1 MeV is not an independent test of that offset. Set B was taken "in the middle of the experimental running period, and necessitated removing and repositioning the TOF Spectrometer pion arms" (l.1523 to 1526).

## 8. What the source does not say

For UNI-010 and its test:
- No raw reading per point: no yields Y^fg and Y^bg, no B, no f_S per run, no ΔΩ_eff per arm. The paper sends the reader to the thesis: "M.M. Pavan, Ph.D. Thesis, University of British Columbia, 1995 (unpublished). Note that the results from this work supersedes those from the thesis. Copies available upon request from the corresponding author." (l.1974 to 1977)
- No total uncertainty per point, no uncertainty combining the beam energy with the rest, and no covariance between the points of one set or between the LH₂ and CH₂ sets.
- The beam-energy effect at each angle at 193.15 MeV: a band in Fig. 20 only.
- The size of each correction for the 193.15 MeV runs (ΔΩ_eff, f_D, f_L, f_S): only ranges, and the 168.8 MeV budget of Table II.
- The ΔN of the two 193.15 MeV sets before the authors raised them.
- The cause of the CH₂/LH₂ difference at 193.15 MeV ("unclear", l.1543), and which of the two sets is nearer the true value.
- The c.m. angle step and J; the Bethe–Bloch formula and its inputs; the pion–nucleus cross sections used for the hadronic losses ("estimates", l.1196 to 1199).
- The category of the map's question, "the apparatus's own calibration, of CONST P8's kind" (CONST l.199: "The calibration of an apparatus (how its force or torque is read)"): the paper uses no such category. Section 5.2 gives the kind of each correction in the paper's own words.
- The journal version (Phys. Rev. C 64, 064611): not on arXiv; arXiv v1 is the version "Submitted to Physical Review C".

Inconsistencies inside the source, as printed:
- 193.15 MeV (Table VI header and caption) against 193.2 MeV (l.178, l.1533, l.1537, l.1550, Fig. 20 caption).
- 154.6 ± 0.7 MeV (Table IV) against "154.6±0.6" (l.179).
- CH₂ density uncertainty "(1%)" (l.951) and "±1%" (l.1622) against "the quoted 1.4% relative density uncertainty" (Fig. 11 caption, l.2227 to 2228); Fig. 11 caption names targets "A", "B", "D", the text "A", "D", "E", "D"+"E" (l.955 to 956, l.2225 to 2226).
- CH₂ target angle "±0.25° corresponding to δcos θ_tgt= 0.6%" (l.1592 to 1593) against "the ±0.2° target angle error (0.5%)" (Fig. 11 caption, l.2223 to 2224).
- f_L uncertainty "about 10% ... with an additional 10% ..., implying a loss correction for the above case of ∼2±0.3%" (l.1196 to 1200) against "15% of the calculated loss" (l.1613 to 1614).
- LH₂ angle-test target angles "45°, 53° ("normal"), and 60°", with set B "at 50°" (l.665 to 667), against "45.6°, 50.6°, 53.6°, and 60.6°" (Fig. 7 caption, l.2148 to 2149).
- π⁺ fraction energies "141.1 MeV" and "267.2 MeV" (l.1601 to 1602) against 141.15 and 267.3 MeV in the tables.
- None of these touches a digit of Tables III to IX.

## 9. Answers to the questions in the task

**Q1. What did the instruments register, and which printed numbers are those readings?** Scintillators registered beam particles (S1, S2A, S2B, VETO, TCAP timing), scattered π⁺ in six two-scintillator pion arms (π1, π2) at lab angles 55 to 155° (two-arm, with the recoil proton in six P1 scintillators) or 20 to 70° (single arm), on an LH₂ cell (15.04 ± 0.06 mm, 106.2 ± 0.5 mg/cm²) or CH₂ slabs (Table I), at T_π = 141.15 to 267.3 MeV; scalers tallied BEAM, EVENTs, LAMs, and TDCs and ADCs registered the TOF spectra (Secs. II A to II D, Eqs. 2 and 3). None of these per-point readings (yields, scaler tallies, spectra) is printed as a number; the printed readings are apparatus dimensions, pressures, rates, live time, the π⁺ fraction and the target checks listed in section 4. Every number of Tables III to IX, the c.m. angles and the beam energies included, comes through the steps of section 5.

**Q2. By which steps are the cross sections of Tables III to IX obtained, and of what kind is each correction?** By Eq. (2), dσ/dΩ = Y·cos θ_tgt·J/(N_π·ΔΩ_eff·N_prot·ε), with Y background-subtracted by Eq. (6), N_π = B·f_LT·f_π·f_D·f_L·f_S by Eq. (3), f_S by Eqs. (4) and (5), and T_π from Eq. (1) and "the full Bethe--Bloch equation" (Sec. II A 1, Sec. III). Measured in this experiment: B, f_LT, f_π (fits to measured TCAP spectra), the momentum calibration, the target thicknesses and densities (with vapour-pressure and molar-volume tables for LH₂), the backgrounds, the rates in f_S; calculated or simulated: the energy loss (Bethe–Bloch), ΔΩ_eff (GEANT, 2 to 9% effects, with hadronic losses up to 7% from a separate program), f_D (GEANT, 0.961 to 0.973), f_L (calculated, up to ≈2.0%), the target rate in f_S (REVMOC, 97 ± 0.3% of the VETO rate), the in-channel muons (REVMOC, 0.2 ± 0.1%), the target-angle offset (a "compromise" of measured tests, 0.6 ± 0.4°). Each size and uncertainty is in the table of section 5.2.

**Q3. Which printed numbers can be called registered by an instrument, and which came through a model?** Column by column in Tables III to IX: dσ/dΩ, THROUGH A MODEL (Eq. 2 with GEANT, the hadronic-loss program, Bethe–Bloch through T_π, REVMOC, tables, the adopted offset); the point ±, THROUGH A MODEL (Poisson statistics plus estimated components, Sec. IV A 2); ΔN, THROUGH A MODEL, and at 193.15 MeV set by the authors; Σ, a linear sum, at 193.15 MeV "arbitrarily set"; θ_cms, THROUGH A MODEL; T_π, THROUGH A MODEL. No column is a registered reading. Of the two labels on disk: sources.md's own definition of "RAW-MEASURED" (l.9: "instrumental corrections only ... No calculated Coulomb or electromagnetic term was removed, and nothing was fitted") matches the paper in that no radiative or Coulomb correction was applied (l.1682 to 1683; section 5.2 rows 18 and 19), but not in "nothing was fitted" (Eq. 1 is a "best fit line"; f_π comes from "Gaussian fits"; the target offset from fits and "compromise values"); OBS:115's "Bethe–Bloch energy loss and GEANT acceptance" names two of the corrections and leaves out the hadronic-loss program, REVMOC, the multiple-pion formulas, the vapour-pressure and molar-volume tables, the adopted target-angle offset and the background subtraction; and its Bethe–Bloch enters the printed energy T_π, not the cross-section value directly.

**Q4. Are the LH₂ and CH₂ sets independent readings, and what does the paper say about their agreement?** They are separate runs on different targets, with separately measured target densities, target angles, backgrounds and normalizations (ΔN printed per set), but they share the beam line and its calibration, the energy-loss program, one spectrometer at the same arm angles (so the π2 distance and area entries), the π⁺ fraction, and every code (section 7). At 193.15 MeV the paper says the CH₂ results "were consistently larger than the liquid target results", "the source of the discrepancy is unclear", and both ΔN were raised to 2.5% "to bring them into agreement at the limit of their 1σ normalization uncertainties" (Sec. IV, l.1535 to 1553); so the agreement within the bands at this energy holds by the authors' choice, and the printed CH₂/LH₂ ratios vary with angle from 1.0329... to 1.0636... (computed here). The CH₂ set can be held out as a second target with the same apparatus; it is not a set whose agreement with the LH₂ set was found apart from the authors' choice of ΔN.

**Q5. The normalization uncertainty of each set, and the total uncertainty of each point.** Printed per set (ΔN, with Σ the linear sum), π⁺p:

| Table, T_π (MeV) | Set (target, detection, c.m. angles) | ΔN | Σ |
|---|---|---|---|
| III, 141.15 ± 0.6 | LH₂ single arm, 25.3 to 83.8° | 1.1% | 2.3% |
| III | LH₂ two arm, 67.3 to 152.7° | 1.3% | 2.7% |
| III | LH₂ two arm, 72.9 to 160.7° | 1.3% | 2.6% |
| III | 2 mm CH₂ two arm, 72.9 to 160.7° | 1.3% | 2.6% |
| IV, 154.6 ± 0.7 | LH₂ two arm, 73.4 to 160.8° | 1.4% | 2.9% |
| V, 168.8 ± 0.7 | LH₂ single arm, 25.8 to 84.9° | 1.1% | 2.5% |
| V | LH₂ two arm, 68.3 to 153.2° | 1.3% | 2.7% |
| V | LH₂ two arm, 73.9 to 161.0° | 1.1% | 2.3% |
| V | 2 mm CH₂ two arm, 73.9 to 161.0° | 1.3% | 2.6% |
| VI, 193.15 ± 0.7 | LH₂ two arm, 74.8 to 161.3° | 2.5% | 5.0% |
| VI | 2 mm CH₂ two arm, 74.8 to 161.3° | 2.5% | 5.0% |
| VII, 218.1 ± 0.8 | LH₂ single arm, 26.5 to 86.4° | 1.2% | 2.6% |
| VII | LH₂ two arm, 75.6 to 161.5° | 1.3% | 2.6% |
| VII | LH₂ two arm, 69.9 to 154.0° | 1.3% | 2.8% |
| VII | 3.2 mm CH₂ two arm, 69.9 to 154.0° | 1.5% | 3.1% |
| VIII, 240.9 ± 0.9 | LH₂ two arm, 76.3 to 161.8° (130.3° deleted) | 1.3% | 2.8% |
| IX, 267.3 ± 0.9 | LH₂ two arm, 77.2 to 162.1° | 1.3% | 2.7% |
| IX | LH₂ two arm, 71.4 to 154.7° | 1.3% | 2.8% |

No total uncertainty per point is printed: the printed ± is the angle-dependent part only, and "Common uncertainties such as those associated with beam energy and normalization are not included in the errors associated with each data point, but are listed separately" (l.1564 to 1566); the beam-energy part is printed only as "less than about 1.7%" (l.371 to 373) and drawn as bands in Figs. 18 to 21.

**Q6. Is every digit of the tables on disk the same as in the arXiv source?** Yes, for every π⁺p entry, not a sample: all 108 rows of the CSV (107 values and the deleted point) against Tables III to IX of `Paper.tex`, 972 entries (T_π, its ±, target, θ_cms, dσ/dΩ, its ±, ΔN, Σ, table number), 0 differences; and the 108 value-and-uncertainty pairs against the PDF's text layer in reading order, 0 differences (`scripts_pavan_2001\pavan_compare.py`). The CSV's labels "Single Arm"/"Two Arm" agree with the tables; its column `arm_set_identified_by_this_agent` is not in the tables (the transcriber's, as its name says); "3.2 mm CH2" at 218.1 MeV is as Table VII prints it, and Fig. 4's caption also says "218 MeV π⁺p on a 3.2 mm CH₂ target" (l.2103 to 2104).

## 10. Not read

- The 26 figures as images: their content is known here only through captions and text (Figs. 18 to 21 hold the beam-energy bands; Figs. 7, 8, 10, 11, 17, 22 the systematic tests).
- The journal version, Phys. Rev. C 64, 064611 (paywalled; not tried). Whether its tables differ from arXiv v1 is not checked here.
- HEPData entry ins554203: refused (section 2); the transcriber's cross-check against it not redone.
- The works the paper sends the reader to for details: Pavan's thesis (UBC 1995), Brack's thesis (Colorado 1989), LOSSPROG, GEANT 3.21, REVMOC, Tapper's tables (1965), Brack et al. PRC 38, 2427 (1988).
- The π⁻p columns: read, not copied.
- The map's c/a reduction (AC2 C9, `delta-spin\README.md`): not read and not recomputed; outside this reading.
- The Discussion's comparisons with partial-wave analyses (KH80, SM95) and other data (Sec. V): read; they do not change any printed value and are not reported here.
