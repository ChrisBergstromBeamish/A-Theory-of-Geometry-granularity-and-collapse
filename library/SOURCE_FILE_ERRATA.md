STATE (ANCHORS-FIX, Fri 4 December 2026, 12:28 PST by `date`): DONE. Every error that `library\CHECK-ANCHORS.md` found in the source files (the axioms folder's `ANCHORS_v0.2.md`, the three object files, and `OBSERVATIONS_v0.1.md`), and three more found while applying its corrections, each with its line, its printed text, the correct value and its evidence. For the next versions of those files, written as new files beside the old ones; nothing here edits a file, and nothing in the axioms folder changed. THEORY_COMMON read. Next: the controlling session's fix round.

# Errata of the source files, for their next versions

Folder of the source files: `LEAN\patterns\reports\unified\axioms_premises\` (AX). Each entry gives the correction of `CHECK-ANCHORS.md` section 6 that it carries (C1 to C12), or the check's section 5 (E13), or says that it was found while applying the corrections and is not in the check (E14 to E16). Text between “ and ” is the file's own, checked by script, character for character, against the line given. Where a value is evaluated, it was evaluated with mpmath at 80 digits, and the digits shown are stated (item 11 of the physics working notes: the stored value stays full). In candidate 2 (`library\ANCHORS_candidate2.md`) each correction is applied and marked [Cn].

| Entry | Carries | File and line | In short |
|---|---|---|---|
| E1 | C1 | ANCHORS_v0.2.md:88; OBJECT_GEOMETRY_v0.1.md:626; OBSERVATIONS_v0.1.md:55; OBSERVATIONS_v0.1.md:56; OBSERVATIONS_v0.1.md:57 | G: the anchors file names Cavendish 1798 and writes no value; the Geometry's X-j says NOT FIXED |
| E2 | C2 | ANCHORS_v0.2.md:87; OBJECT_GEOMETRY_v0.1.md:439; OBJECT_GEOMETRY_v0.1.md:459; OBSERVATIONS_v0.1.md:47 | The SI second and metre beside AN-3 (an addition: no line is wrong) |
| E3 | C3 | OBJECT_GEOMETRY_v0.1.md:480; OBSERVATIONS_v0.1.md:31; OBSERVATIONS_v0.1.md:34 | Millikan 1916: the files say the source prints no uncertainty for the slopes |
| E4 | C4 | OBJECT_GEOMETRY_v0.1.md:481; OBSERVATIONS_v0.1.md:89 | Millikan 1913: the kind of e's ± and b's printed bound are missing |
| E5 | C5 | ANCHORS_v0.2.md:85 | The published-charge route: "no uncertainty ... is given in the source quoted" |
| E6 | C6 | ANCHORS_v0.2.md:95; OBSERVATIONS_v0.1.md:121 | AN-11 lists κ_Q among the constants not yet fixed |
| E7 | C7 | OBJECT_GEOMETRY_v0.1.md:463; OBSERVATIONS_v0.1.md:70; OBSERVATIONS_v0.1.md:74 | The clocks at two heights: the distances and the two-way height |
| E8 | C8 | ANCHORS_v0.2.md:86; OBJECT_GEOMETRY_v0.1.md:457; OBSERVATIONS_v0.1.md:41 | C's number: "named from memory, sources not read in" |
| E9 | C9 | ANCHORS_v0.2.md:94; OBJECT_GEOMETRY_v0.1.md:505; OBSERVATIONS_v0.1.md:114 | c/a: three-digit displays only, and the reduction not named |
| E10 | C10 | OBJECT_GEOMETRY_v0.1.md:463; OBSERVATIONS_v0.1.md:74 | g: a rounded value with no word of its rounding |
| E11 | C11 | OBJECT_COLLAPSE_v0.1.md:336 | λ_μ: a display; and no anchors-file entry for MuLan |
| E12 | C12 | ANCHORS_v0.2.md:89; OBJECT_GEOMETRY_v0.1.md:460 | "far away": the general form at infinite distance |
| E13 | CHECK-ANCHORS section 5, F2.7 | OBSERVATIONS_v0.1.md:34; OBSERVATIONS_v0.1.md:294 | Which Millikan route fixes: the observations file is out of date |
| E14 | found while applying C5; not in the check | ANCHORS_v0.2.md:85; PRINCIPLES_DRAFT_v0.6.md:81; edition1_candidate\PRINCIPLES_DRAFT_v0.7_candidate.md:76 (added by SERIES-ALIGN-7, queue AX1) | The twenty-digit figures built on the route's nine-digit display |
| E15 | found while applying C3; not in the check | OBSERVATIONS_v0.1.md:31 | The lithium slopes are given as Table III's |
| E16 | found while applying C12; not named by the check | OBJECT_GEOMETRY_v0.1.md:464; OBSERVATIONS_v0.1.md:63 | "far away" at two more lines |
| E18 | queue K1 (SERIES-ALIGN-3); `lib-anchors` T.4.2 | ANCHORS_v0.2.md:91 | AN-7: "fixes" → "tests"; κ_Q = 2πe/h exactly |
| E19 | `lib-anchors` T.4.1; written by DATA-1 (5 December 2026) | ANCHORS_v0.2.md:85; PRINCIPLES_DRAFT_v0.6.md:81; edition1_candidate\PRINCIPLES_DRAFT_v0.7_candidate.md:76 (added by SERIES-ALIGN-7, queue AX1) | the sodium-slope route's twenty-digit figures, recomputed at full precision from Table XX and the printed slope |
| E20 | queue S2 (SERIES-ALIGN-3); `space-spin` H2 | DEFINITIONS_ATTRIBUTES_v0.1.md:230; DEFINITIONS_ATTRIBUTES_v0.1.md:244 | DEF S-1 SP1a: the PROVED witness `spin_axis_witness_goal` is missing |
| E21 | queue R2 (SERIES-ALIGN-3); `space-gravitational-coupling` H6 | DEFINITIONS_ATTRIBUTES_v0.1.md:317 | DEF G-2 GB1: the tide, one item at three places; c3 replaces all three |

## E1. G: the anchors file names Cavendish 1798 and writes no value; the Geometry's X-j says NOT FIXED · C1

**Printed now:**

- “Cavendish 1798 torsion readings: a calibrated torsion contrast, G = κ_tor Δθ/ΔS, through the reductions L7 and L8 (IMPORT)” (ANCHORS_v0.2.md:88)
- “the absolute gravitational normalization” (ANCHORS_v0.2.md:88)
- “Cavendish 1798, Phil. Trans. 88, 469” (OBSERVATIONS_v0.1.md:55)
- “The absolute gravitational normalization G, through the torsion contrast G = κ_tor Δθ/ΔS with the Earth's size and surface acceleration.” (OBSERVATIONS_v0.1.md:56)
- “OBSERVED, used as the anchor, through L7 and L8 (IMPORT).” (OBSERVATIONS_v0.1.md:57)
- “NOT FIXED on file” (OBJECT_GEOMETRY_v0.1.md:626)
- “no value of G is written in OBS or ANCHORS” (OBJECT_GEOMETRY_v0.1.md:626)

**Correct:** AN-4 fixes G as CODATA 2022 prints it: G = 6.674 30 × 10⁻¹¹ m³ kg⁻¹ s⁻², standard uncertainty 0.000 15 × 10⁻¹¹ m³ kg⁻¹ s⁻² (concise "6.674 30(15) x 10-11 m3 kg-1 s-2"; relative "2.2 x 10-5" as printed). Anchor: the laboratory readings joined by CODATA's least-squares adjustment (readings OBSERVED; adjustment IMPORT, P9 of `doc6\reference\CONSTANTS.md`). State FIXED, in AN-4 and in the Geometry's X-j. Cavendish 1798 and Poynting 1894's correction stay as history, never as the value. Keep the flag on GR1 (one universal G inside each reduction is GR1) and Document 6's sentence: "This step is not yet understood. Until it is, N1 holds for G only as "G is the laboratory's reading"."

**Evidence:**

- “"6.674 30 x 10-11 m3 kg-1 s-2" | "0.000 15 x 10-11 m3 kg-1 s-2"” (doc6\reference\CONSTANTS.md:174)
- “"2.2 x 10-5"; "6.674 30(15) x 10-11 m3 kg-1 s-2"” (doc6\reference\CONSTANTS.md:175)
- “The decision (the author, 3 December 2026, msg_1225: "yes"): G is carried exactly as CODATA 2022 prints it, with its printed standard uncertainty. No digit is cut and none is padded.” (doc6\reference\CONSTANTS.md:184)
- “"6.674 30(15) x 10-11 m3 kg-1 s-2", "Source: 2022 CODATA"” (CHECK-ANCHORS.md:29)
- THEORY_COMMON section 2a (the value of G: settled)

## E2. The SI second and metre beside AN-3 (an addition: no line is wrong) · C2

**Printed now:**

- “NOT YET REGISTERED” (ANCHORS_v0.2.md:87)
- “NOT YET REGISTERED.” (OBSERVATIONS_v0.1.md:47)
- “length unit (convention or number)” (OBJECT_GEOMETRY_v0.1.md:439)
- “time unit (convention or number)” (OBJECT_GEOMETRY_v0.1.md:459)

**Correct:** Beside AN-3, which stays NOT YET REGISTERED, carry the SI units, exact by definition (DEFINITION, IMPORT): Δν_Cs = 9 192 631 770 Hz (the second); C = 299 792 458 m s⁻¹ (the metre, with the second). No uncertainty. The Geometry's M3-e and 1-f carry them beside their NOT FIXED state.

**Evidence:**

- “the unperturbed ground state hyperfine transition frequency of the caesium 133 atom ΔνCs is 9 192 631 770 Hz,” (doc6\reference\CONSTANTS.md:172)
- “the speed of light in vacuum c is 299 792 458 m/s,” (doc6\reference\CONSTANTS.md:171)
- “It is defined by taking the fixed numerical value of the speed of light in vacuum c to be 299 792 458” (doc6\reference\CONSTANTS.md:93)
- “The numerical values of the seven defining constants have no uncertainty.” (CHECK-ANCHORS.md:23)
- “Δν_Cs = 9 192 631 770 Hz (the second); c = 299 792 458 m s⁻¹ (the metre, with the second)” (CHECK-ANCHORS.md:101)

## E3. Millikan 1916: the files say the source prints no uncertainty for the slopes · C3

**Printed now:**

- “The source gives four digits and prints no uncertainty for the slopes ("perhaps as much as 1 per cent" for lithium).” (OBJECT_GEOMETRY_v0.1.md:480)
- “An explicit decision on this uncertainty (RL-148, RL-151) is not on file.” (OBJECT_GEOMETRY_v0.1.md:480)
- “The printed slopes are dV/dν = 4.124 × 10⁻¹⁵ V s (Fig. 6) and 4.131 × 10⁻¹⁵ (Table II, the mean of the line pairs).” (OBSERVATIONS_v0.1.md:31)
- “inside the "perhaps as much as 1 per cent" Millikan gives for lithium” (OBSERVATIONS_v0.1.md:34)

**Correct:** Carry Millikan's printed words with their pages (Phys. Rev. 7, 355, 1916): Fig. 6, 4.124 × 10⁻¹⁵ V s, "maximum uncertainty in the slope at about 1 in 200 or 0.5 per cent" (p. 374); Table II, nine slopes, "from 1 per cent. to 4 per cent.", mean 4.131 × 10⁻¹⁵ V s (p. 375); sodium 4.128 × 10⁻¹⁵ V s, "the mean of 4.124 and 4.131" (p. 375), its h "in error by no more than .5 per cent." (p. 378; "a precision of about .5 per cent.", p. 388); lithium 4.141 (Fig. 8, p. 377) and 4.134 × 10⁻¹⁵ V s (Fig. 9, p. 378), mean h 6.584 × 10⁻²⁷ erg s, "perhaps as much as 1 per cent." (p. 376). Say their kind: maximum uncertainties, Millikan's estimates, not standard uncertainties. Drop "An explicit decision ... is not on file": the source prints them, so no decision is needed. 0.5 per cent of 4.128 × 10⁻¹⁵ V s is 0.02064 × 10⁻¹⁵ V s exactly.

**Evidence:**

- “it is a conservative estimate to place the maximum uncertainty in the slope at about 1 in 200 or 0.5 per cent.” (UNI-14\cal\primary_calibrations.md:693)
- “The estimated uncertainties in these slopes, as set down at the time of taking, range from 1 per cent. to 4 per cent.” (UNI-14\cal\primary_calibrations.md:662)
- “the mean of 4.124 and 4.131, namely 4.128 × 10^-15” (UNI-14\cal\primary_calibrations.md:695)
- “If, as estimated above, this is in error by no more than .5 per cent.” (UNI-14\cal\primary_calibrations.md:700)
- “Planck's h has been photoelectrically determined with a precision of about .5 per cent.” (UNI-14\cal\primary_calibrations.md:721)
- “the uncertainty here being perhaps as much as 1 per cent.” (UNI-14\cal\primary_calibrations.md:700)
- “h/e = dV/dν = 4.141 × 10^-15” (UNI-14\cal\primary_calibrations.md:687)
- “dV/dν = (1.29 + .74)/((118.2 - 69.1)×10^13) = 4.134×10^-15” (UNI-14\cal\primary_calibrations.md:689)
- “p. 374: "it is a conservative estimate to place the maximum uncertainty in the slope at about 1 in 200 or 0.5 per cent.” (CHECK-ANCHORS.md:32)

**Note:** The on-disk transcription that `OBSERVATIONS_v0.1.md`:31 itself cites as its source holds every one of these words.

## E4. Millikan 1913: the kind of e's ± and b's printed bound are missing · C4

**Printed now:**

- “e = 4.774 ± 0.009 × 10⁻¹⁰ esu; e^(2/3) = 61.13 × 10⁻⁸ and b = 0.0006254 from the graph (four digits)” (OBJECT_GEOMETRY_v0.1.md:481)
- “Printed from the graph: e^(2/3) = 61.13 × 10⁻⁸ and b = 0.0006254. Printed result: e = 4.774 ± 0.009 × 10⁻¹⁰ esu.” (OBSERVATIONS_v0.1.md:89)

**Correct:** e = 4.774 ± .009 × 10⁻¹⁰ esu (p. 140; Table XXI, p. 143), the ± being "2 parts in 1,000", the square root of the sum of the squares of four factors "each of which introduces a maximum possible uncertainty of 0.1 per cent" (p. 140), and in Table XXI's words "estimated limits of uncertainty rather than the so-called "probable errors"" (p. 143); b = .0006254 with "(its error is actually not more than .5 per cent.)" (p. 139); e^(2/3) = 61.13 × 10⁻⁸ from the graph, no uncertainty printed for it (the "probable error" of "16 in 61,000" on p. 139 belongs to the final mean of Table XX, a different number). 2 parts in 1,000 of 4.774 is 0.009548 exactly; Millikan prints ".009".

**Evidence:**

- “e = 4.774 ± .009 × 10^-10” (UNI-14\cal\primary_calibrations.md:586)
- “each of which introduces a maximum possible uncertainty of 0.1 per cent” (UNI-14\cal\primary_calibrations.md:585)
- “as the square root of the sum of the squares of these four uncertainties, that is, as 2 parts in 1,000” (UNI-14\cal\primary_calibrations.md:585)
- “the numbers in the error column represent ... estimated limits of uncertainty rather than the so-called "probable errors" which would be much smaller” (CHECK-ANCHORS.md:34)
- “e^(2/3) = 61.13 × 10^-8 and b = .0006254” (UNI-14\cal\primary_calibrations.md:581)
- “(its error is actually not more than .5 per cent.)” (CHECK-ANCHORS.md:34)
- “"the probable error" of the final mean value computed in the usual way is 16 in 61,000.” (UNI-14\cal\primary_calibrations.md:581)

## E5. The published-charge route: "no uncertainty ... is given in the source quoted" · C5

**Printed now:**

- “no uncertainty for the published-charge route is given in the source quoted” (ANCHORS_v0.2.md:85)
- “the two routes for s_Q are the published-charge route, 1.04549264 × 10⁻²⁷ erg s” (ANCHORS_v0.2.md:85)

**Correct:** Write the route as the exact product it is: (4.774 × 10⁻¹⁰ esu) × (4.128 × 10⁻¹⁵)/(300 × 2π) = 6.569024 × 10⁻²⁷ erg s/(2π) = 1.045492640889294666153855894804367784549 × 10⁻²⁷ erg s (40 significant digits shown), Millikan's sodium reduction divided by 2π, and carry Millikan's printed bound for it, "no more than .5 per cent" (p. 378), a maximum uncertainty: 0.005227463204446473330769279474021838922745 × 10⁻²⁷ erg s. "1.04549264" may stay as a display of the product, marked as one.

**Evidence:**

- “$h=\Delta S/300$ and $s_Q=h/(2\pi)$” (minimum-scale\README.md:119)
- “The published-charge route gives $1.04549264\times10^{-27}$ erg s.” (minimum-scale\README.md:119)
- “the mean of 4.124 and 4.131, namely 4.128 × 10^-15” (UNI-14\cal\primary_calibrations.md:695)
- “If, as estimated above, this is in error by no more than .5 per cent.” (UNI-14\cal\primary_calibrations.md:700)
- “Write the route as the exact product it is” (CHECK-ANCHORS.md:104)

## E6. AN-11 lists κ_Q among the constants not yet fixed · C6

**Printed now:**

- “the 24 of the Pilot and the rest of the 27 (κ_Q, λ_G and the Forms' constants among them)” (ANCHORS_v0.2.md:95)
- “the 24 of the Pilot and the rest of the 27, κ_Q and λ_G among them.” (OBSERVATIONS_v0.1.md:121)

**Correct:** AN-11 reads "the 24 of the Pilot (FUND-1 `NotForced`; λ_G among them)"; the other three of the 27 are anchored: κ_Q (AN-7), s_Q (AN-1), G (AN-4, E1).

**Evidence:**

- FUND-1 `NotForced.<name>`, 24 names (LQ, vQ, αQ, aC, νC, MC, LF, vF, IF, ΩS, sS, aI, vI, κI, C, aG, vG, κG, lamG, RE, cE, κE, g, η), `minimum-scale\reports\FUND-1\Axioms.lean`:53 to 76, κ_Q not among them
- “Two points that agree on `voltage` agree on `κQ`.” (Pilot\P\Constants.lean:903)
- “The 1916 reading fixes κ_Q, through L5.” (ANCHORS_v0.2.md:91)
- “The historical readings fix three: two constants of the electric space, \(\kappa_Q\) and \(s_Q\), and \(G\)” (The-Fundamental-Units-of-Distance-and-Velocity.html:64)

## E7. The clocks at two heights: the distances and the two-way height · C7

**Printed now:**

- “and the three readings lie within 0.2, 0.3 and 0.5 of their standard errors of it.” (OBSERVATIONS_v0.1.md:74)
- “two-way 2 × 74 ft = 45.11 m” (OBSERVATIONS_v0.1.md:70)
- “−(5.13 ± 0.51) × 10⁻¹⁵ over two-way 45.11 m” (OBJECT_GEOMETRY_v0.1.md:463)

**Correct:** "within 0.2, 0.3 and 0.5" becomes 0.42, 0.31 and 0.48 (two digits shown; full: Pound and Rebka 0.4180057899620224539760689874325559492286 with 45.1104 m, Chou 0.3144740104978679791746642827719594127064, Bothwell 0.4780521517831505050336457807178721207771); "two-way 2 × 74 ft = 45.11 m" becomes "two-way 148 ft = 45.1104 m" (148 × 0.3048 m exactly; the factor IMPORT), and the Geometry's 1-j says 45.1104 m. Line 76's conclusion is unchanged: at first order both give gΔh/C², and these readings do not decide.

**Evidence:**

- “Our net operating baseline of 74 feet” and “our "two-way" baseline of 148 feet” (the text layer of the scan on disk, `evidence\_fetched\PR\pound_rebka_1960_PRL4_337_scan.pdf`)
- “Pound and Rebka print the net shift "−(5.13 ± 0.51)" × 10⁻¹⁵ against "−4.92 × 10⁻¹⁵, the predicted gravitational shift for this "two-way" height difference"” (CHECK-ANCHORS.md:68)
- the page image of page 340 of the same scan: "-(5.13 ± 0.51) ×10⁻¹⁵" and "-4.92 ×10⁻¹⁵, the predicted gravitational shift for this "two-way" height difference"

## E8. C's number: "named from memory, sources not read in" · C8

**Printed now:**

- “The number: OBSERVED, named from memory, sources not read in (gap D-5;” (ANCHORS_v0.2.md:86)
- “The number is OBSERVED, named from memory, and its sources are not read in (gap D-5).” (OBSERVATIONS_v0.1.md:41)
- “its observation O-LIGHT is "named from memory, sources not read in"” (OBJECT_GEOMETRY_v0.1.md:457)

**Correct:** The number is read at its sources (BIPM SI defining constants; NIST SP 330 (2019) Table 1; NIST CODATA, "(exact)"), as `doc6\reference\CONSTANTS.md`:170 to 171 holds: SI's defining value, DEFINITION (IMPORT), exact. Close gap D-5 for the number. The three test readings (Bertozzi 1964; Ives and Stilwell 1938; Alväger and others 1964) stay named from memory, their sources not opened.

**Evidence:**

- “BIPM: "299 792 458" "m s–1"; NIST SP 330 Table 1: "299 792 458 m s-1"; NIST CODATA: "299 792 458 m s-1", "(exact)"” (CHECK-ANCHORS.md:27)
- “the speed of light in vacuum c is 299 792 458 m/s,” (doc6\reference\CONSTANTS.md:171)
- “"c = 299 792 458 metres per second." (recommended in 1975)” (doc6\reference\CONSTANTS.md:176)

## E9. c/a: three-digit displays only, and the reduction not named · C9

**Printed now:**

- “c/a = 3.05 ± 0.09 (LH2) and 2.95 ± 0.12 (CH2) at 193.15 MeV; c > 0 in all 18 sets” (ANCHORS_v0.2.md:94)
- “c/a = 3.05 ± 0.09 (LH2) and 2.95 ± 0.12 (CH2) at 193.15 MeV; c > 0 in all 18 sets.” (OBSERVATIONS_v0.1.md:114)
- “3.05 ± 0.09 (LH2) and 2.95 ± 0.12 (CH2) at 193.15 MeV” (OBJECT_GEOMETRY_v0.1.md:505)
- “The source gives three digits” (OBJECT_GEOMETRY_v0.1.md:505)

**Correct:** Store LH2 c/a = 3.047653115850069760472466749395722403991 ± 0.09182380443658743698060407621892937708300 and CH2 c/a = 2.952600301274255515568436530936736968201 ± 0.1162029144937880387877319152344937594830 (40 significant digits shown; point errors with the a–c covariance, correlations −0.52804343001706992381 and −0.60724412202828093749, 20 shown), and name the reduction: the quadratic through the first, last and middle-in-cosine angles, 74.8°, 110.9°, 161.3° (`delta-spin\README.md`:179). Another choice moves the value: a least-squares quadratic through all six points, each reading taken with the inverse square of its point error, gives 3.028191063831127289237737930289933178819 ± 0.06837584977555288375884556058506642280274 (LH2) and 2.967867336056036601492687017001071355731 ± 0.08800998905975961672010867241706964608575 (CH2), 40 significant digits shown. "The source gives three digits" becomes: the source prints the cross sections; c/a and its three digits are the reduction's.

**Evidence:**

- “Within each set the first and last measured angles and the point nearest the midpoint in **cosine** fix $a,b,c$.” (delta-spin\README.md:179)
- “At the peak these are $74.8^\circ,110.9^\circ,161.3^\circ$.” (delta-spin\README.md:179)
- “the first-order angle bound adds $\pm0.02$. A common normalization cancels exactly in the ratio.” (delta-spin\README.md:194)
- the CSV's Table VI rows at 193.15 MeV (`evidence\UNI-41\del\III-delta\pavan2001_TRIUMF_piplus_p_dsdo.csv`), recomputed here; 107 values in 18 sets at 7 energies (108 rows, one deleted by the authors)
- “Store the full values with the reduction that gives them” (CHECK-ANCHORS.md:108)

## E10. g: a rounded value with no word of its rounding · C10

**Printed now:**

- “Take the survey value on disk, g = 9.796 m/s² (Bothwell, USGS).” (OBSERVATIONS_v0.1.md:74)
- “with g = 9.796 m/s² (the sources give two to four digits)” (OBJECT_GEOMETRY_v0.1.md:463)

**Correct:** Add the source's own words, "(rounding to 4 digits)"; the survey's value and its uncertainty are not on file. g/C² and the three distances carry a rounded number (item 11 of the physics working notes).

**Evidence:**

- “"The gravitational acceleration (rounding to 4 digits) within our lab was evaluated by a USGS survey to be a=-9.796 m/s2."” (CHECK-ANCHORS.md:90)

## E11. λ_μ: a display; and no anchors-file entry for MuLan · C11

**Printed now:**

- “λ_μ = 455170.22(46) s⁻¹” (OBJECT_COLLAPSE_v0.1.md:336)

**Correct:** Store λ_μ = 1/τ = 10¹³/21969803 s⁻¹ exactly (of the printed mean) = 455170.2170474628288656024817336778122225 s⁻¹ and δλ = δτ/τ² = 0.4557958382714757267073926242370453603474 s⁻¹ (40 significant digits shown). Add MuLan's entry to the anchors file (the mean 2.1969803(22) μs; MuLan, arXiv 1211.0960, Phys. Rev. D 87, 052003; an evaluated value, IMPORT).

**Evidence:**

- “arXiv 1211.0960 abstract: "2196980.3(2.2) ps" (= 2.1969803(22) μs)” (CHECK-ANCHORS.md:54)

## E12. "far away": the general form at infinite distance · C12

**Printed now:**

- “Newton's law far from the body (L1): orbits far away.” (ANCHORS_v0.2.md:89)
- “f → 1 far away” (OBJECT_GEOMETRY_v0.1.md:460)

**Correct:** AN-5 takes the general form of the published axioms page: "Fixed by Newton's law at infinite distance (A4): orbits, in the limit of infinite distance, give G𝓜, with 𝓜 the total amount of energy of the N bodies."; "From every origin and along every direction, r² · g → G𝓜 as r → ∞ (A4, OBSERVED)". The Geometry's 1-g: "f → 1 at infinite distance" (G3, along every path from the place out to infinite distance).

**Evidence:**

- “Fixed by Newton's law at infinite distance (A4): orbits, in the limit of infinite distance, give G𝓜, with 𝓜 the total amount of energy of the N bodies.” (AXIOMS_GR_v0.4.html:98)
- “From every origin and along every direction, r² · g → G𝓜 as r → ∞ (A4, OBSERVED)” (AXIOMS_GR_v0.4.html:98)
- “f → 1 at infinite distance” (AXIOMS_GR_v0.4.html:88)
- “Never "far away" for a clock rate: say "at infinite distance".” (GR-Dec 3\specs\COMMON_RULES.md:30)

**Note:** The convention's name, "far normalization" (`ANCHORS_v0.2.md`:97; `OBSERVATIONS_v0.1.md`:126; the Geometry's 1-g), names the same convention; its next version may name it in the same general form.

## E13. Which Millikan route fixes: the observations file is out of date · CHECK-ANCHORS section 5, F2.7

**Printed now:**

- “Which route fixes and which tests is the author's call” (OBSERVATIONS_v0.1.md:34)
- “ANCHORS calls the pair open; which one fixes is still the author's call.” (OBSERVATIONS_v0.1.md:294)

**Correct:** Settled on 2 December 2026: one unit, s = ħ, by the standing-wave axiom; Millikan's two routes test it (the anchors file leads).

**Evidence:**

- “is settled by his words (msg_1089, msg_1090): one unit, s = ħ, by the standing-wave axiom, and Millikan's two routes test it.” (ANCHORS_v0.2.md:67)

## E14. The twenty-digit figures built on the route's nine-digit display · found while applying C5; not in the check

**Printed now:**

- “They lie 0.86093497799148987475% and 0.82432485874311616493% below ħ” (ANCHORS_v0.2.md:85)
- “ħ − 1.04549264 × 10⁻²⁷ erg s = 0.0090791776461563912624 × 10⁻²⁷ erg s” (ANCHORS_v0.2.md:85)
- “Times 2π the routes are 6.5690239944123968199 and 6.5714498065957927146 × 10⁻²⁷ erg s” (ANCHORS_v0.2.md:85)
- “lie 0.86093497799148987475% and 0.82432485874311616493% below the exact ħ” (PRINCIPLES_DRAFT_v0.6.md:81; the same line in `edition1_candidate\PRINCIPLES_DRAFT_v0.7_candidate.md`:76; added by SERIES-ALIGN-7, queue AX1)

**Correct:** At PRINCIPLES_DRAFT_v0.6.md:81 and the candidate's line 76, the first figure as below and the second as E19 gives it (with D2); the live draft changes only on the author's yes, the candidate at its next version. From the exact route: 100 × (1 − route/ħ) = 16298900/18931629 per cent = 0.8609348936639314028391323324580256669936 %; ħ − route = 0.009079176756861725108572108497912960173772 × 10⁻²⁷ erg s; the route times 2π = 6.569024 × 10⁻²⁷ erg s exactly (40 significant digits shown). The file's figures are exact for the display 1.04549264, and differ from these from the seventh significant digit on. The check's correction 5 says these digits are "unchanged at the digits shown": that holds for the nine digits of the route, not for the twenty digits built on it.

**Evidence:**

- “$h=\Delta S/300$ and $s_Q=h/(2\pi)$” (minimum-scale\README.md:119)
- this file's evaluation (mpmath, 80 digits); item 11 of the physics working notes: a rounded number carried into a calculation is an error to report

**Note:** The second route's figures (0.82432485874311616493 %, 6.5714498065957927146) rest on 1.04587872, whose inputs are not on the lines read; they are not checked here.

## E15. The lithium slopes are given as Table III's · found while applying C3; not in the check

**Printed now:**

- “Lithium, Table III: slopes 4.141 and 4.134 × 10⁻¹⁵, and a printed mean h = 6.584 × 10⁻²⁷.” (OBSERVATIONS_v0.1.md:31)

**Correct:** Table III holds the first lithium set's readings (volts and deflections); the slopes are printed in the handwritten boxes of Fig. 8 (p. 377, 4.141 × 10⁻¹⁵) and Fig. 9 (p. 378, 4.134 × 10⁻¹⁵); the second set has no table. The mean h is printed "6.584^-27" (without the 10, as the transcription marks).

**Evidence:**

- “The set of observations in Table III was taken a few days after shaving” (UNI-14\cal\primary_calibrations.md:666)
- “h/e = dV/dν = 4.141 × 10^-15” (UNI-14\cal\primary_calibrations.md:687)
- “dV/dν = (1.29 + .74)/((118.2 - 69.1)×10^13) = 4.134×10^-15” (UNI-14\cal\primary_calibrations.md:689)
- “no table of its readings is printed” (UNI-14\cal\primary_calibrations.md:685)

## E16. "far away" at two more lines · found while applying C12; not named by the check

**Printed now:**

- “Newton's law far from the body (L1): an orbit's period and radius give G𝓜.” (OBSERVATIONS_v0.1.md:63)
- “L = 2G𝓜/C², fixed per body by Newton's law far away” (OBJECT_GEOMETRY_v0.1.md:464)

**Correct:** The general form of AN-5, as E12.

**Evidence:**

- “From every origin and along every direction, r² · g → G𝓜 as r → ∞ (A4, OBSERVED)” (AXIOMS_GR_v0.4.html:98)
- “Never "far away" for a clock rate: say "at infinite distance".” (GR-Dec 3\specs\COMMON_RULES.md:30)

## Listed, not edited (published or approved prose)

These are not files of the axioms folder. Their words differ from the anchors after correction 1 and are listed for the author's pages, never edited here:

- “G. Fixed by torsion-balance readings (Cavendish 1798).” (AXIOMS_GR_v0.4.html:97)
- “By Cavendish's 1798 torsion balance, on file in the closing document: G = K_tor(θ_2 − θ_1) / (S_2 − S_1).” (Gravitational-Coupling\Summary.html:204)

## Not source-file errors

Correction 13 concerns the first candidate itself (its section 9, its flags F4.1, F4.3, F4.4, F4.5, AN-4's heading, and three quotations that crossed a table cell). It is applied in candidate 2; the first candidate stays as it is.

## Premises and labels

| Premise or step | Label |
|---|---|
| The values read at the published sources | OBSERVED as each source prints them; the SI values DEFINITION (IMPORT) |
| CODATA's adjustment behind G | IMPORT (P9 of `doc6\reference\CONSTANTS.md`) |
| Millikan's uncertainties | his printed estimates of maximum uncertainty, carried as printed |
| 0.3048 m per foot | IMPORT, not read at a source here |
| The three-point quadratic behind c/a | a choice (`delta-spin\README.md`:179), UNTRACED as physics; its arithmetic DERIVED |
| Every evaluation | DERIVED (arithmetic on printed inputs) |

Laws added: none. Unreviewed laws and imports under the corrected values: L5, L6, L8, CODATA's adjustment, the Bethe–Bloch and GEANT corrections under Pavan's table, MuLan's evaluated mean, the SI definitions. Established physics: carrying CODATA's G carries one universal G inside every laboratory reduction behind it (GR1); the burden is on GR1. Watering down: none; E3 to E5 add uncertainties the sources print, E6 strengthens AN-7 against a contrary line, E1 fixes a constant the files left open.

Every quotation between “ and ” in this file was checked by script against the line it cites: 44 printed texts and 56 quotations of evidence (the two quotations of the Pound and Rebka scan against the scan's text layer); none failed.

## E17 (added 4 December 2026, 13:30 PST, from SPEC-objects-framework, `docs/objects-framework/SPEC.md` section 3.4, its finding 3)

The Geometry file (AX, `OBJECT_GEOMETRY`) at GEO-X-19 and at M3-g writes the rulers' factor w for several bodies as MISSING. That reads against what is settled: the rulers for any number of bodies are f · dr (the author, 3 December 2026: "This shouldn't be hard. In both instances, it's just f dot dr. Also, we shouldn't have one body, or two bodies. It should always by N bodies."; `specs/THEORY_COMMON.md` section 2a), and against `docs/wf-born-rule`'s card C2 (the odds as the share of physical volume, w_i the square root of det h_i on the rulers at option i, for every metric). For the next version of the file (never edited in place): GEO-X-19 and M3-g cite the rulers from f · dr for N bodies and point to card C2.

## E18 (added 5 December 2026, 22:54 PST, by SERIES-ALIGN-3 on the project manager's decision K1; from `docs/lib-anchors/SPEC.md` T.4.2)

**Printed now:**

- “The 1916 reading fixes κ_Q, through L5.” (ANCHORS_v0.2.md:91)

**Correct:** “The 1916 reading tests κ_Q, through L5.” κ_Q is fixed exactly by AN-7's own relation e = κ_Q s* with the SI's defining constants: κ_Q = 2πe/h = 1.519267447878626201250234970894513035663 × 10¹⁵ C J⁻¹ s⁻¹ (evaluated with mpmath at 80 digits; 40 significant digits shown; the stored value is exact: 2π × 1.602176634 × 10⁻¹⁹ C / 6.62607015 × 10⁻³⁴ J s). e = 1.602176634 × 10⁻¹⁹ C and h = 6.62607015 × 10⁻³⁴ J s are exact by the definition of the SI (DEFINITION, IMPORT), carried exact as THEORY_COMMON 2a says of constants fixed by definition (the principle that names the second, the metre and C). Millikan 1916's sodium slope becomes the test: it lies 0.1854040867345782628033299647453928630683 % below h/e = 4.135667696923858646162230824294994680343 × 10⁻¹⁵ V s (40 shown), 0.3714969439853995233638965259202849003436 of his printed maximum of 0.5 per cent (`lib-anchors` T.4.2). Without the relation e = κ_Q s*, neither route fixes κ_Q, and κ_Q is NOT FIXED (stated so in T.4.2; nothing here is assumed beyond that relation, which both routes carry).

**Evidence:**

- `docs/lib-anchors/SPEC.md` T.4.2 ("Applied, not asked"; route (ii)) and T.2's AN-7 row; THEORY_COMMON 2a ("Constants fixed by definition ... stay exact"); h exact as AN-1 carries it (anchors candidate 2); e's reading at the BIPM's page is queued for Codex (`lib-anchors`, For Codex 1).
- The project manager's decision (queue K1, `specs/SERIES_ALIGN_3_QUEUE.md`), told to the author, who may overrule it.

Applied in candidate 2 at AN-7, marked **[E18]**.

## E19. The sodium-slope route's figures built on its nine-digit display · `lib-anchors` T.4.1 (written Sat 5 December 2026, 23:21 PST by `date`, by DATA-1; Codex out until 10 December, so a Claude agent did this data task; the recomputation: `reviews\DATA-1_work\e19_sodium_route.py` and its saved output; the report: `reviews\DATA-1.md`)

**Printed now:**

- “They lie 0.86093497799148987475% and 0.82432485874311616493% below ħ” (ANCHORS_v0.2.md:85)
- “the earlier figures in the Granularity file, 0.860934977992 % and 0.824324858743 %, had been computed with ħ cut to 15 digits” (ANCHORS_v0.2.md:85)
- “ħ − 1.04587872 × 10⁻²⁷ erg s = 0.0086930976461563912624 × 10⁻²⁷ erg s, which is 1.5304749377035900110 times the sodium-slope route's stated uncertainty 0.00568 × 10⁻²⁷ erg s” (ANCHORS_v0.2.md:85)
- “Times 2π the routes are 6.5690239944123968199 and 6.5714498065957927146 × 10⁻²⁷ erg s” (ANCHORS_v0.2.md:85)
- “lie 0.86093497799148987475% and 0.82432485874311616493% below the exact ħ” (PRINCIPLES_DRAFT_v0.6.md:81; the same line in `edition1_candidate\PRINCIPLES_DRAFT_v0.7_candidate.md`:76; added by SERIES-ALIGN-7, queue AX1; the second figure is this entry's, corrected as below with D2; the live draft changes only on the author's yes)

**What is wrong.** Each of the four sodium-slope figures is exact for the display 1.04587872 (the script reproduces all four from it at every digit shown), not for the route. Against the route they differ from the 7th significant digit (0.82432485874311616493 and 0.0086930976461563912624), the 8th (1.5304749377035900110) and the 9th (6.5714498065957927146). The Granularity file's 0.824324858743 % differs from the 7th: it, too, is built on the display, and cutting ħ to 15 digits is not what makes it wrong. The ratio's divisor 0.00568 is itself a three-digit display of the route's uncertainty. That is a rounded number carried into a calculation, and it also sits under `lib-anchors` T.4.1's 1.530474415716408048210435174944792011058.

**Correct.** The route, as `Patterns\Finite\Historical.lean` defines it (lines 61, 77 to 94 and 185 to 188), with every input read from the transcription on file (`UNI-14\cal\primary_calibrations.md`). Exact rationals wherever the quantity is rational; mpmath at 120 digits; 40 significant digits shown, and the stored values are in `reviews\DATA-1_work\e19_sodium_route_values.json`.

- Inputs: Table XX's columns 1/pa and e₁^(2/3) × 10⁸ for drops 1 to 57 (lines 97 to 153, OBSERVED as printed; they equal the Lean's `oilX`, `oilY` exactly). The viscosity ratio 1824/1825 is exact as the route takes it: the tables were computed on η₂₃ = .0001825 and the final value is reduced to .0001824 (lines 38, 583). The slope S = 4.128 × 10⁻¹⁵ V s, printed (line 695, p. 375). The conversion 300 = 10⁸/(3 × 10¹⁰), printed (line 645, p. 373; L8, QS-14). h = 6.62607015 × 10⁻²⁷ erg s, exact (SI defining value, IMPORT).
- A = 2098251864704591/34323461101800 = 61.13170983780985660248413171000195440436 (the least-squares intercept, exact); u_A² = 10279749366164947940118049/12959099802074554369595640000, so u_A = 0.02816461674033047724736815736793307217631.
- Δ = (A · 1824/1825)^(3/2)/100 = 4.775762954378436312910875832669883836801 × 10⁻¹⁰ statC ± 0.01010566798417881281047270556673531669992 × 10⁻¹⁰ statC.
- **s_Q = Δ S/(300 · 2π) = 1.045878722964887193548592731508594326100 × 10⁻²⁷ erg s ± 0.005678417629310207367132657055788486927536 × 10⁻²⁷ erg s.** Its 9-digit display is 1.04587872 and its 3-digit display of the uncertainty is 0.00568, so both displays on file stand.
- 100 × (1 − s_Q/ħ) = **0.8243245775970487338507102018266414001414 % ± 0.5384571761062842730520944555965618514269 %**. Here s_Q/ħ = ΔS/(300h): π cancels. ħ carries no uncertainty (SI).
- ħ − s_Q = **0.008693094681269197713835271793686418622812 × 10⁻²⁷ erg s ± 0.005678417629310207367132657055788486927536 × 10⁻²⁷ erg s.**
- (ħ − s_Q)/u_s = **1.530900903871207845446124282280989936453** at full precision. Against the display 0.00568 the ratio is 1.530474415716408048210435174944792011058: that is T.4.1's figure, which carries the display.
- 2π s_Q = ΔS/300 = **6.571449825224728366565365145753760159438 × 10⁻²⁷ erg s ± 0.03567855021651143449084932467208878926368 × 10⁻²⁷ erg s.**
- How the uncertainty is carried. The route's stated propagation (Historical.lean:203 to 212; its source T492 of `work/III-patterns.md` is not on file) joins three contributions as the root of the sum of squares: the fit's standard error u_A, through δΔ/Δ = (3/2) δA/A; Millikan 1913's “2 parts in 1,000” on e (line 585, itself his root-sum-square of four maximum uncertainties of 0.1 per cent); and Millikan 1916's “about 1 in 200 or 0.5 per cent” on the slope (line 693). So r_s = 0.005429327038237153502727553332968173490018. Millikan's two figures are maximum uncertainties, his estimates; u_A is a standard error, and joining them is the route's stated choice. Without the first-order step, mapping A ± u_A exactly through the 3/2 power gives u_s(+) = 0.005678428225775504054411867070459103473082 and u_s(−) = 0.005678407032418293816018788335059744444452 × 10⁻²⁷ erg s, and the ratio on the side toward ħ is 1.530898047070407422723206388703527013278.

**The corrected passage of ANCHORS_v0.2.md:85**, for its next version. It runs from “the two routes for s_Q are” to “(40-digit evaluation).” and applies E5 and E14 as those entries give them; the rest of the line is unchanged:

> the two routes for s_Q are the published-charge route, (4.774 × 10⁻¹⁰ esu)(4.128 × 10⁻¹⁵ V s)/(300 · 2π) = 1.045492640889294666153855894804367784549 × 10⁻²⁷ erg s [E14], with Millikan's printed maximum uncertainty of 0.5 per cent [E5], and drops 1–57 with the sodium slope, s_Q = ΔS/(300 · 2π) with Δ = (10⁻⁸ A · 1824/1825)^(3/2) statC, A = 2098251864704591/34323461101800 the least-squares intercept of e₁^(2/3) × 10⁸ on 1/pa over drops 1–57 of Table XX, and S = 4.128 × 10⁻¹⁵ V s: s_Q = 1.045878722964887193548592731508594326100 × 10⁻²⁷ erg s, with propagated uncertainty 0.005678417629310207367132657055788486927536 × 10⁻²⁷ erg s under the stated apparatus assumptions (displayed 1.04587872 and 0.00568) [E19]. They lie 16298900/18931629 % = 0.8609348936639314028391323324580256669936 % [E14] and 0.8243245775970487338507102018266414001414 % ± 0.5384571761062842730520944555965618514269 % [E19] below ħ = 1.0545718176461563912624280033 × 10⁻²⁷ erg s (100 × (1 − route/ħ); 120-digit evaluation, 40 significant digits shown; the README prints "by 0.86% (published charge) and by 0.82% (drops 1–57 with the sodium slope)"; the earlier figures in the Granularity file, 0.860934977992 % and 0.824324858743 %, were built on the nine-digit displays). The differences (40 significant digits shown): ħ − the published-charge route = 0.009079176756861725108572108497912960173772 × 10⁻²⁷ erg s [E14]; ħ − the sodium-slope route = 0.008693094681269197713835271793686418622812 × 10⁻²⁷ erg s, which is 1.530900903871207845446124282280989936453 times that route's propagated uncertainty [E19]. Times 2π the routes are 6.569024 × 10⁻²⁷ erg s exactly [E14] and 6.571449825224728366565365145753760159438 × 10⁻²⁷ erg s ± 0.03567855021651143449084932467208878926368 × 10⁻²⁷ erg s [E19] (40 significant digits shown).

**With D2** (SERIES-ALIGN-5): in the passage above, the sodium-slope route of the anchor takes S = 360323/87300 × 10⁻¹⁵ V s and the values of note 1's decision; "S = 4.128 × 10⁻¹⁵ V s" and the figures marked [E19] stay beside them as Millikan's own reading, so labelled. The live file changes only on the author's yes.

**The line's other figures**, checked by the same script, are correct at every digit shown: ħ in J s and in erg s (29 digits), II-gran's 1.05457181764616, II-M's 1.0545718176461564, ħc and ħc/√2 (30 digits) and II-M's 3.16152677350 and 2.23553702044, the printed-h percentages 0.86129709930704551928 % and 0.63491857236072274303 %, and the displays 1.04549264 and 1.04587872.

**Evidence:**

- “def u (Y : ℚ) : ℚ := Y * 1824 / 1825” (Historical.lean:61); “let Δ := Real.sqrt ((u A : ℝ)^3) / 100” (Historical.lean:186); “(1.045878715 : ℝ) < 0.688 * Δ / Real.pi” (Historical.lean:188): the route's definition, and the Lean's bracket holds the value above
- “computations were made on the basis of the assumption η_23 = 1,825 × 10^-7 instead of η_23 = 1,824 × 10^-7” (UNI-14\cal\primary_calibrations.md:38)
- “the slope of the volt-frequency line for sodium is the mean of 4.124 and 4.131, namely 4.128 × 10^-15” (UNI-14\cal\primary_calibrations.md:695)
- “dPD/dν = (dVolts/dν) · 10^8/(3×10^10) = h/e” (UNI-14\cal\primary_calibrations.md:645)
- “estimate the uncertainty in e and N as the square root of the sum of the squares of these four uncertainties, that is, as 2 parts in 1,000” (UNI-14\cal\primary_calibrations.md:585)
- “place the maximum uncertainty in the slope at about 1 in 200 or 0.5 per cent” (UNI-14\cal\primary_calibrations.md:693)
- item 11 of the physics working notes: a rounded number carried into a calculation is an error to report

**Note (rounded numbers inside the route's own sources; listed, not applied, because the route's definition is not this entry's to change):**

1. *The slope 4.128.* Millikan prints it as “the mean of 4.124 and 4.131” (line 695). Those two are themselves roundings: 4.124 is the Fig. 6 box's 3/(121.00 − 48.25) = 400/97 = 4.123711340206185567010309278350515463918 (line 645), and 4.131 is the mean of Table II's nine slopes, 1859/450 = 4.131111111111111111111111111111111111111 (lines 651 to 660). Their exact mean is 360323/87300 = 4.127411225658648339060710194730813287514 (it rounds to 4.127, not 4.128). With it, s_Q = 1.045729549865021067648006014842816896437 × 10⁻²⁷ erg s and 0.8384699489572549851690060449709549546892 % below ħ (a relative change of −0.000142629443157).
   **Decided** (SERIES-ALIGN-5, queue D2, the project manager's decision of 5 December 2026; rule 11): the anchor route uses this slope, from Millikan's table's raw observations at full precision, S = 360323/87300 × 10⁻¹⁵ V s = 4.127411225658648339060710194730813287514 × 10⁻¹⁵ V s; his printed 4.128 is listed as his own reading. With it, s_Q = 1.045729549865021067648006014842816896437 × 10⁻²⁷ erg s ± 0.005677607719765726558677143516056842481571 × 10⁻²⁷ erg s; 0.8384699489572549851690060449709549546892 % ± 0.5383803762590923997901899539032738063294 % below ħ; ħ − s_Q = 0.008842267781135323614421988459463848285856 × 10⁻²⁷ erg s, which is 1.557393222210882065674347774149228421696 times its propagated uncertainty; 2π s_Q = 6.570512542995423091168329563402483977577 × 10⁻²⁷ erg s ± 0.03567346140476140816341643916388358555396 × 10⁻²⁷ erg s (120 digits, 40 significant digits shown; `reviews\SERIES-ALIGN-5_work\d2_slope_route.py`, which first reproduces this entry's values with 4.128 at every digit shown). The change in s_Q, −257/1801872 = −0.01426294431568946073860962376905795750198 %, is 0.02627018821161396029251312654930553567527 of the route's relative uncertainty. Note 2 (the viscosity) is not decided by D2 and stays listed.
2. *The viscosity 1824.* Table I's five printed values have the exact mean .000182402 (line 54 prints “Mean = .00018240”), and the route takes .0001824. With the exact mean, s_Q = 1.045895924964721926463387300027657890726 × 10⁻²⁷ erg s (a relative change of +0.0000164474135070). With both 1 and 2, s_Q = 1.045746749411344142949851882120000128089 × 10⁻²⁷ erg s, 0.8368389982685228198818423161321579002043 % below ħ, ħ − s_Q = 0.008825068234812248312576121182280616633636 × 10⁻²⁷ erg s, 1.5541421591219390681 times u_s.
3. *The conversion 300* is printed with one digit, 10⁸/(3 × 10¹⁰). Whether its 3 × 10¹⁰ is C is QS-14, not yet understood. The 1913 conversion inside Table XX's e is not printed on file, so whether the 300 cancels in h = ΔS/300 is not known here. Not evaluated.

**Carried also at** (listed in full in `reviews\DATA-1.md`, each to change when its file is next written; none edited here except candidate 2): `docs\units-distance-velocity\SPEC.md`:66; `docs\lib-anchors\SPEC.md`:64 (the ratio against the display); candidate 2 (applied there, marked **[E19]**); `ANCHORS_candidate2.json` and `ANCHORS_candidate.md`, `.json` and `_build.py` (the first candidate stays as it is); the object candidates v0.2 and v0.3 (Collapse 687, 802; Geometry 979, 1115; Granularity 889, 901, 1005); `edition1_candidate\PRINCIPLES_DRAFT_v0.7_candidate.md`:76; `plan\DOCUMENTS.json`:8319; `plan\QVET_2.md`:91; `surveys\SURVEY_B.md`:163; `codex\draft_general_batch_1\MESSAGE.md`:1057; `docs\attr-standing-waves\reviews\` (the check and its `recompute_an1.py`, which reproduce the display's figures); the catalog's generated statements. In the axioms folder (live, read only): `ANCHORS_v0.2.md`:85, `OBJECT_COLLAPSE_v0.1.md`:687 and 802, `OBJECT_GEOMETRY_v0.1.md`:977 and 1113, `OBJECT_GRANULARITY_v0.1.md`:886, 898 and 1002, `PRINCIPLES_DRAFT_v0.6.md`:81, and the consistency files. In the patterns root: the electric article's notes, v0.1 and v0.2 pages, and the technical spec (`wf\pages\electric\`, `wf\specs\electric\`).

Applied in candidate 2 at AN-1, in section 5's rows for line 85, and in section 7, marked **[E19]**. The live `ANCHORS_v0.2.md` changes only on the author's yes.

## E20 (added 5 December 2026, 22:54 PST, by SERIES-ALIGN-3 on the project manager's decision S2; from `docs/space-spin/SPEC.md` H2)

**Printed now:**

- “In Lean the label lattice is **PROVED**, `Patterns.Finite.Algebra.spin_degree_lattice` (ℓ = \|k\| + 2h), with every printed witness row, `spin_witness_rows`; the round sphere's spectrum and multiplicities are BLOCKED (`round_character_spectrum_goal`, `round_character_multiplicity_goal`, `round_character_complete_goal`).” (DEFINITIONS_ATTRIBUTES_v0.1.md:230, DEF S-1 row SP1a)
- “Functions that exist: `spin_degree_lattice`, `spin_witness_rows` (SP1a);” (DEFINITIONS_ATTRIBUTES_v0.1.md:244, DEF S-1 §3)

**Correct:** SP1a adds, beside the label lattice: “the highest-weight gradient integral (relations (4) in the Hopf chart, every p, q) is **PROVED**: `Patterns.Analysis.Targets.spin_axis_witness_goal`, closed by `Pilot.Closed.spin_axis_witness_goal_closed`”; §3's list adds `Pilot.Closed.spin_axis_witness_goal_closed` to SP1a's functions that exist. The round sphere's spectrum, multiplicities and completeness stay BLOCKED as written (true: Mathlib holds no Laplace–Beltrami operator on S³). This is rule 9's case: a derived result was left among what is not proved. The file does not write the word BLOCKED of the witness; it omits the proved witness at both places, so `pattern-spin` 3.4 and `pattern-overview`'s title note read it as BLOCKED (both corrected in their SPECs).

**Evidence:**

- `LEAN\patterns\Patterns\Analysis\Targets.lean` line 125 (`def spin_axis_witness_goal`); `Pilot\MA\Closures.lean` line 90 (`theorem spin_axis_witness_goal_closed : Patterns.Analysis.Targets.spin_axis_witness_goal`, no `sorry`); `reports\pilot\MA\logs\Axioms.log` line 3: “'Pilot.Closed.spin_axis_witness_goal_closed' depends on axioms: [propext, Classical.choice, Quot.sound]” (read, not rerun).

## E21 (added 5 December 2026, 22:54 PST, by SERIES-ALIGN-3 on the project manager's decision R2; from `docs/space-gravitational-coupling/SPEC.md` 3.8 and H6)

**Printed now:**

- “Premises: GP2 to GP4 (UNTRACED); the static clock and tide identification T_ij = c²∂_i∂_j f/f (GP1 and WM, IMPORT and UNTRACED; G.PROFILE.tide BLOCKED).” (DEFINITIONS_ATTRIBUTES_v0.1.md:317, DEF G-2 row GB1)

**Correct:** the tide is one item held at three places, each a different formula: this premise's T_ij = C²∂_i∂_jf/f; the Geometry's GEO-X-14 (b), 𝒯 = C²D²f/f (corrected in the Geometry candidate, errata of 5 December 2026); the published internal gravitational-coupling page's OPL-0129, 𝒯_ij = C²R_(0̂i0̂j) (IMPORT, the geodesic-deviation reading; a published page, listed for the author, not a library file). `space-gravitational-coupling` card c3 (`tide_of_each_observer`: each observer's tide reading from Part I's clock rate f and rulers h, on the class of arrangements that do not change in time, on that observer's own clock and rulers) replaces all three once it stands; until then GB1's premise cites all three and chooses none. They are not one statement: C²D²ln f = C²D²f/f − a⊗a/C², so two candidates differ wherever the holding acceleration a is not zero (algebra, not a result). The speed is written C (WORDS).

**Evidence:**

- `docs/space-gravitational-coupling/SPEC.md` 3.8 (c3) and H6 (“The tide is one item held at three places (I-gc OPL-0129; GEO-X-14 (b); DEF G-2's GB1 premise): c3 replaces all three; cite all three until then.”); the queue's R2.
