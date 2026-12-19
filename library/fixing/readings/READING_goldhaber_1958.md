# Reading: Goldhaber, Grodzins and Sunyar 1958, "Helicity of Neutrinos"

18 December 2026. A Claude reader, one pass, under `fixing\BRIEF_source_reading.md`. Inventory row: O-036 (`OBSERVATIONS_ON_FILE_v0.1.md`, section 1B). The fixing map does not name this source.

## The source

- M. Goldhaber, L. Grodzins, and A. W. Sunyar, "Helicity of Neutrinos*", Letter to the Editor, Phys. Rev. 109, 1015-1017 (1958). Brookhaven National Laboratory, Upton, New York. "(Received December 11, 1957)". Footnote *: "Work performed under the auspices of the U. S. Atomic Energy Commission."
- DOI 10.1103/PhysRev.109.1015. The DOI is not printed on the scan; it is taken from the census source list (`census-ed3\measured_sources.csv`, row S001).
- The letter starts in the right column of p. 1015 (below the end of L. Grodzins's preceding Letter) and ends at the top of the right column of p. 1017 (above R. K. Nesbet's Letter).

## How read

- File: `readings\source_goldhaber_1958_untrusted\S001_goldhaber1958_PhysRev109_1015.pdf`, copied on 2026-12-18 19:53 PST (2026-12-19T03:53:51Z) from `LEAN\patterns\quarks\evidence\census-ed3\raw\` (same name). sha256 `ab9f7c0427c430e179653bd5d86efc6e305e5ee5e71ce3c5de7e507e0fa7a4d1`, equal to the census MANIFEST line 40. 286183 bytes; file time 2026-11-30 11:49:36 -0800. The census source list says it was fetched from `https://www.e15.ph.tum.de/fileadmin/downloads/teaching/kerne_teilchen/14ss/20140522_goldhaberPhysRev.109.pdf`. Nothing was fetched again.
- The PDF holds 3 pages, each a bitonal JBIG2 scan of 4938 × 6686 pixels with an OCR text layer.
- Text layer: `derived_pdftotext_layout.txt` (sha256 `a09f84c7…756f`) and `derived_pdftotext_raw.txt` (14069 bytes, sha256 `c63081bc…94c7`). **The text layer of p. 1016 is unusable at the key numbers**: the left column is broken into fragments, and the right column loses "Nine", the number of runs, the exponent of the total, and the whole value of δ (the layer prints "3)&10'", "In 6 ' '", "an effect 8= E"). The layer prints γ as "p", ± as "&", and loses most exponents.
- **Therefore the letter was read from the page images.** The brief says PDF pages cannot be turned into images here; the Windows built-in PDF renderer (Windows.Data.Pdf, called from PowerShell) can do it. Script: `readings\scripts_goldhaber_dennison\render_pdf.ps1` (it reads the PDF as a document; nothing in it is executed). Images, in the source folder (the three pages at 3200 × 4141 px, and the right column of p. 1016 at higher zoom to check the digits of δ, the runs and the total), with their sha256:
  - `derived_render_p0001_r1.png` `3d93ac3e0817345eb566df68f985a6b6a7ca9a80fcef550c606794a6a6d48a03`
  - `derived_render_p0002_r1.png` `6d08e20ccde2ccec5e5a0bf0628ebb033620b398b719c810020d8c693bde5613`
  - `derived_render_p0003_r1.png` `67f1d7671f96b3a2af3664d269d62885b16b7fbe13687f528bcbb96647c80fcb`
  - `derived_zoom_p0002_r1.png` `aee90aa71f52dc9a39bf46895f2270a487efcb85a68312c8807694f12881bdbb`
- Read: the whole letter, every line, with its footnotes 1 to 10, footnote 3's formula, the note added in proof, Fig. 1 and its caption, Fig. 2 and its caption. **Full text.** The two figures are read as pictures: their curves are not digitized.

## What was done

