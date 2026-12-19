# READING: atlas_higgs_spin_2013

Reader: Claude, one reader, one source, 18 to 19 December 2026. Brief: `fixing\BRIEF_source_reading.md`. Rows served: inventory row O-030 (`fixing\OBSERVATIONS_ON_FILE_v0.1.md`, section 1B) and census edition 5 row CEN-0007 (H). The fixing map does not name this source: a search of `FIXING_MAP_v0.1.md` for "ATLAS", "Higgs", "O-030", "1307.1432" and "Landau-Yang" finds nothing. The inventory says rows O-023 to O-033 serve "The spin sector; correction 6's candidate (ii); SPIN-COMPOSITION." (OBS:159).

Places are given as the section of the paper, the equation or table number in the paper's own order, and the TeX file and line (written "file l.N").

---

## 1. The source

- Authors: ATLAS Collaboration (author list in `atlas_authlist.tex`, not read name by name).
- Title: "Evidence for the spin-0 nature of the Higgs boson using ATLAS data" (main.tex l.27, l.48).
- Journal: Phys. Lett. B 726, 120 (2013), DOI 10.1016/j.physletb.2013.08.026. These come from the census row and the PDG 2026 database ("PL B726 120", INSPIRE 1241575).
- arXiv:1307.1432 [hep-ex], v1 only, submitted 4 Jul 2013. Preprint number CERN-PH-EP-2013-102, "Submitted to: Physics Letters B".
- **The journal's typeset version was not read.** Both the PDF and the TeX that were read are arXiv v1.

## 2. How read

