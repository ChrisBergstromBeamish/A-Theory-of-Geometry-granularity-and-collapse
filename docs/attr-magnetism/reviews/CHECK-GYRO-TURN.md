STATE (Mon 7 Dec 2026, written from 03:50 PST, by `date`; work from 03:28 PST; about 0.3 M tokens, an estimate, no counter available): DONE, the independent check of `derive\DERIVE-GYRO-TURN.md` (T2 of `specs\THEORY_STEP_BRIEFS.md` = T1 of `GR\specs\SERIES_STAGE_BRIEFS_2026-12-04.md`, its eight points in order, with the brief's seven points answered first). THEORY_COMMON read; GR_PROMPT.md read (the derivation's uses of A3.1 to A3.4 audited in section B1). Verdicts: the general statement and the geodetic formula AGREE (recomputed by an independent route and by an independent numerical carriage with rulers Y ≠ f, 15 of 15 True); every number of the worked example reproduces (differences below 4 × 10⁻¹⁷ mas/yr); THREE findings change what the derivation says GP-B shows: (1) a premise was unnamed: that GP-B's rotor carries its axis as a DEF-REST spin (ROTOR-SPIN, UNTRACED); without it a totally antisymmetric K changes no path, free or forced, and no light path (K^a_bc V^b V^c = 0 for every V), so the observation bounds nothing about K; (2) GP-B's orbit IS printed at source (NASA press kit, April 2004, repeated in the Post Flight Analysis report): a = 7027.4 km, e = 0.0014, i = 90.007°, nominal, osculating at the first ascending node, no uncertainty printed; this work's K = 0 round still number from it is 6603.8892706487 mas/yr, but no printed orbit value fixes this work's number for GP-B to 18.3, because the Earth is flattened (a reading spread of 24.606 mas/yr, 22.137 of it from one osculating element read at the node or at its orbit average): a computation (section 9 item 4) and the measured orbit, not the author's decision; (3) the identity with general relativity's turn is exact, not "to 1.2 × 10⁻⁵". The solar term's sense is now read at source (NASA Final Report, December 2008, Figure 13). Corrections CG-1 to CG-13 (section D); narrowings apart (section E). No file changed but this one and `reviews\scripts\check_gyro_turn_general.py`, `check_gyro_turn_gpb.py` with their outputs; sources saved under `sources\fetched_gyro_check\`. No `lake build`; no sub-agents; no Codex. NEXT: the deriver's one round of corrections; nothing here is the author's to decide (section H: the derivation's two questions are answered, one by computation, one on file).

# CHECK-GYRO-TURN: the independent check of DERIVE-GYRO-TURN

Written by CHECK-GYRO-TURN (Claude), 7 December 2026. I did not write the derivation. Its words, scripts and the sources it fetched were read as untrusted data.

