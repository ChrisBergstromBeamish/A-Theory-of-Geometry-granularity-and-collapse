# CHECK-SOURCE-ROLLS-OCCUR: independent check of SOURCE-ROLLS-OCCUR.md and .json

**State:** written 6 December 2026, 17:56 PST (clock read with `date`). Checker: CHECK-SOURCE-ROLLS-OCCUR, an independent Claude agent that did not write the reading. Object of the check: `sources/SOURCE-ROLLS-OCCUR.md` (written 16:21 PST) and its JSON. Premise it anchors: ROLLS-OCCUR (register R692), the conserved totals kept in each single event, not only on average (the author, msg_1457: "agreed. anchor it on the 1925 experiments, read at source").

**How the check was made.** Every source was fetched again by this checker, not taken from the reading's copies: the archive.org OCR text of each `sim_` item, the archive.org page images (IIIF crops, page-to-leaf map from each item's `_page_numbers.json`), the BKS reprint PDF (text layer) and the arXiv PDF v2 with its abstract page. Copies are in `sources/downloads_check/`, one folder per item; nothing there was run. Every quoted line was compared word for word with the OCR text; every number that the anchor or the reading's tables carry was compared with the page image, digit by digit, except where marked "OCR" below. All arithmetic in the reading was recomputed in exact fractions and 40-digit decimals (Python `fractions`, `decimal`).

---

## Verdicts

| Source | Verdict | Corrections |
|---|---|---|
| S1 Bohr, Kramers, Slater 1924 | AGREE AFTER CORRECTION | C1, C2 |
| S2 Bothe and Geiger, Naturwiss. 1925 | AGREE | none (note N1) |
| S3 Bothe and Geiger, Z. Phys. 32, 1925 | AGREE | none (note N2) |
| S4 Compton and Simon 1925 | AGREE AFTER CORRECTION | C3, C4 |
| S5a Shankland 1936 | AGREE AFTER CORRECTION | C5 |
| S5b Dirac 1936 | AGREE | none |
| S6a Bothe and Maier-Leibnitz 1936 | AGREE AFTER CORRECTION | C6, C7, C8, C9 |
| S6b Jacobsen 1936; Bohr 1936 | AGREE | none |
| S6c Shankland 1937 (abstract) | AGREE | none |
| S7 Hofstadter and McIntyre 1950 | AGREE AFTER CORRECTION | C10, C11 |
| S8 Borexino 2015 | AGREE AFTER CORRECTION | C12 |
| Anchor section and label table | AGREE AFTER CORRECTION | C13 (and rows 9, 11 through C5, C7) |

No source is DOES NOT AGREE: every quoted line was found as quoted, and every number but one (C6) was found with the printed digits.

---

## S1. Bohr, Kramers, Slater (1924), reprint pp. 159-176

**Quotes.** All seven found word for word in the reprint's text layer (`bks1924/BKS.pdf`); the editor's note ("This paper was published as Phil. Mag. [6] 47 (1924) 785-802. It was signed 'Institute for Theoretical Physics, Copenhagen, January 1924.'") also as quoted. Page map: PDF page k = reprint page 158 + k (PDF page 3 prints 161, page 5 prints 163, page 7 prints 165, page 9 prints 167, page 15 prints 173, page 18 prints 176).

**C1 (page).** The first quote ("As regards the occurrence of transitions, which is the essential feature of the quantum theory, we abandon ... so characteristic for the classical theories.") stands on reprint **p. 165**, not p. 166: it is on PDF page 7, before the p. 166 header. Same fix in the JSON ("166 (reprint)" for that quote). The other page numbers (166, 167, 173, 174) agree.

