STATE (CHECK-DERIVE-RB-SLOPE; Sunday 6 December 2026, read from 04:04 PST, written from 04:24 PST, both by `date`): DONE. THEORY_COMMON read; GR_PROMPT.md read (whole). One independent check (template T2 of `specs\THEORY_STEP_BRIEFS.md`, with T1 of `GR\specs\SERIES_STAGE_BRIEFS_2026-12-04.md`, its eight points) of `derive\DERIVE-RB-SLOPE.md` (400 lines, read whole), its `scripts_rb\` (outputs compared only after my own scripts had run) and its scratch Lean. Verdicts: 14 statements, 9 AGREE, 5 AGREE AFTER CORRECTION, 0 DOES NOT AGREE; 14 corrections, none of which weakens a result. Every number recomputed with my own scripts (exact rationals, mpmath at 60 to 140 digits, interval arithmetic at 80 digits). The Lean copied to `LEAN\patterns_codex2\check_rb_slope\` and compiled with `lake -d LEAN/gemini env lean`: no error, no warning, no `sorry`, the three standard axioms only. No `lake build`; nothing written in `patterns`, `patterns_codex` or `gemini`; no file changed but this report and the folder `CHECK-DERIVE-RB-SLOPE_work\`; no web request; no git command; no sub-agent. Next: the corrections below go to the deriver's file (the controlling session's choice), then FREEZE of card c7 (T3).

# CHECK-DERIVE-RB-SLOPE: the independent check of "R-b for every slope"

Paths: GR = `GR\`; TR = GR`theory_repo\`; D12 = TR`docs\gr-doc12-real-systems\`. "The derivation" is D12`derive\DERIVE-RB-SLOPE.md`; "section n" without a file name is a section of it. "The page" is the published Document 12 (site clone `SITES\general-relativity`, HEAD 5f7e2ce, sha256 e71707d0…4885, the same file the derivation read). "The published Lean" is `RulersAll.lean` and `RealSystems.lean` at tag `gr-site-v2.24.0` of the public clone; I checked that both files are identical, byte for byte (sha256 18e2b70f… and b8868466…), to `LEAN\gemini\Proofs\`.

---

## 0. The verdicts

| # | Statement of the derivation (as the brief lists it) | Verdict | Sections here |
|---|---|---|---|
| 1 | The edges γ_b = (1 − u_* − K·u_*²)/u_*, γ_c = (1 − u_* + K·u_*²)/u_*, γ_e = (1 + K·u_*²)/u_*, and every digit printed for them, for 1/u_p and for the box | **AGREE** | 3 |
| 2 | Below γ_b: the published statement | **AGREE** | 4.1, 9 |
| 3 | From γ_b to γ_e at 1.6 R_S: Mercury's orbit alone misses by at least 7.1995 × 10⁹ σ (interval arithmetic), with no reading of Cassini | **AGREE** (7 199 528 097.21208897…; the R_M figure printed beside it holds on one sub-interval only: correction 4) | 4 |
| 4 | At least 6.97 × 10⁹ σ with every datum in its half-unit and b_min anywhere from 1.55 to 1.65 R_S | **AGREE** (6 973 098 067.84196321…) | 4 |
| 5 | At least 4.50 × 10⁹ σ at the photosphere | **AGREE AFTER CORRECTION** (the brief's display): the lower bound is 4 499 689 547.54331105…, that is 4.4997 × 10⁹, as the derivation itself prints; "4.50 × 10⁹" rounds a lower bound upwards (correction 12) | 4 |
| 6 | At γ_e and above: no rulers of the class, every slope ≥ 1/u_p among them | **AGREE**, in both directions (correction 9 only widens "above γ_e" to "from γ_e on", which the mathematics carries) | 5 |
| 7 | R-a: R1 already covers every slope in the published Lean, by at least 3.28 × 10¹⁰ σ | **AGREE AFTER CORRECTION** (the brief's display): from γ_b up the least is 32 773 013 564.44945820…, that is 3.2773 × 10¹⁰, as the derivation prints; "3.28 × 10¹⁰" rounds a lower bound upwards (correction 12) | 3, 4.4 |
| 8 | N5: six sentences stand as written, with c7 as carrier | **AGREE** | 6.3 |
| 9 | Exports (line 363) does not stand; it must state G12.2's and G12.3's conditions; G-RB4 shows that G12.2 cannot hold without them | **AGREE AFTER CORRECTION**: Exports is wider than its carriers, and the exact text for the next release is in 6.2; but G-RB4 shows only that the condition 1 − (1 + γ_P)·u_* − K·u_*² > 0 cannot be dropped, not the condition 1 + γ_P > K·u_* (correction 1) | 6 |
| 10 | No result is weakened | **AGREE** | 6.3 |
| 11 | Item 8: form (b) excluded for every slope; for steep slopes Mercury alone decides, even against the 575.31″ total | **AGREE AFTER CORRECTION**: the exclusion holds as claimed; the sentences that state it drop three of its conditions (correction 8), and the total is a quantity of the source's ephemeris, an IMPORT (correction 7) | 8 |
| 12 | Cards: c7 part 1 has no NUMERICAL hypothesis; part 2 inherits exactly c1's four | **AGREE** (both read from Lean's own `#check`); note: two of the four, hΘa1 and hΘa2, serve R-a only | 9 |
| 13 | The thresholds to 40 digits; REV-16's stored values right at every printed digit; rall4 off from the 10th digit, CHECK-RALL from the 13th or 14th | **AGREE**, with the exact place of each difference in 7.2 (one wording slip: correction 6) | 7 |
| 14 | REV-16 line 2057 should read "from γ_c", not "from γ_b" | **AGREE AFTER CORRECTION**: the substance holds; the exact text is correction 3 | 5.3 |

Corrections: 14 (section 13), each with its place, old words, new words and the reason. None narrows a result; three name a condition or an import that a sentence dropped (corrections 1, 7, 8: item 7 of the physics instructions and item 9), one widens a sentence to what the mathematics carries (9), one gives the release text for Exports (2), and the rest are precision and wording.

---

## 1. What was read, and how the check ran

