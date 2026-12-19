# Reading: Phipps and Taylor 1927, a ray of hydrogen atoms in an inhomogeneous magnet

18 December 2026. Read and written by Claude (the lead). A reading at the source for the plan of fixing the three objects (`../README.md`). It reports what the paper says. It does not judge the author's theory and does not compare with it.

## 1. The source

T. E. Phipps and J. B. Taylor, "The Magnetic Moment of the Hydrogen Atom", Physical Review 29, 309 to 320 (February 1927). Laboratory of Physical Chemistry, University of Illinois; dated "November 15, 1926." The publisher's file name is `PhysRev.29.309.pdf`, which gives the DOI 10.1103/PhysRev.29.309 in the publisher's usual form; the paper itself prints no DOI.

## 2. How read

- **The copy:** `source_phipps_taylor_1927_untrusted\aps_pdf_PhysRev.29.309.pdf`, 718,847 bytes, sha256 `e53c16524037021338c60f9c9e87397eda93dc0089b894950bbde0a19789f941`. A helper fetched it from the publisher's page with a plain request on 19 December 2026, 04:00:29 GMT (18 December, 20:00 Pacific); the answer's headers are saved beside it. The helper stopped before it read the paper.
- **What was read:** the whole text layer of that file (`derived_pdftotext_layout.txt`, 650 lines, made with `pdftotext -layout`), all twelve pages, by the lead.
- **What was not seen:** the pages as images. This machine cannot turn PDF pages into pictures. So Figures 1 to 6, among them the photomicrographs of the deposits, were not seen; only their captions were read. The file is a scan, and its text layer misreads some characters (the running title appears as "MAGNETIC MOMENT OIi THE HYDROGEN ATOM"). The deflection equation is unreadable in the text layer. Each number below is given as the text layer has it; where a number stands twice in the text, that is said; where a character is doubtful, that is said.
- **Quotations.** Where the text layer plainly misreads a letter or a sign inside a quoted sentence, the quotation is written as the word reads: "deHected" as "deflected", "the field mas applied" [SOURCE TERM] as "the field was applied" [SOURCE TERM], "390'C" as "390°C", "very. distinct" as "very distinct", and words split at a line end are joined. No number is changed. A program checked 35 of the quoted phrases and numbers against the text layer; all were found.

## 3. What was done

In the paper's words: "The experimental method was that of atomic ray deflection introduced by Stern and Gerlach in their investigation of the magnetic moments of several of the metal atoms."

- **The hydrogen.** Three ways of making it were tried: (A) a discharge tube, after R. W. Wood; (B) a hot filament, after Langmuir; (C) a mixture of mercury vapour and hydrogen in ultra-violet light.
- **The discharge tube (A).** "It was made of 18 mm Pyrex tubing and had a total length of 3.5 meters." "The tube was operated on a 1 kw transformer at 25000 volts. The pressure of undried hydrogen was 0.12 mm." A pocket spectroscope showed "a pure spectrum consisting of intense lines of the Balmer series against a black background".
- **The slits.** Three glass slits in line, each 3 mm long; the text layer gives the width as "0.0'15 mm" (one character doubtful). Pumps between the slits gave "approximately 0.005 mm" in the first chamber and "less than 0.0001 mm" in the second.
- **The target.** "The target was a ground fire-polished surface of glass which was coated with a very fine-grained deposit of molybdenum trioxide." "The image which the ray of atomic hydrogen formed on the target by reduction of the trioxide to a lower oxide, was a dark blue and was distinctly visible against the white background." The path from the third slit to the target was 3 cm.
- **The magnet.** The ray passed between pole pieces, one of them a knife edge, 3 cm long, in a box used before by one of the authors for the alkali metals.
- **The run.** "For a run with magnetic field the field was applied before the discharge was started." [SOURCE TERM] "At the end of about twenty minutes a light line image caused by the ray could be seen distinctly". "At the end of approximately four hours the image appeared to have reached its maximum density. The target was then removed, the image was examined under the microscope, and measured with a micrometer eyepiece. Photomicrographs were then made of the image and of a comparison scale (0.1 mm divisions), by which means the micrometer measurements were confirmed."

## 4. What an instrument registered

These are the readings: a deposit on a target, looked at under a microscope and measured.