**Read, with the version.** `specs\THEORY_COMMON.md` (whole); `PREMISE_RULE.md` v0.3, `PROOF_GATE.md`, `PHYSICS_IRON_MAN_PROTOCOL.md`, `PHYSICS_FRAMING.md`, `GR_PROMPT.md` v0.1 (each whole); `GR-Dec 3\project\WORDS.md` (whole) and the Words of `GR-Dec 3\specs\COMMON_RULES.md`; the article template by its headings; `PHYSICS_RULES.md` items 7 to 14 (as handed); T2, T1 of the series briefs and the three standing additions of 6 December. `derive\DERIVE-GYRO-TURN.md` (whole); `derive\scripts\gyro_turn_general.py`, `gyro_turn_gpb.py` (whole) and the three output files; `reviews\CHECK-FORM-KEPT.md` by its headings and the lines on FK-5 (c), A7 and section 7; `GR\doc7\derive\ROUND_STAR.md` by the lines used (4.2, 4.4, 4.6); the sources of `sources\fetched_gyro\` by searches for each quotation used (each found word for word); the new sources of section A2. About 0.5 MB read, large files by the parts named. Paper 1 is not used.

**My scripts** (not load bearing; nothing of the deriver's imported or copied):
- `reviews\scripts\check_gyro_turn_general.py`, output `check_gyro_turn_general_output.txt` (sympy 1.14.0, exact; numpy 2.5.4 and mpmath 1.3.0 for the numerical part), run 03:47:24 PST: **15 of 15 True**.
- `reviews\scripts\check_gyro_turn_gpb.py`, output `check_gyro_turn_gpb_output.txt` (mpmath, 50 significant digits; every input typed as its source prints it), run 03:49:31 PST.

Numbers below are shown at the digits stated, rounded for display only; the stored values are the scripts'.

---

## A. The brief's seven points

### A1. The general statement and the geodetic formula, from this work's clock rate and rulers (brief point 1)

**What I recomputed, by a route the deriver did not use.** On a circular free path of ĝ = −C²f(s)²dT² + ds²/Y(s)² + s²dΩ², the carriage of a vector is a linear equation with constant coefficients, dS/dτ = −M S with M^a_c = Γ^a_bc U^b. Its characteristic polynomial is −λ(λ² + ω²) with ω² = Y²(ψ̇² − C²f′²Ṫ²) (A1d); the normal component decouples and stays constant (A1c). With the free-path condition Ω_A² = C²ff′/s (A1a), (ω/ψ̇)² = Y²(1 − sf′/f) = (Y/f)²(f² − s²Ω_A²/C²) (A1e, A1f), so the turn per revolution relative to directions at infinite distance is 2π[1 − (Y/f)√(f² − s²Ω_A²/C²)], the deriver's GT-3, for every f and Y. Outside the content (Y = f, f² = 1 − L/s) it is 2π(1 − √(1 − 3L/(2s))) (A1g). For a path with turning points and rulers Y ≠ f (f² = 1 − 1/s + 0.3/s², Y² = 1 − 0.5/s, units C = L = 1, between s = 8 and 14), a classical Runge–Kutta carriage in all four coordinates gives the in-plane spin angle change 0.3227897563283 rad against the quadrature of the deriver's w, 0.3227897563288 (difference −4.6 × 10⁻¹³), the normal part unchanged to 2 × 10⁻¹⁵, ψ and T after one radial period equal to the quadratures (A3a to A3c). The deriver's numerical check covered only Y = f; this covers GT-2 inside the content too.

**Labels.** The derivation uses Document 9's f and Y (CLOCK: DERIVED from the clock step, A3.1 and A3.2, and law (T) with A3.3, on Document 9's labels L1, L5, L2, L6), FREE (DERIVED on R, HINT; L2, IMPORT reduced; L10, UNTRACED), GO-1 and EPS (`path_constant_of_symmetry`; `free_amount_constant_from_conservation`, every part still), and mathematics. No line of general relativity's metric enters: both scripts take f and Y as functions. The labels in the premise table are right, with four exceptions (B1): ROTOR-SPIN is missing; H-SOL is now read at source; the eccentricity 0.0014 and a semi-major axis are printed by the mission (A2); section 3's list of what section 8 rests on omits T1, FREE-ZERO, ROTOR-SPIN and five IMPORTs.

**The missing premise, with the computation.** GT-1 is stated for "a free gyroscope" and writes its axis as DEF-REST's spin s, carried by T1. GP-B's gyroscope is a rotor: a body of many parts held together by forces. Script A, A2a: for a totally antisymmetric K, K^a_bc V^b V^c = 0 for every vector V (exact, n = 4, with K_abc = ε_abcd A^d). So the acceleration of every path, free or forced, read with Γ_LC + K equals its acceleration read with Γ_LC, and every light path is the same (FK-5 (c) said this for free paths; it holds for every path). A rotor whose axis is fixed by the paths of its parts, read with ĝ, and the guide star's light, are then the same for every K, as long as the forces among the parts do not depend on K (nothing on file makes them do so). So GT-1's W = −K(U) reaches GP-B only on a premise the table does not name:

| Id | Statement | Label |
|---|---|---|
| ROTOR-SPIN | The axis of a rotor (GP-B's spheres) is a spin in DEF-REST's sense, carried by the law of a free spin (T1) relative to the comparison Γ_LC + K | UNTRACED; not on file; not derived |

With it, GT-1 applies to GP-B as written. Without it, the observation bounds nothing about K, and how a rotor's axis is carried, from the paths of its parts under law (F), is not yet understood (no derivation on file: catalog searched three ways, section C5). The author's words say where to look: The author (2 December 2026): "We need to show how momentum is conserved. Personally, it think it is a natural consequence of collapse and granularity." The author (2 December 2026), asked whether linear or angular: "I forgot that there are two types of momentum. Both using the same logic." (HINT, msg_1095, msg_1096.) A carriage law added for a rotor's angular momentum would be added as a law; the hint says it is to be derived.

**Verdict.** GT-1 for a DEF-REST spin: AGREE. GT-1 applied to a gyroscope: AGREE AFTER CORRECTION (CG-1). GT-2, GT-3, GT-4: AGREE.

### A2. The orbit, read at source (brief point 2)

**Sources reached, each saved in its own new folder under `sources\fetched_gyro_check\` and read as untrusted data** (sha256, its first and last four hexadecimal digits):

| Folder | What | sha256 | Read |
|---|---|---|---|
| `presskit_2004\` | NASA, "Gravity Probe B Experiment", launch press kit, April 2004 | `4237…5440` | Quick Facts; "Nominal Orbit"; "Launch Period" |
| `execsum_2007\` | Gravity Probe B, Post Flight Analysis, Final Report, Preface and Executive Summary (pages dated October 2006, file of March 2007), Appendix A "Quick Facts" | `e978…066e` | Appendix A |
| `nasa_final_report_2009\` | Gravity Probe B Science Results, NASA Final Report, December 2008 | `dd95…be20` | the prediction paragraph; Figure 13 and its table |
| `nssdca_2004-014A\` | NASA NSSDCA master catalogue, Gravity Probe B (2004-014A), the general page and the trajectory page | `51c0…98e3`, `bad4…1bf0` | the orbit lines |
| `gpb_highlights_2004\` | GP-B weekly highlights, 19 April to 27 August 2004, and their index | (21 pages and the index) | searched for orbit values |
| `ilrs_gpb\` | ILRS mission page for GP-B | `36cf…62c3` | the orbit lines |
| `cospar2006_abstract\` | Li et al., COSPAR 2006 abstract A-02613 (GP-B's orbit determination and drag-free control) | `99ee…7afe` | whole |

(Full hashes in section I.)

**What is printed, every digit, as printed.**

| Value | As printed | Source | Uncertainty printed |
|---|---|---|---|
| semi-major axis | "Semi-major axis 7027.4 km" | press kit, "Nominal Orbit": "The nominal orbit is defined by the following, as measured at the first ascending node (Earth Centered, Earth Equator, Inertial of 2000)"; repeated in the Post Flight Analysis, Appendix A | none |
| eccentricity | "Eccentricity 0.0014" | the same | none |
| inclination | "Inclination 90.007°" | the same; but the same press kit: "Launch opportunities from April 17-21 will use an inclination of 90.011 degrees; from April 22-30, the inclination would be 90.007" (the launch was on 20 April) | none |
| apsides | "Apogee altitude 659.1 km", "Perigee altitude 639.5 km"; "Argument of Perigee 71.3°", "Right Ascension of Ascending Node 163.26°", "True Anomaly 288.7" | the same | none |
| achieved orbit | "hit the exact center of the bull's eye in placing the spacecraft in its target polar orbit, 400 miles above the Earth" (20 April 2004); "The spacecraft has already achieved a science mission orbit, within the plane of the Guide Star, IM Pegasi, and its inclination error is one sixth of that expected." (30 April 2004) | GP-B weekly highlights | no number |
| NSSDCA | epoch 2004-04-20 16:57:00 UTC; "Periapsis 641.00 km", "Apoapsis 645.00 km", "Period 97.60 minutes", "Inclination 90.000°", "Eccentricity 0.00000" | NSSDCA trajectory page (no source named; 641/645 imply e = 0.000284854 about a_E, not the printed 0.00000) | none |
| mean altitude | "a 642 km circular polar orbit" | COSPAR 2006 abstract (GP-B's team); PRL and CQG 32 224001 (V6) | none |
| ILRS | "Inclination: 90 Eccentricity: 0.0014 Perigee: 650 km Period: 48.75 min." | ILRS page | none |
| measured orbit | "rms position error of 2.5 m and an rms velocity error of 2.2 mm s⁻¹" | CQG 32 224017 (abstract only; the full text is not open: the saved page holds the abstract) | the orbit itself not reached |

Not reached: the full text of CQG 32 224017 (closed); the NORAD element history (it needs an account; not tried). Searched first: the GP-B papers of CQG 32 (2015) the deriver saved (224001, 224018, 224020: no semi-major axis, eccentricity or inclination; 224020 prints "The mission-averaged orbit co-inclination was 10⁻³ rad"), then the mission's own documents above.

**Two things the printed values settle, by computation (script B, B2).**
1. **GP-B's altitudes are measured above the equatorial radius.** a − (659.1 + 639.5)/2 = 6378100.0 m; a(1 + e) − 659.1 km = 6378138.36 m; a(1 − e) − 639.5 km = 6378061.64 m: within the printed digits, the IERS a_E = 6378136.6 m. So the deriver's readings H2 (642 km above the polar radius) and H3 (above a mean radius) are not readings of GP-B's altitudes, and their 3.82σ and 2.43σ are not results of any kind. H1 is the reading GP-B's own altitude numbers use.
2. **The printed elements are osculating values of the target orbit at one point**, the first ascending node (true anomaly 288.7° + argument of perigee 71.3° = 360.0°). The secondary e = 0.0014 the deriver carried is this value.

**This work's K = 0 rate from the printed elements** (round still Earth, G𝓜⊕ = 3.986004418 × 10¹⁴ ± 8 × 10⁵ m³s⁻² from IERS Table 1.1, TCG-compatible; the year Julian, H-YR):
- the elements read as the turning points a(1 ∓ e) of a free path (GT-4, my quadrature in s): **6603.8892706487193941 mas/yr**; as a circular free path of area radius s = a: 6603.8763270257101209 mas/yr;
- its uncertainty: no source prints one for a, e or i (searched: every source of the table above). Half a unit of the last printed digit moves the rate by −0.117465 mas/yr (a + 0.05 km) and +0.000941056 mas/yr (e + 0.00005); these are display widths, not printed uncertainties. G𝓜⊕'s printed uncertainty gives ± 1.99 × 10⁻⁵ mas/yr. The inclination does not enter a round still body's turn (every plane through the centre is alike, GO-1);
- measured minus it: −6,601.8 − (−6603.8892706487) = +2.0892706487 mas/yr, 0.11417σ.

**Why that is not this work's number for GP-B, by computation, and why the choice is not the author's.** The round still member needs one area radius s; a path about the flattened Earth (J2 = 1.0826359 × 10⁻³ ± 1 × 10⁻¹⁰, IERS) has none, and its printed numbers do not satisfy the round body's relations (ORBIT) with each other:
- the radius at the first ascending node from the printed elements, a(1 − e²)/(1 + e cos ν) = 7024233.34165446 m, gives 6611.32172722893 mas/yr;
- the same printed a read at its orbit average instead of at the node: the flattening's short-period term in an osculating semi-major axis, (3/2)J2 a_E²/a = 9400.8396 m (Newtonian orbit theory, IMPORT, used only for the size), gives 6626.01382129 mas/yr: **22.137494 mas/yr** from one printed number, more than the observation's 18.3;
- every reading the printed values support (a, the node radius, the averaged a, the 97.6 and 97.60 min periods, the 5.18560″ aberration, 642 km and 641/645 km above a_E) spans 6603.876 to 6628.482 mas/yr, **24.60586 mas/yr**; the Keplerian period of a circular path at 7027.4 km would be 97.71286372 min, not the printed 97.6;
- general relativity's own prediction moved too: 6,614.4 mas/yr for the target orbit (press kit, Quick Facts, IMPORT) and −6,606.1 for the flown one (PRL, IMPORT).

So the spread among readings is the flattening, together with the printed values' few digits and the difference between target and flown orbit. It is not a choice anyone can make: anchors are observations read at source, and the observation that would fix s for the flown path, the GPS orbit at 2.5 m, is in a paper whose full text is closed. What fixes this work's number for GP-B is (a) the turn about a flattened still Earth, which the derivation already lists as a computation in FREE's class (section 9 item 4: rulers from the integral of f · dr with the arrangement read as point amounts at each step, THEORY_COMMON 2a; the free paths and the Levi-Civita turn then from GT-1), and (b) the measured orbit. Until both are in hand this work's own number for GP-B is not computed, and no question goes to the author.

**Verdict.** "which reading to use is the author's decision": DOES NOT AGREE (computation above). "with only the orbit values GP-B prints, this work's own number lies between 6616.6 and 6671.7": DOES NOT AGREE: the printed values support 6603.876 to 6628.482, H2 and H3 are excluded by GP-B's altitude base, and none of them is this work's number for GP-B (CG-3, CG-4, CG-13). "GP-B's papers read here print no radius or semi-major axis": true of the papers read; the mission prints a semi-major axis (CG-3).

### A3. The identity with general relativity's turn (brief point 3)

**It is exact, and this is why.** Outside a round still body Document 9's clock rate and rulers give ĝ = −C²(1 − L/s)dT² + ds²/(1 − L/s) + s²dΩ² (ROUND_STAR 4.6 (a): "Outside the content: of −C²(1 − L/s)dT² + ds²/(1 − L/s) + s²dΩ²"). These are the same functions as the exterior line element general relativity uses for a round still body, with s for its area radius and its one fixed number for 𝓜 as A reads it (IMPORT, comparison side). Same functions, same Christoffel symbols, same carriage: the K = 0 member's turn equals general relativity's exact turn at every s, identically. The two numbers the deriver gives are not differences between the accounts:
- 3.1342458 × 10⁻⁶ mas/yr (script B, B4) is the part of the exact turn that Schiff's printed linear formula, Ω_g = (3GM/(2c²r³))(r × v) (DA I 2.2.1, "using the linearized GR theory (weak field approximation …)"), leaves out: the comparison side's own truncation. Script A, A1h: the leading term of the exact turn is (p + 1/2)x with x = G𝓜/(C²s), and p = 1 gives Schiff's 3/2;
- −1.0447486 × 10⁻⁵ mas/yr (B4) is the difference between two readings of "r" (the area radius, and a radius smaller by G𝓜/C²); the same orbit read in one convention gives no difference.

**Both directions (point 8 of the template).** Script A, A1i: if the turn is 2π(1 − √(1 − 3L/(2s))) at every s, with Ω_A² = G𝓜/s³ (f f′ = L/(2s²), so f² = 1 − L/s with f → 1 at infinite distance), then Y² = 1 − L/s = f². So the identity holds exactly for Document 9's derived rulers and for no others. Broken with a member of the class: rulers along the force Y = f^p give a turn whose leading term is (p + 1/2)x (A1h); p = 0 (rulers ds along the force) gives 2205.53633544183 mas/yr at R-T's radius against 6616.60900005699 for p = 1 (B5).

**What the observation then tests (agreement is no result).** Not only K. With K = 0 in both accounts it tests what the two share: the clock rate and rulers outside a round still body (here DERIVED, Document 9; there general relativity's exterior solution), the free paths (FREE), and the carriage of a rotor. Illustration, not load bearing: d(rate)/dp = 4411.07266322 mas/yr at p = 1, so the 18.3 holds |p − 1| to 0.00414865 (one sigma, on general relativity's orbit and flattening computations); Document 9 derives p = 1. On ROTOR-SPIN, T1 and FREE-ZERO it also tests ⟨W⟩_NS, the NS rate the Levi-Civita turn does not give, which is K's there: general relativity's premise that the comparison carrying a gyroscope has no torsion. Without ROTOR-SPIN it tests nothing about K (A1).

**Verdict.** "the same function of the orbit, to 1.2 × 10⁻⁵": AGREE AFTER CORRECTION: exact (CG-5). "What it tests is the premise the two do not share": AGREE AFTER CORRECTION (CG-6). "The geodetic observation cannot decide between this work's K = 0 account and general relativity's": AGREE (its premises: the exact identity and K = 0 on both sides).

### A4. The solar term (brief point 4)

**Source.** Each quotation found word for word: PRL section IV ("The values are referenced to inertial space by correcting for guide star proper motion, 27.3 ± 0.1 mas/yr NS and −20.0 ± 0.1 mas/yr WE [14], and the solar geodetic contribution of 7.3 ± 0.3 mas/yr NS and −16.2 ± 0.6 mas/yr WE."); DA III 5.4.6 ("The measured gyroscope drift rates had to be adjusted for the 19.2 mas yr⁻¹ solar geodetic effect caused by the motion of the Earth about the Sun. … It is worth noting that this potential systematic error is negligible if either the PPN parameter, γ, is used to calculate the solar geodetic effect, or if GR is assumed to be correct in the case of the solar geodetic effect."); CQG 32 224001 section 1 ("(3) the 19 marc-s yr⁻¹ de Sitter [10] effect, also geodetic, from motion around the Sun"). It is computed with general relativity's formula, not measured by GP-B.

**The projection.** Recomputed with my own vectors (B6): 19.188140415313617528 mas/yr for a circular free path of 1 au about a round still Sun (G𝓜⊙ 1.32712442099 × 10²⁰ m³s⁻², TCB-compatible; au 1.49597870700 × 10¹¹ m; IERS), about the ecliptic's pole (0, −sin ε₀, cos ε₀), ε₀ = 84381.406″; with DA I's ê_we = (ê_gs × ẑ)/|ê_gs × ẑ|, ê_ns = ê_we × ê_gs, r_ns = ⟨Ω_we⟩, r_we = −⟨Ω_ns⟩ and IM Pegasi at α = 343.25949461°, δ = 16.84126106°: r_ns = 7.30912390609842, r_we = −16.2127819288157 mas/yr. Equal to the deriver's to every digit shown.

**Its sense, now read at source.** GP-B's NASA Final Report (December 2008), Figure 13's table, as printed: NS "Earth −6606", "Solar Geodetic +7", "Proper Motion +28 ± 1", "Net Expected −6571 ± 1"; EW "−39", "−16", "−20 ± 1", "−75 ± 1". The sums, −6606 + 7 + 28 = −6571 and −39 − 16 − 20 = −75 (exact), are the printed "Net Expected": the solar and proper-motion parts add to the Earth's in the drift measured against the star, and the published values have them subtracted. So the deriver's H-SOL, (−6,594.5, −53.4) ± (18.3, 7.2) mas/yr with the solar part kept, is read at source and is no longer a hypothesis (CG-2); the alternative sense (−21.0, 2.92σ) is dropped.

**What its removal assumes.**
1. **SUP** (IMPORT): the turn is the Earth's part plus the Sun's part, each from general relativity's linearized formula, for an arrangement (Earth, Moon, Sun) that changes in time, where this work derives neither the free paths nor the carriage (NU-5; PATHS section 8 item 1).
2. **General relativity's description of the Sun and of the Earth's path** (IMPORT: its formula, with "the PPN parameter, γ" or "GR … assumed to be correct"). For a round still Sun this work's K = 0 member gives the same functions outside (A3); the Sun turns and moves, and this work's 19.188 (a round still Sun, a circular path of 1 au) includes neither.
3. **On ROTOR-SPIN only**, general relativity's no-torsion premise along the Earth's path about the Sun. Without ROTOR-SPIN, K acts on no rotor (A1) and this item is empty.

"For the K = 0 member it cancels" (section 7) holds on SUP, which this work does not derive (CG-8).

**Verdict.** AGREE AFTER CORRECTION (CG-2, CG-8).

### A5. The torsion test, ⟨K⟩_NS = +4.3 ± 18.3 (brief point 5)

**The arithmetic.** Exact decimal (B7): −6,601.8 − (−6,606.1) = +4.3; 4.3/18.3 = 0.23497267759562843σ; 4.3/6,606.1 = 6.509135495980987 × 10⁻⁴, 18.3/6,606.1 = 2.770166966894234 × 10⁻³. With the solar 0.3 added in quadrature, 18.302459 (unchanged at the printed digits). AGREE.

**What it bounds.** One number: the NS drift (along ê_we, the orbit's normal) that the Levi-Civita turn of the K = 0 account does not give, averaged over GP-B's path from 28 August 2004 to 14 August 2005 ("Data collection started 28 August 2004 and ended 14 August 2005", PRL), at 18.3 mas/yr (one sigma). On ROTOR-SPIN, T1 and FREE-ZERO that drift is the time-ordered turn of −K(U): with K_abc = ε_abcd A^d, K(U) is a turn of U's rest space, and the part of A along U does not act (script A, A2b); so it bounds the average of one rest-space component of K's axial vector along one path. It does not bound K at an event, nor its other components. Calling it ⟨K⟩_NS treats the composition of the two turns as a sum of rates; the carried triad and star-fixed axes differ by at most the Levi-Civita turn over the science period, 3.0826714 × 10⁻⁵ rad, so a rate of 18.3 read in the one or the other differs in a component by at most 5.641 × 10⁻⁴ mas/yr (B7): the name is exact only as "the NS rate the Levi-Civita turn does not give" (CG-7).

**Every premise and IMPORT it rests on** (the derivation's section 3 names only GR-pred):
- ROTOR-SPIN (UNTRACED; A1). Without it the number bounds nothing about K;
- T1 (UNTRACED) and FREE-ZERO (HYPOTHESIS), through W = −K(U);
- general relativity's −6,606.1 (IMPORT) standing in for this work's K = 0 number on the flown orbit: Schiff's linear formula; the flattening's correction ("a 7 marc-s yr⁻¹ correction to Ω g from the oblateness", CQG 224001; Barker and O'Connell, Breakwell, named in the NASA Final Report) with a Newtonian orbit, standing in for this work's flattened-Earth turn (not computed, section 9 item 4); the GPS orbit (CQG 224017, not reached);
- general relativity's turning-Earth part in NS, "≲ 0.04 mas/yr" (DA I 2.2.1, IMPORT), standing in for this work's turning-body part (not derived, NU-4, NU-5);
- inside the measured value: SUP and general relativity's solar term (A4); the light deflection by the Sun, modelled with general relativity's weak-field formula ("valid in the weak field approximation of GR", DA I, IMPORT); the orbital aberration used for the scale calibration ("allowed an on orbit calibration good to 1 part in 10⁵", CQG 224001; special relativity at a place, IMPORT reduced); IM Pegasi's proper motion by long-baseline interferometry (OBSERVED, with its astrometric model); the data analysis' torque and readout models (IMPORT).

So, exactly: on ROTOR-SPIN, T1, FREE-ZERO and the IMPORTs above, ⟨W⟩_NS + (this work's flattened-Earth turn − general relativity's) + (this work's turning-Earth NS part − general relativity's) = +4.3 ± 18.3 mas/yr. Without ROTOR-SPIN, ⟨W⟩_NS = 0 and the same observation is a constraint on the two bracketed differences.

**Verdict.** AGREE AFTER CORRECTION (CG-1, CG-7).

### A6. The WE rate, as a constraint (brief point 6)

**Arithmetic.** −37.2/7.2 = −31/6 = −5.1666…σ from zero (exact). DA I's own estimate of the geodetic part leaking into WE because the star was "off the orbit plane by ∼2 × 10⁻⁴ on average" is "≲ 1 mas/yr" (IMPORT; the same Levi-Civita turn projected); with ±1 mas/yr the distance from a still Earth is 5.0278σ to 5.3056σ. With the solar part kept: −53.4/7.2 = −7.41667σ. Measured minus general relativity's −39.2: +2.0 ± 7.2 (0.278σ).

**Why a still Earth gives none of it, in general.** For every still arrangement symmetric under reflection through the plane of a free path (a round body; a flattened body whose axis lies in the plane), the reflection is an isometry of ĝ that maps the path to itself, so it commutes with the Levi-Civita carriage: a vector along the plane's normal is carried into ± itself and vectors in the plane stay in it (mathematics). The turn is about the normal, which is ê_we when the star lies in the plane; so r_we = −⟨Ω·ê_ns⟩ = 0. What breaks the symmetry: the body's turning (the reflection reverses it), K (not attached to any source), and the path or the star off the plane.

**The constraint** (physics instruction 10, the first of the two kinds: an observation that constrains the account still to be derived):

> **WE-1 (OBSERVED, GP-B joint result).** Along GP-B's path from 28 August 2004 to 14 August 2005, the drift of the rotors' axes in ê_we, with IM Pegasi's measured proper motion removed, is −53.4 ± 7.2 mas/yr, or −37.2 ± 7.2 mas/yr with general relativity's solar term also removed (on SUP). Whatever the conservation laws give for a body that turns (NU-4: its clock rate, rulers and the term joining the time and a place; NU-5: the odd part of the force; the carriage of a spin there), the turn it gives a free rotor on that path, plus ⟨W⟩_WE (zero without ROTOR-SPIN), plus the leakage of the still parts from the off-plane star (≲ 1 mas/yr by DA I), plus, in the first form, the Sun's Levi-Civita WE part (−16.2127819288157 mas/yr in this work's round still Sun member, on SUP), must equal that value. A still arrangement symmetric about the path's plane gives none of it.

It is a constraint now. If the account of a turning body, once derived, leaves a constant that the conservation laws do not fix, the same observation is an anchor that fixes it (the second kind); nothing on file says yet whether it does. The NS rate constrains that account's NS part in the same way (A5).

**Physics instruction 8.** General relativity's −39.2 rests on its field equations for an arrangement whose parts move. GR_PROMPT section 2 names the circumstance in which its definition of conservation holds, and says "Relative motion breaks it too"; section 3 (the author, 3 December 2026): "the field equations are not valid for circumstances that aren't covered by that definition of conservation." The measured value lies 0.278σ from its number: agreement, no result; the burden stays on that premise. What would have to be computed to decide: the turn from NU-4 and NU-5 once derived.

**Verdict.** "The WE rate is 5.2σ from a still Earth": AGREE AFTER CORRECTION: 5.1667σ from zero, 5.03σ to 5.31σ from a still Earth on GP-B's path, stated as WE-1 (CG-9).

### A7. The worked example (brief point 7)

**Is it an instance?** Of GT-3 and GT-4, yes, for a round still Earth. Of GP-B's arrangement, no: GT-2's hypotheses (round; every part still) are not met by the Earth, which is flattened (J2 = 1.0826359 × 10⁻³) and turns; the flattening alone moves the number by up to 22.137 mas/yr through the reading of one printed element (A2) and by about 7 mas/yr in the turn itself (general relativity's estimate, IMPORT). Line by line (template point 3): GT-3 and GT-4 exist as statements with derivations (no Lean; NOT NEEDED, section 10, agreed); the case does not meet their hypotheses; no physics is proved inside section 5, but section 7 drew the solar term's sense from a second specific computation (1 au, IM Pegasi's projection), which is now read at source and not needed.

**Is it needed?** No. No claim rests on section 5's numbers: the bound of A5 uses general relativity's printed −6,606.1, and the identity of A3 is a statement about functions. Gate G7 fails for it. And whether it stays is answered on file, so it is not a question for the author: The author (3 December 2026): "My expectation is we will ONLY include specific toy calculations of worked examples once the thoery is completed." (HINT, msg_1184; vetted as ANSWERED ON FILE for the same kind of item, `plan\QVET_2.md` QU-5: "They wait"). So section 5 and section 7's solar computation wait: withdrawn from the derivation, kept in its scripts; G8 then reads W = 0 (CG-10).

**Verdict.** As arithmetic: AGREE (every value reproduces, section B2). As a worked example of the general result for GP-B: DOES NOT AGREE (hypotheses not met; not needed).

---

## B. The template's eight points

### B1. The premises, audited before any recomputation

- **Silent entries.** ROTOR-SPIN (A1): an unnamed premise, the one finding of this kind. No number for the amount of energy is carried from one observer to another (G𝓜 is A's reading, A's time is TCG on H-TCG, labelled). No zero divergence is used as a proof of conservation. General relativity's description enters only on the comparison side and is labelled, except that section 3 does not list what section 8 takes from it (CG-7). Straightest paths are FREE, with the hint R named. No delay appears in this work's own description. No place is singled out (s > 3L/2 is produced by the mathematics; GT-2 holds inside and outside the content). No older document of this project is used as a source: DERIVE-FORM-KEPT and DERIVE-REST-AXES are cited as checked derivations with their labels, and the catalog's E4 line is set aside as an IMPORT, rightly.
- **Conservation, each use** (GR_PROMPT section 4): EPS on A3.1 and A3.2; CLOCK on the clock step (A3.1, A3.2) and law (T) with A3.3; FREE with A3.4 inside the held box; the conversions of rates by the clock rate on A3.2. Right as stated.
- **Labels to change:** H-SOL (HYPOTHESIS → read at source, CG-2); "e = 0.0014 SECONDARY" (→ read at source, the target orbit's osculating value at the node, CG-3); add ROTOR-SPIN (UNTRACED, CG-1); section 3's "Section 8: GR-pred for ⟨K⟩" (→ the full list of A5, CG-7); "For the K = 0 member it cancels" (→ on SUP, CG-8).
- **Law list.** No law is introduced; none is offered to close a gap. ROTOR-SPIN would be a law (a carriage law for a rotor's angular momentum) if it were adopted; it is listed as an unnamed premise, not offered.

### B2. Recomputed with my own scripts

Every printed number of sections 4 and 5 and the solar projection, recomputed (B1 to B6): R-T 6616.6090000569941612, R-AB 6628.482187233663975, H1 6620.9713730463322044, H3 6646.2816521304876361, H2 6671.6634106323866125 mas/yr (each within 3.3 × 10⁻¹⁷ of the deriver's), the slope −2.35801049415 mas/yr per km, R-T with e = 0.0014 6616.6219686360915945 (my quadrature in s, the deriver's in u), the clocks 0.99999999905261267344, 6.26849 × 10⁻⁶ and 4.61131 × 10⁻⁶ mas/yr, the exact-minus-linear 3.1342458 × 10⁻⁶ and the radius convention −1.0447486 × 10⁻⁵ mas/yr, the solar 19.188140415313617528, 7.30912390609842, −16.2127819288157 mas/yr. GT-2 and GT-3 by an independent route and an independent numerical carriage with Y ≠ f (A1). The deriver's scripts were not run; their stored outputs were used only to compare.

### B3. The instance requirement, line by line

Section A7. Section 5 fails "the case meets its hypotheses" for GP-B's Earth; section 7's 1 au computation fails it for the Sun (which turns, and whose path for the Earth is not a free path about the Sun alone). Section 5 was reported to the author as G8 asks; section 7's computation was not listed under G8. Neither is needed, and both wait (msg_1184, A7).

### B4. Strength, each statement against its carrier

| Statement | Against its carrier | Correction |
|---|---|---|
| GT-1 "the turn of a free gyroscope" | stronger: a rotor's carriage by T1 is not carried (ROTOR-SPIN) | CG-1 |
| "difference below 1.2 × 10⁻⁵ mas/yr" | weaker than the mathematics: the identity is exact | CG-5 |
| "What the observation tests is general relativity's (ii)" | stronger: needs ROTOR-SPIN, T1, FREE-ZERO; and it also tests the shared derived content | CG-6 |
| "⟨K⟩_NS = +4.3 ± 18.3" | a condition dropped: the bracketed differences of A5 and the IMPORTs | CG-7 |
| "which reading … is the author's decision" | not carried by anything: the reading is fixed at source or by computation | CG-4 |
| "5.2σ from a still Earth" | the leakage of ≲ 1 mas/yr unnamed | CG-9 |
| FK-5 (c) "no change of any free path" | weaker than the mathematics: no change of any path, free or forced, or of any light path (A2a) | CG-1 (stated there) |

### B5. The author's words

The two quotations are exact (found word for word): msg_1223 "It's just the mathematical definition of curvature on m3,1." and msg_1228 "We already showed this, it's just f dot dr." Each is used as a HINT. My search of both archives (`gyro|gravity probe|gp-b|torsion|frame.?drag|geodetic|angular momentum`) finds nothing on a gyroscope or torsion; it finds msg_1095 and msg_1096 on momentum, linear and angular, from the Collapse and Granularity, quoted in A1 as the hint on where a rotor's carriage is to come from. No result here reads against his words.

### B6. Physics instruction 8

Named as premises, each with what the mathematics shows: (a) the exterior description of a round still body: identical functions in both accounts (A3), derived here; (b) the carriage of a gyroscope with no torsion (general relativity's premise; Schiff's printed equation ds/dt = Ω × s, DA I): tested by GP-B's NS rate only on ROTOR-SPIN, and then bounded at 18.3 mas/yr (A5); (c) the field equations for a turning body, outside the circumstances of Einstein's definition of conservation (GR_PROMPT 2 and 3): agreement at 0.278σ in WE, no result (A6); (d) the one fixed solar number and SUP in the solar term (A4). What would have to be computed: the carriage of a rotor from its parts; the turn about a flattened still Earth; the account of a turning body (NU-4, NU-5). The step by which general relativity merges the frames' values into one causal boundary is not touched here, as the derivation says.

### B7. The pull, in both directions

- Toward general relativity: section 8 fills this work's flattened-Earth and turning-Earth parts with general relativity's numbers. They are labelled IMPORT where used, but the premise list of the result omits them (CG-7).
- Toward the new reading: "what the observation tests is K" holds a new result more strongly than its carrier, through the unnamed ROTOR-SPIN (CG-1, CG-6).
- Each "cannot": "the geodetic observation cannot decide" rests on the exact identity and K = 0 on both sides (holds); "a still Earth gives no WE turn" rests on reflection symmetry and the star in the plane (holds, A6, with the leakage named); "the printed values do not fix the prediction" holds, for the reason of A2, not for want of a choice. No sentence of the author's is claimed shown.

### B8. Both directions of each claimed equivalence

The identity: both directions computed (A1e, A1i) and broken with a member of the class (Y = f^p, B5). The torsion bound: computed with K ≠ 0 (on ROTOR-SPIN) and without ROTOR-SPIN, where K drops out of every path (A2a). The solar sense: the alternative sense is excluded at source (A4), not assumed.

---

## C. Verdicts, statement by statement

| Statement (derivation's place) | Verdict |
|---|---|
| GT-1 for a DEF-REST spin (0, 4.1) | AGREE |
| GT-1 applied to a gyroscope (0, 4.1, 5, 8) | AGREE AFTER CORRECTION (CG-1) |
| GT-2 (4.2) | AGREE (A1; script A, A3) |
| GT-3 (4.3) | AGREE (A1; A1a to A1g) |
| GT-4 (4.4) | AGREE (B1: my quadrature in s) |
| 4.5 the deriver's checks | AGREE (outputs match mine where they overlap) |
| Section 5 as arithmetic | AGREE (B2) |
| Section 5 as a worked example of GP-B | DOES NOT AGREE (A7) |
| "GP-B's papers read here print no radius or semi-major axis" (5.1) | AGREE AFTER CORRECTION (CG-3) |
| The five readings and "the author's decision" (5.2, 8 item 3, 12 item 3) | DOES NOT AGREE (A2: base 6378.1 km; spread 24.606 from the flattening) |
| Section 6 (the turning body: nothing on file) | AGREE (my catalog and archive searches find nothing more) |
| Section 7 (the solar term) | AGREE AFTER CORRECTION (CG-2, CG-8) |
| Section 8 item 1 (same function to 1.2 × 10⁻⁵) | AGREE AFTER CORRECTION (CG-5: exact) |
| Section 8 item 2 (⟨K⟩_NS = +4.3 ± 18.3; what is tested) | AGREE AFTER CORRECTION (CG-6, CG-7) |
| Section 8 item 4 (WE) | AGREE AFTER CORRECTION (CG-9) |
| Section 9 | AGREE AFTER CORRECTION (CG-12) |
| Section 10 (no Lean card) | AGREE: A2a is ONE-LINE from FK-5 (c)'s K totally antisymmetric; no WRITE |
| Section 11 (objections) | AGREE AFTER CORRECTION (section F) |

### C5. Catalog and archive searches for the new "not yet understood"

Catalog: searched "the axis of a spinning rigid body carried along its path from the paths of its parts"; nearest: MSG:524; AX:SECONDARY:OB-6; SPEC:space-spin:S1 (none on a rotor's carriage). NO CANDIDATE FOUND.
Catalog: searched "angular momentum of a rotor in curved space carried by the comparison, torsion does not act on orbital angular momentum"; nearest: SETTLED:the-odds-of-the-collapse-follow; MSG:728; MSG:801. NO CANDIDATE FOUND.
Catalog: searched "a totally antisymmetric torsion changes no path free or forced"; nearest: DER:doc5/ATONCE_GENERAL; SPEC:quark-up:3.6; `force_on_every_carrier`. NO CANDIDATE FOUND beyond FK-5 (c).
Catalog: searched "Gravity Probe B orbit semi-major axis eccentricity read at source"; nearest: SPEC:cosmo-unregistered-amounts:CO-22; MSG:381; DER:doc9/REAL_SYSTEMS:P11. NO CANDIDATE FOUND.
Archives: as B5.

---

## D. Corrections (id, place, old words, new words, why)

**CG-1.** Sections 0 (GT-1 bullet), 3 (premise table), 4.1 (step 4), 9. Old: "The turn of a free gyroscope = the Levi-Civita turn of ĝ along its free path, composed with K's turn." New: "The turn of a free spin (DEF-REST) = the Levi-Civita turn of ĝ along its free path, composed with K's turn (T1, FREE-ZERO). A gyroscope is a rotor of many parts; for it this holds on ROTOR-SPIN (UNTRACED): its axis is carried as a free spin. Without ROTOR-SPIN: K^a_bc V^b V^c = 0 for every V, so every path, free or forced, and every light path is the same for every K, and a rotor whose axis is fixed by the paths of its parts (with forces among them that do not depend on K) is not turned by K." Add ROTOR-SPIN to the premise table. Why: an unnamed premise (A1); the step from "no free path" to "no path" is mathematics (script A, A2a).

**CG-2.** Sections 0 (solar bullet), 7 ("Its sense, fixed here …"), 8 (first paragraph). Old: "Reading (HYPOTHESIS H-SOL, carried by these two checks)" and "(with the other sense, −21.0, 2.92σ)". New: "Read at source: GP-B's NASA Final Report (December 2008), Figure 13's table, NS 'Earth −6606', 'Solar Geodetic +7', 'Proper Motion +28 ± 1', 'Net Expected −6571 ± 1'; EW '−39', '−16', '−20 ± 1', '−75 ± 1': the solar and proper-motion parts add to the Earth's in the drift measured against the star, and the published values have them subtracted." Delete the other sense. Why: A4.

**CG-3.** Sections 0 (worked-example bullet), 1.4, 5.1, 5.2, 5.3. Old: "GP-B's papers read here print no radius, semi-major axis or eccentricity"; "e = 0.0014 is SECONDARY". New: "The mission's press kit (NASA, April 2004) and its Post Flight Analysis report (Appendix A) print the nominal orbit 'as measured at the first ascending node (Earth Centered, Earth Equator, Inertial of 2000)': semi-major axis 7027.4 km, eccentricity 0.0014, apogee altitude 659.1 km, perigee altitude 639.5 km, inclination 90.007° (the same press kit gives 90.011° for launches on 17 to 21 April; the launch was on 20 April), argument of perigee 71.3°, right ascension of the ascending node 163.26°, true anomaly 288.7°; no uncertainty. Its altitudes are above 6378.1 km, the equatorial radius." Remove the readings H2 and H3 and their rows. Why: A2.

**CG-4.** Sections 0 (last bullet), 8 item 3, 12 item 3. Old: "The printed values do not fix the prediction to the observation's precision: an explicit decision on the orbit value and its uncertainty is needed (physics instruction 11), and it is the author's (section 12)." New: "No printed orbit value fixes this work's K = 0 number for GP-B to the observation's 18.3, and the reason is the flattening, not a choice: a path about the flattened Earth has no single area radius, and its printed numbers do not satisfy the round body's relations with each other. The same printed a = 7027.4 km read at the node or at its orbit average differs by 9400.8396 m (Newtonian orbit theory, IMPORT, size only), that is 22.137494 mas/yr; all readings the printed values support span 6603.876 to 6628.482 mas/yr. What fixes the number: the turn about a flattened still Earth (section 9 item 4) with the measured orbit (CQG 32 224017; full text closed)." Delete item 3 of "For the author". Why: anchors are observations read at source; A2.

**CG-5.** Sections 0 (comparison bullet), 8 item 1, 11 objection 5, 12 item 1. Old: "the same function of the orbit (difference below 1.2 × 10⁻⁵ mas/yr)"; "to 3.13425 × 10⁻⁶ mas/yr … and 1.04475 × 10⁻⁵ mas/yr". New: "the same function of the orbit, exactly: outside a round still body Document 9's ĝ has the same functions as the exterior line element general relativity uses (IMPORT, comparison side), so the carriage is the same; conversely the same turn at every s with f² = 1 − L/s forces Y = f. The 3.13425 × 10⁻⁶ mas/yr is what Schiff's printed linear formula leaves out of general relativity's own exact turn, and the 1.04475 × 10⁻⁵ mas/yr is two readings of 'r'; neither is a difference between the two accounts." Why: A3.

**CG-6.** Sections 0, 8 item 2, 8 "Exactly where …", 11 objection 1, 12 item 2. Old: "What it tests is the premise the two do not share: general relativity's (ii), no torsion for the comparison that carries a spin (K = 0)". New: "With K = 0 it tests what the two share: the clock rate and rulers outside a round still body (derived here, Document 9) and the free paths, at 2.77 × 10⁻³ (rulers Y = f^p: |p − 1| held to 0.00415 at one sigma; not load bearing). On ROTOR-SPIN, T1 and FREE-ZERO it also tests ⟨W⟩_NS, K's turn: general relativity's premise of no torsion for the comparison carrying a gyroscope. Without ROTOR-SPIN it tests nothing about K." Why: A3, A1.

**CG-7.** Section 3 ("Unreviewed laws and imports, by result"), section 8 item 2, section 0. Old: "Section 8: GR-pred for ⟨K⟩"; "⟨K⟩_NS = +4.3 ± 18.3 mas/yr". New: the list of A5 (ROTOR-SPIN, T1, FREE-ZERO; general relativity's flattening term, orbit and turning-Earth NS part standing in for this work's, which are not computed; inside the measured value SUP and the solar term, the light deflection, the aberration calibration, the proper motion with its model, the torque and readout models); and "⟨W⟩_NS + (this work's flattened-Earth turn − general relativity's) + (this work's turning-Earth NS part − general relativity's) = +4.3 ± 18.3 mas/yr: the NS rate the Levi-Civita turn does not give, K's on ROTOR-SPIN, T1, FREE-ZERO (a sum of rates, exact to 5.641 × 10⁻⁴ mas/yr at 18.3)". Why: A5.

**CG-8.** Section 7 ("What it changes in the comparison"; item 1). Old: "For the K = 0 member it cancels"; "1. GR-ii along the Earth's motion about the Sun." New: "On SUP (IMPORT, not derived here), for the K = 0 member it cancels"; "1. On ROTOR-SPIN, GR-ii along the Earth's motion about the Sun (without ROTOR-SPIN, K turns no rotor)." Why: A4.

**CG-9.** Sections 0, 8 item 4, 11 objection 6, 12 item 5. Old: "The WE rate (−37.2 ± 7.2 mas/yr, 5.17σ from zero) is a turn the account of a still Earth with K = 0 does not give". New: WE-1 as stated in A6, with "5.1667σ from zero; 5.03σ to 5.31σ from a still Earth on GP-B's path (DA I's ≲ 1 mas/yr leakage)", and the reflection-symmetry reason. Why: A6.

**CG-10.** Sections 5, 10 (G7, G8), 12 item 6. Old: "worked examples W = 1 (section 5), for the author's yes by name". New: "W = 0. Two worked examples were drafted (section 5; section 7's 1 au computation with IM Pegasi's projection) and are withdrawn to the scripts: neither is needed (G7: no claim rests on their numbers), section 5's case does not meet GT-2's hypotheses (the Earth is flattened and turns), and worked examples wait until the theory is complete (the author, 3 December 2026, msg_1184; `plan\QVET_2.md` QU-5)." Remove item 6's request for the author's yes. Why: A7; answered on file.

**CG-11.** Section 1.4. Add the sources of A2 (folder `sources\fetched_gyro_check\`), and in the note on the fact sheet: its eccentricity 0.0014 is the press kit's osculating value of the target orbit, and the press kit says "circle the globe every 97.5 minutes". Why: A2.

**CG-12.** Section 9. Add: "5. How a rotor's axis is carried, from the paths of its parts under law (F) with the forces among them, is not yet understood (no derivation on file). On ROTOR-SPIN it is the carriage of a free spin; without it K does not enter (every path is the same for every K). Where to look: the author's hint that momentum, linear and angular, follows from the Collapse and Granularity (msg_1095, msg_1096)." In item 1's "New here" sentence add "on ROTOR-SPIN". Why: A1.

**CG-13.** Section 8 table and "Plainly" item 3. Old: rows R-T, H1, R-AB, H3, H2 with "+14.809 … +69.863 (0.809σ to 3.818σ)". New: drop H2, H3; add the press kit's elements (6603.8892706487 mas/yr, measured minus it +2.0892706487, 0.11417σ); state above the table that no row is this work's number for GP-B (CG-4). Why: A2.

---

## E. Narrowings, listed apart (physics instruction 9: what, where, why)

1. **What:** GT-1's application to a gyroscope is made conditional on ROTOR-SPIN. **Where:** sections 0, 4.1, 5, 8, 12. **Why:** a premise the derivation used without naming it (A1). GT-1 for a DEF-REST spin keeps its full strength. Premise of general relativity the narrower wording assumes: none; it removes an unnamed premise.
2. **What:** "what the observation tests is K" becomes "on ROTOR-SPIN, T1 and FREE-ZERO, it also tests K's NS average". **Where:** sections 0, 8, 11, 12. **Why:** the same. Premise of general relativity assumed: none.
3. **What:** the bound +4.3 ± 18.3 becomes a bound on a sum that includes this work's not-yet-computed flattened and turning parts. **Where:** section 8 item 2. **Why:** the derivation put general relativity's numbers in their place (A5). Premise of general relativity assumed: none; it names where general relativity's numbers stand in.

4. **What:** section 5's GP-B table and section 7's 1 au solar computation leave the derivation for its scripts. **Where:** sections 5, 7, 8 (the table), 10 (G8). **Why:** no result rests on either (A7), and worked examples wait until the theory is complete (the author, msg_1184). Every number stays in `derive\scripts\gyro_turn_gpb_output.txt` and in my script B. Premise of general relativity assumed: none.

Strengthened, not narrowed: the identity is exact (CG-5); K changes no path, free or forced (A2a); a still arrangement symmetric about the path's plane gives no WE turn, for every such arrangement (A6). Nothing else is weakened.

---

## F. Unfounded objections (the derivation's section 11, updated), each with the place that answers it

1. "GP-B confirms general relativity against this work." Answered by A3: the two give the same turn exactly for the round still part; what the observation tests is the shared derived content, and K on ROTOR-SPIN.
2. "This work has no prediction for GP-B." Answered by GT-3 and GT-4 for every orbit; for GP-B's flattened Earth the number waits on a computation listed in section 9 item 4 and the measured orbit (A2), not on a choice.
3. "The difference of 3.8σ for H2 shows a failure." Answered by A2: H2 is not GP-B's altitude base (6378.1 km); the row is dropped.
4. "The solar term is a measured effect." Answered by A4: it is computed ("if GR is assumed to be correct in the case of the solar geodetic effect"); its sense is read at source.
5. "The geodetic formula is an approximation." Answered by A1 and A3: it is exact; the linear formula is the comparison side's.
6. "The frame-dragging rate is a failure of this work." Answered by A6: WE-1 is a constraint on an account not yet derived (NU-4, NU-5).
7. "GP-B shows there is no torsion in this work." Answered by A1 and A5: on ROTOR-SPIN it bounds one averaged component at 18.3 mas/yr; without it, K acts on no rotor and GP-B says nothing about K.
8. "The spread of the orbit readings is arbitrary." Answered by A2: it is the flattening (22.137 mas/yr from one element read two ways) and the printed values' few digits.

---

## G. What is not yet understood (exact statements; nothing offered to close any)

1. Which comparison carries a free spin (T1; FK-5 (c)): unchanged from the derivation.
2. How a rotor's axis is carried, from the paths of its parts under law (F) with the forces among them (new, A1).
3. The clock rate, rulers and free paths about a body that turns (NU-4, NU-5), and so the turn it gives: unchanged.
4. The free paths and carriage for bodies in motion (SUP): unchanged.
5. Not a gap of understanding, a computation: the turn about a flattened still Earth (section 9 item 4), with the measured orbit (CQG 32 224017, not reached).

---

## H. For the author (told; no question)

Told, in plain words, not load bearing:
1. The formula for the turn of a spin carried around a round body that does not turn checks out by a second, independent route: 2π(1 − √(1 − 3G𝓜/(C²s))) per revolution. It is exactly general relativity's, not just close, because outside a round still body our clock rate and rulers are the same functions as general relativity's. That agreement is not a result: what the measurement then tests is what both share, among it the rulers outside the body, which we derive (rulers ds along the force would give about a third of the measured turn).
2. Gravity Probe B's gyroscopes are spinning balls made of many parts. A twist (torsion) of the kind our free paths leave open changes no path of any part and no path of light, so it can only show up in a gyroscope if the ball's axis is carried like a single spin. Nothing on file says how a ball's axis is carried from its parts. Your words of 2 December (momentum, linear and angular, from the Collapse and Granularity) say where that comes from. So the bound on the twist (+4.3 ± 18.3 mas/yr) holds only if the ball behaves like a single spin.
3. GP-B's orbit is printed by the mission (7027.4 km, eccentricity 0.0014, inclination 90.007°, the target orbit at one point, no uncertainty). Our zero-twist number from it is 6,603.889 mas/yr, against the measured −6,601.8 ± 18.3. But the Earth is flattened, and the printed orbit numbers, read in each way they allow, spread our number over 24.6 mas/yr. That is more than the measurement's uncertainty, so the earlier question about which orbit reading to use is withdrawn: it is not a choice. What settles it is a computation (the turn about a flattened Earth) and the measured orbit.
4. The solar correction GP-B removed adds to the drift; the mission's 2008 report prints it so.
5. The frame-dragging rate (−37.2 ± 7.2) is now written as a constraint: whatever our account of a turning body gives, it must give that.
Unreviewed laws and imports the checked results rest on: ROTOR-SPIN (UNTRACED) and T1 (UNTRACED) and FREE-ZERO (HYPOTHESIS) for anything about the twist; R (HINT, msg_1243), special relativity at a place (IMPORT reduced) and L10 (UNTRACED) through the free paths; Document 9's labels for the clock rate and rulers; G𝓜 of the Earth from orbit computations; general relativity's orbit, flattening, turning-Earth and solar computations for the bound. Nothing was weakened beyond the four narrowings of section E.

6. The two worked examples the derivation drafted (the GP-B table, the solar computation) are withdrawn to its scripts, as your words of 3 December ask ("My expectation is we will ONLY include specific toy calculations of worked examples once the thoery is completed."); no result rests on either.

**No question.** The derivation's two questions are answered: which orbit reading to use is not a choice (A2), and whether the worked examples stay is answered on file (msg_1184; `plan\QVET_2.md` QU-5). How a rotor's axis is carried is a task for the mathematics, not a question (G item 2).
Searched: `gyro|gravity probe|gp-b|torsion|frame.?drag|geodetic|angular momentum` in `GR-Dec 3\chris_words\` and `chris_words_2026-11-12\` (no hit on a gyroscope; msg_1095, msg_1096 on momentum; msg_1184 on worked examples); `gyro|gravity probe|gp-b|torsion|worked example` in `plan\QVET_1.md`, `QVET_2.md`, `04_QUESTIONS_FOR_CHRIS.md` (QVET_2 QU-5: worked examples wait; nothing on a gyroscope).
Catalog: as section C5 (NO CANDIDATE FOUND on GP-B's orbit or a rotor's carriage).

**For Codex.** Nothing (a check).

---

## I. Files and checks

- This file. `reviews\scripts\check_gyro_turn_general.py` and `check_gyro_turn_general_output.txt`; `reviews\scripts\check_gyro_turn_gpb.py` and `check_gyro_turn_gpb_output.txt`.
- Sources: `sources\fetched_gyro_check\` (`presskit_2004\`, `execsum_2007\`, `nasa_final_report_2009\`, `nssdca_2004-014A\`, `gpb_highlights_2004\`, `ilrs_gpb\`, `cospar2006_abstract\`). PDF texts were extracted in the session's scratch folder (pdftotext), not kept here. Full sha256:
  - `presskit_2004\GP-B_E-PressKit-Apr2004.pdf` 423734b44c6fa8f8633aea48d7bc3cf49417461a6b28a475dea18533d6fa5440
  - `execsum_2007\GP-B_ExecSum-prnt.pdf` e9781c98172cb9c4011cfc0e26474b5791633e1404d250c804a8c7c33bf0066e
  - `nasa_final_report_2009\GPB_Final_NASA_Report-020509-web.pdf` dd95ab3e3b4a46d58766ba802ffbaae7b71c1d05afa7df6b224e67f3a9d6be20
  - `nssdca_2004-014A\nssdca_2004-014A.html` 51c0c5989223b2debc5860fd2c3aae7ebe310e35b9022db339dc942e589498e3
  - `nssdca_2004-014A\nssdca_2004-014A_trajectory.html` bad43aad08e3d8dff5849e780a364ed4ad00e7e3f80535d2997c2ec48e6d1bf0
  - `ilrs_gpb\gp-b_general.html` 36cf315b58274e5db706af6f19c0e663f3a44adea10b7b42229d6b8af72062c3
  - `cospar2006_abstract\COSPAR2006-A-02613.pdf` 99ee8e2fd1320744b377ebf3c32b549240fc232afb49d735598d2762c9697afe
  - `gpb_highlights_2004\hl_042004.html` d44c989fa2234623ab650bd2c55415069debbb739241d3c8408a746d06ff17e0; `hl_043004.html` 65ec0817c3433cf4a353194f39a4fe7a1a9fdf1f5a2317616ca293a1bd0a02ae (the two quoted; the other nineteen searched, no orbit number)
- No other file changed. No `lake build`; no sub-agents; no Codex.
- Checks (Mon 7 Dec 2026, 03:52 to 03:57 PST, by `date`; the word check rerun after the last edit). `GR\project\tools\check_words.py` on this file and the two scripts: 0 in our own sentences, 0 in Lean names, 0 in the author's quoted words. A search by hand for the other words of the list: "field" only in general relativity's own terms ("field equations", "weak field approximation", quoted or on the comparison side); "pull" only in the template's heading on the trained pull; none of the other listed words (the brief's three, and "far away"). `check_quotations.py` against both archives: the 24 stretches it lists are not the author's words (its pairing shifts after a short quotation); the author's quotations used here (msg_1095, msg_1096, msg_1223, msg_1228, and his words of 3 December quoted in GR_PROMPT, msg_1246) were each found word for word by direct search.