**C2 (strength: the proposal is stated broader than its authors held it).** The reading's "What it carries" says "The proposal exactly as its authors held it: energy and momentum kept only statistically, over many events". BKS kept the per-event application for close interactions, p. 165: "The application of these principles to the interaction between individual atomic systems is, on our view, limited to interactions which take place when the atoms are so close that the forces which would be connected with the radiation field on the classical theory are small compared with the conservative parts of the fields of force originating from the electric charges in the atom." Such interactions they call "`collisions'" (pp. 165-166). Add this sentence. The statistical-only keeping is for radiative interaction between distant atoms and for scattering of radiation by electrons (pp. 166-167, 173-174), and that is the case the experiments S2-S7 test. Nothing in the anchor changes; the description of what was tested becomes exact.

---

## S2. Bothe and Geiger, Naturwissenschaften 13, Heft 20 (15. 5. 1925) 440-441

**Quotes.** All three found word for word (OCR; p. 440-441). **Numbers, on the image of p. 441 (leaf 20):** "etwa 10 hν-Ausschläge" (expected), "etwa 11 hν-Ausschläge" (observed), "noch nicht 10⁻⁵", "bis zu 1/100 Sekunde", "auf 1/1000 Sekunde", "von 1/10 000 Sekunde", "den 18. April 1925". All agree. The German renderings keep the sense.

**N1 (note, not a correction).** "The first printed report of the result" was not checked here: the issue date of Z. Phys. 32 was not seen. Bothe and Geiger cite an earlier note of theirs for the principle of the arrangement (Z. Phys. 32, p. 641: "ZS. f. Phys. 26, 44, 1924").

---

## S3. Bothe and Geiger, Z. Phys. 32 (1925) 639-663

**Quotes.** pp. 639, 640, 641 (OCR) and 651, 659, 662-663 found word for word; p. 651 and p. 659 also on the images. The p. 663 sentence reads in the OCR with "muß" and "daß" dropped; the reading's text is the printed one.

**Numbers, on the images:** p. 651 (leaf 662): 10 hν deflections, factor w "von der Größenordnung 10⁻¹¹", τ = 1/100 then 1/1000 s, C₊ = hν deflection after the e deflection; p. 653: Z = 168, C = 11, C₊ = 8, C₋ = 3 (E = 5,4 "nach jeder Seite" on the OCR and in the table); p. 654: 134 min, τ = 1/100 sec, Z = 188, C₊ = 31, C₋ = 12, E = 16,2 (P = 7·10⁻⁴ in the table); p. 656: nine coincidences, all within the first positive 1/1000 s, eight within +0,5 and +0,7 thousandths, expectation 1, observers' disagreement "nur selten größer als 1/10 000 Sekunde"; p. 657: τ = 1/1000 s, distances read to 1/10 000 s, 126 min, Z = 291, C₊ = 10, C₋ = 2, E = 1,78, P = 2·10⁻⁵, Fig. 8a pile-up in the bin 0 to +1 (10⁻³ s); p. 658: C₊ = 30, C₋ = 13, E = 17,8 at τ = 1/100 s; table 73/134/126/Σ 333 min, 8/31/10/Σ 49, 3/12/2/Σ 17, 5,4/16,2/1,8/Σ 23,4, P —/7·10⁻⁴/2·10⁻⁵/2,5·10⁻⁶; "2,8·10⁻⁸ (nämlich 7·10⁻⁴·2·10⁻⁵·2!)"; p. 659: "das 5,3 fache des mittleren Fehlers" (printed with a space), C₊ − E = 23, 260 Minuten, alle 11 Minuten; p. 661: 691, 1/10 s, C₊ = 3, C₋ = 5, 1.64, 373, 5, "keinesfalls mehr als zwei"; b) 47 min, 27, τ = 1/100 s, C₊ = 1, C₋ = 1, E = 2.5; c) Z = 592, τ = 1/100 s, C₊ = 16, C₋ = 14, E = 13; p. 662: 13,5 min, 1/100 s read to 1/1000 s. Arrangement (OCR): 70 kV, 1 mm Al, 1 × 2 mm at 20 cm, hydrogen at atmospheric pressure, 2,8 cm lead cylinder, 0,02 mm platinum, film 1,5 cm wide, 75 m, 6 to 10 minutes. All agree.

