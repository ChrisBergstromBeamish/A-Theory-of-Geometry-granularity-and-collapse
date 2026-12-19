# Reading: Evenson and others 1972, the speed of light from the frequency and wavelength of one laser line

18 December 2026 (fetches 19 December 2026 UTC). One reader (Claude), one source. Brief: `fixing\BRIEF_source_reading.md`. Inventory row: O-149 (`OBSERVATIONS_ON_FILE_v0.1.md`, section 1H); see also O-148.

## The source

- K. M. Evenson, J. S. Wells, F. R. Petersen, B. L. Danielson and G. W. Day (Quantum Electronics Division, National Bureau of Standards, Boulder), and R. L. Barger and J. L. Hall (National Bureau of Standards, Boulder), "Speed of Light from Direct Frequency and Wavelength Measurements of the Methane-Stabilized Laser", Physical Review Letters 29, number 19, 1346-1349 (6 November 1972). "(Received 11 September 1972)".
- DOI 10.1103/PhysRevLett.29.1346. The author list on the page has seven names; the inventory and the NIST catalog give five.

## How read

- **Read in full: all four pages (1346-1349), text, results and the 24 notes**, from page images that I made on this machine from NIST's scan.
- `readings\source_evenson_1972_untrusted\tf_nist_310.pdf`: from `https://tf.nist.gov/general/pdf/310.pdf` (the publication archive of NIST's Time and Frequency Division), 2026-12-19T04:24:04Z, HTTP 200, sha256 `6af328aa5de6ae01cfdcdd04d70fccd4c11d36cbac35e1498c27f283f76ed99a`. **It has no text layer** (pdftotext returns nothing), as the inventory says. Each page is one 1-bit image, 4999 × 6680, CCITT Group 4.
- How the pages were made readable: `readings\scripts_speed_of_light\ccitt_to_tiff.py` reads the PDF as bytes and wraps each page's image data, unchanged, in a TIFF header. `tif_to_png.ps1` has Windows' own imaging library (System.Drawing) decode it and write a PNG. Nothing from the PDF is run. The PNGs are in the source folder: `derived_p310_page01_w1600.png` to `derived_p310_page04_w1600.png`, and `derived_p310_page03_crop_results.png`, a crop of the result lines of p. 1348 at a higher scale. **No OCR is involved.** I read every digit from the pictures, and checked the result lines twice (whole page, then the crop).
- Also fetched: the NIST catalog page `https://www.nist.gov/node/747971` (redirects to `.../publications/speed-light-direct-frequency-and-wavelength-measurements-methane-stabilized-laser`), 2026-12-19T04:23:36Z, sha256 `564d43d129b6fa6bdf2bd24e512d785603f1db6adca7235787db128d3ad7e135`. It links no PDF. And `https://tf.nist.gov/general/pdf/311.pdf`, 2026-12-19T04:24:05Z, sha256 `9c14393d1d76d0788ddd5691f83ce4b391795c1979a0e9ac1b335cdd87ba9937`. That is a different paper, with a text layer: Evenson, Day, Wells and Mullen, "Extension of Absolute Frequency Measurements to the cw He-Ne Laser at 88 THz (3.39µ)" (this Letter's note 11). I read only its first lines.

## What was done

- The frequency chain (p. 1347, left column): "a chain of stabilized lasers and klystron frequency sources has allowed direct harmonic generation and frequency mixing from the National Bureau of Standards frequency standard upward to the CO2 laser at 29 THz (10.3 µm) and thence upward to the methane-stabilized laser at 88 THz (3.39 µm). Five different types of laser and five klystrons were used in the three-step measurement process." "An interpolating counter referenced to a cesium clock counted the X-band frequency at the base of the chain." The X-band klystron was phase locked to the 74-GHz klystron, which was locked to the HCN laser. "A times-12 multiplication brought a harmonic of the HCN laser to within 29 GHz of the free-running H2O laser frequency (at 28 µm), and the tens of megahertz beat note produced in this diode was measured on a spectrum analyzer and counter." "The H2O laser's third harmonic fell 19 GHz above the CO2 R(10) laser at 9.3 µm." The CO2 laser was "frequency stabilized to the central tuning dip (Lamb dip) of the saturated fluorescence in a low-pressure CO2 absorption cell." "All of the above described beat notes were measured simultaneously in this first step." Then R(10) to R(30) "was measured as the HCN laser's third harmonic +19.5 GHz". "The third harmonic of this laser's frequency falls 49 GHz short of the He-Ne laser (3.39 µm) stabilized to the saturated absorption peak in methane."
- The wavelength (p. 1347, right column): "the wavelength of the 3.39-µm line of methane has been measured with respect to the Kr86 6057-Å primary standard of length. Using a frequency-controlled Fabry-Perot interferometer with a pointing precision of about 2×10^-5 orders". Offsets ("beam misalignments, mirror curvatures and phase shifts, phase shift over the exit aperture, diffraction, etc.") "were carefully measured and then removed from the data with an uncertainty of about 2 parts in 10^9."
- The krypton line (pp. 1347-1348): the Kr86 line "is slightly asymmetric", "resulting in a small shift of effective wavelength with the order of interference". "in our experiment the apparent measured wavelength showed a fractional systematic dependence of ±1.1×10^-8 upon the mirror spacing". "Following Rowley and Hamon, a two-component model of the krypton asymmetry was used to analyze our data. This model reduced the standard deviation of the twenty wavelength measurements from 6.4 to 2.7 parts in 10^9, and shifted the point of fringe maximum intensity by 4.1 parts in 10^9. The deviations were improved somewhat further and the average wavelength red-shifted by 1.2 parts in 10^9 when we also assumed a radial dependence of the Doppler shift across the capillary bore of the krypton standard lamp."

## What an instrument registered (RAW)

The Letter prints **no raw reading at its digits**. What it says the instruments registered:
- the X-band frequency, "counted" by "An interpolating counter referenced to a cesium clock" (p. 1347);
- beat notes of "tens of megahertz", "measured on a spectrum analyzer and counter" (p. 1347). The other offsets are printed only as rounded sizes: "within 29 GHz", "19 GHz above", "+19.5 GHz", "49 GHz short";
- Fabry-Perot fringe positions, at "a pointing precision of about 2×10^-5 orders", in "twenty wavelength measurements" (p. 1347).

The individual beat frequencies, the X-band readings, the twenty wavelength values and the fringe orders are not in the Letter. The Letter refers them to note 8 ("to be published") for the frequency and to notes 12 and 20 ("to be published") for the wavelength.

## What came through a model

Every number at its printed digits; place in brackets.

| Number | As printed | Through what | Place |
|---|---|---|---|
| CO2 R(10) frequency | "32.134 266 891(24) THz" | the first step of the chain: beat notes and harmonic numbers summed from the cesium-referenced X-band | p. 1347 |
| CO2 R(30) frequency | "29.442 483 315(25) THz" | R(10) and "the HCN laser's third harmonic +19.5 GHz" | p. 1347 |
| Methane-line frequency | "88.376 181 627(50) THz" ([F1^(2) component of P(7)]); "(δν/ν = ±6×10^-10)" | the third step: the third harmonic of R(30) and the 49 GHz offset; "The (1 standard deviation) error estimates result from careful analysis of both random and possible systematic effects" (note 8) | pp. 1346 (abstract), 1347, 1348 |
| Wavelength, krypton maximum-intensity point | "λ = 33 922.314 04 Å" | Fabry-Perot comparison with Kr86, offsets removed, the two-component asymmetry model, the assumed radial Doppler dependence, and the defined value applied at the maximum-intensity point | p. 1348 |
| Wavelength, krypton center of gravity | "λ = 33 922.313 76 Å"; "δλ = ±1.2×10^-4 Å or δλ/λ = ±3.5×10^-9 for both of these results" | as above, the defined value applied to "the center of gravity of the Kr line" | p. 1348 |
| The defined krypton wavelength | "(6057.802 105 Å)" | the definition of length in use ("The present krypton-based length definition was adopted only in 1960!") | p. 1348 |
| Wavelength adopted | "λ = 3.392 231 376(12) µm (δλ/λ = ±3.5×10^-9)" | "we adopt the arbitrary convention that the defined wavelength is to be applied to the center of gravity of the krypton line" | pp. 1346, 1348 |
| Speed of light | "c = 299 792 456.2(1.1) m/sec (δc/c = ±3.5×10^-9)" | "Therefore," after λ and ν; the premise: "The product of the frequency and wavelength of an electromagnetic wave is the speed of propagation of that wave." (p. 1346); abstract: "Multiplication yields the speed of light" | pp. 1346, 1348 |
| Speed of light, other convention | "[c_max I = 299 792 458.7(1.1) m/sec]"; "is increased by 8.3 parts in 10^9" | the maximum-intensity point of the Kr line chosen | p. 1348 |
| Uncertainties | "The uncertainties quoted are 1-standard-deviation (68% reliance) estimates and include both random and residual systematic uncertainties." | | p. 1348 |

My arithmetic check (exact, on the printed digits only): 3.392 231 376 µm × 88.376 181 627 THz = 299 792 456.206 184 128 752 m/s, which the Letter prints as 299 792 456.2. With 3.392 231 404 µm (from 33 922.314 04 Å) the product is 299 792 458.680 717 214 308 m/s, printed 299 792 458.7. The ratio 33 922.314 04 / 33 922.313 76 − 1 = 8.254 153 946 602 727 254 533 831 067 306 300 394 292 × 10^-9 (40 significant digits), printed "8.3 parts in 10^9".

## The numbers the map asks about

The map does not name this Letter. The inventory row O-149 asks for "C, the measured value of 1972":
- c = 299 792 456.2(1.1) m/sec: THROUGH A MODEL. It is the product λν, by the premise the Letter states on p. 1346. λ comes through the krypton definition, an asymmetry model, an assumed radial Doppler dependence and an "arbitrary convention". ν comes through the frequency chain from a cesium clock.
- ν = 88.376 181 627(50) THz: THROUGH A MODEL (the chain's sum of harmonics and beat notes; its error analysis is in note 8, not in the Letter). It is the nearer of the two to the readings.
- λ = 3.392 231 376(12) µm: THROUGH A MODEL (above).

## What is independent of what

- ν and λ are separate measurements of the same laser line, with different instruments (the frequency chain against a cesium clock; the Fabry-Perot against the krypton lamp). The value c uses both, so c tests neither.
- Giacomo's wavelength (note 21), "33 922.313 76 Å", is a separate measurement. The Letter: "his quoted result ... is identical to ours for our case where the defined Kr wavelength is applied to the line center of gravity". It adds: "he does not state his reference-point convention".
- Two values of c that the Letter quotes and that are independent of these readings: "the previously accepted value of c = 299 792 500(100) m/sec" (note 13, Froome 1958, "a stable electromagnetic oscillator" at "72 GHz") and Bay, Luther and White (note 9), "299 792 462(18) m/sec".
- The two wavelengths (maximum-intensity point and center of gravity) come from the same readings; they differ by the choice of reference point only.

## What the Letter does not say

- Any raw reading at its digits (beat frequencies, the X-band readings, the twenty wavelength values).
- Whether the Fabry-Perot was in vacuum, and any correction for a medium. The word "vacuum" appears only in the remark on a possible new definition of the metre ("the distance light travels in one second in vacuum", p. 1348).
- Any timing of light over a path. The speed is not obtained from a distance and a time; it is the product λν of one continuous laser line.
- Any test of the speed's dependence on direction, on frequency or on the motion of the source. It cites earlier limits on direction (note 2) and frequency (note 3, "Δc/c ≤ 5×10^-18 over the range λ = 0.25 to 0.55 µm") and does not test them.
- The full error budget of either measurement (notes 8, 12, 20: "to be published").

## Answers to the questions of the task

1. **The frequency and the wavelength, each with how it was measured and its uncertainty.** ν = 88.376 181 627(50) THz (δν/ν = ±6×10^-10), by harmonic generation and mixing in a chain of lasers and klystrons starting from the X-band frequency read against a cesium clock (p. 1347). λ = 3.392 231 376(12) µm (δλ/λ = ±3.5×10^-9), by a frequency-controlled Fabry-Perot against the Kr86 6057-Å line, with the defined value applied to the krypton line's center of gravity "by arbitrary convention" (pp. 1347-1348). No raw reading is printed for either.
2. **What does the Letter conclude, and by which steps?** "Multiplication yields the speed of light c = 299 792 456.2(1.1) m/sec, in agreement with and 100 times less uncertain than the previously accepted value. The main limitation is asymmetry in the krypton 6057-Å line defining the meter." (abstract, p. 1346). Measured: ν (through the chain) and λ (through the interferometer and the krypton definition). Taken as a premise: "The product of the frequency and wavelength of an electromagnetic wave is the speed of propagation of that wave." Taken from models and conventions: the two-component krypton asymmetry model (Rowley and Hamon), the assumed radial Doppler dependence, and the center-of-gravity convention.
3. **RAW and THROUGH A MODEL.** RAW: only what the instruments registered, in words (the X-band frequency read against a cesium clock, beat notes, fringe positions); no raw number is printed. THROUGH A MODEL: ν, λ (both conventions), c, c_max I.
4. **What the Letter does not show that the row says or implies.** Row O-149: "C, the measured value of 1972" | "not read" | NAMED ONLY ("the publisher refused the request; the NIST copies have no text layer") | "NOT STATED". The Letter does not measure c directly: "Multiplication yields the speed of light" (p. 1346), by the stated premise c = λν. So "the measured value" is a product of two measured values through a model, and the row's "NOT STATED" for the model can now be filled. Its value also depends on a convention that the Letter calls "arbitrary": 299 792 456.2(1.1) at the center of gravity, 299 792 458.7(1.1) at the maximum-intensity point (p. 1348). The row's "the NIST copies have no text layer" is true of `tf.nist.gov/general/pdf/310.pdf`, but the copy is readable here at every digit by the route above. Row O-148's anchor, "OBSERVED: wavelengths and frequencies of laser light, C = λν", matches the Letter in this: the Letter OBSERVES λ and ν separately, and C = λν is the Letter's stated premise, not an observation.

## Not read

- The papers the Letter sends its details to (notes 8, 12, 20: "to be published"; the companion letters in Applied Physics Letters 22 (1973) appear in NIST's archive as `tf.nist.gov/general/pdf/312.pdf` and `851.pdf`, named by a search, not fetched).
- `tf_nist_311.pdf` beyond its first lines (a different paper).