1. **Without the magnet:** one line. The abstract: "A sharply defined blue line against a white background was the result."
2. **With the magnet, by transmitted light:** two lines. "Separation into two lines is very distinct." "Fig. 6, II, shows clearly the two lines which were always most prominent by transmitted light."
3. **With the magnet, by reflected light:** a third, central line as well. "Fig. 6, III shows the entirely different appearance by reflected light. Here a central undeviated line with diffuse edges overshadows the deviated branches to such an extent that a casual observer might fail to notice them." The abstract: "In the magnetic field the ray was separated into two branching rays. There was also evidence of a central undeviated ray" [SOURCE TERM].
4. **The measured deposit** (caption of Fig. 6, VI, "Diagrammatic sketch of II"): "s =0.19 mm, c = 2.2 mm, D.=0.9 mm, A =0.08 num, 8 =0.30 mm." The letters of this caption are partly misread by the text layer, and the sketch that says what each letter measures was not seen. The value s = 0.19 mm stands a second time, in the data for the calculation. "Three independent measurements of s by different observers from the same photomicrograph agreed within 2 percent." The paper says s "cannot be measured with extreme accuracy at present since the deflected ray is slightly diffuse at its edges and is broader than the original ray."
5. **The left branch:** it had a "flattened cusp" at its centre, at the place of the knife edge: "At this point the ray has actually been drawn against the knife edge". "For this reason the more uniformly deflected right hand branch was chosen for the measurement of s."
6. **A test of the central line:** hydrogen heated to 400 °C, with no discharge, was sent through the slits. "After 17 hours no image was visible on the target."
7. **The temperature in the discharge:** a glass-sheathed thermocouple read "about 390°C at the pressure (0.12 mm) used in the magnetic experiments."
8. **The hot filament (B):** an image "was visible in about 40 minutes. However, as indicated in Plate 5, a splitting of the image did not appear." "the deflection of the ray in the magnetic field appeared only as a slight broadening." [SOURCE TERM] Also: "a heavy undeviated central line helps to overshadow the separation."
9. **Ultra-violet light (C):** "After several runs with a slit system and target, one of which lasted for 43 hours, no trace of an image was secured on the target."

## 5. What came through a model

**The magnetic moment.** The paper: "there results M = 6050 gauss-cm. This is 8 percent higher than 5600 gauss-cm, the magneton value calculated on the basis of Bohr's theory." (The text layer prints the symbol as "iV".) The unit is given earlier as "gauss-cm per mol". It is calculated from the reading s by "the equation relating the amount of deflection of the atomic ray to the magnetic moment of the atom", with these data:

| Datum | Value in the text layer | Where it comes from, in the paper's words |
|---|---|---|
| l, "the pole piece length" | 3 cm | the apparatus |
| "the distance from the middle of the slits (i.e. of the ray) to the knife edge" | 0.29 mm | the apparatus |
| the inhomogeneity where the ray enters | 140,600 gauss/cm | "obtained for any distance of the ray from the knife edge by a preliminary mapping of the field" [SOURCE TERM] |
| s | 0.19 mm | the reading (item 4 above) |
| the inhomogeneity at the end, after the deflection | 107,800 gauss/cm | the same mapping |
| T, "the absolute temperature" | 663 °K | the thermocouple's 390 °C |

Two things in the equation are not readings of this experiment:

- **The speed of the atoms.** "The 3.5 RT term comes from the expression which Stern found in his direct measure of the velocity of the silver atom." So the speed of the hydrogen atoms is not measured; it is taken from the temperature through a relation found for silver. The paper says so itself: "a direct determination of the velocity of the atoms leaving the discharge tube ... will probably be the best way in the future of eliminating the temperature error", and of the temperature: "390°C probably represents a maximum value".
- **The force on an atom in the magnet**, which the equation rests on. The paper gives the equation and does not derive it.

**The errors the paper names:** in the two inhomogeneities, "may amount to 2 percent"; in s, 2 percent between observers; in the temperature, "perhaps as much as 25° (approximately 4 percent)". "The summation of errors in the above determination of the magnetic moment of the hydrogen atom may amount to 10 percent."

**The conclusion, in the paper's words:** "Within experimental error then the hydrogen atom has been shown to have a magnetic moment equal to one Bohr magneton. This experimental result appears to be in harmony with Bohr's conclusions as to the magnetic properties of the hydrogen atom, and provides a condition that must be met by the newer quantum theories."