- The idea (p. 1015, right column): "take a nucleus A (spin I=0) which decays by allowed orbital electron capture, to an excited state of a nucleus B(I=1), from which a γ ray is emitted to the ground state of B(I=0). The conditions necessary for resonant scattering are best fulfilled for those γ rays which are emitted opposite to the neutrino, which have an energy comparable to that of the neutrino, and which are emitted before the recoil energy is lost. Since the orbital electrons captured by a nucleus are almost entirely s electrons (K, L_I, ··· electrons of spin S=½), the substates of the daughter nucleus B, formed when a neutrino is emitted in the Z direction, are m=−1, 0 if the neutrino has positive helicity, and m=+1, 0 if the neutrino has negative helicity. In either case, the helicity of the γ ray emitted in the (−Z) direction is the same as that of the neutrino. Thus, a measurement of the circular polarization of the γ rays which are resonant-scattered by the nucleus B, yields directly the helicity of the neutrino, if one assumes only the well-established conservation laws of momentum and angular momentum." (pp. 1015-1016, left column of p. 1016)
- The nuclei (p. 1016, left): "₆₃Eu¹⁵²ᵐ(9.3 hr). It probably has spin 0 and odd parity.¹ It decays to an excited state of ₆₂Sm¹⁵²(1−) with emission of neutrinos which have an energy of 840 kev in the most prominent case of K-electron capture. This is followed by an E1 γ-ray transition of 960 kev to the ground state (0+). The excited state has a mean life of (3±1)×10⁻¹⁴ sec, as determined by Grodzins.¹"
- The arrangement (p. 1016, left, and Fig. 1): "The Eu¹⁵²ᵐ source is inserted inside an electromagnet which is alternately (every three minutes) magnetized in the up or down direction. The γ rays which pass through the magnet are resonant-scattered from a Sm₂O₃ scatterer (26.8% Sm¹⁵²), and detected in a 2-in.×3½-in. cylindrical NaI(Tl) scintillation counter. The photomultiplier (RCA 6342) is magnetically shielded by an iron cylinder and a mu-metal shield." Fig. 1 labels: "Eu¹⁵²ᵐ SOURCE", "ANALYZING MAGNET", "Pb" (a cone between magnet and detector), "Sm₂ O₃ SCATTERER" (a ring around the detector), "Fe + Pb SHIELD", "2"×3½" NaI (Tℓ)", "RCA 6342", "Mu METAL SHIELD", "SCALE 1"". Caption: "FIG. 1. Experimental arrangement for analyzing circular polarization of resonant scattered γ-rays. Weight of Sm₂O₃ scatterer: 1850 grams."
- Checks of the shield (p. 1016, right): "The effectiveness of this magnetic shield was demonstrated by check experiments with a Cs¹³⁷ γ-ray source in a manner similar to that described previously.² No significant effect of magnetic field [SOURCE TERM] reversal on the photomultiplier output was noticed when two narrow acceptance channels were set on the steeply sloping low- and high-energy wings of the 661-kev photopeak, respectively."
- The source and the runs (p. 1016, right): "The source was produced by bombarding ~10 mg of Eu₂O₃ in the Brookhaven reactor. In typical runs the intensity varied from 50–100 mC. Nine runs varying in length from 3 to 9 hours were carried out. The scattered radiation is shown in Fig. 2. It contains both γ rays emitted from the 960-kev state (960 and 840 kev). Counts were accumulated simultaneously in 3 channels A, B, and C as shown in Fig. 2. A cycle of field [SOURCE TERM] reversals was used such that the decay corrections were negligible."
- Check of the magnet's sign (p. 1017, left): "The magnet response was tested with the bremsstrahlung from a Sr⁹⁰+Y⁹⁰ source, for which the helicity is negative,² σ_γ·p̂_γ=−1. Eu¹⁵²ᵐ runs were made with both solid and dissolved sources (HCl solution), and both gave similar results."

