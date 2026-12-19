# Reading: UA1 1989, W and Z production and decay (short name ua1_1989)

Written by Claude (a reader for the lead), 18 December 2026. Every quotation is the source's, from the text layer of a scanned PDF; every number is copied at the digits the text layer gives. Where the scan garbles a character, the garbled form is shown and the reading is marked.

## The source

- UA1 Collaboration (C. Albajar and others), "Studies of intermediate vector boson production and decay in UA1 at the CERN proton-antiproton collider", Z. Phys. C ("Particles and Fields" [SOURCE TERM: the journal's name]) 44, 15-61 (1989). Received 29 November 1988, revised 6 July 1989.
- DOI: 10.1007/BF01548582 (from the PDG 2026 database, table `pdgreference`, id 84; INSPIRE 267170). No arXiv identifier (1989).

## How read

- File: `LEAN\patterns\quarks\evidence\census-ed3\raw\S043_ua1_albajar1989_ZPhysC44_15.pdf`, fetched by earlier work. Copied, not fetched again, on 2026-12-19T03:53:58Z (UTC; 18 December local) to `fixing\readings\source_ua1_1989_untrusted\S043_ua1_albajar1989_ZPhysC44_15.pdf`. sha256 baa39a205b6e48ea2efd8602659099311412097365ea5f9973f42af3964d68da (the same as the original).
- Text layers made with pdftotext in the same folder: `ua1_1989_plain.txt` (178,235 characters, sha256 137122ae6392e21de1a308475d51fc85a096363ff60d36d7e7f979ec659aac68) and `ua1_1989_layout.txt` (sha256 dcc0913f37d23f2638a3e22f0361d0450d94f96f7af646ae20a0188772656f6d).
- The PDF is a scan with an OCR text layer. Greek letters and the sign "±" are often garbled ("_+", "4-", "+", "-+"). Figures can be read only through the text printed inside them. Every number below that matters to the questions was checked in both text layers.
- Read: all of it, pages 15 to 61, Sections 1 to 10, the tables, the figure captions and the references.

## What was done

- UA1 detector at the CERN proton-antiproton collider: central drift chamber in a 0.7 T dipole (p. 17), lead/scintillator electromagnetic calorimeters, iron/scintillator hadron calorimeter, muon drift chambers, limited streamer tubes from 1984 (Section 2).
- Data: 1982 and 1983 at √s = 0.546 TeV, 1984 and 1985 at √s = 0.630 TeV; "The integrated luminosity is known to _+8%" (Section 4, p. 27).
- W and Z decays to electrons, muons and taus selected by isolated high-transverse-momentum leptons and missing transverse energy (Section 4, Tables 3 to 8).
- Monte Carlo: ISAJET; "The coupling of the W to fermions is described by a pure V-A current, while the Z has the appropriate mix of axial and vector couplings." (Section 3, p. 26); and a "randomized W decay" technique: "A random ( V - A ) decay of a W is then generated and superimposed on the event" (p. 26). Acceptance and resolution corrections are ratios of generated to selected Monte Carlo events (Fig. 15; p. 28: "Wevents are weighted for overall efficiency according to this curve when they are used in any physics distribution").
- The W longitudinal momentum needs the neutrino's longitudinal momentum, which is not measured: "it can be calculated by imposing the W mass on the lepton-neutrino system" (Section 6.1, p. 41); the two-fold ambiguity (about 50% of events) is resolved by choosing "the p~ solution with the minimal total energy imbalance in the event" (p. 41).

## What an instrument registered

Text layer of a scan; digits checked in both extractions.

- Event samples, Table 10 (p. 37): W→eν 59 events (0.546 TeV) and 240 (0.630 TeV); W→μν 10 and 57; Z→e⁺e⁻ 4 and 29; Z→μ⁺μ⁻ 4 and 15; W→τν 32 (both energies). Caption: "In total 398 W and 52 Z events were detected". Integrated luminosity at 0.630 TeV for the W→eν sample: "619 n b - 1" (p. 28).
- For the W spin reading (Section 7.3 i, p. 53): W→eν events with "pW < 15 GeV/c" and "a well determined lepton charge (momentum error A p < p/2)". The number of these events is not printed in the text. The text inside Fig. 48 reads "I/+9 W---~ev Events", possibly "149"; this cannot be confirmed from the text layer. The section does not say which √s the events come from.
- The angle: "(0" is the angle between the electron and the proton direction, or the positron and the antiproton direction in the W rest frame)." (p. 53, below eq. 7.9). Q is the W charge, from the curvature of the lepton track.
- The distribution of Q·cos θ* is shown only as Fig. 48 (p. 53). Its bin values are not printed and cannot be read from the text layer (axis 0 to 0.30; Q cos θ* from -0.8 to 0.8).
- For the Z (Section 7.3 ii, p. 54): Fig. 49, "Decay angular distribution of Z's (electron and muon decay modes combined, 33 events)", from "21Z~ee and 12Z~#/~" (21 Z→ee and 12 Z→μμ), pT^Z < 15 GeV/c, lepton charges well measured.

## What came through a model

- **The W angular distribution, Fig. 48:** "corrected for background, acceptance, resolution and the bias introduced in choosing one of the two solutions for p~ (Sect. 6.1) [41]" (p. 53). The corrections come from the Monte Carlo built on a pure V−A W decay (Section 3). The W rest frame itself needs the neutrino longitudinal momentum obtained by imposing the W mass (Section 6.1).
- **⟨Q·cos θ*⟩ = 0.43 ± 0.07** (p. 53; the text layer prints "0.43 +0.07" in both extractions; the sign is read as ±, as the scan renders ± in many forms). It is the mean of the corrected distribution: THROUGH A MODEL (Monte Carlo corrections with V−A decays; the W mass imposed to reach the W rest frame).
- **Expectations, all THROUGH A MODEL (theory taken, not measured here):**
  - Eq. (7.9): "dN/d(cos 0 " ) = (1 + cos 0*)2." for W's "produced in Drell-Yan valence quark annihilation", "due to the pure V-A coupling of the charged currents. At low PT the W's are produced fully polarized along the beam direction." (p. 53).
  - Eq. (7.10), from reference [78] (M. Jacob, Nuovo Cimento 9 (1958) 826): "<Q .cos 0"> = ( ( 2 ) <#>)/(J(J+ 1)) for J>0" and "=0 for J--0", i.e. ⟨Q·cos θ*⟩ = ⟨λ⟩⟨μ⟩/(J(J+1)) for J > 0 and = 0 for J = 0, "where/~ and 2 are the global helicities of the production system (u, d) and the decay system (e v), respectively." (p. 53).
  - "A value of 0.5 is expected for a W of spin 1 where initial and final fermion states are fully polarised ( < 2 ) = </~)= + 1) and there is no sea-sea contribution. A value of 0.46 4-0.02 is expected taking into account a sea-sea contribution as indicated in Fig. 48." (p. 53): 0.5, and 0.46 ± 0.02.
  - The sea-sea contribution "is expected to be at a 2-4% level at our CMS energy (depending on the choice of the structure functions) [41]" (p. 53; the layout text has "2-" and "4%" across a line break; the plain text runs them together as "24%").
  - Transverse-momentum effect: "(assuming vector gluons of course) ... we estimate by a Monte Carlo procedure that the expected range of variation <Q.cos0*> is from 0.42 to 0.48 [43]." (pp. 53-54).
- **The Z angular distribution:** eq. (7.11) "dN/d cos 0* ~(1 +2.k-cos 0* +cos 2 0")," (p. 54): the form 1 + 2k cos θ* + cos²θ* is taken as the parametrisation, not tested. "We obtain k--0.06 ___0.24" (read as k = 0.06 ± 0.24; Fig. 50 prints "k :0.06 _*0.2~."), giving "sin z 0w of 0.24_ 02o4" with "+0 05" above it (read as sin²θ_W = 0.24 +0.05 −0.04; the minus digits are uncertain in the scan), using the EHLQ1 structure functions. THROUGH A MODEL.
- **Gluon spin test, Section 6.4 (pp. 47-48):** W→eν with pT^W > 7 GeV/c, 121 W's, of which 111 have no second jet above 5 GeV; Gottfried-Jackson frame (Fig. 38). Fits of eq. (6.3) give "Ao =-0.19_+0.32(z2/d.o.f.=0.75)" (vector gluon corrections) and "Ao=0.70 4-0.35 (z2/d.o.f. = 3.75)" (scalar gluon corrections); A₂ = "0.08 4-0.60"; A₀ − A₂ = "--0.27 _+0.68" (expected 0.0) and "+0.62 4-0.69" (expected 2.0). Conclusion: "a scalar gluon is excluded at a 2a level" and "at a 4 a level" from A₀ alone. Each set of corrections is computed under one gluon-spin hypothesis. THROUGH A MODEL. This test is about the gluon, not the W.
- **Other model-derived numbers (not asked by the map):** M_W(eν) = 82.7 ± 1.0 ± 2.7 GeV/c² (eq. 7.2, a fit of Monte Carlo transverse-mass templates with Γ_W fixed at 2.8 GeV/c²); M_Z(ee) = 93.1 ± 1.0 ± 3.1 GeV/c² (eq. 7.6, a Breit-Wigner fit with width fixed at 2.8 GeV/c²; the PDG database lists this as "93.1 +-1.0 +-3.0"); Γ_W < 5.4 GeV/c² and Γ_Z < 5.2 GeV/c² at 90% C.L. (Table 14); R = 9.1 +1.7 −1.2 (eq. 5.7, garbled as "9.1 +_1.271""); "exclude N~>5.7 at 90% C.L." for UA1 and UA2 combined (p. 40). The paper says the transverse-mass template depends on "the Wspin state" (Section 7.1, p. 50).

## The numbers the map asks about

Row O-029 (the spins of the W and the Z), entries OBS-088 and INT-029 (the Z invisible width):

| Number | Value as printed (text layer) | Place | Kind |
|---|---|---|---|
| Events in the W spin reading | not printed in the text; Fig. 48 label "I/+9" (possibly 149, unconfirmed) | Fig. 48, p. 53 | RAW, but not given |
| Angle θ* | electron/proton or positron/antiproton direction, W rest frame | p. 53 | definition |
| ⟨Q·cos θ*⟩ | "0.43 +0.07" (read 0.43 ± 0.07) | p. 53 | THROUGH A MODEL: Monte Carlo corrections with V−A decays; W mass imposed to reach the W rest frame |
| Expected, spin 1, fully polarised, no sea-sea | "0.5" | p. 53, eq. 7.10 | THROUGH A MODEL: eq. 7.10 and V−A helicities ±1 (theory) |
| Expected with sea-sea | "0.46 4-0.02" (0.46 ± 0.02) | p. 53 | THROUGH A MODEL: plus structure functions |
| Expected range with W transverse momentum | "from 0.42 to 0.48" | pp. 53-54 | THROUGH A MODEL: Monte Carlo, vector gluons assumed |
| Spin 0 | "=0 for J--0" | eq. 7.10 | THROUGH A MODEL (eq. 7.10) |
| Z angular parameter k | "k--0.06 ___0.24" (read k = 0.06 ± 0.24), 33 events | p. 54 | THROUGH A MODEL: 1 + 2k cos θ* + cos²θ* assumed |
| Z invisible width | not in this paper | n/a | n/a |

Reader's arithmetic on eq. (7.10), not printed in the source: since |⟨λ⟩⟨μ⟩| ≤ 1, eq. (7.10) gives at most 1/2 for J = 1, 1/6 = 0.1666… for J = 2 and 1/12 for J = 3. The value 0.43 ± 0.07 lies (0.43 − 1/6)/0.07 = 3.76 standard deviations above the J = 2 maximum and 6.14 above the J = 0 value. These differences hold only under eq. (7.10) and its helicity premises.

## What is independent of what

- ⟨Q·cos θ*⟩ and the V−A expectation (7.9) are not independent: the acceptance and resolution corrections applied to Fig. 48 come from a Monte Carlo that generates W decays as pure V−A (Section 3, p. 26). The paper does not show the uncorrected distribution or a correction computed under another spin or coupling.
- The same W→eν sample feeds the W mass, the x_W and Q·x_W distributions (Section 6.1), the transverse-momentum spectrum and the spin reading. The neutrino longitudinal momentum used for the W rest frame comes from imposing the W mass.
- The Z angular distribution (33 events) is used for k and sin²θ_W. The paper says it "provides a determination of sinE0 w which is totally independent of the W and Z masses" (p. 54).

## What the source does not say

- No sentence concludes in so many words that the W has spin 1. Its words: "There is agreement with the (1 + cos 0")2 behaviour expected for pure V - A coupling." (p. 53), and (Introduction, p. 16) "The W ~ ev decay angular distribution was found to be consistent with the predictions of the V--A Standard Model [10, 11]."
- No measurement of the helicities ⟨λ⟩, ⟨μ⟩. They are taken from "the pure V-A coupling of the charged currents".
- No expected value for J ≥ 2, and no comparison of V−A with another coupling (for example V+A) on ⟨Q·cos θ*⟩.
- The number of events in the spin reading, the √s split and the bin contents of Fig. 48 are not in the text.
- Nothing measured about the Z's spin. The Z angular form 1 + 2k cos θ* + cos²θ* is assumed (eq. 7.11); no coefficient of cos²θ* is fitted and no spin statement is made.
- No Z invisible width. The paper gives only the bound on the number of light neutrino types through R (Section 5.4) and refers to [17, 57].