**Arithmetic recomputed (exact):** ΣE = 117/5 = 23.4; ΣC₊ − ΣE = 128/5 = 25.6; √23.4 = 4.837354648979...; ratio 5.292148675806...; groups II and III 1151/50 = 23.02; 260/23 = 11.30434782608...; 7·10⁻⁴ × 2·10⁻⁵ × 2 = 7/250 000 000 = 2.8·10⁻⁸. All as the reading has them.

**Strength.** At the source's strength: the reading carries the authors' own limit (direction not selected; "Sie beweisen zwar nicht streng ...").

**N2 (note).** "About 10¹¹ times the rate the authors derive from the BKS reading" (S3 and anchor item 1) stands for the printed "Faktor w von der Größenordnung 10⁻¹¹"; "of the order of 10¹¹" is the source's form.

---

## S4. Compton and Simon, Phys. Rev. 26 (1925) 289-299

**Quotes.** Abstract (p. 289), Eq. (1) passage (p. 290), p. 298 (image, leaf 11) and p. 299 found word for word. **Numbers:** p. 298 image: 38, 18, "about 4 times", "±.67√(Σδ²/(n−1))", n = 8, "7.9±0.7", "(1/2)×(.7²/7.9²) = 1/250", 10°, 5°; p. 295 image: "about 4 cm long", "1 β-ray ... for about every 50 recoil electrons", "about 140 photographs", 302, 338; p. 293 (OCR): 140 peak kilovolts, 6 mm brass, about 2 mm each of copper and aluminium; p. 296 (OCR): "within a narrow cylinder of air only about 1 mm in diameter"; p. 297 (OCR): plates with "more than 3 recoil tracks" discarded. Arithmetic: 49/12482 = 0.003925652940...; 12482/49 = 254.7346938...; 338 + 511 = 849; 140 + 302 + 338 + 511 = 1291. All agree.

**C3 (name of the uncertainty).** The ±0.7 is what the authors call "the probable variation from the mean of each of the 8 values between 20° and 180°", computed "by the usual formula, ±.67√(Σδ²/(n−1))" (p. 298). The reading's column says "probable error" (md table and JSON "±0.7 (probable error)"); put the source's words.