**What the central line is.** The paper offers an explanation and calls it tentative: "The following tentative explanation of this phenomenon is offered. The two branches seen in Fig. 6, II (transmitted light) are due to atomic hydrogen. The undeviated central line of III (reflected light) is due to hydrogen active chemically toward molybdenum trioxide, but probably not in the atomic state." It cites an estimate that "20 percent only is dissociated". The test of item 6 "shows that normal hydrogen molecules at the temperature of the discharge probably could not have caused the central line. It seems not unlikely that this undeviated line may have been due to excited hydrogen molecules from the discharge." And: "The peculiar character of the central line as described above, and our present conception of the hydrogen atom seem to preclude the possibility that it was caused by atomic hydrogen." So the assignment of the two outer lines to the atoms, and of the central line to something else, is the authors' reading, supported by one test and by "our present conception of the hydrogen atom".

## 6. RAW, and THROUGH A MODEL

| Statement | Which |
|---|---|
| With the magnet off, the ray leaves one line on the target. | RAW |
| With the magnet on, the deposit shows two deflected lines, most prominent by transmitted light. | RAW |
| With the magnet on, by reflected light, there is also a central undeflected line with diffuse edges. | RAW |
| The deflection of the right-hand branch is s = 0.19 mm. | RAW (a micrometer reading of a deposit with diffuse edges; three observers within 2 percent) |
| Heated hydrogen with no discharge leaves no image in 17 hours. | RAW |
| With the hot filament there is no splitting, only a slight broadening, and a heavy central line. | RAW |
| The two deflected lines are atomic hydrogen and the central line is not. | The authors' "tentative explanation" |
| The magnetic moment is 6050 gauss-cm per mol, one Bohr magneton within 10 percent. | THROUGH A MODEL: the deflection equation, the mapped inhomogeneity of the magnet, and a speed of the atoms taken from the temperature through Stern's relation for silver |

## 7. What is separate from what

One deposit (Fig. 6, II) gives the reading s, and the moment is calculated from it. The hot-filament run is a second, separate run; it gives no value. The paper reports no second measurement of the moment.

## 8. What the paper does not say

- **It gives no value of a spin, and no number of orientations.** The word "spinning" stands twice, both times as the name of a theory: "the new theory of Uhlenbeck and Goudsmit, which gives the 'spinning electron' a magnetic moment of its own", and in the abstract. The paper's conclusion is about the magnetic moment only. It says the result "provides a condition that must be met by the newer quantum theories".
- **It does not say that the ray splits into two and nothing else.** It reports a central line too, and assigns it, tentatively, to hydrogen that is not atomic.
- **It does not say what state the atoms were in.**

**Our inventory's row beside the paper.** Row O-024 of `../OBSERVATIONS_ON_FILE_v0.1.md` (from the census) reads: "A beam of ground-state hydrogen atoms sent through an inhomogeneous magnetic field split into two deflected beams, recorded on a molybdenum-trioxide target" [SOURCE TERM: the census's word], with the value "e− J = 1/2", marked "OBSERVED through a QED model", premise "a magnetic moment in an inhomogeneous magnetic field (space quantisation into 2J+1 beams); the proton's magnetic moment ..." [SOURCE TERM: the census's word].

**A word of the source.** The paper says "magnetic field" [SOURCE TERM] throughout, and so does the census row. That word is one of three that this work does not use. Here it stands only inside quotation marks, each marked; outside them this reading says "the magnet" and "the inhomogeneity".

| The row | The paper |
|---|---|
| "ground-state hydrogen atoms" | The paper does not name the state of the atoms. |
| "split into two deflected beams" | Two deflected lines, and a central undeflected line seen by reflected light, which the authors assign tentatively to hydrogen "probably not in the atomic state". |
| "e− J = 1/2" | Not in the paper. The paper concludes a magnetic moment of one Bohr magneton. The step from two lines to a value of J is the row's premise, as the row itself says. |
| "recorded on a molybdenum-trioxide target" | As the paper says. |

## 9. Not read

The figures as images (Figs. 1 to 6); the papers it cites (Stern and Gerlach; Taylor 1926 on the alkali metals; Stern 1920 on the speed of silver atoms; Wood; Langmuir); the publisher's abstract page (saved, not opened).