## What an instrument registered

The instrument: the NaI(Tl) crystal and photomultiplier, sorting pulses by height into three channels A, B, C, with the magnet reversed every three minutes. N₊ and N₋ are, in the letter's words, "the counting rate with the magnetic field [SOURCE TERM] pointing up" and "the counting rate with the field [SOURCE TERM] pointing down" (p. 1016, right).

| Reading | As printed | Place |
|---|---|---|
| Total in channel B | "In channel B, which bracketed the photopeaks, a total of ~3×10⁶ counts were accumulated." | p. 1016, right |
| The effect in channel B, 6 runs | "In 6 runs carried out in the arrangement shown in Fig. 1, an effect δ=(N₋−N₊)/½(N₋+N₊)=+0.017±0.003 was found in channel B after the nonresonant background had been subtracted." | p. 1016, right |
| Channel C | "No effects of field [SOURCE TERM] reversal or decay were noticed in channel C." | p. 1016, right |
| Channel A | "Channel A exhibited a possible small magnetic field [SOURCE TERM] effect which was less than one-tenth of that observed in channel B." | p. 1016, right |
| Shorter magnet, 3 runs | "3 runs were carried out with a shorter magnet of length 3½ in. with the source on top of the magnet. In this case also a negative helicity was found, the circular polarization being (66±15%)." The δ of these 3 runs is not printed. | p. 1017, left |
| Cs¹³⁷ check | no number printed ("No significant effect", quoted above) | p. 1016, right |
| Sr⁹⁰+Y⁹⁰ check | no number printed | p. 1017, left |
| Fig. 2 | "Resonant-scattered γ rays of Eu¹⁵²ᵐ. Upper curve is taken with arrangement shown in Fig. 1 with unmagnetized iron. Lower curve shows nonresonant background (including natural background)." Axes: "COUNTS / MINUTE" (logarithmic, 10 to 10³) against "PULSE HEIGHT IN VOLTS" (18 to 36). Peaks labelled "840 kev" and "960 kev"; the windows A, B, C drawn at the foot; an inset level diagram of "Sm¹⁵²" with "960 kev" and "122 kev". The points are not tabulated. | p. 1016, right |

- δ is the only number of the letter that is a ratio of readings. It is RAW as a ratio of the two rates, with one step applied: the nonresonant background is subtracted. How the background was measured for the δ runs is not said in this letter; Fig. 2's lower curve "shows nonresonant background (including natural background)".
- N₊ and N₋ themselves are not printed, nor the background rate, nor the number of events per run.

## What came through a model