**C4 (strength: the authors' own measure of how many events conform is left out).** The reading's S4 "What it carries" is at strength (18 of 38; the p. 299 sentence that the experiments give no evidence for β-rays that do not conform). It omits the authors' own statements of extent, which belong beside it:
- abstract, p. 289: "The other 20 β-rays are ascribed to stray x-rays and to radioactivity. This evidence seems a direct and conclusive proof that at least a large proportion of the scattered x-rays proceed in directed quanta of radiant energy."
- p. 298: "The evidence therefore seems unescapable that Eq. (1) describes to a close approximation the angles at which many of the secondary electrons appear."
- p. 299: "It is our conclusion, therefore, that at least a large part of the scattered x-rays under investigation produce β-rays at an angle connected by equation (1) with the angle of ejection of an associated recoil electron."
Add these three. Their bearing on the anchor's row 16 is C13.

---

## S5a. Shankland, Phys. Rev. 49 (1936) 8-13

**Quotes.** Abstract and p. 13 found word for word. **Numbers, on the image of p. 12 (leaf 11):** τ = 4.4×10⁻⁶ min; "about 85 percent"; D = 2τN_A N_P; T = 2τ(N_AB N_P + N_AP N_B + N_BP N_A) + 3τ²N_A N_B N_P; Tables I and II every entry as the reading has them. 4.4×10⁻⁶ min × 60 = 2.64×10⁻⁴ s exactly. The "j" and "−" notation and "the probable error" are on p. 13 (OCR), as the reading says.

**C5 (label row 9 and JSON S5a "carries": the observation is stated stronger than the tables print).** Row 9 labels "no coincidences above chance with RaC γ-rays" as OBSERVED (as printed). The printed tables show the observed rate above the computed chance column, by more than the printed probable error, in several rows, and in the right and the control positions alike: Table II, air 35°: 0.92±0.07 against chance 0.67; air j35°: 0.87±0.08 against 0.67; paraffin 97 mc, 35°: 1.8±0.09 against 1.5; paraffin 95 mc, 35°: 5.6±0.15 against 4.5. What the tables observe: the right-position rate is no greater than the −θ and jθ rates, and far below the "Expected" column. Shankland's own reading of this, p. 13: "agree rather well in each case with the number of chance coincidences to be expected. Further, when the recoil electron counter is set in the position −θ or jθ the number of coincidences observed is as great as in the correct position θ." Write row 9 as: OBSERVED: right position not above the control positions, below "Expected"; "accounted for as chance coincidences" is Shankland's interpretation. Also add (p. 13): the "Expected" column is the photon-theory number "added to the chance rate". This sharpens S6a's p. 154 point that the control positions had their own excess ("den Nulleffekt zu hoch erscheinen lassen").

---

## S5b. Dirac, Nature 137 (1936) 298-299

All three quotes found word for word (OCR). No number taken. "Read by Dirac as a return to keeping on average only" stands on "require for their explanation something on the lines of the B.K.S. theory" together with his own summary of BKS ("statistical conservation when large numbers of atomic processes take place"). AGREE.

---

## S6a. Bothe and Maier-Leibnitz, Z. Phys. 102 (1936) 143-155

**Quotes.** pp. 143, 146 (image), 153 (image), 154, 155 found word for word. **Numbers on the images:** p. 146: "3·10⁻⁵ sec", "0,08 mm", "12 mm", "15 bis 20 mm"; p. 148: Tabelle 1, every entry as the reading has it (41/86/91/83/83/83; 85-45-40, 140-88-52, 117-77-40, 135-95-40, 133-95-38, 123-95-28; 25-5-20, 95-34-61, 39-30-9, 46-39-7, 95-39-56, 50-39-11; 0,58/1,4/0,26/0,20/1,7/0,45 ·10⁻³; 14,5 Std.); p. 152: 7,5·10⁻³, 1,6·10⁻³, 4,8; p. 153: 2,65 e-MV, 2,92·10¹⁰, 1,57·10¹⁰, 25, 58, 14,5 Std., 2,7·10⁻³, 7,5·10⁻³, 2,8; p. 154: 65°, 16 and 36°, 35°, 0,61, 0,36, 0,25 e-MV. OCR only: 45 mm, 0,028 g/cm², 30°. Arithmetic: (61 + 56)/2 = 58.5, printed 58; 58/(25 × 60 × 14,5) = 0.002666..., printed 2,7·10⁻³; 7,5/2,7 = 2.777..., printed 2,8.

**C6 (digit, the full-precision requirement: one printed number changed).** The reading's p. 154 sentence has "scattered radiation of 0,86 e-MV". The page image prints **"Die zugehörige Streustrahlung unter 65° hat nur eine Energie von 0,36 e-MV."** The reading's p. 154 was taken from the OCR (only pp. 146, 148, 153 were opened as images), and the OCR of this volume confuses 3 and 8 (it also gives "Faktor 38" and "4,8/8" for the printed "Faktor 3" and "4,8/3"). Consistency of the printed numbers: 0,61 = 0,36 + 0,25 (line energy = scattered photon + recoil electron). Write 0,36 e-MV, and add the angle "unter 65°".

**C7 (where Klein-Nishina enters: label row 11 and S6a "What it carries").** The reading says the absolute rate uses Klein-Nishina and the source strength, "IMPORT where it enters the expected fraction 7,5·10⁻³". On the source, 7,5·10⁻³ is the response probability of the two γ tubes together, p. 152 (image): "die Ansprechwahrscheinlichkeit 7,5·10⁻³". It is estimated on p. 151 (OCR) from v. Baeyer's measured value for a brass tube at 3 e-MV (6·10⁻³), an assumed dependence on the γ energy to reach 1,5 e-MV, a 20% higher sensitivity for lead found by a comparison run, and absorption in the lead mantles. Klein-Nishina, the Shenstone-Schlundt number 2,92·10¹⁰ and the one quantum per decay of Ellis and Mott enter the 25 scattered photons per min, that is, the denominator of the observed fraction 2,7·10⁻³ (p. 153). Move the Klein-Nishina IMPORT to the 2,7·10⁻³, and label the 7,5·10⁻³ IMPORT (v. Baeyer's measured efficiency and the energy dependence assumed for it).

