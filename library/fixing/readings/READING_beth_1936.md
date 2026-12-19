# Reading: Beth 1936, the torque of polarized light on a hanging quartz plate

18 December 2026 (Pacific). Read and written by Claude (a reader for the lead). A reading at the source for the plan of fixing the three objects (`../README.md`). It reports what the paper says. It does not judge the author's theory and does not compare with it.

## 1. The source

Richard A. Beth (Worcester Polytechnic Institute, and Palmer Physical Laboratory, Princeton University), "Mechanical Detection and Measurement of the Angular Momentum of Light", Physical Review 50, 115 to 125 (15 July 1936), "(Received May 8, 1936)". DOI 10.1103/PhysRev.50.115 (from the publisher's page; the scan prints no DOI). Additional measurements by Mr. Wilbur Harris at Princeton.

## 2. How read

- **The copy:** `source_beth_1936_untrusted\aps_pdf_PhysRev.50.115.pdf`, 1,021,955 bytes, sha256 `44f955a686b4e4fc35fee688a04085ed6965ceb5d6e490814a8674dc313a881f`, fetched from `https://journals.aps.org/pr/pdf/10.1103/PhysRev.50.115` with one plain request, generic client name, on 19 December 2026 04:00:30 GMT; the answer was HTTP 200, `application/pdf`; headers saved beside it. The publisher's abstract page (`aps_abstract_PhysRev.50.115.html`, fetched 03:54:06 GMT, sha256 `f5ee05917059acb221def8013d46fae71fe963abbd1891921209f4f14fe7da44`) showed the PDF link and the line "Access Provided by APS Public Access Program" followed by a library's name; no login was asked.
- **What was read:** the whole text layer of that file (`derived_pdftotext_layout.txt`, 833 lines, 62,572 bytes, made with `pdftotext -layout`, sha256 `33b12531cceb9428c9da6aeb0af9f0b15bec449c990a9a9b15dd083c74bc5370`), all eleven printed pages, once. The `-raw` mode of the same tool was used only to check the exponents (item below); it reads them no better.
- **What was not seen:** the pages as images. This machine cannot turn PDF pages into pictures. Figures 1 to 9 were not seen; only their captions and the text that refers to them. **Every measured torque of the about 120 determinations is shown only as a point in Figs. 6, 8 and 9; none is printed as a number in the text.** The readings a_ν of Fig. 5 are printed only inside that figure, whose text layer is illegible.
- **The exponents are unreadable.** The file is a scan, and its text layer drops the powers of ten: every torque, torsion constant and pressure appears as "8.52X10 '", "1.26 X 10 8", "3.97&10 '", "10.1&(10 '", "1.50X 10 s", "0.29X10 '", "0.24&(10 '", "0.054&(10 '", "0.34X10 '", "0.073&(10--'", "10 ' mm of mercury". Below, these are written "× 10^?" with the mantissa as printed. They are not filled in from anywhere else. A check on the printed digits: 1.26 × 0.315 = 0.3969, and the paper prints the torque change as 3.97, so the mantissas agree (the exponent must then be one lower than that of 1.26, which the scan does not show).
- **Equations:** most are garbled in the text layer. Only those whose symbols can be read with fair confidence are written below, and they are marked as read from a garbled layer.
- **Quotations.** Where the text layer plainly misreads a letter, the quotation is written as the word reads ("reHected" as "reflected", "resonarice" as "resonance", "3f" and "3II" and "3E" as "M", the plate's name in Fig. 3, "8" as "B" where the text names the bottom plate). No number is changed; doubtful characters are named.

## 3. What was done

- **The idea**, in the paper's words: "The basic idea used in detecting and measuring the effect is to observe the deflection of a quartz wave plate hung from a fine quartz fiber when suitably polarized light is sent through the plate." (p. 117)
- **The pendulum.** "the one-inch circular wave plate M hanging at the bottom of the quartz fiber"; the torsional period "about ten minutes" (first fibre); "The fiber is about 25 centimeters long" (p. 118). Second fibre: "The period in the latter case was about nine minutes" (p. 121).
- **The chamber.** Copper, "three inches in diameter with walls one-half inch thick"; "According to the rated air calibration of the Western Electric ionization gauge, pressures below 10^? mm of mercury existed in the chamber while the effect was being measured" (p. 118; exponent unreadable).
- **The light.** "Light from a three-millimeter tungsten ribbon filament" is focused by a fused quartz lens "10.7 centimeters in diameter" through a Nicol prism, the lower plate B, a quartz window W and the hanging plate M, onto "the reflecting layer of aluminum on the top of the upper plate T". "The maximum deviation of the light from the vertical was about 1.0'" (the mark after 1.0 is printed as "'"; whether it is a degree or a minute of arc is not readable). A copper disk d, "one-quarter inch", in the window's middle keeps light off the fibre (p. 118).
- **The plates.** "For a certain wave-length λ₀, B and T are quarter wave plates with their axes as shown at 90° to those of the hanging half-wave plate M." Light passes up through B and M, is reflected at T, and passes down again. "Thus the angular momentum delivered per second to the half-wave plate M is almost four times what could be obtained by simply absorbing the same amount of circularly polarized light." (pp. 118, 119) "By a series of trial calculations λ₀ = 1.2 μ was chosen to make the light torque a maximum" (text layer "λ ~ --1.2 p"). The plates were made "to within a few percent of the specified thickness" (p. 119).
- **The variable.** The bottom plate B, outside the vacuum, can be turned between two stops "while observing the swing of the pendulum (with a telescope placed in front of the apparatus)" (p. 118). Turning it 90° reverses the torque at λ₀ (p. 119).
- **Tests against spurious torques** (p. 120): the change in torque for "a ten-percent change in filament current" against the lateral position of the beam (micrometer screws "calibrated in thousandths of an inch"); "the filament current was held constant to better than one percent"; "When the bottom plate was removed, or when it was replaced by a fused quartz plate, rotation in the same manner produced no measurable effect." Harris "investigated very thoroughly whether any effects were obtainable in the absence of the bottom plate, and found absolutely nothing" (p. 122).
- **The first trial.** "The apparatus ... showed the effect in the predicted direction and of about the predicted magnitude at the first trial on July 10, 1935." (p. 120)

## 4. What an instrument registered

1. **The end points of the swing.** "At the top of Fig. 5 are given the readings a_ν (ν = 0, 1, 2, ...) in centimeters on the scale (338 centimeters from the fiber axis) corresponding to the end points of the swing of the torsional pendulum. Tenths of millimeters on the scale could be estimated by means of the cross hairs in the telescope." (p. 120) The values a_ν are only in Fig. 5 (not legible).
2. **The schedule.** B in the position of Fig. 3 ("θ = 45°, right stop R") for a₀ to a₄; turned "90° to the left (to θ = −45°, to left stop L) at the instant at which the end point a₅ was read", so that the change opposed the swing; back at a₆; and so on in "antiresonance" and "resonance" series with "drift" readings between (pp. 120, 121).
3. **The plate thicknesses,** measured "by means of a Babinet type compensator with sodium light", "in wave plates for sodium light": "T = 0.649, M = 1.051, B₁ = 0.535 (my torque measurements), B₂ = 0.454 (Harris' torque measurements)" (p. 123; the text layer prints "3E= 1.051, Bz --0.535 ..., 82=0.454"; the names M, B₁, B₂ are read from the context).
4. **The spectral energy** (Harris): with "a rocksalt spectrometer and thermocouple arrangement Mr. Harris compared the amount of radiation from a black body at a known temperature (radiation from the interior of a furnace made out of an alundum cylinder 2½ inches in diameter and a foot long at 766°C and 784°C was used) with the amount of radiation coming through the Nicol in the same solid angle at intervals of 0.1 μ for each of six different lamp currents" (p. 123; "2-',inches" in the text layer, read as 2½).
5. **The number of determinations.** "I made about 80 determinations during July, August and September, 1935, and Mr. Wilbur Harris made about 40 determinations during October, November and December, 1935, after I had left Princeton. Each of us worked in the absence of the other, and each made determinations of the three types to be described." Each point "is derived from observations over a period of one and one-half to two hours" (pp. 121, 122).
6. **The three types,** each a torque change plotted against one variable (pp. 122 to 125): type I (Fig. 6) against "filament temperatures as determined by the current through the lamp", B turned between θ = 45° and θ = −45°; type II (Fig. 8) against the angle θ of the plane of polarization, lamp current constant; type III (Fig. 9) against the position of the right stop, "The left stop was fixed at −94°" (text layer "--94-").

## 5. What came through a model

**From the swing to x.** "From the end-point readings taken according to such a schedule 4A_ν and 4Z_ν were calculated" (sums of three successive end points with weights 1, 2, 1; the signs of the A_ν sum are not cleanly readable). "Since the torsional amplitude of the pendulum was at most a few degrees, we may assume that the light torque on M was a constant for a given position of the bottom plate B. We may consider a change in the position of the bottom plate to be equivalent to a change in the equilibrium position about which the torsional pendulum executes its oscillations. Let x be the corresponding change in scale reading. Careful consideration shows that, leaving damping out of account, the change in A_ν per cycle must then be 2x during "resonance" or "antiresonance" sequences. With a small amount of damping, x is therefore very nearly equal to the average of the rates of change of A_ν per half cycle during "resonance" and "antiresonance." For example, in Fig. 5, the magnitudes of the slopes A and B, by least squares, are 0.341 and 0.289 centimeter per half-cycle, respectively. Hence x = 0.315 centimeter." (p. 121) The average (0.341 + 0.289)/2 is exactly 0.315.

**From x to a torque.** "K for the first pendulum, with which the measurements of Fig. 5 were taken, was 8.52 × 10^? dyne-cm/radian, or 1.26 × 10^? dyne-cm/scale centimeter. Hence the change in light torque in Fig. 5 was 3.97 × 10^? dyne-cm." The second fibre: "K was 10.1 × 10^? dyne-cm/radian or 1.50 × 10^? dyne-cm/scale centimeter." (p. 121) **How K was found is not said** in the text read.

**The predicted torque.** The paper's theory, in its words:
- "The electromagnetic theory of the torque exerted by a beam of polarized light on a doubly refracting plate which alters its state of polarization is summarized." (abstract) The section heads "ELECTROMAGNETIC FIELD THEORY" [SOURCE TERM] and "QUANTUM THEORY". Following "Sadowsky and Epstein", the torque per unit volume is "l = P × E = (D × E)/4π" (Eq. 1), "produced by the action of the electric field on the polarization of the medium" [SOURCE TERM], and the torque per unit area between depths z₁ and z₂ is Eq. 3, read from a garbled layer as L = −(A/4π)² n λ sin 2θ (sin 2Δ₂ − sin 2Δ₁) (p. 115).
- "It is worth observing that (3) may be derived from the quantum theory by assigning an angular momentum or spin of ħ (−ħ) to each photon of left (right) circularly polarized light, the spin axis being in the direction of propagation of the light." (p. 116) The step also uses "the conservation of angular momentum and Fresnel's expressions for the amplitudes of the reflected and transmitted waves".
- "The value (6) of the angular momentum, which is independent of the quantum constant ħ, can be derived from the linear momentum (Poynting vector divided by c) in a finite beam, but the elementary method given is more descriptive in bringing out the fact that the quantum theory leads to the same value (3) as the wave theory for the torque on a section of a crystal." (p. 116; the text layer prints ħ here as "k".) "Hence both the field and the quantum theories predict the same value for the effect which has been measured in the present experiment." [SOURCE TERM] (pp. 116, 117)

**What goes into the predicted curves** (pp. 119, 122 to 124): Eq. 8, the torque as a sum over beams and wave-lengths of torque factors (Eq. 9, Fig. 7) times energy factors J_k; the plate retardations calculated from the compensator readings and "the known values of the refractive indices of quartz" (International Critical Tables, VI, 341-342); "Edison Pettit's values for the reflectivity of aluminum"; "Fresnel's expressions"; absorption in the plates neglected. The energy factors two ways: curve A from Harris's spectrometer readings, "computed in absolute terms from these measurements using calculated values of black body radiation, Lambert's law, and constants of the optical system", summed "for 0.1 μ intervals from 1.0 μ to 2.0 μ inclusive"; curve B from "the tungsten emissivities given by Forsythe and Worthing", summed for 0.2 μ intervals from 0.8 μ to 2.0 μ, and "The results must be reduced by about 15 percent to give the curve B in Fig. 6". The lamp temperatures, "1948°, 2069°, 2297°, 2506°, 2701° and 2879° absolute", come from "the current-temperature calibration of the lamp which was extrapolated from one value at 2941° absolute by comparison with the calibration for a similar lamp".

**The agreements the paper reports, as root-mean-square deviations of measured torques from curves** (all with unreadable exponents):

| Type | Curve | Printed value | Place |
|---|---|---|---|
| I | A (spectrometer energies) | "0.29 × 10^? dyne-centimeter" | p. 124 |
| I | B (Forsythe and Worthing, reduced about 15 percent) | "0.24 × 10^? dyne-centimeter" | p. 124 |
| I | C, "empirically fitted to the upper nine of Harris' torque measurements" | "0.054 × 10^? dyne-centimeter"; "Half of the circles lie within one percent of this curve." | p. 124 |
| II | the computed sine curve (Harris's values) | "0.34 × 10^? dyne-centimeter" | p. 124 |
| III | the curve from the torque factors of Fig. 7 | "0.073 × 10^? dyne-centimeter" | p. 125 |

The paper adds: "It should be emphasized that the uncertainties in B leave the absolute value in considerably greater doubt than in the case of A." And: "An important conclusion from Fig. 6 is, however, that the slope and shape of the theoretically determined curves A and B agrees within the limits of error with the trend of the measured torque values." Type I is "a test of the factors λJ_k/2πc", type II "to test the factor sin 2θ", type III "in the main a test of the phase factors (sin 2Δ₁ − sin 2Δ₂)". Taking C as a calibration, the lamp temperature could be found "with a probable error of about 7°" (p. 124).

**The conclusion, in the paper's words** (p. 125): "The change in the angular momentum of polarized light in passing through a crystal plate has been detected and measured with the apparatus described. This conclusion rests on the fact that the measured effect agrees in sign and, within the limits of error, in magnitude with the effect as predicted both by the wave and by the quantum theories of light. In particular it has been shown that the effect varies as required by the theory with each of three experimental variables studied: filament temperature (light intensity), azimuth of the plane of polarization, and position of the bottom plate."

## 6. RAW, and THROUGH A MODEL

| Statement | Which |
|---|---|
| Turning the bottom quartz plate between its stops shifts the swing of the hanging plate; the shift reverses with the sense of the turn and can drive the swing in resonance. | RAW (end points on a scale 338 cm away, tenths of a millimetre estimated) |
| With B removed, or replaced by fused quartz, turning produces no measurable effect. | RAW (a null reading) |
| In Fig. 5 the amplitude slopes are 0.341 and 0.289 cm per half-cycle. | RAW in substance (least-squares slopes of plotted end-point sums) |
| x = 0.315 cm, the shift of the equilibrium position. | THROUGH A MODEL: the paper's analysis of a damped torsional pendulum under a stepped constant torque |
| The torque change of Fig. 5 is 3.97 × 10^? dyne-cm; all other torques. | THROUGH A MODEL: x times a torsion constant K whose determination the text does not describe |
| Plate retardations T = 0.649, M = 1.051, B₁ = 0.535, B₂ = 0.454 sodium wave-lengths. | RAW (compensator readings with sodium light) |
| Retardations at other wave-lengths. | THROUGH tabulated refractive indices of quartz |
| The predicted torques (curves A, B, the sine curve, Fig. 9's curve). | THROUGH A MODEL: Eq. 3 of the wave theory (or the equivalent photon assignment), Fresnel's expressions, tables of quartz and aluminium, and energy factors from black-body radiation, "Lambert's law" and a lamp calibration extrapolated from one point |
| Measured and predicted agree in sign and, within error, in magnitude, and vary alike with three variables. | THROUGH A MODEL: a comparison of THROUGH-A-MODEL torques with THROUGH-A-MODEL predictions |
| Each photon carries ħ (−ħ) of angular momentum. | NOT MEASURED: the paper's alternative derivation of the same prediction, which it says is "independent of the quantum constant ħ" |

## 7. What is separate from what

The two observers worked apart, with different bottom plates (B₁, B₂), and each made all three types. Type I uses two independent sets of energy factors (A, B), and the paper notes that the trend of A does not depend on the lamp calibration while that of B does. Every torque value, from both observers, passes through the torsion constant of its fibre; a fault in K would shift all values of that fibre alike, and the text read does not say how K was found. Curve C is fitted to Harris's own points, so its 0.054 deviation tests only smoothness, not the prediction.

## 8. What the paper does not say

- **No value of J, and no measurement of ħ or of a number of photons.** The paper says the quantum assignment and the wave theory give "the same value" and that value (6) "is independent of the quantum constant ħ". The word "spin" stands once, as the quantum theory's assignment ("an angular momentum or spin of ħ (−ħ) to each photon").
- **No measured torques printed as numbers** apart from the single example of Fig. 5; the about 120 determinations are shown only as points in figures.
- **No ratio of measured to predicted magnitude printed** in the text; the agreement is given as root-mean-square deviations and in the figures.
- **No method for the torsion constant K** in the text read.
- **No circular polarization throughout:** "In general the light will be elliptically polarized in each space between the plates" (p. 119); circular only at λ₀.

**Our inventory's row beside the paper.** Row O-027 of `../OBSERVATIONS_ON_FILE_v0.1.md` (from the census, CEN-0001; OC-23) reads: "The torque that circularly polarized light exerts on quartz wave plates hung from a torsion fibre was measured in about 120 determinations by two observers", value "γ J = 1", marked "OBSERVED through a QED model", premise "classical electromagnetic model of light: transverse waves, a component of +-1 per circularly polarised quantum, angular ...".

| The row | The paper |
|---|---|
| "The torque that circularly polarized light exerts" | What was measured is the change in torque on one hanging half-wave plate when the bottom plate is turned between stops. The light between the plates is "in general" elliptically polarized; circular at λ₀ only. |
| "quartz wave plates hung from a torsion fibre" | One plate (M) hangs from the fibre. B is outside the chamber and turned by hand; T is fixed above. |
| "about 120 determinations by two observers" | As the paper says: about 80 by Beth, about 40 by Harris, each working "in the absence of the other". |
| "γ J = 1" | Not in the paper. It assigns "ħ (−ħ) to each photon" as one way of deriving the prediction and says the predicted value "is independent of the quantum constant ħ"; the wave theory gives the same. The step to J = 1 is the row's own. |
| "OBSERVED through a QED model" | The paper uses the classical theory of Sadowsky and Epstein and an elementary photon assignment; it names no quantum electrodynamics. |

## 9. Not read

The figures as images (Figs. 1 to 9), and so every plotted torque and every end-point reading a_ν; the papers it cites (Sadowsky; Epstein; Poynting 1909; Beth 1935; Holbourn 1936; the International Critical Tables; Pettit; Forsythe and Worthing); the footnoted derivation in Schuster and Nicholson. The exponents of all torques, torsion constants and the chamber pressure, which the scan's text layer does not give.
