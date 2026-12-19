# READING: besiii_r_2022

Reader: Claude, one reader, one source, 19 December 2026. Brief: `fixing\BRIEF_source_reading.md`, with the lead's task of the same day.

**Why this source (the lead's task, restated).** The formal file of the premise on the Geometry has observed lines for electric charge and for spin, and none for colour. The lead chose this paper as one measurement that textbook physics ties to the number of colours. The reader does not judge that tie, does not judge the premise and does not compare with it. Question 5 (section 10) reports only what the source itself says.

**Rows read (step 1).** No block of the fixing map names this source, so the map was skipped, as the task says. Rows O-034, O-080 and O-117 of `fixing\OBSERVATIONS_ON_FILE_v0.1.md` were read:
- O-034 (OC-11, OBS:160): "The census J parities by net quark count (282 and 288 rows); pentaquark spins; the deuteron, He-3 and He-4 spins." [SOURCE TERM]. It serves "SPIN-COMPOSITION (a) against (b); the spin and colour turns (AUDIT_C, AUDIT_B)." (inventory line 265).
- O-080: "light meson mean lives", from PDG 2026, "LISTED ONLY".
- O-117 (OC-39, OBS:208): "Light on hadrons and nuclei". It serves "MS-O6: what nuclear observations require of the attributes." (inventory line 284).

None of the three rows names this source or any measurement of e+e− → hadrons. So no number on file is tied to this paper. The numbers asked about are those in the task's six questions.

**Places.** The source is a Letter with no section numbers. Places are given as follows:
- "Abstract".
- The paragraphs of the main text, numbered P1 to P16 here, with the line numbers of the TeX file `draft.tex` (table in section 2).
- Eq. (1) and Eq. (2).
- Table I (systematic uncertainties) and Table II (primary quantities and R). They are numbered in the order of their captions in the TeX source.
- Fig. 1 (data against simulation at 3.4000 GeV) and Fig. 2 (comparison of R values).
- References [1] to [44], numbered in the order of the bibliography in `Reference.tex`. The typeset journal page was not seen, so this numbering is the reader's, taken from that order.

**Quotations.** The TeX markup is turned into plain characters: `$\ee\to\mm$` becomes "e+e−→μ+μ−", and `\Nhadobs` becomes "N_had^obs" (the macros are defined in `predef.tex`). Each citation key is replaced by its reference number in brackets. Words and digits are unchanged.

---

## 1. The source

- Authors: the BESIII Collaboration, M. Ablikim et al. (`authors.tex`, first name "M.~Ablikim", line 7 "(BESIII Collaboration)").
- Title (draft.tex line 21): "Measurement of the Cross Section for e+e−→ Hadrons at Energies from 2.2324 to 3.6710 GeV". The arXiv abstract page gives the same title, with "hadrons" in lower case.
- Journal: Phys. Rev. Lett. 128, 062004 (2022). DOI 10.1103/PhysRevLett.128.062004. The arXiv page gives this journal reference and the DOI in its metadata.
- arXiv: 2112.11728. v1 is dated "Wed, 22 Dec 2021 08:38:11 UTC (65 KB)" and v2 "Sat, 12 Feb 2022 16:09:42 UTC (138 KB)". Comments: "8 pages, 2 figures".
- **Title check.** The arXiv number given from memory, 2112.11728, is the right paper. Its abstract page has the title above, the journal reference "Phys. Rev. Lett. 128, 062004 (2022)" and citation_doi "10.1103/PhysRevLett.128.062004". No other search was needed.

## 2. How read

| File (in `fixing\readings\source_besiii_r_2022_untrusted\`) | From | When (UTC) | Bytes | sha256 |
|---|---|---|---|---|
| `arxiv_abs_2112.11728.html` | https://arxiv.org/abs/2112.11728 | 2026-12-19T10:37:35Z | 133353 | 1335db41f0cc77a355ab6290cbc05631d141be97e11df56d848f4db3734e7b91 |
| `eprint_2112.11728v2.tar.gz` | https://arxiv.org/e-print/2112.11728v2, redirected (301) to https://arxiv.org/src/2112.11728v2 (200, application/gzip) | 2026-12-19T10:37:54Z | 140997 | a3be6e04ab3352aab11cb6121adf60d99e73ea9e5a25679308f635977f056440 |
| `tex\draft.tex` (main text) | extracted from the archive | 2026-12-19, about 10:38Z | 30396 | 6472a697327c6a608b2e6c49d131a7ae6b7d66069db4618c597615c3e924d966 |
| `tex\Reference.tex` (bibliography) | same | same | 8964 | 73ba9bc85df7f717d80abba1e017f2f8ec9dc192e0438117881a34488e50cb95 |
| `tex\predef.tex` (symbol macros) | same | same | 12766 | 8aa9168b2553c18d0f6615742d5f7d4a9a2cf149455a27a598d41c9bbd45d434 |
| `tex\authors.tex` | same | same | 17623 | 794da77626441ca0b82f6726da73ffa0f8d314098778356de6268e629c6bc3fa |
| `tex\Collection_of_low_rvalue_for_draft8_perfect.pdf` (Fig. 2) | same | same | 20168 | bacfa734ad8f99667b92b27d9648018fc73bf98d89b8b1f6ba081f6bccf98e5d |
| `tex\RValue_MCCheck_ngood_at_34000.pdf` (Fig. 1, panel 1) | same | same | 14920 | f55ab9d3c913cfa4d0700b3e3abd468422a883d925bc8bf786d7a96b75bb08f1 |
| `tex\RValue_MCCheck_costh_at_34000.pdf` (Fig. 1, panel 2) | same | same | 23410 | 6da990ab7c6338f602a780c708685d7de049bb1b3343dba1f9648e7ba2eaced2 |
| `tex\RValue_MCCheck_nisogamIIprg_at_34000.pdf` (Fig. 1, panel 3) | same | same | 15232 | 74074de2dd0bb9ed73db4da439edd113a970288073307a08660b34564c64f497 |
| `tex\RValue_MCCheck_eop_at_34000.pdf` (Fig. 1, panel 4) | same | same | 22461 | e47bd559b3dbd22b6e01b8d38f4fd17f5c7db8c5f1da11d7ffd01bb701fa93dc |
| `tex\orcid.png` | same | same | 88336 | 306c50abfdab5e39b9c79593a0f8e0c7e5653ae37fc82a073172fe9f314cc17a |
| `derived_*_pdftotext.txt` (five files, `pdftotext -layout` of the figure PDFs) | made from the figure PDFs | 2026-12-19, about 10:39Z | 171 to 249 | listed by the reader's script; not load-bearing |

**What was read.** All of `draft.tex`, which is the whole Letter: the abstract, P1 to P16, Eqs. (1) and (2), Tables I and II, the captions of Figs. 1 and 2, and the acknowledgments. Also all of `Reference.tex` and all of `predef.tex`, which defines every symbol used. Every digit below comes from the TeX source text itself, not from the text layer of a scan.

**The figures.** Figs. 1 and 2 were read through their text layers only. No plotted point was turned into a number. In Fig. 2 the legend's Greek letters are drawn in the Symbol font, which `pdftotext` drops. A script kept in the reader's scratchpad (`python -I -B -X utf8`, reading bytes only) printed the figure's text-drawing commands. In the Symbol font, the glyph "g" is γ and the glyph "y" is ψ. So the legend reads "BESIII", "KEDR", "BES", "MARK-I", "γγ2", "PLUTO", "Crystal Ball" and "pQCD+J/ψ and ψ'". The axes are "R" (ticks 2, 3) and "√s (GeV)" (ticks 2.5, 3, 3.5). Nothing in the untrusted folder was run.

**Paragraph map** (draft.tex lines):

| Place | Lines | What |
|---|---|---|
| Abstract | 27 | |
| P1 | 34 | introduction |
| P2 | 36 | data and detector |
| P3 | 40-45 | Eq. (1) and its symbols |
| P4 | 48 | rejecting Bhabha and γγ events |
| P5 | 51 | track selection |
| P6 | 54 | event selection |
| P7 | 57 | simulated backgrounds |
| P8 | 59-60 | beam-associated background |
| P9 | 63 | luminosity and trigger |
| P10 | 66 | efficiency (LUARLW) |
| Fig. 1 caption | 80 | |
| P11 | 87-92 | ISR correction, Eq. (2) |
| Table I | 98-136 | |
| P12 | 144 | systematics |
| P13 | 147 | the HYBRID generator |
| P14 | 149 | |
| Table II | 155-183 | |
| P15 | 192 | additional checks |
| Fig. 2 caption | 200 | |
| P16 | 206 | comparison and summary |

## 3. What was done

**Data and apparatus.**
- Abstract: "Based on electron-positron collision data collected with the BESIII detector operating at the Beijing Electron-Positron Collider II storage rings, the value of R≡σ(e+e−→hadrons)/σ(e+e−→μ+μ−) is measured at 14 center-of-mass energies from 2.2324 to 3.6710 GeV. The resulting uncertainties are less than 3.0%, and are dominated by systematic uncertainties." [SOURCE TERM]
- P2: "The detector has a geometrical acceptance of 93% of the 4π solid angle. It contains a small-celled, helium-based main drift chamber (MDC), a time-of-flight system (TOF) based on plastic scintillators, an electromagnetic calorimeter (EMC) made of CsI(Tl) crystals, a muon system made of resistive plate chambers, and a superconducting solenoid magnet."

**Selection.**

P4 removes Bhabha and γγ events. Such an event is identified and rejected if it has all of:
- "(i) at least two showers in the EMC";
- "(ii) the angular difference |Δθ|=|θ1+θ2−180°| less than 10°";
- "(iii) the energy deposition of the second-most energetic shower of the event larger than 0.65E_beam".

P5 defines a "prong", a good charged track. Each prong must meet all of:
- V_z "within 5 cm" and V_r "0.5 cm";
- "|cosθ|<0.93";
- "χ_p<10", to remove tracks "such as deuterons";
- momentum "smaller than 0.94p_beam";
- tracks "with both E/(pc)>0.8 and p>0.65p_beam are removed".

Also in P5: "any two oppositely charged tracks both with E/(pc)>0.8 will be regarded as arising from the gamma-conversion process [20] and excluded as long as their invariant mass is less than 0.1 GeV/c² and their opening angle is less than 15°" [SOURCE TERM].

P6, event level:
- "To select hadronic events, at least two good charged tracks are required."
- Two-prong events: the two tracks "should not be back-to-back", and N_iso^2-prg "should be larger than 1". Back-to-back means "|Δθ|<10°" and "|Δφ|<15°". An isolated photon needs "deposited energy to be larger than 100 MeV, the opening angle to any charged track to exceed 20°, and the timing of the shower within 700 ns from the start time of the event".
- Three-prong events: the two highest-momentum tracks "must not be back-to-back"; the number of tracks with "E/(pc)>0.8 should be less than 2"; the number of tracks with "r_PID>0.25 must be less than 2".
- "Events with more than three prongs are directly counted as hadronic events without any additional requirement." [SOURCE TERM]

**Backgrounds.**

P7: "Simulated data samples produced with a GEANT4-based [21] Monte Carlo (MC) package, which includes the geometric description of the BESIII detector and the detector response, are used to estimate the background yields." The generators it names:
- "e+e−→e+e−, γγ, and μ+μ− ... are generated by BABAYAGA3.5 [22]";
- "e+e−→τ+τ− ... by KKMC [23] with the subsequent decays of τ modeled by EVTGEN [24]";
- two-photon reactions "e+e−→e+e−X with X=e+e−, μ+μ−, η, η′, π+π−, and K+K−" by "DIAG36 [26], EKHARA [27] and GALUGA2.0 [28]".

P8, beam-associated background:
- "In the |V_z,loose^evt| distribution, (0, 5) cm is taken as the signal region and (5, 10) cm as the sideband. All events in the sideband region are assumed to be beam associated."
- "Alternatively, the V_z^evt distribution is fitted with a double Gaussian as signal plus a background shape that is obtained from separated-beam data." [SOURCE TERM]
- "The two methods give consistent results, which are also confirmed at √s=2.4000 and 3.4000 GeV by directly analyzing the separated-beam data and scaling according to the corresponding data-taking time."

**Luminosity and trigger** (P9): "The integrated luminosity is determined by analyzing large-angle Bhabha events at each c.m. energy [29]. The trigger efficiency for hadronic events is nearly 100% [30]."

**Efficiency** (P10):
- "To estimate the hadronic detection efficiency, the LUARLW model, developed to simulate inclusive hadronic events [31, 32], is used. After the ISR process, resonance and continuum processes are produced according to the respective cross sections at the effective c.m. energy (√s′)." [SOURCE TERM]
- "All allowed 1−− resonances, including ρ(770), ω(782), φ(1020), J/ψ, and their excited states are implemented in the LUARLW generator with corresponding resonance parameters taken from the Particle Data Group (PDG) [33]."
- "In the LUARLW generator, the conventional resonances decay according to the branching fractions listed by the PDG, while the hadronic as well as some radiative decays of J/ψ meson and the production of continuum process at any √s′ are modeled by the Lund area law [32]. In this area law, a group of parameters controlling the sampling of flavors, multiplicities, and kinematic quantities of generated initial hadrons are tuned according to extensive comparisons between simulation and data in a large number of variables." [SOURCE TERM]
- "The agreement after tuning is demonstrated in Fig. 1".
- "Further comparisons show that the tuned LUARLW MC generator can reasonably reproduce inclusive hadronic events in experimental data at all the c.m. energies utilized in this Letter."

**Fig. 1** (caption): "Comparison between data (black dots) and a simulation based on the LUARLW MC generator (red histograms) at √s=3.4000 GeV. Here, N_prg is the number of prongs, and N_iso^2-prg is the number of isolated photons in two-prong events. Track-level variables θ, E, and p stand for the polar angle, deposited energy in EMC, and MDC measured momentum of each prong. The MC simulation distribution is normalized to that in data by the ratio of the corresponding numbers of total events or tracks. The blue dots denote the relative differences."
- Text layers: "Events" against "Nprg" (ticks 0 to 10); "Prongs / 0.03" against cos θ (−1 to 1); "Events" against "Niso 2-prg" (0 to 10); "Prongs / 0.02" against "E/(pc)" (to 1).
- The relative-difference panels have ticks ±0.5, ±0.1, ±0.5 and ±0.5.
- No bin content is printed.

**The ISR correction** (P11):
- "The Feynman diagram (FD) scheme is used to simulate the ISR process in the LUARLW generator and calculate the correction factors (1+δ) after formalizing the contribution of the vacuum polarization (VP) correction with the complex expression 1/|1−Π(s)|² instead of the four real terms used in Ref. [10]," [SOURCE TERM], followed by Eq. (2) (section 5).
- "Contributions of leptons and narrow resonances to the VP operator Π(s) are calculated analytically [34, 35], while that of the remaining hadronic processes is determined via the dispersion relation [10] and the optical theorem [16]." [SOURCE TERM]
- "Since σ_had^0(s), which parametrizes the lowest-order hadronic cross section from both the continuum and resonance processes, is used as input to Π(s) and (1+δ), an iterative procedure is performed based on the relation σ_had^0=Rσ_μμ^0. The final R value is obtained when the iteration converges." [SOURCE TERM]

## 4. What an instrument registered

The source prints its readings only as entries in Table II, together with numbers obtained through models. **Table II, copied whole** (caption: "Summary of primary quantities mentioned in Eq. (1) and the measured R value for each c.m. energy, where the uncertainties are statistical and systematic respectively."):

| √s (GeV) | N_had^obs | N_bkg | σ_μμ^0 (nb) | L_int (pb⁻¹) | ε_had (%) | 1+δ | R |
|---|---|---|---|---|---|---|---|
| 2.2324 | 83227 | 2041 | 17.427 | 2.645 | 64.45 | 1.195 | 2.286±0.008±0.037 |
| 2.4000 | 96627 | 2331 | 15.079 | 3.415 | 67.29 | 1.204 | 2.260±0.008±0.042 |
| 2.8000 | 83802 | 2075 | 11.078 | 3.753 | 72.25 | 1.219 | 2.233±0.008±0.055 |
| 3.0500 | 283822 | 7719 | 9.337 | 14.89 | 73.91 | 1.193 | 2.252±0.004±0.052 |
| 3.0600 | 282467 | 7683 | 9.276 | 15.04 | 73.88 | 1.183 | 2.255±0.004±0.054 |
| 3.0800 | 552435 | 15433 | 9.156 | 31.02 | 73.98 | 1.123 | 2.277±0.003±0.046 |
| 3.4000 | 32202 | 843 | 7.513 | 1.733 | 74.81 | 1.382 | 2.330±0.014±0.058 |
| 3.5000 | 62670 | 1691 | 7.090 | 3.633 | 75.32 | 1.351 | 2.327±0.010±0.062 |
| 3.5424 | 145303 | 3872 | 6.921 | 8.693 | 75.58 | 1.341 | 2.319±0.006±0.060 |
| 3.5538 | 92996 | 2469 | 6.877 | 5.562 | 75.50 | 1.338 | 2.342±0.008±0.064 |
| 3.5611 | 64650 | 2477 | 6.849 | 3.847 | 75.50 | 1.337 | 2.338±0.010±0.066 |
| 3.6002 | 159644 | 9817 | 6.701 | 9.502 | 75.73 | 1.328 | 2.339±0.006±0.065 |
| 3.6500 | 78730 | 6168 | 6.519 | 4.760 | 76.00 | 1.308 | 2.352±0.009±0.067 |
| 3.6710 | 75253 | 6461 | 6.445 | 4.628 | 76.11 | 1.260 | 2.405±0.010±0.067 |

What each column is, and its mark:

| Column | Mark | Why (with place) |
|---|---|---|
| √s (GeV) | **how obtained: NOT STATED** | The source prints the 14 energies at four decimals. It gives no uncertainty for them and does not say how they were obtained. |
| N_had^obs | **RAW** (the number of events that passed the selection of P4 to P6) | P3: "N_had^obs is the number of hadronic events directly counted from data" [SOURCE TERM]. The selection itself uses reconstructed tracks, showers, dE/dx and particle-identification probabilities (P5, P6). |
| N_bkg | **THROUGH A MODEL** | P3: "the number of background events remaining after all selection requirements". The QED-related and two-photon parts come from the generators and GEANT4-based simulation of P7. The beam-associated part comes from the sideband of the data under the assumption "All events in the sideband region are assumed to be beam associated" (P8). The table does not split N_bkg into these parts. |
| σ_μμ^0 (nb) | **THROUGH A MODEL (computed, not measured)** | P3: "σ_μμ^0=4πα²(0)/(3s) is the leading-order cross section of e+e−→μ+μ−". P12: "The uncertainty on σ_μμ^0 can be neglected since it can be exactly calculated in QED [34]." No measured number of muon pairs enters as the divisor. |
| L_int (pb⁻¹) | **THROUGH A MODEL** | P9: "determined by analyzing large-angle Bhabha events at each c.m. energy [29]". Uncertainty "0.8% [29]" (P12). The source prints no number of Bhabha events and no step from those events to pb⁻¹. That step is in Ref. [29], which was not read. A number of events becomes pb⁻¹ only through a quantity in pb, and the source does not print one. |
| ε_had (%) | **THROUGH A MODEL** | From the LUARLW generator, whose parameters are tuned to data (P10), and the GEANT4-based detector simulation (P7). |
| 1+δ | **THROUGH A MODEL** | Eq. (2), the FD scheme in LUARLW, the VP factor, and the iteration with R (P11). |
| R, its statistical and systematic parts | **THROUGH A MODEL** | Eq. (1). The source does not say how the statistical part was obtained. The systematic part is the Table I total times R (section 8, check 2). |

The trigger efficiency ε_trig of Eq. (1) is not in Table II. P9 says "nearly 100% [30]", and P12 gives its uncertainty as "0.1% [30]". It is **THROUGH A MODEL** (Ref. [30], not read). Its value at each energy is not printed.

Other readings the source names but does not print:
- the distributions of Fig. 1 at 3.4000 GeV, plotted only;
- the sideband and separated-beam numbers (P8);
- the numbers of large-angle Bhabha events (P9).

## 5. What came through a model

**Eq. (1)** (P3): R = (N_had^obs − N_bkg) / (σ_μμ^0 L_int ε_trig ε_had (1+δ)).

**Eq. (2)** (P11): 1+δ = δ_vert/|1−Π(s)|² + ∫_0^{x_m} [F(x,s)/|1−Π(s′)|²] [σ_had^0(s′)/σ_had^0(s)] dx.

The source's words on its symbols: "Here, x=1−s′/s and x_m=1−4m_π²/s is the maximum allowed energy fraction of the ISR photon in the process e+e−→π+π−, δ_vert accounts for the contribution of the initial state vertex correction, and F(x,s) denotes the radiator function of the FD scheme [10]." [SOURCE TERM]

**The model behind each number:**
- **ε_had:** the LUARLW generator, tuned to data (P10), with the GEANT4-based detector simulation (P7). The resonance parameters come from "the Particle Data Group (PDG) [33]", which is PDG 2020.
- **1+δ:** the FD scheme in LUARLW (Eq. (2)). Inside it:
  - the VP factor 1/|1−Π(s)|². Its lepton and narrow-resonance parts are "calculated analytically [34, 35]". Its hadronic rest is found "via the dispersion relation [10] and the optical theorem [16]".
  - σ_had^0(s′) for s′ from 4m_π² to s, iterated through "σ_had^0=Rσ_μμ^0" until the iteration converges.
- **Size of the ISR correction:** 1+δ runs from 1.123 (3.0800 GeV) to 1.382 (3.4000 GeV) in Table II. The divisor of Eq. (1) is larger than it would be without the correction by a factor between 1.123 and 1.382.
- **σ_μμ^0:** 4πα²(0)/(3s) (P3). The value of α(0) used is not printed.
- **N_bkg:** the simulations of P7 and the sideband estimate of P8.
- **L_int:** large-angle Bhabha events, through Ref. [29].
- **The systematic uncertainties** (P12, P13, Table I):
  - Selection variations: "found to be less than 0.8% for all c.m. energies".
  - QED-related backgrounds: "less than 0.5%". Cross-checks used BABAYAGA NLO [36] and PHOKHARA [37].
  - Beam-associated background: "less than 0.7%".
  - Luminosity "0.8% [29]"; trigger "0.1% [30]".
  - HYBRID against LUARLW: "The resulting deviations in ε_had between the nominal LUARLW generator and the HYBRID generator are less than 1.3%." "The maximum difference of the calculated (1+δ) factor between the HYBRID and LUARLW simulations is 1.4%". "the deviations of the resulting R values between these two simulation schemes, which are less than 2.3% after implementing the same σ_had^0 line shape, are regarded as systematic uncertainties" [SOURCE TERM].
  - FD scheme and line form: "the accuracy of the FD scheme and the uncertainty of the σ_had^0 line shape are considered as uncertainties of the ISR correction factors; the maximum value is less than 1.3% for all the c.m. energies." [SOURCE TERM]
- **HYBRID** (P13): "The HYBRID generator integrates the CONEXC [39], PHOKHARA, and LUARLW models. CONEXC simulates a total of 47 exclusive processes according to a homogeneous and isotropic phase-space population, but reproducing the measured line shapes of the absolute cross section. PHOKHARA generates ten well-parametrized and established exclusive channels, including e+e−→π+π−, π+π−π0, π+π−π0π0, and π+π−π+π− [37]. The remaining unknown decays of the virtual photon are modeled by LUARLW." [SOURCE TERM] And: "Finally, a set of chosen parameters in the LUARLW component are iteratively tuned and a good consistency between the HYBRID simulation and data is achieved." "In HYBRID, the structure function scheme [38, 41] is used to simulate the ISR process and calculate the corresponding correction factors, where the vacuum polarization operator Π(s) is parametrized in Ref. [42]." [SOURCE TERM]

**Table I, copied whole** (caption: "Summary of systematic uncertainties (in percent) at each c.m. energy, where the total uncertainty is the sum of the individual ones in quadrature. Uncertainties from the last four sources are correlated between the energy points."):

| √s (GeV) | Event selection | QED background | Beam background | Luminosity | Trigger efficiency | Signal model | ISR correction | Total |
|---|---|---|---|---|---|---|---|---|
| 2.2324 | 0.41 | 0.23 | 0.28 | 0.80 | 0.10 | 0.60 | 1.15 | 1.62 |
| 2.4000 | 0.55 | 0.27 | 0.15 | 0.80 | 0.10 | 1.11 | 1.10 | 1.87 |
| 2.8000 | 0.58 | 0.28 | 0.34 | 0.80 | 0.10 | 1.97 | 1.06 | 2.48 |
| 3.0500 | 0.61 | 0.33 | 0.41 | 0.80 | 0.10 | 1.76 | 1.01 | 2.33 |
| 3.0600 | 0.60 | 0.34 | 0.48 | 0.80 | 0.10 | 1.84 | 1.00 | 2.39 |
| 3.0800 | 0.61 | 0.35 | 0.35 | 0.80 | 0.10 | 1.31 | 1.05 | 2.02 |
| 3.4000 | 0.65 | 0.33 | 0.16 | 0.80 | 0.10 | 1.86 | 1.24 | 2.49 |
| 3.5000 | 0.60 | 0.35 | 0.62 | 0.80 | 0.10 | 2.05 | 1.16 | 2.66 |
| 3.5424 | 0.61 | 0.37 | 0.01 | 0.80 | 0.10 | 2.05 | 1.14 | 2.58 |
| 3.5538 | 0.66 | 0.31 | 0.39 | 0.80 | 0.10 | 2.22 | 1.13 | 2.74 |
| 3.5611 | 0.74 | 0.34 | 0.34 | 0.80 | 0.10 | 2.28 | 1.12 | 2.81 |
| 3.6002 | 0.66 | 0.33 | 0.38 | 0.80 | 0.10 | 2.27 | 1.09 | 2.77 |
| 3.6500 | 0.53 | 0.35 | 0.69 | 0.80 | 0.10 | 2.28 | 1.13 | 2.83 |
| 3.6710 | 0.61 | 0.42 | 0.63 | 0.80 | 0.10 | 2.23 | 1.04 | 2.77 |

All of Table I is **THROUGH A MODEL**.

**Further checks** (P15). The source does not add these to the uncertainties: "The deviations observed in these checks are not taken as additional contributions to the systematic uncertainties since they are already covered by the previously discussed systematic uncertainties."
- One-prong events included: "at most 0.8%".
- Two-prong events excluded: "a maximum of 2.2%".
- ε_had for the hypothetical models: "less than 2.1% and 0.6% for π+π− and π+π−π0 processes" [SOURCE TERM], and "1.1% and 0.6%" for 2(π+π−) and π+π−2π0.
- J/ψ decays modelled by HYBRID: "ε_had changes by 0.2% at √s=3.4000 GeV".
- The structure-function scheme of Ref. [43]: "the maximum deviation to the nominally applied FD scheme is 1.3%".
- "The quantity ε_had(0)(1+δ_obs) used in a different R value measurement method in Refs. [11, 12, 13] is also calculated, which differs from ε_had(1+δ) used in this Letter by 0.8% at most."

## 6. The values of R (question 3)

They are the last column of Table II above, copied whole. Each is printed as R ± statistical ± systematic, and each is **THROUGH A MODEL**:

2.286±0.008±0.037 (2.2324); 2.260±0.008±0.042 (2.4000); 2.233±0.008±0.055 (2.8000); 2.252±0.004±0.052 (3.0500); 2.255±0.004±0.054 (3.0600); 2.277±0.003±0.046 (3.0800); 2.330±0.014±0.058 (3.4000); 2.327±0.010±0.062 (3.5000); 2.319±0.006±0.060 (3.5424); 2.342±0.008±0.064 (3.5538); 2.338±0.010±0.066 (3.5611); 2.339±0.006±0.065 (3.6002); 2.352±0.009±0.067 (3.6500); 2.405±0.010±0.067 (3.6710).

P16: "The R values from BESIII have an accuracy of better than 2.6% below 3.1 GeV and 3.0% above." P14: "the total uncertainty is less than 3.0% and is dominated by systematic effects."

## 7. What is independent of what (question 6)

- **The 14 values of R share four models.** The Table I caption says: "Uncertainties from the last four sources are correlated between the energy points." These are:
  - Luminosity: 0.80 at every energy;
  - Trigger efficiency: 0.10 at every energy;
  - Signal model: the tuned LUARLW and HYBRID;
  - ISR correction: the FD scheme, the VP factor and the σ_had^0 "line shape" [SOURCE TERM] (P13).
- **R and 1+δ are not independent of each other.** 1+δ is computed with σ_had^0(s′) over all s′ below s, and Π(s) also takes σ_had^0 as input. Both are iterated with "σ_had^0=Rσ_μμ^0" until "the iteration converges" (P11). So the R value at one energy enters the correction applied at the others. The R values of this Letter are therefore not independent of one another through 1+δ.
- **The efficiency model is tuned on the same data.** LUARLW's parameters "are tuned according to extensive comparisons between simulation and data" (P10). "The agreement after tuning is demonstrated in Fig. 1" (P10). So Fig. 1 cannot test ε_had independently of that tuning. HYBRID's LUARLW part is also "iteratively tuned" until "a good consistency between the HYBRID simulation and data is achieved" (P13). The "Signal model" column of Table I therefore compares two models that were both tuned to these data.
- **The PDG resonance parameters enter more than one step.** The "resonance parameters taken from the Particle Data Group (PDG) [33]" enter LUARLW (P10). Narrow resonances also enter σ_had^0 and Π(s) (P11). The theoretical expectation in Fig. 2 includes "the contributions from involved narrow resonances" (P16). The source does not say which resonance parameters that curve uses.
- **The checks use the same events.** The checks of P15 and the two beam-background methods of P8 (sideband and fit) all use the same events. The separated-beam data at 2.4000 and 3.4000 GeV (P8) are other data.
- **The comparisons in P16 rest on the Table II values.** The average R over 3.4 to 3.6 GeV and the "1.9 and 2.7 standard deviations" are computed from those R values, so they cannot test them.
- **A KEDR paper is cited inside the VP calculation.** Ref. [16] is cited for "the optical theorem" in Π(s) (P11). It is the KEDR paper Phys. Lett. B 753, 533 (2016), one of the KEDR R measurements in Fig. 2. The source does not say whether any KEDR number enters Π(s).
- **What each energy has of its own:** N_had^obs, N_bkg, L_int, ε_had and 1+δ. Each row of Table II carries its own values of these.

## 8. Reader's checks (the reader's arithmetic, not the source's)

These checks use only Tables I and II. They were done in exact rational arithmetic, or at 50 digits, with the script `besiii_checks.py` in the reader's scratchpad. Values are shown to 12 decimal places.

**Check 1: Eq. (1) from the printed Table II inputs.** The check takes ε_trig = 1, because the source prints only "nearly 100%". It also uses nb × pb⁻¹ = 1000.

| √s | R from Eq. (1) | printed R | printed / computed |
|---|---|---|---|
| 2.2324 | 2.286872804484 | 2.286 | 0.999618341483 |
| 2.4000 | 2.260231931145 | 2.260 | 0.999897386130 |
| 2.8000 | 2.231948014736 | 2.233 | 1.000471330540 |
| 3.0500 | 2.252295779325 | 2.252 | 0.999868676518 |
| 3.0600 | 2.253570939240 | 2.255 | 1.000634131695 |
| 3.0800 | 2.275800782750 | 2.277 | 1.000526942982 |
| 3.4000 | 2.329606426994 | 2.330 | 1.000168943991 |
| 3.5000 | 2.326499720219 | 2.327 | 1.000215035393 |
| 3.5424 | 2.319372041919 | 2.319 | 0.999839593686 |
| 3.5538 | 2.342853077663 | 2.342 | 0.999635880853 |
| 3.5611 | 2.337621065413 | 2.338 | 1.000162102657 |
| 3.6002 | 2.339749740661 | 2.339 | 0.999679563738 |
| 3.6500 | 2.352339355204 | 2.352 | 0.999855737139 |
| 3.6710 | 2.404968524946 | 2.405 | 1.000013087512 |

The printed R values follow from the printed inputs to within 0.064% at every energy. The printed inputs carry four or five significant digits, so this check cannot separate ε_trig from their rounding.

**Check 2: Table I totals and the systematic parts of Table II.**
- At 11 of 14 energies, the square root of the sum of squares of the seven printed parts gives the printed total. At three it does not:
  - 2.8000: 2.486945918190, printed 2.48;
  - 3.0600: 2.396163600425, printed 2.39;
  - 3.5538: 2.745742158324, printed 2.74.
- The parts are printed at two decimals, and the source does not print them unrounded.
- R × (printed total)/100 gives the printed systematic part of Table II at all 14 energies.

**Check 3: the statistical part (the reader's assumption; the source does not say how it was obtained).** R√N_had^obs/(N_had^obs − N_bkg) gives the printed digit at 12 of 14 energies. The two exceptions:
- 2.4000: 0.007450139704, printed 0.008;
- 3.4000: 0.013333222875, printed 0.014.

**Check 4: σ_μμ^0 = 4πα²(0)/(3s).** This check uses α(0)⁻¹ = 137.035999084 and (ħc)² = 0.3893793721 GeV² mb. Both are the reader's imports, are not printed in the source, and are used only for this check.
- The formula gives the printed column at 13 of 14 energies.
- At 2.2324 GeV it gives 17.4280252785 nb, against the printed 17.427.
- The source prints neither constant, so the reader cannot say where this last-digit difference comes from.

**Sums over Table II:**
- N_had^obs: 2093828;
- N_bkg: 71080;
- L_int: 113.121 pb⁻¹.

## 9. What the source does not say

- How √s was obtained at each energy, or its uncertainty.
- The number of large-angle Bhabha events, or how L_int was obtained from them. This is in Ref. [29], not read.
- The value of ε_trig at each energy. Only "nearly 100%" is given.
- How N_bkg splits into the QED-related, two-photon and beam-associated parts at each energy.
- The value of α(0) in σ_μμ^0; the values of δ_vert, F(x,s) and Π(s); the tuned values of the LUARLW parameters.
- How the statistical uncertainty was obtained.
- Which energies enter "the average R value in the c.m. energy range 3.4∼3.6 GeV", what that average is, and what KEDR value and what theoretical value it is compared with. Only the two numbers 1.9 and 2.7 standard deviations are printed.
- Any formula, input or value of the "theoretical expectation of R" or of "the perturbative QCD prediction [44]". The dashed curve is only drawn.
- Anything on the number of colours or on the charges of quarks (question 5).

## 10. Answers to the task's questions

**1. What the detector registered at each energy.** Table II, copied whole in section 4, gives these at each of the 14 energies:
- √s: how obtained is NOT STATED;
- L_int, "determined by analyzing large-angle Bhabha events" [29]: THROUGH A MODEL;
- N_had^obs, the events that passed the selection: RAW;
- N_bkg, subtracted: THROUGH A MODEL.

For example, at 2.2324 GeV: L_int 2.645 pb⁻¹, N_had^obs 83227, N_bkg 2041. At 3.0800 GeV: 31.02 pb⁻¹, 552435 and 15433. (Table II; P3; P9.)

**2. How R is obtained from the readings.** By Eq. (1), R = (N_had^obs − N_bkg)/(σ_μμ^0 L_int ε_trig ε_had (1+δ)) (P3). All of the inputs other than N_had^obs come through models:
- **ε_had:** 64.45% to 76.11%, THROUGH A MODEL. It comes from the LUARLW generator, tuned to data, with the GEANT4-based simulation (P7, P10).
- **1+δ:** 1.123 to 1.382, THROUGH A MODEL. It comes from the FD scheme of Eq. (2) with the VP factor 1/|1−Π(s)|², iterated with R (P11).
- **σ_μμ^0:** 17.427 nb to 6.445 nb, THROUGH A MODEL. It is computed, not measured: "σ_μμ^0=4πα²(0)/(3s) is the leading-order cross section of e+e−→μ+μ−" (P3), and "it can be exactly calculated in QED [34]" (P12).
- **ε_trig:** "nearly 100%" (P9), THROUGH A MODEL.

**3. The values of R.** All 14, each THROUGH A MODEL, are in section 6 and the last column of Table II. They run from 2.233±0.008±0.055 at 2.8000 GeV to 2.405±0.010±0.067 at 3.6710 GeV. Abstract: "The resulting uncertainties are less than 3.0%, and are dominated by systematic uncertainties."

**4. What the source compares its R values with.**

Fig. 2 compares them with earlier measurements. Its caption: "Comparison of R values in the c.m. energy region from 2.2 to 3.7 GeV, where the red dots denote that of BESIII, green dots stand for that of BES [11, 12, 13, 14, 15], rectangles show KEDR measurements [16, 17, 18], orange crosses are R values from the γγ2 Collaboration [6], cyan stars are that of MARK-I [8], brown diamonds are PLUTO results [9], and the R value of the Crystal Ball Collaboration is shown as a magenta triangle [10]."

P16 adds the theoretical curve and states the result of the comparison: "A theoretical expectation of R obtained by combining the perturbative QCD prediction [44] and the contributions from involved narrow resonances is also illustrated with the dashed curve in Fig. 2." And: "The average R value in the c.m. energy range 3.4∼3.6 GeV obtained by BESIII is larger than the corresponding KEDR result and theoretical expectation by 1.9 and 2.7 standard deviations (accounting for 100% correlated systematics from the last four of the seven contributions in Table I), respectively." [SOURCE TERM]

The legend of the dashed curve reads "pQCD+J/ψ and ψ'". Ref. [44] is P. A. Baikov et al., Phys. Lett. B 714, 62 (2012).

P16 ends: "Further precision measurements are desired and will help to improve the accuracy of the SM predictions of α(M_Z²), as well as the muon magnetic anomaly, and to verify the QCD sum rules at lower energies [44]."

The introduction (P1) gives the setting:
- "Precision measurements of the R value below 5 GeV contribute to the standard model (SM) prediction of the muon anomalous magnetic moment [2]."
- "the latest measurement with the KEDR detector has achieved a precision of better than 3.0% above 3.1 GeV [18]."

**5. Colours and quark charges.** **The source says nothing on the number of colours, and nothing on the charges of the quarks, in connection with R or otherwise.**
- The words "colour", "color" (other than in the LaTeX package names), "quark", "N_c", "parton" and "gluon" do not occur in `draft.tex` or `Reference.tex`.
- "charge" occurs only for tracks, as in "good charged hadronic tracks" (P5) and "oppositely charged tracks" (P5).
- The source's only statement about what R should be is "A theoretical expectation of R obtained by combining the perturbative QCD prediction [44] and the contributions from involved narrow resonances" (P16), drawn as a dashed curve. It prints no formula, no input and no value for it.
- The macro file `predef.tex` defines symbols for q q̄ (`\qqbar`), α_s (`\alfs`) and "R_pQCD" (`\rpqcd`). The text never uses them, so none of them is printed.
- The closest the source comes is P10's "a group of parameters controlling the sampling of flavors, multiplicities, and kinematic quantities of generated initial hadrons". This is about tuning the simulation, not about R.

**6. Results that share the same readings.**
- All 14 R values share the luminosity method, the trigger efficiency, the tuned signal model and the ISR correction ("correlated between the energy points", Table I).
- Through the iteration σ_had^0=Rσ_μμ^0 inside 1+δ and Π(s), each R value enters the corrections of the others (P11).
- Fig. 1's agreement is "after tuning" on the same data (P10). HYBRID is also tuned to these data (P13). The checks of P15 use the same events.
- The averaged 3.4 to 3.6 GeV R and its "1.9 and 2.7 standard deviations" are computed from the Table II values themselves (P16).
- The details are in section 7.

## 11. Not read

- The typeset journal version (Phys. Rev. Lett. 128, 062004). Its abstract page was not fetched.
- arXiv v1 and the arXiv HTML form. The v2 TeX source was read; v2 is the version that carries the journal reference.
- The cited references, in particular:
  - [29] (luminosity), [30] (trigger);
  - [31, 32] (LUARLW, the Lund model);
  - [38, 39] (HYBRID, CONEXC);
  - [10] (Crystal Ball, the FD scheme and the dispersion relation);
  - [16, 17, 18] (KEDR);
  - [44] (the perturbative QCD prediction).
- The plotted points and histograms of Figs. 1 and 2. No number was read off a plot.
- `authors.tex` beyond its opening and the collaboration line. `orcid.png` was not opened.
- The PDG 2026 database was not opened. None of our files takes a value of R from the Particle Data Group, and rows O-034, O-080 and O-117 do not concern R.

Written by Claude