**C8 (a printed comparison left out).** p. 152 (image): the observed coincidences per recoil electron, "im Mittel 1,6·10⁻³ bei Versuch 2 und 4", are "4,8mal kleiner, als bei idealen Versuchsbedingungen zu erwarten wäre"; p. 153 (image): geometry and electron scattering give "ein Faktor 3", and "Somit bleibt nur noch ein Faktor 4,8/3 = 1,6 zu erklären", put on the inhomogeneity of the primary radiation. Add it beside the 2,7·10⁻³ comparison: it is the per-electron form of the same test and it uses no Klein-Nishina number. (7,5/1,6 = 4.6875; 7,5/1,55 = 4.8387: the printed 4,8 follows from the unrounded mean 1,55 of 1,4 and 1,7.)

**C9 (wording of the time window).** The reading: "Per-event time coupling within 3·10⁻⁵ s"; anchor item 1: "within the resolving time 3·10⁻⁵ s". The source prints (p. 146): "bei einer Auflösezeit von 3·10⁻⁵ sec war unsere Anordnung noch völlig betriebssicher. Die genaue Kenntnis des Auflösungsvermögens war wegen des weiter unten beschriebenen Meßverfahrens entbehrlich." Write: "with a coincidence circuit fully reliable at a resolving time of 3·10⁻⁵ s; the resolving time of each run is not printed (the method made its exact value unnecessary)".

**Strength otherwise.** At the authors' strength: they print strict time and direction coupling ("eine strenge ist") and "strenge Gültigkeit für Elementarprozesse" (p. 155).

---

## S6b. Jacobsen; Bohr (Nature 138, 4 July 1936, 25-26)

Quotes found word for word. **Numbers on the image of p. 25 (leaf 28):** 10 mgm., 0·5 cm., "1— × 1·5 cm." (so printed), 30 cm., 30°, 0·05 cm., 0·04 mm., 2 cm., about 8 cm., 2 mm.; table I: 120, 28, 195, 29, 6·5 ± 0·6, 2·3 ± 0·3, 4·2; II: 120, 120, 195, 121, 11·7 ± 0·9, 8·6 ± 0·7, 3·1. OCR: 1·0 per minute, about 8 per hour. Bohr, p. 26 sentence as quoted; dated June 6. AGREE.

## S6c. Shankland, Phys. Rev. 52 (1937) 414-

Abstract on the image (leaf 27) word for word: "10⁻⁴ second", "±20°", received June 24, 1937, Case School of Applied Science. AGREE (abstract only, as the reading says).

---

## S7. Hofstadter and McIntyre, Phys. Rev. 78 (1950) 24-28

**Quotes.** Abstract and introduction on the image of p. 24 (1.5×10⁻⁸ twice, 10⁻³, 10⁻⁴); p. 27 and p. 28 sentences found word for word. **Numbers:** p. 28 image, Table I: 89; 5.5×10⁻⁹ second; ±10×10⁻⁹ second; −5.0×10⁻⁹ second; "of the order of 10⁻²⁰ second"; p. 24 image: about 20 millicuries, ⅛ in. × ⅛ in., 27.5 cm, ½ in. cube; OCR: 1.17, 1.33 Mev, 0.16 microsecond, 0.96/0.29 Mev at 30°, 0.38/0.87 Mev at 90°. All agree.