Read whole: `PHYSICS_RULES.md`, `PROOF_GATE.md`, `GR_PROMPT.md`, `THEORY_COMMON.md`, T2 and the standing addition of `THEORY_STEP_BRIEFS.md`, T1 of `SERIES_STAGE_BRIEFS_2026-12-04.md`, the two standing additions of `SERIES_WAVE_1_MESSAGES.md`, the SPEC (295 lines), the derivation (400 lines), the scratch Lean (750 lines). Read in part: `RulersAll.lean` (its definitions, lines 1 to 155; `rmA_dd2_E0`; `orbitE_divided_difference_bounds`; `light_turn_enclosure`; `light_turn_bound_slope_le_minus_one`; `orbit_turn_remainder_bound`), `RealSystems.lean` (lines 225 to 484 and 1099 to 1523), REV-16 (lines 876 to 925 and 2050 to 2070), CHECK-RALL (its verdict table and section 3), CHECK-REAL (its V11 row and its paragraph on what the Mercury comparison imports), `doc2\EXHIBIT.md` (A.2, Einstein's (7a)), the page's lines 329, 363, 374, 578, 654, 803, 806, 809, 810, 882, 1132, 1176, 1303. About 0.45 MB.

Order: the premise audit first (section 2); then my own scripts (`CHECK-DERIVE-RB-SLOPE_work\ck_common.py`, `ck_digits.py`, `ck1_edges.py`, `ck2_band.py`, `ck2b_ra_domain.py`, `ck3_thresholds.py`, `ck4_points.py`), written from the definitions of the published Lean and from REV-16's definition of the thresholds, before I opened `scripts_rb\`; then the deriver's outputs, only to compare. Python ran as `python -I -B -X utf8`, mpmath 1.3.0.

---

## 2. The premise table audit (before any recomputation)

Every use of conservation in the derivation names its axiom: A3.1 and A3.2 (P1, P2); A3.3 replaced, on the comparison side, by object (2) (P3); A3.4 not used. Checked line by line:

| # | Premise | Label given | Audit |
|---|---|---|---|
| P1 | the clock step, f = e^(−Λ), Λ = ∫₀ᵘ dt/Y | DERIVED (A3.1, A3.2) | holds; `clockStep_from_conservation` |
| P2 | a free body's amount of energy in A's units the same along its path | DERIVED (A3.1, A3.2) | holds |
| P3 | Einstein's one fixed number in every platform observer's law, g·s² = G𝓜 | IMPORT, comparison side, the premise under test | holds; it is his printed (7a), 1915a p. 835, "genau die Newtonschen" (`doc2\EXHIBIT.md` A.2), held as every observer's law |
| P4 | f → 1 at infinite distance | DEFINITION | holds |
| P5 | free paths and light's paths, with the hint R | DERIVED with the HINT R | holds; R is in the law list |
| P6 | the constant of the turn | DERIVED | holds |
| P7 | a round arrangement, every part still | HYPOTHESIS of the reading; SPECIFIC in the arrangement, flagged (B-1) | holds; carried into every statement of the band (section 8 here asks that the item 8 sentences say so) |
| P8 | a rulers is positive | DEFINITION with the class of P5 | holds; c7 uses only Y(u_*) > 0, a wider class |
| P9 | R-b's class, \|k\| ≤ K on (0, u_*] | HYPOTHESIS | holds |
| P10 | b_min = 1.6 R_S | OBSERVED with a HYPOTHESIS (the reading) | holds; one reading is not named here: R_S, which the Cassini source does not print, read as V3's photospheric radius (a HYPOTHESIS in the published Lean's docstring): correction 13. Only the place of the band rests on P10; the box covers 1.55 to 1.65 R_S and R_S ± 140 km |
| P11 | R-b's reading of Cassini | HYPOTHESIS (IMPORT) | holds; not used in the band (`mercury_alone_steep_slopes` has no reading of Cassini at all) |
| P12 | R-a's reading | IMPORT | holds |
| P13 | Mercury a probe about the Sun alone, round and still; a(1 ∓ e) read as area radii | HYPOTHESIS | holds |
| P14 | 42.9799″ with 0.0015″ | IMPORT (comparison side), OBSERVED through it | holds; the 0.0015″ is the source's root-sum-square of Table 3 (CHECK-REAL, V11 row) |
| P15 | the Julian century; the sidereal period | DEFINITION; OBSERVED | holds |
| P16 | interval arithmetic, outward | mathematics | holds; reproduced independently |
| P17 | ∫₀^π dχ/(α + β cos χ) = π/√(α² − β²) | mathematics | holds |

Silent entries, looked for as T1 point 1 asks: no number for the amount of energy is carried from one observer to another except P3, which is the premise under test and labelled; no zero divergence used as conservation; general relativity's own description enters only through the 42.9799″ row and the total 575.3100″ (P14, V11), both labelled IMPORT, but the derivation's list of the imports the band result rests on leaves out the Sun's G𝓜 through the INPOP21a ephemeris (V4) and Mercury's a and e through JPL's elements (V9), on which u_a and u_p rest (correction 7); straightest paths only with R named; no delay; no place singled out (u_*, u_a, u_p are any places in G-RB1 to G-RB4, and there is no difference between inside and outside L); the data are taken from the SPEC's T.2, which took them from the published 7.5, read at the sources by DATA-REAL and again by CHECK-REAL (28 rows), BMIN-2 (b_min) and REV-16 MC1 (every literal of the Lean): traced, and not read again at the sources by this check.

The law list: the hint R, special relativity at a place, Table 3's GE row; correctly no law added by the derivation; incomplete as to imports (correction 7).

---

## 3. Test 1: the edges, exactly (`ck1_edges.py` → `ck1_edges_output.txt`)

Every edge is a rational of the printed data. G-RB1 (i) and (ii) are one line each: u²·k(u) ≤ K·u², so 0 < Y(u) ≤ 1 − γu + Ku² and u < Y(u) ≤ 1 − γu + Ku². (iii): Y(t) − t = 1 − (1 + γ)t + Kt² is 1 at 0, decreasing on (0, u) when 1 + γ ≥ 2Ku, positive at u when γ < γ_c. Checked. The identities γ_c − γ_b = 2K·u_* and γ_e − γ_c = 1 hold exactly (asserted in rationals).

Every printed digit (40 values) against the exact value: all **AGREE**, each printed value being the exact value rounded at its last printed digit (where rounding and cutting give different last digits, the derivation rounds; never a digit off). Among them, at 22 significant digits as printed: γ_b, γ_c, γ_e at K = 225186.791093158: 753780.3120033375386706, 753780.9094888370065333, 753781.9094888370065333 (exact: 753780.31200333753867063184082439877792…, 753780.90948883700653331063819622057303…, 753781.90948883700653331063819622057303…); at K = 2.25 × 10⁵: 753780.3122511428585339, 753780.9092410316866700, 753781.9092410316866700; at K = 20.4 and 20.4746597617854; at the photosphere (K = 146358.085715592 and 12.2); the box (u_* from 1.2861840157145049177 × 10⁻⁶ to 1.36971482430623312 × 10⁻⁶; slopes 730077.6702292972957885 to 777494.0135327968539687; u_R from 2.1222036259289331142 × 10⁻⁶ to 2.123057977674661336 × 10⁻⁶; slopes 471017.3851900619398288 to 471208.6281175060077727); the edges (1 ∓ K·u_p²)/u_p at K = 227, 2.2 × 10⁶, 227.77920680673, 2200150.49648128. The union of the bands over the box is [γ_b(K_max, u_* highest), γ_e(K_max, u_* lowest)] because γ_b and γ_e both fall as u rises while K·u² < 1 (asserted).