| File (in `fixing\readings\source_atlas_higgs_spin_2013_untrusted\`) | From | When (UTC) | sha256 |
|---|---|---|---|
| `S126_atlas_spin_arXiv1307.1432.pdf` (707433 bytes; its first page reads "arXiv:1307.1432v1 [hep-ex] 4 Jul 2013") | copied from `LEAN\patterns\quarks\evidence\census-ed3\raw\` (earlier work; the census names https://arxiv.org/pdf/1307.1432) | copied 2026-12-19T03:54Z | 66ad792991f3bdc6c346a521728a07abacd88ae87ea520eefe3cfff1d9338f2f (the same as the on-disk original) |
| `derived_pdftotext_layout.txt` | `pdftotext -layout` of the PDF | same | 2cc7b59130036b7a47fd5994f50e2f8b30d745306c798b0080beff1238c1acbc |
| `abs_1307.1432.html` | https://arxiv.org/abs/1307.1432 | 2026-12-19T04:01:07Z | 4b82fd5bd7fca3f13be799065c56e3bc7ccbdd63319b98e9c2ad3d51ac4ee456 |
| `eprint_1307.1432.bin` (gzip tar, 483148 bytes, served as "arXiv-1307.1432v1.tar.gz"; headers in `eprint_headers.txt`) | https://arxiv.org/e-print/1307.1432 (redirected to https://arxiv.org/src/1307.1432) | 2026-12-19T04:01:08Z | b341fc12f6ca058b45b1ccb83ba02e4ef8aca548d26e341368530caf3fa69f82 |
| `extracted\` (49 files unpacked from the tar) | from the tar | same | the files read are listed in section 11 |

Client: curl with a generic user agent.

**What was read.**
- The TeX that `main.tex` builds, in full: `main.tex` (abstract), `Introduction.tex`, `SpinMC.tex`, `Statistics.tex`, `Hggspin2013.tex`, `H4lspin2013.tex`, `Hwwspin2013.tex`, `Results.tex`, `Systematics.tex`, `Conclusions.tex` and `CombTables.tex` (Tables 1 to 5).
- `macro.tex`, for the meaning of the symbols.
- `main.bbl`, for the entries cited at the steps that carry the spin argument.
- The text layer of the on-disk PDF, checked against the TeX at the key digits: "14977", "43 candidate", "3615", "97.8%", "99.97%", "125.5 GeV" and Table 1's row "0.31 0.015 0.022". All agree.

The other `main_*.tex` files and `resultcommands.tex` in the tar are not built by `main.tex` and were not read as the paper.

## 3. What was done

Data (abstract; Section 1, Introduction.tex l.17 to l.18): "The full dataset collected at √s=8 TeV, corresponding to an integrated luminosity of 20.7 fb⁻¹, is analysed for all three channels. For the H→ZZ* decay mode, a dataset corresponding to an integrated luminosity of 4.6 fb⁻¹ collected at √s=7 TeV is also included."

Premise of identity (Introduction.tex l.32): "On the basis of that measurement, the observed final states are assumed to be produced in the decay of a single particle with a mass of 125.5 GeV". "That measurement" is the companion couplings Letter, ATLAScouplings, "submitted to Phys. Lett. B (2013)". Object definitions, background simulation and main systematic uncertainties are also taken from that Letter (l.33 to l.34).

What is compared (Introduction.tex l.10 to l.15): "the 0+ hypothesis of the SM is compared to several alternative hypotheses with J^P = 0−, 1+, 1−, 2+." Channel use: "To test the 0− spin–parity hypothesis, only the H→ZZ* decay mode is used, while for the 1+ and 1− hypotheses the H→ZZ* and H→WW* channels are combined. For the 2+ study, all three decay modes are combined."

The three selections and what each looks at:
- **H→γγ** (Section 4, Hggspin2013.tex):
  - The observable is "the absolute value of the cosine of the polar angle θ* of the photons with respect to the z-axis of the Collins–Soper frame", Eq. (4) (l.12): |cos θ*| = |sinh(Δη^γγ)| / √(1 + (p_T^γγ/m_γγ)²) · 2 p_T^γ1 p_T^γ2 / m_γγ².
  - Cuts: "p_T^γ1 > 0.35 m_γγ and p_T^γ2 > 0.25 m_γγ"; fitted range "105 GeV < m_γγ < 160 GeV"; signal region "122 GeV < m_γγ < 130 GeV"; sidebands "105–122" and "130–160" GeV (l.31 to l.33, l.56, l.62).
  - "For this channel, the SM spin hypothesis is compared only to the J^P=2+ hypothesis." (l.4 to l.5)
- **H→ZZ*→4ℓ** (Section 5, H4lspin2013.tex): the observables are the masses m_12 and m_34 and five angles: θ_1, θ_2, Φ, Φ_1 and θ* (l.3 to l.15). The signal mass window is "115 GeV < m_4ℓ < 130 GeV" (l.21). These are "combined using a multivariate discriminant based on a boosted decision tree (BDT)", which "is trained on simulated signal events after full reconstruction and event selection" (l.46 to l.47), with "Dedicated discriminants" for each alternative (l.48).
- **H→WW*→eνμν** (Section 6, Hwwspin2013.tex):
  - Selection: "one electron and one muon", no jets above the stated p_T, leading lepton p_T > 25 GeV and sub-leading > 15 GeV, E_T,rel^miss > 20 GeV, m_ℓℓ < 80 GeV, p_T^ℓℓ > 20 GeV, Δφ_ℓℓ < 2.8 radians (l.1 to l.21).
  - "Due to the presence of two neutrinos in the event, a direct calculation of the various decay angles is not possible." (l.42)
  - The BDT inputs are m_ℓℓ, Δφ_ℓℓ, p_T^ℓℓ and m_T. "Two separate BDT classifiers are developed for each hypothesis test" (l.43 to l.67).

The statistical method (Section 3, Statistics.tex):
- Eq. (1), the likelihood (l.9 to l.15): L(J^P, μ, θ) = ∏_j ∏_i P(N_ij | μ_j · S_ij^(J^P)(θ) + B_ij(θ)) × A_j(θ), "a product of Poisson distributions P corresponding to the observation of N_ij events in each bin i of the discriminant observable(s)".
- "In order to be insensitive to such assumptions, the numbers of signal events in each channel and for each tested hypothesis are treated as an independent nuisance parameters in the likelihood." (l.28 to l.29)
- Eq. (2) (l.34): q = log [L(J^P=0+, μ̂̂_0+, θ̂̂_0+) / L(J^P_alt, μ̂̂_alt, θ̂̂_alt)].
- "The distributions of the test statistics for each of the two hypotheses are obtained using ensemble tests (Monte Carlo pseudo-experiments)." (l.41)
- Eq. (3) (l.60): CL_s(J^P_alt) = p_0(J^P_alt) / (1 − p_0(0+)).

## 4. What an instrument registered

Numbers of selected events, as printed:
- H→γγ (Hggspin2013.tex l.75 to l.76): "The number of data events selected in the signal region is 14977, compared with a background estimate of about 14300 events and an expected SM Higgs boson signal of about 370 events."
- H→ZZ*→4ℓ (H4lspin2013.tex l.24 to l.25): "After the analysis requirements 43 candidate events are selected in data in the signal mass window, compared with an expected background of about 16 events, dominated by the continuum ZZ* process, and about 18 signal events for a SM Higgs boson with a mass of 125.5 GeV."
- H→WW* (Hwwspin2013.tex l.37 to l.38): "After the selection, the data SR contains 3615 events, with 170 events expected from the SM Higgs boson signal and about 3300 events from background processes, after their normalisation to data in the CRs."

The 14977, 43 and 3615 are tallies of selected events (RAW after the selection). The background and signal expectations beside them come through models (section 5).

The angle and mass distributions are only plotted:
- Fig. 1: |cos θ*| in the γγ signal region with the fitted spin-0 signal and background.
- Fig. 2: |cos θ*| after background subtraction, against spin 0 and spin 2.
- Fig. 3: cos θ_1 and m_34 for the 43 four-lepton events.
- Fig. 4: BDT outputs for 0+ against 0− and 0+ against 1+.
- Fig. 5: Δφ_ℓℓ and m_ℓℓ in the WW signal region.
- Fig. 6: background-subtracted BDT outputs for WW.

No table of bin contents is printed. The figure files were not read (section 10).

## 5. What came through a model

**Every exclusion is a likelihood ratio between two simulated signal hypotheses.** The signal expectations S_ij^(J^P) come from simulation as follows.
- Signal models (SpinMC.tex l.1 to l.4): "The interactions of spin-0, 1 and 2 resonances with Standard Model particles are described in Ref. [jhu1] by Eqs. 2, 4 and 5 for bosons and by Eqs. 8, 9 and 10 for fermions. The choices of the boson and fermion couplings for the specific spin and parity models used in this analysis are presented in Table 1 of Ref. [jhu1]." Ref. jhu1 is Y. Gao et al., "Spin determination of single-produced resonances at hadron colliders", Phys. Rev. D 81 (2010) 075022 (main.bbl l.69 to l.72).
- What Ref. jhu1 is, in the paper's words (Introduction.tex l.24 to l.26): "the production and decay of a generic boson with various J^P quantum numbers are described by defining the most general amplitudes consistent with Lorentz invariance, angular-momentum conservation, Bose symmetry and the unbroken symmetry of the SU(3) × SU(2) × U(1) gauge group."
- The SM hypothesis (Introduction.tex l.20 to l.21): "While for the SM Higgs boson the Lagrangian structure and its couplings are fully determined, the alternative hypotheses can be described by a wide variety of models, characterised by different structures and effective couplings."
- Production, by hypothesis (SpinMC.tex l.7 to l.20):
  - 0−: gluon fusion only.
  - 1+ and 1−: "only the quark–antiquark annihilation production process is considered, since the Landau–Yang theorem also forbids the production of a spin-1 particle through the fusion of two on-shell gluons."
  - 2+: "a specific one, denoted by 2+_m from Table 1 of Ref. [jhu1], was chosen. This choice corresponds to a graviton-inspired tensor with minimal couplings to SM particles." It is produced by gluon fusion and qq̄ annihilation, with f_qq̄ "ranging from 0% to 100% in steps of 25%". The paper gives "about 4%" qq̄ at leading order in QCD and adds: "This proportion could be significantly modified by higher-order QCD corrections."
- Generators (SpinMC.tex l.22 to l.34):
  - SM 0+ by gluon fusion: "the JHU Monte Carlo generator [jhu1] for the H→ZZ* process or the POWHEG Monte Carlo generator for the H→γγ and H→WW* processes, each interfaced to PYTHIA8".
  - 0−, 1+, 1− and 2+: JHU with PYTHIA8.
  - The p_T of JHU gluon-fusion samples is "weighted to reproduce the POWHEG+PYTHIA8 spectrum", which "was tuned to reproduce the re-summed calculation of the HqT program".
  - "For the production process via qq̄ annihilation, no re-weighting is applied."
  - Vector-boson fusion and associated production are included for γγ and ignored for ZZ* and WW* (l.36 to l.40).
- Detector (SpinMC.tex l.45): "All MC samples are passed through a full simulation of the ATLAS detector based on GEANT4."
- H→γγ specifics (Hggspin2013.tex):
  - "The intrinsic width of the resonance is assumed to be negligible compared to the detector resolution for both spin hypotheses" (l.35 to l.36).
  - The signal mass model is a Crystal Ball plus a Gaussian (l.38 to l.41).
  - "The |cos θ*| distributions of the signal, for either spin state, are obtained from simulated samples." Spin-0 yields "are corrected for interference effects with the non-resonant diphoton background gg → γγ [Dixon:2003yb]" (Dixon and Siu, PRL 90, 252001). "No interference between the spin-2 particle and the diphoton continuum background is assumed, since there are no theoretical models that describe it." (l.43 to l.50)
  - The background comes from the data sidebands, with a fifth-order polynomial in m_γγ. The residual correlation of "0.6% for |cos θ*|<0.8 and 2% elsewhere" (from SHERPA) is taken as a systematic uncertainty (l.55 to l.69).
- H→ZZ* specifics (H4lspin2013.tex):
  - "The irreducible ZZ* background is estimated from Monte Carlo simulation, normalised to NLO calculations", and the reducible backgrounds come from control regions (l.26 to l.27).
  - A "±10%" uncertainty is put on the normalization of the high and low S/B mass regions "to take into account the experimental uncertainty on the mass of the Higgs boson" (l.71 to l.72).
  - An alternative "matrix-element-based discriminant", built from variables "corrected for detector acceptance and analysis selection effects", "yields results compatible with those obtained with the BDT", as described in ATLAS-CONF-2013-013 (l.78 to l.82).
- H→WW* specifics (Hwwspin2013.tex):
  - Normalization factors from control regions: Z/γ*+jets "0.92" (±8%), WW "1.08" (±10%), top "1.07" (±14%) (l.25 to l.30).
  - The WW extrapolation uncertainty is "±4.8%" (l.101).
  - BDT inputs were "found to be well described by simulation" (l.79).
- Systematics in the combination (Systematics.tex):
  - "the combined rejection significance is found to be degraded by less than 0.3σ when including all nuisance parameters in the fit with respect to fixing them at their nominal values" (l.13 to l.15).
  - The results are "insensitive to variations of the Higgs boson mass within the measured accuracy of about ±0.6 GeV" (l.7 to l.8).
  - Reweighting the qq̄ 2+ sample to the gluon-fusion p_T changes the combined 2+ rejection by "below 0.1σ" (l.25 to l.33).

**The tables, copied whole** (CombTables.tex; Exp. = expected, Obs. = observed; "assumed" names the hypothesis assumed true for the expected value):

Table 1, 0+ against 0−, H→ZZ* (l.1 to l.18):

| Channel | Exp. p_0(0+), 0− assumed | Exp. p_0(0−), 0+ assumed | Obs. p_0(0+) | Obs. p_0(0−) | CL_s(0−) |
|---|---|---|---|---|---|
| H→ZZ* | 1.5 · 10⁻³ | 3.7 · 10⁻³ | 0.31 | 0.015 | 0.022 |

Table 2, 0+ against 1+ (l.21 to l.41):

| Channel | Exp. p_0(0+), 1+ assumed | Exp. p_0(1+), 0+ assumed | Obs. p_0(0+) | Obs. p_0(1+) | CL_s(1+) |
|---|---|---|---|---|---|
| H→ZZ* | 4.6 · 10⁻³ | 1.6 · 10⁻³ | 0.55 | 1.0 · 10⁻³ | 2.0 · 10⁻³ |
| H→WW* | 0.11 | 0.08 | 0.70 | 0.02 | 0.08 |
| Combination | 2.7 · 10⁻³ | 4.7 · 10⁻⁴ | 0.62 | 1.2 · 10⁻⁴ | 3.0 · 10⁻⁴ |

Table 3, 0+ against 1− (l.44 to l.64):

| Channel | Exp. p_0(0+), 1− assumed | Exp. p_0(1−), 0+ assumed | Obs. p_0(0+) | Obs. p_0(1−) | CL_s(1−) |
|---|---|---|---|---|---|
| H→ZZ* | 0.9 · 10⁻³ | 3.8 · 10⁻³ | 0.15 | 0.051 | 0.060 |
| H→WW* | 0.06 | 0.02 | 0.66 | 0.006 | 0.017 |
| Combination | 1.4 · 10⁻³ | 3.6 · 10⁻⁴ | 0.33 | 1.8 · 10⁻³ | 2.7 · 10⁻³ |

Table 4, 0+ against 2+, by f_qq̄ and channel (l.70 to l.117):

| Channel | f_qq̄ | Exp. p_0(0+), 2+ assumed | Exp. p_0(2+), 0+ assumed | Obs. p_0(0+) | Obs. p_0(2+) | CL_s(2+) |
|---|---|---|---|---|---|---|
| H→γγ | 100% | 0.148 | 0.135 | 0.798 | 0.025 | 0.124 |
| H→γγ | 75% | 0.319 | 0.305 | 0.902 | 0.033 | 0.337 |
| H→γγ | 50% | 0.198 | 0.187 | 0.708 | 0.076 | 0.260 |
| H→γγ | 25% | 0.052 | 0.039 | 0.609 | 0.021 | 0.054 |
| H→γγ | 0% | 0.012 | 0.005 | 0.588 | 0.003 | 0.007 |
| H→ZZ* | 100% | 0.102 | 0.082 | 0.962 | 0.001 | 0.026 |
| H→ZZ* | 75% | 0.117 | 0.099 | 0.923 | 0.003 | 0.039 |
| H→ZZ* | 50% | 0.129 | 0.113 | 0.943 | 0.002 | 0.035 |
| H→ZZ* | 25% | 0.125 | 0.107 | 0.944 | 0.002 | 0.036 |
| H→ZZ* | 0% | 0.099 | 0.092 | 0.532 | 0.079 | 0.169 |
| H→WW* | 100% | 0.013 | 3.6 · 10⁻⁴ | 0.541 | 1.7 · 10⁻⁴ | 3.6 · 10⁻⁴ |
| H→WW* | 75% | 0.028 | 0.003 | 0.586 | 0.001 | 0.003 |
| H→WW* | 50% | 0.042 | 0.009 | 0.616 | 0.003 | 0.008 |
| H→WW* | 25% | 0.048 | 0.019 | 0.622 | 0.008 | 0.020 |
| H→WW* | 0% | 0.086 | 0.054 | 0.731 | 0.013 | 0.048 |

(The ZZ* block's header in the TeX reads "2+ assumed assumed", l.94.)

Table 5, 0+ against 2+, the three channels combined (l.120 to l.141):

| f_qq̄ | Exp. p_0(0+), 2+ assumed | Exp. p_0(2+), 0+ assumed | Obs. p_0(0+) | Obs. p_0(2+) | CL_s(2+) |
|---|---|---|---|---|---|
| 100% | 3.0 · 10⁻³ | 8.8 · 10⁻⁵ | 0.81 | 1.6 · 10⁻⁶ | 0.8 · 10⁻⁵ |
| 75% | 9.5 · 10⁻³ | 8.8 · 10⁻⁴ | 0.81 | 3.2 · 10⁻⁵ | 1.7 · 10⁻⁴ |
| 50% | 1.3 · 10⁻² | 2.7 · 10⁻³ | 0.84 | 8.6 · 10⁻⁵ | 5.3 · 10⁻⁴ |
| 25% | 6.4 · 10⁻³ | 2.1 · 10⁻³ | 0.80 | 0.9 · 10⁻⁴ | 4.6 · 10⁻⁴ |
| 0% | 2.1 · 10⁻³ | 5.5 · 10⁻⁴ | 0.63 | 1.5 · 10⁻⁴ | 4.2 · 10⁻⁴ |

**The confidence levels printed in the text** (Results.tex):
- 0−: "excluded at 97.8% CL" (l.29).
- 1+: "In the H→ZZ* channel, the 1+ hypothesis is excluded at 99.8% CL, while in the H→WW* channel, it is excluded at 92% CL. The combination excludes this hypothesis at 99.97% CL." (l.34 to l.36)
- 1−: "In the H→ZZ* channel, the 1− hypothesis is excluded at 94% CL. In the H→WW* channel, the 1− hypothesis is excluded at 98% CL. The combination excludes this hypothesis at 99.7% CL." (l.41 to l.42)
- 2+:
  - "The results from the H→γγ channel exclude a spin-2 particle produced via gluon fusion (f_qq̄ =0) at 99.3% CL." (l.48)
  - In H→ZZ* "a separation slightly above one standard deviation is expected" (l.51 to l.52).
  - For H→WW*: "The J^P=2+ hypothesis is excluded with a CL above 95%." (l.56)
  - Combined: "The observed exclusion of the J^P=2+ hypothesis in favour of the Standard Model J^P=0+ hypothesis exceeds 99.9% CL for all values of f_qq̄." (l.75 to l.76)

Reader's arithmetic, not the source's: each printed CL equals 1 − CL_s of the tables at the digits printed. For example, 1 − 0.022 = 0.978, 1 − 3.0 · 10⁻⁴ = 0.9997 and 1 − 0.007 = 0.993. The WW* 1− value is 1 − 0.017 = 0.983, which the text prints as "98%".

## 6. The numbers the rows ask about

| Number | What the source prints, with place | Mark |
|---|---|---|
| O-030's "H J = 0" | No value of J is measured. The paper's words are "The data are compatible with the Standard Model J^P=0+ quantum numbers" and "evidence for the spin-0 nature of the Higgs boson, with positive parity being strongly preferred" (abstract; Conclusions.tex l.13) | THROUGH A MODEL: the four specific alternatives of Ref. jhu1 are excluded against the simulated SM 0+ (sections 5 and 9) |
| The four exclusions | 0− 97.8%; 1+ 99.97%; 1− 99.7%; 2+_m above 99.9% for every f_qq̄ (Results.tex; Tables 1 to 5) | THROUGH A MODEL: Eqs. (1) to (3), simulated signal templates, BDTs trained on simulation, pseudo-experiments |
| "excluded at confidence levels above 97.8%" | abstract (main.tex l.38, l.70). The text gives 0− "at 97.8% CL" (Results.tex l.29) | THROUGH A MODEL |
| Selected events 14977 (γγ), 43 (4ℓ), 3615 (eνμν) | Hggspin2013.tex l.75; H4lspin2013.tex l.24; Hwwspin2013.tex l.37 | RAW: tallies after selection |
| Expected backgrounds and signals (about 14300 and 370; about 16 and 18; about 3300 and 170) | same places | THROUGH A MODEL: sidebands, simulation normalised to NLO, control-region factors |
| The mass 125.5 GeV | "assumed", from the companion Letter (Introduction.tex l.32) | Not measured in this paper; an input |
| Luminosities 20.7 fb⁻¹ and 4.6 fb⁻¹ | abstract; Introduction.tex l.17 to l.18 | Not derived in this paper (their determination is not described) |
| PDG 2026 node S126CP, "H SPIN AND CP PROPERTIES" | The Group lists this paper ("PL B726 120", DOI 10.1016/j.physletb.2013.08.026, technique "ATLS", comment "H --> gamma gamma, Z Z^* --> 4 lepton, W W^* --> lepton nu lepton nu") with an empty value text, used_in_average 0 and used_in_fit 0 (PDG database, measurement id 1102). The node has no 2026 summary value | The Group carries no number from this paper |

## 7. What is independent of what

- The three channels use different selected events (γγ, four leptons, eμ). They share the signal models (Ref. jhu1 with the JHU generator), the assumed mass of 125.5 GeV, and common systematic sources. "Systematic uncertainties on the energy scale of electrons and photons affect all three decay channels"; lepton uncertainties are common to ZZ* and WW* (Systematics.tex l.3 to l.6).
- The same 43 four-lepton events enter all four tests (0−, 1+, 1−, 2+), and the same 3615 eμ events enter the 1+, 1− and 2+ tests. The four exclusions are not independent of one another.
- Every expected p_0 comes from pseudo-experiments generated with "the numbers of signal and background events in each channel obtained from maximum likelihood fits to data" (Statistics.tex l.42 to l.43). They use the same data.
- The companion couplings Letter (ATLAScouplings) supplies the mass, the object definitions and the background simulation, from the same datasets. It is not an independent check of this paper.
- CMS (Phys. Rev. Lett. 110, 081803), cited at Introduction.tex l.7 to l.8, is a different experiment: "the SM scalar hypothesis is favoured over the pseudoscalar hypothesis at a confidence level (CL) above 95%". It was not read.

## 8. What the source does not say

- No bin contents of any distribution (|cos θ*|, the five angles, m_12, m_34, Δφ_ℓℓ, m_ℓℓ, BDT outputs). They are plotted only.
- No model-independent angular result. The paper never states a measured spin value; it states which specific models are excluded.
- No test of spin 0 with couplings other than those of the SM 0+ and the 0− of Ref. jhu1. No other spin-2 model than 2+_m ("Given the large number of possible spin-2 models, a specific one ... was chosen", SpinMC.tex l.11). No other 1± couplings than those of Table 1 of Ref. jhu1. No spin above 2. No mixture of parities.
- No confidence level for the Landau–Yang argument. The paper says only: "The spin-1 hypothesis is therefore strongly disfavoured by the observation of the H→γγ decay." (Introduction.tex l.6)
- No statement in the paper that the decaying particle is on-shell, nor about photon pairs misidentified as single photons, except "an on-shell spin-1 particle" in the Landau–Yang sentence (Introduction.tex l.5). The conditions quoted in census row CEN-0007's J_status_quote ("on-shell resonance", "two pairs of boosted photons") are the PDG listing's words, not this paper's.
- The two-photon channel is not used in the 1+ and 1− tests (Introduction.tex l.14 to l.15).

## 9. Answers to the questions in the task

**1. What did the detector register?**
- Proton–proton collisions at √s = 8 TeV (20.7 fb⁻¹) and, for four leptons only, 7 TeV (4.6 fb⁻¹).
- Selected events: 14977 diphoton events in 122 to 130 GeV (Section 4); 43 four-lepton events in 115 to 130 GeV (Section 5); 3615 eμ events with missing transverse momentum (Section 6).
- The registered quantities are photon and lepton momenta and directions, turned into |cos θ*| (Eq. (4)), the five four-lepton angles with m_12 and m_34, and Δφ_ℓℓ, m_ℓℓ, p_T^ℓℓ and m_T.
- The printed readings are the three tallies. The distributions are only plotted (Figs. 1 to 6).

**2. What does the paper conclude about the spin, and by which steps?** Its words: "The data thus provide evidence for the spin-0 nature of the Higgs boson, with positive parity being strongly preferred" (abstract). The steps:
- Build a binned likelihood per channel, Eq. (1), with signal templates from simulation for each J^P and the signal yields free.
- Form q, Eq. (2), between 0+ and each alternative.
- Get p_0 values from pseudo-experiments and form CL_s, Eq. (3).
- Read off the exclusions:
  - 0−, ZZ* only: CL_s 0.022, so 97.8%.
  - 1+, ZZ* and WW*: 99.97%.
  - 1−, ZZ* and WW*: 99.7%.
  - 2+_m, all three channels: above 99.9% for f_qq̄ = 0, 25, 50, 75 and 100% (Tables 1 to 5).
- Observed p_0(0+) values run from 0.15 to 0.962 (Tables 1 to 5): "compatible".

**3. Which premises carry each step?**
- The signal models are taken from theory, not measured. They are the amplitudes of Ref. jhu1, "consistent with Lorentz invariance, angular-momentum conservation, Bose symmetry and the unbroken symmetry of the SU(3) × SU(2) × U(1) gauge group", with the couplings of its Table 1. 2+_m is a "graviton-inspired tensor with minimal couplings to SM particles". The SM 0+ is one whose "Lagrangian structure and its couplings are fully determined".
- The production models: gluon fusion only for 0−; qq̄ only for 1± "since the Landau–Yang theorem also forbids the production of a spin-1 particle through the fusion of two on-shell gluons"; for 2+, f_qq̄ scanned from 0 to 100%.
- The generators: JHU, POWHEG and PYTHIA8, with p_T adjusted to HqT.
- The GEANT4 detector simulation.
- The interference correction of Dixon and Siu for spin 0 in γγ.
- The assumed single particle of 125.5 GeV and its negligible width.
- The theorem the paper names is "the Landau–Yang theorem" (Landau, Dokl. Akad. Nauk 60 (1948) 207; Yang, Phys. Rev. 77, 242). It is used twice: in the Introduction against spin 1 through the observed γγ decay, and in the 1± production model.

**4. Raw or through a model?** THROUGH A MODEL. Each exclusion compares the data with simulated templates of two specific hypotheses (Ref. jhu1's amplitudes, the chosen production mixtures, the generators and the detector simulation), through Eqs. (1) to (3). The paper offers no route to the spin that avoids such models.
- Its one other spin argument is the Landau–Yang theorem with the observed γγ decay. That is a theorem, not a measurement, and it gives no CL.
- The paper itself limits its claim to "some specific J^P =0−, 1+, 1−, 2+ models" (abstract) and "several specific alternative models" (Conclusions.tex l.4).
- Its claim of independence is about the coupling strengths only: the exclusion "holds independently of the assumptions on the coupling strengths to the Standard Model particles and in the case of the J^P=2+ model, of the relative fractions of gluon–fusion and quark–antiquark production" (abstract).

**5. What the paper does not show that the row says or implies.**

| Inventory row O-030 / census CEN-0007 | The paper |
|---|---|
| "The angular and kinematic distributions of H -> gamma gamma, H -> ZZ* -> 4 leptons and H -> WW* -> e nu mu nu decays ... were measured and compared, by likelihood ratios" | Matches the method: Eqs. (1) and (2); the three channels. The distributions are plotted, not printed. The comparison is with simulated templates of specific models |
| "H J = 0" | No J value is measured. The paper finds the data "compatible" with SM 0+ and excludes four specific alternatives (0−, 1+, 1−, 2+_m). Its own word for the result is "evidence" (title, abstract, Conclusions.tex l.13). Other spin-2 models, other couplings and spins above 2 are not tested |
| "THROUGH A MODEL: 'Landau-Yang theorem with the observed H -> gamma gamma decay'" | The paper names the theorem in the Introduction: spin 1 "strongly disfavoured", with no CL. Its printed 1± exclusions (99.97%, 99.7%) do not use the γγ channel; they use ZZ* and WW*. But the 1± production model itself rests on the theorem: "only the quark–antiquark annihilation production process is considered, since the Landau–Yang theorem also forbids the production of a spin-1 particle through the fusion of two on-shell gluons" (SpinMC.tex l.9 to l.10). So the census's "partial" free route for spin 1 (J_qed_free_route: "1+, 1- in H -> ZZ* and WW*, without the photon argument") still passes through the theorem, by way of the production model |
| "and 'Standard Model 0+ matrix elements and production model'" | The paper's SM 0+ is simulated with JHU (ZZ*) or POWHEG (γγ, WW*) plus PYTHIA8, by gluon fusion, with p_T adjusted to HqT. The paper does not use the phrase "matrix elements" for it; "matrix-element-based discriminant" appears only for the alternative ZZ* analysis (H4lspin2013.tex l.80). The alternatives are modelled too (Ref. jhu1), not only the 0+ |
| census J_status_quote: "This argument relies on the assumptions that the decaying particle is an on-shell resonance and that the decay products are indeed two photons rather than two pairs of boosted photons" | Not in this paper; it is the PDG listing's text ("rpp2026-list-higgs-boson.pdf"). The paper says "an on-shell spin-1 particle" only |
| census J_ew_premise: "Standard Model 0+ matrix elements and production model for H -> ZZ* -> 4 leptons and H -> WW* -> l nu l nu (the electroweak decay couplings)" | The paper does not call them electroweak decay couplings. It says the SM "Lagrangian structure and its couplings are fully determined" and that the alternatives' couplings come from Table 1 of Ref. jhu1 |
| census: "the 2+ exclusion combines all three channels including gamma gamma" | Agrees (Table 5). Each channel alone is also printed (Table 4). WW* alone excludes 2+ "with a CL above 95%" at every f_qq̄, and ZZ* alone has CL_s from 0.026 to 0.169 |

## 10. Not read

- The journal version, Phys. Lett. B 726, 120 (2013). Only arXiv v1 was read.
- The nine figure files (`figure_1.pdf` to `figure_9.pdf`). Their captions were read; no text or points were extracted from them.
- The author list, `acknowledgements.tex`, `CombAppendix.tex` (not built by `main.tex`), and `main_original.tex`, `main_final.tex`, `main_ATLASnote.tex`, `main_couplings.tex` and `resultcommands.tex` (other drafts in the tar, not built).
- The cited works: Gao et al. (Ref. jhu1); Landau 1948; Yang 1950; the companion couplings Letter; ATLAS-CONF-2013-013, -029 and the WW conference note; CMS PRL 110, 081803; Dixon and Siu.

## 11. Files read from `extracted\` (sha256)

main.tex b4fec5c7d7b86ece1d87b3d6151742101aad5d861c7c4922a1cad431663717a1; Introduction.tex bd72bdcda9427f06c6a970d4ec23db5254bd91462c500d02853f875625dd2deb; SpinMC.tex 3451630037d1b86e21a56236b4d231cf784d7b4249e03af4ce2b300e78bea3f6; Statistics.tex 7e87cd327f1dcb98d3f5ed1fafd090f8426746c30d26f09dca482d005c47007d; Hggspin2013.tex 3e090d3265b3ba27393adab506c7105b89484743a2b621fc6c36132d5b4b6e7f; H4lspin2013.tex d8a2dc3def330dda631607190e9ae5cd2af48081539bed389cd1268cf6f97460; Hwwspin2013.tex 3cf6c9ead27b18fda95a9f21524d750257341d226fdc9af9f358a8a3a328fd1c; Results.tex c7c6f127d895a6561a6f24aada6c4b78b74a8d7a5532ed51227df681b49b3d11; Systematics.tex 452a3daa39f563c86c57cf30fe8fe5e98a6ed3a4dc419f5a44188868a11c24a0; Conclusions.tex 3ad5fdd739b5911bb0359c70d97de6892db642119850ff840c2e12a1ff37b4bb; CombTables.tex cb75ab7c58e82184483bcc5d1d8db7737993c2457b3350c3ac050f7bff9fd28f; macro.tex 23897d2867a9971d7ba12d0b81d2d1290c1d6a2ca5b5d3ab787f74ee251c5510; main.bbl 176cabe91e900a909adca3aa7a66fe81cb90d0438993a003e1edc7b93827209f.

Nothing in the untrusted folder was run. The scripts used for both readings are in `fixing\readings\scripts_atlas_delco\`.
