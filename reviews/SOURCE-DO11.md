# SOURCE-DO11: is the electric force on a 2e ion twice, or √2 times, the force on an e ion?

**State:** done, 6 December 2026, 09:44 to 09:56 PST (2026 Laptop, SOURCE-DO11). Three primary sources read. One of them (source 3) fixes the number of electrons removed independently of any force, and it gives ratio 2. Every number below is as printed. The full values are in `SOURCE-DO11_work\rows.json`, produced by `SOURCE-DO11_work\compute_do11.py` (exact fractions, 50-digit decimals). Values are displayed to 4 significant digits unless more are shown. The fetched texts are in `SOURCE-DO11_work\fetched\`.

**The question** (NOTES-OVERLAP section 3, item 2): take one source and one separation. Is the force on an ion of charge 2e equal to 2 times the force on an ion of charge e of the same species? Ratio 2 is a product of the charges (K_E's form, F6b). Ratio √2 = 1.414214 is a cross term of amplitudes (F3 at fixed profiles).

---

## Source 1. Millikan 1911: one oil drop, one pair of plates, its charge changed by capturing ions

**Citation.** R. A. Millikan, "The isolation of an ion, a precision measurement of its charge, and the correction of Stokes's law", *Physical Review* (Series I) **32**, 349 to 397 (April 1911), DOI 10.1103/PhysRevSeriesI.32.349. Read from the scan with its OCR text, Table I and Table II, pp. 355 to 361.

**The observation.** One negative drop was watched for four and a half hours between plates 1.600 cm apart, with about 7950 to 7730 V across them. The quantity observed is its rise time over 1.010 cm with the plates on. Each value e_n in Table I is proportional to (v₁ + v₂)/V, where v₁ is the fall speed and v₂ the rise speed of that same drop. Millikan states the only premise: "the speed of the drop is proportional to the force acting upon it". So for one drop, the ratio of two e_n values is the ratio of the electric forces on it at one V. The drop's rest amount drops out, because it is the same drop and a captured ion adds roughly 10⁻¹² of it.

**Numbers (Table II, observed column, in units of 10⁻¹⁰ esu):**

| n | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 16 | 17 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_n | 19.66 | 24.60 | 29.62 | 34.47 | 39.38 | 44.42 | 49.41 | 53.92 | 59.12 | 63.68 | 68.65 | 78.34 | 83.22 |

Millikan's uncertainty, in his words: "the observational error in the last half of the table should nowhere exceed .5 per cent"; "in a few of the smaller times is as much as 1 or 2 per cent"; and no e_n/n "differs by as much as .5 per cent from the final mean". The successive differences ("Differences") are 4.94, 5.02, 4.85 and 4.91.

**Ratios for doubled charge (states n and 2n):**

| Pair | 4→8 | 5→10 | 6→12 | 7→14 | 8→16 |
|---|---|---|---|---|---|
| Ratio | 2.003 | 2.009 | 1.996 | 1.992 | 1.989 |

The mean is 1.998. If each e_n carries ±0.5 %, each ratio carries ±0.7 % (the two added in quadrature; my arithmetic). The pairs that reach the shortest times carry ±1 to 2 %.

**The reading that does not take n from the force.** Use only the most accurate levels, 19.66, 24.60, 29.62, 34.47 and 39.38. Each was reached from the one before by ions caught from the air. Suppose every caught ion adds the same charge. Then:

- **Linear form:** the starting amount read from each consecutive step is 3.980, 3.900, 4.107, 4.020. These are constant within the stated error.
- **Root form (force ∝ √charge):** the same readings give 1.768, 1.223, 0.823, 0.277. They drift, so the root form cannot hold with equal charges per ion.
- **One more test:** the root form needs the increment from 4 to 5 to be 1.292 times the increment from 7 to 8. The observed ratio is 1.006.

**How directly it decides.** Directly for the force: one drop, one pair of plates, and a speed ratio. The charge ratio, however, is fixed only through premise M-3 below. Under the root form these same observations would mean that the ions caught carried 9, 11, 13 and 15 units on successive steps. In other words, an ion's charge would depend on the drop that caught it, and on the sign of the ion.

---

## Source 2. Coulomb's memoirs: 1785 (First and Second) and 1786 (Fourth)

**Citations.**
- C.-A. Coulomb, "Premier mémoire sur l'électricité et le magnétisme" and "Second mémoire sur l'électricité et le magnétisme", *Histoire de l'Académie Royale des Sciences, année 1785*, Mémoires, pp. 569 to 577 and 578 to 611 (published 1788).
- C.-A. Coulomb, "Quatrième mémoire sur l'électricité, où l'on démontre deux principales propriétés du fluide électrique ...", same series, *année 1786*, pp. 67 to 77.
- Read in the original French with its original pagination, in *Mémoires sur l'électricité et le magnétisme ... extraits des Mémoires de l'Académie Royale des Sciences, 1785 à 1789* (Paris, Bachelier), the Smithsonian Dibner copy on archive.org (OCR text).

**1785.** Neither memoir varies the charge at a fixed separation. The 1785 experiments vary the distance. The charge dependence appears as a stated result in the Second Memoir's recapitulation (p. 611): "l'action ... de deux globes électrisés ... est en raison composée des densités du fluide électrique des deux molécules électrisées, & inverse du carré des distances". No measurement there supports that part, so the 1785 memoirs do not decide DO-11.

**1786, Fourth Memoir, pp. 69 to 71 (the halving).** A copper ball 8 lignes across faces the needle's ball at 28°.
- Before contact, the torsion is 120 + 28 = 148°.
- An elder-pith ball "exactement de la même grosseur" is touched to the copper ball and removed. Holding 28° then needs 44 + 28 = 72°.
- Coulomb corrects for a leakage of one fiftieth per minute over "à peu-près une minute", giving "à-peu-près 73½" against 74, half of 148.
- Second experiment: an iron disc of 10 lignes against a paper disc of the same diameter. The torsion goes from 110 + 30 = 140° to "un peu moins de 40" + 30, that is, a little under 70°.

The force ratios are:

| Case | Ratio | Range |
|---|---|---|
| Copper and elder pith, uncorrected | 2.056 | |
| Copper and elder pith, corrected for leakage | 2.014 (his 73½ gives 2.0136) | 2.014 to 2.015 |
| Iron and paper | at least 2.000 | |

No uncertainty is printed. The only closeness he states is "un demi-degré", about 1/148.

**How directly it decides.** The force ratio is direct: one separation, the same needle charge, one charge changed. The charge ratio is not independent. Coulomb takes the product law as given ("puisque ... l'action est en raison inverse du carré des distances & directe des densités ... il en résulte que la balle de sureau a pris exactement la moitié"). That is, he infers equal sharing from the force. Under the root form the same numbers mean the touching body took three quarters of the charge. The pairs differ in material, so symmetry does not fix the sharing. The memoir says the experiment was repeated with "globes de cinq ou six pouces" with "les mêmes résultats", but gives no numbers for identical pairs. **Coulomb's numbers alone do not decide ratio 2 against √2.**

---

## Source 3. Feldker et al. 2013: a three-ion string with the middle ion changed from Ca⁺ to Ca²⁺

**Citation.** T. Feldker, L. Pelzer, M. Stappel, P. Bachor, R. Steinborn, D. Kolbe, J. Walz and F. Schmidt-Kaler, "Mode shaping in mixed ion crystals of ⁴⁰Ca²⁺ and ⁴⁰Ca⁺", arXiv:1306.1109 (June 2013); journal version *Applied Physics B*, DOI 10.1007/s00340-013-5673-1 (volume and pages not checked here). Read in the arXiv text, sections 2 and 3.

**The observation.** A linear Paul trap holds the ions along its axis with a static potential: endcaps at 400 V DC, axial 119 kHz for one ⁴⁰Ca⁺. A string of three ⁴⁰Ca⁺ is set up, and the middle ion is ionized once more with light near 121.26 nm. Then: "the length of the crystal ... increases by 21% (≈8 µm) for a ⁴⁰Ca²⁺ ion in central position".

The outer ions are ⁴⁰Ca⁺ in both strings and sit in the same static confinement. The only thing that changes is the force between the middle ion and each outer ion. The outer ion's balance gives

d³ ∝ R + 1/4,

where R is the force between the middle and an outer ion divided by the force between two e ions at the same separation. The positions are static, so no rest amount enters.

| | Length ratio L | Lengthening | R |
|---|---|---|---|
| Product form predicts | (9/5)^(1/3) = 1.2164 | 21.6 %, ≈8.2 µm on 38.1 µm | 2 |
| Root form predicts | ((√2 + 1/4)/(5/4))^(1/3) = 1.1001 | 10.0 %, ≈3.8 µm | 1.414 |
| **Observed** | 1.21 | 21 % (≈8 µm) | **1.964** |

How far R moves under each spread in the reading:

| Spread in the reading | R ranges over |
|---|---|
| ±1 µm on the 8 µm (the paper gives positions "below 1 µm" from its simulation, and 0.9 µm resolution) | 1.823 to 2.112 |
| the printed 21 % rounded to ±0.5 % | 1.937 to 1.992 |
| separation law r⁻¹·⁹ or r⁻²·¹ in place of r⁻² | 1.936 to 1.994 |

The authors' simulations, which use charge 2e and the product, match the measured positions to under 1 µm in every picture except one (3.7 µm). They match the mode frequencies to about 1 kHz.

**The number of electrons removed, fixed without a force.** This step needs only the light and the atom's levels:
- The photon is 1/(121.26 nm) = 82467.43 cm⁻¹. It is absorbed from Ca⁺ 3d ²D₃/₂ at 13650.19 cm⁻¹ (NIST ASD), giving 96117.62 cm⁻¹ = 11.917 eV.
- That is 365.75 cm⁻¹ above the Ca II limit, 95751.87(3) cm⁻¹ (NIST ASD). So it removes one more electron.
- It is far below the 50.91316(25) eV a further electron needs (NIST ASD, Ca III).

So the middle ion has exactly two electrons removed. Under the root form, R = 1.964 would need a middle charge of R² ≈ 3.9e, that is, four electrons removed. That needs about 130 eV beyond Ca⁺.

**How directly it decides.** This is the direct reading: the same species, charges e and 2e, the same receivers, and a static balance. The separation is not held fixed; it is solved for through the separation law (F-3), which moves R by about 1.5 %. The authors themselves also use the 21 % to tell Ca²⁺ from ions loaded by accident. In this reading the charge is fixed by the energy alone.

---

## Conclusion

The force on a 2e ion is twice the force on an e ion (ratio 2), not √2. The most direct reading is Feldker et al.'s static three-ion string, where the number of electrons removed is fixed by the photon energy: R = 1.964 (1.82 to 2.11), against √2 = 1.414. Millikan's one-drop observations agree, at 1.998 with each pair within about 1 %, on premise M-3. Coulomb's halving gives about 2.01, but only through his own assumed product law.

This decides between F3 at fixed profiles (√2) and the product forms, as NOTES-OVERLAP poses them. It does not decide a form of F3 whose profiles change with J_Q, and it says nothing about where the potential energy's rest-energy equivalent sits (d1).

---

## Premises of each reading, labelled

| Premise | Label | Effect if dropped |
|---|---|---|
| M-1 For one drop, speed ∝ force | OBSERVED in the paper (§6: force varied 1 to 55, e₁ unchanged), jointly with the linear reading; Stokes's law itself is IMPORT and is needed only for absolute e, not for the ratios | The ratios would need the drag law |
| M-2 e_n divides out the slow drop of V (7950 to 7730 V) linearly | IMPORT (the product applied to the plates); under the root form, √V | At most 1.4 % on a ratio |
| M-3 Every caught ion adds the same charge, whatever drop catches it | UNTRACED here (additivity; q = κ_Q J_Q in whole steps on file is consistent with it, not checked) | Without it, Millikan does not decide |
| M-4 A caught ion leaves the drop's rest amount unchanged | OBSERVED, about 10⁻¹² of the drop | None |
| C-1 Torsion force ∝ torsion angle | OBSERVED by Coulomb (1784 torsion memoir), not re-read: UNTRACED in this run | |
| C-2 Equal sharing between bodies of one size and figure | IMPORT in Coulomb's reading (inferred from the product law); symmetry does not apply, because the materials differ | Coulomb does not decide |
| C-3 Leakage of 1/50 per minute | read with the product law (Third Memoir): IMPORT | Moves the ratio between 2.056 and 2.014 only |
| F-1 Two electrons removed, by the energy budget, one photon per event | OBSERVED (NIST ASD levels and limits); one photon per event (weak light source): UNTRACED | |
| F-2 Static axial confinement, the same for the outer ions in both strings | OBSERVED (DC endcaps; the paper reports drift only in the radial frequencies) | |
| F-3 Separation law r⁻² | IMPORT (Coulomb's distance law, used by the authors' simulations) | s = 1.9 or 2.1 moves R by about 1.5 % |
| F-4 ±1 µm on the 8 µm | UNTRACED (my reading of the stated position agreement) | |

**Laws met (each a red flag), none added:**
- Coulomb's product of densities (IMPORT, quoted only).
- The distance law r⁻² (IMPORT, F-3).
- Stokes's law (IMPORT, for absolute values only).

**Unreviewed laws this conclusion rests on:**
- r⁻² for source 3 (with its sensitivity shown).
- Additivity (M-3) for source 1.

**The premise of general relativity touched (instruction 8).** In Einstein and Maxwell's theory, the electric force on a test charge is linear in that charge. These observations bear on that premise at about 1 % (source 1) and about 7 % (source 3). They do not touch where that theory places the electric energy (in space, as a source of curvature). That is d1, and its observation is item 3 of NOTES-OVERLAP section 3.

**Candidates not read.**
- T. Kwapien, U. Eichmann and W. Sandner, *Phys. Rev. A* **75**, 063418 (2007): axial modes of Ca⁺/Ca²⁺ strings. These read the trap's force on the 2e ion itself (√2 against 2^(1/4) in frequency). It is the next source to read.
- Penning-trap cyclotron frequencies: these measure a magnetic force, not an electric one.
- Thomson 1913 and Aston 1920 doubly charged lines: the charge state is read from the same force, so the reading is circular.

Proof gate: this file derives nothing (N = 0, S = 0, W = 0, T = 0).