The slope 1/u_p: u_p = 3.2099840292027327490277731448667515480… × 10⁻⁸ (the brief's 3.209984029202732749 × 10⁻⁸ is it at every printed digit, rounded and cut alike); 1/u_p = 31152802.970436307617492781711716345850…; 1/u_p − γ_e(225186.791093158) = 30 399 021.0609474706109594710735, and γ_e(K, u_*) would reach 1/u_p only at K = 2.29142232856120063 × 10¹³. So every slope from 1/u_p lies far above γ_e: **AGREE**.

R1 under R-a, exact: (γ_b − 1.000021)/(2.3 × 10⁻⁵) at γ_b(225186.791093158) = 32 773 013 564.4494582030709496010608164315 (the derivation's 32 773 013 564.449458203: AGREE); at 753780.3 exactly 32 773 013 042.56521739130435 (so "at least 3.2773 × 10¹⁰ from 753780.3 up" holds); at 753780 exactly 32 772 999 999.08695652173913.

---

## 4. Test 2: the misses (`ck2_band.py`, `ck2b_ra_domain.py`, `ck4_points.py`)

**The data**, each at its printed digits, with its uncertainty and unit, and its source (SPEC T.2; the derivation's 5.1; the published Lean's literals agree with every one):

| Datum | Printed value, uncertainty, unit | Source | In the box |
|---|---|---|---|
| V4 | G𝓜_S = 1.327 124 400 418 × 10²⁰ m³ s⁻² [TDB], 1.0 × 10⁸ m³ s⁻² | IAU 2026 constants, INPOP21a | ± 1.0 × 10⁸ |
| V5 | au = 149 597 870 700 m, exact | IAU 2012 B2 | exact |
| — | C = 299 792 458 m s⁻¹, exact | the definition of the metre | exact |
| V3 | R_S = 695 658 ± 140 km | IAU 2015 B3, Note 2 | ± 140 km |
| V9 | a = 0.38709927 au, e = 0.20563593; no uncertainty printed | JPL Keplerian Elements, Table 1 | half-units ± 5 × 10⁻⁹ |
| V10 | sidereal period 87.969 d | NASA Mercury Fact Sheet | half-unit ± 0.0005 d |
| V11 | GE row 42.9799 ± 0.0009″ per century; total 575.3100 ± 0.0015″ per century, the ± "simply the root-sum-square of the uncertainties shown in Table 3" (the source's words, CHECK-REAL V11 row) | Park et al. 2017, AJ 153, 121, Table 3 | the comparison values (not varied) |
| V12 | γ = 1 + (2.1 ± 2.3) × 10⁻⁵; b_min = 1.6 R_S (Figure 1) | Bertotti, Iess and Tortora 2003, Nature 425, 374 | b_min from 1.55 to 1.65 R_S |
| — | the Julian century, 36 525 d | DEFINITION | exact |

**The method.** The four conditions of `orbit_turn_remainder_bound` and R_M exactly as `RulersAll.lean` defines them (`rmYm` … `remainderRM`), evaluated in mpmath's interval arithmetic at 80 digits with outward rounding, on closed sub-intervals of the slope times the closed interval K ∈ [0, K_max] (and, for the box, every datum as an interval). On every sub-interval: the conditions, then the lower bounds Θ ≥ π·γ·(u_a + u_p) − R_M (G-RB3, the Lean's form) and Θ ≥ 2π(1/√((1 − γu_a)(1 − γu_p)) − 1) − R_M (G-RB2 (ii) with R2 (iii)); per Julian century ×(36525/87.969)·648000/π, π cancelling exactly. A sub-interval on which a condition could not be shown would be split, never dropped; none needed splitting.

**4.1 The band at 1.6 R_S** (slopes 753780.3120033375386706… to 753781.9094888370065333…, K ∈ [0, 225186.791093158], nominal data, 64 sub-intervals): the four conditions hold on every one. Least over the band, every figure a lower end of an interval:

| Figure | Mine (25 digits shown) | Derivation | Verdict |
|---|---|---|---|
| Mercury's miss, bound π·γ·(u_a + u_p) − R_M | 7 199 528 097.212088970620560622 | 7 199 528 097.21209 | AGREE |
| bound G-RB2 (ii) | 7 350 223 688.695058723015953737 | 7 350 223 688.69506 | AGREE |
| with the GE row's own 0.0009″ | 11 999 213 495.35348161770093437 | 11 999 213 495.3535 | AGREE |
| the turn per century | 10 799 335.125718133455930840933″ | 10 799 335.1257181″ | AGREE |
| against the total 575.3100 ± 0.0015″ | 7 199 173 210.478755637287227289 | 7 199 173 210.47876 | AGREE |
| R_M per century, upper end | over the band 0.794623030868919028846″ (its value at γ_e with K = 225186.791093158: 0.79462296400853″; at γ_b: 0.794622822664529″) | "at most 0.79462289173354″" | holds on the sub-interval of the least miss only (the deriver's own output says so; the prose dropped it): correction 4 |
| y_m, y₀m, E₁ − D̄, Π_lo, least over the band | 0.975803720858356, 0.975803721090388, 2.04097247127964, 0.979346127062429 (cut at 15 digits) | 0.975803771336151, 0.975803771568184, 2.04097247127964, 0.979346171403858 "at the lowest sub-interval" | the derivation's figures are, as it says, those of the lowest sub-interval; the band's least are mine: correction 5 |

With the Lean's own range (slopes 753780 to 753782, K ≤ 225000): at least 7 199 525 117.624229319939772833, above the Lean's 7 × 10⁹.

EVALUATION (carries no result), my quadrature at 140 digits: the family member's own turn at γ_b = 0.1954244959061671370457 rad per revolution (64 and 128 nodes differ by 2.39 × 10⁻¹³⁰), 16 736 502.35891513″ per century, a miss of 11 157 639 586.01009; the linear bound is 0.645256439413 of it. AGREE with every digit the derivation prints.

**4.2 The photosphere** (slopes 471112.1960521362948871… to 471113.8173804727958654…, K ∈ [0, 146358.085715592]): the four conditions hold; miss at least 4 499 689 547.543311051161468410 (derivation 4 499 689 547.54331: AGREE), bound (ii) 4 558 087 119.997339840276930517 (AGREE), turn at least 6 749 577.301214966576742203″ (AGREE), against the total 4 499 334 660.809977717828135076 (AGREE). R_M over the band at most 0.500591719160011713″ (its value at γ_e: 0.500591651901296″), against the derivation's "at most 0.500591631724416″" (the sub-interval of the least miss): correction 4. y_m and Π_lo over the band at least 0.984877321551912 and 0.987230694165721, against the derivation's 0.984877372783099 and 0.987230738202941 (lowest sub-interval, not said there): correction 5.

**4.3 Every datum anywhere in its printed uncertainty or half-unit** (G𝓜 ± 1.0 × 10⁸, a ± 5 × 10⁻⁹ au, e ± 5 × 10⁻⁹, period ± 0.0005 d, R_S ± 140 km, b_min from 1.55 to 1.65 R_S; slopes 730077.67… to 777494.01…; 256 sub-intervals): the four conditions hold; **miss at least 6 973 098 067.841963212319811946** (derivation 6 973 098 067.84196: AGREE); turn at least 10 459 690.081662944818479718″; against the total 6 972 743 181.108629878986478612. At the photosphere with the box (256 sub-intervals): at least 4 498 758 330.763865639929609742; the derivation's 4 498 758 330.75982 comes from 64 sub-intervals (its script's output) and is a lower bound below mine: AGREE (correction 11 asks that the number of sub-intervals be printed). A note of my own, not a claim of the derivation: even with the comparison value and its uncertainty moved by their own half-units (42.97995″, 0.00155″), the box's miss stays above 6 748 159 420.459964.

**4.4 R-a's domain** (|k| ≤ K across Mercury's orbit only). With 2000 sub-intervals equally spaced in the slope, my lower bound for K ≤ 2200150.49648128 came out 7 199 520 333.85, below the derivation's 7 199 520 450.41861: on the first sub-interval (7458 wide) the interval enclosure of R_M per century reaches 7.9696″, while R_M's values at that sub-interval's two ends are 7.7637″ and 7.7702″ (`ck_probe.py`); a wide sub-interval encloses loosely, so the bound is looser, not the figure in doubt. With 2000 sub-intervals spaced geometrically, as the deriver's script spaces them, I get 7 199 520 450.418606045084498816 (AGREE with every printed digit), and with 8000, 7 199 520 465.954251747003942731: the claim "at least 7 199 520 450.41861" holds. For K ≤ 227.779206806848688 to 15 669 675: 7 199 525 646.395404171341606025 (AGREE). The four conditions hold on every sub-interval. EVALUATIONS (carry no result), spot-checked: at K = 2.2 × 10⁶ the conditions hold at 15 827 954.4 and fail at 15 827 954.5 (the derivation's 1.58279544643 × 10⁷ lies between); the family member's least Π₀ over 256 nodes is 6.64 × 10⁻⁹ at 17 507 882.8 and −5.70 × 10⁻⁹ at 17 507 882.9 (the derivation's 1.75078828538 × 10⁷ lies between).

---

## 5. Test 3: "no rulers of the class at γ_e and above", both directions

- **From γ_e on, none.** For γ ≥ γ_e(K, u_*) and |k(u_*)| ≤ K: Y(u_*) ≤ 1 − γu_* + Ku_*² ≤ 0. Lean: `slope_lt_of_rulers_pos` (compiled), and my instance `CheckRbSlope.none_from_ge_member` (at the C of the metre, K = 225000, γ = 753782: every k with |k(u_*)| ≤ K gives Y(u_*) ≤ 0; compiled, three standard axioms). At γ = γ_e itself none either, so "above γ_e", which the derivation writes in four places, says less than the mathematics: correction 9.
- **Below γ_e, some.** With k ≡ K and γ ≥ 2K·u_*, Y is least at u_* on (0, u_*] (my `CheckRbSlope.const_rulers_least_at_end`, general in γ, K, u, t), so Y > 0 on all of (0, u_*] for every γ < γ_e: the band is not empty. Members (compiled): `band_ce_member` (γ = 753781.5, K = 225000: Y > 0 on (0, u_*], Y(u_*) ≤ u_*, the class condition fails: positive rulers of the bound in [γ_c, γ_e) whose rays cannot turn at 1.6 R_S) and `band_bc_member` (γ = 753780.5, K = 225000: Y > u on all of (0, u_*] while the class condition fails: rulers of the page's own class in [γ_b, γ_c) that the published Lean leaves out).
- **Every slope ≥ 1/u_p:** far above γ_e (section 3).

**5.3 REV-16 line 2057** ("and for γ_P ≥ 753780.3 no ray reaches 1.6 R_S"). From γ_c(K) every rulers of the bound has Y(u_*) ≤ u_*, so w = u·f does not rise up to u_* (dw/du = f(Y − u)/Y) and no ray turns at 1.6 R_S; from γ_b(K) to γ_c(K) rulers with Y > u on (0, u_*] exist (`band_bc_member`) and their rays do reach it. 753780.3 is γ_b at K = 2.25 × 10⁵ (753780.3122511…), while γ_c is 753780.9092410… there and 753780.6107732… at K = 20.4. The derivation's correction is right in substance; the exact text is correction 3.

---

## 6. Test 4: G-RB4 and Exports

**6.1 G-RB4, step by step.** (1) γ_b ≤ γ < γ_c gives D₀ = 1 − (1 + γ)u_* ∈ (−K·u_*², K·u_*²]; k_ε = (ε − D₀)/u_*² ∈ (−K, K); k = k_ε + (K − k_ε)φ(u/u_*) is smooth, |k| ≤ K, Y(u_*) − u_* = ε. (2) Since k ≥ k_ε, (Y − u) − ε ≥ (u_* − u)((1 + γ) − (u + u_*)k_ε) ≥ (u_* − u)((1 + γ) − 2K·u_*) > 0: Y > u on (0, u_*]; the slope of Y − u on [u_*/2, u_*] is bounded independently of ε. (3) β − w(u) ≥ c₂(u_* − u)² with c₂ = (min f/Y)·c₁/2 independent of ε, and β(1 − sin θ) ≤ β(π/2 − θ)²/2, so u_* − u ≤ A(π/2 − θ); the θ-interval on which u ≥ u_*/2 does not depend on ε, since β − w(u_*/2) ≥ c₂u_*²/4. (4) δ ≥ (2/(LA))·ln(1 + LAφ₀/ε) − π → ∞, while β ≤ u_* and β ≥ u_*·exp(−∫₀^(u_*) dt/Y) with Y ≥ max(t, c₁(u_* − t)) ≥ c₁u_*/(1 + c₁), bounded independently of ε. Every step holds: **the counterexample stands**, general in u_*, K, γ and M (GENERAL in the rulers; SPECIFIC in the arrangement, like G12.2 itself: B-1, flagged by the derivation's G3).

What it shows: the condition **1 − (1 + γ_P)·u_* − K·u_*² > 0** of `light_turn_enclosure` cannot be dropped (on [γ_b, γ_c) with 1 + γ > 2K·u_*). It shows nothing about the other condition, **1 + γ_P > K·u_***. The derivation's G-RB4 and its section 12 item 2 say "its condition" (singular), which is exact; section 0 item 4, section 6 row 2 and U-RB11 say "without them", which is wider than G-RB4: correction 1. Exports must still state both, because the carrier states both. (Not needed by any result, and not load bearing: applying G-RB4 at a nearer closest approach u₀ ≤ u_*, with k = k_ε on [u₀, u_*], gives the same unbounded coefficient for every slope from γ_b(K, u_*) up, since the intervals [γ_b(K, u₀), γ_c(K, u₀)) cover [γ_b(K, u_*), ∞).)

**6.2 Exports.** Published (line 363): "G12.1 to G12.3: for every rulers that tends to 1 at infinite distance, the light time's coefficient, the turn of a ray and the turn of a bound orbit, each with its exact bound in the second coefficient (3.5 (iv′))." Its carriers: G12.1 (`light_time_coefficient_every_rulers`) needs only Y ≥ y > 0 near infinite distance and k measurable, met by every rulers of the definition; G12.2 (`light_turn_enclosure`) asks 1 + γ_P > K·u_*, 1 − (1 + γ_P)u_* − K·u_*² > 0, u₀ ≤ u_* and |k| ≤ K on (0, u_*], and for γ_P ≤ −1 (`light_turn_bound_slope_le_minus_one`) K·u_*² < 1 with an upper bound only; G12.3 (`orbit_turn_remainder_bound`) asks γ_P > −1, |k| ≤ K on [u_a, u_p] and four conditions of positivity. So Exports is wider than its carriers: **AGREE**. The exact text for the next release is correction 2.

**6.3 The six sentences** (claim box (iii), line 329; E1 part 3, 374; 578; 654; 3.5 (v), 809 and 810; A.4, 1303). Each states the every-rulers result for every rulers that tends to 1 at infinite distance with |k| ≤ K, Cassini read at its rays (and R-a beside it). With c7 the carrier covers every slope at 1.6 R_S: the published Lean for |γ| < γ_b, `mercury_cassini_rb_outside_class` for the rest (Cassini for γ ≤ −1, Mercury alone for γ in [γ_b, γ_e), nothing to carry from γ_e). The photosphere entries: the published derivation for |γ| < γ_b(u_R), section 4.2 for the band (no Lean, as the published photosphere rows have none). R-a: the published Lean has no slope condition. No sentence asks Y > u, so the wider class of c7 (Y(u_*) > 0) loses nothing. **AGREE: they stand as written.** No result is weakened: the only sentence that changes is Exports, brought to its carriers' conditions, told in so many words in the derivation's section 6.

---

## 7. Test 5: the thresholds to 40 digits (`ck3_thresholds.py` → `ck3_thresholds_output.txt`)

**7.1 Method.** REV-16 part MC2's definitions: Mercury's bound (42.9799″ − Θ₀(γ) − R_M(K, γ))/0.0015″, R_M the Lean's `remainderRM`; Cassini under R-a (γ − 1.000021)/(2.3 × 10⁻⁵); under R-b (min(1 + γ, q₋(γ, K, u)) − 1 − Δ_var(u) − 1.000021)/(2.3 × 10⁻⁵). I derived the reduction myself: at a level of n standard uncertainties, Cassini's bound equals n at γ_n = 1.000021 + n·2.3 × 10⁻⁵ (R-a) and at 1 + γ_n = max(T, (T(1 + Ku²) + Ku)/(1 + Tu)), T = 2.000021 + n·2.3 × 10⁻⁵ + Δ_var(u) (R-b; q₋ rises with γ), the same as the derivation's. Θ₀ by the midpoint sum of the analytic periodic integrand with 112 nodes, checked against 224, at 140 digits; Ẽ₀ in closed form. The root in K by a bracketing secant iteration to a relative width below 10⁻⁶⁰, then the sign of the residual checked at K(1 ∓ 10⁻⁴⁵). Controls: Θ₀ per century at γ = 1, 35.81725536942525138530594″, and R_M per unit K, 3.250787531334095 × 10⁻⁶″, both REV-16's at every digit. A grid over γ ∈ [1.0, 1.3] at the R-b 3591 threshold gives no max(Mercury, Cassini) below 3591 (least 3614.57 on the grid).

**7.2 The values** (40 significant digits; numerical uncertainty: bracket below 1.4 × 10⁻¹⁰⁹ to 1.1 × 10⁻⁷³ in K, quadrature below 1.2 × 10⁻¹¹⁶ in K):

| Threshold | Mine | Derivation's 40 digits | On file, digit by digit |
|---|---|---|---|
| R-a 3591 σ (γ_n = 1.082614) | 227.7792068068486882061081954559547913453 | AGREE | rall4 227.779206780845 parts at the 10th; CHECK-RALL 227.77920680673 at the 13th; REV-16 227.779206806848 is the full value cut at 15 digits (rounded it would read …849) |
| R-a 5 σ (1.000136) | 2200150.496481280994960378673042225750733 | AGREE | rall4 2200150.49648127 parts at the 15th; CHECK-RALL and REV-16 2200150.49648128 agree |
| R-a 3 σ (1.00009) | 2201377.447229314286894294919112287244034 | AGREE | rall4 2201377.44722929 parts at the 14th; CHECK-RALL agrees |
| R-b 1.6 R_S, 3591 σ (γ_n = 1.0826453583953159526847726847619) | 20.47465976178544343170570341550839718560 | AGREE | CHECK-RALL 20.474659761776 parts at the 13th; REV-16 20.4746597617854 agrees |
| R-b 1.6 R_S, 5 σ (1.2988833922713024260819092773839) | 225186.7910931579596335154177606632900434 | AGREE | CHECK-RALL and REV-16 225186.791093158: the full value rounded at 15 digits (cut it would read …157) |
| R-b 1.6 R_S, 3 σ (1.2990039935152510755134986866552) | 225312.3718631632954336767082953916645237 | AGREE | CHECK-RALL agrees |
| R-b photosphere, 3591 σ (1.0826466100346243491475515583991) | 12.20030397040704208445539769616530733997 | AGREE | rall4 12.2003039695929 parts at the 10th; CHECK-RALL 12.2003039704031 at the 14th; REV-16 12.200303970407 agrees |
| R-b photosphere, 5 σ (1.3108075963145060254968722998533) | 146358.0857155918902248011539287792907888 | AGREE | rall4 146358.085715591 is the full value cut at 15 digits; CHECK-RALL and REV-16 146358.085715592 rounded |
| R-b photosphere, 3 σ (1.3109348472808873595929789930231) | 146439.7064018951003297165589575187052904 | AGREE | rall4 146439.706401894 parts at the 15th; CHECK-RALL agrees |

Every one of the derivation's 9 full values and 6 crossing slopes agrees with mine at every printed digit (rounded). The claims: REV-16's stored values agree with the full values at every digit they print (its 227.779206806848 cut, its others rounded); rall4's values part from the full values at the 10th significant digit at the latest (the two 3591 σ values; the others at the 14th or 15th, one cut); CHECK-RALL's part at the 13th (two values) or 14th (one) and agree elsewhere: **AGREE**. Every displayed K (20.4, 2.25 × 10⁵, 12.2, 1.46 × 10⁵, 227, 2.20 × 10⁶) and every Lean literal lies below every on-file value of its own threshold (the derivation's "below every value in the table" is a wording slip: 2.25 × 10⁵ is not below 227.78; correction 6).

---

## 8. Test 6: item 8

**Form (b), as general relativity holds it.** The derivation's section 7 states the premise from his printed lines as GR_PROMPT section 1 gives them (one number, fixed at infinite distance, the same for every observer; 1915 p. 833, 1916 pp. 818 to 819; "für eine erste Näherung"), and form (b) as that number held in every platform observer's law, g·s² = G𝓜, which is his (7a), 1915a p. 835, printed as exactly Newton's law with the one constant α (`doc2\EXHIBIT.md` A.2). It says in so many words what is not excluded: his 1915 calculation (α in his metric, which read with each observer's clock and rulers gives the variable's terms to the first power of α/r) and every solution of his equations. **No straw figure: AGREE.**

**"Excluded for every slope", at the strength claimed.** The mathematics carries it: R-b's class at 1.6 R_S by the published statement below γ_b, by Mercury alone in [γ_b, γ_e) (sections 4.1, 4.3), by no rulers from γ_e (section 5), by Cassini for γ ≤ −γ_b (part 1); R-a's class by R1 (published Lean). But the sentences that state it (section 0 item 6; section 7, "Where it stops holding"; section 12 item 1) name the clock step and the free paths and leave out three conditions under which the exclusion holds: Mercury a probe about the Sun alone, round and still (P7, P13; B-1), the source's other rows kept (P14), and the bound on k within the limits of 3.5 (iv′) (they say "every rulers of the bound" without the limits). The page's own 3.5 (v) carries all three. And the figure "more than 1.0799 × 10⁷″ per century" holds at the nominal data (with every datum in its box: more than 1.0459 × 10⁷″). Correction 8 gives the text. **AGREE AFTER CORRECTION.**

**"Even against the 575.31″ total".** The source: Park et al. 2017, AJ 153, 121, Table 3 and abstract: total 575.3100 ± 0.0015″ per Julian century, the ± "simply the root-sum-square of the uncertainties shown in Table 3" (CHECK-REAL, V11 row). The total is the slope of the perihelion angle in the source's 2000-year integration of its own ephemeris, fixed by the MESSENGER ranging data, and Table 3's rows sum to it exactly (planets and asteroids 532.3035″, J2 0.0286 ± 0.0011″, the GE row, Lense–Thirring −0.0020 ± 0.0002″; CHECK-REAL, its paragraph on what the Mercury comparison imports). Recomputed: the band's turn exceeds it by at least 7 199 173 210.478755637 of 0.0015″ (1.6 R_S), 4 499 334 660.809977718 (photosphere), 6 972 743 181.108629879 (the box); 575.3100″ − 10 799 335.1257181″ = −10 798 759.8157181″, the derivation's "about −1.08 × 10⁷″". **The figure is right.** What the comparison with the total removes is Table 3's decomposition into rows and the GE row's computation at the source's β and γ; what it keeps is the source's ephemeris, through its total (IMPORT, V11's own label). The derivation's 4.5 and its answer to U-RB8 should say so: correction 7.

**Agreement never a result.** The derivation's "Agreement, kept apart" states general relativity's rulers Y = f (slope 1) inside the published class, and its agreement with Mercury and Cassini as agreement, carrying nothing. **AGREE.** The burden is placed on the premise of form (b); the observation that decides is named (Mercury's turning points V9 and its rate V11; the ranging data read with the fixed number's paths, NU-8).

---

## 9. Test 7: the cards, in Lean

**Compiled.** `RbSlope.lean` copied unchanged (sha256 b3dd3736…2078f96, the derivation's) to `LEAN\patterns_codex2\check_rb_slope\RbSlopeCheck.lean`; `lake -d LEAN/gemini env lean check_rb_slope/RbSlopeCheck.lean` from `patterns_codex2`: 24 s, exit 0, no error, no warning; no `sorry`, `admit`, `axiom`, `native_decide`, `implemented_by` or `unsafe` in the file. `#print axioms` for all 14 statements: `[propext, Classical.choice, Quot.sound]` and nothing else (`RbSlopeCheck_output.txt`, copied into the work folder).

**My additions** (`RbSlopeCheck2.lean`, the same file plus a namespace `CheckRbSlope`; 37 s, exit 0; two linter warnings in my own lines only, an unused name and a deprecated tactic name; the three standard axioms): `#check` of every c7 statement and of the published one, as Lean prints them, and the members of section 5.

**Part 1, `mercury_cassini_rb_outside_class`**, as Lean prints it: hypotheses `0 < C`; `hm` (1476.625 ≤ G𝓜/C² ≤ 1476.6251, a condition on C met by the metre's C); then for every K, g, γ_P, k: 0 ≤ K, K ≤ 225000, k measurable, |k| ≤ K on (0, u_*], 0 < Y(u_*), the class condition failing, `RallReadingB`. **No NUMERICAL hypothesis** (no bound on the family's turn): **AGREE**. Not empty: the metre's C meets `hm`; γ = 753781, K = 0, k = 0 meet the conditions on the rulers (`rb_outside_class_rulers_member`); `RallReadingB` is not constructed in Lean, but for γ = 753781, k = 0, every closest approach u₀ < 1/(1 + γ) = 1.32664351232 × 10⁻⁶ (below u_*) has Y > u on (0, u₀], so the inverse U of the ray exists and a γ_P between the bounds exists: the hypothesis set is not empty (on paper; the published statement has the same hypothesis and no constructed member either). The band itself is carried without any reading of Cassini by `mercury_alone_steep_slopes`, whose member is constructed in full.

**Part 2, `mercury_cassini_every_bounded_rulers_every_slope`** (and its `_hm` form): its four hypotheses are hΘb1, hΘb2, hΘa1, hΘa2 with exactly the literals of `mercury_cassini_every_bounded_rulers` (respectively `_hm`), read from Lean's printout: **AGREE, it inherits exactly c1's four**. Two of them, hΘa1 and hΘa2, serve only the R-a conjunct, which part 2 does not state; it carries them because it calls the published statement whole. Not a correction (c1 discharges all four, and all four are certified outside Lean, REV-16 MC2); the Lean writer may state part 2 with hΘb1 and hΘb2 only, by repeating the published proof's R-b branch, which would be stronger.

**Against the gate.** Part G (G-RB1 to G-RB3) has no number and no special place: GENERAL in the rulers, SPECIFIC in the arrangement as the published G12.1 to G12.3 (B-1, flagged). Part I: instances whose docstrings begin "Instance of", importing only the published files and Mathlib. G7: `slope_lt_of_rulers_gt` (G-RB1 (ii)) is called by no statement of c7 and carries no sentence of the page; it carries only the correction of REV-16's line 2057, a review file. G8: G-RB1 (i) carries a claim of its own (no rulers of the class from γ_e; section 0 item 1, 4.5's last row), so it is a general statement, not only a step (correction 10).

---

## 10. T1's remaining points

- **The instance requirement, line by line** (section 4 of the derivation): the box names its general results (G-RB1 to G-RB3 with their Lean); each step names its general statement (G-RB3 for the turn, `orbit_turn_remainder_bound` for R_M, G-RB1 for the class edges); the hypotheses met are shown (the four conditions on every sub-interval) and those not met are named (P7, P13); no physics is proved inside the case. **AGREE.** The general statements are new (scratch Lean, derivation section 3), as T1 allows for an obligation with its derivation.
- **Strength:** see sections 6 and 8; the one statement wider than its carrier is "without them" (correction 1); the one weaker than the mathematics is "above γ_e" (correction 9).
- **The author's words:** the derivation quotes none; no result reads against his words; no alarm.
- **Both directions of each "cannot":** "no rulers from γ_e" rests on P8 and P9 only (mathematics; both directions in section 5); "no bound in K alone" (G-RB4) is mathematics. Neither rests on general relativity's own description of a region. No sentence of the author's is said to be shown.
- **The words** of the derivation: none of the listed words in its own sentences (the deriver's `check_words` output, and my own search of the file).

---

## 11. Every recomputed number, at full precision, with its source

All from the printed data of section 4's table; scripts in `CHECK-DERIVE-RB-SLOPE_work\` (outputs `ck1_edges_output.txt`, `ck2_band_output.txt`, `ck2b_ra_domain_output.txt`, `ck3_thresholds_output.txt`, `ck4_points_output.txt`, `ck5_notes_output.txt`). Shown to the digits given; the stored values are the outputs' (40 to 80 digits).

| Quantity | Value | Script |
|---|---|---|
| m = G𝓜/C² | 1476.625038515212453058392344793705956613 m | ck1 |
| u_p; u_a | 3.209984029202732749027773144866751548098 × 10⁻⁸; 2.114980081982528209523409291885529960463 × 10⁻⁸ | ck1 |
| u_a + u_p; u_p − u_a | 5.324964111185260958551182436752281508561 × 10⁻⁸; 1.095003947220204539504363852981221587635 × 10⁻⁸ | ck1 |
| 1/u_p | 31152802.97043630761749278171171634585083 | ck1 |
| u_*; 1/u_* | 1.326644197395857997983916256976943013496 × 10⁻⁶; 753781.6107460872726019712395103096754793 | ck1 |
| u_R; 1/u_R | 2.122630715833372796774266011163108821594 × 10⁻⁶; 471113.5067163045453762320246939435471746 | ck1 |
| revolutions per Julian century | 415.2030829042048903591037751935340858712 | ck1 |
| γ_b, γ_c, γ_e (K = 225186.791093158) | 753780.3120033375386706318408243987779245; 753780.9094888370065333106381962205730342; 753781.9094888370065333106381962205730342 | ck1 |
| γ_b, γ_c, γ_e (K = 225000) | 753780.3122511428585339216931291518556671; 753780.9092410316866700207858914674952915; 753781.9092410316866700207858914674952915 | ck1 |
| γ_b, γ_c, γ_e (K = 20.4) | 753780.610719023730975095736351437783837; 753780.6107731508142288467426691815671217; 753781.6107731508142288467426691815671217 | ck1 |
| γ_b, γ_c, γ_e (photosphere, K = 146358.085715592) | 471112.1960521362948870511930832864834628; 471112.8173804727958654128563046006108864; 471113.8173804727958654128563046006108864 | ck1 |
| the box's band (1.6 R_S; photosphere) | 730077.6702292972957885253884989599616226 to 777494.0135327968539687118282149193660038; 471017.3851900619398288040466289717304583 to 471208.628117506007772659060179061987821 | ck1 |
| R1 under R-a at γ_b | 32773013564.4494582030709496010608164315 | ck1 |
| miss, band 1.6 R_S (bound (i); (ii); 0.0009″; total) | ≥ 7199528097.212088970620560622040763; ≥ 7350223688.695058723015953736901797; ≥ 11999213495.35348161770093437006794; ≥ 7199173210.478755637287227288707429 | ck2 |
| turn, band 1.6 R_S | ≥ 10799335.12571813345593084093306114″ per century | ck2 |
| R_M, band 1.6 R_S | ≤ 0.7946230308689190288455653768703849″ (interval); 0.79462296400853″ at (γ_e, K_max); 0.794622822664529″ at (γ_b, K_max) | ck2, ck2b, ck4 |
| miss, photosphere band (i); (ii); total | ≥ 4499689547.543311051161468409503403; ≥ 4558087119.997339840276930517013815; ≥ 4499334660.809977717828135076170070 | ck2 |
| R_M, photosphere band | ≤ 0.5005917191600117130984545166732775″; 0.500591651901296″ at (γ_e, K_max) | ck2, ck4 |
| miss, box 1.6 R_S; box photosphere (256 sub-intervals) | ≥ 6973098067.841963212319811945504525; ≥ 4498758330.763865639929609742444491 | ck2 |
| miss, R-a domain (2000 geometric; K ≤ 2200150.49648128 and K ≤ 227.779206806848688) | ≥ 7199520450.418606045084498815635994; ≥ 7199525646.395404171341606024536277 | ck2b |
| Θ₀(γ_b) per revolution; per century; its miss | 0.1954244959061671370457 rad; 16736502.35891513″; 11157639586.01009 | ck3 |
| the nine thresholds | section 7.2 | ck3 |

---

## 12. The objections, each with the place that answers it

The derivation's U-RB1 to U-RB11 hold, with corrections 1 (U-RB11) and 7 (U-RB8). Objections this check raised against the derivation, and where each is answered:

| # | Objection | Answered by |
|---|---|---|
| K1 | "The band is empty: no rulers with slope near 7.5 × 10⁵ is positive." | G-RB1 (iii); here section 5, Lean members `band_bc_member`, `band_ce_member` |
| K2 | "π·γ·(u_a + u_p) is a truncated series of the turn." | G-RB2: an inequality for every γ ≥ 0 (steps 1 to 4 checked: Ẽ₀″ = 2(2 + γ)Ẽ₀/Y₀², so 0 < Π₀ < 1; 1/Y₀ ≥ 1 + γu; P17; the means); here 4.1, the evaluated Θ₀ = 0.19542… rad against the bound's 0.12610… rad |
| K3 | "64 sub-intervals can miss a failure between their points." | Each sub-interval is a closed interval of slopes and of K, enclosed whole with outward rounding (here section 4, method) |
| K4 | "The R-a domain figure 7 199 520 450 is not reproduced." | Here 4.4: it is, with the deriver's geometric spacing; with equal spacing the bound is looser, with 8000 sub-intervals tighter |
| K5 | "The thresholds differ between files, so the band depends on which is stored." | Here section 7 (one value each, 40 digits, independent); the band holds for every K up to the largest (derivation 5.4) |
| K6 | "c7 rests on four unproved numerical hypotheses." | Part 1 has none (here section 9); part 2 asks them only for the slopes inside the published class |
| K7 | "The box leaves the comparison value and its uncertainty fixed." | They are the scale of the miss, not data of the computation; moved by their own half-units the box's miss is still above 6 748 159 420 (here 4.3) |
| K8 | "The total 575.31″ is model-free, so the comparison imports nothing." | Founded in part: correction 7 names the import (the source's ephemeris) |
| K9 | "G-RB4 shows both conditions of G12.2 indispensable." | Founded in part: correction 1 (it shows one) |
| K10 | "The item 8 sentences claim the exclusion without the round still setting." | Founded: correction 8 (the result is unchanged; the conditions are written in) |

---

## 13. The corrections (for `derive\DERIVE-RB-SLOPE.md` unless another file is named)

1. **What G-RB4 shows.** Section 0 item 4, old: "and no carrier can hold G12.2 without them (the general counterexample G-RB4)." New: "and no carrier can hold G12.2 without its condition 1 − (1 + γ_P)·u_* − K·u_*² > 0 (the general counterexample G-RB4)." Section 6 row 2, old: "and **no statement can hold it without them** (G-RB4)". New: "and **no statement can hold it without its condition 1 − (1 + γ_P)u_* − K·u_*² > 0** (G-RB4)". Section 10, U-RB11, old: "which hold under their own conditions; no carrier can hold G12.2 without them". New: "which hold under their own conditions; no carrier can hold G12.2 without its condition 1 − (1 + γ_P)u_* − K·u_*² > 0". Why: G-RB4 makes the coefficient unbounded only where that condition fails; it says nothing about 1 + γ_P > K·u_* (section 6.1). The Exports text (correction 2) still states both, since the carrier does.
2. **Exports, the exact text for the next release** (page, line 363; the published HTML). Old: `<dt>4. Exports</dt><dd>G12.1 to G12.3: for every rulers that tends to 1 at infinite distance, the light time's coefficient, the turn of a ray and the turn of a bound orbit, each with its exact bound in the second coefficient (<a href="#r35-all">3.5 (iv′)</a>). The table of the systems` New: `<dt>4. Exports</dt><dd>G12.1 to G12.3, for every rulers Y = 1 − γ_P·u + u²·k(u) that tends to 1 at infinite distance, k measurable: the light time's coefficient, exactly 1 + γ_P (G12.1); the turn of each ray whose closest approach u₀ is at most u_*, exactly, and, with |k| ≤ K on (0, u_*], enclosed with its exact bound in the second coefficient when 1 + γ_P &gt; K·u_* and 1 − (1 + γ_P)·u_* − K·u_*² &gt; 0, and bounded above when γ_P ≤ −1 and K·u_*² &lt; 1 (G12.2); the turn of a bound orbit between u_a and u_p, exactly, and, with |k| ≤ K on [u_a, u_p], within R_M of the family member's with the same slope when γ_P &gt; −1 and four conditions of positivity hold (G12.3) (<a href="#r35-all">3.5 (iv′)</a>). The table of the systems` (the rest of the line unchanged). Why: section 6.2; each condition is a hypothesis of the Lean statement that carries the part. The release is the author's (SPEC d1: N5 not held by msg_1389).
3. **REV-16, line 2057** (`GR\reviews\REV-16.md`). Old: "and for γ_P ≥ 753780.3 no ray reaches 1.6 R_S." New: "and for γ_P ≥ (1 − u* + K·u*²)/u* (753780.9092410 at K = 2.25 × 10⁵, 753780.6107732 at K = 20.4; seven significant digits shown) no ray of a rulers with |k| ≤ K on (0, u*] reaches 1.6 R_S, while from (1 − u* − K·u*²)/u* (753780.3122511 and 753780.6107190) up to there rulers with Y > u on (0, u*] exist whose rays do (DERIVE-RB-SLOPE, G-RB1)." Why: section 5.3.
4. **R_M over the band.** Section 4.1, old: "R_M per Julian century at most 0.79462289173354″;" New: "R_M per Julian century at most 0.79462289173354″ on the sub-interval of the least miss, and at most 0.794623030868920″ over the whole band (interval upper end; at γ_e with K = 225186.791093158 it is 0.79462296400853″);". Section 4.2, old: "R_M per century at most 0.500591631724416″;" New: "R_M per century at most 0.500591631724416″ on the sub-interval of the least miss, and at most 0.500591719160012″ over the whole band (at γ_e with K = 146358.085715592 it is 0.500591651901296″);". Why: the bullet reads as a bound over every slope and K of the band; it is exceeded at γ_e (section 4.1). No miss changes: each miss is computed sub-interval by sub-interval.
5. **The four conditions, over the band.** Section 4.1, after "(at the lowest sub-interval; 15 digits shown)" add: "; over the whole band y_m ≥ 0.975803720858356, y₀m ≥ 0.975803721090388, E₁ − D̄ ≥ 2.04097247127964, Π_lo ≥ 0.979346127062429". Section 4.2, old: "(y_m ≥ 0.984877372783099, Π_lo ≥ 0.987230738202941)" New: "(at the lowest sub-interval y_m ≥ 0.984877372783099, Π_lo ≥ 0.987230738202941; over the whole band y_m ≥ 0.984877321551912, Π_lo ≥ 0.987230694165721)". Why: the least values over the band are at γ_e, not at the lowest sub-interval.
6. **Section 5.4, wording.** Old: "lies below every value in the table, so no displayed statement changes." New: "lies below every on-file value of its own threshold, so no displayed statement changes." Why: read literally, 2.25 × 10⁵ is not below 227.78.
7. **The imports the band result rests on.** Section 2, law list, old: "**Unreviewed laws and imports the band result rests on:** the hint R, special relativity at a place, and Table 3's GE row (P14)." New: "**Unreviewed laws and imports the band result rests on:** the hint R, special relativity at a place, Table 3's GE row (P14), the Sun's G𝓜 through the INPOP21a ephemeris (V4) and Mercury's a and e through JPL's Keplerian elements (V9), read as area radii (P13)." The same in section 12 item 5. Section 4.5, last sentence, old: "So the band's exclusion does not rest on Table 3's decomposition into rows: the other rows would have to add up to about −1.08 × 10⁷″ per century for the fixed number to meet the total." New: "So the band's exclusion does not rest on Table 3's decomposition into rows or on the GE row's computation at the source's β and γ; it still rests on the source's ephemeris through its total, the slope of the perihelion angle in a 2000-year integration of that ephemeris (IMPORT, V11; CHECK-REAL): the other rows would have to add up to about −1.08 × 10⁷″ per century for the fixed number to meet the total." Section 10, U-RB8: add at the end of its answer: "; the total is itself a quantity of the source's ephemeris (IMPORT, V11): what it removes is the decomposition and the GE row's β and γ". Why: item 7 of the physics instructions (every import named); section 8.
8. **Item 8's sentences with every condition.** Section 0 item 6, old: "Held with the clock step and the free paths about the Sun, it is now excluded for every rulers of the bound **and every slope**: the steep slopes, the only slopes on which the published statement was silent, are excluded by Mercury's orbit alone, which would turn by more than 1.0799 × 10⁷″ per century against the source's 42.9799″ (and against the 575.3100″ of every row of its table together)." New: "Held with the clock step and the free paths, with Mercury a probe about the Sun alone, round and still (P7, P13), the source's other rows kept (P14), and every rulers whose second coefficient stays within the limits of 3.5 (iv′), it is now excluded **for every slope**: the steep slopes, the only slopes on which the published statement was silent, are excluded by Mercury's orbit alone, which would turn by more than 1.0799 × 10⁷″ per century at the nominal data (more than 1.0459 × 10⁷″ with every datum in its box) against the source's 42.9799″ (and against the 575.3100″ of every row of its table together); the other slopes as published, Cassini read at its rays (R-b) or as the light time's coefficient (R-a)." Section 7, old: "Held there with the clock step (A3.1, A3.2) and the free paths, form (b) was excluded on the page for every rulers of the bound with slopes below γ_b; **here it is excluded for every slope**:" New: "Held there with the clock step (A3.1, A3.2) and the free paths, with Mercury a probe about the Sun alone, round and still, and the source's other rows kept, form (b) was excluded on the page for every rulers whose second coefficient stays within the limits of 3.5 (iv′) with slopes below γ_b; **here it is excluded for every slope**, under the same conditions:". Section 12 item 1, after "misses the one fixed number by at least 7.1995 × 10⁹ standard uncertainties" add "(Mercury a probe about the Sun alone, round and still, the source's other rows kept, the nominal data)". Why: the page's 3.5 (v) carries these conditions; a sentence that leaves them out is wider than its carrier (section 8).
9. **"Above γ_e" → "from γ_e on".** Section 0 item 1, old: "above γ_e **there is no rulers of the class at all**" New: "from γ_e on **there is no rulers of the class at all**". Section 6, last paragraph, old: "and above γ_e no rulers exists." New: "and from γ_e on no rulers exists." Section 10, U-RB1, old: "above γ_e no rulers of the bound exists (G-RB1 (i))" New: "from γ_e on no rulers of the bound exists (G-RB1 (i))". Section 12 item 1, old: "and above γ_e there is no rulers at all" New: "and from γ_e on there is no rulers at all". Why: at γ_e itself Y(u_*) ≤ 0 too; "above" says less than the mathematics (item 9).
10. **G7 and G8.** Section 8, G8 line, old: "new general statements N = 2 (G-RB2, G-RB3) with one step (G-RB1)" New: "new general statements N = 3 (G-RB1 (i), G-RB2, G-RB3); G-RB1 (ii), `slope_lt_of_rulers_gt`, is called by no statement of c7 and carries no sentence of the page (G7): it is frozen only if a sentence states 'from γ_c no ray reaches 1.6 R_S'". The same in section 11, G7 and G8. Why: G-RB1 (i) carries a claim of section 0 and of 4.5; G-RB1 (ii) carries only the correction of a review file.
11. **Section 4.3, the photosphere box.** After "At the photosphere with the box (" add "64 sub-intervals; ". Why: the script ran 64 there (its output), 256 for the 1.6 R_S box; the reader cannot tell. With 256 the bound is 4 498 758 330.763866, so the printed figure stands as a lower bound.
12. **Displays of lower bounds (the brief and any message or page that shows them).** "at least 4.50 × 10⁹ σ at the photosphere" becomes "at least 4.4997 × 10⁹ σ" (or 4.49 × 10⁹ at three digits); "by at least 3.28 × 10¹⁰ σ" becomes "by at least 3.2773 × 10¹⁰ σ" (or 3.27 × 10¹⁰). Why: 4 499 689 547.54 < 4.50 × 10⁹ and 32 773 013 564.45 < 3.28 × 10¹⁰; a lower bound is shown cut, never rounded upwards (item 11). The derivation itself prints both rightly.
13. **P10, the second reading.** Section 2, P10's "Premise" cell: add "; R_S, which the Cassini source does not print, read as V3's photospheric radius (HYPOTHESIS, as in the docstring of `mercury_cassini_every_bounded_rulers`)". Why: item 7 of the physics instructions; only the place of the band rests on it, and the box covers R_S ± 140 km.
14. **Section 5.4, the letter of the level.** Old: "the threshold of a level L is the K at which Mercury's bound equals L at the slope where Cassini's bound equals L: under R-a that slope is 1.000021 + L·2.3 × 10⁻⁵ exactly (free of K); under R-b, 1 + γ_L = max(T, (T(1 + K·u_*²) + K·u_*)/(1 + T·u_*)), T = 1.000021 + L·2.3 × 10⁻⁵ + 1 + Δ_var(u_*) (q₋ rises with γ). Then 42.9799″ − L·0.0015″ = Θ₀(γ_L) + R_M(K, γ_L)" New: the same with n in the place of L and γ_n in the place of γ_L ("the threshold of a level n is the K at which Mercury's bound equals n …"). Why: L is the project's name for 2G𝓜/C², and every mention of L is read against the proof gate's point 4; n is the Lean's own letter for the level (`rallR_mercury_miss {x n}`).

Optional, not a correction (for the Lean writer, T4): part 2 of c7 may be stated with hΘb1 and hΘb2 only, by repeating the R-b branch of the published proof instead of calling the published statement whole; it would then ask less (section 9).

---

## 14. For the author

1. **The steep slopes are carried, as the derivation says.** I recomputed every figure with my own scripts and interval arithmetic: wherever the class condition of R-b fails, Mercury's orbit alone misses the one fixed number by at least 7 199 528 097 standard uncertainties at the nominal data (6 973 098 067 with every datum in its printed uncertainty or half-unit and the rays' bound anywhere from 1.55 to 1.65 R_S; 4 499 689 547 at the photosphere), with no reading of Cassini; from γ_e on there is no rulers of the class at all, and below γ_e there are (I proved members in Lean). The scratch Lean compiles on my copy with the three standard axioms only; its part 1 has no numerical hypothesis.
2. **Told in so many words (item 9):** nothing is weakened by this check. One sentence of the derivation claimed more for its counterexample than it shows (correction 1): the counterexample shows that one of G12.2's two conditions cannot be dropped, not both. The Exports sentence still has to state both, because the Lean that carries it states both; the exact text is correction 2.
3. **Unreviewed laws and imports the new result rests on:** the hint R, special relativity at a place, Table 3's GE row, the ephemerides' G𝓜 (INPOP21a) and Mercury's a and e (JPL), Mercury read as a probe about the Sun alone, round and still (B-1). The comparison with the source's total 575.3100″ does not rest on its rows, but the total is itself a quantity of the source's ephemeris (correction 7).
4. **The thresholds:** all nine recomputed to 40 digits; REV-16's stored digits are the right ones.
5. **Alarm:** none. No result reads against your words.

---

## 15. Files

- This report: D12`reviews\CHECK-DERIVE-RB-SLOPE.md`.
- Work folder D12`reviews\CHECK-DERIVE-RB-SLOPE_work\`: `ck_common.py` (the data as exact rationals), `ck_digits.py` (digit-by-digit comparison), `ck1_edges.py`, `ck2_band.py`, `ck2b_ra_domain.py`, `ck3_thresholds.py`, `ck4_points.py`, `ck_probe.py`, each with its `_output.txt`; `ck5_notes_output.txt`; `RbSlopeCheck_output.txt`, `RbSlopeCheck2_output.txt` (the Lean runs).
- Lean: `LEAN\patterns_codex2\check_rb_slope\RbSlopeCheck.lean` (the derivation's file, unchanged, sha256 b3dd3736fa76d1774fae41926e7b25d7b86e419dc0bd390fefdd290ce2078f96) and `RbSlopeCheck2.lean` (the same with my additions, sha256 bbd33a0fda5aba61504c94f0dc142f2da262a2df6bff05dc0c1e4bccc4dd4759).
- Nothing else written. No `lake build`; nothing in `patterns`, `patterns_codex` or `gemini`; no git command; no web request; no sub-agent.

Checks on this file, run from `GR\project\tools\` (outputs in the work folder): `check_words.py` 0 in our own sentences, 0 in Lean names; `check_L.py` REGION 1, beside the no-difference sentence; its FORMULA and OTHER entries are the level written L in the derivation's section 5.4, quoted in correction 14.

**Finished** 04:30 PST, Sunday 6 December 2026 (by `date`).