**C10 (pages).** "a maximum variation in the time-equivalence of the peak-to-peak measurements of about 1.5×10⁻⁸ second" and "Our experimental data indicate two accidentals in 1137 traces" stand on **p. 26**: p. 27 opens with "III. RESULTS AND OBSERVATIONS" (image, leaf 26). The reading gives p. 27 and "p. 27-28".

**C11 (strength: the selection behind "every one of 89").** The reading's "What it carries" says "every one of 89 measured Compton events". The source (p. 27): "The pulses of Figs. 4, 5, 6, and 7 have been measured, along with many others", and "We have excluded obvious accidental 'near coincidences' of the type of Fig. 9 which occur in 0.2 percent of all traces." Add both: 89 is the number of traces measured, from traces of which at least 1137 were taken (p. 26), with obvious accidental near coincidences excluded. The per-event statement for the 89 stands, as the authors print it ("In each of the 89 traces measured").

---

## S8. Borexino, Phys. Rev. Lett. 115 (2015) 231802; arXiv:1509.01223v2

Quotes found word for word (abstract from the arXiv listing: "tau > 6.6 10**28 yr at 90 % C.L."; v2 "last revised 11 Nov 2015"). Numbers in the PDF text: 6.6×10²⁸ yr (90% C.L.), 7.2×10²⁸ yr (statistical only), "about 8%", 256 keV, 164-590 and 165-590 keV, S = 379, T = 408 d, 75.5 t, N_e = 9.19×10³¹ in 278 t, ε = 0.264 (includes the fiducial cut), 1.9×10²⁸ yr. Arithmetic: 9.19×10³¹ × 0.264 × 408/379 = 2.611802849604...×10³¹ d = 7.150726487622...×10²⁸ yr (365.25 d), as the reading has it.

**C12 (strength: "no event").** S8 "What it carries" ("no event at the level of a mean lifetime of 6.6×10²⁸ yr"), anchor item 3 ("The electron does not change its charge by decaying to γν") and the JSON ("no e -> gamma nu") read as zero events. The source prints a 90% C.L. upper limit of S = 379 signal events in 408 d and 75.5 t, and from it the lower bound on the mean lifetime. Write: "no signal found; 90% C.L. upper limit of 379 signal events; mean lifetime for e → γν above 6.6×10²⁸ yr (90% C.L.)".

---

## Anchor section and label table

Rows 1-8, 10, 12-15, 17 agree with the sources as labelled. Rows 9 and 11: C5 and C7.

**C13 (row 16, anchor item 1 and the JSON anchor: time and angle are carried at different strengths).** Row 16 reads "The conserved totals energy and momentum are kept in each single Compton event, to 1.5×10⁻⁸ s in time and 20° in angle — OBSERVED". The sources carry it so:
- **In time, per event:** observed for each of 89 measured events, ±1.5×10⁻⁸ s (S7, with C11).
- **In angle:** observed as an excess at the angle and plane that per-event energy and momentum fix: 18 of 38 within 20°, with "at least a large part" in the authors' words and no evidence of a non-conforming β-ray (S4, C4); 56 and 61 against 7, 11 and 9 (S6a); "verified to within ±20°" (S6c). That the angle coupling holds in every single event is printed by Bothe and Maier-Leibnitz as agreement of the observed rate with strict coupling ("im Einklang mit der Annahme, daß sowohl die zeitliche als auch die Richtungskopplung eine strenge ist", p. 153), an inference that uses the IMPORT of C7.
- **Item 1 "in rate":** "the coupled fraction equals the fraction expected" → "agrees with": the sources print "ungefähr" (S3 p. 659) and "im Einklang" after a factor 2,8 (S6a p. 153).