1. **The effect expected for fully polarized γ rays** (p. 1017, left): "The effective path length of the 960-kev γ ray in the magnet was somewhat uncertain, partly because of the extent of the source and partly because of a lack of knowledge of the field [SOURCE TERM] distribution in the return path. We estimate that the average path is equivalent to 3±0.3 mean free paths in fully magnetized iron. From this we expect an effect of δ=±0.025 with an accuracy of 10%, if the 960-kev γ rays are 100% circularly polarized, with the − sign corresponding to positive helicity (spin parallel to their direction of propagation) and the + sign to negative helicity." The relation that turns "3±0.3 mean free paths" into "±0.025" is not printed in this letter; the method is "described previously" (footnote 2: Goldhaber, Grodzins, and Sunyar, Phys. Rev. 106, 826 (1957)). Taken from elsewhere, with an estimate.
2. **The γ rays' polarization and its sign** (p. 1017, left): "Thus we find that in our case the γ rays are (68±14%) circularly polarized, and that their helicity is negative." Obtained from δ = +0.017±0.003 and item 1. The division is not printed.
3. **The 3 short-magnet runs**: "(66±15%)" and "negative helicity". Neither their δ nor the expected δ of the shorter magnet is printed.
4. **The reduction to about 75%** (p. 1017, left): "From the energy of the neutrinos emitted, the width of the γ-ray line, and the fact that the circular polarization varies with the direction of emission of the γ ray relative to the neutrino as cosθ, we calculate that a circular polarization, which in the ideal case discussed above would be 100%, would be reduced to ~75%. This should be further reduced to a slight extent because of the effect of thermal motion and because some γ rays are emitted after the recoil has changed momentum." The calculation is not printed; the further reduction has no number.
5. **The neutrino's helicity** (p. 1017, left): "Thus our result seems compatible with spin 0− for Eu¹⁵²ᵐ, and 100% negative helicity of the neutrinos emitted in orbital electron capture.³" And at the head (p. 1015): "If we assume the most plausible spin-parity assignment for this isomer compatible with its decay scheme,¹ 0−, we find that the neutrino is "left-handed," i.e., σ_ν·p̂_ν=−1 (negative helicity)."
6. **Other spin-parity assignments** (footnote 3, p. 1017): "It is worthwhile to inquire how our conclusions are affected if the less plausible spin-parity assignments of 1∓ are assumed for Eu¹⁵²ᵐ. For the case of a 1⁻ →(ε) 1⁻ →(γ) 0⁺ transition, J. Weneser (unpublished) finds σ_γ·p̂_γ = (σ_ν·p̂_ν)[½|G_GT|² ± √2|G_GT|·|G_F|] / (|G_GT|² + |G_F|²), where G_GT = M_GT C_GT and G_F = M_F C_F. This has been calculated on the simplifying assumption that the two-component neutrino theory and time-reversal invariance hold [see T. D. Lee and C. N. Yang, Phys. Rev. 105, 1671 (1957)]. For a neutrino helicity of −1 the photon helicity varies from +0.5 to −1.0, and for a neutrino helicity of +1 the photon helicity varies from −0.5 to +1.0. Considering the reduction factors discussed above, the experimentally found helicity of the γ rays is in agreement with the assumption of neutrinos of negative helicity, even if Eu¹⁵²ᵐ has spin-parity 1−. In the other very unlikely case of a 1+ assignment to Eu¹⁵²ᵐ, we could not at present draw a definite conclusion concerning the neutrino helicity."
7. **The weak-interaction remark** (p. 1017): "our result indicates that the Gamow-Teller interaction is axial vector (A) for positron emitters", taken "together with" results of other papers (footnotes 4 to 10). Not a reading of this letter.

The steps of item 5, and whether this letter measures each:

| Step | In this letter | Measured here or taken from elsewhere |
|---|---|---|
| Eu¹⁵²ᵐ spin and parity 0− | "probably has spin 0 and odd parity.¹"; "the most plausible spin-parity assignment ... compatible with its decay scheme,¹" | elsewhere: footnote 1, L. Grodzins, Phys. Rev. 109, 1015 (1958), the preceding Letter; an assignment, not a measurement |
| Sm¹⁵² levels 1− at 960 kev, 0+ ground, E1 γ, 840 kev neutrinos in K capture | stated | elsewhere (not cited for each item) |
| Mean life (3±1)×10⁻¹⁴ sec of the 1− level | "as determined by Grodzins.¹" | elsewhere (preceding Letter) |
| Captured electrons are s electrons of spin ½ | "almost entirely s electrons (K, L_I, ··· electrons of spin S=½)" | elsewhere (stated) |
| Resonant scattering selects γ rays emitted opposite to the neutrino | argued (p. 1015); not measured | argument |
| The γ ray's helicity equals the neutrino's | from "the well-established conservation laws of momentum and angular momentum" | argument from conservation, taken as given |
| The magnet's analyzing power and sign | estimate "3±0.3 mean free paths"; method of footnote 2; sign tested with Sr⁹⁰+Y⁹⁰ bremsstrahlung whose helicity is taken from footnote 2 | the sign test is done here (no number printed); the analyzing relation is taken from elsewhere |
| Reduction to ~75% | calculated from neutrino energy, line width, cosθ dependence | calculation, not printed |
| δ = +0.017±0.003 | measured here | measured |