## Answers to the questions in the task

1. **What was registered for the W spin?** W→eν events with pT^W < 15 GeV/c and a well-measured lepton charge (Δp < p/2). For each, the W charge Q and the angle θ* between the electron and the proton (or the positron and the antiproton) in the W rest frame. The rest frame is reached by imposing the W mass on the lepton-neutrino system (Section 7.3 i, p. 53; Section 6.1, p. 41). The text does not give how many events there were.
2. **What does the paper print?** The corrected distribution, as Fig. 48 only. ⟨Q·cos θ*⟩ = 0.43 ± 0.07 (text layer "0.43 +0.07"), against 0.5 for "a W of spin 1 where initial and final fermion states are fully polarised" with no sea-sea contribution, 0.46 ± 0.02 with the sea-sea contribution, and an expected range 0.42 to 0.48 once W transverse momentum is included (p. 53). Its conclusion, in its own words: "There is agreement with the (1 + cos 0")2 behaviour expected for pure V - A coupling."
3. **Which premises carry the step to "spin 1"?** These are all taken from theory, none measured in the paper:
   - eq. (7.10) from Jacob [78];
   - fully polarised initial and final fermions, ⟨λ⟩ = ⟨μ⟩ = ±1, "due to the pure V-A coupling of the charged currents";
   - production by valence quark-antiquark annihilation with W's "produced fully polarized along the beam direction";
   - a 2-4% sea-sea fraction from structure functions;
   - vector gluons for the 0.42-0.48 range;
   - Monte Carlo corrections built on V−A decays.
4. **The Z's spin?** Nothing measured. The Z angular distribution (33 events) is fitted with the form 1 + 2k cos θ* + cos²θ* taken as given, and serves only for k = 0.06 ± 0.24 and sin²θ_W (Section 7.3 ii, p. 54).

## Not read

Nothing of the paper was left out. Figures could be read only through their captions and the text printed inside them (no rendering of the scan). The cited references were not read, in particular [78] (Jacob 1958, the source of eq. 7.10), [41] (Stubenrauch thesis, the corrections and the sea-sea estimate) and [43] (Tscheslog thesis, the 0.42-0.48 range).