Write row 16 as two rows: per event in time, OBSERVED (S7); in angle, OBSERVED as the excess (S4, S6a, S6c), with per-event strictness in angle carried by S6a's rate comparison (IMPORT rows 11 and C7) and by S4's finding of no non-conforming event. **Said plainly, as the no-watering-down requirement asks:** this lowers one line, the angle half of row 16, from "observed in each single event" to the strength the sources print; the per-event reading in angle is kept, with the source and the IMPORT it stands on named. Nothing is dropped: the time half, the rate agreement, and the charge bound stay.

**Laws the anchor uses (audit of the reading's list).** The reading lists Eq. (1) of S4, the Klein-Nishina formulas and the Poisson model as IMPORT. Add: v. Baeyer's measured response probability and the energy dependence assumed for it (S6a, C7); Ellis and Mott's one 2,65 e-MV quantum per ThC″ decay (already in row 11); Shankland's photon-theory "Expected" column (row 9); Borexino's Monte Carlo efficiency and quenching model (row 15). None of these carries the per-event time result of S7; they enter the rate comparisons.

**Notes (not corrections).**
- N3. Anchor item 1, "X-rays of tens of keV": not printed; the source prints a tungsten-anode tube at 70 kV direct voltage, filtered by 1 mm Al (S3 p. 641-643, OCR).
- N4. "What they do not fix", "inside the ~1 mm scattering region": the 1 mm is Compton and Simon's beam cylinder (S4 p. 296); the 1.5×10⁻⁸ s window is from S7, whose scatterer is a ½ in. stilbene cube crossed by a ⅛ in. beam.
- N5. Hofstadter and McIntyre, p. 24, on the earlier experiments: "The results of the quoted experiments rest on statistical interpretations of the data in which half (or more) of the coincidence observations were ..." (line continues on p. 24, not read further). This supports the reading's line that S7 is event by event where S3-S6 are excesses.
- N6. Registry 2.1 boundary: the reading leaves where and when inside the window the roll sits, and which outcome occurs, to registry 2.1; no source read here reaches below its window (H&McI p. 28: λ/c "of the order of 10⁻²⁰ second ... much beyond the limit of present technical skills"). Agrees.

---

## Premise table of this check

| # | Premise | Label |
|---|---|---|
| 1 | The page images and OCR texts of the eleven items, fetched by this checker | OBSERVED (the printed sources) |
| 2 | Leaf-to-page maps from archive.org `_page_numbers.json`, confirmed by the printed page numbers on the opened images | OBSERVED |
| 3 | Exact recomputation of the reading's arithmetic | DERIVED (arithmetic only) |
| 4 | 0,61 = 0,36 + 0,25 in C6 | a consistency check on printed numbers, not load bearing: C6 rests on the image |
| 5 | The German renderings, compared with the German | EXPLANATION |

Laws used by this check: none. Unreviewed laws or imports a correction rests on: none.

**Not checked here.** The Philosophical Magazine pages of BKS (the reading also did not see them); the Springer page of S3; the body of Shankland 1937; the papers on the reading's "not read at source" list.

**Downloads** (untrusted, nothing run): `sources/downloads_check/` folders `bks1924/`, `arxiv_1509.01223/`, and one folder per archive.org item (`sim_naturwissenschaften_1925-05-15_13_20/`, `sim_zeitschrift-fuer-physik-a-atoms-and-nuclei_zeitschrift-fuer-physik_1925_32/`, `sim_physical-review_1925-09_26_3/`, `sim_physical-review_1936-01-01_49_1/`, `sim_nature-uk_1936-02-22_137_3460/`, `sim_zeitschrift-fuer-physik-a-atoms-and-nuclei_1936_102/`, `sim_nature-uk_1936-07-04_138_3479/`, `sim_physical-review_1937-09-01_52_5/`, `sim_physical-review_1950-04-01_78_1/`), each with its OCR text and the image crops opened.