## The numbers the map asks about

The fixing map names no number of this source. The inventory row O-036 gives "no number on file". The numbers the letter prints:

| Number | Place | Mark |
|---|---|---|
| ~3×10⁶ events in channel B | p. 1016, right | RAW |
| δ = +0.017±0.003 (6 runs, channel B, background subtracted) | p. 1016, right | RAW as a ratio of rates, after the background subtraction |
| expected δ = ±0.025, accuracy 10%, for 100% polarization | p. 1017, left | THROUGH A MODEL (estimated path 3±0.3 mean free paths; method of footnote 2) |
| (68±14%) circular polarization, negative helicity of the γ rays | p. 1017, left | THROUGH A MODEL (δ divided by the expected δ; sign from the magnet's calibration) |
| (66±15%), 3 runs, shorter magnet | p. 1017, left | THROUGH A MODEL (the same kind; its δ not printed) |
| ~75% expected for 100% neutrino helicity | p. 1017, left | THROUGH A MODEL (calculation not printed) |
| neutrino helicity σ_ν·p̂_ν = −1, "100% negative helicity" | pp. 1015, 1017 | THROUGH A MODEL (spin-parity 0− or 1− of Eu¹⁵²ᵐ, the decay scheme, the resonance selection, conservation of angular momentum and momentum, the magnet calibration) |
| (3±1)×10⁻¹⁴ sec | p. 1016, left | taken from the preceding Letter (Grodzins) |

## What is independent of what

- The 6-run δ (+0.017±0.003) and the 3-run polarization (66±15%) come from different runs with different magnets; they share the source type, the scatterer, the detector and every model step of item 5. Of the nine runs, 6 + 3 = 9.
- (68±14%) and the neutrino helicity are obtained from the same δ; one cannot test the other.
- The Sr⁹⁰+Y⁹⁰ and Cs¹³⁷ checks are separate runs; their results are stated without numbers.
- The mean life and the 0− assignment come from the preceding Letter, not from these runs.

## What the source does not say

- The neutrino's spin: no value is printed. The letter writes the helicity as σ_ν·p̂_ν = −1 and gives the captured electrons "spin S=½"; it states no number for the neutrino's spin and does not measure one.
- N₊, N₋, the background rate, the number of events per run, and the δ of the 3 short-magnet runs: not printed.
- How the nonresonant background under the δ runs was measured.
- The relation from "3±0.3 mean free paths" to δ = ±0.025, and the physics of the analyzing magnet: only "described previously" (footnote 2).
- The calculation giving ~75%, and the size of the further "slight" reduction.
- How the ±14% was formed.
- The antineutrino: "It would therefore seem desirable to apply the method described here to a β⁻ emitter in order to determine the helicity of the antineutrino." Not measured here.
- The channel edges A, B, C as numbers: drawn in Fig. 2 only.

## Answers to the questions in the task

1. **What an instrument registered.** A 2-in.×3½-in. NaI(Tl) "scintillation counter" registered γ rays from Eu¹⁵²ᵐ that had passed through an analyzing magnet (reversed every three minutes) and were resonant-scattered by 1850 grams of Sm₂O₃ (p. 1016, Fig. 1). The readings are the rates N₊, N₋ in channels A, B, C (not printed individually); printed are "~3×10⁶ counts" in channel B and δ = +0.017±0.003 in 6 runs (RAW, after background subtraction), with no effect in channel C and less than one-tenth of B's in A. Everything else (±0.025, 68±14%, 66±15%, ~75%, the neutrino's helicity) is obtained from these.
2. **What the paper concludes, and by which steps.** "we find that the neutrino is "left-handed," i.e., σ_ν·p̂_ν=−1 (negative helicity)" (p. 1015), "if we assume the most plausible spin-parity assignment ... 0−", and the result "seems compatible with spin 0− for Eu¹⁵²ᵐ, and 100% negative helicity" (p. 1017). Steps: δ → (68±14%) through the magnet's expected δ (an estimate and the method of footnote 2, sign checked with Sr⁹⁰+Y⁹⁰); γ helicity = neutrino helicity through the decay scheme (taken from the preceding Letter), the resonance selection (argued) and the conservation of angular momentum and momentum (taken as given); 68% compared with ~75% (calculated, not printed). For a 1+ assignment, no conclusion.
3. **RAW or through a model.** THROUGH A MODEL. The handedness of the neutrino passes through the decay scheme with the 0− (or 1−) assignment of Eu¹⁵²ᵐ, the resonance selection, conservation of angular momentum and momentum, and the magnet's calibration. Only δ (and the null readings of channels A and C) are RAW.
4. **What the paper does not show that our row says or implies.** See the next section.
5. **Digits.** δ, "Nine", "6 runs" and "~3×10⁶" stand only in the page image (the text layer lost them); they were read at two zooms. Checks against a second place: 0.017/0.025 = 17/25 = 0.68 (my arithmetic) matches the printed 68%; 6 + 3 = 9 runs matches "Nine runs"; combining 0.003/0.017 and 10% in quadrature gives 0.1379 of 0.68 (my arithmetic), against the printed 14 (the letter does not say how it combined them); "(3±1)×10⁻¹⁴ sec" stands also in Grodzins's preceding Letter on p. 1015 ("τ=(3±1)×10⁻¹⁴ sec"); the text layer's "(68&14%)", "(66&15%)", "3&0.3", "3=&0.025", "26.8%" agree with the image. Unclear in the text layer: the whole left column of p. 1016, the Fig. 1 caption, every γ ("p"), every ± ("&"), most exponents.

