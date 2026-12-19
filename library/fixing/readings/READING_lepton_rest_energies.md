# Reading: the measurements behind the rest energies of the electron, the muon and the tau

18 December 2026. A reader (Claude) for the lead (Claude), under `fixing\BRIEF_source_reading.md`. For the fixing map's block INT-018 and the observation rows OBS-069 / O-069, O-070, O-047 to O-049.

Two papers read at full text (their arXiv TeX sources): Belle II 2023 (section 2) and BESIII 2014 (section 3). For the electron and the muon, what the Group's database shows (section 4); no source of theirs read.

---

## 0. The three lists from the Group's 2026 database (copied whole)

Made by `python -I -B -X utf8 "...\engine_no_textbook\tools\pdg_sources.py" node <node>` on `pdgall-2026.0.sqlite` (the database's `pdginfo`: edition "2026", data_release_timestamp "2026-05-30 13:41:24 PDT", citation "F. Takahashi et al. (Particle Data Group), Int. J. Mod. Phys. A 41, 2630011 (2026)"). The nodes are those of the census `census-ed5\census.csv`, column `rest_energy_node`: e- CEN-0009 S003M; mu- CEN-0011 S004M; tau- CEN-0013 S035M. The tool's words "not read here" are its own; two of the tau rows are read in this file (marked after the list).

```
S003M  e MASS
  the Group's 2026 value: 0.51099895069+-0.00000000016 MeV   [OUR AVERAGE: from weighted average of selected data]
  measurements: 11; used in the Group's average: 1; used in its fit: 1
    [average] 0.51099895069 +-0.00000000016 MeV | RMP 97 025002 (2025) | doi 10.1103/RevModPhys.97.025002 | not read here
    [not used] 0.51099895000 +-0.00000000015 MeV | RMP 93 025010 (2021) | doi 10.1103/RevModPhys.93.025010 | not read here
    [not used] 0.5109989461 +-0.0000000031 MeV | RMP 88 035009 (2016) | doi 10.1103/RevModPhys.88.035009 | not read here
    [not used] 0.510998928 +-0.000000011 MeV | RMP 84 1527 (2012) | doi 10.1103/RevModPhys.84.1527 | not read here
    [not used] 0.510998910 +-0.000000013 MeV | RMP 80 633 (2008) | doi 10.1103/RevModPhys.80.633 | not read here
    [not used] 0.510998918 +-0.000000044 MeV | RMP 77 1 (2005) | doi 10.1103/RevModPhys.77.1 | not read here
    [not used] 0.510998901 +-0.000000020 MeV | PRL 88 011603 (2002) | doi 10.1103/PhysRevLett.88.011603 | not read here
    [not used] 0.510998902 +-0.000000021 MeV | JPCRD 28 1713 (1999) | doi 10.1063/1.556049 | not read here
    [not used] 0.510998903 +-0.000000020 MeV | PRL 75 3598 (1995) | doi 10.1103/PhysRevLett.75.3598 | not read here
    [not used] 0.510998895 +-0.000000024 MeV | RMP 59 1121 (1987) | doi 10.1103/RevModPhys.59.1121 | not read here
    [not used] 0.5110034 +-0.0000014 MeV | JPCRD 2 664 (1973) | doi 10.1063/1.3253130 | not read here

S004M  mu MASS
  the Group's 2026 value: 105.6583755+-0.0000023 MeV   [OUR AVERAGE: from weighted average of selected data]
  measurements: 11; used in the Group's average: 1; used in its fit: 1
    [average] 105.6583755 +-0.0000023 MeV | RMP 97 025002 (2025) | doi 10.1103/RevModPhys.97.025002 | not read here
    [not used] 105.6583755 +-0.0000023 MeV | RMP 93 025010 (2021) | doi 10.1103/RevModPhys.93.025010 | not read here
    [not used] 105.6583745 +-0.0000024 MeV | RMP 88 035009 (2016) | doi 10.1103/RevModPhys.88.035009 | not read here
    [not used] 105.6583715 +-0.0000035 MeV | RMP 84 1527 (2012) | doi 10.1103/RevModPhys.84.1527 | not read here
    [not used] 105.6583668 +-0.0000038 MeV | RMP 80 633 (2008) | doi 10.1103/RevModPhys.80.633 | not read here
    [not used] 105.6583692 +-0.0000094 MeV | RMP 77 1 (2005) | doi 10.1103/RevModPhys.77.1 | not read here
    [not used] 105.6583568 +-0.0000052 MeV | JPCRD 28 1713 (1999) | doi 10.1063/1.556049 | not read here
    [not used] 105.658353 +-0.000016 MeV | RMP 59 1121 (1987) | doi 10.1103/RevModPhys.59.1121 | not read here
    [not used] 105.658386 +-0.000044 MeV | PRL 49 993 (1982) | doi 10.1103/PhysRevLett.49.993 | not read here
    [not used] 105.65836 +-0.00026 MeV | PR D5 2145 (1972) | doi 10.1103/PhysRevD.5.2145 | not read here
    [not used] 105.65865 +-0.00044 MeV | PRL 27 474 (1971) | doi 10.1103/PhysRevLett.27.474 | not read here

S035M  tau MASS
  the Group's 2026 value: 1776.93+-0.09 MeV   [OUR AVERAGE: from weighted average of selected data]
  measurements: 13; used in the Group's average: 10; used in its fit: 10
    [average] 1777.09 +-0.08 +-0.11 MeV | PR D108 032006 (2023) | doi 10.1103/PhysRevD.108.032006 | not read here
    [average] 1776.69 +0.17-0.19 +-0.15 MeV | PPN 54 185 (2023) | doi 10.1134/S1063779623010033 | not read here
    [average] 1776.91 +-0.12 +0.10-0.13 MeV | PR D90 012001 (2014) | doi 10.1103/PhysRevD.90.012001 | not read here
    [average] 1776.68 +-0.12 +-0.41 MeV | PR D80 092005 (2009) | doi 10.1103/PhysRevD.80.092005 | not read here
    [average] 1776.61 +-0.13 +-0.35 MeV | PRL 99 011801 (2007) | doi 10.1103/PhysRevLett.99.011801 | not read here
    [average] 1775.1 +-1.6 +-1.0 MeV | PL B492 23 (2000) | doi 10.1016/S0370-2693(00)01022-4 | not read here
    [average] 1778.2 +-0.8 +-1.2 MeV | PR D55 2559 (1997) | doi 10.1103/PhysRevD.55.2559 | not read here
    [average] 1776.96 +0.18-0.21 +0.25-0.17 MeV | PR D53 20 (1996) | doi 10.1103/PhysRevD.53.20 | not read here
    [average] 1776.3 +-2.4 +-1.4 MeV | PL B292 221 (1992) | doi 10.1016/0370-2693(92)90634-G | not read here
    [average] 1783 +3-4 MeV | PRL 41 13 (1978) | doi 10.1103/PhysRevLett.41.13 | not read here
    [not used] 1776.81 +0.25-0.23 +-0.15 MeV | JETPL 85 347 (2007) | doi 10.1134/S0021364007080012 | not read here
    [not used] 1777.8 +-0.7 +-1.7 MeV | PR D47 3671 (1993) | doi 10.1103/PhysRevD.47.R3671 | not read here
    [not used] 1776.9 +0.4-0.5 +-0.2 MeV | PRL 69 3021 (1992) | doi 10.1103/PhysRevLett.69.3021 | not read here
```

Read in this file: PR D108 032006 (2023) = Belle II, ADACHI 2023C, as arXiv:2305.19116v1 (section 2); PR D90 012001 (2014) = BESIII, ABLIKIM 2014D, as arXiv:1405.1076v2 (section 3).

### 0.1 What the database adds to the lists (queried read-only from the same file)

The document names, techniques and comments of each row, and the Group's notes, quoted as the database holds them:

- **S003M (e).** Used row: "MOHR 2025", technique "RVUE", comment "2022 CODATA value", title "CODATA Recommended Values of the Fundamental Physical Constants: 2022". Every other row is an earlier CODATA value (TIESINGA 2021, MOHR 2016, 2012, 2008, 2005, 1999, COHEN 1987, 1973; technique "RVUE") or a Penning-trap result (BEIER 2002, FARNHAM 1995; technique "CNTR", comment "Penning trap"). The Group's note on the node: "The mass is known more precisely in u (atomic mass units) than in MeV. The conversion is: 1 u =  931.494 103 72(29) MeV/c**2 (2022 CODATA value, MOHR 2025). The conversion error  dominates the uncertainty of the masses given below." Footnotes: "Converted to MeV using the 1998 CODATA value of the conversion constant, 931.494013+-0.000037 MeV/u." (on BEIER 2002, FARNHAM 1995, COHEN 1987); "BEIER 2002 compares Larmor frequency of the electron bound in a C12**5+ ion with the cyclotron frequency of a single trapped C12**5+ ion."; "FARNHAM 1995 compares cyclotron frequency of trapped electrons with that of a single trapped C12**6+ ion."
- **S004M (μ).** Used row: "MOHR 2025", "RVUE", "2022 CODATA value". Other rows: earlier CODATA values and three single experiments, MARIAM 1982 ("Higher Precision Measurement of the hfs Interval of Muonium and of the Muon Magnetic Moment", charge "+"), CROWE 1972 ("Precision Measurement of the Magnetic Moment of the Muon"), CRANE 1971 ("Observation of a Quadratic Term in the hfs Pressure Shift for Muonium and a New Precise Value for Muonium Deltanu"), technique "CNTR". The Group's note: "The mass is known more precisely in u (atomic mass units) than in MeV. The conversion is: 1 u =  931.494 103 72(29) MeV/c**2 (2022 CODATA value, MOHR 2025). The conversion error  contributes significantly to the uncertainty of the masses given below." Footnotes: "MARIAM 1982 give mass(mu)/mass(e) = 206.768259(62)."; "CROWE 1972 give mass(mu)/mass(e) = 206.7682(5)."; "CRANE 1971 give mass(mu)/mass(e) = 206.76878(85)."
- **The same values in u** (nodes S003AMU, S004AMU, 2026, type AC): e "(5.48579909044+-0.00000000010)E-4" u, used row MOHR 2025 "(548.5799090441+-0.0000000097) E-6" u; μ "0.1134289257+-0.0000000025" u, used row MOHR 2025 "0.1134289257 +-0.0000000025" u. The Group's notes: S003AMU, "The primary determination of an electron's mass comes from measuring the ratio of the mass to that of a nucleus, so that the result is obtained in  u (atomic mass units). The conversion factor to MeV is more uncertain than the mass of the electron in u; indeed, the recent improvements in the mass determination are not evident when the result is given in MeV. In this datablock we give the result in u, and in the following datablock in MeV." S004AMU, "The muon's mass is obtained from the muon-electron mass ratio as determined from the measurement of Zeeman transition frequencies in muonium (mu+ e- atom). Since the electron's mass is most accurately known in u, the muon's mass is also most accurately known in u. The conversion factor to MeV has approximately the same relative uncertainty as the mass of the muon in u. In this datablock we give the result in u, and in the following datablock in MeV."
- **S035M (τ).** The 2026 data row: value_type "AC", value 1776.93246513409, error_positive 0.08491495391323055, error_negative 0.08758019173411406, scale_factor 1.0, printed "1776.93+-0.09" MeV. The same row stands in the 2024 and 2025 editions; 2020 to 2023 print "1776.86+-0.12". Document names, techniques and comments of the used rows: ADACHI 2023C, "BEL2", "175M", "190 fb**-1, e+ e- Ecm = 10.6 GeV"; ANASHIN 2023A, "KEDR", "(6.7+ 8.5) pb**-1, e+ e- Ecm= 3.54 -- 3.78 GeV"; ABLIKIM 2014D, "BES3", "1171", "23.3 pb**-1, e+ e- Ecm= 3.54 -- 3.60 GeV"; AUBERT 2009AK, "BABR", "682k", "423 fb**-1, e+ e- Ecm=10.6 GeV"; BELOUS 2007, "BELL", "414 fb**-1 e+ e- Ecm=10.6 GeV"; ABBIENDI 2000A, "OPAL", "13.3k", "1990 -- 1995 LEP runs"; ANASTASSOV 1997, "CLEO", "e+ e- Ecm= 10.6 GeV"; BAI 1996, "BES", "65", "e+ e- Ecm= 3.54 -- 3.57 GeV"; ALBRECHT 1992M, "ARG", "11k", "e+ e- Ecm= 9.4 -- 10.6 GeV"; BACINO 1978B, "DLCO", "692", "e+ e- Ecm= 3.1-7.4 GeV". Not used: ANASHIN 2007 (KEDR), BALEST 1993 ("Repl. by ANASTASSOV 1997"), BAI 1992 ("Repl. by BAI 1996"). Footnotes, quoted: "ADACHI 2023C, AUBERT 2009AK and BELOUS 2007 fit tau pseudomass spectrum in tau --> pi pi+ pi- nu_tau decays. Result assumes mass(nu_{{tau}}) = 0."; "Previously also reported LEVICHEV 2014. Superseedes ANASHIN 2007."; "ABLIKIM 2014D fit CS(e+ e- --> tau+ tau-) at different energies near threshold."; "ABBIENDI 2000A fit tau pseudomass spectrum in tau --> pi+- <=2pi0 nu_tau and tau --> pi+- pi+ pi- <=1pi0 nu_tau decays. Result assumes mass(nu_{{tau}})=0."; "BAI 1996 fit sigma(e+ e- --> tau+ tau-) at different energies near threshold."; "ALBRECHT 1992M fit tau pseudomass spectrum in tau- --> 2pi- pi+ nu_tau decays. Result assumes mass(nu_{{tau}})=0."; "BACINO 1978B value comes from e+- X-+ threshold. Published mass 1782 MeV increased by 1 MeV using the high precision psi(2S) mass measurement of ZHOLENTZ 1980 to eliminate the absolute SPEAR energy calibration uncertainty."
- **The codes.** The database's own table `pdgdoc` gives "AC" = "OUR AVERAGE", "from weighted average of selected data". It gives no meaning for the column `place` (the used rows carry "U", the others "N") and none for the technique codes. How the Group treats the asymmetric uncertainties in its τ average is not in the database.

### 0.2 How the Group formed each value

- **e and μ:** type "AC", one row used, and that row is the 2022 CODATA value (MOHR 2025, technique "RVUE"). The Group's 2026 value is that value at every digit. Every value of the single experiments in the lists is marked "not used". The values therefore come THROUGH A MODEL: the CODATA 2022 evaluation, plus the conversion from u to MeV that the Group's note names. That source is not read here.
- **τ:** type "AC", an average of the 10 used rows, scale factor 1.0. Which rows the average leans on most, as the reader's own estimate (1/σ², with σ the mean of the database's total + and − uncertainties; not the Group's procedure, which the database does not give): Belle II 2023 σ = 0.136015, share 0.4037; BESIII 2014 σ = 0.166562, share 0.2692; KEDR 2023 σ = 0.234395, share 0.1359; BES 1996 0.0893; Belle 2007 0.0536; BaBar 2009 0.0409; the other four together 0.0073. The two papers read are therefore Belle II 2023 and BESIII 2014.

---

## 2. Belle II 2023 (ADACHI 2023C)

**The source.** Belle II Collaboration (I. Adachi et al.), "Measurement of the τ-lepton mass with the Belle II experiment". arXiv:2305.19116 [hep-ex], v1, submitted 30 May 2023; the arXiv page names "Belle II Preprint 2023-008, KEK Preprint 2023-6". The Group lists it as PR D108 032006 (2023), DOI 10.1103/PhysRevD.108.032006, INSPIRE 2663717. The published version was not read, so any difference between v1 and the journal text was not checked.

**How read.** Fetched 2026-12-19 04:00:54 to 04:00:55 UTC (18 December 2026, 20:00 local), plain public fetch, generic client name, into `source_lepton_rest_energies_untrusted\belle2_2023\`:
- `arXiv_2305.19116_eprint.bin` (from https://arxiv.org/e-print/2305.19116; gzip tar), sha256 4da6d46ea13f98d981be09859814d6380447b4b296c241343cb2dc2f1f2094ef; unpacked to `eprint_extracted\`, whose `paper.tex` has sha256 6270444e4d692d01a659f4ddeb53c97c7ff1967840ed58ecd386ccd48ade17c7
- `arXiv_2305.19116.pdf` (https://arxiv.org/pdf/2305.19116, 5 pages), sha256 8fbbca7ca1ed92454e34964d2dc714f24ca83d40b1a80fe4e45a5ea120d4c0b4; its text layer is `arXiv_2305.19116_pdftotext.txt`, sha256 6698ebeaa45cb89ccbea6861d1dba0b418cc8314ddee0785f94b6d4127f9e533
- `arXiv_2305.19116_abs.html` (https://arxiv.org/abs/2305.19116), sha256 f1fc6693a4e510138698ff96dc863cf4f678dc00d7bc4bf5395c52fecb0886d3

Read: `paper.tex` in full, from the abstract (l.1249) to the end (l.1770), and the macros that hold the numbers (l.19 to 50). The author list (l.640 to 1247) was not read. The numbers in the text are TeX macros, and their values are read from l.19 to 50. The printed result was checked against the PDF's text layer (lines 70, 332, 370, 374, 532 of the .txt), which matches. Figures are image files, so the plotted spectra cannot be read here; only their captions are.

**What was done.** "a sample of about 175 million e+e− → τ+τ− events collected with the Belle II detector at the SuperKEKB e+e− collider at a center-of-mass energy of 10.579 GeV. This sample corresponds to an integrated luminosity of 190 fb⁻¹." (abstract). Data "collected between March 2019 and July 2021" (l.1290). Events are split in two halves by the thrust axis: a "signal" half with three charged particles taken as τ⁻→π⁻π⁺π⁻ν_τ, and a "tag" half with "only one charged particle and up to one neutral pion" (l.1346). The selection requires exactly four charged particles with zero total charge, no particle identification, and the cuts of l.1349 to 1364. The pseudomass is computed from the three-pion system and √s (Eq. 2, below). It is fitted near its edge with an empirical function, and the edge parameter is corrected for a bias found in simulation.

**What an instrument registered** (the detector's readings, as the source reports them):
- The number of selected events: "we observe 583192 events in the experimental data in the M_min range [1.70, 1.85] GeV/c²" (l.1366; macro \NData = 583192). "The signal-reconstruction efficiency in this region is 2.3%, and the purity of the sample is 90%." (l.1366); "around 56% are lepton tagged" (l.1367); backgrounds "e+e− → q q̄ … (6.4%)", "τ+τ− with decays other than τ⁻→π⁻π⁺π⁻ν_τ … (2.0%)" (l.1368). (The source does not say how the efficiency and purity are obtained; Fig. 1's caption names "simulated background contributions".)
- The M_min spectrum itself: Fig. 1 and Fig. 3. It is not printed as numbers and cannot be read here.
- Trigger efficiency in data, "approximately 92%" (l.1356).
- The B-meson energy E*_B from fully reconstructed B decays, from which √s is obtained (l.1373). Its values are shown only in Fig. 2. In words: "During the 2019 and early 2020 data-taking periods, the √s value is around 2 MeV above the nominal value … It then drifts to lower values where it stabilizes at around 6 MeV below the nominal value" (l.1393 and 1394); "In the experimental data the B-meson energy spread has an average value of 5.4 MeV" (l.1504).
- Momentum scale factors "range from 0.99660 to 1.00077 depending on the charge and cos θ", from the D⁰ → K⁻π⁺ mass peak in data "comparing them to the known value" [the Group's 2022 D⁰ mass] (l.1350).

**What came through a model:**
- *The kinematics.* "Assuming zero mass for the neutrino, the τ mass is given by m_τ = √(M_3π² + 2(E*_τ − E*_3π)(E*_3π − p*_3π cos α*))" (Eq. 1, l.1291 to 1294). The pseudomass sets α* = 0: "M_min = √(M²_3π + 2(√s/2 − E*_3π)(E*_3π − p*_3π)) ≤ m_τ" (Eq. 2, l.1303). "E*_τ is half of the e+e− center-of-mass energy √s/2 up to corrections from initial state radiation (ISR) … and final state radiation (FSR)" (l.1300). "In the absence of ISR and FSR, and assuming a perfect measurement of the four-momentum of the three-pion system, the M_min distribution extends up to m_τ, where it has a sharp edge." (l.1306).
- *The fitted function* (Eq. 3, l.1408 to 1412): F(M_min) = 1 − P₃·arctan((M_min − P₁)/P₂) + P₄(M_min − P₁) + P₅(M_min − P₁)². The source calls it empirical: "The M_min distribution around the edge can be empirically described as a Heaviside step function multiplied by second-order polynomials, and convoluted with a double-Gaussian resolution function … We approximate this function with the following expression" (l.1406). It is an unbinned maximum-likelihood fit in [1.70, 1.85] GeV/c² (l.1414). "The parameter P₁ determines the edge position and therefore is an estimator of the τ mass." (l.1415).
- *The bias from simulation.* "Fits to simulated events in which the generated value of the τ mass is varied in the range [1772, 1782] MeV/c², show that on average P₁ overestimates the τ mass with a constant offset of 0.40 ± 0.03 MeV/c². This bias results from the empirical parametrization of the M_min distribution." (l.1416 and 1417). The simulation is KKMC for τ pairs, TAUOLA for the τ decays, PHOTOS for FSR, and GEANT4 for the detector (l.1333 to 1339).
- *The fitted edge and the corrected result:* "The observed value P₁ = 1777.49 ± 0.08 MeV/c² is then corrected for the estimator bias to obtain the measured τ mass, m_τ = 1777.09 ± 0.08 MeV/c²" (l.1421 to 1424). 1777.49 − 0.40 = 1777.09.
- *√s from the B mesons* (l.1375 to 1392): E*_B = √(m_B² + (p*_B)²) ≈ m_B + (p*_B)²/(2m_B), and d²σ/(dx d√s′) = G(√s′ − √s, σ_√s) W(s′, x) σ₀(s′(1 − x)). Here "W" is "the photon-emission probability" and σ₀ "the Born cross-section for e+e− → B B̄" (from the cited Belle:2021lzm), with "E*_B = ½√(s′(1 − x))". A simulated mapping from (√s, σ_√s) to the observed (E*_B, σ_E*B) is inverted. The B masses come from the Group's 2022 average: "charged (0.26 MeV/c²) and neutral (0.20 MeV/c²)" uncertainties (l.1501). The energy dependence of the e+e− → B B̄ cross section "is driven by the beam-energy uncertainty of the BaBar measurement" (l.1500). "The uncertainty on the √s measurement … is on average around 0.75 MeV" (l.1499).
- *Systematic uncertainties*, Table II (l.1450 to 1494), in MeV/c²: beam-energy correction 0.07; boost vector < 0.01; charged-particle momentum correction 0.06; detector misalignment 0.03; estimator bias 0.03; choice of the fit function 0.02; mass dependence of the bias < 0.01; detector material density 0.03; modeling of ISR, FSR and τ decay 0.02; neutral particle reconstruction efficiency ≤ 0.01; momentum resolution < 0.01; tracking efficiency correction < 0.01; trigger efficiency < 0.01; "Background processes" < 0.01; total 0.11, "added in quadrature" (l.1448).

**The numbers the map asks about:**
- m_τ = "1777.09 ± 0.08 ± 0.11 MeV/c², where the first uncertainty is statistical and the second systematic" (abstract; Eq. 7, l.1577). THROUGH A MODEL: the kinematics of Eq. 2 with a massless neutrino, an empirical edge function, a bias correction of 0.40 ± 0.03 MeV/c² from the KKMC/TAUOLA/PHOTOS/GEANT4 simulation, √s through the B-meson energy model of Eq. 4, and momentum scales tied to the Group's D⁰ mass.
- P₁ = 1777.49 ± 0.08 MeV/c² (l.1421): THROUGH A MODEL (the empirical function of Eq. 3, fitted to the registered spectrum).
- 583192 events in [1.70, 1.85] GeV/c² (l.1366): the number of selected events, RAW after the selection cuts.

**What is independent of what.** The result uses one spectrum. The √s calibration, the momentum scale and the bias each come from other samples (B decays; D⁰ → K⁻π⁺; simulation) and enter the one number. Inside the paper nothing tests the result independently. Its "consistency checks" (l.1560 to 1571) split the same data by period and by kinematic variable, and swap the τ-decay model in simulation ("in agreement within 1.7σ", l.1570).

**What the source does not say.** It gives no table of the M_min spectrum (figures only). It does not give the fitted P₂ to P₅ or their uncertainties, nor the √s values per period as numbers (figure only). How the arctan form relates to the step-times-polynomial-convoluted-with-Gaussians description is said only as "We approximate this function". It does not give the result for a nonzero neutrino mass. Its Table I lists KEDR as "1776.80 (+0.25 −0.23) ± 0.15" (l.1276), which is neither of the database's two KEDR rows (ANASHIN 2007 "1776.81 +0.25-0.23 +-0.15"; ANASHIN 2023A "1776.69 +0.17-0.19 +-0.15"); this is noted only as printed.

---

## 3. BESIII 2014 (ABLIKIM 2014D)

**The source.** BESIII Collaboration (M. Ablikim et al.), "Precision measurement of the mass of the τ lepton", Phys. Rev. D 90, 012001 (2014), DOI 10.1103/PhysRevD.90.012001 (the arXiv page's journal reference and DOI). arXiv:1405.1076 [hep-ex]; v1 5 May 2014, v2 13 July 2014 (read: v2, the current one); "13 pages, 7 figures". The Group lists it as ABLIKIM 2014D, PR D90 012001, INSPIRE 1294661.

**How read.** Fetched 2026-12-19 04:00:56 to 04:00:58 UTC, plain public fetch, generic client name, into `source_lepton_rest_energies_untrusted\bes3_2014\`:
- `arXiv_1405.1076_eprint.bin` (https://arxiv.org/e-print/1405.1076; gzip tar), sha256 610c51c311267482f9425aa9477c6897e7c858d92b92c04e3e7053fa92deda1c; unpacked to `eprint_extracted\`, whose `taumass.tex` has sha256 10d9b18e357df2c1ef7b80e9bd182317cb4c9b7ddd90b5a822c0c96109ddec73
- `arXiv_1405.1076.pdf` (https://arxiv.org/pdf/1405.1076, 13 pages), sha256 9fac071246f93810041f19e0cd429877a9d258943efa4d805fc4d5ce0202b814; its text layer is `arXiv_1405.1076_pdftotext.txt`, sha256 cc3db7ae01c4a97beda129b52e0f49f00ad0de1c26990f5e3b08a50e0e021535
- `arXiv_1405.1076_abs.html`, sha256 a2c833c34bfd3213aae57203ec69dceb72a11dcccecde08f0c54afce76bb499a

Read: `taumass.tex` in full from the abstract (l.123) to the acknowledgements (l.1173), the macros (l.24 to 28), and the bibliography entries for the formulas used (l.1183, 1194, 1220 to 1236). The author list (before l.120) was not read. The figures are .eps images and were not read; only their captions were.

**What was done.** "An energy scan near the τ pair production threshold has been performed using the BESIII detector. About 24 pb⁻¹ of data, distributed over four scan points, was collected." (abstract). "The τ scan experiment was done in December 2011. The J/ψ and ψ′ resonances were each scanned at seven energy points, and data were collected at four scan points near τ pair production threshold with center of mass (CM) energies of 3542.4 MeV, 3553.8 MeV, 3561.1 MeV and 3600.2 MeV. The first τ scan point is below the mass of τ pair [the Group's value], while the other three are above." (l.216 to 222). The scan points were chosen by "a study … using Monte Carlo (MC) simulation and sampling" (l.210). The paper uses 13 two-prong final states with no extra photons except the two photons of a ρ: "ee, eμ, eπ, eK, μμ, μπ, μK, πK, ππ, KK, eρ, μρ and ππ" ["πρ" in the source] (l.528 to 530). The beam energies are measured by the BEMS: laser photons are back-scattered off the beams and the scattered photons are measured with an HPGe detector (§III).

**What an instrument registered:**
- *Beam energies*, from the edge of the Compton-scattered photon spectrum in the HPGe detector, whose "energy scale is calibrated with photons from radioactive sources" (l.280 to 282). The electron energy then follows from Eq. 1 (below). The scan-point CM energy is E_CM = 2√(Ē_e− · Ē_e+) · cos(θ_e+e−/2), with θ_e+e− = 0.022 rad (Eq. 2, l.315 to 318).
- *Table I* (l.324 to 356), "Measured integrated luminosities at each scan-point. The errors are statistical only." The τ rows, whole: E_CM 3542.4 MeV, 4252.1 ± 18.9 nb⁻¹; 3553.8 MeV, 5566.7 ± 22.8; 3561.1 MeV, 3889.2 ± 17.9; 3600.2 MeV, 9553.0 ± 33.8. The J/ψ rows: 3088.7, 78.5 ± 1.9; 3095.3, 219.3 ± 3.1; 3096.7, 243.1 ± 3.3; 3097.6, 206.5 ± 3.1; 3098.3, 223.5 ± 3.2; 3098.8, 216.9 ± 3.1; 3103.9, 317.3 ± 3.8. The ψ′ rows: 3675.9, 787.0 ± 7.2; 3683.7, 823.1 ± 7.4; 3685.1, 832.4 ± 7.5; 3686.3, 1184.3 ± 9.1; 3687.6, 1660.7 ± 11.0; 3688.8, 767.7 ± 7.2; 3693.5, 1470.8 ± 10.3. Totals: "1505 nb⁻¹, 23261 nb⁻¹ and 7526 nb⁻¹" (l.692). (The luminosity comes through a model; see below.)
- *Table II* (l.402 to 418), energy spreads δ_w^BEMS (MeV) with Δ: J/ψ 1.112, 0.070; τ 1.469, 0.064; ψ′ 1.534, 0.109.
- *The number of τ-pair candidate events.* Table V (l.801 to 833), "A comparison of the numbers of events by final state to those from the τ pair inclusive MC sample". The data columns at scan points 1, 2, 3, 4 and the total: ee 0, 4, 13, 84, 101; eμ 0, 8, 35, 168, 211; eπ 0, 8, 33, 202, 243; eK 0, 0, 2, 16, 18; μμ 0, 2, 8, 49, 59; μπ 0, 4, 11, 89, 104; μK 0, 0, 3, 7, 10; ππ 0, 1, 5, 57, 63; πK 0, 1, 0, 10, 11; KK 0, 0, 1, 1, 2; eρ 0, 3, 19, 142, 164; μρ 0, 8, 8, 52, 68; πρ 0, 5, 15, 97, 117; **Total 0, 44, 153, 974, 1171**. The MC columns in the same order: ee 0, 3.7, 12.2, 76.1, 92.0; eμ 0, 9.1, 31.4, 192.6, 233.1; eπ 0, 8.6, 29.7, 184.4, 222.6; eK 0, 0.5, 1.8, 16.9, 19.3; μμ 0, 2.9, 9.2, 56.3, 68.4; μπ 0, 3.9, 14.1, 86.7, 104.7; μK 0, 0.2, 0.8, 9.0, 10.1; ππ 0, 2.0, 7.7, 54.0, 63.8; πK 0, 0.3, 0.8, 8.2, 9.3; KK 0, 0.0, 0.1, 0.3, 0.4; eρ 0, 6.1, 20.6, 132.0, 158.7; μρ 0, 3.3, 11.8, 63.3, 78.5; πρ 0, 3.4, 10.8, 96.0, 110.2; Total 0, 44.2, 151.2, 975.7, 1171.0. The data numbers are RAW after the selection cuts. Some of those cuts were set on the below-threshold data of point 1, the others from MC (l.647 to 653).
- *Hadronic event numbers* in the J/ψ and ψ′ scans: Fig. 3 only, not printed as numbers.

**What came through a model:**
- *Beam energy:* "E_e = (E_γ/2)[1 + √(1 + m_e²/(ℰ_γ E_γ))]" (Eq. 1, l.275), "where ℰ_γ is the energy of the initial photon, i.e. the energy of the laser beam". "Since the energy of the laser beam and the electron mass (m_e) are determined with the accuracy at the level of 10⁻⁸, E_e can be determined … as accurately as E_γ, an accuracy is at the level of 10⁻⁵." (l.287 to 291); the systematic error of the beam energy "was estimated as 2×10⁻⁵" and the spread's relative uncertainty "about 6%" (l.292 to 296).
- *Luminosity:* "ℒ = N_data/ε_γγ σ_γγ, where N_data is the number of selected two-gamma events in data and ε_γγ and σ_γγ are the efficiency and the cross section determined by the Babayaga 3.5 MC" (l.686 to 689); Bhabha events agree "within 2%" (l.695).
- *Energy-scale check:* fits of the J/ψ and ψ′ hadronic cross sections (Eqs. 5 to 8, l.707 to 736) give the "mass difference with respect to nominal resonance mass, ΔM = M^fit − M^PDG" (l.740). Table III (l.778 to 794): J/ψ ΔM 0.074 ± 0.047 ± 0.043, δ_w 1.127 ± 0.042 ± 0.050; ψ′ ΔM 0.118 ± 0.076 ± 0.021, δ_w 1.545 ± 0.051 ± 0.069 (MeV/c²). Carried to the τ region: "Δm_τ = 0.054 ± 0.030 (stat) ± 0.012 (sys) MeV/c²" (Eq. 9, l.774), from a linear fit, against 0.043 ± 0.020 for a constant shift (l.764 and 765).
- *The fitted function.* The likelihood (Eq. 11, l.887): L(m_τ, ℛ_Data/MC, σ_B) = ∏_{i=1}^{4} μ_i^{N_i} e^{−μ_i}/N_i!, with μ_i = [ℛ_Data/MC × ε_i × σ(E_CM^i, m_τ) + σ_B] × ℒ_i (Eq. 12, l.895). "ε_i … determined directly from the τ pair inclusive MC sample … are 0.065, 0.065, 0.069, 0.073 at the four scan points" (l.907 to 910), with ε_i = Σ Br_j ε_ij and the branching fractions "set at PDG world average values" (l.460). σ_B is "an effective background cross section … assumed constant" (l.910).
- *The cross section near threshold*, which carries the theory (Eq. 13, l.919 to 922):
  σ(E_CM, m_τ, δ_w) = (1/(√(2π) δ_w)) ∫_{2m_τ}^{∞} dE′ exp(−(E_CM − E′)²/(2δ_w²)) ∫_{0}^{1 − 4m²/E′²} dx F(x, E′) σ₁(E′√(1 − x), m_τ) / |1 − Π(E_CM)|²
  ("m" without subscript in the upper limit, as printed). "δ_w^BEMS is the CM energy spread, determined from the BEMS; F(x, E_CM) is the initial state radiation factor [Kuraev et al., Sov. J. Nucl. Phys. 41, 466 (1985); Nicrosini and Trentadue; Berends, Burgers and van Neerven]; Π(E_CM) is the vacuum polarization factor [Ruiz-Femenía and Pich, PRD 64, 053001 (2001); Berends; Rodrigo, Pich and Santamaria, PLB 424, 367 (1998)]; and σ₁(E_CM, m_τ) is the high accuracy, improved cross section from Voloshin [PLB 556, 153 (2003)]" (l.926 to 930). The formula of σ₁ and the formulas of F and Π are not printed in the paper. In the fit, "m_τ, ℛ_Data/MC and σ_B are allowed to vary, subject to the requirement σ_B ≥ 0" (l.931).
- *A test on simulation:* "The input m_τ is 1776.90 MeV/c², while the fitted value of m_τ is found to be m_τ = (1776.90 ± 0.12) MeV/c²" (l.935 to 937).
- *The fit to the data* (Eq. 14, l.946 to 948): m_τ = 1776.91 ± 0.12 MeV/c²; ℛ_Data/MC = 1.05 ± 0.04; σ_B = 0^{+0.12} pb. Table VI (l.1010 to 1025) gives the same fit at δ_w = 1.469 MeV as "1776.906 (+0.116 −0.120)", at 1.383 MeV as "1776.891 (+0.111 −0.117)", and at 1.553 MeV as "1776.919 (+0.119 −0.126)".
- *Systematic uncertainties*, Table VII (l.1106 to 1128), in MeV/c²: theoretical accuracy 0.010; energy scale +0.022 −0.086; energy spread 0.016; luminosity 0.006; cut on number of good photons 0.002; cuts on PTEM and acoplanarity angle 0.05; mis-ID efficiency 0.048; "Background shape" 0.04; fitted efficiency parameter +0.038 −0.034; total "+0.094 −0.124", printed in the result as "+0.10 −0.13" (l.1104). The text gives the theoretical accuracy as "at the level of 10⁻³ MeV/c²" (l.976), while the table prints 0.010; both are as printed. The energy-scale shift of Eq. 9 enters as this asymmetric uncertainty: "We take the higher value to form a negative systematic error and the lower value the positive systematic error." (l.987). The paper does not state that the shift is subtracted from the central value; the central value of Eq. 14 and of the result is 1776.91.

**The numbers the map asks about:**
- m_τ = "(1776.91 ± 0.12 +0.10 −0.13) MeV/c²" (abstract; Eq. 15, l.1137). THROUGH A MODEL: the threshold cross section of Eq. 13 (Voloshin's σ₁, the ISR factor F, the vacuum polarization Π, and the Gaussian spread), MC efficiencies with the Group's branching fractions, the luminosity through the Babayaga cross section, and the beam energy through Compton kinematics with m_e.
- The numbers of candidate events N_i = 0, 44, 153, 974 (total 1171) at 3542.4, 3553.8, 3561.1, 3600.2 MeV: RAW after the selection.
- The CM energies of the scan points: THROUGH A MODEL (Eq. 1 Compton kinematics and Eq. 2).

**What is independent of what.** The 1171 events, the four luminosities and the four energies all enter the one fit. The J/ψ and ψ′ scans calibrate the energy scale against the Group's J/ψ and ψ′ masses, so they are not independent of the Group's tables. The simulation test (1776.90 in, 1776.90 ± 0.12 out) checks the fitting method only.

**What the source does not say.** It does not print the formulas of σ₁, F or Π. It gives no table of the J/ψ and ψ′ hadronic event numbers. It does not say whether the Eq. 9 shift is applied to the central value (it is treated as an uncertainty). The abstract's "About 24 pb⁻¹" stands against the total of 23261 nb⁻¹ (l.692); the Group's comment prints "23.3 pb**-1".

---

## 4. The electron and the muon: what the database shows

- **Electron.** The quantity measured, in the Group's words: "measuring the ratio of the mass to that of a nucleus, so that the result is obtained in u" (S003AMU). The single experiments named are BEIER 2002, "compares Larmor frequency of the electron bound in a C12**5+ ion with the cyclotron frequency of a single trapped C12**5+ ion" (Penning trap, PRL 88 011603, DOI 10.1103/PhysRevLett.88.011603), and FARNHAM 1995, "compares cyclotron frequency of trapped electrons with that of a single trapped C12**6+ ion" (Penning trap, PRL 75 3598, DOI 10.1103/PhysRevLett.75.3598). Both are marked not used. The used value is the 2022 CODATA value (MOHR 2025), in u "(548.5799090441+-0.0000000097) E-6" and in MeV "0.51099895069 +-0.00000000016". The conversion is "1 u = 931.494 103 72(29) MeV/c**2 (2022 CODATA value, MOHR 2025)".
- **Muon.** The quantity measured, in the Group's words: "the muon-electron mass ratio as determined from the measurement of Zeeman transition frequencies in muonium (mu+ e- atom)" (S004AMU). It is then multiplied by the electron's mass in u, and then converted to MeV with the same factor. The single experiments named are MARIAM 1982 (muonium "hfs Interval" and "Muon Magnetic Moment"; "mass(mu)/mass(e) = 206.768259(62)"), CROWE 1972 ("206.7682(5)") and CRANE 1971 (muonium "Deltanu"; "206.76878(85)"); all are marked not used. The used value is the 2022 CODATA value. The database also holds a node "mu/p MAGNETIC MOMENT RATIO" (S004MPR, "3.18334514+-0.00000007", type AC, 14 measurements), but it does not tie that node to S004M.
- **Arithmetic on the Group's printed numbers** (exact fractions; a check of the conversion path only): 0.0005485799090441 u × 931.49410372 MeV/u = 0.510998950693833051454052 MeV (printed "0.51099895069"); 0.1134289257 u × 931.49410372 MeV/u = 105.658375480843973604 MeV (printed "105.6583755"); 0.1134289257 / 0.0005485799090441 = 206.7682826694287827706… .

---

## 5. Answers to the questions of the task

**1. For each τ paper: what was registered, by which method, the function fitted and its theory, the value, RAW or THROUGH A MODEL.**
- *Belle II 2023.* The detector registered 583192 selected events of τ⁻ → π⁻π⁺π⁻ν_τ (with a one-prong tag) in e+e− → τ+τ− at √s nominal 10.579 GeV, 190 fb⁻¹, in M_min ∈ [1.70, 1.85] GeV/c² (l.1366). The method is the pseudomass endpoint: an unbinned likelihood fit of F(M_min) = 1 − P₃ arctan((M_min − P₁)/P₂) + P₄(M_min − P₁) + P₅(M_min − P₁)² (Eq. 3). This function is empirical, not from a theory. What comes from theory is Eq. 2's kinematics with "zero mass for the neutrino", the √s from B energies through an ISR function and a Born cross section (Eq. 4), and the 0.40 ± 0.03 MeV/c² bias from KKMC/TAUOLA/PHOTOS/GEANT4 simulation. The fit gives P₁ = 1777.49 ± 0.08, and the result is m_τ = 1777.09 ± 0.08 (stat) ± 0.11 (syst) MeV/c². THROUGH A MODEL.
- *BESIII 2014.* The detector registered 0, 44, 153, 974 τ-pair candidate events (13 two-prong final states; total 1171) at E_CM = 3542.4, 3553.8, 3561.1, 3600.2 MeV, with luminosities 4252.1, 5566.7, 3889.2, 9553.0 nb⁻¹ (Tables I and V). The method is a threshold scan: a Poisson likelihood of four points (Eqs. 11 and 12), with the cross section of Eq. 13. The theory in that cross section is Voloshin's σ₁ near threshold, Kuraev et al.'s ISR factor F, the vacuum polarization Π, and a Gaussian of the BEMS energy spread 1.469 MeV. m_τ, ℛ_Data/MC and σ_B are free. The result is m_τ = 1776.91 ± 0.12 (stat) +0.10 −0.13 (syst) MeV/c² (Eq. 15). THROUGH A MODEL.

**2. Are the two separate, so that one could fix a number and the other test it? What do they share?** They differ in reaction region, detector, method and energy calibration. BESIII measures the rise of the τ-pair cross section within 3542.4 to 3600.2 MeV at BEPCII. There the beam energy comes from Compton back-scattering of laser photons, read by HPGe. Belle II measures the edge of the three-pion pseudomass at 10.579 GeV at SuperKEKB, where √s comes from B-meson energies. What they share: both use e+e− → τ+τ−, the KKMC generator and GEANT4, and inputs from the Group's tables. BESIII takes the J/ψ and ψ′ masses for its energy-scale check (Table III), the branching fractions for its efficiencies (l.460), and the Group's τ mass to place the first scan point (l.221, l.619 and 620). Belle II takes the B masses for √s (l.1501) and the D⁰ mass for its momentum scale (l.1350). BESIII also uses m_e in Eq. 1, and Belle II assumes a massless neutrino. The Group's 2026 average holds both (shares 0.4037 and 0.2692 by the reader's estimate in 0.2), so the average cannot test either one.

**3. Electron and muon: what is measured, and through which relations and constants a value in MeV follows.** For the electron, a ratio of the electron's mass to that of a ¹²C ion, from a Larmor frequency of the electron bound in ¹²C⁵⁺ against the ion's cyclotron frequency (BEIER 2002), or from cyclotron frequencies of free electrons against ¹²C⁶⁺ (FARNHAM 1995). For the muon, Zeeman transition frequencies in muonium, giving the muon-electron mass ratio. The relations for the lead to check, named by their ends because the database does not state their content: (a) from a ratio of two frequencies to a ratio of two masses (electron); (b) from the ion's mass to the electron's mass in u; (c) from Zeeman frequencies in muonium to m_μ/m_e; (d) m_μ in u = (m_μ/m_e) × m_e in u; (e) from u to MeV with "1 u = 931.494 103 72(29) MeV/c**2". The source that holds (a) to (e) as used is MOHR 2025, the CODATA 2022 paper (RMP 97 025002, DOI 10.1103/RevModPhys.97.025002). Its arXiv page, 2409.03787, carries the title "CODATA Recommended Values of the Fundamental Physical Constants: 2022" (checked on that page); the paper is long and not read.

**4. The site's values beside the Group's 2026 values.**

| | site 4.0 (O-070) | site 4.3 (O-069) | the Group 2026 (printed) | the Group 2026 (the database's columns value, error_positive, error_negative) |
|---|---|---|---|---|
| e | "about 0.511" | "0.51099895069(16)" | 0.51099895069 ± 0.00000000016 MeV | 0.51099895069, ± 1.6e-10 |
| μ | "105.66" | "105.6583755(23)" | 105.6583755 ± 0.0000023 MeV | 105.6583755, ± 2.3e-06 |
| τ | "1,776.93" | "1776.93(9)" | 1776.93 ± 0.09 MeV | 1776.93246513409, +0.08491495391323055 −0.08758019173411406 |

**5. The two ratios from the Group's 2026 printed digits (exact arithmetic), at 12 significant digits, beside the site's.** The site prints "1 ∶ 206.7683 ∶ 3,477.3653" (Lepton-Frequencies-and-Lengths.html l.247 and l.824).

| | site | from the Group's printed digits (exact fraction) | 12 significant digits |
|---|---|---|---|
| m_μ/m_e | 206.7683 | 105.6583755 / 0.51099895069 = 10565837550000/51099895069 | 206.768282708 |
| m_τ/m_e | 3,477.3653 | 1776.93 / 0.51099895069 = 177693000000000/51099895069 | 3477.36526191 |

The same with the database's unprinted τ value (column value) 1776.93246513409: m_τ/m_e = 3477.37008605 (12 significant digits). Script: `readings\scripts_lepton_rest_energies\lepton_ratios.py` (Python `fractions`, 60-digit `decimal`; it also prints the shares of 0.2 and the products of section 4).

---

## 6. Not read

- Of the τ measurements: KEDR (ANASHIN 2023A, PPN 54 185, DOI 10.1134/S1063779623010033), BES 1996, Belle 2007, BaBar 2009, CLEO 1997, OPAL 2000, ARGUS 1992, DELCO 1978 and the three unused rows. The published journal text of Belle II 2023 (only arXiv v1 was read).
- The papers that hold the theory in BESIII's Eq. 13 (Voloshin 2003; Kuraev et al. 1985; Ruiz-Femenía and Pich 2001; Rodrigo et al. 1998), the BEMS paper (Abakumova et al., NIM A 659, 21 (2011)), and the cited Belle and BaBar papers on e+e− → B B̄ used by Belle II.
- For the electron and the muon: MOHR 2025 (CODATA 2022) and every other CODATA edition; BEIER 2002, FARNHAM 1995, MARIAM 1982, CROWE 1972, CRANE 1971. None was fetched.
- The figures of both papers (images), so not the M_min spectrum, the √s values per period, the hadronic scan points, or the fitted cross-section curve.
- The Group's own 2026 τ listing page and review text beyond what the database holds.