### Question 4: the inventory row and the paper, side by side

| Row O-036 says | The paper |
|---|---|
| "Goldhaber, Grodzins and Sunyar 1958: negative neutrino helicity in the sample." | Conditional: "If we assume the most plausible spin-parity assignment for this isomer compatible with its decay scheme,¹ 0−, we find that the neutrino is "left-handed,"" (p. 1015); "In the other very unlikely case of a 1+ assignment to Eu¹⁵²ᵐ, we could not at present draw a definite conclusion concerning the neutrino helicity." (footnote 3). No neutrino was registered: the instrument registered resonant-scattered γ rays. |
| "no number on file" | The letter prints δ = +0.017±0.003, ~3×10⁶ events, ±0.025, (68±14%), (66±15%), ~75%. |
| "THROUGH A MODEL: "Through a model of the europium-152 electron-capture and photon chain (IMPORT).'" | The letter also uses the magnet's analyzing relation (estimate "3±0.3 mean free paths", method of footnote 2), the sign test with Sr⁹⁰+Y⁹⁰ whose helicity is taken from footnote 2, the ~75% calculation, and "the well-established conservation laws of momentum and angular momentum". The row names only the decay chain. |
| The row stands among "Spins and handedness" (section 1B); the census lists the source for the neutrino's J with status "ASSUMED". | The letter measures the sign of the γ rays' circular polarization and infers the neutrino's helicity; it prints no value of the neutrino's spin. It does not measure the antineutrino (p. 1017). |

## Not read

- The end of L. Grodzins's preceding Letter (p. 1015, left column and top right) and the start of R. K. Nesbet's Letter (p. 1017, right) stand on the same pages; they were seen, not read as part of this reading, except the one line "τ=(3±1)×10⁻¹⁴ sec" used as a digit check.
- None of the cited papers (footnotes 1 to 10, Lee and Yang, Telegdi) was read, in particular not footnote 2 (the magnet method) nor footnote 1 (the 0− assignment and the mean life).
- The Particle Data Group database was not consulted: no value in this row is taken from the Group.
- The curves of Figs. 1 and 2 were not digitized.
